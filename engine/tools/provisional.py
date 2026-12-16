"""Provisional 1.0 guides (Kyle 2026-12-11: "as you create builds today I want to see them ... all new builds, theory
or not, have the Whetstone build page"). Builds made before PoB's real 1.0 release get a full Whetstone guide on a
separate builder app (container `prov`, port 8002: our engine on provisional 1.0 data), then the finished job is copied
into the live site's job database labelled game_patch "1_0_provisional", so /?b=<id> opens it on the live site. The
guide page says it is provisional (index.html). /top-builds links them (tools/top_builds.py reads LIST).

  python engine/tools/provisional.py submit-theory [--n 10]     theory rows of /top-builds -> guide jobs on prov
  python engine/tools/provisional.py submit SPEC.json           one spec ({"class", "ascendancy", "skill", "weapon_type", ...})
  python engine/tools/provisional.py import                     copy finished prov jobs into the live DB
  python engine/tools/provisional.py status
  python engine/tools/provisional.py local-guides FACTORY.json OUTDIR "DATA LABEL" [--workers 3]
        [--skip Plasma,Other]  (on a PC, inside the engine image, from /app: every built factory row (rows whose
        "skill | weapon" contains a --skip word, any case, are left out) -> a full guide built in-process, the row's
        Uber stage kept exactly (Lodestone handoff); one job-row file per guide in OUTDIR. No app, no tunnel.)
  python engine/tools/provisional.py import-files DIR           (server: those files -> live DB + LIST)

Data label for each builder is in DATA (what the numbers rest on); a new builder (own10) gets its own entry.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIST = ROOT / "engine" / "data" / "breaker" / "provisional_1_0.json"
LIVE_CONTAINER = "phaph-app-1"
PATCH_LABEL = "1_0_provisional"
# Builder apps: (url, container, data label). New submissions go to BUILDER; older entries keep the builder they used.
BUILDERS = {
    "prov": ("http://127.0.0.1:8002", "prov",
             "PoB 0.23.1 (0.5 game data) with our 1.0 patch-notes changes applied; before PoB's 1.0 release"),
    "prov10": ("http://127.0.0.1:8003", "prov10",
               "PoB dev 868135ae (PoB's 1.0 export + its fixes to 2026-12-12 23:15 UTC); before PoB's 1.0 release"),
    "prov10b": ("http://127.0.0.1:8004", "prov10b",
                "PoB dev 868135ae (PoB's 1.0 export + its fixes to 2026-12-12 23:15 UTC); before PoB's 1.0 release"),
    "prov10c": ("http://127.0.0.1:8005", "prov10c",   # 12-13: Whetstone class-weapon builds per class (~/p10c)
                "PoB dev 868135ae (PoB's 1.0 export + its fixes to 2026-12-12 23:15 UTC); before PoB's 1.0 release"),
    "prov10d": ("http://127.0.0.1:8006", "prov10d",   # 12-14: one-off, Kyle's Shockburst Shards clear variant (engine 14.2);
                # 12-16: recreated on prov10img18 + repo code for the /Phaph/ rebuild (import labels it from the job row)
                "PoB 0.26.0 (1.0 release), one-off builder with the repo's engine code"),
}
BUILDER = __import__("os").environ.get("PROV_BUILDER", "prov10")   # prov10b: a second one-job builder (12-12, Kyle's own build)
PROV, PROV_CONTAINER, DATA = BUILDERS[BUILDER]


def _load() -> dict:
    return json.loads(LIST.read_text()) if LIST.exists() else {"builds": {}}


def _save(d: dict) -> None:
    d["updated"] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    LIST.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def _post(path: str, body: dict, base: str = PROV) -> dict:
    req = urllib.request.Request(base + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def _get(path: str, base: str = PROV) -> dict:
    with urllib.request.urlopen(base + path, timeout=60) as r:
        return json.loads(r.read())


def spec_for(cls: str, asc: str, skill: str, weapon: str) -> dict:
    s = {"name": f"{skill} {asc}", "class": cls, "ascendancy": asc, "skill": skill, "weapon_type": weapon,
         "support_slots": 5}
    if weapon == "Quarterstaff":   # PoB calls it a Staff of subtype Warstaff (weapon_finalists.pick_rows)
        s.update(weapon_type="Staff", weapon_subtype="Warstaff")
    return s


def submit(spec: dict, key: str, source: str, d: dict, force: bool = False) -> None:
    """force: rebuild even on the same PoB data (an engine fix changes the build, not only the numbers)."""
    if (not force and key in d["builds"] and d["builds"][key].get("status") != "failed"
            and d["builds"][key].get("data") == DATA):
        print(f"{key}: already {d['builds'][key].get('status')}")
        return
    try:
        job = _post("/guides", {"spec": spec})
    except urllib.error.HTTPError as e:   # e.g. a skill the 1.0 data removed (Shockburst Rounds)
        print(f"{key}: refused by {BUILDER}: HTTP {e.code} {e.read()[:200]!r}")
        return
    if key in d["builds"] and d["builds"][key].get("status") == "imported":   # keep the older guide listed until this one is done
        d["builds"][key]["replaced_by"] = {"job": job["id"], "builder": BUILDER, "data": DATA}
        print(f"{key}: rebuild {job['id']} on {BUILDER} ({job['status']}); old guide stays until it is done")
        return
    d["builds"][key] = {"spec": spec, "source": source, "job": job["id"], "status": job["status"], "data": DATA, "builder": BUILDER,
                        "submitted": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}
    print(f"{key}: job {job['id']} ({job['status']})")


def submit_theory(n: int) -> None:
    sys.path.insert(0, str(ROOT / "engine" / "tools"))
    from top_builds import theory_rows
    d = _load()
    for r in theory_rows()[:n]:
        key = f"{r['skill']} | {r['ascendancy']} | {r['weapon']}"
        submit(spec_for(r["class"], r["ascendancy"], r["skill"], r["weapon"]), key, "theory (Lodestone finalists)", d)
    _save(d)


def release_label(pob: str | None, engine: str | None) -> str | None:
    """12-16: prov10b / prov10c run PoB 0.26.0 (the 1.0 release) since 12-15 08:06 UTC (image prov10img18), but their
    static DATA label still named PoB dev 868135ae, so /top-builds (release-only) hid their guides. Label from the
    builder's own job row instead: a release PoB (0.26.0 or later) gets the release label top_builds looks for."""
    parts = (pob or "").split(".")
    if len(parts) == 3 and all(x.isdigit() for x in parts) and tuple(map(int, parts)) >= (0, 26, 0):
        return f"PoB {pob} (1.0 release), engine {engine}"
    return None


