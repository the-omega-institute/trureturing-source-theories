# Complete uniform rational DNN allocation criteria for CP6 Cases14–18

## Theorem (all genuine charts, all ranks, all diagonal scales and activity masks)
Let S be a genuine positive-diagonally-scaled and permuted Afonin–Hildebrand–Dickinson exceptional extremal order-six copositive matrix of one of Cases 14–18, with the index permutation undone. Let A be a rational completely positive order-six matrix with <S,A>=0. Then A has a finite rational nonnegative factorization if and only if the following rational convex allocation system has a solution:
```
A = sum_{C in Masks} emb_C(G_C),  G_C symmetric rational PSD, G_C entrywise nonnegative.
```
Here emb_C inserts the principal block into the six physical coordinates and zeros elsewhere. The masks are fixed, independent of angles, diagonal scales, ranks, and real CP factorization:
```
14: 1234, 1245, 2456, 136, 356
15: 1234, 1235, 1246, 2356, 2456
16: 1235, 1245, 1356, 3456, 246
17: 123, 124, 125, 136, 246, 3456
18: 123, 234, 3456, 1456, 1256
```
This is at most 50 scalar unknowns (one symmetric 4×4 block has 10 coordinates) with explicit rational affine constraints, PSD inequalities on blocks of order at most four, and coordinate nonnegativity. No real angles, irrational ray coordinates, exposed local line rationality tests, or factor width variables enter the system. It is an exact finite convex rational-point criterion, not the false assertion that every nonempty SDP with rational coefficients has a rational point. The existing all-order decision theorem (Safey El Din–Zhi convex rational-point algorithm, protected source #2103) can decide this convex rational system; it is not needed to prove its equivalence. A feasible rational allocation gives ordinary rational factors by independent order≤4 rational DNN factorization of each block. Thus this gives the previously unclosed genuine exceptional Cases14–18 in one uniform criterion. Combined with protected Cases1–6,7–12,13,19, all 19 genuine exceptional extremal chart families now have explicit rational factor criteria. It neither says every such A is rationally factorable nor settles other boundary faces/interior with additional requirements, no separate public-open-problem KPI.

## Proof of allocation equivalence
Diananda's DNN=CP theorem in order≤4 (see Afonin–Hildebrand–Dickinson §1 [primary](https://optimization-online.org/wp-content/uploads/2019/11/7489.pdf)), and Shaked-Monderer–Dür–Berman order≤4 rational-factor theorem (also Berman–Shaked-Monderer 2025 Thm2.7(b), credited already in protected #2031), imply every rational DNN block in the table admits ordinary rational nonnegative factors of some finite width. Insert these factors into physical coordinates and concatenate. This proves sufficiency with no dependence on actual angles; even if a listed mask is not a zero support for the chosen chart point, copositivity and <S,A>=0 automatically force every resulting factor to be a true zero. Conversely each factor b≥0 in any Gram factorization of A satisfies b^T S b=0. We prove below its support lies in one of the listed masks. If the factors are rational, partition them by one mask containing their support, then sum their rational outer products on that mask. This gives the stated system. The proof also works over R when all blocks are real, which is a straightforward real allocation characterization of the exposed face.

## 1. General zero support principle and Case14
Nonzero diagonal-congruence scaling does not affect physical zero supports or their compatibility. By the minimal-zero decomposition theorem (Hildebrand 2014 Minimal zeros of copositive matrices, standard decomposition result also used in prior #2097), each zero of a copositive matrix is a nonnegative conic combination of minimal zeros. One can prove directly by taking the principal support of a zero, which is PSD and has the strictly-positive restricted zero in its kernel. A minimal positive support kernel ray can be subtracted with the maximal nonnegative coefficient; the residual is another nonnegative kernel vector on a strictly smaller support (or zero), and induction finishes. The principal PSD assertion follows by two-sided small perturbations inside the nonnegative orthant of the support.
For two minimal zeros v,w, copositivity gives S v,S w≥0 and v^T S w≥0. Compatibility is v^T S w=0, equivalent to S v vanishing on supp w and S w vanishing on supp v. In any conic combination that is a zero, every pair used positively must be compatible since every cross term is nonnegative. Therefore the physical support is contained in the union of a compatibility clique.
Case14 normalized matrix in §5 has entries ±1 and diagonal1, negative graph edges {12,13,14,25,45,36,56}. A PSD submatrix of it is rank one, since its unit Gram vectors have pairwise correlations ±1 and thus are all collinear. Its sign pattern is a split into two opposite classes; for a positive kernel vector both classes nonempty. Consequently its support is an induced complete bipartite subgraph of the negative graph. The maximal such vertex sets are exactly 1234,1245,2456,136,356 (four maximal stars and the unique four-cycle; can also enumerate all 63 supports as replay does). This handles arbitrary scale and every zero, not only minimal rays.

## 2. Literal source chart calculation for Cases15–18
Use the angles (a,b,c,d,e,f,g)=(phi1,...,phi7), omitted unused variables. The exact primary matrices are §5 printed p23 of Afonin–Hildebrand–Dickinson (Optimization Online 2020 PDF page index22); minimal supports are Table1 printed p27. Literal off-diagonal matrices, minimal zeros and all required action identities are encoded in exact replay. For every support triple I, the normalized minimal vector on physical i is sin(phi_jk), where phi_jk is defined by S_jk=−cos(phi_jk), from primary Lemma3.3; for pair12 in Case15 both entries1. All angles in each such sine are in (0,pi) by the primary chart. For checking identities use C(x,T,L)=2 sin(x) cos(T/2) cos(L/2) and D(x,L,H)=2 sin(x) sin(L/2) sin(H/2). The exact entire action tables (including entries not used below) are in companion replay; each identity is checked as a Laurent polynomial in seven independent half-angle phase variables, not numerical sampling or unreliable trigonometric simplification.

The table lists **supersets of potentially zero outside coordinates**; every unlisted outside coordinate is strictly positive. Empty dash means all outside rows strictly positive. These supersets suffice: only possible compatibility is tested, not asserting a possible pair occurs at every parameter.
```
Case 15:
  ray 12   possible 3456
  134      2
  135      2
  146      2
  256      34
  356      2
  456      2
Case 16:
  123      5
  124      5
  125      34
  136      5
  246      -
  346      5
  356      14
Case 17:
  123      -
  124      -
  125      -
  136      -
  246      -
  356      4
  456      13
Case 18:
  123      -
  234      -
  345      6
  145      6
  125      6
  346      5
  146      5
  126      5
```

Here are rigorous signs for every outside action claimed strict, and the exceptional nonnegative inequality reductions where needed. All source angle restrictions are used in their literal strict/non-strict forms.

### Case15
Angles positive; T=a+b+c+d+e<pi, U=b+c+e+f≤pi, f≥a+d. Each C entry in the replay table is of the form C(x,T,L) or C(x,U,L), where 0<x<pi and L is a signed sum of the angles in the displayed total. Thus in the T case |L|≤T<pi, both cos factors strictly positive. The U case is allowed possibly zero, so is included in the potential sets at rows2 or3. For D entries the factor f−a−d≥0, other sine angle a+d+f or a−d+f is strictly between0 and2pi (f≥a+d implies a−d+f≥2a>0; f,a,d<pi and a+d<pi), so entries vanish only at f=a+d, and are allowed.
The only other expression needing positivity is (S v256)_1=−sin(e)+sin(f)cos(b+c)+sin(e+f)cos(a+d). Since b+c+e+f≤pi, cos(b+c)≥−cos(e+f), and since f≥a+d, cos(a+d)≥cos f. Both multiplier sines positive. Therefore the expression is at least −sin e−sin f cos(e+f)+sin(e+f)cos f=0. Equality requires both angle constraints tight, which would imply T=pi, contradicting strict T<pi. Hence that outside row1 is strictly positive. The special pair12 actions at 5,6 are allowed and at3,4 identically zero. This proves the Case15 table without hiding simultaneous tie behavior.
The possible compatibility graph has edges 12--134,12--135,12--146,256--356,256--456 only. Its maximal clique support unions are exactly the displayed five 4-row masks.

### Case16
Angles positive; T2=a+b+d+e+g≤pi, H=d+g−c−f>0, L=d+f−c−g≥0. Put T1=a+b+c+e+f=T2−H<pi. All C terms with T1 are strict by signed-sum bound and all C terms with T2 are allowed possibly zero in table (or their indicated known zeros). D(b,L,H) is nonnegative and possible zero only if L=0; both H in (0,pi) and L in [0,2pi). Entry (S v246)_5=D(f,H,c+d+f−g) is positive: since L≥0, c+d+f−g≥2c>0; and c+f<d+g<pi, d<pi imply c+d+f−g<2pi.
The two further offsupport expressions J125=(S v125)_6 and J356=(S v356)_2 are respectively
−sin b cos g + sin d cos(a+e)+sin(b+d)cos(c+f),
−sin e cos d + sin g cos(a+b)+sin(e+g)cos(c+f).
Because c+f<d+g<pi and b+d,e+g<pi, replacing cos(c+f) by cos(d+g) strictly decreases each. The resulting expressions are sin d[cos(a+e)+cos(b+d+g)] and sin g[cos(a+b)+cos(e+d+g)], respectively, nonnegative since each pair of angles sums to T2≤pi. Thus both original entries strictly positive. This handles an essential potential hidden compatibility 125--356, which must not be included: it would create a spurious 5-row mask.
The possible graph has edges 123--125,124--125,136--356,346--356. The 246 ray is isolated. All maximal clique unions give the five stated Case16 masks.

### Case17
Angles positive; K=d−c−f−g>0 and T2=a+b+d+e+g<pi. In particular d+g>c+f, so T1=a+b+c+e+f<T2<pi. Every C term in the exact action table has both angular arguments (T and L parameters, before halving) of absolute value≤one of T1,T2, including T3=a+b+c+e−f and all signed variants. Thus all C rows strict. D(b,K,d−c+f+g)>0, since second angle positive and <2d<2pi. D(f,K,c+d+f+g)>0 for the same bound (c+f+g<d). J125,J356 are strictly positive by exactly the monotonic comparison in Case16. The only unclassified outside row is1 of ray456; allowing it to vanish creates no further compatibility because opposite action excludes all additional pairs. The identities (S v356)_4=(S v456)_3=0 give the unique possible compatible pair. The maximal clique unions are the 3456 mask and five isolated triples. The potential set does not falsely constrain the sign of the unclassified row.

### Case18
a,...,e>0, T=a+b+c+d+e<pi, −c<f<b. Every nonzero outside-row factor in the exact table is C(x,T,L), where x is one of a,b,c,d,e,b−f,c+f, all strictly between0 andpi (0<b−f,c+f<b+c<pi). Each L is a signed sum bounded in absolute value by T, except L=−a−b+c+d+e+2f and L=a+b−c−d+e−2f. These still lie in (−T,T): substitute lower/upper endpoints f=−c,b and compare the resulting signed sums, then use strict interior f. Thus all nonzero entries strictly positive. The possible graph consists of three disjoint edges 345--346,145--146,125--126 and isolated 123,234. Maximal clique unions are exactly the stated masks.
Together these arguments exclude every zero support of size≥5 in Cases14–18. No all-angle equality treatment was omitted: potentially zero entries deliberately retained give a superset of compatible pairs, and the explicit strict-sign proof eliminates the only larger spurious support. The allocation criterion does not need to decide which optional pairs activate, because copositivity automatically enforces correct activity in any allocated factorization.

## Evidence and prior
Primary Afonin–Hildebrand–Dickinson §5 Cases14–18 and Table1 exact read, no reconstructed chart. Existing protected #2097, #2089, #2100 cover Cases7–12,13,19; #1951,#1953,#1969 cover Cases1–6. Protected #2031/#2023 already establish exact minimum order six, no repetition. All-order rational CP decision method is separate; the present criterion is a direct angle-independent SDP allocation specialized to these five exposed families, with small rational blocks and exact physical support combinatorics. No global historical priority or open-problem KPI. Exact standalone replay /agent_notes/jan02-cp6-cases14-18-dnn-allocation-replay.py EXIT0: 173 exact minimal zero and outside action Laurent identities, all maximal compatibility-clique support masks in Cases15–18, and every Case14 sign split maximal bipartite support. Independent full proof and untouched replay PASS.
