# All-independent quaternionic H³ quartets do not exist: maximal MUB classification

Two fresh independent full mathematical audits and exact replays PASS. This excludes the last all-independent quaternionic four-basis branch; the maximal-set classification corollary below uses prior protected triple and quartet results, not unrestricted complex dimension-six MUB. Primary Chterental–Đoković arXiv0708.4051 Problem6.3 (four-basis distinction), MacGregor Hexagon2612.01010v2 (and v1 PDF Lemma1 polynomial trace proof) credited. Protected prerequisites #1639 intrinsic tensor/discriminant + coherent labels; #1873 all intrinsic shapes distinct; #1874 nonminimum mean/skew signs; #2118 MUB_GLOBAL_PAIR_PROJECTION_TRANSVERSALITY.md §2 smaller-anchor normalized-mean uniqueness; MUB_KRAMERS_QUARTET_DEPENDENCE_ALL_OR_NONE.md; MUB_KRAMERS_GLOBAL_QUARTET_COMPACTNESS.md; actual Jordan chart and max-shape critical theorem (jan02-mub-global-critical-divisor.md).

## 1. Critical B at global maximum, with A SMALLEST

Assume actual all-independent quartet exists. Protected compactness gives quartet realizing global maximum intrinsic shape. Sort four distinct shapes C_A<C_B<C_C<C_D; D globally maximal. Prior max-shape critical theorem forces B SECOND SMALLEST extension derivative singular (B omitted, fixed triple A,C,D includes maximal D; actual local triple perturb increasing D shape + IFT would contradict maximum). A is smallest, not max. We prove B derivative nonsingular for ANY actual independent quartet so ordered.

Normalize A=I,B=F,C=diag(p)F,D=diag(q)F; coherent all-four-positive-discriminant actual ray labels. p=alpha+beta J,q=gamma+delta J,h=conj(p) q pointwise. All unit, both cyclic component autocorrelations vanish on p,q,h. All three A profiles full support distinct, common positive affine order. Thus x_i=|alpha_i|²,y_i=|gamma_i|² satisfy y_i=b0+n x_i,n>0.

Actual B ray-space tangent dim12 of Sp(3)/Sp(1)^3; MU-to-A derivative rank4 by literal commutator/Jordan K_AB isometry (prior physical tangent theorem). Row-diagonal Sp1³ orbit preserves MU-to-A, dim8 since pointwise projective stabilizer of F common complex circle (column0 forces common quaternion; column1 commutes primitive omega). Orbit tangent equals 8D MU-to-A derivative kernel. Therefore any critical nonzero physical B tangent can be represented by moving B=diag(exp(-t u_i))F, imaginary u_i=i t_i+z_i J (real t_i, complex z_i). After common left gauge exp(tu_i) A rays unchanged and B=F again; relative moving rows p(t)=exp(tu_i)p_i, q(t)=exp(tu_i)q_i, h(t)=h EXACT. Both p,q complex cyclic autocorrelations vanish mod t² by critical MU derivative. A common u_i=i t0 is pure gauge (scalar commutes F), no physical variation. Prove any such tangent pure gauge.

## 2. First-order actual shape transport, including nonintegrating tangent

Work in dual numbers R[e]/e² with complex/quaternion extensions and conjugations. Actual unit and flat equations of p,q,h hold exactly modulo e². MacGregor Lemma1 proof in v1 PDF lines378–573 uses only finite matrix products, unit identities and substitutions sum cyclic products=0, no nonconstant division; therefore polynomial signed area-zero identity holds to first order. Apply to inverse p and fixed h (their relative q), whose first profiles are x and h's fixed distinct profile (inverse p has same |alpha|²). Thus xdot affine along same profile, xdot_i=a+b x_i (centered derivative proportional to fixed h), likewise ydot_i=c+d y_i.

