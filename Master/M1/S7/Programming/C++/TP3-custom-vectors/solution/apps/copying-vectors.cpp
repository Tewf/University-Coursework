// Questions 13 and 14: copies a Vector with its copy constructor and its copy
// assignment, then changes the copies and checks the original is untouched.
#include <iostream>

#include "vector.hpp"

// Prints `name`, then the elements.
void print(const char* name, const Vector& vector) {
    std::cout << name << ":";
    for (size_t i = 0; i < vector.size(); i++) {
        std::cout << " " << vector[i];
    }
    std::cout << "\n";
}

int main() {
    Vector original;
    original.push_back(1);
    original.push_back(2);
    original.push_back(3);

    Vector constructed = Vector(original);  // copy constructor
    Vector assigned;
    assigned = original;  // copy assignment: `assigned` already exists

    constructed[0] = 100;
    assigned.push_back(4);

    print("original   ", original);
    print("constructed", constructed);
    print("assigned   ", assigned);
    return 0;
}
