# A rational PSD-completion counterexample on nine vertices (unique rank-four completion)

## Precise public problem and priority

Monique Laurent, *Polynomial instances of the positive semidefinite and Euclidean distance matrix completion problems*, SIAM J. Matrix Anal. Appl. 22(3) (2000), 874–894, DOI 10.1137/S0895479899352689, §1.3 p.877, asks whether every rational partial matrix with a real PSD completion also has a rational completion. Primary PDF https://ir.cwi.nl/pub/2111/2111D.pdf, lines195–199. Its definition (1.1) specifies rational diagonal entries on a subset S and rational pair entries on graph E; the subcase all diagonals specified is expressly called (P_s). No positive-definite requirement: the paper notes rationality is evident in that strict case. It states no counterexample known and proves chordal/minimum-fill-one special cases. Laurent–Rendl, *Semidefinite programming and integer programming*, Handbook 2005 §2.3 (https://homepages.cwi.nl/~monique/ow-seminar-sdp/laurent-rendl.pdf, p.11) repeats the lack of known counterexample. Thus the actual question is about unrestricted PSD rank and arbitrary rational symmetric partial entries; our all-diagonal integer instance directly refutes it.

This is not the general rational SDP feasibility obstruction already known to Laurent, nor the different CP-factorization question or a fixed-rank PSD completion. It gives a negative answer to the matrix-entry-completion specialization itself, with unique feasible completion.

Bounded priority search on exact phrases rational PSD completion / rational positive semidefinite completion / rational partial matrix / irrational completion / counterexample, including arXiv, Hexagon, 2025–26 SDP literature and Laurent references, surfaced the 2000 question, 2005 repeat, rational interior/chordal cases, 2025–26 unrelated rank-constrained hardness and degenerate general SDP algorithms, but no prior counterexample to unrestricted rational PSD completion. The 2024/2025 *Verifying feasibility of degenerate semidefinite programs*, arXiv:2405.13625, is a general SDP feasibility/algorithm result, not this specialized counterexample. This supports a bounded first-resolution candidate, not an absolute worldwide guarantee. Independent mathematical and exact replay review passed.

Repository-first: protected native origin/dev b2e41c5574d2b532cd580fdd9195dd31e555e55f contains actual ChordalPsdCompletion, CycleRankThreePsdCompletion, PartialTwoTreePsdCompletion, RankBoundedChordalPsdCompletion, OrderedContactPsdCompletion and QuadraticPsdCompletion. The last is a distinct polynomial-block PSD completion, not partial-entry graph completion. The native protected QuadraticForms/Blueprint targeted grep found no match for rational PSD completion obstruction. Organization default-branch searches exact “rational PSD completion”, “rational partial matrix”, “irrational” + “PSD completion” returned no matches; PR search returned unrelated #46540 individual rational rank-three completions. Root searched the actual current source and experiments branches by relevant filenames and content; no matching prior result found.  Exact local ref outputs: native b2e41c5574d2b532cd580fdd9195dd31e555e55f and source be119e1b742f22c20900a2d7918da0bb9ade6258.

## 1. Literal partial integer matrix

Index vertices in order (a,b,c,d,e,f,p,q,r). The symbol ? denotes an independently unspecified entry, not a shared formal variable. All 9 diagonal entries are specified, and every other displayed integer is prescribed symmetrically:

```
1  ?  0  0  0  0  1  ?  ?
?  5  0  0  0  0  ?  5  5
0  0  3  ?  1  1  4  ? -1
0  0  ?  3  1  1  ? -3 -1
0  0  1  1  3  ?  4 -1  ?
0  0  1  1  ?  3  ? -1 -3
1  ?  4  ?  4  ?  9  1  3
?  5  ? -3 -1 -1  1  8  6
?  5 -1 -1  ? -3  3  6  8
```
There are 35 specified entries in the upper triangle (including diagonal), leaving ten independent unspecified offdiagonal positions. The prescribed entries are exactly the rational entries of the unique real completion constructed below, but they contain sufficient relations to force all other entries. We make no claim of smallest order.

## 2. Every real PSD completion has a fixed irrational entry

Let any real PSD completion X be the Gram of nine vectors named a,b,c,d,e,f,p,q,r (existence follows from the spectral theorem for PSD matrices of arbitrary rank). Define x=a·b, y=c·d, z=e·f. All upper/lower cross products between {a,b} and {c,d,e,f} are specified zero. The lower cross products between {c,d} and {e,f} are all exactly one.

