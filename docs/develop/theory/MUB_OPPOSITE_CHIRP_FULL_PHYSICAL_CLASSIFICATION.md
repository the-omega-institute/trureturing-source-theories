# Complete physical feasibility classification of the factorized opposite-chirp quaternion MUB triple

Author contribution: exact all-direction physical E=0 classification for the entire continuous interior factorized opposite-chirp quaternion row branch, no common clock assumption. The unbalanced family a≠b is entirely impossible, and the balanced family is exactly a parametrized real unit circle of tracked actual ray-pair directions, with a literal complex MUB witness. This settles that full branch's physical-feasibility subproblem; it does not classify arbitrary quaternion U arrays, arbitrary common-S triples or quartets, or unrestricted MUB6. Written mathematical proof with exact replay, not Lean kernel verification. Builds on [variable-orientation chart](MUB_COMMON_J_VARIABLE_ORIENTATION_CHART.md), [spin2 inertia](MUB_OPPOSITE_CHIRP_SPIN2_INERTIA.md), and [hyperplane no-go](MUB_OPPOSITE_CHIRP_SPIN2_HYPERPLANE_NO_GO.md).

<a id="generic-v1"></a>

## Theorem and precise scope

Use the actual common-square-minus-one-antiunitary orientation chart reviewed in source #1482, and the factorized opposite-quadratic-chirp abstract quaternion triple branch of the spin-2 theorem #1505:
U_i=ω^(ri) q ω^(ε i²+t i), r,t∈Z3, ε=±1,
where q is unit with both complex components nonzero. In the standard tracked normalization A=I_3, B=F3, C=D_U F3, we may take U_i=qω^(i²), q=√a+√b J, a,b>0,a+b=1. All physical complex ray-pair orientations are retained and arbitrary; no common cubic clock is assumed. The exact physical gates are real dot products n_left·R_g n_right=0 for the normalized unit quaternion link g. The result below is an **if and only if classification of all actual physical E=0 orientation assignments in this entire continuous factorized branch**, in the normalized chart and up to independent physical ray-pair signs.

**Theorem.** Physical E=0 requires a=b=1/2. For this balanced value every solution, and only the solutions, is given by a real unit pair (x,y), x²+y²=1, with orientations as lines (normalize each nonzero representative):
- A_i = xJ+yK for all i.
- B_1=B_2=I.
- B_0 = (x²−y²)I + √3 y² J − √3 xy K.
- C_j = −x I + 2y ω^(−1−j²) J for every j.

The B0 norm squared is x²+4y⁴>0, and each C norm squared x²+4y²>0, so every formula is valid, including x=0 or y=0. Independently changing any of the nine orientation signs exchanges the two actual physical rays of that pair and leaves every zero-dot condition. Column reordering/frame gauges used to reach the displayed chart are tracked as specified below. This classifies physical solutions given this normalized quaternion factorization, not their equivalence classes under every possible complex unitary.

Consequently the complete unbalanced continuous interior opposite-chirp branch is physically impossible, and the balanced branch is nonempty and exactly parametrized. The prior PSD hyperplane condition t_B1²+t_B2²=2/3 is impossible in particular because the sum is always2. This does not exhaust general quaternion U arrays and does not solve unrestricted MUB6. Known dimension-six MUB triple existence is not a new claim. A literal exact complex MUB triple witness at x=1,y=0 is given below and independently verified.

## 1. Actual normalized quaternion link factors

For clarity the gauge normalization is as in the previous reviewed source: absorb t by permuting C Fourier columns; the common left diagonal quaternion unitary diag(ω^(−ri)) cancels r, merely permutes B Fourier columns and changes the A frame by a tracked diagonal gauge. Simultaneous quaternion conjugation by J exchanges ω and ω^(-1), so after Fourier column reversal and transported orientations take ε=+1. Common left and tracked constant right complex unit phases make both components of q nonnegative real (solve λαρ=|α| and λβconjρ=|β|). These are common physical unitaries or abstract quaternion frame gauge changes with actual orientation vectors transferred, not a claim that separate quaternion mixing leaves actual complex rays unchanged. The normalized chart covers the specified whole factorized branch.

