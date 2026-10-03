// The Python module fractions_lib, named after this file: the library's
// Fraction class with its public constructors, methods and operators.
//
// The module is not called `fractions` as in the handout's single-file version:
// that name is taken by Python's own standard library, and a fractions.so next
// to the interpreter hides it, which breaks modules like statistics that use it.
#include <pybind11/operators.h>
#include <pybind11/pybind11.h>

#include <sstream>

#include "fractions.hpp"

namespace py = pybind11;

PYBIND11_MODULE(fractions_lib, m, py::mod_gil_not_used()) {
    m.doc() = "Fractions of two ints, kept simplified";
    py::class_<Fraction>(m, "Fraction")
        // Given in the handout's fractions.cpp (Q4)
        .def(py::init<int>())                  // Fraction(int)
        .def("as_float", &Fraction::as_float)  // float as_float() const
        .def(py::self + py::self)              // Fraction + Fraction
        .def(py::self + int())                 // Fraction + int
        .def("__str__",
             [](const Fraction& frac) {
                 // reuse the C++ operator<< to build the Python string
                 std::stringstream ss;
                 ss << frac;
                 return ss.str();
             })
        // Added for Q5: the rest of the public interface
        .def(py::init<int, int>())                // Fraction(num, den); den == 0 raises RuntimeError
        .def("is_integer", &Fraction::is_integer)  // bool is_integer() const
        .def(-py::self)                           // -Fraction
        .def(py::self - py::self)                 // Fraction - Fraction
        .def(py::self - int())                    // Fraction - int
        .def(py::self * py::self)                 // Fraction * Fraction
        .def(py::self * int());                   // Fraction * int
}
