"""Notes day: PoB's exact current text for a changes-file line (a "replace" old text must match PoB's line exactly).

  python tools/patch_lookup.py unique "Hyrri's Ire"      every line of the unique, as PoB stores it
  python tools/patch_lookup.py passive "Ice Storm"       the node's lines and the mods PoB reads from them
  python tools/patch_lookup.py gem Comet                 stat sets, constant stats, level 1 / 20 numbers
Names are matched case-blind; a unique name may be a prefix. Prints "not in PoB" when nothing matches (a new 1.0
item / node / gem: the line goes under "_not_expressed").
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def lookup(kind: str, name: str) -> str:
    from pob import PoB
    os.environ.pop("PATCH_FILE", None)   # the game as PoB has it, not a half-written changes file
    with PoB() as p:
        if kind == "unique":
            hits = [u for u in p.list_uniques() if u["name"].lower().startswith(name.lower())]
            return "\n\n".join(u["raw"] for u in hits) or f"not in PoB: unique {name}"
        if kind == "passive":
            nodes = p.send("node_debug", name=name)["nodes"]
            if not nodes:
                return f"not in PoB: passive {name} (exact node name, case matters)"
            return "\n".join(f"{n['where']}:\n  lines: {n['sd']}\n  mods:  {n['mods']}" for n in nodes)
        if kind == "gem":
            g = p.send("gem_dump", keys=[name])["gems"]
            return json.dumps(g, indent=1) if g else f"not in PoB: gem {name}"
    return __doc__


if __name__ == "__main__":
    a = sys.argv[1:]
    print(lookup(a[0], a[1]) if len(a) == 2 else __doc__)
