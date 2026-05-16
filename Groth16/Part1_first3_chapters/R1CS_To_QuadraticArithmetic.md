First, what are we trying to do?
We have a computation like z = x⁴ - 5y²x². We want to prove we computed it correctly without showing our secret inputs. To do that we need to convert it into a form that's easy to verify quickly.
The journey is:
Formula → R1CS → QAP

## PART 1: Formula to R1CS
Problem: The formula has multiple multiplications chained together. R1CS only allows ONE multiplication per row.
So we break it apart:
v1 = x × x          ← step 1
v2 = v1 × v1        ← step 2  (this is x⁴)
v3 = -5y × y        ← step 3  (this is -5y²)
z  = v3 × v1 + v2   ← step 4
4 multiplications = 4 rows.
Now build three matrices L, R, O.
Think of them like this:

L = who is on the LEFT of each ×
R = who is on the RIGHT of each ×
O = what is the RESULT of each ×

Our witness vector (all our values) is:
[1, z, x, y, v1, v2, v3]
Each column in L, R, O represents one of these variables. Each row represents one multiplication step.
Row 1 (v1 = x × x):
L row1: pick x on left  → [0, 0, 1, 0, 0, 0, 0]
R row1: pick x on right → [0, 0, 1, 0, 0, 0, 0]
O row1: result is v1    → [0, 0, 0, 0, 1, 0, 0]
Do this for all 4 rows and you have your complete L, R, O matrices.

Our 4 steps (4 rows):
v1 = x × x
v2 = v1 × v1
v3 = -5y × y
z  = v3 × v1 + v2

## Witness vector (7 variables = 7 columns):
position:  1   2   3   4   5    6    7
variable: [1,  z,  x,  y,  v1,  v2,  v3]

## Building L matrix (left side of ×)
row1: v1 = [x] × x      → x is on left  → pick column 3
row2: v2 = [v1] × v1    → v1 is on left → pick column 5
row3: v3 = [-5y] × y    → -5y on left   → pick column 4 with -5
row4: z  = [v3] × v1    → v3 is on left → pick column 7
columns:  1   z   x   y   v1  v2  v3
L row1 = [0,  0,  1,  0,  0,  0,  0]
L row2 = [0,  0,  0,  0,  1,  0,  0]
L row3 = [0,  0,  0, -5,  0,  0,  0]
L row4 = [0,  0,  0,  0,  0,  0,  1]

## Building R matrix (right side of ×)
row1: v1 = x × [x]      → x is on right  → pick column 3
row2: v2 = v1 × [v1]    → v1 is on right → pick column 5
row3: v3 = -5y × [y]    → y is on right  → pick column 4
row4: z  = v3 × [v1]    → v1 is on right → pick column 5
columns:  1   z   x   y   v1  v2  v3
R row1 = [0,  0,  1,  0,  0,  0,  0]
R row2 = [0,  0,  0,  0,  1,  0,  0]
R row3 = [0,  0,  0,  1,  0,  0,  0]
R row4 = [0,  0,  0,  0,  1,  0,  0]

## Building O matrix (result of ×)
row1: [v1] = x × x       → result is v1  → pick column 5
row2: [v2] = v1 × v1     → result is v2  → pick column 6
row3: [v3] = -5y × y     → result is v3  → pick column 7
row4: [z]  = v3×v1 + v2  → result is z   → pick column 2
             ↑ but -v2 moves to left side
             so O row4 picks z with +1 and v2 with -1
columns:  1   z   x   y   v1  v2  v3
O row1 = [0,  0,  0,  0,  1,  0,  0]
O row2 = [0,  0,  0,  0,  0,  1,  0]
O row3 = [0,  0,  0,  0,  0,  0,  1]
O row4 = [0,  1,  0,  0,  0, -1,  0]
Row 4 of O has -1 at v2 because the formula is -v2 + z = v3×v1. So z gets +1 and v2 gets -1.

Now verify with real numbers
## Witness values with x=4, y=-2:
v1 = 4×4 = 16
v2 = 16×16 = 256
v3 = -5×(-2)×(-2) = -20
z  = (-20×16) + 256 = -64

## witness = [1, -64, 4, -2, 16, 256, -20]
L·a (each row dot product with witness):
row1: 0+0+1×4+0+0+0+0        = 4
row2: 0+0+0+0+1×16+0+0       = 16
row3: 0+0+0+(-5)×(-2)+0+0+0  = 10
row4: 0+0+0+0+0+0+1×(-20)    = -20

L·a = [4, 16, 10, -20]
R·a:
row1: 0+0+1×4+0+0+0+0        = 4
row2: 0+0+0+0+1×16+0+0       = 16
row3: 0+0+0+1×(-2)+0+0+0     = -2
row4: 0+0+0+0+1×16+0+0       = 16

R·a = [4, 16, -2, 16]
O·a:
row1: 0+0+0+0+1×16+0+0            = 16
row2: 0+0+0+0+0+1×256+0           = 256
row3: 0+0+0+0+0+0+1×(-20)         = -20
row4: 0+1×(-64)+0+0+0+(-1)×256+0  = -64-256 = -320

