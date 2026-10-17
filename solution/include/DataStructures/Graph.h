// base abstract interface representing an undirected graph with integer edge weights.
// human-written, ai-augmented (dalia d2) with claude fable 5.1

#pragma once

#include "DataStructures/Subset.h"

#include <memory>
#include <vector>

class SubgraphView;

class Graph {
public:
    // virtual destructor to guarantee safe recursive deallocations in derived classes
    virtual ~Graph() = default;

    //        virtual structural query interface 

    // returns total vertices (n) present inside the graph layout
    virtual int vertexCount() const = 0;

    // returns total distinct undirected edges present inside the layout
    virtual int edgeCount() const = 0;

    // returns true if an edge exists between nodes u and v; throws std::invalid_argument if indices are out of bounds
    virtual bool edgeExists(int u, int v) const = 0;

    // returns edge cost; throws std::invalid_argument if indices are bad or if no connection exists
    virtual int weight(int u, int v) const = 0;

    // returns neighbor vertex indices connected to u, guaranteed in increasing order
    virtual std::vector<int> neighbours(int u) const = 0;

    //          mutation interfaces

    // appends an isolated vertex to the graph matrix buffer and returns its index identifier
    virtual int addVertex() = 0;

    // establishes an edge or updates its weight; throws std::invalid_argument if inputs or weights are invalid
    virtual void addEdge(int u, int v, int weight) = 0;

    // removes connection between u and v safely; no-op if connection does not exist
    virtual void removeEdge(int u, int v) = 0;

    // duplication cloning interfaces

    // clones the exact graph state using the same underlying storage layout
    virtual std::unique_ptr<Graph> copy() const = 0;

    //       concrete shared structural utilities

    // returns true if vertex index u sits inside standard 0 to n-1 bounds
    bool hasVertex(int u) const;

    // returns true if every distinct vertex pair is connected; can be overridden by subclasses for O(1) performance
    virtual bool isComplete() const;

    // constructs a lightweight virtual subgraph window overlay mapped over a specific subset of nodes
    SubgraphView inducedSubgraph(const subset::Subset& vertices) const;

protected:
    // centralized vertex index assertion checks shared across all concrete implementations
    void checkVertex(int u, const char* where) const;

    // centralized validation constraints for edge parameters shared across implementations
    void checkEdgeArguments(int u, int v, int weight, const char* where) const;
};
