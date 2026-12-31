# CFMP — Full affirmative solution of Adams et al. Bongle Conjecture 3.4, every n ≥ 3 and every bracelet word

## Statement, novelty, and source

Adams, Gomez-Paz, Kang, Krause, Gregory Li, Reyna Li, Marple, Tan, *Hyperbolicity and Volume of Hyperbolic Bongles*, arXiv:2501.02360v1 (4 January 2025), https://arxiv.org/pdf/2501.02360v1, p. 14, Conjecture 3.4 asks for monotonicity at fixed n as the number k of innies increases toward n/2. Source Theorem 2.3 identifies hyperbolic bongles with alternating bongles, Theorem 3.1 only identifies balanced volume (and 3.3 proves an upper bound), Fig. 11 tabulates numerical values for n=3 through 6. Our theorem resolves the whole monotonicity question, including arbitrary distinct cyclic word arrangements. No assumption that volume depends only on k (it generally does not). No claims about nonalternating/nonhyperbolic links. The separate Conjecture 3.5 was already normally merged in source #1982 and experiments #4600; no double-count of that result.

**Theorem.** Let n≥3 and let Y,Y' be any hyperbolic n-bongles with respectively k and k+1 innies, 0≤k<floor(n/2). Then Vol(Y)<Vol(Y'). Consequently every strictly more balanced class has strictly greater volume, for every cyclic arrangement, and the all-outie is minimal. This is the literal full Conjecture 3.4, not merely an asymptotic scope. We additionally prove the particular 3n-sector topological triangulation of every alternating bongle is geometric. The proof is by explicit all-outie realization, compact angle-polytope maximum with complete boundary-degeneration exclusion for mixed words, and sharp comparison bounds. No unproved assumption about a geometric triangulation, no numerical approximate volume reliance.

Current source arXiv history https://arxiv.org/abs/2501.02360 remains v1 only. Repository-first: organization code/PR searches for "Bongle" found only the merged Conjecture 3.5 dossier (source commit f313e3616f77b4941b8c36cc069a80236bb89d1f) and no existing Conjecture 3.4 proof. Targeted public searches for Bongles Conjecture 3.4 volume monotonicity, Hyperbolicity and Volumes of Bongles monotonicity volumes innies outies proof found primary source and derivative review only. Frigerio 2003 supplies a separate 2n type 1I3H geometric triangulation for all-outie, **not** assumed to match our 3n type 2I2H sector subdivision. The all-outie adapter below is independent. Prior work priority is bounded search, not absolute guarantee. Feng–Ge arXiv:2502.06497v1 §§2.2,4.1 (https://arxiv.org/html/2502.06497v1) supplies the 2I2H angle domain, continuous compactified volume and concavity, not this bongle result. Schlenker arXiv:math/0212355v2 Lemmas 3.10, 3.13, 3.17 are primary generalized-simplex angle/existence, Schläfli and strict concavity references.

## 1. Actual cellulation and angular variables

Source pp. 7–8 Figures 7–9 derive the actual truncated triangular bipyramid per crossing: two ideal apices I,J and three hyperideal corners. Add ideal-to-ideal diagonal D of every bipyramid, yielding three type 2I2H generalized tetrahedral sectors per crossing (source p. 11). Hyperideal vertices H,K within each sector; angles A=HK, D=IJ, B=HI,C=KI,E=HJ,F=KJ. Put q=(π−D)/2, B=q+x,C=q−x,E=q+y,F=q−y. Strict angle domain
0<D<π, |x|<q, |y|<q, 0<A<D−|x+y|.
This is precisely ideal-vertex sums B+C+D=E+F+D=π and strict hyperideal sums A+B+E<π, A+C+F<π. Closed domain adds weak inequalities. Every strict assignment is a genuine generalized simplex up to isometry (Schlenker Lemma 3.10; Feng–Ge §2.2). Total sector volume V is strictly concave on the open convex domain and extends continuously and concavely to its compact closure (Feng–Ge §4.1 explicitly states this for 2-2; Lemma 4.1, Schlenker Lemma 3.17).

The actual two equatorial classes have c=n+k and e=2n−k occurrences (source p. 14). Each bipyramid has two incidences of one class and one of the other, according to in/out choice. The n original ideal-to-hyperideal edge classes each occur six times in bipyramids by Fig. 9 and Theorem 3.1; after subdividing, each occurs twelve times (each original incident apex edge is shared by two sectors within its bipyramid). Each local ideal-diagonal D occurs three times. Thus for n≥4, or n=3 with k≥1, an actual positive comparison angle structure is:
A=α_c=2π/c or α_e=2π/e according to the exact equatorial class, D=D0=2π/3, x=y=0 (all four mixed angles π/6).
Global closure is cα_c=eα_e=2π, D three occurrences total2π, and mixed twelve occurrences total2π. Every local ideal sum is π, both hyperideal sums A+π/3<π because c,e≥4. Its volume is
S(n,k)=c W(α_c,D0)+e W(α_e,D0),
where W(A,D)=V(A,D,0,0). The only case where this positive assignment fails is n=3,k=0, which is handled separately.

## 2. Exact local geometry and derivative formulas

Symmetrizing x,y by exchanging H,K and applying concavity gives V(A,D,x,y)≤W(A,D). Used only as a volume upper bound, not as an assertion that local symmetrization preserves global incidence.

