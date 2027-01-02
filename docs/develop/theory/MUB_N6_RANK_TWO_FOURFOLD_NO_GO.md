# No six-outcome rank-two four-fold unbiased measurement: uniform pair partitions and exact modal graph coverage

## Theorem and scope

There is no algebraic 4-UM with six outcomes and common positive complex rank two, i.e. on C^12. This excludes the entire six-outcome rank-two parameter slice, with no scalar-pair, Weyl, stabilizer, prescribed-basis or genericity restriction. By heredity it excludes rank-two k-UM at n=6 for every k≥4; protected all-order algebraic/spectral equivalence transfers to the spectral formulation. This is **not** a result about ordinary complex rank-one MUBs on C^6 or Zauner's conjecture, which has separate public proofs. It also does not exclude n=6 higher-rank 4-UM or three-setting 3-UM. Together with the separate n5 and n7 exclusions it gives the contiguous n=5,6,7 rank-two slice, not the unrestricted nonbinary problem.

**Prior and exact dependencies.** Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1) §VI leaves higher-order n>2 existence open. Rupawalla [Nov6 arbitrary-rank four-outcome obstruction](https://www.danielrupawalla.com/research/fourfold-unbiased-measurements/v2/paper.pdf) is specifically n=4. No conflation is made with classical C^6/Zauner, publicly reported solved by different work including Cárdenes–Tindall arXiv:2611.06917. Protected source #2047 and #2157 establish the actual simultaneous quaternionic rank-two gauge for higher-unbiased measurements and balanced determinant respectively. The common real modal chart, repeated-mode determinant, two-color path and graph geometry lemmas are from the complete n5 rank-two no-go source [PR #2165](https://github.com/the-omega-institute/trureturing-source-theories/pull/2165), file docs/develop/theory/MUB_N5_RANK_TWO_FOURFOLD_NO_GO.md blob e178dc36c3f3c10d8b68c0390cd2d8a0eedaadab, companion experiment #4795 (then Ready/pending normal tests). The uniform partition trace, general disjoint-square product support and component constant-energy lemmas were developed in the separate n7 proof; their brief complete arguments are repeated below for clarity, not treated as separate new contributions. The n6-specific extension is its exact composite-outcome graph enumeration, the saturated weighted circle lemma at six positions, and the uniform two-cell parity obstruction on the residual graph. Bounded protected and public searches on Jan2 for six-outcome rank-two fourfold nonexistence found no matching claim; this is a scoped result rather than global priority certainty or an additional unrestricted open-problem KPI.

## 1. Actual anchored quaternionic chart and mode graph

From the simultaneous quaternionic gauge an actual rank-two 4-UM would give four quaternionic ray bases in H^6. Select one anchor ray A0 and positive gauges relative to it. The preceding n5 proof gives three actual transition matrices among the other bases B,C,D,

    T_BC=J/6+X, T_CD=J/6+Z, T_BD=J/6+Y,
    X,Z,Y purely imaginary quaternionic, XX*=X*X=ZZ*=Z*Z=YY*=Y*Y=P=I−J/6,
    XZ=Y,
    X=U diag(a_i)V^T, Z=V diag(c_i)W^T, Y=U diag(b_i)W^T,

where J is the all-ones matrix, U,V,W are real 6×5 orthonormal contrast basis matrices spanning 1^⊥, and unit imaginary axes a_i,c_i are perpendicular, b_i=a_i×c_i. This is the actual common-mode normal form (n5 §§1–3), not an arbitrary separately diagonalized approximation. All three centered entries have squared norm 5/36. The literal fourth-order identity at A0 yields the tensor relation (n5 §§4–5)

    (a_q·b_r)U_{pqr}+(b_p·c_q)W_{pqr}−(a_p·c_r)V_{pqr}=0,

where T_{pqr}=Σ_j t_p(j)t_q(j)t_r(j) is the symmetric centered coordinatewise multiplication tensor of the corresponding real contrast basis t_i. Each has trace identity Σ_i T_{pii}=0 by completeness and column centering.

Group modes by the triple of unoriented labeled axis lines (a,b,c). Distinct groups share at most one corresponding line. Sign alignment permits arbitrary common real orthogonal rotations inside a group without changing the transition matrices. The n5 repeated-mode determinant lemma gives the following exact restrictions for two distinct groups. With no shared line all repeated tensor entries T_{ppr}=0 across them. Sharing the line of color a, b, or c forbids repeated coefficients in tensor W,V, or U respectively. This covers either repeated index and all signs. The n5 two-color path lemma gives zero distinct coefficients in all three tensors whenever their three different groups contain two edges of different colors meeting at a vertex. This follows from the nonzero determinant −2 sin²α sin²β of the corresponding three tensor equations (axes differ as lines, so both sines nonzero). No genericity is required. We will use precisely the following n5 graph geometry necessities: triangles monochromatic; a fourth group meets at most one vertex of a monochromatic triangle unless sharing its common axis with all; no alternating 2-color cycle of length four. The latter two facts hold because in R³ two distinct lines span a plane with a unique perpendicular line, or because in the common-axis perpendicular plane the two remaining labeled axes determine one another.

If there is just one group then all a_i parallel. Flatness of X requires each entry ±√5/6 times one fixed unit imaginary axis, while its off-diagonal row product is −1/6. The integer sign dot product would be −6/5, impossible. Thus the number g of groups lies in 2,...,5, with positive integer mode sizes summing to five.

## 2. Allowed graph, square and mixed product supports

For a tensor T let its allowed edge graph delete the color forbidding T. For group i let S_i be the real subspace spanned by its columns in that tensor. They are mutually orthogonal centered subspaces. The square of any v∈S_i is supported in constants plus group subspaces indexed by

    Q(i)={i} ∪ {l: edge i,l allowed for T}.

This uses the repeated coefficient restrictions for every rotated group basis and polarization. For distinct groups i,j, the mixed pointwise product has zero constant part, and may be supported only in groups indexed by P(i,j), defined as follows: i,j themselves are included only when their edge is allowed; any third group l is included only when the triple i,j,l has no two-edge path of different colors. These are necessary support conditions, not sufficiency. For i=j we use P(i,i)=Q(i) on its centered part.

If Q(i)∩Q(j)=∅, then v² and w² for v∈S_i,w∈S_j share only the constant component; therefore

    ||vw||²=<v²,w²>=||v||²||w||²/6.

Fixing a nonzero vector in one group yields an injective real linear multiplication map from the other group into the direct sum over P(i,j). This gives the exact dimension condition

    Σ_{l∈P(i,j)} dim S_l≥max(dim S_i,dim S_j).        (1)

Every candidate graph must pass this test for every forbidden color and disjoint square support pair.

## 3. Connected components and uniform partitions

For an allowed graph connected component C containing d modes, let E_C=R·1+S_C, where S_C is their direct sum of contrast subspaces. Any vector's individual column square in this component has no contrast coefficient outside it. The sum of squared columns is actually flat: its coefficient along an outside column t_j is zero by absence of allowed edges, and its coefficient along an inside column is Σ_{i∈C} T_{jii}=Σ_{all i}T_{jii}=0, again because the other components contribute none. Hence with scaled real coordinate variables x_i=√6 t_i in this component,

    Σ_{i∈C} x_i²=d,   average x_i=0,   average x_i x_j=δ_ij,
    x_i²=1+Σ_{j∈C} C_ij x_j,
    C_ij=√6 T_{iij},  Σ_i C_ij=0.                   (2)

If the mixed support conditions in §2 show P(i,j)⊂C for every pair of groups in C, then E_C is closed under pointwise multiplication. Any unital real subalgebra E of R^6 is exactly the space of functions constant on the blocks of a partition: group positions on which every E vector agrees; a generic E linear combination separates all equivalence classes, and polynomial interpolation supplies each indicator. A closed E_C therefore gives h=d+1 blocks. The partition must be **uniform**, not merely some partition. For any v∈S_C, the trace of coordinatewise multiplication by v on E_C^⊥ is zero because the outside diagonal coefficients along their contrast columns are all prohibited by the absence of allowed edges. The restriction is valid because multiplication is selfadjoint and E_C invariant. In terms of the cell sizes n_a and cell values v_a, E_C^⊥ is the direct sum of within-cell contrasts, and the trace is Σ_a(n_a−1)v_a=−Σ_a v_a (weighted mean Σ_a n_a v_a=0). Vanishing for every weighted-zero-mean cell vector forces the n_a all equal. Consequently h=d+1 divides 6.

If two disjoint allowed graph components are known closed, their centered subspaces are orthogonal. Orthogonality of centered cell indicators then requires |A∩B|=|A||B|/6 for cells of the two uniform partitions. Since their cell sizes are 6/h_1 and 6/h_2, the integer cell intersection equals 6/(h_1 h_2). Thus h_1 h_2 must divide 6. This is the exact composite-outcome analogue of the prime partition obstruction; we do not use the false assertion that all proper partitions of six are impossible.

### Size-one and size-two components must close

For d=1, (2) gives x_1²=1, so the single contrast takes two opposite values with equal multiplicities (three each). This yields the uniform two-cell partition and E_C is closed.

For d=2, equations (2) give two monic square relations x_i²=constant-plus-linear. Reducing square powers strictly decreases total degree, so their quotient algebra is spanned by the four squarefree monomials. Evaluations at distinct joint points in R² form a quotient of that algebra: they are onto the full space of functions on the distinct points by a generic separating linear form and interpolation. Thus there are at most four distinct joint points. By (2), each has x²+y²=2. Their weighted mean is zero and covariance I₂. If a particular joint point has normalized multiplicity w, positivity of the contributions to the weighted Gram matrix of (1,x,y) gives w(1,x,y)(1,x,y)^T≤I₃, hence 3w≤1. There are six physical positions so every multiplicity is ≤2. Thus there are at least three distinct points. If there are four, their multiplicities necessarily include a 2 (indeed 2,2,1,1), so there is a point of weight 1/3. For that point p=(1,x,y) of squared norm 3, its contribution saturates the quadratic form of the Gram identity on p/√3. All other point vectors must be orthogonal to p. On the circle x²+y²=2 this means the angle of their (x,y) vector differs from that of p by ±2π/3 (dot equals −1), giving at most two other distinct points. This contradicts four distinct points. There must be exactly three, each occurring twice.

Since the three functions 1,x,y are linearly independent by the moment identities and constant on these three two-position cells, their span is the entire algebra of functions constant on the cells. Thus E_C is closed with uniform partition of three cells of size two. This proves closure for every dimension-two allowed component, even if the graph support rules alone do not force closure. The use of weight saturation is specific to six positions and is not a false general claim that all dimension-two components are closed.

## 4. Exact finite graph certificate with composite-outcome filters

At g groups each shared axis line defines a set partition of the g ordered group labels, with a bitmask edge for each pair in the same cell. Three masks must be pairwise disjoint (distinct groups cannot share two axes). Enumerate all set partitions via the standard recursion: a new vertex forms a singleton or joins one existing cell. Enumerate masks in nondecreasing order to avoid color duplicates; repeated empty masks are allowed here, unlike the prime n7 case, since an axis line might never be shared between distinct groups. Distinct masks cannot share an edge. Color relabeling is legitimate by the n5 setting permutation argument; all tests are symmetric in the three colors. For each graph reject by the exact three geometry restrictions from §1. Unlike n7 this enumeration does NOT assume each vertex has at least two incident colors or that isolated groups cannot exist: six is composite, uniform isolated partitions may occur.

For every remaining graph, enumerate all positive mode sizes summing to five. For each forbidden color, check the disjoint-square product support condition (1). For connected components with dimension ≤2, closure is supplied by §3. For other proper components, use closure only if the P-support test gives closure for every group pair within that component. Whenever closure is established, test d+1 divides 6; and for every pair of these distinct closed components of the same tensor, test the product of their partition-cell counts divides 6. These filters are consequences of actual orthogonality and multiplication, not numerical feasibility decisions. The enumeration considers a superset of geometrically realizable graphs, so it does not need to solve for explicit axis locations. Exact counts are

    g   labeled graphs after geometry   size assignments tested   product rejected   independence rejected  remaining
    2                 2                           8                       8                    0                0
    3                 8                          48                      48                    0                0
    4                76                         304                     220                   84                0
    5              1412                        1412                     489                  863               60

No case was rejected only by the closure-divisibility check in this ordering; it is nevertheless a valid included filter. For g=5, all mode sizes are one. Every one of the 60 surviving graphs has some forbidden-color allowed graph consisting of a component of size two and its complement component of size three. The companion exact replay checks this on every survivor directly; these graphs are all color/vertex-relabeled copies of a five-cycle (not required by the proof). All arithmetic is exact integer set and cardinality operations, with no solver, floating-point values, or sampling.

## 5. Residual two-cell parity obstruction

Fix the tensor whose allowed components have dimensions two and three. By §3, the two-dimensional component gives a closed algebra E with a partition into three cells of two coordinate positions each. Its orthogonal complement consists exactly of within-cell contrasts: the values of any vector in it have sum zero within each two-position cell. The three orthonormal contrast columns belonging to the other connected component span that complement. For every such column t, its pointwise square is constant on each cell, since its two within-cell values are opposite. Hence t²∈E. But absence of allowed edges between components means t² also lies in R·1+E^⊥ by §2. Their intersection is precisely the constants (because E contains 1 and E^⊥ is orthogonal to it). Thus t² is globally constant, equal to 1/6 by its unit norm.

Every one of the three complement contrast columns therefore consists of values ±1/√6 with three plus and three minus entries by centering. Two balanced length-six sign sequences cannot be orthogonal: their dot product equals 6−2h where h is their Hamming distance; for dot product zero one needs h=3. But the difference of two three-element plus supports has even symmetric-difference cardinality, so h is even. This exact parity contradiction excludes even two such columns, while we have three. It applies to all residual graphs without requiring any further conditions on their axes or phases.

All cases are exhausted. Thus the literal six-outcome quaternionic rank-two anchored 4-UM chart does not exist. Therefore no such four-setting measurement exists on C^12. The proof uses the five-dimensional contrast space and exact composite-outcome uniform partition constraints, not the prime n5 or n7 impossibility assumptions. No conclusion is made about arbitrary-rank n6, classical C^6 MUB/Zauner, or larger outcome numbers.
