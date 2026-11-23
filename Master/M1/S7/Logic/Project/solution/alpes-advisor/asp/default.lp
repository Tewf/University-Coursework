% Default rule: a resort is snowy if a known altitude reaches the threshold
% unless there is a known exception (exception/1). Unknown altitude: snow is possible, never certain.
% Run:  clingo data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=brave
#defined exception/1. % avoids a warning if no exception is given

known_altitude(R) :- resort(R), altitude(R, _).

% The default: "not exception(R)" is default negation, so adding an exception fact
% retracts the conclusion (non-monotonic reasoning).
snowy(R) :- resort(R), threshold(T), altitude(R, A), A >= T, not exception(R).

% Unknown altitude: a choice rule, so snowy(R) holds in SOME answer sets (brave) and
% not in others, hence never in all of them (cautious).
{ snowy(R) } :- resort(R), not known_altitude(R), not exception(R).

#show snowy/1.
