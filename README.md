# PC-250 · One-way BB84 with noisy repetition

**Certified finite block.** At symmetric error **13.0137%**, Alice flips each of 2,000 bits independently with probability 0.393, keeps the first randomized bit and publishes its XOR with each other randomized bit. The V3 checker returns **A / L3**, its highest milestone, with score **0.130137**. This exceeds the registered 12.9379% by 0.0758 percentage points. The certified rate interval is `[3.14026943067e-19, 4.5488481689e-18]` bits per sifted bit (display precision).

**Arbitrary finite lengths.** An equal-weight projection argument gives a stronger analytical bound: the threshold is at least **0.13115101070766013618**. It provides an explicit finite witness at 0.13115101070766, outside the checker's length limit. These are achievability results; the exact optimal rate and threshold remain undetermined.

## Reproduction

From this directory, run `python3 -B verify.py` with Python 3.11 or later. It checks file hashes and verdict consistency, independently proves a rate above `2.98e-18` using integer rotations and convexity, and verifies the algebraic bracket and large-block witness with rational arithmetic. It requires only the standard library. The same checks run under `-BO` and `-BOO`.

For the official calculation, set `TASK` to the PC-000250 directory and use a Python environment with NumPy and mpmath:

```sh
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 LEAN_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
python3 -B "$TASK/tests/verifier/check.py" "$PWD/submission"
```

Only `submission/protocol.json` is submitted. `check_output.txt` and `trace/checker_verdict.json` contain identical original stdout. `Proof.md` derives the bounds; `log.md` records the numerical search and verification.
