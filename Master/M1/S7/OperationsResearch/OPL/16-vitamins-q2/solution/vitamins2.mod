/*********************************************
 * OPL 12.6.0.0 Model
 * Vitamins 2
 *********************************************/

//Data declarations.
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
int nbVitamins = 2;
range vitamins = 1 .. nbVitamins;

float c[vitamins] = [9,19];

// The six foods of the diet problem (15-vitamins), from the statement's table
range food = 1 .. 6;
float content[vitamins][food] = [[1, 0, 2, 2, 1, 2],  // units of A per kg of each food
                                 [0, 1, 3, 1, 3, 2]]; // units of C per kg of each food
float price[food] = [35, 30, 60, 50, 27, 22];         // price of each food per kg

//Decision variables.
// w[v]: selling price of one unit of vitamin v in tablets (w[1] = w_A, w[2] = w_C)
dvar float+ w[vitamins];

//Objective function.
// what the family pays for the units it needs (c = the needs, 9 of A and 19 of C)
maximize sum(v in vitamins) c[v] * w[v];

//Constraints
subject to {
    // competitive: the vitamins of one kg of a food cost no more in tablets than that kg
    forall(f in food)
      competitive: sum(v in vitamins) content[v][f] * w[v] <= price[f];
}

// Display
execute {
  writeln("Post treatment: ");
  writeln("The objectif's value is  "+cplex.getObjValue());
  writeln("w = "+w);
} 