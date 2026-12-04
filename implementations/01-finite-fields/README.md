# 01 — Prime finite field arithmetic

Educational, non-constant-time Python implementation. **Not suitable for production cryptography.**

## Mathematical foundations

See the existing [mathematical notes](../../Groth16/Part1/math_basics.md) for related background. This link follows the supplied repository layout; the notes' contents could not be independently retrieved.

For prime p, F_p consists of residues 0 through p−1. Addition, subtraction and multiplication are performed modulo p. Every nonzero residue has a multiplicative inverse because its greatest common divisor with p is 1. Composite moduli do not generally have this property.

The extended Euclidean algorithm finds integers x,y with ax + py = 1; reducing modulo p gives x as the inverse. Fermat's little theorem gives a^(p−1) = 1 modulo p for nonzero a, hence a^(p−2) is the inverse. Division multiplies by the denominator's inverse.

## Examples

```python
from finite_field import PrimeField
f = PrimeField(17)
assert f.add(12, 9) == 4
assert f.inverse_euclid(5) == 7
assert f.inverse_fermat(5) == 7
assert f.divide(10, 5) == 2
assert f.power(3, -2) == 2

g = PrimeField(97)
assert g.normalize(-1) == 96
assert g.multiply(12, 9) == 11
```

## Relevance to zero-knowledge security

R1CS constraints and QAP polynomial arithmetic operate over a finite field. For pairing-based SNARKs such as Groth16, the circuit field is the scalar field of the chosen groups, which need not equal the elliptic curve coordinate field.

Field equality is not ordinary integer equality: 18 and 1 represent the same element in F17. A constraint such as x + 1 = 0 accepts x = 16 in F17, even though 16 + 1 is not zero as an integer. Normalization is not a range check. Applications must enforce intended integer bounds separately, for example through constrained bit decomposition with suitable bounds that avoid field wraparound. External encodings may also require canonical range checks before reduction. These examples illustrate the general security principle, not a reproduction of a historical exploit.

## Tests

From the repository root:

```bash
python -m pip install pytest
python -m pytest implementations/01-finite-fields/ -q
```

Initial test run: 23 passed. Field laws are checked exhaustively over F2 and F17 and on representative values over F97. Both inverse methods are compared for every nonzero element of all three fields. Tests also cover invalid moduli, zero denominators (including noncanonical zero residues), negative inputs and exponents.

## Assumptions and limitations

- The constructor accepts integer prime moduli from 2 through 10^9. Trial division is exact within this range, but scales as O(sqrt(p)) and is not appropriate for cryptographic-size primes. The upper bound is an intentional educational restriction.
- Operands must be Python integers (booleans excluded); they are reduced modulo p. Negative exponents use the multiplicative inverse; zero to a negative exponent is rejected. Zero to the zeroth power returns 1 by the empty-product convention.
- Python arithmetic and the Euclidean algorithm are not constant-time. This module is not hardened against timing or other side-channel attacks and is not a production cryptographic library.
