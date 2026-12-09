#!/usr/bin/env python3
"""Replay exact R35 finite diagnostics; this is not a Goldbach proof checker.

Uses only the Python standard library. Scripts run in an isolated temporary
copy. Existing frozen certificates are compared byte-for-byte. If a manifest
is present, its file hashes are also checked before replay. A manifest proves
file identity, not the mathematical truth of the manuscript.
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
JOBS = (
    ("conductor_round35_certificate.py", "conductor_round35_certificate.json",
     "PASS"),
    ("route1/spectral_round35_certificate.py",
     "route1/spectral_round35_certificate.json",
     "FINITE_CHECKS_PASS_NOT_GOLDBACH_PROOF"),
    ("route2/ratios_round35_certificate.py",
     "route2/ratios_round35_certificate.json", "PASS_FINITE_IDENTITIES_ONLY"),
    ("route2/review_spectral_round35_certificate.py",
     "route2/review_spectral_round35_certificate.json",
     "PASS_FINITE_INDEPENDENT_CHECKS"),
    ("route3/route3_round35_certificate.py",
     "route3/route3_round35_certificate.json", "PASS"),
)
MAIN = (
    "conductor_round35.md",
    "route1/spectral_round35.md",
    "route2/ratios_round35.md",
    "route3/p7_round35.md",
    "route3/quaternion_round35.md",
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_manifest_if_present():
    path = ROOT / "manifest_round35.json"
    if not path.exists():
        return  # First archival bootstrap; not a mathematical exemption.
    manifest = read_json(path)
    require(manifest["status"] == "NOT_PROVED", "unexpected manifest status")
    for row in manifest["files"]:
        target = (ROOT / row["path"]).resolve()
        require(target.is_relative_to(ROOT), "manifest path escapes this round")
        data = target.read_bytes()
        require(len(data) == row["bytes"], "manifest byte count: " + row["path"])
        require(sha(data) == row["sha256"], "manifest hash: " + row["path"])


def check_bindings():
    hashes = {p: sha((ROOT / p).read_bytes()) for p in MAIN}
    conductor = read_json(ROOT / JOBS[0][1])
    spectral = read_json(ROOT / JOBS[1][1])
    independent = read_json(ROOT / JOBS[3][1])
    parity = read_json(ROOT / JOBS[4][1])
    require(conductor["report_sha256"] == hashes[MAIN[0]], "conductor binding")
    require(spectral["main_sha256"] == hashes[MAIN[1]], "spectral binding")
    require(independent["reviewed_main_sha256"] == hashes[MAIN[1]],
            "independent spectral binding")
    for p in MAIN[3:]:
        require(parity["report_sha256"][Path(p).name] == hashes[p],
                "route3 binding: " + p)
    reviews = {
        "route1/review_conductor_round35.md": [MAIN[0]],
        "route3/review_ratios_round35.md": [MAIN[2]],
        "review_root_round35.md": list(MAIN[1:]),
    }
    for review, targets in reviews.items():
        content = (ROOT / review).read_text(encoding="utf-8")
        for target in targets:
            require(hashes[target] in content, review + " binding: " + target)
    return hashes


def main():
    require(sys.version_info >= (3, 9), "Python 3.9+ required")
    check_manifest_if_present()
    hashes = check_bindings()
    jobs = []
    with tempfile.TemporaryDirectory(prefix="goldbach-r35-") as directory:
        work = Path(directory) / "round_35"
        shutil.copytree(
            ROOT, work,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "prior_round*"),
        )
        for script, certificate, expected_status in JOBS:
            result = subprocess.run(
                [sys.executable, "-I", str(work / script)],
                cwd=work, capture_output=True, text=True, timeout=60,
                check=False,
            )
            require(result.returncode == 0,
                    script + " failed:\n" + result.stderr + result.stdout)
            actual = (work / certificate).read_bytes()
            frozen = (ROOT / certificate).read_bytes()
            require(actual == frozen, "frozen certificate mismatch: " + certificate)
            parsed = json.loads(actual)
            require(parsed["status"] == expected_status,
                    "unexpected certificate status: " + certificate)
            jobs.append({
                "script": script,
                "certificate": certificate,
                "returncode": result.returncode,
                "certificate_status": parsed["status"],
                "frozen_bytes_match": True,
                "certificate_sha256": sha(actual),
            })
    report = {
        "schema_version": 1,
        "round": 35,
        "date": "2026-12-09",
        "timezone": "Asia/Shanghai",
        "status": "PASS_REPLAY_AND_BINDINGS",
        "proof_status": "NOT_PROVED",
        "base_commit": "ec256c41eb9e0136901d3029aa2e7b66d47bccbe",
        "runtime": "Python 3.9+ standard library; child interpreters use -I",
        "execution": "Temporary isolated copy; no network; exact frozen JSON comparison",
        "jobs": jobs,
        "manuscript_sha256": hashes,
        "review_bindings": "PASS",
        "manifest_policy": "When present, manifest_round35.json is checked before replay; bootstrap may precede manifest creation.",
        "limits": [
            "Finite diagnostics do not prove any infinite-parameter estimate.",
            "Manuscript proofs were cross-read by separate work agents, not human peer reviewed.",
            "No Lean, nanoda or external formal proof supplier was executed.",
            "Conditional HM12 remains an external dependency.",
            "No original fixed-N Goldbach positivity or effective final threshold is certified.",
        ],
    }
    output = ROOT / "verification_round35.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "proof_status": report["proof_status"],
        "jobs": len(jobs),
        "review_bindings": report["review_bindings"],
        "output": output.name,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

