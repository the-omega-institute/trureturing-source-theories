# RT: arbitrary diagonal-scaled signed rank-one geometric mean excludes four-label CP-rank gaps

Dec 29, 2026. Follow-up of uniform signed physical-lock theorem #1516, common-gauge/Horn theorem #1514, and physical low-rank tests #1502/#1508. This time the signed magnitudes are arbitrary positive reals, not uniform. In any actual finite integer incidence optimum whose four-label geometric-mean gate slack is rank-one signed PSD, the ordinary completely-positive Gram moment L has unrestricted CP-rank equal to ordinary rank. No common contact gauge or symmetry of M assumed. This does not bound the physical tight-contact count by rank, nor cover higher arity or arbitrary copositive slack.

## 1. A square-kernel Schur pivot lemma

Let F be a real symmetric entrywise nonnegative PSD 4×4 matrix with F(1,−1,1,−1)^T=0. Write the offdiagonal entries as a=F13,b=F24,c=F14,d=F23,e=F12,f=F34. Suppose all diagonal entries are positive. An exact nonnegative Schur pivot at an index i means the Schur residual obtained by deleting the i-th row and column and subtracting the rank-one term F_{−i,i} F_{i,−i}/Fii is entrywise nonnegative. It is automatically PSD of rank rank(F)−1. Because the original kernel equation persists after eliminating i, a residual row corresponding to the remaining index of the same sign equals the sum of the two opposite-sign residual rows. Thus only the offdiagonal of the two opposite-sign indices needs to be checked: if nonnegative, the other two offdiagonals are that entry plus one of the nonnegative diagonals. Consequently the four exact pivot conditions are
  i=1: b F11 ≥ e c;
  i=2: a F22 ≥ e d;
  i=3: b F33 ≥ d f;
  i=4: a F44 ≥ c f.
There are no omitted offdiagonal conditions. The removed rank-one vector F_{:,i}/sqrt(Fii) is nonnegative. Any nonnegative PSD matrix of rank≤2 has a nonnegative Gram factor using exactly its rank many columns: a rank-two planar Gram representation has vectors in an angular sector of width≤π/2 by pairwise nonnegative dot products, since after choosing one nonzero direction at angle zero the others lie in [−π/2,π/2], and their largest and smallest angles differ by≤π/2. Rotate into the first quadrant. Rank one is immediate. As rank(F)≤3, any successful pivot therefore proves cp-rank(F)=rank(F), by adding one nonnegative column to the residual factors.

An entirely intrinsic sufficient condition is ab≥cd: if all four pivot inequalities fail strictly, their product gives
 e² f² c² d² > a² b² F11 F22 F33 F44 ≥ a² b² e² f²,
where the last inequality is PSD Cauchy on pairs 12,34. Strict failures imply e,f,c,d>0, so cancellation gives cd>ab. Thus ab≥cd ensures a pivot. The physical theorem below does not rely on this sufficient condition (indeed generic upper routed moments can have ab<cd).

For completeness, an entrywise nonnegative PSD matrix of order≤3 has cp-rank=rank. If any diagonal vanishes delete its zero row/column. At order3 and positive diagonals, at least one Schur pivot has nonnegative residual offdiagonal: all three strict failures would give F12 F13 F23>F11 F22 F33 after multiplication and cancellation, contradicting the product of the three PSD Cauchy inequalities. Then apply the rank-two Gram argument. Nonnegative row duplication and positive diagonal scaling preserve both ordinary rank and CP-rank (principal restriction and nonnegative factor lift), as does deleting a row known to be a fixed nonnegative linear combination of retained Gram rows.

## 2. Actual recovery equations and reduction of sign patterns

Use the actual incidence row convention: n_i,k positive integers, q_i=min(n_i,k), d_i=q_i/k, price π_i≥0, W_i=π_i/n_i, and source costs c_ii=n_i q_i, c_ij=k n_i for i≠j. Feasible row M=tJ+B≥t, 0<t<1, with actual nonnegative branch budget contributions c_ij B_ij and total source cap γ_j≥Σ_i c_ij B_ij, γ_j≤1. The law has common support at each product factor and true contacts x,y with z_i=x_i y_i, L=Σ atom z z^T (weighted sum), N=Σ atom y_i² x_j², route upper N_ij≤c_ij π_j with equality at B_ij>0. Here all positive Gram/moment normalizations are the conventional ones of IncidenceRecoveryCone/PPTIncidenceDual. Define C_ii=M_ii,C_ij=sqrt(M_ij M_ji), and assume C−J=w w^T with a real signed vector w. The exact gate identity is
 Q_gate=(Σ_i w_i z_i)^2+Σ_{i<j}(sqrt(M_ij)y_i x_j−sqrt(M_ji)y_j x_i)^2.
