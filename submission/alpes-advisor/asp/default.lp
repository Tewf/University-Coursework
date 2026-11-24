% Default rule: a resort is snowy if a known altitude reaches the threshold
% unless there is a known exception (exception/1). Unknown altitude: snow is possible, never certain.
% Run:  clingo data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=brave
%
% HOW TO RUN (from alpes-advisor/)
%   ... asp/default.lp 0                        all answer sets (4 on small)
%   ... asp/default.lp 0 --enum-mode=brave      atoms true in SOME answer set  (possible)
%   ... asp/default.lp 0 --enum-mode=cautious   atoms true in ALL answer sets  (certain)
%   add an exception: put  exception(flaine).  in a file and add it to the command.
%
% RESULTS ON SMALL
%   4 answer sets: 2 resorts with unknown altitude, each snowy or not (2 x 2).
%   brave    : flaine, les_saisies, domaine_de_praz_sur_arly, saint_nicolas_de_veroce
%   cautious : flaine, les_saisies
%   plaine_joux (1360 m, known, below 1500) is in neither.
%   + exception(flaine): flaine leaves BOTH; brave = les_saisies + the 2 unknown,
%     cautious = les_saisies.
%   KEY   adding a fact removed a conclusion: default negation is non-monotonic.

#defined exception/1. % avoids a warning if no exception is given

known_altitude(R) :- resort(R), altitude(R, _).

% The default: "not exception(R)" is default negation, so adding an exception fact
% retracts the conclusion (non-monotonic reasoning).
snowy(R) :- resort(R), threshold(T), altitude(R, A), A >= T, not exception(R).

% Unknown altitude: a choice rule, so snowy(R) holds in SOME answer sets (brave) and
% not in others, hence never in all of them (cautious).
{ snowy(R) } :- resort(R), not known_altitude(R), not exception(R).

#show snowy/1.
