# Every real quadratic field occurs in a minimum-rank irrational rational-CP matrix

**Theorem.** For every positive nonsquare integer D, write t=√D and K=Q(t) in its real positive embedding. There is a strictly entrywise-positive integer completely positive matrix A of rank exactly 4, order at most 32, and real cp-rank exactly 9, such that for every real subfield F:
- a nonnegative weighted Gram using vectors from F and arbitrary positive real weights exists iff t∈F;
- an ordinary nonnegative Gram using entries in F exists iff t is a finite sum of squares in F.

In particular the matrix has no rational nonnegative Gram of any finite width. The minimum degrees of number fields for weighted and ordinary factors are 2 and 4 respectively. Rank four is globally minimal by the independently verified prior Eriksson rank≤3 theorem. This is an all-quadratic-field extension of our minimum-rank construction, with a fixed explicit nine-point formula for every D (not a generic search that may fail). It does not replace the current smaller order8 bound for D=2, nor count as a separate public KPI.

## 1. Split form and two exact contact families

Define the invertible 4×4 matrix
M=diag([[1,−t],[D t,1]], [[1,t],[−D t,1]]).
Set q(x)=(Mx)₁(Mx)₄−(Mx)₂(Mx)₃, and p(x,y)=q(x+y)−q(x)−q(y). Thus
q(x)=(1−D²)(x₁x₄−x₂x₃)−2t(D x₁x₃+x₂x₄),
with nondegenerate real inertia (2,2). Let σ be conjugation t↦−t.

For u,v∈K set
b(u,v)=(1+t v, v−D t, u(1−t v),u(D t+v)).
Then M b=(1+D²)(1,v,u,uv), so q(b)=0. If u_i,u_j and v_i,v_j increase strictly in the same order, the actual polarization is
p(b_i,b_j)=(1+D²)²(u_j−u_i)(v_j−v_i)>0.

Write A0=1−D², B0=2t, C0=2Dt. Since M b^σ = M² (1,v^σ,u^σ,u^σ v^σ), direct expansion gives
q(b^σ)=−2 A0 u^σ(C0+B0(v^σ)²).
The mixed polarization, divided by the positive constant 1+D², is
A0(u−u^σ)(v−v^σ)−(u+u^σ)(C0+B0 vv^σ).
Consequently both following families have p(b,b^σ)=0 and q(b^σ)>0:
- u∈tQ strictly negative, v∈Q;
- u∈Q strictly positive, v∈K with Norm(v)=−D.
Indeed, the first makes u+u^σ=0 and v−v^σ=0, the second u−u^σ=0 and vv^σ=−D. In both u^σ>0, A0<0, and C0+B0(v^σ)²>0. Conjugating the curvature formula gives q^σ(b)=2 A0 u(C0+B0 v²): positive in the first family and negative in the second.

Writing b=a+t d with a,d∈Q⁴, the actual plane span_R(b,b^σ)=span_R(a,d) is a rational two-plane. The exact equations q(b)=p(b,b^σ)=0, q(b^σ)>0 make the restriction PSD rank one, with q-kernel precisely R b. The two vectors are independent by their unequal quadratic values. No nonzero rational vector lies on R b: otherwise the scalar ratio to a nonzero coordinate of b belongs to K and conjugation would make b^σ proportional to b, contradiction.

## 2. Fixed nine monotone points — exact determinant for every nonsquare D

Choose five points of the first family and four of the second:
```
u        v
-5t     -6
-4t     -5
-3t     -3
-2t     -2
-t      -1
 1      t(4t−1)/(4t+1)
 2      t
 3      t(4t+1)/(4t−1)
 4      t(2t+1)/(2t−1)
```
All u and v lists are strictly increasing for t≥√2. The last four v values have Norm −D (each is t times a conjugate-ratio of norm one). Thus all nine cross polarizations are positive, and the conjugate q values have both signs.

We establish that the nine b_i b_iᵀ are linearly independent over K (and R) for **every** positive nonsquare integer D. Under the common invertible M, these tensors are nonzero fixed multiples of the tensors of (1,v,u,uv), whose ten symmetric coordinates consist of the nine monomials u^i v^j (0≤i,j≤2), with one duplicated coordinate. Thus it suffices to check the 9×9 monomial evaluation determinant.

