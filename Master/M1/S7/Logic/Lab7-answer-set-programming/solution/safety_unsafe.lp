% Exercise 2.2: clingo refuses this file, on purpose. X occurs only under `not`.
p(1..3).
bad(X) :- not p(X).
