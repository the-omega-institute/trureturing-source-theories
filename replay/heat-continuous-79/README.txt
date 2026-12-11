Portable Theory 79 research inputs and replay

Copy this heat-continuous-79 directory to replay/heat-continuous-79 in the
Theory repository when its owner publishes the separately editable append.txt.
This package itself performs no repository or remote change.

From any current directory:
  python3 /path/to/heat-continuous-79/replay.py /path/to/output
Optional continuous ODE/BVP corroboration:
  python3 /path/to/heat-continuous-79/replay.py /path/to/output --continuous
Standard-library integrity check without mathematical dependencies:
  python3 /path/to/heat-continuous-79/replay.py /path/to/output --verify-only

Exact mode needs SymPy (tested 1.14.0). Optional continuous mode additionally
needs NumPy 2.0.2 and SciPy 1.13.1 as tested; it uses the original tolerances.
Outputs go only into the chosen directory, which must be outside this frozen
input bundle. No Git checkout, original local research path, network, build,
oracle or original provenance routine is needed. No files are written beside
the original scripts. The original full scripts retain their environment-
specific main routines for attribution; invoke the portable entry above.

author/, stability/ and audit/ retain verbatim original proofs, script bytes,
submitted check results and terminal approval. sources/ retains the original
HTML and bounded-search evidence, not a new literature search. context/ holds
the complete target manuscript read at 2b72a7ee524375cf8f0540b9518b004012c694d9,
which contains accepted section 78 from Theory #1234 and no section 79.
Original research/audit pin 9976642fad2531bc046baba01687525593c16a75 ends at
section 77; it is intentionally not presented as containing section 78.

replay.py extracts the original exact_checks and independent exact_math
function ASTs without mathematical edits, supplies their original SymPy/
Fraction bindings, and compares their returned exact fields with the frozen
original JSON. It also checks the literal H1 packet normalization and weak
derivative norm from inputs.json. Optional mode loads the author script as
definitions and calls only its four mathematical fixtures, leaving main and
provenance uncalled. The independent mathematical function imports no author
helpers. All frozen byte/blob identities are checked before and after.

inputs.json is the exact packet/alias/statistical protocol; arbitrary d,T,N
remain symbolic theorem parameters, not a finite-grid substitute. One explicit
height-one bump is supplied for replay of the family: with r=2(x-d)-1/2,
b=exp(4-1/(r(1-r))) when 0<r<1, zero otherwise. Its compact support is inside
(d,d+1); L=d+2 is common within each pair. The finite adaptive transcript
fixture is independent of the continuum construction and is identified as such.

provenance.json gives original paths, hashes, roles and attribution. The
author's submitted checks.json includes one extra descriptive guidance-role
annotation absent from generated output. audit/audit.txt explains this sole
annotation; the portable exact comparison does not relabel it generated data.
The independent original says universal_proof='audit.txt'; that unchanged
return text refers to the retained audit/audit.txt in this package.

The mathematical approval and its qualifications are retained in full. This
preparation is not an additional independent audit, Pro consensus, formal or
official acceptance. Finite identities/ODE fixtures do not prove the universal
analytic or statistical quantifiers. The lower bound varies common geometry
across pairs and makes no fixed-geometry stability-modulus conclusion. Saved
source checks do not certify exhaustive novelty or current publisher text.

The Omega Institute's existing Theory authorship and CC-BY-4.0 are retained.
Original assigned Codex research author, finite-age worker, separate Codex
auditor and caller guidance are distinguished in the verbatim originals and
provenance.json. Classical scalar Weyl/Volterra, gluing, weighted semigroup
and testing ingredients and external original-source authors retain their
attribution and licenses. Packaging does not relicense external source HTML.
