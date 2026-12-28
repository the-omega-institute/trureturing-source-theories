# RT price-spread and Schmidt-deficiency bound: exact single-contact criterion beyond gauge symmetry

Dec 29 2026. Complete written theorem following general pair-only criterion #1463, saturated-face classification #1454 and joint full-support/count #1464. Actual physical incidence costs and tight moment identities from protected IncidenceRecoveryCone f3fdd5832553773cfcb2c706204994a12571ebd5, PPTIncidenceDual fa2fcd289ca960860d28445f9e69217b94f51711 and established strong finite product-law dual. This applies without diagonal saturation or diagonal symmetrizability.

## General optimal-row comparison

Fix any feasible globally optimal finite allocation at loss 0<t<1, and any exact maximizing finite product-law dual with its shared source prices π≥0 and row moments L,N. Restrict one law-active row to I+ of positively priced labels. The general common-support result identifies all positively weighted tight products inside I+: zero-priced columns of N vanish by price domination and tight positive M yields common support, so moments outside zero. Every positive-priced source incidence has positive diagonal moment since Bii=Mii−t≥1−t>0; consequently every row containing at least one positively priced source is law-active, and rows without any have zero law weight. The positive-price incidence support must be nonempty since normalized ΣN=1. Thus Lii=Nii=π_i n_i min(n_i,k). All quantities below on I+, with fixed price pattern.

Let W_i=π_i/n_i>0, d_i=min(n_i,k)/k∈(0,1] and define the positive rank-one cap product
 Nbar_ij=k n_i n_j W_j,
 Lbar_ij=k n_i n_j √(W_i W_j).
These are actual unnormalized moments of a product with y_i²=n_i and x_i²=k n_i W_i (z_i=√k n_i√W_i), not an arbitrary synthetic matrix. Consequently full gate implies Σ Mij Nbar_ij ≥ Σ Lbar_ij on that row. Actual moment N satisfies N_ij≤Nbar_ij (offdiag via route price, diagonal Nii=d_i Nbar_ii). On active offdiagonal B_ij>0 equality holds, so ΔN=Nbar−N has ΔN_ij≥0 and for i≠j can be nonzero ONLY if Mij=t. Diagonal ΔNii=(1−d_i)Nbar_ii. Tight row law gives Σ Mij N_ij=Σ L_ij; thus
 Σ Mij ΔNij≥Σ ΔLij, where ΔL=Lbar−L.
Cauchy on CP product factors gives Lij≤√(Nij Nji). Weighted AM-GM gives
 Lij ≤ [√(W_i/W_j) Nij + √(W_j/W_i) Nji]/2
and RHS using bar N instead equals Lbar_ij (since both scaled terms Lbar_ij). Thus ΔL≥0 and
 ΔLij ≥ [√(W_i/W_j) ΔNij + √(W_j/W_i) ΔNji]/2.
For diagonal ΔLii=ΔNii exactly. Summing over ordered pairs and swapping indices yields the exact general inequality
 Σ_{i≠j} (√(W_i/W_j)−t) ΔNij
 ≤ D_def := Σ_i (Mii−1)(1−d_i) Nbar_ii.
The right is nonnegative Schmidt-deficiency budget weighted by actual diagonal slack and price. No symmetrizability, saturation or bounded support assumptions. This is a deterministic certificate constraint on any maximizing law.

## Exact one-contact theorem under moderate prices and zero deficiency budget

Assume max W/min W≤1/t². Then every offdiag coefficient √(W_i/W_j)−t≥0. If D_def=0, all inequality steps above are equalities. Every deficit ΔNij>0 would require √(W_i/W_j)=t exactly. Since 0<t<1, reverse coefficient √(W_j/W_i)=1/t>t, so ΔNji=0. But equality in the summed weighted AM-GM requires equality for each pair individually (all nonnegative slack terms), hence √(W_i/W_j) Nij=√(W_j/W_i) Nji. The bar entries satisfy same scaled equality; thus normalized deficits coincide ΔNij/Nbar_ij=ΔNji/Nbar_ji, contradiction. Therefore all offdiagonal deficits zero, and all offdiag ΔL zero by same equality. If at least two priced labels, PSD L Cauchy forces d_i d_j≥1 because L_ij=Lbar_ij and Lii=d_i Lbar_ii, hence every d_i=1. Consequently diagonal deficits also vanish, N=Nbar, L=Lbar. This rank-one product attains true tightness (aggregate energy equality) and exactly reproduces complete moments and price domination. Its unnormalized mass equals original row mass ΣN, so replacing row's law by one normalized product with corresponding weight preserves global total normalization and source caps/prices. Singleton row (one priced label) trivially one actual product, even deficient d because any true contact supported on one label is unique normalized pair; no offdiag argument needed.

