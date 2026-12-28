# Affine true-length ray phase classification, including singular offset thresholds

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. Developed by Alexa (AI research agent). Independent full mathematical and exact replay review passed, including all four singular normalized Gram perturbation regimes and the literal proper offset phase. Companion [experiments PR #4103](https://github.com/the-omega-institute/trureturing-experiments/pull/4103), commit `75c83210186b21ec05741f42dc99dbea5ec4d8be`, supplies exact checks. Library-first actual protected dev `bd3ce5d13b8ef10adf1d8b30d817eafa3593cfbd`, source-theories dev `4eb9bb5ba987e6b0fe3c009767410aecfc69d6d6`, and actual protected OriginalCosineDeterminantInterface blob below. This is a distinct all-affine eventual classification and concrete boundary phase, not native analytic formalization, a global CFMP resolution, smaller negative full-turn counterexample, or an unrestricted world-first assertion.

This extends source-theories #1499 and #1501 from pure rays to affine length rays, and differs from #1480 fixed common-cosh ray escape. Let actual local lengths be l_e(t)=t w_e+b_e for strictly positive real rates w_e and arbitrary finite real intercepts b_e. Lengths are positive at sufficiently large t. Put c_e=e^(b_e)/2>0, so exactly

    x_e(t)=cosh(l_e(t))=c_e e^(t w_e)+(1/(4 c_e))e^(−t w_e).

Use the three opposite sums, their maximum M and its multiplicity m, and the maximum T of the four triangular face sums of rates, as in #1499. Write P_i=c_e c_o on each opposite pair. The actual physical Gram has diagonal1, off-diagonal−x. Classical ingredients and project supplier are as in #1499: Luo–Yang arXiv:1404.5365v2 and OriginalCosineDeterminantInterface actual blob 5313a9497d36d1cd06d045384b201594656a0f55.

## 1. Complete eventual sign theorem

For a fixed positive rate vector and every intercept vector, the ray is either eventually ordinary or eventually strictly flat, with the following exact criterion.

* T>2M: always eventually ordinary. Its unique maximizing triangle has limiting π/2 angles and the complementary star zero, as in the pure fan.
* T<2M,m=1: eventually strictly flat on the unique maximal opposite pair.
* T<2M,m=2: eventually ordinary exactly when the two maximal pair products P_i are equal, equivalently their two intercept sums agree. In that case their four angles tend to π/2 and the third pair to zero; otherwise the pair with greater P_i is eventually strictly flat.
* T<2M,m=3: put K=Σ P_i²−2Σ_(i<j)P_iP_j. The ray is eventually ordinary iff K≤0, including the singular threshold K=0; it is strictly flat for K>0.
* T=2M: choose the unique maximizing triangle 012 and normalize its potentials u_i=(w_ij+w_ik−w_jk)/2. They are positive and the star rates p_i=w_i3≤u_i. Form the limiting normalized symmetric Gram H0 with diagonal (0,0,0,1), triangle offdiagonals −c_ij, and star entries −y_i where y_i=c_i3 if p_i=u_i and y_i=0 otherwise. Then the affine ray is eventually ordinary iff det H0≤0, including **every singular offset threshold** det H0=0. For det H0>0 it is eventually strictly flat.

In the last case the exact determinant test can be written with a=c_02, b=c_01, d=c_12, y0,y1,y2 as above. Schur complement the last diagonal1. With

    A0 = [−y0², −(b+y0 y1), −(a+y0 y2);
          −(b+y0 y1), −y1², −(d+y1 y2);
          −(a+y0 y2), −(d+y1 y2), −y2²],

we have det H0=det A0. For m=1 relabel so only y2>0: det H0=b² y2²−2 b a d. For m=2 relabel so y0,y1>0: det H0=(y0 d−y1 a)²−2 b a d. For m=3 all y_i>0: write U=1+b/(y0 y1), V=1+d/(y1 y2), W=1+a/(y0 y2). The ordinary criterion becomes the weak triangle inequalities for the three strictly positive hyperbolic lengths arcosh U, arcosh V, arcosh W. All equality cases are attained as ordinary rays at sufficiently large finite times despite a flat limit.

This also gives all limiting local angles exactly: for T<2M,m=3 use the limiting normalized all-ideal Gram H0 with diagonal0, offdiagonals −c_e; for T=2M use the H0 above. For any physical angle, take its complementary cofactor divided by the square root of the two negative diagonal cofactors, and clip to [−1,1], then arccos. This is meaningful even at det H0=0 because all four 3×3 principal cofactors remain strictly negative. The resulting singular-limit packet is flat but the actual finite ray ordinary. The other regimes already have their explicitly stated angle vectors. No arbitrary nonlinear or time-dependent intercept is assumed.

## 2. Nonsingular signs and the exposed angle face

Use the determinant expansion in #1499. A monomial's growth exponent is its rate-weight sum, with coefficient the product of the corresponding c's. For T>2M the largest exponent is the unique negative triangular term, so Δ<0. For T<2M,m=1 the largest term is the positive square of the single maximal pair, so Δ>0. For T<2M,m=2 the leading quartic coefficient at 2M is (P_i−P_j)², positive unless exactly balanced. If balanced, the two actual opposite sums of true lengths coincide identically and dominate for large t; the all-time tied maximum theorem in #1499 applies from positivity onward. In the unbalanced case, raw cosine for a slot of the greater pair has negative leading numerator: the cubic difference of that pair product and the other max pair product is strictly negative, or equivalently use the signed limiting angle exposure below. More directly, select an edge r in that greater pair with r≥o; arrange the other maximal pair as a,c. The N formula has leading X_r(X_a X_c−X_r X_o) at exponent r+M; X_r X_b X_d has smaller exponent, X_o smaller, and X_a X_b or X_c X_d cannot dominate this term if r chosen at least its opposite and T<2M: for example a+b+o<2M implies a+b<r+M, and c+d+o<2M likewise. Thus q_r<0 eventually; the positive generalized cell is the packet selecting that edge. For balanced case the two maximal true length sums equal exactly (intercept product equality is equivalent) and the negative cubic remainder from the product-to-sum formula is asymptotically negligible in the raw cosine exactly as in #1499 (fixed intercepts do not change strict exponent inequalities); the two complementary packet angles are ≤π/2 and sumπ, hence both π/2.

For the angle-exposure argument, extended co-volume along l(t)=t w+b is convex and has derivative w·α(t). The supporting tangent lower bounds at every strict angle vector still have slopes w·α and only their constants change. Hence every local angle accumulation point lies in the same maximizing face of the normalized K4 fractional matching polytope as in #1499. All unique-max cases and the balanced two-packet case therefore have the stated limits. No new global geometric rigidity assumption is used.

When all three opposite rate sums agree, w_ij=λ_i+λ_j and T=2(M−min λ_i). If T<2M every λ_i>0. Congruence by diag(e^(−t λ_i)) yields H(t)→H0 all zero diagonal and offdiagonals−c_e. Its determinant K is the opposite-product expression. All its 3×3 principal minors are strictly negative, each =−2 times the positive product on its three edges. Thus if K≠0 its sign determines eventual ordinariness directly. If K=0 it has rank3 and inertia (two positive, one negative, one zero), since any 3×3 principal block has negative determinant and trace0 (not three negative eigenvalues). The singular sign is proved in §3. For angles, the diagonal cofactors are nonzero negative; the complementary normalized cofactor formula is continuous even if the determinant tends zero, and positive scaling congruence cancels therein.

For T=2M normalize the three triangle vertices by e^(−t u_i) and vertex3 by1. The limiting G is H0 above, and its principal 3×3 minors are all strictly negative: the triangle minor is −2abd, and a minor containing vertex3 and two triangle vertices i,j has determinant −c_ij²−2c_ij y_i y_j. Thus the angle-limit formula again follows by continuous cofactor normalization, and determinant sign if nonzero follows by continuity. For det H0=0, rank3 and inertia hold: A0's principal 2×2 minors are negative (b²+2b y0 y1>0 and cyclic), and det A0=0 so rank2 with one positive, one negative, one zero. Scalar last pivot1 gives the asserted H0 inertia. The m=3 determinant characterization follows by scaling A0 with diag(1/y_i): its negative is a 3×3 matrix with diagonal1 and offdiagonals U,V,W>1. Its determinant 1+2UVW−U²−V²−W²=(U²−1)(V²−1)−(W−UV)² is nonnegative exactly when W lies between cosh(|arcosh U−arcosh V|) and cosh(arcosh U+arcosh V), i.e. the weak triangle inequalities. This sign is reversed for a negative three-dimensional matrix. The m1,m2 explicit determinant expressions follow by expansion.

## 3. Singular thresholds are attained from the ordinary side

A perturbation lemma will be used. Let a real symmetric 4×4 matrix H0 have inertia (2 positive,1 negative,1 zero), kernel span{k}. Suppose E(t)→0 with ||E(t)||=O(ε(t)), ε(t)>0→0, and k^T E(t)k≥C ε(t) eventually for some C>0. Choose an orthonormal basis containing k/||k||. The complementary invertible 3×3 block retains its inertia under small perturbation; its inverse remains bounded. In its Schur complement the kernel-coordinate diagonal is at least C ε/||k||², and the cross correction is O(ε²). Thus the scalar Schur complement is eventually positive, giving total inertia (3 positive,1 negative), and det(H0+E)<0. This argument also covers independent rates without requiring a common lowest exponent.

### All-ideal case T<2M,m=3,K=0

Write D=diag(q_i), q_i=e^(−2t λ_i). The exact normalized perturbed matrix is H(t)=H0+D−D C D, where C has diagonal0 and offdiagonals 1/(4c_ij). Then D−D C D=D^(1/2)(I−D^(1/2) C D^(1/2))D^(1/2) is positive definite for all large t, since max q_i→0. It is a vanishing perturbation. H0 is nonnegative on its three-dimensional positive-plus-kernel subspace, so H(t) is positive definite on that subspace; H0's negative direction remains negative. Hence det H(t)<0. This argument is strict even if one rate is far smaller than all others.

### Mixed/zero-star limiting case T=2M,det H0=0

For triangle vertex i put q_i=e^(−2t u_i). For a strict star p_i<u_i put η_i=e^(−t(u_i−p_i)). Use exact congruence as above. Triangle diagonal corrections are q_i; triangle offdiagonal corrections −q_i q_j/(4c_ij). For an equality star the offdiagonal correction is −q_i/(4 y_i); for a strict star it is −c_i3 η_i−q_i/(4 c_i3 η_i), the latter term being o(η_i) since p_i>0. Put ε=Σ_i q_i+Σ_strict η_i. Thus E=O(ε). For any fixed kernel vector k=(k0,k1,k2,k3), with k3=Σ_i y_i k_i, its leading quadratic correction is

    Σ_eq [k_i²−k_i k3/(2 y_i)] q_i
    + Σ_strict k_i² q_i
    − 2 Σ_strict c_i3 k_i k3 η_i + o(ε).

We show every displayed coefficient is strictly positive. It then gives the hypothesis of the perturbation lemma.

* m=1, only y2>0. At equality b y2²=2ad the kernel vector with k2=1 is k=(-d/b,-a/b,1,y2). All coordinates nonzero; k0 k3,k1 k3<0, and the equality-star coefficient k2²−k2 k3/(2y2)=1/2>0.
* m=2, y0,y1>0 and y2=0. Write h=y0 d−y1 a, which is nonzero at the boundary h²=2bad. A kernel vector is k=(1,−a/d,−h(y0 d+y1 a)/(2 a d²),h/d), by substitution in H0. The strict-star product k2 k3<0. Equality-star coefficients for vertices0 and1 are respectively (y0 d+y1 a)/(2 y0 d) and a(y0 d+y1 a)/(2 y1 d²), respectively strictly positive. Again all coordinates nonzero.
* m=3, every y_i>0. The determinant-zero normalized 3×3 hyperbolic side Gram above is exactly the Gram of three distinct collinear positions at positive distances α,β,α+β, after permuting triangle vertices. Its null vector can be taken as K=(sinh β/sinh(α+β),−1,sinh α/sinh(α+β)). Verify directly from cosh/sinh addition, or from the linear relation of a middle point between two endpoints on the unit timelike hyperbola. The two positive entries have sum strictly between0 and1 since sinh(α+β)>sinh α+sinh β for α,β>0. Set k_i=K_i/y_i and k3=Σ K_i (strictly between−1 and0). Then each coefficient equals K_i(2K_i−Σ K)/(2 y_i²)>0: at the positive endpoint entries both factors positive, and at the middle entry −1 both factors negative. All coordinates are nonzero.

This proves ordinary finite geometry at every singular threshold. At such a limit K or H0 is rank3 with negative principal cofactors and kernel coordinates nonzero; the adjugate is a negative multiple of k k^T. In the T=2M cases the kernel signs above give exactly two positive and two negative entries, and in the all-ideal case the kernel must have a two/two sign split because a row with the lone sign would contradict zero diagonal and strictly negative offdiagonals. The normalized angle limit is thus an opposite π packet. At any singular threshold the actual cell is ordinary eventually, approaching exactly that flat angle vector; the singular boundary belongs to the ordinary asymptotic region, not to the eventually strictly flat region.

## 4. Actual global affine offset phase on the literal 18-cell carrier

Use actual CFMPLiteralBoundaryCarrier (#47835) and the exact owner rows/rate vector in #1499. The face maps, topology and multiplicities were independently verified there. Owner rows are (a,3,4,b,8,9) for

    (0,5),(0,5),(1,5),(1,6),(2,6),(1,6),(2,7),(0,7),(2,7),
    (1,5),(2,5),(2,5),(0,6),(0,6),(0,6),(1,7),(1,7),(2,7),

with rates w=(3,3,3,7,5,6,4,5,1,3). Change only the true-length intercept of owner5 to s∈R, all others zero. For b=5 the unique max opposite pair is 01/23, maximizing triangle is 023, and T=2M. Reindex so r is maximal triangle edge 23, o its opposite 01, a,d the two other triangle edges. The limiting raw cosine at r is exactly

    −ρ = −sqrt(c_r c_o²/(2 c_a c_d)) = −e^(s/2)/2,

clipped to [−1,1]. This follows from the same leading exponents as #1499's m1 tie: N leading −c_r² c_o, D1 leading 2c_r c_a c_d, D2 leading c_r². Thus all six b=5 cells are eventually ordinary iff s≤log4 (the equality included by §3), strictly flat iff s>log4. For the other twelve cells, neither the lengths nor the previous ordinary proof change.

Write θ=arccos(min(1,e^(s/2)/2)). The exposed face combination fixes all six limit angles in physical row b=5:

    (π−2θ, θ, θ, π−θ, 0, 0).

For b=6 and7 the unchanged rows in π units are (0,1/2,1/2,1/4,1/4,1/4) and (0,1/2,1/2,1/2,0,0). Counting actual owners, the limiting global target vector is

    (2π−4θ, 2π−4θ, 2π−4θ, 6π+6θ, 6π+6θ,
     6π−6θ, 3π/2, 3π, 3π/2, 3π/2).

All entries strictly positive for every finite s; θ<π/2. At s=log4, θ=0 and the six limiting packets are flat, but every actual cell is ordinary for sufficiently large time. At s>log4 exactly six actual cells are strictly flat, with the same limiting vector at θ=0. This is a concrete actual positive-target degeneration transition, with an exact single intercept threshold not visible in the pure ray fan. It is neither a full-turn escape nor a smaller minimum-six non-geometric full-turn counterexample.

## 5. Evidence and boundary

The exact replay expands each actual original Gram determinant as a Laurent polynomial in z=e^t for integer weights and rational prefactors c; it compares the signed highest nonzero coefficient to the complete theorem, plus independent rational kernel identities and positive perturbation coefficients on singular limits. It verifies deliberately singular m1/m2/m3 mixed and all-ideal matrices, and the actual 18-cell global phase diagram across s=log4. No floating point is needed. The theorem covers all positive real rates, finite real offsets, exact tie and singular cases. It does not classify nonlinear time-dependent offsets or arbitrary escape sequences; fixed common-cosh ray ideal asymptotics and prior nonflat vertex-gauge compactification are credited as separate prior project results, not repeated KPI counts.

## 追加锚（本行以下为增补区）
