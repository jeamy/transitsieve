"""The machine's limits for local runs: half the cores, 80 % of their time (limits.py)."""

import os
import subprocess
import sys
import time

from transitsieve import limits


def test_a_run_uses_at_most_half_the_cores():
    allowed = os.sched_getaffinity(0)
    use = limits.cores()
    assert set(use) <= allowed and len(use) == max(1, int(len(allowed) * 0.5))
    assert limits.max_workers() == len(use)


def test_the_throttle_holds_a_busy_process_to_its_share():
    child = subprocess.Popen([sys.executable, "-c", "while True: pass"])
    try:
        time.sleep(0.2)
        def cpu() -> float:
            fields = open(f"/proc/{child.pid}/stat").read().rsplit(")", 1)[1].split()
            return (int(fields[11]) + int(fields[12])) / os.sysconf("SC_CLK_TCK")
        with limits.Throttle(lambda: [child.pid], share=0.5, period_s=0.05):
            c0, t0 = cpu(), time.monotonic()
            time.sleep(2.0)
            share = (cpu() - c0) / (time.monotonic() - t0)
        assert 0.3 < share < 0.65, share
        # stopped processes are continued when the throttle ends
        c1 = cpu()
        time.sleep(0.5)
        assert cpu() - c1 > 0.3
    finally:
        child.kill()
        child.wait()


def test_the_rule_is_the_default_and_lifted_only_by_the_variable():
    code = "from transitsieve import limits; print(limits.CORE_SHARE, limits.CPU_SHARE, len(limits.cores()))"
    env = {k: v for k, v in os.environ.items() if k != "TRANSITSIEVE_UNLIMITED"}
    n = len(os.sched_getaffinity(0))
    held = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True).stdout.split()
    assert held == ["0.5", "0.8", str(max(1, int(n * 0.5)))]
    free = subprocess.run([sys.executable, "-c", code], env=env | {"TRANSITSIEVE_UNLIMITED": "1"},
                          capture_output=True, text=True, check=True).stdout.split()
    assert free == ["1.0", "1.0", str(n)]
    part = subprocess.run([sys.executable, "-c", code], env=env | {"TRANSITSIEVE_UNLIMITED": "1", "TRANSITSIEVE_CPU_SHARE": "0.9"},
                          capture_output=True, text=True, check=True).stdout.split()
    assert part == ["1.0", "0.9", str(n)]
    ignored = subprocess.run([sys.executable, "-c", code], env=env | {"TRANSITSIEVE_CPU_SHARE": "1.0"},
                             capture_output=True, text=True, check=True).stdout.split()
    assert ignored == held
