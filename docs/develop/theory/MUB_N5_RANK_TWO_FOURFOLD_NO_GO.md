# No five-outcome rank-two four-fold unbiased measurement: real quaternionic modes and the prime partition obstruction

## Scope and priority

**Theorem.** There is no algebraic 4-UM with n=5 outcomes and positive common complex rank r=2. Equivalently, no four-setting projective family of rank-two five-outcome measurements on C^10 satisfies the actual fourfold identities. This excludes the entire rank-two five-outcome slice, without any scalar-pair, Weyl, stabilizer, prescribed relative-basis or genericity assumption. It also excludes rank-two k-UM for every k≥4 at n=5 by heredity. It does **not** exclude larger even ranks, three-setting five-outcome 3-UM, or all nonbinary 4-UM. By the protected all-order algebraic/spectral equivalence it also holds in the spectral definition, subject to that established equivalence. The proof below reduces just one anchor outcome to a real common-mode chart, then eliminates every possible configuration of its four modal axis triads. No numerical search or solver status is used.

**Priority and dependencies.** A simultaneous quaternionic representation of actual rank-two fourfold measurements follows from protected source #2047 [MUB_LOCAL_CLIFFORD_FOUR_FOLD_RIGIDITY] (all n), and from protected #2157 threefold determinant balance at n≥5 even if only every triple is assumed. In particular every normalized cross-setting transition block lies in SU(2) under one common frame gauge, and the C^10 system is the faithful complexification of four quaternionic ray bases of H^5. These are prior protected results, not reproved or double-counted here. For n4, Daniel Rupawalla, [Four-outcome unbiased measurements: an arbitrary-rank algebraic obstruction and spectral rigidity](https://www.danielrupawalla.com/research/fourfold-unbiased-measurements/v2/paper.pdf), 6 Nov 2026, already publicly reports all-rank nonexistence; his theorem is restricted to four outcomes and does not establish the five-outcome claim. Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), §III.3 and §VI, constructs 3-UMs for real Hadamard orders and leaves genuinely higher-order n>2 existence open. Protected dev read at 8f33c27cc5e30445599d2a54fa109cadc5fe2e6f; #2157 source merged, #48618 native then pending; #2047 local Clifford theorem does not impose the global common real mode bases used here. The general simultaneous SVD idea is classical (Maehara–Murota, Simultaneous singular value decomposition, 2011); ordinary quaternionic SVD uses quaternionic rather than real left/right transformations. Bounded public searches on Jan2 for five-outcome fourfold rank-two no-go and common real-mode charts, and protected repository/active-PR inspection, found no matching n5 theorem. This is a complete new scoped exclusion, not a claim to have solved the authors’ unrestricted public problem or exhausted priority.

## 1. Actual pair maps and centered imaginary unitaries

Use quaternionic rank-one bases B,C,D in H^n and one unit ray A0. By right-multiplying individual B,C,D columns by unit quaternions, the overlap of A0 with every column becomes the positive real 1/√n. Let T_BC, T_CD and T_BD be the actual transition matrices (not normalized entrywise). Thus T_BC T_CD=T_BD and each is quaternionic unitary, every entry has squared norm 1/n, and each maps the uniform vector e=1/√n·1 to itself (both adjoints also do). Every incident 3-UM condition gives Re(T_{XY})_{ij}=1/n, because the two overlaps with A0 are positive real 1/√n and the real part of the actual three-edge product is 1/n². Put J=11^T, P=I−J/n and

    T_BC=J/n+X, T_CD=J/n+Z, T_BD=J/n+Y.

Then X,Z,Y have purely imaginary quaternion entries, vanish on e on both sides, are quaternionic unitaries on W=1^⊥ after real coordinate identification, and XZ=Y. In particular each has XX*=X*X=P (respectively), and each entry has squared norm (n−1)/n². The remainder of §2 applies to the restriction to the real (n−1)-dimensional W before quaternionic extension of scalars.

## 2. Real SVD lemma for a pure-imaginary quaternionic unitary

Suppose X=Σ_{p=1}³ e_p X_p with real m×m matrices X_p, e_p the standard imaginary units. Expansion of XX*=X*X=I gives

    Σ_p X_p X_p^T=Σ_p X_p^T X_p=I,
    X_p X_q^T=X_q X_p^T, X_p^T X_q=X_q^T X_p (all p,q).

