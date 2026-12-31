# Negative resolution of Yang–Qiao's balanced Fourier-minor conjecture (Eq. 49), with an infinite counterexample family

## Exact public question

Ma-Cheng Yang and Cong-Feng Qiao, Witness high-dimensional quantum steering via majorization lattice, npj Quantum Information 12:55 (9 March 2026), doi:10.1038/s41534-026-01204-3, p.7 Eq. (49), https://www.nature.com/articles/s41534-026-01204-3 . The same equations are on pp.19–20 of arXiv:2507.20950v2, https://arxiv.org/pdf/2507.20950. For two orthonormal bases with transition unitary U, Eq. (44) expresses the actual majorization quantity for L≤d as
    Ω_L = 1 + max_{I,J: |I|+|J|=L} ||U[I,J]||_{2→2}.
Eq. (48) specifies the standard normalized cyclic discrete Fourier transform as a concrete MUB transition, F_d(j,k)=exp(2πijk/d)/√d, using indices 0,...,d−1. Their explicit Conjecture Eq. (49) asserts that in the MUB setting this optimum occurs with the sizes |I|=⌊L/2⌋ and |J|=⌈L/2⌉. Their note that other inequivalent MUB transitions exist does not restrict the conjecture away from their displayed DFT. We refute it for that very DFT pair in d=8 and infinitely many d=2p (p odd prime ≥5), all with L≤d. This does not refute their general steering criterion, other conjectures about asymptotic steering thresholds, or concern the number of MUBs in dimension six.

## Support characterization of unit minor norm

For a unitary U and any I,J, let P_I,P_J be coordinate orthogonal projections. The submatrix U[I,J] is the restricted map P_I U on vectors supported on J, so its norm is at most one. It is equal to one iff some nonzero f supported within J satisfies supp(Uf)⊆I: if the norm equals one its finite-dimensional unit-sphere maximum is realized by a unit f, and equality in ||P_I U f||≤||U f||=1 forces U f to have zero coordinates outside I. Conversely such a nonzero f, after normalization, attains norm one. The equivalence refers to arbitrary complex vectors and exact support, not a restriction to rational or real coefficients.

## Elementary d=8 counterexample

Take L=6, d=8, J={0,2,4,6} and I={0,4}. The actual normalized Fourier submatrix is the constant all-ones 2×4 matrix divided by √8, with singular value √(2·4/8)=1. Thus Eq. (44) gives Ω_6=2, since no submatrix norm can exceed 1. It remains to show every 3×3 submatrix has norm strictly smaller than 1.

Suppose f is any nonzero complex vector on Z/8 with s=|supp f|≤3. Put g=F_8 f. If both parity classes of supp f are nonempty, at least one parity class contains exactly one point. For Fourier indices k and k+4, split the Fourier sum into even-index contribution a(k) and odd-index contribution b(k). Then g(k)=a(k)+b(k), g(k+4)=a(k)−b(k). If the even support is a singleton then a(k)≠0 for every k; if the odd support is a singleton then b(k)≠0 for every k. In either case at least one coordinate in every disjoint pair {k,k+4}, k=0,...,3, is nonzero. Therefore |supp g|≥4.

If all of supp f lies in one parity class, g(k+4)=g(k) or −g(k) throughout, so |supp g| is even. If |supp g|≤3, it is at most 2. But the elementary Fourier product bound is |supp f||supp g|≥8: after normalization ||f||_2=1, every |g(k)| is at most ||f||_1/√8≤√(s/8), hence 1=||g||_2²≤|supp g|·s/8. This contradicts s≤3 and |supp g|≤2. All cases show no nonzero f can have both support sizes ≤3.

By the norm characterization, every one of the 3×3 complex Fourier minors has norm <1. There are only finitely many, so their maximum is strictly below 1. Eq. (49)'s proposed balanced value is strictly below 2, differing from the true Ω_6=2. This is entirely analytic and does not depend on a numerical spectral approximation.

Additionally, the first saturation of Ω_L at 2 is exactly L=6: if L≤5, any positive integer support sizes s,t with s+t≤5 satisfy st≤6<8, impossible by the product bound. For L≥6 one can enlarge the displayed unbalanced index sets without reducing the norm. The only possible unit-norm minor shapes at L=6 are (2,4) and (4,2), as the other shapes violate the product bound or the parity proof.

## Infinite family d=2p, L=p+2 for every odd prime p≥5

The genuine Fourier MUB has an unbalanced norm-one submatrix with rows I={0,p}, columns J={0,2,...,2(p−1)}. All its entries are again 1/√(2p), so its norm is 1 and Ω_{p+2}=2.

