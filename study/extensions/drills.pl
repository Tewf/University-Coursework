:- encoding(utf8).
% Drill solutions for the 20-minute extension, Prolog side. Each is a few lines added
% to prolog/rules.pl. Run from solution/alpes-advisor/:
%   swipl data/small/facts.pl prolog/rules.pl ../../study/extensions/drills.pl

% D1. summits_in_massif(M, L): sorted summits of massif M (setof, grouping by M).
summits_in_massif(M, L) :- massif(M), setof(S, in_massif(S, M), L).

% D2. resorts_in_department(D, N): number of resorts inside D (count gives 0, never fails).
resorts_in_department(D, N) :- department(D), aggregate_all(count, (resort(R), inside(R, D)), N).

% D3. lowest_known_summit(S, A): the lowest summit with a known altitude (min witness).
lowest_known_summit(S, A) :- aggregate_all(min(V, X), (summit(X), altitude(X, V)), min(A, S)).

% D4. same_massif(S1, S2): two distinct summits of one massif, each pair once.
same_massif(S1, S2) :- in_massif(S1, M), in_massif(S2, M), S1 @< S2.

% D5. path(A, B, P): an acyclic adjacency path from A to B, as a list (visited set).
path(A, B, P) :- path_(A, B, [A], Q), reverse(Q, P).
path_(B, B, V, V).
path_(A, B, V, P) :- adjacent(A, C), \+ memberchk(C, V), path_(C, B, [C|V], P).

% D6. unknown_altitude_entity(X): a summit OR resort with no altitude (two domains).
unknown_altitude_entity(X) :- (summit(X) ; resort(X)), \+ altitude(X, _).

% D7. region_of(X, R): the region above X, for any entity (closure + type filter).
region_of(X, R) :- inside(X, R), region(R).

:- initialization(main, main).
main :-
    forall(massif(M), (summits_in_massif(M, L) -> format("D1 ~w ~w~n", [M, L]) ; true)),
    forall(department(D), (resorts_in_department(D, N), format("D2 ~w ~w~n", [D, N]))),
    lowest_known_summit(S, A), format("D3 ~w ~w~n", [S, A]),
    aggregate_all(count, same_massif(_, _), NP), format("D4 pairs ~w~n", [NP]),
    once(path(les_houches, la_giettaz, P)), length(P, LP), format("D5 first path ~w (~w communes)~n", [P, LP]),
    findall(X, unknown_altitude_entity(X), U), format("D6 ~w~n", [U]),
    findall(X-R, (summit(X), region_of(X, R)), RR), length(RR, NR), format("D7 summits with a region ~w~n", [NR]).