Every true contact satisfies w^T z=0 and vanishing mismatch, giving
 Lw=0, N_ij=(C_ij/M_ij)L_ij, N_ij N_ji=L_ij²,
 including pairs absent from support. Zero price forces Nii=0 and removes that label from every true factor; positive price implies Mii=1+w_i²≥1>t and exact positive diagonal Lii=n_i q_i π_i. Thus if at most three labels priced, §1 already settles the claim. Restrict to four positive-priced labels.

If w=0, C=J and all Mii=1; this degenerate case does not impose a signed kernel and is not part of the rank-one theorem. It can be excluded by explicitly requiring rank(C−J)=1. If w≠0 but has no positive or no negative entry, signed balance cannot hold with a positive Lii for a label of that sign; thus both signs exist. If either sign occurs only once, the corresponding factor coordinate is a fixed nonnegative linear combination of coordinates of the opposite sign, even with some w_i=0. Deleting that coordinate and lifting by the nonnegative relation preserves rank and CP-rank, leaving order≤3. Only the 2+2 nonzero sign pattern remains.

A bidirectionally active pair immediately locks: its product N_ijN_ji=k²n_i n_j π_i π_j, while Lii Ljj=n_i q_i n_j q_j π_i π_j≤that product. PSD Cauchy forces equality, q_i=q_j=k and proportional normalized Gram rows. Positive diagonal scaling and deletion preserve rank/CP-rank; order≤3 settles it. Hence only the case with NO both-active pair remains.

## 3. Strict price ordering and compatible triples

Set p_i=|w_i|>0 and s_i=sign(w_i). Then Cij=1+s_i s_j p_i p_j≥t>0. For a same-sign pair Cij>1>t, exactly one route is active. If i→j is that route, Mji=t, Mij=Cij²/t, and Aij=Cij/t>1. As in #1516, Nji/Nij=Aij²; upper equality Nij=k n_i π_j and reverse domination Nji≤k n_j π_i yield W_i/W_j≥Aij²>1. Thus each singly active route strictly decreases price W. For opposite-sign pairs Cij<1, Aij∈[1,1/t); if inactive both routes are floor and Aij=1. In a co-contact h=y/x has pair ratio h_j/h_i=Mij/Cij. For any active same-sign pair, the upper equality forces Lij>0, hence a true co-contact containing both labels and, by signed balance, at least one opposite-sign label. If that opposite label has W outside the strict interval between the endpoints, the product of its two cross pair ratios has magnitude at most max(A_il,A_lj)<1/t (one forward and one backward, allowing equality of prices only at an inactive floor pair). The same-side gain or its reciprocal requires magnitude max(h_j/h_i,h_i/h_j)=Aij>1/t. Contradiction. Thus the opposite label is strictly intermediate, and both cross routes on the path must be active (if one inactive, the same gain cannot exceed 1/t).

Apply this to each of the two same-sign pairs. Each must have an opposite label strictly between its endpoints in price. The four prices are consequently strictly ordered with alternating signs: if the second negative is not outside the interval of positives, no positive can lie strictly between the two negatives; it cannot tie an endpoint either, for the same reason. Relabel so W1>W2>W3>W4 and signs (+,−,+,−), up to global sign reversal. Then 12,23,34,13,24 are active upper routes, and the compulsory triples 123 and 234 give
 t C13=C12 C23,   t C24=C23 C34.
The cross pair 14 may be active upper or inactive (in which case C14=t); it cannot point backward because of strict W. There is no assumption that all six pairs are active. The compatibility also implies 1/p1+p3=1/p4+p2 by equating the two formulas for t and cancelling C23>0, expanding and dividing by p1 p4>0. No need to solve this relation.

## 4. Physical pivot test and exact deficient-middle cap obstruction

Let F=diag(p_i) L diag(p_i), so F has the square kernel in §1. Set U_i=p_i n_i, V_i=p_i π_i, W_i=V_i/U_i, d_i=q_i/k. Then
 Fii=k d_i U_i V_i;
 Fij=k t U_i V_j/Cij on active upper i<j;
 F14≤k t U1 V4/C14 (valid also if both floor).
The five active moments are strictly positive. The middle pivot ratios are exactly
 (F13 F22)/(F12 F23)=d2 C12 C23/(t C13)=d2,
 (F24 F33)/(F23 F34)=d3 C23 C34/(t C24)=d3.
If either middle label is full reference rank, d2=1 or d3=1, its pivot works. Suppose BOTH are deficient, n2,n3<k; hence integer k≥2 and 1≤n2,n3≤k−1.

