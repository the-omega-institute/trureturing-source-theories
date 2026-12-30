# Exact nonextension of a continuous family of actual independent quaternionic MU triples

Continue the complete minimal-shape triple realization criterion and the global minimal-anchor Gram identities. We derive a new exact extension obstruction depending ONLY on the three intrinsic shapes of an actual prior quaternionic MU triple, not on an assumed fourth shape or sign assignment. It excludes a whole asymmetric near-saturation family of actually realizable independent triples from any full all-independent quaternionic quartet. By the prior dependent-triple common-Kramers physical exclusion, such a triple also cannot occur in a full common-Kramers complex MUB quartet. We do not exclude possible quaternionic extensions having some dependent face, nor unrestricted MUB6.

## 1. Actual triple family and hypothetical fourth-anchor Gram

Let c=2^(1/3) be an actual minimal shape, a,b>c the other distinct anchor shapes, and define r=(a−c)/(sqrt(3)c)>0, t=(b−c)/(sqrt(3)c)>0, with r<t. The exact minimal-face realization theorem proved earlier says this is the shape triple of an actual independent quaternionic MU triple iff rt<1 (and the scale is unique); in particular every example below is a genuine triple and not an arbitrary input model. Suppose it extends to an all-independent actual quaternionic MU quartet. By the pairwise-distinct anchor theorem, the fourth shape is also above c, with deviation s>0 distinct from r,t. The actual row Gram matrices at the minimal anchor, in the common strict row order and after switching the three external vector signs by their coherent skew signs ε_i, have the form
 G_mid=G=diag(1+r_i)−u u^T, u_i=sqrt(r_i), (r_1,r_2,r_3)=(r,t,s),
 G_low=G−H, G_high=G+H,
 H_ii=0, H_ij=ε_i ε_j d(r_i,r_j).
Here d(x,y)>0 is the unique positive root of
 d⁴+2 A(x,y) d²−3(1−xy)²=0,
 A(x,y)=3+2sqrt(3)(x+y)+3xy,
as derived from the literal equally spaced minimal-anchor profiles. In particular the three actual Grams are PSD with trace3, and G is strictly PD by the actual #1639 middle-pencil argument. Its determinant therefore gives
 rt+rs+ts+2rts<1.
Consequently any possible fourth deviation satisfies
              0<s<ρ:=(1−rt)/(r+t+2rt).
The two required products rρ,tρ are strictly below one (each is less than 1−rt), so all comparison values below are defined.

## 2. A new sharp-form necessary inequality eliminating the unknown fourth deviation

For any real vector v, the endpoint matrices G±H are PSD with trace3, so their eigenvalues lie in [0,3]. Thus their squares are bounded above by three times themselves in the PSD order. Applying the elementary difference-of-vectors inequality,
 ||H v||² = ||[(G+H)v−(G−H)v]/2||²
         ≤ (||(G+H)v||²+||(G−H)v||²)/2
         ≤ 3 v^T G v.
Take the actual test vector v=e_1+e_2, the two already-fixed external anchors. Then v^T G v=2(1−sqrt(rt)), and the third component of H v equals ε_1 ε_3 d(r,s)+ε_2 ε_3 d(t,s), whose absolute value is at least |d(r,s)−d(t,s)| for all signs. Hence necessarily
                  [d(r,s)−d(t,s)]² ≤6(1−sqrt(rt)).             (N)

For fixed x>0, the function d(x,y)>0 on y≥0,xy<1 is strictly decreasing in y: A strictly increases, the positive right-hand side 3(1−xy)² strictly decreases, and the positive d-polynomial is strictly increasing in d≥0. The boundary comparison value at y=0 is defined by the same positive-root equation without asserting it is itself a physical anchor. Likewise strict decrease holds in x for fixed y, including y=0. Thus d(r,s)>d(r,ρ) and d(t,s)<d(t,0). In particular if Δ=d(r,ρ)−d(t,0)>0, (N) implies the following exact necessary condition on the two prescribed triple deviations ALONE:
                   Δ² < 6(1−sqrt(rt)).
If Δ>0 and the reverse weak inequality holds, no all-independent quaternionic quartet can extend that actual triple, regardless of the fourth anchor or any skew signs. No root search over fourth profiles is needed.

This already gives a general qualitative family: for any fixed asymmetry ratio t/r=κ>1, let rt approach 1 from below. Then r→1/sqrt(κ), t→sqrt(κ), ρ→0, and d(r,ρ)−d(t,0) tends to a strictly positive number because d(x,0) strictly decreases in x. The right-hand side tends to zero. Therefore for every fixed κ>1 there is an open interval arbitrarily near pair saturation rt=1 in which these ACTUAL triples (realized because rt<1) have no all-independent quaternionic extension. The next explicit region gives a uniform exact quantitative choice, without relying only on continuity.

## 3. Explicit extensive asymmetric near-saturation chamber

Assume the prescribed minimal-face deviations satisfy
              r≤1/3, t≥3, 199/200≤rt<1.
This is a nonempty two-dimensional chamber of actual independent triples; for example r=1/4,t=399/100 satisfies all strict realization conditions. The hypothetical fourth deviation bound gives
 s<(1−rt)/(r+t+2rt)<(1/200)/(3+199/100)=1/998<1/900.

For the small edge (r,s), r s<1/2700. Since sqrt(3)<7/4,
 A(r,s) <3+(7/2)(1/3+1/900)+1/900=2503/600.
Test its positive-root polynomial at d0=9/16. Its value is bounded above by
 (9/16)⁴+2(2503/600)(9/16)²−3(1−1/2700)²
                 =−2565781021/9953280000 <0.
As it is strictly increasing at positive d, the actual d(r,s)>9/16.

For the larger edge (t,s), t≥3 and sqrt(3)>5/3 imply A(t,s)>13. Its positive-root equation gives
 2A d(t,s)² < d(t,s)⁴+2A d(t,s)² =3(1−ts)²≤3.
Thus d(t,s)²<3/26<(7/20)², so d(t,s)<7/20. Hence the left side of (N) is strictly greater than
                (9/16−7/20)²=(17/80)²=289/6400.
But its right side is at most 6(1−sqrt(rt))<6(1−rt)≤3/100, and 289/6400>3/100. Contradiction. This excludes the entire specified continuous chamber for EVERY possible fourth shape and EVERY possible skew assignment. All strict and weak endpoints above have been accounted for.

The known explicit quaternionic dependent-face quartet families are not contradicted by this scoped theorem: it excludes all-independent quartet extensions of the named triples. For physical complex MUB6 under the common-Kramers symmetry, the actual prior repeated-row/dependent-face exclusion means any such surviving full quartet would have all quaternionic triples independent, so the current result also excludes every such physical extension of this particular actual triple family. It makes no assertion about arbitrary complex fourth bases without common Kramers symmetry.

Companion replay verifies the exact rational bounds and determinant algebra; the operator inequality and strict monotone positive-root comparison are analytic proofs above, not sampled estimates.
