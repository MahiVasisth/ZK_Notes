# 03-ntt-intt

Radix-2 NTT uses a primitive root; inverse uses reciprocal root and division by length. Zero padding avoids cyclic aliasing. F17 root 4 has order 4.

[Related notes](../../module_5/NTT_Algorithm.md) (contents not inspected).

Educational, non-constant-time, not production-ready. Helpers assume a valid prime modulus. Use trusted local inputs.
