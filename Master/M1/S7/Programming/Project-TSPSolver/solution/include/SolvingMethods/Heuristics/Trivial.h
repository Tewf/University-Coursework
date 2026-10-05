// The trivial method of the subject (section 2.4.1): the cities in index
// order, so that the whole chain from instance file to tour file can be
// checked before any real method exists.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include "DataStructures/DistanceMatrix.h"
#include "DataStructures/Tour.h"

// The tour 0, 1, ..., n-1 over the n cities of `distances`. Never fails. Its
// length is whatever it is: this method makes no attempt to be short.
Tour solveTrivial(const DistanceMatrix& distances);
