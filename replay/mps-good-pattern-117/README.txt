Portable evidence for proposed MPS §117

Deliverable layout: append.txt followed by this replay/ directory. For later
publication the append's links expect replay/ to be installed once at
replay/mps-good-pattern-117/. This preparation does not publish anything.

Requirements: Python 3 and python-flint==0.6.0 (Arb/Acb interval arithmetic).
From a Theory checkout, with BUNDLE set to this directory:

  python3 -B "$BUNDLE/run.py" --repo . --output ./new-mps117-output

Or, after the proposed bundle placement:

  python3 -B replay/mps-good-pattern-117/run.py --repo . --output ./new-mps117-output

The output directory must be new. No network, historical Git objects, Lean,
worktree, external credentials or workstation-specific recipe is needed.
The observed-replay.json receipt records the preparation's actual execution.
The exact historical scripts retain their original path literals as evidence;
none of those locations is a runtime prerequisite of the adapter.

Custody and reuse

author/ preserves one byte-exact copy each of the reviewed proof, checker and
certificate. independent/ preserves the approved audit and its three checker
sources and results, plus the full-author replay comparison. The audit's second
author certificate is numerically identical to the author's apart from timing
and is omitted. Its redundant replay adapter and duplicate logs are omitted.
manifest.json records both retained files and hashes/observations of historical
replay records consulted in place. Original attribution and historical pins in
the preserved snapshots are unchanged. This adapter is preparation code, not
another independent mathematical review.

The existing carrier is read in place, never copied:

  replay/mps-finite-original-116/author/check.py
  replay/mps-finite-original-116/author/check-result.json

Both hashes and exact audited byte prefixes of all three MPS volumes are checked
before computation. This binds the original reviewed Theory pin 9b09f74... to
the assigned 8b9e428... revision, whose MPS bytes are identical, and permits
later append-only manuscripts without checking out history. Historical section
116's own older source prefixes and pin do not replace these full-volume bytes.

run.py executes the unchanged author functions (576x576, 512 bits, one thread),
the independent no-author-import reconstruction (600x600, origins 1/5 and 2/7,
reversed transforms, resolvent-difference filters), scalar reconstruction from
all twelve existing section-116 scale enclosures, and the exact 6561-word,
36-plane/216-transport structural check. It compares every mathematical output
field to the preserved results. It does not recompute the older section-116
matrix inverses, nor form an enormous physical P_good matrix: source subtraction
uses the proved Lemma 100.3 bound.

Only input/output plumbing changes in memory: named REPO/ROOT assignments,
the structural script's output-only __file__, and the independent script's
historical HEAD equality assertion (replaced by verified exact source prefixes).
For the independent script, manuscript reads use those prefixes; all its
original hash assertions still run. The author's current whole-file source
hashes are checked separately; later append-only extensions are allowed.
Original script __file__ values and self-hashes remain intact elsewhere.
No numerical code, precision, grid, radius, filter, assertion about mathematics,
or source convention is changed. Results/logs go only to the new output tree.

Scope: T=600000, h=1, one true block, the original global even mask and even
null orientation component at all three closed endpoints. The positive-high
test persists at large even T, but a nonzero actual good low/low source at each
such T is a separate premise, verified here only at the finite clock. The
uniform-in-scale asymptotic exponent, arbitrary sparse supplies, other contrasts
and the external original question remain open.
