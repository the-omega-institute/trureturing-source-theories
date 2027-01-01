# Exact rational complete-positive exposed-face criterion for genuine Cases 7–12

## Statement and actual source
For any actual Afonin–Hildebrand–Dickinson exceptional extreme copositive S in Cases 7, 8, 9.1, 9.2, 10, 11, or 12, arbitrary positive diagonal congruence and permutation, and any rational symmetric A with <S,A>=0, the test below determines iff A admits a finite nonnegative rational Gram. It handles every actual angle chart including boundary equalities, any rank/zero/activity mask, and distinguishes real CP membership from rational Gram membership. It does not assert that every rational matrix in these faces is rationally factorable; it is a complete exact criterion, not a general CP6 or new public KPI.

Primary: Afonin, Hildebrand, Dickinson, *The extreme rays of the 6×6 copositive cone* (19 Apr 2020), §5 printed pp.21–22, lines 1824–1923, Table 1 printed p.27, https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf. Source-theories #1951 closes Cases 1–5, #1953/#1969 together close entire Case6 (file RT_CP6_HILDEBRAND_CASE6_PURE_COMPLETE.md specifically treats A16=A15=0), and #2089 gives an exact all-parameter rational criterion for Case13. Here neither Case6 nor Case13 is redelivered. Bounded org searches and exact paper searches found no Case7–12 rational criterion. The following independent compatibility classification is the actual new geometric input, and the abstract rational test works for these graphs without a cycle-angle or Laurent assumption. General rational CP interior results, Hildebrand's irreducibility/minimal-zero theorem, and prior #2089 rational subspace approach are credited.

Work first on the normalized matrices; positive rescaling S↦D S D replaces v by D^{-1} v and preserves compatibility vᵀ S w. Permutations are harmless. In all these cases the listed six minimal-zero support lines are exactly those of the primary classification. The rays below are the positive sine kernels of the literal normalized triple principal blocks; the adjacent two negative cosine angles determine the center of each triple. Pair rays are e_i+e_j. All indicated sine coefficients are strictly positive by the actual angle inequalities.

## 1. Genuine full Case 7 compatibility forest
Write the source angles a,b,c,d,e. They satisfy a≤e, a+b+c+d<π, b+c+d+e<π, all positive, and a+e≠π. In order, use center labels p=15, q=26, U=123, V=234, W=345, Z=456. Literal normalized rays:
p=(1,0,0,0,1,0), q=(0,1,0,0,0,1),
U=(sin b,sin(a+b),sin a,0,0,0),
V=(0,sin c,sin(b+c),sin b,0,0),
W=(0,0,sin d,sin(c+d),sin c,0),
Z=(0,0,0,sin e,sin(d+e),sin d).

For a short exact readout of all pair compatibilities define
K1=cos(a+b)+cos(c+d), K2=cos(b+c)+cos(d+e),
K3=cos d+cos(a+b+c), K4=cos a+cos(b+c+d),
K5=cos b+cos(c+d+e), D0=cos a−cos e.
The K's are strictly positive by the two strict source four-angle sums and cos x+cos y=2cos((x+y)/2)cos((x−y)/2). D0≥0 with equality iff a=e, since 0<a≤e<π. Direct multiplication by the source matrix and the sine addition identities give the following columns S*[p,q,U,V,W,Z], each displayed in row order:
p: (0,0,K1,0,0,D0)
q: (0,0,0,K2,D0,0)
U: (0,0,0,sin b K3,sin a K1,0)
V: (sin b K3,0,0,0,sin c K4,sin b K2)
W: (sin d K1,sin c K4,0,0,0,sin d K5)
Z: (sin d D0, sin e K2+sin(d+e) D0,sin d K5,0,0,0).
For example the second component of SZ uses sin(d+e) cos e−sin d=sin e cos(d+e). Thus the positive support of each column is fully known, and compatibility of a pair is equivalent to the other ray support avoiding that column's positive entries. The only compatible distinct pairs are qU always, and pq and pZ exactly when a=e. This is a forest, in the equality case the path U–q–p–Z plus isolated V,W. No hidden mixed triple.

