"""N-queens: solution counts against a brute force, and large boards checked valid.

Kept beside the model so the result its step page reports can be rerun:

    python brute_force_check.py
"""
import itertools, time
from n_queens import NqueensPychoco
def ok(cols):
    n=len(cols)
    return all(cols[i]!=cols[j] and abs(cols[i]-cols[j])!=j-i for i in range(n) for j in range(i+1,n))
def brute(n):
    return sorted(list(p) for p in itertools.permutations(range(n)) if ok(p))
for n in range(1, 10):
    got = NqueensPychoco(n).sol_enumeration()
    b = brute(n)
    print(n, "model", len(got), "brute", len(b), "same set:", sorted(got) == b)
for n in (10, 12):
    t=time.time(); got = NqueensPychoco(n).sol_enumeration()
    print(n, "model", len(got), "all valid:", all(ok(c) for c in got), "%.2fs"%(time.time()-t))
for n in (50, 100, 200):
    q = NqueensPychoco(n); q.solve()
    cols = [row.index(True) for row in q.solution] if q.solution else None
    print(n, "valid board:", cols is not None and ok(cols) and all(sum(r)==1 for r in q.solution))
