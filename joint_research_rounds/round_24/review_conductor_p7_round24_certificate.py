#!/usr/bin/env python3
"""Independent R24 P5/P7 type audit, using restricted-growth partitions.

Does not import the author's enumerator or canonicalization routine.
Analytic justification and precise scope are in review_conductor_p7_round24.md.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
SCALE = 10**6
WINDOWS = {
    "P7": ((380000, 220000, 308000, 480000, 155850, 348065),
           (382000, 310000, 398000, 480500, 171600, 364000)),
    "P5": ((355400, 194500, 322100, 355000, 195050, 449350),
           (355600, 322300, 449900, 355300, 195350, 449950)),
}
perms = tuple(permutations(range(3)))
assignments = tuple(
    tuple(p) + tuple(3 + i for i in q)
    for p, q in product(perms, repeat=2)
) + tuple(
    tuple(3 + i for i in p) + tuple(q)
    for p, q in product(perms, repeat=2)
)
assert len(set(assignments)) == 72


def partitions(n):
    """All set partitions of n ordered positions into <=3 named-by-first blocks."""
    strings = [(0,)]
    for _ in range(1, n):
        strings = [s + (j,) for s in strings
                   for j in range(min(2, max(s) + 1) + 1)]
    return sorted(strings)


def is_reduced(word):
    # It suffices to inspect consecutive occurrences of the same edge.
    last = {}
    for h, edge in enumerate(word):
        if edge in last:
            between = word[last[edge] + 1:h]
            if not any(a != edge[0] and b != edge[1] for a, b in between):
                return False
        last[edge] = h
    return True


@lru_cache(None)
def gap(delta, label):
    lo, hi = WINDOWS[label]
    return min(sum(d * (lo[j] if d > 0 else hi[j])
                   for d, j in zip(delta, assignment))
               for assignment in assignments)


def check_word(word):
    width = 6 + len(word)
    current = [tuple(int(k == j) for k in range(width)) for j in range(6)]
    minima = {label: None for label in WINDOWS}
    max_c = 0
    for h, (row, col) in enumerate(word):
        targets = (row, 3 + col)
        sources = (tuple(3 + k for k in range(3) if k != col),
                   tuple(k for k in range(3) if k != row))
        replacements = []
        for target, (s, t) in zip(targets, sources):
            replacement = tuple(current[s][k] + current[t][k] + int(k == 6 + h)
                                for k in range(width))
            diff = tuple(a - b for a, b in zip(replacement, current[target]))
            assert min(diff[6:]) >= 0, (word, h, target, diff)
            positive = sum(d for d in diff[:6] if d > 0)
            max_c = max(max_c, positive)
            assert sum(replacement[:6]) <= 2 ** (h + 1)
            for label in WINDOWS:
                value = gap(diff[:6], label)
                assert value > 0, (word, h, target, label, value)
                if minima[label] is None or value < minima[label]:
                    minima[label] = value
            replacements.append(replacement)
        for target, replacement in zip(targets, replacements):
            current[target] = replacement
    return minima, max_c


def main():
    original = json.loads((ROOT / "q_p7_round24_certificate.json").read_text())
    original_reports = original["seven_step_types"]["reports"]
    reports = []
    # S(n,k), k<=3. Independent closed count of all row/column type orbits.
    stirling = [1, 0, 0, 0]
    for n in range(1, 8):
        stirling = [0] + [k * stirling[k] + stirling[k - 1] for k in range(1, 4)]
        b3 = sum(stirling)
        strings = partitions(n)
        assert len(strings) == b3
        types = [tuple(zip(row, col)) for i, row in enumerate(strings)
                 for col in strings[i:]]
        assert len(set(types)) == len(types) == b3 * (b3 + 1) // 2
        reduced = sorted(w for w in types if is_reduced(w))
        digest = hashlib.sha256()
        minimum = {label: 10**30 for label in WINDOWS}
        max_c = 0
        for w in reduced:
            digest.update(bytes(3 * i + j for i, j in w))
            digest.update(b"\n")
            small, c = check_word(w)
            max_c = max(max_c, c)
            for label, value in small.items():
                minimum[label] = min(minimum[label], value)
        result = {
            "length": n,
            "restricted_growth_strings": b3,
            "all_type_orbits": len(types),
            "reduced_type_orbits": len(reduced),
            "reduced_types_sha256": digest.hexdigest(),
            "minimum_gap_all_label_symmetries":
                {k: str(Fraction(v, SCALE)) for k, v in minimum.items()},
            "max_positive_initial_exponent_sum": max_c,
        }
        reference = original_reports[n - 1]
        for field in ("length", "all_type_orbits", "reduced_type_orbits",
                      "reduced_types_sha256", "minimum_gap_all_label_symmetries",
                      "max_positive_initial_exponent_sum"):
            assert result[field] == reference[field], (field, result, reference)
        reports.append(result)
    threshold = 7000 * Fraction(19, 400) - 128
    required = 1 + 3 * (2**6 - 1)
    assert threshold == Fraction(409, 2) and threshold > required == 190
    # This threshold also gives A_i > 8 U_bj and B_j > 8 U_ai
    # solely from the loose individual envelopes: product lower constant 1/4.
    assert 7000 * Fraction(19, 400) - 2 > 3
    out = {
        "status": "PASS",
        "scope": "independent finite type coverage and exact signed exponent domination only",
        "construction": "pairs of <=3-block restricted-growth strings, quotient by swapping pair",
        "author_script_imported": False,
        "numeric_parameter_values_sampled": 0,
        "all_72_label_assignments_checked": True,
        "type_reports": reports,
        "log2_ratio_lower_at_threshold": str(threshold),
        "max_required_log2_ratio": required,
        "manuscript_sha256": hashlib.sha256((ROOT / "p7_round24.md").read_bytes()).hexdigest(),
        "author_certificate_sha256": hashlib.sha256((ROOT / "q_p7_round24_certificate.json").read_bytes()).hexdigest(),
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": out["status"], "reports": reports,
                      "threshold": str(threshold), "required": required}, indent=2))


if __name__ == "__main__":
    main()
