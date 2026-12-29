# RT finite reduction of remaining exact two-level positive-zero CP-gap class

Assume actual physical positive-price recovery row, rank-two PSD reciprocal nonzero features, positive zero with pair-only zero atoms, no bidirectional active pair, and exactly two normalized radii sqrt(a), 1/sqrt(a), a>1, in the CP-gap branch with at least three distinct unoriented axes. The already proved uniform absolute heterogeneity theorem for this actual positive-zero class gives an absolute epsilon_* >0 with a-1 >= epsilon_*; the physical 5/3 cutoff addendum excludes a>=5/3. Write epsilon=min(epsilon_*,2/3)>0. This note establishes a universal finite bound on number of actual nonzero labels in the remaining class; it does NOT enumerate or exclude them.

## 1. Physical cap budget controls axis count

Let m be the number of unoriented axes. Choose one actual label for each distinct signed ray, 2m labels; there are precisely m high rays and m reciprocal low rays. For each unordered pair of axes at least two of their four sign-pairs have nonnegative dot, so C=1+w_i·w_j>=1 strictly exceeds t. At least one orientation is floor, the active orientation has M=C²/t, hence B>=1/t-t=(1-t)(1+t)/t>=2 delta. Its source belongs to the selected 2m actual labels, each with physical total weighted B budget <=1 and every integer coefficient at least one. All selected contacts have distinct carrier entries; summing gives m(m-1)·2 delta <=2m, i.e. delta<=1/(m-1). This bound does not depend on copies.

## 2. Very small high-high separation contradicts actual ordered contact

Suppose m>=64 pi/epsilon. Two consecutive among just the m high directions have circular separation gamma<=2 pi/m<=epsilon/32; they need not be consecutive among all rays. As a>=1+epsilon, a<=5/3, delta<=1/(m-1)<epsilon/64 (using pi>2 and epsilon<=2/3), we have
  t a cos gamma >= a-a delta-a gamma²/2 > 1+9 epsilon/10,
  E=2a sin(gamma/2)<=a gamma<=5 epsilon/96<1.
The first follows from gamma²/2<=epsilon/3072 and (5/3)(1/64+1/3072)<1/10. Thus the selected pair has positive dot and normalized gain l_ab=1+a cos gamma >1. For every label x (including zero), |l_ax-l_bx|<=E by Cauchy, with normalized v=w/sqrt(delta).

Any contact containing this strict pair has both labels active in the same positive atom; the actual ordered residual support theorem #1637 and planar atom arity give either three or four distinct signed nonzero rays. Duplicate/floor-midpoint support cannot contain the selected pair of distinct high rays with positive dot except possibly as a duplicate ray and one companion: companions have high-high floor dot -1, and their midpoint duplicate normalized high dot is negative, so this possibility is excluded. Zero does not occur together with two non-antipodal nonzero rays under the assumed pair-only zero law. In the ordered support, consecutive normalized gains lie strictly below 1, and for any ordered i<j<k, l_ik=l_ij+l_jk+(delta/t)l_ij l_jk. Therefore a,b are nonconsecutive. If they are not the two outer positions, there exists some third label beyond both of them and the ordered identity implies |l_ax-l_bx|>=l_ab>1, contradiction E<1. Thus the pair are the outer positions. Taking the first middle x, l_ax<1 and l_xb<1+E. The normalized identity gives l_ab<1+(1+E)/t, hence t a cos gamma<1+E, contradictory to the above lower bound and E<=5 epsilon/96. This handles both three and four rays directly, without geometric cone estimates.

Consequently m<64 pi/epsilon.

## 3. Copies are uniformly bounded as well

If a signed ray has at least two actual copies, the actual duplicate-contact theorem #1619 supplies a same-atom distinct-axis floor pair, plus opposite midpoint duplicate ray with equal dot to both companions. In exact two-level radii, any distinct-axis floor pair must be high-high: product of low-low normalized radii <1 and mixed product 1 can only attain dot -1 at antipodal same axis. The two high companions have angular separation arccos(-1/a). If c=cos(arccos(-1/a)/2)=sqrt((1-1/a)/2), the opposite midpoint duplicate has negative normalized dot -c when low, -a c when high. In either case exact duplicate equal-gain identity t C_dd=C_dh² gives respectively
  delta_low=2c/(1+c),
  delta_high=2c(c+1)/(1+a c²).
For 1<a<5/3, c<1/2, and delta_high/delta_low=(1-2c²)(1+c)/(1-c)>1 since the numerator minus (1-c) equals 2c(1-c-c²)>0. So any duplicate gives delta>=D=2 c_*/(1+c_*), where c_*=sqrt(epsilon/(2(1+epsilon)))>0. For d copies of one signed ray, every unordered copy pair has positive dot and consumes one distinct selected directed active B>=2delta; summing caps of those d labels gives d(d-1)delta<=d, hence d<=1+1/D. Every label lies in a signed class, so all nonzero labels <=2 ceil(64 pi/epsilon) ceil(1+1/D). If no duplicate occurs, the same bound follows directly from the axis bound. This is a finite universal reduction in count, not a finite bound on integer branch sizes or on the positive-zero multiplicity.

## 4. Explicit no-copy subrange

If a>=16/15 then c²>=1/32, hence c>=1/(4 sqrt2). For a duplicate, t<=1-delta_low=(1-c)/(1+c)<1/sqrt2 because 7<5 sqrt2. But physical nonnegative-dot threshold requires t>=1/sqrt2; therefore all signed classes are singleton in [16/15,5/3). This supplementary conclusion does not require the absolute heterogeneity theorem. At a<16/15 the finite multiplicity bound still applies.

The physical cap, actual contact support and actual duplicate-contact law are essential here. The conclusion is scoped to the positive-zero, pair-only reciprocal rank-two CP-gap subclass, not arbitrary PSD Gram matrices or unrestricted RT.
