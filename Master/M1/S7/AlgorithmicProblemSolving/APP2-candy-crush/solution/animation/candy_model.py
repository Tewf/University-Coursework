"""The report's five algorithms, transcribed, each returning its answer and the
trace a scene replays. No drawing here: a scene only shows what these
functions did, so the film cannot show a step the algorithm did not take.

Indices follow the report: segments A[1..N], prefix balance P[0..N]. A list
is padded at index 0 so that A[k] reads as in the pseudocode."""

from __future__ import annotations

from dataclasses import dataclass, field
from itertools import product

NEG = float("-inf")


def parse(stick: str) -> list[int]:
    """'1001' -> [None, 1, 0, 0, 1]: 1-indexed segments, 1 sweet, 0 sour."""
    return [None] + [int(ch) for ch in stick]


def prefix(A: list[int]) -> list[int]:
    """P[0..N]: sweet minus sour among the first k segments."""
    P = [0]
    for a in A[1:]:
        P.append(P[-1] + (1 if a == 1 else -1))
    return P


def sellable(P: list[int], l: int, r: int) -> bool:
    """Lemma 1: A[l..r] sells iff P[r] > P[l-1]."""
    return P[r] > P[l - 1]


def brute_force(A: list[int]) -> int:
    """Every set of inner borders, every piece judged: Theta(N 2^N)."""
    n, P, best = len(A) - 1, prefix(A), 0
    for cuts in product((0, 1), repeat=n - 1):
        start, total = 1, 0
        for k in range(1, n + 1):
            if k == n or cuts[k - 1]:
                if sellable(P, start, k):
                    total += k - start + 1
                start = k + 1
        best = max(best, total)
    return best


def greedy_longest_first(A: list[int], l: int = 1, r: int | None = None) -> list[tuple[int, int]]:
    """Take the longest sellable block, recurse on both sides. Not optimal."""
    r = len(A) - 1 if r is None else r
    P = prefix(A)
    for length in range(r - l + 1, 0, -1):
        for a in range(l, r - length + 2):
            if sellable(P, a, a + length - 1):
                b = a + length - 1
                return (greedy_longest_first(A, l, a - 1) + [(a, b)]
                        + greedy_longest_first(A, b + 1, r))
    return []


# ------------------------------------------------------------ Method 1, N^3

@dataclass
class IntervalTrace:
    F: dict = field(default_factory=dict)      # (l, r) -> value
    split: dict = field(default_factory=dict)  # (l, r) -> "whole" | k | None
    order: list = field(default_factory=list)  # (l, r) in filling order
    pieces: list = field(default_factory=list)
    operations: int = 0


def interval_dp(A: list[int]) -> IntervalTrace:
    n, P, t = len(A) - 1, prefix(A), IntervalTrace()
    F = lambda l, r: 0 if l > r else t.F[(l, r)]  # noqa: E731
    for length in range(1, n + 1):
        for l in range(1, n - length + 2):
            r = l + length - 1
            t.operations += 1
            if sellable(P, l, r):
                t.F[(l, r)], t.split[(l, r)] = length, "whole"
            else:
                t.F[(l, r)], t.split[(l, r)] = 0, None
                for k in range(l, r + 1):
                    t.operations += 1
                    if A[k] == 0 and F(l, k - 1) + F(k + 1, r) > t.F[(l, r)]:
                        t.F[(l, r)], t.split[(l, r)] = F(l, k - 1) + F(k + 1, r), k
            t.order.append((l, r))

    def pieces(l, r):
        if l > r or t.split[(l, r)] is None:
            return []
        if t.split[(l, r)] == "whole":
            return [(l, r)]
        k = t.split[(l, r)]
        return pieces(l, k - 1) + pieces(k + 1, r)

    t.pieces = pieces(1, n)
    return t


# ------------------------------------------------------------ Method 2, N^2

@dataclass
class PrefixTrace:
    f: list = field(default_factory=list)
    arg: list = field(default_factory=list)         # j, or None for skip
    candidates: list = field(default_factory=list)  # per i: [(j, f(j)+i-j)]
    pieces: list = field(default_factory=list)
    operations: int = 0


