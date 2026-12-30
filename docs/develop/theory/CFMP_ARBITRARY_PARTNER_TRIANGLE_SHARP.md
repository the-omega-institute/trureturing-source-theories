# Sharp arbitrary-partner triangle angle floor and actual guard realization

## Scope and relation to prior work

This is a strict extension of same-partner triangle/star length caps (source-theories #1847, and previous guard closure note CFMP_GLOBAL_LENGTH_CAP_GUARD_ORDINARY.md (#1852)). It is distinct from the earlier heterogeneous marked-star thresholds #1561/#1566, which use triangle valence at least6 with high-valence star owners and a coupled phase certificate, and the global owner-cap lattice #1456, which assumes feasibility of exact upper-face barriers. Here no repeated complementary star label, fixed star valence, coupling graph, or known supersolution is demanded. The local threshold is sharp, and the actual 124-tetrahedron carrier below has high owners with only two same-partner triangle witnesses, but four arbitrary-partner witnesses. It extends those witness conditions, not a claim that every previously known realization criterion fails on this carrier.

Actual protected OriginalCosineDeterminantInterface dev blob5313a9497d36d1cd06d045384b201594656a0f55 supplies the raw cosine and generalized flat opposite-pair classification. Global existence and uniqueness under the finite actual topology/strict angle allocation hypotheses are Luo–Yang arXiv:1404.5365v2 Thm6.3 and Thm5.1 (https://arxiv.org/pdf/1404.5365). External prior: Feng–Lin–Wu arXiv:2612.24869 proves min valence7, while Feng–Lin arXiv:2610.25217 gives non-geometric min6 examples (current revised 175-tetrahedron counterexample). No general min6 claim.

## 1. Sharp local angle floor without repeating the star partner

In one actual tetrahedron suppose the three original edges of a chosen face triangle have a common cosh length x>1, and the other three star edge coshes a,b,c>1 are arbitrary (possibly equal or with repeated owners). By permuting triangle vertices, assume a≥b≥c. Define α_a,α_b,α_c as the actual generalized angles of the three triangle edges, each indexed by its opposite star edge. Then

**Theorem.** For every a,b,c>1, α_a+α_b+α_c>π/2 whenever x≥x0=(1+√17)/4. For EACH 1<x<x0 there exist genuine ordinary tetrahedra with a=b sufficiently large and c fixed>1 for which the sum is strictly less than π/2. Thus x0 is the exact universal threshold and strict inequality holds at the threshold.

If the tetrahedron is flat, its selected π opposite pair has exactly one edge of the chosen triangle, so the sum is π. No claim of individual ordinary angle behavior is needed for flat cells.

For an ordinary tetrahedron, direct substitution in the actual cosine formula, at the h edge opposite a, gives

  cos α_a = A_a / √D_a,
  A_a = x(b+c)−(x−1)a,
  D_a = (2x−1)(x²−1+b²+c²+2xbc),

and cyclic analogues. In fact the raw target numerator is (x+1)A_a and the original denominator factors are (x+1)²(2x−1) and x²−1+b²+c²+2xbc, so no change of cosine normalization. Exact expansion yields the common positive difference U=D_a−A_a²=D_b−A_b²=D_c−A_c², where

  U=(x−1)[(2x−1)(x+1)−(x−1)(a²+b²+c²)+2x(ab+ac+bc)].

Here U>0 for an ordinary cell and cot α_i=A_i/√U. Conversely, if U>0, all three triangle raw cosines are strictly between −1 and1. The actual positive generalized flat classification requires a selected triangle edge, so the cell is ordinary. This proves the sufficiency used in the sharpness direction; we don't infer ordinary merely from an arbitrary single cosine.

Let p=a−b≥0, q=b−c≥0, z=c>1. Write U=U0+(x−1)(2x−1)(x+1), with U0 homogeneous quadratic in star variables. Also S_A=A_a+A_b+A_c=(x+1)(a+b+c)>0. Exact trigonometric addition gives

  cos(α_a+α_b+α_c)
   = [A_a A_b A_c − U S_A] / √(D_a D_b D_c).

To prove the numerator negative, put Q=2x²−x−2, B=4x−5, C=2B(x+1)², J=(x+1)(8x²+2x−15). A literal cubic expansion is

  U0 S_A − A_a A_b A_c =
   (x−1)p³ + 2Q q³ + C z³
   + [Q+2(x−1)]p²q + 3Q pq² + B(x+1)p²z
   + C pz² + J q²z + J pqz + 2C qz².

The replay verifies it as a formal polynomial identity in four variables, not at sample points. At x≥x0, Q≥0, x0>5/4, B>0, and the factor of J is 4Q+6x−7>0. Every listed coefficient is nonnegative. Moreover the missing positive term (x−1)(2x−1)(x+1)S_A>0 (and C z³>0). Thus cos(total)<0. Since the total is positive, it is >π/2, including when greater than π. This is the asserted uniform strict floor.

For sharpness take any fixed x∈(1,x0), c=z>1 fixed, p=0 and q→+∞ (a=b=z+q). U is asymptotic to 2(x−1)q²>0. All three A_i>0 for sufficiently large q (A_a=A_b=q+(x+1)z and A_c=2xq+(x+1)z), so all triangle angles are acute; the U criterion guarantees the actual cell ordinary. The cubic U S_A − product has negative leading coefficient 2Q, hence is negative eventually. Thus cos(total)>0. As three acute angles give total in (0,3π/2), this means total<π/2. This produces genuine ordinary examples on every x below the threshold, not merely a generalized flat boundary. All statements are over actual positive lengths via arcosh.

The simpler pair bound also follows from
  U − A_a A_b = (x−1)(2x−1)(x+1) + (x−1)p² +(2x−3)q²
   +2(x−2)(x+1)z² +(2x−3)pq +(2x−3)(x+1)pz+2(2x−3)(x+1)qz.
Every coefficient nonnegative for x≥2, but the cubic proof is strictly stronger. A numerical conjecture that equal star coshes minimize total is false; our sharp threshold uses the two-long-star limit, not that conjecture.

## 2. Actual global unconditional-on-other-cells witness theorem

For finite actual closed orientable face-paired ideal pseudo-triangulations with unreversed stars, negative-Euler closed vertex links and strict fullturn angle allocation, partition owners into high and low. For each high require four DISTINCT actual tetrahedra with that owner on all three edges of some triangle. Nothing is assumed of the complementary star owners. Choose just one triangle per witness cell so no double-count. The local theorem proves cosh l_h<x0<13/10 for every positive generalized fullturn solution, independently of all other lengths: otherwise four cells each contribute >π/2, impossible.

If every owner is high, this immediately rules out every flat. More generally let each low have SIX distinct singleton guards (one literal low slot e, all five other slots any high). No restrictions on remaining cells, low multiplicities, or high co-incidences. If z=cosh l_e>3, a flat guard selects e because the other two opposite pairs are high-high. Indeed for any actual opposite r,o the raw test obeys N+sqrt(D1D2)>(r+1)[4−(r−1)(o−1)]; thus selected requires product>4 (previous exact product-cap proof). A flat guard contributes π. In an ordinary guard with the other five slots bounded by C=13/10, using N<(z+1)[2C²−(z−1)] and sqrt(D1D2)>(z+1)², angle is >π/2 if N<0 and otherwise

  cos α < (2C²−z+1)/(z+1) < (C²−1)/2 = 69/200 <1/2.

Thus each guard >π/3, six exceed2π. Every low cap≤3. All pairs globally have product≤4, no flat possible, variational existence plus ordinary rigidity give unique genuine fullturn realization. This is a general actual class; no requirement high and low sets are inequivalent by a group action.

An alternative four-singleton-guard version is valid if no actual opposite pair anywhere consists of two low slots: when z>2C²+1=219/50 every ordinary guard has N<0 and flat guards again contribute π. Four guards >π/2 exceed fullturn, giving low B≤219/50. High-high products<4 and high-low product (B−1)(C−1)=507/500<4, so no flat. This version allows up to three mutually adjacent low slots in each tetrahedron; retain actual min valence6 if desired as a separate hypothesis (four guards alone do not guarantee it).

## 3. Actual 124-tetrahedron branched voltage witness

Use the two exact open groups from CFMP_GLOBAL_LENGTH_CAP_GUARD_ORDINARY.md (#1852) §§4–5 (full literal rows, face permutations and sheet masks). The standalone actual replay includes these literal arrays, not an assumed high network. Form the 62-tetrahedron simple 3-cycle with edges in order (0,1),(1,2),(2,0), assigning singleton/mixed/singleton in that order. Its actual owner degrees are [78,130,128,6,12,12,6]. Number its actual face records starting at zero in the literal replay order (all group records concatenated first, then vertex pairings). There are 124 face records.

Form a two-sheet voltage face pairing with the target sheet shifted by +1 mod2 ONLY on records 18, 89, 10; all other records shift zero. The complete actual new quotient is reconstructed with edge and endpoint DSU, not guessed from old labels. Each source record and face permutation remains odd, every actual face paired exactly once. In first-appearance order of actual owner roots, the projection to old owner labels and actual degrees are

  orig = [0,1,0,3,1,2,4,5,6,3,4,5,6],
  deg  = [78,130,78,6,130,256,12,12,6,6,12,12,6].

The actual owner over old high2 has double degree, while five highs coexist, so this construction is not merely an unbranched two-fold topological cover and pullback of the earlier ordinary base (literal face map is branched at old high2). All actual owner ends form exactly two unreversed endpoint classes per owner, verified independently of the label quotient; all tetra corners form one connected vertex link, which is a closed orientable surface by the true link incidence. Euler=2·13−2·124=−222. There are 12 mixed cells with at least two distinct actual low labels. Minimum actual edge valence6.

For high owners in actual order [0,1,2,4,5] the counted (arbitrary-partner triangle witnesses, same-partner triangle witnesses) are respectively

  (4,2),(4,4),(4,2),(4,4),(8,4).

Literal selected witness triangles each use exactly three h slots and are checked against duplicate cell counting; for two high owners the preceding four-same-partner test fails. Every low has exactly six singleton guards. Strict angle allocation by equal share 2π/degree is verified at all 496 actual truncation corners by integer cross multiplication. Thus §2's new arbitrary-partner plus guard theorem gives genuine unique fullturn realization of this new actual carrier. No claim that it violates all historical sufficient criteria.

## 4. Exact independent-ready replays

- experiments/cfmp-arbitrary-partner-triangle-sharp/sharp-replay.js: formal sparse polynomial expansion of common U for each of 3 angles, the sharp cubic and pair quadratic (five identities); exact integer scaled rational controls 148,608 positive-x panels, 148,438 ordinary and 170 nonordinary/flat (U≤0), and 28 explicit ordinary rational counterexamples below the sharp algebraic root at x=101/100,...,128/100, a=b=10^6, c=101/100. All PASS. These controls illustrate but do not replace the analytic all-real proof.
- experiments/cfmp-arbitrary-partner-triangle-sharp/carrier-replay.js: standalone literal 62-cell base and all 124 lifted tetrahedra, actual owner roots/ends/cardinalities, one closed link, strict integer corner sums, new exact per-high witness and per-low guard counts, min6, 12 mixed cells; hosted V8 actual PASS.

All proof and replay are paper-level/exact computational evidence. No native analytic theorem, shared compiler, remote mutation, or unrestricted CFMP claim.
