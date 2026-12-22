# Long storage with a bounded final message

Suppose $`T=T_n\to\infty`$ with $`\log T=o(n)`$ in the [storage model](model.md). Write $`a=1-2p`$ and $`r=1-p`$. Then the capacity in logical qubits per physical site is

```math
C=\frac a2\left(1+\min\left\{1,\frac{\beta}{p},\frac{\lambda}{a}\right\}\right).
```

The [converse](converse.md) supplies the upper bound by counting entropy with and without the private record. To attain it we use two separate blocks. The following proof gives failure bounds uniform in the number of rounds. Taking a limit of [fixed-duration capacities](finite.md) alone would leave that requirement unproved.

## The block that uses no record

Give this block $`N`$ sites. Keep the same $`m`$ sites active throughout, and use the remaining sites as an exposed reserve. Initialize the active block with the [binary code](construction.md) of check dimension $`\ell=\lceil(p+\delta)m\rceil`$, for fixed $`0\lt\delta\lt 1/2-p`$. It stores $`m-2\ell`$ logical qubits.

After a good round with $`e`$ losses among the active sites, move the $`e`$ mixed outputs into clean reserve sites by swaps. Earlier parked qubits remain in place until ordinary loss there gives a pure refill. If the reserve would run out, the controller can detect that risk from the masks and stop without ever exceeding width.

With $`G_0=0`$, the number of reserve sites needed after interval $`t`$, until the first failure, has the conditional update

```math
G_t=\mathrm{Bin}(G_{t-1},r)+\mathrm{Bin}(m,p).
```

The two counts concern disjoint sites and are independent given the past. This demand is calculated before checking the current mask for failure. Compare with $`g_0=0`$ and $`g_t=rg_{t-1}+pm=m(1-r^t)`$. Before overflow at most $`N`$ Bernoulli trials enter one update. Hoeffding's inequality bounds the probability of a deviation from the conditional mean exceeding $`\eta N`$ by $`2\exp(-2\eta^2 N)`$. If all updates stay within that tolerance then

```math
|G_t-g_t|\le\eta N\sum_{j=0}^{t-1}r^j\le\eta N/p .
```

We union bound conditional failure probabilities up to the first failure. The last loss needs only decoding. The largest deterministic demand is therefore $`g_{T-1}`$. Choose $`m/N`$ strictly below $`1/2`$ and then choose $`\eta`$ small enough that $`m+g_{T-1}+\eta N/p\le N`$. The probability of overflow is bounded by $`2(T-1)\exp(-2\eta^2 N)`$, in addition to the bad-mask probability bounded in the construction. Taking $`m/N`$ toward $`1/2`$ and $`\delta`$ toward zero gives rate $`a/2`$ on this block.

For fixed $`T`$ we can instead take $`m/N`$ just below $`1/(2-r^{T-1})`$. This proves the sharp no-message rate $`a/(2-r^{T-1})`$ even with zero measurement allowance.

## The block that uses the recorder

Give a fraction $`s`$ of the original $`n`$ sites to this block, rounded down. Use every one as an active site. Set

```math
\theta=\min\{1,\beta/p,\lambda/a\}.
```

For $`\theta\gt0`$ choose $`0\lt s\lt\theta`$. With $`m'=\lfloor sn\rfloor`$ sites the code requires $`k'=m'-2\lceil(p+\delta)m'\rceil`$ final correction bits. They fit since $`as\lt\lambda`$. Each intermediate recovery needs one measurement per active loss. The mean count $`pm'`$ is below $`\lfloor\beta n\rfloor`$ by a linear margin for large $`n`$. Hoeffding's bound gives exponentially small overflow probability in each interval. On overflow or a bad mask, stop before measuring. For $`\theta=0`$, simply omit this block.

## Combining the blocks

Use the remaining sites for the unmeasured block. For fixed strict margins, every nonempty block has linear width. The [code selection bound](construction.md), the reserve estimate and the measurement estimate give total failure probability at most $`K T\exp(-c n)`$ for some positive constants $`K,c`$ independent of $`n,T`$. The decoder returns a fixed output on failure. Every other mask history gives exact recovery for every recorded outcome, also for inputs entangled across the blocks. The half diamond distance is at most the failure probability.

First let $`n`$ grow at fixed slack. Then shrink the slack, taking $`s`$ toward $`\theta`$ and the code rates toward $`a`$. The attainable rate approaches $`sa+(1-s)a/2`$, proving the formula.

## What the final bit buys

At $`\beta\ge p`$ the rate rises from $`a/2`$ to $`a`$ as the delivered bits per site increase from zero to $`a`$. Every two extra delivered bits allow one extra logical qubit in this range. Full rate requires at least one delivered bit per logical qubit asymptotically and the protocol sends at most that many. The [raw conditional entropy bound](converse.md) simultaneously forces at least $`(p-o(1))nT`$ bits of measurement entropy at full rate.

The recorder need only retain a running correction. Which information can be forgotten depends on the intervening masks. Determining the minimum peak working space under a specified streaming model would be a separate question.