Re-anchor at FIXED C: choose fixed A or D as Fourier reference, fixed unitary/gauge. B's first-order ray tangent maintains MU-to-C; by same physical pair derivative rank and row orbit tangent equality, represent this first-order B tangent by actual diagonal row phases relative to fixed C coordinate. The chosen row curve matches original ray derivative; right phases irrelevant. Fixed A,D trio unchanged. Applying same algebraic MacGregor identity mod e² at C makes ABC profile derivative affine with its own scaling b_C. The signed Vandermonde transport #1639 is valid mod e²: intrinsic symmetric T=1−9 Re tr(P_a P_b P_c) and four Fourier modes follow by algebraic unit/MU overlap equations, which hold to first order; cyclic coefficient transport linear; Vandermonde identity from cubic products and norm formulas, canceled actual component products nonzero (units in dual ring). Fixed label sign reversals may be constant in two charts and do not affect logarithmic derivative. For a nonzero discriminant, an affine profile derivative a+b x differentiates all three gaps with same factor b, hence signed discriminant derivative 3b times itself. At C gives 3b_C, so b_C=b. Therefore vdot_A=2b v_A, vdot_C=2b v_C. Exact norm–variance identity k_C²−k_A²=(2/3)(v_C−v_A) from #1639 similarly holds mod e². This uses no assumption tangent integrates to actual quartet curve. Analogous D in ABD.

## 3. Mass tangent forced one scalar, with strict nondegenerate triangle proof

For ABC at A use mean m, variance v=sum(x_i−m)², skew μ=prod(x_i−m), S_x=sum x=3m,U_x=sum pair products,P_x=prod x. Complement bar subscript denotes 1−x (NOT second profile y). k_A=2m−1. Literal L_m=conj(alpha_s)alpha_t (cyclic s=m+1,t=m+2)=Acoef omega^m+Ccoef omega^-m; M from beta=Bcoef omega^m+Dcoef omega^-m. Set da=|Acoef|²−|Ccoef|², db=|Bcoef|²−|Dcoef|². Exact #1639 k_B=db−da,k_C=db+da. Since C_B<C_C ⇒ k_B²<k_C² ⇒ da db>0. Both triangles nondegenerate and same sign, k_C common sign. Literal 3da²=4P_x S_x−U_x² (Heron from L lengths and zero sum), similarly beta. Cauchy U_x²>=3P_x S_x, full support S_x<3, hence da²<=P_x S_x/3<P_x; similarly db²<P_bar. Strict.

Heron Ha=da²=m⁴−m²v+4mμ−v²/12, Hb=db²=(1−m)^4−(1−m)²v−4(1−m)μ−v²/12; P_x=m³−mv/2+μ, P_bar=(1−m)³−(1−m)v/2−μ. ∂mHa=4P_x, ∂mHb=−4P_bar. Under xdot=a+b x affine, vdot=2b v, μdot=3b μ, so
 dadot=2b da+2a P_x/da, dbdot=2b db−2(a+b)P_bar/db.
Differentiate k_C²−k_A²=(2/3)(v_C−v_A):
 k_C(kdot_C−b k_C)=k_A(kdot_A−b k_A)=k_A(2a+b).
Let U=a,V=a+b, P=2P_x/da,Q=2P_bar/db; kdot_C=2b k_C+U P−V Q, b=V−U. Linear equation:
 U[k_C(P−k_C)−k_A]+V[k_C(k_C−Q)−k_A]=0.
Not identically zero: if both coeff0, adding k_C P=k_C²+k_A and k_C Q=k_C²−k_A gives P+Q=2k_C. Same sign da,db then P_x/|da|+P_bar/|db|=|da|+|db|, contradiction strict Heron inequalities. Kernel contains (U,V)=(da,db): substitution equals k_C[db²−da²+2(P_x−P_bar)−k_A]=0 by exact elementary identity Hb−Ha+2(P_x−P_bar)−(2m−1)=0. Thus kernel exactly this line:
 a=κ da, a+b=κ db,b=κ k_B, **xdot_i=κ(da+k_B x_i)**.
On face ABD likewise (B<D, both triangles same-sign nonzero), parameter κ' and ydot_i=κ'(da'+k'_B y_i).

## 4. Literal phase response sign and normalization

Write alpha_i=sqrt(x_i)exp(i φ_i), beta similarly ψ; real phase derivatives full support. X_i=1/x_i,G_x real Gram of L_i: Re(L_i conj(L_j)). Restrict mean-zero row plane E with normalized cos/sin basis. F_R:E→R² rows Re L,Im L; det F_R=(3/2)da since L=(Acoef+Ccoef)cos+i(Acoef−Ccoef)sin, each real basis norm factor sqrt(3/2). E0 φ=(φ_t−φ_s)_i acts in basis as sqrt3 J0 with J0=[[0,-1],[1,0]]. Differentiate sum L=0:
 F_R E0 φdot=−(1/2)J0 F_R(xdot/x),
 common term sum xdot/x canceled. Since E0^-1=−E0/3 and F_R J0 F_R^T=(det F_R)J0, obtain
 φdot=constant−sqrt3/(9 da) G_x(xdot/x).
