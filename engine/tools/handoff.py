"""Lodestone -> Whetstone handoff (task 82): turn a build Lodestone built and tested into a Whetstone guide page.

The Uber Endgame stage is Lodestone's own, unchanged (same gear, tree, gems, numbers); the site builds the other 6
stages around it (Act 1 to Mid Endgame, endgame-first leveling). The result is a normal /?b=<id> link.

Rows need "stage" (the full Uber StageGuide) and "spec": saved by tools/path_luck.best_of since 2026-12-11, so by
weapon_finalists, lead_builds and the 1.0 factory. Older rows (summary + PoB code only) can't be handed off.

  python engine/tools/handoff.py list FILE                       rows in a Lodestone results file that can be handed off
  python engine/tools/handoff.py send FILE "Weapon: Skill | Ascendancy" [--api http://localhost:8000]
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path


def rows(path: Path) -> dict[str, dict]:
    """Every built row with a saved stage, keyed 'Weapon: Skill | Ascendancy' (finalists) or 'lead: stage' (leads)."""
    d = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for w, rec in (d.get("weapons") or {}).items():
        for key, r in (rec.get("finalists") or {}).items():
            out[f"{w}: {key}"] = r
    for asc, rec in (d.get("ascendancies") or {}).items():   # tools/factory.py
        for key, r in (rec.get("finalists") or {}).items():
            out[f"{asc}: {key}"] = r
    for name, rec in (d.get("leads") or {}).items() if isinstance(d.get("leads"), dict) else []:
        for key, r in (rec.get("stages") or {}).items():
            out[f"{name}: {key}"] = r
    return out


def unusable(stage: dict | None) -> str | None:
    """Why a saved Uber stage must not be handed off as-is, or None.
    12-13: rows built before engine 2026-12-12.10 can have 0 supports on the main skill (PoB 1.0's skill-slot warning
    vetoed every support combo): Bonestorm Wand Infernalist / Oracle / Shaman / Titan went live like that."""
    if not stage:
        return "no saved stage"
    if not stage.get("supports"):
        return "main skill has 0 supports (pre-2026-12-12.10 skill-slot bug): build it from scratch"
    return None


def send(row: dict, api: str, source: str) -> dict:
    if not row.get("stage") or not row.get("spec"):
        raise SystemExit("this row has no saved stage + spec (built before the handoff existed): build it again first")
    if unusable(row["stage"]):
        raise SystemExit(f"not handed off: {unusable(row['stage'])}")
    body = json.dumps({"spec": row["spec"], "end_stage": row["stage"], "source": source}).encode()
    req = urllib.request.Request(f"{api}/guides/handoff", data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def main(argv: list[str]) -> None:
    if len(argv) < 2 or argv[0] not in ("list", "send"):
        print(__doc__)
        return
    path = Path(argv[1])
    found = rows(path)
    if argv[0] == "list":
        for k, r in sorted(found.items(), key=lambda kv: -(kv[1].get("boss_dps") or 0)):
            ok = "ready" if r.get("spec") and not unusable(r.get("stage")) else (unusable(r.get("stage")) or "no spec")
            print(f"{k:<55} boss {r.get('boss_dps') or 0:>12,}  clear {r.get('clear') or 0:>12,}  {ok}")
        return
    key = argv[2]
    api = argv[argv.index("--api") + 1] if "--api" in argv else "http://localhost:8000"
    if key not in found:
        raise SystemExit(f"no row {key!r} in {path}")
    job = send(found[key], api, f"Lodestone ({path.name})")
    print(f"guide job {job['id']} ({job['status']}): https://phaphofbuilding.com/?b={job['id']}")


if __name__ == "__main__":
    main(sys.argv[1:])
