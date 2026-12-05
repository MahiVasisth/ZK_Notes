# ZK Notes: Applied Cryptography and Zero-Knowledge Security Research

Study notes, from-scratch Python implementations and small vulnerability models covering the mathematics behind pairing-based zero-knowledge proofs (Groth16) and the circuit-level bug classes that arise when that mathematics is applied carelessly.

The work is organised in three layers:

1. **Notes** on finite fields, R1CS, QAPs, pairings, trusted setup, roots of unity and the NTT, written while working through the RareSkills ZK curriculum.
2. **Implementations** of the primitives those notes describe, from prime-field arithmetic up to a toy Groth16 prover and verifier.
3. **Security reproductions**: four simplified models of historical ZK circuit bug classes, each with a PoC, a fix and regression tests.

Everything here is educational. See [Limitations and disclosure](#limitations-and-disclosure) before relying on any of it.

## Repository structure

| Path | Contents |
|---|---|
| [`Groth16/Part1/`](Groth16/Part1/) | Notes: Groth16 background, from field arithmetic to the proof system |
| [`module_5/`](module_5/) | Notes: roots of unity, multivalued functions, Vandermonde matrices, NTT |
| [`implementations/`](implementations/) | Six Python implementations with tests ([index](implementations/README.md)) |
| [`security-research/`](security-research/) | Four vulnerability models with PoCs, fixes and tests ([index](security-research/README.md)) |

## Mathematical foundations (notes)

**[`Groth16/Part1/`](Groth16/Part1/)**

| Topic | Note |
|---|---|
| Overview | [Overview.md](Groth16/Part1/Overview.md) |
| Modular arithmetic, fields, groups | [math_basics.md](Groth16/Part1/math_basics.md) |
| Bilinear pairings | [bilinear_pairings.md](Groth16/Part1/bilinear_pairings.md) |
| Rank-1 constraint systems | [R1CS.md](Groth16/Part1/R1CS.md) |
| Lagrange interpolation | [LagrangeInterpolation.md](Groth16/Part1/LagrangeInterpolation.md) |
| R1CS to QAP conversion | [R1CS_To_QuadraticArithmetic.md](Groth16/Part1/R1CS_To_QuadraticArithmetic.md) |
| Quadratic arithmetic programs | [Quadratic_Arithmetic_Programs.md](Groth16/Part1/Quadratic_Arithmetic_Programs.md) |
| Schwartz-Zippel lemma | [Schwartz-Zippel Lemma.md](<Groth16/Part1/Schwartz-Zippel Lemma.md>) |
| Trusted setup | [Trusted_Setup.md](Groth16/Part1/Trusted_Setup.md) |
| The zero-knowledge proof | [ZK_proof.md](Groth16/Part1/ZK_proof.md) |
| Exercises and quiz | [Exercises.md](Groth16/Part1/Exercises.md), [Quiz.md](Groth16/Part1/Quiz.md) |

**[`module_5/`](module_5/)**

| Topic | Note |
|---|---|
| Number-theoretic transform | [NTT_Algorithm.md](module_5/NTT_Algorithm.md) |
| Vandermonde matrices | [Vandermonde_Matrix.md](module_5/Vandermonde_Matrix.md) |
| Squaring the k-th roots of unity | [Sqaure_Roots_Of_Roots_Of_Unity.md](module_5/Sqaure_Roots_Of_Roots_Of_Unity.md) |
| Square roots of the k-th roots of unity | [Square_Root_Of_kth_root_of_unity.md](module_5/Square_Root_Of_kth_root_of_unity.md) |
| Roots of unity raised to k/2 equal 1 or -1 | [Roots_Of_Unity_raised_to_the_power_equals_1or-1.md](module_5/Roots_Of_Unity_raised_to_the_power_equals_1or-1.md) |
| Multivalued functions: image preservation | [Image_Preservation_Theorem_For_Multivalued_Functions.md](module_5/Image_Preservation_Theorem_For_Multivalued_Functions.md) |
| Multivalued functions: square-root expansion | [Evaluating_Multivalued_Functions_by_SquareRootExpansion.md](module_5/Evaluating_Multivalued_Functions_by_SquareRootExpansion.md) |

## Implementations

Each directory in [`implementations/`](implementations/) holds a module, its tests and a short README. Modules import one another via relative `sys.path` insertion (R1CS/QAP uses the polynomial module; Groth16 uses both).

| # | Module | Mathematical concept | Functionality |
|---|---|---|---|
| 01 | [finite-fields](implementations/01-finite-fields/) | Prime fields F_p; extended Euclid; Fermat inversion | `PrimeField` add/sub/mul/neg/pow/divide, two inversion methods, modulus primality check (moduli 2 to 10^9) |
| 02 | [polynomial-arithmetic](implementations/02-polynomial-arithmetic/) | Polynomial rings over F_p; Lagrange interpolation | Add, multiply, Horner evaluation, long division with remainder, interpolation |
| 03 | [ntt-intt](implementations/03-ntt-intt/) | Primitive roots of unity; convolution theorem | Recursive radix-2 NTT/INTT with root-order validation; zero-padded polynomial multiplication |
| 04 | [r1cs-qap](implementations/04-r1cs-qap/) | R1CS; column interpolation; divisibility by the vanishing polynomial | Witness satisfaction check; QAP construction; quotient `h(x)` and remainder |
| 05 | [elliptic-curves-pairings](implementations/05-elliptic-curves-pairings/) | BN254 groups G1, G2; bilinearity e(aP, bQ) = e(P, Q)^(ab) | Thin wrapper over `py_ecc`: group-law and bilinearity checks. The pairing itself is not implemented here |
| 06 | [groth16](implementations/06-groth16/) | Groth16 over BN254; QAP evaluated at a secret point; pairing-product verification | Local setup, prover and verifier for a fixed circuit (`y = x^2`, public 9, private 3 in the test) |

## Security research: ZK vulnerability reproductions

Each case in [`security-research/`](security-research/) contains `vulnerable.py`, `fixed.py`, `poc.py` and `test_security.py`. These are **predicate-level models of a bug class**, not reimplementations of the original circuits. They use toy parameters (for example F_97 or 8-bit indices) and perform no SNARK proving.

| # | Case | Root cause | Security implication (in the model) |
|---|---|---|---|
| 01 | [dark-forest-missing-bit-length](security-research/01-dark-forest-missing-bit-length/) | A bit-decomposition comparator assumes both operands fit in 4 bits but never constrains them. Arithmetic wraps modulo p | In F_97, `90 + 16 - 1` reduces to 8, so the comparator accepts `90 < 1`. Unconstrained inputs make a range-based comparison unsound |
| 02 | [circom-pairing-missing-output](security-research/02-circom-pairing-missing-output/) | A comparator output is computed but never constrained to equal 1 | The check passes for any inputs. A computed value is not an enforced one |
| 03 | [aztec-nondeterministic-nullifier](security-research/03-aztec-nondeterministic-nullifier/) | Membership uses the low 8 bits of an index, but the nullifier hashes the full index | Index 263 aliases leaf 7 with a different nullifier, bypassing the spent-set check (double spend) |
| 04 | [semaphore-missing-range-check](security-research/04-semaphore-missing-range-check/) | Registration omits the scalar-range check that the verifier applies | An identifier can be registered that can never be verified, producing an unusable group (denial of service) |

The mapping from each model to its named project follows the case descriptions I was working from. **I have not verified it against the original audit reports or commits.** For independent primary sources, see the 0xPARC zk-bug-tracker in the references below.

## Test results

Run on 2026-12-05 with Python 3.14.7, pytest 9.2.0 and py-ecc 8.0.0, in a fresh virtual environment.

| Suite | Command | Result |
|---|---|---|
| Implementations (all six modules) | `python -m pytest implementations -v` | **35 passed**, 0 skipped, 2.15 s |
| Security cases 01 to 04 | one run per directory (see below) | **4 passed** in each, 16 total |

Implementation tests per module: finite fields 23, polynomials 3, NTT 3, R1CS/QAP 3, curves 2, Groth16 1.

### Adversarial validation

What the tests actually assert:

- **Security models.** For each case, `poc.py` prints `Vulnerable accepts: True` and `Fixed accepts: False` for the attack input. The tests additionally check that a legitimate input is accepted by both versions and that a related invalid input is still rejected by the fixed version.
- **Groth16 (06).** The single test proves `y = x^2` and then asserts that verification fails for: a wrong public input (10), a non-canonical public input (`P + 9`, which equals 9 mod P), and a proof with `A` tampered. It also asserts that `prove` raises on an inconsistent witness. The verifier additionally checks curve and subgroup membership of the proof elements.
- **Finite fields (01).** Field laws are checked exhaustively over F_2 and F_17 and on representative values over F_97. Both inverse methods are compared for every nonzero element. Composite, non-integer and boolean moduli, zero denominators and negative exponents are rejected or handled explicitly.
- **R1CS/QAP (04), NTT (03).** The R1CS test confirms a bad witness fails both the R1CS check and the QAP divisibility check. The NTT tests compare against the direct DFT sum and reject a root of the wrong order.

What they do not show: there is no fuzzing, no property-based testing, no test against known-answer vectors from a reference implementation, and no soundness or zero-knowledge analysis. The Groth16 module is covered by one test on one circuit.

## Identified issues and fixes

**Fixed in the security models.** Each of the four `fixed.py` files closes its bug class, and the tests above confirm the PoC input is rejected while valid inputs still pass:

| Case | Fix |
|---|---|
| 01 | Constrain both operands to 4 bits before comparing |
| 02 | Require the comparator output to equal 1 |
| 03 | Enforce `0 <= index < 256` so the index has one canonical form |
| 04 | Apply the verifier's range check at registration |

**Open items in this repository** (identified during this review, not yet fixed):

- Several sub-READMEs are out of date. [`implementations/README.md`](implementations/README.md) and the 02 to 06 module READMEs say tests were "not executed" or notes were "not inspected", and the implementations index says security reproductions are not included. The test run above shows all 35 tests pass and the security directory exists.
- Compiled `__pycache__/*.pyc` files for the security cases are committed, and there is no `.gitignore`.
- No CI is configured, so there is no workflow file and no status badge.
- Modules 02 to 06 have minimal tests and READMEs compared with module 01.
- The Groth16 setup is local and keeps the secret scalars in-process; there is no key validation or serialization.

## Reproducing the results

```bash
git clone https://github.com/MahiVasisth/ZK_Notes.git
cd ZK_Notes

python -m venv .venv && source .venv/bin/activate
python -m pip install -r implementations/requirements.txt   # pytest, py-ecc

# Implementations (35 tests)
python -m pytest implementations -v

# Security PoCs and regression tests. Run each case in its own process:
# the cases deliberately share the module names vulnerable/fixed.
for d in security-research/0*/; do
  (cd "$d" && python poc.py && python -m pytest -q) || exit 1
done
```

Tests for modules 05 and 06 skip themselves if `py-ecc` is not installed, so a green run without it does not cover them.

## References and learning resources

Nothing in this repository is a novel research result. It is learning material and reproductions of publicly known bug classes.

- RareSkills, [Zero Knowledge Book](https://www.rareskills.io/zk-book): the curriculum the notes follow.
- J. Groth, [On the Size of Pairing-based Non-interactive Arguments](https://eprint.iacr.org/2016/260), EUROCRYPT 2016.
- V. Buterin, [Quadratic Arithmetic Programs: from Zero to Hero](https://medium.com/@VitalikButerin/quadratic-arithmetic-programs-from-zero-to-hero-f6d558cea649).
- 0xPARC, [zk-bug-tracker](https://github.com/0xPARC/zk-bug-tracker): catalogue of real ZK circuit bugs; the best place to check the historical cases modelled here.
- [`py_ecc`](https://github.com/ethereum/py_ecc): BN254 curve and pairing library used by modules 05 and 06.
- Project repositories linked from the security READMEs: [Dark Forest](https://github.com/darkforest-eth/darkforest-v0.3), [circom-pairing](https://github.com/yi-sun/circom-pairing), [Aztec](https://github.com/AztecProtocol), [Semaphore](https://github.com/semaphore-protocol/semaphore).

## Limitations and disclosure

- **Educational only.** The code is not constant-time, has not been audited and must not be used for real cryptography. Helpers assume a valid prime modulus and trusted local inputs. The finite-field class accepts only moduli up to 10^9 by design.
- **No security guarantees.** The Groth16 module uses a single-party local setup and one fixed circuit. Passing tests demonstrate the behaviours listed above, not soundness or zero-knowledge.
- **Models, not exploits.** The security cases use toy fields and predicates. They illustrate a bug class and do not exercise real circuits, proofs or deployed systems.
- **Historical attribution is unverified**, as noted above.
- **AI-assisted development.** The implementations, security models, tests and sub-READMEs were written with AI assistance (Claude), as were this README and its test run. The notes in `Groth16/` and `module_5/` are my own study notes. Treat the code as AI-assisted work and verify it independently before drawing conclusions from it.
