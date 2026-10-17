# Roots of Unity Raised to the Power k/2 Equal 1 or −1

Let's understand this step by step in very simple words, assuming you don't have an engineering maths background. This is from RareSkills, Module 5: Number Theoretic Transform (NTT).

---

## 1. First, what is this chapter trying to teach us?

The main idea is surprisingly simple:

> When we raise certain roots of unity to a particular power, the answer is always either $1$ or $-1$. We can predict the answer without doing the actual calculation.

This helps us evaluate polynomials faster, which is useful in NTT. Let's understand why.

---

## 2. What is a root of unity?

You don't need to worry about the complicated name. Think of a **root of unity** as a special number that returns to $1$ when raised to a particular power.

For example, let $\omega$ be a **primitive 8th root of unity**. This means:

$$
\omega^8 = 1
$$

The powers of $\omega$ give us eight roots of unity:

$$
1, \omega, \omega^2, \omega^3, \ldots, \omega^7
$$

Each one is a different number, but raising any of them to the 8th power gives $1$.

For this chapter, you don't need to calculate the actual values of these numbers. We only need to understand their powers.

---

## 3. What happens when we raise them to the 4th power?

Our example has $k = 8$. The chapter tells us to raise every root to the power $k/2$. So:

$$
\frac{k}{2} = \frac{8}{2} = 4
$$

We need to calculate:

$$
1^4, \omega^4, (\omega^2)^4, \ldots, (\omega^7)^4
$$

### The pattern for 8th roots of unity

| Index (exponent on $\omega$) | Roots | Result after raising to the 4th power |
|---|---|---|
| **Even** | $1, \omega^2, \omega^4, \omega^6$ | $+1$ |
| **Odd** | $\omega, \omega^3, \omega^5, \omega^7$ | $-1$ |

The index is the exponent on $\omega$. Even exponents give $+1$; odd exponents give $-1$ after raising the root to the 4th power.

### Why does this happen?

Let's calculate a few examples.

**Example 1: Even exponent**

$$
(\omega^2)^4 = \omega^8 = 1
$$

We multiplied the exponents: $2 \times 4 = 8$. And we know $\omega^8 = 1$.

**Example 2: Odd exponent**

$$
(\omega)^4 = \omega^4 = -1
$$

For a primitive 8th root of unity, $\omega^4 = -1$.

**Example 3: Another odd exponent**

$$
(\omega^3)^4 = \omega^{12}
$$

Since $\omega^8 = 1$, we can simplify:

$$
\omega^{12} = \omega^8 \cdot \omega^4 = 1 \cdot (-1) = -1
$$

So we get the same pattern: even indices give $1$, and odd indices give $-1$.

---

## 4. But why is $\omega^4 = -1$?

This is an important part of the explanation. We already know:

$$
\omega^8 = 1
$$

Now remember the basic rule for exponents:

$$
\omega^8 = (\omega^4)^2
$$

Therefore:

$$
(\omega^4)^2 = 1
$$

Which numbers become $1$ when squared? Both $1$ and $-1$.

For a primitive 8th root of unity, $\omega^4$ is specifically $-1$, not $1$. If it were $1$, $\omega$ would have a smaller period and would not be primitive.

So we have:

$$
\boxed{\omega^4 = -1}
$$

This one fact explains the entire pattern.

---

## 5. Why is the general rule true?

Now let's replace $8$ with any even number $k$.

Suppose the root we choose is $\omega^s$, where $s$ is its index. We want to calculate:

$$
(\omega^s)^{k/2}
$$

Using the exponent rule, we can rewrite this as:

$$
(\omega^{k/2})^s
$$

We know that:

$$
\omega^{k/2} = -1
$$

Therefore:

$$
(\omega^s)^{k/2} = (-1)^s
$$

Now the answer depends only on whether $s$ is even or odd:

- If $s$ is **even**, $(-1)^s = 1$.
- If $s$ is **odd**, $(-1)^s = -1$.

That's the entire proof!

---

## 6. What does this have to do with polynomials?

Now let's connect this to the practical use of the idea. Suppose we have this polynomial:

$$
f(x) = x^4
$$

We want to evaluate it at all eight roots of unity:

$$
1, \omega, \omega^2, \ldots, \omega^7
$$

Normally, we might calculate $x^4$ separately for every input. But we already know the answer from the index!

| Input | $f(x) = x^4$ |
|---|---|
| $1 = \omega^0$ | $1$ |
| $\omega^1$ | $-1$ |
| $\omega^2$ | $1$ |
| $\omega^3$ | $-1$ |
| $\omega^4$ | $1$ |
| $\omega^5$ | $-1$ |
| $\omega^6$ | $1$ |
| $\omega^7$ | $-1$ |

The result is simply:

$$
\boxed{[1, -1, 1, -1, 1, -1, 1, -1]}
$$

We don't have to perform eight exponentiation calculations. We just check whether each index is even or odd. That's the shortcut.

---

## 7. What if the polynomial is more complicated?

Suppose we have:

$$
f(x) = a_0 + a_1x + a_2x^2 + \cdots + a_7x^7
$$

One term is $a_4x^4$. We know exactly how $x^4$ behaves at the eight roots of unity.

The author groups the polynomial like this:

$$
\begin{aligned}
f(x) = {} & (a_0 + a_4x^4) \\
& + x(a_1 + a_5x^4) \\
& + x^2(a_2 + a_6x^4) \\
& + x^3(a_3 + a_7x^4)
\end{aligned}
$$

### Why group the terms this way?

Notice that each group contains $x^4$, either directly or after factoring it out. For example:

$$
a_1x + a_5x^5 = x(a_1 + a_5x^4)
$$

Since we already know $x^4$ is either $1$ or $-1$, we can simplify the expressions inside the parentheses efficiently.

This is one step toward a faster polynomial evaluation algorithm.

---

## 8. How does this connect to NTT?

**NTT** stands for **Number Theoretic Transform**. You can think of it as a method for evaluating and transforming polynomial coefficients efficiently using roots of unity in a finite field.

The chapter introduces a useful optimization:

| Step | Idea |
|---|---|
| **1. Choose roots of unity** | Use roots whose powers follow predictable patterns. |
| **2. Spot the halfway power** | For $k = 8$, the halfway power is $x^4$. |
| **3. Replace calculations with a pattern** | At the roots of unity, $x^4$ is determined by the index parity: even means $1$, odd means $-1$. |
| **4. Build faster algorithms** | Later NTT steps exploit similar patterns to reduce the number of operations needed. |

> **Note:** In cryptographic NTTs, these calculations take place in a finite field, so $1$ and $-1$ are interpreted as field elements. The same principle applies.

---

## Test your understanding

Suppose we use 8th roots of unity and calculate $(\omega^5)^4$. What will the answer be?

- $1$, because 4 is even
- $-1$, because the root's index 5 is odd
- $0$, because the exponents are different

<details>
<summary>Answer</summary>

**$-1$**, because the root's index $5$ is odd: $(\omega^5)^4 = (-1)^5 = -1$.

</details>

---

## The one thing to remember

For an even $k$, raising the root $\omega^s$ to the power $k/2$ gives $1$ when $s$ is even and $-1$ when $s$ is odd. NTT takes advantage of this predictable pattern to avoid unnecessary calculations.

$$
\boxed{(\omega^s)^{k/2} = (-1)^s}
$$
