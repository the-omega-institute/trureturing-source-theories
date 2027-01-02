# Universal five-scalar sharpening of the nonsingular bivariate quartic tracial moment theorem

**Theorem.** Every normalized real tracial bivariate quartic moment sequence with positive definite seven-word moment matrix admits a representation by exactly one noncommuting real symmetric 2-by-2 pair and at most five scalar atoms. The universal maximum of the minimum scalar count is consequently either four or five, not six. The generic lower bound four follows from polynomial dimension (five pair entries after orthogonal diagonalization and at most nine parameters for three scalar atoms, versus fifteen normalized moment coordinates). The present result sharpens the already delivered one-pair/six-scalar solution to Zalar's nonsingular conjecture (#2223, experiment #4858), not another solution of that same conjecture.

Inputs: the strict PD classical residual provided in the proof of #2223; the classical rank-five quartic theorem, Curto–Fialkow et al., explicitly summarized in [Bhardwaj–Zalar, Theorem 2.7(3), p.8](https://arxiv.org/pdf/1611.00494#page=8). It gives a five-atomic representation for the sole nonlinear column relation of the types ellipse, parabola, hyperbola, or parallel lines; intersecting lines may need six. We prove the latter obstruction cannot fill the feasible boundary for a fixed input. No assumption of representability for arbitrary singular PSD moment matrices. All dimension statements below are real semialgebraic dimensions, with the usual finite-union, fibre-dimension, projection and closure properties. No numerical evidence or transversality genericity assumption on the input.

## 1. Pair parameter space and a smooth four-dimensional simple-boundary patch

Use the symmetric degree-two polynomial basis (1,x,y,x²,xy,y²), with xy interpreted in a real matrix evaluation as (XY+YX)/2. Its input moment bilinear form H is positive definite. Let δ=β(X²Y²)−β(XYXY)>0; the skew degree-two coordinate has norm² δ/2. A real symmetric 2-by-2 pair consists of scalar means a and b, and two traceless vectors in the real two-dimensional traceless symmetric matrix space, with covariance matrix V=[[u,r],[r,v]] positive definite. Its normalized trace-Gram contribution multiplied by w>0 is P. Matching the original commutator gap is exactly
δ=2w det V, w=δ/(2 det V).
Thus the pair is parametrized by the five open coordinates (a,b,u,v,r), and R=H−P is an ordinary commutative quartic Hankel (the sole noncommutative mixed degree-four discrepancy has been removed). The formula for P in this parametrization is rational. By #2223 there is a pair for which R is positive definite: that proof gives the sum of strict classical slack and a PSD scalar residual before its final six-atomic representation.

We require a smooth patch of boundary points with R PSD rank five, for every fixed input H. Here is a direct construction (no compact maximizing-pair claim). Fix a center A=(a,b), a determinant-one SPD shape W, and vary t>0 by V=W/t, weight αt² with α=δ/2. For a polynomial p of degree≤2 let E(A)p=p(A), D(A)p be the two-dimensional gradient, and Q(W)p be the contraction of its homogeneous quadratic coefficient matrix with W. The exact Gram contribution is P(t)=U(t)^T U(t), with the three rows
U(t)=√α [ tE(A)+Q(W) ; √t W^(1/2)D(A) ].
This follows by expanding p of the symmetric pair in scalar and two traceless Pauli directions. Since H PD, R(t) PSD iff I₃−U(t)H⁻¹U(t)^T PSD, with equal nullities. The bottom two-by-two block of U H⁻¹U^T is tG where G=αW^(1/2)D H⁻¹D^T W^(1/2) PD. Set t_b=1/λmax(G). If the top-to-bottom offdiagonal row at t_b has nonzero component in the maximal eigendirection of G, then I₃−U(t_b)H⁻¹U(t_b)^T is not PSD. Indeed a PSD matrix kills any vector of zero quadratic value.

