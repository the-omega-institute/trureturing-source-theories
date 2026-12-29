# Quantitative opposite-pair intrinsic angle bounds and exact isoclinic projection normal form

Dec30 07:21 SGT. Continues the independently reviewed exact pairwise noncommutation and nonanticommutation theorem for all-independent quaternionic MU quartets in H³. Three new results are established here: (1) exact four-face quantitative bounds on the mean angle of opposite pair structures, with a uniform bound in terms of the largest intrinsic face discriminant, (2) exclusion of every isoclinic angle with a pair's real-symmetric projection rank below three or with invariant centered-pair space, (3) complete linear coupling normal form for the remaining isoclinic ranks 3/4, including reciprocal singular-value identity and an explicit positive lower bound on the angle parameter in terms of the two real projection conditioning parameters. These are necessary conditions. No generic mixed-angle or unrestricted MUB6 no-go is claimed. Actual common-Kramers complex MUB6 quartet would satisfy all-independent by #1629.

## 1. Exact packet compression profile of a foreign pair complex structure

Take opposite frame pairs AB and CD with their intrinsic quaternion-linear complex structures J1,J2 (unique up to sign as previously proved). Put CD in the actual quaternionic normalized chart I,F with intrinsic J2=I (left complex axis). Normalize A=D_p F with unit row quaternions p_i=alpha_i+beta_i J as in the actual triple tensor reduction #1639. Write x_i=|alpha_i|², u_i=2x_i−1 and v_i=2I conj(alpha_i) beta_i. Then p_i* I p_i=I u_i+v_i J and |v_i|²=1−u_i². All x distinct and strictly in (0,1) by independence. Let a_j be actual normalized quaternionic packet column j of A. Its compression of J2 is the pure imaginary quaternion
 q_j=<a_j,J2 a_j>=(1/3)sum_i omega^(-ij)(I u_i+v_i J)omega^(ij)
                       = I mean(u) + b_j J,
 b_j=(1/3)sum_i v_i omega^(-2ij).
Thus b is exactly a normalized length-three DFT (permuted indices). Parseval gives
  sum_j |q_j|² = 3 mean(u)^2 + 1 - mean(u²).                 (1)
This exact profile holds for actual line representatives in that canonical gauge; changing their right phases conjugates q_j and preserves its norm. The same formula holds against B using its own CD normalization, and with AB and CD exchanged against C,D. It is not a freely assigned Bloch projection or a physical complex lift assumption.

In the A packet basis J1 is diagonal with unit imaginary entries n_j. The real Frobenius inner of J1,J2 is sum_j n_j dot q_j. Define the normalized mean angle
 Lambda=(1/3) ReTr(J1* J2) = (1/3) Tr(-1/2(J1 J2+J2 J1)).
Real quaternionic trace is used, invariant under quaternionic unitary conjugation. The latter equality follows from real-trace cyclicity and J1*=-J1. By Cauchy-Schwarz on the actual three packet compressions,
 Lambda² <= (1/3)sum_j |q_j|²
           = mean(u)^2 + (1-mean(u²))/3
           = (2 mean(x)-1)^2 + (4/3)mean(x(1-x)).          (2)
Do this for all four faces (pair CD plus A or B, pair AB plus C or D). Thus Lambda² is at most the MINIMUM of these four explicit normalized physical triple profile quantities. The appropriate x on each face is the anchored relative profile with the fixed pair as I,F; its mean need not be anchor invariant, so we do not incorrectly identify the four means. All four inequalities apply to the same global mean angle because the real Frobenius product is symmetric. This provides a concrete coupling between all four quaternionic triple shapes and an opposite-pair intrinsic orientation.

## 2. Discriminant-controlled strict angle gap and packet leakage

