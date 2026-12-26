# Can singles steer the telescope to better pairs?

Suppose the receiver measures many photons individually, finds what looks like a quiet stretch of the exposure, then chooses its pairs there. It might even compare photons from two distant stretches where the image appears to have returned to the same position. We allow all these choices.

The [bounded-speed experiment and adjacent-pair strategy](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/9d61a46619794cfe507d77311c5bc59eb4010859/science/pair-budget.md) give success $`1-e^{-P/N}/2+o(1)`$ for a cap of $`P`$ pairs. Here we prove that no adaptive strategy improves this limit. The key is to control how often an earlier measurement can help the receiver interpret a later one.

## A different motion model

Use the same [Gaussian packets and group measurements](model.md) with amplitude $`x=c/(2\sigma)`$, where $`\sigma`$ is the intensity standard deviation. Make three changes to the Brownian experiment.

- A deterministic centroid $`c`$ with fixed Lipschitz bound $`L\gt0`$ is chosen before the $`N`$ independent uniform times on $`[0,1]`$. The receiver knows all the times. Take the worst **common** path after averaging the equal-prior success over times and outcomes.
- Under $`u=0`$ each photon comes from the centroid. Under $`u=1`$ add independent fair displacements $`\pm1/\sqrt N`$ in amplitude units, giving physical separation $`4\sigma/\sqrt N`$.
- Each measurement retires one or two previously untouched photons. Only classical information, including random bits, passes between measurements. At most $`P\le\lfloor N/2\rfloor`$ pairs can be used along any history.

For $`P=\lfloor N/4\rfloor`$ the limit is $`1-e^{-1/4}/2\simeq0.610600`$. The [Brownian count model](groups.md) has genuine motion noise on the adjacent-pair scale. Setting its diffusion coefficient to zero would remove a hypothesis used in its converse.

## Hide the path locally

