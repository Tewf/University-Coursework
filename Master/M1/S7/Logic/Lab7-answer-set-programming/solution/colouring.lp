% Exercise 3: colour a graph so that adjacent nodes differ.
% Run:  clingo colouring.lp 0
% col(N,C): node N has colour C.

node(1..5).
edge(1,2). edge(1,3). edge(2,3).
edge(2,4). edge(3,4). edge(4,5).
color(r;g;b).

% Generate: each node takes exactly one colour.
1 { col(N,C) : color(C) } 1 :- node(N).

% Test: both ends of an edge never share a colour.
:- edge(X,Y), col(X,C), col(Y,C).

#show col/2.
