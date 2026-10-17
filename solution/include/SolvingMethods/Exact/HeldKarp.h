// exact travelling salesman problem solver utilizing the held-karp dynamic programming recurrence.
// source: held and karp, "a dynamic programming approach to sequencing problems", j.siam 10(1), 1962.
// human-written, ai-augmented (dalia d2) with claude fable 5.1.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

#include <cstdint>

// configuration boundaries to safeguard memory consumption against host machine constraints
inline constexpr std::uint64_t heldKarpBytesPerState = 2 * sizeof(int);
inline constexpr double heldKarpMemoryFraction = 0.5;
inline constexpr int heldKarpFallbackMaxCities = 24;

// calculates total bytes required to store dynamic programming state matrices for a given node count
std::uint64_t heldKarpTableBytes(int cityCount);

// returns the maximum node size threshold whose allocation table fits cleanly within specified memory bounds
int heldKarpMaxCitiesFor(std::uint64_t memoryBytes);

// returns the absolute upper scaling ceiling tolerated dynamically by the physical memory layout of the running machine
int heldKarpMaxCities();

// computes a mathematically exact optimal tour sequence using an exponential time look-up matrix; throws std::invalid_argument if city size bounds exceed memory safe scaling limits
Tour solveHeldKarp(const Graph& graph);
