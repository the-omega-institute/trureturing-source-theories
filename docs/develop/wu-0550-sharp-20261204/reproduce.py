"""Regenerate the exact Wu section 74 journal and freshly validate its full cover.

Usage: python3.12 -B reproduce.py /path/to/new-output-directory
Only one generated journal is written. All numeric sources remain unmodified.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read_json(path):
    return json.loads(path.read_text())


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def compare(actual, expected, observations, label):
    require(actual.get("status") == expected.get("status") == "PASS", label + ": missing PASS")
    require({k: v for k, v in actual.items() if k not in observations} ==
            {k: v for k, v in expected.items() if k not in observations},
            label + ": non-observational fields differ")


def run(directory, script, target, *arguments):
    temporary = directory / (target + ".tmp")
    print("Running " + str(script), file=sys.stderr, flush=True)
    with temporary.open("x") as stdout, (directory / (target + ".stderr.txt")).open("x") as stderr:
        completed = subprocess.run([sys.executable, "-B", str(script), *arguments], cwd=directory,
                                   stdout=stdout, stderr=stderr)
    require(completed.returncode == 0, str(script) + ": actual exit " + str(completed.returncode))
    result = read_json(temporary)
    require(result.get("status") == "PASS", str(script) + ": missing PASS")
    return temporary, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new replay directory; must not exist")
    args = parser.parse_args()
    require(sys.implementation.name == "cpython" and sys.version_info[:2] == (3, 12),
            "Use CPython 3.12: preserved AST seals depend on its minor version")
    require(not sys.flags.optimize, "Do not use -O or PYTHONOPTIMIZE")
    import resource
    require(hasattr(resource, "RLIMIT_CPU"), "Unix resource.RLIMIT_CPU is required")
    source = Path(__file__).resolve().parent
    manifest = read_json(source / "manifest.json")
    require(manifest["proof_pin"] == "d57fc4b30997e6c7bf2462ad564a251114cc4817", "Wrong proof pin")
    for name, expected in manifest["files"].items():
        require(identity(source / name) == expected, "Frozen companion input differs: " + name)
    seal = read_json(source / "seal.json")
    for name, expected in seal["artifacts"].items():
        if (source / name).is_file():
            require(identity(source / name) == expected, "Author-sealed input differs: " + name)
    expected = read_json(source / "sharp-receipt.json")
    independent = read_json(source / "independent/validator.stdout.json")
    require(expected["status"] == independent["status"] == "PASS", "Missing retained PASS")
    require(expected["closed_q_interval"] == ["11/200", "57/1000"], "Wrong closed slab")
    require(expected["combined_closed_q_interval"] == ["11/200", "271/4000"], "Wrong closed union")
    require(independent["strict_full_fiber_margin"] == "1/10000000", "Wrong strict margin")
    output = args.output.resolve()
    output.mkdir(exist_ok=False)
    for name in ("sharp_replay.py", "fast_log.py", "recovery.json", "validate-sharp.py",
                 "sharp-witness.py", "sharpening.txt"):
        shutil.copyfile(source / name, output / name)
    pending, source_check = run(output, source / "verify-source.py", "source-check.json")
    pending.rename(output / "source-check.json")
    observations = {"elapsed_seconds_display_only", "maximum_resident_set_size_platform_units"}
    pending, fresh = run(output, "sharp_replay.py", "sharp-receipt.json", "--progress", "--cpu-limit", "900")
    compare(fresh, expected, observations | {"python_version", "resource_platform"}, "Deterministic fresh cover")
    require(fresh["resumed_s_strips"] == 0, "Fresh cover unexpectedly resumed")
    journal = identity(output / "sharp-partition-0550.jsonl")
    require(journal == seal["artifacts"]["sharp-partition-0550.jsonl"], "Generated journal bytes differ")
    require(fresh["journal_sha256"] == independent["journal_sha256"], "Independent journal differs")
    require(fresh["journal_chain"] == independent["journal_chain"], "Independent chain differs")
    require(fresh["partition_sha256"] == independent["new_arithmetic_partition_sha256"], "Partition digest differs")
    pending.rename(output / "sharp-receipt.json")
    pending, validation = run(output, "validate-sharp.py", "sharp-validation.json")
    compare(validation, read_json(source / "sharp-validation.json"), observations, "Author validation comparison")
    compare(validation, independent, observations, "Independent validation comparison")
    pending.rename(output / "sharp-validation.json")
    pending, witness = run(output, "sharp-witness.py", "sharp-witness.json")
    compare(witness, read_json(source / "sharp-witness.json"), set(), "Optional expression witness")
    pending.rename(output / "sharp-witness.json")
    print(json.dumps({"status": "PASS", "role": "publication packaging repeat; no new independent-review claim",
                      "commands_exited_zero": ["verify-source.py", "sharp_replay.py --progress --cpu-limit 900",
                                               "validate-sharp.py", "sharp-witness.py"],
                      "source_check": source_check, "output": str(output), "journal": journal,
                      "journal_copies_generated": 1, "fresh_cover_used_resume": False,
                      "journal_chain": validation["journal_chain"],
                      "new_arithmetic_partition_sha256": validation["new_arithmetic_partition_sha256"],
                      "original_arithmetic_partition_sha256": validation["original_arithmetic_partition_sha256"],
                      "minimum_lower_exact": validation["minimum_lower_exact"],
                      "strict_full_fiber_margin": validation["strict_full_fiber_margin"],
                      "independent_validation_receipt": identity(source / "independent/validator.stdout.json"),
                      "all_non_observational_replay_fields_match": True,
                      "all_non_observational_validation_fields_match": True,
                      "optional_witness_exact_match": True,
                      "manifest_at_start": identity(source / "manifest.json")}, indent=2))


if __name__ == "__main__":
    main()
