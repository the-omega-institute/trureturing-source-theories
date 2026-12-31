# Ni Conjecture 3.1: double cyclotomic vanishing via five exact Watson deformations

## Literal public problem and scope

He-Xia Ni, *Supercongruences Arising from Truncated Appell Series*, [arXiv:2607.04583v1](https://arxiv.org/abs/2607.04583v1) (6 July 2026), [latest v2](https://arxiv.org/abs/2607.04583v2) (10 July 2026), [§3, p13, Conjecture 3.1](https://arxiv.org/pdf/2607.04583v2#page=13). Both versions explicitly conjecture the following for every positive odd n congruent to 3 modulo 4. Write m=(n−1)/2, Q=q², and (x)_k=∏_{r=0}^{k−1}(1−xQ^r). The conjectured double sum is

  S₀ = Σ_{i,j=0}^m (q)_{i+j}(q)_i(q)_j(−q)_j Q^(i+j)
                / [(Q)_i²(Q)_j²(−Q)_j] ≡ 0 mod Φ_n(q)².

This is precisely v2 Conjecture 3.1, including the full square truncation (not just the triangle i+j≤m) and all composite n satisfying the parity hypothesis. Ni Theorem 1.2 proves the same sum vanishes modulo the first power Φ_n(q) on this branch; Theorem 1.3 is a distinct sum. We prove the desired square-modulus strengthening by an affine cancellation of five exact terminating sums. The proof uses the already established finite q-Chu–Vandermonde and Andrews' terminating q-Watson identities, cited in Ni v2 as equations (1.17),(1.20), respectively, from Gasper–Rahman *Basic Hypergeometric Series*, 2nd ed., Appendix (II.6), (II.17). No additional series identity is assumed.

## 1. Seven-parameter double sum and two exact reductions

For arbitrary parameters A,B,C,D,G,H,I, abbreviate

  S(A,B,C,D;G,H,I) =
    Σ_{i,j=0}^m (A)_{i+j}(B)_i(C)_j(D)_j Q^(i+j) /
                         [(Q)_i(G)_i(Q)_j(H)_j(I)_j].

We use two terminating reductions, each an exact identity in Q(q) for the specializations below. The ordinary terminating basic series notation is
  W(X₁,X₂,X₃,X₄;Y₁,Y₂,Y₃) =
   Σ_{j=0}^m (X₁,X₂,X₃,X₄)_j Q^j / [(Q,Y₁,Y₂,Y₃)_j],
with one numerator parameter Q^(-m). Multiple arguments in a shifted factorial denote products.

The first q-Chu–Vandermonde identity is, for r≥0,
  Σ_{i=0}^r (Q^(−r),b)_i Q^i / [(Q,c)_i]
   = b^r(c/b)_r/(c)_r.

**Reduction A:** Set A=Q^(−m). Terms i+j>m vanish exactly, because (A)_{i+j} contains 1−AQ^m=0. For every j≤m apply q-Chu–Vandermonde with r=m−j, b=B, c=G:
  S = Σ_{j=0}^m (A,C,D)_j Q^j / [(Q,H,I)_j] ·
                    B^(m−j)(G/B)_{m−j}/(G)_{m−j}.
Define R=Q^(1−m)/G. Reversing the j deleted factors gives

  B^(m−j)(G/B)_{m−j}/(G)_{m−j}
   = [B^m(G/B)_m/(G)_m] · (R)_j/(BR)_j.

Indeed (G)_m/(G)_{m−j} = (−GQ^(m−1))^j Q^(−j(j−1)/2) (Q^(1−m)/G)_j; applying that identity to G/B and inverting gives the displayed ratio. Thus

  S = B^m(G/B)_m/(G)_m · W(Q^(−m),R,C,D;H,I,BR).        (A)

**Reduction B:** Set B=Q^(−m), not A. For every j≤m apply q-Chu–Vandermonde in i with r=m, b=AQ^j, c=G. This gives

  S = Σ_{j=0}^m (A,C,D)_j Q^j /[(Q,H,I)_j] ·
                   (AQ^j)^m(G/(AQ^j))_m/(G)_m.

For any X, the direct shift identity
  (XQ^(−j))_m/(X)_m =
     Q^(−mj)(Q/X)_j/(Q^(1−m)/X)_j
holds by factoring (XQ^(−j))_j/(XQ^(m−j))_j and reversing the powers. It also follows by equality after multiplying the denominators, so no formula assumes invertibility of a zero numerator. In the intended specializations all denominators in this identity are nonzero. With X=G/A, the factor Q^(mj) in the preceding expression cancels Q^(−mj), and we obtain

  S = A^m(G/A)_m/(G)_m ·
       W(A,AQ/G,C,D;H,I,AQ^(1−m)/G).                     (B)

Here C=Q^(−m) in the intended B-specializations, so the W series terminates at m and the square truncation is exactly the one used.

## 2. Five exact zeros

Andrews' terminating q-Watson sum (Ni v2 equation (1.20)) states

  W(Q^(−m),u² Q^(m+1),c,−c;uQ,−uQ,c²)=0
  whenever m is odd.                                               (W)

The parameter u here is unrelated to the perturbation variable used below. Ordering the parameters of a W series does not change its value.

Set X=q^n. For the seven entries in the order A,B,C,D;G,H,I, define S_v by

  S_v=S(qX^a,qX^b,qX^c,−qX^d;QX^g,QX^h,−QX^f),
  v=(a,b,c,d,g,h,f) ∈ Z⁷.

At v=0 this is exactly S₀ of Conjecture 3.1. Consider the following five exponent vectors, weights w (scaled by 2), and exact Watson parameters:

| row | v=(a,b,c,d,g,h,f) | w | reduction | u | c_W |
|---|---|---:|---|---|---|
| 1 | (−1,0,0,0,0,0,−1) | 5 | A | X⁻¹ | q |
| 2 | (−1,1,0,0,2,0,−2) | −1 | A | X⁻² | q |
| 3 | (−1,0,1,1,0,2,−1) | −1 | A | X⁻¹ | qX |
| 4 | (1,−1,−1,1,0,2,0) | −3 | B | 1 | qX |
| 5 | (3,−1,−1,2,1,4,1) | 2 | B | X | qX² |

We verify every row rather than infer the exact identities from the coefficient table. Use Q^(−m)=q/X, Q^(m+1)=qX, Q^(1−m)=q³/X.

- Row 1: A=q/X, B=C=q, D=−q, G=H=Q, I=−Q/X. In (A), R=q/X, BR=Q/X, so the second numerator is (X⁻¹)²Q^(m+1), and the denominator list is c_W²=Q, −uQ, uQ. Watson gives zero.
- Row 2: A=q/X, B=qX, C=q, D=−q, G=QX², H=Q, I=−Q/X². In (A), R=q/X³, BR=Q/X²; with u=X⁻², c_W=q the Watson numerator and denominator lists match exactly.
- Row 3: A=q/X, B=q, C=qX, D=−qX, G=Q, H=QX², I=−Q/X. Then R=q/X, BR=Q/X. Take u=X⁻¹, c_W=qX; the denominator H=c_W² and the other two are ±uQ.
- Row 4: A=qX, B=C=q/X, D=−qX, G=Q, H=QX², I=−Q. In (B), AQ/G=A=qX, AQ^(1−m)/G=Q. The four numerator parameters can be reordered as Q^(−m), Q^(m+1), qX,−qX. The denominator list is c_W²,−uQ,uQ, for u=1,c_W=qX.
- Row 5: A=qX³, B=C=q/X, D=−qX², G=QX, H=QX⁴, I=−QX. In (B), AQ/G=qX² and AQ^(1−m)/G=QX. Reorder numerator as Q^(−m), X²Q^(m+1), qX²,−qX². The denominator is c_W²=QX⁴,−uQ,uQ for u=X,c_W=qX².

All five S_v are therefore identically zero as rational functions in the indeterminate q, by (W), since m is odd. In each row the original denominator factors G,H have positive exponents, and I introduces factors 1+q^e rather than 1−q^e. The extra positive-denominator factors in the reduced W series are as shown: rows 1 and 3 include Q/X=q^(2−n), with odd nonzero exponents at every j product factor; row 2 has Q/X²=q^(2−2n), which cannot reach exponent zero for factor indices 0≤r≤m−1 because the required r=n−1>m−1; rows 4–5 have positive exponents. Reduced prefactors use (G/B)_m or (G/A)_m nonzero in every row: respectively q, qX, q, Q^(−m), q^(1−2n), none containing the exponent-zero factor within its length m. This verifies all legal denominators in the transformations.

## 3. Exact second-order cancellation

Work in the localization R_n=Q[q,q^(−1)]_(Φ_n(q)), so rational functions with denominator prime to Φ_n are allowed. At every primitive n-th root ζ, all five unperturbed denominator factorial occurrences have factors 1−ζ^(2r) or 1+ζ^(2r), with 1≤r≤m and 2m=n−1. The first are nonzero because 0<2r<n. The second are nonzero because n is odd and ζ cannot have −1 among its powers. Thus every denominator is a unit in R_n. The same holds for each S_v since X=q^n≡1 modulo Φ_n.

Let e=X−1. Since e is divisible by Φ_n, e² belongs to the ideal (Φ_n²). For any integer l, X^l≡1+l e modulo Φ_n², including negative l because X is a unit. In the seven independent parameter multipliers x=(x₁,…,x₇), the rational function S(qx₁,qx₂,qx₃,−qx₄;Qx₅,Qx₆,−Qx₇) has denominators invertible at x=(1,…,1) in R_n. Expanding each factor and its inverse to first order in e yields, for every exponent vector v,

  S_v ≡ S₀ + e·L(v) mod Φ_n²,

where L is R_n-linear in the seven coordinates of v. This uses solely the ring identity (a+eb)^(-1) ≡ a^(-1)−e b a^(-2) when a is a unit. No division by any numerator factor occurs, so this expansion also covers i+j>m where the unperturbed numerator vanishes to first order at ζ.

The integer row weights satisfy

  5−1−1−3+2=2,
  5v₁−v₂−v₃−3v₄+2v₅=(0,0,0,0,0,0,0).

Consequently the five exact zero sums give

  0 = 5S_{v₁}−S_{v₂}−S_{v₃}−3S_{v₄}+2S_{v₅}
    ≡ 2S₀ + e·L(0) = 2S₀ mod Φ_n².

Since 2 is a unit in R_n, S₀≡0 modulo Φ_n². This proves Ni Conjecture 3.1 for every n≡3 mod4 without exception. Equivalently, after clearing the original denominator, the numerator is divisible by the monic integer polynomial Φ_n². Gauss's lemma yields the same divisibility over Z[q] from Q[q]. There is no restriction to prime n, no finite verification premise, and no appeal to the source's conjectural strengthening. The first-order affine cancellation is independent of taking q to an approximate numerical root.

## 4. Exact replay and priority boundary

Companion JavaScript independently evaluates the actual five deformed double sums by reduced BigInt rationals for q=2,3 and n=3,7,11,15,19 (50 exact zero panels; 2200 summands). At each n=3,7,…,127 and three prime fields having a primitive n-th root, evaluation in the dual-number ring F_p[ε]/ε² with q=ζ+ε checks literal S₀ and all five deformed sums through value and derivative (576 panels; 823680 exact finite-field summands). Also independently checks the integer affine coefficient identities. All assertions passed. The analytic proof above is decisive; the replay is corroboration rather than a finite substitute for the theorem. No Lean formalization claimed.

Priority search: original July 6 arXiv v1, revised July 10 v2 both retain Conjecture 3.1; the [OpenConjecture public dataset](https://huggingface.co/datasets/OpenConjecture/openconjecture/viewer/conjectures/train?p=1) row 4577 explicitly records it as real open conjecture, with the exact v1 formula. Searches for original arXiv ID plus Conjecture 3.1, title plus proof, author and truncated Appell Q-series Watson, and site-restricted MathDB, ProbXiv, LeftToSolve, Expositions, GitHub searches returned the original paper, general surveys and neighboring results, no resolution matching the actual square-modulus double sum. Prior He–Wang and Lin–Liu q-Appell results cited in Ni prove distinct one-power or other double-sum congruences; the current work builds upon established terminating identities. This is bounded priority evidence, not an absolute global uniqueness guarantee. Protected core repository inspection and independent content review are separate gates required before first-solve KPI/normal merge.

## 5. Sharpness of the exponent (not an additional open problem)

The universal exponent 2 cannot be increased to 3. In the field F_29, ζ=16 has exact multiplicative order 7 (16^7=1 mod 29, 16≠1, and 7 is prime). Evaluate the literal n=7, m=3 rational sum at q=16+ε in F_29[ε]/(ε³). Every denominator factor is a unit, by the same order-seven argument as above. Direct exact arithmetic gives the three coefficients (constant, ε, ε²)=(0,0,12). If the original integer numerator, after clearing its literal denominators, were divisible by the monic Φ_7(q)^3, then reduction modulo 29 and Φ_7(16)=0 would force the rational expression to vanish in this truncated ring, since its denominator is a unit. The nonzero ε² coefficient disproves that stronger universal claim. This confirms sharpness of the actual solved square-modulus conjecture, not a separate KPI.

## 6. Stronger complete two-parity evaluation (same theorem dossier)

The same deformation proof also determines the square-modulus value on the previously stronger-unspecified even-m branch, not a separately posed new open question. Let n=4k+1, m=2k, X=q^n and Q=q². Define (a;Q²)_k=∏_{r=0}^{k−1}(1−aQ^(2r)). Then

  S₀ ≡ q^(k(n+3)) · [(q²;q⁴)_k/(q⁴;q⁴)_k]²  mod Φ_n(q)².         (E)

At n=1 this is the trivial identity S₀=1. Here is an exact derivation for n>1. The five deformations in §2 remain legitimate; (A),(B) still hold. Andrews' even-m evaluation replaces (W) by

  W(Q^(−m),u² Q^(m+1),c_W,−c_W;uQ,−uQ,c_W²)
  = c_W^m (Q,u²Q²/c_W²;Q²)_k/(u²Q²,c_W²Q;Q²)_k.

For a row, let p be the exponent shift of the prefactor B (in reduction A) or A (in reduction B), so B or A = qX^p. Write G=QX^g, c_W=qX^h and u=X^s. Combining the exact prefactor in (A) or (B) with the above gives its full rational value

  P(p,g,h,s) =
    q^(2m) X^[m(p+h)]
    · (qX^(g−p);Q)_m/(QX^g;Q)_m
    · (Q;Q²)_k (QX^(2s−2h);Q²)_k /
                  [(Q²X^(2s);Q²)_k (Q²X^(2h);Q²)_k].

The five rows have quadruples (p,g,h,s) respectively
  (0,0,0,−1), (1,2,0,−2), (0,0,1,−1), (1,0,1,0), (3,1,2,1).
With integer weights 5,−1,−1,−3,2, their weighted coordinate sum is (2,0,0,0), and the sum of weights is 2.

The same localized first-order expansion of the exact product P, with base X=1, is affine in p,g,h,s. Its denominators are units at X=1: their q-power exponents range over 2,4,…,n−1 or 4,8,…,n−1, all nonzero modulo n. Therefore

  S₀ ≡ (5S_{v₁}−S_{v₂}−S_{v₃}−3S_{v₄}+2S_{v₅})/2
      ≡ P(1,0,0,0) mod Φ_n².

The first congruence is §3's parameter-vector cancellation, which is independent of the parity of m. The second follows by the weighted-average quadruple identity for P. Finally q/X=Q^(−m), and the exact reversal
  (Q^(−m);Q)_m/(Q;Q)_m = (−1)^m Q^(−m(m+1)/2)=q^(−m(m+1))
gives
  P(1,0,0,0)
   = q^(2m) X^m q^(−m(m+1)) [(Q;Q²)_k/(Q²;Q²)_k]²
   = q^(m²+2m) [(Q;Q²)_k/(Q²;Q²)_k]².
Since m=2k, m²+2m=k(n+3), proving (E). Reducing the exponent modulo n gives 3k, recovering Ni's first-power Theorem 1.2 exactly. The formula resolves the next cyclotomic digit for the entire complementary branch as well, whereas the public Conjecture 3.1 asks only about n≡3 mod4. The companion replay additionally verifies (E), including the derivative, in 96 exact finite-field dual-number panels (143712 double-sum terms), for every n=5,9,…,129.