Invertibility holds by primary Lemma 3.4 (below), but there is also a direct check. For a real left null vector x of the six-ray matrix, the four consecutive triple equations force x_i=(−1)^{i−1} f(t_{i−1}), f(t)=r cos t+s sin t, t_0=0 and t_i the cumulative angles. The two solutions span the recurrence because neighboring angles lie (0,π) and outer sine coefficients are nonzero. Pair equations require f(0)+f(t_4)=0 and f(a)+f(t_5)=0. Since t_4<π and t_5−a<π, the respective cosine half-difference factors are strictly positive. The resulting midpoint normals (cos(t_4/2),sin(t_4/2)) and (cos((a+t_5)/2),sin((a+t_5)/2)) are independent, since their angle difference is (a+e)/2∈(0,π). Hence r=s=0 and x=0.

## 2. Genuine full Case 8 compatibility forest
Write angles a,b,c,d,e,f. The primary conditions are all positive,
c+d≤a+f, b+c+e+f≤π, a+d<c+f,
with either b+c≠e+f, or b+c=e+f=π/2, or b+c=e+f and a+f=c+d.
Each relevant sine is positive: b+c,e+f<π from the total; a+d<c+f<π; a+b+d+e<b+c+e+f≤π gives a+b,d+e<π. Use center order p=12, U=134, V=135, W=246, X=346, Z=256.
The normalized rays are:
p=(1,1,0,0,0,0),
U=(sin a,0,sin(a+b),sin b,0,0),
V=(sin c,0,sin(b+c),0,sin b,0),
W=(0,sin d,0,sin e,0,sin(d+e)),
X=(0,0,sin d,sin(a+d),0,sin a),
Z=(0,sin f,0,0,sin e,sin(e+f)).

Define
K1=cos(a+b)+cos(d+e)>0,
K2=cos(b+c)+cos(e+f)≥0, zero iff b+c+e+f=π,
K3=cos e+cos(a+b+d)>0,
K4=cos b+cos(a+d+e)>0.
The strict signs follow from the same cosine-sum identity; K1,K3,K4 use strict a+b+d+e<π. Also c+d≤a+f and a+d<c+f give |a−c|≤f−d with f>d; equality iff c+d=a+f, since a−c<f−d. Consequently Δ=cos(a−c)−cos(d−f)≥0, equality precisely c+d=a+f (all argument magnitudes <π).
The two other needed entries are strictly positive:
L_V=−sin b cos f+sin c cos e+sin(b+c)cos(a+d)>sin c[cos e+cos(b+c+f)]≥0;
L_Z=−sin e cos c+sin f cos b+sin(e+f)cos(a+d)>sin f[cos b+cos(c+e+f)]≥0.
Both strict inequalities use cos(a+d)>cos(c+f), and then the identities sin(b+c)cos(c+f)−sin b cos f=sin c cos(b+c+f) and sin(e+f)cos(c+f)−sin e cos c=sin f cos(c+e+f). The terminal signs follow from b+c+e+f≤π.

Direct source multiplication yields columns:
p: (0,0,0,K1,K2,0)
U: (0,sin b K1,0,0,0,sin a K3)
V: (0,sin b K2,0,0,0,L_V)
W: (sin e K1,0,sin d K4,0,sin e Δ,0)
X: (sin a K3,sin d K4,0,0,L_X,0)
Z: (sin e K2,0,L_Z,sin e Δ,0,0).
Here L_X≥0 by published copositivity, and its precise value cannot affect any compatibility decision: every other ray contains row1 or row2, both strictly positive in SX. All other entries are as written. Thus U,V always compatible, W,Z iff Δ=0, p,V and p,Z iff K2=0; all other distinct pairs incompatible. The maximal graph is the path U–V–p–Z–W with X isolated. It is a forest for every actual chart, even both equalities. This explicitly handles all zero-generator combinations, not just the strict inequalities.

Invertibility of six actual minimal rays in Case8 follows directly from the primary Lemma 3.4, printed p.6 (citing Hildebrand 2014, Theorem 4.5): copositive S is irreducible with respect to PSD iff its minimal zeros span R^n. An exceptional extreme ray is PSD-irreducible: if S=P+Q, P nonzero PSD and Q copositive, extremality makes P proportional to S, contradicting exceptional S (not PSD). Hence the six genuine rays span R^6 and are independent. This applies to every actual parameter boundary and positive diagonal scaling, also Case7. No numerical determinant or generic invertibility is assumed.

## 2a. Cases 9.1, 9.2 and 10: all geometry
Primary exact §5 printed pp.21–22 lines1852–1890, Table1. Use six rays p=12, U=134, V=135, W=246 as in Case8 (same sine coefficients), and for Case9 X=346, Z=456; for Case10 X=456, Z=356. The extra normalized rays respectively are X346 as in Case8, Z456=(0,0,0,sin f,sin d,sin(d+f)); Z356=(0,0,sin f,0,sin(c+f),sin c). These are the positive sine kernels of the literal principal triples (for 456 the center is row6; for 356 the center is row5). The same primary Lemma3.4 argument applies to each six-ray genuine exceptional extreme chart.

