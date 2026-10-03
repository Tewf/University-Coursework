#include "counting.hpp"

#include <climits>
#include <functional>
#include <stdexcept>
#include <thread>
#include <vector>

void increment_unprotected(int& x, int increment_count) {
    for (int i = 0; i < increment_count; i++) {
        x++;
    }
}

void increment_with_mutex(int& x, std::mutex& x_mutex, int increment_count) {
    for (int i = 0; i < increment_count; i++) {
        x_mutex.lock();
        x++;
        x_mutex.unlock();
    }
}

void increment_atomic(std::atomic<int>& x, int increment_count) {
    for (int i = 0; i < increment_count; i++) {
        x++;
    }
}

// Throws std::invalid_argument unless both counts are >= 0 and the total
// number of increments fits in an int.
static void check_counts(int thread_count, int increments_per_thread) {
    if (thread_count < 0 || increments_per_thread < 0) {
        throw std::invalid_argument("counting: negative thread or increment count");
    }
    if (thread_count > 0 && increments_per_thread > INT_MAX / thread_count) {
        throw std::invalid_argument("counting: the total does not fit in an int");
    }
}

// std::thread copies its arguments; std::ref(x) passes a reference instead,
// so every thread works on the one shared x.

int count_unprotected(int thread_count, int increments_per_thread) {
    check_counts(thread_count, increments_per_thread);
    int x = 0;
    std::vector<std::thread> threads;
    for (int i = 0; i < thread_count; i++) {
        threads.push_back(std::thread(increment_unprotected, std::ref(x), increments_per_thread));
    }
    for (size_t i = 0; i < threads.size(); i++) {
        threads[i].join();
    }
    return x;
}

int count_with_mutex(int thread_count, int increments_per_thread) {
    check_counts(thread_count, increments_per_thread);
    int x = 0;
    std::mutex x_mutex;
    std::vector<std::thread> threads;
    for (int i = 0; i < thread_count; i++) {
        threads.push_back(std::thread(increment_with_mutex, std::ref(x), std::ref(x_mutex),
                                      increments_per_thread));
    }
    for (size_t i = 0; i < threads.size(); i++) {
        threads[i].join();
    }
    return x;
}

int count_atomic(int thread_count, int increments_per_thread) {
    check_counts(thread_count, increments_per_thread);
    std::atomic<int> x = 0;
    std::vector<std::thread> threads;
    for (int i = 0; i < thread_count; i++) {
        threads.push_back(std::thread(increment_atomic, std::ref(x), increments_per_thread));
    }
    for (size_t i = 0; i < threads.size(); i++) {
        threads[i].join();
    }
    return x;
}
