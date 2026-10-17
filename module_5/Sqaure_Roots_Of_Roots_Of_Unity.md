# Square Roots of Roots of Unity

Let's understand this step by step in very simple words. Since you're learning Module 5 of the RareSkills ZK book and don't have an engineering maths background, I'll explain it from the basics and then connect it to roots of unity and NTT.

---

## 1. First, understand square roots

A **square root** is simply a number that you multiply by itself to get another number.

For example:

- $3^2 = 3 \times 3 = 9$
- So, the square root of $9$ is $3$ or $-3$, because $(-3) \times (-3) = 9$.

There are two square roots because multiplying two negative numbers gives a positive number.

---

## 2. What happens when a number has an exponent?

An **exponent** tells us how many times a number is multiplied by itself.

For example:

$$
2^4 = 2 \times 2 \times 2 \times 2 = 16
$$

Now, what is the square root of $2^4$? We can divide the exponent by 2:

$$
\sqrt{2^4} = 2^{4/2} = 2^2 = 4
$$

The two square roots are $4$ and $-4$, because:

$$
4^2 = 16, \qquad (-4)^2 = 16
$$

> **The easy rule:** When the exponent is even, divide it by 2 to find a square root in exponent form. Remember to include both the positive and negative answers.

For example:

| Number | Square roots |
|---|---|
| $17^2$ | $17^1$ and $-17^1$ |
| $13^8$ | $13^4$ and $-13^4$ |
| $a^{2c}$ | $a^c$ and $-a^c$ |

You don't need to know the actual value of $a$ or $c$. You just need to understand the exponent rule.

---

## 3. Now, what are roots of unity?

This is the important part for your ZK learning.

**Roots of unity** are special numbers that, when raised to a particular power, give $1$.

For example, the 8th roots of unity are numbers that satisfy:

$$
x^8 = 1
$$

We represent these numbers using the Greek letter omega, $\omega$. The eight roots are:

$$
1, \omega, \omega^2, \omega^3, \omega^4, \omega^5, \omega^6, \omega^7
$$

You don't need to calculate all these numbers right now. Think of them as eight special points arranged around a circle.

Imagine the points arranged like positions on a clock. The opposite point on the circle is the negative of the original point.

For 8th roots of unity, we have:

- $\omega^0 = 1$
- $\omega^4 = -1$
- $\omega^5 = -\omega$
- $\omega^6 = -\omega^2$
- $\omega^7 = -\omega^3$

Why? Because moving four positions around the circle takes you to the opposite point.

In general, for an even number $k$ of roots:

$$
\omega^{i + k/2} = -\omega^i
$$

This is just a mathematical way of saying that two points halfway around the circle from each other are opposites.

---

## 4. Which roots of unity have square roots?

Let's use our eight roots again. The key is to look at their exponents.

- **Even exponents:** $0, 2, 4, 6$
- **Odd exponents:** $1, 3, 5, 7$

The even powers are the ones we can express as squares of other powers of $\omega$. For example:

$$
(\omega^1)^2 = \omega^2
$$

$$
(\omega^3)^2 = \omega^6
$$

So, let's find the square roots of the even powers.

### Example 1: Square roots of $1$

$$
\sqrt{\omega^0} = \pm\omega^0
$$

The answers are $1$ and $-1$, which are $\omega^0$ and $\omega^4$.

### Example 2: Square roots of $\omega^2$

$$
\sqrt{\omega^2} = \pm\omega^1
$$

The answers are $\omega$ and $-\omega$, which are $\omega^1$ and $\omega^5$.

### Example 3: Square roots of $\omega^4$

$$
\sqrt{\omega^4} = \pm\omega^2
$$

The answers are $\omega^2$ and $\omega^6$.

### Example 4: Square roots of $\omega^6$

$$
\sqrt{\omega^6} = \pm\omega^3
$$

The answers are $\omega^3$ and $\omega^7$.

### The pattern

Each even power has two square roots, and both roots are among the original eight roots.

For example, $\omega^2$ has square roots $\omega$ and $\omega^5$, because:

$$
(\omega^5)^2 = \omega^{10} = \omega^2
$$

Here, we use the fact that $\omega^8 = 1$, so $\omega^{10} = \omega^2$.

---

## 5. Why does taking square roots double the number of roots?

This is the main concept the chapter wants you to remember.

Start with the eight roots:

$$
\{1, \omega, \omega^2, \omega^3, \omega^4, \omega^5, \omega^6, \omega^7\}
$$

When you square every root, you get only four distinct results:

$$
\{1, \omega^2, \omega^4, \omega^6\}
$$

Why only four? Because squaring causes pairs of opposite roots to become the same number:

$$
(\omega)^2 = (-\omega)^2
$$

The positive and negative versions produce the same result after squaring.

Now reverse the process. Take the square roots of those four results:

| Starting number | Its two square roots |
|---|---|
| $1$ | $\omega^0, \omega^4$ |
| $\omega^2$ | $\omega^1, \omega^5$ |
| $\omega^4$ | $\omega^2, \omega^6$ |
| $\omega^6$ | $\omega^3, \omega^7$ |

Four starting numbers, each with two roots, give you eight roots in total.

### The full cycle

| Step | What happens |
|---|---|
| **8 roots of unity** | Start with eight distinct roots |
| **Square every root** | Opposite pairs merge into the same result |
| **4 distinct roots remain** | These are the 4th roots of unity |
| **Take their square roots** | Each result gives two roots |
| **8 roots again!** | The original set is recovered |

$$
8 \longrightarrow 4 \longrightarrow 8
$$

---

## 6. How is this useful in NTT?

**NTT** stands for **Number Theoretic Transform**. It is a mathematical technique used in cryptography to work efficiently with polynomials, including in many ZK systems.

You can think of NTT as a way to transform polynomial information into a form that makes certain calculations faster. The roots of unity help NTT do this transformation.

The chapter is introducing a useful idea:

- **Squaring** roots reduces the number of distinct roots, from $k$ to $k/2$.
- **Taking square roots** expands the set back from $k/2$ roots to $k$ roots.
- These relationships can be used to reorganize calculations into smaller, more manageable pieces.

This is one of the ideas behind optimizing FFT/NTT algorithms: break a larger calculation into smaller calculations, then combine the results.

You don't need to master the optimization mechanics yet. For now, focus on understanding how squaring merges pairs and square roots recover them.

---

## Quick check

If you square the 8th roots of unity, how many distinct roots remain?

- 8 roots
- 4 roots
- 16 roots

<details>
<summary>Answer</summary>

**4 roots.** Opposite pairs merge when squared, so $8 \rightarrow 4$.

</details>

---

## The one thing to remember

Squaring the $k$-th roots of unity reduces them to $k/2$ distinct roots. Taking the square roots of those $k/2$ roots brings you back to the original $k$ roots.

$$
\boxed{k \text{ roots} \xrightarrow{\text{square}} k/2 \text{ roots} \xrightarrow{\sqrt{\ }} k \text{ roots}}
$$