G_x kills constant vector, so affine xdot gives φdot=ℓα−a sqrt3/(9 da) G_x X. For complement variation −(a+b)+b(1−x), beta ψdot=ℓβ+(a+b)sqrt3/(9 db)G_bar Y,Y_i=1/(1−x_i). Hence
 φdot_i=ℓα−κ sqrt3/9(G_x X)_i,
 ψdot_i=ℓβ+κ sqrt3/9(G_bar Y)_i.
Exact first-order values, not numerical approximations.

## 5. Common left quaternion generator polynomial

δp=u p,u=i t_i+z_i J ⇒ αdot=i t α−z conj(β), βdot=i t β+z conj(α). ζ_i=−z_i conj(α_i β_i). Then conj(α)αdot=i t_i x_i+ζ_i, conj(β)βdot=i t_i(1−x_i)−ζ_i. Thus xdot=2Re ζ, φdot=t_i+Im ζ/x, ψdot=t_i−Im ζ/(1−x). So t_i=x_i φdot+(1−x_i)ψdot, Im ζ=x_i(1−x_i)(φdot−ψdot), |ζ_i|²=x_i(1−x_i)|z_i|².

G_x ii=P_x/x_i, offdiag (P_x/x_k−P_x/x_i−P_x/x_j)/2 by literal triangle sum. Direct expand:
 x_i(G_x X)_i=3x_i²−A_x x_i+B_x,
 A_x=S_x+U_x²/(2P_x),B_x=3U_x/2.
Same complement formula. S_x+S_bar=3,U_bar=U_x+3−2S_x,B_bar−B_x=−9k_A/2.
Let ell=ℓα−ℓβ. Then actual t_i affine, t_i=t0+T x_i, T=ell−κ sqrt3/9(6−A_x−A_bar). Gauge common i shifts t0 only.
x(1−x)(G_x X+G_bar Y)=(3−A_x−A_bar)x(1−x)+B_x+(B_bar−B_x)x. Thus define X0=x_i(1−x_i), J_x=−2x_i²+(2S_x−1)x_i−U_x:
 ζ_i=κ(da+k_B x_i)/2+i[T X0+κ sqrt3 J_x/6].
This is common generator, not extra relative phase.

Square/divide X0:
 |z_i|²=T²X0+(Tκ/sqrt3)J_x+κ² K(x_i),
 K=(da+k_B x)²/(4X0)+J_x²/(12X0).
R²=(da+k_B x)²=Ha(1−x)+Hb x−k_B² X0 (since 2da k_B=Hb−Ha−k_B²). Thus R²/X0=Ha/x+Hb/(1−x)−k_B². J_x(0)=−U_x,J_x(1)=−U_bar, polynomial division gives
 J_x²/X0=U_x²/x+U_bar²/(1−x)+[-4S_x²+12S_x−4U_x−4x²+(8S_x−8)x−9].
On each of three profile roots, 1/x=(x²−S_x x+U_x)/P_x by their cubic, complementary analogous. With Ha=(4P_x S_x−U_x²)/3,Hb analogous, expand:
 K(x_i)=(2/3)x_i²+(1−2S_x)x_i/3−S_x/3+2U_x/3−k_B²/4+1/4.
Therefore |z_i|² is a quadratic polynomial on the three distinct actual x_i, with coefficients
 A2=−T²−2D0, A1=T²+(2S_x−1)D0,
 D0=Tκ/sqrt3−κ²/3.
Constant irrelevant. All divisions valid by full support.

## 6. Common generator compare ⇒ forbidden smaller-anchor normalized mean

For q use primes, y_i=b0+n x_i,n>0. Same actual t_i, |z_i|² on each row. Since t=t0+T x=t0'+T' y, three distinct rows give T'=T/n, constants unconstrained. Put r=n κ',D1=T r/sqrt3−r²/3. q quadratic coeff in y is (−T²−2D1)/n² and linear [T²+(2S_y−1)D1]/n². Compose y=b0+n x, S_y=n S_x+3b0. Equality at all three distinct x means identical quadratics; quadratic coeff gives D1=D0. Linear gives
 n[T²+(2S_x−1)D0]=T²+(2nS_x+6b0−1)D0+2b0(−T²−2D0)
 ⇒ (n−1+2b0)(T²−D0)=0.
