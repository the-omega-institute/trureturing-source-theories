# Shape-only finite quartet inverse and unique scale at any minimal anchor face

Continue source #1873 (all four intrinsic anchor shapes pairwise distinct) and #1874 (ordered mean/skew restrictions and quartic finite inverse). Use actual coherent all-positive signed-discriminant gauge and strict profile orders; the fixed-oriented-moment quartet uniqueness theorem is source prerequisite. We remove the requirement of separately specifying global skew signs: the four intrinsic shape constants alone yield at most sixteen actual quaternionic quartet equivalence classes, or at most eight when one anchor shape is minimal. In addition every actual face with a minimal shape has unique admissible scale and a strict inequality on the other two shapes. This is an actual intrinsic classification bound, not existence of a quartet or unrestricted complex MUB6 resolution.

## 1. Recover each nonminimal face sign product from its scale

Write the three distinct shape constants of one face in increasing order c<a<b. Let h=δ^(2/3)>0 and R=q/h be a surviving normalized parameter from the quartic. For each anchor i, the previous inverse fixes v_i=h C_i, |μ_i|=sqrt(h³(C_i³/2−1)/27), and k_i²=1+h(2 C_i/3−R). Crucially the unsquared sum transition is 12 k_i μ_i=E(C_i), where E(X)=4h²X²/3−q h X+Wh−3q²/8. In a nonminimal face all |μ_i|>0. The shape-order theorem says at both larger anchors k_i μ_i<0, strictly (so both k_a,k_b nonzero).

At the smallest anchor use the positive-skew candidate μ_c^+>0 and k_c^+=E(c)/(12 μ_c^+). Define, using its fixed v_c and m_c^+=(1+k_c^+)/2, the difference of the two actual Heron expressions
 d0=Δβ²−Δα²=−k_c^+(1+(k_c^+)²−2v_c)/2−4μ_c^+.
This identity is direct expansion of the existing complementary Heron formulas. Actual complementing of a profile changes simultaneously k,μ to −k,−μ, leaves v, and interchanges the two Heron expressions. Thus with actual smallest skew sign ε_c∈{±1}, the actual difference is ε_c d0. Actual cyclic mode transports give k_a,k_b as Δβ−Δα and Δβ+Δα (their order irrelevant), so their product is exactly Δβ²−Δα²=ε_c d0. Since at both larger anchors the mean and skew have opposite signs, sign(k_a k_b)=ε_a ε_b. In particular d0≠0 at any realized face. Consequently
                       ε_c ε_a ε_b = sign d0.
This determines the whole face's skew-sign product from the chosen scale and its three shape constants, without separately providing any skew signs. No signs are read from numerically rounded roots.

In an actual all-independent quartet the four common anchor signs ε_i are coherent across all incident faces in the fixed all-positive signed-discriminant gauge. If all four shapes are nonminimal, each of the four faces has at most two scale choices by #1874. Once all four scale choices are given, the four face sign-product equations uniquely determine the four anchor signs. In multiplicative form, write s_i for the face product excluding anchor i. Then prod_i s_i = prod_i ε_i, since each ε occurs three times; ε_i=(prod_j s_j)s_i. Thus every signed mean and oriented face moment is fixed, and the prior global fixed-moment theorem gives at most one actual quartet class. There are at most 2⁴=16 choices without any skew-sign input. This is equivalent to inversion of the face-vertex incidence square matrix over F2, but the explicit formula avoids additional linear algebra.

## 2. Complete uniqueness of the physical scale on a face with one minimal shape

Let c=2^(1/3)>0 be the smallest shape, so c³=2 and μ_c=0. The other two shapes a,b are strictly larger; assume a≤b. Let W=a+b+c, U=ab+ac+bc. The unsquared transition gives E(c)=0. Dividing E(c) by h²>0 and using q=hR gives
 4c²/3−Rc+W/h−3R²/8=0.
The inverse scale identity gives h=(72WR−96U)/(128+27R³)>0 and R>0 for actual profiles. Rearranging,
 W/h−3R²/8=(128W+36UR²)/(72WR−96U).
The denominator is strictly positive by the actual scale identity. Multiplying gives exactly
 F(R)=36(U−2Wc)R²+96(W c²+Uc)R+128(W−Uc²)=0.
There were no divisions by a possibly zero skew product, and no degree assumptions on this quadratic.

The universal strict variance inequality H_i=1−k_i²−2v_i>0 from #1874 implies R>8b/3 at this face's largest anchor. Put R0=8b/3. Since c³=2, exact evaluation gives
 F(R0)=128[2 b³(a−c)+3ab c²−a+3b+c]>0.
Every term except −a is explicitly positive/nonnegative, and −a+3b+c>0 since a≤b. The constant coefficient is negative, because Uc²−W=ab c²+a+b−c>0. The linear coefficient is positive. If leading coefficient were nonnegative, F would be strictly increasing on R>0, so its value above R0 would be positive and no actual root exists there. Thus necessarily U−2Wc<0, equivalently
                          (a−c)(b−c)<3c².
With negative leading coefficient, the downward quadratic has at most one root on (R0,∞): since F(R0)>0, the shifted quadratic F(R0+z) has negative leading and strictly positive constant, so two real roots have opposite signs (and exactly one positive by continuity); in particular two distinct positive roots are impossible. Its unique positive root is the only possible actual R. Therefore h is unique if the face exists. The surviving root is not asserted sufficient for actual realization.

For a quartet with one minimal shape, the inequality holds for each pair of its other shapes, in particular the two largest. It is an exact continuous restriction on the whole minimal-anchor class, not just isolated numerical examples.

## 3. Determine the missing minimal-anchor mean signs and count global classes

At a face containing the unique minimal anchor c, μ_c=0, so the quartic scale and moments determine only |k_c| initially. Here the actual difference of Heron expressions is
 Δβ²−Δα²=k_c(v_c−(1+k_c²)/2).
The bracket is strictly negative because universal H_c>0 gives v_c<(1−k_c²)/2≤(1+k_c²)/2. The product identity k_a k_b=Δβ²−Δα² and the strict ordered mean/skew signs at a,b imply k_a k_b≠0; hence k_c≠0. Its sign is thus exactly −ε_a ε_b. All missing signs at the minimal anchor are forced by the two other skew signs of the face. In its three incident faces their product is −1, independent of the three nonminimal anchor skew signs.

The one face not containing the minimal anchor has all three shapes nonminimal, so its scale choice (at most two) determines the product of the three remaining skew signs by Section1. There are exactly four possible sign triples with that product. The three faces containing the minimal anchor have at most one possible scale each by Section2, and all their minimal mean signs are forced as just shown. Hence at most 2·4=8 oriented moment tables, each admitting at most one actual quaternionic quartet equivalence class by prior uniqueness. A fixed set of four shapes thus has at most sixteen such classes generally and at most eight when one equals the minimal value. The statement needs no additional skew-sign input. No assertion is made that these counts are attained or that a surviving table always realizes even a quaternionic quartet, much less a complex MUB6 physical lift.

Companion replay checks exact Heron difference, elimination of the minimal-scale quadratic, its threshold positivity factor, the strict shape-pair inequality and finite sign inversion. The argument is analytical, not a numerical survey of the remaining manifold.
