from lb5 import *
import pytest

def test_even():
    assert even(14) == True


def test_palindrom():
    assert palindrom('level') == True


def test_discriminant():
    assert discriminant(1, 2, 3) == -8


def test_three():
    assert three([1, 2, 3, 4]) == False


def test_square():
    assert square(5) == 26


@pytest.fixture()
def get_numbers():
    return list(range(1, 11))

def test_st4(get_numbers):
    numbers = get_numbers
    assert st4(numbers) == [1 ** 4, 2 ** 4, 3 ** 4, 4 ** 4, 5 ** 4, 6 ** 4, 7 ** 4, 8 ** 4, 9 ** 4, 10 ** 4]