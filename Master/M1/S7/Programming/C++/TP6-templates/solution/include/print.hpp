#pragma once

#include <iostream>
#include <ostream>

// A print in the manner of Python's (Q10): the arguments written separated by
// single spaces, then a newline. Each function takes the stream to write to,
// so a test can hand it a std::ostringstream; print() itself writes to
// std::cout.

namespace generic {

// No argument left: end the line.
inline void print_ints_to(std::ostream& out) {
    out << '\n';
}

// First version: ints only. Writes first, a space when more follow, then
// the rest by recursion.
template <typename... Rest>
void print_ints_to(std::ostream& out, int first, Rest... rest) {
    out << first;
    if (sizeof...(rest) > 0) {
        out << ' ';
    }
    print_ints_to(out, rest...);
}

// No argument left: end the line.
inline void print_to(std::ostream& out) {
    out << '\n';
}

// Generalised: any arguments that operator<< can write, of mixed types.
// Mixing is fine here because nothing is returned, so no single result type
// has to fit every argument. `sizeof...(rest)` counts what is left.
template <typename T, typename... Rest>
void print_to(std::ostream& out, const T& first, const Rest&... rest) {
    out << first;
    if (sizeof...(rest) > 0) {
        out << ' ';
    }
    print_to(out, rest...);
}

// print_to on std::cout.
template <typename... Arguments>
void print(const Arguments&... arguments) {
    print_to(std::cout, arguments...);
}

} // namespace generic
