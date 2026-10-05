"""The candy-stick problem: sell the greatest total length of a 0/1 stick.

A stick is a string over {'0', '1'}; a piece sells when it holds strictly more
'1' than '0'. Every solver here takes the stick and returns the greatest total
length that can be sold. The dynamic-programming solvers follow the report's
Algorithms 1 to 3; the others (greedy, exhaustive, plain recursion) are the
attempts the report measures them against.

Solvers that the report counts work for also return that count, so the
benchmark reads it off the same code it times.
"""

from itertools import product


def prefix_balance(stick: str) -> list[int]:
    """Return P[0..N]: P[i] is (number of '1') - (number of '0') in stick[:i].

    The piece stick[j:i] (segments j+1..i) sells exactly when P[i] > P[j].
    """
    balance = [0]
    for segment in stick:
        balance.append(balance[-1] + (1 if segment == "1" else -1))
    return balance


def solve_bottom_up(stick: str) -> tuple[int, list[int], int]:
    """Algorithm 1: fill dp[0..N] left to right with the Bellman equation.

    Returns (dp[N], cut, inner_iterations): cut[i] = j means the last piece of
    the best cutting of stick[:i] is stick[j:i]; inner_iterations is the number
    of (i, j) pairs examined, N(N+1)/2 for every stick of length N.
    """
    length = len(stick)
    best = [0] * (length + 1)
    cut = [0] * (length + 1)
    inner_iterations = 0
    for i in range(1, length + 1):
        ones = zeros = 0
        # The last piece is stick[j:i]; walking j down extends it by one segment
        # at a time, so its counts update in O(1) instead of being recounted.
        for j in range(i - 1, -1, -1):
            inner_iterations += 1
            if stick[j] == "1":
                ones += 1
            else:
                zeros += 1
            candidate = best[j] + (i - j if ones > zeros else 0)
            if candidate >= best[i]:
                best[i] = candidate
                cut[i] = j
    return best[length], cut, inner_iterations


def solve_top_down(stick: str) -> tuple[int, int]:
    """Algorithm 2: the same equation, recursive, each dp[i] stored once.

    Returns (dp[N], calls), calls being every invocation of the inner function,
    including those answered from the table.
    """
    memo: dict[int, int] = {0: 0}
    calls = 0

    def solve(i: int) -> int:
        nonlocal calls
        calls += 1
        if i in memo:
            return memo[i]
        best = ones = zeros = 0
        for j in range(i - 1, -1, -1):
            if stick[j] == "1":
                ones += 1
            else:
                zeros += 1
            best = max(best, solve(j) + (i - j if ones > zeros else 0))
        memo[i] = best
        return best

    return solve(len(stick)), calls


def solve_plain_recursion(stick: str) -> tuple[int, int]:
    """The Bellman equation written as a recursion with no table.

    Correct, but makes exactly 2**N calls on a stick of length N, whatever its
    contents: returns (dp[N], calls). Usable up to N of about 22.
    """
    balance = prefix_balance(stick)
    calls = 0

    def solve(i: int) -> int:
        nonlocal calls
        calls += 1
        best = 0
        for j in range(i):
            best = max(best, solve(j) + (i - j if balance[i] > balance[j] else 0))
        return best

    return solve(len(stick)), calls


def recover_pieces(stick: str, cut: list[int]) -> list[tuple[int, int]]:
    """Algorithm 3: follow cut[] back from N; return the sold pieces.

    Pieces are half-open (j, i) index pairs into the stick, left to right, and
    only the sellable ones are returned.
    """
    balance = prefix_balance(stick)
    pieces = []
    i = len(stick)
    while i > 0:
        j = cut[i]
        if balance[i] > balance[j]:
            pieces.append((j, i))
        i = j
    return pieces[::-1]


def solve_greedy(stick: str) -> int:
    """The first attempt: one left-to-right pass, a cut is never revised.

    Drops leading '0's, grows the current piece, and sells it as soon as the
    next segment would make it unsellable (balance 1 and a '0' coming next).
    Linear, and not optimal.
    """
    total = ones = zeros = 0
    for i, segment in enumerate(stick):
        if segment == "0" and ones == 0:
            zeros = 0
            continue
        if segment == "1":
            ones += 1
        else:
            zeros += 1
        if ones > zeros:
            next_is_zero = i + 1 < len(stick) and stick[i + 1] == "0"
            if i + 1 == len(stick) or (next_is_zero and ones == zeros + 1):
                total += ones + zeros
                ones = zeros = 0
    return total


def solve_exhaustive(stick: str) -> int:
    """Try all 2**(N-1) subsets of borders; sell every sellable piece.

    The reference the other solvers are tested against, for short sticks.
    """
    length = len(stick)
    if length == 0:
        return 0
    balance = prefix_balance(stick)
    best = 0
    for borders in product((False, True), repeat=length - 1):
        sold = start = 0
        for position in range(1, length + 1):
            if position == length or borders[position - 1]:
                if balance[position] > balance[start]:
                    sold += position - start
                start = position
        best = max(best, sold)
    return best


def solve_linear(stick: str) -> int:
    """The Bellman equation in Theta(N): a running maximum per balance height.

    dp[i] = max(dp[i-1], i + max{dp[j] - j : j < i, P[j] < P[i]}). Since P moves
    by +-1 per segment, below_height[h] = max over heights < h of the best
    dp[j] - j at that height can be kept exact in O(1) per step: it only has to
    be extended when the walk climbs to a new height.
    """
    length = len(stick)
    unseen = -(length + 1)                     # below any dp[j] - j >= -N
    at_height = [unseen] * (2 * length + 2)    # index height + length
    below_height = [unseen] * (2 * length + 2)
    height, best = length, 0
    at_height[height] = 0                      # cut j = 0: dp[0] - 0
    for i, segment in enumerate(stick, start=1):
        if segment == "1":
            below_height[height + 1] = max(below_height[height], at_height[height])
            height += 1
        else:
            height -= 1
        best = max(best, i + below_height[height])
        at_height[height] = max(at_height[height], best - i)
    return best
