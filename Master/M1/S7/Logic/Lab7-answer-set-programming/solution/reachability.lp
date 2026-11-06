% Exercise 5: reachability on a graph with the cycle a -> b -> c -> a.
% Run:  clingo reachability.lp 0

node(a;b;c;d).
e(a,b). e(b,c). e(c,a). e(c,d).

reach(X,Y) :- e(X,Y).
reach(X,Y) :- reach(X,Z), e(Z,Y).

#show reach/2.
