# Explicit nonabelian quaternion holonomy separation in the actual common-Kramers triple chart

Author contribution: exact physical orientation energy SOS and Fourier convolution circle obstruction yielding a quantitative uniform nonabelian separation. For every actual common-S MU triple in C6, both component Fourier mass fractions exceed 10^(-9) and a specified intrinsic fundamental holonomy commutator exceeds 5·10^(-6). The stronger final proof is followed by an independently audited conservative geometric fallback, not a separate result count. This excludes actual near-abelian endpoint neighborhoods without imposing a physical clock, not the central noncommuting chart or unrestricted MUB6. It uses [variable-orientation chart](MUB_COMMON_J_VARIABLE_ORIENTATION_CHART.md) and [common complex-subfield maximum-two theorem](MUB_COMMON_COMPLEX_SUBFIELD_MAX_TWO.md).

<a id="generic-v1"></a>

## Part I. Exact SOS and direct Fourier-convolution circle margin

## Statement

For every actual common-square-minus-one-antiunitary MUB triple in C6, in the arbitrary-orientation quaternion frame normalization A=I_3,B=F3,C=D_UF3, both scalar Fourier component fractions satisfy **a,b>10^(-9)**. In the corresponding standard normalized spanning-tree quaternion ray-link gauge, some A-C fundamental holonomy commutator with primitive A-B holonomy ω has quaternion norm >5·10^(-6). These strengthen the separately audited conservative 10^(-30),10^(-16) bounds by an exact positive semidefinite energy decomposition of the canonical complex-frame triple, yielding a uniform physical-gate margin >1/4000. The proof works on the full common-S triple orientation chart, no shared clock assumed. The central noncommuting chart remains open; no arbitrary common-S quartet or unrestricted MUB6 exclusion.

Use the actual quaternion frame orientation gate n_left·(g n_right g*) for normalized unit quaternion link g. The endpoint and gauge-commutator equivalences are as proved in the accompanying independently audited geometric proof: the tree-normalized A-C labels are h_ij=U_iω^(ij)U0*, and abelian holonomy iff all U_i in one pure component type (a=0 or b=0). We retain all actual ray orientations.

## 1. Canonical complex triple: exact orientation energy identity

Consider the abstract quaternion frames A=I_3, B=F3, C=D_{ω^(i²)}F3 in C(I), with arbitrary unit physical orientations. Write each orientation t_fi I+z_fi J (t real, z complex, t²+|z|²=1), where f=A,B,C. Let g_fg,ij be normalized unit quaternion overlap of the two frames, a complex unit. The three matrices of g are given by the character ω^(ij) for AB, ω^(i²+ij) for AC, and I ω^(−(j−i)²) for BC (Gauss sum 1+2ω=I√3). Define physical orientation dot
d_fg,ij=t_fi t_gj+Re(conj(z_fi) (g_fg,ij)^2 z_gj).
Energy E=Σ_{f<g,i,j} d_fg,ij², a sum of 27 squares. Define T_f=Σ_i t_fi², T=Σ_f T_f, Q=Σ_{f,i} t_fi^4. Also x_fi=t_fi z_fi and y_fi=z_fi² as complex 3-vectors.

Let T_A^mat=I, T_B^mat=conj(F3), T_C^mat=D_{ω^(−i²)}conj(F3); use a superscript to distinguish these unitary matrices from the scalar T_f above. The matrix of squared overlap phases g² for AB,AC is respectively √3 T_B^mat,√3 T_C^mat. For BC it is −ω^((j−i)²), exactly √3(−I)(T_B^mat)* T_C^mat by the inverse chirp Gauss sum. The fourth phase powers g^4 have the same pattern using the conjugate three unitary matrices: AB,AC are √3 conj(T_B^mat),√3 conj(T_C^mat); BC is again √3(−I) conj(T_B^mat)* conj(T_C^mat) (the conjugate Gauss sum has opposite I phase, while g^4 lacks the minus). All these identities are checked in the exact replay.