We can ensure this condition by arbitrarily small shifts within the strict feasible neighborhood. Choose a unit direction e and move A slightly along e so ⟨Q(ee^T),D_e(A)⟩_(H⁻¹)≠0: moving by he changes this inner product by 2h‖Q(ee^T)‖²_(H⁻¹), whose coefficient is nonzero. Keep this center. The positive determinant-one shapes form a connected two-dimensional real-analytic manifold; deleting the unique shape making G scalar (W proportional to (D H⁻¹D^T)⁻¹) leaves it connected. On it the squared length of the offdiagonal maximal-eigendirection component is analytic. It is not identically zero: for W_k=k ee^T+k⁻¹ e_perp e_perp^T, G/k tends to diag(α‖D_e‖²_(H⁻¹),0) in the e,e_perp basis, so the maximal eigenvector tends up to sign to e, and kt_b to a positive constant. The top row divided by k tends to √α Q(ee^T); the bottom maximal row tends up to sign to a nonzero multiple of D_e. Their H⁻¹ inner product divided by k therefore tends up to sign to a nonzero scalar. Analytic uniqueness gives density of shapes satisfying the requisite nonzero condition. Choose such a shape in the strict feasible neighborhood (the starting t₀ for any original V is 1/√det V, W=V/√det V).

The strictly feasible t₀ is less than t_b by the bottom block. Increasing t from t₀ yields a first boundary t*<t_b by continuity. There I₂−t*G is PD, and the scalar Schur complement of the bottom block is zero; hence R(t*) PSD with nullity exactly one. Further, R(t) is matrix concave: its only quadratic-in-t term is −αt² E^T E; the gradient term is linear in t. If q spans the nullspace at t*, the scalar function q^T R(t)q is concave and is strictly positive at t₀, zero at t*, so its derivative at t* is strictly negative by the secant bound. Thus d det R≠0 at this rank-five point (adjugate is a nonzero positive multiple of qq^T). By the implicit function theorem there is a four-dimensional smooth semialgebraic patch `S` of boundary points in the original pair parameter space, on which R stays PSD rank five (the five other eigenvalues stay positive). This proves existence of such a patch for EVERY fixed input, without needing compactness or a global maximum.

## 2. Which residuals on this patch can fail the five-atom statement?

If the one-dimensional kernel is generated by a genuine quadratic, recursive generation is automatic (no nonzero lower-degree kernel). The cited classical theorem applies. For rank five the only potential failures are intersecting lines xy=0 after an invertible affine change. The other four conics give five atoms. Degenerate forms with a single or no real line/point cannot create an omitted case: a square or sum of affine-linear squares with nonnegative constant and zero C(q), where C denotes the residual functional, forces zero squared norm of a nonzero affine-linear polynomial, contradicting the sole genuine quadratic kernel. Constant/linear kernels may be nonrepresentable and are excluded separately, not by applying the classical theorem.

For any fixed projective linear kernel q=x in affine coordinates x,y, P(q,p)=H(q,p) for six p. Set m_j=β(x^j), j=1,2,3; m₂>0. The pair relations are wa=m₁, w(a²+u)=m₂, w(a³+3au)=m₃. If m₁≠0, a is one of finitely many roots of m₃=3am₂−2a²m₁; then w,u fixed. The moment β(xy)=w(ab+r) determines r from b, and det V=δ/(2w) determines v; hence the fibre has dimension at most one. If m₁=0, a=0, w>0 is free, u=m₂/w, r=β(xy)/w and b=β(x²y)/m₂; v again fixed. Thus fibres have dimension at most one. Projective nonconstant linear kernels range over a two-dimensional parameter set, so their pair locus has dimension at most three. For the constant kernel q=1 the pair mass, means and covariance all fixed by H(q,p), hence a singleton or empty. Coordinate changes of x,y can be selected on finitely many semialgebraic charts; fixed invertible affine changes transform δ by the square of linear determinant and preserve the parameter bijection. We shall use the same convention for cross coordinates.

