# How many photons should a telescope measure together?

The first ten milestones assemble the experiment from one optical wave packet, a moving center and a decision rule. The next twenty follow a receiver from one pair to a bound on adaptive grouping. The final milestone changes the motion law and asks what a fixed pair budget can buy.

Section numbers for the [review by Lvovsky and colleagues](https://arxiv.org/html/2605.10767v2) follow its HTML edition. The [bridge](BRIDGE.md) connects the review to this experiment. The project proofs supply the results about groups and feedback.

## Phase 1 · Background and preliminaries

### M01 · What does one photon tell us about position?

Distinguish the spatial wave amplitude from the intensity measured on a screen. Start with the Gaussian intensity width and explain why a displacement of twice that width is one unit in the packet expansion.

[Review §2.2.1](https://arxiv.org/html/2605.10767v2) · [Experiment and units](../science/model.md#experiment)

### M02 · How can a photon have order zero?

Use M01 to describe the projection of a displaced packet onto Hermite–Gaussian functions. Order labels the shape of the spatial mode. The probability of order one grows quadratically for a small shift, which makes rare events useful.

[Review §2.2.2](https://arxiv.org/html/2605.10767v2) · [Packet expansion](../science/receiver.md#a-spatial-coordinate-for-each-time-pattern)

### M03 · How does a second emitter change the state?

Starting from M01, average the two possible packet projectors for equally bright incoherent sources. Explain why each photon draws its own sign and why the physical separation is twice the offset of either emitter from the center.

[Review §2.3](https://arxiv.org/html/2605.10767v2) · [Source model](../science/model.md#experiment)

### M04 · What can make a single source look wide?

Combine M02 and M03 to explain why a misaligned receiver can see higher spatial orders from one point. Distinguish an unknown starting position from the subsequent Brownian increments. A common path creates correlations between photons even after averaging.

[Review §3.4.1](https://arxiv.org/html/2605.10767v2) · [Shared trajectory](../science/model.md#experiment)

### M05 · Why use equally spaced arrivals?

Use M04 to compare the displacement during one time step with the offset of an emitter. Both shrink as the inverse square root of the photon count at fixed positive diffusion and local signal. This is where motion competes with separation in a neighboring pair.

[Sampling assumptions](../science/model.md#experiment) · [Timing comparison](../references/RELATED_WORK.md#the-closest-timing-result)

### M06 · What information can survive a measurement?

With M03–M05, separate the visible time labels from the hidden source signs and trajectory. Trace a protocol that measures some photons, retires them and uses the classical record to choose unused photons. A coherent memory carried across those steps changes the allowed apparatus.

[Receiver rules](../science/model.md#receivers-and-score) · [Related resource models](../references/RELATED_WORK.md#other-resource-questions)

### M07 · How is a decision scored when the starting position is unknown?

Use M04 and M06 to form the average probability of a correct answer for the two hypotheses at one common initial center. Then take the worst center. This explains why a center-independent receiver gives a uniform guarantee.

[Review §2.1.2](https://arxiv.org/html/2605.10767v2) · [Score and quantifiers](../science/model.md#receivers-and-score)

### M08 · When does a count favor two sources?

Starting from M02 and M07, compare the probabilities of a count under the two hypotheses. Recover equal-prior success from the total variation distance of the record laws. Silence can also favor one hypothesis, so the score depends on the full record.

[Review §§2.1.2 and 2.3](https://arxiv.org/html/2605.10767v2) · [Likelihood rule](../science/receiver.md#rare-counts-and-decisions)

### M09 · Why can a useful measurement still leave room for improvement?

Combine M05 and M08. Distinguish the rate at which a detectable separation shrinks from the probability of deciding correctly at one fixed multiple of that rate. The earlier pair result establishes a scale and provides a benchmark for the second question.

[Pair scaling](../science/receiver.md#why-pairs-already-get-the-scale) · [Earlier timing result](../references/RELATED_WORK.md#the-closest-timing-result)

### M10 · What must a fair comparison hold fixed?

Bring M01–M09 together. Describe the same moving scene, photon budget, hidden information and score for a predetermined partition, a receiver that adapts its grouping and one unrestricted measurement. Identify which choices change across the three cases.

[Experiment](../science/model.md#experiment) · [Group size theorem](../science/model.md#group-size-theorem)

## Phase 2 · Narrative and innovation

### M11 · What does a pair cancel?

Use M02, M04 and M10 to form the sum and difference coordinates of two packets. Interchanging the photons reverses the difference. This identifies odd relative order with the antisymmetric outcome and removes the common position from the decision.

[Pair measurement and scale](../science/receiver.md#why-pairs-already-get-the-scale)

### M12 · How does a larger group remove the same offset?

Generalize M11 to a constant row and orthogonal cosine rows. Show how rotating the joint spatial wavefunction preserves its norm and sends the common offset entirely into the first coordinate. Projecting the other coordinates onto spatial modes requires access to the joint state.

[Coordinate transform](../science/receiver.md#a-spatial-coordinate-for-each-time-pattern)

### M13 · Why do fast and slow patterns carry different evidence?

Use M05 and M12 to connect independent Brownian increments to the path Laplacian. Its inverse on the space of contrasts gives larger variance to slow modes. The emitter signs contribute equally to each contrast, even though their transformed components can be dependent.

[Cosine spectrum](../science/receiver.md#why-cosines)

### M14 · When can the receiver count one excitation at a time?

From M02 and M13, bound the probability of multiple excitations by a fourth moment for a fixed group size. Explain why independent internal increments across consecutive groups let the rare labels accumulate into independent Poisson counts.

[Count approximation](../science/receiver.md#rare-counts-and-decisions) · [Finite Gaussian calculation](../verification/README.md#from-image-displacement-to-a-decision)

### M15 · What do four photons reveal that a pair cannot?

Apply M08 and M14 at unit diffusion and unit local signal. A single fast contrast can favor two points, while the slowest needs a second count. Reconstruct the success probabilities near 66.99% and 65.32% and explain what pooling the labels loses.

[Two versus four](../science/receiver.md#two-versus-four) · [Pooling penalty](../science/receiver.md#rare-counts-and-decisions)

### M16 · How can a tracking record bound the best possible measurement?

Use M07 and M13 to give the receiver the true center at sparse boundaries. Subtracting the line between successive disclosed centers leaves independent Brownian bridges. Compare the sine spectrum of a pinned bridge with the cosine spectrum of a free group.

[Pinning the path](../science/limit.md#pinning-the-path)

### M17 · Why can a classical record bound an arbitrary quantum measurement?

Combine M14 and M16. Projection onto zero and one excitation preserves high overlap over the exposure. Symmetry removes their mutual coherence, and adding the signal shifts the single-excitation covariance by a scalar matrix. The two approximations therefore share an eigenbasis.

[Projection and diagonalization](../science/limit.md#why-an-arbitrary-measurement-cannot-do-better)

### M18 · What advantage remains after the path is pinned?

From M16 and M17, pair every nonzero bridge mode with a measured cosine contrast. The endpoint supplies one additional signal-only count. Bound the chance of that count appearing and explain why the upper and lower success bounds approach each other as groups grow.

[Endpoint comparison](../science/limit.md#why-an-arbitrary-measurement-cannot-do-better)

### M19 · How can infinitely many background events yield finite evidence?

Use M08, M13 and M18 to pass from discrete labels to frequencies. On a small interval near zero, remove only the excess signal. Bound the lost testing power by its intensity, then explain why the weighted log likelihood is finite even though the number of low-frequency events is infinite.

[Frequency limit and likelihood](../science/limit.md#passing-to-the-limit-in-the-frequency-labels)

### M20 · Why can a receiver revisit the same patch of motion?

Return to M06 and M16. A protocol can select different unused photons from a bridge it has already sampled. Formulate a comparison that refreshes the hidden variables for each request while retaining correlations inside that request. This isolates the value of the earlier record.

[Replacement lemma](../science/redraw.md#replacement-lemma)

### M21 · Why replace Gaussian increments by signs?

Use M14 and M20 to match the first three moments of the bridge construction. Explain why the fourth-order remainder stays small over the exposure and how a finite set of hidden inputs gives a positive minimum prior mass for each possible request.

[Finite hidden alphabet](../science/redraw.md#reduce-the-latent-variables-to-a-finite-alphabet)

### M22 · Can a rare outcome make the next observation highly informative?

Starting from M17 and M21, compare output laws for nearby displacements using their overlap. Relate the change in the next output law to the divergence of the posterior from the prior. The factor that shrinks with photon count matters even on records with a concentrated posterior.

[Information contraction](../science/redraw.md#a-noisy-observation-contracts-information)

### M23 · How much of the path can the full transcript reveal?

Combine M20–M22. Bound each selected subset's posterior divergence by averaging over the continuations of that history. Count visits to each bridge, then use the Holevo bound on the nearly pure block ensembles. This controls the total cost of refreshing all requests.

[Transcript bound](../science/redraw.md#how-often-can-that-information-matter) · [Information inequalities](../references/RELATED_WORK.md#mathematical-background)

### M24 · Why remove an entire group near a disclosed endpoint?

Use M11, M17 and M23 to analyze a group with one site on each side of the boundary cutoff. The two sites can expose a clean difference together. Count the groups that need replacement and track how conditional measurement errors accumulate along the decision tree.

[Boundary groups and cumulative error](../science/groups.md#from-a-group-to-counts)

### M25 · Can a clever choice of arrival gaps make a cleaner contrast?

With M13 and M24, express the precision of a selected bridge subset using reciprocal time gaps. Account for both endpoint terms, even for a singleton. The eigenvalue bound limits how much cleaner a selected contrast can be than a consecutive one.

[Unequal gaps](../science/groups.md#the-price-of-unequal-gaps) · [Covariance checks](../verification/README.md#what-the-covariance-checks-cover)

### M26 · How do groups become actions with a photon budget?

Use M14 and M23–M25 to simulate each selected part by ideal contrast counts plus independent background. Reverse the argument by spending each prescribed fraction of photons on consecutive groups. Explain why the photon limit comes first and which allocations a fixed partition allows.

[Simulation](../science/groups.md#the-price-of-unequal-gaps) · [Attaining the control value](../science/groups.md#attaining-the-control-value)

### M27 · Which frequencies must every fixed group cap miss?

Combine M19 and M26. Give each frequency event an independent time label and allocate fresh intervals to successive actions. Even after removing frequencies below the reciprocal cap, adding background can reproduce every action. On a silent retained band the omitted events can still reverse the optimal decision, proving strict loss.

[Missing band and strict inequality](../science/groups.md#a-band-that-every-bounded-cap-misses) · [Two-band example](../science/groups.md#a-numerical-witness-without-integrating-the-full-law)

### M28 · Can switching to pairs on silence beat every fixed partition?

Use M08 and M26 at diffusion and signal both equal to 1.1. Only silence or a lone weak triple mark can favor one point. Optimize the time spent on pairs along the silent path and explain why a weak mark changes the best allocation. Compare the certified errors to separate the value of feedback from the benefit of mixing sizes.

[Rates and decisions](../science/feedback.md#rates-and-likelihoods) · [Feedback optimum](../science/feedback.md#exact-feedback-optimum) · [Fixed partitions](../science/feedback.md#fixed-partitions) · [Certified bounds](../science/feedback.md#reproducible-bounds) · [Mixing sizes](../science/feedback.md#a-simpler-reason-to-mix-group-sizes)

### M29 · When does a telescope attain the full decision limit?

Integrate M09–M10, M15, M18–M19 and M26–M28. Explain how pairs can attain the resolution scale, how feedback can help at cap three, and why every bounded subsequence loses accuracy. Show why any cap tending to infinity suffices by allowing each fixed receiver eventually. State what remains open for a receiver with persistent quantum memory.

[Full theorem](../science/model.md#group-size-theorem) · [Order of limits](../science/limit.md#passing-to-the-limit-in-the-frequency-labels) · [Scope of the comparison](../references/RELATED_WORK.md#other-resource-questions)

### M30 · Can singles guide better pairs under bounded speed?

Combine M06–M08, M11, M17, M22–M23 and M26. Replace the Brownian path and regular clock by one worst common Lipschitz path fixed before independent uniform arrivals. At separation $`4\sigma/\sqrt N`$ and a cap of $`\lfloor N/4\rfloor`$ pairs per history, derive the adjacent-pair success $`1-e^{-1/4}/2`$. Bound visits to each interpolation knot and identify which Poisson count could survive for a pair. Explain why skipping one rank can still attain the limit while requiring every time gap to exceed a fixed positive multiple of $`1/\sqrt N`$ causes a strict loss.

[Worked comparison](BRIDGE.md#what-if-only-half-the-photons-can-enter-pairs) · [Adaptive bound](../science/lipschitz.md)