T²−D0=T²−Tκ/sqrt3+κ²/3=(T−κ/(2sqrt3))²+κ²/4≥0, equality iff T=κ=0. If equality, D0=D1=0 forces r=0=>κ'=0; ζ=0 in all rows, full support ⇒ z_i=0 and t_i constant. This is pure gauge common i, no physical critical tangent. Thus nontrivial critical tangent gives n−1+2b0=0 ⇒ k_A(ABD)=n k_A(ABC), signed. v_A(ABD)=n² v_A(ABC) actual same intrinsic C_A ⇒ h_ABD=n² h_ABC, n>0. So normalized smaller mean k_A/sqrt(h) identical across two actual faces sharing AB. A is SMALLER than B. Prior #2118 §2 applies exactly: same C_A<C_B, shared normalized skew by actual coorder, B nonminimum both faces with fixed sign by coherent skew; its analytic quadratic fibre uniqueness forces same scale and third shape, contradict C_C≠C_D. Includes k_A=0 or either sign. No illicit larger-mean uniqueness.

Therefore B Jacobian nonsingular at every supposed actual independent quartet ordered A<B<C<D. But global maximal D shape witness requires B singular. Contradiction.

## 7. Scope and exact controls
All-independent H³ quartets are excluded. Together with the protected all-or-none theorem and dependent quartet classifier, every quaternionic MU quartet is equivalent to Example 5.6; this is not unrestricted complex MUB6.

Replay jan03-mub-critical-closure-audit.py: 106 actual nondegenerate cyclic-flat complex component phase derivatives exact in Q(sqrt3,i), literal signs and Gram identity; symbolic strict Heron inequality and affine mass tangent kernel; literal quaternion generator algebra, exact |z|² polynomial coefficients, affine transfer and positive square completion PASS. Structural exact controls supplement analytic proof; no numerical absence inference. Two independent untouched replays passed, including the expanded actual quaternionic MU triple case.

Additional literal exact replay added: actual quaternionic MU triple constructed by Fourier-flat alpha from unit phases (1,i,(1-i)/sqrt2), beta conjugate-swap last two components, complementary squared masses and both nondegenerate triangles. Verified affine mass derivative, both literal flat derivatives, actual left quaternion generator recovered as dot(p) conj(p), and all three norm polynomial values exactly; EXIT0. This concrete triple need not have all distinct intrinsic shapes or an extension; it supplements phase/norm algebra controls, not existence evidence. Protected MUB_KRAMERS_DEPENDENT_TRIPLE_EXTENSION.md also explicitly establishes every dependent triple extends Example5.6 and all pairs extend; the proved exclusion completes the set-level maximal-type classification (independent triples maximal, Example5.6 exhaustive quartets), with Theorem5.4 already classifying triple families and #1647 giving independent inverse. Avoid claiming novel triple classification beyond protected prior.

## 8. Public Problem 6.3 settlement, exact scope and priority
Chterental–Đoković, arXiv:0708.4051, https://arxiv.org/pdf/0708.4051, Problem 6.3 p.28 asks to determine all maximal sets of MUB in H³, where maximal means inclusion-unextendible. Their Theorem 5.4 exhausts all quaternionic triples with six parameter families; Example 5.6 gives the quartet family. MacGregor https://hexagonmath.org/pdf/2612.01010v2 p.16 leaves quartet classification open, while maximum cardinality four is already prior (also v1 p.14). Protected dependent triple extension blob 949d579a9e9c5b916f9c0a704f9c7bdecee25dfc proves all dependent triples extend to Example5.6 and every pair extends; protected dependent quartet classifier 76db6b458aae7e482f5c19c97351626a06bf0d5d and all-or-none theorem identify all-dependent quartets. The present theorem eliminates all-independent quartets. Hence every maximal set consists of either an independent triple (retain precisely the nonzero-discriminant, pairwise distinct Hopf component parameters from the six historical families of Theorem5.4) or a quartet equivalent to Example5.6; no family of size <3 is maximal. This is the complete exhaustive-representative classification at the set level originally asked in Problem6.3. It does not assert a new irredundant parametrization of triple orbits; prior #1647 inverse already provides an oriented moment reconstruction. Bounded recent primary-source and protected library searches found no prior all-independent exclusion; no claim of exhaustive global-priority certification or peer review. Both independent reviewers checked the original Problem6.3, current MacGregor scope, actual protected prerequisites, phase and dual-number transport, and the untouched expanded replay. This is a written proof with exact replay, not a complete Lean formalization.
