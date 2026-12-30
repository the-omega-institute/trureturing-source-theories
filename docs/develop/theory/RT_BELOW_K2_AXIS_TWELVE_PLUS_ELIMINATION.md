# Exact-three-level BELOW k=2: eliminate all m≥12

Dec31 2026. Actual singleton reciprocal planar pair-only-zero no-lock positive-price CP-gap, all nonzero BELOW all zeros. Follow prior below-wedge and k≥3 endpoint-type near-isotropy theorem; m≥9. New independent bounded arithmetic extension: m≥12 impossible at k=2. Remaining BELOW k2 m≤11 (m≥9 or m≥10 when new m9 theorem independently verified). No full below closure. Unlike previous concavity endpoints, this is a certified finite rational cover of the entire continuous s interval using monotone envelope bounds, not a grid test.

## 1. Improved physical scalar bounds
At k=2,m≥12, (W) implies
 (a−1)[45(1+1/a)+4]<23.
At A=1273/1000, left >23 by exact cross-products, increasing in a>1. Hence a<A. By (P), δ<1/[45(1+1/A)+4]<1/84. Put d=1/84,t0=83/84, r=1129/1000, l=886/1000. All radii in (l,r) since l²<1/A<A<r².

For distinct signed pair cosγ≥.49, previous outer-four proof applies unchanged with A,d: opposing-cone product ≤[2−(1+.49)/A]²/4 plus d/t0<1. Nonouter contradiction via six endpoint-specific E² upper vs squared ℓ lower from k3 note, replacing A and .894 by l; all six strict exact. We thus have literal outer four A,X,Y,B. Use s=sin(γ/2)>0, c=√(1−s²), s²≤.255, s<.505. Endpoint-middle exact horizontal equations from #1657 as before. Parameter bounds by endpoint types HH/UU, HU, HL, LL, LU:
 Pmax=(A,r,1,1,1), Pmin=(1,1,1,1/A,l),
 Rmin=(2,2,2,2l,1+l), Δmax=(0,r−1,.243,0,1−l),
 r_endpoint,min=(1,1,l,l,l).
HL exact difference (a−1)/√a increasing, square bound at A<.243²; others obvious. Norms D,E∈[1/A,A].

## 2. Exact continuous forbidden interval
For each type define at real S∈[.175,.505] lower c_S, with 0<c_S≤√(1−S²). For every 0<s≤S use
 B=c_S Rmin−d Pmax r,
 N=max(Pmax−1,1−t0 Pmin(1−2S²))+d Pmax A S²+Δmax r S,
 M=N/B.
B positive by certificate, all terms monotone in s where needed: c decreases, N increases. Actual |x|,|y|≤M by exact horizontal equation (initial |x|<r). Lower V≤√(1/A−M²), V>0. By exact horizontal difference,
 |x−y|/s ≤ D0=[d Pmax(A−1/A)S+2 Δmax r]/[c_S Rmin−2d Pmax M].
The difference denominator positive by certificate. No opposing-cone middle and true atom balance force opposite vertical signs; strict ℓ_AY−ℓ_AX>0, together with 2V>D0, implies v,w positive as before. Then ℓ_XY>(t0 r_endpoint,min)(2V−D0)s =L s, but ℓ_XY≤1−1/A+2M².

Cover entire [.175,.505] by 330 closed rational intervals [i/1000,(i+1)/1000], i=175,...,504. In each interval use S=(i+1)/1000 in above envelope. Take exact lower square roots c_S=floor(10^5√(1−S²))/10^5, V=floor(10^5√(1/A−M²))/10^5 by integer binary search and squared inequality. The companion checks, for each of five endpoint types and ALL330 intervals, positive B, positive difference denominator, positive L (implies 2V>D0, so V>0) and
 1−1/A+2M² < L i/1000.
All exact inequalities hold. Thus for every real s in full interval (including endpoints), ℓ lower/upper incompatible. This interval cover is rigorous because estimates at S are bounds throughout [0,S], and s≥i/1000 on addressed interval; no interpolation, sample-to-continuum assumption, or approximate floating calculation. Therefore actual every cosγ≥.49 pair has s<.175.

## 3. Strict close coefficient and full singleton contradiction
For s≤.175 recompute same M envelope using S=.175, and take Mmax largest of five exact rational bounds. Let c0=floor(10^5√(1−.175²))/10^5, V0=floor(10^5√(1/A−Mmax²))/10^5. For every close pair, |x|,|y|≤Mmax, v,w≥V0>0. (Positivity follows from the separate type L>0 at S=.175, and V0 squared lower is positive.) Companion proves
 (Mmax+r·.175)/l<.49,
 so both middle axes are in other projective class. α=2arcsin(.175)<π/6, near/far projective separation as prior note gives exactly two clusters, oriented two signs each. Cross-class |dot|<A·.49<1 ⇒ strict W distinct, and all true sign-list interleaving and price support arguments apply.

Endpoint horizontal ≥l c0, endpoint vertical magnitude ≤r·.175. Middle horizontal ≤Mmax, vertical magnitude ∈[V0,r]. Eliminate one actual middle from atom balance exactly as prior k3 §3: ratio
 K=Mmax(1+r/V0)/(l c0−Mmax r·.175/V0),
 denominator positive by certificate. Both endpoint sum weights bounded by K times either middle. Actual moment gain multiplier ≤Cmax/C_ab<1+d A, therefore κ≤K(1+d A). Exact companion checks
 K(1+d A)(1+A)<1.
This supplies κ<1/(1+ρ) with ρ=a≤A, and since A>1, κ<1/2, κ²ρ<1, κ⁻²>ρ². Apply precisely k3 §4 / k4 §4 singleton side proof with g=π in reversed W: dominant first axes must match via simultaneous mismatch inequality; later orders match by tail hierarchy; other sign starting before/after both forces paired middle axes; starting between implies g_S2≤κ²ρ g_S2 contradiction. At most three axes, impossible m≥12. Thus full m≥12 exclusion for remaining exact-three-level BELOW k=2.

Companion `dec31-rt-below-k2-axis-twelve-plus-elimination-replay.js`: actual V8 EXIT0 6632 exact rational checks, including all 1650 interval/type checks. Integer square-root lower bounds are computed with exact BigInt bisection; independent rerun lightweight. No remote edits, no compiler.
