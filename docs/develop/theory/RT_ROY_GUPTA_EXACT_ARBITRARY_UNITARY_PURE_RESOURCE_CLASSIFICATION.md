# Exact arbitrary-unitary pure resource classification for multiparty quantum recovery

## Public problem, scope and priority

Pritam Roy and Shashank Gupta, *Encrypted Quantum Cloning Beyond Maximal Entanglement: Exact Classification of Multipartite Resources*, arXiv:2609.28241v2, last revised 10 November 2026, https://arxiv.org/html/2609.28241v2, Section 6 (principal open theoretical question), asks for equally sharp pure-resource conditions beyond its prescribed sector-wise two-Pauli architecture. Proposition 3 and Corollary 3 give entropy and spectral necessity under arbitrary unitary encoders on input plus signals that leave the shared key untouched; the paper expressly does not establish sufficiency. We solve this pure-state, exact, fixed authorized-family problem for every m≥2 and every k≥1. Neither general mixed resources, approximate recovery, arbitrary authorized families nor arbitrary malicious joint access are claimed. In particular, this result does not assert unconditional confidentiality against simultaneous access to signals.

Repository-first: inspected protected recovered native dev 5216b3061a0ff901cc5454186910b7b01c2b1fb6, source-theories dev 4a9443a385a10560b20de2ccba2b8d98ec1b5dfe, and targeted GitHub code searches in trureturing, trureturing-books and trureturing-source-theories for 2609.28241, with no exact hit or matching PR. Existing graph-state secret-sharing anchor Library/FiniteGeometry/ganguly2026stabilizersecretsharing.md concerns Ganguly Problem 2, a distinct graph-state access question. Existing D5/S3/Quantum/Recovery and no-cloning modules address related but distinct setting. Latest arXiv record has v2, with the arbitrary-encoder question still open in Section 6. Targeted prior-art searches on encrypted cloning, nonmaximally entangled resources, full-weight Pauli anti-automorphism, and arbitrary-unitary spectral classification found no prior equivalent classification. Yamaguchi and Kempf, PRL 136 010801 (2026), arXiv:2501.02757, supply known maximally entangled protocols. Lim and Lo, arXiv:2605.26866, and Ceará, arXiv:2604.04888, supply qudit constructions and links to quantum secret sharing, not this fixed arbitrary pure-resource inverse characterization. Roy–Gupta's own Appendix A.5 finite-field AME construction concerns m=1 and a maximal resource, not the classification proved here. The construction below uses elementary finite-field hyperplanes; the impossibility uses the standard Pauli transpose/spin-flip identity. The proposed priority is a bounded first-resolution candidate, not a worldwide guarantee.

## Theorem

Fix d=2^k, m≥2, D=d^m and L=d^(m−1). Let the input A and each output signal S_i have dimension d, let S=S_1⊗...⊗S_m, and let the common key N have dimension D. The initial resource is an arbitrary pure state |R>_{SN}. The encoder is an arbitrary unitary on AS acting as identity on N (no additional encoding ancilla). Each i must admit a CPTP decoder on S_iN that recovers the entire unknown input exactly, including arbitrary reference entanglement. The target dimensions and authorized family are exactly those of Roy–Gupta.

1. For odd m, or for k≥2 with any m, feasibility holds iff the initial signal state rho_S is unitarily equivalent to sigma⊗I_L/L for some d-dimensional density operator sigma (equivalently every distinct eigenvalue including zero has multiplicity divisible by L).
2. If k=1 and m is even, feasibility holds iff rho_S=I_D/D.

All individual outputs are then perfectly concealed by Proposition 3. The sharp minimal resource entanglement (in ebits) is (m−1)k in case 1, attained by sigma pure, and m in case 2. Thus the spectral necessary condition is sufficient except precisely the even-number-of-output single-qubit exception, where nontrivial sigma is excluded.

## Shared necessary condition and conventions

We use the published Proposition 3 and Corollary 3, with Appendix A.7 proof, and its exact decoupling criterion Eq. (1). Write R for a d-dimensional external reference initially maximally entangled with A. For the pure encoded Choi state Omega on R,A,S,N, exact recovery from each S_iN is equivalent to Omega_{R A S_{bar i}}=I_R/d ⊗ Omega_{A S_{bar i}}. The original paper proves in particular

Omega_AS = Omega_A ⊗ I_S/D,        (1)

where A is the output A register (distinct from the role A_in before encoding). Since the initial AS marginal is I_A/d⊗rho_S and the encoder is unitary on AS, (1) gives equality of eigenvalue multiplicities. If mu is an eigenvalue of Omega_A with multiplicity n_mu, then the corresponding eigenvalue lambda of rho_S is mu/L with multiplicity L n_mu. Hence the stated necessity of the spectral form for every m,k. This includes zero eigenvalues and causes no restriction on sigma's eigenbasis.

