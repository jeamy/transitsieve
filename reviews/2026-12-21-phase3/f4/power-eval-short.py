"""scripts/power_phase3.py unchanged, with another number of batches: argv = batches, then the script's own options."""
import sys, runpy, importlib.util
import numpy as np
n = int(sys.argv.pop(1))
spec = importlib.util.spec_from_file_location("pp", "scripts/power_phase3.py"); m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.BATCHES = n
m.SIGNS = np.array([[1 if (k >> i) & 1 else -1 for i in range(n)] for k in range(2 ** n)])
sys.exit(m.main())