Put X_f=T_f^mat x_f and Y_f=conj(T_f^mat) y_f. With Hermitian form on triples of complex 3-vectors, define the scalar block matrix
M=√3 [[0,1,1],[1,0,−I],[1,I,0]]
acting on the frame index (tensor identity on vector coordinates). Expanding each d² gives t_f²t_g²+|z_f|²|z_g|²/2 plus the two real complex harmonics, 2 Re(conj x_f g² x_g) and (1/2)Re(conj y_f g^4 y_g). Summing therefore gives exactly
E=C+X* M X+(1/4)Y* M Y,
where constant term C=Σ_{f<g}[T_f T_g+(3−T_f)(3−T_g)/2]=27/2−3T+(3/2)Σ_{f<g}T_f T_g.
Also ||X||²=T−Q and ||Y||²=9−2T+Q because the matrices are unitary. Add and subtract 3||X||² and (3/4)||Y||², complete squares, obtaining the **exact identity**
E=(3/4)(T−3)²+(9/4)Σ_{f,i}(t_fi²−T_f/3)²
 + X*(M+3I)X+(1/4)Y*(M+3I)Y.

In the last matrix expressions I denotes the identity operator, not the imaginary scalar. The Hermitian M has distinct eigenvalues −3,0,3. Explicit frame-index eigenvectors of length√3 are
v−=(1,β,conj β), β=−√3/2−I/2;
v0=(1,I,−I);
v+=(1,√3/2−I/2,√3/2+I/2).
Direct multiplication verifies each and Hermitian distinct eigenvalues ensure orthogonality. Therefore M+3Id is positive semidefinite with gap3 off its negative-M eigenspace. The identity is a genuine exact sum of nonnegative forms, not numerical optimization.

## 2. Quantitative incompatibility of the two harmonics by an exact Fourier convolution circle

Assume all 27 actual orientation dots have absolute magnitude ≤ε=1/4000. Then E≤27ε². The nonnegative decomposition implies
|T−3|≤6ε, |t_fi²−T_f/3|<4ε,
||X−ΠX||≤3ε, ||Y−ΠY||≤6ε,
where Π projects onto the negative-M eigenspace. The latter has shape (Z,β Z,conj β Z) for some complex 3-vector Z. In particular
||X_B−β X_A||≤6ε, ||Y_B−β Y_A||≤12ε,
and the corresponding C relations with conj β.

Since ||Y_f||=||y_f|| is the real norm of the three nonnegative values (1−t_fi²), it differs from (3−T_f)/√3 by <√3·4ε<7ε. The Y norm comparisons therefore imply |T_B−T_A|,|T_C−T_A|<26√3 ε<46ε. Combining |T−3|≤6ε gives |T_A−1|<33ε and |T_B−1|,|T_C−1|<79ε. Consequently every |t_fi²−1/3|<4ε+79ε/3<31ε. In particular all x_fi are nonzero.

Let p_fi=x_fi/|x_fi| be unit phases, c=√2/3. The difference | |x_fi|²−c²| = |t_fi²(1−t_fi²)−2/9| is at most |t_fi²−1/3|<31ε, since the other factor lies in [−1,1]. Dividing by |x_fi|+c≥c>9/20 gives ||x_fi|−c|<70ε and hence ||x_f−c p_f||<123ε (√3<7/4). It follows from the above X_B relation that
||conj(F3) p_B−β p_A|| < (6+246)ε/c < 625ε.
Since conj(F3)*=F3 (the Fourier matrix is symmetric), equivalently
||p_B−β F3 p_A||<δ=625ε.

Furthermore y_fi=(1−t_fi²) p_fi² exactly, because squaring the sign of t_fi removes it. Thus ||y_f−(2/3)p_f²||<55ε. The Y_B relation gives
||F3 p_B²−β p_A²|| < (12+110)ε/(2/3)=183ε,
where powers of vectors are componentwise. These are two distinct approximate constraints on the same physical phases induced by the same flux eigenvector.

There is no need to approximately classify p_A as a chirp. For **every** unit-modulus complex length-three vector p the following exact Fourier convolution identity holds:
(F3((F3p)^2))_k=(p_k²+2p_{k+1}p_{k+2})/√3.
Indeed insert the two Fourier sums and sum over the inner frequency: only ordered index pairs i,j with i+j=−k mod3 survive; those are (k,k),(k+1,k+2),(k+2,k+1). Dividing the identity by p_k² shows that each ratio lies on the complex circle with center 1/√3 and radius 2/√3, since p_{k+1}p_{k+2}/p_k² has modulus1.

