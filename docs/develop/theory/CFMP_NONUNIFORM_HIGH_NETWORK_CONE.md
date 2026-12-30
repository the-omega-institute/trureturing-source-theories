# Nonuniform cone-target ordinary region on connected residual high-owner networks

## Scope, suppliers, and theorem
Follow-up to connected high-owner residual low-star theorem #1767/#4370 and the actual even-valent high-graph realization (dec31-cfmp-even-high-graph-realization.md). The new result is an explicit nonlinear geometric **region of prescribed cone angles**, not simply openness at the ordinary fullturn point. Positive low targets can exceed 2π by nearly 0.872π, independently per low label; high targets need not coincide with one another. Same actual carrier hypotheses as #1767: a closed finite face-paired pseudo-triangulation with unreversed edge stars and negative-Euler orientable vertex links, distinguished high owners H and all other owners private low blocks. Each private e has complete actual three-cell star with local edge rows (01,02,03,23,13,12)
```
(B,e,e,A,A,B)
(B,B,A,e,A,e)
(e,B,B,e,A,B)
```
up to true independent vertex reframings and blockwise exchange A,B. All other cells mono high or balanced two-high-only (at least two occurrences of each). The graph of high endpoints is connected. Use actual protected OriginalCosineDeterminantInterface (dev blob5313a9497d36d1cd06d045384b201594656a0f55 verified), the previous cross-split and selected dominance #1715, and the exact same genuine positive generalized extension, not a new proxy.

Denote prescribed cone-angle totals by k_j, and put θ=arccos(1/5), hence 5π/12<θ<π/2. Require:
* each high owner h: 0<k_h≤2π;
* each low e: 0<k_e≤2π+2θ;
* if k_e<2π then its block has at least one high endpoint with k_h≤π. In particular the entire hyperrectangle k_H∈(0,2π], k_L∈[2π,17π/6] is included without this extra endpoint condition.

If these targets admit a strict angle allocation (six positive literal angles per cell, each corner budget strictly below π, exact owner totals), then there exists a unique genuine ordinary hyperideal metric with EXACTLY these prescribed cone angles. For actual even-degree-network carriers every target in the stated hyperrectangle, even extended to k_L≤2π+2θ, automatically has a strict allocation, with all choices independent. This is a prescribed cone-metric result, not a complete smooth manifold assertion when some cone angles differ from 2π. No general CFMP or classification of all possible target vectors.

## 1. Prescribed-target minimizer, including targets above 2π
Use Feng Luo and Tian Yang, "Volume and rigidity of hyperbolic polyhedral 3-manifolds", arXiv:1404.5365v2, https://arxiv.org/pdf/1404.5365 (published J. Topology, doi:10.1112/topo.12046). This is the all-target result, not relying on a fullturn-only extension. Section 2.1 defines closed pseudo-triangulations by pairwise affine face identifications of finitely many Euclidean tetrahedra; edge classes are the corresponding quotients, so literal repeated-edge occurrences are allowed. Section 6 Definition 6.1 defines the positive angle assignment space B_k for arbitrary nonnegative cone-angle vector k, with strictly positive literal angles and strict vertex sums. Theorem 6.3(a,c) gives a maximum-volume assignment and a generalized positive-length metric attaining it whenever B_k is nonempty; no hypothesis k≤2π. It explicitly gives l in R_{>0}^E. The generalized positive type classification (section4, Proposition4.4 and Corollary4.9, with the actual original-cosine interface above) is ordinary or flat with one opposite pair equal π and other angles zero. Ordinary implies each angle strictly positive and each corner sum strictly below π. Global uniqueness once the metric proved ordinary follows from their Theorem 5.1, curvature map injective with curvature2π−k, again without requiring k≤2π. Equivalently global convexity plus positive local Hessian at ordinary metrics gives uniqueness with injective stacked owner restriction. We now prove that every generalized metric attaining these targets is ordinary.

