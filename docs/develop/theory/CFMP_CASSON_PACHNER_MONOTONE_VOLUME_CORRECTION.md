# Exact monotone ideal Pachner volume transfer, sharp shear gap, and a correction to Maria–Rouillé

## Scope and primary provenance
Casson's volume inequality for arbitrary angled ideal triangulations remains open; Ge arXiv:2609.27635v1 Remark6.2 explicitly retains this scope despite claiming existence of a geometric triangulation. Futer–Purcell et al., survey of hyperbolic knot theory, §4, and Guéritaud's angle-structure notes state the same conjecture. The stronger generalized signed-slope/Dehn-filling inequality was separately refuted; not the claim here.

Clément Maria and Owen Rouillé, *Localized Geometric Moves to Compute Hyperbolic Structures on Triangulated 3-Manifolds*, ESA 2022, LIPIcs 244, article78, §5.1 Definition8, Lemma9 and Remark10 (https://drops.dagstuhl.de/storage/00lipics/lipics-vol244-esa2022/LIPIcs.ESA.2022.78/LIPIcs.ESA.2022.78.pdf#page=7) explicitly say the 3→2 move preserving outside angles decreases the hyperbolic volume when the shear singularity is present. The preceding preprint *Computing complete hyperbolic structures on cusped 3-manifolds*, Remark5.7, has the same orientation/wording. Here their volume means sum of ordinary positive ideal tetrahedron Lobachevsky volumes, not algebraic signed shape volumes with negative tets or a selected arbitrary new 2→3 angle vector. Their Definition8 and Lemma9 unambiguously start with three tetrahedra in the 3→2 direction. We prove that for the strict positive angle setting of this remark the direction is the opposite: canonical 3→2 angle transfer **never decreases and strictly increases precisely when the initial three-cell shape has nonzero central shear**. We also give a sharp uniform quantitative gain and conditional global Casson path inequality. No full Casson or geometric-Pachner connectivity claim.

Primary classical suppliers: ideal Lobachevsky formula and its strict angle concavity (Casson–Rivin; Guéritaud angle notes, and original ideal shape literature); classical Schläfli with decorated signed ideal lengths; the explicit angle-transfer feasibility itself is already Maria–Rouillé Lemma9, and also Kashaev's angled Pachner moves. The signed geometric five-term dilogarithm identity is classical; we use ordinary convex bipyramid geometry and concavity, not assert arbitrary shape equality. Protected org search "Casson Maria Rouille 3-2 volume Pachner" and related terms found no matching proof. Primary bounded search found their stated decrease and other angle-preserving moves, not this exact correction and uniform gap. No worldwide-first claim or separate public-open-problem KPI.

## 1. Literal strict 3→2 transfer and geometric witness

Use an abstract triangular bipyramid with three base vertices v_0,v_1,v_2 and apices d,e, indices modulo3. The 3-tetrahedron triangulation has cells T_i=(d,e,v_i,v_{i+1}) about its new interior edge de. Assume a genuine combinatorially legal local 3→2 move (these three tetrahedra distinct in the actual quotient, central edge degree3 with its usual bipyramid link). Outer faces of the block may have identifications in the global manifold; all argument and angle sums below count their literal occurrences, so replacing the abstract block relative to its boundary with unchanged outer face maps suffices. No assumption of a geometric original manifold triangulation or central shear closure.

In T_i label the three opposite angle pairs by
\[
θ_i=α_{de}=α_{v_i v_{i+1}},\quad
φ_i=α_{d v_i}=α_{e v_{i+1}},\quad
ψ_i=α_{d v_{i+1}}=α_{e v_i}.
\]
Strict positivity, θ_i+φ_i+ψ_i=π, and Σ_i θ_i=2π are exactly the local angle hypotheses. The 2-cell bipyramid with upper ideal tetrahedron d v_0v_1v_2 and lower e v_0v_1v_2 must have angles on the upper and lower apex slots, respectively,
\[
u_i=φ_i+ψ_{i-1},\qquad w_i=ψ_i+φ_{i-1}.
\]
These are positive and each triple sums to Σ(φ_i+ψ_i)=π, so each is an ordinary ideal angle triple. Rim edge v_i v_{i+1} is opposite apex edge to v_{i+2}; the sum of its two new angles is u_{i+2}+w_{i+2}=(π−θ_{i+2})+(π−θ_{i+1})=θ_i. Thus all nine outside edge angle sums match the original three cells exactly. Consequently this transfers an entire global angle structure through the legal 3→2 move, even if some outside edge owners coincide, since all occurrences preserve their own sum before quotienting. This linear feasibility calculation is the known Lemma9; it does not yet compare volume.

Take the two literal ideal tetrahedra with these angle triples, glued along their common ideal face by its isometry matching the three vertices, on opposite sides of its plane. Around rim edge v_i v_{i+1} the union's interior dihedral angle is θ_i∈(0,π). The resulting ideal bipyramid is convex, and the ideal segment de crosses the interior of the common ideal triangle. Here is a direct geometric verification avoiding assumptions about shear: in the Klein projective affine model, take the 2-dimensional quotient along a chosen rim edge line. The original base triangle's interior lies on one ray of the projected base line. The two apices project into the two opposite open half-planes; around the rim edge their two rays make angles totaling the sum of the actual dihedral angles through the interior base ray, a value <π. Convexity of the sector (whether its opening is <π) is invariant under the invertible local linear coordinate change from a perpendicular hyperbolic tangent disk to this projective plane. Thus the projected segment joining the two apex points crosses the projected base line on the interior ray, not its opposite and not the origin. Equivalently its intersection with the base face plane lies strictly on the interior side of this rim line. Apply this to all three rim edges to conclude that the actual segment de crosses the strict base triangle interior. This also proves convexity: in an affine model, a convex combination of both apex points and base points can eliminate one apex using their segment intersection with the base; the remaining point lies in one of the two old tetrahedra. Hence their union is the convex hull of the five points.

The same convex hull has a genuine subdivision into three positively oriented ideal tetrahedra around de: if z is the segment's crossing point, triangulate the base into the three triangles z v_i v_{i+1} and cone to the two apices; each pair of cones is exactly the corresponding tetrahedron d e v_i v_{i+1}. The new diagonal is interior and all three tets nondegenerate. Call their actual angle datum α*. It has precisely the old outside edge sums and full interior sum 2π at de. Its literal geometric volume equals the volume of the two-cell bipyramid, by partition of a convex polyhedron. This is an actual finite-volume ideal polyhedron, not an approximate angle-only witness.

## 2. Sharp one-parameter volume comparison and shear

Fix these outside sums, including the θ_i rim values. All strict three-tet assignments in the fiber have fixed θ_i, and any variation has dψ_i=−dφ_i by the tetrahedral relation; the upper sums imply dφ_i−dφ_{i-1}=0, so every φ_i changes by the same scalar t and every ψ_i by −t. Conversely these changes preserve all outside sums and all local equations. The allowed t interval is open, given by positivity of the six angles φ_i+t,ψ_i−t. It contains both the initial angles and α*. Set t*=parameter of α*.

Fix arbitrary horospheres at the five vertices of the actual convex ideal bipyramid and restrict them to its three-cell genuine subdivision. For that geometry decorated signed lengths agree on all occurrences of each bipyramid edge. Schläfli along the fiber gives derivative of total ordinary volume zero at t*: for every outside edge its local angle-sum variation is zero, and the de total angle is fixed. Alternatively the real interior shape holonomy is exactly1 at the geometric subdivision. The sum of ordinary ideal volume functions is strictly concave on this interval, so α* is the unique maximum, and the canonical 3→2 transfer volume is this maximum. Thus the transfer cannot decrease the volume; if starting angles differ from α* it strictly increases. This proves the opposite direction to the literal Remark10 claim.

More quantitatively, using Λ'(x)=−log(2sin x) and Λ''(x)=−cot x, the total three-tet volume f has derivatives
\[
f'(t)=\sum_i\log\frac{\sin(ψ_i-t)}{\sin(φ_i+t)},\qquad
f''(t)=-\sum_i\frac{\sin θ_i}{\sin(φ_i+t)\sin(ψ_i-t)}.
\]
Indeed cot u+cot v=sin(u+v)/(sin u sin v) and u+v=π−θ_i. Since the product sin u sin v at fixed sum π−θ_i is at most cos²(θ_i/2),
\[
-f''(t)\ge2\sum_i\tan(θ_i/2)\ge6\tan(π/3)=6\sqrt3 .
\]
The last inequality is convexity of tan on (0,π/2), with Σθ_i=2π. Constant 6√3 is sharp at θ_i=2π/3 and φ_i=ψ_i=π/6. Integrating this uniform strong concavity around t* (f'(t*)=0) and using its supporting-parabola estimate at t gives the exact two-sided gain control
\[
3\sqrt3\,|t-t^*|^2\le f(t^*)-f(t)\le\frac{(f'(t))^2}{12\sqrt3}.
\]
For the upper bound maximize f'(t)Δ−3√3 Δ² over Δ; no assumption on the shape of the interval is needed since the actual maximizer belongs to it. The lower quadratic coefficient is sharp as t→t* in the symmetric case. Equality of volumes iff t=t*, equivalently f'(t)=0. The real shape-shear product around de is ∏ sinφ_i/sinψ_i up to reciprocal according to orientation convention, by the ideal triangle sine law giving shape modulus on central edge. Thus f'(t)=0 is precisely absence of real central shear; no peripheral equation is used. In the local actual redivision the shapes are all positive and agree along edge geometry, so this is consistent with zero shear. If the starting shape ring has the shear singularity of Remark10 it differs from α* and the canonical reduction gain is strictly positive, not negative.

## 3. Strict actual example, no inverse-direction ambiguity

Take the classical geometric two-regular-ideal-tetrahedron triangulation of the figure-eight knot complement (Thurston, The Geometry and Topology of Three-Manifolds; Jessica Purcell, Hyperbolic Knot Theory, Ch4 Example4.8; Choi 2004, *Positively oriented ideal triangulations on hyperbolic three-manifolds*, Example3.3). Start with one of its shared faces between the two distinct model tets. Their abstract two-tet block glued along that face is the above convex ideal bipyramid; other outside face identifications are retained. Replacing this block by its 3-cell subdivision relative to its six boundary faces is a legal ideal triangulation of the same manifold; the new interior edge has exactly its three cell occurrences and is not identified to outside edges by any retained boundary gluing. This is literal topology, not a claim the entire block embeds in the quotient without boundary identifications.

Here θ_i=2π/3 on each central/rim edge and the geometric 3-angle fiber point is φ_i=ψ_i=π/6 by rotational and reflection symmetry, or the unique stationary point. Perturb the fiber by t=π/12:
\[
θ_i=2π/3,\quad φ_i=π/4,\quad ψ_i=π/12
\]
in all three cells. This is an actual strict global angle structure on the new triangulation: the upper/lower apex outside totals remain π/3, rim totals 2π/3, and central total 2π. Any outside coincidences from the original 2-cell figure-eight face pairing preserve their occurrence totals. The derivative is 3 log(sin(π/12)/sin(π/4))<0, so the central shear is nonzero. Canonical 3→2 reduction returns exactly the two regular tets and strictly raises angle volume to their actual 2v3, with gain at least √3 π²/48 by the sharp quantitative theorem. This explicitly refutes the stated decreasing orientation on an actual global triangulation satisfying the strict hypotheses, not a hypothetical local ring or an inverse move. The comparison is volume of positive ideal angle assignments just as in Remark10, not algebraic volume of a nonpositive shape solution.

## 4. Global partial Casson consequence and precise limitation

For any ideal triangulation T admitting a strict angle structure and any legal 3→2 move producing T', the canonical transfer maps every strict angle structure to a strict angle structure on T' and has nondecreasing volume. By continuity of the extended tetrahedral Lobachevsky volume on the closed angle simplices and density of strict points in the closure (convex combination with one strict structure), the maximum angle volume on T cannot exceed the maximum on T'. This is a global volume monotonicity under reductions, not mere local feasibility.

In the 2→3 direction, when the two given strict tetrahedra have all three common-face edge sums <π (Maria–Rouillé Lemma9), the same convex bipyramid construction supplies a **choice** of new positive angles with identical outside data and exactly the previous volume. Arbitrary choices in the new angle fiber may have strictly lower volume; no claim that every 2→3 transfer is nondecreasing. When the condition fails, strict preserving transfer may be impossible; nothing here enforces the condition at a global maximum.

Hence for any initial strict angle assignment α_0 on a cusped finite-volume hyperbolic M, if there exists a finite sequence of legal local moves transporting strict angle assignments by the actual equal-volume witness on each 2→3 and by the canonical reduction on each 3→2, ending at a triangulation that admits a genuine complete geometric ideal realization (not necessarily the final transported α itself), then the classical Casson–Rivin maximum theorem on that final triangulation yields
\[
\operatorname{Vol}(M)-V(α_0)\ge3\sqrt3\sum_{\text{3→2 reductions}}|t_j-t^*_j|^2\ge0.
\]
Thus the desired Casson inequality follows for precisely this reachable class, with a quantitative gap. It also shows a cycle in the angle-preserving process cannot return to the original maximizing angle volume after a nonzero shear-fixing reduction. This is not a proof that all angled triangulations admit such a trajectory; the connectivity of strict-angle triangulations under positive Pachner moves is a separate problem and even that connectivity does not automatically guarantee move feasibility at arbitrary starting volume or absence of intermediate volume loss from other angle changes. Full Casson remains open here. No new public first-solve KPI.

## Evidence boundary
Exact companion replay checks the entire linear angle map/fiber on rational π-scaled assignments, strict symmetric global witness boundary sums, analytic derivative sine identities and sharp extremum coefficient, and literal boundary occurrence cancellation for symbolic repeated labels. The proof of actual convex bipyramid partition, Schläfli and strict concavity is written mathematics. This replay does not reconstruct the classical figure-eight face tables or claim native Lean formalization.
