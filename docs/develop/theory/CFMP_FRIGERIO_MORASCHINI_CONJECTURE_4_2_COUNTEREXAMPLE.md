# Counterexample to Frigerio–Moraschini Conjecture 4.2, and therefore also 4.1

## Published problem

Frigerio–Moraschini *On volumes of hyperideal tetrahedra with constrained edge lengths*, arXiv:1801.05326v3 (11 April 2019), https://arxiv.org/pdf/1801.05326v3 , §4 PDF p.18, Conjecture 4.2. Write T_ℓ for genuine marked compact truncated tetrahedra whose six original edge lengths are at least ℓ, and Θ for their dihedral-angle chart. For every nonregular Δ in T_ℓ the conjecture asserts that the convex hull of its S4 angle images intersects Θ(T_ℓ) in a point other than the S4 orbit itself. In particular, the authors already observe that their stronger Conjecture 4.1 implies Conjecture 4.2. We give an exact counterexample to **both** assertions, specifically proving that *every* non-orbit convex combination has a short edge. This does not settle their separate maximal-volume Conjecture 3.

The prior proof `jan01-Frigerio-Moraschini-Conjecture4-1-counterexample.md` gives a simpler literal counterexample to Conjecture 4.1 and a whole high-lower-bound family. Here we prove the strictly stronger exclusion of the entire angle orbit convex hull except its vertices.

## 1. Actual genuine star tetrahedron with algebraic edge lengths

Let a = arctan(1/20), α = 2a, β = arctan(160/9), S = α+β. Thus r = tan a = 1/20, b = cot β = 9/160. Both α, β are acute and α<β, since A²>B where

    A = cos α = (1−r²)/(1+r²),
    B = cos² β = b²/(1+b²).

Define exact positive numbers

    T = B(A+1)/[(2A−1)(2B−(1−A))] = 32481/6749,
    u = [T(2A−1)−A]/(1−A) = 12849/17,
    t = sqrt(T).

In particular T>1 and u>t>1. Let Δ have three star edges at vertex 0 of length arcosh(t) and three opposite triangle edges of length arcosh(u). These are genuine lengths by the prior proof: for every t,u>1 the original cosine formula (Luo–Yang arXiv:1404.5365, equation 4.7 and Proposition 4.4) gives strictly ordinary cosines

    Cα=(u+t²)/(u+2t²−1),
    Cβ²=t²(u+1)/[(u−1+2t²)(2u−1)].

Direct substitution of the displayed rational T and u verifies Cα=A and Cβ²=B. All cosines positive, so the actual angles on the two edge classes are exactly α and β respectively. In particular Δ is nonregular, and Δ is in T_ℓ for ℓ=arcosh(t). The exact certificate checks these rational equations and inequalities, including the signs of T's denominators.

The cotangent of S is

    k = cot S = (b−tan α)/(1+b tan α) = −2809/64200,

so S∈(π/2,π) and −1/2<k<0.

## 2. All angle-orbit points and their convex hull

There are exactly four distinct marked angle tuples in the S4 orbit, indexed by the center of the star. An arbitrary convex combination is specified by λ_i≥0, sum_i λ_i=1. Its angle on the original edge ij is

    θ_ij=β−(β−α)(λ_i+λ_j).

Because the ordinary dihedral-angle chart O is convex (Frigerio–Moraschini §1.1), the entire hull is strictly ordinary, not merely generalized. Set

    s_i = a+(β−α)λ_i .

Then sum_i s_i=4a+β−α=S and, writing {i,j,k,h}={0,1,2,3},

    θ_ij = S−s_i−s_j = s_k+s_h.

Each s_i≥a>0 and s_i≤β−a<π/2. Every pair sum is at most β<π/2. Permuting labels if needed, assume s_0≥s_1≥s_2≥s_3. We will show that the edge 01 of every non-orbit point has cosh length less than t.

## 3. Exact edge formula for the additive-angle chart

Define z_i=tan s_i>0, Z=sum z_i, Q=sum z_i². The standard face-dihedral Gram matrix G has diagonal 1 and off-diagonal G_ij=−cos θ_kh=−cos(s_i+s_j), where faces i,j meet along the original edge kh. Therefore with C=diag(cos s_i),

    G = C M C,     M = 2I−11ᵀ+zzᵀ.

Indeed off-diagonal follows from cos(s_i+s_j) identity; the diagonal is cos²s_i(1+tan²s_i)=1. Put H0=2I−11ᵀ; H0^{-1}=I/2−11ᵀ/4. Let

    D = 1+zᵀH0^{-1}z = 1+Q/2−Z²/4.

