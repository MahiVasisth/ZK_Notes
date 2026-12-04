# Noncanonical nullifier input

## Mathematical assumption and root cause

A toy membership check uses eight low bits while the nullifier hashes the full index. Index 263 aliases leaf 7 but yields a different nullifier. Enforcing the index width removes this alias. SHA-256 and eight-bit indices are illustrative substitutions; this is not an Aztec transaction or actual Merkle proof.

## Reproduce locally

```bash
python poc.py
python -m pytest -q
```

Expected: vulnerable accepts True; fixed accepts False. Tests cover the counterexample, fix, valid input and rejection.

## References and limitations

- [Protocol project](https://github.com/AztecProtocol)
- [Existing mathematical notes](../../Groth16/Part1/math_basics.md)

Historical attribution is based on the supplied case descriptions; original audit reports and historical commits have not been independently verified. The code is an AI-assisted educational model, not production cryptography or a live exploit.
