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
