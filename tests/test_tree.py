"""Passive tree data for the website's viewer (engine/tree.py), from PoB's bundled tree."""
import math

import pytest

from tree import TREE_DIR, compact, default_version, versions


def test_tree_compacts_and_positions_make_sense():
    t = compact()
    assert t["version"] == default_version() and default_version() in versions()
    assert len(t["nodes"]) > 3000 and len(t["edges"]) > 3000
    # Connected passives sit close together (a wrong group offset puts them thousands of units apart).
    lengths = sorted(math.dist(t["nodes"][str(e[0])][:2], t["nodes"][str(e[1])][:2]) for e in t["edges"]
                     if not t["nodes"][str(e[0])][5] and not t["nodes"][str(e[1])][5])
    assert lengths[len(lengths) // 2] < 600
    kinds = {n[2] for n in t["nodes"].values()}
    assert {"k", "n", "s"} <= kinds
    assert any(len(e) == 5 for e in t["edges"])   # arcs around group centres


def test_lua_only_tree_loads():
    """PoB ships the 1.0 tree as tree.lua only; the viewer must still draw it (no gaps from falling back to 0.5)."""
    lua_only = [v for v in versions() if not (TREE_DIR / v / "tree.json").exists()]
    if not lua_only:
        pytest.skip("this PoB has no lua-only tree")
    t = compact(lua_only[-1])
    assert t["version"] == lua_only[-1] and len(t["nodes"]) > 3000 and len(t["edges"]) > 3000
