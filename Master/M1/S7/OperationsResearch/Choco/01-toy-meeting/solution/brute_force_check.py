"""Brute-force check for the toy meeting: every schedule the statement allows.

    python brute_force_check.py
"""
# Brute force over start hours 8..12 for A, B, C, D, straight from the statement.
from itertools import product
found = []
for a, b, c, d in product(range(8, 13), repeat=4):
    if len({a, b, c, d}) < 4: continue            # one room: no overlap
    if a + 1 > 10 or c + 1 > 11: continue          # deadlines
    if not c + 1 <= b: continue                    # C before B
    if (d - (b + 1)) not in (1, 2): continue       # 1 or 2 hours break between B and D
    found.append([h - 7 for h in (a, b, c, d)])    # back to slots 1..5
print("brute-force schedules (slots):", found)
