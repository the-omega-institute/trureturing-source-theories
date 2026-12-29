# RT no-both-active rank-two reciprocal four-axis obstruction for two orthogonal bases

Dec 29 2026. Actual protected trureturing dev ed2462e27f81370bd613d739c36bb230d838c490, IncidenceRecoveryCone.lean blob f3fdd5832553773cfcb2c706204994a12571ebd5; protected trureturing-source-theories dev 4a1c1dc554f8cdb86a08c3e63c8de85353b884d5. Actual #1599 RT_RECIPROCAL_ANTIPODAL_AXIS_EXTREMAL_RIGIDITY.md blob 52f1a656a6c98cf40217a5a2231b0bd616fffcab (reciprocal partners, paired-axis atom deletion, rank-two minimum nine-label obstruction, and explicit geometric nonphysical negative-projector carrier with two rotated orthonormal bases); #1559 RT_HIGHER_RANK_ORTHOGONAL_PAIRS.md blob 2f0ac5c46d9fa963be37f34ce6b7113792a059a2 (one orthogonal set, actual full-unit examples); #1524 corrected actual route-conversion supplier. No duplicate in open source-theories PR search RT antipodal. New theorem at written level, exact rational replay independent of numerical approximations, no unrestricted RT conclusion.

## Actual hypotheses and theorem

