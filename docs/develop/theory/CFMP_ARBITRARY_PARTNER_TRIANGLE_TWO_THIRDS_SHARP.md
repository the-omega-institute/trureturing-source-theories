
# Sharp 2π/3 arbitrary-partner triangle floor, and stronger global guard closure

Companion to CFMP_ARBITRARY_PARTNER_TRIANGLE_SHARP.md (same actual protected OriginalCosineDeterminantInterface and Luo–Yang variational setting; no unrestricted min6 claim). That theorem has exact sharp π/2 threshold x0=(1+√17)/4 and actual 124-tetrahedron branched voltage witness. Here we sharpen the local target and the singleton-guard estimate. No new literal carrier is claimed beyond the previous witness; this is an analytical broadening.

## 1. Exact sharp 2π/3 threshold

Let x common positive cosh on triangle edges, a≥b≥c>1 arbitrary star coshes, with p=a−b,q=b−c,z=c. The previous exact proof gives ordinary triangle cosines A_i/√(A_i²+U), sines √U/√(A_i²+U), with U>0, A_a=x(b+c)−(x−1)a and cyclic, U=U0+L, L=(x−1)(2x−1)(x+1). Flat cells have triangle angle sum π.

Define x1 to be the unique root in (17/10,173/100) of
  F(x)=24x⁴−28x³−50x²+27x+33.
**Theorem.** For every a,b,c>1 the actual generalized sum S of the three h triangle angles is strictly >2π/3 if x≥x1. For every 1<x<x1 sufficiently large a=b with any fixed c>1 give actual ordinary cells with S<2π/3. This is the exact uniform threshold, with strictness at x1.

At x≥x1>x0, the prior sharp π/2 theorem gives S>π/2 and P=U(A_a+A_b+A_c)−A_a A_b A_c>0 in the ordinary chart. If S≥π we are done. Otherwise S∈(π/2,π), and by exact addition
  cos S = −P/√D,
  sin S = √U V/√D,
  V=A_a A_b+A_b A_c+A_c A_a−U,
  D=∏_i(A_i²+U).
Thus V>0. It suffices to prove 4P²−D>0, as then cos S<−1/2.

The following single formal polynomial certificate, with exact integer coefficients, establishes it:
  Z = 4P²−D−L² V.
Substitute x=(17+t)/10 and clear the positive denominator by multiplying by 10^deg_x(Z). The result is a sparse polynomial in t,p,q,z with exactly333 nonzero monomials. EVERY coefficient is nonnegative except the two constant-in-t monomials p q⁵ and q⁶, of coefficients respectively −1628160000 and −542720000. In the original x-polynomial, their full respective coefficients are exactly 6F(x) and 2F(x). The replay constructs Z by formal polynomial arithmetic, checks ALL 333 coefficients (with precisely those two exceptions), and extracts the full exact quartic coefficients. Hence for x≥x1 the exceptional monomial coefficient polynomials are nonnegative as well, and every other monomial has a nonnegative coefficient in the shifted t. Strict positivity follows from the constant-in-t z⁶ coefficient 57820780800>0, since z>1. Thus Z>0, and since L²V≥0, 4P²−D>0 as needed. Finite exact coefficient certification covers all real nonnegative p,q,t and z>1, not a numerical sample.

The existence and uniqueness of x1 are also exact: F(17/10)=-27136/10⁴, F(173/100)=6773384/100⁴, and after shifting t≥0 its coefficients of every positive power are positive (this is also the checked q⁶ block of the polynomial certificate). Thus F strictly increasing on x≥17/10 with unique root in the stated interval. Since x0<13/10, previous theorem applies throughout. In particular x1<173/100<√3<2.

For sharpness let a=b→∞, c fixed, then U∼2(x−1)q²>0; all A_i>0, and the previous U criterion gives actual ordinary cells. The limiting sum is exactly
  S_lim(x)=2 arccos(1/√(2x−1))
          + arccos √(2x²/[(x+1)(2x−1)]).
The first term increases strictly for x>1. The squared cosine in the last term equals 2x²/(2x²+x−1), with derivative of sign x−2; so S_lim strictly increasing on (1,2). For all x≤2 each of these acute angles is <π/3 (first cosine at least1/√3, last squared cosine at least8/9 on (1,2]); thus S_lim<π. The homogeneous q⁶ coefficient of 4P²−D (same as Z since L²V has degree2 in star variables) is 2F(x). At x1 it vanishes, while the previous cubic q³ coefficient 2Q>0 and the limiting denominators are positive, so cos S_lim(x1)<0 with square 1/4 exactly. Since S_lim(x1)<π, it equals2π/3. For every x<x1 the strict increase gives S_lim<2π/3, and by the actual ordinary limit sufficiently large finite a=b give this strict violation. The proof does not assume equal star lengths minimize the total; indeed the sharp witness is two-long/one-fixed.

