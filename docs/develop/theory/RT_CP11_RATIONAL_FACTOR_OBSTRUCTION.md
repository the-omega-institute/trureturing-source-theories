# Order-eleven exact rational CP obstruction: six-cycle, two event branches, one scalar response

## Attribution and scope

This independently audited construction compresses Scott Schubr's explicit order-14 weighted/ordinary CP field-obstruction framework (eight-cycle and two covariance tests), *Quadratic fields in weighted and ordinary completely positive factorizations*, edition 1, 2026-12-28, DOI 10.5281/zenodo.25738220, https://research.luminaryoddities.org/LO-2026-0821/v/1/read and https://research.luminaryoddities.org/LO-2026-0821/v/1 . His original boundary-matrix example is real rank 12 and cp-rank 17 and has its own field and minimal-face conclusions. Our use of the event/cycle moment encoding, residual covariance method, and field distinction explicitly builds on that paper. The general rational CP conjecture was already disproved (Shitov, Holden and subsequent work); this is a smaller example with zeros, not a second disproof or a new global-open KPI. Eriksson v2, https://airr.science/papers/ARR-2026-3FW443B13483D80D/versions/v2/ , 2026-12-28, has an order-35 strictly positive example; the positive-entry question is distinct and not improved here. The primary records are preprints, not peer reviewed.