In the positive-price support of a genuine finite optimal recovery row, suppose G=C−J is PSD of rank two, 0<t<1, C_ij=√(M_ij M_ji)≥t, no bidirectionally active distinct pair, and every nonzero feature w_i has an antipodal positive-price partner with dot −δ, δ=1−t. Genuine true atoms have common support with positive products z_i and gauges h_i, vector balance Σ z_i w_i=0, and every co-supported pair gain max(h_i/h_j,h_j/h_i)=C_ij/t. Every pair with C_ij>t forces actual co-contact (the one strictly active route saturates its positive-price cross moment, as in #1599). In particular this applies if there is a positive zero feature with every zero-containing atom's nonzero support of size two, by #1599.

Assume the distinct unoriented nonzero axes comprise exactly two distinct orthogonal bases of the plane (four distinct axes total). Then no such actual row exists, for any Schmidt ranks, any positive prices, any 0<t<1, and any positive reciprocal magnitudes, allowing duplicated same-sign labels or extra zero labels. Consequently the particular two-rotated-bases geometric negative-projector example in #1599 cannot arise from a genuine such optimal recovery row at any rank deficiency. The theorem is a necessary obstruction to realization, not a construction or full four-axis classification.

## Proof

Orient and name the four axes in order in one half-circle as A,B,C,D, choosing an orthonormal coordinate rotation/reflection so unit vectors are

e_A=(1,0), e_B=(c,s), e_C=(0,1), e_D=(−s,c),
with c,s>0 and c²+s²=1.

This is always possible for two distinct orthogonal bases: choose any basis axis as A, its perpendicular as C, the other basis axis in that quadrant as B, and rotate B by π/2 for D. By #1599 reciprocal magnitude normalization, features on each axis X are +P_X e_X or −Q_X e_X with P_X Q_X=δ, P_X,Q_X>0, independently across axes; duplicates share identical magnitude and direction.

A+ and B+ have positive dot, hence C_{A+,B+}>1>t and there is a true atom containing selected positive labels on both axes. If any atom contains both signs of any axis, their mutual C=t forces equal gauges; every other co-supported feature is orthogonal to that axis, and the paired axis balances alone (#1599). Here a paired axis is impossible: A and B are nonorthogonal, C is nonorthogonal to B, and D is nonorthogonal to A. Remove zero features from the balance equation. All four axes in this atom can therefore carry at most one sign each; any duplicate same-sign labels aggregate strictly positively in the same direction. The x-coordinate balance with A+, B+ active forces D+ (the only possible remaining contribution with negative x); then y-coordinate balance forces C− (the only possible remaining contribution with negative y, since A has y=0 and B+,D+ have strictly positive y). Thus the actual atom contains at least one selected C− and D+ label as well, and these labels along with selected A+,B+ obey all six true co-contact gauge identities. No optimization or law alteration is performed.

Write them as a,b,c0,d0 (c0 is a label, not the unit cosine c). Corresponding C entries satisfy C_ab>1; C_ac0=C_bd0=1 by orthogonality; C_ad0,C_bc0,C_c0d0<1 by strictly negative dots. Every C entry is at least t>0. Normalize common positive gauges so h_a=1. Invert all gauges simultaneously if needed (only absolute ratios used), so h_b=C_ab/t>1/t.

Orthogonal a,c0 forces h_c0∈{t,1/t}. If h_c0=t, gain h_b/h_c0>1/t, contradict C_bc0<1. Hence h_c0=1/t. Orthogonal b,d0 forces h_d0∈{t h_b,h_b/t}. If h_d0=h_b/t, then h_d0>1/t, contradict C_ad0<1. Hence h_d0=t h_b=C_ab>1. Since h_a=1 and C_ad0<1, the a,d0 gain gives C_ad0=t h_d0<1, so h_d0<1/t=h_c0. The c0,d0 gain therefore gives C_c0d0=t h_c0/h_d0=1/h_d0. We have established the necessary exact four-gauge identity

C_ab C_c0d0 = 1.

Write x=P_A P_B c>0 and y=Q_C P_D c>0; these C entries are 1+x and 1−y. Thus (1+x)(1−y)=1 implies x−y=xy>0, or x>y.

Now reverse both A,B signs. A− and B− again have positive dot and force a genuine atom. Identical coordinate reasoning after global negation gives C+ and D− in that atom. The same four-gauge argument (global feature negation preserves dots) yields x'>y', with x'=Q_A Q_B c>0 and y'=P_C Q_D c>0. These strict inequalities imply xx'>yy'. But reciprocal normalization on every axis gives xx'=P_A Q_A P_B Q_B c²=δ² c²=P_C Q_C P_D Q_D c²=yy'. Contradiction.

This uses only actual forced co-contact and gauge balance, independent of prices and branch rank. If the row instead has a full zero-containing simplex, the earlier #1571 theorem applies; if it has no such simplex, #1599 supplies reciprocity. The present proof does not address arbitrary four nonorthogonal axes not forming two perpendicular pairs, five-or-more axes, locks, or other higher-dimensional rows. The two-bases exclusion is thus distinct from the earlier full-Schmidt peeling result, which required all nonzero branches full.

## Exact replay

Two separate exact BigInt panels, with literal 2D dot products, all C floors, support signs and all candidate four-gauge permutations: (1) broad magnitudes 21,600 panels, 55 valid C-floor geometries, 990 sign cases, 110 balancing patterns, 440 candidate gauges, 55 reciprocal product checks; (2) concentrated near equal reciprocal magnitudes 21,600 panels, 16,814 valid, 4,786 rejected, 302,652 sign cases, 33,628 balancing patterns, 134,512 candidate gauges, 16,814 reciprocal-product checks. In both panels no two opposite forced atom candidate sets are simultaneously feasible; uniqueness of required signs and every feasible four-gauge identity are checked. In these samples not even one of the two atoms met all exact gauge equalities, so sampled four-gauge implication is vacuous; the universal proof above is algebraic. The replay checks all exact floor-valid inputs, not a claim of actual optimality for any sampled geometry.

Replay: `trureturing-experiments/experiments/rt-two-orthobases-obstruction/verify.js` (focused and broad panels).

### Nonvacuous exact first-contact family

For rational c,s>0 with c²+s²=1, pick rational r>1, x=r²−1, a=x s/(c r), t=(1−a)/(1+x)∈(0,1). Choose P_A=p>0, P_B=x/(c p), P_D=a/(s p), Q_C=a/(s P_B); define the other reciprocal magnitudes from δ=1−t. Then y=Q_C P_D c=x/(1+x), and C_AD=C_BC=1−a=t(1+x). For first-contact gauge h=(1,(1+x)/t,1/t,1+x) in order A+,B+,C−,D+, all six pairs exactly satisfy C/t=gain. Positive true product balance is explicit by choosing z_A=z_B=1, solving z_D from x-coordinate and z_C from y-coordinate; both positive. Across 18,960 such rational geometries, 434 satisfy every actual C floor including the opposite labels. All 434 exhibit one exact balanced four-gauge contact, and all 1,736 opposite candidate gauge assignments fail. This is a nonvacuous algebraic control, not a complete actual row. Example k=2 with c=3/5,s=4/5, r=108/100, p=9/20 gives t=40225/59049 and P=(9/20,416/675,75296/98415,416/729). The same public replay includes these nonvacuous controls.
