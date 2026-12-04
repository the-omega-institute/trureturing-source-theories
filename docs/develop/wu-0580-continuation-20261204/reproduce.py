"""Regenerate the sealed Wu §73 partition, then freshly validate it.

Publication packaging only. Original mathematical sources are unmodified.
Usage: python3.12 -B reproduce.py /path/to/a/directory/that/does/not/exist
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys


def read_json(path):
    return json.loads(path.read_text())


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def compare(actual, expected, observations, label):
    require(actual.get("status") == expected.get("status") == "PASS", label + ": missing PASS")
    actual = {k: v for k, v in actual.items() if k not in observations}
    expected = {k: v for k, v in expected.items() if k not in observations}
    require(actual == expected, label + ": non-observational fields differ")


def run(directory, script, target, *arguments):
    temporary = directory / (target + ".tmp")
    print("Running " + script, file=sys.stderr, flush=True)
    with temporary.open("x") as stdout:
        subprocess.run([sys.executable, "-B", script, *arguments], cwd=directory,
                       stdout=stdout, check=True)
    result = read_json(temporary)
    require(result.get("status") == "PASS", script + ": missing PASS")
    return temporary, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new disposable replay directory; must not exist")
    args = parser.parse_args()
    require(sys.implementation.name == "cpython" and sys.version_info[:2] == (3, 12),
            "Use CPython 3.12: the supplied AST seals are tied to its minor version")
    require(not sys.flags.optimize, "Do not use -O or PYTHONOPTIMIZE: original checks use assert")
    import resource
    require(hasattr(resource, "RLIMIT_CPU"), "This replay needs Unix resource.RLIMIT_CPU")
    source = Path(__file__).resolve().parent
    seal = read_json(source / "seal.json")
    require(seal["status"] == "PASS", "Author seal is not PASS")
    require(seal["theory_pin"] == "d57fc4b30997e6c7bf2462ad564a251114cc4817", "Wrong theory pin")
    for name, expected in seal["artifacts"].items():
        if name != "partition.jsonl":
            require(identity(source / name) == expected, "Sealed input differs: " + name)
    expected = read_json(source / "receipt.json")
    independent = read_json(source / "independent/replay-receipt.json")
    checks = read_json(source / "independent/checks-receipt.json")
    require(checks["status"] == independent["status"] == "PASS", "Missing independent PASS")
    require(checks["sealed_artifacts"] == seal["artifacts"], "Independent/author artifact identities differ")
    require(expected["closed_q_interval"] == ["57/1000", "29/500"], "Wrong new interval")
    require(expected["combined_closed_q_interval"] == ["57/1000", "271/4000"], "Wrong union")
    output = args.output.resolve()
    output.mkdir(exist_ok=False)
    # These six files are all the original numeric replay's runtime inputs.
    for name in ("replay.py", "fast_log.py", "recovery.json",
                 "recovered-below-0550-replay.py", "validate-partition.py", "diagonal-supplement.py"):
        shutil.copyfile(source / name, output / name)
    observations = {"elapsed_seconds_display_only", "maximum_resident_set_size_platform_units"}
    pending, fresh = run(output, "replay.py", "receipt.json", "--progress")
    compare(fresh, expected, observations | {"python_version", "resource_platform"}, "Fresh cover")
    require(fresh["resumed_s_strips"] == 0, "Fresh cover unexpectedly used resume")
    require(identity(output / "partition.jsonl") == seal["artifacts"]["partition.jsonl"],
            "Regenerated journal differs from the independently validated bytes")
    require(fresh["journal_sha256"] == independent["journal_sha256"], "Journal identity differs")
    require(fresh["journal_chain"] == independent["journal_chain"], "Journal chain differs")
    require(fresh["partition_sha256"] == independent["new_arithmetic_partition_sha256"],
            "New-arithmetic partition digest differs")
    pending.rename(output / "receipt.json")
    pending, validation = run(output, "validate-partition.py", "validation.json")
    compare(validation, read_json(source / "validation.json"), observations, "Author validation comparison")
    compare(validation, independent, observations, "Independent validation comparison")
    pending.rename(output / "validation.json")
    pending, diagonal = run(output, "diagonal-supplement.py", "diagonal-receipt.json")
    compare(diagonal, read_json(source / "diagonal-receipt.json"),
            {"elapsed_seconds_display_only"}, "Diagonal supplement")
    require(all(diagonal[k] == v for k, v in checks["diagonal_witness"].items()),
            "Diagonal witness differs from independent checks")
    pending.rename(output / "diagonal-receipt.json")
    print(json.dumps({"status": "PASS", "role": "fresh reproduction; no new independent-review claim",
                      "output": str(output), "journal": identity(output / "partition.jsonl"),
                      "original_arithmetic_partition_sha256": validation["original_arithmetic_partition_sha256"],
                      "minimum_lower_exact": validation["minimum_lower_exact"],
                      "diagonal_energy_coefficient": diagonal["proved_energy_coefficient"]}, indent=2))


if __name__ == "__main__":
    main()
