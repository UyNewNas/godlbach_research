#!/usr/bin/env python3
"""Read-only source inventory of the supplied statements-only archive.

This is a textual source audit, not a Lean parser, compiler, or kernel check.
No archive member is executed. The source is never changed.
"""
from pathlib import Path, PurePosixPath
from collections import Counter
import argparse
import hashlib
import json
import re
import tarfile


def audit(path):
    rows = []
    with tarfile.open(path, "r:gz") as archive:
        members = archive.getmembers()
        assert sum(member.size for member in members) < 20_000_000
        names = set()
        for member in members:
            name = PurePosixPath(member.name)
            assert not name.is_absolute() and ".." not in name.parts
            assert member.isdir() or member.isfile()
            if not member.isfile():
                continue
            assert member.name not in names
            names.add(member.name)
            data = archive.extractfile(member).read()
            text = data.decode("utf-8")
            lines = text.splitlines()
            decls = []
            imports = []
            unsafe_commands = []
            for number, line in enumerate(lines, 1):
                if re.match(r"^\s*(theorem|lemma|axiom|opaque|constant)\b", line):
                    decls.append({"line": number, "text": line.strip()})
                if re.match(r"^\s*(?:public\s+)?import\b", line):
                    imports.append(line.strip())
                if re.match(r"^\s*(unsafe\b|#eval\b|run_cmd\b|run_tac\b)", line):
                    unsafe_commands.append({"line": number, "text": line.strip()})
            tokens = Counter(re.findall(r"\b(?:sorry|sorryAx|admit)\b", text))
            proof_lines = [item for item in decls if item["text"] == "theorem statement : Statement := sorry"]
            rows.append({
                "path": member.name,
                "sha256": hashlib.sha256(data).hexdigest(),
                "size_bytes": len(data), "lines": len(lines),
                "imports": imports,
                "proof_declarations": decls,
                "placeholder_token_counts": dict(tokens),
                "all_declared_targets_are_direct_sorry": len(decls) == len(proof_lines) == 1,
                "execution_command_text_matches": unsafe_commands,
            })
    rows.sort(key=lambda item: item["path"])
    return {
        "audit_kind": "read-only textual source audit; no Lean compilation or kernel dependency check",
        "archive_name": path.name,
        "archive_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "archive_size_bytes": path.stat().st_size,
        "file_count": len(rows),
        "total_source_lines": sum(item["lines"] for item in rows),
        "all_files_have_one_direct_sorry_target": all(item["all_declared_targets_are_direct_sorry"] for item in rows),
        "explicit_axiom_declarations": sum(
            bool(re.match(r"axiom\b", decl["text"]))
            for item in rows for decl in item["proof_declarations"]
        ),
        "total_sorry_tokens": sum(item["placeholder_token_counts"].get("sorry", 0) for item in rows),
        "other_proof_declarations": [
            {"path": item["path"], **decl}
            for item in rows for decl in item["proof_declarations"]
            if decl["text"] != "theorem statement : Statement := sorry"
        ],
        "all_import_lines": sorted({line for item in rows for line in item["imports"]}),
        "execution_command_text_matches": [
            {"path": item["path"], **match}
            for item in rows for match in item["execution_command_text_matches"]
        ],
        "provides_abc_proof": False,
        "provides_rh_proof": False,
        "does_not_assert_statements_are_false": True,
        "not_certified": [
            "Lean elaboration/compilation",
            "standard mathematical meaning of all custom definitions",
            "pinned Mathlib version or imported environment",
            "validity of the stated conjectures",
            "any Goldbach transfer theorem",
        ],
        "files": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("archive_source_audit.json"))
    args = parser.parse_args()
    report = audit(args.archive)
    assert report["file_count"] == 41
    assert report["total_source_lines"] == 7424
    assert report["total_sorry_tokens"] == 41
    assert report["all_files_have_one_direct_sorry_target"]
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items() if key != "files"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
