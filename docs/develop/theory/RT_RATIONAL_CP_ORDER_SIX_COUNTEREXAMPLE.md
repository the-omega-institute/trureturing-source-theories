# A strictly positive integer 6×6 completely positive matrix with no rational Gram factor of any finite width

**Theorem.** There exists A in Z_{>0}^{6×6} which is real completely positive, positive definite, and on the completely positive boundary, but for every finite m cannot be written A=BB^T with B in Q_{>=0}^{6×m}. The same argument excludes every nonnegative rationally weighted Gram representation. This settles the negative order-six instance, not the old unrestricted conjecture a second time. Absolute minimum order is not claimed.

The literal A witness (zero-based indices, symmetric) is:
```
58723439868925152971119740161952200 8623272182898205784237964153843850 6858702165300054584260149093395650 14853038427641765991403101097165 623757372261679962140383310746390 28015730702182153953095581547692065
8623272182898205784237964153843850 84965887371429449449610104574521932 81441933472366320208485730593328138 321186309457115495503895515041163 12742672599286616905724618764252 58958736096263341695972763818355
6858702165300054584260149093395650 81441933472366320208485730593328138 81280606135262430736311304061464080 364174925651759906593315353904746 39717731430337377124275131278946 338459027907516435817017644876142
14853038427641765991403101097165 321186309457115495503895515041163 364174925651759906593315353904746 2436680846526401148475626910854 2358239927406459091484099181767 63357455503926877383939109257136
623757372261679962140383310746390 12742672599286616905724618764252 39717731430337377124275131278946 2358239927406459091484099181767 21324665276546699626242455059260 762729084403704620881338302735617
28015730702182153953095581547692065 58958736096263341695972763818355 338459027907516435817017644876142 63357455503926877383939109257136 762729084403704620881338302735617 28263295867563399892764313188015178
```

## 1. Exact scaled copositive exposure and zero-support geometry

Let t=√2, K=Q(t), G=diag(1,t), and put the following six row vectors W_i=(a_i,b_i) in K²:
```
(1,0)
(-3+t,-1-t)
(3-t,2+t)
(0,-162-49t)
(-94-87t,-59+113t)
(4+2t,2-3t)
```
Define S_ij = W_i G W_j^T for |i-j|≤2, S_ij=0 for |i-j|=3, and S_ij=−W_i G W_j^T for |i-j|≥4. All operations are exact in K; order signs are tested by rational comparison of squared coefficients, not floating-point approximation.

This is a genuine positive diagonal rescaling of Afonin–Hildebrand–Dickinson, *The extreme rays of the 6×6 copositive cone*, §5 Case13.1/13.2, p22 [primary](https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf), in the Θ=π all-three-tie sector. Indeed map rows to complex w_i=a_i+i√t b_i and extend w_{i+6}=−w_i. For the first half, z_i=(−1)^i w_i has increasing positive first-quadrant arguments from 0 to arctan(√t(1+t)/(3−t)) to arctan(√t(2+t)/(3−t))<π/2. The second half satisfies W_{i+3}=r_i(t b_i,−a_i), with r=(162+49t,7+40t,t)>0. Thus w_{i+3}=−i√t r_i w_i and z_{i+3}=i√t r_i z_i. The angle list is repeated after three steps, its first-half sum π/2, its full sum π, all adjacent-pair sums<π, and all opposite inequalities are actual ties. The physical opposite scale ratios R_i=√t r_i are not in a common rational quadratic squareclass, e.g. R_0²=t(162+49t)² has a nonzero t coefficient. The earlier common-squareclass criterion therefore also predicts the obstruction, but the proof below is independent of that theorem.

**Copositivity, independently of the source classification.** If S is not copositive, its quadratic form has a negative minimum on the compact nonnegative simplex Σx_i=1. Write I for the nonempty strictly positive support of a minimizer. Stationarity on the relative interior gives S_I x=λ1, Σx=1 and x>0; the value is λ<0 by multiplying by x^T. For each of the 63 possible supports the attached standard-library Fraction replay performs exact reduced row elimination over K on this stationarity system. In all 63 systems λ is a fixed coordinate in every real solution (the calculation checks this). For 58 supports λ≥0. The remaining five supports have the following fixed negative λ and at least one forced strictly nonpositive coordinate, where position means the zero-based position within sorted I:
```
I         λ                   bad positions
0124      (-8723-3481t)/70530          3
0134      (-370501762+148194604t)/98688049 2,3
0135      (-806824-1262402t)/4224607    2
0245      (-1535244+922354t)/530687     1
1235      (3135016-2912638t)/1698601    3
```
Consequently no interior positive stationary solution on any support can have negative value, proving S copositive. The proof uses only this finite exact linear arithmetic and calculus on a simplex.

