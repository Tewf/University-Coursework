// The Python module subset_iterator_binder, named after this file: TP5's
// Subset, its elements, and every subset of a fixed size.
//
// The handout calls the file subset-iterator-binder.cpp; here the file name is
// the module name, and a Python module name cannot contain a '-'.
//
// C++ exceptions arrive in Python as: std::invalid_argument -> ValueError,
// std::out_of_range -> IndexError (pybind11's default translation).
#include <pybind11/pybind11.h>

#include <cstddef>
#include <sstream>
#include <string>

#include "subset.hpp"

namespace py = pybind11;
using subset::Subset;
using subset::SubsetIterator;

namespace {
// What operator<< prints, for __str__.
std::string to_string(const Subset& s) {
    std::stringstream ss;
    ss << s;
    return ss.str();
}
}  // namespace

PYBIND11_MODULE(subset_iterator_binder, m, py::mod_gil_not_used()) {
    m.doc() = "Subsets of {0, ..., n-1} stored as 64 bits, and their iterators";

    py::class_<Subset>(m, "Subset")
        .def(py::init<>())
        .def(py::init<size_t, size_t>(), py::arg("k"), py::arg("n"))
        // contains, add and minus each have two versions in C++, so we say
        // which one we mean by casting to the exact member-function type.
        .def("contains", static_cast<bool (Subset::*)(const size_t) const>(&Subset::contains))
        .def("contains", static_cast<bool (Subset::*)(const Subset&) const>(&Subset::contains))
        .def("add", static_cast<void (Subset::*)(const size_t)>(&Subset::add))
        .def("add", static_cast<void (Subset::*)(const Subset&)>(&Subset::add))
        .def("minus", static_cast<void (Subset::*)(const size_t)>(&Subset::minus))
        .def("minus", static_cast<void (Subset::*)(const Subset&)>(&Subset::minus))
        .def("__str__", &to_string)
        // for x in s: the elements, smallest first. keep_alive<0, 1> keeps
        // the Subset (argument 1) alive as long as the iterator (0, the
        // return value) exists.
        .def(
            "__iter__", [](const Subset& s) { return py::make_iterator(s.begin(), s.end()); },
            py::keep_alive<0, 1>());

    // for s in SubsetIterator(n, k): every subset of size k of {0, ..., n-1}.
    // Each loop starts again from the first subset.
    //
    // The policy is copy: the C++ iterator hands out a reference to the one
    // Subset it keeps changing, and the default policy would give Python that
    // same object every time, so list(...) would show one subset repeated.
    py::class_<SubsetIterator>(m, "SubsetIterator")
        .def(py::init<size_t, size_t>(), py::arg("n"), py::arg("k"))
        .def(
            "__iter__",
            [](const SubsetIterator& first) {
                return py::make_iterator<py::return_value_policy::copy>(first,
                                                                        SubsetIterator::end());
            },
            py::keep_alive<0, 1>());
}
