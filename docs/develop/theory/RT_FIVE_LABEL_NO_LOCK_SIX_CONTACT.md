# RT exact five-label nonuniform signed-rank-one no-lock optimum and six-contact minimum

Dec 29, 2026. Uses source-theories #1516 uniform signed no-lock obstruction and corrected #1519/#1524 (companion explicit experiment erratum #4124) nonuniform four-label CP equality and ≥6 compulsory locks; #1524 explicitly corrects the route-Gram factor. Actual protected trureturing dev 5579f8460ee001c9a5a691fa1d9894421159502e, Blueprint/D5/S3/Quantum/Recovery/Projection/PPTIncidenceDual.md blob 693012ae6e3f7c64035eb86751634c4aeae5734c, and source-theories dev 2c4dcb0ef9cd3c9834afddc203827429de2b9f99 predecessor #1519. The exact physical allocation dual and product-law weak bound are the existing imported mathematical interface. New result: a genuine five-label positive-price, nonuniform signed rank-one, no-lock optimum exists. A rigorous necessary-and-sufficient true contact cone test for the five-label no-lock case yields an exact six-contact minimum across all optimizing laws, whereas ordinary rank and unrestricted CP-rank are both four in the constructed example. Thus five is a genuine boundary of the ≥6 compulsory-lock theorem, not a mere unknown. It does not exhibit a CP-rank gap; it exhibits a strict physical tight-contact count gap.

## 1. Five-label exact contact geometry and route convention

Work in the actual finite incidence caps model: positive integer n_i,k, q_i=min(n_i,k), d_i=q_i/k; croute_ii=n_i q_i, croute_ij=k n_i for i≠j. For a feasible M=tJ+B≥t, 0<t<1, define Cii=Mii and Cij=sqrt(Mij Mji). Assume C−J=w w^T with nonzero magnitudes p_i=|w_i|, all five prices positive, and no bidirectionally active pair. For true product x,y, z_i=x_i y_i, h_i=y_i/x_i on common positive support, exact gate is
 Q=(w^T z)^2+Σ_{i<j}(sqrt(Mij)y_i x_j−sqrt(Mji)y_j x_i)^2.
Every true atom is signed-balanced and mismatch zero. L=Σzz^T, N=Σy_i² x_j², with any atom weights absorbed into factors. Actual route constraints Nij≤croute_ijπ_j, equality at B_ij>0. Crucially, N_ij=(Cij/Mij)Lij, so active upper Mij=Cij²/t gives Lij=(Cij/t)Nij. This is the corrected #1524 convention. Reverse route then satisfies Nji=(Cij/t)^2 Nij. All diagonal Nii=Lii=n_i q_iπ_i.

By §7 of #1519 (unaffected by correction), no-lock strictly decreasing W_i=π_i/n_i order is alternating, with all true factor supports of size≤3. Relabel signs (+,−,+,−,+) (overall sign irrelevant). Every same-sign pair is active upper, forced co-supported, and within that atom an opposite sign must be strictly price-intermediate. Compulsory consecutive triples are 123,234,345, with exact gain identities t C13=C12 C23, t C24=C23 C34, t C35=C34 C45. The long same-side pair 15 must use position2 or4 as opposite intermediate. Comparing to compulsory triples gives p5=p3 in the first case, p1=p3 in the second. If both equalities hold, then consecutive four-label compatibility 1/p1+p3=1/p4+p2 and 1/p2+p4=1/p5+p3 imply p2=p4=p3: indeed with p1=p3=p5=c, set b=p2,d=p4, then b+1/d=c+1/c=d+1/b, so (b−d)(1+1/(bd))=0; b=d and b+1/b=c+1/c, opposite bc<1 gives b=c. Uniform theorem #1516 forbids no-lock. Therefore exactly one long-pair choice possible in a nonuniform no-lock optimum. Up to reflection of the ordered labels, assume p5=p3 ≠p1, so only triples 123,125,234,345 are allowed. Each is compulsory by its same-side pair. Reflection is used here only for contact-cone classification, not for claiming a physical invariant under transposition. Every other atom consists of one opposite pair. Singletons cannot be tight when all p_i>0.

## 2. Exact true contact cone criterion: path lifting

Write X=diag(p)Ldiag(p)/k (positive scale harmless), which is entrywise nonnegative symmetric with Xs=0 for s=(1,−1,1,−1,1). At Gram level every tight atom scaled product vector is nonnegative and balanced. For a pair support it equals a positive coefficient on the signless incidence vector of one opposite edge. For a triple support it is a nonnegative sum of two such edge vectors meeting at the unique opposite-sign center, with the two coefficients equal to the two same-sign endpoint coordinates. Exactly four triple types are permitted above. Let E be the signless 5×6 incidence matrix of opposite edges in order (25,12,23,34,45,14). The first five edge indices form a path of permitted adjacent interactions: 25↔12 from125, 12↔23 from123, 23↔34 from234, 34↔45 from345; edge14 is isolated. Thus any true law lifts to a completely-positive edge matrix T with only those four offdiagonal entries. Let g=X13,h=X15,j=X35,l=X24 (all strictly positive), and define the path block
 Tdiag=(X25−h, X12−g−h, X23−g−l, X34−j−l, X45−j),
 Toffdiag=(h,g,l,j).
 The isolated coordinate has T66=X14.
