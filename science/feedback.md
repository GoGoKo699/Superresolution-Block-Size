# When feedback helps with three photons

In the [Brownian imaging model](model.md) take equal prior probabilities,
$`k=3`$ and $`a=D=11/10`$. The optimal limiting error with feedback is
**0.3358445261**. The smallest limiting error with a partition fixed before
measuring is **0.3362047477**, attained by adjacent triples.

The optimal feedback rule uses two stages. Start with adjacent triples for
about **73.63%** of the photons. If the first stage produces no marks, use
adjacent pairs for the rest. If it produces any mark, keep using triples.
Choose the null hypothesis on no marks or on a single weak triple mark
with no other marks. Choose the alternative in every other case.

The proof below gives the exact allocation and bounds the numerical errors.
It also shows why the first mark affects the choice of group size.

## Rates and likelihoods

Use the [finite-cap reduction and its fixed-partition version](groups.md).
Time is the fraction of the $`n`$ photons used. A group size $`d`$ gives
independent Poisson marks $`j=1,\ldots,d-1`$ at rates
$`b(j/d)/d`$ under the null and $`[b(j/d)+a]/d`$ under the alternative,
where $`b(x)=D/[4\sin^2(\pi x/2)]`$ for $`0\lt x\lt 1`$.
The reduction allows the next action and its duration to depend on the
past. For a fixed partition the allocation can be chosen in advance, even
when the original measurements use feedback.

With $`a=D`$, the three types of marks have the following rates per unit
time spent on their respective actions.

| Action | Mark | Null rate | Alternative rate | Likelihood multiplier |
| --- | --- | ---: | ---: | ---: |
| Pair | $`j=1`$ | $`D/4`$ | $`3D/4`$ | 3 |
| Triple | $`j=1`$, weak | $`D/3`$ | $`2D/3`$ | 2 |
| Triple | $`j=2`$, strong | $`D/9`$ | $`4D/9`$ | 4 |

It suffices to use all the time on pairs and triples. A singleton supplies
no marks, and we can fill unused time with triples whose results we are
free to ignore. Condition on any independent random seed. The following
upper bound on distinguishability will hold for every seed.

For any record let $`t`$ denote the total time spent on pairs **along that
record**. Define the two exponential factors

```math
P(t)=\exp[-D(4/9-7t/36)],\qquad
Q(t)=\exp[-D(10/9-13t/36)].
```

They are the probabilities of no marks under the two hypotheses for a
fixed allocation with pair fraction $`t`$. On an adaptive record the
alternative-to-null likelihood ratio is $`Q(t)/P(t)`$ times the product
of the observed multipliers. Each action is prescribed by the preceding
observations under either hypothesis, so the successive conditional
likelihood ratios multiply.

For $`D=11/10`$ every record satisfies

```math
\frac13\lt e^{-11/15}\le \frac{Q(t)}{P(t)}
=\exp[-D(2/3-t/6)]\lt 1.
```

Thus a pair mark, a strong triple mark or two marks of any kind always
favor the alternative. Only no marks or a sole weak triple mark can favor
the null. Define

```math
G(t)=[P(t)-2Q(t)]_+,\qquad [w]_+=\max(w,0).
```

We have $`G(0)\gt 0`$. The function inside the positive part has derivative
$`D[7P(t)-26Q(t)]/36\lt 0`$, so $`G`$ decreases strictly until it reaches
zero. A sole weak mark therefore favors the null most strongly when the
entire exposure uses triples.

## Exact feedback optimum

Total variation is the sum or integral of the positive part of null mass
minus alternative mass. Denote by $`t`$ the pair duration on the path on
which **no** mark arrives. That path contributes $`P(t)-Q(t)`$.

For a sole weak mark, its time $`u`$ must lie in one of the triple intervals
on the no-mark path. Up to the mark the two paths coincide. Write $`z(u)`$
for the total pair duration on the path with just this mark, including all
actions after it. Its two probability densities with respect to $`du`$ are

```math
\frac D3 P(z(u)),\qquad \frac{2D}3 Q(z(u)).
```

These expressions follow by multiplying the probability of silence before
the mark, the weak rate and the probability of silence afterwards. For a
stage that reports counts only, integrate over the possible times within
the stage. The policy then follows the same continuation throughout that
interval.

The triple intervals on the no-mark path have total length $`1-t`$.
Since $`G(z(u))\le G(0)`$, total variation is at most

```math
B(t)=P(t)-Q(t)+(1-t)\frac D3 G(0).
```

**Every value of this bound is attainable.** Use triples for the first
$`1-t`$ units of time. Switch to pairs only on silence. Then every path
with a sole weak mark uses triples throughout, so $`z(u)=0`$. This proves
equality and justifies the decision rule above. The argument applies to
every finite number of stages, and two stages attain the supremum. The
reduction in [groups.md](groups.md) implements each duration with adjacent
groups, rounding down to whole groups as $`n`$ tends to infinity.

The derivatives are

