# Truncation-corner side dominance: a new non-equitable nine-cell ordinary minimum-six triangulation

## Scope and sources
Follow-up to source-theories #1715 ordered flat-packet dominance and #1725 transverse-switch propagation, with actual protected OriginalCosineDeterminantInterface.lean blob5313a9497d36d1cd06d045384b201594656a0f55. Previous positive generalized flat classification, #1409 saturation, Feng–Lin arXiv:2610.25217v3 Thm3.6 positive minimizer and Luo–Yang arXiv:1404.5365 convex co-volume machinery credited. Earlier equitable shape quotient #1709, local cross-safe #1701, prior general orbit saturation distinct. New comparison uses actual truncation corner hyperbolic side cosine identities rather than whole six-slot dominance; exact witness genuinely outside union of those earlier finite criteria. No unrestricted CFMP, general min6, or world-first claim.

## 1. Exact actual corner-side formula on the entire positive cosh domain
For any three actual original vertices i,j,k of a cell, let a,b be coshes of the actual original edges ij,ik and o that of jk. Define the positive real length
```
β(a,b;o)=arcosh [(o+ab)/sqrt((a²−1)(b²−1))],
a,b,o>1.
```
Its argument exceeds1 strictly: o+ab>ab>sqrt((a²−1)(b²−1))>0. This is the right-angled hexagon truncation side formula on this face, corner i. It is well-defined for every strictly positive original length packet, even flat, as an algebraic hyperbolic side length. To ensure the actual generalized angle relation without assuming a genuine flat triangle exists, directly verify the cosine formula:

In protected original physical frame (01,02,03,23,13,12), let six coshes (r,a,b,o,c,d) all >1. At corner vertex0, target original edge01 (r), the two incident truncation triangle sides (meeting this angle) have lengths β1=β(r,a;d), β2=β(r,b;c), and the opposite side β0=β(a,b;o). Their raw hyperbolic triangle cosine expression is
```
(cosh β1 cosh β2−cosh β0)/(sinh β1 sinh β2).
```
Substitution of the positive formulas gives numerator, before cancellation of common positive denominator,
```
(d+ra)(c+rb)−(r²−1)(o+ab)
= ab+cd+r(ac+bd)−(r²−1)o=N.
```
The two squared sinh numerators are exactly
```
(d+ra)²−(r²−1)(a²−1)=r²+a²+d²+2rad−1=D1,
(c+rb)²−(r²−1)(b²−1)=r²+b²+c²+2rbc−1=D2.
```
All square roots positive, so the raw expression is literally N/√(D1D2) from the protected interface. Reframing by any true vertex permutation yields the same local identity at every corner and incident original edge. No arbitrary six-slot permutation and no use of a nonexistent ordinary triangle at a flat length tuple.

The actual generalized angle on r is π iff raw≤−1. Since all β>0, this is equivalent to
```
cosh β0 ≥ cosh β1 cosh β2+sinh β1 sinh β2
          = cosh(β1+β2)
iff β0 ≥ β1+β2.
```
The ordinary condition raw∈(−1,1) gives in particular β0<β1+β2. Conversely if every corner triangle satisfies all strict triangle inequalities then each corresponding raw is in (−1,1): one inequality gives raw>−1 as above; other two give β0>|β1−β2| and thus raw<1 by cosh difference. Established positive generalized flat classification (unique opposite π pair) then excludes all nonordinary cells. This makes the truncation side identities exact on the whole domain including equality of flat lengths. At any generalized flat corner its unique selected incident edge determines the long side opposite that angle; strictly exceeds each of the other two positive sides even at equality of their sum.

## 2. Monotonic owner-side orders and corner dominance
β is symmetric in its two incident coshes. Write K=(o+ab)/sqrt((a²−1)(b²−1)). Its partial derivative in the opposite coordinate o is strictly positive. Its a-derivative is
```
∂_a K = −(b+a o)/[(a²−1)^(3/2) sqrt(b²−1)] < 0,
```
and b-derivative symmetrically negative. Since arcosh strictly increasing, β increases in opposite and decreases in each incident cosine. This proves weak inequalities under weak order comparisons.

Identify every actual corner/face side by the signature (unordered two incident ACTUAL owner labels, opposite actual owner label). Identical signatures have identical β everywhere, not merely at a special target, including signatures repeated within a cell and in different cells. In particular actual paired-face sides agree, since actual face pairing transports all three owner identities and the corner marking exactly. No assumption of global distinct side variables or globally injective geometric development.

