# Image Preservation Theorem for Multivalued Functions

Let's understand this RareSkills chapter in very simple words, step by step. You don't need a strong math background for this. We'll connect everything to NTT (Number Theoretic Transform) and understand why this theorem matters.

---

## 1. First, what is this chapter trying to explain?

Imagine you have a polynomial:

$$
f(x) = ax + b
$$

You want to evaluate it at 8 different values of $x$. That means calculating:

$$
f(1), f(\omega), f(\omega^2), \ldots, f(\omega^7)
$$

Here, $\omega$ is a special number called a **primitive 8th root of unity**.

Doing this one by one works, but it can be computationally expensive for large polynomials.

> **The big idea of this chapter:** We can represent the same set of results in different ways, using fewer input points and a function that produces multiple possible outputs.

That idea is called the **Image Preservation Theorem for Multivalued Functions**. Let's break it down.

---

## 2. What are roots of unity?

A **$k$-th root of unity** is a number that becomes 1 when raised to the power $k$.

For example, the 4th roots of unity are numbers satisfying:

$$
x^4 = 1
$$

They are:

$$
\{1, \omega, \omega^2, \omega^3\}
$$

For the 8th roots of unity, there are 8 values:

$$
\{1, \omega, \omega^2, \ldots, \omega^7\}
$$

You don't need to calculate every value right now. Just remember:

- 4th roots of unity = 4 special values.
- 8th roots of unity = 8 special values.
- $k$-th roots of unity = $k$ special values.

These values are what NTT uses to evaluate polynomials efficiently.

---

## 3. What does "image" mean?

In this chapter, **image** simply means the set of outputs you get when you evaluate a function on a set of inputs.

For example, suppose:

$$
f(x) = 2x
$$

And our inputs are:

$$
\{1, 2, 3\}
$$

We calculate:

| Input $x$ | Output $f(x) = 2x$ |
|---|---|
| 1 | 2 |
| 2 | 4 |
| 3 | 6 |

So the image is:

$$
\boxed{\{2, 4, 6\}}
$$

Think of it like a program: give it inputs, run the calculations, and collect the outputs.

---

## 4. What is a multivalued function?

A normal function returns **one output** for each input. For example:

$$
f(x) = x^2
$$

If $x = 3$, the answer is 9.

But a **multivalued function** can return several possible outputs for one input. For example, consider taking the square root of 1:

$$
\sqrt{1} = \{1, -1\}
$$

Both $1$ and $-1$ are valid because:

$$
1^2 = 1, \qquad (-1)^2 = 1
$$

So instead of treating the square root as one answer, we collect both answers.

> **The important idea:** one input can represent a whole set of possible outputs.

In this chapter, multivalued functions let us represent the same outputs using a smaller set of inputs.

---

## 5. The key idea: replacing $x$ with $x^r$

This is the heart of the theorem. Suppose we have:

$$
f(x) = ax + b
$$

We want to evaluate this polynomial at the 4th roots of unity:

$$
\{1, \omega, \omega^2, \omega^3\}
$$

That gives us four outputs:

$$
\{a + b,\ a\omega + b,\ a\omega^2 + b,\ a\omega^3 + b\}
$$

Now, instead of evaluating the function at all four roots separately, we can represent those same outputs using a multivalued function evaluated at fewer inputs.

### The same outputs, two different approaches

| | Approach A: Evaluate at four roots | Approach B: Use a multivalued function |
|---|---|---|
| **Function** | $f(x) = ax + b$ | $g(x) = ax + b$ |
| **Inputs** | $1, \omega, \omega^2, \omega^3$ | $1, -1$, with each input representing multiple roots |
| **Outputs** | Four inputs produce four outputs | The combined outputs are the same four outputs as Approach A |

Both approaches give the **same image** (same output set).

### Why does this work?

Because the roots can be grouped into smaller sets. For the 4th roots of unity, the roots can be grouped into pairs:

- $1$ and $-1$
- $\omega$ and $-\omega$

