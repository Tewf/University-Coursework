#include "vector2D.hpp"

Vector2D create_vector2D(const float x, const float y) {
    Vector2D vec;
    vec.x = x;
    vec.y = y;
    return vec;
}

// Corrected: the parameter was `Vector2D &vec`, which defined a second function beside the
// header's `const Vector2D&` one, so any other file calling print_vector failed to link.
void print_vector(const Vector2D &vec) {
    std::cout << "(" << vec.x << ", " << vec.y << ")" << std::endl;
}

std::ostream &operator<<(std::ostream &os, const Vector2D &vec) {
    os << "(" << vec.x << ", " << vec.y << ")";
    return os;
}

Vector2D add(const Vector2D &vec1, const Vector2D &vec2) {
    return create_vector2D(vec1.x + vec2.x, vec1.y + vec2.y);
}

void add_to(Vector2D &vec1, const Vector2D &vec2) {
    vec1.x += vec2.x;
    vec1.y += vec2.y;
}

Vector2D substract(const Vector2D &vec1, const Vector2D &vec2) {
    return create_vector2D(vec1.x - vec2.x, vec1.y - vec2.y);
}

Vector2D scale(const Vector2D &vec, float factor) {
    return create_vector2D(vec.x * factor, vec.y * factor);
}

float dotProduct(const Vector2D &vec1, const Vector2D &vec2) {
    return vec1.x * vec2.x + vec1.y * vec2.y;
}

// The operators below reuse the named functions above, so each formula is written once.

Vector2D operator+(const Vector2D &vec1, const Vector2D &vec2) {
    return add(vec1, vec2);
}

Vector2D operator-(const Vector2D &vec) {
    return scale(vec, -1.0f);
}

Vector2D operator-(const Vector2D &vec1, const Vector2D &vec2) {
    return substract(vec1, vec2);
}

Vector2D operator*(const Vector2D &vec, float factor) {
    return scale(vec, factor);
}

float operator*(const Vector2D &vec1, const Vector2D &vec2) {
    return dotProduct(vec1, vec2);
}

// Exact comparison, as the header's contract says: 0.1f + 0.6f is not equal to 0.7f.
bool operator==(const Vector2D &vec1, const Vector2D &vec2) {
    return vec1.x == vec2.x && vec1.y == vec2.y;
}
