# Reflected square-residue blocks raise unconditional non-WSS lower density above 11.49%

## Exact result, scope and cited priority
Let W be Fibonacci Wall–Sun–Sun primes, λ=liminf_{X→∞}|W^c∩[0,X]|/π(X). We prove
 λ ≥ 2702611894966966719073756556902660249 / 23513692355012299956872755618329015906
   > 1149/10000 = 11.49%.
This extends already-submitted WSS dyadic determinant #2135 (>10.84%) by a genuinely new WSS-specific unconditional contribution at odd primes, not by parameter optimization. It uses reflection of actual locally scaled square-residue blocks over finite fields, then the same exact five-scale density certificate. This is not WSS existence/nonexistence, Wall universal prime-power lifting, or a new public first-solve KPI.

Prior credit: Vitaliy Ogarko, "More than one third of primes are non-Wieferich", arXiv:2612.36233v2, https://arxiv.org/html/2612.36233v2 §5 Proposition5.1/Lemma5.2, introduces reflected blocks and anti-centrosymmetric odd-order singularity for the base2 Bachmann matrix; §§4,7–8 also prior dyadic determinant and multiscale combination. The present contribution adapts the reflection identity to the **different literal Fibonacci WSS denominators 3,5 and unequal cutoffs**, including an enlarged odd-center window (parity), and a further enlarged even-center window for exactly one of the original/complementary kernels at every odd prime (mod5). No claim to invent generic reflection. Primary Nishibuchi arXiv:2612.24870v2 Thm1.2/Lemmas2.1–2.4,3.1, Sun/Williams, Matsusaka/Bachmann credit as in #2094/#2135. Protected actual WSS original/companion determinant definitions and native modules in jan02-wss-dyadic-determinant-density.md and latest dev donors; old #2082/#2094 source files. Broader searches found Ogarko base2 prior but no Fibonacci WSS reflection contribution; bounded priority. No RH premise, no remote writes.

## 1. Actual local denominators and square-residue matrix reduction
Fix θ=2/3, legal L multiple3, I consists of positive odd u≤4L/3 and positive even u≤2L/3. The original and companion rational matrices K are exactly prior WSS kernels
 K_xy=2x(D(x,1)−D(y,1))/(y²−x²), x≠y; K_xx=D(x,2).
Write S_{d,c,opp}(u,j)=Σ_{k∈Z,|dk−c|<du,k≡u+opp mod2} (d/|dk−c|)^j. In both kernels D(u,j)=S_{3,1,0}(u,j)−S_{5,c,opp}(u,j), with (c,opp)=(1,0) original, (2,1) companion. This is the literal rational harmonic definition, not an interpolated replacement.

For primes p>sqrt(10L), p≤2L/3 (and p≥7, automatic eventually in the ranges below), previous integer denominator-clearing weights w_u(p) all equal 1: for odd u, p≤u+2(1−θ)L=u+2L/3, and for even u, p≤u+2θL=u+4L/3. Thus actual integer A=diag(L_u) K diag(L_u) differs p-locally from p²K only by invertible diagonal row/column unit factors. Every boundary denominator |dk−c|<d u≤(20/3)L<10L<p², hence contains at most one p (and none is zero). For positive integers ℓ define the pole residue sums
 R_{d,c,opp}(u,j)= Σ_{ℓ>0, ℓp<du, ℓp≡±[d(u+opp)−c] mod 2d} (d/ℓ)^j,
 ρ_j(u)=R_{3,1,0}(u,j)−R_{5,c,opp}(u,j).
The ± congruence classes are distinct because c nonzero mod d, so no multiplicity ambiguity. Conversely each eligible ℓ determines exactly one literal k via dk−c=±ℓ p, with prescribed parity and size. Since ℓ<10L/p<p, all denominators ℓ are p-units. Separating exact p-pole terms from ordinary terms gives p^j D(u,j)≡ρ_j(u) modp. No WSS hypothesis enters this step.

