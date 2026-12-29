# Conductance duality, exact finite-state obstruction and spectral entropy moment for face-phase CFMP

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent mathematical, primary-source and complete exact replay PASS. Companion [experiments PR #4150](https://github.com/the-omega-institute/trureturing-experiments/pull/4150), commit `d94ee82d580c514397cda75bb44510878eba1d90`, reconstructs the actual nine-cell pairing and 54 face states, 486 choices, exact conic/dual classification and strict failure of the entire private nonlinear certificate on the geometric #1494 carrier, plus scalar/moment identities. Protected trureturing dev `902b708728126bd11b9f3c55b74b28a16379d185`, source-theories dev `999e687a1cc186f489d667771c281a8bf244b37b` checked at deposit. This is exact conic primal/dual state theory and its geometric-certificate limitation, not a new CFMP counterexample or a re-count of the prior ordinary existence.

## 1. Actual problem and new conclusion

The actual protected ActualCornerTransport face-slot supplier blob14d2b01d4f8737e8598b801f53dfcc444a1c25a8 and protected source #1538 CFMP_FacePhaseBellman.md blob9dc7f068aa88ba41398b8a4127798db334b99b2d give the finite actual state set S, each ring R_e, the private interior options Z_s, and each option's two actual child slots u,v. The nonlinear mixed endpoint certificate of source #1544 gives exact adaptive H/K turn optimization in this restricted disjoint class; its protected source blob33022a15e642141d3cb6fe5d1d46f5dcdc43a03c and paper proof/replay independently passed. Here we derive an exact convex conic primal/dual theory for identifying all finite states (no exponential enumeration of subsets is required in the mathematical characterization). More importantly, the previously proved geometric nine-cell carrier of protected source #1494 CFMP_OrbitStabilizerSaturation.md (blob811d2c6236d903099d99047197527277897a194d) admits **no** full private disjoint certificate even after all nonlinear and endpoint improvements. We exactly classify its finite and infinite states from its raw nonidentity face pairing, giving a genuine impossibility theorem for this certificate class on a positive full-turn geometric example. Finally we derive the exact quartic spectral moment and optimizer stability of the nonlinear H/K values. This is a structural analysis of what the present strongest private-detour method can and cannot achieve, not a new counterexample to CFMP or a re-count of #1494's ordinary existence.

As in #1538, the degree at least six ensures every current-two state has at least one private interior option before deletions. No assumption of different quotient owner labels is made. The actual lifted private vertices and child edges are distinct, so repetitions enter the finite transition matrices with multiplicity.

## 2. Exact conductance convex program

For any finite nonnegative potential U_s, the quadratic Bellman map is

    F_s(U) = [Σ_{z∈Z_s} (1+U_{u(z)}+U_{v(z)})^(-1)]^(-1).

Write E_s^*=lim_n F^n(0)_s, with extended infinity if no finite cost. For nonnegative conductances x define

    φ(x,y) = (1+1/x+1/y)^(-1) = xy/(xy+x+y)  if x,y>0,
             0 otherwise,
    T_s(x) = Σ_{z∈Z_s} φ(x_u,x_v).

The convention at both zero is continuous since φ≤min(x,y). The parallel conductance is the concave function

    φ(x,y) = min_{a,b,c≥0, a+b+c=1} (x a² + y b² + c²).

For positive x,y this is weighted Cauchy and reciprocal-probability attainment; if either is zero choose all mass on that coefficient. The right is the infimum of affine functions of x,y, proving concavity without a differentiability assumption. It is nondecreasing and lies in [0,1].

**Theorem 1.** The feasible set

    C = {x_s≥0 : x_s ≤ T_s(x) for all s}

is compact convex, and has a coordinatewise greatest element x^*, given exactly by x_s^*=1/E_s^*, with 1/infinity=0. In particular x^* is the unique maximizer of Σ_s x_s over C, and its positive support is exactly the finite state set. The greatest element is also the decreasing fixed-point iteration from x_s^(0)=|Z_s|.

Proof. The defining inequalities are convex hypographs of the continuous concave coordinates T_s. Also x_s≤|Z_s|, hence compactness. If x∈C and x_s>0, some option at s has both child coordinates positive; restrict to the support S_+ and these options. The inequality x_s≤T_s(x) after reciprocation is exactly U_s≥F_s(U) for U_s=1/x_s on that restricted subsystem. The quadratic private Bellman theorem implies E_s^*≤1/x_s, so x_s≤1/E_s^*. Infinite states necessarily have x_s=0. Conversely E^* is the extended fixed point of F, and inverse gives x^*=T(x^*) including all zero cases. Thus x^*∈C and is coordinatewise greatest. Summing proves uniqueness of the maximizer. Starting from k_s=|Z_s|, T(k)≤k and monotonicity gives decreasing iterates tending to a fixed point by continuity. They dominate every x∈C by induction and hence converge to x^*.

This is an exact **second-order cone program**, not only a concave fixed-point interpretation. For each option use auxiliary nonnegative t,a,b,c such that

    t²≤a x_u,   t²≤b x_v,   t²≤c,   a+b+c≤t.

These are rotated second-order cone constraints (the unit factor in the third is constant). A feasible t satisfies t≤φ(x_u,x_v): if t>0 both child coordinates are positive, and divide the three inequalities by the corresponding coefficient to obtain t²(1/x_u+1/x_v+1)≤t. Conversely t≤φ implies such a,b,c by choosing t²/x_u,t²/x_v,t² for positive coordinates; t=0 always feasible with zero auxiliaries. Therefore replace x_s≤T_s(x) by x_s≤Σ_z t_{s,z}. The objective Σx_s is linear. This conic representation determines the greatest element exactly as an optimization problem; numerical tolerance alone does not settle which coordinates are exactly zero.

## 3. Exact strict primal/dual alternative and finite elimination

The homogeneous conductance map

    T0_s(x)=Σ_{z∈Z_s} φ0(x_u,x_v),
    φ0(x,y)=xy/(x+y) if x+y>0, else 0

is likewise nonnegative, continuous, concave and homogeneous. Its elementary identity

    φ0(x,y) = min_{0≤α≤1} (α² x+(1−α)² y)

includes all zero cases. On a subsystem permit only options with both child states still present, and let empty option sums be zero. All states in a nonempty subsystem have finite private quadratic energy **iff** there exists a strictly positive vector x with T0(x)>x coordinatewise. Indeed this is the reciprocal form of #1538's homogeneous strict subeigenvector criterion; alternatively scaling down x by ε>0 gives T(εx)/ε→T0(x) and hence a positive feasible strict conductance (sufficient), while the finite fixed point x^*>0 yields T0(x^*)>T(x^*)=x^* since every state has an enabled positive-child option (necessary).

**Theorem 2 (exact alternative).** Precisely one of:

(A) There exists x>0 with T0(x)>x.

(B) There are y_s≥0, Σ_s y_s=1 and, for each permitted option, real α_{s,z}∈[0,1], with for every t

    Σ_{s,z} y_s (α_{s,z}² · 1_{u(z)=t}
                 +(1−α_{s,z})² · 1_{v(z)=t}) ≤ y_t.             (1)

The same child twice contributes twice, as dictated by the formula. These are actual state weights, not owner averages.

Proof of exclusivity. By the minimum identity, for any x≥0, y·T0(x) is at most the weighted linear expression induced by α. Condition (1) then implies y·(T0(x)−x)≤0. If all coordinates strictly positive in (A), this is impossible because y is nonzero nonnegative.

Proof of exhaustiveness. Normalize x to the simplex Δ by homogeneity. A point x∈Δ with T0(x)−x>0, even if some x_s=0, can be perturbed slightly toward the uniform positive vector, preserving strictness by continuity. Thus failure of (A) is exactly absence of strict positive coordinate surplus on Δ. The set of all vectors z with z_s≤T0_s(x)−x_s for some x∈Δ is convex by concavity and downward closed; compactness of Δ and continuity make it closed. Separation from the open positive orthant gives y≥0 normalized to sum one, with max_{x∈Δ} y·(T0(x)−x)≤0. Indeed any negative coordinate of the separator would be unbounded above on the downward closed set, and its supremum over that set is thus ≤inf over the positive orthant=0. The weighted minimum identity makes this last maximum equal to

    max_{x∈Δ} min_{α∈[0,1]^N}
         Σ_t x_t [Σ_{s,z} y_s(α² 1_{u=t}+(1−α)²1_{v=t})−y_t].

The integrand is continuous, linear (thus concave) in x and convex in α because the coefficients x_t y_s are nonnegative. Both parameter sets are compact convex; the continuous convex-concave minimax theorem therefore interchanges maximum and minimum. After interchange, the maximum over x equals the largest bracket coordinate. Attainment of the minimum follows from compactness of the α cube, proving (1).

Both sides have conic representations. For (A) normalize Σx=1, and maximize surplus δ with x_s+δ≤Σ t_{s,z}, t²≤a x_u, t²≤b x_v, a+b≤t. All positive surplus δ certifies (A) by perturbation as above. For (B) use nonnegative A_{s,z}, B_{s,z}, c_{s,z}, d_{s,z} with A+B=y_s, A²≤c y_s, B²≤d y_s. Require for each t, Σ_{s,z}(c 1_{u=t}+d 1_{v=t})≤y_t. If y_s>0 these are exactly an upper-lift of y_s α²,y_s(1−α)² (take α=A/y_s); if y_s=0 then A=B=0 and can take c=d=0 without loss. Conversely every α witness yields the exact lifted values. Hence a convex primal and an explicit convex conic dual-alternative feasibility system. Strict success admits rational x by continuity, but no general rationality claim is made for equality-boundary dual witnesses.

**Theorem 3 (exact finite-state elimination).** Any normalized dual witness y in a currently retained subsystem is supported entirely on states having infinite energy in that subsystem. To see this, let S_f be its actual finite states. When nonempty, restrict to them; all finite, so select a positive vector x on S_f with T0 restricted(x)>x. Extend by zero to all other retained states. Options with an outside child contribute zero, so strict surplus on S_f remains; elsewhere surplus nonnegative. Inequality (1) then implies Σ_s y_s(T0_s(x)−x_s)≤0, forcing y_s=0 for every s∈S_f. If no finite states, conclusion immediate.

Start with all actual states. If (A) succeeds stop; all retained states finite. If (B) holds, delete the positive support of y and every option with a deleted child. Repeat. A globally finite state can never be deleted: all its used finite-cost continuation choices have finite children, and all globally finite states are preserved by induction; thus a globally finite state has finite cost on every retained subsystem, by following its original finite-cost policy. Each dual step deletes a nonempty set, so at most |S| such steps terminate with all remaining states finite or no states. This recovers exactly the finite set using only the primal/dual alternative. A state with no retained choice is immediately infinite and can be removed using the elementary dual witness supported just there. The procedure is exact and finite at the level of real feasibility; it is not a runtime guarantee for a numerical conic solver.

A particularly simple exact dual is a directed *forced-option cycle*: each cyclic state has exactly one available option and one of its children is the next cyclic state. Set y uniform on the cycle and α=0 or1 to send all voltage weight into that cyclic child. Then every cyclic vertex receives exactly its own y, and all others receive zero. This proves all cycle states infinite even if each has another child going to a high-degree finite branch. This is an actual state-level obstruction; collapsing to owner labels can create false cycles, as #1538's fourteen-cell example showed.

## 4. Genuine nine-cell example: ordinary geometry but no private nonlinear turn certificate

Use the actual protected #1494 nine-cell carrier (not a new carrier or new geometry claim). Original base face records with full physical vertex permutations are

    (2,1,0,2,(3,2,0,1))
    (1,1,2,0,(1,0,2,3))
    (0,0,2,2,(2,3,1,0))
    (1,0,2,3,(3,2,0,1))
    (0,3,1,3,(0,2,1,3))
    (1,2,0,1,(0,2,1,3)).

Lift to three sheets with shifts (-1,2,2,2,0,1) mod3, inverse on the reverse pairing. There are nine oriented cells, index 3k+i. The raw data give one connected vertex link of genus4, no ordered edge endpoint reversals, and six owner circuits of degrees (24,6,6,6,6,6), as independently proved in #1494. Here we reconstruct the actual face-phase state relation, not merely the already published owner rows. The full physical edge order is (01,02,03,23,13,12), faceEdge rows [3,4,5],[3,2,1],[4,2,0],[5,1,0]. Encode any local face slot (t,f,r) by 12t+3f+r; the actual pair state uses the smaller of its own and its mate's codes. Sort the distinct canonical codes to number the 54 paired states from0 to53. For each physical edge occurrence follow its two alternating face crossings, updating the physical edge and endpoints by the full permutation; reconstruct every actual ring. In each face ch(z) consists of the other two physical slots, identified via their own canonical mate codes.

The exact raw reconstruction gives a genuine forced-option cycle

    1 → 26 → 28 → 7 → 46 → 34 → 1,

with respective sole option child pairs

    (24,26), (28,29), (7,8), (46,47), (34,35), (0,1).

There are also three other vertex-disjoint forced-option cycles in the original graph:

    2 → 33 → 45 → 6 → 27 → 25 → 2,
    4 → 52 → 19 → 10 → 40 → 37 → 4,
    5 → 36 → 41 → 9 → 20 → 51 → 5.

Their respective sole option child pairs are

    (33,35), (45,47), (6,8), (27,29), (24,25), (0,2);
    (52,53), (18,19), (10,11), (39,40), (37,38), (3,4);
    (36,38), (39,41), (9,11), (18,20), (51,53), (3,5).

Thus uniform y on all 24 cyclic states and the extreme voltage α routing each sole option to the indicated next child gives a single exact homogeneous dual witness; every cycle state receives exactly its y and all other states receive zero. All 24 are infinite. No closure or numerical spectral test is needed. For the other 30 states use strict U_s numerator over100, with zero entries only as placeholders for deleted states:

[34,0,0,34,0,0,0,0,34,0,0,34,30,30,165,30,165,30,34,0,0,30,165,30,34,0,0,0,0,34,30,165,30,0,0,34,0,0,34,34,0,0,30,165,30,0,0,34,30,165,30,0,0,34]

Compute each harmonic map retaining only choices with both children among those30. All positive entries satisfy the exact strict inequality U_s Σ 1/(1+U_u+U_v)≥1+1/60. Thus the remaining30 finite, exactly classifying all54 actual states. The companion replay verifies the conic lift for x=1/U on this support and zero elsewhere, along with the exact homogeneous dual equality on all four cycles. No arithmetic on rounded unknown energies is required.

The critical geometric limitation follows immediately. For each of the six actual owners, count ring positions z whose other two states ch(z) both have finite private continuation. The counts are

    [12,0,2,0,2,2].

In particular owner1 and owner3 have degree6 and **zero** eligible radial positions. Every radial route to such an owner ring in the class of #1544 must carry total mass1 distributed over positions where both child continuation costs are finite. The exact nonlinear H energy is finite iff the quadratic energy is finite at any positive mass; endpoints with mixed G do not remove the two required radial descendants. A finite sum vanishes only by assigning zero mass to every position of either ring, contradicting total mass1. Therefore this actual carrier admits no finite radial certificate of the entire #1544 private disjoint class, no matter the adaptive angular or radial allocation, and even after sharing initial endpoints. It follows that the stronger `iff` optimization of #1544 is strictly a certificate-class characterization, not a criterion equivalent to geometricity.

The carrier is nonetheless ordinary geometric at full turn by the independent protected source #1494 theorem: sheet translation acts freely on tetrahedra, fixes three owner circuits and cycles the other three; every local vertex touches degree24 owner0 so equal-share angles have strict vertex sums at most 3π/4. Invariant generalized minimizers rule out every opposite flat orbit via an over-target branched owner or exact saturation of all unbranched owners; strict allocation excludes a saturated flat set. Its genuine ordinary realization is not re-proved by the private flow. This explicit positive counterexample to completeness identifies the actual needed frontier: continuations using shared apices, coupled flows, or a different metric/angle argument, not just finer numerical minimization on the same private state graph.

## 5. Exact fourth-order entropy moment and adaptive policy stability

Let a finite current-two state subsystem have finite exact quadratic energies E_s>0 and exact minimizing stationary probabilities p_{s,z}*>0 over its permitted finite-child options. Each actual private selected vertex produces two distinct child edges of its own mass. Let

    M^{(r)}_{s,t} = Σ_z (p_{s,z}*)^r · #{i:z_i=t},
    c^{(r)}_s = Σ_z (p_{s,z}*)^r.

For r≥2, entrywise 0≤M^(r)≤M^(2), and #1538's quadratic Bellman theorem gives M^(2) E = E−c^(2). The positive weighted sup norm gives spectral radius ρ(M^(r))≤max_s (1−c_s^(2)/E_s)<1. Consequently

    Z^{(r)}=(I−M^(r))^(-1)c^(r)
             = Σ_{n≥0}(M^(r))^n c^(r)

is finite positive and exactly the total rth power of new-vertex throughputs under the quadratic stationary policy at unit root mass. In particular Z=Z^(4).

Suppose the scalar convex cost c(w) on a small interval [0,M] obeys c(w)=a w²+d w⁴+O(w⁶), a>0, and the positive quadratic lower/upper bounds of Theorem A. Then its exact optimal nonlinear value, allowing arbitrary adaptive splitting, has the uniform expansion over all finite states

    D_s(w) = a E_s w² + d Z_s w⁴ + O(w⁶),  w↓0.                 (1)

Hence the radial and angular conjugate costs satisfy

    R_s(w) = 2 E_s w² + (4/3) Z_s w⁴ + O(w⁶),
    T_s(w) = 2 E_s w² − (4/3) Z_s w⁴ + O(w⁶).

The signs and common coefficient follow from H(x)=x²/2+x⁴/12+O(x⁶), K(x)=x²/2−x⁴/12+O(x⁶), with x=2w. This proves that the first nonlinear correction is itself a common exact finite linear spectral moment of the quadratic policy; the adaptive optimal flow cannot improve that correction by changing its policy at a lower asymptotic order.

Proof. For an arbitrary finite-cost mass flow with root mass w, let Q=Σ_v mass_v² and T=Σ_v mass_v⁴, with sum over all chosen new vertices. All masses are ≤w, so Σ mass_v⁶≤w⁴Q. The parent edges have masses x and state s; sum over all parent edges of x² is exactly w²+2Q since each chosen vertex gives two distinct children. Define A_z=1+E_{z_1}+E_{z_2}. At each positive parent, write p_z=w_z/x. The quadratic minimizer is p_z*=(1/A_z)/Σ1/A_z, hence A_z p_z* is constant and

    Σ_z A_z p_z² − E_s = Σ_z A_z(p_z−p_z*)².

Multiplying by x² and telescoping the E potentials over layers yields

    Δ := Q−E_root w²
        = Σ_{parents} x² Σ_z A_z(p_z−p_z*)² ≥0.                (2)

The remaining potential tends to zero because Q finite implies new-vertex square throughput in each later layer tends to zero, and subsequent parent square mass is twice that throughput. Similarly, with B_z=1+Z_{z_1}+Z_{z_2}, the exact linear equation gives Z_s=Σ B_z(p_z*)^4. Telescoping the fourth potentials gives

    T−Z_root w⁴ = Σ_{parents} x⁴ Σ_z B_z(p_z^4−(p_z*)^4).

This series converges absolutely: finite Q and x≤w bound the summands by a constant times x⁴. Since |p^4−p*^4|≤4|p−p*| on the probability interval and there are finitely many states/options, a uniform constant C gives

    |T−Z_root w⁴|
       ≤ C Σ x⁴ ||p−p*||_2
       ≤ C (Σ x² ||p−p*||²)^(1/2) (Σ x⁶)^(1/2)
       ≤ C sqrt(Δ) · w² sqrt(w²+2Q),                           (3)

using A_z≥1 in (2). Zero-mass parents contribute zero.

The stationary quadratic policy has Q=E_s w² and T=Z_s w⁴ exactly, giving the upper bound in (1) since the scalar O(w⁶) sums to O(w⁴ Q)=O(w⁶). For the lower bound take an optimal nonlinear flow, whose existence was proved in Theorem A. Its total is O(w²) by the quadratic stationary upper bound, and the scalar lower quadratic bound therefore gives Q=O(w²) uniformly over the finite states. Apply (3), obtaining |T−Z_s w⁴|≤C' w³ sqrt(Δ). The total nonlinear cost is

    a Q + d T + O(w⁴ Q)
       ≥ a E_s w² + d Z_s w⁴ + a Δ − |d| C' w³ sqrt(Δ) − C''w⁶.

Completing the square in sqrt(Δ) shows a Δ−|d|C'w³ sqrt(Δ)≥−d²(C')² w⁶/(4a). This proves (1) with a uniform constant. In fact for any optimal nonlinear flow the upper and lower bounds imply Δ=O(w⁶), so the aggregate weighted deviation from the quadratic policy in (2) is of order w⁶; the root positive mass splitting deviations are O(w²). This is a quantitative stability result for the exact optimizer, not a claim that it is exactly stationary mass-independent.

There is no extra assumption of independent edge labels: the telescoping is over genuine lifted private vertices and child edges, so repeated state/owner labels only contribute multiplicity to the finite matrices. Higher-order coefficients beyond quartic are not asserted. The result is analytic paper proof; native code could formalize the two finite matrix identities and quadratic regret if requested, while infinite-flow asymptotics would remain a separate formalization.


The current work gives paper-level analytic and convex proof, exact finite conic and topology certificates. It does not assert complete native Lean formalization of the infinite optimization, global CFMP or a new ordinary realization beyond the separately credited #1494. The conic alternative applies to the actual finite state system of #1538 independent of the example.


## 追加锚（本行以下为增补区）
