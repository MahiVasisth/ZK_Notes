"""Educational prime-field arithmetic; not constant-time or production-ready."""
from dataclasses import dataclass
from math import isqrt


def is_prime(n: int) -> bool:
    """Exact trial division, intended only for small integers."""
    if type(n) is not int or n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d != 0 for d in range(3, isqrt(n) + 1, 2))


@dataclass(frozen=True)
class PrimeField:
    p: int

    def __post_init__(self) -> None:
        if type(self.p) is not int or not 2 <= self.p <= 10**9:
            raise ValueError('Modulus must be an integer between 2 and 10**9')
        if not is_prime(self.p):
            raise ValueError('Modulus must be prime')

    def normalize(self, a: int) -> int:
        if type(a) is not int:
            raise TypeError('Field operands must be integers')
        return a % self.p

    def add(self, a: int, b: int) -> int:
        return (self.normalize(a) + self.normalize(b)) % self.p

    def subtract(self, a: int, b: int) -> int:
        return (self.normalize(a) - self.normalize(b)) % self.p

    def multiply(self, a: int, b: int) -> int:
        return (self.normalize(a) * self.normalize(b)) % self.p

    def negate(self, a: int) -> int:
        return -self.normalize(a) % self.p

    def power(self, a: int, n: int) -> int:
        if type(n) is not int:
            raise TypeError('Exponent must be an integer')
        a = self.normalize(a)
        if n < 0:
            a, n = self.inverse_euclid(a), -n
        return pow(a, n, self.p)

    def inverse_euclid(self, a: int) -> int:
        a = self.normalize(a)
        if a == 0:
            raise ZeroDivisionError('Zero has no multiplicative inverse')
        r, next_r = self.p, a
        t, next_t = 0, 1
        while next_r:
            q = r // next_r
            r, next_r = next_r, r - q * next_r
            t, next_t = next_t, t - q * next_t
        return t % self.p

    def inverse_fermat(self, a: int) -> int:
        a = self.normalize(a)
        if a == 0:
            raise ZeroDivisionError('Zero has no multiplicative inverse')
        return pow(a, self.p - 2, self.p)

    def divide(self, a: int, b: int) -> int:
        return self.multiply(a, self.inverse_euclid(b))
