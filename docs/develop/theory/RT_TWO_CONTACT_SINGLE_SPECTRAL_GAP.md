# RT: exact two-contact necessity and strict single-row spectral-dual gap

> This independent volume uses the `generic-v1` atomizer. Existing published bytes are preserved; corrections and additions belong after the final append anchor.

29 December 2026, follow-up after global rank-weighted spectral root. Library-first: protected IncidenceRecoveryCone.lean f3fdd5832553773cfcb2c706204994a12571ebd5 (rowProbability, homogeneous rowQuartic and exact finite Schmidt elimination), PPTIncidenceDual.lean fa2fcd289ca960860d28445f9e69217b94f51711 (#47802 genuine weak product-law and real PPT bounds), the preceding [global rank-weighted incidence root manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/4e4c714cdade7f60c1421038c6395d02f52fe7d9/docs/develop/theory/RT_GLOBAL_SPECTRAL_MIXED_RANK_INCIDENCE.md) ([source PR #1429](https://github.com/the-omega-institute/trureturing-source-theories/pull/1429), exact merge `4e4c714cdade7f60c1421038c6395d02f52fe7d9`) and prior exact full finite-law dual. This is a new obstruction to optimizing one q per row; no claim generic minimax itself is new or full unrestricted RT is solved. The counterexample is already in the literal mixed-rank effective incidence cone with strictly interior rational source CAP inputs. It is not an assertion that those remaining caps arise from unit private singleton commitments in an all-unit-source-budget physical network. The established finite-group/arbitrary joint CPTP incidence reduction remains written, not newly kernel-native.

## 1. General contact-cone reduction

**Theorem 1.1 (Exact contact-cone criterion for a symmetric positive gauge).**

Use physical effective B≥0, M=tJ+B, t>0 and literal physical weights Cphys_ii=n_i min(n_i,k), Cphys_ij=n_i k offdiagonal. Rows may share sources and arbitrary finite nonnegative source caps. Suppose for a candidate row there is positive h with Mij=(h_j/h_i) Sij, S symmetric entrywise positive and S−J positive semidefinite. Write product amplitudes x,y≥0 (source/destination), z_i=x_i y_i. Then exact homogeneous residual decomposes as
    Q_M(x,y)=z^T(S−J)z+
      Σ_{i<j} Sij (√(h_j/h_i) y_i x_j−√(h_i/h_j)y_j x_i)^2.
Hence full row gate automatically holds. Every nonzero normalized tight probability pair has common support (if one amplitude support differs from the other, positivity and a pair mismatch give strict residual). Pair equality then gives y_i/x_i=κ h_i for every positive coordinate, κ>0, and PSD zero gives z∈ker(S−J). Conversely every nonzero z≥0 in that kernel yields such a tight product vector, e.g. x_i=√(z_i/h_i), y_i=√(h_i z_i), with normalization handled by homogeneous scaling.

Combine with the prior exact finite-law global dual and complementary slackness. For a feasible candidate made of such rows, it is globally optimal iff one can find real completely positive L_a=Σ_l z_(a,l) z_(a,l)^T with nonnegative z factors in the local kernel of S_a−J, and nonnegative global source prices π_j, satisfying:
    N_a,ij=(h_a,i/h_a,j)L_a,ij;
    N_a,ij≤π_j Cphys_a,ij, equality on every positive B_a,ij;
    π_j(γ_j−Σ_{a,i} Cphys_a,ij B_a,ij)=0;
    Σ_a,ij N_a,ij=1.
Zero L allowed in inactive rows; the normalization rules out the entirely zero law. Necessity: represent optimal active probability pairs by unnormalized kernel factors, absorb their law weights into factors, and take common source-price multipliers as max weighted route moments from prior exact dual. Sufficiency: each factor gives an actual tight homogeneous product test, all positive allocation routes and source prices give exact complementary equality, so the weighted lower bound equals candidate t. The minimal number of distinct product contacts on a row is bounded below by rank L_a: rank-one L means every nonnegative factor proportional and, with the fixed ratio gauge, the law reduces to a single normalized product pair. This is an exact new special-face contact reduction of the earlier arbitrary-law dual. No assertion all optimizers admit this reversible gauge. Ordinary physical recovery is not required to implement the positive map itself.

## 2. Explicit rational mixed-rank cap model and exact two-contact optimum

**Theorem 2.1 (Two product contacts necessary and sufficient at the exact optimum).**

Take a single shared row k=2, n=(2,1,3), Schmidt ranks (2,1,2), own costs c=(4,1,6), cross destination costs (4,2,6). Write X=1001/1000, A2=(X−1)/(2X²+4)=500/3002001, a=√A2>0, β=2X+3/X and b=aβ. Let v=(a,−b,a), h=(1,X,X²), S=J+vv^T, t=(1+A2)/X². All entries S,M and t rational despite v involving a radical. The defining identity A2(2X²+4)=X−1 implies
    S12=S23=1−a b=(1+A2)/X,
    S13=1+A2.
(Indices 1,2,3 throughout this proof.) Set Mij=(h_j/h_i) Sij and B=M−t. Then M21=M31=M32=t; M12=M23=1+A2, M13=X²(1+A2); Mii=1+v_i². All diagonal and upper-triangular B are positive, all reverse B vanish. The exact rational caps are γ_j=Σ_i Cphys_ij B_ij. All 0<γ_j<1/20, so caps are well inside the genuine per-source budget interval; t>99/100, all six positive B_ij>1/1000. In fact caps approximately .008,.014,.032 only for orientation, not proof. All exact bounds replayed below. Full arbitrary probability-pair gate follows immediately from §1, since S−J=vv^T and all Sij>0.

Construct explicit two-atom dual. Define W_3=1, W_2=6X²/(3−2X²), W_1=W_2(6X²+3)/4. All positive, W_2>X², W_1>W_2 X²>X^4 (X²<3/2). Define scaled symmetric matrix
    T = [[W1,W2 X,X²],[W2 X,W2/2,X],[X²,X,1]],
    L_ij=2 n_i n_j T_ij,  N_ij=(h_i/h_j)L_ij, π_i=n_i W_i.
The exact kernel identity T(2,−β,3)^T=0 follows by substituting β=2X+3/X and W formulas in each of three rows. Its 1,3 principal submatrix [[W1,X²],[X²,1]] is positive definite. It is explicitly completely positive with two nonnegative vectors
    u=(√W1,(2√W1+3X²/√W1)/β,X²/√W1),
    w=(0,3√(1−X^4/W1)/β,√(1−X^4/W1)).
Indeed their outer sum has the exact same 1,3 submatrix; both share the kernel relation, hence all row-2 entries fixed and outer sum equals T. They are linearly independent. The factors z=√2 diag(n)u and √2 diag(n)w lie in ker(vv^T) because v is proportional to (1,−β,1), and are nonnegative. Each corresponds to actual tight product test by §1. N aggregates their exact quadratic product moments.

Physical price identities: diagonal Nii=Lii=π_i n_i min(n_i,k); for i<j, Tij=W_j h_j/h_i, hence N_ij=2 n_i π_j; these are exactly all active B routes and actual physical costs. Reverse i>j price dominance follows from W_1>W_2 X² and W_2>X², implying W_i h_i²> W_j h_j² for i<j after appropriate orientation of reverse bound: for active i<j, N_ji=2n_i n_j W_j (h_j/h_i)²≤2n_j π_i. Thus all routes satisfy price domination, with strict reverse slack. All physical caps tight. Normalize by the positive finite trace S_N=Σ N. This gives exact two-atom dual optimality certificate by §1: the candidate achieves the unrestricted minimum t, not merely a reversible or pairwise constrained optimum. Direct alternative proof uses summed unnormalized tight energies: ΣL=t S_N+Σπγ; every candidate at loss T has nonnegative total product residual and physical cost≤Σπγ, implying T≥t.

No single atom at this exact optimum can satisfy complementary price equality. Its tight support is nonempty, downward closed because for any source j in support, positive p_j,q_j gives strictly positive source price; each active cross j→i with i<j requires positive corresponding q_i, so i must be in support. Kernel requires both a positive and negative v coordinate; the only possibilities are {1,2} or {1,2,3}. For support {1,2}, active source-2 own and cross price equality require q1/q2=4 (destination1 cost4; own2 cost1). Gauge relation q_i∝h_i z_i then gives z1/z2=4X, but kernel requires β=2X+3/X>4X since X²<3/2. Contradiction. Full support: active column2 still gives q1/q2=4; column3 with both active cross routes gives q1/q2=4/2=2. Contradiction. Thus every optimal contact matrix L must have rank at least two (rank-one law collapses to one atom), and explicit rank-two construction proves two contacts necessary and sufficient. This already gives strict single-atom dual loss gap by compactness; the next section gives an explicit rational uniform bound.

## 3. Quantitative uniform single-product gap

**Theorem 3.1 (Uniform strict single-product dual gap exceeding $10^{-10}$).**

For any normalized probability pair p,q define x_i=√p_i, y_i=√q_i, z_i=x_i y_i, Z=Σ z. Set route price α_j=max_i q_i/Cphys_ij and single-atom dual lower value
    d(p,q)=Z²−Σ_j γ_j p_j α_j.
The difference g=t−d(p,q) splits exactly into nonnegative G=t+Σ B_ij q_i p_j−Z² (actual row gate residual) plus nonnegative resource slack Σ p_j B_ij(Cphys_ij α_j−q_i), because caps γ are exact. Suppose g≤ε=1/10^10. We derive contradiction with the following conservative rational constants.

Since G≥t−Z² and t>99/100, Z>9/10. By §1, G≥(v·z)². As a>1/100, √ε=1/100000, obtain |z1+z3−β z2|≤1/1000. Since β<6 and Z>9/10, this forces z2>1/8 (because (1+β)z2>Z−1/1000>7/8). Therefore p2,q2>1/64 as each probability≤1 and p2 q2=z2².

Active B12,B22>1/1000, so the two source-2 slack terms imply
    4α2−q1 ≤64000 ε,  α2−q2 ≤64000 ε.
Subtract to get |q1−4q2|≤320000ε=32/10^6. Hence q1−2q2>1/32−32/10^6>1/40.
If p3=0 then z3=0. If p3>0, active B13,B23>1/1000 similarly give
    4α3−q1≤1000ε/p3, 2α3−q2≤1000ε/p3.
Thus q1−2q2≤3000ε/p3, implying p3<120000ε=12/10^6 and z3<4/1000 (z3²≤p3). This bound also holds if p3=0.

Now the pair (1,2) residual in §1 equals exactly t (X y1 x2−y2 x1)^2 because S12/X=t. Therefore |X y1 x2−y2 x1|≤2√ε. Multiply by y1 and divide by y2>1/8 to get
    |z1−X(q1/q2) z2|≤16√ε.
The preceding price comparison and q2>1/64 imply |q1/q2−4|≤64*320000ε. Using X<2 and z2≤1, the triangle inequality gives
    |z1−4X z2|≤16√ε+2*64*320000ε<5/1000.
Combining kernel, z3 and this comparison yields
    (β−4X) z2 ≤ |z1+z3−β z2| + z3 + |z1−4X z2| <10/1000.
But β−4X=3/X−2X>1/2, z2>1/8, so left >1/16>10/1000. Contradiction. Thus for EVERY probability pair d(p,q)<t−1/10^10; compactness also implies the maximum is strictly below t−1/10^10.

For fixed q, the single-q spectral lower expression for one row from the preceding global spectral theorem is exactly the maximum of this d(p,q) over p. Indeed with α_j as above, rewrite the generalized Rayleigh quotient
  [ (Σ√(q_j/α_j) x_j)^2−Σγ_j x_j² ] / [Σ x_j²/α_j]
using nonnegative x (offdiagonal matrix entries nonnegative) and p_j=(x_j²/α_j)/Σ x²/α. This equals d(p,q). Therefore optimizing q cannot close the gap.

## 4. Unbounded connected cap families and arbitrary one-atom-per-row limitation

**Theorem 4.1 (Uniform one-contact-per-row gap across a connected cap family).**

Take any connected tripartite 2-regular 3-uniform incidence hypergraph, type labels per row fixed (2,1,3), k2, each actual source type j given cap 2γ_j<1. E.g. cyclic size L≥2 with rows (A_i,B_i,C_i), (A_i,B_{i+1},C_{i+1}), source incidence degree2, connected and arbitrary size. Assign the same root allocation B to every shared row, saturating each source's cap exactly. Use two root dual atoms per row equally unnormalized; route prices globally repeat by type. The summed cost inequality and exact candidate energies certify actual unrestricted effective incidence optimum t exactly for every such graph. Not merely single independent row copies.

More strongly, consider ANY dual law with at most one product atom per shared row (not necessarily the product law induced by one globally chosen spectral vector), arbitrary row weights μ_a≥0 summing one. For each physical source j, global source price is maximum over its incident row/routes and hence at least the average of the two row-specific prices μ_a p_{a,j} α_{a,j}. Thus (2γ_j) times global price ≥γ_j times those two prices summed. The global dual objective is at most Σ_a μ_a d(p_a,q_a)≤t−1/10^10 by §3, uniformly in graph size. In particular the entire optimized single-q-per-row spectral family is insufficient even allowing arbitrary row selection and weights, not just a fixed q choice. The gap is in lower-bound certificates for true optimum, distinct from earlier PPT surrogate giving an upper loss bound. General full finite-law dual remains exact.

The cap inputs in this theorem are rational and ≤1, with actual mixed-rank incidence coefficients. No claim that private singleton allocations make all original total source budgets exactly one is made. Arbitrary joint CPTP channel realization remains the already established written incidence reduction. Native coverage will distinguish the explicit scalar/finite-moment proof from the strong contact-cone and full graph statements.

## 5. Exact controls, provenance and scope

The mathematical proof and author exact Fraction replay were developed on 29 December 2026 (SGT). A separate same-family reviewer independently checked the exact root/caps, the rank-two rational CP decomposition and complete route-price equalities/inequalities, the two-contact necessity, the quantitative gap, and the connected extension, returning PASS. This is internal independent mathematical review, not external refereeing or world priority. Exact optimum is $3002501000000/3008008004001$; the rational cap vector is $(8010672668/1002669334667,7009840002167/501334667333500,8014680007002167/250667333666750000)$, all below $1/20$.

Author replay EXIT0: 13,969 literal normalized rational-amplitude product energy and gap controls including boundary supports, 1,000 independent generic symmetric-gauge energy identities, full exact rational CP kernel/factorization and dual price checks. Cyclic family $L=2$ through $100$: 10,098 shared rows, 15,147 sources, exact connectivity, degree and payoff identity. Separate reviewer replay EXIT0: exact literal LP-price and factorization identities, all quantitative constants, 3,000 arbitrary product controls, 13 connected graphs and 156 one-atom-per-row law controls. These finite checks corroborate, not replace, the universal proof. Reproducible programs are in the [exact experiments replay tree](https://github.com/the-omega-institute/trureturing-experiments/tree/d1ad6dd55154d82ea792a9398b11229574b42104/experiments/rt-two-contact-spectral-gap) ([experiments PR #4038](https://github.com/the-omega-institute/trureturing-experiments/pull/4038)), with author and independent scripts. Formal declarations, source registration and freezing are maintained by the main repository, not asserted by this manuscript.

## 追加锚（本行以下为增补区）
