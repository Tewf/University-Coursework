% Exercise 1 of Lab 6: a family tree as facts, and three relations derived from it.
% Load with  ?- [kinship].  then query grandparent/2, sibling/2, ancestor/2.

% parent(X, Y): X is a parent of Y. The five facts the lab gives.
parent(ann, bob).
parent(ann, beth).
parent(bob, cara).
parent(beth, dan).
parent(cara, evan).

% grandparent(X, Z): X is a parent of a parent of Z.
grandparent(X, Z) :-
    parent(X, Y),
    parent(Y, Z).

% sibling(X, Y): X and Y share a parent and are distinct.
% \== is checked last, once both variables are bound, so it compares two
% constants and never two unbound variables (which \== would call distinct).
sibling(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \== Y.

% ancestor(X, Y): transitive closure of parent/2. Base clause first, recursion
% on the right (right recursion), so plain depth-first search terminates on
% acyclic data. The left-recursive variant that needs tabling is in tabling.pl.
ancestor(X, Y) :-
    parent(X, Y).
ancestor(X, Y) :-
    parent(X, Z),
    ancestor(Z, Y).
