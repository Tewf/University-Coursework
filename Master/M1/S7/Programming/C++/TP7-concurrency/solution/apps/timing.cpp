// Q9 and Q10: the same workload, five threads adding 1 ten million times
// each, timed three ways: no protection, a mutex, an atomic. Each is run
// `repeats` times and every duration printed, so the spread is visible.

#include <chrono>
#include <cstdio>

#include "counting.hpp"

// Runs count(thread_count, increments_per_thread) once; prints its result and
// the wall-clock time it took in milliseconds.
void time_once(const char* label, int (*count)(int, int), int thread_count,
               int increments_per_thread) {
    std::chrono::steady_clock::time_point start = std::chrono::steady_clock::now();
    int result = count(thread_count, increments_per_thread);
    std::chrono::steady_clock::time_point end = std::chrono::steady_clock::now();
    long long milliseconds =
        std::chrono::duration_cast<std::chrono::milliseconds>(end - start).count();
    std::printf("%-14s x = %9d  %6lld ms\n", label, result, milliseconds);
}

int main() {
    const int thread_count = 5;
    const int increments_per_thread = 10000000;
    const int repeats = 3;
    for (int run = 0; run < repeats; run++) {
        time_once("no protection", count_unprotected, thread_count, increments_per_thread);
        time_once("mutex", count_with_mutex, thread_count, increments_per_thread);
        time_once("atomic", count_atomic, thread_count, increments_per_thread);
    }
    return 0;
}
