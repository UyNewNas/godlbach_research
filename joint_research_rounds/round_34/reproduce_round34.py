#!/usr/bin/env python3
"""Replay R34 exact finite diagnostics in isolation; not a Goldbach proof checker."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo
import json
import os
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parent

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def inventory(folder):
    return {str(p.relative_to(folder)):{"bytes":p.stat().st_size,"sha256":digest(p)}
            for p in sorted(folder.rglob("*")) if p.is_file()}

def read_json(path):
    return json.loads(path.read_text())

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,
                        help="Optional verification receipt outside this immutable bundle")
    args=parser.parse_args()
    if args.output and args.output.resolve().is_relative_to(ROOT):
        raise ValueError("Write the optional replay receipt outside the bundle.")
    before=inventory(ROOT)
    ledger=read_json(ROOT/"ledger_round34.json")
    assert ledger["round"]==34
    assert ledger["goldbach_proved"] is False and ledger["lean_kernel_run"] is False
    assert ledger["budget"]["R25_charge_count"]==1
    assert ledger["budget"]["superseded_price_charged"] is False
    assert ledger["budget"]["round34_new_admitted_conductor_source_count"]==0
    expected=ledger["proof_hashes"]
    for path,h in expected.items():
        assert digest(ROOT/path)==h,("Reviewed source changed",path)
    for review,paths in ledger["review_bindings"].items():
        content=(ROOT/review).read_text()
        for path in paths:
            assert expected[path] in content,("Review binding missing",review,path)
    prior_ledger=read_json(ROOT/ledger["prior_ledger"])
    assert digest(ROOT/ledger["prior_ledger"])==ledger["prior_ledger_sha256"]
    old_count=len(prior_ledger["nodes"])
    assert old_count==ledger["inherited_node_count"]==232
    assert ledger["nodes"][:old_count]==prior_ledger["nodes"],"Historical nodes changed"
    ids={n["id"] for n in ledger["nodes"]}
    assert len(ids)==len(ledger["nodes"])
    assert all(d in ids for n in ledger["nodes"][old_count:] for d in n["requires"])
    historical_annotations=[(n["id"],d) for n in prior_ledger["nodes"]
                            for d in n["requires"] if d not in ids]
    assert len(historical_annotations)==ledger["inherited_dependency_annotation_count"]
    baseline=read_json(ROOT/ledger["frozen_inventory"])
    assert baseline["round"]==33 and baseline["file_count"]==len(baseline["files"])==494
    frozen={entry["path"]:{"bytes":entry["bytes"],"sha256":entry["sha256"]}
            for entry in baseline["files"]}
    assert len(frozen)==494
    assert inventory(ROOT/"prior_round33")==frozen,"Frozen R33 modified or incomplete"
    original=ROOT.parent/"round33"
    original_matches=inventory(original)==frozen if original.is_dir() else None
    assert original_matches is not False,"Available original R33 differs from frozen input"
    results=[]
    with TemporaryDirectory(prefix="goldbach_round34_") as temporary:
        isolated=Path(temporary)/"round34"
        shutil.copytree(ROOT,isolated,copy_function=shutil.copyfile)
        env=os.environ.copy()
        env["PYTHONDONTWRITEBYTECODE"]="1"
        def run(job):
            script,certificate=job["script"],job["certificate"]
            process=subprocess.run([sys.executable,str(isolated/script)],cwd=isolated,
                                   capture_output=True,text=True,timeout=300,env=env)
            if process.returncode:
                raise RuntimeError(script+"\n"+process.stderr[-3500:]+process.stdout[-2000:])
            record=read_json(isolated/certificate)
            assert record.get("status")==job["accepted_status"],script
            for flag in ("goldbach_proved","Goldbach_proved","ABS_proved"):
                assert record.get(flag) is not True,(script,flag)
            for key,source in job["bindings"].items():
                value=record
                for part in key.split("::"):
                    value=value[part]
                assert value==expected[source],(script,key,source)
            assert (isolated/certificate).read_bytes()==(ROOT/certificate).read_bytes(), \
                script+": generated certificate differs from frozen result"
            return dict(script=script,script_sha256=digest(ROOT/script),
                        certificate=certificate,certificate_sha256=digest(isolated/certificate),
                        status="PASS",generated_equals_stored=True,all_bindings_verified=True,
                        bindings=job["bindings"])
        with ThreadPoolExecutor(max_workers=3) as pool:
            futures=[pool.submit(run,job) for job in ledger["reproducible_checks"]]
            for future in as_completed(futures):
                result=future.result()
                results.append(result)
                print("PASS "+result["script"],flush=True)
        assert inventory(isolated/"prior_round33")==frozen,"A script changed frozen historical input"
    assert inventory(ROOT)==before,"A replay changed its source bundle"
    if original.is_dir():
        assert inventory(original)==frozen
    report=dict(
        round=34,status="PASS",timestamp=datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
        python=sys.version,finite_scripts_passed=len(results),
        checks=sorted(results,key=lambda r:r["script"]),reviewed_source_hashes=expected,
        all_review_bindings_verified=True,frozen_round33_file_count=494,
        frozen_round33_unchanged=True,available_original_round33_matches=original_matches,
        inherited_nodes_unchanged=old_count,current_node_count=len(ledger["nodes"]),
        inherited_textual_dependency_annotations_preserved=len(historical_annotations),
        complete_source_bundle_unchanged=True,goldbach_proved=False,lean_kernel_run=False,
        new_conductor_original_error_budget_paid=0,
        scope="Exact finite diagnostics, deterministic replay and reviewed-source bindings only. "
              "General local statements rely on manuscript proofs and explicit frozen inputs. "
              "Full source bridges, signed arithmetic energy and each-even-N positivity remain open.")
    if args.output:
        args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(dict(status="PASS",scripts=len(results),frozen_files=494,
                          nodes=len(ledger["nodes"]),goldbach_proved=False)))

if __name__=="__main__":
    main()

