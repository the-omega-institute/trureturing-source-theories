# Calderon Problem 6.9: canonical Barnes double-Gamma continuation of the literal Gaussian rectangle coefficient

## Exact source and priority

Kevin Calderon, *Ljunggren–Jacobsthal and Bailey-Type Congruences for Rectangular Gaussian Binomial Coefficients*, arXiv:2608.00347v1 (31 July 2026), §6.2 Problem 6.9, https://arxiv.org/html/2608.00347v1#S6.SS2, printed pp21–22. The named problem requests construction of a canonical Barnes double-Gamma representation of the rectangular coefficient, with periods 1 and i, and asks whether it gives a meromorphic continuation in all four parameters compatible with both lattice directions and the original arithmetic normalization. The literal coefficient is equation (6.2) with ω=i:
R(A,B;C,D)=∏_{x=A−C+1}^A∏_{y=B−D+1}^B(x+iy) / ∏_{x=1}^C∏_{y=1}^D(x+iy), for integers A≥C≥1, B≥D≥1. Source recurrences (6.8),(6.9) and boundary convention R(A,B;0,D)=R(A,B;C,0)=1 are the compatibility targets.

Exact organization PR/issue searches “Calderon Barnes”, “Calderon 6.9”, “rectangular Barnes Gamma” and “Barnes continuation” returned no relevant result (one unrelated Barnes-estimates issue). External exact author's title/Problem6.9/Barnes continuation searches returned primary paper and secondary summaries only. Existing protected Calderon C6.3, C6.4 and C6.5 are distinct arithmetic conjectures and excluded. Barnes's standard multiple gamma/zeta theory is prior mathematical machinery, not a new invention. In particular, Shahen Alexanian and Alexey Kuznetsov, *On the Barnes double gamma function*, arXiv:2208.13876v2 (2023), pp2–3 eqs (7)–(8), https://arxiv.org/pdf/2208.13876v2, explicitly establish/collect the standard complex-τ shifts for τ=i and the symmetric Γ₂ relation; their stated period-angle condition includes |arg 1−arg i|=π/2. Their G(z;τ) is the entire asymmetric convention, distinct from the symmetric Γ₂ used as G(z) below. S. N. M. Ruijsenaars, *On Barnes' Multiple Zeta and Gamma Functions*, Adv. Math. 156 (2000), 107–132, DOI 10.1006/aima.2000.1946, is the prior multiple-zeta/gamma integral and difference-equation machinery. The rotated Mellin construction below is an independent exposition of these known special-function ingredients, not a new general Barnes continuation. The novel target is the exact literal Calderon eight-factor application, both recurrences and arithmetic normalization. Priority search is bounded, not an absolute worldwide guarantee.

## Canonical construction and theorem

Let z₀=1+i. Choose G(z)=Γ₂(z|1,i) in the Barnes zeta normalization exp(∂ₛζ₂(0,z|1,i)). Define, as meromorphic functions,
P(w;C,D)=G(w+C)G(w+iD)/[G(w+C+iD)G(w)],
R_B(A,B;C,D)=P(z₀+A−C+i(B−D);C,D)/P(z₀;C,D).
Equivalently, the requested bounded eight-factor expression is
R_B =
 [G(z₀+A+i(B−D)) G(z₀+A−C+iB) G(z₀+C+iD) G(z₀)] /
 [G(z₀+A+iB) G(z₀+A−C+i(B−D)) G(z₀+C) G(z₀+iD)].

This is meromorphic in all four independent complex variables, agrees exactly with the original Gaussian rational coefficient at every proper integer point, is identically one on either lower boundary C=0 or D=0, and satisfies the meromorphic versions of both source successive-quotient recurrences. These statements settle all clauses of Problem6.9 in the specified canonical zeta normalization. No claim of uniqueness among arbitrary meromorphic interpolants is needed or true.

## Self-contained Barnes construction for the complex periods

