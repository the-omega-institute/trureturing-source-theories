# All Fibonacci zero-hitting moduli and a WSS depth readout without unit-orbit restrictions

Companion to Sedaghat unit cycle spectrum. This is the *different* problem of arbitrary Fibonacci sequences having a zero modulo m; nonzero zero-divisors are allowed in avoiding sequences. OEIS A232656 https://oeis.org/A232656 credits 2017 Kleinwaks conjecture and 2021 Ollerton statement of the known count formula Σ_{d|m} φ(d) z(d), and A064414 https://oeis.org/A064414 records a universal-divisor conjectural count criterion. Most relevant is A389401 https://oeis.org/A389401, October 2025, which gives an apparently generating rule for composite universal divisors. We prove the exact unconditional classification in terms of local rank and wild depth, and show its unqualified odd maximal-rank prime-power rule is EQUIVALENT to absence of WSS primes among maximal-rank primes. The count formula itself is known and is explicitly credited, not global-first KPI. The exact WSS linkage and classification replace an apparently empirical rule by a conditional/unconditional theorem, not a proof of Wall's conjecture. Orthogonal to unit eigensequence conjecture since arbitrary nonzero sequences may visit zero-divisors.

Prior protected prime phase gcd sampling #11750 was inspected, and A232656 organization code/PR searches empty; no identical WSS link found in targeted public search. Renault's rank/period/order theory and classical Fibonacci strong divisibility credited. No remote writes.

## 1. Projective proof of known formula and complete zero time phase

For m≥1 let z(m) be least positive F_z≡0 mod m, z(1)=1. Let H(m) be number of initial ordered pairs in (Z/m)² for the standard Fibonacci recurrence which ever have a zero. Consider pair (x0,x1) and g=gcd(x0,x1,m), d=m/g. Dividing by g obtains a primitive pair modulo d (coordinates and d have joint gcd1), in a bijection between each fixed g stratum and primitive pairs mod d. The zero times modulo m are precisely the zero times of the divided recurrence modulo d. The d=1 case is the zero pair with all times zero.

For d>1, A=[[1,1],[1,0]] acts invertibly and preserves primitivity. Primitive projective points are primitive pairs modulo d up to multiplication by a unit; this action is free, since a primitive pair has a unit-linear combination equal to1. The projective point of a state with a zero coordinate is the coordinate point [0:1] (or swap coordinates according to state order), because the other coordinate must be a unit. The orbit of this coordinate point has length exactly z(d), as A^n=(F_{n+1},F_n;F_n,F_{n−1}) and A^n[0:1]=[0:1] iff F_n=0. Thus a primitive pair has a zero iff its projective class is on this orbit. If so, its zero times form exactly one congruence class modulo z(d) (including time0 if applicable). Each of z(d) projective phases has φ(d) primitive representatives. Count every stratum:
 H(m)=Σ_{d|m} φ(d) z(d).
This supplies a direct proof of the known OEIS A232656 formula, and exact individual zero-phase classification. For each h, all zero-hitting primitive local vectors have gap z(d), not necessarily full vector period or Pisano period.

## 2. Universal-divisor criterion and proof

Let U mean every initial pair yields a zero mod m. Every primitive pair has a zero iff its projective class is in the coordinate orbit, i.e.
 z(m)=|P¹(Z/m)|=mΠ_{p|m}(1+1/p).
The projective point count follows by CRT: mod p^k there are p^{2k}−p^{2k−2} primitive ordered pairs divided by φ(p^k), hence p^{k−1}(p+1), then multiply over prime powers. Full primitive orbit mod m implies full primitive orbit mod every divisor d: reduction of primitive projective points is onto (choose primitive lifts at p^k of each d-component, and an arbitrary primitive pair at primes absent from d), and coordinate orbit maps to coordinate orbit. Thus the criterion implies all nonprimitive pairs as well; converse U obviously implies primitive full. In particular A064414's equation is an iff theorem, and m²=H(m) is the same criterion.