def _live_sql(script: str, payload: str) -> str:
    return subprocess.run(["docker", "exec", "-i", LIVE_CONTAINER, "python", "-c", script], input=payload, text=True,
                          capture_output=True, check=True).stdout


def do_import() -> None:
    d = _load()
    for key, b in d["builds"].items():
        if b.get("status") == "imported" and b.get("replaced_by"):   # a rebuild on newer data: swap in when done
            rb = b["replaced_by"]
            try:
                st = _get(f"/jobs/{rb['job']}", BUILDERS[rb["builder"]][0])["status"]
            except OSError as e:   # a stopped builder (12-13: prov10 stopped for memory) must not stop every import
                print(f"{key}: rebuild builder {rb['builder']} unreachable ({e})")
                continue
            if st == "done":
                b.update(job=rb["job"], builder=rb["builder"], data=rb["data"], status="done", replaced_by=None)
            elif st == "failed":
                print(f"{key}: rebuild on {rb['builder']} FAILED; old guide kept")
                continue
            else:
                print(f"{key}: rebuild {st}")
                continue
        if b.get("status") == "imported":
            continue
        url, cont, data = BUILDERS[b.get("builder") or "prov"]
        try:
            job = _get(f"/jobs/{b['job']}", url)
        except OSError as e:
            print(f"{key}: builder {b.get('builder') or 'prov'} unreachable ({e})")
            continue
        b["status"] = job["status"]
        if job["status"] != "done":
            print(f"{key}: {job['status']}")
            continue
        row = subprocess.run(["docker", "exec", cont, "python", "-c",
                              "import sqlite3,json,sys;c=sqlite3.connect('/data/jobs.sqlite3');c.row_factory=sqlite3.Row;"
                              f"print(json.dumps(dict(c.execute('select * from jobs where id=?',('{b['job']}',)).fetchone())))"],
                             capture_output=True, text=True, check=True).stdout
        r = json.loads(row)
        data = release_label(r.get("pob_version"), r.get("engine_version")) or data
        r.update(game_patch=PATCH_LABEL, pob_version="provisional: " + data, client="provisional")
        _live_sql("import sqlite3,json,sys;r=json.load(sys.stdin);c=sqlite3.connect('/data/jobs.sqlite3');"
                  "c.execute('insert or replace into jobs ('+','.join(r)+') values ('+','.join('?'*len(r))+')',list(r.values()));"
                  "c.commit();print('ok')", json.dumps(r))
        end = [s for s in json.loads(r["result"])["stages"] if s.get("stage") == "end"]
        b.update(status="imported", data=data, link=f"/?b={b['job']}", engine=r["engine_version"],
                 boss_dps=round(end[0].get("boss_dps") or end[0].get("dps") or 0) if end else None,
                 clear_dps=round(end[0].get("clear_dps") or (end[0].get("clear") if isinstance(end[0].get("clear"), (int, float)) else 0) or 0) if end else None,
                 ehp=round((end[0].get("stats") or {}).get("TotalEHP") or 0) if end else None)
        print(f"{key}: imported, boss {b['boss_dps']:,}")
    _save(d)


