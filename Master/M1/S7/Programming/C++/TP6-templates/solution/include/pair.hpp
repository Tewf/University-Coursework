#pragma once

namespace generic {

// Two values whose types are chosen independently, like std::pair (Q6).
// T1 and T2 must be default-constructible and copyable: the constructor
// below assigns its members in its body, after they were default-built.
template <typename T1, typename T2>
class Pair {
public:
    // A pair holding copies of first_value and second_value.
    Pair(const T1& first_value, const T2& second_value) {
        first_ = first_value;
        second_ = second_value;
    }

    const T1& first() const {
        return first_;
    }

    const T2& second() const {
        return second_;
    }

    void set_first(const T1& value) {
        first_ = value;
    }

    void set_second(const T2& value) {
        second_ = value;
    }

private:
    T1 first_;
    T2 second_;
};

} // namespace generic
