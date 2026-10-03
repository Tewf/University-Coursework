"""The my_math module from Python. Run from solution/, after the python preset
is built: PYTHONPATH=build/python python -m pytest tests -q"""
import pytest

import my_math


def test_constants_are_floats_rounded_to_four_decimals():
    # C++ float, widened to a Python float: 3.1415 is not stored exactly.
    assert my_math.pi == pytest.approx(3.1415, abs=1e-6)
    assert my_math.e == pytest.approx(2.7183, abs=1e-6)
    assert my_math.golden_ratio == pytest.approx(1.6181, abs=1e-6)


def test_gcd_and_lcm():
    assert my_math.gcd(12, 18) == 6
    assert my_math.lcm(4, 6) == 12


def test_ints_only():
    with pytest.raises(TypeError):
        my_math.gcd(1.5, 3)
