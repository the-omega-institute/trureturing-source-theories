# Symmetry-free local repeated-row rigidity near a complex MUB4 (nondegenerate tangent branch)

We consider actual quaternionic MUB4 in H³ near a complete complex MUB4, in fixed anchor I,F and external diagonal row phases q_i=a_i+b_i J, r_i=c_i+d_i J, F the complex Fourier3 matrix. Choose chirps a^0=(1,ω,ω), c^0=conj a^0=(1,ω²,ω²), ω primitive cubic root with positive imaginary part. The exact actual pairwise MU conditions are vanishing cyclic complex autocorrelations of a,b,c,d and of the two components of conjugate(q_i)r_i. The row phases are unit and right overall complex phases can normalize a_0,c_0 positive real. This note proves a local no-go for all-independent approaches with a nondegenerate transverse tangent limit: after selecting the common repeated slots and any two nonzero edge transverse limits there, the three edge transverse arrays are not identically zero and at least one has nonzero entries in the repeated slots. The remaining tangent degeneracies are not asserted impossible. No unrestricted MUB6 claim.

## 1. Actual analytic reduction and tangent equations

Let b,d be small transverse complex arrays. The first complex component is a_i=sqrt(1-|b_i|²) a^0_i exp(i θ_i), with θ_0=0, and c_i analogous with phases φ_0=0. Their two real cyclic-autocorrelation equations determine θ_1,θ_2 and φ_1,φ_2 uniquely as analytic functions of their squared masses near zero: at base chirp, ratio A_i=a^0_i conjugate(a^0_(i+1))=(ω²,1,ω); derivative of first autocorr is i sum A_i(θ_i−θ_(i+1)), a nonsingular real map of θ_1,θ_2 (coefficients i(1−ω²), i(ω−1) are not real-proportional). The conjugate chirp similarly. Hence θ,φ begin at order two. This gives exact reduced equations in b,d: their own autocorrelations, and first and second relative component autocorrelations. Under swapping rows 1,2 (which fixes both base chirps), uniqueness of analytic phase solution implies exact equivariance: each reduced complex cyclic autocorrelation is conjugated by the swap. Its imaginary part therefore is odd, and vanishes identically on b_1=b_2,d_1=d_2.

Take an actual convergent family with transverse scale ε>0 tending to zero, and normalized arrays b/ε,d/ε converging to tangent arrays (still denoted b,d), not both zero. Put u=a^0 b,v=c^0 d, e=v−u, W=u+ω v (pointwise). The own transverse equations are exact homogeneous, relative transverse leading equation is corr(e)=0. Thus corr(b)=corr(d)=corr(e)=0. To obtain the remaining leading quadratic, write b_i bar d_i bar a^0_i=u_i bar v_i=z_i. Let B_i=|u_i|²+|v_i|². The linearized phase equations from first component give
 i sum A_i(θ_i−θ_(i+1))=sum A_i(|b_i|²+|b_(i+1)|²)/2,
−i sum A_i(φ_i−φ_(i+1))=sum A_i(|d_i|²+|d_(i+1)|²)/2
at quadratic order. Since relative first base chirp conjugate(a^0)c^0=a^0, its quadratic autocorr therefore is
 sum A_i[−B_i−B_(i+1)+z_i+bar z_(i+1)]=0.
Put F_i=B_i−Re z_i and G_i=Im z_i. Equation becomes sum A_i[−F_i−F_(i+1)+i(G_i−G_(i+1))]=0. As A_(i+1)=ω A_i, and i(1−ω^-1)/(1+ω^-1)=−sqrt3, this is equivalent to sum A_i(F_i+sqrt3 G_i)=0. The real arrays hence obey F_i+sqrt3 G_i constant. Exactly F_i+sqrt3 G_i=|u_i+ω v_i|², proving |W_i|² constant.

## 2. Tangent profile and repeated slots

For actual all-independent quartet, the prior exact area-zero identity at anchor I makes the three centered pair profile columns proportional (same actual row indexing). On taking leading transverse masses, centered |u|²,|v|²,|e|² are likewise collinear (rank at most1 by closed minors; complement from axial to transverse changes only signs). Thus all three rows of these real masses lie on one affine line. The identity |e|²=|u|²+|v|²−2Re(u bar v) and the constant |W|² relation make real and imaginary parts of u_i bar v_i affine on the same line. Therefore actual rank-one PSD 2×2 row Gram of (u_i,v_i) also lies on it. If three parameter values distinct, middle is strict convex combo of extremes; rank-one PSD then forces common range for all nonzero rows (zero rows harmless). If W constant nonzero, common range plus constant W mass makes all row Gram matrices equal, contradiction. If W=0, u=−ωv; own b,d and e autocorrelations are the three distinct Fourier modes of the same cyclic product v_i bar v_(i+1), nonzero scalar factors, so all products zero and v supported on at most one index. This again has repeated profiles. Hence tangent profiles necessarily have at least a pair of common repeated rows.

If all three Gram rows equal and all three edge arrays b,d,e nonzero, same common-range argument makes each cyclic product of common nonzero row spinors zero by the three Fourier modes, contradiction. Thus in nondegenerate tangent branch some profile nonconstant. On duplicate rows their Gram matrices are equal, so their spinors (u_i,v_i) differ by a common unit scalar λ. If either component nonzero there, its corresponding b or d sequence has adjacent components equal magnitude and ratio λ times a cubic root. For a zero-cyclic-autocorr sequence with nonzero repeated entries z,ηz (|η|=1) and third w, equation |z|² barη+η z barw+w barz=0. Multiply by η^(-1/2); the last two terms sum real, hence η^(-3/2) real and η³=1. Thus λ³=1.

