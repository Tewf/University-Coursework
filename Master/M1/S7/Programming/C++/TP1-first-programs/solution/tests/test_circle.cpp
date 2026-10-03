#include <gtest/gtest.h>

#include <numbers>

#include "circle.hpp"

TEST(Circle, UnitCircle) {
    EXPECT_DOUBLE_EQ(circle_area(1.0), std::numbers::pi);
    EXPECT_DOUBLE_EQ(circle_circumference(1.0), 2 * std::numbers::pi);
}

TEST(Circle, ZeroRadius) {
    EXPECT_DOUBLE_EQ(circle_area(0.0), 0.0);
    EXPECT_DOUBLE_EQ(circle_circumference(0.0), 0.0);
}

TEST(Circle, KnownValues) {
    EXPECT_NEAR(circle_area(1.5), 7.0686, 1e-4);
    EXPECT_NEAR(circle_circumference(1.5), 9.4248, 1e-4);
}
