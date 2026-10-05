/*********************************************
 * OPL 12.6.0.0 Model
 * Dual program
 *********************************************/

//Formulate the dual of
//min z = 5x_1 + 6x_2 + 10x_3
//        2x_1 + 2x_2 +   x_3 >= 30
//        2x_1 +  x_2 -  2x_3 <= 10
//         x_1,   x_2,    x_3 >= 0
//WARNING: recall that you CAN NOT change the array c
 
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
float c[1..2] = [30, 10];

// y[1]: dual variable of the primal's >= row (so y[1] >= 0)
// y[2]: dual variable of the primal's <= row (so y[2] <= 0 in a minimisation's dual)
dvar float y[1..2];

//You are not allowed to change the objective to "minimize"
// the primal's right-hand sides weighted by the dual variables
maximize c[1] * y[1] + c[2] * y[2];

subject to {
  // one row per primal variable x_j >= 0: column of x_j times y <= cost of x_j
  dualX1: 2 * y[1] + 2 * y[2] <= 5;
  dualX2: 2 * y[1] +     y[2] <= 6;
  dualX3:     y[1] - 2 * y[2] <= 10;
  // signs: >= row in a min gives y[1] >= 0, <= row gives y[2] <= 0
  signY1: y[1] >= 0;
  signY2: y[2] <= 0;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("y = "+y);
} 