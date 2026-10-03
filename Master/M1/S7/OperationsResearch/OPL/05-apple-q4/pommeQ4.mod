/*********************************************
 * OPL 12.6.0.0 Model
 * Pomme - Question 4
 *********************************************/

//Assurez-vous d'utiliser c[i] pour acceder au i-eme cout 
//et ne supprimez pas et ne changez pas la ligne suivante
float c[1..8] = [1.6, 1.85, 0.53, 2.73, 1.43, 2.05, 110, 130];

// c[1..3]: transport cost per phone from Arras to Bruxelles, Paris, Lille (0.01 euro per km)
// c[4..6]: the same from Reims; c[7], c[8]: unit production cost in Arras, Reims
range plants = 1..2;                        // 1 = Arras, 2 = Reims
range retailers = 1..3;                     // 1 = Bruxelles, 2 = Paris, 3 = Lille
float demand[retailers] = [500, 1000, 500]; // half the 2000 phones to Paris, a quarter to each other city
float capacity[plants] = [1200, 1100];      // phones a plant can make per day
float minProduction = 600;                  // the floor agreed with the unions, per plant
float totalOrder = 2000;                    // phones to make per day

dvar float+ x[plants][retailers];   // phones shipped per day from plant i to retailer j
dvar float+ prod[plants];           // phones made per day at plant i

// transport cost of every arc plus production cost of every plant
minimize sum(i in plants, j in retailers) c[3*(i-1)+j] * x[i][j]
       + sum(i in plants) c[6+i] * prod[i];

subject to {
  // a plant ships exactly what it makes
  forall(i in plants)
    sum(j in retailers) x[i][j] == prod[i];
  // each retailer receives its share of the order
  forall(j in retailers)
    sum(i in plants) x[i][j] == demand[j];
  // a plant makes no more than its capacity
  forall(i in plants)
    prod[i] <= capacity[i];
  // a plant makes at least the agreed floor
  forall(i in plants)
    prod[i] >= minProduction;
  // the two plants together make the whole order (already implied by the demands)
  sum(i in plants) prod[i] == totalOrder;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var i in plants) {
    writeln("plant " + i + " makes " + prod[i] + ", ships " + x[i][1] + " / " + x[i][2] + " / " + x[i][3]);
  }
}