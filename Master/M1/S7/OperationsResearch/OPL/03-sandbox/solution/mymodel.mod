/*********************************************
 * OPL 12.6.0.0 Model
 * My own model
 *********************************************/

/* The model chosen for the sandbox: the Pomme transport network with overtime
 * (TD1, exercise 2, last question), which no graded exercise covers. Each plant's
 * production is split into tiers of rising unit cost, one variable per tier;
 * the instance is in data1.dat. */

/* data */
int nbPlants = ...;                             // number of plants
int nbRetailers = ...;                          // number of retailers
int nbTiers = ...;                              // number of cost tiers per plant
range plants = 1..nbPlants;
range retailers = 1..nbRetailers;
range tiers = 1..nbTiers;
float transport[plants][retailers] = ...;       // cost of shipping one phone from i to j
float demand[retailers] = ...;                  // phones each retailer must receive
float tierCapacity[plants][tiers] = ...;        // phones plant i can make in tier t
float tierCost[plants][tiers] = ...;            // unit production cost of tier t at plant i
float minProduction = ...;                      // floor on each plant's production

/* pre-computations */
execute INITIALIZE {
  var totalDemand = 0;
  for (var j in retailers) totalDemand += demand[j];
  writeln("Phones to deliver per day: " + totalDemand);
}

dvar float+ x[plants][retailers];   // phones shipped per day from plant i to retailer j
dvar float+ y[plants][tiers];       // phones made per day at plant i within tier t

/* objective */
// transport cost plus production cost, each tier at its own unit cost
minimize sum(i in plants, j in retailers) transport[i][j] * x[i][j]
       + sum(i in plants, t in tiers) tierCost[i][t] * y[i][t];

/* Contraints */
subject to {
  // a plant ships exactly what its tiers make
  forall(i in plants)
    sum(j in retailers) x[i][j] == sum(t in tiers) y[i][t];
  // each retailer receives its demand
  forall(j in retailers)
    sum(i in plants) x[i][j] == demand[j];
  // a tier makes no more than its width
  forall(i in plants, t in tiers)
    y[i][t] <= tierCapacity[i][t];
  // each plant makes at least the agreed floor
  forall(i in plants)
    sum(t in tiers) y[i][t] >= minProduction;
}

/* show solution */
execute {
  writeln("Objective: " + cplex.getObjValue());
  for (var i in plants) {
    for (var t in tiers) writeln("plant " + i + ", tier " + t + " : " + y[i][t]);
    for (var j in retailers) writeln("plant " + i + " -> retailer " + j + " : " + x[i][j]);
  }
}
