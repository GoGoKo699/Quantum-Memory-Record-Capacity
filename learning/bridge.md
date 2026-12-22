# From one erasure to a reusable memory

[Learning guide](README.md) · [Milestones](milestones.md) · [Model](../science/model.md)

A single erasure can be perfectly correctable and still leave a mixed qubit in the array. The next round makes that qubit important. A decoder can throw it away at the end of a communication task. During storage here, a fresh zero arrives only when a site is lost.

## One textbook and a short route through it

Mark M. Wilde, [*From Classical to Quantum Shannon Theory*](https://arxiv.org/abs/1106.1445v8), version 8, 14 July 2019, is the open draft for the second edition of *Quantum Information Theory*. The links below use that version's PDF page numbers. Start with the last row for the one-round benchmark, then follow the other rows as needed.

| Question | Where to look in Wilde | How the project uses it |
| --- | --- | --- |
| How does loss affect an entangled pair? | §4.3 | Trace out the missing half and identify the mixed wire left behind. |
| What remains after a measurement? | [§§5.3–5.4, pp. 198–200](https://arxiv.org/pdf/1106.1445v8#page=198) | Separate the surviving quantum wire from the recorder's classical label. |
| How do we test storage of unknown states? | [§9.5, p. 280](https://arxiv.org/pdf/1106.1445v8#page=280) and [§24.1, p. 658](https://arxiv.org/pdf/1106.1445v8#page=658) | Keep a reference and test entanglement across the full storage time. |
| What survives a cut through the protocol? | [§§11.4–11.5, pp. 329–333](https://arxiv.org/pdf/1106.1445v8#page=329) and [§§11.7–11.9, pp. 337–356](https://arxiv.org/pdf/1106.1445v8#page=337) | Compare coherent information with and without the private record. |
| How can one protect two kinds of errors? | [§24.6, pp. 671–676](https://arxiv.org/pdf/1106.1445v8#page=671) | Use commuting checks to separate logical qubits from mixed outputs. |
| How much can pass through one erasure round? | [§24.7.1, pp. 677–678](https://arxiv.org/pdf/1106.1445v8#page=677) | Set the input dimension to two and the erasure probability to $`p`$. The capacity is $`a=1-2p`$ when $`0\lt p\lt 1/2`$. |

Wilde's erasure symbol is orthogonal to the data. Here the immediate loss mask carries that flag, so the physical wire can hold a fresh zero. Wilde writes $`H`$ for quantum entropy. The project writes $`S`$ and uses bits throughout. For a reference $`R`$ and decoded output $`B`$, the quantity in Definition 11.5.1 becomes $`J=S(B)-S(RB)`$. Each perfectly restored Bell pair contributes one.

## Follow one outcome through two losses

Use the [four-site code](../science/construction.md) with logical columns 0011 and 0101. Read site strings from left to right. Write the two logical input bits as $`x_1,x_2`$. The encoder has a plus input with basis label $`c`$ and a zero input. With addition modulo two, a branch of the encoded superposition has the four labels

$`\big(c,\ x_2+c,\ x_1+c,\ x_1+x_2+c\big)`$.

**First loss.** Suppose the leftmost site disappears. Call the surviving labels $`u,v,w`$ in their displayed order. The reversible map that produces $`(u+w,v+w,u+v+w)`$ gives $`(x_1,x_2,c)`$. Since the lost qubit held $`c`$, the recovered copy of $`c`$ is maximally mixed. Its joint state with the lost qubit before the trace was a Bell pair independent of $`x_1,x_2`$. Thus the same decoder preserves superpositions of the logical inputs and their entanglement with any reference.

**Reuse.** Prepare a plus state on the refill. Measure the mixed output in the computational basis and put that same wire in the encoder's zero slot. Its random value $`y`$ adds to just the fourth site because the completing column is 0001. The recorder knows $`y`$. The circuit is identical in both branches.

**Second loss.** Two possible masks show why the recorder needs the locations as well as the outcomes.

| Lost site | Logical labels after decoding | Final correction bits |
| --- | --- | --- |
| Leftmost again | $`(x_1+y,x_2+y)`$ | $`(y,y)`$ |
| Rightmost | $`(x_1,x_2)`$ | $`(0,0)`$ |

In the first row both sums used to recover the logical labels contain the shifted last site. For the second row the shifted site has disappeared, and adding the first surviving label to each of the other two recovers the original bits in reverse order. The mask selects the appropriate decoder. At readout the recorder sends the two correction bits. The decoder flips the indicated logical qubits, restoring both even when they share entanglement with a reference.

The [exact check](../verification/README.md) follows three losses and tests all four possible locations each time. The worked example explains why a flip can disappear or affect both outputs. The [general decoder](../science/construction.md) proves the shift rule on every supported mask.

## What changes over many rounds?

**The upper bound takes two views.** With the full classical history, conditioning on a fresh label can remove at most its entropy from the joint entropy of array and reference. With only the masks, unread measurements dephase their wires and the joint entropy cannot decrease between losses. The [converse](../science/converse.md) uses strong subadditivity to interpolate between random lost and surviving subsets. Iterating the resulting inequality in both views charges the measurement stream and the terminal message separately.

**The construction has two ways to reuse a site.** The recorded block propagates unknown bit flips and reports only the logical ones. A second block parks mixed qubits in a reserve until ordinary losses supply clean refills there. The [rate proof](../science/rates.md) uses concentration bounds to keep the reserve and per-interval measurements within budget. It combines the two blocks in the proportions the converse permits.

**A shorter run changes the allocation.** In the example a later loss can erase a pending flip. In a larger code many distinct strings of pending flips can induce the same correction. The [finite-duration construction](../science/schedule.md) deliberately places them on a subset of sites. Its [rate equation](../science/finite.md) shows how many distinctions survive each round.

**The order of limits matters.** At fixed width a round that erases every site eventually occurs with probability one. The matched long-storage rate takes width $`n`$ and duration $`T`$ to infinity with $`\log T=o(n)`$. Every trial counts. The [references](../references/README.md) distinguish the textbook ingredients from the project's repeated-storage result and its assumptions.

## When the label arrives before encoding

Now remove the measurements and the final message. Give the controller a label for the upcoming loss pattern, then reveal the whole pattern immediately after the loss. A label can identify a placement even if it leaves many possible patterns.

Consider 24 sites with exactly six losses. Suppose a label identifies three groups of six active sites, each about to lose one site, and a six-site reserve about to lose three. The controller can move any six residual wires into the reserve by swaps. Each active group uses four logical qubits and two zeros for a six-site code. As in the four-site example, the code superposes a word and its complement. For four data bits the word consists of those bits, their parity and a final zero.

Within each basis word, even parity fixes the missing bit. The last bit of the reconstructed word says whether to undo the complement. The [survivor decoder](../science/construction.md) can thus output the four logical qubits and a wire holding the missing basis label. This wire forms a Bell pair with the erased wire, independent of the data. Tracing out the loss leaves one maximally mixed qubit.

| After recovery | Wires |
| --- | ---: |
| Restored logical qubits | 12 |
| New mixed outputs | 3 |
| Surviving reserve wires | 3 |
| Zeros from vacancies | 6 |

There are exactly enough zeros to repeat the encoding. The six unrestricted wires can move to whichever reserve the next label selects. The controller learns the precise loss positions only when decoding.

This count illustrates one favorable pattern. The [preview theorem](../science/preview.md) handles independent losses with probability $`1/4`$ by using large blocks with slack. At storage rate $`1/2`$, the limiting loss probabilities are $`1/6`$ on the active three quarters and $`1/2`$ on the reserve quarter. At the optimum, the label costs the reduction in uncertainty per site, with $`h`$ denoting binary entropy.

```math
h(1/4)-\tfrac34 h(1/6)-\tfrac14
\approx 0.0737613.
```

The proof uses the conditional entropy inequalities in Wilde to compare two possible loss patterns under the same encoding. Tracking the entropy left by earlier losses makes this comparison strong enough to price the label even for a protocol with no explicit reserve.
