# Exact level-four five-outcome triple hierarchy

## Scope

This is a further parameter clause of Designolle–Farkas, arXiv:2609.20728v1, Conjecture 10, Eqs. (19),(24), Appendix F. Let c be the largest real zero of

    c^3 - 3c/5 - 2/25 = 0

and eta_5=(1+c)/3. We prove the literal selected-parent hierarchy has

    chi^g_{3,t}(5)=eta_5   for every t>=4.

The upper bound is the analytic all-n>=3 triple pseudo-dual proved and independently audited in the companion main result. This addendum supplies the missing exact level-four lower bound at n=5; Gram padding extends it to every higher level. The authors' Table 3 level-three value 0.61135 is numerical, while the expected value is about 0.61140; Table 1 reports only a standard-precision approximate match at level four. We make no claim of exact level-three value, no claim that level four is the first exact level at n=5, no claim of full Conjecture 10, and no claim of equality between hierarchy and physical universal incompatibility at n=5 or existence/nonexistence of 5-outcome 3-UMs.

Prior-work screen: Designolle–Farkas authors' original v1, Ganz Hexagon 2612.00398v1 settles n=4 only, aiXiv registry, targeted terms "five-outcome" "Designolle Farkas" "exact" and protected Omega issue searches. No matching earlier exact n=5 lower certificate located in this bounded search. The n=5 parameter is a new extension of the same research result, not a second complete general convergence problem.

## Exact certificate

The companion certificate5.json is a compact explicit finite certificate in Q(c), represented as rational triples [a,b,d] for a+b c+d c^2 with c^3=(3/5)c+2/25. It contains:

- The 46 selected reduced words of length at most four in X_1,X_2,X_3, and a sparse family of 27 parent amplitudes as cubic-field coefficients in those words.
- The 1762 marginal reduced concrete words of length at most four in P,Q_1,...,Q_4,R_1,...,R_4 (one retained selected outcome of the first setting, four retained outcomes of each remaining setting).
- A positive definite 27x27 parent matrix Z, and four sparse rational marginal amplitude families of sizes 62,39,39,25 with positive definite real symmetric cubic-field Gram matrices W_0,W_1,W_2,W_3 of those respective sizes.
- Positive integer marginal averaging multipliers 1,3,3,9.

Interpret the parent as the average over all six setting permutations of p_s^* Z p_s. Each selected amplitude has length <=4 and uses only one outcome from each setting. It is therefore a valid degree-four SOS in the hierarchy, regardless of the positivity of any other word polynomial.

For the first setting selected marginal P, let v_l be each stored sparse marginal amplitude family. Its claimed exact residual certificate is

    sum_{b,d} G_{a b d} - eta_5 P
      = sum_{l=0}^3 d_l Average_{g in S4 x S4} g(v_l^* W_l v_l),

with d=(1,3,3,9). Here the group independently permutes the four retained outcome labels of the other two settings, fixing their omitted final outcomes and the selected P. All d_l>0; each transformed Gram polynomial is an actual SOS of length-four amplitudes, so its average, and the positive linear combination on the right, are explicit SOS. The original parent is averaged over settings; relabelings give the identical certificate for every selected marginal. None of this interpretation requires validating the numerical-generation symmetry decomposition or any irreducible representation: the stored amplitude lists, finite averaging, coefficient identity and Gram positivity alone suffice.

## Exact verifier and reproducibility

Run standard-library only:

    python verify-certificate5.py certificate5.json

The verifier expands the selected Gram directly from sparse amplitudes and field triples, symmetrizes it in the six setting permutations, and checks complete normalization to the constant one by repeated exact singleton/missing-setting summation. For the marginal identity it expands the omitted outcomes as I minus the retained projections. A restricted-growth enumeration independently aggregates coefficients over actual retained-label orbits: when a new retained label is introduced there are exactly 4 minus the already-used labels possible; when an explicit retained outcome is selected instead of the eliminated outcome, its four choices give a factor four. Projector reductions preserve the literal selected word order.

On the marginal RHS, the verifier expands the four stored base Gram polynomials using exact integer amplitude products and cubic-field coefficients. Since a group average preserves the total coefficient in each retained-label orbit and produces a polynomial constant on that orbit, equality of the orbit sums is equivalent to equality of every actual reduced-word coefficient for the two invariant polynomials. This verifier does not identify a word with its reversal, making its independent comparison somewhat stricter than the compressed generation equations. The finite group invariance follows from the parent construction and explicit RHS averaging; the chosen reduced-word basis consists of alternating retained projection letters, hence is valid under the projective/completeness relations. It does not use any contact-basis rank or numerical SDP assertion for correctness.

For positivity, the largest cubic root lies in [1/2,1], on which the polynomial is strictly increasing and changes sign. The verifier performs 180 exact rational bisections and outward-rounded fixed-point interval Schur elimination at 60-decimal precision. Each interval pivot lower bound is positive, proving every stored symmetric Gram is strictly positive definite at the correct embedding.

Untouched replay:
- Parent polynomial contains 321 nonzero words, and complete normalization is exact.
- Marginal residual equality has 2798 nonzero retained-label orbit words.
- 6,279,742 integer pair products were processed in the independent Gram expansion.
- Positive Gram pivots: minimum floors of 10^15 times the lower interval bounds are 25982762122 (27x27 parent), 11683901 (62x62), 123319946 (39x39), 167198810 (39x39), 814431042 (25x25).
- EXIT0, exact PASS.

The generating elimination independently checked all 5,590 raw orbit-aggregated exact equations, with exact rank 1983 (1953 rational-marginal pivots plus 30 remaining parent-field pivots). The stored certificate arose from strictly positive reduced Gram blocks on a per-pair rational degree-four amplitude span. Those optimization details are not needed by the independent verifier.

Certificate SHA256 6266f7bef8bab0f1606d1f791359bfed7853a2869fd169e01061c4ce22b93ad3. No full Lean/kernel formalization of the finite certificate is claimed. The already sealed native ContextualCore and LocalMarginalGeometry supply genuine reusable algebraic and complex-matrix core results for the all-level upper argument; this addendum uses that same upper theorem and not an additional native theorem.
