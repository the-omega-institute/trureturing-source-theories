Wu continuation X, sections 488-489
From the repository root with assertions enabled:
  python3 -B replay/wu-orbit-488-489/fixed-orbit/check_exact.py
  python3 -B replay/wu-orbit-488-489/spectral-slab/check_exact.py
The fixed-orbit checker requires SymPy; the spectral checker is standard-library-only.
The independent SymPy checker:
  python3 -B replay/wu-orbit-488-489/audit/independent_replay.py
It prints JSON and also writes independent-exact.json beside itself.

Author append units and original checkers are preserved exactly. The portable
spectral copy changes only the local-path provenance footer; its complete
arithmetic prefix is byte-identical. The original output retains source hashes.
The proof is the manuscript: finite arithmetic alone does not establish its
universal geometric and analytic statements. See provenance.json and sections
488-489 for literature, inherited results, review limits and exact scope.
