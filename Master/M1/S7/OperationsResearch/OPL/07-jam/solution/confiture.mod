/*********************************************
 * OPL 12.6.0.0 Model
 * Jam - Confiture
 *********************************************/

//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
float c[1..2] = [3, 5];

dvar float+ xR;   // pots of rhubarb jam made
dvar float+ xS;   // pots of strawberry jam made

// profit in euros, c[1] per rhubarb pot and c[2] per strawberry pot
maximize c[1]*xR + c[2]*xS;

subject to {
  // rhubarb: 1 kg per rhubarb pot, 4 kg in stock
  rhubarb:      1*xR <= 4;
  // strawberries: 2 kg per strawberry pot, 12 kg in stock
  strawberries: 2*xS <= 12;
  // sugar: 3 kg per rhubarb pot and 2 kg per strawberry pot, 18 kg in stock
  sugar:        3*xR + 2*xS <= 18;
}

// Display
execute {
  writeln("Post treatment: ");
  writeln("The objectif's value is  "+cplex.getObjValue());
  writeln("rhubarb pots = " + xR + ", strawberry pots = " + xS);
}