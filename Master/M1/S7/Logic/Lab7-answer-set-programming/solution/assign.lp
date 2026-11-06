% Exercise 1 of Lab 7: three talks, three rooms, one talk per room.
% Run:  clingo assign.lp 0            every answer set
%       clingo assign.lp 0 --text     the ground program, unsolved

talk(t1). talk(t2). talk(t3).
room(r1). room(r2). room(r3).

% Generate: each talk takes exactly one room.
1 { assign(T,R) : room(R) } 1 :- talk(T).

% Test: a room holds one talk. Comment this line out for the third question.
:- assign(T1,R), assign(T2,R), T1 != T2.

#show assign/2.