## 2. Global cap propagation with nonuniform targets
Count selected π slots at each owner, with literal multiplicity. Every owner cap is two because all targets strictly below3π (low upper 2π+2θ<3π, highs≤2π). If a high owner h has two selected units, its target necessarily equals2π, and hence every incident cell flat. Every block at h contains it in all three cells, so these three cells flat give six selected units in total among exactly three owners (two highs and the private low). All caps two, so each receives two units. In particular the other endpoint is saturated (its high target=2π); if the low target differs from2π, impossible since its complete star now consists of those flat cells and gives exactly2π. Thus saturation propagates through the connected endpoint graph, making every high saturated and every cell flat. But an all-flat metric has total cone-angle sum exactly 2π times the number of cells, whereas the strict original allocation has strictly less than this (each local sum<2π by summing the four corner budgets, each edge counted twice). Contradiction. Thus every high owner has cap ONE in any feasible flat state.

Additionally if a high target is strictly less than π it carries zero selected units automatically. If equal to π and it carries one selected unit, then every incident cell flat (it has no residual), in particular all three cells of one incident block. Those cells give six units over its two highs and one low where caps at most1,1,2 respectively. Contradiction. In the vacuous connected one-high/no-block case, a mono high cell flat would itself have two selected units, excluded; thus the same zero rule holds there. Therefore k_h≤π prevents any selected unit. For the high-only cells, monochromatic flat violates cap1, and in balanced two-high rows any distinct-high opposite flat pair is excluded by the previous actual balanced cross-split theorem. These are ordinary.

