// Prints the area and the circumference of a circle whose radius is the one
// command-line argument. Exits with EXIT_FAILURE and a usage line otherwise.
#include <iostream>
#include <cstdlib>  // std::atof, EXIT_SUCCESS, EXIT_FAILURE
#include "circle.hpp"

int main(int argc, char *argv[]) {
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " <radius>" << std::endl;
        return EXIT_FAILURE;
    }
    // std::atof returns 0.0 when the text is not a number, as the handout's C habit does
    double radius {std::atof(argv[1])};
    std::cout << "Area: " << circle_area(radius) << std::endl;
    std::cout << "Circumference: " << circle_circumference(radius) << std::endl;
    return EXIT_SUCCESS;
}
