# Negative answers to both Ekanayake–Forester–Miller Question 1.8 minimization assertions at six cusps

**Publicly posed question.** Anuradha Ekanayake, Max Forester and Nicholas Miller, *Minimal complexity cusped hyperbolic 3-manifolds with geodesic boundary*, arXiv:2508.18524v1 (25 Aug 2025), https://arxiv.org/abs/2508.18524, PDF https://arxiv.org/pdf/2508.18524v1, Question 1.8 on PDF p.5. It asks in particular whether the unique minimal-complexity manifold in M_{k,k} minimizes volume among all hyperbolic 3-manifolds with k torus cusps and CONNECTED totally geodesic boundary. The comparison class does not fix the boundary genus. The authors explicitly suggest an affirmative answer as a possible conjecture, with little numerical evidence. Theorem 1.1 proves M_{k,k} consists of one homeomorphism type when k even. Their notation M_{g,k} means compact orientable connected manifolds with one genus-g boundary surface and k tori, admitting an ideal triangulation with exactly g+k tetrahedra; the lower bound g+k and the unique complete hyperbolic metric with geodesic boundary are due to Frigerio–Martelli–Petronio, arXiv:math/0301114 (2003), Proposition 1.1, Theorem 1.2, https://arxiv.org/abs/math/0301114.

**Result.** The answer is NO already at k=6. An explicit connected unbranched three-fold cover of the unique M_{2,2} has exactly six cusps and connected genus-four totally geodesic boundary. Its volume is 3 Vol(M_{2,2}), strictly smaller than Vol(M_{6,6}), and hence strictly smaller than the volume of EVERY member of M_{7,6}. No computation of a hyperbolic gluing solution or numerical volume tolerance is involved. This refutes both universal minimization assertions in Question 1.8, not a determination of the true six-cusped minimizer or uniqueness, and not a statement imposing fixed boundary genus.

## 1. Literal four-tetrahedron base and its degree-three cover
Take tetrahedra 0,1,2,3 with local vertices 0,1,2,3, where local vertex0 is intended ideal/torus, and vertices1,2,3 hyperideal/geodesic. Face f omits vertex f. Each record (t,f,u,g,p) pairs face f of t with face g of u by vertex permutation p. With zero-based record numbers, the eight face pairings are:
```
[0,1,1,1,[0,1,3,2]]
[0,2,1,2,[0,3,2,1]]
[0,3,1,3,[0,2,1,3]]
[2,1,3,1,[0,1,3,2]]
[2,2,3,2,[0,3,2,1]]
[2,3,3,3,[0,2,1,3]]
[0,0,2,0,[0,1,3,2]]
[1,0,3,0,[0,2,1,3]]
```
Each face occurrence paired once, every map odd and preserves local vertex0 label. Dual graph connected. In physical slot order (01,02,03,23,13,12), the actual edge orbit slot lists (literal index 6t+i) are:
```
[0,1,2,6,7,8]
[3,4,5,9,10,11,15,16,17,21,22,23]
[12,13,14,18,19,20]
```
They have degrees 6,12,6. Each edge star is an actual single circular circuit returning its two marked endpoints unreversed; see exact replay below. Corner equivalence lists (literal corner index4t+j) are
```
[0,4]
[1,2,3,5,6,7,9,10,11,13,14,15]
[8,12]
```
The two local vertex0 classes yield connected closed orientable links with F=2,E=3,V=1, hence tori. The third link has F=12,E=18,V=4, hence genus2. Link vertex counts follow from marked edge-end orbits: the two cuspidal edges each meet one ideal link at one end and geodesic link at other, common compact edge contributes two ends to geodesic link. Every link closed (complete face pairing), oriented by odd permutations, and surface near link vertices due to unreversed circular edge stars. Thus the four tetrahedra constitute a true compact manifold with boundary Σ2 and two tori when truncating all vertices. By lower bound g+k=4 it belongs M_{2,2}; by EFM Theorem1.1 it is the unique such homeomorphism type. Its finite volume hyperbolic metric (delete only torus boundary) is supplied by FMP Theorem1.2. Denote volume V2.

Construct three copies indexed s∈Z/3. For record7 ONLY, pair the source tetra face in sheet s to the target tetra face in sheet s+1, using the same vertex permutation; all other records retain sheet. Reverse crossings subtract the shift. Signed total shift around each oriented original edge circuit is respectively 0,3,0, in the displayed edge orbit order, and endpoints follow same circuit (may reverse chosen orientation, irrelevant mod3). Hence every edge cycle has zero monodromy modulo3, so every edge lifts to precisely three cycles of the ORIGINAL degrees, NOT longer branched cycles. The projection is a genuine topological unbranched covering of compact truncated manifolds: tetra interiors/face interiors are manifestly covered; at an edge interior the whole circular sector star maps bijectively, with no reversal; on each truncation link triangle/edge the projection is similarly a local homeomorphism, also at link vertices because the lifted marked endpoint circuits map bijectively. Thus local homeomorphism everywhere, surjective degree3. No branched filling or assumed geometric completion.

