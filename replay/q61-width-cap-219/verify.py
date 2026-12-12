"""Replay unmodified author and independent numerical evidence with exact bytes.

The independent checker's original main also reads host-specific source paths.
This wrapper calls its numerical functions unchanged; the historical provenance
is retained in its output and source checks are recorded by preparation receipts.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def check_bytes():
    manifest = json.loads((ROOT / "manifest.json").read_text())
    for entry in manifest["files"]:
        data = (ROOT / entry["path"]).read_bytes()
        assert len(data) == entry["bytes"], entry["path"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], entry["path"]


def main():
    assert __debug__, "Assertions must be enabled"
    check_bytes()
    run = subprocess.run(
        [sys.executable, "-I", "-B", str(ROOT / "replay.py")],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
    assert not run.stderr, run.stderr
    check_bytes()
    checker = ROOT / "audit/independent_replay.py"
    namespace = {"__file__": str(checker), "__name__": "preserved_independent_checker"}
    exec(compile(checker.read_bytes(), str(checker), "exec"), namespace)
    data = json.loads((ROOT / "replay-output.json").read_text())
    expected = json.loads((ROOT / "audit/independent-replay-output.json").read_text())
    calls = {
        "normal_forms": ("normal_forms", ()),
        "finite_certificates": ("certify_finite", (data,)),
        "offline": ("offline", ()),
        "wide_cap": ("cap_checks", ()),
        "strict_return": ("strict_certificate", (data,)),
        "additional_above_cap_returns": ("additional_strict_returns", ()),
        "constrained_controller": ("constrained_controller", ()),
    }
    for key, (function, arguments) in calls.items():
        actual = namespace[function](*arguments)
        assert actual == expected[key], key
    for name, digest in expected["provenance"]["author_files"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
    check_bytes()
    print(run.stdout, end="")
    print("PASS: all preserved bytes and independent literal-matrix numerical results")


if __name__ == "__main__":
    main()
