# Exact third-layer conditional Laurent norm-conductor census

This extends [the second-layer census](WSS_LAURENT_SECOND_LAYER_CENSUS.md) (#1604) and native high-index arithmetic #48002, using the [Laurent norm-conductor theorem](WSS_LAURENT_NORM_CONDUCTOR.md) (#1596, blob `88eb31537d57ac1d50e7a676bde2738018d9d3c2`). This proves conditional polynomial arithmetic and makes no claim of golden-field occurrence or prime frequency.

Let p odd, 1≤r≤s−3, h=p^s, w=(p−1)h, m=w/p, n=w/p², t=w/p³. Let P(T)=Q(T)+p^(r+1) B(T), Q=Φ_(p^(s+1))(1+T), deg B<w, B(0) unit, V=X^wB(1/X). Read conductor a under the actual hypotheses of #1596. Write V0=V mod p. Then:

* A mod-p first digit admits a mod-p³ lift satisfying a≥r+4 iff V0=D(X^p)−D(X) with zero-constant D∈Fp[X^(p²)], deg D≤m and top coefficient nonzero.
* Per such first digit exactly p^n second-digit residues admit a third-digit lift, and each admits exactly p^m third digits.
* Among all (p−1)p^(3w−1) coefficient residues B mod p³ with B(0) unit, the fraction with a≥r+4 is p^(t+n+m−3w). At s−r=3 this is terminal; no assertion of actual golden polynomial occurrence. The first and second layer formulas remain #1604, no duplicate.

## Proof

Let A=Q*−1, Q*=X^w Q(1/X), and L=A/p mod p. The protected Laurent norm-conductor readout is b_i=i Σ_(i|j) H_j for all prime-free 1≤i<ph, where H is normalized logarithm of 1+p^(r+1)V/Q*. Thus a≥r+4 iff these divisor sums vanish mod p³. In all tests i is a unit. As in #1604, V supported in 1..w, first-layer kernel D(X^p)−D(X) and second-layer lift condition D∈Fp[X^p]. At precision p³ one has
  H ≡ V − AV + A²V − 1_(r=1) (p²/2)V² (mod p³).
Indeed the normalized log term j=2 has valuation r+1 (odd p) and denominator Q*²≡1 mod p; for j=3 use 2(r+1)−v_p(3)≥3; for j≥4 use e_j≥j−1≥3. The Q* inverse geometric expansion is valid since A∈pZp[X]. This includes p=3 and r=1.

Because s≥4, the reciprocal cyclotomic quotient identity Q*=[(1+X)^ph−X^ph]/[(1+X)^h−X^h] has Q* mod p³ supported solely on exponents divisible by p. The binomial valuation formula v_p binom(p^k,j)=k−v_p(j) gives this separately for numerator and denominator, and the reciprocal formal series preserves that support modulo p³. Its degree is still w. By #1604,
  L=E_p(X^h)−E_p(X^(h/p)), E_p(Y)=Σ_(1≤j<p)(−1)^(j−1)Y^j/j.
Its leading coefficient is 1 at w, all remaining exponents ≤w−h, and L(X)=L0(X^p) with L0=E_p(X^(h/p))−E_p(X^(h/p²)) supported only on multiples of p. L0 is monic at m, with all other exponents ≤m−h/p.

Given first-layer V0 admitting a second-layer lift, write D(X)=F(X^p), deg F≤n, F(0)=0, F_n≠0. Choose integral lift F and take exact representative V0^(int)=D(X^p)−D(X), supported only on p-divisible exponents; this is an exact integral Frobenius difference, not a forced carry digit convention. Write V=V0^(int)+p V1+p² V2 with digit vectors V1,V2 indexed by 1..w over Fp (any representatives). At depth2 the chain sum condition is
  Λ_i(V1)=Λ_i(L V0) in Fp
for p-free i≤w, since the integral V0^(int) telescopes on every p-chain, and p-free divisor matrix is triangular. At i>w, this already vanishes by prior second-layer condition. Define C=L V0. Its exponents divisible p and deg≤2w. For p-free i>m the LHS is precisely (V1)_i (with zero beyond w), and Λ_i(C)=C_(pi) because p²i>p²m=pw≥3w>2w. After dividing exponents by p, C(X)= [L0(X)(F(X^p)−F(X))](X^p). The L0 F(X^p) term has only p-divisible exponents, and lower L0 terms times F have degree ≤m−h/p+n<m. Thus for every p-free i>m,
  (V1)_i = −F_(i−m).
In particular all p-free coefficients of V1 are supported in indices ≤m+n<h, no matter which admissible second digit was chosen. This is a substantive new restriction on the entire second-digit affine space.

For p-free high fundamental i with w<i<ph, the term V vanishes at indices ≥i. All third-depth terms involving only V0^(int), including A² V0, AV0 and the possible p² V0² term, have exclusively p-divisible exponents modulo p³ and degree ≤3w. They contribute no divisor sum at i: a multiple of i divisible by p is at least pi>3w. The only remaining contribution comes from −p AV1, of degree ≤2w, hence only its coefficient at i is taken. L V1's p-free coefficient at i can only see p-free coefficients of V1, as L is supported on multiples of p. Every nonleading L term times that part of V1 has degree ≤w−h+(m+n)<w. Consequently
   b_i/(p² i) ≡ −(V1)_(i−w) mod p,
where divisibility by p² follows from previous second-layer cancellation. Every p-free j≤m+n is hit by i=w+j<ph; all p-free coefficients of V1 outside this range vanish already. Therefore the third-layer high rows vanish exactly when V1 is supported only on p-divisible exponents.

For every admissible V1 the p-free coefficients at i>m are fixed as −F_(i−m), so third-depth lifting requires F∈Fp[X^p]. Conversely if F has this support, these high p-free coefficients vanish. The affine solution set of the second-depth chain equations is nonempty by #1604. Differences of its solutions are precisely G(X^p)−G(X) with G zero constant and degree≤m. At p-free indices 1≤j≤m this difference has coefficient −G_j. Hence all the p-free coordinates of V1 ≤m can be set simultaneously to zero, with exactly p^n remaining degrees of freedom (the coefficients G_j for p|j). This proves the exact second-digit count and the additional necessary/sufficient F support; equivalently D∈Fp[X^(p²)].

Finally varying the last digit by p² V2 varies H by precisely p² V2 modulo p³. The high rows are already zero and no high row varies, while the low prime-free divisor map has full row rank w−m by #1604. Consequently exactly p^m choices of last digit cancel every remaining row. Because the top coefficient of D is nonzero and is exactly the corresponding top coefficient of F, the eligible first digits number (p−1)p^(t−1). Multiply by p^n p^m, divide by (p−1)p^(3w−1), proving the fraction. This is conditional, and does not prove actual realizability or equidistribution of golden coefficients.

Exact authored V8 replay uses literal binomial quotient mod p³ (computed by triangular coefficient division), direct normalized logarithm polynomial including r=1 nonlinear term, chains and full divisor rows. Tested (p,s,r)=(3,4,1),(3,5,2),(5,4,1), PASS 3151 reciprocal coefficients, 16992 forced second-digit coefficients, 6444 high third-digit rows, 13888 complete third rows, 16 successful lifts. Independent mathematical review passed. The separately derived replay verified 3,148 reciprocal coefficients, 172 basis vectors, 172,960 forced coefficients, 11,456 high rows, 25,184 full rows, 48 second-digit choices, 24 third-digit lifts and 32 nonlinear controls.
