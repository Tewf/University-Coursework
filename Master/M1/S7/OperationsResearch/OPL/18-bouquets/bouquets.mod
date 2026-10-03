/*********************************************
 * OPL 12.6.0.0 Model
 * C'est le bouquet !
 * Pierre Lemaire, 2017-10-18
 *********************************************/
 
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
float c[1..4] = [11,23,15,20];

// Bunches A, B, C, D: flowers in each, and how many flowers Alice wants
int flowers[1..4] = [17, 22, 19, 18];
int wanted = 40;

// x[b] = 1 if bunch b is bought (each bunch exists only once)
dvar boolean x[1..4];

// total price of the bunches bought
minimize sum(b in 1..4) c[b] * x[b];

subject to {
  // the bunches bought hold at least 40 flowers
  enoughFlowers: sum(b in 1..4) flowers[b] * x[b] >= wanted;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("x = "+x);
} 