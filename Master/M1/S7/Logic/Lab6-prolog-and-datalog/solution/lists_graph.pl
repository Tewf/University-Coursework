% Exercise 2 of Lab 6: two list predicates written from the [Head | Tail]
% structure, and reachability in a cyclic graph that must terminate.

% my_append(Xs, Ys, Zs): Zs is Xs followed by Ys.
% Recursion on the first list; with Xs and Ys unbound and Zs bound it
% enumerates every split of Zs, because the two clauses are tried in turn.
my_append([], Ys, Ys).
my_append([X | Xs], Ys, [X | Zs]) :-
    my_append(Xs, Ys, Zs).

% my_member(X, List): X unifies with some element of List.
my_member(X, [X | _]).
my_member(X, [_ | Tail]) :-
    my_member(X, Tail).

% The lab's graph. d -> a closes a cycle a -> b -> c -> d -> a.
edge(a, b).
edge(b, c).
edge(c, d).
edge(b, e).
edge(d, a).

% path(X, Y): the lab's definition, kept as given. Right-recursive, yet on
% cyclic data the SLD tree has an infinite branch: ?- path(a, X) returns the
% same nodes again and again and never finitely fails.
path(X, Y) :-
    edge(X, Y).
path(X, Y) :-
    edge(X, Z),
    path(Z, Y).

% reach(X, Y): Y is reachable from X, each node reported exactly once.
% The visited list is the accumulator that bounds the depth: a node already
% in it is never expanded again, so every derivation is at most as long as
% the number of nodes.
reach(X, Y) :-
    reach(X, Y, [X]).

% reach(X, Y, Visited): one step from X to an unvisited node, which is either
% the answer or the start of a longer walk.
reach(X, Y, Visited) :-
    edge(X, Y),
    \+ my_member(Y, Visited).
reach(X, Y, Visited) :-
    edge(X, Z),
    \+ my_member(Z, Visited),
    reach(Z, Y, [Z | Visited]).
