# Physical axial projection curvature and exact anchor-only reduction for fixed quaternionic quartet candidates

Dec30 continuation of source #1639 (anchor-invariant discriminant and positive middle Hopf Gram) and #1647 (independent triple inverse, at most two quaternionic quartet candidates for fixed moments). Prior #1629 excludes a full common-Kramers physical fourth whenever one prior quaternionic triple has repeated row phases, hence any hypothetical common-Kramers quartet under consideration has all four quaternionic triples independent. Prior #1573 proves that any literal axial orientation in a normalized quaternion Fourier pair implies classical Fourier-family pair, excluded from arbitrary complex quartets by the credited Jaming et al. arXiv:0902.0882v2 Theorem1.4; two transverse axes on the same side also force axial. Prior #1578/#1586 analyze actual no-axial physical slope and alternative matching geometry. The present supplies an exact new physical Gram defect, an excluded coherent constant axial projection chart, and an anchor-only exact simultaneous orientation test. It does not assert exclusion of every all-independent quaternionic quartet or solve unrestricted MUB6.

## 1. Actual orientation projections and positive Gram pencil

Fix an anchor basis of a hypothetical full common-Kramers complex quartet. In actual quaternionic coordinates its three packet lines are coordinate lines and the three other line bases are D_(p^u)F. Let X_r be the real 3x3 matrix whose three columns are the unit Hopf images nu(p_r^u)=p_r^u I conj(p_r^u), one column for each external target frame u. The anchor's actual complex orientation in row r is the unoriented Bloch line with some unit representative n_r. A sign reversal of n_r swaps the two literal physical rays of this packet, which is permitted; it reverses ALL three signed projections in that row, not individual target projections independently. Define
  G_r=X_r^T X_r, b_r=X_r^T n_r.
The three entries of b_r are exactly the signed axial components of the anchor's actual packet direction in the three pair-specific normalized quaternion Fourier gauges, since left transport by conj(p_r^u) preserves real dots and sends nu(p_r^u) to I. Independent right Fourier cube-root rephasings change transverse phase only. Thus |b_(r,u)| is a physical axial magnitude, not an arbitrary auxiliary coordinate.

By #1639, in the simultaneous positive orientation label gauge the three real Gram matrices have the same sorted row order for all three relative component profiles. Write rows l,m,h (low,middle,high) in this order. For one 0<t<1,
 G_m=(1-t)G_l+tG_h, G_m positive definite,
 H=G_h-G_l has zero diagonal and strictly positive three off-diagonal entries.
Hence H invertible, det H=2 H_01 H_02 H_12>0. All G_r PSD with trace3 and X_r operator norm at most sqrt(3). The earlier written proof moreover links H off-diagonal ranges exactly to the intrinsic face discriminants delta_f>0 and shape ratio rho>0, with t=rho/(1+rho),
 det H=16 (product_f delta_f)^(1/3) (1+rho)^2/rho.
The product is over the three faces containing this anchor. These actual hypotheses are already derived for the remaining all-independent chart.

## 2. Exact physical Gram curvature inequality

Define the unique real coefficient vector v=G_m^(-1)b_m. Since X_m is square invertible, X_m v=n_m exactly, v^T G_m v=v^T b_m=1 and ||v||>=1/sqrt(3). Let
 e=b_m-[(1-t)b_l+t b_h], R_l=n_l-X_l v, R_h=n_h-X_h v.
Then by direct expanding the two squared norms,
 (1-t)||R_l||^2+t||R_h||^2
   =1-2v^T[(1-t)b_l+t b_h]+v^T G_m v
   =2 v^T e.                                                   (1)
This is an equality for literal physical orientations after any selected row signs; it is not an assumption of physically affinely varying projections.

Furthermore
 b_h-b_l-Hv=X_h^T R_h-X_l^T R_l.
The operator norm bound sqrt(3), triangle inequality and weighted Cauchy (with strictly positive weights t,1-t) give
 ||b_h-b_l-Hv||^2
 <=3/(t(1-t))*[(1-t)||R_l||^2+t||R_h||^2].
Combining with (1) proves the exact necessary inequality
              2 v^T e >= t(1-t)/3 ||b_h-b_l-Hv||^2.             (2)
In particular v^T e is nonnegative. The direction, not merely magnitude, of physical projection nonaffinity is constrained by the actual Gram pencil.

