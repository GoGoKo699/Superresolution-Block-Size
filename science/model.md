# What counts as one measurement?

A point of light moves during an exposure. Is there one emitter, or are there two moving together? Count each detected photon once. The resource of interest is how many of their spatial states can take part in a single joint measurement.

## Experiment

The intensity from a stationary point has known standard deviation $`\sigma`$ along the known separation axis. Its normalized amplitude for a center $`z`$ is

```math
\psi_z(y)=(2\pi\sigma^2)^{-1/4}
                 \exp[-(y-z)^2/(4\sigma^2)].
```

Write $`|x\rangle`$ for the packet centered at $`2\sigma x`$. The experiment supplies one separately addressable photon at each time $`i/n`$ for $`1\le i\le n`$. Conditional on the path and signs, their state is a product of packets with centers in these units given by

```math
x_i=\theta+\sqrt D\,W(i/n)+\epsilon_i\sqrt{u/n},
\qquad u\in\{0,a\}.
```

Here $`W`$ is standard Brownian motion starting at zero. The signs are fair, independent of the path and of each other. Average the product density operator over the signs and the **same path** for the entire exposure. Averaging one-photon states separately would erase the correlations of interest.

| Quantity | Meaning |
|---|---|
| $`u=0`$ | One point |
| $`u=a`$ | Two equally bright incoherent points, full separation $`4\sigma\sqrt{a/n}`$ |
| $`D\gt0`$ | Known diffusion in amplitude units, physical variance $`4\sigma^2 D/n`$ per gap |
| $`\theta\in\mathbb R`$ | Unknown initial center, common to the hypotheses |

The receiver knows $`a\gt0`$, the sampling times and the optical response. There are no extra tracking photons, background counts, independent jitter or loss. Equally spaced time registers are an input assumption. Random arrival times require a separate analysis.

## Receivers and score

At each step a receiver with cap $`k`$ chooses any set of at most $`k`$ unused photons. They need not be adjacent. It performs an arbitrary joint measurement on that set and retires it. Unlimited classical memory, independent randomness and classical feedback are available. Each step can use fresh ancillas. No quantum system, including shared entanglement, links different steps. Unused photons remain intact until selected. Choices are measurable, with standard Borel outcome spaces. A static partition fixes the groups before seeing outcomes, but measurements can still adapt. One unrestricted measurement may take all photons.

For a rule $`T`$ returning 0 or 1, optimize equal-prior success in the worst common center,

```math
S_{n,k}=\sup_T\inf_\theta
\frac{\Pr_{0,\theta}(T=0)+\Pr_{a,\theta}(T=1)}{2}.
```

Use $`S_{n,*}`$ for unrestricted success. The lower bounds are center independent. The upper bounds even reveal the initial center. All limits below hold at fixed positive $`D,a`$ as $`n\to\infty`$.

## Group size theorem

Define the background at normalized temporal frequency $`0\lt x\le1`$ by

```math
b(x)=\frac{D}{4\sin^2(\pi x/2)}.
```

**Whole exposure.** Let $`P_u`$ be the law of a Poisson process on this frequency interval with intensity $`[b(x)+u]\,dx`$. Then $`S_{n,*}\to S_*=(1+\mathrm{TV}(P_0,P_a))/2`$. The [unrestricted proof](limit.md) handles the infinite intensity near zero and gives an attaining sequence.

**Finite cap.** $`S_{n,k}\to V_k`$. To define $`V_k`$, spend a total duration at most one in finitely many stages, with any finite upper bound on their number. At each stage choose a duration $`s\ge0`$ and size $`1\le d\le k`$ using past observations. Receive fresh independent counts with means

```math
\frac{s}{d}\,[b(j/d)+u],\qquad 1\le j\lt d .
```

Take the supremum of equal-prior success over these policies. For a fixed partition the corresponding optimum uses durations chosen in advance. The [group proof](groups.md) gives both reductions. Duration here measures a fraction of the photon budget.

**Strict gap.** For every finite $`k`$, $`V_k\lt S_*`$. Moreover $`V_1=1/2`$, and $`V_2`$ is exactly the success of testing a Poisson mean $`D/4`$ against $`D/4+a/2`$. A cap sequence achieves the full limit if and only if it tends to infinity.

**Choosing the groups matters.** At $`D=a=1.1`$ a [three-photon cap with feedback](feedback.md) strictly outperforms every preassigned partition into groups of size at most three.

Total variation is the supremum probability difference over events. Choosing the more likely hypothesis gives success equal to half of one plus this distance. The cap theorem leaves open the number of qubits needed in a streaming memory that links arrivals coherently.

[Scientific guide](README.md) · [How to measure a group](receiver.md)
