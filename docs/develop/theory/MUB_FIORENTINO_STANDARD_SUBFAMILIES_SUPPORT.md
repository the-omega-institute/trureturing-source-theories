# Exact support uncertainty for every proper standard MUB subfamily in odd prime dimension

## Primary open question, scope, and prior credit
Vincenzo Fiorentino and Stefan Weigert, *Uncertainty relations for the support of quantum states*, J. Phys. A 55, 495305 (2022), DOI https://doi.org/10.1088/1751-8121/aca9a4, arXiv https://arxiv.org/pdf/2209.09817v2. Equation (31), printed p.8, defines the triple additive support inequality for three of the standard MUBs and gives 3(p+1)/2. The closing §6, printed pp.15–16, explicitly proposes investigating smaller sets including triples; preliminary results suggest no equality in (31) for p≠3. We resolve the exact sharp triple bound and simultaneously every cardinality of standard MUB subfamily.

Dongwei Li, *Sharp Total-Support Uncertainty for the Standard Complete Set of Mutually Unbiased Bases*, arXiv:2609.16030v2 (Oct 3 2026), https://arxiv.org/html/2609.16030v2, proves the complete-set case and its equality classification by a cyclotomic finite-parabola jet argument. We credit that mechanism and the complete-set result. Here we derive a stronger two-parity selected-fiber inequality directly, use it in all anchor bases to force a parity contradiction, and prove the sharp bound for arbitrary subfamilies, including the earlier explicitly stated triple problem. We do not count the complete-set case as new. The self-contained derivation below does not assume Li's conclusions (nor a conjectural generalization). Li v1 and v2 have no triple wording in indexed full text. Targeted searches for triple support uncertainty, 2p standard MUB triples, and Li/Fiorentino–Weigert returned original papers/their mirrors but no later exact triple or general subfamily settlement. Organization search for Fiorentino support MUB returned no PR. Bounded priority only.

## Theorem
Let p be an odd prime. Define the standard complete set of p+1 MUBs by the coordinate basis B_infinity=(e_x)_{x in F_p} and finite bases B_a, a in F_p, with vectors phi_{a,b}(x)=omega^(a x²+b x)/sqrt(p), b in F_p, omega=e^(2 pi i/p). For any subset J of size m, 2<=m<=p+1, of these basis labels, and any nonzero state psi,
sum_{j in J} |supp_{B_j}(psi)| >= (m−1)p−m+3.
The bound is attained for every choice of J. In particular the sharp triple sum is 2p for every odd prime; it strictly exceeds the previously stated lower bound 3(p+1)/2 for all p>=5. This concerns only subsets of the stated standard complete MUB, not general inequivalent MUBs or arbitrary orthogonal bases.

### 1. Anchor changes and attaining vectors
Multiplying state coordinates by omega^(−a x²) sends B_a to B_0, preserves B_infinity, and permutes all B_c. The inverse Fourier unitary sends B_0 to B_infinity and vice versa. For c≠0, completing the square in the Fourier transform of phi_{c,b} sends its ray to a vector of B_{−1/(4c)} with new label b/(2c): the y-dependent phase is omega^(−(b−y)²/(4c)) times a constant. The quadratic Gauss sum has magnitude sqrt(p), because the square of its modulus is sum_{h,z} omega^{c(2 h z+h²)}, with inner z sum zero unless h=0. Thus these unitaries permute the standard basis labels, with independent column phases and relabelings. For any selected basis, one can send it to the coordinate basis without changing any of the support sizes (with labels permuted).

In such a coordinate anchor choose psi=e_0−e_1. Support there is 2, and in B_a the nonzero scalar times Born amplitude equals 1−omega^(−a−b), vanishing exactly at b=−a. Thus every other basis has p−1 nonzero coordinates. For any selected subset containing that anchor the sum is exactly 2+(m−1)(p−1)=(m−1)p−m+3. This proves attainability for arbitrary J by the anchor change. When p=3, any two distinct MUB support counts sum to at least 4: if either count is 1 the other is 3, and otherwise both are at least 2. Adding these pair bounds over m members gives sum>=2m=(m−1)3−m+3. Thus p=3 is fully handled; below assume p>=5.

