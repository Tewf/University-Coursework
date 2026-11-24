:- encoding(utf8).
:- use_module(library(aggregate)).
:- use_module(library(solution_sequences)).
% Alpes Advisor, Part 3. Predicate names and arities are REQUIRED: they are fixed, other code calls them by name.
%
% HOW TO RUN (from alpes-advisor/)
%   swipl data/small/facts.pl prolog/rules.pl        then type queries at ?-
%   ?- inside(aiguille_croche, X).     ; = next answer,  . = stop,  halt. = quit
%   ?- findall(X, inside(aiguille_croche, X), L), length(L, N).   all answers + how many
%   ?- [prolog/rules].                 reload this file after editing it
%   Medium instance: replace data/small by data/medium.
%   Without a prompt (options BEFORE the files, or -g is ignored):
%   swipl -q -g "consult('data/small/facts.pl'),consult('prolog/rules.pl')" -g "inside(a,X),print(X),nl" -t halt
%
% [reader]
% PROLOG IN FIVE LINES
%   fact      located_in(flaine, passy).           true, full stop
%   rule      head(X) :- goal1(X), goal2(X).       head holds IF goal1 AND goal2
%   two rules with the same head = OR.   Variables start with a capital or _.
%   \+ G      negation as failure: true if G cannot be PROVED (not "G is false")
%   Search: top to bottom, left to right, depth first; ; asks for another proof.
% [/reader]
%
% Reading the data: no altitude fact means the altitude is unknown, not zero; a summit
% may lie in several communes; neighbour/2 need not be symmetric. Nothing below
% repairs the data: each predicate either copes with a gap or reports it.
%
% The SMALL lines below are real outputs on data/small (rerun: the RUN query above each
% one, from alpes-advisor/, with data/small/facts.pl and this file loaded).

:- discontiguous threshold/1.

% ---------------------------------------------------------------- hierarchy

% inside(X, Y): Y is reached from X by one or more located_in/2 steps
% (summit -> commune -> department -> region). The hierarchy has no cycle, so plain
% recursion terminates; the recursive call comes second, after located_in/2 has bound Y.
%   RUN    ?- inside(aiguille_croche, X).
%   SMALL  12 answers, 7 distinct: its 4 communes (hauteluce, les_contamines_montjoie,
%          megeve, saint_gervais_les_bains), savoie, haute_savoie, auvergne_rhone_alpes.
%          Each path reaches the department and region again: duplicates = one per proof.
%   KEY    base case + recursive case = transitive closure; this is axiom (a) of Part 1.
inside(X, Y) :- located_in(X, Y).
inside(X, Z) :- located_in(X, Y), inside(Y, Z).

% adjacent(A, B): the symmetric version of neighbour/2. The second clause only adds
% the reversed pairs that are missing, so each pair is returned once.
%   RUN    ?- adjacent(sallanches, X).
%   SMALL  5: domancy, la_giettaz, megeve, passy, combloux (combloux only through the
%          2nd clause: the data has neighbour(combloux,sallanches) but not the reverse).
%   KEY    this is axiom (b), symmetry, made true by a rule; the data alone violates it.
adjacent(A, B) :- neighbour(A, B).
adjacent(A, B) :- neighbour(B, A), \+ neighbour(A, B).

% resort_massif(R, M): M is the massif of a summit lying in the commune of resort R.
% distinct/2 removes the repeats that come from several summits of one massif.
%   RUN    ?- resort_massif(R, M).
%   SMALL  5 pairs: flaine-giffre, les_saisies-beaufortain, plaine_joux-giffre,
%          saint_nicolas_de_veroce-beaufortain AND -mont_blanc (two massifs: its commune
%          Saint-Gervais has summits of both). domaine_de_praz_sur_arly has none.
%   KEY    a resort can have 0, 1 or 2 massifs; this is why ASP picks one per step.
resort_massif(R, M) :-
    distinct(R-M, ( resort(R), located_in(R, C), commune(C),
                    summit(S), located_in(S, C), in_massif(S, M) )).

% ---------------------------------------------------------------- collecting
% [reader]
% findall(T, G, L)  every solution, duplicates kept, [] if none (never fails)
% bagof(T, G, L)    like findall but groups by free variables, FAILS if none
% setof(T, G, L)    like bagof, sorted and without duplicates, FAILS if none
% V^G               V is "there exists": not a grouping variable
% aggregate_all(count, G, N)  N = number of proofs, 0 if none
% aggregate_all(max(V, W), G, max(M, Who))  max with witness, FAILS if none
% [/reader]

