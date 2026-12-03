# Verification

From the repository root, run:

```sh
python3 verification/verify.py
```

The verifier uses Python 3.10 or later and the standard library. It uses exact integer and rational arithmetic, including when it compares scores involving square roots.

- **Five-slot example.** It enumerates the 32 erasure patterns for the delayed classical, tetrahedral and square codes. It computes the quantum two-state scores from the Bloch-vector overlaps and Helstrom's formula. It also enumerates the possible four-slot classical prefixes to reproduce the per-survivor-count bound used for the exact five-slot classical optimum.
- **Online code.** It evaluates the projective-line encoder for every message and erasure pattern at the verified parameters. It checks that schedules depend only on acknowledgments available before the send and that the surviving symbols partition the messages into equally sized classes. It includes prime fields of orders 2, 3, 5 and 7 and the extension field of order 4.
- **Three-symbol code.** It checks causality and independence of the first three surviving forms, or all surviving forms when fewer than three survive. It covers every erasure pattern in the attainable regimes with $1\le n,d\le 8$ over the same five fields, including the even-order blind exception. Additional finite checks enumerate every candidate binary column after the first acknowledged symbol and every linear extension of the four-column ternary code. The general nonlinear and quantum exclusions are proved in the [three-symbol account](../science/three-symbol-threshold.md).

These finite checks complement the derivations in the [science account](../science/README.md). The general converse and the admissibility of arbitrary delayed receiver instruments follow from those derivations.
