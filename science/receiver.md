# A receiver that keeps the contrast label

When two photons arrive close together, an antisymmetric outcome suggests two emitters. Motion itself can give that outcome. A longer sequence reveals whether a change was a slow variation or a rapid alternation. Brownian motion favors slow variation. The random choice of emitter has no such preference.

## A spatial coordinate for each time pattern

Use the [amplitude units of the experiment](model.md). Let $`|r\rangle_{\rm HG}`$ denote the Hermite–Gaussian function of order $`r`$ at zero displacement. The generating function of Hermite polynomials gives

```math
|x\rangle=e^{-x^2/2}\sum_{r=0}^\infty
       \frac{x^r}{\sqrt{r!}}|r\rangle_{\rm HG}.
```

Thus order has Poisson mean $`x^2`$. Order zero still describes a photon. All references to vacuum or excitations below concern these oscillator coordinates.

Use $`d`$ successive photons. For $`i=1,\ldots,d`$ the orthogonal coordinate change has rows

```math
v_0(i)=1/\sqrt d,\qquad
v_j(i)=\sqrt{2/d}\cos\!\frac{\pi j(i-1/2)}{d},
\quad 1\le j\lt d.
```

For the matrix $`V`$ of rows, the map on the joint spatial wavefunction is $`f(y)\mapsto f(V^{\mathsf T}y)`$. It is unitary by the Jacobian and takes a product of Gaussian packets to a product with amplitude vector $`Vx`$ by preservation of Euclidean distances. Ignore coordinate zero. On the others measure the order, retaining the label $`j`$ of any single excitation. All other outcomes may be reported as one null symbol in the local limit.

This is a joint measurement of spatial degrees of freedom of separately addressable photons. Transforming already measured positions cannot implement the subsequent mode projection. The construction assumes a general quantum receiver. It supplies no passive optical network or gate count.

## Why cosines?

Write $`K_{il}=\min(i,l)`$ and let $`A`$ take successive differences. Then $`AKA^{\mathsf T}=I`$ since unit-time Brownian increments are independent. With $`P`$ the projection orthogonal to constants, $`A^+A=P`$ for the Moore–Penrose inverse. Consequently

```math
PKP=A^+(A^+)^{\mathsf T}=(A^{\mathsf T}A)^+.
```

The path Laplacian $`A^{\mathsf T}A`$ has diagonal 2 in the interior, 1 at the ends and entries minus one on neighboring sites. Substituting the cosine rows gives eigenvalues $`4\sin^2(\pi j/(2d))`$, including the constant eigenvector at zero. For $`d=1`$ there is no contrast.

The starting position and all earlier increments cancel. Each remaining displacement $`Y_j`$ has mean zero and variance

```math
\mathbb E_u Y_j^2=\frac{b(j/d)+u}{n},
\qquad b(x)=\frac{D}{4\sin^2(\pi x/2)}.
```

The term $`u/n`$ follows from the identity covariance of the signs. Their transformed components need not be independent. Disjoint consecutive blocks give independent records because each record uses only internal increments and its own signs.

## Rare counts and decisions

For fixed $`d`$ the probability of exactly one order in contrast $`j`$ and zero elsewhere is

```math
\mathbb E_u[e^{-\|Y\|^2}Y_j^2]
=\frac{b(j/d)+u}{n}+O_d(n^{-2}).
```

The error is bounded by the fourth moment of the norm, which also bounds the chance of total order at least two. Constants throughout may depend on fixed $`D,a`$. A vector of independent Poisson variables with the displayed leading means agrees on zero and single outcomes up to the same order, and gives multiple counts with probability of that order. Over at most $`n`$ blocks these total variation costs sum to a vanishing error.

For $`\lfloor sn/d\rfloor`$ groups, summing labels therefore gives independent limiting counts $`N_j`$ with means $`s[b(j/d)+u]/d`$. For a whole exposure of one size, choose two points when the following log likelihood ratio is positive, with either answer allowed at equality.

```math
\sum_{j=1}^{d-1}N_j\log(1+a/b(j/d))-a(d-1)/d .
```

Each high-frequency count has greater weight because its Brownian background is smaller. Pooling counts would give null mean $`D(d^2-1)/(6d)`$ by tracing $`PKP`$, with added signal at most $`a`$. As $`d`$ grows after the photon limit, that pooled statistic becomes powerless. The relative entropy between Poisson means $`B+a`$ and $`B`$ is at most $`a^2/B`$.

## Two versus four

At $`D=a=1`$, pairs have limiting means 1/4 and 3/4. Any count chooses two sources. For four photons the three null means are $`(2+\sqrt2)/8,1/8,(2-\sqrt2)/8`$. Each increases by 1/4. A count in either of the last two modes suffices. The first needs two counts in the absence of the others. The null decision event has probabilities

```math
e^{-5/8}(1+c),\qquad e^{-11/8}(1+c+1/4),
\quad c=(2+\sqrt2)/8
```

under one and two sources respectively. Half of one plus their difference is 0.6698714951, compared with 0.6532171152 for pairs. See the [direct Gaussian check](../verification/README.md).

## Why pairs already get the scale

For a pair, swapping photons flips the relative coordinate. Odd order is precisely the antisymmetric outcome and has the same leading probability as order one. More generally let $`a_n`$ replace the fixed alternative. The relative coordinate is Gaussian of variance $`D/(2n)`$, shifted by zero half the time and otherwise by either sign of $`\sqrt{2a_n/n}`$. Integrating the zero-order probability gives

```math
\Pr(\text{zero})=
\frac{1+e^{-2a_n/(n+D)}}{2\sqrt{1+D/n}}.
```

If $`a_n\to\infty`$, the expected number of nonzero pairs diverges while the null expectation stays bounded. A threshold at half the alternative expectation works by Markov's inequality under the null and the binomial variance bound under the alternative. If $`a_n\to0`$, couple the same path and signs under both hypotheses. The squared product overlap is $`e^{-a_n}`$, so convexity bounds trace distance by $`\sqrt{1-e^{-a_n}}`$. Even unrestricted success tends to chance. This recovers the [known separation scale](../references/RELATED_WORK.md). The remaining question is the exact success at fixed local signal.

[Next, the unrestricted optimum](limit.md) · [Scientific guide](README.md)
