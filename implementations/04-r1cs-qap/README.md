# 04-r1cs-qap

Each R1CS row enforces (A·w)(B·w)=C·w. QAP interpolates columns; the combined product minus output must divide by the vanishing polynomial with zero remainder.

[Related notes](../../Groth16/Part1/R1CS_To_QuadraticArithmetic.md) (contents not inspected).

Educational, non-constant-time, not production-ready. Helpers assume a valid prime modulus. Use trusted local inputs.
