# RT: sharp universal ternary four-contact theorem

For every actual optimal row with at most three positively priced labels at 0<t<1, at most four true tight product contacts preserve both full moment matrices. An explicit new rational actual ternary incidence row proves four are necessary in the worst case. A positive affine-line tight family also has fixed denominator ratios; in dimension three this forces symmetrizability and two contacts. All statements refer to the effective finite incidence model, not unrestricted RT.

# RT exact ternary contact compression to at most four true contacts

Dec 29 2026. Complements arbitrary stationary-flow compression and saturated-face exact classification #1454. Uses actual positive effective row matrix M=tJ+B≥t, 0<t<1, exact product-law dual, and known independently reviewed symmetrizable optimum bound #1447. No full RT solution. For ANY optimal row whose positive-priced support has cardinal at most three, the exact full moment pair L,N admits a replacement with at most FOUR tight product contacts (at most TWO for at most two labels), preserving both matrices, global prices and normalization. No diagonal saturation or gauge assumption for the ternary four-contact bound. All unsaturated cases addressed below.

## Eliminate destination law, exact polynomial zeros

For probability p on positive-price support, let r_i=(Mp)_i>0, T(p)=Σ_i p_i/r_i²>0. Cauchy gives (Σ√(p_i q_i))²≤(Σ p_i/r_i)(Σ r_i q_i), so full row gate is equivalent to f(p)=Σ p_i/r_i≤1, since q_i proportional to p_i/r_i² attains Cauchy equality. A normalized pair is tight iff f(p)=1 and q_i=p_i/[r_i² T(p)] (uniqueness of Cauchy equality with r>0 and p probability). Same support follows directly. This overlaps exact prior row resolvent; here it supplies a contact-variety description. On a face with s labels, clear positive denominators:
 P(p)=∏_{i∈support face} r_i − Σ_i p_i∏_{j≠i}r_j ≥0.
For s=3 this is a homogeneous cubic, restricted to the probability triangle an ordinary polynomial of degree≤3; zeros exactly tight source p. Boundary contacts are also zeros of this full polynomial since r_i positive and omitted p_i=0.

## Boundary contact classification

Let a_i=Mii−1≥0 by singleton feasibility. On a two-label face the residual expands into
 a_i z_i²+a_j z_j² + (√Mij y_i x_j−√Mji y_j x_i)^2 +2(√MijMji−1)z_i z_j.
Feasibility on this face iff c=√MijMji≥1−√(a_i a_j) (trivial if RHS negative), as follows setting square to zero with arbitrary nonnegative z and requiring binary quadratic copositivity. For positive co-support tightness, square must vanish and the binary quadratic zero. If a_i=a_j=0, positive pair tightness iff c=1, with all positive z ratios possible; actual M on this pair reciprocal, so q ratio gauge fixed, moments L,N determined by positive gauge and local 2×2 CP L. Such a pair-supported law can be compressed to ≤2 true tight contacts preserving L,N: choose one pair factor using full first diagonal when cross>0, fill residual second singleton; if cross zero use singletons. Both singletons tight because a_i=a_j=0. If exactly one a positive, quadratic strictly positive for positive z (c≥1), so no positive two-support contact. If both a positive, equality possible only c=1−√a_i a_j>0 exactly and z ratio fixed √a_i z_i=√a_j z_j; square equality fixes amplitude ratio y_j/x_j=√(Mij/Mji) y_i/x_i, thus normalized p unique (from z ratios and relative gauge), q unique above. Singleton contact iff a_i=0.

On support s=1 trivial. For s=2, if both positive a, one pair contact at most, if exactly one positive a only one singleton, if both saturated pair gauges as above or two singletons only; all moment laws have ≤2. Hence assume s=3.

## Interior zero structure of ternary nonnegative cubic

A nonnegative polynomial of degree≤3 on open triangle cannot have two distinct interior zeros along any line without vanishing identically on that line: restriction polynomial nonnegative in neighborhoods of both interior points, each zero even multiplicity at least two unless polynomial identically zero; degree≤3 contradiction. Thus if at least two interior zeros, P vanishes on their full line ℓ=0. If P not identically zero, it factors as P=ℓ² L with affine-linear L (possibly constant nonzero). Proof divide the polynomial by affine linear coordinate ℓ, restriction to line vanishes identically, so P=ℓ U. At every line point inside open triangle gradient vanishes by interior minimum; differentiating normal coordinate gives U=0 on an open line segment, hence identically on line, so ℓ divides U. Since P≥0 and points outside line dense in triangle, L≥0 on whole triangle. Nonzero affine-linear L then strictly positive on interior (otherwise an interior minimum 0 forces all directional derivatives zero, hence identically zero). Consequently every interior zero is on this same line, and intersections with the closed triangle are an interval with two distinct endpoints on boundary.