Let I,J,K be quaternion units, scalar complex phases in C(I), and R_g unit quaternion conjugation on imaginary coordinates. The actual normalized quaternion overlaps, from the earlier exact Fourier Gauss computation, are
g_AB(ip)=ω^(ip), g_AC(ij)=q ω^(i²+ij),
g_BC(pj)=ω^(−pj) q' ω^(−p²−j²), q'=I q*=q I.
The quaternion identity q'=qI follows q real+J and IJ=−JI. In particular R_{q'}=R_q R_I, and R_I fixes the axial I direction and negates the transverse J,K plane. Conjugation by ω^k multiplies a transverse complex coordinate z (imaginary quaternion t I+z J) by ω^(2k) and leaves t unchanged.

All g have unit quaternion norm, so the quaternion overlaps are g/√3. The native actual Bloch balance iff (KramersBlochDeterminant) proves their two physical complex component squared magnitudes equal exactly when the tracked actual orientation dot is zero. Thus the 27 edge dots here are necessary and sufficient for the original 3·36 complex mutual-unbiasedness gates. Selecting any unit imaginary direction n for a quaternion column frame is an actual physical ray-pair choice: choose unit quaternion r with rIr*=n and use the two actual columns Q(h r), as in reviewed physical-frame criterion. Orthogonality of each basis is retained by its right diagonal unit quaternion representatives.

## 2. Exact diagonal contradiction forces B1 and B2 to be axial

