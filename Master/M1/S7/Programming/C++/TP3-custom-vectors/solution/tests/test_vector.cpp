#include <gtest/gtest.h>

#include <stdexcept>

#include "vector.hpp"

TEST(Vector, DefaultIsEmptyWithNoCapacity) {
    const Vector vector;
    EXPECT_EQ(vector.size(), 0u);
    EXPECT_EQ(vector.capacity(), 0u);
}

TEST(Vector, StartsFilledWithZeros) {
    const Vector vector(4);
    EXPECT_EQ(vector.size(), 4u);
    for (size_t i = 0; i < vector.size(); i++) {
        EXPECT_EQ(vector[i], 0);
    }
}

TEST(Vector, RefusesIndicesPastTheEnd) {
    Vector vector(2);
    EXPECT_THROW(vector.get(2), std::out_of_range);
    EXPECT_THROW(vector.set(2, 1), std::out_of_range);
    EXPECT_THROW(vector[2], std::out_of_range);
}

TEST(Vector, PushBackDoublesTheCapacityWhenFull) {
    Vector vector;
    size_t expected_capacity[] = {1, 2, 4, 4, 8, 8, 8, 8, 16};
    for (int i = 0; i < 9; i++) {
        vector.push_back(i);
        EXPECT_EQ(vector.capacity(), expected_capacity[i]);
    }
    for (int i = 0; i < 9; i++) {
        EXPECT_EQ(vector.get(i), i);
    }
}

TEST(Vector, PushBackOnASizedVectorKeepsItsElements) {
    Vector vector(2);
    vector[0] = 7;
    vector.push_back(9);
    EXPECT_EQ(vector.size(), 3u);
    EXPECT_EQ(vector.capacity(), 4u);
    EXPECT_EQ(vector[0], 7);
    EXPECT_EQ(vector[2], 9);
}

TEST(Vector, PopBackRemovesTheLastAndRefusesWhenEmpty) {
    Vector vector;
    vector.push_back(1);
    vector.push_back(2);
    vector.pop_back();
    EXPECT_EQ(vector.size(), 1u);
    EXPECT_EQ(vector[0], 1);
    vector.pop_back();
    EXPECT_THROW(vector.pop_back(), std::out_of_range);
}

TEST(Vector, InsertShiftsTheTailRight) {
    Vector vector;
    vector.push_back(1);
    vector.push_back(3);
    vector.insert(1, 2);  // middle
    vector.insert(0, 0);  // front
    vector.insert(4, 4);  // index == size(): the end
    ASSERT_EQ(vector.size(), 5u);
    for (int i = 0; i < 5; i++) {
        EXPECT_EQ(vector[i], i);
    }
    EXPECT_THROW(vector.insert(6, 9), std::out_of_range);
}

TEST(Vector, InsertIntoAnEmptyVector) {
    Vector vector;
    vector.insert(0, 42);
    EXPECT_EQ(vector.size(), 1u);
    EXPECT_EQ(vector[0], 42);
}

TEST(Vector, RemoveShiftsTheTailLeft) {
    Vector vector;
    for (int i = 0; i < 5; i++) {
        vector.push_back(i);
    }
    vector.remove(0);  // front
    vector.remove(1);  // middle: removes the 2
    vector.remove(2);  // last
    ASSERT_EQ(vector.size(), 2u);
    EXPECT_EQ(vector[0], 1);
    EXPECT_EQ(vector[1], 3);
    EXPECT_THROW(vector.remove(2), std::out_of_range);
}

TEST(Vector, CopyConstructorMakesAnIndependentCopy) {
    Vector original;
    original.push_back(1);
    original.push_back(2);
    Vector copy = Vector(original);
    copy[0] = 100;
    copy.push_back(3);
    EXPECT_EQ(original.size(), 2u);
    EXPECT_EQ(original[0], 1);
    EXPECT_EQ(copy[0], 100);
    EXPECT_EQ(copy.size(), 3u);
}

TEST(Vector, CopyOfAnEmptyVectorIsEmpty) {
    const Vector empty;
    Vector copy = Vector(empty);
    EXPECT_EQ(copy.size(), 0u);
    copy.push_back(5);
    EXPECT_EQ(copy[0], 5);
}

TEST(Vector, CopyAssignmentReplacesTheContents) {
    Vector source;
    source.push_back(4);
    source.push_back(5);
    Vector target(10);
    target = source;
    EXPECT_EQ(target.size(), 2u);
    EXPECT_EQ(target[1], 5);
    target[1] = 50;
    EXPECT_EQ(source[1], 5);
}

TEST(Vector, SelfAssignmentChangesNothing) {
    Vector vector;
    vector.push_back(6);
    Vector& same = vector;  // a self-assignment as it happens in real code: through a reference
    vector = same;
    EXPECT_EQ(vector.size(), 1u);
    EXPECT_EQ(vector[0], 6);
}
