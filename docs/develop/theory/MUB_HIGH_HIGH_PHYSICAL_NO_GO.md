# Complete high-high incident constant-axial exclusion: constant link graph is a matching

## Precise scope

In a hypothetical actual complex mutually unbiased quartet in dimension six with a common projective skew antiunitary of square −I, no two constant-axial physical quaternionic packet links can share an endpoint. Thus the graph of such links is a matching: at most TWO disjoint links, and no adjacent pair. This improves the preceding at-most-two result and is the complete classification of possible graph shape at that bound. It does not rule out the surviving single or disjoint pair of constant links, or the unrestricted dimension-six MUB conjecture.

Use the previously proved actual independent-triple/Fourier and balanced-D0 exclusions, the constant-axial reciprocal side law, the full same-projective-sign physical gate no-go, the equal-side distinct-sign exclusion, and the unequal-rotor homogeneous quartics, explicit resultant and removed singular sum branch. Thus any two incident constants have distinct physical sign columns and distinct interior squared values x,y. Previous no-two-low and full mixed low/high physical gate exclusion rule out those pairs. Only high-high x,y>1/3 remains. By exchanging targets choose x<y, without restricting either sign of the primitive root or the actual relative chirp pattern.

## 1. Rational parameter domains; unswapped region already excluded

Write z=√xy>1/3, q=x+y; the actual signed necessary resultant F_eps=0 gives
 d²=9z²−9eps z+3>0,
 q=[2−eps*9z(z−eps)^2]/d²,
 1+z²−q=(1−3z²)^2/d².
Here eps=+1 equal chirps and −1 opposite. At z=1/√3 the last expression vanishes, i.e. (1−x)(1−y)=0, contradicting interior. If z<1/√3, the previous UNSWAPPED rationalization applies: plus z>1/3 gives exactly the same rational parameter interval (−1/2,−1/8), minus z∈(0,1/√3) gives (−7/8,−7/10). That previous physical H00 no-go used only those intervals and the actual rotor coefficient formulas, so excludes this high-high region as well.

It remains z>1/√3. Use s=3eps z−1, d=√(s²−s+1), m=(d−1)/s=(s−1)/(d+1). Then s=(1+2m)/(1−m²), d=(1+m+m²)/(1−m²), z=eps(2+2m−m²)/(3(1−m²)). No division by zero: plus s>0, minus s<−1, and bounds below imply m≠±1.

Plus branch: q−2z=(2−3z)(3z−1)^2/d²>0 because x≠y. Hence z<2/3. Therefore √3−1<s<1, in particular 2/3<s<1. Since d=√(s²−s+1)>3/4, m=(s−1)/(d+1) is negative and >−4/21>−1/5. Physical m lies strictly inside I_plus^hi=[−1/5,0].
Minus branch: q−2z=(−9z³+3z+2)/d²>0. The numerator at z=4/5 is negative and for z≥4/5 it strictly decreases, either by derivative −27z²+3 or directly factoring the difference. Hence z<4/5. Put h=−s=1+3z; 8/3<h<17/5. Positive square comparisons d<1+9h/10 (difference of squares h(80−19h)/100>0), d>1+17h/20 (difference of squares h(111h−280)/400>0) give −9/10<m<−17/20. Use closed I_minus^hi=[−9/10,−17/20].

Now a=A²,b=B² for actual unequal rotor coefficients obey a+b=1+z, a−b=√(1−q+z²)=(3z²−1)/d>0. This is the opposite sign from the previous low/mixed parameterization; therefore SWAP its two rational formulas, not the actual physical rotor labels. Exact expressions:
 plus:
 a=(2m³−3m−2)/[2(m−1)(m²+m+1)],
 b=(2m³+3m+4)/[6(m+1)(m²+m+1)];
 minus:
 a=(m+2)(2m+1)²/[6(m+1)(m²+m+1)],
 b=3m/[2(m−1)(m²+m+1)].
The actual rotors satisfy 0<b<a<1, and all denominators nonzero. This covers the missing square-root branch in full; z=1/√3 boundary already excluded.

## 2. Swapped exact homogeneous mass quartics and H00 factors

Use exactly the actual F,G,H and transformed homogeneous coefficient construction of the preceding directed-cycle proof: two minority chirp branches e=±√3, raw0=(-Dv,-Cu,Bu,Av), adjugate T,Np,Nq with T≠0 by removed sum branch, N positive, physical g=N raw0+2T rr and actual nB,nC scaled target orientations. Double adjugate quantities, scale v→w/r with r=ABe for plus and CDe for minus, multiply each polynomial by r^degree. Both r nonzero on unequal rotors. Coefficients are polynomials in a,b. Substitute the now SWAPPED a,b formulas and clear parameter denominators Dm=6(m²−1)(m²+m+1) to the maximum a,b coefficient degree separately for each polynomial. Retain full homogeneous degrees4,4,6 even when specialized leading coefficients change. The replay computes these from actual quaternion rows and Hamilton gate, not from approximations.

Use unchanged ca,cb,q2,q4,q4p,sext,dec and Ggate polynomials from the previous exact directed-cycle proof, repeated for clarity:
 ca=2m³+3m+4, cb=2m³−3m−2,
 q2=2m²+2m−1, q4=2m⁴+4m³−6m²−8m−1, q4p=2m⁴+4m+3,
 sext=8m⁶+8m⁵+8m⁴+4m³−17m²−26m−12,
 dec=8m^10+8m^9+68m^8+176m^7+254m^6+278m^5+119m^4−172m³−292m²−168m−36,
 Ggate=24m^12−320m^10−592m^9−468m^8−408m^7+156m^6+1368m^5+1398m^4+180m³−414m²−184m−11.