Let f be an arbitrary nonzero complex function on Z/(2p), with s=|supp f| and t=|supp F_{2p}f|. Use the exact CRT x=p a+(p+1)b mod 2p, where a∈Z/2, b∈Z/p. With Fourier index k, its character splits as (-1)^{ka} exp(2πi [(p+1)/2] kb/p). The map k↦(k mod 2, ((p+1)/2)k mod p) is a bijection. Therefore, writing f_0(b),f_1(b) for the two input slices, the two output slices, up to the common normalization 1/√2 and row permutation, are g_+=F_p(f_0+f_1) and g_−=F_p(f_0−f_1). Supports add across the two slices on both sides.

Apply the prime-order uncertainty theorem as established by Terence Tao, An uncertainty principle for cyclic groups of prime order, Math. Res. Lett. 12 (2005), 121–127, arXiv:math/0308286, Theorem 1.1, https://arxiv.org/abs/math/0308286 : every nonzero h on Z/p satisfies |supp h|+|supp F_p h|≥p+1.

If both f_0+f_1 and f_0−f_1 are nonzero, each of their supports is a subset of supp(f_0)∪supp(f_1), whose size is at most s. Thus each of g_+,g_− has support size at least p+1−s, while each has size at least 1. Consequently
    t≥max{2,2(p+1−s)}.
If s+t≤p+2, this forces s≥p, and the fact t≥2 forces s≤p; hence s=p and t=2.

If exactly one of f_0±f_1 is zero, then f_0=±f_1, with both functions nonzero. Their common support size is an integer u≥1, and s=2u. The nonzero output slice is a nonzero constant times F_p f_0, so t≥p+1−u. Therefore s+t≥p+1+u. Under s+t≤p+2 we must have u=1, s=2 and t≥p. The same assumed bound forces t≤p, so t=p. Both f_0+f_1 and f_0−f_1 zero would contradict f≠0.

We have shown the exact sum-support lower bound s+t≥p+2, and at that threshold the only possible support sizes are (p,2) and (2,p). Each size pair is realized by the subgroup indicator or its Fourier transform. By the unit norm characterization, the first saturation Ω_L=2 occurs at L=p+2, and the only minor dimension pairs attaining saturation there are (p,2),(2,p). Larger L up to d remain saturated by enlarging the actual index sets. The balanced sizes at L=p+2 are (p+1)/2 and (p+3)/2, both strictly below p when p≥5. Neither saturation pair fits inside those balanced bounds. Every balanced minor therefore has norm strictly below one, and the maximum is <1. This proves a refutation of Eq. (49) for infinitely many prime-indexed composite quantum dimensions.

## Exact independent finite replay

The separately sealed JS replay checks every balanced complementary Fourier submatrix for d=8 and d=10 by modular rank. For a chosen input column subset J and proposed output row subset I, a vector supported simultaneously in J/I exists iff the complementary row matrix F_d[Iᶜ,J] fails full column rank. Drop the scalar 1/√d. Its minors are evaluations of polynomials with integer coefficients at the primitive complex d-th root ζ_d. If such a minor vanishes, the monic irreducible integer cyclotomic polynomial Φ_d divides it in Z[X] (polynomial division by a monic integer polynomial preserves integer coefficients). Any field specialization X↦r with Φ_d(r)=0 then makes this minor zero too. Thus finding full column rank in a split finite field proves full column rank over C. This is a one-sided algebraic certificate, not an assumption that ranks are the same in every characteristic.

For d=8 use F_17, r=2, Φ_8(X)=X^4+1, and verify all binom(8,3)^2=3,136 complementary 5×3 matrices have rank 3. For d=10 use F_31, r=15, Φ_10(X)=X^4−X^3+X²−X+1, and verify all binom(10,3)binom(10,4)=25,200 complementary 7×4 matrices have rank 4. Prime modulus, primitive root order, and cyclotomic evaluation are checked literally. The proof above does not rely on the finite replay; the d=8 proof is elementary and the d=2p proof uses the cited prime uncertainty theorem.

## Repository-first and bounded prior-work check

Searched the accessible Omega organization PR index for “Yang Qiao majorization lattice”, “2507.20950”, and “balanced submatrix MUB”: no matching PR. Scoped adjacent research in the core repository on Fourier MUBs, Hadamard constraints, majorization and uncertainty does not give this specific Eq.49 settlement based on those searches. Searched the public 2025–2026 title, exact arXiv ID and DOI, author's names with conjecture/majorization/Fourier balanced-submatrix/counterexample terms and correction/erratum searches. Found the primary March 2026 published conjecture still present, and no subsequent explicit answer. Related Fourier rank and general uncertainty literature is credited, especially Tao 2005; the unit-singular-value 2022 MathOverflow question is different (it concerns a specified contiguous Fourier submatrix and its singular-value multiplicity). The theorem is not advertised as a globally guaranteed first proof; priority search is bounded. No Lean verification, no remote modifications, and no unrelated MUB6 or steering threshold claim.


