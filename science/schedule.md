# Achieving the fixed-duration bound

A measurement leaves an unknown bit flip on a wire that the encoder uses in place of a zero. The recorder knows the flip. The controller knows only which flips are possible. We choose the next code so that **all possible flips occupy a prescribed subset of sites**. After the next loss, some of the surviving flips act identically on the logical data. The number of independent distinctions left to report is exactly the resource we need to bound.

This page proves achievability for every **fixed** number $`T`$ of loss rounds as $`n\to\infty`$. It uses the [finite converse](finite.md) and the [binary encoding and survivor decoder](construction.md). Every choice of a physical circuit during storage depends only on public masks.

## The schedule and its space cost

Keep $`r=1-p`$, $`a=1-2p`$ and $`\gamma=a/r`$. For a candidate logical rate $`0\lt y\le a`$, define

```math
\begin{aligned}
v&=\min\{y,a\beta/p\},&
x_t&=\min\{\lambda,v(1-\gamma^{t-1})\},\\
M&=y/a,&
c_t&=x_{t+1}/\gamma-x_t\qquad(1\le t\lt T).
\end{aligned}
```

Here all sizes are fractions of the total number of sites. The active block has limiting size $`M`$. After decoding loss $`t`$ the possible logical flips will span at most about $`x_t`$ dimensions per site. In interval $`t`$ we measure about $`c_t`$ mixed wires per site. This adds new unknown flips before loss $`t+1`$.

Since $`x_t`$ increases up to its cap, the equivalent recursion is

```math
x_1=0,\qquad
c_t=\min\{pM,\beta,\lambda/\gamma-x_t\},\qquad
x_{t+1}=\gamma(x_t+c_t).
```

In particular $`c_t`$ is nonincreasing and $`c_t\ge p x_t/a`$, the latter by $`x_{t+1}\ge x_t`$. Let $`G_t`$ be the limiting occupied fraction of the reserve just after interval $`t`$. The desired bookkeeping is

```math
G_0=0,\qquad G_t=rG_{t-1}+pM-c_t.
```

Previously occupied sites remain occupied unless erased. Each new loss in the block requires a reserve zero unless a measured wire takes its place. Since $`pM-c_t`$ is nonnegative and nondecreasing, so is $`G_t`$. The space constraint is therefore

```math
M+G_{T-1}=(2-r^{T-1})M-\sum_{t=1}^{T-1}r^{T-1-t}c_t\le 1 .
```

This is the [finite rate criterion](finite.md). Indeed, substituting the definition of $`c_t`$ telescopes the saving to

```math
a\sum_{t=1}^{T-1}r^{T-1-t}c_t
=r x_T+p^2\sum_{t=2}^{T-1}r^{T-1-t}x_t .
```

We prove that every $`y`$ satisfying this criterion can be approached. For $`T=1`$, the ordinary [single-block construction](construction.md) suffices. If either budget vanishes, all $`c_t`$ vanish and the [unmeasured reserve scheme](rates.md) attains the criterion. Henceforth assume $`T\ge 2`$ and both budgets are positive.

## How a subset limits the next logical flip

Work over $`\mathbb F_2`$. Use a block of $`m`$ sites and two orthogonal check spaces $`U,V`$ of dimension $`\ell`$ each, encoding $`k=m-2\ell`$ qubits. For an erased set $`E`$ write $`S`$ for its complement within the block. A good mask means that both checks project onto all strings on $`E`$. Write $`A_E`$ for the reversible survivor decoder from [the construction](construction.md) and $`P_E`$ for its first $`k`$ rows.

Suppose the physical state before the loss is encoded correctly up to $`X^s`$ with $`s`$ supported on a set $`W`$ of $`w`$ sites. The logical shift after decoding is $`P_E s_S`$. Every $`u\in U`$ is an $`X`$ stabilizer. Its restriction obeys $`P_E u_S=0`$. Indeed, the shift by $`u`$ fixes the encoded all-zero input, and tracing out $`E`$ preserves this invariance under $`u_S`$. A nonzero logical flip would change its decoded logical string.

Let $`U_W`$ be a subspace of $`U`$ supported on $`W`$, of dimension $`\ell_W`$. If its restriction to $`S`$ is injective, the possible logical flips lie in a publicly computable linear space of dimension at most

```math
|W\cap S|-\ell_W .
```

The controller can compute a basis of this space by applying $`P_E`$ to the coordinate vectors of $`W\cap S`$ and taking their span. The recorder separately knows the actual element. This separation lets the next encoder use the entire space without learning any particular outcome.

## Building the next code

Suppose the possible logical shifts after loss $`t`$ span at most $`d`$ dimensions, and we want to measure $`h`$ mixed wires now. The next code will put all $`d+h`$ sources of uncertainty inside $`W`$. We will need this property only for a single independent future mask. Different intervals may use different fixed check spaces.

