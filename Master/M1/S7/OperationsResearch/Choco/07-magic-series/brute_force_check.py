"""Magic series: the model's solutions against a brute force over small n.

Kept beside the model so the result its step page reports can be rerun:

    python brute_force_check.py
"""
import time, itertools
from magic_series import MagicSeriesPychoco
def is_magic(s):
    return all(s.count(i) == s[i] for i in range(len(s)))
# brute force for small n, independent of the model
for n in range(1, 9):
    brute = [list(t) for t in itertools.product(range(n), repeat=n) if is_magic(list(t))]
    got = MagicSeriesPychoco(n).sol_enumeration()
    print(n, "model", len(got), "brute", len(brute), "same set:", sorted(got) == sorted(brute))
for n in (20, 50, 100, 200):
    t = time.time(); sols = MagicSeriesPychoco(n).sol_enumeration()
    print(n, "solutions", len(sols), "all magic:", all(is_magic(s) for s in sols), f"{time.time()-t:.2f}s")
