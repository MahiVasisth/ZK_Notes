## The Problem We Need to Solve

After QAP, the verifier needs to check:

```
A × B = C
```

Where A, B, C are polynomials evaluated at a random point τ. But here's the problem:

- If verifier tells prover "evaluate at τ = 7"
- Prover knows τ and can cheat

We need τ to be secret. Nobody should know it. But someone needs to SET it up first. That's what trusted setup solves.

---

## The Core Idea

Someone picks a secret number τ. Computes powers of τ multiplied by elliptic curve points. Then destroys τ forever.

What remains is called the **Structured Reference String (SRS)**:

```
SRS = [τ³G, τ²G, τG, G]
```

These are elliptic curve points. Nobody can reverse them to find τ (discrete log problem).

---

## How It Lets You Evaluate Polynomials Without Knowing τ

Say your polynomial is:

```
f(x) = 4x² + 7x + 8
```

Normally you'd compute f(7) by plugging in 7. But τ is secret so you can't do that. Instead you use the SRS as a calculator:

```
f(τ) = 4·(τ²G) + 7·(τG) + 8·G
     = 4·Ω₂  +  7·Ω₁  +  8·G
```

You just multiplied your coefficients [4, 7, 8] by the SRS points [τ²G, τG, G] and added them up.

> Result is an elliptic curve point encoding f(τ). You evaluated at τ without ever knowing τ. 🤯

---

## Why Is This Called TRUSTED Setup?

Because the person who generated τ could have kept it. If they did, they could forge proofs forever. So we TRUST that they deleted τ after generating the SRS.

But trusting one person is dangerous. So we use multi-party computation.

---

## Multi-Party Computation — Powers of Tau Ceremony

Instead of one person, many people contribute:

```
Step 1: Alice picks secret τ
        generates SRS
        publishes it
        DELETES τ

Step 2: Bob takes Alice's SRS
        multiplies in his own secret γ
        now combined secret is τ×γ
        DELETES γ

Step 3: Charlie does same thing
        combined secret is τ×γ×δ
        DELETES δ

...repeat with as many people as you want
```

### Why This Is Safe

Final SRS is safe as long as **ONE person deleted their secret**. Even if Alice kept τ, she doesn't know γ or δ. She can't recover the final secret.

---

## Verifying the SRS Is Genuine

### The Problem
How do you know the SRS actually contains powers of τ and not random numbers?

### The Solution
The setup also publishes τG₂. Then anyone can verify:

```
e(τG₂, Ωᵢ) = e(G₂, Ωᵢ₊₁)
```

This pairing check confirms each element is exactly τ times the previous one — without knowing τ.

---

## What the SRS Contains

### Three Parts

```
SRS_G1 = [τⁿG1, τⁿ⁻¹G1, ..., τG1, G1]
SRS_G2 = [τⁿG2, τⁿ⁻¹G2, ..., τG2, G2]
SRS_HT = [τⁿ⁻²t(τ)G1, ..., t(τ)G1]
```

### What Each Part Is For

| Part | Purpose |
|------|---------|
| SRS_G1 | For evaluating u(x) and w(x) polynomials |
| SRS_G2 | For evaluating v(x) polynomial |
| SRS_HT | For evaluating h(x)·t(x) without knowing τ |

---

## The Full Flow

```
Trusted setup picks τ
        ↓
Computes SRS (powers of τ × EC points)
        ↓
Destroys τ forever
        ↓
Publishes SRS
        ↓
Prover uses SRS to evaluate polynomials at τ
(without knowing τ)
        ↓
Verifier checks A × B = C
(without knowing τ)
        ↓
Nobody knows τ but proof still works ✓
```