On a cross xy=0, R on the basis (1,x,x²,y,y²) is PD. Let m_{ji}=C(i^j), i=x,y and j=1..4; let T_i=[[m₂i,m₃i],[m₃i,m₄i]] PD and ell_i=(m₁i,m₂i)T_i⁻¹(m₁i,m₂i)^T. The mass m=C(1) satisfies m>ell_x+ell_y by Schur complement. At the minimal axis mass ell_i, the corresponding 3-by-3 univariate Hankel has rank two and leading 2-by-2 determinant
ell_i m₂i−m₁i²=(m₂i²−m₁i m₃i)²/det T_i.
If either numerator is nonzero, give that axis exactly its minimum mass and the other the remaining mass; the first is a flat rank-two Hankel and has two scalar atoms, the second is PD and has three atoms (ordinary univariate quartic theorem). Thus ≤5 suffices. If both numerators vanish, each axis needs at least three distinct nonzero atoms: for two nonzero distinct a,b with positive weights w₁,w₂ the value m₁m₃−m₂²=w₁w₂ ab(a−b)²≠0; one nonzero atom cannot make the tail T_i PD. Origin contributes to neither tail. Therefore this genuine exception requires six if the residual is fixed, and six suffice by giving each axis strictly more than its minimal mass. The exact bad condition is
m₂x²=m₁x m₃x,  m₂y²=m₁y m₃y.                         (B)
In (B), m₁x,m₁y cannot vanish because m₂x,m₂y>0.

Suppose for contradiction the fixed input admits NO representation with one pair plus ≤5 scalars. Remove the closed lower-dimensional constant/linear locus from S (its semialgebraic closure has dimension≤3). A nonempty relatively open four-dimensional subpatch remains. Every point of this subpatch has a cross kernel satisfying (B). We show this is impossible by an explicit stationarity and dimension calculation; no assumption of generic input or generic intersection is used.

## 3. Stationary equations forced by an open cross patch

At any point of that open cross patch fix cross coordinates x,y, so the kernel polynomial is q=xy and the intersection is at (0,0). Along the patch the kernel line varies smoothly (simple eigenvalue); choose a smooth local polynomial representative. All its conic coefficient matrices are singular of rank two. The derivative of their determinant at q=xy is a nonzero multiple of the derivative of the constant coefficient. Thus any tangent derivative qdot satisfies qdot(0,0)=0. Equivalently differentiate the product of the two distinct affine line factors at their common intersection.

Let k be a polynomial with R k=e₀, where e₀ is evaluation at the origin on V₂; it lies in range R since e₀(q)=0. Using the five-by-five cross basis and (B), T_i⁻¹(m₁i,m₂i)^T=(m₁i/m₂i,0)^T. Therefore modulo q,
k=c+p x+s y,
c=1/(m−ell_x−ell_y)>0,  p=−c m₁x/m₂x≠0,  s=−c m₁y/m₂y≠0.
Differentiate R q=0 tangentially: R qdot=Pdot q. Hence e₀(qdot)=k^T Pdot q=0 on every tangent direction. The tangent hyperplane is exactly q^T Pdot q=0 since the determinant derivative is nonzero. It follows that there exists a real multiplier t such that
d P(c+p x+s y+t xy, xy)=0
in ALL five pair parameter directions at this point. Here all polynomials and coefficients are held fixed in taking derivatives. This is the elementary annihilator of a hyperplane, not an optimization or genericity assumption. Rescale x,y by their positive standard deviations at the point so u=v=1 during the following stationarity calculation; this is a fixed affine-linear change preserving tangents and the nonzero c,p,s. The derivative still includes varying u,v independently around 1.

Write pair means a,b, covariance u,v,r, Δ=uv−r²>0, F=ab+r. Ignore common positive constant δ/2 in P; its stationarity means N/Δ stationary, with
N = c(ab+r) + p(a²b+bu+2ar) + s(ab²+av+2br)
    + t(a²b²+4abr+r²+b²u+a²v).
These are literal trace-Gram mixed moments of xy with 1,x,y,xy computed by scalar/traceless expansion. Put H0=N/Δ (a scalar, not the input Gram H). At u=v=1 the five stationarity equations are ∂a N=∂b N=0, ∂u N=∂v N=H0, ∂r N=−2r H0; also N=H0(1−r²).

First a,b are nonzero. If a=b=0, the u derivative gives H0=0, the r derivative gives c=−2rt, and the equality N=0 gives −tr²=0, hence c=0, contradiction. If a=0,b≠0, the v derivative gives H0=0, u gives p=−bt (so t≠0), r gives c+2bs+2rt=0, and N=0 then gives −tr²=0, thus r=0. The b derivative is now 2bt+p=bt≠0. Symmetric argument for b=0.

