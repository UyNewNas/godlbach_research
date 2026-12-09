#!/usr/bin/env python3
"""Run the seven R27 finite certificates in an isolated copy of the bundle."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    "conductor_round27.md": "2b62483ad2666b9139ebd542980f4112bca2dab7c330b37ec317c5110abe13c3",
    "route1/spectral_round27.md": "708a4c1597953cd78aa75f2858a7a549109bc412c75b7914f29e22c0c18e9e79",
    "route2/ratios_round27.md": "b777895106e83dfc0180064a6d05c8d7af9e5fd132f1ce58ddbd036d0a522a97",
    "route3/p7_round27.md": "e8c42ce88e911b8d5793fc4e42e487b23dc14ee95b2e86d5ee3d0101c532ffe4",
    "route3/quaternion_round27.md": "2ee6da31a1ab460146a79869df91949a6753f70f9299e4f9b99e2f0fd6941b63",
    "route1/review_conductor_round27.md": "94e808c4a56db1339c3101c4ec169fd4ba0c92f797f849b4a0ed409ee11f4f47",
    "route2/review_spectral_round27.md": "40f6d730457a115fd9a291f17de73fe8e486a9b23eddf34115cf9d2139110890",
    "route3/review_ratios_round27.md": "bfd184467ecbc4aa4c0b70ffa82381029102ac8b6be4308c316fdf969f0a23ea",
}
JOBS = [
    ("conductor_round27_certificate.py", "conductor_round27_certificate.json",
     {"manuscript_sha256": "conductor_round27.md"}),
    ("route1/verify_spectral_round27.py", "route1/spectral_round27_certificate.json",
     {"report_sha256": "route1/spectral_round27.md"}),
    ("route2/ratios_round27_certificate.py", "route2/ratios_round27_certificate.json",
     {"report_sha256": "route2/ratios_round27.md"}),
    ("route2/review_spectral_round27_certificate.py", "route2/review_spectral_round27_certificate.json",
     {"source_sha256": "route1/spectral_round27.md", "review_sha256": "route2/review_spectral_round27.md"}),
    ("route3/p7_round27_certificate.py", "route3/p7_round27_certificate.json",
     {"manuscript_sha256": "route3/p7_round27.md"}),
    ("route3/quaternion_round27_certificate.py", "route3/quaternion_round27_certificate.json",
     {"manuscript_sha256": "route3/quaternion_round27.md"}),
    ("route3/review_ratios_round27_certificate.py", "route3/review_ratios_round27_certificate.json",
     {"reviewed_manuscript_sha256": "route2/ratios_round27.md", "review_sha256": "route3/review_ratios_round27.md"}),
]

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def inventory(folder):
    return {str(p.relative_to(folder)): digest(p)
            for p in sorted(folder.rglob("*")) if p.is_file()}

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    current = {name: digest(ROOT / name) for name in EXPECTED}
    if current != EXPECTED:
        raise RuntimeError("A reviewed source or review changed; review again before reproducing.")
    frozen = ROOT / "prior_round26"
    before = inventory(frozen)
    if len(before) != 169:
        raise RuntimeError("Expected the complete 169-file frozen R26.")
    original = ROOT.parent / "round26"
    original_matches = inventory(original) == before if original.is_dir() else None
    if original_matches is False:
        raise RuntimeError("Frozen R26 copy differs from available original.")
    results = []
    with TemporaryDirectory(prefix="goldbach_round27_") as folder:
        temp = Path(folder) / "round27"
        shutil.copytree(ROOT, temp)

        def run(job):
            script, certificate, bindings = job
            process = subprocess.run([sys.executable, str(temp / script)], cwd=temp,
                                     capture_output=True, text=True, timeout=180)
            if process.returncode:
                raise RuntimeError(f"{script}: {process.stderr[-4000:]} {process.stdout[-2000:]}")
            output = temp / certificate
            data = json.loads(output.read_text())
            if data.get("status") != "PASS":
                raise RuntimeError(f"{script}: did not report PASS")
            for field, target in bindings.items():
                if data.get(field) != EXPECTED[target]:
                    raise RuntimeError(f"{script}: wrong source binding {field}")
            if data.get("goldbach_proved") is True:
                raise RuntimeError("Finite diagnostics cannot certify Goldbach.")
            same = output.read_bytes() == (ROOT / certificate).read_bytes()
            if not same:
                raise RuntimeError(f"{script}: reproduced certificate differs from stored certificate")
            return {
                "script": script, "script_sha256": digest(ROOT / script),
                "certificate": certificate, "certificate_status": data["status"],
                "certificate_sha256": digest(output), "generated_equals_stored": same,
                "bindings": bindings, "all_bindings_verified": True,
            }

        with ThreadPoolExecutor(max_workers=3) as pool:
            for future in as_completed([pool.submit(run, job) for job in JOBS]):
                result = future.result()
                results.append(result)
                print("PASS " + result["script"], flush=True)
        if inventory(temp / "prior_round26") != before:
            raise RuntimeError("A diagnostic modified the frozen input copy.")
    if inventory(frozen) != before:
        raise RuntimeError("Frozen R26 input changed.")
    if original.is_dir() and inventory(original) != before:
        raise RuntimeError("Available R26 original changed.")
    report = {
        "round": 27, "status": "PASS", "python": sys.version,
        "timestamp": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
        "finite_scripts_passed": len(results),
        "checks": sorted(results, key=lambda item: item["script"]),
        "reviewed_source_hashes": current,
        "frozen_round26_file_count": len(before), "frozen_round26_unchanged": True,
        "available_original_round26_matches": original_matches,
        "goldbach_proved": False, "lean_kernel_run": False,
        "new_conductor_source_paid": False,
        "scope": "Exact finite diagnostics and file bindings; analytic limits and source interfaces remain as stated in the manuscripts.",
    }
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "scripts": len(results),
                      "frozen_files": len(before), "goldbach_proved": False}))

if __name__ == "__main__":
    main()
