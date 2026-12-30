# Complete equal-common-shape exclusion for quaternionic all-independent MU quartets

Continue exact anchor-shape closure and unique global face-moment reconstruction. We prove an actual all-independent quaternionic MU quartet in H³ cannot have the SAME common shape constant at all four anchors, including arbitrary nonequal spacing (previous theorem already excludes ≥2 equally spaced anchors). This is a full continuous symmetric-scalar shape-chart exclusion, not an assumed geometric symmetry or uniform mean/scale hypothesis, and no unrestricted MUB6 statement.

## 1. Equal shapes in a face force one exceptional Fourier modulus

For an actual independent triple use canonical positive-τ orientation, each anchor profile x has variance v_i>0, centered product μ_i and intrinsic δ>0. Shape C_i=v_i/δ^(2/3), and δ²=v_i³/2−27μ_i². Suppose its three anchor shapes equal a common C. Then v_i equal, and by anchor norm identity k_i²=2T0−1+(2/3)v_i, all squared means equal. With Fourier squared moduli a,b,c,d as in #1639, k_m=a+c−b−d, k_b=b+c−a−d, k_c=a+b−c−d. Equality k_b²=k_c² gives (a−c)(b−d)=0; if a=c, equality k_m²=k_b² gives a=b or a=d. The case b=d similarly forces b=a or b=c. Hence at least three Fourier moduli equal.

If all four equal, k_i=0 and Δα=Δβ=0 at any anchor. The exact Heron formulas of shape closure at m=1/2 give Δα²−Δβ²=4μ, hence μ=0 and equally spaced shape C=2^(1/3). The already established two-equispaced-anchor obstruction handles the global common minimal shape. In what follows C>2^(1/3), so μ_i nonzero and exactly one of four Fourier squared moduli exceptional in each face.

## 2. Canonical exceptional D via even reversals

Even reversals of the three ray label indices preserve τ and act transitively on the four coefficient positions (the eight signed frequency triples come in global conjugate pairs; even coordinate sign flips act freely on the four classes). They permute squared moduli, and flip the signs of both mean offset k_i and skew μ_i at exactly the two reversed anchor identities: own reversal permutes own three rows; reversing exactly one of the other labels complements its component-square profile; double complement cancels. Thus we can uniquely choose an even reversal (among the four) putting the exceptional coefficient at D. Write a=b=c=r,d=t distinct. Then k_m=k_b=k_c=k=r−t. The three equal-modulus cube real parts must be the same positive value by the actual strict pair-sum inequalities (opposite/equal-zero signs would violate them). Under each anchor cyclic coefficient transport, the actual alpha product uses a sum of two of those three equal real parts; explicitly A+C at m, conjugate C+B at b, conjugate B+conjugate A at c. Consequently actual alpha products equal across anchors. Since all center means and variances already equal, product formula m³−mv/2+μ forces their signed centered products μ identical too. Denote by κ=μ/v^(3/2) its signed normalized skew, nonzero.

In this canonical exceptional-D orientation, Δα=a−c=0, and Δβ²=(b−d)^2=k². Thus the alpha cyclic product triangle is degenerate and beta Heron moment equals k².

## 3. Canonical face moments unique from C and sign κ

The common shape constant fixes |κ| exactly: κ²=(1/2−1/C³)/27. Once its sign is known, the three distinct normalized centered roots z_i are the real roots of z³−z/2−κ=0, sorted by value. The profile x_i=m+sqrt(v) z_i. Put T=m/sqrt(v)>−min z_i (strict x_i>0). Degenerate alpha side triangle (Δα=0) means one side equals sum of other two. Its actual side lengths are sqrt(x_(i+1)x_(i+2))=sqrt(product x)/sqrt(x_i), so the largest is at smallest x. Equivalently
 sqrt((T+z_min)/(T+z_mid))+sqrt((T+z_min)/(T+z_max))=1.
Each term strictly increases on T>−z_min, since z_mid,z_max>z_min; sum continuously increases from0 to2. Hence there is exactly one such T, determined only by signed κ. This argument includes any actual degenerate orientation, without resolving a quartic branch by guess.

Use the exact Δα²,Δβ² formulas of previous shape closure. Their difference gives the polynomial identity
 Δβ²−k²−Δα² = k(v−2m²)−4μ.
With Δα²=0 and Δβ²=k², we obtain k(v−2m²)−4μ=0. Substitute v=m²/T², μ=κ m³/T³ and m>0,k=2m−1. Therefore
 (2m−1)(1/T²−2)−4κ m/T³=0.
This linear equation determines m uniquely if a solution exists. Indeed if its coefficient in m vanished, existence would force constant term -(1/T²−2)=0, hence coefficient -4κ/T³≠0, contradiction since κ nonzero. Thus m unique, v=m²/T² and μ fixed, delta from discriminant positive, τ=δ/(6sqrt3), T0=(1+k²)/2−v/3, and all three k equal fixed. This proves the actual canonical face moment data (not arbitrary realization) uniquely determined by common shape C and the sign of κ.

## 4. Global sign bookkeeping makes equal-common-shape impossible

Suppose an all-independent quartet's four anchors all share C>2^(1/3). In its canonical all-positive-τ labeling, strict positive-proportional centered profiles at anchor i imply the sign ε_i=sign(μ_it) is the same across the three incident faces t. All ε_i∈{±1} nonzero. For any face t={i,j,k}, put its exceptional Fourier coefficient at D by the unique even reversal as in section2. The resulting μ sign is same at all three anchors, and equals ε_i ε_j ε_k since the even reversal flips exactly two signs (or none). Hence by section3 its canonical moment tuple is completely determined by common C and that sign. Returning to original labeling flips k at exactly those anchor indices whose ε differs from their common canonical sign (the sign vector itself determines this unique even reversal). τ,T0,v unaffected. Therefore the full oriented four-face moment table is entirely determined by C and the four anchor signs ε_i, without any independent choice of face scale or mean.

Among four signs at least two agree. The transposition of any two such anchor/basis identities preserves the complete canonical moment table: the face sign product and corresponding canonical data are unchanged under this permutation, and the transported per-anchor sign flips are unchanged as well. By exact unique global quaternionic quartet reconstruction from its face moments, this moment symmetry induces an actual projective quaternionic unitary symmetry of the family, contradicting the complete trivial stabilizer theorem for all-independent quartets. Therefore no such common C exists. This excludes all four anchors of equal common shape constant, not merely equal spacing or a given explicit coefficient orientation. It leaves the genuinely unequal shape interior open.

Companion exact replay verifies modulus factor cases, action of even frequency reversals on positions, degenerate Heron difference, and the finite global sign symmetry argument. The proof uses actual profile triangle geometry for uniqueness and exact existing inverse/stabilizer theorems, not a numerical scan of shape values.