**Every zero support is an arc.** For any nonzero b≥0 with b^T S b=0, on its positive support I the principal S_I is PSD and singular: since b_I is strictly positive, both ±ε perturbations in every coordinate direction stay nonnegative for small ε; nonnegative quadratic values with zero at b_I imply zero linear part and nonnegative quadratic term in every direction. The replay evaluates all 63 principal minors exactly. The inclusion-maximal PSD subsets are precisely the two alternating triples 024 and 135 and the six cyclic four-row arcs. The alternating triples are nonsingular, and more directly the replay asserts *every PSD singular subset* is contained in a four-row arc. Thus every zero factor is supported within four consecutive lifted row indices. On each such interval, use the lift W_{i+6}=−W_i: the principal S block is exactly the corresponding Gram of lifted W rows with positive definite G, including opposite positions (their dot product is zero). It follows every zero factor b has a signed lift b^- orthogonal to both columns of W. The sign for a physical index i lifted to ℓ is (−1)^((i−ℓ)/6); global sign from moving an arc by six is immaterial.

## 2. Exact real CP factor and rationality

Define six positive minimal ray vectors v_j on I_j=(j−1,j,j+1), using the lifted W rows. Let det denote the 2×2 row determinant. On the three positions set the coefficients
(det(W_j,W_{j+1}), det(W_{j+1},W_{j−1}), det(W_{j−1},W_j)),
choosing common sign making coefficients positive. All other positions zero after reduction modulo6. The actual six vectors in K^6, in physical row order:
```
v0=(-4+17t,-2+3t,0,0,0,1+t)
v1=(3-t,2+t,1+t,0,0,0)
v2=(0,388-15t,388-15t,3-t,0,0)
v3=(0,0,23754+18700t,-41+666t,388-15t,0)
v4=(0,0,0,-118+226t,844+520t,23754+18700t)
v5=(-118+226t,0,0,0,-2+3t,-59+113t)
```
Each nonzero entry is positive and each ray is a zero of S. Every v_j+positive multiple of v_{j+1} on the consecutive arc is likewise a zero, by its two-dimensional local Gram kernel.

Define the 12 matrices B_j=v_j v_j^T for 0≤j<6 and B_{6+j}=v_j v_{j+1}^T+v_{j+1}v_j^T for 0≤j<6, with j+1 mod6. For any z=α+tβ∈K write R(z)=α and I(z)=β. Form the 21×24 rational matrix C with a row for each 0≤i≤k<6 in lexicographic order. Its first twelve entries are I((B_j)_{ik}) and its last twelve are R((B_j)_{ik}). Exact row reduction gives rank19, zero-based free column indices 19,20,21,22,23. Define x∈Q^24 to be the unique solution Cx=0 with those five coordinates (1438211,−72,44,−93,323578); this is an explicit reproducible rational definition, not an existence premise. Let c_j=x_j+t x_{j+12}. Then A0=Σ_{j=0}^{11} c_j B_j has rational entries because Cx=0. The literal A in the theorem is A=L A0, L=3268217715946164613669170; the replay verifies all 36 entries exactly.

Take n=(−4+17t, 2+t, 388−15t, 23754+18700t, 23754+18700t, −118+226t) positive, and g_j=v_j/n_j. Define positive-edge weights e_j=c_{6+j} n_j n_{j+1} and residuals d_j=c_j n_j²−e_j−e_{j−1}. The replay checks all twelve e_j,d_j are *strictly positive* by exact rational comparisons in K, without floating point or dependence on the heuristic search that located x. Now
A=L Σ_j [d_j g_jg_j^T + e_j(g_j+g_{j+1})(g_j+g_{j+1})^T].
This gives an ordinary real nonnegative Gram factor with twelve columns √(L d_j)g_j and √(L e_j)(g_j+g_{j+1}). The source does not claim width12 is optimal. All six mixed arc orientations actually occur. Every factor is a zero of S, checked by actual Gram equations, and ⟨S,A⟩=0. The replay also checks det A≠0 and all entries positive. Therefore A is CP and positive definite; because S is a nonzero copositive exposed certificate and pairs to zero, A lies on the CP boundary.

