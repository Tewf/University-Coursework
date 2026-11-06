% Exercise 2.1: birds fly unless known to be penguins.
% Run:  clingo tweety.lp 0

bird(tweety).
bird(opus).
penguin(opus).

% flies(X): X is a bird and penguin(X) is absent from the answer set.
flies(X) :- bird(X), not penguin(X).

#show flies/1.
