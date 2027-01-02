# Exact CRT dependent-flat active-mask classification: Ferrers graphs and contracted comparison DAGs

Short companion to jan03-cfmp-dependent-flat-projection-addendum.md (final SHA 5a4819f49d8144726b73a4c7fbcb938146c4739737fbef294d4d1642a6e44d5a); both earlier interface sources remain immutable. The new result classifies the exact local ordinary/strict-flat/boundary-flat masks of the actual CRT branched carriers, not merely the linear tangent cone. Dependency creates forbidden patterns, unlike the independent-normal examples in which every strict active subset is attained. No new KPI or standalone alert, no unrestricted full-turn claim.

Primary geometric source Feng–Lin arXiv:2610.25217v3 Prop2.2, Appendix A/Table1 and certified 175-tet root; prior protected #1471 translated-cosh radial unique threshold; literal cyclic voltage and CRT branch owner incidence proved in the dependent addendum §Actual dependent-normal nonvacuity. Ordinary determinant criterion: positive length Gram det<0, with the exact same FL sign convention Δ=−det. Classical combinatorial terms credited: chain/Ferrers graph = bipartite induced-2K2-free graph (e.g. Edge Partitions into Induced-2K2-Free Bipartite Graphs, Ars Combinatoria, vol166, Def2); binary lonesum forbidden checkerboards and enumeration are Ryser/Brewbaker 2008, A Combinatorial Interpretation of the Poly-Bernoulli Numbers, Integers 8 #A02 (https://math.colgate.edu/~integers/i2/i2.pdf). DAG topological ordering and graphic arrangement faces are classical (Stanley Acyclic Orientations of Graphs, Discrete Math. 5 (1973) 171–178, DOI 10.1016/0012-365X(73)90108-8). The new result is their exact realization as actual dependent hyperideal-cell geometry and local target strata. Bounded protected search for lonesum/Ferrers graphic-arrangement geometry found no matching donor; no historical-priority claim.

## 1. Literal CRT marked array and determinant signs

Fix coprime p,q≥2, the connected degree-pq branched lift of FL's actual 175-cell carrier from the preceding addendum, with axis windings p,q and common transverse winding1. There are exactly pq marked F lifts indexed (i,j)∈Z/p×Z/q, one X-axis owner X_i, one Y-axis owner Y_j, and all four transverse slots have the *same* quotient owner Z in every marked cell. The two axis owner partitions follow the sheet cosets; CRT is bijective. This literal occurrence follows because each diagonal is a single marked occurrence downstairs, while Z has one lifted meridian cycle. Every edge is ordinary-exterior-covered. At the protected translated-cosh radial threshold all marked cells are boundary-flat and all exterior cells ordinary, at finite positive lengths l0. This is an actual nonvacuity result from the primary FL root and radial donor, not a hypothetical matrix-owner realization.

For arbitrary owner lengths near l0, put a_i=cosh L_{X_i}, f_j=cosh L_{Y_j}, w=cosh L_Z, all >1. In the marked F_{ij}, the length Gram on the two pair differences has eigenvalues 1+a_i and 1+f_j; on the two normalized pair sums its matrix is
\[
\begin{pmatrix}1-a_i&-2w\\-2w&1-f_j\end{pmatrix}.
\]
Thus the exact determinant is
\[
\det G_{ij}=(1+a_i)(1+f_j)[(a_i-1)(f_j-1)-4w^2].
\]
Because a−1=2sinh²(L/2), the signed test is precisely
\[
J_{ij}=\sinh(L_{X_i}/2)\sinh(L_{Y_j}/2)-\cosh L_Z:
\]
ordinary iff J<0, determinant-zero boundary-flat iff J=0, and strict flat iff J>0 (FL Prop2.2 confirms the π angles on axes and zero on transverse). This is an exact actual length Gram test on strictly positive lengths, with the correct ordinary sign det<0.

