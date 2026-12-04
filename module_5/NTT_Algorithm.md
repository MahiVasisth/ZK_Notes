# The NTT Algorithm

Let's understand this RareSkills lesson step by step in very simple words. You don't need a strong maths background for this. We'll focus on what NTT does, why square roots are involved, and how this makes polynomial evaluation faster.

---

## 1. First, what is NTT?

Imagine you have this polynomial:

$$
f(x) = a_0 + a_1x + a_2x^2 + a_3x^3
$$

Here, $a_0, a_1, a_2, a_3$ are **coefficients**. They can be numbers in a finite field.

You want to calculate the value of this polynomial at several different values of $x$. For example:

- $f(1)$
- $f(\omega)$
- $f(\omega^2)$
- $f(\omega^3)$

Here, $\omega$ is a special number called a **primitive fourth root of unity**.

The NTT converts a polynomial from **coefficient form** to **point form**:

| Coefficient form | | Point form |
|---|---|---|
| $f(x) = a_0 + a_1x + a_2x^2 + a_3x^3$ | $\xrightarrow{\text{NTT}}$ | $[f(1), f(\omega), f(\omega^2), f(\omega^3)]$ |

The challenge is that evaluating the polynomial at every point separately takes a lot of work for large polynomials. NTT uses a clever shortcut to do this faster.

---

## 2. What are roots of unity?

A **root of unity** is a number that becomes $1$ when raised to a particular power.

For a fourth root of unity, we want:

$$
x^4 = 1
$$

The four roots are:

$$
1, \quad \omega, \quad -1, \quad -\omega
$$

where $\omega^2 = -1$.

Let's check:

- $1^4 = 1$
- $\omega^4 = 1$
- $(-1)^4 = 1$
- $(-\omega)^4 = 1$

These are the same four roots, written in the order $1, \omega, -1, -\omega$.

For an NTT, we evaluate our polynomial at all these roots.

---

## 3. The main trick: split the polynomial into even and odd powers

Let's use our polynomial:

$$
f(x) = a_0 + a_1x + a_2x^2 + a_3x^3
$$

Instead of treating all four terms separately, group the even powers together and the odd powers together:

$$
f(x) = (a_0 + a_2x^2) + x(a_1 + a_3x^2)
$$

### Why is this useful?

Because every term now contains either $x^2$ or a simple factor of $x$. And for fourth roots of unity, $x^2$ is always either $1$ or $-1$.

| Value of $x$ | $x^2$ |
|---|---|
| $1$ | $1$ |
| $-1$ | $1$ |
| $\omega$ | $-1$ |
| $-\omega$ | $-1$ |

So we don't need to calculate complicated powers over and over. We only need to work with $1$ and $-1$.

This is the central idea behind the fast algorithm.

---

## 4. Why does the lesson substitute $x$ with $x^4$?

This is the part that can feel confusing. After splitting the polynomial, we have:

$$
f(x) = (a_0 + a_2x^2) + x(a_1 + a_3x^2)
$$

Now imagine replacing $x^2$ inside the two grouped expressions with a new variable $y$:

$$
f(x) = (a_0 + a_2y) + x(a_1 + a_3y)
$$

For the NTT method, we construct a related expression by replacing the original powers $x^2$ inside the groups with $x^4$:

$$
g(x) = (a_0 + a_2x^4) + x(a_1 + a_3x^4)
$$

This is a bookkeeping trick: it lets us start from the single point $x = 1$ and expand the possible roots step by step. The expression is not simply the original polynomial evaluated at $x^4$; it is the specially rearranged expression used by the expansion algorithm.

### Why start at $1$?

Because:

$$
1^4 = 1
$$

Starting with $x^4 = 1$, we can gradually discover all the roots whose fourth powers equal $1$.

---

## 5. What is square root expansion?

This is the heart of the lesson. Suppose we know a value $x^4 = 1$. Which numbers can $x$ be?

First, take square roots:

$$
x^2 = 1 \implies x = 1 \text{ or } x = -1
$$

Then take square roots again:

$$
x = 1 \implies \sqrt{1} = \pm 1
$$

$$
x = -1 \implies \sqrt{-1} = \pm\omega
$$

We now have all four roots.

### The expansion levels

| Level | Points |
|---|---|
| **Level 1:** Start with one point | $\{1\}$ |
| **Level 2:** Expand to square roots | $\{1, -1\}$ |
| **Level 3:** Expand again | $\{1, -1, \omega, -\omega\}$ |

For eight roots, we continue expanding until we have all eight roots. The general pattern is:

$$
1 \text{ point} \rightarrow 2 \rightarrow 4 \rightarrow 8
$$

Each level doubles the number of points.

> **Important:** We are not repeatedly calculating every polynomial value from scratch. We use the values already computed at the previous level to help calculate the next level.

---

## 6. How do we calculate the values faster?

Let's define two smaller expressions:

$$
E(x) = a_0 + a_2x^2
$$

$$
O(x) = a_1 + a_3x^2
$$

Then:

$$
f(x) = E(x) + xO(x)
$$

These are called the **even** and **odd** parts of the polynomial.

At $x = 1$:

$$
f(1) = E(1) + O(1)
$$

At $x = -1$:

$$
f(-1) = E(1) - O(1)
$$

Why? Because $E(x)$ and $O(x)$ depend on $x^2$, and both $1^2$ and $(-1)^2$ equal $1$. But the outside factor $x$ changes from $1$ to $-1$.

