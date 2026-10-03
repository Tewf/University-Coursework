// Tests beside the provided tests_vector2D.cpp, for what those leave out: the provided
// equality and product tests compare fields and call dotProduct, so they never reach
// operator== or the dot-product operator*.
#include <gtest/gtest.h>

#include <sstream>

#include "vector2D.hpp"

TEST(Vector2DMoreTests, EqualityOperatorItself) {
    EXPECT_TRUE(create_vector2D(2.0f, 3.0f) == create_vector2D(2.0f, 3.0f));
    EXPECT_FALSE(create_vector2D(2.0f, 3.0f) == create_vector2D(2.0f, 5.0f));
    EXPECT_FALSE(create_vector2D(2.0f, 3.0f) == create_vector2D(4.0f, 3.0f));
}

TEST(Vector2DMoreTests, EqualityIsExact) {
    // The contract compares components exactly, so a rounding error makes two vectors differ
    Vector2D sum = create_vector2D(0.1f, 0.0f) + create_vector2D(0.6f, 0.0f);
    EXPECT_FALSE(sum == create_vector2D(0.7f, 0.0f));
}

TEST(Vector2DMoreTests, DotProductOperator) {
    EXPECT_FLOAT_EQ(create_vector2D(2.0f, 3.0f) * create_vector2D(4.0f, 5.0f), 23.0f);
    EXPECT_FLOAT_EQ(create_vector2D(1.0f, 0.0f) * create_vector2D(0.0f, 1.0f), 0.0f);
}

TEST(Vector2DMoreTests, OperatorsAgreeWithNamedFunctions) {
    const Vector2D a = create_vector2D(1.5f, -2.0f);
    const Vector2D b = create_vector2D(3.0f, 4.0f);
    EXPECT_TRUE(a + b == add(a, b));
    EXPECT_TRUE(a - b == substract(a, b));
    EXPECT_TRUE(a * 3.0f == scale(a, 3.0f));
    EXPECT_TRUE(-a == scale(a, -1.0f));
}

TEST(Vector2DMoreTests, AddToLeavesTheSecondVectorAlone) {
    Vector2D target = create_vector2D(1.0f, 2.0f);
    const Vector2D added = create_vector2D(3.0f, 4.0f);
    add_to(target, added);
    add_to(target, added);
    EXPECT_TRUE(target == create_vector2D(7.0f, 10.0f));
    EXPECT_TRUE(added == create_vector2D(3.0f, 4.0f));
}

TEST(Vector2DMoreTests, PrintVectorAcceptsAConstVector) {
    // Linking this test is the check: print_vector(const Vector2D&) must be defined
    const Vector2D vec = create_vector2D(1.5f, -2.5f);
    testing::internal::CaptureStdout();
    print_vector(vec);
    EXPECT_EQ(testing::internal::GetCapturedStdout(), "(1.5, -2.5)\n");
}