In particular all full-Schmidt-rank positive priced labels (d_i=1) give D_def=0 without any assumption on diagonal Mii or symmetrizability. Therefore whenever the positive normalized price spread max W/min W≤1/t², EVERY exact maximizing law on that row can be compressed to one actual tight product contact preserving full L,N. More strongly any such law's moments already equal that single cap product. Exact threshold inclusive, not merely strict. This is a new sufficient single-contact condition applying to nonsymmetrizable unsaturated rows as well. It gives a necessary spread >1/t² for a full-rank row whose fixed maximizing price pattern needs multiple contacts. Does not assert every larger spread requires multiple; nor that a globally optimal row with one price pattern requiring multiple cannot admit other optimal price assignments.

Also if any positively priced label is deficient but its diagonal saturated Mii=1 (and all other deficient labels likewise), D_def=0. For at least two positively priced labels this forces W spread strictly >1/t², else PSD Cauchy contradiction with d<1. Extends saturated-face separation without requiring all diagonal entries saturated. For strict moderate spread with D_def>0, quantitative total offdiag deficit bound
 Σ_{i≠j} ΔNij ≤ D_def / (√(min W/max W)−t)
when denominator >0. This is exact real inequality, not asymptotic rate; if threshold equality denominator zero no claim.

## Sharpness for fixed price patterns and actual nonsymmetrizable example

The threshold cannot be increased as a universally sufficient condition for preserving a FIXED full-rank maximizing price pattern. Use actual single row k=1,n=(1,1), arbitrary t close1 (e.g. 9/10). Mdiag=1, M12=1/t, M21=t; full gate exact square, rational caps (1−t,1−t+1/t−t)<1. Choose W1/W2 strictly above 1/t² but arbitrarily close (rational positive). Exact diagonal moments Nii=W_i, required active N12=W2, reverse N21=W2/t²<W1; L12=W2/t. Normalized comparison matrix PSD strict since offdiag correlation √(W2/W1)/t<1, exact two-contact certificate: one pair factor and one singleton (rank2 L); all prices correct and total caps tight so full optimum. Any maximizing law with these prices up to scaling has same moment entries and therefore rank2, needs ≥2. An alternate law with only source1 priced may attain optimum (singleton), so this is deliberately sharpness of fixed-price compression criterion, not necessity of two for unrestricted price choice. Two-row examples #1446 separately establish all-price support forcing.

Example outside symmetrization and saturation in moderate price regime: use cyclic 3×3 Mdiag=2, forward b∈(0,1), reverse c=1−b,b≠1/2, with n_i=k=1, uniform price W. This matrix feasible by convexity of row gate and classical extreme cyclic ratio inequality Σ1/(2+a)≤1 for abc=1, boundary continuity. Uniform product tight since row/column sums3. However its literal remaining caps at small t may exceed1; it illustrates geometry, not a strict physical cap example. A strict actual cap example is the generalized Choi base Mdiag=1+a, forward b=1/D, reverse c=r²/D with r close1 and t=c (minimum entry), n_i=k=1, uniform W; gate by #1460 elementary identity; uniform contact gives N=L=J and exact prices for all routes, caps each Σ_i(Mij−t)=3−3t∈(0,1) for r sufficiently close1 (r=.99 suffices). M nonsymmetrizable whenever b≠c because cyclic gain ratios inconsistent; Mii>1. This shows theorem nonvacuous outside both earlier hypotheses.

Fully rigorous written theorem, independent mathematical audit PASS. No PR yet and not unrestricted RT. 