There is a simple uniform lower bound separating each actual ray from invariance under the foreign complex structure. For fixed j, each term t_i=omega^(-ij)(p_i* I p_i)omega^(ij) is a unit pure imaginary quaternion, with common axial coordinate u_i (depending on i, not on j). Their average q_j satisfies the exact real Euclidean variance identity
 1-|q_j|² = (1/9) sum_{i<k}|t_i-t_k|²
          >= (4/9) sum_{i<k}(x_i-x_k)².                     (3)
The left is also exactly ||(Id-P_(a_j)) J2 a_j||² by orthogonal decomposition of the unit vector J2 a_j into its own quaternionic ray and complement. Thus (3) is an actual positive packet-leakage bound, not solely a trace obstruction.

Let delta=|(x0-x1)(x1-x2)(x2-x0)| be the positive intrinsic face discriminant from #1639, and write the sorted adjacent positive differences a,b. Then delta=ab(a+b). The identity
 4(a²+ab+b²)^3 - 27 a² b²(a+b)^2 = (a-b)^2(2a+b)^2(a+2b)^2 >=0
gives sum_{i<k}(x_i-x_k)²=2(a²+ab+b²)>=6/(2^(2/3)) delta^(2/3) > (15/4)delta^(2/3) (cubed constants 54>3375/64). Consequently every A ray obeys the convenient rational-constant bound
 1-|q_j|² >= (5/3) delta^(2/3)>0.                          (4)
The exact stronger constant 8/(3*2^(2/3)) may be retained. Combining all four instances of (2)-(4),
  Lambda² <= 1-(5/3) max_t delta_t^(2/3),                 (5)
where t runs over the four faces. The discriminant is anchor-invariant in absolute value, so this last expression is intrinsic and independent of any local relabel. If the two pair structures are isoclinic, meaning their Hermitian anticommutator is the single scalar
 -1/2(J1J2+J2J1)=lambda Id,
then Lambda=lambda and (2),(5) bound the actual angle parameter away from ±1. Moreover each packetwise diagonal anticommutator equation yields |lambda|<=min_j |q_j| on each face. We do not infer a spectral endpoint bound for every eigenvalue in a general nonscalar anticommutator from its trace. Neither is a shape-independent positive gap claimed when faces approach dependency.

## 3. Isoclinic conjugation rank exclusion for every intermediate angle

Now suppose -1/2(J1J2+J2J1)=lambda Id. Previous theorem excludes lambda=0 and ±1 for all-independent quartets, so 0<|lambda|<1. Put s=sqrt(1-lambda²)>0 and J0=(J2-lambda J1)/s. This is a skew-Hermitian quaternionic unitary complex structure anticommutes with J1: the formulas follow by squaring and using the scalar anticommutator relation. Use a common quaternionic chart J1=i,J0=j furnished by the anti-commuting normal form already proved (the associated complex conjugation K from J0 is an involution). Let S_X=V_A⊕V_B, the actual centered-projector pair space, dimension4, as previously.

We claim its projection onto traceless real symmetric matrices W has rank >=3. Suppose rank<=2. Its K-odd intersection (pure imaginary skew Hermitian in this chart) has dimension>=2, all matrices singular. By the complete fifteen-plane classification of the immediately preceding independently reviewed anti-commuting theorem, a 2-plane there is either a product-zero plane or a graph plane in pair A=I,B=F normalized complex coordinates. The earlier proof of actual conjugation uniqueness on each graph applies to K without needing J0 to be an intrinsic pair structure: every K-odd graph forces K to exchange A,B (the scalar commutant proof is purely complex). In the product-zero case K fixes a ray a of A, so J0 preserves that quaternionic ray. J1 also preserves it; hence their combination J2=lambda J1+sJ0 preserves a. But the previously proved invariant-ray lemma (or strictly positive leakage (4)) forbids this for the independent triple C,D,A. Thus product-zero impossible at every lambda.