Distinct square residue classes x²≠y² modp give zero offdiagonal p²K_xy modp: coefficient 2x/(y²−x²) integral, D(x,1)−D(y,1) has poles at most simple, hence factor p² kills them modulo p. This includes edges between the multiples-of-p block and every nonzero square block. For each representative 1≤a≤(p−1)/2, the nonzero square residue block consists of x∈I with x≡±a modp, including x0=a since a<p/2≤L/3 lies below both cutoffs. Use signed index i by x_i=ip+a for i>0 and x_i=(−i)p−a for i<0, x_0=a. Put σ_i=1 for i≥0, −1 for i<0. Then x_i≡σ_i a and x_i²=a²+2a i p+i²p². For distinct indices i,j, (x_j²−x_i²)/p≡2a(j−i) modp; since |i|,|j|< (4L/3)/p+1, and all actual safe prime ranges below have p/L≥2/15, |j−i|≤22 while p→∞, so denominator is a p-unit for large L (also follows from p²>10L and |x_i±x_j|<10L). Thus exact scaled block reduces to
 Π_ij=σ_i(ρ_1(x_i)−ρ_1(x_j))/(j−i), i≠j;
 Π_ii=ρ_2(x_i).
For each block multiply row i by σ_i (unit), producing L_ij=(ρ_1(x_i)−ρ_1(x_j))/(j−i) offdiag, L_ii=σ_iρ_2(x_i).

## 2. Reflection singularity and three pole-free widths
Suppose signed index set of a block is invariant under i↔−i. It has odd cardinality since includes0. Positive paired nodes x_k=kp+a,x_−k=kp−a share parity, so the admissible ℓ residue classes defining R are identical for both nodes. Their cutoff inequalities differ only for ℓ with |ℓ−dk|<d a/p or endpoint equality. We always choose a strictly below the specified thresholds, so the following possibilities exhaust crossings (strict less at denominators is respected).

(i) **Narrow, both kernels and both center parities:** a<p/5. For d≤5, d a/p<1, so only ℓ=dk could change. But ℓp≡0 mod d whereas admissibility requires ℓp≡±c mod d (nonzero). Hence R_j(x_k)=R_j(x_−k). At center a, all d a/p<1, so pole sums zero. Thus ρ_j(x_k)=ρ_j(x_−k),ρ_j(a)=0.

(ii) **Wide odd centers, both kernels:** odd a<2p/5. For every endpoint in both kernels, |dk−c| has parity opposite u: d,c odd/opp0 or d5,c2/opp1. Since x_±k parity k+a=k+1, every admissible ℓ (p odd) has parity k. A cutoff crossing could only involve ℓ=dk or dk±1 because d a/p<2; dk excluded modulo d as above, dk±1 have wrong parity k+1. At center odd a<2p/5, only positive candidate ℓ=1 might occur, excluded by even admissible parity. Reflection and center zero follow for all p in range.

(iii) **Wide even centers, precisely one kernel per prime:** even a<p/3. For the 3-endpoint, d a/p<1, same narrow proof. For 5-endpoint d a/p<5/3, possible ℓ=5k or5k±1. First excluded. If original p≡±2 mod5, ℓ=5k±1 gives ℓp≡±2 mod5, incompatible c=1. If companion p≡±1 mod5, ℓp≡±1 mod5 incompatible c=2. These are the two exclusive cases, exactly one of the two kernels for every p≥7. At center a<p/3, 5-endpoint possible ℓ=1 excluded by same mismatched residue. Thus reflected relation and center zero hold for this wide class in that kernel only; we do not assume the other kernel shares it.

In all three valid cases, L_{−i,−j}=−L_{ij}, including diagonal and the center. Reversal matrix J on the invariant index set conjugates L to −L. Since order odd and p odd, determinant zero modulo p (also zero rationally): det L=−det L. Thus actual scaled block corank≥1. Square-residue blocks are genuinely disjoint and offblock entries vanish; every selected center contributes ≥1 to whole matrix corank. Integer determinant valuation at p is at least this corank by elementary rank-to-valuation/Smith argument.

## 3. True inclusion symmetry for unequal length cutoffs
Define r=2L/(3p), then even cutoff E_max/p=r, odd O_max/p=2r. Restrict r∈[1,5] so p/L∈[2/15,2/3], and for large L these primes satisfy p>sqrt(10L). For center a odd, nodes x_±k are odd when k even and even when k odd. Pair inclusion is symmetric whenever distance from 2r to every positive even integer and from r to every positive odd integer is ≥a/p: the threshold cannot lie between k−a/p and k+a/p. For center a even, swap the parity conditions. Center a always included. Distances to parity lattices are invariant under r→r+2. The following closed rational safe intervals have distances ≥the stated threshold, verified either by direct distance-to-nearest-integer formulas or checking endpoints and absence of an interior corresponding lattice point. In summation use open intervals (endpoints are irrelevant under PNT) to avoid duplicate counts.

