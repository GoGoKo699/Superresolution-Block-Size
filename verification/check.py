"""Deterministic finite checks for Brownian and bounded-speed imaging."""

from itertools import combinations, product
from math import exp, log, pi, sqrt

import numpy as np

from check_routing import check as check_routing, check_long_gaps


def close(actual, expected, atol=1e-11):
    np.testing.assert_allclose(actual, expected, atol=atol, rtol=0)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def cosine_rows(d):
    """Normalized nonconstant rows acting on d spatial coordinates."""
    j = np.arange(1, d)
    return sqrt(2 / d) * np.cos(pi * np.outer(j, np.arange(d) + 0.5) / d)


def background(d, D):
    return D / (4 * np.sin(pi * np.arange(1, d) / (2 * d)) ** 2)


def check_spectra():
    for d in (2, 3, 4, 7, 16, 31):
        t = np.arange(1, d + 1)
        walk = np.minimum.outer(t, t)
        bridge = walk - np.outer(t, t) / d
        V = cosine_rows(d)
        U = sqrt(2 / d) * np.sin(pi * np.outer(t[:-1], t) / d)
        close(V @ V.T, np.eye(d - 1))
        close(V @ np.ones(d), np.zeros(d - 1))
        close(U @ U.T, np.eye(d - 1))
        close(bridge[-1], np.zeros(d))
        expected = np.diag(background(d, 1))
        close(V @ walk @ V.T, expected)
        close(U @ bridge @ U.T, expected)
    print("Walk contrasts and bridge modes agree for d = 2, 3, 4, 7, 16, 31.")


def check_irregular_groups():
    """Compare an inverted Brownian principal submatrix with its gap precision."""
    count = 0
    for m, r in product((15, 23, 30), (2, 4)):
        for d in range(1, 5):
            diff = np.diff(np.eye(d), axis=0)
            free = 4 * np.sin(pi * np.arange(d) / (2 * d)) ** 2
            for subset in combinations(range(r, m - r + 1), d):
                t = np.array(subset, dtype=float)
                covariance = np.minimum.outer(t, t) - np.outer(t, t) / m
                precision = np.linalg.inv(covariance)
                weighted = diff.T @ (diff / np.diff(t)[:, None])
                # A singleton has both endpoint contributions on the same entry.
                weighted[0, 0] += 1 / t[0]
                weighted[-1, -1] += 1 / (m - t[-1])
                close(precision, weighted)
                eigenvalues = np.linalg.eigvalsh(precision)
                require(np.all(eigenvalues <= free + 2 / r + 1e-11),
                        f"Precision bound failed for m={m}, r={r}, sites={subset}")
                count += 1
    require(count == 41421, "Unexpected number of submatrices")
    print(f"Endpoint contributions and eigenvalue bound checked on {count:,} groups.")


def optical_probabilities(d, n, D, a):
    """Integrate the exact contrast vacuum and single-order probabilities."""
    V = cosine_rows(d)
    increments = V @ np.tril(np.ones((d, d)))
    C = D / n * (increments @ increments.T)
    A = np.eye(d - 1) + 2 * C
    # Multiplying the displacement density by exp(-||x||^2) tilts the Gaussian.
    tilted_variance = np.diag(np.linalg.solve(A, C))
    signs = np.array(list(product((-1, 1), repeat=d)))
    mean = sqrt(a / n) * (V @ signs.T)
    tilted_mean = np.linalg.solve(A, mean)
    vacuum = np.exp(-np.sum(mean * tilted_mean, axis=0)) / sqrt(np.linalg.det(A))
    singles = vacuum * (tilted_variance[:, None] + tilted_mean ** 2)
    return vacuum.mean(), singles.mean(axis=1)


def finite_null_decision(d, n, D, a):
    """Probability of deciding H0 using the specified two- or four-photon rule."""
    p0, p1 = optical_probabilities(d, n, D, a)
    groups = n // d
    # For d=4 allow one order in the slowest contrast across the whole record.
    probability = exp(groups * log(p0))
    if d == 4:
        probability *= 1 + groups * p1[0] / p0
    return probability


