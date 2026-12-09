#!/usr/bin/env python3
"""Replay R32 finite diagnostics in isolation; this is not a Goldbach proof checker."""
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


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inventory(folder):
    return {str(p.relative_to(folder)): {"bytes": p.stat().st_size, "sha256": digest(p)}
            for p in sorted(folder.rglob("*")) if p.is_file()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    ledger = json.loads((ROOT / "ledger_round32.json").read_text())
    expected = ledger["proof_hashes"]
    assert ledger["goldbach_proved"] is False and ledger["lean_kernel_run"] is False
    assert ledger["budget"]["R25_charge_count"] == 1
    assert ledger["budget"]["round32_new_admitted_conductor_source_count"] == 0
    assert all(digest(ROOT / name) == h for name, h in expected.items()), "Reviewed source changed"
    old_ledger = json.loads((ROOT / "prior_round31/ledger_round31.json").read_text())
    assert ledger["nodes"][:len(old_ledger["nodes"])] == old_ledger["nodes"], "Historical nodes changed"
    assert len({node["id"] for node in ledger["nodes"]}) == len(ledger["nodes"])
    frozen = json.loads((ROOT / "frozen_round31_inventory.json").read_text())
    assert len(frozen) == 403
    assert inventory(ROOT / "prior_round31") == frozen, "Incomplete or modified frozen R31"
    original = ROOT.parent / "round31"
    original_matches = inventory(original) == frozen if original.is_dir() else None
    assert original_matches is not False, "Available original R31 differs from frozen input"
    results = []
    with TemporaryDirectory(prefix="goldbach_round32_") as scratch:
        isolated = Path(scratch) / "round32"
        shutil.copytree(ROOT, isolated, copy_function=shutil.copyfile)

        def run(job):
            script, certificate = job["script"], job["certificate"]
            process = subprocess.run([sys.executable, str(isolated / script)], cwd=isolated,
                                     capture_output=True, text=True, timeout=300)
            if process.returncode:
                raise RuntimeError(script + "\n" + process.stderr[-3500:] + process.stdout[-2000:])
            record = json.loads((isolated / certificate).read_text())
            assert record.get("status") == "PASS", script
            assert record.get("goldbach_proved") is not True, script
            for key, source in job["bindings"].items():
                value = record
                for part in key.split("::"):
                    value = value[part]
                assert value == expected[source], (script, key, source)
            assert (isolated / certificate).read_bytes() == (ROOT / certificate).read_bytes(), \
                script + ": stored and regenerated certificates differ"
            return {"script": script, "script_sha256": digest(ROOT / script),
                    "certificate": certificate, "certificate_sha256": digest(isolated / certificate),
                    "status": "PASS", "generated_equals_stored": True,
                    "all_bindings_verified": True, "bindings": job["bindings"]}

        with ThreadPoolExecutor(max_workers=3) as pool:
            futures = [pool.submit(run, job) for job in ledger["reproducible_checks"]]
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                print("PASS " + result["script"], flush=True)
        assert inventory(isolated / "prior_round31") == frozen, "A script modified frozen input"
    assert inventory(ROOT / "prior_round31") == frozen
    if original.is_dir():
        assert inventory(original) == frozen
    report = {
        "round": 32, "status": "PASS",
        "timestamp": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
        "python": sys.version,
        "finite_scripts_passed": len(results),
        "checks": sorted(results, key=lambda r: r["script"]),
        "reviewed_source_hashes": expected,
        "frozen_round31_file_count": len(frozen), "frozen_round31_unchanged": True,
        "available_original_round31_matches": original_matches,
        "inherited_nodes_unchanged": len(old_ledger["nodes"]),
        "current_node_count": len(ledger["nodes"]),
        "goldbach_proved": False, "lean_kernel_run": False,
        "new_conductor_original_error_budget_paid": 0,
        "scope": "Exact finite diagnostics, deterministic replay and reviewed-source bindings only. "
                 "General local statements rely on the manuscript proofs and explicit frozen inputs. "
                 "Full source bridges, signed arithmetic energy and each-even-N positivity remain open."
    }
    if args.output:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "scripts": len(results), "frozen_files": len(frozen),
                      "nodes": len(ledger["nodes"]), "goldbach_proved": False}))


if __name__ == "__main__":
    main()
