# Complete uniform t=1 separation of actual exact three-level reciprocal CP-gap class

Dec30 2026. Preregistered dec30-rt-three-level-mixed-adjacent-limit-prereg.md. Uses protected source-theories #1724 singleton exact three-level, #1730 large-radius exclusion a≥7/3, #1684 heterogeneity a>501/500, #1599/#1632/#1637 actual reciprocal and adjacent strict outer-four contact, #1634 m≥7, and preceding new near-unit high-count/angular-separation/t-gap-a≥2 proofs (exact file stems dec30-rt-three-level-near-unit-high-count, dec30-rt-three-level-near-unit-angular-separation, dec30-rt-three-level-a2-near-unit-exclusion). Exact characteristic-zero polynomial certificate analogous to prior #1676 two-level method, but does not assume two radial levels. No finite-t entire three-level closure or unrestricted RT.

## Statement

For the actual finite positive-price reciprocal rank-two PSD no-both-active ordinary CP-rank-gap recovery row with positive-price zero and pair-only zero contacts, exactly three distinct nonzero normalized squared radii {1/a,1,a}, there exists absolute η>0 such that δ=1−t≥η. That is, no sequence of such rows approaches t=1. The proof yields no explicit η and no claim some row exists at finite t. Together earlier finite carrier and singleton results this removes near-unit escape throughout the exact three-level class.

## 1. Universal exact limiting invariant for adjacent reciprocal endpoints