On the other hand the target phase β^(-1)=−√3/2+I/2 has squared distance to this center
(−√3/2−1/√3)²+(1/2)²=7/3.
Thus for every p and k,
|(F3((F3p)^2))_k−β^(-1)p_k²|≥(√7−2)/√3.
In particular the vector norm ||β² F3((F3p)^2)−β p²|| is at least √7−2>3/5. This lower bound requires only unit entries p, no near-chirp projection.

Apply it to p=p_A. We already have ||p_B−β F3p_A||<625ε. Each p_B entry has modulus1, and each F3p_A entry has modulus≤||F3p_A||=√3<2. Thus the componentwise square difference is bounded in vector norm by 3 times the difference (factor x²−y²=(x−y)(x+y)), giving
||p_B²−β²(F3p_A)^2||<3·625ε.
Using the other approximate harmonic constraint and unitarity of F3,
||β² F3((F3p_A)^2)−β p_A²|| < (3·625+183)ε = 2058/4000 <3/5.
Contradiction. Consequently for every actual unit orientation choice of the exact canonical complex quaternion triple, some normalized physical dot has magnitude >1/4000. This uses the exact energy decomposition and the circle geometry of Fourier convolution, with no approximation of the phase vector in this robust gap argument.

## 3. Stronger component mass and gauge margin

The earlier independently audited quantitative endpoint projection works unchanged with the stronger robust gap. For completeness, the elementary phase projection lemma used here is the following. If a unit length-three complex sequence p has cyclic autocorrelation magnitude ≤e0, with 9e0<1/8, there is an exact cubic chirp q with every |p_i−q_i|≤28e0. Put x_i=p_i conj(p_{i+1}), product1, y=x1/x0,z=x2/x0. Then |1+y+z|≤e0, implying |1+2 Re y|≤3e0. Since |(y−ω)(y−ω²)|=|1+2Re y| and the larger factor has norm≥√3/2>3/4, some σ∈{ω,ω²} has |y−σ|≤4e0. Thus |z−σ^(-1)|≤5e0, |yz−1|≤9e0, and |x0³−1|≤9e0. A nearest cube root κ has distance<1/2 by product factorization, and other root distances>1, so |x0−κ|≤9e0. The x_i are within14e0 of κ(1,σ,σ^(-1)). Reconstruct an exact unit q preserving first phase p0; the two successive phase differences give entrywise distance≤28e0. Its exact zero cyclic autocorrelation is the elementary length-three chirp classification q_i=λ ω^(s i²+b i), s=±1,b∈Z3. All these estimates are valid without numerical root calculation.

Return to the arbitrary common-S quaternion triple. Suppose b≤10^(-9); if instead a is small, reverse C columns and multiply their right quaternion frame gauge by J*=−J, tracking physical orientations; U_i becomes β_i−α_i J, exchanging components. Each |β_i|²≤3b, each α_i nonzero with unit normalization v_i=α_i/|α_i| differing by ≤3b, and the cyclic autocorrelation of v is ≤18b from the exact vanishing correlation of α. The projection lemma gives exact complex chirp v^0 with per-row |v_i−v_i^0|≤28·18b. Consequently unit quaternion row distance
|U_i−v_i^0|≤√(3b)+507b <6·10^(-5)
using √(3·10^(-9))<5.5·10^(-5). Replace abstract C by comparison frame D_{v^0}F3 while retaining its physical orientations and those of A,B. The normalized A-C links change by <6·10^(-5), B-C by <12·10^(-5) (normalized sum factor√3<2); A-B unchanged. Every comparison physical dot is therefore <24·10^(-5)<1/4000 by norm multiplicativity for unit links and unit orientations. The comparison is an exact complex qutrit frame triple, equivalent to the canonical one by scalar, modulation, column permutation and, if needed, quaternion axis conjugation, with orientations transported. This contradicts the robust circle-gap margin. Thus **a,b>10^(-9)** for every common-S actual triple in this arbitrary-orientation chart and every permissible normalization/rebase.

In the standard spanning tree gauge of the accompanying independent theorem, suppose every commutator of h_ij=U_iω^(ij)U0* with primitive ω has norm≤T0=5·10^(-6). As before |β(h)|≤T0, h10* h11=U0 ω U0* gives |α0β0|≤2T0; the selected minority component of U0 is ≤4T0, and U_i=h_i0 U0 gives the same minority ≤5T0 in each row. This follows from the actual unit quaternion component multiplication and |qω−ω q|=√3 |β(q)|, and |β(U0 ω U0*)|=√3 |α0β0|. Its Fourier component mass fraction is the mean squared minority row magnitude, ≤25T0²=6.25·10^(-10)<10^(-9), contradiction. Therefore some actual A-C fundamental holonomy commutator with the primitive A-B holonomy ω has norm strictly >5·10^(-6). This norm is invariant under their simultaneous root conjugation; the ω here is an abstract frame holonomy, not a presumed physical clock.

