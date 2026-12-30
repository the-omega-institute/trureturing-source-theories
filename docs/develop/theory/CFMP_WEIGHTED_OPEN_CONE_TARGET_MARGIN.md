# Explicit uniform nonuniform-cone range for the unrestricted weighted high maximum criterion

## Scope
This extends the coupled unrestricted-star three-plus-six theorem and its weighted triangle/star, high-only four-cycle and opposite-pair generalizations (CFMP_COUPLED_UNRESTRICTED_STAR_ORDINARY.md, CFMP_WEIGHTED_TRIPLE_CYCLE_CORE_ORDINARY.md, CFMP_WEIGHTED_OPPOSITE_CORE_ORDINARY.md). Here actual target cone angles can vary independently and exceed fullturn by an explicit positive uniform margin. It uses a stronger coefficient certificate rather than only strict pointwise angle floors. No unrestricted CFMP, no new literal carrier claimed.

Let actual finite closed orientable face-paired ideal pseudo-triangulation have unreversed edges, negative-Euler closed vertex links, and strict angle allocation for the actual prescribed positive targets τ_e, with
  0<τ_e≤2π+1/500
for every owner. Partition H,L. For each high choose disjoint literal cells (one witness option per distinct cell for that h), with weights T=4, C=6, O=3 as in the weighted criterion: arbitrary-complement triangle OR star of 3 h edges, high-only four-cycle of 4 h edges, high-only opposite pair of 2 h edges. Weight≥12 per high. Each low has six distinct singleton guards with all other five slots high. No restriction on remaining cells. Then the prescribed targets have a unique genuine ordinary positive metric.

The all- T special case uses three arbitrary complementary triangle/star witnesses per high. Existing actual unrestricted-star 124-cell and weighted 40-cell carriers satisfy the hypotheses and have independently variable full-dimensional targets in this explicit range (see §4). This is stronger than a continuity-only open neighborhood statement; the constants are uniform over all finite actual carriers satisfying these witness conditions and strict allocation.

Actual positive generalized existence from strict allocation and uniqueness are as in prior proofs, Luo–Yang arXiv:1404.5365v2 Thm6.3 and Thm5.1, positive raw interface protected OriginalCosineDeterminantInterface blob5313a9497d36d1cd06d045384b201594656a0f55.

## 1. Uniform triangle margin from stronger exact polynomial coefficient certificate

Use the same arbitrary-complement triangle chart and variables of the preceding sharp 2π/3 theorem: common h cosh x>1, star coshes a≥b≥c>1, p=a−b≥0, q=b−c≥0, z=c>1. Define
  A_a=x(b+c)−(x−1)a
and cyclic analogues, common U=D_i−A_i²>0 in ordinary chart, L=(x−1)(2x−1)(x+1), P=UΣA_i−Π A_i, V=Σ_{i<j} A_i A_j−U, D=Π_i(A_i²+U). All exact prior symbols. For x≥1731/1000>x1, prior theorem gives S>2π/3 and P>0; if S≥π the new bound is immediate. Otherwise V>0, cos S=−P/√D.

Define stronger polynomial
  Z=4P²−D−2L²V.
Substitute x=(1731+t)/1000, z=1+u, with t,u,p,q≥0. Both Z and D have x-degree9, so clear by the SAME positive factor 1000^9. The exact resulting Z has 583 nonzero coefficients, D has566. Every coefficient in each support is positive, and for EVERY D monomial its Z coefficient is strictly larger than its D coefficient divided by 250. (Smallest ratio exactly attained at shifted key (t^0,p^1,q^5,u^0), coefficient pair 1005761206224000000000000000 / 244532786247408000000000000000, which is >1/250. Every monomial of D is checked, not only this minimum.) Companion formal BigInt polynomial replay proves these assertions coefficient-by-coefficient. Thus for all t,u,p,q≥0, strict 250Z>D>0: even at all zero shifts, the positive denominator has nonzero constant and the strict coefficient inequality applies. Therefore because 2L²V≥0, 4P²−D≥Z>D/250, and
  cos S<−√(251/1000)<−(1/2+1/1250).
The last strict inequality is exact by squaring 313/625. The cosine is 1-Lipschitz and strictly decreasing on (0,π), so if S≤2π/3+1/1250, its cosine would be ≥−1/2−1/1250, contradiction. Hence uniformly
  S>2π/3+δ, δ=1/1250,
whenever x≥1731/1000 and arbitrary positive star coshes. A flat cell contributes π to the h triangle and satisfies the same strict bound. This strengthens the sharp theorem on a slightly smaller x-range by a quantitative uniform margin; no unjustified compactness at infinite star lengths.

## 2. Other uniform witness margins and coupled high bound