Suppose sequence δ_j→0. Prior proofs reduce a_j∈(501/500,2) eventually and all projective axes uniformly separated by α>0. By fixed-level finite carrier (#1694) choose subsequence with fixed m≥7, cyclic labels and level types (also possible to select just four mixed transitions and use extra gap bound). All signed rays singleton. Actual nonzero cyclic gaps strictly less π/2 by #1637 and antipodal symmetry, so every actual adjacent pair has acute positive gain forcing actual outer four distinct-ray atom, all strict internal gains, by actual #1637; its antipodal opposite pair is also adjacent, with its own outer atom. These are mandatory actual supports, not abstract feasible Gram. There are at least four mixed unit/nonunit cyclic transitions, since the unit/nonunit binary cyclic pattern has period m, both types present, at least two transitions per half. We prove EVERY such transition has angular gap tending to π/2; sum with other positively separated gaps then impossible.

For one chosen mixed transition use its high/unit endpoint orientation (if original is low/unit, take its antipodal pair). Along subsequence a_j→a∈[501/500,2], minor γ_j→γ∈[α,π/2]. The opposite low/unit endpoint has same γ. All normalized feature coordinates uniformly bounded by √(7/3). Choose both actual outer atom supports and extract common subsequence with fixed middle squared-radius types and converging feature coordinates, rotating each atom's endpoint-sum direction horizontal and reversing/reflection as necessary to place endpoints A=(p,−u), B=(q,u), middles X=(x,v),Y=(y,−w), where p+q=P>0. No assertion positive limiting atom weights. In each limit let endpoint squared norms D,E and dot d. At high/unit D=a,E=1,d=√a cosγ, at low/unit D'=1/a,E'=1,d'=d/a by reciprocity and angle equality. Thus 0≤d≤1 because actual unit signs both present and normalized high dot unit bounded above by1 via opposite floor.

Exact ordered normalized triangle ℓ_AB=ℓ_AX+ℓ_XB+(δ/t)ℓ_AXℓ_XB in limit additive, where ℓ=1+dot, gives
 x=y=(d−1)/P, P²=D+E+2d, u²=U=(DE−d²)/P².
The limit ordered middle triangle gives ℓ_XY=ℓ_AY−ℓ_AX=u(v+w), hence
 (v+u)(w+u)=1+x²+u²=:K=(D+1)(E+1)/P²>0.
These identities follow by direct expansion; no sign assumption on v,w is needed. Writing middle squared norms B,C and b=B+1,c=C+1, let T=v+u. Then
 T²−2u T+(K−b)=0,
 K²−2u K T+(K−c)T²=0.
Indeed v²=B−x², w²=C−x² and (v+u)(w+u)=K. Substituting the first into the second yields 2u c T=K(b+c)−bc. Multiplying the first by (2u c)² and substituting this identity (no division) gives exact necessary quadratic
  [K(b+c)−bc]²=4UbcK.
Thus it remains valid even endpoint orthogonality, vanishing leading coefficients or degenerate limiting support weights. K is invariant for reciprocal endpoints since P′²=P²/(DE), (D′+1)(E′+1)=(D+1)(E+1)/(DE); U′=U/(DE)=U/a. Therefore simultaneous high/unit and low/unit outer atoms obey same K in [2(a+1)/(a+3),2] (d∈[0,1]), with quadratic right side scaled by 1/a for low/unit. For high/unit D=a,E=1,
 4UK=−(a−1)²K²/[2(a+1)]+2(a+1)K−2(a+1).
This follows by eliminating d=(a+1)(2/K−1)/2 from U=(a−d²)/P².

## 2. Exact integer polynomial family and finite resultant census

There are six unordered middle squared-radius types HH,HU,HL,UU,UL,LL, high=a,unit=1,low=1/a. Let btilde=a b,c̃=a c, each chosen among (a(a+1),2a,a+1), and define bc̃=btilde·c̃, ṽ=a(btilde+c̃). Clearing denominators in the limiting quadratic yields integer polynomial in (a,K)
 P_{type,e}=2 a^e(a+1)(ṽ K−bc̃)² + a² bc̃[(a−1)²K²−4(a+1)²K+4(a+1)²],
where e=0 for high/unit and e=1 for low/unit. No spurious division by a or a+1 (a>1), or K (K>0). For any actual limiting mixed transition one of 36 high/low type pairs shares a finite common K.

For quadratic coefficient rows (A,B,C),(D,E,F), exact necessary resultant
 R=(AF−CD)²−(AE−BD)(BF−CE)=0.
This identity also remains necessary for a finite common root even when leading coefficient vanishes (can check by substituting common root), no assumption actual algebraic degree2 after specialization. The exact integer polynomial implementation in companion constructs all36 resultants using only convolution/addition of integer coefficient arrays. For each nonzero R strip all factors a,a−1,a+1 (they have no root in the closed legal interval); divide remaining coefficients by positive gcd. The matrix of residual degrees is (row/column order HH,HU,HL,UU,UL,LL; * identically zero):
 2 5 3 5 3 2
 5 0 3 3 0 3
 4 5 0 2 3 3
 6 2 2 0 3 5
 5 * 5 2 0 5
 6 5 4 6 5 2.
Exact Sturm root counts on closed [501/500,2]:
 0 0 0 0 1 0
 0 0 0 0 0 0
 0 0 0 0 0 0
 0 0 0 0 0 0
 0 * 0 0 0 0
 0 0 0 0 1 0.
All 35 nonzero residuals have nonzero values at BOTH endpoints (70 exact checks). Sturm implementation uses primitive positive-gcd normalization and pseudo-remainder r←|lc_b|r−sgn(lc_b)lc_r a^k b at each long-division step; every update positive rescales exact Euclidean remainder, with degree strictly decreasing. Negate final remainder for next Sturm polynomial; derivative initialized exactly; signs at rational n/d evaluated by integer homogeneous Horner. Thus genuine characteristic-zero Sturm theorem; no floating arithmetic, no approximation or unproven genericity assertion. Both root-containing residuals have exact one root in (19/10,2) by the same Sturm checks and nonzero 19/10 values. Their signed polynomials are:
 HH/UL: 25a³+17a²−81a−81;
 LL/UL: 16a⁵−16a⁴−31a³+a²+7a−1.
Every zero/nonzero and coefficient identity is executable in the small exact replay; table is finite algebraic certificate, not sampled real feasibility.

## 3. Both isolated candidates violate radial floor

For either of those two pairs, common root K must equal (CD−AF)/(AE−BD). Exact coefficient identities in replay give
 HH/UL: K=5(a+3)(a+1)²/[2(13a²+21a+6)];
 LL/UL: K=(a+1)²(8a²−3a−1)/[2a(3a³+7a²−2)].
No division at zero: exact denominator factors AE−BD are 16a⁷(a−1)(a+1)^4(6+21a+13a²) and 16a⁴(a−1)(a+1)^4(−2+7a²+3a³) respectively, strictly positive for a>1. For both candidate roots 19/10<a<2, K<2(a+1)/(a+3) exactly: for first this comparison equivalent
 −5a³+17a²+9a−21>0,
 bounded below by −40+17(19/10)²+9(19/10)−21>0. For second equivalent
 4a⁴−a³−11a²+5a+3>0,
 bounded below by 4(19/10)^4−8−44+5(19/10)+3>0. Both impossible since radial support requires d≤1, i.e. K≥2(a+1)/(a+3).

## 4. Sole common component gives orthogonal mixed gap

UL/HU is the sole identically-zero resultant. The actual two quadratics are exact common polynomial
 Q=(a²+6a+1)K²−4(a²+4a+1)K+4(a+1)²
times respectively 2a²(a+1)² and 2a⁴(a+1)², neither zero in legal range. Its two roots are K=2 and K=2(a+1)²/(a²+6a+1), by direct substitution/factorization and nonzero leading coefficient. Latter yields d=2a/(a+1)>1, illegal. Hence ONLY possible mixed adjacent limit K=2, d=0. As a>1, d=√a cosγ implies γ=π/2.

## 5. Cyclic contradiction and uniform conclusion

Each chosen limiting mixed transition must obey preceding exact exclusion regardless of middle order/types. We can choose four distinct mixed gaps in constant finite level pattern and simultaneous subsequences for their finitely many atoms. All those four gaps then tend to π/2. There are 2m≥14 total gaps and all projective axes uniformly separated by α>0 near t=1, hence every other consecutive signed gap ≥α (their acute adjacent angle is their projective distance). In particular one additional gap ≥α, contradicting total full-circle sum2π after taking limit. This forbids sequence δ→0 in entire stated exact-three-level class. Existence of uniform absolute η>0 follows by contradiction (otherwise choose δ<1/j). The proof relies on prior near-unit high/ angular separation / a≥2 exclusions, not numerical scans. No actual finite-t gap closure or arbitrary RT assertion.

Companion `dec30-rt-three-level-mixed-adjacent-limit-replay.js` exact hosted PASS36 resultant panels,2 isolated roots,70 endpoints,2 Sturm isolations,10 coefficient/root identities, all strict rational illegal K comparisons. This verifies the entire finite characteristic-zero residual census, not actual row realization or local floating optimization.
