/*********************************************
 * OPL 12.6.0.0 Model
 * Wines (Q2)
 *********************************************/

//Make sure you use c[i] to access the i-th cost
//and do not remove/change the following line
float c[1..3] = [5000, 1000, 4000];

// Data of the wine cooperative (TD1, wines; also 06-wines/InstanceA.dat)
range grapes = 1..3; // Cabernet Franc, Cabernet Sauvignon, Merlot (c[i] = stock in l)
range wines = 1..2;  // blends A and B
float p[grapes][wines] = [[0.30, 0.50],  // share of each grape in one litre of A and of B
                          [0.20, 0.10],
                          [0.50, 0.40]];
float profit[wines] = [7, 5];            // profit in euros per litre of A and of B

// y[i]: price in euros per litre the EU offers for grape i
dvar float+ y[grapes];

// what the EU pays for the whole stock
minimize sum(i in grapes) c[i] * y[i];

subject to {
  // for each blend, the grapes of one litre sell for at least that litre's profit
  forall(j in wines)
    competitive: sum(i in grapes) p[i][j] * y[i] >= profit[j];
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  writeln("y = "+y);
}
