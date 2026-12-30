# Exact finite inverse from three anchor shapes

For actual all-independent quaternionic MU triples in H³, with the coherent strict profile labeling and positive discriminant orientation of the preceding anchor-moment results, suppose the three shape constants are pairwise distinct. This is now necessary for all four anchors of a hypothetical all-independent quartet by the previous pairwise-distinct theorem. We prove that the three shape constants alone determine at most TWO possible positive face scales, with sign choices then bounded by a minimal-shape exception. Combined with exact oriented moment inverse and global unique reconstruction this gives a finite global inverse from FOUR intrinsic shape constants plus the coherent skew signs, without any relative phase optimization.

## Exact cubic and coefficient matching
At each anchor i, profile mean offset k_i=2m_i−1, centered variance v_i, centered product μ_i, common absolute Vandermonde δ>0. Set h=δ^(2/3)>0, C_i=v_i/h≥2^(1/3), W=sum C_i, U=sum pair C_i C_j, V=product C_i≥2. By the actual common T0 identity and discriminant:
 k_i²=2h C_i/3−q+1, q=2−2T0>0;
 μ_i²=h³(C_i³/2−1)/27.
Here q>0 follows from T0=(1+k_i²)/2−v_i/3<1, since the actual profile is strictly within (0,1). These formulas use only existing exact face identities.

The prior exact shape sum transition, at i with other anchors j,l, says
 v_j+v_l = 3(1−k_i²)²/8+(1−3k_i²)v_i/2+12k_i μ_i−v_i²/2.
Substitute v_i=h C_i, the equation for k_i², and v_j+v_l=h(W−C_i), yielding
 12k_i μ_i=E(C_i),
 E(X)=4h²X²/3−q h X+Wh−3q²/8.
Consequently each C_i is a root of
 F(X)=E(X)²−(16/3)h³((2h X/3)−q+1)(X³/2−1).
Exact expansion cancels degree4. Its coefficients in descending order:
 X³: −8h³/3;
 X²: 8Wh³/3;
 X¹: h(−72Wh q+128h³+27q³)/36;
 X⁰: W²h²−3Wh q²/4−16h³q/3+16h³/3+9q⁴/64.
Since h>0, F is exactly cubic; three distinct C_i imply
 F(X)=−8h³/3 (X³−WX²+UX−V).
Put R=q/h>0. Matching X¹ gives
 h=(72WR−96U)/(128+27R³).
All denominators positive, and h>0 implies R>4U/(3W). Matching constant, dividing by h³>0, gives
 W²/h−3WR²/4−16Rh/3+16/3+9R⁴h/64=8V/3.
On substituting h, the exact rational numerator after removing positive nonzero factors is
 P(R)=(81U²−324VW+648W)R⁴+(432UV−864U−1728W²)R³
 +5184UW R²+(−3072U²−1536VW+3072W)R
 +2048UV−4096U+1024W²=0.
This P is not the zero polynomial since its R² coefficient is positive.

## Two-root bound on actual admissible interval
Rather than use degree4 directly, shift R=z+4U/(3W), z>0. Exact expansion of P has coefficients
 a4=81(U²−4VW+8W);
 a3=(432/W)(U³−3UVW+6UW−4W³);
 a2=(864U/W²)(U³−2UVW+4UW−2W³);
 a1=(768/W³)(U³+2W³)(U²−VW+2W);
 a0=(256/W⁴)(U³+2W³)².
Both a1,a0 strictly positive, since U²=Σ_{i<j} C_i²C_j²+2VW>VW. Let A and B be the bracketed expressions for a3 and a2 respectively. Then B−A=UW(V−2)+2W³>0. In descending coefficient order, after removing zero coefficients, the middle pair cannot have signs +,−. The last two are positive. If the middle pair is negative,positive, then the entire sequence has at most two sign changes; if both positive, at most one; if both negative, at most two; with zeros deleted, no additional changes. Descartes' rule of signs bounds the number of positive real roots counted with multiplicity by the number of sign changes. Thus at most TWO admissible R, each uniquely fixing h and q. No root-existence or physical sufficiency is inferred.

## Consequences for actual oriented moments and quartets
For fixed three shape constants and the three signs of μ_i (including zero), each admissible h fixes δ=h^(3/2)>0, v_i=h C_i, q and T0=1−q/2, μ_i (including signs), and |k_i|. Whenever μ_i≠0, the unsquared equality 12k_i μ_i=E(C_i) uniquely determines signed k_i. If μ_i=0, distinct shapes mean at most one such anchor, and |k_i| leaves at most two signs (one if k_i=0). Thus at most two oriented face moment tables if all three shapes exceed 2^(1/3), or at most four if one is minimal. The exact positive orientation and coherent labeled anchor order are those of the earlier oriented face inverse, not a new arbitrary phase convention. Each candidate can be tested against all original physical identities; this is an upper bound only, and a surviving root is not by itself a realization.

For a hypothetical all-independent quartet with fixed four pairwise-distinct shape constants and fixed coherent skew signs at each anchor (sign μ does not change across its incident face profiles), each of its four faces has this finite table bound. The earlier global fixed-oriented-moment unique reconstruction says that each consistent table of all four faces has at most one actual quaternionic quartet equivalence class. Only the three incident faces around a reference anchor are needed by the existing uniqueness theorem. For nonminimal shapes this gives 2³=8 classes; with a single minimal shape, choose a nonminimal reference anchor, giving 4²·2=32 classes. Fixing anchor identities and coherent labels as in the earlier theorem is understood; quotienting by further relabels cannot increase the upper bound. This is a genuinely finite inverse from four continuous intrinsic scalars and discrete skew signs. It does not establish quartets exist, does not classify possible shape quadruples, and does not claim unrestricted complex MUB6 nonexistence or physical lift.

Companion replay checks the cubic coefficients, literal quartic identity, its shifted coefficients and their difference, exactly by rational symbolic expansion.

## Additional physical admissibility filter

The separately derived universal strict variance inequality gives H_i=1−k_i²−2v_i=h(R−8C_i/3)>0. Hence actual quartic candidates must satisfy R>(8/3) max_i C_i. At the middle-shape anchor the stronger bound H_i/v_i>4/sqrt3 gives R>(8/3+4/sqrt3) C_middle. Also the derivative of E(X)/h² is (8/3)X−R, strictly negative throughout the interval of actual shape constants. Thus the signed products k_i μ_i=E(C_i)/12 strictly decrease in shape order within every actual face. These are further necessary filters, not automatic for all quartic roots.

