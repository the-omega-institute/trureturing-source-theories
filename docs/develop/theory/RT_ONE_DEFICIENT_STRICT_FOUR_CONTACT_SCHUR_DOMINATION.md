# One deficient diagonal: exact Brownian Schur support domination in strict four contacts

Actual protected #1552/#1562 full normalized classes, corrected active moments #1524. Consider rank2 PSD actual five ORIGINAL labels, singleton normalized classes, exactly one deficient label D (d_D=min(n_D,k)/k<1), other four full. No positive-price zero. Then normalized H rank≤3, diag d_i. Any true strict four-label contact (all six C>t) contains D; its exact moment Gram forces D ordinary true factor coordinate to be a positive linear combination of its immediate price-neighbor(s) in the contact, pointwise across ALL actual true atoms globally. In an all-strict five-label row (all ten crosses strict), if D is extreme in such a four-contact, ordinary CP-rank equality follows. Interior contact yields exact global support implication, useful finite residual. No all-deficient/all-floor/higher rank claim.

## 1. Brownian covariance and exact Schur

Sort four labels by increasing W. Strict pairs have strict price order and co-support gauge h_i decreasing. Normalized H_ij=(C_ij/t)√(W_i/W_j)=√(Q_i/Q_j) for i<j, Q_i=W_i h_i². Distinct classes and PSD give H_ij<1, so strictly increasing Q_i (even deficient). Scale H by diag(√Q_i), obtaining K with K_ij=min(Q_i,Q_j) for offdiagonal and K_ii=d_i Q_i. If all four full, positive definite Brownian, impossible rank≤3. Thus D included. Other three full yield SPD Brownian block A. Since rank K≤3 and rank A=3, Schur complement of D exactly zero. Standard exact Brownian conditional coefficients:
- D earliest, only immediate next R: c_R=Q_D/Q_R. Brownian conditional variance before diagonal decrement V=Q_D−Q_D²/Q_R.
- D latest, only predecessor L: c_L=1. V=Q_D−Q_L.
- D interior with immediate neighbors L,R: c_L=(Q_R−Q_D)/(Q_R−Q_L), c_R=(Q_D−Q_L)/(Q_R−Q_L), both positive. V=(Q_D−Q_L)(Q_R−Q_D)/(Q_R−Q_L).
Proof without probability: for other positions i, row vector entries min(Q_D,Q_i) equal the stated linear combination of min(Q_L,Q_i),min(Q_R,Q_i) rows (no other between L,R); similarly extremes. The pre-decrement Schur variance is Q_D minus that combination evaluated against min(Q_D,Q_neighbor), yielding displayed V. Diagonal decrement (1−d_D)Q_D makes residual exactly0, hence (1−d_D)Q_D=V. Particularly interior gives d_D Q_D=c_L Q_L+c_R Q_D and d_D>Q_L/Q_D.

Null row relation yields for every original true atom, not just selected contact,
 √Q_D ξ_D = Σ_neighbor c_i √Q_i ξ_i,
since K is Gram of these scaled true coordinates and square of difference sums to zero. All coefficients positive. Thus D occurs iff at least one indicated neighbor occurs (if extreme, iff only neighbor), regardless any other labels/floor outside selected strict contact. This is exact support domination; does not identify D as same normalized SAT class, because d_D<1, but extreme case ordinary Gram proportionality.

## 2. Extreme strict-four deficiency in an all-strict five-label row forces CP equality

Assume all ten cross C>t. If D extreme in the selected strict four, ordinary normalized coordinates globally proportional to one full neighbor A. Since diag H_DD=d_D, H_AA=1, positive ratio ξ_D=√d_D ξ_A. Thus H_DJ=√d_D H_AJ for every J, H_DA=√d_D. All other J co-support D and A together (all strict pairs forced, proportional support). Suppose increasing W order D<A; reverse case symmetric. For any J between D,A, strict true triangle H_DA=H_DJ H_JA=√d_D H_AJ² ⇒ H_AJ=1 (full A,J distinct classes), contradiction. If J below D, H_JA=H_JD H_DA=d_D H_JA and H_JA>0 contradict d_D<1. Thus D,A two lowest original W; reverse makes two highest.

Active moments give C_DA/t=√d_D √(W_A/W_D)=λ>1, and for any other J above both,
 (C_DJ/t)√(W_D/W_J)=√d_D(C_AJ/t)√(W_A/W_J),
so C_DJ=λ C_AJ. (Reverse order D above A gives λ=√d_D √(W_D/W_A)=C_DA/t by same algebra.) Hence all three other features lie on affine line
 (w_D−λ w_A)·w_J=λ−1>0.
If two among them differ, their feature vectors are linearly independent (two distinct points on line not through origin). Aggregate ordinary proportional D,A amplitudes as z_D=c z_A (c>0 fixed, including B scales), one effective coordinate z_A' with corresponding weighted sum feature c w_D+w_A (or any positive rescaling). This is pure true feature balance and ordinary rank/CP preservation, not physical collapse with altered rank. Other three independent span at least2, so four-coordinate aggregated factor Gram rank≤2 by feature balance. Ordinary CP rank-two equality lifts.

If all three other features identical nonzero, each of their pairs positive dot hence mandatory actual co-support. True balance requires some D or A because all others same nonzero vector; ordinary proportionality gives both. At most4 labels per contact, so exact support D,A and chosen pair J,K; they are consecutive in price order because D,A global extreme side, and mutual dot>0 violates actual consecutive cut. Impossible. Thus no CP gap with these hypotheses. For general proportional classes instead of singleton, cross weighted features may need a modified proof; that extension not asserted here.

Exact companion verifies Brownian row interpolation and residual identities with rational Q, positive coefficient relation, and affine-line rank argument. Formal synthetic controls not claims of optimizing rows. All written, no compiler/remote.
