"""The subset_iterator_binder module from Python. Run from solution/, after the
python preset is built: PYTHONPATH=build/python python -m pytest tests -q"""
import gc
import sys
from itertools import combinations
from math import comb

import pytest

from subset_iterator_binder import Subset, SubsetIterator


def test_subset_and_str():
    assert str(Subset()) == "{}"
    assert str(Subset(3, 5)) == "{0,1,2}"


def test_both_overloads_of_each_method():
    s = Subset(2, 6)  # {0,1}
    s.add(5)
    assert s.contains(5)
    s.add(Subset(3, 6))
    assert str(s) == "{0,1,2,5}"
    assert s.contains(Subset(3, 6))
    s.minus(0)
    s.minus(Subset(2, 6))
    assert str(s) == "{2,5}"


def test_exceptions_cross_over():
    with pytest.raises(ValueError):
        Subset(6, 5)
    with pytest.raises(IndexError):
        Subset(2, 5).contains(5)
    with pytest.raises(ValueError):
        Subset(2, 5).add(Subset(2, 6))


def test_iterating_the_elements():
    s = Subset(0, 10)
    for i in (7, 0, 3):
        s.add(i)
    assert list(s) == [0, 3, 7]


def test_element_iterator_keeps_its_subset_alive():
    # keep_alive<0, 1>: the iterator holds one more reference to the Subset.
    # Our C++ iterator copies the bits, so it would survive without it; the
    # policy matters for iterators that point into their container.
    s = Subset(3, 64)
    before = sys.getrefcount(s)
    it = iter(s)
    assert sys.getrefcount(s) == before + 1
    del s
    gc.collect()
    assert list(it) == [0, 1, 2]


def test_subsets_of_fixed_size_match_the_handout():
    printed = [str(s) for s in SubsetIterator(5, 3)]
    assert printed == ["{0,1,2}", "{0,1,3}", "{0,2,3}", "{1,2,3}", "{0,1,4}",
                       "{0,2,4}", "{1,2,4}", "{0,3,4}", "{1,3,4}", "{2,3,4}"]


def test_same_subsets_as_itertools():
    # Same sets as the standard library's combinations, in a different order.
    ours = {str(s) for s in SubsetIterator(8, 4)}
    theirs = {"{" + ",".join(map(str, c)) + "}" for c in combinations(range(8), 4)}
    assert ours == theirs
    assert sum(1 for _ in SubsetIterator(20, 10)) == comb(20, 10)


def test_each_loop_restarts():
    subsets = SubsetIterator(4, 2)
    assert len(list(subsets)) == len(list(subsets)) == 6
