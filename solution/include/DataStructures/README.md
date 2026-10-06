# DataStructures/

The types every solving method takes or returns.

| Path | Holds |
|---|---|
| `Graph.h` | any undirected weighted graph, the interface every storage implements, in Boost's vocabulary |
| [`Graph/`](Graph/) | the storages behind `Graph`, and the complete-graph subclass |
| `Tour.h` | the order in which a method visits the cities: every method's result |
| `Subset.h` | subsets of the cities as bit strings, and an iterator over those of a given size; TP5's class |
