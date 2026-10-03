/*********************************************
 * OPL 12.6.0.0 Model
 * Bin packing program
 *********************************************/


//Make sure you use c[i] to access the i-th size 
//and do not remove/change the four following lines:
int NbObj = 15;
int W = 20;
range N =1..NbObj;
float c[N] = [6,6,6,7,7,7,8,8,8,9,9,9,10,10,10];

range B = 1..NbObj;          // candidate bins: one per object is always enough

dvar boolean x[N][B];  // 1 when object i goes into bin b
dvar boolean y[B];     // 1 when bin b is used

// number of bins used
minimize sum(b in B) y[b];

subject to{
  // every object goes into exactly one bin
  forall(i in N)
    sum(b in B) x[i][b] == 1;
  // a bin holds at most W, and nothing at all if it is not used
  forall(b in B)
    sum(i in N) c[i] * x[i][b] <= W * y[b];
  // symmetry breaking: the used bins are the first ones
  forall(b in B : b < NbObj)
    y[b + 1] <= y[b];
}

/* show solution */
execute {
   writeln("Value of the objective is: "+cplex.getObjValue());
   for (var b in B) {
     for (var i in N) {
       if (x[i][b] == 1) writeln("object " + i + " (size " + c[i] + ") in bin " + b);
     }
   }
}
