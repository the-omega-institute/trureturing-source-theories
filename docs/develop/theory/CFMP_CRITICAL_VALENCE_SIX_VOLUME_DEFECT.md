# Critical-valence-six quantitative hyperbolic tetrahedral volume defect

Alexa, Jan 1 2027 SGT. A global volume theorem for geometric compact hyperideal triangulations, not a claim to solve unrestricted minimum-six geometricity or a new public-open-problem KPI.

## Scope, suppliers and priority
Source-theories protected search at a266d340804f20d6069e7af6b5520ec82c94fd75 and subsequent ffc03b03a8f0882be9afbcd82d1cd1371771c977 found the current CFMP local bichromatic, private-owner and mixed guard ordinary-realization theorems and the actual OriginalCosineDeterminantInterface, CFMPPhysicalAngleDifferential, CFMP_GENERAL_STIFFNESS_DETERMINANT_AND_FLAT_RANK (among others) for literal physical angle derivatives. Org PR search found #1886, an anisotropic asymptotic volume theorem on a specific real 16-cell voltage family; this is not a uniform min-six volume bound. Search also found current CFMP_NonlinearMixedTurn and CFMP_GoodSpokeExpansion; neither supplies this volume inequality. The present result is global over geometric compact tetrahedral carriers with the stated target-angle mean bound, independent of owner pattern or length cap. Prior direct searches for the min-six version of Feng–Lin–Wu Theorem 10.1 returned only their min-seven primary result. No absolute priority or public-first conjecture closure asserted.

Primary predecessor: Feng–Lin–Wu, *The sharp valence bound for geometric ideal triangulations*, arXiv:2612.24869v1 (Dec 15 2026), https://arxiv.org/html/2612.24869v1#S10, Theorem 10.1, formulas (10.1)–(10.3), Proposition 10.2. They prove the stronger coefficient 1/300 for minimum valence seven. We retain their stronger bound in that region; our result fills the entire critical min-six cube, with a smaller explicit coefficient. Feng–Lin, *Non-geometric ideal triangulations with all edge valences at least six*, arXiv:2610.25217v3, https://arxiv.org/html/2610.25217v3#S1, Theorem 1.1, settles unrestricted minimum-six geometricity negatively using a 175-cell carrier. This result does NOT imply geometricity of that or any other combinatorial carrier. Local Schläfli and strict volume concavity/continuous extension use the standard hyperideal angle theorem and Luo–Yang, *Volume and rigidity of hyperbolic polyhedral 3-manifolds*, J. Topol. 11 (2018), doi:10.1112/topo.12046, §§4,6 (closed angle polytope; their negative-volume sign convention is converted here).

## 1. Local theorem and angle differentiation
Let beta be six literal dihedral angles of a tetrahedron, each in (0,pi/3]. Define V(beta) as the continuously extended hyperideal tetrahedral volume on the closed angle polytope. For strictly interior beta this is an actual unique compact hyperideal tetrahedron; at a corner sum pi an ideal limit is allowed. Let R(t)=V(t,...,t). For the three pairs of opposite edges write s_i = y_a+y_b and delta_i=y_a-y_b. Put D(y)=sum_{i<j}(s_i-s_j)^2+sum delta_i^2. Then
    V(beta) - (1/6) sum_a R(beta_a) >= (3/32000) D(beta^2)
and hence also with 1/12000 in place of 3/32000. Equality in the weaker bound iff all six angles equal.

Proof first for 0<beta_i<pi/3. Put c_i=cos beta_i, z_i=2 sqrt(c_i), F(z)=-2 V(beta). In these coordinates the FLW §10 mixed Hessian calculation, from Schläfli, angle Gram inversion and the complementary minor identity, works throughout this larger open cube: every beta triple sum is <pi so the tetrahedron and associated Gram matrix are genuine. More explicitly in edge order 01,02,03,12,13,23 write cosines x,y,u,v,p,q and
 W=[[1,-q,-p,-v],[-q,1,-u,-y],[-p,-u,1,-x],[-v,-y,-x,1]],
 Z=W^{-1}, K=(-det W)^(-1/2).
 Then FLW formulas immediately before (10.3) give
    F_{01,02} = K sqrt(xy) P,  P=-Z03/Z00,
    F_{01,23} = -K sqrt(xq).
For adjacent extremal pair x=a=min c, y=b=max c (or swap them by relabelling), cofactor expansion and positive denominator yield
 P=((y+xu)q+(x+yu)p+(1-u^2)v)/(x^2+y^2+u^2+2xyu-1)
 >= (p+q)/(a+b).
Indeed multiplying denominator across each coefficient as in FLW gives (1-u)(1+u-y^2+xy)>=0 or its x,y interchange. All other cosines lie in [a,b], 1/2<a<=b<1.

