# Missing bit-length check

## Mathematical assumption and root cause

The comparator assumes both operands fit in four bits. In F97, 90 + 16 - 1 reduces to 8, so the comparator incorrectly accepts 90 < 1. The fix constrains both operands before comparison. This models the comparator assumption, not the original Dark Forest range-proof circuit.

## Reproduce locally

```bash
python poc.py
python -m pytest -q
```

Expected: vulnerable accepts True; fixed accepts False. Tests cover the counterexample, fix, valid input and rejection.

## References and limitations

- [Protocol project](https://github.com/darkforest-eth/darkforest-v0.3)
- [Existing mathematical notes](../../Groth16/Part1/math_basics.md)

Historical attribution is based on the supplied case descriptions; original audit reports and historical commits have not been independently verified. The code is an AI-assisted educational model, not production cryptography or a live exploit.
