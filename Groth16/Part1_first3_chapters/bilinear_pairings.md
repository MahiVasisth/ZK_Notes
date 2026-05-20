## Bilinear Pairings

This is the most mathematically exotic piece. Let's build intuition step by step.

### The Problem We're Trying to Solve

Suppose Alice has secret numbers p and q where p × q = r. She gives Bob the encrypted versions: P = p·G, Q = q·G, R = r·G. Can Bob verify that p × q = r without learning p, q, or r?

With regular elliptic curve math alone: No! Bob can verify additions (P + Q = R means p + q = r) but not multiplications.

---

## Enter Bilinear Pairings

A bilinear pairing is a special function e(P, Q) that takes two EC points and returns an element in a special group G_T.

### Key Property

e(a·G₁, b·G₂) = e(ab·G₁, G₂) = e(G₁, ab·G₂)

> In plain english: the pairing "knows" about the product of discrete logs

### So to check if p × q = r:
e(P, Q) =?= e(R, G₂)
e(p·G₁, q·G₂) =?= e(r·G₁, G₂)

---

## What "Bilinear" Means

Bilinear means: if you hold one argument constant, the output varies linearly with the other argument.

### Examples
e(2·G₁, 3·G₂) = e(6·G₁, G₂) ✓
e(aG₁ + bG₁, cG₂) = e(aG₁,cG₂) × e(bG₁,cG₂) ✓

### G_T Intuition

Elements in G_T behave like powers of a base b. So e(P,Q) is like b^(pq). When you multiply two G_T elements, you ADD their exponents.
e(2G,3G) × e(4G,5G) = b^6 × b^20 = b^26

### G1 and G2 — Two Different Groups

In practice, pairings use two different elliptic curve groups G1 and G2 (asymmetric pairings). G2 uses "field extensions" — its x and y coordinates are pairs of numbers (like complex numbers have a real and imaginary part).

> A bilinear pairing lets you prove "these hidden numbers multiply correctly" without revealing the numbers.

---

## Step 1: What Problem Are We Solving?

### Setup
You have secret numbers: p · q = r

But you don't want to reveal p, q, r. Instead, convert them into elliptic curve points:

P = pG, Q = qG, R = rG

- You hide numbers
- Only show points

---

## Step 2: The Magic Function e()

### Pairing Function
e(P, Q) — think of it like a special verifier function.

### Key Property (THIS IS EVERYTHING)

e(aG, bG) = e(G, G)^ab

- Left side uses hidden values (a, b)
- Right side combines them as ab

> So pairing secretly encodes multiplication.

---

## Step 3: How Verification Works

### Instead of checking:
p · q = r

### We check:
e(P, Q) = e(G, R)

### Why This Works
- Left → encodes pq
- Right → encodes r
- If equal → multiplication is correct

### Intuition
Think of pairing like a black box that turns elliptic curve points into a value where multiplication becomes exponent math.

---

## Step 4: Even More Powerful

### Checking Multiple Equations at Once

e(P1, Q1) · e(P2, Q2) = e(G, R)

This means you can verify p1q1 + p2q2 = r WITHOUT knowing any numbers.

---

## Step 5: What Ethereum Actually Does

### Ethereum's Approach (EIP-197)
Ethereum doesn't return pairing values. Instead it checks:

∑ e(Aᵢ, Bᵢ) = 0

- Add multiple pairing results
- Check if result = 0
- If yes → proof is valid

### Why This Design?
- Pairing outputs are huge (12D objects)
- We only care about equality, not actual values

---

## Step 6: Real ZK Proof (Groth16)

### Final Verification

e(A, B) = e(α, β) + e(L, γ) + e(C, δ)

### Rewritten

0 = e(−A, B) + e(α, β) + e(L, γ) + e(C, δ)

> This matches Ethereum's rule: "sum of pairings = 0"

---

## Step 7: What Are G1, G2, GT?

| Thing | Meaning |
|-------|---------|
| G1 | Simple elliptic curve points |
| G2 | Fancy extended points (2D coordinates inside coordinates) |
| GT | Output group (pairing result) |

---

## Final Mental Model

### Core Idea
Forget math. Think like this:

> Bilinear pairing is a multiplication checker for hidden values

It lets you verify multiplications, equations, and constraints WITHOUT revealing inputs.

### 10-Second Summary
1. Convert numbers → elliptic curve points
2. Use pairing e()
3. Check equation using pairings
4. If equal → math is valid, no secrets revealed

---

## Python Example

```python
G1 = (1, 2)                    # normal 2D point
G2 = ((x1, x2), (y1, y2))     # 2D point with 2D coordinates

# But the math works exactly the same!
multiply(G1, 3) + multiply(G1, 3) == multiply(G1, 6)  # True
multiply(G2, 3) + multiply(G2, 3) == multiply(G2, 6)  # True
```

---

## Ethereum's ecPairing Precompile

### Overview
Ethereum has a built-in operation (at address 0x08) for pairings. It takes pairs of (G1, G2) points and checks:

a₁b₁ + a₂b₂ + ... + aₙbₙ = 0

### Why Zero?
// Most ZK verifiers check equations of the form:
e(A₁, B₂) = e(C₁, D₂)
// Which is equivalent to:
e(-A₁, B₂) + e(C₁, D₂) = 0