Author exact Fraction replay EXIT0: 250 actual moderate-price single-contact optima,100 inclusive-threshold instances,100 arbitrarily close larger-spread fixed-price rank-two instances,41 strict rational-cap nonsymmetrizable unsaturated full-rank cyclic Choi optima,20 positive mixed-rank deficiency-budget pair optima (actual n=(1,1),k=2, both diagonals above1, exact binary equality), 7,659 exact full moment/price/AM-GM comparisons and dual reward identities. Every test verifies general deficiency-budget inequality. Source step is independent universal proof, not sampled feasibility; gate of each example follows exact pair/gauge/Choi identity as appropriate. Author price-spread replay in companion experiments. Independent mathematical audit PASS.


## Stronger full-rank exact stationary-price iff (no spread restriction)

For full ranks d_i=1 on the fixed positive-priced support of a known optimal row, define cap product weighted flow Fbar_ij=Mij Nbar_ij. Then the following are equivalent:
 (1) its optimizing price pattern can be certified by one true product contact on that row, preserving full moments;
 (2) N=Nbar and L=Lbar for any maximizing law with this pattern;
 (3) Fbar is balanced, meaning Σ_j Fbar_ij=Σ_j Fbar_ji for every i.
Necessity of (3) if one product certificate with these prices: actual diagonal equality Nii=Nbar_ii, rank-one N of a single nonnegative product makes Nij Nji=Nii Njj=Nbar_ij Nbar_ji. Both entries bounded by bar, all bar positive, so both equal bar. Then Lij=√(Nij Nji)=Lbar and tight product derivative balance as in stationary-flow #1459 gives Fbar balanced.

Conversely (3), actual F=M∘N balanced because each tight product contribution balanced (derivatives in positive x,y give F row/column sums equal Z z; zero support contributes zero). Full-rank ΔN diagonal zero and only nonzero at Mij=t, hence Fbar−F=t ΔN. Thus ΔN is balanced. For any nonnegative balanced matrix D0,
 Σ_ij √(W_i/W_j) D0_ij ≥Σ_ij D0_ij.
Indeed exp(v)≥1+v with v=(log W_i−log W_j)/2, then the weighted linear term sums to 1/2 Σ_i log W_i (rowSum_i−colSum_i)=0. Applies to ΔN. Zero deficiency budget inequality from main proof gives t Σ ΔN≥Σ√ratio ΔN≥Σ ΔN. Since t<1, ΔN=0 and hence ΔL=0 by tight energy comparison. Cap product itself is true tight, reproduces both moments and global price normalization exactly. This proves all equivalences. Importantly balance condition is a linear stationary-price test:
 Σ_j Mij n_j W_j = W_i Σ_j Mji n_j   for each i.
No assumption on M symmetry, saturated diagonal, or price spread. For a fixed nonempty positive support, this system has unique strictly positive ray up to scale: define A_ij=n_i n_j Mij>0 on support, Q=A−diag(column sums of A), then column sums of Q zero, positive offdiagonal. Choose scalar c larger than largest magnitude of negative diagonal, P=I+Q/c positive column-stochastic; Perron-Frobenius gives unique positive eigenvector at eigenvalue1, equivalent QW=0. Singleton obvious. Thus at a known optimum, a fixed full-rank optimizing price pattern admits one contact iff it matches this row-specific stationary ray. Prior moderate price condition is sufficient and now entails exact stationarity automatically.

This yields an exact global linear-compatibility criterion for ONE contact on every law-active row at full ranks. For a given feasible allocation and chosen positive price supports (all labels full ranks on those supports), solve each row's stationary ray, and require common shared source prices π_i=n_{row,i} W_{row,i} up to positive row scales. On each actual active incidence component compatibility is equivalently the product of ray ratios around every source/row incidence cycle equals 1; proof by propagating row price scales on a spanning tree and checking non-tree edges, using positivity. Also require exact scalar cap-product energy Σ M Nbar=ΣLbar on each active row (cannot be omitted for a merely feasible allocation), no active route from a positive source into zero-priced destination, and saturated caps at positively priced sources. These conditions sufficient by direct normalized one-product dual construction: price domination exact on all positive-priced routes (full rank), zeros elsewhere, true tightness by scalar test and feasibility, cap slack, normalize total. Necessity for any maximizing one-contact-per-row law follows above. For known optimum and already-maximizing price vector, scalar test follows automatically from stationarity; but stationary arbitrary price vector alone need not be maximizing. If supports variable, may enumerate candidate positive subsets; no polynomial complexity claim. Thus in all-positive full-rank case exact decision reduces to row stationary linear algebra, finite cycle compatibility and scalar tests, no arbitrary contact search.

