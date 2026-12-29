# RT uniform projective-axis bound for every fixed number of normalized radius levels

Actual ordinary CP-rank-gap finite positive-price reciprocal PSD rank-two no-lock recovery row with positive-price zero and actual all-zero pair-only condition. Arbitrary finite branch sizes/prices/multiplicities. Suppose the number of distinct normalized nonzero SQUARED radii is at most L, with L a positive integer. Then the number of distinct projective axes is uniformly bounded as a function of L, independent of all continuous values of those levels. In particular any unbounded-axis sequence of such actual rows must have an unbounded number of distinct normalized radial levels. This strengthens exact three-level axis finite reduction but does not bound copies of each ray or all-zero multiplicity.

Use actual m>=7 axis closure, general min-price cap delta<=1/(2m+1), t>=14/15, universal radius bound R<sqrt20, and high-axis sparsity H(1/500) for axes with high squared radius >=501/500. If delta>10^−6, already m<500,000. Hence assume 0<delta<=10^−6. All normalized squared radii are in [1/20,20]. For the remaining axes choose one high ray of squared radius A∈[1,501/500]; there are at most L possible A values, without any minimum separation between them.

## 1. Exact outer atom for two close same-radius endpoints

Fix two distinct selected high rays of the SAME squared radius A and angular gap gamma with 0<s=sin(gamma/2)<=s0=10^−6. c=cos(gamma/2)>999/1000,z=cos gamma=1−2s²>99/100. Endpoint normalized gain ell_AB=1+A z>199/100 is positive. Actual CP-gap support/ordering as before gives three or four nonzero distinct rays; duplicate/zero atoms cannot contain this distinct-axis positive pair, and consecutive gains <=1. For any third label, absolute gain difference <=R·2sqrt(A)s<10s<1, so nonouter pair impossible by actual triangle. If three-ray atom, third lies in opposite cone; endpoint radius>=1 and third radius>=1/sqrt20>2/9, so sum of middle gains <=2−(1+z)(2/9)<8/5 and ordered total <8/5+(2*10^−6)(16/25)<199/100, contradiction. Same opposite-cone exclusion applies to either individual middle in four support. Thus actual four-ray ordered support with endpoints outer. All strict middle W ordering needed for literal triangle follows from actual weak price ordering and positive gains, allowing a possible middle-middle floor.

Place normalized endpoints (p,−U),(p,U) with p=sqrt(A)c, U=sqrt(A)s. Middle X=(x,v),Y=(y,−w), squared radii B,C∈[1/20,20]. Exact endpoint-middle ordered identity yields
 delta A x²+2p x+K_B=0,    K_B=1−t A z−delta A s² B,
and analogous y with C. On the ENTIRE real interval [−s0,s0], p>999/1000, |K_B|<3/1000: use |1−tA|<=A−1+delta A, 2t A s²<=2A s² and delta A s² B<=20delta A s². Hence discriminant p²−delta A K_B>998/1000>0. The unique actual bounded horizontal root is
 x_B(s)=(-p+sqrt(p²−delta A K_B))/(delta A)=−K_B/[p+sqrt(p²−delta A K_B)].
The other root has magnitude >(999/1000)/(delta A)>9/2 and is physically impossible. The displayed root is even real analytic on an open neighborhood of the closed interval and |x_B|<1/500; similarly x_C. Positive vertical height functions
 v_B(s)=sqrt(B−x_B(s)²),  v_C(s)=sqrt(C−x_C(s)²)
are also even real analytic there, since B,C>=1/20 and |x|<1/500 imply height>1/5. They are <9/2. Subtracting horizontal identities gives
 |x_B−x_C| <= delta A s² |B−C|/[2p+delta A(x_B+x_C)] < s/1000
for s>0. Actual positive balance and opposite-cone exclusion put the middles on opposite sides vertically. The actual triangle order ell_AY−ell_AX>=0, together with |x_B−x_C|<s/1000 and both absolute heights>1/5, implies positive vertical sign for X and negative for Y after orienting endpoints as above (if opposite arrangement, difference negative). Thus the actual middle vectors are precisely (x_B,+v_B),(x_C,−v_C), not arbitrary other square-root branches.

## 2. A fixed middle-level pair has at most 128 close endpoint angles

Fix real parameters delta,A,B,C in the above ranges, delta>0. Define exact ordered residual as analytic function of s on the whole symmetric interval:
 F(s)=t[1+delta(p x_C+U v_C)]
      −[1+delta(p x_B−U v_B)] [1+delta(x_B x_C−v_B v_C)].
