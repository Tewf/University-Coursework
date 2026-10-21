"""The classroom problem: the fewest rooms that run every course of the day.

A course i occupies [start_i, end_i], both ends included, with students_i
students; a room holds `capacity` students; a room that ran course i can
start course j only after a preparation time preparation[i][j]. Every solver
takes an `Instance` and returns a number of rooms:

- `minimum_rooms`, exact: a minimum path cover of the compatibility DAG,
  computed as a maximum flow (Erickson, *Algorithms*, §11.5, the reduction
  of "Minimal Faculty Hiring"; the report's section 2);
- `brute_force_rooms`, exact on tiny instances by trying every partition of
  the room-slots, the oracle the tests use;
- `greedy_rooms`, the first-fit heuristic the report analyses as an
  approximation (section 4), never below the exact answer;
- `simultaneous_slots`, the lower bound on the answer that needs no flow.
"""

from dataclasses import dataclass
from math import ceil
import random

from max_flow import INFINITY, FlowNetwork

# --- Tunables ---------------------------------------------------------------
# The handout's bounds, used by the random generator; tests and benchmarks
# draw instances within them.
MAX_COURSES = 100
MAX_CAPACITY = 10_000
MAX_TIME = 10_000_000
MAX_STUDENTS = 10_000
MAX_PREPARATION = 10_000_000
# Beyond this many room-slots the brute force is not attempted (Bell numbers).
BRUTE_FORCE_MAX_SLOTS = 10


@dataclass(frozen=True)
class Instance:
    """One day of courses, in the handout's own fields; indices run from 0."""
    capacity: int
    start: tuple[int, ...]
    end: tuple[int, ...]
    students: tuple[int, ...]
    preparation: tuple[tuple[int, ...], ...]

    @property
    def courses(self) -> int:
        return len(self.start)


def parse_instance(text: str) -> Instance:
    """Read the handout's input format: N M, then N lines A B S, then the N x N preparation rows.

    Whitespace of any kind separates the integers, so the samples can be
    pasted on one line or many. Raises ValueError when the count is off.
    """
    numbers = [int(token) for token in text.split()]
    if len(numbers) < 2:
        raise ValueError("expected N and M first")
    n, capacity = numbers[0], numbers[1]
    if len(numbers) != 2 + 3 * n + n * n:
        raise ValueError(f"expected {2 + 3 * n + n * n} integers for N = {n}, got {len(numbers)}")
    rows = numbers[2:2 + 3 * n]
    matrix = numbers[2 + 3 * n:]
    return Instance(
        capacity=capacity,
        start=tuple(rows[0::3]),
        end=tuple(rows[1::3]),
        students=tuple(rows[2::3]),
        preparation=tuple(tuple(matrix[i * n:(i + 1) * n]) for i in range(n)),
    )


def can_follow(instance: Instance, i: int, j: int) -> bool:
    """True when a room that ran course i can run course j next.

    The end is inclusive, so the room is free again at end_i + 1; the
    preparation then takes preparation[i][j] units, and j may start at any
    time from end_i + 1 + preparation[i][j] on. Never true for i == j.
    """
    return instance.end[i] + 1 + instance.preparation[i][j] <= instance.start[j]


def slots(instance: Instance) -> list[int]:
    """How many rooms course i fills at once: ceil(students_i / capacity), at least 1."""
    return [ceil(s / instance.capacity) for s in instance.students]


def compatibility_edges(instance: Instance) -> list[tuple[int, int]]:
    """Every pair (i, j) with can_follow(i, j): the arcs of the compatibility DAG, in index order."""
    n = instance.courses
    return [(i, j) for i in range(n) for j in range(n) if can_follow(instance, i, j)]


def build_network(instance: Instance) -> tuple[FlowNetwork, str, str]:
    """The flow network of the reduction; returns (network, source, target).

    Course i gives two nodes, ('out', i) fed by the source with capacity
    slots_i, and ('in', i) feeding the target with capacity slots_i; every
    compatibility arc i -> j is an edge ('out', i) -> ('in', j) of infinite
    capacity. A unit of flow is one room staying on from course i to course j.
    """
    network, source, target = FlowNetwork(), "s", "t"
    for i, count in enumerate(slots(instance)):
        network.add_edge(source, ("out", i), count)
        network.add_edge(("in", i), target, count)
    for i, j in compatibility_edges(instance):
        network.add_edge(("out", i), ("in", j), INFINITY)
    return network, source, target


def minimum_rooms(instance: Instance) -> int:
    """The exact answer: the total number of room-slots minus a maximum flow of the reduction."""
    network, source, target = build_network(instance)
    return sum(slots(instance)) - network.max_flow(source, target)


