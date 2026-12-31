# The complete three-setting slice of the Designolle–Farkas SOS conjecture

## Theorem and exact scope

Let χ^g_{k,t}(n) denote the selected-outcome-polynomial SOS hierarchy in Sébastien Designolle and Máté Farkas, *k-fold unbiased measurements and maximal incompatibility*, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Section V.2, Conjecture 10 (Eq.24), Appendix F (Eqs.73–76). Let χ^g_k(n) be the actual universal generalized compatibility infimum over finite-dimensional POVMs. For k=3 let c_n be the positive zero of

    c_n^3 − 3c_n/n − 2/n^2 = 0,

and η_n=(1+c_n)/3=λ_{3,n}/3.

**Uniform theorem.** For every integer n≥5 and every t≥4,

    χ^g_{3,t}(n)=η_n.

This is a single uniform exact certificate, not a finite collection of outcome-number witnesses. Combining the independently audited n=3 theorem (t≥3), David Ganz's credited n=4 theorem (t≥3), and the elementary binary case (t≥1), proves

    lim_{t→∞} χ^g_{3,t}(n)=λ_{3,n}/3 for every n≥2.

Thus the **entire k=3 slice** of Designolle–Farkas Conjecture 10 is affirmative. More strongly, level four suffices uniformly for all n≥2. For every n for which a genuine 3-UM exists, the actual universal optimum is also χ^g_3(n)=η_n, and every 3-UM at that n is maximally incompatible. In particular the conjecture's entire named Hadamard–Clifford maximal-incompatibility consequence holds at all real Hadamard orders, including infinitely many outcome numbers. This last existence construction and its fixed-triple selected-sum upper bound are due to Designolle–Farkas, not new witness constructions by us.