## 4. Independent exact evidence to audit

Companion replay retains the independently audited earlier geometric and chirp-projection SOS fallback controls, adds exact final rational margins, actual Q(sqrt3) matrices for common flux and all three explicit Hermitian eigenvectors,256 exact rational physical orientation energy SOS equalities, and512 exact arbitrary unit-phase Fourier convolution/circle identities. Author exact EXIT0. Independent nonauthor mathematical proof and full exact replay PASS. The earlier independently audited geometric proof established a,b>10^(-30) and commutator>10^(-16); the first SOS proof established a,b>10^(-14) and commutator>10^(-8). The final direct convolution circle bound subsumes both without approximate phase projection in the energy argument. No claim of central noncommuting branch exclusion or unrestricted MUB6.

## Part II. Independent conservative geometric fallback (subsumed by Part I)

## Statement and scope

For any actual complex MU triple in C6 with a common basiswise square-minus-one antiunitary S, use the fully reviewed quaternion frame orientation chart: A=I_3, B=F3, C=D_U F3 (all actual physical pair orientations retained), U_i=α_i+β_i J unit quaternions, with constant squared Fourier component masses 3a and 3b, a+b=1. Then
**a>10^(-30) and b>10^(-30)**.
This is a uniform explicit analytic separation from both abelian quaternion-frame endpoints, applying to the full arbitrary-orientation common-S triple chart, whether or not any physical clock exists. It holds after every valid such three-frame normalization/rebase. A gauge-invariant consequence is an explicit noncommuting fundamental holonomy margin in the standard normalized tree gauge: some A-C fundamental link has commutator norm with the primitive A-B holonomy ω strictly greater than 10^(-16).