Given a total order of actual owners weakly respecting their unknown positive cosh values, a side signature X is certified ≥ side Y if its opposite owner rank is ≥ Y's and its two incident ranks after sorting are coordinatewise ≤ Y's. This compares actual β values by preceding monotonicity; arbitrary tie breaking is safe (inequalities weak). Thus for a source flat packet at any of its four corners, its long side S0≥S1+S2. If a prospective target corner corresponding to any one of its selected original edges has certified β0≥S0 and its two other sides can be matched bijectively with ≤S1,≤S2, it follows that β0≥β1+β2. By §1 the target original edge contributes π, so by exact generalized flat classification its entire target opposite packet is forced. This local implication does NOT require comparing all six original coshes or obtaining one by transverse permutations. It may preserve one face side exactly while shrinking the other two side lengths by differing original edge changes. It remains true if target is same cell (different selected pairs would contradict) or different cell; actual occurrence multiplicities preserved.

Use these additional directed implications in the finite necessary state criterion of #1715 and #1725: for each of finitely many total owner orders (ties arbitrary), choose ordinary or one of three opposite flat pairs at each actual cell. Respect actual local prunings, previous dominance/switch implications, and new corner implications. Count π units per ACTUAL owner, cap k_e≤2. If k_e=2 all its incident cells must be flat (ordinary angles strictly positive). For a nonempty flat set at least one selected owner must have k_e=1: otherwise all selected owners saturated and their strict allocation sum 2π|F| contradicts the strict cell slot sum<2π on each flat cell. These are necessary conditions of any actual generalized fullturn critical metric. If no nonempty state meets them in any owner order, positive generalized minimizer from cited strict-allocation existence theorem is ordinary. Convex co-volume and ordinary positive Hessian (stacked actual restriction injective because every owner occurs) give uniqueness, isometric original face pairing and no edge cone defect at fullturn.

## 3. Order-free side linear certificates and optional monotonic extension
An independently usable finite consequence does not need total length order. Assign a positive variable b_σ to every distinct actual side signature. For proposed cell packet state, every flat corner imposes b_long≥b_short1+b_short2 and every ordinary corner all three strict triangle inequalities. Actual β supplies a solution of this finite linear system if state realizable. Any exact nonnegative combination of the inequalities yielding contradiction therefore excludes the state, including a simple directed cycle of strict long>short arcs; no claim that feasibility suffices for a metric. One may add weak certified side comparisons for a known partial order to this linear system. Even WITHOUT an owner order, equal signature sides must be identified, so e.g. repeated sums and directed cycles can be tested globally. The direct corner dominance above is a simple strong local use of the same side inequalities.

Further exact local side monotonic move holds for repeated incident/opposite owner label: when o=a,
```
K(a,b;a)= [a/sqrt(a²−1)] sqrt((b+1)/(b−1)),
```
strictly decreasing in both a,b>1, by positive factors and derivative of a/sqrt(a²−1)<0. Same for o=b by symmetry. Thus in an order-based side comparison, simultaneous increase of one repeated incident/opposite coordinate keeps the side nonincreasing, even though opposite coordinate increases. This can be interleaved with earlier coordinatewise side monotonic changes on finite owner-rank triples, expanding the certified side order. The witness below uses ONLY the simpler comparison in §2, not this optional strengthening or a larger linear-program certificate. No general order-free no-flat classification asserted.

## 4. Actual nine-tetrahedron min6 witness
Pair records (t,f;s,g;p), physical edge order (01,02,03,23,13,12):
```
[8,1,7,3,[2,3,1,0]]
[1,1,5,0,[3,0,1,2]]
[6,3,3,0,[2,3,1,0]]
[7,1,4,1,[0,1,3,2]]
[4,2,6,2,[3,1,2,0]]
[2,3,7,0,[1,2,3,0]]
[1,2,5,2,[3,1,2,0]]
[3,3,1,0,[2,3,1,0]]
[0,0,1,3,[3,2,0,1]]
[2,2,2,0,[3,2,0,1]]
[6,1,6,0,[3,0,1,2]]
[0,2,5,1,[3,0,1,2]]
[8,0,0,3,[3,2,0,1]]
[8,3,7,2,[0,1,3,2]]
[3,2,0,1,[3,0,1,2]]
[8,2,3,1,[0,2,1,3]]
[5,3,4,0,[3,1,2,0]]
[4,3,2,1,[2,0,3,1]]
```
All 36 faces matched exactly once, all p odd and p(f)=g, dual graph connected. Full signed edge-end union and degree-two endpoint adjacency compute the actual unreversed edge circuits and circular stars. Actual owner rows:
```
0 1 0 1 0 1
1 1 0 0 1 0
2 1 0 2 0 0
0 0 1 1 1 1
1 2 1 0 1 0
1 0 0 0 1 0
1 1 1 1 1 1
0 1 2 0 1 2
0 2 1 0 1 1
```
Owner degrees (21,27,6), all distinct. One connected orientable vertex link, 36 triangular corners,54 paired sides,6 link vertices, χ=6−54+36=−12 genus7. Hence genuine compact negative-Euler link carrier. Equal-share allocation 2π/degree on each literal occurrence gives exact owner totals2π and all local vertex sums ≤198π/378<π, integer checked.

