/*************************************************
 * OPL 12.6.0.0 Model
 * The wine production problem
 * authors: Hadrien cambazard
 *************************************************/
 
//Data
// You should not change the existing code for loading the data but you can add the code you want
int n = ...; //load n (the number of wines) from the file 
int m = ...; //load m (the number of blends) from the file
range wines = 1..n;
range grapes = 1..m;
float c[wines] = ...; // load the cost c_j of each wine j
float s[grapes] = ...; // load the stock s_i of each grape i
int p[grapes][wines] = ...; // load p_ij the pourcentage (an integer in {0,...,100}) of grape i needed for wine j
float d[wines] = ...; // load d_j the minimum demand of wine j
float v = ...; //price of resell of one liter of blend (any type of grape)

//Variables
dvar float+ x[wines];    // litres of wine j produced
dvar float+ r[grapes];   // litres of grape i left over and resold at v

//Pre-processing
execute INITIALIZE {
    
}  

//Objective
// profit of the wines plus the resale of the leftover grape juice
maximize sum(j in wines) c[j] * x[j] + v * sum(i in grapes) r[i];

//Constraints
subject to {
  // grape i used by the blends (p in percent) plus grape i resold stays within its stock
  forall(i in grapes)
    sum(j in wines) 0.01 * p[i][j] * x[j] + r[i] <= s[i];
  // each wine meets its minimum demand
  forall(j in wines)
    x[j] >= d[j];
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var j in wines) writeln("wine " + j + " : " + x[j] + " l");
  for (var i in grapes) writeln("grape " + i + " resold : " + r[i] + " l");
}