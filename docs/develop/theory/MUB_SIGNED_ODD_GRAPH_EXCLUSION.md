# Signed-spectrum residual: pure-L-containing graph-type total odd plane is impossible

Dec31 08:47 SGT. In the all-independent quaternionic MU quartet signed opposite-spectrum chart {lambda,-lambda,-lambda}, 0<|lambda|<1, the actual two-dimensional *total* imaginary skew intersection of either complex pair space CANNOT both contain the pure L-skew mode and be one of the six graph-type singular planes (where its canonical conjugation exchanges the two complex bases). This closes that entire pure-L graph-type row-phase branch without numerical testing, including zero phase/coupling cases. The oblique graph-type and product-zero odd-plane branches and the case with both quotient ranges having real graph dimension3 remain open. Previous signed kernel theorem gives cross-kernel dimension exactly1 for each pair; coincident directions also independently excluded. No unrestricted MUB6 claim.

## 1. Actual Fourier pair and graph row-phase normalization

Use prior canonical signed chart J1=i, J2=lambda D i+s j, D=diag(1,-1,-1), E exceptional, L common coordinate plane, s=sqrt(1-lambda²)>0. The cross pairing T between actual pair centered-projector spaces S_X,S_Y (second pair after block rotation Q) has weight1 on real block-diagonal, s on real cross E-L, -lambda on imaginary skew inside L, and zero on imaginary E-L cross plane N. Assume S_X has a 2D total odd (pure imaginary skew) plane of graph type from prior exact fifteen-plane cubic classification. Its actual conjugation K (complex conjugation in this joint chart) exchanges the two X bases A,B by the previously proved graph conjugation uniqueness (same scalar unitary commutant). Thus S_X is K-invariant, with even/odd dimensions 2+2. Since S_X∩N dimension1, its odd plane is not N; however any extra odd direction may have an N component. We will refine this below before using any pure L assumption.

**Scope of this theorem:** assume the total odd plane CONTAINS the pure imaginary skew mode inside L, in addition to its one N line. This is the specific subcase of the earlier row-phase theorem's intended pure-L odd hypothesis. The more general 2D odd plane could be oblique (nonzero L component with extra N component); no assertion that it contains the pure L mode is made here. Pure-L membership is needed for the precise even normalization below. Cross pairing would force the opposite pair row-phase even for oblique odd, but X's own row-phase missing direction need not be a cross axis in that case.

Let H be its unit N generator. Choose real L coordinates m,n so H is i-skew E-m. The remaining imaginary cross E-n coordinate is orthogonal to that total odd plane and hence to S_X (K-invariance gives even-odd orthogonality). Therefore every A ray has relative E,n phases real. Column phases can make both E,n rows real, then row orthogonality makes m row one common complex phase e^(i theta) times a real row. Thus A=diag(1,e^(i theta),1)O in E,m,n coordinates, O real orthogonal. B=K A after phases/relabel. Their relative complex flat unitary is Id+(e^(-2i theta)-1)u u^T where u=O^T e_m real. All offdiag squared overlaps1/3 force every u_i²=1/3 and |e^(-2i theta)-1|²=3. Thus cos²(theta)=1/4. Absorb real column signs to make m row exactly (1,1,1)/sqrt3. Write remaining real rows e,n, an orthonormal basis of its real zero-mean plane.

For real traceless diagonal Cartan data d∈R³ with sum d=0, its real O-coordinate matrix has m diag zero, E,n diagonals d·e², minus that, E-n entry d·(e n), and cross E-m,n-m entries (d·e,d·n)/sqrt3. The even part of actual pair space S_X is precisely their real dephased form scaling these m cross entries by cos(theta); this is the sum of an A Cartan matrix and its K-conjugate divided by2, an injective map because the two actual MU Cartans are orthogonal. The two real d vectors sqrt6(e²−(1/3)1) and sqrt6 e n are orthonormal: sum e^4=1/2 for real unit e with zero sum, sum e²n²=1/6 because e_i²+n_i²=2/3, and sum e³n=0 by differentiating the constant fourth moment under rotation between e,n. In coordinates (e,n), their determinant is -1. At e=(1,-1,0)/sqrt2,n=(1,1,-2)/sqrt6 the two vectors are n,e, giving determinant -1; it remains by continuity over the rotation component, and flipping n flips both second coordinate vector and second d vector, preserving determinant. Thus their cross coordinate vectors are (C,S),(S,-C), C²+S²=1, with the sign of cos(theta) absorbed simultaneously into C,S.