We have D>0. To justify sign: the actual ordinary tetrahedron angle Gram has negative determinant (its four spacelike face normals form a Lorentz basis). Alternatively H0 has three positive and one negative eigenvalue, and the positive rank-one term cannot reduce the number of positive eigenvalues. Each principal angle-Gram triple has determinant −d_i<0, with d_i the positive angle expression in Frigerio–Moraschini equation (1); this also follows by the cosine-product identity using the strict sum of vertex angles. M therefore has one negative and three positive eigenvalues. Since det H0=−16, the determinant lemma gives det M=−16D<0. Thus D>0.

Sherman–Morrison inversion gives

    (M^{-1})_ii = 1/4 − (2z_i−Z)²/(16D),
    (M^{-1})_ij = −1/4 − (2z_i−Z)(2z_j−Z)/(16D), i≠j.

The corresponding G^{-1} entries are divided by cos s_i cos s_j. The diagonal of G^{-1} is positive (negative principal triple cofactors divided by negative determinant), hence for p_i=(2z_i−Z)/(2sqrt D) we have |p_i|<1. The genuine length formula in Frigerio–Moraschini equations (3)–(4) is equivalently the angle-Gram cofactor formula; expanding its cofactors gives the same numerator c_ij and diagonal −d_i. Consequently

    cosh l_ij = −(G^{-1})_ij / sqrt((G^{-1})_ii (G^{-1})_jj)
              = (1+p_i p_j)/sqrt[(1−p_i²)(1−p_j²)].

No formal negative squared-root ambiguity arises from actual angle admissibility. In fact l_ij=−(artanh p_i+artanh p_j), since p_i+p_j=−(z_k+z_h)/sqrt D<0. We only need edge 01, not the fact it is the shortest.

Put

    w=s_2+s_3, v=s_0+s_1=S−w,
    x=z_0+z_1, y=z_2+z_3,
    δ=z_0−z_1, ε=z_2−z_3,
    c=cot w, d=cot v.

Then p0=(δ−y)/(2sqrt D), p1=(−δ−y)/(2sqrt D). Since (1+p0p1)²−(1−p0²)(1−p1²)=(p0+p1)², the preceding formula gives

    cosh l_01 = (4D+y²−δ²)/sqrt[(4D+y²−δ²)²−16Dy²].

Both w and v lie in (0,π/2), so c,d are positive and the tangent addition formula yields

    δ²=x²−4+4x d, ε²=y²−4+4y c,
    D=−1+(x−y)²/4+x d+y c.

Substitution gives

    4D+y²−δ²=2y(y−x+2c),
    (y−x+2c)²−4D=4(1+c²−x(c+d)).

The numerator is positive because 1+p0p1>0 and y>0. The exact actual edge formula simplifies to

    cosh l_01 = F(x,y):=(y−x+2c)/(2sqrt H),
    H = 1+c²−x(c+d)>0.                         (★)

## 4. A uniform one-dimensional upper bound

We have α=2a≤w≤S/2. Since s_1≥s_2≥s_3, necessarily s_1≥w/2. The tangent function is strictly convex on (0,π/2); among two nonnegative arguments of fixed sum v, their tangent sum decreases as the smaller argument increases towards v/2. Thus

    x ≤ X := tan(S−3w/2)+tan(w/2).

Also s_3≥a and s_2+s_3=w, giving

    y ≤ Y := tan(w−a)+tan a .

The relaxed pair (X,Y) need not be an actual sorted angle tuple. This is only an upper bound, not a constructive replacement. We verify that H(X)>0 uniformly below. Since c+d>0, the entire interval x≤x'≤X has H(x')>0. On it

    ∂F/∂y=1/(2sqrt H)>0,
    ∂F/∂x=[(c+d)(x+y)+2cd−2]/(4 H^(3/2))
          = (c+d)(x+y+2k)/(4 H^(3/2)),

because cot S=k=(cd−1)/(c+d). For actual x,y, x+y=sum tan s_i>sum s_i=S>π/2>1>−2k. The derivative remains strictly positive as x,y are increased to X,Y. Hence F(x,y)≤F(X,Y), with strict inequality if x<X or y<Y. This monotonic extension uses only the established positive denominator region, so is mathematically legitimate even when the upper pair is not itself realized.

## 5. Exact polynomial inequality on the whole one-dimensional range

Set q=tan(w/2). We have r=1/20≤q≤tan(S/4)<43/100. For the last inequality, the exact formula cot(4atan(43/100))=(1−6h²+h⁴)/(4h(1−h²)) with h=43/100 is strictly smaller than k; both angles lie in (0,π), where cotangent strictly decreases. The replay checks this rational sign.

