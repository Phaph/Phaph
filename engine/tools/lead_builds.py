"""Leads to full builds (Breaker roadmap, task 16): each Lodestone lead with a `build` entry becomes a full Whetstone
stage guide built around its pieces, saved with its PoB code, so a lead comes with a complete build.

A lead's `build` (engine/data/breaker/leads.json):
    {"job": "<job id of the build the lead was found on>" (or "spec": {class, ascendancy, skill, weapon_type, ...}),
     "anchor_unique": "...", "anchor_support": "...", "anchor_keystone": "...", "combo": true, "stages": ["end"]}
combo: the combo finder's best setup for the skill (generate.combo_for: Armour Broken), played as the guide's combo.
The job's spec (class, ascendancy, skill, weapon) comes from the site's job database; the anchors make the guide
wear the unique / take the keystone / keep the support at every stage that can (anchors.py). The saved job's own
stage was the first baseline, but it ran on an older engine: each lead is also built without its pieces on today's
engine (baseline.now), and the report compares with that.

  python tools/lead_builds.py run --jobs /data/jobs.sqlite3 [--out data/breaker/lead_builds] [--only "Leopold"] [--orders 3] [--workers 3]
      [--leads FILE]   (default data/breaker/leads.json; same format, e.g. data/breaker/calibration_75.json)
  python tools/lead_builds.py report data/breaker/lead_builds
"""
from __future__ import annotations

import json
import os
import re
import sqlite3
import sys
import time
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
LEADS = ENGINE / "data" / "breaker" / "leads.json"
OUT = ENGINE / "data" / "breaker" / "lead_builds"


def pob_version() -> str | None:
    """The PoB version the engine runs (PoB's manifest), None if it can't start."""
    try:
        from pob import PoB
        with PoB() as p:
            return p.version
    except Exception:  # noqa: BLE001
        return None


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")[:60]


def run(db: str, out: Path, only: str | None, orders: int = 3, workers: int = 1, leads_file: Path = LEADS) -> None:
    from path_luck import best_of
    out.mkdir(parents=True, exist_ok=True)
    leads = [l for l in json.loads(leads_file.read_text(encoding="utf-8"))["leads"] if l.get("build")]
    if only:
        leads = [l for l in leads if only.lower() in l["name"].lower()]
    con = sqlite3.connect(db)
    for lead in leads:
        b = lead["build"]
        path = out / f"{slug(lead['name'])}.json"
        if path.exists():
            rec = json.loads(path.read_text(encoding="utf-8"))
            if all("now" in (s.get("baseline") or {}) or s.get("error") for s in rec["stages"].values()):
                continue
            plain = {k: v for k, v in rec["spec"].items() if not k.startswith("anchor_") and k != "combo"}
            for key, s in rec["stages"].items():
                if s.get("error") or "now" in s["baseline"]:
                    continue
                g = best_of(plain, orders, key, workers)   # the same build without the pieces, on today's engine
                s["baseline"]["now"] = {k: g.get(k) for k in ("dps", "boss_dps", "clear", "orders")}
                print(f"{lead['name']} [{key}] baseline now: {g['boss_dps']:,.0f}", flush=True)
            path.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
            continue
        if b.get("spec"):   # written out in the lead (no saved job)
            job = {"spec": dict(b["spec"]), "stages": []}
        else:
            row = con.execute("select result from jobs where id=?", (b["job"],)).fetchone()
            if not row:
                print(f"{lead['name']}: job {b['job']} not in the database", flush=True)
                continue
            job = json.loads(row[0])
        spec = {**job["spec"], **{k: b[k] for k in ("anchor_unique", "anchor_support", "anchor_keystone") if b.get(k)}}
        if isinstance(b.get("combo"), dict):   # a combo written out in the lead (an ailment combo)
            spec["combo"] = dict(b["combo"])
        elif b.get("combo"):   # the combo finder's best setup for this skill (Armour Broken), as plan_build adds it
            from generate import combo_for
            main = {"skill": spec["skill"], "weapon_type": spec["weapon_type"],
                    "weapon_subtype": spec.get("weapon_subtype"), "cls": spec["class"], "ascendancy": spec["ascendancy"]}
            c = combo_for(main, {"_class_unlocked": True})   # Lodestone: any weapon
            if not c:
                print(f"{lead['name']}: no combo for {spec['skill']}", flush=True)
                continue
            spec["combo"] = c
        rec = {"lead": lead["name"], "spec": spec, "stages": {},
               "vs": (b.get("vs_spec") or {}).get("name")}
        for key in b.get("stages") or ["end"]:
            t0 = time.time()
            base = next((s for s in job["stages"] if s.get("stage") == key), {})
            try:
                g = best_of(spec, orders, key, workers)
                plain = {k: v for k, v in spec.items() if not k.startswith("anchor_") and k != "combo"}
                if b.get("vs_spec"):   # a skill lead: the baseline is a popular skill's full build, not the same one
                    plain = dict(b["vs_spec"])
                g0 = best_of(plain, orders, key, workers)   # the same build without the pieces, on today's engine
                rec["stages"][key] = {"dps": g["dps"], "boss_dps": g["boss_dps"], "clear": g.get("clear"), "code": g["code"], "orders": g["orders"],
                                      "supports": g["supports"], "notes": g["notes"],
                                      "stage": g.get("stage"), "spec": g.get("spec"),   # Whetstone handoff (task 82)
                                      "baseline": {"dps": round(base.get("dps") or 0),
                                                   "boss_dps": round(base.get("boss_dps") or 0),
                                                   "now": {k: g0.get(k) for k in ("dps", "boss_dps", "clear", "orders", "code")}},
                                      "seconds": round(time.time() - t0)}
            except Exception as e:  # noqa: BLE001 - one lead must not stop the rest
                rec["stages"][key] = {"error": f"{type(e).__name__}: {e}"}
            print(f"{lead['name']} [{key}]: {rec['stages'][key].get('error') or (rec['stages'][key].get('clear'), rec['stages'][key]['boss_dps'])}", flush=True)
        rec["updated"] = time.strftime("%Y-%m-%d %H:%M")
        rec["patch_file"] = os.environ.get("PATCH_FILE") or None   # which game the numbers are for (Dec 7: patched vs not)
        rec["reveal_gems"] = os.environ.get("REVEAL_GEMS") == "1"
        rec["pob_version"] = pob_version()   # which PoB: our 1.0 export vs PoB's own 1.0 must stay apart
        path.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")


