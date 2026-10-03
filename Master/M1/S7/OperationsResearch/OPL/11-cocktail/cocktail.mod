/*********************************************
 * OPL 12.6.0.0 Model
 * Cocktail
 *********************************************/

//Assurez-vous d'utiliser c[i] pour acceder au i-eme cout
//et ne supprimez pas et ne changez pas la ligne suivante
float c[1..2] = [0.1, 0.2];

// x[1], x[2]: centilitres of drink b1 and of drink b2 in one cocktail
dvar float+ x[1..2];

// profit of one cocktail, in euros
maximize c[1] * x[1] + c[2] * x[2];

subject to {
  // the cocktail holds at least 4 cl
  minVolume:  x[1] + x[2] >= 4;
  // not too bitter: b2 is at least four thirds of b1 (multiplied by 3)
  taste:      3 * x[2] >= 4 * x[1];
  // b2 is scarce: at most 6 cl of it
  maxB2:      x[2] <= 6;
  // at most 1.8 units of alcohol in the cocktail
  maxAlcohol: 0.3 * x[1] + 0.2 * x[2] <= 1.8;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("x = "+x);
}
