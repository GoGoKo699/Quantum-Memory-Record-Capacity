# Reproducing the calculations

Run from the repository root with Python 3.10 or newer and assertions enabled. All three scripts are deterministic and use the standard library. No code search, quantum simulator or network access is required.

## Does recovery preserve entanglement?

```bash
python3 verification/check_recovery.py
```

[The script](check_recovery.py) entangles two logical qubits with a two-qubit reference, encodes in four sites and traces out one known site in each of three rounds. It sums amplitudes as rational density-matrix entries. At the last loss the main test stops after decoding. A second test measures and re-encodes once more before undoing that encoding.

| Expected quantity | Direct stop | Extra reuse |
| --- | ---: | ---: |
| Ordered loss sequences | 64 | 64 |
| Branches including measurement outcomes | 256 | 512 |
| Probability per branch given locations | 1/4 | 1/8 |
| Branches where a shifted site is later lost | 92 | 184 |
| Branches needing a nonzero logical correction | 144 | 288 |
| Corrected entanglement fidelity on each branch | 1 | 1 |

The test compares every subnormalized matrix with the target, including off-diagonal entries. Whenever a nonzero correction is needed, omitting it gives zero overlap with the target. For either stopping rule, 4 location sequences use a single correction, 36 use two and 24 use four. Site index zero in the code denotes the least significant bit, the rightmost site in the [worked example](../learning/bridge.md).

## Can a later loss shrink the correction space?

```bash
python3 verification/check_subset.py
```

[The subset test](check_subset.py) builds a ten-site binary code with three checks of each kind and four logical qubits. One possible old logical flip and two new flips are confined to four sites. Erase one of those four and one of the other six. The test verifies both projection ranks, enumerates every codeword and shift, and varies the logical action on the one extra survivor basis direction.

Expected output is

```text
24 masks and 384 decoder choices passed
3 pending dimensions reduced to 1 or 2
```

This checks the linear algebra behind the [fixed-duration schedule](../science/schedule.md). The density-matrix and subset tests use specified loss patterns. Neither establishes a typical-mask probability for a large random code.

## How do the two budgets interact?

```bash
python3 verification/check_rates.py
python3 verification/check_rates.py --case 1/5 1/10 1/10 3
```

[The calculator](check_rates.py) takes loss probability, per-interval measurements per site, final bits per site and number of rounds, in that order. It locates the exact root between consecutive slope changes of the [finite rate equation](../science/finite.md). Use fractions or finite decimals for the first three arguments and a positive integer for the last.

The first command checks 1,800 rational parameter choices and both worked examples. It independently iterates the entropy bound and reserve demand, checks schedule feasibility, and tests monotonicity in duration, the one- and two-round formulas, zero budgets and full-rate thresholds. The second prints

```text
Fixed-duration capacity 683/1360
Pending logical dimensions per site 0 3/40 1/10
Measurements per site 1/10 7/120
Long-storage capacity 7/20
```

These are large-width rates. The schedule describes limiting resource fractions. Rounding at finite width needs the strict margins in the proof. The checks test identities and examples. The [analytical bounds and constructions](../science/README.md) establish the capacity claims.

## Preview cost

The [preview calculator](check_preview_curve.py) accepts fractions and decimals. Use the loss probability followed by the target storage rate or by a preview budget in bits per site per round.

```bash
python3 verification/check_preview_curve.py
python3 verification/check_preview_curve.py --case 1/4 1/2
python3 verification/check_preview_curve.py --budget 1/4 0.07376130822286725
```

The last two commands give

```text
Minimum preview bits per site per round 0.073761308222867
Maximum logical qubits per site 0.500000000000000
```

Without arguments it checks 897,184 scalar vertex cases across both regimes, including the modified coupling at the example point. It also compares the converse with the construction, probes the transition and checks the inverse by bisection. These are floating-point consistency checks. The [storage proof](../science/preview.md) handles arbitrary protocols, and the [eight-site check](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/verification/check_preview_labels.py) tests exact coherent recovery for each pair of erasures.
