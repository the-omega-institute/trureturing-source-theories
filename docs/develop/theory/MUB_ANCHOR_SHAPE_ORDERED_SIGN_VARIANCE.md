# Exact sign and variance constraints ordered by intrinsic anchor shape

Continue actual all-independent quaternionic MU quaternion frames in H³, with exact anchor-discriminant, shape-transition identities and coherent positive-τ labels. The previous geometric theorem proves all four common anchor shape constants pairwise distinct. Here prove a global mean/skew sign restriction and quantitative variance inequality: in any actual independent triple with three distinct anchor shapes, at both LARGER-shape anchors, mean offset and centered skew product have strictly opposite signs; for the middle anchor also explicit stronger variance bound. Hence in any hypothetical all-independent quartet sorted by common anchor shape, its two largest anchors have all three incident mean offsets nonzero opposite their common skew sign. This is a necessary global interior condition, not a general nonexistence result nor physical C6 lift.

## 1. Universal strict variance bound from actual two component triangles

For an actual independent triple at any anchor let m=mean x∈(0,1), k=2m−1,v=sum(x_i−m)^2>0,μ=product(x_i−m). Both actual complementary cyclic product triangles imply
 Δα²=m⁴−m²v+4mμ−v²/12≥0,
 Δβ²=(1−m)^4−(1−m)²v−4(1−m)μ−v²/12≥0.
Adding the first multiplied by 1−m and second by m cancels μ and gives, with t=m(1−m)>0,
 v²+12tv≤12t(1−3t).
We prove v<2t. If t>3/16, then v≥2t would give v²+12tv≥28t², and inequality would require 64t²≤12t, i.e. t≤3/16, contradiction. If t≤3/16 then m≤1/4 or m≥3/4. For m≤1/4, all x_i>0, sum squares strictly less than (sum x_i)²=9m², so v<6m²≤2m(1−m). For m≥3/4 use complement profile (same variance), giving same result. Hence
 H=1−k²−2v=4t−2v>0
universally for every actual full-support independent triple.

## 2. A positive mean-skew product implies minimum shape

Let v_B,v_C be the other two anchor variances. From previous shape-transition formulas,
 (k_B²−k²)(k_C²−k²)
 =[Δα²+Δβ²−k²]^2−4Δα²Δβ²
 =(4/3)[k²v²+12μ²+3kμ H].
The last literal polynomial identity is checked independently by exact expansion. Because v_j−v=(3/2)(k_j²−k²), if kμ≥0 this expression is strictly positive unless both k,μ vanish. If both vanish, it is zero, forcing at least one other shape equal; excluded in our distinct-shape triple. Thus anchor A must be strict extreme (both others larger or both smaller).

We now show it is necessarily minimum. Complement profile if needed so k≥0,μ≥0: complementation preserves variance and squared mean (also product kμ unchanged), and if k=0 choose μ≥0. Let l=1−m∈(0,1/2]. Beta Heron gives l⁴−l²v−4l μ−v²/12≥0, so dropping nonnegative μ term yields v≤(4sqrt3−6)l². If μ>0 inequality strict. The prior exact sum transition gives
 v_B+v_C−2v =3(1−k²)^2/8−(3+3k²)v/2+12kμ−v²/2.
This is strictly decreasing in v>0 for fixed k,μ, and nondecreasing in μ≥0 for k≥0. Substitute upper v bound and μ=0. Exact factor of lower bound, using k=1−2l, is
 l²(−48+24sqrt3)(l−1/2)≥0.
Therefore v_B+v_C≥2v, strict if l<1/2 or μ>0 (from strict v bound); in the remaining k=μ=0 case distinct shape already impossible as above. Thus sum strictly bigger for actual distinct shapes. As anchor extreme, both v_B,v_C>v, so A is smallest shape (δ common positive). Contrapositively at either middle or largest shape, kμ<0.

## 3. Stronger quantitative middle-anchor bound

At middle anchor the product (k_B²−k²)(k_C²−k²) strictly negative. Therefore kμ<0 as above, and
 3 |k μ| H > k² v²+12 μ².
Both k,μ nonzero. Write z=|k|/sqrt(v)>0, κ=|μ|/v^(3/2)>0. Divide through by v²:
 3 z κ H > v(z²+12κ²) ≥ 4 sqrt3 zκ v
by square (z−2sqrt3 κ)²≥0. Thus
 H/v>4/sqrt3, i.e. v < (1−k²)/(2+4/sqrt3)
at middle anchor. This is an actual strict shape-order-dependent variance restriction, not a numerical approximation.

## 4. Global four-anchor consequence

For any hypothetical all-independent quaternionic MU quartet, order its pairwise-distinct common shape constants C_A<C_B<C_C<C_D (previous theorem). Every face containing C or D has that anchor either middle or largest, never smallest (there are only one anchor larger than C, none larger than D). Consequently in each of its three incident faces k_it μ_it<0. By actual coherent positive profile order, sign μ_it is fixed across incident faces at that anchor. Thus the two largest anchors have all three actual signed mean offsets nonzero and with one common sign, opposite their skew sign. Second smallest B obeys same rule in its two faces containing smallest A and a larger anchor. The smallest anchor itself may have either sign pattern. These constraints add global sign and variance restrictions to the existing exact shape-closure gates, without claiming these necessary conditions are sufficient or already contradictory.

Companion replay checks the exact product polynomial, universal variance Heron bound algebra and sharp lower sum factor, and elementary threshold/AMGM identities. The proofs are symbolic real inequalities on actual profiles, not approximations.
