# How the timing of a record changes memory capacity

[Learning guide](README.md) · [Textbook bridge and worked example](bridge.md) · [Storage model](../science/model.md)

The first **11 milestones** connect one erased qubit to the information available after many rounds. The next **19** follow the entropy of a repeatedly used array. They first price measurements and a late message, then ask how much a preview can save when vacancies are the only source of fresh zeros.

Section numbers refer to [Wilde, arXiv:1106.1445v8](https://arxiv.org/pdf/1106.1445v8). Each milestone links to the project argument it helps explain. The dependencies give a reading order through the capacity arguments.

## Background and preliminaries

### M01 · What does an erasure reveal?

A loss identifies a site and removes its state, including its share of any entanglement. A fresh zero restores the site's availability. The [loss model](../science/model.md) separates that supply of pure qubits from the classical location flag.

Start here · Wilde §§4.3, 24.7.1

### M02 · What counts as successful storage?

Testing halves of Bell pairs exposes a memory that reproduces every basis string but destroys superpositions. The [reliability criterion](../science/model.md) concerns a whole register, including its correlations with an untouched reference.

Uses M01 · Wilde §§3.6, 9.5, 24.1

### M03 · Where do the measurement bits go?

A nondestructive measurement leaves a quantum wire in one of two states and sends a classical label to a recorder. The [controller](../science/model.md) can reuse the wire immediately. Its gate choices depend only on public loss locations.

Uses M01 · Wilde §§4.6.8, 5.3–5.4

### M04 · Why does the observer matter?

For a uniformly random measured bit, the qubit has zero entropy given the outcome and one bit of entropy to someone who lacks the outcome. This distinction motivates the [two histories](../science/converse.md) used throughout the upper bound.

Uses M03 · Wilde §§11.1–11.2, 11.4

### M05 · How does an entropy certify a qubit?

For a Bell pair the joint entropy is zero and a single half has entropy one. Subtracting the joint entropy from the entropy of one half gives one bit of coherent information. The [finite bounds](../science/converse.md) use its decoded value $`J`$ to track a register that may have a small error.

Uses M02, M04 · Wilde §§11.4–11.5

### M06 · What can a later decoder improve?

Processing accessible systems cannot increase their coherent information with the reference. A new classical message can help, but its conditional mutual information with the reference costs at most its bit length. This is the starting point of the [message bound](../science/converse.md).

Uses M03, M05 · Wilde §§11.7, 11.9

### M07 · What can the lost qubits know?

Purify the survivors, losses and reference together. Duality of conditional entropy on a pure state and strong subadditivity give weak monotonicity. This lets the [converse](../science/converse.md) compare what remains in the array with what escapes.

Uses M05–M06 · Wilde §§5.1, 11.4, 11.9

### M08 · Why sample different fractions of the array?

The extra entropy contributed by a site cannot increase when more sites are already included. This consequence of strong subadditivity makes the [average subset entropy](../science/converse.md) concave in the retention probability, even for correlated sites.

Uses M04, M07 · Wilde §11.9, Corollary 11.9.1

### M09 · What can one loss round preserve?

With qubit loss probability $`p`$ below one half, the ordinary erasure channel has quantum capacity $`a=1-2p`$. This [benchmark](../references/README.md) applies when the encoder has no information about the upcoming losses.

Uses M02, M05–M07 · Wilde §24.7.1, Proposition 24.7.1

### M10 · How can a binary circuit protect phases?

Orthogonal binary check spaces give commuting bit and phase checks. A superposition over a linear space encodes a logical basis word. Reversible linear gates propagate bit flips by the same linear map, the property used by the [recorder](../science/construction.md).

Uses M02–M03 · Wilde §§3.3, 24.6

### M11 · What must fit between consecutive rounds?

The controller learns every mask after loss and gets zeros only at vacancies. Track the extra information separately. The [delayed-record model](../science/model.md) allows measurements and one final message. The [preview model](../science/preview.md) supplies a label before each encoding and permits only array unitaries between losses.

Uses M01–M10 · Wilde §§24.1, 24.7.1

## Narrative and innovation

### M12 · What does each loss leave behind?

Evaluate the subset entropies with and without the reference at the lost and surviving fractions. Interpolation gives a [single recurrence](../science/converse.md) relating joint entropy before and after the loss. Its allowance for missing classical information will change with the observer.

Uses M07–M08, M11 · Wilde §§11.7, 11.9

### M13 · What if every past outcome were visible?

With a full history, future recovery can be simulated from the surviving systems and classical history. Combining data processing with weak monotonicity removes the missing-information allowance in the [first view](../science/converse.md).

Uses M06–M07, M12 · Wilde §§11.5, 11.9

### M14 · How much entropy can a measurement interval remove?

Attach a coherent label for the full outcome string and dephase the label. Conditioning on it lowers entropy by at most its Shannon entropy. This [interval bound](../science/converse.md) charges every branch and excludes an extra environment for disposal.

Uses M03–M04, M13 · Wilde §§5.3–5.4, 11.2, 11.4

### M15 · How does a per-interval cap constrain storage?

Iterate the full-history recurrence and compare it with the mean number of surviving qubits. The [first two ceilings](../science/converse.md) separate the ordinary erasure limit from the rate allowed by the measurement budget.

Uses M09, M13–M14 · Wilde §24.7.1

### M16 · Why hide the outcomes a second time?

Averaging over an unread measurement dephases the wire. Since later gates use only masks, this marginal evolves without the private history. The [masks-only argument](../science/converse.md) would fail if operations could depend on earlier outcomes.

Uses M04, M11–M12 · Wilde §§4.6.8, 11.9

### M17 · Why does one final bit matter only once?

Compare the final decoded coherent information with the value before the message is added. The same terminal deficit bounds every earlier cut. In the masks-only view, measurements cannot lower the entropy between losses. Iterating yields the [third ceiling](../science/converse.md).

Uses M06, M12, M16 · Wilde §§11.7, 11.9

### M18 · Can the raw record itself be short?

Sum the entropy reductions needed to keep the array usable. At full rate the [conditional entropy of the raw record](../science/converse.md) is bounded below, to leading order, by $`pnT`$. A short final message must therefore convey a useful function of that history.

Uses M14–M17 · Wilde §§10.2–10.3, 11.4

### M19 · Which loss masks can one code handle?

Both binary check spaces must project onto every string on the lost sites for the [good-mask construction](../science/construction.md). One projection makes the erased label uniform. The other rules out two distinct words in the encoding superposition or its logical alternatives that agree on every survivor.

Uses M10–M11 · Wilde §24.6

### M20 · What does the survivor decoder recover besides the data?

Separate the logical label from the erased string and the remaining superposition. Inverting the [binary map on survivors](../science/construction.md) restores the entire logical state and isolates one mixed qubit for each loss. This identifies the obstacle to reuse.

Uses M02, M19 · Wilde §§4.3, 24.6

### M21 · Can a measured wire fill a zero slot?

Use a clean refill to make a plus state. Reuse a measured wire as a zero with an unknown bit flip. The [four-site example](bridge.md) shows how the next loss either removes the flip or lets it reach both logical qubits.

Uses M03, M10, M20 · Wilde §§3.3–3.4

### M22 · Which bits must reach the decoder?

Restrict the pending shift to survivors and propagate it through their decoder. The [recorder](../science/construction.md) updates the shift with each outcome once and reports just the last logical part. The [finite check](../verification/README.md) tests the resulting coherences branch by branch.

Uses M18, M20–M21 · Wilde §§4.3, 9.5

### M23 · Why can one code last for many rounds?

Count nonzero witnesses to a failed projection and bound the tail of the loss count. The [fixed code](../science/construction.md) obtained by averaging has exponentially small failure per round. Summing over rounds still gives vanishing all-trial error for $`\log T=o(n)`$.

Uses M02, M19–M20 · Wilde §§9.5, 24.6

### M24 · What if the recorder is absent?

Park mixed outputs until ordinary losses supply clean refills there. Compare surviving mixed wires with newly mixed ones in the [reserve recurrence](../science/rates.md). Keeping slightly less than half the array active controls overflow throughout storage.

Uses M11, M20, M23 · Wilde §24.7.1

### M25 · How much does waiting until readout cost?

Choose the fraction of the array that can use measurements and a final message. Give the rest to the reserve scheme. Match this [allocation](../science/rates.md) to the [three ceilings](../science/converse.md) to explain why one final bit per logical qubit suffices at full rate when measurements are plentiful.

Uses M15, M17–M18, M22–M24 · Wilde §§11.7, 24.1

### M26 · Why does a fixed duration change the schedule?

The last loss needs decoding alone. The [finite-duration test](../science/finite.md) tracks how much measurement uncertainty can reach each cut. The [matching schedule](../science/schedule.md) concentrates possible flips on a subset, allowing a later loss to reduce the number of distinctions to report.

Uses M17, M22, M24–M25 · Wilde §§11.7–11.9

### M27 · What makes an early label useful?

Remove measurements and the final message. In the [24-site example](bridge.md#when-the-label-arrives-before-encoding), each active loss needs two fresh inputs for the next encoding. Show why placing at least half the losses in the reserve covers this demand with vacancy refills.

Uses M11, M20, M24 · Wilde §§4.3, 24.6

### M28 · How many placements must a controller distinguish?

Fix a typical mask before sampling placements. Count the placements with the required loss split, then check the code ranks. The [construction](../science/preview.md) covers typical masks with a fixed list of labels. At high storage rates it directs more than half the losses to the reserve.

Uses M19, M23, M27 · Wilde §§9.5, 24.7.1

### M29 · How can one bound a protocol with no named reserve?

Compare two possible masks under one label. Their common survivors must carry enough conditional entropy. Combine this constraint with the change in entropy of past losses over many rounds. The [preview converse](../science/preview.md) converts both bounds into a minimum number of label bits.

Uses M06–M08, M11, M28 · Wilde §§11.7–11.9

### M30 · What must an optimal preview reveal?

At loss probability $`1/4`$, compare the [delayed message](../science/rates.md) sent once with the [preview](../science/preview.md) charged each round. To store half a qubit per site at minimum preview rate, the controller can identify a quarter of the sites with elevated loss probability. Explain why the equality result controls averages per site while leaving room for correlations across the array.

Uses M25–M29 · Wilde §§9.5, 11.7–11.9, 24.7.1
