# Sharp current readouts for the shared-edge theta — Continuation I

This volume continues the physical current and marked-gain model of §43. [Preceding volume](SHARED_EDGE_THETA_SMITH_READOUTS.md#43-exact-one-substitution-adaptive-current-and-marked-gain-caps)

## 44. Static substitution budgets, long-stretch sharpness and a physical prism cut

This continuation extends the marked-gain result of Theorem 43.2 to
every substitution budget. For a source with $m$ edges the exact cap is
$2m(t+1)+t$ when $s\ge 2t+1$. The same expression is a lower bound at
every shorter recoverable stretch. At the even stretch $s=2t$, a stalled
repetition prefix has an exact worst-case continuation cost equal to an
edge cut in the actual shared prism. Consequently the native stretch-four
double triangle has scalar cap between $32$ and $35$ at $t=2$.

The cut converse concerns continuation after the specified prefix.
It leaves the global native optimum inside that interval. The earlier
one-substitution conclusions and fixed-readout formulas retain their
stated scopes; §43's then-outstanding radius-two/three questions are
advanced here without rewriting their historical statements.

### 44.1. The physical mask, output maps and whole-word quantifiers

Let $J$ be a finite simple graph with $m\ge1$ edges, an arbitrary
orientation and head-positive incidence matrix $D$. Disconnected sources
and attached trees are allowed. For every vertex use the two actual
vertices $v^+,v^-$ and the single shared vertical
$V_v:v^-\longrightarrow v^+$. For $e:v\to w$, use internally private
paths $U_e,P_e:v^+\to w^+$ and $L_e,Q_e:v^-\to w^-$ of respective
lengths $(s,s+1,s,s+1)$, where $s\ge1$. Write $G$ for this literal
physical graph. Each segment is a different query coordinate.

Replies are normalized by the sign comparing the physical edge
orientation with these path orientations. No two physical segments are
identified by that normalization. For a circulation the normalized
coefficient is constant on each path. Its path and vertical coefficients
satisfy

$$
T=U+P+L+Q,\qquad S=U+P,\qquad
DT=0,\qquad V=-DS,\qquad H=\sum_{e\in E(J)}(U_e+Q_e).
\tag{44.1}
$$

Choose $R=\mathbb Z/d$ with $d\ge2$, a nontrivial divisor $r\mid d$,
and an integer budget $t\ge0$. An input is an integral circulation on
$G$, reduced to an honest word $x$ on a fixed finite ambient edge set
$E_{\rm amb}\supseteq E(G)$, with honest value zero off $G$. A corrupt
word is one whole word $w\in R^{E_{\rm amb}}$ with
$d_{\rm Ham}(w,x)\le t$. The integral input and $w$ are fixed before
any private random seed. A query returns that coordinate of $w$,
with its known orientation sign, and each physical coordinate may be
queried at most once. Budget means at most $t$ actual changes; replacing
a value by itself does not consume a Hamming discrepancy.

The outputs considered are $H\bmod d$, $H\bmod r$, and the zero test
of either residue. A zero test returns whether that residue is zero.
Also allowed are $cH\in\mathbb Z/g$ and its zero test, where the
order of $c\in\mathbb Z/g$ is

$$
r_c=\frac{g}{\gcd(g,c)}>1,\qquad r_c\mid d.
\tag{44.2}
$$

The mark is computed from the integral input, but (44.2) makes it a
function of its residue word. Indeed $cH=cH'$ in $\mathbb Z/g$
exactly when $H=H'$ modulo $r_c$. Thus mark recovery and its zero
test reduce to the corresponding residue tasks. The integer $H$ itself
is not one of these outputs. If $r_c\nmid d$, adding $d$ times a
unit-gain connector gives identical physical residues and different
marks, including different zero status when compared with zero.

For an allowed output $F$, let $\mathcal A_t(F;J,s,d)$ be its minimum
deterministic adaptive hard cap, with value $+\infty$ if exact recovery
is impossible. A zero-error randomized hard cap $K$ requires, for
each fixed allowed input/word pair separately, correctness and at most
$K$ queries with probability one. Both guarantees use the same $K$
for all pairs. We denote the minimum such cap by $\mathcal A_t^{\rm zr}$.

**Lemma 44.1 (Admissible residues and static completions).** Equations
(44.1) characterize the residue circulations on this mask, every such
circulation lifts to an integral one, and a transcript on distinct
coordinates is compatible with a candidate exactly when its number of
discrepancies from that candidate on those coordinates is at most $t$.
In addition, $\mathcal A_t^{\rm zr}=\mathcal A_t$ for each output
specified above, including when recovery is impossible.

Proof. Internal path vertices give constancy. At the upper source
vertices the boundary is $DS+V$; at the lower vertices it is
$D(T-S)-V$. These vanish precisely under (44.1). To lift a residue
solution, express $T$ in the integral fundamental-circuit basis of a
spanning forest of $J$, with coefficients in $R$. Elimination at the
nonforest edges leaves a forest circulation, which vanishes by leaf
deletion over $R$. Lift the circuit coefficients to integers to obtain
an integral $T$. Lift $U,P,L$ independently, and set
$Q=T-U-P-L$, $V=-D(U+P)$ over the integers. This realizes the
entire specified residue solution without a field or saturation assumption.

For a candidate and a transcript, assign the displayed replies on its
queried coordinates and honest replies elsewhere. This defines a static
whole word with exactly the observed discrepancies. Conversely every
compatible whole word must contain those discrepancies. For a
deterministic policy, the completed word follows that same transcript:
induction on its successive decisions proves this even if the candidate
was selected by examining its decision tree.

There are finitely many residue circulations and whole words on the
fixed finite ambient set. All the allowed outputs depend only on these
residues; choose one integral representative of each residue circulation.
For a randomized policy intersect the probability-one correctness and
cap events for all allowed residue-current/word pairs. The intersection
has probability one. Any seed in it defines a deterministic policy with
the same cap correct on every pair. This proves the equality of caps.
The reduction does not let the actual experiment choose its word after
seeing the private seed: it uses the existence of a universally correct
seed to contradict a purported uniform randomized cap. QED.

### 44.2. A causal lower bound at every recoverable stretch

**Theorem 44.2 (Budget-uniform scalar converse).** For every graph,
modulus, stretch, budget and output in §44.1, if that output is
recoverable, then

$$
\mathcal A_t(F;J,s,d)=\mathcal A_t^{\rm zr}(F;J,s,d)
\ \ge\ 2m(t+1)+t.
\tag{44.3}
$$

The inequality applies to shorter stretches as a conditional lower
bound; it asserts no recovery strategy there. In this mask recovery
is possible exactly for $0\le t\le s$.

Proof. On each row take the two integral unit-gain connectors
$C_{e,+}=U_e-P_e$ and $C_{e,-}=Q_e-L_e$. They have zero vertical
coefficients and zero coefficients on other rows. They are actual
circulations: within their layer the two path boundaries cancel at both
endpoints, including endpoints shared with other rows. Each has gain
one. Their $2m$ physical supports are pairwise disjoint, and each
distinguishes every stated output from its value at zero.

Fix a correct deterministic policy and follow its all-zero reply path.
It cannot stop while some connector has received at most $t$ distinct
queries on its support. Zero fits that transcript with no discrepancies;
the connector fits it by changing just those queried support entries.
The outputs differ. Therefore the policy must reach the first time $B$
at which every connector has received at least $t+1$ hits. Disjointness
gives

$$
B\ge 2m(t+1).
\tag{44.4}
$$

For $t=0$, this is the desired bound. Suppose $t\ge1$ and choose a
connector $C$ receiving its $(t+1)$-st hit at the pending $B$-th
query. Define a whole word $w_C$ as follows: on the queried coordinates
strictly before $B$ use zero; on all other coordinates use the honest
word of $C$. This word is fixed once this deterministic zero path and
$C$ are selected. It differs from $C$ at exactly its $t$ earlier hits.
Running the policy on $w_C$ gives zero replies through $B-1$, the
nonzero signed unit value of $C$ at $B$, and honest $C$ replies
thereafter. Thus one legal static input/word pair realizes the entire
constructed run.

At any prefix ending no later than query $B+t-1$, at most $t$
reported coordinates are nonzero: none preceded $B$, and at most $t$
queries have occurred since. Complete that prefix by zero on unqueried
coordinates. The resulting whole word is within $t$ substitutions of
the zero circulation. Both this zero hypothesis and the fixed $C$
hypothesis fit the prefix and have different outputs. The policy cannot
halt at such a prefix. It must use at least $B+t$ queries on the legal
pair $(C,w_C)$, proving (44.3). If the graph has too few available
coordinates to continue, correctness itself is contradicted. Lemma 44.1
gives the randomized assertion.

For completeness, the recoverability qualification is exact. A
connector has $2s+1$ nonzero physical coordinates. When $t>s$,
split these coordinates into two sets of size at most $t$ and make
one whole word agree with zero on one set and the connector on the
other. Even all physical replies then fit both inputs. Conversely the
physical graph has no simple circuit of length less than $2s+1$.
Every circuit uses entire horizontal paths, since their internal
vertices have degree two. It uses at least two such paths: the
verticals alone form a matching, and a single horizontal path joins
distinct source vertices. If exactly two paths are used, their
projections form a two-edge closed source walk. Simplicity forces
them to lie on the same source row. In the same layer they are the
two distinct paths of total length $2s+1$; in different layers
they require both endpoint verticals and have length at least
$2s+2$. With at least three horizontal paths the length is at
least $3s\ge2s+1$.

A nonzero residue circulation has a cycle in its nonzero support:
otherwise leaf deletion on that support forces every coefficient to
vanish. Its Hamming weight is consequently at least $2s+1$.
Reading all physical coordinates and selecting the unique residue
circulation within distance $t\le s$ recovers the full current,
hence every allowed scalar output. Uniqueness follows from the
triangle inequality. This also agrees with the fixed-readout
recoverability range of
[Theorem 33.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#33-all-substitution-radii-at-a-fixed-physical-stretch).
QED.

### 44.3. The exact long-stretch result

**Theorem 44.3 (Sharp adaptive cap for every static budget).** Under
§44.1, for all $t\ge0$ and $s\ge2t+1$, every stated nontrivial
scalar output and zero test has exact cap

$$
\boxed{\mathcal A_t(F;J,s,d)=\mathcal A_t^{\rm zr}(F;J,s,d)
       =2m(t+1)+t.}
\tag{44.5}
$$

A deterministic policy attains this cap using comparisons and a
linear number of elementary ring operations in its probe count.

Proof. For each of the $2m$ target paths $U_e,Q_e$, query fresh
segments until some normalized reply value has occurred $t+1$ times.
One may first take $t+1$ segments on every target path, then finish
the incomplete ones in any fixed order. A wrong value cannot attain
$t+1$ occurrences because all those occurrences would be actual
substitutions. The value certified by repetition is therefore the
honest coefficient of that path. Among any $2t+1$ distinct segments
there are at least $t+1$ honest ones, so certification occurs within
the available path: $|U_e|=s\ge2t+1$ and
$|Q_e|=s+1\ge2t+2$.

For a target path $A$, let $k_A$ count the queried coordinates whose
normalized reply actually differs from its honest coefficient. At the
first certification exactly $t+1$ honest replies have been read,
so its number of probes is exactly $t+1+k_A$. Distinct paths have
disjoint physical coordinates, whence

$$
\sum_{A\in\{U_e,Q_e\}}(t+1+k_A)
=2m(t+1)+\sum_A k_A\le2m(t+1)+t.
\tag{44.6}
$$

Errors on unqueried target segments, nuisance paths, verticals or
ambient edges do not invalidate the inequality. Sum the recovered
coefficients to obtain $H\bmod d$ and apply the specified output map.
For $t=0$ this simply reads one segment of every target path.
Theorem 44.2 supplies the matching bound even for the binary zero
tests. A dictionary of reply multiplicities implements certification
without enumerating currents; signs, sums and reductions use only ring
operations. QED.

At $t=1$ this gives $4m+1$ on exactly the scalar range $s\ge3$
of Theorem 43.2. It does not replace the different full-current cap
$4m+2$ of Theorem 43.1. At $m=5,t=2$ the exact value $32$ is
therefore already established at stretches $s\ge5$; the native
$s=4$ case requires the next argument.

### 44.4. What a stall at the even stretch certifies

Fix $t\ge1$ and $s=2t$. Use the following prescribed prefix policy.
First query $t+1$ distinct segments on every $U_e,Q_e$, in a fixed
order. A path is certified when one value has appeared $t+1$ times.
Then process incomplete paths in a fixed order, querying fresh segments
until certification or exhaustion. Each $Q_e$ has $2t+1$ segments
and can always be certified. A short path $U_e$ is said to stall
if all its $2t$ segments are exhausted with no value having $t+1$
occurrences. No nuisance coordinate is queried in this prefix policy.

**Lemma 44.4 (Exact stall accounting).** If $U_e$ stalls, all $t$
actual substitutions lie on its queried segments. Every coordinate
outside $U_e$, including every remaining probe coordinate, is truthful.
Every other target coefficient is known from its initial unanimous
reports. There is only one stalled path, and the complete prefix up to
this stall has length exactly

$$
N_0=2m(t+1)+t-1.
\tag{44.7}
$$

If there is no stall, the entire scalar recovery uses at most
$2m(t+1)+t$ probes.

Proof. If fewer than $t$ of the $2t$ segments of a stalled path
were changed, its honest coefficient would appear at least $t+1$
times. Thus exactly $t$ changed segments occur on $U_e$, spending
the entire global budget. All other target paths had truthful initial
reports and were immediately certified. Accordingly no other path
received an extra probe before this stall. Beyond the initial $t+1$
segments on $U_e$, exactly $2t-(t+1)=t-1$ additional ones were
read. This proves (44.7), truthfulness elsewhere and uniqueness of
the stall. In the no-stall case, the count in (44.6) applies to every
certified path and gives the stated cap. QED.

This conclusion is inferable from the reports and the budget; the
policy is not given a separate error-location oracle. It does not
identify the honest value of the stalled path by itself. For example,
$t$ zero replies and $t$ unit replies leave two different values
compatible, and both spend exactly $t$ substitutions on this path.

### 44.5. The off-target prism is an exact physical representation

Let $e:v\to w$ be the stalled row and put $\alpha=U_e$. All other
$U_f$ and every $Q_f$ are now known. Suppress the internal vertices
of the nuisance paths $P_f,L_f$, leaving their endpoint incidences.
The resulting graph is

$$
K=J\mathbin{\square}K_2:
\quad P_f\text{ in the upper layer},\quad
L_f\text{ in the lower layer},\quad
V_z:z^-\to z^+\text{ at each source vertex}.
\tag{44.8}
$$

Its verticals are the original shared physical verticals. They are
not duplicated for different incident rows. Suppression is only a
description of coefficients and incidence, not permission to query
abstract edges instead of physical coordinates.

**Proposition 44.5 (Affine prism equations and their lift).** Let
$\partial_K$ be the head-positive incidence of $K$, and let
$b_f^\pm$ be the head-positive endpoint column of row $f$ in the
indicated layer. The remaining feasible coefficients are exactly
the solutions

$$
\partial_K n+\alpha b_e^++b_{\rm known}=0,\qquad
b_{\rm known}=\sum_{f\ne e}U_f b_f^++\sum_f Q_f b_f^-,
\quad n=(P,L,V).
\tag{44.9}
$$

Every solution expands to a circulation on the actual physical mask,
and every physical circulation with the specified target coefficients
gives such a solution. A query on any segment of $P_f$ or $L_f$
truthfully returns the corresponding coefficient of $n$; a vertical
query returns its one actual $V_z$.

Proof. Replace each coefficient $P_f,L_f$ by that constant on every
segment of its original oriented path. At its internal vertices the
two incident coefficients cancel. At its endpoints its entire boundary
is exactly the column used in $\partial_K$. Do the same for the
known target paths and the unknown constant $\alpha$ on $U_e$.
The remaining vertex equations are precisely (44.9), which are also
the two-layer equations (44.1). Conversely internal conservation on
the physical mask forces these constants and those same endpoint
equations. The residue lift of Lemma 44.1 makes every residue solution
an allowed integral input. Finally all these nuisance coordinates are
unqueried by the prefix and truthful by Lemma 44.4. QED.

The nuisance system is affine because the known target paths supply
the term $b_{\rm known}$; it is not an independent free circulation
space. This distinction matters for using a prism cut to solve for
$\alpha$.

### 44.6. Exact worst-case continuation after the prescribed prefix

For the stalled row define the ordinary edge connectivity

$$
\kappa_e=\min\{|\delta_K(W)|:
                  v^+\in W,\ w^+\notin W\}.
\tag{44.10}
$$

Edges have unit query cost. Each nuisance horizontal edge represents
one path coefficient that can be read at any fresh physical segment.
Each vertical represents its actual single physical coordinate.

**Theorem 44.6 (Physical cut upper bound and conditional sharpness).**
After any realizable stalled prefix of §44.4 on row $e$, at most
$\kappa_e$ further distinct physical probes determine $U_e$, hence
every output in §44.1. Across the realizable stalled prefixes on that
row, the minimum worst-case additional hard cap is exactly
$\kappa_e$, also for zero-error randomized continuations. The lower
bound is for this conditional continuation problem; it is not a
converse for arbitrary initial strategies.

Proof of attainment. Choose a minimizing side $W$ in (44.10). For
each crossing $P_f$ or $L_f$ path, query one of its actual segments.
For each crossing vertical query that actual vertical. These are
$|\delta_K(W)|$ distinct fresh physical coordinates.
For an oriented prism edge $a$ write
$\epsilon_W(a)=\boldsymbol1_W(\operatorname{head}a)
-\boldsymbol1_W(\operatorname{tail}a)$. Summing (44.9) over $W$
gives, since $e:v\to w$ has $v^+\in W,w^+\notin W$,

$$
0=\sum_{a\in\delta_K(W)}\epsilon_W(a)n_a-\alpha+g_W,
\qquad
g_W=\sum_{f\ne e}U_f\sum_{z\in W}(b_f^+)_z
       +\sum_f Q_f\sum_{z\in W}(b_f^-)_z.
\tag{44.11}
$$

All terms other than $\alpha$ are known after the cut probes, so
$\alpha=g_W+\sum_{a\in\delta_K(W)}\epsilon_W(a)n_a$.
Only addition and signs are used; the coefficient of $\alpha$ is
a unit for every cyclic modulus.

Here is the literal physical cut behind (44.11). Keep each source
copy on the side prescribed by $W$. If a nuisance path's endpoints
are on different sides, put its internal vertices on their respective
endpoint sides with the single transition at the chosen queried
segment. If its endpoints are on the same side, put all its internal
vertices there. For each target path use the same construction with
any one segment when its endpoints are separated. Its contribution
is already known except on $U_e$, whose contribution is $-\alpha$.
The internal vertices of the different paths are private, so these
assignments do not conflict. Summing physical divergence on this
vertex side produces exactly (44.11). In particular, a crossing
horizontal path costs one actual query, and shared verticals are
counted just once.

Proof of conditional necessity. For any chosen row $e$, realize a
stalled prefix by taking all other target replies to be zero and giving
the $2t$ distinct segments of $U_e$ exactly $t$ zero and $t$ unit
replies. For example, in its fixed segment-query order give the first
$t$ replies zero and the last $t$ replies one. No prefix can certify
this path, since neither value ever appears $t+1$ times. All other
target paths are initially unanimous, so the prefix policy reaches
this stall with length $N_0$.

Take the zero circulation and the fixed whole word $w_0$ which has
that pattern on $U_e$ and is zero on every other physical and ambient
coordinate. It has exactly $t$ substitutions. Follow any deterministic
correct continuation on this fixed input/word pair. Consider a stage
with fewer than $\kappa_e$ additional probes. Let $A$ consist of
the prism edges whose physical nuisance paths, or physical verticals,
have been queried in the continuation. Several probes on one path
delete only one prism edge, and probes on other already-known target
paths or off the mask delete none. Thus $|A|<\kappa_e$.

By the definition of edge connectivity there remains a $v^+$–$w^+$
path in $K-A$. Take it simple. Expand each of its horizontal edges
to the entire original $P_f$ or $L_f$ path and each vertical to the
same actual physical vertical. Combine $U_e$ traversed from $v^+$
to $w^+$ with this expanded path traversed back to $v^+$. This is
an oriented integral physical circuit $C$. It has coefficient one
on $U_e$, zero on every other target path, gain one, and zero on
every queried nuisance coordinate. Avoidance holds on the full
physical paths, not merely at their contracted endpoints. The shared
verticals in the expanded circuit automatically satisfy physical
conservation.

The zero input has exactly $t$ discrepancies with the displayed
prefix, at the unit replies on $U_e$. The circuit $C$ has exactly
$t$ discrepancies, at its zero replies on $U_e$, and agrees with
all continuation replies so far, which are zero. Define its full word
by those observed replies on queried coordinates and honest $C$
values elsewhere. It is a legal static word for $C$ and yields the
same deterministic transcript. The two gains are zero and one, so
all the stated scalar outputs, marks and zero tests distinguish them
over every permitted modulus. A correct policy therefore cannot stop
with fewer than $\kappa_e$ further probes on the fixed zero-completion
run. Lemma 44.1, restricted to this finite conditional family, gives
the same randomized lower bound. QED.

The worst-case quantifier is essential. A stalled word may distribute
its $t$ wrong replies among several symbols, leaving only one value
with $t$ occurrences; such a prefix can already determine the honest
coefficient. The theorem does not claim that every stalled transcript
requires $\kappa_e$ probes. It supplies an upper bound for each one
and a matching ambiguous stalled family. Likewise it does not assume
that a globally optimal strategy must ever use this prefix.

### 44.7. Even-stretch bounds and the native interval

**Corollary 44.7 (Even-stretch cut and endpoint bounds).** For
$s=2t$, $t\ge1$, and every allowed nontrivial scalar output,

$$
2m(t+1)+t\ \le\ \mathcal A_t(F;J,2t,d)
\ \le\ 2m(t+1)+t-1+\max_e\kappa_e
\ \le\ 2m(t+1)+t+\max_{e=vw}\min\{\deg_J(v),\deg_J(w)\}.
\tag{44.12}
$$

The middle upper bound is the exact worst-case cap of the prescribed
repetition-prefix strategy when its stalled branches use optimal
continuations. These statements include zero-error randomization.

Proof. Theorem 44.2 gives the lower bound. In a stalled branch,
Lemma 44.4 and Theorem 44.6 give $N_0+\kappa_e$ queries.
In a nonstalled branch the count is at most $2m(t+1)+t$.
For each row, its upper $P_e$ edge and the route down one endpoint
vertical, across the lower $L_e$ edge and up the other endpoint
vertical are two edge-disjoint prism paths. Hence $\kappa_e\ge2$,
so the stalled-branch bound dominates the no-stall bound. A row
maximizing $\kappa_e$ can be made to stall by the ambiguous pattern
in Theorem 44.6; its conditional lower bound forces the middle cap
for this strategy. Finally the cut isolating $v^+$ consists of its
$\deg_J(v)$ upper $P$ edges and its one shared vertical. Use the
better endpoint to obtain
$\kappa_e\le1+\min\{\deg_J(v),\deg_J(w)\}$ and then take
the maximum over rows. QED.

The endpoint version also has a direct physical interpretation: query
one segment of $P_f$ for every row incident to the selected endpoint
$v$, plus $V_v$. Subtract the known $U_f$ for $f\ne e$ in
$(D(U+P))_v+V_v=0$ and solve for $U_e$ with coefficient
$D_{ve}\in\{-1,1\}$. It uses $\deg_J(v)+1$ fresh coordinates,
including the nuisance path of the stalled row itself.

For a source bridge $e$, the prism cut taking both copies of the
component on one side of $J-e$ crosses just $P_e,L_e$. The two
edge-disjoint paths above prove $\kappa_e=2$. Thus the cut formula
strictly improves the endpoint formula on a bridge whose two source
endpoints both have degree at least two; this improvement uses the
source split while retaining every shared vertical.

**Corollary 44.8 (Thirty-two to thirty-five on the native mask).**
Let $J$ have the five oriented source edges
$ab,ac,cb,ad,db$ and let $s=4,t=2$. For every modulus and every
nontrivial scalar output allowed in §44.1,

$$
32\ \le\ \mathcal A_2(F;J,4,d)
       =\mathcal A_2^{\rm zr}(F;J,4,d)\ \le\ 35.
\tag{44.13}
$$

Here $\kappa_{ab}=4$ and each detour edge has connectivity three.
The prescribed strategy has exact worst-case cap $35$. This does
not settle whether the unrestricted optimum is $32,33,34$ or $35$.

Proof. The actual prism contains four edge-disjoint $a^+$–$b^+$
paths: the upper edge $P_{ab}$, the upper route through $c^+$,
the upper route through $d^+$, and the route from $a^+$ down
$V_a$, across $L_{ab}$ and up $V_b$. Every separating cut must
meet all four. The cut isolating $a^+$ has size four, proving
$\kappa_{ab}=4$. For a detour edge, its direct upper edge, an
alternate upper source route, and the route using the two endpoint
verticals and its direct lower edge are three edge-disjoint paths.
One source endpoint has degree two, so the isolating upper cut has
size three. Thus all those connectivities are three.

With $m=5$, the lower bound is $2\cdot5\cdot3+2=32$.
The stalled prefix has length $30+1=31$, followed by at most four
cut probes, for $35$. A stall on $ab$ with the balanced zero/unit
pattern forces four more probes for this prefix strategy. All these
queries are physical segments or one of the four original verticals.
The graph remains the same $94$-edge, $78$-vertex mask of
[Corollary 43.3](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#434-the-actual-shared-edge-double-triangle).
QED.

At the same native stretch, $t=3$ is recoverable and Theorem 44.2
gives $\mathcal A_3\ge2\cdot5\cdot4+3=43$. Neither the long-
stretch hypothesis $s\ge7$ nor the even-stretch hypothesis $s=6$
holds there, so no matching radius-three cap follows from these
strategies. The predecessor's fixed scalar formula supplies an upper
bound $70$ at $t=3,s=4$, while (44.13) is the new radius-two
improvement. No exact multi-error full-current cap is asserted.

### 44.8. The retained CSS label and modular Hodge context

The scalar mark is the supported homology label of the retained
realization when the antecedent inclusion is
$H_1(X;\mathbb Z)=\mathbb Z/n[u]$ and
$i_*[z]=cH(z)[u]$. With $q$-level edge qudits put
$g=\gcd(n,q)$. The actual supported logical-$Z$ label lies in
$\mathbb Z/g[u]$ and has order $r_c=g/\gcd(g,c)$.
[Proposition 30.2](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#302-the-retained-integer-boundary-and-the-physical-css-code)
uses the existing integer simplicial boundary maps to identify this
label and the trivial supported logical-$X$ quotient. Consequently,
if $r_c>1$ and $r_c\mid d$, the results above apply to classical
physical-input readout of that very label. If $r_c=1$ the label is
constant and has cap zero, so it is excluded from the nontrivial
lower bounds.

For example keep exactly the native $X$ of §43.5 at $p=3,k=2$.
Replies modulo nine and its nine-level label $3H[u]$ have $r_c=3$;
the latter therefore has native two-substitution cap in $[32,35]$.
Its three-level supported label is identically zero. This changes
the classical error budget without changing a face, check, edge qudit
or vertical. It does not turn the adaptive classical strategy into
a quantum error-correction channel. The CSS construction of commuting
checks is classical background [S4–S5]; exact quantum recoverability
uses an operator-compression condition [S6], as in the predecessor.

Likewise the modular response antecedent uses the actual integer
boundaries of $X$:

$$
B_1B_2=0,\qquad
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
A_p^{-1}=\sum_{j=0}^{k-1}(-p\Delta_1)^j
\quad\text{over }\mathbb Z/p^k.
\tag{44.14}
$$

The combinatorial Laplace operator is standard [S7]. The finite-ring
inverse and its same-complex interpretation are the explicit
[Theorem 39.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#39-a-local-modular-hodge-response-preserving-the-actual-css-class)
antecedent: multiplication of the series gives the identity modulo
$p^k$, and for a cycle $x$, $A_px-x=B_2(pB_2^{\mathsf T}x)$ is
an actual boundary. Thus the full ambient response is equivalent,
by probe-free invertible postprocessing, to the full residue current.
The scalar results here recover its class label, not that full vector.
Class preservation does not identify different currents. For example,
zero and the physical circuit with $+1$ on $U_{ab}$, $-1$ on
$Q_{ab}$ and its forced endpoint verticals have the same gain zero,
but different currents and, by (44.14), different full responses.
No real harmonic projection or scalar heat-return interpretation is
used in the cut proof.

### 44.9. Sources, attribution and verification boundary

The mathematical source is the supplied owner proof
`../marked-gain-adaptive-owner-proof.txt`, entitled *Exact long-stretch
adaptive cap for arbitrary static substitutions*. Its SHA-256 is
`a81f068f06a2c8c85a763e9c47485c8bf61b8e6b348d844207d52c23f38836d9`.
Its contribution is the arbitrary-budget causal bound, the repetition
cap, the even-stretch stall and the prism-cut continuation argument.
This continuation supplies their complete static-word proofs, the
affine physical lift and the explicit conditional minimax scope.
These are owner-source and repository-derived results; no
literature-wide priority claim is made.

The predecessor was read at commit
`4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd` only. Its Git blob is
`9023f056310551f088962eae2d5e4aad50dba19a`, and its SHA-256 is
`474937a9343222180168a826ffcc479e86db0c1050de3de7e0723675a7a30717`.
Its final anchor remains in that predecessor. This new volume has its
own empty terminal anchor, so later continuation can be appended
without extending a previous mathematical atom.

| Source | Exact use and literature status |
| --- | --- |
| [S1: pinned §43.1 and Theorems 43.1–43.2](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#431-signed-physical-coordinates-and-static-errors) | `repo-derived`: actual coordinates, all-cyclic integral lifting, static-word and randomized-cap conventions, and the one-error comparison. |
| [S2: pinned Theorem 33.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#33-all-substitution-radii-at-a-fixed-physical-stretch) | `repo-derived`: fixed scalar counts and recoverability at a held-fixed stretch; not the new adaptive upper bound. |
| [S3: pinned Proposition 30.2, §39 and §43.5](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md#435-transfer-on-the-retained-simplicial-complex) | `repo-derived`: the same-complex CSS label and modular response; §44.8 explains which output is inherited. |
| [S4: A. R. Calderbank and P. W. Shor, *Good Quantum Error-Correcting Codes Exist*, Phys. Rev. A 54 (1996), 1098–1105](https://doi.org/10.1103/PhysRevA.54.1098), [original preprint](https://arxiv.org/abs/quant-ph/9512032) | `literature-attested`: the CSS code construction context; it supplies no static physical-query cap claimed here. |
| [S5: A. M. Steane, *Multiple-Particle Interference and Quantum Error Correction*, Proc. R. Soc. Lond. A 452 (1996), 2551–2577](https://doi.org/10.1098/rspa.1996.0136), [original preprint](https://arxiv.org/abs/quant-ph/9601029) | `literature-attested`: the complementary CSS construction context; composite support and the present mask use the pinned proofs. |
| [S6: E. Knill and R. Laflamme, *Theory of quantum error-correcting codes*, Phys. Rev. A 55 (1997), 900–911](https://doi.org/10.1103/PhysRevA.55.900), [original preprint](https://arxiv.org/abs/quant-ph/9604034) | `literature-attested`: exact quantum error-correction conditions, not equivalence of adaptive classical queries and quantum recovery. |
| [S7: D. Horak and J. Jost, *Spectra of combinatorial Laplace operators on simplicial complexes*, Adv. Math. 244 (2013), 303–336](https://doi.org/10.1016/j.aim.2013.05.007) | `literature-attested`: combinatorial up/down Laplace background. The finite-ring geometric inverse in (44.14) is the cited repository antecedent, not a claim inferred from real spectral Hodge theory. |
| Supplied owner proof and Theorems 44.2–44.6, Corollaries 44.7–44.8 | `repo-derived`: the present ordinary proofs and their exact output/continuation scopes. No item is labeled `suspected-novel` on the basis of a literature-priority search. |

Production used the pinned
[`theory-volume-template` skill](https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/skills/theory-volume-template/SKILL.md)
and its new-volume and append skeletons. One Codex worker edited the
supplied owner argument and performed the checks in its assigned
attempt directory. There was no delegated or independent review seat,
blind parallel review or Pro consensus in this manuscript task. The
worker's direct checks are source identity, the proof quantifiers,
physical path/cut lifts and the finite corroboration described below;
they are not an independent authorship claim for the owner proof.

The companion finite verification enumerates small cyclic repetition
words, constructs the native physical graph and its prism, enumerates
all separating prism cuts, and expands avoiding prism paths into
integral physical circuits for every contracted query set below the
relevant cut size. It checks boundary, gain, physical avoidance and
the balanced-prefix discrepancy counts. It also checks the cut-sum
identity on explicit integral currents with nonzero source totals.
These finite cases corroborate implementations of the arguments;
the universal graph, budget and modulus statements follow from the
proofs, not from those finite enumerations.

No Lean/kernel compilation, repository build, atom intake, worktree,
repository edit or publication is part of this artifact. The precise
remaining global native radius-two question is whether a different
initial policy improves $35$ to $32$, $33$ or $34$, or a stronger
global converse raises $32$. At native radius three the present
result is the lower bound $43$, not an exact cap. The full-current
and full modular-response tasks retain their separate scopes.

## 追加锚（本行以下为增补区）