Therefore D_p=[[0,X_p],[X_p^T,0]] are commuting real symmetric matrices. The sum of their squares is I. Each joint eigenvalue vector λ∈R³ has unit norm; the involution diag(I,−I) anticommutes with each D_p and bijects the λ and −λ joint eigenspaces. Choose one member of each opposite pair, and an orthonormal basis h_i=(u_i,v_i)/√2 of its joint space. Top and bottom components of joint vectors have equal norm because h_i is orthogonal to its reflected partner. Their top components are mutually orthogonal and their bottom components mutually orthogonal: for two chosen h_i,h_j, both <h_i,h_j>=δ_ij and <h_i,Jh_j>=0. Since each pair of joint spaces is included once, there are m chosen vectors; hence (u_i),(v_i) are real orthonormal bases. The eigen equations give X_p v_i=λ_{ip}u_i and X_p^T u_i=λ_{ip}v_i. Writing a_i=Σ_p λ_{ip} e_p yields X=U diag(a_i) V^T with |a_i|=1, Re(a_i)=0. The sign of a_i can be flipped by flipping one of u_i,v_i, so axis classes below are unoriented lines, not individual signs.

## 3. Genuine common real singular modes for all three pair overlaps

Apply §2 separately to X and Z: X=U diag(a_i)V^T, Z=V' diag(c_j)W^T. Let M=V^T V' real orthogonal. Since XZ=Y is pure imaginary, the real part of U^T Y W gives

    M_ij (a_i·c_j)=0.

For each unoriented axis line A among a_i, let E_A be the orthogonal projection in the common middle real W onto span of corresponding v_i; for each C among c_j let F_C project onto span of v'_j. Thus E_A F_C=0 unless A⊥C, and each family is an orthogonal decomposition of I_W. For A≠A', the only possible line C perpendicular to both is the unique line spanned by a×a'. Therefore at most one term E_A F_C E_A' can be nonzero. But their sum over C is E_A E_A'=0. It follows that every such term is zero. Each F_C is consequently block diagonal in the E_A decomposition: F_C=Σ_A E_A F_C E_A. Thus E_A and F_C commute, and the middle space admits an orthonormal basis simultaneously adapted to all their intersections, with A⊥C whenever the intersection is nonzero. This proof includes coincident axes, signed generators, higher-dimensional sectors and all exact zero overlaps: no distinct-singular-value assumption is needed.

For each resulting common real basis vector v_i, choose a unit orientation a_i of its A axis and c_i of its C axis. Since X maps each v_i in an A sector to a real orthogonal image times ±a_i, absorb each old signed choice into that real orthogonal image; hence Xv_i=u_i a_i with u_i real orthonormal across all sectors. Similarly Z* v_i=w_i (−c_i) with w_i real orthonormal, or Z w_i=v_i c_i. Thus one has **common** real basis matrices U,V,W and actual signed unit axes a_i,c_i with a_i·c_i=0, and

    X=U diag(a_i) V^T,
    Z=V diag(c_i) W^T,
    Y=U diag(b_i) W^T, b_i=a_i c_i=a_i×c_i.

Here U,V,W are n×m contrast basis matrices, m=n−1, with U^TU=I, UU^T=P and likewise. This is a simultaneous singular-mode reduction of all three actual quaternionic transition matrices, not just three separately optimized gauges. The last equality fixes chirality on every modal coordinate. Conversely any U,V,W and orthogonal axes a_i,c_i produce such imaginary centered transition unitaries and exact composition relation. Additional norm and higher-order identities still need to hold.

## 4. Exact real equations for the one-anchor chart

For physical indices j,k,l in B,C,D write the vectors x=X_jk, z=Z_kl, y=Y_jl in R³. The three pair MUB constraints are

    |x|²=|z|²=|y|²=(n−1)/n².                         (1)

Put t=1/n. For the four selected rays A0,B_j,C_k,D_l, the six cyclic terms group into three reverse pairs. Removing the two positive real overlaps with A0, the fourth identity reads Re(T_BC T_CD) + Re(T_BD T_CD*) + Re(T_BC* T_BD)=3/n². Hence

    x·y + z·y − x·z=0.                               (2)

