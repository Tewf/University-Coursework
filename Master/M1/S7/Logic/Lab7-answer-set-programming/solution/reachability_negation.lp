% Exercise 5, question 3. Run:  clingo reachability.lp reachability_negation.lp 0
unreach(X,Y) :- node(X), node(Y), not reach(X,Y).
#show unreach/2.
