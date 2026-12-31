# Rank-four rational CP obstruction at order eight

**Theorem.** A strictly entrywise-positive integer matrix of order 8 and rank 4 has a six-column real nonnegative Gram factorization but no rational nonnegative Gram factorization at any finite width. Its real cp-rank is exactly 6. Hence the current joint order–rank bound is **6≤n_min(rank4)≤8**. This improves and supersedes the preceding order32, order12, and order9 constructions. It is a refinement of the previously solved minimum-rank problem, not another public first-solve KPI.

This construction makes four supporting facet normals shared among six irrational contact planes (one in the first family and a chain of three in the second family), and proves copositivity for the exact resulting eight-facet rational cone. All moment coefficients below are determined by explicit exact rational data, with no floating-point or unproved existence step.

## 1. Six exact atoms and split quadratic form

Let t=√2, K=Q(t), σ(t)=−t. Use the four-dimensional quadratic form q(x)=−2t(x₁x₃+x₂x₄)−x₁x₄+x₂x₃, and polarization p(x,y)=q(x+y)−q(x)−q(y). Equivalently q is the 2×2 arrangement determinant of Mx for the invertible block matrix M=diag([[1,−t],[t,1]],[[1,t],[−t,1]]), so its inertia is exactly (2,2).

Define b(u,v)=(1+t v,v−t,u(1−t v),u(t+v)) and take the six literal pairs:
```
 u                        v
-20027t/1479             -10/9
-28t/3                   -6249/21715
1/14                     -7+5t
1037/2030                (-592729+751825t)/882697
1050481/226142           (46430322713+84842097965t)/110637192241
656550625/60832198       (13080488312627729+14264077720365625t)/15356713578382303
```
Put b_i=b(u_i,v_i). All q(b_i)=0, all p(b_i,b_i^σ)=0, and all q(b_i^σ)>0. The replay checks each exact identity and sign in K. Thus F_i=span_R(b_i,b_i^σ) is a rational two-plane on which q is PSD rank one, with kernel exactly R b_i. There is no nonzero rational vector on this line: if x=c b_i were rational nonzero, a nonzero coordinate gives c∈K and conjugation forces b_i^σ proportional to b_i, contradicting positive q(b_i^σ).

The four shared-facet relationships are between atom pairs (1,2), (3,4), (4,5), (5,6). They are enforced by rational choices of the atom parameters and reflected in the eight literal normals in §3; the six irrational contacts are not independent isolated facets.

## 2. Explicit rational covariance from an exact linear system

For each of the ten upper-triangular coordinate pairs (i,j), in order six offdiagonal lexicographic pairs then four diagonals, let
T_{ij,c}=b_c(i)b_c(j)=a_{ij,c}+t d_{ij,c}
with all a,d rational. Form the 10×12 rational matrix whose row is
(d_{ij,1},...,d_{ij,6},a_{ij,1},...,a_{ij,6}).
Append the two standard coordinate rows selecting zero-based columns 10 and 11. The resulting explicit 12×12 rational system has right-hand side
(0,0,0,0,0,0,0,0,0,0,−141234453/100000000,275305275/100000000).
The replay exactly eliminates this square matrix (nonzero pivot at every step), obtaining its unique rational solution x. Define λ_c=x_c+t x_{6+c}, c=0,...,5. All six λ_c are strictly positive by exact square comparisons. The first ten equations mean precisely that the weighted Gram G0=Σ_c λ_c b_c b_cᵀ has rational entries, with zero coefficient of t. Thus the construction is explicit, not an existence assumption.