The remaining actual triple Re((t+x)(t+z)(t−y))=1/n² expands exactly as

    t³ + t(x·y+z·y−x·z)+(x×z)·y=t².

Thus in presence of (2), it is equivalent to

    (x×z)·y=(n−1)/n³.                              (3)

In the full physical chart these conditions are necessary. They are sufficient for a single anchor ray plus three complete bases with all higher-order identities on selections using that anchor, and all triples B,C,D: take B standard quaternionic basis, C columns of T_BC, D columns of T_BD and A0=e. Composition determines T_CD, all transitions are unitary, (1) ensures MUB, incident triangle real-parts follow automatically, (2) is exactly the fourth-order condition and (3) the remaining triple. At quaternionic rank one, each reversed cycle pair compresses to twice its scalar real part and the real part of a product is cyclically invariant; therefore the same fourth identity holds with any of its four rays as compression anchor. This sufficiency does not construct any of the other n−1 rays in setting A.

In particular a rank-two actual 4-UM would yield (1)–(3) for every A anchor, simultaneously. A weak no-go with all a_i parallel follows immediately: then x entries equal ±√(n−1)/n times one unit axis, so for different rows j,j', the integer sign dot product must equal −n/(n−1) by XX*=P, impossible for n>2. The same holds for all c_i or all b_i parallel. This simple case is not the general theorem.

## 5. Tensor constraints in the common mode bases

Define symmetric real multiplication tensors

    U_{pqr}=Σ_j U_jp U_jq U_jr,
    V_{pqr}=Σ_k V_kp V_kq V_kr,
    W_{pqr}=Σ_l W_lp W_lq W_lr.

Multiplying (2) by U_jp V_kq W_lr and summing j,k,l, using the orthonormality of each contrast basis, yields for every ordered mode triple

    (a_q·b_r) U_{pqr} + (b_p·c_q) W_{pqr} − (a_p·c_r) V_{pqr}=0.   (4)

Each permutation gives another equation with the same three tensor entries due symmetry. Flatness (1) similarly implies

    Σ_{i,h}(a_i·a_h) U_{pih} V_{qih}=0,
    Σ_{i,h}(c_i·c_h) V_{pih} W_{qih}=0,
    Σ_{i,h}(b_i·b_h) U_{pih} W_{qih}=0                           (5)

for all p,q. These are exact finite constraints on shared real orthogonal mode bases and signed orthonormal axis triads. They are not claimed to be independently sufficient without (1)–(3). The tensors are not arbitrary: they are compressed coordinatewise multiplication operators for the centered regular simplex. For example with (U_p)_ij=U_{pij}, completeness gives

    [U_p,U_q]=(e_q e_p^T−e_p e_q^T)/n,
    Σ_{i,h}U_{pih}U_{qih}=(n−2)/n δ_pq,
    Σ_i U_{pii}=0,

and likewise for V,W. These identities follow by writing U_p=U^T diag(U_p-column) U, substituting UU^T=P, and expanding. For the following contradiction we need only (4) and the interpretation of these tensors as centered pointwise multiplication, not the additional identities (5).

## 6. Repeated-mode coefficient rigidity and forbidden axis colors

The common modes have signed orthonormal triads (a_i,b_i,c_i), all with the same handedness (because b_i=a_i×c_i). For each mode call the triple of **unoriented labeled axis lines** its triad group. Two modes are in the same group exactly when all three corresponding axis lines coincide; sharing any two implies sharing all three. Signs inside a group can be aligned: flipping the columns of U,V,W by signs ε_U,ε_V,ε_W changes the signs of the corresponding axes by ε_Uε_V, ε_Uε_W, ε_Vε_W, and any two of the three signs may be prescribed while preserving b=a×c. In particular one may make a_i,c_i, hence b_i, identical within a group. A common real orthogonal rotation of the U,V,W columns inside that group then leaves the three transition matrices unchanged, since the diagonal quaternionic axis entries on the group are constant. We may use such rotations freely when polarizing square relations below. No change of physical outcome indices is involved.

