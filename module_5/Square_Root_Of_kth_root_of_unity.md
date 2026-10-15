# Squaring the k-th Roots of Unity

Let's understand this RareSkills lesson in very simple words, assuming you have no engineering mathematics background. We'll build the idea step by step.

---

## 1. First, what is a root of unity?

A **root of unity** is simply a number that becomes $1$ when you raise it to a particular power.

For example, take the number $-1$:

- $(-1)^1 = -1$
- $(-1)^2 = 1$
- $(-1)^3 = -1$
- $(-1)^4 = 1$

Notice that $(-1)^2 = 1$.

So, $1$ and $-1$ are the **second roots of unity**, because raising either number to the power of 2 gives 1.

Mathematically:

$$
1^2 = 1
$$

$$
(-1)^2 = 1
$$

That's the basic idea!

---

## 2. What does a k-th root of unity mean?

The letter $k$ just tells us which power we need to use.

For example:

| Type | Meaning |
|---|---|
| 2nd roots of unity | Numbers that become 1 when raised to power 2 |
| 4th roots of unity | Numbers that become 1 when raised to power 4 |
| 8th roots of unity | Numbers that become 1 when raised to power 8 |

In ZK mathematics, these roots are often represented using the Greek letter $\omega$ (omega).

For a primitive 8th root of unity, we have:

$$
\omega^8 = 1
$$

You don't need to know how to calculate $\omega$ yet. Just remember that raising $\omega$ to the power 8 gives 1.

---

## 3. The main idea: What happens when we square every root?

This is the main topic of the RareSkills lesson. The rule is:

> If we square every k-th root of unity, where $k$ is even, we get only $k/2$ distinct roots. Those roots are the $(k/2)$-th roots of unity.

Let's understand what this means with an example.

Imagine we start with 8 roots of unity:

$$
\{1, \omega, \omega^2, \omega^3, \omega^4, \omega^5, \omega^6, \omega^7\}
$$

There are 8 elements in this set.

Now, square every element. Squaring means multiplying a number by itself.

$$
\{1^2, \omega^2, \omega^4, \omega^6, \omega^8, \omega^{10}, \omega^{12}, \omega^{14}\}
$$

Notice something: the exponents have doubled.

But we know that $\omega^8 = 1$. That means powers of $\omega$ repeat after every 8 powers. So we can simplify:

- $\omega^8 = 1$
- $\omega^{10} = \omega^2$
- $\omega^{12} = \omega^4$
- $\omega^{14} = \omega^6$

Our set becomes:

$$
\{1, \omega^2, \omega^4, \omega^6, 1, \omega^2, \omega^4, \omega^6\}
$$

Look carefully! The same four elements appear twice.

After removing duplicates, we get:

$$
\boxed{\{1, \omega^2, \omega^4, \omega^6\}}
$$

We started with 8 elements but ended up with only 4 distinct elements.

### See how the number of roots changes

| | Number of roots | What remains |
|---|---|---|
| **Before squaring** | 8 roots | All 8 positions |
| **After squaring** | 4 roots | 4 distinct positions remain |

The important part is that squaring makes different roots produce the same results. The number of distinct roots is **halved**.

So, in simple words:

$$
\boxed{8 \text{ roots} \longrightarrow 4 \text{ roots}}
$$

This is why the lesson says that squaring 8th roots of unity gives 4th roots of unity.

---

## 4. Why do duplicate roots appear?

This is the most important part to understand.

Let's take a simpler example using ordinary numbers:

$$
3^2 = 9
$$

$$
(-3)^2 = 9
$$

Two different numbers give the same answer when squared. Why? Because multiplying a negative number by itself makes it positive.

The same principle applies to roots of unity. For every root, there is another root that is its negative. When we square them, both give the same result:

$$
a^2 = (-a)^2
$$

Therefore, two different roots produce one identical result. This is why the number of distinct roots becomes half.

> **Remember:** We are not losing information randomly. Squaring causes pairs of roots to produce the same output.

---

## 5. The example with the finite field $\mathbb{F}_{17}$

The RareSkills lesson uses a more practical example from ZK mathematics. It starts with these 8th roots of unity:

