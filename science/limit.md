# The collective limit

How much could a perfect tracking record help? Give the receiver the position at every $`m`$th arrival and at time zero. For fixed $`m`$ this looks generous. Yet the extra information in that record costs the receiver without it at most one signal mode per block.

## Pinning the path

Work under the [two hypotheses](model.md) and hold $`m\ge2`$ fixed. Disclose the Brownian positions, without the emitter signs, at the grid boundaries and at any leftover times after the last full block. These data have the same law under both hypotheses. Translate each packet back by the linear interpolant between the two surrounding positions. Within a block, multiply the residual amplitudes by $`\sqrt n`$ and denote the vector by $`Z`$. Conditional on the disclosure, full blocks are independent with common covariance

```math
C_u=D B+uI,\qquad B_{il}=\min(i,l)-il/m,
\qquad 1\le i,l\le m .
```

Indeed the Gaussian walk minus its line has zero covariance with its endpoint, hence is independent of that endpoint. The signs remain independent. The result is symmetric under simultaneous sign reversal. The residual at the last site contains only the possible source shift. At leftover times we may supply known zero-displacement packets instead at vanishing cost. The product overlap squared conditional on the signs is at least $`e^{-ma/n}`$, so the trace distance vanishes by convexity. Known packets can be absorbed into any allowed group measurement.

The last row of $`B`$ vanishes. The interior inverse has diagonal 2 and neighboring entries minus one, as is seen by taking second differences of its columns with zero boundary values. Its sine vectors $`\sin(\pi ji/m)`$ have eigenvalues $`4\sin^2(\pi j/(2m))`$ for $`1\le j\lt m`$. Thus the nonzero eigenvalues of $`D B`$ **coincide** with the background variances in the [cosine receiver](receiver.md) after scaling by $`n`$. The two bases serve different purposes. The sine basis uses the disclosed positions. The cosine measurement removes a free offset.

## Why an arbitrary measurement cannot do better

Here is the approximation used both for a full block and for the [adaptive proof](groups.md). Take any fixed number of modes with displacement $`Z/\sqrt n`$, symmetric law and bounded fourth moment. Let $`C=\mathbb E ZZ^{\mathsf T}`$. In the mixture of packet products, project onto the vacuum and all one-excitation states and normalize. The probability lost is at most $`\mathbb E\|Z\|^4/(2n^2)`$ by the second factorial moment of the conditional Poisson order.

In a purification the normalized projected vector has overlap equal to the square root of the retained probability. Thus root fidelity is at least $`1-O(n^{-2})`$. For independent blocks the overlaps multiply. Even on the whole exposure the trace distance tends to zero by the pure-state overlap bound and partial trace. For an individual measurement the output affinity (sum or integral of the square roots of the two densities multiplied together) is at least that overlap by Cauchy–Schwarz. These two uses are different. A sum of per-block trace bounds of order $`1/n`$ would be insufficient.

By parity the vacuum-to-single entries vanish. The unnormalized single sector is

```math
\frac1n\mathbb E\!\left[e^{-\|Z\|^2/n}ZZ^{\mathsf T}\right]
=\frac{C}{n}+O(n^{-2})
```

in trace norm, by the fourth moment bound. Normalization alters the state by order $`n^{-2}`$. Hence one can use the commuting approximation

```math
\left(1-\frac{\mathrm{Tr}\,C_u}{n}\right)
 |0\rangle\langle0|\ \oplus\ C_u/n
```

for large enough $`n`$. The stated commutation follows because the alternative adds a scalar matrix to the single sector. A joint measurement on diagonal states is a classical postprocessing of the eigenbasis labels, by taking diagonal entries of its effects. The result also holds on any fixed subset of sites with the restricted covariance.

As in the [count approximation](receiver.md#rare-counts-and-decisions), replacing the categorical outcomes by independent Poisson counts costs $`O_m(1/n)`$ in total variation over the exposure. Conditional on total counts per label, the placement over blocks is uniform and independent of the hypothesis. In the limit, the disclosed experiment therefore has exactly the same $`m-1`$ counts as the receiver plus an independent count of mean $`u/m`$. Suppressing this last count changes equal-prior success by at most $`(1-e^{-a/m})/2`$ via coupling. For fixed $`m`$ the limiting success of the actual block receiver and this upper bound bracket the unrestricted liminf and limsup.

## Passing to the limit in the frequency labels

Associate mark $`j`$ with interval $`[j/m,(j+1)/m)`$. Randomizing each frequency uniformly within its interval and recovering the interval index are inverse statistical operations on the counts. This gives the step intensity $`b(j/m)+u`$ on each such interval. The interval starting at zero is absent.

On any fixed interval bounded away from zero, the step intensities converge in integral norm, hence in total variation of the Poisson laws by coupling their common intensity. Near zero, erase only the extra intensity under the alternative. The cost on $`(0,\delta)`$ is at most $`a\delta`$ in total variation, plus at most one cell's signal for rounding. The remaining independent background on that interval has identical distribution under the hypotheses. First let $`m\to\infty`$ and then $`\delta\downarrow0`$. The bracket closes at the value $`S_*`$ in the [theorem](model.md#group-size-theorem).

For clarity, let $`N`$ be the null process. Its log likelihood ratio for two points against one is

```math
\log L=-a+\int_{(0,1]}\log(1+a/b(x))\,N(dx).
```

The sum is finite almost surely because its expected positive part before subtracting $`a`$ is bounded by $`\int_0^1 a\,dx`$. The Poisson exponential formula gives $`\mathbb E_0 L=1`$ by monotone convergence of the positive exponential factor. Restricting to any interval away from zero and integrating out its complement gives the usual finite-intensity density, identifying the full law. Thus

```math
S_*=1-\tfrac12\mathbb E_0\min(1,L).
```

This formula entails no infinite physical measurement. Finite block receivers approach it. In particular if the available cap tends to infinity, every fixed block size is eventually allowed. Take the photon limit for each fixed size before approaching the supremum. No bound uniform in growing block dimension is needed.

[Next, adaptive partitions](redraw.md) · [Scientific guide](README.md)