For the swapped parameterized homogeneous quartics f,g, the exact polynomial contents as polynomials in w are:
 plus Cf=4374(m−1)^5(m+1)^3 ca q4, Cg=cb Cf;
 minus Cf=4374(m−1)^3(m+1)^5 cb q4, Cg=2(m−1) Cf.
Their primitive quartics share exact linear homogeneous factor
 plus L=(2m³+4m²+4m+2)w−cb u,
 minus L=(2m³−2)w−ca u.
After exact polynomial division by these L, the full homogeneous cubic quotient resultants are
 plus:
 18874368 m²(m+1)^9(m+2)²(2m+1)^3(m²−2m−2)^4
  (m²+m+1)^12 q2^4 cb² ca² q4p q4² sext dec;
 minus:
 2359296 m²(m−1)^6(m+2)²(2m+1)^3(m²−2m−2)^4
  (m²+m+1)^12 q2^4 cb² ca^5 q4p q4² sext dec.
These full fixed-degree resultants also exclude common projective roots if a specialized leading coefficient drops; actual checked factorization/divisibility by exact rational polynomial arithmetic.

Every factor is nonzero on actual physical parameter values. Immediate factors m,m±1,m+2,2m+1,m²+m+1 nonzero by interval. The factor m²−2m−2 nonzero from z>0, q4 from exact 1−3z²=q4/[3(m−1)^2(m+1)^2]≠0. For cb,q2,q4p,sext,dec exact closed-interval Sturm counts are zero on both I_plus^hi and I_minus^hi. ca has no root in I_plus^hi, but may have one in I_minus^hi; physically it cannot vanish there because the exact swapped formula gives a−1=−ca/[6(m+1)(m²+m+1)], and actual a<1. In plus ca is likewise the numerator of strictly positive b. The replay explicitly checks these two rational identities. Therefore both actual quartics nonzero contents and quotient resultants, and every common projective root lies on L=0. Its coefficient of w is 2(m+1)(m²+m+1) for plus and 2(m−1)(m²+m+1) for minus, strictly nonzero; u=0 excluded.

The swapped exact sextic H00 polynomial content is
 plus Ch=8503056(m−1)^8(m+1)^5 ca²;
 minus Ch=8503056(m−1)^5(m+1)^8 cb².
Evaluate primitive homogeneous sextic at the L direction (u,w)=(L_w,−L_u):
 plus: −165888(m+1)^6(2m+1)^8(m²+m+1)^7 cb^5 Ggate(m);
 minus: +165888(m−1)^6(2m+1)^8(m²+m+1)^7 ca^5 Ggate(m).
Thus the exact physical H00 condition forces Ggate=0. The actual exact Sturm count is ZERO on closed minus high-high interval I_minus^hi, so minus impossible. It is ONE on closed plus high-high interval I_plus^hi, with all other factors nonzero. The unique root m is isolated strictly inside by an exact rational interval of width ≤10^-60. Approximate m≈−0.07143756 is for orientation only. No approximate root is used.

## 3. Exact literal second physical gate excludes the sole residual

For plus, compute z=(2+2m−m²)/(3(1−m²)), q as above. Then x,y sorted roots (q∓√(q²−4z²))/2 uniquely determined. Actual high-high distinct interior values independently checked by directed interval enclosure. The sole possible angular w is cb/[2(m+1)(m²+m+1)] from L=0. Restore actual u>0,v using ratio v/u=w/(ABe), unit normalization, common representative sign change if needed; both e=±√3 retained. T,Np,Nq computed from actual normalized minority components; choose c>0 half-angle gauge, P=c Np/T,Q=c Nq/T,c=√(T²/N), both d=±√(1−c²) retained. Construct individual actual raw h_i and Fourier g_01 exactly as in the preceding mixed-side second-gate certificate. Actual target axes nB0,nC1 retain the positive physical scaled axial/transverse orientations and equal chirp signs. Every actual physical pair therefore forces the same literal raw B0-C1 rotated Hamilton dot to vanish.

The exact independent-testable outward interval certificate, using fixed scale10^45 integer bounds and exact rational root isolation, gives for all four sign branches strict POSITIVE raw B0-C1 gate bands:
 e positive, d positive: (4,5);
 e positive, d negative: (5,6);
 e negative, d positive: (5,6);
 e negative, d negative: (4,5).
Every division and square root domain is checked. The exact directed interval computations prove the strict bands, rather than any floating residual. This excludes the final actual high-high plus branch; all chirps and normalized minority projective chart directions have been accounted for.

Thus no high-high incident constant pair can occur. Together with same-sign physical exclusion and distinct-sign low-low and mixed-side complete exclusions, no two constant-axial links can meet in any actual common-Kramers quartet. The constant-link graph is a matching; at most two disjoint links remain. This is the strongest shape restriction here, but arbitrary nonconstant links and unrestricted MUB6 remain open.

## Exact replay
Two standalone exact Python scripts: dec30-mub-high-high-swapped-factor-replay.py (both actual transformed mass/physical-H contents, linear factor, quotient resultants, homogeneous gate evaluations and Sturm/physical-boundary controls), and dec30-mub-high-high-physical-no-go-replay.py (unique remaining root isolation plus all four strict second-gate interval bands). Both actually executed via stdin EXIT0. The prior unswapped directed-cycle proof supplies its own independently exact replay. No floating arithmetic or numerical-only claim.
