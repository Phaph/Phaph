"""Data for the Lodestone page's charts: api/static/lodestone/visuals.json (a static file Cloudflare Pages serves).

    python tools/lodestone_visuals.py          # rewrite the file from the committed Breaker results

Reads only committed full-build results, never recomputes:
  - leads: data/breaker/lead_builds_1205/ (unpatched 0.5, 12-05) and lead_builds_1_0/ (patched 1.0 notes, 12-07),
    each lead's clear / boss DPS beside its baseline; status from leads.json
  - patch: every build in those files (lead side and named baseline) before vs after the 1.0 changes file
  - theories: data/breaker/theories_1_0/ + theories_1_0_srv/ (patched), each vs its usual pick
  - weapons: data/breaker/finalists_1_0.json, best full builds per weapon type (patched)
Run it after any of those change, then commit the JSON (the page reads it on load).
"""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "data" / "breaker"
OUT = ROOT.parent / "api" / "static" / "lodestone" / "visuals.json"


def _end(path: Path) -> dict | None:
    d = json.loads(path.read_text(encoding="utf-8"))
    e = (d.get("stages") or {}).get("end") or {}
    if not e.get("clear") and not e.get("boss_dps"):
        return None
    base = (e.get("baseline") or {}).get("now") or {}
    return {"lead": d.get("lead"), "name": (d.get("spec") or {}).get("name"), "vs": d.get("vs"),
            "clear": e.get("clear") or 0, "boss": e.get("boss_dps") or 0,
            "base_clear": base.get("clear") or 0, "base_boss": base.get("boss_dps") or 0,
            "supports": e.get("supports") or []}


def _dir(name: str) -> dict:
    out = {}
    for f in sorted((B / name).glob("*.json")):
        r = _end(f)
        if r:
            out[f.stem] = r
    return out


def build() -> dict:
    status = {l["name"]: l["status"] for l in json.loads((B / "leads.json").read_text(encoding="utf-8"))["leads"]}
    old, new = _dir("lead_builds_1205"), _dir("lead_builds_1_0")
    leads = []
    for k, n in new.items():
        o = old.get(k)
        if not o:
            continue
        leads.append({"lead": n["lead"], "status": status.get(n["lead"]), "vs": n["vs"] or "the same build without it",
                      "before": {x: o[x] for x in ("clear", "boss", "base_clear", "base_boss")},
                      "after": {x: n[x] for x in ("clear", "boss", "base_clear", "base_boss")}})
    # Before / after the patch for every distinct build: the lead side, and a named baseline (vs) too.
    patch = {}
    for k, n in new.items():
        o = old.get(k)
        if not o:
            continue
        patch.setdefault(n["name"], {"build": n["name"], "clear": [o["clear"], n["clear"]], "boss": [o["boss"], n["boss"]]})
        if n["vs"]:
            patch.setdefault(n["vs"], {"build": n["vs"], "clear": [o["base_clear"], n["base_clear"]],
                                       "boss": [o["base_boss"], n["base_boss"]]})
    # A build identical to the digit before and after wasn't rebuilt on the patched game (Ice Shot Deadeye, 12-08): drop it
    patch = {k: v for k, v in patch.items() if v["clear"][0] != v["clear"][1] or v["boss"][0] != v["boss"][1]}
    theories = [{"lead": r["lead"], "vs": r["vs"], "clear": r["clear"], "boss": r["boss"], "base_clear": r["base_clear"],
                 "base_boss": r["base_boss"], "supports": r["supports"]}
                for r in list(_dir("theories_1_0").values()) + list(_dir("theories_1_0_srv").values())]
    fin = json.loads((B / "finalists_1_0.json").read_text(encoding="utf-8"))
    weapons = []
    for w, rec in fin["weapons"].items():
        for key, f in (rec.get("finalists") or {}).items():
            if not f.get("boss_dps"):
                continue
            skill = key.split(" | ")[0]
            src = f.get("boss_sources") or []
            own = sum(x["share"] for x in src if x["name"] == skill or x["name"].startswith("Best "))
            top = max((x for x in src if x["name"] != skill and not x["name"].startswith("Best ")),
                      key=lambda x: x["share"], default=None)
            weapons.append({"build": key.replace(" | ", " "), "weapon": w, "clear": f.get("clear") or 0,
                            "boss": f["boss_dps"],
                            "really": top["name"] if src and own < 0.5 and top else None})
    weapons.sort(key=lambda r: -r["clear"])
    return {"made": date.today().isoformat(), "game": "PoE 2 1.0 notes applied to Path of Building 0.23.1 (estimates)",
            "patch": sorted(patch.values(), key=lambda r: -(r["boss"][1] / max(r["boss"][0], 1))),
            "leads": leads, "theories": theories, "weapons": weapons}


if __name__ == "__main__":
    data = build()
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{OUT}: {len(data['patch'])} builds before/after, {len(data['leads'])} leads, "
          f"{len(data['theories'])} theories, {len(data['weapons'])} weapon builds", file=sys.stderr)