## 2. Exact monotonicity and maximization of singleton-guard cosine in a short transverse box

Use the actual raw frame (r,a,b,o,c,d)>1 from the preceding source. Write N=ab+cd+r(ac+bd)−(r²−1)o, D1=r²+a²+d²+2rad−1, D2=r²+b²+c²+2rbc−1. For r≥2 and all four transverse coshes in (1,2], o>1 arbitrary, the raw cosine N/√(D1D2) is strictly increasing in EACH transverse coordinate. For derivative in a the sign, after multiplying by the positive denominator, is the sign of
  (b+rc)D1−N(a+rd)
  = (r²−1)[b(1−d²)+rc+adc+oa+ord].
The square bracket is strictly positive: b(1−d²)≥−6, rc+ord>2r≥4, adc+oa>2. All other derivatives follow by the actual endpoint permutations preserving the selected target edge. The raw cosine is strictly decreasing in the opposite o because the denominator is independent of o and its numerator decreases affine with slope −(r²−1)<0. This calculation is on raw positive-cosh data and holds also outside the ordinary chart; it does not rely on differentiating a clamped angle.

Therefore if the four transverse coshes are all ≤C≤2 and r≥2, taking their maximum C and opposite o→1 from above gives the exact robust upper
  raw cos < (2 C²−r+1)/(2 C²+r−1).
Indeed both maximal-transverse denominator factors equal (r+1)(r−1+2C²), while numerator at o=1 equals (r+1)(2C²−r+1). This rational bound is strictly decreasing in r. The opposite limit 1 is an upper bound only; actual positive coshes remain >1.

## 3. Stronger actual global ordinary existence classes

Same actual topology, positive generalized metric existence from strict angle allocation, target 2π, and ordinary uniqueness as the previous guard theorem. In the new three-plus-six class, each high owner occurs on all three triangle edges in THREE DISTINCT actual cells; all three complementary star labels arbitrary and may differ from one another. By §1 each high has cosh<x1<173/100<√3 since otherwise three triangle angle sums strictly exceed2π. Each low requires SIX distinct singleton guards: exactly one low slot e, other five highs. No restriction on remaining cells or on low incidences elsewhere.

Suppose a low z>3. In a flat guard, selected must include low (high-high products (r−1)(o−1)<4). Thus its angle π. In an ordinary guard §2 with C=173/100 and r=z proves raw cosine < (C²−1)/(C²+1)<1/2 because C²<3. Six guards contradict fullturn. Every low≤3, every high<3, no selected opposite pair anywhere by the actual strict product obstruction, even arbitrary low incidence. Therefore unique ordinary fullturn geometry. In the all-high case three actual arbitrary-partner triangles per owner alone suffice, with no singleton guards.

In the four-plus-five class, each high has FOUR distinct arbitrary-partner triangle witnesses, forcing cosh<x0<13/10 by the previous sharp π/2 theorem. Each low requires FIVE singleton guards. If z>3 the ordinary guard cosine by §2 is less than (C²−1)/(C²+1)=69/269<9/32<cos(2π/5), while a flat guard contributes π. Five guards exceed fullturn; same global product cap3 conclusion. Thus the previous four-plus-five same-partner theorem extends to arbitrary complementary labels without changing guard counts.

These are new sufficient classes, no general min6 claim. Minimum valence6 requires any owner with only five distinct singleton guard slots to have another literal incidence or separate valence assumption. The prior actual 124-cell branched carrier with arbitrary complementary star labels satisfies the four-plus-five theorem (its lows have six guards); it explicitly has two high owners with only two same-partner triangle witnesses, making the new assumption strictly useful. No literal example asserted to attain exactly three triangle witnesses (bounded random voltage check found none; not used). This paper proof and exact coefficient replay are not a native compiled analytic theorem.

## 4. Reproducible exact checks

Companion two-thirds-sharp-replay.js is standalone exact BigInt sparse symbolic arithmetic. It verifies the five previous identities, defines P,V,D,Z from actual A_i,U, verifies all333 monomials of shifted Z, exact exceptional quartic coefficient extraction, positivity of strict z⁶ coefficient, exact rational bracket F values, C²<3 and five-guard rational angle comparisons. Hosted ACTUAL PASS: 333 coefficients, two exceptional constants [0,1,5,0] −1628160000 and [0,0,6,0] −542720000, strict coefficient 57820780800; F17 scaled −27136, F173 scaled 6773384. The separate earlier actual carrier replay remains unchanged and supplies the topology witness.
