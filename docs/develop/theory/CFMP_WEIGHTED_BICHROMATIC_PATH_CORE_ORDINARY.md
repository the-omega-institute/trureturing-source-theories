# Bichromatic Hamiltonian-path high witnesses and a literal nine-tetrahedron minimum-six carrier

Source-first against actual protected #1861 CFMP_WEIGHTED_OPPOSITE_CORE_ORDINARY and #1863 CFMP_WEIGHTED_OPEN_CONE_TARGET_MARGIN, using the same OriginalCosineDeterminantInterface blob5313a9497d36d1cd06d045384b201594656a0f55 and actual Luo–Yang positive generalized existence/ordinary uniqueness. In addition to their triangle/star, four-cycle and opposite-pair witnesses, we derive a strict three-edge PATH-angle bound. It extends both weighted fullturn criteria and the explicit positive independent cone-target box. A new actual nine-tet carrier has no qualifying partition by the preceding weighted core (even allowing disjoint local witness packing), but now qualifies. This is a structural sufficient class on actual finite orientable face-paired carriers with unreversed edges and negative-Euler closed vertex links, not unrestricted minimum-six CFMP. No world priority claim.

## 1. Exact local path bound

A path witness P at owner h is a literal Hamiltonian path of three edges in a tetrahedron, all labeled h, and the three complementary edges (also a Hamiltonian path) share ONE high owner g. Require h and g distinct as labels; no assumption on inequality of their lengths. At a maximal high cosh x and partner cosh y one has 1<y≤x. By an actual vertex permutation put h on 01,12,23 and g on 02,03,13. Physical slot order is (01,02,03,23,13,12), hence frame (x,y,y,x,y,x). Let α be angle at each of the opposite h end edges (equal by path reversal), and β angle at middle h edge. Actual raw formulas give
 N=(x+1)(y²+xy−x²+x),
 E=2x²+y²+2x²y−1,
 D=(x+1)(x−1+2y²),
 raw cos α=N/√(ED),
 raw cos β=M/E,
 M=x³+xy²−x²y+2xy+y.
For β, take actual target endpoint order (1,2,0,3), literal frame (x,x,y,y,x,y); both denominator factors equal E. These are actual raw values defined at every positive length, not an ordinary-only chart; angles mean clamped generalized angles.

If N≤0 then α≥π/2 on both end edges, hence total 2α+β≥π. It suffices to treat N>0. We prove
 **M/E<4/5 whenever x≥27/20, 1<y≤x and N>0.**
 Hold x fixed. As functions of y, M=x y²+(-x²+2x+1)y+x³ and E=y²+2x²y+2x²−1. The numerator of the derivative (M/E)' is a quadratic in y, with leading coefficient
 2x³+x²−2x−1=(x−1)(x+1)(2x+1)>0
 and linear coefficient 2(x³−x)>0. Therefore this numerator is strictly increasing for y>0. The ratio can only have one stationary point there, necessarily a minimum; on any closed interval its maximum is at an endpoint.

The condition N≥0 restricts y to [max(1,y0),x], where y0 is the positive root of y²+xy−x²+x=0. At y=x the raw value is x/(2x−1)≤27/34<4/5. At y=1 admissibility demands x≤1+sqrt(2)<5/2. The ratio becomes f(x)=(x³−x²+3x+1)/(4x²) and f'(x)=(x−2)(x+1)²/(4x³). On [27/20,5/2], maximum is at an endpoint; f(27/20)=45503/58320 and f(5/2)=143/200, both <4/5.

For the endpoint y=y0≥1, necessarily x≥1+sqrt(2)>2. At y0 substitution y²=x²−x−xy gives
 3E−4M=−8x³+13x²−3x−3+(14x²−11x−4)y.
 The coefficient of y is positive for x>2. Also y0>3x/5−1/2 because evaluating y²+xy−x²+x at that positive trial value gives −x²/25−x/10+1/4<0 for x>2; the polynomial is strictly increasing on positive y. Consequently
 3E−4M > (2/5)x³−(3/5)x²+x/10−1>0,
 the last expression is strictly increasing positive above its value0 at x=2 (or bound x²(2x−3)/5+x/10>4/5+1/5). Thus M/E<3/4 at this endpoint. All endpoint bounds prove M/E<4/5 for the entire desired interval, so β>π/6 because 4/5<sqrt(3)/2. This is a uniform fixed margin, not an appeal to compactness of an unbounded domain.

