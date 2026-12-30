# Global two-length caps from triangle and singleton guards: ordinary min-six realization with unrestricted other cells

## Scope and new theorem
Follow-up to geometry-first graft length cap private-owner theorem (CFMP_GRAFT_LENGTH_CAP_PRIVATE_OWNER_ORDINARY.md (#1847)) which required at most one distinct low per cell. This is a different global analytic closure with stronger witness resource but NO restriction whatsoever on other tetrahedron shapes or number of distinct low/high labels per cell. It forces ALL actual owner coshes at most2, so no generalized flat selected pair anywhere. This permits arbitrary overlapping private low ownership, no complete low-block structure, no connected high graph, no repeated shapes, no rank enumeration, no assumed equality among lengths. We construct actual minimum-six carriers with mixed distinct low labels satisfying witness counts; this is a sufficient class, not unrestricted CFMP.

Let actual finite closed face-paired orientable ideal pseudo-triangulation have unreversed actual edge stars, negative-Euler closed vertex links, strict fullturn angle allocation. Partition actual owners into highs and lows. Require only:
- For every high h, at least SIX DISTINCT actual high-only tetrahedra with h on three edges of a triangle and some other high g on complementary three star edges. Partners may vary.
- For every low e, at least SIX DISTINCT actual guard tetrahedra where exactly ONE literal slot is low, namely e, and all other five slots high (arbitrary high labels/repetitions).
No restriction on ANY other tetrahedron, including all-low, repeated/mixed low owners, six distinct owners, any high incidence. Witnesses counted literally. Then there exists a unique genuine ordinary fullturn hyperideal metric. Every positive generalized metric with these fullturn2π targets is ordinary.

The witness conditions themselves imply all actual edge degrees≥6 (each high at least18 triangle occurrences, each low≥6 singleton occurrences). Thus no separate min-valence premise. Actual constructed families below attain degree exactly6 for some lows and contain four-distinct-owner mixed low cells. The known min≥7 result remains prior literature, not claimed here.

## 1. Source and global positive generalized setting
Actual protected OriginalCosineDeterminantInterface dev blob5313a9497d36d1cd06d045384b201594656a0f55, original positive generalized classification. True target-edge cosh frame (r,a,b,o,c,d)>1 in physical order(01,02,03,23,13,12), r opposite o:
```
N=ab+cd+r(ac+bd)−(r²−1)o
D1=r²+a²+d²+2rad−1
D2=r²+b²+c²+2rbc−1.
```
Raw cosine N/sqrt(D1D2), ordinary genuine angle if ordinary; positive generalized flat has precisely one opposite π pair, four zero, selected raw≤−1. All other generalized angles nonnegative. Actual strict fullturn allocation gives positive generalized metric via Luo–Yang arXiv:1404.5365v2 Thm6.3, with actual face-paired pseudo-triangulation and strict B_k definition (§2.1,Def6.1), https://arxiv.org/pdf/1404.5365. Once ordinary, actual curvature map injective Thm5.1. Thus prove uniform no-flat for all such length vectors. No assumption angles prescribed independently by arbitrary local geometry.

## 2. High triangle-graft length cap C=11/10
In actual h-triangle graft let x=cosh l_h, y=cosh l_g. At triangle target frame (x,x,y,y,y,x),
```
N=(x+1)²y
D1=(x+1)²(2x−1)
D2=(x+1)(x−1+2y²).
```
At star target frame (y,x,x,x,y,y), N=x²+y²+xy²+x>0. All six edges in these two classes by true permutations of triangle vertices. Thus every raw numerator positive, cannot have selected π, hence cell always ordinary (not a conditional ordinary claim). Its three h angles equal α>0 with cosα>0 and
  cos²α=y²(x+1)/[(2x−1)(x−1+2y²)] < (x+1)/(2(2x−1)).
For x≥11/10 the latter ≤7/8 (decreasing in x>1). But cos²(π/9)=(1+cos(2π/9))/2>7/8: use cos t≥1−t²/2, t=2π/9<44/63 by π<22/7, then 1−(44/63)²/2>3/4 exactly since 2·44²<63². Hence α>π/9 if x≥11/10. Six distinct actual graft cells contribute18 such positive h angles >2π, contradiction to fullturn. Partner coshes arbitrary positive, no mutual high bound premise in this step. Thus
  1 < cosh l_h < C=11/10    for EVERY high h.

Elementary global selected bound: whenever both selected coshes r,o≤2, regardless all four transverse lengths>1,
  N >2+2r−2(r²−1)=2(r+1)(2−r)≥0.
Therefore no flat selected pair can consist of two short (≤2) labels. In particular no pair of highs can be selected in ANY cell, even if other slots are very long or multiple other lows.

## 3. Guard length cap 2 for every low, independent of other low incidences
Fix low e and suppose z=cosh l_e>2. Examine ANY of its six actual guard cells. Exactly one low literal slot e there, all other five coshes high<C. If this guard is flat, its selected pair cannot consist of two highs by section2, hence must contain e; its angle at e exactlyπ>π/3. If guard ordinary, target frame r=z, all other coshes≤C and >1. Then
  N < (z+1)[2C²−(z−1)],
  sqrt(D1D2)>(z+1)²
(the denominator since both transverse factors >1; strict as before). If N<0 ordinary angle>π/2. Otherwise divide by positive denominator and use above bounds:
```
cos α < (2C²−z+1)/(z+1)
       < (2C²−1)/3 = 71/150 < 1/2.
```
Here function equals (2C²+2)/(z+1)−1, strictly decreasing; z>2. Hence α>π/3 in either ordinary case. Thus each of six DISTINCT actual guard cells contributes strictly >π/3 at e; six give >2π, contradiction. Every other generalized angle at e nonnegative, does not weaken. Therefore EACH low cosh≤2 independently. No restriction on low multiplicities or how different low owners meet outside guards, no global star saturation or count assumptions.

Now all actual owner coshes≤2 (high strictly C<2, low≤2). In ANY tetrahedron and any target edge, all transverse coshes>1, elementary lower N>0 of section2 applies. Thus no edge can have selected π and every positive generalized tetrahedron ordinary. Actual variational existence and uniqueness from section1. This is a global direct length-cap theorem, not only a residual feasibility test; it covers arbitrary topology/labels outside the actual witness requirements.

## 4. Actual new singleton-guard and overlapping-guard pair groups
We realize the theorem with two interchangeable signed two-port gadgets. Primitive seeds have same first two high-only cells and first three face records as earlier high graph scaffolds, but different low rows with one or two low slots (not previous degree-six two-slot-each archetype). Seed degrees merely nominal before lift; no strict allocation at seed required. Physical slots(01,02,03,23,13,12), labels0=A,1=B,2=e.

### Single-low-six-guard group
Five seed rows:
```
010010
101001
001012
001012
001021
```
Face records indexed0..9:
```
[1,0,0,3,[3,2,0,1]]
[0,0,0,1,[1,2,3,0]]
[1,2,1,3,[1,2,3,0]]
[0,2,2,1,[2,3,1,0]]
[1,1,3,1,[3,1,2,0]]
[2,0,4,0,[0,1,3,2]]
[2,2,3,2,[1,0,2,3]]
[2,3,3,3,[0,2,1,3]]
[3,0,4,2,[2,3,1,0]]
[4,1,4,3,[1,3,0,2]]
```
Take two sheets n=2; only record5 shifted target sheet+1 mod2 (mask32), others same sheet. Actual directed base signed winds (−1,+1,+1) so original high/low circuits all merge. Six low-containing cells each have exactly one low slot, private e actual degree6 and six singleton guards.

### Mixed-overlap-twelve-degree guards group
Five seed rows:
```
010010
101001
001121
001121
002012
```
Face records:
```
[1,0,0,3,[3,2,0,1]]
[0,0,0,1,[1,2,3,0]]
[1,2,1,3,[1,2,3,0]]
[0,2,2,3,[0,1,3,2]]
[1,1,3,3,[1,3,0,2]]
[2,0,3,0,[0,3,2,1]]
[2,1,3,1,[2,1,0,3]]
[2,2,4,0,[3,2,0,1]]
[3,2,4,2,[1,0,2,3]]
[4,1,4,3,[1,3,0,2]]
```
Take six sheets n=6, shift record i by bit_i(mask609) modulo6. Mask609=bits0,5,6,9. Exact directed winds(−5,−1,2); both highs merge (coprime6), original low splits into TWO actual distinct roots (gcd6,2=2). In each sheet the first two low-containing seed rows are singleton, the third row has two low slots. Derived actual row labels verified below: total twelve singleton guard cells, six for each low, and six mixed cells each containing both distinct lows once (four distinct owner labels). Each actual low degree12, six own guards and six shared mixed cells, complete star contains12 distinct cells. No pure-two-low same-label cells here.

### Same actual open signed ports for both groups
For either n, cut records1,2 in sheet0 only (common high-only pairs), bits1,2 zero. Add four graft cells indices o=5n through o+3, two A-triangle and two B-triangle (nominal rows (A,A,B,B,B,A) twice and swapped twice), using exact standard eight records:
```
[1,2,o+1,0,[3,2,0,1]]
[1,3,o,0,[2,3,1,0]]
[o,1,o+1,1,[2,1,0,3]]
[o,2,o+1,2,[1,0,2,3]]
[0,0,o+2,0,[0,1,3,2]]
[0,1,o+3,0,[1,0,2,3]]
[o+2,1,o+3,1,[2,1,0,3]]
[o+2,2,o+3,2,[1,0,2,3]].
```
All true odd face maps. Exact direct DSU derives ACTUAL owner labels from port roots and remaining nominal low circuit roots. For each high A/B, precisely three distinct same-slot through strands01,02,12 between respective L,R face3 ports, ordered endpoint reversal; exactly6 endpoint classes, every high occurrence accounted. For each low one closed unreversed root, two endpoint classes, literal degrees6 or12. No additional roots or reversal. All four designated ports unmatched, all other faces paired once, actual face labels rechecked with derived roots. All corners connected in each open group. Actual graft rows pure h-triangle with one other high star, verified on derived labels, two witness cells per high per group. Guard and mixed-cell counts as above verified directly, not inferred from voltage divisibility alone.

First group total14 cells, actual high contributions(44,34), low6. Second total34 cells, high contributions(96,84), two lows12. They have identical signed high port interfaces, but different actual low geometry and valences. No repeated-shape hypothesis used.

## 5. Actual infinite min-six mixed guard network
Take any finite connected loopless multigraph, each vertex POSITIVE EVEN degree≥4 (quadruple any connected graph or double a graph of simple minimum degree≥2). Independently assign either of the above groups to each literal graph edge with its two endpoints high A,B in arbitrary order. Private low labels fresh per group. Choose at least one group of each kind for actual min6 and mixed low incidence. At each vertex with d ports even, pair R_i to L_{i+1} via odd permutation fixing3, transposition(01) except i=1 transposes(02). Standard signed port proof: one tour permutes triangle slots by 3-cycle, three tours return names and total3d strand reversals even, so exactly one unreversed actual high circuit. Distinct high labels cannot merge since joined face mono in correct high. Lows untouched. Connected corner components of all groups glued along connected graph, one closed orientable vertex link from actual odd face pairings and unreversed edge-end circles.

With m_S,m_M group counts, h high vertices:
```
T=14 m_S+34 m_M
actual owners=h+m_S+2 m_M
link Euler=2h−26 m_S−64 m_M<0 (m_S+m_M≥2h)
high degrees≥4·34=136, lows6 or12.
```
Each high actual incident group supplies TWO distinct h-triangle witness cells, so d≥4 gives at least8≥6 witnesses. Every low has exactly six singleton guards, regardless other mixed cells. At each corner at most two low slots, each actual low degree≥6; highs≥136, so strict normalized equal-share fullturn allocation ≤2/3+1/68<1, actual exact totals2 and positivity. Thus theorem applies independently of actual non-guard mixed cells. If at least one singleton group, min actual valence6; mixed groups have genuine overlapping distinct-low cells; no universal high if underlying graph no vertex incident to every edge (complete graph on ≥3 vertices doubled, cycles doubled, etc.). This actual family witnesses the new global theorem, though the theorem has NO restriction on other cells and no incidence graph premise. It is not asserted prior sufficient conditions fail universally or that these particular groups all defeat them.

## 6. Exact replay and scope
Companion experiments/cfmp-global-two-length-cap-guard-ordinary/base-replay.js constructs both primitive literal voltage groups, verifies exact winds(−1,1,1),(−5,−1,2), derives actual low/high owner labels, exact signed port topology, singleton guards and mixed counts. Assembles26 actual carriers/10,272 tetrahedra (doubled cycles3..10 and doubled complete graphs3..7, with alternating group assignments), no universal high, all actual low guard counts exactly6, high degree≥136, strict angle integer checks. Example three-high doubled cycle with three of each group:144 cells, highs258,258,258; three private lows6 and six lows12; Euler−264. Exact rational controls 6,320 high-graft cos²<7/8 panels (x≥11/10) and1,920 guard angle>π/3 panels (z>2, highs near bound), and rational cosine bound comparison. Analytic proof sections2–3 applies to all real positive lengths independently of finite samples. No remote changes; no unrestricted min6 claim, no requirement all extreme mixed-low carrier types constructed here already satisfy guard witnesses.


## 7. Sharpened product guard, four triangle witnesses and five singleton guards (supersedes numerical constants above)

The previous six-plus-six bound is valid but not sharp even within its own argument. In the exact same generalized positive-cosh interface, both denominator factors strictly exceed (r+1)^2, while the numerator strictly exceeds 2+2r−(r²−1)o. Therefore

  N + sqrt(D1 D2) > (r+1)[4 − (r−1)(o−1)].

Consequently a selected opposite pair r,o in any positive generalized tetrahedron necessarily satisfies (r−1)(o−1)>4, irrespective of all four transverse lengths. In particular a pair with r,o≤3 cannot be selected. This concerns the raw cosine clamped at −1, not the stronger but unnecessary N>0 condition previously used. Its use here is as a global product-cap mechanism.

**Strengthened theorem.** Under the same finite actual topology, strict angle allocation and target fullturn hypotheses as above, require merely four distinct triangle/star graft cells per high h, each with one triangle of h and complementary single partner label g; the partner can be any owner, not necessarily high. Require five distinct actual singleton guards per low e (exactly one occurrence of e, all five other slots high), and NO restriction on all remaining cells. Then every positive generalized metric with the prescribed targets is ordinary, and the genuine fullturn metric exists uniquely. This conclusion does not require min6 separately, although five guards only guarantee valence≥5 for that low; the literal examples below have min6.

For a high h let x=cosh l_h. Section 2's strictly decreasing bound is at most 3/4 when x≥5/4. Hence its graft angle α>π/6 (indeed all six raw numerators positive on the two-owner graft). Four cells contribute twelve such angles >2π, impossible. All high coshes are strictly below 5/4 independently of the partner lengths.

Suppose a low e has z>3. In each singleton guard, any flat selected pair lacking e would have both lengths≤3, impossible by the strict product bound. A flat guard therefore contributes π at e. An ordinary guard, using exactly the denominator and numerator bounds of §3 with C=5/4, gives either N<0, hence angle>π/2, or

  cos α < (2 C²−z+1)/(z+1) < 9/32 < cos(2π/5) = (√5−1)/4.

The last strict inequality is equivalent to √5>17/8, checked by 5·64>17². Thus every guard contributes strictly more than 2π/5. Five distinct guards exceed the actual fullturn target. It follows all low coshes≤3. All actual owner coshes≤3 now, and the strict product obstruction forbids every selected pair in every remaining cell, regardless how many labels are low. Variational existence and ordinary uniqueness follow exactly as in §1. No approximation or independent angle prescription is used.

### Actual wider even-network family

The identical literal two-port groups of §4 can be glued on any finite connected loopless multigraph of positive even degrees≥2, not just ≥4. The port cycle argument works unchanged at d=2: the two odd end-face permutations are distinct transpositions with 3-cycle slot transport and all six end reversals cancel over three tours. Consequently each high contributes at least four actual triangle witnesses and degree≥68, each low has six singleton guards and degree6 or12, all corner strict equal-share budgets now ≤2/3+1/34<1. Mixed groups still have actual two distinct lows shared in six cells. The Euler formula is unchanged and negative since mS+mM≥h. A simple cycle with at least one group of each kind has no universal high and, at any vertex of degree2, EXACTLY four h-triangle graft witnesses, satisfying this stronger criterion but not the prior six-triangle assumption (the original seed rows are not matching h-triangle/star shapes). Its mixed cells violate the earlier at-most-one-low-per-cell geometric condition for this high/low partition. This is an extension relative to those witness criteria, not a claim that every such example escapes all previous criteria.

### Exact finite staged closure and heterogeneous target extension

The product bound also yields a more general finite closure certificate, with no predesignated single high/low partition. Assume positive generalized metric existence via strict angle allocation for the actual prescribed positive targets τ_e. Initially put an owner e in the admitted list with bound C_e>1 if it has q≥1 distinct triangle/star graft witnesses (partners arbitrary) and the exact inequality

  0 < τ_e/(3q) < π/2,
  (C_e+1)/(4 C_e−2) ≤ cos²(τ_e/(3q)).

As above this forces cosh l_e<C_e. Each subsequent owner e can be admitted with bound B∈(1,3] when one has a finite family of distinct singleton guards for e whose five other slots are all earlier admitted, with known bounds C_{a}, C_b,C_o,C_c,C_d≤3 in actual frame. All guards are literal and each e slot counted once. For z>B a flat guard contributes π, because any alternative selected pair would have both coshes≤3. For an ordinary guard, using only opposite cosh o>1,

  N < C_a C_b + C_c C_d + z(C_a C_c+C_b C_d)−(z²−1).

Define A=C_a C_b+C_c C_d and D=C_a C_c+C_b C_d (not the cosine denominator factors D1,D2). Both constants positive. Divide the last upper by (z+1)² to obtain the rational function L(z)=[A+zD−z²+1]/(z+1)². If a chosen angle lower witness β lies in (0,π/2] and L(z)≤cos β for every z>B, the actual angle at e is strictly >β, since N<0 directly works except β=π/2 (still strict), and otherwise the denominator is strictly larger. Thus if the sum of chosen guard β's is at least τ_e, the target is contradicted and e admitted. This can be certified by elementary quadratic coefficient bounds after shifting z=B+t, t>0, in the polynomial (z+1)²cosβ−(A+zD−z²+1). This is a genuine heterogeneous per-slot sufficient test; it does not require monotonicity of L in every choice of heterogeneous bounds.

A simple uniform special case uses five preceding caps all ≤C≤3 in each guard, and g distinct guards with 0<τ_e/g≤π/2. The same ordinary-case estimate as above gives

  T(C,g,τ_e)=(2C²+2)/(1+cos(τ_e/g))−1.

Whenever T≤3, admission with B=T is valid. This follows directly from the strictly decreasing bound (2C²−z+1)/(z+1), including β=π/2. For all-fullturn targets, g≥4. Once every owner is admitted to any bound at most3, no selected opposite pair anywhere, hence the actual generalized metric is ordinary. Therefore strict allocation, finite closure and genuine topology suffice for existence and uniqueness. Witnesses may be chosen freely from preceding admitted owners, so later guards can involve earlier noninitial owners. No claim of necessity or global CFMP is made. It is a theorem on literal lengths and target angles, not an assertion that any arbitrary closure graph can be realized as a face-paired carrier.

For example the finite numerical bounds C=11/10 from six triangle witnesses, then ten singleton guards with preceding cap C and fullturn, give a new owner cap below 3/2, since cos(π/5)>4/5 (√5>11/5) and T<131/90<3/2. Sixteen guards with preceding caps≤3/2 then give a further owner cap below3 since cos(π/8)>7/8 (cos² π/8=(2+√2)/4>49/64). Thus the theorem genuinely supports more than the original two levels without introducing unproved numerical constants. These are illustrative certificate thresholds, not a new literal multi-stage carrier claim.

### Supplemental exact replay

The new companion `experiments/cfmp-global-two-length-cap-guard-ordinary/sharpened-replay.js` directly reuses the literal primitive group proof/DSU from the previous replay, expands to simple cycles of length3..10, verifies exact four actual graft cells per high using vertex incidence, all six low guards, actual no orientation reversal, connectivity, strict allocation, and mixed cells. Actual PASS: 16 carriers, 2496 tetrahedra; cycle of length3 with two singleton and one mixed group has 62 tetrahedra, actual degrees [78,130,128,6,12,12,6], link Euler −110. Exact rational controls: 6080 triangle panels for cos²<3/4; 1280 singleton guard panels for cos<9/32; 25600 selected pairs with both coshes≤3 and varied transverse values, checking N≥0 or N²<D1D2. These controls illustrate the analytic all-real proof, never replace it. The earlier replay remains valid separately. Full independent mathematical audit and unchanged exact companion replay passed.


The most general form drops the cap 3 altogether: initial C_e and subsequent B may be any finite >1. Replace the uniform bound on previous guard slots by the actual product-cap checks on the two opposite pairs NOT containing e: (C_i−1)(C_j−1)≤4 in each pair. The flat-guard argument is unchanged; the ordinary bound uses actual transverse caps and only o>1. Thus an admitted owner can have a bound >3. After admitting every owner, check (C_i−1)(C_j−1)≤4 on each literal opposite pair of each tetrahedron, not merely individual caps. This is sufficient globally. All proof steps use only cap validity, strict positive lengths, and the actual opposite-pair condition; no hidden assumption every owner ultimately has C≤3.

A useful special case: three actual triangle/star witnesses per high force C=5/3 (by the exact cos²(2π/9)>4/7 bound already established in CFMP_GRAFT_LENGTH_CAP_PRIVATE_OWNER_ORDINARY.md (#1847), §2). Four singleton guards per low with five highs force B=2C²+1=59/9, because if z>B the raw numerator is strictly negative in the ordinary case, giving angle>π/2, and flat guards contribute π as before. If NO actual opposite pair contains two low slots anywhere, all products are bounded by either (C−1)^2=4/9 or (B−1)(C−1)=100/27<4. Thus this separate three-plus-four criterion allows arbitrarily many distinct or repeated low labels meeting adjacently (up to three low slots per cell), with unrestricted other incidence and no saturation analysis. It is not asserted that the literal cycle examples above require this weaker count; rather, the finite heterogeneous certificate theorem strictly enlarges available analytical conditions. For min-six applications retain degree≥6 and strict allocation as separate actual hypotheses.


The universal two-selected-length bound is exact in the independent transverse chart: if (r−1)(o−1)>4, let all four transverse coshes tend to 1 from above. By continuity N+sqrt tends to (r+1)[4−(r−1)(o−1)]<0, so sufficiently close positive transverse coshes yield an actual positive generalized flat with this selected opposite pair. No necessity is claimed if an actual repeated owner forces selected and transverse slots to coincide. Furthermore, in the independent positive chart the selected-pair predicate is monotone increasing in either selected cosh: the raw test N+sqrt≤0 is decreasing affine in o at fixed r and transverse coordinates; interchange the two selected opposite endpoints to obtain the analogous monotonicity in r, using the actual generalized flat opposite-pair classification. It is monotone decreasing in each transverse cosh, because both N and sqrt(D1D2) increase strictly in every such coordinate. Thus on an independent closed six-slot box contained in (1,∞)^6 the exact no-flat condition is that each of the three opposite-pair worst corners (selected upper endpoints, four transverse lower endpoints) fails its selected test. For an actual repeated-owner box this remains a sufficient test, not necessarily necessary. This corollary is included only to clarify the sharp scope of the product cap and possible heterogeneous robust-box improvements.
