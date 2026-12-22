# What can the memory do?

The controller learns **where** qubits disappeared immediately. A separate recorder learns **what** the intervening measurements returned. Only at final readout may the recorder send a message. This distinction lets us price the production of classical data separately from its delivery.

## One experiment

1. Encode $`k\le n`$ unknown qubits into $`n`$ sites with an isometry using pure ancillas. All sites, including any spare ones, face the same losses. There is no initial private record, shared entanglement or protected quantum memory.
2. For each of $`T\ge 1`$ rounds, independently trace out each site with probability $`0\lt p\lt 1/2`$. The loss mask becomes public immediately. Each vacancy is filled with a fresh $`|0\rangle`$. No surviving site can be exchanged for a fresh one.
3. Between losses, allow arbitrary ideal unitaries within the array and at most $`b=\lfloor\beta n\rfloor`$ single-qubit projective measurements in the computational basis per interval. Each measured wire stays in the array in its projected state. The gates, measurements and their order may depend on the public loss history alone. No elective resets, discards or hidden measurement environments are allowed.
4. The recorder sees all masks and outcomes. It may do unlimited private classical processing but cannot signal to storage operations. After the last loss it supplies a single classical message with at most $`2^L`$ values, where $`L=\lfloor\lambda n\rfloor`$. The final decoder has that message, all masks and the final array. It may perform any decoding channel to $`k`$ qubits. There is no other side channel.

The loss process is independent of the input and of all operations. Independent public coins can be conditioned on throughout. No operation has access to the lost quantum systems. There are $`T-1`$ intermediate intervals, with no need to re-encode after the last loss.

**Why a measured wire matters.** A controller may feed the measured wire into a fixed CNOT. Its state can affect the other qubit. The controller cannot read its classical value to select the gate or replace it with a known zero. Averaging over a hidden measurement therefore gives a dephasing operation on the array. A measurement device that automatically returns a clean qubit would change the model.

## Success and limits

Prepare $`k`$ Bell pairs and keep one half of each in an inaccessible reference. Entanglement fidelity is the overlap of the final joint state with the original maximally entangled state, averaged over **all** trials. A rate is achievable if the lower limit of $`k/n`$ is at least that rate and the fidelity tends to one. Capacity is the supremum of achievable rates. The constructions also give vanishing half diamond distance to the identity, so the capacity is unchanged under this stronger criterion.

We keep $`p,\beta,\lambda`$ fixed with nonnegative budgets. Two limits are useful.

- [Fixed horizon](finite.md) holds $`T`$ constant and lets $`n`$ grow.
- [Long storage](rates.md) takes $`T=T_n\to\infty`$ with $`\log T_n=o(n)`$. This permits, for example, a polynomial number of rounds.

For fixed width the probability that at least one round erases the entire array is $`1-(1-p^n)^T`$. On such a history the remaining information is classical and the reference cannot be re-entangled. Thus one cannot fix the width and claim indefinite storage.

All entropies use bits. We write $`r=1-p`$ for the survival probability and $`a=1-2p`$ for the unassisted single-round erasure capacity. Width and classical budgets are charged here. Gate locality, timing, noisy controls, delayed loss identification and the engineering cost of identifying or filling vacancies lie outside this model.
