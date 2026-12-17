"""Independent finite replay using SymPy perfect-power detection and integer roots."""
from math import isqrt
from sympy import perfect_power, integer_nthroot


def verify():
    roots = gaps = tests = 0
    for z in range(3, 11):
        for n in range(2, 57):
            m = 4**n
            b = int(integer_nthroot(m, z)[0]) + 1
            a = b**z - m
            if a > 1 and a % 2 and b % 2 and isqrt(b-1) >= a:
                raise ValueError((a, b, n, 1, z))
            gaps += 1
    # Construct N first. Only z up to 19 can occur with b >= 11.
    # We count eligible z by successive multiplication, then ask for
    # the maximal perfect-power exponent independently of z.
    for n in range(1, 30):
        for a in range(3, 512, 2):
            y, d = 3, a**3
            while y <= 39 and d + 4**n < 2**58:
                m = d + 4**n
                b0 = a*a+1
                v, z = b0**3, 3
                while v <= m and z <= 19:
                    roots += 1
                    z += 1
                    v *= b0
                if z > 3:
                    tests += 1
                    power = perfect_power(m, big=True)
                    if power:
                        r, e = map(int, power)
                        for j in range(3, z):
                            if e % j == 0:
                                b = r**(e//j)
                                if b > a*a:
                                    raise ValueError((a, b, n, y, j))
                d *= a
                y += 1
    if (gaps, tests, roots) != (440, 18610, 40126):
        raise ValueError((gaps, roots))
    print("Independent enumeration passed:", gaps, "gaps,", tests, "candidate sums,", roots, "eligible powers.")


if __name__ == '__main__':
    verify()
