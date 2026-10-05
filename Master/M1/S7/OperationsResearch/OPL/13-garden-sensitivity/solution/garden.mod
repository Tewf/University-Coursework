/*********************************************
 * OPL 12.6.0.0 Model
 * Jardin
 *********************************************/

//Assurez-vous d'utiliser c[i] pour acceder au i-eme cout
//et ne supprimez pas et ne changez pas la ligne suivante
float c[1..2] = [4, 5];

// x[1]: square metres of zucchini, x[2]: square metres of turnips
dvar float+ x[1..2];

// harvest in kg: 4 kg/m2 of zucchini, 5 kg/m2 of turnips
maximize c[1] * x[1] + c[2] * x[2];

subject to {
  // at most 8 l of fertilizer A: 2 l/m2 for zucchini, 1 l/m2 for turnips
  fertilizerA:  2 * x[1] + x[2] <= 8;
  // at most 7 l of fertilizer B: 1 l/m2 for zucchini, 2 l/m2 for turnips
  fertilizerB:  x[1] + 2 * x[2] <= 7;
  // at most 3 l of anti-parasites: 1 l/m2 for turnips only
  antiParasite: x[2] <= 3;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("x = "+x);
}
