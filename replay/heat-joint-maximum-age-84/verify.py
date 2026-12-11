"""Read-only portability and append-integrity verification; no theorem checking."""
import difflib
import hashlib
import json
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def identity(data):
    return {
        "bytes": len(data),
        "lines": data.count(b"\n") + int(bool(data) and not data.endswith(b"\n")),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def main():
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    for name, expected in manifest["files"].items():
        data = (root / name).read_bytes()
        got = identity(data)
        require(all(got[key] == value for key, value in expected.items()),
                "File identity mismatch: " + name)

    base = (root / "pinned/base-volume.md").read_bytes()
    append = (root / "publication/theory-append.md").read_bytes()
    patch = (root / "publication/theory-append.patch").read_bytes()
    combined = base + append
    require(identity(base) == manifest["base"], "Base identity mismatch")
    require(identity(append) == manifest["append"], "Append identity mismatch")
    require(identity(combined) == manifest["after_append"], "Combined identity mismatch")
    blob = hashlib.sha1(b"blob " + str(len(base)).encode() + b"\0" + base).hexdigest()
    require(blob == manifest["git_blob_sha1"], "Git blob identity mismatch")
    require(base == combined[:len(base)], "Existing source bytes changed")
    require(identity(combined)["lines"] <= 5000, "5000-line capacity exceeded")
    excerpt = (root / "supplied/pinned-sections-82-83.txt").read_bytes()
    require(excerpt == b"".join(base.splitlines(keepends=True)[2339:3698]),
            "Exact sections 82-83 excerpt mismatch")
    audit_source = json.loads((root / "supplied/source-identities.json").read_text())
    require(audit_source["git_blob_sha1"] == blob and
            audit_source["manuscript_sha256"] == identity(base)["sha256"],
            "Audit antecedent identity mismatch")

    anchor = "## 追加锚（本行以下为增补区）".encode("utf-8")
    require(base.rstrip().endswith(anchor), "Missing old final anchor")
    require(append.rstrip().endswith(anchor), "Missing new final anchor")
    require(append.lstrip().startswith(b"## 84. "), "First new block is not the section heading")
    require(combined.count(anchor) == base.count(anchor) + 1, "Anchor count mismatch")
    require(not re.search(rb"^## 84\.", base, re.M), "Section 84 already present in base")
    require(len(re.findall(rb"^## 84\.", append, re.M)) == 1, "New section number is not unique")
    require(len(re.findall(rb"^\*\*(?:Definition|Theorem|Lemma|Proposition) 84\.\d+", append, re.M)) == 6,
            "New numbered claim leads mismatch")

    target = manifest["target"]
    expected_patch = "".join(difflib.unified_diff(
        base.decode("utf-8").splitlines(keepends=True),
        combined.decode("utf-8").splitlines(keepends=True),
        fromfile="a/" + target, tofile="b/" + target, n=3,
    )).encode("utf-8")
    require(patch == expected_patch, "Patch differs from exact append")
    lines = patch.splitlines(keepends=True)
    hunk_indices = [i for i, line in enumerate(lines) if line.startswith(b"@@ ")]
    require(len(hunk_indices) == 1, "Expected one append-only hunk")
    i = hunk_indices[0]
    match = re.fullmatch(rb"@@ -(\d+),(\d+) \+(\d+),(\d+) @@\n", lines[i])
    require(match is not None, "Invalid hunk header")
    old_start, old_length, new_start, new_length = map(int, match.groups())
    require(old_start == new_start, "Append hunk moved old bytes")
    original = base.splitlines(keepends=True)
    position = old_start - 1
    rebuilt = list(original[:position])
    old_seen = new_seen = 0
    for line in lines[i + 1:]:
        if line.startswith(b" "):
            require(position < len(original) and original[position] == line[1:],
                    "Patch context mismatch")
            rebuilt.append(line[1:])
            position += 1
            old_seen += 1
            new_seen += 1
        elif line.startswith(b"+"):
            rebuilt.append(line[1:])
            new_seen += 1
        else:
            raise SystemExit("Non-addition patch operation")
    rebuilt.extend(original[position:])
    require((old_seen, new_seen) == (old_length, new_length), "Hunk lengths mismatch")
    require(b"".join(rebuilt) == combined, "Patch roundtrip mismatch")

    print(json.dumps({
        "passed": True,
        "manifest_files_verified": len(manifest["files"]),
        "theory_pin": manifest["theory_pin"],
        "git_blob_sha1": blob,
        "base": identity(base),
        "append": identity(append),
        "after_append": identity(combined),
        "line_limit": 5000,
        "remaining_lines": 5000 - identity(combined)["lines"],
        "exact_excerpt_and_audit_identity": True,
        "all_existing_prefix_bytes_preserved": True,
        "both_final_anchors_retained": True,
        "addition_only_patch_roundtrip": True,
        "canonical_ingestion_run": False,
        "official_capacity_check_run": False,
        "scope": "Byte identity and in-memory append checks only; no mathematical or kernel verification.",
    }, indent=2))


if __name__ == "__main__":
    main()
