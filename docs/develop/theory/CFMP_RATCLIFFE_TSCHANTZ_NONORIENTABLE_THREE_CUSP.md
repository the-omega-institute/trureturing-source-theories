# Nonorientable three-cusped 3-transitive hyperbolic 3-manifold from six ideal octahedra
## Affirmative answer to Ratcliffe–Tschantz §7 Question 2

**Theorem.** There exists a connected complete nonorientable finite-volume hyperbolic 3-manifold with exactly three cusps, all with torus cross-sections, such that its full isometry group induces S3 on the cusp set. It is made by gluing six regular ideal right-angled octahedra and has volume 6v_oct.

**Literal public question.** Ratcliffe–Tschantz, *Cusp transitivity in hyperbolic 3-manifolds*, arXiv:1912.04192v1 https://arxiv.org/pdf/1912.04192, Geometriae Dedicata 2020 https://doi.org/10.1007/s10711-020-00552-4, §7 p11 Question 2 asks whether there are nonorientable hyperbolic 3-manifolds satisfying their Theorems 2,3 or4. Theorem4 covers 3-transitive but not 4-transitive; their allowed 3-cusp permutation group is S3. Our literal nonorientable 3-cusp manifold realizes that case. This is not a claim that any 4- or 5-transitive nonorientable example has been constructed, nor a claim classifying all nonorientable examples. Their question is existential over the union of Theorems 2–4, rather than asking separately for each k. Their Theorem2 concerns orientable cusp links, not orientability of whole manifold; our stronger torus-link claim causes no contradiction. This is separate from their Problem2 possible 2-transitive cusp counts and §7 Question1 uniqueness.

## 1. Exact marked octahedra and all face gluings