% summits_in_department(D, L): L is the sorted list, without repeats, of the summits
% inside D. setof/3 sorts and deduplicates; it FAILS when D holds no summit.
%   RUN    ?- summits_in_department(haute_savoie, L).
%   SMALL  haute_savoie: [aiguille_croche, arete_de_tricot, montagne_d_anterne, tete_de_la_cicle]
%          savoie:       [aiguille_croche, chard_du_beurre, montagne_d_outray, tete_de_la_cicle]
%          aiguille_croche and tete_de_la_cicle are in both: their communes straddle the border.
%   KEY    no duplicates although inside/2 gives several proofs: setof removes them.
summits_in_department(D, L) :-
    department(D),
    setof(S, (summit(S), inside(S, D)), L).

% high_resorts(Threshold, L): resorts with at least one KNOWN altitude >= Threshold.
% A^ makes the altitude existential, so a resort with two altitudes is not grouped
% twice; the else branch returns [] instead of failing when no resort qualifies.
%   RUN    ?- high_resorts(1500, L).
%   SMALL  1500: [flaine, les_saisies]   (1600 m, 1650 m; plaine_joux is 1360 m)
%          2000: []                      (the -> ; branch: setof alone would FAIL)
%   KEY    without A^, setof gives one answer PER altitude value (grouping):
%          [flaine] for A=1600, then [les_saisies] for A=1650, instead of one list.
% [reader]
%   (C -> T ; E) = if C then T else E.
% [/reader]
high_resorts(Threshold, L) :-
    (   setof(R, A^(resort(R), altitude(R, A), A >= Threshold), L0)
    ->  L = L0
    ;   L = []
    ).

% commune_with_resort(C): some resort is located directly in commune C. One answer
% per resort, so a commune with two resorts (Passy) answers twice.
%   SMALL  5 answers: hauteluce, passy, passy, praz_sur_arly, saint_gervais_les_bains
commune_with_resort(C) :- commune(C), resort(R), located_in(R, C).

% commune_without_resort_near_resort(C): C has no resort and is adjacent to a commune
% that has one. Left with its repeats on purpose: Q3.2 compares findall, setof, count.
%   RUN    ?- findall(C, commune_without_resort_near_resort(C), L), length(L, N).
%          ?- setof(C, commune_without_resort_near_resort(C), L), length(L, N).
%          ?- aggregate_all(count, commune_without_resort_near_resort(C), N).
%   SMALL  findall 16, setof 8, count 16. The 8 communes: combloux, demi_quartier, domancy,
%          la_giettaz, les_contamines_montjoie, les_houches, megeve, sallanches.
%          domancy, les_houches, megeve appear 3 times each: several resort neighbours,
%          and Passy (2 resorts) counts twice.
%   KEY    findall and count count PROOFS; setof counts distinct VALUES.
%          setof with no solution FAILS; findall gives []; count gives 0.
%          This is (E3) of Part 1: at least one answer, so (E3) is true.
commune_without_resort_near_resort(C) :-
    commune(C),
    \+ commune_with_resort(C),
    adjacent(C, D),
    commune_with_resort(D).

% highest_summit(C, S, A): S is the summit of commune C with the highest KNOWN
% altitude A. aggregate_all(max(V, W), ...) keeps the witness W; it FAILS when C has
% no summit with a known altitude, so "no answer" means "unknown", never "zero".
%   RUN    ?- highest_summit(megeve, S, A).
%   SMALL  megeve: aiguille_croche, 2487 (it has two altitudes, 2472 and 2487: max keeps 2487)
%          saint_gervais_les_bains: arete_de_tricot 3221   hauteluce: tete_de_la_cicle 2552
%          passy: montagne_d_anterne 2000    combloux, sallanches, ...: false (no summit known)
%   KEY    aggregate used = aggregate_all(max(V, W)); empty goal -> FAILS (count would give 0).
highest_summit(C, S, A) :-
    commune(C),
    aggregate_all(max(V, S0),
                  (summit(S0), located_in(S0, C), altitude(S0, V)),
                  max(A, S)).

% ---------------------------------------------------------------- reachability

% reaches(A, B, N): B is at most N adjacent/2 steps from A, with N >= 1.
% N bounds the depth, so the recursion terminates even though adjacent/2 has cycles.
% A itself is reached in two steps (there and back); communes_within/3 leaves it out.
%   RUN    ?- reaches(megeve, B, 1).
%   KEY    N decreases at each call (N1 is N - 1): bounded recursion always stops.
%          "is" evaluates arithmetic; "=" would only build the term N-1.
reaches(A, B, N) :- N >= 1, adjacent(A, B).
reaches(A, B, N) :- N > 1, adjacent(A, C), N1 is N - 1, reaches(C, B, N1).

