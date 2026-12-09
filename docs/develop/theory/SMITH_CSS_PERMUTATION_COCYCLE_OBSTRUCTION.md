# A one-triangle obstruction to permutation cocycle stability on a Smith–CSS realization

## Abstract

For the scalar Smith realization of the cap-55 shared-edge mask at prime $3$, we construct a connected ten-sheet permutation cochain with curvature supported on one triangle. Its distance from every flat permutation cochain, allowing arbitrary target sheet counts and vertex frames, stays bounded below as the Smith exponent increases. The construction retains the integral mask classes, correctability of the original CSS erasure and the prescribed surjective flat $A_5$ connection as its first permutation factor. The obstruction is quantitative on the actual simplicial realization, using disjoint copies of the Smith generators and their odd-order constraints. It establishes a deterministic failure of uniform permutation cocycle stability.

## 1. Statement and conventions

Let $X$ be a finite connected pure two-dimensional simplicial complex with $F=|X(2)|>0$ unoriented triangles. Here $X(i)$ denotes the set of unoriented $i$-simplices. Use the descending probability measures

$$
\mu_2(t)=\frac1F,\qquad
w_e=\mu_1(e)=\frac{\deg_X(e)}{3F},\qquad
\mu_0(v)=\frac{|\{t\in X(2):v\in t\}|}{3F}.
$$

Here $\deg_X(e)$ counts triangles containing $e$. Indeed $\sum_e\deg_X(e)=3F$, and $\mu_0(v)=\frac12\sum_{e\ni v}w_e$ since a triangle containing $v$ contributes two incident edges. Each measure has total mass one. On oriented simplices divide the displayed masses by the number of orientations (two for an edge and six for an ordered triangle). All defect and distance averages below are unchanged by that convention.

A permutation cochain of size $m\ge2$ assigns a map $\alpha_e\in\mathrm{Sym}(m)$ from the fibre at the tail of an oriented edge to that at its head, with $\alpha_{\bar e}=\alpha_e^{-1}$. The transport along a walk is the composition of its successive maps, acting on the left. Write $\alpha(\partial t)$ for the cyclic transport at a chosen vertex of a triangle, and define

$$
\delta_X(\alpha)=\frac1F\sum_{t\in X(2)}\frac{|\{a\in[m]:\alpha(\partial t)(a)\ne a\}|}{m}.
$$

The summand is independent of the starting vertex and direction by conjugation and inversion. A cochain is flat when every triangle transport is the identity. For a cochain $\beta$ of size $N\ge2$, put

$$
 A_e(\alpha,\beta)=|\{a\in[\min(m,N)]:\alpha_e(a)=\beta_e(a)\}|,\qquad
 d_w(\alpha,\beta)=\sum_{e\in X(1)}w_e\left(1-\frac{A_e(\alpha,\beta)}{\max(m,N)}\right).
$$

Common input-output pairs are exchanged under taking inverses, so $A_e$ is independent of the selected edge orientation. With the flexible Hamming convention of [1, 2], write

$$
 D_X(\alpha)=\inf_{N\ge2,\ \beta\text{ flat in }\mathrm{Sym}(N)}d_w(\alpha,\beta),\qquad
 h_1(X,\mathrm{Sym})=\inf_{m\ge2,\ \delta_X(\alpha)>0}\frac{\delta_X(\alpha)}{D_X(\alpha)}.
$$

The graph cover of $\alpha$ has vertices $(v,a)$ with $a\in[m]$, and over each edge $v\to w$ it joins $(v,a)$ to $(w,\alpha_e(a))$. We call the cochain connected when this graph is connected. A vertex gauge consists of arbitrary permutations in the fibres, acting on the transport $v\to w$ by $\alpha_e\mapsto g_w^{-1}\alpha_e g_v$.

**Theorem 1 (Deterministic Smith–CSS obstruction).** For each integer $k\ge2$, take the scalar mixed-relator realization of [3, Theorem 5] and [4, Section 9] with prime $3$, the bare cap-55 mask $G$, the two prescribed connector words at heights $6$ and $7$, and one remaining word at each successive height, ending with the terminal word at $L=k+23$. Denote this complex by $X_k$ and its triangle count by $F_k$. There is a connected ten-sheet cochain $\alpha_k$ on $X_k$ such that

$$
\delta_{X_k}(\alpha_k)=\frac1{F_k},\qquad
D_{X_k}(\alpha_k)\ge\frac{(k+2)L}{3F_k},\qquad
h_1(X_k,\mathrm{Sym})\le\frac3{(k+2)L}.
\tag{1}
$$

The cochain is flat on every triangle except one private triangle of the terminal disc, where its holonomy is a fixed-point-free involution. Its first factor on $\{1,2,3,4,5\}\times\mathbb Z/2$ is the prescribed flat $A_5$ connection. The full complex satisfies

$$
H_1(X_k;\mathbb Z)=\mathbb Z/(3^k)\,[u],\qquad
[z]=3^{k-1}H(z)[u]\quad(z\in Z_1(G;\mathbb Z)),
\tag{2}
$$

where $H$ is the scalar gain of the mask. Its edge CSS code encodes one qutrit and corrects erasure of the 94 mask edges. The scalar 55-query cap of [3, Theorem 7.1] applies to this mask. With the actual triangles counted without multiplicities,

$$
2(98+4k)L\le F_k\le20k^2+548k+12107\le140(k+2)L.
\tag{3}
$$

In particular $\delta_{X_k}(\alpha_k)\to0$ and $D_{X_k}(\alpha_k)\ge1/420$. Every linear repair constant on $X_k$ is at least $(k+2)(k+23)/3$. More generally the family admits no common rate function tending to zero at zero.

## 2. The actual simplicial complex and its puncture

Fix $k$ and write $X=X_k$, $F=F_k$. The bare source theta graph has vertices $a,b,c,d$ and rows $ab,ac,cb,ad,db$, oriented from $a$ to $b$ along each of its three paths. Each source vertex has two physical copies, joined by a vertical directed from minus to plus. For each row $e$ introduce four paths $U_e,P_e,L_e,Q_e$ of lengths $4,5,4,5$, with internally private vertices. The first two are in the upper layer and the last two in the lower layer, each oriented along its row. The physical verticals and the horizontal segments are all at cylinder height zero. Their union is $G$. The gain is one on the first segment of each $U_e$ and $Q_e$, and zero on every other edge. For a signed integral cycle $z$, $H(z)$ is the sum of its coefficients on these gain-one segments. The connected mask has

$$
 |G(0)|=8+5(3+4+3+4)=78,\qquad |G(1)|=4+5(4+5+4+5)=94,
$$

and cycle rank $94-78+1=17$.

Root the mask at $r=a^+$. Let $s$ traverse $U_{ab}P_{ab}^{-1}$ and let $v$ descend at $a$, traverse $Q_{ac}L_{ac}^{-1}$, then ascend at $a$. Their lengths are $9$ and $11$, and both have gain one. Remove the marked segment from each of their connector cycles. The remaining upper and lower connector paths together with the vertical at $a$ form a forest of gain-zero edges. The gain-zero subgraph of the mask is connected, using the $P,L$ paths and verticals and the remaining tails of the $U,Q$ paths. Extend the forest to a spanning tree of this subgraph. The two removed edges have based fundamental loops exactly $s,v$. Let $\gamma_j$ denote the other 15 fundamental loops, oriented along their chords, and $a_j=H(\gamma_j)\in\{0,1\}$. They and $s,v$ form the integral cycle basis after passing to chains, and the corresponding based paths form a free basis of $\pi_1(G,r)$.

Extend $G$ to a graph $\Gamma$ by a path of $k+1$ new private anchors issuing from $r$. At its anchor $i$, for $0\le i\le k$, place an unfilled three-edge circle with two further private vertices. Its based loop through the anchor path is $x_i$, with $x_0=u$. Extend the tree along the anchor path and two edges of each circle. The count of new edges is $4(k+1)$, and the length of a full based excursion along $x_i$ is $2i+5$.

Use the graph cylinder $\Gamma\times[0,L]$ with integer levels, triangulating every graph-edge square over a unit interval by one diagonal. The prime $3$ has binary expansion $11$, so the digit multiplication rule of [3] gives one word $x_{i-1}^3x_i^{-1}$ at each stage $1\le i\le k$. The mask and terminal words are

$$
 (sv)^2s^{-3}x_{k-1}^{-1},\qquad s^3v^{-5}x_{k-1}^{2},\qquad
 \gamma_jx_{k-1}^{-a_j}\ (1\le j\le15),\qquad x_k.
\tag{4}
$$

The first two are assigned heights $6,7$. There are $17+k+1=k+18$ words altogether, with the other 15 mask words and the $k$ digit words at distinct consecutive levels starting at $8$, and the terminal word last at level $L=k+23$. Products in (4) specify based excursions, using the same physical directions as the connector paths. We retain the full excursions, including the stems, so the realization requires no free reduction of its rim words. Reversing the convention for concatenating paths reverses the multiplication order of the transports, and all relation checks below hold in either convention.

Here are the disc attachments on the genuine simplicial complex. For a word of length $\ell$, use an abstract polygon with rim flags $v_0,\ldots,v_{\ell-1}$ and private vertices $z_0,\ldots,z_{\ell-1}$ on an inner polygon. Join the two with strip triangles

$$
\{v_j,v_{j+1},z_{j+1}\},\qquad \{v_j,z_{j+1},z_j\}\qquad(j\bmod\ell).
$$

Triangulate the inner polygon by alternating ears from the two ends of its cyclic order. This forms a triangulated abstract disc whose boundary maps along the specified rim walk at the assigned level. All words have $\ell\ge3$ and consecutive rim vertices, including the cyclic pair, are distinct. Repetitions of nonconsecutive rim vertices and edges are allowed. Each private strip vertex has exactly two outer neighbours, coming from consecutive rim flags, so these neighbours remain distinct after attaching. Private vertices have distinct names for all flags and discs. The strip triangles with one private vertex are distinct by that vertex, and the strip triangles with two private vertices are distinct by the corresponding consecutive pair. The ear triangles involve only private vertices. Thus the rim identifications introduce no collapsed or duplicated non-rim simplices. The simplicial complex realizes precisely the topological attachment of the abstract discs along their boundaries. Each cylinder edge lies in a square triangulation because $\Gamma$ has no isolated vertices. Each new private edge lies in a word-disc triangle. Hence $X$ is pure and connected.

The cylinder retracts to $\Gamma$. By van Kampen, its based free generators $s,v,\gamma_j,x_i$ give a presentation for $\pi_1(X,r)$ with relations the digit words and (4). In particular the nonabelian relations imply

$$
x_i=u^{3^i}\quad(0\le i\le k),\qquad u^{3^k}=1.
\tag{5}
$$

Choose any ear triangle $f$ in the terminal word disc, and put $Y=X\setminus\mathring f$, retaining the entire one-skeleton. The triangle lies wholly in the interior of the original abstract disc, since even the boundary of the inner polygon is strictly inside its outer rim. Removing its open triangle leaves a closed annulus. The annulus deformation retracts to its outer rim, fixing the rim pointwise. This deformation descends through the outer rim identifications and extends by the identity to the rest of the complex. Consequently $\pi_1(Y,r)$ has precisely the same presentation with the final relation $x_k=1$ omitted. The boundary of $f$, transported to the root along a path, represents a conjugate of $x_k$ or $x_k^{-1}$. All three edges of $f$ were interior edges of the abstract disc and belong to another triangle of that disc. Hence $Y$ still has covered edges. Identity (5) without its final equality holds in $\pi_1(Y,r)$.

## 3. Puncture quotient and connected ten-sheet cochain

Use the additive notation $C_2=\mathbb Z/2$. With right-to-left permutation composition let

$$
 S=(135),\qquad T=S^{-1}(12)(34)=(1\ 2\ 5\ 3\ 4).
$$

Their orders are $3,5$, and $ST=(12)(34)$ has order $2$. The reverse product $TS$ also has order $2$. Define the based generator images in $A_5\times C_2$ by

$$
 x_i\longmapsto(1,1)\ (0\le i\le k),\qquad
 s\longmapsto(S,1),\qquad v\longmapsto(T,1),\qquad
 \gamma_j\longmapsto(1,a_j\bmod2).
\tag{6}
$$

The digit words map to identity since $3\cdot1-1=0$ in $C_2$. The individual mask words have trivial first factor and second coordinate $a_j-a_j=0$. For the mixed words, the second coordinates are $-1+2-1=0$ and $3-5+2=0$. The first factors vanish by the orders of $S,T,ST$ (or $TS$ for traversal-order composition). Thus (6) defines a homomorphism $\pi_1(Y,r)\to A_5\times C_2$, taking the convention for path multiplication to agree with transport composition. Its image is all of the product. The image of $x_0$ generates the second factor alone. Multiplying this element against the images of $s$ and $v$ gives $(S,0),(T,0)$. The subgroup of $A_5$ generated by $S,T$ has order divisible by $2,3,5$ and therefore order $30$ or $60$. The order-$30$ case would give an index-two quotient of $A_5$. Every three-cycle maps trivially to a group of order two, and three-cycles generate $A_5$, so this quotient is impossible. The punctured boundary maps to $(1,1)$ because this is the image of $x_k$ and is invariant under conjugation and inversion.

Act on the ten labels $\Omega=\{1,2,3,4,5\}\times C_2$ by $(g,b)(i,c)=(g(i),c+b)$. This action is faithful and transitive, and $(1,1)$ acts by five disjoint transpositions. The first factor of (6) kills the terminal word too. It descends to a representation of $\pi_1(X,r)$ and is the flat connection of [4] with prescribed bottom labels $S,T$ on the two oriented chords and identity on the other bottom edges. To make the agreement exact on all edges, take the prescribed flat $A_5$ transports on $X$ (pull back the bottom transports on the cylinder and extend over each disc by rim prefix frames). Independently realize the second coordinate of (6) on $Y$ as follows. Extend the bottom tree to a full spanning tree of its one-skeleton, and label each oriented edge by the $C_2$ image of the based loop using the tree path to its tail, the edge, and the reverse tree path from its head. This produces inverse-compatible edge labels with zero sum on every triangle of $Y$. The two factors together give the product cochain $\alpha_k$ on the one-skeleton of $X$ with rooted monodromy (6). Thus the first projection in these labels is the prescribed flat connection on the full complex. In arbitrary frames the associated first-factor representation is defined up to gauge.

Every triangle of $Y$ has identity holonomy. Triangle $f$ has the fixed-point-free involution described above. Rooted paths in the base connect the fibres, and loops act transitively on the ten labels by surjectivity of (6). Hence the graph cover of $\alpha_k$ is connected. Averaging over the full $X$, including $f$, gives exactly $\delta_X(\alpha_k)=1/F$. The regular action on 120 sheets gives the same defect and the same estimates below, since $(1,1)$ is again a fixed-point-free involution.

## 4. Flexible Hamming comparisons and closed-walk constraints

We use an elementary inequality valid for any source cochain $\alpha$ of size $m\ge2$ on a finite connected complex with descending edge weights. Let $\beta$ be any flat target of size $N\ge2$. If $N<m$, extend every target transport by fixed points to size $m$. The extension is flat and retains every old common agreement with the denominator still equal to $m$. Its distance is at most the old distance. It therefore suffices to obtain a lower bound for all $N\ge m$.

For such a target define

$$
b_e=\frac{|\{a\in[m]:\alpha_e(a)\ne\beta_e(a)\}|}{m},\qquad B=\sum_e w_e b_e.
$$

The inverse edge orientations have the same $b_e$ because common agreements are counted as pairs. Since $0\le B\le1$, the precise unequal-size normalization gives

$$
d_w(\alpha,\beta)=1-\frac mN+\frac mN B\ge B.
\tag{7}
$$

Let $P$ be a walk. The source prefix before each step is a bijection from its initial $m$ labels to the $m$ labels at the current vertex. Exactly a fraction $b_e$ of initial labels encounter a source-target disagreement at that step along the source path. If none of these events occurs along a starting label's source path, induction on the steps shows that the entire comparison path has the same outputs. This applies even when the target may send some labels outside $[m]$, because equality at every previous step keeps the path in $[m]$. Taking the union bound over step occurrences yields

$$
\sum_{e\text{ occurring in }P}b_e\ \ge\
\frac{|\{a\in[m]:\alpha(P)(a)\ne\beta(P)(a)\}|}{m}.
\tag{8}
$$

For a closed walk $P$, suppose $\alpha(P)$ is a fixed-point-free involution and $\beta(P)$ has odd order. Each pair $\{a,\alpha(P)(a)\}$ costs at least one disagreement. Two agreements on that pair would give a two-cycle in $\beta(P)$, incompatible with its odd order. Hence the right side of (8) is at least $1/2$. If $\beta(P)$ is identity it is exactly $1$.

These estimates allow independently chosen target frames. In particular, for any source vertex gauges in $\mathrm{Sym}(m)$ and $N\ge m$, apply the same gauges extended by fixed points to the target. This permutes the initial $m$ labels and applies the same bijection to both outputs, preserving each agreement count. It also preserves flatness and gives a bijection on targets of size $N$. Applying the inverse gauges and the fixed-point extension argument for smaller targets proves invariance of $D_X$ under arbitrary source gauges. Alternatively (8) and the order tests hold after any independent reindexing of either cochain, by conjugacy of closed-walk holonomy. Thus the bound concerns the infimum over every flat target and every choice of frames, with no prescribed target monodromy sector.

## 5. Edge-disjoint Smith circles and the lower bound

For $0\le i\le k$ and $0\le l\le L$ let $P_{i,l}$ be the three-edge circle at anchor $i$ in cylinder level $l$, with its based stem omitted. There are exactly $(k+1)(L+1)$ such loops, using $3(k+1)(L+1)$ distinct horizontal circle edges. They are pairwise edge-disjoint, because distinct circles at the bottom have disjoint edges and different levels have different horizontal edges. The attaching discs add private edges but do not identify any of these horizontal edges. The cylinder homotopies and the anchor stems identify each loop with $x_i$ up to change of basepoint and conjugation, both on $X$ and on $Y$.

For the source $\alpha_k$, every $P_{i,l}$ has fixed-point-free involution holonomy by (6), including when its local fibre is in a different frame. For any flat target on $X$, its based holonomy is a representation of $\pi_1(X,r)$. By (5), every target holonomy on $P_{i,l}$ has order dividing $3^{k-i}$ and in particular has odd order. For $i=k$ it is identity. This argument covers arbitrary target actions, including disconnected actions and actions with nontrivial masked holonomy. Equation (8) gives