This gives us a powerful pattern:

$$
\boxed{E + O \quad \text{and} \quad E - O}
$$

One calculation produces two related results. These paired calculations are the basic operations behind the **butterflies** in FFT and NTT algorithms.

### Calculate all four values

Using $\omega^2 = -1$, we get:

$$
\begin{aligned}
f(1) &= a_0 + a_1 + a_2 + a_3 \\
f(-1) &= a_0 - a_1 + a_2 - a_3 \\
f(\omega) &= a_0 + a_1\omega - a_2 - a_3\omega \\
f(-\omega) &= a_0 - a_1\omega - a_2 + a_3\omega
\end{aligned}
$$

These are exactly the same values we would obtain by evaluating the polynomial at each root individually.

The difference is that the NTT organizes the work so that intermediate calculations can be reused.

---

## 7. What changes when we have eight roots?

Now consider a larger polynomial:

$$
f(x) = a_0 + a_1x + \cdots + a_7x^7
$$

There are eight coefficients, so we evaluate at eight roots:

$$
1, \omega, \omega^2, \ldots, \omega^7
$$

where $\omega^8 = 1$.

We split the polynomial into even and odd powers:

$$
f(x) = E(x^2) + xO(x^2)
$$

where

$$
E(x^2) = a_0 + a_2x^2 + a_4x^4 + a_6x^6
$$

and

$$
O(x^2) = a_1 + a_3x^2 + a_5x^4 + a_7x^6
$$

Both smaller polynomials have only four terms. Instead of solving one large problem, we break it into smaller problems.

### 8-point NTT

```
            8-point NTT
     (evaluate 8 polynomial values)
            /            \
      Even part        Odd part
      (4 terms)        (4 terms)
```

The smaller problems are evaluated using the same idea recursively, with paired additions and subtractions.

The same splitting process repeats until the expressions are small enough to evaluate easily.

For eight roots, the tree has three expansion levels because:

$$
8 = 2^3
$$

For 16 roots, there are four levels. For 32 roots, there are five.

In general, for $n = 2^m$, the number of levels is:

$$
m = \log_2(n)
$$

---

## 8. Why is NTT faster? What does $O(n \log n)$ mean?

There are two ways to evaluate a polynomial at $n$ points.

| Method | Work required |
|---|---|
| Evaluate every point separately | About $O(n^2)$ for a degree-$(n-1)$ polynomial |
| Use NTT | $O(n \log n)$ |

In a straightforward approach, evaluating a polynomial with eight coefficients at eight points takes roughly $8 \times 8 = 64$ coefficient-term operations.

NTT avoids much of this repeated work by reusing intermediate results. For $n = 8$, it has three levels of computation, with work proportional to eight at each level:

$$
8 \times \log_2(8) = 8 \times 3 = 24
$$

This is an illustration of the scaling, not an exact count of every arithmetic operation.

For large polynomials, the savings become much more significant.

---

## 9. How does this connect to the Vandermonde matrix?

You previously studied Vandermonde matrices. This is where the concepts come together.

A **Vandermonde matrix** lets us calculate all polynomial evaluations using one matrix multiplication. For four roots, it looks like this:

$$
\begin{bmatrix}
f(1) \\
f(\omega) \\
f(-1) \\
f(-\omega)
\end{bmatrix}
=
\begin{bmatrix}
1 & 1 & 1 & 1 \\
1 & \omega & \omega^2 & \omega^3 \\
1 & -1 & 1 & -1 \\
1 & -\omega & -1 & \omega
\end{bmatrix}
\begin{bmatrix}
a_0 \\ a_1 \\ a_2 \\ a_3
\end{bmatrix}
$$

The matrix gives us the correct answers, but multiplying a large matrix directly is expensive.

NTT computes the same matrix-vector product using a sequence of smaller, structured calculations. The square-root expansion is one way to understand how those calculations are organized.

---

## 10. What does the Image Preservation Theorem have to do with this?

The theorem explains why the square-root expansion is valid.

Think of a multivalued function as one input being associated with several possible outputs. For example, the equation

$$
x^2 = 1
$$

has two solutions:

$$
x = 1 \quad \text{or} \quad x = -1
$$

If we start from a point and expand it into its square roots, we are exploring all the possible branches of the equation.

The image preservation idea tells us that this expansion can preserve the set of polynomial values we're trying to compute, provided we use the corresponding transformed expressions correctly.

In plain English:

1. Start with a simple point.
2. Expand it into its possible roots.
3. Reuse previous calculations to obtain the polynomial values at those roots.
4. Continue until every required root has been covered.

The final values match direct evaluation.

---

## The five things to remember

1. **NTT evaluates a polynomial at roots of unity.** It converts the polynomial from coefficient form into point form.
2. **Split even and odd powers.** This turns one large calculation into smaller ones.
3. **Expand roots step by step.** The number of points doubles at each level: $1 \to 2 \to 4 \to 8$.
4. **Reuse previous calculations.** Paired additions and subtractions avoid repeating the same work.
5. **The result is $O(n \log n)$.** This is much faster than the straightforward $O(n^2)$ approach for large inputs.

> **The simplest mental model:** NTT is like a divide-and-conquer algorithm. Rather than calculating every polynomial value independently, it splits the problem, calculates smaller pieces, and reuses those results to efficiently produce all the values.
 