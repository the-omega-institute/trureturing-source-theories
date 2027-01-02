# The explicit six-outcome rank-six 3-UM is unextendible even as a (4,3)-UM

## Scope

We prove that the fixed irreducible physical six-outcome rank-six triple on C^36 constructed in the companion N6_RANK6_ACTUAL_THREEFOLD.md cannot be extended by any fourth complete six-outcome projective measurement so that all four triples are algebraic 3-UMs. In particular it cannot extend to an algebraic 4-UM. The same obstruction holds for every finite amplification of that actual triple (tensoring with the identity on an arbitrary auxiliary multiplicity space). This is fixed-witness maximality, not an arbitrary six-outcome quartet nonexistence theorem. It does not rule out other inequivalent triples or different ranks. This is an additive structural property within the same physical witness dossier, not a separate first-open-problem KPI.

The proof is an exact finite linear kernel computation and a purely algebraic triangle-free support contradiction. It does not merely fail to find an extension, presume a monomial fourth setting, or use any rank-specific phase ansatz for the fourth setting.

## 1. All necessary pair and triple constraints are linear in a selected fourth outcome

Write the actual three projective families as A_a,B_b,C_c, a,b,c=0,...,5, with α=1/6. They are precisely the explicit C^36 projectors defined by the Latin square L, Fourier table F, and phase table E in the companion source. Suppose a fourth complete PVM D exists with every subtriple algebraic 3-UM. Pick any one of its outcome projections D_d and put
```
K = D_d − α I.
```
We use K for this unknown centered physical operator to avoid confusing it with the companion phase table E. Heredity of the algebraic 3-UM conditions implies pairwise MUMs, so for all actual outcomes P of the first three settings,
```
P K P=0.
```
For each ordered pair of distinct existing settings, with arbitrary outcomes P,Q, the actual triple compression at P gives
```
P(Q D_d + D_d Q)P=2α²P.
```
Because P Q P=αP for the actual existing pair, substitution D_d=K+αI gives the homogeneous linear equality
```
P(Q K + K Q)P=0.
```
Only these necessary relations anchored in existing settings are used. No conditions anchored at D_d are assumed in the linear solver, and no Hermiticity of the unknown K is used to narrow that solver.

The coordinate A PVM makes every 6×6 diagonal row block of K zero. Thus the remaining entries are the 1080 complex coordinates K_{ij}, 0≤i,j<36, floor(i/6)≠floor(j/6). Denote by V_P the unnormalized 36×6 block frame from the companion construction: A uses inclusion columns of the identity, B uses blocks of X, and C uses blocks of Z. Each physical projection is V_P V_P*/d_P, with d_P=1 for A and d_P=6 for B,C. Clearing these nonzero denominators, the exact homogeneous equations are equivalently
```
V_P* K V_P=0,
V_P*( V_Q V_Q* K + K V_Q V_Q* ) V_P=0.
```
This is an ordinary complex-linear system on the 1080 entries. All its coefficients are in the ring Z[ζ_12], with ζ_12 primitive twelfth root, ζ_12^4−ζ_12²+1=0, because the printed frames use ω=ζ_12² and i=ζ_12³. The unknown entries are arbitrary complex numbers, not restricted to this field.

## 2. Exact lower rank certificate and exact kernel lifts

The companion certificate.json records:

- 1070 selected scalar linear-equation rows, each recorded by its literal anchor, outcome, second setting/outcome if applicable, and 6×6 entry indices;
- ten sparse complex matrices, each as triples (physical row, physical column, exponent of ζ_12), and ten explicit coordinate positions witnessing their independence.

The matrix row count 1070 is verified over F_13 under the ring homomorphism Z[ζ_12]→F_13 given by ζ_12↦2: 2 has order 12 modulo 13, and 2^4−2²+1=13=0 modulo 13. Each listed row is reconstructed directly from the printed physical frame matrices and the homogeneous constraints of Section 1. For a term L K R the coefficient of K_{uv} in entry (i,j) is L_{iu} R_{vj}; the replay applies this exact formula, restricting to off-diagonal row blocks. Deterministic Gaussian elimination modulo 13 verifies all selected rows are independent, with exactly 420 pair rows and 650 triple rows. There is no use of a numerical rank tolerance. Integer operations in the modular code are bounded well below 64-bit overflow (entries reduced to 0,...,12; matrix inner sums have at most 36 terms). Thus the actual coefficient matrix over Q(ζ_12) has rank at least 1070 (a nonzero modular minor is a nonzero original algebraic-integer minor). Rank remains at least that value over C.

