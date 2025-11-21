from sort import *
import pytest
from random import *

@pytest.fixture
def a():
    a = []
    for i in range(10):
        a.append(randint(0, 100))
    return a

def test_bubble_sort(a):
    assert bubble_sort(a) == sorted(a)

def test_selection_sort(a):
    assert selection_sort(a) == sorted(a)


def test_insertion_sort(a):
    assert insertion_sort(a) == sorted(a)

def test_merge_sort(a):
    assert merge_sort(a) == sorted(a)