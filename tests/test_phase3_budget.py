import pytest

from transitsieve.phase3 import budget
from transitsieve.records import RecordStore


def _calls(store, run, batch, usd):
    store.put("ArmBPlan", f"B/{run}", {"run": run, "batch": batch})
    store.put("ArmBCall", f"B/{run}/0", {"run": f"B/{run}", "usd": usd})


def test_only_evaluation_batches_are_held_to_the_cap():
    assert budget.method_of("tess-0-e3") == "tess-0" and budget.method_of("tess-2-r1") == "tess-2"
    assert budget.method_of("t3dev-1") is None and budget.method_of("p2-1") is None


def test_the_cap_counts_the_methods_own_runs_and_refuses_a_subscription(tmp_path):
    store = RecordStore(tmp_path)
    _calls(store, "a", "tess-0-e1", 30.0)
    _calls(store, "b", "tess-2-e1", 30.0)  # another method's batches do not count
    _calls(store, "c", "t3dev-1", 30.0)  # nor development batches
    assert budget.admit(store, batch="tess-0-e2", run="B/x", reserve_usd=4.0, subscription=False)["spent_usd"] == 30.0
    with pytest.raises(budget.BudgetStop, match="cap"):
        budget.admit(store, batch="tess-0-e2", run="B/x", reserve_usd=10.5, subscription=False)
    with pytest.raises(budget.BudgetStop, match="API key"):
        budget.admit(store, batch="tess-0-e2", run="B/x", reserve_usd=1.0, subscription=True)
