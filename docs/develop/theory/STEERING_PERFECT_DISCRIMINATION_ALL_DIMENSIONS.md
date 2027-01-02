# Perfect destructive measurement discrimination with unbounded advantage in every dimension

Standalone refinement of the second, independent open question of Datta–Biswas–Saha–Augusiak, New J. Phys. 23 (2021) 043021, [arXiv:2012.07069v2 §IV](https://arxiv.org/html/2012.07069v2). The independently reviewed steering/discrimination proof already gives the full steering sufficiency conjecture and a perfect-discrimination unbounded family along prime-power dimensions using complete MUBs. This refinement needs **no MUB existence theorem** and gives an explicit finite family for every integer d≥2. It is the same unbounded-advantage problem, not an additional open-problem count. Fourier matrices, independent phase averaging and moment estimates are classical ingredients; no categorical historical priority claim.

Fix d≥2, ω=exp(2πi/d), and let Ω={1,−1,i,−i}^d, m=4^d. For ξ∈Ω and b∈Z_d put

  v_{b|ξ}=(1/√d)(ξ_l ω^{lb})_{l=0}^{d−1},   P_{b|ξ}=v_{b|ξ}v_{b|ξ}*.

For each ξ these d vectors are an orthonormal basis: the phases cancel in the inner product, yielding d^{-1}Σ_l ω^{l(b'−b)}=δ_{b,b'}. Repeated bases for different ξ are harmless; all are known labels of the returned result. No distinct-basis condition is needed, and the hidden measurements below are distinct because for any fixed ξ and j the d associated rank-one effects are distinct.

The hidden device chooses x∈Z_d uniformly and performs the destructive POVM M_x whose common outcome set is (ξ,j)∈Ω×Z_d, with effects

  M_x^{(ξ,j)} = P_{x+j|ξ}/m.

Every effect is PSD, and for fixed x the sum over ξ,j is m^{-1}Σ_ξ I=I (cyclic addition mod d). For shared |Φ_d⟩=d^{-1/2}Σ_l |l,l⟩, after Alice announces (ξ,j), Bob measures the transpose basis (P_{b|ξ}^T)_b and outputs x=b−j mod d. Indeed for every pair b,b' in this basis,

  ⟨Φ_d|P_{b|ξ} ⊗ P_{b'|ξ}^T|Φ_d⟩ = d^{-1}Tr(P_{b|ξ}P_{b'|ξ}) = δ_{b,b'}/d.

Thus the decoder always guesses correctly on every nonzero outcome, and the total success is (1/d)·m d²·(1/(md))=1 exactly. No postselection, quantum output or filtering is used.

By the original single-system Eq. (2), with τ ranging over all local densities,

  D = (1/m) max_τ Σ_ξ max_b Tr(τ P_{b|ξ}).

Indeed maximization over the hidden x is maximization over b=x+j, independent of j, and summing the d j values cancels prior 1/d. This objective is convex in τ, so its maximum over the compact density set is achieved at a pure τ=|ψ⟩⟨ψ| (every mixed state is a convex combination of pure states, and its objective is bounded by their maximum). Write p_{ξ,b}=|⟨ψ,v_{b|ξ}⟩|², and z_l=conj(ψ_l)ω^{lb}, so Σ_l |z_l|²=1. The fourth moment under uniform independent ξ_l is **exact**:

  E_ξ |Σ_l z_l ξ_l|⁴ = 2(Σ_l |z_l|²)² − Σ_l |z_l|⁴ = 2−Σ_l |ψ_l|⁴.

To verify, expand over indices i,k (unconjugated terms), j,l (conjugated terms). Independence gives E[ξ_i ξ_k conj(ξ_j) conj(ξ_l)] as product over coordinates of E[ξ^e], where e∈{−2,−1,0,1,2}. The uniform fourth roots have expectation zero unless e≡0 mod4; within this range only e=0 survives. Thus the multisets {i,k} and {j,l} must coincide. The two pairings i=j,k=l and i=l,k=j give two copies of (Σ|z|²)², overlapping exactly where all four indices coincide, which subtracts Σ|z|⁴. There are no extra terms when d is composite, since the random phases are indexed independently by coordinates, and Fourier phases cancel on surviving pairings; no field or coprimality assumption appears.

Dividing by d² and summing b,

  E_ξ Σ_b p_{ξ,b}² = (2−Σ_l |ψ_l|⁴)/d ≤ (2−1/d)/d,

where Σ_l |ψ_l|⁴≥1/d by Cauchy–Schwarz. For every ξ, max_b p_{ξ,b}≤(Σ_b p_{ξ,b}²)^{1/2}. Jensen or Cauchy–Schwarz on the finite averaging set therefore yields

  D ≤ √(2/d−1/d²),     B/D ≥ d/√(2d−1) → ∞.

This proves strict advantage (D<1 for d≥2) and unbounded ratio for explicit actual normalized destructive POVMs in **every dimension**, with uniform prior and perfect assistance from the maximally entangled state of that same dimension. It does not require any mutually unbiased family. The previously reviewed prime-power MUB construction gives a sharper coefficient along those dimensions; this addendum neither replaces it nor asserts asymptotic optimality.

The accompanying exact replay verifies the fourth-root pairing criterion including repeated indices, Fourier orthogonality by exact cyclotomic polynomial reductions (composite dimensions included), the fourth-moment identities for rational complex input controls, and cyclic normalization/relabeled perfect decoder orthogonality. These controls are finite arithmetic evidence; the universal conclusion follows from the displayed proof. No native Lean claim or remote writes.
