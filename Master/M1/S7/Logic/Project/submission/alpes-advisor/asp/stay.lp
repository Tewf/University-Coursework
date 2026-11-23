% Stay: k steps (resorts), distinct massifs, distinct communes, #maximize.

% Atoms: step(S,M); only stay(S) is displayed (#project, #show).
% Run:  clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN

% --- derived domain (the same definitions as Prolog's resort_massif/2 and highest_summit/3)
resort_commune(R, C) :- resort(R), located_in(R, C), commune(C).
resort_massif(R, M)  :- resort_commune(R, C), summit(S), located_in(S, C), in_massif(S, M).

% best(C, A): A is the highest KNOWN summit altitude of commune C. The guard
% known_summit(C) matters: #max over an empty set is #inf, which is not a number.
known_summit(C) :- commune(C), summit(S), located_in(S, C), altitude(S, _).
best(C, A) :- known_summit(C), A = #max { V : summit(S), located_in(S, C), altitude(S, V) }.

% --- generate: exactly k resorts, and one massif per chosen resort among its own
{ stay(R) : resort(R) } = k.
1 { step(R, M) : resort_massif(R, M) } 1 :- stay(R).
%   A resort with no massif has an empty choice, so the "1 {...}" bound kills any
%   answer that picks it: such a resort can never be a step.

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
