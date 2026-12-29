# Uniform physical mean-angle obstruction for two disjoint constant-axial links

Dec30 07:28 SGT. Actual complex MUB6 quartet with common skew antiunitary S, S²=-Id. Suppose its two disjoint physical packet links AB and CD have constant axial magnitudes. By the earlier exact matching theorem these are the only possible two constant links. This new result constrains their intermediate intrinsic structures uniformly:
  |Lambda| < 2 sqrt(2)/3,
  Lambda = (1/3) ReTr_H(J_AB* J_CD).
In particular, if their normalized Hermitian anticommutator A=−(J_AB J_CD+J_CD J_AB)/2 is scalar lambda Id, then |lambda|<2 sqrt(2)/3. This bound is independent of the four quaternionic face discriminants and therefore survives as their positive discriminants approach a dependent boundary. It does not exclude smaller intermediate angles, the nonconstant chart or unrestricted MUB6.

## 1. Actual complex odd projector operators

In each actual complex MU basis X, split the six distinct rays into its three S-paired rays x_r and Sx_r. Let H_(X,r)=P_(x_r)-P_(S x_r) be their signed rank-one projector difference, and T_(X,r)=i H_(X,r), a complex skew-Hermitian operator. Because S is antiunitary, S H S^-1=-H and S i S^-1=-i; hence T commutes with S and is a genuine quaternion-linear skew-Hermitian operator. Its real quaternionic Frobenius norm is1: the complex Frobenius squared norm of H is2, and real quaternion trace is one-half the corresponding real complex trace in this quaternionic representation. The three T's within one basis are orthogonal since their spectral supports are disjoint.

If X,Y are two actual MU bases, then every one of the four rank-one cross squared overlaps between packets r,k equals 1/6. Thus the real complex Hilbert-Schmidt inner product of H_(X,r),H_(Y,k) is 1/6-1/6-1/6+1/6=0, hence the real quaternionic skew-Hermitian Frobenius inner product of T_(X,r),T_(Y,k) is also zero. Consequently the four physical 3D odd operator spaces U_X=span_R(T_(X,r)) are pairwise orthogonal in the same real Hilbert space of quaternion-linear skew-Hermitian operators. No assertion about orthogonality of freely chosen quaternionic axes is substituted for these literal physical projector differences.

## 2. Exact projection lengths of intrinsic complex structures

For a quaternionic MU link XY, its intrinsic complex structure J_XY preserves each packet ray of X and Y. On a packet, the operator T_(X,r) restricts to the unit imaginary quaternion in the actual chosen spin-ray orientation (up to its irrelevant sign), while J_XY restricts to the Fourier intrinsic axial direction in that packet. Thus their real quaternionic Frobenius product on the packet is exactly the real dot of these two unit imaginary axes. This is the actual signed axial projection used in the physical pair theorem. Its square is x_(X,r;Y), the squared axial projection of that packet. Since the T operators form unit orthogonal vectors, the squared norm of the orthogonal projection of the normalized intrinsic structure j_XY=J_XY/sqrt(3) into U_X⊕U_Y is exactly
 S_XY=(1/3)sum_r [x_(X,r;Y)+x_(Y,r;X)].
Normalization sqrt(3) follows from a unitary on H³. This formula holds also for arbitrary nonconstant physical links.

For a constant link the squared axial values are x and f(x)=(1-x)/(1+3x) on its two sides by the proved actual central-star classification. The endpoints x=0,1 are the forbidden Fourier branch, and x=1/3 the credited exact D0 exclusion, so 0<x<1 with x≠1/3. Consequently
 S_XY=x+f(x)=2/3+(3x-1)^2/[3(1+3x)]>2/3,
 1-S_XY=3x(1-x)/(1+3x)>0.
The projection into the two corresponding odd spaces therefore contains strictly more than two-thirds of the squared Hilbert norm.

## 3. Sharp elementary two-subspace angle bound

Let u,v be unit vectors in a real Hilbert space and U,V orthogonal subspaces, with ||P_U u||²=S and ||P_V v||²=T, S+T>1. Let b=||P_U v||<=sqrt(1-T)<sqrt(S). Then
 |<u,v>|<=sqrt(S) b+sqrt(1-S) sqrt(1-b²)
by Cauchy-Schwarz on U and its orthogonal complement. This scalar expression is increasing for 0<=b<=sqrt(S), either by derivative or cosine-angle comparison. Consequently
 |<u,v>|<=sqrt(S(1-T))+sqrt(T(1-S)).                       (1)
This is the sharp abstract bound: equality can be attained by appropriate vectors in a two-plane spanned by unit elements of U,V; no claim of physical attainment follows.

Apply with u=j_AB, v=j_CD, U=U_A⊕U_B, V=U_C⊕U_D, orthogonal by actual complex MU. Equation (1) gives the exact angle restriction in terms of the actual average physical axial sums S=S_AB,T=S_CD whenever S+T>1, including nonconstant links. In the disjoint constant chart S,T>2/3. Put sqrt(S)=cos theta, sqrt(T)=cos phi; both angles belong to (0,arccos sqrt(2/3)), so theta+phi<2 arccos sqrt(2/3)<pi/2. The RHS of (1) equals sin(theta+phi)<2 sqrt(2)/3. This proves the claimed uniform mean-angle gap, and equivalently
  min_(sign ±)||J_AB ± J_CD||_F² = 6(1-|Lambda|)>6-4sqrt(2).
For the normalized scalar anticommutator A=−(J_AB J_CD+J_CD J_AB)/2=lambda Id, Lambda=lambda, giving a rigorous exclusion of all |lambda|>=2sqrt(2)/3, to be combined with the previously proved positive lower bound in terms of isoclinic real projection conditioning. For a nonscalar anticommutator we bound its normalized trace, not every eigenangle. This theorem uses actual physical complex MU simultaneously across all four frames, unlike the previous purely quaternionic discriminant-based bound.

## 4. Exact replay

dec30-mub-physical-disjoint-angle-bound-replay.py actual Python/SymPy1.14 stdin EXIT0. Symbolic reciprocal sum and complement identities; actual signed rank-one cross trace cancellation; 2,401 exact positive rational pairs of distinct-from-balanced side magnitudes with the squared angle comparison <8/9 verified without square-root rounding. The general bound (1) and strict comparison are analytic, not finite sample inference.
