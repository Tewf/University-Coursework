:- encoding(utf8).
% answers.pl: prints every Prolog answer the notebook quotes, so a number can be rerun
% rather than trusted. Study aid, outside the hand-in tree.
% Run from solution/alpes-advisor/:
%   swipl data/small/facts.pl prolog/rules.pl ../../study/answers.pl
:- use_module(library(time)).
:- initialization(main, main).

show(Label, Value) :- format("~w: ~w~n", [Label, Value]).

main :-
    forall(department(D),
           ( summits_in_department(D, L) -> show(summits_in_department(D), L)
           ; show(summits_in_department(D), 'fails (no summit)') )),
    forall(member(T, [1500, 2000]), (high_resorts(T, L), show(high_resorts(T), L))),
    % Q3.2: the same goal collected three ways
    findall(C, commune_without_resort_near_resort(C), F), length(F, NF),
    show('Q3.2 findall', NF-F),
    ( setof(C, commune_without_resort_near_resort(C), S) -> length(S, NS), show('Q3.2 setof', NS-S)
    ; show('Q3.2 setof', fails) ),
    aggregate_all(count, commune_without_resort_near_resort(_), N), show('Q3.2 count', N),
    ( setof(X, (commune(X), fail), _) -> true ; show('setof on no solution', fails) ),
    forall(commune(C), ( highest_summit(C, Su, A) -> show(highest_summit(C), Su-A)
                       ; show(highest_summit(C), 'fails (no known altitude)') )),
    % Q3.3: bounded, tabled, naive
    forall(member(K, [1, 2, 3]), ( communes_within(megeve, K, W), length(W, LW),
                                   show(communes_within(megeve, K), LW-W) )),
    aggregate_all(count, reachable(megeve, _), NR), show('reachable(megeve, _) answers', NR),
    catch(call_with_time_limit(2, (findall(Y, reachable_naive(megeve, Y), _), show(naive, terminated))),
          E, show('findall over reachable_naive', E)),
    % Q3.4: negation as failure, then the same with one more fact
    findall(R, not_snowy(R), NS0), length(NS0, LNS0), show('Q3.4 not_snowy', LNS0-NS0),
    findall(R, resort_without_altitude(R), RW), length(RW, LRW), show('Q3.4 resort_without_altitude', LRW-RW),
    % (adding an altitude fact is done by answers.sh on a copy of the facts)
    % Q3.5: missing data and inconsistencies
    forall(member(G, [two_altitudes(_), asymmetric_neighbour(_, _), commune_without_department(_),
                      summit_without_massif(_), resort_without_altitude(_)]),
           ( findall(G, G, L), show(G, L) )),
    % Q1.1: the axioms read on the raw facts
    findall(X-Z, (located_in(X, Y), located_in(Y, Z), \+ located_in(X, Z)), TL), length(TL, NT),
    show('Q1.1 (a) pairs missing for transitivity', NT),
    findall(C, (commune(C), aggregate_all(count, (located_in(C, Dp), department(Dp)), ND), ND > 1), CC),
    show('Q1.1 (c) communes with two departments', CC),
    findall(Sm, (summit(Sm), \+ (located_in(Sm, Cm), commune(Cm))), SD), show('Q1.1 (d) summits in no commune', SD),
    findall(M, (massif(M), \+ (in_massif(Sx, M), altitude(Sx, Ax), Ax > 2400)), ME), show('Q1.1 (E2) massifs with no high summit', ME),
    findall(R, (resort(R), located_in(R, Cr), commune_without_department(Cr)), E4), show('Q1.1 (E4) counterexamples', E4).