Let L be the least common multiple of denominators of all entries of G0. It is exactly
```
872366037811335573184970400567056972573487706868462036432969161405202139351148921769443629941879585096626782066071000000000
```
Set G=L G0 and weights Λ_c=L λ_c. The replay verifies all sixteen exact Gram identities, all integer entries and positive determinant. The actual literal integer G is:
```
1928359656134959712068673856193874903216361063322405971280142032480700925986385097746754250149365981531288195435235847039700 -827429887768379455102301898371681838395218489377712447111095488202300148460236283961687036170025004427454002535235134244200 -6180491732515095327290518753767057741353487855379762877748846663754011798046185706368638336785403983877453042352708110581860 8400302930837162096348909233023732926503185944609341239751426746255243134827718971363843784395428589840930336952556633120870
-827429887768379455102301898371681838395218489377712447111095488202300148460236283961687036170025004427454002535235134244200 1791304423514169973283822713224844759122750968465863014222391003275947380284654013764111781896806334958235550167718237287100 8400302930837162096348909233023732926503185944609341239751426746255243134827718971363843784395428589840930336952556633120870 6180491732515095327290518753767057741353487855379762877748846663754011798046185706368638336785403983877453042352708110581860
-6180491732515095327290518753767057741353487855379762877748846663754011798046185706368638336785403983877453042352708110581860 8400302930837162096348909233023732926503185944609341239751426746255243134827718971363843784395428589840930336952556633120870 168064726899120373543948803020781399544195718848359113847326527483459185583788026745576402755695099713808637131579449869327412 4610384704146261902060835849940804741690231353986310147054647509868969639918825516878860946700532423718286070909393149152491
8400302930837162096348909233023732926503185944609341239751426746255243134827718971363843784395428589840930336952556633120870 6180491732515095327290518753767057741353487855379762877748846663754011798046185706368638336785403983877453042352708110581860 4610384704146261902060835849940804741690231353986310147054647509868969639918825516878860946700532423718286070909393149152491 124883002450752657826471842236865026909400978168424151555444777337808617179809129909001384624465431972267352932951643190216588
```
Canonical decimal CSV SHA256 d3c2f21a50a749e8d393622e0c7c5d82641e61716ade64c16547c2578023e67e. Since G is the actual positive-weight Gram and has nonzero determinant, it is positive definite. Its pairing with q vanishes by q(b_i)=0. The unique exact linear system is a compact reproducible specification of the weights; the companion literal-data.txt lists all twelve exact scalars.

## 3. Literal eight-facet rational cone and matrix

Use the following 8×4 integer matrix R:
```
-6111041 -17036873 -11391954 -2877322
-71 -73 -518 126
16862734 1401890 -384540 992409
145358869 238382292 -2425503682 2979047764
685742441509 -7618716399638 -967246195146 -481231080568
11309450180098 5679491196302 -746264236416 733060921083
661583188327898854393525 -1463089716837400206309050 67257446574147264117606 -2369052363769866055792
61708532191205062451107269234311674 -155611004631476130500898093881077793 7184352278114660092020816231644001 680383063477129772409896461600104
```
Define P={x∈R⁴:R x≥0}. Every b_i∈P by exact sign checks, and the sum of the six b_i strictly satisfies all eight inequalities. Thus P is full-dimensional. R has rank four by literal minor check, so P is pointed. The sum of its eight row normals is strictly positive on P\{0}, since nonnegative readings summing to zero would force Rx=0. This gives a compact section of the polyhedral cone and ensures P is the conic hull of its extreme rays.

The actual target matrix is the literal expression **A=R G Rᵀ**, of order eight, with both integer matrices printed above and no free parameters. All its 64 entries are strictly positive integers, rank4, and all 64 exact real Gram identities are checked by the replay. The six ordinary nonnegative real columns are √Λ_c R b_c. Canonical decimal CSV SHA256 **247f675480ef7b0cfff96c5885e8b0ae37a371745dfb356bc0569938aa3ce9d9**.

## 4. Exact global cone copositivity

An extreme ray of a full-dimensional pointed four-dimensional cone must have at least three independent active row normals: otherwise a small independent perturbation in the common active hyperplane preserves all strict inactive inequalities, contradicting extremality. Enumerate C(8,3)=56 triples of literal row normals of R; retain nonzero signed cofactor normals with orientation satisfying all eight inequalities, normalize by gcd, and deduplicate. This yields the complete following 12 primitive extreme rays:
```
(-1822551807914131230712570047813486,-1234497229689334379027752689687669,-7882391276100687872127027211811578,29657873838399805163865088231527846)
(-922613411215929147835418236274,-603938274185239004591118294812,-3522586755067831576900370883333,15326873501049399606558936900356)
(-4401000774095845034769458,-4192259050745357749442684,-13302093279057896538394821,86835785477231044337789252)
(-17748,-69513,-1341809,-120162)
(14,-28,3,4)
(518,-126,-71,-73)
(97248,-274875,-3002930,-2427698)
(27470034955570340,6035275207044790,-19326797618014876,-17558944628254773)
(12152045582470782174,-16595224570855987755,-430686261720225131495,-349924404072653446274)
(88142798024912762614,-225979604093894142548,152670099480952805043,546386818190857831364)
(18918069191667098578625864,3513302188854886450304002,-103354611373108341675673750,179072857166117251257388125)
(402493895644825260086407591496002093995689776530942077464,133027267258589822253203953413788886155794204150128496502,-531924308970995854290570381351733575000517012697761394450,-463370137583464103133425413040771582854543185652354999425)
```
Every ray has strictly positive q-value. The whole cone is covered by cones generated by at most four extreme rays, by conic Carathéodory in R⁴ (remove a positive coefficient along a linear dependence until at most four generators remain). For each subset of rays I of size≤4, let H_{ab}=p(r_a,r_b). If q were negative on that cone, scaling nonnegative coefficients to sum one would give a negative minimum on the compact coefficient simplex. On its strictly positive support J (|J|≤4), stationarity gives H_J c=λ1, Σ c=1, c>0, λ<0, because multiplication by cᵀ identifies the value with λ. The replay enumerates **all 793** nonempty supports J of size≤4 (12+66+220+495), solves their exact K stationarity systems, checks λ is fixed in each consistent system, and in all **546 negative-λ** cases exhibits at least one coordinate fixed nonpositive on the entire solution set. In fact all 793 systems are consistent. Thus no negative minimizer is possible and q≥0 on the actual eight-facet cone. This finite exact proof includes every support, not just the displayed factors or sampled extreme-ray pairs.

