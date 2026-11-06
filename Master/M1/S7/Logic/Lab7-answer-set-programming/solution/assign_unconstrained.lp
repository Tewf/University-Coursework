% Exercise 1, third question: assign.lp without its integrity constraint.
talk(t1). talk(t2). talk(t3).
room(r1). room(r2). room(r3).
1 { assign(T,R) : room(R) } 1 :- talk(T).
#show assign/2.