For brevity let A_i,B_p,C_j denote the nine nonzero unit real physical imaginary quaternion orientations in the normalized frames. Define
v_j=R_{q'} R_{ω^(−1−j²)} C_j.
For p=1,2, p²=1 mod3, so the actual B-C link gives
0=B_p·R_{ω^(−pj)} v_j = (R_{ω^(pj)} B_p)·v_j.
Meanwhile A-B physical link says
0=A_i·R_{ω^(ip)} B_p.
Therefore at each same index i=j, A_i and v_i are both perpendicular to exactly the same two unit real directions R_{ω^i}B_1 and R_{ω^(2i)}B_2. If these two directions are not collinear, their common real perpendicular space is a line, forcing v_i=±A_i (both unit).

Now solve C_j=R_{ω^(1+j²)} R_{q'}^(-1) v_j, and substitute into the actual A-C gate:
0=A_i·R_q R_{ω^(i²+ij+1+j²)} R_{q'}^(-1) v_j.
Write a_i'=R_q^(-1) A_i and b_j'=R_q^(-1) v_j. Since q'=qI, R_{q'}^(-1)=R_I R_q^(-1), and i²+ij+j²=(i−j)² mod3, the gate is precisely
0=a_i'·R_{ω^(1+(i−j)²)} R_I b_j'.
If the two directions at index i were independent, b_i'=±a_i'. Its diagonal i=j gate would require
a_i'·R_ω R_I a_i'=0
(up to nonzero sign). But R_ω R_I fixes I and multiplies the transverse complex part by −ω², whose real part is +1/2. Thus for any unit a_i'=tI+zJ this self-dot equals t²+|z|²/2=(1+t²)/2>0. Contradiction. This uses arbitrary i without an exceptional-index assumption.

Consequently for every i, R_{ω^i}B_1 and R_{ω^(2i)}B_2 are collinear. At i=0 the two unit directions B1,B2 are parallel up to sign; exchange the pair rays to choose them equal. At i=1 the collinearity implies B1 is collinear with R_ω B1. Rotation R_ω has order3, so on a nonzero real line its action must be +1 (−1 would cube to −1); its fixed subspace is precisely axis I because its transverse factor is a nonreal cubic root. Hence B1,B2 are purely axial, and choose both signs +I.

The A-B gates with those two axial directions now force every A_i transverse. The B-C gates with p=1,2 similarly force every v_j transverse. No condition has yet been placed on B0.

## 3. Exact invertible two-dimensional gate matrices force balance

Put δ=a−b and s=2√(ab); δ²+s²=1. For q=√a+√b J the inverse rotation sends J→J and K→−s I+δ K. Thus all a_i'=R_q^(-1) A_i and b_j'=R_q^(-1) v_j, already shown to come from transverse unit directions, lie in the same real 2-plane P with orthonormal ordered basis
e1=J, e2=−s I+δ K.
Write their real 2-coordinate unit vectors as X_i and Y_j.

The transformed A-C operator R_{ω^(1+(i−j)²)}R_I has transverse phase −ω² for i=j, namely rotation by +π/3 about I, and −ω for i≠j, namely rotation by −π/3. Its compression to the plane P (both dot arguments in P) is respectively
K_+=[[1/2,−√3 δ/2],[√3 δ/2,1−δ²/2]],
K_-=[[1/2,√3 δ/2],[−√3 δ/2,1−δ²/2]]=K_+^T.
This follows directly from the two basis vectors: the J,J entry is cosθ=1/2; mixed entries are ±δ sinθ; e2,e2 entry is s²+δ²cosθ=1−δ²/2. Both determinants equal (1+δ²)/2>0. The exact physical A-C gate equations now read
X_i^T K_+ Y_i=0,  X_i^T K_- Y_j=0 if i≠j.

These equations force all three Y_j collinear: for any i, the two Y_j with j≠i lie in the kernel line of nonzero row X_i^T K_- (invertibility and X_i nonzero); varying i covers every pair. Likewise all X_i collinear by fixing j and using nonzero column K_-Y_j. Hence after choosing independent signs there are single real unit vectors X,Y such that all X_i=X and all Y_j=Y. Their gates require both X^T K_+Y=0 and X^T K_-Y=0.

If δ≠0, subtracting the two equations gives det[X,Y]=0 (the difference is the nonzero scalar √3δ times the antisymmetric matrix), so X,Y are collinear nonzero real vectors. But their average equation imposes
X^T diag(1/2,1−δ²/2) Y=0.
This diagonal is positive definite for |δ|≤1, impossible for collinear nonzero vectors. Therefore δ=0, proving a=b=1/2. This excludes the entire unbalanced continuous central factorized branch with arbitrary genuine orientations, not only any symmetry slice.

## 4. Complete balanced orientation formulas, including all degeneracies

At δ=0 and s=1 the K matrices both equal diag(1/2,1). In the original transverse I-orthogonal plane write common A direction A=xJ+yK with x²+y²=1, and common v=uJ+v_z K. The two-dimensional coordinates above are exactly (x,y) and (u,v_z), because the shared inverse rotation maps J→J and K→−I. The sole remaining A-C relation is
x u/2+y v_z=0.
Thus up to sign the unique unit v is
v=(-2y J+x K)/D, D=√(x²+4y²)>0.
The conclusions of section3 allow independent A_i and v_j signs; these are actual ray-pair swaps. Fix all signs to the common representatives for the classification.

For q balanced, q'=qI=(I−K)/√2 is purely imaginary, and its rotation is an involution mapping I→−K, J→−J,K→−I. From C_j=R_{ω^(1+j²)} R_{q'}^(-1) v, obtain
C_j=(-x I+2y ω^(−1−j²)J)/D.
Here the transverse phase equals ω^(2(1+j²))=ω^(−1−j²). This is unit and no exceptional case if x or y zero.

The B0 direction is subject to precisely two remaining physical relations. A-B at p=0 gives B0·A=0. B-C at p=0 uses g=q'ω^(−j²); substituting C_j above (or its defining rotation relation) gives B0·P v=0, with P=R_{q'} R_ω R_{q'}^(-1). Since R_{q'}I=−K, P is rotation by +2π/3 about K (rotation4π/3 about −K). Thus P sends J→−J/2−√3 I/2, K→K, and
P v=(√3 y I+y J+xK)/D.
The two vectors A and Pv are independent: if Pv collinear with A, its I-coordinate is zero, giving y=0; then A is ±J while Pv is ±K, still independent. Consequently B0 is the unique line A×Pv. Up to the irrelevant positive denominator D, its coordinates are
(x²−y²)I+√3 y²J−√3 xyK.
Its squared norm is (x²−y²)²+3y⁴+3x² y²=x²+4y⁴>0, so no degeneracy. This exhausts the possible B0 direction, including x=0 and y=0. No other pair gates remain.