def local_guides(factory: str, outdir: str, label: str, workers: int, skip: list[str] | None = None) -> None:
    import threading
    import traceback
    import uuid
    from concurrent.futures import ThreadPoolExecutor
    sys.path.insert(0, str(ROOT))
    from api.app import ENGINE_VERSION, run_guide
    from gear import STAGE_DEFS
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    f = json.loads(Path(factory).read_text())
    todo = []
    for asc, rec in (f.get("ascendancies") or {}).items():
        for key, r in (rec.get("finalists") or {}).items():
            if r.get("error") or not r.get("spec"):   # no "stage": a full guide from scratch (prov queue moved to a PC)
                continue
            if skip and any(x.lower() in key.lower() for x in skip):   # e.g. --skip Plasma (known overrated)
                continue
            name = f"{asc}__{key}".replace(" | ", "__").replace(" ", "_").replace("/", "_")
            if (out / f"{name}.json").exists():
                continue
            todo.append((name, r))
    lock = threading.Lock()
    print(f"{len(todo)} guides to build", flush=True)

    def one(item):
        name, r = item
        req = {"spec": r["spec"], "stages": list(STAGE_DEFS), "source": r.get("source") or "Lodestone (provisional)"}
        from handoff import unusable
        if r.get("stage") and not unusable(r["stage"]):   # a 0-support stage (pre-12.10 bug) is built from scratch instead
            req["end_stage"] = r["stage"]
        t0 = time.time()
        try:
            res = run_guide(req)
        except Exception:   # noqa: BLE001
            with lock:
                (out / f"{name}.error.txt").write_text(traceback.format_exc())
            print(f"{name}: FAILED", flush=True)
            return
        row = {"id": uuid.uuid4().hex, "cache_key": "provisional-" + name, "kind": "guide", "client": "provisional",
               "status": "done", "request": json.dumps(req), "result": json.dumps(res), "error": None,
               "created": t0, "started": t0, "finished": time.time(), "game_patch": PATCH_LABEL,
               "pob_version": "provisional: " + label, "engine_version": ENGINE_VERSION}
        with lock:
            (out / f"{name}.json").write_text(json.dumps(row))
        print(f"{name}: done in {time.time() - t0:.0f} s", flush=True)

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, todo))


