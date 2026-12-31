# Exact ququart strictly incoherent Kraus rank: maximum 48; universal bound 2d!

## Public question and priority scope

Streltsov, Rana, Boes, Eisert, "Structure of the Resource Theory of Quantum Coherence", Phys. Rev. Lett. 119, 140402 (2017), arXiv:1705.04189, Theorem 2 and subsequent paragraph (PDF p2) explicitly leave tightness of their general SIO Kraus upper bound open. Their bound is min(d^4+1, Σ_{k=1}^d d!/(k−1)!), equal to 64 at d=4. Their Proposition 7 gives lower bound d², equal to 16 at d=4. Conclusion (PDF p4) repeats that all but qubit SIO tightness remains open. Qiao et al., EPL 129, 60006 (2020), arXiv:2005.01083 §III (PDF p5, lines 534–538 in indexed extraction), reports SIO13/IO32 at d=3 and separately leaves higher d≥4 optimal **IO** Kraus counts unresolved. The latter sentence is IO-only, not a source for the higher-dimensional SIO question; the decisive public SIO source here is Streltsov et al. Theorem 2 and its explicit tightness question. This work settles the **d=4 SIO exact optimum** (not IO at d=4, not all higher dimensions). Earlier project qutrit IO27/SIO12 result is distinct and not counted again.

Priority checks through Dec31 2026: targeted public searches for “strictly incoherent Kraus 48 four coherence upper bound”, “ququart strictly incoherent Kraus optimal rank 2026 48”, and permutations/EvidencePress/mathdiscoveries terms returned the primary Streltsov and Qiao papers plus an OQM later generic **IO** dimension lower-bound result (d4≥30 for generic maps, not SIO48). No matching ququart SIO48 answer was found in these targeted searches; live protected search/independent audit requested. This is bounded priority screening, not proof of absolute global priority.

## 1. Definitions

Input/output dimensions are d. A strictly incoherent Kraus matrix has at most one nonzero entry in each row and in each column (equivalently both it and its adjoint are incoherent). A Kraus vector x is its vectorization in coordinates (input j, output i), index d j+i; the unnormalized Choi matrix is C=Σ_x xx*. The partial trace over output is I precisely when the Kraus family is trace preserving. We use Hermitian PSD blocks over C and ordinary finite Kraus families. Any partial injection extends to a full permutation s of {0,...,d−1}. Its support S_s={(j,s(j)):0≤j<d} has d positions, not necessarily all used.

Write E_s:C^d→C^{d²} for the support inclusion. An SIO Choi matrix C admits a decomposition C=Σ_s E_s X_s E_s* with X_s positive semidefinite d×d. This follows by extending each factor's support and assigning it to one permutation. Conversely spectral Gram factors of each PSD block give an SIO Kraus decomposition.

## 2. Universal upper bound 2d! for d≥2

There is a cyclic ordering of all d! permutations such that each successive pair differs by a single adjacent transposition of input positions. A self-contained construction is the reflected insertion order: start with the unique one-element permutation; for each permutation in the preceding order, insert the new largest element from right to left in even-indexed blocks, from left to right in odd-indexed blocks. Within each block adjacent swap is immediate; between blocks the largest element sits at the same endpoint and the preceding permutations differ by an adjacent swap. Base d=2 gives the two-permutation cycle. For d≥3, (d−1)! is even, so the first and last full permutation both place the largest at the right endpoint; induction gives adjacent swaps at closure as well. Every position is moved on at least one edge of the cycle, since otherwise all permutations in the cycle would have the same output there.

Index the cyclic order s_0,...,s_{m−1}, m=d!. Let T_i be the two input positions changed by the edge i→i+1 modulo m. Define a nonnegative integer price p_{ij} to be the number of edges forward from i until the first edge moving input position j. Thus p_{ij}=0 if j is moved at edge i; if j is not moved then p_{ij}=1+p_{i+1,j}. This finite definition is possible since every position moves somewhere.

Fix any SIO Choi C and consider its compact nonempty PSD block fiber {(X_i): Σ E_{s_i} X_i E_{s_i}*=C, all X_i PSD}. Compactness: closed constraints; each trace nonnegative and their sum = tr C, hence PSD norms bounded. Choose a minimizer of the real linear objective Σ_{i,j} p_{ij} (X_i)_{jj}.

If rank X_i≥3, its range intersects nontrivially the common support coordinate plane excluding the two moved positions: dimension count rank X_i + (d−2)−d≥1. Select nonzero v in that intersection. Since v belongs to the range of PSD X_i, choose ε>0 small enough that X_i−εvv* remains PSD (e.g. restrict to the range, where X_i is positive definite, and choose ε||v||² below its least positive eigenvalue). Transfer εvv* to X_{i+1}; the two block embeddings agree on all coordinates outside T_i, so the total Choi is unchanged, and the successor block remains PSD. The cost changes by ε Σ_{j not in T_i}(p_{i+1,j}−p_{ij})|v_j|²=−ε||v||²<0, contradiction. Thus all blocks have rank≤2. Spectral Gram decomposition of each gives at most 2d! SIO Kraus factors, including zero blocks automatically. This is a uniform upper bound, not claimed optimal at d≥5.