Repository-first check: protected Omega source-theories [#1947](https://github.com/the-omega-institute/trureturing-source-theories/pull/1947) is merged at 4868799055a3070c1b9af4b0e46188af96a9458f and supplies the independent order-five affirmative theorem, not this counterexample. Scoped searches on current public preprints/primary records for smaller rational CP obstructions and Omega PRs found no smaller order example, but indexing is incomplete and this is not an absolute priority or minimality guarantee.

**Theorem.** The following integer completely positive matrix of order 11 has real rank 9, real cp-rank exactly 12, and no nonnegative rational Gram factorization of any finite width. The least failing order lies in [6,11] conditional on the order-five theorem in #1947. It has a weighted CP representation with vectors and weights in K=Q(sqrt(3)) of width 13; its least weighted width over K, even if positive weights are allowed to be arbitrary real numbers, is exactly 13. More generally weighted CP over a real subfield F (allowing arbitrary positive real weights, vectors in F) exists iff sqrt(3) is in F; ordinary CP over F exists iff sqrt(3) is a finite sum of squares in F. This last transfer adapts Schubr's field argument, not a new general field theorem. We do not settle the order-six question, strictly positive examples, least failing order, or global rank threshold.

In coordinate order (A,B,Z0,...,Z5,Y1,Y2,Yminus), write the matrix H as

```
312 0 104 104 104 104 104 104 3120 3120 0
0 312 104 104 104 104 104 104 0 0 3120
104 104 208 104 0 0 0 104 1079 1053 1079
104 104 104 208 104 0 0 0 1079 1053 1118
104 104 0 104 208 104 0 0 975 1131 1040
104 104 0 0 104 208 104 0 975 1131 962
104 104 0 0 0 104 208 104 1066 936 1001
104 104 104 0 0 0 104 208 1066 936 1040
3120 0 1079 1079 975 975 1066 1066 31304 31122 0
3120 0 1053 1053 1131 1131 936 936 31122 31512 0
0 3120 1079 1118 1040 962 1001 1040 0 0 31344
```

Work with G=H/624. Brackets denote unnormalized quadratic moments of any column decomposition of G. A weighted representation with nonnegative column vectors is equivalent to ordinary real CP by square-root absorption.

## Explicit real witness

For j=0,...,5 (cyclic indexing), z_j=e_j+e_{j+1} is the edge incidence vector. Let t=sqrt(3)/4, p_j(s)=(1+(-1)^j s)/6. The three contrasts (v_j,u_j,w_j) are respectively (1,1,0),(0,0,1),(-1,1,0),(0,0,-1),(0,-2,0),(0,0,0). All three have zero sum on each parity. Consequently they are rational linear functionals of z_j, since the six-cycle incidence map has precisely the alternating kernel. Explicit coefficient vectors found by fixing coefficient 0 to zero and recursively taking a_{j+1}=value_j-a_j suffice.

Use branch-A conditional contrast W+=(v,u) with edge distribution p_j(t), and branch-B W-=(v,w) with p_j(-t). The means vanish. Their covariance matrices at parameter s are
C+(s)=diag((1+s)/3,1+s), C-(s)=diag((1-s)/3,(1+s)/3).
Put M=[[1/3,-1/4],[-1/4,1]], c=(1/4,1/4)^T, and shorthand C+=C+(t), C-=C-(t). At each edge j take an A-atom with (A,B)=(1,0), Z=z_j, (Y1,Y2)=(10,10)+M C+^{-1} W+_j, Yminus=0, weight p_j(t)/2. Take a B-atom with (A,B)=(0,1), Z=z_j, Y1=Y2=0, Yminus=10+c^T C-^{-1}W-_j, weight p_j(-t)/2. Since 0<t<1/2 and |v|,|w|<=1, |u|<=2, the plus correction magnitude is <3, the minus <3, so the responses are strictly positive on active branches.

The plus branch residual is S=M-M C+^{-1} M. The matrix D=C+-M has diagonal (t/3,t), off-diagonal 1/4; it has positive entries and rank one since t²=3/16. M is positive definite. S=D-D C+^{-1}D is a strictly positive multiple of D: D C+^{-1}D=tr(C+^{-1}D)D for rank-one D, and 0<tr(C+^{-1}D)<1 from C+^{-1/2} M C+^{-1/2}>0. In particular S is positive entrywise and rank one. Add one pure positive Y1,Y2 atom proportional to (1,S21/S11) of weight S11/2 with remaining coordinates zero. This supplies S/2. The negative branch needs no residual, since c^T C-^{-1}c=3/[8(1-t²)]=6/13. Thus there are 13 nonnegative atoms with strictly positive weights, all vectors and weights in K.

The exact independent Q(t) replay uses rational pairs and t²=3/16, verifies all 121 H entries by summation of these 13 atoms, all positivity, trace 96032 and rank 9 by rational elimination. The output has zero t coefficients. This is a constructive mathematical CP factorization, not a numerical optimization or a Lean proof.

## Every finite nonnegative factorization forces t

Normalize any finite nonnegative weighted representation of G by letting h=A+B on each atom. AB has zero Gram entry; h>0 implies exactly one event active. The parity identities
sum_{i even} Z_i = h = sum_{i odd} Z_i
hold on every positive-weight atom because the Gram norms of both differences vanish. Nonadjacent Z coordinates have zero pair moments, so their products vanish atomwise. Hence h>0 has exactly one positive even coordinate and one positive odd coordinate. The pair must be adjacent; both coordinates equal h. If h=0, all Z vanish by nonnegativity. Normalize every h>0 atom by h and change its weight by h²; the remaining h=0 atoms retain their original weights. The total h>0 mass is 1 and each event mass 1/2, from [h²]=1 and [A²]=[B²]=1/2.

The normalized conditional vertex mean of Z is 1/3 for each event because [AZ_i]=[BZ_i]=1/6. Thus for normalized A-edge probability q_j of edge j, q_{j-1}+q_j=1/3; q_j=p_j(s) for a scalar s in [-1,1]. The unconditional mass of each edge j is [Z_j Z_{j+1}]=1/6, so B must have distribution p_j(-s). Inactive Y coordinates vanish on the other event by zero cross moments. Define X+=(Y1-10A,Y2-10A) and X-=Yminus-10B. By direct rational Gram entries and the contrast functionals,
2[X+X+^T]=2[W+X+^T]=M,
2[X-²]=6/13,
2[W-X-]=c.
These use W defined as the contrast linear map on Z; X+ is zero on B, X- is zero on A, and W vanishes on h=0.

On the normalized A event, let E+ denote conditional expectation. If R+ is the original unnormalized h=0 moment matrix of X+, then E+(W+ X+^T)=M and E+(X+ X+^T)=M-2R+. Therefore
C+(s)-M = E+[(W+-X+)(W+-X+)^T]+2R+ >=0.
The two diagonal entries of the left side are (s/3,s), and its determinant is s²/3-1/16; hence s>=0 and s²>=3/16.

Analogously the conditional B moment matrix of (W-,X-) plus a residual supported solely in the X- coordinate coming from h=0 is
\begin{pmatrix} C-(s)&c\\c^T&6/13\end{pmatrix} >=0.
This follows because twice the original B-event mass is 1; the W cross moments come only from B, whereas the residual contributes just to X-². At s=±1 some leading diagonal vanishes although its corresponding c component is nonzero, impossible by PSD principal two-by-two minors. Thus C-(s) is strictly positive definite. Schur complementation gives
6/13 >= c^T C-(s)^(-1)c = 3/[8(1-s²)],
so s²<=3/16. Together s=t.

If H has a rational ordinary nonnegative Gram factor, divide its Gram weights by 624 to obtain a rational-weight representation of G with rational vectors. Each conditional event-edge mass is a rational sum of squared rational h values (times rational weights). Therefore s=6p_0(s)-1 is rational, contradicting t irrational. The same contradiction holds even with arbitrary strictly positive real weights on finitely many fixed rational vectors: solve the finite linear system for the weights by elimination over Q, then approximate its free real parameters by rationals, preserving all finitely many strict positivity inequalities. The exact Gram remains unchanged. More generally this argument works over any real subfield F and forces t in F.

## Exact real cp-rank and weighted order over the quadratic field

All twelve event-edge combinations have positive mass because |t|<1, and each h>0 atom lies in exactly one such combination. Therefore every representation needs at least 12 nonzero columns. For an ordinary real factor, remove the pure-Y+ atom by perturbing the six A-event responses; keep B unchanged. Write J=sum_j 1/p_j(t)=36/(1-t²)=576/13. Pick a real 2-vector b with J b b^T=S (rank-one positive S). Replace X+_j=M C+^{-1}W+_j by X+_j+(-1)^j b/p_j(t). The mean and Z cross moments stay fixed because the total alternating sum and the alternating incidence sum both vanish. In the second moment, the cross terms vanish since each contrast parity sum is zero (equivalently sum_j (-1)^j W+_j=0). The added conditional covariance is J b b^T=S. This exactly replaces the removed residual. Positivity remains because the perturbation magnitude in coordinate i is sqrt(Sii/J)/p_j(t) < 2 sqrt(Mii) <=2 (Sii<=Mii, p_j(t)>1/12, J>=36); the original shift was 10 and its correction magnitude <3. Thus 12 weighted real atoms give an ordinary real Gram of width 12, proving cp-rank exactly 12.

For K-weighted width 12 (even with arbitrary positive real weights), the twelve positive event cells require exactly one term each and no residual. Normalized row coordinates in K remain in K. By the fixed Z cross moment, the six A-cell X+ values must differ from the canonical X+ values by (-1)^j b/p_j(t), since the kernel of the incidence map is alternating. Here b belongs to K² because normalized responses, fixed p_j(t), and canonical values lie in K. The exact second moment then forces J b b^T=S. But
b1²=S11/J=(19t-6)/1728=-1/288+(19/1728)t,
which is positive at t and strictly negative at the conjugate -t. No element of K can have a square with negative real conjugate. Hence 12 impossible over K, and 13 is achieved by the displayed weighted factorization.

## Exact ordinary field condition (adaptation of Schubr §5)

A weighted factorization over any F containing t is furnished by the displayed K vectors and positive K weights. Conversely the finite linear system argument above gives t in F. For ordinary F factorization of H, rescaling by 624 preserves the ordinary finite-width property because any positive rational number and its reciprocal are finite sums of squares of rationals (four-square theorem). With G represented by ordinary F columns, the first diagonal of the plus margin identity is t/3 and is a sum of squares in F: on event A multiply normalized difference W+-X+ by the original h and by the positive rational coefficient 2 via square splitting; on h=0 use 2R+ similarly. Thus t/3, hence t and sqrt(3)=4t, are sums of squares in F.

Conversely if t is a finite sum of squares in F, then t lies in F, and every positive element λ=a+b t of K is a finite sum of squares in F. If its other conjugate is positive, a>|b|t and the rational symmetric matrix
[[a/2,b/2],[b/2,a/(2d)]] with d=3/16
is positive definite. On vector (1,t) this form evaluates to a+bt. Rational LDL decomposition and four-square splitting of its positive rational pivots express λ as a sum of squares in K. If the other conjugate is negative, λ/t is positive in both embeddings, so first express λ/t as a sum of squares in K and multiply by the SOS for t; products of sums of squares are sums of squares. A nonzero algebraic conjugate cannot vanish. All explicit positive K weights are therefore SOS in F, and replacing a weighted column y with columns |a_i|y for λ=sum a_i² produces an ordinary nonnegative Gram over F. This proves the ordinary field iff. In particular the obstruction remains valid over K for ordinary factors, regardless of width; K has sign-changing conjugation. These field statements deliberately credit Schubr's order-14 proof mechanism.

## Reproduction and independent review receipt

Independent hosted exact rational-pair arithmetic: 13 atoms, 121 scaled Gram entries, rank 9, trace 96032, plus and minus covariance and moment identities, both parity null identities, all 12 event-Z and 6 edge-pair masses, exact 12 perturbation controls, and exact negative-conjugate test for width 12 in K. Output:
```
PASS rank=9, trace=96032, entries=121, atoms=13.
S11=-2/13+(19/39)t; S12=19/52-(8/13)t; S22=-6/13+(19/13)t.
J=576/13, S11/J=-1/288+(19/1728)t.
```
The portable companion replay is experiments/cp11-rational-factor-obstruction/exact-replay.js in the companion experiments repository. No Lean verification, external peer-review or absolute worldwide priority claim.
