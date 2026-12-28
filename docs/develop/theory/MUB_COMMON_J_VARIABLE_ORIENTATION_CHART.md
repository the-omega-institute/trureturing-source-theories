# Actual common-J orientations beyond the cubic clock

Author contribution: a literal complex mutually unbiased pair with a common square-minus-one antiunitary but no diagonal projective cubic clock on either basis; and a complete constructive chart for hypothetical common-antiunitary MUB6 quartets **without** imposing that clock. Written-level mathematics and exact algebraic replay, not kernel verification. No arbitrary-quartet common-antiunitary descent and no global MUB6 nonexistence claim. The earlier exact chart [MUB Relative Mean Ellipse §28](MUB_RELATIVE_MEAN_ELLIPSE.md) excludes the stricter common physical Kramers-clock case; [physical Kramers-clock signatures](MUB_PHYSICAL_KRAMERS_CLOCK_SIGNATURES.md) characterize that older scope. This work exposes rather than removes the genuine extra physical orientation freedom.

<a id="generic-v1"></a>

## Part I. Exact actual counterexample to common-J implying a common cubic clock

## Claim and scope

There exist two mutually unbiased bases A,B of C6 with a common ray-preserving antiunitary J²=−I, but **no** physical projective order-three clock diagonal in either basis that acts nontrivially on the other basis rays. In particular no physical common Kramers-clock packet representation exists relative to either fixed basis, regardless of choice of common antiunitary. This shows the clock requirement in the earlier physical criterion is genuinely stronger even for an actual MU pair. It is not a counterexample to a quartet-only implication or a claim of extension to any additional MU basis.

## Literal actual pair

Use quaternion units I,J,K with IJ=K, KJ=−I. The complex representation Q(a+bJ)=[[a,b],[−conj b,conj a]], with a,b in C(I), is multiplicative and respects star. Define raw nonzero quaternions

q0=1−K, q1=√2+1−K, q2=√2−1−K,
r0=1−J, r1=√7+√3+2J, r2=√7+√3−2J.

Let q̂_i=q_i/|q_i|, r̂_j=r_j/|r_j|, ω=−1/2+(√3/2)I. Form the actual physical 6×6 matrix B with quaternion blocks Q(q̂_i ω^(ij) r̂_j /√3), i,j=0,1,2. A is the standard C6 basis. This is unitary: the normalized quaternion matrix is D_q̂ F3 D_r̂, each diagonal quaternion matrix unitary and ordinary complex F3 unitary in the embedded complex subfield; Q respects multiplication and adjoint. Therefore B is a literal complex unitary, not a claim that independent quaternion gauges preserve previously specified physical rays. These are its chosen physical rays from the beginning.

All nine raw blocks Q(q_i (2ω^(ij)) r_j) have complex components α,β satisfying |α|²=|β|²≠0, verified exactly by the replay from the explicit six raw quaternions. Equality of component norms is invariant under the positive real rescaling to the actual block; the squared quaternion norm of each actual block is 1/3, hence each of its four complex entries has squared modulus 1/6. Thus A and B are actual MU bases. As Q block intertwines the standard antiunitary J0(p,r)=(conj r,−conj p) on every paired coordinate, both A and B are raywise paired by that same J0, J0²=−I. No abstract mixing of rays is used to claim this property.

For an analytic origin of the raw quaternions, q_i* I q_i/|q_i|² is the direction proportional to t_i I+J for t=(0,1,−1). The Bloch vectors r_j I r_j*/|r_j|² are directions K and √3 I∓2K. Each is orthogonal to all three corresponding directions obtained by rotating t_i I+J by conjugation of ω^{-ij}. This yields equal component norms, also independently checked by literal algebra.

## No actual cubic clock, for either fixed basis, independent of antiunitary

A projective cubic clock diagonal in A is a diagonal unitary Z with Z³=λ I for a common unit λ. If it carries a B ray v_c to a distinct ray v_d, there is a unit common scalar γ with (Z v_c)_r=γ(v_d)_r for all rows, so every ratio of the nonzero B components (B_{rd}/B_{rc})³ is the same constant. In particular for rows 0 and 1 one needs
B_{1c}³ B_{0d}³ = B_{1d}³ B_{0c}³.
The same necessary test in B coordinates for a cubic clock diagonal in B acting on A (transition B*) exchanges rows and columns and conjugates the equality. The raw block matrix R_{ij}=Q(q_i (2ω^(ij)) r_j) differs from B by positive real row and column factors constant on each paired block row/column (and one overall normalization), so both cross-product equalities are invariant under those factors.

Exact replay computes all 15 column pairs and all 15 row pairs. Every single pair has a nonzero cross-product cube difference already with the first two test coordinates 0,1. Therefore no projective cubic diagonal clock on either basis can move even one ray of the other basis to a distinct ray. A fortiori no such clock can act by the required two length-three cycles. This argument does not fix or assume any particular common J, so no alternate antiunitary can restore a common Kramers-clock signature.

