# Arbitrary-rank four-setting selected-sum lower bound and equality rigidity

## 1. Scope and prior

For four projective measurements on a nonzero finite-dimensional complex Hilbert space, each with n≥3 outcomes, no equality-of-ranks assumption, we prove
`max_{a,b,c,e} ||P_a+Q_b+R_c+T_e|| >= λ_{4,n}`,
where λ is the largest root of the formal polynomial of Designolle–Farkas, *k-fold unbiased measurements and maximal incompatibility*, arXiv:2609.20728v1, Eq. (5), Theorem 9 and Appendix D.3–4 (https://arxiv.org/html/2609.20728v1).
Equality holds exactly for algebraic fourfold unbiased measurements. This closes the k=4 slice of their arbitrary-rank selected-sum bound direction, not the general arbitrary-k direction. Binary outcomes and the k≤3 bounds are prior; the earlier repository's three-outcome strict physical gap and hierarchy counterexamples are separate antecedents. No physical existence for n>4 or global first-solve claim for the entire arbitrary-k problem is made. The proof is written/replay-level, not a Lean formalization.

Write α=1/n. All averages below are uniform independent choices from the pertinent physical PVMs; τ is the normalized full-space matrix trace, not a conditional trace on equal-rank outcomes. Zero projections are permitted.

## 2. Residual cubic and an exact trial inverse

For three physical PVMs, let A,B,C be their selected projections and S=A+B+C. Set
```
b=3(1−α), c=1−3α+2α²,
q(t)=t³−3t²+bt−c, w(t)=t q(t).
```
The formal residual polynomial is μ₃(t)=t^(n−3)q(t), and μ₄=μ₃−αμ₃'. The formal polynomials are real rooted by the derivative recurrence from (t−1)t^(n−1) (or from t^n). If ρ is the largest root of μ₃, then λ=λ_{4,n}>ρ: above ρ the logarithmic derivative μ₃'/μ₃ decreases strictly from infinity to zero, giving exactly one root of μ₄ there. The roots of q sum to 3, and not all equal 1 since b<3, so ρ>1. In particular λ>1 and w(λ)>0. At λ the logarithmic derivative relation reads
```
(λ−1+3α)q(λ)−αλq'(λ)=0.
```
This relation holds also when n=3 (work at λ>0 rather than interpreting t^(n−4) at zero).

Define the fixed polynomial h by
```
h(t)=[w(λ)−w(t)]/[(λ−t)w(λ)]
    =[t³+(λ−3)t²+(λ²−3λ+b)t+q(λ)]/w(λ).
```
The right expression defines it even at t=λ. Completeness E A=E B=E C=αI, idempotence and independent outcomes give the operator identities
```
E S=3α I,
E S²=(3α+6α²)I,
E S³=(3α+18α²+6α³)I.
```
For the repeated separated letter in S³ (e.g. ABA), average the singleton B first. Thus no tracial assumption is needed here. Substitution in h gives E h(S)=I: the difference of w(λ) and its averaged numerator is exactly (λ−1+3α)q(λ)−αλq'(λ). The accompanying replay verifies this polynomial identity exactly.

For each selected residual S_s, suppose M_s=λI−S_s is PSD. If all M_s are positive definite, write H=(E M_s^(-1))^(-1). For any matrices X_s with E X_s=I, expansion of
```
E (X_s−M_s^(-1)H)* M_s (X_s−M_s^(-1)H) >= 0
```
gives H <= E X_s* M_s X_s. For a singular M_s, replace M_s by M_s+εI, use the same X_s, and take ε downward to zero. The harmonic means form a decreasing bounded PSD family, with a finite-dimensional PSD limit H. Consequently in all cases choosing X_s=h(S_s) yields
```
τ H <= E τ[(λI−S)h(S)^2]
     = 1 − E τ[h(S)w(S)]/w(λ).
```
It remains to show the correction nonnegative.

## 3. Complete residual trace moment reduction

In this section we may additionally randomize uniformly the ordering of the three settings, without changing S or any of its moments. For a word W, let T_W be its averaged real normalized trace under both randomizations. Then cyclic rotations, simultaneous relabelings and reversal give the same T; reversal follows because conjugation of trace reverses Hermitian words. Taking real traces suffices for the real moments and trace-square identities. Deleting a singleton setting multiplies the average by α by independence and completeness. Adjacent repeated projections (also across the cyclic boundary) collapse.

Use
```
T4=T_ABAB, T6=T_ABABAB, Tp=T_ABACBC, Tc=T_ABCABC.
D4=T4−α³, D6=T6−α⁴, Dp=Tp−α⁴, Dc=Tc−(2α⁵−α⁴).
```
The complete expansion of M_j=E τ(S^j), j=0,...,6, is
```
M0=1
M1=3α
M2=3α+6α²
M3=3α+18α²+6α³
M4=6T4+3α+36α²+36α³
M5=(30+30α)T4+3α+60α²+120α³
M6=(90+216α)T4+6T6+18Tp+6Tc+3α+90α²+300α³.
```
The deterministic replay enumerates every word of length at most six (1093 words), reducing by the operations above. Taking real traces before reduction is valid and explicitly avoids requiring each unreversed arbitrary word's trace to be real. For Q_j=E τ(S^j q(S)), substitution gives
```
Q1=6D4
Q2=(12+30α)D4
Q3=(18+108α)D4+6D6+18Dp+6Dc.
```
Hence
```
Q3+(λ−3)Q2+(λ²−3λ+b)Q1
  =6λ(λ−1+5α)D4+6D6+18Dp+6Dc.             (1)
```

## 4. Three positive squares and the independent outer-outcome gain

For fixed ordered settings and selected A,B, let F_A=ABA−αA. The averaged squared Hilbert–Schmidt norm is D4, because E τ ABA=α² and E τ A=α. Thus D4≥0. On ran A the operator ABA is PSD. The scalar identity
```
x³−α³−3α²(x−α)=(x−α)²(x+2α)
```
on its nonnegative spectrum, summed on ran A then averaged, gives D6≥2αD4≥0. This works with any rank, including zero.

Let F_C=CBC−αC. By averaging B, the linear cross terms vanish, and direct expansion gives Dp=E τ(F_A F_C). For fixed ordered settings and B=B_b put X_b=Σ_a F_{A_a}, Z_b=Σ_c F_{C_c}. The two outer outcome choices are independent, so
```
E_{a,b,c} τ(F_A F_C) = α³ Σ_b τ(X_b Z_b).
```
The summands within X_b have orthogonal supports, and likewise within Z_b. Applying τ(X_b+Z_b)^2≥0 yields
```
α³ Σ_b τ(X_b Z_b)
 >= −(α³/2)Σ_b [Σ_a τ F_{A_a}² + Σ_c τ F_{C_c}²].
```
Average the ordered settings. Each pair's normalized average is D4; the preceding right side is exactly −αD4, not merely −D4. This extra factor comes from the independent outer choices and their orthogonal supports.

Finally let R_A=A(BC+CB)A−2α²A. The four terms in τ[A(BC+CB)A]^2 reduce under cyclic trace and averaged setting relabelings to two Tp and two Tc. Also Eτ[A(BC+CB)A]=2α³ and Eτ A=α. Thus
```
E τ R_A² =2(Tp+Tc)−4α²(2α³)+4α⁴α=2(Dp+Dc).
```
All these matrices are Hermitian, so Dp+Dc≥0. The replay independently checks the trace-word reductions and the exact cubic identity.

Combine the bounds in (1):
```
6λ(λ−1+5α)D4+6D6+18Dp+6Dc
 >=6[λ(λ−1+5α)−2α]D4+6D6+6(Dp+Dc)
 >=0,
```
where the bracket is strictly positive since λ>1 and α>0. Now
```
w(λ) h(t)=q(t)+λ[t²+(λ−3)t+(λ²−3λ+b)].
```
Multiplying by w(t)=tq(t) yields
```
w(λ) Eτ[h(S)w(S)]
=Eτ[S q(S)²]+λ[Q3+(λ−3)Q2+(λ²−3λ+b)Q1] >=0.
```
The first term is nonnegative by spectral calculus (S≥0). This proves τ H≤1.

Moreover τ H=1 forces D4=0 and Dp+Dc=0 by the strict coefficient of D4 and positivity of every displayed term. Because the averages are finite positive-weight averages of squared Hermitian Hilbert–Schmidt norms, every pair compression ABA=αA and every incident triple compression A(BC+CB)A=2α²A holds literally for every choice of outcomes and ordered settings. Thus the residual triple is an algebraic 3-UM. By the prior Designolle–Farkas triple spectral equivalence, its selected sums satisfy w(S)=0 and have norm ρ<λ (the zero spectral value, if present, does not matter). Conversely every such residual triple gives h(S)=(λI−S)^(-1), so H=I using the universal average E h(S)=I.

## 5. Full four-setting lower bound

Suppose to the contrary that every full selected sum has norm strictly less than λ. Because there are finitely many outcomes, there exists δ>0 such that all these sums are <= (λ−δ)I. Fix an omitted measurement P and choose its arbitrary outcome a. For every residual selected triple, M_s>=P_a+δI. Inversion reverses positive order, so the positive definite harmonic mean satisfies H>=P_a+δI. Compress by P_a and sum normalized traces over a. Completeness gives τ H>=1+δ, contradicting Section 4. Hence the maximum over full selections is at least λ. This argument is equivalent to the harmonic lower bound route of Appendix D.3, with its formerly missing four-setting trace correction supplied.

## 6. Equality is exactly fourfold unbiasedness

Assume that every full selected sum has norm <=λ. For any omitted P, we have M_s>=P_a for all a. Adding εI gives H_ε>=P_a+εI by inversion order; take limits to get H>=P_a. Compress and sum traces exactly as above, yielding τ H>=1. Section 4 implies τ H=1 and hence the residual three settings are algebraic and spectral 3-UMs. Since every omitted measurement can be chosen, all four triples are 3-UMs.

Every M_s is now strictly positive definite. Its harmonic inverse moment E M_s^(-1)=I. For fixed P_a, M_s>=P_a is equivalent to P_a M_s^(-1) P_a<=P_a: conjugate by M_s^(-1/2) and use equality of the nonzero spectra of V*V and VV* for V=M_s^(-1/2)P_a. Averaging over s gives equality, so every individual positive deficiency vanishes:
```
P_a h(S_s)P_a = P_a.
```
Write P=P_a, S=X+Y+Z for the other selections. Pair and triple unbiasedness of all incident subsets give
```
P S P =3α P,
P S² P=(3α+6α²)P,
P S³ P=(3α+18α²)P + Σ_{π∈S₃} P X_{π1} X_{π2} X_{π3} P.
```
Indeed all repeated-letter terms in the cubic reduce using X Y X=αX and idempotence; the distinct-letter contribution remains. The coefficient of t³ in h is 1/w(λ), nonzero. Compare the displayed compression equality with the already established operator moment identity E h(S)=I. Constant, linear and quadratic terms agree; the cubic identity isolates
```
Σ_{π∈S₃} P X_{π1} X_{π2} X_{π3} P =6α³ P.
```
For every anchor and all full selections this is exactly algebraic fourfold unbiasedness in the primary authors' definition. No rank restrictions enter.

Conversely, algebraic fourfold unbiasedness implies all lower-order unbiasedness by summing a setting. The required norm implication follows from an elementary resolvent construction, avoiding any equality-of-ranks assumption or block determinant. Omit P and form residual S. Lower-order 3-UM spectral equivalence gives λI−S>0 and h(S)=(λI−S)^(-1). The algebraic fourfold identity and above compression expansions imply P h(S)P=P. By the same conjugation criterion this yields λI−S>=P. Every full selected sum therefore has norm <=λ; Section 5 forces equality of the maximum. This argument is independent of any general arbitrary-k algebraic/spectral equivalence.

The result thus establishes the sharp formal lower value precisely on genuine algebraic 4-UMs, without asserting such configurations exist at every n. Existing nonexistence proofs for some n may imply strictness in those cases. Neither a quantitative uniform strict gap nor an arbitrary-k bound is claimed.