If P identically zero, every singleton tight (a_i=0). If all a_i=0 and there exists any full-support tight pair, square decomposition proves every Mij Mji=1 and the same ratio gauge holds simultaneously on all three labels. Hence M positively diagonally symmetrizable, and by established #1447 exact optimal row contacts compress to ≤2 preserving L,N (PSD automatic on priced support). If all a_i=0 with no interior tight, #1454 saturated-face characterization supplies ≤3 preserving L,N for any fixed maximizing price pattern. Thus we need only cases with at least one unsaturated diagonal a>0, P not identically zero.

### A. At most one interior zero

If all three a positive, no pure singleton, each pair face has at most one tight interior point, plus at most one full support point: total ≤4 actual normalized atoms. If exactly one a=0 (two positive), only its singleton and at most one pair of two positive a, plus one full point: total ≤3. If exactly two a=0, boundary law supported solely on their common edge (including vertices), which either has both singletons only or full pair-gauge contact family and compresses to ≤2 preserving full moments; add at most one full point =>≤3. Cases with no full-support zero included.

### B. Two or more interior zeros, line interval

If all three a positive, all vertices strictly nonzero P (since vertex f<1 and positive denominators), so ℓ nonzero there and L>0 at all vertices. Hence L>0 on entire closed triangle, all zeros exactly on line interval including boundary. If exactly one a=0, boundary zero set has at most two points (its singleton and at most one positive-support point in opposite edge), since mixed saturated/unsaturated edges have no positive pair contact. The interior line gives two distinct boundary endpoints, both zeros by continuity; hence these exhaust all possible boundary zeros. Thus every tight contact again lies on line interval. If exactly two a=0, boundary zeros lie entirely on one common edge; it is impossible for a line through open triangle to have two distinct boundary endpoints on the same edge (would be that edge itself). Hence this case cannot have a line of interior zeros. We have exhausted all possible ternary tight contact sets under at least one unsaturated diagonal.

## Exact rational-function quadrature on the line, preserving full L,N

Parameterize its closed triangle intersection as p(s)=p_0+s v, s∈[l,u] finite real interval. All r_i(s)=Σ_j Mij p_j(s) affine positive throughout by M≥t. For each actual tight law point on this interval, q_i=p_i/(r_i² T). Full moment matrices
 N_ij(s)=p_i p_j/(r_i² T),  L_ij(s)=p_i p_j/(r_i r_j T)
(the square roots cancel because p≥0 and r,T positive). Take common positive denominator
 D(s)=T(s) ∏_{i=1}^3 r_i(s)^2=Σ_i p_i(s)∏_{j≠i}r_j(s)^2>0.
Every N or L entry is a polynomial of degree≤6 divided by D (for L offdiag cancellation leaves product of four r factors, for diag same as N). Thus if original law weights λ_a supported at s_a, reweight positive finite measure μ=Σ (λ_a/D(s_a)) δ_{s_a}. There is a positive ≤4-node quadrature on [l,u] integrating every polynomial degree≤6 for μ. Elementary proof: if ≤4 atom positions done. Otherwise inner product on polynomials degree≤4 is positive definite (nonzero degree≤4 polynomial cannot vanish on ≥5 distinct support points); choose monic degree4 polynomial orthogonal to degrees≤3 by Gram-Schmidt. It has four simple real sign-changing roots in open convex hull of support: otherwise product of its sign-changing linear factors inside that hull has degree≤3, and multiplying original by this product has constant sign (possibly reverse) on hull and nonzero at some support point, contradicting orthogonality. Here roots outside hull, complex roots and even multiplicities do not change sign on open hull; endpoint zeros do not change sign inside. Therefore four distinct real roots s_k∈[l,u]. Interpolate on them with degree3 Lagrange cardinal polynomials l_k. Define weights ω_k=∫l_k dμ; division by the degree4 orthogonal polynomial proves exactness through degree7, since remainder degree≤3 and quotient≤3 integrate orthogonally and vanish at nodes. Applying to l_k² (degree6) gives ω_k=∫l_k² dμ>0 (finite μ has ≥5 support, l_k nonzero polynomial degree3). This proves exact positive quadrature, not approximate discretization.
Return actual contact law at nodes with weights λ'_k=ω_k D(s_k)>0. All nodes in line interval are true tight contacts. Every N and L entry integral unchanged by polynomial exactness, hence law normalization (Σ N), physical cap prices and exact global optimal objective unchanged. At most 4 contacts.

