# Opposite-low universal ordinary geometry at high minimum 12 via capped coupled tails

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent complete mathematical proof and exact replay PASS. Companion [experiments PR #4170](https://github.com/the-omega-institute/trureturing-experiments/pull/4170), commit `a67a89129ceeb526535794db83b9db597d45968e`, verifies exact high12 coupled potential/turn inequalities and the genuine 30-cell heterogeneous carrier, certifiably outside #1569's earlier high13 criterion. Protected trureturing dev `0e6132dcdd295783e3d47d3d158780bb491378d4`, source-theories dev `25a7d43026bb50b3e447970e0ee3adb8da1a99f3` checked at deposit. Stronger uniform sufficient opposite-low full-turn class, not unrestricted min6 or an analytic Lean claim.

## 1. Stronger actual sufficient class

Protected source #1569 CFMP_OppositeLow13.md (blob85907d5412d043c64eb154bd5dc7486b38fe48c9, independently audited) established universal ordinary full-turn geometry for arbitrary low designation with degree at least6, pairwise opposite physical low occurrence slots in each actual tetrahedron (variable 0/1/2), and all other high owner degrees at least13. The older #1444 cap theorem imposes thresholds10/11/21 depending adjacent degree-six count, and is incomparable to a uniform criterion. The new result **lowers the uniform high threshold13 to12** using weighted coupled continuation and a differently optimized exact nonlinear turn bound. No additional incidence restriction or regularity is imposed. The genuine raw 30-cell carrier below has high-owner minimum12 and necessarily fails the threshold13 criterion, even if one tries another low designation. This is a strict gain in the class of geometric triangulations proved, not a second proof of the same result or just an optimization of a numerical guess.

Use protected actual ActualCornerTransport.lean blob14d2b01d4f8737e8598b801f53dfcc444a1c25a8, #1528 minimum-six actual layer topology and signed real turn, #1538 actual private face-phase state, #1553 exact weighted face collision majorant/capped tail, and #1566 full conic coupled continuation and tailored first-prefix argument. Primary Feng–Lin–Wu arXiv:2612.24869v1 Lemma6.2, Prop7.1/Lemma7.2 and actual min-six extension #1528 provide the geometric displacement and signed straightening. Their general min7 theorem and the Feng–Lin v3 min6 counterexamples are credited.

**Theorem.** Every genuine compact truncated tetrahedral face pairing with closed connected negative-Euler-characteristic vertex links, unreversed circular owner-edge circuits, a designation of actual low owner degrees at least6 and high owner degrees at least12, and pairwise opposite low physical occurrence slots in each tetra (zero, one or two) has a unique ordinary full-turn hyperideal metric. The real local turns satisfy |Ω|<3 on high owner rings and |Ω|<157/50<π on low owner rings. The proof is exact and uniform over actual repeated owner labels, heterogeneous degrees, and variable low-slot counts, with no normalized target, global symmetry or common quartet assumption. It does not assert unrestricted min6, threshold11, historical priority or entire analytic Lean formalization.

## 2. Actual coupled interval potential with high minimum12

A face has at most one low physical edge, because the low occurrence slots in each tetra are pairwise opposite. Hence at a low selected edge the other two edge slots of either incident face are high. At a high selected edge the other two face slots are either both high or one high and one low. This holds on every actual paired face since owner types are assigned to quotient owners.

Take compatible face-edge weights η_H=1/100 and η_L=1, dependent only on the actual owner designation. Use four rational potentials for current-two and current-three intervals of each owner type:

    H2=257/1000, H3=3/10,
    L2=533/1000, L3=82/100.

High current-two and high current-three states: ignore apices, split uniformly among all private choices (respectively d−5≥7 and d−6≥6). The cost per such route is at most 1+H2+L2, since H2≤L2 and each actual involved face contains at most one low slot.

Low current-two: choose one private interior position (always available for degree≥6). Its two child current-two states are high, route weight 1+2H2. Also allow both apex positions. Each of their old boundary triangles contains the selected low edge, so its other two old edges are both high. In the attached tetrahedron the two child edges from the new apex to the endpoints of that low edge are adjacent to it, hence both must be high. The exact weighted face diagonal of #1553 therefore gives the identical coefficient

    a = 1+2 ε+2(1+ε)H3,   ε=1/100.

The two ratios η_high/η_low equal ε. Normalize probabilities by the inverse weights of these three choices, giving cost 1/[1/(1+2H2)+2/a]. Both apex probabilities are equal and less than1/2. This also covers degree>6: unused interior choices carry zero. Low current-three: choose both actual apices with probability1/2 each, ignoring any private choices. Their weighted cost is a/2 and both child types high current-three.

The exact four rational strict inequalities are

    H2 > (1+H2+L2)/7,
    H3 > (1+H2+L2)/6,
    L2 > [1/(1+2H2)+2/a]^(-1),
    L3 > a/2.

The minimum absolute slack equals 9/7000 (checked by exact Fraction arithmetic). Thus #1553's exact weighted collision identity provides a strict positive compatible capped supersolution for every actual current-two/current-three state. It bounds future aggregate vertex square throughput by the weighted squared edge mass potential P, even when radial/ angular routes share an apex or child edge. With radial maximum old edge mass M≤1/2 all future radial edge masses stay ≤M and every future radial new vertex has mass≤3M/2. This is the half-cap invariant; unlike private routes it does not assume independent descendants.

When a terminal layer has radial maximum edge mass M, choose radial area fraction λ∈(0,1) with 3M/λ<1. Exact mixed conjugate splitting on every later shared vertex gives

    G(2r,2a_v) ≤ λ H_ent(2r/λ)+(1−λ)K(2a_v/(1−λ))
                ≤ C_R r²+C_A a_v²,
    C_R=2 κ(3M/λ)/λ,    C_A=2/(1−λ),

with H_ent,K and κ as in #1544/#1553. Thus total tail bound is C_R P_R+C_A P_A for the two aggregate terminal potentials; angular scaled masses include q. We use tailored **first private layer** choices for each sector and this capped weighted policy thereafter. All first-layer routes are private (not apex) so their chosen new vertices and child edges are distinct; overlaps may occur in the subsequent tail and are accounted by the exact mixed conjugate/weighted collision bound.

## 3. Uniform strict turns

Fix a lifted central edge AB and its actual sector's opposite CD, with angular scaled root mass q. Start radial A-z and B-z spokes at ring positions z with the specified common probability m_z. All such root spokes are current-two; CD current-one. Use #1528 actual expanding spheres and FLW Lemma6.2 (arbitrary splitting, shared vertices with square-summable mass). At first layer angular and radial new sets are disjoint by private splitting of distinct old spokes; subsequent overlaps are bounded by the tail in §2 with per-disk area deducted once. The old shared angular endpoints C,D are explicitly treated with G when given radial mass. These facts are actual physical route incidence, not an assumed independent graph model.

### 3.1 Low central owner

Every paired ring face containing this low edge has two high child states, and both spokes at every radial ring position are high. Give each of the two angular endpoints mass m0=2/25, and distribute remaining21/25 uniformly among N=d−2≥4 others. Every mass is at most w=21/100 and the sum of squared ring masses ≤S=2m0²+4w². First split each of the two high spokes at each position uniformly over all private choices, at least7. Each new private vertex's two child current-two potentials sum at most H2+L2. Thus first radial new vertex square sum R1≤2 S/7, terminal potential P_R≤(H2+L2)·2 S/7, and each first radial vertex and terminal edge mass ≤M=w/7=3/100. The first new radial entropy contribution is at most2κ(2M)R1. For subsequent coupled tail choose λ=9/20, so 3M/λ=1/5<1 and the two coefficients C_R,C_A of §2 are valid.

If CD is low, choose any two private positions of its current-one edge (d_CD−4≥2), splitting equally. Every child is high current-two. The two first angular new vertices each carry q/2, so their exact K contribution is **2K(q)**, not its larger generic quadratic majorant. The terminal angular potential is P_A=q² H2 (each of two vertices gives two child edges of potential H2 and mass q/2). If CD is high, uniform first split among at least8 private positions; first angular squared cost ≤q²/8 and terminal potential ≤q²(H2+L2)/8. Therefore either case's first-angular-plus-tail contribution is bounded by

    A_q = max(2 K_upper(q)+C_A q² H2,
                         (2+C_A(H2+L2)) q²/8).

Use q=51/100. At the two old angular endpoints combine radial x=2m0=4/25 and angular q; split old disk area with angular share θ=73/100, obtaining

    G(4/25,q) ≤ (27/100)H_ent(16/27)+(73/100) K(51/73).

Other N old radial vertices contribute at most4H_ent(21/50) by convexity and H_ent(0)=0, since N≥4. Thus

    q |Ω| ≤ A_q +2κ(2M)R1 + C_R P_R
             +2[(27/100)H_upper(16/27)+(73/100)K_upper(51/73)]
             +4H_upper(21/50).

H_upper uses 40 positive entropy terms and explicit tail x^82/(82·81·(1−x²)); K_upper uses 40-term alternating atan upper with reductions and exact π enclosure, plus 60 positive log lower terms, as in #1561/#1569. The exact replay asserts the displayed upper divided by q is <157/50<π, no numerical approximation or angle solving. This succeeds at high minimum12 uniform over all low degrees and possible opposite type.

### 3.2 High central owner

Give zero mass to angular endpoints C,D and uniform m=1/(d−2)≤1/10 at every other ring position. At a paired ring position, the two radial spokes are either one low and one high, or two high. First high spokes split uniformly privately among at least7 positions with terminal child sum≤H2+L2; first low spokes choose one private vertex, whose two child states are high. Thus for a high-low pair its per-position vertex square cost is at most m²(1+1/7), and terminal potential at most m²[2H2+(H2+L2)/7]. For a high-high pair the corresponding costs ≤2m²/7 and 2m²(H2+L2)/7, both bounded by the high-low expressions because (H2+L2)/7≤2H2 (easy exact rational check). This handles variable low occurrence counts; one cannot simply assume every high ring face contains a low slot. Summing over d−2 nonendpoint positions gives

    R1 ≤ m(1+1/7),
    P_R ≤ m[2H2+(H2+L2)/7].

All first radial vertex and terminal edge masses ≤m≤1/10. Choose tail λ=11/20, so 3M/λ≤6/11<1 with M=1/10; let C_R,C_A as §2 with this upper M. Initial old and first new radial entropy costs ≤2κ(1/5)(m+R1). Thus full radial penalty

    B = 2κ(1/5)[1/10+(1/10)(1+1/7)]
          + C_R (1/10)[2H2+(H2+L2)/7].

Angular opposite CD may be low or high. For low use two private positions as above, with quadratic K≤y²/2 at first layer, resulting coefficient q²(1+C_A H2). For high use at least8 private positions, coefficient q²(2+C_A(H2+L2))/8. Put C_ang equal to the maximum of these coefficients after factoring q². The two original angular endpoints carry no radial mass and each G(0,q)=K(q)≤q²/2. Thus

    q |Ω|≤(1+C_ang)q²+B.

Optimizing q>0 yields |Ω|²≤4(1+C_ang)B<9 by exact rational replay. This is uniform even if neither or exactly one low slot occurs in a particular tetrahedron.

Both cases imply all actual local real turns |Ω|<π. By #1528 minimum-six real winding, each actual edge ring's real directed turns sum to 2π; signed truncation-foot straightening as FLW Prop7.1/Lemma7.2 rules out reversed or collinear triangles and yields genuine positive ordinary shapes, actual face gluing, exact full-turn and unique ordinary metric by convex rigidity. The orientation double cover and invariant descent handle nonorientable genuine carriers. No stronger min6 claim is made.

## 4. Genuine new literal 30-cell carrier below high13

Use fifteen plus/minus tetrahedra, plus i face f pairs to minus p_f(i) via the identity on the physical three vertex labels, inverse on the reverse, with opposite cell orientations. The raw four permutations are

    p0=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]
    p1=[11,9,7,8,3,10,0,13,4,14,12,6,5,2,1]
    p2=[12,0,1,10,8,4,13,14,6,2,9,5,3,7,11]
    p3=[6,5,12,7,13,9,14,8,1,4,2,3,0,11,10]

