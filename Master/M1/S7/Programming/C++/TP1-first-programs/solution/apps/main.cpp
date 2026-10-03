// Asks for two integers on standard input and prints their greatest common divisor (Q5).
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
    std::cout << "gcd(" << a << ", " << b << ") = " << gcd(a, b) << std::endl;
    return EXIT_SUCCESS;
}