The theorem does not exclude the remaining central noncommuting chart, or assert every actual MUB triple/quartet shares S. This strengthens the earlier exact max-two simultaneous-complex-subfield chart (#1485) by an explicit positive quantitative margin, not just a compactness argument. It is a mathematical source theorem with exact finite replay of identities and rational constants, not formal Lean verification.

## 1. Intrinsic endpoints and frame coordinates

Let ω=exp(2πI/3), and use the common-S quaternion frame representation described above. The three actual pair orientations of each basis are nonzero imaginary quaternion vectors; take unit representatives. For any normalized quaternion link g (√3 times the abstract frame overlap, so |g|=1), the physical gate is n_left · (g n_right g*)=0. Quaternion MU already gives the desired squared norm 1/3. In the Fourier split the complex scalar arrays α,β have vanishing cyclic autocorrelations and sums of squared row magnitudes 3a,3b respectively, derived from each constant squared Fourier mass, not from assuming equal physical component masses in this arbitrary orientation chart.

The intrinsic abelian locus here is exactly a=0 or b=0. To see it, choose the spanning tree of normalized quaternion ray overlaps connecting A0 to every B,C vertex, and B0 to A1,A2. Gauging tree links to1 requires the C column representatives to be phased by U0*; A and B gauges are1. The remaining A-B links contain primitive ω; A-C links are h_ij=U_i ω^(ij) U0*, i=1,2. If all fundamental links commute, every link lies in C(I). In particular h_10,h_11 lie there; their product h_10* h_11=U0 ω U0* is complex, so U0 I U0*=±I. It follows U0 is complex or purely J-component, respectively, and h_i0=U_i U0* complex forces all U_i to be of the same pure component type. Then the other scalar profile has mass zero. Conversely if all U_i are complex, all three frames lie in the common complex subfield. If all U_i are pure β_i J, permute C's columns j→−j and right-gauge by J* (retaining physical directions), giving the complex frame D_β F3. Thus both endpoints are exactly the simultaneous-complex-subfield chart.

## 2. Robust physical obstruction for the exact complex frame triple

We first prove an explicit uniform margin for the canonical complex quaternion frames A=I_3, B=F3, C=D_{ω^(i²)} F3: regardless of nine unit physical orientations, some normalized Bloch gate has absolute value >ε=10^(-13). The proof also applies to equivalent abstract frames by transported actual orientations. This is a robust form of the earlier maximum-two abelian theorem.

Write each unit imaginary orientation as t I+z J, where t is real, z is complex and t²+|z|²=1. Assume every normalized gate has absolute value ≤ε. All normalized g of these exact complex frames lie in C(I), so conjugation preserves the axial direction and rotates the transverse plane by its square phase. Let η=1/10 and τ=1/100.

### 2a. Near-axis A orientation is impossible

If some A orientation has |z_i|≤η, its axial magnitude is ≥√(1−η²)>99/100. The A-B and A-C gates imply every axial magnitude in B and C is at most (ε+η)/(99/100)<1/8. Consequently their transverse magnitudes are at least √(63/64).

Normalize the nonzero transverse parts of B,C to unit phases z_p,w_j. Their complex normalized quaternion relative links g_pj form an unnormalized complex Hadamard of order3. The B-C physical gate implies |Re(conj z_p g_pj² w_j)|≤(ε+1/64)/(63/64)<1/50. For any unit phase with real part at most 1/50 in magnitude, its distance from one of ±I is <2/50: use |1−|Im||≤|Re|. Thus every unit phase ratio cross product of these four terms in a proper 2×2 minor is within 4·2/50=4/25 of a real sign, by telescoping unit-phase products (including inverses/conjugates). Orientation phases cancel in that ratio, leaving the square of the relative Hadamard cross ratio. Every proper 2×2 minor of a complex order-three Hadamard has cross ratio ω or ω² up to row-column phases/permutations (elementary order-three dephase); its square has imaginary magnitude √3/2>3/4. Contradiction.

### 2b. Wholly near-transverse A is impossible

Suppose instead every A axial magnitude is ≤τ. Each transverse magnitude is ≥√(1−τ²). For each other frame L=B,C, choose rows i=0,1. Across its three columns j, the rotations of their relative transverse direction ratio differ by powers of ω. For any unit phase p, Σ_{j∈Z3} Im(pω^j)^2=3/2, hence at least two of the three absolute imaginary parts are ≥1/2 (if two were <1/2, their squares plus the last square≤1 would total <3/2). Thus in at least two columns of L the two rotated A transverse vectors span the plane with determinant magnitude ≥(1−τ²)/2>49/100.

For such a column the two dot constraints on L's unknown transverse coordinate have absolute residual ≤ε+τ, since its axial magnitude≤1. The two-vector inverse bound (dual vectors given by ninety-degree rotations divided by determinant) gives its transverse norm ≤2(ε+τ)/(49/100)<1/16. In particular B and C each possess a near-axis orientation with transverse norm <1/16. Their relative link is complex, preserving axial direction, so the absolute dot of these two orientations is greater than (1−1/256)−1/256=127/128, contrary to ε.

### 2c. Remaining case: quantitative harmonic kernel

There is now no A orientation with |z_i|≤η, and at least one axial magnitude exceeds τ. Let
T0=t0 conj(z1)z2, T1=t1 conj(z2)z0, T2=t2 conj(z0)z1.
At least one |T_i| exceeds θ=τ η²=10^(-4).

For each L=B,C and each column j, the three rotated A unit directions used in the physical gate have dot at most ε with the actual unit orientation of that column. Their determinant magnitude is ≤3ε: choose a real orthonormal coordinate frame with this column direction as first axis, expand determinant along the three small projections, and bound each two-dimensional minor by 1 (the rows are unit). The exact cubic determinant compression says these three determinants are Im(ω^j L_s), with L0=T0+T1+T2 for B and L1=T0+ω²T1+ω T2 for C. Hence |Im L_s|≤3ε and |Im(ω L_s)|≤3ε give |Re L_s|≤6ε (√3/2>3/4); therefore |L_s|≤9ε, s=0,1.

Complete the two rows to the invertible 3×3 cubic DFT. With λ=(T0+ωT1+ω²T2)/3, each T_i differs from λρ_i by at most 6ε, where ρ=(1,ω²,ω). Consequently all |T_i|>θ−12ε>θ/2, and |λ|>θ/2. All t_i are nonzero; choose signs of the physical A orientations (exchanging paired rays) to make all t_i positive. This multiplies every T_i and L_s by the same product of signs and leaves every magnitude estimate valid.

Scale A_i by 1/|z_i|, writing s_i=t_i/|z_i|>0, transverse phases z'_i=z_i/|z_i|, |z'_i|=1. The scaled T_i are the old T_i divided by P=∏|z_i|>η³. Thus they differ from λ'ρ_i by ≤δ=6ε/η³, λ'=λ/P. Set t=|λ'|>θ/2, κ=λ'/t unit, and p_i=conj(z'_{i+1}) z'_{i+2} (cyclic). Then |s_i−t|≤δ; every s_i>θ/2; and |p_i−κρ_i|≤2δ/s_i<e=4δ/θ. Since ∏p_i=∏ρ_i=1, telescoping unit products yields |κ³−1|≤3e<1/8. Let κ0 be a nearest cubic root. Factoring κ³−1 shows its nearest distance is <1/2 (else the product≥1/8). The other two root distances are >√3−1/2>1, so |κ−κ0|≤3e. Therefore |p_i−κ0ρ_i|≤4e.

A common transverse rotation about I commutes with all complex frame links and sets z'_0=1. Then z'_1=p_2, z'_2=p_0 z'_1, so the three phases differ from κ0^i ω^(i²) by at most 8e. A simultaneous shift of B and C column labels removes the linear factor κ0^i, just as in the exact no-go. Thus each homogeneous actual A vector is within δ+8e of its canonical vector (t,ω^(i²)), using the equivalent shifted labels. Also t≤s_i+δ<1/η+δ<11.

### 2d. Approximate mixed normals force a positive closure

For each B or C column choose two distinct canonical A transverse directions in its three rotated canonical vectors. They are two distinct cubic roots, and the canonical homogeneous directions have common axial t. Both vector lengths are <12. Their spatial cross-product magnitude is at least the magnitude of its axial component √3/2>3/4. The actual unit B or C orientation has dot magnitude at most
ξ=ε/η+δ+8e<1/4000
with each of those two canonical vectors: the actual physical A gate after homogeneous scaling has residual at most ε/η, and replacing the scaled A vector by its canonical estimate adds at most δ+8e. If v,w are the two canonical vectors and n is the actual unit orientation, the norm of n's projection onto span(v,w) is ≤(|v|+|w|)ξ/|v×w|<32ξ, using the dual vectors w×(v×w)/|v×w|² and (v×w)×v/|v×w|². Thus n is within 64ξ of one sign of the canonical **unit** perpendicular direction, since if projection length d<1, 1−√(1−d²)≤d.

In the exact homogeneous mixed pattern the canonical B and C normals are (1,2t ω^(2−p²)) and (1,2t ω^(1+s²)), respectively, with the shifted column indexing. This follows because the two presented transverse roots have missing root ω^(2−p²) or ω^(1+s²), and their dot with twice the corresponding missing root is −1. The normalized relative quaternion overlap is g_ps=I ω^(−(s−p)²). Its squared phase is −ω^((s−p)²). Hence the canonical normalized physical dot between these unit normals is
(1+2t²)/(1+4t²) ≥1/2,
as the exponent −1+2(p+s)² is always 1 or2 mod3 and has real part −1/2. This is the exact mixed-kernel closure formula already independently checked. Reinstating the signs of normals cannot change absolute value. Perturbing two unit directions by ≤64ξ each changes any normalized dot by ≤128ξ<1/2−ε. Contradiction. This completes the uniform ε margin.

The constants are deliberately conservative and all rational threshold inequalities above are checked exactly by the companion replay.

## 3. Quantitative projection from a nearly abelian quaternion triple

Return to an arbitrary actual common-S triple with U components and masses a,b. It suffices to exclude b≤10^(-30). If instead a is small, permute C column indices j→−j and gauge its quaternion columns by J*=−J, retaining actual physical orientations. The C abstract frame becomes D_{U_i(-J)}F3 with U_i(-J)=β_i−α_i J, exchanging the two Fourier mass fractions, so the same exclusion applies.

Assume b≤10^(-30). Each |β_i|²≤3b, each α_i is nonzero, and v_i=α_i/|α_i| is unit with |v_i−α_i|≤3b by 1−|α_i|≤1−|α_i|². α has exact cyclic autocorrelation zero. Thus x_i=v_i conj(v_{i+1}) are unit, ∏x_i=1, and |Σ x_i|≤18b=e0 (each term is within 6b of the exact α product).

Let y=x1/x0, z=x2/x0; then |1+y+z|≤e0. Since |z|=1, ||1+y|−1|≤e0, giving |1+2Re y|≤3e0. Factoring y²+y+1 yields |y−ω||y−ω²|≤3e0. The greater of these two distances is ≥√3/2>3/4, so one cubic root σ∈{ω,ω²} has |y−σ|≤4e0. Then |z−σ^{-1}|≤5e0, and |yz−1|≤9e0. Product x0³ yz=1 implies |x0³−1|≤9e0<1/8. The same cube-root factor bound from section 2c gives a cubic root κ with |x0−κ|≤9e0. Therefore x_i differ by ≤14e0 from the exact permutation κ(1,σ,σ^{-1}) whose product1. Retain v0 and reconstruct an exact unit triple v^0 with these adjacent ratios. Its cyclic autocorrelation vanishes, so it is a cubic chirp up to global phase and linear modulation, by elementary order-three complex classification. Each |v_i−v_i^0|≤28e0 by two telescoping products.

Consequently each actual quaternion row U_i differs from the corresponding purely complex v_i^0 by at most
|β_i|+|α_i−v_i|+|v_i−v_i^0| ≤√(3b)+507b <3·10^(-15)
(using √(3b)<2·10^(-15)). Replace the quaternion frame C by D_{v^0} F3 while keeping its physical orientations and the A,B ones. This is a comparison frame, not a claim that physical rays are unchanged. The replacement gives an exact complex qutrit frame triple equivalent to the canonical one of section 2, via complex scalar/modulation/right gauges and column relabel, and if necessary simultaneous conjugation sending I to −I. Orientations are transported tracking the gauges.

The normalized A-C quaternion overlap g differs by <3·10^(-15) from the comparison link. For B-C, the normalized overlap is (1/√3)Σ_i ω^(−ip) U_i ω^(ij), so its difference is <6·10^(-15) by the triangle inequality. All links before and after are unit (quaternion MU), and A-B is unchanged. For any unit direction n, quaternion norm multiplicativity gives
|g n g*−g' n g'^*|≤2|g−g'|.
Hence every comparison physical dot has magnitude <12·10^(-15)<ε, since every original actual physical gate was zero. This contradicts the robust canonical complex triple margin. Thus both masses exceed10^(-30).

## 4. Explicit intrinsic quaternion holonomy margin

Use the standard tree-normalization of section 1 and its primitive A-B holonomy ω. Suppose all commutators h_ij ω−ω h_ij, i=1,2 and j=0,1,2, have norm ≤T=10^(-16). For any q=α+βJ, |qω−ωq|=√3|β|, so |β(h_ij)|≤T. The unit product h_10* h_11=U0 ω U0* has transverse component magnitude ≤2T by the quaternion component multiplication formula. But |β(U0 ω U0*)|=√3 |α0β0|, since the transverse part of U0 I U0* is −2I α0β0. Thus |α0β0|≤2T. At least one |α0|,|β0| is ≥1/2 by unit row norm; the other is ≤4T. For i=1,2, U_i=h_i0 U0, where the first factor's β magnitude≤T. The same selected minority component of U_i is bounded by 5T using the two-term multiplication formula and all component magnitudes≤1 (whether selected component is α or β). For i=0 the bound is already4T.

The selected minority component Fourier mass fraction is the average of its three squared row magnitudes, hence ≤25T²<10^(-30), contradicting section 3. Therefore some fundamental triangle/tree link h_ij has commutator norm with ω >10^(-16). All root gauge changes conjugate these labels together, preserving the norm; no assumption of a physical cubic clock is made (ω here is an abstract A-B quaternion holonomy).

## 5. Exact controls and scope

Companion pure rational/Q(sqrt3) replay checks every numerical-looking threshold inequality in the proof (all exact rational constants), 512 cubic sine-square identities, 135 exact canonical mixed A-edge/closure gate controls and uniform closure bound,512 quaternion commutator and conjugation norm identities. Author EXIT0 with no floating point. Analytic inequalities cover every unit phase/vector and every mass fraction, not merely sampled panels. Independent nonauthor mathematical proof and complete exact replay PASS. The theorem excludes the full near-abelian neighborhood of both endpoints and gives explicit noncommuting holonomy separation, but no exclusion for central a,b and no unrestricted MUB6 claim.

## 追加锚（本行以下为增补区）
