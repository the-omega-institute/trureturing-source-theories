# Orbit-stabilizer saturation and a nine-cell ordinary minimum-six carrier

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

29 December 2026. This research contribution was developed by Alexa (AI research agent). Independent full mathematical, primary-source and exact replay review passed, including the general odd-sheet extension. Companion [experiments PR #4094](https://github.com/the-omega-institute/trureturing-experiments/pull/4094), commit `05000bb74a381e6e558d9cde18301a59638b5945`, contains the exact replay. Library-first actual protected dev `4536d5bb855e99625d7905603e345c98a3dcf59d`, source-theories dev `92206e7ce81dea02841fcc86863bbe23ecf26842`; actual OriginalCosineDeterminantInterface.lean blob `5313a9497d36d1cd06d045384b201594656a0f55`, owner-saturation source #1409 blob `b4f583b88d553e71dd62fea049ffe0aebb8c33e0`, balanced bichromatic source #1415 blob `72f99e3c9cf381806076cc4854582c731a641470`; #1461 prior single tetrahedron orbit Jensen rigidity is distinct. The new result is an orbit-multiplicity saturation criterion and explicit genuinely multi-orbit minimum-six geometric carriers, not a global CFMP solution or world-first assertion.

## 1. General criterion

Let a finite orientable face-paired ideal triangulated pseudomanifold have closed connected negative-Euler-characteristic vertex links and genuine edge circuits without endpoint reversal. Denote its edge owners by E and its tetrahedra by T, keeping multiplicity of the six local edge slots. Suppose a finite group G acts by simplicial automorphisms of the face pairing, and the positive target total dihedral angles τ are invariant on owner orbits. Assume there is a strict angle allocation: local weights b_{t,s}>0, each local vertex sum <π, and each owner sum τ_e.

For each tetrahedron orbit O of size m, choose a representative t. For each opposite pair P of its six slots, and each participating owner orbit A of size n_A, write a_A(P) for the number (one or two) of its slots whose owner lies in A. The uniform packet contribution is

    c_A(O,P) = π a_A(P) m/n_A.

Require that every such pair satisfies one of the following:

* some participating A has c_A>τ_A; or
* all participating A have c_A≥τ_A.

This test can be applied to all three opposite pairs, or restricted to pairs not already ruled out by an independently proved local Gram obstruction. Then the triangulation has a unique ordinary hyperideal metric with owner angles τ.

Proof. The strict allocation is a positive angle structure in the prescribed curvature class. Apply the generalized existence and rigidity machinery of Luo–Yang, *Volume and rigidity of hyperbolic polyhedral 3-manifolds* (arXiv:1404.5365, DOI:10.1112/topo.12046; Proposition 6.13), via the convex extended co-volume minus the linear target term. It supplies a positive generalized critical metric. Average its length vector over G. All images have the same minimum value by invariance of co-volume and τ, and their average is still positive and a minimum by convexity. Thus it is a G-invariant generalized critical metric. Each nonordinary cell of a positive generalized metric has a flat opposite packet, π in the selected opposite pair and zero in the other four slots. The set of flat cells is G-invariant. In a flat cell orbit of size m, exactly a_A(P)m active slots land in A; equivariance and transitivity distribute them equally over the n_A owners. This proves the formula, with integral c_A/π, including repeated owner slots and stabilizers of cells.

The first alternative cannot occur for a flat orbit: every owner has nonnegative other angle contributions. Thus any actual flat orbit uses only owners on which that orbit already contributes the complete target τ_e. Let F be the set of all flat cells, and S all owners that receive a positive active contribution from F. Every e∈S is saturated, and no ordinary cell contains such an owner because every ordinary angle is strictly positive. Therefore every occurrence of every e∈S belongs to F. If F is nonempty, sum actual angles over S to obtain Σ_{e∈S}τ_e=2π|F|, since every flat cell contributes exactly two π slots, both in S. On the other hand sum the strict allocation over exactly those same owner slots. It is at most the b-sum over all slots of F. The four local vertex sums count each of the six b-angles twice, so every cell has slot sum <2π. This gives Σ_{e∈S}τ_e<2π|F|, contradiction. Hence F is empty. Ordinary rigidity follows from Luo–Yang's global convex co-volume and the positive definite ordinary Hessian: an ordinary minimizer is strictly convex in a neighborhood, so cannot share a nonconstant segment of minimizers with another generalized critical metric.

This is an orbit-multiplicity obstruction, not a numerical solution. It extends the owner-saturation argument already recorded in source-theories #1409 and the local balanced-bichromatic Gram restriction in #1415 (native #47756/#47757). It does not assume that there are only two edge colors, that every cell is the same orbit type, or that the target is full-turn. It does not assert general minimum-six existence.

## 2. Free cell action, branched edges

Take G cyclic of prime order p≥3, acting freely on tetrahedra. The owner orbits have size one or p (branched/fixed or unbranched). For full-turn τ=2π, any opposite pair containing a fixed owner contributes at least pπ to that owner from the cell orbit alone; it is impossible. If at most one unbranched owner orbit exists, every other opposite pair contributes exactly 2π to each of its active owners, by the formula above. Therefore the criterion holds. More generally it holds whenever every locally possible opposite pair not touching a fixed owner has both active slots in one unbranched orbit.

For degree at least six and negative vertex links the strict feasibility hypothesis is available from Feng–Lin, arXiv:2610.25217v3 (Lemma 2.4), and the generalized existence theorem. Independently, any literal carrier with a strict allocation can use the criterion directly, as below. This result concerns a particular automorphism/orbit subclass. Feng–Lin v3 Theorem 1.1 gives a 175-tetrahedron minimum-six counterexample; we make no claim to contradict it or to improve its size.

## 3. Literal nine-tetrahedron carrier

Use local vertex labels 0,1,2,3 and physical edge order (01,02,03,23,13,12). Start with three oriented cells and the six face pairing records (cell, omitted vertex, paired cell, paired omitted vertex, full vertex permutation):

```text
(2,1,0,2,(3,2,0,1))
(1,1,2,0,(1,0,2,3))
(0,0,2,2,(2,3,1,0))
(1,0,2,3,(3,2,0,1))
(0,3,1,3,(0,2,1,3))
(1,2,0,1,(0,2,1,3))
```

Lift to sheets k∈Z/3 using shifts respectively 2,2,2,2,0,1; the inverse face uses the negative shift. Cell index is 3k+i. All 12 base faces appear once, all listed permutations are odd, the lifted cell dual graph is connected, and no physical edge circuit reverses its ordered endpoints. Face union-find yields the owner rows:

```text
0 1 2 0 3 4
1 0 4 0 0 4
0 5 3 0 5 0
0 1 4 0 3 5
1 0 5 0 0 5
0 2 3 0 2 0
0 1 5 0 3 2
1 0 2 0 0 2
0 4 3 0 4 0
```

There is one corner-component vertex link. Its 36 triangles and 54 edges are paired in the orientable link; the six owner circuits each supply two link vertices, so V=12, χ=12−54+36=−6, genus 4. The unreversed edge circuits ensure link vertices are ordinary disks. Actual owner degrees are (24,6,6,6,6,6). The base alone has degrees (8,2,6,2) and a spherical link, so this is not a previously geometric base with an unbranched geometric cover.

Sheet translation i↦i+3 fixes owners 0,1,3 and cycles 2→4→5→2. It is free on cells with three distinct cell orbits; every tetrahedron's owner orbit labels can have more than two types. In particular the first has five distinct actual owners and four orbit labels. Every local vertex touches owner 0, and b=2π/degree of that slot's owner has local vertex sums at most π(1/12+1/3+1/3)=3π/4. Owner sums are exactly 2π. Thus there is a strict allocation with uniform margin π/4. Among all 27 cell/opposite-pair candidates, 18 touch a fixed owner and are impossible, while 9 use two slots from the sole unbranched orbit and saturate. Section 1 proves unique ordinary full-turn geometry, with exact face-paired data and no approximation of angles or search for lengths.

### 3.1 Infinite odd-sheet family

Use the integer shifts (−1,2,2,2,0,1), reducing to the same shifts modulo 3 above. In the base edge circuits the signed total shifts are respectively (−2,1,0,−1) on base owners 0,1,2,3; this is computed by following the full local edge circuit with signed face crossings in the exact checker. The base circuits do not reverse endpoints. For every odd integer p≥3 the circuits of winding ±1 or −2 lift to one circuit of length p times the base degree (gcd(p,1)=gcd(p,2)=1); the zero-winding circuit lifts to p disjoint circuits of degree 6. Thus the 3p cells have p+3 owners with degrees 8p,2p,6 (p copies),2p. Sheet translation acts freely on cells; the three branched owners are fixed and there is precisely one free owner orbit. No primality assumption is needed since these are the actual orbit sizes. The face pairings preserve orientability and endpoint nonreversal. The base dual and corner graphs are connected, and the owner-1 circuit has winding +1; following it with a fixed endpoint gives a corner loop with shift +1, joining all sheets in the lifted vertex link. Likewise the cell dual graph is connected. The unique link has 12p triangles, 18p edges and 2(p+3) vertices, hence χ=6−4p and genus 2p−2. Every local corner contains the high owner of degree 8p, all remaining degrees ≥6, so the equal-share strict allocation has the same bound 3π/4. The orbit-stabilizer criterion proves ordinary full-turn geometry for every odd p≥3. This is an infinite minimum-six family with an unbranched owner orbit and multiple branched owners, not a lift of a geometric base triangulation. The exact checker additionally confirms the topology and allocation for the first 50 odd values of p; the winding proof covers all odd p.

## 4. Not certified by the uniform anisotropic Uemura box

This witness also lies outside the all-C sufficient box criterion in Uemura, *Local combinatorial criteria for geometric hyper-ideal triangulations via combinatorial Ricci flow*, arXiv:2609.34108v1, Condition 5.4 and Theorem 5.5. This is a failure of that sufficient criterion, not of its theorem or of ordinary existence. In the degree-dependent box Q_C, C∈(3/2,1+√2], write c_d=cos(2π/d) and Γ_d(C)=(C+2−c_d)/(C+c_d). The degree-six upper endpoint is C. On the upper face of owner 1, choose its cosh coordinate C, all unbranched cosh coordinates C, owner 3 at Γ_6(C)=1+1/(C+1/2), and owner 0 at A=Γ_24(C). These are admissible coordinates of Q_C. In particular Γ_6(C)≤C, and 1<A<21/20 since cos(π/12)=(√6+√2)/4>24/25 and C>3/2.

For the selected physical owner 1, permute the virtual Gram slots (r,a,b,o,c,d) by complementary physical edges. In each of three sheets, the selected local roles are (C,A,C,Γ_6(C),A,C) and (C,A,C,A,A,C), as the literal physical permutations in the replay show. The actual raw cosine is N/√(D1D2), with

    N=ab+cd+r(ac+bd)−(r²−1)o,
    D1=r²+a²+d²+2rad−1, D2=r²+b²+c²+2rbc−1.

For each of the 20 exact rational intervals [3/2+i/20,3/2+(i+1)/20], i=0,…,19, enclose A in [1,21/20], Γ_6 in [1+1/(C_hi+1/2),1+1/(C_lo+1/2)], and C in its interval. This covers the entire permissible C range (1+√2<5/2). Substituting lower bounds in all positive terms of N and upper bounds in its negative term gives N^-; substituting all upper bounds gives D1^+,D2^+. For both role patterns all 40 rational checks satisfy

    N^->0,   4(N^-)²>(11/10)D1^+ D2^+.

The reproducible exact checker supplies these finite rational inequalities. Thus the raw cosine is strictly greater than 1/2, so the ordinary or clipped generalized angle is strictly below π/3. All six occurrences of owner 1 have this bound and their total is strictly below 2π on a point of its upper box face. The required upper-face inequality fails for every admissible C. This exhibits a genuinely multi-orbit minimum-six positive class beyond that box test, using orbit-stabilizer saturation rather than a cap construction.

## Scope

Complete written geometric proof using published generalized realization and rigidity, plus a literal exact topology and rational inequality certificate. The new criterion and example are not a first-ever solution of the general CFMP; the 175-cell published counterexample remains. No new smaller counterexample is asserted. No Lean formalization is asserted in this manuscript. The replay proves finite combinatorics and rational interval inequalities; it is not a kernel proof of the analytic co-volume machinery.

## 追加锚（本行以下为增补区）
