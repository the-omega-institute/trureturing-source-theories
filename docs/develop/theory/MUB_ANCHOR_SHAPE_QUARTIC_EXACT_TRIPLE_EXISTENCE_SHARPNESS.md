# Exact shape-only realization criterion for independent quaternionic MU triples, with sharp two-scale example

This completes the earlier scalar shape inverse (#1874) at the level of a single actual quaternionic MU triple, not a quartet. For any prescribed three pairwise distinct intrinsic shape constants C_i≥2^(1/3), the necessary quartic with a single explicit open real interval condition is also sufficient for actual all-independent quaternionic mutually unbiased line frames in H³. No extra arbitrary profile, phase, Gram or sign tests are required for existence with these SHAPE constants alone. This is substantially stronger than the earlier finite inverse from five prescribed oriented moments: here only three shape constants are prescribed, signed means and skew signs may be chosen in the realization. We prove the two-scale bound is attained by an exact rational shape triple. No claim is made that either realization extends to a fourth quaternionic or physical complex basis.

## 1. Quartic data and physical necessity

Write sorted shape constants c<a<b, each at least c0=2^(1/3). Let W=c+a+b, U=ca+cb+ab, V=cab. Define the exact shape quartic of #1874:
 P(R)=(81U²−324VW+648W)R⁴+(432UV−864U−1728W²)R³+5184UW R²
      +(−3072U²−1536VW+3072W)R+2048UV−4096U+1024W².
An actual independent triple with these shapes has positive discriminant scale h=δ^(2/3)>0 and common normalized parameter R=q/h>0 (q=2−2T0) with
 h=(72WR−96U)/(128+27R³),  P(R)=0.
The actual full-support Heron variance bound from #1874 implies H_i=1−k_i²−2v_i=h(R−8C_i/3)>0 at each anchor. Necessarily R>8b/3. The previous native shape and moment transport modules prove the quartic from six literal component arrays with exact cyclic tensor coefficient transport; the complete quaternion line tensor derivation is the written source #1639.

## 2. Reverse elimination from one admissible quartic root

Conversely assume P(R)=0 with R>8b/3. Since U/W<b (bW−U=b²−ac>0), the positive scale formula gives h>0 without additional assumption. Write q=hR and for each i:
 v_i=h C_i, p_i=1+h(2 C_i/3−R), M_i=h³(C_i³/2−1)/27.
Here p_i is the candidate squared mean offset; M_i is the candidate squared centered skew product, nonnegative because C_i≥c0. Define E(X)=4h²X²/3−q h X+Wh−3q²/8. The coefficient calculation in #1874 now reverses exactly: h formula gives the cubic's linear coefficient, and P=0 gives its constant coefficient, with only positive denominators. Specifically
 E(X)²−(16/3)h³(2hX/3−q+1)(X³/2−1)=−8h³/3 (X−c)(X−a)(X−b).
Thus E(C_i)²=144 p_i M_i. For every nonminimal shape M_i>0, so p_i≥0. Also p_i<1 for every i because R>8b/3>2C_i/3 and h>0. The p_i strictly increase with shape.

Select an anchor with M_i>0. Choose either sign μ_i=±sqrt(M_i), and set k_i=E(C_i)/(12 μ_i), so k_i²=p_i. Write v=v_i,m=(1+k_i)/2∈(0,1), μ=μ_i. Define the two exact complementary Heron candidates
 Hα=m⁴−m²v+4mμ−v²/12,
 Hβ=(1−m)⁴−(1−m)²v−4(1−m)μ−v²/12.
The earlier sum transition reverses but now yields the explicit sum relation
 Hα+Hβ=(p_j+p_l)/2.
The difference d=Hβ−Hα=−k_i(1+p_i−2v)/2−4μ obeys the new exact squared identity:
 d²−p_j p_l=−h²/216 [h(128+27R³)−72WR+96U]=0.
For clarity, this follows by squaring d, using k_i²=p_i, k_i μ=E(C_i)/12, μ²=M_i, and expanding in C_i,C_j,C_l,h,R. No division by k_i was used. This handles k_i=0 as well.

If there is a single minimal shape c (the only possible zero M because shapes distinct), take i=a (the middle nonminimal shape) for these operations. Then p_i≥0 and p_b>p_i≥0. The squared difference identity d²=p_c p_b and p_b>0 now force p_c≥0, even though E(c)²=0 alone did not. Hence in all cases every p_i belongs to [0,1). In particular Hα,Hβ≥0 at the selected nonminimal anchor: their sum is nonnegative and their difference in absolute value equals sqrt(p_j p_l)≤(p_j+p_l)/2.

## 3. Construct the actual component rows with no hidden support obstruction

The centered cubic Z³−(v/2)Z−μ has discriminant v³/2−27μ²=h³>0. Thus it has three distinct real roots z0,z1,z2 (elementary real cubic discriminant criterion), with sum zero, squared norm v and product μ. Set x_i=m+z_i. They have the intended mean m, centered variance v, centered skew μ. We show automatically 0<x_i<1.

For y_i=x_j x_l (the three adjacent product squares), direct Heron expansion gives
 2 Σ_{i<j} y_i y_j−Σ y_i²=3 Hα≥0.
If one x_i were zero, the distinctness would make the other two nonzero and exactly one y nonzero, giving strictly negative Heron expression. If the nonzero x_i had mixed signs, then among their three pair products exactly two y are negative and one positive. Their Heron expression is strictly negative: combine the two negative terms' pair product and two squares into minus their squared difference, while both cross products with the positive term and the remaining negative square are strictly negative. Thus all x_i have the same nonzero sign. Their positive mean m forces all x_i>0. Apply the identical argument to 1−x_i, whose mean 1−m>0 and whose nonnegative Heron polynomial is 3Hβ, to conclude all 1−x_i>0. No support condition was assumed.

The three positive lengths sqrt(x_j x_l) therefore form a Euclidean triangle, possibly degenerate, by their nonnegative Heron expression. Choose complex L_i with these moduli and sum zero. Their product has modulus x0 x1 x2>0. Multiply all L_i by a common unit complex phase with its cube selected to make their product exactly x0 x1 x2 positive real. Define α0=sqrt(x0)>0, α1=L2/α0, α2=conj(L1)/α0. Their moduli squares are x_i, and the product equality implies conj(α1)α2=conj(L1 L2)/x0=L0, giving all three desired adjacent products. Do the same for M_i with moduli sqrt((1−x_j)(1−x_l)), obtaining β_i with squared moduli 1−x_i and zero cyclic autocorrelation. This construction works also when either triangle is degenerate. The two component choices are independent.

The actual cyclic Fourier mode differences Δα=|A|²−|C|² and Δβ=|B|²−|D|² of these L and M vectors have squares Hα,Hβ by the literal norm identity already proved in #1873/#1874 and natively in MomentTransport. Their signs can be independently chosen: complex conjugation of a closed adjacent-product vector interchanges its positive and negative frequency squared norms, hence negates Δ, while preserving all moduli and its positive real product. When Δ=0 no choice is needed.

Select real offsets k_j,k_l with squares p_j,p_l and product d. This is possible by d²=p_jp_l: if p_j>0 choose sqrt(p_j) and d/sqrt(p_j); if p_j=0 then d=0 and choose zero and sqrt(p_l). Set desired Δα=(k_l−k_j)/2 and Δβ=(k_l+k_j)/2. Their squared values are (p_j+p_l−2d)/4=Hα and (p_j+p_l+2d)/4=Hβ. Use the two independent conjugation choices above to realize exactly these differences.

## 4. Actual quaternionic triple and anchor shape matching

Now take p_i^quat=α_i+β_i J (unit quaternion because complementary masses sum to one), and the literal frames I,F,D_p F in H³ with order-three Fourier F. Their mutual unbiasedness follows from the vanishing two complex cyclic autocorrelations by the actual quaternion Fourier calculation of #1639 (and the credited primary MacGregor normal form). These are actual quaternionic line bases; no physical complex lifts asserted.

The chosen anchor has nonzero discriminant h^(3/2), so the triple is independent by the cited equivalent repeated-profile criterion. The signed Vandermonde transport in #1639 gives equal discriminant magnitude at each anchor. The exact cyclic tensor transports give the two other signed means as Δβ−Δα=k_j and Δβ+Δα=k_l. The common squared coefficient norm T0 is determined at the chosen anchor by v_i=3(1−2T0+k_i²)/2, so at the other anchors, by the same norm identity,
 v_j=v_i+(3/2)(k_j²−k_i²)
     =h C_i+(3/2)(p_j−p_i)=h C_j,
 and likewise v_l=h C_l. Dividing each by δ^(2/3)=h gives the three exactly prescribed shape constants. This proves sufficiency, including the single-minimal case and possible vanishing means/degenerate complementary triangles. The construction did not prescribe arbitrary oriented skew signs at the other anchors; the result is existence for shape constants alone.

Consequently R>8b/3 and P(R)=0 give precisely the possible normalized parameters for actual independent quaternionic MU triples with the named distinct shapes. This is not a guarantee of prescribed arbitrary extra moments, quartet coherence or a complex orientation lift.

## 5. Exact sharpness: two actual intrinsic scales for a rational shape triple

Take distinct shapes c=13/10, a=3/2, b=17/5, each >c0 by cubing. Then W=31/5,U=1147/100,V=663/100. Exact arithmetic gives
 P(12)=518313552/625>0,
 P(14)=−691724607/625<0,
 P(16)=−1191245184/625<0,
 P(18)=155517297/625>0.
Both open intervals (12,14) and (16,18) lie strictly above 8b/3=136/15. By polynomial continuity each has a real root; the previous two-root theorem shows precisely one per interval. The new construction gives actual independent quaternionic MU triples for both, not merely quartic roots or numerical approximations.

Their intrinsic scales are distinct: throughout the entire physical interval the scale function is strictly decreasing. Its exact derivative is
 h'(R)=−144 W [27R²(R−2U/W)−64]/(27R³+128)².
Since U/W<b<3R/8, we have R−2U/W>R/4. Furthermore R>8c0/3>8/3, so 27R³/4>128>64. The derivative is strictly negative. Thus all different roots in this interval give different actual discriminant scales. In particular the two-scale bound for real shape triples is genuinely SHARP. This neither determines nor asserts a quaternionic fourth basis.

Companion exact replay checks the reversibility of the cubic elimination, the new unsquared-Heron sum and squared-difference algebra, full-support Heron mixed-sign decomposition, the four exact rational polynomial signs and derivative formula. The existence construction is analytic and exact; replay is not a numerical search.