All intervals listed next are also shifted by +2 (two periods covering r∈[1,5]).
- Narrow odd threshold1/5: r∈[6/5,19/10] or [21/10,14/5].
- Narrow even threshold1/5: r∈[1,7/5], [8/5,9/5], [11/5,12/5], [13/5,3].
- Wide odd threshold2/5: r∈[7/5,9/5] or [11/5,13/5].
- Wide even threshold1/3: r∈[1,4/3] or [8/3,3].
The latter safe windows are subsets of respective narrow windows. At a cutoff endpoint, a/p is strictly below the threshold, so no pair membership ambiguity. Every selected center a lies in 1≤a≤(p−1)/2.

## 4. Exact unconditional density-profile gain; disjoint from prior terms
Within a narrow safe interval, a<p/5 of a specified parity gives ≥p/10−O(1) centers. If both odd and even narrow windows hold, add both counts (different centers). Within an odd wide safe interval, the EXTRA centers p/5≤a<2p/5 of odd parity give ≥p/10−O(1) in both matrices (no repeated narrow center). Within an even wide safe interval, the EXTRA centers p/5≤a<p/3 of even parity give ≥p/15−O(1) in exactly the one residue-matched kernel; averaging the original and companion gives p/30−O(1) at every prime, no equidistribution premise for this extra assignment. All selected block sizes odd (possibly different numbers of pairs), enough for anti-centrosymmetry.

Let x=p/L=2/(3r). With each safe r-window [a,b], x-window [2/(3b),2/(3a)], the respective normalized unconditional corank profile is x/10 for each narrow parity, x/10 for odd wide extra, x/30 for averaged even wide extra. Summation over primes by PNT on these finitely many positive intervals, with O(1) counting errors contributing O(L) weighted total, gives lower determinant valuation contribution C_ref·L²−o(L²) in the average, where
 Narrow sum = 20096171100647209454723/722857742369027961696000,
 Odd extra = 257049673841200/40314047202317889,
 Even extra = 12911/3528000,
 C_ref = 21468147814180157/567388551123313920.
Each term is elementary integral of its profile, e.g. weight w gives (w/2)[(2/(3a))²−(2/(3b))²]. No overlap double-count because wide counts only extra centers and two narrow parity sets disjoint; even extra is averaged rather than claimed twice.

This contribution uses strictly odd primes p/L≤2/3 (and ≥2/15), disjoint from prime 2 dyadic bound. Previous unconditional h_i and b_i are identically zero on x≤2/3: h1 raw≤(4/5)x−1<0 and h2 raw≤(3/5)x−1<0, b_i≤h_i. Therefore previous #2094 count at these p is zero, and there is no double subtraction/assignment of valuation. With #2135 dyadic lower C2, the averaged determinant inequality now yields
 limsup_{L legal} L^{-1}Σ_{p∈W} q(p/L)logp ≤ G−B−4(1−θ)²log2−C_ref.
No new upper bound on log determinant, only new unconditional factors in actual lower count.

## 5. Exact improved density
Use same #2135 θ=2/3, five scale ratios(7/32)^j, weights proportion to scales, R=79/6, f=cap221/500 running max of mixed q. Legal scales all simultaneous with base multiple3·32^4; same Abel/PNT liminf rounding and Ogarko scale-prior credit.
G=89/27, B=1/6, H=9349587257449726788845537/2708100635659264327680000, F=51485538080269332999073/8850002077317857280000.
Using 4(1−θ)²log2>77/250 and the exact C_ref,
 λ ≥ (H+B−G+77/250+C_ref)/F
   = 2702611894966966719073756556902660249/23513692355012299956872755618329015906
   > 1149/10000.
All quantities rational except log2 already safely bounded from below. No numerical parameter claim.

## 6. Replay and scope
Narrow and wide replay files independently evaluate literal absolute-boundary pole sums, their residue-class formulas, actual square blocks and rational signed entries, anti-centrosymmetry, mod-p ranks, cutoff distances and exact integrals. Narrow: 12,000 blocks, 372,912 antisymmetry entries, 1,768 literal full rational p²K comparisons,121,768 pole rows,12 safe ranges covered. Wide extra:4470 blocks (2984 odd,1486 even),148862 antisymmetry entries,485 literal full rational p²K comparisons,47280 pole rows,8 safe ranges covered. Both EXIT0. Full rational comparisons are restricted to smaller L for cost; all larger blocks check exact literal extracted pole sums and actual mod-p rank. The asymptotic proof is general, not extrapolated from finite matrices.
This new reflection factor meaningfully strengthens unconditional WSS distribution. Does not settle whether WSS primes exist or whether their density is zero, no open first KPI, written analytic and finite replay rather than native Lean.