These statements are not modified by our construction: the encoder acts only on AS, and any purely key-side basis unitary below is incorporated into each authorized decoder, not the encoder.

## Constructive sufficiency for all odd m or k≥2

Let F=GF(d), and let bold 1 in F^m have all entries one. Choose nonzero weights w_1,...,w_m∈F with nonzero W=Σ_i w_i. For m odd take all weights one (the field has characteristic 2); for m even and d≥4 choose w_1=...=w_{m−1}=1 and w_m=alpha∈F outside {0,1}. Then W is respectively 1 or 1+alpha, nonzero.

Define H={h∈F^m:Σ_i w_i h_i=0}. There are exactly L=d^(m−1) elements. For any i, deleting coordinate i gives a bijection H→F^(m−1), because the missing coordinate is determined by h_i=−w_i^(−1)Σ_{j≠i}w_j h_j. The map (a,h)↦s=a bold 1+h is a bijection F×H→F^m: from s recover a=W^(−1)Σ_i w_i s_i and h=s−a bold 1.

Take any rho_S of the stated spectral form and diagonalize sigma with probabilities mu_j, j∈F. Its pure purification is locally unitarily equivalent to

|R_mu> = Σ_j sqrt(mu_j) |j>_{S_label}|j>_{N_label} ⊗ (1/sqrt L) Σ_{h∈H}|h>_{S_gauge}|h>_{N_gauge}.

This follows directly from Schmidt decomposition, with zero mu_j terms allowed, and the local unitaries extended arbitrarily over unused zero eigenspaces. The S-side unitary is absorbed into the encoder; the N-side unitary into the decoder. Thus it is sufficient to work with these canonical bases.

The input is |psi>=Σ_a alpha_a|a> (the same linear calculation holds for a reference-entangled input with alpha_a reference vectors). Define the encoder basis permutation on AS:

|a>_{A_in}|j,h>_S ↦ |j>_{A_out}|a bold 1+h>_S.

Domain and codomain dimensions match and the bijection above verifies this is a unitary on AS, with identity on N. In the encoded state, trace N forces identical j,h in bra and ket. For any removed S_i (the complement of the unauthorized A S_{bar i}), equality of s_i=a+h_i forces a=a'. The surviving A,S_{bar i} state is a fixed classical mixture over j and a uniform distribution over F^(m−1) independent of a, since h↦h_{bar i} is a bijection. This proves exact complement decoupling.

An explicit authorized decoder is also available, so sufficiency needs no opaque existence assertion. Its input is the computational-basis pair (s_i,h) on S_i N_gauge, while N_label is unchanged. Define

a=s_i−h_i,       y=(a bold 1+h)_{bar i}.

The map (s_i,h)↦(a,y) is a bijection F×H→F×F^(m−1), inverse h_{bar i}=y−a bold 1, determine h_i from the defining weighted sum, and recover s_i=a+h_i. Thus it is a unitary basis permutation of S_i N_gauge, assigning a to a d-dimensional output and y to an L-dimensional leftover system. Applying it yields

|psi>_O ⊗ (1/sqrt L) Σ_y |y>_leftover|y>_{S_{bar i}} ⊗ Σ_j sqrt(mu_j)|j>_Aout|j>_{N_label}.

Consequently discard only leftover and key-label systems, retaining exact input including every phase and reference correlation. This holds for every i independently; the common key is shared and consumed in recovery.

## Exact obstruction for even m, k=1 and nonuniform sigma

Here d=2 and D=2^m. Assume feasibility but rho_S is not maximally mixed. By the published spectral necessity sigma has two distinct eigenvalues mu_0≠mu_1 (allow either one to be zero). Pick a positive eigenvalue mu>0. Its matching eigenspace E⊂S of rho_S has dimension L=2^(m−1), with eigenvalue lambda=mu/L. As input marginal I_A/2⊗rho_S is conjugated by U to (1), the source eigenspace A_in⊗E of eigenvalue lambda/2=mu/D must be sent exactly onto the target eigenspace |j>_{A_out}⊗S of the same eigenvalue, where |j> is the nondegenerate Omega_A eigenvector. Both have dimension D and this preserves the full eigenspaces. Thus restricting U to that branch yields a genuine unitary V:C²⊗C^L→(C²)^⊗m, not just an arbitrary channel or isometric subspace of smaller dimension.

By the Schmidt decomposition of |R>, conditioning the encoded Choi state on the output A projector |j><j| is equivalent to choosing this initial eigenbranch of weight mu. The conditional normalized Choi state on R,S and the L-dimensional corresponding key Schmidt subspace is

