# Exact conic coupled-policy feasibility and heterogeneous marked-star full-turn at star degree 17

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent complete mathematical and exact replay PASS. Companion [experiments PR #4166](https://github.com/the-omega-institute/trureturing-experiments/pull/4166), commit `622b27a996546f2d7ef756998e6a1c9c0eca5137`, checks exact conic special cases, face PSD and strict reciprocal witness, all turn bounds and the raw 18/36-cell heterogeneous carriers. Protected trureturing dev `5130fb82b4e811b691d3c04b9c68671f41fc4f39`, source-theories dev `0707c1400fc4b450ac03373906f9d571d5fdb62a` checked at deposit. Exact capped-compatible diagonal conic feasibility and a new sufficient ordinary marked-star class at star>=17, strengthening #1561 threshold23. Not general minimum-six CFMP.

## 1. Main results and prior scope

The actual protected marked-star theorem #1561 (source blob75bccf1c9ceac7e52f5360741d54a668ff60f20a, independently audited) proves ordinary full-turn geometry for star degrees at least23, triangle degrees at least6, without type-regularity or symmetry, and finite coupled energy only at star≥8. Source #1553 proves coupled apex collision identity, half-capped policy and nonlinear finite-prefix/tail optimization; #1555 gives complete weighted coupled proof on the already ordinary #1494 geometric nine-cell example. Source #1550 gives the exact conic theory of private states. We now prove two related new general results: exact convex semidefinite plus second-order cone feasibility for **all compatible face-diagonal capped quadratic supersolutions**, and an explicit new uniform ordinary full-turn sufficient threshold **17** on the heterogeneous marked-star class, using first-layer apex sharing to reduce the high-ring penalty and weighted coupled tails for the low rings. Two new genuine 18/36-cell examples have star min18, strictly below #1561's threshold23; the 36-cell carrier has both star and triangle degrees heterogeneous. This is a substantive extension of the classified sufficient geometry class, not just a recoding of a policy or a global CFMP claim.

Actual protected ActualCornerTransport.lean blob14d2b01d4f8737e8598b801f53dfcc444a1c25a8 supplies actual paired face-slot and edge-owner transport. #1528 supplies the min-six actual expanding topology and real signed turns. Feng–Lin–Wu arXiv:2612.24869v1 Lemma6.2 explicitly supports arbitrary splitting and shared vertices; Proposition7.1/Lemma7.2 give signed turn straightening in the genuine layers. Their general min7 theorem is credited. Feng–Lin v3 gives unrestricted min6 counterexamples. The earlier #1461 exact normalized target slice does not cover general heterogeneous full-turn targets. Neither new theorem is described as historical world-first or complete analytic Lean.

## 2. Exact conic feasibility for compatible capped collision majorants

A face type means an actual attached model tetrahedron t with its old face f. Its three old edges are indexed i=1,2,3 and the associated three apex child current-three states are indexed c=1,2,3 by the old corners. Let A be the 4×3 real incidence matrix whose first row has all ones and whose other three rows have ones exactly for the two edges incident to the respective corner (zero otherwise). Formula (1) of #1553 is exactly

    C_f(h)=hᵀ Aᵀ diag(1,U_c) A h.

A compatible diagonal majorant means choose a positive coefficient D_{f,i} for each of the three old edge choices, the same whenever an actual route uses the corresponding model face-edge type, so diag(D_{f,i})≽Aᵀdiag(1,U_c)A in the positive-semidefinite order. This is precisely the required bound on total new face-vertex square cost plus next weighted child potentials, regardless of other simultaneous routes. A disabled option may be represented with no finite coefficient and zero probability. Fix all actual current-two/current-three interval states and their physical private/apex options as #1553. A capped supersolution means U_s>0 and for each state a normalized nonnegative split probability vector p (apex choices each ≤1/2) such that the sum of squared probabilities times the corresponding diagonal apex weights or exact private weights 1+U_u+U_v is ≤U_s. Strict means strict inequality at each such state.

**Theorem 1.** Existence of these compatible positive finite diagonal capped supersolutions is equivalent to feasibility of the finite conic system below with positive state conductances x_s=1/U_s and nonzero conductance for every enabled apex. It allows arbitrary face weights, not a prescribed degree ratio. Strict supersolutions correspond to strictly positive surplus. The conic variables may also reach zero, describing disabled options and a partial collection of positive states with finite certified energy.

For each actual attached face choose nonnegative edge conductances d_i, with d_i=0 meaning that apex option is disabled. Require the linear matrix inequality

    diag(1,x_{c1},x_{c2},x_{c3}) − A diag(d_1,d_2,d_3) Aᵀ ≽ 0. (2)

If all x_c>0 and all d_i>0 this is exactly equivalent to the diagonal majorant. Indeed the Schur complement of either positive diagonal block in the symmetric block matrix

    [ diag(1/d_i)     Aᵀ ]
    [ A              diag(1,x_c) ]

shows diag(1/d_i)−Aᵀdiag(1,1/x_c)A≽0 iff (2). Thus the reciprocal variables reverse the order correctly through this same block PSD, not an ad hoc sign reversal. When d_i=0 omit its column from A and its infinite diagonal weight, giving the same (2) with zero contribution. If some x_c=0, the corresponding diagonal entry of (2) is −Σ_{i incident c}d_i and PSD forces all incident d_i=0. Thus no enabled route points to a zero-conductance child. After removing zero rows and zero columns, the remaining positive blocks give the same equivalence. If all d_i=0, (2) is trivial and every apex there is disabled. These boundary conventions avoid any division by zero.

For each private interior option introduce route conductance g≥0, bounded above by exact reciprocal weight φ(x_u,x_v)=1/(1+1/x_u+1/x_v), with value0 at either child zero. This is the SOC lift of #1550: there exist a,b,c≥0 with g²≤a x_u, g²≤b x_v, g²≤c, a+b+c≤g. Each inequality is rotated SOC (the unit factor in the third fixed). If g>0, divide by positive factors; if a child zero, g=0 forced. For each apex option use the shared actual face-edge conductance g=d_i. The private bound permits a conservative cost 1/g no smaller than the true private cost; g=0 means no use. All g≤1 (for apex by the first diagonal entry 1−Σ_i d_i≥0 of (2)).

For a fixed state let G=Σ_o g_o, and denote its two distinct apex choice conductances g_L,g_R (zero if disabled). Let F_cap(g) be the reciprocal of the least weighted square cost among normalized probabilities p_o≥0, Σp=1, p_L,p_R≤1/2, using weight 1/g for positive g and assigning zero probability on g=0. Treat infeasibility/infinite cost as reciprocal0. Then

    F_cap(g) = G − z_*²/G,   z_*=max(0,2g_L−G,2g_R−G),           (3)

for G>0, and F_cap=0 at G=0. Proof: if unconstrained probabilities p_o=g_o/G satisfy both caps, weighted Cauchy gives min 1/G, and z_*=0. Otherwise exactly one apex has g_a>G/2, since two cannot both exceed half the total. If other total S=G−g_a>0, clamp p_a=1/2 and distribute the remaining half proportionally among positive other conductances, as in #1553. Their probabilities are all ≤1/2, including the other apex. Optimizing the one clamped coordinate is justified since for fixed p_a=t the remaining minimum is (1−t)^2/S, and t²/g_a+(1−t)^2/S has its unconstrained minimizer g_a/G>1/2 and decreases up to that point. Min under cap is 1/(4g_a)+1/(4S), reciprocal 4g_a S/G=G−(2g_a−G)^2/G. If S=0, the lone positive apex cannot carry the unit mass under the half-cap, min infinite and formula zero. If G=0, all options disabled, same. If G>0 and exactly one positive private option, caps inactive, formula G. Two positive apex options only and equal conductance produce the inclusive two-half case; formula agrees on equality. A case with g_a=G/2 is inactive or equivalently exactly at cap, formula z=0. Thus all special and boundary cases are correct.

The conic hypograph for x_s≤F_cap(g) is

    z_s≥0, z_s≥2g_L−G, z_s≥2g_R−G,
    v_s≥0, v_s G≥z_s², x_s≤G−v_s.                              (4)

The product inequality is rotated SOC. Formula (3) and z≥z_* show equivalence for G>0 by minimizing z,v; if G=0 the last inequality forces x_s=v_s=0 and SOC gives z_s=0. In particular zero conductance cannot spuriously certify positive state potential. This proves (4) also at zero. Because weighted energy minimum is nonincreasing as any g grows (for any fixed feasible probability, 1/g decreases, allowing more options at positive g), the reciprocal F_cap is nondecreasing in all route conductances. Thus using a conservative smaller private g remains sufficient and introduces no false witness. Conversely for any actual diagonal capped supersolution choose all enabled private g equal to their true φ, apex d=1/D; its normalized feasible p has cost≤U, so exact minimum≤U and x_s≤F_cap. This is necessity. For sufficiency choose minimizers of the modeled capped energy, whose finite cost is ≤U when x_s>0; actual private weights are smaller or equal, and diagonal apex majorants follow (2). This gives an actual capped supersolution on positive support. If x_s=0, no finite potential is asserted. Active routes from positive states have positive g and hence positive child x as noted above, so the support is closed under its used options. Strict inequalities transfer both directions and can be tested by a common strictly positive δ ≤ each positive x and ≤ each surplus G−v−x (and ≤ enabled d if required). Non-strict feasibility is not mislabeled strict.

The entire system is convex, with compact nonnegative feasible set at fixed finite carrier. Indeed d,g≤1, G bounded by number of routes, x_s≤G, v≤G by (4), z²≤vG, and the private auxiliary a,b,c≤g. Every constraint is closed. The all-zero state vector is allowed, never a positive witness. To find all states that can be positive under some such compatible diagonal certificate (not necessarily all true finite coupled states), maximize each x_s over this same compact convex set and take the union of positive supports; convex combination of finitely many witnesses gives a single feasible point positive on that union. Thus no exponential support enumeration is necessary at the mathematical level. Exact conic feasibility is a characterization of the diagonal-majorant capped **certificate**, not of all possible coupled flows or geometricity; numerical conic solver tolerances cannot establish exact zero or strict positivity without certified bounds.

For the positive enabled case this also characterizes existence of compatible weighted η majorants of the form #1553. Given any positive diagonal D dominating the face form C=Aᵀdiag(1,U_c)A, the positive symmetric matrix M=D^(−1/2) C D^(−1/2) has spectral radius≤1 by the semidefinite inequality (C is PSD and strictly positive entrywise from the vertex term). Its Perron positive eigenvector v gives η=D^(−1/2)v>0 and Cη=λ Dη, λ≤1. Hence (Cη)_i/η_i=λ D_i≤D_i. This is the exact weighted diagonal majorant of #1553, no worse than the feasible D. The same argument applies on the enabled-column submatrix if some apex options disabled. Conversely any positive η majorant is PSD by the explicit weighted square identity. Thus the SDP optimizes over all compatible positive face weights implicitly and may obtain better policies than any fixed degree-dependent ratio. It is not an assertion that the optimum must be degree-based or symmetric.

## 3. Universal star minimum 17, actual marked phase and capped policy

Use #1561's marked-star compatibility: distinguishing one apex in each model tetrahedron, actual face maps preserve its inclusion and its label if included, star edges incident to apex and triangle edges complementary. Triangle edge rings alternate A/M (A all-triangle faces, M marked mixed faces), even degree≥6. Star edge rings all M, degree at least D=17. The actual ring-state transitions, choice counts and low/high phase meanings are exactly #1561 §§2–4.

Choose η=1/10 on actual star owner and η=1 on actual triangle owner, independent of their numerical degree. Use the rational five-state potentials

    H2=201/1000, H3=219/1000,
    L2_A=1024/1000, L2_M=1192/1000, L3=2842/1000.

For each star current-two/three state ignore apices, split uniformly among at least12/11 private positions respectively. For triangle current-two A/M choose one private opposite phase and two apices, with harmonic weights; for triangle current-three choose both apices at half each. Exact route weights as #1561: a=1+2ε+2(1+ε)L3 for triangle apex over M old face, b=3+4H3 over A old face, ε=1/10. The exact five inequalities are

    H2 > (1+H2+L2_M)/12,     H3 > (1+H2+L2_M)/11,
    L2_A > 1/(1/(1+2H2)+2/a),   L2_M > 1/(1/(1+2L2_A)+2/b),
    L3 > (a+b)/4.

All five are exact rational checked. The two identical possible apex weights in each current-two triangle split give apex probabilities <1/2, and triangle-current-three half each obeys cap. Weighted diagonal compatibility is guaranteed by actual star/triangle coloring across each attached face. Thus all actual types have finite capped coupled square-throughput bounds under Theorem 1/#1553. This policy is used as a stationary **tail after a tailored first layer**, not assumed to minimize each full-turn gap.

For a tail with terminal radial edge masses ≤M initially, the cap invariant gives all later radial new vertices ≤3M/2. With radial/ angular area shares λ and 1−λ, choose λ∈(0,1) with 3M/λ<1. For aggregate radial mass r and q-scaled angular mass a at a new tail vertex, the exact mixed conjugate obeys

    G(2r,2a) ≤ λ H(2r/λ)+(1−λ)K(2a/(1−λ))
              ≤ C_R r²+C_A a²,
    C_R=2 κ(3M/λ)/λ,    C_A=2/(1−λ).                           (5)

Thus total tail cost ≤C_R P_R+C_A P_A, with P_R,P_A the actual aggregate terminal potentials. All future shared apex collisions are handled by the weighted diagonal form, not by adding independent spoke energies. The log-annulus displacement lemma applies by square summability, which this policy supplies.

## 4. Universal strict turns, including shared first-layer apex routing

**Theorem 2.** Every genuine marked-star compatible triangulation with triangle degree at least6 and star degree at least17 admits a unique ordinary hyperideal full-turn metric. The assumptions of connected negative-Euler-characteristic closed vertex links and unreversed circular edge circuits are as in #1561. Uniform bound |Ω|<3 on star rings and |Ω|<31/10 on triangle rings. No type-normalized target assumption or global symmetry required. This strengthens the threshold23 of #1561; no assertion for arbitrary star degree16 or unrestricted min6.

### 4.1 Triangle ring, private first layer then coupled weighted tail

A triangle owner AB of even degree d with alternating A/M has exactly one M angular endpoint (its marked apex) and one A endpoint. Give m_*=1/5 to the M endpoint and 4/(5N) to the N=d/2−1≥2 other M positions, zero to A positions. Their two first radial spokes are star current-two. Uniformly split all those spokes among their private choices, at least D−5=12 in number. All such new vertices are distinct, and each route's two children are one star H2 and one triangle M L2_M. Let S=(1/5)^2+2(2/5)^2=9/25; the sum of squared initial ring masses is at most S. First radial vertex square cost and terminal potential satisfy

    R1 ≤ 2 S/12,
    P_R ≤ (H2+L2_M)·2 S/12.

All terminal radial edge masses and first new radial vertex masses are at most M=(2/5)/12=1/30. The first radial entropy contribution is ≤2κ(2M)R1. Use tail λ=9/20; (5) is legal since 3M/λ=2/9<1.

The opposite angular edge CD is star current-one. Uniformly split among at least D−4=13 private choices, each giving one H2 and one triangle M continuation. First angular scaled vertex square sum ≤q²/13, and terminal P_A≤q²(H2+L2_M)/13. The angular first conjugate upper is ≤2q²/13. Because all first routes chosen by both colors are private, the new first vertices are disjoint; the two old shared angular endpoint coefficients are instead treated by G exactly. Subsequence tail sharing is already included (5).

Set q=11/10 and split old mixed M endpoint G(2/5,q) with angular share θ=11/20, so upper (9/20 H(8/9)+11/20 K(2)); the A endpoint contributes K(q). The other N mixed old vertices contribute N H(8/(5N))≤2H(4/5) by convexity and H(0)=0. Apply exactly the rational H_upper and K_upper constructions in #1561 (positive entropy series with explicit tail, 40-term atan bounds, 60-term log lower, exact π enclosure). With R1,P_R etc replaced by displayed upper bounds, replay proves

    |Ω| ≤ [2 κ(2M) R1 + C_R P_R
          + q²(2/13+C_A(H2+L2_M)/13)
          + (9/20)H_upper(8/9)+(11/20)K_upper(2)
          + K_upper(q)+2 H_upper(4/5)]/q < 31/10 < π.

All inequalities are exact rationals. No numerical angle or approximate π is used.

### 4.2 Star ring, tailored shared first radial apices

Let central star owner AB have the endpoint A which is marked apex in every incident tetrahedron; mark preservation along the actual unreversed ring makes this endpoint consistent, and B is triangle vertex. Every old ring vertex z_i is triangle vertex. The two boundary face kinds in the initial star are the mixed triangles A z_i z_{i+1} and all-triangle faces B z_i z_{i+1}. This is an actual physical local incidence fact. Set m_i=0 at angular endpoints C,D and m=1/(d−2)≤1/15 elsewhere. On the first layer choose:

* Each A-z_i radial spoke is star current-two. Split uniformly among at least12 private positions. New vertices and child edges private; each has one H2 and one triangle M L2_M child.
* Each B-z_i spoke is triangle current-two centered at M. Split equally between its two actual apices over the two adjacent all-triangle boundary faces. Each such attached tetrahedron has new apex as its marked star vertex, so all three child edges of that face are star current-three of potential H3. The third old edge z_i z_{i+1} carries no radial mass. Hence possible collisions are exactly the shared apex mass h_i+h_{i+1} and its common child to B of that same mass, with the two other children carrying h_i and h_{i+1} separately, where h_i=m_i/2. There is no extra radial contributor. New face apex is distinct from every private A-spoke new vertex. This explicit shared construction is valid even when actual quotient owner labels repeat.
* Angular CD is triangle current-one. Choose exactly one private M position and one private A position (both available among the d_CD−4≥2 alternating positions), with probabilities optimized below. They create new vertices private to CD and disjoint from every first radial vertex, including the shared B apices. First child potentials are two H2 (M option) or two L2_A (A option).

The B-side first aggregate vertex squares satisfy Σ(h_i+h_{i+1})²≤4Σ h_i²=Σ m_i²=m. Its terminal total H3 potential satisfies

    H3 Σ[(h_i+h_{i+1})²+h_i²+h_{i+1}²] ≤ (3/2) H3 m.

The A-side first vertex sum ≤m/12 and terminal potential ≤m(H2+L2_M)/12. Thus total first radial R1≤m(1+1/12), terminal P_R≤m[(3/2)H3+(H2+L2_M)/12]. All first radial vertex masses and terminal edge masses ≤m (B common child h_i+h_{i+1}≤m, remaining private or isolated subspokes smaller). So (5) with M=1/15 and λ=1/2 applies (argument 3M/λ=2/5<1), and C_A=4. The old ring and first new radial entropy total is bounded by 2κ(2/15)(m+R1). The entire radial part is at most

    B = 2κ(2/15) [1/15+(1/15)(1+1/12)]
           + C_R (1/15)[(3/2)H3+(H2+L2_M)/12].

The angular first vertex upper K(2v)≤2v² and tail (5) give combined squared mass weights 2+2C_A H2 and 2+2C_A L2_A for the two private first choices. Normalize inverse weights to minimize the angular coefficient

    C_ang = [1/(2+2C_A H2)+1/(2+2C_A L2_A)]^(-1).

No first angular overlap. Its two old endpoints have no radial mass and contribute two K(q)≤q². Thus q|Ω|≤(1+C_ang)q²+B, optimize q>0 to obtain

    |Ω|² ≤ 4(1+C_ang)B < 9

by exact rational comparison. This handles arbitrary star degrees larger than17 as the upper uses d≥17 and monotone cap, including heterogeneity.

The displacement/conjugate inequality is justified by actual genuine min6 layers and FLW Lemma6.2 allowing arbitrary shared-vertex proportions; first and later aggregate masses are square-summable via the weighted tail. All turns now strictly below π. As #1561, real winding and signed truncation-foot straightening give genuine ordinary tetrahedra, actual face gluing, all owner sums2π and unique ordinary metric by convex rigidity. Nonorientable cases descend from the orientation cover. Theorem 2 follows.

## 5. Two genuine new carriers below the previous threshold

Use face identity plus/minus pairing of #1561 with marked vertex0, opposite tetra orientations. For nine plus/minus cells (18 total), face permutations:

    p0=[7,6,0,1,2,8,3,5,4]
    p1=[0,1,2,3,4,5,6,7,8]
    p2=[1,2,3,4,5,6,7,8,0]
    p3=[2,3,4,5,6,7,8,0,1]

Actual degrees [18,18,18,12,10,10,6,8,8], star owners [0,1,2], all degree18. Four connected links have (V,E,F)=(3,27,18),(5,27,18),(5,27,18),(5,27,18), genera4,3,3,3. Triangle valences are heterogeneous including6. Actual raw circuits fix endpoints separately and the dual is connected. Previous #1561 threshold23 does not apply, nor the #1461 type-normalized full-turn slice because triangle degrees vary. Both old #1528 greatest-set count tests end with all zero good counts, so neither certifies this carrier.

For eighteen plus/minus cells (36 total), permutations:

    p0=[7,12,17,5,8,14,10,16,0,1,9,3,6,2,13,11,4,15]
    p1=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17]
    p2=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,0]
    p3=[5,6,7,8,9,10,11,12,13,14,15,16,17,0,1,2,3,4]