In graph case K exchanges A and B, so the literal quaternionic frame B=J0 A (as set of packet lines). For each actual unit A representative a_j, let n_j=<a_j,J1 a_j> unit imaginary, and r_j=<a_j,J0 a_j>. Since J1 preserves a_j and J0 anticommutes J1, compressing their anticommutator gives n_j r_j+r_j n_j=0. Thus n_j dot r_j=0. Quaternionic MU of A,B=J0 A gives |r_j|²=1/3, since J0 a_j is a specific unit representative of one B line. Hence the foreign compression q_j of J2 satisfies
 |q_j|²=|lambda n_j+s r_j|²=lambda²+s²/3,
independent of j. This constant-modulus conclusion is in any A representative gauge.

Use the actual CD chart in Section1. The alpha of q_j is the same I mean(u) for every j, so equal |q_j|² implies the three |b_j|² equal. Since b_j is an exact DFT of v_i and -2 is a permutation of Z3, its constant modulus is equivalent to the zero cyclic autocorrelation of v. But v_i=2I conj(alpha_i) beta_i, so that autocorrelation is exactly 4 sum_m conj(L_m) M_m for the original two zero-mean cyclic arrays L_m=conj(alpha_(m+1))alpha_(m+2) and M_m=conj(beta_(m+1))beta_(m+2). Both are nonzero for independent triple. If their inner product vanishes, the normalized L,M form an orthonormal basis of the zero-mean complex plane. The three diagonal projection identities give
 |L_m|²/||L||²+|M_m|²/||M||²=2/3.
Subtracting two adjacent identities using distinct x_i forces each x_i/(||L||²)=(1-x_i)/(||M||²), all x equal. Contradiction. This is precisely the previous orthogonal cyclic-array obstruction, but now obtained for all intermediate scalar angles, not only lambda=0. Thus rank below3 is impossible. Swapping J1,J2 gives the same rank exclusion for CD in the corresponding rotated conjugation chart (the partner anti-structure differs by an irrelevant sign of J0 after rotation).

There is also exact no-invariance of S_X under K. Indeed the pure rank-one projectors P with P-Id/3 in S_X are exactly the six original A,B packet projectors: in pair I,F chart their cyclic off-diagonal entries are equal. If these entries vanish a rank-one projector has one coordinate support (A); otherwise all three coordinate moduli coincide and all three cyclic phase ratios equal a cubic root, giving a Fourier B ray. Therefore any K preserving S_X permutes the six actual A,B rays. Orthogonality identifies the two bases (the pair cross squared overlaps are 1/3), so K either preserves both as sets or interchanges them. If it preserves A, its order-two permutation of three rays fixes a ray, impossible as in product-zero. If it exchanges A,B, the constant compression argument above applies directly. Thus K(S_X)≠S_X, and analogously the rotated conjugation does not preserve S_CD. This conclusion does not assume K action on actual complex spin rays; it concerns quaternion lines and their auxiliary complex representation only.

## 4. Complete real/imaginary projection normal form for surviving isoclinic ranks

In the same joint chart J1=i,J0=j, let Q=c+k h be the fixed unit quaternion rotation with c²+h²=1, c²−h²=lambda, 2ch=s. Then Q i Q*=J2. Use complex C_i matrices X from S_X and Y from S_Y=Q* S_CD Q (its complex pair operator space). Their entries decompose into real symmetric and imaginary skew parts, X=R_X+I_X and similarly Y, with traceless real-symmetric W dimension5 and pure imaginary Hermitian skew I dimension3. Expanding Q(x+i y)Q* gives real component x and i-component lambda y; the other component is perpendicular to C_i. Therefore actual quaternionic MU orthogonality between S_X and S_CD says
  <R_X,R_Y> + lambda <I_X,I_Y> = 0                     (6)
for every X,Y in these spaces. Here both brackets are real Frobenius products on their indicated spaces. By Section3 the real projection ranks are r_X,r_Y∈{3,4}. Let the odd subspaces be O_X=S_X∩I and O_Y=S_Y∩I with dimensions k_X=4−r_X, k_Y=4−r_Y in {0,1}. They are orthogonal by (6) and lambda≠0. Put I0=(O_X⊕O_Y)^perp in I, dimension d=3−k_X−k_Y∈{1,2,3}.

