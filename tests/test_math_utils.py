"""Comprehensive tests for math_utils module."""

import pytest

from src.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_ten(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            factorial(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            factorial(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == 0

    def test_one(self):
        assert fibonacci(1) == 1

    def test_ten(self):
        assert fibonacci(10) == 55

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            fibonacci(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            fibonacci(2.5)


class TestGcd:
    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_common_factor(self):
        assert gcd(12, 8) == 4

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_with_zero(self):
        assert gcd(0, 5) == 5
        assert gcd(5, 0) == 5

    def test_negative_numbers(self):
        assert gcd(-12, 8) == 4
        assert gcd(12, -8) == 4

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integers"):
            gcd(1.5, 3)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_with_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0

    def test_same_number(self):
        assert lcm(6, 6) == 6

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integers"):
            lcm(1.5, 3)


class TestIsPrime:
    def test_primes(self):
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
            assert is_prime(p), f"{p} should be prime"

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 10, 15, 25, 49]:
            assert not is_prime(n), f"{n} should not be prime"

    def test_negative(self):
        assert not is_prime(-7)

    def test_large_prime(self):
        assert is_prime(97)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            is_prime(7.0)


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundaries(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError, match="min_val must be <= max_val"):
            clamp(5, 10, 0)


class TestMean:
    def test_integers(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([7]) == 7

    def test_already_sorted(self):
        assert median([1, 2, 3, 4, 5]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])
