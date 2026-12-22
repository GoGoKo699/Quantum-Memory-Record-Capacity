"""Compute the long-storage preview cost or run deterministic numerical checks."""
import argparse
from fractions import Fraction
from itertools import product
from math import isclose, log2, sqrt

if not __debug__:
    raise SystemExit("Assertions are required. Run without -O.")


HALF = Fraction(1, 2)


def h(q):
    """Binary entropy in bits, including the endpoints."""
    return -sum(t * log2(t) for t in (float(q), float(1 - q)) if t)


def div(q, a):
    """D(Bernoulli(q) || Bernoulli(a)) for 0 < a < 1."""
    return -h(q) - q * log2(a) - (1 - q) * log2(1 - a)


def placement(p, d):
    """Return reserve fraction s and within-block loss rates a (active), b (reserve)."""
    if 2 * d * (1 - d) >= p:
        return d, p / (2 * (1 - d)), p / (2 * d)
    return (p - d) / (1 - 2 * d), d, 1 - d


def preview_cost(p, k):
    """Minimum bits per site per round for k logical qubits per site."""
    if not 0 < p < HALF:
        raise ValueError("Require 0 < p < 1/2.")
    if not 0 <= k <= 1 - p:
        raise ValueError("Require 0 <= K <= 1 - p. Higher rates are impossible.")
    if k <= HALF - p:
        return 0.0
    d = 1 - p - k
    if 2 * d * (1 - d) < p:
        return h(p) - h(d)
    s, a, b = placement(p, d)
    return max(0.0, h(p) - float(1 - s) * h(a) - float(s) * h(b))


def capacity(p, budget):
    """Invert the increasing part of the curve by bisection."""
    if not 0 < p < HALF or budget < 0:
        raise ValueError("Require 0 < p < 1/2 and a nonnegative preview budget.")
    lo, hi = HALF - p, 1 - p
    if budget == 0:
        return float(lo)
    if budget >= h(p):
        return float(hi)
    for _ in range(55):
        mid = (lo + hi) / 2
        if preview_cost(p, mid) <= budget:
            lo = mid
        else:
            hi = mid
    return float(lo)


def close(x, y):
    assert isclose(x, y, rel_tol=0, abs_tol=2e-12), (x, y)


def check_point(p, d):
    """Compare the reserve and converse formulas and test all four vertices."""
    s, a, b = placement(p, d)
    gamma = log2(b * (1 - b) / (a * (1 - a)))
    tau = log2((1 - a) / (1 - b))
    assert gamma > -1e-12 and b >= a and a + b <= 1 + 1e-12
    assert s * b >= p / 2 - 1e-12
    close(s * b + (1 - s) * a, p)
    close((1 - s) * (1 - 2 * a), 1 - p - d)
    close(s * (2 * b - 1), p - d)
    cost = preview_cost(p, 1 - p - d)
    close(cost, h(p) - s * h(b) - (1 - s) * h(a))
    close(cost, gamma * p / 2 + tau * (p - d) - div(p, a))

    grid = [i / 20 for i in range(21)] + [a, b]
    divergence = {q: div(q, a) for q in grid}
    count = 0
    for q, r, x, y in product(grid, grid, (0, 1), (0, 1)):
        z = max(0.0, q + r - 1)
        w = (1 - q - r + z) * (x + y) / 2 - z
        gap = divergence[q] + divergence[r] - gamma * (q * x + r * y) + 2 * tau * w
        assert gap >= -2e-12, (p, d, q, r, x, y, gap)
        if p == d == 0.25:
            # Also sample the modified coupling in the equality argument.
            if not (1/12 <= q <= 1/4 and 1/12 <= r <= 1/4):
                gap -= 2 * tau * 0.01 * (q * r - z) * (1 - (x + y) / 2)
            assert gap >= -2e-12
            if abs(gap) < 1e-12:
                assert (q, r, x, y) in [(a, a, 0, 0), (b, b, 1, 1)]
        count += 1
    return count, cost


def test():
    points = 0
    for p in (0.01, 0.05, 0.1, 0.2, 0.25, 0.31, 0.45, 0.49):
        close(preview_cost(p, 0), 0)
        close(preview_cost(p, 1 - p), h(p))
        close(capacity(p, 0), 0.5 - p)
        close(capacity(p, h(p)), 1 - p)
        cut = (1 - sqrt(1 - 2 * p)) / 2
        previous = h(p)
        for d in sorted([i / 100 for i in range(1, 51)] + [cut, cut * 0.99, cut * 1.01]):
            count, cost = check_point(p, d)
            assert cost <= previous + 1e-12
            if d < 0.5:
                close(capacity(p, cost), 1 - p - d)
            previous = cost
            points += count
    example = preview_cost(Fraction(1, 4), HALF)
    close(example, 0.07376130822286725)
    print(f"{points} scalar vertex checks passed across both branches.")
    print(f"At p=1/4, K=1/2 the infimum is {example:.15f}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cases = parser.add_mutually_exclusive_group()
    cases.add_argument("--case", nargs=2, metavar=("P", "K"),
                       help="loss probability and storage rate as fractions or decimals")
    cases.add_argument("--budget", nargs=2, metavar=("P", "B"),
                       help="loss probability and preview budget as fractions or decimals")
    args = parser.parse_args()
    if args.case or args.budget:
        try:
            p, value = map(Fraction, args.case or args.budget)
            if args.case:
                print(f"Minimum preview bits per site per round {preview_cost(p, value):.15f}")
            else:
                print(f"Maximum logical qubits per site {capacity(p, value):.15f}")
        except (ValueError, ZeroDivisionError) as error:
            parser.error(str(error))
    else:
        test()
