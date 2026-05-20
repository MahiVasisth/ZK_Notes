## Rank 1 Constraint System (R1CS)

R1CS is a way to express any computation as a set of simple equations, each with exactly one multiplication.

---

## Why Exactly One Multiplication?

Bilinear pairings can only "verify" one multiplication at a time — the output of a pairing can't be paired again. So we need to break all computations down to single multiplications.

---

## Addition is "Free"!

In ZK circuits, additions don't create new constraints. Only multiplications do. That's why you often hear "addition is free" in ZK contexts.

---

## The Witness Vector

The witness is your secret — all the values (inputs, outputs, intermediate variables) that prove you correctly ran the computation.

### Example: z = x·y with x=3, y=7

```
Witness = [1, z, x, y] = [1, 21, 3, 7]
// First element is always 1 (a convenience constant)
// Then output, then inputs, then intermediate variables
```

---

## The Matrix Equation: L·a ∘ R·a = O·a

The R1CS expresses constraints as matrix multiplications:

| Symbol | Meaning |
|--------|---------|
| L (Left) | Which variables are on the LEFT side of each multiplication |
| R (Right) | Which variables are on the RIGHT side |
| O (Output) | Which variable holds the RESULT |
| a | The witness vector |
| ∘ | Element-wise multiplication (Hadamard product) |

---

## Example: z = x · y

Witness = [1, z, x, y]. One constraint → one row in each matrix.

### Matrices (columns represent [1, z, x, y])

```
L = [0, 0, 1, 0]   ← x is on the left
R = [0, 0, 0, 1]   ← y is on the right
O = [0, 1, 0, 0]   ← z holds the result
```

### Verification

```
L·a = [0,0,1,0]·[1,21,3,7] = 3  (= x)
R·a = [0,0,0,1]·[1,21,3,7] = 7  (= y)
O·a = [0,1,0,0]·[1,21,3,7] = 21 (= z)

3 × 7 = 21 ✓
```

---

## Example: z = x·y + 2

The "+2" is an addition, so no new constraint needed!

### Rearranging
z - 2 = x·y → -2 + z = x·y

### Matrices (columns represent [1, z, x, y])

```
L = [ 0, 0, 1, 0]   ← x
R = [ 0, 0, 0, 1]   ← y
O = [-2, 1, 0, 0]   ← (-2·1 + 1·z) = z - 2
// The "1" column in O holds the constant -2
```

---

## Multiple Constraints: z = x·y·w

With three variables multiplied, we need intermediate variables (each multiplication = one constraint):

```
v₁ = x · y   ← constraint 1
z  = v₁ · w  ← constraint 2
```

### Witness

```
Witness = [1, z, x, y, w, v₁]
```

### Matrices

```
L (2 rows) = [[0,0,1,0,0,0],   ← x
              [0,0,0,0,0,1]]   ← v₁

R (2 rows) = [[0,0,0,1,0,0],   ← y
              [0,0,0,0,1,0]]   ← w

O (2 rows) = [[0,0,0,0,0,1],   ← v₁
              [0,1,0,0,0,0]]   ← z
```

---

## Key Rule

> The number of rows in L, R, O equals the number of multiplications in your computation. Addition and subtraction don't add rows!