$$
\sum_{e\in P_{i,l}}b_e\ge
\begin{cases}1/2,&0\le i<k,\\1,&i=k.\end{cases}
\tag{9}
$$

Let $t_l=1$ for $l=0,L$ and $t_l=2$ for $0<l<L$. Each horizontal circle edge belongs to exactly one cylinder triangle in every adjacent band, regardless of which diagonal is chosen. Its degree in $X$ is therefore at least $t_l$, allowing additional word-disc incidences. All weights are nonnegative, so edge disjointness, (7) and (9) imply

$$
\begin{aligned}
d_w(\alpha_k,\beta)&\ge\frac1{3F}\sum_{e\in X(1)}\deg_X(e)b_e\\
&\ge\frac1{3F}\sum_{l=0}^L t_l\sum_{i=0}^k\sum_{e\in P_{i,l}} b_e\\
&\ge\frac1{3F}\sum_{l=0}^L t_l\left(\frac{k}{2}+1\right)\\
&=\frac{(k+2)L}{3F}.
\end{aligned}
\tag{10}
$$

The last equality uses $\sum_l t_l=2+2(L-1)=2L$. Each edge in the inner sum occurs once, and the factor $3F$ comes from the full triangle-to-edge marginal. The weight of the deleted triangle is included throughout. By taking the infimum over flat comparisons, (10) proves the distance assertion of (1). Dividing the exact defect by this lower bound gives the stated bound on $h_1$.

## 6. Triangle count and the retained integer and CSS structure

The actual number of cylinder triangles is $2|\Gamma(1)|L=2(98+4k)L$. Every word disc of length $\ell$ has $2\ell$ strip triangles and $\ell-2$ ears. As proved in Section 2 these survive as distinct simplices. Thus if $\ell_w$ denotes the length of an attaching word's full rim walk,

$$
F=2(98+4k)L+\sum_w(3\ell_w-2).
\tag{11}
$$

The based $x_i$ length is $2i+5$, giving length $8i+14=3(2i+3)+(2i+5)$ for the digit word at stage $i$. The terminal word has length $2k+5$. Any based mask fundamental loop has length at most $155=2\cdot77+1$ from the mask tree size. For each of the 15 individual words the length is at most $155+(2k+3)$. The two mixed words have combined length at most

$$
 (5\cdot9+2\cdot11)+(3\cdot9+5\cdot11)+3(2k+3)=6k+158.
$$

Summing gives $\sum_w\ell_w\le4k^2+56k+2533$. In particular,

$$
\begin{aligned}
2(98+4k)L&\le F\\
&\le 2(98+4k)(k+23)+3(4k^2+56k+2533)\\
&=20k^2+548k+12107.
\end{aligned}
$$

Here the upper bound discards the negative $-2(k+18)$ term in (11). Subtracting the upper bound from $140(k+2)(k+23)$ gives $120k^2+2952k-5667$, positive at $k=2$ and increasing for $k\ge2$. This proves (3) and, together with (10), yields $D_X(\alpha_k)\ge1/420$ and the claimed divergence of the repair ratio. The complex maintains uniformly bounded vertex degree as $k$ varies. The bottom graph has bounded degree, a rim contains a bounded number of simple tree paths and circle or mask excursions, each level has at most one attached word, and the alternating-ear triangulation has bounded vertex degree. In particular the skeleton has bounded degree while the number of vertices increases.

For integer homology, abelianize the fundamental-group presentation of the full $X$. Each digit relation immediately eliminates $[x_i]$ with unit pivot, giving $[x_i]=3^i[u]$. In the mask basis the two mixed equations are

$$
-[s]+2[v]-[x_{k-1}]=0,\qquad
3[s]-5[v]+2[x_{k-1}]=0.
$$

The determinant on $[s],[v]$ is $5-6=-1$. Hence $[s]=[v]=[x_{k-1}]$. Each of the other 15 equations sets $[\gamma_j]=a_j[x_{k-1}]$ by a unit pivot. Since the mask fundamental cycles give an integral basis and their gains are $1,1,a_j$, the inclusion of any integral mask cycle has class $H(z)[x_{k-1}]=3^{k-1}H(z)[u]$. The final equation $[x_k]=0$ imposes the sole remaining nonunit Smith relation $3^k[u]=0$. This proves (2). The two specified connectors represent the same nonzero class of order three. The punctured abelianization before imposing the final equation is the infinite cyclic group $H_1(Y;\mathbb Z)=\mathbb Z[u]$, with the same integral assignments of the mask generators.

Over $\mathbb F_3$, the same homology presentation gives $H_1(X;\mathbb F_3)=\mathbb F_3[u]$ and zero image of $H_1(G;\mathbb F_3)$ because $k\ge2$. Equivalently, that field presentation follows by the same eliminations on cellular chains after contracting the graph tree. The unfilled representative $u$ at level zero is completely off the physical mask.

Put one qutrit on each edge of $X$. Use the rows of the oriented vertex-edge incidence $\partial_1$ as $X$-type Pauli checks and the columns of $\partial_2$ as $Z$-type Pauli checks over $\mathbb F_3$. Commutation is $\partial_1\partial_2=0$. The number of logical qutrits is $|X(1)|-\operatorname{rank}\partial_1-\operatorname{rank}\partial_2=\dim H_1(X;\mathbb F_3)=1$.

A $Z$-type Pauli supported on the erased edges and centralizing the checks is a cycle in $G$. Its class in $X$ vanishes, so its vector is a boundary and it lies in the stabilizer up to phase. An $X$-type Pauli supported on these edges and centralizing the checks is a cocycle on $X$ that evaluates to zero on $u$. The homology-cohomology pairing over $\mathbb F_3$ is perfect, so its cohomology class vanishes and it is a coboundary, again giving a stabilizer up to phase. A general supported Pauli centralizes the checks exactly when both of its components do. Hence every centralizing Pauli supported on the mask acts on the code space by a scalar. Every supported Pauli that fails to centralize a check has zero compression to that space, since it carries it to a different stabilizer eigenspace. Supported Paulis span the full operator algebra on the erased qutrits. The scalar-compression error-correction criterion therefore holds for the entire mask erasure. The code and homology here refer to the full complex with the terminal face present. The cochain uses the same full complex and its first factor retains the flat masked $A_5$ holonomy. This completes the proof of Theorem 1.

## 7. Connected actions of unbounded size

**Corollary 2.** For any integer $q\ge2$ coprime to $3$, the same $X_k$ admits a connected $5q$-sheet cochain $\alpha_{k,q}$ with

$$
\delta_{X_k}(\alpha_{k,q})=1/F_k,\qquad
D_{X_k}(\alpha_{k,q})\ge\frac{2L(k/q+1)}{3F_k}.
\tag{12}
$$

**Proof.** Replace $C_2$ in (6) by $C_q$. Set the second coordinate of $x_i$ to $3^i\bmod q$ and that of each mask generator to its scalar gain times $3^{k-1}\bmod q$, retaining the first coordinates. The digit equations and all mask exponent equations hold by direct substitution. The image of $x_0$ generates $C_q$ alone, and $S,T$ generate the first factor after cancelling their second coordinates. The resulting quotient of the same punctured group is onto $A_5\times C_q$. Use its transitive action on $\{1,2,3,4,5\}\times C_q$ and the cochain construction of Section 3. The punctured boundary acts by translation by $\pm3^k$, a nonzero unit modulo $q$. Each circle transport consists of five cycles of length $q$. For any flat target the order on each circle divides $3^{k-i}$. If every directed match on a source $q$-cycle agreed, that cycle would also be a target cycle, which contradicts $q\ge2$ and $\gcd(q,3)=1$. There is at least one disagreement in every source $q$-cycle. Thus the cost in (9) is at least $1/q$ for $i<k$ and again $1$ for $i=k$. Summing with the identical weights gives (12). Taking $q=k$ when $3\nmid k$, and $q=k+1$ otherwise, gives unbounded connected sheet counts with $D/\delta\ge2L/3\to\infty$. At $q=2$ equation (12) recovers Theorem 1. $\square$

## 8. Relation to the open random-model question

Chapman–Lubotzky [1, Claim 3.11] obtain arbitrarily small cocycle Cheeger constants by modifying group presentations, and Section 6.3 asks about typical stability in random models. The finite-action mechanism behind the one-face defect is the punctured-face construction in Chapman–Peled [2, Lemma 2.9 and Claim 4.7]. The separation estimate (10) is specific to the prescribed Smith–CSS realization and uses its edge-disjoint circles and odd-order constraints. It shows that the simultaneous integral Smith marks, correctable erasure and prescribed flat $A_5$ holonomy are insufficient for a uniform Hamming repair rate on this deterministic family.

The random question for $Y(n,n^{-3/4})$ remains unresolved here. Its skeleton is complete and its triangles are sampled independently, whereas the deterministic complexes above have bounded-degree skeletons. In [2], Theorems 1.3 and 1.4 give the all-sheet bounds $h_1\ge\eta/42$ for $p=n^{-1/2+\eta}$ with $0<\eta<1/2$, and $\eta/2\le h_1\le9\eta/4+3$ for $p=n^{-1-\eta}$ with $0<\eta<2$, asymptotically almost surely. Theorem 1.1 treats the intermediate range $p=n^{-1+\eta}$, $0<\eta<1/2$, conditionally: if $h_1=\omega(1/(pn^3))$ asymptotically almost surely, the typical fundamental group is non-sofic and hyperbolic. These statements leave the intermediate-density estimate open (see also Remark 1.5).

The local bounded-sheet antecedent [5] gives a simultaneous same-sheet frame repair constant at most $4$ with probability tending to one for $2\le m\le\lfloor n^{1/4}/(288\log n)\rfloor$ at density $p=n^{-3/4}$. Once this window includes $10$, it excludes the ten-sheet repair ratio in (1), which exceeds $4$ even at $k=2$. The all-sheet reductions [6] establish flexible comparison and connected-source reductions and an estimate with a component-cut residual. That residual can be positive even on large flat covers. The local puncture result [7], under its stated local spectral hypothesis, turns finite detection of a deleted triangle into a regular-action obstruction on a random complex. The finite-quotient bound [8, Section 1] excludes all nontrivial images of order at most $\lfloor\exp(2^{-22}n^{3/4})\rfloor$ on every single-face puncture with probability tending to one at this density. In particular it excludes the order-120 image in Section 3 on that event. For the puncture approach in the random model, finite detection by an image above this cutoff remains an unresolved input. These comparisons use the stated antecedent estimates and the descending Hamming normalizations in Section 1.

## References and pinned provenance

[1] M. Chapman and A. Lubotzky, *Stability of Homomorphisms, Coverings and Cocycles II: Examples, Applications and Open problems*, arXiv:2311.06706v3, Sections 3.3 and 6.3. https://arxiv.org/html/2311.06706v3

[2] M. Chapman and Y. Peled, *Cocycle stability in permutations of random simplicial complexes*, arXiv:2509.21566v2, Theorems 1.1, 1.3, 1.4, Section 2, Lemma 2.9 and Section 4.2. https://arxiv.org/html/2509.21566v2

[3] *Shared-edge theta Smith readouts*, Theory PR #150, Theorems 5 and 7.1, commit `fd4722366d4e3e493c8d5f871b81bc42c405f810`, volume SHA-256 `f7e285391098c3d3a3d50bdb269faff611b8d73db81ca4ffc85506b54f2ac6ec`. The physical mask, digit and mixed-word construction, Smith class and sharp scalar cap are taken from this antecedent. The 65,126-byte prefix of the locally verified [4] volume matches this SHA-256. https://github.com/the-omega-institute/trureturing-source-theories/blob/fd4722366d4e3e493c8d5f871b81bc42c405f810/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md

[4] *Shared-edge theta Smith readouts*, Theory PR #158, Theorem 9.1 and its physical placement, commit `1fb1eb6a913e3abc5346d7ce6633860e3d23cfff`, volume SHA-256 `610b23d22b25f038aae47f92134389fc2d47db1af9b2584cba6de7c825130a9d`. This specifies the two connector circuits, their $A_5$ labels and the starting disc heights, all retained here. The volume was checked against the exact recorded SHA-256 during preparation of this manuscript. https://github.com/the-omega-institute/trureturing-source-theories/blob/1fb1eb6a913e3abc5346d7ce6633860e3d23cfff/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md

[5] *Bounded-sheet quantitative nonabelian gluing on a random 2-complex*, local proof dated 18 November 2026, `../robust-gluing-hodge-open-anchor-20261118/mathematical-proof.txt`, SHA-256 `444d4932c309dd8b45e1e12b5c53ed7d8d85799d4bf8246146910aa900750466`.

[6] *All-sheet transport reductions, with an explicit compression residual*, local proof dated 18 November 2026, `../robust-gluing-unrestricted-sheet-research-20261118/structural-reductions.txt`, SHA-256 `72571952b2b44653af89bed5b0cee8dc118d6629f70b5b3c40d90f2b4234440b`.

[7] *Finite actions of triangular punctures: a deterministic all-sheet obstruction*, local proof dated 18 November 2026, `../robust-gluing-unrestricted-sheet-research-20261118/profinite-puncture-obstruction.txt`, SHA-256 `1be5a079dcadfc6b221b678c9b57d15d50924dc5ed3c76b8700da1dcf3c052e6`.

[8] *Finite quotients after triangle deletions in Y(n,n^(-3/4))*, local proof dated 18 November 2026, `../gluing-finite-quotient-size-puncture-20261118/finite-quotient-proof.txt`, SHA-256 `8985d7f14cea1295660d52126cb4fda2c105ed09604805f9d2c0b4fe4695a4a4`.

The local sources underlying [3] and [4] are `../theory-smith-gluing-20261201/shared-edge-smith-proof.txt`, SHA-256 `bd0eae8469b154059cd7e0f9796bb7fdda16616a29dbcfd4c30d9993d7d4b3d9`, and `../smith-cap55-twisted-observations-20261201/proof.txt`, SHA-256 `920be358eae5a9f02b2c3ca5921d782ed4df58e90e88cfbbbfb196fffceb6d2e`. The result originates in the independently audited construction `proof.txt`, SHA-256 `19cf1bf2ea45803d56df926197c751e5e17185e6e2903eb8d3977f4a90d51ed5` (updated during the audit with clarifications concerning gauges and the cyclic-action variant). The topological, metric, counting and CSS arguments are given in full above. The mathematical result concerns the deterministic specialization, and literature-wide novelty has not been established.
## 9. Signed triangle expansion in the original random complex

Let $X=Y(n,n^{-3/4})$ have the complete graph on $[n]$, with each of the $K=\binom n3$ triangles present independently with probability $p=n^{-3/4}$. Write $d=np=n^{1/4}$, $E=\binom n2$, $g=\binom{n-1}{2}$, $F=|X(2)|$, and $d_{\min},d_{\max}$ for the extreme edge degrees. All logarithms are natural and $c=2^{-20}$. Sections 9–13 hold together on a single event of probability tending to one. For an additive edge cochain $a$, use $a_{ji}=-a_{ij}$ and $(da)_{ijk}=a_{ij}+a_{jk}-a_{ik}$ for $i<j<k$. Write $s(a)$ for the minimum number of nonzero unoriented edges modulo vertex coboundaries, and $z_X(a)$ for the number of present triangles with $(da)_{ijk}\ne 0$.

**Theorem 9.1 (Simultaneous signed triangle expansion).** With probability tending to one, on the same $X$ for every $k\in\{\mathbb Q\}\cup\{\mathbb F_\ell:\ell\text{ prime}\}$ and every $k$-valued cochain $a$,
$$
z_X(a)\ \begin{cases}
\ge (3/5)d\,s(a) & 1\le s(a)\le n/4,\\
> c d\,s(a)/\log(eg/s(a)) & s(a)>n/4.
\end{cases}
$$
For $s(a)=1$ the exact uniform lower bound is $d_{\min}$. In particular $z_X(a)\ge c d\,s(a)/\log(eg/s(a))$ for every $s(a)>0$.

**Proof.** For a spanning tree $T$, every cochain class normalizes uniquely to zero on $T$ by subtracting a vertex coboundary. The remaining $g$ coordinates identify the classes with $k^g$. The same normalization works over $\mathbb Z$. The fundamental cycles of $T$ give an integral basis of the edge cycle lattice, since the coefficients on the non-tree edges determine a cycle. In these coordinates the row of a present face is its oriented boundary on the non-tree edges and has at most three entries, each $+1$ or $-1$.

For arbitrary abelian coefficients let $B(a)$ count violated triangles of the complete 2-skeleton. The potential that zeroes the star at $v$ leaves on every other edge the signed triangle value with apex $v$, up to orientation. Thus the support in this gauge is the number of bad triangles containing $v$. A minimum-support representative supplies the upper bound in
$$
n s(a)/3\ \le B(a)\ \le (n-2)s(a).
\tag{11}
$$
This is the complete-complex support method of Meshulam, Proposition 3.1. For a $j$-dimensional subspace $W$ of the cochain classes, take the $W^\ast$-valued cochain whose edge values are evaluation functionals on tree-normalized representatives. In every gauge these edge values span $W^\ast$ because their fundamental-cycle evaluations are the restrictions to $W$ of all the coordinate functionals. Its minimum support is therefore at least $j$. By (11) at least $nj/3$ triangles are informative, meaning that their rows are nonzero on $W$. If $W$ contains one class of support at least $s$, then at least $ns/3$ are informative as well.

Fix a scalar field and $1\le s\le g$. In a uniform ordered sample of distinct triangles, let $W$ be the subspace killed by all rows already seen and stop once it contains no class of support at least $s$. While its dimension is $j$ and the process continues, all informative rows are still available. Since $K=ng/3$, the conditional dimension-drop probability is at least $q_j=\max(j,s)/g$. This also works for any starting subspace independent of the sample. The waiting time is dominated by a sum of independent geometric variables $G_j$ with parameters $q_j$, $1\le j\le g$, counted through the successful draw. Couple the draw at dimension $j$ to an independent stream of uniforms and use its first uniform at most $q_j$ as an upper bound on the time spent there. If needed, extend a finite sample by uniform draws with replacement, where the same probability bound holds.