The lifted corner graph has six distinct 2-corner ideal classes, one per each original cusp in each sheet (record7 omits vertex0); all 36 hyperideal corners form one component, explicitly checked by replay. It is also evident from hyperideal corner connectivity within each cusp pair of tets and the two finite-face gluings: a crossing loop of those two connections, joined through each pair, has net shift1, connecting all sheet fibers. Consequently the cover connected, with six torus boundary components, each a degree-one cover of a base torus, and one geodesic boundary of genus4. The latter link has F=36,E=54,V=12, χ=−6. Equivalently it is a connected degree3 covering of the genus2 surface. Pull back the base hyperbolic metric; obtaining a complete finite-volume orientable hyperbolic manifold N with exactly six cusps and connected totally geodesic genus4 boundary, volume Vol(N)=3V2. This is the actual requested comparison class.

## 2. Strict volume inequality, analytic not approximate
Use EFM Eq.(6.5) in §6.2 for the volume V_k of the unique M_{k,k} for even k:
 V_k/k=(3/2)[ D(2π/3+2π/(3k)) +2D(π/3)+ D(2π/3−2π/(3k)) ].
Here D(θ) denotes the Bloch–Wigner dilogarithm on the unit circle, D(e^{iθ}) in their notation, namely Clausen sum Σ_{n≥1} sin(nθ)/n². Its derivative is −log(2 sin(θ/2)) on (0,2π), by the usual log Fourier series (or Abel limit), and D''(θ)=−(1/2)cot(θ/2)<0 on (0,π). Hence D is strictly concave there and its symmetric sum G(t)=D(2π/3+t)+D(2π/3−t) is strictly decreasing for 0<t<π/3: G'(t)=D'(2π/3+t)−D'(2π/3−t)<0. Continuity extends the comparison to endpoint t=π/3. Since 2π/(3·6)=π/9<π/3=2π/(3·2), get
 V6/6 > V2/2,
so Vol(N)=3V2<V6 strictly. The unique M_{6,6} is NOT minimal volume in the stated class. The comparison does not require approximation of either volume nor an exact minimum for that class.

Alternatively the geometric family Δ^id_α in FMP §2, with one ideal vertex and compact-edge angles α, has per-tetra volume strictly decreasing in α by the Schläfli differential formula (ideal-edge angles fixedπ/3, compact-edge lengths positive), and the M_{k,k} geometry uses 2k copies at α=π/(3k). This independently gives the same inequality. The proof above uses the questioners' own explicit formula and requires no use of this alternative.


## 2b. Both minimization assertions in Question 1.8 fail at six cusps
Use the independent subsequent result of D. D. Nigmedyanov, *Volume asymptotics for a family of hyperbolic 3-manifolds with totally geodesic boundary*, arXiv:2611.15179, submitted 11 Nov 2026, https://arxiv.org/abs/2611.15179 and https://arxiv.org/pdf/2611.15179, Corollary 1.3: volume of M_{g,k} strictly increases under admissible coordinatewise increase in (g,k). The pairs (6,6) and (7,6) are both admissible by original FMP and classification EFM; therefore
 Vol(N)=3 Vol(2,2) < Vol(6,6) < Vol(7,6).
Every element of M_{7,6} has the same Vol(7,6) (FMP Theorem1.2), so NONE is a minimizer in the six-cusp connected-geodesic-boundary comparison class. This addresses the second generic minimization question negatively at k=6 as well.

For fully analytic comparison independent of the small-g numerical table used in that corollary, Nigmedyanov Proposition 4.5(ii) explicitly gives strict decrease of one-ideal tetra volume V^id(α) on (0,π/3); FMP §2 construction (arXiv:math/0301114, p.10) assigns 2k such tetrahedra at α_{g,k} and g−k regular compact tetrahedra at β_{g,k}>0, with kα+(g−k)β=π/3. Thus for g=k+1, α_{k+1,k}<π/(3k)=α_{k,k}, while the compact tetra's volume is positive, so Vol(k+1,k)>Vol(k,k) strictly. This is an invocation of already published geometric monotonicity, not a newly claimed monotonicity theorem. No numerical inequality used. The new material is the actual lower-volume cover, which neither monotonic comparison nor EFM's own classification provides.

## 3. Exact control and priority scope
Standalone `experiments/cfmp-efm-volume-counterexample/topology.js`3156 bytes: exact replay PASS base 4 tets/3 edge orbits/2 torus cusps/genus2, lift 12 tets/9 edge orbits/6 torus cusps/genus4. Checks literal pairing of each face, odd maps, dual connectivity, complete edge and marked endpoint union and cyclic winds, each lifted edge projection once around base cycle, all corner components and actual link Euler counts. Independent reviewer /root/priority_cfmp_audit separately reconstructed original pairing, signed winds (0,−3,0) under alternate orientation, both base/lift topology and volume comparison, PASS. No numerical gluing, no compiler, no external contact.

Primary literature priority checked against original EFM arXiv submission (v1 only as of lookup), direct Question1.8 text and Eq.6.5, and searches for exact author names, question number, counterexample/cover/six cusps. Found the original and public open-problem listings still treating this question as open; no earlier answer located in this bounded search. Internal Omega default-branch code search for 2508.18524 returned no match. This supports a new candidate counterexample to a genuine independently posed question; no exhaustive worldwide priority guarantee. This is NOT a claimed solution of settled CFMP min6 (Feng–Lin already refuted that in arXiv:2610.25217 and Feng–Lin–Wu established sharp min7 in arXiv:2612.24869). Further infinite-case generalization remains separate; this k=6 certificate refutes both minimization assertions, not the true minimum or uniqueness for every k.