Thus ternary ≤4 theorem is rigorous even when full contact set contains a continuous line, not a finite-sampling result. It improves generic stationary-flow bound 3²−3+1=7 and preserves full L,N. The initial upper argument leaves sharpness between 3 and 4; the exact four-contact construction in the latter part settles it. Independent mathematical proof review PASS.


## Stronger structural supplement: any ternary interior-zero line is diagonally symmetrizable

This eliminates the need for quadrature at an OPTIMAL ternary row with continuum full-support contacts, though the previous quadrature argument remains valid for arbitrary feasible line contacts and preserves full moments.

General lemma in ANY arity: if a nondegenerate affine line segment p(s) lies in positive orthant and consists entirely of tight source laws, then the positive affine functions r_i(s)=(Mp(s))_i are all proportional on that segment (including all constant case). At every interior positive source p, homogeneous f(p)=Σ p_i/(Mp)_i attains global maximum 1 on open positive orthant, so each partial derivative vanishes:
 1/r_j = Σ_i p_i Mij/r_i².
These are rational identities in real s because equality holds on open segment; multiply all denominators to obtain polynomial identity. Suppose some r_i is nonconstant. Partition nonconstant denominators by their real roots. For any class J with root s0, write r_i=c_i r(s) (i∈J), choosing common affine r with root s0 and c_i≠0 (all positive on the interval after choosing r>0 there). If some j is outside J (including a constant denominator), then 1/r_j and every term with i outside J is finite analytic at s0. The contribution from J is exactly
 [Σ_{i∈J} p_i(s) Mij/c_i²]/r(s)^2.
Its numerator is affine, nonzero because all p_i(s)>0 and Mij≥t>0 on the open segment. Such nonzero affine polynomial cannot vanish to order 2 at s0, so this term has a nonremovable pole, contradiction to rational identity (equivalently multiply by r² and all other denominators, obtaining double-root divisibility). Thus no j outside J; all r share the same root and are proportional. If no nonconstant denominator, all r constant and hence proportional. The lemma requires strict positive M and positive source p across segment; both hold on supported face.

It follows that all contacts along the segment have a common positive diagonal gauge: pick fixed positive h with r_i(s)=R(s)/h_i, R(s)>0. Tight destination q_i=p_i/[r_i² T]=h_i² p_i/H(p), H(p)=Σ h_i² p_i. Choose x_i=√p_i, y_i=h_i√p_i/√H, so z_i=h_i p_i/√H. With S_ij=(h_i/h_j) Mij (not yet assumed symmetric), the tight homogeneous derivative equations in x,y give S z=Z 1 and Sᵀ z=Z 1: indeed (S z)_i = h_i/√H Σ_j Mij p_j = R/√H = Z since f=Σ h_i p_i/R=1. Similarly (Sᵀ z)_i =(1/(h_i√H))Σ_j Mji h_j² p_j; derivative identity above gives Σ_j Mji h_j²p_j=R h_i, so also R/√H. Thus (S−Sᵀ)z=0 for every segment p. Distinct normalized probabilities p(s1),p(s2) are linearly independent (sum each=1), and positive diagonal scaling to z preserves linear independence. For arity3 a real skew-symmetric 3×3 matrix with kernel dimension≥2 must vanish (rank≤1, but nonzero skew has some principal 2×2 nonzero determinant). Consequently S symmetric and row positively diagonally symmetrizable on its positive-price support. By #1447 proof this active supported face has PSD slack and at most 2 tight contacts preserving full L,N. The #1447 argument only concerns restricted priced support, so no gauge assumption outside support needed. In any arity, same proof gives skew kernel dimension ≥affine dimension+1 for a tight convex affine patch, hence symmetrizable if affine dimension≥arity−2.

