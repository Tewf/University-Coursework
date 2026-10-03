// Q4 and Q5: five threads add 1 ten million times each to one shared int,
// first with no protection, then with a mutex held around each increment.
// Run it several times: the first number changes, the second never does.

#include <cstdio>

#include "counting.hpp"

int main() {
    const int thread_count = 5;
    const int increments_per_thread = 10000000;
    std::printf("expected       %d\n", thread_count * increments_per_thread);
    std::printf("no protection  %d\n", count_unprotected(thread_count, increments_per_thread));
    std::printf("with a mutex   %d\n", count_with_mutex(thread_count, increments_per_thread));
    return 0;
}
