#include "vector.hpp"

#include <stdexcept>
#include <utility>

Vector::Vector() {
    _values = nullptr;
    _size = 0;
    _capacity = 0;
}

Vector::Vector(size_t size) {
    // std::make_unique<int[]>(n) allocates n ints and sets them all to 0.
    _values = std::make_unique<int[]>(size);
    _size = size;
    _capacity = size;
}

Vector::Vector(const Vector& other) {
    _size = other._size;
    _capacity = other._capacity;
    _values = nullptr;
    if (_capacity > 0) {
        _values = std::make_unique<int[]>(_capacity);
    }
    for (size_t i = 0; i < _size; i++) {
        _values[i] = other._values[i];
    }
}

Vector& Vector::operator=(const Vector& other) {
    // Without this check, `v = v;` would be harmless here (the copy is made
    // before the old array goes), but it would allocate for nothing.
    if (this == &other) {
        return *this;
    }

    std::unique_ptr<int[]> copy = nullptr;
    if (other._capacity > 0) {
        copy = std::make_unique<int[]>(other._capacity);
    }
    for (size_t i = 0; i < other._size; i++) {
        copy[i] = other._values[i];
    }

    _values = std::move(copy);  // the old array is freed here
    _size = other._size;
    _capacity = other._capacity;
    return *this;
}

int Vector::get(size_t index) const {
    if (index >= _size) {
        throw std::out_of_range("Vector::get: index out of range");
    }
    return _values[index];
}

void Vector::set(size_t index, int value) {
    if (index >= _size) {
        throw std::out_of_range("Vector::set: index out of range");
    }
    _values[index] = value;
}

int& Vector::operator[](size_t index) {
    if (index >= _size) {
        throw std::out_of_range("Vector::operator[]: index out of range");
    }
    return _values[index];
}

int Vector::operator[](size_t index) const {
    return get(index);
}

size_t Vector::size() const {
    return _size;
}

size_t Vector::capacity() const {
    return _capacity;
}

void Vector::resize() {
    // Doubling 0 gives 0: an empty vector would "grow" to no slot at all and
    // the next push_back would write outside the array. So 0 grows to 1.
    size_t new_capacity = 1;
    if (_capacity > 0) {
        new_capacity = 2 * _capacity;
    }

    std::unique_ptr<int[]> bigger = std::make_unique<int[]>(new_capacity);
    for (size_t i = 0; i < _size; i++) {
        bigger[i] = _values[i];
    }

    // A unique_ptr cannot be copied, only moved: std::move hands the new array
    // to _values, and the old array is freed at that moment.
    _values = std::move(bigger);
    _capacity = new_capacity;
}

void Vector::push_back(int element) {
    if (_size == _capacity) {
        resize();
    }
    _values[_size] = element;
    _size++;
}

void Vector::pop_back() {
    if (_size == 0) {
        throw std::out_of_range("Vector::pop_back: the vector is empty");
    }
    _size--;
}

void Vector::insert(size_t index, int element) {
    if (index > _size) {
        throw std::out_of_range("Vector::insert: index out of range");
    }
    if (_size == _capacity) {
        resize();
    }
    // Shift from the end backwards, so no element is overwritten before it moves.
    for (size_t i = _size; i > index; i--) {
        _values[i] = _values[i - 1];
    }
    _values[index] = element;
    _size++;
}

void Vector::remove(size_t index) {
    if (index >= _size) {
        throw std::out_of_range("Vector::remove: index out of range");
    }
    for (size_t i = index; i + 1 < _size; i++) {
        _values[i] = _values[i + 1];
    }
    _size--;
}
