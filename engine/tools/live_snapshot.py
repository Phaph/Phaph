"""Live 'engine room' snapshot for the Lodestone page: what the server and Kyle's PC are doing right now.

Runs on the server host (not in the app container) from cron, once a minute:
    * * * * * python3 /home/ubuntu/phaph/engine/tools/live_snapshot.py
It writes the snapshot into the live app container (/data/live.json, `docker cp`), which serves it at /lodestone/live.

What it reads (all cheap: no PoB, no builds):
  - docker: running containers with CPU % and memory (one `docker stats --no-stream`)
  - ~/server_jobs/<container>.json: {"label", "kind", "log"} written by a job's launch script; the log's last
    progress lines are shown (lines with numbers: searches, builds, scores, test summaries)
  - ~/server_jobs/*.status and ~/pc_jobs/*.status: one-line check-ins (PC jobs use engine/tools/pc_report.sh)
  - test logs: the newest pytest summary line from ~/*tests*.log
  - the live site's job database: player builds queued / running / done today (counts only, never prompts)
  - git: the last commits on main (what was researched, built, fixed)
Nothing secret goes in: no .env, no prompts, no paths outside the job logs' own lines.
"""
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

HOME = Path.home()
REPO = HOME / "phaph"
APP = "phaph-app-1"
KNOWN = {APP: ("Live site engine: player builds", "site"), "phaph-tunnel-1": ("Tunnel to phaphofbuilding.com", "site")}
PROGRESS = re.compile(r"\d[\d,.]*\s*(M|k|s|%)?|passed|failed|search|clear|boss|exited|finished|error", re.I)
NOISE = re.compile(r"Warning|warnings\.warn|DeprecationWarning|^\s*$|^\s*[\^~]+\s*$|anyio|starlette")


def scrub(text: str) -> str:
    """The page is public: no owner's name, home paths or emails in job lines and commit subjects."""
    text = re.sub(r"\bKyle's\b", "the owner's", text)
    text = re.sub(r"\bKyle\b", "the owner", text)
    text = re.sub(r"/home/\w+/", "~/", text)
    return re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "(email)", text)


def sh(cmd: list[str], timeout=20) -> str:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout).stdout
    except Exception:  # noqa: BLE001
        return ""


def tail_progress(path: Path, n=6) -> list[str]:
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 20000))
            lines = f.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return []
    keep = [scrub(l.strip()[:220]) for l in lines if PROGRESS.search(l) and not NOISE.search(l)]
    return keep[-n:]


def containers() -> list[dict]:
    out = []
    stats = {}
    for line in sh(["docker", "stats", "--no-stream", "--format", "{{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}"]).splitlines():
        name, cpu, mem = (line.split("\t") + ["", "", ""])[:3]
        stats[name] = (float(cpu.rstrip("%") or 0), mem.split(" / ")[0])
    for line in sh(["docker", "ps", "--format", "{{.Names}}\t{{.RunningFor}}"]).splitlines():
        name, age = (line.split("\t") + [""])[:2]
        (label, kind), log = KNOWN.get(name, (name, "job")), None
        meta = HOME / "server_jobs" / f"{name}.json"
        if meta.exists():
            try:
                m = json.loads(meta.read_text())
                label, kind, log = m.get("label", label), m.get("kind", kind), m.get("log")
            except ValueError:
                pass
        cpu, mem = stats.get(name, (0.0, ""))
        out.append({"name": name, "label": label, "kind": kind, "running_for": age, "cpu": round(cpu), "mem": mem,
                    "progress": tail_progress(Path(os.path.expanduser(log))) if log else []})
    return out


def checkins(folder: Path) -> list[dict]:
    now = time.time()
    rows = []
    for f in sorted(folder.glob("*.status"), key=lambda p: -p.stat().st_mtime):
        rows.append({"job": f.stem, "state": scrub(f.read_text(errors="replace").strip()[:240]),
                     "minutes_ago": round((now - f.stat().st_mtime) / 60)})
    return rows[:8]


def tests() -> list[dict]:
    rows = []
    for f in sorted(HOME.glob("*tests*.log"), key=lambda p: -p.stat().st_mtime)[:4]:
        summary = [l.strip() for l in f.read_text(errors="replace").splitlines()
                   if re.search(r"\d+ (passed|failed)", l)]
        if summary:
            rows.append({"run": f.stem.replace("_", " "), "summary": scrub(re.sub(r"=+", "", summary[-1]).strip()),
                         "when": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(f.stat().st_mtime))})
    return rows


