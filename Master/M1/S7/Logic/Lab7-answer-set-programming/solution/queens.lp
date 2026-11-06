% Exercise 6.1 and 6.2: n queens, constraints on columns and diagonals.
% Run:  clingo queens.lp -c n=8 0     clingo queens.lp -c n=16 --stats
% q(R,C): a queen stands on row R, column C.

#const n = 8.

1 { q(R,C) : C = 1..n } 1 :- R = 1..n.
:- q(R1,C), q(R2,C), R1 < R2.
:- q(R1,C1), q(R2,C2), R1 < R2, R2 - R1 == |C1 - C2|.

#show q/2.
