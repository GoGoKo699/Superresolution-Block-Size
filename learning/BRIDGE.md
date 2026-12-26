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

## Work out a pair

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

[Milestone map](MILESTONES.md) · [Learning guide](README.md)
