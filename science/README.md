# How much information must reach readout?

A loss does two things. It removes part of an encoded state and supplies a fresh, pure site. Correcting the loss can still leave a mixed qubit in the surviving array. Every recovery except the last must make room for that qubit.

## What if a label arrives before encoding?

The [preview theorem](preview.md) gives a second way to reuse the array. A monitor sends a compressed forecast of each mask, followed by the full mask after loss. Only vacancies supply zeros. There is no measurement or final message. At 25% loss, 0.0737613082… preview bits per site per round suffice to double the storage rate, and the matching converse applies to arbitrary array unitaries.

The [construction](preview.md#how-the-reserve-renews-itself) uses the same reversible decoder as the delayed-record scheme. The [converse](preview.md#two-possible-losses) compares two masks under one label, since the conditional loss bits may be correlated. The [finite label and information bounds](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md) are proved in Predictive Erasure Memory.

## Read the delayed-record argument

| Question | Where the answer is proved |
| --- | --- |
| What can the controller observe and replace? | [Storage model](model.md) specifies the timing, operations, caps and error criterion. |
| How much entropy must be removed? | [Two entropy views](converse.md) bounds the measurement stream, final message and raw record entropy. |
| Can a circuit reuse a measured qubit with an unknown value? | [Reversible recovery](construction.md) derives the survivor decoder, shift update and code selection bound. |
| How much can survive many rounds? | [Long storage](rates.md) combines a recorded block with a reserve and bounds overflow uniformly in time. |
| What changes at a prescribed duration? | [Fixed-duration capacity](finite.md) couples the two entropy views to give one scalar rate test. |
| How can the circuit meet that test? | [Measurement schedule](schedule.md) confines possible shifts to a subset and adapts the logical basis to past loss locations. |

For long storage, the first four pages give a self-contained route. For fixed duration, use the same model, one-loss inequality and survivor decoder, then read the last two pages. The reserve calculation in the fourth page covers the zero-budget case.

## What is being optimized?

The decoder must recover **the entire register**, including entanglement with an inaccessible reference. The rate is per exposed physical site. Both results take a large-width limit. The [finite checks](../verification/README.md) exercise the operations at small sizes, where capacity alone gives no error estimate.

Two tasks remain separate from these results. If location flags also arrive late, the controller may not know which survivor decoder to apply. If gates are local or noisy, the time and errors of the basis changes matter. The [related work](../references/README.md) places those distinctions in the context of quantum memories and experiments.
