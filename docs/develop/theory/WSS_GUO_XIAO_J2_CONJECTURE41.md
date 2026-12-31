# Full Guo–Xiao (J.2) Conjecture 4.1: normalized cyclotomic-block cancellation at every divisor

## 1. Source, statement, precise improvement

Victor J. W. Guo and Yi-Xin Xiao, *A further q-generalization of the (J.2) supercongruence of Van Hamme*, RACSAM 120(4), Article 133 (2026), [DOI 10.1007/s13398-026-01933-2](https://doi.org/10.1007/s13398-026-01933-2). The publisher full text was not accessible in the current lookup; bibliographic metadata and abstract establish the article. Wei-Wei Qi, [arXiv:2612.32204v1](https://arxiv.org/abs/2612.32204v1), submitted 19 December 2026, [p3, equations (1.4), Conjecture 1.3, Theorem 1.5](https://arxiv.org/pdf/2612.32204v1#page=3), reproduces the exact formula of Guo–Xiao Theorem 1.1 and explicitly identifies Guo–Xiao Conjecture 4.1, including the conjectured modulus, as follows. For integer n>1 odd and 0≤s≤(n−1)/6, let (a;b)_k=∏_{i=0}^{k−1}(1−ab^i), and [m]=(1−q^m)/(1−q). Put

  S(n,s;q) = Σ_{k=2s}^{(n−1)/2+2s}
      [6k+1] (q;q²)_{k−2s}(q;q²)_{k+4s}(q²;q⁴)_{k+s} q^((k−2s)²)
      / [(q⁴;q⁴)_{k−2s}(q⁴;q⁴)_{k+s}²(q²;q⁴)_{3s}].

The conjecture asserts, for the entire stated range,

  S(n,s;q) ≡ (−q)^((1−n)/2) [n] {1 + ((n²−1)(1−q)²/24)[n]²}
      mod [n] Φ_n(q)³.                                              (C)

Guo–Xiao had established the same formula modulo Φ_n(q)^4 (Theorem 1.1, reproduced by Qi as (1.4)). Qi Theorem 1.5 proves (C) with the additional condition 6s < p_min(n). The latter is used because their unnormalized Theorem 2.1 can be divided by (q²;q⁴)_{3s} modulo [n] only when this factor is relatively prime to [n]. Qi explicitly says Theorem 1.5 is only a weakened version of the original conjecture. The present proof removes that condition in full by establishing normalized vanishing at every cyclotomic divisor of [n]. It is not a second count for the already proved Conjecture 4.2 (Qi Theorem 1.6).

## 2. Full normalized valuation and centered support

Fix an arbitrary odd divisor d>1 of n and a primitive complex d-th root ζ. Write d=2h+1 and n=(2M+1)d, so (n−1)/2=Md+h. Set j=k−2s and x=3s. More generally, for nonnegative x and j define the normalized summand

  F_x(j;q) =
   [6j+4x+1] q^(j²) A_j A_{j+2x} B_{j+x}/
                               (C_j C_{j+x}² B_x),                  (1)

where A_l=(q;q²)_l, B_l=(q²;q⁴)_l, C_l=(q⁴;q⁴)_l. The literal S(n,s;q) is Σ_{j=0}^{Md+h} F_{3s}(j;q).

Let ν_d denote the multiplicity of Φ_d(q) in a nonzero rational function. Since d is odd, the individual factors 1−q^E have multiplicity 1 if d|E (E≠0), otherwise 0. Counting progression indices gives

  ν_d(A_l)=ν_d(B_l)=floor((l+h)/d),  ν_d(C_l)=floor(l/d), l≥0.

Use centered division x=a d+r with a≥0, −h≤r≤h, and ordinary division j=t d+u with t≥0 and 0≤u<d. Applying the above exactly to (1), the multiples of a and t cancel; floor((r+h)/d)=0. Therefore

  ν_d(F_x(j;q)) = ε_r(u) + V_r(u),
  ε_r(u) = 1 if d | (6u+4r+1), else 0,
  V_r(u) = floor((u+h)/d) + floor((u+2r+h)/d)
            + floor((u+r+h)/d) − 2 floor((u+r)/d).                  (2)

This cancellation specifically includes the troublesome divisor B_x, rather than assuming it has valuation zero. We now prove V_r(u)≥0 and identify its zero set.

**Positive branch r≥0.** If u+r<d, the last floor is zero and all others nonnegative. The largest numerator argument is u+2r+h, so all three floors vanish iff u+2r≤h. If u+r≥d, the last floor equals 1. When u≥h+1 the three numerator floors are at least 1, hence V≥1; when u≤h, from r≥d−u we obtain u+2r+h≥2d, the middle floor at least 2 and the third at least 1, so again V≥1. Thus V=0 exactly on 0≤u≤h−2r, a possibly empty interval. This is the same underlying elementary floor observation as Qi (2.11).

**Negative branch r=−R, 1≤R≤h.** If u<R, floor((u−R)/d)=−1; the middle floor floor((u−2R+h)/d) is at least −1, while the other two floors are nonnegative (u−R+h≥0). Hence V≥1. If u≥R, the last floor is zero and all remaining numerator arguments are nonnegative. Their maximum is u+h, so V=0 exactly for R≤u≤h.

In particular every normalized summand is regular at ζ. Outside its zero-valuation support interval
  I_r=[0,h−2r] for r≥0, or I_r=[−r,h] for r<0,
the value at ζ is zero. If ε_r(u)=1 it is also zero. Every I_r is contained in [0,h], crucial because the final block of the sum is truncated at h, not d−1.

## 3. Exact full-cycle factorization, including signed residues

For u∈I_r, we extend A_l and B_l to negative integer l using (a;b)_{−v}=1/(ab^{−v};b)_v. In the expression (1) with x replaced by r and j by u, only A_{u+2r} or B_r may have negative length; all C lengths stay nonnegative. These signed shifted factorials are regular and nonzero at ζ: the negative A length has magnitude at most h, so the reciprocated factors have odd negative exponents of magnitude at most 2h−1<d. The negative B length has magnitude at most h, with even negative exponents of magnitude at most 4h−2<2d; neither ±d nor ±2d can occur. The positive residual A and B lengths are at most h, so they contain no zero factor. Positive residual C lengths are at most h<d. All statements concern the entire support, including r=−h and u=−r.

The exact product identity P(Bd+v)=P(Bd)(q^{b+cBd};q^c)_v for P(l)=(q^b;q^c)_l, with signed v as above, follows directly from finite products. For ζ primitive of order d, the last residual factorial tends to P(v)(ζ); the possible reciprocal factors are all units just checked.

Apply this factorization to every factorial in (1), using x=a d+r, j=t d+u. For u∈I_r, F_x(t d+u;q) is a product of the full-cycle ratio

  K_{t,a}(q) =
    A_{td} A_{(t+2a)d} B_{(t+a)d}/
    (C_{td} C_{(t+a)d}² B_{ad})                                    (3)

and a residual factor whose limit is exactly F_r(u;ζ). This includes the q-integer factor and monomial, because all exponent differences in them are integer multiples of d. The centered base F_r(u;ζ) is interpreted by its signed products as above. If the q-integer in the centered base is identically zero, its limit is zero; no division by that q-integer is made.

Each complete cycle of P(l) contains one zero factor; for P=A, B, C the zero exponent in cycle l (l starts at 0) is respectively (2l+1)d, (4l+2)d, 4(l+1)d. The nonzero factors give ∏_{v=1}^{d−1}(1−ζ^v)=d, and for the vanishing factor
  lim_{q→ζ}(1−q^E)/(q−ζ)=−E/ζ.
Consequently P(Bd)/(q−ζ)^B tends to (−d²/ζ)^B times ∏_{l=0}^{B−1}(2l+1), ∏(4l+2), or ∏4(l+1), respectively. In (3) the exponents of q−ζ in numerator and denominator both equal 3t+3a, so K_{t,a}(q) has a nonzero finite limit K_{t,a}, independent of u. Explicitly, with empty products equal 1,

  K_{t,a} =
   { ∏_{l<t}(2l+1) ∏_{l<t+2a}(2l+1) ∏_{l<t+a}(4l+2) }
   / { ∏_{l<t}4(l+1) [∏_{l<t+a}4(l+1)]² ∏_{l<a}(4l+2) }.

Thus
  lim_{q→ζ} F_x(t d+u;q)=K_{t,a} F_r(u;ζ)       (u∈I_r).          (4)
No cancellation of an unverified common pole is needed. For any u outside I_r the limit vanishes by (2).

## 4. Exact cancellation of both centered base sums

We show Σ_{u∈I_r} F_r(u;ζ)=0. If I_r is empty, it is immediate.

**Positive base r≥0, N=h−2r≥0.** Factor out the common nonzero A_{2r}(ζ)/C_r(ζ)^2 from (1). The resulting u-th term is the specialization at ζ of

  [6u+4r+1] (q;q²)_u(q^(4r+1);q²)_u(q^(4r+2);q⁴)_u q^(u²)
           /[(q⁴;q⁴)_u(q^(4r+4);q⁴)_u²].

All denominators are units on 0≤u≤N. Since 4r+1≡−2N mod d, this equals at ζ the term

  [6u−2N] (q;q²)_u(q^(−2N);q²)_u(q^(1−2N);q⁴)_u q^(u²)
           /[(q⁴;q⁴)_u(q^(3−2N);q⁴)_u²].                         (5)

The denominator exponents of the last factorial are odd, nonzero and in (−d,d); those of the first factorial are 4j, 1≤j≤N<d. Qi Lemma 2.3, equation (2.3), derived from Rahman's summation, is precisely that the sum from u=0 to N of (5) vanishes identically as a rational function. It applies to every integer N independent of whether r is originally a multiple of 3. Thus its specialization at ζ has sum zero, proving the positive base.

**Negative base r=−R with 1≤R≤h, L=h−R≥0.** Set u=R+v with 0≤v≤L. Factoring the constant
  q^(R²) A_R A_{−R}/(C_R B_{−R})
out of the literal normalized base F_{−R}(R+v;q), which is nonzero and regular at ζ, leaves

  [6v+2R+1] (q^(1+2R);q²)_v(q^(1−2R);q²)_v(q²;q⁴)_v q^(v²+2Rv)
           /[(q^(4+4R);q⁴)_v(q⁴;q⁴)_v²].

Since 1+2R=d−2L and 1−2R=2L+2−d, this is at ζ exactly the v-th term of

  Σ_{v=0}^L [6v−2L]
      (q^(−2L),q^(2L+2);q²)_v(q²;q⁴)_v q^(v²−(2L+1)v)
       /[(q⁴;q⁴)_v²(q^(2−4L);q⁴)_v] = 0.                       (6)

The last denominator exponents range through even nonzero numbers 2−4L,…,−2 of absolute value less than 2d, hence no multiple of the odd d. The other denominator factors are 4j with j≤L<d. Thus specialization is legal.

For completeness, (6) is a direct terminating specialization of Rahman's quadratic summation, Rahman, *Some quadratic and cubic summation formulas for basic hypergeometric series*, Canad. J. Math. 45 (1993), 394–411, equation (4.6), reproduced verbatim mathematically in Qi equation (2.2). Set Q=q², δ=Q^(−L), b=Q in that identity, retaining the parameter a generic. The factor (a;Q)_v cancels the identical denominator (aQ/b;Q)_v. The series terminates at v=L through δ. Multiply by (1−a)/(1−q); on its product side cancel the common (aQ;Q²)_∞ and use (aQ²;Q²)_∞/(a;Q²)_∞=1/(1−a). We obtain the identity

  Σ_{v=0}^L (1−aQ^(3v))/(1−q)
      (δ,Q/δ;Q)_v (Q;Q²)_v a^v Q^(v(v−1)/2)
       /[(Q²;Q²)_v(aQ²/δ;Q²)_v(aδQ;Q²)_v]
    = (aδ,aQ/δ;Q²)_∞/
                        [(1−q)(aQ²/δ,aδQ;Q²)_∞].

Now set a=δ=Q^(−L). This specialization is legitimate in the canceled identity: for 0<|q|<1, denominator (Q²;Q²) is nonzero, as is (Q^(1−2L);Q²), whose exponents are odd and never zero. The numerator contains (Q^(−2L);Q²)_∞, zero by the factor at product index L, including L=0. The left is precisely (6), because a^v Q^(v(v−1)/2)=q^(v²−(2L+1)v) and (1−aQ^(3v))/(1−q)=[6v−2L]. Being a finite rational function identity proved on 0<|q|<1, it holds algebraically and may be evaluated at ζ where denominators are units, as checked above. This proves the negative centered base cancellation.

## 5. From every normalized block to the full conjecture

From (4) and §4, each complete j-block t d≤j≤(t+1)d−1 has zero limit at ζ. The last block Md≤j≤Md+h contains all of I_r and all terms outside I_r vanish; its limit is also zero. Therefore S(n,s;q) has a finite value at ζ and equals zero. This argument works for every divisor d>1 of n without restricting 6s and without canceling B_x modulo [n].

Write S=N(q)/D(q) in lowest terms over Q[q]. Since Φ_d is irreducible, if D contains Φ_d then the rational function has a pole at ζ, impossible. Thus Φ_d∤D and Φ_d|N. The cyclotomic factors are pairwise coprime; hence
  [n]=∏_{d|n,d>1} Φ_d(q) divides N, with gcd([n],D)=1. 
The right-hand side R(n;q) of (C) is visibly a multiple of [n] in the corresponding localization (q is a unit at all primitive roots, 24 is a nonzero rational scalar). Therefore S−R ≡0 mod [n].

Separately, the already established Guo–Xiao Theorem 1.1 gives S−R≡0 mod Φ_n(q)^4 for this exact normalized sum. The denominator of S contains no uncanceled Φ_n factor by the preceding proof; alternatively at d=n, x=3s≤h and all length indices in the literal denominator are ≤2h=n−1, so it is regular. Since [n] contains Φ_n to exactly the first power and all other factors are distinct irreducible cyclotomic polynomials, lcm([n],Φ_n^4)=[n]Φ_n³. Combining the two congruences proves the literal (C) for every n,s in its original domain. This completes the part of Guo–Xiao Conjecture 4.1 not covered by Qi Theorem 1.5. No claim is made to reprove the credited fourth-power theorem or Qi's already settled Conjecture 4.2.

## 6. Exact replay and priority

Exact replay independently evaluates the new finite negative-branch identity (6) over reduced BigInt rational numbers at q=2,3 and every L=0,…,20: 42 terminating panels, 462 terms, all exact zeros. For n=3,5,…,125, every divisor d>1 and s=0,…,floor((n−1)/6), choose a finite prime field of characteristic >50n containing a primitive d-th root. The literal summands are evaluated via exact multiplicities and leading coefficient products (no floating approximation, no blind division by zero). Checks cover 1,705 all-divisor panels, 74,756 actual normalized terms, 878 positive support panels, 275 negative support panels, 552 empty support panels, 7,738 block cancellations, 24,249 direct scalar checks (3,501 nonzero negative-branch term checks), 1,303 panels outside Qi's additional bound. Every check passes. The analytic proof above is valid over characteristic zero for arbitrary n; finite-field replay is corroboration rather than the proof. Numerical modular residues use exact safe-range integer arithmetic; see replay for prime and norm controls.

Priority: Guo–Xiao title, DOI, all authors, Conjecture 4.1, J.2 and parameter 6s searches, recent related preprints, Qi title/arXiv ID and citation searches, and registry/site-specific MathDB/ProbXiv/LeftToSolve/GitHub returned the original Guo–Xiao metadata, Qi 19 Dec 2026 v1 explicitly retaining the restriction, and other distinct J.2 q-supercongruence results (notably Guo 2020 s=0). No later full resolution found. Original publisher paywall/access failure disclosed; exact source formula and original conjecture attribution read directly from Qi's primary subsequent paper. Root org exact PR searches for 2612.32204, Guo Xiao Conjecture 4.1 and q-supercongruence J.2 returned no matches. The contribution is the normalized full-divisor proof, especially the signed negative-centered branch and exact terminating specialization, together with the existing fourth-power theorem to settle the remaining published conjecture. Priority is bounded by these searches, not an unconditional worldwide guarantee. Independent content audit required before counting, no native Lean claim.
