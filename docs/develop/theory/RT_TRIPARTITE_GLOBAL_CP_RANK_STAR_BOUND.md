# RT complete tripartite global aggregate CP rank and weighted large-diagonal clique-star bound

<a id="generic-v1"></a>

Dec 29, 2026. Actual protected source-theories dev supplier RT_GLOBAL_AGGREGATE_GRAPH_CP_GAP.md (#1546), blob e680b1099c2efe510bb67bf0aca8121134ea3f2d. Protected finite row gate D5/S3/Quantum/Recovery/Projection/IncidenceRecoveryCone.lean blob f3fdd5832553773cfcb2c706204994a12571ebd5; #1531 supplies selected finite monomial representation carrier. #1546 already proves unique physical aggregate for arbitrary connected weighted graph and ordinary CP rank exactly the support edge count for connected cyclic triangle-free graphs; it does not give an exact CP rank for graphs with triangles. #1588 and native #47958 are individual-row projector rigidity results, separate. The present new result concerns uniquely forced GLOBAL source aggregates, not an individual recovery-row CP gap. The classical fact that factor supports are cliques and the fractional edge clique-cover lower bound are prior art (e.g. Korda, Laurent, Magron, Steenkamp, *Exploiting ideal-sparsity in the generalized moment problem with application to matrix factorization ranks*, Mathematical Programming 205 (2024), 703–744, DOI 10.1007/s10107-023-01993-x; arXiv:2209.09573). The new argument counts mandatory large single-center factors and non-tiny edges, improving that combinatorial bound for actual large-diagonal aggregates. No literature-wide priority or Lean claim.

## 1. Physical aggregate and exact normalization

Use the actual incidence construction of #1546. Let G be a finite connected undirected graph on n≥2 sources, with positive INTEGER physical edge multiplicities w_e, e=number of support edges, W=max_e w_e≥1, and weighted degrees d_i. Let D>2 max_i d_i be an integer, k=1 and t=1−1/D. For every edge ij put w_ij binary rows of branch multiplicity1, and D−2d_i private singleton rows for every source. Candidate M=J on each binary/singleton row satisfies the actual probability/quartic gate and all source caps are exactly1; the all-ones row factors and unit unnormalized source prices meet tightness and active-route upper bounds. Each binary row has four moments1; singleton has one. Thus total moment nD and total price n give exact weak-dual equality nD=t nD+n. In any maximizing law complementary to this feasible optimum, all row moments equal common source price on their supports because M=J forces proportional x,y and active-route equalities; connectedness forces every price equal, and normalization fixes price 1/(nD). Therefore the uniquely forced global aggregate is

   A/(nD), where A=D I−L_G, A_ii=D−d_i, A_ij=w_ij (edges), 0 (nonedges).

Its ordinary rank is n by strict diagonal dominance (D−d_i>d_i). Multiplication by a positive scalar does not change CP rank. Direct nonnegative factorization of A uses an edge factor with amplitude sqrt(w_e) on both endpoints and one singleton amplitude sqrt(D−2d_i) at each vertex. Hence CP rank≤R0=e+n. All source caps, branching integrality and finite representation realization are those of the proven #1546 supplier; no need for general quantum recovery conjecture. We determine or lower-bound the ordinary CP rank of this actual aggregate, not its row-labelled true atom count.

## 2. A new exact weighted clique-star certificate for large diagonal

Choose auxiliary nonnegative **test** edge weights a_e unrelated to the physical multiplicities, satisfying Σ_{e⊆Q}a_e≤1 for every graph clique Q. Put β_i=max_{clique Q∋i} Σ_{j∈Q\{i}}a_ij, which lies in [0,1]. (The singleton clique is permitted.) Assume the uniform integer threshold

   D−max_i d_i > R0² W², R0=e+n.

Then every maximizing physical law has aggregate CP rank at least

   ceil( Σ_e a_e + Σ_i(1−β_i) ).

Proof: take a minimum nonnegative factorization A=Σ_{l=1}^r x_l x_l^T. Its count r≤R0 by §1. Each support is a graph clique, since a nonedge A_ij=0 is a sum of nonnegative products. Every edge product in any factor is at most the physical A_ij=w_ij≤W. For every vertex i, the diagonal A_ii>R0² W² and r≤R0 imply some factor has x_{li}²>R0 W². For each vertex mark one such factor. They are all distinct, since two such coordinates in a factor would have product>R0 W²≥W. For a factor marked at i, every other supported coordinate j has x_lj≤W/x_li<1/sqrt(R0); therefore each pair jk not involving i has product<1/R0. Call an edge occurrence significant if its product≥1/R0. Every support edge has at least one significant occurrence: otherwise its total r terms, each <1/R0 (including zero), would sum<r/R0≤1≤w_e. Thus the total weight of significant occurrences is at least Σ_e a_e. Each unmarked factor has significant weight≤1 by clique constraint. Each factor marked at i has significant weight≤β_i because all significant edges are incident to i. Summing yields Σ_e a_e≤r−Σ_i(1−β_i), proving the asserted ceiling. The strict threshold ensures all comparisons including r=R0 and physical edge weight1.

This is a linear certificate: one may optimize Σ_e a_e+Σ_i(1−β_i) over a_e≥0, β_i≤1 subject to every clique sum≤1 and β_i≥every clique-star sum. It is finite, not a polynomial-time optimization claim for arbitrary graphs, and any explicitly feasible weights already give rigorous lower bounds. β_i≥0 is automatic from singleton cliques. For uniform a_e=1/binom(ω,2), ω=global maximum clique size≥2 and ω_i=maximum clique size through i, the bound is

   ceil([ e + Σ_i (binom(ω,2)−(ω_i−1)) ] / binom(ω,2)).

Combine with rank≥n. In contrast, ordinary fractional edge clique-cover certificate only counts Σ_e a_e. If all vertices are triangle-free locally and ω=2, this recovers e; if ω≥3 it charges for every large factor. The proof applies directly also with a hypothetical r≤R (instead of R0) and D−max d_i>R² W² to exclude such r, even when R is not an unconditional upper bound. This sharper version is used below.

## 3. Sharp family with triangles

Let q=2m where m is any odd positive integer; G=K_{q,q,q}, three equal parts A,B,C. All physical edge multiplicities1. There are n=3q sources, e=3q² support edges, d_i=2q. Let R=q²+q−1 and take any integer D such that D−2q>R² (for example D=2q+R²+1). This implies D>4q for all q≥2. The exact global RT optimum from §1 is t=1−1/D with full unit caps and uniquely forced normalized aggregate A/(3qD). We prove

   CP-rank(A)=q²+q, rank(A)=3q.

**Lower bound.** Every clique has at most three vertices. Apply hypothetical r≤R form of §2 with W=1, uniform a_e=1/3 and β_i=2/3 (every vertex lies in a triangle), giving r≥q²+q=R+1, contradiction. Equivalently each of 3q distinct marked factors loses at least one significant edge of its possible three; the 3q² ordinary support edges require ≥3q² significant occurrences, so 3r−3q≥3q². Thus rank gap is not merely clique-cover q²; an additional q is compulsory at large diagonal.

**Upper bound, explicit group Latin decomposition.** Label vertices in each part by (a,i) with group a∈Z/m and bit i∈{0,1}. For every pair a,b∈Z/m choose the group block A_a,B_b,C_{a+b}. Each pair of vertices in distinct parts belongs to exactly one group block because any two of a,b,a+b determine the third. There are m² blocks. Mark as special the m blocks with a=b; their third coordinates are 2a, a permutation because m odd. Thus each vertex belongs to exactly one special block and m−1 ordinary blocks.

In each ordinary block use four triangle factors of amplitude1 on inner-bit triples (i,j,i XOR j), for i,j∈{0,1}. These cover each of the 12 cross-block edges exactly once and give diagonal2 at each of its six vertices.

For a special block suppress group indices, write A_i,B_i,C_i. Use six factors, two of each center type:

   (A_i, B_i, C_(1−i)),
   (B_i, C_i, A_(1−i)),
   (C_i, A_i, B_(1−i)), for i=0,1.

In each ordered triple the first (center) gets amplitude sqrt(z)>0, the following same-bit vertex gets 1/sqrt(z), and the third differing-bit vertex gets sqrt(z)/(z+1). Every same-bit edge appears exactly once as center–same and receives product1. Every differing-bit edge appears once as center–different (product z/(z+1)) and once as the opposite small–small edge (product 1/(z+1)), giving total1; this follows directly from the listed cyclic triples (or enumerate the six literal triples). Each vertex occurs once as center, once as same-bit small, and once as diff-bit small. Hence special-block diagonal is z+1/z+z/(z+1)^2.

The ordinary contributions total 2(m−1)=q−2 per vertex. Desired A diagonal D−2q therefore requires

   z+1/z+z/(z+1)^2=T:=D−3q+2.

Here T>9/4 since D−2q>R². Set s=z+1/z: then z/(z+1)^2=1/(s+2), and s+1/(s+2)=T has unique solution s>2, because the left side is strictly increasing on [2,∞) (derivative 1−1/(s+2)^2>0), equals 9/4 at2 and tends to infinity. Explicitly

   s=(T−2+sqrt(T²+4T))/2,
   z=(s+sqrt(s²−4))/2>1.

This gives exact nested radicals, not approximate fitting. Every vertex's diagonal is exactly q−2+T=D−2q, every physical edge equals1 as proved and every nonedge zero. Total factor count 4(m²−m)+6m=4m²+2m=q²+q. Consequently the lower bound is attained. Full-rank positive definite A, connected support and exact full-unit incidence follow §1. For q=2, ordinary rank and CP rank both6; for q≥6 (m≥3 odd), CP rank gap q²−2q, a new explicitly computed family with triangles, contrasting #1546 bipartite q² family.

## Scope

The weighted bound applies to actual forced global graph Gram under sufficiently large diagonal, and exact sharpness proven for the stated tripartite family with q=2 mod4. It does not settle arbitrary multipartite support, smaller diagonal, individual-row CP-rank gap, all-optima true row contact factorization, kernel projector negative class or unrestricted RT. Physical construction #1546 and standard fractional clique-cover machinery credited; new finite argument and exact gadget are separate. No claim that graph support alone fixes CP rank.

## Exact replay
BigInt replay `experiments/rt-tripartite-star-bound/verify.js` in trureturing-experiments passed. 31 tripartite full-unit families (m odd 1..61), 38,750 ordinary blocks, 961 special blocks, 160,766 upper factors, 476,532 exact pair coefficient cells, 5,766 exact symbolic diagonals, 31 quartic rational isolating intervals and actual cap/normalization checks. Independent literal rational K222 gadget evaluation (z=k², k=2..31) checks 1,080 full Gram cells against exact products, not only symbolic counts. General invariant replay tests 240 arbitrary connected weighted networks, 3,992 literal cliques, 480 uniform/nonuniform clique-star certificates, 3,834 weighted slot controls and total 8,406 unit-cap controls. 15 certificate bounds exceed ordinary rank. Proof supplies the universal lower bound; finite tests verify constructions and certificate arithmetic only. Book/library check: omegart main README blob f52c593fe174426fbc744388b3524fe04e062a83 describes publication status and currently uses example-monograph, not a competing CP-rank theorem. Source protected dev query 'tripartite aggregate cp rank' found no equivalent theorem. No independent global priority claim.
