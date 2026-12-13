"""12-13: a PoB rule warning another group causes must not veto every support of the main skill (two trigger setups
each with Atalui's Bloodletting gave Bonestorm Uber stages 0 supports), but a lineage gem already over stays out."""
from optimize import new_warning

W = "lineageSupportGemLimitWarning: Atalui's Bloodletting 1"


def test_old_warning_does_not_veto():
    assert not new_warning({"warnings": [W]}, [W], ("Concentrated Area",))


def test_new_warning_vetoes():
    assert new_warning({"warnings": [W]}, [], ("Atalui's Bloodletting",))


def test_lineage_gem_already_over_stays_out():
    assert new_warning({"warnings": [W]}, [W], ("Atalui's Bloodletting", "Hourglass"))


def test_no_warnings():
    assert not new_warning({"warnings": []}, [], ("Hourglass",))