Split the active block into $`W`$ and its complement $`O`$. Choose independent uniform check spaces $`U_W,U_O`$ there, with dimensions $`\ell_W,\ell_O`$ summing to $`\ell`$. Put $`U=U_W\oplus U_O`$. Inside $`W`$ choose a uniform extension of $`U_W`$ to dimension $`\ell_W+d`$ and choose a complement $`D`$ of $`U_W`$ in that extension. Then $`U_W\oplus D`$ is marginally uniform. We require

```math
d\le k,\qquad h\le\ell,\qquad \ell_W+d+h\le w .
```

Pick $`h`$ coordinate vectors in $`W`$ independent modulo $`U+D`$. They exist by the last inequality. Write $`N`$ for their span. Choose $`V`$ uniformly among the $`\ell`$-dimensional subspaces of $`(U+D)^\perp`$, which has dimension $`m-\ell-d\ge\ell`$. We require $`N\cap V^\perp=\{0\}`$. The probability estimate below ensures this condition and good masks simultaneously.

The space $`D`$ lies in $`V^\perp`$ and is disjoint from $`U`$. Extend it to a complement of $`U`$ in $`V^\perp`$. Pad the public logical shift space to dimension $`d`$. Choose the logical column map $`B`$ as an isomorphism from $`\mathbb F_2^k`$ to that complement, sending the padded space onto $`D`$. Complete the encoder matrix $`C`$ with the $`U`$ columns for plus states and $`\ell`$ zero-input columns, using the chosen basis of $`N`$ for the $`h`$ measured inputs. The intersection condition on $`N`$ permits this completion. Thus old logical uncertainty maps into $`D`$ and new measurement uncertainty into $`N`$. Both are supported on $`W`$. The next decoder uses the same public choice of $`B`$ and restores the original logical coordinates.

### Why the ranks hold

Fix the next mask and put $`e_W=|E\cap W|`$, $`e_O=|E\cap O|`$, $`e=e_W+e_O`$. A uniform $`j`$-dimensional subspace of a binary space of dimension $`s`$ contains a specified nonzero vector with probability at most $`2^{j-s}`$. A specified nonzero functional vanishes on that subspace with probability at most $`2^{-j}`$. Both follow by counting nonzero vectors, using the dual space for the second.

A union bound gives the following failures over the random design.

| Required property | Upper bound on failure probability |
| --- | --- |
| $`U`$ projects onto $`E`$ | $`2^{e_W-\ell_W}+2^{e_O-\ell_O}`$ |
| No nonzero word of $`U+D`$ is supported on $`E`$ | $`2^{e_W+\ell_W+d-w}+2^{e_O+\ell_O-(m-w)}`$ |
| $`V`$ projects onto $`E`$, given the preceding no-support condition | $`2^{e-\ell}`$ |
| $`N\cap V^\perp=\{0\}`$, given the choices before sampling $`V`$ | $`2^{h-\ell}`$ |

For the first row use the coordinate functionals on each erased subset. For the second use the uniform spaces $`U_W\oplus D`$ and $`U_O`$ separately. That row also makes $`U_W`$ injective on survivors. For the third, every nonzero vector supported on $`E`$ defines a nonzero functional on $`(U+D)^\perp`$. Otherwise it would be in $`U+D`$. The same argument applies to every nonzero vector of $`N`$ by its construction. These last two union bounds concern the same random $`V`$ and require no independence.

## Choosing sizes with strict margins

The following choices handle a saturated message budget and the rounding of the measurement count. First multiply $`y,c_t,x_t`$ by $`1-\varepsilon`$ for a fixed $`0\lt\varepsilon\lt 1`$, denoting the scaled values by hats. This leaves slack in the array size and both budgets. Choose $`q=p+\delta\lt 1/2`$ for a sufficiently small fixed $`\delta\gt0`$. Let the actual active fraction be $`\mu=\widehat y/(1-2q)`$. Define padded dimensions and subset sizes, still as fractions of $`n`$, by

```math
\begin{aligned}
\alpha_1&=0,\\
\omega_t&=\max\left\{\frac{\alpha_t+\widehat c_t}{1-q},
                         \frac{\alpha_t}{r-q}\right\}+\delta,\\
\alpha_{t+1}&=(r-q)\omega_t+\delta\qquad(1\le t\lt T).
\end{aligned}
```

As $`\delta\downarrow0`$, $`\alpha_t\to\widehat x_t`$ and $`\omega_t\to(\widehat x_t+\widehat c_t)/r`$. Inductively the first arm of the limiting maximum is at least the second because $`\widehat c_t\ge p\widehat x_t/a`$. The next dimension therefore tends to $`\gamma(\widehat x_t+\widehat c_t)`$ as required.

For finite $`T`$, $`x_t\le y(1-\gamma^{t-1})\lt y`$. Together with $`c_t\le pM`$ this gives $`(x_t+c_t)/r\lt M`$. Thus for small enough $`\delta`$ all subsets and complements have positive linear size, $`\omega_t\lt\mu`$, $`\alpha_t\lt\widehat y`$ and $`\alpha_T\lt\lambda`$. Also $`\widehat c_t\lt p\mu\lt q\mu`$.

Take $`m=\lceil\mu n\rceil`$, $`\ell=\lceil qm\rceil`$ and $`k=m-2\ell`$. In interval $`t`$ use

