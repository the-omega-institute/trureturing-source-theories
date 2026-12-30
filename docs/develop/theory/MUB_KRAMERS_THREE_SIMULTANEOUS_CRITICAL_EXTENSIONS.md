# Three simultaneous singular extensions forced by a maximal intrinsic anchor shape

Use the established compactness of the entire actual all-independent quaternionic MU quartet locus (#1917), the intrinsic anchor-shape coherence (#1639), pairwise distinctness of its four anchor shapes (#1873), and the singular-extension Jacobian setup. If the locus is nonempty, there is an actual all-independent quartet A,B,C,D for which the three extension Jacobians obtained by successively omitting B, C, and D are all singular **at the same quartet**. The remaining A is a maximizer of intrinsic anchor shape over the entire locus. Thus excluding three simultaneous criticalities suffices to exclude the whole all-independent quartet locus; no claim that the simultaneous critical system has itself been excluded.

## 1. Shape has no nonminimum stationary profile

For an actual independent face at a selected anchor, the component-square profile has three distinct entries x₀<x₁<x₂ after sorting. The intrinsic shape is the variance divided by the positive cube root of its discriminant, up to the fixed normalization conventions of the face invariant. Write a=x₁−x₀>0 and b=x₂−x₁>0. The variance is a fixed positive multiple of a²+ab+b² and the discriminant is a fixed positive multiple of a²b²(a+b)². Thus the shape is a fixed positive constant times

 C(r)=(r²+r+1)/(r(r+1))^(2/3),   r=a/b>0.

This is independent of the common translation and positive scale of the profile. Its logarithmic derivative is exactly

 C'(r)/C(r)=(2r+1)(r−1)(r+2)/(3r(r+1)(r²+r+1)).

It is strictly negative for r<1 and positive for r>1. Its unique stationary point r=1 is its global minimum c₀ (including the actual fixed positive normalization). Every actual anchor above c₀ therefore admits a small smooth profile perturbation that strictly increases its shape. For instance vary the middle mass x₁ while retaining the two endpoints; da/dx₁=1, db/dx₁=−1 and dr/dx₁=(a+b)/b²>0. Choose the sign of variation to agree with sign(r−1).

This perturbation is an actual triple deformation, not merely formal variation of numbers: normalize the selected anchor to I, one of the other two bases to F, and the third to D_p F. In an all-independent quartet, both complementary adjacent-product triangles of this triple are strict, since their signed mode differences have magnitudes |k_B−k_C|/2 and |k_B+k_C|/2, nonzero by the prior pairwise-distinct anchor-shape theorem. Hence for sufficiently small perturbations the masses stay positive and below one, both triangle inequalities stay strict, and the existing smooth adjacent-product triangle construction (continuous cube-root product correction and telescoping reconstruction) gives actual phases starting at the original ones. The resulting three bases are pairwise quaternionic MU by their literal Fourier equations. Sorting was only for computation of r; the original physical row labels are retained throughout this local perturbation. Their independent discriminant remains nonzero.

## 2. Common critical quartet

Assume the actual all-independent quaternionic quartet locus is nonempty. It is compact by #1917, and the shape depends continuously on actual face profile invariants there since its discriminant scale is uniformly positive. Maximize C_A over the labeled locus (one anchor A fixed in the labeling). Since the locus is closed under permutations of basis labels, this maximum equals the maximum of all four shape values over all quartets. It is strictly larger than c₀: each given hypothetical quartet has four pairwise distinct shapes, all ≥c₀, so some anchor has shape>c₀ and can be labeled A. Choose an actual maximizer quartet A,B,C,D.

Suppose its extension Jacobian with B omitted, namely extending the fixed triple A,C,D back to B, were nonsingular on the eight-dimensional diagonal unit-quaternion gauge quotient. By Section1, deform the fixed triple A,C,D slightly along a smooth actual MU path increasing the A-anchor shape. The local real implicit-function theorem applied to the eight literal extension equations and eight gauge-fixed B variables would then supply a nearby extending B, with all four faces still independent by openness. The A-anchor shape of this perturbed full quartet equals the shape computed from its A,C,D face by the exact prior anchor-shape coherence. It is larger than the global maximum, contradiction. Therefore this extension Jacobian is singular.

Apply exactly the same argument to the extensions with C omitted (fixed A,B,D) and D omitted (fixed A,B,C), both using the *same maximizer quartet*. Each fixed triple contains A and computes the same maximal C_A>c₀. Thus all three extension Jacobians are singular. There is no assertion concerning the fourth extension with A omitted.

The three rank defects cannot be ascribed to even equations or to either single vertical odd block: the independently established even rank-six and vertical rank-two theorems apply to each of these actual all-independent configurations. Hence three actual two-by-two horizontal transported-circle normal alignment determinants vanish simultaneously at the common maximal quartet. This strictly strengthens the earlier one-critical-point reduction, while retaining the distinction from an unrestricted complex MUB6 claim.

## Exact algebra check

Differentiating the logarithm gives (2r+1)/(r²+r+1)−(2/3)(2r+1)/(r(r+1)); the common numerator is (2r+1)(r²+r−2), and r²+r−2=(r−1)(r+2). All denominators in the positive r chart are strictly positive. No endpoint profile or equality r=1 is used at the maximizing anchor.
