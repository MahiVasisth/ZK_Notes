
## Practice Exercises
Work through these to solidify your understanding.

## Modular arithmetic
1. Compute: (11 × 7) mod 13
Try it by hand. What is 77 mod 13?

Show hint

2. What is -3 mod 7?
Remember: in modular arithmetic, negative numbers are converted by adding the modulus until positive.

Show hint
R1CS construction

3. Write the witness vector for: out = x × y, with x=5, y=4
What goes in [1, out, x, y]?

Show hint

4. How many R1CS constraints does z = a × b × c × d × e require?
Remember: each multiplication of variables needs one constraint, and we need intermediate variables.

Show hint

5. For z = 3x² + y, write the L, R, O matrices
Witness = [1, z, x, y, v1] where v1 = 3x·x. Rearrange: -y + z = 3x·x, so the single constraint is: -y + z = (3x) × x

Show hint
Bilinear pairings

6. If e(3G₁, 4G₂) represents b¹², what does e(3G₁, 4G₂) × e(2G₁, 6G₂) equal?
Remember: G_T elements multiply by adding exponents (like bˣ × bʸ = bˣ⁺ʸ)

Show hint

7. True or false: e(P, Q) = e(Q, P) always
Think about it — P must be in G1 and Q must be in G2. What happens if you swap them?

Show hint
Conceptual

8. Why does a verifier need BOTH the G1 and G2 encrypted witness vectors?
Think about what the pairing function e(·,·) needs as input, and what the verifier is checking.

Show hint
