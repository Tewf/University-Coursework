#include <gtest/gtest.h>

#include <stdexcept>
#include <string>

#include "vector.hpp"

TEST(Vector, SizedConstructorFillsWithDefaults) {
    generic::Vector<int> numbers(3);
    EXPECT_EQ(numbers.size(), 3u);
    EXPECT_EQ(numbers[0], 0);
    EXPECT_EQ(numbers.get(2), 0);
    EXPECT_EQ(generic::Vector<std::string>(2)[1], "");
}

TEST(Vector, GrowsPastItsCapacity) {
    generic::Vector<int> numbers;
    for (int i = 0; i < 100; i++) {
        numbers.push_back(i);
    }
    EXPECT_EQ(numbers.size(), 100u);
    EXPECT_EQ(numbers[0], 0);
    EXPECT_EQ(numbers[99], 99);
    numbers.pop_back();
    EXPECT_EQ(numbers.size(), 99u);
}

TEST(Vector, InsertsAndErasesAnywhere) {
    generic::Vector<std::string> words;
    words.push_back("b");
    words.insert(0, "a");
    words.insert(2, "c");
    EXPECT_EQ(words[0] + words[1] + words[2], "abc");
    words.erase(1);
    EXPECT_EQ(words.size(), 2u);
    EXPECT_EQ(words[0] + words[1], "ac");
}

TEST(Vector, RefusesOutOfRangePositions) {
    generic::Vector<int> numbers(2);
    EXPECT_THROW(numbers.get(2), std::out_of_range);
    EXPECT_THROW(numbers.set(5, 1), std::out_of_range);
    EXPECT_THROW(numbers.insert(3, 1), std::out_of_range);
    EXPECT_THROW(numbers.erase(2), std::out_of_range);
    EXPECT_THROW(generic::Vector<int>().pop_back(), std::out_of_range);
}

TEST(Vector, CopiesAreIndependent) {
    generic::Vector<double> original(2);
    original[0] = 1.5;
    generic::Vector<double> copy(original);
    generic::Vector<double> assigned;
    assigned = original;
    original[0] = 9.0;
    EXPECT_DOUBLE_EQ(copy[0], 1.5);
    EXPECT_DOUBLE_EQ(assigned[0], 1.5);
    assigned = assigned;  // self-assignment must leave it intact
    EXPECT_DOUBLE_EQ(assigned[0], 1.5);
}
