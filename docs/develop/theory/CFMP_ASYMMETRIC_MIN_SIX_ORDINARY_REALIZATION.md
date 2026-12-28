# Asymmetric CFMP minimum-six ordinary-realization class with exact target margin (Dec29 third cycle)

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

This research contribution was developed by Alexa (AI research agent), December 29, 2026. Independent mathematical review passed after two editorial corrections, now incorporated. The exact author replay is [experiments PR #4045](https://github.com/the-omega-institute/trureturing-experiments/pull/4045), commit `dac646d72a6a17ad2749548ae3dbb38a90692659`.


29 December 2026. Library-first research at protected trureturing dev e1a8006df8673baae214e7c1bdf840a7630c8495 and source-theories dev eec8a491fe29965312b5e68b9ba820d7263863a5. Active CFMP PR inventory checked: current boundary peeling, stiffness and flat packet results are complementary, not this criterion. The source #1438 target closure and disphenoid 6/12 result is not reused as a research KPI. In fact opposite equal degree at every tetra forces a constant unordered degree triple on a connected component (each face contains one member of each opposite pair), so that earlier symmetry class alone cannot produce genuine heterogeneous connected examples. The result below abandons opposite-owner/degree equality entirely.

## 1. Exact asymmetric box criterion

Use actual finite face pairing and quotient-edge occurrence map P, with multiplicity degree d(e); a tetrahedron has six occurrence slots, so repeated owner slots count separately. Write x_e=cosh(l_e). Call an occurrence low if its owner degree is exactly six. Assume:
- Every owner has degree at least six. In every tetrahedron the low slots are pairwise opposite (hence at most two).
- For each non-low owner e, let j(e) be the largest number of its four adjacent slots that are low among all occurrences of e. Then j(e) is 0,1,2; impose d(e)≥10,11,21 respectively. Low opposite slots do not count as adjacent.

**Theorem.** Every such actual finite triangulation has a unique unrestricted ordinary hyperideal shared-length solution of the full-turn target 2π at every owner. More strongly every target k satisfying |k_e−2π|≤1/1000 for every owner has a unique ordinary solution in the same open length box
`1 < x_e < 3` if d(e)=6, and `1 < x_e < 19/11` otherwise. In the manifold setting this provides genuine prescribed geometric realization at full turn; all finite covers inherit the criterion (multiplicity, degree and local slot pattern preserved). For non-manifold pseudo-pairings the conclusion is the ordinary metric/target statement, not a claim of manifold smoothness. An optional stronger criterion replaces the coarse maximum j(e) threshold by the actual sum of occurrence-wise arccos bounds exceeding the desired target; the proof is identical.

Suppliers: actual OriginalCosineDeterminantInterface original six-cosh Gram, D1,D2,N (blob 5313a9497d36d1cd06d045384b201594656a0f55); CFMPAnisotropicAngleCorners.lean (blob e784fe5be47b009b2f34742887465202336516f3) upper_bound_iff_corners and rawCos_swap_{z,w,v}, actual finite corner transport ActualCornerTransport.lean blob 14d2b01d4f8737e8598b801f53dfcc444a1c25a8; prior #47671 (source #1393) exact attained unrestricted anisotropic Gram box minima and strict positivity iff opposite cap-product <4 (in cosh-minus-one coordinates). The latter applies to every interior point of the closed [1,3]^6 cube by taking its actual coordinate values as upper bounds, so any positive interior length vector here is genuine. Use prior Luo–Yang (arXiv:1404.5365v2) differentiable extended co-volume with gradient equal to all actual angle sums, strict positive genuine Hessians. Credit Uemura arXiv:2609.34108v1 (HTML edition) Theorems 3.2 and 5.5 for invariant-box methods; the new specific anisotropic cap assignment and exact corner certificates below are different.

At an upper true-length face with target slot r=x_e and six coordinates ordered (r,a,b,o,c,d), original raw cosine
N/[sqrt(D1 D2)], D1=r²+a²+d²+2rad−1, D2=r²+b²+c²+2rbc−1, N=ab+cd+r(ac+bd)−(r²−1)o.
All D1,D2>0 for coshes ≥1. By actual upper_bound_iff_corners, maximum raw cosine occurs at opposite o=1 and each adjacent slot independently at 1 or its cap (sixteen choices). Repeated ownership can only shrink the feasible set. Let B=19/11. For the four relevant cases, exact maximum of nonnegative raw cosine squared and an upper raw rational M are as follows; the maximum is attained at all four adjacent caps in the first three rows and at (3,1,3,1) in the fourth (checked all sixteen choices, signed raw comparison, no numerical approximation).

| r | ordered adjacent caps a,b,c,d | max squared | raw upper M |
|---|---|---|---|
|3|B,B,B,B|14400/58081|120/241|
|B|B,B,B,B|100489/164025|317/405|
|B|3,B,B,B|1875/2651|841/1000|
|B|3,B,3,B|25921/28561|161/169|

For the one-adjacent-low pattern, all four positions equivalent under original rawCos symmetries; for two low they are opposite adjacent pair a,c or b,d, equivalent under same symmetry. Exact raw bound follows by squaring if N≥0; any negative numerator is below positive M. The one rational slack 841/1000²−1875/2651=1931/2651000000>0.

Convert cosine inequalities to angular margins. For degree six, cos π/3=1/2 and 6(1/2−120/241)=3/241. For the other cases, the relevant reference angles are 2π/10,2π/11,2π/21. Use elementary π<22/7 and 0≤x≤1: cos x≥1−x²/2 and cos x≥1−x²/2+x⁴/24−x⁶/720 (alternating series; latter polynomial is decreasing on [0,1]). Thus exact lower bounds for cos(reference) minus M, multiplied by reference degree, are respectively
10[1−(22/35)²/2−317/405]=3916/19845,
11[1−(44/77)²/2+(44/77)⁴/24−(44/77)⁶/720−841/1000]=1501709/1058841000,
21[1−(44/147)²/2−161/169]=9280/173901.
All four rational margins exceed 1/1000. Since cosine is 1-Lipschitz (|cos u−cos v|≤|u−v| by mean value), each local angle is at least reference angle plus its indicated per-occurrence margin. For an owner whose degree is ≥ required reference degree, total is >2π+1/1000. For lower j occurrence than its max, use monotone table M0≤M1≤M2 so the same weakest margin applies uniformly.

Now minimize extended global co-volume minus k·l over the compact actual true-length product [0,arcosh cap_e]. The extension at zero lengths has zero angle on the selected zero owner: r=1 gives N=(a+d)(b+c) and D1=(a+d)^2,D2=(b+c)^2, so raw=1. On a lower coordinate face derivative −k_e<0, so cannot minimize there. On the upper face the actual continuous extended angle equals arccos(clamped raw), hence owner sum−k_e>0 by the bound, so an inward move strictly decreases the objective. Every minimizing vector is in the open box. There all local Gram defects are positive by #47671; the derivative vanishes in every owner coordinate giving exactly A(l)=k. Ordinary uniqueness across the whole positive space is the convex supporting-gap/strict local ordinary Hessian argument (sum of actual incidence pullbacks, every owner covered): another gradient root would give a flat direction along the connecting segment, contradicting strict positivity near genuine root. No constrained equitability or opposite owner identification assumed. At full turn, actual shared three lengths fix each right-angled hexagonal face and prescribed label gluing is an isometry, resulting in no metric cone singularity at edges; truncation faces meet smoothly and geodesically. The actual manifold topology is the usual hypothesis of hyperideal realization; no claim about arbitrary min-six pairing.

## 2. Literal heterogeneous 36-tetrahedron carrier, outside Uemura's entire one-parameter family

Use 18 positively oriented tetrahedra indexed i and 18 negatively oriented tetrahedra indexed 18+j. For each face f=0,1,2,3 glue positive tetra i's face f to negative tetra 18+p_f(i)'s face f by identity vertex labels. The four permutations:
p0=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17],
p1=[6,7,8,9,10,11,12,13,14,15,16,17,0,1,2,3,4,5],
p2=[9,17,11,15,6,12,13,4,10,5,7,0,2,8,3,16,1,14],
p3=[13,10,4,5,15,17,1,12,16,2,3,14,11,9,8,0,7,6].
Actual edge slot labeled by the two incident faces (complementary to vertex-pair convention but preserves opposite adjacency), in order (01,02,03,23,13,12). For each slot (a,b), actual quotient-edge owners are cycles of p_b^{-1}p_a on positive cells (negative cells are p_a of positive cycle), valence twice cycle length. Exact cycle length multisets are [3,3,3,3,3,3], [6,6,6], [6,6,6], [6,12], [6,6,6], [6,6,6]. Thus 20 actual owners, six valence6, thirteen valence12, one valence24. Literal 36 occurrence rows have exactly 12 of degree six-tuples (6,12,12,12,12,12) and 24 of (6,12,12,24,12,12). Every cell has exactly one low slot and all others degree at least12; criterion applies, even though different actual angle targets in first/opposite slots and two distinct unordered degree sextuples. This is not the prior uniform disphenoid case nor any single uniform local ordered degree vector.