The determinant -det W is positive and increases in every cosine; d log(-det W)/d c_{ij}=-2 Z_{kl}>0, since normalized inverse is the actual length Gram matrix and off-diagonal entries are negative. This is valid throughout 0<beta<pi/3; at angles 0 it follows by continuity. Therefore increasing y,u,v to 1 in determinant alone and using the above P estimate gives precisely the FLW lower bound
 F_adj >= sqrt(a)(p+q)/((1+a) sqrt((1+a)(1+q)J)),
 J=1+a+2p+(1-a)q.
Here sqrt(ab)/(a+b)>=sqrt(a)/(1+a). The displayed expression increases in p,q (differentiate its square logarithm: 2/(p+q)-2/J>0 and 2/(p+q)-1/(1+q)-(1-a)/J>0); its minimum p=q=a equals
 g(a)=2 a^(3/2)/((1+a)^2 sqrt(1+4a-a^2)).
The derivative sign is that of 3-2a+9a(1-a)+3a^3>0. Consequently F_adj>=g(1/2)>189/1000, and F_adj>=g(31/50)>21/100 whenever a>=31/50. These comparisons are exact by squaring.

For opposite extremal pair x=a,q=b, monotonicity by decreasing remaining cosines to a gives
 |F_opp|^2 <= ab/((1+a)(1+b)(4a^2-(1-a)(1-b))) <= 1/(8a(1+a)) < 1/6.
The second inequality follows on clearing positive denominators from (1-b)(4a^2-(1-a)(1+b))>=0, valid also at a=1/2. Thus F_opp > -409/1000. This extends the original FLW estimate to our larger cube with weaker constants. Uniform 189/1000 is not by itself enough to pay for the opposite term; the next step is essential.

## 2. A sharper exact adjacent bound on most of the endpoint region
If b<=17/20, increase y,u,v in determinant alone to b, then to 17/20. Define
 Delta(a,t,p,q) = -det [[1,-q,-p,-t],[-q,1,-t,-t],[-p,-t,1,-a],[-t,-t,-a,1]].
Monotonicity yields -det W<=Delta(a,17/20,p,q). The following polynomial inequality holds on the entire box (a,p,q) in [1/2,17/20]^3:
    Delta(a,17/20,p,q) <= (4/5) Delta(a,1,p,q).
To certify, substitute each variable 1/2+(7/20)X in the right minus left polynomial. Its multidegree is (2,2,2) and exact Bernstein coefficient indexed I=(i,j,k) is
    B_I = sum_{K<=I} c_K prod_l binom(I_l,K_l)/binom(2,K_l)
where c_K are ordinary monomial coefficients. All 27 are positive, minimum 1887/8000, as replayed from the literal determinant. The identity Delta(a,1,p,q)=(1+a)(1+q)J also follows by the exact expansion. Therefore the previous bound improves by sqrt(5/4), keeping the same P estimate and all monotonicity; F_adj >= sqrt(5/4) g(1/2)>21/100, by squaring. We have shown the following two-region certificate:
 F_adj>=21/100 EXCEPT possibly where a<31/50 AND b>17/20;
 throughout F_adj>=189/1000, F_opp>=-409/1000.
No approximation of pi or volume is used.

## 3. Integrating the exceptional rectangle
For lambda=min z, mu=max z and lambda<=s<=t<=mu write z^{s,t}_i=min(t,max(s,z_i)). By the fundamental theorem of calculus on the finitely many coordinate-order intervals, and symmetry F_i(t1)=(1/6)(d/dt)F(t1), exactly as FLW (10.2),
 2[V(beta)-(1/6)sum R(beta_i)] =
 integral_{lambda<=s<=t<=mu} sum_{z_i>t,z_j<s} F_ij(z^{s,t}) ds dt.
In every included term i,j are extremal of the clamped vector (so a=s^2/4,b=t^2/4). Each unordered distinct pair i,j with z_i>z_j contributes integral over the triangle T_ij={z_j<s<t<z_i}; its area is (z_i-z_j)^2/2. The bad rectangle region is s<A=2 sqrt(31/50), t>B=2 sqrt(17/20). A<B; if the rectangle intersects T_ij its area is exactly XY, X=A-z_j>0,Y=z_i-B>0, with z_i-z_j=X+Y+B-A. Since sqrt(2)>1.414, A<1.575, B>1.843, z_i<2 (all three square checks are rational), we have X<.161,Y<.157,G=B-A>.268. The fraction of T_ij occupied is 2XY/(X+Y+G)^2. For these bounds it is increasing in X,Y because the derivative signs are Y+G-X and X+G-Y respectively, positive. It decreases in G. Its maximum is <2*161*157/586^2<3/20. Empty bad rectangle also satisfies this bound.
Thus on every adjacent-pair triangle, the average Hessian lower bound is
 .21 - (.21-.189)*(3/20)=.20685 >206/1000.
Here the exceptional contribution is controlled separately for each pair, not by an unjustified pointwise adjacent/opposite cancellation.

