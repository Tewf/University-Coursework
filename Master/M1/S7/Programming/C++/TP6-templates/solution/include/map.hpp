#pragma once

#include <cstddef>
#include <vector>

namespace generic {

// A copy of values in which every element has been replaced by
// function(element) (Q5). values itself is left untouched. `T (*function)(T)`
// is a pointer to a function taking one T and returning one T.
template <typename T>
std::vector<T> map(T (*function)(T), const std::vector<T>& values) {
    std::vector<T> result = values;
    for (size_t i = 0; i < result.size(); i++) {
        result[i] = function(result[i]);
    }
    return result;
}

} // namespace generic