### 2. A selected-fiber parity lemma
Fix a coordinate support R of cardinality k, 1<=k<=p−1, and a complex state c=(c_x)_{x in R} with every c_x nonzero. For q>=1 distinct finite slopes a in U subset F_p, q=|U|, let N be the total number of zeros of
F(a,b)=sum_{x in R} c_x omega^(a x²+b x)
among fibers with a in U, b in F_p. (Sign reversal of a,b converts this to measurement amplitudes, so bounds for arbitrary slopes are unaffected.) We prove:
* if k even, N<=k+q−2;
* if k odd, N<=k+q−1, and equality can occur only if every selected fiber has an odd number of zeros.

For k=1 no zeros and both needed assertions follow. In the rest, first suppose c_x lie in K=Q(omega). Clear denominators to take c_x in Z[omega], and divide the common factor pi=1−omega repeatedly as long as all coefficients are divisible by it. This process terminates: the norm of pi is p, so unlimited division of a fixed nonzero algebraic integer is impossible. At least one residue mod pi is nonzero.

Define a ring map Z[omega] to F_p[T]/(T^{p−1}), sending omega to the truncated exponential E(T)=sum_{j=0}^{p−2} T^j/j!. It is well-defined: mod p, the relation Phi_p(X)=(X−1)^{p−1}, and E(T)−1 is divisible by T. Products of truncated exponentials obey E(sT)E(tT)=E((s+t)T), by the binomial formula in all degrees <p−1. The constant coefficient of the image is the mod-pi residue, since both send omega to 1 and Z[omega]/(1−omega) ≅ F_p. Hence at least one c_{x,0} is nonzero, writing the image of c_x as C_x(T)=sum_l c_{x,l}T^l.

In this truncated ring define jets
G(T;a,b)=sum_x C_x(T) E(T(a x²+b x))=sum_{j=0}^{p−2} H_j(a,b)T^j.
Each H_j is a polynomial of total degree <=j. Every exact zero F(alpha,beta)=0 has H_j(alpha,beta)=0 for every j, because the ring map maps the actual cyclotomic equality to zero. No converse is presumed.

The top homogeneous degree-j part of H_j is sum_x c_{x,0}(a x²+b x)^j/j!. Thus H_j identically zero forces all residue moments M_d=sum_x c_{x,0} x^d to vanish for j<=d<=2j; these are its distinct monomial coefficients times nonzero scalars in F_p. If H_0 through H_floor(k/2) were identically zero then M_0 through M_{k−1} all vanish, contradicting primitivity by invertibility of the Vandermonde on k distinct support points. Let n be the first index with H_n nonzero, and put Q_j=H_{n+j} when n+j<=p−2. We have n<=floor(k/2).

The exact differential identity ∂_b²G=T∂_a G in the truncated ring yields
∂_b² Q_0=0 and ∂_b² Q_j=∂_a Q_{j−1}.
Since all polynomial degrees are less than p, the first identity implies Q_0=A(a)+b B(a), with deg A<=n and deg B<=n−1. Subsequent identities inductively imply deg_b Q_j<=2j+1, whenever n+j<=p−2: a b term of exponent d>=2j+2 and d<p would survive twice differentiating with nonzero coefficient and violate the bound of the previous jet.

Crucial even-support refinement when B is zero: If k=2r and n=r, the vanishing jets H_0,...,H_{r−1} force moments M_0,...,M_{2r−2} zero. The coefficient of a^{r−1} b in H_r=Q_0 is M_{2r−1}/(r−1)!, because only l=0 contributes to its total degree r. Since B=0 that coefficient vanishes. Therefore M_0,...,M_{k−1} all vanish, another Vandermonde contradiction. Thus whenever B=0 one has n<=floor((k−1)/2), for either parity.

