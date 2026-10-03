#include "utils.hpp"

#include <cstdlib>  // std::abs

int gcd(int a, int b)
{
    if (a == 0)
        return std::abs(b);  // without abs, gcd(4, -6) came out as -2
    return gcd(b % a, a);
}

int lcm(int a, int b)
{
    if (a == 0 || b == 0)
        return 0;
    // Divide before multiplying, so a * b is never formed: it overflows sooner than the lcm.
    return std::abs(a / gcd(a, b) * b);
}
