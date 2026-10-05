/*********************************************
 * OPL 12.6.0.0 Model
 * SuperSteel
 *********************************************/

//Assurez-vous d'utiliser c[i] pour acceder au i-eme cout 
//et ne supprimez pas et ne changez pas la ligne suivante
float c[1..3] = [20, 25, 22];

// All quantities are in kg, so that c[i] (euros per kg) gives euros.
dvar float+ xA;     // kg of aluminium bought and melted in
dvar float+ xF;     // kg of iron bought and melted in
dvar float+ xZ;     // kg of zinc bought and melted in
dvar float+ xTot;   // kg of alloy produced (the sum of the three, kept for readability)

// purchase cost in euros
minimize c[1]*xA + c[2]*xF + c[3]*xZ;

subject to {
  // aluminium on the market: 40 tonnes at most
  xA <= 40000;
  // iron on the market: 30 tonnes at most
  xF <= 30000;
  // zinc on the market: 20 tonnes at most
  xZ <= 20000;
  // the alloy is exactly the three metals put together
  xA + xF + xZ == xTot;
  // carbon at most 3 % of the alloy (zinc holds none)
  0.016*xA + 0.035*xF <= 0.03*xTot;
  // carbon at least 2 % of the alloy
  0.016*xA + 0.035*xF >= 0.02*xTot;
  // manganese at most 1.7 % of the alloy
  0.013*xA + 0.008*xF + 0.04*xZ <= 0.017*xTot;
  // manganese at least 1.2 % of the alloy
  0.013*xA + 0.008*xF + 0.04*xZ >= 0.012*xTot;
  // at least 60 tonnes of alloy
  xTot >= 60000;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("aluminium = " + xA + " kg, iron = " + xF + " kg, zinc = " + xZ + " kg, alloy = " + xTot + " kg");
}