## 5. Exact converse, all actual physical gates, and explicit literal MUB witness

Given any real x²+y²=1, take the displayed orientations, normalize nonzero vectors, and choose any independent signs. In the balanced abstract quaternion chart the normalized overlaps are unit. For A-B, B1/B2 axial are perpendicular to A transverse under every complex phase link, and B0 is perpendicular to A by its cross-product construction. For B-C, p=1,2 axial orientations are perpendicular to v transverse under the row phase rotations; p=0 uses P v, perpendicular to B0 by construction. For A-C, we have recovered exactly the common projected plane vectors satisfying x u/2+y v_z=0; with δ=0 the two K matrices coincide, so all diagonal and all six off-diagonal gates hold. These are all 27 actual orientation dots. By the actual physical balance iff and quaternion MU unit link norms, every literal relative complex block has its four complex squared magnitudes equal 1/6. Each abstract quaternion basis with its chosen physical orientation lines is represented by actual orthonormal complex rays using unit quaternion right gauges, so this conversely produces actual common-S complex MUB triples, not just formal orientation tables. No fourth basis is constructed.

For a fully explicit witness x=1,y=0, q=(1+J)/√2, A directions J, B,C directions I up to sign. Set r=(1+K)/√2 and literal complex 6×6 matrices using standard Q(α+βJ)=[[α,β],[−conjβ,conjα]]:
A_actual=Q(D_r), B_actual=Q(F3), C_actual=Q(D_{qω^(i²)}F3).
They are actual complex unitary matrices (quaternion diagonal factors and embedded F3 unitary, Q preserves adjoint and products); standard physical S0 pairs every complex ray. The A*B overlap entries r*ω^(ij)/√3 have r*=(1−K)/√2 balanced components. A*C entries r*qω^(i²+ij)/√3 use r*q=(1+I+J−K)/2 balanced. B*C uses normalized q'=I q*=(I−K)/√2 balanced and both left and right unit phases preserve component norms. Thus all literal relative complex entries have squared magnitude1/6, and the exact replay independently verifies all108 Gram and108 relative entries. This is an actual known-type MUB triple, disproving any proposed uniform positive E lower bound or full opposite-chirp no-go, not a new priority claim for dimension-six triples or support for a quartet. Its B axial-square sum2 is outside the prior hyperplane.

## 6. Evidence and boundary

Companion exact Q(sqrt2,sqrt3,i) replay: direct factorized quaternion Fourier overlap and transformed AC phase identities on arbitrary rational unit q, 30 exact K± matrix and determinant controls,60 positive diagonal self-dot checks,7317 actual homogeneous AB/AC/BC gate checks across rational samples of the entire balanced unit circle (including x=0,y=0), all nonvanishing representative norm identities. The explicit actual complex Gram/relative witness has a separate exact module incorporated in the final replay. Author exact EXIT0. The analytic proof, not sampling, covers every real orientation and interior a,b. Independent nonauthor full mathematical proof and complete exact replay PASS. This is the full specified factorized opposite-chirp common-S physical triple feasibility classification, not all central noncommuting quaternion triples or unrestricted MUB6.

## 追加锚（本行以下为增补区）
