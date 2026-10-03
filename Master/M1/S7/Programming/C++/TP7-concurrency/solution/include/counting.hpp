#pragma once

#include <atomic>
#include <mutex>

// Several threads adding 1 to one shared counter, three ways (Q4, Q5, Q10).
// Each count_* function starts `thread_count` threads that each add 1
// `increments_per_thread` times to a counter starting at 0, waits for all of
// them, and returns the final value. Both arguments must be >= 0, and their
// product must fit in an int. Throws std::invalid_argument otherwise.

// No protection: the threads race on a plain int. A data race is undefined
// behaviour in C++; what it does in practice, unoptimised, is lose updates,
// so the result is at most thread_count * increments_per_thread and usually
// below it. Kept to show the problem, never to rely on.
int count_unprotected(int thread_count, int increments_per_thread);

// Each increment is done with a std::mutex held, so none is lost: the result
// is exactly thread_count * increments_per_thread.
int count_with_mutex(int thread_count, int increments_per_thread);

// The counter is a std::atomic<int>, whose ++ cannot be interrupted halfway:
// the result is exactly thread_count * increments_per_thread.
int count_atomic(int thread_count, int increments_per_thread);

// The bodies the threads run, one per strategy; each adds 1 to x,
// increment_count times. Exposed so a program can build its own threads.
void increment_unprotected(int& x, int increment_count);
void increment_with_mutex(int& x, std::mutex& x_mutex, int increment_count);
void increment_atomic(std::atomic<int>& x, int increment_count);