At maximal high x, previous actual opposite-pair theorem #1861 gives each end angle >π/4 if x≥sqrt(3), and >π/6 if x≥27/20, since all four transverse coshes≤x. Therefore the SAME-LABEL bichromatic path witness contributes
 2α+β>2π/3 for x≥sqrt(3),
 2α+β>π/2 for x≥27/20.
 If N≤0, both follow instead from end contribution≥π. No missing flat case.

Moreover for x≥C0=1731/1000, the quantitative opposite-pair bound of #1863 gives each end angle>π/4+δ, δ=1/1250. In the N>0 case, β>π/6+δ by cos Lipschitz and 4/5+δ<sqrt(3)/2 (square exact). Hence path contributes >2π/3+δ (indeed >2π/3+3δ when N>0), also when N≤0. This is compatible with the full quantitative target excess bound without worsening any constants.

## 2. Global extension of actual weighted criteria

Use actual topology and strict target allocation as in #1861/#1863. Allow P alongside T (arbitrary-complement triangle/star), C (high-only four-cycle), O (high-only opposite pair). For each high choose one local witness per distinct actual cell or a literal disjoint-slot packing. P eligibility requires complementary single high label actually present. All conditions monotone in high set; local slot-disjointness prevents double count. Give P weight4 in six-guard criterion, weight3 in five-guard criterion. All previous weights unchanged. Require high weighted sum≥12 per owner, and respectively six/five singleton guards at each low. In the six-guard case at max high X≥sqrt(3), with low max ≤2X²−3 or absent, every previous witness has strict floor greater than weight·π/6; the new P has precisely the needed >2π/3. Thus same previous maximum proof gives low max >2X²−3 and the identical coupled guard contradiction; the bound on all lengths follows. In five-guard case use X≥27/20, low max≤5X²−6, new P >π/2=3π/6, then identical guard proof. Actual raw selected-opposite product obstruction and Luo–Yang give ordinary unique metric.

For prescribed independent positive cone targets ≤2π+1/500, replace C0 and low threshold with #1863's C0=1731/1000 and (21X²−31)/10. The new P contributes >4·(π/6+δ/4), matching that theorem exactly. Every remaining high/low contradiction is unchanged and therefore same caps, ordinary realization and uniqueness hold. The actual sufficient theorem does not assume boundedness of other low/high incidence patterns, or equality of target angles. Greatest qualifying high set deletion and guard evaluation remain exact finite algorithms for existence of a partition satisfying this sufficient test, since P eligibility is monotone.

## 3. Literal nine-tetrahedron witness defeating previous weighted core

Use actual rows in physical order:
- cells 0,1,2: [0,1,1,0,1,0] (h0 on 01,12,23; h1 complementary).
- cells 3,4,5: [0,1,2,0,1,0].
- cells 6,7,8: [1,0,2,1,0,1].
Actual face records (t,face,u,face,p) with p the literal vertex permutation:
```
[3,1,6,2,[0,2,1,3]]
[3,2,7,1,[0,2,1,3]]
[4,1,8,2,[0,2,1,3]]
[4,2,6,1,[0,2,1,3]]
[5,1,8,1,[3,1,2,0]]
[5,2,7,2,[3,1,2,0]]
[0,0,4,3,[3,0,1,2]]
[0,3,1,3,[2,1,0,3]]
[1,0,5,3,[3,0,1,2]]
[2,0,3,3,[3,0,1,2]]
[2,3,5,0,[1,2,3,0]]
[3,0,4,0,[0,3,2,1]]
[0,1,0,2,[3,2,0,1]]
[1,1,6,3,[1,3,0,2]]
[1,2,2,1,[2,3,1,0]]
[2,2,6,0,[1,3,0,2]]
[7,0,7,3,[3,0,1,2]]
[8,0,8,3,[3,0,1,2]]
```
All eighteen maps odd, each of thirty-six faces used once, label matching in every face actual. Companion exact DSU on 54 literal edge occurrences finds exactly three owner roots with degrees (24,24,6), exactly six directed endpoint roots (two per owner, every edge ends distinct), all 36 corners in one component, connected dual. Thus one closed orientable vertex link (each edge-end link vertex is circular from actual two face occurrences per corner and no edge reversal), Euler 2·3−2·9=−12. Strict independent full positive target box holds by equal-share angle allocation: at each corner at most one low degree6 and remaining high degrees24; for τ_e≤2π+1/500,
  Σ_corner τ_e/d_e < π·(2+1/1500)(1/6+2/24) < π,
