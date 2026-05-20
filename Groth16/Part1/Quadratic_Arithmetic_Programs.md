## What Problem Are We Solving?

R1CS checks constraints one row at a time — if you have 1000 constraints, that's 1000 checks. We want to do ALL of them in ONE check. QAP is how.

### The Key Discovery: Vectors and Polynomials Are Interchangeable

Every list of numbers has exactly one unique polynomial representing it. And here's the magic:
- Add vectors first, then convert → same result as
- Convert first, then add polynomials

This is called a **homomorphism** — the two worlds (vectors and polynomials) behave identically under addition. So anything you can do with vectors, you can do with polynomials instead.

### Why This Matters: Checking Equality

Checking if two vectors are equal means comparing every element — n checks. But checking if two polynomials are equal? Pick ONE random point, evaluate both, compare. Done. One check (Schwartz-Zippel).

So if vectors and polynomials are interchangeable, we can convert our whole R1CS into polynomials and check everything in one shot.

---

## How to Convert R1CS to QAP

The R1CS is L·a ∘ R·a = O·a. Each of L, R, O is a matrix. Here's the conversion:

### Step 1: Interpolate Columns
Take each column of L and run Lagrange interpolation on it. If L has 4 columns, you get 4 polynomials:

u₁(x), u₂(x), u₃(x), u₄(x)

Do the same for R → v₁...v₄, and O → w₁...w₄.

### Step 2: Combine Into One Polynomial
Because of the homomorphism, the entire matrix multiplication L·a becomes just one polynomial:

u(x) = a₁·u₁(x) + a₂·u₂(x) + a₃·u₃(x) + a₄·u₄(x)

Same for R → v(x), and O → w(x). The whole R1CS becomes:

**u(x) · v(x) = w(x)**

---

## The Degree Problem — Why We Can't Stop There

u(x) and v(x) each have degree n-1. Multiply them together and you get degree 2n-2. But w(x) only has degree n-1. Two polynomials of different degrees can never be equal as polynomials — so u(x)·v(x) = w(x) is always false on paper, even when your witness is perfectly valid.

> The underlying values at the constraint points are equal, but as polynomials they don't match.

---

## The Fix: h(x) and t(x)

### Target Polynomial
Define a "target polynomial":

t(x) = (x-1)(x-2)(x-3)...(x-n)

This polynomial is zero at every constraint point x=1,2,...,n.

### Computing h(x)
h(x) = (u(x)·v(x) - w(x)) / t(x)

If your witness is valid, this division is clean — no remainder. The final balanced QAP equation is:

**u(x)·v(x) = w(x) + h(x)·t(x)**

Both sides now have the same degree. h(x)·t(x) is the "balancing" term that absorbs the degree difference.

### Why the Prover Can't Cheat with h(x)
Because t(x) has roots at 1,2,...,n, anything multiplied by t(x) is also zero at those points. A fake h(x) can't accidentally make a bad witness look valid — the roots constrain what h(x)·t(x) can possibly be.

---

## The Final O(1) Check

The verifier sends a random point τ. The prover responds with three numbers:

```
A = u(τ)
B = v(τ)
C = w(τ) + h(τ)·t(τ)
```

Verifier checks: **A × B = C**

One multiplication. Entire R1CS verified. Done.

---

## One Remaining Problem

How does the verifier know the prover evaluated the polynomials honestly? The prover could just make up A, B, C where A×B=C without using the QAP polynomials at all. That's what trusted setups (covered next) solve.

---

## One Line Summary

QAP converts the entire R1CS into three polynomials, adds h(x)·t(x) to fix a degree mismatch, and lets you verify everything with one multiplication at a random point instead of checking every constraint row individually.

---

## Exercises

### Level 1 — Understanding the Basics

#### Exercise 1
How many polynomials do you get when you interpolate the columns of a matrix L that has 5 columns and 3 rows?

**Answer:** 5 polynomials (one per column), each of degree at most 2 (since 3 rows → degree 3-1 = 2).

#### Exercise 2
If u(x) has degree 3 and v(x) has degree 3, what is the degree of u(x)·v(x)?

**Answer:** degree 6 (multiplying polynomials adds their degrees: 3+3=6).

#### Exercise 3
If your R1CS has 4 rows, what is t(x)?

**Answer:** t(x) = (x-1)(x-2)(x-3)(x-4). One factor per row, each factor zeroes out at that row's x-value.

---

