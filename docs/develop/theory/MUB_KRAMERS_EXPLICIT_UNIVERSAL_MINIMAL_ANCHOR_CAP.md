# Explicit universal upper bound on the minimal-anchor quaternionic quartet shape stratum

This quantitatively strengthens the compact universal boundedness theorem and the uniform fixed-product asymptotic family theorem. An actual all-independent quaternionic MU quartet in H³ with one minimal intrinsic anchor c0=2^(1/3) must have every other normalized deviation r_i=(C_i−c0)/(√3 c0) strictly below 10^10. In particular every actual independent minimal-shape triple with one deviation t≥10^10 and another r>0, rt<1, has no all-independent quaternionic fourth. The threshold is deliberately conservative, not asserted sharp. Unlike the compactness proof this gives an explicit uniform value, including p→0 or1, using actual carried Fourier constraints. It does not assert arbitrary dependent quaternionic or arbitrary complex fourth exclusion.

## 1. Actual shape data give a large remaining mass gap

Assume an actual all-independent quartet with minimal anchor A, nonminimal deviations r,t,s, t≥10^10. The actual middle Gram condition gives rt+rs+ts+2rts<1, so r,s≤1/t≤1/100. At A the actual Bloch-dot values on each pair are k_xy−d(x,y),k_xy,k_xy+d(x,y), k_xy²=xy, d(x,y)>0 satisfying
 d^4+2A(x,y)d²=3(1−xy)², A(x,y)=3+2√3(x+y)+3xy.
Since A(x,t)≥2√3 t, d(x,t)^2≤√3/(4t)<1/t. Fix ε=1/200000. Then the actual first-component squared magnitude arrays for faces A C B, A C D, using C large as the common Fourier reference, have means x,y and satisfy |x_i−x|≤d(r,t)/2≤ε and |y_i−y|≤d(s,t)/2≤ε. The same holds for complementary means 1−x,1−y. Here x_i,y_i are actual component squared magnitudes in [0,1].

For the third relative pair B,D, A(r,s)<31/10 because r,s≤1/100 and √3<7/4; rs≤1/10000. The monotone positive quartic evaluated at 13/20 is strictly negative by
 (13/20)^4+2(31/10)(13/20)^2−3(9999/10000)^2<0.
Hence d(r,s)>13/20. The actual relative B-D first-component squared masses have pairwise gaps at least d(r,s)/2>13/40 and range d(r,s)>13/20. Every assertion uses the actual minimal-anchor signed profile formulas; neither sorting signs nor relative row permutations matter.

## 2. Uniform positive lower support without assuming it

In the literal Fourier gauge, write B,D as diagonal unit quaternion rows α_i+β_i J,γ_i+δ_i J times F, with |α_i|²=x_i, |β_i|²=1−x_i, |γ_i|²=y_i, |δ_i|²=1−y_i. The relative first component is f_i=conj(α_i)γ_i+β_i conj(δ_i). Its squared modulus equals the baseline B(x_i,y_i)=x_i y_i+(1−x_i)(1−y_i) plus a real interference term of absolute value at most 2√(x_i(1−x_i)y_i(1−y_i)). The baseline difference for any two i,j is at most |x_i−x_j|+|y_i−y_j|≤4ε: each partial slope has absolute value at most one on the unit square.

If any one of x,1−x,y,1−y were ≤1/10, the corresponding actual squared magnitude at every i would be ≤1/10+ε<(8/25)^2. Since the other pair of complementary squared magnitudes has product ≤1/4, and the complement of this small component is at most one, each interference magnitude would be <8/25. The range of the actual |f_i|² would then be <4ε+16/25<13/20, contradiction. Thus all four means exceed 1/10. In particular every actual complex component is nonzero, and its mean square is bounded uniformly away from zero.

## 3. Quantitative stability of the exact cubic phase classification

