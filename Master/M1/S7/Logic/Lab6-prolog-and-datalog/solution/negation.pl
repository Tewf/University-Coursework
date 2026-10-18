% Exercise 3 of Lab 6: negation as failure (\+) and the closed-world assumption.
% Load with  ?- [negation].  Exercise 3.2 adds the fact  penguin(tweety).
% either by editing this file or at the prompt with  ?- assertz(penguin(tweety)).
% (penguin/1 is declared dynamic so that the prompt may add to it).

:- dynamic penguin/1.

bird(tweety).
bird(pengu).
penguin(pengu).

% flies(X): X is a bird that is not provably a penguin.
% \+ penguin(X) must come after bird(X) has bound X: a negated goal with an
% unbound variable asks "is there no penguin at all?", not "is X not one?".
flies(X) :-
    bird(X),
    \+ penguin(X).

% The kinship facts of exercise 1, so that  ?- \+ parent(ann, dan).  can be
% asked here as exercise 3.3 does.
parent(ann, bob).
parent(ann, beth).
parent(bob, cara).
parent(beth, dan).
parent(cara, evan).
