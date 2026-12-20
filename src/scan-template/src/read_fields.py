"""Decode the original result envelope with its Python string and repr conventions."""
import json
import sys

with open(sys.argv[1]) as stream:
    conclusion = json.load(stream).get("conclusion", {})
for group, fields in (
    ("settle_rows", ("justification",)),
    ("content_candidates", ("witness", "lean_statement", "dominator_check")),
    ("cover_rows", ("clause_text",)),
):
    rows = conclusion.get(group, []) or []
    for field in fields:
        for row in rows:
            raw = row.get(field)
            if raw is not None:
                value = str(raw)
                # Separate exact comparison bytes from the 120-character display.
                key = value.encode("utf-8", "surrogatepass").hex()
                print(json.dumps([group + "." + field, key, repr(value[:120])]))
