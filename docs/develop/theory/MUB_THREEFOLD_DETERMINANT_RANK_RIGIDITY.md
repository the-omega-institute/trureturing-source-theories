# Determinant-phase rigidity of three-fold unbiased measurements at all outcome numbers

## Main results and exact scope

Let P,Q,R be three complete finite-dimensional complex projective measurements with n≥2 outcomes of positive common rank r, satisfying algebraic 3-UM identities (Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Eq.9). No restriction on Hadamard, Weyl/stabilizer, scalar pair, or central commutator is imposed. The authors' hereditary/projectivity/equal-rank theorem allows the same statements for their algebraic definition starting with effects.

**Theorem A (all n≥5, rank-independent triangle balance).** For every n≥5, any such 3-UM has even rank r. Every normalized triangular overlap holonomy has eigenvalues
    exp(± iθ), cos θ=1/√n,
each with multiplicity r/2. This also holds for n=3 if a 3-UM existed, but Designolle–Farkas's stronger n=3 nonexistence theorem is already known. Every rank-two 3-UM at n≥5 therefore admits simultaneous quaternionic coordinates (complexification of three quaternionic rank-one MU bases with actual triple identities). More generally all normalized cross-overlap matrices can be simultaneously gauged to SU(r), with no inference of quaternionic structure at r>2.

**Theorem B (n=4 congruence and new low odd-rank exclusion).** For every four-outcome algebraic 3-UM of arbitrary rank, the integer triangular eigenvalue imbalance is divisible by three. Consequently at ranks r=2 and r=4 all triangle holonomies are balanced; rank two quaternionic structure at n4 is already prior. For odd ranks r=3,5,7, no four-outcome 3-UM exists (rank one exclusion is already due to Designolle–Farkas). No scalar-pair assumption is needed.

These are 3-UM theorems, not consequences of assuming a fourth setting or of fourfold nonexistence. They materially constrain the still-open existence problem at other outcome numbers, but do not prove nonexistence or existence of general even-rank triples. In particular the complete arbitrary-rank 3-UM existence problem n≥5 remains open.

### Prior attribution and search

