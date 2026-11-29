"""Finite checks for the SL2 cross-matrix normal form in research round 38.

These checks verify integer identities only. They are not evidence for Goldbach.
"""

from itertools import product
from math import gcd


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def transpose(A):
    return ((A[0][0], A[1][0]), (A[0][1], A[1][1]))


def determinant(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def gcd_all(*items):
    g = 0
    for item in items:
        g = gcd(g, abs(item))
    return g


J = ((0, 1), (-1, 0))
num_checked = 0
for x, y, z, t in product(range(-3, 4), repeat=4):
    if x*t - y*z != 1:
        continue
    F = ((x, y), (z, t))
    for k, kp in product((-4, -3, -2, -1, 1, 2, 3, 4), repeat=2):
        for a in range(abs(k)):
            if gcd(a, abs(k)) != 1:
                continue
            R = ((1, a), (0, k))
            for ap in range(abs(kp)):
                if gcd(ap, abs(kp)) != 1:
                    continue
                Rp = ((1, ap), (0, kp))
                E = matmul(matmul(transpose(R), F), Rp)
                e11, e12 = E[0]
                e21, e22 = E[1]
                assert determinant(E) == k*kp
                assert gcd_all(e11, e12, e21, e22) == gcd_all(e11, k, kp)
                for j in (0, 1):
                    assert gcd_all(E[0][j], E[1][j]) == gcd_all(E[0][j], k)
                for i in (0, 1):
                    assert gcd_all(E[i][0], E[i][1]) == gcd_all(E[i][0], kp)
                assert (e21-a*e11) % k == 0
                assert (e12-ap*e11) % kp == 0
                assert (e22-a*e12-ap*e21+a*ap*e11) % (k*kp) == 0
                if e11:
                    assert (1 + y*z) % abs(e11) == 0
                num_checked += 1

# A fully integral physical example (p=11, r=3):
p, r = 11, 3
V = ((14, 20), (1, 3))
Vp = ((-8, -49), (1, 2))
assert all((V[0][j] - r*V[1][j]) % p == 0 for j in (0, 1))
assert all((Vp[0][j] - r*Vp[1][j]) % p == 0 for j in (0, 1))
assert determinant(V) == 22 and determinant(Vp) == 33
E = tuple(tuple((V[0][i]*Vp[1][j]-V[1][i]*Vp[0][j])//p for j in (0,1)) for i in (0,1))
assert E == ((2, 7), (4, 17))
assert determinant(E) == 6

print(f"PASS: {num_checked} core factorizations, all exact gcd and congruence identities; physical example passes")