For d=4 the full cycle (input order left to right) is
0123,0132,0312,3012,3021,0321,0231,0213,2013,2031,2301,3201,3210,2310,2130,2103,1203,1230,1320,3120,3102,1302,1032,1023, then 0123. Therefore 48 is an unconditional upper bound.

## 3. Exact four-dimensional lower bound 48

Fix the following actual Gaussian-integer 2×16 matrix V by listing its 16 columns v_k=(v_{k,0},v_{k,1})ᵀ in the literal input/output index k=4j+i:
((3+7i,7+i),(5−i,6−8i),(5,−1−i),(−8+i,1+2i),
(−4+i,−8−i),(−8i,−4−8i),(6+6i,1−i),(1+3i,5i),
(−6+3i,7+5i),(8−3i,1−7i),(1−6i,−8+8i),(3−i,7−4i),
(1+i,2+6i),(6−6i,−3+7i),(−8+6i,7−8i),(7−5i,6−6i)).
Exact replay checks every 2×2 pair minor has squared Gaussian norm nonzero modulo 101 (120 pairs). Thus any at most two of the columns are linearly independent over C. In particular no nonzero vector in ker V has support size≤2.

For each permutation s of four inputs, let a,b,c,e be the four corresponding columns of V in successive input order, Δ=det(a,b) nonzero. Construct a 16×2 support basis U_s using its two columns in the four chosen coordinates as
u_{s,1}=(-det(c,b),-det(a,c),Δ,0)ᵀ,
u_{s,2}=(-det(e,b),-det(a,e),0,Δ)ᵀ,
with zeros outside the support. These are integral Gaussian Cramer vectors. They lie in ker V; their independent free coordinates establish they span the full 2-dimensional support kernel. Every listed vector has exactly three nonzero coordinates because all pair minors are nonzero.

Define the literal unnormalized Choi C₀=Σ_s U_s U_s*, a 16×16 positive semidefinite Gaussian-integer matrix. This explicit sum has 48 SIO factors and V C₀=0. Its partial trace over output is diagonal D=diag(283710,242406,60768,60768), checked exactly; all offdiagonal partial trace entries are zero because SIO factors have disjoint output rows at distinct nonzero input columns. Let T=D^{-1/2}⊗I₄ (input diagonal normalization), and define C=T C₀ T. This is an actual Choi matrix of an SIO CPTP channel; partial trace equals I₄. Invertible input-diagonal scaling preserves all SIO support masks and the minimum SIO factor count in both directions, so it suffices to determine that of C₀.

For any finite SIO decomposition C₀=Σ_x xx*, V C₀ V*=0 gives Σ_x (Vx)(Vx)*=0, hence every factor lies in ker V. Every nonzero factor uses at least 3 positions. A partial injection of size 3 or 4 has exactly one completion to a permutation of 4 objects (the missing input and output, if any, are uniquely determined). Thus each nonzero factor belongs to a unique permutation support, and lies in that support's kernel span(U_s). Grouping gives C₀=Σ_s U_s H_s U_s* with H_s a PSD Hermitian 2×2 matrix. If n_s nonzero factors are in support s, rank H_s≤n_s.

The linear map (H_s)_s ↦ Σ_s U_s H_s U_s* on real vector spaces of 24 Hermitian 2×2 matrices is injective. Its four Hermitian basis images per support are
u1u1*, u2u2*, u1u2*+u2u1*, i(u1u2*−u2u1*).
Flatten each 16×16 Hermitian matrix into its diagonal real entries and the real and imaginary parts of its strictly upper-triangular entries (256 real coordinates). The resulting 96×256 **integer** matrix has rank 96 modulo 101, by exact Gaussian elimination in the replay. Since at least one 96×96 minor is a nonzero integer, the same vectors are independent over R. No denominator or floating-point assumption enters this certificate: the Cramer vectors and all flattened entries are Gaussian-integer-derived ordinary integers.

But the original definition of C₀ uses H_s=I₂ for every s. By injectivity, every alternate decomposition has H_s=I₂, rank2. Thus n_s≥2 for each of 24 supports, giving ≥48 nonzero SIO factors. With the upper explicit factorization, C₀ and the normalized CPTP C require exactly 48.

Combining §2 and §3 proves max_{ququart SIO channels} minimum SIO Kraus count = 48. It strictly improves the previous 64 upper bound and 16 rank lower bound for that dimension. This is a complete answer at d=4, not the general d≥4 or unrestricted IO optimum.

## Exact evidence
Replay `dec31-ququart-sio-optimum48-replay.py`: Python standard library, no floating point. Validates every pair minor, all 24 masks and Hamiltonian cycle price inequalities, 48 integral support-kernel columns, Hermitian Choi and exact V C₀=0, diagonal partial trace D, all 96 real-Hermitian basis columns by modular rank. Execution EXIT0. Mathematical PSD transfer, uniqueness and normalization arguments are as above; replay does not substitute for their general proof. Independent mathematical audit by the separate geometry reviewer PASS, including untouched Python replay exit zero and an independently generated second rank-96 Gaussian-integer dual certificate (not part of this literal witness and not needed for the proof). No matching prior result was found by their additional targeted OQM/EvidencePress/core searches. No native Lean or remote PR claim in this note.
