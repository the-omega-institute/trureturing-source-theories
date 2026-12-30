# Signed-spectrum kernel lines must be distinct

Dec31 08:30 SGT. In an all-independent quaternionic MU quartet with opposite normalized intrinsic anticommutator spectrum {lambda,-lambda,-lambda}, 0<|lambda|<1, the earlier signed kernel theorem proves each actual complex pair's intersection with the common 2D imaginary cross kernel is exactly one real line. New: these two lines cannot coincide in the literal canonical complex charts. This excludes all coincident-kernel configurations at every intermediate signed angle; distinct lines remain open. It uses the just-proved exact mixed endpoint Bessel/cubic argument and a new row-phase Jordan projection. No physical constant-axial hypothesis or unrestricted MUB6 claim.

## 1. Actual Bessel saturation in the coincident-kernel chart

Keep J1=i, J2=lambda D i+s j, D=diag(1,-1,-1), exceptional real coordinate line E, common real plane L, as in the signed theorem. The block quaternion rotation Q sends i to J2 and acts by the same scalar unit quaternion on both L coordinates (so it preserves every real coordinate line in L). Actual two pair spaces S_X,S_Y in their complex charts have one kernel line each in the pure imaginary skew cross E-L plane. Suppose they coincide. Choose m∈L real unit so their common unit Hermitian cross-skew generator H is supported E-m; let n∈L real unit orthogonal m. Thus H²=(Id-P_n)/2. After transporting the Y operator by Q into actual common quaternionic coordinates, its square is still (Id-P_n)/2, since Q preserves P_n.

Let Z=P_n-Id/3. Apply exact Bessel saturation argument of dec31-mub-mixed-endpoint-full-exclusion.md §2: decompose each unit H in its actual two orthogonal complex traceless Cartans as h_1+h_2, p_i=||h_i||² sum1. Projection of centered H² onto the pair space equals the sum of the two centered Cartan squares, because all mixed Cartan products have zero projection by MU diagonals. Its squared norm is (p_1²+p_2²)/6>=1/12, using traceless 3x3 fourth moment. Since H²-Id/3=-Z/2, the projection V_X of Z into the actual AB pair space has norm²>=1/3; likewise V_Y into the actual CD quaternionic pair space. These latter spaces are orthogonal in the true quaternionic Hermitian inner product; Z norm²2/3. Thus equality:
  V_X+V_Y=Z, ||V_X||²=||V_Y||²=1/3,
  p_1=p_2=1/2 for both pairs.
As in that argument each V commutes with its own intrinsic structure and their sum Z commutes with both, so each V commutes with both. In particular V_X, V_Y belong to the REAL common commutant: E block real scalar, L block real symmetric, since on L the two axes i and -lambda i+s j do not commute, and the normalized anticommutator separates E from L. In coordinates (E,m,n) write
 V_X=[[r,0,0],[0,d,z],[0,z,1/3]], d=-1/3-r,
 V_Y=[[-1/3-r,0,0],[0,r,-z],[0,-z,1/3]].
The n entry follows from <V_X,Z>=||V_X||²=1/3 and trace0, and similarly Y. Their norms impose r²+d²+2z²=2/9, but no assumption z=0 is made. Q conjugation leaves these REAL block-diagonal matrices unchanged, so the same V forms apply in the Y complex chart.

If z=0, V_X,V_Y diagonal, and the norm/trace constraints yield precisely V first two entries -1/6±1/(2sqrt3), third1/3. The exact mixed-endpoint cubic equality proof §4 then applies unchanged to H supported E-m: decomposition in each pair has norm²1/2, cubic coefficient forces both Cartan summands repeated eigenvalues, hence H is actual scalar difference of one pure A and B projector. Since H has zero n row/column, neither ray has nonzero n amplitude (otherwise equality of third row/col gives same ray). Likewise C,D. Q preserves the plane n⊥ as real L direction m and E block, so all four rays lie in the same quaternionic two-plane n⊥, contradiction. This handles all zero-z cases.

## 2. Nonzero offdiagonal common projection forces a missing imaginary direction

Assume z≠0. For either pair, write h_1,h_2 as above and W_i=h_i²-Id/6. From projection of H² and Bessel equality, its V=-2(W_1+W_2). Let the Jordan product H∘V=(HV+VH)/2. The mixed Cartan products again project to zero (same trace-diagonal MU argument), while inside each Cartan h_i³=(1/4)h_i+k_i Id/3, k_i=Tr h_i³. Hence centered projection of h_i W_i is h_i/12. Therefore
  P_S(H∘V)=−H/6.