def _ev(v) -> tuple:
    """Engine version "2026-12-12.4" -> sortable tuple ("2026-12-12", 4); missing -> lowest."""
    if not v:
        return ("", -1)
    day, _, n = str(v).partition(".")
    return (day, int(n) if n.isdigit() else -1)


def _wait_prov_sync() -> None:
    """prov_sync (cron */10) loads this file, polls for minutes, then saves its copy: a write made meanwhile is lost
    (the 3 Gemling guides imported 12:45:22 UTC 12-15 vanished at its 12:45:38 save). Wait until no run is active."""
    import shutil, subprocess, time
    if not shutil.which("pgrep"):
        return
    import os
    mine, pid = set(), os.getpid()      # prov_sync itself runs import-files: never wait for our own parents
    while pid > 1:
        mine.add(pid)
        try:
            pid = int(Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            break
    while True:
        r = subprocess.run(["pgrep", "-f", "[p]rov_sync.sh"], capture_output=True, text=True)
        sync = {int(x) for x in r.stdout.split()}
        if not sync or sync & mine:     # none running, or prov_sync is our caller (it waits for nothing: as before)
            return
        time.sleep(10)


def import_files(directory: str) -> None:
    _wait_prov_sync()
    d = _load()
    for f in sorted(Path(directory).glob("*.json")):
        r = json.loads(f.read_text())
        req, res = json.loads(r["request"]), json.loads(r["result"])
        s = req["spec"]
        key = f"{s['skill']} | {s['ascendancy']} | {'Quarterstaff' if s.get('weapon_subtype') == 'Warstaff' else s['weapon_type']}"
        if d["builds"].get(key, {}).get("job") == r["id"]:
            continue
        old = d["builds"].get(key, {})
        if old.get("status") == "imported" and _ev(old.get("engine")) > _ev(r["engine_version"]):
            continue   # never swap a guide for one from an older engine (pc-own10's 12-11.6 Bloodmoon files, 12-12)
        _live_sql("import sqlite3,json,sys;r=json.load(sys.stdin);c=sqlite3.connect('/data/jobs.sqlite3');"
                  "c.execute('insert or replace into jobs ('+','.join(r)+') values ('+','.join('?'*len(r))+')',list(r.values()));"
                  "c.commit();print('ok')", json.dumps(r))
        end = [x for x in res["stages"] if x.get("stage") == "end"]
        e = end[0] if end else {}
        d["builds"][key] = {"spec": s, "source": req.get("source") or "provisional", "job": r["id"], "status": "imported",
                            "link": f"/?b={r['id']}", "engine": r["engine_version"],
                            "data": r["pob_version"].replace("provisional: ", ""),
                            "boss_dps": round(e.get("boss_dps") or e.get("dps") or 0),
                            "clear_dps": round(e.get("clear_dps") or (e.get("clear") if isinstance(e.get("clear"), (int, float)) else 0) or 0),
                            "ehp": round((e.get("stats") or {}).get("TotalEHP") or 0)}
        print(f"{key}: imported, boss {d['builds'][key]['boss_dps']:,}")
    _save(d)


def status() -> None:
    for key, b in _load()["builds"].items():
        print(f"{b.get('status'):9} {key}  {b.get('link') or b['job']}  boss {b.get('boss_dps')}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["submit-theory"]:
        submit_theory(int(a[a.index("--n") + 1]) if "--n" in a else 10)
    elif a[:1] == ["submit"]:
        s = json.loads(Path(a[1]).read_text())
        dd = _load()
        submit(s, f"{s['skill']} | {s['ascendancy']} | {s['weapon_type']}", s.get("source", "provisional"), dd)
        _save(dd)
    elif a[:1] == ["import"]:
        do_import()
    elif a[:1] == ["local-guides"]:
        local_guides(a[1], a[2], a[3], int(a[a.index("--workers") + 1]) if "--workers" in a else 3,
                     a[a.index("--skip") + 1].split(",") if "--skip" in a else None)
    elif a[:1] == ["import-files"]:
        import_files(a[1])
    else:
        status()