Independent full analytical audit and both untouched exact replay scripts PASS. The following same-dossier refinement increases the reflection budget without double counting.

# Continuous partial-width refinement of reflected WSS blocks: >11.71%

Same reflection theorem as the preceding reflection theorem; no new matrix mechanism, separate KPI, WSS existence or nonexistence claim. Horn auditor suggested replacing coarse full-safe windows by actual partial-width cutoff distances; independently derived and verified here. Prior Ogarko base2 generic reflection and all WSS-specific pole/parity residue conditions unchanged.

Let θ=2/3, r=2L/(3p). As in reflected determinant note, cutoff symmetry holds for center a if a/p is strictly below both distances to the relevant parity lattices. For odd centers define d_o(r)=min(dist(r,2Z+1),dist(2r,2Z)); even centers d_e(r)=min(dist(r,2Z),dist(2r,2Z+1)). Distances to all integers of specified parity only strengthen the required positivity restrictions for k>0, so these are sufficient. For r≥1 all centers counted below have a<p/2≤L/3, hence center always included. Previous validated pole-reflection widths:
- odd a<p·2/5, both kernels;
- even a<p·1/5, both kernels;
- even a<p·1/3, exactly one of the original/companion at each p≥7 by their mod5 mismatch.
Hence at each p odd large, with strict inequalities, count odd centers ≥p/2 min(2/5,d_o(r))−O(1), and average even-center count ≥p/4 [min(1/5,d_e(r))+min(1/3,d_e(r))]−O(1). These are counts of disjoint actual square blocks within each matrix; wider even count is not duplicated (average over one wide, one narrow kernel). Any zero width causes no difficulty; endpoint rounding errors uniformly O(1).

Both distance functions are 2-periodic in r. On [1,3] their exact affine segments are:
d_o: [1,5/3] r−1; [5/3,2] 4−2r; [2,7/3] 2r−4; [7/3,3] 3−r.
d_e: [1,3/2] 3−2r; [3/2,5/3] 2r−3; [5/3,2] 2−r; [2,7/3] r−2; [7/3,5/2] 5−2r; [5/2,3] 2r−5.
These follow from primitive lattice zeros and midpoints at {1,3/2,2,5/2,3} and crossing of the two affine distance functions on each interval. The companion replay constructs those crossings directly, checks the displayed segments, then clips at the three widths.

Take 20 complete periods r∈[1,41], equivalently x=p/L∈[2/123,2/3]. This is a fixed compact positive interval; p²>10L for all those p eventually, all clearing weights equal1, and existing #2094 h,b zero on x≤2/3. Thus old prime-2 dyadic and old p≥7 rank terms remain disjoint. PNT converts the continuous bounded reflected profile (with fixed endpoints) to its integral, rounding O(1) counts per prime contributes o(L²). Substitution x=2/(3r) gives total extra determinant contribution
 C_partial=(2/9)∫_1^41 min(2/5,d_o(r)) r^(−3) dr
   +(1/9)∫_1^41 [min(1/5,d_e(r))+min(1/3,d_e(r))] r^(−3) dr.
For an affine clipped segment m r+c on [a,b], exact integral against r^(−3) is m(1/a−1/b)+(c/2)(1/a²−1/b²). Exact rational integration of 560 clipped segments gives C_partial>507/10000 (actual approximate .0507004933, not used). This replaces the earlier coarse reflected-window C_ref, not adds it.

Same prior θ, scales, test and exact H,F, G=89/27, B=1/6, dyadic lower77/250 as in #2135/dyadic proof yield
 λ ≥ (H+B−G+77/250+507/10000)/F
   = 1845630966082636914704353 / 15754574652562415897716338
   > 1171/10000 = 11.71%.
Using a rational lower bound for C_partial avoids need to print ~90-digit exact numerator. This is an optimization/refinement within the already-audited WSS reflection mechanism, not new structural determinant theorem. No additional native Lean; exact replay in jan02-wss-reflected-partial-width-replay.py EXIT0.
