# Infinite disconnected Stirling displacement fibres under three block moves

<a id="generic-v1"></a>

> This is an append-only source manuscript, not a frozen Lean artifact. The infinite assertion below has a written proof, an exact finite base certificate, and independent review. The general orbit presentation is not claimed.

## 1. Scope and existing library

The actual parking objects are `IsStirling`, `firstFree`, `parkAux`, `spots`, and `dis` in [StirlingLuckyDisplacementSpectrum](https://github.com/the-omega-institute/trureturing/blob/2e201a5ac9618bf1794b142f0636b1de1da5d727/D5/S3/Combinatorics/StirlingLuckyDisplacementSpectrum.lean) (blob `63f53be5e76b5bd47c280460c14ce46d9153b4a3`) and the verified minimum-vacancy specification in [StirlingLuckyCount](https://github.com/the-omega-institute/trureturing/blob/2e201a5ac9618bf1794b142f0636b1de1da5d727/D5/S3/Combinatorics/Parking/StirlingLuckyCount.lean) (blob `8ea857e4ff0f6d7858e3fd554a5d78e558d01f16`). The separate contributor [#48020](https://github.com/the-omega-institute/trureturing/pull/48020), exact head `d58654e4e10f91ab30e273431129bc9648c1d5a3`, develops the image and fibre-count recurrence, expressly not the orbit question. This manuscript neither duplicates nor changes that result.

Let a Stirling word of order $m$ contain two occurrences of each integer from 1 to $m$, all intervening labels between occurrences of a label being larger than that label. Car preferences are the word in arrival order. Each car takes the least vacant positive integer at least its preference; the displacement is the occupied position minus that preference. Let $F_m(d)$ denote the fibre of the ordered displacement vector $d$. We consider the undirected graph on each fibre with edges corresponding to any one of the following operations, provided the endpoint is another word in that same fibre:

1. globally transpose two labels;
2. remove the entire contiguous interval between the two occurrences of one label, inclusive, and reinsert it at any gap;
3. exchange two disjoint such complete intervals, preserving their internal orders.

No assumption is made that these are the only useful transformations. We show that even all three together are insufficient at every order at least five.

## 2. Parking and a forced minimum shell

**Lemma 2.1 (Commutation of occupied sets).** For a fixed initially occupied finite set, parking two additional cars in either arrival order produces the same final occupied set.

Proof. Let their preferences be $a\le b$ and their initially least vacant spots $x\le y$. If $x<y$ then $x<b$ (otherwise $x$ would be a vacant candidate at or before $y$) and the assignments are $x,y$ in either order. If $x=y$, the first car parks there and the second takes the next vacant spot strictly greater than $x$, independently of the order. Finite occupied sets always admit a next vacancy. This proves the lemma, including equal preferences. In particular, all permutations of the multiset $1,1,2,2,\ldots,m,m$ park exactly in $1,\ldots,2m$: sort the arrivals by adjacent swaps, and in sorted order the $k$-th listed preference is at most $k$, so successive spots are $1,\ldots,2m$. Only the set, not the ordered displacement vector, is invariant.

Write $W(w)=(1,w_1+1,\ldots,w_{2n}+1,1)$ for the minimum shell of an order-$n$ Stirling word. If its displacement vector is $d$, then $W(w)$ has vector $(0,d,2n+1)$: the first car takes spot 1, all shifted interior assignments translate by 1, and the final car takes spot $2n+2$ by Lemma 2.1.

Define $d_5=(0,0,1,1,0,1,3,4,6,9)$ and, recursively, $d_m=(0,d_{m-1},2m-1)$ for $m\ge 6$.

**Lemma 2.2 (Forced inverse shell).** For every $m\ge6$, every word in $F_m(d_m)$ starts and ends with label 1. Deleting these endpoints and subtracting 1 from all remaining labels is the inverse of $W$ and bijects $F_m(d_m)$ with $F_{m-1}(d_{m-1})$.

Proof. By Lemma 2.1 no landing spot exceeds $2m$. The final displacement $2m-1$ forces final preference 1 and landing $2m$. The penultimate displacement $2m-3$ forces its preference to be either 1 or 2 (spot $2m$ is already assigned to the final arrival in the ordered list, so it cannot be its spot). It cannot be the first 1, since that first 1 always lands at vacant spot 1: no earlier car with strictly greater preference can occupy it. Hence the penultimate preference is 2, landing $2m-1$. The first 1 precedes the first 2, because otherwise 1 lies inside the interval of 2, violating the Stirling condition. The first 1 and first 2 both have displacement zero: for the first 2 the only earlier possible lower preference is the first 1, which occupies spot 1; larger preferences cannot occupy spot 2.

The vector $d_m$ has an initial nonempty block of zeroes, and exactly one further isolated zero, followed by positive entries. The first 1 cannot occur at that last zero, as the first 2 needs a later zero. Thus every position preceding the first 1 lies in the initial zero block. Such a zero is always a first occurrence (the first car with a repeated preference has already occupied that preference or found it occupied, so the second cannot land there). But any occurrence of label $a>1$ preceding the first 1 must have both its copies preceding the first 1, since 1 is forbidden between the copies of $a$. This contradicts their zero displacements. There is accordingly no preceding position. The endpoints are 1, and interior deletion/translation preserves the Stirling property and every interior displacement because spot 1 remains reserved. Conversely the shell construction gives $d_m$ from $d_{m-1}$, establishing the exact bijection.

## 3. Exact base and infinite move obstruction

**Lemma 3.1 (Two-word order-five fibre).** $F_5(d_5)$ consists exactly of the two words
`1223554431` and `2552134431`.
Their respective landing vectors are $(1,2,3,4,5,6,7,8,9,10)$ and $(2,5,6,3,1,4,7,8,9,10)$. Neither can be transformed into the other by any one of the three moves.

Exact finite proof. Maintain a list of open labels (a stack), multiplicities, occupied set and the prefix. A first occurrence pushes label $a$ allowed only if the stack is empty or $a$ is greater than its top; a second occurrence must equal the top and pops it. Every Stirling word has nested or disjoint complete label intervals, never crossing, by the intervening larger-label condition; thus these are precisely all admissible prefixes. For each possible next label compute the least vacant spot above it and retain the extension only for the required displacement. Starting with the empty state, the exact numbers of prefixes at lengths 0 through 10 are
`1,5,10,10,12,10,7,5,5,2,2`. At length 7 the retained prefixes are
`1223554,1331554,1551334,2552134,3553114`; at length 8 append 4 to each, and at length 9 the only extensions are `122355443,255213443`. At length 10 both append 1. This is a reproducible finite certificate, also checked by generating all 945 order-five words via maximum adjacent-pair insertion. To check edges, enumerate all ten unordered label pairs, every gap in the residual word after deletion of each of the five complete intervals, and every unordered pair of disjoint complete intervals. None yields the other endpoint from either direction (20 transposition, 70 relocation, 10 disjoint-exchange candidates across the two directions, including duplicate or trivial outcomes). The companion exact code checks these assertions, with no numerical tolerance.

**Theorem 3.2 (Infinite fibre disconnection).** For every $m\ge5$, $F_m(d_m)$ has exactly two vertices, namely $W^{m-5}(1223554431)$ and $W^{m-5}(2552134431)$, and these lie in distinct connected components of the graph of the three operations above.

Proof. The exact two-word count follows by Lemmas 2.2 and 3.1. Between two shell words, a global transposition yielding another shell word must fix label 1, since both begin and end with 1. It therefore projects to a global transposition after deleting the shell. Relocating the interval of label 1 relocates the whole word, doing nothing. Relocating any other complete interval must reinsert it inside the shell in order for the destination still to begin and end with 1. Deletion of the shell then projects the operation to an interior complete interval relocation at a gap. Two disjoint complete intervals cannot include the whole interval of 1; their exchange projects directly to the corresponding inner exchange. Thus adjacency of distinct vertices in a shell fibre would imply adjacency in the smaller fibre. Repeatedly peel shells until Lemma 3.1 gives a contradiction. Because each fibre consists of exactly two vertices, absence of a direct edge suffices for disconnectedness. The theorem is exact for every order, not an extrapolation from a sequence of searches.

## 4. Scope, relation to orbit questions and checks

The open orbit problem in Colmenarejo, Dawkins, Elder, Harris, Harry, Kara, Smith and Tenner, *On the lucky and displacement statistics of Stirling permutations*, [arXiv:2403.03280v1, §6 Problem 6](https://arxiv.org/html/2403.03280v1#S6), corresponds to journal [Problem 51](https://cs.uwaterloo.ca/journals/JIS/VOL27/Tenner/tenner12.pdf). We address only the inadequacy of the three candidate move families, not all possible orbit generators. For example the base words differ by the guarded replacement `122355 ↔ 255213` in the prefix; it preserves the local displacement and final occupied set in this case. Hence the three-family obstruction does not imply impossibility of a more general orbit presentation.

The finite witness was identified by the research team's background discovery and audited by the lead and independent reviewer; the minimum-shell theorem and exact prefix certificate were developed subsequently. Literature is credited for the parking problem, repository-derived proof for the present scoped theorem; no world-first assertion. Independently implemented constrained DFS reproduced exact fibre cardinality 2 for all orders 5 through 12; full maximum-pair generation crosschecked orders 5 through 7 (and separate initial exhaustive search at order 8). The independent replay checks both directions of every raw move. Reproduction: [lead and independent exact replay](https://github.com/the-omega-institute/trureturing-experiments/tree/828570e041a73d049da3caec376067256880a8de/experiments/stirling-displacement-orbit-lift), accompanying [experiments PR #4215](https://github.com/the-omega-institute/trureturing-experiments/pull/4215). Run both JavaScript files with Node. The infinite assertion rests on Lemma 2.2 and the move projection, not on finite samples. This is written-level mathematical coverage of displacement fibres and minimum-shell lifting; Lean native coverage is not claimed.

## 追加锚（本行以下为增补区）
