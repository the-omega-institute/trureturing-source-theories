# Common complex-subfield quaternion frame obstruction: maximum two actual mutual-unbiased bases

Author contribution: full physical ray-orientation exclusion on the simultaneous-complex-subfield quaternion frame chart, and intrinsic gauge-holonomy characterization of the excluded chart. Actual common-J triples in this chart are impossible, independently of physical clock. This is a source-level analytic theorem with exact finite algebraic replay, not Lean verification and not a proof of unrestricted MUB6 or all common-J triples. It strengthens the broader variable-orientation characterization in [MUB Common J Variable Orientation Chart](MUB_COMMON_J_VARIABLE_ORIENTATION_CHART.md).

<a id="generic-v1"></a>

## Stronger theorem and scope

Suppose three actual mutually unbiased orthonormal bases in C6 have a common basiswise antiunitary S²=−I. Group their actual rays into its three Kramers pairs and view the resulting quaternionic basis frames in H³. Suppose, in addition, that these **three abstract quaternionic frames can simultaneously be represented over one embedded complex subfield of H** after a common quaternionic unitary and independent quaternionic column-frame gauges, with the actual ray orientations retained. Then no such three actual complex MU bases exist.

Hence at most two actual MU bases can occur in this entire simultaneous-complex-subfield chart, with arbitrary physical orientations and without any physical clock hypothesis. This is stronger than its immediate quartet no-go. It neither asserts that arbitrary quaternionic MUB frames share a complex subfield, nor that every hypothetical complex quartet admits a common S. The ordinary complex qutrit MUB classification is known (Brierley, Weigert, Bengtsson, https://arxiv.org/abs/0907.4097); the physical orientation obstruction proved here is the substantive result, not a new abstract complex qutrit MUB classification or unrestricted MUB6.

## 1. Exact complex qutrit frame normalization

Choose the common embedded complex subfield as C(I) by unit quaternion conjugation, with all actual physical orientation vectors transported. Quaternion MU is then ordinary complex qutrit MU: every relative overlap has squared modulus 1/3. A common complex unitary sends one frame to A=I_3. Every complex Hadamard of order3 has dephased form [[1,1,1],[1,a,conj a],[1,conj a,a]] with a=ω or ω² and ω=exp(2πI/3): the unit-magnitude row entries with sum −1 force Re a=−1/2 and column sum forces the third row. Use complex row phases common to all frames and per-frame column phase/permutation choices to represent B=F3 and C=D_q F3, with q unit complex entries and q0=1. These are abstract frame gauges, not permission to mix original complex rays: their physical orientation variables remain stored.

Quaternion MU B-C implies the complex Fourier mass profile of q is constant3, equivalently q0 conj q1+q1 conj q2+q2 conj q0=0. The three summands are unit complex numbers summing zero, thus c times the three distinct cubic roots, and their product1 gives c³=1. They are exactly a permutation of {1,ω,ω²}. By q0=1, q1,q2 are cubic roots; all six possibilities are q_i=ω^(s i²+b i), s=±1,b∈Z3. Modulation b just permutes Fourier columns. Simultaneous quaternion conjugation by J sends I to −I, interchanging ω and ω², and F3 conjugation permutes its columns. It allows s=+1 without loss, transferring physical orientation vectors and preserving physical dot equations. Thus the three abstract frames may be represented as A=I_3,B=F3,C=D_{ω^(i²)}F3.

## 2. Literal physical gates and determinant equations

Every pair's actual physical rays are determined by its nonzero imaginary quaternion orientation n, up to sign and positive normalization (choose r with n/|n|=rIr*, and take the two actual columns from Q(h r)). An overlap u between abstract quaternion frames yields actual physical MU precisely when its quaternion squared modulus is 1/3 and n_left · (u n_right u*)=0. This is the previously proved variable-orientation equivalence; it uses actual complex overlap components, and nonunit representatives are allowed since the vanishing condition is homogeneous. For u∈C(I), conjugation by u preserves the axial I-direction and the transverse J,K plane.

For A's three orientations write a_i=t_i I+z_i J with complex z_i∈C(I). Define T0=t0 conj(z1)z2, T1=t1 conj(z2)z0, T2=t2 conj(z0)z1. The necessary and sufficient A-edge determinant condition for other frame D_q F3 is the complex harmonic equation L(q)=0, where T_i are computed after rotating z_i by conj(q_i)^2. This follows from the exact physical A-edge requirement that the other direction be orthogonal to each ω^(−ij)q_i* a_i q_iω^(ij); the determinants of these three directions are Im(ω^j L(q)), and all must vanish. Here q_i=1 for B and q_i=ω^(i²) for C, so the two equations are
T0+T1+T2=0,  T0+ω²T1+ωT2=0.
The complex kernel is the line T=λ(1,ω²,ω), including λ=0.

## 3. The zero-kernel case already prohibits a triple

If λ=0, all T_i vanish. If none of z_i is zero then all t_i=0, so A is wholly transverse. Otherwise A has at least one axial orientation (in fact at least two, because a single zero z_i would make the corresponding T_i nonzero).

- If A has an axial orientation, every orientation in B and C must be transverse by its nonzero complex overlap with this A pair. Their relative quaternion overlap matrix U is a complex order-three Hadamard. For transverse directions z_i,w_j the gate says Z_ij=conj(z_i) U_ij² w_j is purely imaginary and nonzero. Thus any 2×2 cross ratio Z_ij Z_kl/(Z_il Z_kj) is real. Cancelling orientation factors yields (U_ij U_kl/(U_il U_kj))² real. But every order-three complex Hadamard is equivalent to F3 by row and column phases/permutations, and every such proper 2×2 Fourier cross ratio is ω or ω², with nonreal square. Contradiction.
- If A wholly transverse, for each frame L=B,C and column j, its orientation is perpendicular to three nonzero transverse vectors ω^(−ij) q_i* a_i q_i ω^(ij). Their rank is1 or2. If rank1 at distinct j,j', the ratio of row0 to row1 transverse directions would be real at both, whereas the ratios differ by a nonreal cubic factor. Thus at least two columns in each of B,C have rank2 and their required orientations are axial. Choose one such column from each; their nonzero complex overlap preserves the I-axis, making their dot nonzero. Contradiction.

## 4. The nonzero-kernel case also prohibits a triple

If λ≠0, all t_i and z_i are nonzero. Choose signs (exchanging physical ray pair) so every t_i>0, and scale each orientation by 1/|z_i|. The normalized transverse magnitudes are1. The equal absolute values of T_i then give t_i=t>0. Write λ/t=κ; telescoping the product of the three unit phase ratios in T gives κ³=1. Hence
z2/z1=κ, z0/z2=κ ω², z1/z0=κ ω.
A common rotation about I commutes with all complex frame overlaps and lets z0=1; the other two phases follow. With κ=ω^m this is z_i=ω^(i²+m i). The common addition m i in the phase exponent shifts both B and C column indices by m in all A-edge equations. Their relative overlap depends only on s−p, hence the same shift preserves all closure gates. Thus one may take m=0, yielding A_i=(t,ω^(i²)) in axial/transverse notation.

For B column j, the three rotated A directions are (t,ω^(i²+ij)); for C the transverse exponents are 2i²+ij. In each case the transverse values consist of two distinct cubic roots, one repeated. Therefore the vectors span rank2. The missing third roots are
m_Bj=ω^(2−j²), m_Cj=ω^(1+j²),
as direct three-index evaluation shows. The unique perpendicular line has representative (1,2t m) for the respective missing root m: for either present root z, Re(conj(m) z)=−1/2, and the dot is t+2t(−1/2)=0. Thus, up to nonzero real scale, the actual B,C orientations must be
b_p=(1,2t ω^(2−p²)), c_s=(1,2t ω^(1+s²)).
There is no remaining orientation freedom.

The relative B-C quaternion overlap is complex,
u_ps=(1/3) Σ_i ω^(i²+i(s−p))=(I√3/3)ω^(−(s−p)²).
Completing the square mod3 proves the expression, with Gauss sum 1+2ω=I√3. Hence |u_ps|²=1/3 and u_ps²=−ω^((s−p)²)/3. On transverse coordinates, u n u* multiplies by u²; on axial it multiplies by |u|². The physical orientation gate's dot, using the above allowed scaled representatives, is exactly
b_p · (u_ps c_s u_ps*) =
1/3 − (4t²/3) Re(ω^(−(2−p²)+(s−p)²+1+s²))
= 1/3 − (4t²/3) Re(ω^(−1+2(p+s)²))
= (1+2t²)/3 >0.
In the final step (p+s)² mod3 is 0 or1, so the exponent is 2 or1 and its real part −1/2. Every one of the nine required physical mutual-unbiasedness gates fails. Scaling the orientations or choosing their negative cannot create a zero dot. Contradiction.

The zero and nonzero harmonic kernel cases exhaust all actual orientations. Thus the common complex-subfield quaternion frame chart admits no actual common-S triple, and in particular no quartet. This result does not exclude common-S triples whose abstract quaternionic frames cannot be put simultaneously in a common complex subfield.

## 5. Intrinsic holonomy corollary (no fixed quaternion frame gauges)

For any actual common-S MU triple, take the nine abstract quaternion rays of its three basis frames. The complete tripartite graph has three vertices per basis and all 27 cross-basis edges. For oriented edge u→v, let ℓ_uv=√3⟨h_u,h_v⟩∈Sp(1) be the normalized nonzero quaternion overlap of chosen unit frame columns, with ℓ_vu=ℓ_uv*. Changing right unit representatives h_v→h_v g_v acts on links by ℓ_uv→g_u*ℓ_uv g_v. For a spanning tree of eight edges rooted at one vertex, recursively choose g_root=1, g_v=ℓ_uv* g_u along tree parent u→v. All tree links become 1. The remaining 19 gauge-fixed edge labels are exactly the fundamental cycle holonomies based at the root. A different initial frame gauge transforms all of them by a single quaternion conjugation by the root gauge (one can check this directly by path concatenation). Their pairwise commutativity is therefore intrinsic.

If these 19 holonomies commute pairwise, each imaginary part is parallel to the same imaginary direction (for unit quaternions the commutator is twice the imaginary-vector cross product), or all are real. Consequently all tree-gauged link labels lie in some common complex subfield. Apply a common quaternionic unitary sending the first resulting quaternion basis to the standard frame. The entries of each other frame are the overlaps from that basis, all in the same complex subfield. Thus the abstract simultaneous-complex-subfield hypothesis holds, with all actual ray orientations still carried by the corresponding right gauges. Conversely if the frames admit such simultaneous representation, every link and every loop product lies in that complex subfield, so all fundamental holonomies commute. This proves an exact gauge-invariant equivalence, independent of spanning tree.

By the stronger theorem, every actual common-S MU triple must therefore have at least two noncommuting fundamental quaternion holonomies. A hypothetical actual common-S quartet would have this nonabelian property on each of its four triple subfamilies. This is a necessary condition, not a no-go for genuinely noncommuting quaternion frames.

## 6. Exact controls and evidence

Standard-library exact Z[ω] replay (ω²=−1−ω): six complex qutrit chirps in two modulation classes and 36 relative MU checks; orientation coefficient matrix scaled unitary DFT; 27 support patterns,8 allowed under zero kernel; all9 proper Fourier minor ratio-square obstructions. For the nonzero harmonic kernel, all three phase chirps satisfy both exact equations; all18 A-edge orientation normal gates identically zero; all9 B-C physical gate polynomials are exactly 1+2t² after common positive factor3, hence strictly positive for every real t. The graph corollary replay also uses 64 rational synthetic link connections (abelian and nonabelian, not asserted physical MU data) and checks all19 holonomies transform by root conjugation after arbitrary independent rational unit quaternion representative gauges. Author exact EXIT0, no numerical controls. Mathematical source proof, not kernel verification. Independent nonauthor mathematical review and full exact replay EXIT0.

## 追加锚（本行以下为增补区）
