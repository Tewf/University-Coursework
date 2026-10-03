#include <gtest/gtest.h>

#include <functional>
#include <thread>

#include "buffer.hpp"
#include "producer_consumer.hpp"
#include "throwing_buffer.hpp"

// Plans with short pauses and no printing, so a test runs in well under a second.
WorkerPlan quiet_plan(int id, int attempts) {
    WorkerPlan plan;
    plan.id = id;
    plan.attempts = attempts;
    plan.min_pause_ms = 0;
    plan.max_pause_ms = 1;
    plan.seed = static_cast<unsigned int>(id);
    plan.verbose = false;
    return plan;
}

TEST(ProducerConsumer, MonitorDeliversEveryItemExactlyOnce) {
    // Two producers and two consumers of 200 items each through 5 slots: every
    // item pushed is popped, none refused, none left. The interleaving changes
    // from run to run; these totals cannot.
    Buffer buffer(5);
    WorkerReport produced[2];
    WorkerReport consumed[2];
    std::thread threads[4];
    threads[0] = std::thread(produce<Buffer>, std::ref(buffer), quiet_plan(1, 200),
                             std::ref(produced[0]));
    threads[1] = std::thread(produce<Buffer>, std::ref(buffer), quiet_plan(2, 200),
                             std::ref(produced[1]));
    threads[2] = std::thread(consume<Buffer>, std::ref(buffer), quiet_plan(3, 200),
                             std::ref(consumed[0]));
    threads[3] = std::thread(consume<Buffer>, std::ref(buffer), quiet_plan(4, 200),
                             std::ref(consumed[1]));
    for (int i = 0; i < 4; i++) {
        threads[i].join();
    }
    EXPECT_EQ(produced[0].done + produced[1].done, 400);
    EXPECT_EQ(consumed[0].done + consumed[1].done, 400);
    EXPECT_EQ(produced[0].refused + produced[1].refused + consumed[0].refused +
                  consumed[1].refused,
              0);
    // Items 1000..1199 and 2000..2199: the sums match only if none was lost or duplicated.
    EXPECT_EQ(produced[0].value_total + produced[1].value_total, 639800);
    EXPECT_EQ(consumed[0].value_total + consumed[1].value_total, 639800);
    EXPECT_EQ(buffer.size(), 0u);
}

TEST(ProducerConsumer, ThrowingBufferAccountsForEveryAttempt) {
    // With refusals, how many succeed varies; that each attempt is either done
    // or refused, and that what went in = what came out + what is left, does not.
    ThrowingBuffer buffer(2);
    WorkerReport produced;
    WorkerReport consumed;
    std::thread producer(produce<ThrowingBuffer>, std::ref(buffer), quiet_plan(1, 300),
                         std::ref(produced));
    std::thread consumer(consume<ThrowingBuffer>, std::ref(buffer), quiet_plan(2, 300),
                         std::ref(consumed));
    producer.join();
    consumer.join();
    EXPECT_EQ(produced.done + produced.refused, 300);
    EXPECT_EQ(consumed.done + consumed.refused, 300);
    EXPECT_EQ(static_cast<size_t>(produced.done - consumed.done), buffer.size());
}
