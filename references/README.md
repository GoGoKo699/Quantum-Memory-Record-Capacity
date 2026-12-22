# What changes when the record arrives only at readout?

The [model](../science/model.md) separates three kinds of information. Locations of lost qubits arrive immediately. Intermediate measurement outcomes stay private. A single message derived from those outcomes arrives at the end. The [fixed-duration result](../science/finite.md) and [long-storage result](../science/rates.md) price the last two resources separately. Both count every site exposed to loss, including the reserve.

## A forecast before encoding

[Predictive Erasure Memory](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md) supplies the forecast partition, the eight-site theorem and the bitwise information inequality. Its separate one-survivor model prices a retained record by concurrence. The [reusable array](../science/preview.md) instead needs entanglement fidelity of an entire register and a reversible way to supply the next code's clean inputs.

[Correlated Erasure Capacity](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/80e01317d45c7bb7538228cab5504939a157ad84/science/model.md) uses a coupling of two masks to bound their common survivors for quantum communication. Carrying the entropy of previous losses into that comparison lets us price a forecast over many rounds. The argument also builds on the entropy method behind [quantum Singleton bounds](https://arxiv.org/abs/2202.02184).

[Warsi and Coon](https://arxiv.org/abs/1512.03878) study rate-limited encoder side information for classical messages over a classical-quantum channel. [Pereg](https://arxiv.org/abs/1909.09992) studies encoder information about random-parameter channels with entanglement assistance. Here the encoder has no preshared entanglement and must keep reusing the same exposed sites. The high-rate expression is the binary Hamming rate-distortion law. The entropy argument proves when that classical price suffices for this quantum memory.

## Closest capacity questions

| Prior work | Connection and scope |
| --- | --- |
| [Bennett, DiVincenzo and Smolin (1997)](https://arxiv.org/abs/quant-ph/9701015) | The unassisted qubit erasure capacity gives the one-round benchmark. A receiver may finish decoding and discard auxiliary systems there. Repeating that argument would leave unexplained how the next round gets clean inputs. |
| [Müller-Hermes, Reeb and Wolf (2013 preprint)](https://arxiv.org/abs/1310.2856) | Subdivision capacities allow interventions during storage and distinguish reversible from more general control. Their dynamical semigroup setting allows the subdivision itself to vary. Here each prescribed round carries an independent, fixed probability of loss and a flagged refill. |
| [Nayak, Chitambar and Varshney (2024 preprint)](https://arxiv.org/abs/2406.05599) | Their stable-memory framework includes decoder complexity and uses entropy dissipation in storage bounds. Here gates are ideal and uncharged. The [converse](../science/converse.md) compares the entropy of the same array conditioned on two different classical histories. |
| [Sun and Jafar (2025 preprint)](https://arxiv.org/abs/2510.17781) | They ask for recovery from arbitrary surviving sets of storage and entanglement-assistance nodes of prescribed sizes. Here there is no preshared entanglement. Success is averaged over independent losses across space and time. |

## How can the array use an occupied site again?

[Ben-Or, Gottesman and Hassidim (2013)](https://arxiv.org/abs/1301.1995) study computation without fresh ancillas and the role of noise in supplying purity. In this memory an actual loss supplies a pure qubit. A mixed survivor occupies a site until the protocol uses it or another loss clears it. This is why the reserve in the [rate proof](../science/rates.md) has its own loss process.

[Chamberland, Iyer and Poulin (2018)](https://arxiv.org/abs/1704.06662) study delayed diagnostics using Pauli and Clifford frames. Deferring a correction is an established idea. The [recovery circuit](../science/construction.md) restricts pending corrections to bit flips, tracks which ones disappear under later erasures and reuses the measured wires. The finite-duration construction further limits the dimension of the remaining logical shifts. The decoder needs to distinguish those shifts only, even when many different raw histories produce each one.

## Mathematical ingredients

- [Calderbank and Shor (1996)](https://arxiv.org/abs/quant-ph/9512032) and [Steane (1996)](https://arxiv.org/abs/quant-ph/9601029) supply the CSS coding framework. The recovery proof gives the specific projection tests and survivor basis change used here.
- [Wilde, open draft v8 (2019)](https://arxiv.org/abs/1106.1445v8) covers entanglement fidelity, coherent information, strong subadditivity and the erasure channel. The [textbook bridge](../learning/bridge.md) identifies sections and works a four-site example.
- [Hoeffding (1963)](https://doi.org/10.1080/01621459.1963.10500830) supplies concentration for sums of independent bounded variables. Conditioning on the current occupied reserve makes the next step a sum of independent Bernoulli variables. Counts at different times can be dependent.

## Hardware context

[Muniz and colleagues (2025)](https://arxiv.org/abs/2506.09936) demonstrate selective measurement, reinitialization and atom replacement. [Chiu and colleagues (2025)](https://arxiv.org/abs/2506.20660) demonstrate continued refilling while preserving stored qubits. These experiments motivate the distinction between missing and occupied sites. Their operations can differ from the restrictions imposed here, especially the ban on resetting a surviving qubit.

[Wang and colleagues (2026 preprint)](https://arxiv.org/abs/2611.15104) study the timing of readout and decoding. [Chen and colleagues (2026 preprint)](https://arxiv.org/abs/2612.17014) investigate learning loss locations and directing replacement from syndrome data. The theorem assumes the locations are already known. It gives no guarantee for delayed flags, imperfect vacancy detection, local gate schedules or noisy reloads.

[Structured bibliography](works.bib) · This comparison covers selected sources and establishes no priority claim.
