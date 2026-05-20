## Formula to R1CS to QAP — Full Walkthrough

We have a computation like z = x⁴ - 5y²x². We want to prove we computed it correctly without showing our secret inputs. To do that we need to convert it into a form that's easy to verify quickly.

### The Journey
```
Formula → R1CS → QAP
```

---

## PART 1: Formula to R1CS

### The Problem
The formula has multiple multiplications chained together. R1CS only allows ONE multiplication per row. So we break it apart:

```
v1 = x × x          ← step 1
v2 = v1 × v1        ← step 2  (this is x⁴)
v3 = -5y × y        ← step 3  (this is -5y²)
z  = v3 × v1 + v2   ← step 4
```

4 multiplications = 4 rows.

### The Three Matrices

| Matrix | Meaning |
|--------|---------|
| L | Who is on the LEFT of each × |
| R | Who is on the RIGHT of each × |
| O | What is the RESULT of each × |

### Witness Vector

```
position:  1   2   3   4   5    6    7
variable: [1,  z,  x,  y,  v1,  v2,  v3]
```

---

## Building the L Matrix (Left Side of ×)

```
row1: v1 = [x] × x      → x is on left  → pick column 3
row2: v2 = [v1] × v1    → v1 is on left → pick column 5
row3: v3 = [-5y] × y    → -5y on left   → pick column 4 with -5
row4: z  = [v3] × v1    → v3 is on left → pick column 7
```

```
columns:  1   z   x   y   v1  v2  v3
L row1 = [0,  0,  1,  0,  0,  0,  0]
L row2 = [0,  0,  0,  0,  1,  0,  0]
L row3 = [0,  0,  0, -5,  0,  0,  0]
L row4 = [0,  0,  0,  0,  0,  0,  1]
```

---

## Building the R Matrix (Right Side of ×)

```
row1: v1 = x × [x]      → x is on right  → pick column 3
row2: v2 = v1 × [v1]    → v1 is on right → pick column 5
row3: v3 = -5y × [y]    → y is on right  → pick column 4
row4: z  = v3 × [v1]    → v1 is on right → pick column 5
```

```
columns:  1   z   x   y   v1  v2  v3
R row1 = [0,  0,  1,  0,  0,  0,  0]
R row2 = [0,  0,  0,  0,  1,  0,  0]
R row3 = [0,  0,  0,  1,  0,  0,  0]
R row4 = [0,  0,  0,  0,  1,  0,  0]
```

---

## Building the O Matrix (Result of ×)

```
row1: [v1] = x × x       → result is v1 → pick column 5
row2: [v2] = v1 × v1     → result is v2 → pick column 6
row3: [v3] = -5y × y     → result is v3 → pick column 7
row4: [z]  = v3×v1 + v2  → result is z  → pick column 2
             ↑ but -v2 moves to left side
             so O row4 picks z with +1 and v2 with -1
```

```
columns:  1   z   x   y   v1  v2  v3
O row1 = [0,  0,  0,  0,  1,  0,  0]
O row2 = [0,  0,  0,  0,  0,  1,  0]
O row3 = [0,  0,  0,  0,  0,  0,  1]
O row4 = [0,  1,  0,  0,  0, -1,  0]
```

> Row 4 of O has -1 at v2 because the formula is -v2 + z = v3×v1. So z gets +1 and v2 gets -1.

---

## Verify With Real Numbers

### Witness values with x=4, y=-2

```
v1 = 4×4 = 16
v2 = 16×16 = 256
v3 = -5×(-2)×(-2) = -20
z  = (-20×16) + 256 = -64

witness = [1, -64, 4, -2, 16, 256, -20]
```

### L·a

```
row1: 0+0+1×4+0+0+0+0        = 4
row2: 0+0+0+0+1×16+0+0       = 16
row3: 0+0+0+(-5)×(-2)+0+0+0  = 10
row4: 0+0+0+0+0+0+1×(-20)    = -20

L·a = [4, 16, 10, -20]
```

### R·a

```
row1: 0+0+1×4+0+0+0+0        = 4
row2: 0+0+0+0+1×16+0+0       = 16
row3: 0+0+0+1×(-2)+0+0+0     = -2
row4: 0+0+0+0+1×16+0+0       = 16

R·a = [4, 16, -2, 16]
```

### O·a

```
row1: 0+0+0+0+1×16+0+0            = 16
row2: 0+0+0+0+0+1×256+0           = 256
row3: 0+0+0+0+0+0+1×(-20)         = -20
row4: 0+1×(-64)+0+0+0+(-1)×256+0  = -64-256 = -320

O·a = [16, 256, -20, -320]
```

### Final Check: L·a × R·a = O·a

```
row1: 4   × 4   = 16    ✓
row2: 16  × 16  = 256   ✓
row3: 10  × -2  = -20   ✓
row4: -20 × 16  = -320  ✓
```

All 4 rows pass. R1CS is correct.

---

## PART 2: Handle Negative Numbers

### The Problem
R1CS uses a finite field — a world where all numbers are between 0 and p-1 (we use p=79 here). Negative numbers don't exist in this world.