## General stationary/entropy deficiency refinement

For mixed ranks d_i≤1, ΔNii=(1−d_i)Nbar_ii and MiiΔNii on loops; offdiag ΔF_ij=t ΔNij. Loop entries have no divergence, and actual F balanced, hence
 div(ΔN)_i=(1/t) div(Fbar)_i
where div is row sum minus column sum. Using exp inequality in the same weighted deficit bound yields
 (1−t)Σ_{i≠j} ΔNij + (1/(2t))Σ_i log(W_i) div(Fbar)_i ≤ D_def,
where D_def is exact Schmidt defect budget in main theorem. This is a valid exact entropy/price imbalance inequality, no approximations. In particular if D_def=0 and Σ_i log W_i div(Fbar)_i≥0, all offdiag deficit zero. Equality in energy comparison then forces all offdiag L=Lbar. If at least two priced labels, PSD Cauchy forces all d_i=1 and single full contact; singleton trivial. If Fbar balanced and any deficient d_i<1, the budget must pay deficit or row cannot be maximizing under zero budget. This generalizes moderate price criterion but does not assert all mixed-rank rows compress to one. Objective term scale invariant under W common scaling because Σ div=0.

## Necessary price spread upper for full-rank single contact

If full-rank single contact exists, its bar product x_i²=k n_i W_i,y_i²=n_i is tight. Set A=Σ n_i,B=Σ n_i√W_i,C=Σ n_i W_i. Interior derivatives of Q at this positive product yield
 Σ_j Mij n_j W_j=B√W_i,
 Σ_j Mji n_j=B/√W_i.
Since Mij≥t, first implies √W_i≥t C/B, second implies √W_i≤B/(t A). Hence
 √(max W/min W)≤ B²/(t² AC)≤1/t²
by Cauchy B²≤AC. Thus W spread≤t^{-4} is necessary for a full-rank one-contact maximizing price pattern; if spread larger, definitely multiple contacts required. Earlier inclusive t^{-2} bound sufficient, exact stationarity iff decides remaining range. This is a stronger quantitative restriction than no upper bound. No claim spread-only iff across the interval; linear stationary test is exact.

This supplement is a complete independent algebraic argument; mathematical audit PASS at writing. No duplicate remote PR; combine with original price-spread theorem only after review.

Stationary iff genuinely stronger than moderate price spread: actual n=(1,1,1),k=1, rational r near1, z=(1,r,r²), W=z², β=(1+r²)/r, v=(1,−β,1) orthogonal z, η=(1−r)/(β+r)>0, S=J+η vvᵀ, Mij=(z_i/z_j) Sij, t=r²(1+η)=r(1−ηβ)>r². All M≥t; full PSD gauge gate and cap product x_i²=W_i,y_i²=1 tight since z=v-orthogonal. Fbar balanced, strict rational caps close to zero; W spread=r^-4>t^-2, hence stationary iff applies where moderate spread fails. Author exact replay EXIT0 140 such actual rows r=1−1/d,d40..179,100 nonstationary fixed-price rank2 rows,500 arbitrary balanced positive cycle flow algebra panels/16,224 cycle arcs, exact derivative price upper and weighted balance inequalities. Author stationary replay in companion experiments. Independent mathematical audit PASS.

Separate independent exact replay PASS: independently verified 140 actual beyond-spread stationary fixtures (1,260 floor,1,260 derivative/balance,420 caps,140 exact PF rank/nullspace,140 price-spread,140 dual energy identities), and 490 arbitrary balanced cycle controls with13,814 cycle arcs. Both author replays and independent replay in [experiments #4067](https://github.com/the-omega-institute/trureturing-experiments/pull/4067), exact head 842e24382755172f44b1711f0a67ad6bebe2d2bf. Full mathematical audit PASS, including exact iff, normalization, threshold equality and entropy sign.
