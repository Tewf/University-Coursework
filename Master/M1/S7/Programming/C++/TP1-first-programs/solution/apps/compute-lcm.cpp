// Asks for two integers on standard input and prints their least common multiple (Q6).
#include <iostream>
#include <cstdlib>  // EXIT_SUCCESS, EXIT_FAILURE
#include "utils.hpp"

int main()
{
    int a {};
    int b {};
    std::cout << "Enter two integers: ";
    if (!(std::cin >> a >> b))
    {
        std::cerr << "Two integers were expected." << std::endl;
        return EXIT_FAILURE;
    }
    std::cout << "lcm(" << a << ", " << b << ") = " << lcm(a, b) << std::endl;
    return EXIT_SUCCESS;
}
