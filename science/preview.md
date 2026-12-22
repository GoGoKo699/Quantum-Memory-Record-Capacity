# How many bits of advance warning does a quantum memory need?

A correctable loss can leave a mixed qubit behind. A controller that knows something about the **next** loss can place residual qubits where they are likely to disappear. How precise must its forecast be?

At loss probability $`p=1/4`$ and storage rate $`K=1/2`$ the exact cost in bits per physical site per round is

```math
\begin{aligned}
B_*&=h(1/4)-1/4-(3/4)h(1/6)\\
   &=0.073761308222867\ldots .
\end{aligned}
```

Here $`h`$ is binary entropy. A label designates a quarter of the sites as a reserve that absorbs half the losses. The remaining sites lose one qubit in six. The [equality argument](#what-an-optimal-preview-reveals) shows why even an encoder with no designated reserve must reproduce this split in an averaged sense.

## When the forecast arrives

Keep the array, independent losses and full-register test of the [storage model](model.md). Remove the measurements and final message. Before each round, including the first, a monitor compresses the upcoming mask $`E`$ to one of at most $`2^{nB}`$ labels. The label may use the past masks and independent coins. The monitor sees no quantum data. The memory rearranges and encodes using the label. After loss the full mask is public and each vacancy gets a zero.

Start with $`k`$ unknown qubits and $`n-k`$ zeros. All $`n`$ sites face independent loss probability $`0\lt p\lt 1/2`$ afresh each round. Between losses only array unitaries are allowed. There is no protected quantum register, measurement, occupied-site reset or discard. Classical computation and fixed tables are free. The final decoder reads out the logical register. Require vanishing entanglement infidelity on all trials combined as $`n,T\to\infty`$ with $`\log T=o(n)`$. Rates are limiting rates, allowing rounding and arbitrarily small slack. All logarithms are base two.

[Predictive Erasure Memory](https://github.com/GoGoKo699/Predictive-Erasure-Memory) treats a record as a partition of future events. Here each cell gives a posterior law on an entire mask. The [three-label example](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md#three-labels-on-eight-sites) shows why a label need not name a fixed-size reserve. The single-survivor concurrence law there uses a different physical interface and score.

## The storage curve

Let $`B_p(K)`$ be the infimum preview rate for storing $`K`$ logical qubits per site. The [zero-preview construction](rates.md) suffices for $`K\le 1/2-p`$. Rates above $`1-p`$ exceed the mean number of survivors per site. For the intervening range write

```math
d=1-p-K,\qquad d_*=\frac{1-\sqrt{1-2p}}{2}.
```

The exact cost is

```math
B_p(K)=h(p)-(1-s)h(a)-s h(b).
```

Here $`a`$ is the **active loss probability** in this proof. The delayed-record model uses the same letter for its single-round benchmark.

| Range | Reserve fraction $`s`$ | Active loss $`a`$ | Reserve loss $`b`$ |
| --- | --- | --- | --- |
| $`d_*\le d\le 1/2`$ | $`d`$ | $`p/[2(1-d)]`$ | $`p/(2d)`$ |
| $`0\le d\lt d_*`$ | $`(p-d)/(1-2d)`$ | $`d`$ | $`1-d`$ |

In the second range the cost is simply $`h(p)-h(d)`$. Let $`M`$ indicate a loss and $`P`$ indicate reserve membership at one site. The table defines a joint law with $`\Pr(P=1)=s`$ and conditional loss probabilities $`a,b`$. Then

```math
\begin{aligned}
(1-s)a+sb&=p,\\
(1-s)(1-2a)&=K,\\
\Pr(M\ne P)&=(1-s)a+s(1-b)=d .
\end{aligned}
```

The forecast costs $`I(M;P)`$. In the first range exactly half the losses hit the reserve. In the second, the binary Hamming rate-distortion solution $`b=1-a`$ becomes feasible. Indeed $`sb-p/2=[p-2d(1-d)]/[2(1-2d)]`$ is then positive. At $`p=1/4`$ this change occurs at $`K=0.603553\ldots`$.

## How the reserve renews itself

Consider an interior rate $`1/2-p\lt K\lt1-p`$ and set $`c=(1-s)a`$. Use $`m=\lfloor(1-s)n\rfloor`$ active sites with $`\ell=\lceil(c+\eta)n\rceil`$ checks of each type for small fixed $`\eta\gt0`$. The [binary CSS construction](construction.md) stores $`m-2\ell`$ qubits. The other $`n-m`$ wires can hold arbitrary residual states.

Suppose a round loses $`w`$ sites, $`e`$ of them active. For a good active mask the survivor unitary separates the logical register, $`e`$ mixed outputs and $`2(\ell-e)`$ pure outputs after converting plus states to zeros. The $`w`$ refills bring the clean count to

```math
2\ell-2e+w\ \ge\ 2\ell\qquad\text{if } w\ge 2e .
```

This supplies all the clean inputs for re-encoding. Swaps place the data, zeros and residuals according to the next label. No step assumes a surviving reserve qubit is clean.

### Covering the masks

For each label draw a uniform permutation of the array and an independent pair of orthogonal CSS check spaces. Fix a particular mask of typical weight $`|w/n-p|\le\epsilon`$. Ask that the placement put

```math
e=\min\{\lfloor cn\rfloor,\lfloor w/2\rfloor\}
```

losses in the active block. Both block sizes admit these counts for sufficiently small $`\epsilon`$ because $`0\lt a,b\lt1`$. The [rank bound](construction.md#a-single-code-for-the-whole-run) and uniform permutation give a success probability at least

```math
(1-2^{1+e-\ell})
\frac{\binom m e\binom{n-m}{w-e}}{\binom n w}.
```

Counting designs for a **fixed mask** matters. After a controller chooses a label, its active losses need not be uniform. The binomial estimate $`\log\binom N j=Nh(j/N)+O(\log N)`$ gives an exponent per site of $`-B_p(K)+O(\epsilon)+o(1)`$ for this lower bound.

For any fixed excess preview rate, choose $`\epsilon`$ small enough. Independent labels then miss the fixed mask with probability at most $`\exp(-2^{\Omega(n)})`$. A union bound over at most $`2^n`$ masks supplies a fixed codebook covering every typical mask. Send the first working label or a default if none works. For fixed margins, all-trial infidelity is at most $`2T\exp(-2\epsilon^2 n)`$ by Hoeffding's inequality. On every covered history recovery is exact, including against a reference.

Take the large-width limit, then shrink the margins. At $`K=1-p`$ index all typical masks at limiting cost $`h(p)`$ and route the data onto survivors with slack. With an exact positive preview cap one may approach the desired rate from below. The cost is continuous and strictly increasing above the zero-cost range, as follows by differentiating the two formulas. In the first range the derivative with respect to the storage rate is the logarithm of the ratio of the active survival probability to the reserve survival probability.

### Smaller tables at fixed slack

An array-wide search may be exponential. Instead take a small $`0\lt\alpha\lt\min\{c,s(1-b)\}`$. For a large constant block size $`l`$ use the same placement count without the rank test, requiring $`\lfloor(c-\alpha)l\rfloor`$ active losses on each typical local mask. Choose the local tolerance smaller than $`s(1-b)-\alpha`$ and small enough for both block counts. Use a fixed default placement on atypical blocks. The rate penalty can be made arbitrarily small by choosing $`\alpha`$ small, then the tolerance small, then $`l`$ large. The local table can be found once by finite search.

Concatenate indices for the disjoint blocks. Take $`l`$ so large that the atypical probability is below $`\alpha/4`$. Except with exponentially small probability, fewer than $`3\alpha/8`$ of the blocks are atypical by independence. Even charging a full block of active losses for each exception, total active losses are at most $`(c-\alpha/2)n`$ for large $`n`$. The final partial block and rounding of block sizes cost $`O(l+n/l)`$ sites, absorbed in the slack. Total losses are at least $`(p-\alpha/2)n`$ except with exponentially small probability. Since $`2c\le p`$, the refill test holds.

Use one CSS code across **all** active sites, with $`\lceil cn\rceil`$ checks of each type. Placements are chosen independently of the code. Average the fixed-mask rank bound over the resulting masks to obtain a fixed code with exponentially small failure probability. Lookup and dense elimination now take polynomial time in $`n`$ for fixed slack. The argument does not efficiently certify the chosen code or bound table size uniformly as slack vanishes.

## Two possible losses

Why can't a more general unitary use fewer bits? The obstacle is that one preview may have to support many different erasures. A [survivor overlap bound](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/blob/80e01317d45c7bb7538228cab5504939a157ad84/science/model.md) compares two possible masks. For a reusable memory we need to keep track of how much entropy can fit on their common survivors **given the systems already lost**.

At a fixed time condition on the available classical history $`L`$, including past masks, current and past labels and independent coins. Start with $`k`$ Bell pairs against a reference $`R`$. Keep all earlier lost systems in an inaccessible register $`G`$ for the proof. The pre-loss state on $`RAG`$ is pure and the same for any two masks $`E,F`$ consistent with $`L`$. A set also denotes its quantum registers. Write $`C_E=E^c`$, $`D=C_E\cap C_F`$ and $`\delta_E=I(R;GE)`$. Purity gives $`S(C_E)=k+S(GE)-\delta_E`$.

**Common survivors (1).** For any such masks,

```math
\begin{aligned}
 S(D\mid GE)
 &= S(R(F\setminus E))-S(GE)\\
 &\ge k+S(F\setminus E)-\delta_F-S(GE)\\
 &\ge 2k-|D|-\delta_E-\delta_F .
\end{aligned}
```

The first inequality uses $`I(R;F\setminus E)\le\delta_F`$. For the second, $`C_E`$ is the disjoint union of $`D`$ and $`F\setminus E`$, so $`S(F\setminus E)\ge S(C_E)-|D|`$. The [two-label obstruction](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md#why-two-labels-fail) uses the exact disjoint case.

## Accounting for lost entropy

**Error at a cut (2).** With $`J_{\mathrm{out}}`$ the coherent information of the final decoded output and $`\varepsilon_n`$ the all-trial infidelity, at every round we have

```math
\begin{aligned}
0\le\mathbb E\delta_E&\le k-J_{\mathrm{out}}\\
&\le h(\varepsilon_n)+2k\varepsilon_n=o(n).
\end{aligned}
```

Indeed $`\delta_E=k+S(R\mid C_E)`$ on each history. From the survivors and the classical history including this mask one can simulate the rest of storage. Use data processing followed by the [Bell twirl bound](converse.md#finite-bounds). This also gives $`k\le\mathbb E|C_E|+o(n)`$. Averaging (2) over time costs no factor of $`T`$.

**Two draws from one posterior.** Choose any order of sites fixed by $`L`$. Draw $`E,F`$ one site at a time. At site $`i`$ let $`q,r`$ denote the conditional loss probabilities given each mask's **own** earlier bits. For a fresh uniform draw on the unit interval put one loss event at the left end and one at the right. They overlap with probability $`z=\max(0,q+r-1)`$. Common survival has probability $`1-q-r+z`$. This produces the correct marginal laws even when the label correlates the sites. The coupling gives no additional information to the controller.

Write $`E_{\lt i}`$ for the earlier sites lost under $`E`$ and set

```math
\begin{aligned}
x&=\tfrac12[1-S(A_i\mid G A_{E_{\lt i}})],\\
y&=\tfrac12[1-S(A_i\mid G A_{F_{\lt i}})] .
\end{aligned}
```

These weights lie in $`[0,1]`$ by the qubit entropy bounds. From now on average over the history, both draws, a uniform round and a uniform site, omitting the site average for whole-array quantities.

**Entropy over time (3).** Let $`g_t`$ be the entropy of all lost systems just after round $`t`$ on a given history. Unitaries and pure refills preserve it until the next loss. The chain rule along the lost sites gives

```math
g_t-g_{t-1}=S(A_E\mid G)=\sum_{i\in E}(1-2x_i).
```

Here $`x_i`$ is fixed before its loss bit is sampled. Since $`g_t\le n+k`$ by purity and the mean loss fraction is $`p`$, telescoping yields

```math
\begin{aligned}
\mathbb E(qx)=\mathbb E(ry)
 &=\frac p2-\frac{\mathbb E(g_T-g_0)}{2nT}\\
 &=\frac p2+o(1).
\end{aligned}
```

**Entropy on the common sites (4).** By strong subadditivity, $`S(D\mid GE)\le\sum_{i\in D}(1-2x_i)`$. Indeed each chain term conditions on all of $`E`$ and the earlier sites of $`D`$. Apply (1) to get

```math
\sum_{i\in D}x_i\le |D|-k+(\delta_E+\delta_F)/2 .
```

The same bound holds with $`y_i`$. Average the two and use (2) and $`\mathbb E|D|/n=1-2p+\mathbb E z`$. This gives

```math
\begin{aligned}
 W&=(1-q-r+z)(x+y)/2-z,\\
 \mathbb E W&\le 1-2p-K+o(1)=d-p+o(1).
\end{aligned}
```

These two entropy bounds hold for any sequential coupling preserving each conditional marginal, with its corresponding overlap $`z`$.

## The price of a label

For the minimal overlap above, use [the bitwise inequality (5)](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md#the-bitwise-inequality). With $`D_a`$ the binary relative entropy from parameter $`a`$, set

```math
\gamma=\log\frac{b(1-b)}{a(1-a)},\qquad
\tau=\log\frac{1-a}{1-b}.
```

Both are nonnegative for the interior parameters in the table. The inequality reads

```math
D_a(q)+D_a(r)\ge\gamma(qx+ry)-2\tau W .
```

It follows by checking the four vertices in $`x,y`$. At the all-one vertex the slack is $`D_b(q)+D_b(r)`$. In the lower triangle $`q+r\le1`$ the mixed vertices have gap at least $`-\log(1-(b-a)^2)`$. In the upper triangle the all-one vertex maximizes the right side. This also locates the equality cases used below.

The preview removes at most $`nB`$ bits from the independent mask entropy. The classical chain rule gives the remaining entropy per site as $`\mathbb E h(q)`$. Averaging (5) and using (3) and (4) gives the [preview bound (6)](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/11af06bde8a2f28fcf03e9fe5461f40981454e2e/science/preview.md#the-preview-rate),

```math
\begin{aligned}
 B&\ge h(p)-\mathbb E h(q)\\
  &=\mathbb E D_a(q)-D_a(p)\\
  &\ge\gamma p/2+\tau(p-d)-D_a(p)-o(1).
\end{aligned}
```

Since $`s(2b-1)=p-d`$ and $`\gamma(sb-p/2)=0`$, the limiting lower bound is $`sD_a(b)-D_a(p)`$. Expanding gives precisely the cost in the table. At $`d=0`$ use (6) with $`b=1-a`$ and send $`a`$ down to zero after the large-width limit to get $`h(p)`$. At $`d=1/2`$ the lower bound is zero.

## What an optimal preview reveals

Suppose $`p=1/4`$, $`K=1/2`$ and the limiting preview rate is $`B_*`$. Even for an arbitrary protocol, the information available before loss identifies a set $`J=J(L)`$ with

```math
\begin{aligned}
 \mathbb E\left|\,|J|-n/4\right|&=o(n),\\
 \mathbb E D(P_{E\mid L}\Vert Q_J)&=o(n),\\
 \mathbb E S(G A_J)&=o(n).
\end{aligned}
```

Here $`D`$ in the middle line denotes classical relative entropy and $`Q_J`$ is the product law with loss probabilities $`1/2`$ on $`J`$ and $`1/6`$ elsewhere. The last line describes where the memory keeps the purification of its old losses. These conclusions hold in entropy per site averaged over rounds and histories. Sublinear deviations may remain, and whole-block trace distance need not vanish.

### From equality to two types of site

At $`a=1/6`$ and $`b=1/2`$ the slack in (5) vanishes only at

```math
(q,r,x,y)=(a,a,0,0)\quad\text{or}\quad(b,b,1,1).
```

The mixed vertices have strictly positive slack, and the other two vanish at distinct probability pairs. Optimality in (6) forces mean slack $`o(1)`$. By compactness the mean distance to these two points goes to zero. We must still show that the site type can be predicted without seeing the earlier bits of this mask.

### Getting rid of the unknown prefix

Use a second coupling. Keep $`z_0=\max(0,q+r-1)`$ on $`[1/12,1/4]^2`$ and elsewhere take $`z=(1-\eta)z_0+\eta qr`$ for small fixed $`\eta\gt0`$. Equation (4) still holds. At $`x=y=1`$ the slack of (5) does not change. At the three other vertices its decrease is at most $`2\tau\eta`$. Their original gaps have strictly positive minima outside the open square, including the boundary. Thus for small enough $`\eta`$ the same inequality holds and the same two-point concentration follows, applying compactness on each closed region separately.

Now each pair of draws has absolute conditional correlation at most $`\rho=\max(1/3,1-\eta)\lt1`$ whenever both variances are positive. Inside the square this follows from the disjoint-draw correlation magnitude $`\sqrt{qr/[(1-q)(1-r)]}`$. Elsewhere mixing with independent draws scales covariance by $`1-\eta`$.

Fix $`L,i`$. The variables $`x,y`$ are the same function of the two prefixes. Reveal the coupled prefixes in order and take the martingales of conditional expectations of $`x,y`$. Each conditional expectation uses only its own prefix because its future transition marginals ignore the other history. Distinct-time increments are orthogonal. At equal times each increment is a centered function of one new bit. Their conditional covariance is at most $`\rho`$ times the product of conditional standard deviations, including the zero-variance case. Summing and applying Cauchy–Schwarz bounds covariance by $`\rho`$ times the common variance. Hence

```math
\mathbb E[(x-y)^2\mid L,i]
\ge 2(1-\rho)\mathrm{Var}(x\mid L,i).
```

The left side vanishes in mean. Thus $`x`$ approaches its conditional mean in mean square. Since $`x`$ also approaches zero or one, thresholding that mean at $`1/2`$ predicts its type with vanishing average error. Let $`J`$ consist of the sites classified high. Then $`q`$ approaches $`a+(b-a)1_{i\in J}`$ in mean absolute deviation. Binary divergence to either fixed parameter is bounded and continuous, so its mean vanishes. The relative entropy chain rule gives the middle claim. For the size claim, the conditional mean mask weight differs from $`an+(b-a)|J|`$ by $`o(n)`$ in mean. It also differs from $`np`$ by at most $`O(\sqrt n)`$ in mean by conditional Jensen and the binomial variance.

### The quantum state on those sites

Order $`J`$ first, which is allowed since it depends only on $`L`$. The relative entropy claim is invariant under this change. Its chain rule and strict positivity of binary divergence away from the target force the new conditional probabilities to approach the same site types in mean. Reapply (5) in this order to conclude that $`x_i`$ is near one on $`J`$ in the same averaged sense. The entropy chain rule on $`J`$ conditions on every earlier site there. Strong subadditivity therefore gives

```math
\begin{aligned}
\mathbb E S(A_J\mid G)
 &\le \mathbb E\sum_{i\in J}(1-2x_i)\\
 &=-\mathbb E|J|+o(n).
\end{aligned}
```

At the preceding cut, $`g_t=S(C_E)-k+\delta_E`$. By (2) and the clean start, $`\mathbb E S(G)\le (1-p-K)n+o(n)`$. Adding gives the last claim. The reserve emerges from the equality conditions, without imposing a block layout on the encoder.

[Calculate the cost or invert the curve](../verification/README.md#preview-cost) · [Science guide](README.md)
