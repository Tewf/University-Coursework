#include "raw_vector.hpp"

#include <stdexcept>

RawVector::RawVector() {
    _values = nullptr;
    _size = 0;
    _capacity = 0;
}

RawVector::RawVector(size_t size) {
    _values = new int[size];
    _size = size;
    _capacity = size;
    for (size_t i = 0; i < size; i++) {
        _values[i] = 0;
    }
}

int RawVector::get(size_t index) const {
    if (index >= _size) {
        throw std::out_of_range("RawVector::get: index out of range");
    }
    return _values[index];
}

void RawVector::set(size_t index, int value) {
    if (index >= _size) {
        throw std::out_of_range("RawVector::set: index out of range");
    }
    _values[index] = value;
}

int& RawVector::operator[](size_t index) {
    if (index >= _size) {
        throw std::out_of_range("RawVector::operator[]: index out of range");
    }
    return _values[index];
}

size_t RawVector::size() const {
    return _size;
}

// delete[] and not delete: the array was allocated with new[].
// On nullptr (the empty vector) delete[] does nothing.
RawVector::~RawVector() {
    delete[] _values;
}
