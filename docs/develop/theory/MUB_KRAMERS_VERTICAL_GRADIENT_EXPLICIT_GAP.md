# Explicit vertical odd derivative gap

In the actual all-independent normalized quartet and transported-circle setting of the vertical regularity lemma, fix one of the U=B,C odd constraints. Write u_j=conj(g_j) I_j g_j for its three unit imaginary transported axes at q, and V for the U,D intrinsic axis at q. The distinct values u_j·V are its literal U-anchor profile of A,U,D. Let g=min_{i≠j}|u_i·V−u_j·V|>0. By Cauchy, every side length |u_i−u_j|≥g.

At an actual odd solution n the three distinct u_j lie on the plane u·n=c, on a circle of radius R=√(1−c²)∈(0,1]. They span a nondegenerate triangle. The vertical derivative map D:n⊥→R² is the two rows u_1−u_0 and u_2−u_0. Its determinant in absolute value is their cross-product magnitude, twice the ordinary triangle area. The circumradius-area formula yields
 |det D|=|u_1−u_0||u_2−u_0||u_2−u_1|/(2R)≥g³/2.
Both rows have norm at most two, hence ||D||≤||D||_F≤2√2. The two singular values thus satisfy
                       s_min(D)≥g³/(4√2).
For the equivalent constraints written as actual normalized squared first-component differences (each =1/2 times dot difference), the bound is g³/(8√2). The metric here is the Euclidean unit-sphere orientation tangent n⊥; another quotient metric would require the corresponding constant scaling. This explicit pointwise bound removes any vertical ill-conditioning without requiring a numerical uniform lower bound on intrinsic g. It does not bound the horizontal alignment derivative or exclude critical points.