For ab≠0 solve the u,v,r derivatives exactly:
p=H0/b−tb, s=H0/a−ta,
c=−2H0(r+a/b+b/a)−2tr.
Substitution into the other equations yields
0=−t(ab+r)²+H0(1−r²−a²−b²−2abr),
0=(b²−1)(a²bt+2arH0+bH0),
0=(a²−1)(ab²t+aH0+2brH0).                              (S)
To see F≠0: if ab+r=0 and H0=0, then at least one of a²,b² differs from 1 since |r|<1; the relevant derivative in (S) gives t=0, hence p=s=0. If F=0 and H0≠0 the first equation becomes H0(1−a²)(1−b²)=0. Suppose a²=1,b²≠1, then r=−ab and the second equation gives t=H0, hence s=H0/a−ta=0; symmetric if b²=1. Both equal 1 is forbidden by |r|<1. So F≠0. Then H0≠0 too, since otherwise first equation gives t=0 and p=s=0.

Put z=t/H0. The exhaustive remaining cases are:
* a²,b²≠1. Dividing the two derivative equations gives z=−(2ar+b)/(a²b)=−(a+2br)/(ab²), hence a²=b².
* a²=1, b²≠1. The first derivative gives z=−1−2ar/b. Substituting in the first equation of (S) divided by H0 gives 2ar(ab+r)²/b=0, so r=0 and z=−1. In this case p=H0(1/b+b), c=−2aH0(1/b+b), hence −p/c=1/(2a). The case b²=1,a²≠1 is symmetric.
* a²=b²=1. The first equation in (S) reduces to −(z+1)(ab+r)²=0, so z=−1. Then p=2H0 b, s=2H0 a, c=−4H0 ab, hence −p/c=1/(2a), −s/c=1/(2b).

Undoing the coordinate normalization gives the following necessary conditions on all points of the subpatch:
(I) a²/u=b²/v with a,b nonzero; or
(II) a²=u or b²=v, with r=0 in the case exactly one equality; in the axis having equality, m₂/m₁=2 times that axis's pair mean, and when both equalities hold both marginal relations hold. In (I) we need only the both-unequal case; in (II) the stated consequence follows from −p/c=m₁/m₂ and fixed normalization of variables. In all cases F=ab+r≠0 in the original scale.

## 4. Stationary bad cross locus has dimension at most three for EVERY fixed input

A cross can be parametrized by two independent ordered unit line normals (dimension two in total), and two translations of their corresponding linear forms (dimension two); finite sign/order multiplicity is harmless. These are semialgebraic charts. Write x=L−l and y=M−m. The input β throughout this section is always the fixed original tracial functional expressed in these affine coordinates. Because the residual kills xy against every quadratic p, all mixed moments used below are exactly their pair contributions. Define
Fβ=H(xy,1), A=H(xy,x), B=H(xy,y), C=H(xy,x²), D=H(xy,y²), J=H(xy,xy).
In particular Fβ=w(ab+r)≠0, J>0. Here A=β(x²y), B=β(xy²), C=β(x³y), D=β(xy³) by cyclic trace symmetry. These mixed moments are polynomial in translations. The symmetrization in J is retained, not silently replaced by β(x²y²).

### Case I: a²/u=b²/v, a,b≠0
Write κ=b/a≠0, so v=κ²u. In the additional fixed change y→y/κ the pair means are both a and variances both u, with covariance r' and gap δ'=δ/κ². Its mixed moments satisfy A'=B' and C'=D' by symmetry, so in original coordinates B=κA, D=κ² C. Therefore
A²D−B²C=0.                                              (P)
For ANY fixed two independent directions, (P) is a nonzero polynomial in the two cross translations: hold x fixed temporarily and vary m in y=M−m. The coefficient of m⁵ in A²D−B²C is
−β(x)[β(x²)²−β(x)β(x³)].
This is not identically zero as x is translated. Indeed center L first so β(L)=0 and write σ²=β(L²)>0 (H PD); then with x=L−l,
β(x²)²−β(x)β(x³)=−σ² l²+β(L³)l+σ⁴.
Strict variance follows from H PD on (1,L). Thus for every fixed pair of directions the cross translations satisfying (P) form a set of dimension at most one. The total cross parameter locus has dimension at most 2+1=3.

