# Truncation-side repeated-order closure, exact Monge side inequality, and a six-cell non-equitable ordinary carrier

## Scope
Follow-up to independent #1729 truncation-corner dominance and exact protected OriginalCosineDeterminantInterface blob5313a9497d36d1cd06d045384b201594656a0f55. Prior #1715 ordered dominance and #1725 switches, #1709 equitable shape quotient, #1701 selective cross-safe and Feng–Lin Thm3.6 positive generalized minimum credited. The repeated-coordinate side move was already proved as an optional strengthening in #1729; here it is assembled into a full finite side-order closure and provides a genuinely new actual six-cell min6 carrier not certified by previously executed dominance/equitable/orbit criteria. Separately §4 gives a new universal analytic strict Monge inequality of truncation side lengths and consequent order-free linear diagonal constraints; no new metric carrier requiring specifically that Monge inequality claimed. No general CFMP or remote/native result.

## 1. Full repeated-coordinate side-order closure
Actual positive truncation side function, vertex side with two incident edge coshes a,b and opposite o, all>1:
```
β(a,b;o)=arcosh K(a,b;o), K=(o+ab)/sqrt((a²−1)(b²−1)).
```
The exact protected cosine identity checked in #1729 identifies corner selected π iff opposing truncation side β0≥β1+β2. The side function increases in o, decreases in a,b separately. There is an additional exact diagonal move: when opposite o=a,
```
K(a,b;a) = (a/sqrt(a²−1)) sqrt((b+1)/(b−1)).
```
Both factors strictly decrease in their own positive cosine coordinate. Thus decreasing the repeated a simultaneously in incident and opposite slots INCREASES β; increasing both simultaneously decreases it. Same if o=b by symmetry. This local implication is valid through any intermediate rank tuple, with all values>1, and does not require an intermediate tuple to be an actual face.

For a fixed owner order weakly respecting unknown cosh values, sort the pair of incident ranks of each side signature. Define directed increase-side reachability by finite elementary moves in rank space:
* lower either incident rank by one, or increase opposite rank by one, when rank stays valid;
* if one incident rank equals the opposite rank, lower both simultaneously by one;
* re-sort incident ranks (symmetry).
Each move weakly increases actual β. Equality/tied real values do not affect validity. All possible rank signatures lie in finite set of at most d³ tuples, so ordinary finite transitive closure computes a certified preorder; no converse assumed. Its reverse certifies side decrease. In particular one can first change toward repeated-coordinate form, then perform repeated move, then change further. This is stronger than only comparing initial/final triples componentwise.

For a selected flat source corner and candidate target corner, certify target long side ≥ source long and match two target shorts to source shorts with each target ≤ source using the above closure. Then exact actual target β_long≥sum shorts ⇒ target selected original edge π ⇒ unique full opposite flat packet. Use these implications together with earlier full interleaved six-slot switch/monotone closure and previous actual saturation state conditions. If all finite owner orders and all nonempty flat states fail, then by #1729 proof the positive generalized fullturn minimizer from strict angle allocation is ordinary and unique. No alteration of physical carrier or new analytic existence assumption.

## 2. Exact new actual six-cell carrier
Physical edge order (01,02,03,23,13,12). Pair records (t,f;s,g;p):
```
[4,1,5,2,[0,2,1,3]]
[3,3,5,3,[0,2,1,3]]
[4,3,0,2,[0,1,3,2]]
[1,0,2,1,[1,3,0,2]]
[0,3,3,1,[3,2,0,1]]
[1,2,4,2,[3,1,2,0]]
[4,0,2,3,[3,1,2,0]]
[1,3,5,0,[2,3,1,0]]
[0,1,0,0,[3,0,1,2]]
[3,2,1,1,[0,2,1,3]]
[3,0,2,2,[2,0,3,1]]
[5,1,2,0,[2,0,3,1]]
```
All 24 faces matched once with p(f)=g and odd p; dual graph connected. Actual edge-end union, degree-two endpoint adjacencies and no endpoint reversal give genuine circular link vertex stars. Actual owner rows:
```
0 1 2 2 1 2
0 0 1 0 0 0
0 0 0 0 0 1
0 2 1 0 0 0
0 2 1 0 0 1
2 0 1 0 0 0
```
Owner degrees (22,8,6) all distinct. One connected closed orientable link with 24 corner triangles,36 sides,6 vertices, χ−6 genus4. Equal-share allocation 2π/degree at every literal occurrence gives max corner 242π/264=11π/12<π. Fullturn target strict.