In actual coordinates H is i-times skew E-m, V real block-diagonal E with L offdiag z. Direct multiplication gives
 H∘V_X=−H/6+(z/2)H_perp,
where H_perp is the unit i-times skew cross E-n direction (consistent sign). Thus z≠0 ⇒ P_{S_X} H_perp=0. In the Y chart V_Y offdiag has opposite sign, so the same H_perp direction is orthogonal to S_Y. This is stronger than just the kernel-intersection line condition: the other cross imaginary direction is MISSING from the entire pair space.

## 3. Actual row phases and square-moment graph force one L ray per basis

For the X pair the missing H_perp coordinate says Im(v_E conj(v_n))=0 for each actual pure complex packet projector. Apply exact row-phase lemma: choose column phases making E,n rows real; they are orthonormal real rows, so the remaining m row equals a single unit complex phase times a real row. Thus A=D_m(theta)O and B=D_m(psi)P with O,P real orthogonal, irrespective of column zeros. Order coordinates (m,E,n) in the following local calculation.

The Cartan components h_A,h_B of H are diagonalized by these respective actual bases. Hence h_A=D_m(theta)R_A D_m(theta)* and h_B=D_m(psi)R_B D_m(psi)* for real symmetric traceless matrices R_A,R_B. H is pure imaginary cross m-E, with no m-n component. Real cancellation gives that their E,n blockdiagonal parts (and m diagonal) are opposites, and the cross real vectors satisfy cos(theta) w_A+cos(psi) w_B=0.

If both cosines zero, relative row phase difference is multiple pi, so actual relative complex matrix becomes real orthogonal, impossible flat order3. If just one cosine zero, the other cross vector is zero. Since H has only m-E cross, the remaining cross vector lies in E direction. The m-n entry of h_A²+h_B² then is purely imaginary (the only cross square contribution from the zero-cos phase), whereas V=-2(h_A²+h_B²-Id/3) has nonzero real m-n entry z. Contradiction. Thus both cosines nonzero.

Let l=cos(theta)/cos(psi). The cross vectors are opposite in ratio -l, and since their nonzero combined imaginary vector H lies solely along m-E, each lies along m-E. Consequently the exact real forms are
 R_A=[[r,w,0],[w,p,q],[0,q,d]],
 R_B=-[[r,l w,0],[l w,p,q],[0,q,d]], r+p+d=0.
Here rename r,p,d local operator entries; they need not equal V's earlier scalars. The phases act on row/column m only. Compute the actual complex square sum:
 (h_A²+h_B²)_(m,E)=(r+p) w (e^(i theta)+l e^(i psi)),
 (h_A²+h_B²)_(m,n)=w q (e^(i theta)+l e^(i psi)),
 (h_A²+h_B²)_(E,n)=2(p+d)q=-2r q.
V_X=-2(h_A²+h_B²-Id/3) has nonzero m-n entry z, hence w,q and phase sum are all nonzero. It has zero E-m and E-n entries because V belongs common block-diagonal commutant. The first equation forces r+p=0, hence d=0. The last forces r=0 since q≠0, and so p=0. Thus both R_A,R_B are nonzero real symmetric stars with zero diagonal, centered at the actual E coordinate, and both offdiag links nonzero (l≠0). Their zero eigenvectors belong to real plane spanned m,n=L (e.g. R_A kernel vector (q,0,-w) in m,E,n order). Each has eigenvalues 0,±sqrt(w²+q²) distinct, so its zero eigenline is an ACTUAL ray of its corresponding basis O or P. Restoring the single m phase leaves its complex E coordinate zero. Thus both A,B contain a quaternionic ray in L.

Apply identical argument to Y in its own complex chart, with same H, H_perp and nonzero offdiag -z, obtaining actual C,D rays in L. Uniform block rotation Q preserves quaternionic L. Hence all four actual quaternionic rays, one from each basis, lie in common quaternionic dimension2, yielding a dependent triple contradiction.

This excludes z≠0 as well as z=0, all phase signs and cosine-zero cases. Therefore signed-spectrum (1,1) kernel lines must be distinct. No claim that the distinct-line chart is feasible or ruled out. All arguments are purely quaternionic until the actual complex qutrit pair representations; physical common-Kramers quartet implies independence from #1629.

## 4. Exact replay

dec31-mub-signed-spectrum-distinct-kernel-replay.py actual Python/SymPy1.14 stdin EXIT0 verifies symbolic Jordan identity and literal H∘V missing-axis decomposition, exact row-phase square entries and star kernel support. The Bessel/cubic identities were independently audited in the preceding mixed-endpoint proof; no numerical inference.
