# Why keep a record nobody can read yet?

Imagine storing halves of Bell pairs in an array. Every time a qubit disappears, the controller learns where and gets a replacement in state zero. Recovering the logical qubits can still leave mixed qubits on occupied sites. **How can the array use those sites again?**

The controller may measure a mixed qubit and reuse it immediately. A separate recorder keeps the result. The next circuit works for either value, and a short message tells the final decoder which logical bit flips to undo.

An alternative gives the controller a short preview of the next loss pattern. The controller can then place mixed wires where losses are more likely. This version uses array unitaries and vacancy refills alone.

## Choose a starting point

- **See a single bit at work.** The [textbook bridge](bridge.md) follows one random measurement through a second loss on four sites. The location of that loss decides whether the bit matters.
- **Follow the whole argument.** The [30 milestones](milestones.md) connect erasure, entanglement and entropy to a matching upper bound and storage scheme.
- **Move the information earlier.** The [24-site example](bridge.md#when-the-label-arrives-before-encoding) counts clean inputs after a loss. The [preview tradeoff](../science/preview.md) prices this placement for long storage.
- **Go straight to the delayed-record result.** Read the [model](../science/model.md), [converse](../science/converse.md), [construction](../science/construction.md) and [long-storage proof](../science/rates.md). For a prescribed duration, continue to the [exact rate](../science/finite.md) and [measurement schedule](../science/schedule.md).
- **Check a small instance.** The [verification guide](../verification/README.md) tests recovery of entanglement across repeated losses. The [references](../references/README.md) place the capacity question alongside prior work.

## An example at 10% loss

Suppose the array can measure 0.05 bits per site between rounds and send 0.4 bits per site once at readout. In the long-storage limit the measured block can occupy half the array. It stores 0.8 logical qubits per active site. The rest uses a reserve and stores 0.4 logical qubits per site, counting the reserve. The combined rate approaches **0.6 logical qubits per site**.

Doubling only the final message allowance leaves this rate unchanged. The measurement cap still limits the recorded block. Doubling both allowances brings the rate to 0.8. These are asymptotic rates for independent losses, prompt loss flags and ideal operations, with room left for fluctuations at finite width.