Actual degrees [18,36,36,10,6,22,18,10,30,16,14], star owners [0,1,2,6] with degrees18,36,36,18; triangle owners remaining, heterogeneous min6 and max30. Four connected links (V,E,F)=(4,54,36),(6,54,36),(6,54,36),(6,54,36), genera8,7,7,7. Actual raw circuits and orientation give genuine compact truncated topology. Both types have unequal owner degrees, and min star18 is strictly below23. The #1528 two good-spoke greatest-set counts are [16,26,23,9,3,15,17,8,23,16,11] and [16,31,28,9,4,18,17,8,27,16,12]; each fails its universal threshold. Thus the new theorem certifies two actual genuine ordinary heterogeneous carriers beyond the previous universal threshold and these two old count tests, without claiming all other older methods fail.

The exact replay reconstructs both complete raw pairings, actual edge owners and ordered endpoint nonreversal, all linked vertices, all local sector and private/apex phase structure, conic matrix and scalar cap identities, and the strict universal numerical-free rational turn comparisons. This is mathematical paper proof and exact finite replay, not a claim of analytic Lean formalization. The conic program in §2 is a complete characterization of compatible diagonal capped-policy feasibility, not of arbitrary coupled certificate or ordinary geometry; Theorem 2 supplies independently proved geometry in the stated actual class.



## 追加锚（本行以下为增补区）
