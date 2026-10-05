/*********************************************
 * OPL 12.6.0.0 Model
 * Airline
 *********************************************/

//Data declarations.
// do not remove/change the following lines
int n = ...; // number of shifts
int h = ...; // number of time intervals where a specific demand has been identified
range timeslots = 1..h; // interval to represent all timeslots
range shifts = 1..n;    // interval to represent all shifts
int demand[timeslots] = ...; // number of workers expected in each timeslots
float c[shifts] = ...; //cost of a worker in a given shift
int shiftdef[timeslots][shifts] = ...; // shiftdef[i][j] = 1 iff the j-th shift covers the i-th timeslot


//Decision variables.
// x[j]: number of agents assigned to shift j each day
// (int+ for Question 2; with float+ instead, the same plan comes out, see README)
dvar int+ x[shifts];

//Objective function.
// total daily personnel cost
minimize sum(j in shifts) c[j] * x[j];

//Constraints
subject to {
  // in every timeslot, the shifts covering it bring at least the agents needed
  forall(i in timeslots)
    coverage: sum(j in shifts) shiftdef[i][j] * x[j] >= demand[i];
}

// Display
execute {
  writeln("Post treatment: ");
  writeln("The objectif's value is  "+cplex.getObjValue());
  writeln("x = "+x);
} 