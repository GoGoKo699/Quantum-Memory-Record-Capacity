# How a late record changes quantum memory capacity

[Learning guide](README.md) · [Textbook bridge and worked example](bridge.md) · [Storage model](../science/model.md)

The first **11 milestones** connect one erased qubit to the information available after many rounds. The next **19** develop the two views of the record, the two ways to reuse the array, and the proof that their rates meet. This gives more space to the part that changes when the same physical sites must work again.

Section numbers refer to [Wilde, arXiv:1106.1445v8](https://arxiv.org/pdf/1106.1445v8). Each milestone links to the project argument it helps explain. The dependencies give a reading order through the two proofs.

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

With qubit loss probability $`p`$ below one half, the ordinary erasure channel has quantum capacity $`a=1-2p`$. This [benchmark](../references/README.md) sets the target for storage when the same array faces another round.

Uses M02, M05–M07 · Wilde §24.7.1, Proposition 24.7.1

### M10 · How can a binary circuit protect phases?

Orthogonal binary check spaces give commuting bit and phase checks. A superposition over a linear space encodes a logical basis word. Reversible linear gates propagate bit flips by the same linear map, the property used by the [recorder](../science/construction.md).

Uses M02–M03 · Wilde §§3.3, 24.6

### M11 · What must fit between consecutive rounds?

At each loss the memory gets the mask and pure refills. The next interval has limited measurements, the occupied sites have no free reset, and the decoder gets one bounded message at the end. Together these rules define the [repeated task](../science/model.md) and explain why a one-round code needs a reuse strategy.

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

### M21 · Can a random bit fill a zero slot?

Use each clean refill to make a plus state. Measure each mixed qubit and reuse its actual state in the encoder. The difference from a clean zero is an unknown bit flip. The [four-site example](bridge.md) follows its path through the next loss.

Uses M03, M10, M20 · Wilde §§3.3–3.4

### M22 · What happens if a flipped site is lost?

Restrict the pending shift to the survivors and propagate it through their decoder. Flips leave plus states unchanged. The new measured bits replace the old mixed-wire labels. The [shift recurrence](../science/construction.md) uses each outcome exactly once.

Uses M10, M20–M21 · Wilde §§3.3, 4.3

### M23 · Which bits must reach the decoder?

The last survivor decoder separates logical flips from auxiliary flips. Sending just the logical part restores every good branch. The [recorder](../science/construction.md) can update a running physical shift with no influence on the gate schedule.

Uses M18, M22 · Wilde §§4.6.8, 24.1

### M24 · How can the mechanism be checked exactly?

The [finite check](../verification/README.md) compares whole density matrices on branches with a specified erasure pattern. Keeping off-diagonal entries tests coherence, while conditioning on one erasure per round leaves the probability of other masks to the rate proof.

Uses M02, M21–M23 · Wilde §9.5

### M25 · How can the same code work for many rounds?

Bound a failed projection by counting possible nonzero witnesses on the lost sites. Combine averaging over codes with a tail bound on mask size. A [fixed code](../science/construction.md) then has exponentially small failure per round, sufficient for subexponentially many rounds.

Uses M19, M24 · Wilde §§14.1–14.3, 24.6

### M26 · What if no message can be sent?

Swap mixed outputs into a reserve and supply clean zeros from it. Losses among those mixed sites replenish the reserve. The [unrecorded construction](../science/construction.md) pays for every occupied site even when it is idle.

Uses M11, M20 · Wilde §24.7.1

### M27 · How much reserve is enough?

Surviving mixed sites accumulate alongside newly mixed sites. The [reserve recurrence](../science/rates.md) contracts deviations from its mean trajectory. Keeping slightly less than half the array active makes overflow unlikely throughout storage.

Uses M25–M26 · Wilde §14.1 for concentration intuition

### M28 · Why does the duration change the answer?

The last loss needs decoding alone. Counting only the preceding reuse intervals gives the [fixed-duration rate without a message](../science/rates.md). It recovers the ordinary capacity at one round and tends to half that value for long storage. With both budgets available, the [fixed-duration bound](../science/finite.md) tracks how much uncertainty could have accumulated by each loss. The [matching schedule](../science/schedule.md) places possible flips on a subset so that later losses reduce the dimension to be reported.

Uses M09, M17, M27 · Wilde §24.7.1

### M29 · How should one divide the array?

Assign a fraction of sites to the recorded block and the rest to the reserve scheme. The [allocation](../science/rates.md) must satisfy both the measurement cap and final message cap. Strict slack keeps budget violations rare, and every failure contributes to the error.

Uses M15, M17, M23, M25, M27 · Wilde §§9.5, 24.1

### M30 · When is waiting until readout enough?

Match the [three ceilings](../science/converse.md) to the [two constructions](../science/rates.md). At full rate a history growing with storage time reduces to one final bit per logical qubit. This conclusion assumes prompt location flags, ideal operations and a reliable recorder. Delaying the location flags would change the [task](../science/model.md).

Uses M15, M17–M18, M23–M29 · Wilde §§24.1, 24.7.1
