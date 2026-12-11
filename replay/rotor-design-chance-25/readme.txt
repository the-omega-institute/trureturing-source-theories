FINITE PHYSICAL ROTOR DESIGN AND CHANCE-BUDGET EXTENSION — SECTION 25

Source input: Theory 013b719c03379627d4afb6152c666f40ed6ed67f, through Section 24.

Run with Python 3, assertions enabled, standard library only:
  python3 -B replay/rotor-design-chance-25/check_exact.py
  python3 -B replay/rotor-design-chance-25/independent_check.py

Both commands work from any directory. The first reuses the sibling
rotor-physical-gap-24 bundle, actually reruns every native decoder cell,
then executes the unchanged extension arithmetic with only source locations
adapted. It requires both bundles; no checkout, Git, network or Lean is used.
The second uses fresh rational enclosures and imports no author code.

The original audited proof and checker retain their exact bytes under
author/. proof-correction.diff records the necessary endpoint display
correction to original equation (18); published (25.15) includes it.
The theorem, constants and strict gap are unchanged by that correction.
The full publication proof is the manuscript Section 25, not a claim
that finite arithmetic enumerates all integrable stopping policies.

All |s|<=10^-9, 0<m<=1, (2499/2500)m Phi(sqrt(b)/2)<=alpha<=1:
I_s(mA^2,alpha)-F_s(mA^2,alpha)>mA/60000 at j=1, r_1=L exp(s).
Both armwise means and both exact total signed-work chances are retained.
No large-j fixed-positive-U gap, optimal feedback rule, Lean/kernel or
official mathematical acceptance of this extension is asserted.
Formalization follows the existing trureturing-requests issue #1121.
