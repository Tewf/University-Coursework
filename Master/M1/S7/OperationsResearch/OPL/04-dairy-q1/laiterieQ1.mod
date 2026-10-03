/*********************************************
 * OPL 12.6.0.0 Model
 * Laiterie - Question 1
 *********************************************/

//Assurez-vous d'utiliser c[i] pour acceder au i-eme cout 
//et ne supprimez pas et ne changez pas la ligne suivante
float c[1..4] = [20, 25, 15, 0.25];

dvar float+ xAb;   // kg of Abondance made this week
dvar float+ xBe;   // kg of Beaufort made this week
dvar float+ xRe;   // kg of Reblochon made this week
dvar float+ uA;    // litres of Abondance-cow milk left unused and sold
dvar float+ uM;    // litres of Montbeliarde milk left unused and sold
dvar float+ uT;    // litres of Tarine milk left unused and sold

// revenue: cheese at c[1..3] euros per kg, unused milk at c[4] euros per litre
maximize c[1]*xAb + c[2]*xBe + c[3]*xRe + c[4]*(uA + uM + uT);

subject to {
  // Abondance-cow milk: what the cheeses use plus what is sold is the 5000 l milked
  milkA:  5*xAb + 5*xBe + 2*xRe + uA == 5000;
  // Montbeliarde milk: only Abondance cheese uses it, the rest of the 1000 l is sold
  milkM:  3*xAb + uM == 1000;
  // Tarine milk: what the cheeses use plus what is sold is the 4000 l milked
  milkT:  2*xAb + 5*xBe + 4*xRe + uT == 4000;
  // labour in minutes: at most 250 hours this week
  labour: 15*xAb + 30*xBe + 10*xRe <= 250*60;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("Abondance = " + xAb + ", Beaufort = " + xBe + ", Reblochon = " + xRe);
  writeln("unused milk a = " + uA + ", m = " + uM + ", t = " + uT);
}