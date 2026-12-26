# How many photons should a telescope measure together?

A single point of light wanders during an exposure. Could the image instead come from two nearby points moving together?

**Pairs reach the best resolution scaling. Every fixed group size still leaves a gap in the probability of getting the answer right.** This holds even if the telescope chooses its next group from anywhere in the exposure using everything it has learned so far. It must keep only classical information between groups.

## What larger groups buy

A pair tests whether two photons differ. A larger group can also tell *how* they differ. A slow displacement across the group is typical of Brownian motion. A rapid alternation is stronger evidence for two emitters. The [receiver](science/receiver.md) separates these patterns and gives the faster ones more weight.

Here is one [worked case](science/receiver.md#two-versus-four) with equal priors. The image from a single point is Gaussian with intensity standard deviation $`\sigma`$. There are $`n`$ equally spaced photons. The centroid moves by a root-mean-square distance $`2\sigma/\sqrt n`$ per gap. The two points, when present, are $`4\sigma/\sqrt n`$ apart.

| Allowed measurement | Limiting success |
|---|---:|
| One photon at a time | 50% |
| Best strategy using singles and pairs | 65.3217% |
| A particular four-photon receiver | 66.9871% |
| Unrestricted joint measurement | [At least 67.7313%](science/groups.md#a-numerical-witness-without-integrating-the-full-law) |

The [exact collective limit](science/limit.md) is a test on frequency-labeled Poisson counts. Any group cap that grows without bound can approach it. The table gives a simple lower bound in the last row.

**Feedback can help.** In a [second example](science/feedback.md) with a cap of three, start with triples for 73.63% of the exposure. Switch to pairs if no contrast was detected. Otherwise continue with triples. The optimal version of this rule lowers the limiting error from 33.6205% for the best fixed partition to 33.5845%.

## What if only half the photons may enter pairs?

With a **speed bound** and random arrival times, the answer changes. At separation $`4\sigma/\sqrt N`$, the best worst-case success tends to **61.0600%** when at most half the photons may interfere in pairs. Even choosing distant partners after studying the remaining singles cannot improve this limit.

[Moving-Source Superresolution](https://github.com/GoGoKo699/Moving-Source-Superresolution) gives the adjacent-pair receiver and constructs a common distribution of bounded-speed paths. Our [adaptive converse](science/lipschitz.md) shows that each pair supplies at most one useful count channel. This comparison uses a different motion model and pair budget from the Brownian example above.

## Scope and reading routes

The [model and theorem](science/model.md) assume a known positive Brownian diffusion strength, an unknown initial center and ideal access to distinct photon registers. The alternative is an equally bright incoherent pair with specified separation on the inverse square root scale. A persistent quantum memory would change the measurement model. No passive implementation of the general joint measurement is assumed.

- The [scientific guide](science/README.md) connects the measurement, the two upper bounds and the feedback example.
- The [learning guide](learning/README.md) starts from optical detection and leads into [30 milestones](learning/MILESTONES.md).
- [Related work](references/RELATED_WORK.md) explains which results follow from [Quantum Imaging Timing](https://github.com/GoGoKo699/Quantum-Imaging-Timing) and where the group-size question begins. See also the [bibliography](references/references.bib).
- [Verification](verification/README.md) explains the finite optical checks and their limits. The [topic index](llms.txt) maps questions to proofs.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
