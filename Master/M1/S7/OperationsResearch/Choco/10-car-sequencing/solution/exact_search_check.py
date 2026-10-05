"""Car sequencing: an exact search written without the solver, to confirm infeasibility.

Kept beside the model so the result its step page reports can be rerun:

    python exact_search_check.py <seconds> <instance>...
"""
# Independent exact search, no solver: place cars left to right, check each window
# when it completes, and remember dead states (remaining demand, last q_max-1 cars).
import sys, time
from car_seq_instance import CarSeqInstance
from pathlib import Path

HERE = Path(__file__).resolve().parent  # instances/ sits beside this script
sys.setrecursionlimit(100000)
def search(path, budget_s):
    d=CarSeqInstance(path)
    n,K,O=d.getNbCars(),d.getNbClasses(),d.getNbOptions()
    req=[[1 if d.isOptionOInClassk(o,k) else 0 for o in range(O)] for k in range(K)]
    look=max(d.block)-1
    left=list(d.demand); seq=[]; seen=set(); t0=time.time()
    def ok_last():
        i=len(seq)
        for o in range(O):
            q=d.block[o]
            s=sum(req[c][o] for c in seq[max(0,i-q):i])
            if s>d.maxPerBlock[o] or (i>=q and s<d.minPerBlock[o]): return False
        return True
    def dfs():
        if time.time()-t0>budget_s: raise TimeoutError
        if len(seq)==n: return True
        key=(tuple(left),tuple(seq[-look:]))
        if key in seen: return False
        for k in range(K):
            if left[k]>0:
                left[k]-=1; seq.append(k)
                if ok_last() and dfs(): return True
                seq.pop(); left[k]+=1
        seen.add(key); return False
    try:
        r=dfs(); return ("feasible" if r else "infeasible"), (seq if r else None), time.time()-t0
    except TimeoutError:
        return "unknown", None, time.time()-t0
for name in sys.argv[2:]:
    print(name, *search(str(HERE / "instances" / f"lib-car_sequencing-{name}.car"), float(sys.argv[1]))[::2])
