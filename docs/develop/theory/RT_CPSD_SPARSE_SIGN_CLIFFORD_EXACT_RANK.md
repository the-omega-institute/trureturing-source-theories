# An explicit rational Clifford CPSD family dropping the second sign on nonanchor pairs

**Theorem.** For every positive integer k there is an explicit nonnegative rational matrix M_k of order
N_k=2 k^2+5 k-1
with complex completely positive semidefinite rank exactly 2^k, and ordinary rank 2k+1. All entries belong to the fixed finite alphabet {0,1/100,...,50/100}, independent of k; multiplying by 100 gives integer CPSD matrices of the same ranks. Their size is strictly smaller than the 4k^2+2k+2 exact-rank family of Gribling–de Laat–Laurent (2017) for every k>=1, and strictly smaller than the 4k²+2k symmetric-elliptope two-sign family of Prakash–Varvitsiotis (2020) for k>=2 (equal at k=1). The proof is direct and the factor matrices are explicit. This is a meaningful new exact-size improvement, **not an additional global-first open-problem KPI for the unqualified rank/size-ratio question**, in light of the stronger fixed-order unbounded-rank results already implied by Dykema–Paulsen–Prakash and Musat–Rørdam; see Section 5.

## 1. Explicit labels, Gram matrix and upper representation

Set r=2k. In R^r let e_1,...,e_r denote the coordinate basis, and for i<j put
u_ij=(3 e_i+4 e_j)/5.
All these vectors have Euclidean norm 1. Our label set L consists of:
- the 2r vectors ±e_i;
- the 2(r-1) vectors ±u_1j with j=2,...,r;
- the (r-1)(r-2)/2 vectors +u_ij for 2<=i<j<=r, with NO negative partner.
The labels are distinct and N=2r+2(r-1)+(r-1)(r-2)/2=2k²+5k-1. Index M by L and define M_xy=(1+<x,y>)/4. These are explicit rational numbers in [0,1/2] with denominator dividing 100, by Cauchy–Schwarz and the prescribed rational coefficients. As an ordinary Gram it is the Gram of vectors (1,x)/2. Since ±e_i both belong to L, their sum and differences span R^(r+1); hence rank(M)=r+1.

Let D=2^k. Use the usual Pauli matrices
X=[[0,1],[1,0]], Y=[[0,-i],[i,0]], Z=diag(1,-1).
For j=1,...,k choose the Hermitian involutions
gamma_(2j-1)=Z^(tensor j-1) tensor X tensor I^(tensor k-j),
gamma_(2j)=Z^(tensor j-1) tensor Y tensor I^(tensor k-j).
They are pairwise anticommuting: at the first differing nontrivial X/Y site one gets exactly one sign change under interchange, all other sites commute. They square to I, are traceless, and satisfy Tr(gamma_i gamma_j)=D delta_ij by anticommutation and trace cyclicity. For each unit real label x, gamma(x)=sum_i x_i gamma_i is Hermitian with gamma(x)^2=I. Thus
F_x=(I+gamma(x))/(2 sqrt(D))
is PSD (a positive multiple of the orthogonal projection onto the +1 eigenspace). The trace inner product is exactly
Tr(F_x F_y)=(1+<x,y>)/4.
This is a complex CPSD factorization of M in dimension D.

## 2. Common support and exact Gram relations in any factorization

Let {A_x : x in L} be an arbitrary complex Hermitian PSD trace Gram factorization of M, in any finite dimension. Equality of Gram matrices preserves every homogeneous real linear relation: the squared Hilbert–Schmidt norm of a linear combination with coefficient vector c is c^T M c. If the same combination of the explicit F_x is zero, its norm in any factorization is zero, so the combination of A_x is exactly zero.

In particular all base pair sums A_{e_i}+A_{-e_i} equal a common PSD matrix S, because the relation holds in the explicit construction. Its squared norm Tr(S²)=1. The two PSD matrices in each base pair have trace product zero, implying their product is zero: A,B PSD and Tr(AB)=0 imply A^(1/2)BA^(1/2) is PSD trace zero, so B^(1/2)A^(1/2)=0. They therefore have orthogonal ranges and commute with S. Restrict to the support H of S, on which S is positive definite. Each base factor annihilates ker S, since it is a nonnegative PSD summand of S. Each other factor also annihilates ker S by the exact Gram linear combination relation stated below. We may discard the common complement without changing trace Gram entries.

Let P_i^+,P_i^- be the support projections of the two base factors on H. They are an orthogonal pair summing to the identity, and the factors equal S P_i^±. Define Γ_i=P_i^+-P_i^-, Hermitian involutions that commute with S. Their weighted Gram satisfies
Tr((SΓ_i)(SΓ_j))=delta_ij,
as one sees either from the four signed entries of M or from the corresponding Gram of F_{e_i}-F_{-e_i}. There is no assumption of pairwise anticommutation yet.

For a pair i<j write Q=(3Γ_i+4Γ_j)/5. The explicit factor family has an exact linear relation
F_{u_ij}= 1/2 [F_{e_1}+F_{-e_1} + (3/5)(F_{e_i}-F_{-e_i}) + (4/5)(F_{e_j}-F_{-e_j})].
(The use of e_1 for the common sum is arbitrary.) Therefore the same factor in an arbitrary representation equals A_{u_ij}=S(I+Q)/2. When the negative partner label exists, the analogous relation gives A_{-u_ij}=S(I-Q)/2. In particular these factors annihilate ker S, as claimed. Because S commutes with Q and is positive definite on H, congruence by S^(-1/2) shows positivity of a given signed factor is equivalent to I±Q being PSD.

## 3. Anchor removes half the pair constraints

