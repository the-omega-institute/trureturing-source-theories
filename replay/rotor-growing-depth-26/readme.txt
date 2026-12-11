FINITE ROTOR FEEDBACK MASS AND GROWING DEPTH — MINIMAL EVIDENCE

Theory source pin: 69a89706fff14ae184c2e42d11af1789b3400ea7
Intended manuscript: docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md
Intended section: 26. Formalization: trureturing-requests #1121.

author/ and audit/ retain the supplied proof and independent analytic
approval with their original replay programs, byte for byte. inputs/
retains the essential fixed-depth proof and the two-boundary predecessor;
these are absent from the pinned repository. The row-1 predecessor,
manuscripts and inherited interval replay are reused from existing pinned
repository source, rather than copied into this packet.

Python >=3.9 and mpmath, with assertions enabled:
  python3 -B replay/rotor-growing-depth-26/check_exact.py
For a staged packet outside the repository add:
  --repository /path/to/the/existing/Theory/checkout

The replay reads only exact Git objects at the specified pin and the
bundled frozen inputs. Git is required; no network or checkout change is
needed. The pin must already be available. No files are written by the
replay. Original scripts retain historical absolute paths and pins; use
the top-level adapter for this packet. Its source transport substitutions
are declared in check_exact.py and provenance.json. Mathematical routines
and preserved source bytes are unchanged. The independent replay replaces
its old source-location function with the adapter's single-pin identity
checks; all of its mathematical routines execute unchanged.

evidence/ records the actual preparation replay and exit status. This is
small exact/interval support for the analytic arguments, not a proof by
simulation, policy enumeration, Lean/kernel check or official acceptance.
No numerical J_infinity, effective growth rate, or matching unrestricted
upper is claimed. In particular the outstanding unrestricted upper is
O(alpha A_j sqrt(1+j)), while the new lower coefficient is at alpha w_j.

For publication the preparation directory's publication-append.md is
appended after the existing final anchor, preserving every old byte. It
ends with the same anchor. Native generic-v1 ingestion and normal required
checks remain the publishing owner's work; they were not run in this
read-only preparation. Do not manufacture atom IDs or coverage receipts.
