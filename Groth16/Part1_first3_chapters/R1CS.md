## Rank 1 Constraint System (R1CS)
R1CS is a way to express any computation as a set of simple equations, each with exactly one multiplication.

## Why exactly one multiplication?
Bilinear pairings can only "verify" one multiplication at a time — the output of a pairing can't be paired again. So we need to break all computations down to single multiplications.

## Addition is "free"! In ZK circuits, additions don't create new constraints. Only multiplications do. That's why you often hear "addition is free" in ZK contexts.
The witness vector
The witness is your secret — all the values (inputs, outputs, intermediate variables) that prove you correctly ran the computation. For z = x·y with x=3, y=7:

Witness = [1, z, x, y] = [1, 21, 3, 7]
// First element is always 1 (a convenience constant)
// Then output, then inputs, then intermediate variables
The matrix equation: L·a ∘ R·a = O·a
The R1CS expresses constraints as matrix multiplications:

L (Left): which variables are on the LEFT side of each multiplication
R (Right): which variables are on the RIGHT side
O (Output): which variable holds the RESULT
a: the witness vector
∘: element-wise multiplication (Hadamard product)
Example: z = x · y
Witness = [1, z, x, y]. One constraint → one row in each matrix:

Columns represent [1, z, x, y]
L = [0, 0, 1, 0] ← x is on the left
R = [0, 0, 0, 1] ← y is on the right
O = [0, 1, 0, 0] ← z holds the result

Check: L·a = [0,0,1,0]·[1,21,3,7] = 3 (= x)
R·a = [0,0,0,1]·[1,21,3,7] = 7 (= y)
O·a = [0,1,0,0]·[1,21,3,7] = 21 (= z)
3 × 7 = 21 ✓
Example: z = x·y + 2
The "+2" is an addition, so no new constraint needed! Rearrange: z - 2 = x·y, or: -2 + z = x·y

Columns represent [1, z, x, y]
L = [0, 0, 1, 0] ← x
R = [0, 0, 0, 1] ← y
O = [-2, 1, 0, 0] ← (-2·1 + 1·z) = z - 2

// The "1" column in O holds the constant -2
Interactive R1CS checker
Check: z = x · y
x =
4
y =
7
Witness = [1, 28, 4, 7]
L·a = 4 (= x = 4)
R·a = 7 (= y = 7)
O·a = 28 (= z = 28)
L·a × R·a = 28 = O·a = 28 ✓ VALID
Multiple constraints: z = x·y·w
With three variables multiplied, we need intermediate variables (each multiplication = one constraint):

v₁ = x · y ← constraint 1
z = v₁ · w ← constraint 2

Witness = [1, z, x, y, w, v₁]
L (2 rows) = [[0,0,1,0,0,0], ← x
[0,0,0,0,0,1]] ← v₁
R (2 rows) = [[0,0,0,1,0,0], ← y
[0,0,0,0,1,0]] ← w
O (2 rows) = [[0,0,0,0,0,1], ← v₁
[0,1,0,0,0,0]] ← z
Key rule: The number of rows in L, R, O equals the number of multiplications in your computation. Addition and subtraction don't add rows!