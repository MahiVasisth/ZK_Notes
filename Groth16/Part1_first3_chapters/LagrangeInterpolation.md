## What a polynomial is (quick reminder)
A polynomial is just an equation like y = x² or y = 3x + 5 or y = 2x³ - x + 1. The "degree" is the highest power of x. Degree 0 = flat line. Degree 1 = slanted line. Degree 2 = parabola. And so on.

The pattern: n points → degree n-1 polynomial
This is the key rule to memorize:

1 point → degree 0 polynomial (a flat horizontal line: y = 5)
2 points → degree 1 polynomial (a straight slanted line: y = x)
3 points → degree 2 polynomial (a parabola: y = x²)
4 points → degree 3 polynomial (an S-curve)
n points → degree n-1 polynomial

Think of it like this: every extra point you add "forces" the curve to bend one more time to pass through it, which requires one higher degree.

The uniqueness part — this is the important bit
Yes, infinitely many curves can pass through 2 points. But only one of them is the lowest degree possible. That's the special one — the Lagrange polynomial.
A simple analogy: given two dots on paper, you could draw a wiggly line, a looping line, or a straight line through both. But there's only one straight line. Lagrange gives you that "straightest possible" curve.

## Why does this matter for ZK proofs?
This is the real reason this topic appears here. In ZK proofs, you have a witness vector — a list of numbers like [1, 4, 21, 9]. Lagrange interpolation lets you convert that list into a polynomial by treating the list positions as x-values:
Points: (1, 1), (2, 4), (3, 21), (4, 9)
→ One unique polynomial p(x) passes through all four
Now instead of working with a list of numbers, you work with a single polynomial. This is the foundation of the next step (QAPs), where the whole R1CS gets compressed into polynomial equations — making ZK proofs small and fast