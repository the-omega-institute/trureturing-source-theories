# Exact rank-four CPSD field obstruction: three quadrilateral projections and one sign selector

## Theorem and scope
For every positive rational nonsquare q there is a literal rational entrywise nonnegative matrix M(q) of order 26 with BOTH real-symmetric and complex-Hermitian CPSD rank exactly FOUR. For every real subfield F⊂R, M(q) has a finite symmetric PSD Gram factorization over F iff sqrt(q)∈F. When affirmative, width four suffices; otherwise no finite width is possible. In particular, q=2 gives an explicit integer 26×26 matrix B=3600 M(2) with real/complex CPSD rank4, rational CPSD rank infinity (scale factor60 on actual factors). This improves the earlier exhibited order59/real rank40 and preceding same-cycle order35/rank6 solution using RP² torsion. Global minimal input order or real rank is NOT claimed; rank3 is still open, rank≤2 is separately handled by the audited rational Gram-Lorentz descent. This is not a CPSD closure result and not an asymmetric PSD-rank result.

Prior: protected RT_RATIONAL_CPSD_UNBOUNDED_HOLONOMY.md (#2105/#4733), RT_RATIONAL_CPSD_FOURFOLD_HOLONOMY.md, RT_CPSD_NO_FINITE_RATIONAL_GRAM.md (#2117/#4745), RATIONAL_CPSD_127_EXACT_RANK.md, RATIONAL_CPSD_59_EXACT_RANK.md supply common-support normalization, squareclass transport, triangle holonomy, circuit compression and outside-conjugate obstruction. Credit those mechanisms and the standard block projection embedding of an orthogonal matrix. The new proof replaces triangular torsion with THREE quadrilateral positive block tests on K4, forces an order-two holonomy by their simultaneous exact path composition, and uses ONE additional PSD sign selector to forbid its Galois-negative sector. The three-edge-label saturation and no-quadrilateral-complement recovery are actual all-width mathematical arguments, not unspecified labels or minimal-rank rigidity. No dependence on a higher-dimensional real spectral mixture; every real fiber has dimension one. Existing protected Duman-related fixed-order undecidability, rational field-rank and graph-Lorentz results are separate. Targeted organization/source dev and active PR search and public exact phrases rational CPSD quadrilateral/K4/field obstruction/rank4 found no matching theorem; no separately recognized public-open-problem or absolute historical-first claim.

## 1. Literal factors and integer Gram
Use vertices 1,2,3,4, all six pairs as edges. Mark the perfect matching {12,34}; assign q_e=q on marked edges and q_e=1 on all others, r_e=sqrt(q_e)>0. Choose a positive rational c by dyadic scaling until 1/4≤c²q<1; write rho=c sqrt(q), so 1/2≤rho<1. This terminates since multiplying/dividing c by2 scales c²q by4. Define
 a=(1−q c²)/(1+q c²)>0, b=2c/(1+q c²)>0.
Then a²+q b²=1, so marked magnitude beta=b sqrt(q), unmarked magnitude a form a positive cosine/sine pair (both nonzero).

All model factors are actual symmetric 4×4 real matrices. Let P_i=e_i e_i^T. On each edge e=ij, i<j, set A_e=1/5,B_e=2/5 if unmarked, and A_e=B_e=1/(1+q) if marked. All are rational, positive, 0<A_e<1, A_e≠1/2, and B_e²q_e=A_e(1−A_e). Define the two projections, supported on edge rows i,j,
 Q_e^± = [[A_e, ±B_e r_e],[±B_e r_e,1−A_e]].
Their projection property is exact (trace1, determinant0). The complement R_e^+=P_i+P_j−Q_e^+ is another projection orthogonal to Q_e^+. Observe ONLY Q_e^+, R_e^+, Q_e^- for each edge. Set D_e=(Q_e^+−Q_e^-)/2, so its offdiagonals are B_e r_e, diagonal zero.

The three cyclic quadruples are
 f1=(1,2,3,4), f2=(1,2,4,3), f3=(1,3,2,4).
For cyclic f=(v0,v1,v2,v3), use ordered bipartition L=(v0,v2), R=(v1,v3). The two diagonal-position edges v0v1 and v2v3 are marked for f1,f2, while both offdiagonal-position edges v1v2 and v3v0 are unmarked. In f3 ALL four cyclic edges are unmarked. Define
 O_f = [[d,e],[e,−d]],
 with (d,e)=(beta,a) for f1,f2, and (d,e)=(3/5,4/5) for f3.
All d,e>0 and d²+e²=1. In the ordered L,R block coordinates take
 T_f = (1/2)[[I_2,O_f^T],[O_f,I_2]].
This is a real symmetric rank-two orthogonal projection (O_f orthogonal, diagonal trace2), hence PSD. Every offdiagonal on its cycle has signed magnitude d/2 or e/2, written k_{f,e} r_e with rational k_{f,e} (one minus sign on edge v2v3); all non-cycle offdiagonals zero. Diagonal on all four vertices is1/2. NO quadrilateral complement observed.

Finally on triangle123 define Z with diagonal1, Z12=rho, Z13=Z23=3/4, zero outside these three rows. It is positive definite on that coordinate subspace: leading principal minors1,1−rho²>0, determinant
 (1−rho)(rho−1/8)>0.
Consequently Z is PSD as a four-row matrix. It is a genuine additional nonprojection selector; its complement is not included.

Canonical factor list: four P_i in order; each edge in increasing lexicographic order i<j contributes Q_e^+, R_e^+, Q_e^- in that order; three T_f in displayed order; finally Z. Count4+18+3+1=26. For every factor C_u and edge e let d_{u,i} be its diagonal entries and h_{u,e} its signed rational coefficient of r_e on that offdiagonal (zero permitted). Define the literal full matrix
 M(q)_{uv}=Tr(C_u C_v)=Σ_i d_{u,i}d_{v,i}+2 Σ_e q_e h_{u,e}h_{v,e}.
Every diagonal coefficient is rational and every edge coefficient is rational, so ALL 676 entries rational, including every overlap of two quadrilateral projections and Z. There is no trace of a path holonomy in this formula; every offdiagonal pair product is on the same physical edge and radical squares to q_e. All factors PSD, hence M entries nonnegative. Every factor has matrix entries in Q(sqrt(q)), despite any alternative square-root vector parametrization; factors are the displayed literal matrices. At q=2 the above dyadic c=1/2, a=1/3,b=2/3. Every d,h has denominator dividing60, hence B=3600 M(2) entrywise nonnegative integral.

## 2. Universal support and exact three-label edge recovery
Take any finite symmetric PSD Gram realization over a real subfield F of the actual M(q), using X_i for axes, Y_e^+, C_e^+,Y_e^- for its three edge labels, U_f for quadrilateral and Z' for selector. Equality of the Gram forces every rational linear identity of the model: squared Frobenius norm of a combination is its coefficient vector applied to the literal M, hence every vanishing combination transfers. For any PSD pair, trace product zero implies product zero (factor positive square roots), so their ranges are orthogonal.

The four axis factors X_i are nonzero orthogonal-support PSD, since their Gram squared norms are1 and cross traces0. Write V_i=range X_i, V=⊕V_i, W=Σ X_i; W positive definite on V. Each V_i has an F-basis from independent columns of X_i, its inherited real inner product has coefficients over F, and its orthogonal projection P'_i is over F by R_i(R_i^T R_i)^(-1)R_i^T. W is invertible over F on V in the inherited bases. Zero extension on the unused complement is harmless; we prove all relevant factors supported on V.

For each edge e=ij, the observed identity Y_++C_+=X_i+X_j=W_e and zero trace contact transfer. Both Y_+,C_+ are supported in V_i⊕V_j as positive summands of W_e. Their orthogonal product gives Y_+W_e=W_eY_+=Y_+²; thus Q=W_e^(-1)Y_+ is an orthogonal projection there commuting W_e. The observed identity
 Y_++Y_-=2 A_e X_i+2(1−A_e) X_j
gives support and commutation for Y_-, and its PSD implies Q≤L=2 A_e P'_i+2(1−A_e)P'_j on the pair space (L−Q=W_e^(-1)Y_- PSD by commutation). L positive definite. Note that the minus complement is NOT assumed PSD; it was not observed.

From Q≤L, L^(-1/2)Q L^(-1/2)≤I, and hence Q L^(-1)Q≤Q (the two products of L^(-1/2)Q with its adjoint have equal operator norm). Set s=A_e. Substitute L^(-1)=P'_i/(2s)+P'_j/(2(1−s)) and QP'_j Q=Q−QP'_i Q. It follows that Q P'_i Q≤sQ for s<1/2, or QP'_iQ≥sQ for s>1/2. One is strict coefficient case by construction. By exact observed trace identities
 Tr(W_e² Q P'_i Q)=Tr(Y_+ X_i)=s,   Tr(W_e²Q)=Tr(Y_+²)=1.
Thus the signed semidefinite difference above has weighted trace zero; W_e positive definite on the pair implies it is zero. So Q P'_i Q=sQ and QP'_j Q=(1−s)Q.

On range R of Q, the coordinate maps to V_i,V_j divided by √s and √(1−s) respectively are isometries onto their images. Thus Q_{ii}=s E_i and Q_{jj}=(1−s)E_j, where E_i,E_j are projections onto those images. Since Tr(W_i²)=Tr(W_j²)=1 and Tr(Y_+ X_i)=s, Tr(Y_+ X_j)=1−s, both Tr(W_i²E_i)=Tr(W_j²E_j)=1. Each positive definite W_i, W_j, and positivity of projection complements, imply E_i=I_i,E_j=I_j. Thus both diagonal blocks of Q are exactly prescribed scalar multiples of the full axis fibers. Its offdiagonal B:V_i→V_j obeys B^*B=s(1−s)I_i and BB^*=s(1−s)I_j by Q²=Q. In particular the two fibers have equal dimension and B has full range. The normalized Q'_-=L−Q now has same diagonal and opposite offdiagonal and is itself a projection. All these matrices commute W_e and all normalizations are over F on inherited coordinates.

Define D'_e=(Q−Q'_−)/2 (only edge offdiagonal). Set H_{i→j}=(D'_e)_{ji}/B_e and H_{j→i}=H_{i→j}^* (adjoints over F). Then
 H_{i→j}^* H_{i→j}=q_e I_i,  H_{i→j} H_{i→j}^*=q_e I_j.
All four fibers have equal positive dimension. Real normalized transports J_{i→j}=H_{i→j}/r_e are surjective real isometries with reverse J_{j→i}=J_{i→j}^{-1}. They need NOT be over F on marked edges; H is over F throughout. Also all J intertwine W_i,W_j. The weighted D'_e is (Y_+−Y_-)/2 and the model D_e has the same expression. Missing minus complement could be recovered by W_e−Y_-, but is not used as an observed factor.

## 3. Quadrilateral contractions force exact flatness, with no observed complement
Each model T_f satisfies the precise RATIONAL linear identity
 T_f=(1/2) Σ_i P_i + Σ_{e on cycle f}(k_{f,e}/B_e) D_e,
where k_{f,e} is its signed rational coefficient defined in §1, including minus on edge v2v3. Thus U_f is supported on V and commutes W by the inherited linear identity and edge recovery. Its normalization T'_f=W^(-1)U_f is PSD (commuting positive matrices with W positive definite) and has on the two bipartition fiber sums exactly (1/2)[[I,O'^*],[O',I]]:
 O'_{v1,v0}=d J_{v0→v1},
 O'_{v1,v2}=e J_{v2→v1},
 O'_{v3,v0}=e J_{v0→v3},
 O'_{v3,v2}=−d J_{v2→v3},
with the same positive real d,e as in the model; the irrational d on marked edges is incorporated only after the rational identity transfers. All within-bipartition offdiagonal blocks zero, all diagonal identities exact.

PSD implies O'^* O'≤I: evaluate the unscaled two-by-two block on (v,−O'v), obtaining ||v||²−||O'v||²≥0. On each of the two diagonal blocks of O'^* O' the full edge isometries and d²+e²=1 give I. Thus the PSD difference I−O'^*O' has zero diagonal blocks, hence is zero (nonnegative trace of PSD implies trace0 only for zero). Offdiagonal block (v0,v2) of O'^*O'=I gives
 d e J_{v1→v0} J_{v2→v1} − d e J_{v3→v0} J_{v2→v3}=0.
Cancel de>0 and compose on right with J_{v1→v2} J_{v0→v1}; this yields
 J_{v3→v0} J_{v2→v3} J_{v1→v2} J_{v0→v1}=I.
Hence every cyclic quadruple is genuinely flat. This derivation uses actual PSD and block labels with the SAME prescribed minus sign, not an assumed projection of candidate U_f or an unknown omitted complement. In fact T'_f is also an orthogonal projection afterwards.

## 4. Three explicit cycle equations give an involution, despite irrational star gauge
For i>1 let G_i=J_{1→i} and G_1=I. Identify all real fibers with V_1 by these isometries, so J^0_{ij}=G_j^(-1) J_{i→j} G_i and all star transports identity. This gauge is used over R only: in particular G_2 across marked12 may NOT be over F. Set A=J^0_{23}, B=J^0_{24}, C=J^0_{34} (these names are operators, not the rational edge scalars). The flat relations for the three cycles give exactly
 1234: C A=I,
 1243: C^(-1) B=I,
 1324: B A^(-1)=I.
Thus A=B=C=A^(-1), and A²=I. All are orthogonal, so A self-adjoint as well. The actual loop is A=G_3^(-1) J_{2→3} G_2 = J_{3→1} J_{2→3} J_{1→2}. Since exactly edge12 marked on this loop,
 H_{3→1} H_{2→3} H_{1→2}=sqrt(q) A.
THIS product of actual H maps is over F on V_1, independently of the star gauge. No rational-gauge assumption.

## 5. One PSD sign selector excludes the negative sector
The actual model identity is rational:
 Z=P_1+P_2+P_3+(c/B_12)D_12+(3/(4B_13))D_13+(3/(4B_23))D_23.
Thus it transfers, so Z' supported on V and commuting W, and normalized W^(-1)Z' PSD. In the star gauge on fibers1,2,3 this has diagonal identities, offdiagonal block12 rho I, block13 (3/4)I, block23 (3/4)A, with the corresponding adjoints.

We give a direct exact witness avoiding any spectral theorem. For arbitrary y∈V_1 write v=y−A y. Since A²=I, A v=−v. Test PSD of the normalized selector on the explicit vector (v,−v,−3v/2) in these three fibers. The resulting quadratic form is
 (1+1+9/4)||v||² −2 rho ||v||² −(9/4)||v||² −(9/4)||v||²
 = (−1/4−2rho)||v||².
Because rho>0 and the selector is PSD, v=0. Thus A=I identically. By §4 the actual over-F loop H_{3→1} H_{2→3} H_{1→2} equals sqrt(q) I on the nonzero V_1. In any F-basis its diagonal entry is sqrt(q), so sqrt(q)∈F. This contradiction when F does not contain the field excludes EVERY finite dimension, not only four.

Conversely all original matrices explicitly have entries in Q(sqrt q) and are PSD of size4. The rank lower4 follows solely from the four observed nonzero orthogonal axis factors; their ranges have dimension≥1 and are pairwise orthogonal. This applies over real symmetric and complex Hermitian PSD factorizations (the same zero trace argument), so both ranks exactly4. If using Gaussian-rational Hermitian factors, the entire proof applies with complex Hilbert adjoint and complex bases over F(i), and sqrt(q) real in F(i) implies sqrt(q)∈F. Alternatively standard rational realification with two scalar copies scaled1/2 preserves unnormalized trace Gram. For B=3600M(2), multiply/divide factors by60 preserves every rank and field criterion. No global minimal real rank or input order claimed.

## 6. Evidence and reproducibility
The companion standard-library exact Fraction arithmetic replay materializes all 26 actual model matrices over Q(sqrt q), independent diagonal/edge Gram and trace-product checks for all entries, literal edge projection/complement identities, 3-label saturation equalities, each actual rank-two quadrilateral projection and its rational combination, all zero trace axis/edge contacts, all rational linear identity zero squared norms, and exact positive/negative selector with the explicit negative vector. It verifies the three star-cycle equations as free-group words and their involution reduction; analytical arbitrary-width proof above uses no numerical search. At q=2 the replay emits the entire canonical integer26×26 CSV (rows of decimal integers separated by commas, newline after every row); exact file checksum below. All-width and all-field statements are written theorem, not extrapolation from examples. No Lean claim in this dossier.

Untouched local replay EXIT0 at q=2,3,5,1/2,7/3,11,17/19,123/7: 200 actual projection matrices; 2808 upper Gram entries (351 each); 128 literal rational linear identities (16 each); 96 required zero contacts (12 each); 48 initial edge saturation panels; 24 exact quadrilateral contractions; selector determinant and explicit negative-vector checks at all eight nonsquares. Canonical integer26×26 CSV at q=2 SHA256 05dfb935c2da8d8763653ec9c5d228888645fc52a222a3284f4774969ba20b1d, 275 nonzero upper entries, max22500. The actual CSV is archived alongside this proof. All proofs written-level, not a kernel-checked global CPSD settlement.