Use one prior under both hypotheses. Fix $`A\ge1`$ and take $`N`$ sufficiently large. In amplitude units interpolate independent signs $`X_j`$ times $`A/\sqrt N`$ on a grid of $`J=\lfloor L\sqrt N/(4\sigma A)\rfloor`$ equal intervals. The physical speed never exceeds $`L`$. The [occupancy estimate](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/9d61a46619794cfe507d77311c5bc59eb4010859/science/pair-budget.md#one-prior-for-both-scenes) gives a schedule-dependent bound $`R`$ on the number of visits to any knot on every history, with $`\mathbb E R=o(N)`$. A visit is a group touching that knot. This allows the visit count to grow.

Fix the times, hypothesis and independent random seed. Pad any early stop with empty actions. Compare the true record law $`F`$ to a law $`G`$ that draws fresh knot signs at every step, preserving their sharing **inside** the chosen group. We compare records after averaging the true path. Conditioning on a particular path and then refreshing it could change the data appreciably.

## Bound the cost of refreshing the signs

At one history, the selected interpolation rows involve a subset $`S`$ of at most four signs. Write $`q_s`$ for the conditional outcome law at sign values $`s`$, averaging fresh emitter labels. Given all knots, the unused inputs still have their product law. Let $`q`$ average $`q_s`$ under the uniform distribution $`U_S`$. We use natural logarithms.

Every $`q_s\le16q`$. For fixed emitter labels, changing knots changes the vector of packet amplitudes by at most $`2\sqrt2 A/\sqrt N`$ in norm. The pure-state overlap for a change $`v`$ is $`e^{-\|v\|^2/2}`$. Measurement affinity is at least this overlap by Cauchy–Schwarz. Joint concavity of affinity allows averaging over labels and signs. Thus the integral of the squared difference of square roots for $`q_s,q`$ is $`O(A^2/N)`$. Factoring the difference of densities yields

```math
\chi^2(q_s\Vert q)
\le 25\int(\sqrt{q_s}-\sqrt q)^2
\le C A^2/N.
```

Densities here can all use the same reference measure $`q`$. This also covers continuous measurements and arbitrarily rare outcomes. For the current posterior $`p`$ on $`S`$, subtract the uniform mixture, apply the triangle inequality in $`L^2(q)`$ to the likelihood ratios minus one, then use Pinsker's inequality. This gives

```math
\begin{aligned}
D\left(\sum_s p_s q_s\,\middle\Vert\, q\right)
&\le (C A^2/N)\|p-U_S\|_1^2\\
&\le (2C A^2/N)D(p\Vert U_S).
\end{aligned}
```

The full transcript $`Y`$ reveals at most $`C A^2`$ nats about all knots $`X`$. Indeed, at each history the expected divergence of $`q_s`$ to the common reference $`q`$ bounds the conditional mutual information. Sum over at most $`N`$ steps.

Apply the [posterior argument](redraw.md#how-often-can-that-information-matter) to the actual adaptive choices. The set $`S_t`$ for step $`t`$ is determined by the earlier record. Conditional Jensen bounds its expected current posterior divergence by the expected **final** posterior divergence on that same set. For each completed record let $`\nu`$ be the final posterior and $`U`$ the product prior. In any fixed knot order,

```math
D(\nu_S\Vert U_S)
\le\sum_{j\in S}\mathbb E_\nu
D(\nu_{j\mid 0,\ldots,j-1}\Vert U_j).
```

The chain rule on the left conditions only on the earlier knots in $`S`$. Conditioning on all earlier knots increases the average divergence by convexity. For the first knot there is no conditioning. Sum first on the realized record. Each term occurs at most $`R`$ times, so the total is at most $`R D(\nu\Vert U)`$. The chain rule for the two transcript laws now gives

```math
D(F\Vert G)
\le \frac{2CA^2 R}{N} I(X;Y)
\le \frac{2C^2 A^4 R}{N}.
```

Average over the common schedule and seed, then use Pinsker. At fixed $`A`$ the total variation cost tends to zero uniformly in the policy. This step permits repeated visits, outcome-dependent ordering and pairs from unrelated intervals. The [finite enumeration](../verification/README.md) checks why the visit factor matters.

## One noisy coordinate per group

In the refreshed experiment, let $`H`$ contain the one or two interpolation rows of the group selected at this history. The packet amplitudes are $`Z/\sqrt N`$, where $`Z=AHX+\sqrt u\,\epsilon`$ and $`\epsilon`$ has independent fair signs. The distribution is invariant under simultaneous sign reversal, with covariance

```math
C_u=A^2HH^{\mathsf T}+uI.
```

For fixed $`A`$ the fourth moment of the norm is bounded uniformly over groups. Apply the [spatial order approximation](limit.md#why-an-arbitrary-measurement-cannot-do-better). The probability outside orders zero and one is at most $`\mathbb E\|Z\|^4/(2N^2)`$ by the conditional Poisson factorial moment. Projecting and normalizing a purification therefore costs $`O_A(N^{-2})`$ in squared Hellinger distance after any measurement. Order zero means all spatial modes are fundamental. Every photon is still present.

Parity removes the cross term. The unnormalized order-one block is $`\mathbb E[e^{-\|Z\|^2/N}ZZ^{\mathsf T}]/N`$, equal to $`C_u/N`$ up to $`O_A(N^{-2})`$ in trace norm. Normalization costs the same order. The resulting approximations commute for both hypotheses, with the remaining mass on order zero.

Write $`\lambda_1\ge\lambda_2`$ for the eigenvalues of $`C_0`$, using only the first for a single. Simulate the diagonal labels by independent counts with means

```math
(\lambda_j+u)/N.
```

Use independent Poisson laws. The zero and single probabilities differ from the diagonal weights by $`O_A(N^{-2})`$, and multiple counts have this total probability, so any fixed response to multiples suffices. A measurement on a diagonal state is a classical randomization of its label using the diagonal entries of the effects.

These bounds hold at every common history. Total variation bounds squared Hellinger distance, so the conditional affinity is at least $`1-C_A/N^2`$ by the Hellinger triangle inequality. Iterated integration gives whole-record affinity at least $`(1-C_A/N^2)^N`$. The total variation cost vanishes. Summing the per-step trace distances for the initial projection would be too coarse.

## Spend a signal count only when a pair is requested

Each interpolation row has squared norm at least $`1/2`$. The largest eigenvalue is therefore at least $`A^2/2`$, even when the selected times are widely separated. Suppress the alternative's signal in that coordinate. The relative entropy cost for the count is bounded by

```math
D\left(\mathrm{Pois}((\lambda_1+1)/N)
\middle\Vert\mathrm{Pois}(\lambda_1/N)\right)
\le\frac{1}{N\lambda_1}.
```

This follows from $`\log(1+x)\le x`$. Chain over the adaptive measurements and use Pinsker. The total variation cost is at most $`1/A`$.

All remaining randomness for a single can now be generated without knowing $`u`$. A pair has one remaining count. Generate its background of mean $`\lambda_2/N`$ independently, then add the next unused entry from a list of $`P`$ independent Poisson counts of mean $`u/N`$. This works even when feedback determines how many entries are used. The record is a common randomization of that list.

Under the null the entire list is zero. Under the alternative it is zero with probability $`e^{-P/N}`$. Including the previous errors, the distance between the actual prior-averaged laws is at most

```math
1-e^{-P/N}+1/A+o_A(1).
```

Equal-prior success is at most half of one plus this distance. Worst common-path success cannot exceed the prior average. Take $`N`$ to infinity first and then $`A`$ to infinity. The estimates are uniform over all allowed budgets and policies. Together with the adjacent-pair receiver this proves the claimed equality.

## When long gaps cost information

Skipping one rank can still attain the benchmark. A requirement to leave a **time** gap is different. Fix $`a\gt0`$. Suppose at most $`m\le P`$ pairs on any history may have gap below $`a/\sqrt N`$. If $`P/N\to q`$ and $`m/N\to r\lt q`$, success has the strict upper bound

```math
\limsup S_N^{\mathrm{restricted}}
\le \frac{1+e^{-b(q-r)}(1-e^{-q})}{2},
\qquad
b=\tfrac1{16}\min\{1,(La/(8\sigma))^2\}.
```

To see why, put $`w=J|t-s|`$ for the two times. The smaller eigenvalue of $`HH^{\mathsf T}`$ is at least $`\min(1,w^2)/16`$.

- In the same interval the Gram determinant is $`w^2`$ and the trace is at most two.
- In neighboring intervals the rows are $`(x,1-x,0)`$ and $`(0,1-y,y)`$ with $`x+y=w`$. Their minors are $`x(1-y),xy,(1-x)y`$. Their weighted sum with weights $`1,2,1`$ is $`w`$, so the sum of their squares, the Gram determinant, is at least $`w^2/6`$.
- Disjoint supports give diagonal entries at least $`1/2`$.

For fixed $`A`$ and large $`N`$, $`J\ge L\sqrt N/(8\sigma A)`$. Every long pair therefore has $`\lambda_2\ge b`$. Give the simulator $`m`$ counts with means $`u/N`$ and $`P-m`$ counts with means $`(b+u)/N`$. Use the latter first for long pairs. Use the former for short pairs or when the latter run out. Add the remaining nonnegative background. After $`F`$ long and $`K`$ short requests the number used from the first list is $`K+\max(0,F-P+m)\le m`$.

Only the list totals matter because placements given totals are hypothesis independent. A positive first total certifies two sources. When the first total vanishes and the second is $`k`$, the likelihood ratio is $`e^{-P/N}(1+1/b)^k`$. This exceeds one for every positive $`k`$ since $`P/N\le1/2`$ and $`b\le1/16`$. The difference of all-zero probabilities gives the displayed bound after taking the same two limits. It is an upper bound for the restricted problem, with no optimality claim there.

[Scientific guide](README.md) · [The Brownian result](groups.md) · [Finite checks](../verification/README.md)
