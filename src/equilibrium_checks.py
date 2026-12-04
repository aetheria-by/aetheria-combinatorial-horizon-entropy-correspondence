"""Selected numerical checks for the mathematical equilibrium analysis.

This script reproduces selected roots, slopes, and a boundary coefficient.
It is not a physical simulation or a validation of the assumed cosmological law.
"""

import mpmath as m

m.mp.dps = 70
pi = m.pi


def L1(x):
    A = pi * x * x
    return 1 + m.lambertw(A / m.e)


def F1(x):
    return 1 - x / L1(x)


def Q(x):
    return m.loggamma(1 + m.exp(x)) - pi * x * x


def Fstar(x):
    # n* is the n > 1 root; at x > 0 solve logGamma(n + 1) = A.
    A = pi * x * x
    n = m.findroot(
        lambda n: m.loggamma(n + 1) - A,
        (1 + m.mpf("1e-50"), m.e**x * 1.1 + 1),
    )
    return 1 - x / m.log(n)


def eq1(x):
    return L1(x) - x


# The exact Q zeros correspond to equilibria of Fstar; use bracketing guesses.
r1 = m.findroot(eq1, (1.1, 3.0))
r2 = m.findroot(Q, (m.mpf(".1"), m.mpf(".2")))
r3 = m.findroot(Q, (m.mpf("2"), m.mpf("3")))
print("n1 root", m.nstr(r1, 60))
print("n1 Fprime", m.nstr(m.diff(F1, r1), 60))
print("n1 L", m.nstr(L1(r1), 40), "n1", m.nstr(m.exp(L1(r1)), 40), "A", m.nstr(pi * r1 * r1, 40))
for r in [r2, r3]:
    A = pi * r * r
    n = m.findroot(lambda n: m.loggamma(n + 1) - A, (1, m.e**r))
    Fp = m.diff(Fstar, r)
    print("exact root x", m.nstr(r, 60))
    print("A", m.nstr(A, 50), "n*", m.nstr(n, 50), "lnn", m.nstr(m.log(n), 50), "Fprime", m.nstr(Fp, 50))
    print("Qprime", m.nstr(m.diff(Q, r), 40))

# Small-x expansion and finite-time boundary coefficient.
b = 1 - m.euler
print("b", m.nstr(b, 50), "b/pi", m.nstr(b / pi, 50), "finite hit coefficient pi/(2b)", m.nstr(pi / (2 * b), 50))

# Sample values for the exact auxiliary function and its derivatives.
for z in [0, m.mpf(".1"), m.mpf(".2"), m.mpf("1"), m.mpf("2"), m.mpf("3"), m.mpf("5")]:
    print(
        "sample",
        z,
        "Q",
        m.nstr(Q(z), 25),
        "Qprime",
        m.nstr(m.diff(Q, z), 25),
        "Qsecond",
        m.nstr(m.diff(Q, z, 2), 25),
        "Qthird",
        m.nstr(m.diff(Q, z, 3), 25),
    )
