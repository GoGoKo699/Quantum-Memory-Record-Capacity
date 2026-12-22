# Exact capacity for any fixed number of loss rounds

Fix $`T`$ before taking the large-width limit. The two classical budgets can bind at **different times**. Some of the earlier uncertainty disappears when another qubit is lost. The best policy can therefore measure more at the beginning than at the end.

## A scalar test for the rate

Use $`r=1-p`$, $`a=1-2p`$ and $`\gamma=a/r`$. For a candidate rate $`0\le y\le a`$, put

```math
v=\min\{y,a\beta/p\},\qquad
x_t=\min\{\lambda,v(1-\gamma^{t-1})\}.
```

The capacity $`C_T`$ is the unique solution of

```math
(2-r^{T-1})y
= a+r x_T+p^2\sum_{t=2}^{T-1}r^{T-1-t}x_t .
```

An empty sum is zero. Rates satisfying the corresponding $`\le`$ inequality are achievable in the closure. The converse below holds at finite width with decoded coherent information in place of the logical size. The [circuit proof](schedule.md) attains the boundary in the limit.

| Case | Capacity |
| --- | --- |
| One round | $`a`$ |
| Two rounds | $`\min\{a,(a+\min\{a\beta,r\lambda\})/(1+p)\}`$ |
| Either budget zero | $`a/(2-r^{T-1})`$ |
| Full rate for $`T\ge 2`$ | $`a`$ exactly when $`\beta\ge p`$ and $`\lambda\ge a(1-\gamma^{T-1})`$ |

For two rounds, the condition $`y\le a`$ absorbs the additional minimum with $`y`$ in $`v`$. At full rate the required readout grows from $`ap/r`$ per site at two rounds toward $`a`$ for long storage.

**Example with both budgets active.** Let $`T=3`$, $`p=1/5`$, $`\beta=1/10`$ and $`\lambda=1/10`$. Then $`x_2=3/40`$ and $`x_3=1/10`$ at the root. The rate is $`683/1360`$, about 0.5022. The first interval uses 0.1 measurements per site. The second needs only $`7/120`$ per site. The remaining mixed wires wait in a reserve. These are limiting allocations, with slack needed at finite width.

## Why the bounds from the two observers interact

Use the [two entropy views](converse.md) and their one-loss recurrence. Write $`J`$ for decoded coherent information. We need only $`J\ge 0`$. At cut $`t`$ just after loss and refill, let $`A_t`$ and $`B_t`$ denote the joint entropy of the reference and array, given the full classical history and the masks alone, respectively. Let $`j_t`$ be coherent information with masks alone and $`j_t^{\mathrm{full}}`$ its full-history counterpart. Then

```math
J\le j_t^{\mathrm{full}},\qquad
J-j_t\le L,\qquad
j_t^{\mathrm{full}}-j_t\le B_t-A_t .
```

The last inequality follows by expanding the difference. Removing the private record from the conditioning increases the array entropy, so the loss of coherent information is at most the increase in joint entropy. In particular, the allowance at this cut can be smaller than the number of bits delivered at the end.

Use bit units for now. Write $`K=pJ/a`$, $`b'=\min\{b,K\}`$. The full view obeys $`A_1\ge K`$ and $`A_{t+1}\ge r\max\{0,A_t-b\}+K`$. Thus $`A_t\ge F_t`$ for

```math
F_1=K,\qquad F_{t+1}=r(F_t-b')+K .
```

For $`b\ge K`$ this just says $`F_t=K`$. In all cases $`\Delta_t=B_t-F_t\ge 0`$. The allowance $`\min\{L,\Delta_t\}`$ suffices for the masks-only recurrence. Joint entropy in that view cannot decrease between losses. Subtracting the recursion for $`F_t`$ gives

```math
\Delta_{t+1}+\frac{p^2}{a}\min\{L,\Delta_{t+1}\}
\ge r(\Delta_t+b').
```

Start $`z_1=0`$ and use equality to generate $`z_{t+1}`$ from $`z_t`$ in this formula. The left side is strictly increasing, so $`z_t\le\Delta_t`$, and the sequence $`z_t`$ is nondecreasing. Before it reaches $`L`$, the multiplier is $`r/(1+p^2/a)=\gamma`$. Once it reaches $`L`$ it stays at least that large. Consequently

```math
X_t=\min\{L,z_t\}
=\min\{L,(ab'/p)(1-\gamma^{t-1})\}.
```

At the last cut the array entropy given masks is at most $`rn`$. Hence $`B_T\le rn-J+\min\{L,\Delta_T\}`$. Monotonicity of $`z-\min\{L,z\}`$ and the recursion give

```math
\begin{aligned}
rn-J &\ge F_T+z_T-X_T,\\
F_T+z_T &= \frac{1-r^T}{a}J
-\frac{p^2}{a}\sum_{t=1}^T r^{T-t}X_t .
\end{aligned}
```

The second line follows by adding the two equality recursions, starting at $`K`$. Rearrange using $`a+p^2=r^2`$ and $`X_1=0`$. With $`y=J/n`$, $`X_t/n`$ is exactly $`x_t`$ evaluated at $`b/n,L/n`$. Replacing these budgets by $`\beta,\lambda`$ can only increase the right side of the scalar test. Reliable storage has $`J\ge k-o(n)`$, completing the upper bound.

## Why there is exactly one boundary

Use fractions of the whole array again. Set $`M=y/a`$ and, for $`1\le t\lt T`$, let $`c_t=x_{t+1}/\gamma-x_t`$. These are the measurement allocations in the [matching schedule](schedule.md). The identity $`r^2-a=p^2`$ gives

```math
a\sum_{t=1}^{T-1} r^{T-1-t} c_t
=r x_T+p^2\sum_{t=2}^{T-1}r^{T-1-t}x_t .
```

As a function of $`y`$, each $`x_t`$ has slopes between zero and $`1-\gamma^{t-1}`$. Substituting these upper slopes into the right side gives $`1-r^{T-1}`$, since the corresponding $`c_t`$ slopes are $`p/a`$. Thus left minus right in the scalar test increases with slope at least one. It starts negative at zero and is nonnegative at $`a`$, since $`c_t\le pM`$. Equality at $`a`$ requires every $`c_t=p`$, yielding the full-rate conditions above. The one-round case follows directly with $`x_1=0`$.

The [exact calculator](../verification/check_rates.py) solves the piecewise-linear equation using rational arithmetic.