Therefore the only possibly four-needed ternary case is at least one unsaturated diagonal, exactly one full-support tight source law, plus boundary contacts. Cases with at least two distinct interior zeros compress not just to four but to at most TWO at optimum. The independent quadrature argument is retained as a distinct direct exact preservation proof and general tool; the stronger line symmetrization lemma is independent of quadrature. Independent supplement mathematical review PASS.

Independent original ternary four-contact mathematical audit PASS. Author Fraction replay EXIT0: 120 actual positive gauge line rows (one saturated and two unsaturated diagonals), 28,080 full exact L,N contact moment checks, 480 exact orthogonality identities, 480 root signs on rational isolating grids, 2,160 exact degree-six polynomial divisions/integral remainder checks. Actual line gates follow rank-one PSD gauge slack VVᵀ, not sampled feasibility. Author quadrature replay in companion experiments. Independent line symmetrizability supplement PASS.


# RT sharp four-contact ternary optimum via a generalized Choi boundary row

Dec 29 2026. This closes exact sharpness of the general ternary four-contact compression theorem (companion note): even a single actual row with k=1, integer branch n=(1,2,3), rational caps strictly below one can force exactly FOUR distinct tight product probability contacts in every maximizing dual law, not only the previously exhibited three. The positivity theorem used is prior art; novelty here is the actual incidence price/cap assignment, explicit optimal law and universal minimum contact count. No unrestricted RT or arbitrary CPTP new proof.

## Actual positive row and prior theorem