Use actual cyclic relabeling of anchor rows to move duplicate slots to 1,2. The complex chirps are restored by external column shifts and overall phase (quadratic chirp under row translation changes by a character and constant), and tangent reasoning applies unchanged in that chart. Then actual diagonal row unitary h_i=ω^{ki} preserves I and permutes F rays; using equivalent external column shift conjugates each row phase q_i,r_i by h_i, preserving first components, multiplying transverse components by ω^{2ki}. Choose k to normalize duplicate-row scalar λ to1. A common constant complex conjugation phase and transverse scale make u_1=u_2=B=1 when this value nonzero. If only one of b,d,e initially vanishes at duplicate rows, choose the two nonzero edges as the new external arrays by changing reference among the three external bases: dephase by the selected actual row phases (preserves anchor I), then that basis is F, and the other arrays are the literal relative row products. Their leading transverse values are precisely the corresponding original edge transverse values, up to harmless phases and signs. Restore chirps by external ordering. Thus in the stated nondegenerate branch we may take
 u=(A,1,1), v=(C,D,D), D=x+i y with D≠0.

## 3. Exact repeated tangent algebra and odd normal determinant

Own autocorrelations of b=conj(a^0)u and d=conj(c^0)v now give
 A=ω²(−1/2+i k), C=ω D(−1/2+i l)
for real k,l. The other two even conditions are corr(e)=0, |A+ω C|²=|1+ω D|². Their explicit real polynomials, with R=sqrt3, are
 f=−(2Rkx−2ky−2Rk+2Rl x²−2Rl x+2Rl y²+2l y−3x²+6x−3y²+2R y−3)/2=0,
 g=(4k²+8klx−4ky+4l²x²+4l²y²+4ly−3x²+6x−3y²+4R y−3)/4=0.
The exact resultant in k is y² times
 4l²(x²−x+y²+R y+1)−4R l(x²−2x+y²)+3(x²−3x+y²−R y+3).
For y≠0 this quadratic in l must vanish; its leading coefficient is 4[(x−1/2)^2+(y+R/2)^2] and discrim is −48[R(x−1)−y]^2. At zero leading coefficient (x=1/2,y=−R/2), constant is12 nonzero. Otherwise discriminant must be zero, y=R(x−1). On this line l=R(2x−3)/(2(2x−1)); substituting g gives
 [(2k(2x−1)−R)^2+36(x−1)^2]/[4(2x−1)^2]=0,
forcing x=1,y=0 contradiction. Thus y=0. The two equations reduce to k+lx=R(x−1)/2 (at x=1 follows from g; otherwise f). 

The four imaginary reduced equations have odd derivative in directions δu,δv of rows 1 and −δu,−δv of rows2. After nonzero constant factors, the first three are
 Im((ω A−1) conjugate(δu))=0,
 Im((ω² C−x) conjugate(δv))=0,
 Im((C−A−x+1) conjugate(δv−δu))=0.
The last odd component can be replaced by derivative of |W_1|²−|W_2|², because relative first quadratic equals nonzero scalar times sum A_i |W_i|² and its imaginary part tracks their difference. Thus
 Re((1+ω x) conjugate(δu+ω δv))=0.
The first two coefficient complex numbers P=ω A−1 and Q=ω² C−x are nonzero (their factors have real part −3/2, and x≠0). The first two equations imply δu,δv are respectively real multiples of P,Q. Substitution into last two gives exact real 2×2 determinant
 3 x²/8 [4R l²(x²−x+1)−12l x²+24l x+3R x²−9R x+9R].
The quadratic in l has positive leading coefficient and discriminant −432(x−1)^2. Therefore determinant nonzero for x≠0,1. At x=1 the only zero is l=−R/2,k=R/2, in which case A=C=1 and u=v identically, so the third edge e is identically zero at tangent. The stated nondegenerate branch excludes that case. Thus odd normal derivative is invertible.

## 4. Actual local consequence, not merely tangent repeated

For the exact analytic reduced equations from section1, write b=ε times normalized array, d likewise. Divide equations by ε²; since they have no constant or linear terms, the functions extend analytically to ε=0 with exactly the quadratic tangent equations computed. Their four imaginary parts (in u,v coordinates via fixed chirp factors) vanish identically on the repeated-row subspace for every ε and symmetric coordinates by row-swap equivariance. The odd derivative in the four independent real antisymmetric coordinates at the tangent point is invertible by section3. The implicit-function theorem gives, locally in ε and symmetric coordinates, a unique solution of these four odd equations in antisymmetric coordinates near zero. Zero is always such a solution, so every nearby actual quartet must be exactly in repeated-row subspace (not just leading repeated). But repeated profile is dependent by the prior actual quaternionic triple criterion, contradict all-independent. Hence no all-independent family can approach the complete complex quartet in any nondegenerate tangent direction described here.

The excluded residual tangent types are a transverse edge identically zero, or all three arrays zero at the common repeated slots (supported solely on the singleton). Those require additional higher-order analysis. This partial local rigidity is rigorous and strictly stronger than numerical tangent diagnostics; it does not claim full local rigidity for all directions.

## Actual suppliers and attribution

The anchor-profile collinearity and repeated-row dependence criterion are used from Robert R. MacGregor, *At most four mutually unbiased bases in quaternionic dimension three*, [v2](https://hexagonmath.org/pdf/2612.01010v2), §1, equations (1.2), (1.7), and Lemma 3, and from the existing project [anchor-invariant triple discriminant](MUB_ANCHOR_INVARIANT_TRIPLE_DISCRIMINANT.md). The local transverse and secondary blow-up argument here is a separate scoped result; it does not settle unrestricted complex MUB6.
