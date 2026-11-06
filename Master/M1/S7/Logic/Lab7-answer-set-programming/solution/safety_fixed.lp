% Exercise 2.2, repaired. value/1 is the domain predicate: it supplies the constants
% the grounder substitutes for X, and `not p(X)` then filters them.
% Run:  clingo safety_fixed.lp 0     clingo safety_fixed.lp --text
p(1..3).
value(1..4).
bad(X) :- value(X), not p(X).
