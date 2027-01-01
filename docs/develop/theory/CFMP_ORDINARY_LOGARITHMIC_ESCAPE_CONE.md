# Complete ordinary shared-length logarithmic escape cone and sharp common zero-owner exponent

Paper-level theorem for every genuine finite face-paired hyperideal carrier, complementing protected #1513 generalized angles and normal directions, not general CFMP full-turn realization or all ordinary angle-target fibers. Library first: live protected source docs/develop/theory/CFMP_NormalConeEscape.md blob 954b6f1de37d331d6040fd0639d8619e585f7ebf, #1513; actual CFMPLiteralBoundaryCarrier #47835. Project prior #1499 CFMP_TrueLengthRayFan.md (live dev blob 7ffd3307d042a7701770996f342fa6846710c88e, experiment #4099) already classifies pure strictly positive true-length rays, with exact nine-regime local angle table and determinant dominance. The positive-rate criterion A or B is credited to that result; present extension concerns arbitrary sequences, nonnegative rates with possible blow-downs, exact all-time common owner path, and sharp common zero-owner exponent. #1499 explicitly excludes arbitrary-sequence and affine-shifted-ray classification. Primary physical determinant criterion arXiv:2508.05120 Proposition 2.7 (PDF p.16, explicit matrix diagonal 1/offdiagonal minus cosh length, determinant<0 iff ordinary L), independently restated arXiv:2511.20953 Theorem 2.9. No extra constraints when all six lengths positive.

## Physical determinant

Let E be quotient owner set and each actual cell have physical restriction R_t selecting six owner slots with multiplicity, edge order (01,02,03,23,13,12). Ordinary shared-length domain Ω consists of l in (0,infinity)^E whose six local lengths give compact nondegenerate truncated hyperideal tetrahedra. Shared face edges have identical lengths and right-angled hexagon uniqueness gives marked face isometries. No full-turn angle claim.

Write x=cosh l>1. The Lorentz vertex Gram matrix G has diagonal 1 and entry -x_ij at offdiagonal ij. Primary arXiv:2508.05120 Prop2.7 gives det G<0 iff positive lengths ordinary. For explanatory geometric sufficiency: every 3x3 principal minor is 1-a²-b²-c²-2abc<0, and 2x2 principal minor indefinite, positive trace, hence signature (2,1). Interlacing and full negative determinant force signature (3,1). Realize G by four independent unit spacelike Lorentz vectors v_i. Their sum s is timelike and <s,v_i><0 for all i. Positively rescale v_i to the affine chart <s,z>=-1; these are the four distinct exterior points of a proper hyperideal simplex since v_i+v_j is timelike (norm 2-2x_ij<0), hence each edge crosses Klein ball. Polar truncation planes v_i^perp and v_j^perp are ultraparallel with distance arcosh x_ij. Edge endpoint on v_i^perp proportional to v_j+x_ij v_i has norm 1-x_ij²<0 and lies in future cone; likewise partner, their normalized inner product -x_ij verifies length. At endpoint every other polar inequality strictly negative from positive combination of v_i,v_j. Proper hyperideal simplex truncates to compact nondegenerate tetrahedron; primary criterion supplies exact physical result independently of this standard construction.

Let P1=x01*x23,P2=x02*x13,P3=x03*x12 and F run through four physical face triangles (012),(013),(023),(123). Signed permutation expansion:

 Δ=1−∑_a x_a²−2∑_F ∏_{a∈F} x_a +∑_i P_i²−2∑_{i<j}P_i P_j.       (1)

Single transpositions yield six squares, 3-cycles eight triangle terms, double transpositions three opposite squares, 4-cycles six opposite cross terms. Label A=max P_i, B,C remaining two. Quartic part Q4=A²+B²+C²−2AB−2AC−2BC satisfies

 Q4<=A²−AB−AC<=A².                                            (2)

If A=B>=C>0 then Q4=C²−4AC<0.

## Complete ordinary escape direction

