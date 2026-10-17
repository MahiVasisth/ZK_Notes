# Evaluating Multivalued Functions by Square Root Expansion

Let's understand this step by step, without assuming you have a strong mathematics background.

The main idea of this chapter is:

> Instead of calculating a polynomial at every root of unity separately, we can organize the calculations into a tree and reuse the results. This saves a lot of computation and leads us toward the NTT algorithm.

---

## 1. First, what are we trying to calculate?

Suppose we have this polynomial:

$$
f(x) = x^2
$$

We want to calculate its value at all eight 8th roots of unity:

$$
1, \omega, \omega^2, \omega^3, \ldots, \omega^7
$$

Here, $\omega$ is a **primitive 8th root of unity**, meaning:

$$
\omega^8 = 1
$$

You don't need to worry about what $\omega$ looks like. Just remember that raising it to different powers gives us eight special values.

Normally, we would calculate:

- $f(1) = 1^2 = 1$
- $f(\omega) = \omega^2$
- $f(\omega^2) = \omega^4$
- And so on, until $f(\omega^7)$.

That works, but we might repeat a lot of work.

**Square root expansion** is a way to reuse calculations instead of starting from scratch for every value.

---

## 2. What does "square root expansion" mean?

Remember this basic rule. If

$$
y^2 = 1
$$

then

$$
y = 1 \quad \text{or} \quad y = -1
$$

So the square root of 1 has two possible answers: $+1$ and $-1$.

In this chapter, we repeatedly use that idea to discover the roots of unity.

### Think of it as a tree

```
              1                 ← start
           /     \
          1       -1            ← take the square roots
        /   \    /    \
       1    -1  ω²    -ω²       ← expand each branch again
```

Each branch splits into two possible roots. Every time we expand a square root, we get two possible values.

For 8th roots of unity, the process goes like this:

1. Start with $1$.
2. Find its square roots: $1, -1$.
3. Expand those roots further to obtain 4th roots of unity.
4. Expand again to obtain 8th roots of unity.

The final branches give us all eight roots.

> **Note:** These are mathematical roots, not necessarily ordinary real numbers. In general, they can be complex numbers; in NTT, we use corresponding roots inside a finite field.

---

## 3. Why does this help when evaluating $f(x) = x^2$?

Here's the clever part. We want to evaluate $x^2$ on the 8th roots of unity. But we already know:

$$
x^8 = 1
$$

Squaring a root makes its exponent double. So if we evaluate $x^2$, we can use the fact that:

$$
x^8 = 1 \implies (x^2)^4 = 1
$$

In other words, the value of $x^2$ is always a 4th root of unity, even though the original $x$ can be any of the 8th roots.

For example:

$$
f(\omega) = \omega^2
$$

$$
f(\omega^5) = \omega^{10} = \omega^2
$$

Both inputs give the same output! Why? Because $\omega^8 = 1$, so $\omega^{10} = \omega^2$.

This means we don't need to treat every input as a completely separate calculation. Several inputs produce the same outputs.

---

## 4. What about $f(x) = x^4$?

This is even easier. Because $x^8 = 1$,

$$
(x^4)^2 = 1
$$

Therefore, $x^4$ can only be $1$ or $-1$ when $x$ is an 8th root of unity.

- If $x$ is an **even** power of $\omega$, then $x^4 = 1$.
- If $x$ is an **odd** power of $\omega$, then $x^4 = -1$.

For example:

$$
(\omega^2)^4 = \omega^8 = 1
$$

But:

$$
(\omega)^4 = \omega^4 = -1
$$

This is why the chapter says that higher powers of $x$ are often easier to evaluate: raising a root to a higher power can reduce the number of possible results.

---

## 5. The interesting example: $f(x) = ax + bx^5$

Now suppose we have:

$$
f(x) = ax + bx^5
$$

Here, $a$ and $b$ are just coefficients — some fixed numbers.

The straightforward approach calculates the polynomial at all eight roots individually. That means repeatedly doing multiplications and additions.

