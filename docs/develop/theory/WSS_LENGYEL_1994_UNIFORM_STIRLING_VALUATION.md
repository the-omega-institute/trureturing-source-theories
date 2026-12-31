# Lengyel 1994 / Adelberg–Lengyel 2025 power-of-two-column conjecture — complete affirmative proof

Result: for every integer m≥4 and every positive multiple N of 2^{m+1},
ν₂(S(N−1,2^m))=2m−2. Equivalently, ν₂(S(c2^h−1,2^m))=2m−2 for all h>m≥4 and all positive odd c. S is the ordinary Stirling number of the second kind. No asymptotic threshold beyond h>m, no restriction on c beyond the original.

## Source and priority
- Original explicit conjectural formula: Tamás Lengyel, “On the Divisibility by 2 of the Stirling Numbers of the Second Kind,” Fibonacci Quarterly 32 (1994), p199, https://sites.oxy.edu/lengyel/papers/On%20the%20divisibility%20by%202%20of%20the%20Stirling%20numbers%20of%20the%20second%20kind%20FQ1994.pdf ; this is the original 32-year-old question, not the 2022 statistical C2.
- Explicitly reiterated as Conjecture 1, §5, Arnold Adelberg and Tamás Lengyel, “New Results on the 2-Adic Valuation of the Central Stirling Numbers S(2k,k),” Fibonacci Quarterly 63.2 (2025), 146–162, published online 14 August 2025, DOI https://doi.org/10.1080/00150517.2025.2491983 . Author-uploaded preprint (31 July 2024), lines 1404–1408: https://www.researchgate.net/publication/382731171_NEW_RESULTS_ON_THE_2-ADIC_VALUATION_OF_THE_CENTRAL_STIRLING_NUMBERS_S2K_K .
- Prior limitation: Henri Cohen, Fibonacci Quarterly 37.2 (1999), https://www.fq.math.ca/Scanned/37-2/cohen.pdf, proved Lengyel's separate 1994 logarithm truncation conjecture (valuation of sum_{j=1}^{2^m} 2^j/j). This gives the fixed-column sufficiently-large-h limiting case of the Stirling question by Lengyel's original 1994 reduction. Do not count that limiting result or the logarithm as new. The present proof is a wholly finite generating-function argument, establishes the exact uniform threshold h>m, and does not depend on p-adic logs. The 2025 author paper's explicit C1 after Cohen confirms it was still posed.
- Existing adjacent papers searched: Lengyel 2009 DMTCS, https://dmtcs.episciences.org/2694 (nonnegative shifts, not negative-1 uniform threshold); Davis arXiv:1109.4879 partial Stirling functions Theorems 1.6–1.7 (certain residue classes, n=2^e case concerns arguments divisible by 2^{e−2}); Davis arXiv:1402.0433 general period estimates; Adelberg–Lengyel INTEGERS22 A82 (2022) concerns n=c2^h and related positive shifts. Exact-formula, source-title, DOI, author-name and conjecture-number searches through general web, arXiv, alphaXiv, aiXiv, Hexagon, and IsItSolved found no matching full resolution. Project search DOI found only unrelated preregistration #22943 (Peter Bala OEIS odd-central Stirling conjecture); exact target title/formula and alternate source search require root confirmation. Priority remains bounded, not absolute.

## 1. Exact finite coefficient reduction
Set k=2^m, q=k/4, n=N−1, d=n−k. We have n≥2k−1≥k, d=2r+1 with r=(N−k−2)/2≥0. Moreover
r+1=N/2−k/2=2q(N/(2k)×2−1), so ν₂(r+1)=m−1. (For N=c2^h this equals 2q(c2^{h−m}−1).)

The standard ordinary generating function is
H(x)=∏_{j=1}^{k}(1−jx)^{-1}=Σ_{d≥0} S(k+d,k)x^d.
All congruences below are coefficientwise in Z[[x]]. Let z=x² and
A(z)=∏_{j=1}^{k/2−1}(1−j²z)^{-1}.
Pair j with k−j, leaving j=k/2 and k. Then
(1−jx)(1−(k−j)x)=(1−j²x²)−kx(1−jx).
The pair's inverse is congruent, modulo 2^{2m−1}, to
(1−j²x²)^{-1}(1+kx/(1+jx)).
Indeed, expand the inverse as geometric series in kx(1−jx)/(1−j²x²), every term of order≥2 contains k². The endpoint factors contribute (1−kx)^−1≡1+kx, and (1−(k/2)x)^−1≡1+(k/2)x+(k/2)²x². All cross terms of order≥2 involving a factor k and any k/2 factor are divisible by 2^{2m−1}; pure midpoint powers≥3 are divisible by 2^{2m−1} since 3m−3≥2m−1. The surviving midpoint square has only even degree when multiplied by A(x²). Thus the odd part is
H_odd(x) ≡ (k/2)x A(x²) [3+2Σ_{j=1}^{k/2−1}(1−j²x²)^−1] mod 2^{2m−1}.
Use z A'(z)/A(z)=Σ_j j²z/(1−j²z) and 3+2(k/2−1)=k+1 to obtain
S(n,k) ≡ (k/2)(k+1+2r)[z^r]A(z) = (k/2)n[z^r]A(z) mod 2^{2m−1}.
Since n is odd and ν₂(k/2)=m−1, it remains to show ν₂([z^r]A)=m−1.