$$
\{1, 9, 13, 15, 16, 8, 4, 2\}
$$

These numbers belong to a **finite field** called $\mathbb{F}_{17}$. For now, think of this as a special number system where calculations wrap around modulo 17.

For example:

$$
9^2 = 81
$$

But we calculate the remainder after dividing 81 by 17:

$$
81 = 17 \times 4 + 13
$$

So:

$$
9^2 \equiv 13 \pmod{17}
$$

The symbol $\equiv$ means that the numbers are equivalent under this modulo rule.

Let's square all eight numbers:

| Original number | Square modulo 17 |
|---|---|
| 1 | 1 |
| 9 | 13 |
| 13 | 16 |
| 15 | 4 |
| 16 | 1 |
| 8 | 13 |
| 4 | 16 |
| 2 | 4 |

The results are:

$$
\{1, 13, 16, 4, 1, 13, 16, 4\}
$$

Remove duplicates:

$$
\boxed{\{1, 13, 16, 4\}}
$$

Again, we started with 8 distinct roots and ended with 4 distinct roots.

You don't need to master finite fields right now. Focus on the pattern: **square all the roots, combine duplicate results, and the set becomes half as large.**

---

## 6. Why does k need to be even?

The lesson says that $k$ must be even, because even numbers can be divided into two equal groups.

For example:

- 8 roots → two groups of 4
- 6 roots → two groups of 3
- 10 roots → two groups of 5

Each pair consists of a root and its negative. Squaring both gives the same result.

For an odd number, we cannot divide all the roots into pairs in the same way. That's why this particular halving rule is stated for even $k$.

In the **Number Theoretic Transform (NTT)**, the algorithm commonly works with sizes such as 2, 4, 8, 16, and 32. These are powers of two, so the halving process is especially useful.

---

## 7. The mathematical proof, explained simply

The lesson gives this formula:

$$
(a^2)^{k/2} = a^k
$$

Why is this true? There's a basic exponent rule:

$$
(x^m)^n = x^{m \times n}
$$

So:

$$
(a^2)^{k/2} = a^{2 \times k/2} = a^k
$$

But $a$ is a k-th root of unity. That means:

$$
a^k = 1
$$

Therefore:

$$
\boxed{(a^2)^{k/2} = 1}
$$

This proves that after squaring $a$, the resulting number is a $(k/2)$-th root of unity.

There are two things to prove in the lesson:

1. **The new roots belong to the smaller group:** the formula above proves this.
2. **There are only half as many distinct roots:** because roots occur in pairs that produce identical squares.

Together, these establish the lesson's claim.

---

## 8. Why is this important for ZK and NTT?

The **Number Theoretic Transform (NTT)** is a mathematical technique used to perform polynomial multiplication efficiently. It is similar in spirit to the Fast Fourier Transform (FFT), but it works with finite-field arithmetic.

When NTT works with a set of 8 roots, squaring the roots gives a smaller set of 4 roots. Squaring again gives 2 roots, and then 1.

### The halving pattern

| Step | Number of roots | Description |
|---|---|---|
| Start | 8 roots | Start with 8 |
| Square | 4 roots | Square the roots |
| Square again | 2 roots | Square again |
| Final | 1 root | One final result |

$$
8 \longrightarrow 4 \longrightarrow 2 \longrightarrow 1
$$

This repeated halving is one of the key ideas behind the structure of many FFT and NTT algorithms. They break a larger computation into smaller computations, making the overall process much faster.

---

## The 3 things to remember

- **Root of unity:** A number that becomes 1 when raised to a particular power.
- **Squaring the roots:** Different roots can produce the same square, so half the distinct roots remain when $k$ is even.
- **Why NTT cares:** Repeatedly reducing a larger set into smaller sets helps NTT perform calculations efficiently.

If you remember just one formula from this lesson, remember:

$$
\boxed{\text{Squaring } k\text{-th roots gives } (k/2)\text{-th roots}}
$$

For example, $8 \rightarrow 4$, $16 \rightarrow 8$, and $32 \rightarrow 16$.

That's the core idea behind this RareSkills chapter.