For u in R^E nonnegative, local rates R_t u in each cell. Define p_i=u_a+u_opp, p=max_i p_i; T_F=sum of three u along physical face triangle, T=max_F T_F. Then u is limiting ordinary length direction, i.e. l_n/t_n→u for ordinary positive l_n and t_n→infinity, iff EVERY actual cell satisfies one:

(A) p attained by >=2 opposite pairs;
(B) T>=2p;
(C) a maximal pair has one rate zero (equiv some single u_a=p).

Since 0<=l-log cosh l<log2, actual length and log-cosh directions identical. For u≠0 this is unbounded ordinary escape; zero vector trivial. Cone finite union closed rational polyhedral cones because local clauses finite disjunction homogeneous rational linear equations/weak inequalities, intersect across cells.

Necessity: if one cell fails all, p>0, unique maximizer i, T<2p and all single u_a<p (else maximal pair has zero mate). For any sequence log x/t→u, positive P_i² exponent 2p; every other monomial (1), including constant, six single squares, triangles, other opposite squares/cross products, strictly lower exponent. Hence Δ/P_i²→1 and eventually positive, impossible. This permits arbitrary subexponential corrections and arbitrary approach to zero lengths at zero-growth owners; omitting clause C would be wrong.

## Explicit simultaneous ordinary path, sharp common shrink

For each cell satisfying A or B let d_t=0. Otherwise it must satisfy C with unique maximal pair, one edge a has u_a=p>0 and mate b has u_b=0; T<2p. Let p2 be second-largest opposite sum, m=max(p+p2,T), d_t=2p−m>0. Global w=max_t d_t, zero if none. Simultaneously for every OWNER, not each occurrence, set

 ε(t)=0.1 exp(-w t), c(t)=1+ε(t),
 x_e(t)=c(t) exp(t u_e), l_e(t)=arcosh x_e(t), t>=0.            (3)

All finite t positive, shared owners identical, scaled lengths→u. Every actual cell ordinary for EVERY t>=0; repeated owners unrestricted. Proof: each product P_i=c² exp(t p_i), triangle c³ exp(t T_F), single x_a²=c² exp(2t u_a), 1<c<=1.1.

A: maximal products exactly equal, Q4<0. Remaining 1−six squares−triangles negative.
B: Q4<=c^4 exp(2pt), maximizing negative triangle magnitude >=2c³ exp(2pt)>c^4 exp(2pt). Remaining terms negative.
C-only: A=c² exp(pt), subtract selected singleton x_a². Positive remainder

 A²−x_a²=c²(c²−1) exp(2pt)
 <=(1.1)²*2.1*0.1 exp((2p−w)t)
 =(2541/10000) exp((2p−w)t) <= (2541/10000) exp(mt).

By (2) negative A times second product has magnitude c^4 exp((p+p2)t), or maximizing negative triangle 2c³ exp(Tt). Whichever realizes m strictly dominates the remainder since coefficient>=1. Unused negative terms and 1 minus other five squares also nonpositive (strictly negative). Thus Δ<0.

Exact cone when all owners must stay uniformly bounded away from zero length: delete C and retain just A or B in every cell. Sufficiency (3) with w=0 gives constant factor 1.1, all l>=arcosh 1.1. Necessity if A and B fail, C forced and positive P_i²−x_a²=x_a²(x_b²−1). If l_b>=δ>0, this has exponent 2p, remaining negative terms all exponent<=m<2p, impossible.

More generally in C-only cell along any ordinary sequence with rates u, rearrange (1):
 x_a²(x_b²−1) <= sum magnitudes remaining negative monomials.
Their largest exponent m=max(p+p2,T): other singles have exponent<=2p2<p+p2 (including b=0); cross products <=p+p2; triangles <=T. Hence
 limsup log(x_b²−1)/t_n <= m−2p=-d_t,
