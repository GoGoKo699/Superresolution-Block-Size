# From motion to an optimal decision

A resolution exponent tells us how far apart two sources have to be for the test to work at all. To decide whether a more demanding receiver is worthwhile, hold the separation on that scale and compare actual success probabilities. Throughout, the image center follows one Brownian path and the source label is redrawn independently at each arrival.

## Read the proof

1. [Experiment and theorem](model.md) define physical distance, the score and the difference between measuring a group and keeping coherent memory.
2. [Measuring temporal contrasts](receiver.md) removes a common position. Each rare event carries a frequency label. The same method recovers the known pair exponent and gives the four-photon example.
3. [The collective limit](limit.md) gives the receiver the true path at sparse time points. The remaining fluctuations are Brownian bridges. Their sine modes have the same nonzero spectrum as the measured cosine contrasts. Only one extra signal coordinate per block is left over.
4. [What the record reveals](redraw.md) bounds the advantage of learning the intervening motion from past outcomes. The proof temporarily uses a finite random walk and counts how often an adaptive receiver can revisit a piece of the path.
5. [Arbitrary groupings](groups.md) treats widely separated photons and shows why the common mode contributes vanishing information. A finite cap leaves a whole frequency interval outside the experiment that can simulate its observations. The omitted interval can still reverse the decision.
6. [Feedback at cap three](feedback.md) solves a concrete control problem. The option to change the size of the next group has measurable value even when the sizes differ by only one photon.
7. [A speed bound and a pair budget](lipschitz.md) takes the adaptive argument into a separate experiment with random times. A single distribution on Lipschitz paths hides one spatial coordinate in every group.

## What the limit means

The contrast frequency describes variation **along photon arrival order**. It is distinct from optical wavelength and from the spatial frequency of the object. A low-frequency count gets little weight because the same pattern can easily arise from motion. The infinitely many low-frequency points in the limiting description have finite total log likelihood weight.

There are two limits behind the collective proof. First let the exposure contain more photons while holding the size of a test block fixed. Only then increase the block size. This gives arbitrarily close performance with finite measurements for a fixed tolerance. It does not specify the best block size at a particular finite photon count. The [numerical checks](../verification/README.md) concern selected finite receivers and proof ingredients.

[Related results and mathematical sources](../references/RELATED_WORK.md) · [Learning route](../learning/README.md) · [Overview](../README.md)