The literal clique data force
p=a+c+e, q=b−d, r=b−f.
Indeed ||a+c+e||²=1+3+3+2=9 using a·c=a·e=0,c·e=1. The specified p norm squared is 9 and its dots with a,c,e are 1,4,4 respectively, whose sum is 9. Thus ||p−a−c−e||²=9+9−2·9=0. Similarly ||b−d||²=5+3=8, q norm squared8 and q·b−q·d=5−(−3)=8, hence q=b−d. Identically r=b−f. These are exact Gram consequences, not additional equality constraints imposed on the unspecified entries.

Using the prescribed dot products p·q=1,p·r=3 gives
1=x−y−1, 3=x−z−1,
so y=x−2,z=x−4. For example p·q=(a+c+e)·(b−d)=x−y−1, since all other upper/lower cross terms zero and e·d=1. Thus the repeated shifted scalar is forced by fixed rational entries, and no equality between unknown positions was assumed in the partial specification.

The principal Gram of a,b is [[1,x],[x,5]], so PSD gives x²≤5. The Gram of the two real vectors c+d and e+f is
[[6+2y,4],[4,6+2z]]=2[[x+1,2],[2,x−1]].
PSD gives x−1≥0 and x²−5≥0. Combining proves x=√5. Its positive sign follows from x≥1, and irrationality follows from primality of 5 (if x=m/n lowest terms, then 5|m and hence 5|n, contradiction). Thus no rational PSD completion exists.

In fact these relations determine the entire base 6×6 Gram since its only three unspecified entries are x,y,z; then p,q,r are fixed linear combinations of base vectors. Hence every completion is the same 9×9 Gram; there is not even a family of alternative irrational completions.

## 3. Exact real completion and rank

Take t=√5 and define the base Gram
```
B =
[1 t 0 0 0 0]
[t 5 0 0 0 0]
[0 0 3 t-2 1 1]
[0 0 t-2 3 1 1]
[0 0 1 1 3 t-4]
[0 0 1 1 t-4 3]
```
The first 2×2 block equals (1,t)(1,t)^T, PSD rank one. On the last four coordinates, orthogonally change basis to (c+d)/√2,(e+f)/√2,(c−d)/√2,(e−f)/√2. The transformed block is the direct sum of [[t+1,2],[2,t−1]] and scalar diagonal entries 5−t,7−t. The 2×2 block is PSD rank one (positive diagonals, determinant t²−5=0), the two scalar entries strictly positive. Thus B is PSD rank four.

Let C be the 6×9 integer coefficient matrix, whose first six columns are the identity and whose last three columns record p=a+c+e, q=b−d, r=b−f:
```
C =
1 0 0 0 0 0 1  0  0
0 1 0 0 0 0 0  1  1
0 0 1 0 0 0 1  0  0
0 0 0 1 0 0 0 -1  0
0 0 0 0 1 0 1  0  0
0 0 0 0 0 1 0  0 -1
```
Then G=CᵀBC is real PSD and matches every literal specified entry. Its full explicit form is
```
1 t 0 0 0 0 1 t t
t 5 0 0 0 0 t 5 5
0 0 3 t-2 1 1 4 2-t -1
0 0 t-2 3 1 1 t-1 -3 -1
0 0 1 1 3 t-4 4 -1 4-t
0 0 1 1 t-4 3 t-3 -1 -3
1 t 4 t-1 4 t-3 9 1 3
t 5 2-t -3 -1 -1 1 8 6
t 5 -1 -1 4-t -3 3 6 8
```
Since C contains identity, rank G=rank B=4. The completion exists over Q(√5) but not Q. This is a literal real PSD witness, not merely a postulated irrational optimization point.

## 4. Scope and distinction from other open problems

The example proves Laurent's exact unrestricted rational matrix-entry completion question false if not previously solved. It is a unique-completion example even with all entries integer where specified, all diagonals specified and all strictly positive. It is independent of the rational CP-factorization question. It does not claim K2,2,2 itself fails rational completion; the actual graph here has nine vertices, and added auxiliary vertices are crucial. It does not claim an order minimum. The mechanism is a transfer from a standard irrational one-variable SDP into literal Gram-entry restrictions via exact auxiliary-vector identities; the latter is the new explicit matrix-completion construction.

