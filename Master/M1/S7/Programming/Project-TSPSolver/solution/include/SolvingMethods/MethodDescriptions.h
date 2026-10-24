// What the visualization page shows about each method of the table: its idea,
// its costs for a given number of cities, whether it fits this machine and
// whether it is written yet. An extra: the subject does not ask for it.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#pragma once

#include <string>
#include <vector>

// One method, as the page shows it for an instance of `cityCount` cities.
struct MethodDescription {
    std::string name;      // the name -m accepts
    std::string idea;      // one line: what the method does
    std::string time;      // its time, as a formula in n
    std::string memory;    // its memory, as a formula in n
    double steps = 0;      // the time formula's count for this n, before constants
    double bytes = 0;      // the memory its tables take for this n
    bool fits = true;      // false when this machine refuses the instance
    bool written = true;   // false while the method throws "not written yet"
};

// One description per name of solvingMethodNames(), in that order, for an
// instance of `cityCount` cities.
//   idea, time, memory: from the method's header; "no description yet" for a
//     name the descriptions do not know
//   steps and bytes: trivial n and 4n; held-karp (n-1)(n-2) 2^(n-3) and
//     heldKarpTableBytes(n); 0 when unknown
//   fits: held-karp only above heldKarpMaxCities() is false
//   written: the method run on a three-city graph does not throw logic_error
std::vector<MethodDescription> describeMethods(int cityCount);

// The descriptions as one JSON object: {"cityCount": n, "methods": [...]}, each
// method with the fields of MethodDescription.
std::string methodDescriptionsJson(int cityCount);
