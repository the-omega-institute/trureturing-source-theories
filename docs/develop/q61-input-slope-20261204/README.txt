Q6.1 input-slope reader companions

Python 3.12+, standard library only. Run q61.py --help. Field pairs encode
a+b*sqrt(2) with exact rational strings. The solve command accepts any
promised irrational alpha in (1/4,1/2), bonus in [0,1/8], and field threshold.

  python3 -B q61.py solve --alpha 0 1/4 --epsilon 1/164 0 --theta 29/164 -1/8
  python3 -B q61.py solve --alpha 0 1/4 --epsilon 1/200 0 --witness witness.json
  python3 -B q61.py verify witness.json
  python3 -B q61.py verify
  python3 -B q61.py replay

The final command also needs the four hash-checked, already-published sibling
files in ../q61-reset-cutoff-pell-20261204. During research staging only, use
q61.py replay --antecedent /path/to/existing/docs/develop/q61-reset-cutoff-pell-20261204.
No historical research tree, credentials, network or external package is needed.

The three preserved replay implementations have only path/provenance edits;
provenance.json contains the exact diffs, original hashes and runnable hashes.
Run them through q61.py replay to direct all generated outputs into temporary
directories. Direct invocation otherwise writes beside the respective script;
Q61_REPLAY_OUT and Q61_ANTECEDENT_DIR can select output/dependency directories.
The launcher removes regenerated duplicate receipts and witnesses on success
or failure, retaining the original audit evidence. A --witness output belongs
to its caller and is retained until the caller removes it.

varying/compressed-witnesses.json is the actual 17-case, 19-winning-product
grammar, including the 1025-bit near-rational period. alternating's witness
file is its distinct six-period grammar. A node is an original A/B/Z matrix
leaf or a pair of earlier node IDs; no expanded huge word is stored. q61.py
verify recomputes values, convergent tables and raw original min-plus products.
The algorithm's ordinary proof supplies the all-input upper bound.

The independent audits, original receipts and proofs remain distinct from
publication-check.json, which is a fresh reproduction receipt. No new Pro
review or Lean/kernel verification is claimed. Arbitrary original primitive
graph-pair Q6.1 remains open. Existing published antecedents are referenced,
not bundled again. Original fixture bytes shared by author and independent
replay are retained once.
