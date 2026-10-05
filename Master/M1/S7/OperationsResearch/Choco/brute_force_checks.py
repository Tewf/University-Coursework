"""Brute-force checks for Choco exercises 02, 03, 05 and 06.

Each model's answers are recomputed by plain enumeration, written apart from
the model, so a modelling mistake cannot confirm itself. Run from anywhere:

    python brute_force_checks.py
"""
import sys
from itertools import permutations
from pathlib import Path

C = str(Path(__file__).resolve().parent)

def lines(sq):
    n = len(sq)
    rows = [sum(r) for r in sq]
    cols = [sum(sq[i][j] for i in range(n)) for j in range(n)]
    return rows + cols + [sum(sq[i][i] for i in range(n)), sum(sq[i][n-1-i] for i in range(n))]

def standard(sq):
    n = len(sq)
    return sq[0][0] < min(sq[0][n-1], sq[n-1][0], sq[n-1][n-1]) and sq[0][1] < sq[1][0]

def uses_1_to_n2(sq):
    n = len(sq)
    return sorted(v for r in sq for v in r) == list(range(1, n*n+1))

# 02 magic square
sys.path.insert(0, C + "/02-magic-square/solution"); from magic_square import MagicSquarePychoco
for n in (3, 4):
    sols = MagicSquarePychoco(n).sol_enumeration()
    ok = all(uses_1_to_n2(s) and standard(s) and len(set(lines(s))) == 1 and lines(s)[0] == n*(n*n+1)//2 for s in sols)
    print(f"02 order {n}: {len(sols)} squares, distinct: {len({str(s) for s in sols})}, all pass check: {ok}")
# brute force order 3 independently of the model
bf = [p for p in permutations(range(1, 10)) if (lambda s: len(set(lines(s))) == 1 and standard(s))([list(p[0:3]), list(p[3:6]), list(p[6:9])])]
print("02 order 3 brute force:", len(bf), bf)

# 03 ABCDE
sys.path.insert(0, C + "/03-abcde/solution"); from abcde import ABCDE
pb = ABCDE(); found = []
while (s := pb.next_solution()) is not None: found.append(s)
for A, B, Cc, D, E in found:
    x = int(f"{A}{B}{Cc}{D}{E}"); y = int(f"{E}{D}{Cc}{B}{A}")
    print(f"03 model: {x} * 4 = {4*x}, reversed {y}, equal: {4*x == y}, distinct digits: {len({A,B,Cc,D,E}) == 5}")
print("03 model solution count:", len(found))
bf = [x for x in range(0, 100000) if len(set(f"{x:05d}")) == 5 and 4 * x == int(f"{x:05d}"[::-1])]
print("03 brute force over 00000..99999:", bf)

# 05 Sujiko
sys.path.insert(0, C + "/05-sujiko/solution"); from sujiko import Sujiko
pz = Sujiko(); sols = []
while (s := pz.next_solution()) is not None: sols.append(s)
g = [sols[0][0:3], sols[0][3:6], sols[0][6:9]]
quads = [g[0][0]+g[0][1]+g[1][0]+g[1][1], g[0][1]+g[0][2]+g[1][1]+g[1][2], g[1][0]+g[1][1]+g[2][0]+g[2][1], g[1][1]+g[1][2]+g[2][1]+g[2][2]]
print("05 model solutions:", len(sols), "quadrant sums:", quads, "uses 1..9:", sorted(sols[0]) == list(range(1, 10)), "SW, SE:", g[2][0], g[2][2])
bf = []
for p in permutations(range(1, 10)):
    q = [p[0]+p[1]+p[3]+p[4], p[1]+p[2]+p[4]+p[5], p[3]+p[4]+p[6]+p[7], p[4]+p[5]+p[7]+p[8]]
    if q == [10, 21, 18, 20] and p[6] == 8 and p[8] == 7: bf.append(p)
print("05 brute force:", bf)

# 06 heterosquare
sys.path.insert(0, C + "/06-heterosquare/solution"); from heterosquare import HeteroSquarePychoco
sols = HeteroSquarePychoco(3).sol_enumeration()
ok = all(uses_1_to_n2(s) and standard(s) and len(set(lines(s))) == 8 for s in sols)
print(f"06 order 3: {len(sols)} squares, distinct: {len({str(s) for s in sols})}, all pass check: {ok}")
bf = sum(1 for p in permutations(range(1, 10)) if (lambda s: len(set(lines(s))) == 8 and standard(s))([list(p[0:3]), list(p[3:6]), list(p[6:9])]))
print("06 order 3 brute force over 9! permutations:", bf)
print("06 order 2:", len(HeteroSquarePychoco(2).sol_enumeration()))
