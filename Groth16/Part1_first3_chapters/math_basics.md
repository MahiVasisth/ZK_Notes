## Math You Need to Know

Don't panic — you don't need a math degree. Here's all the core math explained plainly.

---

## 1. Finite Fields

### Overview
A finite field is just a set of numbers (0 to p-1) where you can do +, -, ×, ÷ and always get another number in the same set. It uses modular arithmetic.

In ZK proofs, p is usually the order of an elliptic curve — a specific huge prime number.

### What is a Finite Field?
A finite field is a small set of numbers where all math operations work properly.

That means:
- Addition
- Subtraction
- Multiplication
- Division (except by 0)

And answers always stay inside the set.

### Example: Field with p = 7
Set: {0, 1, 2, 3, 4, 5, 6}

All operations are done mod 7

#### Addition
3 + 5 = 8 → 8 mod 7 = 1

#### Multiplication
2 × 5 = 10 → 10 mod 7 = 3

#### Subtraction
3 − 5 = -2 → mod 7 = 5

> This "wrapping around" is the core idea.

---

## 2. Modular Arithmetic

### Overview
This is the mechanism finite fields use.

"mod p" means: take remainder after division by p

### Example
12 mod 7 = 5

### General Form
c = a + b (mod p)

### In Code
(a + b) % p

---

## 3. Order of the Field

### Definition
The number of elements in the field.

### Example
If p = 7, then order = 7

---

## 4. Addition Identity

### Rule
Adding p doesn't change anything.

a + p ≡ a (mod p)

### Example
3 + 7 = 10 → 10 mod 7 = 3

---

## 5. Additive Inverse ⚠️ Very Important

### Definition
A number which gives 0 when added.

### In Normal Math
5 + (-5) = 0

### In Finite Field (p = 7)
We don't use negatives directly. Instead:

**Additive inverse of a = p − a**

### Example
Additive inverse of 5: 7 - 5 = 2

Check: 5 + 2 = 7 → mod 7 = 0

### Key Rules
- Every number has one inverse
- 0 is its own inverse

---

## 6. Multiplicative Inverse

### Definition
A number which gives 1 when multiplied.

### In Normal Math
5 × (1/5) = 1

### In Finite Field (p = 7)
Find number b such that: a × b mod 7 = 1

### Example
Find inverse of 4: 4 × 2 = 8 → mod 7 = 1 → inverse of 4 is 2

### Key Rules
- 0 has NO inverse
- Every non-zero number has exactly one inverse
- 1 is its own inverse
- (p − 1) is its own inverse

---

## 7. Why (p − 1) is Special

### Reason
Because: (p − 1) ≡ -1

And: (-1) × (-1) = 1

---

## 8. Division in Finite Fields

### Rule
Division = multiplication by inverse

### Example
1/3 (mod 7)
- inverse of 3 = 5
- so: 1/3 = 5

---

## 9. Fermat's Little Theorem

### Formula
a^(p−1) ≡ 1 (mod p)

### Derived Inverse Formula
a^(−1) ≡ a^(p−2) (mod p)

### Example
Inverse of 3 mod 7: 3^5 mod 7 = 5

---

## 10. No Precision Loss ⚠️ Very Important for ZK

### Normal Computers
1/3 = 0.333333... (approximate)

### Finite Field
1/3 = exact value (inverse of 3) — no rounding errors

### Why It Matters
**This is why ZK uses finite fields.**

---

## 11. No Even/Odd Concept

### Reason
Every number can be divided by 2.

### Example
3 / 2 → multiply by inverse of 2

---

## 12. Important Property ⚠️ Very Important

### Rule
a × b ≠ 0 (if both ≠ 0)

### Meaning
If x × y = 0, then x = 0 OR y = 0

### Why It Matters
**This is heavily used in ZK constraints.**

---

## 13. Square Roots in Finite Fields

### Surprising Fact
Numbers don't need to be perfect squares.

### Example (mod 11)
5 × 5 = 25 → mod 11 = 3, so √3 = 5

### Key Rules
- Each number has 0 or 2 roots
- Roots are additive inverses of each other

---

## 14. Linear Equations Behave Differently

### Over Real Numbers
Equations have: 0, 1, or infinite solutions

### In Finite Fields
They can have: 0, 1, or p solutions

---

## 3. Elliptic Curves

### Overview
An elliptic curve is a type of equation: y² = x³ + ax + b. The solutions form a set of points.

### Point Addition
You can "add" two points on the curve and get another point, following specific geometric rules.

### Point Multiplication
If P is a point, then 3P = P + P + P. We can compute nP for huge n efficiently, but given only nP (and P), you cannot figure out n — this is the **discrete logarithm problem**, and it's what makes ZK encryption secure.

### Generator Point G

#### Definition
Every elliptic curve group has a special starting point called G (the generator). By multiplying G by different scalars, you get all points in the group.

#### Example
- G = 1·G (the "1" of the group)
- 2G = G + G
- 3G = G + G + G
  If secret = 42, then PublicKey = 42·G
// Given PublicKey and G, you cannot recover 42

---

## 4. The Discrete Logarithm Problem (DLP)

### Definition
Given P = n·G, find n. This is computationally infeasible for the huge numbers used in cryptography.

### Role in Security
This "one-way function" is the security foundation of ZK proofs.

### Why This Matters for ZK

#### How It's Used
We can "encrypt" a number a as a·G. The encrypted value is public, but the secret a cannot be recovered.

#### Significance
**This is how we hide witness values from the verifier.**