The periods 1 and i share an open half-plane but i has zero real part. To avoid an unjustified use of a positive-real-period theorem, let θ=e^(−iπ/4), a=θ, b=iθ, so Re(a),Re(b)>0. On H={z:Re(θz)>0}, set w=θz. For Re(s)>2, the rotated Barnes zeta
Z₂(s,w|a,b)=∑_{m,n≥0}(w+ma+nb)^(−s)
converges absolutely and locally uniformly, principal logarithm. This follows from Re(w+ma+nb)≥c(1+m+n) locally on H. By termwise Mellin integration,
Z₂(s,w)=Γ(s)^{−1}∫₀^∞ t^{s−1} e^(−wt)/[(1−e^(−at))(1−e^(−bt))]dt.
The integral denominator expansion at 0 is Laurent of order two:
f(t)=c_{−2}t^{−2}+c_{−1}t^{−1}+c₀+O(t),
c_{−2}=1/(ab),
c_{−1}=(a+b)/(2ab)−w/(ab),
c₀=1/4+a/(12b)+b/(12a)−w(a+b)/(2ab)+w²/(2ab).
Subtract these three terms on t∈(0,1), add their elementary Mellin integrals c_{−2}/(s−2)+c_{−1}/(s−1)+c₀/s. The subtracted integral is holomorphic in s near zero and locally holomorphic in w by uniform bounds; the large-t part converges exponentially. The zero of 1/Γ(s) at zero removes the pole c₀/s, so Z₂ is regular at zero, jointly locally analytic. Define
ζ₂(s,z|1,i)=θ^s Z₂(s,θz|θ,iθ),
G(z)=exp(∂ₛζ₂(0,z)).
For Re s>2 this is exactly the unrotated double series ∑(z+m+in)^(-s) on H, not a freely chosen normalization: all unrotated arguments have principal arguments in (−π/4,3π/4) and the branch identity log(θ u)=log θ+log u holds. Analytic continuation is unique in s. Thus G is the standard zeta-normalized Barnes Γ₂, nonzero and holomorphic on H. A different admissible rotation agreeing on the common half-plane yields the identical normalized value by the same series, so rotating is merely a construction device.

Likewise, using one denominator, the Barnes ζ₁(s,z|t) and Γ₁(z|t)=exp(∂ₛζ₁(0,z|t)) for t=1,i are defined on H with Laurent subtraction of order one. The defining sums at large Re s give exact shift identities:
ζ₂(s,z+1)=ζ₂(s,z)−ζ₁(s,z|i),
ζ₂(s,z+i)=ζ₂(s,z)−ζ₁(s,z|1),
ζ₁(s,z+t|t)=ζ₁(s,z|t)−z^(−s).
By analytic continuation in s and differentiation at zero,
G(z+1)=G(z)/Γ₁(z|i),
G(z+i)=G(z)/Γ₁(z|1),
Γ₁(z+t|t)=z Γ₁(z|t).
All identities hold on H, closed under addition of either period.

To extend Γ₁(z|t) to all z∈C, choose a large nonnegative integer m so z+mt∈H, and set Γ₁(z|t)=Γ₁(z+mt|t)/∏_{j=0}^{m−1}(z+jt). On any fixed bounded neighborhood a single large m suffices, giving a meromorphic function; choices agree by repeated shifts on H. Extend G similarly by
G(z)=G(z+m) ∏_{j=0}^{m−1}Γ₁(z+j|i).
Again local meromorphic expressions agree by the shift on H. Both original G shift identities extend meromorphically everywhere by the identity theorem, including the i direction. This explicitly constructs the required complex-period Barnes function rather than assuming its meromorphic continuation.

## Exact arithmetic and the two recurrence identities

For nonnegative integers C,D and w∈H, telescoping the defining zeta sums gives the literal finite identity
ζ₂(s,w+C)+ζ₂(s,w+iD)−ζ₂(s,w+C+iD)−ζ₂(s,w)
=−∑_{x=0}^{C−1}∑_{y=0}^{D−1}(w+x+iy)^(−s).
This holds by inclusion–exclusion of the two tails for Re s>2 and hence near zero by analytic continuation. Differentiate at s=0 and exponentiate; differentiation of each negative summand contributes log(w+x+iy), so
P(w;C,D)=∏_{x=0}^{C−1}∏_{y=0}^{D−1}(w+x+iy).
At each proper integer A,B,C,D both w and denominator start z₀ lie in H, and the products are nonzero. Their exact ratio is the original source coefficient with absolutely no multiplicative factor or ambiguity. For all complex parameters with C=0 or D=0, the corresponding meromorphic cross ratios cancel identically, so the prescribed boundary normalization holds.

The eight-factor expression is meromorphic jointly in the four complex independent parameters: each occurrence of G is a meromorphic one-variable function pulled back by a nonconstant affine complex-linear map; on a local neighborhood take its holomorphic numerator and denominator and compose; quotient of these finitely many holomorphic functions is meromorphic. No factor is identically singular, as proper positive integers are regular. Thus simultaneous continuation in A,B,C,D is established.