using π>3. All targets positive, owner sums exact. There is no prior geometry assumed.

Only cells0..2 are high-only; there each owner has exactly one opposite-pair witness and no triangle/star or four-cycle. In every low guard cell one high has exactly a three-edge path (not triangle/star), other high exactly two slots; low occurs once. Hence no T for either high anywhere. Low itself has no witness. After its necessary deletion from greatest high set, old C/O disabled outside cells0..2. Each high's exact old six-guard total 3·3=9<12, no valid partition; disjoint-slot packing cannot improve any cell here. With P, each high receives 3·4=12, low exactly six singleton guards. Valid partition {0,1} uniquely in all eight masks, giving ordinary fullturn and independently chosen positive targets to 2π+1/500. This genuinely extends the previous opposite-core criterion, not a relabeling or a new witness already satisfying it. We do not claim all other historical independent sufficient tests fail.

Companion exact hosted V8 replay `experiments/cfmp-weighted-bichromatic-path-core/replay.js` actual PASS tets9 owners3 deg24/24/6 Euler−12, old masks[], new[3], 70251 exact rational local panels (39051 N>0 and 31200 N≤0). It reconstructs all actual incidences from the printed maps rather than treating nominal colors as owners, certifies strict full target box and exact local raw bounds by integer comparisons. The real endpoint proof above is universal, not finite extrapolation.


## 4. Stronger arbitrary high complement path theorem (supersedes the SAME-partner hypothesis for both fullturn criteria)

The fullturn P witness may in fact have THREE ARBITRARY complementary high labels, not necessarily equal. Keep h on a literal Hamiltonian path 01,12,23, cosh x, other slots a,b,c in physical order02,03,13 with 1<a,b,c≤x. The two end angles need not agree. At maximal high x, the actual opposite-pair monotonicity from #1861 bounds BOTH end raw cosines by their value at a=c=x (b retained):
 Amax = x sqrt(b+1)/sqrt((2x−1)(2x²+b−1)).
 This is direct substitution in actual opposite-target frames (x,a,b,x,c,x) and (x,a,x,x,c,b), with all derivatives strictly positive in a,c as before.

If Amax≤1/2, the two end angles each≥π/3. Their sum is strict >2π/3 unless a=c=x and Amax=1/2, since either transverse strictly smaller gives strict raw inequality. In that exceptional case the middle raw cosine is at most
 (2x³+x²+1)/(2x³+3x²−1)<1
 by b≥1; hence middle angle strictly positive. Thus in all these cases path sum>2π/3. In particular it exceeds π/2 as well. No reliance on a positive middle angle at a flat cell outside this exceptional case.

If Amax>1/2, then by squaring exact positive expression,
 b>b0=x−1−(5x−2)/(4x²−2x+1).
 Here b0≤1 iff x≤5/2 (cross multiply gives 2x²(2x−5)≤0). For x≥5/2, b0≥x−3/2 since 4x²−12x+5=(2x−1)(2x−5)≥0.

The actual middle target frame (1,2,0,3) is (x,x,c,b,x,a), giving
 M=x³+xac+x(a+c)−(x²−1)b,
 E(v)=v²+2x²v+2x²−1,
 raw middle cosine = M/sqrt(E(a)E(c)).
 Holding b,c fixed, differentiate in a. Its sign (after removing positive denominator) is the sign of
 (x²−1)[(xc+b)a+xc−x(x²−1)+x²b].
 This is strictly increasing in a. Thus middle raw cosine can have at most one stationary point in a, necessarily a minimum. By symmetry same holds for c. Therefore maximum over [1,x]² attained at one of the four corners a,c∈{1,x}. The ratio is strictly decreasing in b, since numerator coefficient −(x²−1)<0 and denominator independent b. These properties hold even across the clamped flat charts, because all raw denominator factors positive.