## Exact arithmetic

All raw entries lie in Q(√2,√3,√7,i). The four squareclasses 2,3,7,−1 are independent modulo rational squares by prime valuation and sign, so the standard multiquadratic field has degree 16 and its square-root monomial basis is linearly independent. All replay operations use exact integer basis coefficients, multiply by xor of bit masks and factors 2,3,7,−1 for overlaps, and conjugate the i bit only. No floating-point numbers, numerical roots, or approximate checks. For every pair a nonzero exact coefficient vector is printed, including the 15 column pairs and the 15 row pairs. Every witness uses the first two test coordinates; author replay EXIT0. This proof is independent of the completed literal RowCompatible chart exclusion and identifies a genuine additional hypothesis in that chart.

No unrestricted MUB6 or triple extension inference. Independent nonauthor mathematical review and all 30 exact witness controls passed; independent replay EXIT0.

## Part II. Exact full common-J orientation parametrization

## Scope and prior

This is an exact necessary-and-sufficient parametrization of **actual** complex MUB quartets in C6 having a common basiswise antiunitary S²=−I. The common cubic clock hypothesis is NOT imposed; right quaternion column gauges are explicitly tracked as physical ray orientations. This extends the domain of the prior literal common-Fourier ScaledRows chart, but is not an exclusion of this larger chart, nor a proof every hypothetical quartet has S. Attribution: Chterental and Djokovic, *On orthostochastic, unistochastic and qustochastic matrices*, https://arxiv.org/abs/0708.4051, classify quaternion Hadamard matrices of small sizes; the elementary order-three argument is repeated to specify the frame gauge. Our orientation transfer and determinant reduction are exact, not a new abstract Hadamard classification.

## 1. Quaternion frames and actual complex rays

Choose actual ray representatives in each S-pair (v,−S v). S has no fixed ray by S²=−I. One common complex coordinate transformation makes S standard J0, and all paired bases are literal quaternionic unitary matrices via Q(α+βJ)=[[α,β],[−conjβ,conjα]]. In this representation quaternionic units I,J,K have IJ=K, and C(I) is the component field. A quaternionic basis frame may be changed on the right by diagonal unit quaternions, BUT physical complex rays need not be unchanged. Store each pair instead by a unit imaginary quaternion n∈S²: if column frame is h and desired actual pair is Q(h r) of two physical columns, n=r I r*. Choice of r with this n is unique up to right complex unit phase; changing n to −n exchanges rays (so signs of such orientations are irrelevant for mutual unbiasedness). Every n occurs by quaternion rotation. This is merely a representation of actual rays, not a physical gauge claim.

For any edge between two frame columns with quaternion overlap u≠0, their actual rephased overlap block is Q(r* u s). The two components have equal squared magnitude iff
n_left · (u n_right u*)=0.
Indeed for q=α+βJ, the I coefficient of q I q* equals |α|²−|β|², and rotating by r transforms that coefficient to the dot with n_left. Equal squared magnitudes then both equal |u|²/2. Actual MU is thus equivalent to quaternion MU |u|²=1/3 plus this independent physical orientation gate, for all nine overlaps of each basis pair.

## 2. Exact normal form for common-S quartet

Any 3×3 quaternion Hadamard (unnormalized unit entries) can dephase first row and first column to 1 by diagonal unit quaternions. The second row (1,a,b) has a+b=−1 and |a|=|b|=1, forcing Re a=−1/2 and b=conj a. Orthogonality with first column yields third row (1,conj a,a). The imaginary part of a has magnitude √3/2; conjugating that imaginary direction to I makes a=ω=−1/2+(√3/2)I. The common quaternion conjugation is absorbed into the two diagonal factors. Thus every normalized quaternion Hadamard equals D_q F3 D_r. Here F3_{ij}=ω^(ij)/√3. This uses abstract quaternion frames only, preserving the stored orientation coordinates rather than discarding actual physical ray information.

Take standard quaternion frame A, with actual orientations initially I; each of B,C,D is quaternion MU to A, hence D_q F3 D_r of this form. Absorb right D_r into their actual orientations. Apply common left diagonal unitary D_qB* to every frame; it sends B to F3, C to D_U F3, D to D_V F3 and A to a diagonal frame, which can be represented again by I with its three actual orientations transformed accordingly. Thus every common-S candidate quartet is described by
A=I, B=F3, C=D_U F3, D=D_V F3,
with U,V triples of unit quaternions, arbitrary nonzero imaginary orientation vectors a_i,b_j,c_j,d_j (normalize only when taking actual representatives). Conversely from any such frames satisfying the quaternion MU and physical orientation gates one chooses actual representatives in each pair, producing four actual complex MU bases with common J0. Hence the parametrization is exact in both directions, with all right gauges accounted for.