Physical edge order (01,02,03,23,13,12). The marked low slots are exactly 0 and3 (opposite physical edges) throughout. Actual quotient owners of first occurrence have degree array

    [6,16,18,6,14,12,6,14,6,18,6,6,12,6,6,16,6,6].

Low owners [0,3,6,8,10,11,13,14,16,17] are all degree6. Eight high owners [1,2,4,5,7,9,12,15] have heterogeneous degrees12,14,16,18 (two degree12). Thus the previous high≥13 theorem #1569 cannot cover under **any** low designation: every degree6 owner already has to be low, and every tetra has two such opposite low occurrences; declaring either degree12 owner low, as required to meet high13, creates a third low occurrence in its tetra or adjacent pair, violating pairwise-opposite. The high owners are not a common quartet and high degree is not type-regular, so prior common-quartet and orbit-normalized target proofs do not apply. Previous #1444 fails since all high slots adjacent to two low at degree<21. Both uniform #1528 candidate continuation tests fail for every H: all low degree6 must be absent and every high ring face then has a low child, causing zero good count among high candidates. This is checked directly from actual ring transport.

The connected dual, all actual circular edge returns fixing physical ordered endpoints, orientation and four connected vertex links are verified from raw maps. Each link has (V,E,F)=(9,45,30) and genus4, and the actual face pairing gives a genuine compact truncated manifold. The independent replay reconstructs all 180 local slots and exact private choice count/face child types. The universal Theorem gives a genuinely new ordinary full-turn geometric carrier below the previous high13 class. No claim of excluding every other sufficient method, nor unrestricted min6, is made.



## 追加锚（本行以下为增补区）