We show all these corner values <5/6 on Amax>1/2 for x≥27/20.
- When x∈[27/20,5/2], upper bound by b=1. Corner (1,1) is previous f(x)<4/5. Corner (x,x) is (2x³+x²+1)/(2x³+3x²−1), strictly <5/6 because −2x³+9x²−11>0 (derivative 6x(3−x)>0 throughout this interval; positive at27/20). The mixed corner value (x²+1)/(2x sqrt(2x−1)) is strictly <5/6 by squaring: H(x)=−9x⁴+50x³−43x²−9>0. Here H'(x)=x(−36x²+150x−86), whose bracket is concave and positive at both endpoints, hence positive throughout, and H(27/20)>0 by exact rational check.
- When x≥5/2, upper bound by b=x−3/2. Corner (1,1) is bounded by 3/8+1/x−3/(8x²)<31/40<5/6. Corner (x,x) is bounded by (x³+(7/2)x²+x−3/2)/(2x³+3x²−1)<5/6, equivalently 4x³−6x²−6x+4=2(x+1)(2x−1)(x−2)>0. Mixed corner is bounded by (7x−3)/(4x sqrt(2x−1)), which strictly decreases here (derivative sign −7x²+9x−3<0), and equals29/40 at5/2.

Hence with Amax>1/2 middle angle >π/6 since 5/6<sqrt(3)/2. Both end angles separately >π/4 for x≥sqrt(3), by original high-only opposite proof; together path sum>2π/3. For x≥27/20 original two end angles >π/6, so path sum>π/2. This completes both fullturn path bounds with arbitrary complementary high labels, without repeating the same-partner derivation and without assuming ordinary tetrahedra.

In §2 the fullturn P eligibility can therefore be enlarged to any designated three literal h path slots with all other slots high. The remaining maximum proof, disjoint-slot packing, greatest-core criterion and actual witness are unchanged. Section 5 below also removes the same-partner restriction for the stronger independent target region to 2π+1/500. The nine-cell witness qualifies every variant.

Updated exact replay records literal arbitrary-complement P eligibility by enumerating all20 triples/actual path degree signature (1,1,2,2), verifies the old/new masks as before, and adds 60000 independently generated exact rational arbitrary-complement panels, including 52480 corner checks on Amax>1/2. It checks both low-end polynomial comparisons and derivative concavity endpoint signs, along with previous actual topology and 70251 same-partner panels. Hosted actual PASS all. No claim of exhaustive numerical proof, the above symbolic inequalities are universal.


## 5. Uniform quantitative arbitrary-complement path (strongest combined theorem)

The arbitrary complementary high labels of §4 also qualify in the positive independent target box of #1863, with precisely the same constants. We prove the uniform path angle floor >2π/3+δ for x≥C0=1731/1000, δ=1/1250. Thus the extra same-partner assumption in §1 is unnecessary for ALL global criteria.

Write a,b,c and the two end angles as in §4. If BOTH end raw cosines are ≤499/1000, each end angle>π/3+δ by cosine Lipschitz since 499/1000<1/2−δ. Combined path contribution already >2π/3+δ (middle nonnegative), including any generalized flat cell.

