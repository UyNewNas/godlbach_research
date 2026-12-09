#!/usr/bin/env python3
"""Exact finite diagnostics for the analytic theorem in p7_round26.md.

No finite check is used as a proof for unbounded word length.
Only Python's standard library is required.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import itertools
import json
import random

HERE = Path(__file__).resolve().parent
TYPES = list(itertools.product(range(3), repeat=2))


def nc(v, w):
    return v[0] != w[0] and v[1] != w[1]


def product(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def flow(state, v, t):
    a, b = list(state[:3]), list(state[3:])
    i, j = v
    aa = product(a[k] for k in range(3) if k != i)
    bb = product(b[k] for k in range(3) if k != j)
    a[i], b[j] = a[i] + t * bb, b[j] - t * aa
    return tuple(a + b)


def run(state, word):
    for v, t in word:
        state = flow(state, v, t)
    return state


def legal(prefix, v):
    if v not in prefix:
        return True
    r = len(prefix) - 1 - prefix[::-1].index(v)
    return any(nc(v, w) for w in prefix[r + 1:])


def reduced_word(length, rng):
    word = []
    for _ in range(length):
        opts = [v for v in TYPES if legal(word, v)]
        word.append(rng.choice(opts))
    return word


def reduce_word(word):
    word = [(v, t) for v, t in word if t]
    while True:
        changed = False
        for right, (v, t) in enumerate(word):
            for left in range(right - 1, -1, -1):
                w, u = word[left]
                if nc(v, w):
                    break
                if w == v:
                    combined = u + t
                    word = (word[:left] +
                            ([(v, combined)] if combined else []) +
                            word[left + 1:right] + word[right + 1:])
                    changed = True
                    break
            if changed:
                break
        if not changed:
            return word


def kappa(ll_a, uu_a, ll_b, uu_b):
    values = []
    for i, j in TYPES:
        values += [sum(ll_a[k] for k in range(3) if k != i) - uu_b[j],
                   sum(ll_b[k] for k in range(3) if k != j) - uu_a[i]]
    return min(values)


def gaps_squared(state):
    a, b = state[:3], state[3:]
    pq = abs(product(a) * product(b))
    return {v: F(pq, a[v[0]] ** 2 * b[v[1]] ** 2) for v in TYPES}


def check_exact_gap_transition():
    states = [(128, 129, 130, 131, 132, 133),
              (-128, 129, 130, 131, -132, 133),
              (128, -129, 130, -131, -132, 133)]
    count = 0
    for state, v, t in itertools.product(states, TYPES, [-7, -1, 1, 13]):
        after = flow(state, v, t)
        assert all(after)
        old_g, new_g = gaps_squared(state), gaps_squared(after)
        fa = abs(F(after[v[0]], state[v[0]]))
        fb = abs(F(after[3 + v[1]], state[3 + v[1]]))
        for w in TYPES:
            if w == v:
                multiplier = 1 / (fa * fb)
            elif nc(v, w):
                multiplier = fa * fb
            elif w[0] == v[0]:
                multiplier = fb / fa
            else:
                multiplier = fa / fb
            assert new_g[w] == old_g[w] * multiplier
        assert sum([product(state[:3]), product(state[3:])]) == \
               sum([product(after[:3]), product(after[3:])])
        count += 1
    return count


def check_formal_word(word):
    """Check exact coefficient signs and the constant negative-theta model."""
    width = 8 + len(word)
    v1 = word[0]
    base_vars = {v: k for k, v in enumerate(w for w in TYPES if w != v1)}
    gaps = {v: [0] * width for v in TYPES}
    gaps[v1][8] = -1
    for v, k in base_vars.items():
        gaps[v][k] = 1
        if nc(v, v1):
            gaps[v][8] = 1
    min_constant_gap = None
    max_bits = 0
    for h, v in enumerate(word[1:], 1):
        active = gaps[v][:]
        assert all(x >= 0 for x in active)
        assert any(active[k] for k in range(8))
        assert active[8 + h] == 0
        constant = 3 * sum(active[:8]) - F(sum(active[8:]), 4)
        assert constant >= F(11, 4)
        if min_constant_gap is None or constant < min_constant_gap:
            min_constant_gap = constant
        increment = active[:]
        increment[8 + h] += 1
        assert increment[8 + h] == 1
        for w in TYPES:
            if w == v:
                gaps[w] = [0] * width
                gaps[w][8 + h] = -1
            elif nc(v, w):
                gaps[w] = [a + b for a, b in zip(gaps[w], increment)]
        max_bits = max(max_bits, max(abs(x).bit_length() for x in increment))
    return min_constant_gap, max_bits


def check_actual_paths(rng):
    initial = (128, 129, 130, 131, 132, 133)
    r0 = min(
        [F(product(initial[k] for k in range(3) if k != i), initial[3+j])
         for i, j in TYPES] +
        [F(product(initial[3+k] for k in range(3) if k != j), initial[i])
         for i, j in TYPES])
    assert r0 >= 64
    count, steps, max_bits = 0, 0, 0
    for _ in range(40):
        types = reduced_word(12, rng)
        pars = [rng.choice([-10**20, -7, -1, 1, 13, 10**20]) for _ in types]
        state = initial
        total = product(state[:3]) + product(state[3:])
        prev_height = None
        for h, (v, t) in enumerate(zip(types, pars)):
            before = state
            state = flow(state, v, t)
            assert all(state)
            p, q = product(state[:3]), product(state[3:])
            assert p + q == total and p * q < 0
            height = min(abs(p), abs(q))
            for idx in [v[0], 3+v[1]]:
                assert abs(state[idx]) > abs(before[idx])
                if h > 0:
                    assert abs(state[idx]) > 15 * abs(before[idx])
            if prev_height is not None:
                assert height > 15 * prev_height
            prev_height = height
            assert any(abs(x) > abs(y) for x, y in zip(state, initial))
            max_bits = max(max_bits, max(abs(z).bit_length() for z in state))
            steps += 1
        count += 1
    return dict(paths=count, steps=steps, initial_min_ratio=str(r0),
                max_coordinate_bit_length=max_bits)


def main():
    rng = random.Random(260308)
    windows = {
        "P7": [[".380", ".220", ".308"], [".382", ".310", ".398"],
               [".480", ".15585", ".348065"], [".4805", ".1716", ".364"]],
        "P5": [[".3554", ".1945", ".3221"], [".3556", ".3223", ".4499"],
               [".3550", ".19505", ".44935"], [".3553", ".19535", ".44995"]]
    }
    kap = {key: kappa(*[[F(v) for v in row] for row in rows])
           for key, rows in windows.items()}
    assert kap == {"P7": F(19,400), "P5": F(1333,20000)}
    constants = {
        "d_sum": F(3,2) * F(1,21),
        "gap_loss": F(1,2)+F(1,4)+F(1,14)+F(1,42),
        "theta_loss": F(1,15)+F(1,14)
    }
    assert constants["d_sum"] == F(1,14)
    assert constants["gap_loss"] == F(71,84) < 1
    assert constants["theta_loss"] == F(29,210) < F(1,4)
    # e < 3 gives 64/e > 64/3 > 16 without floating-point arithmetic.
    assert F(64,3) > 16
    formal_count, formal_steps, largest_coeff_bits = 0, 0, 0
    for length in [2, 3, 4, 6, 10, 30, 100, 300]:
        for _ in range(12):
            word = reduced_word(length, rng)
            _, bits = check_formal_word(word)
            formal_count += 1
            formal_steps += length
            largest_coeff_bits = max(largest_coeff_bits, bits)
    initial = (11, 12, 13, 14, 15, 16)
    reduction_checks = 0
    for _ in range(70):
        word = [(rng.choice(TYPES), rng.randint(-2, 2)) for _ in range(7)]
        reduced = reduce_word(word)
        assert run(initial, word) == run(initial, reduced)
        for h, (v, t) in enumerate(reduced):
            assert t and legal([u for u, _ in reduced[:h]], v)
        reduction_checks += 1
    # Deliberate inverse and commuting cancellation.
    for v, w in itertools.product(TYPES, TYPES):
        if not nc(v, w):
            word = [(v, 3), (w, -2), (v, -3), (w, 2)]
            assert reduce_word(word) == []
            assert run(initial, word) == initial
            reduction_checks += 1
    report = {
        "status": "finite exact diagnostics passed; analytic proof is in manuscript",
        "manuscript": "p7_round26.md",
        "manuscript_sha256": sha256((HERE/"p7_round26.md").read_bytes()).hexdigest(),
        "kappa": {k:str(v) for k,v in kap.items()},
        "uniform_threshold_log2_X": {k:str(8/v) for k,v in kap.items()},
        "constants": {k:str(v) for k,v in constants.items()},
        "exact_signed_gap_transition_checks": check_exact_gap_transition(),
        "formal_reduced_word_checks": formal_count,
        "formal_steps": formal_steps,
        "largest_formal_coefficient_bits": largest_coeff_bits,
        "reduction_endpoint_checks": reduction_checks,
        "actual_signed_integer_paths": check_actual_paths(rng),
        "scope": "No primality claim, no Goldbach proof, no finite-to-infinite extrapolation."
    }
    target = HERE/"p7_round26_certificate.json"
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
