#!/usr/bin/env python3
"""Exact finite checks for R30. Only Python's standard library is required.

Arithmetic support is genuine: same even N, central reflected prime,
squarefreeness and gcd(m,N)=1. For rational diagnostics ONLY, probability
weights replace log p by p and take delta=1. Amplitudes are explicitly marked
diagnostic rational w/chi/kappa surrogates, not the frozen original weights.
The manuscript's identities hold for the original weights without these
replacements; no finite output proves an arithmetic asymptotic.
"""

from collections import defaultdict
from fractions import Fraction as R
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
MAIN = HERE / "ratios_round30.md"
OUT = HERE / "ratios_round30_certificate.json"
EXPECTED_MAIN_SHA256 = "4ef473382cf51c1b1d5deaf8ca2a7ff7f40ed43338e4e42d3a25aaf0cefe67f2"


def factors(n):
    out = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def isprime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def mobius(n):
    fs = factors(n)
    return 0 if len(fs) != len(set(fs)) else (-1) ** len(fs)


def mean(v, law):
    return sum((p * t for p, t in zip(law, v)), R(0))


def norm2(v, law):
    return mean([t * t for t in v], law)


def finite_source(N, y, D):
    assert N % 2 == 0 and D ** 3 <= N ** 2
    small = [q for q in range(2, y + 1) if isprime(q) and N % q]
    records = []
    for p in range((8 * N + 26) // 27, 19 * N // 27 + 1):
        if not isprime(p):
            continue
        m = N - p
        fs = factors(m)
        if gcd(m, N) != 1 or len(set(fs)) != len(fs):
            continue
        b = prod(q for q in fs if q > y)
        labels = [q for q in fs if q > y and 1 < m // q <= D]
        # Explicit diagnostic chi, including a rough-label cutoff.
        kappa = sum((R(q, sum(fs)) for q in labels
                     if (p + m // q + q) % 5 != 0), R(0))
        w = R(1 + p % 7, 7)
        a = w * kappa
        assert 0 <= a <= 1
        weight = p * prod((R(q - 1, q) for q in fs), start=R(1))
        records.append(dict(N=N, p=p, m=m, fs=set(fs), b=b, labels=labels,
                            x=tuple(int(m % q == 0) for q in small),
                            sigma=mobius(b), a=a, w=w, kappa=kappa,
                            weight=weight))
    Z = sum((r["weight"] for r in records), R(0))
    assert Z > 0
    law = [r["weight"] / Z for r in records]
    xs, blocks = defaultdict(list), defaultdict(list)
    for i, rec in enumerate(records):
        xs[rec["x"]].append(i)
        blocks[(rec["x"], rec["sigma"])].append(i)
    U = [r["a"] * r["sigma"] for r in records]
    F, H, V, psi = [[R(0)] * len(records) for _ in range(4)]
    stats = {}
    for x, ix in xs.items():
        mass = sum(law[i] for i in ix)
        pos = [i for i in ix if records[i]["sigma"] == 1]
        neg = [i for i in ix if records[i]["sigma"] == -1]
        mp = sum((law[i] for i in pos), R(0))
        mn = mass - mp
        p = mp / mass
        ap = sum((law[i] * records[i]["a"] for i in pos), R(0)) / mp if mp else R(0)
        am = sum((law[i] * records[i]["a"] for i in neg), R(0)) / mn if mn else R(0)
        s, mx = ap + am, 2 * p - 1
        fx = sum(law[i] * U[i] for i in ix) / mass
        assert fx == p * ap - (1 - p) * am
        for i in ix:
            F[i] = fx
            psi[i] = records[i]["sigma"] - mx
            H[i] = s * psi[i] / 2
            V[i] = U[i] - F[i] - H[i]
        stats[x] = dict(ix=ix, mass=mass, pos=pos, neg=neg, p=p, s=s, ap=ap, am=am)
    return records, law, xs, blocks, U, F, H, V, psi, stats


def projection_checks(src):
    records, law, xs, blocks, U, F, H, V, psi, stats = src
    O = sum(s["mass"] * s["p"] * (1 - s["p"]) * s["s"] ** 2 for s in stats.values())
    assert norm2(H, law) == O
    assert mean([a * b for a, b in zip(H, V)], law) == 0
    assert norm2([u - f for u, f in zip(U, F)], law) == O + norm2(V, law)
    h = [R(rec["m"] % 11 - 5, 7) for rec in records]
    g = [R(sum(rec["x"]) - 1, 5) for rec in records]
    Kh = [R(0)] * len(records)
    nonreversible_blocks = 0
    for ix in blocks.values():
        mass = sum(law[i] for i in ix)
        assert sum(law[i] * V[i] for i in ix) == 0
        # Directed stationary cycle, with unequal holding probabilities.
        # This checks the nonreversible version, not only an orthogonal kernel.
        flow = min(law[i] for i in ix) / 2
        for j, i in enumerate(ix):
            nxt = ix[(j + 1) % len(ix)]
            Kh[i] = h[i] + flow / law[i] * (h[nxt] - h[i])
        assert sum(law[i] * Kh[i] for i in ix) == sum(law[i] * h[i] for i in ix)
        if len(ix) >= 3:
            nonreversible_blocks += 1
    drift = [a - b for a, b in zip(h, Kh)]
    residual = [u - gg - d for u, gg, d in zip(U, g, drift)]
    rhs = O + norm2([f - gg for f, gg in zip(F, g)], law)
    rhs += norm2([vv - d for vv, d in zip(V, drift)], law)
    assert norm2(residual, law) == rhs
    # Sharpness under exact resampling in each (X,sigma) block: K0 V=0.
    assert norm2([u - f - vv for u, f, vv in zip(U, F, V)], law) == O
    B = mean([pp * u for pp, u in zip(psi, U)], law)
    v = norm2(psi, law)
    assert B == sum(2 * s["mass"] * s["p"] * (1 - s["p"]) * s["s"] for s in stats.values())
    assert 0 <= B <= 1 and B * B <= v * O
    return dict(nonempty_X_fibres=len(xs), parity_blocks=len(blocks),
                nonreversible_stationary_blocks=nonreversible_blocks,
                O=str(O), B=str(B), v=str(v))


def leakage_checks(src):
    records, law, xs, blocks, U, F, H, V, psi, stats = src
    n = len(records)
    B = mean([pp * u for pp, u in zip(psi, U)], law)
    v = norm2(psi, law)
    trials = 0
    ordered_pairs = 0
    for t in (R(1, 2), R(1, 5), R(1, 11)):
        D = [R(0)] * n
        eps = cost = lhs_edge = R(0)
        bound = R(0)
        for x, s in stats.items():
            mass = s["mass"]
            block_mass = {sgn: sum(law[i] for i in s["ix"] if records[i]["sigma"] == sgn)
                          for sgn in (-1, 1)}
            for i in s["ix"]:
                for j in s["ix"]:
                    same = records[i]["sigma"] == records[j]["sigma"]
                    joint = law[i] * law[j] * t / mass
                    if same:
                        joint += law[i] * law[j] * (1 - t) / block_mass[records[i]["sigma"]]
                    mi, mj = records[i]["m"], records[j]["m"]
                    # Non-gradient antisymmetric perturbation is intentional.
                    witness = U[i] - U[j] + R((mi + 2 * mj) % 5 - (mj + 2 * mi) % 5, 13)
                    reverse = U[j] - U[i] + R((mj + 2 * mi) % 5 - (mi + 2 * mj) % 5, 13)
                    assert witness == -reverse
                    D[i] += joint * witness / law[i]
                    eps += joint * (not same)
                    cost += joint * witness ** 2
                    lhs_edge += joint * (psi[i] - psi[j]) * witness / 2
                    bound = max(bound, abs(witness))
                    ordered_pairs += 1
        lhs_vertex = mean([pp * dd for pp, dd in zip(psi, D)], law)
        assert lhs_vertex == lhs_edge
        assert lhs_edge ** 2 <= eps * cost
        assert abs(lhs_edge) <= bound * eps
        residual = [u - f - d for u, f, d in zip(U, F, D)]
        remainder_pairing = mean([pp * rr for pp, rr in zip(psi, residual)], law)
        assert B == remainder_pairing + lhs_edge
        assert remainder_pairing ** 2 <= v * norm2(residual, law)
        for ix in xs.values():
            assert sum(law[i] * D[i] for i in ix) == 0
        trials += 1
    return dict(exchangeable_mixtures=trials, ordered_pair_integrals=ordered_pairs)


def sharp_flux_checks(src):
    records, law, xs, blocks, U, F, H, V, psi, stats = src
    trials = 0
    for x, s in stats.items():
        p, amp, mass = s["p"], s["s"], s["mass"]
        if p in (0, 1):
            continue
        jflux = p * (1 - p) * amp
        for t in (R(1, 3), R(2, 3), R(1)):
            q = t * min(p, 1 - p)
            eps = 2 * q
            drift = {i: R(0) for i in s["ix"]}
            rows = {i: R(0) for i in s["ix"]}
            cost = crossing = R(0)
            for i in s["ix"]:
                si = records[i]["sigma"]
                rhoi = (law[i] / mass) / (p if si == 1 else 1 - p)
                for j in s["ix"]:
                    sj = records[j]["sigma"]
                    rhoj = (law[j] / mass) / (p if sj == 1 else 1 - p)
                    coeff = (p - q if si == 1 else 1 - p - q) if si == sj else q
                    joint = coeff * rhoi * rhoj
                    witness = R(0) if si == sj else (jflux / q) * si
                    rows[i] += joint
                    drift[i] += joint * witness / (law[i] / mass)
                    cost += joint * witness ** 2
                    crossing += joint * (si != sj)
            assert crossing == eps
            assert cost == 4 * jflux ** 2 / eps
            for i in s["ix"]:
                assert rows[i] == law[i] / mass
                assert drift[i] == H[i]
            trials += 1
    return dict(sharp_prescribed_flux_constructions=trials)


def support_checks(src):
    records, law, xs, blocks, U, F, H, V, psi, stats = src
    pairs = two_moves = labels = label_pairs = 0
    for a, b in combinations(records, 2):
        distance = len(a["fs"] ^ b["fs"])
        assert distance != 1
        if a["x"] == b["x"] and distance <= 2:
            assert distance == 2
            assert len(a["fs"] - b["fs"]) == len(b["fs"] - a["fs"]) == 1
            assert a["sigma"] == b["sigma"]
            two_moves += 1
        pairs += 1
    for rec in records:
        cofactor_signs = []
        for q in rec["labels"]:
            sign = mobius(rec["b"] // q)
            assert sign == -rec["sigma"]
            cofactor_signs.append(sign)
            labels += 1
        for a, b in combinations(cofactor_signs, 2):
            assert a == b
            label_pairs += 1
    return dict(actual_support_pairs=pairs, valid_two_factor_moves=two_moves,
                actual_kappa_support_labels=labels, same_m_label_sign_pairs=label_pairs)


def matmul(a, b):
    n, k, m = len(a), len(b), len(b[0])
    out = [[0] * m for _ in range(n)]
    for i in range(n):
        for t in range(k):
            if a[i][t]:
                for j in range(m):
                    if b[t][j]:
                        out[i][j] += a[i][t] * b[t][j]
    return out


def twisted(a, signs):
    return [[signs[i] * a[i][j] * signs[j] for j in range(len(a))]
            for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def gauge_checks(src):
    records, law, xs, blocks, U, F, H, V, psi, stats = src
    candidates = [s for s in stats.values() if s["pos"] and s["neg"] and len(s["ix"]) >= 6]
    assert candidates
    s = max(candidates, key=lambda a: len(a["ix"]))
    chosen = [s["pos"][0], s["neg"][0]]
    chosen += [i for i in s["ix"] if i not in chosen][:4]
    rec = [records[i] for i in chosen]
    n = len(rec)
    signs = [r["sigma"] for r in rec]
    mass = sum(law[i] for i in chosen)
    rho = [law[i] / mass for i in chosen]
    K = [rho[:] for _ in chosen]
    Ks = twisted(K, signs)
    assert all(sum(Ks[i][j] * signs[j] for j in range(n)) == signs[i] for i in range(n))
    # A graph on actual same-X points; no random-edge or primality independence.
    A = [[0 if i == j else 1 + (rec[i]["m"] + rec[j]["m"]) % 4
          for j in range(n)] for i in range(n)]
    As = twisted(A, signs)
    ap, asp = A, As
    vertex_traces = []
    for k in range(1, 7):
        assert asp == twisted(ap, signs)
        assert trace(ap) == trace(asp)
        vertex_traces.append(str(trace(ap)))
        ap, asp = matmul(ap, A), matmul(asp, As)
    edges = [(i, j) for i in range(n) for j in range(n) if i != j]
    headsign = [signs[j] for i, j in edges]
    B = [[A[j][w] if j == v and w != i else 0 for v, w in edges]
         for i, j in edges]
    Bs = [[signs[j] * signs[w] * B[e][f] for f, (v, w) in enumerate(edges)]
          for e, (i, j) in enumerate(edges)]
    assert Bs == twisted(B, headsign)
    bp, bsp = B, Bs
    nb_traces = []
    for k in range(1, 7):
        assert bsp == twisted(bp, headsign)
        assert trace(bp) == trace(bsp)
        assert sum(x * x for row in bp for x in row) == sum(x * x for row in bsp for x in row)
        nb_traces.append(str(trace(bp)))
        bp, bsp = matmul(bp, B), matmul(bsp, Bs)
    amplitudes = [[r["a"] for r in rec], [r["w"] for r in rec], [r["kappa"] for r in rec]]
    def diagonal_word(base, marks):
        current = None
        for mark in marks:
            factor = [[mark[i] * val for val in row] for i, row in enumerate(base)]
            current = factor if current is None else matmul(current, factor)
        return trace(current)
    assert diagonal_word(A, amplitudes) == diagonal_word(As, amplitudes)
    edgeamps = [[mark[j] for i, j in edges] for mark in amplitudes]
    assert diagonal_word(B, edgeamps) == diagonal_word(Bs, edgeamps)
    # The real sign product around every vertex triangle is +1.
    triangles = 0
    for i, j, k in combinations(range(n), 3):
        assert (signs[i] * signs[j]) * (signs[j] * signs[k]) * (signs[k] * signs[i]) == 1
        triangles += 1
    return dict(actual_vertex_ids=[r["m"] for r in rec], vertex_matrix_order=n,
                nonbacktracking_order=len(edges), checked_powers=6,
                vertex_traces=vertex_traces, nonbacktracking_traces=nb_traces,
                diagonal_amplitude_words=2, positive_actual_cycle_products=triangles)


def explicit_three_bit_example():
    N, y, D = 7014, 7, 300
    a, b = 23 * 211, 23 * 11 * 17
    for m in (a, b):
        assert isprime(N - m) and gcd(m, N) == 1 and mobius(m) != 0
        assert 8 * N <= 27 * m <= 19 * N
        assert 1 < m // 23 <= D and D ** 3 <= N ** 2
    fa, fb = set(factors(a)), set(factors(b))
    assert len(fa ^ fb) == 3
    assert {q for q in fa if q <= y} == {q for q in fb if q <= y}
    assert mobius(a) == -mobius(b)
    return dict(N=N, m=a, reflected_prime=N-a, m_prime=b, reflected_prime_prime=N-b,
                common_kappa_support_label=23, diagnostic_y=y, D=D,
                different_factor_bits=sorted(fa ^ fb), original_chi_not_asserted=True)


def main():
    digest = sha256(MAIN.read_bytes()).hexdigest()
    assert digest == EXPECTED_MAIN_SHA256
    report = dict(status="PASS", main=MAIN.name, main_sha256=digest,
                  scope="finite rational identities and genuine arithmetic support only; no asymptotic signed cancellation")
    cases = []
    sources = []
    for N, y, D in ((300, 7, 40), (1000, 7, 80), (7014, 7, 300)):
        src = finite_source(N, y, D)
        sources.append(src)
        case = dict(N=N, diagnostic_y=y, D=D, support_points=len(src[0]))
        case["projection"] = projection_checks(src)
        case["support"] = support_checks(src)
        if N <= 1000:
            case["leakage"] = leakage_checks(src)
            case["sharp_flux"] = sharp_flux_checks(src)
        cases.append(case)
    report["cases"] = cases
    report["three_bit_example"] = explicit_three_bit_example()
    report["gauge"] = gauge_checks(sources[-1])
    report["frozen_original_weights_replaced_in_manuscript"] = False
    report["diagnostic_replacements"] = ["delta=1", "log(p) replaced by p in rational probability only",
                                           "explicit rational diagnostic amplitude; frozen w/chi not inferred"]
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "main_sha256": digest,
                      "support_points": sum(c["support_points"] for c in cases),
                      "nonempty_X_fibres": sum(c["projection"]["nonempty_X_fibres"] for c in cases),
                      "sharp_flux_constructions": sum(c.get("sharp_flux", {}).get("sharp_prescribed_flux_constructions", 0) for c in cases),
                      "output": str(OUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
