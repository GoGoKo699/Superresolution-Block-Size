# Checking the imaging calculations

Run these commands from the repository root in a Python environment with pip.
The checks use NumPy and require no data files or random sampling.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

[The script](check.py) raises an exception if a check fails. It was tested
with Python 3.12 and NumPy 2.3.5.

## From image displacement to a decision

A displacement of twice the intensity standard deviation is one unit of
real oscillator amplitude. For a group of size `d`, the code starts with
independent Brownian increments of variance `D/n`, adds all possible source
sign patterns with shifts of magnitude `sqrt(a/n)`, then removes the common
coordinate by a cosine transform. Set `a = 0` for one source.

For each sign pattern, let the vector of contrast displacements have
Gaussian mean `u` and covariance `C`. The conditional probability of zero
order in every contrast is the exponential of minus the squared length of
the displacement vector. Weighting the Gaussian by this probability and
completing the square gives, with `A = I + 2C`,

```math
p_0=\frac{\exp(-u^\mathsf{T}A^{-1}u)}{\sqrt{\det A}},
\qquad
p_j=p_0\left[(A^{-1}C)_{jj}+((A^{-1}u)_j)^2\right].
```

Here `p_j` is the probability of exactly one order in contrast `j` and
zero in the others. The script averages these probabilities over the
signs. This calculation keeps all orders through the normalization.
At ten million photons, each single-order probability multiplied by
`n` agrees with its limiting rate to within `0.00001`.

With `D = a = 1` under the two-source hypothesis and equal prior weights,
the following rules choose one source only on the indicated outcomes.

| Group size | Outcome across the exposure | Success at 10 million photons | Limiting success |
| --- | --- | ---: | ---: |
| 2 | All contrast orders zero | 0.65321710 | 0.653217115165 |
| 4 | All zero, or just one order in the slowest contrast | 0.66987148 | 0.669871495104 |

The code checks that the Poisson likelihood ratio gives these rules.
It also integrates the odd relative-order probability of a pair separately.
This is the antisymmetric SWAP probability. Its mean count tends to
`D/4 + a/2`. The finite table evaluates two specific receivers. It gives
no finite-sample optimum or practical photon threshold.

## Does feedback help with groups of at most three?

For `D = a = 1.1`, spend the first fraction `1 − t` on triples. A fixed
schedule uses pairs for the rest. The feedback rule uses pairs only if
the first stage was silent and continues with triples otherwise.

The code enumerates nine pairs of stage outcomes. Each stage is silent,
has exactly one mark in the slower triple contrast and no other mark, or
has another record. Every record in that last class favors two sources
even if the other stage is silent. Its likelihood ratio over the exposure
is at least `3 exp(−2D/3)`, which exceeds one. Summing half the smaller
probability on each branch gives the decision error directly.

The lowest fixed-schedule error on a grid of 10,001 fractions is
0.336204747739. At `t = 0.26369982695` the feedback error is
0.335844526101. The grid compares these rules numerically. The
[feedback proof](../science/feedback.md) handles continuous allocations
and optimality.

## Which part of the spectrum matters?

Returning to `D = a = 1`, retaining only frequencies in `[1/2, 1]` gives
limiting success 0.667787957716. One point there suffices to choose
two sources. Now also choose two sources when there are no points there
but exactly two in `[1/4, 1/2)`. The two independent null counts have
means `1/(2π)` and `√2/(2π)`. The alternative adds one half and one
quarter, respectively. Half the difference of the two event probabilities
raises success by 0.009525539325. The resulting 0.677313497041 is a lower
bound on the full limiting success.

## What the covariance checks cover

The cosine contrasts of the walk and the sine modes of the bridge
give the same nonconstant variances at six group sizes. For 41,421
subsets of up to four positions, the script also inverts the selected
bridge covariance directly. It compares that inverse with a chain whose
edge weights are reciprocal time gaps and whose two ends connect to the
fixed bridge endpoints. The test includes a singleton, which receives
both endpoint contributions. The precision eigenvalues satisfy the
predicted upper bound in these examples, with absolute tolerance
`1e-11`.

## Can a pilot choose distant partners?

The [bounded-speed example](../science/lipschitz.md) uses a common path
with random signs at fixed knots. [The routing check](check_routing.py)
fixes eight times and enumerates all 16 paths and 64 measurement records
under each hypothesis. A position reading chooses a nearby or distant
partner for a SWAP test. Its result and a second position reading choose
the next pair. Both leftover photons receive individual measurements.

| Signal | Total variation between persistent and redrawn paths | Sum of expected final marginal divergences | Visit bound |
| --- | ---: | ---: | ---: |
| One point | 0.1216354 | 3.005093 | 4.412451 |
| Two points | 0.0840100 | 1.981369 | 2.813241 |

The script checks the relative entropy chain rule and the posterior
bounds to absolute tolerance `1e-11`. Each group contributes the divergence
of the posterior on the knots it touches from their original fair law.
On each record the bound multiplies the full posterior divergence by the
largest visit count for a knot. Omitting that factor would give just
0.877071 and 0.561762 nats on average, too small in both cases.

The timing check uses 51 sites spaced by one tenth of a knot interval.
For all 1,326 unordered pairs including ties, exact rational arithmetic checks
the principal minors after subtracting the claimed eigenvalue bound from
the diagonal. Coincident times must leave a zero eigenvalue.

These finite tests leave the uniform bound over adaptive choices and
the passage to the full limiting experiment to the proofs.
