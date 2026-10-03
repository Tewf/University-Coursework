// Question 7: builds a 10-element RawVector and prints it. Run it under
// valgrind to see whether the array is freed at the end of main.
#include <iostream>

#include "raw_vector.hpp"

int main() {
    RawVector numbers(10);
    numbers.set(0, 4);
    numbers[9] = 7;

    std::cout << "size " << numbers.size() << ":";
    for (size_t i = 0; i < numbers.size(); i++) {
        std::cout << " " << numbers.get(i);
    }
    std::cout << "\n";
    return 0;
}
