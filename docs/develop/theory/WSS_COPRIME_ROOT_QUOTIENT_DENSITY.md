# Coprime-multiple-root exponential polynomial quotient density (nonunit recurrence extension)

Companion to jan02-repeated-root-quotient-density. Sanna 2017 Q1.3, reprinted Antony–Barman arXiv:2408.06949v1 Q1.1, asks full prime classification for all integral recurrences. The cited Thm1.4 covers canonical simple-root binomial polynomial times a^n only for p∤a. Polynomial-image ratio density with coprime root multiplicities is established by Miska–Murru–Sanna arXiv:1807.08947 Theorem 1.2; the nonunit exponential factor requires a different argument. This is a theorem for a further substantial family, not complete Sanna Q1.3 or WSS.

## Statement
Let P∈Q[X] have distinct roots r,s∈Z_p of respective positive multiplicities n,m with gcd(n,m)=1. Let a∈Z\{0}, p a prime with p|a. The ratio set of the repeated-root recurrence x_k=a^k P(k), k≥0, is dense in Q_p. Multiply by any fixed nonzero integer to clear rational coefficients if desired. This includes P=X²(X−1)³, which has no simple root in any Q_p, every prime dividing a, and p dividing one of n,m. It is not a simple-root inverse-map argument.

## Proof
Clear fixed denominators to assume P integral. Factor locally
  P(r+u)=c_r u^n U_r(u), P(s+v)=c_s v^m U_s(v),
where c_r,c_s∈Q_p^× and polynomials U_r,U_s∈Q_p[X] satisfy U_r(0)=U_s(0)=1. Let arbitrary target T∈Q_p^×. Choose an integer D_0 modulo n whose p-primary component agrees with s−r modulo p^{v_p(n)}; this is possible by CRT. We will use integer shifts D≡D_0 mod n, so a^D/a^{D_0} is an nth power.

The quotient G=Q_p^×/(Q_p^×)^n is a finite abelian group of exponent dividing n. Raising to m is an automorphism since gcd(m,n)=1. Hence choose δ∈Q_p^× with
  a^{D_0} c_s δ^m/(c_r T) ∈ (Q_p^×)^n.
For example with C=c_rT/(a^{D_0}c_s), choose integer h with mh≡1 mod n and δ=C^h (if n=1, quotient trivial and any δ suffices). Multiplying δ by an arbitrarily high power p^{nK} preserves this property, so require δ sufficiently p-adically small, including δ∈p^{v_p(n)}Z_p and U_s(δ) an nth power. The latter holds because U_s(0)=1 and the nth-power subgroup contains an open neighborhood of1 (also when p|n, by Hensel near1).

For sufficiently large fixed N, every D satisfying D−(s−r)≡δ mod p^N has v=D−(s−r) nonzero, valuation equal to v_p(δ), ratio v/δ an nth power, and U_s(v) an nth power. Then P(r+D)=P(s+v)=c_s v^m U_s(v) has fixed nonzero valuation h0, and
  A_D = a^D P(r+D)/(c_r T) ∈ (Q_p^×)^n
whenever also D≡D_0 mod n. The two congruences are compatible: take N≥v_p(n), then δ≡0 mod p^{v_p(n)} and D_0 agrees with s−r modulo that power. Ordinary CRT (represent s−r+δ in the integer residue ring Z/p^N Z) gives unbounded positive integer shifts D satisfying both. Because v_p(a)>0 and h0 fixed, v_p(A_D)→∞. Choose y_D∈Q_p^× with y_D^n=A_D. Its valuation tends to infinity, so y_D→0.

Define the polynomial in z
  F_D(z)=z^n U_r(y_D z)−P(r+D+y_D z)/P(r+D).
For all sufficiently large D this lies in Z_p[z]. Indeed U_r has constant term1, fixed bounded denominators, and each nonconstant coefficient gains a positive power of y_D; the second polynomial has constant term1, fixed denominator valuation h0 for P(r+D), and numerator translated polynomial P(r+D+Y) has coefficients in Z_p because r+D∈Z_p. Thus all its nonconstant coefficients after Y=y_D z tend uniformly to zero. It follows F_D(1)→0 and F_D'(1)→n, so eventually v_p(F_D(1))>2v_p(n) and v_p(F_D'(1))=v_p(n). General Hensel provides z_D∈Z_p with F_D(z_D)=0 and z_D→1. Thus z_D is nonzero eventually; put u_D=y_D z_D. Then P(r+u_D)≠0 because u_D≠0 and U_r(u_D)→1, while P(r+D+u_D) remains nonzero (uniform continuity, h0 fixed). The equation yields
  c_r u_D^n U_r(u_D)
   = c_r A_D [P(r+D+u_D)/P(r+D)]
   = a^D P(r+D+u_D)/T.
Therefore a^D P(r+D+u_D)/P(r+u_D)=T exactly. Approximate r+u_D∈Z_p by ordinary positive integers k in its residue classes, then k+D positive and actual ratios x_{k+D}/x_k tend to T by continuity. Every T∈Q_p^× belongs to quotient closure; 0 follows as a limit. This proves density.

## Optional unit case (known polynomial coprime-multiplicity mechanism extends)
If p∤a, the same hypothesis yields density too. For odd p require the integer numerator and denominator indices k,l congruent 0 mod p−1. As k→s and l→r p-adically, a^{k−l} tends to A=(a^{p−1})^{(s−r)/(p−1)} by the usual p-adic exponential/logarithm. For p=2, choose differences parity c≡s−r mod2; then A=a^c(a²)^{(s−r−c)/2}. These are fixed nonzero units. For arbitrary target T choose integer K,L→∞ with m K−n L=v_p(T c_r/(A c_s)), possible by Bezout and adding n,m respectively. Choose units U,V with U^m/V^n equal to the unit part of T c_r/(A c_s), possible by Bezout. Approximate the p-adic points s+p^K U and r+p^L V by positive integer indices k,l at accuracy o(p^K), o(p^L), using CRT to maintain the required residue or parity. Then root factorization gives P(k)/P(l)→T/A, and a^{k−l}→A. Hence density. Credit the known polynomial-image coprime-multiplicity idea; novelty claim limited to nonunit case above.

## Evidence and prior boundary
Exact replay exercises P(x)=x^n(x−1)^m for 30 targets with p=2,3,5, a positive/negative unit multiples of p, n,m=2,3, including p|n. It chooses the literal δ class by Bezout, CRT shifts D (max31348), checks valuation divisibility and explicit unit Hensel seeds modulo p^{2v_p(n)+1}; 344 digit steps solve the normalized polynomial with unique local surviving digit and verify actual rational recurrence ratios to p^6. No external libraries. Prior organization/primary screens as in parent repeated-root note; further search for exponential-polynomial nonunit coprime root multiplicity quotient yielded polynomial-image density and unrelated analytic results, no exact extension located. Daily structural result, not global first KPI.
Independent full proof and exact replay passed; known polynomial/analytic unit mechanism credited. No full Sanna or WSS claim.
