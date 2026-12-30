# Exact finite sheet-action classification and three infinite ordinary min-six topology families

## Scope and sources

This consolidates the all-n universal-high, cyclic nonuniversal-high, and nonabelian finite-sheet extensions of the actual weighted opposite-core 40-cell carrier (CFMP_WEIGHTED_OPPOSITE_CORE_ORDINARY.md). The new theorem exactly classifies all transitive finite sheet actions of its three marked face records for which both high edge circuits have identity monodromy and one low edge circuit has sheet-transitive monodromy. It derives a Baumslag–Solitar relation from actual edge-circuit words, gives a CRT classification including isomorphism classes and labeled counts, and proves these actions yield actual ordinary min-six carriers with no universal high by literal segment witnesses. No claim of worldwide novelty, no claim to present a whole manifold fundamental group, and no unrestricted CFMP. The earlier weighted angle and explicit nonuniform cone-target theorems supply the geometry (including 0<τ_e≤2π+1/500 with strict allocation). This is a group-action/topology attachment, not a new native analytic proof.

The exact same-label 40-tetrahedron closed base has owner degree array [116,94,6,12,12], five actual roots, one closed orientable link χ−70, unreversed actual endpoints and strict allocation. It was constructed from original closed singleton10 + mixed30 seed groups, cross-swapping targets of actual base scaffold records0 and2 in sheet0, no added graft cells. Standalone replays contain literal rows and face maps. Its two highs A,B have respectively high-cycle counts8,0, high-only opposite witnesses16,16 and zero triangle/star witnesses anywhere. Every low has six singleton guards, and six cells contain distinct low labels. Earlier weighted triangle/cycle core empties, new opposite core passes.

## 1. Universal-high cyclic family (all n≥1)

Number the 80 literal base face records by the replay order, each directed source-to-target. Follow each actual directed high owner edge circuit and count signed crossings through records1,2. Exact counts h=A: (+2,−1), h=B: (−1,+2). Both records are high-only faces, all three low circuits have zero shifted crossings. Assign target sheet +1 modulo n on just these two records, every other record identity, for any positive integer n.

Each high circuit has monodromy +1 and merges n sheets into one unreversed actual owner of degree116n or94n. Each low circuit has monodromy0 and splits into n unreversed owners of degrees6/12/12. All literal faces still paired once by odd maps, every actual owner has exactly two ordered endpoint roots with no reversal. Corner link connectivity follows without finite-sample inference: a high owner endpoint path around its full base circuit returns to the same base corner with shifted sheet+1, joining all anchor sheets. Every other base corner connects to anchor by a base corner adjacency path; lifting it connects its sheet into the joined anchor set. Thus one genuine connected closed orientable vertex link with Euler 2(2+3n)−80n=4−74n. Minimum valence6, T40n.

All high labels merge, so exact high-only cycle counts8n/0 and opposite16n/16n, no triangle/star. Each split low six distinct singleton guards, 6n cells with two distinct low labels. Strict equal-share corner allocation (at most two low slots per corner, high degree≥94) and both weighted opposite-core criteria apply. For n>1 high valence changes, so projection branched, not unbranched geometric pullback. The independent target box remains strict by quantitative guard theorem. Exact standalone universal-cyclic-replay.js PASS n1..10/2200 cells supports this all-n proof.

## 2. Three-record action and exact words

For general finite sheet set S, instead assign permutations α,β,γ to directed records1,2,28, respectively; all other records identity. Traverse inverse faces by inverse permutations. The literal actual owner circuit words, retaining order (applied left-to-right in traversal), are

  A: α, α, γ⁻¹, β⁻¹;
  B: α⁻¹, β, γ⁻¹, β;
  old low2 and3: empty;
  old low4: γ.

These are exact actual words from the signed edge adjacency replay, not inferred from orbit-level labels. Both high monodromies identity exactly when, with standard right-to-left function composition,
  α²=γβ,   α=βγ⁻¹β.
Write α=βt. Eliminating γ gives αβ⁻¹α²=β², then βt²βt=β², hence t²βt=β or
  β t β⁻¹=t⁻².
