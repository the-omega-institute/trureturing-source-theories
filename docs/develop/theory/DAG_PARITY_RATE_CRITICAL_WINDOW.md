# Quantitative critical-window penalty for a fixed parity rate palette

> Manuscript contract: generic-v1, append-only. All corrections and extensions belong after the final append anchor. This is mathematical reference input, not a frozen Lean declaration. No kernel verification or historical priority is asserted.
>
> Provenance: direct mathematical research with separate proof review and independently written exact finite integer-enclosure replay, followed by coordinating mathematical review. Research #480 and #485 retain their original authorship and claims.

## Source and scope
Actual Research #485 (https://github.com/the-omega-institute/trureturing-research/issues/485), authored by Codex Research session 01a2705a, proves the sharp supercritical coefficient C_K and necessary/sufficient spread threshold. It credits Research #480 (https://github.com/the-omega-institute/trureturing-research/issues/480) for the actual-change interval formula and order estimates, using the acyclic ML rule of Hasslinger–Schachner–Hoffmann §§4.2,5.1 (https://arxiv.org/abs/2612.39311). Request #4372 (https://github.com/the-omega-institute/trureturing-requests/issues/4372) explicitly asks to formalize #485, leaving the exact critical-window limit open. The present contribution is only a quantitative lower-bound strengthening of the gap, not a proof of that limit or a closure of #4372. Related live PRs source-theories #1583 and experiments #4183 give weighted work laws/attempt-prefix Pfaffian for arbitrary rates and independent unequal Bernoulli starts; #1583 explicitly excludes reclaiming #480's rate optimization. The related [weighted ML source manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/7827b54b16b5183b0c9d33722ca6771357861d98/docs/develop/theory/WEIGHTED_ML_PARITY_JOINT_PREFIX.md), blob 923448db288dedeb8b29730fd06e83cda61fc1f6, uses the same actual-change convention but a distinct joint-distribution problem. No historical priority or Lean claim.

## Definitions and exact theorem
Start sites 0,…,N with independent fair binary bits. Choose any positive static probabilities p_j for j=1,…,N summing to one. At each attempt pick site j independently with p_j and update (x_{j−1},x_j) to (x_{j−1} XOR x_j,0), stopping when positive sites are zero. Let T count the actual state changes, not all attempts. Set a_j=1/p_j (common scaling irrelevant). Let F_K(N,R) be the infimum of E T over such probabilities having at most K distinct levels and ratio maximum/minimum at most R≥1. Fix integer K≥2 independently of N, b=N^{1/(2K)}, and
C_K = [2K/((2K+1)√π)] [(2K)!/2^K]^{1/(2K)}.

**Theorem 1.1 (Quantitative critical-window gap).** For fixed integer K≥2, the static positive probability model with independent fair binary starts and actual-change objective F_K defined above, and a sequence R_N≥1 with R_N≤(c+o(1))N^{1−1/K}, for fixed c∈(0,∞), we have
liminf F_K(N,R_N)/(Nb) ≥ [C_K+√(C_K²+4/(9πc))]/2.
In particular this is strictly above C_K. If R_N=o(N^{1−1/K}), then F_K(N,R_N)/(Nb)→∞. Neither statement gives an exact positive-multiple limit or a matching construction.

## Audit of supplier estimates
For i≤j let V_{ij}=Σ_{r=i}^j a_r², S_i=Σ_{j=i}^N a_j/√V_{ij}, A=Σ_i S_i. The interval formula in #480 states E T=Σ_{i≤j}D_{ij}, where D_{ij}=(a_j/π)∫_0^∞∏_{r=i}^j(1+a_r²t²)^{-1}dt. Its lower bound D_{ij}≥a_j/(2√(π V_{ij})) follows from 1+x≤exp x and the Gaussian integral. Thus E T≥A/(2√π). The reverse upper bound D_{ij}≤a_j/(2√V_{ij}) follows by expanding the product denominator, though not needed here. The two-label recurrence in #480 is consistent with inverse rates: when two labels occupy x<y, the first selected one has probabilities a_y/(a_x+a_y) and a_x/(a_x+a_y), respectively; boundary labels crossed separately if left already crossed, not if coalesced. The independent fair initial bits make each nonempty label move an actual configuration change with probability 1/2 conditional on the site sequence. This yields precisely the objective for ACTUAL changes, not attempt count.