In the symmetric tetrahedron choose the two horospheres so all four decorated ideal-to-hyperideal lengths are zero (H,K are symmetric). With the order H,K,I,J, the vertex Gram matrix then is
G=[[1,−a,−1,−1], [−a,1,−1,−1], [−1,−1,0,−b], [−1,−1,−b,0]],
a=cosh ℓ_A, b=2exp ℓ_D. This follows from Lorentz-decorated distance expressions ℓ_hu=log(−<h,u>) and ℓ_uv=log(−<u,v>/2), for unit spacelike h and lightlike u,v with horospheres <X,u>=−1. The geodesic coordinates giving these expressions are: between ideal vertices (exp(t)u+exp(−t)v)/sqrt(−2<u,v>), and between ideal u and plane normal h, foot h+u/c0 for c0=−<h,u>, then cosh(t)(h+u/c0)−sinh(t)h. For two hyperideal normals their negative dot product is cosh distance.

Invert G via antisymmetric eigenvalues 1+a,b and symmetric block [[1−a,−2], [−2,−b]]. Set R=tan²(D/2), T=tan²(A/2). Inverse normalized dihedral cosines across opposite faces give
a=(R+T)/(R−T), b=2(R−T)/(1+T).
Therefore, for 0<A<D<π,
ℓ_A=2 artanh(tan(A/2)/tan(D/2)),
Q(A,D):=ℓ_D=log[(cos A−cos D)/(1+cos D)],
W_A=−ℓ_A/2, W_D=−Q/2 by Schläfli. These are exact analytic formulas; accompanying previous symbolic replay confirms the inversion and derivatives.

At A=0 the formulas extend along fixed D∈(0,π). W(0,D0)=V0=5v3/3, because at the symmetric drilled tangent model the 3 sectors compose B∞ of volume 5v3 (actual source Lemma 3.2 geometric decomposition into one regular ideal tetrahedron plus three half-regular tetrahedra on each side; also independently constructed in merged Conj3.5). No source Lagrange maximum argument needed.
Set
L(A,D)=∫_0^A artanh(tan(t/2)/tan(D/2)) dt,
J(D)=∫_{D0}^D log(tan(t/2)) dt.
Then W(A,D)=V0−J(D)−L(A,D). At D0 abbreviate L(A)=L(A,D0), g(A)=W_D(A,D0)=−log(1+2cos A)/2.

Two global inequalities:
W_DD=−sin D(1+cos A)/(2(cos A−cos D)(1+cos D))≤−1/sin D≤−1.
And W_AA(A,D0)=−√3(1+p²)/(2(3−p²))≤−1/(2√3), p=tan(A/2). The former follows since (1+s)/(s−cos D) decreases with s, and s=cos A≤1. Both are exact.

**Sector cap and D endpoint volumes.** V≤W(A,D)≤W(0,D), since W_A≤0. At A=0, W_D=−log tan(D/2), so W(0,D) is maximized at D=π/2. Its increase from D0 is ≤π log 3/12<1/3<v3/3 (π<22/7, log3<6/5 as e^(6/5)>1+6/5+(6/5)²/2+(6/5)³/6>3). Hence every sector volume <2v3. Also W(0,0)=W(0,π)=0: integral
∫_0^{2π/3} log tan(t/2) dt=−2(Λ(π/3)+Λ(π/6))=−5Λ(π/3)=−5v3/3
by Lobachevsky duplication Λ(2u)=2Λ(u)+2Λ(u+π/2), oddness/π-periodicity, and Λ(π/2)=0; complete ∫_0^π log tan(t/2)dt=0 by reflection. This gives the two endpoint limits under integration of W_D. By nonnegativity and V≤W(0,D), *every* closed-domain sector with D∈{0,π} has volume zero, irrespective of other angles. We use only continuity and concavity for faces of the angle polytope, as above. v3>1 has exact proof via Λ Fourier series as in §8 below.

## 3. General exact Schläfli asymptotics at a candidate maximizer

For mixed words (k≥1), take the comparison structure in §1 as positive reference p. The closure of the actual angle slice is compact, convex and nonempty. The continuous total volume has a maximum at z; since p is strict, every point of the closed angle-equation slice is a limit of strict ones along the segment to p. We exclude boundary maxima. Because each sector volume is finite continuous concave on closure, its directional derivative along the segment z+t(p−z) as t→0+ is bounded below by its endpoint chord slope; in particular it cannot be −∞. Hence a single sector's +∞ derivative guarantees total volume strictly increases into the positive slice.

We need the singular calculation for every boundary sector with 0<D<π. Let N be the face-normal Gram matrix (opposite vertex labels H,K,I,J):
N_HK=−cos D,N_IJ=−cos A,
N_HI=−cos F,N_KI=−cos E,N_HJ=−cos C,N_KJ=−cos B; diagonal1.
Set det N=−d, c_H=−cofactor_HH(N), c_K=−cofactor_KK(N), positive in the open domain. Define d only locally in this section (distinct from class-count d below). Exact determinant:
d=sin²D·[cos A+cos(x−y)]².
Proof: H,K block M=[[1,−cos D],[−cos D,1]], realize it as Gram of Euclidean unit vectors (cos q,±sin q), q=(π−D)/2. The column vectors linking I,J to H,K are inner products with −(cos y,sin y), −(cos x,sin x), respectively. Thus Schur complement has zero diagonal and off-diagonal −cos A−cos(x−y). det M=sin²D gives formula.
The complementary three-by-three cofactor is
c_H=4 cos((A+B+E)/2) cos((−A+B+E)/2) cos((A−B+E)/2) cos((A+B−E)/2),
and analogously c_K with C,F. This is the standard trigonometric determinant identity, or derive by expanding the Gram determinant of three normals (diagonal1, off-diagonal −cos of each incident angle). Since all triangle angles are nonnegative and sum≤π, every factor is nonnegative; if sum<π all are positive. Along a linear path into the strict domain each vanishing factor has precisely first order (its argument leaves ±π/2 with nonzero slope). Thus orders h,k0 of c_H,c_K are nonnegative, positive exactly when corresponding hyperideal angle sum is π. At a sumπ vertex with exactly one zero and two positive angles, order exactly2 (first factor and the factor subtracting the zero argument), at a sumπ vertex with all positive it is1. We only need these exact special orders.

