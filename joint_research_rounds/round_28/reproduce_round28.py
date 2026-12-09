#!/usr/bin/env python3
"""Reproduce R28 finite checks in an isolated copy; no asymptotic proof certification."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo
import json,shutil,subprocess,sys

ROOT=Path(__file__).resolve().parent
JOBS=[
 ("conductor_round28_certificate.py","conductor_round28_certificate.json",
  {"manuscript_sha256":"conductor_round28.md"}),
 ("route1/spectral_round28_certificate.py","route1/spectral_round28_certificate.json",
  {"main_document_sha256":"route1/spectral_round28.md"}),
 ("route2/ratios_round28_certificate.py","route2/ratios_round28_certificate.json",
  {"report_sha256":"route2/ratios_round28.md"}),
 ("route2/review_route1_round28_certificate.py","route2/review_route1_round28_certificate.json",
  {"source_main_sha256":"route1/spectral_round28.md","review_sha256":"route2/review_route1_round28.md"}),
 ("route3/p7_round28_certificate.py","route3/p7_round28_certificate.json",
  {"manuscript_sha256":"route3/p7_round28.md"}),
 ("route3/quaternion_round28_certificate.py","route3/quaternion_round28_certificate.json",
  {"manuscript_sha256":"route3/quaternion_round28.md"}),
 ("route3/review_ratios_round28_certificate.py","route3/review_ratios_round28_certificate.json",
  {"reviewed_manuscript_sha256":"route2/ratios_round28.md","review_sha256":"route3/review_ratios_round28.md"})
]
def digest(p):return sha256(p.read_bytes()).hexdigest()
def inventory(folder):
    return {str(p.relative_to(folder)):digest(p) for p in sorted(folder.rglob("*")) if p.is_file()}
def main():
    parser=ArgumentParser(description=__doc__);parser.add_argument("--output",type=Path);args=parser.parse_args()
    ledger=json.loads((ROOT/"ledger_round28.json").read_text())
    expected=ledger["proof_hashes"]
    assert ledger["goldbach_proved"] is False
    assert all(digest(ROOT/name)==h for name,h in expected.items()),"Reviewed source changed."
    before=inventory(ROOT/"prior_round27")
    assert len(before)==208,"Incomplete frozen R27."
    original=ROOT.parent/"round27"
    original_matches=inventory(original)==before if original.is_dir() else None
    assert original_matches is not False,"Frozen R27 differs from available original."
    results=[]
    with TemporaryDirectory(prefix="goldbach_round28_") as tmp:
        temp=Path(tmp)/"round28";shutil.copytree(ROOT,temp)
        def run(job):
            script,cert,bindings=job
            p=subprocess.run([sys.executable,str(temp/script)],cwd=temp,capture_output=True,text=True,timeout=180)
            if p.returncode:raise RuntimeError(script+": "+p.stderr[-3000:]+" "+p.stdout[-2000:])
            data=json.loads((temp/cert).read_text())
            assert data.get("status")=="PASS",script
            for key,target in bindings.items():assert data.get(key)==expected[target],(script,key)
            assert data.get("goldbach_proved") is not True,script
            if (temp/cert).read_bytes()!=(ROOT/cert).read_bytes():
                raise RuntimeError(script+": regenerated certificate differs from stored record")
            return {"script":script,"script_sha256":digest(ROOT/script),"certificate":cert,
                    "certificate_sha256":digest(temp/cert),"status":"PASS",
                    "generated_equals_stored":True,"all_bindings_verified":True,"bindings":bindings}
        with ThreadPoolExecutor(max_workers=3) as pool:
            for f in as_completed([pool.submit(run,j) for j in JOBS]):
                result=f.result();results.append(result);print("PASS "+result["script"],flush=True)
        assert inventory(temp/"prior_round27")==before,"Diagnostic mutated frozen input."
    assert inventory(ROOT/"prior_round27")==before
    if original.is_dir():assert inventory(original)==before
    report={"round":28,"status":"PASS","timestamp":datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
            "python":sys.version,"finite_scripts_passed":len(results),
            "checks":sorted(results,key=lambda x:x["script"]),"reviewed_source_hashes":expected,
            "frozen_round27_file_count":208,"frozen_round27_unchanged":True,
            "available_original_round27_matches":original_matches,
            "goldbach_proved":False,"lean_kernel_run":False,"new_conductor_source_paid":False,
            "local_hard_gate":{"exponent":"763/480","margin":"1/96","source":"explicit frozen basic same-source tail-tail interface"},
            "scope":"Finite arithmetic/probability checks and source bindings. Author spectral diagnostic includes explicitly flagged floating-point operator norms; all asymptotic claims rely on the reviewed proofs and stated dependencies."}
    if args.output:args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":"PASS","scripts":len(results),"frozen_files":208,"goldbach_proved":False}))
if __name__=="__main__":main()

