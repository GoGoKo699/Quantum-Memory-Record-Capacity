# Two views of the same erasures

A private measurement can move entropy out of the array *conditional on its outcome*. An observer who sees only the loss locations sees a dephasing channel. Accounting for both observers gives separate limits on the stream of outcomes and on the single message at readout.

## Finite bounds

Use the [storage model](model.md) with $`n`$ sites, $`k`$ logical qubits and $`T\ge 1`$ independent loss rounds. Each site is lost with probability $`0\lt p\lt 1/2`$ and replaced by a pure zero. Write

```math
r=1-p,\qquad a=1-2p,\qquad u=1-r^{T-1}.
```

Let $`M_t`$ be loss mask $`t`$ and $`Y_t`$ the raw outcomes in the interval after that loss. There are $`T-1`$ intervals. Write $`M`$ and $`Y`$ for the complete strings. Each interval produces at most $`b=\lfloor\beta n\rfloor`$ bits. Before readout the controller sees only masks. The decoder receives the array, all masks and a classical message $`W`$ with at most $`2^L`$ values, where $`L=\lfloor\lambda n\rfloor`$.

Entangle the input maximally with a reference $`R`$. For the decoded output $`B`$, let $`J=-S(R\mid B)`$ in bits. Every protocol obeys

```math
\begin{aligned}
J &\le an,\\
(1+u)J &\le a\left(n+\frac{b}{p}u\right),\\
(1+u)J &\le an+(1-p r^{T-1})L .
\end{aligned}
```

We also give a tighter finite message bound below. The [exact fixed-duration theorem](finite.md) goes further by coupling the two histories. All entropies include every trial. If the entanglement infidelity is $`\epsilon`$ and $`k\ge 1`$, then

```math
J\ge k-h_2(\epsilon)-\epsilon\log_2(4^k-1),
```

where $`h_2`$ is the binary entropy. Indeed, average over conjugate Pauli pairs $`P^*\otimes P`$ on $`RB`$. Concavity of conditional entropy can only decrease coherent information under this average. The resulting Bell-diagonal state has uniform output marginal and puts weight $`1-\epsilon`$ on the target Bell vector. Its entropy is bounded by placing the remaining weight uniformly on the other Bell vectors. Thus $`J\ge k-o(n)`$ for vanishing error and $`k\le n`$.

## What a single loss forces

Just before a loss, denote the array by $`A`$. Let $`F`$ contain either the full past masks and outcomes or just the past masks. For an independent random subset $`D`$ keeping each site with probability $`s`$, set

```math
f(s)=\mathbb E_D S(A_D\mid F),\qquad
h(s)=\mathbb E_D S(RA_D\mid F).
```

The expectation treats the subset identity as known. For the actual loss, the survivors have the law of the $`r`$-sample and the lost systems have the complementary $`p`$-sample law. We can reason about both marginals before tracing out the lost sites. Given the new mask, appending pure refills leaves both entropies unchanged.

Both functions are concave. Allow separate retention probabilities at each site. The subset average is affine in each probability, so its second derivative along the common $`s`$ is the sum of mixed derivatives over ordered pairs $`i\ne j`$. For $`f`$ each is the average of $`-I(A_i;A_j\mid A_D F)`$ over sampled *other* sites. For $`h`$ also condition on $`R`$. Strong subadditivity makes each term nonpositive. Interpolate first between $`0`$ and $`r`$ using $`f(0)=0`$, then between $`p`$ and $`1`$, to obtain

```math
f(p)\ge \frac p r f(r),\qquad
r h(r)\ge a h(1)+p h(p).
```

Suppose a view satisfies two inequalities with allowance $`d`$,

```math
h(p)-f(p)\ge J,\qquad f(r)-h(r)\ge J-d.
```

Then $`h(p)\ge (p/r)h(r)+(J-pd)/r`$. Substituting into the second interpolation bound and using $`r^2-p^2=a`$ gives the common recurrence

```math
h(r)\ge r h(1)+\frac p a (J-pd).
```

## Full history and the measurement budget

Include all previous outcomes in $`F`$. From the survivors, mask and history one can simulate the rest of the protocol, including the terminal message. Data processing gives $`f(r)-h(r)\ge J`$. For each history and mask, write $`C`$ for the survivors and $`E`$ for the erased subsystem. Weak monotonicity gives

```math
S(R\mid E)+S(R\mid C)\ge 0.
```

To see this, purify $`RCE`$ by $`P`$ and use $`S(R\mid E)\ge S(R\mid EP)=-S(R\mid C)`$. Averaging gives $`h(p)-f(p)\ge J`$. Hence $`d=0`$.

Let $`H_t`$ be the joint entropy of reference and array just after loss and refill $`t`$, conditional on masks through $`t`$ and outcomes through $`t-1`$. Let $`Q_t`$ be the joint entropy after interval $`t`$, also conditioning on its outcomes. Set $`Q_0`$ to the initial joint entropy. These quantities are nonnegative since the conditioning registers are classical.