def prefix_dp(A: list[int]) -> PrefixTrace:
    n, P, t = len(A) - 1, prefix(A), PrefixTrace()
    t.f, t.arg, t.candidates = [0], [None], [[]]
    for i in range(1, n + 1):
        value, arg, seen = t.f[i - 1], None, []
        for j in range(i):
            t.operations += 1
            if P[i] > P[j]:
                seen.append((j, t.f[j] + i - j))
                if t.f[j] + i - j > value:
                    value, arg = t.f[j] + i - j, j
        t.f.append(value)
        t.arg.append(arg)
        t.candidates.append(seen)
    i = n
    while i > 0:
        if t.arg[i] is None:
            i -= 1
        else:
            t.pieces.insert(0, (t.arg[i] + 1, i))
            i = t.arg[i]
    return t


# ------------------------------------------------------------ Method 3, N^2

@dataclass
class BellmanTrace:
    V: dict = field(default_factory=dict)       # (i, c) -> value (NEG allowed)
    choice: dict = field(default_factory=dict)  # (i, c) -> "take" | "break" | "end"
    order: list = field(default_factory=list)
    path: list = field(default_factory=list)    # [(i, c, move)] from (1, 0)
    operations: int = 0


def bellman_counter(A: list[int]) -> BellmanTrace:
    n, P, t = len(A) - 1, prefix(A), BellmanTrace()
    for c in range(n + 1):
        t.V[(n + 1, c)] = 0 if c == 0 else (c if P[n] - P[n - c] > 0 else NEG)
        t.choice[(n + 1, c)] = "end"
        t.order.append((n + 1, c))
    for i in range(n, 0, -1):
        for c in range(i):
            t.operations += 1
            S = P[i - 1] - P[i - 1 - c]
            t.V[(i, c)], t.choice[(i, c)] = t.V[(i + 1, c + 1)], "take"
            if A[i] == 0 and (c == 0 or S > 0) and c + t.V[(i + 1, 0)] > t.V[(i, c)]:
                t.V[(i, c)], t.choice[(i, c)] = c + t.V[(i + 1, 0)], "break"
            t.order.append((i, c))
    i, c = 1, 0
    while i <= n:
        move = t.choice[(i, c)]
        t.path.append((i, c, move))
        i, c = (i + 1, c + 1) if move == "take" else (i + 1, 0)
    t.path.append((n + 1, c, "end"))
    return t


# ------------------------------------------------------------- Method 4, N

@dataclass
class LinearStep:
    i: int
    h: int
    f: int
    best: dict  # height -> value, after the step
    Q: dict


def linear_prefix(A: list[int]) -> tuple[int, list[LinearStep]]:
    n = len(A) - 1
    best = {v: NEG for v in range(-n - 1, n + 2)}
    Q = dict(best)
    h, f, best[0], steps = 0, 0, 0, []
    for i in range(1, n + 1):
        if A[i] == 1:
            Q[h + 1] = max(Q[h], best[h])
            h += 1
        else:
            h -= 1
        f = max(f, i + Q[h])
        best[h] = max(best[h], f - i)
        steps.append(LinearStep(i, h, f, dict(best), dict(Q)))
    return f, steps


# ------------------------------------------------------------- Method 5, N

@dataclass
class LinearBellmanStep:
    i: int
    h: int
    G: int
    inserted: tuple | None  # (k, height, value) when a break point was added
    best: dict
    R: dict


def linear_bellman(A: list[int]) -> tuple[int, list[LinearBellmanStep]]:
    n = len(A) - 1
    A = A + [0]  # sentinel A[N+1] = 0
    P = prefix(A[:n + 1])
    best = {v: NEG for v in range(-n - 1, n + 2)}
    R = dict(best)
    G = {n + 1: 0, n + 2: 0}
    h, steps = P[n], []
    for i in range(n, 0, -1):
        k, inserted = i + 1, None
        if A[k] == 0:
            best[h] = max(best[h], k + G[k + 1])
            inserted = (k, h, k + G[k + 1])
        if P[i - 1] == h - 1:
            R[h - 1] = max(R[h], best[h])
        h = P[i - 1]
        G[i] = -i + R[h]
        if A[i] == 0:
            G[i] = max(G[i], G[i + 1])
        steps.append(LinearBellmanStep(i, h, G[i], inserted, dict(best), dict(R)))
    return G[1], steps


def operation_counts(n: int) -> dict[str, int]:
    """Inner-loop steps each method takes on a stick of length n (worst-case
    shape for Method 1: all zeros except the ends keeps every cell unsellable)."""
    stick = parse("1" + "0" * (n - 2) + "1")
    return {"Method 1": interval_dp(stick).operations,
            "Method 2": prefix_dp(stick).operations,
            "Method 3": bellman_counter(stick).operations,
            "Methods 4, 5": n}
