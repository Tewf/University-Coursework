% Exercise 4.1: five talks, two rooms, three slots.
% at(T,R,S): talk T is in room R at slot S.
% Run:  clingo scheduling.lp 0
% Set drop to 1, 2 or 3 to switch one constraint off:  clingo scheduling.lp -c drop=2 0

#const drop = 0.

talk(t1;t2;t3;t4;t5).
room(r1;r2).
slot(1..3).

speaker(t1,ann). speaker(t2,ann). speaker(t3,bob).
speaker(t4,carl). speaker(t5,bob).

audience(t1,80). audience(t2,30). audience(t3,50).
audience(t4,120). audience(t5,20).

capacity(r1,150). capacity(r2,40).

% Generate: each talk takes exactly one room and one slot.
1 { at(T,R,S) : room(R), slot(S) } 1 :- talk(T).

% 1. A room and a slot hold at most one talk.
:- at(T1,R,S), at(T2,R,S), T1 != T2, drop != 1.

% 2. A talk fits its room.
:- at(T,R,_), audience(T,A), capacity(R,C), A > C, drop != 2.

% 3. A speaker gives one talk per slot.
:- at(T1,_,S), at(T2,_,S), speaker(T1,P), speaker(T2,P), T1 != T2, drop != 3.

#show at/3.
