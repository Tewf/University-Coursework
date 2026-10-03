#pragma once

#include <cstddef>
#include <stdexcept>
#include <vector>

// Sums and means as function templates (Q2 to Q4).

namespace generic {

// x + y, for any T with operator+ returning a T (Q2).
template <typename T>
T add(const T& x, const T& y) {
    return x + y;
}

// Q3: std::vector<int> has no operator+, so add gets its own version for it.
// `template <>` marks a full specialisation; `inline` lets this one ordinary
// function be defined in a header included by several .cpp files.
// Returns the element-wise sum. Throws std::invalid_argument when the two
// vectors differ in size.
template <>
inline std::vector<int> add<std::vector<int>>(const std::vector<int>& x,
                                              const std::vector<int>& y) {
    if (x.size() != y.size()) {
        throw std::invalid_argument("add: the two vectors differ in size");
    }
    std::vector<int> sum(x.size());
    for (size_t i = 0; i < x.size(); i++) {
        sum[i] = x[i] + y[i];
    }
    return sum;
}

// The arithmetic mean of values, as a double, so the mean of {1, 2} is 1.5
// even when T is int (Q4). T must convert to double. Throws
// std::invalid_argument on an empty vector, whose mean does not exist.
template <typename T>
double average(const std::vector<T>& values) {
    if (values.empty()) {
        throw std::invalid_argument("average: the vector is empty");
    }
    double total = 0.0;
    for (size_t i = 0; i < values.size(); i++) {
        total = total + static_cast<double>(values[i]);
    }
    return total / static_cast<double>(values.size());
}

} // namespace generic