Set r=99/100, D=r²−r+1, a=(1−r)²/D=1/9901, b=1/D, c=r²/D. Then 0<a<1, b>c>0, a+b+c=2 and bc=(1−a)². Let M^0 be cyclic 3×3 with diagonal 1+a, forward entries b on 0→1→2→0, reverse c. For any real x,y, residual Q_{M^0}(x,y)=Σ M^0_ij y_i² x_j²−(Σ x_i y_i)^2 equals yᵀ Φ[a,b,c](xxᵀ)y with generalized Choi map Φ(X) diag(a x_ii+b x_next,next+c x_prev,prev) and negative offdiagonals −x_ij. The prior positivity criterion of Cho–Kye–Lee, *Generalized Choi maps in three-dimensional matrix algebra* (1992, https://www.sciencedirect.com/science/article/pii/002437959290260H), states for 0≤a<2 that positivity holds iff a+b+c≥2, and when a≤1 also bc≥(1−a)²; see exact formula (1.2) and Theorem 1.1 in Chruściński–Marciniak–Rutkowski, *Generalizing Choi-like maps*, https://arxiv.org/pdf/1802.05558, pp.0–1 of PDF. Ha–Kye, *Entanglement witnesses arising from exposed positive linear maps*, https://arxiv.org/pdf/1108.0130, section 4, condition (7) and parameterization near equations (8)–(9), explicitly studies this boundary family (their b,c orientation reversed). Conditions hold exactly here; hence M^0 has full arbitrary probability-pair gate. This is a use of known positivity, not a claim of rediscovery.

Gauge g=(1,b/c,(b/c)²)=(1,r^{-2},r^{-4}) transforms M=(g_j/g_i) M^0_ij. Map original amplitudes to x'_i=x_i/√g_i,y'_i=√g_i y_i; exactly preserves each product coordinate z and Q, so gate remains valid. The transformed M has diagonal 1+a, every upper entry U=b²/c, every lower entry t=c²/b. Put loss t=c²/b=96059601/99010000∈(0,1), B=M−tJ≥0. Since U/t=(b/c)^3>1, any symmetrizing gauge would require h_j/h_i=√(U/t)=r^{-3} for every i<j, contradictory on the triple. Thus row is genuinely non-diagonally-symmetrizable.

Let actual physical branch n=(1,2,3), reference k=1, hence all route costs Cij=n_i. Set γ_j=Σ_i n_i B_ij, exact cap spending. Then
 γ=(299/10000,11771497/98010000,4420499/16335000),
 each strictly between zero and one. These are rational remaining-source-cap inputs; no unit-private-singleton realization asserted.

## Exactly four possible tight product types

For M^0 the full-support contact x=y=(1,1,1) is tight (every row sum 3). Each pair of labels has a nonzero contact because a>0 and √bc=1−a: in the known two-label quartic square identity the binary quadratic is a(z_i−z_j)². Tight pair forces z_i=z_j and √b y_i x_j=√c y_j x_i on original forward edge, hence y_i x_j=r y_j x_i. Choose z_i=z_j=1, x_i=y_i=1, x_j=√r,y_j=1/√r for forward edge. This determines unique normalized product pair on the pair face. All singleton contacts impossible since Mii=1+a>1. By gauge transformation exactly those same supports and contacts are tight at M; it bijects normalized ray contacts. The companion ternary cubic/affine-line symmetry lemma proves a nonsymmetrizable positive 3-label row cannot have two distinct full-support tight source laws (would give interior line of cubic zeros, then common denominator gauge and skew nullity forcing symmetry). Hence there is exactly ONE full-support normalized tight pair and three distinct pair-supported normalized tight pairs, no additional types. Could alternatively use known generalized Choi zero analysis but not needed. All amplitude choices below are homogeneous, with law weights absorbing normalization.

Define u≥0 coefficient of full triple type and s01,s12,s02≥0 coefficients of z=1 pair-edge types (all homogeneous as above). Aggregated L diagonal and offdiag:
 L00=u+s01+s02; L11=u+s01+s12; L22=u+s12+s02; Lij=u+sij.
Original forward pair gives N^0_forward=u+r sij, reverse=u+sij/r. Transformed N has multipliers g_i/g_j. Thus active upper entries
 N01=r²(u+r s01), N12=r²(u+r s12), N02=r⁴(u+s02/r);
 reverse
 N10=(u+s01/r)/r², N21=(u+s12/r)/r², N20=(u+r s02)/r⁴,
 and Nii=Lii. Each type is true tight; scaling and normalization preserve exact Q=0 and these moments.

## Explicit rational attained dual

Choose u=1 and
 s01=90319793320300/4148600127903,
 s12=189109700/8821197,
 s02=9027701497/882119700.
All strictly positive. Let π_i=Lii/n_i, giving
 π=(13692558331157903/414860012790300,617530290399/27936701198,32346567/2970100).
Direct exact rational algebra/replay verifies N_ij≤π_j n_i on every route, equality for each diagonal and upper route (=all B>0), reverse strict. Thus exact tight energies give
 ΣL=t ΣN+Σ_j π_j γ_j
because γ exact cap spending and price equality on positive allocations. Divide weights and π by positive ΣN to get normalized exact full product-law dual achieving t. Candidate feasible, weak bound proves global optimum at t. All four moments and cap inputs rational.

## Universal minimum of four

Take ANY exact maximizing finite product law, with its nonnegative common source prices π. By complementary equality at this candidate each positive-weight product must be tight (there are exactly four types), N_ij≤π_j n_i, equality whenever B_ij>0. At least one π positive due normalization. Diagonal positive B forces Lii=π_i n_i; upper active B_ij>0 for i<j forces if π_j>0, N_ij>0, so common support i,j in some tight contact, Lii>0 and hence π_i>0. Therefore positive-price support is a nonempty initial segment in order 0,1,2. No singleton type, so segment {0} impossible. Segment {0,1} permits only pair01; then u=s12=s02=0 and s01>0; exact N01=π_1 n_0 and π_1=L11/n_1 implies r³ s01=s01/2, hence 2r³=1, false for r=99/100. Thus all three prices positive, though even without this propagation the following linear equations cover zero-priced cases via exact price equality.

For ANY law (nonnegative coefficients u,s), exact diagonal prices π_i=Lii/n_i and three upper prices force:
 2r²(u+r s01)=u+s01+s12,
 (3/2)r²(u+r s12)=u+s12+s02,
 3r⁴(u+s02/r)=u+s12+s02.
Equivalently the linear system in s=(s01,s12,s02):
 [(2r³−1), −1, 0]·s = (1−2r²)u,
 [0,(3r³/2−1),−1]·s = (1−3r²/2)u,
 [0,−1,(3r³−1)]·s = (1−3r⁴)u.
Its determinant (2r³−1)[(3r³/2−1)(3r³−1)−1] is strictly nonzero at r=99/100 by exact rational arithmetic (first factor positive, bracket negative). Thus u=0 implies all coefficients zero, violating normalized law; u>0 implies s_i=u times the explicit strictly positive weights above, unique ray. EVERY maximizing law therefore has positive weight on all four distinct tight normalized types. Exactly four needed and attained. Together with universal at most four theorem, sharp worst-case minimum is exactly FOUR for three positively priced labels, despite previous saturated-face exact min only up to three. This is an explicit new single-row ternary instance with rational caps.

Scope: prior generalized Choi positivity supplied by identified primary theorem; new result is exact physical allocation/global optimal dual/contact lower. Actual finite incidence model and written strong dual; not entire RT or kernel-native theorem. Independent mathematical and exact separate witness replay PASS.

Author exact Fraction replay EXIT0: all four homogeneous amplitude product moment energies, gauge transform, exact rational physical caps, all active/reverse price conditions, total dual equality, all three linear witness equations, and determinant −121981289560731909/1000000000000000000<0. Also 2r³>1, all four weights positive. Author sharp witness replay in companion experiments. Prior Choi gate positivity is analytically cited, not inferred by sampled tests.

Independent exact quadrature replay PASS: 24 positive rational measures with 5–9 support points, 96 orthogonality identities, 192 degree≤7 exact integration/remainder identities, 24 exact Sturm four-simple-interior-root checks; 35 arbitrary positive affine ray panels, 630 degree≤6 moment numerator controls, 1,890 exact L,N entry comparisons. Independent literal sharp witness replay PASS: constructs squared amplitudes independently, solves 3×4 active-price nullspace, verifies exact positive weights, caps, reverse-price gaps and dual equality. All four replay files in [experiments #4061](https://github.com/the-omega-institute/trureturing-experiments/pull/4061), exact head 9414d3e6204df77d4f79c7979a030ed2d6b94833. Full independent mathematical proof PASS, with prior Cho–Kye–Lee positivity attributed precisely above.


## Self-contained elementary positivity and complete zero classification (supplement)

Prior Cho–Kye–Lee positivity remains credited; the following direct cyclic polynomial identity independently verifies our exact parameter family and avoids relying on external theorem for gate validity or the zero-set classification.

For parameter 0<r<1, D=r²−r+1, d=2r²−3r+2 and arbitrary nonnegative source coordinates x,y,z, let
 R_0=d x+y+r²z, R_1=r²x+d y+z, R_2=x+r²y+d z.
These equal D times base row matrix M^0 times p. All R_i strictly positive for nonzero p because d,r²,1>0. Cleared numerator of 1−f(p) is
 P(x,y,z)=R_0 R_1 R_2−D(x R_1 R_2+y R_2 R_0+z R_0 R_1),
since f=Σ p_i/(M^0 p)_i=D Σ p_i/R_i. P cyclically invariant. Rotate cyclic labels so minimum coordinate is z=w≥0, x=w+u,y=w+v with u,v≥0. Exact polynomial expansion yields the particularly short identity
 P(w+u,w+v,w)=(r−1)²[(r u−v)²(r²v+u)+w D²(u²−u v+v²)].
This is verified by formal expansion or exact symbolic ring manipulation. Every factor on right nonnegative (u²−uv+v²=(u−v)²/2+(u²+v²)/2), proving P≥0 and hence full actual row gate by the homogeneous Cauchy reduction. Moreover 0<r<1 implies strict vanishing classification: if w>0, P=0 iff u=v=0, so unique full-support source p proportional (1,1,1); if w=0 and p nonzero, then r²v+u>0 and P=0 iff v=r u with u,v>0, giving the three cyclic pair supports proportional (1,r,0). No singleton. q uniquely proportional p_i/(M^0 p)_i²; on these rays they are exactly the homogeneous amplitude contacts already given. Gauge transform bijects ray contacts. Thus the witness full gate and its exact four-type classification now follow solely from elementary exact polynomial identity plus Cauchy, and no use of the stronger affine-line symmetrizability theorem is needed for its lower certificate (the general theorem remains independently valid). Prior generalized Choi map positivity is still cited for historical attribution, not a new claim of resolving that prior result.

Independent mathematical and exact replay PASS for original sharp witness; this elementary supplement independent mathematical audit PASS.

Elementary polynomial author replay EXIT0: symbolic SymPy exact expansion of identity and cyclic invariance, 4,800 exact Fraction nonnegativity/equality comparisons and 160 exact intended zero rays, including literal r=99/100. Independent separate exact symbolic replay PASS: 2,912 rational inputs,192 literal zero rays and formal cyclic/coefficient expansion. Both exact polynomial replays in updated [experiments #4061](https://github.com/the-omega-institute/trureturing-experiments/pull/4061), head 28b665687665d6f2021a46d06dec214b76826d26.