These pairs account for all four roots. The multivalued function handles the roots represented by each input, so we don't lose any outputs.

---

## 6. A concrete example from RareSkills

Let's use the simpler function:

$$
f(x) = x
$$

Suppose we evaluate it on the 4th roots of unity. The image is:

$$
\{1, \omega, \omega^2, \omega^3\}
$$

Now we can represent the same set by evaluating a multivalued function on just $\{1, -1\}$.

- For input $1$, the multivalued function represents $\{1, \omega^2\}$.
- For input $-1$, it represents $\{\omega, \omega^3\}$.

Combining them:

$$
\{1, \omega^2\} \cup \{\omega, \omega^3\}
$$

We get:

$$
\boxed{\{1, \omega, \omega^2, \omega^3\}}
$$

The image is unchanged!

> **Important:** We have not thrown away two roots. We have simply changed how we represent and calculate the same set.

---

## 7. What does the theorem actually say?

Let's translate the formal theorem into ordinary English. The theorem says:

> If you start with a polynomial evaluated on all $k$-th roots of unity, you can replace each $x$ in the polynomial with $x^r$ and evaluate the resulting multivalued function on a smaller set of roots. The combined set of outputs stays the same.

Here is what the different symbols mean:

| Symbol | Simple meaning |
|---|---|
| $k$ | Number of roots you start with |
| $r$ | How much you shrink the input set |
| $f(x)$ | Your original polynomial |
| $g(x)$ | The new, multivalued representation |
| Image | The complete set of outputs |

For example, if $k = 8$:

- Start with 8th roots of unity.
- Shrink the input set to 4th roots.
- Then to 2nd roots.
- Eventually, you can reach just $\{1\}$.

Each stage preserves the complete image when the function is represented correctly.

$$
8 \longrightarrow 4 \longrightarrow 2 \longrightarrow 1
$$

---

## 8. Why does the chapter discuss square roots?

The chapter just before this one discussed how roots of unity can be generated recursively through square roots.

For example, starting with 1, you can find the square roots, then the square roots of those values, and continue until you obtain all the required roots. This creates a **binary tree**:

```
          1            ← start
        /   \
       1     -1        ← square roots of 1
      / \   /  \
     ...  ...  ...     ← take square roots again to generate more roots
```

For $k$ roots, where $k$ is a power of 2, the tree has $\log_2(k)$ levels of square-root expansion.

| $k$ | Levels |
|---|---|
| 8 | 3 |
| 16 | 4 |
| 1024 | 10 |

This is useful because repeatedly halving the problem creates a natural recursive structure for an efficient algorithm.

---

## 9. How does this connect to NTT?

This is the most important connection for your ZK learning.

NTT evaluates a polynomial at many roots of unity, but it does so efficiently by breaking a large computation into smaller computations.

The theorem gives us the mathematical justification for changing the representation without losing any results. The next step is to calculate these multivalued functions efficiently.

### The NTT idea, step by step

| Step | Idea |
|---|---|
| **1. Start with a polynomial** | You need its values at many roots of unity. |
| **2. Split the computation** | Group roots and create smaller subproblems using powers of $x$. |
| **3. Preserve all outputs** | The theorem guarantees that the combined set of results remains unchanged. |
| **4. Avoid redundant work** | The next chapter explains how to calculate these smaller subproblems efficiently, leading to the fast NTT algorithm. |

The standard NTT runs in $O(n \log n)$ time, compared with the $O(n^2)$ time needed by straightforward evaluation of a degree-$(n-1)$ polynomial at $n$ points.

> **Note:** The theorem alone does not produce that speedup. It gives us the representation that enables the recursive computation to be organized efficiently.

---

## The one thing to remember

If you remember just one idea from this chapter, remember this:

> We can shrink the set of inputs without losing any outputs, provided we change how the function represents those outputs.

That is the **Image Preservation Theorem**.

And in NTT, this is useful because it lets us reorganize polynomial evaluation into smaller pieces, which can avoid repeating calculations.

Think of it like splitting one big task into smaller tasks without losing any of the answers you need.
