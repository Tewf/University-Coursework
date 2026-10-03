// Shows the vector functions and operators of the practical's first part on two vectors.
#include <cstdlib>
#include <iostream>
#include "vector2D.hpp"

int main() {
    Vector2D u = create_vector2D(1.5f, -2.0f);
    const Vector2D v = create_vector2D(3.0f, 4.0f);

    std::cout << "u = ";
    print_vector(u);
    std::cout << "v = " << v << std::endl;
    std::cout << "u + v = " << u + v << std::endl;
    std::cout << "u - v = " << u - v << std::endl;
    std::cout << "-u = " << -u << std::endl;
    std::cout << "v * 2 = " << v * 2.0f << std::endl;
    std::cout << "u . v = " << u * v << std::endl;
    std::cout << std::boolalpha << "u == v: " << (u == v) << ", v == v: " << (v == v) << std::endl;

    add_to(u, v);
    std::cout << "after add_to(u, v), u = " << u << std::endl;
    return EXIT_SUCCESS;
}