Let U_a(z),U_o(z) denote sums of squared differences on twelve adjacent and three opposite unordered edge pairs. Direct algebra yields U_a=2U_o+sum_{i<j}(s_i-s_j)^2, so U_a>=2U_o and D=U_a-U_o. Integrating gives the desired correction:
 V(beta)-(1/6)sum R(beta_i)
 >=(1/4)(.206 U_a(z)-.409 U_o(z))
 >=(3/4000)D(z).
For the final inequality subtract (3/1000)(U_a-U_o) inside the parentheses; the remainder .203(U_a-2U_o)>=0.
Moreover |dz_i/d(beta_i^2)|=sin(beta_i)/(2 beta_i sqrt(c_i))>=1/2 because sin(beta)/beta>(1+cos(beta))/2>=sqrt(cos(beta)) for beta>0 (equivalent for the first inequality to tan(beta/2)>beta/2). Therefore U_a(beta^2)<=4 U_a(z) and
 D(beta^2)<=U_a(beta^2)<=4 U_a(z)<=8D(z).
This proves 3/32000 and the stated weaker 1/12000. Since D vanishes exactly when all six coordinates equal, the strict equality assertion for weaker constant follows. For beta with one or more entries pi/3, take homogeneous beta^(epsilon)=(1-epsilon)beta in the open cube. By continuity of volume on the closed hyperideal angle polytope and of the explicit defect, the inequality passes to limit. No derivative at the ideal limit was needed.

## 4. Actual 3-manifold and cone target applications
Let T be any literal finite face-paired geometric compact hyperideal triangulation of a connected compact 3-manifold with geodesic boundary. Each actual owner e has length L_e>0, valence d_e counting actual slot multiplicity, total cone angle tau_e>0, and assume mean theta_e=tau_e/d_e<=pi/3. (Smooth hyperbolic condition tau_e=2pi and d_e>=6 is a special case.) Let alpha_sigma be its actual ordinary angles. The equal-share arrays beta_sigma=P_sigma theta have positive entries, vertex sums<=pi, total owner sums tau_e. Actual alpha_sigma are strictly interior. Volume concavity and Schläfli at alpha give V(beta_sigma)<=V(alpha_sigma)-1/2 sum_a L_{owner(a)} (beta_sigma,a-alpha_sigma,a). If beta on closed boundary, obtain the supporting inequality by approaching beta along its segment from alpha, then taking the continuous limit. Upon summation, every owner linear term cancels exactly since alpha and beta have the same literal edge sums. The actual total tetrahedral volumes equal Vol(M,T). Thus
 Vol(M,T) >= (1/6) sum_e d_e R(theta_e) + (3/32000) sum_sigma D((P_sigma theta)^2).
For the weaker coefficient 1/12000 equality implies every tetrahedron has constant mean angle across all six slots. Shared edges on each paired face propagate this constant through the connected tetrahedral dual graph, so theta_e is common throughout. Conversely, when theta is constant, it must be <pi/3 for a genuine compact hyperideal triangulation: summing all actual vertex inequalities shows 2 sum_e tau_e <4 pi N. For constant theta this reduces to theta<pi/3. Gluing the regular compact truncated tetrahedra at that theta gives the prescribed cone metric. Uniqueness of shared positive ordinary lengths for the fixed cone sums follows from Luo–Yang global convex covolume rigidity (or strict concavity gives equal maximal actual angle volume); hence equality holds. In the smooth case constant theta means constant valence and that valence is at least seven for compact cells. Orientability not needed; the argument is local plus incidence.

In particular the FLW Proposition 10.2 minimality comparison applies to an already geometric min-six compact triangulation: whenever
 (1/6) sum_e d_e(v8-R(theta_e)) - (1/12000) sum_sigma D((P_sigma theta)^2) < v8,
then its tetrahedron count equals minimal complexity, using the standard Vol(M)<=c(M)v8 upper bound from FLW Proposition 9.3. This implication is only for the smooth hyperbolic full-turn case, not arbitrary cone metrics. The bound on maximum volume of an angle structure is also valid on any combinatorial carrier admitting the equal-share array with means<=pi/3, regardless of geometricity, simply by evaluating that array. DO NOT infer the actual hyperbolic manifold volume is at least this maximum when the carrier is nongemetric. Conversely if independent true manifold volume is below this bound, the prescribed carrier cannot be geometric; this is a new sufficient *obstruction test* complementary to the local sufficient ordinary-realization criteria, not a full classification.

Replay: jan01-cfmp-minsix-volume-defect-replay.py, exact symbolic determinant expansion and all 27 Bernstein coefficients (minimum 1887/8000), rational endpoint and area comparisons, opposite-pair algebra, and final constant. Analytic geometry and Schläfli are written proof based on primary references; this is not a native Lean or a numerical volume claim.
