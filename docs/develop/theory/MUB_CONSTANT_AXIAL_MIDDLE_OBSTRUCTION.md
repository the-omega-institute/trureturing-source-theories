# Exact constant-axial physical pair classification and global middle-Gram obstruction

Dec30 follow-up to the physical Gram curvature and anchor-only quartic reduction. This concerns the remaining sign-incoherent constant-axial magnitude chart. Uses prior actual Kramers Fourier gauges #1573/#1578, literal mixed-slope central-star family #1586, and anchor Gram pencils #1639. Quaternionic triple/quartet inverse #1647 remains separate. No unrestricted MUB6 claim.

## 1. A single physical link with source-constant axial magnitude is central-star

Take any actual pair of complex MU bases sharing the Kramers antiunitary and normalized quaternion Fourier frames I,F. Suppose it is not Fourier-equivalent, and all three AXIAL MAGNITUDES on the source side are equal. They must be strictly between zero and one: if zero, the three transverse orientations force axial on the other side by #1573, and if one, an axial source orientation already triggers that theorem. Select source unoriented line representatives with positive axial component t, and write their three complex slopes p_i. They all have the same strictly positive norm p=sqrt(1-t^2)/t. The three transported determinant conditions for existence of the target axes yield sum_i p_i conj(p_(i+1))=0, as derived directly from the literal Fourier determinant in the preceding physical note (division by source t is allowed here, and the target need not initially be mixed). Thus the three unit adjacent ratios r_i=p_(i+1)/p_i form an equilateral triangle in the unit circle. Their product telescopes to1, so their common rotating factor has cube one and the ratios are EXACTLY {1,omega,omega^2}, in some order. In particular p_i/p_0 are cube roots; exactly two slopes coincide and the third has different phase.

At target column j, the three relevant transported source transverse slopes are p_i omega^(ij), in the convention of #1578/#1579 (a sign reversal of j makes no difference to the argument). Their successive ratios r_i omega^j are again the three DISTINCT cubic roots; thus exactly two slopes coincide and the singleton is separated by omega or omega^2. A transverse target cannot be perpendicular to two distinct noncollinear transverse source directions; hence every target is also mixed. Its slope q_j is fixed by the real parts of its products with these two slopes:
 Re(v conj(q_j))=-1, Re(v omega^epsilon conj(q_j))=-1, epsilon=+/-1,
 where |v|=p. Solving the two real equations gives v conj(q_j)=-1 plus or minus i sqrt(3), in particular |q_j|=2/p. Therefore every target also has the same axial magnitude.

For completeness identify the literal central-star gauge rather than relying only on slope norms. Select one target column j and shift it to0 by the usual compensating Fourier row phases (actual ray transport). Shift the singleton source row to0 and apply a common rotation about I to make the two repeated slopes positive. Then p_1=p_2=p, p_0=p omega^epsilon. The target slopes at j=1,2 both solve the same equations with factors omega,omega^2 against p_1,p_2, giving q_1=q_2=q=2/p positive. Target j=0 solves the source slopes p,p omega^epsilon, giving q_0=q omega^(-epsilon). These are exactly the three-type4 central-star forms of #1586, with all physical ray orientations transported, not a new assignment of arbitrary packet vectors. Hence the complete row-constant magnitude chart of a non-Fourier physical pair lies in that established one-parameter family; it is not merely a one-way example.

In terms of actual squared axial components x=t^2 on source, y on target,
  x=1/(1+p^2), y=1/(1+4/p^2)=(1-x)/(1+3x).
Consequently
  x+y-2/3=3(x-1/3)^2/(1+3x)>=0,
with equality iff x=y=1/3, equivalently p=q=sqrt(2). The map y=(1-x)/(1+3x) is its own inverse on (0,1).

## 2. Balanced equality is exactly credited Diţă D0 and cannot occur in a quartet

At p=q=sqrt(2), the already derived and independently reviewed literal physical matrix in #1586 is (up to unit row/column phases and permutations) the 6x6 block matrix with diagonal block X=[[i,-1],[1,-i]] and off-diagonal block Y=[[1,1],[-1,1]], all divided by sqrt(6), or its complex conjugate. This is an actual complex Hadamard matrix, not an abstract quaternionic mass chart.

Its equivalence to Brierley and Weigert's explicit D0 in Eq.(30) of *Constructing Mutually Unbiased Bases in Dimension Six*, arXiv:0901.4051, is exact and elementary. Use the same zero-based permutation (0,1,3,4,2,5) of rows and columns of the unscaled X/Y block matrix, then dephase the first row and column. The literal fourth-root phase exponents modulo4 become
 0 0 0 0 0 0
 0 2 1 3 3 1
 0 1 2 1 3 3
 0 3 1 2 1 3
 0 3 3 1 2 1
 0 1 3 3 1 2,
