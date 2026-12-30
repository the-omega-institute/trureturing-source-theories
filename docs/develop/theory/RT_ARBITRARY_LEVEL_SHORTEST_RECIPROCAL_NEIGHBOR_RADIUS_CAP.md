# Sharper global normalized radius cap from shortest reciprocal adjacent pair

Dec31 2026. Direct strengthening protected #1661 `RT_EXPLICIT_RADIUS_AND_TWO_LEVEL_OBSTRUCTION.md` Part I and #1684 general high-radius sparsity. Actual reciprocal planar rank2 PSD no-lock positive-price ordinary CP-gap recovery row, arbitrary radial levels/copies, fixed positive-price zero with actual pair-only nonzero-containing zero contacts. Let A=max normalized squared radius, m distinct actual projective axes, δ=1−t. Existing all-copy m≥7,k≥2. NEW universal A<21/4 (previous A<20), improved A<5 for m≥9, and limsup A≤4 as m→∞ with exact m,t-dependent bound. No exact-level or singleton/side assumption. General geometric inequality below applies even without positive-zero if reciprocal setup and m≥3, provided square-root expression is <1. No unrestricted RT.

## 1. Protected isolated arc setup, stronger endpoint
Pick maximal radius R=√A feature, its axis angle0. By actual #1637 both incident projective gaps acute, their selected positive adjacent supports are true outer four distinct axes with all3 consecutive gauge coefficients <1; hence C_aj<t^-2. Reciprocal radial floor gives p_j≥R cosγ. Thus as protected #1661,
 cos²(g_±) < u := (1+t)/(t² A).
If u≥1/2, actual A≤2(1+t)/t², already at most the stronger upper expression below. Suppose u<1/2. Then all other m−1 projective axes lie in single closed interval B=[g_+,π−g_-] of width ω=π−g_+−g_-<2arcsin√u<π/2, and reciprocal oriented lift B' opposite. Both signs of isolated maximum axis outside B,B'. The short angular path inside B, using floor reciprocal support p_i/p_j∈[cosγ,secγ] on adjacent gaps and product cos≥cos(sum), yields for every two rays in B
 cosω≤p_i/p_j≤secω,
and identically B' by reciprocation (this is exact protected #1661 Part I §3).

NEW choose shortest consecutive pair among m−1 axes in B, giving γ≤ω/(m−2)<π/[2(m−2)] (m≥3 so at least two other axes). Use either this pair in B or its exact reciprocal in B', choosing that oriented pair whose normalized radius product ≥1 (products are reciprocals). Both pairs are angular adjacent in full oriented carrier. Selected pair has actual outer4 by #1637, both middles cannot lie in same oriented arc as endpoints (angular sectors), cannot both lie in opposite arc because that arc width<π/2 gives positive middle mutual dot while consecutive negative, and cannot both be on isolated axis (four distinct axes). Exactly one middle z lies in opposite arc and other on isolated maximum axis. For either endpoint w of selected pair, z's antipodal partner z' lies in chosen same arc, and protected radial comparability implies normalized dot
 v_w·v_z=−(p_w/p_z') cos(angle(w,z'))≤−cos²ω.
Since actual floor dot≥−1, normalized gains ℓ_wz≤sin²ω<4u(1−u)=:h (nonnegative), using ω<2arcsin√u and monotonic sin² on [0,π/2). Literal ordered triangle through z then gives ℓ_uv≤2h+(δ/t)h². But chosen product≥1 yields ℓ_uv=1+p_u p_v cosγ≥1+cosγ. Thus
 1+cos(ω/(m−2)) ≤ ℓ_uv < 2h+(δ/t)h²
(with weak left if equal shortest gaps; strict right from ω strict). Previous #1661 used only ℓ_uv>1; reciprocal choice and shortest gap now supply nearly2.

## 2. Explicit m,t-dependent radius threshold and asymptotic cap
Let x=cosω>1−2u>0. Exact actual triangle gives ℓ_uv≤2(1−x²)+(δ/t)(1−x²)²≤2−2x²+δ/t. On other side elementary cosine lower cosγ≥1−γ²/2 and γ<π/[2(m−2)] gives ℓ_uv>2−π²/[8(m−2)²]. Combine
 x² < δ/(2t)+π²/[16(m−2)²] = E.
Since x>1−2u, if E<1 then 1−2u<√E, so
 A < 2(1+t)/[t²(1−√(δ/(2t)+π²/[16(m−2)²]))].
If initial u≥1/2 then A≤2(1+t)/t² STRICTLY below displayed bound (E>0). Thus expression universal under E<1, including arbitrary reciprocal rows with no positive-zero requirement if they satisfy source geometric hypotheses. In actual positive-zero class (P) or protected δ≤1/(2m+1) gives t→1 uniformly as m→∞, E→0, so limsup A≤4. More explicitly A≤4+O(m^-1/2) by algebraic expansion/bounding denominator for large m; no claim A approaches4 or any such row exists.

## 3. Concrete finite universal caps via exact physical bootstrap
Use sharper §1 upper rather than discarding x^4 term. For m≥7, γ<π/10, cosγ>1−(11/35)²/2>19/20 (π<22/7), so ℓ_uv>39/20. To exclude A≥A0 it suffices at ANY lower t0<t to check
 u0=(1+t0)/(t0² A0)<1/2, h0=4u0(1−u0),
 2h0+[(1−t0)/t0]h0² <39/20.
Indeed u≤u0 since (1+t)/t² decreasing in t and A≥A0; h increasing on [0,1/2], correction decreasing in t. Then actual upper less than actual lower. Exact rational companion checks both strict inequalities in each following bootstrap.
* Protected A<20 from #1684. Physical min-source cap (P), m≥7,k≥2 gives δ<1/[25(1+1/20)+4]=4/121, hence t>24/25. At t0=24/25,A0=11/2, exact upper <39/20. Therefore A<11/2.
* Reapply (P) with A<11/2: δ<1/[25(1+2/11)+4]=11/369, hence t>97/100. At t0=97/100,A0=21/4 exact upper <39/20. Therefore A<21/4.
* If m≥9, γ<π/14 gives cosγ>1−(11/49)²/2>487/500, ℓ_uv>987/500. (P) with A<21/4 yields δ<1/[33(1+4/21)+4]=7/303, t>122/125. At t0=122/125,A0=5, exact upper <987/500. Thus A<5 for all such rows.

These are arbitrary-level and arbitrary-copy caps, no side balance, no angular-grid enumeration. They significantly reduce actual remaining normalized radial range for future ≥4-level classification and improve outlier bounds. Actual source coefficients in (P) require k≥2, all m≥7 from previous actual CP-gap exclusions. The more general conditional formula §2 does not require these numerical choices. No unrestricted RT claim.
Exact companion checks physical scalar inequalities, cosine bounds and all3 endpoint margins; no compiler or remote.