Connected dual graph by BFS over all four face involutions. Orientation is opposite across each identity-labeled gluing, and no edge is identified in reverse (vertex labels retained). Vertex links: for each fixed label f, traverse only faces other than f, obtaining exactly one component with 36 triangles, 54 link edges, and vertex counts [8,8,12,12]. Thus Euler characteristics [−10,−10,−6,−6], genera [6,6,4,4]. The edge links are the verified cycles; vertex links are closed orientable triangulated surfaces (all local link edges paired; link vertex links are inherited edge cycles). Truncation gives connected orientable compact 3-manifold with these four negative-Euler boundary surfaces.

**Strict comparison with Uemura, not merely failure of his fixed table.** In Uemura arXiv:2609.34108v1 (HTML edition), Theorem 5.5 and Condition 5.4, common parameter C∈(3/2,1+sqrt2] gives low cap C and high cap B_n(C)=1+2 C²(1−cos(2π/n))/(1+cos(2π/n)); lower Γ_n(C)=(C+2−cos(2π/n))/(C+cos(2π/n)). At any of the six valence6 stars of our literal carrier, all four adjacent edges have degree12, opposite edges degrees12 or24 with owner incidence classes disjoint from adjacent ones (different fixed slot colors). Therefore a SINGLE permitted actual shared vector for that star sets target owner x=C, all adjacent owners q=B_12(C)=1+2(7−4sqrt3)C², and all opposite owners δ=Γ_m(C), m=12 or24. No repeated or conflicting owner assignments. Other owners arbitrary in their permitted intervals. The actual raw cosine at every low occurrence is
(2q²−(C−1)δ)/(2q²+C−1),
which is strictly >1/2 iff 2q²>(C−1)(2δ+1).
Since sqrt3<97/56, q≥1+C²/7. Since cos(2π/m)≥sqrt3/2>29/34 and C≥3/2, δ≤9/8 (multiply positive denominator to check 16≤C+17 cos(2π/m)). Hence
(C−1)(2δ+1)≤(13/4)(C−1)<2+4 C²/7≤2q².
The strict middle quadratic inequality holds for EVERY real C by completing square (minimum of 4C²/7−13C/4+21/4 positive; discriminant 169/16−12<0). The last inequality follows from (q−1)²≥0. Thus every one of the six angles is strictly below π/3 in this admissible vector and their sum is <2π. Condition 5.4 fails for every allowed C, not only the symmetric sufficient table or C0=11/5. Consequently the new exact asymmetric box criterion certifies a concrete heterogeneous triangulation that the entire stated Uemura one-parameter box family cannot certify. His paper's more general invariant-box principle is not contradicted; it is an important antecedent, and we supply new distinct caps and exact quantitative corner estimates. This is a project-specific larger geometric class, not a claim of literature priority beyond the checked comparison.

## 3. Scope and evidence

Feng–Lin arXiv:2610.25217 disproves unrestricted CFMP07 Conj.1.8 at min-six; Feng–Lin–Wu arXiv:2612.24869's general min≥7 result is external and not ours. The theorem here establishes a strict nonuniform geometric class still containing valence6 owners; explicit connected witness outside Uemura's Theorem5.4 parameter family, unique ordinary full-turn solution, and uniform target neighborhood. The analytic global co-volume and actual gluing proof is written, not claimed fully Lean formalized. Native endpoints check actual original raw cosine box inequalities and exact rational margins/comparison, with native literal carrier gated separately. Replay is exact fractions, integer cycles, and explicit rational polynomial comparisons. No numerical solution used. The exact author replay passed 64 corners, 20,000 rational box checks, 216 actual face-owner identities, DSU quotient with 20 owners, link genera 6,6,4,4, and 915 rational controls of the all-parameter comparison.

## 追加锚（本行以下为增补区）
