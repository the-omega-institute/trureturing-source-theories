# Coupled apex flow, exact collision energy and recovery of turns beyond private-infinite CFMP

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent mathematical, primary-source and complete exact replay PASS. Companion [experiments PR #4153](https://github.com/the-omega-institute/trureturing-experiments/pull/4153), commit `a08e5fb9a421827af0c4f092f4c0fe385afd744f`, verifies actual 108 interval states and 1134 choices, capped strict potential, actual lifted collision multiplicities and six exact turn bounds strictly below 11/4. Protected trureturing dev `902b708728126bd11b9f3c55b74b28a16379d185`, source-theories dev `3079ee6aa239ddbbe9926734dceab11cc35ebd9f` checked at deposit. Exact coupled class and finite tail convergence general theorem, genuine strict improvement over the private-infinite obstruction, not new all-turn geometry; remaining alternating turns explicitly open in this method.

## 1. Actual gap and contribution

The current protected ActualCornerTransport.lean supplier blob14d2b01d4f8737e8598b801f53dfcc444a1c25a8, source #1528 (minimum-six expanding-layer topology and signed turn), #1538 (actual paired-slot state and private-interior Bellman), and #1544 (exact nonlinear private mixed-endpoint turn optimization) are the inputs. Source #1550 (exact Ready head cf804c3b31e46467f568b0fef3f151e04e74d08e, independently audited) proves the actual #1494 nine-cell geometric carrier has four disjoint degree-six forced state cycles, precisely 24 infinite and 30 finite private continuation states, and **no** finite private radial flow at either owner1 or3. Thus private disjoint optimization, even exact nonlinear and allowing both old angular endpoints, cannot certify any of their turns. The present result breaks that exact obstruction through apex coupling, rather than changing the target, ignoring the overlapping vertices, or proving another private bound.

We derive a general finite-state sufficient capped coupled-apex policy which accounts for actual shared new vertices and child edges, and a convergent exact convex optimization of the full coupled turn certificate when such a policy exists. Most importantly, the very same nine-cell carrier now has a strict rational capped energy certificate for **all** 108 current-two/current-three interval states; all its local sector flows can be made finite with legal mixed endpoint disk coefficients. A two-layer coupled prefix and rigorous infinite tail give six strict actual turns |Ω|<11/4 on the two previously private-infinite rings. This is a strict gain in the geometry certificate, but not a complete new full-turn proof: the other six alternating sectors on these rings are not shown <π by this method. Its ordinary geometry remains the separate previously merged #1494 proof. There is no claim of unrestricted min-six CFMP, historical world-first, or complete analytic Lean formalization.

Feng–Lin–Wu arXiv:2612.24869v1 §5 uses coupled chains at min7, and Lemma6.2 explicitly allows arbitrary splitting proportions and shared vertices provided throughputs are square summable. Its §6 introduces mixed conjugate G. We credit these mechanisms; new here is the exact face-local collision quadratic form, a certificate on actual current-valence interval types valid with min6 topology repair, the capped global tail algorithm, and the strict previously impossible actual turns.

## 2. Actual collision identity and finite sufficient policy

Let T be a genuine face-paired compact truncated ideal tetrahedral triangulation with connected negative-Euler-characteristic closed vertex links and unreversed circular edge circuits, minimum degree six. Use the actual expanding spheres of #1528. At each layer the old boundary is a simplicial sphere; every boundary edge has a contiguous interval of a≤3 old sectors. Attach one tetrahedron over each old boundary triangle with its own fresh apex; complete each old edge's circuit by joining along the path of new ring vertices, including its two apices. Internal vertices are private to the old edge. Every child edge joining an old endpoint to a chosen internal new vertex has current valence two and an actual paired-face state s; every child edge joining an old vertex of a boundary triangle to its new apex has current valence three, with middle model tetrahedron the one attached over that triangle. This holds for the min6 a=3, r=1 case with just the diagonal between two apices (topology #1528). Thus after first layer every active edge can be described by one of two actual interval types:

* current-two, indexed by the paired-face-slot s at the center of its two old sectors;
* current-three, indexed by middle local tetrahedral edge occurrence (t,j) and its two adjacent old sectors.

The current-three index includes its physical local edge slot, not only its owner. A current-two state s=R_e[i] has private options excluding ring positions i−2 through i+2, and two possible apex positions i−2,i+2, whose attached middle cells are actual sectors i−1,i+2 respectively. A current-three state whose middle sector outgoing ring position is i has private options excluding i−3 through i+2, and apex positions i−3,i+2, with attached middle cells i−2,i+2. These are the physical actual cyclic descriptions in #1538 with apex branches now allowed at every layer. To compute the two child current-three states of an apex option, transport the other two physical edge slots in the same face to the adjacent attached tetrahedron by its actual face permutation. The common child edge remembers that same attached tetrahedron, independent of which incident old edge reaches it.

Assign a nonnegative mass w_e to every old active boundary edge, counting expected multiplicity of its visits in the walks, and split proportions p_{e,o} over its private interior options and the two apices (any fixed orientation-independent rule on that occurrence). Each route through chosen z is the two-edge path u-z-v. Let h_{e,o}=w_e p_{e,o}. If two or more walks use an edge or vertex, aggregate their masses, not their probabilities separately. The following exact local collision identity is crucial.

For any new face apex over old triangle f, write the three incident old boundary edges e_1,e_2,e_3. Write h_i for the mass those edges send to this apex (possibly zero). Its **total** vertex mass is h_1+h_2+h_3. Its child edge to the corner shared by e_i,e_j has exactly total mass h_i+h_j; these are the only contributors. A new internal private path vertex receives exactly the one old edge's chosen mass, and each of its two child edges that same mass. Different face apices are distinct vertices; no private internal vertex is an apex; a child edge uniquely identifies its new endpoint. Consequently no other collision is possible. This is an exact statement on genuine lifted vertices, not projected paths or quotient labels.

Let U_s>0 be a potential on the two interval types, indexed above. At a face apex let U_{ij} be the potential of the current-three child edge to the corner shared by old edges i,j. The exact sum of squared new vertex mass and next-edge weighted squared potential contributed by this face is

    C_f(h) = (h_1+h_2+h_3)^2 + Σ_{i<j} U_{ij}(h_i+h_j)^2.         (1)

For a private interior option with children u,v the corresponding contribution is h²(1+U_u+U_v). These contributions partition all new vertex and active child edge terms by their new endpoint. Formula (1) is a positive-coefficient quadratic form. For any positive vector η=(η_i) define D_i=(Cη)_i/η_i, where C is the symmetric matrix of (1), so C_ii=1+Σ_{j≠i}U_{ij}, C_ij=1+U_{ij}. Then

    Σ_i D_i h_i² − h^T C h
       = Σ_{i<j} C_ij η_i η_j (h_i/η_i−h_j/η_j)^2 ≥0.           (2)

This is an explicit weighted diagonal majorant, attained when h is proportional to η. In particular η=(1,1,1) gives D_i=3+2Σ_{j≠i}U_{ij}. The factors 3 at each apex and 2 at each adjacent child are therefore justified by exact collision multiplicities, not an assumption of independent walks.

**Theorem A (capped sufficient coupled policy).** Suppose positive finite U_s and state-dependent probabilities p_{s,o} summing to one satisfy p_{s,o}≤1/2 on either apex option and

    Σ_private p_{s,o}² (1+U_u+U_v)
       + Σ_apex p_{s,o}² [3+2(U_u+U_v)] ≤ U_s                   (3)

for every current-two/current-three state. Here u,v are the actual two child states of that option; in particular apex child states are current-three. Then the stationary policy on actual edges has globally square-summable aggregated new vertex throughput from any finite initial collection of current-two/three spokes. From initial weighted potential P=Σ_e U_{s(e)} w_e² the entire subsequent cost Σ_new w_z² is at most P. If (3) is strict at every state then weighted potential decays geometrically under this policy. One may replace the uniform apex coefficient in (3) by any compatible face-local diagonal majorant from (2), but the universal 3/2 majorant is already enough for the example.

Proof. For one layer, sum the exact private and face-apex terms (1), using (2) at each apex (including zero-mass choices). The result is at most Σ_e w_e² times the left side of (3). This proves P_n≥Σ_{z in new layer} w_z²+P_{n+1}. Telescoping bounds the total. With strict state slack put δ=min_s[1−(left side of (3))/U_s]>0. Then P_n≥Σ w_z²+P_{n+1}+δP_n, hence P_{n+1}≤(1−δ)P_n. The argument uses already aggregated masses w_e, so it remains valid if two walks of the same color traverse the same edge repeatedly; each occurrence contributes its expected mass. New vertex cost is aggregated before squaring, not per-roots added after squaring.

There is a useful maximum-mass invariant. If every old edge mass≤M then every new child edge mass≤M: private children carry p w≤M; each apex child combines at most two incident old edges, each with apex probability≤1/2 and mass≤M. Every new vertex mass is ≤3M/2 by the same three-apex collision bound (private ≤M). This holds at every step. In particular if radial edge masses at some layer are ≤1/6, then all subsequent radial new vertices have mass≤1/4, uniformly, independent of the angular color.

For finite U, there is an entirely rational local choice of p. For each option define positive weight W_o=1+U_u+U_v or 3+2(U_u+U_v) respectively. Minimizing Σ W_o p_o² without caps gives p_o proportional to W_o^{-1}. If neither apex exceeds1/2 it remains optimal under caps. Otherwise only one exceeds1/2; clamp that one to1/2 and distribute remaining half proportionally to the other inverse weights. The latter weights sum to positive because at least the second apex exists. No other apex can now exceed1/2, and this is the constrained minimum: strict convexity and KKT (or fix the clamped coordinate, optimize the others by weighted Cauchy, then note the unconstrained minimizing coordinate exceeds the cap). The same recipe gives a valid initial current-one split, with its actual private and apex child types, even though we do not require a current-one supersolution. At min6 current-one has at least two interior choices, so a finite first-step cost always exists if all U states finite.

## 3. Complete coupled nonlinear optimization under a robust capped tail

For a local sector of an edge AB whose opposite CD is the angular edge, let m_z be nonnegative radial ring mass, Σ m_z=1, m_z≤1/2. At the initial layer the radial flow has mass m_z on each A-z and B-z, both current-two, and the angular flow has scaled mass q≥0 on CD, current-one. Allow all private interior and apex choices at every subsequent layer; aggregate per-color masses on shared actual vertices and edges. Each color may have a different occurrence-specific splitting rule; its rule is independent of previous walk history conditional on the current actual edge, which suffices to realize every aggregate mass-conservation assignment. The exact mass flow for each color is the nonnegative linear system: for every old edge sum outgoing route masses equals incoming edge mass; each route contributes its mass to its new vertex and to both child edges. Hence on any finite prefix the variables are bounded and form a compact polytope, including the initial m,q if q is bounded. Let r_v,a_v be radial and q-scaled angular aggregate throughputs at new vertices.

Use the exact conjugate G from #1544/FLW,

    G(x,y)=sup_{h≥0}[x h+y atan(sinh h)−log cosh h],
                          x∈[0,1], y≥0.

For x>1 the value is infinity, so admissible finite-cost flows must satisfy r_v≤1/2. At x=1 use the finite limit log2+π y/2. Define the objective

    J(q,m,flows) = Σ_{z initial ring} G(2m_z,q I_{z=C,D})
                    + Σ_{new vertices v} G(2r_v,2a_v) − πq.      (4)

This combines **all** shared vertices, including overlaps of radial routes with each other and with angular, by subtracting each disk area exactly once. Fixed-area convex conjugate G is continuous and convex on each bounded closed domain x∈[0,1], y≥0 as established in #1544. In particular it is at least H(x) and at least K(y).

For any finite value in (4), radial and scaled angular throughputs are square summable. Indeed G≥H(2r)≥2r². Each K(2a) is bounded by the total nonnegative sum, so every a is bounded (K(y)→∞). The compact-interval positive quadratic lower bound for K from #1544 then gives Σ a²<∞. For q>0 unscale the angular flow by q to satisfy FLW Lemma6.2; each actual radial per-edge continuation is obtained with the common radial occurrence rule, and its expected masses are controlled by the aggregate. By the arbitrary-splitting and shared-vertex version of Lemma6.2, using #1528's minimum-six layer geometry and real turn winding, the same displacement inequalities as before hold with aggregate throughputs. Add q times the angular inequality to the radial one and subtract the total disk area (≤annulus width). Every old endpoint has coefficient G(2m,qI) and every new shared vertex G(2r,2a). Thus J<0 for q>0 implies |Ω|<π. Conversely J<0 is exactly a strict certificate in this full coupled log-annulus per-disk-conjugate class. This is still an equivalence for existence of a certificate, not for actual geometricity.

**Theorem B (exact convex finite approximation with capped tail).** If Theorem A holds on all current-two/three states, the infimum of (4) in the full coupled apex/interior class is attained and can be bracketed by convergent finite convex optimization problems with explicit O(1/n) truncation gap. It is sufficient to restrict q to a finite interval [0,k+2] for strict negativity, where k is the number of first angular route choices. If every local sector has a negative minimum, the signed turn theorem of #1528 gives the ordinary unique full-turn metric. Strict success or strict positive failure of this conjugate class can thus in principle be certified by finite rational interval calculations; equality is not a termination assertion.

Proof. The first angular split has at most k new vertices, with angular masses summing to q. At each of them use the test ψ=π/3 (h fixed by cos ψ=1/2) to obtain G(2r,2a)≥2a π/3−log2. At the two old endpoints use G(2m,q)≥q π/3−log2. All other terms are nonnegative. Thus J≥(π/3)q−(k+2)log2, uniformly positive for q≥k+2. At q=0, Σ H(2m_z)≥2/d_e>0. Compact q range suffices for negativity and coercivity gives full attainment if a finite candidate exists.

A finite candidate exists: take uniform radial m_z=1/d_e≤1/6 and any bounded q, the finite first angular split then apply Theorem A's capped policy separately to each color. The radial cap guarantees r_v≤1/4; both total square costs are finite by Theorem A. For every r≤1/4 and a≥0, split the area subtraction into radial share λ=3/4 and angular share 1/4:

    G(2r,2a) ≤ (3/4) H(8r/3) + (1/4) K(8a)
              ≤ (136/45) r² + 8a².                              (5)

Here 8r/3≤2/3, H(x)≤x²κ(x)/2 with κ(2/3)=17/15, and K(y)≤y²/2. This correctly combines the costs at overlapping vertices and proves finiteness. More generally any terminal layer whose aggregate radial edge masses are ≤1/6 admits an infinite tail satisfying (5) with cost ≤(136/45)P_R+8P_A for the two aggregate potentials P_R,P_A.

For unrestricted infimum bracketing, first fix a rational nonnegative upper bound B0 from a finite q=0 uniform radial candidate, and choose any rational Q>B0+k+2. Coercivity above gives J>q−(k+2)>B0 whenever q>Q, so the unrestricted infimum is attained on q∈[0,Q]. For the strict-negativity test alone, Q=k+2 suffices. For n≥1, minimize the exact initial and first n-layer part of (4), requiring r_v≤1/2 on those layers, over the finite linear mass-conservation variables and q∈[0,Q]. This is a compact convex optimization: per-color mass assignments and bounds are linear, G continuous convex and −πq linear. The finite optimum L_n is a lower bound for the full coupled minimum and increases with n. It is bounded above by any fixed feasible infinite cost from the preceding paragraph. Let B be a uniform upper bound on the **nonnegative conjugate sum** of the finite-horizon minimizers, obtained by taking such a fixed cost and adding πQ. We may use explicit rational B from a simple uniform-radial q=0 candidate, (5), and π<22/7. Then G≥K(2a)≥a−1 (test ψ=π/4), so a≤B+1. Simultaneously H(2r)≥2r² and K(2a)≥2a²/[1+4(B+1)^2]. Since G≥max(H,K)≥(H+K)/2, summing gives

    Σ_{j=1}^n Σ_{v in layer j}(r_v²+a_v²) ≤ B[1+4(B+1)^2] = C.

Select a layer j≤n with corresponding sum ≤C/n. Every child edge from this layer has exactly one new endpoint, and the sum of masses of child edges incident to a given new vertex is exactly twice the aggregate vertex mass, for each color. Therefore the sum of squared child-edge masses at that vertex is at most four times its squared vertex mass. The aggregate terminal potentials obey P_R+P_A≤4Umax C/n, and the largest terminal radial edge mass is ≤2 sqrt(C/n). For n sufficiently large this is strictly less than1/6. Truncate the finite minimizer after this layer, deleting nonnegative later terms and preserving the initial q,m. Append the stationary capped tail. By (5) the added cost is ≤8(P_R+P_A)≤32 Umax C/n. Thus

    L_n ≤ inf J ≤ L_n + 32 Umax C/n                              (6)

for all sufficiently large n. This gives an explicit convergence guarantee even when the best finite-prefix choices are not state stationary.

The full infimum is attained. Take a sequence of finite-prefix optima and a diagonal subsequence of all flow variables at each fixed layer; each such finite collection is bounded (total edge mass doubles each replacement layer, initial root masses bounded). Conservation and radial cap survive the limit, and continuous finite-prefix conjugate sums are bounded by the limit of the increasing L_n plus πq. Hence the limiting infinite cost attains the lower bound, using (6). Alternatively the tail construction yields approximating feasible infinite flows. For finite rational certificates, the finite linear feasible polytope is rational (q,m and route masses); rational points are dense including boundary faces. G is effectively uniformly continuous on the bounded compact domain, from its explicit formula and the x=1 endpoint bounds as in #1544. Subdivision or certified interval bounds bracket L_n, while rational feasible approximants of the selected prefix retain the strict terminal mass threshold for sufficiently large n; append the rational capped policy or rationally approximate a strict one. This proves the strict-sign convergence claim, not a polynomial runtime theorem. The actual U witnesses below are rational.

## 4. Actual nine-cell capped potential and six strict turns

Use the exact raw nonidentity face pairing of #1494 and #1550: base face records

    (2,1,0,2,(3,2,0,1))
    (1,1,2,0,(1,0,2,3))
    (0,0,2,2,(2,3,1,0))
    (1,0,2,3,(3,2,0,1))
    (0,3,1,3,(0,2,1,3))
    (1,2,0,1,(0,2,1,3))

lifted to three sheets with shifts (-1,2,2,2,0,1) mod3. Its connected genus4 link, unreversed ordered edge circuits, and degrees (24,6,6,6,6,6) are actual. Number paired current-two states by sorting canonical minimum face-slot codes of their actual face mates, with local code 12t+3f+r and faceEdge arrays [3,4,5],[3,2,1],[4,2,0],[5,1,0]. Number current-three states by 54+6t+j in physical edge order (01,02,03,23,13,12). The cyclic actual option reconstruction described in §2 yields precisely 108 states with 1134 total choices (including two apex choices each). In denominator100, the exact rational positive U vector has numerator list

[20,262,191,20,191,262,262,191,20,191,262,20,20,20,141,20,141,20,20,191,262,20,141,20,20,262,191,191,262,20,20,141,20,262,191,20,191,262,20,20,191,262,20,141,20,191,262,20,20,141,20,191,262,20,22,1565,1371,22,1565,1371,1178,21,986,20,21,986,21,986,1178,21,986,20,22,1565,1371,22,1565,1371,1178,21,986,20,21,986,21,986,1178,21,986,20,22,1565,1371,22,1565,1371,1178,21,986,20,21,986,21,986,1178,21,986,20]

At every state compute inverse weights of (3), clamp the unique apex probability exceeding1/2 when necessary, and renormalize the remaining half proportionally. The exact Fraction replay verifies every state has absolute strict slack at least1/100 and both apex probabilities≤1/2. Thus all 108 coupled interval types admit finite aggregate square throughput, even though 24 of the 54 current-two states had infinite private energy. This includes the genuine four forced cycles of #1550. Uniform radial masses give admissible finite coupled mixed entropy costs at all local sectors of both previously radial-impossible owner rings1 and3, and indeed at all owner rings.

The actual geometric layer replay independently constructs the initial low-edge star from its physical model labels, follows full raw face permutations to attach the next tetrahedra and complete each old edge path, validates edge owner and interval types, simplicial spherical boundaries and vertex links, reconstructs the actual current-two and current-three child state for every option and verifies the precise collision multiplicities. For owner1 its first and second expansions have 222 and 6612 cells, respectively; maximum number of old choices using a new vertex is exactly3 and using an actual child edge exactly2, with 18 genuine min6 r=1 flips. The same physical layer construction is used for owner3 in the turn replay. No abstract supplied graph is substituted for actual lifted face pairing.

For six specific local turns, namely ring sectors i=1,3,5 in each degree-six owner ring1 and owner ring3, a fully exact rational two-layer coupled prefix yields a strict bound. To fix indexing, the ring traversal starts at its first encountered local edge occurrence (scan model cell then physical slot) and its first incident face. The sector i lies between initial actual ring vertices numbered 2+i and 2+(i+1 mod6), with central lifted endpoints numbered A=0,B=1. Choose

    q=886/1000;
    m_z=64/1000 at the two angular endpoints,
        218/1000 at the other four ring vertices.

These masses sum to one. For every old boundary edge and each color, use the rational inverse-weight policy with the apex half-cap, computed from U and the actual two child types, including angular current-one initial options. Form the exact two-layer aggregate throughputs, adding all collisions before evaluating costs. For all new prefix vertices the exact replay verifies 2(r_v+a_v)<21/100. Since atan(sinh h)≤h for h≥0 (derivative sech h≤1, equality at0), the exact prefix conjugate obeys G(2r,2a)≤H(2(r+a))≤Hbar(2(r+a)), with Hbar(x)=x²κ(x)/2. For old ring endpoints use the split bound from #1544 with θ=81/100 angular share:

    G(2m,q) ≤ (1−θ) Hbar(2m/(1−θ)) + θ K_upper(q/θ).

Here K_upper is the rational arctangent upper/logarithm lower construction of #1544 (40-term alternating arctangent, 60 positive log terms after standard reductions). The two endpoints satisfy 2m<1−θ. Other old ring vertices contribute Hbar(2m). At the terminal layer all radial edge masses are strictly below1/6. Thus append the stationary capped tail using (5); with terminal weighted potentials P_R,P_A, tail cost ≤(136/45)P_R+8P_A. The full exact rational bound for each of the six turns is

    [old endpoint upper + two-layer combined prefix upper
       + (136/45)P_R+8P_A]/q < 11/4 < π.

The companion replay asserts the strict inequality for all six actual ring positions directly, with no floating-point evaluation. It uses the exact actual shared vertex/edge aggregate, not an independence approximation. Under #1550, every one of these turns had no admissible finite private radial flow, since each of the two rings had zero eligible private radial positions. Therefore these exact turn inequalities are a genuine strict enlargement of the previous certificate class on the actual obstructed carrier. The other six alternating turns on these rings are not claimed strictly below π by this new proof. Finite coupled energy alone is not a strict-turn theorem and cannot be used to claim a new complete geometric realization.



## 追加锚（本行以下为增补区）