But look at the expression carefully. We can factor out $x$:

$$
f(x) = x(a + bx^4)
$$

This small change makes the expression easier to work with! Why? Because $x^4$ is either $1$ or $-1$ for an 8th root of unity.

So the expression inside the brackets,

$$
a + bx^4
$$

has only two possible forms:

| When | $a + bx^4$ becomes |
|---|---|
| $x^4 = 1$ | $a + b$ |
| $x^4 = -1$ | $a - b$ |

Instead of repeatedly computing $ax + bx^5$, we can reuse these simpler results.

For instance, when $x = 1$:

$$
f(1) = 1(a + b) = a + b
$$

When $x = \omega$:

$$
f(\omega) = \omega(a - b)
$$

We have transformed a more complicated expression into a simpler expression that can share intermediate results.

> **The central trick:** rearrange the polynomial so that we can reuse calculations.

---

## 6. What are "easy terms" and "hard terms"?

The chapter uses these names to describe how much work a term needs during square root expansion.

| Term type | Example | Why |
|---|---|---|
| **Easy term** | $x^4$ | When evaluating on 8th roots, $x^4$ is only $1$ or $-1$. We can determine its value quickly and copy the result down the rest of the tree. |
| **Hard term** | $x$ | The original $x$ can be any of the eight roots. We need to keep expanding the square-root branches to distinguish all the possibilities. |

So when rewriting a polynomial, we want to create as many easy terms as possible and minimize the amount of work spent on hard terms.

That is why the chapter rearranges a general polynomial into groups involving powers such as $x^4$.

---

## 7. How does this connect to NTT?

This is the most important connection to remember.

**NTT** stands for **Number Theoretic Transform**. It evaluates a polynomial at carefully chosen roots of unity, using arithmetic in a finite field.

A naive method evaluates the polynomial separately at every root. NTT makes this much faster by organizing the computation into smaller pieces and reusing intermediate results.

Square root expansion gives us a way to understand that process:

| Step | Idea |
|---|---|
| **1. Start with a polynomial** | For example, $f(x) = a + bx + cx^2 + dx^3$ |
| **2. Rearrange and factor it** | Group terms to reuse calculations |
| **3. Expand the roots systematically** | Compute smaller pieces at each stage |
| **4. Obtain all polynomial evaluations** | With fewer repeated operations |

This is the intuition behind the **Fast Fourier Transform (FFT)** and its finite-field counterpart, NTT. The next chapter develops this idea into the actual NTT algorithm.

---

## 8. Quick practice: the exercise at the end

The chapter asks you to factor:

$$
f(x) = a_0 + a_1x + a_2x^2 + a_3x^3
$$

We want to evaluate it on the 4th roots of unity, where $x^2$ is the easy term.

Group the even and odd powers:

$$
f(x) = (a_0 + a_2x^2) + (a_1x + a_3x^3)
$$

Now factor out $x$ from the second group:

$$
\boxed{f(x) = (a_0 + a_2x^2) + x(a_1 + a_3x^2)}
$$

That's the desired form! We have two expressions involving $x^2$ and only one standalone $x$.

Because $x^2$ is $1$ or $-1$ on the 4th roots of unity, we can calculate the simpler expressions first and reuse them.

---

## The five things to remember

1. **Square root expansion:** repeatedly split a value into its two square roots to generate the roots of unity.
2. **Reuse:** different inputs can produce the same intermediate values.
3. **Factorization:** rearranging a polynomial can make its evaluation much cheaper.
4. **Easy vs. hard terms:** higher powers such as $x^{k/2}$ are easier to evaluate on $k$-th roots than $x$ itself.
5. **NTT connection:** the whole technique helps us compute polynomial evaluations efficiently rather than repeating the same work.

You don't need to memorize all eight roots or every branch of the tree yet. Focus on understanding why factoring a polynomial lets us reuse computations. That is the key idea you will use in the next chapter.
