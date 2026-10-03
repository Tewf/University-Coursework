#pragma once

/**
 * @brief Computes the GCD of two integers a and b
 * @param a First integer
 * @param b Second integer
 * @return GCD(a, b), never negative; gcd(0, 0) is 0.
 *         The sign of a or b is ignored: gcd(-4, 6) is 2.
 */
int gcd(int a, int b);

/**
 * @brief Computes the LCM of two integers a and b
 * @param a First integer
 * @param b Second integer
 * @return the smallest non-negative common multiple of a and b; 0 when a or b is 0.
 *         The result must fit in an int: lcm(46341, 46340) already does not.
 */
int lcm(int a, int b);
