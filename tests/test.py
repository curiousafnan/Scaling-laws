import math
import pytest
from compute import compute_optimal


def test_engineered_budget():
    C = 120 * 10**12
    n, d = compute_optimal(C)
    assert n == 10**6
    assert d == 20 * 10**6
    assert 6 * n * d == C


def test_scaling():
    n, d = compute_optimal(1234567)
    n2, d2 = compute_optimal(4 * 1234567)
    assert math.isclose(n2, 2*n)
    assert math.isclose(d2, 2*d)


@pytest.mark.parametrize('C', [0, -1, float('inf'), float('nan')])
def test_invalid_budget(C):
    with pytest.raises(ValueError):
        compute_optimal(C)
