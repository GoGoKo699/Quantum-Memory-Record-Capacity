# Recovering the logical qubits without reading the measurements

A good loss mask lets a reversible circuit separate the logical register from one maximally mixed qubit per loss. We can then use the same code again. There are two ways to supply its missing zeros. We can measure the mixed qubits and use their unknown values immediately, or we can leave them alone and draw clean zeros from a reserve.

The [model](model.md) supplies each loss location immediately and a fresh zero at each vacancy. The first scheme sends the decoder at most one bit per logical qubit at the end. The second uses no measurements or message. The [rate proof](rates.md) combines the schemes and bounds the probability of exhausting their resources.

## One block and its good masks

Work over $`\mathbb F_2`$. Let $`U,V`$ be orthogonal subspaces of $`\mathbb F_2^m`$ of dimension $`\ell`$ each, with $`2\ell\lt m`$. They give the $`X`$ and $`Z`$ checks of a Calderbank–Shor–Steane (CSS) code. Set $`k=m-2\ell`$ locally for this block. Choose a matrix $`B`$ whose columns span a complement of $`U`$ in $`V^\perp`$. The encoding is

```math
|x\rangle \longmapsto 2^{-\ell/2}\sum_{v\in U}|Bx+v\rangle,
\qquad x\in\mathbb F_2^k.
```

Use the columns of $`B`$, a basis of $`U`$ and a completion to a basis of $`\mathbb F_2^m`$, in that order, to form an invertible matrix $`C`$. Its reversible circuit acts on the logical input, $`\ell`$ plus states and $`\ell`$ zeros. Each plus state is $`|+\rangle=(|0\rangle+|1\rangle)/\sqrt 2`$.

For a mask $`E`$ of $`e`$ erased sites, let $`S`$ be the surviving sites. A subscript on a vector or matrix restricts its coordinates or rows. Call a mask **good** if both restrictions $`U\to\mathbb F_2^E`$ and $`V\to\mathbb F_2^E`$ are onto. In particular, $`e\le\ell`$.

## A reversible decoder on just the survivors

Choose a linear right inverse $`D:\mathbb F_2^E\to U`$ of the first restriction and a basis matrix $`K`$ for the kernel of that restriction, namely the words of $`U`$ vanishing on $`E`$. In the encoding sum for any fixed $`x`$, write

```math
v=D(w+B_E x)+Kz,\qquad
w\in\mathbb F_2^e,\quad z\in\mathbb F_2^{\ell-e}.
```

This parametrizes $`U`$ once. The lost string is exactly $`w`$. The surviving string is

```math
(B+DB_E)_S x + D_S w + K_S z .
```

The map from $`(x,w,z)`$ to this string is injective. Indeed, a word of $`V^\perp`$ supported on $`E`$ is orthogonal on $`E`$ to every possible binary string there, so it vanishes. The surviving coordinates therefore determine the whole codeword $`Bx+v`$. Its unique decomposition determines $`x`$ and $`v`$, hence $`w`$ and $`z`$.

Complete these $`m-\ell`$ independent columns to a basis on the $`m-e`$ surviving sites. Invert the basis change and order the outputs as $`(x,z,0^{\ell-e},w)`$. Call the binary decoder matrix $`A_E`$. Before tracing the lost sites, its action on the encoded basis state gives

```math
|x\rangle\, |+\rangle^{\otimes(\ell-e)}\, |0\rangle^{\otimes(\ell-e)}
\otimes
2^{-e/2}\sum_w |w\rangle_{\mathrm{mixed}}\,|w\rangle_E .
```

The decoder acts on survivors only, so the partial trace can equally well come first. The last pair of registers is identical for every $`x`$, with no relative phases introduced by the permutation. By linearity, for any joint state of the logical input and a reference, the survivors decode to that same joint state tensored with the displayed plus and zero states and $`I_{2^e}/2^e`$. Each loss has cost one plus state and one zero, and left one mixed qubit.

## Reuse with a private record

After each of the first $`T-1`$ loss rounds, apply the survivor decoder and turn the $`e`$ clean refills into plus states by Hadamards. Measure the $`e`$ mixed outputs nondestructively in the $`Z`$ basis. Use those same measured wires as the last $`e`$ zero inputs to $`C`$. Their actual state is $`|y\rangle`$ for a uniformly random $`e`$-bit string $`y`$. The physical circuit follows the same wiring for every $`y`$.

To see why this works for an arbitrary history, write $`X^s=\bigotimes_i X^{s_i}`$. Condition on the private outcomes for analysis. Immediately before each loss the active block is the original encoded state up to a physical shift $`X^s`$, initially $`s=0`$. Losing sites replaces this shift by $`X^{s_S}`$ on the surviving state, since the factors on $`E`$ disappear under partial trace. An invertible binary map carries a shift to the shift of the same vector under that map. Thus write

```math
A_E s_S=(d_{\mathrm{log}},d_+,d_0,d_{\mathrm{mix}}).
```

The plus states are unchanged by $`X`$. The old shift on the mixed wires leaves their joint marginal maximally mixed and independent of the restored logical state. Their new shift is exactly the measured string $`y`$. In particular, one must use the actual outcome once, without adding the old mixed-wire shift again. The new physical shift is

```math
s'= C\, (d_{\mathrm{log}},0^\ell,d_0,y)^{\mathsf T},
```

where the tuple denotes concatenation into a column. This proves the invariant by induction. All Hadamards act on fresh zeros. No step converts an outstanding bit flip to a phase flip.

At the last loss apply $`A_E`$ and stop. The recorder uses the last mask and the previous shift to send just $`d_{\mathrm{log}}`$, a $`k`$-bit string. Applying $`X^{d_{\mathrm{log}}}`$ on the logical outputs restores the input exactly. There is no final measurement or re-encoding requirement. The recorder can update its shift privately after each interval, or replay the same recurrence at the end. Only the masks affect the gates during storage.

