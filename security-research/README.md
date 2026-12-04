# ZK circuit security research

Four simplified, AI-assisted educational models of historical vulnerability classes. No actual SNARK proofs or live protocol interactions are performed. Historical source attribution requires independent verification.

## Run

Install pytest, then from the repository root run each case in a separate Python process (the cases deliberately use the same local module names):

```bash
python -m pip install pytest
for d in security-research/0*/; do
  (cd "$d" && python poc.py && python -m pytest -q) || exit 1
done
```

Review each model and its assumptions before presenting it as portfolio work.