## 5. Complete zero-ray classification

For any nonzero x in P with q(x)=0, Taylor expansion at x along both signs of small perturbations in the span of its minimal face proves that q is PSD on that span, with x a zero: the linear cross term must vanish, and all remaining quadratic terms are nonnegative. In a split nondegenerate (2,2)-form, a nonnegative subspace has dimension≤2 by injectivity of its projection to the positive-coordinate plane. Hence x lies in a cone face of dimension≤2. Every extreme ray has positive q, so the face is two-dimensional and generated by two extreme rays. Their 2×2 restriction can have a positive-support zero only if H_aa H_bb−H_ab²=0 and H_ab<0. The replay checks all 66 pairs, and exactly six qualify. In zero-based indexing their extreme-ray pair and original atom index are:
```
(0,6,1), (1,10,5), (2,7,4), (3,8,0), (4,5,2), (5,9,3).
```
By exact rational rank the two extreme rays in each pair span exactly the corresponding F_i of §1. Thus the null line is that irrational R b_i. Conversely all six b_i are actual q-zero vectors in P. Every rational q-zero in P must be zero.

## 6. Arbitrary-width rational obstruction and exact cp-rank

For any purported finite nonnegative rational Gram A=CCᵀ, each column c lies in range A=range R: for w∈ker A, 0=wᵀAw=Σ_c(wᵀc)². Since R is rational and has full column rank, a rational left inverse L_R exists. Set x=L_R c, so c=R x, x rational, x∈P. Applying L_R on both sides yields G=Σ_x x xᵀ. Pair with q; nonnegativity on P and the zero pairing with G force q(x)=0 individually. The exact zero classification then forces every x=0, impossible for positive definite G. This rules out arbitrary finite width and also weighted rational-ray representations with arbitrary positive real weights. There is no assumption of a square factor or chosen supports.

The six b_i b_iᵀ are independent over K by exact Gaussian elimination on their ten upper-triangular coordinates, checked in replay. Every real CP decomposition, after the same range lift, uses the six exposed rays; independence forces the six positive total weights Λ_i. Therefore each ray is required and the displayed six-column Gram is optimal, proving real cp-rank6.

## 7. Scope and evidence

Protected #2035 proved the rank-four minimum, then order12 and order9 companions yielded upper bounds for the rank4 order. This stronger order8 construction should replace the order9 companion under the same research family and not be counted as a new public KPI. Earlier order≤5 rationality gives the lower bound 6; rank-four order6 and order7 remain unresolved here (no joint optimality claim). The primary Eriksson v2 minimum-rank question already counted once. Joint metric is mathematically useful but no separate precise public question located in library-first and targeted literature checks.

Replay: `experiments/rational-cp-rank4-order8/replay.py` Git blob 672db460b563901e8b9851ad5aca0d09e9557c8d, pure standard-library Fraction, EXIT0. Exact 12×12 rational coefficient solve, six positive actual weights, integer G, actual eight-facet cone, 12 extreme rays, 793 stationarity supports (546 negative multipliers excluded), all 66 pair tests, six actual irrational zero rays, all64 actual integer Gram identities, rank4 and strictly positive entries, six independent tensors. Mathematical proof + exact replay, not native Lean for this narrower-order companion; independent audit requested.