Canonical actual owner-labelled K4 shapes under all24 vertex permutations:
```
012212, 000001, 000001, 000012, 001021, 000012.
```
All degrees distinct ⇒ no nontrivial equitable owner partition. Unique shapes at cell0 and cell4 can have locally possible distinct-owner flat splits; exact positive local panels are checked with actual raw numerator negative and squared beyond D1D2 (choose coshes2,3,100 in candidate owner order). This directly prevents prior local cross-safe and singleton-shape/orbit-saturation certificates on those packets. Every global automorphism preserves actual owner labels (distinct degrees) and therefore fixes each unique shape cell. No assertion every unrelated sufficient theorem fails.

Previous FULL interleaved six-slot monotone/switch plus ordinary componentwise side corner rule #1729, cross rank prune, π cap and saturation conditions has exactly THREE surviving nonempty necessary models:
```
order   sole flat selected pair (cell,index)
102     (4,1)
120     (0,0)
210     (0,0)
```
Cell/slot indices zero-based. All three have pi unit totals (1,0,1). No actual geometry claimed by these survivors. Adding repeated-coordinate side reachability gives zero models across all six orders.

Here are explicit new corner implications for all survivors, using owner RANK signatures (indices0,1,2 in that order), each corner written long first and its two short sides after.
* Order102: source cell4 corner(v1, omitted3) has sides (012;011,110), where each xyz means sorted incident x,y and opposite z. Target cell0 corner(v0, omitted3) has (012;022,120). Long same. Boost 022→011 by decreasing repeated incident/opposite rank2 to1; boost 120→110 by decreasing incident rank2 to1. Hence target short sides ≤ source; forced cell0 pair2, both selected slots owner2. Together with source's one owner2 π, 3π contradiction.
* Order120: source cell0 corner(v2, omitted3) has (012;110,011). Target cell4 corner(v0, omitted1) has (012;022,120). Same boosts, swapping the short correspondence, force cell4 pair0, both selected slots owner0. Source already one owner0 π, contradiction.
* Order210: source cell0 corner(v2, omitted3) has (012;001,010). Target cell3 corner(v0, omitted1) has (012;122,022). Long same. Boost 022→011→001 by repeated move then incident lowering; boost 122→111→010 by two successive repeated moves. (For 111→010, lower one of the identical incident/opposite ranks, then sort.) Thus forced cell3 pair0, both selected slots owner0, contradiction.

The exact full state replay checks literal corner/edge indices, sides and target owner multiplicities. Hence actual unique ordinary metric exists on this six-cell min6 carrier. It is a new explicit carrier use of the earlier optional diagonal move, not a theorem-level novelty of that derivative itself.

## 3. Exact replay for this carrier
`dec31-cfmp-repeated-side-closure-replay.js` standalone hosted actual PASS: complete 24 face pairings and 72 ordered endpoint adjacency degrees, connected actual dual/link, no reversal, integer degree and corner max242/264, exact shape classes, all six owner orders, previous full 3 and strengthened0 states, three literal forced corner comparisons, and three exact BigInt possible-flat local witnesses. No numerical sampling. No compiler/remote.

