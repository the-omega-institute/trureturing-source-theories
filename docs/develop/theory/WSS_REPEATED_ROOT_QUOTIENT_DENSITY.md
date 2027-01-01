# Repeated-root exponential polynomial quotient-set classification (Sanna Q1.3 subfamily)

## Source, library and priority

Carlo Sanna's 2017 Question 1.3 asks to classify primes p for which the ratio set of an arbitrary integral linear recurrence is dense in Q_p. Deepa Antony and Rupam Barman reprint that question as Question 1.1 in arXiv:2408.06949v1, https://arxiv.org/html/2408.06949, lines47–57. Their Theorem 1.4 (lines95–100) proves density for the canonical recurrence with characteristic polynomial (X−a)^k and initial values x_0=...=x_{k−2}=0,x_{k−1}=1, only for p∤a; Remark1.5 reiterates that restriction. Their general question is not resolved by the theorem below, but the entire missing bad-prime p|a case of this family is resolved, and a much larger repeated-root family is classified.

Library-first: organization code searches for "Antony Barman quotient sets repeated", PR search for "2408.06949" yielded no matches; "Sanna quotient sets p-adic" returned protected CayleyGapSpectrum/ExceptionalCayley blueprints with Sanna valuation/regularity literature but no quotient-set classification. Existing golden recurrence prime-step, rank and projective state modules handle invertible companion matrices/valuations, not this nonunit-leading-root exponential-polynomial quotient problem. Web searches for the exact arXiv ID, Theorem1.4, p divides a, repeated roots, binomial recurrence quotient sets and exponential polynomial surfaced Antony–Barman's own restricted theorem and polynomial-image ratio set results, no direct all-prime extension found. Known literature: Garcia and Luca Fibonacci ratio density all primes; Sanna generalized Fibonacci all primes; the standard simple-zero theorem for analytic maps quoted as Antony–Barman Theorem2.2. Our proof of the p∤a e=1 case is an elementary alternative, not claimed novel; the p|a closure mechanism is the new claimed contribution, bounded priority screen only. No full Sanna Q1.3 solution or WSS prime claim.

## Main theorem

