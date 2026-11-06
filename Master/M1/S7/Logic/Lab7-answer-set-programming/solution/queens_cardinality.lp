% Exercise 6.3: the same problem with one cardinality rule per column and per diagonal,
% where queens.lp pairs up queens.
% Run:  clingo queens_cardinality.lp -c n=8 0     clingo queens_cardinality.lp -c n=16 --stats

#const n = 8.

1 { q(R,C) : C = 1..n } 1 :- R = 1..n.
1 { q(R,C) : R = 1..n } 1 :- C = 1..n.
{ q(R,C) : R = 1..n, C = 1..n, R + C = S } 1 :- S = 2..2*n.
{ q(R,C) : R = 1..n, C = 1..n, R - C = D } 1 :- D = -(n-1)..(n-1).

#show q/2.
