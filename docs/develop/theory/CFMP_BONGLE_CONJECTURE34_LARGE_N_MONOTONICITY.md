# CFMP — Bongle Conjecture 3.4: all-word strict fixed-n monotonicity for n ≥ 300 (partial public-problem closure)

## Scope and repository-first evidence

Primary Adams, Gomez-Paz, Kang, Krause, Li, Li, Marple, Tan, arXiv:2501.02360v1 (4 January 2025), https://arxiv.org/pdf/2501.02360v1, pp. 7–14, Figs. 7–9, Theorems 3.1, 3.3 and Conjecture 3.4. Conjecture 3.4 asks for fixed n ≥ 3 whether volume increases as the number k of innies moves toward n/2. Conjecture 3.5 was independently settled and normally merged as source PR #1982 and experiments #4600 (source exact file at https://github.com/the-omega-institute/trureturing-source-theories/blob/f313e3616f77b4941b8c36cc069a80236bb89d1f/docs/develop/theory/CFMP_BONGLE_CONJECTURE35_UNIFORM_DRILLING_VOLUME.md). We reuse its actual drilled-cell and quantitative filling theorem, not count it twice. Current organization code/PR searches for "Bongle" find only that settled work; it explicitly leaves 3.4 open. Public targeted searches for "Bongles Conjecture 3.4 volume monotonicity", "Hyperbolicity and Volumes of Bongles monotonicity volumes innies outies proof" found only primary and secondary paper summaries, no later proof; bounded priority, not absolute.

**Theorem.** For n ≥ 300, if Y and Y' are any hyperbolic n-bongles with k and k+1 innies, 0 ≤ k < floor(n/2), then Vol(Y') > Vol(Y), regardless of the order of the innies and outies. In particular all-outie is strictly minimal in this range. More quantitatively, write c=n+k, e=2n−k, m=e−c=n−2k, and
S(n,k)=c W(2π/c,2π/3)+e W(2π/e,2π/3),
where W(A,D) is the symmetric sector tetrahedron volume (defined below). Then
S(n,k) ≤ Vol(Y) ≤ S(n,k)+(27/2)m²/n⁵
and
S(n,k+1)−S(n,k) ≥ (9/8)(m−1)/n³.
These bounds are independent of the bracelet word. The finite range 3 ≤ n < 300 is not solved here. Not a full Conjecture 3.4 answer, no first-solve KPI.

A sharper range n ≥ 60 would follow if one takes the stronger signed bipyramid dichotomy in the source's proof of Theorem 3.3 at face value. We deliberately avoid that unelaborated step (“a negative angle” does not by itself transparently imply the whole signed bipyramid volume is nonpositive). The independent sector argument below handles arbitrary folded mixtures and proves n ≥ 300 conservatively.

## 1. Actual generalized tetrahedra; angular domain, concavity, and volume formulas

Use the actual n triangular bipyramids of Figs. 7–9, each with two ideal apices I,J and three hyperideal equatorial vertices H1,H2,H3 representing boundary-plane truncations. Divide each into three generalized tetrahedra along the local ideal-to-ideal diagonal D. Each sector has two ideal vertices I,J and two hyperideal H,K. Label A=HK, D=IJ, B=HI,C=KI,E=HJ,F=KJ. At I,J,
B+C+D=E+F+D=π.
Use coordinates q=(π−D)/2, B=q+x,C=q−x,E=q+y,F=q−y. Strict geometric domain:
0<D<π, |x|<q, |y|<q, 0<A<D−|x+y|.
The ideal constraints and strict hyperideal vertex angle sums give exactly this. Schlenker, arXiv:math/0212355v2, Lemma 3.10/Remark 3.11: vertex-incident angle sums suffice to realize a generalized simplex; Lemma 3.17 supplies strict concavity of volume on this fixed-ideal-vertex open convex domain. The source writes exterior angles; these are interior angles here and related by affine complement. Lemma 3.13 supplies Schläfli. Denote sector volume V(A,D,x,y). Exchanging H,K sends (x,y) to (−x,−y), preserving A,D and volume. Thus Jensen gives V(A,D,x,y)≤W(A,D):=V(A,D,0,0). This statement is about one local shape, not an assertion that symmetrizing all cells preserves the actual incidence constraints.