For modes p≠r, let R be the real 3×3 relative rotation between their signed ordered triads (a,b,c), i.e. R_{uv}=axis u of p dotted with axis v of r. Both triads have identical handedness so R∈SO(3). Applying (4) to the ordered triples (p,p,r), (p,r,p), (r,p,p) gives the linear system in the common scalar tensor entries (U_{ppr},V_{ppr},W_{ppr}):

    [ R_ab   −R_ac     0    ] [U]   [0]
    [ R_ba     0       R_bc ] [V] = [0].              (6)
    [   0    −R_ca     R_cb ] [W]   [0]

Its determinant equals R_ab R_bc R_ca + R_ac R_ba R_cb. Write the relative rotation in standard unit quaternion coordinates (w,x,y,z). The standard SO(3) formula gives, by direct expansion,

    det(6) = 16(w²x²y²+w²x²z²+w²y²z²+x²y²z²) ≥ 0.  (7)

It vanishes exactly when at most two of w,x,y,z are nonzero. Such a rotation preserves at least one of the three coordinate **lines**: a quaternion supported in {w,x} rotates about the first axis, and a pure-imaginary quaternion supported in {y,z} is a half-turn preserving that same first axis as an unoriented line; other supports follow by permutation. If only one coordinate is nonzero the conclusion also holds. Conversely, preserving any coordinate line forces the rotation to lie in one of these supports: it takes a unit axis vector to itself or its negative, so conjugation by the quaternion commutes or anticommutes with that axis. Thus if two triad groups share no corresponding axis line, det(6)>0 and all three repeated entries vanish.

For different groups which share exactly one corresponding axis line, the other two axes are mixed, so the respective off-diagonal rotation entries are nonzero. If the shared line is a, equations (6) force W_{ppr}=0; if b, V_{ppr}=0; if c, U_{ppr}=0. This holds also for the repeated index r instead of p. We call a,b,c the forbidden edge colors for tensors W,V,U respectively. If the groups share no line all tensors have zero repeated entries. This establishes all repeated-mode restrictions without assuming any generic relative rotation.

## 7. Three distinct modes along a two-color path

Suppose three modes p,q,r belong to distinct triad groups with p,q sharing one corresponding axis line and q,r sharing another. By permuting B,C,D settings we may call these colors a and b respectively. This relabeling preserves (2), with orientation changes of the imaginary pair words: swapping B and C maps (x,y,z) to (−x,z,y) with transposed outcome indices, and swapping C and D maps it to (y,x,−z). These generate every permutation of the three axis colors, together with compatible signs and the corresponding permutation of U,V,W. Thus vanishing of all three tensor entries is invariant under the relabeling. Orient axes by the sign freedoms of §6 such that a_p=a_q and b_r=b_q. Apply a common proper rotation to make the central triad (a_q,b_q,c_q)=(e1,e2,−e3). Then the triads at p and r differ from the central one by rotations about e1 and e2 respectively, say with cosines A,C and sines B,D. Here B,D are nonzero: otherwise the corresponding pair would share all three labeled axis lines and not be distinct groups. Explicitly

    a_p=e1, b_p=(0,A,B), c_p=(0,B,−A),
    a_q=e1, b_q=e2, c_q=−e3,
    a_r=(C,0,−D), b_r=e2, c_r=(−D,0,−C).

Take the three equations (4) with ordered triples (p,q,r), (q,p,r), (q,r,p). Their coefficient rows on (U_{pqr},V_{pqr},W_{pqr}) are respectively

    [ 0,   D, −B ],
    [ 0,   D,  B ],
    [−BD,  0,  0 ].

The determinant −2B²D² is nonzero. Hence

    U_{pqr}=V_{pqr}=W_{pqr}=0                         (8)

whenever their three distinct triad groups contain a two-edge path of differently colored axis-sharing edges. The endpoint groups need not be assumed nonadjacent. We derive this exact path restriction from literal centered-mode equations rather than a numerical rank test.

## 8. Prime outcome sets: closed contrast subspaces cannot coexist