```math
\begin{aligned}
B'(t)&=\frac D{36}\,[7P(t)-13Q(t)-12G(0)],\\
B''(t)&=\left(\frac D{36}\right)^2[49P(t)-169Q(t)]\lt 0.
\end{aligned}
```

The unique maximizer $`t_*`$ solves $`7P(t_*)-13Q(t_*)=12G(0)`$ in
$`(0,1)`$. The sign checks below enclose it. The optimal limiting error
is $`[1-B(t_*)]/2`$.

## Fixed partitions

A fixed allocation with pair duration $`t`$ has $`z(u)=t`$ for every
possible weak mark. The order of the groups has no effect. Its optimal
error is therefore

```math
R(t)=\frac{1-P(t)+Q(t)-q(t)G(t)}2,\qquad
q(t)=(1-t)D/3.
```

For $`0\lt t\lt 1`$ we have $`G(t)\lt G(0)`$, so $`1-2R(t)\lt B(t)`$.
The endpoints also lose to $`B(t_*)`$ by strict concavity. Continuity on
the compact interval gives a strict gap even after optimizing $`t`$.
Randomization over partitions cannot improve the best fixed value.

To evaluate the minimum, first take $`G(t)\gt0`$. In this region
$`Q/P\lt1/2`$ and $`t\lt1/2`$, since $`P(1/2)-2Q(1/2)\lt0`$.
Consequently $`11/60\lt q\le11/30`$. Differentiation gives

```math
\frac{72R'(t)}{DP(t)}
=5-7q+\frac{Q(t)}{P(t)}(26q-11)
\gt 6q-\frac12\gt 0.
```

Here $`26q-11\lt 0`$ fixes the direction of the inequality.
The minimum in this region is $`R(0)`$. Where $`G(t)=0`$, minimize
$`[1-P(t)+Q(t)]/2`$. Its derivative has the sign of
$`13Q(t)/P(t)-7`$, which increases strictly and vanishes at

```math
t_c=4-\frac6D\log(13/7).
```

The error there exceeds $`R(0)`$. This proves optimality of fixed triples.

## Reproducible bounds

All decimals in these open intervals are rational endpoints. The bounds
concern the limiting experiments.

| Quantity | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| $`t_*`$ | 0.263699826948 | 0.263699826949 |
| $`[1-B(t_*)]/2`$ | 0.335844526101 | 0.335844526102 |
| $`t_c`$ | 0.623422499602 | 0.623422499603 |
| $`R(t_c)`$ | 0.338279026074 | 0.338279026075 |
| $`R(0)`$ | 0.336204747739 | 0.336204747740 |

For $`0\le v\le 11/9`$, let $`S_m(v)=\sum_{i=0}^m(-v)^i/i!`$.
The alternating tail gives
$`S_{21}(v)\le e^{-v}\le S_{20}(v)`$ with width at most
$`(11/9)^{21}/21!\lt1.4\times10^{-18}`$.
Both $`P`$ and $`Q`$ increase with $`t`$. The following Python check uses
those bounds with exact fractions. It brackets the two roots by opposite
signs and propagates the full intervals into the errors.

```python
from fractions import Fraction as F
from math import factorial

D = F(11, 10)

def S(v, m):
    return sum((-v)**i / factorial(i) for i in range(m + 1))

def bounds(l, r):
    def p(t):
        return D * (16 - 7*t) / 36
    def q(t):
        return D * (40 - 13*t) / 36
    return S(p(l), 21), S(p(r), 20), S(q(l), 21), S(q(r), 20)

p, P, q, Q = bounds(0, 0)
g, G = p - 2*Q, P - 2*q
assert g > 0
p, P, q, Q = bounds(F(1, 2), F(1, 2))
assert P - 2*q < 0

def check(l, r, use_feedback, lower, upper):
    l, r = F(l), F(r)
    low, high = (g, G) if use_feedback else (0, 0)
    if l != r:
        p, P, q, Q = bounds(l, l)
        assert 7*p - 13*Q - 12*high > 0
        p, P, q, Q = bounds(r, r)
        assert 7*P - 13*q - 12*low < 0
    p, P, q, Q = bounds(l, r)
    lo = (1 - P + q - (1-l)*D*high/3) / 2
    hi = (1 - p + Q - (1-r)*D*low/3) / 2
    assert F(lower) < lo <= hi < F(upper)

check(".263699826948", ".263699826949", True, ".335844526101", ".335844526102")
check(".623422499602", ".623422499603", False, ".338279026074", ".338279026075")
check("0", "0", True, ".336204747739", ".336204747740")
```

## A simpler reason to mix group sizes

At $`a=D=1`$ the smallest multiplier already satisfies
$`2e^{-2/3}\gt1`$. Any mark favors the alternative. A fixed schedule
with pair fraction $`t`$ has error

```math
\frac{1-\exp(-4/9+7t/36)+\exp(-10/9+13t/36)}2.
```

At $`t=0`$ its derivative is $`e^{-4/9}(13e^{-2/3}-7)/72\lt0`$.
Even without feedback, a small fraction of pairs improves on using
triples everywhere. At $`a=D=11/10`$, the possibility of a sole weak
mark creates the additional gain from feedback proved above.