Consider any of the four actual complex component rows a_i, with squared magnitudes within ε of its mean m>1/10 and actual separate cyclic autocorrelation zero. Normalize u_i=a_i/|a_i|, L_i=conj(u_i)u_(i+1). Then |L_i|=1, Π L_i=1, and Σ_i |a_i||a_(i+1)| L_i=0 (conjugate of the actual directed closure, if needed). Each coefficient |a_i||a_(i+1)| lies in [m−ε,m+ε] because both squared magnitudes lie in this positive interval. Therefore for S=Σ L_i,
                  |S|≤3ε/m<30ε=δ.
Since the product of the L_i is one and they are units, their pair-product sum is conj(S). Thus their monic cubic is Z³−S Z²+conj(S)Z−1. At each actual L_i,
                  |L_i³−1|≤2|S|≤2δ.
Let ω be a primitive unit cubic root. Write |L_i³−1|=Π_{j=0}^2 |L_i−ω^j|. At least one distance is ≤(2δ)^(1/3)<1/2, since 2δ<1/8. The other two cyclic roots are each at distance √3>3/2 from the nearest root, hence each distance from L_i is >1. Dividing the product gives a nearest cubic root ζ_i with
                  |L_i−ζ_i|≤2δ.
Now define the ideal phase pattern χ_0=1,χ_1=ζ_0,χ_2=ζ_0ζ_1, all in μ3. Since u_1=u_0 L_0, u_2=u_0 L_0 L_1 and all factors unit, |u_i−u_0 χ_i|≤4δ. Define the ideal constant-modulus row a'_i=√m u_0 χ_i. Its squared modulus is exactly m; and
 |a_i−a'_i|≤||a_i|−√m|+√m|u_i−u_0χ_i|
           ≤ ε/√m+4δ <4ε+120ε<125ε.
Here √m>1/4 follows from m>1/10. This uniform construction is made separately for each actual complex row. It does not require the ideal row itself to be separately flat.

## 4. Literal relative-row contradiction with controlled perturbation

Use the four ideal rows α',β',γ',δ' and f'_i=conj(α'_i)γ'_i+β'_i conj(δ'_i). Both actual f_i and ideal f'_i have modulus≤1: for the actual rows this follows from unit quaternions or two-term Cauchy, and for the ideal rows from √(x y)+√((1−x)(1−y))≤1. Each factor modulus≤1, so each product difference is <250ε, and |f_i−f'_i|<500ε. Consequently ||f_i|²−|f'_i|²|<1000ε. The actual mass gaps are >13/40, while 2000ε<13/40, so the ideal row has three distinct squared moduli.

The ideal row has exact form f'_i=A ξ_i+B ψ_i with ξ_i,ψ_i∈μ3 and complex A,B satisfying |A|=√(xy)>1/10, |B|=√((1−x)(1−y))>1/10. Distinct ideal masses force the three ratios ψ_i/ξ_i to be distinct; absorb their common unit and write the ratios as ω^{k i}, k∈{1,2}. Quadratic interpolation writes ξ_i=ω^{c i²+d i} times an absorbed constant, c,d∈F3. The exact preceding two-term cubic phase obstruction gives not just nonvanishing but a uniform magnitude bound for its cyclic autocorrelation: in the c=0 case its magnitude is |3(|A|²+|B|²ω^k)|≥3|B|² |Im(ω^k)|>1/50, since √3/2>2/3. In the c≠0 case precisely one cross coefficient survives and its magnitude is 3|A B|>3/100>1/50. Unit prefactors do not affect the bounds.

Yet actual quaternionic MU gives Σ_i conj(f_i)f_(i+1)=0. Each ideal minus actual adjacent product has absolute value <1000ε, because each of the two factors has modulus≤1 and each factor error<500ε. Hence the magnitude of the ideal cyclic autocorrelation is <3000ε=3/200<1/50, contradiction.

Thus t≥10^10 is impossible in every actual all-independent minimal-anchor quaternionic quartet. This is an explicit universal upper bound, independent of the products p=rt and q=ts and of all phase/orientation choices. Every underlying minimal-anchor triple with positive r,t and rt<1 actually exists by the preceding exact triple realization theorem. The native finite phase obstruction verifies the exact phase algebra; the quantitative stability estimates above are separately written and replayed exactly.