Now specialize n=5, so the real contrast space W=1^⊥ has dimension 4. Form a finite simple graph whose vertices are the distinct triad groups among these four modes. Join two distinct groups with edge color a,b,or c exactly when their corresponding labeled axis line is shared; at most one such color is possible. For each tensor T∈{U,V,W}, define its allowed graph by deleting its forbidden color from §6, leaving all remaining edges. A group is **isolated for tensor T** if it has no incident permitted edge. This includes both absence of all edges and edges only of the forbidden color.

Let t_i denote the real contrast column of the mode basis associated with tensor T. The tensor T_{pqr} equals Σ_j t_p(j)t_q(j)t_r(j), the coefficient of pointwise product t_p t_q along t_r. If group G is isolated for T, all repeated coefficients T_{ppr} with p in G and r outside G vanish by §6. Because one can apply any common real column rotation inside G as above, these square identities hold for every real linear combination of the columns t_p in G. Polarization implies t_v t_w has no component along any contrast outside G for every v,w in the real span S_G of its columns. Consequently R·1+S_G is a pointwise-multiplication subalgebra of R^5 containing the constants.

More generally any unital real subalgebra E⊂R^5 consists of exactly the functions constant on the cells of a partition of its five coordinate positions. Define equivalence of positions by equality of all E functions. A generic finite real linear combination of an E basis distinguishes all equivalence classes (avoid the finitely many proper hyperplanes giving undesired equalities); interpolation in this single function yields the indicator of each class in E. Thus E is precisely the span of those indicators. Suppose E=R·1+S and F=R·1+T are two such subalgebras with nonzero, mutually orthogonal centered subspaces S,T. They each give a partition with at least two blocks. For any nonempty proper blocks A of one partition, B of the other, orthogonality of their centered indicators gives

    |A∩B|=|A| |B|/5.

This is impossible: both |A| and |B| are integers 1,...,4, neither divisible by the prime 5. Therefore, for each of the three tensor allowed graphs there can be at most **one isolated group**. Importantly, we do NOT assert that an odd number of outcomes by itself excludes an isolated mode: a two-valued contrast column can have its centered square supported on itself.

There is a further obstruction for an isolated singleton group p in tensor T. The contrast vector t_p is nonzero, has mean zero and norm one. Because its square is in span{1,t_p}, it satisfies a quadratic equation t_p²=1/5+α t_p entrywise for some real α. It takes exactly two values (not one), and both roots are nonzero (their product is −1/5). Multiplication by t_p is thus an invertible real diagonal operator on R^5. It preserves the orthogonal complement of span{1,t_p}: for any f there, <t_p f,1>=<f,t_p>=0 and <t_p f,t_p>=<f,t_p²>=0. Its restriction to this three-dimensional complement is invertible, represented in the other three contrast columns by the real symmetric matrix

    M_p=(T_{pij})_{i,j≠p}.                            (9)

It has diagonal entries zero because the outside repeated square coefficients T_{iip} vanish whenever p is isolated from group i. If any one of its three off-diagonal entries vanishes, its determinant is zero (for symmetric 3×3 zero-diagonal matrices the determinant is twice the product of the three off-diagonal entries). We will repeatedly obtain precisely this contradiction, or the stronger vanishing of the whole matrix, using (8).

## 9. Complete group graph elimination

There are 1,2,3 or 4 triad groups. All cases follow.

**One group.** All a_i parallel. The matrix X has each entry equal ±√4/5 times the same unit axis by its required flat norm. Off-diagonal real row overlap in XX*=P then requires the integer sign dot product of any two rows to equal −5/4, contradiction. (The identical argument works at every n>2 when any one axis family is parallel.)

**Two groups.** If there is one edge, choose its forbidden tensor; if no edge, choose any tensor. Both groups isolated in that allowed graph, contradicting the prime partition result in §8. Group size does not matter because within-group rotation supplies the needed polarization.

First record two geometry facts about a colored axis-sharing graph on distinct triad groups. A triangle, if present, is monochromatic. Indeed two edges of the same color imply the third of that color by transitivity of sharing the corresponding line. A rainbow triangle is impossible: after relabeling colors, suppose groups 1,2 share a, 2,3 share b, 3,1 share c. The b axis of group 2 is perpendicular both to a of group 1 and to c of group 1 (via group 3), hence equals b of group 1 as an unoriented line. Sharing a and b makes groups 1,2 identical, contradiction. In addition a fourth group not sharing the common axis of a monochromatic triangle can connect to at most one of its vertices. All triangle groups have the same a line, say, and pairwise different b lines and pairwise different c lines in a^⊥. The outside group cannot connect twice via b or twice via c without duplicate lines. If it connects via b to one and c to another, those two lines must be perpendicular; in the a^⊥ plane the only perpendicular line to c of the latter is its b line, making the two triangle groups share a,b, contradiction. If instead the outside group also shares the common a axis, all its edges to the triangle have color a.