Suppose a positive generalized solution has max high cosh X≥C0=1731/1000. Let Z_low=max low if any. In an h-star witness at this maximal high, if Z_low≤(21X²−31)/10 (or no lows), the actual complementary coshes≤Y=max(X,Z_low)≤(21X²−31)/10 (verify at X≥C0 and increasing difference). Thus truncation side coshes≤31/10. The exact hyperbolic L'Huilier/Jensen equilateral area bound proved in previous coupled theorem gives star S≥3 arccos(31/41). This exceeds 2π/3+δ. Indeed cos(2π/9)>31/41+1/3750 by the exact Taylor lower 1−t²/2+t⁴/24−t⁶/720 at t=44/63, with π<22/7 and monotonic lower polynomial on [0,44/63]. The replay gives the rational cross-multiplication; cosine Lipschitz gives arccos(31/41)>2π/9+δ/3. Flat stars contribute π as always.

A high-only cycle or opposite-pair witness at the maximal high has raw cosine≤X/(2X−1)≤1731/2462 by the exact earlier formulas and derivatives. This is <1/√2−δ by squaring the rational 1731/2462+δ (replay). Thus every such angle >π/4+δ by cosine Lipschitz. The four-cycle contribution >π+4δ and opposite pair >π/2+2δ. With weights T=4, C=6, O=3, each witness contributes > its weight times (π/6+δ/4): for T exactly base+δ; for C/O even more. If all three types have the above floors then 12 weight gives >2π+3δ>2π+1/500, contradicting the actual allowed target at the maximal high. Therefore lows must exist and
  Z_low > (21X²−31)/10.

Let u=X², choose low e at Z_low. In each singleton guard if flat avoiding e, the selected high-high pair r,o≤X has low Z_low as transverse. Actual numerator N>(r+1)[Z_low+1−(r−1)o]>0, since Z_low+1> (21/10)(u−1) > X(X−1). Thus every flat guard contributes π at e.

In an ordinary guard with N≥0, the crude bound previously proved gives cos α<(2u−Z_low+1)/(Z_low+1)<(41−u)/(21(u−1)); if N<0 angle>π/2 directly. Define δ_low=1/2500. At u≥5 last quotient≤36/84<1/2−δ_low, so every guard contributes >π/3+δ_low by cosine Lipschitz, exceeding actual target after six since 6δ_low>1/500. Thus C0≤X<√5.

Now the exact transverse derivative bracket at r=Z_low is strictly >−X(u−1)+2 Z_low+2>(21/5−X)(u−1)>0. Therefore maximize all four transverse coshes at X and opposite→1 to obtain the refined raw cosine
  < (2u−Z_low+1)/(2u+Z_low−1) < (41−u)/(41(u−1)).
The latter decreases for u>1, and at u=C0²=2996361/1000000 equals38003639/81850801 <1/2−δ_low. Again all six guards contribute >π/3+δ_low, contradiction to τ_e≤2π+1/500. Therefore every high cosh<C0. No assumption star complements high, no assumption target equality, and no cyclic length comparison.

## 3. Low cap, ordinary realization

If any low z>3, all other slots in its guards have high coshes <C0<2. Previous exact raw monotonicity (r≥2, transverses≤2) gives raw cosine at e
  < (2 C0²−z+1)/(2 C0²+z−1)
  < (C0²−1)/(C0²+1)=1996361/3996361 <1/2−δ_low.
All six actual guard angles strictly >π/3+δ_low, contradiction to upper target. This is a raw clamped statement; any flat selected e has π, and high-high selected avoiding e impossible, consistent with the bound. Hence all low≤3. All actual owner coshes≤3, strict selected opposite-product obstruction forbids every generalized flat anywhere. Variational positive generalized existence and ordinary uniqueness apply to prescribed targets, proving theorem.

## 4. Exact replay and actual cone region

Standalone replay replay.js verifies previous five exact polynomial identities and the new shifted coefficients: D566, Z583, all positive and strict uniform 250 ratio support containment, exact minimum coefficient pair as in §1. It additionally checks integer cross-multiplications for every quantitative trigonometric and guard margin above. Hosted actual PASS, no floating comparison. The actual previous 124-cell unrestricted-star carrier and 40-cell core carrier are verified separately; they have high degree≥78 in the 124 case and≥94 in the opposite-core 40 case, at most two low incidences at any corner, low degree≥6. For any independently chosen positive τ_e≤2π+1/500, set each literal occurrence angle share τ_e/d_e. Each corner sum strictly below π because normalized by π it is at most (2+1/(500π))(2/6+1/78)<1 (π>3 gives exact rational comparison). Thus strict angle allocation is automatic over this full positive independent target box for these actual carriers, no prespecified target equality.

This is a uniform explicit above-fullturn allowable region while preserving genuine ordinary hyperideal geometry. It says nothing about arbitrary carrier targets outside the witness/strict conditions, and no native analytic proof is asserted.