Conversely if this relation holds and γ=βt⁻¹, α=βt, the two equalities follow by direct composition. Equivalently γtγ⁻¹=t⁻² and β=γt, α=γt². This is precisely the Baumslag–Solitar relation BS(1,−2), derived in this finite marked-edge action problem. No assertion these words present the entire base fundamental group.

We classify all such finite actions in which γ is a full n-cycle (equivalently transitive as a single permutation). These are exactly the chosen high-identity/low4-transitive regime, not every possible branched face voltage.

## 3. Exact classification of finite transitive actions

Let t have order m. Since t is conjugate to t⁻², m=m/gcd(m,2), so m odd. The permutation γ sends every t-orbit to another t-orbit, and is transitive on the whole sheet set; therefore all t-orbits have the same size, necessarily m (the common orbit length is the order). Their number r satisfies n=rm, and γ permutes the r orbits in a single cycle. Choose anchor v0. Every sheet has unique coordinate
  (i,j) ↔ t^j γ^i v0, 0≤i<r, j∈Z/m.
Because γ^r v0 belongs to the anchor t-orbit, write γ^r v0=t^c v0 with unique c∈Z/m. The relation gives the canonical action
  t(i,j)=(i,j+1);
  γ(i,j)=(i+1,−2j) for i<r−1;
  γ(r−1,j)=(0,−2j+c).
Thus return γ^r on anchor orbit is affine f(j)=a j+c, a=(−2)^r modulo m. Since γ is an n-cycle, γ^r is a full m-cycle on that orbit. Conversely any such full affine return gives a full γ cycle on all rm sheets, relation γtγ⁻¹=t⁻² holds by inspection, and β=γt, α=γt² construct an admissible action.

### Full-period affine criterion (odd m; exact CRT proof)

For m=1 the unique action is valid. For odd m>1, since a is a unit, f is a permutation. It is a full m-cycle iff
  gcd(c,m)=1 and  a≡1 mod p  for EVERY prime p dividing m.
Necessity: reduction of a transitive affine orbit modulo p is transitive. If a≠1 mod p, the affine map has a fixed point and cannot be transitive on p>1 elements; if a≡1, translation c modulo p must be nonzero.

For sufficiency, fix p^e|m. The orbit of0 under f has j-th value c(1+a+...+a^{j−1}). If a=1 as integer, the sum is j. Otherwise for odd p and p|(a−1), the valuation identity v_p(a^j−1)=v_p(a−1)+v_p(j) follows elementarily: for j prime to p, write a=1+p^v b with p∤b and binomial expansion, first term j p^v b has valuation v and higher terms larger; for multiplying exponent by p, expand any y=1+p^v b to y^p−1, first term p^{v+1}b, intermediate binomial coefficients divisible by p, and final term valuation vp≥v+2 for odd p, so valuation exactly v+1. Induct on v_p(j). Therefore v_p of the geometric sum equals v_p(j), even if a negative integer. Since c unit, f^j(0) is zero modulo p^e iff p^e|j. CRT over the distinct prime powers gives return modulo m iff m|j, hence orbit length m and transitivity. No external linear congruential theorem is assumed.

This yields exact allowed sizes and actions: choose r,m positive with m odd and every prime p|m dividing (−2)^r−1; choose c unit mod m and use canonical formula. Every solution in the stated regime arises this way.

### Isomorphism classes and labeled counts

Keep RECORDS named, and identify actions only by simultaneous sheet relabeling intertwining t,γ (equivalently α,β,γ). For fixed r,m, changing anchor to v'_0=t^d γ^i v0 gives
  c' ≡ (−2)^i c + (a−1)d mod m,
as follows from γ^r t^d=t^{a d} γ^r and γ^i t^c=t^{(−2)^i c}γ^i. Conversely if this congruence holds, the map between canonical coordinate sets taking old anchor to that new anchor intertwines t,γ including wrap; so this is the complete equivalence relation. Let g=gcd(a−1,m) positive. Additive shifts (a−1)d fill precisely the kernel of reduction mod g. Since every prime dividing m divides a−1, g and m have the same prime support when m>1, so admissible units mod m project onto exactly all units mod g. Multiplication by −2 has order dividing r mod g because a≡1 mod g. Hence classes are precisely
  (Z/gZ)^× / ⟨−2⟩,
