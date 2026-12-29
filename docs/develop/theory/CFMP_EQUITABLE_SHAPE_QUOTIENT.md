# Equitable shape quotients without carrier automorphisms: ordinary full-turn geometry of an asymmetric minimum-six triangulation

## Scope and actual library
Library-first follow-up to protected source-theories `docs/develop/theory/CFMP_OrbitStabilizerSaturation.md` (dev blob 811d2c6236d903099d99047197527277897a194d), whose orbit-stabilizer saturation theorem uses a global finite group of actual simplicial automorphisms. Also related to actual protected OriginalCosineDeterminantInterface blob 5313a9497d36d1cd06d045384b201594656a0f55, owner saturation #1409, singleton high criterion #1698 and later all-degree selective cross-safe theorem. The new theorem replaces global group action by exact equitable incidence across block-labelled local shape classes and their local stabilizer slot orbits. It is not unrestricted CFMP and no world-first claim. Importantly the literal minimum-six witness below has **trivial full marked simplicial automorphism group**, so the previous global group averaging theorem does not certify it (it also has a locally possible three-owner split flat). No changes to prior manuscripts.

## 1. Definitions
Let K be any finite genuine orientable face-paired ideal triangulation with closed connected negative-Euler vertex-link components, unreversed edge circuits, actual finite tetrahedron set T and actual global edge-owner set E. Repeated owner occurrences in one tetrahedron are counted separately among its six slots. Prescribe positive owner totals τ_e constant on each block A of a partition P of E. Assume a strict local angle allocation b: all literal b>0, every local vertex's three incident b sum <π, and all actual owner sums τ_e.

Color each local edge by the block of its actual owner. Group tetrahedra by block-labelled K4 isomorphism under arbitrary vertex permutations, called a shape class C, choose a canonical local frame for each, and fix any color-preserving identification of every cell in C with its canonical frame. The group H_C of vertex permutations preserving the canonical block coloring acts on the six slots. Each edge-slot orbit J lies wholly in one block A(J). For actual e∈A(J), write n(C,J,e) for the number of literal occurrences of owner e at slots of J in all cells in C. One may also refine a block-labelled shape class into several classes of the same shape, imposing equitability and the candidate tests separately; all subsequent proofs sum over those classes. This is independent of the arbitrarily chosen identifications because alternative identifications differ by H_C and preserve J.

Call the partition **equitable** if n(C,J,e) is independent of e∈A(J) for every class C and every orbit J. In particular, for m=|C|, its common value is m|J|/|A(J)|, necessarily an integer. This uses actual owner IDs, not just matching totals per block or per class; equal degree alone is insufficient.

## 2. Equitable projection is globally energy-nonincreasing
Use Feng–Lin, arXiv:2610.25217v3, Theorem 3.6 for the positive generalized minimizer in the prescribed strict allocation class. Its text attributes the underlying result to Luo–Yang, *Volume and rigidity of hyperbolic polyhedral 3-manifolds*, arXiv:1404.5365, DOI 10.1112/topo.12046, Proposition 6.12 (arXiv numbering). The extended convex co-volume is the corresponding Luo–Yang machinery, as used in the prior source. (For min6 and negative-Euler links, the strict angle allocation follows from the established Feng–Lin angle feasibility result, but we explicitly assume it here and verify it for the witness.) The extended local co-volume c is convex on the full length-coordinate domain and invariant under relabeling vertices. The energy is the sum of c over all actual cells minus Σ_e τ_e l_e. Critical points give the prescribed totals. These are length coordinates l, not coshes; the projection below is arithmetic mean of LENGTHS.

For any length vector l, let ̄l_e=|A|^{-1}Σ_{u∈A}l_u on each block A. For a class C, make a finite multiset of its canonical six-slot length vectors after all H_C permutations, one vector per actual cell and group element. Every vector has exactly its cell's co-volume by invariance. Fix a canonical slot j∈J, where J is its H_C orbit. Uniform counting of group elements sends j to each slot in J exactly |H_C|/|J| times. Thus the jth coordinate of the arithmetic mean of this multiset is
```
(1/(m|J|)) Σ_(t∈C) Σ_(i∈J) l_(owner(t,i))
= (1/(m|J|)) Σ_(e∈A(J)) n(C,J,e) l_e
= (1/|A(J)|) Σ_(e∈A(J)) l_e.
```
This is exactly the canonical cell vector from ̄l, simultaneously in all six slots. Convex Jensen gives m c(̄l in C)≤Σ_(t∈C)c(l in t). Sum over all classes. The linear target term is unchanged since τ constant on each block. Therefore the actual global energy is nonincreasing under this projection, for every l. No global carrier automorphisms, no artificial duplicated lengths, and no assumption that the quotient restricted critical equations imply actual criticality are used.