Order columns by i then j, rows as displayed. Multiply the first, third and fourth rows of the second family by their respective squared v denominators (4t+1)², (4t−1)², (2t−1)²; these are nonzero. The resulting determinant is exactly
48 t⁵ [ E(D)+t O(D) ],
where
E(z)=8848z⁵−801121z⁴+2070858z³−932619z²−679782z+7560,
O(z)=96z⁵−127478z⁴−791181z³+2479154z²−2020107z−36756.

Here is an exact polynomial identity certificate without a symbolic CAS assumption. Regarding t as a formal variable and substituting D=t², each scaled row is polynomial; first five rows have degree≤2, and final four degrees≤4,2,4,4 respectively. Thus the determinant polynomial degree is ≤24. Both sides are checked by exact Fraction Gaussian elimination at the 25 distinct integers t=−12,...,12 (denominators at these points are nonzero); equality at 25 points proves polynomial identity. The replay explicitly executes these checks.

If this determinant vanished for t=√D irrational, rationality of E(D),O(D) forces both to vanish. But the residue pairs (E(D),O(D)) modulo five at D=0,1,2,3,4 are respectively (0,4),(4,3),(4,2),(2,2),(1,2), never jointly zero. Hence the evaluation determinant is nonzero for every required D. This is a uniform fixed explicit certificate, not an unbounded determinant search.

Denote T_i=b_i b_iᵀ, and let Q and Q^σ be the symmetric matrices of q and its conjugate; all T_i lie in the hyperplane {G:⟨Q,G⟩=0}. Independence shows their real span is exactly that nine-dimensional hyperplane. Also the b_i span R⁴, since a proper vector subspace of dimension≤3 has symmetric tensor span dimension≤6.

## 3. Exact positive rational covariance intersection

We produce positive K weights whose Gram entries are rational. Let μ_i=1 on the five first-family atoms, and on the other four set the common weight
α=− (Σ_{i≤5} q^σ(b_i)) / (Σ_{i≥6} q^σ(b_i)).
Then α∈K is strictly positive by the two sign groups proved above. The positive definite real Gram G̃=Σ μ_i T_i belongs to K^{4×4}; it is PD because the b_i span and all weights are positive. Its pairing with Q is zero by the q-zero property, and its pairing with Q^σ is zero by the definition of α.

Write Q=Q0+t Q1 with rational matrices Q0,Q1. Since t≠0, the two pairings imply both ⟨Q0,G̃⟩=0 and ⟨Q1,G̃⟩=0 as equations in K. Write G̃=A0+t B0 with rational matrices A0,B0. Rational independence of 1,t then gives all four rational equations ⟨Q0,A0⟩=⟨Q1,A0⟩=⟨Q0,B0⟩=⟨Q1,B0⟩=0. Therefore every rational approximation G(s)=A0+s B0, s∈Q, lies in the required real hyperplane ker Q, which by §2 is precisely the span of the nine T_i.

The coefficient vector of G(s) in the independent tensor basis T_i is unique and continuous in s. At s=t it is the strictly positive vector μ. Thus for sufficiently close rational s the coefficients λ_i stay strictly positive. Moreover their values are in K, since solving the exact linear system over K with rational right-hand side and nine independent columns gives the unique solution. This proves existence of an actual rational PD covariance G(s)=Σ λ_i T_i, not merely rational almost-feasibility. A deterministic exact algorithm is: for m=1,2,... let s=isqrt(D·10^{2m})/10^m, solve the literal 10×9 rational-pair system by RREF, and test all nine coefficients positive using integer square comparisons. The sequence s→t, so the strict positivity argument proves termination for every D. The replay implements this exact algorithm, not a numerical optimization. Multiply G(s) and its weights by the positive least common denominator to obtain an integer positive definite G.

At least one of the positive weights λ_i has negative conjugate. Otherwise conjugating the rational Gram would give G=Σ λ_i^σ b_i^σ(b_i^σ)ᵀ, whose pairing with Q would be strictly positive since every λ_i^σ>0 (none can be zero) and q(b_i^σ)>0. But ⟨Q,G⟩=0, contradiction.

## 4. Rational cone, exact zero locus and ≤32 facets

