# Two agreeing intrinsic eigenangles force invertible cross-block graphs and a dominant slope

Dec31 08:12 SGT. New nonscalar spectral chart for opposite pair intrinsic structures of an all-independent quaternionic MU quartet in H³. Suppose the normalized anticommutator spectrum is {1,1,t}, -1<t<1 (or {-1,-1,t} after overall sign). Thus the two structures agree on a quaternionic 2-plane L and differ by a genuine intermediate angle on exceptional quaternionic line E. We prove both actual complex MU pair centered-projector spaces have ZERO intersection with the pure complex Hermitian E-L cross-block space. Consequently their exact weighted-complement graph maps between block-diagonal and cross-block spaces are invertible four-dimensional maps. The graph's four positive singular slopes must obey a strict dominant-weight constraint. This rules out all positive pure-cross intersection ranks, but not the full invertible graph chart or unrestricted MUB6. No constant-axial assumption; actual common-Kramers quartet would be all-independent by #1629.

## 1. Exact canonical chart and positive dephasing pairing

As in the earlier signed-spectrum decomposition, any J1=i chart has J2=iH+B j with H complex Hermitian equal to the normalized anticommutator, B symmetric complex, B conjugate(B)=Id-H², H B=B conjugate(H). Diagonalizing H and normalizing the symmetric unitary factor in each eigenblock gives
 J1=i, J2=diag(t i+s j,i,i), s=sqrt(1-t²)>0.
For eigenvalue1 blocks B=0; the exceptional one-dimensional block has a complex phase removable by a complex unit rotation. Let theta=arccos t in (0,pi), c=cos(theta/2)>0<1, and Q=diag(c+k sin(theta/2),1,1). Thus Q i Q*=J2. Let S_X be the centered complex projector sum of A,B in the J1 chart, and S_Y=Q* S_CD Q the corresponding complex projector sum in the rotated J2 chart, each real dimension4.

The complex C_i part of QYQ* retains all block-diagonal E/L entries and multiplies cross entries by c (both real and imaginary parts): this is immediate from the quaternion rotation coefficients cos((theta_E-theta_L)/2)=cos((theta_E+theta_L)/2)=c, or direct multiplication. Therefore actual quaternionic MU gives S_X,S_Y orthogonal under the positive definite real Frobenius pairing map T with T=Id on B and c Id on C, where B is complex Hermitian traceless block-diagonal space dimension4, and C is Hermitian pure E-L cross-block space dimension4. The underlying Euclidean spaces B,C are orthogonal. Equality of dimensions makes S_Y=(T S_X)^perp. The plane L and line E are invariant quaternion subspaces under both intrinsic structures.

## 2. No actual pure-cross plane of dimension2

Suppose S_X∩C contains a real 2-plane. Every matrix in C has form [[0,w*],[w,0_(2x2)]], hence is singular (rank<=2), and is odd under the unitary block reflection diag(-1,1,1). By the complete fifteen-plane classification of singular real two-planes in a complex qutrit MU pair S (previous independently proved anticommutation theorem, purely about the pair space), it is either product-zero or graph in A,B normalized complex Fourier coordinates.

Product-zero: it contains a nonzero traceless singular diagonal matrix in the actual A basis, whose zero eigline is one actual A ray. As a nonzero cross-block matrix its complex kernel lies entirely in L, since its off-block vector w≠0 and the E component of a null vector must vanish. That complex A ray in L is invariant under J2 (which equals i on L), impossible by the intrinsic foreign-structure invariant-ray lemma for independent triple C,D,A. This proof uses only the singular-plane classification, not the earlier conjugation uniqueness.

Graph: the singular plane has the exact form H(D)=D-K_pi D K_pi^-1 for the matched actual A,B ray bijection given by a Fourier anti-conjugation K_pi in the preceding classification. For each centered diagonal projector in A, the difference P_(a_j)-P_(b_pi(j)) therefore belongs to C. Hence these two actual complex projectors have identical E and L diagonal blocks. Neither a_j nor b_pi(j) lies wholly in E or L, as either such ray is J2-invariant and contradicts its independent third triple with C,D. Select phases so the nonzero L projections of b equal those of a, possible because their L rank-one blocks are identical. Their E components then differ by a unit phase e^(i phi_j). For two distinct indices j,k, the original A orthogonality gives <a_Lj,a_Lk>=-conj(a_Ej)a_Ek, and B orthogonality gives
 (e^(i(phi_k-phi_j))-1) conj(a_Ej)a_Ek=0.
All E components nonzero, so all phase factors are the same, e^(i phi). Thus B=D(phi) A after relabel and column phases, where D(phi) multiplies E by phase e^(i phi) and identity on L.

