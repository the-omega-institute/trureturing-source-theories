# Complete singular opposite-pair fiber: common kernels are exactly nine Hesse rays and a two-dimensional fiber is entirely admissible or empty

Dec31 cycle. Extends the exact opposite quaternionic pair reconstruction in rank-three image case U=T(S_X). The singular fourth-square matrix B has eigenvalues (1/2,1/2,0) if it passes the necessary moments. Candidate fourth operators form the real-unit sphere of W_r, the linear traceless Hermitian operators supported on its kernel ray's orthogonal plane r-perp and orthogonal to U. Earlier reconstruction proved any actual extension implies dim W_r≤2. This note proves: if dim W_r=2 and ONE candidate gives an actual complex two-Cartan completion U+RQ, EVERY candidate does. Consequently a single Hodge commutator test decides the entire singular projective fiber. This is an actual exact reconstruction/decision at fixed first pair and foreign structure, not a full no-go for all signed rank33 parameters; the possible continuous fiber is not asserted to give all-independent quaternionic or complex C6 quartets. It also classifies all common zero eigenrays between complementary complex qutrit MU two-Cartan spaces.

## 1. Normalize the two complementary pair spaces

Let S be the centered Cartan sum of any actual complex qutrit MU pair. Fourier equivalence permits a complex unitary normalization so S is the sum of the real traceless diagonal matrices and the Hermitian traceless circulant matrices, written
 Q=diag(d0,d1,d2)+circ(C),
 where d0+d1+d2=0 and all three oriented cyclic entries Q_01,Q_12,Q_20 equal a single complex C; opposite entries are conjugates. Its orthocomplement S^perp in Herm_0(C³) is exactly the Hermitian matrices of zero diagonal whose three oriented cyclic entries h0,h1,h2 sum to zero (because orthogonal to both real and imaginary circulant directions). It is itself an actual two-Cartan sum of the other two standard complex qutrit MUB bases.

Suppose nonzero Q∈S and nonzero H∈S^perp have common zero eigenray r. We show that in the normalization above r must be one of the nine rays with one coordinate zero and other two equal magnitudes and phase ratio ζ satisfying ζ³=−1. Conversely every such ray admits exactly one projective line of nonzero singular operators in each S and S^perp killing it.

## 2. Full-support common zero eigenray impossible

Suppose r=(a e^{iθ0}, b e^{iθ1}, c e^{iθ2}) with a,b,c>0. Dephase it by diagonal phases so its coordinate vector is real (a,b,c). Put u=e^{i(θ0−θ1)}, v=e^{i(θ1−θ2)}, w=e^{i(θ2−θ0)}. In the dephased chart the zero-diagonal real part of H kills (a,b,c). Its three independent real offdiag variables satisfy a homogeneous 3x3 linear system of determinant 2abc up to sign, nonzero. Thus real part vanishes. Its imaginary skew part is a nonzero real skew matrix with axial vector (a,b,c) because it kills that vector, so undoing phases yields H's cyclic entries iκ c u, iκ a v, iκ b w, with real κ≠0 (overall orientation sign absorbed in κ). The complement zero-sum condition is
 c u+a v+b w=0.                                         (1)
In the same dephased chart imaginary parts of Q r=0 give equality of the imaginary cyclic flow terms
 ab Im(C bar u)=bc Im(C bar v)=ca Im(C bar w).
Equivalently Im(C bar u)/c=Im(C bar v)/a=Im(C bar w)/b is a common real k. Taking imaginary part of C times conjugate of (1) gives k(a²+b²+c²)=0, so k=0. If C=0, Q would be real diagonal killing a full-support vector, hence zero, contradiction. Thus u,v,w all point along one real axis in complex plane, i.e. each equals the same unit phase times a sign. By (1), all weights positive, one of a,b,c equals the sum of the other two. Let the common real number C times the conjugate common unit phase be nonzero L0. Then the real equations Qr=0 determine d0,d1,d2. Their sum divided by −L0 is the signed sum
 σ_u(a/b+b/a)+σ_v(b/c+c/b)+σ_w(c/a+a/c).
For instance if c=a+b, signs may be chosen σ_u=−1,σ_v=σ_w=1; the expression is
 −(a/b+b/a)+(b/c+c/b)+(c/a+a/c)=3,
since c=a+b. For other largest weight simply cyclically relabel; overall sign flips result to −3. Thus trace Q cannot vanish, contradiction. This is a purely algebraic full-support no-go, regardless of any actual quaternionic chart.

## 3. Exactly the nine zero-support rays and one-dimensional supported intersections

If r has only one nonzero coordinate, H r=0 makes its incident offdiag entries zero, and the remaining cyclic entry zero by the complement sum. Thus H=0, impossible.

