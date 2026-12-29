# Intrinsic quaternionic pair structures cannot anticommute in any all-independent MU quartet

Dec30 07:03 SGT. Strengthens the previous pairwise noncommutation theorem. Let A,B,C,D be quaternionic MU frames in H³ whose four triples are independent (no dependent selected three quaternionic rays). Each of their six unordered pair links has its intrinsic quaternion-linear complex structure unique up to sign by the preceding theorem. Then no two of these six structures commute OR anticommute. The new result excludes the entire anticommuting opposite-pair stratum, without constant-axial hypotheses. Together with actual physical #1629 this applies to any hypothetical common-Kramers complex MUB6 quartet. It does not exclude intermediate noncommuting, nonanticommuting angles or unrestricted MUB6.

## 1. Anti-commuting structures give orthogonal rank projections into dimension five

Suppose for contradiction J_AB J_CD=−J_CD J_AB for two disjoint links. Put J_AB=i in quaternionic coordinates. Since J_CD anticommutes with i, its quaternionic matrix is M j with complex M. Its unitary and square-minus-identity properties imply M is unitary and M conjugate(M)=Id. Therefore K(z)=M conjugate(z) is an antiunitary involution on the complex 3-dimensional chart. It has an orthonormal real fixed basis: every complex vector is a complex combination of fixed vectors by writing z=(z+Kz)/2+i(z−Kz)/(2i), both parts fixed, and Gram-Schmidt on the fixed real vector space uses real inner products. A complex change of coordinates thus makes J_AB=i and J_CD=j simultaneously.

As in the noncommutation theorem, the real traceless Hermitian spaces S_AB=V_A⊕V_B and S_CD=V_C⊕V_D each have real dimension4, and they are orthogonal by actual quaternionic MU. Their matrix entries belong respectively to the complex subfields C_i and C_j because their rank-one projectors commute with their own intrinsic structure. The shared traceless real symmetric matrices W have dimension5. Real Frobenius products between an i-imaginary and a j-imaginary matrix entry vanish; the real and imaginary parts also have zero cross inner product. Thus their real-symmetric projections into W are orthogonal. The sum of the two projection ranks is at most5, so at least one rank is at most2. Without loss take AB (swap the two pair names if needed).

The kernel of the real-symmetric projection on S_AB consists of pure i-imaginary skew-symmetric Hermitian matrices in the common chart, equivalently K-odd matrices for the antiunitary involution K associated with J_CD. Each such matrix is singular, since an antisymmetric real 3x3 matrix has determinant zero. In any other complex coordinates the same kernel consists of H satisfying K H K^-1=−H, and is still singular. Rank at most2 gives a real 2-dimensional linear subspace of singular matrices in S_AB. We classify it exactly.

## 2. All real two-dimensional linear singular spaces inside a complex qutrit pair MASA-sum

Normalize A,B as I,F over C_i, with F_uv=omega^(uv)/sqrt(3), preserving the actual conjugation K (possibly changed by conjugate coordinates). The real space S_AB consists precisely of
 H=D+C, D=diag(d0,d1,d2), real d0+d1+d2=0,
 C_01=C_12=C_20=z, C_10=C_21=C_02=conj z, C_ii=0.
This follows by expressing a traceless real diagonal matrix in the Fourier basis: its diagonal in I is zero and its cyclic entries are identical. Thus C is a 2-real-dimensional space, D is a separate 2-real-dimensional space. Expanding the determinant gives
 det H=d0 d1 d2-(d0+d1+d2)|z|²+2 Re z³
      = -x y(x+y)+2 a(a−sqrt(3)b)(a+sqrt(3)b),           (1)
where d=(x,y,−x−y) and z=a+ib. Each binary cubic is the product of three DISTINCT real-linear factors.

Let U be a real dimension2 linear subspace of S_AB on which (1) vanishes identically. The projections of U to D and C have ranks each at least1; rank0 would identify U with the full other two-dimensional binary cubic plane, where the cubic is not identically zero. If one rank is1 and the other2, in coordinates on U the first cubic is either zero or a nonzero multiple of one real linear form cubed. The second is a product of three distinct linear factors, impossible by polynomial equality. Thus only two types remain:

(i) Both ranks1. Then U is exactly the direct sum of its two projected lines (both independently variable). Each binary cubic vanishes on its corresponding line, giving exactly the nine choices of one of three root lines from each cubic. We call these product-zero planes.

