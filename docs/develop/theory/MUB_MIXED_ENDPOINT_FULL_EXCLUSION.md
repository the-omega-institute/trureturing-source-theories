# Complete mixed-endpoint intrinsic anticommutator exclusion by Bessel saturation and cubic equality

Dec31 08:27 SGT. In any all-independent quaternionic MU quartet in H³, two opposite intrinsic pair structures cannot have normalized Hermitian anticommutator spectrum {1,-1,t}, -1<t<1. This is a complete nonscalar mixed-endpoint spectral chart exclusion, beyond prior kernel bound. Actual common-Kramers complex MUB6 quartet is all-independent by #1629, so obeys it. Other general nonscalar spectra remain open; no unrestricted MUB6 claim.

## 1. Exact kernel reduction in the actual joint chart

For opposite pairs AB,CD with intrinsic J1,J2, normalize J1=i and J2=diag(i,-i,t i+s j), s=sqrt(1-t²)>0. This follows from the previous joint complex normal form J2=iH+B j with H the Hermitian normalized anticommutator, B symmetric, B conjugate(B)=Id-H², H B=B conjugate(H), using distinct eigenvalues and rotating the exceptional complex phase. Let E1,E2,E3 be those real coordinate quaternion lines, all invariant under both structures. Q=diag(1,k,cos(theta/2)+k sin(theta/2)), theta=arccos(t), sends i to J2 by conjugation. Let S_X be actual A,B complex centered Hermitian packet-projector sum in J1 chart, and S_Y=Q* S_CD Q the actual C,D corresponding complex space. Each has real dimension4. The exact cross pairing T from the formula QYQ* followed by complex projection has diagonal traceless weights1, off-diagonal real ij coefficient cos((theta_i-theta_j)/2) and imaginary coefficient cos((theta_i+theta_j)/2), angles (0,pi,theta). Thus kernel N is exactly the two-real-dimensional Hermitian cross-entry plane between E1,E2 (both real and imaginary); all other weights nonzero. Pair MU yields weighted T-orthogonality, so rank6 nondegenerate quotient implies k_X+k_Y>=2 with k_X=dim(S_X∩N), k_Y likewise.

Neither pair intersection can equal2. Otherwise the entire two-plane N is singular and lies in a complex MU centered pair space. By earlier exact fifteen real singular-plane classification, it is product-zero or graph after complex Fourier normalization of that pair. Product-zero contains a nonzero singular diagonal matrix of one actual basis; its zero eigenline is the common coordinate E3 (every nonzero matrix in N has precisely that kernel), so an actual packet line is invariant under the foreign pair intrinsic structure, forbidden by the independent third-frame invariant-ray lemma. In graph case the entire plane is H(D)=D-K_pi D K_pi^-1, where K_pi exchanges the matched complex MU bases in the constructed graph. Evaluating centered diagonal pure projector directions gives each matched difference P_a-P_b∈N. Thus the entire third matrix row and column of the two pure projectors agree. If a has nonzero E3 component, those row/column identities imply P_b=P_a: use a common phase to make the equal-norm third-coordinate components identical, then equal cross entries force both other components identical. This contradicts their MU. Therefore every A ray would have zero E3 component, which is impossible for a full basis. The argument is symmetric in pair roles (Q preserves all three coordinate quaternion lines and the same kernel N for the opposite pairing). Hence exactly k_X=k_Y=1.

## 2. Unit cross-kernel operator forces exact Bessel saturation

Choose a unit Frobenius Hermitian H_X in S_X∩N. Its only nonzero entries are a complex off-diagonal E1/E2 value and its conjugate, of absolute squared modulus1/2. Thus
 H_X²=(Id-P3)/2, H_X²-Id/3=-(P3-Id/3)/2,
where P3 is the rank-one quaternionic projector onto E3 (also a complex rank-one in current chart). Write H_X=h_A+h_B in the actual orthogonal traceless Cartan spaces V_A,V_B of the complex MU pair. Let p_A=||h_A||²,p_B=||h_B||², p_A+p_B=1.

The orthogonal projection of H_X²-Id/3 onto S_X satisfies
 P_{S_X}(H_X²-Id/3)=(h_A²-p_A Id/3)+(h_B²-p_B Id/3).       (1)
Indeed each centered square lies in its own Cartan; the mixed anticommutator has zero projection to either traceless Cartan: for D_A diagonal in A, both trace contributions reduce by cyclicity to Tr(D_A h_A h_B), which is zero because the product D_A h_A is diagonal in A and traceless h_B from MU basis B has zero A-diagonal. The B case identical. All Hermitian products here use ordinary complex trace (equal to real quaternionic trace on the actual same-complex chart).

For traceless real-diagonal Hermitian 3x3 h, Newton identities give Tr h^4=(Tr h²)^2/2. Therefore ||h²-p Id/3||²=p²/6. The two terms in (1) are orthogonal, so
 ||P_{S_X}(H_X²-Id/3)||²=(p_A²+p_B²)/6>=1/12.
Set Z=P3-Id/3. This means V_X=P_{S_X} Z satisfies ||V_X||²>=1/3. Similarly choose unit H_Y∈S_Y∩N and transport by Q to actual quaternionic CD coordinates; since its square is (Id-P3)/2 (Q fixes each coordinate line), the same argument gives V_Y=P_{S_CD} Z norm²>=1/3 in the full quaternionic Hermitian space.

Crucial: the actual quaternionic centered projector spaces S_X and S_CD are orthogonal in their original common quaternionic Hilbert space by all actual MU overlaps 1/3. They are not the transformed cross-weighted complex spaces for this Bessel argument. Since ||Z||²=2/3, orthogonal projection Bessel implies ||V_X||²+||V_Y||²<=2/3, so both EXACTLY 1/3. Equality also gives
  Z=V_X+V_Y,             p_A=p_B=1/2