Each of the ten sparse matrices H_l is then lifted literally to the cyclotomic ring by its stored ζ_12 exponents, and verified independently against *every* original homogeneous pair and triple block equation over Z[ζ_12], not merely against the selected modular rows. Exact explicit arithmetic uses the minimal-polynomial reduction ζ_12^4=ζ_12²−1 with integer coefficients. The ten designated physical matrix coordinates form an identity matrix when evaluated on H_l, proving complex-linear independence. The replay verifies all 180 pair and 2160 triple homogeneous 6×6 block equations (10 kernels × 18/216 equations) with no floating approximation.

Since the ambient complex coordinate dimension is 1080, rank≥1070 gives nullity≤10, and these ten independent exact solutions give nullity≥10. Hence the true complex-linear kernel has dimension exactly 10 and is exhausted by the ten explicitly verified matrices, not merely by a modular approximation or a numerical nullspace. The modular rank and exact lifting certificates together are essential for this equality.

## 3. Triangle-free support and the projection contradiction

Let G be the undirected graph on physical coordinate vertices 0,...,35 whose edge set is the support union of these ten exact basis matrices. The replay verifies the support is symmetric, has no loops, every vertex has degree six, there are 216 directed edges (108 undirected edges), and the adjacency matrix M satisfies
```
(M²)_{ij} M_{ij}=0 for every i,j.
```
This is an exact finite check that the support graph is triangle-free (no path of length two joins the endpoints of an edge). Every possible K in the actual kernel is supported on this graph: the ten exact basis matrices span the full kernel. Thus for any allowed edge i,j, every term in (K²)_{ij}=Σ_h K_{ih}K_{hj} vanishes, because a term with both factors nonzero would require an edge path i–h–j in the support graph. Diagonal K entries are already zero. Hence (K²)_{ij}=0 on every allowed edge.

But D_d is an actual projection. From (αI+K)²=αI+K it follows exactly that
```
K²=(1−2α)K+α(1−α)I=(2/3)K+(5/36)I.
```
Compare at every allowed edge i≠j. The left is zero, the right is (2/3)K_{ij}, hence every entry allowed in K is zero. All other entries were zero from its support. Thus K=0 and D_d=I/6, not a projection on a nonzero space. This contradicts even one hypothetical fourth outcome projection satisfying the necessary linear relations. No nonlinear solver, rank bound on D_d, phase ansatz, or determinant approximation is used.

## 4. Every finite amplification is likewise unextendible

Let the actual three families be amplified to P⊗I_s on C^36⊗C^s, any positive s. If a fourth outcome D_d satisfied the necessary pair and triple compressions, put K=D_d−αI. Expand K as a 36×36 block matrix with multiplicity matrices K_{ij}∈M_s(C), and equivalently take each scalar matrix coefficient in an arbitrary basis of C^s. Because all existing projectors are P⊗I_s, each multiplicity coefficient separately satisfies exactly the former complex-linear 1080-coordinate system. Consequently K_{ij}=0 for every forbidden support entry, including its 36 diagonal blocks.

Matrix multiplication of the multiplicity blocks still respects the same graph support: on an allowed edge i,j, (K²)_{ij}=Σ_h K_{ih} K_{hj}=0 because there is no length-two path. This does not require commuting multiplicity operators. The projection identity now in the amplified matrix algebra forces each allowed block zero by the same coefficient 2/3, and D_d=I/(6) is not a projection. Thus the entire amplification family is unextendible even as a (4,3)-UM.

## Evidence and boundary

The sealed certificate and exact replay reconstruct the literal same physical witness frames, verify all lifted kernel equalities over the explicit cyclotomic ring, the rank lower bound modulo 13, and the triangle-free support. They are finite exact algebra, not a solver-unknown or numerical-search claim. Since the obstruction already follows from pair/triple equations, the separately observed full-rank 1080 system after adding ten fourfold linear rows is unnecessary and is not counted as an independent result. The result is limited to this fixed witness and its amplifications; the general existence/nonexistence of nonbinary 4-UMs (including other n=6 quadruples) remains open. The prior witness construction and its physical universal incompatibility attainment are credited as one lineage.
