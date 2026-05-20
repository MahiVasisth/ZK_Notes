## Zero Knowledge Proofs: A Beginner's Guide
From basic math to bilinear pairings, R1CS, and ZK proofs — explained step by step.

## Overview
Math Basics
Bilinear Pairings
R1CS
ZK Proof
Exercises
Quiz

## What is this all about?
Imagine you want to prove to someone that you know the password to a vault — without revealing the password itself. That's the core idea behind Zero Knowledge Proofs (ZKPs).

## Simple analogy: You claim you can solve a sudoku puzzle. A ZK proof lets you convince someone you solved it, without showing them your solution — they can verify you're not lying without learning anything about your answer.
How the three documents connect
The three articles you read form a pipeline — each one builds on the previous:

Document 1
Bilinear Pairings
→
Document 2
R1CS
→
Document 3
ZK Proof from R1CS
The big picture: We take a computation (like "I know x where x³ + x + 5 = 35"), convert it to a mathematical constraint system (R1CS), then use elliptic curves + bilinear pairings to let someone verify the computation without seeing your secret inputs.