and the same equal decomposition norm in C,D. In particular every inequality is sharp; no generic saturation assumption is used.

## 3. Exact projections fixed by the distinct intrinsic spectrum

V_X commutes with J1, and V_Y commutes with J2, by their actual pair spaces. The common coordinate projector Z commutes with both. Since Z=V_X+V_Y, each V_X,V_Y commutes with BOTH intrinsic structures (subtract the other already commuting term). Therefore they commute with their normalized anticommutator, whose three real eigenvalues 1,-1,t are distinct. Hence V_X,V_Y are diagonal real in E1,E2,E3.

Their inner product is zero, norms²1/3, and sum Z=diag(-1/3,-1/3,2/3). Thus V_X·Z=||V_X||²=1/3. Since V_X traceless, this inner product equals its E3 entry, so that entry is 1/3 and the first two sum -1/3. Solving its square norm gives exactly, up to swap E1,E2,
 V_X=diag(-1/6+1/(2sqrt3), -1/6-1/(2sqrt3), 1/3),
 V_Y=diag(-1/6-1/(2sqrt3), -1/6+1/(2sqrt3), 1/3).
In particular V_X11 V_X22=-1/18. The H_X cross unit anti-diagonal phase is immaterial: for a real variable z, direct determinant of its 2x2 block and the third coordinate gives
 Tr(H_X+z V_X)^3=3det(H_X+z V_X)= -z/2-z³/18.            (2)
This is an exact identity for every cross phase, not a gauge assuming real H.

## 4. Split Cartan cubic forces repeated spectra of both summands

Let W_A=h_A²-Id/6 and W_B=h_B²-Id/6, using exact p_A=p_B=1/2. Equation (1) gives V_X=-2(W_A+W_B). For any traceless diagonal matrices X_A from A Cartan and X_B from B Cartan, trace cubic splits:
 Tr(X_A+X_B)^3=Tr X_A³+Tr X_B³,
because all mixed trace terms vanish by MU zero diagonals (cyclic trace reduces to Tr X_A² X_B and Tr X_A X_B²). Apply to H_X+z V_X with components h_A-2z W_A and h_B-2z W_B. Since Tr H_X³=0, write k=Tr h_A³=-Tr h_B³. For traceless dimension3 h with Tr h²=1/2, exact Newton recurrence from characteristic polynomial gives
 Tr h^4=1/8, Tr h^6=1/32+(Tr h³)^2/3.
Therefore Tr(h²-Id/6)^3=-1/288+(Tr h³)^2/3. The z³ coefficient of the split cubic is
 -8(Tr W_A³+Tr W_B³)=1/18-16 k²/3.
Equating with the exact -1/18 coefficient in (2) forces k²=1/48.

For traceless Hermitian h with real eigenvalues, the characteristic discriminant is (Tr h²)^3/2-3(Tr h³)^2>=0 (exact squared product of eigenvalue differences). Thus k²<=1/48 for the norm here, with equality precisely a repeated eigenvalue. Both h_A,h_B are nonzero norm²1/2 and attain equality, so each is a scalar multiple of one centered actual ray projector (the unique simple eigenvalue line in its diagonal basis). The coefficients have opposite signs because their cube traces opposite, and square magnitude3/4 because each centered ray projector norm²2/3. Consequently
 H_X=±sqrt3/2 (P_a-P_b)
for actual A,B rays. In particular that difference is supported purely cross between E1,E2. Equality of the third row/column of their projectors means either both third-coordinate amplitudes zero, or the entire rays coincide (align nonzero third components, then recover each other coordinate from equal cross entries). The latter contradicts MU. Thus both a,b lie in quaternionic E3^perp. The same argument for the actual CD pair in its normalized chart uses H_Y,V_Y and gives actual c,d also in E3^perp; the block rotation Q preserves this coordinate plane. Hence four rays, one from each basis, lie in the SAME quaternionic 2-plane, so any three are a dependent triple. Contradiction.

## 5. Conclusion and auxiliary scope

Both mixed endpoint kernel ranks and their only remaining (1,1) case are fully excluded. The proof uses actual quaternionic Bessel saturation, not a false orthogonality after the cross-weighted chart transformation. It needs all four quaternionic triples independent. It applies by overall structure sign and coordinate permutation to any pair spectrum containing both +1 and -1 with remaining eigenvalue intermediate; endpoint third eigenvalue is commuting, already excluded. No general spectrum or unrestricted MUB6 claim.

The last argument also applies to any opposite spectrum with three DISTINCT anticommutator eigenvalues and a common zero coefficient for a complex cross pair where BOTH actual projector spaces meet that 2D cross plane nontrivially (even if each intersection is only one-dimensional and their actual cross phases differ): the two resulting H² share the same coordinate P3, so Bessel/cubic proof identical. For general distinct spectrum with only one zero imaginary coefficient (theta_i+theta_j=pi, not endpoints), rank7 demands at least one kernel intersection, and the reasoning now forbids both; exactly one meeting remains. This auxiliary observation is a necessary condition only.

## 6. Exact replay

dec31-mub-mixed-endpoint-full-exclusion-replay.py actual Python/SymPy1.14 stdin EXIT0 checks symbolically traceless fourth and sixth moments, centered-square cube, discriminant equality, literal H+zV cubic with arbitrary complex cross phase, and exact equality k²=1/48. All previous singular-plane and independent-triple antecedents separately audited. The Bessel saturation and diagonal/cubic steps are universal analytic arguments, not sampled feasibility.