(ii) Both ranks2. Then U is the graph of an invertible real linear map T:D→C with det T(D)=−det D for all D. On the projective real line T bijects the three distinct root directions of the first cubic to those of the second. There are exactly six possible correspondences; each determines the projective linear map uniquely (a projective linear map of RP¹ fixing three distinct points is identity). The residual nonzero real scalar of T is determined uniquely by the cubic equality, since a nonzero real number has a unique real cube root. Thus there are at most six graph planes. We now construct six actual distinct ones, so the list is complete.

For each permutation pi(j)=eps j+b of Z3, eps=±1,b in Z3, let
 M_ij = omega^(i pi(j)+ b j)/sqrt(3).
M is a column permutation and diagonal phase of F, hence unitary; it is symmetric because i pi(j)+b j=eps i j+b i+b j is symmetric. Hence K_pi=M conjugation is an antiunitary involution taking I ray j to F ray pi(j) and vice versa. Its induced odd graph
 H(D)=D−K_pi D K_pi^-1
has off-diagonal component in the Fourier diagonal traceless space, and satisfies K_pi H(D) K_pi^-1=−H(D). It is the graph of a linear isomorphism D→C (the minus conjugation is an isomorphism of the two traceless diagonal spaces). The graphs for six distinct pi differ, because the permutation of three Fourier diagonal entries differs on the traceless real plane. These are the six graph planes. All matrices in each graph are odd under a conjugation and therefore singular in dimension3, as established in Section1. This proves the complete real two-plane classification, including verification that every listed plane is singular. It also excludes a singular linear space of dimension3 or more, since such a space contains infinitely many distinct 2-planes while the list has exactly fifteen.

## 3. Product-zero odd planes force a third-frame ray invariant under the other pair's intrinsic structure

If the actual K-odd plane from Section1 is product-zero, it contains a nonzero traceless real diagonal matrix D with det D=0, thus eigenvalues lambda,−lambda,0 distinct. The actual K anticommutes with D, so it exchanges its two nonzero eigenspaces and fixes the zero eigenspace, which is an actual A ray. In the quaternionic chart J_CD=M j acts on a complex vector v by J_CD v=K(v) j. Therefore this A quaternionic ray is invariant under J_CD.

But no ray of an independent third quaternionic MU frame can be invariant under the pair's intrinsic complex structure. To prove this independently, put the pair C,D in I,F normalized with intrinsic structure i. The third frame A is D_p F with unit quaternion rows p_i=alpha_i+beta_i J (right quaternion line phase conventions). If one column A_k is invariant under global i, select its right unit quaternion phase u so its representative entries commute with i: indeed i v=v q for a pure unit quaternion q, and choose u with q u=u i. Then each p_i omega^(ik) u is complex. Equivalently p_i is a left complex scalar times the common unit quaternion u^-1 times a right complex phase. Both left and right complex unit phases preserve |alpha(p_i)|², and all rows p_i are unit. Thus all three x_i=|alpha_i|² are the same. The intrinsic triple discriminant vanishes by #1639, so the triple is dependent by the credited criterion, contradiction. This does not require the full third frame to be invariant. It handles any invariant ray including arbitrary right quaternion representative phases. Therefore the product-zero case is impossible.

## 4. Graph odd plane forces the actual anti-conjugation to exchange the pair frames

Suppose instead the actual odd plane is one of the six graph planes H(D)=D−K_pi D K_pi^-1. We must show the actual K is K_pi up to phase; merely identifying one possible conjugation would not suffice.

Both K and K_pi send every H(D) to −H(D), so their product is a complex unitary commuting with all H(D). We show the complex unitary commutant of this graph consists only of scalars. If a commuting unitary is nonscalar, its unitary diagonalization in complex dimension3 has a one-dimensional eigenspace (even if one other eigenvalue has multiplicity2). That would be a common eigenline of all H(D).

Any common eigenline has a real eigenvalue functional lambda(D) linear in D. Every nonzero H(D) is a nonzero singular traceless Hermitian 3x3 matrix and hence has eigenvalues 0,±sqrt(tr(H(D)^2)/2). The latter square is a positive definite quadratic form on the real 2-plane of D, since the graph embedding D→H(D) is injective. If lambda is not identically zero, on the nonempty open set where lambda≠0 its square equals this positive definite quadratic. Equality of polynomials would give a rank-one square equal to a rank-two positive definite quadratic, impossible. Thus lambda=0 for every D. The common eigenline would belong to the common kernel of all H(D). Extend H(D) to all real diagonal matrices by the same formula, which vanishes on Id. For each coordinate projector P_j the kernel equation would give
 P_j v=K_pi P_j K_pi^-1 v=P_(F_pi(j)) v.
