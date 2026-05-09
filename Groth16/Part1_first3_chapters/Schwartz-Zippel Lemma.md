If two polynomials are different, they almost never give the same answer at a random point — so checking equality at just ONE random point
is basically as good as checking everything.

## The core rule (Schwartz-Zippel Lemma)
Two different polynomials of degree d can only cross each other at most d times. That's it. That's the whole lemma.

y = x and y = x² cross at exactly 2 points (degree 2 wins)
y = x and y = x³ cross at exactly 3 points (degree 3 wins)

## Why this is useful
Normally checking if two things are equal means checking every single piece. But with polynomials you can cheat — pick one random number u, plug it into both polynomials, compare the two answers.
If the answers match → the polynomials are almost certainly identical.
Why "almost certainly"? Because yes, two different polynomials could accidentally match at the one point you picked. But the field has ~2²⁵⁴ possible points to pick from, and two polynomials can only match at at most d of them (maybe a million). The odds of accidentally picking a matching point are roughly:
1 in 10⁷⁰   ←  basically impossible
That's smaller than picking one specific atom out of the entire universe.

## How this applies to vectors
You have two lists of numbers. Normally checking they're equal means comparing every element — n checks. Instead:
Convert both lists into polynomials (using Lagrange interpolation)
Pick one random number u
Evaluate both polynomials at u
If they match → the lists are almost certainly identical

n checks compressed into 1 check. That's the succinctness ZK proofs need.

## Why ZK proofs care
A ZK proof is essentially the prover saying "here is my polynomial evaluated at a random point you chose." The verifier only needs to check that 
one number instead of verifying the entire computation. That's how proofs stay tiny and fast — one evaluation instead of thousands of constraint checks.
The remaining unsolved problem (mentioned at the end): how do we know the prover evaluated the polynomial honestly and didn't just make up a number?
That's what the next topics (like Groth16) solve.
