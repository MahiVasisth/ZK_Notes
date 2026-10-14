# Vandermonde Matrices

Let's understand Vandermonde matrices from the beginning, in simple words, without assuming you have an engineering mathematics background.

Since you're learning Module 5 of the RareSkills ZK Book, this also explains how Vandermonde matrices connect to the Number Theoretic Transform (NTT), which is important in zero-knowledge proofs.

---

## 1. What problem are we trying to solve?

Imagine you have a polynomial:

$$
f(x) = 2 + 3x + 4x^2 + 5x^3
$$

Don't worry about the word *polynomial*. It's just a mathematical expression containing numbers, variables, and powers.

Here:

- $2$ is the constant term.
- $3$ is the coefficient of $x$.
- $4$ is the coefficient of $x^2$.
- $5$ is the coefficient of $x^3$.

The coefficients are simply:

$$
\mathbf{a} =
\begin{bmatrix}
2 \\ 3 \\ 4 \\ 5
\end{bmatrix}
$$

Now suppose you want to calculate the value of this polynomial at several different points. For example, calculate:

$$
f(1), \quad f(2), \quad f(3), \quad f(4)
$$

You could substitute each number into the polynomial one by one. But what if you have thousands of points?

A Vandermonde matrix gives us a systematic way to calculate all these values using **one matrix multiplication**. That's the main idea!

---

## 2. What is a matrix?

### A quick refresher

A matrix is simply a rectangular arrangement of numbers in rows and columns. For example:

$$
\begin{bmatrix}
1 & 2 \\
3 & 4
\end{bmatrix}
$$

This matrix has two rows and two columns.

You can think of it as a table of numbers. In mathematics and programming, matrices are useful for organizing calculations and performing many operations together.

---

## 3. Understanding polynomial evaluation

Let's use our example:

$$
f(x) = 2 + 3x + 4x^2 + 5x^3
$$

Suppose we want to evaluate it at $x = 2$. Substitute $2$ wherever we see $x$:

$$
f(2) = 2 + 3(2) + 4(2^2) + 5(2^3)
$$

Calculate each term:

- $2 = 2$
- $3(2) = 6$
- $4(2^2) = 16$
- $5(2^3) = 40$

Add them together:

$$
f(2) = 2 + 6 + 16 + 40 = 64
$$

So the answer is $64$.

We can do this for any other point, too. But there is a clever way to organize the calculation.

---

## 4. How does a Vandermonde matrix work?

The key trick is to **organize the powers of each input value into a row**.

Our polynomial has four coefficients:

$$
a_0 = 2, \quad a_1 = 3, \quad a_2 = 4, \quad a_3 = 5
$$

Therefore, we need the powers:

$$
1, \quad x, \quad x^2, \quad x^3
$$

Notice that $1$ is included because $x^0 = 1$.

For $x = 2$, the powers are:

$$
[1,\ 2,\ 4,\ 8]
$$

Now multiply each power by its corresponding coefficient:

$$
\begin{aligned}
f(2) &= 1(2) + 2(3) + 4(4) + 8(5) \\
     &= 2 + 6 + 16 + 40 \\
     &= 64
\end{aligned}
$$

We can represent that calculation as a matrix multiplication:

$$
\begin{bmatrix}
1 & 2 & 4 & 8
\end{bmatrix}
\begin{bmatrix}
2 \\ 3 \\ 4 \\ 5
\end{bmatrix}
=
\begin{bmatrix}
64
\end{bmatrix}
$$

The first matrix contains the powers of $x$, and the second contains the polynomial coefficients.

This is the foundation of the Vandermonde matrix.

---

## 5. What if we want to evaluate at four points?

Now let's evaluate the same polynomial at $x = 0, 1, 2, 3$. We build one row for each point by writing down its powers:

| Point   | Row of powers $[1,\ x,\ x^2,\ x^3]$ |
|---------|-------------------------------------|
| $x = 0$ | $[1,\ 0,\ 0,\ 0]$                   |
| $x = 1$ | $[1,\ 1,\ 1,\ 1]$                   |
| $x = 2$ | $[1,\ 2,\ 4,\ 8]$                   |
| $x = 3$ | $[1,\ 3,\ 9,\ 27]$                  |

Put all four rows together:

$$
\mathbf{V} =
\begin{bmatrix}
1 & 0 & 0 & 0 \\
1 & 1 & 1 & 1 \\
1 & 2 & 4 & 8 \\
1 & 3 & 9 & 27
\end{bmatrix}
$$

This is our **Vandermonde matrix**.

Multiply it by the coefficient vector:

$$
\mathbf{a} =
\begin{bmatrix}
2 \\ 3 \\ 4 \\ 5
\end{bmatrix}
$$

The result is:

$$
\mathbf{p} = \mathbf{V}\mathbf{a} =
\begin{bmatrix}
2 \\ 14 \\ 64 \\ 188
\end{bmatrix}
$$

That means:

| Input $x$ | Polynomial value $f(x)$ |
|:---------:|:-----------------------:|
| 0         | 2                       |
| 1         | 14                      |
| 2         | 64                      |
| 3         | 188                     |

