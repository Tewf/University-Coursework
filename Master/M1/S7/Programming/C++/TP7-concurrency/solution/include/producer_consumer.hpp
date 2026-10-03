#pragma once

#include <chrono>
#include <cstdio>
#include <random>
#include <stdexcept>
#include <thread>

// The producer and consumer of Q6, written once for both buffers: they are
// function templates, so BufferType may be ThrowingBuffer or Buffer, or any
// class with `void push(int)` and `int pop()`.
//
// The handout's workers loop forever. These do a fixed number of attempts
// instead, so that main's join() returns and a run can be tested: a program
// that never ends has no final state to check.
//
// Messages go through std::printf, which writes each call's line in one
// piece, where a chain of std::cout << can be cut between two pieces by
// another thread (the jumbled lines of Q3). <print> is C++23 and the
// installed GCC 13 does not have it.

// How one producer or consumer behaves.
struct WorkerPlan {
    int id = 0;            // shown in its messages; items are numbered id * 1000 + attempt
    int attempts = 0;      // pushes or pops tried before returning
    int min_pause_ms = 10; // pause before each attempt, drawn uniformly in [min, max]
    int max_pause_ms = 100;
    unsigned int seed = 0; // seeds the pauses, so a test can replay them
    bool verbose = true;   // print one line per attempt
};

// What one producer or consumer did, filled in as it runs.
struct WorkerReport {
    int done = 0;              // items actually pushed or popped
    int refused = 0;           // attempts the buffer refused by throwing
    long long value_total = 0; // sum of the items pushed or popped
};

// Sleeps a random whole number of milliseconds in [min_ms, max_ms].
inline void pause_randomly(std::mt19937& generator, int min_ms, int max_ms) {
    std::uniform_int_distribution<int> distribution(min_ms, max_ms);
    std::this_thread::sleep_for(std::chrono::milliseconds(distribution(generator)));
}

// Pushes plan.attempts items into buffer, pausing before each. When the
// buffer throws std::runtime_error (ThrowingBuffer when full), the item is
// dropped and counted in report.refused. report must outlive the call.
template <typename BufferType>
void produce(BufferType& buffer, WorkerPlan plan, WorkerReport& report) {
    std::mt19937 generator(plan.seed);
    for (int attempt = 0; attempt < plan.attempts; attempt++) {
        pause_randomly(generator, plan.min_pause_ms, plan.max_pause_ms);
        int item = plan.id * 1000 + attempt;
        if (plan.verbose) {
            std::printf("producer %d: producing item %d\n", plan.id, item);
        }
        try {
            buffer.push(item);
            report.done++;
            report.value_total = report.value_total + item;
        } catch (const std::runtime_error& error) {
            report.refused++;
            if (plan.verbose) {
                std::printf("producer %d: refused, %s\n", plan.id, error.what());
            }
        }
    }
}

// Pops plan.attempts items from buffer, pausing before each. When the buffer
// throws std::runtime_error (ThrowingBuffer when empty), nothing is taken and
// the attempt is counted in report.refused. report must outlive the call.
template <typename BufferType>
void consume(BufferType& buffer, WorkerPlan plan, WorkerReport& report) {
    std::mt19937 generator(plan.seed);
    for (int attempt = 0; attempt < plan.attempts; attempt++) {
        pause_randomly(generator, plan.min_pause_ms, plan.max_pause_ms);
        if (plan.verbose) {
            std::printf("consumer %d: consuming\n", plan.id);
        }
        try {
            int item = buffer.pop();
            report.done++;
            report.value_total = report.value_total + item;
            if (plan.verbose) {
                std::printf("consumer %d: got item %d\n", plan.id, item);
            }
        } catch (const std::runtime_error& error) {
            report.refused++;
            if (plan.verbose) {
                std::printf("consumer %d: refused, %s\n", plan.id, error.what());
            }
        }
    }
}