For a relative edge among B,C,D, use Q=U,V,W with W_i=U_i*V_i. Write Q_i=α_i+β_iJ. Quaternion overlap numerator
Σ_i ω^(−ip) Q_i ω^(is)
has components A_{s−p}=Σ_i α_i ω^(i(s−p)) and B_{−p−s}=Σ_i β_i ω^(−i(p+s)). Actual u is this numerator divided by 3. The map (p,s)→(s−p,−p−s) is a bijection of Z3² (determinant 2 mod3). Thus quaternion MU |u|²=1/3 is equivalent to all |A_k|²+|B_l|²=3, equivalently each of the two scalar Fourier mass profiles is constant, with sum of the constants 3 by Parseval and unit row norms. Equivalently both cyclic autocorrelations Σ α_i conj α_{i+1} and Σ β_i conj β_{i+1} vanish. No constraint says each profile constant must be 3/2, unlike the previously solved fixed physical component chart. The quaternion gates for edges from A are automatic.

## 3. Eliminate the A-edge orientation unknowns exactly, except rank-one cases

For each other quaternion frame L=D_q F3 (q_i=1,U_i,V_i respectively), fix the three A orientations a_i. The actual pair orientations x_j of L satisfy
x_j · u_{ij}=0 for i=0,1,2, where u_{ij}=ω^(−ij) q_i* a_i q_i ω^(ij).
Indeed these are precisely the physical gates with u=q_i ω^(ij)/√3, whose positive scale is immaterial. For each j a nonzero x_j exists iff det(u_{0j},u_{1j},u_{2j})=0. If rank 2, any nonzero cross product u_{ij}×u_{kj} uniquely determines x_j up to nonzero real multiple (sign exchanges ray pair). If rank 1 the exact remaining choices are a plane through the origin minus zero, or circle after normalization; rank 0 is impossible.

The three determinants have a compressed exact expression. Let q_i* a_i q_i have axial coordinate t_i on I and transverse complex coordinate z_i along J,K, and let ω act in that transverse plane as multiplication by exp(2πi/3). Conjugation by ω^(−ij) rotates its transverse plane by exp(−4πi ij/3)=exp(2πi ij/3), where the first i in the exponent is the complex imaginary unit and the indexed i is the row. With the usual real orientation of (I,J,K), determinant expansion in the axial column yields precisely
det_j=Im(ω^j L),   L=t0 conj(z1)z2+t1 conj(z2)z0+t2 conj(z0)z1.
The reason is that the three cyclic row differences are all 1 mod3. Therefore det_j=0 for all j iff L=0, just two real trilinear equations per other frame, not nine separate determinants. Across B,C,D these are six real trilinear equations in the three A orientation vectors, with U,V coefficient rotations.

The degeneracy locus has a complete local description. Suppose at j0 rank=1. Then for suitable nonzero real λ_i and one nonzero v, u_{ij0}=λ_i v. For either other j, these vectors are (up to λ_i) the three rotations of v by distinct powers of the same cubic rotation. Write v=t I+z_trans. If t≠0 and z_trans≠0, their determinant is nonzero, proportional to t |z_trans|² (the transverse equilateral triangle has nonzero area), contradicting the three determinant-zero requirements. If z_trans=0, all three ranks are 1 (all rotations remain axial); if t=0 and z_trans≠0, the other two ranks are 2 (three transverse directions separated by 120°), their unique orientation is axial, and the j0 orientation has a circle of possibilities. Consequently any allowed frame's rank pattern is one of (2,2,2), (1,2,2) up to permutation, or (1,1,1); the cases with exactly two rank-one directions are impossible.

## 4. Polynomial closure gates and meaning for the frontier

On a rank-two branch choose a nonzero cross product for each x_j and substitute it without normalization into the nine physical gates for edges B-C,B-D,C-D, using quaternion overlaps already described in section 2. All these gates are polynomial homogeneous equalities in the common A directions and quaternion row variables; the cross-product nonzero inequalities select branches. No radical is needed since the dot gate is homogeneous in each orientation. On rank-one branches keep a nonzero orientation variable orthogonal to its common direction, and the same polynomial gates. Thus the full common-S case (whether or not common clock exists) has an exact finite rank partition and polynomial characterization. It is not a proof this polynomial system has no solutions; an unrestricted arbitrary-quartet proof additionally requires a common-S descent theorem, which is false for generic triples (earlier actual product triple obstruction) and remains unproved for hypothetical quartets.

The exact pair in the separate common-J/no-clock theorem shows these extra orientations cannot all be erased by actual ray phase/permutation: it has no physical diagonal cubic clock in either basis. This chart deliberately keeps them.

## 5. Replay

Independently reproducible pure rational Q(sqrt3) replay controls: 3,072 determinant harmonic identities, 372 complete rank-one degeneration panels, 3,456 quaternion Fourier component identities, 384 Bloch balance identities. All operations exact over ordered coefficient pairs of rational numbers with sqrt3²=3. Author EXIT0; independent nonauthor mathematical audit and full exact replay EXIT0; all counts matched. These finite controls check symbolic formulas, not a numerical search or a no-go claim.

## 追加锚（本行以下为增补区）