If exactly two nonzero, choose zero coordinate first by cyclic permutation; write r=(0,y,z) with y,z≠0. H r=0 implies h1=0 and h2=−h0 from sum zero, with h0 y−bar h0 z=0. Nonzero H entails h0≠0, so |y|=|z| and write ζ=z/y unit. This equation also makes h0/bar h0=ζ, fixing H up to nonzero real factor. Similarly Q r=0 gives C+bar C ζ=0, and d1=−Cζ,d2=−bar C/ζ real. C cannot vanish, else Q all zero by trace. Hence C/bar C=−ζ from first, and Cζ real forces C/bar C=ζ^(−2). Combining gives ζ³=−1. Conversely if this holds, take C=bar ζ (times any nonzero real scalar), d1=d2=−1,d0=2 with same scaling. Then Cζ=1 and C+bar C ζ=bar ζ+ζ²=0, verifying Qr=0. And choose any nonzero h0 with h0/bar h0=ζ, h1=0,h2=−h0, giving Hr=0. Solutions in each pair space are exactly a real line by the phase and trace equations. Thus there are exactly 3 choices of zero slot times 3 cube roots of -1, the nine standard Hesse SIC rays, and no others. The labels “Hesse SIC” identify this explicit known ray configuration, not a claim of novelty for the configuration. The common-kernel classification concerns the two-Cartan operator spaces.

All nine rays are equivalent under unitary cyclic coordinate shifts and diagonal phase ramps diag(1,omega,omega²), omega³=1, which preserve both actual pair spaces (circulant cyclic coefficients are changed by one common cube-root phase). So it suffices to examine r=(0,1,−1)/sqrt2 for the next step.

## 4. Literal rotation preserving the fixed three-space

In the reference chart r=(0,1,−1)/sqrt2, let the actual normalized singular directions in S,S^perp be respectively
 q = [[−1,1/2,1/2],[1/2,1/2,1/2],[1/2,1/2,1/2]] / sqrt3,
 h = (i/2)[[0,1,1],[-1,0,0],[-1,0,0]].
They are unit Frobenius, traceless, supported on r-perp, mutually orthogonal. They are two Pauli unit directions on that two-dimensional complex support. Set R=i[q,h]/sqrt2, a third real-Hermitian unit direction on same support. Then real-linear ad_{iR}(X)=i[R,X] rotates span(q,h) infinitesimally; in fact i[R,q]=sqrt2 h and i[R,h]=−sqrt2 q (up to the overall rotation convention). This follows from two-dimensional traceless Hermitian unit anticommuting basis products or exact multiplication below. Therefore conjugation by exp(iθR) traverses every unit projective line of span(q,h).

Let U_0=S∩q^perp, the three-dimensional hyperplane orthogonal to q in S. Direct exact commutator calculation shows ad_{iR}(U_0)⊂U_0. Specifically take orthonormal Cartan generators
 D1=diag(1,−1,0)/sqrt2, D2=diag(1,1,−2)/sqrt6, C1=cyc(1,1,1)/sqrt6,C2=cyc(i,i,i)/sqrt6,
 where cyc denotes the Hermitian zero-diagonal matrix with those three oriented cyclic entries. For every A among these four, A'=A−tr(Aq)q belongs to U_0, and they span U_0. The actual commutator i[R,A'] has zero trace pairing with q and with all four complementary generators
 cyc(1,−1,0)/2, cyc(1,1,−2)/sqrt12, cyc(i,−i,0)/2, cyc(i,i,−2i)/sqrt12.
This is checked exactly by the companion symbolic replay using the displayed matrices. Therefore its projection onto U_0^perp vanishes, proving invariance. Exponentiating the finite-dimensional real linear derivation yields Ad exp(iθR)(U_0)=U_0. Consequently
 Ad exp(iθR)(S)= U_0 ⊕ R Ad exp(iθR)(q)
is an actual two-Cartan pair for all θ. By the previous cyclic and diagonal symmetry, this entire rotation statement holds for each of the other eight common kernel rays after undoing normalization. Notice this gives continuous families of actual complex pair *spaces* sharing fixed 3D operator subspace; uniqueness cannot be assumed at singular square root.

## 5. Apply to complete the singular candidate decision

In actual reconstruction, suppose dim W_r=2 and one candidate q gives actual completion S=U⊕Rq. Choose unit h in W_r orthogonal to q. It belongs to S^perp (orthogonal to U and q), and both q,h have zero eigenray r, by definition of W_r. Fourier normalize the actual S and apply common-kernel classification: r is one of the nine, q and h precisely their one-dimensional supported directions up to sign. Thus W_r=span(q,h) is the exact Pauli plane just considered, and U=S∩q^perp is the fixed invariant hyperplane. Every other unit Q in W_r is realized as rotated q, so U⊕RQ is an actual pair space for every Q; its orthocomplement is also a complex pair space, as before. Hence each candidate gives an actual opposite quaternionic MU pair (using literal cross pairing U fixed), without an assertion of all-independent or complex C6 simultaneous lift.

Conversely if one tested candidate does NOT give an actual pair space, no other candidate in W_r can do so (otherwise the preceding implication makes every one valid). Therefore the singular case with dim W_r=2 requires exactly one test of arbitrary unit candidate using the intrinsic commutator/Hodge criterion, and its solution set is either empty or the entire real projective line. Together with the prior dim W_r=0,1,3 handling, this gives complete exact finite decision of existence and classification of pair-space fibers, including singularities: dim0 or dim3 invalid; dim1 unique or invalid; dim2 continuum or invalid. For dim3, the preceding common-kernel classification also directly excludes any actual candidate since it would contain a two-dimensional supported singular intersection in the orthogonal pair contrary to the exactly-one-line statement just proved.

All parts are statements at fixed first actual pair and proposed foreign intrinsic structure. They do not settle whether any surviving rank33 parameter configuration satisfies these finite tests or the stronger all-independent and complex C6 lift requirements.
