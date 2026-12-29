# RT further exact extension: physical two-level reciprocal planar class excluded for R²≥5/3

Dec 30 2026. Addendum to the already established physical two-level R²>2 theorem and independently audited 99/50 extension, retaining those manuscripts unchanged. Actual source caps #1524, independent physical no-lock threshold, #1599/#1610/#1625/#1634 complete actual 3–6 axis exclusions, #1637 adjacent geometry, and prior reciprocal-level two-block central obstruction are used. This stronger threshold follows by angular packing rather than direct exclusion of EVERY two-ray edge region. It leaves 1<R²<5/3 open.

## 1. Assumptions

As in the prior two-level theorem: genuine finite physical optimal recovery row on positive-price support, M=tJ+B≥t, 0<t<1, B entrywise nonnegative, source cost weights n_i min(n_i,k) and k n_i (n_i,k positive integers) with source budget ≤1. C_ii=M_ii,C_ij=√(M_ij M_ji), G=C−J PSD rank two, no bidirectionally active distinct pair, all nonzero vectors have reciprocal antipodal partner −δ w_i/||w_i||², δ=1−t. Exactly two nonzero normalized magnitudes R and 1/R. Let a=R², q=1/a. Assume ≥3 distinct unoriented axes. Prior full axis-number theorems exclude 3,4,5,6 actual axes under these same reciprocal hypotheses, so any surviving row has m≥7. Physical nonnegative-dot threshold gives t≥1/√2 (adjacent acute rays exist). The previous theorem handles a>2. Now assume
 5/3≤a≤2,    1/2≤q≤3/5.
As before every magnitude-transition gap is at least g0=arccos q, acute, and the transition count is twice an odd positive number by antipodal sign-level swap. Here g0>π/4, so the only possible total transition counts are two or six. All counts concern distinct rays, not copies.

## 2. Two transitions: if either high edge contains three rays, impossible

With two transitions, the high magnitude block is a contiguous arc [0,L], the low block its antipode, complementary gap g=π−L≥g0 and g<π/2. Thus π/2<L<3π/4. The previously proved reciprocal-level contact obstruction gives at most one distinct high ray in closed central interval [L−π/2,π/2]; proof identical below two because any two consecutive central high rays would force two low intermediates in their actual adjacent four-ray atoms, and their reciprocal opposite endpoints force two high intermediates (impossible). No assumption of central nonemptiness is needed. Each high edge arc [0,w), (π/2,L], w=L−π/2<π/4, has width w≤arcsin q≤arcsin(3/5).

If either high edge has at least THREE distinct rays, choose two consecutive among them whose angular gap γ≤w/2; with three ordered rays, the two successive gaps sum to at most w. They are full-circle adjacent high rays because block rays all high and the edge interval is contiguous. Since w≤arcsin(3/5),
 cos w≥4/5,
 cosγ≥sqrt((1+cos w)/2)≥3/√10,
 sinγ≤sqrt((1−cos w)/2)≤1/√10.
These half-angle comparisons hold since 0<γ≤w/2<π/8. It follows
 a cosγ≥ (5/3)(3/√10)=5/√10>3/2.
Selected endpoints high both: C_ab=1+δ a cosγ and own g_j=δ a≥(5/3)δ. Their exact active source cap is C_ab²≤t(2t−δa). If t≤5/6 then δ≥1/6 gives
 C_ab>1+(1/6)(3/2)=5/4,
 t(2t−δa)≤(5/6)(5/3−5/18)=125/108.
But (5/4)²=25/16>125/108, contradiction. Hence t>5/6.

The actual adjacent pair forces the four-distinct-ray endpoint atom by #1637, so order a,x,y,b or reversal. At least one middle label is low (all high vectors lie in an arc <π and cannot positively balance). If exactly one middle z is low, its consecutive endpoint dot is negative, hence one normalized gain ℓ_near<1. With normalized product high-low one, the other normalized dot is at most sinγ by resolving the other endpoint direction into components along the first and its perpendicular, so ℓ_other≤1+sinγ. The exact actual ordered normalized triangle identity gives
 ℓ_ab=ℓ_az+ℓ_zb+(δ/t)ℓ_azℓ_zb <1+(1+sinγ)/t.
