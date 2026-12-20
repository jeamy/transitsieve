from transitsieve.phase3 import decide as d


def test_the_injection_gate_and_the_outcome():
    a = [[f"x{i}" for i in range(30)]] * 2
    b = [[f"x{i}" for i in range(3, 30)] + ["x0", "x1", "x2"], [f"x{i}" for i in range(30)]]
    inj = [{"x0", "x1", "x2"}, {"x0"}]
    g = d.injection_gate(a, b, inj)
    assert g == {"d": [-3, 0], "passed": False}
    assert d.outcome({"passed": True}, g) == "keep A"
    assert d.outcome({"passed": True}, {"passed": True}) == "adopt B"
    assert d.outcome({"passed": False}, {"passed": True}) == "keep A"
