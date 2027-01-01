# Exact factor-width ladder of Eriksson’s credited order-five Horn matrix (same CP5 dossier)

## Statement and attribution

For the single matrix A = circ(8,5,1,1,5), the minimum widths are exactly

- real nonnegative Gram factor A=BB^T: **5**;
- positive rational weighted rational nonnegative rays A=Σ λ_j v_j v_j^T: **6**;
- ordinary rational nonnegative Gram factor A=BB^T: **9**.

Here all weights and ray coordinates in the middle item are rational; zero terms are discarded. Ordinary rational Gram factors use no separate weights. This specializes the already credited example and is not a new public-open-problem KPI, not the general rational CP conjecture, and not a claim about all order-five matrices or minimum order at rank four.

The actual example is already in Lluis Eriksson, *Disproof of the Rational Completely Positive Factorization Conjecture, Cubic-Field Galois Obstruction, and Positive Resolution for Rank at Most Three*, v2 (28 Dec 2026), Remark 4.2, pp. 10–11, PDF https://airr.science/papers/ARR-2026-3FW443B13483D80D/versions/v2/ARR-2026-3FW443B13483D80D-v2.pdf . The original paper proves unrestricted Horn rationality in Proposition 6.1(2), not square rationality; the matrix and real five-factor example are emphatically prior. Pfeffer–Samper, *The cone of 5 × 5 completely positive matrices*, DCG 71 (2024) 442–466, https://doi.org/10.1007/s00454-023-00620-y , Theorem 2.3 is the published Horn zero-support classification, and Problem 6.3 concerns square factorization in both rational senses, explicitly distinguishing the minimal widths. The project’s prior proof/replay in trureturing-source-theories PR #1943 §6 (https://github.com/the-omega-institute/trureturing-source-theories/pull/1943, head 3f0ad30604a5d66d2913abc3c3fe482385c39d93, merged 6502597bb45b376cf0ff97b2537ebfbd95b3f1f9) already excludes every five-term rational weighted factor and gives ordinary rational width ten. The new same-example refinements are exact width six and exact width nine. Project #2031 (merge 50eaf0b6791de70e133e9cd01bbbb1780fa03b75) and #2035 (merge d0d8d3588fc5db0b6d2f84e218cce3309d066fc6) concern different unrestricted-width minimum-order/rank problems, not affected here.

Bounded organization PR queries “Eriksson Horn factor width” returned only #1943, “Horn rational five cycle parity” none, and “Horn rational width nine” unrelated hits; targeted public searches for this exact rational rank-five Horn witness and nine-column width returned prior Horn/CP articles but no matching width-nine result. This does not establish absolute literature priority. The starting observation and certificates were provided by the Dreamer; the independent derivation and exact replay below audit the complete argument.

## Full support reduction (no selected-factor assumption)

Index i modulo 5, let p_i=e_i+e_{i+1}, and let P be the matrix with these columns. Write T for the symmetric circulant with diagonal 3, adjacent entries 1, and distance-two entries 0. Direct multiplication gives A=P T P^T; P is invertible since q_i+q_{i-1}=0 around an odd cycle implies q=0, and P^{-1} is rational. T is positive definite: for real q, q^T T q=3 Σ q_i²+2 Σ q_iq_{i+1}≥Σ q_i², so rank(A)=5.

Let H have diagonal 1, adjacent −1, distance-two 1. Then for x≥0,
x^T H x=(Σ x_i)^2−4 Σ_i x_i x_{i+1}.
For completeness, maximizing Σ_i x_i x_{i+1} on Σ x_i=1, x_i≥0 proves H copositive and identifies its zeros. If a maximizer has full support, its interior stationarity gives x_{i-1}+x_{i+1}=c for every i. Hence x_{i+2}=c−x_i, so the sequence has period four as well as period five; it is constant and the objective is 1/5. For proper support the induced subgraph of C5 is bipartite. If its two sides carry masses u and 1−u, the objective is ≤u(1−u)≤1/4. Equality requires u=1/2 and every cross pair of positive support to be an edge. In C5 the only nonempty complete bipartite induced supports with an edge are an edge and a consecutive triple with the center connected to both endpoints. The two sides must have equal mass, so the triple’s middle coordinate is the sum of the endpoints; the edge entries are equal. Thus exactly the nonzero Horn zeros are nonnegative combinations of p_i,p_{i+1}, including a boundary ray p_i. This is a short independent proof of the relevant part of Pfeffer–Samper Theorem 2.3.

Also tr(AH)=5·8−10·5+10·1=0. For any real or rational nonnegative Gram decomposition, every column contributes a nonnegative x^T H x to that trace, so every column has Horn zero support. The same argument holds for a positive weighted decomposition. Hence multiplying by P^{-1} maps each nonzero column or ray to a nonnegative vector supported on one cycle vertex or one edge, with rationality preserved in both directions. We have therefore reduced the unrestricted factor search to literal decompositions of T with that support restriction. Conversely every such T decomposition lifts via P. No uniqueness or preferred Gram is assumed.

## Real width 5 and rational weighted width 6

Set t=(3+√5)/2 and x=√t, z=1/x. Both positive, x²+z²=3, xz=1. The five cyclic columns x e_i+z e_{i+1} have Gram T, and their lift P has Gram A. The rank lower bound makes five minimal over the reals.

