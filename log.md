# PC-250 calculation log

## Target and search

The V3 objective is the error itself, not a percentage or a normalized score. The exact improvement gate is 0.129379000001 with a strict floating-point comparison as well. The supported single-round maximum is 2,000 bits. The other families allow 9 and 6 bits respectively.

The exploratory calculation used the two Gram signs in `Proof.md`. For a small diagonal block and coupling, set $T_u=(D+uI)^{-1/2}B(D+uI)^{-1/2}$. Integrating the scalar logarithm for each eigenvalue gives the trace gap as $-\tfrac12\int_0^\infty\log\det(I-T_u^2)\,du$. A log-spaced grid and sampled spin sectors gave a cancellation-resistant search estimate, not a certificate. At length 500 and flip probability 0.32656 the estimated crossing was 0.1293778292. At length 2,000 the search suggested a crossing near 0.1302261 for noise near 0.367, but the rate scale there was too small for the official enclosure.

## Unmodified checker trials

All rows use length 2,000. Rates are per sifted bit; a straddling interval is inconclusive.

| Error | Flip probability | Reported interval | Milestone |
|---:|---:|---:|:---|
| 0.13022585 | 0.36735 | [-2.22169977334e-18, 1.38007806942e-18] | L0 |
| 0.130105 | 0.397 | [2.3664311012e-17, 2.43400781204e-17] | L3 |
| 0.130157 | 0.39 | [-3.52782327855e-18, 3.01173617267e-18] | L0 |
| 0.130137 | 0.393 | [3.14026943067e-19, 4.5488481689e-18] | L3 |

The last point passed again from `submission/` with Python 3.13.13 and bytecode writing disabled. The two saved verdict files are the same single line from that run. The checker took about 101 seconds. The result is the highest certified point in this search, not an optimization guarantee.

## Independent calculation

The standard-library check uses exact integer symmetric-power coefficients, rational plane rotations, and a one-sided entropy inequality rather than the official spectral residual method. The coefficient recurrence uses a negative second term, as follows by differentiating the generating polynomial. The finite-block lower bound is about 2.98218e-18 bits per sifted bit. The separate algebraic check uses only rational comparisons and integer square roots; its explicit length is outside V3's submission domain.
