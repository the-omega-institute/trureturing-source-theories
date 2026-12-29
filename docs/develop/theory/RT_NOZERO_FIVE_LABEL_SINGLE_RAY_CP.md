# Five-label full-cross single-ray no-zero CP equality, without reciprocity

Dec30 2026. Prereg dec30-rt-nozero-five-label-single-ray-cp-prereg.md. Uses actual physical moment orientation and four-label square-kernel nonnegative Schur pivot sufficient criterion from protected source-theories #1524 RT_NONUNIFORM_SIGNED_RANK_ONE_FOUR_CP.md blob ea147f394a2beda4519b33113abfb9e77e85faca §§1–2 (intrinsic criterion independent of geometric slack rank); actual normalized price order #1610; no-reciprocity coalescing-pair geometry/alternation and exact middle floor iff same signed ray from dec30-rt-nozero-fullcross-orientation-proof.md. This is a genuinely actual CP equality result in a restricted five-label no-zero rank2 branch, not just angular degeneration. No full arbitrary five/six-label RT claim.

## Statement

Take any sequence of actual PSD rank2 no-bidirectionally-active optimal recovery rows on positive-price support, no zero features, t→1, η=max| ||w_i||²/(1−t)−1 |→0, directional limit the full orthogonal signed cross. Assume exactly five actual positive-price labels in each sufficiently late row and the four oriented clusters each consist of one distinct actual signed ray (copies need not have equal magnitudes, no reciprocal partner assumed). Then eventually CP-rank(L)=rank(L)≤3. In particular these five-label full-cross single-ray rows cannot form a genuine near-unit ordinary CP-gap sequence. We do not assert exact same-ray geometry follows merely from limiting directions.

## Exact geometry and positive elimination

Four clusters nonempty and five labels means exactly one duplicated oriented cluster S. Its two labels a,b on the SAME signed ray have W_a>W_b since C_ab>1. Rotate this ray horizontal positive. Their mandatory actual co-contact has one intermediate from each orthogonal cluster, uniquely the two singleton labels x,y; both W strictly between W_a,W_b. The middle C_xy=t by the prior floor equivalence (does not assume reciprocal features). Thus the actual horizontal projections of w_x,w_y are equal, and strictly negative by exact positive balance within this contact. Their perpendicular components are nonzero with opposite signs for late rows. The remaining label z in opposite cluster to S has strictly negative horizontal projection and arbitrary signed perpendicular component. Reflect perpendicular coordinate and interchange names x,y if necessary so z's perpendicular component is nonnegative, x positive and y negative. Write
 w_a=(A,0), w_b=(B,0), w_x=(−H,α), w_y=(−H,−β), w_z=(−Z,ζ)
with A,B,H,α,β,Z>0, ζ≥0. These are actual unnormalized features; no lower bound on H or ζ is needed.

For every true product vector u (all five coordinates nonnegative, zeros permitted), exact feature balance gives
 β u_y = α u_x + ζ u_z,
 A u_a+B u_b=H u_x+H u_y+Z u_z.
Hence u_y is a fixed NONNEGATIVE linear combination of the retained coordinates u_x,u_z. Substitute:
 A u_a+B u_b = D_x u_x + D_z u_z,
 D_x=H(1+α/β)>0, D_z=Z+H ζ/β>0.
Thus removing y and positively scaling the retained four coordinates by (A,B,D_x,D_z) gives the moment F with entrywise nonnegative PSD, positive diagonal (actual positive-price own moments) and fixed signed square kernel (1,1,−1,−1), rank≤3. Because u_y is a fixed nonnegative combination of retained coordinates, full L is obtained by a linear injective NONNEGATIVE row lift (including inverse positive scalings) from F. Conversely F is a positively scaled principal submatrix of L. Both ordinary rank and CP-rank therefore agree in each direction. It suffices to prove CP equality for F.

## Literal moment and price-min product