Assume for contradiction that the endpoint pivots 1 and 4 also fail. Using upper bound F14 (which need not be active), the failures imply
 d1 W1/W2 < t C24/(C12 C14),
 d4 W3/W4 < t C13/(C34 C14).
PSD Cauchy on active pairs 12,34 gives
 d1 d2 W1/W2 ≥ t²/C12²,
 d3 d4 W3/W4 ≥ t²/C34².
Combine to force d2>t C14/(C12 C24), d3>t C14/(C34 C13). Write α=C13 C24/(C14 C23). Multiplying and substituting the two triple equations gives strict
 d2 d3 > (C14 C23/(C13 C24))² = α^(−2),
 i.e. d2 d3 α²>1.

But same-sign active route i→j has B_ij=Cij²/t−t>1/t−t. Its actual cost k n_i≥1 and cap γ_j≤1 imply t>1/2 (for t≤1/2 the indicated route alone exceeds 1). For Aij=Cij/t we have A14≥1 and A23>1, so α=A13 A24/(A14 A23), and
 α²<A13² A24².
Actual caps on active 1→3 and 2→4 separately give
 k n1 t(A13²−1)≤γ3≤1,    k n2 t(A24²−1)≤γ4≤1.
Thus α² < (1+2/(k n1))(1+2/(k n2)) ≤(1+2/k)(1+2/(k n2)).
Since d2d3=n2 n3/k², multiplication yields
 d2d3 α² < (n3/k²)(1+2/k)(n2+2/k)
 ≤ ((k−1)²/k²)(1+2/k)(1+2/[k(k−1)]) ≤1.
The last inequality is exact for every integer k≥2 (including equality in the relaxed scalar bound at k=2); subtracting the product from 1 gives (k−2)²/k⁴. All preceding strict inequalities remain strict at k=2. This contradicts d2d3 α²>1. Therefore at least one endpoint pivot works whenever both middle labels deficient. This completes the arbitrary nonuniform signed rank-one four-label CP-rank equality proof.

## 5. Scope and meaning

This settles the minimal K2,2 square-kernel CP-gap candidate for arbitrary diagonal scaling *within actual physical integer incidence constraints*. It is stronger than the uniform no-lock impossibility: for nonuniform scales, we do not assert a lock exists, only a CP factorization using ordinary rank many columns. It neither implies those replacement columns are true tight contacts nor rules out constrained contact counts greater than rank. No result is claimed for rank-zero C−J, ambient arity≥5, other geometric-mean slacks or unrestricted RT. Existing uniform locked and partial-price examples in #1516 remain valid; any nonuniform locked example must likewise be handled separately, not inferred from the theorem. Exact replay and independent proof audit requested.

## 6. Exact replay and source audit

Library-first inspection used protected trureturing dev 0a212d453763a5fb10767403967367fe35e8e9ec, Blueprint/D5/S3/Quantum/Recovery/Projection/IncidenceRecoveryCone.md (blob 851b37255ec4860dd8e345f4ea947db6a25d9854) and PPTIncidenceDual.md (blob 693012ae6e3f7c64035eb86751634c4aeae5734c), including the actual row quartic/physical allocation dual interfaces. Prior #1516 source blob 4a59039a564b4c535812a8deeae2eea6e5a0569c is present on source-theories dev; #1514 blob e4c5236f5c5d7eebcba1b0dde0a57bec7228eea0 likewise. The new complete CP factor theorem is mathematical, not yet Lean-certified.

Author exact replay confirms 3,962 square-kernel matrices, 15,848 pivot equivalences and rank drops, 259 intrinsic sufficient-condition instances, and 82 no-pivot bare mathematical matrices. In particular the four cross-pair indicator columns give rank3 and CP-rank4 in the uncalibrated square moment: both same-side entries vanish, so each nonnegative factor covers at most one cross edge, requiring at least four, and four given factors suffice. This verifies that the physical result is not merely an abstract rank3 CP fact.

The deficient-cap bound was replayed on 374,250 integer controls, and the physical algebra on 10,601 compatible parameter panels (2,400 explicitly separate formal-floor algebra controls, not asserted geometric or actual optima). All 10,601 passed the two necessary pair-Cauchy inequalities by construction; 5,240 passed the two selected route cap tests, 6,053 were both-middle-deficient. Sixteen candidate parameter panels with failed endpoint pivots necessarily failed the cap tests, confirming nonvacuity of that implication. No candidate parameter matrix was asserted to be a whole actual PSD optimization law. Separate exact actual examples: 96 full-positive nonuniform locked and 40 partial-support rank-one optima, 2,176 routes, 544 caps, all exact dual equalities and square mismatch checks. For instance w=(1,−2,4,−3)/1000, n_i=k=π_i=1, t=1−32/10^6, M=C, x=y=ones gives a full-positive exact locked optimum, every route active, cap 4(1−t)=128/10^6 per source. All tests PASS. Independent mathematical proof audit and final full exact replay PASS, including the literal nonuniform locked example and the distinction between formal-floor panels and actual physical networks.