We prove the pair fibre over such a fixed cross is finite, not merely generically finite. First κ is determined by B/A if A≠0. If A=0, and the pair exists then B=0; in the y/κ coordinates set d=u−r'>0, S=u+r'>0, keep F'=Fβ/κ, A'=A/κ, C'=C/κ, J'=J/κ². Directly from the actual pair formulas,
F'=w(a²+r'), A'=w a(a²+r'+u+r'),
C'−J'=F'(u−r'), J'=w[(a²+r')²+2a²(u+r')],
δ'=2w d S.
Set k=2dF'/δ'. Then A'=δ'a(k+1)/(2d), a²=(k−1/2)S+d/2, J'=δ'(k²S+2a²)/(2d). Since a≠0, A'=0 forces k=−1; the formulas give C'=J'+F'd=−δ'S/d≠0. Thus C≠0, and κ²=D/C allows at most two values, even when A=B=0.

Once κ is fixed all primed data are fixed, so d=(C'−J')/F' and k fixed. If k≠−1, A' fixes a. If moreover k≠1/2, the a² relation fixes S. If k=1/2, the relation for J' fixes S since k²>0 and a fixed. If k=−1, substituting a² into J' gives J'=δ'(d−2S)/(2d), fixing S and then a², with at most two signs for a. These recover u,r',w and the original pair finitely; all actual cases covered. Hence the Case I pair locus, projected to the original parameter space, has dimension at most three.

### Case II: at least one a²=u or b²=v
In the equality axis x, the residual has m₂x=2am₁x and by (B), m₃x=4a²m₁x. The pair on this axis has moments wa, 2wa², 4wa³. Adding proves β(x²)=2aβ(x), β(x³)=4a²β(x), so
β(x²)²−β(x)β(x³)=0.                                    (Q)
For any fixed pair of directions this is a nonzero quadratic in the x translation with leading coefficient −σ² as shown above. Thus at most two possible x translations and one freely varying y translation. If the equality axis is y the same proof applies. Each resulting cross locus has dimension at most three.

Pair fibres again finite. If exactly one equality is x, we have r=0, u=a² and a,b≠0. Then Fβ=wab and A=2a Fβ determine a. From B/Fβ=b+v/b and δ=2wa²v one gets v/b=δ/(2aFβ) and consequently b=B/Fβ−δ/(2aFβ). Then w,u,v,r determined. The y equality case is symmetric. If both equalities hold, β(x²)=2aβ(x)>0 and β(y²)=2bβ(y)>0 determine a,b, so u=a²,v=b²; since Fβ=w(ab+r) and δ=2w[(ab)²−r²], Fβ=δ/[2(ab−r)] because ab+r≠0, determining r and w. Again no positive-dimensional pair fibre.

Thus in every possible stationary bad cross case the pair locus has dimension at most three. Formally the incidence of cross parameters and pair parameters with these necessary polynomial/rational equations is semialgebraic; the bounded fibre dimensions proven above give the indicated total dimensions. Its projection to the original five-dimensional pair parameter space has dimension no larger. This contradicts the existence of the relatively open four-dimensional smooth cross subpatch of S where all points necessarily satisfy stationarity. Therefore not all simple-boundary residuals are bad: some one-gap-matching pair leaves a rank-five scalar Hankel with a five-atomic representation.

## 5. Conclusion and exact scope

At this selected boundary the residual is *actually represented*, not only in the closure: either the genuine conic theorem supplies five scalars, or the cross is nonexceptional and the two-plus-three univariate construction supplies five. Add the original gap-matching positive-weight pair (det V>0) to recover every tracial quartic moment; masses total one, no atom at infinity and no generic restriction on the input. Consequently the universal support count is at most five. Together with the parameter-count lower bound it lies between four and five. The existence of a universal four-scalar representation remains unresolved. This is a quantitative strengthening of the delivered rank-seven theorem, not an extra count of the original public conjecture, nor a claim of first solution absent independent priority review. Written proof, no native implementation claim.