and since x_b²−1=sinh² l_b→0, liminf −log l_b/t_n>=d_t/2.
Required per mate b even if shared. If all zero-growth owners must have a common vanishing exponent of x-1, it must be >=w=max d_t, length exponent >=w/2 (w>0). Path (3) attains exactly w for all zero-growth owners and length exponent w/2. When w=0 no vanishing needed. This is sharp **common** rate, not full independent per-owner rate classification.

## Angular connection and limits

Protected #1513 (live source path above) gives generalized normal-direction classification and exact generalized same-target rays; ordinary limits explicitly remain separate. Any ordinary escaping sequence with owner angle limit k∈D must have u∈N_D(k) by #1513 support-gap/minimizer argument (necessity holds without requiring positivity of k). Thus possible ordinary angle-boundary escape directions lie in intersection of our explicit cone and global normal cone. If u fails criterion it cannot be ordinary escape in any target, although generalized rays may exist.

Conversely (3) gives definite limiting angular target k(u), possibly zero coordinates, for each feasible u: use primary length-Gram cofactor cosine formula (arXiv:2508.05120 preceding Prop2.7). Each cofactor is a finite real linear combination of exponents in t after substitution; combine equal exponents, then nonzero exponential polynomial has leading exponent/coefficient. Diagonal cofactors strictly negative; normalized ratio for cosine bounded in [-1,1] by ordinary geometry. If numerator identically zero, ratio zero; otherwise leading exponent comparison forces finite limit (larger numerator exponent would contradict boundedness). Arccos continuous, every angle and owner sum converge. Hence an actual witness (u,k(u)) with u∈N_D(k(u)), k(u) boundary for u≠0. This does not say every target exposing u is ordinary-attainable, nor k(u)>0. Complete projection onto ordinary length directions, not complete joint angular-limit pairs.

## Literal carrier and nonconvexity

Protected #1513 CFMPLiteralBoundaryCarrier (#47835) actual 18 cells with rows in physical order (a,3,4,b,8,9), a∈{0,1,2}, b∈{5,6,7}; multiplicities n_ab=[2,3,1;2,2,2;2,1,3]. Actual face maps p0=id9, p1=[1,2,0,4,5,3,7,8,6], p2=[3,4,7,6,2,0,8,5,1], p3=[4,5,6,0,8,7,1,3,2]; pair i to 9+p_f(i) matching physical labels; owner orbits/topology already verified #1506/#1513. Cone nonconvex on actual carrier: u=e0 and v=e5 both feasible (every cell at most one positive occurrence), but u+v forbidden because (a,b)=(0,5) row has opposite pair sum2, triangle max1, neither pair mate zero. For axes u,v d_t=1 on marked rows, sharp common length shrink exponent 1/2, no away-zero escape. All-one direction feasible by A with w=0. All 1024 Boolean owner masks replay: 205 feasible, 819 excluded; each feasible common-rate path checked on all nine types at t=log(1),log(2),log(256).

## Evidence and boundaries

Exact arithmetic replay companion trureturing-experiments `experiments/cfmp-ordinary-logarithmic-escape-cone/replay.js`: integral six-rate panels u_a in {0,1,2,3,4}, 15625 total, 3025 A, 636 B-only, 624 C-only, 11340 excluded; 28480 sign checks, 19910 independent signed permutation determinants, 5535 simultaneous actual owner-row checks. Finite replay supports not replaces analytic proof. Corpus screen CFMP tropical/logarithmic recession direction/ordinary escape cone, plus opposite escape, found prior #1499 pure strictly positive true-length ray fan, now credited precisely (positive-rate criterion and local angle table), #1513 generalized normal directions, #1515 owner pinning, #1595/#1603 finite anchored marked-length fibers. None classifies arbitrary ordinary direction sequences with zero-rate shrink and sharp common blow-down. Primary det iff supplier explicitly cited; no claim identity or general tropical method new. Written theorem, independently audited including primary determinant criterion and actual carrier, no native compilation/remote writes, no externally posed solved problem KPI or unrestricted CFMP fullturn claim.