For actual outer atom this vanishes by literal ordered triangle t C_AY=C_AX C_XY. All p,x_B,x_C,v_B,v_C are even functions of s, U=sqrt(A)s is odd. Hence
 F'(0)=delta sqrt(A)[t v_C(0)+v_B(0) (1+delta(x_B(0)x_C(0)−v_B(0)v_C(0)))]>0.
The middle factor is >=1−20delta>0 by Cauchy on squared radii B,C<=20, and both heights and t>0. So F is a nonzero analytic germ for EVERY admissible choice of fixed parameters; in particular no exceptional middle-level tuple produces an identity on the actual branch.

We give an explicit algebraic root-count bound, without approximate root isolation or a compactness-only argument. Work over the rational function field R(s), with delta,A,B,C,t fixed real constants. Adjoin the five algebraic square roots
 c=sqrt(1−s²),
 d_B=sqrt(p²−delta A K_B),
 d_C=sqrt(p²−delta A K_C),
 v_B=sqrt(B−x_B²),
 v_C=sqrt(C−x_C²),
choosing the actual analytic germs at 0. The resulting field extension E of R(s) has degree D<=2^5=32, since each adjoining is of degree at most two. All these generators are integral over R[s]: c,d_B,d_C satisfy monic quadratics with polynomial radicands (p²=A(1−s²)); x_B,x_C are their linear combinations divided by NONZERO REAL CONSTANT delta A, hence integral (constants are units); v_B,v_C satisfy monic quadratics over the preceding integral ring. Thus F is integral over R[s].

Since F'(0)>0, F is nonzero in E. Its field norm N_{E/R(s)}(F) is therefore nonzero in R(s). It is integral over R[s], since characteristic coefficients of an integral element are integral (or norm is product of integral conjugates), and R[s] is integrally closed, so norm is a polynomial. Every conjugate of each generator under the D embeddings into algebraic closure of R(s) satisfies the same quadratic identities with a possible sign; as real s→+infinity (complex algebraic values allowed), c,p,d_B,d_C=O(|s|), K_B,K_C=O(s²), x_B,x_C=O(|s|), v_B,v_C=O(|s|), U=O(|s|). The real parameter constants are fixed, including nonzero delta A. Therefore each conjugate of F, a difference of one gain (O(s²)) and product of two gains (O(s⁴)), is O(|s|⁴). Their product norm is O(|s|^{4D}); since it is a polynomial its degree is <=4D<=128.

Every actual root s* in [−s0,s0] is a root of this nonzero norm. To justify without any assumption that other real branches exist, take monic minimal polynomial mu_F(T) over R(s); its coefficients are in R[s] because F integral and R[s] integrally closed. Identity mu_F(F(s))=0 holds on the analytic branch, hence at any actual root its constant coefficient evaluates to zero. The field norm is, up to sign, this constant coefficient raised to the positive exponent [E:R(s)(F)], so norm vanishes there. Thus at most 128 distinct close s values (and hence gamma values, since sine half-angle strictly increasing) are possible for a fixed delta,A,B,C. No approximate roots, no generic-parameter assumption, no reliance on a resultant that could vanish identically.

## 3. Finite-radius-level axis count

For a fixed actual row, delta is fixed, and for a given chosen high squared radius A, at most L² ordered middle-level choices B,C occur. Every close pair of selected same-A high rays therefore has angular separation in a set of at most 128 L² positive values. Partition the oriented direction circle into 4,000,000 half-open equal arcs; width 2pi/4,000,000<2*10^−6<=2 arcsin(10^−6). In any one arc and fixed chosen A, take the first selected high ray in angular order (if none, zero). Every other ray of same A in this arc has a distinct positive angular distance from the first; all pairs qualify as close. Thus at most 128 L²+1 selected rays of that A per arc. At most L values A, so total near-unit projective axes <=4,000,000 L(128L²+1). Axes with high squared radius >=501/500 are independently bounded by H(1/500) from physical high-radius sparsity (we may overcount boundary). Consequently
 m <= max(500,000, H(1/500)+4,000,000 L(128L²+1)).
This is an explicit polynomial-in-L bound uniform over all radius VALUES, branch sizes, t and prices. It counts projective axes, not actual ray copies. Therefore if m→infinity along actual rows in the stated CP-gap class, the number of distinct normalized radial levels must tend to infinity (otherwise a bounded-L subsequence contradicts this bound). It is not by itself a uniform bound on m when L grows, nor unrestricted RT closure.

## Exact replay

The accompanying exact rational script checks all constants for outer support, stable horizontal branch and sign order; symbolic field-norm degree bound above is exact algebraic proof, not numerical sampling.