def report(out: Path) -> str:
    lines = ["Lead builds (full Whetstone stage guides built around each lead's pieces):"]
    for p in sorted(out.glob("*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        for key, s in r["stages"].items():
            if s.get("error"):
                lines.append(f"  {r['lead']} [{key}]: {s['error']}")
                continue
            now_rec = s["baseline"].get("now") or {}
            when = "today's engine" if now_rec else "the saved job, an older engine"
            if r.get("vs"):
                when = f"vs {r['vs']}, same engine"
            if r.get("patch_file") or r.get("reveal_gems"):
                when += f"; {r.get('patch_file') or 'unpatched'}{', REVEAL_GEMS' if r.get('reveal_gems') else ''}"
            # The bar is mapping clear (Kyle 2026-12-05); builds saved before then have no clear score: boss as before.
            if s.get("clear") and now_rec.get("clear"):
                gain = s["clear"] / now_rec["clear"] - 1
                bgain = s["boss_dps"] / now_rec["boss_dps"] - 1 if now_rec.get("boss_dps") else 0
                lines.append(f"  {r['lead']} [{key}]: clear {s['clear']:,} vs {now_rec['clear']:,} ({when}: {gain:+.0%}); "
                             f"boss {s['boss_dps']:,} vs {now_rec.get('boss_dps') or 0:,} ({bgain:+.0%}); orders {s.get('orders') or 'ONE'} "
                             f"vs {now_rec.get('orders') or 'ONE'}; supports {', '.join(s['supports'])}")
                continue
            base = now_rec.get("boss_dps") or s["baseline"]["boss_dps"]
            gain = s["boss_dps"] / base - 1 if base else 0
            lines.append(f"  {r['lead']} [{key}]: boss {s['boss_dps']:,} vs {base:,} without the pieces ({when}: {gain:+.0%}; "
                         f"no clear score, built before 2026-12-05); mapping {s['dps']:,}; orders {s.get('orders') or 'ONE'} "
                         f"vs {now_rec.get('orders') or 'ONE'}; supports {', '.join(s['supports'])}")
    return "\n".join(lines)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "run":
        run(a[a.index("--jobs") + 1], Path(a[a.index("--out") + 1]) if "--out" in a else OUT,
            a[a.index("--only") + 1] if "--only" in a else None,
            int(a[a.index("--orders") + 1]) if "--orders" in a else 3,
            int(a[a.index("--workers") + 1]) if "--workers" in a else 1,
            Path(a[a.index("--leads") + 1]) if "--leads" in a else LEADS)
    elif a and a[0] == "report":
        print(report(Path(a[1]) if len(a) > 1 else OUT))
    else:
        print(__doc__)
