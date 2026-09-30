#include "vector2D.hpp"

Vector2D create_vector2D(float x, float y) {
    Vector2D vec;
    vec.x = x;
    vec.y = y;
    return vec;
}

void print_vector(Vector2D &vec) {
    std::cout << "(" << vec.x << ", " << vec.y << ")" << std::endl;
}

std::ostream &operator<<(std::ostream & /*os*/, const Vector2D & /*vec*/) {
    throw std::runtime_error("Not implemented yet");
}

Vector2D add(const Vector2D &vec1, const Vector2D &vec2) {
    return create_vector2D(vec1.x + vec2.x, vec1.y + vec2.y);
}

void add_to(Vector2D &vec1, const Vector2D &vec2) {
    vec1.x += vec2.x;
    vec1.y += vec2.y;
}

Vector2D substract(const Vector2D & /*vec1*/, const Vector2D & /*vec2*/) {
    throw std::runtime_error("Not implemented yet");
}

Vector2D scale(const Vector2D & /*vec*/, float /*factor*/) {
    throw std::runtime_error("Not implemented yet");
}

float dotProduct(const Vector2D & /*vec1*/, const Vector2D & /*vec2*/) {
    throw std::runtime_error("Not implemented yet");
}

Vector2D operator+(const Vector2D & /*vec1*/, const Vector2D & /*vec2*/) {
    throw std::runtime_error("Not implemented yet");
}

Vector2D operator-(const Vector2D & /*vec*/) {
    throw std::runtime_error("Not implemented yet");
}

Vector2D operator-(const Vector2D & /*vec1*/, const Vector2D & /*vec2*/) {
    throw std::runtime_error("Not implemented yet");
}

Vector2D operator*(const Vector2D & /*vec*/, float /*factor*/) {
    throw std::runtime_error("Not implemented yet");
}

float operator*(const Vector2D & /*vec1*/, const Vector2D & /*vec2*/) {
    throw std::runtime_error("Not implemented yet");
}

bool operator==(const Vector2D & /*vec1*/, const Vector2D & /*vec2*/) {
    throw std::runtime_error("Not implemented yet");
}