## 3. Complete affine-projection anchor subchart, and coherent constant-axial no-go

If e=0, (1) implies both endpoint residuals vanish. Thus n_r=X_r v simultaneously for all three rows. Also
 v^T G_l v=v^T G_m v=v^T G_h v=1,
 so v^T H v=0. Conversely, for any real v with v^T G_m v=1 and v^T H v=0, the three vectors n_r=X_r v are unit and their actual projections b_r=G_r v form the affine chord. This is an exact necessary and sufficient description of the affine-projection orientation subchart at ONE anchor, for given X_r. The full pairwise physical gates of course are additional constraints.

Since H has all three off-diagonal entries strictly positive and diagonal zero, v^T H v=2 sum_(i<j) H_ij v_i v_j=0 cannot hold for a same-sign vector with at least two nonzero coordinates. If a single coordinate is nonzero, v has magnitude1 there (unit column) and every n_r is plus or minus that single Hopf vector. This means a literal axial orientation relative to that target pair, forbidden in a hypothetical quartet by #1573 and the credited external Fourier-pair theorem. Thus any physical affine-projection lift must use a common coefficient vector with both positive and negative coordinates. This excludes the same-sign cone common-coefficient chart. It does not exclude arbitrary sign-changing affine coefficient vectors.

In the stronger constant signed projection chart b_l=b_m=b_h, e=0 and b_h-b_l=Hv=0; invertibility of H forces v=0, contradiction with v^T G_m v=1. Hence no actual lift can have constant signed projections to all three external Fourier gauges across the anchor's three packet rows.

