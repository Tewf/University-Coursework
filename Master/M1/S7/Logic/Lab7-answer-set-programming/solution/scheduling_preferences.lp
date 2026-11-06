% Exercise 4.2. Run:  clingo scheduling.lp scheduling_preferences.lp 0 --opt-mode=optN
% The cost is the number of talks away from their preferred slot; T in the tuple makes
% each such talk count once, and separately from the others.

prefers(t4,1). prefers(t3,1). prefers(t1,3).

#minimize { 1,T : prefers(T,P), at(T,_,S), S != P }.
