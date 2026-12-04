# Missing output constraint

## Mathematical assumption and root cause

Computing a Boolean output does not enforce that it is true. The corrected model requires output == 1, corresponding to a circuit equality constraint. This is a Python predicate model, not a compiled circuit or proof. Inputs are assumed to be ordinary bounded integers.

## Reproduce locally

```bash
python poc.py
python -m pytest -q
```

Expected: vulnerable accepts True; fixed accepts False. Tests cover the counterexample, fix, valid input and rejection.

## References and limitations

- [Protocol project](https://github.com/yi-sun/circom-pairing)
- [Existing mathematical notes](../../Groth16/Part1/math_basics.md)

Historical attribution is based on the supplied case descriptions; original audit reports and historical commits have not been independently verified. The code is an AI-assisted educational model, not production cryptography or a live exploit.
