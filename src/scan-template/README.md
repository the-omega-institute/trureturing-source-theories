# Theory scan result preflight

Run `trureturing-scan-template RESULT.json` when a seat returns a completed theory scan, before preparing settlement and coverage requests. The command reads the scan envelope once and reports repeated justification, witness, Lean statement, dominator-check and clause-text fields. Exit 0 passes the preflight and exit 1 rejects a template or unreadable result. Run `trureturing-scan-template --selftest` for the original seven controls.

Rust counts each distinct value, preserves first-occurrence tie breaking and selects the repeated fields. The Verus specification in `src/policy.rs` covers the three-row floor and the inclusive distinct and most-common thresholds. The installed Python 3 standard library supplies the original JSON decoding, Python value-to-string conversion and 120-character display conventions.

The compatibility test includes the twelve published settlement justifications, seven covered atom texts and two candidate witnesses from the eighty-third scan. The fixtures use that published subset of the original result. [Original calling workflow](https://github.com/the-omega-institute/trureturing/pull/8420) · [Original definitions and incident](https://github.com/the-omega-institute/trureturing/pull/8401)
