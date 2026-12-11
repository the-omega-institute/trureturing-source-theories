Theory section 85: linear distinct heat ages

Run offline, with Python 3.10+ and no third-party dependencies:
  python3 -B replay/heat-linear-distinct-ages-85/verify.py
Optional live immutable-source comparison:
  python3 -B replay/heat-linear-distinct-ages-85/verify.py --repo /path/to/source-theories
Use --output /explicit/receipt.json only when a saved receipt is wanted.

publication/theory-append.md is the entire append after the existing terminal
anchor; publication/theory-append.patch is its addition-only patch at the pin.
pinned/theory-volume.md.gz is one compressed read-only source-data snapshot,
not a repository or build tree. The pinned source metadata and capacity checker
establish the source ID, generic-v1 format and exact 5000-line counting rule.
supplied/proof.txt, audit.txt, exact-checks.py and exact-checks.json are byte-exact
author/auditor inputs. manifest.json records original locations and digests.

The audit's old pin ended at section 83; the requested pin actually ends at 84.
The verifier checks the unchanged 82--83 antecedent digest and actual section 84.
It executes only the original checker's pure mathematical body/helpers, avoiding
its old machine-specific source/output bindings. All saved mathematical fields
must match. Additional exact fixtures check the strict maximum-age parameter
order. These are finite corroboration, not proofs of the general conclusions.

Publication owner: verify the immutable base, copy this replay directory to the
same repository-relative path and append the source. If the live base advanced,
first reconcile intervening sections and capacity; do not reuse section 85
blindly. Run normal source ingestion/checks, inspect new atoms and link the
immutable published references to Requests #1943. No ingestion, atom IDs,
publication, Lean/kernel verification or official acceptance is claimed here.
