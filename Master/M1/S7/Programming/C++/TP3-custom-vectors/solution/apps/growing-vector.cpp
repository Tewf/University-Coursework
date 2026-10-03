// Questions 10 to 12: watches the capacity double during push_back, then
// removes, inserts and erases elements, and shows one refused access.
#include <iostream>
#include <stdexcept>

#include "vector.hpp"

// Prints the elements, then the size and the capacity.
void print(const Vector& vector) {
    std::cout << "[";
    for (size_t i = 0; i < vector.size(); i++) {
        if (i > 0) {
            std::cout << " ";
        }
        std::cout << vector[i];
    }
    std::cout << "]  size " << vector.size() << ", capacity " << vector.capacity() << "\n";
}

int main() {
    Vector vector;
    print(vector);

    for (int value = 1; value <= 9; value++) {
        vector.push_back(value * 10);
        print(vector);
    }

    vector.pop_back();
    std::cout << "after pop_back:      ";
    print(vector);

    vector.insert(0, -1);
    std::cout << "after insert(0, -1): ";
    print(vector);

    vector.insert(4, 99);
    std::cout << "after insert(4, 99): ";
    print(vector);

    vector.remove(1);
    std::cout << "after remove(1):     ";
    print(vector);

    try {
        vector.get(vector.size());
    } catch (const std::out_of_range& error) {
        std::cout << "get(size()) refused: " << error.what() << "\n";
    }
    return 0;
}