Their relative complex MU matrix equals A*D(phi)A=Id+(e^(i phi)-1)u u*, u=A* e_E unit. Flat off-diagonal magnitudes force |e^(i phi)-1|² |u_j|² |u_k|²=1/3 for all j≠k, so all three |u_j|²=1/3. In particular the E weight p_j of every A ray is constant1/3. But J2 acts by i on L and t i+s j on E. For any such complex A ray its foreign compression q_j=<a_j,J2 a_j> has squared norm
 |q_j|²=(1-p_j+t p_j)²+s² p_j²
because its i-axis part is the displayed real coefficient and its sole E quaternionic transverse contribution has norm s p_j. Hence all compression norms constant. In actual CD=I,F normalization the exact DFT compression identity then gives zero cyclic autocorrelation of v_i=2I conj(alpha_i) beta_i, forcing the two zero-mean cyclic product arrays L,M orthogonal. Their leverage identities contradict distinct x_i in the independent triple (proved earlier and repeated in scalar-angle theorem). Thus graph impossible too, so dim(S_X∩C)<=1.

Swap pairs: in the rotated coordinates Q*, J1 agrees with J2 on L and differs only by reversed intermediate angle on E, with the same positive cross coefficient and same C space. The same argument gives dim(S_Y∩C)<=1. This uses actual matched projector block equality in graph case, not an unsupported assumption the unitary block reflection equals the anti-conjugation.

## 3. Positive complement graph normal form and extra exact moments

Put O_X=S_X∩C, O_Y=S_Y∩C, dimensions k_X,k_Y∈{0,1}. They are Euclidean orthogonal by T pairing with positive c. Their common cross complement C0=(O_X⊕O_Y)^perp in C has dimension d=4-k_X-k_Y. As in the earlier inverse graph lemma, real block projection images V_X,V_Y have dimensions 4-k_X,4-k_Y. Remove own odd components from graph lifts; cross T-orthogonality against the other's O puts their cross parts in C0. Therefore S_X=O_X⊕{r+A(r):r∈V_X} and S_Y=O_Y⊕{v+B(v):v∈V_Y}. The pure block kernels L_X=ker A=V_Y^perp in B, L_Y=ker B=V_X^perp in B, since dimension lower bound equals the corresponding opposite complement dimension k_Y,k_X. Thus B=L_X⊕L_Y⊕B0, B0=V_X∩V_Y dimension d, and both maps restrict to isomorphisms B0→C0. Pair orthogonality is exactly A*B=−c^-1 Id on B0.

Choose orthonormal singular bases R_i of B0 and I_i of C0, actual unit traceless blockdiag/cross Hermitian matrices. The coupled normalized graph modes are
 H_i=(R_i+a_i I_i)/sqrt(1+a_i²), K_i=(R_i+b_i I_i)/sqrt(1+b_i²), a_i>0, b_i=−1/(c a_i).
Every actual pair space has square sum 4 Id/3 in any orthonormal operator basis (two traceless Cartans). Block reflection (unitary conjugation) flips C but retains B and maps each MU pair to another MU pair. Comparing its square moment to the original gives
 sum_i kappa_X,i V_i=0, sum_i kappa_Y,i V_i=0,
 V_i=R_i I_i+I_i R_i, kappa_X,i=a_i/(1+a_i²), kappa_Y,i=b_i/(1+b_i²).  (1)
Adding the original two square moments and comparing to the full traceless Hermitian orthonormal square sum 8 Id/3, then taking blockdiag entries, gives
 sum_i w_i D_i=0, D_i=R_i²-I_i²,
 w_i=(1-c²)a_i²/[(1+a_i²)(1+c² a_i²)]>0.                (2)
Pure block and pure cross components cancel because the two pure subspaces together with the common B0,C0 bases are full orthonormal bases in B,C. These are actual additional Cartan moments, not just abstract graph pairing.

## 4. Exact block-cross norm identity

For any unit Frobenius traceless blockdiag Hermitian R=diag(r,M), real r, complex Hermitian 2x2 M trace -r, and unit cross Hermitian I=[[0,w*],[w,0]], ||w||²=1/2, put v=sqrt(2) w. Then
  ||R²-I²||_F = ||R I+I R||_F.                            (3)
To prove it, traceless Hermitian dimension3 gives Tr R^4=Tr I^4=1/2. Also I²=(P_E+P_v)/2, so
 ||R²-I²||²=1-r²-v* M² v.
Since r²+Tr M²=1 and Tr M=-r, det M=r²-1/2; the 2x2 Cayley-Hamilton identity M²+r M+(r²-1/2)Id=0 gives this squared norm equal to 1/2+r v* M v. Meanwhile R I+I R is cross with vector (M+r Id)w. Its Frobenius norm² is ||(M+r Id)v||² =1/2+r v* M v by the same Cayley-Hamilton identity. This establishes (3) without a spectral approximation. In particular D_i=0 iff V_i=0.

## 5. Positive pure-cross intersection ranks all excluded