This lift is uniquely forced by offdiagonal moments: same-sign moments give the four indicated edge-covariances, opposite-edge moments give edge diagonal plus incident edge-covariances. With these definitions E T E^T has exactly the offdiagonal entries of X. Since both have signed kernel s (each incidence vector is balanced), their diagonals must agree too. No hidden free variables.

Hence a true Gram law exists iff T is PSD and X14≥0, with the stipulated support/gain compatibility and actual route domination. Necessity follows from its lift as a Gram. Conversely a positive semidefinite tridiagonal with strictly positive offdiagonal has all proper leading Schur pivots positive and final pivot nonnegative: any zero proper pivot with nonzero adjacent offdiagonal would violate PSD Cauchy. Cholesky eliminates along the path (or any leaf order), its nonnegative columns supported on adjacent path indices, and the isolated entry is a singleton factor. The resulting edge factors lift to pairs or listed triples. Their support gains are compatible by compulsory triple equations, so choose h_i positive with pair ratios h_j/h_i=Mij/Cij on that support (pair always, triple by compatibility), rescale scaled vector by sqrt(k)/p_i to obtain z_i, and x_i=sqrt(z_i/h_i), y_i=sqrt(z_i h_i). Signed balance and mismatches vanish exactly. Thus every factor is a true contact, and recovered N is uniquely determined by L and mismatch. This also proves the exact minimum number of true contacts at this fixed price ray is rank(T): any lift by m atoms has rank≤m, and the nonnegative path Cholesky with zero final column omitted attains rank. In actual full-positive no-lock regime g,h,j,l>0, so degeneracy is limited to final pivot zero and optional isolated X14=0; no zero proper pivots can represent feasible law.

A scalar iff test uses leaf order 25,45,12,23,34:
 P=X25−h>0, Q=X45−j>0;
 x_h=h²/P, x_j=j²/Q;
 x_g=X12−g−h−x_h>0;
 y_g=g²/x_g, x_l=X23−g−l−y_g>0;
 y_l=l²/x_l, res=X34−j−l−x_j−y_l≥0;
 X14≥0.
Each of these is exactly a Schur pivot or leaf update in T, so necessity and sufficiency include all boundary cases indicated. With res>0 and X14>0, rank(T)=6. This criterion is a true contact cone, not unrestricted CP membership of X. It applies for either p5=p3 or reflected p1=p3 case. No search was used to establish the iff.

## 3. Literal algebraic no-lock physical example

Take k=200, n=(3,34,161,131,119), all deficient q_i=n_i. Let c=1/20000 and unknown R in the rational interval
 1545351566539/10^12 < R < 1545351566540/10^12.
Define d=Rc, b=c/(1+c²−cd), a=1/(1/d+b−c), p=(a,b,c,d,c), signs (+,−,+,−,+). Put
 Cij=1+s_i s_j p_i p_j, t=(1−cd)^2/(1+c²),
 Mii=Cii, Mij=Cij²/t for i<j, Mji=t.
By direct expansions from definitions, t C35=C34 C45, t C24=C23 C34, t C13=C12 C23 and t C15=C12 C25. For example p2=c/(1+c²−cd) solves compatibility t C24=C23 C34; p1=1/(1/d+b−c) then gives t C13=C12 C23. Thus all four triple gains consistent. Exact replay checks literal identities at multiple rational R values as supplementary controls; these are identities of rational functions, not approximate interpolation. The interval certificate proves a≠c, all p positive, 0<t<1, all cross Cij>t (minimum surplus in [4256,4257]/10^12). In particular every upper offdiagonal is active and every lower is floor, no locks; all own diagonal Bii=1+p_i²−t>0.

Let U_i=p_i n_i, d_i=n_i/k, and put V5=1. Define R as the unique root in the above interval of the rational function
 D5(R)=d5 U5 + Σ_{i<5}s_i U_i C_i5/t.
All denominators are nonzero there. Exact rational endpoint signs positive, negative and derivative upper bound −6400000/10^9 (outward interval enclosure [−6400001,−6400000]/10^9). Therefore IVT and strict negative derivative give existence and uniqueness, no reliance on numerical root finding. For j=4,3,2,1 recursively set
 D_j=s_j d_j U_j+Σ_{i<j}s_i U_i Cij/t,
 V_j=−U_j (Σ_{i>j}s_i V_i Cij/t)/D_j.