O·a = [16, 256, -20, -320]
Final check L·a × R·a = O·a:
row1: 4   × 4   = 16    ✓
row2: 16  × 16  = 256   ✓
row3: 10  × -2  = -20   ✓
row4: -20 × 16  = -320  ✓
All 4 rows pass. R1CS is correct.
Verify it works:
L·a × R·a = O·a   ← must be true for every row
Plug in real numbers (x=4, y=-2) and check. If it passes, R1CS is correct.

## PART 2: Handle negative numbers
R1CS uses a finite field — a world where all numbers are between 0 and p-1 (we use p=79 here).
Negative numbers don't exist in this world. So:
-5 → 79 - 5 = 74
-1 → 79 - 1 = 78
-2 → 79 - 2 = 77
Simple rule: negative number + field size = its positive equivalent.
pythonL = (L + 79) % 79   ← converts everything

## All ZK proof math happens inside a finite field. A finite field is just a world where:
Every number must be between 0 and p-1
No decimals
No negatives
No numbers bigger than p-1
If you try to use -5 in this world, the math breaks. The computer throws an error.

## Think of it like a clock:
A clock only has numbers 1 to 12. There is no "negative 3 o'clock". But if someone says go back 3 hours from 2, you land on 11. So -3 becomes 9 on a 12-hour clock.
Same idea here. -5 becomes 74 on a 79-number field.

Specifically in our case:
Our L matrix had -5 in it:
L row3 = [0, 0, 0, -5, 0, 0, 0]
When we later do polynomial interpolation and elliptic curve operations, everything must be in the finite field. If -5 is sitting there, the galois library throws an exception.
So we convert first:
-5 → 74
Now the library is happy. And the math still works identically because 74 and -5 are the same thing in this field.


## PART 3: R1CS to QAP — the main conversion
R1CS checks 4 rows one by one. We want ONE check for everything. Polynomials let us do that.

### Step 1: Convert each column into a polynomial
Take column 4 of L as example:
Column 4:  [0,  0,  74,  0]
Row numbers: 1   2   3   4
These become 4 dots on a graph:
(1, 0)
(2, 0)
(3, 74)
(4, 0)
Find the curve that passes through all 4 dots. That curve is your polynomial.
Do this for every column:
L has 7 columns → 7 polynomials (U_polys)
R has 7 columns → 7 polynomials (V_polys)
O has 7 columns → 7 polynomials (W_polys)
Why: Each polynomial secretly encodes how that variable behaves across all constraints.

### Step 2: Combine polynomials with witness values
Our witness = [1, -64, 4, -2, 16, 256, -20]
Multiply each polynomial by its matching witness value:
term_1 = 1·u1(x) + (-64)·u2(x) + 4·u3(x) + (-2)·u4(x) + 16·u5(x) + 256·u6(x) + (-20)·u7(x)
Same for term_2 and term_3.
Why: This collapses all 7 polynomials into ONE polynomial per side. Now we have just three polynomials representing the entire R1CS.
term_1 represents L·a
term_2 represents R·a
term_3 represents O·a

### Step 3: Build t(x)
t(x) = (x-1)(x-2)(x-3)(x-4)
Check what happens at each constraint point:
t(1) = (1-1)(1-2)(1-3)(1-4) = 0 × ... = 0
t(2) = (2-1)(2-2)(2-3)(2-4) = 1 × 0 × ... = 0
t(3) = (3-1)(3-2)(3-3)(3-4) = 2 × 1 × 0 × ... = 0
t(4) = (4-1)(4-2)(4-3)(4-4) = 3 × 2 × 1 × 0 = 0
t(x) is zero at every constraint point.
Why: We need this to force h(x) to be honest. Any polynomial multiplied by t(x) is also zero at constraint points — so h(x)·t(x) can never hide a bad witness.

### Step 4: Compute h(x)
h(x) = (term_1 × term_2 - term_3) / t(x)
If witness is valid:
term_1 × term_2 - term_3 = 0 at x=1,2,3,4
t(x) = 0 at x=1,2,3,4

→ division is clean, no remainder
→ h(x) exists as a proper polynomial
If witness is invalid:
term_1 × term_2 - term_3 ≠ 0 at some point
t(x) can't divide it cleanly
→ remainder exists
→ witness is caught as wrong
Why: h(x) is the balancing term. term_1 × term_2 has degree 6 but term_3 only has degree 3. h(x)·t(x) absorbs that extra degree so both sides balance.

### Step 5: Final QAP equation
term_1 × term_2 = term_3 + h(x) × t(x)
This ONE equation represents:
ALL 4 rows ✓
ALL 7 variables ✓
ALL constraints ✓
Verifier picks ONE random number τ and checks:
term_1(τ) × term_2(τ) = term_3(τ) + h(τ) × t(τ)
One multiplication. Everything verified.

The whole thing in one picture:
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



## PART 4: How verification works
The verifier picks one random number τ (say τ=17). The prover evaluates:
A = term_1(17)
B = term_2(17)
C = term_3(17) + h(17)×t(17)
Verifier checks: A × B = C
One multiplication. Entire computation verified. Done.

The full journey in one picture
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