In 9.1 and 9.2, all angles positive, b+c<π, b+c+e<π+f, a+d+f<c; additionally 9.1 has b+c+f<π+e and excludes b+c+f=e, while 9.2 has b+c+f>π+e. All a,b,c,d,e,f<π follow: c<π, a+d+f<c, b<π, and e<π+f−b−c<π. In particular a+b+d+e<π by combining strict inequalities. Let
K1=cos(a+b)+cos(d+e)>0,
K3=cos e+cos(a+b+d)>0,
K4=cos b+cos(a+d+e)>0,
K2=cos(b+c)+cos(e−f).
In 9.1, b+c+|e−f|<π implies K2>0. In 9.2, f>e and b+c+f−e>π, with b+c,f−e∈(0,π), so K2<0. Put Δ=cos(d+f)−cos(a−c)>0 (because c−a>d+f). Put H=sin d[cos(a+d+f)−cos c]>0.
The two further entries
L_V=−sin b cos f+sin c cos e+sin(b+c)cos(a+d)
>sin c[cos e+cos(b+c−f)]>0,
L_Z=sin d cos(b+c)+sin f cos(a+b)+sin(d+f)cos e
>sin(d+f)[cos(b+c−f)+cos e]>0.
For L_V compare cos(a+d)>cos(c−f) and use sin(b+c)cos(c−f)−sin b cos f=sin c cos(b+c−f). For L_Z compare cos(a+b)>cos(b+c−d−f) and use sin d cos B+sin f cos(B−d−f)=sin(d+f)cos(B−f). Final signs follow from b+c+e−f<π and b+c>f.

Direct multiplication gives S times the rays, with only differences indicated:
p: (0,0,0,K1,K2,0) in 9.1; (0,0,0,K1,0,0) in 9.2.
U: (0,sin b K1,0,0,sin b Δ,sin a K3).
V: (0,sin b K2,0,sin b Δ,0,L_V) in 9.1; same but component2 zero in 9.2.
W: (sin e K1,0,sin d K4,0,0,0) in 9.1; same but component5 −sin d K2 in 9.2.
X: (sin a K3,sin d K4,0,0,H,0).
Z: (L_Z,0,H,0,0,0) in 9.1; same but component2 −sin d K2 in 9.2.
All signs strict where indicated. Inspection of the physical ray supports gives only W–Z in 9.1, only p–V in 9.2. Thus each actual subcase has a one-edge forest.

Case10 source: all angles positive, a+b+d+e<π, c+d+f<a, b+c+f≠e. Each angle <π, and b+c+e+f<a+b+d+e<π. Hence K1 as above and K2=cos(b+c)+cos(e−f)>0, Δ=cos(d+f)−cos(a−c)>0. Put
L_U=sin a cos e−sin b cos d+sin(a+b)cos(c+f)>sin a[cos e+cos(a+b−d)]>0;
L_W=sin d cos b−sin e cos a+sin(d+e)cos(c+f)>sin d[cos b+cos(a−d−e)]>0.
Both compare cos(c+f)>cos(a−d), then apply the sine addition identity. Put L_V=sin c[cos e+cos(b+c+f)]>0 and
L_X=sin d cos(b+c)+sin f cos(a+b)+sin(d+f)cos e
>sin(d+f)[cos(a+b−d)+cos e]>0
by cos(b+c)>cos(a+b−d−f) and sin d cos(B−d−f)+sin f cos B=sin(d+f)cos(B−d). Terminal cosine sums are positive by the source strict sum bounds, including b+|a−d−e|<π. Put H=sin f[cos(c+d+f)−cos a]>0 and J=sin f[cos b+cos(c−e+f)]>0 (b+|c−e+f|<π). The literal S multiplications are
p: (0,0,0,K1,K2,0)
U: (0,sin b K1,0,0,sin b Δ,L_U)
V: (0,sin b K2,0,sin b Δ,0,L_V)
W: (sin e K1,0,L_W,0,0,0)
X: (L_X,0,H,0,0,0)
Z: (L_V,J,0,H,0,0).
Only W–X can have zero cross form; both supports avoid positive columns of the other. Every other cross form strictly positive. This closes actual Case10 graph all parameters.

