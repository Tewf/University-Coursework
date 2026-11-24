% Stay: k steps (resorts), distinct massifs, distinct communes, #maximize.

% Atoms: step(S,M); only stay(S) is displayed (#project, #show).
% Run:  clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN
%
% HOW TO RUN (from alpes-advisor/; clingo is in the conda env m1ai)
%   clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN --project
%   0              = all answer sets, not just the first
%   --opt-mode=optN = print every OPTIMAL one (lines after "OPTIMUM FOUND")
%   --project      = needed for #project to act (clingo 5.8): without it, duplicates
%   -c k=2         = override #const k from params.lp
%   --stats        = atoms, rules, choices, time
%
% [reader]
% ASP IN SIX LINES
%   a :- b, not c.        a holds if b holds and c is NOT in the answer set (default negation)
%   { a ; b }.            choice: any subset of {a, b}
%   { stay(R) : resort(R) } = k.   choose exactly k resorts
%   :- a, b.              constraint: no answer set has both a and b
%   #maximize { W, T : body }.     optimise the sum of W over distinct tuples (W, T)
%   An answer set is a whole consistent world; clingo first GROUNDS (replaces variables
%   by constants), then SOLVES. Generate (choice) / test (constraints) / optimise.
% [/reader]
%
% RESULTS ON SMALL (rerun: the clingo command above, with -c k=2 or -c k=3)
%   k=2  optimum 5773, 1 stay: {les_saisies, saint_nicolas_de_veroce}
%        = 2552 (hauteluce: tete_de_la_cicle) + 3221 (saint_gervais: arete_de_tricot)
%   k=3  optimum 7773, 2 stays: the two above + plaine_joux OR + flaine
%        (+2000, both in passy: montagne_d_anterne; same commune, so never both)
%   clingo PRINTS -5773 / -7773: it only minimises, so #maximize minimises the opposite.
% RESULTS ON MEDIUM
%   k=3  optimum 22583, 5 stays with --project, 0.03 s
%        185 optimal answer sets WITHOUT --project: same stay, different hidden step/2
%        15 optimal stays if the "distinct communes" constraint is removed
%   k=2  optimum 17777, 6 stays

% --- derived domain (the same definitions as Prolog's resort_massif/2 and highest_summit/3)
resort_commune(R, C) :- resort(R), located_in(R, C), commune(C).
resort_massif(R, M)  :- resort_commune(R, C), summit(S), located_in(S, C), in_massif(S, M).

% best(C, A): A is the highest KNOWN summit altitude of commune C. The guard
% known_summit(C) matters: #max over an empty set is #inf, which is not a number.
%   #max { V : ... } is an AGGREGATE (computes a value); #maximize is OPTIMISATION.
known_summit(C) :- commune(C), summit(S), located_in(S, C), altitude(S, _).
best(C, A) :- known_summit(C), A = #max { V : summit(S), located_in(S, C), altitude(S, V) }.

% --- generate: exactly k resorts, and one massif per chosen resort among its own
{ stay(R) : resort(R) } = k.
1 { step(R, M) : resort_massif(R, M) } 1 :- stay(R).
%   A resort with no massif has an empty choice, so the "1 {...}" bound kills any
%   answer that picks it: such a resort can never be a step.
%   A resort with 2 massifs (saint_nicolas_de_veroce: beaufortain, mont_blanc) may have
%   2 ways to choose its step/2, hence 2 answer sets for 1 stay without --project.
%   On small it never shows: les_saisies already takes beaufortain, so saint_nicolas
%   must take mont_blanc (same counts with or without --project). On medium it does:
%   185 optimal answer sets for 5 distinct stays.

% --- test: two steps never share a massif, nor a commune
:- step(R1, M), step(R2, M), R1 != R2.
:- stay(R1), stay(R2), R1 != R2, resort_commune(R1, C), resort_commune(R2, C).

% --- optimise: the sum, over the steps, of the highest summit of the step's commune.
% The tuple (A, R) counts each resort, so two steps of equal altitude both add up.
% A commune with no known summit altitude adds nothing: unknown is not zero, but it
% is not rewarded either.
#maximize { A, R : stay(R), resort_commune(R, C), best(C, A) }.

% --- display: two answer sets that differ only in step/2 are the same stay
#project stay/1.
#show stay/1.
