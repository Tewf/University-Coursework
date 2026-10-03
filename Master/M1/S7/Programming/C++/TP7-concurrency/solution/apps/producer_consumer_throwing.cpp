// Q6 and Q7: two producers and two consumers share a ThrowingBuffer of five
// slots. Each worker tries ten times; every refusal the buffer throws is
// printed, and a summary of what went through comes last.

#include <cstdio>
#include <functional>
#include <random>
#include <thread>

#include "producer_consumer.hpp"
#include "throwing_buffer.hpp"

int main() {
    const int capacity = 5;
    const int workers_of_each_kind = 2;
    const int attempts_per_worker = 10;

    ThrowingBuffer buffer(capacity);
    std::random_device seeds;  // a fresh, unpredictable seed per worker
    WorkerReport produced[workers_of_each_kind];
    WorkerReport consumed[workers_of_each_kind];
    std::thread producers[workers_of_each_kind];
    std::thread consumers[workers_of_each_kind];

    for (int i = 0; i < workers_of_each_kind; i++) {
        WorkerPlan plan;
        plan.id = i + 1;
        plan.attempts = attempts_per_worker;
        plan.seed = seeds();
        producers[i] = std::thread(produce<ThrowingBuffer>, std::ref(buffer), plan,
                                   std::ref(produced[i]));
        plan.seed = seeds();
        consumers[i] = std::thread(consume<ThrowingBuffer>, std::ref(buffer), plan,
                                   std::ref(consumed[i]));
    }
    for (int i = 0; i < workers_of_each_kind; i++) {
        producers[i].join();
        consumers[i].join();
    }

    int pushed = 0;
    int dropped = 0;
    int popped = 0;
    int found_empty = 0;
    for (int i = 0; i < workers_of_each_kind; i++) {
        pushed = pushed + produced[i].done;
        dropped = dropped + produced[i].refused;
        popped = popped + consumed[i].done;
        found_empty = found_empty + consumed[i].refused;
    }
    std::printf("pushed %d, dropped as full %d; popped %d, found empty %d; %zu left in buffer\n",
                pushed, dropped, popped, found_empty, buffer.size());
    return 0;
}