For any distinct pair i,j with strict C_ij>t, actual #1524/#1610 moment identity gives, independent of which price is higher,
 L_ij=(k/t)n_i n_j C_ij min(W_i,W_j).
For floor C=t, both routes floor and N_ij=L_ij, giving the same expression as an UPPER bound (two caps min). The pairs ab and xz are strict: ab same oriented ray, xz cross orthogonal clusters. Hence their product is exactly the corresponding physical prefactors times C_ab C_xz times the product of minimum prices. Ax and bx are strict orthogonal; az,bz are opposite-cluster and may be strict or floor, requiring only upper bounds.

The limiting normalized gains are ℓ_ab→2, ℓ_xz→1, ℓ_ax→1, ℓ_bx→1, ℓ_az→0, ℓ_bz→0, where C=t+δℓ. Consequently for every sufficiently late row BOTH
 C_ab C_xz > C_ax C_bz,
 C_ab C_xz > C_az C_bx.
Indeed difference divided by tδ>0 is the corresponding sum of gains difference (tends 2) plus (δ/t) times product difference (bounded). This strict comparison needs no individual sign of actual cross dots.

Since W_b<W_x<W_a, the minimum-price product identity chooses one of the two pairings: if W_z≤W_x, then
 min(W_a,W_b) min(W_x,W_z)=W_b W_z=min(W_a,W_z)min(W_b,W_x).
If W_z≥W_x, then
 min(W_a,W_b) min(W_x,W_z)=W_b W_x=min(W_a,W_x)min(W_b,W_z).
At equality either formula. No assumption about z compared to a,b; ties at endpoints or x harmless for these scalar identities. All products carry identical positive factor (k/t)^2 n_a n_b n_x n_z. Therefore
 either L_ab L_xz > L_az L_bx (if W_z≤W_x),
 or L_ab L_xz > L_ax L_bz (if W_z≥W_x).
All scaling factors in square F cancel in each comparison (same four labels). Relabel negative-side x,z if needed to put the demonstrated cross pairing in the protected square sufficient criterion. Strict inequalities remain strict if one floor cross moment vanishes.

## Protected square criterion and conclusion

For completeness, intrinsic #1524 square kernel sufficient condition: relabel the four positions signs (+,−,+,−), with same-side products P=F13 F24 and selected cross pairing Q=F14 F23. If no entrywise nonnegative one-column Schur pivot exists at any index, kernel balance means the residual's only independent offdiag condition is between the two remaining opposite-sign indices (other two offdiagonals are that plus their nonnegative diagonals). Thus all four inequalities fail strictly:
 F24 F11<F12 F14,
 F13 F22<F12 F23,
 F24 F33<F23 F34,
 F13 F44<F14 F34.
Multiply, use F11F22≥F12² and F33F44≥F34² (PSD Cauchy). Strict failure implies all needed positive factors; cancelling gives P<Q. Therefore P≥Q guarantees nonnegative Schur pivot. Removed physical Gram column F_{:,i}/√Fii is nonnegative, residual PSD entrywise nonnegative of rank rank(F)−1≤2. Rank≤2 CP equality by elementary planar quadrant rotation or #1524. Attach the removed nonnegative column and lift residual with zero pivot row: CP-rank(F)=rank(F). The strict same-side product comparison from actual moments gives exactly this criterion, so CP-rank(L)=rank(L)≤3 by positive row elimination/lift.

This argument uses actual source moment bounds, not merely copositive geometric representation or unconstrained abstract CP matrices. No exact antipodal reciprocity, k fixed, price bounded, or distinct-copy magnitudes assumed. It closes the five-label single-ray near-unit no-zero full-cross subcase. Six labels with two duplicated clusters, five labels whose duplicate cluster contains distinct rays, general unequal-radii, and arbitrary t remain open.

Exact replay checks positive elimination and scalar price-min/gain comparisons and square kernel pivot implication on rational nonnegative Gram panels; these are algebraic controls, not claimed complete physical rows. Written only.