## 3. Why no rational factorization of any width can exist

For any CP factorization A=Σ b b^T, copositivity and ⟨S,A⟩=0 imply b^T S b=0 for each individual column. By §1, every nonzero factor lies in a consecutive four-row arc. Twist it to b^- using its arc orientation, and sum M'=Σ b^- (b^-)^T. It follows M'W=0. For every diagonal/nonopposite pair i,j, the lifted displacement consistent with both physical indices and absolute value≤3 is unique because |i−j|≠3. Thus the signed product contribution is a *fixed* sign times the ordinary product, independent of chosen zero factor and arc. Therefore M'_{ij}=A_{ij} for |i−j|≤2 and M'_{ij}=−A_{ij} for |i−j|≥4. Only the three opposite matching entries can differ among decompositions.

Apply this construction to the explicit factorization in §2 to obtain its twisted matrix M. It is computed exactly by replacing each v_j with its lift v_j^- in the twelve-matrix basis, using a minus for the v_0^- when pairing with v_5^- because the four-row arc lifts center 0 to center 6. The common coefficient c_j and scale L are unchanged. This is the literal same factorization, not a separately solved PSD completion. The replay verifies MW=0, the fixed rational nonopposite entries, rank4 (rank≤4 by two independent W columns, at least4 by a nonzero principal four-minor), and the exact opposite entry
M_{03}=−160721117423433588204510630533195 + 121440578871152597280658249163040√2.
This is irrational.

Any alternative M'−M is supported on only the three opposite pairs and annihilates W. In row i, its product with W equals (M'_{i,i+3}−M_{i,i+3})W_{i+3}; every W row is nonzero. Hence each opposite difference vanishes and M'=M. If the alternative factorization had all b rational, all their signed lifts b^- would be rational, and M' would have rational entries, contradiction. Finite width m is arbitrary and no minimal rank/factorization uniqueness premise occurs. The same contradiction applies if every ordinary contribution has a rational scalar weight and rational nonnegative generator (the twist retains rational weights).

## 4. Priority and boundary

- Original unrestricted rational CP question Berman–Dür–Shaked-Monderer (2015 §4.1), restated Shaked-Monderer–Dür–Berman (2018 Conj1) and Berman–Shaked-Monderer (2025 §2 Open Problem), was already disproved by Yaroslav Shitov 2026 [Zenodo](https://zenodo.org/records/24126592), and independently Sidney Holden order444 [PF-03 exact repository statement](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/nonnegative-and-positive-factorizations/PF-03/problem.tex). Do not count this as newly solving the unrestricted conjecture.
- Relevant smaller known constructions: AIRR Dec28 v2 order35 rank7 [paper](https://airr.science/papers/ARR-2026-3FW443B13483D80D/versions/v2/); Schubr Dec28 order14 rank12 [primary](https://research.luminaryoddities.org/LO-2026-0821/v/1/read); our prior protected native order11 [existing result](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/LinearAlgebra/RationalCPOrderEleven.html). None of those establishes an order-six example.
- Targeted searches for “rational CP factorization order six counterexample”, Shitov/Holden/Schubr minimum order, EvidencePress/AIRR and core equivalents located no order≤6 counterexample. This is a bounded literature search, not an absolute guarantee. Protected repository search found earlier restricted order-six positive classifications, not a full obstruction.
- Pfeffer–Samper [DCG 2024 Problem6.3](https://doi.org/10.1007/s00454-023-00620-y) explicitly concerns positive-definite strictly positive rational matrices on the order-five CP boundary and asks about square factorizations. This different order and width remain untouched here. In particular **do not claim 6 is minimum possible order** until all ≤5 unrestricted widths are established rational or excluded. The general CP5 question may be open.
- This theorem is independent of DJL real cp-rank order6 and does not claim sharp real cp-rank.

Exact replay: trureturing-experiments, `experiments/rational-cp-order-six-counterexample/replay.py`, 150 lines, standard-library Python Fraction arithmetic only, Git blob 1533ed0e3466a5eda229a41660d0e827b5e688b6, EXIT0. 63 simplex supports, 63 principal minors, 21×24 rational elimination, literal rank6 integer A, 12 strict positive weights, actual exposure, exact irrational M03 and rank4 twist. Independent analytic audit and untouched exact replay independently passed, including all 96 local signed Gram identities and reconstruction of the 12-column real factorization. Written proof + exact replay, not yet Lean kernel settlement.