In row i, count each level that equals or exceeds the preceding running maximum as a record, including ties. For exact ordered levels 1,…,K write t_j(i) for the record count of level j, Q_i=Σ_j√t_j(i), and w_i=N−i+1−Σ_j t_j(i) for nonrecords. The row vectors are nonzero and distinct: for i<i', consider the highest level in [i,i'); its records in row i' all survive, while at least one added record of that same level occurs in the prefix. This proof works also for grouped contiguous classes of levels.

Single-class estimate: let l be its last record and A_class the largest weight in that class. All weights through l are ≤A_class, so Σ_{k=i}^l a_k≥V_{il}/A_class. With each record weight ≥A_class/H for a within-class ratio H≥1, S_i≥√V_{il}/A_class≥√t_j(i)/H. For exact levels use H=1. In particular all sqrt counts are ≤S_i, and √V_{iN}≤a_max S_i by the same inequality over the full row.

Re-derive (2) of #485: if there are K exact levels, let ρ>1 be the minimum consecutive ratio, and let R bound overall weight spread. Partition row i into segments starting whenever running maximum increases. Within a segment with maximum M, put u_j=V_{ij}/M² and x_j=(a_j/M)²≤1. Each term decomposes as
√x_j/√u_j = x_j/√u_j + (1−a_j/M) a_j/√V_{ij}.
Since u_j−u_{j−1}=x_j≤1, x_j/√u_j≥∫_{u_{j−1}}^{u_j}(v+1)^{-1/2}dv. The sum in a segment with initial and final square-root values D,E is ≥2(E−D)−2: exact integral is 2(√(E²+1)−√(D²+1)), and √(D²+1)≤D+1, √(E²+1)≥E. For first segment D=0; each later segment's initial D equals preceding E times ratio of maxima ≤E/ρ. Hence Σ(E−D)≥(1−1/ρ)Σ E≥(1−1/ρ)Q_i, since E dominates sqrt of the records in its segment. At nonrecord j, a_j/M≤1/ρ; also a_j/√V_{ij}≥a_min/(a_max S_i)≥1/(R S_i). Nonrecords number w_i, records give zero unused term. At most K segments. Therefore
S_i≥(1−1/ρ)(2Q_i+w_i/(R S_i))−2K.  (supplier inequality)
This remains a valid lower bound if R is an allowed bound larger than actual spread.

## Aggregate finite inequality
**Lemma 2.1 (All-suffix Cauchy penalty).** In the above row model let A=Σ_i S_i, w_i count nonrecords and R bound maximum/minimum inverse-rate ratio. Then Σ_i w_i/(R S_i)≥[(2/3)N^{3/2}−√K A]_+²/(R A).

Since Σ_j t_j(i)≤K S_i² and N−i+1=w_i+Σ_j t_j(i), we have
√(N−i+1) ≤ √w_i+√K S_i.
Summing and integrating the increasing function √x on [0,N] gives
Σ_i√w_i ≥ (2/3)N^{3/2}−√K A.
All terms are nonnegative. The Cauchy–Schwarz inequality on sequences √(w_i/S_i) and √S_i applies because S_i≥1, and yields
Σ_i w_i/(R S_i) ≥ [Σ_i√w_i]²/(R A)
≥ {[(2/3)N^{3/2}−√K A]_+}²/(R A).
Thus summing the supplier inequality leaves the explicit finite structural bound
A ≥ (1−1/ρ){2Σ_i Q_i + [(2/3)N^{3/2}−√K A]_+²/(R A)} − 2KN.
This is stronger than merely retaining the contribution of a positive fraction of short rows, and uses only the existing record statistics.

