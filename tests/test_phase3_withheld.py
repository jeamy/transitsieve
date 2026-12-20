from transitsieve.phase3 import withheld as w


def test_an_event_counts_when_half_its_cadences_are_there():
    d, cad = 2 / 24, 2 / 1440  # a 2 h transit, 60 two-minute cadences
    assert w.covered_events([{"cadences": 30}, {"cadences": 29}, {"cadences": 60}], d, cad) == 2


def test_the_four_outcomes():
    assert w.outcome(0, 1000, 900, 50, None) == "insufficient coverage"
    assert w.outcome(2, 100, 90, 50, None) == "insufficient coverage"  # one sector cannot show 100 ppm at 3 sigma
    assert w.outcome(2, 1000, 900, 50, 1.0) == "reproduced on target"
    assert w.outcome(2, 1000, 900, 50, 5.0) == "plausible neighbouring source"
    assert w.outcome(2, 1000, 60, 50, None) == "covered but missing dip"
    assert w.outcome(2, 1000, -200, 50, None) == "covered but missing dip"


def test_the_shortlist_is_the_union_of_both_arms_first_twenty():
    a = [f"A{i}" for i in range(30)]
    b = [f"A{i}" for i in range(10)] + [f"B{i}" for i in range(20)]
    s = w.shortlist({"A": a, "B": b})
    assert len(s) == 30 and s["A0"] == {"A", "B"} and s["A15"] == {"A"} and s["B0"] == {"B"}
