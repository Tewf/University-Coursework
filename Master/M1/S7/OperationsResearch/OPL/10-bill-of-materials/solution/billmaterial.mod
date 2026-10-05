/*********************************************
 * OPL 12.6.0.0 Model
 * Dyeing plant program
 *********************************************/

range products = 1..5; //Products: P, Q, MP1, MP2, MP3
range machines = 1..4; //Machines A, B, C, D
float s[products][machines] = ...; //resource consumption of each product on each machine in minutes
float c[products] = ...; //selling price of each product (if positive) or buying price (if negative)

// Bill of materials, fixed by the statement (not part of the .dat file)
range finished = 1..2; // the products sold: P, Q
range bought = 3..5;   // the intermediate products bought: MP1, MP2, MP3
int need[finished][bought] = [[1, 1, 1],  // one P uses one MP1, one MP2 and one MP3
                              [0, 1, 1]]; // one Q uses one MP2 and one MP3
float minutesPerWeek = 40 * 60; // a machine works at most 40 hours a week

// x[i]: units of product i made (P, Q) or bought and processed (MP1, MP2, MP3) in the week
dvar float+ x[products];

// profit: sales of P and Q minus the purchase of the intermediate products (c < 0)
maximize sum(i in products) c[i] * x[i];

subject to {
  // each machine works at most 40 hours (2400 minutes) in the week
  forall(j in machines)
    machineTime: sum(i in products) s[i][j] * x[i] <= minutesPerWeek;
  // enough of each intermediate product is bought for the P and Q assembled
  forall(k in bought)
    enoughParts: x[k] >= sum(f in finished) need[f][k] * x[f];
}

/* Display */
execute {
  writeln("Post-processing: ");
  writeln("The value of the objective is "+cplex.getObjValue());
  writeln("x = "+x);
}
