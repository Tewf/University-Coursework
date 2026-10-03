#pragma once

#include <cstddef>
#include <ostream>
#include <stdexcept>

namespace generic {

// A Rows x Cols matrix of floats, all zero at construction (Q8). Rows and
// Cols are non-type template parameters: numbers fixed at compile time, so
// Matrix<2, 3> and Matrix<3, 2> are different types, and adding them, or
// multiplying in the wrong order, is a compile error rather than a runtime
// one. get and set throw std::out_of_range on a row or column outside the
// matrix.
template <size_t Rows, size_t Cols>
class Matrix {
public:
    Matrix() {
        for (size_t row = 0; row < Rows; row++) {
            for (size_t col = 0; col < Cols; col++) {
                values_[row][col] = 0.0f;
            }
        }
    }

    size_t rows() const {
        return Rows;
    }

    size_t cols() const {
        return Cols;
    }

    float get(size_t row, size_t col) const {
        check_position(row, col);
        return values_[row][col];
    }

    void set(size_t row, size_t col, float value) {
        check_position(row, col);
        values_[row][col] = value;
    }

    // Element-wise sum of two matrices of the same shape.
    Matrix operator+(const Matrix& other) const {
        Matrix sum;
        for (size_t row = 0; row < Rows; row++) {
            for (size_t col = 0; col < Cols; col++) {
                sum.values_[row][col] = values_[row][col] + other.values_[row][col];
            }
        }
        return sum;
    }

    // Element-wise difference of two matrices of the same shape.
    Matrix operator-(const Matrix& other) const {
        Matrix difference;
        for (size_t row = 0; row < Rows; row++) {
            for (size_t col = 0; col < Cols; col++) {
                difference.values_[row][col] = values_[row][col] - other.values_[row][col];
            }
        }
        return difference;
    }

    // Every element multiplied by factor.
    Matrix operator*(float factor) const {
        Matrix scaled;
        for (size_t row = 0; row < Rows; row++) {
            for (size_t col = 0; col < Cols; col++) {
                scaled.values_[row][col] = values_[row][col] * factor;
            }
        }
        return scaled;
    }

    // The matrix product, (Rows x Cols) times (Cols x OtherCols). This method
    // is itself a template, so it accepts any right-hand matrix whose row
    // count equals this one's column count, and only those.
    template <size_t OtherCols>
    Matrix<Rows, OtherCols> operator*(const Matrix<Cols, OtherCols>& other) const {
        Matrix<Rows, OtherCols> product;
        for (size_t row = 0; row < Rows; row++) {
            for (size_t col = 0; col < OtherCols; col++) {
                float total = 0.0f;
                for (size_t k = 0; k < Cols; k++) {
                    total = total + values_[row][k] * other.get(k, col);
                }
                product.set(row, col, total);
            }
        }
        return product;
    }

private:
    void check_position(size_t row, size_t col) const {
        if (row >= Rows || col >= Cols) {
            throw std::out_of_range("Matrix: position outside the matrix");
        }
    }

    float values_[Rows][Cols];
};

// Writes the matrix one row per line, elements separated by spaces.
template <size_t Rows, size_t Cols>
std::ostream& operator<<(std::ostream& out, const Matrix<Rows, Cols>& matrix) {
    for (size_t row = 0; row < Rows; row++) {
        for (size_t col = 0; col < Cols; col++) {
            if (col > 0) {
                out << ' ';
            }
            out << matrix.get(row, col);
        }
        out << '\n';
    }
    return out;
}

} // namespace generic
