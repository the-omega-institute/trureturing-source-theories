# Exact nonlinear face-phase turn optimization and a genuine strict separation

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent complete mathematical, primary-source and exact replay review passed. Companion [experiments PR #4144](https://github.com/the-omega-institute/trureturing-experiments/pull/4144), commit `009d32f33f35b999b2e2afac7165c41c8f0e2203`, reconstructs the actual 18-cell min6 carrier, exact 108 states and 564 transitions, all actual links and turn bounds, and a strict exclusion of the entire previous nonendpoint quadratic-turn estimate. Latest protected trureturing dev at deposit `902b708728126bd11b9f3c55b74b28a16379d185`, source-theories dev `eeffad26a02f878e2b7a358d3f883cf316c37346`. This contribution credits FLW's mixed endpoint conjugate, proves the full adaptive nonlinear private-detour optimization and finite certification, and gives scoped genuine ordinary full-turn existence, not unrestricted CFMP or complete native Lean.

## 1. Main theorem and scope

The protected ActualCornerTransport supplier (blob 14d2b01d4f8737e8598b801f53dfcc444a1c25a8; actual protected trureturing commit 9f935ce707baa16b1e2e0c1f7ef07144c3e6414c) gives the actual paired model-face slots, their edge rings and other two slots in each face. The protected source-theories #1538 CFMP_FacePhaseBellman.md (blob 9dc7f068aa88ba41398b8a4127798db334b99b2d, fetched from dev) proves the quadratic Bellman energy theorem and a particular disjoint turn certificate using no radial endpoint mass. Source #1528 CFMP_GoodSpokeExpansion.md proves the min-six expanding-ball repair and signed-turn implication. The latest trureturing-books commit 811d619737c42b837f1c6dd2ba9a6da68d7efe02 was checked for overlap; no indexed CFMP-specific result was returned. Primary Feng–Lin–Wu (arXiv:2612.24869v1, §§5–7) gives the log-annulus and mixed endpoint conjugate G, as well as the general min-seven geometric theorem. Here the new results are the exact nonlinear optimization of the adaptive private interior detour class, its finite rational approximation and a genuine strict separation from #1538's no-endpoint bound. The method addresses the stronger combinatorial criterion direction of Feng–Lin Question 10.4 (arXiv:2610.25217v1); it does not resolve unrestricted min-six (which has counterexamples in Feng–Lin v3), nor optimize over all possible coupled or apex-using continuation flows. We do not claim historical priority beyond the explicit project methods compared.

Let a genuine compact truncated tetrahedral face pairing have circular edge circuits fixing endpoints individually, negative-Euler-characteristic connected vertex-link components, and minimum edge degree six. Use #1528's genuine layer topology and #1538's actual states s, ring R_e, and options Z_s with two children ch(z). A private detour continuation uses only new interior path vertices, after a permitted first angular choice which may use a first-layer apex and then a current-three interior detour. All child edges are actual occurrences; equal projected owner labels do not identify lifted descendants.

**Theorem A (exact nonlinear Bellman).** Fix a mass upper bound M>0 and a continuous convex cost c:[0,M]→[0,∞) with c(0)=0 and constants 0<a≤b<∞ such that a w²≤c(w)≤b w². Let D_s(w) be the infimum total cost at all future chosen new vertices of a current-two edge carrying mass w, using arbitrary history-dependent private interior-only detours. Then D_s(0)=0; for w>0, D_s(w) is finite iff the quadratic energy E_s^* of #1538 is finite. On the finite states, after omitting choices with an infinite child, D_s is continuous and convex and is the increasing limit of the exact finite-horizon Bellman values

    D_s^(0)(w)=0,
    D_s^(n+1)(w)=min_{w_z≥0, Σ_z w_z=w} Σ_{z∈Z_s}
      [c(w_z)+D_{z_1}^(n)(w_z)+D_{z_2}^(n)(w_z)].                 (1)

The infimum is attained by an admissible adaptive splitting flow. Equivalently D is the least nonnegative extended fixed point of (1) on the permitted finite-state subsystem. A mass-dependent optimal stationary choice can be made at each state and mass. If U is a finite quadratic supersolution on this subsystem and Umax=max U_s, then for every n≥1,

    D_s^(n)(w) ≤ D_s(w) ≤ [1+2b Umax/(a n)] D_s^(n)(w).           (2)

Moreover the upper bound is constructive: take an optimal finite n-layer flow, select a layer j≤n with smallest sum of squared new-vertex throughput, truncate after that layer, and append the stationary quadratic U-policy. For fixed finite n, replace elementary costs and split proportions by certified rational intervals and rational flows. As n grows these furnish arbitrary-precision upper and lower certificates, uniformly for w∈[0,M]. This is not a mere quadratic majorant, since it optimizes the exact convex per-vertex cost.

**Theorem B (exact strict-turn certificate in the private disjoint class).** For a local tetrahedral sector around AB with opposite edge CD, allow an arbitrary common probability mass m_z on every initial ring state z (including the positions C,D). Require 0≤m_z≤1/2 and Σ m_z=1. A positive mass may be used only if both radial current-two child states have finite quadratic energy. Allow angular first interior choices or the two first-layer apices followed by a private current-three interior detour (these exact choices are those of #1538), and then private current-two continuations. If no angular option has finite cost, no finite positive-q certificate of this class is possible.

Define the scalar conjugates (all natural logarithms)

    H(x)=x artanh(x)+1/2 log(1−x²), 0≤x<1;  H(1)=log 2,
    K(y)=y atan(y)−1/2 log(1+y²), y≥0,
    G(x,y)=sup_{h≥0}[x h+y atan(sinh h)−log cosh h],
                          0≤x≤1, y≥0.                            (3)

The radial current-two optimal cost R_s(m) is Theorem A with c(w)=H(2w), M=1/2. The angular current-two optimal cost T_s(v) is Theorem A with c(w)=K(2w) on a bounded interval v≤M; the angular flow starts with mass v=q, which scales the original probability by q. Let A_NL(t,j;q) denote the minimum total angular new-vertex cost for the actual current-one initial edge (t,j) with total mass q, including the two possible first-layer apex branches, and current-three intermediate costs. Explicitly, a current-three option has cost c(w)+T_{u}(w)+T_{v}(w) with other two actual states u,v; a current-one interior option has the same form, while an apex option has cost c(w) plus the two current-three optimal costs at mass w. Each first branch is minimized over a simplex as in (1). These costs omit the two old angular endpoints C,D.

Write I_z=1 at the two positions C,D and 0 elsewhere. Define the exact gap

    J(q,m)=A_NL(CD;q)
       + Σ_{z∈R_e} [G(2m_z,q I_z)+R_{z_1}(m_z)+R_{z_2}(m_z)]
       −π q .                                                     (4)

Then the best strict certificate obtainable from the displacement inequalities and their per-disk exact conjugates in this private disjoint class is equivalent to

    min_{q≥0, m admissible} J(q,m)<0.                              (5)

For q>0 with J<0, the actual turn Ω obeys |Ω|<π. The finite-dimensional minimum in (5) is attained, is a convex optimization, and q may be restricted to [0,k+2] for the negativity test, where k is the number of angular first choices allowed (at most the degree of CD minus two). The objective at q=0 is strictly positive. Theorem A, compact finite simplexes, elementary rational interval enclosures and rational split probabilities give a convergent two-sided certificate computation. Thus strict success or strict failure (minimum positive), as opposed to the equality case, can be recognized by finite rational comparisons if the finite-state set is determined. This statement is iff for the specified conjugate-certificate class, not iff for ordinary metric existence or actual turn bound. If every local sector has a negative gap, #1528's genuine signed-turn theorem yields a unique ordinary full-turn hyperideal realization.

**Theorem C (strict enlargement on an actual carrier).** Section 5 gives an actual new connected oriented 18-cell minimum-six carrier with degrees [10,10,18,8,12,6,8,10,6,6,6,8] and vertex-link genera 3,2,2,3. No data U and masses in the #1538 nonendpoint sufficient condition can certify one of its actual degree-six sectors, even if all quadratic conjugate corrections are removed. In contrast the new mixed endpoint certificate establishes every turn strictly less than π by exact rational inequalities. Thus the theorem gives more than a numerical reoptimization of previous heuristic choices: it certifies a genuine full-turn metric on a carrier strictly outside the entire earlier sufficient bound.

## 2. Nonlinear Bellman proof, attainment and tail

For a current-two edge of mass w, split its expected mass at each eligible new vertex into w_z. The two child edges each carry exactly w_z; their occurrences are distinct. By #1538 §2 and #1528's actual expanding-ball topology, interior vertices are private to their respective old edges, whereas each child edge has a new endpoint. All active descendant edges remain distinct, even when local quotient labels repeat. Hence total convex per-vertex cost is the sum of independent child costs. Any history-dependent splitting aggregates to these mass variables; minimizing over all mass splits and independently over disjoint descendants gives exactly (1). Conversely any family of such splits is realized by sampling according to w_z/w when w>0, and any rule when w=0.

For fixed finite horizon the feasible set can be expressed either as recursive finite simplexes or as the nonnegative mass variables on a finite branching tree with linear parent conservation and repeated child mass. It is compact, and the sum of continuous convex costs attains its minimum. The value is convex in the incoming mass, because the mass flows for two inputs can be convexly mixed; the conservation constraints are linear and costs convex. The all-zero policy is feasible at mass zero. The finite horizon values are monotone in n (delete the terminal layer), and the lower quadratic bound shows every infinite-cost-minimizing candidate costs at least a w² E_s^*. Conversely, the optimal quadratic flow on the finite states (or the stationary U-policy) has total nonlinear cost ≤b w² E_s^* (or b w² U_s). Consequently finiteness sets coincide exactly for positive mass. Any finite-cost flow uses only options with finite children at positive mass. We henceforth restrict to these options on that finite subsystem, omitting zero-mass unavailable branches.

There is a direct attainment argument. The infinite branching tree has countably many possible lifted vertices, with finitely many choices per edge. Mass variables lie in [0,w]. Extend each finite optimum to the entire tree using arbitrary feasible splits beyond its horizon, and take a diagonal subsequence converging in each finitely many coordinates. The limiting mass flow satisfies all conservation equalities and each partial cost bounded by the increasing finite horizon limit. Hence the limiting total cost is at most that limit. Every infinite flow costs at least every finite-horizon minimum. The value equals their limit and is attained. Passing to a diagonal subsequence of first splits or using the attained optimal flow proves the fixed-point equality. Monotonic iteration from zero gives least nonnegative fixed value on the finite subsystem. At any finite state and mass choose a minimizer of the one-step objective with the exact child costs; its existence follows from continuity below. Along the resulting mass-dependent policy, summing the Bellman equalities through n layers yields total cost plus remaining nonnegative child potential equal to the initial value. Thus this policy attains the optimum; this assertion is pointwise and needs no measurability demand on a continuous input distribution, since each rooted flow has countably many realized decision nodes.

For the explicit uniform tail, let S_j be the sum of squared new-vertex masses in layer j of an optimal n-layer flow. Then a Σ_{j=1}^n S_j≤D_s^(n)(w). Pick j with S_j≤D_s^(n)(w)/(a n). Each chosen new vertex in that layer produces exactly two distinct child edges of its own mass. The sum of squared masses of the active next edges is thus 2S_j. Append the stationary quadratic U-policy to these edges; its nonlinear remaining cost is ≤ b Umax·2S_j. Because costs are nonnegative, the truncated prefix cost is at most D_s^(n)(w). This proves (2), including w=0. Together with the upper bound b M² Umax it gives uniform additive convergence O(1/n). The same argument for a finite first angular enrichment starts after at most two layers, or use the already uniform current-two convergence in the finitely many first-step simplex minimizations. Finite-horizon continuity follows by parameterizing each split by normalized proportions on a fixed product of simplexes: the objective depends continuously on w, and the minimum over the fixed compact parameter set is continuous. Uniform convergence proves continuity of the exact value, including at endpoint masses.

Finiteness sets can be determined in principle without guessing infinite states. For each subset of finitely many states, restrict to options with both children in it. Test for positive strict rational supersolution of the quadratic harmonic map; equivalently positive real strict supersolution (by continuous rational approximation). The real strict inequalities are polynomial after multiplying the strictly positive denominators, so finite exact real-closed-field decision suffices. The union of all successful subsets is the set of finite states by #1538. This is a theoretical finite test, not asserted to be an efficient algorithm.

## 3. Exact conjugate and convex gap

The log-annulus geometry uses h≥0 and ψ=atan(sinh h)∈[0,π/2), f(h)=log cosh h=−log cos ψ. For each radial new vertex with mass w its coefficient is 2w h; for angular new vertex of q-scaled mass v it is 2v ψ; for an old ring endpoint of mass m_z it is 2m_z h+q I_z ψ. Subtracting f and maximizing over h gives respectively H(2w), K(2v), G(2m_z,q I_z). For H, derivative is x−tanh h, giving the expression for x<1 and finite limiting sup log2 at x=1. For K, maximize y ψ+log cos ψ; derivative y−tan ψ gives ψ=atan y and the formula. G is the support supremum of affine functions of x,y, hence convex. If x≤1,y≥0, it is bounded by H(x)+π y/2. It is continuous on x<1 by convexity in the interior together with the explicit optimizer (or direct local coercivity); continuity at x=1 follows from the upper bound and the lower test at any fixed large h, noting G(1,y)=log2+π y/2. On y=0 continuity also follows from the uniform Lipschitz bound |G(x,y)−G(x,y')|≤π|y−y'|/2. At x=0 it follows from the same optimizer and coercivity. For x<1,y≥0, writing r=tanh h, the unique maximum is at

    r=(x+y sqrt(1+y²−x²))/(1+y²),

with r∈[0,1). Indeed derivative x+y sech h−tanh h vanishes there and strictly decreases for h≥0; the positive root obeys r≥x and hence solves the unsquared equation. This explicit formula together with endpoint limits proves effective scalar enclosures using rational square-root, log and arctangent bounds.

The power series H(x)=Σ_{j≥1} x^(2j)/(2j(2j−1)) has nonnegative coefficients and converges at1 to log2. Thus on [0,1/2],

    2w² ≤ H(2w) ≤ 4 log2 · w².                                    (6)

For K, since K'(y)=atan y, on 0≤v≤M, integrating t/(1+4M²)≤atan t≤t for 0≤t≤2M gives

    2 v²/(1+4M²) ≤ K(2v) ≤ 2v².                                 (7)

Both costs are convex and continuous on their intervals. Theorem A therefore applies exactly to both, with uniform tail bounds on every bounded q interval. At q=0 use zero angular mass and zero cost. The first finite angular choices and their current-three child costs obey the same homogeneous mass conservation and convex minimization; therefore A_NL is convex continuous in q. Similarly the R_s functions are continuous convex on [0,1/2]. Formula (4) is a sum of convex functions of affine coordinates, less a linear term; hence convex and continuous on its admissible closed mass simplex intersected with the box. If that simplex is empty no finite certificate exists. Positive radial mass at an infinite state is impossible by (6) and Theorem A; positive q at an angular branch with no finite option is impossible by (7). These exclusions are exact.

For coercivity, put h0 such that ψ(h0)=π/3, hence f(h0)=log2. Every first angular chosen-vertex term K(2v_z) is at least 2v_z π/3−log2, even if v_z=0. There are k such choices and Σ v_z=q. Each of the two endpoints contributes G(2m_z,q)≥q π/3−log2, since its radial coefficient is nonnegative. Other conjugates are nonnegative. Thus

    J(q,m) ≥ (π/3) q − (k+2) log2.

Since π/3>1 and log2<1, J is strictly positive at q≥k+2 and tends uniformly to infinity. It is positive at q=0 by Σ H(2m)≥2Σm²≥2/d_e. A global negative minimum, if any, is attained with q>0 and q<k+2; the whole unrestricted minimum is attained by coercivity. For the negativity decision it is sufficient to restrict to the compact q interval [0,k+2].

The uniform finite-horizon lower and constructive upper from §2 (including the finitely many first angular enrichments) converge uniformly on this compact set. The scalar functions in (3) have effective rational interval approximations, including continuous boundary limits at x=1. For example H near1 is bounded by its positive power series or the explicit log formula, and G near1 by H(x)+πy/2 above and the fixed test at arbitrarily large rational h below; these converge uniformly for y in a bounded interval. For each finite horizon the cost is a continuous elementary function of a finite collection of bounded split proportions, q and m on compact rational simplexes, with effective uniform continuity (products of proportions followed by the explicit scalar functions). Subdividing those rational simplexes with verified interval or modulus estimates gives certified lower and upper bounds on finite-horizon minima; rational split proportions approximate any minimizing configuration by continuity. Restricting m to the rational polytope defined by Σm=1, 0≤m≤1/2 and finitely many zero coordinates preserves rational density, including its lower-dimensional cases. For upper certificates append the stationary rational U-policy as in (2), using certified bound on its remaining cost instead of representing infinitely many splits. The uniform tail controls the error. Thus the strict negative and strict positive signs can be certified, and equality is deliberately not included in this termination assertion.

## 4. Geometric justification of the exact class

Start with the actual star of AB. All initial radial spokes from A or B to the ring states z are distinct boundary edges, and the angular edge CD is another distinct boundary edge of current valence one. The two radial spokes to every z have current valence two with centers at the actual other face slots ch(z), including z=C,D. Choose only private interior continuation moves for the radial spokes. The angular first choice may use either actual first-layer apex (whose two children have current valence three in the neighboring tetra) or an interior vertex, as in #1538. No radial first interior can coincide with an angular first apex or angular first interior. All later used vertices are private to distinct old active edges. Hence all new angular/radial vertices are pairwise disjoint; the only shared old endpoints are C,D, intentionally retained through G. No assumption of disjoint projected arcs is made, only disjoint lifted vertices in the actual layered balls. The geometry and quad homotopies through the minimum-six r=1 flip are those already proved in #1528; no new topology assumption is added.

Every finite-cost flow has square-summable new vertex masses by (6),(7). By the arbitrary-splitting displacement argument in FLW Lemma6.2 (arXiv:2612.24869v1), using the genuine actual layers supplied by #1528, the angular estimate is |Ω|≤ψ_C+ψ_D+2Σ b_v ψ_v, and each pair of radial paths A-z, B-z bounds the annulus width L by the sum of their radial displacements. Multiply each pair by m_z and sum to give L≤2Σ m_z h_z+2Σ w_v h_v. The late-layer displacement terms vanish by Cauchy–Schwarz against square-summable new disk sizes, exactly as in FLW Lemma6.2; the edge-new-endpoint property is supplied by the private detours. Multiply the angular bound by q, substitute v=q b_v, add the radial bound, and subtract L≥Σ f(h). Because the new vertex sets are disjoint, every used disk's area is subtracted at most once. At shared old endpoints use the combined linear form, not two separate area terms. The exact per-disk conjugate inequalities then give

    q |Ω| ≤ A_NL(CD;q) + Σ_z [G(2m_z,q I_z)+R_{z_1}(m_z)+R_{z_2}(m_z)].

Here the right is obtained by independently selecting the attaining optimal flows, which is allowed precisely because of the disjoint lifted descendants. (The left is q times the absolute turn.) The positive-q gap is negative iff the right divided by q is less than π. Conversely, for this class of displacement/conjugate bounds, any permitted flows produce costs at least the individually minimized ones by Theorem A and the first-step optimization, so existence of any strict certificate is equivalent to (5). Infinite-cost flows cannot give a strict finite certificate. This does not assert that the supremum over actual disk geometries attains these separate conjugates simultaneously.

If the certificate holds for every local sector, the real turns around each oriented edge ring sum to 2π by #1528 and FLW Prop4.1. The bound in (−π,π) identifies each real turn with the signed directed truncation-foot angle; a collinear foot triangle would give a π angle and violates the bound. The signed Gauss–Bonnet argument of FLW Prop7.1/Lemma7.2 with the actual min-six layer repair then proves no reversed triangle, all turns positive, and ordinary genuine hyperideal tetrahedra. Shared lateral faces glue by their three lengths and right-angled hexagon uniqueness; the actual triangulation is geometric with exact full-turn sums. Global convex co-volume and strict ordinary Hessian yield uniqueness among positive generalized roots (FLW Prop2.1 and Luo–Yang). For nonorientable carriers use the orientation double cover, and descend the invariant unique lengths.

## 5. Exact literal 18-cell strict separation

Pair nine plus and nine minus tetrahedra, face f with the same label and the identity vertex map from plus i to minus p_f(i), inverse in the reverse direction. The permutations are

p0=[0,1,2,3,4,5,6,7,8]
p1=[5,8,0,1,7,6,2,3,4]
p2=[4,7,5,0,1,8,3,6,2]
p3=[8,6,4,2,3,0,7,1,5]

The genuine connected dual and each actual circular edge circuit are reconstructed directly from raw face permutations. Opposite orientations on plus/minus cells give orientability and all returns fix ordered edge endpoints separately. In physical edge order (01,02,03,23,13,12), owners indexed at first occurrence have degrees [10,10,18,8,12,6,8,10,6,6,6,8]. All four vertex links are connected: their (V,E,F) are (5,27,18),(7,27,18),(7,27,18),(5,27,18), giving genera 3,2,2,3. The link vertices are the actual quotient edge ends. The exact replay verifies all first layers and a second layer of a degree-six star; these are checks of actual face/slot incidences, spherical boundary, new edge current valence, private path child-state identities and r=1 flips.

Number the 108 paired-face slots by plus-face index 12i+3f+r in the actual faceEdge order [3,4,5], [3,2,1], [4,2,0], [5,1,0]. The exact state options are reconstructed by #1538's cyclic exclusion. The rational strict supersolution U has denominator 1000 and numerator list

[782,375,2073,1107,202,597,408,194,643,3725,512,642,495,356,2391,573,200,567,386,203,946,1853,501,704,764,2020,2423,981,199,579,3666,203,681,1864,522,681,489,365,2212,567,212,976,411,202,632,1870,763,669,496,365,2442,568,212,903,395,213,832,3793,768,645,834,1882,2163,969,200,579,4197,202,809,3419,499,632,714,357,2432,962,199,982,396,198,845,1861,717,665,491,353,2214,543,207,976,384,199,924,2081,768,655,516,1894,2140,576,199,594,4007,202,670,2166,512,551]

At all 108 states, U_s Σ_{z∈Z_s} 1/(1+U_{z_1}+U_{z_2})≥1+1/500, with 564 choices total. Hence use the rational probability p_sz proportional to 1/(1+U_z1+U_z2) and its certified square-energy bound U_s. Let Q(t,j) and A(t,j) be the previous finite angular harmonic costs (current-three intermediate and first current-one enrichment), computed at U as in #1538. K(2v)≤2v² yields a permitted angular contribution ≤2q² A(t,j).

**Entire prior bound fails.** Starting from L^0=0, compute 100 steps

    L_s^(n+1)= floor(10000 F_s(L^n))/10000.

These are exact rationals, increase and are lower bounds to E^* by monotonicity. Every finite U must dominate E^* and thus L=L^100. All first angular harmonic costs are increasing functions of these potentials; let A_L be their values at L, with inaccessible current-three choices omitted. Consider local sector index 70=6·11+4, owner 9 of degree six. The angular edge is its opposite local slot (physical slot order above). Let W_L be Σ 1/(1+L_{z_1}+L_{z_2}) over the four ring states excluding the two angular endpoints. For every permissible prior radial mass vector and every finite supersolution U, #1538's B is at least 2Σ m_z²(1+L_{z_1}+L_{z_2})≥2/W_L by weighted Cauchy. Its angular A≥A_L. Thus its squared turn bound is at least

    8 (1+2 A_L)/W_L > 99/10 > (22/7)² > π².

The strict inequalities are exact rational replay assertions. This excludes every previous nonendpoint bound, not just a selected mass heuristic, and even the formally improved version dropping the corrections κ−1 and Hbar's quartic tail. It does not assert that all no-endpoint exact nonlinear certificates fail; the comparison is precisely with the earlier quadratic-angular certificate.

**New fully rational turn upper certificate.** It is unnecessary to compute the full nonlinear optimum to certify a negative (4). For each initial radial spoke at state s of mass m, use the stationary U-policy, whose every new throughput is at most m pmax_s, where pmax_s=max_z p_sz. With κ(x)=1+x²/[6(1−x²)] and Hbar(x)=x²κ(x)/2, the entropy series gives

    R_s(m) ≤ 2m² U_s κ(2m pmax_s),        0≤m<1/2.

For any θ∈(0,1) with x<1−θ, split the subtracted area cost in G's defining supremum into fractions 1−θ and θ. The supremum of the sum is at most the sum of suprema:

    G(x,y) ≤ (1−θ) H(x/(1−θ)) + θ K(y/θ)
           ≤ (1−θ) Hbar(x/(1−θ)) + θ K_upper(y/θ).              (8)

The scalar K_upper uses an exact arctangent upper and logarithm lower. For 0≤x<1, the even number n of alternating arctan terms is a lower bound and its next positive term gives the upper bound. The replay uses n=40. For general x≥0 reduce x≤1/2 directly, x≥2 by atan x=π/2−atan(1/x), otherwise atan x=π/4+atan((x−1)/(x+1)), using oddness for negative arguments. π bounds are from π/4=atan(1/2)+atan(1/3). For a≥1, let r=(a−1)/(a+1); log a≥2Σ_{i=0}^{59} r^(2i+1)/(2i+1), all terms positive. Thus K_upper(x)=x atan_upper(x)−log_lower(1+x²)/2 is rational and ≥K(x). Every used argument obeys the stated ranges.

For 102 sectors, take zero radial endpoint masses and normalize weights 1/(1+U_z1+U_z2) on the other ring states. Their exact squared bounds 4(1+2A) Σ_z [Hbar(2m_z)+Σ_{u∈ch(z)} 2m_z²U_u κ(2m_z pmax_u)] are strictly below 9. This is the earlier disjoint proof with the tighter per-spoke throughput bound instead of a common maximum; its square completion is valid separately per spoke.

For the remaining six sectors use both endpoints and the exact mixed certificate (8). The table entries are local sector index, q numerator over 1000, masses in actual ring traversal order (denominator 10000), and θ fractions in the same order (denominator 100, zero where not an endpoint). The actual ring traversal begins with the first encountered model edge occurrence and its first face in the actual faceEdge array; it alternates through the other incident face at each successive tetra, exactly as the replay.

[70,773,[508,1096,1515,2676,1394,2811],[84,68,0,0,0,0]]
[52,821,[1361,1064,562,2727,1423,2863],[0,70,83,0,0,0]]
[106,830,[1354,2866,546,968,1416,2850],[0,0,83,72,0,0]]
[88,845,[1359,2874,1544,2724,491,1008],[0,0,0,0,85,71]]
[16,840,[468,2863,1537,2712,1415,1005],[86,0,0,0,0,71]]
[34,837,[1348,2853,1532,942,487,2838],[0,0,0,73,85,0]]

Each row sums to one, masses are <1/2, and the two endpoints have 0<θ<1 with 2m<1−θ. The 6 exact rational sums

    [2 q² A + Σ radial spoke upper bounds + Σ endpoint/output upper bounds]/q

are <31/10<π. Hence every one of the 108 turns has a rigorous strict bound. Actual full-turn geometry follows from §4.

The standalone replay reconstructs 108 paired states and 564 private choices directly from the literal permutations, all 108 turn inequalities, all 100 rounded-down Bellman layers, and the actual sphere-layer and link topology. It checks all owner first layers (2448 tetrahedra across 12 expanded spheres, 3600 child-two and 1296 child-three edges), and the selected low-star two expansions (2852 cells, 4112 and 1896 child edges, 14 genuine flips). These finite computations are exact Fraction arithmetic; no numerical approximation is used in any certificate or exclusion. The nonlinear global optimization and geometric consequence are mathematical proof, not a claim that all analytic statements are Lean-formalized.



## 追加锚（本行以下为增补区）