def player_builds() -> dict:
    q = ("import sqlite3,json;c=sqlite3.connect('/data/jobs.sqlite3');"
         "r=dict(c.execute(\"select status,count(*) from jobs where created>=strftime('%s','now')-86400 group by status\").fetchall());"
         "print(json.dumps(r))")
    try:
        return json.loads(sh(["docker", "exec", APP, "python", "-c", q]) or "{}")
    except ValueError:
        return {}


def commits(n=10) -> list[dict]:
    out = sh(["git", "-C", str(REPO), "log", f"-{n}", "--format=%ct\t%s", "main"])
    rows = []
    for line in out.splitlines():
        t, s = line.split("\t", 1)
        rows.append({"minutes_ago": round((time.time() - int(t)) / 60), "subject": scrub(s[:200])})
    return rows


CODE = re.compile(r"\.(py|lua|js|html|sh|css)$")
STATS_CACHE = HOME / "server_jobs" / ".repo_stats.json"


def repo_stats() -> dict:
    """Fun numbers for the header of both pages, recomputed only when main moves (Pages deploys on every push)."""
    sh(["git", "-C", str(REPO), "fetch", "-q", "origin", "main"], timeout=30)
    head = sh(["git", "-C", str(REPO), "rev-parse", "--short", "origin/main"]).strip()
    try:
        cached = json.loads(STATS_CACHE.read_text())
        if cached.get("head") == head:
            return cached
    except (OSError, ValueError):
        pass
    git = lambda *a: sh(["git", "-C", str(REPO), *a])
    files = [f for f in git("ls-tree", "-r", "--name-only", "origin/main").splitlines()
             if CODE.search(f) and not f.startswith("engine/vendor/") and "/data/" not in f]

    def lines(fs):
        n = 0
        for f in fs:
            try:
                n += (REPO / f).read_bytes().count(b"\n")
            except OSError:
                pass
        return n
    lode = [f for f in files if f.startswith(("engine/breaker", "engine/tools/", "api/lodestone"))]
    tests = sum(len(re.findall(r"^def test_", (REPO / f).read_text(errors="replace"), re.M))
                for f in files if f.startswith("tests/test_") and (REPO / f).exists())
    m = re.search(r'ENGINE_VERSION = "([^"]+)"', (REPO / "api" / "app.py").read_text())
    pob = re.search(r"PoB ([\d.]+)", (REPO / "engine" / "setup.sh").read_text())
    br = REPO / "engine" / "data" / "breaker"
    builds = sum(len(list((br / d).glob("*.json"))) for d in ("lead_builds_1205", "lead_builds_1_0", "theories_1_0", "theories_1_0_srv")
                 if (br / d).is_dir())
    for f in br.glob("finalists*.json"):
        try:
            builds += sum(len(r.get("finalists") or {}) for r in json.loads(f.read_text())["weapons"].values())
        except (ValueError, KeyError, AttributeError):
            pass
    try:
        leads = len(json.loads((br / "leads.json").read_text())["leads"])
        changes = len(json.loads((REPO / "engine" / "data" / "patches" / "1_0.json").read_text())["changes"])
    except (OSError, ValueError, KeyError):
        leads = changes = 0
    stats = {
        "head": head, "shipped": int(git("log", "-1", "--format=%ct", "origin/main").strip() or 0),
        "commits": int(git("rev-list", "--count", "origin/main").strip() or 0),
        "engine": m.group(1) if m else None, "pob": pob.group(1) if pob else None,
        "lines": lines(files), "files": len(files), "tests": tests,
        "lode_lines": lines(lode), "lode_commits": int(git("rev-list", "--count", "origin/main", "--", "engine/data/breaker",
                                                           "engine/breaker.py", "engine/tools", "api/lodestone.py").strip() or 0),
        "full_builds": builds, "leads": leads, "patch_changes": changes,
    }
    STATS_CACHE.write_text(json.dumps(stats))
    return stats


def snapshot() -> dict:
    load = Path("/proc/loadavg").read_text().split()[:3]
    return {"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cores": os.cpu_count(), "load": [float(x) for x in load],
            "containers": containers(), "server_jobs": checkins(HOME / "server_jobs"), "pc": checkins(HOME / "pc_jobs"),
            "tests": tests(), "repo": repo_stats(), "player_builds_24h": player_builds(), "commits": commits()}


if __name__ == "__main__":
    data = snapshot()
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(data, f)
        tmp = f.name
    os.chmod(tmp, 0o644)
    sh(["docker", "cp", tmp, f"{APP}:/data/live.json"])
    os.unlink(tmp)
    if os.environ.get("PRINT"):
        print(json.dumps(data, indent=1))