### Conversion Rule
```
-5 → 79 - 5 = 74
-1 → 79 - 1 = 78
-2 → 79 - 2 = 77
```

Simple rule: **negative number + field size = its positive equivalent.**

```python
L = (L + 79) % 79   # converts everything
```

### The Finite Field Rules

All ZK proof math happens inside a finite field where:
- Every number must be between 0 and p-1
- No decimals
- No negatives
- No numbers bigger than p-1

### Clock Analogy

A clock only has numbers 1 to 12. There is no "negative 3 o'clock". But if someone says go back 3 hours from 2, you land on 11. So -3 becomes 9 on a 12-hour clock. Same idea — -5 becomes 74 on a 79-number field.

### In Our Case

Our L matrix had -5 in it:
```
L row3 = [0, 0, 0, -5, 0, 0, 0]
```

After conversion:
```
-5 → 74
L row3 = [0, 0, 0, 74, 0, 0, 0]
```

Now the library is happy. And the math still works identically because 74 and -5 are the same thing in this field.

---

## PART 3: R1CS to QAP — The Main Conversion

R1CS checks 4 rows one by one. We want ONE check for everything. Polynomials let us do that.

### Step 1: Convert Each Column Into a Polynomial

Take column 4 of L as example:
```
Column 4:  [0,  0,  74,  0]
Row numbers: 1   2   3   4
```

These become 4 dots on a graph:
```
(1, 0)
(2, 0)
(3, 74)
(4, 0)
```

Find the curve that passes through all 4 dots. That curve is your polynomial.

Do this for every column:
- L has 7 columns → 7 polynomials (U_polys)
- R has 7 columns → 7 polynomials (V_polys)
- O has 7 columns → 7 polynomials (W_polys)

> Each polynomial secretly encodes how that variable behaves across all constraints.

---

### Step 2: Combine Polynomials With Witness Values

Our witness = [1, -64, 4, -2, 16, 256, -20]

Multiply each polynomial by its matching witness value:
```
term_1 = 1·u1(x) + (-64)·u2(x) + 4·u3(x) + (-2)·u4(x) + 16·u5(x) + 256·u6(x) + (-20)·u7(x)
```

Same for term_2 and term_3.

This collapses all 7 polynomials into ONE polynomial per side:
- term_1 represents L·a
- term_2 represents R·a
- term_3 represents O·a

---

### Step 3: Build t(x)

```
t(x) = (x-1)(x-2)(x-3)(x-4)
```

Check what happens at each constraint point:
```
t(1) = (1-1)(1-2)(1-3)(1-4) = 0
t(2) = (2-1)(2-2)(2-3)(2-4) = 0
t(3) = (3-1)(3-2)(3-3)(3-4) = 0
t(4) = (4-1)(4-2)(4-3)(4-4) = 0
```

> t(x) is zero at every constraint point. Any polynomial multiplied by t(x) is also zero at constraint points — so h(x)·t(x) can never hide a bad witness.

---

### Step 4: Compute h(x)

```
h(x) = (term_1 × term_2 - term_3) / t(x)
```

**If witness is valid:**
- term_1 × term_2 - term_3 = 0 at x=1,2,3,4
- Division is clean, no remainder
- h(x) exists as a proper polynomial ✓

**If witness is invalid:**
- term_1 × term_2 - term_3 ≠ 0 at some point
- t(x) can't divide it cleanly
- Remainder exists → witness is caught as wrong ✗

> h(x) is the balancing term. term_1 × term_2 has degree 6 but term_3 only has degree 3. h(x)·t(x) absorbs that extra degree so both sides balance.

---

### Step 5: Final QAP Equation

```
term_1 × term_2 = term_3 + h(x) × t(x)
```

This ONE equation represents all 4 rows, all 7 variables, and all constraints.

Verifier picks ONE random number τ and checks:
```
term_1(τ) × term_2(τ) = term_3(τ) + h(τ) × t(τ)
```

One multiplication. Everything verified.

---

### The Whole Thing in One Picture

```
4 rows of R1CS
      ↓
Each column → polynomial (interpolation)
      ↓
Multiply by witness → 3 terms (term_1, term_2, term_3)
      ↓
Build t(x) with roots at constraint points
      ↓
Compute h(x) = (term_1 × term_2 - term_3) / t(x)
      ↓
Final: term_1 × term_2 = term_3 + h×t
      ↓
Check at ONE random point τ ✓
```

---

## PART 4: How Verification Works

The verifier picks one random number τ (say τ=17). The prover evaluates:
```
A = term_1(17)
B = term_2(17)
C = term_3(17) + h(17)×t(17)
```

Verifier checks: **A × B = C**

One multiplication. Entire computation verified. Done.

---

## The Full Journey in One Picture

```
z = x⁴ - 5y²x²
        ↓
Break into 4 single multiplications
        ↓
Build L, R, O matrices (R1CS)
        ↓
Convert negatives to field equivalents
        ↓
Interpolate each column → polynomials
        ↓
Multiply by witness → 3 terms (u, v, w)
        ↓
Compute h(x) = (u×v - w) / t(x)
        ↓
Final check: u×v = w + h×t  ✓
        ↓
Verifier checks at ONE random point
```