Use the following rational polynomial expressions, all polynomials in q:

    Cn = 1−q², Cd = 2q,
    T3n=3q−q³, T3d=1−3q²,
    Xd=k T3d+T3n,
    Xn=q Xd+T3d−k T3n,
    Yd=Cn+2r q, Yn=2q(1+r²),
    Ck=Cn−k Cd,
    Hn=Ck Xd−Cd Xn,
    Fn=Yn Xd Cd−Xn Yd Cd+2 Cn Xd Yd.

By tangent/cotangent addition, c=Cn/Cd, X=Xn/Xd, Y=Yn/Yd, c−k=Ck/Cd, d=(kc+1)/(c−k). The formula for X uses tan(S−3w/2)=(T3d−k T3n)/(k T3d+T3n). All these angles are in their finite branches: S−3w/2=v−w/2>0 and ≤β−a<π/2, w<π/2, w−a≥a>0. On the full rational interval the denominators Cd>0, Ck>0, Xd>0, Yd>0, T3d>0 hold. The latter follows from 3(43/100)²<1; the companion Bernstein certificate checks Xd,Ck,Yd. Moreover

    H(X) = (1+c²)(c−k−X)/(c−k)
         = (Cn²+Cd²) Hn / (Cd² Xd Ck).

The exact degree-five polynomial Hn has all Bernstein coefficients positive on the one interval [1/20,43/100], hence H(X)>0 there as required.

Define the degree-sixteen polynomial

    P(q)=4T (Cn²+Cd²) Hn Xd Yd² − Fn² Ck.

It equals

    [4T H(X)−(Y−X+2c)²] × Cd² Xd² Yd² Ck.

Exact rational division verifies P(q)=(q−r) P15(q) with zero remainder, where P15 has degree 15. All 16 Bernstein coefficients of P15 on the same single interval [r,43/100] are strictly positive. Consequently P>0 for every q>r in the interval, and P(r)=0. This is not an interval sampled plot: it proves the strict continuum inequality by a positive basis certificate, with no subdivision or numerical solver.

For clarity, the replay obtains Bernstein coefficients by exact affine substitution q=l+(h−l)z into a power polynomial, then converts z^j to degree n Bernstein basis using the coefficients binom(i,j)/binom(n,j) for i≥j. These identities follow from the binomial theorem. Strict positivity of every coefficient implies strict positivity on the closed interval because the nonnegative basis elements sum to one. All coefficients and every sign are computed with normalized BigInt fractions. The certificate prints the exact denominator and polynomial degrees, sign totals, and verifies zero remainder. A fresh independent implementation can recompute them directly from the displayed rational formulas.

It follows from (★) and the numerator positivity for the actual pair that for q>r, F(x,y)≤F(X,Y) and |F(X,Y)|<sqrt T=t, so cosh l_01<t. At q=r, P=0 gives F(X,Y)²=T, with F(X,Y)>0 as it is the original star-vertex tuple. In fact now w=2a, so s_2=s_3=a and Y=y. If the angle tuple is not an S4 orbit point, λ_1>0 and s_1>a=w/2. Strict convexity of tangent gives x<X, so F(x,y)<F(X,Y)=t. Conversely, when λ_1=0 in this case, λ_0=1, so the point is precisely an original orbit vertex. No other equality case is possible.

Therefore EVERY non-orbit point in the angle convex hull has a genuine edge of length strictly less than ℓ. The intersection proposed by Conjecture 4.2 is empty.

## 6. Evidence and priority boundary

The companion exact rational replay verifies all stated constants, algebraic realization, cotangent upper bound, polynomial identity and positive Bernstein coefficients, and classically all angle hull geometry is established above. Its role is exact finite certification of polynomial positivity, not a numerical inference from a finite sample of convex combinations. The proof uses the protected original cosine interface blob5313a9497d36d1cd06d045384b201594656a0f55 and the primary Luo–Yang Proposition 4.4; angle chart and length inverse are explicitly in the conjecturing paper.

A current primary search for the authors, Conjecture 4.2, Conjecture 4.1 and any counterexample to the angle-hull or mean-angle assertion found the original 2019 paper and applications but no published resolution. Not a guarantee of worldwide priority. The new result refutes both explicitly formulated §4 conjectures; the main maximal volume Conjecture 3 remains open. Since the second result strictly subsumes the first, report the strongest package without inflating it into two independent research achievements unless explicitly accounting for two separately stated original assertions.