For the symmetric tetrahedron, choose the decorations of I and J so all four ideal-to-hyperideal signed decorated edge lengths are zero (symmetry H↔K and independent horosphere scaling at I,J). In Lorentz signature (3,1), let H,K spacelike unit normals, I,J lightlike decorated vectors. Their Gram matrix is
G=[[1,−a,−1,−1], [−a,1,−1,−1], [−1,−1,0,−b], [−1,−1,−b,0]],
where a=cosh ℓ_A and b=2 exp ℓ_D. The latter convention follows from horospheres <z,u>=−1; ideal-to-ideal signed length is log(−<u,v>/2) and ideal-to-hyperideal signed length is log(−<u,h>) for unit h. These follow by parametrizing the common geodesic: for ideal vectors u,v, points (e^t u+e^(−t)v)/sqrt(−2<u,v>); for h and u, the foot is h+u/c, c=−<h,u>, and geodesic cosh(t)(h+u/c)−sinh(t)h.

In the symmetric/antisymmetric H,K and I,J pairs, G has antisymmetric eigenvalues 1+a and b and symmetric block [[1−a,−2], [−2,−b]]. Inverting shows, with u=b/[4−b(a−1)], v=(a−1)/[4−b(a−1)],
cos D=−(u−1/(1+a))/(u+1/(1+a)),
cos A=(1/b−v)/(1/b+v).
Put R=tan²(D/2), t=tan²(A/2), R>t≥0. Solving gives
a=(R+t)/(R−t), b=2(R−t)/(1+t),
ℓ_A=2 artanh(tan(A/2)/tan(D/2)),
Q(A,D):=ℓ_D=log[(cos A−cos D)/(1+cos D)].
Schläfli with the zero mixed lengths yields
W_A=−ℓ_A/2, W_D=−Q/2.
For A=0 use the tangent-plane limit, where the formulas extend continuously/differentiably for D∈(0,π); the volume limit is finite (can also construct using tangent planes as in merged Conj3.5). This extension is justified by the above finite length expressions and integration of the derivatives; direct common tangent model gives base W(0,2π/3)=5v3/3 from the merged B∞ decomposition. In particular W(A,D) decreases strictly as A>0 increases.

We need two curvature estimates:
∂_D Q=sin D(1+cos A)/[(cos A−cos D)(1+cos D)]≥2/sin D≥2,
since decreasing cos A increases (1+cos A)/(cos A−cos D), and cos A≤1. Hence W_DD≤−1 on the entire symmetric domain.
At D=2π/3, r=tan(D/2)=√3, p=tan(A/2),
W_AA=−r(1+p²)/[2(r²−p²)]≤−1/(2√3)<−1/4.

## 2. Strict universal absolute sector cap <2v3

For any nondegenerate generalized 2-ideal 2-hyperideal tetrahedron (absolute geometric volume), symmetrize x,y as above, decrease A toward 0, then optimize D. Since ∂_D W(0,D)=−log(tan²(D/2))/2, its unique maximum is D=π/2. Moreover
W(0,π/2)−W(0,2π/3)
= (1/2)∫_{π/2}^{2π/3} log(tan²(D/2)) dD
≤ π log 3/12 < 1/3 < v3/3.
Here π<22/7, log3<6/5 (e^(6/5)>1+6/5+(6/5)²/2+(6/5)³/6>3), and v3>1 from Milnor Fourier expansion and exact arithmetic as in Kegel replay the accompanying dossier Thus |Vol sector|<2v3, including the zero degenerate case. No numerical decimal approximations.

## 3. Signed straightening, including folded/nongeometric sectors