```math
\begin{aligned}
d&=\lceil\alpha_t n\rceil,& h=h_t&=\lfloor\widehat c_t n\rfloor,\\
w&=\lceil\omega_t n\rceil,& \ell_W&=\lfloor qw\rfloor,\\
&& \ell_O&=\ell-\ell_W .
\end{aligned}
```

The first arm in $`\omega_t`$ gives $`\ell_W+d+h\lt w`$ with linear slack. The second gives $`\ell_W+d\lt r w`$ with linear slack. For a typical mask, each of $`e_W,e_O`$ differs from its mean by at most $`\eta n`$ for a sufficiently small constant $`\eta\gt0`$. Every exponent in the rank table is then negative by a linear margin, using $`p\lt q\lt r`$. Also

```math
|W\cap S|-\ell_W\le \lceil\alpha_{t+1} n\rceil .
```

Atypical masks have exponentially small probability by the binomial tail bound. Averaging the table over masks and designs supplies a fixed design for each interval with exponentially small probability of failure. In particular the mask-independent condition on $`N`$ must hold for such a design, since its violation would fail every trial. Only the orientation of $`B`$ needs to vary with past masks. It affects none of the rank tests.

## Running the memory

Use the same $`m`$ active sites throughout. Initially encode using an ordinary good [CSS block](construction.md) with the dimensions above, and leave all reserve sites in zero states. The logical shift after the first successful decoding is zero, as required by $`\alpha_1=0`$.

After loss $`t\lt T`$, decode on the surviving active sites. On a good mask with $`e`$ active losses this gives the logical register up to its tracked shift, $`\ell-e`$ plus states, $`\ell-e`$ zero outputs possibly carrying unknown flips, and $`e`$ maximally mixed wires. Conditional on the private history the auxiliary outputs factor from the logical register and reference. The next steps use only the mask.

1. Turn the $`e`$ pure refills into plus states. Existing plus states are fixed by bit flips.
2. Measure $`h_t`$ mixed wires in the computational basis. The actual measured bits are their new shifts. If $`e\lt h_t`$, declare failure before measuring.
3. Park the other $`e-h_t`$ mixed wires **and all** $`\ell-e`$ possibly shifted zero outputs by swapping them with clean reserve zeros. This removes every old auxiliary shift from the active block, using exactly $`\ell-h_t`$ reserve sites.
4. Re-encode with the prescribed subset and column map. The only shifts entering this encoder are the pending logical shift and the $`h_t`$ new outcomes.

Step 2 fails with exponentially small probability since $`\widehat c_t\lt p\mu`$. The subset dimension bound proves the inductive claim on the next logical shift. The recorder can propagate the actual vector by the same binary maps without sending anything during storage.

Let $`P_t`$ count parked sites after interval $`t`$, starting at zero. Each parked site is unavailable until a loss there supplies a clean zero. Before the overflow test the demand is

```math
P_t=\mathrm{Bin}(P_{t-1},r)+\ell-h_t ,
```

where the survivor count is binomial conditional on the past. The normalized deterministic trajectory $`g_0=0`$, $`g_t=r g_{t-1}+q\mu-\widehat c_t`$ tends to $`(1-\varepsilon)G_t`$ as $`\delta\downarrow0`$. Consequently $`\mu+g_t\lt1`$ with simultaneous slack for small enough $`\delta`$. Rounding costs $`O(1/n)`$ per interval after normalization. Taking each binomial fluctuation at most $`\eta n`$ keeps the total normalized deviation below $`(\eta+O(1/n))/p`$. Choose $`\eta`$ small enough for the slack. A union bound on conditional tails up to the first failure gives exponentially small overflow probability.

At the last loss decode and stop. The public logical shift space has dimension at most $`\lceil\alpha_T n\rceil\le L`$ for large $`n`$. The recorder sends the coordinates of the actual shift in a fixed public basis, padded to $`L`$ bits. The decoder applies the corresponding logical bit flips.

All rank failures, excess losses, shortfalls and overflows are detected from masks alone. On failure do no further measurements, use a fixed message and return a fixed state. Every trial respects the caps. On all successful histories the channel is exactly the identity, including on entangled inputs. The probability of failure is input independent and exponentially small for fixed $`T`$, so it also bounds the half-diamond error.

Given the check spaces, all public subspace updates, rank checks and basis completions use dense binary elimination with fixed tie-breaking. They take $`O(n^3)`$ binary operations and $`O(n^2)`$ working bits per round. The [binary circuit cost](construction.md) is $`O(n^2)`$ CNOTs with arbitrary pairs available, including the reserve swaps, and $`O(n)`$ Hadamards. The recorder can track the actual shift using $`O(n)`$ bits besides the public matrices. The averaging argument proves existence of suitable check spaces. It does not give an efficient deterministic certification of their bad-mask probabilities.

The rate tends to $`\widehat y`$ at fixed slack. Letting $`\varepsilon\downarrow0`$ proves the fixed-duration claim. This choice of margins uses fixed $`T`$. The [long-storage proof](rates.md) uses a separate construction with uniform control over many rounds.