An interval can lower the joint entropy by at most the conditional entropy of its outcomes. For a fixed past, collect the instrument into one Kraus operator $`K_y`$ per complete outcome string. The map $`\sum_y |y\rangle\otimes K_y`$ is an isometry. Dephasing the outcome register cannot lower the joint entropy. Conditioning on that register then subtracts its Shannon entropy. This proof also permits immediate adaptive control with at most $`2^b`$ Kraus branches per interval and no uncounted environment. Future masks are independent of the current history, so

```math
H_t-Q_t\le h_t^{\mathrm{raw}}=S(Y_t\mid Y_1,\ldots,Y_{t-1},M)\le b .
```

The common recurrence and the mean number $`rn`$ of surviving qubits give

```math
H_t\ge r Q_{t-1}+\frac{pJ}{a},
\qquad H_t\le rn-J.
```

The upper bound uses $`H_t=h(r)\le f(r)-J`$. Nonnegative $`Q_{t-1}`$ now gives $`J\le an`$. Iterating with $`Q_t\ge H_t-b`$ gives

```math
rn-J\ge H_T\ge \frac{1-r^T}{a}J-\frac{rb}{p}(1-r^{T-1}).
```

Use $`a+1-r^T=r(1+u)`$ to get the measurement bound.

## Masks alone and the terminal message

Now let $`F`$ contain only previous masks. The bound $`h(p)-f(p)\ge J`$ survives this change. Its left side is the average conditional entropy of the reference given the lost systems and public history. Removing previous classical outcomes from the conditioning can only increase that entropy by strong subadditivity.

Let $`C_T`$ be the final array together with all masks before recovery. Data processing bounds the contribution of the classical message by $`L`$ bits.

```math
J\le -S(R\mid C_T W)=-S(R\mid C_T)+I(R;W\mid C_T)
\le -S(R\mid C_T)+L .
```

Here $`I(R;W\mid C_T)\le S(W\mid C_T)\le L`$ because $`W`$ is classical. From any survivor cut and its public history one can generate the marginal on $`C_T`$ without the private outcomes. Every intervening operation is chosen from masks alone. After averaging over its outcome, a nondestructive $`Z`$-basis measurement simply dephases the measured qubit. Data processing therefore gives $`f(r)-h(r)\ge J-L`$ at every loss. This is where withholding all outcome-dependent feedback matters.

Write $`H_t^{\mathrm{masks}}`$ for the post-loss joint entropy given masks alone. Between losses, unitaries preserve this entropy and dephasing cannot decrease it for any fixed mask history. Apply the recurrence with $`d=L`$ from nonnegative initial entropy to get

```math
\frac{1-r^T}{a}(J-pL)\le H_T^{\mathrm{masks}}\le rn-J+L.
```

Rearranging gives the stated message bound.

**Finite refinement.** At loss $`t`$ the full view contains at most $`(t-1)b`$ private bits. Providing them at that cut could raise coherent information by at most that amount. Thus $`d_t=\min\{L,(t-1)b\}`$ works in the recurrence, including $`d_1=0`$ since the encoder creates no private record. With $`d_T`$ also used in the last upper bound, iteration yields

```math
(1+u)J\le an+\frac{a}{r}d_T+
\frac{p^2}{r}\sum_{t=1}^T r^{T-t}d_t.
```

In particular, for $`T\ge 2`$, using only $`d_1=0`$ and $`d_t\le L`$ thereafter reduces the coefficient of $`L`$ to $`1-p r^{T-2}`$. For $`T=1`$ the refinement removes the message term entirely.

## Entropy of the raw record

Return to the full view. The two bounds on $`H_{t+1}`$ imply $`Q_t\le n-J/a`$ before every subsequent loss. Set $`D_*=n-J/a`$. By the chain rule,

```math
\begin{aligned}
S(Y\mid M)&=\sum_{t=1}^{T-1}h_t^{\mathrm{raw}}\\
&\ge \sum_{t=1}^{T-1}(r Q_{t-1}+pJ/a-Q_t)\\
&=\sum_{t=1}^{T-1} p(J/a-Q_{t-1})+Q_0-Q_{T-1}\\
&\ge p(T-1)(2J/a-n)-D_*.
\end{aligned}
```

For vanishing error, $`T\to\infty`$ and $`k/n\to a`$, this forces at least $`(p-o(1))nT`$ bits of raw conditional entropy. A recorder can compute a sufficient correction while the data are stored and discard superseded bits. The [construction](construction.md) uses only one final bit per logical qubit at full rate.

Finally, divide the three finite bounds by $`n`$ and let $`T\to\infty`$. The upper limit of any reliable rate is at most

```math
\min\left\{a,\ \frac a2(1+\beta/p),\ \frac{a+\lambda}{2}\right\}.
```

The converse imposes no growth restriction on $`T`$. The [rate proof](rates.md) matches it for $`\log T=o(n)`$.