Write U_X,U_Y for the real projection image subspaces in W. Orthogonal subtraction of each space's own O component gives unique graph lifts A:U_X→I0 and B:U_Y→I0. The lifts belong to I0 because cross pairing against the other's pure imaginary O vanishes by (6), and own O has already been removed. Thus
 S_X=O_X ⊕ {u+A u:u∈U_X},   S_Y=O_Y ⊕ {v+B v:v∈U_Y}.
Every u in ker A is pure real and hence orthogonal to U_Y by (6). But dim ker A>=r_X-d=1+k_Y=dim U_Y^perp; thus equality with U_Y^perp follows. Likewise ker B=U_X^perp. In particular both maps surject onto I0. Define L_X=U_Y^perp=ker A and L_Y=U_X^perp=ker B, dimensions 1+k_Y and 1+k_X, respectively. These are orthogonal since L_X⊂U_X and L_Y=U_X^perp. The full real decomposition is
 W=L_X ⊕ L_Y ⊕ W0, W0=(L_X⊕L_Y)^perp=U_X∩U_Y, dim W0=d,
 U_X=L_X⊕W0, U_Y=L_Y⊕W0.
The maps A,B vanish on L_X,L_Y and restrict to REAL LINEAR ISOMORPHISMS W0→I0. Equation (6) on W0 reduces to the exact operator equation
   A* B = -lambda^(-1) Id_W0.                           (7)
This is the full linear-algebra normal form forced by actual pair-space orthogonality and the rank-exclusion result, in every possible odd-dimension combination. It shows that the two pair spaces have a precise inverse coupling on their common real directions; the pure-real and pure-imaginary directions occupy the complementary slots. It is not claimed that every such linear normal form comes from actual complex pair projector subspaces, much less a physical quartet.

If A has singular values a_j>0, choose its real singular vector bases so B=-lambda^-1 (A*)^-1 has the same singular vector bases (up to the common sign), with singular values b_j=1/(|lambda| a_j). The corresponding nontrivial graph singular values of the real projections themselves are
 rho_j²=1/(1+a_j²), eta_j²=1/(1+b_j²).
This gives exact inverse condition
 (1-rho_j²)(1-eta_j²)/(rho_j² eta_j²)=1/lambda²,          (8)
so rho_j²+eta_j²<1 for every one of the d paired singular directions. The other positive real projection singular values are ones on L_X,L_Y; their zero singular values are exactly O_X,O_Y dimensions. If sigma_X,sigma_Y are the smallest POSITIVE real projection singular values of the two actual pair spaces, then
 |lambda| >= sigma_X sigma_Y / sqrt((1-sigma_X²)(1-sigma_Y²)) >0,
 sigma_X²+sigma_Y²<1.
Indeed the two largest graph-map singular values bound the product a_j b_j=1/|lambda|. The denominators are positive since d>=1 with invertible maps. This bounds the intermediate isoclinic parameter away from anticommutation in terms of actual projection conditioning, complementing (2),(5) away from commutation. It does not claim a uniform nonzero bound when a pair's projection degenerates toward rank loss.

## 5. Exact replay

Companion dec30-mub-isoclinic-intrinsic-structure-replay.py actual Python/SymPy1.14 stdin EXIT0, output PASS exact Vandermonde bound, DFT compression/variance, quaternion cross coefficient, 12 isoclinic normal-form panels. It independently checks the polynomial difference-of-cubes identity and rational constant, symbolic actual compression Parseval and quaternion variance for arbitrary real component variables, exact quaternionic rotation formula in scalar symbols, and all four odd-dimension combinations for three nonzero rational lambda choices, with literal 8-dimensional real operator-space models and exact inverse singular-value equations. These latter panels are linear normal-form controls, NOT actual quaternionic quartet constructions. The two rank/no-invariance exclusions and the physical cyclic-array contradiction are analytic, using the already proved actual antecedents.