Daniel Rupawalla, *Four-outcome unbiased measurements: an arbitrary-rank algebraic obstruction and spectral rigidity*, 6 Nov 2026, [primary PDF](https://www.danielrupawalla.com/research/fourfold-unbiased-measurements/v2/paper.pdf), Lemma 8.2 and Theorem 8.3, uses a determinant-phase array over F₃ and line sums to prove common quaternionic structure for **n=4,r=2** 3-UMs. We credit this determinant-phase approach explicitly. Theorem A handles all n≥5 at arbitrary rank by infinite-order phases and a centered cube identity; Theorem B extends the n4 determinant obstruction to arbitrary rank, then derives new rank3,5,7 exclusions from actual block orthogonality and minority-projection ranges. Neither the n4/r2 result nor the earlier 4-UM rank parity is new here. Rupawalla Theorem 1.1 excludes four-setting algebraic 4-UM at n4 in all ranks; that does not address the three-setting odd-rank question here.

Protected source #2047, [MUB_LOCAL_CLIFFORD_FOUR_FOLD_RIGIDITY](https://github.com/the-omega-institute/trureturing-source-theories/blob/dev/docs/develop/theory/MUB_LOCAL_CLIFFORD_FOUR_FOLD_RIGIDITY.md), establishes balanced holonomies and even rank for k≥4 by central local Clifford structure; it assumes a fourth setting and is not this theorem. Protected #2040 is the separate scalar Fourier/stabilizer architecture obstruction and does not cover arbitrary 3-UMs. The triple algebraic/spectral equivalence is in the primary Theorem 3; hence the stated 3-UM conclusions also hold for spectral triples. Bounded literature search on Jan2 for '3-UM even rank', 'three-fold unbiased rank parity', 'three-fold unbiased determinant phase arbitrary n rank', and protected PR searches 'three-fold rank parity', 'triangle holonomy balance', 'odd rank 3UM', 'quaternionic 3UM' produced no matching all-n three-setting rank result or low odd-rank exclusions. Ganz's Hexagon 2612.00398v1 concerns universal incompatibility of four-outcome triples, not the above rank arithmetic. Priority is bounded; no claim to have exhausted all prior work.

## 1. Actual normalized holonomy and trace imbalance

Choose isometries V_{A,a},V_{B,b},V_{C,c}:C^r→H onto each outcome projection. For distinct settings, normalized overlaps
    U_ab=√n V_{A,a}*V_{B,b},
    S_bc=√n V_{B,b}*V_{C,c},
    W_ca=√n V_{C,c}*V_{A,a}
are actual unitary matrices by the pair MUM relation in both orders. For each selected triple define Z_abc=U_ab S_bc W_ca. The Eq.9 compressed triple relation at A_a, divided by the common overlap factor n^-3/2, gives
    Z_abc+Z_abc*=2/√n I.
As Z is unitary, its eigenvalues are exp(±iθ), where 0<θ<π/2 and cos θ=1/√n. (Equivalently Z is normal, each eigenvalue unit modulus and real part fixed.) Let t_abc be the difference of the multiplicities of the positive- and negative-imaginary eigenvalues. Then
    t_abc∈Z, |t_abc|≤r, t_abc≡r mod2,
    Tr Z_abc = r cosθ + i t_abc sinθ,
    det Z_abc = exp(iθ t_abc).
Ordinary unnormalized trace is meant throughout. No determinant of an abstract compressed non-square operator is used: every Z and normalized overlap is an r×r unitary.

## 2. True conditional zero sums from PVM completeness

Fix A_a,C_c and sum over b. Using actual PVM completeness Σ_b V_{B,b} V_{B,b}*=I_H,
    Σ_b Z_abc
      = n^(3/2) V_{A,a}* V_{C,c} V_{C,c}* V_{A,a}
      = √n I_r.
The last equality is the pair MUM relation A_a C_c A_a=A_a/n. For sums over c, the same argument applies with c as middle vertex. For sums over a, cyclically rotate the triangle matrix to anchor B_b; cyclic trace invariance preserves the imaginary trace (indeed the matrices are unitarily conjugate). Thus taking imaginary parts proves all three exact integer line-sum identities
    Σ_a t_abc=0,  Σ_b t_abc=0,  Σ_c t_abc=0.
All are for each fixed pair of the other indices, not averaged over them. The trace t is defined consistently with the oriented triangle A→B→C→A.

## 3. Determinant cube identity and irrationality

The determinant factors into the three edge determinants:
    det Z_abc=(det U_ab)(det S_bc)(det W_ca).
For arbitrary primed choices a',b',c', take the multiplicative alternating product of the eight determinant values on the cube:
    product over ε∈{0,1}³ [det Z_{a_ε1 b_ε2 c_ε3}]^{(-1)^(ε1+ε2+ε3)}.
Every edge factor is independent of one coordinate and occurs twice with opposite exponents for each fixed other coordinate. Hence the product is exactly 1. If Δt denotes the corresponding integer alternating sum with the same signs, this proves
    exp(iθ Δt)=1.

For n not in {2,4} (and n≥2), exp(iθ) has infinite order: if it were a root of unity, exp(iθ)+exp(−iθ)=2/√n would be an algebraic integer; its square 4/n is a rational algebraic integer and hence an integer. Thus n divides4, contradiction. This uses only the elementary fact that rational algebraic integers are integers (monic polynomial rational-root test), and sums/products of algebraic integers are algebraic integers. Therefore Δt=0 as integer for every cube.

Now sum the cube identity over all n³ primed outcomes. Its unprimed term is n³ t_abc; every one of the other seven terms sums to zero by an appropriate line sum from §2 (even when primed coordinates coincide with unprimed choices, the identity still holds and the sum includes them). Hence n³ t_abc=0, so t_abc=0 for every triple. Since t≡r mod2, r is even and all eigenvalues balanced. This proves the rank obstruction for every n≥5 and also the vacuous n3 statement.

## 4. Simultaneous SU(r) gauge and rank-two quaternionic reduction

If the t's vanish, each triangle determinant equals one. Choose the first setting A as coordinate and fix one outcome a0. Independently right-gauge the B_b and C_c frames with prescribed unit determinant phases (e.g. use a diagonal unitary whose first entry is the given phase) so that det U_a0,b and det W_c,a0 are one. Then the triangles through a0 give det S_bc=1 for every b,c. For every other A_a gauge its frame so det U_a,b0=1 for one fixed B outcome b0. Triangles with b0 then force det W_c,a=1 for all c. Finally any triangle A_a B_b C_c yields det U_ab=1. This is a simultaneous frame gauge, not independent triangle gauges. Thus all normalized overlaps lie in SU(r). Identify the full Hilbert space with the direct sum of the n A outcome coordinate fibres. At rank r=2 the complex block representation of SU(2) is exactly the unit quaternions in M₂(C); the block isometries of B,C therefore are actual quaternionic columns divided by √n. Their orthogonality, completeness and all operator identities persist under the faithful quaternionic complexification. Hence every rank-two 3-UM at n≥5 is a genuine H^n triple without extra assumptions. For higher even r no common quaternionic structure follows merely from SU(r), and none is asserted.

## 5. Four-outcome congruence for arbitrary rank (including odd rank)

When n=4, θ=π/3, so exp(iθ) has order six. The exact cube determinant identity gives Δt≡0 modulo 6 for all cubes. Sum over the 4³ primed outcomes using the same integer line sums as before:
    64 t_abc≡0 mod6.
Since gcd(64,6)=2, this says 3 divides every t_abc. Combined with parity, t is a multiple of six at even rank, and an odd multiple of three at odd rank. Thus at rank two or four the only value in [−r,r] is zero, giving simultaneous SU(r) gauge as above (rank-two n4 quaternionic result is prior Rupawalla Theorem 8.3). For r=3,5,7 only t=±3 is possible. Unlike an argument dividing a phase exponent by two modulo three, the cube formulation applies directly to both even and odd ranks.

## 6. Exact four-outcome no-go at odd ranks 3, 5 and 7

Suppose r∈{3,5,7}. Fix one A outcome and right-gauge the B,C outcome frames so normalized overlaps with it are I. The normalized B→C overlap matrix then has blocks
    U_bc=1/2 I+(√3/2) i H_bc,
where each H_bc is a Hermitian involution because it is the normalized triangle holonomy in that gauge. Its trace is t_bc=±3, so write
    H_bc=ε_bc(I−2T_bc),   ε_bc∈{±1},    rank T_bc=p=(r−3)/2.
Here T_bc is the actual orthogonal projection onto the minority-sign eigenspace. This is valid for r=3 too with p=0. The matrices H_bc have zero operator row and column sums, because the block unitary U/2 maps the uniform coordinate representation of the selected A outcome to itself. Each sign row and sign column is balanced (two +, two −) by Tr H=3ε and line sums. The literal row overlap condition U U*=4I_row gives, for different rows b,b',
    Σ_c H_bc H_b'c = −4/3 I_r.                         (1)
Indeed constant terms give 4*(1/2)²=1, mixed terms sum zero by row sums, and s²=3/4 multiplies the displayed block sum. This is an operator equality, not just trace.

For each row b, Σ_c H_bc=0 and the balanced signs imply
    Σ_{ε_bc=+1} T_bc = Σ_{ε_bc=−1} T_bc = X_b.
The actual union of the four minority ranges is the range of X_b: the range of a sum of positive projections is the span of their ranges, as follows from kernel = intersection of kernels. Hence W_b=span_c ran(T_bc) has dimension≤2p, and M_b=W_b^⊥ has dimension≥r−2p=3. On M_b every H_bc acts as ε_bc I.

Choose another row b' whose sign pattern is either the same as b or orthogonal to it. Such a row always exists: any two balanced ±1 vectors of length four are equal, opposite, or have dot product zero. If all three other rows were opposite b, column balance would fail. Fix the inclusion E:M_b→C^r. Compressing (1) to M_b, using H_bc selfadjoint and its action on M_b, gives
    (Σ_c ε_bc ε_b'c) I_M − 2 Σ_c ε_bc ε_b'c E*T_b'c E = −4/3 I_M.       (2)

**Same signs:** the scalar sum is 4 and the weighted minority sum is 2 E*X_b' E. Hence E*X_b'E=(4/3)I_M. But X_b' is a sum of two rank-p projections. Since dim M≥3>p, there is a unit vector in M orthogonal to the range of the first one. On it the quadratic form of their sum is at most one, contradiction.

**Orthogonal signs:** each of the + and − index pairs of b' contains one + and one − of row b, since the dot product is zero and both rows balanced. Relabel the four indices so ε_b'=(+,+,−,−), ε_b=(+,−,+,−). Then ε_b ε_b'=(+,−,−,+). From T_1+T_2=T_3+T_4 the weighted minority sum equals 2(T_1−T_3). Equation (2), with scalar sum zero, yields
    E*(T_1−T_3)E=(1/3)I_M.
A difference of rank-p projections cannot be strictly positive on a subspace of dimension>p: choose a unit vector in M orthogonal to ran T_1, for which its quadratic form is nonpositive. Again contradiction, since p≤2 and dim M≥3.

Thus all odd ranks 3,5,7 at four outcomes are impossible for arbitrary actual 3-UMs. At rank1 the primary theorem already excludes them, and the argument also covers that rank insofar as t=±3 cannot occur within |t|≤1. This is not a claim for odd r≥9: then additional possible imbalance values ±9 etc enter and the above dimension comparison may fail. Even ranks≥6 can have nonzero candidate imbalances ±6 and are not resolved by the cube congruence alone.

## 7. Evidence and boundary

The proof uses only exact determinant multiplicativity, line-sum cancellation, elementary algebraic integers, and operator positivity/rank. The companion replay checks literal oriented triangle words and conditional sums for actual known n=4/8 Clifford triples, cube factor cancellation and modular consequences independently, and all balanced four-row sign-pattern cases used in the low odd-rank contradiction. No numerical absence, SOS solver, or finite rank sample is used to justify either theorem. This addresses new large-outcome and low-rank slices of the physical existence constraints, not a new proof of the already reported n4 four-setting no-go or the full all-order existence problem.

Exact replay PASS: 4,672 actual Clifford triangle panels at n=4,8,16 (Gaussian integer coefficients before common √n scaling), 1,008 actual conditional matrix/trace sums, 446,963 integer factorized cube checks, 1,295 centered cube averaging identities, the exact modulus6 integer candidate sets at ranks1..13, all 90 balanced four-by-four sign matrices (72 same-sign and 576 orthogonal ordered row pair cases). These check the algebraic constants and orientation, not the existence of hypothetical n≠Hadamard triples.
