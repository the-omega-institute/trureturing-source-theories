# Physical common Kramers-clock criterion and exact exceptional Fourier-fiber signatures

Author contribution: constructive exact family-level determinant-phase criterion, physical clock iff, and exhaustive projective common antiunitary/clock signatures of the known exceptional Fourier fiber. This is source-level mathematics with exact finite replay, not a Lean kernel verification or a new global MUB6 result. Prior Fourier pair nonextendibility is credited. The completed actual chart theorem is [MUB relative mean ellipse, §28](MUB_RELATIVE_MEAN_ELLIPSE.md), source PR [1473](https://github.com/the-omega-institute/trureturing-source-theories/pull/1473). The standard product-triple counterexample appears in [MUB product triple antiunitary obstruction](MUB_PRODUCT_TRIPLE_ANTIUNITARY_OBSTRUCTION.md). This manuscript clarifies precisely the physical hypothesis needed by that chart.

<a id="generic-v1"></a>

## Part I. Constructive finite physical criterion

## Scope

This is a constructive necessary-and-sufficient bridge for the **common physical Kramers** assumption on a family of unbiased bases relative to a designated standard basis, and for the stronger common physical Kramers-clock packet representation in dimension six. It does not assert that an arbitrary hypothetical quartet satisfies the criterion. It distinguishes actual complex ray rephasing/permutation from block quaternionic gauges that independently mix rays. Karlsson [H₂-reducible Hadamard matrices of order 6](https://arxiv.org/abs/1003.4133) is the prior structural block-Hadamard theorem; the extra determinant-phase and family consistency conditions below characterize an actual common square−I antiunitary in specified ray coordinates. The theorem is not a new classification of all complex Hadamards, nor a global MUB6 nonexistence claim.

## 1. Physical basis-pair Kramers criterion

Let A be the standard basis of C^{2m}. Let B be any orthonormal basis mutually unbiased to A, transition matrix H unitary with every modulus μ=1/√(2m). Choose partitions of actual row rays and actual column rays into m unordered pairs, orienting and ordering pairs arbitrarily. Express H in 2×2 blocks [[a_ij,b_ij],[c_ij,d_ij]]. Define phase P_ij=a_ij d_ij/μ².

**Theorem 1.1.** For these fixed actual pair partitions, there is a common antiunitary J²=−I pairing A and B rays according to them iff
(a) every block satisfies a_ij d_ij = −b_ij c_ij;
(b) every multiplicative rank-one identity P_ij P_kl=P_il P_kj holds, equivalently P_ij P_00=P_i0 P_0j for all i,j.

Proof. A common antiunitary of square −I preserving an orthonormal basis has a fixed-point-free involution of its rays, since an antiunitary carrying a ray into itself squares on that ray to +1. Within each chosen oriented pair, choose first ray representative u and second −J u, a unit ray rephase only; then J acts by standard J0(p,r)=(conj r,−conj p). Do this in both bases. The common physical operator is then J0 in both coordinate frames, so the rephased H intertwines J0 (H J0=J0 H). Blockwise this is exactly quaternion representation [[α,β],[-conj β,conj α]]. Conversely such a representation gives a common physical antiunitary by transporting J0 via the basis gauges; pair rays and square−I exact.

Now let actual row phase multipliers be l_i0,l_i1, column phase multipliers r_j0,r_j1, all unit. Only their products L_i=l_i0 l_i1, R_j=r_j0 r_j1 matter for block quaternion relations:
L_i R_j a_ij d_ij=|a_ij|²=μ²,
L_i R_j b_ij c_ij=−|b_ij|²=−μ².
Necessity follows by multiplying quaternion conjugate entries, giving (a) and L_i R_j P_ij=1, hence (b).
Conversely (a) and (b) allow explicit unit choice L_0=1, L_i=P_00/P_i0, R_j=1/P_0j; then L_iR_jP_ij=1. Choose individual phases arbitrarily with these pair products, e.g. l_i0=r_j0=1,l_i1=L_i,r_j1=R_j. Each rephased block has αδ=μ²=|α|², βγ=−μ²=−|β|²; since entries nonzero this forces δ=conj α, γ=−conj β exactly. Thus the actual ray-phase gauges produce quaternion blocks without mixing any columns or rows. ∎

Condition (a) is exactly the nine-block H₂ condition in order6, whereas (b) is the separate determinant-phase factorization. Reversing an orientation in one row or column pair replaces its P row or column by its negative under (a); rank-one condition remains invariant. Actual ray rephasing scales P by products of row/column pair phases, so rank-one is phase-gauge invariant.

## 2. Common family Kramers criterion

Let B_1,...,B_k be bases all unbiased to designated A (no assumption that they are pairwise MU needed for the following equivalence). One common square−I antiunitary preserving every basis ray set exists iff there is one common row pair partition of A and for each B_l a column pair partition such that:

- All actual corresponding blocks satisfy (a).
- Each P^(l) has multiplicative rank one.
- The normalized row ratio signature ρ_i^(l)=P^(l)_{i0}/P^(l)_{00} is the SAME for all l.

Necessity: the physical phase gauge of A supplies common L_i, while each B_l has its own R_j^(l). The equations L_i R_j^(l) P^(l)_ij=1 yield ρ_i^(l)=L_0/L_i. Sufficiency: choose common L_i=1/ρ_i and R_j^(l)=1/P^(l)_0j; all actual block quaternion equations hold simultaneously. Allocate unit phases as in Theorem 1.1. Transport the common J0 from the A gauge. These equalities characterize actual common antiunitarity with no continuous phase unknowns. Common row orientation is fixed for all matrices; swapping column-pair orientation changes only column signs and does not alter normalized row signature. Changing actual A ray phases multiplies every signature by the same row factors relative to base row, preserving equality.

In dimension6 there are exactly 15 unordered pair matchings of 6 rays; finite enumeration of one common A matching and 15 matchings per B, with exact polynomial block and phase rank tests, completely decides the common Kramers property. Pairwise H₂ block structure, and even the existence of some common J for each individual pair {A,B_l}, do NOT suffice for the family: the earlier exact isolated product triple I,F,D F gives a witness. On each F and DF individually, exact exponent replay finds 11 H₂-compatible row/column matching combinations but only 6 determinant-rank-one combinations/signatures. Their shared 4 row matchings have disjoint normalized row signatures between the two matrices, so no common J. This independently recovers the earlier monomial-affine obstruction with a general family criterion.

## 3. Physical common Kramers-clock test in C6

Suppose a common J²=−I for A and a family B_l is certified by the above test. Let the three pairs of A carry the three distinct cube roots of unity, each constant across its two paired physical rays. This defines an actual diagonal unitary clock Z in A coordinates. Because J is antiunitary and pairs exactly equal-eigenvalue rays, J Z=Z^{-1}J. For each B_l, additionally test that Z permutes its actual column rays in exactly two cycles of length 3. This is a finite actual ray proportionality test, no change of columns by mixing.

**Theorem 3.1.** These common J and Z conditions are equivalent to the following physical packet representation relative to A: after common A-preserving row rephase/reorder and individual basis ray permutations/rephasings, every B_l is a literal quaternionic complex representation of D_{q^(l)} F3, with the same physical coordinate splitting, and A is the paired standard basis.

Forward: normalize common J by actual A phase/reorder, and order clock labels j. The clock relation lets J map each Z orbit of rays to either one of the two Z orbits. Since J²=−I acts as identity on ray permutations and has no fixed ray, it cannot preserve an orbit of odd size three (a fixed-point-free involution cannot act on three objects). Thus it interchanges the two orbits. Choose a seed v in one orbit; the six rays are exactly Z^a v and −J Z^a v (a∈Z3). Actual column phases and ordering can choose these representatives. Unbiasedness to A gives each complex entry modulus1/√6, so for grouped rows v_j=(p_j,r_j), the quaternion q_j=√3(p_j−conj(r_j)J) is unit. Literal matrix Q(q_j ω^{ja}/√3) has first physical column Z^a v_j and second −J Z^a v_j. Thus the representation is exact and does not mix rays. Conversely any such literal packet family exhibits standard J0 pairing physical rays and standard diagonal Z cycling the two orbits in opposite orders, fixing A rays, so satisfies finite tests. ∎

If four MU bases satisfy this physical common J-clock criterion relative to one A, apply a common quaternionic block unitary D_B^* to the remaining three B,C,D (preserves all actual complex overlaps), making them F3,D_U F3,D_V F3. Literal physical Fourier component flatness gives exact actual ScaledRows RowCompatible as in the completed source §28, contradiction. Thus any hypothetical quartet must FAIL this finite symmetry certificate for every choice of designated A and compatible partitions/clock. This is a precise **characterization of the missing bridge**, not a proof that every quartet passes the test, and not unrestricted MUB6.

In particular, Jaswal's published nonexceptional Fourier-pair Kramers characterization supplies the common J,Z condition for all third basis choices of that pair; the exact physical chart applies, as detailed in its separate bridge note. Prior Jaming et al. Fourier family quartet exclusion remains credited, no known result re-counting.

## 4. Exact controls

Initial author exact exponent enumeration of all 225 row/column pairings for F and D F gives above 11 vs6 counts and no common signature. Exact author replay complete: for F and DF, each 11 H2 block-compatible pairings /6 rank-one signatures across 4 shared row matchings; disjoint common signature, while shared diagonal clock alone exists (matching (0,3),(1,4),(2,5)). Additional 128 phase/permuted synthetic literal D_q F packet families (384 exact cyclotomic Gram checks), common row monomial and independently phased/permuted basis columns, all recovered positive common J-clock signatures. Constructive actual row/column phase gauges reconstructed and each quaternion block checked by exact exponents. All PASS. The synthetic test family need not be pairwise MU (the criterion only assumes each unbiased to designated A); no synthetic candidate is a quartet counterexample. Independent mathematical review passed both equivalences; independent complete exact replay EXIT0 of F/DF signatures and 128 synthetic families/384 Gram controls.

## Part II. Conditional interface to the nonexceptional Fourier symmetry theorem

## Conditional scope and prior results

Jaswal, [Triplets of mutually unbiased bases in dimension six](https://manvirjaswal.github.io/papers/mub-triplets/jaswal-mub6-triplets.pdf), Proposition 2.6, Remark 2.7 and computer-assisted Theorem 2.8(a), states: for x,y∈T with (x²,y²) not in {(1,1),(ω,ω²),(ω²,ω)}, every third basis of {I,F^T(x,y)/√6} has rays precisely a Kramers orbit {Z^a v,Z^a J_E v : a∈Z3}, with the same J_E,Z for this pair. The exceptional cases are 12 parameter points equivalent to the ordinary Fourier pair; Theorem 2.8(b) describes other third-basis types. These hypotheses are essential. Jaming, Matolcsi, Móra, Szöllősi and Weiner [arXiv:0902.0882 (2009)] already proved that no Fourier-family pair extends to a quartet (all parameter values). Independent mathematical review passed. This note gives an explicit physical ray-preserving bridge from Jaswal's structured orbit theorem to our completed literal quaternionic RowCompatible no-go. It does not present Fourier-pair nonextendibility as a new known-result KPI or an independently new unrestricted MUB6 solution.

## Exact physical gauge, no mixing of column rays

Write complex paired rows (p_j,r_j), j∈Z3, with E=diag(1,x,y) and J_E(p,r)=(E conj r,−E conj p). Clock Z multiplies both complex coordinates at row j by ω^j (choice of inverse clock just reorders characters). Then J_E Z=Z^{-1}J_E. Choose diagonal unit L with L²=conj E (componentwise square roots), and common complex diagonal unitary S=diag(L,L). Since L E L=I, the transformed antiunitary S J_E S^{-1} is exactly J0(p,r)=(conj r,−conj p): S J_E S^{-1} antiunitary coefficient is L E conj(L^{-1})=L E L. This is a common **complex row rephasing**, preserving each original standard-basis ray and all physical overlaps; S commutes with Z.

After this transformation, any actual orbit basis consists of rays Z^a v', Z^a J0 v', with v'=S v. Permute/rephase columns to pair them as c_a=Z^a v', c'_a=−J0 Z^a v'=−Z^{-a}J0 v'. This only permutes individual rays and multiplies by −1, NOT quaternionic mixing of physical column pairs. Write α_j=√3 p'_j and β_j=−√3 conj r'_j, quaternion q_j=α_j+β_j J. Each complex coordinate of v' has modulus1/√6 because v was unbiased to I and S only rephases, hence |q_j|²=3(|p'_j|²+|r'_j|²)=1. The standard complex representation
Q(α+βJ)=[[α,β],[-conj β,conj α]]
gives first column (α,−conjβ)=√3(p',r') and second (β,conjα)=√3(−conj r',conj p')=−√3 J0(p',r'). For complex unit z, right multiplication q z sends α→α z, β→β conj z; hence Q(q_j ω^{ja}/√3) has physical columns ((p'_j,r'_j)ω^{ja},−J0(p'_j,r'_j)ω^{-ja}), exactly the paired orbit rays. Thus the full actual 6×6 complex matrix, after row grouping and column pairing permutation, is the literal quaternionic block representation of D_q F3, F3_{j,a}=ω^{ja}/√3.

The Fourier pair's nonstandard basis F^T(x,y)/√6 is itself one such Kramers orbit, with seed v_B=(g0;g0)/√2 where g0=(1,1,1)/√3; its other orbit comes from J_E v_B. This follows directly from its displayed columns (g_a;g_a) and (E g_a;−E g_a), normalized, with J_E sending the first orbit to the other up to phase. No extra claim that B is unbiased to itself is used. If two further bases C,D complete it to a quartet, Jaswal's nonexceptional theorem makes each Kramers orbit with that SAME J_E,Z; apply the same S and only individual column phase/permutation changes. Thus B,C,D are literal D_b F3, D_c F3, D_d F3 in one complex quaternion representation.

Now apply common 6×6 complex unitary represented by diagonal quaternion matrix D_b^*, a block diagonal unitary of physical row pairs. This is a COMMON unitary acting on all three bases, hence it preserves every actual physical complex inner product exactly. It may also transform the initial standard basis, which is irrelevant for relative overlaps among B,C,D. It is not an independent quaternionic column gauge. Since Q is multiplicative, B becomes literal F3, C becomes D_U F3, D becomes D_V F3 with U_j=star(b_j)c_j, V_j=star(b_j)d_j unit quaternion. No physical rays have been mixed independently.

## Fourier component overlap gates and chart contradiction

The actual relative entries of F3^* D_q F3 have quaternion form
(1/3) Σ_j ω^{-ja} q_j ω^{jb}.
For q_j=α_j+β_j J, Jω^k=ω^{-k}J, so the two actual complex component overlaps are precisely (1/3)Σ α_j ω^{j(b−a)} and (1/3)Σ β_j ω^{-j(a+b)}, up to signs or conjugates from the literal quaternion matrix Q. As a,b run Z3 both frequencies cover all three characters. Physical complex mutual unbiasedness of these actual bases implies each component normalized Fourier squared magnitude 1/6 for all frequencies. Apply to B,C, to B,D, and to C,D with W_j=star(U_j)V_j. Scaling U,V by sqrt6 gives exact protected ScaledRows and literal RowCompatible, now excluded by source §28.

Thus, conditional on the cited nonexceptional Fourier fiber theorem, the completed actual chart independently blocks a quartet containing any such pair. This does not require or assert an abstract quaternionic gauge that mixes physical column rays. It does not handle all exceptional F6 third-basis combinations, which include non-Kramers cases, nor prove the unassumed arbitrary-quartet physical descent. The result is a connection between the new exact chart proof and known primary symmetry theorem; no new global MUB6 or priority assertion.

## Part III. Exact exceptional Fourier-fiber signature classification

Scope: the fixed standard pair (I,F6) and each of its 16 known third bases, or each of the 120 unordered pairs of distinct third bases. These candidate pairs are not assumed mutually unbiased to one another. The result measures physical Kramers-clock representation coverage, not new nonextendibility of the Fourier pair, already known by Grassl and Jaming et al. It does not prove arbitrary quartets descend to this representation.

## Exact input and completeness

Grassl, *On SIC-POVMs and MUBs in Dimension 6* (https://arxiv.org/abs/quant-ph/0406175), and Bengtsson's discussion (https://arxiv.org/pdf/quant-ph/0610216, eqs. 22–25) establish exactly 48 dephased biunimodular rays, 12 Gaussian and 36 remaining; see also Jaming et al., https://arxiv.org/pdf/0902.0882. We use this published cardinality, rather than claim a new independent global completeness proof.

Let z=exp(2πi/12), ω=z⁴, d a unit root of d²−(1−√3)d+1=0. For the 12 Gaussian rays use dephased modulations of D_r=z^(3(r mod2)+4(r mod3)²) and its conjugate. For the other 36 use all cyclic shifts and modulations of (1,id,−d,−i,−conj(d),i conj(d)). Since shifts run over all six, row convention of the circulant is immaterial. The exact replay obtains 12 and 36 distinct disjoint normalized sequences and verifies each coordinate has squared modulus one, each unnormalized Fourier coefficient has squared modulus six. Thus these are all 48 by the published cardinality theorem. Exact orthogonality graph has 300 edges; exhaustive six-clique recursion, processing strictly increasing indices, returns exactly 16 bases.

All arithmetic in the replay is over the field Q(z,d). The cyclotomic degree-four relation is z⁴−z²+1=0 and Q(z)=Q(√3,i). With A=1−√3, discriminant A²−4=−2√3. A square root in Q(z) would be purely imaginary, i(a+b√3), a,b rational, hence require a²+3b²=0 and 2ab=2, impossible. The quadratic is irreducible, so the eight-coefficient normal form is injective. The operations d²=A d−1, conj(d)=A−d and conj(z)=z⁻¹ preserve exact arithmetic. All projective comparisons use cross multiplication at a nonzero pivot, not numerical equality.

## Exhaustion of common antiunitaries and three-packet clocks

For I,F6, any projective basiswise antiunitary has a monomial coordinate expression Jv_r=z^(2tr) conj(v_(ar+b)), for a=1 or 5 and b,t mod6, up to global phase. Indeed preserving I gives a monomial map; preserving the frequency zero ray determines the multiplier to be a Fourier character, and preserving frequency one then forces the permutation affine of unit slope. Conversely each of the 72 candidates preserves the pair. Square −I is exactly a²r+(a+1)b=r and 2t(r−ar−b)=6 mod12 for every r: six candidates. The global phase cancels in the antiunitary square. The script tests each of these 72 actual ray permutations on all 18 bases.

For any family containing I,F6, and any common square−I candidate, its permutation on each designated fixed basis is three disjoint transpositions: a fixed ray would contradict square−I. A physical clock with that fixed basis has three distinct cubic eigenvalues, one per pair. The possible assignments are exactly six, or two modulo a common cubic phase (inverse clocks are distinct). In the fixed basis matrix H, the clock is H diag(ω^j) H*, divided by the common column squared norm (1 for I,6 otherwise). This positive omitted scalar does not affect ray tests. For every other basis its action must be exactly two three-cycles; the permutation test verifies bijection, no fixed points, and its cube the identity. This condition plus J is precisely the physical common Kramers-clock criterion: J exchanges the two odd cycles, and replacing ray representatives only by phases, and reordering, gives the actual literal paired packet form. No mixing within a basis is allowed. Conversely such packet form exhibits its physical J and clock. The search permits any basis in the given family as fixed, not merely I or F6.

Distinct projective clocks are recorded by fixed-basis and normalized exponent vector on its six rays. Equality of exponent vectors is exactly equality modulo scalar for that basis. A qualifying clock cannot be diagonal in two designated fixed bases, as every other designated basis must have two nontrivial three-cycles. Thus no double counting across fixed choices. Candidate J counts are likewise projective, not continuous overall phase counts. Every listed J is from the exhaustive 72.

## Exact result

Among the 16 third bases:

| Number | Ray type | Common antiunitaries | Square −I | Clock counts on I,F6,third | J with a clock |
|---:|---|---:|---:|---|---:|
| 6 | non-Gaussian |12|3|(2,0,0)|3|
| 6 | non-Gaussian |12|3|(0,2,0)|3|
| 2 | Gaussian |36|6|(2,2,0)|6|
| 2 | Gaussian |0|0|(0,0,0)|0|

This agrees with the broad 6+6+2+2 pattern in Jaswal, *Triplets of mutually unbiased bases in dimension six*, Theorem 2.8 and Proposition 2.9 (https://manvirjaswal.github.io/papers/mub-triplets/jaswal-mub6-triplets.pdf), while the table exhausts all projective common antiunitaries and all compatible clocks, not just a preselected canonical symmetry.

For each of the binomial(16,2)=120 unordered distinct candidate third-basis pairs, intersect actual preserved-ray sets and exact clock target sets. The exact structural distribution is:

| Number | Common antiunitaries | Square −I | J with clock | Distinct projective clocks |
|---:|---:|---:|---:|---:|
|36|2|0|0|0|
|48|6|3|3|2|
|29|0|0|0|0|
|6|12|3|3|2|
|1|36|6|6|4|

Thus 55 of 120 candidate pairs have a physical common Kramers-clock representation, all Kramers-capable candidates have compatible clocks, and 65 are outside the common-Kramers ansatz. The completed ScaledRows/RowCompatible exclusion applies to the former if they were mutually unbiased; the latter require a different certificate. These 120 are candidate ray sets only, not hypothetical known MUB quartets; no new nonextendibility statement is asserted for the already excluded Fourier fiber. Counting 65 structural exceptions is not a counterexample to a universal quartet-only implication because those pairs have not been assumed mutually unbiased. Neither this theorem nor its conditional bridge establishes unrestricted MUB6.

Author exact replay completed EXIT0, with all 16 rows and distributions emitted. Independent full replay by a nonauthor returned EXIT0 with all 16 rows and both distributions identical; independent mathematical review passed the exhaustive field, antiunitary and clock classification.


## 追加锚（本行以下为增补区）