### Level 2 — Building Intuition

#### Exercise 4
Your R1CS has n=3 rows and m=4 columns. Answer these:
- What degree are u(x), v(x), w(x)?
- What degree is u(x)·v(x)?
- What degree is t(x)?
- What degree is h(x)?

**Answer:**
- u(x), v(x), w(x) → degree 2 (n-1 = 3-1 = 2)
- u(x)·v(x) → degree 4 (2+2)
- t(x) → degree 3 (one factor per row)
- h(x) = (u·v - w)/t → degree 4-3 = 1 (just a linear polynomial ax+b)

#### Exercise 5
Why can't you just write u(x)·v(x) = w(x) and call it done?

**Answer:** u(x)·v(x) has degree 2n-2 but w(x) only has degree n-1. These can never be equal as polynomials (different degrees = different polynomials). Even though the underlying witness values satisfy the constraints, the polynomial equation is always unbalanced. That's why you need h(x)·t(x) to absorb the degree difference.

#### Exercise 6
You compute h(x) = (u(x)·v(x) - w(x)) / t(x) and get a remainder. What does this tell you?

**Answer:** Your witness is invalid. A valid witness always makes u(x)·v(x) - w(x) exactly divisible by t(x) with no remainder. A remainder means the constraints aren't satisfied.

---

### Level 3 — Hands-on Computation

#### Exercise 7
Convert this simple R1CS to QAP.

Circuit: z = x * y with x=2, y=3, z=6.

```
Witness = [1, z, x, y] = [1, 6, 2, 3]

Matrices (columns represent [1, z, x, y]):
L = [0, 0, 1, 0]   ← x on the left
R = [0, 0, 0, 1]   ← y on the right
O = [0, 1, 0, 0]   ← z is the result
```

Since there is only 1 row, x-values = [1].

**Step 1 — Interpolate each column of L at x=[1]:**
- Column 1 of L = [0] → u₁(x) = 0
- Column 2 of L = [0] → u₂(x) = 0
- Column 3 of L = [1] → u₃(x) = 1
- Column 4 of L = [0] → u₄(x) = 0

**Step 2 — Compute u(x) using witness:**
```
u(x) = a₁·u₁(x) + a₂·u₂(x) + a₃·u₃(x) + a₄·u₄(x)
     = 1·0 + 6·0 + 2·1 + 3·0
     = 2
```

**Step 3 —** Do the same for R → v(x) = 3, and O → w(x) = 6.

**Step 4 —** Compute t(x): since n=1 row, t(x) = (x-1).

**Step 5 — Compute h(x):**
```
h(x) = (u(x)·v(x) - w(x)) / t(x)
     = (2·3 - 6) / (x-1)
     = 0 / (x-1)
     = 0
```

**Step 6 — Verify:**
u(x)·v(x) = w(x) + h(x)·t(x) → 2·3 = 6 + 0·(x-1) → **6 = 6 ✓**

#### Exercise 8
Now try with 2 rows. Circuit: z = x * y * w broken into v1 = x\*y and z = v1\*w.

With x=2, y=3, w=4: v1=6, z=24.

```
Witness = [1, z, x, y, w, v1] = [1, 24, 2, 3, 4, 6]
```

Your task: write out the L, R, O matrices (one row per multiplication), identify which columns map to which variables, then confirm the R1CS holds: L·a \* R·a = O·a for both rows.

> Hint for L: row 1 should select x on the left (column 3). Row 2 should select v1 on the left (column 6).

#### Exercise 9
True or false — and explain why.

*"If h(x) divides cleanly with no remainder, the prover definitely has a valid witness."*

**Answer:** False — almost, but not quite. A clean division means the QAP polynomial equation is balanced, which means the witness satisfies the polynomial constraints. But the prover could still be dishonest about which polynomial they used. This is exactly why trusted setups and Groth16 exist — to force the prover to use the correct polynomials evaluated at the secret point τ.

#### Exercise 10 — The Big Picture Question

Without looking anything up, explain in your own words why QAP is better than R1CS for verification.

**A good answer covers:**
- R1CS requires checking n rows one by one (O(n) time)
- QAP converts everything into three polynomials
- The verifier picks one random point τ, prover returns three numbers A=u(τ), B=v(τ), C=w(τ)+h(τ)t(τ)
- Verifier checks A×B=C
- One multiplication instead of n checks
- Proof size stays constant (256 bytes in Groth16) regardless of how large the circuit is
