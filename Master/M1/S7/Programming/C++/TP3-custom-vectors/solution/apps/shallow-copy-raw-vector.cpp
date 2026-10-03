// Question 13, raw-pointer side: copies a RawVector with the copy constructor
// the compiler writes. The copy shares the original's array, so a write
// through the copy shows in the original, and at the end of main both
// destructors free the same array.
//
// This program is wrong on purpose and ends in a double free: glibc stops it
// with "free(): double free detected", and valgrind reports an invalid free.
#include <iostream>

#include "raw_vector.hpp"

int main() {
    RawVector original(3);
    RawVector copy = RawVector(original);  // the compiler's member-wise copy

    copy[0] = 100;
    std::cout << "copy[0] set to 100, original[0] is now " << original.get(0) << "\n";
    std::cout << "end of main: both destructors run delete[] on the same array\n";
    return 0;
}