|Theta>=(1/sqrt(2L)) Σ_{a=0,1; h=1,...,L}|a>_R V(|a>⊗|h>)_S |h>_N.

The conditional output state of R and every S_{bar i} is still product, since exact recovery gives R decoupled from jointly A_out,S_{bar i} and projection onto A_out followed by normalization cannot alter the R marginal. In fact S_{bar i} is maximally mixed from (1), but product alone suffices. Its Choi matrix is

(1/(2L)) Σ_{a,b}|a><b|_R ⊗ Tr_{S_i}[ V(|a><b|⊗I_L)V† ].

Thus for each traceless Pauli P∈{X,Y,Z} and each i,

Tr_{S_i}[V(P⊗I_L)V†]=0.             (2)

Indeed the offdiagonal Choi blocks vanish and the two diagonal blocks agree. Define X',Y',Z' by the conjugated logical Pauli operators V(P⊗I_L)V†. They satisfy X'Y'=iZ', Y'X'=−iZ', and Z'²=I. Expand each in the ordinary tensor Pauli basis {I,X,Y,Z}^⊗m. Condition (2) means every nonzero coefficient has no I in any factor: partial trace over S_i kills nonidentity terms at i and multiplies the others by 2, preserving linearly independent Pauli strings on the remaining sites. Each X',Y',Z' therefore lies entirely in the full-weight m Pauli subspace.

Define the **complex-linear** transpose spin-flip map tau(M)=Y^⊗m M^T Y^⊗m. This is an anti-automorphism, tau(MN)=tau(N)tau(M), because (Y^⊗m)^2=I and transpose reverses multiplication. It is complex-linear rather than conjugate-linear: in particular tau(iZ')=i tau(Z'). On one Pauli factor Y I^T Y=I and Y P^T Y=−P for P=X,Y,Z, including Y^T=−Y. Thus tau acts on a tensor Pauli of weight w by (-1)^w. Since m is even, it fixes every full-weight tensor Pauli string, so tau(X')=X', tau(Y')=Y', tau(Z')=Z'. Applying tau to X'Y'=i Z' gives Y'X'=iZ'. But the original Pauli relation gives Y'X'=−iZ', implying Z'=0 in characteristic zero, impossible because Z'²=I. Contradiction.

This excludes all nonuniform sigma, even pure (zero eigenvalue) or full-rank with distinct positive eigenvalues. No assumption that U is Clifford, Pauli, local, or real was used, nor any approximate inequality.

## Sufficiency for the exceptional maximal-resource branch

For k=1 and even m, maximal rho_S was already known sufficient (Roy–Gupta Corollary 1, Yamaguchi–Kempf protocol); for a completely explicit alternative, the independent reviewer supplied the following binary permutation. Let h∈F₂^m be the maximally entangled gauge label shared by S,N. Map the input basis a∈F₂ and h to

A' = a+Σ_j h_j,       s=h+a bold 1.

Because m is even, Σ_j s_j=Σ_j h_j, so a=A'+Σ_j s_j and h=s+a bold 1. The map is an AS basis permutation, N untouched. For any i, map the authorized basis (s_i,h) to the output a=s_i+h_i and remaining labels (A',s_{bar i}). This is bijective: h_{bar i}=s_{bar i}+a bold 1 and h_i=A'+a+Σ_{j≠i}h_j. Every fixed a yields each pair (A',s_{bar i}) once as h varies. The decoder's action therefore produces |psi>_O tensor a fixed maximally entangled leftover/complement state of dimension D, recovering all coherences and reference correlations. Hence the max-mixed resource realizes every even m and closes the final parameter region independently of prior protocol.

## Exact reproducible checks and review

The independent reviewer checked the construction, eigenspace conditioning, transpose complex linearity, and both boundary branches, and marked the full core proof PASS. The attached exact JS replay performs finite-field multiplication over GF(2), GF(4), GF(8), GF(16), exhaustive legal basis permutations and their decoder inverses for d^m≤65536, and every complement marginal's uniformity; all checks integer-exact. It also checks local Pauli reverse-product phase identities and full-weight signs across tensor Pauli bases. Output PASS:
- 18 finite-field panels, 195,384 encoded basis symbols, 1,132,440 decoder checks (including uniform complement), 7,412,824 offdiagonal trace controls, 54 representative spectral ranks.
- 5 even-m binary maximal resource panels m=2,4,6,8,10, all 2,728 encoded basis symbols, 25,488 decoder/complement checks.
- 16 local Pauli product identities, 87,376 tensor Pauli labels, 9,837 full-weight labels (m=2..8).

The replay is supplementary; the arbitrary m,k proof above is complete via the analytic identities. It does not rely on sampling or matrix tolerances.