Introduce scalar comparison coordinates
\[
x_i=\log\sinh(L_{X_i}/2),\quad
y_j=\log\cosh L_Z-\log\sinh(L_{Y_j}/2).
\]
Then ordinary corresponds x_i<y_j, boundary x_i=y_j, strict flat x_i>y_j. At radial threshold l0 all x_i and y_j equal the same scalar x0 by the identical lifted base lengths. The x and y coordinate maps are analytic submersions in positive owner lengths. In fact fix L_Z at its base value and independently prescribe x_i,y_j near x0; the explicit analytic inverse for each axis is 2arsinh(exp(x_i)) or 2arsinh(exp(W0−y_j)), W0=log cosh L_Z^0. Keep every other owner length unchanged. This realizes arbitrary sufficiently small actual x,y changes with every exterior tetrahedron still ordinary (open determinant conditions). Applying the actual extended cone-sum map C gives a nearby target k whose unique positive generalized root is precisely this length vector, by the exterior strong monotonicity/uniqueness theorem in the preceding source. Conversely all nearby targets have that actual unique root, hence every mask at them is governed by this comparison test. For fully ordinary cases this is genuine cone geometry with prescribed face gluings; for masks containing flat cells it remains the generalized metric, not actual smooth manifold volume.

## 2. Complete ternary classification, including walls

For any labeled p×q matrix M with entries O (ordinary), B (boundary-flat), F (strict-flat), build a comparison graph on p row vertices R_i and q column vertices S_j. Identify all vertices connected by B-edges; this is the equality equivalence relation generated by desired x_i=y_j. On the quotient classes, orient every strict relation from smaller to larger: O gives R_i→S_j, F gives S_j→R_i. Keep repeated edges/multiplicities if desired. A strict comparison inside a single equality class is a directed self-loop.

**Theorem.** M is realizable at actual generalized cone targets arbitrarily close to k0 (and actual lengths arbitrarily close to l0) iff this contracted strict comparison graph is acyclic, with self-loops forbidden. This classification is both necessary and sufficient simultaneously for strict patterns and arbitrary mixtures with boundary equalities.

Necessity: real-valued x,y are constant over equality components; every directed strict edge increases that real value, precluding a directed cycle of any size, including loops. Sufficiency: assign distinct integer ranks to the equality classes in any topological ordering of the acyclic directed graph. All desired B comparisons equal and all desired O,F comparisons strict. If ranks of row and column classes are r_i,s_j, choose exact real comparison coordinates x_i=x0+ε r_i, y_j=x0+ε s_j for any sufficiently small ε>0. The explicit owner-length inverse above, with Z fixed and exterior open, gives the literal metric and exact desired ordinary/strict-flat/equality flags, and C supplies the nearby actual target. No numerical perturbation decides a sign. In particular:
* a zero component containing I⊆rows and J⊆columns must have every I×J entry boundary (an inconsistent strict entry produces a loop);
* pairwise consistent equality blocks alone are insufficient: a cycle of strict comparisons between blocks is a further exact obstruction;
* equality-only matrix is attained at l0, and partially constrained walls are realized as actual length/tangent configurations, not just limiting sign approximations.

This is precisely the covector/face sign system of the classical graphic hyperplane arrangement x_i=y_j of K_{p,q}. The new mathematical link is an exact equivalence of that arrangement with actual dependent-flat geometric masks on the explicit CRT cone carrier, not a new general result in arrangement theory.

## 3. Strict masks, Ferrers and count consequences

In the strict binary O/F case the ordinary entries, viewed as edges of a labeled bipartite graph on R and S, have nested row neighborhoods when x_i are sorted. Thus they form a chain/Ferrers graph, equivalently contain no induced 2K2 or alternating 2×2 checkerboard. Conversely if row neighborhoods are nested by inclusion, order columns so each row is a prefix of length h_i in that ordering (group columns according to their first entrance into the nested chain). Set column comparisons b_j=j and row comparisons a_i=h_i+1/2, with ordinary desired prefix. To use x_i<y_j choose x_i=−a_i, y_j=−b_j; then x_i<y_j exactly when j<h_i+1/2, i.e. j≤h_i, as required. Empty and full rows included. Scaling these comparisons around x0 gives exact actual strict masks as above. Alternatively a checkerboard is a directed 4-cycle; any longer directed cycle in an orientation of the complete bipartite graph has a shorter directed cycle by a cross chord, and a minimal one must have length4. Thus the strict DAG detector is exactly the Ferrers criterion, not a weaker necessary test.

