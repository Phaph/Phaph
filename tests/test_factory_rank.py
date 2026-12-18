"""factory --rank boss (12-18, task 75): pick skills by the search's boss DPS, not the clear-weighted score."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine" / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))

from factory import by_rank, pick  # noqa: E402

ROWS = [  # Deadeye's real search rows (factory_026, 12-17), in score order
    {"skill": "Bonestorm", "weapon_type": "Wand", "score": 2192e3, "dps": 1729e3, "boss": 1729e3},
    {"skill": "Bonestorm", "weapon_type": "Staff", "score": 2040e3, "dps": 1610e3, "boss": 1610e3},
    {"skill": "Rain of Arrows", "weapon_type": "Bow", "score": 993e3, "dps": 455e3, "boss": 455e3},
    {"skill": "Living Bomb", "weapon_type": "Wand", "score": 950e3, "dps": 1100e3, "boss": None},
]


def test_score_order_unchanged():
    assert [r["skill"] for r in pick(by_rank(ROWS), 2)] == ["Bonestorm", "Rain of Arrows"]


def test_boss_order_skips_clear_only_skill():
    assert [r["skill"] for r in pick(by_rank(ROWS, "boss"), 2)] == ["Bonestorm", "Living Bomb"]


def test_boss_order_is_stable_and_copies():
    out = by_rank(ROWS, "boss")
    assert out is not ROWS and [r["weapon_type"] for r in out[:2]] == ["Wand", "Staff"]