The corresponding orientation-invariant correctly scoped statement is: if each of the three axial MAGNITUDES is constant across rows, AND the three row projective sign patterns of the signed axial projection vector agree, then a choice of the two actual ray labels inside each anchor packet makes b_l=b_m=b_h, which is impossible. The common projective sign pattern condition is essential. Since a hypothetical non-Fourier quartet has no axial direction and at most one transverse direction in each side of each pair, constant axial magnitudes in this chart are all strictly between zero and one. Two projective sign patterns therefore agree iff the relative signs between each pair of target components agree; reversing one packet orientation reverses all three signs, preserving these relative signs. We do NOT infer that arbitrary constant magnitudes with different relative sign patterns are excluded. Indeed this is an extra actual sign-coherence condition, not a consequence of the separate pair equations. Individual non-Fourier pair geometries with row-constant axial magnitude are nonvacuous (e.g. the block-constant mixed-slope family of prior #1586).

## 4. Explicit quantitative nonaffine obstruction in the equal-endpoints chart

Even when b_l=b_h but b_m differs, (2) gives a positive lower bound on the chord defect. Because -3Id<=H<=3Id, its singular values are <=3, and invertibility implies sigma_min(H)>=det(H)/9 (product of the three singular values is det H>0). Thus
 2||v|| ||e|| >= 2 v^T e >= t(1-t) det(H)^2 ||v||^2/243,
 and using ||v||>=1/sqrt(3) yields
 ||e|| >= t(1-t) det(H)^2/(486 sqrt(3)).
Substitute the actual determinant/shape formula from Section1 to obtain
 ||b_m-b_l|| >= [128/(243 sqrt(3))] ((1+rho)^2/rho) (product_f delta_f)^(2/3)
              >= [512/(243 sqrt(3))] (product_f delta_f)^(2/3) >0.          (3)
Here b_l=b_h and e=b_m-b_l. No uniform positive lower bound independent of the face discriminants is asserted. If axial magnitudes are row-constant but endpoint signs can be selected coherently, the middle row's different projective signs must also produce exactly this positive curvature. More explicitly, if c_u=|b_(r,u)| and b_l=b_h after endpoint sign choices, then
 2 sqrt(sum_(u whose signed middle component flips) c_u^2)=||e||
 so it is bounded below by (3), for either sign choice of the middle row, not merely required to be nonzero abstractly. This excludes the middle near-coherent chart quantitatively. It does not claim that cases with unequal endpoint projection vectors satisfy the same lower bound; in general use (2).

## 5. Exact physical anchor-only polynomial reduction for arbitrary fixed quaternionic candidate

Take a fixed actual quaternionic MU quartet candidate (for example one of the at most two from #1647 for specified face moments), with four given orthonormal quaternion line frames. For different bases X,Y and packet indices i,j define the normalized unit quaternion overlap g_(ij)^(XY)=sqrt(3) <X_i,Y_j>. Let R_g denote its real orthogonal action by conjugation on imaginary quaternions. A common-Kramers complex lift consists exactly of a unit imaginary orientation n_i^X for each packet whose actual physical gates are
 n_i^X dot R_(g_(ij)^(XY)) n_j^Y=0
for all cross-basis packet pairs. This is the actual two-by-two complex Hadamard condition, not an auxiliary scalar relaxation. We eliminate the nine nonanchor orientation lines exactly on the possible NON-FOURIER quartet chart, which is the only surviving chart by #1573.

For a chosen anchor A with three nonzero projective directions n_i (unit normalization can be postponed), define for external frame u, packet j, the three transported real vectors
 a_(uj,i)=R_(conj(g_(ij)^(Au))) n_i.
The target orientation must be perpendicular to all three.

**Rank is exactly two in a surviving physical lift.** Rank three is impossible because no nonzero target perpendicular. If rank one at a target j, use actual quaternion Fourier pair gauge and cyclic column shift so j=0; this is just row rotations and target phase transport, not a change of physical ray sets. At j=0 all three source orientation LINES would then be equal. If their common line is axial, the pair is excluded by #1573; if transverse, the three source transverse lines force a Fourier pair as already proved there. If mixed (both axial and transverse parts nonzero), then at any other Fourier column j!=0 the three rotated lines are represented by (t,z), (t,z omega^j), (t,z omega^(2j)), where t,z nonzero. Their sum is a nonzero axial vector and differences span the real transverse plane, so rank3, contradictory. Independently rescaling representatives or changing their signs never changes this rank argument. Thus each of the nine external packet lines is uniquely the perpendicular line to a rank-two real span, whenever a non-Fourier complex quartet lift exists.

### 5.1 Six exact trilinear constraints

For each u, transport the anchor directions into its quaternion Fourier row coordinate frames: write a_i=(t_i,z_i) in R I + C J. For column j the transport to that target frame rotates its transverse coordinates by omega^(ij) because conj(omega^(ij)) gives rotation by omega^(-2ij)=omega^(ij). The three-row determinant equals
 Im(omega^j F_u),  F_u= sum_(i=0)^2 t_i conj(z_(i+1)) z_(i+2),
cyclic indices. This follows by expanding the determinant along the axial column. Thus the three determinant zeros for that external basis are equivalent to the one complex trilinear equation F_u=0 (since real and imaginary parts of a complex number are determined by the imaginary parts after two distinct cubic rotations). This is valid even for transverse or axial source directions and involves no slope division. Across the three external bases it gives six real homogeneous trilinear polynomial constraints on n_0,n_1,n_2. The coefficients are actual normalized quaternionic overlaps/row coordinate rotations from the fixed candidate; the same equations can be written as the literal determinants of transported vectors, as in protected KramersBlochDeterminant.

### 5.2 Exact cross-complement gates with no target variables

For each external packet define the three cross products
 c_(uj)^(r,s)=a_(uj,r) cross a_(uj,s), 0<=r<s<=2.
Enforce the positive polynomial inequality sum_(r<s)||c_(uj)^(r,s)||^2>0 for each of the nine external packets. Given F_u=0 this is exactly rank2, and every nonzero c gives the same target projective line. Now for every unordered pair of external bases u,v, every pair of packet indices j,k, and all nine choices of cross-product pairs (r,s),(r',s'), impose
 c_(uj)^(r,s) dot R_(g_(jk)^(uv)) c_(vk)^(r',s')=0.             (4)
Each is a homogeneous real polynomial of total degree4 in the three anchor vectors. There are three external basis links, nine packet pairs per link, nine cross-product-pair choices per packet link, hence 243 quartic equations (many dependent). Zero cross products contribute zero trivially, avoiding chart choices. Alternatively on a chart with one nonzero cross product selected for each packet, just 27 quartic gates suffice.

The six trilinears, nine rank inequalities, and 243 quartics on (RP^2)^3 are exactly necessary and sufficient for reconstructing a physical common-Kramers complex lift of the fixed quartet with all these ranks two. Necessity is the above geometric derivation. Sufficiency: normalize the three anchor representatives to unit length; for each external packet choose and normalize a nonzero cross product to define its literal physical direction. All A-to-external gates then hold by perpendicularity, and all external mutual gates hold by (4). Given a unit imaginary orientation in each quaternion line, the two associated physical complex ray representatives in that line are an orthonormal Kramers pair; quaternionic orthonormality supplies orthogonality between distinct packets. Thus these actual four complex ray bases are pairwise unbiased exactly. No physical phases were discarded beyond the permitted independent ray phases/sign choices; the gate depends only on these projective lines. This eliminates nine of the twelve physical Bloch variables, reducing their real projective dimension from 24 to 6. It does not claim all fixed quaternionic candidates meet these polynomial equations.

### 5.3 Rank-two linear chart for further four-dimensional reduction

Fix any two of the anchor directions, for instance n_0,n_1. The six real trilinears are then a real 6x3 homogeneous linear system in n_2, with rows bilinear in n_0,n_1. A necessary condition is rank<=2, equivalently vanishing of all 20 maximal three-row determinants, each of bidegree(3,3). On the rank-two chart, the third axis is uniquely the cross product of any two independent coefficient rows. This substitutes a bidegree(2,2) representative into the remaining actual equations and inequalities, giving explicit finite chart equations on (RP^2)^2 rather than six real parameters. There is no false assertion that rank two holds for every partial assignment.

For any single external target u, when the two fixed anchor vectors are unit with transported axial components t_0,t_1 and transverse z_0,z_1, the part of F_u linear in the third transverse coordinate z_2 is
 t_0 conj(z_1) z_2 + t_1 z_0 conj(z_2).
As a real-linear map C->C its determinant is |t_0 conj(z_1)|^2-|t_1 z_0|^2=t_0^2-t_1^2 (unit vector norms used). Thus if these two actual axial SQUARES differ for any target u, those two real equations already have rank two in the third transverse coordinates. At a physical solution the full system has a nonzero kernel so its rank is exactly two. This proves that any physical solution in which at least one external axial magnitude varies across anchor rows belongs to one of the three rank-two charts (choose the corresponding pair of rows). The only possible exception to this cover has all three target axial square profiles constant across the anchor rows. The coherent projective-sign subchart of this exact exception is already excluded by Section3; no claim is made about all possible sign-incoherent constant-magnitude assignments or possible rank-one coefficient matrices.

### 5.4 Conditional finite degree bound

Over C each of the six trilinear equations is a hyperplane in the Segre embedding of (P^2)^3 into P^26. If their common projective intersection on this product is zero dimensional (proper intersection), the ordinary multihomogeneous intersection number is the coefficient of h0^2 h1^2 h2^2 in (h0+h1+h2)^6, namely 6!/(2!2!2!)=90. Equivalently this is the degree of the Segre product. Thus in this zero-dimensional case there are at most 90 complex projective anchor assignments, counted with multiplicity, and at most that many real anchor lines that can survive the actual quartic/rank filters. Combining with the at-most-two quaternionic candidates gives at most 180 physical lifts up to their anchor ray signs and the fixed candidate gauge, conditional on proper trilinear intersections for both candidates. This is a mathematical degree bound, not an assertion that actual fixed moment inputs have proper trilinear intersections, and not an algorithm for arbitrary symbolic real oracles. Positive-dimensional primary intersections may require the quartic constraints; no 90-bound is inferred there.

## 6. Exact arithmetic controls

Companion dec30-mub-physical-gram-curvature-replay.js runs exact BigInt rational/number-field arithmetic. Hosted result: {"status":"PASS","assertions":4629,"actualGramPanels":112,"defectCases":336,"affineCases":112,"constantCases":112,"literalPairRanks":3,"linearRankControls":100,"quarticControls":9}. It verifies 112 real rational three-row positive Gram pencils with 336 exact physical-vector defect identity/inequality tests, 112 nonvacuous mixed-sign affine-anchor controls and 112 exact constant-projection obstruction controls. These real frame controls verify the Gram algebra, not existence of a quaternionic quartet. The literal non-Fourier mixed type4 MU-pair slope example from #1579 verifies all three target ranks, harmonic determinant and actual transported physical dot gates, including possible vanishing individual cross products. A further 100 exact unit vector panels verify the transverse coefficient determinant, and nine rank-two span panels verify the all-cross-products quartic gate equivalence including zeros. The written necessity/sufficiency theorem for fixed full quaternionic candidates is analytic and does not depend on a numerical search or on asserting a candidate actually lifts.