% communes_within(A, N, L): the sorted set of communes other than A that are at most
% N steps from A.
%   RUN    ?- communes_within(megeve, 2, L), length(L, Len).
%   SMALL  megeve: N=1 -> 7, N=2 -> 11, N=3 -> 11 (all 11 other communes; small has 12)
%          N=1: combloux, demi_quartier, hauteluce, la_giettaz, praz_sur_arly,
%               saint_gervais_les_bains, sallanches
communes_within(A, N, L) :-
    commune(A),
    (   setof(B, (reaches(A, B, N), B \== A), L0)
    ->  L = L0
    ;   L = []
    ).

% reachable_naive(A, B): the closure of adjacent/2, written as for an acyclic graph.
% adjacent/2 is symmetric, hence cyclic: the query enumerates answers forever and
% findall/3 over it never returns (Q3.3). Kept to show the failure; do not collect it.
%   RUN    ?- reachable_naive(megeve, X).    answers come, ; forever (Ctrl-C, then a)
%   KEY    does it terminate? NO: megeve -> combloux -> megeve -> ... (depth-first SLD).
reachable_naive(A, B) :- adjacent(A, B).
reachable_naive(A, B) :- adjacent(A, C), reachable_naive(C, B).

% reachable(A, B): the same relation, tabled. SLG resolution records each call and
% its answers, so a variant call is answered from the table and the search ends.
%   RUN    ?- findall(X, reachable(megeve, X), L), length(L, N).
%   SMALL  12 answers (the 11 other communes AND megeve itself, via there and back), ends.
%   KEY    tabling = memoisation of calls and answers: terminates, no duplicates.
:- table reachable/2.
reachable(A, B) :- adjacent(A, B).
reachable(A, B) :- reachable(A, C), adjacent(C, B).

% ---------------------------------------------------------------- negation as failure

threshold(1500).

% snowy(R): a KNOWN altitude of resort R reaches the threshold. once/1 keeps one
% answer when two altitudes both qualify.
%   SMALL  [flaine, les_saisies]
snowy(R) :-
    resort(R), threshold(T),
    once((altitude(R, A), A >= T)).

% not_snowy(R): negation as failure. A resort whose altitude is UNKNOWN cannot be
% proved snowy, so it lands here too: the closed-world reading of a gap (Q3.4).
%   RUN    ?- findall(R, not_snowy(R), L).
%   SMALL  3: domaine_de_praz_sur_arly, plaine_joux, saint_nicolas_de_veroce
%          only plaine_joux is really low (1360 m); the other 2 have NO altitude.
%          ?- assertz(altitude(saint_nicolas_de_veroce, 1700)).   then not_snowy -> 2
%   KEY    adding a fact REMOVED an answer: NAF is non-monotonic, closed world
%          (what is not provable is taken as false).
not_snowy(R) :- resort(R), \+ snowy(R).

% ---------------------------------------------------------------- missing information

% resort_without_altitude(R): no altitude fact at all.
%   SMALL  2: domaine_de_praz_sur_arly, saint_nicolas_de_veroce
resort_without_altitude(R) :- resort(R), \+ altitude(R, _).

% summit_without_massif(S): no in_massif/2 fact for S. Under the closed-world
% assumption this reads "S is in no massif"; the data only says "not recorded" (Q3.5).
%   SMALL  none (every summit of small has a massif)   MEDIUM 4
%   KEY    debatable: "no fact" is not "in no massif"; the data is incomplete.
summit_without_massif(S) :- summit(S), \+ in_massif(S, _).

% ---------------------------------------------------------------- inconsistencies

% two_altitudes(X): X has two or more altitude facts; one answer per entity.
%   SMALL  aiguille_croche (2472 and 2487)   MEDIUM 7
two_altitudes(X) :-
    distinct(X, altitude(X, _)),
    aggregate_all(count, altitude(X, _), N),
    N >= 2.

% asymmetric_neighbour(A, B): A lists B as a neighbour, B does not list A.
%   SMALL  combloux, sallanches
asymmetric_neighbour(A, B) :- neighbour(A, B), \+ neighbour(B, A).

% commune_without_department(C): no located_in/2 fact leads from C to a department.
%   SMALL  les_houches   (this is the counterexample to (E1))
commune_without_department(C) :-
    commune(C),
    \+ (located_in(C, D), department(D)).