For actual Y of genus n−1 geodesic boundary and rank-two torus cusp (n≥3), its universal metric cover embeds as a convex domain in H³ bounded by disjoint complete geodesic planes. This follows by doubling along the totally geodesic boundary and taking the relevant convex chamber in H³. Each lifted hyperideal vertex corresponds to its full boundary plane (take the spacelike normal toward the excluded halfspace), and each lifted ideal vertex to the endpoint of its rank-two parabolic cusp. A cusp endpoint lies strictly on the inward side of every boundary plane even at infinity: an invariant embedded horoball for that cusp avoids all boundary-plane lifts, and if a plane contained the endpoint in its ideal boundary it would meet every such horoball. Distinct boundary planes are ultraparallel: the compact geodesic boundary has a positive normal collar, whose lifted collars are disjoint. For the finite equatorial edge classes, actual source proof pp. 12–13 shows they are essential (the mixed case disk punctured once by the knot gives contradiction to an essential annulus if boundary-parallel; all-outie case uses Frigerio's geometric realization). Thus each pair of finite endpoints of a sector uses different planes. Even if a repeated plane or ideal point occurred, its straightened simplex would be collapsed and contributes zero; the positive-volume bound will exclude that.

The straightened tetrahedron is the convex projective simplex on the two ideal points and the two polar hyperideal vertices, clipped at the hyperideal truncation planes. Edges between the lifted boundary planes have unique common perpendiculars; ideal-to-plane edges are perpendicular to their plane, and ideal-ideal are geodesics. Each edge meets H³ and truncation is well-defined because the planes and ideal points lie on the indicated sides. For distinct affine-independent projective vertices this is an actual finite-volume generalized 2I2H tetrahedron, possibly oriented opposite to its reference topological cell. The truncated polyhedron's finite vertices are perpendicular feet in the lifted boundary planes, hence it lies in the convex universal cover. For affine-dependent vertices its image is lower-dimensional and has zero signed volume. The three sectors of a bipyramid sharing the ideal-to-ideal diagonal use a consistent cyclic orientation around that diagonal.

**Relative degree argument.** Choose the straightening equivariantly using these vertices and planes. All shared lateral and truncation faces are determined by the same labels, so can use consistent geodesic triangle subdivisions and coning to map the reference cell boundaries, extending to the cells. For a nondegenerate cell the map can be chosen to be the orientation-signed polyhedral realization on its interior; for affine-dependent ones it maps into the lower-dimensional convex hull. To handle ideal ends, take common equivariant small horoballs in the actual universal cover; truncate faces consistently along these horospheres, and map the remaining source cusp collars toward their fixed cusp endpoints. This gives a proper map of pairs (Y,geodesic boundary) to itself homotopic to the identity, since the source and target lifts map into the convex cover, agree on the boundary plane labels and on cusp endpoints; geodesic interpolation preserves each common boundary plane and sufficiently deep horoballs. The degree is one. Equivalently, relative straightening preserves the fundamental class; integration of the hyperbolic volume form over the signed straightened cells gives Vol(Y). This can be justified by taking compactly supported volume cutoffs exhausting Y, using the degree formula, then letting supports exhaust the finite-volume target. Thus folds, overlapping cells and orientation reversals are included with signs; we do not assume the geometric decomposition initially.

**Bipyramid bound.** If one of the three oriented sectors is nonpositive (degenerate or reversed), its signed total is <4v3 by §2, since at most two positive sectors remain. If all three are positive, use I=∞, J=0 upper half-space. Each equatorial plane is a hemisphere centered at a nonzero vector c_i in R², with J strictly outside the hemisphere. Its face through I,J is the vertical half-plane along the ray through c_i. The sign of an oriented sector around I,J is the sign of det(c_i,c_{i+1}), in the consistent cyclic orientation: this follows either by projecting the oriented projective simplex along IJ, or by its transverse wedge at the axis. For positive sector, its dihedral angle D_i is the positive oriented turn in (0,π) between consecutive rays. Three positive oriented turns return to the initial ray, hence their sum is a positive multiple of 2π less than 3π; it equals 2π. Then monotonicity in A and Jensen at A=0 yield
sum sector volumes ≤ Σ W(0,D_i) ≤ 3 W(0,2π/3)=5v3.
The necessary concavity at A=0 follows either from W_DD formula or continuity of Lemma 3.17. In particular *every* bipyramid total is ≤5v3, and a single bad sector anywhere makes the total Vol(Y)<(5n−1)v3. This works even when a folded bipyramid contains a mixture of positive and negative sectors; no stronger source dichotomy is used.

Merged Conj3.5 quantitative filling bound supplies
Vol(Y)≥5nv3−30π²v3/n.
For n≥300, 30π²/n<1 (π²<10), hence Vol(Y)>(5n−1)v3. Consequently **all** 3n straightened sectors are positive and nondegenerate. The degree-one, orientation-positive map now proves they genuinely tile Y: any generic interior point has number of preimages exactly one, all interior orientations positive, so different sector interiors cannot overlap; closure covers all points. Adjacent sectors must lie on opposite sides of the common face (otherwise open overlap), and their incident angles close to 2π on all global edges; the actual cusp horospherical polygons glue in the complete metric. Thus the exact geometric angle structure exists on the actual tetrahedral incidence for all n≥300.

## 4. Actual positive comparison angle assignment (all words)

Source Fig. 9 and Theorem 3.1 text, pp. 7–8: every original edge with one ideal endpoint occurs six times in the bipyramids; the subdivision into sectors splits each of its local incident angles into two, so it occurs twelve times in the tetrahedra. The two equatorial classes have exactly c=n+k and e=2n−k occurrences; every sector contains one equatorial edge A. Each local ideal-to-ideal diagonal D occurs three times in the corresponding bipyramid and is not glued to another diagonal. Assign all D=2π/3; all B,C,E,F=π/6; A=α_c=2π/c or α_e=2π/e according to the literal global class. All edge equations close exactly (12π/6=2π, 3×2π/3=2π, cα_c=eα_e=2π). All ideal vertices have angle sum π; hyperideal vertices have A+π/3<π for n≥4 (since A≤2π/n<2π/3). Thus this is an actual positive angle assignment for every word, not a relaxed surrogate. Its volume equals S(n,k).

The actual oriented geometric angles of §3 are a critical point of total volume on the affine slice of these edge/ideal equations. In the actual metric choose one small horosphere per global cusp; all local decorated edge lengths then agree on each actual global edge. Schläfli's directional derivative is −1/2 times the sum of global lengths weighted by variations of their angle sums, hence vanishes. By strict concavity (Schlenker Lemma 3.17, applied to the product and restriction to the affine slice), the actual geometric angles maximize volume over actual positive angle assignments. This yields S≤Vol(Y). No geometric realization of the comparison assignment is required.

## 5. Uniform upper correction by relaxed Jensen (all words)

For any actual geometric angles, first symmetrize x,y only for the **upper bound**, yielding sum W(A,D). Next Jensen group each of the c and e sectors by its literal equatorial class. A average equals α_c or α_e respectively; D means D_c,D_e lie in the convex domain 0<A<D<π and satisfy cD_c+eD_e=3nD0, D0=2π/3 (sum local diagonals exactly 2nπ). Thus
Vol(Y)≤c W(α_c,D_c)+e W(α_e,D_e).
This relaxation need not preserve original per-ideal-edge or per-bipyramid constraints, which is harmless for an upper bound. Write g_j=W_D(α_j,D0)=−Q(α_j,D0)/2. Using W_DD≤−1 on the entire symmetric domain,
W(α_j,D_j)≤W(α_j,D0)+g_j δ_j−δ_j²/2.
Let ḡ=(cg_c+eg_e)/(3n). Since cδ_c+eδ_e=0, the weighted linear expression is unchanged on replacing g_j by g_j−ḡ. Completing the squares gives
Vol(Y)−S≤(1/2)[c(g_c−ḡ)²+e(g_e−ḡ)²]
            =(ce/(6n))(g_c−g_e)².

At D0, Q(A,D0)=log(1+2cos A). For A≤2π/n≤1/2 (here n≥300), |∂_A Q|=2sin A/(1+2cos A)≤(3/4)A, since cos A≥1−A²/2≥7/8>5/6. Hence |g_c−g_e|≤(3/16)|α_c²−α_e²|. Now ce=(n+k)(2n−k)≥2n²,
α_c−α_e=2π m/(ce)≤π m/n²,
α_c+α_e=6π n/(ce)≤3π/n.
Thus |g_c−g_e|≤9π²m/(16n³)<6m/n³ (π²<10). And ce/(6n)≤(9n²/4)/(6n)=3n/8. Therefore Vol(Y)−S≤(27/2)m²/n⁵. The correction vanishes at balance, agreeing with source theorem 3.1. No word-dependent hidden term.

## 6. Exact adjacent-k separation

For fixed n define f(s)=s W(2π/s,D0) on s∈[n,2n]. Then f''(s)=(4π²/s³)W_AA(2π/s,D0)≤−π²/(8n³)<−9/(8n³), since W_AA≤−1/4, s≤2n and π>3. For k+1≤floor(n/2), m=n−2k≥2 and
S(n,k+1)−S(n,k)=∫_0^1 [f'(c+t)−f'(e−t)] dt
≥(9/(8n³))∫_0^1(m−2t)dt=(9/8)(m−1)/n³.
Moreover m≤n and m²/(m−1)≤2m≤2n, so (27/2)m²/n⁵≤(27/n)(m−1)/n³ < (9/8)(m−1)/n³ for n≥300. Consequently Vol(Y)≤S(n,k)+(27/2)m²/n⁵<S(n,k+1)≤Vol(Y'). This proves universal strict monotonicity in the stated range.

## Reproducibility
Independent symbolic/replay code in the accompanying dossier (exact symbolic Gram identities, Hessian derivative formulas, rational inequalities, signed ray controls and finite count sanity panels). This is a written proof with exact check, not kernel-verified Lean. Local strong-concavity independent fallback n≥4500 is unnecessary for main theorem; its exact interval exploration is retained in the agent's work only, not used as evidence for n≥300. No remote writes from this agent.

### Self-contained exact v3 bound used above
Milnor's Lobachevsky Fourier expansion gives v3=3Λ(π/3)=(3√3/4)Σ_{j≥0}((3j+1)^−2−(3j+2)^−2). All summands are positive, so retaining j=0,1 and √3>173/100 yields v3>(3/4)(173/100)(3/4+1/16−1/25)=160371/160000>1. This is also re-checked by the accompanying replay.


# Independent audit: large-n Bongle Conjecture 3.4 monotonicity
PASS, scoped n≥300, written+exact replay only. Primary Adams et al., https://arxiv.org/pdf/2501.02360v1 p7–8 Fig9/Thm3.1 identifies valence6 every ideal-equator edge, which subdivision doubles to 12; p14 immediately preceding Conj3.4 gives literal c=n+k,e=2n−k for any word; asks fixed-n monotonicity toward balance. p12–13 explicitly discusses essential arcs and signed straightening, but its strong claim that any negative angle forces whole bipyramid nonpositive is NOT needed here. Exact merged source f313e3616f77b4941b8c36cc069a80236bb89d1f file CFMP_BONGLE_CONJECTURE35_UNIFORM_DRILLING_VOLUME.md verifies lower Vol≥5nv3−30π²v3/n and exact tangible tangent-plane cell volume5v3 with three congruent D=2π/3,A=0 sectors. No repeat KPI.

Local angle domain and Schläfli: Schlenker https://arxiv.org/pdf/math/0212355v2 Lemmas3.10/3.13/3.17 establish ideal/hyperideal simplex angle existence, decorated Schläfli, concavity; convert exterior conventional angle to interior, ideal sum π and strict hyperideal sum<π. Coordinates B,C,E,F=q±x,q±y with A<D−|x+y| exact, convex. Reflection H↔K symmetrization keeps volume and A,D. Independent Gram decomposition: antisymmetric eigenvalues1+a,b, symmetric block [[1−a,−2],[-2,−b]], determinant−[4−b(a−1)], inverse diagonal positive u=b/[4−b(a−1)],v=(a−1)/[...] ensuring normalized inverse cosine ratios. With R=r²,T=p², substitution a=(R+T)/(R−T),b=2(R−T)/(1+T) gives 4−b(a−1)=4/(1+T)>0, angle ratios correct. Decorative length formulas standard from horosphere parametrization; choose zero four mixed lengths by H/K symmetry and independent decorations. Schläfli W_A=−atanh(p/r), W_D=−log((R−T)/(1+T))/2. Thus Q_D=r(1+R)/(R−T)≥(1+R)/r≥2; W_DD≤−1. W_AA=−r(1+T)/(2(R−T)); D0=2π/3 gives ≤−1/(2√3)<−1/4. A=0 limit finite/integration continuous, tangent model anchors volume5v3/3. The universal sector cap holds: W decreases A, W(0,D) max π/2, difference ≤πlog3/12<1/3<v3/3 using explicit Fourier lower v3>160371/160000>1. Every absolute sector <2v3.

Straightening: double across compact totally geodesic boundary, convex chamber in H³ has full boundary-plane lifts; collar disjoint positive thickness implies disjoint planes ultraparallel, embedded toric cusp horoballs avoid planes and their ideal endpoint cannot belong to a boundary plane. For any chosen future affine origin in chamber, all outward normals' projective representatives can be chosen in common positive affine chart (negative Lorentz product with origin), and pair edges cross H³. Truncated finite vertices are common perpendicular or ideal-plane feet in full boundary-plane lifts, hence in chamber; ideal endpoints also in closure. Convexity puts truncated convex hull inside chamber. Degenerate repeated/affine-dependent labels yield lower-dimensional straightened image, zero volume. Shared face labels imply consistent truncated face maps. At ideal ends choose nested common cusp horoballs, map collars toward fixed endpoint, proper. Geodesic interpolation between equivariant source identity and straightened maps in convex chamber preserves each boundary-plane label and maps sufficiently deep collar into any chosen deep horoball, hence proper relative homotopy. Degree one gives signed volume identity by compactly supported cutoff then exhaustion. All-three positive sector orientations relative to common axis correspond to cyclic same-sign transverse determinant of centers c_i (Lorentz normal projection transverse component is positive scalar times c_i, up to common orientation convention); each wedge D_i∈(0,π), cyclic turns total2π, Jensen ΣW(0,D_i)≤5v3. Any nonpositive sector leaves at most two positives with signed total<4v3; others≤5v3. n≥300 lower > (5n−1)v3 by π²<10, contradiction if any bad. All positive yields no generic interior overlaps by degree-one, coverage; more explicitly at each combinatorial global edge, oriented adjacent sector wedges in a cyclic link turn continuously with all positive angles so sum positive integral multiple 2π, degree-one precludes >2π (would cover nearby regular points repeatedly); hence sum exactly2π even without assuming global homeomorphism on lower skeleton. This supplies genuine geometric angles, not merely positive abstract ones. Shared decorated edge lengths in the actual metric agree by global cusp horospheres. 

Comparison angles all-word: D=2π/3, four mixed π/6, A=2π/c or e, all positive strict local domain n≥300. Actual per-edge sums close by incidence. True geometric angle point is stationary by Schläfli and edge sums; product concavity implies comparison S≤actual Vol. Other Jensen for upper is explicitly relaxed (doesn't assert local incidence preserved): average A,D in each literal class and use ΣD=2nπ. Weighted quadratic bound gives ce/(6n)(g_c−g_e)². At D0, |Q_A|≤3A/4 for A≤1/2 because denominator≥1+2(7/8)>8/3; |g diff|≤3/16|α_c²−α_e²|≤9π²m/(16n³)<6m/n³. ce/(6n)≤3n/8 yields 27/2 m²/n⁵. f(s)=sW(2π/s,D0) f''=(4π²/s³)W_AA≤−π²/(8n³)<−9/(8n³); integrate adjacent c+t,e−t, k+1≤floor n/2 implies m≥2; lower increment9/8(m−1)/n³. Correction divided by (m−1)/n³≤27/n since m²/(m−1)≤2m≤2n, strict smaller than9/8. All constants and edge conditions PASS.

Executed exact untouched supplier Python SymPy replay in attached executor without writes (stdin, PYTHONDONTWRITEBYTECODE=1), exit0:
PASS exact symmetric Gram ratios, Schlaefli derivatives and uniform Hessian signs
PASS exact constants: v3>1, cap, n>=300 FKP strict, adjacent comparison
PASS 31060 exact adjacent-k panels (analytic identities cover all n>=300)
PASS 1080 strict positive oriented cyclic ray triples

Verdict scoped all-word theorem n≥300 valid. Does not establish n3..299 and must not mark full Conjecture 3.4 or new first-solve KPI; no native Lean claim. The n≥60 stronger signed-bipyramid shortcut omitted appropriately.