By CRT, z(m)=lcm_{p^k||m} z(p^k), while the projective point count is Π p^{k−1}(p+1). Hence full exactly iff every local z(p^k)=p^{k−1}(p+1), and all these local ranks are pairwise coprime (any local proper inequality or shared rank factor makes the lcm strictly smaller).

For odd p, the independently proved p-adic rank theorem in Sedaghat companion gives z(p^k)=z_p p^{max(0,k−e_p)}, e_p=v_p(F_z). Since z_p≤p+1, equality of local point count iff z_p=p+1 AND (k=1 or e_p=1). For p=5, z_5=5 not6; no such factors. For p=2, z(2)=3,z(4)=6 local full, z(8)=6<12 not full, hence no higher power full by projection. No assumption about the 2-adic lift at larger k needed.

## 3. Explicit classification matching A389401 with a precise WSS caveat

Any odd prime of maximal rank z_p=p+1 is inert mod5 and satisfies p≡3 mod4. To see second assertion, in F_{p²} golden roots α,β obey α^p=β=−α^−1, α^{p+1}=−1. Ratio ρ=α/β=−α² has order z_p by Binet formula. If p≡1 mod4 then ρ^{(p+1)/2}=(-1)^{(p+1)/2}α^{p+1}=1, contradiction to maximality. Thus odd maximal-rank p≡3 or7 mod20.

All such odd local full ranks are even, so two distinct odd factors cannot coexist in universal m. A factor 4 also has even rank6, so cannot combine with any odd factor. A lone factor2 has rank3, and can combine with an odd full rank (p+1)p^{k−1} exactly if that is not divisible by3.

Therefore the COMPLETE unconditional universal-divisor list:
- 1, 2, 4;
- p^k for odd maximal-rank p (z_p=p+1), with k=1 or e_p=1;
- 6 (p=3,k=1);
- 2 p^k for odd maximal-rank p≠3 satisfying p≡1 mod3, with k=1 or e_p=1.

In the final clause, since maximal p≡3 or7 mod20, p≡1 mod3 is exactly p≡7 or43 mod60, or equivalently 2p≡14 or86 mod120. For p=3, rank4⋅3^{k−1} is coprime to3 only at k=1 (e_3=1). This reproduces the observed residue classification in A389401 exactly, with the unavoidable wild-depth condition.

The published apparent generation rule with ALL odd maximal-rank prime powers k>1 and all corresponding 2p^k is valid iff e_p=1 for EVERY odd maximal-rank p, since its inclusion of p² forces e_p=1 and that condition suffices for all powers and allowable compositions. For odd p≠5 this e_p is exactly WSS depth v_p(F_{p−χ}); for p=3 e_3=1 known. Hence the unqualified A389401 rule is equivalent to a restricted WSS absence assertion, not already justified by finite tables. We have solved the conditional structure, not whether such a maximal-rank WSS exists.

## 4. WSS depth from ordinary zero-hitting trajectory counts at every prime

For any odd p≠5, independent of whether unit eigensequences exist,
 [H(p^k)−H(p^{k−1})]/φ(p^k) = z(p^k).
At k=2 this quotient equals z_p iff WSS, and otherwise equals p z_p. More generally the first k at which it exceeds z_p is e_p+1, detecting exact wild depth. This reads WSS directly in arbitrary recurrence trajectory counts, including maximal-rank primes where unit-only ratios are absent. It is a structural identification, not faster than modular recurrence or a new prime example.

## 5. Replay

Exact source `experiments/fibonacci-universal-divisor/replay.py` executes direct actual recurrence state cycles for every initial pair mod 1≤m≤120, checking count by gcd stratum, all zero spacings, known count formula; 583,220 initial pair controls, 7,260 zero-gap checks. Exhaustive rank/formula/classifier consistency on m=1…2000 (2,000), 135 prime-power rank readout checks for odd primes p<210 and k=1,2,3. All EXIT0 standard-library integers. Independent proof and untouched replay passed. Credit Avila–Khovanova JIS 17 (2014), §8 Lemma 25, and Alfred Brousseau, Fibonacci Quarterly 2 (1964), pp. 33–42, for prior prime omni-factors and congruences; A001177 records the classical prime-power rank valuation. No first-solve claim for known formula, no WSS settlement.