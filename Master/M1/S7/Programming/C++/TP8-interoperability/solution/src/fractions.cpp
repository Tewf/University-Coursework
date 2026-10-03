#include "fractions.hpp"

Fraction::Fraction(int integer_value): _num(integer_value), _den(1)
{
}

Fraction::Fraction(int num, int den) : _num(num), _den(den)
{
    if(den==0){
        throw std::runtime_error("Denominator cannot be zero");
    }
    simplify();
}

float Fraction::as_float() const
{
    // Corrected from the provided `return _num/_den;`: dividing two ints drops
    // the decimals, so 2/3 came out as 0. Converting one of them to float first
    // makes the division a float division.
    return static_cast<float>(_num) / _den;
}

bool Fraction::is_integer() const
{
    return (_den == 1);
}

Fraction Fraction::operator+(const Fraction &other) const
{
    Fraction tmp = Fraction(_num * other._den + _den * other._num, _den * other._den);
    tmp.simplify();
    return tmp;
}

Fraction Fraction::operator+(int other) const
{
    return *this + Fraction(other);
}

Fraction Fraction::operator-() const
{
    return Fraction(-_num, _den);
}

Fraction Fraction::operator-(const Fraction &other) const
{
    return *this + (-other);
}

Fraction Fraction::operator-(int other) const
{
    return *this + (-other);
}

Fraction Fraction::operator*(const Fraction &other) const
{
    Fraction tmp = Fraction(_num * other._num, _den * other._den);
    tmp.simplify();
    return tmp;
}

Fraction Fraction::operator*(int other) const
{
    return *this * Fraction(other);
}

void Fraction::simplify()
{
    int a = abs(_num);
    int b = abs(_den);
    int tmp;
    while(b > 0){
        tmp = b;
        b = a % b;
        a = tmp;
    }
    _num = _num/a;
    _den = _den/a;
}

std::ostream &operator<<(std::ostream &os, const Fraction &frac)
{
    os << frac._num << "/" << frac._den;
    return os;
}


