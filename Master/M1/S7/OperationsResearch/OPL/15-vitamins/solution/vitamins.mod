/*********************************************
 * OPL 12.6.0.0 Model
 * Vitamins
 *********************************************/

//Data declarations.
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following line
int nbFood = 6;
range food = 1 .. nbFood;

float c[food] = [35, 30, 60, 50, 27, 22];

// Vitamin content of the foods and the family's needs, from the statement's table
range vitamins = 1 .. 2; // 1 = vitamin A, 2 = vitamin C
float content[vitamins][food] = [[1, 0, 2, 2, 1, 2],  // units of A per kg of each food
                                 [0, 1, 3, 1, 3, 2]]; // units of C per kg of each food
float need[vitamins] = [9, 19]; // units of A and of C the family needs

//Decision variables.
// x[f]: kilograms of food f bought
dvar float+ x[food];

//Objective function.
// purchase cost of the food
minimize sum(f in food) c[f] * x[f];

//Constraints
subject to {
    // the food bought brings at least the units needed of each vitamin
    forall(v in vitamins)
      enoughVitamin: sum(f in food) content[v][f] * x[f] >= need[v];
}

// Display
execute {
  writeln("Post treatment: ");
  writeln("The objectif's value is  "+cplex.getObjValue());
  writeln("x = "+x);
} 