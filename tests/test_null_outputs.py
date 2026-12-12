"""PoB's NaN / infinite numbers arrive as JSON null; the client turns them into 0 (broken numbers score zero)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))

from optimize import total_dps, clear_score  # noqa: E402
from pob import _null_outputs_to_zero  # noqa: E402


def test_null_fulldps_scores_like_missing():
    res = {"ok": True, "output": {"FullDPS": None, "TotalDPS": 100.0, "TotalDotDPS": None},
           "rows": [{"id": 1, "output": {"FullDPS": None}}]}
    _null_outputs_to_zero(res)
    assert res["output"] == {"FullDPS": 0, "TotalDPS": 100.0, "TotalDotDPS": 0}
    assert res["rows"][0]["output"]["FullDPS"] == 0
    assert total_dps(res["output"]) == 100.0
    assert clear_score(res["output"]) > 0
