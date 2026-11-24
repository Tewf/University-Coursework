% Detection of inconsistencies: inconsistency(two_altitudes,S), inconsistency(commune_without_department,C),

% inconsistency(asymmetric_neighbour,A,B), inconsistency(summit_without_massif,S).
% Run:  clingo data/small/facts.lp asp/quality.lp
% Every variable occurs in a positive body atom (safety), hence the domain atoms.
%
% RESULTS (one answer set: there is no choice rule, the model is unique)
%   SMALL  two_altitudes aiguille_croche; commune_without_department les_houches;
%          asymmetric_neighbour combloux,sallanches; summit_without_massif none
%   MEDIUM 7 two_altitudes, 4 summit_without_massif
%   Same as Prolog (Part 3) on both instances. ASP gives the whole set at once
%   (one model); Prolog gives one proof at a time.
%   SAFETY: "inconsistency(x, C) :- not has_department(C)." alone is rejected (unsafe):
%   C must appear in a positive atom, here commune(C).

measured(X) :- summit(X).
measured(X) :- resort(X).
% A1 < A2 (not !=) so each pair of altitudes is found once, not twice.
inconsistency(two_altitudes, S) :- measured(S), altitude(S, A1), altitude(S, A2), A1 < A2.

has_department(C) :- commune(C), located_in(C, D), department(D).
inconsistency(commune_without_department, C) :- commune(C), not has_department(C).

inconsistency(asymmetric_neighbour, A, B) :- neighbour(A, B), not neighbour(B, A).

has_massif(S) :- summit(S), in_massif(S, _).
inconsistency(summit_without_massif, S) :- summit(S), not has_massif(S).

% WARNING: there are two inconsistency predicates, use the two "show" directives
#show inconsistency/2.
#show inconsistency/3.
