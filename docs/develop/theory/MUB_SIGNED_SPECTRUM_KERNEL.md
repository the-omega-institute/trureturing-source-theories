# Signed-isoclinic opposite pair spectrum forces exactly one kernel direction per pair

Dec30 07:45 SGT. New scoped nonscalar anticommutator reduction after complete scalar isoclinic exclusion. In an all-independent quaternionic MU quartet in H³ consider disjoint intrinsic structures J1=J_AB,J2=J_CD. Suppose normalized Hermitian anticommutator spectrum is {lambda,-lambda,-lambda}, 0<|lambda|<1 (the multiplicities matter; changing the sign of a structure covers {lambda,lambda,-lambda}). In the exact joint complex coordinate pairing map, the kernel is a two-real-dimensional imaginary skew cross-block space. We prove each actual pair centered projector space meets this kernel in EXACTLY one real dimension. This rules out the full two-dimensional kernel branch and reduces the signed spectrum to the (1,1) intersections. No full signed-spectrum or unrestricted MUB6 exclusion.

## 1. Canonical joint chart and rank-six pairing

Put J1=i in quaternionic coordinates. Write J2=i H+B j where H complex Hermitian and B complex symmetric. From J2²=-Id its complex and anti-complex parts satisfy B conjugate(B)=Id-H² and H B=B conjugate(H). The normalized anticommutator is H. Diagonalize H by a complex unitary to lambda D, D=diag(1,-1,-1), exceptional real coordinate E and other plane L. Then B is block diagonal on equal eigenvalues, with B conjugate(B)=(1-lambda²)Id. Within each real eigenblock normalize the unitary symmetric B/s, s=sqrt(1-lambda²)>0, to identity by a complex congruence: its associated antiunitary involution has a real orthonormal fixed basis by the same real-basis proof as the earlier anticommuting normal form. Thus
 J1=i, J2=lambda D i+s j.
The complex structure K0=j anticommutes with J1 and induces ordinary complex conjugation K on its complex chart. It need not itself be intrinsic to any pair.

Let theta=arccos(lambda), and put Q=diag(q_E,q_L,q_L), q_E=cos(theta/2)+k sin(theta/2), q_L=cos((pi-theta)/2)+k sin((pi-theta)/2), so Q i Q*=J2. Let S_X be A,B centered Hermitian packet projector sum in C_i, and S_Y=Q* S_CD Q be the corresponding C,D complex pair space. For real symmetric and imaginary skew parts of a complex Hermitian matrix Y, the C_i component of QYQ* scales real (i,j) entry by cos((theta_i-theta_j)/2), imaginary entry by cos((theta_i+theta_j)/2), diagonal by1; this follows directly from q_i q_j* and q_i i q_j* expansions. Since all actual quaternionic MU cross projector products are zero after centering, S_X,S_Y are orthogonal under this real selfadjoint weighted pairing map T. Its kernel is precisely
 K_space={pure imaginary Hermitian skew cross-block matrices E↔L}, real dimension2.
Indeed same-block real coefficient1, same L-block imaginary coefficient -lambda nonzero; cross real coefficient s>0, cross imag coefficient0. Hence rank T=6 on complex traceless Hermitian space dim8. On its range the pairing is nondegenerate, possibly indefinite, which still implies orthogonal subspace dimension sum<=6. Writing k_X=dim(S_X∩ker T), k_Y analog, the two rank4 actual spaces satisfy (4-k_X)+(4-k_Y)<=6, hence k_X+k_Y>=2. Both k at most2 by kernel dimension. We show neither can equal2.

## 2. Product-zero full-kernel plane impossible

Suppose k_X=2, so the entire K_space is an actual K-odd singular 2-plane in S_X. The independent complete fifteen-plane cubic classification from dec30-mub-intrinsic-anticommutation.md applies: either product-zero or graph, after complex I,F normalization of A,B. This classification concerns the actual conjugation K and is invariant under the coordinate change.

In product-zero case K fixes one actual A ray which is the zero eigline of a nonzero diagonal (in A) traceless Hermitian matrix H in that plane. In the current joint coordinates H is a nonzero imaginary skew matrix supported only E↔L. Its real skew axis, hence its complex zero eigline, is a real line contained in L: a nonzero E↔L skew matrix has kernel the real L direction orthogonal to its cross vector. On L, J2 is the uniform quaternion unit -lambda i+s j, so every real line there, as a quaternionic line, is invariant under J2. Thus this actual A quaternionic ray is invariant under the foreign intrinsic structure of CD, contradicting the earlier invariant-ray lemma/positive packet leakage for the independent triple C,D,A. This uses the signed spectral degeneracy on L, not a scalar-angle assumption.