The interval certificate proves D1,D2,D3,D4 have strict signs +,−,+,− and each V_j>0. Define π_i=V_i/p_i, W_i=V_i/U_i and scaled Gram X by
 Xii=d_i U_i V_i; Xij=Xji=(Cij/t)U_i V_j for i<j.
Then Xs=0 exactly by the recursion and D5 root. In particular L=k diag(1/p)Xdiag(1/p). Every upper active N_ij=(t/Cij)Lij=k n_iπ_j, own Nii=n_i²π_i. Reverse floor Nji=(Cij/t)^2 N_ij≤k n_jπ_i iff W_i/W_j≥(Cij/t)^2; the interval replay proves all ten inequalities strict. Thus all route upper bounds and active equalities exact, and descending W.

For the scalar contact test §2, exact rational outward intervals (numerators over 10^9) are:
 P∈[1468197,1468198]/10^9; Q∈[2072052,2072053]/10^9;
 x_g∈[795666387,795666388]/10^9; x_l∈[128385348,128385349]/10^9;
 res∈[300675674,300675676]/10^9;
 X14∈[48737680,48737681]/10^9.
All strictly positive. Thus T positive definite on all six edge indices, and exact six true contacts by Cholesky as above. No approximate vector equality used to infer tightness. All these enclosures are reproduced using rational outward-rounded dyadics of denominator 2^140, and actual root is enclosed by exact IVT and derivative.

Physical caps set exactly to actual total spend, as in prior finite capped incidence examples:
 γ_j=n_j²(Cjj−t)+Σ_{i<j}k n_i(Cij²/t−t).
The five cap enclosures (over 10^9) are [145,146], [22348,22349], [451882,451883], [884492,884493], [1455259,1455260], all strictly between0 and1. Thus this is an actual single-row integer incidence with calibrated residual source caps; no claim those arbitrary algebraic residual caps are realizable by an uncalibrated extra integer private-row construction. For this calibrated capped incidence threshold the exact primal row M satisfies the physical allocation/gate constraints. Every constructed product is truly tight, so Σ Mij Nij=Σ Lij; active equality gives
 Σ Lij=t Σ Nij+Σ_j π_j γ_j.
Normalize the whole law and price vector by positive ΣN. The existing product-law weak dual gives t as exact optimum (and the construction attains it), no dual minimax assumption required.

## 4. All optimizing price laws and precise gap

For any optimizing certificate of this same capped incidence problem, complementary equality with the given feasible M forces every participating atom true tight and active route equality plus cap-price equality. At least one π_i is positive, since a zero price vector implies all N vanish, violating normalization. Every active upper route i→j into a positive-price label j forces the predecessor i co-supported in some true factor (Nij>0), so its diagonal moment and hence π_i positive. Thus positive support is a prefix of the strictly upper active orientation. If largest positive label j<5, the Xs=0 equation on that last priced row (all later moments zero) would require D_j=0; interval proof above shows D1..D4 nonzero. Therefore all five prices positive. For this full support all active upper moments determined by V_j, diagonal by V_j, and signed kernel gives the same backwards recursion from V5>0. Hence the price ray and scaled Gram X are unique up to common scaling, without any auxiliary rational anchors. Every optimum certificate has the same positive definite six-edge lift T up to scaling. Minimum of six true contacts follows across all maximizing laws, not just a selected price ray.

Since T positive definite and the five-vertex signless bipartite incidence E has rank4 (its columns span the signed-balanced hyperplane because the edge graph is connected), X=ETE^T has rank4. Its unrestricted CP-rank equals four for this witness: remove the nonnegative rank-one Schur column corresponding to index1, leaving entrywise positive PSD rank3 residual A; remove its first index (original2) likewise, leaving entrywise positive PSD rank2 residual B. Interval proof gives minimum entry of A≥1460126/10^9>0, B≥3528674/10^9>0. A rank-two entrywise nonnegative PSD Gram has a two-column nonnegative factor by planar-sector rotation as in corrected #1524 §1. Add the two eliminated nonnegative columns to obtain four unrestricted CP factors. Ordinary rank lower bound gives equality. These four unrestricted factors need not be true tight contacts (indeed six required). Thus the example is a strict 6 versus 4 constrained-contact-count separation, not a CP-rank gap, and exactly refutes a universal nonuniform compulsory-lock statement at arity five. No claim about arbitrary ordinary CP-rank gap existence or unrestricted RT.

## 5. Exact replay receipt and independent audit status

Author replay uses exact Fraction arithmetic for endpoint root signs, derivative intervals, all positive numerical bounds and three independent rational endpoint/midpoint route-conversion panels (60 individual directed route checks including active upper and inactive reverse); corrected Cij/t convention explicitly reconstructs N from L using Cij/Mij. All interval sign and pivot assertions PASS. Independent full mathematical proof audit and complete exact replay PASS. The independent reviewer additionally expanded all four rational gain identities symbolically to zero, checked unique edge lift/prefix price forcing and the corrected route factor, and reproduced the rational interval enclosures exactly.
