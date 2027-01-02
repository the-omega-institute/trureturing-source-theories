# Quantitative logarithmic shared-length escape from global corner-area budget

This supplements previously accepted global variational-volume concentration (#2255), rather than restating its fixed-length cutoff result or Jensen bound. Prospective target reported before proof: use the actual fixed total corner deficit to derive density-one logarithmic length growth. Assume the same actual finite min{6,7} ideal triangulation of compact orientable M, every ideal vertex link negative Euler characteristic, N tetrahedra, h=−χ(M)>0, E=N−h owners. Positive generalized zero-curvature length realizations exist by Feng–Lin Lemma2.4 and Luo–Yang Thm6.3; every such realization has maximizing angles. Use already established prior concentration bound on the number B of bad tetrahedra: for cutoff ε=π/12, B ≤ [πh/3+πh(1+log(2N/h))]/c_{π/12}, with the same strictly positive carrier-independent compact gap constant. We do not count all generalized realizations as geometrically valid. All not-bad tetrahedra have all six angles strictly within ε of π/3 and hence are genuine (flat pattern has zero angles). Call them good.

## 1. Actual fixed total deficit and strict local link inequality

Let δ_{σ,i}=π−Σ_{j≠i}α_{σ,ij}≥0 be the truncation corner deficit for every local vertex i of every tetrahedron σ, interpreted as actual hyperbolic triangle area for genuine cells, nonnegative algebraic deficit for generalized flat cells. Count all 4N corners. Each local edge angle occurs twice in the four sums and each owner has total angle2π. Hence exactly
  Σ_{σ,i} δ_{σ,i}=4πN−2·2πE=4πh.
No assumption of ordinary realization needed. Flat cells have all corner deficits zero, still included correctly.

Fix a good tetrahedron and a face ijk. Write a=l_ij, b=l_ik, c=l_jk for literal positive shared lengths in this face, and define the real face-corner height u_i^{ijk}=(a+b−c)/2. This height need not have an assumed sign. The face side along the truncation at vertex i has length x, opposite one of the three angles A,B,C of the truncation triangle there; these angles lie between π/4 and 5π/12 by the chosen ε, and δ=π−A−B−C is its actual area. Hyperbolic angle cosine law:
  cosh x−1 = [cos C+cos(A+B)]/(sin A sin B)
          = [cos C−cos(C+δ)]/(sin A sin B) ≤ 2δ.
Indeed sin A sin B≥1/2 (all A,B between π/4 and 5π/12<π/2); cos C−cos(C+δ)=∫_C^{C+δ} sin t dt ≤δ. Sum A+B+C<π for genuine triangle, hence δ>0 and no sign issue.

The exact right-angled hexagon formula for the face gives
  cosh x−1 = [cosh(a−b)+cosh c]/(sinh a sinh b)
            ≥ 2 exp(c−a−b) = 2 exp(−2u_i^{ijk}).
Derive using cosh a cosh b−sinh a sinh b=cosh(a−b), cosh c≥exp(c)/2 and 0<sinh a sinh b≤exp(a+b)/4. No condition u_i≥0 is used: exponential identity and bound hold on all positive a,b,c. Combining,
  exp(−2u_i^{ijk}) ≤ δ_{σ,i}.
There are exactly three such heights per local corner i (its three incident faces), hence twelve per good tetrahedron. Thus summing only good cells,
  Σ_{good σ} Σ_{incident face-corners (ijk,i)} exp(−2u_i^{ijk}) ≤ 3 Σ_{good σ,i} δ_{σ,i} ≤12πh.
This is the exact nonlocal height budget.

## 2. Strong actual edge exponential budget

On a single face ijk, u_i+u_j=l_ij exactly and AM-GM gives exp(−l_ij)≤[exp(−2u_i)+exp(−2u_j)]/2. Sum over its three edges; each of three heights appears twice on the RHS with coefficient1/2, hence
  Σ_{edges in face} exp(−l) ≤ Σ_{face corners} exp(−2u).
Summing four faces per good tetrahedron counts every local edge exactly twice, including when local edge labels identify globally. Thus
  Σ_{good σ} Σ_{6 local e} exp(−l_e) ≤6πh.
This is actual shared owner lengths and incidence multiplicity, not independently assigned local heights. Every good tetrahedron with some local edge l_e≤L contributes at least exp(−L) to the LHS. Therefore for any real L,
  # {σ having some edge length ≤L} ≤ B+6πh exp(L).
Similarly number of face-corner occurrences in good cells with height u≤U ≤12πh exp(2U), and number of all tetrahedra having a face height≤U is ≤B+12πh exp(2U) if heights are defined as the same linear combinations even in flat cells. We never use the hyperbolic link formulas on bad/flat cells.

As a further exact consequence, if N_good=N−B>0 then Jensen for exp(−l) gives the arithmetic mean of the 6N_good good edge occurrence lengths at least log(N_good/(πh)). Since all original lengths positive, the total owner-incidence sum is finite and strong lower bound holds on the good portion uniformly at all generalized zero-curvature realizations.

## 3. Density-one logarithmic lower growth

For any η∈(0,1), take L=(1−η)log(N/h). Then the fraction of tetrahedra having any local edge length at most L is at most
  B/N + 6π(h/N)^η
  ≤ [πh/3+πh(1+log(2N/h))]/(Nc_{π/12}) + 6π(h/N)^η.
Consequently along ANY hypothetical actual carrier sequence with h/N→0, density one of tetrahedra has all six original shared lengths greater than (1−η)log(N/h). This is stronger than fixed-R divergence. Likewise for 0<η<1/2 take U=(1/2−η)log(N/h); bad-height tetra fraction ≤B/N+12π(h/N)^{2η}, so density one has all twelve face heights above U. No uniform upper growth estimate asserted. All logarithms have dimensionless N/h, and no decimals/constants numerically fitted.

For global owners, every owner has degree≥6 and any short owner has every occurrence in a short-edge tetrahedron. Thus #short owners≤#short-edge tetrahedra by 6 occurrences per tetrahedron, and E=N−h, so the owner density of sub-logarithmic lengths also tends to zero.

## Scope
This sharp logarithmic scale lower bound comes from the literal global area deficit and two exact hyperbolic triangle/hexagon cosines, not a new use of the variational upper bound beyond its existing guarantee of few bad tets. It is a substantive necessary condition for hypothetical fixed-topology unbounded actual min{6,7} triangulations; it does not itself construct them, prove all metrics geometric or equate generalized variational volume to manifold volume. Positive generalized lengths are not claimed to be those of M's true hyperbolic metric in the presence of collapse. Literature input and physical scope unchanged from accepted prior global concentration theorem: https://arxiv.org/html/2610.25217v3 Section2; https://arxiv.org/pdf/1404.5365 Thm6.3. No remote edits or compiler.
