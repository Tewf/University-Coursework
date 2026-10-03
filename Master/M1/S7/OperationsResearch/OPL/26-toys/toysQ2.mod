/*************************************************
 * OPL 12.6.0.0 Model
 * The toy shop program with setup costs
 * authors: Olivier briant and Hadrien cambazard
 *************************************************/

// Data
// load the data
// You should not change the existing code for loading the data but you can add the code you want

int nbToys = ...;                // number of toys
int nbWorkshops = ...;           // number of workshops
int demand = ...;                // the number of toys to produce

range toys      = 1..nbToys;        // interval to denote the set of toys
range workshops = 1..nbWorkshops;   // interval to denote the set of workshops
float prices[toys]           = ...; // the prices of each toy
float capa[workshops]        = ...; // the capacities of each workshop
float times[workshops][toys] = ...; // the production time for each toy and in workshop
float setupCost[toys]        = ...; // the setup cost of each toy (only used in question 2)

// Variables
dvar int+ x[toys];          // number of toys of each type to produce
dvar boolean y[toys];       // 1 when at least one toy of the type is made, so its test machine is bought

// Objective
// sales revenue minus the test machines bought
maximize sum(t in toys) prices[t] * x[t] - sum(t in toys) setupCost[t] * y[t];

// Constraints
subject to {
  // every workshop stays within its capacity in minutes
  forall(w in workshops)
    sum(t in toys) times[w][t] * x[t] <= capa[w];
  // the shared component is available for at most `demand` toys in total
  sum(t in toys) x[t] <= demand;
  // a toy type can only be made once its test machine is bought (demand caps each x[t])
  forall(t in toys)
    x[t] <= demand * y[t];
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var t in toys) {
    writeln("toy " + t + " : " + x[t] + " (machine bought: " + y[t] + ")");
  }
} 