**Three groups.** Their sizes are 2,1,1. With no edges or only one edge, an allowed graph has at least two isolated vertices. A triangle must be monochromatic, and deleting its color again isolates at least two. Thus the only remaining graph is a two-edge path of distinct colors (two adjacent same-color edges would close a monochromatic triangle). At least one endpoint group p is a singleton. Choose the forbidden tensor T for its unique incident edge. Then p is isolated. In the compressed multiplication matrix (9), entries T_{pij} with i,j in distinct other groups vanish by (8), since the three groups form a two-color path. When i,j belong to the same other group, the repeated coefficients T_{pii} vanish by isolation of p, and their vanishing for every rotation inside the other group gives T_{pij}=0 by polarization. Thus M_p is identically zero, contradiction to invertibility.

**Four groups.** Every mode is a singleton. There is no globally isolated vertex: if one were isolated in all three allowed graphs, each of the other three vertices would have to have incident edges of at least two different colors, otherwise that vertex would be isolated in some same allowed graph too. The latter three vertices would then form a triangle with adjacent different colors, contrary to the geometry fact. Disconnected graphs without globally isolated vertices consist of two separate edges, whose respective endpoints become simultaneously isolated when one edge's color is forbidden. Thus the graph is connected. It is triangle-free: a monochromatic triangle together with a fourth group either has all edges that color (if the common axis is shared), or at most one edge from the fourth group to the triangle (by the second geometry fact). In either case at least two triangle vertices have no permitted edge in the forbidden tensor.

A connected triangle-free simple graph on four vertices is a tree (a path or star) or a 4-cycle, since at most four edges are possible. If it is a tree, choose any leaf p. Its neighbor q has another neighbor r; since the graph is triangle-free, the two edges along p,q,r must have different colors (adjacent same-color edges would make p,r share that axis and create an edge). Choose the tensor T forbidding the leaf's edge color. Then p is isolated, so M_p has zero diagonal as in (9), and its off-diagonal entry T_{pqr}=0 by (8). Its determinant vanishes, contradicting invertibility. This handles both star and path and needs no extra assumptions on their other edge colors.

It remains a 4-cycle. Adjacent edges have different colors by transitivity and absence of chords. A cycle alternating between just two colors is impossible: if 1,2 and 3,4 share a, while 2,3 and 4,1 share b, the b lines of 1,2 are distinct (otherwise they share both a,b). The a lines shared by 1,2 and by 3,4 are both perpendicular to these same two distinct b lines, hence coincide. Then groups 2,3 share both a,b, contradiction. With only three possible colors, the cycle must use all three colors, one repeated on two opposite edges. Choose the tensor T forbidding this repeated color. Its allowed graph consists of two disjoint edges with the other colors; let G and H be the two pairs of modes. Every repeated coefficient T_{ppr} with p in one pair and r outside vanishes by §6 (only nonedges or forbidden edges). Every three-distinct-mode entry also vanishes by (8), since any three vertices of a four-cycle contain a two-edge path with different adjacent colors. Therefore products of any two columns within G have no contrast component outside G; the same holds for H. Both R·1+span{t_i:i∈G} and R·1+span{t_i:i∈H} are unital pointwise subalgebras with nonzero orthogonal centered subspaces. This contradicts §8's prime partition theorem.

All group graphs have been eliminated. The actual quaternionic n=5 one-anchor chart cannot satisfy even its pair flatness and fourth-order dot condition. Hence the assumed rank-two complex five-outcome 4-UM cannot exist. No second anchor or fourth-basis extension is needed. The use of the exact four-dimensional contrast space and prime cardinality 5 is essential to this proof, so no n≥6 extension or higher-rank exclusion is implied.
