/*********************************************
 * OPL 12.6.0.0 Model
 * Dyeing plant program
 *********************************************/

int n = ...;
float c[1..n][1..n] = ...;

execute {
  writeln("Pre-processing: ");
  //you can compute here any constants (in particular the M values) needed by your model and that depends
  //on the data.
} 

range rows = 1..n;     // row indices of the matrix
range columns = 1..n;  // column indices of the matrix

dvar boolean x[rows][columns];  // 1 when entry (i, j) is one of the picked numbers

// sum of the picked entries
maximize sum(i in rows, j in columns) c[i][j] * x[i][j];

subject to {
  // exactly one entry picked in each row
  forall(i in rows)
    sum(j in columns) x[i][j] == 1;
  // exactly one entry picked in each column
  forall(j in columns)
    sum(i in rows) x[i][j] == 1;
}

/* Affichage de la solution */
execute {
  writeln("Post-processing: ");
  writeln("The value of the objective is "+cplex.getObjValue());
  for (var i in rows) {
    for (var j in columns) {
      if (x[i][j] == 1) writeln("row " + i + " : column " + j + " (" + c[i][j] + ")");
    }
  }
} 