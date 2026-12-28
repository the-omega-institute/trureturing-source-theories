# Exact face-phase Bellman energy, spectral finiteness and full-turn realization beyond good-spoke thresholds

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent full mathematical proof, primary-source and exact replay review passed. Companion [experiments PR #4138](https://github.com/the-omega-institute/trureturing-experiments/pull/4138), commit `80590473a09fa9b1c0b9d9c07737344a57cc2e87`, reconstructs the genuine fourteen-cell min6 carrier, all 84 face states and 468 transitions, strict rational supersolution and exact turn-square certificates, the actual first/two-layer topology and three proved prior-criterion exclusions. Latest protected dev at deposit `9f935ce707baa16b1e2e0c1f7ef07144c3e6414c` and source-theories dev `7a84141b04a2e9bb421f450921300338f13a4866`. Contribution is an exact disjoint face-phase Bellman energy/spectral theorem and new minimum-six sufficient geometry, not unrestricted CFMP or world-first claim. The prior FLW and Luo–Yang geometry mechanisms are credited.

## 1. The actual face-interval state and theorem

Let T be a finite connected genuine ideal tetrahedral face pairing of a compact 3-manifold after truncation. Every edge circuit is a circle fixing both ordered endpoints separately; every quotient vertex link is a closed surface of negative Euler characteristic. Assume all edge degrees d_e≥6 (multiplicity). In the orientable case fix orientation; otherwise use the orientation double cover and descend the invariant lengths.

A **face-phase state** s is a paired model-face slot: a pair consisting of a model face and an edge occurrence contained in that face, identified with its mate under the prescribed face map. This finite state is an element of the actual ActualCornerTransport face-slot quotient by J, not merely a quotient edge label. Every state belongs to one owner e, and the actual edge circuit gives a cyclic list R_e of d_e distinct such states. A state is the ring vertex separating its two consecutive local tetra-edge sectors. Repeated global owner labels in a tetra or face never collapse distinct local face slots. For a paired face slot z let ch(z)=(z_1,z_2) denote the other two paired edge slots in that same model face. The pair is independent of choice of side; their order is immaterial.

For s=R_e[i], define Z_s as all ring positions outside i−2,i−1,i,i+1,i+2, indices taken cyclically. Thus |Z_s|=d_e−5≥1. On a vector x of nonnegative state potentials define the exact map

    F_s(x) = ( Σ_{z∈Z_s} 1/(1+x_{z_1}+x_{z_2}) )^(-1).                 (1)

Extended nonnegative values are allowed, with 1/infinity=0 and 1/0=infinity. No owner-wise or degree-wise equality of state potentials is imposed.

**Main energy theorem.** For a unit angular or radial spoke with current valence two (two consecutive tetra sectors) centered at paired-face state s, the least possible total expected square throughput at new vertices over successive **path-interior-only detours** is exactly E_s^* = lim_n (F^n(0))_s, an extended nonnegative value. Finite-horizon values are exact minima; the limit is the least extended fixed point. If this value is finite, an optimal stationary state-dependent splitting scheme attains it. All-finite fixed point, when it exists, is unique among finite nonnegative fixed points.

The following equivalent all-finite conditions give exact effective tests:

1. E^* is finite on all states.
2. There exists a positive real finite supersolution U≥F(U).
3. There exists a positive rational finite **strict** supersolution U>F(U).
4. There are stationary splitting probabilities p_{s,z} with sum one per s such that the finite nonnegative matrix M_{s,t}=Σ_{z∈Z_s}p_{s,z}²·#{i∈{1,2}:z_i=t} has spectral radius <1.
5. For the positive homogeneous map F0_s(x) obtained by removing the 1 in the denominators of (1), there exists a positive finite vector x with F0(x)<x.

An individual state's finite energy similarly admits a rational certificate on a finite subset of states containing it, using only options with both children in that subset. If full finite and U is a finite supersolution, put k_s=|Z_s| and δ=min_s 1/(k_s U_s)>0. Then

    0≤E^*−F^n(0)≤(1−δ)^n E^*                                     (2)

coordinatewise.

This is an exact optimum and spectral finiteness characterization of the disjoint interior-detour class, not an optimum over arbitrary FLW coupled-apex flows. We subsequently use it to certify geometry. No claim it characterizes geometricity itself.

**Inputs and novelty.** The actual protected ActualCornerTransport.lean blob14d2b01d4f8737e8598b801f53dfcc444a1c25a8 supplies the paired face slots, J, actual edge relations and physical faceEdge orders. Actual protected dev 09eacdd0a1f71fb4433c4654e88138ad6296bfb5 and source-theories dev 768cbe1b4f5b871c254a99a098ffca25afb9764d inspected. Source #1528 CFMP_GoodSpokeExpansion.md established the minimum-six expanding-ball repair, geometric turns and two uniform good-spoke sufficient tests. Here we reuse those exact topology inputs, not count them again. Feng–Lin–Wu arXiv:2612.24869v1 provides the primary expanding-sphere and log-annulus method at min7, in particular Prop3.1, Prop4.1, Lemma6.2, (6.2),(6.5),(6.7), Prop7.1 and Lemma7.2. Their coupled chain upper bounds use a fixed splitting table; the present private interior flow has exact finite-state optimization and can relay through degree-six states. The external general min≥7 theorem is credited. Feng–Lin arXiv:2610.25217v3 disprove unrestricted min6; v1 Question10.4 asks for effective stronger criteria. Uemura arXiv:2609.34108v1 Condition5.4/Theorem5.5 give their cap-box criterion. The actual 14-cell case below is outside both uniform #1528 tests for every set H, the full Uemura parameter family for every allowed C, and any owner-constant Bellman energy certificate. These are specific proved exclusions, not a claim every other method fails. Related protected NonlinearCoverIncidenceEnergy is about contraction-locality of observation errors, not this detour energy. No global CFMP or historical world-first assertion.

## 2. Exact actual interval transitions, disjointness and Bellman proof

Use the expanding-ball construction proved for minimum six in #1528 §2. Starting from the full star of a lifted edge, at each layer every boundary edge uv has a contiguous interval of a≤3 tetra sectors in its prescribed actual ring. Attach one tetra over each boundary face with its own fresh apex, then complete the edge circuit by joining uv to the path of remaining ring vertices. The path has d_e−a−1 new vertices, including two apices; internal vertices are private to this old-edge path. This construction retains current valence≤3, and every edge uv-z to an interior path vertex has current valence exactly two (the two join tetra on either side of uvz). At r=1 the diagonal flip topology, ball property and layer homotopies were proved in #1528 and are not repeated as new; the proof accommodates degree6 a=3. Each actual boundary plane corresponds to a distinct vertex of the expanding balls.

For a=2, the two old sectors meet at the face-state s. Their three old ring vertices are i−1,i,i+1; the two newly attached apices are i−2,i+2. The remaining internal vertices are exactly Z_s. Choosing such z gives the detour u→z→v. The two new boundary edges uz,zv have current valence two, centered at face uvz; their actual pair states are precisely the other two slots ch(z) of that same paired face. This identifies the transition without a geometric approximation, using actual face maps even if two child slots have the same quotient owner.

Important disjointness: the selected interior vertex is new and private to the old edge's path, so new child edges from distinct old edges cannot coincide. At each generation the active edges from distinct initial spokes remain distinct; a new chosen vertex can receive visits only from its own old edge. The two child edges have distinct endpoints even if their quotient labels coincide. Across generations newly introduced vertices are again distinct. Thus the sum of squared throughputs is exactly additive across descendants. This is a statement about actual lifted vertices and edge occurrences, not projected cylinder path intersections; the latter need not be disjoint for the geometric estimates.

Suppose the old edge carries total expected mass w and split proportions p_z≥0, sum p_z=1. Each selected new vertex and both its child edges carry mass w p_z. Descendants of different choices and different old edges are disjoint, so if child finite-horizon costs are x, normalized by w² the total cost of this split and the remaining chosen subflows is

    Σ_z p_z²(1+x_{z_1}+x_{z_2}).                                (3)

This also bounds arbitrary history-dependent selections: aggregate the total mass sent to each option, and use the disjoint child subproblem minima for that aggregate mass. Conversely state-dependent choices achieve the independent child minima, including when labels repeat in distinct lifted positions. By weighted Cauchy–Schwarz, for positive finite weights a_z=1+x_{z_1}+x_{z_2}, the minimum of Σ a_z p_z² at sum1 is 1/Σ a_z^(-1), attained uniquely at p_z=a_z^(-1)/Σ a_w^(-1). If some weights are infinite, finite choices must give them zero probability; if none finite the value is infinity. This proves (1) and its extended version. It also shows that our probabilities require no real optimization beyond rational arithmetic when U is rational.

Starting at zero future cost and using the exact one-step minimization proves the finite-horizon induction. F is monotone. Hence E^(n)=F^n(0) increases, and continuity under monotone increasing extended values follows termwise from the finite sum of reciprocals, including the zero-denominator case. Thus E^* is an extended fixed point, and is no larger than any nonnegative supersolution. Every infinite flow has total cost≥each finite-horizon minimum, hence ≥E^*. Conversely when E_s^* is finite, the fixed-point denominator has at least one finite-weight option; use the minimizing stationary probabilities at every finite state, assigning zero probability to all infinite-weight options. At each step (3) equals the potential of its parent. Sum over layers after multiplying by the squared incoming mass, using disjointness: the sum of costs through any finite layer plus the nonnegative remaining squared-mass potential equals E_s^*. The infinite cost is therefore ≤E_s^*, attaining the lower bound. The same potential telescoping with inequality works for any supersolution U≥F(U), giving cost≤U_s. No assumption of vanishing mass itself is needed; square summability implies the generation sum of squared throughputs tends to zero.

For uniqueness among all-finite fixed points, each coordinate is strictly positive (at least 1/k_s). If x,y finite fixed and t=max_s x_s/y_s>1, monotonicity gives x=F(x)≤F(ty)<tF(y)=ty. The strict inequality is coordinatewise because every denominator has a positive constant1, so 1+t a<t(1+a), t>1. At the coordinate attaining the maximum this is a contradiction. Exchanging x and y proves equality. This does not claim all extended fixed points coincide.

The all-finite tests now follow. A finite E^* itself is a real supersolution, and any such bounds the least limit. If finite, multiplication by t>1 makes the fixed point a strict supersolution by the preceding scaling inequality; F is continuous on finite nonnegative vectors, so approximate it closely by a positive rational vector preserving the finite list of strict inequalities. Conversely a rational strict supersolution bounds E^*. For a fixed family of splitting probabilities, c_s=Σ p²>0; the expected square cost per generation is M^n c by disjointness and (3), so if the finite nonnegative matrix M has spectral radius<1 the total Σ M^n c is finite. Conversely if U is a finite supersolution, the minimizing probabilities for U give c+MU≤U. Thus M U≤(1−ε)U with ε=min_s c_s/U_s>0; the positive weighted sup norm bounds its spectral radius by 1−ε. This proves the exact equivalence. The homogeneous criterion follows because F0(E^*)<F(E^*)=E^*, and conversely F(t x)/t→F0(x) for positive x as t→∞, so a strict homogeneous subeigenvector scaled sufficiently large is a supersolution. If only one signal state is finite, the set of all finite E^* states permits options with finite children and the same argument restricted to those options gives a rational strict certificate on that set. An explicit subset certificate conversely implies finiteness on its members.

Finally for 0≤λ≤1, formula (3) gives F_s(λ E^*)≥λF_s(E^*)+(1−λ)/k_s because the minimum of a sum is at least the sum of minima, and the minimum Σ p² over k_s choices is 1/k_s. Since E^*≤U, 1/k_s ≥δ E_s^*. Induct from E^(0)=0 using monotonicity: E^(n)≥[1−(1−δ)^n]E^*. The reverse E^(n)≤E^* is automatic. This proves (2).

A particular obstruction to owner-only compression is worth recording. At d_e=6 the actual state has exactly one interior detour. Thus if a cycle among such forced states is created by identifying states solely by their quotient owner, the collapsed owner potentials satisfy successive inequalities U_e≥1+U_f+nonnegative other child. Summing a directed cycle contradicts finiteness. A cycle in the collapsed owner graph need not be a cycle among actual face-phase states. The literal example below exhibits exactly this distinction.

## 3. General geometric turn certificate from a rational supersolution

Assume now all states have a finite supersolution U≥F(U), so choose state-dependent interior splitting probability p_{s,z} minimizing (3) with x=U at every current-two continuation. It is rational for rational U. Define pmax_s=max_z p_{s,z}. For a current-three edge interval whose central local sector is (t,j), the occupied four old ring positions are i−2,i−1,i,i+1, where its outgoing face state is R_e[i]. Exclude these and the two apices i−3,i+2. The exact allowed current-three internal positions are the remaining ring states. Its one-step-plus-continuation cost Q(t,j) is the reciprocal sum of 1/(1+U_{z_1}+U_{z_2}) over those positions, with Q=infinity when none. Every child is current two. This is computed directly from the actual sector and ring.

For a current-one local sector (t,j), its old positions are i−1,i. For the initial angular split, all its interior new positions are outside i−2,i−1,i,i+1; a chosen interior z leads to the current-two pair ch(z). Its two possible new apices correspond to i−2 and i+1. Choosing either apex creates two child edges of current valence three. Their middle tetra is the actual neighbor attached across the corresponding old face of the sector (the sector before t or after t in the actual edge circuit). Each child selected edge is the edge joining that apex to one of the old endpoints; its current-three middle model occurrence is thus that edge in the neighboring tetra. This is an actual face relabeling, not a length-based approximation. Indeed the child edge belongs to that attached face tetra and the two joins from the two old face edges incident at its old endpoint; the middle is precisely the attached face tetra. Each child thereafter uses only interior detours, with cost Q.

Assign weight 1+U_child1+U_child2 to each possible first interior choice, and 1+Q_child1+Q_child2 to each first apex choice, omitting infinite weights. Define A(t,j) as the reciprocal sum of their reciprocals. This is finite (at least d−4≥2 interior choices, with finite U), and is an upper bound on the angular unit flow square throughput obtained by the harmonic split, followed by the indicated Q-step and stationary U-continuations. Only angular may use first-layer apices; all later splits and all radial splits use interior choices. This ensures the three flows' new vertices and active edges are disjoint, by the same private-path argument as §2: an angular apex cannot coincide with a radial interior, and after the first step every new chosen vertex is private to its old active edge. No overlap of geometric projected arcs affects the area proof.

Fix a lifted local sector t around central edge AB (local slot j), with the opposite local edge CD. Its real turn Ω(AB,CD) is defined by #1528 §3, using the previous min-six expanding balls and quad flip homotopies. The angular first branch CD has cost A(t,opposite(j)). For the radial flow to the ring of AB, exclude the two endpoint positions C,D (the two faces of this sector), choose nonnegative masses m_z on any of the remaining positions summing to one, with max m_z<1/2. For a ring state z the two initial radial spokes A-z,B-z have current valence two, centered at the other two slots ch(z). Both use the optimal stationary rule from U. The combined radial square-sum is at most

    R = Σ_z m_z² (U_{z_1}+U_{z_2}).                            (4)

Every radial new throughput is at most
    b = max_z m_z max(pmax_{z_1},pmax_{z_2})                  (5)
because the first split produces these masses and all subsequent splits multiply by probabilities ≤1 with private descendant edges. In particular b<1/2. One convenient entirely rational choice of m, when its maximum is <1/2, is to normalize the inverse weights 1/(1+U_{z_1}+U_{z_2}), over all remaining ring positions. The geometric criterion also allows any other valid rational masses, not claimed to be optimal.

Put κ(b)=1+(2b)²/[6(1−(2b)²)] and Hbar(w)=w²/2·(1+w²/[6(1−w²)]) on [0,1). Define the rational (when U,m rational) radial penalty

    B = 2κ(b) R + Σ_z Hbar(2m_z).                             (6)

**Full-turn sufficient criterion.** If the data for every local sector t,j have

    4 (1+2 A(t,opposite(j))) B < π²,                          (7)

then the prescribed genuine min-six triangulation has a unique ordinary hyperideal metric at full turn. The comparison with π can be made with any certified rational lower bound for π. All data in (1),(4)-(7) lie in finite actual edge/face circuits plus rational arithmetic; no angle numerical solve is necessary.

Proof of (7). Use the log-annulus of FLW Lemma6.2 and #1528 §3, for the actual two boundary planes at endpoints A,B. The disks of distinct lifted vertices are disjoint; write f(h)=log cosh h=−log cos ψ, with ∑ f≤L and f≥ψ²/2. The min-six layer topology, radial projection and real-turn winding of #1528 apply unchanged. Their displacement estimates require arbitrary splitting proportions, square-summable new vertex throughputs, and the new-boundary edges having a new endpoint. They hold here since each finite initial potential gives a square-summable flow as proved in §2, and the first angular/current-three enrichments are finite. The error from late projected edges is bounded by Cauchy–Schwarz against the square sizes of disjoint boundary disks and tends to zero. This is precisely the hypothesis of FLW6.2, not their particular Section5 coupled flow. Angular unit flow gives |Ω|≤ψ_C+ψ_D+2Σ b_v ψ_v; radial flows give L≤2Σ m_z h_z+2Σ b_v h_v over two sides. Subtract ∑ f from the radial bound and add q>0 times the angular bound. All three flow sets and endpoints are disjoint as proved above. At each angular new vertex the complete-square bound is 2q² b_v²; at C,D it is q²/2 each. At radial new vertex the exact conjugate of f is H(2b_v)≤Hbar(2b_v)≤2κ(b)b_v², following their (6.5),(6.7) with (5). At ring radial endpoints the cost is H(2m_z)≤Hbar(2m_z). All unused disk area can be discarded in this inequality. Therefore

    q |Ω| ≤ (1+2A) q² + B.

Taking q=sqrt(B/(1+2A)) gives |Ω|≤2 sqrt((1+2A)B), strictly less than π under (7). The masses have sum one, so B>0 and q is well-defined. This is exact and allows a rational comparison of the squared bound without calculating π.

By #1528 §3/5 (the minimum-six version of FLW Prop4.1 and Prop7.1), the real turn around a directed ring sums to 2π. With (7) strict, the signed directed angles of the truncation foot triangles agree with these turns in (−π,π); collinearity would force a π angle at the middle foot and contradict the bound. Their signed Gauss–Bonnet argument gives no reversed triangle and all turns are positive. The genuine compact hyperideal tetrahedra are the prescribed four-boundary-plane constructions; the lateral faces glue by their shared three lengths and right-angled hexagon uniqueness. Thus all owner sums equal 2π and the actual triangulation is geometric, not merely a feasible set of local angle sums. Invariance under the orientation-cover deck involution descends the lengths for nonorientable manifolds. Strict ordinary Hessian and global convexity of extended co-volume give uniqueness among positive generalized roots, as in FLW Prop2.1/Luo–Yang.

## 4. A genuine fourteen-cell mixed 6/8/14 carrier outside prior criteria

Take seven plus and seven minus model tetra, pair same numbered face f by the identity on its three physical vertex labels, plus cell i to minus p_f(i), with reverse inverse. The four permutations are

p0=[0,1,2,3,4,5,6]
p1=[2,4,6,0,5,1,3]
p2=[6,5,0,4,1,3,2]
p3=[5,2,3,1,6,4,0].

The full dual graph is connected; opposite signs of plus/minus cells give orientability, every face has a distinct mate, and every edge return fixes its two endpoints separately by the actual identity maps. Reconstruct actual edge rings using the physical edge order (01,02,03,23,13,12), assigning owner indices by first occurrence when scanning cells then slots. Edge degrees are

    d=[14,14,14,8,6,8,6,8,6].

The first three common owners are the complementary high star at apex0, all fourteen occurrences each. The other six owners occupy the triangle123, with actual mixed degrees six and eight. The four vertex links are connected, at physical vertex0 (V,E,F)=(3,21,14), χ=−4 genus3, and at vertices1,2,3 (5,21,14), χ=−2 genus2. Surface vertices are the unreversed quotient edge ends; every vertex link is a valid closed orientable triangulated surface by the actual circuits, not a supplied incidence label. This is a genuine compact orientable manifold and min6. There are only three common high owners and no common transverse quartet. The local degree types vary, so the earlier homogeneous orbit-normalized triangle/star full-turn criterion does not apply simply by equal degree targets.

For the earlier #1528 good-spoke tests, any H satisfying either own-member threshold 11 or9 must exclude all owners 3 through8 of degree≤8. Among the three star owners0,1,2, every ring face has a triangle edge outside this set, so their good counts become zero. Hence the greatest-set deletion removes all low/middle owners and then all three high owners; the empty set fails the all-owner lower bound. Both previous tests are provably impossible for every H, not only for a particular set of high owners. Thus our new criterion genuinely covers an actual case excluded by the explicit scope of both previous turn tests.

Number the 84 paired-face states by positive cell i, face f, and its selected slot r=0,1,2 in the actual ActualCornerTransport faceEdge order
[3,4,5], [3,2,1], [4,2,0], [5,1,0].
Thus s=12i+3f+r. Negative paired face slots map to their positive mate by identity labels.

At state6 (owner4, degree six), the sole available interior detour has children states24 and26, owners3 and8. At state45 (owner8, degree six), the sole interior choice has children24 and25, owners3 and4. Any finite owner-constant supersolution would therefore satisfy U_4≥1+U_3+U_8 and U_8≥1+U_3+U_4, a contradiction. Degree-constant potentials are a fortiori impossible. The actual face-phase states distinguish these forced detours rather than introducing the artificial cycle. This is an exact failure of the coarser Bellman ansatz, not of the actual finite-state energy.

Use the following rational U: the entries below are integer numerators over 10, in seven rows of four face triples each (the positive cells in order).

i=0: (8,19,8)  (10,4,4)  (38,4,4)  (10,4,4)
i=1: (19,8,19)  (27,4,4)  (10,4,4)  (27,4,4)
i=2: (8,19,19)  (10,4,4)  (27,4,4)  (38,4,4)
i=3: (8,8,19)  (10,4,4)  (10,4,4)  (38,4,4)
i=4: (19,8,8)  (38,4,4)  (10,4,4)  (10,4,4)
i=5: (19,8,8)  (27,4,4)  (10,4,4)  (10,4,4)
i=6: (8,19,8)  (10,4,4)  (27,4,4)  (10,4,4)

The companion exact replay reconstructs the 84 states and all 468 current-two interior choices directly from the four raw permutations. For each state compute W_s=Σ_z 1/(1+U_{z_1}+U_{z_2}); every inequality U_s W_s−1≥1/40 is verified by exact Fraction arithmetic. This is a strict rational supersolution. The state potentials lie in the exact six-element set {4,8,10,19,27,38}/10. No floating-point precision is involved in the certificate. In particular the least finite state energies exist despite the owner-compression obstruction.

For each of the 84 local edge sectors, compute Q from its actual exclusions, angular A using both possibly finite apex options (there are 66 finite Q rows and 100 finite angular apex enrichments), and radial masses normalized from 1/(1+U_child1+U_child2) on the d−2 ring positions other than C,D. The companion checks all masses and first-child maxima <1/2 as required. Every actual branch verifies the squared bound in (7) with the strictly stronger rational right-hand side 841/100=(29/10)². Since π>29/10 by an elementary alternating arctangent bound, all real turns have |Ω|<29/10<π. The written geometric theorem therefore gives a unique ordinary full-turn metric on this exact carrier, without solving the nonlinear length equations.

For additional actual-topology checks, the replay constructs the initial full lifted star for every one of the nine owners, constructs one complete expansion of each via the actual mate maps, checks every boundary is a connected triangulated sphere with circular vertex links, checks all completed edge cycles and current valences≤3, and checks the actual current-two and current-three child state transitions from the actual model intervals. It also constructs two complete expansions of a degree-six star. These give 1992 first-layer tetra across nine initial stars, 2976 child-two and 1008 child-three checks, and the two-layer low star has 3134 tetra, 4716 child-two and 1848 child-three checks and 13 literal r=1 flips. This is finite verification behind the general written transition lemma, not a replacement for its mathematical proof.

## 5. Exact comparison: Uemura Condition5.4 fails for every permitted common cap

For completeness an actual admissible upper-face assignment rules out Uemura arXiv:2609.34108v1 Condition5.4 for every C∈(3/2,1+sqrt2] on this same carrier. We use their true degree-dependent definitions: with c_n=cos(2π/n), Γ_n(C)=(C+2−c_n)/(C+c_n), B_n(C)=C for degrees6–9, and B_n(C)=1+2 C²(1−c_n)/(1+c_n) for n≥10. Their Lemma5.2 shows 1<Γ_n<B_n≤C on this range. Condition5.4 requires every admissible upper-face assignment at every degree6–9 owner to have angle sum>2π. Its failure means only that particular sufficient criterion cannot certify this carrier, not ordinary nonexistence or failure of all other cap methods.

Select actual owner4, physical edge13, degree six. All triangle edges have degree6 or8, hence set their cosh coordinates to C. Set the two high-star owners incident to the endpoints1,3 (physical01,03, owners0,2) to B=B_14(C), and the remaining high star (physical02, owner1, opposite to 13) to Γ=Γ_14(C). This is one actual shared-owner box point on the selected upper face, valid for all six occurrences of that owner. Reindex the selected original Gram order: the two adjacent high spokes both B; the other adjacent triangle edges both C; the opposite high spoke Γ. The exact selected raw cosine, using the original N,D1,D2, factors to

    q = [2BC−(C−1)Γ] / sqrt[(C−1+2B²)(C−1+2C²)].

Let c=cos(π/7) (d=14), and note 9/10<c<10/11: exact alternating cosine polynomial bounds on π/7 between31/70 and22/49 give these inequalities, checked rationally in the replay using π>31/10, π<22/7. Thus Γ<1+2(1−9/10)/(3/2+9/10)=13/12, and B>B0=1+2C²/21. Also B≤C by the cited primary lemma. On this interval 4CB−B² is increasing in B, so

    4CB−B²−C²−(C−1)(1+2Γ)
    > 4CB0−B0²−C²−(19/6)(C−1) = L(C).

Write t=C−3/2∈(0,1) (since C≤1+sqrt2<5/2). The power coefficients of L(3/2+t) are (1163/588,−85/294,59/147,16/49,−4/441). Its degree-four Bernstein coefficients on [0,1] are

    (1163/588, 747/392, 838/441, 801/392, 4247/1764),

all strictly positive. The exact coefficient identity and positivity prove L(C)>0 on the entire admissible interval, not a sampled comparison. By arithmetic-geometric mean, sqrt[(C−1+2B²)(C−1+2C²)]≤C−1+B²+C². The strict inequality just established is exactly 2[2BC−(C−1)Γ] > C−1+B²+C². In particular the numerator is positive and q>1/2. Clamping raw cosine to [−1,1] still gives each selected angle strictly smaller than π/3, so all six sum to <2π. This violates Condition5.4 for every allowed C. All six physical selected positions and exact rational comparisons were checked by the companion. The geometric result in §4 remains the independent full-turn turn certificate, not an inference from failure of a sufficient cap test.

## 6. Status and mathematical scope

The exact affine pairing, ring-state transition map, rational strict Bellman supersolution, exact branch bounds and two prior-test exclusions establish an irregular min6 positive case. The general finite-state optimum, spectral characterization, rational existence certificate and convergence bound are new mathematical tools for expanding the sufficient region. They preserve the actual face-phase information lost by owner-only aggregation. The local finite and rational algebra are candidates for native Lean formalization; the full min-six geometry and analytic flow/energy-to-turn argument are complete written mathematics with primary attribution, not a claim of entire native Lean verification. No unrestricted CFMP, no smallest-counterexample assertion, and no numerical-only result.

## 追加锚（本行以下为增补区）
