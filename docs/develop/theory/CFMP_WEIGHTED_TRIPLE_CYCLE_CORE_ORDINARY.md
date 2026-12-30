# Weighted high witness core: triangle/star or high-only four-cycle, with exact literal no-triple carrier

## Scope and novelty

This adds an entirely different local geometry archetype to the coupled unrestricted triangle/star maximum theorem (CFMP_COUPLED_UNRESTRICTED_STAR_ORDINARY.md). High owners may now have no triangle OR star triple anywhere. All high witness types combine with explicit weights, and a monotone incidence-core algorithm identifies the unique largest candidate high set. Actual new 40-tetrahedron min-six carrier has zero triangle/star witness cells for BOTH highs, but two/six high-only four-cycle witnesses, singleton guards and overlapping lows. It extends those local criteria, not a claim every older theorem fails or unrestricted minimum-six CFMP. External Feng–Lin–Wu min7 and Feng–Lin min6 counterexample remain prior literature.

## 1. Exact four-cycle cosine and maximum bound

In literal physical order (01,02,03,23,13,12), suppose h has cosh x on the four edges of a quadrilateral cycle. Its complementary two opposite diagonals have coshes a,b>1, potentially distinct actual owner labels. Relabel so target r=x is 01, opposite 23 also x, diagonal 02=a, diagonal 13=b, other two transverse lengths 03 and12 both x. The actual positive generalized cosine interface yields
  N=x(a+1)(b+1),
  D1=(a+1)(2x²+a−1),
  D2=(b+1)(2x²+b−1).
Thus
  raw cos² α = x²(a+1)(b+1)/[(2x²+a−1)(2x²+b−1)], raw cosine positive.
Swapping endpoints of either diagonal preserves all six given coshes and is transitive on the four cycle edges, so all four have exactly this raw cosine.

Suppose h is maximal cosh X=x among high owners, and both complementary diagonal owners are high; then a,b≤x. Each factor (y+1)/(2x²+y−1) increases in y>1 because derivative numerator 2x²−2>0. Therefore raw cos α≤x/(2x−1). If x≥√3 then x/(2x−1)<1/√2: the squared comparison reduces to 2x²−4x+1>0, increasing for x>1 and at √3 equal 7−4√3>0 (49>48). Hence every generalized cycle angle>π/4, and the four cycle incidences contribute >π. This is an actual raw bound before clamp. A flat would either select an h pair (contradict N>0) or select both diagonals (all h angles zero, impossible under raw cosine<1); thus the same conclusion requires no assumed ordinary chart.

If x≥27/20 then x/(2x−1)≤27/34<√3/2 (4·27²<3·34²), hence each h angle>π/6 and the four incidences contribute >2π/3. These two exact bounds are used in different fullturn witness budgets. No one-partner repetition or triangle/star occurrence is required.

## 2. Weighted arbitrary high witness classes

The same actual topology, positive generalized existence from strict fullturn angle allocation, and ordinary uniqueness as the coupled theorem apply: Luo–Yang arXiv:1404.5365v2 Thm6.3 and Thm5.1; actual raw OriginalCosineDeterminantInterface blob5313a9497d36d1cd06d045384b201594656a0f55. Partition actual owners into H and L. For each high h one may choose one witness per distinct actual tetrahedron:
- Type T: any literal triangle OR star with h on its three edges, without ANY restrictions on complementary owners;
- Type C: any literal four-cycle with h on all its four edges, where the two complementary diagonal owners BOTH lie in H (they can coincide with one another or h).

Assign weights T=2,C=3 and require total weight≥6 for each high; each low has at least six actual singleton guards (exactly one low slot e, all other five high). Then unique genuine ordinary fullturn geometry exists. This includes 3 triples, 2 cycles, or 2 triples+1 cycle. Do not count two overlapping witness shapes in the same cell for one owner.

Indeed take maximal high cosh X≥√3 and maximal low Z (if any). In the coupled theorem, whenever Z≤2X²−3 (or absent), every chosen arbitrary triangle/star witness contributes >2π/3 at this maximal high. Every chosen high-only cycle contributes >π by §1 unconditionally, even if Z is large. Thus under Z≤2X²−3 or absence of lows the actual contributions exceed π/3 times weight≥2π, contradiction. Hence Z>2X²−3 and lows exist, exactly the premise from which the entire coupled proof derives contradiction via six singleton guards (flat avoiding low impossible by N>0, crude guard bound excludes X≥√5, then exact transverse monotonic bound excludes √3≤X<√5). Therefore highs<√3; low coshes≤3 by previous guard bound. Every actual opposite pair product≤4, no flat. Ordinary existence and uniqueness follow. Unchosen cells not constrained.

