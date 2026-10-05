/*********************************************
 * OPL 12.6.0.0 Model
 * Cars program
 *********************************************/
 
//Make sure you use c[i] to access the i-th cost 
//and do not remove/change the following three lines
range cars = 1..15;
range lines = 1..2;
float c[cars] = [4, 4.5, 5, 4.1, 2.4, 5.2, 3.7, 3.5, 3.2, 4.5, 2.3, 3.3, 3.8, 4.6, 3];

dvar boolean x[cars][lines];  // 1 when car i parks on side l of the street
dvar float+ L;                // length of street used on the fuller side

// the longer of the two parked lines, kept as short as possible
minimize L;

subject to {
  // every car parks on exactly one side
  forall(i in cars)
    sum(l in lines) x[i][l] == 1;
  // each side's parked length stays within L
  forall(l in lines)
    sum(i in cars) c[i] * x[i][l] <= L;
}

/* Affichage de la solution */
execute {
  writeln("Post-traitement: ");
  writeln("La valeur de l'objectif est de "+cplex.getObjValue());
  for (var i in cars) {
    for (var l in lines) {
      if (x[i][l] == 1) writeln("car " + i + " parks on side " + l);
    }
  }
} 