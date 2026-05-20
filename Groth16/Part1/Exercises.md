## Practice Exercises

Work through these to solidify your understanding.

---

## Modular Arithmetic

### Exercise 1
Compute: (11 × 7) mod 13

Try it by hand. What is 77 mod 13?

> **Hint:** Divide 77 by 13, find the remainder.

---

### Exercise 2
What is -3 mod 7?

> **Hint:** In modular arithmetic, negative numbers are converted by adding the modulus until positive.

---

## R1CS Construction

### Exercise 3
Write the witness vector for: out = x × y, with x=5, y=4

What goes in [1, out, x, y]?

> **Hint:** Plug in the values — out = 5 × 4 = 20.

---

### Exercise 4
How many R1CS constraints does z = a × b × c × d × e require?

> **Hint:** Each multiplication of variables needs one constraint, and we need intermediate variables.

---

### Exercise 5
For z = 3x² + y, write the L, R, O matrices.

```
Witness = [1, z, x, y, v1] where v1 = 3x·x
Rearrange: -y + z = 3x·x
Single constraint: -y + z = (3x) × x
```

> **Hint:** L picks 3x on the left, R picks x on the right, O picks the result (-y + z).

---

## Bilinear Pairings

### Exercise 6
If e(3G₁, 4G₂) represents b¹², what does e(3G₁, 4G₂) × e(2G₁, 6G₂) equal?

> **Hint:** G_T elements multiply by adding exponents — bˣ × bʸ = bˣ⁺ʸ

---

### Exercise 7
True or false: e(P, Q) = e(Q, P) always

> **Hint:** P must be in G1 and Q must be in G2. What happens if you swap them?

---

## Conceptual

### Exercise 8
Why does a verifier need BOTH the G1 and G2 encrypted witness vectors?

> **Hint:** Think about what the pairing function e(·,·) needs as input, and what the verifier is checking.
