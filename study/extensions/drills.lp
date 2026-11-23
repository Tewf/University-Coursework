% Drill solutions, ASP side. Run each with its command below, from solution/alpes-advisor/.
% D8 (stay.lp): every step at least min_alt high, through its commune's best summit.
%   clingo data/small/facts.lp asp/params.lp asp/stay.lp ../../study/extensions/drills.lp 0 --opt-mode=optN --project -c min_alt=2400
#const min_alt=0.
:- stay(R), resort_commune(R, C), best(C, A), A < min_alt.
:- stay(R), resort_commune(R, C), not known_summit(C), min_alt > 0.
% D9 (stay.lp): at least one step in Savoie.
in_savoie(R) :- resort_commune(R, C), located_in(C, savoie).
:- #count { R : stay(R), in_savoie(R) } < 1.