## Passage to the critical window
It suffices to treat a subsequence along which F_K(N,R_N)/(Nb) has finite liminf; select schedules within one unit of infimum, possible since admissible schedules nonempty (uniform rates). Then A≤2√π E T=O(Nb). The separation lemma follows from the above grouped estimate: for d classes with maximum within-class ratio H fixed, S_i≤u implies each record count≤H²u²; the distinct vectors imply at most (1+H²u²)^d such rows. For u=H^{-1}√((N/2)^{1/d}−1), at least half the rows have S_i greater than u; hence A=Ω_{H,d}(N^{1+1/(2d)}). If fewer than K exact levels occur infinitely often, take a further subsequence with a fixed d<K, H=1; or if some consecutive level ratio remains bounded on a further subsequence, group the pair with H bounded, giving d=K−1. Either contradicts A=O(Nb). Therefore eventually exactly K distinct levels and ρ→∞ on the bounded-cost subsequence.

For completeness the lattice constant is obtained from the orthant set {x≥0: Σ_j√x_j≤z}, whose volume is v_K z^{2K}, v_K=2^K/(2K)!. Substitute x_j=y_j², so Jacobian 2^K ∏y_j and integrate the simplex (Dirichlet integral of integer exponents, or repeated polynomial integration). The cost Q increases by ≤K on a half-open unit cube anchored at a nonnegative integer vector; every point at cost≤z floors to an anchor of cost≤z. Hence number of lattice points of cost≤z (including zero) is ≥v_K z^{2K} and ≤v_K(z+K)^{2K}. The s-th cheapest nonzero lattice vector has cost bounded below by ((s+1)/v_K)^{1/(2K)}−K and above by ((s+1)/v_K)^{1/(2K)}. Summing yields Σ_i Q_i≥Σ_{s=1}^N cheapest_nonzero_cost_s = v_K^{-1/(2K)}[2K/(2K+1)] N b + O_K(N)=√π C_K N b+O_K(N). Only the lower estimate is used.

Write u_N=A/(Nb). Boundedness was shown; the record term alone yields liminf u_N≥2√π C_K>0. Along any further subsequential limit u>0, b/√N=N^{1/(2K)−1/2}→0. Then the normalized nonrecord term is
[(2/3)N^{3/2}−√K A]_+²/(R_N A Nb)
= [2/3−√K u_N b/√N]_+² /[(R_N b²/N)u_N].
By R_N b²/N≤c+o(1), its lower limit is at least 4/(9cu). The normalized additive −2KN error tends to zero, and 1−1/ρ→1. The finite inequality gives
u≥2√π C_K+4/(9cu).
Set y=u/(2√π); y≥C_K+1/(9π c y). The positive root is y≥[C_K+√(C_K²+4/(9πc))]/2. Since E T/(Nb)≥u_N/(2√π) and schedules within one unit of infimum, the same lower limit holds for F_K. This subsequence proof is valid even if actual R_N b²/N has no limit. In the subcritical case R_N b²/N→0, the same normalized term diverges along a bounded-cost subsequence, contradiction, so normalized infimum tends to infinity. K fixed and ≥2 is essential to b/√N→0. For K=1 use #485, no new strict gap claim.

For K=2, C_2=4·6^{1/4}/(5√π)≈0.70640353395885. Evaluating the exact positive-root expression at c=0.1,1,10 gives approximately 1.04488749,0.753350806,0.711375279. These decimal evaluations are merely illustrations of the proved lower bound, not exact candidate limits.

## Independent exact finite replay
Code uses BigInt integer square-root enclosures with D=10^12; it compares lower/upper fixed-denominator bounds in the conservative direction, without floating tolerance. The supplier row inequality, all single-class bounds, suffix inequality, and Cauchy aggregate bound (both with exact sum of sqrt w and integral numerator) pass across 12,430 panels and 66,114 rows. Includes exhaustive short words over 2–4 geometric levels of ratios 2,3,7,25, additional nongeometric integer weights, and 12 long low-record block examples. 12,430 aggregate checks pass, with 3 positive universal Cauchy numerators (others yield a trivial zero from truncation); checks with sqrt w still exercise nonzero penalties. Finite replay confirms inequalities only; it cannot certify general asymptotic statements. No proof of matching upper bound or exact critical limit. Reproduce with Node from the experiments repository root using [the exact committed replay](https://github.com/the-omega-institute/trureturing-experiments/blob/e525b3cb10c11e4d0b13345a2283af9ab8bc7946/experiments/parity-rate-critical-window/replay.js). Literature status: repo-derived; historical priority unasserted.

## 追加锚（本行以下为增补区）