and their number is φ(g)/ord_g(−2). For g=1 use φ(1)=ord_1(−2)=1.

If γ is fixed in advance as the standard n-cycle, its centralizer among sheet permutations is exactly its n powers (a commuting map is determined by image of one sheet). Within such powers, γ^k commutes with t iff t^{(−2)^k}=t, i.e. iff ord_m(−2)|k. Thus each simultaneous-isomorphism class contributes exactly ord_m(−2) distinct labeled t permutations with that fixed γ. The total count for fixed r,m is φ(g) ord_m(−2)/ord_g(−2). This is an integer orbit count, not a floating estimate. Named α,β determined by t and fixed γ.

Noncommutation occurs iff m does not divide 3: γtγ⁻¹=t⁻² equals t iff t³=id; equivalently α,β commute (cancel their products α=γt²,β=γt). Thus m=1,3 give commuting actions; larger allowed m give genuine noncommuting actions. Every n permits m=1, the cyclic special case; noncommuting actions first appear at n=9 (also follows directly from allowed divisor test).

## 4. All-action actual topological and geometric conclusion

For any classified action, lift every base face record on all n sheets using its assigned permutation or identity. Both high circuits have identity return, as do lows2 and3; thus each splits into n actual owner circuits of its original degree. Low4 has full γ return and merges all sheets into one owner of degree12n. All circuits preserve ordered ends, because actual base returns did and composed face maps are unchanged on local vertices. Every old label remains distinct from all different old labels. Therefore 2n distinct highs of individual degrees116 or94, n low2 of degree6, n low3 of degree12, one low4 degree12n: total4n+1 actual owners. Corner connectivity uses the low4 endpoint path whose full return is γ: joins all n anchor sheets; base corner connectivity then joins every lifted corner. All face maps odd and paired exactly once, links genuine closed orientable, single link χ=2(4n+1)−80n=2−72n<0. Minimum actual degree6. Projection branched at low4 for n>1, not assumed geometric pullback.

Witness identities require more than abelian winding: along either high circuit the four marked crossings divide actual literal occurrences into four segments numbered0,1,2,3,0 in its traversal word. Within each segment all passages are identity permutations; initial and final segment0 match because whole high word identity. The transport from anchor sheet to any occurrence of a fixed segment is the SAME permutation (not just same winding). Therefore in a base cell two literal slots of the same projected high with equal segment index have the same actual lifted owner in every admissible action. Every such retained cell contributes once to each lifted high owner across different sheets, because each segment transport is a bijection.

Exact base segment census verifies DISTINCT high-only witness cells retained:
  high A:2 cycles,14 opposite pairs;
  high B:0 cycles,13 opposite pairs.
No higher triple can appear under splitting if absent in projection. Every retained cycle has complementary owners high though they may differ as lifts. Prior triangle/cycle-only core empty: all lows and B lifts have no triple/cycle; deleting B disables every A cycle because both diagonal owners project to B. New opposite weights easily exceed required threshold for every high. Base cell5 retains the A four-cycle and B opposite pair within exact common segments, so each lifted such cell has precisely one actual A and one actual B, with their respective owner indices running all n sheets bijectively. Thus for n≥2 every high absent from at least one cell, no universal high. This works even in nonabelian actions.

Each base low singleton guard slot belongs to its own actual lifted low. For two split low families, six distinct cells per actual lift; low4 merged receives6n. All other slots high because projected label preserved. 6n mixed cells have two distinct low labels in projection, remain distinct. Actual equal-share strict allocation at all corners because all highs≥94, lows≥6 and at most two low slots per corner; normalized sum≤(2+1/(500π))(2/6+1/94)<1 for independent cone targets in the explicit box. Thus weighted opposite-core theorem gives unique genuine ordinary min-six geometry for fullturn and the full independent 0<τ≤2π+1/500 target box. T40n, χ2−72n, no universal high n≥2, exact structural infinite result for all classified actions.

