ROW-1 PHYSICAL FEEDBACK GAP — PORTABLE REPLAY
Pending formalization: the-omega-institute/trureturing-requests #1121
https://github.com/the-omega-institute/trureturing-requests/issues/1121
Source pin: 128731aaafb1d3cf8100a0767498d4d5475dc534
Target: Theory Continuation I, Section 24 at the pin.

Use Python 3 with its standard library; assertions must be enabled.
From the repository root after copying this bundle to its matching path:

  python3 -B replay/rotor-physical-gap-24/check_exact.py
  python3 -B replay/rotor-physical-gap-24/independent_replay.py

Both scripts also run by absolute path from any working directory. They
need no Git checkout, network, Lean, numerical libraries or build caches.
Remove -O/-OO and unset PYTHONOPTIMIZE or set it to 0.

author/ preserves the supplied proof, exact checker and supplied output.
The top-level checker verifies their hashes, substitutes bundled pinned
source acquisition for absolute local paths, and runs the unchanged
author arithmetic. The original author checker remains unchanged and
therefore retains its original absolute-path source reader.

inputs/ preserves the two exact source blobs and the exact published
Section 23 antecedent plus its provenance. These are supporting frozen
inputs, not new copies of a working repository.

independent_replay.py imports no author code. It supplements the analytic
proof with exact structural identities, rational chance/gap estimates,
posterior decrement tests and an exactly summable unbounded stopping
example. Its finite tests are not an all-physical-policy enumeration.

evidence/ contains the actual completed stdout and execution receipt.
provenance.json records the pin, original execution and payload digests.
The preparation directory's publication-append.txt supplies
the complete prose proof. On publication that text belongs at the next
assigned append section of the specified Theory manuscript; adjust all
24.* tags together if another append has intervened.

Result: I_1(mA_1^2,alpha)-F_1(mA_1^2,alpha)>mA_1/25000 for 0<m<=1
and (99999/100000)m p_I<=alpha<=m p_I, with all four original constraints.
This is a row-1 theorem. The large-j fixed-positive-U gap remains open.