## 3. Local exact branch enumeration without low-saturation premise
Fix one complete block, with x=cosh l_A,y=cosh l_B,z=cosh l_e, all >1. Since low targets can exceed2π, DO NOT impose that e with two units is saturated. With high caps1,1, low cap2, use exactly the old finite true-frame necessary tests:
(i) cross pruning via original N positive under rank-dominance of transverse products (see #1765);
(ii) selected-packet monotone implication #1715 across the three cells, increasing selected lengths and decreasing transverse lengths (all true frames).
Enumerate six weakly respected total orders of x,y,z (ties broken arbitrarily) and 64 possible states in each order; state value −1 ordinary or j=0,1,2 chosen opposite pair j,j+3. Check all24 true vertex permutations. Drop BOTH the previous exclusion of low2 with any ordinary cell and previous count1 requirement, since these no longer hold in general. Exact replay leaves precisely five nonempty states:
```
A<B<e       (−1,−1,0)  counts (0,0,2)
B<A<e       (−1,−1,0)  counts (0,0,2)
B<e<A       (−1,−1,0)  counts (0,0,2)
B<e<A       (−1,−1,1)  counts (1,1,0)
e<B<A       (−1,−1,1)  counts (1,1,0).
```
All order notation is non-strict for the actual lengths, with the indicated ordering of labels for comparison tests. No other cell geometry or other length label enters this local test. Counts in lexicographic label orders (A,B,e)=(0,1,2) are (1,0,1,2,0,1).

In the last two states the third cell selects both highs, giving no low π. If k_e≥2π, the required low residual must come from the adjacent low pairs at vertex0 of the first cell and vertex2 of the second. Each such ordinary sum strictly below π; total strictly below2π, contradiction. If k_e<2π, by the stated target condition one endpoint high has k_h≤π and cannot carry any selected π, contradiction. Thus no high-high state.

The first three states have only the third cell flat selecting both low opposite occurrences (slots0,3), leaving the first and second ordinary and required residual k_e−2π. When k_e<2π this already violates the target. For k_e≥2π, exclude by next exact metric bound. Merely using angular fractional matching capacity would not supply a lower residual here; the actual hyperbolic metric relation is needed.

## 4. Exact two-adjacent-angle lower bound in low-low flat branch
Third row in original protected target frame (r,a,b,o,c,d)=(z,y,y,z,x,y). Its actual raw cosine numerator from OriginalCosineDeterminantInterface is
```
N = ab+cd+r(ac+bd)−(r²−1)o
  = (1+z)y(x+y)−z(z²−1).
```
Since edge0 has generalized angle π, raw cosine≤−1, and denominator strictly positive, N<0. Hence
  y(x+y)<z(z−1).
This implies z>y (otherwise left>y², right<y²), and x<z(z−1)/y−y<z(z−1)−1 using y>1.

The ordinary first row (B,e,e,A,A,B) at original vertex0 has truncation triangle with vertices the feet on 01,02,03. The triangle angles are exactly the dihedral angles at corresponding original edges: γ for B(01), α,β for low e(02,03). Its side L opposite γ (between feet on 02 and03) has
  cosh L=(x+z²)/(z²−1)
         <(2z²−z−1)/(z²−1)=(2z+1)/(z+1)<2.
This is the right-angled-hexagon truncation side formula β(u,v;w)=arcosh[(w+uv)/sqrt((u²−1)(v²−1))] from the actual side supplier #1729/#1746, with w opposite edge23. One side opposite a low angle, the one between 01 and03, uses labels (y,z;x) since edge13=A; it is strictly longer than L, by the same exact incident-monotonicity of the formula (strictly decreasing in either incident variable >1 with other fixed and w>1), because y<z. Thus one of α,β is strictly larger than γ by same-triangle side/angle ordering. In particular γ≤α+β=S. The truncation triangle is genuine positive ordinary, so α,β,γ>0 with sum<π.

Suppose S≤θ=arccos(1/5). Then cosγ≥cos S≥1/5, and product sinα sinβ≤sin²(S/2)=(1−cos S)/2 by cos(α−β)≤1. The hyperbolic cosine law for angles gives
```
cosh L = (cosγ+cosα cosβ)/(sinα sinβ)
       = 1 + (cosγ+cos S)/(sinα sinβ)
       ≥ 1 + 4 cos S/(1−cos S)
       ≥ 2.
```
Contradiction. Therefore S>θ. No angles frozen or assumed independent. The second ordinary row (B,B,A,e,A,e) is exactly the same labelled shape as the first: permutation p=[1,2,0,3] maps its vertices to first-cell vertices; direct literal edge labels match all six and p(2)=0. Thus its two incident low angles have the same sum S. Their total residual is >2θ, while the prescribed k_e−2π≤2θ. Contradiction. This eliminates every remaining state and concludes ordinary existence and uniqueness.

For the convenient rational-multiple-of-π box, cos(5π/12)=(√6−√2)/4>1/5, hence θ>5π/12 and k_e≤17π/6 implies k_e−2π≤5π/6<2θ. No numerical angle approximations used.

## 5. Uniform strict allocation on the actual even-degree graph family
In the actual even-degree graph family every low has degree6 and every high degree≥48. For arbitrary targets in the theorem's range distribute k_j/D_j to every literal occurrence of owner j, normalized by π. Owner totals exactly as prescribed and all positive. For rational endpoint 17π/6, each low occurrence≤17/36, each high≤1/24, and at most two low occurrences per corner. Thus corner sums≤2(17/36)+1/24=71/72<1; one or zero lows only decreases the maximal bound. For the full sharper endpoint, θ<7π/16 because cos(7π/16)=sin(π/16)<π/16<1/5 (π<16/5). Hence low normalized occurrence ≤(2+2θ/π)/6< (2+7/8)/6=23/48, and two low plus high≤2(23/48)+1/24=1 with STRICT low inequality (all-high/one-low strict separately). This verifies strict angle existence automatically over the entire sharper hyperrectangle and the allowed weak-low extensions. Thus one may simultaneously prescribe arbitrary individual high angles down to any positive angle and each individual low angle up to 2π+2 arccos(1/5), in the stated region, on carriers of arbitrarily large high graph and no universal high. This is substantially more than IFT around individual fullturn solutions.

## 6. Exact replay and boundary
Companion dec31-cfmp-nonuniform-high-network-cone-replay.js reuses the old actual block enumeration with the two fullturn-only restrictions removed, asserts exact five states/counts and true vertex reframing. It checks 205,379 integer x,y,z panels in [2,60]^3, exact literal numerator expansion and all 66,952 negative-N cases for z>y, cosh L<2 and strict squared truncation side comparison; rational corner bound exact. The inequalities in section4 prove all positive real coshes independently of the finite controls. No assumption every allowed negative-N panel is ordinary or is an actual feasible flat state. No claim maximality/sharpness of the cone region, no unrestricted multi-owner CFMP.