After multiplying the two even matrices by sqrt6, their T-images have E,m,n form
 N1(s)=[[1,s C/sqrt2,0],[s C/sqrt2,0,S/sqrt2],[0,S/sqrt2,-1]],
 N2(s)=[[0,s S/sqrt2,s],[s S/sqrt2,0,-C/sqrt2],[s,-C/sqrt2,0]].
The two cross E-L entries are attenuated by s under T; L m-n remains unscaled. Important sign in N2 is (S,-C), not an oriented rotation (−S,C).

## 2. Opposite pair row phases and exact real hollowing conditions

Since the assumed pure L skew lies in S_X and T coefficient -lambda≠0, the opposite S_Y has zero L skew entry. By earlier row-phase lemma, its two actual complex MU bases can be represented as D_E(alpha)O_C and D_E(beta)O_D, with O_C,O_D real orthogonal. Here their E coordinate is the only phased row. Set k=s cos(alpha) for C, k'=s cos(beta) for D. Both satisfy |k|,|k'|<1. Actual T orthogonality to the two even matrices above requires every real column of each O to hollow both N1(k),N2(k), obtained by replacing s with k in those formulas (actual conjugation by D_E scales the real E-cross entries by cos(alpha)). A real hollow matrix means zero diagonal in that real orthogonal basis.

The real m ray is a common null expectation of both N1,N2, but is forbidden as an actual C/D column: it lies in L real, invariant under the foreign intrinsic J1, contradicting independent triple. Likewise any real E-zero ray of the O basis stays a real L ray after D_E phase and is forbidden.

Boundary cases:
- If C=0 and k≠0, with real column (x,y,z) in E,m,n, the two null equations are x²-z²+sqrt2 S y z=0 and k x(2z+sqrt2 S y)=0. For x=0 the directions are real L rays, forbidden. For x≠0, z=−S y/sqrt2 and x²=3y²/2 give only two projective directions, insufficient an orthonormal basis. Thus C=0 cannot occur with nonzero k. If both k,k' zero, the row phases alpha,beta agree modulo pi and their relative matrix is real orthogonal, impossible flat order3. Therefore at least one nonzero and C≠0.
- If C≠0 and k=0, equations x²-z²+sqrt2 S yz=0 and -sqrt2 C y z=0. If z=0 then x=0 gives forbidden m; if y=0 there are only the two E/n sum-difference directions. Hence k=0 impossible and similarly k'≠0.

## 3. A third exact hollow matrix from the commutator and missing real ray

For fixed C,S,k nonzero as relevant, let w be real axial vector of commutator [N1(k),N2(k)] (real skew, convention [w]_cross). Direct multiplication gives
 w=(C(1-k²)/sqrt2, 3k/2,0) in E,m,n coordinates.
Let m=(0,1,0). Define Z=(m w^T+w m^T)/2-(m dot w) Id/3.
We claim Z is also hollow in any allowed actual real basis O that hollows N1,N2. In those real coordinates both N matrices have zero diagonal. Write their three offdiag coefficients in cyclic complementary order as vectors a,b; their commutator axial vector is a×b (up to orientation sign of O). The common null m expectation means the vector (m2 m3,m3 m1,m1 m2) is orthogonal to a and b. N1,N2 are linearly independent for k≠0, so their coefficient vectors independent. Because m is not an actual basis ray, at least two m coordinates nonzero, so this product vector nonzero. Thus commutator axial coordinates proportional to that vector, making all three products m_i w_i equal, including when a coordinate vanishes. Consequently Z has zero diagonal in the same basis. This argument does NOT require m to be unbiased to that basis.

Use orthonormal real symmetric traceless coordinate basis
 diag(1,0,-1)/sqrt2, diag(1,-2,1)/sqrt6, Sym(E,m)/sqrt2, Sym(E,n)/sqrt2, Sym(m,n)/sqrt2,