With $u=s/(4g)$, the geometric moment gives $\log\mathbb E e^{uG_j}=-\log(1-(1-e^{-u})/q_j)\le 2u/q_j$. The harmonic sum gives $\sum_j 1/q_j\le g(1+\log(g/s))$. For sufficiently large $n$, $2(1+\log g)\le d/128$. After $T'\ge dg/64$ rows the probability that a class of support at least $s$ survives is at most
$$
\exp\!\left(-u[T'-2g(1+\log(g/s))]\right)\le \exp(-ds/512).
\tag{12}
$$

For transfer to every prime, construct the actual $X$ by taking the union of two independent Bernoulli batches $A,B$ of density $p/4$ and an independent third batch of density $(p-p_\ast)/(1-p_\ast)$, where $p_\ast=1-(1-p/4)^2$. The union indicators on distinct triangles are independent Bernoulli $p$. In each of $A,B$ take the first $T_0=\lfloor pK/8\rfloor$ triangles in a uniform ordering. The two batches both have this many triangles except with probability at most $2e^{-pK/32}$. Conditional on their sizes being at least $T_0$, the lists are independent uniform ordered samples. They may overlap across batches.

Put $s_0=\lfloor n/4\rfloor+1$. For each integer $s_0\le s\le g$ let $L=\log(eg/s)$ and $r=\lfloor cds/L\rfloor$. Any fixed set of at most $r$ deleted positions leaves a uniform ordered sample with $T_0-r\ge dg/64$ for sufficiently large $n$. Each list has at most $N_s=\sum_{i\le r}\binom{T_0}{i}$ such deletion sets. For $r>0$, weighting the binomial sum by $(r/T_0)^r$ gives $N_s\le (eT_0/r)^r$. For $r=0$, $N_s=1$. Using monotonicity of $x\log(eT_0/x)$, $T_0\le dg$, $L\ge1$ and $\log L/L\le1/e$ gives
$$
\log N_s\le cds\,[1+\log(L/c)/L]\le ds/8192.
\tag{13}
$$
By (12)–(13), with conditional failure at most $\sum_{s=s_0}^g e^{-ds/1024}$, all rational nullspaces from those deletions in $A$ contain only classes of support less than $s$.

Fix such a first list. Each resulting rational nullspace is contained in the subspace of classes supported on a single set $S$ with $|S|<s$. Indeed, the finitely many subspaces for all such $S$ cover the nullspace. A finite union of proper subspaces of a rational space cannot cover it, as the product of linear forms vanishing on the proper subspaces would be a nonzero polynomial vanishing on the whole space. Choose a tree by extending a spanning forest of the complement of $S$. The normalizing potential of a cochain supported on $S$ is constant on each forest component, so its normalized support still lies in $S$. In this tree basis each coordinate functional outside $S$ is in the rational row span of the retained $A$ rows.

Take independent retained rows and pivot columns with nonzero maximal square minor $\Delta$, or $\Delta=1$ at rank zero. At rank $R$ Hadamard gives $|\Delta|\le3^{R/2}$. Matching the pivot columns and using the adjugate shows that $\Delta$ times each coordinate functional outside $S$ is an integral combination of the chosen rows. Thus the same support containment holds modulo every prime that does not divide $\Delta$. There are at most $g$ prime divisors. This is the signed minor method of Łuczak–Peled, with the coordinate containment in the chosen tree basis carrying the support information.

The exceptional lists of primes are fixed before drawing the second ordered sample. For each $s$, each deletion pattern in $A$, each prime on its list, and each deletion pattern in $B$, apply (12) to the surviving $B$ rows alone. The conditional failure probability is at most
$$
g\sum_{s=s_0}^g N_s^2 e^{-ds/512}\ \le g\sum_{s=s_0}^g e^{-ds/1024}.
$$
On the resulting event, all fields and both adversarial position deletions are covered simultaneously. If any class of support $s\ge s_0$ has at most $r$ violations in $X$, delete their positions from each list. Each list has distinct faces and so uses at most $r$ deletions. The retained rows would kill the class, a contradiction. The integer defect count is at least $r+1$. The assertion about $z_X$ is a property of $X$ itself and therefore has the stated probability under the original face law.

For $1\le s\le n/4$, each support edge belongs to at least $n-s-1$ complete triangles containing exactly one support edge. These face sets for distinct support edges are disjoint, and every sampled face in them is violated for any choice of nonzero labels. Their total sampled count has mean at least $2ds/3$ for $n\ge12$. Chernoff bounds the probability of fewer than $(3/5)ds$ by $e^{-ds/300}$. Summing $\binom Es e^{-ds/300}$ over the support sizes gives $o(1)$ since $d/\log E\to\infty$. Single-edge support has exactly the edge degree as its defect count, and a nonzero assignment supported on a minimum-degree edge has minimum support one. This proves the theorem.

## 10. The sharp integral Smith deletion threshold

**Theorem 10.1 (Adversarial triangle deletion).** With probability tending to one, simultaneously for every $D\subseteq X(2)$ with $|D|\le d_{\min}$, the complex $X-D$ retains the complete graph and $H_1(X-D;\mathbb Z)$ is free on the fundamental cycles of the edges whose entire triangle stars lie in $D$, taken in a spanning tree avoiding those edges. For $|D|<d_{\min}$ the group is zero and all $g$ Smith factors of the surviving signed face matrix are units. At $|D|=d_{\min}$ the only deletions producing nonzero homology are precisely the entire triangle stars of minimum-degree edges. Each such deletion gives $\mathbb Z$ and $g-1$ unit Smith factors.

**Proof.** The binomial edge degrees and face count give $d_{\min},d_{\max}=(1+o_{\mathbb P}(1))d$ and $F=(1+o_{\mathbb P}(1))pK$. In particular impose $d/2\le d_{\min}\le9d/8$ and $d_{\max}\le2d$ on the event of Theorem 9.1. For support sizes $2\le s\le n/4$, $(3/5)ds>9d/8$. For all $s\ge s_0$ the second lower bound exceeds $9d/8$ for sufficiently large $n$, since $s/\log(eg/s)$ is increasing and $s_0/\log(eg/s_0)\to\infty$. A cochain flat on survivors of at most $d_{\min}$ deletions therefore has support zero or one. In the latter case all cofaces of its support edge were deleted. Two different edges share at most one triangle, so at most one edge can lose its entire star under this budget when $d_{\min}>1$. In a tree avoiding that edge the nullspace is its coordinate line, over $\mathbb Q$ and every prime field. With no such edge every nullspace is zero.

In integral cycle coordinates $H_1$ is $\mathbb Z^g$ modulo the signed row lattice of the survivors. Homomorphisms from this group to each of the scalar fields are exactly the calculated nullspaces. Rational dimension gives the free rank. A nonzero torsion invariant would increase dimension over a field of the corresponding prime characteristic, so there is no torsion. If the rank is one, projection to the exceptional edge coordinate is an onto map from a free rank-one group to $\mathbb Z$ and hence an isomorphism. The one-edge case requires exactly the deletion pattern in the statement.

For any abelian coefficients $A$, additive flat classes on $X-D$ are $\operatorname{Hom}(H_1(X-D;\mathbb Z),A)$ by the same tree presentation. Consequently a positive triangle defect supported on at most $d_{\min}$ faces has exactly $d_{\min}$ bad faces and admits a representative supported on one minimum-degree edge. Below the threshold each original triangular boundary is an integral combination of the survivors. The associated edge CSS checks are the vertex-star $X$ checks and signed triangle $Z$ checks of Theory #150, commuting by $\partial_1\partial_2=0$. The $X$ error $a$ has nonzero $Z$ syndrome on exactly $z_X(a)$ actual faces, and multiplying by vertex checks shifts $a$ by a coboundary. Theorem 9.1 thus controls this syndrome by distance in actual edge coordinates to the vertex stabilizers. The code has zero logical qudits below the deletion threshold and one at the exceptional deletion, over every prime field.

## 11. Repair of translation-block cochains

**Theorem 11.1 (Translation-block Hamming repair).** With probability tending to one, simultaneously for every finite source degree $m\ge2$, suppose a vertex gauge makes the edge transports preserve a common fibre partition and act on each part by translations of a finite vector space over a prime field, allowing singleton parts and different primes. There is a same-sheet frame cochain $\beta$ with
$$
d_w(\alpha,\beta)\le (12/c)\log(eg)\,\delta_X(\alpha).
\tag{14}
$$
For a single translation part with minimum gauge support $s>0$ the factor improves to $(12/c)\log(eg/s)$, which is bounded for $s/g$ bounded below. The number of parts and their vector-space dimensions are arbitrary.

**Proof.** Let $a$ take values in a finite-dimensional $V$ over $\mathbb F_\ell$, with $s=s(a)>0$ and $z=z_X(a)$. A uniformly chosen linear functional in $V^\ast$ preserves each nonzero triangle value with probability $1-1/\ell\ge1/2$. Some $\lambda$ thus has $B(\lambda a)\ge B(a)/2$, so $(n-2)s(\lambda a)\ge ns/6$ by (11), while $z_X(\lambda a)\le z$. Apply Theorem 9.1, monotonicity of $x/\log(eg/x)$ and $\log(eg/(s/6))\le3\log(eg/s)$ to get $z\ge(c/18)ds/\log(eg/s)$. A nonzero translation moves the whole part, so the defect on that part is $z/F$. A minimum-support vertex potential yields a frame at descending edge distance at most $d_{\max}s/(3F)\le 2ds/(3F)$. The ratio is at most $(12/c)\log(eg/s)$. At $s=0$ the original part already gives a frame. Combine the potentials part by part, averaging defect and distance with the fractions of sheets, and undo the initial vertex gauge on both source and target. Simultaneous same-degree vertex gauges preserve Hamming agreements and flatness.

## 12. Finite detectors and flexible distance at every target degree

**Theorem 12.1 (Normal-closure orbit distance).** There is a function $\gamma=\gamma(X)$ tending to one in probability such that, with probability tending to one on the same $X$, the following holds for every present triangle $t$ and every transitive $m$-sheet puncture action with $m\ge2$. Let $Y=X-\{t\}$ denote deletion of the open face, $G_t=\pi_1(Y)$, $c_t=[\partial t]$, and $K_t=\langle\!\langle c_t\rangle\!\rangle_{G_t}$. All $K_t$-orbits have the same size $b$. If $\tau$ is the moved fraction of $c_t$ and $\alpha$ is the corresponding edge cochain on $X$, then
$$
\delta_X(\alpha)=\tau/F,\qquad
\frac{F-1}{F}\,\gamma(1-1/b)\ \le\ D_X(\alpha)\ \le\ 1-1/b.
\tag{15}
$$
Here $D_X$ is the weighted flexible distance in Section 1, with common input-output pairs divided by $\max(m,N)$ and the infimum over all flat target degrees $N\ge2$. The upper bound admits a target on the same $m$ sheets. If the action detects $c_t$ then $b\ge2$, and
$$
h_1(X,\mathrm{Sym})\le \frac{\tau}{\gamma(F-1)(1-1/b)}.
\tag{16}
$$
The literature comparison uses $m,N\ge2$. One may also admit the trivial one-sheet source together with its one-sheet flat comparison.

**Proof.** By tree normalization and van Kampen the action gives flat transport on $Y$, and the omitted face has holonomy conjugate to the action of $c_t$ up to orientation. Attaching the face gives $\pi_1(X)=G_t/K_t$. Normality makes the $K_t$-orbits a block system, and transitivity gives the common size $b$. Transport these blocks to each vertex along paths. The block transports factor through $\pi_1(X)$ and are flat on $X$.

For the upper bound, independently identify each block at each vertex with $[b]$ by a uniform bijection. Define a flat target by following the block transport and keeping the auxiliary label fixed. For each edge input, the source preserves that auxiliary label with probability $1/b$ because the endpoints are distinct. The expected same-sheet edge distance is $1-1/b$, so some choice of bijections attains the bound.

For the lower bound, let $\lambda_0$ be the maximum of zero and the second normalized adjacency eigenvalues of the links of $X$. Chapman–Peled, Fact 4.5, gives $\lambda_0\to0$ in probability since $pn/\log n\to\infty$. Removing $t$ deletes one edge in each of three links. If $S$ is normalized adjacency before deletion, $D,D'$ the two degree matrices and $B$ the adjacency of the deleted link edge, the new matrix is $RSR-D'^{-1/2}BD'^{-1/2}$ with $R=D'^{-1/2}D^{1/2}$. When $d_{\min}>1$, $\|S\|\le1$ and $\|R\|\le\sqrt{d_{\min}/(d_{\min}-1)}$. Thus $\|RSR-S\|\le(\|R\|+1)\|R-I\|\le1/(d_{\min}-1)$, and the second term has norm at most the same quantity. By the variational principle every puncture has its second link eigenvalues at most $\lambda=\lambda_0+2/(d_{\min}-1)$. Work on the event $d_{\min}>1$, $\lambda<1/2$, which has probability tending to one. Put $\gamma=(1-2\lambda)/(1-\lambda)$ there and $\gamma=0$ elsewhere.

Every connected component of a finite cover of $Y$ inherits its links. With the lifted descending measures and reversible graph walk $P$, the link Poincaré inequality averaged over vertices gives
$$
\langle f,(I-P)f\rangle
   \ge (1-\lambda)(\|f\|^2-\|Pf\|^2).
$$
The neighbor mean at $v$ is $Pf(v)$, the averaged neighbor marginal is the vertex measure, and the averaged link-edge energy is the descending graph energy. Dividing the estimate on a nonconstant eigenvector of eigenvalue $\theta$ by $1-\theta$ gives $\theta\le\lambda/(1-\lambda)$. The spectral gap is at least $\gamma$. A set of component vertex mass $q$ therefore has crossing edge mass at least $2\gamma q(1-q)$ by the indicator test.

Take any flat target $\beta$ on $X$. If $N<m$, pad with fixed sheets to $m$, preserving old edge agreements and the denominator, so the distance cannot increase. For $N\ge m$ form the $mN$-sheet product cover on $Y$ and its diagonal vertices $(v,i,i)$ with $i\in[m]$. In any component, each diagonal point has $b$ companions in the same fibre obtained by acting on its first coordinate by $K_t$. Its second coordinate is fixed because $\beta$ factors through $X$. Each such set contains exactly one diagonal point and sets from distinct diagonal points in a fibre are disjoint. Thus the component diagonal mass is at most $1/b$. Applying the cut bound component by component, the total crossing edge mass is at least $2\gamma(1-1/b)/N$, since the total diagonal vertex mass is $1/N$.

Let $x$ be the $Y$-edge average of the fraction of source inputs on which $\alpha_e$ and $\beta_e$ differ. On an oriented base edge a disagreement yields one product edge from the diagonal and one to it, the latter using the unique preimage under $\beta_e$ of the source output. An agreement gives neither crossing. The lifted edge weights give crossing mass $2x/N$. It follows that $x\ge\gamma(1-1/b)$. The flexible distance on $Y$ equals $1-m/N+(m/N)x\ge x$. Each weight satisfies $w_X(e)\ge (F-1)w_Y(e)/F$, so taking the infimum gives (15) and then (16). The estimate holds with fixed points in the deleted boundary action and is uniform in both sheet counts. Since $F\to\infty$ and $\gamma\to1$ in probability, the two sides determine $D_X$ up to a uniform relative factor $1-o_{\mathbb P}(1)$ for detecting transitive actions.

## 13. Growing degree and the two open questions

**Corollary 13.1 (Finite images and growing-degree exclusion).** Put $M=\lfloor\exp(2^{-22}n^{3/4})\rfloor$ and let $m_\ast$ be the least integer $k\ge2$ such that $k!/2>M$. With probability tending to one, for every $D\subseteq X(2)$ with $|D|<d_{\min}$, every nontrivial finite image of $\pi_1(X-D)$ is nonabelian perfect and has order greater than $M$. Every permutation orbit of the entire group acts by even permutations. On the same event every actual puncture excludes nontrivial transitive images with a regular normal subgroup through $\exp(2^{-13}n^{3/8})$ sheets. Any nontrivial transitive puncture action has $m\ge m_\ast=\Theta(d^3/\log d)$, and any nontrivial induced action on a block system has at least $m_\ast$ blocks. Thus a detector with $m<2m_\ast$ has $b=m$. If a detector has $b<m$, then $m/b\ge m_\ast$.

**Proof.** Intersect the preceding event with the simultaneous finite-quotient bound of [8], whose proof and scope $|D|<d_{\min}$ are included in the companion file. Theorem 10.1 gives zero integral $H_1$ on that deletion range. Every image then has zero abelianization. A nontrivial perfect group is nonabelian and nonsolvable, and every sign character of an orbit action is trivial. The analogous sign on the set of $K_t$-orbits is trivial because that action is also a homomorphic image of $G_t$. Parity of the $K_t$-action inside one block may be odd. For example, the semidirect product of the even pair toggles on five pairs by $A_5$ is perfect, since the differences between a toggle on two pairs and its $A_5$-conjugates generate all the even toggles. The normal closure of one two-pair toggle is the even-toggle group, which acts by a transposition within a toggled pair. The field result also allows every flat edge sign on $X-D$ to be gauged to $+1$.

If a transitive image $Q$ has a regular normal subgroup $U$, then $|U|=m$. The point stabilizer injects into $\operatorname{Aut}(U)$ via conjugation, since commuting with $U$ and fixing a point fixes every point. A generating set for $U$ of size at most $\log_2 m$ is obtained by adding elements that at least double the generated subgroup. Hence $|Q|\le m|\operatorname{Aut}(U)|\le m^{1+\log_2 m}$. When $\log m\le 2^{-13}d^{3/2}$ this is at most $M$ for large $n$, since $2^{-26}/\log 2<2^{-22}$. This includes primitive actions with a nontrivial abelian normal subgroup. Its orbits are blocks, so in a faithful primitive action it must be transitive, and an abelian transitive faithful action is regular. The order estimate and evenness give the factorial bound on sheets and on any nontrivial block action, with the size of $m_\ast$ following from Stirling's formula. An imprimitive transitive action has at least two sheets per block, so it needs $m\ge2m_\ast$. In the primitive case a detecting $K_t$ is transitive. For a detector with more than one $K_t$-orbit there are at least $m_\ast$ blocks, each of size $b\ge2$.

The exact missing input for the puncture obstruction is the asymptotic probability of
$$
\{\exists\,t\in X(2),\ \exists\,Q\text{ finite},\ \exists\,\rho:G_t\to Q\text{ with }\rho(c_t)\ne1\}.
\tag{17}
$$
On the common event the detecting image must be nonabelian perfect of order greater than $M$. A detector restricts to a detecting transitive orbit, and (16) gives $h_1\le 2/[\gamma(F-1)]$ there. Along samples carrying a detector with $\tau\to0$, the bound improves to $o(1/F)$. Probability bounded away from zero along a subsequence in (17) already refutes a high-probability absolute repair constant. Probability tending to one gives $h_1=O(1/F)$ with high probability. Detecting the boundary of a uniformly sampled present face is a separate, stronger probability question. The retained hyperbolicity and essentiality analysis via Costa–Farber and Babson–Hoffman–Kahle gives hyperbolicity for all actual punctures and abstract nontriviality of $c_t$ for a $1-o(1)$ fraction of present faces with high probability. Embedded tetrahedral boundaries allow exceptions to all-face essentiality.

The original fixed-density repair question asks whether some deterministic finite $C>0$ satisfies
$$
\mathbb P_X\!\left[\ \forall m\ge2,\ \forall\alpha\text{ of degree }m,\quad
D_X(\alpha)\le C\delta_X(\alpha)\ \right]\longrightarrow 1
$$
at $p=n^{-3/4}$, with flat comparisons of arbitrary degree. Both (17) and this repair question remain unresolved. Failure of finite detection on every actual face means every $c_t$ lies in the finite residual of $G_t$, equivalently every canonical map $G_t\to\pi_1(X)$ induces an isomorphism on profinite completions. In that case all finite quotient kernels contain $K_t$ and all finite quotients factor through $G_t/K_t$. This condition would still leave the repair inequality for arbitrary noncommuting approximate transports, including cochains with several small curvature defects.

Chapman–Lubotzky v3, Section 6.3, asks for the typical stability rate. At this density Chapman–Peled v2, Theorem 1.1, gives a conditional route to typical non-sofic hyperbolic fundamental groups from $F h_1\to\infty$ in probability, with $F\sim n^{9/4}/6$. Their positive bound in Theorem 1.3 concerns $p=n^{-1/2+\eta}$ with $0<\eta<1/2$. Sandhu–Thom v1 constructs a non-sofic hyperbolic group by a separate construction. [Chapman–Lubotzky v3](https://arxiv.org/html/2311.06706v3) · [Chapman–Peled v2](https://arxiv.org/html/2509.21566v2) · [Sandhu–Thom v1](https://arxiv.org/html/2610.24836v1)

## 14. Proof provenance and finite replay

Sections 9–13 present the 2 December 2026 certificate and the independent audit of its ordinary mathematics. The audit fixes the sheet convention, the scope of evenness on permutation orbits and blocks, and the distinction between existence of a detecting face and detection of a uniformly sampled face. The original proof has SHA-256 `e3c83667fa1c514436b16dab00a61f5ea23fe53b77ba665a654b93ddce737f80` and the audit has SHA-256 `7dd2c93b430b6b35a54fd2f1c631b308b1d0f3a632f572032fba18a7a79df56e`. [Original proof](../smith-random-gluing-certificate-20261202/proof.txt) · [Independent audit](../smith-random-gluing-certificate-20261202/audit.txt) · [Antecedent finite-quotient proof](../smith-random-gluing-certificate-20261202/finite-quotient-proof.txt)

Run the accompanying `replay.py` with Python 3. It checks the 64 and 729 classes over $\mathbb F_2$ and $\mathbb F_3$ across all 1,024 face sets on $K_5$. Its signed $K_7$ minor has absolute determinant two, with nullity one over $\mathbb Q$ and the tested odd primes, and nullity two over $\mathbb F_2$. The audit independently checks all 176 deletions of at most three triangles on the complete $K_5$ 2-skeleton and verifies finite product-cover identities in the pair-toggle example. The asymptotic conclusions use the probability and signed-lattice proofs above. [Exact finite replay](../smith-random-gluing-certificate-20261202/replay.py)

The complete-simplex estimate uses Meshulam, Proposition 3.1. Łuczak–Peled, Lemmas 2–3 and Theorems 1 and 13, give the signed minor and dimension-drop antecedents and the ordinary uncovered-edge results. Sections 9–10 use the support-dependent tail, independent deletion-position families, and rational support containment transferred simultaneously to every prime. Section 12 uses the diagonal-cover and link-energy arguments of Chapman–Peled with the normal-closure orbit size and the matching block-transport construction. The signed CSS coordinates are those of [3] and [4]. Literature-wide priority remains unverified. [Meshulam](https://arxiv.org/html/1308.3769v1) · [Łuczak–Peled](https://arxiv.org/html/1607.06985) · [Chapman–Peled](https://arxiv.org/html/2509.21566v2) · [Theory #172](https://github.com/the-omega-institute/trureturing-source-theories/pull/172)

## 追加锚（本行以下为增补区）

## 15. Uniform abelian expansion and nonabelian Hamming repair

Throughout Sections 15–18, let $X=Y(n,n^{-3/4})$, with complete graph, independent face indicators of parameter $p=n^{-3/4}$, $d=np$, $F=|X(2)|$ and extreme edge degrees $d_{\min},d_{\max}$. Set $\varepsilon=d^{-1/4}$ and $C_A=(1+\varepsilon)/(1-\varepsilon)$. For a group edge cochain $a$ use inverse labels on opposite orientations. A vertex gauge sends $a_{ij}$ to $g_i a_{ij}g_j^{-1}$. Let $s(a)$ be its minimum nonidentity edge support under such gauges in the coefficient group and let $z_X(a)$ count present triangles with nonidentity holonomy.

For permutations use ambient source degree $m\ge2$. The triangle defect $\delta_X$ averages the moved fraction over present faces. In the flexible distance $D_X$, compare with all flat target cochains of degrees $N\ge2$, weighting each edge by $\deg_X(e)/(3F)$. The per-edge cost is one minus the number of common input-output pairs divided by $\max(m,N)$. The following repairs give frames $b_i^{-1}b_j$ on the same $m$ sheets. A singleton component of a block action is trivial. [Chapman–Peled v2, Definition 2.2 and Equation (2.10)](https://arxiv.org/html/2509.21566v2)

**Theorem 15.1 (Uniform abelian expansion).** With probability tending to one, simultaneously for every abelian coefficient group and every cochain,
$$
z_X(a)\ge (1-\varepsilon)d\,s(a)/3.
$$
On this event all edge degrees may be taken in $[(1-\varepsilon)d,(1+\varepsilon)d]$. The discrete descending distance to a frame is at most $C_A z_X/F$.

**Proof.** Gauging a root star to the identity leaves one nonidentity edge per bad complete triangle through the root. Averaging over roots gives at least $ns/3$ bad complete triangles. For support $S$ of size $s$ and an abelian target, the assignment is a map from $\mathbb Z^S$. The signed triangle rows that vanish are precisely the complete rows in their integral span. Start with $h$ independent vanishing rows. A nonzero coordinate minor and Hadamard bound their saturation index by $3^{h/2}$. Each extra vanishing row outside the generated lattice reduces that index by a factor of at least two. Thus at most $2s$ rows generate the span, and over all supports there are at most $n^{8s}$ patterns. Filter to patterns with at least $ns/3$ bad complete triangles before sampling. Chernoff bounds the lower-tail failure for each by $\exp(-\varepsilon^2 ds/6)$. Summing over $s\ge1$ gives $o(1)$. The edge degrees are binomial and their simultaneous bounds also fail with probability $o(1)$. A minimizing gauge gives support count $s$ and descending edge weight at most $d_{\max}s/(3F)$, which proves the repair estimate. [Meshulam, Proposition 3.1](https://arxiv.org/html/1308.3769v1) · [Full proof, Section 2](../chapman-peled-nonabelian-20261202/proof.txt)

**Theorem 15.2 (Nonabelian Hamming repair in solvable and wreath actions).** On the same event as Theorem 15.1, a block action of derived length at most $l$ in which every nonidentity element moves at least a fraction $\kappa>0$ admits same-sheet repair with Hamming cost at most $C_l\delta_X/\kappa$, where $C_l=((1+3C_A)^l-1)/3$. Labels may enter the stated action after vertex gauges. Natural dihedral actions on $\mathbb Z/m$ for $m\ge3$ and affine actions on any finite field line have factor $2C_2=10+o(1)$. For a wreath action with fibre action $H$ and block action $Q$ admitting same-sheet frame constants $c_H,c_Q$ in their groups, the factor is $c_Q+(1+3c_Q)c_H$. This iterates through any fixed depth. For block sums the defects and repair costs are averaged by the sheet fractions, so different blocks can use their individual constants.

**Proof.** For a normal subgroup and quotient, perform the quotient frame repair, lift the gauge at vertices and set labels outside the subgroup to identity. Edge edits of weight $u$ add at most $3u$ to the face defect. Subgroup repair gives the recurrence $1+3C_G=(1+3C_H)(1+3C_Q)$ in the discrete group metric. The movement bound converts the discrete defect to Hamming defect. Dihedral reflections fix at most two points, at most one for odd degree, and nonidentity translations have no fixed points. Nonidentity affine maps on the field line fix at most one point. In the wreath action the block defect is bounded by the full Hamming defect. After lifting the block gauge, reset just the block permutations while retaining each source fibre map in one orientation and inverting for the opposite orientation. The edits have exactly the block cost $u$, and the Hamming triangle inequality again gives the $3u$ term. Repair each fibre and undo the gauge. The transitive wreath example with three-point dihedral fibres on $m$ dihedral blocks has nonidentity elements moving only $2/(3m)$ of the sheets. [Full proof, Sections 3–4](../chapman-peled-nonabelian-20261202/proof.txt)

## 16. Matrix repair and representation exclusion

Put $r_0=\lfloor\sqrt{d/(1024\log n)}\rfloor$ and $r_1=\lfloor\sqrt{d^3/(2^{28}\log n)}\rfloor$. Both ranges below hold on a single event of probability tending to one under the original Bernoulli law, together with the results of Sections 15 and 17.

**Theorem 16.1 (Matrix cochain repair over every field).** For every field $k$, every $1\le r\le r_0$ and every subgroup of $\mathrm{GL}_r(k)$ or $\mathrm{PGL}_r(k)$, every cochain admits a frame in that subgroup with discrete descending edge cost at most $4z_X/F$. For the natural affine action on $\mathbb F_q^j$ with $j+1\le r_0$, or the natural projective action of $\mathrm{PGL}_r(\mathbb F_q)$ with $2\le r\le r_0$, the same-sheet Hamming cost is at most $8\delta_X$, including block sums. The event is simultaneous over all prime powers $q$, with no bound relating $q$ to $n$.

**Proof.** For each edge of a support of size $s$, introduce integer polynomial variables for a matrix representative and its inverse. Linear identity uses residuals from $P-I$ for the triangle product $P$. Projective identity uses the off-diagonal entries and diagonal differences of $P$, since invertibility then forces a nonzero scalar. The subset-sum argument for products of residuals counts their nonzero patterns jointly over all fields, including characteristic zero and all extension degrees. With degrees at most three, the entropy including support choices is at most $14r^2 s\log n$. Filter to at least $ns/3$ bad complete triangles. The probability of fewer than $ds/6$ sampled violations for a fixed such set is at most $\exp(-ds/24)$, which dominates the entropy and allows the simultaneous union in the range $r\le r_0$. The minimizing subgroup gauge gives the cost bound. Nonidentity affine transformations and nonidentity projective transformations in the specified actions move at least half the sheets. Upper and lower unit unipotents give noncommuting projective loop images off a root tree over every finite field. [Nelson v3, Theorem 2.1](https://arxiv.org/html/1605.04288v3) · [Full proof, Sections 5–6](../chapman-peled-nonabelian-20261202/proof.txt)

**Theorem 16.2 (Representation exclusion through the minimum edge degree).** For every $D\subseteq X(2)$ with $|D|\le d_{\min}$, every field $k$ and every $1\le r\le r_1$, all homomorphisms $\pi_1(X-D)\to\mathrm{GL}_r(k)$ or $\mathrm{PGL}_r(k)$ are trivial unless $D$ is the full triangle star of a minimum-degree edge $e$. In the exceptional case $|D|=d_{\min}$, the edge $e$ is unique, every such homomorphism factors through signed traversal of $e$ onto $\mathbb Z$, and each removed boundary maps to $\pm1$ there. Sending $1$ to the class of $\operatorname{diag}(-1,1)$ in $\mathrm{PGL}_2(\mathbb F_3)$ gives a visible $\mathbb Z/2$ quotient at the exception.

A puncture is $X-\{t\}$ for a present face $t$. Since $d_{\min}>1$ with high probability, every puncture is nonexceptional, including each of its based boundary loops. For the punctures and all other nonexceptional deletions, a nontrivial finite simple quotient has faithful projective representation dimension greater than $r_1$ over every field. In particular $\mathrm{PSL}_2(\mathbb F_q)$ is excluded for all $q$ once $r_1\ge2$. The family for prime powers $q\ge4$ consists of simple perfect groups of unbounded order. For $|D|<d_{\min}$ one can also impose the prior order cutoff $M=\lfloor\exp(2^{-22}d^3)\rfloor$ on any such quotient by Corollary 13.1.

**Proof.** Put $R=\lfloor9d/8\rfloor$. Use independent determination layers and an independent test layer of density $p/2$, with independent top-up to restore each triangle marginal to $p$. The union indicators are independent over triangles. For each block, start with its incident edges known and repeatedly make an unknown edge known when a face joins it to two edges known at the start of the batch. Success is completion of every edge in every block by this deterministic rule. Auxiliary $G(n,q_j)$ marks certify that failure is $o(1)$. Select each witness by a fixed ordering within its batch. The completion event and witnesses depend only on determination faces. In a minimizing gauge of support $s>n/4$, some block meets at most $\lfloor 2s/\ell\rfloor$ of the support edges, where $\ell$ is the number of blocks. If there are at most $R$ bad faces, its initial support positions and at most $R$ bad witness positions suffice to reconstruct all labels as short matrix words. Witnesses are distinct within that block. Conditioning on determination alone and filtering to patterns with at least $ns/3$ complete bad faces, the entropy is at most $2^{20}r^2s\log n/d^2\le ds/256$. For a fixed pattern the probability of at most $R$ test violations is at most $\exp(-ds/48)$. Summing gives $o(1)$ before returning to the original face law.

For $2\le s\le n/4$ the group-independent single-support-edge triangle count gives $z_X\ge(3/5)ds>R$. At $s=1$ the defect count is exactly the edge degree. Thus a flat cochain on the retained complex has minimum support zero or one, and the latter exhausts the deletion budget on the whole star. Two edges share at most one face, so at most one such star fits the budget. The spanning-tree presentation of $\pi_1$ identifies flat cochains with representations up to based conjugacy. At the exception normalize on a tree avoiding $e$ and use the signed $e$-coordinate to obtain the cyclic factorization. A nontrivial projective representation of a simple quotient is faithful and composes with its quotient map. [Full proof, Sections 7–8](../chapman-peled-nonabelian-20261202/proof.txt) · [Finite-order antecedent](../smith-random-gluing-certificate-20261202/finite-quotient-proof.txt)

## 17. The same-complex CSS transfer

**Theorem 17.1 (Physical X syndrome and retained integral rows).** On the common event, for each prime $\lambda$ put one $\lambda$-level qudit per edge coordinate and use vertex $X$ checks $H_X=\partial_1$ and signed triangle $Z$ checks $H_Z=\partial_2^{\mathsf T}$ over $\mathbb F_\lambda$. If $\mathrm{wt}_X(a)$ is the minimum descending weight of a physical $X$ error modulo the vertex $X$ stabilizers, the fraction of actual nonzero face syndromes satisfies
$$
z_X(a)/F\ge \frac{1-\varepsilon}{1+\varepsilon}\,\mathrm{wt}_X(a).
$$
The signed support inequality of Theorem 15.1 holds for every abelian coefficient group, including the additive groups of every finite extension.

For every $D$ in the deletion range of Theorem 16.2, put $Y=X-D$, $Z_1=\ker(\partial_1\colon\mathbb Z^{E}\to\mathbb Z^n)$ and let $L_Y$ be the integral span of the retained signed face rows. In the nonexceptional case $L_Y=Z_1$ and every deleted signed row is an integral combination of the retained rows. At the full-star exception $L_Y=\{z\in Z_1:z_e=0\}$. In chord coordinates the nonzero Smith factors are all units, with ranks $E-n+1$ and $E-n$, respectively, giving zero and one logical qudit over every prime alphabet. The exceptional isolated edge has zero recomputed descending weight and supports a unit logical $X$ error. With weights recomputed on $Y$, the bound $z_Y/|Y(2)|\ge 9\,\mathrm{wt}_Y/[80(1+\varepsilon)]$ holds throughout the deletion range.

**Proof.** Commutation is $H_XH_Z^{\mathsf T}=0$. The physical $X$ shift $a$ has syndrome $H_Za$ up to the overall phase sign convention. Vertex stabilizers add $\operatorname{im}(\partial_1^{\mathsf T})$. A minimum-support representative gives $\mathrm{wt}_X(a)\le d_{\max}s/(3F)$, so Theorem 15.1 gives the displayed bound. For integral rows apply the support-zero-or-one argument to abelian cochains, using Theorem 15.1 on large support. Take coefficients in the universal quotient $Z_1/L_Y$ itself. On chords assign the quotient images of their fundamental cycles, and on the tree assign zero. This flat cochain evaluates to the quotient image of each cycle. Coboundaries preserve those evaluations. Outside the exception the quotient vanishes. In the exception the quotient evaluation factors through $z_e$ and this coordinate surjects onto $\mathbb Z$, with kernel exactly $L_Y$. The CSS dimension is $E-\operatorname{rank}H_X-\operatorname{rank}H_Z$. In the star case the isolated edge error has zero syndrome and nonzero evaluation on a cycle through that edge. For the retained weight bound and $s\ge2$, subtracting at most $9d/8$ from the small- or large-support estimates leaves at least $(3/80)ds$. For $s=1$ the retained defect count is the retained degree of the sole support edge. [Full proof, Sections 2 and 7.4](../chapman-peled-nonabelian-20261202/proof.txt)

## 18. Puncture loops, scope and proof provenance

With high probability a $1-o(1)$ fraction of the present faces have abstractly nontrivial puncture boundary. For a fixed triple, Chapman–Peled's Fact 4.2 gives contractibility probability $o(1)$ at this $p$ using Babson–Hoffman–Kahle. Removing a present face has the law of conditioning its indicator to be absent, so the bound becomes at most $o(1)/(1-p)$. The expected number of present faces with trivial puncture boundary is therefore $o(p\binom n3)$. Markov's inequality and concentration of $F$ give the fraction claim. On the same event every puncture representation in the range of Theorem 16.2 is trivial. Finite detection beyond the order and dimension bounds and unrestricted all-sheet permutation stability at $p=n^{-3/4}$ remain open. [Chapman–Peled v2, Fact 4.2](https://arxiv.org/html/2509.21566v2#S4.Thmthm2) · [Babson–Hoffman–Kahle v4, Lemmas 3.10 and 3.12](https://arxiv.org/html/0711.2704v4)

The complete support argument comes from Meshulam and the polynomial count from Rónyai–Babai–Ganapathy and Nelson. Short-word determination uses the finite-order antecedent from Theory #193. Sandhu–Thom's degree-independent rank estimates concern their structured triangle complex. The probability argument here tests joint all-field identity patterns on the Bernoulli face law. [Meshulam](https://arxiv.org/html/1308.3769v1) · [Rónyai–Babai–Ganapathy](https://doi.org/10.1090/S0894-0347-01-00367-8) · [Nelson v3](https://arxiv.org/html/1605.04288v3) · [Theory #193](https://github.com/the-omega-institute/trureturing-source-theories/pull/193) · [Sandhu–Thom v1, Section 3](https://arxiv.org/html/2610.24836v1)

The corrected proof incorporates the independent audit of 2 December 2026, including its Section 7 patches. The Python replay checks finite signed lattices, projective actions and word reconstruction, wreath Hamming edits, rational constants and the joint two-face law by enumerating the products of independent layer indicators. For its exact example the four probabilities are $9/16,3/16,3/16,1/16$. The proof supplies the higher-dimensional and asymptotic arguments. [Corrected full proof](../chapman-peled-nonabelian-20261202/proof.txt) · [Independent audit](../chapman-peled-nonabelian-20261202/audit.txt) · [Finite replay](../chapman-peled-nonabelian-20261202/replay.py)

## 追加锚（本行以下为增补区）


## 19. Repair when complete triangles move few sheets

Let $X\sim Y(n,n^{-3/4})$ have its original Bernoulli face set and the complete graph on $[n]$. Write $p=n^{-3/4}$, $d=np$, $F=|X(2)|$, and let $\mathcal T=\binom{[n]}3$ denote all complete-graph triples. Use the uniform present-face distribution and its descending edge distribution $w_X(e)=\deg_X(e)/(3F)$. For an inverse-compatible cochain $a$ on $m\ge2$ sheets, $a_{ij}$ maps the fibre at $j$ to the fibre at $i$. Let $h_t$ be the number of sheets moved by $a_{ij}a_{jk}a_{ki}$, which is invariant under reordering by conjugation or inversion. Set $H=\sum_{t\in\mathcal T}h_t$, $b=\max_{t\in\mathcal T}h_t$ and $Z_X=\sum_{t\in X(2)}h_t$, so $\delta_X=Z_X/(mF)$. The flexible distance $D_X$ compares with all flat cochains of all degrees $N\ge2$ as in Section 12. A frame is a cochain with labels $g_i^{-1}g_j$.

Put $\varepsilon=d^{-1/4}$, $B_n=\lfloor d/(256\log n)\rfloor$ and $J_n=4\log(n)/\varepsilon$. Throughout Sections 19–21 the logarithm is natural unless its base is indicated.

**Theorem 19.1 (Repair from small complete-triangle movement).** With probability $1-o(1)$ as $n\to\infty$, every edge has positive degree, and simultaneously for every $m\ge2$ and every $a$ with $0<b\le B_n$, writing $\eta_b=8\sqrt{b\log(n)/d}$, one has

$$
Z_X\ge (1-\eta_b)pH,\qquad
D_X(a)\le \frac{1+\varepsilon}{1-\eta_b}\,\delta_X(a).
$$

A frame on the original $m$ sheets has cost at most the displayed repair bound. If $b=0$, $a$ is a frame. The coefficient is at most $2+o(1)$ throughout the window and is $1+o(1)$ along every sequence with $b=o(d/\log n)$. If a vertex gauge puts all labels in a subgroup, the repairing frame in those coordinates can use vertex labels from the subgroup.

**Proof.** At a root $o$, choose $g_o=1$ and $g_i=a_{oi}$ and replace $a_{ij}$ by $g_i a_{ij}g_j^{-1}$. The star becomes identity and each other edge label is the holonomy of its triangle through $o$. Thus the sum of the moved counts of the anchored labels, averaged over $o$, is $3H/n$. Choose a root with moved count $k\le3H/n$. Each anchored edge moves at most $b$ sheets, so $k\le Eb$ for $E=\binom n2$. For $k=0$, undo the gauge on the identity to obtain the frame. If the labels already lie in a subgroup the chosen gauge lies in it as well.

For $k>0$, the union of the moved sheets of the anchored edges is a common invariant alphabet of at most $k$ elements. Relabel it once and pad it to $[k]$ by fixed sheets. This preserves $k$ and all the unnormalized counts $h_t$. For fixed $b,k$ count all cochains on $[k]$ with moved total $k$, $H\ge nk/3$ and $h_t\le b$ for every $t$. A cochain is encoded by its $k$ triples (edge, moved input, image) in fixed edge orientations. There are at most $(E k^2)^k\le n^{8k}$ encodings since $k\le E B_n\le n^3$ for large $n$.

For a fixed encoded cochain and $0<\eta<1$, $Z_X/b$ is the sum of independent Bernoulli indicators weighted by $h_t/b\in[0,1]$. Its mean is $\mu=pH/b$. The chord bound $e^{-uy}\le1+y(e^{-u}-1)$ for $y\in[0,1]$ gives $\mathbb E[e^{-u Z_X/b}]\le\exp(\mu(e^{-u}-1))$ for $u>0$. Exponential Markov at $u=-\log(1-\eta)$ gives a lower-tail bound $\exp(-\eta^2\mu/2)$, since $\eta+(1-\eta)\log(1-\eta)\ge\eta^2/2$. At $\eta=\eta_b\le1/2$ and $\mu\ge dk/(3b)$, the failure probability is at most $n^{-64k/6}$. The union bound over all candidates and $b,k$ is bounded by $n\sum_{k\ge1} n^{-8k/3}=o(1)$. Every candidate was defined before sampling. The anchoring and compression apply this one event to arbitrary input, including labels chosen after seeing $X$.

Each $\deg_X(e)$ is $\mathrm{Bin}(n-2,p)$. The relative shift $2/n=o(\varepsilon)$ and the usual Chernoff bounds give $(1-\varepsilon)d\le\deg_X(e)\le (1+\varepsilon)d$ simultaneously outside a set of probability $O(n^2\exp(-c\varepsilon^2d))=o(1)$ for an absolute $c>0$. Intersect these two events. In the anchored coordinates the cost of the original-degree identity frame is bounded by $(1+\varepsilon)dk/(3Fm)\le(1+\varepsilon)pH/(Fm)$. Undoing the gauge preserves this cost. The sampled lower bound and $Z_X=mF\delta_X$ give the result.

## 20. Repair from sparse support within each sheet

**Theorem 20.1 (Per-sheet link bound).** With probability $1-o(1)$, simultaneously for every $m\ge2$, every $a$ and every vertex gauge, let $S_x$ be the set of edges whose label in the chosen gauge moves sheet $x$. Write $r_x(v)=\deg_{S_x}(v)$, $I_x=\sum_{e\in S_x}\deg_X(e)$ and $k=\sum_x|S_x|$. Then

$$
Z_X \ge
\sum_x\left[
 I_x-2(1+\varepsilon)p\sum_v\binom{r_x(v)}2-4J_n|S_x|
\right]_+,\qquad [u]_+=\max(u,0).
$$

For $k>0$ put $\rho=(\sum_{x,v}\binom{r_x(v)}2)/(nk)$ and $C=2(1+\varepsilon)\rho+4J_n/d$. When $C<1-\varepsilon$, the identity frame in that gauge gives

$$
 D_X(a)\le \frac{\delta_X(a)}{3(1-C/(1-\varepsilon))}.
$$

When $k=0$, the cost and defect are zero. For $\rho\le\alpha$ with fixed $0\le\alpha<1/2$, the coefficient is at most $1/[3(1-2\alpha)]+o(1)$ uniformly in $m$. The bound $\max_{x,v} r_x(v)\le\alpha n$ suffices for $\rho\le\alpha$. The positive-part estimate can still give contributions from sparse sheets when other sheets are concentrated. Both theorems hold on a common event.

**Proof.** Fix a vertex $v$ and a nonempty subset $U$ of its link vertices. The link edge count on $U$ is binomial with mean $\mu=p\binom{|U|}{2}$. At exponential parameter $\varepsilon$ its moment is bounded by $\exp(\mu(e^\varepsilon-1))$. Since $e^\varepsilon-1\le\varepsilon+\varepsilon^2$ for $0\le\varepsilon\le1$, the probability of exceeding $(1+\varepsilon)\mu+J_n|U|$ is at most $\exp(-\varepsilon J_n|U|)=n^{-4|U|}$. At size $u$ there are at most $n^{u+1}$ choices. The union bound over all positive sizes fails with probability $O(n^{-2})$. The empty set satisfies the estimate exactly. This and the events in Section 19 depend only on the same original Bernoulli draw.

For any edge set $S$, let $A_j$ be the number of present faces with $j$ edges in $S$. The incidence count $I(S)=A_1+2A_2+3A_3$ and the pair count $W(S)=A_2+3A_3$ satisfy $A_1=I(S)-2W(S)+3A_3$. Each pair in $W(S)$ has a center $v$ and contributes one edge to the link of $v$ induced on the $S$-neighbors of $v$. Therefore

$$
W(S)\le (1+\varepsilon)p\sum_v \binom{\deg_S(v)}2+2J_n|S|.
$$

Choose one ordering of each face. If exactly one of its edge labels moves $x$, the product moves $x$ because the other factors fix $x$ and have no other preimage of $x$. Each edge and its inverse have the same fixed sheets. For every $x$ the number of moved-sheet face tests is at least $A_1(S_x)$, so summing their nonnegative lower bounds gives the positive-part estimate. The link event was quantified over arbitrary subsets, which allows all gauges and all finite $m$.

Write $I=\sum_x I_x$. Dropping the positive parts gives $Z_X\ge I-dkC$. The degree event gives $I\ge (1-\varepsilon)dk$, hence $Z_X\ge [1-C/(1-\varepsilon)]I$. The identity comparison costs $I/(3Fm)$. The asymptotic bound uses $J_n/d=4\log(n)/d^{3/4}=o(1)$. If $r_x(v)\le\alpha n$, then $\binom{r_x(v)}2\le\alpha n r_x(v)/2$ and $\sum_v r_x(v)=2|S_x|$. This gives the sufficient condition.

In a gauge preserving a common partition, either theorem may be used on each invariant part that meets its hypotheses. For each part take the same-degree frame given there and assemble them as a disjoint union before undoing the gauge. Their comparison costs and defects average with weights given by the fractions of sheets in the parts. Singletons contribute zero.

## 21. Exact flexible sharpness and transitive sparse examples

**Proposition 21.1 (Exact flexible cost of a single transposition).** For every $X$ with $F>0$ and the descending measure, every inverse-compatible cochain satisfies $\delta_X(a)\le 3D_X(a)$. If exactly one edge $e$ of positive degree has a transposition label and every other edge has the identity label, then $D_X(a)=\delta_X(a)/3=2\deg_X(e)/(3mF)$. A bottom flip in the depth-$L$ tree action realizes this example for $m=2^L$, $L\ge1$. Its unsigned bad-face frequency is exactly $2^{L-1}\delta_X(a)$.

**Proof.** For a flat comparison of degree $N<m$, pad to $m$ with fixed sheets. This preserves flatness and can only increase agreement counts at the same denominator $m$. Now take $N\ge m$. On each oriented edge let $x_e$ be the fraction of the $m$ source inputs with a comparison disagreement. Reversing the edge interchanges the two coordinates of each agreement pair and preserves $x_e$. On any face, if all three comparisons along the source path are agreements, the flat target follows that path and returns its input. The source prefixes are bijections, so the fraction of moved source inputs is at most the sum of the three $x_e$. Thus $\delta_X\le3x$, where $x$ is the descending average of $x_e$. The exact target cost is $1-m/N+(m/N)x\ge x$. Taking the infimum over all flat targets proves the inequality. For the transposition, every present face through $e$ moves exactly two sheets and the identity comparison costs $\delta_X/3$. This realizes equality, and dividing the bad-face frequency $\deg_X(e)/F$ by the defect gives $m/2$.

**Corollary 21.2 (Transitive cochains with sparse sheets).** On the common event, Theorem 19.1 applies to the entire depth-$L$ binary tree action when $2^L\le B_n$, a depth cutoff $(1/4)\log_2 n-\log_2\log n+O(1)$. For each $1\le L\le\binom{n-1}{2}$ there is a cochain with full depth-$L$ tree automorphism group as based graph holonomy and $\rho\le2/n$. For every $n\ge4$ and prime $m$ there is a cochain with based graph holonomy $\mathrm{Sym}(m)$ in its natural action and $\rho\le2/n$. For the latter two families $D_X/\delta_X=1/3+o(1)$ as $n\to\infty$ uniformly over these choices.

**Proof.** The first claim is immediate from $h_t\le2^L$. More generally, if a gauge makes every edge move at most $B_n/3$ sheets, a product of three edge permutations can move at most $B_n$ sheets, since a sheet fixed by all three is fixed by the product. This permits much larger ambient degrees in the same sector.

For the tree construction, keep a root star trivial and assign the depth-$L$ flips at the prefixes $0^j$, $0\le j<L$, on distinct edges outside the star. A flip interchanges the children of the prefix while preserving their suffix coordinates. Rooted graph loops realize those generators. By induction, the earlier flips generate the depth-$j$ group, which acts transitively on length-$j$ prefixes and preserves suffixes. It conjugates the level-$j$ flip at $0^j$ to every such flip at level $j$. These generate the full depth-$L$ group. The root flip moves $m=2^L$ sheets and has a complete triangle with the star apex witnessing $b=m$. The number of sheets moved on at least $q$ edges is $m/2^{q-1}$ for $1\le q\le L$. Since distinct support edges share at most one endpoint, the wedge sum is at most $\sum_x\binom{|S_x|}{2}=m\sum_{q=2}^L(q-1)/2^{q-1}\le 2m$. As $k\ge m$, this gives $\rho\le2/n$.

For the symmetric construction, let $g=\binom{n-1}{2}$. Put $(1,2)$ on one off-star edge. Assign the remaining adjacent transpositions consecutively and cyclically among the other $g-1$ off-star edges, multiplying within each color. Each color consists of disjoint pairs because $g-1\ge2$. Each sheet moves on at most two edges and the wedge sum is at most $k/2$, so $\rho\le2/n$ as claimed. Every edge moves a fraction at most $2\max(1,\lceil(m-2)/(g-1)\rceil)/m$. The adjacent chain gives transitivity of the generated group. In the graph whose edges are the conjugates of $(1,2)$ by that group, transitivity makes the component sizes equal. They divide the prime $m$, and the graph has a nontrivial edge, so it is connected. Transpositions along edges of a connected graph generate the symmetric group. The based graph holonomy changes by a single conjugation under a vertex gauge, and its natural action is primitive, so there is no finer invariant partition of the sheets. This gives transitive cochains of unbounded degree at fixed $n$, with nonidentity holonomy moving as few as two sheets. For both constructions, the degree event and the positive coefficient in Theorem 20.1 give positive defect for large $n$. Apply its upper bound and Proposition 21.1 for the asymptotic ratio.

## 22. Scope and sources for the sparse-sheet estimates

Theorem 19.1 uses the complete-simplex anchoring estimate of Chapman–Lubotzky, Proposition 3.2, and the finite-family concentration and moved-position entropy of the bounded-sheet antecedent in Section 8. Meshulam's Proposition 3.1 is its discrete support counterpart. The two additions here are compression of the common active alphabet after anchoring and a weighted tail scaled by maximum complete-triangle movement. The full-group degree scale for the binary tree was already available from bounded-sheet repair. [Chapman–Lubotzky v3](https://arxiv.org/html/2311.06706v3) · [Meshulam](https://arxiv.org/html/1308.3769v1)

The singleton-face mechanism in Theorem 20.1 is shared with the small-support Smith and nonabelian arguments in Sections 10 and 16. Here it is applied sheet by sheet and the uniform link-subset bound controls the number of incident support pairs. The translation-block and wreath arguments in Sections 11 and 15 already use the disjoint-union average. This bound provides a separate sufficient condition for a single transitive action, with no ambient degree cutoff. The quotient reset in Section 15 instead has a factor $1+3c$ per successive stage. The integral, matrix and finite-image statements of the earlier sections use their own hypotheses. [Smith/random-gluing append](https://github.com/the-omega-institute/trureturing-source-theories/pull/193) · [Nonabelian append](https://github.com/the-omega-institute/trureturing-source-theories/pull/205)

The distance and sampling law are those of Chapman–Peled, Definition 2.2 and equation (2.10). The estimates cover the specified sectors of the middle range in their Remark 1.5. The typical stability rate for arbitrary cochains in that range, including unrestricted growing-depth wreath cochains, remains open here. Theorem 1.1 of Chapman–Peled concerns the unrestricted rate and has sufficient lower scale $\omega(n^{-9/4})$ at this density. [Chapman–Peled v2](https://arxiv.org/html/2509.21566v2)

The authored proof, independent audit and finite replay are provided with this append. The replay checks finite orientation, anchoring, incidence and example identities. The probability estimates and the comparison across all target degrees are proved in the text. [Proof](../chapman-peled-sparse-sheet-repair-20261202/proof.txt) · [Audit](../chapman-peled-sparse-sheet-repair-20261202/audit.txt) · [Replay](../chapman-peled-sparse-sheet-repair-20261202/replay.py)

## 追加锚（本行以下为增补区）


## 23. All-prime one-face obstruction with bounded occurrence

This batch returns to the original deterministic Smith–CSS mask of Sections 2–6. It retains its 94 physical edges and the original three edges of every named circle; the anchor tree is expanded for auxiliary circles. It adds one triangle on the original circle $x_j$, rather than puncturing the terminal disc. Fix a prime $p$, $k\ge2$ and $1\le j<k$, and put

$$
d=\lfloor\log_2p\rfloor,\quad g=d+\operatorname{popcount}(p)-1,\quad
r=3g-1,\quad M=kr,\quad L=M+23.
$$

Here $R_t=\mathbb Z/(p^t)$, and $G$ denotes the original physical mask with scalar gain $H$. The construction uses the binary-digit presentation of *Shared Edge Theta Smith Readouts*, Theorem 5, with occurrence-splitting equalities. It preserves the mixed mask words and the specified flat $A_5$ factor. The prime-three counts in Section 6 are not reused as all-prime counts. [Pinned digit presentation](https://github.com/the-omega-institute/trureturing-source-theories/blob/fd4722366d4e3e493c8d5f871b81bc42c405f810/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md) · [Full proof, Sections 1–3](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt)

**Theorem 23.1 (All-prime bounded-occurrence simplicial separation).** There is a connected pure simplicial complex $X$ and an absent triangle $f_j$ on the original three-edge circle $x_j$ such that $X^+=X\cup\{f_j\}$ has the same graph and

$$
H_1(X;\mathbb Z)=\mathbb Z/(p^k)[u],\qquad
[z]=p^{k-1}H(z)[u]\quad(z\in Z_1(G;\mathbb Z)),\qquad
H_1(X^+;\mathbb Z)=\mathbb Z/(p^j)[u].
$$

In the fundamental group $x_i=u^{p^i}$ and $u^{p^k}=1$. Every arithmetic generator has at most three arithmetic occurrences. The fixed mask contributes at most eighteen further occurrences of $x_{k-1}$. Before and after adding $f_j$, the actual graph degree is at most $66$, the number of incident triangles at a vertex is at most $92$, and the number at an edge is at most $22$, independently of $p,k$.

Write $F^+=|X^+(2)|$. One fixed $R_k$ character on the common graph, with $u\mapsto1$, reduces to translation cochains $\alpha_t$ on $p^t$ sheets for $1\le t\le k$. With uniform present-face measure and its actual descending edge measure $w(e)=\deg_{X^+}(e)/(3F^+)$, their defects are zero for $t\le j$ and exactly $1/F^+$ for $j<t\le k$. For every arbitrary flat permutation cochain $\beta$ on the same $p^t$ sheets, including arbitrary frames and monodromy, one has

$$
d_w(\alpha_t,\beta)\ge\frac{2Lr(t-j)}{3F^+}\qquad(j<t\le k).
$$

The full based rim lengths $\ell_w$ give the exact count and bounds

$$
\begin{aligned}
F^+&=1+2(98+4M)L+\sum_w(3\ell_w-2),\\
2(98+4M)L&<F^+\le17M^2+534M-108r+12180\le90(M+2)L.
\end{aligned}
$$

In particular $j=1,t=k$ gives $d_w(\alpha_k,\beta)\ge1/405$ uniformly over all primes and $k\ge2$, while the defect tends to zero when $k\log p\to\infty$. Every same-sheet linear repair coefficient is at least $2Lr(k-1)/3$ in this specialization. The local qudit dimension is allowed to grow; this is not a fixed-dimension family.

**Proof.** A positive binary program for $x^p$ uses $g$ additions. Split all its $3g$ input/output occurrences into distinct port circles. There are $g+1$ semantic symbols, so linking equal ports by paths uses $2g-1$ equality relators. Keep an endpoint input port as the original $x$ and the unique final output as the original $y$. The stage has $r=3g-1$ relators and $r-1$ fresh circles. Every port occurs once in a gate and at most twice in equalities. The designated input has two occurrences, and the final output one, giving at most three across consecutive stages. Each gate now uses three distinct circles. Eliminating equalities and then successive outputs gives exactly $y=x^p$ in every group: all intermediate values are powers of the same input, without a commutativity assumption. Conversely these powers uniquely solve the auxiliary relations. For $p=2$ the stage is $xcy^{-1},xc^{-1}$, so $r=2$.

There are $M+1$ circles $c_q$, ordered along the expanded anchor path, with $x_i$ at position $ir$. For stage $i$, the $r$ circles at positions $(i-1)r\le q<ir$ represent $u^{a_qp^{i-1}}$ with $1\le a_q<p$. Their valuations are exactly $i-1$ by primality. The final output is excluded from this block. The unchanged mixed words are $(sv)^2s^{-3}x_{k-1}^{-1}$ and $s^3v^{-5}x_{k-1}^2$, with eight and ten occurrences. Their abelian matrix on $s,v$ has determinant $-1$. Its unit pivots and the other fifteen mask words give the displayed mask image and leave only the terminal relation $p^k[u]=0$. Filling $x_j$ replaces this quotient by $\mathbb Z/(p^j)$.

The bottom graph has $98+4M$ edges and maximum degree eight. Use its triangulated cylinder through levels $0,\ldots,L$, retaining the full based excursions of length $\lambda_q=2q+5$. Attach the mixed discs at heights six and seven, the other mask discs at heights eight through twenty-two, the $M$ arithmetic discs at heights twenty-three through $M+22$, and the terminal disc at height $L$. Each height has at most one word disc. The private inner polygon, two strip triangles per rim edge and alternating ears of Section 2 give exactly $3\ell_w-2$ distinct simplices. Private vertices prevent collapse or duplicate simplices even when the outer rim revisits an edge. Every edge has a coface. At level zero the triangle $f_j$ is absent and its addition changes neither vertices nor edges.

An interior cylinder vertex has at most $26$ neighbors and $32$ triangle incidences. A word has at most ten generator excursions; each visits any vertex or edge at most twice. Thus a word disc adds at most forty neighbors and sixty triangle incidences at a rim vertex, and at most twenty cofaces at a rim edge. The two cylinder cofaces give the edge bound $22$. Private vertices have degree and triangle incidence at most six. The added triangle lies at a disc-free end level, so the same global bounds apply. The arithmetic rim lengths sum to at most $3M^2+14M$. Adding all mask and terminal words gives $\sum_w\ell_w\le3M^2+52M-36r+2569$. There are $M+18$ words. Substitution proves the polynomial bound; its difference from $90(M+2)L$ is $73M^2+1716M+108r-8040\ge208$.

Tree normalization realizes the character on actual edges. All old faces have zero sum, and the new face has sum $p^j$ modulo $p^t$. A nonzero translation moves every sheet, giving the exact defect. For $i=j+1,\ldots,t$, all $r$ stage-$i$ circles are killed in $\pi_1(X^+)$, but their source translations are nonzero. Every cylinder-level copy therefore has total normalized edge discrepancy at least one against any flat target, by the bi-invariant Hamming triangle inequality. These $r(t-j)(L+1)$ three-edge copies are edge-disjoint. Their actual cylinder incidences at successive levels are $1,2,\ldots,2,1$, summing to $2L$. Extra disc incidences are nonnegative. Weighting by $\deg(e)/(3F^+)$ proves the asserted bound. At $j=1,t=k$ it is at least $r(k-1)/(135(kr+2))\ge1/405$, since $r(2k-3)\ge2$. This charges auxiliary circles as well as original ones; discarding them would introduce an unnecessary logarithmic loss. [Full proof, Sections 2–6](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt)

The full-cylinder construction has $F^+=\Theta((k\log p)^2)$: both its graph size and its one-word-per-height length are $\Theta(k\log p)$. A positive binary program requires at least $\lceil\log_2p\rceil$ additions, since each addition at most doubles the largest exponent. These size statements concern the stated encoding and realization, not all possible realizations. The earlier unsplit binary-prefix construction already has bounded simplex degrees because different words occupy different heights; equality chains strengthen presentation occurrence control. Counting its proper-prefix circles also removes the apparent logarithmic distance loss. No composite-base version follows automatically, since proper intermediate coefficients need not be units.

## 24. Exact prime-power CSS threshold and the lifting scope

**Theorem 24.1 (Composite-ring code and the original supports).** For every $t\ge1$, put a $p^t$-level qudit on each actual edge, use vertex coboundaries as $X$ checks and signed face boundaries as $Z$ checks. The joint $+1$ code dimensions before and after adding $f_j$ are respectively $p^{\min(k,t)}$ and $p^{\min(j,t)}$. The original three-edge cycle $c_j$ supports a $Z$ logical of exact order

$$
p^{\max(0,\min(k,t)-j)}
$$

before addition and is itself a face check afterward. Erasure of those three original edges is correctable before addition exactly when $t\le j$, and after addition for every $t\ge1$. Erasure of the original 94 mask edges is correctable before addition exactly when $t\le k-1$, and after addition for every $t\ge1$. Vertex checks have support at most $66$, face checks support three, and each qudit meets two vertex checks and at most twenty-two face checks.

**Proof.** The chain identity gives commutation. Integral cycle coordinates and the same unit eliminations give $H_1(X;R_t)=\mathbb Z/(p^{\min(k,t)})$ and $H_1(X^+;R_t)=\mathbb Z/(p^{\min(j,t)})$. The code basis is indexed by cycles modulo boundaries, so its dimension is the order of this module, without a composite-ring vector-space rank argument. The class of $c_j$ is $p^j[u]$, giving its exact order. For $t\le k$ the character $u\mapsto1$ has commutation phase $\exp(2\pi i p^j/p^t)$. For $t>k$ use $u\mapsto p^{t-k}$; its phase has order $p^{k-j}$. The invalid assignment $u\mapsto1$ is not used beyond $t=k$.

Every cycle supported on the three edges is a multiple of $c_j$. Every cocycle supported there vanishes on the edge-disjoint $u$ circle, which generates ambient homology, and hence on every graph cycle. On a connected graph such a cochain is a vertex coboundary over any coefficient ring. For the mask, modular graph cycles lift to integral cycles, whose images are exactly $p^{k-1}H(z)[u]$; a gain-one connector witnesses nonvanishing whenever $t\ge k$. Supported cocycles again vanish on $u$ and are coboundaries. After addition both erased cycle images vanish. Thus both supported $X$ and $Z$ centralizers are stabilizers precisely at the stated thresholds. Other supported Paulis have zero code compression, while centralizing Paulis have scalar compression precisely in these cases. Since supported Paulis span the erased operator algebra, this proves exact correctability, including composite moduli. At $t>j$ the pre-addition Pauli distance is at most three; the Hamming repair obstruction does not assert large code distance. [Full proof, Section 7](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt)

**Proposition 24.2 (Reduction-compatible additive lifting only).** For $1\le t\le k$, the flat field character $a_1(u)=1$ on $X^+$ lifts under reduction $R_t\to\mathbb F_p$ to flat additive translation labels, allowing vertex gauges, exactly when $t\le j$. This does not preclude a flat permutation lift over quotient sheet sets.

**Proof.** The reduction $\operatorname{Ann}_{R_t}(p^j)\to\mathbb F_p$ is onto for $t\le j$ and zero for $t>j$. Indeed the annihilator in the latter case consists of multiples of $p^{t-j}$. Gauges preserve cycle evaluations. But identifying the sheet set with $\mathbb F_p\times[p^{t-1}]$ lets the flat $a_1$ act on the first coordinate and fix the second. This gives a flat permutation lift respecting the quotient to $\mathbb F_p$, whose labels are not cyclic translations on $R_t$. Embedding $R_t$ into $R_k$ by $r\mapsto p^{k-t}r$ also preserves fixed-point-free movement and the Hamming bound on a common sheet count, but is not a reduction-compatible lift. Multiplying the original character by $p^{h_0}$ instead gives a chosen distant lift of the identity field frame when $t>j+h_0$; the identity itself remains a flat additive lift of that frame. [Full proof, Sections 4–5](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt)

**Proposition 24.3 (Separate binary extension of the physical cap).** The original physical scalar problem retains exact adaptive hard cap $55$ for $H$, $p^{k-1}H$ and their zero tests, with four static substitutions and each coordinate queried at most once. For odd $p$ this is the pinned Theorem 7.1 of *Shared Edge Theta Smith Readouts*. For $p=2,k\ge2$ it is a separate extension of that proof. Before addition at modulus $p^k$ the ambient mask-class target has the same cap. After addition that class target is zero and has query cost zero; the physical scalar $H$ still has cap $55$. A zero ambient class at smaller moduli is likewise not an exact-cap-$55$ target.

**Proof.** The policy's screen, reservations, circulation support and local budgets use addition/subtraction, incidence coefficients $\pm1$, equality tests and discrepancy counts. Recovery divides only by these units. The local potential verifier branches only when differences of forced forms have already been witnessed nonzero by actual disequalities; it never treats formally different expressions as distinct values. Free-component equations have unit coefficients. Thus torsion collisions, including characteristic two, remove possible reply branches without invalidating the policy or its cap. The sharp lower witnesses have gain $\pm1$, not $\pm2$: they compare a gain-one path with a gain-zero path, while the alternative equal-gain circuit has gain $1-1=0$. Their scaled gain $2^{k-1}$ is nonzero in $R_k$. The same lower adversary and upper policy therefore apply at $p=2$. This is a coefficient-group proof extension, not a claim that the pinned odd-prime statement or the finite simplicial replay already certified it. [Pinned cap theorem](https://github.com/the-omega-institute/trureturing-source-theories/blob/fd4722366d4e3e493c8d5f871b81bc42c405f810/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md) · [Full proof, Section 8](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt)

## 25. Exact A5 blindness and the sharp product-action supplement

**Theorem 25.1 (Identical pure transports and a minimal faithful transitive display).** On the same unchanged graph, $\operatorname{Flat}_{A_5}(X)=\operatorname{Flat}_{A_5}(X^+)$ as actual cochain sets, also after vertex gauge or passage to representations modulo conjugacy. Consequently any collection of Wilson readouts depending only on those transports cannot detect the change of the three-edge CSS erasure threshold. This assertion does not cover a dynamics or observation supplied with the face list or CSS checks separately.

For $1\le t\le k$, the product group $A_5\times R_t$ has a surjective flat pre-addition representation and a faithful transitive action on $5p^t$ sheets in which the added face has holonomy $(1,p^j)$. Its defect is zero for $t\le j$ and exactly $1/F^+$ for $j<t\le k$; its cyclic phase then has order $p^{t-j}$. For the bounded-occurrence geometry of Theorem 23.1, the same descending-weight bound $2Lr(t-j)/(3F^+)$ holds against every flat same-sheet permutation target. Among faithful transitive actions of this product group, the minimum degree is exactly $5p^t$. The first detecting modulus is $t=j+1$, giving the sharp minimum $5p^{j+1}$ within that class. Cyclic-only detection uses $p^{j+1}$ sheets; no unrestricted detector minimum is claimed.

**Proof.** Every $A_5$ image of $u$ has order dividing $p^k$. The only nonidentity element orders in $A_5$ are $2,3,5$, so this order divides $p$ and $x_j=u^{p^j}$ maps to identity. The added relation is thus already satisfied in every such representation. Its conjugate is the new triangle holonomy in every set of vertex frames, proving equality of actual flat edge-label sets.

Choose the original mask generators $S=(135)$ and $V=S^{-1}(12)(34)$ of orders three and five, with $SV$ of order two. Put $m=p^{k-1}$ in $R_t$ and assign

$$
u\longmapsto(1,1),\quad s\longmapsto(S,m),\quad
v\longmapsto(V,m),\quad\gamma_a\longmapsto(1,a_am),\qquad a_a=H(\gamma_a).
$$

All circuit ports take the corresponding powers of $(1,1)$. The two mixed words close by the orders of $S,V,SV$ and their cyclic sums $(-1+2-1)m=0$ and $(3-5+2)m=0$. All other mask words close, and the terminal relation holds since $t\le k$. Cancelling the cyclic components of $s,v$ leaves the generating pair $(S,0),(V,0)$, while $u$ supplies the full cyclic factor. Thus the representation is onto. Its Cartesian action on $\{1,\ldots,5\}\times R_t$ is faithful and transitive, and every nonzero central translation moves all sheets. Spanning-tree normalization realizes actual flat transports before addition. The new face has holonomy $(1,p^j)$. Every selected killed auxiliary circle in Theorem 23.1 still has nonzero central source translation and identity target holonomy. Its exact Hamming charge and cylinder incidences are unchanged, proving the stated bound with this circuit's own $L,r,F^+$.

For minimality write a faithful transitive action as $(A_5\times R_t)/K$. Centrality and core-freeness imply $K\cap R_t=1$, so projection embeds $K$ into $A_5$. If its projection were all of $A_5$, then $K$ would be the graph of a homomorphism $A_5\to R_t$. Since $A_5$ is perfect this homomorphism is trivial, forcing the normal $A_5$ factor into the core, a contradiction. Every proper subgroup of $A_5$ has index at least five: a smaller index would inject the simple group of order sixty into a symmetric group of degree at most four. Hence $|K|\le12$ and the index is at least $5p^t$. The Cartesian action attains it. For $t>k$, a valid cyclic character is $u\mapsto p^{t-k}$, with phase order $p^{k-j}$ and cyclic image only $C_{p^k}$; the displayed surjection onto $A_5\times R_t$ is restricted to $t\le k$. [Product-action proof](../smith-arbitrary-prime-bounded-degree-20261202/nonabelian-css-supplement.txt) · [Independent review and scope qualifications](../smith-arbitrary-prime-bounded-degree-20261202/nonabelian-css-audit.txt)

## 26. Transfer limits, sources and finite evidence for this batch

The deterministic construction does not settle the random-model problem in Section 22. For its explicit cylinder diagonal choice an empty-height private degree-two circle vertex has link $C_6$, whose second normalized-adjacency eigenvalue is exactly $1/2$. It fails the strict link hypothesis $\lambda<1/2$ used in the spectral argument of Section 12. Bounded simplex degrees, the retained $A_5$ factor and field-level erasure correctability do not supply a spectral or extension bridge.

A metric transfer to a larger pure complex $Z$ is valid if the selected circles and cylinder incidences survive, their killing relations remain, and the source extends without new defective faces. Then $\delta_Z=1/|Z(2)|$ and $d_{w_Z}\ge2Lr(t-j)/(3|Z(2)|)$, preserving the ratio. A positive absolute distance additionally requires bounded face dilution. Source extension is a genuine condition, in the additive case membership in the image of restriction from $H^1(Z-f_j;R_t)$. Exact CSS erasure transfer needs both zero ambient image of erased cycles and triviality modulo coboundaries of cocycles supported on the erasure; checking only the first half is insufficient. [Full proof, Section 9](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt)

On the single random integral event of Theorem 10.1, every deletion of fewer than the minimum edge degree has zero integral cycle quotient. Thus all additive flat cochains, for every abelian coefficient group simultaneously, are vertex coboundaries and stay flat on added triangles. This excludes the present additive puncture detector for every prime and prime power, even selected after sampling. At the complete minimum-star exception the quotient is free of rank one; a translation defect supported on at most that many faces is gauge-supported on the isolated edge and has exact repair cost $\delta/3$. This does not decide nonabelian detection with trivial abelianization or arbitrary permutation repair beyond that range. The terminal-puncture odd-order and coprime-cycle bounds of the earlier sections do not transfer merely from the product action above.

The pinned inputs are *Shared Edge Theta Smith Readouts*, Theorems 5 and 7.1, at `fd4722366d4e3e493c8d5f871b81bc42c405f810`; its connector Section 9 at `1fb1eb6a913e3abc5346d7ce6633860e3d23cfff`; this volume's genuine cylinder/disc realization at `0eb2cdf737808d87d55a73e343caeb00c5366ae0`; and its random integral deletion theorem at `728159588d58543fde440cb4903485d53f63728d`. The batch combines the all-prime bounded-occurrence proof with the closely linked nonabelian/CSS supplement. The independent reviews endorse the stated results while requiring the modulus, additive-lifting and faithful-transitive-action qualifications retained here. No literature-wide novelty or Lean/kernel verification is claimed.

The companion [full proof](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt) is preserved byte-for-byte, SHA-256 `32390c7d893e0236e82ed3c799cd402d27ad3c57e5e1630557aa12f33a9d6c30`. The [independent audit](../smith-arbitrary-prime-bounded-degree-20261202/audit.txt), [nonabelian supplement](../smith-arbitrary-prime-bounded-degree-20261202/nonabelian-css-supplement.txt) and [its audit](../smith-arbitrary-prime-bounded-degree-20261202/nonabelian-css-audit.txt) accompany it. Running `/opt/homebrew/bin/python3.12 -I -B replay.py` in the companion directory reproduces [result.json](../smith-arbitrary-prime-bounded-degree-20261202/result.json) for $(p,k)=(2,2),(3,3),(5,3),(17,2),(257,2)$. The [replay](../smith-arbitrary-prime-bounded-degree-20261202/replay.py) constructs actual simplices, checks circuit exponents, old face sums, the unique new-face defect, counts, descending incidence charges and the six-cycle link. The observed local maxima are $38,54,12$; the uniform theorem uses $66,92,22$. These finite checks support the general proof and do not certify the scalar adaptive policy anew. Formalization and freezing remain outstanding in the main repository.

## 追加锚（本行以下为增补区）

## 27. Repair of growing-depth hierarchical actions

Use Chapman–Peled v2's moved-fraction defect $\delta$, descending edge measure and flexible comparison metric. We first give a deterministic estimate with output on the original sheets. It improves the wreath step of Theorem 15.2 by counting the original quotient path on each face. [Chapman–Peled v2, Definition 2.2 and Remark 1.5](https://arxiv.org/html/2509.21566v2)

**Theorem 27.1 (Wreath repair with the original quotient path).** Suppose the block action $Q$ and equal-sized fibre action $H$ admit same-sheet frame repair constants $c_Q\ge1/3$ and $c_H$, measured using their respective moved-fraction defects with the descending weights. Then their wreath action admits a same-sheet frame in the action at cost at most
$$
\left[c_Q+\frac{1+3c_Q}{2}c_H\right]\delta .
$$
The same bound holds for the flexible metric.

Repair the quotient by a frame and lift its vertex gauge to the total action. In these coordinates the repaired block map is identity on each edge, at weighted cost $D_Q\le c_Q\delta_Q$, with $\delta_Q$ the block defect. Reset each old block permutation to identity and retain its source-block fibre maps in one orientation. Use inverse maps in the opposite orientation. The reset costs precisely $D_Q$ because the old and new maps agree on fixed blocks and every sheet in a moved block changes its output block.

On each oriented triangle follow the original block path from a uniformly chosen starting block. Let $L$ count steps at which the edge moves the block it receives. Write $E=\{L\ge1\}$ and $B=\{\text{the old product moves the starting block}\}$. If $L=0$, the reset follows the same path with the same fibre product. If $L=1$, the old product moves the starting block since the two other steps fix their received blocks. Thus $B\subseteq E$ and $2\Pr(E)\le\mathbb E[L]+\Pr(B)$. Each old prefix preserves uniform measure on blocks, so averaging over faces gives $\mathbb E[L]=3D_Q$ and $\Pr(B)=\delta_Q$. On $B$ the original full action moves every sheet of the starting block. On $E$ the reset moves at most its whole fibre. The reset defect therefore satisfies
$$
\delta_{\rm fibre}\le\delta-\delta_Q+\Pr(E)
\le\delta+(3D_Q-\delta_Q)/2 .
$$
Repair the fibres individually and assemble their frames. The total cost is at most $D_Q+c_H\delta_{\rm fibre}$. Substitute $D_Q\le c_Q\delta_Q$ and use $\delta_Q\le\delta$ together with $c_Q\ge1/3$. The frame stays in the wreath action because the lifted quotient gauge and all fibre gauges belong to it.

The edit inequality is attained for a fixed comparison frame on one triangle with four blocks of two sheets each. Along its cyclic orientations take block permutations $(0\,1),(0\,1),(2\,3)$. Make the first fibre map flip only on source block $0$, the second flip only on source block $1$, and the third flip on blocks $2,3$. The old products on blocks $0,1$ return their sheets. The latter two blocks move every sheet. Thus $\delta=\delta_Q=1/2$. Against the identity block frame $D_Q=1/2$. The reset flips every fibre, giving $\delta_{\rm fibre}=1$ and equality in the edit inequality. Global optimality after selecting a comparison frame remains a separate question.

**Corollary 27.2 (Quantitative growth of tree depth).** Let $X=Y(n,n^{-3/4})$ have the original independent face law, and set $d=n^{1/4}$. On the same high-probability event as Theorem 19.1, let $K=\lfloor\log_2(d/(\log n)^3)\rfloor$. For all sufficiently large $n$, every cochain of the binary tree action of depth $L\ge1$ admits a same-sheet frame within the tree action with cost at most $C_{\lceil L/K\rceil}\delta$, where
$$
c_n=\frac{1+d^{-1/4}}{1-8/\log n},\qquad
C_b=c_n\sum_{j=0}^{b-1}\left(\frac{1+3c_n}{2}\right)^j .
$$
The estimate is simultaneous over all depths on that event. If $L=O(\log n)$ the factor is bounded. If $L\le a(\log n)^2$ then $C_{\lceil L/K\rceil}\le n^{4a(\log 2)^2+o(1)}$. In particular, for $a<9/[16(\log 2)^2]$ the lower stability scale of this restricted action is $\omega(n^{-9/4})$.

Split the levels into groups of size at most $K$, starting from the root. Each group acts on at most $d/(\log n)^3$ points, so its maximum complete triangle movement count is below the cutoff in Theorem 19.1. That theorem's anchored gauge uses products and inverses of edge labels and stays within the group of the action. It gives constant at most $c_n$ for each group, simultaneously. The full tree action is an iterated wreath action on these groups. Apply Theorem 27.1 from the lowest remaining group upward. The recurrence $C_b=c_n+(1+3c_n)C_{b-1}/2$ gives the finite formula. The same bound applies to homogeneous layered trees with each group's product of branching widths at most $d/(\log n)^3$. The exponent follows from $K\sim \log n/(4\log 2)$ and $(1+3c_n)/2=2+O(1/\log n)$.

At this density, $\omega(n^{-9/4})$ is the scale in the hypothesis of Chapman–Peled's Theorem 1.1. Their hypothesis quantifies over arbitrary finite permutation cochains, and the unrestricted intermediate-density question remains open. [Chapman–Peled v2, Theorem 1.1](https://arxiv.org/html/2509.21566v2)

## 追加锚（本行以下为增补区）

## 28. Nonuniform hierarchies and a refined depth bound

**Theorem 28.1 (One root for invariant weighted blocks).** Work on the event of Theorems 15.1 and 19.1 for the original $X=Y(n,n^{-3/4})$. Put $d=n^{1/4}$, $M=\lfloor d/(\log n)^3\rfloor$, $c=(1+d^{-1/4})/(1-8/\log n)$ and $A=(1+3c)/2$. Let $Q$ act on a finite block alphabet with invariant positive weights summing to one. If every orbit has size at most $M$, its cochains admit $Q$-valued frame repair with cost at most $c$ times the weighted defect. For an individual cochain it suffices that its complete-triangle moved count on each orbit be at most $M$.

Apply the sampling inequality of Theorem 19.1 separately to each orbit. The weights are uniform within each orbit, so summing with the per-atom weights gives $Z\ge(1-8/\log n)pH$, where $H$ and $Z$ are the full and sampled counts of weighted triangle movements, respectively. Average over root gauges that make one root star trivial. The average weighted support is $3H/n$, since every complete triangle contributes once at each root in it. Choose one root attaining at most this average. The degree bound from Theorem 19.1 gives descending cost at most $(1+d^{-1/4})pH/F$, hence at most $cZ/F$. This single root uses the whole $Q$-valued labels, so correlated movements on different orbits are retained. The argument runs on one event uniformly over all invariant weights and all finite orbit decompositions.

**Corollary 28.2 (Unequal fibres, colored trees and terminal cyclic actions).** Let a full finite colored rooted tree action be cut into a hierarchy with at most $r$ cuts along each route and orbit size at most $M$ at every cut. Its cochains admit same-sheet frames inside that action with cost at most
$$
C_r\,\delta,\qquad C_r=c(A^r-1)/(A-1).
$$
One can replace terminal singletons by independent regular cyclic actions of arbitrary orders constant within each type. In this case use $C_r+A^r(1+d^{-1/4})/(1-d^{-1/4})$.

For a cut, its induced action sends blocks only to blocks with isomorphic lower colored rooted trees. Fix one identification of each lower subtree with a representative of its type. These identifications lift the block permutations by maps through the representative and compose exactly, and the kernel fixing the cut is the product of the independent lower automorphism groups. Use each block's proportion of physical leaves for its weight. The original quotient prefixes preserve these weights. The path argument for Theorem 27.1 gives the same incidence and defect bounds with those weights, and independent fibre repairs average with them. Apply Theorem 28.1 at each cut and iterate $C_r=c+A C_{r-1}$ with singleton constant zero. For a regular cyclic terminal action, every nonidentity permutation moves every sheet. The abelian bound of Theorem 15.1 therefore gives constant $(1+d^{-1/4})/(1-d^{-1/4})$ for all cyclic orders simultaneously. Iteration gives the displayed terminal correction. The independent fibre actions, lifted quotient gauges and assembled frame all act on the original sheets.

At a frontier vertex the quotient orbit size is the product along its root path of the multiplicity of the selected child's colored subtree type at each parent. An automorphism can send that child to any of its isomorphic siblings, and independent lower automorphisms give every continuation at each choice. Distinct child choices yield disjoint images. The formula also applies to the truncated upper tree when lower types are marked as colors. Thus a bound $B$ on each multiplicity of equal child types gives orbit size at most $B^k$ in a group of $k$ consecutive levels, even with arbitrarily many inequivalent children. Using $k=\lfloor\log(d/(\log n)^3)/\log B\rfloor$ gives at most $\lceil L/k\rceil$ cuts for height $L$. Theorems 15.1 and 19.1 hold on the same original complex, so the full integral row span and the prime-alphabet CSS rank of §17 also hold there.

**Proposition 28.3 (The logarithmic depth correction for the certified rate).** For binary depth $L=\lfloor a(\log_2 n)^2\rfloor$ with fixed $a>0$, use $k=\lfloor\log_2(d/(\log n)^3)\rfloor$ and $r=\lceil L/k\rceil$. Then the upper bound $C_r$ is $\Theta_a(n^{4a}(\log n)^{48a})$. It is $o(n^{9/4})$ exactly in the depth regimes in which $r\log A-(9/4)\log n\to-\infty$. The real-valued depth at which the two logarithms balance is
$$
\frac{k(9/4)\log n}{\log A}
=\frac9{16}(\log_2 n)^2-\frac{27}{4}(\log_2 n)(\log_2\log n)+O(\log n).
$$
Subtracting a diverging number of groups from this exact real-valued boundary gives a sufficient margin for little-oh. The estimate describes the certified bound for the restricted family. The unrestricted intermediate-density problem remains open. [Chapman–Peled v2, Theorem 1.1 and Remark 1.5](https://arxiv.org/html/2509.21566v2)

Write $t=\log n$. Then $k=(t/4-3\log t)/\log2+O(1)$, $A=2+12/t+O(t^{-2})$ and $\log A=\log2+6/t+O(t^{-2})$. For the specified $L$, division gives $r=4at/\log2+48a\log t/\log2+O_a(1)$. Since $\log C_r=r\log A+O(1)$, both the power and logarithmic factor follow. Expanding the exact balance with the same estimates gives the displayed depth.

## 追加锚（本行以下为增补区）

## 29. Exact hierarchical representations after face deletion

**Theorem 29.1 (Hierarchical targets and the isolated edge).** Work on the event and in the deletion range of Theorems 16.2 and 17.1. Let $G_D=\pi_1(X-D)$. Take any finite colored rooted tree in which each type of isomorphic rooted colored child subtree has multiplicity at most $r_1+1$ at each vertex. Its height, number of types and number of leaves may be arbitrary. Its full action can also have independent finite abelian terminal actions of arbitrary orders, constant within each type. For every homomorphism from $G_D$ to this action or one of its subgroups, the image is trivial except at a full minimum-degree edge star. At that exception each homomorphism factors through signed traversal of the isolated edge onto $\mathbb Z$. Every element of the target is an attainable image of that generator.

For a group admitting only trivial representations into $\mathrm{GL}_{r}(\mathbb Q)$ for $r\le r_1$, each permutation image on at most $r_1+1$ points is trivial. Indeed the permutation representation on $q$ points fixes the constants and is faithful on their complement, of dimension $q-1$. In a colored tree, the action on each root-child type is such a permutation image. When all these images are trivial, the homomorphism takes values in the product of the automorphism groups of the lower trees. Induction gives the same conclusion at every vertex. If the source has trivial integral abelianization, every terminal abelian image is trivial. This argument applies to a subgroup by composing with its inclusion into the full action.

Theorems 16.2 and 17.1 supply the two hypotheses for each nonexceptional deletion. At an exceptional full star, remove the open isolated edge $e$ and denote the remaining complex by $Y_0$. The remaining skeleton is connected, since it omits one edge from a complete graph on at least three vertices. In a spanning-tree presentation avoiding $e$, the generator for $e$ is free from the other generators' relations. Thus $\pi_1(X-D)=\pi_1(Y_0)*\mathbb Z$, with signed traversal projection onto the second factor. Every low-rank rational representation of $\pi_1(Y_0)$ extends by the identity on the free generator. Theorem 16.2 forces this extension to factor through traversal, so its restriction is trivial. Theorem 17.1 says the retained integral rows span exactly the cycles with coefficient zero on $e$. After deleting $e$ these are all cycles in $Y_0$, which gives trivial integral abelianization there. Apply the tree argument to $\pi_1(Y_0)$, then use the free product to obtain exactly the claimed factorization.

For example, the full $5$-ary tree actions at unrestricted heights are included when $r_1\ge4$. The first level already contains $A_5$, and both their group order and natural permutation degree grow without bound. This extends exact representation exclusion on the same deleted complexes whose retained integral lattice decides the prime-alphabet CSS rank in Theorem 17.1. The unrestricted cocycle stability hypothesis still ranges over arbitrary finite permutation cochains. [Chapman–Peled v2, Theorem 1.1 and Remark 1.5](https://arxiv.org/html/2509.21566v2)

## 追加锚（本行以下为增补区）

## 30. Torsion logical flux from one scalar heat return

This section keeps exactly the occurrence-split scalar complex of Theorem 23.1. It gives a uniform test over **all** flat finite-dimensional unitary connections on that complex, then attains the cyclic supplement of Theorem 25.1 in minimum unitary dimension three. The heat experiment observes an unknown connection; an oriented Wilson experiment on an unknown cycle is a separate readout contract.

### 30.1. The unchanged simplices and their logical pairing

Fix a prime $p$, $k\ge2$ and $1\le j<k$. Put
$g=\lfloor\log_2p\rfloor+\operatorname{popcount}(p)-1$, $r=3g-1$, $M=kr$ and $L=M+23$. The bottom graph $\Gamma$ is the original $94$-edge mask $G$, its private anchor path, and $M+1$ unfilled three-edge circles $c_q$, with $x_i=c_{ir}$ and $u=x_0$. Use its original triangulated cylinder through levels $0,\ldots,L$ and its private strip-and-ear word discs. The first disc is at height six. Fix either private vertex $o$ of the **original** bottom circle $x_j$ as the heat port. No edge, subdivision, auxiliary complex or disc is added for the experiment.

Theorem 23.1 and its proof give, on these literal simplices,

$$
H_1(X;\mathbb Z)=\mathbb Z/p^k[u],\quad
 i_*[z]=p^{k-1}H(z)[u]\ (z\in Z_1(G;\mathbb Z)),\quad
x_i=u^{p^i},\quad u^{p^k}=1\text{ in }\pi_1(X).
\tag{30.1}
$$

The graph degree, vertex-triangle incidence and edge-triangle incidence are bounded by $66,92,22$, respectively, before and after filling the missing face $f_j$ bounded by $x_j$. These are the bounds of Theorem 23.1, not the prime-three counts of Section 6: a cylinder vertex contributes at most $26$ neighbors and $32$ triangles, a word disc at most $40$ neighbors and $60$ triangles, and a horizontal rim edge at most $2+20$ cofaces. See the [full bounded-occurrence proof](../smith-arbitrary-prime-bounded-degree-20261202/proof.txt), Sections 2–4. Theorem 25.1 supplies the prescribed surjective flat $A_5$ factor $P$, with $P(u)=P(x_i)=I$, and the actual additive character $u\mapsto1$ in $\mathbb Z/p^k$. For every unitary cochain on the common graph,

$$
U\in\operatorname{Flat}(X),\quad \operatorname{Hol}_U(x_j)=I
\quad\Longleftrightarrow\quad U\in\operatorname{Flat}(X^+),
\qquad X^+=X\cup\{f_j\}.
\tag{30.2}
$$

Thus $X^+$ describes the zero-flux sector; the heat test below runs entirely on $X$.

For $q=p^t$, $t\ge1$, set $h=\min(k,t)$. Universal coefficients give $H_1(X;\mathbb Z/q)=B:=\mathbb Z/p^h[u]$. Choose an actual additive cocycle $a_t$ with $a_t(u)=p^{t-h}\pmod{p^t}$ by integrating a homology character on a spanning tree. With $X(a)|x\rangle=|x+a\rangle$ and $Z(z)|x\rangle=e^{2\pi i\langle z,x\rangle/q}|x\rangle$, a cycle $z$ and this cocycle give logical centralizers satisfying

$$
Z(z)X(a_t)=W_{a_t}(z)X(a_t)Z(z),\qquad
W_{a_t}(z)=e^{2\pi i\langle a_t,z\rangle/p^t}.
\tag{30.3}
$$

Here $W$ is the actual oriented product of edge phases $e^{2\pi i a_t(e)/p^t}$, including the signed multiplicities of $z$. Flatness makes it invariant under triangle boundaries. In particular

$$
W_{a_t}(x_j)=e^{2\pi i p^j/p^h},\qquad
W_{a_t}(i(z))=e^{2\pi i p^{k-1}H(z)/p^h}.
\tag{30.4}
$$

For $t>k$ the scaling $p^{t-k}$ is essential: $u\mapsto1$ in $\mathbb Z/p^t$ would violate the terminal relation. Theorem 24.1 gives the circle logical order $p^{\max(0,h-j)}$ and its exact erasure threshold $t\le j$, and gives the original mask threshold $t<k$. Both erasures are correctable for every $t$ after filling. Its proof checks both the supported cycle quotient and supported cocycles modulo coboundaries; no erasure conclusion here relies on the cycle quotient alone.

**Proposition 30.1 (Exact cyclic conductor criterion).** For $0\le j<h$, let $S_j=p^jB$. For any finite family of characters of $B$, let $p^{a_\ell}$ be their exact orders and $A=\max_\ell a_\ell$, with $A=0$ for an empty family. Their joint readings distinguish $p^j[u]$ from zero exactly when $A>j$. They recover every element of $S_j$, or correctly test zero on every element of $S_j$, exactly when $A=h$.

*Proof.* A character of order $p^a$ has kernel $p^aB$. The joint kernel intersects $S_j$ in $p^{\max(A,j)}B$. It contains the specified generator exactly when $A\le j$, and is zero exactly when $A=h$. Otherwise zero and a nonzero supported class have identical readings. This proves both converses and attainment. QED.

A single primitive character therefore suffices for full oriented class readout; any family of lower-conductor characters fails. If one query is **defined to return the entire clean oriented Wilson evaluation on the unknown cycle**, its minimum exact hard cap for this nonconstant class target is one, also for private randomized policies correct with probability one for each fixed input. Zero queries cannot separate zero and a nonzero class. Constant targets have cap zero. This aggregate measurement is an additional supplied observable, not one substituted edge-coordinate query.

### 30.2. One fixed scalar return, uniformly over all flat sources

Fix a known finite fiber dimension $d\ge1$. Give every edge conductance one and every vertex mass one; these specify the heat experiment independently of the descending Hamming weights of Section 23. Write $U_{yx}$ for unitary transport $x\to y$, $U_{xy}=U_{yx}^*$, and define

$$
L_U(x,x)=\deg(x)I_d,\quad L_U(y,x)=-U_{yx}\ (x\sim y),\qquad
y_U(s)=d^{-1}\operatorname{tr}(e^{-sL_U})_{oo}.
\tag{30.5}
$$

The return is real and invariant under arbitrary vertex gauges. Frames under the two hypotheses may be unrelated. Let $L_0$ be the ordinary scalar graph Laplacian on the same graph, and let the known local calibration be

$$
Q_o(s)=\sum_{m=0}^3\frac{(-L_0)^m_{oo}s^m}{m!},\qquad
D=66,\quad B_0=2D=132,\quad N=p^{k-j},\quad
\eta=\frac{1-\cos(2\pi/N)}d,\quad
\tau_d=\min\left\{B_0^{-1},\frac{\eta}{eB_0^4}\right\}.
\tag{30.6}
$$

**Theorem 30.2 (All-source unitary flux decision).** For every such $p,k,j,d$ and every fixed $0<\tau\le\tau_d$, one scalar query at $(o,\tau)$ determines whether $\operatorname{Hol}_U(x_j)=I_d$, simultaneously for every $U\in\operatorname{Flat}_{U(d)}(X)$. For a reply $r$ with $|r-y_U(\tau)|\le\eta\tau^3/12$, declare identity precisely when

$$
r>Q_o(\tau)-\eta\tau^3/6.
\tag{30.7}
$$

The minimum exact noiseless hard cap is one for deterministic policies and for private randomized policies with probability-one correctness for each fixed connection. The same minimum holds under the displayed error bound. The connection and admissible error reply function are fixed before the private seed; the port and time require no adaptation or frame calibration.

*Proof.* Gauge the vertical column transports of the cylinder to identity. The two flat triangle relations in each square identify the horizontal and diagonal transports with their projected bottom-edge transports. Consequently every closed cylinder walk based at $o$ has exactly its projected bottom-walk holonomy, including for noncommuting labels.

In $(-L_U)^m_{oo}$, an edge move contributes its transport and a hold contributes $-\deg(x)I_d$, with the actual full-graph degree. For $m\le2$ every closed walk has identity transport. A three-move closed walk from height zero stays in heights zero and one, since edges change height by at most one; no word disc is reachable. Its projection has at most three edge moves. The private vertex $o$ has bottom degree two, and the only bottom three-cycle through it is $x_j$. (The original mask has girth nine and is joined to the circles by the anchor tree.) Projected backtracking cancels. Thus the only nonidentity terms at order three have transport $W$ or $W^*$, where $W=\operatorname{Hol}_U(x_j)$ based at $o$. Reversal pairs the two orientations. If $A_o$ is their common multiplicity, then

$$
1\le A_o,\quad 2A_o\le\deg(o)(\deg(o)-1)\le D(D-1),\qquad
(-L_U)^3_{oo}=K_oI_d+A_o(W+W^*),\quad
(-L_0)^3_{oo}=K_o+2A_o.
\tag{30.8}
$$

Positivity of $A_o$ follows from the original bottom triangle walk; the bound counts ordered pairs of distinct neighbors in three-cycles. All hold terms are in the scalar part, so their negative signs do not affect this count. No missing face is treated as an extra edge or jump.

The quadratic form is $\sum_{\{x,y\}}\|f_y-U_{yx}f_x\|^2$, whence $0\le L_U\le B_0I$. Taylor expansion in operator norm, followed by the normalized block trace, gives for $0<s\le B_0^{-1}$

$$
y_U(s)=Q_o(s)-\frac{A_o}{3}\eta_Us^3+R_U(s),\quad
\eta_U=1-\frac{\operatorname{Re}\operatorname{tr}W}{d},\quad
|R_U(s)|\le eB_0^4s^4/24.
\tag{30.9}
$$

This has no hidden dependence on dimension or vertex count. By (30.1), $W^N=I$. If $W\ne I$, at least one unitary eigenvalue is a nonidentity $N$th root, so $\eta_U\ge\eta$; if $W=I$, $\eta_U=0$. At the prescribed time the remainder is at most $\eta\tau^3/24$. The identity case has $y_U\ge Q_o-\eta\tau^3/24$, and the nonidentity case has $y_U\le Q_o-7\eta\tau^3/24$. After the allowed error these become $Q_o-3\eta\tau^3/24$ and $Q_o-5\eta\tau^3/24$, strictly separated by (30.7).

Both sectors occur: use the trivial connection, and the character $u\mapsto e^{2\pi i/p^k}$ direct-summed with $d-1$ trivial lines. A zero-query policy has the same output law in these two fixed cases and cannot be almost surely correct in both. This also proves the randomized and robust lower bounds. QED.

### 30.3. A faithful three-dimensional supplement

**Theorem 30.3 (Conductor, minimum unitary dimension and attainment).** Retain the prescribed flat $A_5$ factor $P$. Append a central character of exact order $p^a$, $0\le a\le k$, with $a=0$ denoting the trivial character. Its $x_j$ flux is nonidentity exactly when $a>j$, so the first detecting conductor is $p^{j+1}$. For $a\ge1$ the group $A_5\times C_{p^a}$ has minimum faithful complex unitary dimension exactly three; a cyclic-only probe needs dimension one.

For $a>j$, put $n=p^{a-j}$ and $\delta=1-\cos(2\pi/n)$. All nonzero-flux sources formed from $P$ and central characters of order at most $p^a$ are separated from **every** flat $U(3)$ connection with identity $x_j$ holonomy by one return at $o$, provided

$$
0<\tau\le\tau_a:=\min\{B_0^{-1},\delta/(eB_0^4)\},\qquad
|r-y_U(\tau)|\le\delta\tau^3/12.
\tag{30.10}
$$

The rule is identity iff $r>Q_o(\tau)-\delta\tau^3/6$, and its exact noiseless hard cap is one, including pointwise zero-error private randomization. It also attains cap one under (30.10).

*Proof.* The even-permutation action of $A_5$ on $V=\{x\in\mathbb R^5:\sum x_i=0\}$ lies in $SO(4)$. Its action on the three-dimensional self-dual space $\Lambda^2_+V$ gives $\rho:A_5\to SO(3)$. A $3$-cycle rotates a two-plane in $V$ by $2\pi/3$ and fixes the orthogonal two-plane; on self-dual forms it fixes one line and rotates a two-plane nontrivially. Hence $\rho$ is nontrivial and, by simplicity of $A_5$, faithful. Simplicity follows also from its class sizes $1,15,20,12,12$ and Lagrange's theorem. No scalar except $I$ lies in $\rho(A_5)$: a real orthogonal scalar in dimension three is $\pm I$, and $-I$ has determinant $-1$. Therefore

$$
\Phi_a(g,b)=\zeta^b\rho(g)\in U(3),\qquad
\zeta=e^{2\pi i/p^a},
\tag{30.11}
$$

is faithful. Conversely a faithful representation in $U(2)$ would restrict faithfully to $A_5$ and, since $A_5$ is perfect, have determinant one. The only nonidentity involution of $SU(2)$ is $-I$. The three involutions in a Klein four subgroup of $A_5$ cannot all map injectively to it. Dimension one likewise cannot faithfully represent $A_5$. This proves the minimum; $C_{p^a}$ embeds in $U(1)$.

Theorem 25.1 realizes the product representation on the actual edges: $u\mapsto(1,1)$, $s\mapsto(S,m)$, $v\mapsto(T,m)$ and $\gamma_\ell\mapsto(1,a_\ell m)$, where $m=p^{k-1}\pmod{p^a}$, $a_\ell=H(\gamma_\ell)$ and $S,T,ST$ have orders $3,5,2$. The two mixed words have cyclic sums $(-1+2-1)m$ and $(3-5+2)m$, both zero; the arithmetic and terminal words close since $a\le k$. Cancelling the cyclic components of $s,v$ and using $u$ shows surjectivity onto both factors. Spanning-tree realization gives flat matrices on the original simplices. Their $x_j$ holonomy is $\zeta^{p^j}I_3$, giving the conductor cutoff. An exact-order character can replace $\zeta$ by any primitive power, with the same cutoff.

For every allowed nonzero central phase, $\eta_U\ge\delta$ in (30.9), whereas every null connection has $\eta_U=0$. The proof of Theorem 30.2 applies with $\eta=\delta$, proving (30.10), the separator and the cap. If $a\le j$, flux decision is constant on this family and costs zero queries; its cochains already extend across $f_j$, so transport-only observations cannot tell whether that satisfied relation was imposed. QED.

These dimensions concern a unitary fiber, independently of the CSS qudit dimension. Theorem 25.1 and the [product-action supplement](../smith-arbitrary-prime-bounded-degree-20261202/nonabelian-css-supplement.txt), Sections 1–3, give the different minimum $5p^a$ for faithful **transitive permutation** displays, with the modulus qualifications of [its audit](../smith-arbitrary-prime-bounded-degree-20261202/nonabelian-css-audit.txt). Pure $A_5$ blindness is inherited from Theorem 25.1: every image of $u$ in $A_5$ has order dividing $p$, so every $x_j$, $j\ge1$, is identity and the actual flat-cochain sets on $X,X^+$ coincide.

### 30.4. Matching noise order at the same port

**Proposition 30.4 (Same-port adversarial noise converse).** Fix $a>j$ and $0<\tau\le\tau_a$. Allow heat queries only at $o$, at arbitrary times $0<s\le\tau$, with uniform absolute response error at most $\epsilon$. For

$$
\epsilon\ge\left(A_o/6+1/24\right)\delta\tau^3,
\tag{30.12}
$$

no number of queries, even adaptively and privately randomized, guarantees a correct zero-flux decision for every fixed admissible connection and error reply function. That function is fixed before the private seed.

*Proof.* Take $\alpha=\Phi_a(P,a_a)$ with primitive character $a_a(u)=1$ and $\beta=\rho(P)$. At $x_j$ their holonomies are $e^{2\pi i/n}I_3$ and $I_3$. By (30.9), for all $0<s\le\tau$,

$$
y_\beta(s)-y_\alpha(s)=\frac{A_o}{3}\delta s^3+R_\beta(s)-R_\alpha(s),\qquad
|y_\beta(s)-y_\alpha(s)|\le(A_o/3+1/12)\delta\tau^3.
\tag{30.13}
$$

The fixed continuous reply function $(y_\alpha+y_\beta)/2$ is admissible under both hypotheses at every allowed time when (30.12) holds. It makes every interactive transcript, and hence the output law, identical under the two fixed hypotheses. Pointwise probability-one correctness in both is impossible. QED.

Together with the one-query upper bound $\epsilon\le\delta\tau^3/12$, this gives the matched robust scale $\Theta(\delta\tau^3)$ on the explicit window. The comparison constants are absolute by (30.8) and $D=66$, independent of $p,k,a$ and simplex count. This asserts neither an optimal numerical constant nor the same lower bound at other ports. As $n$ grows, $\delta=\Theta(n^{-2})$.

### 30.5. The original masked order-$p$ class and the readout boundary

Set $j=k-1$. The literal three-edge circle $x_{k-1}$ and every gain-one mask connector have integral class $p^{k-1}[u]$. At edge-qudit modulus $p^t$ this class vanishes for $t<k$ and has order $p$ for $t\ge k$, exactly the original $94$-edge erasure threshold of Theorem 24.1. The valid cocycle $a_t$ pairs with either support by $e^{2\pi i/p}$ for $t\ge k$. Every lower-conductor character kills the entire masked subgroup, while conductor $p^k$ is its first detector and its faithful one-character readout, even though the output on that subgroup has only $p$ values.

The faithful three-dimensional source of Theorem 30.3 at $a=k$ has circle holonomy $e^{2\pi i/p}I_3$. One scalar return at the original off-mask port $o$ separates it from every flat $U(3)$ zero-circle-flux connection for

$$
\delta=1-\cos(2\pi/p),\qquad
0<\tau\le\min\{1/132,\delta/(e\,132^4)\},\qquad
\epsilon\le\delta\tau^3/12.
\tag{30.14}
$$

These constants are independent of $k$ and include $p=2$, when $\delta=2$. The same edges thus carry the integer Smith class, its supported CSS logical and actual commutator, its dual loop phase, and the connection heat response. On a mask connector the **cyclic factor** is that same phase; its full augmented holonomy also includes its prescribed $A_5$ matrix and need not be scalar. The heat port is on the existing homologous circle, not asserted to lie in $G$.

Full oriented recovery remains stronger than this decision. For odd $p$, a line character and its conjugate have identical scalar heat returns at every vertex and time, since $L_{\overline U}=\overline{L_U}$ and diagonal heat entries are real. The same equality holds for normalized traces after tensoring either character with the real $\rho(P)$. Their nontrivial oriented phases can differ. Thus even all these scalar returns need not recover the oriented supported label; the primitive oriented Wilson evaluation of (30.3) supplies the stronger readout of Proposition 30.1.

Finally, these heat queries vary the connection, not just an unknown current. Holding a connection fixed while changing the current leaves its heat kernel fixed. The original substituted-coordinate oracle is unchanged: its four-substitution cap $55$ is Proposition 24.3, and the one-substitution transfers are [Shared-edge theta Smith readouts](SHARED_EDGE_THETA_SMITH_READOUTS.md), Section 43.5, Proposition 43.4. The later current/label bounds are [Continuation I](SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_I.md), Proposition 45.8 and Corollary 46.2. The aggregate Wilson cap one does not implement these measurements from that oracle. Nor is the present scalar connection heat the full modular Hodge response of that volume's Theorem 39.1. In particular $H_1(X;\mathbb R)=0$ by (30.1); no nonzero real harmonic representative or quantum erasure-recovery channel follows from the torsion heat decision.

### 30.6. Provenance and audit scope

All inherited Theory citations were read at `626389f5459cfcad21da74083523389a33c36d7d`. The physical mask, mixed relators and flat $A_5$ factor originate in [Shared-edge theta Smith readouts](SHARED_EDGE_THETA_SMITH_READOUTS.md), Theorem 5 and Section 9; Theorems 23.1, 24.1 and 25.1 above supply the exact occurrence-split geometry, composite-ring support thresholds and permutation supplement used here. Their sources and limitations remain those in Section 26. The present append condenses the research proof *Torsion logical flux from one scalar heat return* (9 December 2026; SHA-256 `655ac2896edd386de75302c92debb48842fd815d795f0724ed9729dadd44d481`). The conductor converse, all-source scalar heat test, minimum unitary display and matched same-port noise statement are the additions relative to those cited statements; cyclic duality, Pauli commutation, the Laplacian walk expansion and the self-dual representation construction are standard ingredients proved in the needed forms above.

Exact local walk enumeration checks all eight choices of diagonals above the bottom circle, including noncommuting word reduction and the scalar hold coefficients; finite checks also verify the original mask, conductor kernels and separator constants. These support the ordinary proof, without a shared-source build, Lean/kernel verification, external referee approval or literature-wide priority claim. The random-complex cocycle-stability question remains outside its scope.

## 追加锚（本行以下为增补区）
