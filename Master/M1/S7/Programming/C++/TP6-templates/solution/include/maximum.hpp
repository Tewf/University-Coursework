#pragma once

// The largest of two values (Q1), then of any number of values (Q9).
// Everything lives in the namespace `generic` and is called as
// generic::max(...): an unqualified max(a, b) on two std::string would also
// find std::max through the argument's namespace and be ambiguous.
//
// A template is compiled once per type it is used with, so its whole body
// sits here in the header rather than in a .cpp (the handout's own warning).

namespace generic {

// The larger of x and y; x when they compare equal. T must have operator>=.
// Both arguments must already be the same type: max(2, 3.3) does not compile.
template <typename T>
T max(const T& x, const T& y) {
    if (x >= y) {
        return x;
    } else {
        return y;
    }
}

// Q9, first version: the largest of one or more ints. One argument is the
// end of the recursion.
inline int max_int(int only) {
    return only;
}

// The largest of first and every int in rest. `Rest...` is a parameter pack:
// any number of further arguments, peeled one per recursive call.
template <typename... Rest>
int max_int(int first, Rest... rest) {
    int largest_of_rest = max_int(rest...);
    if (first >= largest_of_rest) {
        return first;
    } else {
        return largest_of_rest;
    }
}

// Q9, generalised: the largest of one value, which is the value itself.
template <typename T>
T max(const T& only) {
    return only;
}

// The largest of three or more values, for any T with operator>=. Taking
// first and second as T before the pack keeps two rules of the
// two-argument max: every argument must be the same type, so max(2, 3.3, 1)
// still does not compile, and a call with exactly two arguments can only
// mean the two-argument max. The calls inside are written generic::max:
// left unqualified, a call on std::string also finds std::max and does not
// compile (the build said "call of overloaded ... is ambiguous").
template <typename T, typename... Rest>
T max(const T& first, const T& second, const Rest&... rest) {
    return generic::max(first, generic::max(second, rest...));
}

} // namespace generic