For an anchor pair (1,j), both signed labels are present. Thus -I<=Q<=I, and since Q is Hermitian, I-Q² is PSD. Its weighted trace is zero:
Tr(S² Q²) = (9/25+16/25) Tr(S²) + (12/25)Tr(S²(Γ_iΓ_j+Γ_jΓ_i))=1.
We used commutation with S and the exact weighted Gram Tr(SΓ_i SΓ_j)=0 for i≠j. Hence Tr(S²(I-Q²))=0. Because S is positive definite on H and I-Q² is PSD, this forces I-Q²=0 (congruence by S and trace zero). Since Q²=I+(12/25)(Γ_iΓ_j+Γ_jΓ_i), we conclude Γ_1 anticommutes with each Γ_j, j>=2.

For every other pair 2<=i<j<=r only the positive label is supplied; it gives I+Q PSD. The just-proved anchor anticommutations and Γ_1²=I imply Γ_1 Q Γ_1=-Q. Conjugating the PSD matrix I+Q by the Hermitian unitary Γ_1 yields I-Q PSD as well, supplying exactly the missing sign constraint. Thus the same weighted-trace argument applies and Γ_iΓ_j+Γ_jΓ_i=0. This establishes every pairwise Clifford relation using only the listed factors.

## 4. Elementary exact dimension lower bound

The operators Γ_1,...,Γ_(2k) are pairwise anticommuting Hermitian involutions on the nonzero support H (S has squared norm 1). For each j=1,...,k put T_j=i Γ_(2j-1)Γ_(2j). Each T_j is a Hermitian involution, and any two distinct T_j commute (four exchanges give positive sign). By simultaneous diagonalization of commuting Hermitian matrices, H decomposes into their joint eigenspaces indexed by sign vectors in {±1}^k. At least one such eigenspace is nonzero. The unitary Γ_(2j-1) anticommutes with T_j and commutes with every T_l, l≠j, so gives a bijection of the joint eigenspaces differing only in sign j. Hence all 2^k joint eigenspaces are nonzero and have the same dimension. In particular dim H is a positive multiple of 2^k; the original factor dimension must be at least that large. Together with Section 1 this proves cpsd-rank_C(M)=2^k exactly.

The argument includes k=1 (one anchor pair and no nonanchor pairs). It also gives the same lower bound for real factors, by treating real symmetric factors as complex Hermitian. Realification of the explicit complex factors gives an upper real dimension 2^(k+1); no real rank classification is asserted here.

## 5. Exact source comparison, priority, and limitations

Gribling's 2019 thesis [p121, after Theorem 6.19](https://ir.cwi.nl/pub/28887/Thesis_S_Gribling.pdf) explicitly asks for an explicit family with larger CPSD-rank/size ratio than the family of size 4k²+2k+2 and exact complex rank 2^k. This is the same GdLL 2017 exponential construction. Our dimension is exactly the same, and their size minus ours is 2k²-3k+3>0 for every k>=1. Prakash–Varvitsiotis, [arXiv:1702.06305](https://arxiv.org/pdf/1702.06305), Theorem 3.1, uses both signs for all labels of an extremal elliptope matrix. The standard spanning set of r unit basis vectors and r(r-1)/2 normalized two-coordinate sums has r(r+1)/2 vectors, yielding r²+r=4k²+2k labels in that construction. Our label count is reduced to 2k²+5k-1 by the anchor symmetry. We explicitly credit the known common-operator framework and the Clifford Gram construction in PV; the one-anchor propagation replacing missing signed labels and the rational fixed-alphabet formulation are the new ingredients, not the general use of Clifford algebra.

**Important prior resolution of the unqualified ratio question.** The Dykema–Paulsen–Prakash nonclosure result already shows unbounded CPSD ranks at fixed order ten. More explicitly, Musat–Rørdam, [arXiv:1806.10242](https://arxiv.org/abs/1806.10242), Proposition 2.3 gives a rational projection-moment matrix with diagonal t and offdiagonal t(5t-1)/4 for n=5 whenever 5t is rational in the stated projection-sum interval. For alpha=5t=a/b in lowest terms, any realization of those projection moments has sum of the five projections equal to alpha I and dimension at least b. Passing to the standard ten-label moment matrix of the projections and their complements (plus-plus entries A_t, plus-minus t-A_t, minus-minus 1-2t+A_t) gives an explicit rational CPSD matrix of order ten with rank at least b: arbitrary CPSD factors for the two outcomes have common S and are S times projections, and the prescribed moments give squared Hilbert–Schmidt norm of S(sum projections-alpha I) equal zero. Taking the ordinary trace on its support forces b to divide the support dimension. Choosing alpha=2+2^(-k) gives arbitrarily large rank at fixed order. Thus any claim of being the first family with better unqualified rank/size ratio would be misleading. Our result instead gives a **self-contained explicit finite-alphabet rational family with exactly the controlled Clifford rank 2^k and a strictly smaller size than the cited exact-rank families**. We do NOT count the unqualified ratio question as newly solved.

Targeted recent searches for reduced-sign Clifford CPSD constructions or the specific size formula found the earlier GdLL/PV/PSVW constructions and fixed-order nonclosure literature, not a matching anchor propagation result. Exact org PR searches for CPSD Clifford rank ratio, anchor Clifford, and size formula found no matching result. This is bounded priority evidence. No absolute first guarantee, no assertion of optimal size or asymptotic optimality, and no special claim about order-five cone closure.

Exact replay /agent_notes/dec31-cpsd-clifford-sparse-sign-replay.py uses symbolic Gaussian rational Pauli strings, verifying actual Hermitian projection idempotence and every factor trace Gram identity for k=1,...,10, all generator anticommutations, order count and fixed denominator. The general lower proof is mathematical, not numerical or inferred from these controls. Written proof plus exact replay; no Lean claim. Independent audit requested.
