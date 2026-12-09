#!/usr/bin/env python3
"""Run R26 finite diagnostics in an isolated copy; never rewrite frozen inputs."""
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
JOBS = [
    ("conductor_round26_certificate.py", "conductor_round26_certificate.json"),
    ("route1/verify_spectral_round26.py", "route1/spectral_round26_certificate.json"),
    ("route2/ratios_round26_certificate.py", "route2/ratios_round26_certificate.json"),
    ("route2/review_p7_round26_certificate.py", "route2/review_p7_round26_certificate.json"),
    ("route2/review_quaternion_round26_certificate.py", "route2/review_quaternion_round26_certificate.json"),
    ("route3/p7_round26_certificate.py", "route3/p7_round26_certificate.json"),
    ("route3/quaternion_round26_certificate.py", "route3/quaternion_round26_certificate.json"),
    ("route3/review_ratios_round26_certificate.py", "route3/review_ratios_round26_certificate.json"),
]
BINDINGS = {
    "conductor_round26_certificate.json": ("manuscript_sha256", "conductor_round26.md"),
    "route2/ratios_round26_certificate.json": ("report_sha256", "route2/ratios_round26.md"),
    "route2/review_p7_round26_certificate.json": ("source_sha256", "route3/p7_round26.md"),
    "route2/review_quaternion_round26_certificate.json": ("source_sha256", "route3/quaternion_round26.md"),
    "route3/p7_round26_certificate.json": ("manuscript_sha256", "route3/p7_round26.md"),
    "route3/quaternion_round26_certificate.json": ("manuscript_sha256", "route3/quaternion_round26.md"),
    "route3/review_ratios_round26_certificate.json": ("target_sha256", "route2/ratios_round26.md"),
}
EXPECTED = {
    "conductor_round26.md": "fab91fc2b3d67d598203ff74b6586ee641ea6c0062a78e7999c3e33c50cb169b",
    "route1/spectral_round26.md": "b34efaec94609b791da68cfae9b27c2de29afd549268a348e0a647a294b9df1a",
    "route2/ratios_round26.md": "80a57e05f83ec80fee1c1d25deb4767cded01bb50a2432fc8ff23663d97205d3",
    "route3/p7_round26.md": "f5939a9c332e351dc9fca7a2d990f0f43a8a6fd9e44948fd5a6409f3fa9424af",
    "route3/quaternion_round26.md": "fe342c1a28fba7542f3b05f410fe11f1d2034cc62ea1e5abc5071aabde8f69a4",
}

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def inventory(folder):
    return {str(p.relative_to(folder)): digest(p)
            for p in sorted(folder.rglob("*")) if p.is_file()}

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    before = inventory(ROOT / "prior_round25")
    source_hashes = {name: digest(ROOT / name) for name in EXPECTED}
    if source_hashes != EXPECTED:
        raise RuntimeError("A reviewed manuscript changed; review it before reproduction.")
    original = ROOT.parent / "round25"
    old_match = inventory(original) == before if original.is_dir() else None
    if old_match is False:
        raise RuntimeError("Frozen Round25 copy differs from available original.")
    results = []
    with TemporaryDirectory(prefix="goldbach_round26_") as scratch:
        temp = Path(scratch)
        for p in ROOT.rglob("*"):
            rel = p.relative_to(ROOT)
            if p.is_file() and "prior_round25" not in rel.parts and p.suffix in (".py", ".md"):
                dst = temp / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(p, dst)

        def run(job):
            script, certificate = job
            result = subprocess.run([sys.executable, str(temp / script)], cwd=temp,
                                    capture_output=True, text=True, timeout=600)
            if result.returncode:
                raise RuntimeError(f"{script} failed: {result.stderr[-5000:]} {result.stdout[-2000:]}")
            data = json.loads((temp / certificate).read_text())
            status = str(data.get("status", ""))
            if "pass" not in status.lower():
                raise RuntimeError(f"{script}: certificate did not report PASS.")
            binding = BINDINGS.get(certificate)
            if binding and data[binding[0]] != source_hashes[binding[1]]:
                raise RuntimeError(f"{script}: source hash does not match reviewed manuscript.")
            if data.get("goldbach_proved") is True:
                raise RuntimeError("A finite diagnostic falsely reports global proof.")
            return {
                "script": script, "script_sha256": digest(ROOT / script),
                "returncode": result.returncode, "certificate": certificate,
                "certificate_status": status,
                "generated_certificate_sha256": digest(temp / certificate),
                "generated_equals_stored": (temp / certificate).read_bytes() == (ROOT / certificate).read_bytes(),
                "source_binding_verified": bool(binding),
            }

        with ThreadPoolExecutor(max_workers=3) as pool:
            for future in as_completed([pool.submit(run, job) for job in JOBS]):
                item = future.result()
                results.append(item)
                print("PASS " + item["script"], flush=True)
    if inventory(ROOT / "prior_round25") != before:
        raise RuntimeError("Frozen historical copy was modified.")
    if original.is_dir() and inventory(original) != before:
        raise RuntimeError("Available Round25 original was modified.")
    report = {
        "round": 26, "timestamp": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
        "status": "PASS", "python": sys.version, "finite_scripts_passed": len(results),
        "checks": sorted(results, key=lambda x: x["script"]),
        "reviewed_manuscript_hashes": source_hashes,
        "frozen_round25_file_count": len(before),
        "frozen_round25_unchanged": True,
        "available_original_round25_matches": old_match,
        "goldbach_proved": False, "lean_kernel_run": False,
        "scope": "Finite diagnostics and hash bindings only; analytic proofs and upstream source boundaries remain as stated in the manuscripts.",
    }
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "scripts": len(results),
                      "frozen_files": len(before), "goldbach_proved": False}, ensure_ascii=False))

if __name__ == "__main__":
    main()