def _slot_order(instance: Instance) -> list[int]:
    """The room-slots as a list of course indices, each course repeated slots_i times, sorted by start time."""
    order = sorted(range(instance.courses), key=lambda i: (instance.start[i], i))
    counts = slots(instance)
    return [i for i in order for _ in range(counts[i])]


def greedy_rooms(instance: Instance) -> int:
    """First fit: take the courses by start time; each slot goes to the room idle for longest whose last course can precede it, else a room is opened.

    Rooms are counted by their last course, so a course with ten thousand
    slots costs one pass over the tails, not ten thousand. Exact when every
    preparation time is 0 (the report's Proposition 4); in general only an
    upper bound, and the report's section 4 gives a family where it opens
    about half as many rooms as there are slots while two suffice.
    """
    counts = slots(instance)
    tails: dict[int, int] = {}   # last course of a room -> how many rooms end on it
    for course in sorted(range(instance.courses), key=lambda i: (instance.start[i], i)):
        wanted = counts[course]
        for last in sorted(tails, key=lambda i: (instance.end[i], i)):
            if wanted and can_follow(instance, last, course):
                taken = min(wanted, tails[last])
                wanted -= taken
                tails[last] -= taken
                if tails[last] == 0:
                    del tails[last]
        tails[course] = tails.get(course, 0) + counts[course]   # every slot of the course is now some room's last
    return sum(tails.values())


def simultaneous_slots(instance: Instance) -> int:
    """The most room-slots in use at one instant: a lower bound on the answer, exact when preparation is 0."""
    counts = slots(instance)
    return max(sum(counts[i] for i in range(instance.courses)
                   if instance.start[i] <= t <= instance.end[i])
               for t in instance.start)


def brute_force_rooms(instance: Instance) -> int:
    """Exact by exhaustion: the fewest blocks of a partition of the room-slots into valid rooms.

    A block is valid when its slots, taken in start order, can each follow
    the one before. Every set partition is tried through restricted growth
    strings, so the cost is the Bell number of the slot count; refuses more
    than BRUTE_FORCE_MAX_SLOTS slots.
    """
    order = _slot_order(instance)
    if len(order) > BRUTE_FORCE_MAX_SLOTS:
        raise ValueError(f"{len(order)} slots is beyond the brute force")
    best = len(order)

    def extend(position: int, tails: list[int]) -> None:
        nonlocal best
        if len(tails) >= best:
            return
        if position == len(order):
            best = len(tails)
            return
        course = order[position]
        for room, last in enumerate(tails):
            if can_follow(instance, last, course):
                tails[room] = course
                extend(position + 1, tails)
                tails[room] = last
        tails.append(course)
        extend(position + 1, tails)
        tails.pop()

    extend(0, [])
    return best


def random_instance(generator: random.Random, courses: int, capacity: int = 10,
                    horizon: int = 1000, max_length: int = 100, max_students: int = 30,
                    max_preparation: int = 50) -> Instance:
    """A random day: `courses` intervals of length at most `max_length` within [0, horizon], a 0 on the diagonal of the preparation matrix."""
    start = [generator.randint(0, horizon - 1) for _ in range(courses)]
    end = [min(horizon, a + generator.randint(0, max_length)) for a in start]
    students = [generator.randint(1, max_students) for _ in range(courses)]
    preparation = [[0 if i == j else generator.randint(0, max_preparation) for j in range(courses)]
                   for i in range(courses)]
    return Instance(capacity, tuple(start), tuple(end), tuple(students),
                    tuple(map(tuple, preparation)))


def first_fit_family(gadgets: int) -> Instance:
    """The report's family: 2k + 2 unit courses, one a day apart, where two rooms suffice and first fit opens k + 2.

    Course c runs at time c. Course j can follow course i when the pair is
    (2m-1, 2m+1), (2m-1, 2m+2) or (2m, 2m+1), counted from 1: the first is
    the trap first fit takes, the other two form the two chains of the
    optimum. Every other pair is blocked by a preparation time too long for
    the day.
    """
    n = 2 * gadgets + 2
    allowed = set()
    for m in range(1, gadgets + 1):
        allowed |= {(2 * m - 1, 2 * m + 1), (2 * m - 1, 2 * m + 2), (2 * m, 2 * m + 1)}
    preparation = [[0 if (i + 1, j + 1) in allowed or i == j else n for j in range(n)] for i in range(n)]
    return Instance(1, tuple(range(1, n + 1)), tuple(range(1, n + 1)), (1,) * n,
                    tuple(map(tuple, preparation)))