The exact replay (SymPy rational/quadratic arithmetic) checks the literal mask, all entries, constructive PSD rank, every forced relation as polynomial, and uniqueness. A separate actual native Lean proof is desirable; no native claim in this written note.

Exact untouched Python/SymPy replay PASS: 35 literal specified integers, ten free entries all irrational in the unique completion, three exact zero-norm relations, 27 kernel-row equations with rational coefficient rank nine, hence exactly one algebraic parameter before PSD tests. Base and completed PSD rank four by congruence and exact symbolic checks; upper determinant 5−x² and lower determinant x²−5 with x−1≥0 force √5. No floating point.

## Independent audit
# Independent mathematical and exact replay review: Laurent 2000 rational PSD completion counterexample (PASS)

Public primary scope: Monique Laurent, SIAM J. Matrix Anal. Appl. 22 (2000) 874–894, §1.3 p877, DOI 10.1137/S0895479899352689, https://ir.cwi.nl/pub/2111/2111D.pdf . The question is actual rational partial-entry matrix PSD completion without any rank restriction, explicitly separated from prior irrational general affine SDP feasibility. Laurent's definition specifies any subset of diagonals and selected off-diagonal positions; the literal 9×9 all-diagonals integer example is within this scope. It does not claim all-ones diagonal, exact rank constraint, CP factorization, or smallest order.

Independent proof check: exactly three vector identities are forced by norms involving only prescribed entries: p=a+c+e (norm9, known dot sum9), q=b−d (norm8, dot difference8), r=b−f (norm8, dot difference8). Every real PSD completion admits a real Gram representation without a rank assumption, hence these three zero squared norms force the vectors to vanish identically. All upper/lower cross terms of the base six vectors are prescribed zero, lower cross group entries one. The fixed p·q=1 and p·r=3 therefore give y=x−2,z=x−4, no shared variable was imposed directly on the partial entries. The upper PSD block gives x²≤5 and the Gram of c+d,e+f gives 2[[x+1,2],[2,x−1]], hence x−1≥0 and x²≥5. This forces the only real feasible x=√5, irrational by prime factorization. All nine-vector Gram entries now forced. Existence: the upper 2×2 base block is rank-one PSD; the lower block, in its invertible rational sum/difference basis, is exactly 2 times direct sum of [[√5+1,2],[2,√5−1]], (5−√5), (7−√5). The first block is rank-one PSD (det zero, positive diag) and the scalars positive. Thus base rank four. The integer coefficient matrix C contains identity, making the full completion CᵀBC PSD rank four. No issue with unconstrained entries being logical variables shared implicitly, all were independent before the PSD implications.

Untouched original author Python replay the accompanying certificate was independently run from stdin with SymPy, EXIT0. Output: 35 fixed integer positions, 10 free entries, three forced zero-norm kernel identities, rational linear coefficient rank9, single x parameter, exact PSD completion rank4. Every free position irrational. A separate JS replay the accompanying certificate uses only pairs of exact integer coefficients representing Q(√5), not SymPy or floating point. It independently reconstructed the full 9×9 Gram, checked all 35 known entries and each of ten free irrational entries, 34 ordered terms in the three zero-norm residual identities (all known), congruence by rational plus/minus basis to two rank-one blocks and two positive scalars. Direct mathematical review confirms the uniqueness argument.

New bounded independent priority check: Eisenberg-Nagy–Laurent–Varvitsiotis, arXiv:1203.6602v2 (Sep18 2012), §5 Concluding Remarks p16, https://ir.cwi.nl/pub/19998/19998B.pdf PDF lines 531–536, explicitly repeats that a rational-valued partial matrix with a real PSD completion is not known to have a rational completion. The rank-restricted hardness theorem of the same paper is distinct. Laurent–Rendl's 2005 survey also repeats this unknown question. Independent targeted searches combining “rational partial matrix”, “rational completion”, “irrational”, “positive semidefinite”, “PSD completion”, Laurent and recent years through 2026 surfaced these original open statements, other special closed cases, unrestricted general affine SDP examples already credited, and rank-restricted hardness; no later specialized unrestricted partial-entry counterexample was found. This supports bounded priority only, not an absolute statement of worldwide novelty.

Conclusion: independent PASS on precisely Laurent's actual public question; this is a complete negative resolution with unique unrestricted real PSD completion and no rational completion. Written proof plus exact independent replays, no Lean-native or minimum-order claim from this audit; no remote writes.
