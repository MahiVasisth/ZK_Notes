## Math you need to know
Don't panic — you don't need a math degree. Here's all the core math explained plainly.

1. Modular arithmetic ("clock math")
Regular numbers go from 0 to infinity. Modular arithmetic wraps around at some number p. Think of a clock: after 12 comes 1 again (not 13).

Example: arithmetic mod 7
3 + 5 = 8, but 8 mod 7 = 1
6 × 3 = 18, but 18 mod 7 = 4
2 - 5 = -3, but -3 mod 7 = 4 (add 7 until positive)
Key insight: In ZK proofs, ALL arithmetic happens mod a huge prime number (about 78 digits long). This makes numbers behave perfectly and avoids messy fractions. So "-1" in this world is actually a huge positive number!
Try it: modular arithmetic calculator
a
17

+
9
mod
7
17 + 9 = 26, and 26 mod 7 = 5

2. Finite fields
A finite field is just a set of numbers (0 to p-1) where you can do +, -, ×, ÷ and always get another number in the same set. It uses modular arithmetic.

In ZK proofs, p is usually the order of an elliptic curve — a specific huge prime number.
What is a finite field?

A finite field is:

A small set of numbers where all math operations work properly.

That means:

addition ✅
subtraction ✅
multiplication ✅
division ✅ (except by 0)

And answers always stay inside the set.

Example: Field with p = 7

Set:

{0, 1, 2, 3, 4, 5, 6}

All operations are done mod 7

Example operations
Addition:
3 + 5 = 8 → 8 mod 7 = 1
Multiplication:
2 × 5 = 10 → 10 mod 7 = 3
Subtraction:
3 − 5 = -2 → mod 7 = 5

👉 This “wrapping around” is the core idea

🔷 2. Modular Arithmetic

This is the mechanism finite fields use.

👉 “mod p” means:
take remainder after division by p

Example
12mod7=5
General form
c=a+b (mod p)

👉 In code:

(a + b) % p
🔷 3. Order of the Field

👉 The number of elements

If:

p = 7

Then order = 7

🔷 4. Addition Identity

👉 Adding p doesn’t change anything

a+p≡a (mod p)

Example:

3 + 7 = 10 → 10 mod 7 = 3
🔷 5. Additive Inverse (VERY IMPORTANT)

👉 A number which gives 0 when added

In normal math:
5 + (-5) = 0
In finite field (p = 7):

We don’t use negatives directly.

Instead:

👉 Additive inverse of a =

p−a
Example:

Additive inverse of 5:

7 - 5 = 2

Check:

5 + 2 = 7 → mod 7 = 0
Key Rules
Every number has one inverse
0 is its own inverse
🔷 6. Multiplicative Inverse

👉 A number which gives 1 when multiplied

Normal math:
5 × (1/5) = 1
Finite field (p = 7):

Find number b such that:

a × b mod 7 = 1
Example:

Find inverse of 4:

4 × 2 = 8 → mod 7 = 1

👉 So inverse of 4 is 2

Key Rules
0 ❌ has NO inverse
Every non-zero number ✅ has exactly one inverse
1 is its own inverse
(p − 1) is its own inverse
🔷 7. Why (p − 1) is Special

Because:

(p − 1) ≡ -1

And:

(-1 × -1) = 1
🔷 8. Division in Finite Fields

👉 Division = multiplication by inverse

Example:
3
1
	​

 (mod 7)

Step:

inverse of 3 = 5
so:
1/3 = 5
🔷 9. Fermat’s Little Theorem

This is used to compute inverses.

a
p−1
≡1 (mod p)

👉 From this:

a
−1
≡a
p−2
 (mod p)
Example:

Inverse of 3 mod 7:

3
5
mod7=5
🔷 10. No Precision Loss (VERY IMPORTANT for ZK)

Normal computers:

1/3 = 0.333333... (approx)

Finite field:

1/3 = exact value (inverse of 3)

👉 No rounding errors

👉 This is why ZK uses finite fields

🔷 11. No Even/Odd Concept

Because:

👉 Every number can be divided by 2

Example:

3 / 2 → multiply by inverse of 2
🔷 12. Important Property

👉 VERY IMPORTANT:

a × b ≠ 0  (if both ≠ 0)

👉 Meaning:

If:

x * y = 0

Then:

x = 0 OR y = 0

👉 This is heavily used in ZK constraints

🔷 13. Square Roots in Finite Fields

Surprising fact:

👉 Numbers don’t need to be perfect squares

Example (mod 11):
5 × 5 = 25 → mod 11 = 3

👉 So:

√3 = 5

👉 Also:

Each number has 0 or 2 roots
Roots are additive inverses
🔷 14. Linear Equations Behave Differently

This is where things get tricky.

Over real numbers:

Equations have:

0 solutions
1 solution
infinite solutions
In finite fields:

They can have:

0 solutions
1 solution
p solutions

3. Elliptic curves

An elliptic curve is a type of equation: y² = x³ + ax + b. The solutions to this equation form a set of points.

What's special: you can "add" two points on the curve and get another point. This follows specific geometric rules.

Point multiplication: If P is a point on the curve, then 3P = P + P + P. We can also compute nP for huge n very efficiently. But given only nP (and P), you cannot figure out n — this is the discrete logarithm problem, and it's what makes ZK encryption secure.

4. Generator point G
Every elliptic curve group has a special "starting point" called G (the generator). By multiplying G by different scalars, you get all points in the group:

G = 1·G (the "1" of the group)
2G = G + G
3G = G + G + G
...
If secret = 42, then PublicKey = 42·G
// Given PublicKey and G, you cannot recover 42
5. The discrete logarithm problem (DLP)
Given P = n·G, find n. This is computationally infeasible for the huge numbers used in cryptography. This "one-way function" is the security foundation of ZK proofs.

Why this matters for ZK: We can "encrypt" a number a as a·G. The encrypted value is public, but the secret a cannot be recovered. This is how we hide witness values from the verifier.