Alternative weights T=3,C=4, total≥12 per high, with five low singleton guards. At high X≥27/20 and Z≤5X²−6 (or absent), every triangle/star witness gives >π/2 and every cycle gives >2π/3. Again weighted sum exceeds π/6 times12=2π. Thus Z>5X²−6 and the preceding coupled four-plus-five contradiction proceeds unchanged. All high coshes<27/20, low≤3, all ordinary. This includes three cycles, four triples and heterogeneous mixes. Minimum degree6 may be a separate assumption if guard number5 alone is insufficient.

## 3. Exact greatest-high-set criterion for either weighted class

Unlike triangle/star eligibility, high-only cycle eligibility depends on chosen H. This does not require searching all partitions. For an owner h in a candidate set H, assign each actual cell the maximum of zero, the weight of a literal h triangle/star if present, and the weight of a literal h four-cycle if present AND both its complementary owners in H. Sum over all distinct actual cells. Denote the result W_h(H). It is monotone under enlarging H: triple options independent of H, cycle options only gain eligibility. Start with all owners, repeatedly delete any h in current H with W_h(H)<required weight. One may delete simultaneously or sequentially. The finite decreasing process terminates at H*, a stable set. Every H0 satisfying its high weight inequalities is contained in every current set by induction: if it were first losing some h∈H0, monotonicity would give W_h(current)≥W_h(H0)≥threshold. Thus H* contains every weight-feasible high set and is itself weight-feasible. It is the unique greatest such set, independent of deletion order.

For any remaining low owner e define G_e(H) to be number of actual cells with exactly one slot whose owner is not in H, that slot owned by e. If H0⊂H*, each still-low e∉H* retains every old singleton guard, since all five old high slots remain high. Thus G_e(H*)≥G_e(H0). Consequently **there exists any partition satisfying our complete sufficient witness+guard conditions iff the greatest set H* passes the guard threshold for its complement**. This is an exact finite decision of this sufficient class, not a necessary criterion for actual ordinary existence. It uses only literal occurrence cells, owner membership and fixed local shapes. The monotone algorithm can maintain per-cell witnesses with counters and delete/invalidate through owner-to-cell lists; no order or length assignments enumerated. Direct simple repeated scan termination bound is number of owners+1.

## 4. Actual no-triple high seeding: 40 tetrahedra without added graft cells

Use the earlier two original literal primitive seeds (singleton mask32 and mixed mask609) from CFMP_GLOBAL_LENGTH_CAP_GUARD_ORDINARY.md §4. The standalone replay includes complete literal 5-cell rows and 10 face records for both. Here KEEP their original face pairings on 2 and 6 sheets respectively, without any mono port graft insertion. The closed groups comprise 10 and30 tetrahedra. Identify singleton group's highs A,B and private low2; for mixed group interchange nominal high labels A and B globally, use two fresh actual lows3,4 (actual low roots split as previously verified).

Number tetrahedra of first group 0..9, second 10..39, and list each group's original face records by sheet and base record order. The two groups are now joined by replacing only their two common scaffold pairings (records1,2 in sheet0). The four new literal face pairs [source tetra, source opposite face, target tetra, target opposite face, vertex map] are

  [0,0,11,3,[3,0,1,2]]
  [11,2,0,1,[3,0,1,2]]
  [1,2,10,1,[3,0,1,2]]
  [10,0,1,3,[3,0,1,2]].

Each new map odd and label preserving. The replay derives the actual closed quotient from all 80 literal face pairs and edge/end/corner DSU, not nominal labels alone. Exactly five owner roots, exactly two distinct unreversed endpoint classes per owner, one connected closed orientable vertex link, Euler 10−80=−70. Actual degrees [104,106,6,12,12], so min6. Every actual owner has positive equal-share target angles and strict corner sums by integer cross multiplication at all160 corners. There are six cells with two distinct actual low labels.

Actual high-only cycle witness counts are EXACTLY 2 and6, respectively. BOTH high owners have ZERO triangle OR star cells anywhere, not just in high-only cells (literal vertex tests over all cells). Each low has exactly six singleton guards. Therefore new weighted first criterion holds and old triangle/star-only high-seed tests fail for both. The exact greatest-core replay on this literal carrier gives:
- weights2,3 threshold6/guards6: remove [2,3,4], H*=[0,1]. Exhaustive 32 partitions independently find only mask3 valid.
- weights3,4 threshold12/guards5: remove [0,2,3,4], then [1], H*=empty, no valid partitions (also all32 checked). This shows the two sufficient conditions are not identical even on actual topology; no nongeometry is inferred from the second failure, since the first proves ordinary.

The standalone exact replay replay.js covers literal topology, strict allocation, all witness counts, and exact weighted greatest core with exhaustive small partition comparison, hosted actual PASS. This gives a new actual min-six example with no high triple witnesses at all and overlapping distinct lows, rather than an artificial local row list. The theorem is analytic/written; no native analytic proof or unrestricted CFMP.