Let p be any prime, a a nonzero integer (positive or negative), e≥1 an integer and Q∈Q[X] a polynomial with a simple root r∈Z_p (Q(r)=0 and Q'(r)≠0). Define the sequence x_n=a^n Q(n)^e for n≥0. If integer values are required, multiply all terms by a common nonzero integer clearing rational coefficients; the ratio set is unchanged. This is an integral recurrence with characteristic polynomial (X−a)^{e deg(Q)+1} (the exact polynomial degree is nonzero because of the simple root). Put R={x_n/x_m : n,m≥0,x_m≠0}.

If d=v_p(a)>0, then the exact closure in Q_p is
  closure R = {0} ∪ [ a^Z (Q_p^×)^e ].
For all p, including p∤a, the density criterion is
  R dense in Q_p ⇔ gcd(e,p(p−1))=1 and gcd(e,v_p(a))=1.
For v_p(a)=0 this reduces exactly to e=1. We do not claim the displayed exact closure formula for p∤a and e>1. a=0 is excluded, as in the original recurrence condition a_k≠0; if separately interpreted with 0^0=1, its eventual-zero sequence has no dense ratio set.

## Proof: nonunit root, exact closure

The subgroup H=a^Z(Q_p^×)^e contains every nonzero ratio x_n/x_m, since x_n/x_m=a^{n−m}(Q(n)/Q(m))^e. The e-power subgroup is a finite-index open/closed subgroup of Q_p^× by the standard unit decomposition below, so H is a finite union of its closed cosets and is closed in Q_p^×. Since d>0, a^j∈H tends to zero as j→∞; thus H∪{0} is closed in Q_p.

For the reverse inclusion, take arbitrary T∈H. Write T=a^{D_*}b^e where D_*∈Z and b∈Q_p^×. Choose a positive integer D_0 congruent D_* modulo e for which Q(r+D_0)≠0; impossible only for finitely many integer shifts because Q is nonzero. Replacing b by b a^{(D_*−D_0)/e} gives T=a^{D_0}b^e. By polynomial continuity choose N≥1 such that Q(r+D) is nonzero and has a fixed valuation h0 for every integer D≡D_0 mod p^N. Let D→∞ through positive D≡D_0 mod lcm(e,p^N), and define
  y=b^{-1} a^{(D−D_0)/e}.
Then y→0 in Q_p, and (1/y)^e=T/a^D.

Clear a fixed common denominator of Q to assume Q∈Z[X] (ratios unaffected), so Q(r+t) and Q(r+D+t) have integral polynomial coefficients in t for r∈Z_p, D∈Z. For all sufficiently large D, y∈Z_p. The polynomial
  f_D(t)=Q(r+t)−y Q(r+D+t)
lies in Z_p[t]. At t=0, f_D(0)=−yQ(r+D) has valuation v_p(y)+h0 tending to infinity. Its derivative is Q'(r)−yQ'(r+D), whose valuation eventually equals the finite s=v_p(Q'(r))≥0, uniformly because Q'(r+D)∈Z_p. General Hensel lemma (v_p(f_D(0))>2v_p(f_D'(0))) yields t_D∈Z_p with f_D(t_D)=0 and v_p(t_D)≥v_p(f_D(0))−s→∞. For large D, Q(r+D+t_D) is nonzero: D in fixed neighborhood and t_D sufficiently small preserve Q(r+D_0)'s nonzero valuation. Then Q(r+t_D)=yQ(r+D+t_D)≠0. Put m_D=r+t_D. The continuous rational function at this point satisfies
  a^D [Q(m_D+D)/Q(m_D)]^e = a^D y^{−e}=T.
Approximate m_D by nonnegative ordinary integers m_j∈N in Z_p, possible in each residue class with arbitrarily large positive representatives. Since D>0, m_j+D∈N; continuity and the nonzero denominator imply actual sequence ratios x_{m_j+D}/x_{m_j} tend to T. Hence H⊆closure R. Its accumulation point 0 is also present, proving equality.

## Density criterion for p|a, including p=2

For odd p, Q_p^×≅p^Z×μ_{p−1}×(1+pZ_p), and the last factor is isomorphic as a topological group to additive Z_p via p-adic logarithm. Thus quotient by e-powers is finite abelian
  C_e × C_gcd(e,p−1) × C_{p^{v_p(e)}}.
For p=2 the exact decomposition is 2^Z×{±1}×(1+4Z_2); quotient is C_e×C_gcd(e,2)×C_{2^{v_2(e)}}. In either case, if gcd(e,p(p−1))≠1, there is a prime ℓ dividing e and at least one unit cyclic factor, giving an ℓ-primary quotient with at least two nontrivial cyclic factors, so the full finite quotient is not cyclic. One element a cannot generate it, hence H proper and R not dense. Conversely if gcd(e,p(p−1))=1, unit e-power map is surjective and quotient is precisely C_e on valuations mod e. The class of a generates iff gcd(d,e)=1. This also covers e=1 and negative a (unit factor irrelevant when density possible). No unstated real positivity restriction.

## Unit root p∤a

If e>1, every nonzero ratio has valuation divisible by e, so it misses an open ball of elements of valuation1 and is not dense. If e=1, let T∈Q_p^×. Choose j→∞ with T p^j∈Z_p, and nonnegative integers m_j,n_j satisfying
  m_j = r+p^j+O(p^{2j}), n_j = r+T p^j+O(p^{2j})
in p-adic sense; additionally for odd p choose both 0 mod p−1 by CRT (coprime to the p-power modulus). Then m_j−r≠0 eventually, and (n_j−r)/(m_j−r)→T. Since Q has simple root, write Q(X)=(X−r)G(X) with G(r)≠0 in Q_p[X]; thus Q(n_j)/Q(m_j)→T and denominator is nonzero eventually. The exponent difference n_j−m_j tends to zero p-adically and is divisible by p−1 for odd p. Consequently a^{n_j−m_j}→1: for odd p, a^{p−1}∈1+pZ_p, for p=2 every odd a satisfies a²∈1+8Z_2, and the usual power congruence/LTE gives convergence with growing divisibility by p. Negative exponent differences are allowed because a is p-unit. Hence actual x_{n_j}/x_{m_j}→T. Since T arbitrary nonzero and 0 is a limit of such targets, R dense. This proof does not invoke a new analytic/simple-zero theorem. Combined all-prime criterion follows because gcd(e,0)=e.

## Canonical repeated-root recurrence: all primes

For k≥2 and nonzero integer a, literal characteristic polynomial (X−a)^k and given initial zero values yield
  x_n=binom(n,k−1) a^{n−k+1} for n≥k−1, and x_n=0 for n<k−1.
Indeed generating function is z^{k−1}/(1−az)^k, whose coefficients have those values; alternatively use finite differences of the degree k−1 binomial polynomial. Multiply sequence by a^{k−1} to obtain a^n Q(n) with Q(n)=binom(n,k−1). Polynomial Q has the distinct integer roots 0,1,...,k−2, each simple in every Q_p; the derivatives need not be p-units, but the generalized Hensel argument handles that. Therefore ratio set dense for EVERY prime p, not merely p∤a. The bad-prime case answers the previously unspecified half of the canonical family. For e>1, powers of any such polynomial give repeated-root examples classified by the gcd condition, including nonunit cases that are dense despite every term acquiring increasing p-adic factors.

## Exact replay

Separate plain Python replay verifies 60 exact rational-approximation rows, of which 48 use the nonunit polynomial shift construction, across p=2,3,5,7 including negative bases, simple roots with nonunit derivatives, e=1..4, and targets with negative and positive valuation. It performs 3309 actual Hensel digit steps with unique surviving residue and checks target agreement to p^6. The 12 unit-root rows check the CRT approximation without expanding huge integer powers. Additionally 770 finite unit-quotient cases over p=2,3,5,7, e=1..8, d=1..5 verify the gcd criterion via explicit subgroup enumeration at moduli p^{v_p(e)+1} for odd p, p^{v_p(e)+2} for p=2 (adequate by the same unit decomposition). These are controls for the mathematical proof, not a finite substitute for it. No native Lean, full Sanna solution, new WSS density or public-open first KPI claimed.
Independent proof and exact replay passed. Garcia et al., Acta Arith. 2017 Example 5.5 is related nonunit distinct-root density context; their Theorem 5.2 does not cover primes dividing both recurrence coefficients. No full Sanna Q1.3 resolution, global-first KPI, or WSS claim.
