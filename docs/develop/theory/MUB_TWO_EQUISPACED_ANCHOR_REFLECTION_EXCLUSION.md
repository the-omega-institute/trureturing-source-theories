# Exclusion of two equally spaced anchors: actual cross-profile reflection obstruction

Strengthening the preceding shape-closure result (at most two equally spaced anchors), we exclude even TWO. In an actual all-independent quaternionic MU quartet in H³, at most one anchor can have equally spaced incident angular profiles. This is a full interior geometric chart exclusion without any assumed family symmetry or physical complex lifts. Only actual anchor Fourier identities and exact row/column phase gauges are used; the global moment uniqueness/stabilizer results are not needed for this strengthening. No unrestricted MUB6 claim.

## 1. Equal shape at two anchors forces balanced means

Suppose A,B are two equally spaced anchors. In each face ABC and ABD, the prior exact shape-transition theorem gives k_A=k_B=0. For clarity, at A write profile mean m, k=2m−1, centered variance v>0 and μ=0 (equal spacing). At B same intrinsic discriminant and same shape imply v_B=v_A, hence k_B²=k². With Δα²=m⁴−m²v−v²/12, Δβ²=(1−m)^4−(1−m)²v−v²/12 and k_B²=(Δβ−Δα)², the exact polynomial identity
 [k²−Δα²−Δβ²]²−4Δα²Δβ²=4v²k²/3
forces k=0. Thus both anchor means 1/2 in both faces.

Normalize actual common quaternionic A,B pair to I,F. By coherent positive-τ labeling (all-independent actual profiles strictly ordered and positive-proportional centered parts at any anchor), the two A profiles have the same strict row ordering. Use a common cyclic row shift to place their middle entry at 0. This simultaneously gives x_-i=1−x_i for both faces, since each is equally spaced and balanced mean 1/2. The other pair labels remain tracked, and no independent sorting of rows between actual frames is allowed.

## 2. Exact reflected component shape for one face

For ABC, let actual row phases p_i=α_i+β_i J in frame C=D_p F, with nonzero components. Write directed cyclic product arrays
 L_m=conj(α_(m+1)) α_(m+2)=Acoef ω^m+Ccoef ω^(−m),
 M_m=conj(β_(m+1)) β_(m+2)=Bcoef ω^m+Dcoef ω^(−m).
Use Acoef etc only for Fourier coefficients, not actual basis identities. Their squared moduli are a,b,c,d. By prior exact anchor relations k_A=a+c−b−d=0, k_B=b+c−a−d=0. Subtracting and adding gives a=b,c=d.

The exact common cube imaginary parts are Im(Acoef³)=Im(Dcoef³)=τ and Im(Bcoef³)=Im(Ccoef³)=−τ. Since a=b, the magnitudes of real parts of Acoef³ and Bcoef³ agree; strict positivity of every two distinct cube-real-part sums (all full-support scalar products) forces both are the same positive real number, not opposite or zero. Likewise real parts of Ccoef³ and Dcoef³ are equal positive. Hence Bcoef³=conj(Acoef³), Dcoef³=conj(Ccoef³). Therefore Bcoef=ω^k conj(Acoef), Dcoef=ω^l conj(Ccoef) for k,l modulo3.

Moreover complement reflection 1−x_i=x_-i gives |M_m|²=|L_-m|² for all m. Taking the nonconstant three-point real Fourier component of these squared norms yields the exact equality Bcoef conj(Dcoef)=conj(Acoef) Ccoef. Both coefficients nonzero, so k=l. Thus M_m=ω^k conj(L_-m). Check that the actual scalar array β_i'=ω^(ki) α_-i has precisely these products: conj(β'_(m+1)) β'_(m+2)=ω^k conj(L_-m). It also has precisely complementary masses by the reflection identity. All entries nonzero; equality of cyclic adjacent products forces β_i/β'_i to be one common unit complex factor ξ (the ratios have modulus one and adjacent ratios equal). We conclude
 β_i=ξ ω^(ki) α_-i.

## 3. Coherent B row order forces same reflected character for both faces

In this chart the A-profile minor is
 P_A=Acoef conj(Ccoef)−Bcoef conj(Dcoef)=Acoef conj(Ccoef)−conj(Acoef) Ccoef,
pure imaginary and nonzero (distinct actual profile). The B-profile minor from the actual transported cyclic coefficient tuple of #1639 is
 P_B=−conj(Acoef Dcoef−Bcoef Ccoef)=−ω^(−k) conj(P_A)=ω^(−k) P_A.
Since both mean offsets vanish, the literal profile formulas are x_A(m)=1/2−2Re(P_A ω^(2m)) and x_B(m)=1/2−2Re(P_B ω^(2m)). Hence x_B(m)=x_A(m+k), because 2k≡−k modulo3. This identifies k as the precise cyclic shift of the strict row orders between A and B, with no sign ambiguity (positive orientation gauge and tracked actual labels).

Apply the same argument separately to ABD, with actual row phases q_i=γ_i+δ_i J. At A the two faces' profiles have identical strict order, as do their B profiles, by the actual area-zero/coherent-order theorem on the quartet. The equality of these ordered permutations forces the two cyclic shifts k to be the same. Thus BOTH external frames have
 β_i=ξ ω^(ki) α_-i,
 δ_i=η ω^(ki) γ_-i,
for unit constant phases ξ,η and one common k. This uses actual independent faces and their shared row labels, not abstract independent choices of Fourier branch.

## 4. Actual simultaneous gauge and repeated third face

Use one common left diagonal unitary diag(ω^(ri)) with 2r=−k modulo3. This preserves I lines and permutes F columns, and multiplies both complex components of each row of both external frames by ω^(ri). The reflected ratio character k becomes k+2r in each (since opposite row index reverses its phase). Hence both reflected characters are now zero. Independent constant right complex phases on the row units correspond merely to right ray phases of the Fourier frame because they commute F. Multiplying p_i on right by unit r_C changes α_i→α_i r_C, β_i→β_i conj(r_C), and reflected ratio ξ→ξ/r_C². Choose r_C²=ξ and similarly r_D²=η for the other frame. These actual allowed gauges yield
 β_i=α_-i,  δ_i=γ_-i
simultaneously. Any remaining global phases are already part of α,γ; no further relation between them required.

The literal relative row quaternion h_i=conj(p_i) q_i of C,D has first complex component
 h_i^α=conj(α_i)γ_i+β_i conj(δ_i)=conj(α_i)γ_i+α_-i conj(γ_-i).
Therefore h_-i^α=conj(h_i^α) for every index, identically as complex numbers. In particular |h_1^α|²=|h_2^α|². If C,D are actually MU, then this is exactly the A-anchor angular profile of their actual triple A,C,D, which has repeated entries. By the actual quaternionic dependent-triple criterion (MacGregor and #1639), that face is not independent. Contradiction.

This proves a hypothetical all-independent actual quaternionic quartet has at most ONE equally spaced anchor. The argument does not require the other two anchors' shapes, any symmetric mean table, or physical complex orientation assignment. It strictly strengthens the preceding three-equispaced exclusion and leaves the non-equispaced generic interior open.

Companion replay checks exact finite cubic-shift/coefficient relations, the reflected cyclic products, gauge action, and relative first-component reflection over the exact cyclotomic field; the proof itself applies to arbitrary actual complex components, not just those finite controls.