## 2. Expand by exact odd-square and even-square residues
Among j=1..2q−1, there are q odd j=2i+1 for i=0..q−1, and q−1 even j=2i for i=1..q−1. Then j²−1=8·t_i for odd j, where t_i=i(i+1)/2; j²=4i² for even j.
Let e_a be the complete homogeneous symmetric polynomial of degree a in the q integers t_i, and d_b the same in i² for i=0..q−1 (zero entry harmless). Set E_a=8^a e_a, D_b=4^b d_b; E_0=D_0=1. Then exactly
A(z)=(1−z)^−q × (Σ_{a≥0} E_a [z/(1−z)]^a) × (Σ_{b≥0} D_b z^b).
The coefficient at z^r is therefore
Σ_{a,b≥0,a+b≤r} E_a D_b C(r-b+q-1,q+a-1).
In particular (a,b)=(0,0) gives B=C(r+q−1,q−1).

## 3. Exact baseline valuation and individual perturbation bounds
Since q=2^{m−2}, ν₂(r+1)=m−1 implies the low m−1 binary digits of r are ones and the next is zero. Adding q−1 (m−2 ones) to r creates one carry at each bit 0..m−2, and no later carry. Kummer therefore gives ν₂(B)=m−1.

The t_i form a complete residue system mod q: if t_i=t_j (mod q) then 2q divides (i−j)(i+j+1). The two factors have opposite parity; for distinct i,j∈[0,q−1], the even factor is nonzero and of magnitude strictly below 2q. This is impossible. Thus t_i permute the residues modulo q.

Every positive power sum over 0..q−1 is divisible by q/2. Prove by induction on s=log₂q: for q=2 trivial; separate x and x+q/2, whose powers are congruent mod q/2, reducing to twice the lower-size power sum, divisible by q/2. Consequently the power sums of t_i and i² of any positive exponent are both divisible by q/2. Newton's complete-homogeneous identity a e_a = Σ_{l=1}^a p_l e_{a−l} with integer e_a gives, for a>0,
ν₂(E_a)≥3a+m−3−ν₂(a)
and similarly ν₂(D_b)≥2b+m−3−ν₂(b) for b>0. Also the obvious bounds ν₂(E_a)≥3a, ν₂(D_b)≥2b hold for every a,b≥0.

Consider one perturbation (a,b)≠(0,0). If 3a+2b≥m it is divisible by 2^m immediately because its binomial coefficient is an integer. Otherwise a+b≤(m−1)/2, hence a+b+1<q for all m≥4, and r≥2q−1>a+b. We may evaluate ratios of ordinary factorials at positive integer arguments, with no zero denominator:
C(r-b+q-1,q+a-1)/B = [r(r−1)···(r−a−b+1)] / [(r+q−1)(r+q−2)···(r+q−b) · q(q+1)···(q+a−1)].
Empty products are 1. Since r≡−1 (mod 2q), the numerator product has valuation ν₂((a+b)!). Since r+q−1≡−2 (mod q), the first denominator product has valuation ν₂((b+1)!). If a>0, the second denominator has valuation m−2+ν₂((a−1)!), by separating the initial q and using 1≤j<q for the others.

Case a>0: using the refined E_a bound and D_b's trivial bound, the valuation of the perturbation relative to B is at least
3a+m−3−ν₂(a)+2b+ν₂((a+b)!)-ν₂((b+1)!)-(m−2+ν₂((a−1)!))
=3a−1−ν₂(a)+2b+ν₂(C(a+b,a−1))≥2.
The inequality follows because ν₂(a)≤a−1 for positive a, and the displayed binomial is an integer. Case a=0,b>0: the relative valuation is at least
2b+m−3−ν₂(b)−ν₂(b+1)≥1,
since ν₂(b)≤b−1 and ν₂(b+1)≤b. In both cases each perturbing term is individually divisible by 2^m, not merely after cancellation. Terms where E_a or D_b vanish are automatic. This proves [z^r]A≡B mod2^m, hence its exact valuation is m−1.

Substitute in §1: the RHS has exact valuation (m−1)+(m−1)=2m−2, and the modulus 2^{2m−1} preserves this exact valuation. This is the entire original conjecture. No additional hypothesis, analytic continuation, approximation or computational bound has entered the proof.

## Replay and scope
The independent exact replay is /agent_notes/jan1-lengyel-1994-uniform-stirling-replay.py. It checks (i) pairing identity against complete homogeneous DP for all bounded odd coefficients; (ii) triangular permutation, Newton bounds, each perturbation independently and exact anchors including huge c; (iii) original S(n,k) via the independent signed inclusion-exclusion formula modulo exactly one power of two beyond the predicted numerator valuation. The proof is full written mathematics; replay is finite support only. No remote writes and no full Lean result yet.
