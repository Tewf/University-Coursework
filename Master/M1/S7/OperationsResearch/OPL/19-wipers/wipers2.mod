/*********************************************
 * OPL 12.6.0.0 Model
 * Wipers program (QUESTION 2)
 *********************************************/
 
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
float c[1..6] = [400, 600, 200, 250, 150, 230];


range machines = 1..4;                       // machines A, B, C, D in that order
float rateEG3P[machines] = [300, 300, 400, 0]; // EG3P made per hour on each machine
float rateEG5P[machines] = [200, 100, 0, 300]; // EG5P made per hour on each machine
float hoursPerDay = 8;                       // an operator's working day
float minEG3P = 1800;                        // daily EG3P to produce at least
float minEG5P = 1600;                        // daily EG5P to produce at least

dvar float+ t[machines];   // hours each machine runs today
dvar boolean y[machines];  // 1 when the machine runs at all (needed for C and D's fixed costs)

// hourly costs c[1..4], plus the fixed costs c[5] of C and c[6] of D when they are used
minimize sum(m in machines) c[m] * t[m] + c[5] * y[3] + c[6] * y[4];

subject to {
  // enough EG3P wipers for the day
  sum(m in machines) rateEG3P[m] * t[m] >= minEG3P;
  // enough EG5P wipers for the day
  sum(m in machines) rateEG5P[m] * t[m] >= minEG5P;
  // a machine runs at most the operator's 8 hours, and only if it is switched on
  forall(m in machines)
    t[m] <= hoursPerDay * y[m];
  // question 2: A and C cannot both be used
  y[1] + y[3] <= 1;
  // question 2: any use of B forces at least one hour on C
  t[3] >= y[2];
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var m in machines) {
    writeln("machine " + m + " : " + t[m] + " h, used = " + y[m]);
  }
}