# Independent mathematical and primary-source audit: Yang–Qiao balanced Fourier minor conjecture

PASS, exact written counterexample plus independent infinite-family proof. No native Lean claim or remote changes. The finite and infinite proofs answer the SAME conjecture, one aggregate result.

Primary: Ma-Cheng Yang and Cong-Feng Qiao, Witness high-dimensional quantum steering via majorization lattice, npj Quantum Information 12, article 55 (9 March 2026), https://doi.org/10.1038/s41534-026-01204-3. Published Eq. (49) is the balanced split conjecture, with the Fourier transition matrix in Eq. (48). The authors acknowledge inequivalent MUB pairs; the standard Fourier matrix itself suffices to refute the conjecture. Corresponding arXiv:2507.20950v2 (10 March 2026), https://arxiv.org/html/2507.20950v2 lines267–285, explicitly calls it Conjecture, numbered Eq. (54), with general unrestricted maximum in Eq. (44), lines262–267. Eq. (5)–(6), lines68–73 define Ω_L as the maximum projector-sum operator norm over index subsets totaling L. For two bases and L≤d this equals 1+max σ_max(U[R,C]) over |R|+|C|=L. The conjecture restricts |R|=floor(L/2), |C|=ceil(L/2). Both witnesses below obey L≤d and use the literal Fourier pair. The actual Ω_L=2 and the balanced restricted value is strictly smaller. This invalidates the proposed shortcut, not the unrestricted formula or all steering criteria.

## Elementary independent dimension-eight proof
Let F_8 have entries ω^(rc)/sqrt(8), ω=e^(2πi/8), r,c∈Z8. F_8 is unitary by finite geometric sums. Any submatrix is a contraction: extend its input by zero outside C, apply F_8 and restrict output to R. Norm1 occurs iff some nonzero vector supported on C has transform supported on R, by unit-sphere compactness and Pythagorean equality.

For R={0,4}, C={0,2,4,6}, the 2×4 submatrix consists of 1/sqrt(8) throughout. Its largest singular value equals sqrt(2×4/8)=1, proving Ω_6=2.

For any three rows R and three columns C, the five-element complement R^c contains an arithmetic progression of length3 with unit step modulo8. Proof: both parities occur, and one parity contributes at least3 of its four possible residues. Choose b from the other parity. The two disjoint pairs {b−1,b+1} and {b−3,b+3} partition the majority parity; at least one entire pair lies in R^c. Hence three rows b−h,b,b+h occur with h=1 or3. The corresponding 3×3 matrix of F_8[R^c,C], after multiplying columns by nonzero factors, is Vandermonde with bases ω^(hc), c∈C. These are distinct because h is odd. Its determinant is a nonzero product of pairwise differences. Therefore F_8[R^c,C] is injective, ruling out simultaneous supports and norm1. Since finitely many balanced minors, their maximum is strictly <1. Independently enumerated all 56 five-subsets and found an odd-step AP in each; the analytic proof itself needs no enumeration.

## Independent infinite family d=2p, odd prime p≥5
Set L=p+2≤2p, balanced input s=(p+3)/2, output r=(p+1)/2. For unbalanced 2×p, choose rows {0,p} and every even column. All entries equal 1/sqrt(2p), so norm1 and Ω_L=2.

If any balanced block had norm1, there would be a nonzero vector with input support ≤s and output support ≤r. Under Chinese remainder relabeling Z_(2p)≅Z2×Zp, input splits into x_0,x_1: Zp→C and output comprises the two prime Fourier transforms of x_0+x_1 and x_0−x_1, up to unitary normalization and frequency permutations. This factorization follows from CRT characters; scaling by invertible residues merely permutes frequencies.
Use Tao (2005), An uncertainty principle for cyclic groups of prime order, Thm1.1, https://arxiv.org/abs/math/0308286: any nonzero prime-group function y satisfies |supp y|+|supp F_p y|≥p+1.
If both sums are nonzero, each support≤s, and summed output supports ≥2(p+1−s)=p−1>r for p≥5. If one sum is zero, x_0=±x_1, so each has support≤floor(s/2). Remaining nonzero sum has this same support, yielding output support ≥p+1−floor(s/2)>r. Both possibilities contradict balanced output. This directly proves every balanced minor has norm<1 in all these dimensions, not merely each sampled case. The d8 proof and 2p family use different obstructions; neither needs numerical singular-value estimates.

Priority: targeted searches of exact title, authors, conjecture, arXiv identifier, and balanced Fourier minor counterexample located the original published conjecture and no separate prior refutation as of Dec31 2026. Classical subgroup equality and Tao's prime support theorem are explicitly credited and no novelty is claimed for those foundations; this is a new application answering the specific public 2026 question, bounded search rather than absolute worldwide priority assertion.
