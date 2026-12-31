# Exact distinct-ensemble criterion and the Bengtsson–Ericsson Conjecture 2

**Scope and credit.** This is an explicit cross-domain deduction from the published full-spark theorem of Needham and Shonkwiler (2022), together with an elementary exact treatment of tight majorization cuts and the equal-eigenvalue boundary. It should NOT count as a new global-first open-problem KPI; the main strict-interior theorem already exists. The direct historical conjecture statement has one missing exception (N=M), which is corrected below.

## Statement

Let rho be a finite-dimensional complex density matrix of rank M, with positive eigenvalues lambda_1>=...>=lambda_M>0. Given N>=M and positive probabilities p_1>=...>=p_N>0 summing to one, require p majorized by (lambda_1,...,lambda_M,0,...,0). A pure state here means a rank-one orthogonal projector (not a choice of arbitrary global phase). Among decompositions rho=sum_{i=1}^N p_i psi_i psi_i*, the maximum number of distinct pure states is

* 1 when M=1;
* M when M>=2 and N=M;
* M when M>=2, N>M and sum_{i=1}^{M-1}p_i=sum_{i=1}^{M-1}lambda_i;
* N when M>=2, N>M and the preceding inequality is strict.

If majorization fails, there is no such decomposition by Schur–Horn/HJW. This handles all spectra including repeated eigenvalues, every positive p and every finite N.

## Proof

Set v_i=sqrt(p_i)psi_i. Every v_i belongs to the support of rho: for z in ker rho, sum_i |<z,v_i>|^2=0. Let H be this support, of dimension M.

**Square case.** When N=M, any Gram decomposition has M vectors spanning H (because rho is positive definite on H); they are linearly independent, hence distinct as rays. Existence follows from Schur–Horn. When M=1, each nonzero v_i belongs to the same ray, so precisely one distinct state occurs.

**Tight penultimate cut.** Assume M>=2 and N>M and sum_{i<=M-1}p_i=sum_{i<=M-1}lambda_i. Let W=span(v_1,...,v_{M-1}) with orthogonal projection P_W. Then

sum_{i<=M-1} p_i <= Tr(P_W rho) <= sum_{i<=dim W}lambda_i <= sum_{i<=M-1}lambda_i.

The second inequality is Ky Fan's variational bound, or directly sum lambda_j||P_W e_j||^2 with numbers in [0,1] summing to dim W. The outer sums agree. Because all M eigenvalues are positive, equality implies dim W=M-1. The first equality gives sum_{i>M-1}||P_W v_i||^2=0, so all remaining nonzero v_i lie in the one-dimensional orthogonal complement within H. Hence at most M distinct states occur. The first M-1 are independent (their span dimension equals their number), and their rays cannot coincide with the orthogonal tail ray, so precisely M distinct states occur in EVERY decomposition. Existence, again, is Schur–Horn. This argument does not require lambda_{M-1}>lambda_M and directly removes the equal-eigenvalue caveat in the 2003 source.

**Strict penultimate cut.** Let k be the last index in {0,...,M-2} at which the cumulative p and lambda sums agree, using the empty sum at k=0. Split H into the orthogonal eigenspaces spanned by the first k and the remaining M-k chosen eigenvectors (if an eigenvalue is repeated the choice of orthonormal basis within its eigenspace is harmless). For the first block, the prefix eigenvalue vector majorizes the prefix p vector and the sums agree; Schur–Horn gives k columns with just these squared norms and the positive definite frame operator diag(lambda_1,...,lambda_k). Its k columns are independent and thus determine distinct rays. The k=0 block is omitted.

For the tail, put d=M-k>=2 and n=N-k>d. Its positive eigenvalues and squared norms have equal total trace, and for every j=1,...,d-1 we have
sum_{i=k+1}^{k+j} p_i < sum_{i=k+1}^{k+j} lambda_i
because k was the last equality and the penultimate cut is strict. For j=d the same strict inequality follows from the leftover positive p entries (because n>d). Therefore this tail sequence is **strongly lambda-admissible** in the exact sense of Needham–Shonkwiler 2022, Eq. (3), Theorem 1.1 [primary arXiv](https://arxiv.org/abs/2110.11295), [publisher](https://www.sciencedirect.com/science/article/abs/pii/S1063520322000586). Their result is about complex d-by-n frames with prescribed positive eigenvalues and positive squared column norms, and requires no simplicity of eigenvalues. It states that under strong admissibility full-spark frames have full measure (in particular, exist). Rotate the resulting frame by a unitary to make its frame operator the required diagonal tail operator; norms and spark are unaffected. Full spark means any d columns independent. Since d>=2 and n>=d, every pair of columns is independent, as a dependent pair could be extended to a dependent d-subset. Thus all n tail states are distinct. Orthogonally adjoining the prefix block produces N distinct rays and exactly the required rho and p. QED.

## Original scope, priority and boundary

Bengtsson and Ericsson, *How to mix a density matrix*, Phys. Rev. A 67 012107 (2003), [original arXiv v2](https://arxiv.org/pdf/quant-ph/0206169v2), page 12 of paper §5 Conjecture 2, explicitly asked for the penultimate-cut criterion after their original unrestricted Conjecture 1 failed. Their §1 assumes rank M and sorted vectors, pads lambda by zeros, and permits N>M, but does not globally exclude N=M. The displayed Conjecture 2 as literally written therefore misses the square case: p=lambda, N=M=2 gives a spectral decomposition into two different states despite equality at index M-1. Their surrounding discussion already notes that N=M does not suffer the repeated-state issue, and their geometric counterexamples explicitly require N>M. Thus the corrected theorem proves the intended overcomplete version and treats the literal square-case omission without suggesting a surprising new counterexample. Their sole proved generic necessity argument had an eigenvalue-gap restriction; the proof above works even if the eigenvalues coincide.

Searches for exact title + Conjecture 2 + full spark + subsequent direct solution found the original source and Needham–Shonkwiler frame theorem, but no explicit later citation applying it to the ensemble conjecture. The full-spark theorem is already sufficient in combination with elementary Schur–Horn block splitting and must be credited as such; absence of a direct connecting paper is not evidence for an independent global first-solve. Exact live Omega org PR searches for 0206169, Bengtsson Ericsson ensemble, and full spark Schur-Horn returned no matching PR. Root should check protected dev again before any adapter delivery.

An exact arithmetic control replays 17,976 admissible sorted integer numerator profiles (probabilities normalized by common total <=14), of which 2,736 square, 844 tight-last (including pure), 14,396 strict-tail, and 1,875 with an earlier positive tight cut. Four explicit rational projector decompositions cover an earlier cut with full distinctness, repeated eigenvalues at the tight penultimate cut (maximum M), square case, and rank one. The controls illustrate the exact algebraic partition and identities, not the general full-spark theorem (which is a cited published theorem). Replay /agent_notes/dec31-distinct-ensemble-full-spark-replay.py, untouched EXIT0. No native Lean or new global-first claim.
