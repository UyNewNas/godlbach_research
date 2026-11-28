#!/usr/bin/env python3
"""Exact integer certificate for Route 3, Round 30.

Bounds:
  k54(a)=1/4! int f(x1)...f(x4) g_a(1-sum(xi)) dx1..dx4
  k55   =1/5! int f(x1)...f(x4) f(1-sum(xi)) dx1..dx4
where f(x)=1/x on [1/10,1/3], g_a(t)=1/t on [1/3,2a].
For every a<1/4, k54(a)<=k54(1/4).

No numerical quadrature or floating-point rounding is used for the bounds.
Requires only Python 3 standard library.
"""
from decimal import Decimal, localcontext

M = 24000
S = 10**10
G = 10**9
DIGIT_BITS = 160
assert M % 30 == 0
FIRST, LAST = M // 10, M // 3 - 1
COUNT = LAST - FIRST + 1


def fourfold_coefficients(upper):
    # dx/x on [k/M,(k+1)/M] lies between 1/(k+1) and 1/k.
    if upper:
        w = [(S + k - 1) // k for k in range(FIRST, LAST + 1)]
    else:
        w = [S // (k + 1) for k in range(FIRST, LAST + 1)]
    # This guarantees no carries when the encoded polynomial is raised to 4.
    assert COUNT**3 * max(w)**4 < (1 << DIGIT_BITS), "digit overflow"
    base = sum(value << (DIGIT_BITS * i) for i, value in enumerate(w))
    fourth_power = base**4
    mask = (1 << DIGIT_BITS) - 1

    def coeff(index):
        pos = index - 4 * FIRST
        return (fourth_power >> (DIGIT_BITS * pos)) & mask if pos >= 0 else 0

    return coeff


UPPER = fourfold_coefficients(True)
LOWER = fourfold_coefficients(False)


def integral_sandwich(lo, hi):
    """Exact sandwich with common denominator S**4*G.

    t=1-sum(xi) in [(M-K-4)/M,(M-K)/M], K=sum(k_i).
    """
    upper_num = 0
    for ksum in range(M - hi - 4, M - lo + 1):
        denom = max(M - ksum - 4, lo)
        g_ceil = (G * M + denom - 1) // denom
        upper_num += UPPER(ksum) * g_ceil

    lower_num = 0
    for ksum in range(M - hi, M - lo - 4 + 1):
        denom = M - ksum
        g_floor = (G * M) // denom
        lower_num += LOWER(ksum) * g_floor
    return lower_num, upper_num


L54, U54 = integral_sandwich(M // 3, M // 2)
L55, U55 = integral_sandwich(M // 10, M // 3)
SCALE = S**4 * G
LO_NUM = 10 * L54 + 3 * L55
HI_NUM = 10 * U54 + 3 * U55
DEN = 120 * SCALE
assert LO_NUM < HI_NUM
assert 1000 * HI_NUM < 253 * DEN, "certificate failed"

with localcontext() as ctx:
    ctx.prec = 35
    print("M, S, G:", M, S, G)
    print("k54 in [", Decimal(L54) / (24 * SCALE), ",", Decimal(U54) / (24 * SCALE), "]")
    print("k55 in [", Decimal(L55) / (120 * SCALE), ",", Decimal(U55) / (120 * SCALE), "]")
    print("k_hi in [", Decimal(LO_NUM) / DEN, ",", Decimal(HI_NUM) / DEN, "]")
    print("Upper numerator:", HI_NUM)
    print("Upper denominator:", DEN)
    print("Exact check: 1000*upper_numerator < 253*denominator : PASS")
    print("Hence k_hi(a) < 253/1000 for all 0.249<=a<0.25")
