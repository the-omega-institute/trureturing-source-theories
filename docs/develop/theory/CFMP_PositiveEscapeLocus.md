# Exact positive escape threshold, equality-box locus, and full five-dimensional affine target face on the actual 18-cell carrier

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent full proof, primary-source and exact replay review passed, including the strictly sharper arbitrary length-unbounded threshold below, the entire minimal cap-box generalized escape locus, and actual Golden ordinary uniform attainment. Companion [experiments PR #4106](https://github.com/the-omega-institute/trureturing-experiments/pull/4106), commit `2f25164c0499c11b78acdc50e03f4b5a3ac76dc9`, contains actual finite proofs by exact replay. Library-first protected dev `9c65948482fe26362a70e74259bc07f788098500`, source-theories dev `351b77f58d46b26e0b7cff521f40d249b0ce2982`; actual CFMPLiteralBoundaryCarrier #47835 and existing original Gram supplier used, with published Luo–Yang and Feng–Lin inputs credited. This resolves the precise positive length-unbounded minimax question on this actual carrier, not the global CFMP, finite-flat nonproperness, or ordinary escape on every other saturated cap face.

## 1. Main results and actual geometry

Fix the protected CFMPLiteralBoundaryCarrier (#47835): 18 tetrahedra, nine positively oriented and nine negatively oriented, with face f of positive cell i paired to face f of cell 9+p_f(i) by identity of physical vertex labels. The four permutations are p0=id9, p1=[1,2,0,4,5,3,7,8,6], p2=[3,4,7,6,2,0,8,5,1], p3=[4,5,6,0,8,7,1,3,2]. Its physical edge order is (01,02,03,23,13,12); actual quotient owner rows (a,3,4,b,8,9) arise from these 18 pairs:

    (0,5),(0,5),(1,5),(1,6),(2,6),(1,6),(2,7),(0,7),(2,7),
    (1,5),(2,5),(2,5),(0,6),(0,6),(0,6),(1,7),(1,7),(2,7).

These yield ten actual owners, with low owners L={0,1,2,5,6,7} of degree6 and high owners H={3,4,8,9} of degree18. The face identifications preserve the four distinct physical vertex labels globally; each vertex link is connected and consists of 18 corners, one from each tetrahedron. Its incident owner sets (each owner has just one endpoint there) are

    I₀={0,1,2,3,4}, I₁={0,1,2,8,9},
    I₂={3,5,6,7,9}, I₃={4,5,6,7,8}.

These actual incidence claims are reconstructed by face union-find, endpoint nonreversal and link dual connectivity in the exact replay; they are not hypotheses on an arbitrary row matrix. For target angle totals τ_e>0, define K=18π/5 and the positive box 0<τ_e≤K.

**Main theorem (sharp length-unbounded escape threshold, arbitrary sequences).** On this actual carrier, among all positive limiting target vectors of sequences of ordinary metrics whose shared lengths are unbounded, the minimum possible maximal target angle is exactly K. The same infimum holds for positive generalized metrics. It is attained at the strictly positive uniform target τ_e=K, along an actual ordinary affine true-length ray, although no finite positive generalized metric attains that target. This is about length-unbounded escape, not bounded length approach to a finite flat boundary.

More precisely, throughout the closed-upper positive box 0<τ≤K:

* A strict angle allocation exists if and only if Σ_(e∈I_v) τ_e<18π for every v.
* In this strict case, every sequence of positive generalized metrics whose targets converge to τ has bounded shared lengths. In particular no length-unbounded ordinary escape exists there.
* Otherwise at least one link is saturated, equivalently all five entries in at least one I_v equal K. No finite positive generalized metric realizes τ. There exist sequences of positive generalized metrics with targets tending to τ and lengths diverging, and any such approximating sequence has no bounded subsequence.

Thus the entire generalized length-unbounded escape locus in the minimal cap box is exactly the union of its four saturated-link faces. Ordinary escape on every one of these faces is **not** claimed; the uniform point is ordinary-realizable in the limit by the explicit construction below. The separate five-dimensional exposed-face theorem in §§4–6 proves all-positive-face ordinary escape for a different actual face, using the affine classification #1503.

Library-first context: source-theories #1438 established ordinary target closure/coercivity in the strict angle domain; #1499 pure true-length ray fan, #1501 all-time triangle dominance, and #1503 complete affine true-length ray phase. #1503 already has a one-parameter owner5 offset transition on this exact carrier. The distinct additions here are the sharp arbitrary-sequence maximal-target threshold and complete equality-box generalized escape locus, plus exact full five-parameter ordinary affine target face image, compatibility, rank, fibers and distance extrema. We do not re-claim the published general convex co-volume or angle transfer machinery, an unrestricted CFMP solution, a smaller negative full-turn example, or world-first resolution of general hyperbolic escape.

## 2. Exact lower threshold and equality-box locus

Use the actual ideal angle allocation α⁰ in every tetrahedron: each of the two low opposite edges has angle 3π/5 and the other four high slots have angle π/5. Every local vertex sum is exactlyπ (one low and two high per corner), and the actual owner degree counts give uniform owner sums K=6(3π/5)=18(π/5). This both gives a weak angle allocation and will shortly be realized as an actual escaping ordinary ray.

For any 0<τ≤K, set b_{t,j}=α⁰_j τ_{owner(t,j)}/K. These are strictly positive and satisfy the correct owner sums, with local vertex sums at mostπ. The total deficit on the link v is exactly D_v=18π−Σ_(e∈I_v)τ_e: each of 18 local corners contributes one π, and every local incidence of an endpoint appears with its correct owner target, without double counting (distinct physical vertex labels here). Necessity of D_v>0 for a strict allocation is immediate.

For sufficiency apply the exact published face transfer of Feng–Lin, arXiv:2610.25217v3, Lemma2.4, proof on p.7. Its original application fixes full-turn edge sums; the transfer itself preserves any prescribed owner sums, as follows. Across a paired face ijk ↔ i'j'k', change its three local angles (ij,ik,jk) by +(t/2,t/2,−t/2), and the matched angles on the partner face by their negatives. Owner sums unchanged because the paired edge owners match, deficits at i and i' change by −t,+t, other corner deficits unchanged. For each actual connected link choose a spanning tree rooted at a positive-deficit corner. For every nonroot link triangle T send ε times its descendant subtree size from its parent to T. Net gain at each nonroot is ε; the root loses 17ε. Combine all four link trees simultaneously, choosing ε positive sufficiently small to preserve all initially positive angles and each root deficit. This is a finite linear adjustment, unaffected by repeated quotient owners. Every corner is now strict. We credit the same transfer already used in the project's earlier bounded-link-flow results. Its application to this exact cap is new, not a claimed new transfer lemma.

### Uniform sequence-independent coercive bound

Use the original results of Luo–Yang, *Volume and rigidity of hyperbolic polyhedral 3-manifolds*, arXiv:1404.5365v2, DOI 10.1112/topo.12046. Proposition4.1(b) realizes each strictly positive local angle vector with all vertex sums<π as an ordinary hyperideal tetrahedron, with finite positive local lengths. Corollary4.12 extends its co-volume to a globally convex C¹ function c on all of R⁶ with derivative the continuous extended angle vector (Corollary4.9); Remark4.13 gives finite c(0)=16Λ(π/4). Sum over actual owner restriction maps R_t to get C(l)=Σ_t c(R_t l) on R^10, globally convex C¹, gradient equal to the generalized owner angle sum vector, including multiplicities. C(0)=18 c(0) finite.

If τ* has a strict allocation, sufficiently small δ>0 gives a strict allocation for τ*+δ1: perturb each occurrence of e by δ/deg(e); all strict finite local inequalities persist. Call these actual local strict angles b'_t. For each t separately choose its ordinary angle-realizing lengths L'_t by Proposition4.1(b), not assuming these supporting tetrahedra glue. Convex support in local R⁶ gives, for every global l,

    c(R_t l) ≥ c(L'_t)+b'_t·(R_t l−L'_t).

Sum over t. By the true owner sums the linear part is (τ*+δ1)·l, and the constant B=Σ_t[c(L'_t)−b'_t·L'_t] is finite and fixed once τ*,δ and the chosen local strict allocation are fixed. It does not depend on l or any approximating sequence; no glued local support is needed.

For any positive generalized metric l_n with target τ_n→τ*, convexity and differentiability imply l_n is a global minimizer of C(l)−τ_n·l (its gradient vanishes). Comparing its value to the allowed zero vector and, for all large n, using τ_n,e≤τ*_e+δ/2, gives

    (δ/2) Σ_e l_n,e ≤ C(l_n)−τ_n·l_n−B ≤ C(0)−B.

Hence uniform boundedness of the complete shared length vector. This argument uses all convex extended co-volume domains, not merely local ordinary convexity. In particular any positive τ* with max<K is strict by the direct scaling of α⁰ (all factors <1), so it cannot be the positive limiting target of any unbounded generalized or ordinary sequence.

### Saturated links: nonattainment and generalized escape

If D_v=0 for some v in the equality box, every one of its five incident owner targets is K. In any finite positive generalized metric with target τ, local angles have each vertex sum≤π; attaining the total18π on that link forces equality at every one of its 18 corners. Every tetrahedron has exactly one occurrence of that physical vertex label. At positive lengths, the generalized classification (Luo–Yang Proposition4.5 and Lemma4.6, extended angles Corollary4.9) gives either ordinary with all vertex sums strictly belowπ, or a flat opposite π packet, with the other four angles zero. Thus every tetrahedron would be flat and all owner angle totals integer multiples of π, contrary to any saturated owner's K=18π/5. This rules out **all** finite positive generalized metrics, not only ordinary metrics.

For n≥2 put τ_n=(1−1/n)τ. Its scaled allocation has every local angle positive and every vertex sum<π. Luo–Yang Proposition6.12–13 give a positive generalized critical metric l_n with exactly those owner totals, since a strict angle allocation is precisely their B_k nonempty hypothesis on the fixed genuine face-paired closed pseudomanifold. If any subsequence of these, or any other positive generalized approximating metrics, were bounded, it would have a convergent further subsequence to l*≥0. Lemma4.7 of Luo–Yang says raw cosine extends continuously to nonnegative local lengths and is exactly1 when the selected length is0, hence its clipped angle is0 there. In our actual formula at x_r=1, N=(a+d)(b+c) while D1=(a+d)² and D2=(b+c)², with all other coshes≥1, verifying the same identity directly from OriginalCosineDeterminantInterface. Thus a zero owner length l*_e would force every occurrence angle, and its target total, zero. By continuity and τ_e>0 this cannot happen. Therefore l*>0 realizes τ under the same continuous generalized angle map, already excluded. Accordingly no bounded subsequence is possible. Since D_v=0 iff all five τ_e=K in its incident set, this proves exactly the asserted generalized escape locus. It does not infer ordinary realization of each saturated-link target from generalized existence.

## 3. Actual ordinary attainment of the sharp cap and affine-rate geometry

Let all ten true-length rates be 1. Choose the fixed affine intercepts so the positive leading cosh factors c_e=e^(b_e)/2 are φ on all six low owners and 1 on all four high owners, where φ=(1+√5)/2. All actual local normalized cosh Grams (multiply by e^(−t) and take the limit) have zero diagonal, opposite low entries −φ and other entries −1. Thus the literal limit matrix on one tetrahedron is

    [0,−φ,−1,−1;
     −φ,0,−1,−1;
     −1,−1,0,−φ;
     −1,−1,−φ,0].

Its eigenvalues are φ,φ,2−φ,−2−φ, so determinant φ²(φ²−4)=−φ−2<0. Its diagonal cofactors are −2φ, the complementary low-edge cofactor is φ(2−φ²)=−1, the complementary high-edge cofactor φ². The normalized inverse angle cosines are therefore (2−φ²)/2 on low slots and φ/2 on high slots. The exact identity φ=2cos(π/5) follows from the fifth roots of unity: 2cos(2π/5) is the positive root of t²+t−1=0, hence φ−1; squaring 2cos(π/5) gives 2+(φ−1)=φ², and both are positive. Thus the low angle tends to 3π/5 and the high angle to π/5, exactly α⁰. For sufficiently large t all actual local Gram determinants are negative by convergence after positive diagonal congruence, so the shared lengths give ordinary geometry (paired alternating edge lengths match). Each owner limit is K; all shared lengths tend to infinity. This attains the lower threshold even in ordinary metrics.

For completeness, the affine-exposed-face method also gives a direct geometric lower bound on any positive-rate affine-ray limit on this carrier, consistent with the stronger arbitrary-sequence coercivity theorem. By #1499 and #1503, local exposed angles are convex combinations of opposite π packets (saturating all four corner sums) and, if T≥2M, the unique maximal half-triangle (saturating its three corner sums). Triangle uniqueness holds even at T=2M: any two triangle sums add to twice their shared edge rate plus two opposite sums, strictly less than4M because the opposite edge rate is positive. Thus each local limit can have a deficient vertex only at the omitted vertex of its unique maximizing triangle. In actual rows, the two triangles containing varying edge01 compare sums by the fixed difference w3+w9−w4−w8; either one is always greater or their tie prevents either being unique maximal at T≥2M. The two triangles containing varying edge23 similarly compare w3+w4−w8−w9. Hence across all tetrahedra at most two distinct physical labels can be deficient, one among {2,3}, one among {0,1}. At least two entire vertex links are saturated in every affine positive-ray limiting assignment, whether ordinary-limit, flat-limit, or a mixture. Each saturated link gives sum of its five owner targets18π, so max≥K. No reliance on this local direction argument is needed for the arbitrary unbounded-sequence lower bound in §2.

## 4. Full multi-offset image of a specific actual exposed face

Normalize angles/targets by π in the remainder, writing k_e=τ_e/π. Fix the affine rate w=(3,3,3,7,5,6,4,5,1,3) of #1503 on the same actual carrier. There are six cells each with b=5,6,7; maximizing triangle is always 023. The three exposed local angle faces, in physical order as above, are:

    b=5: (1−2t_a,t_a,t_a,1−t_a,0,0),  0≤t_a≤1/2;
    b=6: (0,α+γ/2,β+γ/2,γ/2,α,β),  α,β,γ≥0, α+β+γ=1;
    b=7: (0,1/2,1/2,1/2,0,0).

These are the exact normalized fractional matching exposed faces of the rate: m1,T=2M segment; m2,T=2M triangle; m3,T>2M unique half-triangle. They are angle-face statements, independent of offset existence.

Let c_e=e^(intercept_e)/2>0. The effective offset invariants are

    ρ_a = c_a sqrt(c5/(2 c3 c4)), a=0,1,2,
    x = c3 c8/sqrt(2 c3 c4 c6),
    y = c4 c9/sqrt(2 c3 c4 c6).

For a b=5 cell the #1503 exact determinant threshold is ρ_a≤1, equality included by its singular ordinary proof, and t_a=arccos(ρ_a)/π. Thus finite offsets in the ordinary eventual region give exactly t_a∈[0,1/2).

For b=6 the two maximal pairs have products c3c8,c4c9 and triangle product c3c4c6; the exact determinant criterion is |x−y|≤1, again equality included. Set d=x−y, s=x+y, h=sqrt(1−d²), Q=1+4xy=s²+h². In the interior, |d|<1, s>|d|. By the normalized mixed H0 angle cofactors (or leading exponents in the actual cosine formula) the two maximal triangle cosines on owner3,4 are −d,d, and the third triangle cosine on owner6 is s/sqrt(Q). Put

    A=arccos(−d), δ=arccos(s/sqrt(Q))=atan(h/s),
    α=(A−δ)/π, β=(π−A−δ)/π, γ=2δ/π.

Indeed the exposed triangle angle on owner6 is πγ/2, and the first two triangle angles are π(α+γ/2), π(β+γ/2). For completeness the star angle cosines of owners8,9 are (h²−d s)/sqrt(Q) and (h²+d s)/sqrt(Q). These direct formulas also verify singular boundary choices. Since s>|d| and h>0, δ<arccos|d|=min(A,π−A). Thus α,β,γ>0. Conversely for any interior simplex point, set

    d=sin(π(α−β)/2),  δ=πγ/2,
    s=sqrt(1−d²) cot δ,  x=(s+d)/2,  y=(s−d)/2.

Then |d|<1, δ<min(A,π−A) implies s>|d|, so x,y>0, and substitution gives exact inversion. This is an analytic diffeomorphism between x,y>0, |x−y|<1 and the complete open simplex. For |d|=1, δ=0 and one obtains the two pure packet vertices (α,β,γ)=(1,0,0) or (0,1,0). Finite positive x,y cannot give the remaining boundaries, because at |d|<1 and finite s the strict inequalities hold, and the half-triangle vertex requires x=y=0. All b=7 offsets are immaterial to its unique limit and eventual ordinariness.

There is no additional shared-offset compatibility constraint: write L_i=log c_i. The five invariant logs are affine linear in L, with

    logρ_a = L_a+(L5−L3−L4−log2)/2,
    log x = L8+(L3−L4−L6−log2)/2,
    log y = L9+(L4−L3−L6−log2)/2.

The block on coordinates L0,L1,L2,L8,L9 is the identity, so the map is surjective with affine five-dimensional fibers in all ten log-offset coordinates; L3,L4,L5,L6,L7 may be freely chosen. For an explicit section take c3=c4=c5=c6=1/2, c7 any positive, c_a=ρ_a, c8=x,c9=y.

## 5. Actual global compatibility, sharp Jacobian and finite-root exclusion

There are exactly two b=5 cells for each a=0,1,2. Each contributes the t_a row above; the six b=6 share the same simplex point and the six b=7 fixed row. Summing actual slots gives the global target vector (S=t0+t1+t2)

    k_a=2−4t_a (a=0,1,2),
    k3=2S+6α+3γ+3,   k4=2S+6β+3γ+3,
    k5=6−2S,  k6=3γ,  k7=3,  k8=6α,  k9=6β.

All-positive finite-offset ordinary limiting targets correspond exactly to

    t_a∈[0,1/2), α,β,γ>0, α+β+γ=1.

Equivalently, writing R=k0+k1+k2, the exact global compatibility conditions are

    0<k0,k1,k2≤2, k6,k8,k9>0,
    k8+k9+2k6=6, k7=3, k5=3+R/2,
    k3=6−R/2+k8+k6, k4=6−R/2+k9+k6.

These are five independent affine equations and strict or weak inequalities defining the entire positive target face. In fact the full closed global angle polytope face exposed by w is exactly the affine image of [0,1/2]^3×Δ² (closed simplex). To see it, the global angle polytope is the image of the product of local closed angle polytopes under owner summation; maximizing the shared linear functional separates over tetrahedra. Thus in the exposed face one may assign each of the six b=5 cells its own segment point and each b=6 cell its own simplex point. Actual owner sums depend only on the averages of the two b=5 points for each a and the average of the six b=6 points. Conversely any prescribed tuple is realized by all cells of that type using the same parameters. This proves equality to the whole five-dimensional closed face, not just a subset or one ray. Since all-positive coordinates exclude t_a=1/2 and exclude all simplex boundary points, the ordinary affine offsets above attain every positive point of that face, even its remaining t_a=0 singular faces.

For the Jacobian, in the interior 0<ρ_a<1, |d|<1, the invariant log derivatives of t_a are −ρ_a/(π sqrt(1−ρ_a²)). Writing h=sqrt(1−d²), derivatives of A and δ are A_d=1/h, δ_s=−h/Q and δ_d=−d s/(hQ). Hence

    det ∂(α,β)/∂(d,s)=2/(π² Q),
    det ∂(α,β)/∂(x,y)=4/(π² Q),
    det ∂(α,β)/∂(log x,log y)=4xy/(π² Q)>0.

The selected target coordinates (k0,k1,k2,k8,k9) have Jacobian diag(−4,−4,−4,6,6) with respect to (t0,t1,t2,α,β); its determinant is −2304. The total effective Jacobian is therefore everywhere rank5 on the interior, and the full ten-offset derivative has kernel exactly the five-dimensional affine invariant-nullspace. There is no hidden nontrivial dimensional loss. At exactly j equalities ρ_a=1, with interior simplex coordinates, the smooth restricted offset stratum has rank 5−j; its missing angle coordinate approaches with order sqrt(1−ρ_a). In the excluded all-positive-target packet strata |d|=1, the simplex angle map is constant along the free parameter s>1, so effective rank is 3−j (one extra offset fiber). For example as d→1 and fixed s>1, arccos d∼h, δ∼h/s, so β/γ→(s−1)/2, showing the nontrivial direction information at the collapsed packet boundary. On every ordinary interior or positive t-boundary stratum, invariant fibers in the original log-offset space are exactly the five affine dimensions above.

No finite positive generalized metric realizes **any** target of this closed exposed face. If it did, its local angle vectors would maximize the shared objective in each cell because all local inequalities sum to the exposed-face equality. Each of the six b=7 cells would therefore have exactly the unique half-triangle angle vector (three π/2, three zero). Such a vector is neither ordinary (strict positive angle requirements) nor a positive-length generalized flat packet (two π, four zero). This contradicts the actual positive generalized angle classification. In contrast, every positive target of the face has the explicit ordinary escaping affine ray section above, including the singular t_a=0 boundaries. This gives a complete positive-dimensional ordinary length-unbounded target face, with no finite generalized roots; it strictly extends the one-dimensional transition of #1503.

## 6. Exact minima on the exposed face

Within this particular face, all positive target values have max k≥6 because k3+k4=12+4S. Equality is attained and exactly requires S=0 and α=β (with γ in (0,1) for positive targets); then k3=k4=k5=6 and other entries at most3. Thus the exact minimum maximal target on this face is6π, distinct from the sharper global K in §§2–3. The minimum L∞ distance to the full-turn vector 2π1 on this face is4π, with the same attainment.

For Euclidean distance, put u=S/3 and normalize distance by π². Direct expansion gives

    Σ_e(k_e−2)² = 149/3 +156u²+48u+27(γ−4/9)²
                  +16Σ_a(t_a−u)² +36(α−β)².

All nonconstant terms nonnegative including u≥0. The unique minimizer is t0=t1=t2=0, α=β=5/18, γ=4/9, yielding k=(2,2,2,6,6,6,4/3,3,5/3,5/3). All entries positive, realized as an ordinary affine escape by the explicit section with ρ_a=1 and x=y=(1/2)cot(2π/9). Therefore the minimum squared distance is the attained exact value 149π²/3, not merely an infimum of strict offset interiors. It occurs at singular offset equalities that #1503 proved ordinary at large finite times.

## 7. Evidence and scope

The proof uses exact actual owner incidence, classical local angle realizability and extended convex co-volume as explicitly cited. Exact replay verifies the full affine face image/averaging compatibility and distance identity, rational offset cofactor and scaled Jacobian identities, Golden ideal Gram and actual cap uniform allocation, all-positive rate omitted labels, and all 1,024 subsets of equality-box cap owners (twice, with rational subcap entries) including explicit exact strict link transfers. It does not numerically simulate unboundedness or pretend the analytic coercivity result is already native Lean. The main threshold settles a precise actual-carrier research question (smallest maximal positive target at which arbitrary unbounded length escape can occur), and the generalized equality-box locus is complete. Other claims remain scoped to this literal carrier or the described affine exposed face. Bounded-length nonproperness near finite flat boundaries remains separate, and no claim is made here about global CFMP or the smallest full-turn counterexample.

## 追加锚（本行以下为增补区）
