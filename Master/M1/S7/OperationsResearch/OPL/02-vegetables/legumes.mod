/*********************************************
 * OPL 12.6.0.0 Model
 * Production de legumes
 *********************************************/

//Assurez-vous d'utiliser c[i] pour acceder au i-eme cout 
//et ne supprimez pas et ne changez pas la ligne suivante
float c[1..3] = [4, 2, 3];

dvar float+ xA;   // kg of artichokes grown
dvar float+ xB;   // kg of beets grown
dvar float+ xC;   // kg of carrots grown

// total labour time in hours, c[i] being the hours per kg of vegetable i
minimize c[1]*xA + c[2]*xB + c[3]*xC;

subject to {
  // the local demand: at least 120 kg of vegetables in all
  demand:  xA + xB + xC >= 120;
  // the seaweed solution used stays within its 260 l stock
  seaweed: 1*xA + 3*xB + 5*xC <= 260;
  // the manure solution used stays within its 340 l stock
  manure:  3*xA + 5*xB + 2*xC <= 340;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("xA = " + xA + ", xB = " + xB + ", xC = " + xC);
}