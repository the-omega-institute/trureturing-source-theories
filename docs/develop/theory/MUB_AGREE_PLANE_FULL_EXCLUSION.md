# Complete exclusion of two agreeing intrinsic eigenangles by exact convex weighted splitting

Dec31 08:22 SGT. In an all-independent quaternionic MU quartet in H³, the normalized Hermitian anticommutator A=-(J1 J2+J2 J1)/2 of two opposite intrinsic pair complex structures cannot have spectrum {1,1,t}, -1<t<1 (or {-1,-1,t} by changing sign). Thus two such structures cannot agree on a quaternionic two-plane with one intermediate exceptional eigenangle. This completes the nonscalar agree-plane chart, NOT arbitrary nonscalar spectra or unrestricted MUB6. Actual common-Kramers MUB6 quartet would be all-independent by #1629.

## 1. Exact actual moment reduction

Use dec31-mub-agree-plane-no-cross-intersection.md, the preceding exact spectral proof. In canonical chart J1=i, J2=diag(t i+s j,i,i), s=sqrt(1-t²), the two actual complex MU pair centered-projector spaces S_X,S_Y (second pair rotated by known block quaternion transformation Q) are complementary orthogonal under positive Frobenius pairing T, with T=Id on complex Hermitian traceless blockdiagonal E/L space B dim4, c Id on pure cross Hermitian space C dim4, c=cos(arccos(t)/2)∈(0,1). Prior singular-plane, exact odd/even moment and triangle arguments prove BOTH actual spaces have ZERO pure cross intersection. Hence their block projections are isomorphisms, with invertible graph maps and exact inverse relation A*B=-c^-1 Id. In common unit-Frobenius singular modes R_i of B and I_i of C their four normalized Hermitian basis vectors are
 H_i=(R_i+a_i I_i)/sqrt(1+a_i²), K_i=(R_i+b_i I_i)/sqrt(1+b_i²),
 a_i>0, b_i=-1/(c a_i).
Set x_i=1/(1+a_i²), y_i=1/(1+b_i²). Both interior, and
 y_i=f_c(x_i)=c²(1-x_i)/(x_i+c²(1-x_i)).
Let e_i=(R_i)_(E,E), d_i=1/2-e_i². Since R_i are a full orthonormal basis of B and P_E-Id/3 lies there with norm²2/3, sum e_i²=2/3, sum d_i=4/3. Every unit cross Hermitian I_i has (I_i²)_(E,E)=1/2.

For each ACTUAL complex MU pair centered-projector space the orthonormal-basis squared sum equals 4 Id/3: the two traceless Cartan spaces are Frobenius orthogonal and each contributes 2 Id/3, invariant under real orthogonal basis changes even without commuting matrices. Thus sum H_i²=sum K_i²=4 Id/3. Taking E diagonal entry, mixed R_i I_i+I_i R_i has zero E entry (pure cross). The literal equations are
 sum [x_i e_i²+(1-x_i)/2]=sum [y_i e_i²+(1-y_i)/2]=4/3,
 hence sum d_i x_i=sum d_i y_i=2/3.                     (1)
Define w(x)=1-x-f_c(x)>0 in (0,1). Since sum d_i=4/3, (1) gives sum d_i w(x_i)=0.

Consequently one d_h<0 (otherwise nonnegative weighted sum strictly positive), uniquely since a negative d requires e_i²>1/2 and sum e_i²=2/3. Write delta=-d_h=e_h²-1/2∈(0,1/6]. For the other three indices, each e_i²<1/6 since their sum <1/6, so 1/3<d_i≤1/2. Equations (1) become
 X=sum_(i≠h) d_i x_i=2/3+delta x_h>2/3,
 Y=sum_(i≠h) d_i f_c(x_i)=2/3+delta f_c(x_h)>2/3,
 sum_(i≠h) d_i w(x_i)=delta w(x_h).                     (2)

## 2. Exact convex extreme-point contradiction

Fix c∈(0,1), three weights d_i∈(1/3,1/2], delta∈(0,1/6], and x_h in (0,1). Suppose (2) holds for three x_i∈[0,1] (we deliberately allow endpoints in this auxiliary lemma). The function f_c is strictly convex decreasing:
 f_c'=-c²/[c²+(1-c²)x]^2,
 f_c''=2c²(1-c²)/[c²+(1-c²)x]^3>0.

Consider the compact nonempty polytope P={z∈[0,1]^3:sum d_i z_i=X}. The convex continuous objective F(z)=sum d_i f_c(z_i) attains its maximum at some extreme point (convexity bounds any convex combination of vertices by their maximum). At an extreme point at most one coordinate is strictly between zero and one, because two fractional coordinates admit a sufficiently small nonzero balanced perturbation preserving the weighted equality and staying within the box in both directions. Choose a maximizing vertex z; F(z)≥Y>2/3.

All endpoint patterns are accounted for: if no coordinate equals1, at most one fractional and others0 gives X≤1/2. If two or more equal1, f_c(1)=0 makes F(z)≤1/2. If exactly one1 and both others0 then again X≤1/2. Thus exactly one equals1, one0, one f∈(0,1). Denote their respective weights d_a,d_b,d_m. Since d_a≤1/2, X=d_a+d_m f>2/3 gives d_m f>1/6 and hence f>1/3. Since d_b≤1/2, F(z)=d_b+d_m f_c(f)>2/3 likewise gives f_c(f)>1/3. As f_c(f)<1-f for c<1 and interior f, f<2/3. Monotonicity gives f_c(1/3)>1/3, and f_c(1/3)=2c²/(1+2c²), so c>1/2.

At the maximizing vertex the loss is d_m w(f), since w(0)=w(1)=0. Maximizing F at fixed X minimizes loss, so from (2)
 d_m w(f)≤delta w(x_h).                                 (3)
But exact w_max=(1-c)/(1+c)>0, verified by identity
 w_max-w(x)=(1-c)[c-(1+c)x]^2/[(1+c)(x+c²(1-x))]≥0.
Also
 w(f)/w_max=(1+c)^2 f(1-f)/(f+c²(1-f)).
Here c>1/2 and f∈(1/3,2/3), so numerator exceeds (9/4)*(2/9)=1/2, denominator <1. Thus w(f)>w_max/2. Since d_m>1/3 and delta≤1/6,
 d_m w(f)>w_max/6≥delta w(x_h),
contradicting (3). Every strict sign is justified without a numerical bound.

## 3. Conclusion and exact reproduction

The remaining full invertible graph chart is impossible by actual E-coordinate identities. Together with prior exclusion of all pure-cross ranks, the entire agree-plane anticommutator chart {1,1,t}, -1<t<1 is excluded. Endpoint t=±1 gives commuting structures already forbidden by earlier independently audited theorem; overall sign equivalent chart follows by changing an intrinsic structure's sign. This is a complete scoped spectral theorem, not unrestricted MUB6.

dec31-mub-agree-plane-full-exclusion-replay.py actual Python/SymPy1.14 stdin EXIT0 verifies exact convexity derivatives, global square loss maximum, ratio formula and strict threshold, and 720 rational middle-mode panels. General extreme-point and actual projector moment argument analytic, not finite-sample inference.
