"""Exact finite-horizon capacity and independent recurrence checks."""
from fractions import Fraction as Q
from itertools import product
import argparse

if not __debug__:
    raise SystemExit("Assertions are required. Run without -O.")


def long_rate(p, beta, lam):
    a = 1 - 2*p
    return min(a, a*(1 + beta/p)/2, (a + lam)/2)


def finite(p, beta, lam, rounds):
    """Return the exact root, shifts after each loss and measurement schedule."""
    if not (0 < p < Q(1, 2) and min(beta, lam) >= 0 and rounds >= 1):
        raise ValueError("Require 0 < p < 1/2, nonnegative budgets and T >= 1")
    r, a = 1-p, 1-2*p
    gamma = a/r
    factors = [1 - gamma**t for t in range(rounds)]
    ceiling = min(a, a*beta/p)
    weights = [p*p*r**(rounds-2-t) for t in range(rounds-1)] + [r]

    def evaluate(y):
        x = [min(lam, min(y, ceiling)*f) for f in factors]
        saving = sum(w*u for w, u in zip(weights, x))
        return (2-r**(rounds-1))*y - a - saving, x

    # Each x is linear between successive clips. Interpolate on the root segment.
    knots = sorted({Q(0), a, ceiling} | {lam/f for f in factors if f and lam/f < ceiling})
    lo, hi = 0, len(knots)-1
    while hi-lo > 1:
        mid = (hi+lo)//2
        if evaluate(knots[mid])[0] < 0:
            lo = mid
        else:
            hi = mid
    l, h = knots[lo], knots[hi]
    left, right = evaluate(l)[0], evaluate(h)[0]
    assert left <= 0 <= right and right-left >= h-l
    y = l - left*(h-l)/(right-left)
    gap, x = evaluate(y)
    assert gap == 0
    return y, x, [v/gamma-u for u, v in zip(x, x[1:])]


def verify(p, beta, lam, rounds):
    y, x, c = finite(p, beta, lam, rounds)
    r, a = 1-p, 1-2*p
    m = y/a
    cap = min(beta, p*m)
    # Reconstruct both entropy trajectories, in bits per site. Invert the
    # piecewise-linear inequality for the gap without using the x formula.
    full, z, parked = p*m, Q(0), Q(0)
    slope = p*p/a
    assert x[0] == 0 and long_rate(p, beta, lam) <= y <= a
    for t, count in enumerate(c):
        assert p*x[t]/a <= count <= cap
        assert not t or count <= c[t-1]
        demand = r*(z + cap)
        z = max(demand/(1+slope), demand - slope*lam)
        full = r*(full-cap) + p*m
        assert x[t+1] == min(z, lam)
        previous = parked
        parked = r*parked + p*m - count
        assert previous <= parked <= 1-m
        assert full + z - x[t+1] == r*parked + p*m
    assert m + parked == 1 and full + z - x[-1] == r-y
    if rounds == 1:
        assert y == a
    else:
        assert (y == a) == (beta >= p and lam >= a*(1-(a/r)**(rounds-1)))
    if rounds == 2:
        assert y == min(a, (a+min(a*beta, r*lam))/(1+p))
    if beta*lam == 0:
        assert y == a/(2-r**(rounds-1))
    return y


def test():
    cases = 0
    for p in (Q(1, 100), Q(1, 10), Q(1, 5), Q(1, 3), Q(49, 100)):
        a = 1-2*p
        for beta, lam in product([0*p, p/3, p/2, p, 2*p],
                                 [0*a, a/10, a/2, 3*a/4, a, 2*a]):
            previous = a
            for t in range(1, 13):
                y = verify(p, beta, lam, t)
                assert y <= previous
                previous = y
                cases += 1
    assert finite(Q(1, 5), Q(1, 10), Q(1, 10), 3) == (
        Q(683, 1360), [Q(0), Q(3, 40), Q(1, 10)], [Q(1, 10), Q(7, 120)])
    assert [long_rate(Q(1, 10), Q(1, 10), Q(i, 5)) for i in range(5)] == [
        Q(i, 10) for i in range(4, 9)]
    print(f"{cases} exact rate and schedule checks passed, plus both worked examples")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", nargs=4, metavar=("P", "BETA", "LAMBDA", "T"),
                        help="rational probabilities and budgets, then integer horizon")
    args = parser.parse_args()
    if args.case:
        p, beta, lam = map(Q, args.case[:3])
        t = int(args.case[3])
        rate, shifts, counts = finite(p, beta, lam, t)
        verify(p, beta, lam, t)
        print("Fixed-duration capacity", rate)
        print("Pending logical dimensions per site", *shifts)
        print("Measurements per site", *counts)
        print("Long-storage capacity", long_rate(p, beta, lam))
    else:
        test()
