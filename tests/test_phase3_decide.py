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


def test_the_gates_hold_for_seven_and_six_batches():
    # deviation 2: the exact batch-swap test over 2^7 and 2^6 sign flips, the other gates as with eight
    from transitsieve.phase2.decide import decide

    def batches(n, gain):
        order = [f"s{i}" for i in range(40)]
        pos = {f"s{i}" for i in range(20, 20 + gain)}
        lifted = [f"s{i}" for i in range(20, 20 + gain)] + [s for s in order if s not in pos]
        return [lifted] * n, [order] * n, [pos] * n

    for n in (7, 6):
        r = decide(*batches(n, 3), min_gain=d.MIN_GAIN, max_batch_loss=d.MAX_BATCH_LOSS)
        assert r["p_permutation"] == 1 / 2 ** n and r["net_gain"] == 3 * n and r["passed"]
        r = decide(*batches(n, 2), min_gain=d.MIN_GAIN, max_batch_loss=d.MAX_BATCH_LOSS)
        assert r["net_gain"] == 2 * n and not r["gates"]["net_gain"] and not r["passed"]