## Reuse with no record

Start with a clean reserve in the same exposed array. After a good mask, decode as before and supply $`e`$ new plus states from the refills. Set the $`e`$ mixed outputs aside and use $`e`$ clean reserve zeros in their place. This can be implemented by swaps with the reserve, keeping the active locations fixed. Re-encoding now restores the original encoded block with no shift. A set-aside qubit occupies its site until a later loss there supplies another zero. In particular, the procedure never discards or resets an occupied site. After the last loss, decode directly without drawing any reserve.

## A single code for the whole run

Fix $`0\lt\delta\lt 1/2-p`$, let $`\ell=\lceil(p+\delta)m\rceil`$ and take $`m`$ large enough that $`2\ell\lt m`$. Choose a uniformly random orthogonal pair of check spaces by choosing $`U`$ uniformly and then choosing $`V`$ uniformly among the $`\ell`$-dimensional subspaces of $`U^\perp`$. The number of possible second choices depends only on the dimensions. By symmetry both marginals are uniform.

For a fixed mask, failure of the first restriction means some nonzero vector supported on $`E`$ belongs to $`U^\perp`$. For any fixed nonzero vector this has probability $`(2^{m-\ell}-1)/(2^m-1)\le 2^{-\ell}`$. A union bound over the vectors and the two check spaces gives

```math
\Pr_{\mathrm{code}}(E\text{ is bad})\le 2^{1+e-\ell}.
```

Set $`e_\star=\lfloor(p+\delta/2)m\rfloor`$. There exists a fixed pair for which at most a fraction $`2^{1+e_\star-\ell}`$ of the size-$`e_\star`$ masks are bad, by averaging. This is a finite selection criterion. One may enumerate pairs and count bad masks of that size, though the search can be exponential. Goodness passes to subsets, so a uniform smaller mask obeys the same bound by first choosing a uniform size-$`e_\star`$ superset. The loss count is binomial and its mask is uniform conditional on the count. Hoeffding's inequality gives the per-round bound

```math
\Pr_{\mathrm{loss}}(\text{bad mask})
\le \exp(-\delta^2 m/2)+2^{1-\delta m/2}.
```

Use the same chosen code each time. A union bound multiplies this probability by at most $`T`$. It vanishes when $`\log T=o(m)`$. In either scheme, a bad mask or insufficient resources trigger a predetermined failure action based entirely on public masks. No trial is thrown out. On the other mask histories every outcome gives exact recovery, including for inputs entangled with a reference. Hence half the diamond distance from the identity is at most the total failure probability.

## Gate and classical costs

Gaussian elimination realizes any invertible binary map on $`s`$ wires using at most $`s(s-1)`$ row additions and $`s-1`$ row swaps. A row addition is one CNOT and each swap costs three CNOTs. Write $`g(s)=s(s-1)+3(s-1)`$ for $`s\ge1`$. With arbitrary pairs available, an intermediate recovery uses at most $`g(m-e)+g(m)`$ CNOTs, plus at most $`3e`$ for reserve swaps in the scheme without a record. Wire order within the block can be folded into the binary maps. Both schemes use $`e`$ Hadamards. Only the recorded scheme measures, using $`e`$ single-qubit measurements. Initial encoding needs $`\ell`$ Hadamards and at most $`g(m)`$ CNOTs. Terminal decoding needs at most $`g(m-e)`$ CNOTs and at most $`k`$ logical bit flips.

Given the chosen code, testing a mask, constructing $`A_E`$ and streaming the gate sequence take $`O(m^3)`$ binary operations and $`O(m^2)`$ working bits by dense elimination. The recorder uses $`O(m^2)`$ binary operations per interval to propagate the shift given the matrices. It retains $`m`$ shift bits between intervals in addition to the public code and schedule. All rank tests, basis completions and wire orders can use fixed tie-breaking on the public data.

For an efficient randomized choice one can sample the orthogonal pair once in expected $`O(m^3)`$ binary operations. Draw a uniform full-rank basis for $`U`$ by rejecting rank-deficient binary matrices, then do the same within a computed basis of $`U^\perp`$ to obtain $`V`$. Both acceptance probabilities are bounded below by $`\prod_{j=1}^{\infty}(1-2^{-j})\gt 0`$. The same per-round bound holds in expectation over this initial choice. By Markov's inequality, except with probability at most the square root of the bound, the chosen code has bad-mask probability at most that square root. This randomized procedure does not certify any particular sample.

## Exact four-site check

The [verification script](../verification/check_recovery.py) takes $`U=V=\langle1111\rangle`$, logical columns $`0011,0101`$ and completing column $`0001`$. It starts with halves of two Bell pairs and traces out one known site in each of three rounds. It compares the full corrected density matrix, including off-diagonal terms, using rational arithmetic.

The script tests both stopping rules directly. One test runs the full reuse circuit three times, then inverts the last encoding. In that last inversion the final measurement bit goes only to an auxiliary wire. Dropping this redundant measurement and re-encoding gives the stopping rule above. The two branches differing only in their last outcome have identical logical corrections and merge into one.

| Check | Three reuse steps | Stop after the third loss |
| --- | ---: | ---: |
| Ordered location histories | 64 | 64 |
| Branches including outcomes | 512 | 256 |
| Branch probability given locations | 1/8 | 1/4 |
| Branches losing a site with a pending shift | 184 | 92 |
| Branches with nonzero logical correction | 288 | 144 |
| Corrected entanglement fidelity on every branch | 1 | 1 |

The check fixes one loss per round. The binomial-mask guarantee comes from the code selection argument above.
