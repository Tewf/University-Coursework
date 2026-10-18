% Exercise 4 of Lab 6: the left-recursive ancestor/2, which loops under plain
% depth-first SLD and terminates under tabling, then materialised.
% Load with  ?- [tabling].  To see exercise 4.1's loop, comment out the
% directive, reload, run  ?- ancestor(ann, X).  and interrupt with Ctrl-C.

% The directive precedes the clauses and names the predicate with its arity.
:- table ancestor/2.

parent(ann, bob).
parent(ann, beth).
parent(bob, cara).
parent(beth, dan).
parent(cara, evan).

% ancestor(X, Y): transitive closure of parent/2, the recursive call first.
ancestor(X, Y) :-
    ancestor(X, Z),
    parent(Z, Y).
ancestor(X, Y) :-
    parent(X, Y).

% Exercise 5.1: descendant/2 is ancestor/2 with its arguments swapped.
descendant(X, Y) :-
    ancestor(Y, X).

% Exercise 5.2: people with no children. person/1 is the set of names that
% appear in parent/2; \+ parent(X, _) is only meaningful once every parent
% fact is known, which is why childless/1 sits in a stratum above parent/2.
person(X) :-
    parent(X, _).
person(X) :-
    parent(_, X).

childless(X) :-
    person(X),
    \+ parent(X, _).

% materialise(Pred): print every distinct pair of a binary predicate, sorted.
% Example:  ?- materialise(ancestor).
materialise(Pred) :-
    Goal =.. [Pred, A, D],
    findall(A-D, Goal, Pairs),
    sort(Pairs, Sorted),
    write(Sorted),
    nl.