### 3. Bound each selected fiber
If B is nonzero, a fiber a=alpha without a common root of A and B has at most one zero by Q_0 (including the case B(alpha)=0,A(alpha)≠0, with zero actual zeros). At a common root let m_alpha=min(ord_alpha A,ord_alpha B), with ord 0=+infinity. Then m_alpha<=n−1 and n+m_alpha<=2n−1<=p−2, so Q_{m_alpha} exists. Iteration of the jet recurrence gives
∂_b^{2m_alpha} Q_{m_alpha}(alpha,b) = ∂_a^{m_alpha} Q_0(alpha,b)
= A^{(m_alpha)}(alpha)+b B^{(m_alpha)}(alpha),
which is nonzero by the minimal multiplicity and factorial invertibility. Hence Q_{m_alpha}(alpha,b) is a nonzero univariate polynomial of degree <=2m_alpha+1 and has at most that many actual F zeros. Summing over the q selected slopes and bounding sum of common multiplicities by deg B<=n−1 yields
N<=q+2(n−1)<=k+q−2.
This suffices for both parities, with an extra unit saving for odd k.

If B is zero, A is nonzero. A fiber can contain any zeros only at a root alpha of A. Assign its multiplicity m_alpha<=n. The even-support refinement ensures 2n<=p−3 for k<=p−1 and p odd, so n+m_alpha<=p−2 and the necessary jet exists. Iterating the same recurrence gives ∂_b^{2m_alpha} Q_{m_alpha}(alpha,b)=A^{(m_alpha)}(alpha)≠0, so at most 2m_alpha+1 zeros in that fiber. Nonroot fibers contribute zero. Sum over selected roots:
N<=2n + (# selected roots of A)<=2 floor((k−1)/2)+q.
For k even this is k+q−2. For k odd it is k+q−1. If the latter inequality is attained, every selected fiber must be a root (otherwise strict loss in the q term), and each fiber must attain 2m_alpha+1, an odd number. This proves the selected-fiber lemma for cyclotomic coefficients.

For arbitrary complex coefficients, fix the original exact zero rows in those q finite fibers and columns on R. This linear matrix has coefficients in K and a nonzero complex kernel, so also a nonzero K kernel. Choose a nonzero K vector in it, with support R' subset R of size k'<=k, then apply the cyclotomic result just proved on its actual support. All original zero rows are preserved, and the new vector may have additional zeros. Uniformly N<=k'+q−1. If k'<k then N<=k+q−2 (so the even assertion holds and the odd exceptional bound cannot be attained). If k'=k, use exactly the proved parity bounds; attainment of k+q−1 forces all original fiber zero counts to equal the new counts because every original zero was preserved and the total is already maximal. Thus their counts are all odd. This completes the general lemma, including arbitrary complex states.

### 4. Global parity contradiction
Let L=(m−1)p−m+3 and suppose a nonzero state had selected support sum S<L. Not all selected basis supports are full p, since mp>L. Choose any selected basis with support k<=p−1, move it to the coordinate anchor by Section 1, and take q=m−1 other finite slopes. Their total count of zero coefficients is N, hence
S=k+qp−N.
If k even, the selected-fiber lemma implies S>=qp−q+2=L, impossible. If k odd, the lemma gives S>=qp−q+1=L−1. Thus the integer S must equal L−1 and equality holds in the odd exceptional zero bound. Every one of the other q selected bases consequently has an odd number of zeros. Since p is odd, each such support size is EVEN; it is positive and at most p−1. There is at least one because m>=2. Move one of them instead to the coordinate anchor and invoke the even case of the lemma; it forces S>=L, contradiction. Hence S>=L. Attainment in Section 1 completes the theorem.

## Exact replay and boundaries
Companion trureturing-experiments/experiments/fiorentino-standard-mub-subfamilies/replay.js executed PASS. It directly evaluates 298,008 cyclotomic measurement amplitudes (integer residue histograms; zero iff all p coefficients equal), 8,824 actual basis profiles from two-point differences in every possible anchor for primes 3,5,7,11,13,17,19,23,29,31,37,41,43; 8,532 subset-size attainments; 384 moment-index coverage checks; 136,200 integer jet/budget cases. These controls check the exact finite formulas and are not substitutes for the all-prime analytic proof. The source's complete-set extremizer classification is credited to Li, not replicated. General arbitrary nonstandard triples and a classification of all minimizing states for proper subfamilies are not claimed.