If k_X=k_Y=1 then d=2. Distinct slopes give distinct ratios of coefficients kappa_X/kappa_Y in (1), hence both V_i=0 and both D_i=0 by (3). Equal slopes give equal positive weights in (2), so D1+D2=0 and equal graph real weights rho_i²=1/(1+a_i²). In either case sum rho_i² D_i=0. The X pair has one pure block unit matrix L_X and one pure cross unit O_X, and the common I_i span the orthogonal complement of O_X,O_Y in C. The REAL BLOCK moment is then
 L_X²+sum_(own cross and common cross) I²=4/3 Id.
Any full orthonormal basis of C has square sum I+P_E (the two normalized real and imaginary cross basis elements for each L coordinate each contribute (P_E+P_j)/2). Thus
 L_X²=4/3 Id-(Id+P_E-O_Y²).
Its E expectation is 4/3-2+1/2=-1/6, because any normalized cross Hermitian O_Y has square E entry1/2. Impossible for the positive Hermitian square L_X².

If k_X+k_Y=1 then d=3. Suppose distinct slopes sorted a1<a2<a3. By (1) either all V_i=0, or V_i are nonzero collinear, V_i=z_i V with V a unit vector in the real matrix space. Define t_i=a_i², d_i=z_i a_i/[(1+t_i)(1+c²t_i)]. The two equations are exactly sum d_i=sum t_i d_i=0, so d_i=q(t3−t2,-(t3−t1),t2−t1)_i. By (3) the lengths of the matrix vectors w_i D_i in (2) are exactly (1-c²)a_i |d_i|. For q≠0 the middle length exceeds the sum of the others by
 (1-c²)|q|(a2-a1)(a3-a2)(a3-a1)>0,
the same exact polynomial identity as the three-mode scalar-angle proof. This violates the zero-sum triangle inequality (2). Thus for distinct slopes all D_i zero. If exactly two slopes equal, the two ratios in (1) force the singleton V_i zero and the other two sum zero; (3) gives singleton D_i zero and then (2) the other two D's sum zero (equal weights). If all equal, (2) gives sum D_i=0. In every case sum rho_i² D_i=0.

For this k sum1 case choose the pair having own O dimension1, so its pure block dimension (the OTHER k) is0. Its own O plus the three common cross matrices form the full C orthonormal basis. Its real-block square moment therefore reduces to Id+P_E=4/3 Id, impossible. Hence k sum1 also impossible.

We conclude k_X=k_Y=0, d=4. Both actual spaces are invertible full graphs between B and C, with exact reciprocal slopes. This eliminates every nonzero pure-cross intersection rank, not just the >=2 case.

## 6. Surviving invertible graph requires one dominant slope weight

Now R_i form an entire orthonormal basis of B, I_i of C. Let r_i=(R_i)_(E,E) real. The centered E projector P_E-Id/3 lies in B, with squared norm2/3; Parseval gives sum_i r_i²=2/3. Since each I_i² E entry1/2, taking the E entry of (2) gives
  sum_i w_i (r_i²-1/2)=0.
All w_i positive. Thus at least one r_i² must exceed1/2 (if all<=, at least one strict by sum), and at most one can. Call its index h. The other squared entries sum<1/6, so each r_i²<1/6 for i≠h, while r_h²<=2/3. The exact moment then yields
 w_h(r_h²-1/2)=sum_(i≠h) w_i(1/2-r_i²) > (1/3)sum_(i≠h)w_i.
Because r_h²-1/2<=1/6, necessarily
   w_h > 2 sum_(i≠h) w_i.                               (4)
This is a uniform strict dominance condition on the actual graph singular slopes' weights, independent of numerical samples. In particular equal weights, or any comparatively balanced weight profile, cannot occur. It also forces at least THREE distinct singular slopes. Indeed the dominant index h has uniquely largest weight, hence its slope must be singleton if at most two distinct slopes exist. With just two distinct slopes the two vector equations (1) force the sum of V_i in each equal-slope group separately zero by their distinct coefficient ratios; the singleton dominant group would give V_h=0, hence D_h=0 by (3), contrary to its strictly positive E entry r_h²−1/2. A single slope was already impossible. This does not assert that three or four distinct slopes suffice. It leaves a sharply asymmetric four-mode chart; no sufficiency or full no-go is claimed.

## 7. Exact replay

dec31-mub-agree-plane-no-cross-intersection-replay.py actual Python/SymPy1.14 stdin EXIT0 verifies the general block-cross difference/anticommutator norm identity by exact symbolic polynomial reduction modulo unit norm constraints, full cross orthonormal square sum, B exceptional-coordinate Parseval norm, and exact three-mode positive triangle polynomial. The singular plane classification and foreign compression antecedents are previously independent-audited. All residual graph and dominant weight deductions above are analytic; no numeric feasibility inference.