## 2b. Cases 11 and 12: all geometry
Primary §5 printed p.22 lines1891–1923 and Table1, source b3/b1 rational trigonometric expressions. Both have exactly six minimal rays, independent by the same primary irreducibility lemma.

Case11: base five triple supports 123,124,136,246,346 form the cyclic sequence of consecutive triples on the ordered five physical rows (1,2,4,6,3), with adjacent negative-cosine angles b,c,e,d,a along that cycle. The base principal block is literally the strict Hildebrand five-cycle with total a+b+c+d+e<π, positive angles. Each base minimal ray is its positive sine kernel on a consecutive triple. All distinct pairs of base rays are incompatible: for each ray, at either of the two outside base rows the S-times-ray coefficient is a positive sine factor times the sum of cosines of complementary arcs of lengths three and two whose full sum is <π. This follows by the consecutive triple sine addition identity (the far entry has cos of the complementary two-angle arc, whereas the planar continuation would have −cos of the three-angle arc). Thus it is strictly positive at both outside base rows, and every different base triple has such an outside row. This is the strict five-cycle geometry from the primary source, not a generic support-only inference.

The sixth ray p125 is the positive center-2 sine ray (sin f,sin(b+f),0,0,sin b,0). Source additionally requires π−a−d−e+c−b < 2f < π−a+e+c+d−b, ensuring 0<f<π and b+f<π from the total. With u=b3=[−cos(c−f)sin d+cos(a+b+f)sin e]/sin(d+e), the actual source matrix multiplies p125 to (0,0,0,0,0,L), where
L=u sin b+sin f cos(a+d)+sin(b+f)cos(c+e)≥0
by genuine copositivity. In fact L>0: otherwise S p125=0, so p125+r136 would be a zero with positive support I={1,2,3,5,6}. A principal block S_I with a strictly positive zero is PSD, by taking arbitrary two-sided sufficiently small perturbations within I at the zero and comparing quadratic terms. Both r123 and r136 are individually zeros supported inside I, so they lie in the kernel of that PSD block and have cross form zero. This contradicts their strict base five-cycle incompatibility. Thus p125 is compatible exactly with 123 and124, which omit row6, and all other pairs involving p125 are incompatible. The actual graph is a two-edge star (and the other three rays isolated). This strict positivity is independently corroborated by the reviewer using the same support-union contradiction; no potential equality branch remains. All support generators and possible mixed pairs are accounted for.

Case12: angles a,b,c,d,e,f,g>0, a+b+d+e+g<π, d+g>c+f, d+f>c+g, c+f+g>d. These imply d>c, d+g<π, c+f<π, f<d+g−c<π. Use six rays numbered P,Q,R,U,V,W on literal supports 123,124,125,136,246,356. Their positive center-of-triple sine kernels are
P=(sin(a+b),sin a,sin b,0,0,0),
Q=(sin c,sin(b+c),0,sin b,0,0),
R=(sin d,sin(b+d),0,0,sin b,0),
U=(sin e,0,sin(a+e),0,0,sin a),
V=(0,sin f,0,sin(c+f),0,sin c),
W=(0,0,sin g,0,sin e,sin(e+g)).
The source b1 is u=[sin(e+g)cos f−sin e cos(c−d)]/sin g. Put
H=sin b[u+cos(a+b+c)]>0.
Indeed f<d+g−c and d+g−c∈(0,π) imply
u>[sin(e+g)cos(d+g−c)−sin e cos(d−c)]/sin g=cos(e+d+g−c).
The latter plus cos(a+b+c) is strictly positive by a+b+d+e+g<π. Define
K1=cos(a+b+d)+cos(e+g)>0,
K2=cos(a+b+e)+cos(c+f)>0,
K3=cos(a+e)+cos(b+c+f)>0,
K4=cos(a+e+g)+cos(b+d)>0,
K5=cos(c−d+f)−cos g>0.
The first four are by source sums (a+b+e+c+f<a+b+e+d+g<π); the last by |c−d+f|<g from d+g>c+f and c+f+g>d.
Finally
L_R=−sin b cos g+sin d cos(a+e)+sin(b+d)cos(c+f)
>sin d[cos(a+e)+cos(b+d+g)]>0;
L_W=−sin e cos d+sin g cos(a+b)+sin(e+g)cos(c+f)
>sin g[cos(a+b)+cos(e+d+g)]>0.
Both compare cos(c+f)>cos(d+g), apply sine identities, and use the strict source sum. Direct multiplication by the published S gives:
P: (0,0,0,H,sin b K1,sin a K2)
Q: (0,0,H,0,0,sin c K3)
R: (0,0,sin b K1,0,0,L_R)
U: (0,sin a K2,0,N_U,sin e K4,0)
V: (sin c K3,0,N_V,0,sin c K5,0)
W: (sin e K4,L_W,0,0,0,0).
The two unneeded entries N_U,N_V≥0 by actual copositivity; no compatibility relies on them. Every distinct pair has positive cross except Q–R: for U and V pairs use strictly positive entries in the other's support (U–V row2, U–W row5, V–W row5). Consequently the exact actual graph is the single edge Q–R. No zero-generator or parameter mask is left out.