Canonical actual owner-labelled K4 shapes in cell order (lexicographic minima over all24 vertex permutations):
```
001110, 001011, 002012, 001111, 002111, 000011, 111111, 012012, 011012.
```
Every shape distinct. All owner degrees distinct, so any equitable partition can only have singleton blocks (equal equitable incidence counts imply equal total degree after summing). Consider cell4's actual selected pair slots1,4, with distinct owners2,1, a locally possible split flat: true frame positions [1,0,2,4,3,5] gives owner labels (2,1,1,1,0,0). Set owner coshes x0=3,x1=2,x2=100. Raw numerator N=−18785,D1=D2=11212, N²−D1D2=227167281>0, so selected packet genuinely flat on this local positive panel (NOT a glued global metric). Thus prior selective cross-safe condition cannot rule this pair out. Its singleton shape class gives just π on each distinct selected owner and fails earlier singleton-equitable saturation condition. Global automorphisms must preserve distinct owner degrees and hence each singleton shape class; previous global orbit saturation likewise cannot certify the pair. No claim every unrelated known sufficient theorem fails.

### Exact new consequence
Replay all six length orders and state choices. With previous cross/pruning, exact owner budgets and saturation conditions, full six-slot coordinatewise dominance and #1725 transverse switch-before-dominance, and even full interleaving of switch, true frame and unit owner-rank monotone steps, exactly ONE nonempty state survives: rank order 1<0<2, cell4 flat at pair1 (slots1,4 selecting owners2,1), all other cells ordinary. This is a necessary-model survivor, not real metric. Counts by lex order (012,021,102,120,201,210) are (0,0,1,0,0,0). New corner comparison forces contradiction on this survivor:
* At cell4 vertex1, the selected original edge13 has opposing side on face omitted3. Source long side signature (1,0;2), shorts (1,0;0),(1,1;1) (incident labels sorted by this owner order).
* At cell7 vertex0, the candidate selected edge03 has opposing side on face omitted3. Target long side signature EXACTLY (1,0;2), shorts (1,2;0),(0,2;1). Both target shorts certified ≤ source respective shorts since their opposite owners unchanged and both incident ranks weakly increased. The long signature unchanged.
* Therefore actual source flat long≥short sum implies target corner long≥short sum, hence target edge03 selected π, forcing cell7 pair2 (slots2,5) by the exact packet classification.
* Cell7 both selected slots have actual owner2 (its row is 0,1,2,0,1,2), giving two more π on owner2 in addition to source cell4's one. This violates fullturn cap2.

All six orders now have zero nonempty states, as full exact replay verifies. The new theorem establishes unique actual ordinary hyperideal fullturn geometry for this genuine min6 carrier. Previous ordered criterion and its switch-before-dominance extension alone failed to certify it; previous local bichromatic/cross-safe, equitable and orbit conditions fail for the exhibited candidate. The companion also separately exhausts the full interleaved switch+monotone reachability from #1725: at d=3 all reachable rank-six tuples are enumerated by breadth-first closure under selected-pair reframes, admissible switches, and unit rank steps increasing a selected coordinate or decreasing a transverse coordinate. This stronger model still has exactly the same sole survivor. Adding the corner implications makes its count zero as well. This is a new actual metric existence certificate beyond both earlier dominance variants and all preceding equitable/local shape conditions, not a statement of minimal complexity of proofs or world-first triangulation.

## 5. Exact replay
Standalone `dec31-cfmp-truncation-corner-dominance-replay.js` (hosted actual PASS) checks complete 36 face pairs/end incidences, connected dual/link, signed no reversal, actual owner rows, Euler and strict integer corner, all canonical shape signatures, complete six owner order state counts before/after corner rule, direct literal two-corner signatures and actual forced owner multiplicities, and BigInt local flat panel. The finite tests supplement the universal geometric proof; no native Lean/remote claim or further unverified full carrier classification.