Otherwise at least one end raw cosine>499/1000. Its opposite-pair frame has transverses a,b,c,x. For ANY t∈{a,b,c}, monotonicity of the raw end angles in all four transverse coshes (#1861) bounds this raw by the maximizer retaining just t and raising other transverse entries to x:
 A(t)=x sqrt(t+1)/sqrt((2x−1)(2x²+t−1)).
 Indeed the actual opposite endpoint/vertex swaps permute all four transverse slots transitively, and the resulting literal maximizer is symmetric one-transverse reduction as in §4. Therefore A(t)>499/1000 for each t=a,b,c. No independent assumptions on actual transverse order have been made.

If x≥4, then
 A(x/2)^2 = x²(x/2+1)/[(2x−1)(2x²+x/2−1)] ≤3/14 < (499/1000)^2
 because x/2+1≤3x/4, 2x−1≥7x/4, and 2x²+x/2−1≥2x². The function A(t) is strictly increasing (direct derivative of its square). Hence a,b,c>x/2. By the already-proved middle raw endpoint property §4 (in each a,c separately) and monotonic decrease in b, maximum on [x/2,x]^3 attained at b=x/2 and a,c∈{x/2,x}. All four values are <3/4. For a=c=x/2, the raw numerator is (3/4)x³+x²+x/2, denominator E(x/2)=x³+(9/4)x²−1; hence 3E−4M=11x²/4−2x−3>0. For a=c=x, numerator (3/2)x³+2x²+x/2, denominator 2x³+3x²−1; difference 3E−4M=(x−3)(x+1)>0. At mixed corner a=x/2,c=x, numerator x(x+1)(x+1/2), denominator sqrt(E(x/2)E(x)); cancel (x+1) in square comparison. Since E(x)=(x+1)^2(2x−1), the exact margin polynomial is
 9(2x−1)(x³+9x²/4−1)−16x²(x+1/2)^2
 =2x⁴+31x³/2−97x²/4−18x+9>0
 for x≥4 (already 31x³/2−97x²/4−18x>0 there). Thus uniform middle raw<3/4 on this large-x subcase.

If C0≤x≤4, use A(b)>499/1000. Put b0 as §4, the unique real solution A(b0)^2=1/4 when b0≥1; if b0<1, previous endpoint bound at b≥1 applies directly. Always b0<x since A(x)>1/2 for finite x. On [1,x] the exact derivative of the squared maximizer obeys
 (A(t)^2)' = 2x²(x²−1)/[(2x−1)(2x²+t−1)^2]
 ≥ 2x²(x−1)/[(x+1)(2x−1)^3]
 > (x−1)/(4x(x+1)) ≥1/30.
 Last comparison follows from 30(x−1)−4x(x+1)>0 on [17/10,4] by concavity and strictly positive endpoints. Therefore if 1≤b<b0, the mean-value theorem gives b0−b < 30·(1/4−(499/1000)^2)=2997/100000<3/100. If b≥b0 no relaxation. Section4 showed the middle raw value is <5/6 at b*=max(1,b0), for every a,c∈[1,x], by its four endpoint checks. A reduction b from b* by <3/100 increases the middle raw by
 (x²−1)(b*−b)/sqrt(E(a)E(c)) <3/400
 since E(a),E(c)≥4x² (each monotonic a,c≥1). Thus in bounded-x case middle raw<5/6+3/400. Both large-x and bounded-x estimates imply middle angle>π/6+δ since 5/6+3/400+δ<sqrt(3)/2 (square positive rationals). This also applies after raw clamping.

The #1863 uniform opposite-pair end floors at x≥C0 are >π/4+δ each, independently of complementary labels. Thus in the remaining subcase path sum>2π/3+3δ, stronger than required. In all cases path contributes >2π/3+δ. Consequently P with ARBITRARY high complements has exactly same weight4 for the full independent target box and both prior fullturn guard classes, greatest-core monotonicity unchanged, no additional same-partner restriction. All other witnessed high/low and global comparisons of #1863 unchanged. The nine-cell witness of §3 remains a genuinely new carrier, but the new sufficient class is substantially broader than bichromatic paths.

Final exact replay adds 60000 rational quantitative arbitrary-complement panels, 17318 satisfying the necessary A(a),A(b),A(c)>.499 test; checks the corresponding middle bounds with exact BigInt comparisons, the half-threshold, concavity endpoints and quantitative cosine margin. Full hosted actual PASS: literal topology9/3/χ−12/24,24,6 old masks[] new[3], 70251 same-partner panels (39051 positive numerator), 60000 arbitrary fullturn panels with 52480 corner controls, and 60000 quantitative panels (17318 active controls). The real proof above is symbolic, not inferred from finite replay. Independent symbolic audit and exact replay passed.