Set W=A−C+1, Y=B−D+1, w=W+iY. From the two G shift equations, direct cancellation gives the identities of meromorphic functions:
R_B(A,B;C,D)/R_B(A,B;C−1,D)
= [Γ₁(w+iD|i)/Γ₁(w|i)]·[Γ₁(C+i|i)/Γ₁(C+i+iD|i)],
R_B(A,B;C,D)/R_B(A,B;C,D−1)
= [Γ₁(w+C|1)/Γ₁(w|1)]·[Γ₁(1+iD|1)/Γ₁(1+iD+C|1)].
The ordinary scaled Gamma formula in the chosen normalization is Γ₁(z|t)=t^(z/t−1/2)Γ(z/t)/√(2π) with principal log t for t=1,i. It follows directly by factoring t^(−s) from ζ₁(s,z|t)=t^(−s)ζ_H(s,z/t) in an overlapping initial sector and using the standard Hurwitz zeta identities ζ_H(0,u)=1/2−u and ζ_H'(0,u)=logΓ(u)−(1/2)log(2π); both sides then continue meromorphically. The scale factors i^D cancel between the first two ratios. Thus the above become
R_B(C,D)/R_B(C−1,D)
= Γ(B+1−iW)/Γ(B−D+1−iW) · Γ(1−iC)/Γ(D+1−iC),
R_B(C,D)/R_B(C,D−1)
= Γ(A+1+iY)/Γ(A−C+1+iY) · Γ(1+iD)/Γ(C+1+iD),
with A,B held fixed. At proper integer arguments ordinary Gamma recurrence recovers exactly the finite-product successive quotients (6.8) and (6.9). These equations hold meromorphically even at points where the raw quotient is indeterminate, in the sense of meromorphic identities. The two directions commute because the R_B function realizes both globally.

## Direct convergent integral of the ratio

On the region where all eight rotated affine arguments of G have positive real part, the mixed zeta difference for log R cancels all Laurent singular terms at t=0. With Z=θ(1+i), W=θ(1+i+A−C+i(B−D)), a=θ, b=iθ, the resulting direct formula is
log R_B = ∫₀^∞ [(e^(−Zt)−e^(−Wt))(1−e^(−aCt))(1−e^(−bDt))] / [t(1−e^(−at))(1−e^(−bt))] dt.
Indeed the four-corner factor for P is −(1−e^(−aCt))(1−e^(−bDt)); subtraction of the two starts leaves the displayed numerator. Near zero the ratio extends continuously with limit (W−Z)CD, and at infinity each expanded term has positive real exponential damping by the stated domain. Since 1/Γ(s) has simple zero at s=0, derivative of the combined Mellin zeta equals this integral directly; the θ^s derivative contributes zero because the combined zeta value at s=0 is zero. This also provides a numerically stable expression and an independent verification route not requiring evaluation of individual large Barnes factors.

## Canonical normalization versus uniqueness

The zeta prescription specifies G without arbitrary normalization. Even replacing G by exp(q(z))G for an arbitrary polynomial q of degree at most two does not change the final eight-factor R_B: the mixed difference q(w+C)+q(w+iD)−q(w+C+iD)−q(w) is −2 q₂ C iD, independent of w, and cancels between the translated and standard cross ratios. This shows robustness with respect to customary quadratic exponential Barnes renormalizations.

On the other hand, the integer lattice data and two unit-shift equations alone cannot determine a unique meromorphic interpolant. Multiplying R_B by exp(sin(2π C)sin(2π D)) preserves the two lattice-direction recurrences (each factor is 1-periodic), all integer values, and both zero-lower boundaries, but changes generic complex values. Therefore the theorem proves a canonical zeta-normalized Barnes continuation, not uniqueness without analytic normalization.

## Replay and boundaries
The replay (untouched Python EXIT0: 1,936 exact mixed-difference panels; 7 numerical Mellin comparisons with maximum relative error 1.17162684863×10⁻⁵⁵; RESULT PASS) independently evaluates the exact four-tail lattice cancellation on a common finite truncation, requiring the difference multiset to equal the literal negative C×D rectangle. It compares the resulting Gaussian-rational ratios to direct source products. An independent high-precision direct mixed Mellin integral additionally evaluates the actual Barnes ratio after cancellation of all Laurent singular parts, checks positive integer values and both recurrence directions at nonintegral and genuinely complex parameter points. The analytic proof, not the finite or numerical checks, establishes the meromorphic continuation. No native Lean proof is claimed here; pinned repository does not yet have the general complex-period Barnes Γ₂ analytic library. This is distinct from the earlier reciprocal-moment and higher-congruence problems.
