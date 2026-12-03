"""Re-score saved builds on whatever PoB this process runs (POB_VENDOR, PATCH_FILE), gear and gems fixed.

condition_scan --base-only builds each skill on one PoB's own data, so between PoB versions the gear differs too (bases,
mod pools, weapon type names): a damage diff then mixes our gem reading with everything else. Here the builds are made
once (condition_scan run --base-only --xml-dir D) and every PoB loads the same XML: only the game's numbers differ.

  python tools/patch_dps.py run --xml-dir D --out scan.json   (same format as condition_scan: grade / diff read it)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))


def run(xml_dir: Path, out: Path) -> None:
    import generate as g
    from condition_scan import code_stamp
    from optimize import total_dps
    from pob import PoB

    res = {"code": code_stamp(), "skills": {}}
    with PoB() as p:
        res["pob"], res["patched"] = getattr(p, "version", None), p.patched
        for f in sorted(xml_dir.glob("*.xml")):
            rec = {"error": None, "gains": {}}
            try:
                p.load_xml(f.read_text(encoding="utf-8"))
                rec["dps"] = round(total_dps(p.calc(g.FIELDS)))
            except Exception as e:  # noqa: BLE001 - one build must not stop the run
                rec["error"] = f"{type(e).__name__}: {e}"
            res["skills"][f.stem.replace("_", " ")] = rec
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(res['skills'])} builds, {sum(1 for r in res['skills'].values() if r['error'])} errors -> {out}")


if __name__ == "__main__":
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    if sys.argv[1:2] == ["run"]:
        run(Path(arg("--xml-dir")), Path(arg("--out")))
    else:
        print(__doc__)
