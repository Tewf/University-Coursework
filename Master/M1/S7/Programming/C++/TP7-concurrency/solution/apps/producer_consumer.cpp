// Q8: the same two producers and two consumers on a five-slot Buffer, the
// monitor version, which makes a thread wait instead of throwing. Producers
// and consumers attempt the same total number of items: one more pop than
// pushes would wait forever and main would never return.

#include <cstdio>
#include <functional>
#include <random>
#include <thread>

#include "buffer.hpp"
#include "producer_consumer.hpp"

int main() {
    const int capacity = 5;
    const int workers_of_each_kind = 2;
    const int attempts_per_worker = 10;

    Buffer buffer(capacity);
    std::random_device seeds;
    WorkerReport produced[workers_of_each_kind];
    WorkerReport consumed[workers_of_each_kind];
    std::thread producers[workers_of_each_kind];
    std::thread consumers[workers_of_each_kind];

    for (int i = 0; i < workers_of_each_kind; i++) {
        WorkerPlan plan;
        plan.id = i + 1;
        plan.attempts = attempts_per_worker;
        plan.seed = seeds();
        producers[i] = std::thread(produce<Buffer>, std::ref(buffer), plan, std::ref(produced[i]));
        plan.seed = seeds();
        consumers[i] = std::thread(consume<Buffer>, std::ref(buffer), plan, std::ref(consumed[i]));
    }
    for (int i = 0; i < workers_of_each_kind; i++) {
        producers[i].join();
        consumers[i].join();
    }

    int pushed = 0;
    int popped = 0;
    long long pushed_total = 0;
    long long popped_total = 0;
    for (int i = 0; i < workers_of_each_kind; i++) {
        pushed = pushed + produced[i].done;
        popped = popped + consumed[i].done;
        pushed_total = pushed_total + produced[i].value_total;
        popped_total = popped_total + consumed[i].value_total;
    }
    std::printf("pushed %d (sum %lld), popped %d (sum %lld), %zu left in buffer\n", pushed,
                pushed_total, popped, popped_total, buffer.size());
    return 0;
}
