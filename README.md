# Quantum memory with delayed records or advance warning

**How much quantum information can a memory protect if it learns where qubits disappeared immediately, but gets its measurement results only at readout?**

One final bit per logical qubit suffices to recover the full single-round storage rate, even after many rounds of loss. The memory must also be able to measure enough qubits between rounds. Without advance warning or a final message the long-storage capacity falls by half, even with unlimited measurements.

**What if the controller gets a forecast instead?** With no measurements and no final message, [a preview of the next mask](science/preview.md) can recover the same storage rate. At 25% loss, raising storage from $`1/4`$ to $`1/2`$ logical qubit per site costs exactly

```math
h(1/4)-\tfrac34 h(1/6)-\tfrac14
=0.0737613082\ldots
```

bits per site **each round**, where $`h`$ is binary entropy. The preview selects a placement before encoding. The full mask arrives after loss. Our sister project [Predictive Erasure Memory](https://github.com/GoGoKo699/Predictive-Erasure-Memory) proves the [three-label optimum for eight sites](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md#three-labels-on-eight-sites) and the inequality that prices a forecast. This project proves the full [storage curve](science/preview.md#the-storage-curve), including [what optimal previews must reveal](science/preview.md#what-an-optimal-preview-reveals).

## The two budgets without a forecast

Every physical site independently disappears with probability $`0\lt p\lt 1/2`$ per round. Each vacancy gets a fresh zero. Occupied sites cannot be reset or discarded. The controller can reuse measured wires immediately, but only the loss locations guide its circuit choices. A private recorder can send the decoder one message at the end.

| Symbol | Resource per physical site | When it is available |
| --- | --- | --- |
| $`\beta`$ | Single-qubit measurements | Each interval between losses |
| $`\lambda`$ | Classical message bits | Once, at final readout |
| $`a=1-2p`$ | Logical qubits in the single-round limit | Benchmark for repeated storage |

For $`n`$ sites and $`T`$ rounds growing with $`\log T=o(n)`$, the exact capacity in logical qubits per site is

```math
C=\frac a2\left(1+\min\left\{1,\frac{\beta}{p},\frac{\lambda}{a}\right\}\right).
```

At 10% loss and a measurement budget of 0.1 per site, the final message buys storage at a fixed rate until the memory reaches its single-round limit.

| Final bits per site | 0 | 0.2 | 0.4 | 0.6 | 0.8 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Logical qubits per site | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |

At full rate the raw outcomes carry at least $`(p-o(1))nT`$ bits of entropy even given the loss locations. A running list of pending bit flips lets the recorder discard most of that information. A later loss can erase a pending flip altogether.

**A fixed number of rounds has a different answer.** The [fixed-duration theorem](science/finite.md) gives an exact scalar equation and an attaining schedule for every fixed $`T`$. At two rounds the rate is

```math
C_2=\min\left\{a,\frac{a+\min\{a\beta,(1-p)\lambda\}}{1+p}\right\}.
```

For three or more rounds, the best schedule can measure more at the beginning and less near readout. The [three-round example](science/finite.md) shows both limits taking effect in the same run.

## Why timing matters

With advance warning, the controller can move residual qubits to sites likely to disappear. At 25% loss and storage rate $`1/2`$, a quarter of the sites can absorb half the losses. The [24-site example](learning/bridge.md#when-the-label-arrives-before-encoding) shows how the refills supply exactly enough zeros for the next encoding.

Without a forecast, the controller must manage the entropy already in the array.

A reversible decoder separates the logical state from one mixed qubit per correctable loss. The memory can park that mixed qubit until a later loss clears it, or measure it and reuse the resulting wire as a zero with an unknown bit flip. The code keeps the uncertainty in bit flips alone. At readout the decoder needs only the flips that still act on the logical qubits.

- [Start with four sites](learning/bridge.md) and follow one measurement bit through the next loss.
- [Read the proofs](science/README.md) from the entropy bounds to the circuits and rate limits.
- [Study the prerequisites](learning/README.md) and [30 milestones](learning/milestones.md), or [compare related work](references/README.md).

The [model](science/model.md) assumes ideal operations, prompt loss locations and a reliable private recorder. It counts all trials and all sites, including reserves. It does not predict performance with delayed loss detection, restricted connectivity or noisy replacement operations.

## Reproduce the checks

Run these commands from the repository root with Python 3.10 or newer. Only the standard library is needed.

```bash
python3 verification/check_recovery.py
python3 verification/check_subset.py
python3 verification/check_rates.py
python3 verification/check_rates.py --case 1/5 1/10 1/10 3
python3 verification/check_preview_curve.py
python3 verification/check_preview_curve.py --case 1/4 1/2
```

The [verification guide](verification/README.md) explains the exact density matrices, the finite compression example and both rate calculators.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