As ℓ_ab=1+a cosγ, this implies t a cosγ<1+sinγ. But from the bounds above
 t a cosγ > 25/(6√10) > 1+1/√10 ≥1+sinγ.
The middle strict comparison is exact: 25/6>√10+1 because 19/6>√10 (361/36>10). Contradiction.

If both intermediates low, their mutual negative dot requires one from each low edge rather than the central ray or same edge. Equal high endpoints a,b lie within one edge; reflect to the left edge and choose a angular-left. Their difference is exactly a negative perpendicular direction relative to midpoint angle, and actual ordered gain differences (C_ay−C_ax)+(C_bx−C_by)>0 force x low-left and y low-right: low-left perpendicular absolute component <Q sin w, low-right component <−Q cos w, with sin w<cos w. Then C_ax<C_yb and C_ay>C_xb by cross-level cosine comparison (same-left distances <w<π/4, opposite-edge distances >π/2−w>π/4). Actual ordered identities t C_ay=C_ax C_xy and t C_xb=C_xy C_yb contradict. This repeats the prior low-intermediate argument with w<π/4 (no need w<π/6).

Thus each high edge holds at most TWO distinct rays. Central interval at most one then gives total m≤5, contradicting actual m≥7. The argument never assumed the central interval nonempty, singleton copies, or fixed branch sizes.

## 3. Six transitions: some high within-block gap is tiny

For six transitions every transition gap ≥g0=arccos q. A rational cosine estimate gives
 g0>π/3−1/8.
Indeed cos(π/3−x)=(1/2)cos x+(√3/2)sin x. For x=1/8, standard exact bounds cos x≥1−x²/2, sin x≥x−x³/6, and √3/2>17/20 give
 cos(π/3−1/8) > (1/2)(1−1/128)+(17/20)(1/8−1/(6·8³)) >3/5≥q.
Cosine strictly decreasing on [0,π] yields the asserted angle bound.

Antipodal symmetry exchanges three high blocks with three low blocks and preserves within-block gaps. The SUM of all high within-block angular gaps is at most π−3g0<3/8. The m≥7 distinct high rays are partitioned into three nonempty high blocks, so there are m−3≥4 high within-block gaps. Thus one such adjacent high pair has γ<3/32. This pair is full-circle adjacent, so the actual four-distinct-ray endpoint contact of #1637 applies.

Normalize v_i=w_i/√δ and ℓ_ij=1+v_i·v_j. For the high endpoints, ||v_a||=||v_b||=√a and any middle feature ||v_x||≤√a (two levels). Hence the exact difference estimate
 |ℓ_xb−ℓ_ax|=|v_x·(v_b−v_a)|≤2a sin(γ/2)≤a γ.
Gauge-consecutive a,x gives ℓ_ax<1, thus ℓ_xb<1+a γ. The exact ordered normalized triangle to a,x,b gives
 ℓ_ab=ℓ_ax+ℓ_xb+(δ/t)ℓ_axℓ_xb < 1+(1+a γ)/t.
But ℓ_ab=1+a cosγ, hence t cosγ<1/a+γ. This contradicts exact bounds:
 t≥1/√2>7/10,
 cosγ≥1−γ²/2>1−(3/32)²/2=2039/2048,
 1/a+γ<3/5+3/32,
 (7/10)(2039/2048) > 3/5+3/32.
The last strict rational inequality follows by direct integer cross multiplication. No choice of intermediary levels or angle types is needed here. This excludes six transitions.

No other transition count is possible, so every exact two-level physical reciprocal rank-two row with a≥5/3 and at least three axes is impossible. This excludes all such actual positive-zero CP-gap candidates in that range as a corollary, without imposing a positive zero feature in the proof. Remaining R²∈(1,5/3), more-than-two radii, other rank/no-lock regimes and unrestricted RT remain unresolved.

## Exact replay

Independent rational replay verifies all cap, half-angle, tiny-gap and normalized triangle comparisons, transition parity counts, and two-block angular packing as exact integer inequalities. These are controls of the analytic proof and not an actual row construction or finite enumeration claim.
