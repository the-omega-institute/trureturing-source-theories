# Finite dilation mixtures of WSS determinant inequalities raise lower density above 6.127%

## Exact result and scope
Let W be the Wall–Sun–Sun primes p>5, equivalently p²|F_{p−(p/5)}. Set λ=liminf_{X→∞}|W^c∩[0,X]|/π(X). We prove
 λ ≥ 272814073841802159123368452733199370727290857389695931
       /4452577547955462737592686754497174418375039332950335977
   > 6127/100000 = 6.127%.
This is about 9.8% relative improvement over protected same-parity baseline #2094 (>5.58%) and 50% over Nishibuchi's public >4.07%. The new step is **finite multiplicative scale convolution of determinant valuation inequalities BEFORE the monotone test**, not merely a different θ,R,f for one scale. No WSS prime existence/nonexistence or Wall universal lift claim, no new public-open first-solve KPI.

## Protected and primary basis
Primary Yuta Nishibuchi, arXiv:2612.24870v2 (24 Dec 2026), https://arxiv.org/html/2612.24870v2 Thm1.2, Lemmas2.1–2.4,3.1. Credit Matsusaka/Bachmann determinant method; Sun/Williams Fibonacci quotient harmonic identities. Protected trureturing-source-theories #2082 complementary parity determinant and #2094 same-parity unconditional rank baseline: docs/develop/theory/WSS_UNCONDITIONAL_PARITY_RANK_BASELINE_DENSITY.md, blob path at commit 1e0915081a519c3c71a0c4ce410c1b0c2023b780, explicitly gives the q-kernel bound below before monotone testing, for any rational θ in [1/2,1). Exact previous replay in trureturing-experiments commit a96a7fb234d324ceb40a9a7e5bbacdd771a6e6aa, experiments/wss-unconditional-parity-rank-baseline/replay.py. Actual protected dev queried now: D5/S3/Arith/Primes/WSS/ComplementaryDeterminant.lean SHA fe6624085510943d1c3a7c04786225fcadeb572c, ComplementaryFieldRank.lean SHA 2f985dd0a57ba68b262f92afc311a1df67ab8832 (actual_field_factor_rank, actual_reduced_rank, split_rank, inert_rank), ComplementaryIntervals.lean SHA c0f01d523622b58c37a9e605cb6824268b66f4d7 (split_rank_alternating, inert_rank_alternating, scaled_rank_bound), GoldenPrimePowerMatrixPeriod.lean SHA 5b8e0e0c591fd615e699bf97bb85f92f5ba640b1. These are exact finite-field/rank/period donors, not native proofs of the analytic inequality. Books current example-primer/en/ch02-lucas.md SHA e4f61e257a32e430fdd2d5f33c9e4005daf77ea5 distinguishes the Wall–Sun–Sun existence question. No RH premise used. Targeted public searches for Nishibuchi/arXiv ID plus multiscale/dilation/scale averaging and 6% yielded no corresponding method/result, only original preprint/indexing; priority screen bounded. No remote writes.

## 1. Reused determinant inequality (all legal sizes)
For rational θ∈[1/2,1), let legal L=Nn, where θN,(1−θ)N integers and N chosen to make M N integral, M=max(5θ,10(1−θ)). From #2094 actual original and complementary integer determinants, their averaged nonzero determinant bound is
  limsup_{L→∞ legal} (1/L) ∑_{p∈W} q(p/L) log p ≤ G−B,
with the following explicit continuous nonnegative compact-support profiles (x≥0):
  o1=min(θ,x/3), e1=min(1−θ,x/10), t1=x/15;
  o2=min(θ,x/5), e2=min(1−θ,x/6), t2=2x/15;
  h_i=max(0,2(o_i+e_i)−1−t_i),
  b_i=max(0,2 max(o_i,e_i)−1−t_i),
  q=(h1+h2−b1−b2)/2, bbar=(b1+b2)/2.
Here B=∫_0^15 bbar and G=∫_0^M g, where
 g=2−1/2 max(0,min(2θ,2x/3,x−2(1−θ),2x−2θ))
    −1/2 max(0,min(2(1−θ),x/5,x−2θ))
    −1/2 max(0,min(2θ,2x/5,x−2(1−θ),2x−2θ))
    −1/2 max(0,min(2(1−θ),x/3,x−2θ)).
The bound follows exactly as previous §2 by the rank estimate H_p for WSS, unconditional B_p for all primes, contributions from two parity-swapped matrices, and PNT for the bbar subtraction. To use the displayed full summation, choose the earlier cutoff R=15: h1,b1 vanish at x≥15 and h2,b2 at x≥7.5, so q,bbar vanish past 15. Both G and B depend on θ, not on legal L. No stronger rank or denominator budget asserted here.