Let P=N^−1 be the vertex Gram matrix before normalizing hyperideal entries. Jacobi complementary-minor identities, P_II=P_JJ=0 from the ideal sums, give P_HI²=sin²B/d and similarly for other mixed entries, P_IJ²=sin²D/d, and sinh²ℓ_A=sin²A·d/(c_H c_K). The signs choose the negatives of these off-diagonal entries (all geometric vertices lie on the future side). In compatible decorations the signed mixed lengths are
ℓ_B=log sin B−(1/2)log c_H, ℓ_E=log sin E−(1/2)log c_H,
ℓ_C=log sin C−(1/2)log c_K, ℓ_F similarly,
ℓ_D=log sin D−(1/2)log d−log2.
Also
ℓ_A+(1/2)log(c_H c_K)
=log[sin A sqrt(d)+sqrt(c_H c_K+sin²A·d)].
No arbitrary decoration term affects the derivative due the ideal angle-sum constraints.

Write δ for the constant derivatives toward p, u_H=A+B+E, u_K=A+C+F. Then the length contraction S_δ=Σℓ_i δi, whose negative half is volume derivative, equals
[ℓ_A+(1/2)log(c_H c_K)]δA + ℓ_D δD
+ Σ_(mixed i) δi log sin(i)
−(1/2)δu_H log c_H−(1/2)δu_K log c_K.
For 0<D<π, all mixed i<π, A<π. Let s_i=1 if angle i=0 at z, else0. Let j be order of d. Every function in the logs has positive leading coefficient on t>0; the bracket coefficient of log t is min(s_A+j/2,(h+k0)/2) (sum of positive terms, no cancellation). Thus coefficient of log t for S_δ is exactly
C=min(s_A+j/2,(h+k0)/2)δA −(j/2)δD
  +Σ_(zero mixed i)δi −(h/2)δu_H−(k0/2)δu_K.
If C>0, Schläfli gives +∞ derivative.

Case 1: z0=cos A+cos(x−y)>0. Then j=0. If A>0 first term zero; if A=0 it is nonnegative because δA>0. All zero mixed angles have δi>0. If h or k0>0, corresponding u=π and δu<0 (reference hyperideal strict). Thus C>0 whenever any mixed angle vanishes or either hyperideal angle sum is π. The only noninterior not excluded here is A=0, all mixed angles positive and both hyperideal sums strict.

Case 2: z0=0 with D∈(0,π). Since A≤D and |x−y|≤π−D, cosine monotonicity forces A=D, x=−y=±q. Exactly two mixed angles are zero (one at each hyperideal vertex), both hyperideal sums equal π, each other incident angle positive. Thus h=k0=2. Along the segment to p with x=y=0, derivative of cos A+cos(x−y) at t=0 is sin D·(π−α)>0, where α is the reference A in that sector; j=2. s_A=0. Substitution gives
C=δA−δD+Σ_zero δi−(δu_H+δu_K)
 =δD−δA+Σ_zero δi>0,
using δu_H+δu_K=2δA−2δD and reference α<D0. This checks the simultaneous degeneracy with vanishing full Gram determinant, no omitted cancellation.

Case 3: D=π. Here x=y=0 on closure, so along the whole reference path these remain zero. If A<π at the boundary, ℓ_A→0 while Q(A,D)→+∞, since 1+cos D→0 and numerator →1+cos A>0. As δD<0, Schläfli gives +∞. Thus at a maximum any D=π sector must have A=π. If D=0, the other two sectors of the actual same bipyramid must both have D=π by their sum 2π; therefore any diagonal endpoint at a maximum forces at least one sector of type (A,D)=(π,π), mixed angles0, volume0. We do not need a singular classification of D=0 or A=D=π; concavity ensures they cannot cancel another +∞ derivative, and their volumes are zero by §2. This is exhaustive for the decision.

It remains to rule out a flat A=D=π sector at a global maximum, and A=0 with otherwise strict coordinates.

## 4. Flat exclusion for all mixed words

For n≥10, comparison volume S(n,k)>(5n−1)v3. To show this rigorously, for A≤2π/n, let t=A/2. Then t≤π/10<11/35, cos t≥1−t²/2>19/20; hence tan(t)/√3≤t·(20/19)(10/17)<1/5 (√3>17/10). Since artanh z ≤ z/(1−z²)≤25z/24 for 0≤z≤1/5,
ℓ_A≤C0 A, C0=(25/24)(20/19)(10/17). Consequently
5nv3−S≤C0π²(1/c+1/e)≤15 C0/n<1<v3,
using ce≥2n² and π²<10. If any sector has D endpoint then its volume0, and its bipyramid total <4v3 by the cap §2 for other sectors. Every other bipyramid total≤5v3 by V≤W(0,D) and Jensen since its D angles sum2π. Thus any such assignment volume <(5n−1)v3<S and cannot maximize.

