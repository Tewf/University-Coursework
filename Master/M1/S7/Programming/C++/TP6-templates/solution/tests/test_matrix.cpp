#include <gtest/gtest.h>

#include <sstream>
#include <stdexcept>

#include "matrix.hpp"

TEST(Matrix, StartsAtZeroWithItsShape) {
    generic::Matrix<2, 3> matrix;
    EXPECT_EQ(matrix.rows(), 2u);
    EXPECT_EQ(matrix.cols(), 3u);
    EXPECT_FLOAT_EQ(matrix.get(1, 2), 0.0f);
}

TEST(Matrix, RefusesPositionsOutside) {
    generic::Matrix<2, 2> matrix;
    EXPECT_THROW(matrix.get(2, 0), std::out_of_range);
    EXPECT_THROW(matrix.set(0, 2, 1.0f), std::out_of_range);
}

TEST(Matrix, AddsSubtractsAndScales) {
    generic::Matrix<1, 2> a;
    a.set(0, 0, 1.0f);
    a.set(0, 1, 2.0f);
    generic::Matrix<1, 2> result = (a + a * 3.0f) - a;
    EXPECT_FLOAT_EQ(result.get(0, 0), 3.0f);
    EXPECT_FLOAT_EQ(result.get(0, 1), 6.0f);
}

TEST(Matrix, MultipliesCompatibleShapes) {
    generic::Matrix<2, 3> a;
    generic::Matrix<3, 2> b;
    for (size_t row = 0; row < 2; row++) {
        for (size_t col = 0; col < 3; col++) {
            a.set(row, col, static_cast<float>(row * 3 + col + 1));  // 1 2 3 / 4 5 6
            b.set(col, row, static_cast<float>(row * 3 + col + 1));  // its transpose
        }
    }
    generic::Matrix<2, 2> product = a * b;
    EXPECT_FLOAT_EQ(product.get(0, 0), 14.0f);
    EXPECT_FLOAT_EQ(product.get(0, 1), 32.0f);
    EXPECT_FLOAT_EQ(product.get(1, 0), 32.0f);
    EXPECT_FLOAT_EQ(product.get(1, 1), 77.0f);
}

TEST(Matrix, PrintsOneRowPerLine) {
    generic::Matrix<2, 2> matrix;
    matrix.set(0, 1, 2.5f);
    std::ostringstream out;
    out << matrix;
    EXPECT_EQ(out.str(), "0 2.5\n0 0\n");
}
