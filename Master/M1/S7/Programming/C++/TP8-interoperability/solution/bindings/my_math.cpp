#include <pybind11/pybind11.h>

namespace py=pybind11;

const float pi = 3.1415;
const float e = 2.7183;
const float golden_ratio = 1.6181;

int gcd(int a, int b){
    int tmp;
    while(b > 0){
        tmp = b;
        b = a % b;
        a = tmp;
    }
    return a;
}

int lcm(int a, int b)
{
    return (a / gcd(a, b)) * b;
}


// Python module my_math, named after this file: the three constants as floats
// and the two functions on ints. gcd and lcm are meant for positive numbers:
// gcd(-4, 6) returns 6, and lcm(0, 0) divides 0 by 0, undefined in C++.
PYBIND11_MODULE(my_math, m, py::mod_gil_not_used()){
    m.doc() = "A small arithmetics library";
    m.attr("pi") = pi;
    m.attr("e") = e;
    m.attr("golden_ratio") = golden_ratio;
    m.def("gcd", &gcd, "A function that computes the gcd between two numbers");
    m.def("lcm", &lcm, "A function that computes the lcm between two numbers");
}