## 4. NEW universal decomposition inequality and strict Monge structure of truncation sides
This is an independent exact analytic strengthening of the side cone, not just a transitive closure algorithm. Fix opposite cosh o>1. Set q=arccoth a>0,p=arccoth b>0, so cosh q=a/sqrt(a²−1), sinh q=1/sqrt(a²−1), likewise p. Write
```
H(q,p)=β(a,b;o)=arcosh K,
K=cosh q cosh p+o sinh q sinh p >1.
```
Direct differentiation yields K_q,K_p,K_qp and the elementary determinant identity
```
K K_qp−K_q K_p=o
```
(by expansion and cosh²−sinh²=1 in each variable). Therefore
```
H_qp=[K_qp(K²−1)−K K_q K_p]/(K²−1)^(3/2)
    =(o K−K_qp)/(K²−1)^(3/2)
    =(o²−1)sinh q sinh p/(K²−1)^(3/2)>0.
```
Arccoth is strictly decreasing with negative derivative on (1,∞), so the mixed derivative in original incident coshes a,b also strictly positive (product of the two negative derivative factors). Consequently β is strictly supermodular, equivalently a Monge-type rearrangement relation. Integrate the positive mixed derivative on a rectangle to obtain, for a≤b,c≤d, fixed o,
```
β(a,c;o)+β(b,d;o) ≥ β(a,d;o)+β(b,c;o),
```
strict if both intervals nontrivial. It follows, by choosing appropriate rectangle and using incident symmetry, that for any four sorted incident coshes w≤x≤y≤z with the SAME opposite o,
```
β(w,x;o)+β(y,z;o) ≥ β(w,y;o)+β(x,z;o)
                         ≥ β(w,z;o)+β(x,y;o).
```
Thus rearranging repeated actual side signatures from more aligned to more antialigned pairing can only decrease the sum of two side lengths. More generally for a bipartite collection of incident coefficients paired with common opposite, successive inversion swaps give rearrangement monotonicity for arbitrary finite matching, without assuming identities of actual cells. This is a rigorous comparison among local side-signature values, not a geometric face relabeling.

In particular the **order-free** diagonal identity follows for any a,b,o>1, without needing to know their order:
```
2β(a,b;o) ≤ β(a,a;o)+β(b,b;o),
```
strict if a≠b. This can also be seen directly: diagonal H(q,q)=2 asinh(K0 sinh q) with K0²=(1+o)/2; Cauchy on (cosh q, sqrt(K0²−1)sinh q) and corresponding p gives cosh(half-diagonal sums)≥original mixed cosh. The derivative proof above gives both this and all strict rectangle inequalities.

These are NEW exact linear inequalities between side-signature length variables in the order-free truncation linear cone of #1729: include β(a,a;o)+β(b,b;o)−2β(a,b;o)≥0 for every actual owner triple for which signatures are needed, even if some auxiliary signature does not occur as an actual side (the positive β formula defines it). Add rank-certified Monge inequalities when a partial order is supplied. Any finite nonnegative rational combination of such rows with ordinary triangle strict inequalities and flat weak side inequalities giving contradiction is a sound actual infeasibility certificate. No assertion that cone feasibility suffices for a glued metric, nor that every state excluded by these linear comparisons admits a simple packet dominance contradiction.

### Optional pair-sum closure application
For a fixed owner order, encode an unordered pair of side signatures. In the finite pair-sum descent relation one may (i) decrease either side via earlier side-order closure, (ii) if their opposite rank identical, replace the two incident pairings by more antialigned pairings of the same four incident ranks as above. Each elementary step weakly decreases actual sum. Transitive closure is finite (at most d^6 ordered pair signatures before symmetry); hence target shorts can be compared jointly against source shorts, even when neither individual dominates under a matching. If target long ≥ source long and target short sum ≤ source short sum, source flat packet forces target packet by §1, same global saturation test. This is a broader exact sufficient criterion; the current six-cell certificate does not require this extra pair-sum operation. A bounded exploratory search for a carrier specifically needing Monge pair-sum descent did not complete; no unsupported exclusion, new metric existence, or survey exhaustion claimed.

Exact standalone `dec31-cfmp-truncation-monge-replay.js` (1390B) hosted PASS: 1573 exact rational hyperbolic-coordinate panels verify the mixed derivative determinant identity and positive numerator, plus 1573 exact diagonal Cauchy controls including the equality case. The universal calculus/Cauchy proof is independent of these finite controls.