Take the positive generalized GLOBAL minimizer promised by the cited theorem. Its projection remains strictly positive (finite averages of positive lengths) and is again a global minimizer by Jensen and minimality. The global energy is differentiable there, so its gradient vanishes in EVERY actual owner coordinate, supplying target τ at each actual owner. This produces a block-equal genuine generalized critical metric.

## 3. Exact finite saturation criterion
In a block-equal metric, every actual cell in a shape class has identical generalized dihedral angles in its canonical frame. If this type is flat, positive generalized hyperideal flat-packet classification says exactly one opposite pair P has dihedral angles π, others zero. The selected pair must be invariant as a set under H_C, since its block-equal canonical length vector is invariant and angle assignment equivariant. In particular P is a union of complete H_C slot orbits. There is exactly one selected opposite pair, not an averaging over different flat patterns.

For each H_C-invariant opposite pair P, each participating block A, define the per-owner contribution
```
c_A(C,P)=π m·|P∩slots(A)|/|A|.
```
It is exact, not just a block mean: sum the equitable literal counts in the complete selected slot orbits J⊆P having color A. It is an integer multiple of π. If a given pair is intrinsically impossible by any established local Gram obstruction it may be omitted. Require for every remaining candidate (C,P):
* some participating block A has c_A(C,P)>τ_A; OR
* every participating block A has c_A(C,P)≥τ_A.

The first alternative excludes any actual flat class, by nonnegative contributions in other cells. In the second, all participating owners are saturated, since strict inequality would itself be impossible. Let F be the set of flat cells and S the actual owners selected in any of them. Every e∈S is saturated, and no ordinary cell contains it because ordinary angles strictly positive. Thus every literal occurrence of any e∈S lies in F. If F nonempty, the sum of actual angles on S is precisely 2π|F|, because all flat active slots belong to S. But the sum of strict allocation on those same actual owner occurrences is equal to Σ_(e∈S)τ_e and strictly below 2π|F|: each cell's four vertex budgets count each literal angle twice, and all slots outside S have nonnegative allocation. Contradiction. Thus F=∅, the actual block-equal critical metric is ordinary. Strictly positive ordinary Hessian and global convexity imply uniqueness among all generalized critical metrics: if another existed then the full segment would minimize, contrary to local strict convexity at an ordinary point. The Hessian on actual coordinates is PD since it is Σ Q_tᵀ H_t Q_t, where the stacked literal restriction Q is injective (every actual owner appears), not because any individual Q_t must be surjective with repetitions. Length equality across actual paired lateral faces gives the actual isometric gluing, and at fullturn the edge angles give no cone defect.

The old global automorphism criterion is recovered by choosing owner orbits as blocks and using actual cell orbits in a more refined grouping, where each slot-orbit equitable allocation follows by transitivity of the owner action. The present class grouping may ignore a global action altogether; its sufficient condition can be tested directly on literal occurrence counts. This is an equitable quotient theorem of independently useful scope, not a claim that all arbitrary partitions or equitable partitions satisfy the saturation inequality.

**Singleton-block corollary.** With every actual owner its own block, equitability automatic. If every owner-labelled shape admitting a locally possible distinct-owner selected opposite pair occurs at least twice, and fullturn τ_e=2π, the condition holds: a distinct pair in m≥2 gives mπ to each selected owner, and a same-owner pair always gives 2mπ. No local two-owner restriction. This is not a new general valence threshold.

