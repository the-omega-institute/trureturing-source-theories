# Exact universal scale semigroup for two-weight parallel multiplicities and sharp parallel saturation

## Source-first scope

Actual protected source-theories dev b01550b1c9ca025429771ee5ae6343692f697b92 was inspected: DAG_POSITIVE_UNIT_ZONOTOPE.md (#1717, blob 1993f4f2143cd112c2d08dde55936dec27f42646), DAG_CIRCUIT_GRID_CONDUCTOR.md (#1726, blob d36f47a6fc31dcc96792005c15d9b74e1243f64e) and DAG_TORIC_CHAMBERS_CONDUCTOR.md (#1731, blob 98ad5b0857c1a662b19639dd858f071494ee09cb). The first proves exact universal scale reduction to the relative-interior unit zonotope; the second gives the two-coefficient criterion and series-extension invariance, the third treats repeated consecutive coefficients as sharp connected examples. Current result treats *all* multiplicities of arbitrary coprime two weights and characterizes exactly how many parallel copies remove every non-Frobenius hole. No worldwide-priority claim for elementary bounded coin arithmetic; written proof, exact independent-replayable controls. No native formalization or unrestricted higher-rank classification.

## 1. Exact all-multiplicity theorem

Use the same actual strict-positive own-lattice scale set S(D) as #1717. Let the nonzero rank-one integer imbalance list have k≥1 occurrences of magnitude a and l≥1 occurrences of magnitude b, with 1≤a≤b after dividing all magnitudes by their gcd, so gcd(a,b)=1. Signs are arbitrary. Zero columns may be ignored. If a=b then after normalization a=b=1 and the result below is trivial.

For each positive m,
  m∈S(D) iff m∈⟨a,b⟩ and k m ≥ b−gcd(b,m).
Thus only the multiplicity k of the smaller magnitude enters the extra bounded-scale obstruction; the larger multiplicity l does not. The ordinary coin semigroup includes 0 and S(D) includes 0 by convention. In particular k a≥b−1 is necessary and sufficient for S(D) to equal the ENTIRE ordinary coin semigroup. This is an exact parallel saturation threshold, not just an eventual conductor bound.

### Signs, zeros and reduction

Changing a column d to −d is equivalent for each integer cap U_i to replacing its variable x_i by U_i−x_i, and replacing the target y by y−U_i d. At scale m use z_i↦m U_i−z_i. This simultaneously preserves strict real positivity in its interval, own-lattice membership and bounded nonnegative integer feasibility. Remove zero columns: they impose no constraint and may use any integer between 0 and mU. Divide by the gcd of magnitudes, preserving precisely the intrinsic target lattice, not the ambient lattice before normalization. It suffices to use positive a,b.

Each nonzero column in the two-weight list is non-coloop because the list has at least two nonzero parallel rank-one columns. By exact #1717 the universal scale problem reduces to unit caps and all integer interior scalar targets c∈{1,…,ka+lb−1}. Every such c has strict preimage setting every coordinate c/(ka+lb). After scaling by m, aggregate counts X and Y on the respective parallel classes range *over every integer* in [0,km] and [0,lm]. This follows by greedily distributing an integer X among k boxes [0,m] (or use quotient and remainder); analogously Y. Thus m passes iff every interior c admits
  aX+bY=m c, 0≤X≤km, 0≤Y≤lm, X,Y integers.
Necessity m∈⟨a,b⟩ follows from c=1, always strictly interior because ka+lb≥2.

### Large scales

For m≥b−1, suppose m belongs to the ordinary coin semigroup. Then m c and m(ka+lb−c) are representable nonnegatively as ordinary coins. Reduce a first ordinary representation of m c to its unique least nonnegative X_0 mod b, 0≤X_0<b, by replacing (X,Y) with (X−b,Y+a) until possible; then Y_0≥0. In particular X_0≤b−1≤m≤km.

If Y_0≤lm, done. Otherwise a nonnegative coin representation (U,V) of m(ka+lb−c) gives (X_1,Y_1)=(km−U,lm−V), an integral representation of m c with X_1≤km and Y_1≤lm, not necessarily nonnegative. All integral solutions have form (X_0+bj,Y_0−aj), since gcd(a,b)=1. As Y_1<Y_0, its parameter j_1>0. Let j_* be the first integer j≥0 such that Y_0−aj≤lm. Then j_*≤j_1, hence 0≤X_0+bj_*≤X_1≤km. At the crossing Y_*=Y_0−aj_*>lm−a≥−1 because lm≥m≥b−1≥a−1. Integrality implies Y_*≥0. Done. For this scale range k m≥b−gcd(b,m) automatic, so exact formula holds, including m=b−1.

### Small scales

Assume 1≤m<b, with m in the coin semigroup. Necessarily m=qa with q positive integer and no positive b coefficient. Then aX+bY=a q c forces Y=a j, j integer, and X=q c−b j. Bounds on Y say 0≤j≤l q. Bounds on X say
  b j/q ≤ c ≤ k a + b j/q.
Thus all interior integer targets pass iff the monotone sequence of closed intervals with j=0,…,l q covers every integer c between 0 and ka+lb. Endpoints 0 and ka+lb are always included. Starts and ends increase with j, so no gap in integer coverage iff
  ceil(b(j+1)/q) ≤ floor(bj/q) + ka + 1
for every j<lq. If inequality fails the missing integer is strictly between the two overall endpoints, and no earlier or later interval covers it. Equivalently b/q+frac(bj/q)≤ka+1 for all j. Since l≥1, j ranges across at least an entire q-period. The maximum fractional part is 1−g/q with g=gcd(b,q), including g=q. Therefore precisely b−g≤ka q=km. Coprimality gives gcd(b,qa)=g. This proves both directions for small m and also a=1, where coin membership is automatic. b=1 means a=b=1, for which any target can be distributed directly.

### Sharp multiplicity threshold and consequences

If a<b, take m=a (which belongs to the ordinary semigroup). The condition is k a≥b−1 because gcd(a,b)=1. Conversely, if k a≥b−1, every positive m in the coin semigroup satisfies m≥a, hence k m≥b−1≥b−gcd(b,m). Thus equality of full semigroups is exactly at k≥ceil((b−1)/a) (and for a=b=1 it always holds). Below this threshold the scale m=a itself is missing although it is an ordinary coin scale. For a≥2, even below threshold, the eventual conductor remains (a−1)(b−1), since that is≥b−1 and the ordinary last coin gap fails at c=1. For a=1, the exact additional missing scales are m<b with k m < b−gcd(b,m); complete normality is equivalent to k≥b−1. These are exact all-scale conclusions, not asymptotic.

## 2. Actual categorical realization and rank lifts

Each signed weight can be realized on an actual alternating bipartite cycle (half-length at least max(2,|d|)) with named categorical label on |d| matching edges of the appropriate sign and default on remaining edges. Give all literal cycle vertices margin one; default-labeled bridges joining successive disjoint cycles add one at each endpoint and have fixed count one. For the normalized all-positive list and an interior c, the strict real assignment places c/(ka+lb) on positive matching edges and 1−c/(ka+lb) on negative matching edges. A signed integral assignment exists because Bezout a u+b v=1, assigning cu and cv to one a-column and one b-column, all others zero; their negative matching edges are 1 minus the respective coefficients. Both match the entire separate margins including default and bridge endpoints. For an arbitrary signed list, reflect coefficients and shift the target as in §1 before undoing the corresponding sign-oriented matching assignment. Distinct first-two endpoints identify literal cells, so no synthetic unconstrained table substituted. At scale m, cycle bounds are exactly [0,m]. Thus the necessity counterexamples and the full formula occur in actual literal connected categorical carriers and participate in the same singleton observation equality as #1717.

The column matroid of the rank-one nonzero list is connected (every two nonzero columns form a minimal circuit; signs do not matter). Using #1726 series extension, each step increases rank and column count by one, preserves the entire universal scale set and Δ, and preserves connectedness. Hence for every rank r≥1 and nullity k+l−1 the same exact family of scale semigroups occurs in connected actual categorical carriers with intrinsic Δ=b (after normalization). This does not characterize arbitrary higher-rank carriers with the same matroid, arbitrary rank-one lists with three distinct magnitudes, or arbitrary boundary caps.

## Exact verification

Untouched author hosted V8 replay checks the formula by exhaustive bounded integer aggregation for 18,840 two-weight multiplicity-scale panels, 662,016 interior targets, 75,477 missing targets, 696 sharp multiplicity tests. It also directly constructs 305 literal connected signed and strict rational categorical tables, with all 9,134 actual marginal equality/positivity comparisons passing. Exact integer arithmetic only; all integer products in the explicitly bounded replay lie well within JS safe range. This replay supports but does not replace the proof.
