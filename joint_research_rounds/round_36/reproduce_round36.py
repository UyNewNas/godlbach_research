#!/usr/bin/env python3
"""Replay R36 finite diagnostics and exact manuscript/review bindings.

No network or nonstandard packages. This is NOT a Goldbach proof checker.
Child scripts execute in a temporary copy with isolated Python interpreters.
Every regenerated certificate must match its frozen JSON byte for byte.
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
    ("conductor_round36_certificate.py", "conductor_round36_certificate.json",
     "PASS_FINITE_RATIONAL_CHECKS"),
    ("route1/spectral_round36_certificate.py",
     "route1/spectral_round36_certificate.json",
     "FINITE_CHECKS_PASS_NOT_GOLDBACH_PROOF"),
    ("route2/ratios_round36_certificate.py",
     "route2/ratios_round36_certificate.json", "PASS"),
    ("route3/route3_round36_certificate.py",
     "route3/route3_round36_certificate.json", "PASS"),
)
MAIN = (
    "conductor_round36.md",
    "route1/spectral_round36.md",
    "route2/ratios_round36.md",
    "route3/p7_round36.md",
    "route3/quaternion_round36.md",
)
REVIEWS = {
    "route1/review_conductor_round36.md": [MAIN[0]],
    "route2/review_spectral_round36.md": [MAIN[1]],
    "route3/review_ratios_round36.md": [MAIN[2]],
    "review_root_round36.md": list(MAIN[1:]),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def deliverables():
    return sorted(p for p in ROOT.rglob("*") if p.is_file()
                  and "__pycache__" not in p.parts
                  and p.suffix != ".pyc"
                  and not any(part.startswith("prior_round") for part in p.parts))


def check_manifest_if_present():
    path = ROOT / "manifest_round36.json"
    if not path.exists():
        return  # Initial archival bootstrap; not a mathematical exemption.
    manifest = read_json(path)
    require(manifest["status"] == "NOT_PROVED", "unexpected manifest status")
    listed = []
    for row in manifest["files"]:
        target = (ROOT / row["path"]).resolve()
        require(target.is_relative_to(ROOT), "manifest path escapes this round")
        data = target.read_bytes()
        require(len(data) == row["bytes"], "manifest bytes: " + row["path"])
        require(sha(data) == row["sha256"], "manifest hash: " + row["path"])
        listed.append(row["path"])
    actual = [p.relative_to(ROOT).as_posix() for p in deliverables() if p != path]
    require(sorted(listed) == sorted(actual), "manifest file inventory differs")


def check_bindings():
    hashes = {p: sha((ROOT / p).read_bytes()) for p in MAIN}
    conductor, spectral, ratios, route3 = [read_json(ROOT / job[1]) for job in JOBS]
    require(conductor["report_sha256"] == hashes[MAIN[0]], "conductor binding")
    require(spectral["main_sha256"] == hashes[MAIN[1]], "spectral binding")
    require(ratios["main_sha256"] == hashes[MAIN[2]], "Ratios binding")
    require(ratios["script_sha256"] == sha((ROOT / JOBS[2][0]).read_bytes()),
            "Ratios script binding")
    for name, expected in route3["bound_files_sha256"].items():
        path = (ROOT / "route3" / name).resolve()
        require(path.is_relative_to(ROOT / "route3"), "route3 binding escape")
        require(sha(path.read_bytes()) == expected, "route3 binding: " + name)
    for review, targets in REVIEWS.items():
        content = (ROOT / review).read_text(encoding="utf-8")
        for target in targets:
            require(hashes[target] in content, review + " binding: " + target)
    for path in deliverables():
        data = path.read_bytes()
        data.decode("utf-8")
        require(not any(b < 32 and b not in (9, 10) for b in data),
                "unexpected control byte: " + str(path.relative_to(ROOT)))
    return hashes


def main():
    require(sys.version_info >= (3, 9), "Python 3.9+ required")
    check_manifest_if_present()
    hashes = check_bindings()
    jobs = []
    with tempfile.TemporaryDirectory(prefix="goldbach-r36-") as directory:
        work = Path(directory) / "round_36"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
            "__pycache__", "*.pyc", "prior_round*"))
        for script, certificate, expected_status in JOBS:
            result = subprocess.run(
                [sys.executable, "-I", str(work / script)], cwd=work,
                capture_output=True, text=True, timeout=60, check=False)
            require(result.returncode == 0,
                    script + " failed:\n" + result.stderr + result.stdout)
            actual = (work / certificate).read_bytes()
            frozen = (ROOT / certificate).read_bytes()
            require(actual == frozen, "frozen JSON differs: " + certificate)
            parsed = json.loads(actual)
            require(parsed["status"] == expected_status,
                    "certificate status: " + certificate)
            jobs.append({
                "script": script, "certificate": certificate,
                "returncode": result.returncode,
                "certificate_status": parsed["status"],
                "frozen_bytes_match": True,
                "certificate_sha256": sha(actual),
            })
    report = {
        "schema_version": 1, "round": 36, "date": "2026-12-09",
        "timezone": "Asia/Shanghai", "status": "PASS_REPLAY_AND_BINDINGS",
        "proof_status": "NOT_PROVED",
        "base_commit": "9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed",
        "runtime": "Python 3.9+ standard library; child interpreters use -I",
        "execution": "Isolated temporary copy; no network; exact frozen JSON comparison",
        "jobs": jobs, "manuscript_sha256": hashes,
        "review_bindings": "PASS",
        "reviews": [{"path": p, "sha256": sha((ROOT / p).read_bytes()),
                     "bound_manuscripts": targets} for p, targets in REVIEWS.items()],
        "utf8_and_control_bytes": "PASS",
        "manifest_policy": "If present, manifest_round36.json is checked before replay, including inventory. Initial archival bootstrap precedes manifest creation.",
        "limits": [
            "Finite diagnostics do not prove infinite-parameter prime estimates.",
            "Manuscript cross-reading by separate agents is not human peer review.",
            "No Lean, nanoda or external formal supplier was executed.",
            "Inherited source and normalization dependencies keep their original scope.",
            "HM12 stays conditional and is unused in the new spectral cubic estimate.",
            "No fixed-N Goldbach positivity, effective final threshold or complete finite coverage is certified.",
        ],
    }
    output = ROOT / "verification_round36.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(json.dumps({"status": report["status"],
                      "proof_status": report["proof_status"],
                      "jobs": len(jobs), "review_bindings": "PASS",
                      "output": output.name}, ensure_ascii=False))


if __name__ == "__main__":
    main()
