// What the visualization page shows about each method of the table: its idea,
// its costs for a given number of cities, the time it would take here, whether
// it fits this machine and whether it is written yet. An extra: the subject
// does not ask for it.
// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-02. DALIA D3, see the report.

#pragma once

#include <string>
#include <vector>

// How one step is timed: so many steps over a table of so many ints, 32 MB,
// larger than a laptop's caches, as Held-Karp's tables are. PROVISIONAL.
inline constexpr int stepTimingSteps = 1 << 23;
inline constexpr int stepTimingTableInts = 1 << 23;

// One method, as the page shows it for an instance of `cityCount` cities.
struct MethodDescription {
    std::string name;      // the name -m accepts
    std::string idea;      // one line: what the method does
    std::string time;      // its time, as a formula in n
    std::string memory;    // its memory, as a formula in n
    double steps = 0;      // the time formula's count for this n, before constants
    double seconds = 0;    // the time it would take here: steps x secondsPerStep()
    double bytes = 0;      // the memory its tables take for this n
    int fitsUpTo = 0;      // the most cities this machine takes; 0: no limit
    bool fits = true;      // false when this machine refuses the instance
    bool written = true;   // false while the method throws "not written yet"
};

// The seconds one step of the time formulas takes on this machine, timed once
// per run of the program: a stand-in for Held-Karp's inner step, the same for
// every method so that one written or not gets a time. A step is one read of
// the table at a scattered place, as the subsets are, one weight read, an add
// and a compare.
double secondsPerStep();

// One description per name of solvingMethodNames(), in that order, for an
// instance of `cityCount` cities.
//   idea, time, memory: from the method's header; "no description yet" for a
//     name the descriptions do not know
//   steps and bytes: trivial and random n and 4n; furthest-pair-insertion 2n^2 and 8n; held-karp (n-1)(n-2) 2^(n-3)
//     and heldKarpTableBytes(n); nearest-neighbour n(n-1)/2 and 5n;
//     greedy-edge m log2 m and 12m, with m = n(n-1)/2; 0 when unknown
//   seconds: steps x secondsPerStep(); 0 when the steps are unknown
//   fitsUpTo: held-karp heldKarpMaxCities(); 0 for the others
//   fits: held-karp only above heldKarpMaxCities() is false
//   written: the method run on a three-city graph does not throw logic_error
std::vector<MethodDescription> describeMethods(int cityCount);

// The descriptions as one JSON object: {"cityCount": n, "methods": [...]}, each
// method with the fields of MethodDescription.
std::string methodDescriptionsJson(int cityCount);