## 2. New finite dilation mixing lemma
Let s_0,...,s_{k−1}>0 be fixed rational scale factors and w_i≥0 rational weights with sum1. Put Q(x)=∑_i w_i q(x/s_i)/s_i. Choose base T tending through multiples of an integer D so that each L_i=s_i T is a legal original determinant size; since s_i rational this D exists and can be fixed independent of T. In our literal parameters θ=25/36 and s_i=(221/1000)^i for 0≤i≤5, N=36 suffices; choose D=36·1000^5. Then L_i=36·221^i·1000^(5−i)·k for T=Dk, so no rounding within the simultaneous determinant scales.

For each i, as T→∞ multiples of D, the previous all-size limsup bound applies on L_i:
 (1/T)∑_{p∈W} [q(p/(s_iT))/s_i] log p
 = (1/L_i)∑_{p∈W} q(p/L_i) log p.
The finitely many nonnegative weights permit limsup of the sum ≤ sum of limsups, so
 limsup_{T→∞,D|T} (1/T)∑_{p∈W} Q(p/T) log p ≤ G−B.
Each dilated kernel preserves its Lebesgue mass ∫_0^∞ q(x/s_i)dx/s_i=∫q by exact substitution, so the average does not pay multiple G budgets. It is crucial the normalization 1/s_i is retained; weights sum1. We are not claiming independent prime events across scales, using no such assumption, simply summing valid inequalities. For any finite cutoff R>0, truncation to p≤RT only lowers the nonnegative W sum.

## 3. Density conversion and base rounding at liminf
Let Θ_c(X)=∑_{p≤X,p∉W} log p. Uniformly for any prime subset, 0≤π_c(X)log X−Θ_c(X)≤∫_2^X π(t)/t dt=O(X/logX), hence by PNT liminf Θ_c(X)/X=λ. Let f:[0,R]→R_{≥0} be continuous nondecreasing PL. Choose X_j→∞ at which Θ_c(X_j)/X_j→λ, and set T_j to nearest positive multiple of D to X_j/R. This is a fixed bounded rounding error |R T_j−X_j|≤RD, no matter how large D; the two prime sums differ by O_D(log X_j), so Θ_c(R T_j)/(R T_j)→λ. The legal scales remain exact simultaneously. More generally one could round each s_i separately with fixed-size error, but no need.

Along this subsequence, Abel:
 (1/T_j) ∑_{p≤RT_j,p∉W} f(p/T_j)log p
 = f(R)Θ_c(RT_j)/T_j −∫_0^R f'(x)Θ_c(T_jx)/T_j dx.
For each ε>0, Θ_c(y)≥(λ−ε)y for y large enough. f'≥0 a.e. and bounded on finitely many intervals; the very small x<O(1/T_j) omission vanishes. Taking limsup gives ≤λ (R f(R)−∫_0^R x f'(x)dx)=λ∫f after ε→0. PNT for continuous min(f,Q) gives
 ∫_0^R min(f,Q)
 ≤ limsup [(1/T_j)∑_{p∈W,p≤RT_j}Q(p/T_j)logp + (1/T_j)∑_{p∉W,p≤RT_j} f(p/T_j)logp]
 ≤ G−B+λ∫_0^R f,
using the pointwise inequality 1_W Q+1_{W^c}f≥min(f,Q). Therefore λ≥[∫min(f,Q)+B−G]/∫f for ∫f>0.

## 4. Exact certificate
Take θ=25/36, k=6, s_i=(221/1000)^i, w_i=s_i/(∑_j s_j). Then Q(x)=Σ_i q(x/s_i)/(Σ_j s_j), all rational PL. R=14, f(x)=min(54/125, max_{0≤u≤x} Q(u)). This monotone test uses the combined kernel, not a convex combination of separately optimized density bounds. Exact integration gives
 G=51167/15552,
 B=25/96,
 H=∫min(f,Q)=2503434365536700645405155562108199370727290857389695931/736265186162936121965625000000000000000000000000000000,
 F=∫f=280689500596070272810482680104467907607327701755679/46413993958452759375000000000000000000000000000000.
The exact quotient (H+B−G)/F is the announced fraction. Subtracting 6127/100000 gives positive numerator 464747857095719106453528515749411345219745982884568921 over 445257754795546273759268675449717441837503933295033597700000. The rational certificate alone establishes the bound; numerical parameter exploration is not part of proof.

## 5. Independent source-level replay
The companion plain Python exact replay independently builds every primitive q/b breakpoint from affine crossings of direct min/max formulas, constructs g via pairwise affine line crossings, uses scaled knot union of kernels, exact running-max and cap crossings, and exact trapezoids. It verifies 711 rational quarter-interval affine checks, 55 mixed knots, 77 test/minimum knots (unreduced), 66 legal-size scale relations, and full-mass preservation. Integer/fraction operations only; no scipy/float/numerical optimizer. This replay verifies the analytic certificate's arithmetic, not an independent recomputation of the prior already-audited Fourier/harmonic determinant proof. Analytic scale mixing/PNT/Abel are written proofs, not Lean. No changes to the protected native donors are necessary.

Independent proof audit and complete exact arithmetic replay PASS using the actual protected determinant donor and primary Nishibuchi source; no WSS existence or Wall-conjecture claim.