The ranges of these two rank-one projectors are distinct complex lines (the pair is MU), hence their intersection is zero. It follows P_j v=0 for every j, so v=0. There is no common eigenline. The commutant is scalar as claimed.

It follows K=phase*K_pi, so K actually exchanges the ray sets A and B. In the quaternionic chart J_CD acts on a complex representative v by K(v) j, and right j does not change its quaternionic line. Thus the actual quaternionic frame B equals J_CD A as a set of packet rays. This is a physical-independent quaternionic relation, not just a matrix equivalence. This conclusion holds for every graph-plane case including all six permutations and any scalar phase of K.

## 5. Exact quaternionic autocorrelation contradiction for the exchanged frames

Normalize C,D as I,F in the intrinsic J_CD complex subfield (rename its axis I). Write A=D_p F, p_i=alpha_i+beta_i J, |alpha_i|²+|beta_i|²=1, in the actual triple normalization. Since B=J_CD A, we may take its literal columns B=D_(I p) F; arbitrary prior packet label permutations are irrelevant to pair MU. Their relative quaternionic matrix is therefore F* D_q F with q_i=p_i* I p_i. The exact component multiplication gives
 q_i=I (|alpha_i|²−|beta_i|²) + 2 I conj(alpha_i) beta_i J.     (2)
This formula uses J I=−I J, and no noncommuting factor is reordered beyond that convention.

The actual quaternionic Fourier MU criterion is equivalent to the separate zero cyclic autocorrelations of both complex component arrays. It holds for the original C,D,A triple, giving
 L_m=conj(alpha_(m+1)) alpha_(m+2), M_m=conj(beta_(m+1)) beta_(m+2),
 sum_m L_m=sum_m M_m=0.
It also holds for the frame pair A,B with relative F* D_q F, so the cyclic autocorrelation of the beta component in (2) gives
 0=4 sum_m conj(L_m) M_m.
Consequently L,M are orthogonal in the complex 2-plane orthogonal to (1,1,1). Their norms are positive because all x_i=|alpha_i|² and 1−x_i are strictly positive in an independent triple. Their normalized versions are therefore an orthonormal basis of this plane. The orthogonal projection onto the plane has diagonal 2/3, hence each row satisfies
 |L_m|²/||L||² + |M_m|²/||M||² = 2/3.                     (3)
Substitute the literal squared cyclic products x_j x_k and (1−x_j)(1−x_k) in this equation. Subtract the equations on two adjacent indices, which share one component x_k, to obtain
 (x_j−x_i) [x_k/||L||² − (1−x_k)/||M||²]=0.
Since all three x_i are pairwise DISTINCT in the independent triple (#1639), every bracket must vanish, so each x_k equals the same positive number ||L||²/(||L||²+||M||²). Contradiction. Thus graph case is impossible too.

These two exact cases exhaust Section2. The opposite pair structures of an all-independent quaternionic MU quartet can NEVER anticommute.

## 6. Global result for all six pair structures

For adjacent links AB,AC in an independent triple I,F,D_p F, the two structures are diag(I) and diag(p_i I p_i*). Their anticommutator has real diagonal -2(2x_i−1), so
 ||J_AB J_AC + J_AC J_AB||_F² = 4 sum_i (2x_i−1)² >0,
since all x_i are distinct and cannot all equal 1/2. The previous theorem gives noncommutation for all adjacent and disjoint links; Sections1–5 now give nonanticommutation for all disjoint links. Thus all six intrinsic complex structures are pairwise neither commuting nor anticommuting in every all-independent quaternionic MU quartet. This is an exact structural restriction not requiring any constant axial chart. It does not forbid general intermediate orientations; no sufficiency claim is made.

## 7. Exact replay

dec30-mub-intrinsic-anticommutation-replay.py actual pinned ordinary Python/SymPy1.14 stdin EXIT0: PASS 6 actual symmetric anti-conjugations, 9 product-zero lines, singular determinant, graph kernels, quaternion beta transport and zero-mean leverage identity. It independently verifies the determinant cubic in all four real variables, all six actual symmetric antiunitaries and graph odd relations, all nine product-zero planes, the absence of a common kernel for the graph representatives, the exact quaternion component expansion (2), and the row leverage identity for a nonzero zero-mean orthogonal pair. The complete cubic-plane classification, commutant proof and contradiction require the analytic arguments above, not finite sampling.
