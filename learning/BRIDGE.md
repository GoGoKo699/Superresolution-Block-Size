# How motion changes a one-versus-two test

The starting point is A. I. Lvovsky, Michael R. Grace, Saikat Guha, Mankei Tsang, Gerardo Adesso and Nicolas Treps, [*Passive optical superresolution at the quantum limit*](https://arxiv.org/html/2605.10767v2), arXiv:2605.10767v2, 15 September 2026. Section numbers here follow the HTML version.

| Read in the review | Bring to the experiment |
|---|---|
| Section 2.1.2, hypothesis testing | Use the probability of a correct decision at equal priors. |
| Sections 2.2.1–2.2.2, localization and separation | A point gives a translated spatial wavefunction. Its intensity width fixes the unit of displacement. |
| Section 2.3, one versus two | Compare a pure centered packet with an incoherent mixture of two shifted packets. |
| Section 3.4.1, centroid uncertainty | A displacement from the measurement axis can populate the same modes as a separation. |

## Start with one well-aligned photon

Use $`\sigma`$ for the intensity standard deviation. In this project a physical displacement $`z`$ is amplitude $`x=z/(2\sigma)`$. The squared overlap with the centered Gaussian is $`e^{-x^2}`$ by completing the square. The probability of any higher order is therefore about $`x^2`$ for a small shift. If the image is known to be centered, two emitters with opposite offsets give that same leakage probability regardless of which one emitted.

Now let the whole image move. A single source can also leak into higher orders. An unknown constant offset and a new random change between times are two different problems. A pair undoes the first exactly.

## Work out a Brownian pair

Take $`n`$ evenly spaced arrivals during a unit exposure. In amplitude units the unknown initial center moves by independent Gaussian increments of variance $`D/n`$. The emitter contributes an independent fair sign times $`\sqrt{u/n}`$ at each arrival, with $`u=0`$ for one source and $`u=a`$ for two. Average over the shared Brownian path and use the worst common initial center at equal priors.

Take the difference of the two spatial coordinates divided by $`\sqrt2`$, while the packets are still coherent. The other coordinate is their normalized sum. Retain only the difference. Its amplitude is

```math
Y=\sqrt{D/(2n)}\,G
  +(\epsilon_2-\epsilon_1)\sqrt{u/(2n)},
\qquad G\sim\mathcal N(0,1).
```

The initial position has disappeared. Half the time the two signs match. Otherwise the shift has squared magnitude $`2u/n`$. The mean squared amplitude is therefore $`(D/2+u)/n`$. This is also the leading probability of a first-order result in the difference coordinate. Measuring half as many pairs as there are photons gives expected count $`D/4+u/2`$ in the limit.

For $`D=a=1`$ a count of zero has probabilities $`e^{-1/4}`$ and $`e^{-3/4}`$. Since the first is larger, silence favors a single source. A single count reverses the comparison because the alternative triples the count rate and $`3e^{-1/2}\gt1`$. Thus the pair decision succeeds with probability

```math
\frac{1+e^{-1/4}-e^{-3/4}}2 \simeq 0.653217.
```

This example illustrates why choosing an emitter afresh for each photon matters. A sign fixed throughout would cancel from the difference, just like the initial position.

## Two records with one count each

Now use groups of four at the same settings. The [cosine coordinates](../science/receiver.md#why-cosines) include a slow contrast between the early and late photons and a faster, alternating pattern. Over the exposure, the log evidence must overcome a silence penalty of 0.75.

- One slow count and no others contribute about 0.461. The decision remains one source.
- One fast count and no others contribute about 1.485. The decision becomes two sources.

The total count is identical. The pattern determines whether drift is a plausible explanation. The [worked four-photon rule](../science/receiver.md#two-versus-four) also covers the middle contrast and all multiple-count cases.

## From the example to a theorem

These calculations explain an attainable measurement. To show that no clever choice of pairs does better, the project needs facts beyond the review. [Revealing sparse positions](../science/limit.md) splits a long random path into independent bridges. [Bounding the information in repeated visits](../science/redraw.md) permits a fresh-marginal comparison even when the next photons depend on the last measurement. [Comparing frequency bands](../science/groups.md) finally shows that every fixed cap misses evidence. The role of temporal correlations in these steps is specific to the [model](../science/model.md).

## What if only half the photons can enter pairs?

Keep the Gaussian optics and equal priors. Now take $`N`$ independent uniform times on $`[0,1]`$, announced in full. A common deterministic centroid path with fixed Lipschitz bound $`L\gt0`$ is chosen before the times. Take the worst path after averaging the two success probabilities. The full separation is $`4\sigma/\sqrt N`$. Between measurements only a classical record survives.

For the first and second arrivals in a sorted list, the mean squared time gap is $`2/[(N+1)(N+2)]`$, and the same holds for each successive gap. The motion contribution to the probability of an odd relative order is therefore of order $`N^{-2}`$ per adjacent pair. The independent source signs add $`1/N`$ to leading order under the alternative. Use all $`P=\lfloor N/4\rfloor`$ disjoint pairs allowed on each history. The limiting count means are zero and one quarter. A click selects two sources. The limiting success is $`1-e^{-1/4}/2`$.

The [adaptive bound](../science/lipschitz.md) explains why the singles cannot improve this score. Give the centroid independent signs at interpolation knots and bound how often any knot appears in a selected group. The proof then compares the transcript with one that draws fresh signs for each group. For any pair, one spatial direction carries enough uncertain motion to obscure the small signal there. Only the other direction can supply a useful count. A single has no second direction. The resulting optimal success for any pair cap $`P`$ is $`1-e^{-P/N}/2+o(1)`$.

Try pairing just the first and third arrival of each successive four. Their time gaps still shrink fast enough to attain the limit. Requiring every gap to be at least $`c/\sqrt N`$ for fixed $`c\gt0`$ forces positive background even in the cleaner direction and gives a strict loss.

[Milestone map](MILESTONES.md) · [Learning guide](README.md)