## 3. Graph full-kernel plane gives exact constant compression contradiction

In graph case the actual anti-conjugation uniqueness proof of the fifteen-plane classification implies K exchanges A,B (scalar unitary commutant of the graph), hence B=K0 A as quaternionic frame sets. Its K-odd plane contains every centered difference P_a-P_(K a) for each A packet ray a. Since this plane is K_space, its L↔L imaginary entry vanishes. Thus each A complex column has Im(v_L1 conj(v_L2))=0. Column phases make both L rows real, and row unitarity forces the remaining E row to be one common complex phase e^(i theta0) times a real row (the exact row-phase lemma). Denote A=diag(e^(i theta0),1,1) O with O real orthogonal, up to irrelevant column phases. Since K exchanges the pair, B can be represented by conjugate(A). Their complex relative MU matrix is therefore, up to phases/permutation,
 A* conjugate(A)=O^T diag(e^(-2i theta0),1,1) O
                =Id+(e^(-2i theta0)-1)u u^T,
 u=O^T e_E a real unit vector. All its off-diagonal entries have squared magnitude1/3, so the three products u_i² u_j² are equal and nonzero. Thus all u_i²=1/3. In particular every actual A ray has squared E-coordinate 1/3. This argument permits all support boundaries initially; flatness eliminates zeros. It is the exact actual complex qutrit MU condition on A,B in their intrinsic structure, not a four-basis approximation.

Now compute the foreign structure compressions q_j=<a_j,J2 a_j>. Since A is complex in the J1=i chart,
 <a_j,D i a_j>=i(1/3-2/3)=-i/3
for every j. Also r_j=<a_j,K0 a_j> is pure imaginary perpendicular to i (K0 anticommutes with J1 and a_j is J1-complex). Since B=K0 A and A,B quaternionic MU, |r_j|²=1/3 for each j. Therefore
 |q_j|² = lambda²/9+s²/3,
constant independent of j. In the actual CD=I,F normalization of triple C,D,A, the foreign compression formula from dec30-mub-isoclinic-intrinsic-structure.md §1 expresses q_j with fixed axial component and beta DFT of v_i=2I conj(alpha_i) beta_i. Constant norm forces constant beta DFT modulus, hence cyclic autocorrelation of v zero. This is exactly 4 inner product of the two zero-mean original cyclic arrays L,M; their orthogonality forces their normalized row leverage sums 2/3. Subtracting adjacent leverage equations forces all x_i equal when x_i are distinct, contradiction. This last argument was proved in full in the earlier anticommutation/isoclinic proofs and does not depend on the spectrum being scalar; only the newly derived constant compression is needed.

Thus k_X cannot equal2 in either case.

## 4. Symmetric conclusion and exact remaining boundary

Exchange the roles of the two opposite pairs. The normalized anticommutator spectrum is unchanged, and the same canonical signed chart and argument apply to the other pair. Explicitly in the Y complex chart obtained by Q*, the foreign structure J1 becomes Q* i Q=lambda D i−s j. A common complex scalar i conjugates j to −j while leaving every complex pair-projector matrix unchanged, so the same signed chart and the same two-dimensional cross imaginary kernel apply with pair roles swapped. Equivalently T is selfadjoint in the displayed charts. Thus k_Y cannot equal2. Together k_X+k_Y>=2 and both <=1 force exactly k_X=k_Y=1.

The remaining signed-angle candidate has each pair projector space meeting the imaginary cross-block kernel in one line, with rank3 images mutually orthogonal for the nondegenerate rank-six weighted pairing. No assertion that this remaining stratum is feasible or excluded. It is strictly narrower than arbitrary nonscalar pair-angle spectra.

## 5. Exact replay

The companion dec30-mub-signed-spectrum-kernel-replay.py ran in actual Python/SymPy1.14 stdin EXIT0, and verifies the literal quaternionic cross-entry pairing coefficients, the rank-six kernel for exact common angle examples with lambda nonzero, exact zero eigline in L for cross skew matrices, rank-one phase MU entry identities, and the constant compression norm from perpendicular component vectors. The universal proofs above are algebraic, not numerical.