## 5. Cyclic nonuniversal and genuine noncommuting examples

The special m=1, r=n has t=id, α=β=γ a full cycle. This is exactly the earlier all-n nonuniversal shift1,2,28 construction: high monodromy zero, low4 winding one. Previous integer-height proof (equal heights only) and exact replay remain correct, but segment proof above supersedes it and works for arbitrary permutation actions. Exact nonuniversal-cyclic-replay.js PASS n2..10/2160 cells, including n2 extra mod2 coincidences not needed here.

For k≥1, choose n=3^k, t(s)=s+1, β(s)=−2s, α=βt, γ=βt⁻¹, on Z/(3^k). Thus α=−2s−2, β=−2s, γ=−2s+2. Relation holds directly, γ full cycle by the full-period criterion (m=n,r=1,a=−2,c=2). The high words act identically even as rational affine maps (inverse2 well-defined mod3^k). For k≥2, αβ(0)=−2 and βα(0)=4 differ mod n. Moreover deleting base face records1,2,28 leaves its dual graph connected, checked directly in exact replay. Based loops along identity-marked graph to either endpoint of each shifted edge, then crossing and returning by identities, have monodromies α,β,γ. A sheet gauge change at base vertices conjugates the based monodromy image, so for k≥2 these lifts are NOT gauge-equivalent over the fixed base to an abelian cyclic translation voltage lift. This does not claim nonisomorphism to every unrelated triangulation without projection.

General canonical examples also occur at r=4,m=5,n=20 (a=16≡1 mod5), r=6,m=7,n=42, r=5,m=11,n=55, r=2,m=9,n=18. These are far broader than powers3 and all noncommuting. For r4,m5 the actual carrier has800 tetrahedra,81 owners,40 high labels none universal, χ−1438, mixed120, min6. The two choices c=1 and2 are both valid representatives (equivalent sheet actions for r4,m5 according to g=5,φ(g)/ord=1). For r2,m9, g=3, classes c=1,2 are genuinely distinct as named sheet actions by the exact classification.

## 6. Exact replay ledger, all independently reproducible

- [actual opposite core replay](https://github.com/the-omega-institute/trureturing-experiments/tree/main/experiments/cfmp-weighted-opposite-core): original actual base 40 cells and core/partition checks.
- universal-cyclic-replay.js: exact signed two-record winding and universal-high n1..10, 2200 cells.
- nonuniversal-cyclic-replay.js: exact integer heights, three-record winds, nonuniversal cyclic n2..10, 2160 cells.
- nonabelian-replay.js: exact actual marked words, segment equality, unshifted graph, four power3 actions k1..4, 4800 cells. k4 n81 actual3240 tetrahedra/325 owners/162 highs/χ−5830/mixed486.
- classification-replay.js: fixed γ standard full cycle, exact exhaustive ALL permutations t for each n1..9; compare actual relation and canonical classes under cyclic relabeling against formula. ACTUAL PASS 409113 permutations,21 admissible labeled t actions,17 classes. At n9 actual9 labeled/5 classes (m1:1/1, m3:2/2, m9:6/2), exactly predicted. This is finite control of algebraic theorem, not a replacement for CRT proof.
- composite-topology-replay.js: actual base, segment floors and six canonical composite actions (r,m,c)=(4,5,1),(4,5,2),(6,7,1),(5,11,1),(2,9,1),(2,9,2). ACTUAL PASS six carriers/6920 tetrahedra, all noncommuting and nonuniversal, min6, all high opposite-only witness floors14/13, strict actual corners, exact owner counts. r6,m7 actual1680 cells/169 owners/84 highs/χ−3022/mixed252; r5,m11 actual2200 cells/221 owners/110 highs/χ−3958/mixed330. Full face/edge/endpoint/corner and monodromy checks.

All all-n statements justified by literal circuit words, return relation, transitive anchor and segment-transport equality proofs. Replays actual finite exact integer controls. No native analytic theorem or claim of classifying all ideal triangulations.