The theorem does **not** solve the full Conjecture 10 for k≥4,n>2. It does not assert existence of 3-UMs at n=5,6,7 or any other unresolved order. It does not assert physical equality when there is no 3-UM. In particular the separately proved strict dimension-independent gap χ^g_3(3)>η_3 remains valid, so the selected hierarchy does not universally converge to the physical optimum (Designolle's distinct earlier arXiv:2509.10381v4 §VI.B Eq.49 question). We do not claim that level four is the first exact level at n≥5, nor an exact minimum physical dimension at all outcome counts. This is one complete triple-parameter clause of the same research dossier; no double count of individual n, synchronization PRs, or the earlier n=3 convergence counterexample.

## 1. Library-first dependencies and previous work

[Previous all-level upper bound and three-outcome theorem](https://github.com/the-omega-institute/trureturing-source-theories/blob/4a291f0ebe78014532066b434dc7c54544b820d2/docs/develop/theory/MUB_DESIGNOLLE_FARKAS_TRIPLES_SOS_HIERARCHY_GAP.md), Theorem A: every n≥3 and level t satisfies χ^g_{3,t}(n)≤η_n via the independently audited all-order positive contextual pseudo-dual, without assuming physical 3-UM existence. Theorem B establishes n=3 at level three; Theorem C proves the actual strict physical gap. The [corresponding convergence-question mapping](https://github.com/the-omega-institute/trureturing-source-theories/blob/4a291f0ebe78014532066b434dc7c54544b820d2/docs/develop/theory/MUB_DESIGNOLLE_SOS_CONVERGENCE_QUESTION_MAPPING.md) distinguishes that earlier negative result. Prior exact isolated n=5,6,7,8,12 lower certificates are recorded in [source](https://github.com/the-omega-institute/trureturing-source-theories/blob/4a291f0ebe78014532066b434dc7c54544b820d2/docs/develop/theory/MUB_DESIGNOLLE_FARKAS_N67812_EXACT.md) and [experiments](https://github.com/the-omega-institute/trureturing-experiments/tree/addc20498b5a3e7b627d26db645043b1b0bb45d2/experiments/designolle-sos-hierarchy-n67812); they are superseded as parameter-by-parameter evidence by this full uniform lower certificate. This new finite rational certificate is **not** claimed fully kernel-formalized.

Primary earlier n=4 closure: David Ganz, *Sharp universal incompatibility of three four-outcome quantum measurements*, [Hexagon 2612.00398v1](https://hexagonmath.org/pdf/2612.00398v1), Theorems 1.2–1.3 and Proposition 4.1. All credit for n=4. The original authors give only numerical SOS evidence and conjecture asymptotics in Eq.24; their Theorem 7 and Eq.16/19 give actual 3-UM constructions and individual fixed-triple values, not universal lower bounds. Bounded search at Jan1 research start included original arXiv v1, Ganz, aiXiv problem registry, AI Proof Watch, targeted searches for all-n triples and active protected PRs; no matching prior complete all-outcome triple lower proof was located. This is bounded priority, not a claim of exhaustive worldwide knowledge.

## 2. Rational parameter that exactly covers all n≥5

For n≥3 the authors' polynomial expands directly as μ_{3,n}(t)=t^{n−3}[t³−3t²+3(1−1/n)t−(1−3/n+2/n²)]. Substitution t=1+c gives the cubic stated above. Its positive zero gives a positive selected-sum root 1+c; all other cubic roots have nonpositive c or are nonreal, so this is the largest real root of μ. (The authors establish the full real-rootedness of μ independently.)

Introduce v>0 and define rational functions

    n(v)=32/[v^4(v^2+6)],       c(v)=v^2(v^2+6)/8.

Write u=v^2. Direct multiplication gives

    c^3 = u^3(u+6)^3/512,
    3c/n = 6u^3(u+6)^2/512,
    2/n^2 = u^4(u+6)^2/512,

and hence c^3=3c/n+2/n^2. Since c(v)>0 and the cubic has exactly one positive root (it decreases from a negative value on [0,1/√n], then strictly increases to infinity), this is the largest real root required by the conjecture. The function n(v) is strictly decreasing and continuous for v>0, diverges to +∞ as v→0+, and at v=49/50 satisfies exactly

    n(49/50) = 32·50^6/[49^4(49^2+6·50^2)] < 5.

The strict inequality is integer arithmetic, also checked in the replay. Therefore every integer n≥5 is represented by a unique v∈(0,49/50). We prove positive Gram matrices on the closed real interval [0,49/50]; v=0 is only a compactified parameter endpoint, not a physical finite outcome count. The congruence entries can have Laurent poles at zero, but every actual v is strictly positive.

## 3. Actual SOS construction with full outcome symmetry

Work in the algebraic unital complex *-free product of three n-outcome projective algebras, with literal generators X_i,P,Q_b,R_d, self-adjoint projections, pairwise orthogonal within a setting and complete. There are no assumptions about ranks, mutual unbiasedness, or commutativity across settings. For every selected string (a,b,d), let X=(P_a,Q_b,R_d). The first family p comprises 27 explicit real-coefficient selected-letter amplitudes of degree ≤4. The second family b_k(P,Q,R), k=0,...,37, comprises 38 explicit real-coefficient three-letter amplitudes of degree ≤4. Their coefficients are Laurent polynomials in n and ordinary polynomials in c, stored verbatim in amplitudes.json as sparse monomials [power_n,power_c,rational_coefficient]. The explicit chosen subfamilies have sizes 9,14,14,25 and indices stored in bi. No linear-independence or annihilator property of these templates is needed for correctness.

The normalized Gram certificate records five symmetric matrices M_i(v) of sizes 27,9,14,14,25, with entries explicit Q(v) rational functions in the canonical upper-triangle order. The companion congruences S_i(v) are explicit rational Laurent matrices. Define actual Gram matrices

    Z=S_0 M_0 S_0^T,        W_l=S_{l+1} M_{l+1} S_{l+1}^T (l=0,...,3).

All congruence denominators are monomials in v (up to nonzero constant); hence finite for v>0. It suffices that M_i are positive definite; singularity or invertibility of S_i is not needed. Each actual Gram is positive semidefinite by congruence. Let the selected parent G_{abd} be the average over all six setting permutations of p(X)^* Z p(X). Each term is a degree-four SOS in one selected outcome per setting, so the parent is a valid selected hierarchy element.

For fixed selected P, let b_{k,bd}=b_k(P,Q_b,R_d). Use full permutation symmetry of the other two settings. Define four amplitude families with the indicated selected subfamily of k:

    A^{00}_k = Σ_{b,d} b_{k,bd}.
    A^{01}_k = Σ_b (b_{k,b,0} − b_{k,b,1}).
    A^{10}_k = Σ_d (b_{k,0,d} − b_{k,1,d}).
    A^{11}_k = b_{k,0,0} − b_{k,0,1} − b_{k,1,0} + b_{k,1,1}.

Use independent uniform outcome permutation averaging ⟨·⟩ over S_n×S_n on Q,R. For a contrast e_0−e_1 under a uniformly random permutation σ, its covariance is

    E[(σ(e_0−e_1))_b (σ(e_0−e_1))_{b'}]
       = 2/(n−1) (δ_{bb'} − 1/n).

Indeed for b=b' the probability a particular index belongs to the two chosen slots is 2/n, whereas for b≠b' there are two opposite-signed ordered choices among n(n−1). Therefore multiplying the averaged standard contrast term by (n−1)/2 produces the literal coefficient kernel δ_{bb'}−1/n. For the two independent contrasts the factors multiply. The trivial sum has kernel 1. Set d_l=1,(n−1)/2,(n−1)/2,(n−1)^2/4, all positive for n≥5.

The two exact claimed polynomial identities are

    Σ_{a,b,d} G_{abd}=I,
    Σ_{b,d} G_{abd} − η P_a
       = Σ_{l∈{00,01,10,11}} d_l ⟨ (A^l)^* W_l A^l ⟩.

Both are checked symbolically for the single rational parameter v. The right side of the second identity is a positive linear combination of actual length-four SOS terms in the fixed selected P and all Q and R outcomes, precisely the literal allowed marginal subalgebra (Appendix F.2). Finite permutation averaging does not increase degree. The parent is setting-symmetric, so relabeling produces every marginal constraint. Thus any n≥5 represented by v gives a valid degree-four universal hierarchy parent at η.

## 4. Exact coefficient identities: formal sums, not finite samples

The standalone checker verify-coefficients.py independently expands the stored amplitudes, parent six-permutation average and four full outcome covariance kernels, reconstructs actual Gram entries by congruence, and checks every original coefficient identity in Q(v). It does not use a saved numerical solution, pivot-elimination rows, representation-theoretic ranks, or an optimizer. The original generation and a second independent explicit-amplitude reducer both have 1121 nonzero summed-word rows, 958 upper-triangle Gram variables and 28325 nonzero Laurent coefficient entries.

Here the formal canonical expression associated to a word is its unrestricted summation over the indicated outcome variables. If adjacent letters come from one setting, their product is zero unless outcome labels coincide, in which case the repeated projector collapses. Thus summing over unrestricted labels forces their equality globally and reduces to a single summed variable; for already equal labels collapse idempotently. If a summed variable occurs once, use completeness to remove it; if absent, its sum contributes n. Continue until no such reduction applies, then canonically number the remaining variables per setting in first-occurrence order. This produces a true algebraic sum for every row, with variables unrestricted, not injectively distinct. In particular we are not comparing symbolic expressions of a surrogate non-projective algebra. No independence of canonical expressions is required: **zero coefficient in every canonical expression suffices for literal equality** under the projector relations for all n. Kernel factors δ−1/n impose equality or unrestricted summation with coefficient −1/n, respectively, exactly as the averaged Gram formula requires.

The checker constructs Laurent coefficients using only rational operations and the cubic relation, then substitutes n(v),c(v) and verifies polynomial equality after clearing common denominators. Positivity separately guarantees all rational Gram denominators are nonzero on the interval, and monomial congruences are finite for v>0. The first independent original uneliminated row replay completed EXIT0 (1121/1121 exact identities, common denominator degrees 48 and 26). The portable replay independently rebuilds the rows from the explicit amplitudes rather than reading the old row table; it completed EXIT0 with all 1121 original rational identities verified.

## 5. Exact uniform Gram positivity (not pointwise numeric)

Each matrix M_i(v) is an explicitly stored symmetric rational-function matrix. For each block take a common polynomial denominator d(v), adjusted to have positive sign at zero, and let F(v)=d(v)M_i(v) be a polynomial matrix. On a rational interval [a,b] express F in the degree-m Bernstein basis, with constant real symmetric matrices C_0,...,C_m, and similarly express d in scalar degree-m Bernstein coefficients. The basis functions are nonnegative and sum to one there. If every C_j is strictly positive definite and every scalar coefficient of d is strictly positive, then F(v) is strictly positive definite and d(v)>0 throughout the entire interval, including endpoints. Hence M_i(v)>0 throughout. The checker uses exact rational affine power-to-Bernstein conversion and dyadic de Casteljau subdivision; scaling all coefficients by a common positive integer leaves their signs and definiteness unchanged. It tests each integer symmetric coefficient matrix by exact fraction-free Bareiss elimination, with strictly positive leading principal minors. Optional floating point only rejects a candidate interval to subdivide; **no floating-point value accepts positivity**. Every denominator coefficient is also checked strictly positive.

For [0,49/50], the five polynomial blocks have degrees 59,33,64,68,66. Exact accepted leaf counts 3,2,2,2,2, maximum subdivision depths 2,1,1,1,1. A total of 650 strictly positive definite integer matrix coefficients and the corresponding 650 strictly positive scalar denominator coefficients pass. Block 0 uses the leaves [0,49/100], [49/100,147/200], [147/200,49/50]; each other block uses [0,49/100] and [49/100,49/50]. The portable replay logs every actual rational leaf. These finite algebraic checks certify a continuum, not a mesh: the Bernstein convexity proof applies to every real parameter point in every certified interval. No numerical eigenvalue estimate or precision-sampling claim is used.

The stored certificate arose from exact symbolic coefficient elimination and analytic parameter normalization, followed by numerical interior search and a degree-25 fit of free rational-coordinate polynomials. This is only discovery history. The final proof requires none of this numerical process; all final rational Gram entries are explicit, and the independent identity/positivity checks completely certify them.

The hierarchy lower follows; our prior all-order contextual upper gives equality for every n≥5,t≥4 by monotonic Gram padding.

## 6. Complete k=3 slice and physical consequence

For n=3 the already audited Theorem B gives exact degree-three hierarchy. For n=4 the credited Ganz Theorem 1.3 gives exact level three. For binary n=2 there is an elementary standard SOS parent for any number k of binary PVMs: set A_x=2P_{+|x}−I, B_s=Σ_x s_x A_x for signs s∈{±1}^k. Then

    G_s=2^{−k−1}(I+B_s/√k)^2.

Every G_s is a square of an affine polynomial in the selected outcome projections. Uniform sign averaging gives Σ_s G_s=I, since average B_s=0 and average B_s²=kI. For a fixed party/setting x and sign a, summing over other signs gives (I+aA_x/√k)/2. With η=(1+1/√k)/2, the difference of this from ηP_{a|x} is (1−1/√k)(I−P_{a|x})/2, a degree-one SOS since I−P is a projection. The anticommuting Clifford measurements give selected sum upper λ_{k,2}/k=(1+1/√k)/2 (Designolle–Farkas Appendix D.2 Eq.54 and selected-sum Eq.16; for k=3 the Pauli triple suffices). This is an elementary binary bridge, not a novel separate KPI. Therefore the entire k=3 slice across every n≥2 holds, and level four suffices uniformly.

Every universal lower parent for PVMs also works for all finite POVM triples by simultaneous Naimark dilation and compression; for higher rank or any dimension there is no additional constraint. For actual 3-UMs, the prior selected-sum upper Eq.16 gives visibility ≤η_n. The all-outcome universal lower just proved gives visibility ≥η_n, hence equality. Consequently if any 3-UM of a given n exists, it realizes the actual universal minimum, and **all Hadamard–Clifford triples in the authors' Theorem 7, at every real Hadamard order, are maximally incompatible**. The existence problem and the exact physical minimum where 3-UMs are unavailable remain separate. At n=3 the previous gap theorem explicitly excludes equality of the actual physical optimum.

## 7. Reproducibility

The independently runnable files are amplitudes.json, congruence.json, gram.json.gz, verify-coefficients.py and verify-positivity.py. Python 3.12 with SymPy 1.14; NumPy 2.3 and SciPy 1.17 used only for optional numerical rejection/pre-screen in the exact Bernstein checker, never accepting positivity. Running both scripts reads exact certificate data and proves all the finite algebraic claims above. Raw JSON hash and deterministic gzip hash are listed in SHA256SUMS/manifest. No kernel verification of the full uniform finite certificate is asserted.


Independent audit reproduced the entire uneliminated coefficient checker (1,121/1,121 identities, 958 upper entries, 28,325 coefficient entries) and positivity checker (650 exact matrices and 650 denominator coefficients, full interval). The primary all-k conjecture, previously proved small-outcome cases, actual POVM optimum and existence scope were independently verified.
