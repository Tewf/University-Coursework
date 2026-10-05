/*********************************************
 * OPL 12.6.0.0 Model
 * Coals program
 *********************************************/
 
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
float c[1..8] = [12, 14, 17, 10, 13, 9, 15, 11];
float s[1..8] = [0.02, 0.025, 0.01, 0.05, 0.01, 0.05, 0.02, 0.015];

range coals = 1..8;           // coals C1 to C8
int nbInMix = 4;              // exactly this many coal types enter the mix (one per conveyor)
float minShare = 0.05;        // a coal in the mix is at least 5 % of it
float maxSilicon = 0.018;     // the mix holds at most 1.8 % silicon

dvar float+ x[coals];   // kilograms of each coal in one kilogram of mix
dvar boolean y[coals];  // 1 when the coal is part of the mix

// cost of one kilogram of mix
minimize sum(i in coals) c[i] * x[i];

subject to {
  // the parts make up exactly one kilogram
  sum(i in coals) x[i] == 1;
  // exactly four coal types are used
  sum(i in coals) y[i] == nbInMix;
  // a used coal is at least 5 % of the mix, an unused one is absent
  forall(i in coals) {
    x[i] >= minShare * y[i];
    x[i] <= y[i];
  }
  // silicon cap on the whole mix
  sum(i in coals) s[i] * x[i] <= maxSilicon;
  // C1 in the mix forces C3
  y[1] <= y[3];
  // C4 in the mix forces C6
  y[4] <= y[6];
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var i in coals) {
    if (y[i] == 1) writeln("C" + i + " : " + x[i] + " kg");
  }
} 