One matrix multiplication gives us all four polynomial values.

Remember this relationship:

- $\mathbf{a}$ = the coefficients of the polynomial.
- $\mathbf{V}$ = the Vandermonde matrix, built from the chosen points.
- $\mathbf{p}$ = the values of the polynomial at those points.

The formula is:

$$
\boxed{\mathbf{p} = \mathbf{V}\mathbf{a}}
$$

---

## 6. Why does RareSkills use roots of unity instead of ordinary points?

This is where the article connects to the previous lessons.

So far, we used ordinary points such as $0, 1, 2, 3$. However, in NTT, we often use special points called **roots of unity**.

For a 4-point example, these points are:

$$
1, \quad \omega, \quad \omega^2, \quad \omega^3
$$

Here, $\omega$ is a *primitive fourth root of unity*. Recall the important properties:

$$
\omega^2 = -1, \qquad \omega^3 = -\omega, \qquad \omega^4 = 1
$$

These relationships allow us to simplify the Vandermonde matrix.

Substitute the four roots of unity into the matrix:

$$
\mathbf{V} =
\begin{bmatrix}
1 & 1 & 1 & 1 \\
1 & \omega & \omega^2 & \omega^3 \\
1 & \omega^2 & \omega^4 & \omega^6 \\
1 & \omega^3 & \omega^6 & \omega^9
\end{bmatrix}
$$

Using the properties above, we get:

$$
\boxed{
\mathbf{V} =
\begin{bmatrix}
1 & 1 & 1 & 1 \\
1 & \omega & -1 & -\omega \\
1 & -1 & 1 & -1 \\
1 & -\omega & -1 & \omega
\end{bmatrix}
}
$$

Notice how the powers simplify into a repeating pattern of $1$, $-1$, $\omega$, and $-\omega$.

This special structure is one reason roots of unity are useful in NTT.

---

## 7. What does the example with $\mathbb{F}_{17}$ mean?

RareSkills uses a finite field with 17 elements, written as $\mathbb{F}_{17}$.

This means we perform arithmetic **modulo 17**. After calculations, we reduce the result to its remainder modulo 17. For example:

$$
18 \bmod 17 = 1
$$

And:

$$
16 \equiv -1 \pmod{17}
$$

So in this field, the number $16$ plays the role of $-1$.

The article chooses:

$$
\omega = 13
$$

Let's verify the important properties:

$$
13^2 = 169 \equiv 16 \equiv -1 \pmod{17}
$$

Therefore:

$$
13^4 \equiv (-1)^2 = 1 \pmod{17}
$$

This confirms that $13$ is a fourth root of unity. Because its order is exactly four, it is a **primitive** fourth root of unity.

Replacing $\omega$ with $13$ gives the numerical matrix:

$$
\mathbf{V} =
\begin{bmatrix}
1 & 1 & 1 & 1 \\
1 & 13 & 16 & 4 \\
1 & 16 & 1 & 16 \\
1 & 4 & 16 & 13
\end{bmatrix}
$$

All entries are interpreted modulo $17$.

> **Key point:** The same matrix method works in finite fields, not just with ordinary real numbers.

---

## 8. How is this connected to NTT and ZK proofs?

This is the part worth remembering for ZK learning.

1. **Polynomial coefficients** — Start with the numbers that define a polynomial.
2. **Vandermonde matrix** — Organizes polynomial evaluation at selected points into a matrix operation.
3. **Roots of unity** — Special evaluation points create useful mathematical structure.
4. **NTT** — Computes the same kind of transformation efficiently, using a fast algorithm instead of naive matrix multiplication.

### Why does efficiency matter?

A direct multiplication by a $k \times k$ Vandermonde matrix generally takes about $k^2$ operations. For suitable sizes and roots of unity, NTT can perform the equivalent transformation in about $k \log_2 k$ operations.

That is a major improvement when working with large polynomials.

In ZK systems, polynomials are used to represent and check computations. Efficient polynomial operations help proof systems perform those checks faster.

> **Important distinction:** A Vandermonde matrix explains the mathematical transformation; NTT is a fast way to compute a particular structured version of that transformation.

---

## 9. Test your understanding

**Question:** If a polynomial has four coefficients and we evaluate it at four distinct points, what size will its Vandermonde matrix be?

- A. $1 \times 4$
- B. $2 \times 4$
- C. $4 \times 4$
- D. $4 \times 1$

---

## The five things to remember

1. A polynomial has coefficients, such as $2, 3, 4, 5$.
2. Evaluating a polynomial means substituting an input value and calculating its output.
3. A Vandermonde matrix arranges the powers of selected input points into rows.
4. Multiplying that matrix by the coefficient vector gives all the polynomial values at those points.
5. In NTT, roots of unity give the matrix a special structure that enables faster computation.

You don't need to memorize every matrix entry yet. First, make sure you understand why each row contains the powers $1, x, x^2, x^3$. Once that makes sense, the rest of the article becomes much easier.
