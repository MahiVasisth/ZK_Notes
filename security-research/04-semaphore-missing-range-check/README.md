# Missing public input range check

## Mathematical assumption and root cause

Registration accepts an identifier that the verifier later rejects. This creates an unusable group in the model. The fix enforces the same scalar range at registration. F97 replaces the real SNARK scalar field; the verifier models only its range gate, not proof verification.

## Reproduce locally

```bash
python poc.py
python -m pytest -q
```

Expected: vulnerable accepts True; fixed accepts False. Tests cover the counterexample, fix, valid input and rejection.

## References and limitations

- [Protocol project](https://github.com/semaphore-protocol/semaphore)
- [Existing mathematical notes](../../Groth16/Part1/math_basics.md)

Historical attribution is based on the supplied case descriptions; original audit reports and historical commits have not been independently verified. The code is an AI-assisted educational model, not production cryptography or a live exploit.