def check_decisions():
    n = 10_000_000
    for d, reference in ((2, 0.6532171151651951), (4, 0.6698714951042309)):
        b = background(d, 1)
        for a in (0, 1):
            vacuum, singles = optical_probabilities(d, n, 1, a)
            close(n * singles, b + a, atol=1e-5)
            require(0 <= 1 - vacuum - singles.sum() < 1e-12,
                    "Expected a small multiple-order probability")
        # Check the actual likelihood cut before calculating its probability.
        weights = np.log1p(1 / b)
        cut = (d - 1) / d
        if d == 2:
            require(weights[0] > cut, "Pair threshold")
        else:
            require(weights[0] < cut < min(2 * weights[0], *weights[1:]),
                    "Four-photon threshold")
        null_decisions = []
        for a in (0, 1):
            means = (b + a) / d
            p = exp(-sum(means))
            null_decisions.append(p if d == 2 else p * (1 + means[0]))
        limit = (1 + null_decisions[0] - null_decisions[1]) / 2
        close(limit, reference)
        finite = (1 + finite_null_decision(d, n, 1, 0)
                  - finite_null_decision(d, n, 1, 1)) / 2
        close(finite, limit, atol=1e-6)
        print(f"d={d}: success at n={n:,} is {finite:.8f}, limit {limit:.12f}.")

    # A separate adjacent-pair readout detects odd relative order by SWAP.
    # The relative displacement has variance D/(2n) and shift 0 or ±sqrt(2a/n).
    for D, a in ((1, 0), (1, 1), (0.4, 2)):
        denominator = 1 + 2 * D / n
        odd = 0.5 - (1 + exp(-4 * a / (n * denominator))) / (4 * sqrt(denominator))
        close((n // 2) * odd, D / 4 + a / 2, atol=1e-6)
    print("Pair SWAP means approach D/4 + a/2.")


def check_feedback():
    """Enumerate two-stage Poisson records independently of the value formula."""
    D = 1.1

    def stage(d, duration, a):
        # Return probabilities for no mark, one slow triple mark, and all else.
        slow = duration * (D + a) / 3 if d == 3 else 0
        other = duration * ((D / 3 + a) / 3 if d == 3 else (D / 2 + a) / 2)
        zero = exp(-slow - other)
        return zero, zero * slow, 1 - zero * (1 + slow)

    def branches(t, feedback, a):
        for i, p in enumerate(stage(3, 1 - t, a)):
            d = 3 if feedback and i != 0 else 2
            for q in stage(d, t, a):
                yield p * q

    def error(t, feedback):
        p, q = branches(t, feedback, 0), branches(t, feedback, D)
        return sum(map(min, p, q)) / 2

    # Every record in the last category has likelihood ratio at least
    # 3 exp(-2D/3) > 1, even after a second stage with no further mark.
    require(3 * exp(-2 * D / 3) > 1, "Grouping the remaining outcomes loses evidence")
    grid = range(10_001)
    static = min(error(i / 10_000, False) for i in grid)
    adaptive = error(0.26369982695, True)
    close(static, 0.336204747739055)
    close(adaptive, 0.335844526101375)
    close(min(error(i / 10_000, True) for i in grid), adaptive)
    print(f"Pair/triple error on grid {static:.12f}, with feedback {adaptive:.12f}.")


def check_omitted_band():
    # D = a = 1. Integrating b(x) gives -cot(pi*x/2)/(2*pi).
    high, middle = 1 / (2 * pi), sqrt(2) / (2 * pi)
    require(log(3) > 0.5, "One high-band mark must cross the threshold")
    retained = (1 + exp(-high) - exp(-high - 0.5)) / 2

    def event(a):
        """No mark in the top half, exactly two in the preceding quarter."""
        return exp(-high - middle - 0.75 * a) * (middle + 0.25 * a) ** 2 / 2

    gain = (event(1) - event(0)) / 2
    close(gain, 0.00952553932505222)
    require(retained + gain > 0.67731, "Expected a strict improvement")
    print(f"Upper half success {retained:.12f}, with extra event {retained+gain:.12f}.")


if __name__ == "__main__":
    check_spectra()
    check_irregular_groups()
    check_decisions()
    check_feedback()
    check_omitted_band()
    check_long_gaps()
    for signal in (0, 1):
        check_routing(signal)
