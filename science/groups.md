# The power of adaptively chosen groups

The [replacement lemma](redraw.md) lets us analyze a receiver with fresh joint marginals after revealing a sparse grid of positions. A group may still straddle many grid intervals, span unequal gaps or land next to a revealed position. We show why none of these freedoms can outperform the [finite-cap count policies](model.md#group-size-theorem).

## From a group to counts

Hold $`k`$ fixed. Reveal every $`m`$th position as in the [collective bound](limit.md). Choose an integer $`r\ge1`$ with $`2r\lt m`$. For any group touching a site within distance $`r`$ of a revealed endpoint, replace the **whole group** by its null marginal. Dropping only the nearby site could miss a clean relative displacement between two adjacent sites across the cutoff.

On every path this affects at most $`(2r+1)n/m`$ groups of full-block sites. A fair shift of size $`\sqrt{a/n}`$ changes a packet projector after averaging by at most $`C a/n`$ in trace norm, by the second derivative bound for translations and cancellation of the linear terms. Tensor telescoping and averaging over the bridge give cost at most $`Cka/n`$ for each group. Coupling identical histories until the first mismatch costs $`O(kar/m)`$ overall. The substituted groups can be generated without knowing the hypothesis.

Every other group splits into independent parts, one in each visited bridge. For a part with $`d\le k`$ sites, use the [vacuum and single-excitation approximation](limit.md#why-an-arbitrary-measurement-cannot-do-better) in its own covariance eigenbasis. If its scaled Brownian eigenvalues in decreasing order are $`\beta_0,\ldots,\beta_{d-1}`$, the resulting counts have means

```math
(\beta_j+u)/n,\qquad 0\le j\lt d .
```

This suffices even for a measurement entangling different parts. The diagonal product states give a common classical simulation of the measurement by sampling its outcome conditional on all labels. If several Poisson events occur in one part, use any fixed response for that exceptional input.

For precision, the conditional squared Hellinger cost of projection is $`O_{m,k}(n^{-2})`$ by the overlap proof. The same order in total variation for the subsequent diagonal approximation and Poisson replacement suffices since squared Hellinger is bounded by total variation. Combine by the triangle inequality for Hellinger distance. Conditional affinity at least $`1-C_{m,k}/n^2`$ at each common history implies joint affinity at least $`(1-C_{m,k}/n^2)^n`$ by iterated integration. This tends to one, so the transcript error in total variation vanishes. Summing unsquared projection errors instead would not prove this.

## The price of unequal gaps

Write the selected positions in a single bridge as $`0=t_0\lt t_1\lt\cdots\lt t_d\lt t_{d+1}=m`$. The inverse of the scaled Brownian covariance, multiplied by $`D`$, has quadratic form

```math
\sum_{i=0}^d\frac{(z_{i+1}-z_i)^2}{t_{i+1}-t_i},
\qquad z_0=z_{d+1}=0 .
```

This follows by multiplying Gaussian transition densities along the selected gaps and conditioning the last position to be zero. The form is at most the free path Laplacian plus $`(2/r)I`$. Interior gaps are at least one and each endpoint contributes at most $`1/r`$, including both contributions for a singleton. Ordered eigenvalue comparison gives

```math
\beta_j\ge\frac{D}{4\sin^2(\pi j/(2d))+2/r}.
```

Two consequences control the simulation.

- The common mode has $`\beta_0\ge Dr/2`$. Simulate it using its null law. The alternative incurs relative entropy at most $`a^2/(n\beta_0)`$ per part by the Poisson formula. There are at most $`n`$ parts, so Pinsker and the chain rule cost at most $`a/\sqrt{Dr}`$ in total variation.
- For $`j\ge1`$, $`\beta_j\ge b(j/d)-C_{D,k}/r`$ because there are only finitely many positive frequencies for fixed cap. Raise the actual background to the larger of $`\beta_j`$ and $`b(j/d)`$. Coupling the additional Poisson intensity costs at most $`C_{D,k}/r`$ over all sites. This raised count can be generated from the ideal size-$`d`$ action of duration $`d/n`$ by adding known independent background.

The receiver can simulate all parts of the requested group before supplying any new feedback. The costs in duration sum to at most one. All disclosed positions have a hypothesis-independent law and can serve as randomization in this simulation. First take $`n\to\infty`$ for fixed $`m,r`$, then $`m\to\infty`$ and finally $`r\to\infty`$. The upper bound is $`V_k`$. If groups are fixed in advance, their sizes after splitting and removing boundary groups are fixed too. All required counts can then be sampled at the start. Even a random processing order reveals no extra information when the partition is fixed.

## Attaining the control value

Given any finite-stage policy use $`\lfloor sn/d\rfloor`$ consecutive groups of size $`d`$ for an action of duration $`s`$. Measure their [cosine contrasts](receiver.md) and report the totals. A history only uses increments already consumed. Future contrast outcomes depend on fresh increments and signs, even when the next size is random. For fixed $`k`$ the group approximation and rounding give total variation error $`O_k(1/n)`$ per stage uniformly in its chosen duration. Couple stage by stage, then take the supremum over policies **after** taking the lower limit in $`n`$. The same proof with preassigned stages covers fixed partitions. This establishes the two limit characterizations.

## A band that every bounded cap misses

Mark each point of the unrestricted Poisson process independently by a uniform time in the unit interval. This does not change its testing information. Use only frequencies $`x\ge 1/k`$. In a fresh time slab of length $`s`$, count points in each cell $`[j/d,(j+1)/d)`$ for $`1\le j\lt d`$. These cells lie inside the retained band. The signal contribution is exactly $`su/d`$. Since $`b`$ decreases, the background is at most $`s b(j/d)/d`$. Independent Poisson padding therefore simulates the requested counts. Slabs can be assigned adaptively by independence of future time increments, or by induction on the finite stages using fresh conditional Poisson laws. A singleton requests no counts.

Thus the retained band is at least as informative as any cap-$`k`$ policy. It is strictly less informative than the full record. Under the null the event of no retained points has positive probability, including certainty when $`k=1`$. On it the retained likelihood ratio equals $`c=\exp[-a(1-1/k)]\le1`$. The likelihood ratio $`L_{\rm low}`$ of the independent omitted band has mean one and unbounded upper support. Indeed any subinterval strictly inside the omitted band away from zero can have arbitrarily many counts of uniformly positive log weight, and all other count terms are nonnegative. Hence

```math
\mathbb E_0\min(1,c L_{\rm low})\lt c .
```

On other retained records the conditional error cannot increase by concavity. This proves the strict gap. The singleton has success 1/2. For cap two, only the pair action is informative, so a full unit of pairs dominates every policy by time marking. Its means are $`D/4`$ and $`D/4+a/2`$. Finally any cap sequence failing to diverge has a bounded subsequence, which inherits a strict gap. Sufficiency follows from the [collective limit](limit.md).

## A numerical witness without integrating the full law

For $`D=a=1`$ decide two points if the top half of the band contains any point. In case of silence there, also choose two if exactly two points occur in the next quarter down. Null means in these bands are $`1/(2\pi)`$ and $`\sqrt2/(2\pi)`$ by integration, with respective signal increments 1/2 and 1/4. This rule alone attains **0.6773134970** success in the limiting experiment. It gives a lower bound on the optimum. The [verification script](../verification/README.md) evaluates both events.

[Next, the three-photon feedback example](feedback.md) · [Scientific guide](README.md)
