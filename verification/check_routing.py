"""Enumerate a feedback experiment and check its information bounds."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import erf, expm1, fsum, log, sqrt


# The four path knots occur at 0, 1/3, 2/3, 1. Photon i arrives at SITES[i]/3.
SITES = (0.10, 0.25, 0.60, 1.10, 1.50, 1.80, 2.40, 2.90)
KNOTS = list(product((-1, 1), repeat=4))
N = len(SITES)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def groups(y):
    """Two position readings guide the choice of disjoint SWAP tests."""
    yield (0,)
    first = (1, 2) if y[0] else (1, 7)
    yield first
    yield (3,)
    second = (4, 5) if y[1] == y[2] else (4, 6)
    yield second
    for i in sorted(set(range(N)) - {0, 3, *first, *second}):
        yield (i,)


def response(group, knots, u):
    """Probability of positive position or antisymmetry, given the knots."""
    x = []
    for i in group:
        j = int(SITES[i])
        t = SITES[i] - j
        x.append(1.5 * ((1 - t) * knots[j] + t * knots[j + 1]) / sqrt(N))
    shift = sqrt(u / N)
    if len(x) == 1:
        # In amplitude units a detected position has standard deviation 1/2.
        return sum(1 + erf(sqrt(2) * (x[0] + s * shift)) for s in (-1, 1)) / 4
    return -sum(expm1(-(x[0] - x[1] + (s - r) * shift)**2)
                for s, r in product((-1, 1), repeat=2)) / 8


def information(p, subset):
    """Divergence of the indicated marginal from independent fair signs."""
    mass = Counter()
    for weight, signs in zip(p, KNOTS):
        mass[tuple(signs[j] for j in subset)] += weight
    return fsum(v * log(v * 2**len(subset)) for v in mass.values() if v)


def check_long_gaps():
    """Test the smaller eigenvalue bound using exact principal minors."""
    def row(t):
        j = int(t)
        return {j: 1 - (t - j), j + 1: t - j}

    def dot(x, y):
        return sum(v * y.get(j, 0) for j, v in x.items())

    cases = 0
    for i in range(51):
        for j in range(i, 51):
            t, s = Fraction(i, 10), Fraction(j, 10)
            x, y = row(t), row(s)
            a, b, c = dot(x, x), dot(x, y), dot(y, y)
            low = min(Fraction(1), (s - t)**2) / 16
            require(a >= Fraction(1, 2) and c >= Fraction(1, 2), "Knot variance")
            require((a - low) * (c - low) >= b**2, "Gram lower bound")
            if i == j:
                require(a * c == b**2, "A shared time must allow a dark mode")
            if s - t >= 2:
                require(b == 0, "Far supports must be disjoint")
            cases += 1
    print(f"Long-gap Gram bound checked on {cases} time pairs.")


def check(u):
    joint, fresh = [], []
    local_cost = past = final = charged = 0.0
    tol = 1e-11
    uncharged = 0.0
    for y in product((0, 1), repeat=N - 2):
        # A single persistent sign vector versus independent redraws per group.
        weights = [1 / len(KNOTS)] * len(KNOTS)
        q = 1.0
        subsets = []
        past_sum = cost_sum = 0.0
        plan = list(groups(y))
        require(sorted(i for g in plan for i in g) == list(range(N)), "Label reuse")
        require(sum(len(g) == 2 for g in plan) == N // 4 and len(plan) == len(y),
                "Unexpected pair count")
        for bit, group in zip(y, plan):
            subset = sorted({int(SITES[i]) + d for i in group for d in (0, 1)})
            subsets.append(subset)
            z = fsum(weights)
            p = [v / z for v in weights]
            past_sum += information(p, subset)
            f = [response(group, signs, u) for signs in KNOTS]
            mean = fsum(f) / len(f)
            pred = fsum(v * r for v, r in zip(p, f))
            kl = pred * log(pred / mean) + (1 - pred) * log((1 - pred) / (1 - mean))
            chi = max((r - mean)**2 for r in f) / (mean * (1 - mean))
            require(kl <= 2 * chi * information(p, subset) + tol, "Local information")
            cost_sum += kl
            weights = [v * (r if bit else 1 - r) for v, r in zip(weights, f)]
            q *= mean if bit else 1 - mean

        z = fsum(weights)
        joint.append(z)
        fresh.append(q)
        posterior = [v / z for v in weights]
        visits = Counter(j for subset in subsets for j in subset)
        final_sum = fsum(information(posterior, subset) for subset in subsets)
        full = information(posterior, range(4))
        bound = max(visits.values()) * full
        uncharged += z * full
        require(final_sum <= bound + tol, "Pathwise visit bound")
        local_cost += z * cost_sum
        past += z * past_sum
        final += z * final_sum
        charged += z * bound

    require(abs(fsum(joint) - 1) < tol and abs(fsum(fresh) - 1) < tol, "Record mass")
    divergence = fsum(p * log(p / q) for p, q in zip(joint, fresh))
    require(abs(divergence - local_cost) < tol, "Chain rule")
    require(past <= final + tol and final <= charged + tol, "Posterior bounds")
    require(final > uncharged + tol, "Expected repeated visits to matter")
    tv = fsum(abs(p - q) for p, q in zip(joint, fresh)) / 2
    require(tv > 1e-3, "Expected distinct finite experiments")
    print(f"u={u}, TV={tv:.7f}, KL={divergence:.7f}, "
          f"full KL={uncharged:.6f}, bounds {past:.6f} <= {final:.6f} <= {charged:.6f}")


if __name__ == "__main__":
    check_long_gaps()
    for signal in (0, 1):
        check(signal)