where Sym(e_i,e_j)=e_i e_j^T+e_j e_i^T. The three hollow matrices N1,N2,Z have coefficient rows exactly
 [sqrt2,0,C k,0,S],
 [0,0,S k,sqrt2 k,-C],
 [0,-sqrt6 k/2,C(1-k²)/2,0,0].
They are independent (successively nonzero first diagonal, E-n, second diagonal coordinate, k≠0). Thus their common orthogonal complement is precisely the real Cartan diagonal space of the actual O basis, dimension2. This is a complete necessary operator-space identification, not just two expectation equations.

## 4. Exact weighted pairing contradicts complex MU for the opposite row-phase pair

Let k1=s cos(alpha), k2=s cos(beta), phi=beta-alpha and h=cos(phi). If O_C and O_D are the two actual real bases above, their real traceless diagonal Cartan spaces must be orthogonal under
 T_phi=diag(1,1,h,h,1)
in the displayed five-dimensional coordinate basis, because conjugating one by D_E(phi) leaves diagonal and L block real entries unchanged and scales E-m,E-n real cross inner products by cos(phi). This is exactly required by their actual complex MU. We now show no solution using literal nullspace identities.

Case S≠0 (also C≠0,k1 k2≠0 established). A basis of the nullspace of the three rows of Section3 at parameter k is
 v1(k)=(C k/S, sqrt3 C(k²-1)/(3 S k), -sqrt2/S, 1,0),
 v2(k)=(-sqrt2/(2S), -sqrt6 C²(k²-1)/(6 S k²), C/(S k),0,1).
The fifth/ fourth distinct unit slots ensure independence; direct multiplication verifies the null equations (using C²+S²=1). Define
 A0=C²(4 k1² k2²-k1²-k2²+1).
The two weighted cross inner products v1(k1)·T_phi v1(k2) and v1(k1)·T_phi v2(k2), after multiplying their nonzero denominators, have respective numerators
 A0 +3 S² h k1 k2+6 h k1 k2,
 A0 +3 S² k1² k2²+6 h k1 k2.
Both must vanish. Subtract to get h=k1 k2. But the latter numerator then equals
 C²(1-k1²)(1-k2²)+(3 C²+3 S²+6) k1² k2²>0,
since |k_i|<1 and k_i≠0. Contradiction. No division by a sign-unknown quantity is needed beyond established nonzero denominators in these exact zero equations.

Case S=0, C=±1. A nullspace basis instead is
 w1(k)=(-C k/sqrt2,C(1-k²)/(sqrt6 k),1,0,0),
 w2(k)=(0,0,0,1,sqrt2 C k).
Their weighted cross inner products give
 h+2k1 k2=0,
 3 k1² k2²+(1-k1²)(1-k2²)+6 h k1 k2=0.
Thus (1-k1²)(1-k2²)=9 k1² k2². Writing t_i=k_i²,p=t1 t2>0 gives t1+t2=1-8p. But h=cos(beta-alpha)=cos alpha cos beta+sin alpha sin beta, and k_i=s cos phase_i. Since h=-2 k1 k2, we obtain sin alpha sin beta=-(2+1/s²)k1 k2. Squaring yields
 (s²-t1)(s²-t2)=(2s²+1)² p.
Substituting the prior sum gives s²(s²-1)(1-4p)=0. As 0<s²<1, p=1/4, so t1+t2=−1, absurd. This excludes the boundary as well.

## 5. Scope and exact replay

Thus the specific signed-spectrum branch with one actual total odd plane graph-type AND containing the pure L skew mode is fully excluded. The remaining total-odd oblique plane, product-zero plane, and the quotient graph configurations are not excluded here. The proof does not assume the two actual kernel lines coincide. It uses literal complex MU pair projector spaces and no numerical spectral parameter inference.

dec31-mub-signed-odd-graph-exclusion-replay.py actual Python/SymPy1.14 EXIT0 verifies exact orientation matrices, commutator hollow vector, both literal nullspace bases, all weighted cross inner product numerators, and final boundary polynomial. The graph odd-conjugation and row-phase antecedents are prior actual reviewed proofs.
