/*********************************************
 * OPL 12.6.0.0 Model
 * Gestion d'un reseau d'eau
 * Auteurs : Hadrien Cambazard, Maxime Ogier
 *********************************************/

//Donnees
// Vous ne devez pas modifier le code existant pour charger les donnees, 
// mais vous pouvez ajouter le code que vous voulez
int nbS = ...;      // nombre de sources
int nbD = ...;      // nombre de destinations
int nbK = ...;      // nombre de stations intermediaires
range sources = 1..nbS;                         // ensemble des sources
range destinations = nbS+nbK+1..nbS+nbK+nbD;    // ensemble des destinations
range stations = nbS+1..nbS+nbK;                // ensemble des stations
range points = 1..nbS+nbK+nbD;                  // ensemble de tous les points
int O[sources] = ...;               // quantite maximale fournie par les sources    
int R[destinations] = ...;          // demande aux destinations
int pRest[stations] = ...;          // probabilite de restitution de l'eau par les stations
int capa[points][points] = ...;     // capacites du reseau : definie pour toute paire de points
                                    // 0 signifie que l'arc n'existe pas
{int} deltaPlus[points] = ...;      // ids des sucesseurs de chaque point
{int} deltaMoins[points] = ...;     // ids des predecesseurs de chaque point


//Variables
dvar float+ x[points][points];      // litres flowing through the pipe from i to j
dvar float+ qIn[sources];           // litres drawn from source s
dvar float+ qOut[destinations];     // litres delivered to destination d

//Objectif
// the total drawn from all the sources
minimize sum(s in sources) qIn[s];

//Contraintes
subject to {
  // a station releases only pRest[k] % of what it receives
  forall(k in stations)
    sum(j in deltaPlus[k]) x[k][j] == 0.01 * pRest[k] * sum(i in deltaMoins[k]) x[i][k];
  // what leaves a source is what is drawn from it
  forall(s in sources)
    qIn[s] == sum(j in deltaPlus[s]) x[s][j];
  // a source cannot give more than its maximum
  forall(s in sources)
    qIn[s] <= O[s];
  // what reaches a destination is what is delivered to it
  forall(d in destinations)
    qOut[d] == sum(i in deltaMoins[d]) x[i][d];
  // a destination receives at least its demand
  forall(d in destinations)
    qOut[d] >= R[d];
  // no pipe carries more than its capacity (0 where there is no pipe)
  forall(i in points, j in points)
    x[i][j] <= capa[i][j];
}

/* Affichage de la solution */
execute {
    writeln("Post-traitement: ");
    writeln("La valeur de l'objectif est de "+cplex.getObjValue());
    for (var i in points)
      for (var j in points)
        if (x[i][j] > 0) writeln("x[" + i + "][" + j + "] = " + x[i][j]);
}