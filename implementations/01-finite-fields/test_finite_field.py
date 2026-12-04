import pytest
from finite_field import PrimeField


@pytest.mark.parametrize('p', [2, 17, 97])
def test_field_laws(p):
    f = PrimeField(p)
    # Exhaustive triples for F2/F17; representative triples for F97.
    values = range(p) if p <= 17 else [0, 1, 2, 48, 95, 96]
    for a in values:
        for b in values:
            assert f.add(a, b) == f.add(b, a)
            assert f.multiply(a, b) == f.multiply(b, a)
            for c in values:
                assert f.add(f.add(a, b), c) == f.add(a, f.add(b, c))
                assert f.multiply(f.multiply(a, b), c) == f.multiply(a, f.multiply(b, c))
                assert f.multiply(a, f.add(b, c)) == f.add(f.multiply(a, b), f.multiply(a, c))


def test_basic_arithmetic():
    f = PrimeField(17)
    assert f.add(12, 9) == 4
    assert f.subtract(3, 5) == 15
    assert f.multiply(5, 7) == 1
    assert f.negate(5) == 12
    assert f.power(3, 4) == 13
    assert f.divide(10, 5) == 2


def test_normalization():
    f = PrimeField(97)
    assert f.normalize(100) == 3
    assert f.normalize(-1) == 96
    assert f.add(-3, 2) == 96
    assert f.multiply(-2, 3) == 91
    assert f.normalize(194) == 0


@pytest.mark.parametrize('p', [2, 17, 97])
def test_inverses_and_fermat(p):
    f = PrimeField(p)
    for a in range(1, p):
        e = f.inverse_euclid(a)
        assert e == f.inverse_fermat(a)
        assert f.multiply(a, e) == 1
        assert f.power(a, p - 1) == 1
        assert f.divide(a, a) == 1
        assert f.power(a, -1) == e
        assert f.inverse_euclid(a - p) == e


@pytest.mark.parametrize('zero', [0, 17, -17])
def test_zero_errors(zero):
    f = PrimeField(17)
    for inverse in (f.inverse_euclid, f.inverse_fermat):
        with pytest.raises(ZeroDivisionError):
            inverse(zero)
    with pytest.raises(ZeroDivisionError):
        f.divide(3, zero)
    with pytest.raises(ZeroDivisionError):
        f.power(zero, -1)


@pytest.mark.parametrize('p', [-7, 0, 1, 4, 9, 25, 49, 97.0, True, '17', 10**9 + 7])
def test_invalid_modulus(p):
    with pytest.raises(ValueError):
        PrimeField(p)


def test_exponent_edges():
    f = PrimeField(17)
    assert f.power(0, 0) == 1
    assert f.power(0, 5) == 0
    assert f.power(3, -2) == 2
    with pytest.raises(TypeError):
        f.power(3, 1.5)
    with pytest.raises(TypeError):
        f.add(1.5, 2)
