"""The fractions_lib module from Python. Run from solution/, after the python
preset is built: PYTHONPATH=build/python python -m pytest tests -q"""
import pytest

from fractions_lib import Fraction


def test_constructors_and_str():
    assert str(Fraction(3)) == "3/1"
    assert str(Fraction(12, 6)) == "2/1"


def test_methods():
    assert Fraction(2, 3).as_float() == pytest.approx(0.6667, abs=1e-3)
    assert Fraction(4, 2).is_integer()
    assert not Fraction(2, 3).is_integer()


def test_operators():
    a, b = Fraction(2, 3), Fraction(7, 5)
    assert str(a + b) == "31/15"
    assert str(a + 1) == "5/3"
    assert str(-a) == "-2/3"
    assert str(a - b) == "-11/15"
    assert str(a - 1) == "-1/3"
    assert str(a * b) == "14/15"
    assert str(a * 3) == "2/1"


def test_int_on_the_left_is_not_bound():
    # The C++ class has no int + Fraction, so neither has Python.
    with pytest.raises(TypeError):
        _ = 1 + Fraction(2, 3)


def test_zero_denominator_raises():
    with pytest.raises(RuntimeError):
        Fraction(1, 0)
