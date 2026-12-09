#!/usr/bin/env python3
"""Exact finite regression for R27. This is not an asymptotic proof."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[1]


def divisors(n):
    return sum(n % d == 0 for d in range(1, n + 1))


def finite_cover(a0, radii, hmax):
    grids = [range(-r * a0, r * a0 + 1) for r in radii]
    sums = Counter(sum(ts) for ts in product(*grids))
    total = sum(sums.values())
    width = 4 * a0
    jmin, jmax = min(sums) + 1, max(sums) + width
    hs = [h for h in range(-hmax, hmax + 1) if h]
    beta = {h: 1 if (h % 3) else -1 for h in hs}
    def z(ell):
        return F((17 * ell * ell + 7 * ell + 3) % 19 - 9, 7)
    energies = {
        j: sum((beta[h] * z(j * h) for h in hs), F(0)) ** 2
        for j in range(jmin, jmax + 1)
    }
    # Direct discrete t average: j-sum is inside the t-sum.
    direct = sum(
        (F(n, total) * sum((energies[j] for j in range(s + 1, s + width + 1)), F(0))
         for s, n in sums.items()), F(0)
    )
    coverage = {
        j: F(sum(n for s, n in sums.items() if 1 <= j - s <= width), total)
        for j in range(jmin, jmax + 1)
    }
    switched = sum((coverage[j] * energies[j] for j in energies), F(0))
    assert direct == switched
    rmax = max(radii)
    cover_bound = F(width, 2 * rmax * a0 + 1)
    assert max(coverage.values()) <= cover_bound

    # Nonzero product multiplicities and the h-Cauchy step.
    nz = [j for j in energies if j]
    mult = Counter(j * h for j in nz for h in hs)
    for ell, count in mult.items():
        assert ell != 0 and count <= 2 * divisors(abs(ell))
    lhs_nz = sum((coverage[j] * energies[j] for j in nz), F(0))
    rhs_nz = cover_bound * len(hs) * sum(
        (count * z(ell) ** 2 for ell, count in mult.items()), F(0)
    )
    assert lhs_nz <= rhs_nz
    zero = coverage.get(0, F(0)) * energies.get(0, F(0))
    assert direct == lhs_nz + zero
    return {
        "a0": a0, "radii": list(radii), "hmax": hmax,
        "grid_points": total, "outputs": len(energies),
        "exact_fubini": True, "nonzero_cauchy_divisor": True,
        "max_coverage": str(max(coverage.values())),
        "coverage_bound": str(cover_bound), "zero_included": zero > 0,
    }


def layer_algebra():
    count = 0
    for a, b, q in product(range(1, 5), repeat=3):
        x, bscale, tail, delta, radius = map(F, [120, 84, 7, 60, 5])
        u, v = bscale / (b * q), bscale / (a * q)
        a0, h = x / q, delta / (a * b * q)
        amp = (a0 / (u * v)) ** 2 / (a * b) ** 2
        first = amp * h * v ** 4 / (radius * tail ** 2) * (1 + u / v) ** 2
        first_expected = x ** 2 * delta / (radius * tail ** 2) * (1 + F(a, b)) ** 2 / (a ** 5 * b * q ** 3)
        second = amp * h * a0 * h * v ** 2 / tail * (1 + u / v) ** 2
        second_expected = x ** 3 * delta ** 2 / (bscale ** 2 * tail) * (1 + F(a, b)) ** 2 / (a ** 4 * b ** 2 * q ** 3)
        assert first == first_expected and second == second_expected
        count += 1
    return count


def mellin_phase_units():
    count = 0
    for u, v, tau, z, xi in product([F(5, 4), F(7, 4)], [F(6, 5), F(9, 5)], [F(1), F(3, 2)], [F(1, 3), F(2, 3)], [F(-13, 2), F(2, 3)]):
        a0, U, V, H, hb = map(F, [90, 17, 23, 12, 4])
        lam = a0 * H / (U * V)
        for h in [F(-4), F(-3), F(3), F(4)]:
            m, n = U * u, V * v
            lhs = a0 * h * (tau * z - xi) / (m * n)
            signed = F(1 if h > 0 else -1)
            aparam = signed * lam * hb / H * (tau * z - xi)
            ey = abs(h) / hb / (u * v)
            assert lhs == aparam * ey
            count += 1
    return count


def floors_and_stops():
    exponents = {
        "old_full_mother": F(39, 20),
        "average_first": F(2) + F(3, 10) - F(7, 20) - F(1, 5),
        "average_second": F(3) + F(3, 10) - F(27, 20) - F(7, 40),
    }
    exponents["nonempty_band_row"] = F(13, 20) + exponents["average_second"] / 2
    exponents["empty_row"] = F(127, 80)
    exponents["row_target"] = F(8, 5)
    exponents["mother_target"] = F(19, 10)
    exponents["soft_gap"] = exponents["row_target"] - exponents["empty_row"]
    exponents["nonempty_gap"] = exponents["row_target"] - exponents["nonempty_band_row"]
    exponents["rough_transition_limit"] = exponents["nonempty_gap"] / 16
    exponents["mellin_transition_limit"] = exponents["nonempty_gap"] / F(5, 2)
    exponents["mellin_kappa_1_50"] = exponents["nonempty_band_row"] + F(5, 2) * F(1, 50)
    assert exponents["average_first"] == F(7, 4)
    assert exponents["average_second"] == F(71, 40)
    assert exponents["nonempty_band_row"] == F(123, 80)
    assert exponents["soft_gap"] == F(1, 80)
    assert exponents["rough_transition_limit"] == F(1, 256)
    assert exponents["mellin_transition_limit"] == F(1, 40)
    assert exponents["mellin_kappa_1_50"] == F(127, 80)
    assert F(1, 40) < F(3, 20) < F(4, 5)
    # Selecting a new coefficient vector for every shift destroys the 1/R gain.
    adaptive = []
    for r in [2, 3, 7, 19]:
        fixed = F(1, r)  # Any fixed unit vector, summed over singleton windows.
        moving = F(r, r)  # The selected vector follows its singleton window.
        assert fixed * r == moving == 1
        adaptive.append({"R": r, "fixed": str(fixed), "adaptive": str(moving)})
    # A nonzero output j=n does not produce h-orthogonality even with d^2|n.
    coherent = []
    for n, m in [(25, 7), (275, 13), (539, 17)]:
        assert gcd(m, n) == 1
        inv = pow(m, -1, n)
        hmax = 4
        assert all((n * h * inv) % n == 0 for h in range(1, hmax + 1))
        coherent.append({"n": n, "m": m, "j": n,
                         "h_count": hmax, "sum_square": hmax ** 2,
                         "diagonal_only": hmax})
    return {k: str(v) for k, v in exponents.items()}, adaptive, coherent


def main():
    covers = []
    for a0, hmax, radii in product([2, 3], [1, 3], [(1,), (3,), (1, 3), (2, 2), (1, 2, 3)]):
        covers.append(finite_cover(a0, radii, hmax))
    exponents, adaptive, coherent = floors_and_stops()
    frozen = HERE.parent / "prior_round26" / "route1" / "spectral_round26.md"
    if not frozen.is_file():
        frozen = WORK / "round26" / "route1" / "spectral_round26.md"
    frozen_hash = sha256(frozen.read_bytes()).hexdigest()
    assert frozen_hash == "b34efaec94609b791da68cfae9b27c2de29afd549268a348e0a647a294b9df1a"
    output = {
        "status": "PASS",
        "scope": "Exact finite regression; not an asymptotic proof or Goldbach certificate.",
        "report_sha256": sha256((HERE / "spectral_round27.md").read_bytes()).hexdigest(),
        "frozen_r26_sha256": frozen_hash,
        "finite_average_cases": covers,
        "exact_layer_substitutions": layer_algebra(),
        "exact_mellin_phase_unit_checks": mellin_phase_units(),
        "rational_exponents": exponents,
        "adaptive_coefficient_stop": adaptive,
        "nonzero_h_coherence_stop": coherent,
    }
    target = HERE / "spectral_round27_certificate.json"
    target.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "average_cases": len(covers),
                      "layer_substitutions": output["exact_layer_substitutions"],
                      "mellin_phase_units": output["exact_mellin_phase_unit_checks"],
                      "report_sha256": output["report_sha256"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
