# Closed all-depth pure-X conditional count via cyclotomic valuation

Actual source-first protected #1706 WSS_ALL_DEPTH_X_CHAIN_RECURSION.md blob9b6cef00317ae14393666ec5bd9e767110c3c971 (exact previously fetched merged source), establishes actual pure-X field count p² times the number of normalized digit lists V_2,...,V_(d−2) in {0,...,p−1} satisfying (1+T)^(p^(a−1))−1=0 in R_F=Z_p[T]/(T^d,p−F(T)), F=ΣV_i T^i, exact T-adic filtration and one digit per layer. Actual prior #1755 WSS subcritical maximal class count used binomial simplification only for d<p. The result below eliminates enumeration in this pure-X branch for every d≥4 independently of full-group Lazard, using the exact original #1706 characterization. No actual golden occurrence, security, prime search, or other branch claim.

## Exact formula

Let p be allowed odd prime (p≠5 in golden application), a≥2, d≥4. Write s=a−1, e_j=(p−1)p^(j−1), j=1,...,s. For each 2≤h≤d−2 let
 v_h=1+Σ_{j=1}^s min(h,e_j).
Define N_h by:
 * if v_h≥d, N_h=(p−1)p^(d−2−h);
 * if v_h<d and h=e_j for some j, put t=h+d−v_h; N_h=p^(d−1−t);
 * otherwise N_h=0.
The number of actual pure-X fields in the existing conditional setting is exactly
  p² (1_{p^s≥d}+Σ_{h=2}^{d−2} N_h).
This is O(d s) elementary integer operations, no enumeration of p^(d−3) digit vectors. All summands nonnegative integer. Since e_j strictly increases, at most s collision terms, each exact. The nonzero digit order h of F indexes disjoint branches, and all-zero contributes separately.

## Proof of truncated valuation

Use exact source #1706 ring R_F, where successive ideals T^i/T^(i+1) each have one F_p digit for 0≤i<d, T^d=0. The digit expansion obtained by division by p in each increasing coefficient degree is exact because p=F(T) with only degrees≥2. In particular a nonzero lowest digit is a unit coefficient modulo the nilpotent ideal (T), and every nonzero element with lowest digit i is T^i times a unit. This proves the multiplicative valuation law ν(fg)=min(d,ν(f)+ν(g)) with ν(0)=d. Equivalently T^j is nonzero for all j<d. Independent of the chosen F, all coefficient carry is ordinary Euclidean division by p followed by replacing each quotient times p by quotient times F; since F begins in degree≥2 no lower digits are changed, so this gives the unique normal expansion.

The integer identity
 (1+T)^(p^s)−1 = T ∏_{j=1}^s Φ_{p^j}(1+T)
follows by the geometric factorization of X^(p^s)−1. Put Q_j(T)=Φ_{p^j}(1+T)=Σ_{k=0}^{p−1}(1+T)^(k p^(j−1)). Its degree e_j, leading coefficient 1 and constant p. In F_p[T], (1+T)^(p^(j−1))=1+T^(p^(j−1)) by Frobenius, and Σ_{k=0}^{p−1}Y^k=(Y−1)^(p−1); hence Q_j mod p equals T^e_j. Consequently Q_j=T^e_j+p A_j(T) for an integer polynomial A_j with A_j(0)=1 (degree<e_j). A_j maps to a unit of R_F.

If F=0 then p=0, P_m=T^(p^s) by Frobenius, and P_m=0 iff p^s≥d, accounting for the indicator.

For F≠0 with first digit h, Q_j=T^e_j+F A_j has valuation exactly min(h,e_j,d) unless h=e_j, since differing exact lowest nonzero terms cannot cancel. This holds even if e_j≥d (its term zero). If no collision, sum and truncation prove P_m=0 iff v_h≥d. This gives either the entire (p−1)p^(d−2−h) digit class or none. If collision h=e_j, still νQ_j≥h, while all other factor valuations known exactly before truncation. If v_h≥d, every list works again. Otherwise from v_h<d, t=h+d−v_h satisfies h<t≤d−1 (v_h≥h+1). The product test is equivalent to νQ_j≥t. There is exactly ONE such collision because e_j strictly increasing.

## Exact collision prefix count, without assuming fixed characteristic

Q_j=F A_j+T^h has no terms below h, and raw coefficient at degree i≥h is V_i+an integer function of lower digits V_h,...,V_(i−1), since A_j(0)=1. Here V_i denotes the list digit in h..d−2; target t−1≤d−2. In normal expanding this polynomial by ascending degree, the additional coefficient sent to degree i by carrying a lower-degree quotient at degree ℓ is that quotient times V_(i−ℓ). Every actual carry has ℓ≥h≥2, so i−ℓ<i, and the quotient depends only on earlier digits by induction. Thus the *reduced* digit at degree i equals V_i plus a known integer function of strictly lower digits modulo p. At i=h this is V_h+1 modulo p, whose unique zero is V_h=p−1 and is allowed (nonzero). At each later i=h+1,...,t−1 there is exactly one choice of V_i∈{0,...,p−1} killing the digit, independently of later digits. This induction properly accounts for the fact the ring R_F itself varies with the digit list; no fixed-ring implicit function theorem is assumed. After t−1 no condition is necessary, so the remaining d−2−(t−1)=d−1−t digits are arbitrary. This gives the claimed p^(d−1−t).

All branches thus exhaust all normalized lists in exact source #1706, with the original p² field multiplier unaffected. This proof is a closed count on the actual existing pure-X model, not just a finite polynomial experiment.

## Consequences

For d<p every e_j≥p−1>d−2, no collisions, and v_h=1+(a−1)h. Indicator always one. Summing a geometric progression gives p^(2+max(0,d−1−max(2,ceil((d−1)/(a−1))))) as in prior #1755. For a=2 and d>p (so e_1=p−1≤d−2 once d≥p+1), all distinct h fail since v_h≤p<d, sole collision h=p−1 forces t=d−1 and gives exactly one list; pure-X count p². For d=p, all-zero qualifies and no nonzero order yields threshold, again p². Thus uniform pure-X count p² at a=2 for all d≥4 (including p3). For p3,d8 the counts are 9,162,1458,2187 for a=2,3,4,≥5, with final saturation because h≥2 and a≥5 imply v_h≥8. This is not the full depth8 classification, only its pure-X family, and valid in the exact conditional local arithmetic setting. Other branches at d≥p still need direct group collection.

## Independent reproducibility

Companion `experiments/wss-all-depth-pure-x-cyclotomic/replay.py` (1686 bytes, SHA256 f14378c6b65cf52955d807567cfec2b6cd05ed6acab47a01396cbe96cdd66e9e, Git fa7d6e0028683d596ea0574b7634af1a6674074f). Fresh ordinary Python EXIT0 PASS {'panels':63,'tuples':113073,'valuation':226146}. Exact literal ascending p-carries, full binomial powers and independent geometric-factor valuations on every list in p3 d4..12, p5 d4..8 (formal algebra control only), p7 d4..7, p11 d4..6, a2..4; full count equality in every case. Separate formula output p3 d8 [9,162,1458,2187]. The script tests integer polynomial arithmetic, not absolute Galois/Tate field counts, which rely on actual protected #1706. Written theorem only, no Lean claim or actual occurrence.