Take six copies of the standard regular ideal hyperbolic octahedron, labeled g∈S3. In the Klein ball its ideal vertices are ±e_0, ±e_1, ±e_2. We identify a physical vertex with (a,x), meaning axis a∈{0,1,2} and sign (-1)^x, x∈{0,1}. Every face f=(f0,f1,f2) contains exactly one vertex of each physical axis.
Permutations are composed (gh)(i)=g(h(i)); g acts on bit triples by (g·t)_{g(i)}=t_i. In copy g use orbit face index t=g^{-1}·f. Index the bit triples by ordinary binary integer t=4t0+2t1+t2, and the six permutations in lexical order
$$
g_0=012,\quad g_1=021,\quad g_2=102,\quad g_3=120,\quad g_4=201,\quad g_5=210.
$$
The table is a literal pairing rule: face (g,t) is paired to face (g h_t,u_t), i.e. the corresponding physical triples f=g·t and f'=gh_t·u_t. The three face vertices are identified by **the same physical axis label**. The table is
| t | u_t | h_t (one-line permutation) |
|---|---:|---|
|0|3|102|
|3|0|102|
|1|4|120|
|4|1|201|
|2|7|120|
|7|2|201|
|5|6|210|
|6|5|210|
Since u_{u_t}=t and h_{u_t}=h_t^{-1}, this is a fixed-point-free involution on all 48 faces, yielding 24 pairs. Every face map is an actual hyperbolic isometry: the coordinate sign changes sending (-1)^{f_a}e_a to (-1)^{f'_a}e_a are an orthogonal symmetry of the Klein ball, hence of the regular ideal octahedron, and restrict to the required triangular-face isometry. We use the usual metric face identification (placing opposite interiors on opposite sides in the resulting local hyperbolic structure). Connectivity of the six-cell dual graph follows because the pair transitions from each g include right multiplication by (01) and (012), which generate S3.

## 2. All edge circles are literal four-sector cycles with no reversal

An edge inside a copy is specified by distinct physical axes a<b and sign bits x,y. Its two incident faces have the missing axis c sign z=0,1. A directed normal edge state is (g,x,y,z), meaning leave through that physical face. Apply the displayed pairing to f=(f_a=x,f_b=y,f_c=z), producing (g',f'). The next edge state is (g',f'_a,f'_b,1−f'_c), i.e. leave the other incident face of the new edge. This is the actual alternating face crossing, not graph adjacency without direction.
For axes (0,1), the six directed circuits (each row closes to its first entry) are listed below; g is the lexical number 0–5 and state fields are g,x,y,z:
$$
\begin{array}{cccc}
0000&2100&1110&3010\\
0010&3110&1100&2000\\
0100&4011&2111&5011\\
0110&5100&2011&4100\\
1000&4111&3000&5111\\
1010&5000&3100&4000
\end{array}
$$
For readability, the row 1 states are (0,0,0,0),(2,1,0,0),(1,1,1,0),(3,0,1,0), etc. Direct substitution of the gluing rule verifies every transition. The six rows contain all 24 local edge occurrences of axes (0,1), once each. In particular every circuit visits four *distinct* occurrences and the terminal directed state is literally the initial one. Reversing travel direction gives the other face state at each occurrence and the same four-cycle. The left S3 symmetry proved in §4 transports this conclusion to the other axis pairs. All 72 edge occurrences are thus partitioned into 18 actual global edges of valence four (six per pair).
Each face identification preserves the physical axis at both endpoints, so no edge has an end-switching inversion. Each normal link is exactly one circle tiled by four sectors, not a quotient of a circle by reversal or a disconnected union. Since every octahedron is regular ideal right-angled (its vertex link is a Euclidean square), every global interior edge has total angle 4(π/2)=2π.

## 3. Three actual compact Euclidean cusp links, all tori; complete geometry

Vertex identifications preserve physical axes. We show all twelve local ideal vertices of each axis are joined. At axis0 each local ideal vertex is labeled (g,x), g=0..5, x=0,1. The face graph on these twelve vertices has the following spanning-tree edges, obtained by the direct gluing table:
$$
\begin{array}{llll}
00-21&00-30&00-31&00-20\\
21-11&21-40&21-50&30-51\\
30-41&40-10&40-01
\end{array}
$$
These connect all twelve distinct square links; a spanning tree is enough. By left S3 symmetry, the same holds for axes1,2. Thus exactly three ideal vertex classes, not a higher number with cusp labels only notionally identified.
Truncate at a common symmetric family of sufficiently small disjoint horoballs at the six ideal vertices in each regular octahedron. This family exists by transitivity of the finite octahedral symmetry group and by shrinking all horoballs simultaneously to avoid overlaps. Each face symmetry used in the gluing maps the corresponding horoballs exactly, because it is the coordinate-sign symmetry of the whole regular octahedron. Thus in each cell the truncation vertex links are mutually congruent Euclidean squares, glued by isometries of their sides with matching endpoint labels. In each axis link there are 12 squares, 24 paired sides, and 12 link vertices: a link vertex is exactly one end of one of the six global edges of that axis with each of the other two axes. The direct corner-graph replay also verifies twelve classes each of four distinct square corners, so every link vertex has genuine four-cycle angle2π. There is no boundary (each side paired), no nonmanifold point or cone singularity and each axis link is connected. Euler characteristic12−24+12=0.
In fact all three links are orientable. On axis a with remaining axes b<c, orient each square's reference cyclical order of corners as b+,c+,b−,c−. Along a face f the edge direction b→c in this order is characterized by f_b+f_c even. After gluing to f' the condition for two chosen square orientations s_{g,x}∈F2 is
s_{g',f'_a}=s_{g,f_a}+1+f_b+f_c+f'_b+f'_c mod2.
For axis0 the following literal table gives a satisfying orientation assignment, with rows g=0..5, two columns x=0,1:
$$
(0,0),(1,1),(1,0),(1,0),(0,1),(0,1).
$$
Substituting all 48 directed pairs proves compatibility; equivariance transports it to axes1,2. So each cusp link is a compact orientable flat surface of Euler characteristic zero, a torus. The whole manifold need not orient even though every end is orientable.
To justify metric completeness and manifold status explicitly: open-cell interiors and face interiors have their usual hyperbolic charts (across faces extend via the opposite normal side). Interior edge links are circles of four right sectors, no reversal, total2π. The edge return isometry fixes both ideal endpoints and a chosen horosphere intersection point on the edge, hence no longitudinal translation; local cylindrical metric is smooth through full angle2π. At each deleted ideal vertex the congruent horospheres and matched side maps give precisely the complete cusp metric over the compact flat torus; taking a small horospherical section and extending its height by the normal parameter yields the standard metric dt²+e^{-2t}ds² for t≥0. Equivalently the matched horoballs glue isometrically to those product cusps. The remainder is finitely many compact truncated cells. Thus the entire manifold is complete, connected and finite-volume with three cusps. No remaining edge singularities or artificial cone structure. Each cell contributes the volume v_oct of a regular ideal octahedron, so vol=6v_oct exactly.

## 4. Actual nonorientability and S3 isometry action

Choose every cell's standard orientation inherited from the same Klein-ball coordinate frame. For a face f, label its vertices in axis order 0,1,2, with coordinates v_a=(-1)^{f_a}e_a. Its outward normal is proportional to n_f=Σ_a(-1)^{f_a}e_a. The sign of ((v_1−v_0)×(v_2−v_0))·n_f is (-1)^{f0+f1+f2}; explicitly the scalar is 3 times that sign. Hence that ordered vertex triple gives the outward-oriented face exactly when f has even parity. Each face map preserves this ordered axis tuple, and permuting bits by g leaves parity unchanged. In the displayed t↔u pairs every t and u has the **same parity**. Thus every face map preserves outward boundary orientations under the standard orientations on its two cells. A global manifold orientation would require adjacent cell signs to be opposite across every such pairing (because glued oriented manifold boundaries must cancel).
But t=1 transition has h=120=(012), order three. Starting at copy identity, always leaving the face of orbit label t=1 gives cell path 0→3→4→0, an actual odd triangle in the dual graph (the incoming t=4 face and outgoing t=1 face are distinct in each cell). The required sign flips around this loop are inconsistent. Therefore the manifold is nonorientable. This is a geometric orientability check, not inferring it merely from an odd adjacency cycle without face orientation computation.

For π∈S3 act on every labeled cell by sending copy g to copy πg and its physical vertex (a,x) to (π(a),x). This is an actual octahedral isometry (coordinate permutation in the standard model), sends face physical signs f to π·f, preserves the orbit label t, and commutes with the right copy shift g→gh_t. Since the pairing vertex map uses physical axis, this left action commutes with every face gluing. Thus it descends to an isometry of the complete M. It induces the natural permutation π of the three cusp classes, and realizes all six permutations. The full isometry group therefore induces S3, sharply 3-transitive as an action (kernel of full group not classified), and cannot be 4-transitive because only three cusps. This lies literally in Ratcliffe–Tschantz Theorem4 and proves their Question2 affirmative.

## 5. Replay, library-first and priority

Standalone standard-library replay checks all 48 directed face involutions, all 144 directed edge states (48 per pair of axes), exact four-step return without local occurrence reuse, 18 edge classes; actual square corner identifications and 12 link-vertex four-corner cycles per cusp, three connected 12-square closed orientable flat torus links; explicit dual odd triangle and all 288 left-S3 face-equivariance identities. It prints each exact class plus the six directed (0,1) circuits, spanning tree and orientation assignment. EXIT0. No numerical gluing equation solving; geometry follows from the explicit congruent Platonic cells and matched decorations, not the replay alone. This is written/exact combinatorial proof plus elementary hyperbolic geometry, not asserted fully native Lean verified.

Library-first: as in companion Problem2 and Q1 notes, inspected actual protected native fee94ac9, source4a291f0ebe78014532066b434dc7c54544b820d2, experiments addc20498b5a3e7b627d26db645043b1b0bb45d2, books093c981; existing protected CFMP octahedral/horosphere work is related but not any cusp-transitive nonorientable manifold result. Exact Ratcliffe/Tschantz org search and PR search no duplicate.

Priority: directly inspected Vogeler arXiv1906.07147v2 §§2–3 https://arxiv.org/pdf/1906.07147. His §2 examples are link complements in S3, hence orientable; §3 construction starts from explicitly orientable Biggs surfaces S, forms S×S1 and removes link, orientable. It does not give a nonorientable ≥3-transitive example. Ratcliffe–Tschantz §6 explicitly states all their examples orientable. Bounded searches for this precise Question2 answer, nonorientable cusp 3-transitive manifolds, octahedral 3-cusp symmetry returned the original open question and other nonorientable census/topology work but no corresponding explicit affirmative resolution. A known census may contain this octahedral carrier; no claim of previously unseen topological isometry class, only the exact constructive answer to publicly posed open question with bounded prior search. No absolute worldwide priority guarantee. One candidate Question2 closure, independent of Problem2 and Q1.

Independent audit checked the original existential question, actual face isometries, invariant horoballs and edge return (no translation or reversal), four-sector edge links, connected orientable torus cross-sections, boundary-orientation parity and the global left S3 action. The untouched exact replay passed; priority screening included the previous orientable constructions and nonorientable census work. This is not yet a full native Lean formalization.