## 4. Actual asymmetric twelve-cell minimum-six witness
Use local edge order (01,02,03,23,13,12), omitted-face labels0..3. Base four-tet pairing records (t,f;s,g;p):
```
[2,2,0,3,[1,2,3,0]]
[1,2,3,0,[1,3,0,2]]
[2,3,0,0,[3,1,2,0]]
[3,3,1,1,[0,3,2,1]]
[3,1,0,1,[0,1,3,2]]
[2,0,0,2,[2,0,3,1]]
[1,0,3,2,[2,0,3,1]]
[2,1,1,3,[1,3,0,2]]
```
Every p is odd, p(f)=g. Lift to three sheets k=0,1,2 by distinct permutations v_i of the three sheet labels, one per listed pair, with inverse sheet permutation on reverse crossing:
```
[2,1,0]
[0,2,1]
[1,2,0]
[2,0,1]
[2,1,0]
[0,1,2]
[0,2,1]
[1,2,0]
```
Thus on listed pair from t to s, cell4k+t face f is paired to cell4v_i(k)+s face g with full vertex permutation p. All 48 faces paired exactly once, preserving orientability. This is a literal construction of a carrier, not a claim of an unbranched cover of an already geometric base. Actual face and edge-end unions give these 12 owner rows:
```
0 1 2 3 2 2
3 2 3 3 3 0
2 3 1 2 0 2
3 2 0 3 3 3
4 4 2 3 2 2
3 2 3 3 3 1
2 3 4 2 4 2
3 2 4 3 3 3
1 0 2 3 2 2
3 2 3 3 3 4
2 3 0 2 1 2
3 2 1 3 3 3
```
Actual owner degrees (6,6,24,30,6). Dual graph connected. Corner triangle adjacency has one component. All ordered edge ends unreversed and each endpoint occurrence star is a connected 2-regular circuit within its component, as witnessed by full face-edge incidence union with degree two. Hence the vertex link is a closed connected orientable surface, with 48 triangles,72 sides,10 vertices, Euler −14 and genus8. Strict equal-share allocation of 2π/degree at each literal occurrence has max corner 3π/4 (exact denominator60 max45), so actual fullturn target has strict allocation without a separate existence assumption.

Partition owners A={0,1,4}, B={2}, C={3}; each A owner degree6. Actual canonical block-word shape classes, ordered in physical frame (01,02,03,23,13,12), are 001121 and 012222 when blocks A,B,C written 0,1,2. Each shape class has six cells and trivial local block-color stabilizer. Their actual canonical owner rows are respectively:
```
1 0 2 2 3 2
1 0 2 2 3 2
4 4 2 2 3 2
4 4 2 2 3 2
0 1 2 2 3 2
0 1 2 2 3 2

0 2 3 3 3 3
0 2 3 3 3 3
1 2 3 3 3 3
4 2 3 3 3 3
4 2 3 3 3 3
1 2 3 3 3 3
```
Thus in every slot of color A the three actual owners each occur twice; B,C singleton blocks automatic. Every candidate opposite pair using B or C has 6π or more on the singleton selected owner; even a pair using only A would give 4π on each A owner. All six actual shape opposite candidates hence exceed fullturn. The theorem supplies ordinary unique geometry.

## 5. Why previous tests do not certify this witness
There is no nontrivial global marked simplicial automorphism. Any automorphism is determined by the image cell of tetrahedron0 and a full permutation of its four vertices, since crossing a paired face uniquely determines the next full vertex permutation (including omitted vertex). If the local map at t is q and the face pairing t→u is p, and the corresponding target face pairing at image cell s is r, the forced full map at u is r∘q∘p^{-1}. Multiple reached paths must agree; image cell map must be bijective. The connected dual graph makes this a complete enumeration of 12×24=288 seeds, with only the identity surviving. The companion tests all of them directly. Thus the previous global orbit theorem has only singleton cell/owner orbits here and cannot exclude a locally possible split.

Not all cells are locally bichromatic, nor does prior selective cross-safe guarantee hold. E.g. class 012222 has three distinct block labels, and each actual canonical cell has r=A, a=B, b=o=c=d=C; its distinct actual opposite pair A/C is locally possibly flat. At positive coshes r=100,a=3,b=o=c=d=2, actual original numerator N=−18988, D1=11212,D2=10807, N²−D1D2=239376060>0, hence raw cosine strictly below −1 (generalized flat selected pair). This is just a local exact admissible length-panel counterexample to universal no-π, NOT a global solution. Consequently no universal cross-witness can exclude that pair. With trivial global group, neither old orbit budget alternative holds on that pair: each selected distinct actual owner receives only π from singleton cell orbit. Equitable shape projection instead uses the whole shape class without assuming a global automorphism.

No claim this particular triangulation is new in world literature or that the published general min6 counterexamples are contradicted. The result is a new sufficient condition and actual nontrivial minimum-six witness beyond the previous project orbit and cross-safe criteria. It does not exclude every known sufficient metric-box theorem, and none claimed.

## 6. Exact author replay
Companion dec31-cfmp-equitable-shape-quotient-replay.js executes standalone in Node or hosted V8. It computes actual literal owner/endpoint identifications, all 48 face incidence and 144 oriented endpoint adjacency multiplicities, connected dual and link, no reversal, exact Euler−14, 12 canonical slot-orbit equitability checks, six strict integer budget checks, strict corner45/60, local flat polynomial witness and 288 complete automorphism seeds. Hosted V8 actual PASS all checks, count1 automorphism, exact actual five degrees above. The replay checks finite topology and integer resource controls, not the analytic convex minimization theorem (proved in §§2–3 using established machinery). No native compilation or remote work asserted.