## 3. Complete rationality test on these actual forests
For completeness, show exact extension of the algebraic mechanism of #2089. For any copositive S, if b≥0 is a zero then Sb≥0 by small positive one-coordinate perturbations and (Sb)_i=0 on supp b. Take any minimal zero supported inside supp b, subtract maximal positive multiple preserving nonnegativity, and observe bᵀSv=0; the remainder stays a zero, support strictly shrinks. Thus every zero is a nonnegative combination of these six actual minimal rays. Since each cross form is nonnegative, all distinct rays used positively within one zero must be pairwise compatible. The forests in §§1–2b contain no triangles, so every nonzero zero is one ray or a positive mixture of two rays on a compatible edge, and every such mixture is indeed a zero.

Let B=[v_i] be the six invertible normalized and physically rescaled rays. Define T=B^{-1} A B^{-T}. If A is real CP, each factor is a zero by termwise copositive nonnegativity of <S,A>; hence T is PSD, entrywise nonnegative and has offdiagonal support contained in the actual forest E. Conversely if T has these properties, its comparison matrix C (same diagonal, negated offdiagonals) is PSD by alternating-sign congruence on each bipartite component, and a nonnegative pair-supported decomposition exists: for each connected positive-offdiagonal block find h>0 with Ch≥0, then diag(h) T diag(h) is nonnegative diagonally dominant. In positive definite blocks use h=C^{-1}1; if it had a nonzero negative part h^-, multiplication of Ch=1 by (h^-)ᵀ gives a strictly negative left side (Z-matrix cross terms nonpositive, quadratic form positive), a contradiction. A zero coordinate then contradicts Ch=1. In singular blocks replace a nonzero kernel vector by coordinate absolute values, preserving zero quadratic form and hence giving another kernel vector; connectedness excludes zero coordinates. Isolated zero blocks use h=1. Expand the diagonally dominant matrix into weighted coordinate pair outer products and diagonal rays. Undo scaling and apply B. Its physical columns are actual zeros, real Gram weights allowed. Thus this is exact real membership.

For rational membership define R={i: R v_i contains a positive-on-support rational representative g_i}, and L_e=span_R(span_R(v_i,v_j)∩Q^6) on each compatible edge e. The supports of different minimal zeros are incomparable (otherwise the larger would not be minimal), so each has an exclusive row. If dim L_e=2, the entire two-ray plane is rational; intersect with the exclusive row equal to zero to get rational bases for both endpoints. Conversely if both endpoints in R, dim L_e=2. If dim L_e=1 has a positive mixed rational h_e=a_e v_i+b_e v_j (a_e,b_e>0), neither endpoint is rational (otherwise h_e and that rational endpoint already span a rational plane). If dimension zero or one without positive mixed ray, no rational positive mixture exists.

First perform the real-membership test. For every T_ij>0 on E, either both endpoints are rational (leave the entry), or require a positive mixed one-dimensional rational representative h_e; if none, reject. Let c_e=B^{-1}h_e=a_e e_i+b_e e_j, λ_e=T_ij/(a_e b_e)>0 be the forced aggregate weight on each such mixed line. Subtract T'=T−Σ λ_e c_e c_eᵀ. Accept iff T' supported on R×R and T'_RR PSD; empty R requires T'=0. Offdiagonal nonnegativity and graph support of this residual automatically hold. Necessity follows because every rational factor lies on one rational minimal ray, an allowed rational plane, or a unique positive rational mixed line; the only contributors to T_ij are factors on that edge, and removing forced line factors leaves exactly the rational-center residual.