For 3≤n≤9 (mixed k≥1), exclude a flat A=D=π sector from the maximum using a sharp finite interval bound independent of any word enumeration. Let its equatorial class have count d1∈{c,e}, other count h1=3n−d1, and R=3n−1. Remove this zero-volume sector. For the remaining sectors of its class the A average is a'=π/(d1−1); for the other class a''=2π/h1. Their D weighted sum is (2n−1)π, so at reference D0 the total weighted D displacement is −π/3. Symmetrize x,y for an upper bound, Jensen within each group, and use W_DD≤−1 to bound W in each D variable from its tangent at D0. (Closed-domain endpoint inequalities follow by continuity.) Put g'=g(a'), g''=g(a''), gbar=((d1−1)g'+h1g'')/R. Completing weighted squares under sum fixed yields upper correction
−gbar π/3−π²/(18 R)+(d1−1)h1(g'−g'')²/(2R).
The upper volume of this putative flat maximum minus S is at most
−V0 + d1 L(2π/d1)−(d1−1)L(π/(d1−1))
−gbar π/3−π²/(18R)+(d1−1)h1(g'−g'')²/(2R).
This is strictly negative in **all 38 cases** (n=3..9, k=1..floor(n/2), either class), proved by the exact outward interval replay described below, even after replacing −V0 with the weaker upper −5/3. Worst upper < −1228641848891781/5000000000000000. This exhausts finite mixed cases without checking individual words. Therefore no flat maximum; §3 then excludes every D endpoint sector.

Finally any remaining A=0 at a maximum has all mixed angles positive and hyperideal sums strict. Since its exact global class has sum A=2π, another sector of that class has positive A; all its other conditions are strict from §3. Increase the zero A by a small t and decrease the donor A by the same amount, keeping every other angle unchanged. Actual incidence remains valid (the corresponding A-class sum is unchanged; A does not meet ideal vertices). Strict hyperideal margins allow this transfer. The recipient derivative at A=0 is −ℓ_A/2=0, since the exact formula for sinh ℓ_A tends to zero when d,c_H,c_K are nonzero. The donor derivative is strictly negative; decreasing its A yields strictly positive derivative for the transfer. Contradiction. Thus every mixed word's angle-volume maximum lies in the interior.

## 5. Actual geometric realization at an interior maximum; all-outie independently

For a positive critical angle structure, choose arbitrary horosphere per local ideal vertex of each sector. Let M be the linear matrix of *actual* global edge angle equations and local ideal-vertex sums. Schläfli means the vector of local decorated edge lengths is orthogonal to ker M at the critical point, hence lies in row(M). Therefore there are global edge length multipliers λ_e and individual sector/ideal-vertex multipliers μ_{T,I} such that l_local=λ_e+sum μ over its ideal endpoint(s). Rescaling the local horospheres subtracts the μ shifts, giving a decorated edge length λ_e common to every occurrence of the edge. (An ideal vertex shift adds the same signed constant on all its edges.) Finite A lengths already agree and are strictly positive. Uniformly shrink the local horospheres by a common additional scale if needed so they are small and disjoint; equality across faces is unaffected.

Why edge lengths suffice for every **marked face**: each lateral face is a generalized triangle with either one ideal plus two hyperideal vertices, or two ideal plus one hyperideal. The three oriented vertex vectors have diagonal entries 0 or 1, and off-diagonal entries −cosh l (hyperideal pair), −exp l (mixed) or −2exp l (ideal pair), as in §2. This Gram matrix is determined by the three labeled decorated edge lengths; it is nonsingular of signature (2,1), since for two ideal one hyperideal its determinant is −b²−2bcd<0, for one ideal two hyperideal it is −c²−d²−2acd<0 (all indicated constants positive). A label-preserving Lorentz isometry identifies the triples, hence the actual truncated lateral faces and the chosen horocycles/horospheres. It fixes all endpoint labels and matches the exact source affine face-pairing. Thus gluing gives a smooth hyperbolic structure: total angles exactly 2π around all global edges. Returning around an ideal-to-ideal edge fixes its endpoint horospheres, so there is no residual longitudinal dilation/translation; around an edge with a hyperideal endpoint its finite perpendicular foot is fixed. Truncation triangles meet at right angles with lateral faces and glue with angle π along their boundary edges, giving totally geodesic boundary, smooth at finite edge endpoints by their 2π angle sums. Horosphere sections glue by isometries to compact Euclidean torus cross-sections (topological cusp link), with no cone singularities due edge angle closure, and the cusp end is complete. The genuine topological triangulation therefore carries the complete hyperbolic metric with geodesic boundary; Mostow–Prasad applied to its double identifies volume with the actual bongle. No prior geometric realization premise.

For k=0 (all-outie, every n≥3), give an independent explicit geometric realization instead of relying on Frigerio's different triangulation. One equatorial sector in each bipyramid belongs to c=n and two to e=2n. Use symmetric sectors with A_c=2π/n, A_e=π/n, x=y=0. Choose D_c∈(A_c,π), D_e=π−D_c/2>A_e. The function
G(D_c)=W_D(A_c,D_c)−W_D(A_e,π−D_c/2)
is continuous and strictly decreasing by W_DD≤−1 and the affine opposite sign in D_e. At the left endpoint Q_c→−∞, G→+∞, and at right Q_c→+∞, G→−∞; other term finite. Thus there is a unique D_c with G=0. All tetrahedra are positive. This is an actual angle structure, not solely a volume optimization with loosened constraints. The local D sum is D_c+2D_e=2π and the two global A sums are nA_c=2nA_e=2π. For the ideal-to-hyperideal edge classes, source Fig. 9 label 1 occurs in the tile at that crossing and once in each adjacent tile, so the n classes are naturally indexed by crossings. The all-outie alternating diagram has cyclic rotational symmetry taking crossing i to i+1: place its identical monogons outward along a cyclic n-gon with their stakes. Traversing each monogon visits the same crossing twice consecutively; alternation implies every monogon has the same over/under order (up to simultaneous reversal), so a cyclic rotation preserves the marked alternating diagram. Local construction of the octahedron and collapsed-edge bipyramid in Figs. 7–9 is equivariant. This rotation is transitive on the n original mixed edge classes and preserves inner/outer equatorial types (may exchange ideal apices, harmless as sectors symmetric). Our cell angles are invariant, so these classes have equal total angle. Their total is 2nπ by summing local ideal vertex equations -(two occurrences of D) (source p. 11 also states this); hence each equals 2π. The root G=0 gives equal decorated IJ length for both sector types, while all four mixed lengths are 0 by the symmetric decoration, and finite A lengths depend only on the corresponding class. Thus actual face isometries and completeness follow from the marked Gram argument. This also handles n=3 all-outie on our actual 3n-sector decomposition.

In either case the geometric angles maximize volume over the actual positive angle slice: choose global cusp horospheres in the genuine metric so decorated lengths agree across global edges; Schläfli derivative vanishes on variations with fixed global edge sums, and strict concavity implies a maximum. Hence S(n,k)≤Vol(Y) whenever S is a positive comparison assignment (all n≥4, all mixed k≥1).

## 6. Uniform all-word upper correction and comparison n≥6

As earlier: for any actual geometric angles symmetrize x,y for an upper bound only, then apply Jensen by equatorial class. A means α_c,α_e; D means D_c,D_e and cD_c+eD_e=3nD0. Since W_DD≤−1, weighted tangents around D0 yield
0≤Vol(Y)−S(n,k)≤ (ce/(6n))(g(α_c)−g(α_e))²
whenever n≥4. This upper bound is independent of word arrangement. For n≥6 we prove the adjacent-class difference beats this correction.

Let f(s)=s W(2π/s,D0). Then
f''(s)=(4π²/s³)W_AA≤−2π²/(√3 s³).
For m=e−c=n−2k≥2 (the adjacent k step exists), integrate f':
S(n,k+1)−S(n,k)
≥(π²/√3)[1/(c(c+1))−1/(e(e−1))]
=(3π² n/√3)(m−1)/[ce(c+1)(e−1)].
Set C=1+2cos α_c. Since g'(A)=sin A/(1+2cos A), on [α_e,α_c], g'(A)≤A/C. Therefore
|g(α_c)−g(α_e)|≤(α_c²−α_e²)/(2C)=6π² n m/(C c² e²).
The ratio upper correction / displayed adjacent lower bound is no more than
(2√3 π²/C²)·[m²/(m−1)]·[(c+1)(e−1)/(c²e²)]
=(2√3 π²/C²)·[ m²/((m−1)ce) + m²/(c²e²)].
Now C≥2 for n≥6, ce≥2n², and m²/(m−1) increasing for m≥2, so ≤n²/(n−1). Thus ratio <(35/4)[1/(2(n−1))+1/(4n²)]≤(35/4)[1/10+1/144]<1, using √3<7/4 and π²<10. Hence strict adjacent class separation for every n≥6. Transitivity gives any k1<k2.

## 7. Exact comparisons n=3,4,5

For n=4,5, the four adjacent (n,k) panels k=0,1 are checked with the same upper correction and exact S difference. V0 cancels, so use
gap=cL(2π/c)+eL(2π/e)−(c+1)L(2π/(c+1))−(e−1)L(2π/(e−1)).
Subtract ce/(6n)(g(α_c)−g(α_e))²; the exact lower bound for the worst is >209102800124777/5000000000000000, strictly positive.

For n=3 the two classes k=0,1 are the only comparison. For all-outie use relaxed class means A_c=2π/3 and A_e=π/3, and tangent reference D_c=4π/5, D_e=3π/5 (3D_c+6D_e=6π). Jensen and W_DD≤−1 give upper bound
3W(2π/3,4π/5)+6W(π/3,3π/5)+(g_c−g_e)²
where g_c=W_D(2π/3,4π/5), g_e=W_D(π/3,3π/5). Mixed k=1 has lower bound 4W(π/2,D0)+5W(2π/5,D0). All 9V0 terms cancel; exact interval lower−upper >2097225833383857/10000000000000000, strictly positive. This does not rely on the source approximate figure or on Frigerio's inconsistent asymptotic constant.

## 8. Exact certificates and final limits

Self-contained v3>1 used for flat comparison: Milnor Lobachevsky Fourier expansion yields v3=(3√3/4)Σ_{j≥0}((3j+1)^−2−(3j+2)^−2). All terms positive; retain j=0,1 and √3>173/100 to get v3>160371/160000>1.

Exact finite replay `the accompanying dossier` ran unmodified via Python EXIT0. Uses fixed-point intervals at scale 10^16 with floors/ceilings on every arithmetic operation; π from Machin's identity with exact alternating rational series, sqrt3 via exact integer sqrt, sin/cos by 16 Taylor terms with rigorous absolute remainder, atanh via 24 power-series terms with explicit geometric tail (argument abs<3/4), log by 2atanh((x−1)/(x+1)). For each integral evaluates monotone left/right Riemann sums N=2048 with outward intervals, not binary floating-point evaluations in assertions. Results:
- 38 finite mixed flat certificates n3..9, either class; worst upper <−1228641848891781/5000000000000000.
- 4 adjacent n4/5 certificates; worst lower >209102800124777/5000000000000000.
- n3 lower−upper >2097225833383857/10000000000000000.
- exact rational uniform inequality constants for n≥10 candidate deficit and n≥6 monotonicity.
Earlier `the accompanying dossier` independently checks Gram identities and Schläfli formulas, 31,060 exact adjacent-k panels in the conservative large n range, and 1,080 orientation ray panels; the full proof now does not rely on signed straightening or the previous n≥300 threshold. The additional symbolic degenerate determinant and cofactor identities are elementary as given in §3.

All n≥3, every adjacent k in the required domain, arbitrary words, actual geometric realization, complete. This is a full publicly posed Conjecture 3.4 resolution candidate after independent audit; not a second count for Conjecture 3.5, not kernel-verified Lean, no remote write by this agent.


### Supplemental boundary-verification replay
`the accompanying dossier` actual Python EXIT0: exact symbolic Gram Schur complement, exact factored hyperideal-cofactor identity, 17,379 strict positive singular derivative panels on a rational π-scaled angular grid (198 special simultaneous vanishing-Gram and 17,181 ordinary cases), 8,559 A=0-only transfer controls. The analytic split in §3, not grid sampling, proves every real boundary point.


### Independent continuity of compactified angle volume (in addition to Feng–Ge §4.1)
The exact log-length formulas of §3 also yield an elementary uniform radial extension, so the compactified-volume premise does not depend on any unstated generalized version of Rivin. Fix an interior sector point p0, and for every q in the closed domain take q_t=(1−t)q+t p0, 0<t≤1. All strictly positive linear angular margins (each angle's distance from 0 and π, and each hyperideal angle sum's distance from π) are bounded below by a common constant times t along these radial segments, uniformly in q. Thus each sine of an angle is ≥C t, and every one of the four cosine factors of c_H,c_K is ≥C t, since the absolute signed sums are bounded by the incident-angle sum. Also
cos A+cos(x−y)=2 cos((A+x−y)/2) cos((A−x+y)/2),
and A+|x−y|≤A+π−D≤π−C t. Thus d=sin²D[cos A+cos(x−y)]² ≥C' t^6 uniformly. These determinants are also uniformly bounded above. The mixed and D decorated length logarithms in §3 are therefore O(1+|log t|) uniformly; the A length asinh(sin A sqrt(d)/sqrt(c_H c_K)) has the same bound, since c_H,c_K≥C''t^4. Radial angular derivatives are uniformly bounded. By Schläfli, |dV(q_t)/dt|≤C'''(1+|log t|) uniformly in q. Integrating between positive t values gives a uniform Cauchy estimate O(t(1+|log t|)), so V(q_t) converges uniformly on the closed domain to a continuous extension. It agrees with V on the interior and is concave by passing interior radial approximations to the limit. This independently justifies existence of the compact-slice maximum and Jensen at endpoint points.


### Closed-form all-outie parameters
The root G=0 of §5 has a particularly simple exact expression, giving a further independent check. Let u=cos(π/n)∈[1/2,1), t=−u/(1+u), D_e=arccos t, D_c=2π−2D_e. Then t∈(−1/2,−1/3], D_e∈(π/2,2π/3), D_c∈(2π/3,π), so D_c>A_c=2π/n and D_e>A_e=π/n for all n≥3. The two decorated-D length logarithm arguments are exactly equal:
(cos A_c−cos D_c)/(1+cos D_c)=(u²−t²)/t²=(u−t)/(1+t)=(cos A_e−cos D_e)/(1+cos D_e).
The middle equality follows by cancelling u−t and using u+(u+1)t=0. This directly supplies the two tetra shapes used on the real rotationally symmetric all-outie carrier.


### Redundant all-outie certificate for n≥4
For n≥4 all-outie has c=n≥4, e=2n≥8, so the comparison assignment S of §1 is positive even without using rotational transitivity. The same boundary exclusion §3–4 applies verbatim, including n≥10 analytic deficit bound. For n=4 through 9 the finite flat upper inequality additionally holds at k=0 for both possible classes. Expanded untouched interval replay `the accompanying dossier` adds precisely these 12 cases and returned EXIT0: 50 total mixed/all-outie flat exclusions, worst upper <−434343147997147/5000000000000000; unchanged four n4/5 comparisons and n3 comparison PASS. This independently provides geometric maximizers for every word and n≥4, so the direct rotational construction is logically needed only for the special n=3 all-outie, where the exact two-shape closed form is above.


# Independent full PASS — Adams et al. Bongles Conjecture 3.4 all n≥3, all words

Audited the accompanying dossier and independently executed both untouched new Python replays EXIT0. Finite replay:
- 38 mixed flat exclusions, worst upper < −1228641848891781/5000000000000000;
- 4 adjacent n4/5 comparisons, minimum lower >209102800124777/5000000000000000;
- n3 comparison margin lower >2097225833383857/10000000000000000;
- uniform exact rational constants PASS.
Boundary replay: exact Gram Schur and cofactor identities, 17379 singular derivative panels including 198 simultaneous vanishing-Gram cases and 17181 ordinary, plus 8559 A=0 controls. No floating assertions. These corroborate, not replace, the complete analytic case classification.

Primary Adams et al. arXiv:2501.02360v1 https://arxiv.org/pdf/2501.02360v1 p14 Conj3.4 lines633–650 asks monotonicity at fixed n as k increases to n/2, explicitly distinguished from separately resolved Conj3.5. The result proves strict separation between each adjacent k class for arbitrary cyclic word; no claim volumes depend only on k, no nonalternating cases. Actual Figs7–9 and Thm3.1 pp7–8 lines262–305 give triangular bipyramids, mixed original edge classes valence6 through local adjacent crossings; subdivision triples the sector count, doubles mixed incidence to12, D edge local valence3. Source gives c=n+k,e=2n−k on p14. Feng–Ge arXiv2502.06497v1 https://arxiv.org/html/2502.06497v1 lines157–161 and 407–420 explicitly gives open angle polytope 2I2H, compact continuous extension and concavity, with exact Schläfli. Previously independently audited drilled B∞ decomposition the accompanying dossier gives three identical sectors with A=0,D=2π/3,mixedπ/6, total5v3. No assumptions of preexisting positive sector metric. Bounded targeted priority searches located original and previous 3.5 results, no unrestricted 3.4 solution.

## Local analytic geometry
The angle domain in (A,D,x,y) follows directly from two ideal sums and two hyperideal strict inequalities; swapping H,K negates x,y, volume invariant and concavity gives V≤W(A,D). Symmetric decorated vertex Gram uses mixed lengths0, ideal pair product b=2expℓ_D. Independent inversion: antisymmetric eigenvalues 1+a,b, symmetric block determinant b(a−1)−4. Normalized inverse entries give T=tan²(A/2)=b(a−1)/(4−b(a−1)), R=tan²(D/2)=b(a+1)/(4−b(a−1)); solve a=(R+T)/(R−T), b=2(R−T)/(1+T). This yields exact ℓ_A=2atanh(tan(A/2)/tan(D/2)), ℓ_D=log((cosA−cosD)/(1+cosD)). Schläfli gives W_A,W_D; at A=0 integrate W_D=−log tan(D/2), giving W=V0−J(D)−L(A,D). W_DD≤−1/sin D≤−1 because (1+s)/(s−cosD) decreases with s≤1; W_AA at D0 equals −√3(1+p²)/(2(3−p²))≤−1/(2√3). Sector cap <2v3 follows by bounding increase of W(0,π/2) from D0 by (π/6)(log3/2)<1/3<v3/3. Lobachevsky duplication gives Λ(π/6)=3Λ(π/3)/2, integration ∫_0^D0 log tan(t/2)dt=−5v3/3, reflected full integral zero. Thus W(0,0)=W(0,π)=0 and every sector with D endpoint has zero volume by nonnegativity and upper bound.

## Boundary derivative, all cases
Mixed words n≥3,k≥1 have actual strict reference A=2π/class (class sizes≥4), D0=2π/3 and mixedπ/6. Incident edge sums exactly2π, all strict hyperideal margins. Compact closure contains max; all closed points approached by segment to reference. Each individual sector along this segment is finite continuous concave, so derivative near boundary bounded below by chord slope, cannot cancel another sector's +∞.

Face-normal Gram H,K block determinant sin²D; using unit vectors (cos q,±sin q) and link columns −(cos y,sin y), −(cos x,sin x), Schur diagonal zero, off−cosA−cos(x−y), yields det=−sin²D[cosA+cos(x−y)]². Hyperideal cofactors four cos half signed-sum factors via trigonometric determinant; every factor positive if vertex strict, nonnegative at boundary sum≤π. Vanishing factor has order1 on segment to strict reference. Exactly one zero incident plus sumπ gives order2, all-positive sumπ gives order1. Ideal diagonal cofactors zero. Jacobi complementary minors give |P_HI|=sinB/√d, |P_IJ|=sinD/√d, P_HH=c_H/d; normals and lightlike future choices yield exact decorated logs after spacelike normalization, ℓ_B=log sin B−½log c_H, analogue, ℓ_D=log sinD−½log d−log2. Jacobi on H,K yields sinh²ℓ_A=sin²A d/(c_H c_K); combining with asinh gives stated bracket. Thus Schläfli contraction coefficient C of log t is exactly min(s_A+j/2,(h+k0)/2)δA−jδD/2+Σzeroδi−hδu_H/2−k0δu_K/2. Leading coefficients positive, no hidden cancellation in bracket.
For det nonzero interior-D case, each zero mixed angle and every saturated hyperideal contributes strictly positive C, A term nonnegative. Otherwise only A=0 may remain. For det zero interior-D, bounds A≤D and |x−y|≤π−D force equality A=D and x=−y=±q; two mixed zeros and each saturated hyperideal order2. Derivative cosA+cos(x−y) along path at boundary =sinD(π−α)>0, so d order2. Hence C=δD−δA+Σzeroδi strictly positive since D0>α. No omitted special cancellation. If D=π, x=y=0 along entire reference segment; if A<π, ℓ_A→0, ℓ_D→+∞, δD<0, derivative +∞. Therefore any D endpoint at maximum forces A=D=π somewhere because D=0 in its bipyramid forces other two D=π. Such flat sectors are zero volume.
Large n≥10 flat exclusion: reference deficit ≤C0π²(1/c+1/e)≤15C0/n<1<v3 by exact cos/tan/atanh estimates, ce≥2n². One endpoint sector zero and other two each <2v3, all other bipyramids ≤5v3 by concavity W(0,D) and fixed local D sum2π. Contradiction. For n3..9, averaging after removing A=D=π sector yields two class averages A'=π/(d1−1),A''=2π/h1 and total D displacement−π/3. Strong concavity tangent bound at D0 and completion of square under weighted sum gives exactly −gbarπ/3−π²/(18R)+(d1−1)h1(g'−g'')²/(2R). Compare with reference, cancel all common V0 terms, leaving stated −V0 + d1 L(2π/d1)−(d1−1)L(π/(d1−1)) plus correction; replay rigorously negative even weaker −5/3. Thus every D endpoint excluded. Remaining A=0 with mixed positive, hyperideal strict has ℓ_A→0 by exact d/cofactor formula; transfer small A from another positive-A same edge class donor, preserving actual equations, strict other margins. Donor negative derivative, recipient zero, total increases. All boundary cases exhausted.

## Actual geometry and all-outie
At positive max, linear constrained Schläfli gives local decorated lengths in row space of actual local ideal sums and global edge equations. Hence adjusting individual local horospheres by corresponding μ precisely equalizes each global labeled edge length; finite HH lengths positive unaffected. Uniform shrink keeps face consistency. Face Gram triples determined by labeled edge lengths via −cosh ℓ,−exp ℓ,−2exp ℓ with diagonal spacelike1 or null0; determinants negative (one ideal: −c²−d²−2a cd; two ideal:−b²−2bcd), nondegenerate signature(2,1). Label-preserving time-oriented Lorentz isometry matches actual truncated lateral face and local horospheres. Gluing with total edge angles2π is smooth, no longitudinal holonomy since finite endpoint/perpendicular foot or endpoint horospheres fixed. Topological triangulation is actual manifold, no reversed edge as earlier topology audit (a reversed cyclic self-edge would give midpoint link Euler1 not S²). Added IJ diagonal internal to bipyramid likewise nonreversed. Truncation planes orthogonal to lateral faces give smooth geodesic boundary, and cusp cross sections glue compact Euclidean tori by isometries, no dilation or cone angle. Thus complete metric with boundary; double and Mostow–Prasad identify actual volume. Genuine geometric angles critical using common decorations and edge sums, hence maximize by concavity.
All-outie explicit independent construction: cyclic n-gon of identical outward monogons, each crossing visited twice consecutively, alternation fixes same initial over/under up to global reversal; cyclic rotation preserves diagram, equivariant Figs7–9 local cellulation, transitive original mixed classes as indexed by crossing and adjacent neighbors. Local angles invariant (symmetric apices), hence equal mixed class total; summing local ideal angle equations subtracting D incidences gives total2nπ, so all exactly2π. One c sector A_c=2π/n and two e sector A_e=π/n per bipyramid, choose D_e=π−D_c/2; D_c∈(A_c,π) yields D_e>A_e. Difference W_D(c)−W_D(e) strictly decreasing by W_DD, endpoints ±∞ (other term finite), unique zero. Then decorated IJ lengths equal, mixed all0, HH same by class, actual face glue/completeness as before. Includes n3 where uniform D0 candidate was invalid. Does not assume Frigerio triangulation same.

## All-word comparison and exact interval controls
Jensen per class on W, strong D concavity tangent at D0 and weighted D displacement sum0 give correction ce/(6n)(g_c−g_e)². For n≥6 adjacent k step m=e−c≥2; f(s)=sW(2π/s,D0), f''=(4π²/s³)W_AA≤−2π²/(√3s³). Integrating f' difference along k step gives lower bound π²/√3[1/(c(c+1))−1/(e(e−1))], equal numerator 3π²n(m−1)/√3 over ce(c+1)(e−1). g'≤A/C, C=1+2cosα_c≥2 gives correction/lower ratio ≤(2√3π²/C²)[m²/((m−1)ce)+m²/(c²e²)] using (c+1)(e−1)=ce+m−1. ce≥2n², m≤n, m²/(m−1) nondecreasing, ratio <(35/4)[1/(2(n−1))+1/(4n²)]≤strict1. For n4/5 same exact bound numerically certified by outward interval rational arithmetic. n3 all-outie upper tangent refs D_c=4π/5,D_e=3π/5 satisfy weighted sum and A<D both, correction coefficient1; mixed k1 strict reference lower from classes4,5, exact gap positive.
Finite arithmetic independently inspected: fixed-point floor/ceiling all operations enclose rationals; Machin π from alternating atan intervals and exact integer sqrt3. Nonnegative x≤π sine/cos 16 alternating terms with first omitted absolute bound (tails decreasing), atanh |arg|<3/4 uses 24 terms and geometric absolute tail; log identity exact. L and J integrands monotone, left/right Riemann sums valid with outward endpoints, N2048. Uniform estimates pinned exact rational inequalities and v3>1 via first two positive Milnor Fourier terms (as in previous audit). Thus strict margins rigorous and no reliance on approximate source volume table. Full Conj3.4 affirmative; Conj3.5 distinct prior, written/exact proof not native Lean.

## Exact all-outie closed-form addendum — PASS
For n≥3 put u=cos(π/n)∈[1/2,1). Define t=−u/(1+u)∈(−1/2,0), D_e=arccos t∈(π/2,2π/3), D_c=2π−2D_e∈(2π/3,π). Then A_c=2π/n≤2π/3<D_c, A_e=π/n≤π/3<D_e, proving strict positivity of both symmetric types for every n≥3 (including n3). Exact cosD_c=2t²−1 and cosA_c=2u²−1. The ideal-decorated Q exponent ratios are (u²−t²)/t² for c and (u−t)/(1+t) for e. With this t both equal u(u+2)>0, proving derivative equality without root search and matching IJ length. The same actual angle/face gluing argument applies. This explicit formula also independently validates the earlier intermediate-value proof endpoint solution.

## Supplemental uniform compactification proof — PASS
Author's final continuity addendum is independently valid. Fix strict p0 and q_t=(1−t)q+tp0 for any closed-domain q. Each angular margin from 0,π and each incident hyperideal sum from π is linear, ≥Ct, uniformly. Thus sine angles ≥C't; all four signed-sum half-angle cosine factors in each cofactor ≥C't because absolute signed sum≤incident sum≤π−Ct. And A+|x−y|≤A+π−D≤π−Ct gives both cos half arguments (A±(x−y))/2 ≥C't (absolute arguments bounded). Therefore d≥C''t⁶, c_H,c_K≥C''t⁴; upper bounds finite. Exact mixed and ideal decorated logs and A asinh ratio bounded in magnitude O(1+|ln t|) uniformly. Angular radial derivatives bounded, so Schläfli derivative uniformly integrable near0, with Cauchy tail O(t(1+|ln t|)). Uniform limit of continuous q-dependent interior volumes is continuous on closure, agrees with interior V, concavity passes by limit, and nonnegative. This independently justifies compact max and all boundary Jensen/cap arguments without relying on an unproved extension.

## Final expanded exact replay — PASS
the accompanying dossier independently executed untouched Python EXIT0. Diff vs original solely k loop adding k=0 for n4..9 and descriptive output label. Result: PASS 50 finite mixed and n>=4 all-outie flat exclusions, worst upper < −434343147997147/5000000000000000; 4 adjacent n4/5 min lower >209102800124777/5000000000000000; n3 margin >2097225833383857/10000000000000000; uniform constants PASS. For n≥4 k0 reference strict since c≥4,e≥8, same complete interior-max proof applies without rotational argument. Thus explicit closed-form all-outie realization is logically additionally needed only special n3. Full original and expanded proofs PASS.
