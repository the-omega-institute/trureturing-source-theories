# Exact universal positive-box Farey spectrum: determinant bounds 36–55

## Theorem
For each integer b with 36≤b≤55, a positive integer scale m works for every strictly positive own-lattice capped box whose largest absolute full row minor is ≤b if and only if (1/m)ℤ meets every closed adjacent Farey interval of order b. This extends the exact spectrum through 35 in DAG_FAREY_SCALE_SPECTRUM_35.md (source blob bb88a8ed6a97faf74a3bb11ca4b4487353420f06), using the same theorem's actual categorical cactus witnesses for necessity and no new assumptions on rank or nullity. There is no exact fixed-period boundary classification or claim above b=55.

## Finite certificate
The geometric reduction, including actual primitive facet descent, the determinant bound 2^j≤b for terminal dimension j and the exact vertex denominator envelope, remains identical to that manuscript. Each vertex denominator is a divisor of f lcm(c_1,...,c_j), where c_i≥2 and f∏c_i≤b. For each j≥2, consider every nondecreasing (j+1)-tuple (d_0,...,d_j) in the envelope independently of whether it is realized by a chamber; overenumerating only strengthens sufficiency. The case j=0 lifts integrally, and j=1 is handled by the preceding Farey criterion. If one denominator is 1 or a coprime denomination pair occurs, every Farey-accepted scale is in the relevant coin semigroup by the unimodular two-ray argument. Otherwise h=gcd(d_i), H is the exact normalized coin conductor, and the previous simplex residue argument supplies bound H if h=1, floor(Σd_i/2)+2H−1 if h=2 by reflection in the lifted fundamental parallelepiped, or Σd_i+h(H−1) if h>2. The case H=0 is included. This is a sufficient bound for every admissible m; it does not assert a simplex-specific necessary criterion.

The exact script enumerates reduced fractions by cross products, checks each pre-conductor scale with integer ceiling/floor comparisons, records the first accepted scale M_b, and computes the maximum of the sufficient bound over all nontrivial tuples. The normalized coin conductor is computed by exact dynamic programming up to (W−1)(W−2), where W=max(d_i/h); W=1 is separately zero. Memoization does not change the result. Every tuple bound is ≤M_b. Hence any accepted m, including nonmonotone pre-conductor scales and all larger m, satisfies the preceding geometric sufficiency proof. Necessity remains the exact-b categorical witness construction.

| b | First universal scale | Maximum tuple bound |
|---:|---:|---:|
| 36 | 816 | 596 |
| 37 | 840 | 596 |
| 38 | 999 | 667 |
| 39 | 1050 | 667 |
| 40 | 1080 | 742 |
| 41 | 1120 | 742 |
| 42 | 1120 | 821 |
| 43 | 1200 | 821 |
| 44 | 1333 | 904 |
| 45 | 1408 | 904 |
| 46 | 1485 | 991 |
| 47 | 1564 | 991 |
| 48 | 1645 | 1082 |
| 49 | 1656 | 1082 |
| 50 | 1813 | 1177 |
| 51 | 1900 | 1177 |
| 52 | 1974 | 1276 |
| 53 | 2080 | 1276 |
| 54 | 2173 | 1379 |
| 55 | 2184 | 1379 |

Fresh exact BigInt replay and independent nonauthor audit pass: 4,096,916 adjacent-interval comparisons, 373,540 denominator tuples, and 95,300 nontrivial simplex checks, with every value in this table reproduced. This is a written and finite-certificate result, not a Lean formalization. Companion: experiments/dag-farey-scale-spectrum-55/replay.js.
