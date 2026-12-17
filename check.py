"""Finite checks for the conditional prime-bases note. Python 3.9+, no dependencies.
All comparisons below are exact. No claim is made to verify the source theorems.
Run with python check.py from any directory.
"""
from fractions import Fraction as F


def require(condition, *context):
    if not condition:
        raise ArithmeticError(context)


def log_bounds(n, terms=90):
    """Bound log(n) by the series for twice atanh((n-1)/(n+1))."""
    r = F(n-1, n+1)
    lower = 2 * sum(r**(2*j+1)/(2*j+1) for j in range(terms))
    error = 2 * r**(2*terms+1) / ((2*terms+1)*(1-r*r))
    return lower, lower + error


def check_rates():
    l2, h2 = log_bounds(2)
    l3, h3 = log_bounds(3)
    require(F('.69') < l2 < h2 < F('.70') and 1 < l3 < h3 < F('1.10'))
    s, r, u, v = map(F, ('.146745', '.1325', '.04202', '.05112'))
    gamma0 = F('.12199')
    require(s == F('.29349')/2 and F('.107545')/2 > v > u)
    saving = 4*gamma0 - 4*s + F('.3065')
    require(saving == F('.20748'))
    require((4*gamma0+3*s)/7 > r and s > r)
    # At 3 in the unmeasured term, Section 6.3 and Lemma 5.2 of [O].
    for m in (1, 2, 3):
        ell = max(F(1, 2), F(3, 2)-F(m, 3))
        loss = F(5, 13)*ell-F(4, 13)*min(ell, F(1, 3))
        require(loss == F(7, 78) + F(5, 39)*(3-m))
    common = F('.313')+(F(1, 4)+F(7, 78))*h3-F('.256040')
    require(s-saving < 0 and r-F(4, 13) < 0)
    require(common+(s-saving)*l2 < F('.39'))
    require(common+(r-F(4, 13))*l2 < F('.31'))
    require((s+u-F(1, 6))*F(39, 5) > F('.17'))
    require((s+v-F(1, 6))*F(39, 5) > F('.24'))
    require(F('.39')*F(39, 5) < F('3.1'))
    require((r+u-F(1, 6))*40 > F('.31'))
    # Exponents and search endpoints.
    require((F(3)-F('2.4325')-F(1, 2))*30 > 2)
    require((5*F('.24')-1)*30*l2 > F('3.1'))
    require(F('3.1')/F('.17') < 27*l2)
    require(40 < 58*l2 and 58 < 7*9)
    require(F('3.1')/(F('.24')-F(1, 5)) == F('77.5') < 113*l2)
    require((F('.24')*11-1)*2 > F('3.1'))
    print("Verified the rational comparisons and search bounds.")


def root(n, k):
    """Unique r with r**k <= n < (r+1)**k, by integer bisection."""
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    require(lo**k <= n < hi**k)
    return lo


def small_linear():
    count = 0
    for x in range(4, 113, 2):
        for z in range(3, 11):
            b = root(1 << x, z) + 1
            a = b**z - (1 << x)
            count += 1
            require(not (a > 1 and a % 2 and b % 2 and b > a*a), a, b, x, 1, z)
    print("Linear term:", count, "pairs (x,z), no solution.")


def small_powers():
    count = 0
    for a in range(3, 512, 2):
        for y in range(3, 40):
            p = a**y
            if p >= (1 << 58):
                break
            for x in range(2, 59, 2):
                n = p + (1 << x)
                if n >= (1 << 58):
                    break
                for z in range(3, 20):
                    if (a*a+1)**z > n:
                        break
                    b = root(n, z)
                    count += 1
                    require(b**z != n, a, b, x, y, z)
    print("Higher powers:", count, "integer roots tested, no solution.")


def check_examples():
    cases = {
        (2, 3, 5): ((1, 1, 1), (4, 2, 2)),
        (2, 3, 11): ((1, 2, 1), (3, 1, 1)),
        (2, 5, 3): ((1, 2, 3), (2, 1, 2)),
        (2, 7, 3): ((1, 1, 2), (5, 2, 4)),
        (3, 5, 2): ((1, 1, 3), (1, 3, 7), (3, 1, 5)),
        (3, 13, 2): ((1, 1, 4), (5, 1, 8)),
    }
    for (a, b, c), solutions in cases.items():
        require(all(a**x + b**y == c**z for x, y, z in solutions))
    print("All 13 listed solutions verified. Exhaustion for these bases uses [LSS].")


if __name__ == "__main__":
    check_rates()
    check_examples()
    small_linear()
    small_powers()
