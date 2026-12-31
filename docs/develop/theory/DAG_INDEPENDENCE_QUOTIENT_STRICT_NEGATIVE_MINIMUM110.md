# Exact strict-negative threshold for a quadratic quotient coefficient

## Statement and attribution

Let G be a finite simple graph with independence number 4. Suppose −1 is a simple root of its independence polynomial I(G,x), and the coefficient of x² in I(G,x)/(1+x) is strictly negative. Then |V(G)| ≥ 110, and equality is attainable by a connected graph.

This is an extremal refinement of the problem surrounding Bhardwaj, arXiv:2607.08480v1, Remark 4.4 (https://arxiv.org/html/2607.08480v1#S4). It is not a new counterexample to, or a second first solution of, that original remark. Wenlin Zhang established the nonpositive threshold 97 and the unique 97-vertex extremizer K81 ∨ 4K4 in her sole-author manuscript https://aixiv.online/abs/2612.09484 (Zenodo https://doi.org/10.5281/zenodo.25522284). That extremizer has coefficient zero. The existing repository issue https://github.com/the-omega-institute/trureturing/issues/26718 (Nov 5, 2026) already supplied strictly negative coefficients, including the 113-vertex graph (K3 ⊔ K4 ⊔ K5 ⊔ K5) ∨ K96, with I=(1+x)(1+112x−5x²+300x³), and experimental check commit 89b94d41946d5eb39db340191ed97f9ae038f3d7. The result here closes the stricter minimum-order question by lowering the known construction to 110 and excluding all smaller orders. Targeted searches found no prior exact strict threshold, but this is not an absolute claim of global priority.

## Proof

Let H be the complement of G; denote the counts of vertices, edges, triangles and K4s by n,e,t,m, respectively. Then H is K5-free, m>0 and I(G,x)=1+nx+ex²+tx³+mx⁴. Since I(G,−1)=0, we obtain n=1+e+d where d=m−t. Dividing by 1+x gives Q=1+(n−1)x−dx²+mx³. The strict negativity condition is precisely d≥1. Isolates of H affect n but not e,t,m.

We shall use the Zykov clique bound (A. A. Zykov, 1949, On some properties of linear complexes): among K_{r+1}-free graphs on fixed order the complete balanced r-partite Turán graph maximizes every clique count. In particular, a K5-free graph on at most 16 vertices has at most 256 K4s, and on at most 15 vertices has at most 192 K4s. A K4-free graph on k vertices has at most U(k)=floor(k/3)floor((k+1)/3)floor((k+2)/3) triangles.

### 1. Colored shadows

By Frohmader, *Face vectors of flag complexes*, Theorem 4.2 (https://arxiv.org/pdf/math/0605673), the clique complex of H has the same face numbers as a 4-colorable simplicial complex. The Frankl–Füredi–Kalai colored Kruskal–Katona inequality (Theorem 3.7 and the colored reverse-lex construction in that same source) implies that among m rainbow 4-sets, the initial colored reverse-lex segment minimizes the sizes of the 2- and 3-shadows. Use colors modulo 4 on zero-based nonnegative integer labels. Order equally sized sets by their largest differing element: the set containing it comes later. The first 320 rainbow 4-sets are exactly those on vertices 0 through 16. The companion exact replay enumerates them and their shadows. It yields:

- Every prefix with 2-shadow ≤105 has 3-shadow ≥ its length.
- Every prefix of length ≤288 has 3-shadow ≥ its length.
- The length-289 prefix has 2-shadow 106.
- The length-320 prefix has 2-shadow 108.

Monotonicity of the shadows then gives, for all m (including larger prefixes), d>0 only if e≥106 and m≥289.

Assume towards contradiction n≤109. Since n=1+e+d with d≥1, only e=106,d≤2 or e=107,d=1 are possible.

For a later deletion argument let B(s) be the number of rainbow 4-sets all six of whose pairs lie among the first s rainbow pairs in the same order. The initial colored reverse-lex complex constructed by FFK with the given face counts proves that m≤B(e). For all edge budgets used here, s≤108, the first s pairs lie on labels 0 through 16, so the finite computation is exact. A rainbow 4-set lies in that complex only when all six pairs do. For any nonisolated vertex of degree k, deleting it removes k edges and at most U(k) K4s (its neighborhood is K4-free). Hence m≤B(e−k)+U(k).

Remove isolates, and take the minimum-degree vertex in the remaining nonempty graph. Its order is at least 17 since m≥289>256. Consequently k≤floor(2e/17)≤12. The companion replay computes the exact upper bounds for k=1,...,12:

e=106: [283,274,269,266,264,266,269,274,283,292,288,292].
e=107: [292,283,275,270,268,268,270,275,283,292,304,304].

Only degrees 10 or 12 survive at e=106, and degrees 1,10,11,12 at e=107. Degree 1 at e=107 can be removed: it changes neither t nor m, yields e=106,d=1, and we may again remove isolates. Thus we need treat only k=10,11,12.

### 2. Degrees ten and eleven

If k=10, deletion leaves e'=96 or 97 and m'≥289−36=253. If k=11 (possible only for e=107), deletion leaves e'=96 and m'≥289−48=241.

We first classify these deletion graphs, ignoring isolates. Their order is at least 16 since 241>192. If order at least 17, their minimum degree j is at most 11, and the replay gives the bounds B(e'−j)+U(j):

e'=96: [240,228,220,212,208,208,208,212,220,228,240].
e'=97: [256,240,229,221,214,212,212,214,221,229,240].

For e'=96 every bound is ≤240, so the graph has order exactly 16, attains the Turán edge extremum, and is T(16,4), with four parts of size 4. For e'=97 the graph cannot fit on 16 vertices by Turán. The upper bounds force j=1, so delete a leaf. This preserves m'≥253 and leaves e''=96; the same reasoning gives T(16,4). Therefore the graph at 97 edges consists of T(16,4) and one extra edge incident to at least one external vertex (possibly an isolated K2), plus arbitrary isolates. This extra edge creates no triangles or K4s.

Restore the vertex of degree 10. Its neighbors in the four-partite core can occupy at most three parts because adjacency to a vertex in each of four parts would give a K5. Write the three occupancies as a,b,c∈{0,1,2,3,4}, allowing zeros, with a+b+c≤10. The gain in K4s minus the gain in triangles is the number of triangles minus the number of edges in its neighborhood. Among core neighbors this is abc−ab−ac−bc. Any additional neighborhood edge from the original extra edge can only decrease this gain (there is no triangle involving that edge). Direct integer enumeration shows the only positive core-neighborhood value with sum at most 10 is 3, at the permutations of (3,3,4). In that case all ten neighbors are core vertices, so there are no additional neighborhood edges. The balanced core has m=t=256, as does the core with the one extra edge. Hence positive d after restoration can only be 3, contrary to d≤2.

For degree 11 the deletion graph is exactly the core T(16,4) plus possible isolates. The same formula applies with a+b+c≤11. At e=107 we require d=1. The exact occupancy enumeration gives positive possibilities only 3 and 8, from (3,3,4) and (3,4,4), up to permutation. Thus d=1 is impossible. Allowing neighbors that were isolated in the deletion graph is harmless; they contribute nothing to the neighborhood edges or triangles. (For the actual minimum-degree choice, degree 11 also precludes such newly attached leaves.)

### 3. Degree twelve

The nonisolated core has at least 17 vertices and at most floor(2*107/12)=17, hence exactly 17 with minimum degree 12. Brouwer, *Some lotto numbers from an extension of Turán's theorem* (https://ir.cwi.nl/pub/6791/6791D.pdf), Theorem 2, proves that for n>2r a K_{r+1}-free graph having at least t_r(n)−floor(n/r)+2 edges is r-partite (equivalently, the complement formulation as printed). Here 17>8, t_4(17)=108, and the threshold is 106. Thus H's core is 4-partite.

Every part has size at most 5, by minimum degree 12. All four parts are nonempty because m>0. Sorted partitions of 17 into four such sizes are (4,4,4,5), (3,4,5,5), (2,5,5,5), with maximum edge counts 108,107,105 respectively. The last is excluded. In the first partition delete exactly 2 cross-edges for e=106 or exactly 1 for e=107. In the second delete exactly 1 cross-edge for e=106 or none for e=107. A vertex of a size-5 part already has degree 12 in the complete partite graph, so no deletion may meet it. Every admissible deletion is therefore among the remaining parts and must preserve degree at least 12.

The companion replay lists every such deletion configuration, recomputes e,t,m directly from adjacency, and yields:

- (4,4,4,5), e=106: 792 cases, all (t,m)=(286,280).
- (4,4,4,5), e=107: 48 cases, all (t,m)=(295,300).
- (3,4,5,5), e=106: 12 cases, all (t,m)=(285,275).
- (3,4,5,5), e=107: 1 case, (t,m)=(295,300).

The 853 cases have d either negative or 5, never the required positive d≤2. This exhausts the lower bound.

### 4. Construction

Take T(16,4) with four parts of size 4, add a new vertex adjacent to three vertices of one part, three of a second and all four of a third, and add 93 isolates to H. This graph has order 110 and is K5-free, with a K4 already in the core. Its edge count is 96+10=106, triangle count is 256+(3·3+3·4+3·4)=289, K4 count is 256+3·3·4=292. Thus d=3 and n=1+106+3=110. For its complement G,

I(G,x)=1+110x+106x²+289x³+292x⁴
       =(1+x)(1+109x−3x²+292x³).

The quotient evaluates to −403 at −1, so −1 is simple. The independence number is exactly 4, and G is connected because it has universal vertices arising from the isolates of H. This proves attainability and the exact minimum. No uniqueness at order 110 is asserted.

## Verification status

The argument uses published structural theorems and exact finite integer enumeration; the companion `check.js` script runs under Node.js with no dependencies. Independent execution reproduced the colex bounds, all 853 configurations, and all 131072 subsets of the 17-vertex witness core, and concluded PASS. This is a mathematical proof with exact executable finite subcertificates, not a Lean kernel verification.