## 7. Arbitrary-arity no-lock obstruction for at least six positive prices

Now let the signed rank-one row have arbitrary finite arity, assume every positively priced label has nonzero signed magnitude p_i, both signs occur and no bidirectionally active pair on the positive-price support. The restriction to that support is justified as in §2. (If zero magnitude labels occur among positive prices, this extension is not asserted; the four-label theorem still handles them.) On every same-sign pair at least one route is active and the co-contact forces an opposite-sign label strictly between the endpoints in W, with both cross gains strictly active, by the exact §3 proof. Same-sign prices cannot tie. A level with tied opposite-sign prices would contain both signs; any neighboring distinct price level shares one sign with it and supplies a same-sign pair with no strictly intermediate level, contradiction. A support with ≥3 labels has at least two price levels because one same-sign pair exists. Thus all W distinct, and the strictly decreasing order alternates signs: otherwise adjacent labels of the same sign have no possible intermediate opposite label. Every pair of same-sign labels at separation two has exactly its middle label available as opposite intermediate, forcing a true triple and its gain identity. This also proves any true contact has support≤3: in the ordered set of labels of that actual atom, same-sign pairs require an opposite atom label strictly between by the gain rule, so signs alternate there; four consecutive atom labels would have gain from first to third >1/t (same sign) and third to fourth ≥1, giving first-to-fourth gain >1/t despite their opposite sign gain <1/t. No claim that all possible triples are actual contacts.

Take any six consecutive magnitudes (a,b,c,d,e,f)>0 in the strictly ordered alternating signed support. Then the four compulsory consecutive triples, comparing their formulas for t exactly as in §3, imply
  1/a+c=1/d+b,     1/b+d=1/e+c,     1/c+e=1/f+d.
All products of opposite-sign magnitudes are strictly below 1 since Cij=1−p_i p_j≥t>0. The same-sign pair at positions 1,5 must have an opposite intermediate atom label at position 2 or 4 (no others are between). If position 2, comparing t(1+ae)=(1−ab)(1−be) with t(1+ac)=(1−ab)(1−bc) gives e=c (equivalently, equality of the strictly increasing versus decreasing linear functions in the terminal magnitude). If position 4, compare to compulsory 345 instead to obtain a=c. Likewise the pair positions 2,6 has intermediate opposite label 3 or 5, giving f=d or b=d, respectively. These cover all co-contact possibilities, including when both choices are present.

In the cases (e=c,f=d), (e=c,b=d), and (a=c,b=d), respectively the third, second, or first displayed equations give x+1/x=y+1/y for consecutive opposite magnitudes x,y (c,d or b,c). Since xy<1, the factorization (x−y)(1−1/(xy))=0 forces x=y. Substitution in the other two equations then makes all six equal. In the remaining case a=c,f=d, the first and third equations give b=1/c+c−1/d and e=1/d+d−1/c. The middle gives (e−b)/(be)=c−d, while direct subtraction gives e−b=(c−d)(2/(cd)−1). If c≠d, cancellation implies be=2/(cd)−1>1, impossible because positions 2,5 have opposite signs and be<1. If c=d, again b=e=c and all six equal. Thus every six-consecutive block has one common magnitude. For m≥6, sliding the block and using its five-label overlap makes all m magnitudes equal. For this uniform slack the actual integer-cap no-lock impossibility is already proved in #1516 (the two-sign same-magnitude uniform a=p², necessarily 0<a<1 by opposite C≥t). This contradicts our no-lock hypothesis. Consequently any such actual row with at least six positively priced nonzero-magnitude labels (and no other positive-priced zero-magnitude label) MUST have a bidirectionally active pair. In fact the six-block equality is an algebraic consequence of gain/contact/price compatibility alone before integer caps are applied. Larger-arity locks compress a pair but do not force CP-rank equality when the reduced order exceeds four. The five-label no-lock case remains open here, as do positive-priced zero-magnitude extensions.

Independent §7 mathematics and final full exact replay PASS: 21,127 positive six-label consecutive-compatible panels, 29 long-pair-compatible panels all uniform (29 instances of each of the four branch implications), and 3,192 exact remaining-corner identities. The previous proof and replay receipts remain unchanged.
