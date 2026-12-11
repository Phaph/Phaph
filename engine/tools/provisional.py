"""Provisional 1.0 guides (Kyle 2026-12-11: "as you create builds today I want to see them ... all new builds, theory
or not, have the Whetstone build page"). Builds made before PoB's real 1.0 release get a full Whetstone guide on a
separate builder app (container `prov`, port 8002: our engine on provisional 1.0 data), then the finished job is copied
into the live site's job database labelled game_patch "1_0_provisional", so /?b=<id> opens it on the live site. The
guide page says it is provisional (index.html). /top-builds links them (tools/top_builds.py reads LIST).

  python engine/tools/provisional.py submit-theory [--n 10]     theory rows of /top-builds -> guide jobs on prov
  python engine/tools/provisional.py submit SPEC.json           one spec ({"class", "ascendancy", "skill", "weapon_type", ...})
  python engine/tools/provisional.py import                     copy finished prov jobs into the live DB
  python engine/tools/provisional.py status

Data label for each builder is in DATA (what the numbers rest on); a new builder (own10) gets its own entry.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIST = ROOT / "engine" / "data" / "breaker" / "provisional_1_0.json"
PROV = "http://127.0.0.1:8002"
LIVE_CONTAINER = "phaph-app-1"
PROV_CONTAINER = "prov"
PATCH_LABEL = "1_0_provisional"
DATA = "PoB 0.23.1 (0.5 game data) with our 1.0 patch-notes changes applied; before PoB's 1.0 release"


def _load() -> dict:
    return json.loads(LIST.read_text()) if LIST.exists() else {"builds": {}}


def _save(d: dict) -> None:
    d["updated"] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    LIST.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def _post(path: str, body: dict) -> dict:
    req = urllib.request.Request(PROV + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def _get(path: str) -> dict:
    with urllib.request.urlopen(PROV + path, timeout=60) as r:
        return json.loads(r.read())


def spec_for(cls: str, asc: str, skill: str, weapon: str) -> dict:
    s = {"name": f"{skill} {asc}", "class": cls, "ascendancy": asc, "skill": skill, "weapon_type": weapon,
         "support_slots": 5}
    if weapon == "Quarterstaff":   # PoB calls it a Staff of subtype Warstaff (weapon_finalists.pick_rows)
        s.update(weapon_type="Staff", weapon_subtype="Warstaff")
    return s


def submit(spec: dict, key: str, source: str, d: dict) -> None:
    if key in d["builds"] and d["builds"][key].get("status") != "failed":
        print(f"{key}: already {d['builds'][key].get('status')}")
        return
    job = _post("/guides", {"spec": spec})
    d["builds"][key] = {"spec": spec, "source": source, "job": job["id"], "status": job["status"], "data": DATA,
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


def _live_sql(script: str, payload: str) -> str:
    return subprocess.run(["docker", "exec", "-i", LIVE_CONTAINER, "python", "-c", script], input=payload, text=True,
                          capture_output=True, check=True).stdout


def do_import() -> None:
    d = _load()
    for key, b in d["builds"].items():
        if b.get("status") == "imported":
            continue
        job = _get(f"/jobs/{b['job']}")
        b["status"] = job["status"]
        if job["status"] != "done":
            print(f"{key}: {job['status']}")
            continue
        row = subprocess.run(["docker", "exec", PROV_CONTAINER, "python", "-c",
                              "import sqlite3,json,sys;c=sqlite3.connect('/data/jobs.sqlite3');c.row_factory=sqlite3.Row;"
                              f"print(json.dumps(dict(c.execute('select * from jobs where id=?',('{b['job']}',)).fetchone())))"],
                             capture_output=True, text=True, check=True).stdout
        r = json.loads(row)
        r.update(game_patch=PATCH_LABEL, pob_version="provisional: " + DATA, client="provisional")
        _live_sql("import sqlite3,json,sys;r=json.load(sys.stdin);c=sqlite3.connect('/data/jobs.sqlite3');"
                  "c.execute('insert or replace into jobs ('+','.join(r)+') values ('+','.join('?'*len(r))+')',list(r.values()));"
                  "c.commit();print('ok')", json.dumps(r))
        end = [s for s in json.loads(r["result"])["stages"] if s.get("stage") == "end"]
        b.update(status="imported", link=f"/?b={b['job']}", engine=r["engine_version"],
                 boss_dps=round(end[0].get("boss_dps") or end[0].get("dps") or 0) if end else None,
                 clear_dps=round(end[0].get("clear_dps") or (end[0].get("clear") if isinstance(end[0].get("clear"), (int, float)) else 0) or 0) if end else None,
                 ehp=round((end[0].get("stats") or {}).get("TotalEHP") or 0) if end else None)
        print(f"{key}: imported, boss {b['boss_dps']:,}")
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
    else:
        status()