By the classical Brewbaker lonesum enumeration, the number of strict labeled ordinary/flat masks is exactly
\[
B_p^{(-q)}=\sum_{r=0}^{\min(p,q)} (r!)^2\,S(p+1,r+1)S(q+1,r+1)
\]
where S denotes Stirling numbers of the second kind. This contrasts with 2^{pq} for pq independent normals; for p=2,q=3 there are 46 rather than 64 strict masks. This number and Ferrers classification are classical; it is the exact geometric mask interpretation that is contributed.

For an optional complete ternary count, the standard graphical-arrangement interpretation gives a simple finite expression. Let a row/column equality partition have k mixed blocks (each containing at least one row and one column), a singleton row blocks and b singleton column blocks. All equality components are of these types because the only equality edges are cross edges. A consistent component must be complete in its cross equalities; this fixes its equality mask. Quotient graph adjacency between distinct components is the join K_k ∨ K_{a,b}: every mixed block adjacent to every other component and row/column singles have just complete bipartite cross edges. Orientations of parallel strict edges must agree, otherwise two-cycle, so each acyclic orientation of this simple graph yields exactly one valid ternary mask for that equality partition. There is no double counting since a mask fixes its equality components. The partition count is binom(p,a)binom(q,b) k! S(p−a,k)S(q−b,k) (choose singles, partition both remaining colors into k groups, biject paired groups). The chromatic polynomial of the quotient graph is (z)_k χ_{K_{a,b}}(z−k); by Stanley's acyclic-orientation formula the orientation count is (−1)^{a+b}k! χ_{K_{a,b}}(−1−k). Consequently the exact total number of all ternary masks is
\[
\sum_{a=0}^p\sum_{b=0}^q\sum_{k=0}^{\min(p-a,q-b)}
\binom p a\binom q b (k!)^2 S(p-a,k)S(q-b,k)
(-1)^{a+b}\,\chi_{K_{a,b}}(-1-k),
\]
where S(0,0)=1, S(n>0,0)=0 and χ_{K_{a,b}}(z)=Σ_{r=0}^{a} S(a,r)(z)_r(z-r)^b (color rows in r distinct classes then independently color each column). This is a finite combinatorial corollary of the classical arrangement, not a claimed new combinatorial enumeration theorem. The k=0 term is precisely the strict mask count.

## 4. Exact strata in the actual target chart

In the analytic length coordinates (x_i,y_j,L_Z,other owners), a realizable ternary mask with c equality components lies in a relatively open subset of an affine equality subspace of codimension p+q−c: a connected equality class of s vertices imposes exactly s−1 independent equalities, and the strict comparisons impose only open conditions. The change of coordinates is an analytic local diffeomorphism onto a product neighborhood, so the corresponding local length stratum is an embedded analytic manifold of that codimension. Each such stratum has points arbitrarily near l0 as just constructed.

On a fixed stratum the actual target map C is analytic: ordinary cells there use their analytic ordinary angles, boundary-flat and strict-flat cells use their constant packets, and exterior cells are ordinary. For its tangent derivative, one may extend the constant packets in a neighborhood of a particular stratum point and extend the other ordinary angular contributions (open). These local analytic extensions have total derivative symmetric positive definite because the ordinary exterior covers every owner; adding ordinary active cells only adds PSD terms. The inverse function theorem of this local extension establishes analytic embedding of C restricted to the stratum, with analytic inverse on its image; the extension agrees identically with actual C on the stratum. The global nearby target root is already unique and continuous, so images of strata are disjoint and form the exact stratification of nearby actual generalized targets. In particular the equality codimension p+q−c is preserved in target space even though the global inverse across strata is semismooth rather than a differentiable diffeomorphism. This does not assert all strict patterns are independent or that nonrectangular subsets of equalities can be prescribed separately. It also does not identify flat-stratum generalized volume with actual hyperbolic volume.

All exact sign patterns, including impossible checkerboards, concern actual literal tilted tetrahedra and their cone targets on the constructed CRT branched covers. No claim about full-turn target membership, unrestricted min6 geometry, or global first-solve KPI.
