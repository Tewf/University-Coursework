"""The reports' iterative dynamic program and RecoverCuts, transcribed, each
returning the trace a scene replays: one record per (i, j) step of the inner
loop, then one per step of the reconstruction. No drawing here, so a scene
cannot show a step the algorithm did not take.

Both report versions run the same loop (final report, Algorithms 1 and 2;
first report, Algorithm 1). They state the sellability test differently, as
g(j, i) or as P[i] > P[j] (Lemma 1), so a step carries both readings.
Indices follow the reports: segments A[1..N], borders and prefixes 0..N."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product


@dataclass
class Step:
    """One pass of the inner loop: the last piece is A[j+1..i]."""
    i: int
    j: int
    ones: int
    zeros: int
    sells: bool
    gain: int          # g(j, i): i - j if the piece sells, 0 otherwise
    candidate: int     # dp[j] + g(j, i)
    best_before: int   # dp[i] when the step starts
    accepted: bool     # candidate >= dp[i], so dp[i] and cut[i] change


@dataclass
class Back:
    """One pass of the RecoverCuts loop, from border i back to j = cut[i]."""
    i: int
    j: int
    appended: bool     # j > 0, so j is a real cut
    cuts: list         # the list after this pass, before the final reverse


@dataclass
class Run:
    stick: str
    A: list
    P: list
    dp: list
    cut: list
    steps: list
    back: list
    cuts: list


def parse(stick: str) -> list:
    """'1001' -> [None, 1, 0, 0, 1], so that A[k] reads as in the pseudocode."""
    return [None] + [int(ch) for ch in stick]


def prefix(A: list) -> list:
    """P[0..N]: sweet minus sour among the first k segments."""
    P = [0]
    for a in A[1:]:
        P.append(P[-1] + (1 if a == 1 else -1))
    return P


def run(stick: str) -> Run:
    """The forward pass, then RecoverCuts, exactly as the pseudocode orders them."""
    A, n = parse(stick), len(stick)
    P = prefix(A)
    dp, cut, steps = [0] * (n + 1), [0] * (n + 1), []
    for i in range(1, n + 1):
        ones = zeros = 0
        for j in range(i - 1, -1, -1):
            if A[j + 1] == 1:
                ones += 1
            else:
                zeros += 1
            sells = ones > zeros
            assert sells == (P[i] > P[j])  # Lemma 1 of the first report
            gain = i - j if sells else 0
            candidate, before = dp[j] + gain, dp[i]
            accepted = candidate >= dp[i]
            if accepted:
                dp[i], cut[i] = candidate, j
            steps.append(Step(i, j, ones, zeros, sells, gain, candidate, before, accepted))
    back, cuts, i = [], [], n
    while i > 0:
        j = cut[i]
        if j > 0:
            cuts.append(j)
        back.append(Back(i, j, j > 0, list(cuts)))
        i = j
    cuts.reverse()
    return Run(stick, A, P, dp, cut, steps, back, cuts)


def brute_force(stick: str) -> int:
    """Every set of inner borders, every piece judged: the reference oracle."""
    n, best = len(stick), 0
    for chosen in product((0, 1), repeat=n - 1):
        start, total = 0, 0
        for k in range(1, n + 1):
            if k == n or chosen[k - 1]:
                piece = stick[start:k]
                if piece.count("1") > piece.count("0"):
                    total += len(piece)
                start = k
        best = max(best, total)
    return best


def partition_value(stick: str, cuts: list) -> int:
    """What the returned cuts actually sell."""
    borders, total = [0] + cuts + [len(stick)], 0
    for a, b in zip(borders, borders[1:]):
        piece = stick[a:b]
        if piece.count("1") > piece.count("0"):
            total += len(piece)
    return total


if __name__ == "__main__":
    for n in range(1, 12):
        for bits in product("01", repeat=n):
            s = "".join(bits)
            r = run(s)
            assert r.dp[n] == brute_force(s) == partition_value(s, r.cuts), s
    r = run("1001100011001")  # the reports' running example, table of section 2
    assert r.dp == [0, 1, 1, 1, 2, 5, 5, 5, 5, 6, 8, 8, 8, 10]
    assert r.cut == [0, 0, 1, 1, 3, 0, 5, 5, 5, 8, 3, 8, 10, 8]
    assert r.cuts == [5, 8]
    assert run("100110001010001").dp[-1] == 9 and run("0010111101100000").dp[-1] == 13
    print("model checked: every stick up to N = 11, the report table, both samples")