Sufficiency must not assume λ_e or T' rational in the irrational B basis. Write g_i=s_i v_i with s_i>0, G=[g_i] on R, U_ij=T'_ij/(s_i s_j). Then A=G U Gᵀ+Σ λ_e h_e h_eᵀ. The rational matrices g_i g_iᵀ, g_i g_jᵀ+g_j g_iᵀ for rational-rational compatible edges, and h_e h_eᵀ for forced mixed edges are independent: conjugate to the B basis, where each edge matrix is the unique generator occupying its nonzero offdiagonal coordinate. Those coefficients vanish first in any linear dependence, followed by the remaining distinct nonzero diagonal generators. Since A is rational, rational Gaussian elimination gives U and λ_e rational. U is PSD, entrywise nonnegative with forest support. Apply comparison-matrix argument above over Q: nonsingular block solution h=C^{-1}1 rational; singular kernel rational basis can approximate the real strictly positive vector within the kernel, obtaining exactly rational h>0. Diagonal-dominant expansion gives nonnegative rational weighted rays; multiply by G and add forced h_e with rational weights. Each positive rational p/q is a sum of four rational squares by Lagrange (write pq as four integer squares, divide roots by q), so split each weighted ray into ordinary nonnegative rational Gram columns. This proves the iff at arbitrary width/rank.

For a prescribed algebraic exposure, rational line and plane intersections are effective: compute algebraic orthogonal complements over a real number field, expand equations in its Q-basis, and solve the resulting rational linear system. Alternatively build the explicit independent rational outer-product basis and test its rational coefficients for nonnegative weights and PSD of U, a finite rational pencil. If A is rational and an actual exposure witness is transcendental, the existence of an equivalent algebraic witness with these exact finite support and forest structures follows from real closed field quantifier elimination: require the six positive support vectors, invertibility, copositivity, <S,A>=0, and universal equality of the nonnegative zero set to the finite union of the singleton and compatible pair cones. These are first-order rational formulas; any actual real witness implies one over the real algebraic numbers, whose universal constraints extend back to R. No arbitrary transcendental oracle decidability or complexity claim. This algebraic mechanism is explicitly credited to #2089; the geometric full classes 7–12 above are new coverage.


## Coverage map and boundary
The protected sources #1951 and #1953/#1969 give affirmative factorability on Cases1–6. This dossier supplies exact rational-membership criteria for genuine Cases7–12 (including both 9 subcases), while protected #2089 supplies the complete Case13 iff (and #2023 is a genuine Case13 negative example). Cases14–19 include more than six minimal rays and cannot automatically use the independent-six-ray mechanism; their rational local-generator dependencies and possible larger compatible cliques remain distinct work. The O5 embedded order-five source has a free sixth coordinate in its zero set, and nonexceptional extreme exposures (entry-zero and PSD rank-one) and rank-deficient range faces require separate proofs; prior CP5 and rank≤3 theorems do not automatically settle these. Interior rational CP factorization has known affirmative results. Neither this criterion nor the prior combined coverage asserts rational factorability of general CP6, nor an all-CP6 classification. No additional public-open-problem KPI, new formalization claim or remote operation.

Exact added charts use x=2 arctan(1/10), with .199<x<.2 established analytically by the alternating arctan bound. Case9.1 angles (x,x,4x,x,x,x), Case9.2 (x,6x,8x,x,x,5x), Case10 (4x,x,x,x,x,x), Case11 (x,x,x,x,x,π/2), Case12 (x,x,x,2x,x,x,x). Their genuine source inequalities follow by integer multiples of x: e.g. 9.2 has b+c=14x<π, a+d+f=7x<8x, b+c+e<π+f, and b+c+f=19x>π+x (18x>π). Case11 source bounds are π−3x<π<π+x and base total5x<π. Case12 has d+g=d+f=c+f+g=3x>2x, total6x<π. The exact standalone replay is trureturing-experiments `experiments/cp6-cases7-12-full-rational-criterion/replay.py`.

Combined standalone exact Python -B replay EXIT0: 11 genuine charts (two Case7, four Case8 equality masks, both Case9 subcases, Cases10/11/12), 52 activity masks, 165 distinct minimal-ray pair cross checks and 66 minimal zero/action checks, 11 actual irrational positive diagonal rescaling/forced rational mixed-line controls, rational Gram reconstruction and forest comparison PSD. Second additional-only run EXIT0 (12 masks). After independent strict Case11 L>0 refinement, separate exact chart replay explicitly asserts strict L and confirms the two-edge graph, EXIT0. Earlier full replay had already returned this exact graph; the final strict version was independently replayed unchanged with EXIT 0. Proof does not rest on observed sample signs.