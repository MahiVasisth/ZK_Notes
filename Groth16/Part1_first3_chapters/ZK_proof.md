## Zero Knowledge Proof from R1CS

Now we put it all together. How do we prove we have a valid witness without revealing it?

---

## The Core Idea

Instead of giving the verifier our witness vector a = [a₁, a₂, ..., aₘ], we give them an encrypted version: each element multiplied by an elliptic curve generator point.

```
Plain witness:      a = [3, 7, 21]
Encrypted (G1):     [3·G₁, 7·G₁, 21·G₁]
Encrypted (G2):     [3·G₂, 7·G₂, 21·G₂]

// Verifier can't get 3, 7, or 21 back from these points (discrete log problem!)
```

---

## Why It Still Works

Matrix multiplication with EC points still works correctly:

```
Normal: L · a = (L₁·a₁ + L₂·a₂ + ...) = some number
EC:     L · [a·G₁] = (L₁·a₁·G₁ + L₂·a₂·G₁ + ...) = (answer)·G₁

// The encrypted result's discrete log = the unencrypted result!
```

---

## The Core Trick: Encrypt Your Witness

Instead of sending a = [3, 7, 21], you multiply every element by an elliptic curve generator point:

- 3 becomes 3·G1 (an EC point — looks like random gibberish, can't be reversed)
- 7 becomes 7·G1
- 21 becomes 21·G1

> The key insight is that matrix math still works on encrypted points. If a matrix times [3, 7] gives 21 normally, then the same matrix times [3·G1, 7·G1] gives 21·G1. The answer is still "correct", just encrypted.

---

## Why You Need TWO Encrypted Vectors (G1 and G2)

The verifier needs to check that L·a × R·a = O·a. Checking a multiplication requires a bilinear pairing e(P, Q), which needs one G1 point and one G2 point as inputs. So the prover sends:

- Witness encrypted with **G1** → used for the L and O sides
- Witness encrypted with **G2** → used for the R side

---

## Prover Steps

### Step 1: Compute the Witness
Run the computation, record all intermediate values: inputs, outputs, and any intermediate variables.

### Step 2: Encrypt with G1
For each witness element aᵢ, compute aᵢ·G₁. This is the G1 vector.

### Step 3: Encrypt with G2
For each witness element aᵢ, compute aᵢ·G₂. This is the G2 vector.

### Step 4: Send to Verifier
Send both encrypted vectors. The verifier now has enough to check the proof without learning your secrets.

---

## Verifier Steps

For each constraint row i, the verifier checks:

```
e(Σ lᵢⱼ·[aⱼG₁], Σ rᵢⱼ·[aⱼG₂]) =?= e(Σ oᵢⱼ·[aⱼG₁], G₂)

// Left side:  pairing of (L·a encoded in G1) with (R·a encoded in G2)
// Right side: pairing of (O·a encoded in G1) with G2
// If the witness is valid, these MUST be equal!
```

---

## Public vs Private Inputs

Not everything needs to be hidden. If y=155 is public, the verifier already knows it — so we don't need to encrypt it. The verifier can handle plain numbers directly.

---

## The Cheating Prover Problem

### The Attack
A sneaky prover could send different values in the G1 and G2 vectors — encoding 3 in G1 but 99 in G2 for the same witness slot. The verifier can't see the actual numbers, so how do they catch this?

### The Fix
The verifier does an extra check — it pairs each G1 point against G2 and each G2 point against G1, and checks both results match. If the prover cheated and used different values, this check fails.

---

## Why This Isn't Used in the Real World

### Problem 1: Slow
Every constraint row requires expensive pairing operations, and real circuits have thousands of rows.

### Problem 2: Not Fully Zero Knowledge
An attacker could guess your witness, encrypt their guess the same way, and check if it matches yours.

### The Fix
Real systems like Groth16 fix both issues by adding:
- Randomness (blinding) to prevent witness guessing
- Succinctness via Quadratic Arithmetic Programs (QAPs)
- A trusted setup phase
- More efficient verification formulas

---

## The Foundation

> The core idea — encrypt the witness with EC points, use bilinear pairings to verify the constraint equations hold — is exactly what real ZK proofs do. Everything else is optimization and security hardening.
