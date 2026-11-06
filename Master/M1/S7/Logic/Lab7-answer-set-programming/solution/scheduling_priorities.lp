% Exercise 4.3. Run:  clingo scheduling.lp scheduling_priorities.lp 0 --opt-mode=optN
% Level 2 is compared first: the sum of the slots of Ann's talks.
% Level 1 only breaks ties: the talks away from their preferred slot.

prefers(t4,1). prefers(t3,1). prefers(t1,3).

#minimize { S@2,T : speaker(T,ann), at(T,_,S) }.
#minimize { 1@1,T : prefers(T,P), at(T,_,S), S != P }.
