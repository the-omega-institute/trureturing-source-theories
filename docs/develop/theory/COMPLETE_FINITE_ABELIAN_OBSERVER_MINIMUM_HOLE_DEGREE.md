# Complete minimum true-hole degree classification for all finite abelian group observers

## Statement

For the actual four-slot group observer of a finite abelian A, the product labels coincide: m(x,y)=(δ_x,δ_y,δ_{x+y},δ_{x+y}). A true hole is in the actual generated signed lattice and real nonnegative image, but not in the nonnegative integer image. Let h(A) be its minimum positive common mass, or ∞ if normal.

We prove the exact universal classification:
* h(A)=∞ for the trivial group, C₂,C₃,C₂²,C₄,C₅,C₇.
* h(A)=4 for every other even-order finite abelian group.
* h(A)=6 for every other odd-order finite abelian group.

The normal list is prior Dinu–Vodička [arXiv:2309.05301v1, Thm.5.1](https://arxiv.org/html/2309.05301v1) via the actual abelian tripod identification, and was incorporated into [all-group normality source #1534](https://github.com/the-omega-institute/trureturing-source-theories/pull/1534). The previous [universal six theorem #1541](https://github.com/the-omega-institute/trureturing-source-theories/pull/1541) gave upper bound six and the exact even-order minimum via [minimum-through-three #1537](https://github.com/the-omega-institute/trureturing-source-theories/pull/1537); its degree-six sharpness [#1542](https://github.com/the-omega-institute/trureturing-source-theories/pull/1542) was only for C9 and C3² via bounded-group exhaustive search. The new theorem here is the uniform exclusion of degree four and five (indeed all ≤5) **in every finite odd-order abelian group**, by a group-size-independent, exact structural enumeration with complete proof of completeness. It upgrades the previous sharpness examples to the entire odd abelian class. The proof uses the signed generated-lattice moment of Dinu–Vodička Thm.2.1, compatible with actual protected [trureturing #47903](https://github.com/the-omega-institute/trureturing/pull/47903), and the finite equality-menu presentations introduced in [source #1549](https://github.com/the-omega-institute/trureturing-source-theories/pull/1549). It is a computer-assisted universal finite-template proof, not checking a bounded list of groups or claiming native Lean formalization or historical world priority.

## 1. Two-support marginal saturation (self-contained)

The abelian observer is the three-slot tripod up to product duplication and sign change on the product slot; its triples are x+y−z=0. Thus each of the three marginals can be placed as the first input by permuting the three slots in x+y+(-z)=0 and then restoring the sign convention. This operation preserves real completion, signed lattice and positive integer completion exactly.

If one marginal is concentrated at a single label, the joint table is determined by the other input marginal, so any feasible integer marginals have an integer-positive completion. Suppose the first input is supported on two labels x,x+h, h≠0, with prescribed integer second-row mass R. Translate x to0 and shift the output accordingly; let b(y) be the second input's prescribed integer distribution and f(y) the real mass contributed by the h-row, 0≤f(y)≤b(y), ∑f=R. The product output is c(y)=b(y)+f(y−h)−f(y). Since c and b are integer-valued, f(y−h)−f(y) is an integer. The fractional part of f is constant along each orbit O of translation by h. Every orbit has N=ord(h) elements. Write f=f₀+r_O with f₀(y)=floor(f(y)), 0≤r_O<1. Because the differences within an orbit do not change on removing its fractional constant, the table with f₀ has the same b,c marginals, and integer capacity bounds. Its h-row mass is R₀=∑f₀. The true signed group moment for the desired target gives Rh=∑ y c(y)−∑ y b(y); the integer f₀ reference gives the same right side R₀h. Hence (R−R₀)h=0, so R−R₀ is an integer multiple of N. But R−R₀=N∑_O r_O. Therefore j=(R−R₀)/N is an integer with 0≤j≤the number of positive fractional orbits. (Strictly less if that number is nonzero.) In every positive fractional orbit, f₀(y)+1≤b(y) because b(y) is integral and f(y)>f₀(y). Round exactly j such orbits upward by one and all others downward. This preserves output differences, capacity and row mass and gives a nonnegative integer table.

Thus no true hole in any finite abelian group can have a marginal with at most two distinct support labels, at any degree. In particular all masses ≤2 are excluded; this is the abelian specialization of the prior weighted-row saturation theorem, here derived directly.

## 2. Minimal fractional support reduction

For contradiction fix a finite **odd-order** abelian A and a true hole of minimum degree k≤5. Section 1 implies k≥3, with each of the three support sizes r,c,s≥3. Restrict to their distinct support labels. The set of nonnegative real tables with these marginals is a nonempty bounded polytope, whose columns are the three-slot unit incidence triples for those literal edges x_i+y_j=z_l. Choose a real feasible vertex. The positive support columns are linearly independent: otherwise a nonzero linear dependence yields sufficiently small positive/negative perturbations of its strictly positive weights, preserving every margin and contradicting extremality.

Every positive weight is strictly less than1. If a cell had weight≥1, subtract exactly one copy of its genuine observation column. The residual target has degree k−1, real nonnegative feasibility, and signed membership because a genuine integer column lies in the generated lattice. If the residual were positively integer feasible, adding this removed column would complete the original; otherwise it is a smaller true hole, contradiction. Thus all weights in (0,1).

For each support label of prescribed mass a_i∈Z_{>0}, its positive degree is at least a_i+1. If the positive support has m edges then m≥k+max(r,c,s). Its m columns are independent and the incidence matrix (r+c+s rows) has at least two independent linear row relations, since the sum in each of the three coordinate slots is the same all-ones row across columns. So m≤r+c+s−2. Cancellation in the group makes the support Latin: no two distinct edges can agree in two coordinates.

We can now enumerate finite structural templates independent of A. By tripartite slot symmetry and ordering each slot's labels by descending mass, the only possible weight types:
* k=3: (1,1,1).
* k=4: (2,1,1), (1,1,1,1).
* k=5: (3,1,1), (2,2,1), (2,1,1,1), (1,1,1,1,1).

It suffices to take unordered triples with repetition of these types, as used by the exact checker; labels of equal mass can be permuted within each slot. We enumerate positive support **subsets** E, not entire actual equality menus. It is essential that all later forced relations are tested as possible additional actual cells; we never assume the positive support is the only legal support.

## 3. Odd-order universal relation obstruction for a structural template

For a positive support E and the prescribed weight vectors α,β,γ, anchor x_0=y_0=0 by translating inputs independently, and translate product labels by the sum. Let Γ be the finitely generated abelian group on the remaining x_i,y_j and all z_l, with relations x_i+y_j−z_l=0 on E, and the actual signed group moment ∑α_i x_i+∑β_j y_j−∑γ_l z_l=0. This last relation is necessary precisely because the target belongs to the genuine generated lattice, not merely because coordinates are integral. Every actual label assignment of a true hole in an odd finite abelian A gives a homomorphism Γ→A.

Let L≤Z^{r+c+s−2} be the integer relation lattice. For a formal difference v, write “odd-zero” if 2^j v∈L for some j≥0, equivalently v lies in the saturation of L at the prime 2 (or its class in Γ belongs to the 2-primary torsion subgroup). Every group homomorphism Γ→A for odd finite A kills such v: multiplication by2 is invertible on A. There are two sound ways to exclude a structural template:
1. If x_i−x_j, y_i−y_j or z_i−z_j is odd-zero for different labels within its slot, every odd-group realization identifies two presumed distinct labels, impossible.
2. Otherwise compute the entire **forced equality menu** F={(i,j,l): x_i+y_j−z_l is odd-zero}. Every actual group realization contains these cells, whether or not they occurred in the original fractional support. If F admits any nonnegative integer table with the prescribed marginals, the actual target necessarily has that positive lift, impossible.

These two tests are necessary obstructions only; we need never claim that a support surviving them would be realizable. The completed enumeration has no survivor. In the first test, odd-zero is exact integral 2-saturation, not rational span and not reduction modulo two. Additional odd torsion relations are preserved; the obstruction is valid uniformly for every finite odd A.

## 4. Exhaustive algorithm and proof of arithmetic correctness

The standalone C++17 exact replay has the following steps, with fixed minimal-degree scope k∈{3,4,5}.

**(a) Weighted bipartite support orbit enumeration.** For each triple of marginal types in §2, choose a subset of the r×c grid, the projection of E to the first two labels. This projection is injective by the Latin property. Recursively enumerate row bitmasks, requiring each row degree≥α_i+1, each column eventually≥β_j+1, and m between the proved lower and upper bounds. During recursion one may reject a column that cannot exceed its β weight even if every remaining row had a cell in that column; this is necessary because each row contributes at most one. Every accepted bipartite graph's orbit under all row and column permutations preserving weights is marked in a bitset. Process only the first encountered representative, because equal-weight slot permutations preserve all subsequent constraints and obstructions. This is complete, not a random orbit sample.

**(b) Colorings by third-slot labels.** For each representative, assign a color j to each projected cell; forbid repeated colors within a row or column, impose color degree≥γ_j+1. Among colors of equal weight, impose first-occurrence ordering (a previously unused color can be used only after all earlier equal-weight colors have been used), which selects a representative of every color-permutation class. To prune partial colorings, if the sum of positive remaining degree deficits exceeds the number of uncolored cells, reject. This criterion cannot exclude a valid completion. Weighted row/column graph stabilizers may leave duplicate colorings; no distinct structural possibility is omitted. The result is a superset of all positive support vertex templates, with no reliance on group size.

**(c) Exact fractional independent-support vertex test.** Construct the complete incidence matrix, augment it with prescribed margins, and apply integer Bareiss fraction-free elimination with row pivoting. A missing nonzero pivot means the support columns are dependent; a nonzero residual augmented row means the system is inconsistent. The algorithm asserts all divisions exact. When independent and consistent, the selected square pivot matrix is nonsingular and its determinant in absolute value is the final Bareiss pivot D>0. Solve the unique weights with that common denominator, by integral triangular back substitution. Cramer's rule ensures each numerator integral; exact division is asserted. Require 0<numerator<D for every cell and replay every original margin equality. This is exactly the necessary independent positive solution test, including overdetermined and degenerate-rank cases. All supports that could be the minimal extreme vertex of §2 pass it.

**(d) Exact relation lattice.** For every positive independent template, make the integer relation rows of §3. Compute a row-echelon basis of their *integer row lattice* via Euclidean elimination. Each subtraction of an integer multiple of one row from another, each row swap, and each row sign change is unimodular; discarding only trailing zero rows preserves L. At each pivot, remaining rows have zero entries in earlier columns, so operations on the later suffix are the same full row operations. For membership up to powers of two, take v as residual. At a pivot column j, with positive pivot d and residual coordinate a, its uniquely necessary rational coefficient is a/d. Let g=gcd(a,d), numerator=a/g, denominator=d/g. If denominator has any odd prime factor, no multiplication by a power of two can make that coefficient integral, and later rows have zero in this pivot. Otherwise multiply whole residual by the denominator (power of two) and subtract numerator times the pivot row; the odd-zero question is preserved and this pivot is eliminated. Continue and check the residual is identically zero. This exactly tests membership in L with dyadic rational coefficients, i.e. ∃2^j v∈L. It does not incorrectly kill arbitrary odd torsion. This procedure replaces expensive generic Smith transformations while retaining integral correctness; an independent Python exact Smith implementation was used to cross-check the degree-four result.

**(e) Collision and forced matching.** Test all within-slot formal differences for odd-zero. A positive template with none is retained temporarily, compute its full forced menu F and enumerate every distinct permutation of the expanded second-input tokens against the expanded first-input tokens. Accept a completion only if every paired cell is in F and the output token multiset matches γ exactly. This is all nonnegative integer tables with the specified first and second margins (including repeated label copies). If a forced matching exists, finish that template as excluded. No candidate without collision or forced matching survives.

Exact integer guard: all checked intermediate Bareiss/echelon/dyadic-residual integers stay within ±10^8, actual largest absolute checkpoint 1066 in the degree-five sweep. Every arithmetic product is bounded by the product of such guards, and small sums of at most 13 terms in back substitution are far below signed 64-bit limits. The compiler is invoked with -ftrapv to trap any signed overflow. The replay has no floating decisions, random choices or heuristic numerical filters.

## 5. Exact exhaustive receipts

The output columns are: canonical bipartite graphs, colorings, positive independent fractional vertex supports, templates excluded by odd-zero internal collision, templates excluded by forced positive matching, survivors. The following totals are the author's and independent reviewer's complete fresh exact replay (both exit code zero, reviewer independently compiled the sealed C++ with -O3 -ftrapv):

| degree | graphs | colorings | fractional | collision | forced matching | surviving |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 8 | 5 | 5 | 0 | 0 |
| 4 | 22 | 1,935 | 292 | 292 | 0 | 0 |
| 5 | 312 | 2,097,008 | 75,879 | 75,786 | 93 | 0 |

Degree four by type indices (0=(2,1,1),1=(1,1,1,1)): 000:(1,4,2,2,0,0); 001:(1,8,4,4,0,0); 011:(5,132,44,44,0,0); 111:(15,1791,242,242,0,0). Independent exact Smith/Fraction author cross-check agrees. Degree five, type indices 0=(3,1,1),1=(2,2,1),2=(2,1,1,1),3=(1,1,1,1,1), nonzero graph cases:
 022:(1,30,8,8,0,0);
 023:(2,108,22,22,0,0);
 033:(7,1416,290,290,0,0);
 122:(2,76,22,22,0,0);
 123:(3,166,41,41,0,0);
 133:(9,2000,436,434,2,0);
 222:(18,4693,818,818,0,0);
 223:(48,19811,2178,2172,6,0);
 233:(82,187087,11667,11655,12,0);
 333:(140,1881621,60397,60324,73,0).
All other type combinations contain zero allowed bipartite support graphs. The 93 forced-positive templates are not thrown away solely because they have no collision; their integer matching using proved universally forced cells is explicitly checked.

Every possible structural support of a hypothetical minimal hole is covered by §§1–4, and all are excluded by §5. Thus no finite odd-order abelian group has a true hole of degree≤5. Combine this with the prior universal degree-six bound (or the explicit transferable six witnesses in #1549) to get exact h=6 for every nonnormal odd abelian group. Combining the prior even minimum and normal list gives the full theorem at top. This completes the odd abelian minimum question without needing any further enumeration of cyclic groups of increasing order.

## 6. Scope

The argument is uniform over all finite odd-order *abelian* groups because the support relation group is abelian, and odd-order kills its 2-primary torsion. It does not apply unchanged to nonabelian odd groups, where forward and reverse products can differ and abelian relation presentations are not equivalent to full compatibility. The earlier all-group sharp bound six remains, but exact minima in {4,5,6} for other odd nonabelian groups are not classified here. No claim that every true hole of an odd abelian group is degree six: we classify only the minimum, not all semigroup holes. Reproducibility: compile the accompanying C++17 checker with -O3 -ftrapv and run once for each 3,4,5. Exhaustion is a complete finite template certificate, not a sampled claim or world-priority assertion.