Write each b_i=a_i+t d_i with rational vectors a_i,d_i. Pick rational s_-<t<s_+ sufficiently close to t and define p_i=a_i+s_- d_i, r_i=a_i+s_+ d_i. Then b_i is a strictly positive combination of the two, and both are in the rational contact plane F_i where q is PSD rank one. By strict polarization positivity between b_i,b_j, every pair of the p/r generators belonging to different atom groups has strictly positive polarization if the bracket is sufficiently close. The exact algorithm takes decimal brackets via floor square root, tests all 144 intergroup polarization signs in K, and also tests positivity of the rational functional x₁−s_- x₂ on all generators. This functional is eventually strictly positive because x₁−t x₂ equals the first coordinate of Mx, equal to 1+D² on each b_i. All tests are strict with proven limiting signs, so iteration terminates for every D.

Let P be the rational cone generated by these eighteen p_i,r_i (scale each by positive denominators if needed). It is full-dimensional since it contains the spanning b_i, pointed and closed since a rational functional strictly positive on all generators bounds their coefficients on any compact set. For any x∈P, write x=Σ x_i grouped by the two rays of each atom. Every q(x_i)≥0, and p(x_i,x_j)>0 if both groups nonzero. Thus q(x)≥0. Equality forces at most one nonzero group and that group lies in its local kernel line R b_i. The precise real zero locus of q in P is the nine rays R_+ b_i, including zero, and no nonzero rational vector in P is a q-zero.

A compact section by the strictly positive rational functional is a full-dimensional three-polytope with at most eighteen vertices. Euler's formula and the ≥3 edges per facet inequality give number of facets ≤2V−4≤32. Let R be its integer primitive inward facet-normal matrix. It has full column rank, and P={x:R x≥0}. To produce R exactly, enumerate all triples of eighteen rational rays, take nonzero signed 3×4 cofactor normals, retain the orientation nonnegative on all generators and deduplicate. Complete enumeration follows by dual extremality: any facet normal has three independent active rays, otherwise it can be perturbed in both signs within the inactive strict inequalities. Thus both geometric existence and the actual algorithm are rigorous, with literal output in examples.

The q-zero ray b_i is in the relative interior of its minimal two-dimensional face: this face contains the two p_i,r_i by their strict positive combination, and any zero in relative interior of a face forces q PSD on its span via Taylor expansion along both signs. Since inertia(2,2) allows nonnegative subspaces dimension at most2, the span is precisely F_i. Its kernel is the single irrational line.

## 5. Strict positivity of the integer matrix and arbitrary-width obstruction

Set A=R G Rᵀ, an integer matrix of order at most32, rank exactly4 (R full column rank and G PD). Its actual real nonnegative Gram consists of the nine columns √λ_i R b_i with the integer-rescaled λ_i. Every entry is strictly positive, not merely nonnegative, as follows.

A facet row of R annihilating b_i must annihilate both group generators since b_i is a strict positive combination, hence its three-dimensional hyperplane contains F_i. If it annihilated three distinct atoms, their three q-zero vectors would have strictly positive pairwise polarization and hence their 3×3 q-Gram has diagonal zero and positive offdiagonal entries. Its determinant is twice the product of the offdiagonal terms, hence positive and nonzero; trace zero implies inertia (1,2). Thus these three vectors are independent and span that facet hyperplane, on which q would have signature (1,2). Such a form cannot be PSD on a two-dimensional subspace (nonnegative dimension≤1), contradicting F_i contained in the facet. Therefore every facet annihilates at most two b_i. Any two rows of R are simultaneously strictly positive on at least one of nine atoms; with all weights positive, every Gram entry is strictly positive. This argument is independent of rationalization and does not assume generic facet combinatorics.

If A had a finite nonnegative rational Gram, any factor column lies in range A=range R by the usual sum-of-squares kernel identity. Using a rational left inverse of R lifts it to a rational vector in P. Lifting all columns gives a decomposition of G by rational vectors in P. Pairing with q forces each lifted vector to be a q-zero, hence zero by §4, contradiction to PD G. The same excludes arbitrarily weighted finite decompositions with rational rays and positive real weights. This proves actual irrationality at arbitrary width over every D.

The same reasoning for any real decomposition forces each nonzero lifted factor onto one of the nine atom lines. Independence of their tensors forces their total weights to be the displayed strictly positive λ_i, so all nine rays are necessary and the nine-column real Gram attains cp-rank9.