which are exactly their D0 after normalization. The conjugate case is also excluded by simultaneously conjugating a hypothetical whole complex MU quartet. The primary paper §4.1, in particular its exact special D0 analysis and Table1, obtains all 120 MU vectors to {I,D0} with closed-form phases, exactly ten extra bases, and explicitly excludes a set of four MUBs containing D0. This is the appropriate credited prior restricted theorem, valid for arbitrary additional unitary complex bases. We are not claiming a new proof of that enumeration, or using numerical family-wide claims from that paper. The new contribution is the physical constant-axial pair reduction and the global use below.

Important literature boundary: although the recent review McNulty–Weigert arXiv:2410.23997 Theorem7.15 phrases a BH(6,12) no-quadruple statement, its cited Bengtsson et al. quant-ph/0610161 §5 searches both additional bases with entries restricted to roots of unity. That primary search does not by itself exclude an arbitrary complex fourth accompanying just one Butson pair. We DO NOT use that more sweeping reading. Our specific D0 equivalence and the exact primary D0 result are sufficient.

Accordingly any physical pair occurring in a hypothetical complex quartet and having row-constant axial magnitudes must have x!=1/3, y!=1/3, and strictly x+y>2/3.

## 3. Global obstruction at four anchors

Suppose a hypothetical common-Kramers complex quartet has constant axial MAGNITUDES for every one of its six pair links (constant only across the three source rows of each link; Section1 then guarantees the same for the target rows, but the constant can vary with the link and side). These are actual axial values in each pair's quaternion Fourier normalization, not assumed free scalar projections. Let x_ij be the squared constant axial component for the side of basis i relative to j. Then Section2 gives
     sum_(i=1..4) sum_(j!=i) x_ij
       = sum_(i<j)(x_ij+x_ji)>4.                       (5)
On the other hand, at the actual common middle row of each anchor i from #1639, this same sum over its three target links is exactly ||b_mid^i||^2=(n_mid^i)^T X_mid^i (X_mid^i)^T n_mid^i. In particular, if all four actual middle Hopf Gram matrices are identity (orthogonal triples of target Hopf axes in those rows), then each such sum is EXACTLY1, and the global sum is4, contradiction. More generally the subchart in which each of the four actual middle physical directions has Rayleigh value <=1 in X_mid X_mid^T is excluded. Thus (5) forces at least one anchor to have strictly larger than unit total squared axial projection in its actual middle row. This is a nontrivial global constraint in the constant-magnitude chart, complementary to the earlier coherent-sign curvature obstruction, and does not assume the row projective sign patterns agree.

The exact gap also has a quantitative version: if for every unordered link its selected source constant satisfies |x_ij-1/3|>=epsilon>0, then x_ij+x_ji>=2/3+3epsilon^2/4 since 1+3x_ij<4. Thus the global sum is at least 4+(9/2)epsilon^2, and some anchor's middle axial projection sum is at least 1+(9/8)epsilon^2. No positive uniform gap without a separation assumption is claimed.

## 4. Independent direct algebraic no-go on the equicorrelation subchart

There is also a self-contained direct argument avoiding the external D0 no-four theorem if, in addition to all six constant-axial links and all four middle Gram matrices being identity, the four intrinsic positive face discriminant magnitudes happen to be equal. The pair inequality in Section1 already forces all six x_ij=1/3 by summing the non-strict inequalities, since each middle row has total1. The exact #1639 endpoint widths then imply that the three off-diagonal increments in each fixed anchor Gram pencil are equal: each width is the same function of its common spacing ratio and the (now equal) three incident face discriminants. Since the middle matrix is identity, the high endpoint Gram has all off-diagonal entries one common g>0. Full component support from independence means g<1, so this equicorrelation Gram is positive definite.

The high row's actual signed axial projection vector b has three entries ±1/sqrt(3), hence ||b||^2=1. For a matrix G=(1-g)Id+g 11^T, the exact inverse is
 G^(-1)=1/(1-g) [Id - g/(1+2g) 11^T].
The actual physical high-row orientation is unit, so 1=b^T G^(-1)b, forcing (1^T b)^2=1+2g. The left side is either3 (all three signs equal) or1/3 (one sign differs). The right side is strictly between1 and3. Contradiction, with every possible row sign pattern covered and no external enumeration needed for this narrower direct subchart. This independent argument does not extend to arbitrary unequal face discriminants or arbitrary middle Gram matrices.

These conclusions are exact scoped physical exclusions, not an assertion that the remaining continuous shape/moment manifold is entirely empty.

## 5. Exact replay

The standalone companion dec30-mub-constant-axial-middle-replay.js uses BigInt rational/number-field arithmetic and exact fourth-root exponents. Hosted result: {"status":"PASS","assertions":2994,"pairPanels":200,"gates":1800,"balancePanels":200,"chirpCases":18,"ditaEntries":36,"eqPanels":152}. It checks 200 positive rational central-star physical pairs, all1800 actual Bloch slope gates, their reciprocal squared axial identity, all18 cubic phase chirps, the full36-entry permutation/dephasing to primary D0, and152 equicorrelation inverse/sign controls. These are exact algebraic controls on the analytic arguments above, not a proof by sampling actual quartet candidates. The primary D0 enumeration is external and explicitly credited, not reproduced here.
