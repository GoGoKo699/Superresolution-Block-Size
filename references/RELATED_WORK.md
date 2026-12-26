# Which photons must the receiver compare?

Two questions about a moving source lead to different answers. How fast
can the detectable separation shrink as the photon count grows? How often
can the receiver make the right decision at a particular separation on
that scale? Pairs suffice for the first question in the Brownian model.
For the second, even a small loss in the information from each group can
leave a gap that persists throughout the exposure.

## The closest timing result

[Quantum Imaging Timing, model and theorem ``1–5](https://github.com/GoGoKo699/Quantum-Imaging-Timing/blob/fffb5235fbabe42d4787b43aeea2f18040dae1d0/science/model-and-theorem.md)
treats known arrival gaps, a Gaussian image and Brownian motion shared
by all photons. With regular arrivals over a fixed duration it gives the
inverse square root resolution scale. Its
[pair receiver `1](https://github.com/GoGoKo699/Quantum-Imaging-Timing/blob/fffb5235fbabe42d4787b43aeea2f18040dae1d0/science/receiver.md)
already gives the exact probability of an antisymmetric outcome. In the
notation of that paper the present squared separation parameter is
`q = 2a/n` and each gap variance is `v = 2D/n`. Substitution and expansion
of the pair probability give a mean of `D/4 + a/2` events over disjoint
adjacent pairs in the limit. The unknown initial position absorbs a common
translation of the exposure.

The [collective bound ``2–4](https://github.com/GoGoKo699/Quantum-Imaging-Timing/blob/fffb5235fbabe42d4787b43aeea2f18040dae1d0/science/collective-converse.md)
uses moment matching, Gaussian fidelity and the precision matrix of
Brownian motion to establish the resolution order. Here the goal is the
limiting probability of a correct binary decision with equal priors.
We retain the frequency of each detected contrast across arrival times.
Revealing the path at sparse endpoints gives a matching bound for joint
measurements. A separate argument handles a receiver that can choose
its next group using all previous classical outcomes. This step is what
makes the adjacent-pair benchmark optimal among arbitrary pair strategies.

## Optical methods and motion

- [Tsang, Nair and Lu, Eq. (4.5)](https://arxiv.org/pdf/1511.00552v3)
  give the Poisson law of Hermite–Gaussian mode order for aligned Gaussian
  imaging. [Lu et al., Eq. (5)](https://arxiv.org/pdf/1802.02300v1)
  obtain the optimal Chernoff exponent for a static, centered one-versus-two
  test using binary spatial mode sorting. In the present experiment the
  position changes between arrivals and the separation shrinks with the
  sample size. The spatial modes we read belong to relative coordinates
  of several photon registers.
- [Schwarz and van Enk, pp. 2–3](https://arxiv.org/pdf/1102.4560v2)
  compare SWAP outcomes at different lags to diagnose source drift.
  [Parniak et al., pp. 3–4](https://arxiv.org/pdf/1803.07096v2)
  use two-photon interference to estimate centroid and separation.
  [De Almeida, Lewenstein and Skotiniotis, `IV](https://arxiv.org/pdf/2110.00986v5)
  use permutation symmetry and Schur sampling on identical copies.
  Here two contrasts in the same group can have quite different drift
  backgrounds. Recording only the total number of excitations erases
  that distinction.
- [Schlichtholz, Eqs. (3)–(5)](https://arxiv.org/pdf/2407.13723v1)
  averages the spatial mode response over Brownian misalignment, orientation
  and time during an alignment cycle. We average the full ordered product
  of spatial states over a single path. This keeps the correlations
  between early and late records.
- [Sirotin et al., ``III and IV.1](https://arxiv.org/html/2611.05868v1)
  compare consecutive photons to suppress atmospheric phase fluctuations
  and study separation Fisher information. Their Fourier observables
  describe the image across spatial modes. Our frequency labels index
  changes along the sequence of arrivals. The comparison here allows
  every measurement within each group, including adaptive selection of
  nonconsecutive photons.

## Other resource questions

[Moving-Source Superresolution](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/234e5437b490475219d52c9fdaa6035f93dfc41e/science/model.md)
takes a worst case over deterministic paths with a bound on their variation
and samples arrival times randomly. Its
[processor budget](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/234e5437b490475219d52c9fdaa6035f93dfc41e/science/budget.md)
counts total admissions to a persistent quantum processor. Here every photon
may participate, but a receiver subject to the group cap must finish one
group before the next and carry forward only a classical record.
[Quantum Superresolution Memory](https://github.com/GoGoKo699/Quantum-Superresolution-Memory/blob/86bb6b5ff003d04b2659218c6d0e7f0fd32edbca/science/experiment.md)
lets a qubit persist across arrivals in a static test between scenes with
the same width. Our group bound leaves the memory cost of a streaming
implementation open.

[Quantum Imaging Calibration](https://github.com/GoGoKo699/Quantum-Imaging-Calibration/blob/d9087c70d4b1a9f7e8dcca631ccac922d9879a3e/science/model-and-results.md)
studies independent jitter of unknown variance and charges a calibration
sample. Here the diffusion strength is known and the motion is correlated.
The performance guarantees depend on those assumptions.

## Mathematical background

- [Holevo's information bound](https://www.mathnet.ru/eng/ppi903)
  limits what the entire classical transcript reveals about the finite
  ensemble used to approximate the hidden path. See also
  [Watrous, Theorems 3.33 and 5.49](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf)
  for the fidelity inequalities and the accessible information bound.
- [Polyanskiy and Wu, Eq. (1.14) and Theorem 2.2](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/5d8f16adc3385c9ff2975b121bd620e4_MIT6_441S16_course_notes.pdf)
  give Pinsker's inequality and the chain rule for relative entropy.
  The adaptive comparison also has to account for repeated visits to
  the same portion of the path.
- [Last and Penrose, Theorems 3.3 and 5.6](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf)
  give superposition and independent marking of Poisson processes.
  These operations let a receiver simulate a noisier count and assign
  time labels without learning which hypothesis holds.

For a review of optical testing, spatial mode sorting and unknown centroids,
see [Lvovsky et al., HTML ``2.1.2, 2.2.2, 2.3 and 3.4.1](https://arxiv.org/html/2605.10767v2).
The [bibliography](references.bib) records the sources used in this comparison.

## Adaptive pairs with a speed bound

The [new comparison](../science/lipschitz.md) uses the [optical experiment](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/234e5437b490475219d52c9fdaa6035f93dfc41e/science/model.md) and [pair response](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/234e5437b490475219d52c9fdaa6035f93dfc41e/science/receivers.md#pair-interference) of Moving-Source Superresolution. Its [pair benchmark and path prior](https://github.com/GoGoKo699/Moving-Source-Superresolution/blob/9d61a46619794cfe507d77311c5bc59eb4010859/science/pair-budget.md) connect a hard cap on pair admissions to the common-path test. The original processor theorem allows coherent memory across admissions and controls a different error criterion. The present reduction uses fresh apparatus between groups.