## 6. Exact real field criteria

Let F⊂R be any real subfield. If a nonzero F-vector lies on one of the lines R b_i, one of its nonzero coordinate ratios must be irrational (else that line is rational). The coordinate ratios on the line are in K, and any nonrational element of K generates K over Q, so t∈F. This applies to any nonnegative factor after rational range lifting. Conversely t∈F gives the explicit weighted Gram since b_i,λ_i∈K, and λ_i>0. Thus the weighted criterion is exactly t∈F.

For ordinary factors, assume F contains t, then scalar multiples of b_i have scalar in F by taking a nonzero coordinate. Uniqueness of ray total weights forces each λ_i to be a finite sum of squares in F. At least one λ_i has negative conjugate (§3). For any totally positive c=a+b t in K, the rational matrix [[a/2,b/2],[b/2,a/(2D)]] is positive definite, since a>0 and a²−D b²>0. Evaluating it on (1,t) gives c. Rational completion of squares and the elementary representation of a positive rational as a sum of rational squares give c as a sum of squares in K. If λ is positive with negative conjugate, t/λ is totally positive. Multiplying its sum-of-squares representation by that of λ gives t as a sum of squares in F. Conversely if t is a sum of squares in F, every positive λ_i is: use total positivity if its conjugate is positive, or write λ_i=t(λ_i/t) if its conjugate is negative. This yields the ordinary factorization on splitting columns and using absolute values of the scalars, preserving entrywise nonnegativity. Therefore ordinary factor iff t is a finite sum of squares in F. In particular the real quadratic field K itself cannot be an ordinary factor field, since its conjugation would send a sum of squares to a nonnegative number but sends t to −t; adjoining √t works (as t becomes a square). The degree minimum is two for weighted factors, four for ordinary: containing K forces even degree, degree2 would be K, and √t∉K because a square there cannot have negative conjugate. These conclusions hold uniformly in D.

## 7. Exact D=3 and D=5 implementations, scope and prior

The self-contained standard-library Fraction replay is `experiments/rational-cp-rank4-all-quadratic-fields/replay.py`, Git blob 5a998b64389e29baedc54582a59917d90e6a1cc7, EXIT0. It verifies the universal determinant polynomial at 25 points and the mod5 table, then constructs the two literal D=3,5 examples using the above terminating rational approximation algorithm. Executing with argument --literal prints the entire exact R, G and all nine weights; the preserved output for D=3 and D=5 is `experiments/rational-cp-rank4-all-quadratic-fields/D3-D5-literal.jsonl` (integer entries are exact decimal JSON, not floating approximations). Results:
```
D=3: order32, rank4, cp-rank9, all positive integer entries, rationalization bracket decimal digit m=2, thickening m=1, 3 negative-conjugate weights; A CSV SHA256 d9744374ca11d8ac7d3680557cb520c3061530856463c730e84cf41e5daf3288.
D=5: order32, rank4, cp-rank9, all positive integer entries, rationalization m=3, thickening m=1, 4 negative-conjugate weights; A CSV SHA256 dc6ea6716b65feca5685063729a8913de08756418dcb4fed3c675a17810e10b9.
```
No numerical tolerance or external dependency. The proof uses fixed points and exact terminating arithmetic; no claim from mere bounded enumeration. The prior general quadratic-field ordinary/weighted separation was Schubr [LO-2026-0821](https://research.luminaryoddities.org/LO-2026-0821/v/1/read) Theorem1.1 (order14, rank12), whose stated remaining scope includes strictly positive integral examples and least ordinary width. Our examples provide strict positivity at globally minimum rank but do not determine least ordinary width. Eriksson's prior rank≤3 rationality theorem supplies rank4 minimality; our prior source #2035 and native rank-four proof handled D=2 only. The present theorem proves every real quadratic field occurs at the smallest possible rank, not a duplicate of the prior rank12 field criterion or the prior single-D minimum-rank theorem. No new public first-solve KPI counted absent a distinct public question. No native Lean claim for this all-D theorem yet; independent mathematical audit verified the universal polynomial certificate, exact convergence/termination of the rational positive construction, global copositive cone and strict Gram positivity, field criteria, and complete untouched D=3,5 literal replay.
