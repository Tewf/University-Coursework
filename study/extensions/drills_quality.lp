% D10 (quality.lp): resorts with no altitude reported as an inconsistency, and a count.
%   clingo data/small/facts.lp asp/quality.lp ../../study/extensions/drills_quality.lp
has_altitude(R) :- resort(R), altitude(R, _).
inconsistency(resort_without_altitude, R) :- resort(R), not has_altitude(R).
n_issues(N) :- N = #count { K, X : inconsistency(K, X) ; K, A, B : inconsistency(K, A, B) }.
#show n_issues/1.