For a five-term positive rational weighted decomposition, absorb the positive weight square roots temporarily into the five real columns. Each of the five T edges is positive, and each column contributes to at most one edge. Thus there is exactly one genuine edge column x_i e_i+z_i e_{i+1} for each i, with x_i,z_i>0 and x_i z_i=1. The row norm identity gives x_i²+z_{i-1}²=3. Consequently t_i=x_i²>0 satisfies t_i=3−1/t_{i-1} cyclically. The map f(t)=3−1/t is strictly increasing on t>0, so either each t_i equals the previous one or a strict one-step inequality propagates monotonically around the cycle and contradicts the starting value. All t_i are equal, satisfying t²−3t+1=0; both roots are irrational. The within-column endpoint ratio z_i/x_i=1/t_i is irrational, which contradicts the rational ray direction irrespective of the absorbed weight. This exclusion is already in #1943 and is not new.

A six-term weighted certificate is obtained using the five edge rays e_i+e_{i+1}/t_i with weights t_i, where

(t_0,t_1,t_2,t_3,t_4)=(1,2,5/2,13/5,34/13).

Each neighbor entry is exactly one. The diagonal entries at i=1,2,3,4 satisfy t_i+1/t_{i-1}=3. The first diagonal is t_0+1/t_4=47/34; adding the singleton ray e_0 with weight 55/34 makes it exactly three. All weights positive rational, all rays nonnegative rational. Lift via P to A. Together with the exclusion, minimum weighted width six.

## Ordinary rational width: lower bound nine

Let T=XX^T with X ordinary rational nonnegative and each nonzero column supported in one vertex or edge (the full Horn reduction above). Delete zero columns.

1. Every row has at least three nonzero entries, as its squared norm is three. If three were a sum of at most two rational squares, clear common denominators and choose primitive integers a,b,d (d>0), allowing one coordinate to be zero, with a²+b²=3d². Modulo 3 both a,b are divisible by 3. The identity then forces d divisible by 3, contradicting primitivity. With five rows there must be at least 15 nonzero entries, and at most two per column, so the width is at least eight.

2. Every row with exactly three nonzero entries has each coordinate a rational unit in the localization Z_(2) (fractions with odd denominator and odd numerator). Let a/d,b/d,c/d be the three coordinates with primitive common denominator d>0. Then a²+b²+c²=3d². If d is even, reduction mod 4 gives 0 on the right. On the left there are at most three odd squares, each 1 mod 4, so all three coordinates are even; contradict primitive gcd. Thus d is odd, and mod 4 all three numerators must be odd. Each coordinate reduces to 1 under the natural map Z_(2)→F₂.

3. Suppose exact width eight. Each of the five distinct cycle edges must have a genuine edge column (to give T_{i,i+1}=1). Let s be the number of singleton columns; total nonzero count is 16−s≥15, hence s∈{0,1}.
   - For s=1 there are seven edge columns. Select one mandatory per edge; the two extra edges supply the two missing incidences at their respective endpoints, and the singleton supplies one more. Initially every vertex has degree two. All five vertices must receive at least one additional incidence. The two extra edge columns and the singleton provide exactly five extra incidences; therefore the extras duplicate two disjoint edges, and the singleton is at the remaining vertex. Every row has exactly three entries; either doubled edge joins two such rows.
   - For s=0 there are eight edge columns, with three extra edges. Their endpoints must cover all five vertices. At least three distinct cycle edges are necessary, since two cover at most four vertices, so these three extra edges are distinct and each doubles a mandatory edge. Their subgraph uses all five vertices and exactly three edges, hence consists of a two-edge path and an isolated edge: a single connected subgraph of a cycle with three edges has four vertices, and three disconnected edges would need six. The isolated doubled edge has both endpoint rows of degree three (the sixth extra incidence occurs at the middle vertex of the two-edge path).

   In either case choose a doubled edge with both endpoint rows exactly-three-entry. Their inner product is exactly the sum of the two products on its doubled columns; no other shared position is possible because any column containing both must be supported on that edge. Each factor is an odd rational unit by step 2. The inner product therefore reduces to 1+1=0 mod 2, whereas it is prescribed to equal 1 in T. Contradiction. Width eight is impossible, hence width at least nine.

## Ordinary rational width: exact nine-column upper bound

Use the following literal integer columns of C, in zero-based row order:

(6,3,0,0,0), (6,3,0,0,0), (0,9,1,0,0), (0,3,9,0,0),
(0,0,5,6,0), (0,0,1,6,0), (0,0,0,6,6), (0,0,0,0,6),
(6,0,0,0,6).

Their five squared row norms are 108: respectively 36+36+36, 9+9+81+9, 1+81+25+1, 36+36+36, and 36+36+36. Their five neighboring dot products are 36: respectively 18+18, 9+27, 30+6, 36, and 36. All other dot products vanish by column support. Hence CC^T=36T and (PC)(PC)^T=36A. The nonnegative rational 5×9 matrix PC/6 is an ordinary rational Gram factor of A. The lower bound establishes exact width nine.

## Independent exact replay and boundary

The accompanying exact standard-library Python replay verifies P/T/A, both weighted-six Grams, both ordinary-nine Grams, all width-eight support multisets (five labeled patterns for each s), and finite mod-3 and mod-4 residues used in the primitive-denominator arguments. Local untouched run: Python 3.12.16 -B EXIT0, PASS. Finite residue/support checks support the written argument; all-possible rational factor exclusion is analytic, not denominator enumeration. No Lean compilation or publication claim. Same-dossier precise width refinement; do not count as a new solved public problem or standalone user notification.
