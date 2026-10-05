/*************************************************
 * OPL 12.6.0.0 Model
 * Entrepôts pour produits toxiques
 * author: Pierre Lemaire
 *************************************************/
 
//Data
// You should not change the existing code for loading the data but you can add the code you want
int n = ...;           // nombre de produits
range I = 1..n;
int c[I][I] = ...;     // matrice d'incompatibilités

range K = 1..n;         // candidate warehouses: one per product is always enough

//Variables
dvar boolean x[I][K];   // 1 when product i is stored in warehouse k
dvar boolean y[K];      // 1 when warehouse k is used

//Objective
// number of warehouses used
minimize sum(k in K) y[k];

//Constraints
subject to {
  // every product is stored in exactly one warehouse
  forall(i in I)
    sum(k in K) x[i][k] == 1;
  // a product only goes into a used warehouse
  forall(i in I, k in K)
    x[i][k] <= y[k];
  // two incompatible products never share a warehouse (either half of c may flag the pair)
  forall(i in I, j in I, k in K : i < j && (c[i][j] == 1 || c[j][i] == 1))
    x[i][k] + x[j][k] <= 1;
  // symmetry breaking: the used warehouses are the first ones
  forall(k in K : k < n)
    y[k + 1] <= y[k];
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var i in I) {
    for (var k in K) {
      if (x[i][k] == 1) writeln("produit " + i + " -> entrepot " + k);
    }
  }
} 