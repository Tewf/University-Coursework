:- encoding(utf8).
:- use_module(library(aggregate)).
:- use_module(library(solution_sequences)).
% Alpes Advisor, Part 3. Predicate names and arities are REQUIRED (see the statement).
% Loading:  swipl data/small/facts.pl prolog/rules.pl
%
% Reading the data (statement, "The data"): no altitude fact means the altitude is
% unknown, not zero; a summit may lie in several communes; neighbour/2 need not be
% symmetric. Nothing below repairs the data: each predicate either copes with a gap
% or reports it.

:- discontiguous threshold/1.

% ---------------------------------------------------------------- hierarchy

% inside(X, Y): Y is reached from X by one or more located_in/2 steps
% (summit -> commune -> department -> region). The hierarchy has no cycle, so plain
% recursion terminates; the recursive call comes second, after located_in/2 has bound Y.
inside(X, Y) :- located_in(X, Y).
inside(X, Z) :- located_in(X, Y), inside(Y, Z).

% adjacent(A, B): the symmetric version of neighbour/2. The second clause only adds
% the reversed pairs that are missing, so each pair is returned once.
adjacent(A, B) :- neighbour(A, B).
adjacent(A, B) :- neighbour(B, A), \+ neighbour(A, B).

% resort_massif(R, M): M is the massif of a summit lying in the commune of resort R.
% distinct/2 removes the repeats that come from several summits of one massif.
resort_massif(R, M) :-
    distinct(R-M, ( resort(R), located_in(R, C), commune(C),
                    summit(S), located_in(S, C), in_massif(S, M) )).

% ---------------------------------------------------------------- collecting

% summits_in_department(D, L): L is the sorted list, without repeats, of the summits
% inside D. setof/3 sorts and deduplicates; it FAILS when D holds no summit.
summits_in_department(D, L) :-
    department(D),
    setof(S, (summit(S), inside(S, D)), L).

% high_resorts(Threshold, L): resorts with at least one KNOWN altitude >= Threshold.
% A^ makes the altitude existential, so a resort with two altitudes is not grouped
% twice; the else branch returns [] instead of failing when no resort qualifies.
high_resorts(Threshold, L) :-
    (   setof(R, A^(resort(R), altitude(R, A), A >= Threshold), L0)
    ->  L = L0
    ;   L = []
    ).

% commune_with_resort(C): some resort is located directly in commune C. One answer
% per resort, so a commune with two resorts (Passy) answers twice.
commune_with_resort(C) :- commune(C), resort(R), located_in(R, C).

% commune_without_resort_near_resort(C): C has no resort and is adjacent to a commune
% that has one. Left with its repeats on purpose: Q3.2 compares findall, setof, count.
commune_without_resort_near_resort(C) :-
    commune(C),
    \+ commune_with_resort(C),
    adjacent(C, D),
    commune_with_resort(D).

% highest_summit(C, S, A): S is the summit of commune C with the highest KNOWN
% altitude A. aggregate_all(max(V, W), ...) keeps the witness W; it FAILS when C has
% no summit with a known altitude, so "no answer" means "unknown", never "zero".
highest_summit(C, S, A) :-
    commune(C),
    aggregate_all(max(V, S0),
                  (summit(S0), located_in(S0, C), altitude(S0, V)),
                  max(A, S)).

% ---------------------------------------------------------------- reachability

% reaches(A, B, N): B is at most N adjacent/2 steps from A, with N >= 1.
% N bounds the depth, so the recursion terminates even though adjacent/2 has cycles.
% A itself is reached in two steps (there and back); communes_within/3 leaves it out.
reaches(A, B, N) :- N >= 1, adjacent(A, B).
reaches(A, B, N) :- N > 1, adjacent(A, C), N1 is N - 1, reaches(C, B, N1).

% communes_within(A, N, L): the sorted set of communes other than A that are at most
% N steps from A.
communes_within(A, N, L) :-
    commune(A),
    (   setof(B, (reaches(A, B, N), B \== A), L0)
    ->  L = L0
    ;   L = []
    ).

% reachable_naive(A, B): the closure of adjacent/2, written as for an acyclic graph.
% adjacent/2 is symmetric, hence cyclic: the query enumerates answers forever and
% findall/3 over it never returns (Q3.3). Kept to show the failure; do not collect it.
reachable_naive(A, B) :- adjacent(A, B).
reachable_naive(A, B) :- adjacent(A, C), reachable_naive(C, B).

% reachable(A, B): the same relation, tabled. SLG resolution records each call and
% its answers, so a variant call is answered from the table and the search ends.
:- table reachable/2.
reachable(A, B) :- adjacent(A, B).
reachable(A, B) :- reachable(A, C), adjacent(C, B).

% ---------------------------------------------------------------- negation as failure

threshold(1500).

% snowy(R): a KNOWN altitude of resort R reaches the threshold. once/1 keeps one
% answer when two altitudes both qualify.
snowy(R) :-
    resort(R), threshold(T),
    once((altitude(R, A), A >= T)).

% not_snowy(R): negation as failure. A resort whose altitude is UNKNOWN cannot be
% proved snowy, so it lands here too: the closed-world reading of a gap (Q3.4).
not_snowy(R) :- resort(R), \+ snowy(R).

% ---------------------------------------------------------------- missing information

resort_without_altitude(R) :- resort(R), \+ altitude(R, _).

% summit_without_massif(S): no in_massif/2 fact for S. Under the closed-world
% assumption this reads "S is in no massif"; the data only says "not recorded" (Q3.5).
summit_without_massif(S) :- summit(S), \+ in_massif(S, _).

% ---------------------------------------------------------------- inconsistencies

% two_altitudes(X): X has two or more altitude facts; one answer per entity.
two_altitudes(X) :-
    distinct(X, altitude(X, _)),
    aggregate_all(count, altitude(X, _), N),
    N >= 2.

% asymmetric_neighbour(A, B): A lists B as a neighbour, B does not list A.
asymmetric_neighbour(A, B) :- neighbour(A, B), \+ neighbour(B, A).

% commune_without_department(C): no located_in/2 fact leads from C to a department.
commune_without_department(C) :-
    commune(C),
    \+ (located_in(C, D), department(D)).
