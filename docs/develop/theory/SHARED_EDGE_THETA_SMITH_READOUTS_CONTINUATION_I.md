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

## 45. Native two- and three-substitution readouts: achieved caps and current obstructions

This append continues §44 at Theory commit
`d35b75551d6312643ee33402403211bdfb457d6a`. It improves the native
two-substitution marked-gain upper bound from $35$ to $33$ and gives
full-current strategies at both native budgets. On the unchanged
stretch-four double triangle, the resulting unrestricted intervals are

| Static substitutions $t$ | Full residue current | Each nontrivial marked gain or scalar zero test specified below |
| --- | --- | --- |
| $2$ | $34\le\mathcal A^{\rm cur}_2\le36$ | $32\le\mathcal A_2(F)\le33$ |
| $3$ | $44\le\mathcal A^{\rm cur}_3\le45$ | $43\le\mathcal A_3(F)\le45$ |

Every upper endpoint is achieved by a deterministic physical-query
policy. The lower endpoints hold also for private randomized,
pointwise zero-error policies with a uniform almost-sure hard cap.
The fixed-first-stage caps $33$, $36$ and $45$ proved here are exact
within their respective architectures; they are not asserted to be
unrestricted optima. A separate arbitrary-budget converse gives the
full-current parity and vertex-cover obstructions. No conclusion of
§44 is retracted: its $35$-probe prescribed strategy retains its
conditional optimality, and its historical open intervals are advanced
by a different first stage here.

### 45.1. The same physical inputs and the two output tasks

Let $J$ be a finite nonempty simple source graph, with $m$ edges,
head-positive oriented incidence matrix $D$, and minimum vertex-cover
size $\nu(J)$. For $e:v\to w$, retain the internally private paths
$U_e,P_e:v^+\to w^+$ and $L_e,Q_e:v^-\to w^-$ of lengths
$(s,s+1,s,s+1)$. At each source vertex there is one actual shared
vertical $V_v:v^-\to v^+$. Every segment is a distinct physical
coordinate, queried at most once. Normalize replies by the known
orientation signs. Path coefficients of a circulation then satisfy

$$
T=U+P+L+Q,\qquad S=U+P,\qquad
DT=0,\qquad V=-DS,\qquad H=\sum_e(U_e+Q_e).
\tag{45.1}
$$

Work over $R=\mathbb Z/d$, $d\ge2$. An honest input is the reduction
of an integral circulation on this literal mask, extended by zero on
a fixed finite ambient edge set. A substituted word on that ambient
set differs from the honest word at at most $t$ coordinates. Both
the input and the whole substituted word are fixed before any private
seed. Errors outside the mask consume the same budget.

Write $\mathcal A_t^{\rm cur}(J,s,d)$ for the minimum adaptive hard
cap for recovering the full residue current. For a scalar output
$F$, write $\mathcal A_t(F;J,s,d)$. The allowed nontrivial scalar
outputs are $H\bmod d$, $H\bmod r$ for $1<r\mid d$, and the zero
test of either. More generally, the mark $cH\in\mathbb Z/g$ and its
zero test are included when

$$
r_c=\frac{g}{\gcd(g,c)}>1,\qquad r_c\mid d.
\tag{45.2}
$$

Indeed its values are in bijection with $H\bmod r_c$, and its zero
status is exactly that of this residue. A constant mark has cap zero.
If its actual order does not divide $d$, the integral inputs zero
and $d$ times a unit-gain connector have identical honest replies
and different marks, including different zero status. Such an output
is not identifiable even at budget zero.

The native source has oriented rows $ab,ac,cb,ad,db$ and $s=4$.
It has $90$ horizontal segments, four shared verticals, $78$ vertices
and cycle rank $17$. Its source totals have the form
$(-x-y,x,x,y,y)$. We omit $(J,4,d)$ from the native cap notation.

**Lemma 45.1 (Legality, distance and fixed-word reduction).** Equations
(45.1) describe exactly the allowed residue circulations, and every
solution lifts integrally. The full physical code has minimum distance
$2s+1$. Thus the full-current and allowed nontrivial scalar tasks are
identifiable exactly when $t\le s$. For each of these tasks, the
deterministic and zero-error randomized hard caps coincide. A partial
transcript on distinct coordinates is compatible with a candidate
precisely when its discrepancy count on that transcript is at most $t$.

Proof. Path-internal conservation gives constant coefficients; upper
and lower source conservation give $DS+V=0$ and $D(T-S)-V=0$.
For lifting, express $T\in\ker D$ in the fundamental-circuit basis
of a source spanning forest. This works over $R$: after eliminating
the nonforest coefficients, a remaining forest circulation vanishes
by leaf deletion. Lift those circuit coefficients to integers, lift
$U,P,L$ freely, and set $Q=T-U-P-L$ and $V=-D(U+P)$ over the
integers. No division by a nonunit is involved.

A simple physical circuit uses whole horizontal paths. It cannot use
only verticals, which form a matching, or only one horizontal path,
which joins distinct source vertices. With two horizontal paths,
source simplicity forces the same row. In one layer their total
length is $2s+1$; across layers they also use both endpoint verticals
and have length at least $2s+2$. With at least three horizontal paths
the length is at least $3s\ge2s+1$. Every nonzero residue circulation
has a circuit in its nonzero support, since a forest support vanishes
by leaf deletion. Its weight is therefore at least $2s+1$, attained
by $U_e-P_e$, a unit-gain connector. Full-word nearest-current
decoding is unique when $2t<2s+1$. When $t>s$, split that connector's
support into two sets of size at most $t$ to obtain one word within
budget of both it and zero. These inputs differ for every stated
nontrivial scalar output as well as for full current.

To complete a compatible transcript, use its displayed replies on
queried coordinates and the candidate's honest values elsewhere.
This is a fixed whole word with exactly the displayed discrepancies.
For a deterministic policy it follows the same transcript by induction
on the successive queries. Consequently a decision-tree converse may
select a finite branch and then complete a static word; it need not
assume an adversary changing the word during an experiment.

Finally, the finite ambient set and finite ring give finitely many
residue-current/whole-word pairs. Choose one integral representative
per residue current. Intersect the probability-one correctness and
uniform-cap events for all legal pairs. Any seed in this intersection
gives a deterministic policy correct on all pairs with the same cap.
All specified outputs are functions of the residue current. This
proves the equality of caps, without allowing an actual word to depend
on the experiment's private seed. QED.

### 45.2. Arbitrary-budget parity and vertex-cover lower bounds

**Theorem 45.2 (Current obstructions at every identifiable budget).**
For every $J,s,d$ above and $1\le t\le s$,

$$
\mathcal A_t^{\rm cur}(J,s,d)\ge
\begin{cases}
2m(t+1)+t+1,&t\text{ odd},\\
2m(t+1)+\nu(J)+t,&t\text{ even}.
\end{cases}
\tag{45.3}
$$

For each allowed nontrivial scalar output,

$$
\mathcal A_t(F;J,s,d)\ge2m(t+1)+t.
\tag{45.4}
$$

The same statements hold for the randomized hard caps. They are
conditional on identifiability; at $t>s$ the caps are infinite.

Proof. Put $K=t+1$. On each row use the two layer connectors
$U-P,L-Q$ and the four cross-layer path-pair rectangles, the latter
closed by the two actual endpoint verticals prescribed by (45.1).
All six are integral physical circuits with coefficients $\pm1$ on
their supports and zero on other rows. For full current all six
distinguish their input from zero. For scalar output use just
$U-P,L-Q,U-L,P-Q$; each has gain $1$ or $-1$.

Follow zero replies under a correct deterministic policy. It cannot
stop before each relevant witness has at least $K$ support hits:
otherwise that circuit and zero both fit, using at most $t$ changes.
Let $B$ be the first query at which all these obligations hold. The
$2m$ layer connectors have pairwise disjoint horizontal supports, so
$B\ge2mK$.

We first record the delayed-witness argument. Choose a witness $C$
receiving its $K$-th hit at the pending query $B$. Give zero replies
before $B$, then the honest values of $C$ from $B$ onward. The
resulting fixed word for $C$ has exactly $K-1=t$ discrepancies.
Through query $B+t-1$, zero also fits: at most $t$ replies since
$B$ can be nonzero. Completing that prefix honestly for zero makes
a second legal static word. Hence at least $B+t$ queries are needed.
This already proves (45.4), including the zero tests and every
nontrivial quotient, because the witness gain is a signed unit.

For full current suppose first that $K$ is odd. Let $W$ be the source
vertices whose verticals have been queried by $B$, and let $u(W)$
count the source rows with neither endpoint in $W$. Every row has
at least $K$ upper-connector and $K$ lower-connector horizontal hits.
An uncovered row cannot have exactly $2K$ horizontal hits. If it
did, each connector count would be exactly $K$, so its smaller upper
path count and smaller lower path count would each be at most
$(K-1)/2$. The rectangle between these two paths, with neither
endpoint vertical queried, would have at most $K-1$ hits. Thus

$$
B\ge2mK+|W|+u(W)\ge2mK+\nu(J).
\tag{45.5}
$$

For the second inequality, add one endpoint of every uncovered row
to $W$ to obtain a vertex cover. Applying the delayed witness proves
the even-$t$ line of (45.3).

Now suppose $K$ is even. If $B>2mK$, the delayed witness gives
$2mK+t+1$ immediately. If $B=2mK$, there are no vertical or ambient
queries by $B$, and every layer connector has exactly $K$ hits.
For one row write its four path counts as $(u,p,l,q)$. All cross
rectangles have at least $K$ hits, so

$$
\min\{u,p\}+\min\{l,q\}\ge K,\qquad
u+p=l+q=K.
\tag{45.6}
$$

Each minimum is at most $K/2$, forcing
$u=p=l=q=h=K/2$ on every row.

Let $j$ be the path receiving the pending query $B$, on row $e$.
Reply $+1$ there in path orientation, with earlier replies zero.
For each of the other three paths $k$ in that row there is a circuit
$C_{jk}$ with coefficient $+1$ on $j$, $-1$ on $k$, and its forced
verticals. Its discrepancy count before $B$ is
$(h-1)+h=K-1=t$. Among these circuits take the same-layer partner
and one cross-layer partner. Their supports outside $j$ are disjoint:
the former uses only its other horizontal path, and the latter uses
a different path and the two endpoint verticals.

For the next $t$ queries answer $+1$ while the query remains on $j$.
At the first query outside $j$, if there is one, select one of these
two circuits that is zero there and follow it thereafter. Through
$B+t$ this circuit still has cost $t$, while zero has cost at most
$t$, since at least one of the $t+1$ replies beginning at $B$ was
zero. Their full currents differ. If all $t$ subsequent queries stay
on $j$, all three circuits $C_{jk}$ remain compatible and distinct
through $B+t$. If too few unused segments of $j$ exist, the first
alternative is forced. In either case ambiguity persists through
$B+t$, proving the odd-$t$ line. Each finite branch just constructed
has the static completions of Lemma 45.1. That lemma also transfers
all these converses to randomized policies. QED.

### 45.3. A thirty-three-probe two-substitution marked-gain policy

**Theorem 45.3 (Native scalar cap with a fixed thirty-probe stage).**
At $s=4,t=2$, query $(U,P,L,Q)=(2,1,1,2)$ distinct segments on
each native row. This thirty-probe first stage admits a continuation
of at most three physical probes that recovers $H\bmod d$, hence
every allowed scalar output. For each nontrivial scalar output and
its zero test, the minimum worst-case total cap with this exact first
stage is $33$, including zero-error randomization.

Proof of the upper bound. Retain every residue current with initial
discrepancy cost at most two. The set is finite and contains the
honest current. A flag is a disagreement between the two samples of
one $U$ or $Q$ path. There are at most two flags.

The initial projection has gain distance at least three. A circulation
difference with at most two nonzero queried coordinates can change
only singly sampled $P,L$ paths, which have gain zero, or exactly one
twice-sampled $U,Q$ path. The latter changes just one row total,
contradicting $DT=0$ because an incidence column has unit entries.
Thus any two candidates with different gains have combined initial
discrepancy cost at least three.

With two flags, every candidate spends one error at each and has no
remaining budget. All other path coefficients are honest. A flagged
coefficient must be one of its two replies; a third value costs two
at that flag. If the flags lie on distinct rows, their two source
incidence columns are independent over $R$: two distinct edges of a
simple graph form a forest, and leaf elimination applies. Conservation
fixes both flagged coefficients. If the flags lie on one row, its
total is fixed by the other rows, and hence the sum of the two flagged
coefficients is fixed. That sum is their contribution to $H$. No
further probe is needed.

With one flag on path $j$, every other gain path has its unanimous
coefficient in all candidates: changing its two samples would cost
two in addition to the flag's one. Distinct gains therefore have
distinct $j$ coefficients. Query two fresh segments of $j$, stopping
earlier if the gain becomes unique. A distinct-gain pair differs on
both new coordinates, so its combined new discrepancy cost is at
least two. With the initial distance three this exceeds the combined
budget four. The gain is unique by probe $32$. A short $U$ has the
two unused segments required; a long $Q$ has three.

With no flags, write the $U,Q$ consensuses as $u_e,q_e$, the $P,L$
single replies as $p_e,l_e$, and put

$$
F_e=u_e+p_e+l_e+q_e,\qquad H_0=\sum_e(u_e+q_e).
\tag{45.7}
$$

A candidate whose gain differs from $H_0$ changes exactly one gain
path, spending both errors on its two old samples and changing no
other reported path. Consequently, for a row $e$ and $\delta\ne0$,

$$
DF=\delta D_e,\qquad H=H_0-\delta,
\quad\text{with the changed path }U_e\text{ or }Q_e.
\tag{45.8}
$$

The two nonzero divergence positions identify at most one row by
source simplicity, and their signed entries determine $\delta$.
If no such row exists, return $H_0$. Otherwise the only possible
gains are $H_0$ and $H_0-\delta$. Every candidate of the latter
gain has spent both errors. Every candidate of gain $H_0$ keeps all
$U,Q$ consensuses and has initial cost at least one, since $DF\ne0$.

Query a fresh $U_e$ segment. An answer different from $u_e$
eliminates the changed-$Q$ candidate and saturates every surviving
$H_0$ candidate. A second fresh $U_e$ is then truthful for all
survivors and distinguishes the gains. If instead the first answer
is $u_e$, the changed-$U$ candidate is eliminated. Query fresh $Q_e$.
Answer $q_e$ leaves only $H_0$. Any other answer saturates every
surviving $H_0$ candidate, so a second fresh $Q_e$ truthfully
distinguishes the gains. This uses at most three additional probes.
Each short $U$ uses at most four segments and each long $Q$ at most
four. The argument works for arbitrary nonzero $\delta$, including
nonunits and elements of order two.

Proof of fixed-stage necessity. Give the first stage the single
nonzero reply $P_{ab}=1$, all other replies being zero. Four compatible
currents are

$$
\begin{array}{c|c|c}
\text{current}&\text{initial cost}&H\\ \hline
Z=0&1&0\\
C=P_{ab}-L_{ab}&1&0\\
A=P_{ab}-U_{ab}&2&-1\\
B=P_{ab}-Q_{ab}&2&-1.
\end{array}
\tag{45.9}
$$

All include their actual forced verticals. On a first additional
$U$ query in that row, answer zero, retaining $Z,B$. On a $Q$ or
$L$ query, answer zero, retaining $Z,A$. On a $P$ query, answer one,
retaining $C,A$. At either endpoint vertical, $Z,A$ have common value
zero; answer that value. At any other coordinate answer zero, again
retaining such a pair. In each case a gain-zero candidate still has
cost one and a gain-minus-one candidate has cost two. On any second
additional query, answer according to the latter. The former then
has cost at most two, so both fit. Their residues and zero statuses
differ for every nontrivial allowed scalar mark. Two additional
queries cannot suffice. Static completion and the finite-seed argument
give the claimed deterministic and randomized architectural equality.
QED.

### 45.4. Physical list continuation and forest bookkeeping

**Lemma 45.4 (Weighted continuation on actual coordinates).** Suppose
the full physical code has distance greater than $2t$. After an
initial transcript let its compatible current list have costs $c_i$
and weight sum

$$
W=\sum_i(t-c_i+1).
\tag{45.10}
$$

There is a deterministic continuation recovering the full current
in at most $W-1$ further physical probes. Moreover, if the unqueried
mask edges form a forest, contraction of just that forest gives a
graph $H_S$ in which the list can be enumerated as the error vectors
$E$ of weight at most $t$ satisfying
$\partial_{H_S}E=\partial_{H_S}r$, where $r$ is the initial reply
vector on the selected edges $S$.

Proof. Retain exactly the candidates of current accumulated cost at
most $t$, with weight $t-c_i+1$. If two distinct candidates remain,
they differ at an unqueried actual coordinate. Otherwise their entire
distance would be at most their combined discrepancy cost on queried
coordinates, at most $2t$. Query such a coordinate, choosing the first
in a fixed ordering. For every reply at least one of the two candidates
incurs a discrepancy. The total weight drops by at least one, deleting
any candidate when its weight reaches zero. On a legal branch the
honest candidate remains with weight at least one. Hence $W-1$
queries suffice to leave a unique current.

For the contraction assertion, the restriction of a circulation to
$S$ is a circulation on $H_S$. Conversely, the latter lifts uniquely
over the omitted forest: in each forest component the total required
boundary is zero, and successive leaf equations determine all omitted
edge values. Thus restriction is an isomorphism of circulation modules
over $R$. With $E=r-x|_S$, its boundary equation is precisely the one
stated, and its weight is the candidate's initial discrepancy cost.
This contraction only enumerates candidates. Every subsequent query
in the continuation is still an unused original physical coordinate;
neither a contracted edge sum nor a copied vertical is queried. QED.

### 45.5. Thirty-six probes for two-substitution full current

**Theorem 45.5 (Native current cap with a fixed thirty-two-probe stage).**
At $s=4,t=2$, take $(U,P,L,Q)=(1,2,1,2)$ samples per native row
and query the two actual verticals $V_a,V_b$. This thirty-two-probe
stage admits a full-current continuation of at most four physical
probes. Its exact worst-case total cap is $36$, also for zero-error
randomization.

Proof of the upper bound. The omitted mask edges form a forest.
Contracting them leaves core vertices $a^+,a^-,b^+,b^-,c,d$,
where only the unqueried verticals at $c,d$ have been contracted.
The ten selected $U,L$ edges and the two queried verticals form the
octahedron $K_{2,2,2}$, with nonadjacent pairs
$(a^+,b^-),(a^-,b^+),(c,d)$. Alongside each of its ten horizontal
core edges is a private two-edge $P$ or $Q$ path. The contracted
graph $H_S$ therefore has $16$ vertices and $32$ edges. In particular
it is simple; neither $a^+$ and $a^-$ nor $b^+$ and $b^-$ have
been identified.

Let $\beta=\partial r$. Any error of weight at most two is supported
on a forest. If $\beta$ has exactly two nonzero vertices $v,w$,
the error is their single edge, if present, or a two-edge path through
a common neighbor. Once the support is fixed, the coefficients are
unique by leaf equations, even over a composite modulus. A single
edge has weight two in (45.10); a two-edge error has weight one.
An adjacent horizontal core pair has three common neighbors, an
adjacent vertical core pair has two, and a nonadjacent core pair
has four. If an endpoint is a private middle vertex there are at
most two common neighbors. It follows that in this case

$$
W=2\,\mathbf1_{\{vw\in E(H_S)\}}+|N(v)\cap N(w)|\le5,
\tag{45.11}
$$

and the list has at most four currents. If $\beta$ has three nonzero
vertices, an error must be a two-edge path on those vertices, with
at most three choices of center. If it has four, there are at most
three matchings. All these errors cost two and have weight one.
If $\beta=0$, only the empty error occurs: a nonempty forest-supported
flow cannot have zero boundary. Its weight is three. No error of
size at most two has any other boundary support. This includes the
case where two nonunit edge values cancel at a path's middle vertex.
Thus $W\le5$ for every legal initial word. Native full distance is
nine, greater than four, so Lemma 45.4 supplies at most four further
physical probes.

Proof of fixed-stage necessity. Give the stage the single nonzero
reply $U_{ab}=1$. The following four currents are compatible:

$$
\begin{array}{c|c}
\text{current}&\text{initial cost}\\ \hline
Z=0&1\\
A=U_{ab}-P_{ab}&2\\
B=U_{ab}-U_{ac}-U_{cb}&2\\
C=U_{ab}-U_{ad}-U_{db}&2.
\end{array}
\tag{45.12}
$$

Their actual verticals are all zero. The three nonzero currents have
coefficient one on $U_{ab}$ and pairwise disjoint supports outside
that path. Consequently every informative additional coordinate
either separates $Z$ from the other three or singles out one of
$A,B,C$. After its fixed sign normalization the query is binary.

If the first further query separates $Z$, answer one. All four
candidates now have cost two. Two remaining queries cannot identify
four saturated states using only one-versus-three partitions: a
worst first branch leaves three states for one binary query. If the
first query singles out one of $A,B,C$, answer zero. This leaves
$Z$ of cost one and two saturated alternatives. A next $U_{ab}$
query answered one leaves three saturated states for one query.
A query singling out one of the saturated alternatives, answered
zero, leaves $Z$ of cost one and the other alternative of cost two;
no final single query can separate them, since answering according
to the latter raises the former's cost by at most one. A constant
query supplies no information. Thus three additional queries fail,
whereas four suffice by the upper bound. The completions and
randomized reduction are those of Lemma 45.1. QED.

### 45.6. Forty-five probes for three-substitution full current

**Theorem 45.6 (Native current cap with a fixed forty-probe stage).**
At $s=4,t=3$, query two distinct segments of each of the twenty
horizontal paths, and no vertical. This forty-probe stage admits
a full-current continuation of at most five physical probes. Its
exact worst-case total cap is $45$, also for zero-error randomization.
The upper-bound construction works on every finite simple source
at stretch $s\ge4$, with total cap $8m+5$.

Proof of the upper bound. The omitted edges form a forest: removing
two segments from each horizontal path leaves only path fragments
attached to the source copies and their vertical matching. After
contraction, each source row has four private two-edge paths between
its source endpoints. Upper and lower copies are identified here
only because their original, still unqueried verticals were contracted.

Orient a selected two-edge path as $v\to i\to w$, and write its
error values as $A_i,B_i$. Its middle-vertex syndrome is the known
value $b_i=A_i-B_i$. Call the path marked if $b_i\ne0$, and let
$k$ count marked paths. An unmarked path is either error-free or
balanced, with $A_i=B_i=\delta\ne0$, at cost two. On a marked
path with $b_i=b\ne0$, the possibilities are

$$
\begin{array}{c|c}
(A_i,B_i)&\text{cost}\\ \hline
(b,0)\text{ or }(0,-b)&1\quad\text{(singleton)}\\
(x,x-b),\ x\notin\{0,b\}&2\quad\text{(split)}.
\end{array}
\tag{45.13}
$$

These equalities are in $R$, with no unit assumption on $b$.
For clarity, the source syndrome equation can also be written
explicitly. If $\beta_v$ is the boundary of the reply vector at a
source vertex, then a path $i$ in row $e:v\to w$ contributes
$D_eA_i-b_i\mathbf e_w$ to that boundary. Consequently

$$
\gamma:=\beta_{\rm source}+\sum_i b_i\mathbf e_{w(i)}
=\sum_iD_{e(i)}A_i.
\tag{45.14}
$$

The right side includes a balanced path with $A_i=\delta$. All
quantities on the left are known. Equations (45.13)–(45.14), with
total cost at most three, exhaust the list. We treat each possible $k$.

Case $k=0$. The error is empty or consists of one balanced path.
When $\gamma\ne0$, simplicity identifies a unique row $e$ and
nonzero $\delta$ with $\gamma=\delta D_e$. There are four candidate
balanced paths in that row, each of initial cost two. Outside the row
all candidates have the same horizontal coefficients. At either
endpoint $v$ normalize its actual vertical reply using the common
outside upper incidence $O_v$:

$$
-D_{ve}(\text{reply on }V_v+O_v)
\quad\text{has honest value }S_e.
\tag{45.15}
$$

The upper-error and lower-error candidates give two $S_e$ values
separated by $\delta\ne0$. Each candidate has at most one remaining
discrepancy. Query both endpoint verticals. If the normalized answers
agree, at least one is honest, so their common value is honest and
fixes the layer. In the upper layer read three fresh $P_e$ segments;
in the lower layer read three fresh $Q_e$ segments. The two candidates
in that layer have distinct coefficients there. Majority among the
three replies identifies the path despite one possible error. These
long paths have at least three unused segments. The excess is five.
If the vertical answers disagree, every survivor has spent its last
error. At most four saturated candidates remain, requiring at most
three separating probes by Lemma 45.4, again excess at most five.
For $\gamma=0$ the empty error is unique.

Case $k=1$. Let the marked path $i$ lie in row $e:v\to w$ with
syndrome $b\ne0$. There is either that marked path alone, or a
singleton there and one balanced unmarked path. Suppose first that
$\gamma$ is supported on $v,w$. Any additional balanced path must
lie in the same row, since otherwise its other endpoint would give
a nonzero coordinate outside $v,w$. The equation fixes a value
$C=A_i+\delta$, where $\delta=0$ for no extra balanced path.
There are three other paths available in the row.

If $C\in\{0,b\}$, there is one singleton-alone candidate of cost
one and at most three singleton-plus-balanced candidates of cost
three. Their weight sum for budget three is at most $3+3=6$;
Lemma 45.4 gives at most five extra probes.

If $C\notin\{0,b\}$, there is one split-alone candidate of cost
two and at most six cost-three candidates: two singleton choices,
each with three balanced-path choices. Query one fresh segment of
$i$. The split candidate's honest coefficient differs from both
singleton coefficients. A reply equal to neither singleton coefficient
leaves only the split candidate. A reply equal to one singleton
coefficient leaves at most three candidates of that singleton type
and the split candidate. The latter has now incurred its third error.
All survivors are saturated, so at most three separating probes
finish. The excess is at most four.

If $\gamma$ has a nonzero coordinate outside $v,w$, all candidates
are singleton-plus-balanced and cost three. For each of the two
singleton choices, (45.14) identifies at most one other row $f$ and
its balanced coefficient, by simplicity and the two nonzero incidence
entries. There are at most four path choices in $f$, and $f\ne e$.
A fresh $i$ segment truthfully fixes its singleton choice. The
remaining candidates agree outside $f$. One unused actual endpoint
vertical of $f$, normalized as in (45.15), truthfully fixes the layer;
one fresh $P_f$ or $Q_f$ segment fixes the path within that layer.
The excess is at most three.

Case $k=2$. There is no room for an unmarked balanced path. Each
marked path is a singleton, except that at most one may be split.
If the two source rows differ, their incidence columns are independent
by two-edge forest elimination. Equation (45.14) fixes both $A$
values, hence the error vector uniquely.

If their row is the same, write the equation as $A_i+A_j=C$.
There are $n\le2$ singleton/singleton solutions, each of cost two:
each of the two choices for $A_i$ permits at most one for $A_j$.
For a solution with one split, choose which path is split and one
of the other path's two singleton values, giving four possibilities
before excluding invalid splits. Each singleton/singleton solution
makes exactly two of those possibilities invalid. Thus at most
$4-2n$ cost-three solutions remain. Their total weight is at most
$2n+(4-2n)=4$, so three further probes suffice.

Case $k=3$. All three marked paths are singletons; every candidate
costs three. Read one fresh segment of each marked path. These replies
are truthful and determine all three singleton choices, hence the
full current, using three additional probes. Case $k>3$ is infeasible.

The cases exhaust every legal initial word and give excess at most
five. Short paths have two unused segments at $s=4$, long paths
have three, and the only threefold repetition used above is on a
long path. Native distance nine, and more generally distance
$2s+1\ge9$, justifies every use of Lemma 45.4. Normalization of a
shared vertical is used only after the outside coefficients agree
across all surviving candidates. It never assumes an unknown report
truthful or supplies an independent copy of a vertical.

Proof of fixed-stage necessity. Give both sampled $U_{ab}$ segments
reply one and all other first-stage coordinates reply zero. Four
compatible currents, each of initial cost two, are

$$
Z=0,\qquad A=U_{ab}-P_{ab},\qquad
B=U_{ab}-L_{ab},\qquad C=U_{ab}-Q_{ab}.
\tag{45.16}
$$

Each has one remaining discrepancy, and all four full-current targets
are distinct. At any physical or ambient coordinate their honest
values have at most two possibilities: zero and a fixed signed unit,
or just one common value. A putative four-query continuation can
therefore be restricted to a binary reply tree. At a node with two
honest values use those two replies; if all four currents agree, use
that common reply and any distinct residue as the two branches.

For each candidate, its honest continuation and the four continuations
obtained by flipping exactly one of the four binary replies and then
answering honestly give five distinct depth-four binary strings.
Distinctness follows from their first flipped position, even though
later queries are adaptive. Each string has a fixed whole-word
extension with at most one additional error, because coordinates
are not repeated. A policy stopping earlier may be padded to depth
four by unused physical queries, retaining its answer. Correctness
would require disjoint sets of at least five strings for the four
different currents. But $4\cdot5=20>2^4=16$. Thus four additional
queries cannot suffice. This restriction to legal binary replies is
valid for every $d\ge2$, regardless of the other available residues.
Lemma 45.1 gives the randomized assertion. The upper bound supplies
five, establishing the exact architectural cap. This packing argument
concerns four full currents, not their two-valued gain partition. QED.

### 45.7. The native intervals and the four-error separation

**Corollary 45.7 (Achieved native bounds with distinct output scopes).**
For every $d\ge2$ on the same native $94$-edge mask,

$$
34\le\mathcal A_2^{\rm cur}\le36,\qquad
44\le\mathcal A_3^{\rm cur}\le45.
\tag{45.17}
$$

For each nontrivial scalar output $F$ of §45.1, separately,

$$
32\le\mathcal A_2(F)\le33,\qquad
43\le\mathcal A_3(F)\le45.
\tag{45.18}
$$

All caps equal their randomized counterparts. At four substitutions,

$$
\mathcal A_4^{\rm cur}\ge56,
\tag{45.19}
$$

whereas the antecedent native nontrivial scalar cap is exactly $55$.
Neither (45.17) nor (45.19) is an assertion of an exact unrestricted
full-current optimum.

Proof. The native source has $m=5$ and $\nu(J)=2$: the pair
$\{a,b\}$ covers all rows and no single vertex does. Equation
(45.3) gives $30+2+2=34$, $40+3+1=44$, and $50+2+4=56$.
Equation (45.4) gives $32$ and $43$. Theorems 45.3, 45.5 and 45.6
give the displayed achieved upper bounds, with the radius-three
scalar upper bound obtained by computing its output from the recovered
current. The four-error scalar equality is the all-cyclic result of
[Theorem 14.1 and §19's precision reduction](SHARED_EDGE_THETA_SMITH_READOUTS.md#14-exact-adaptive-current-readout-over-every-finite-cyclic-modulus)
on this same source, including every nontrivial allowed quotient and
zero test. Lemma 45.1 gives equality with randomized caps. QED.

The architectural equalities proved above are respectively $33$ after
the specified thirty-probe scalar stage, $36$ after the specified
thirty-two-probe current stage, and $45$ after the specified forty-probe
current stage. They do not rule out a different first-stage policy
improving an upper endpoint in (45.17)–(45.18). In particular the
unrestricted two-error scalar choice $32$ versus $33$, and three-error
full-current choice $44$ versus $45$, remain open here.

### 45.8. The actual supported mark and the full modular Hodge response

**Proposition 45.8 (Transfers on the same inputs).** Keep the retained
simplicial complex $X$ and mask inclusion of §§30, 39 and 43.5. If
$H_1(X;\mathbb Z)=\mathbb Z/n[u]$ and $i_*[z]=cH(z)[u]$, then
with $q$-level edge qudits the actual supported logical-$Z$ label has
order

$$
g=\gcd(n,q),\qquad r_c=\frac{g}{\gcd(g,c)}.
\tag{45.20}
$$

When $1<r_c\mid d$, its classical readout and zero test satisfy
(45.18), and the thirty-probe first-stage cap is exactly $33$.
For $r_c=1$ they have cap zero; for $r_c\nmid d$ they are not
identifiable even without substitutions.

For physical replies modulo $p^k$, with $p$ prime and $k\ge1$,
the full modular response $A_pi(z)$ on this same $X$ has exactly
the full-current adaptive cap, unrestricted or with any prescribed
first stage. Thus (45.3), (45.17), (45.19), and the architectural
equalities $36$ and $45$ apply to that full response on the same
input/word pairs.

Proof. The supported label is precisely the antecedent inclusion
label in $\mathbb Z/g[u]$, with order (45.20). Multiplication by
$c$ identifies its possible values with $H\bmod r_c$ and preserves
zero status. This is (45.2); the unit-gain circuits used in the
converses remain nontrivial in every such supported quotient. The
constant and insufficient-precision cases follow from §45.1.

For the response, use the existing integer simplicial boundaries:

$$
B_1B_2=0,\qquad
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
A_p^{-1}=\sum_{j=0}^{k-1}(-p\Delta_1)^j
\quad\text{over }\mathbb Z/p^k.
\tag{45.21}
$$

Multiplication of the finite geometric series gives the identity
modulo $p^k$. For a cycle $x=i(z)$,
$A_px-x=B_2(pB_2^{\mathsf T}x)$ is an actual boundary. In particular
this is the same class-preserving operator as in Theorem 39.1, using
the same vertices, edges, triangles and matrices. From the full
current compute $A_pi(z)$ without queries. From the full ambient
response apply the inverse in (45.21) and restrict to the mask to
recover $z$, again without queries. These operations apply to each
fixed input/word pair and each seed, preserving the exact transcript
and first stage. They prove equality of the two readout tasks, not
only a transfer of one upper bound. QED.

For example, on the unchanged nine-level specialization of §43.5,
the supported label $3H[u]$ has order three. With physical replies
modulo nine it has the scalar intervals (45.18), while the full
current and full response have (45.17). Its three-level supported
label is constant and is excluded from positive lower bounds. Gain
alone does not determine the full response: zero and $U_{ab}-Q_{ab}$
with its forced verticals have equal gain zero but different currents,
hence different responses by invertibility. No scalar real heat
observation, harmonic projection, or adaptive quantum recovery
channel is inferred from these classical static-word policies.

### 45.9. Sources, editorial review and verification boundary

The mathematical source is the supplied ordinary proof *Two- and
three-substitution adaptive readouts on the native double triangle*,
at `../smith/runner/5c0f73a480b10a553e161ae4/attempt-1/proof.txt`
relative to the publication task directory. Its SHA-256 is
`2988af43f0b47a377aa97874bb1aeb2603b03379008530b76789242c381f33a0`.
It supplies the new parity/vertex-cover converse, the three achieved
native strategies, and the fixed-first-stage converses. The proof's
original Theory pin is `4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd`;
this append additionally incorporates the already merged §44 at
`d35b75551d6312643ee33402403211bdfb457d6a`, whose continuation-volume
blob is `2f0fc87b3378bf0844a0fe99b83c4d13e9d00ca2`.

| Source | Exact use and attribution |
| --- | --- |
| Supplied ordinary proof and its saved provenance | Research worker derivation of the results in §§45.2–45.7; edited here into self-contained ordinary proofs. |
| Merged §44, especially Lemma 44.1, Theorem 44.2 and Corollary 44.8 | `repo-derived`: same physical model, fixed-word/private-seed quantifiers, arbitrary-budget scalar antecedent and the earlier native $[32,35]$ interval. The $33$-probe scalar policy uses a different first stage. |
| Preceding volume, §§14–15, 19, 30, 32–33, 39–43 | `repo-derived`: the all-cyclic four-error scalar comparison, actual supported mark, fixed-distance antecedents, full response and one-error comparison. No fixed-readout optimum is substituted for an adaptive one. |
| §§45.2–45.8 above | `repo-derived` ordinary extensions and transfers. No literature-wide priority claim or new literature attribution is made. |

Production followed the
[`theory-volume-template` skill](https://github.com/the-omega-institute/trureturing-source-theories/blob/d35b75551d6312643ee33402403211bdfb457d6a/skills/theory-volume-template/SKILL.md)
and its append skeleton. One Codex worker reviewed and edited the
supplied proof against the local pinned canonical manuscript. There
was no delegated review, independent review seat or Pro consensus.
The edit makes the source-syndrome equation and the arbitrary-alphabet
binary packing restriction explicit. The review found no essential
gap in the ordinary proofs with the stated scopes. The outstanding
mathematical gap is the unrestricted equality question inside each
interval (45.17)–(45.18), not the exactness of the three prescribed
architectures.

The source attempt's saved finite replay constructs the literal
physical mask, checks the forest contractions and contracted graphs,
tests cyclic-ring syndrome families and the scalar continuation,
and checks finite architectural games with their residual budgets.
Those are finite corroborations of the source proof. They were not
rerun for this editorial append; the universal assertions above rest
on the ordinary arguments. No new replay, Lean/kernel verification,
repository build, atom intake, repository edit, worktree creation or
publication is claimed for this artifact. The existing manuscript
bytes, §44 and its terminal anchor are retained; this block is intended
for append-only placement after that anchor.

## 追加锚（本行以下为增补区）
## 46. An unrestricted converse on short physical rows

Use the literal mask of §45.1 for a nonempty simple source graph with $m$ rows. Each oriented source edge has four private horizontal paths $U,P,L,Q$ of lengths $s,s+1,s,s+1$ and the two layers share one physical vertical per source vertex. The corruption budget $t$ counts static coordinate substitutions. Query caps count distinct original coordinates.

**Theorem 46.1 (A short-path lower bound).** Suppose $1\le t\le s$ and $2s+1\le3t$. Every nontrivial scalar readout $F$ of §45.1 requires at least
$$
 A_t(F)=A_t^{\rm zr}(F)\ \ge\ 2m(t+1)+t+1
$$
queries. This includes $H\bmod d$, all nontrivial divisor reductions, and their zero tests. It also includes the marked class $cH$ and its zero test when its nontrivial actual order divides $d$.

*Proof.* Give $U,Q$ gain one and $P,L$ gain zero. For any two different paths $j,k$ on a row put $+1$ on $j$, $-1$ on $k$ and zero horizontally elsewhere, with the forced vertical vector $-D(U+P)$ of §45.1. The resulting $C(j,k)$ is an integral circulation with gain $h(j)-h(k)$. When the paths use the same layer no vertical is used. Otherwise only the two genuine endpoint verticals occur, with signed unit coefficients. For a chosen $j$ the two opposite-gain partners are one same-layer $k_1$ and one cross-layer $k_2$. Away from $j$, the supports of these two circuits are disjoint. The same-gain partner $j'$ gives an integral gain-zero circulation $C(j,j')$. All signed units are nonzero modulo $d\ge2$.

Fix a deterministic policy and follow its zero transcript. Put $K=t+1$. It cannot stop while a row circuit with opposite gains has at most $t$ observed support coordinates, since this circuit and the zero input would both be compatible. Let $B$ be the first query where every opposite-gain circuit has $K$ support hits. The $2m$ same-layer circuit supports are disjoint and imply $B\ge2mK$. If $B\ge2mK+1$, pick a circuit whose $K$-th hit is at $B$, and on this branch give its honest replies at $B$ and afterwards. It has exactly $t$ earlier discrepancies. Through $B+t-1$ the zero input also fits because at most $t$ replies since $B$ have been nonzero. The required cap is at least $B+t$ in this case.

It remains to consider $B=2mK$. Every query through $B$ is horizontal, and every same-layer support has exactly $K$ hits. On each row its counts $(u,p,l,q)$ satisfy $u+p=l+q=K$ and $u+l,p+q\ge K$ by the cross-layer circuits. The latter sum to $2K$ and hence are both equalities. Therefore the counts are $(a,b,b,a)$ with $a+b=K$. Let $j$ be the path hit at query $B$ and let its count at that time be $n$. Its same-gain partner has count $n$ and each opposite-gain partner has count $K-n$. Before query $B$ the circuits $C(j,k_i)$ each have exactly $t$ mismatches and $C(j,j')$ has $2n-1$. All verticals are still unqueried.

At $B$ reply $+1$. For the next $t$ queries keep giving $+1$ while fresh coordinates on $j$ are selected. If there is a first query outside $j$ by $B+t$, one of $C(j,k_1),C(j,k_2)$ vanishes at that coordinate because their supports away from $j$ are disjoint. Reply zero there and then follow that circuit honestly. Through $B+t$ it has only its $t$ previous mismatches, and zero fits because there were at most $t$ nonzero replies since $B$. If all $t$ queries stay on $j$, then $n+t\le |j|\le s+1$ and $n\le\lfloor(t+1)/2\rfloor$ by the hypothesis. Thus $C(j,j')$ fits with its at most $t$ old mismatches and agrees with every new reply, and either $C(j,k_i)$ fits with its $t$ previous mismatches. The compatible gains are zero and a signed unit. On shorter prefixes before any query outside $j$, zero and both opposite-gain circuits are compatible. This excludes stopping before or at $B+t$, as required.

Each displayed branch can be realized by a fixed whole corrupted word. Retain the displayed replies on that branch and complete the unqueried coordinates honestly from either compatible witness. The resulting word differs at no more than $t$ actual coordinates and induces the same branch by determinism. For a zero-error randomized policy, the ambient coordinate set, reply ring and set of residue input/word pairs are finite. All stated readouts depend only on such residues, including the marked class under the order hypothesis. The intersection over these pairs of its probability-one correctness and hard-cap events has probability one. Fixing a seed in that intersection gives a deterministic policy simultaneously correct on all pairs with the same cap. This proves the same lower bound and equality of the deterministic and randomized minima. $\square$

**Corollary 46.2 (Native three substitutions and the same logical label).** For the native theta source of §45, $m=5$, $s=4$, $t=3$. Every nontrivial scalar readout in Theorem 46.1 has cap in $[44,45]$, where the upper endpoint follows from Theorem 45.6 by scalar postprocessing. In particular the lower bound applies to the actual supported CSS label $3H[u]\in\mathbb Z/9[u]$ and its zero test on the same complex of Proposition 45.8. Recovery of the full physical modular Hodge response from the original masked coordinate oracle inherits the same lower bound, since that response determines the current and hence its class.

*Proof.* The length condition is $9\le9$ and the lower bound is $2\cdot5\cdot4+3+1=44$. The CSS transfer uses that the marked class has order three, so the two compatible gains zero and a signed unit yield distinct actual labels. More generally, for $c=p^{k-1}$ and $n=p^k$ the same transfer holds at precision at least $p$ when the qudit level contains the full $p^k$ component. On the retained complex the physical Hodge operator $I+p\Delta_1$ is invertible modulo $p^k$ by the finite geometric sum. On a cycle its difference from the identity is the boundary $B_2(pB_2^{\mathsf T}x)$. The compatible witnesses thus remain distinct in class under that operator. The access model here still returns the original substituted mask coordinates, with the response computed at the output. Applying the inverse of the response operator to that output recovers the class. Coordinate queries directly to the transformed vector constitute a separate access model. $\square$

The unrestricted gap between 44 and 45 remains open. The new lower bound is the independent Codex CLI proof *Unrestricted short-path obstruction for the native theta prism*, with the fixed-word and finite-seed quantifiers retained.

## 追加锚（本行以下为增补区）

## 47. Noisy continuation on the common-edge prism

Use the physical theta prism and the path notation $U_e,P_e,L_e,Q_e,V_v$
of §§44–46. The oriented source rows are $ab,ac,cb,ad,db$,
all directed along the three $a$-to-$b$ routes. Use path lengths
$(2a,2a+1,2a,2a+1)$ with integers $b\ge0$, $a\ge b+1$.
Here the longer paths and the single-use vertical edges are original
physical coordinates. The single static substitution budget is $t=a+b$.

Over a modulus $d\ge2$, fix a nonzero residue $\delta$. Read all
$2a$ segments of $U_{ab}$, with $a$ replies zero and $a$ replies
$\delta$. On each other path among the $U_e,Q_e$, read $t+1$
distinct segments with zero replies. This is the fixed prefix
of length $2a+9(t+1)$ used below. Since $2a>t$ and $t+1\le2a$,
the target gain is $\alpha=U_{ab}\in\{0,\delta\}$, other target
coefficients vanish, and exactly $a$ substitutions have already
been used on any compatible input. The remaining unknown current
lies on the nuisance prism $K$, with top paths $P_e$, bottom paths
$L_e$ and the four original verticals. Its boundary is
$-\alpha\partial U_{ab}$. The gain $H=\alpha$.

**Theorem 47.1 (Exact fixed cap and sharp causal growth).**
Following this prefix, the minimum worst-case additional fixed
query cap is $4$ at $b=0$ and $12b+2$ at $b\ge1$.
The adaptive cap is $4$ at $b=0$ and lies in $[7b+2,7b+6]$
for $b\ge1$. These conclusions hold for pointwise almost-sure
exact policies with private randomness and a uniform hard cap.
They hold for recovering the gain, its zero test, or its image
in a cyclic quotient of order dividing $d$ in which $\delta$
has nonzero image.

**Proof.** A set of queried horizontal segments gives a nonnegative
integer weight on each nuisance path. On each vertical its weight
is zero or one. Let $D$ be the shortest weighted path between
$A=a^+$ and $B=b^+$. The minimum number of queried coordinates
that forces $D\ge\ell$ is $4$ for $\ell=1$ and $6\ell-4$ for
$2\le\ell\le2b+1$. To prove the lower bound, use the potential
$f(z)=\min(\ell,\operatorname{dist}(A,z))$. It has $f(A)=0$,
$f(B)=\ell$, and adjacent potential differences bounded by the
assigned edge weights. The three edge-disjoint top routes cost
at least $3\ell$. Put $x=f(a^-)$ and $y=\ell-f(b^-)$. Each lies
in $\{0,1\}$. The three lower routes then cost at least
$3\max(\ell-x-y,0)$, and the terminal verticals cost at least
$x+y$. Their sum gives the claimed bound. For $\ell\ge2$ take
the potentials $0,\ell,1,\ell-1$ at $a^+,b^+,a^-,b^-$ and
value one at both copies of $c,d$. Taking absolute drops as
the query counts attains $6\ell-4$ within the physical path
capacities. For $\ell=1$, query the four edges at $b^+$.

The selected Hamming distance between the two labels is exactly $D$.
Indeed the support of their current difference must connect $A$ to
$B$, by summing the divergence over the support component containing
$A$. Conversely any terminal path closes through $U_{ab}$ to give
an integral unit-gain cycle. Multiplication by an integral representative
of $\delta$ realizes the selected weight of the path in the other
label. Thus fixed correction with $b$ remaining errors needs
$D\ge2b+1$. At smaller distance the two Hamming balls intersect,
as seen by splitting the marked path's selected disagreements into
two sets of size at most $b$. Complete each candidate's other replies
honestly to obtain legal static whole words with the same transcript.

For the causal lower bound follow zero nuisance replies until the
first query number $B_0$ at which every terminal path has at least
$b+1$ hits. Before that point a path cycle in the other label
can imitate the replies. Thus $B_0\ge6b+2$ for $b\ge1$.
Choose a terminal path acquiring its $(b+1)$st hit at this query,
give zero replies before it, and give the path's honest replies
thereafter. This is a legal whole word for the path input.
Zero still fits for the next $b-1$ queries, so the cap is at
least $B_0+b$. All witness completions are fixed static words
for the deterministic tree in question, since a branch is reproduced
by answering its queried coordinates and completing honestly.
For almost-sure exact policies choose one integral lift per residue
circulation and intersect the finitely many probability-one success
and cap events over all legal residue words. Any one seed in that
intersection is a deterministic policy to which the converse applies.

For the upper bound sum divergence at $a^+,a^-$. This determines
$\alpha$ from the six incident horizontal nuisance coefficients.
Read fresh copies of each coefficient until one reply occurs $b+1$
times. A wrong value cannot reach this count, and $2b+1$ copies
suffice on each path. Across the disjoint paths there are at most
$b$ wrong replies total, so at most $7b+6$ probes are used.
At zero residual budget the four-edge physical cut attains four.
$\square$

**Proposition 47.2 (The native binary continuation).**
For $a=2,b=1,d=2,\delta=1$, the adaptive cap is exactly eleven
after the forty-probe prefix. The fixed cap is fourteen.

**Proof.** Use the fourteen nuisance coefficient types. Among their
binary words enumerate the 256 with divergence confined to the
two terminals. Each admits an integral lift via the original source
cycle basis, and its terminal divergence is the label.
Keep two candidate sets $A_0,A_1$ for zero and one nuisance
discrepancy. If type $i$ returns $v$, put
$A'_0=A_0\cap M_i^v$ and
$A'_1=(A_1\cap M_i^v)\cup(A_0\cap M_i^{1-v})$, where $M_i^v$
is the subset with honest coordinate $v$. Store used-copy counts
and decrease the remaining horizon. A terminal state has at most
one live label. Otherwise the win predicate is the disjunction
over legal fresh query types of the conjunction over both replies.
This recurrence is exact because every compatible branch extends
to a legal static whole word. A type with constant live prediction
is unnecessary in the worst case. After three reads of a horizontal
coefficient all live candidates agree on its majority bit.
The four vertical types have capacity one throughout.

The exact memoized replay gives false at depth ten and true at
depth eleven. Its generated strategy is also checked on all
12,800 static binary nuisance worlds with zero or one discrepancy
on the 49 physical nuisance coordinates. The fixed cap follows
from Theorem 47.1. $\square$
[Exact binary game replay](../smith-prism-noisy-47/binary_game.py)

For the same marked torsion realization of base Theorem 5,
$H_1(X;\mathbb Z)=\mathbb Z/p^K[u]$ and the included cycle has class
$p^{K-1}H[u]$. Choose precision $p^\ell$ and a unit $\delta$.
At edge qudit level $p^h$ with $h\ge K$, the two compatible
whole words lift to cycles with distinct supported CSS labels
on the same complex and with the same original query counts.
For $h<K$ the supported label is constant. Thus Theorem 47.1
transfers to the indicated supported-label and zero-test problems.
The numerical caps in Proposition 47.2 transfer at binary precision.
The unrestricted native adaptive problem lies outside the stipulated
prefix.

## 追加锚（本行以下为增补区）

## 48. Exact unrestricted scalar readout with three substitutions

Use the native theta prism of §§44–47 with path lengths $(4,5,4,5)$ on the five rows, the four single-use physical verticals, and at most three static coordinate substitutions. A horizontal coefficient is constant along its original path. The gain $H$ is the sum of the $U,Q$ coefficients.

**Theorem 48.1 (Forty-four physical queries).**
For every $d\ge2$ the unrestricted adaptive cap for $H\bmod d$ is exactly $44$. The same cap holds for every nontrivial scalar reduction and zero test from Theorem 46.1, including the supported logical labels of §45.8 under its precision hypotheses. The assertion includes pointwise almost-sure exact private randomness with a uniform hard cap.

**Proof.**
The lower bound is Corollary 46.2. All subsequent arithmetic is over $R=\mathbb Z/d$, and all queries use original physical coordinates.

Consider the two-per-path forty-probe stage of §45.6 on any branch with a marked path, meaning that its two replies differ. There is a scalar continuation of at most four probes. For two or three marked paths use Theorem 45.6. For a single marked path $i$ in row $e$, that theorem gives at most four when the corrected source syndrome has support outside $e$ or its coefficient $C$ on $e$ lies outside $\{0,b\}$. Here $b$ is the middle syndrome on $i$, in the notation of §45.6. In the remaining case there is a singleton-alone candidate and at most three candidates with the other singleton assignment and one balanced partner in that row. These alternate candidates have spent all three discrepancies. An alternate candidate differs from the singleton-alone current by equal and opposite nonzero changes on $i$ and its partner, with the endpoint verticals forced by the upper incidence. It changes the gain exactly when the partner has the opposite gain coefficient. There are at most two such partners.

Read two fresh segments of $i$. Each alternate candidate has the same honest value there, distinct from the singleton-alone value. If either reply differs from the common alternate value, the singleton-alone candidate is the only survivor on a legal branch. If both equal the alternate value, every survivor is saturated, including the singleton-alone candidate. Read one fresh segment of each opposite-gain partner still in the list. The value on a partner differs from the singleton-alone value only for its own candidate. These at-most-two truthful tests determine the gain. This establishes the four-probe claim.

Now read one segment from every horizontal path. Write $\gamma_1$ for the source incidence applied to the row sums of these twenty replies, using the sum of the upper and lower source coordinates. Every honest word has zero syndrome in this projection. If $\gamma_1$ differs from every $\delta D_e$ with $\delta\ne0$, complete the two-per-path stage. Handle marked paths by the preceding claim. With all pairs agreeing, discrepancies on the stage can come from at most one balanced path, because each differing path costs two. A balanced path would give $\gamma_1=\delta D_e$ on its row, so the stage gives the genuine horizontal coefficients in this branch.

If $\gamma_1=\delta D_e$ for $\delta\ne0$, the row $e$ and coefficient $\delta$ are unique because the source is simple and both entries of $\delta D_e$ are nonzero. Read the second segment of each of the sixteen paths outside $e$. If any such path is marked, read the four second segments on $e$ and use the four-probe claim. Otherwise every outside coefficient equals its first reply. Indeed any differing outside coefficient costs two discrepancies. There can be only one such path, in a row $f\ne e$. The four first replies on $e$ can contribute at most one further discrepancy. The source syndrome would have the form $\delta' D_f+cD_e$ with $\delta'\ne0$, impossible because $D_f$ has an endpoint outside $e$.

After these $36$ probes, subtract the known comparison current given by the first replies with the $U$ coefficient of $e$ decreased by $\delta$. Its summed source incidence vanishes, and the upper incidence fixes the physical verticals. The residue current has an integral lift by §45.1. After subtracting that current from the replies, every possible remaining current is supported on the four paths of $e$ and its forced endpoint verticals. Write its four coefficients as $(x,y,z,w)$ on $U,P,L,Q$. They satisfy $x+y+z+w=0$. The first replies are $(\delta,0,0,0)$ and the gain shift is $x+w$. Restore the known gain at the output.

For the row problem, normalize the signs of its two physical endpoint
vertical readings so their honest value is $v=x+y$. Name the four
path types $X,Y,Z,W$, respectively. Each initially has one observed
reply. All additional queries below are fresh.

First read two more $X$ segments. If the two new replies are not both
$\delta$, read the last $X$ segment. Let $n(c)$ be the multiplicity of
$c$ in the resulting four replies. A candidate with $x=c$ has spent
$4-n(c)$ discrepancies. A value of multiplicity one can survive only
if $c=0$ and $y=z=w=0$.

If the largest multiplicity is at most two, a nonzero $x$ must have
multiplicity two. Exactly one of $y,z,w$ is then nonzero, with value
$-x$, and the candidate has spent all three discrepancies. If $x=0$,
all three are zero since two nonzero entries would already exceed the
budget. Read one $Y$ and one $Z$. Two zeros give gain zero. If either
is nonzero, read another segment of that same type. The reply is zero
for the surviving $x=0$ candidate since the first nonzero reply spent
its last discrepancy. In the nonzero $x$ case the repeated value is
$-x$ and the gain is $x$.

If a value $c$ occurs three times, it is the only possible $x$ except
when the minority value is zero and $c\ne0$. In the single-value case
read the four fresh $W$ segments. At most two discrepancies are
available after the four $X$ reads, so the majority among all five
$W$ replies gives $w$.

In the minority-zero case, the $x=0$ candidate has all four horizontal
coefficients zero and has spent all three discrepancies. Each $x=c$
candidate has spent one discrepancy on $X$. Read one $Y$ and one $Z$.
If either reply is nonzero, the zero candidate is eliminated and
at least one further discrepancy has been used between the first and
second readings on that type. Three fresh $W$ readings now suffice
by majority. If both replies are zero, the $x=c$ candidates either
have $y=z=0$ and $w=-c$, or exactly one of $y,z$ is nonzero and
$w=0$. The latter candidates are saturated because the nonzero
coefficient already incurred two discrepancies. Read one further
$Y$ and one further $Z$. Two zero replies eliminate the saturated
nonzero-coefficient alternatives and give gain zero. Any nonzero reply
eliminates the all-zero current. It also saturates the candidate with
$y=z=0$ because its first $W$ reply was already wrong. Read one $W$
truthfully to distinguish $w=-c$ from $w=0$. This branch uses at most
five probes after the four $X$ readings.

It remains to consider the two new $X$ replies both equal to $\delta$.
Read a second $Z$ segment. A nonzero reply forces $x=\delta$ because
a different $x$ would already have spent all three discrepancies on
$X$, and the two $Z$ replies differ. At least one discrepancy occurs
on $Z$ so the four fresh $W$ replies suffice by majority over all five.

If the new $Z$ reply is zero, any $x\ne\delta$ candidate has spent
three discrepancies and is the all-zero current. Query the first
normalized vertical. Call the reply $r$. When $r\ne0$ the all-zero
candidate is eliminated. With $x=\delta$, the first $Y$ reply also
gives an observation of $v$, with value $\delta$. If $r\ne\delta$,
one of these observations is wrong and the four fresh $W$ readings
suffice by majority. If $r=\delta$, the candidate with
$(v,z,w)=(\delta,0,-\delta)$ has spent one discrepancy on the first
$W$ reply. Any other possible $w$ value needs at least two
discrepancies, because changing either $v$ or $z$ contradicts both
readings of that type. In four fresh $W$ readings the mismatch
allowances for any two distinct $w$ values sum to at most three.
Their radius-restricted reply sets are disjoint, so the observed
word determines $w$.

Finally let $r=0$. The entire remaining list is
$$
\begin{array}{c|ccccc|c|c}
 &x&y&z&w&v&\text{cost}&\text{gain}\\\hline
 A&0&0&0&0&0&3&0\\
 B&\delta&-\delta&0&0&0&1&\delta\\
 C&\delta&0&0&-\delta&\delta&2&0\\
 D&\delta&0&-\delta&0&\delta&3&\delta\\
 E_a&\delta&a&0&-\delta-a&\delta+a&3&-a
\end{array}
$$
where $a\notin\{0,-\delta\}$.
Indeed, when $x=\delta$, the two readings for $v$ are $\delta,0$.
For $y=0$ the vertical costs one, and the two $Z$ zeros allow $z=0$
or a saturated $z=-\delta$. For $y=-\delta$ the first $Y$ costs one
and any nonzero $z$ would additionally cost two $Z$ discrepancies
and one $W$ discrepancy. For other $y$ the $Y$ and vertical readings
cost two, hence $z=0$ and the first $W$ costs one.

There are four probes left. Read one $Y$.
If the reply is nonzero then $A,D$ are eliminated, and surviving
candidates are distinguished by their $Y$ value. If the reply is
$-\delta$, only $B,C$ can survive, with at most two remaining
discrepancies for $B$ and zero for $C$. Three fresh $Y$ replies
distinguish them. For another nonzero reply the surviving $B$ has
at most one remaining discrepancy and the others are saturated,
so three fresh $Y$ replies again suffice.

If this $Y$ reply is zero, the list is $A,B,C,D$ with residual
allowances $0,1,1,0$. Query the second original vertical using the
same sign normalization. A zero reply eliminates $D$ and saturates
$C$. Read two fresh $Y$ segments. Only $B$ can give $-\delta$ and
it must give it at least once. A reply $\delta$ on the vertical
eliminates $A$ and saturates $B$. Read two fresh $W$ segments.
Only $C$ can give $-\delta$ and it must give it at least once.
A different vertical reply leaves only the saturated $B,C$, which
one truthful $Y$ read distinguishes.

These continuations use at most eight fresh probes in the exceptional
row. They use at most all four $X$ segments, all five $Y$ segments,
all four $Z$ segments, all five $W$ segments, and the two distinct
physical verticals. Their proofs use the discrepancy budget on the
fixed whole word. All branches therefore give at most $44$ physical
probes, and postprocessing gives every advertised scalar output.
The lower bound for randomized policies is the finite-seed argument
of Corollary 46.2. $\square$

The native full-current interval $[44,45]$ remains open.

[Physical whole-word replay](../smith-native-scalar-48/cyclic_row.py) checked 745,632 legal words in moduli two through nine with at most eight further queries. The universal conclusion follows from the algebraic strategy above.

## 追加锚（本行以下为增补区）

## 49. Full current after the scalar continuation prefix

**Theorem 49.1 (The 36-query prefix forces nine more queries for full current).** In the native prism of §§45–48, take three static substitutions and any modulus $d\ge2$. Condition on the exceptional prefix of Theorem 48.1 in which the first twenty replies are $1$ on $U_e$ and zero elsewhere, and the next sixteen are the second probes outside row $e$, all zero. The exact continuation cap for the full residue current is nine original physical queries. This cap applies also to the full modular Hodge response of §45.8 at every prime power. The scalar gain has a continuation with at most eight queries on this prefix.

*Proof.* Restrict the honest current to row $e$ and its two forced endpoint verticals. In the order $U,P,L,Q$, use the four integral coefficient vectors
$$
(0,0,0,0),\quad (1,-1,0,0),\quad (1,0,-1,0),\quad (1,0,0,-1).
$$
Their sum on the row vanishes and their signed endpoint verticals are forced by the upper sum $x+y$. They are integral circulations with all outside horizontal currents zero, by the incidence description in §45.1. Each has spent exactly one discrepancy on the prefix. The remaining capacities on the four horizontal types are $3,4,3,4$, and the two verticals are single-use physical coordinates. Outside coordinates all have common zero prediction.

For every available query type the honest replies amongst these four currents consist of two symbols, including the normalized endpoint types. Identify the two symbols on each type with $0,1$. This gives the prediction rows
$$
(0,0,0,0,0),\quad(1,1,0,0,0),\quad(1,0,1,0,1),\quad(1,0,0,1,1).
$$
The last column denotes the common normalized vertical type with two available edges. The two symbols on each of the other columns are distinct for every $d\ge2$. Use only those replies for the lower bound.

Here is the finite adversary certificate. The state records the five remaining capacities and the four costs after the prefix, clipped at three. A current remains feasible if its new cost is at most two. A state with at most one feasible current is winning. At horizon zero any other state loses. Otherwise a state wins exactly when there is a fresh query type whose two reply successors both win at the preceding horizon. A successor lowers one capacity and increments the costs of all predictions unequal to the reply. The included exact replay evaluates this recurrence and certifies that the initial state $((3,4,3,4,2),(0,0,0,0),8)$ loses. Every noneliminated current on a transcript extends to a static physical word by making its fresh replies honest. Probes of outside or already read coordinates cannot defeat the adversary because they can repeat the common or earlier reply respectively. Finiteness of the true residue and substituted-word set also lets one fix a seed in the intersection of all probability-one success and cap events for private randomized exact policies.

Theorem 45.6 gives a continuation of at most nine on the stated prefix for the full current. Theorem 48.1 gives the scalar continuation of at most eight. On prime-power coefficients, §45.8 identifies the full Hodge response with the full current by the invertible operator $I+p\Delta_1$, whose inverse on the same complex is $\sum_{j=0}^{k-1}(-p\Delta_1)^j$ modulo $p^k$. The physical queried positions, error budget and integral lifts are the same. The theorem leaves the unrestricted full-current cap in $[44,45]$. [Exact recurrence replay](../smith-full-current-prefix-49/replay.py) $\square$

## 追加锚（本行以下为增补区）

## 50. Four further probes on every marked full-current branch

Use the two-distinct-segments-per-path forty-query stage of Theorem 45.6, on the same native prism with three static substitutions. A marked path has distinct replies on its two queried segments.

**Theorem 50.1 (Exact marked-branch continuation cap).** Over every modulus $d\ge2$, every transcript with a marked path has a full-current continuation of at most four additional physical queries. There is such a transcript requiring four. In particular, a branch of the forty-query design requiring a fifth continuation query must be unmarked.

*Proof.* Theorem 45.6 supplies a continuation of at most four whenever at least two paths are marked, the corrected source syndrome lies outside the sole marked row, or the one marked path falls into its split-alone case. In the remaining case, (45.13)–(45.14) give one singleton-alone current $A$ with stage cost one and at most three currents $B_j$ with stage cost three. Each $B_j$ differs from $A$ by the same nonzero value $a$ on the marked path $i$, the compensating value $-a$ on one other path $j$ of its row, and their forced endpoint verticals.

Read two fresh segments of $i$. If either reply differs from the common value of the $B_j$, only $A$ may survive. If both equal that common value, all surviving candidates have spent all three substitutions. The next replies are then truthful. The two upper and two lower paths define two pairs of paths in the row. On either original endpoint vertical, $A$ and the candidate with a partner in the same copy as $i$ have the same value. The candidates whose partner lies in the other copy share a different value, separated by $a$ up to sign. This follows from the upper sum and incidence formula (45.15). One actual endpoint probe selects the group, and one fresh partner segment distinguishes its at most two candidates. Along the short path the two fresh segments exist, and neither vertical was queried in the forty-query stage.

For sharpness fix any nonzero $\delta\in\mathbb Z/d$. Return $\delta$ on one queried segment of $U_e$ and zero on all other stage coordinates. Consider the four honest currents with row coefficients $0$, $\delta(1,-1,0,0)$, $\delta(1,0,-1,0)$, and $\delta(1,0,0,-1)$, and their forced actual endpoint verticals. They have integral lifts by the same construction as Theorem 49.1. Their stage costs are $1,3,3,3$. Every coordinate has at most two predicted values within this family. Restrict answers at each fresh query to those two values, adding any other symbol if they coincide. In a binary tree of depth three the zero current admits $1+3+3=7$ transcripts with at most two further disagreements. Each of the other currents admits its truthful transcript. An exact policy needs these ten transcripts disjoint, whereas a depth-three tree has at most eight leaves. A policy stopping early can be padded with fresh queries and retain its decision. The extension to static corruptions and zero-error private randomization is the same as in Theorem 49.1. $\square$

The same bound and sharpness hold for the full modular Hodge response at each prime power. The unrestricted $44$ versus $45$ problem now includes the unmarked branches and strategies that interleave the initial and later queries.

## 追加锚（本行以下为增补区）

## 51. Exact 44-query full current and modular Hodge recovery

**Theorem 51.1 (exact native three-substitution full-current cap and equivalent modular Hodge response).** For every integer $d\ge 2$, consider the literal native prism whose rows are $ab,ac,cb,ad,db$, whose path lengths are $(U,P,L,Q)=(4,5,4,5)$, and whose four original single-use verticals are retained. If one whole word differs from an integral physical circulation in at most three actual coordinates, and every query reads a fresh original physical segment or original vertical, then

$$
A_3^{\mathrm{cur}}(d)=A_3^{\mathrm{cur,zr}}(d)=44.
$$

At every prime-power precision $p^k$, the full modular Hodge response on the same retained complex has the same cap, namely $44$.

### Proof

Write $D$ for the head-positive source-incidence map, with all three routes oriented from $a$ to $b$. For horizontal path coefficients,

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad V=-DS.
$$

All arithmetic is in $R=\mathbb Z/d$ unless an integral lift is explicitly named. Sections 45.2 and 46 give the lower bound $A_3^{\mathrm{cur}}\ge 44$ for every $d\ge2$: the pair-path integral circuits are distinct full currents, so the lower-bound witnesses apply to full current as well. It remains to prove the matching upper bound.

We use two established continuations. (M) A two-per-path forty-probe stage with any unequal pair admits at most four further physical probes for full current. (U) An unmarked forty-probe stage with nonzero column syndrome leaves four candidates, each obtained by changing one path of the identified row, and admits five further physical probes; the two endpoint verticals and three fresh samples on a long path suffice. A zero-syndrome unmarked stage has the unique honest current.

#### Initial policy

Read one segment from each of the twenty horizontal paths, for $20$ queries, and normalize the replies as $r$. Put

$$
\gamma_1=D(\text{row sums of }r).
$$

If $\gamma_1$ is not $\delta D_e$ for a row $e$ and nonzero $\delta$, read all twenty second samples. If a pair is marked, apply (M), for a total of at most $44$. If no pair is marked, at most one path coefficient can differ from its paired reply, at cost two. Such a difference would give a nonzero column syndrome, so in the zero-syndrome case there is no difference and the full current, including $V=-DS$, is known after forty queries.

If $\gamma_1=\delta D_e$, then $e$ and the nonzero $delta$ are unique: the two nonzero coordinates of a nonzero multiple of a simple-graph incidence column identify the endpoints, and the signed entry identifies $delta$. Whenever a partial stage below produces any marked pair, finish all missing second readings to reach forty and invoke (M), again giving at most $44$.

On an unmarked partial stage subtract the comparison current $C$ whose horizontal coefficients are $r$ except that $U_e$ is decreased by $delta$. Then

$$
DT_C=\gamma_1-\delta D_e=0,\qquad V_C=-DS_C,
$$

and an integral lift exists. After subtraction all stage replies are zero except the reply on $U_e$, which is $delta$. Let $\varepsilon_i$ be (stage reply minus honest coefficient) on path $i$. Conservation gives

$$
\sum_i D_{\operatorname{row}(i)}\varepsilon_i=\delta D_e.\tag{1}
$$

A path with two agreeing replies costs two substitutions when changed; an omitted-second path costs one. Equation (1), together with the substitution budget, classifies every compatible current.

#### Exceptional detour rows: $39+5$

If $e$ is $ac$ or $cb$, omit one outside second reading on a path of $ad$ (or $db$). If $e$ is $ad$ or $db$, omit one on $ac$ (or $cb$). Read the other nineteen second samples, for $39$ queries.

On an unmarked branch there is at most one changed paired path $g$, possibly accompanied by the omitted path $f$. A single changed path must be on $e$ with error $\delta$; a lone change on $f$ cannot satisfy (1). If both change, then

$$
\delta D_e=\alpha D_f+\beta D_g,\qquad \alpha,\beta\ne0.
$$

If $g$ shares a row with $e$ or $f$, two-edge forest elimination forces an excluded zero coefficient. Otherwise three distinct source edges occur. Every vertex in their support must have degree at least two, since an incident lone nonzero coefficient cannot cancel even over a composite ring. Hence the three edges would form a triangle. The chosen rows $e,f$ have no common triangle, a contradiction. Thus the complete list is the four cost-two currents obtained by subtracting $\delta$ from exactly one of the four paths of $e$. All outside coefficients, including the coefficient with one reading, are therefore known. Continuation (U) applies directly, using the two endpoint verticals and fresh long-path capacity, and needs at most five more queries. Hence this branch costs at most $39+5=44$.

#### Exceptional common row: $38+6$

Let $e=ab$. Omit the second readings of $U_{ac}$ and $L_{ad}$ and read the other eighteen second samples, for $38$ queries. On the unmarked branch, the normalized replies are $\delta$ on $U_{ab}$ and zero on all other sampled paths. The two omitted coefficient errors have weight one and every other error has weight two. A support of three changed coefficients costs at least four. With no paired change, the only possible rows are $ac$ and $ad$, which cannot sum to $\delta D_{ab}$ by leaf elimination. With one paired change and one omitted change, the triangle argument forces the paired row to be $cb$ (for a change on $U_{ac}$) or $db$ (for a change on $L_{ad}$). For either detour with middle vertex $v\in\{c,d\}$, the exact equation is $x(\mathbf e_v-\mathbf e_a)+y(\mathbf e_b-\mathbf e_v)=\delta(\mathbf e_b-\mathbf e_a)$. The $a$ and $b$ components are $-x=-\delta$ and $y=\delta$. Both equations have unit coefficients in every modulus.

The complete list of normalized integral-current shapes, scaled by $\delta$, is

$$
\begin{aligned}
Z&=0,\\
A&=U_{ab}-P_{ab},\\
B&=U_{ab}-L_{ab},\\
C&=U_{ab}-Q_{ab},\\
C_j&=U_{ab}-U_{ac}-j_{cb},\quad j\in\{U,P,L,Q\},\\
D_j&=U_{ab}-L_{ad}-j_{db},\quad j\in\{U,P,L,Q\}.
\end{aligned}
$$

Undisplayed horizontal coefficients are zero and all verticals are the forced $V=-D(U+P)$. The first four shapes have discrepancy count two and hence at most one future error; the eight triangle shapes have count three and hence no further error. Their source totals are respectively $0$, $(1,-1,-1,0,0)$, and $(1,0,0,-1,-1)$, with the last two in the ordered rows $(ab,ac,cb,ad,db)$. Since $D_{ab}=D_{ac}+D_{cb}=D_{ad}+D_{db}$ over the integers, these source totals have zero incidence. On the upper copy the imbalance $D(U+P)$ is canceled by the verticals $-D(U+P)$. On the lower copy the verticals have opposite sign, giving total imbalance $D(U+P+L+Q)=0$. Every shape is thus an actual integral circulation. Scaling an integral representative of $\delta$ and adding an integral lift of $C$ proves admissibility for every modulus, including nonunit $\delta$.

After subtracting $C$, every coordinate used below has only two relevant honest values. Read the bit $1$ when the reply equals the displayed bit-one value and $0$ otherwise (a third residue is conservatively read as $0$):

| coordinate | bit $0$ | bit $1$ |
|---|---:|---:|
| $U_{ab},V_a$ | $0$ | $\delta$ |
| $V_b$ | $-\delta$ | $0$ |
| $P_{ab},L_{ab},Q_{ab},U_{ac},L_{ad},U_{cb},L_{cb},U_{db},L_{db}$ | $-\delta$ | $0$ |

A virtual bit mismatch implies an actual coordinate mismatch, so the true row candidate has at most one virtual lie and each triangle candidate has none.

##### Explicit six-query decision tree

Every `READ` is one fresh physical segment of the named path or the named original vertical.

1. Read $V_a$ and call its bit $b$. If $b=0$, set $(R,S,O)=(U_{ab},P_{ab},U_{ac})$ and $(N_0,N_1)=(Z,A)$. If $b=1$, set $(R,S,O)=(L_{ab},Q_{ab},L_{ad})$ and $(N_0,N_1)=(B,C)$.
2. Read $R$. If its bit is $0$, read $R$ again. If the new bit is $0$, output $N_0$; if it is $1$, read $S$ and output $N_1$ for bit $0$ and $N_0$ for bit $1$.
3. If the first $R$ bit is $1$, read $S$. If its bit is $0$, output $N_1$. If its bit is $1$, read $O$.
4. If $O$ has bit $0$, read $V_b$. For $b=0$ the candidate family is $C_j$; for $b=1$ it is $D_j$. If $V_b$ has bit $0$, read $L_{cb}$ (when $b=0$) or $L_{db}$ (when $b=1$): final bit $0$ identifies $j=L$ and bit $1$ identifies $j=Q$. If $V_b$ has bit $1$, read $U_{cb}$ or $U_{db}$: final bit $0$ identifies $j=U$ and bit $1$ identifies $j=P$.
5. If $O$ has bit $1$, read $V_b$. If its bit is $0$, read $L_{ab}$ and output $B$ for bit $0$ and $C$ for bit $1$. If its bit is $1$, read $U_{ab}$ and output $Z$ for bit $0$ and $A$ for bit $1$.

Triangle candidates are saturated, hence truthful. For $C_j$ the first bit is $0$, while for $D_j$ it is $1; in either family $R=S=1$ and $O=0$. The $V_b$ bit separates upper partners $j=U,P$ from lower partners $j=L,Q$, and the final indicated path separates the two members of each pair. Thus all eight triangles are identified in six probes.

For the row candidates, the truthful first $V_a$ selects the correct pair. Within that pair, $N_0$ has $(R,S)=(0,1)$ and $N_1$ has $(R,S)=(1,0)$. A lie on the first or repeated $R$, or on $S$, is repaired before or at the transition to $O$; a candidate reaching $O$ has already spent its sole lie, so it must answer $O=1$. If the first $V_a$ lies, the same conclusion holds because $R=S=1$ is then truthful. Consequently $V_b$ and the final read are truthful on every long branch. For $Z,A$, $V_b=1$ and $U_{ab}$ distinguishes them; for $B,C$, $V_b=0$ and $L_{ab}$ distinguishes them. This proves correctness for every candidate with at most one virtual lie.

The tree uses at most six continuation queries (early branches use at most four). No path is read beyond its remaining capacity: $U_{ab}$ and $L_{ab}$ are never read three times, $P_{ab}$ and $Q_{ab}$ at most once additionally, omitted paths at most once additionally, and $V_a,V_b$ are distinct original edges. Therefore the common-row branch costs at most $38+6=44$.

#### Global deterministic and randomized conclusion

Every legal initial word follows one of four cases: a noncolumn syndrome reaches forty probes and then needs at most four; a detour-column syndrome reaches $39$ and then needs at most five; a common-column syndrome reaches $38$ and then needs at most six; and any partial-stage mark is completed to forty and handled by (M). The maximum is $44$, which with the lower bound proves

$$
A_3^{\mathrm{cur}}(d)=A_3^{\mathrm{cur,zr}}(d)=44.
$$

The argument is static for one fixed corrupted whole word. A compatible finite transcript extends by assigning the displayed replies to queried coordinates and honest candidate values elsewhere; errors on unused coordinates only consume budget. For every fixed finite ambient set and modulus, residue-current/word pairs are finite. Choose an integral lift for each pair and intersect the probability-one correctness and uniform-cap events. A seed in this intersection gives a deterministic policy with the same cap, so the result also holds for private randomized pointwise almost-sure exact policies.

#### Modular Hodge response

Use the retained integer boundary maps from Section 45.8:

$$
\Delta_1=B_1^TB_1+B_2B_2^T,\qquad A_p=I+p\Delta_1,
$$

and, modulo $p^k$,

$$
A_p^{-1}=\sum_{j=0}^{k-1}(-p\Delta_1)^j.
$$

Multiplication verifies $A_pA_p^{-1}=I$ modulo $p^k$. On a cycle $x=i(z)$,

$$
A_px-x=B_2\bigl(pB_2^Tx\bigr),
$$

which is an actual boundary. Thus the full-current procedure computes $A_pi(z)$ without additional queries. Applying $A_p^{-1}$ to the full response and restricting to the mask recovers the full current without additional queries. The input, whole word, seed, and original query coordinates are identical. Therefore deterministic and randomized full-response caps are exactly $44$ at every prime-power precision. The response is computed on the retained integer complex.

#### Static verification boundary

The independent checker `python3 -I -B closing_replay.py` reconstructs all twelve integer currents, verifies their source boundaries and forced verticals, checks the decision tree on all $64$ six-bit streams, and verifies every legal virtual error. It checks all weighted error supports of size at most three for $d=2,\ldots,9$ and all nonzero $\delta$, replaying all compatible static physical words, including every possible additional error among all $56$ fresh physical edges and every changed residue. The saved run reports $36$ modulus/delta cases, $46{,}128$ legal static physical words, zero incorrect full-current answers, zero repeated physical coordinates, and maximum continuation depth six. These finite checks corroborate the proof; universality follows from the support classification and the tree argument.

## 追加锚（本行以下为增补区）


## 52. Exact six-query continuation after one common-row omission

The unrestricted full-current cap $44$ is already Theorem 51.1, at Theory source pin `fa74617c5bfbc5cdd157c5f1bc29b0acd8067f1b`. This section adds a conditional obstruction for a different prefix: omitting only one outside second reading on the exceptional common row still costs $39+6=45$. It does not give an unrestricted lower bound of $45$. In particular, the two-omission $38+6$ construction remains the construction of §51.

**Theorem 52.1 (One-omission common-row continuation).** Retain the literal native prism, path orientations, lengths $(4,5,4,5)$, original single-use verticals, and three-static-substitution access model of §§45 and 51. Let $d\ge2$, let $0\ne\delta\in R=\mathbb Z/d$, and choose any one of the sixteen paths $f$ outside row $ab$. Condition on the following unmarked $39$-query transcript: one original segment from every horizontal path, followed by a second distinct segment from every path except $f$, with reply $\delta$ on both sampled segments of $U_{ab}$ and zero on every other sampled coordinate. No vertical has been queried. The exact additional hard cap for the entire residue current is six, both deterministically and with pointwise almost-sure exact private randomness. The same holds after translation by any fixed integral comparison circulation reduced modulo $d$.

At every prime power $d=p^k$, the exact additional cap is also six for the full physical modular Hodge response $A_pi(z)$ on the same retained complex of §45.8, with the same prefix and original coordinate oracle. Consequently this fixed-prefix architecture has exact total cap $45$, although the unrestricted cap is $44$ by §51.

*Proof.* Use head-positive incidence $D$ on the ordered source rows $(ab,ac,cb,ad,db)$. The honest path coefficients and actual verticals satisfy

$$
T=U+P+L+Q,\qquad DT=0,\qquad V=-D(U+P).
$$

A path symbol below denotes coefficient one along every original segment of that path; undisplayed horizontal coefficients vanish and all four verticals are forced by this formula. Write $g$ for the other detour row in the triangle through $ab$ and the row of $f$: the pairs of detour rows are $(ac,cb)$ and $(ad,db)$. The exact compatible-current list is

$$
\begin{aligned}
W_0&=0,& W_1&=U_{ab}-P_{ab},\\
W_2&=U_{ab}-L_{ab},& W_3&=U_{ab}-Q_{ab},\\
W_{4+j}&=U_{ab}-f-j_g,&&j\in(U,P,L,Q),
\end{aligned}
\tag{52.1}
$$

scaled by $\delta$, with prefix costs $(2,2,2,2,3,3,3,3)$. The indexing $4+j$ means $4,5,6,7$ in the displayed path order.

To see completeness, let $r$ be the pathwise prefix reply and $\varepsilon=r-\text{honest coefficient}$. Conservation requires

$$
\sum_i D_{\operatorname{row}(i)}\varepsilon_i=\delta D_{ab}.
\tag{52.2}
$$

Changing a twice-sampled path costs two actual substitutions; changing $f$ costs one. Budget three permits at most one changed paired path, possibly together with $f$. A single change must be on $ab$, with error $\delta$, giving the four row objects. Two changes cannot have coincident source rows: leaf elimination on the remaining two-edge forest would force a forbidden zero coefficient. With distinct rows, any leaf of the three-edge source support likewise forces a nonzero coefficient to vanish. The support must therefore be the triangle through $ab$ and the row of $f$, and the paired path lies on $g$. The endpoint equations force both errors to equal $\delta$. This proves (52.1), over every ring $R$, without division by $\delta$.

These are literal integral-current shapes. Their source totals are zero for the row shapes and either $(1,-1,-1,0,0)$ or $(1,0,0,-1,-1)$ for a triangle. Their incidence vanishes over the integers, and the displayed forced verticals cancel the upper and lower imbalances. Scaling by an integral representative of $\delta$ gives integral lifts. More generally, an arbitrary comparison circulation lifts by lifting its source-cycle coefficients and $U,P,L$, then setting $Q=T-U-P-L$ and $V=-D(U+P)$. Translation subtracts that same current from the replies and honest word on every coordinate, preserving exact discrepancy counts.

For the lower bound, every physical coordinate on the eight integer shapes (52.1) has either one honest value or two consecutive integer values. Scaling by nonzero $\delta$ leaves the two values distinct even when $\delta$ is a nonunit or has order two. Replace a two-value question by its binary prediction vector on $(W_0,\ldots,W_7)$, and identify complementary vectors. Include the constant vector as well. There are thirteen question types for each $f$: twelve nonconstant partitions and one constant partition. Grant unlimited fresh copies of every type, including vertical types. This relaxation gives the questioner at least as much power as the original physical oracle.

Here is a reconstructible finite adversary test. Construct the twenty horizontal columns and four vertical columns of (52.1) using $V=-D(U+P)$. For each column, sort its distinct values, replace them by ranks $0,1$ (the single value has rank zero), canonicalize its prediction vector $v$ as $\min_{\rm lex}(v,1-v)$, deduplicate, and sort lexicographically to obtain $Q_f$. A state is $(c,h)$, where $c\in\{0,1,2,3,4\}^8$ records total discrepancy costs clipped at four and $h$ is the number of questions remaining. Define

$$
\begin{aligned}
L(c)&=\{i:c_i\le3\},\\
S(c,q,r)_i&=\min\{4,c_i+\mathbf1_{q_i\ne r}\},\\
\operatorname{Win}(c,h)&=\text{true}\quad\text{if }|L(c)|\le1,\\
\operatorname{Win}(c,0)&=\text{false}\quad\text{if }|L(c)|\ge2,\\
\operatorname{Win}(c,h)&=\bigvee_{q\in Q_f}\ \bigwedge_{r\in\{0,1\}}
  \operatorname{Win}(S(c,q,r),h-1)\quad(h>0, |L(c)|\ge2).
\end{aligned}
\tag{52.3}
$$

For every $f$, the root $((2,2,2,2,3,3,3,3),5)$ loses. The supplied `one_omission_certificate.json` certifies this by a finite inductive DAG rather than requiring trust in a minimax search. A game records `omitted`, the eight integer `words`, the sorted `questions`, its `root`, and `states`. A state row has layout $[c_0,\ldots,c_7,h,\text{replies}]$. Reconstruct the words and questions as above; verify that the root is present, state keys are unique, every state has at least two live objects, and costs and horizons are in range. At $h=0$ the reply list is empty. At positive $h$ it has one binary reply $r_q$ for every $q\in Q_f$, and every child $(S(c,q,r_q),h-1)$ is present. Induction on $h$ proves every recorded state losing. This is a local certificate check, independent of the winning-state solver.

For example, for $f=U_{ac}$, in the object order (52.1), $Q_f$ is the following compact list of binary vectors:

```text
00000000 00000001 00000010 00000011 00000100
00001000 00001111 00010000 00100000 00110000
00110011 01000000 01111111
```

At the root the stored replies in this order are twelve zeros followed by one. The sixteen DAGs contain $27{,}856$ states altogether: $1{,}620$ each when $f$ is upper ($U$ or $P$), and $1{,}862$ each when it is lower ($L$ or $Q$). Thus the check covers every one of the sixteen choices, rather than a symmetry assumption about omissions.

To map the binary adversary back to the original problem, undo the possible complementation and return the corresponding honest coordinate value scaled by $\delta$. At a constant question the adversary can return the common value; the other reply cannot restore a lost distinction. Along an actual policy, all queried original coordinates are distinct. Each surviving current extends the finite transcript to a static whole word by using the recorded replies on queried coordinates and its honest values everywhere else. Its total discrepancies are exactly its unclipped cost, at most three: every nonzero difference used here is $\pm\delta$. At least two distinct full currents survive five further questions. Consequently no five-query physical continuation identifies the current.

The second supplied certificate, `one_omission_witnesses.json`, gives sixteen concrete physical traces, each with two ambiguous integral-current/static-word completions. For a small example take $f=U_{ac}$. Query its second segment, then $V_a,V_b$, then fresh third segments of $U_{ab},P_{ab}$. The normalized replies may be

$$
(0,0,0,0,-\delta).
$$

Both $0$ and $\delta(U_{ab}-P_{ab})$ remain compatible. Number all original horizontal segments starting at zero, by rows $(ab,ac,cb,ad,db)$ and paths $(U,P,L,Q)$ with lengths $(4,5,4,5)$; the verticals $V_a,V_b,V_c,V_d$ are positions $90,91,92,93$. This trace is at positions $(19,90,91,2,6)$. The zero current's static completion has mismatches $\{0,1,6\}$; the other current's completion has mismatches $\{2,4,5\}$. Set every other unqueried coordinate honestly for each current. These exact mismatch counts persist under every nonzero scaling modulo every $d$. The example illustrates a branch; the full DAG, not this single trace, supplies a reply against every question choice.

For the matching upper bound, execute the following physical continuation, using the established policy of §§50–51. First query the omitted second segment of $f$.

If it differs from the first reply, the stage now has forty queries and a marked pair. Apply the marked full-current continuation of Theorem 50.1, which uses at most four more original coordinates; this branch costs at most five additional queries. This is the proved marked policy, including its §45.6 cases. In its formerly exceptional list, two fresh marked-path readings leave either the singleton candidate or saturated candidates; an original endpoint vertical and one fresh partner segment finish. All these capacities are available after the forty-query stage.

If the new reply agrees, all twenty paths have two agreeing readings. Any change of coefficient costs two, so conservation leaves exactly the four row objects in (52.1), each with prefix cost two and at most one future substitution. The outside coefficients are known. Normalize each of the two distinct endpoint verticals of $ab$ by subtracting the known outside incidence and applying the fixed sign, so each honestly reports the same upper sum $S_{ab}$. Query both actual endpoint verticals. The row objects have upper sum zero for $W_0,W_1$, and $\delta$ for $W_2,W_3$.

If the two normalized replies agree, at least one is honest and the common value identifies the pair. Query three fresh segments of $P_{ab}$ for the pair $W_0,W_1$, or of $Q_{ab}$ for the pair $W_2,W_3$. Their majority identifies the full current despite the one possible remaining substitution. Each long path has exactly three unused segments. If the two vertical replies disagree, every survivor has spent its last substitution on a vertical; three truthful fresh segments, one each on $P_{ab},L_{ab},Q_{ab}$, distinguish the four row objects. Thus this branch uses at most $1+2+3=6$ additional original queries. No transformed-coordinate query, repeated vertical, or extra short-path capacity is assumed. Together with the lower bound this proves exact six.

The certificate lower bound also gives exact six for the specified two-omission $38$-query common-row stage of §51. Restrict its twelve candidates to the four row objects and the four $U_{ac}$ triangles. They have the same prefix costs as above. Every coordinate of the additional omitted path $L_{ad}$ is constant on this subfamily, already available with unlimited multiplicity in the relaxed game. Five queries still fail; the literal six-query tree of §51 supplies the upper bound. This sharpness assertion leaves attribution of that tree and of unrestricted exact $44$ with §51.

For private randomness, at each fixed modulus the residue currents and static received words on the fixed finite ambient edge set form a finite collection. Choose integral lifts, and intersect the probability-one correctness and uniform-cap events for all allowed input/word pairs compatible with this prefix. A seed in that intersection would turn any randomized five-query continuation into a deterministic one, contradicting the certificate. This reasoning never chooses an experiment's actual input or word after seeing its seed.

Finally retain the actual complex $X$, integer boundary maps $B_1,B_2$, and literal mask zero-extension $i$ of §§39 and 45.8. Since the mask is an oriented subgraph, $B_1i(z)=0$ for a mask circulation and mask restriction composed with $i$ is the identity. At precision $p^k$ put

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
G=\sum_{j=0}^{k-1}(-p\Delta_1)^j.
$$

The finite geometric identity gives $A_pG=GA_p=I$ modulo $p^k$, and

$$
A_pi(z)-i(z)=B_2\bigl(pB_2^{\mathsf T}i(z)\bigr).
$$

Thus the output maps $z\mapsto A_pi(z)$ and $y\mapsto\operatorname{res}_{\rm mask}(Gy)$ are mutually inverse on the response image and require no queries. They preserve the identical prefix, integral input, static corrupted word, seed, error budget, and original physical query positions. The new conditional exact-six result, its fixed-prefix total $45$, and the stated two-omission sharpness therefore transfer exactly to the full ambient physical Hodge response at every prime power. Distinct witness currents have distinct full responses. This is not a scalar-class transfer or a query oracle for transformed coordinates, and it does not recover a unique integral representative. $\square$

### 52.2. Exact replay evidence and its boundary

The research artifacts `proof.txt`, `replay.py`, `replay_result.json`, `one_omission_certificate.json`, and `one_omission_witnesses.json` supply the proof, independent checker, saved replay counts, losing DAGs, and explicit static completions. The standalone command is `python3 -I -B replay.py`; its default path checks saved DAGs without calling the minimax solver. The optional `--generate` path constructs certificates and is not needed to check them. The recorded full run exited zero; it is reported here as saved evidence, not as a new full run for this append.

The saved replay covers all nonzero syndromes for $d=2,\ldots,12,16,18$: $98$ modulus/syndrome cases and $2{,}058=98(1+4+16)$ complete weighted-support classifications. Those classifications comprise the two-omission common-row stage, the four selected detour-row stages of §51, and all sixteen one-omission common-row stages. The checker reconstructs the integer currents and their forced physical verticals before comparing lists.

For the §51 common-row upper tree it checks all $64$ six-bit streams, with $24$ distinct stopping leaves: four at depth three, four at depth four, sixteen at depth six. It replays $229{,}656$ normalized static physical words, and another $229{,}656$ instances after specified integral translations, for $459{,}312$ total instances. In each translation family the continuation histogram is $224{,}008$ at depth three, $2{,}236$ at depth four, and $3{,}412$ at depth six. It reports zero incorrect full currents and zero repeated original coordinates; the maximum total on that branch is $44$.

For each tested $(d,\delta)$ the normalized $38$-query fibre has exactly $12+224(d-1)$ static completions: the four cost-two row objects allow either no extra substitution or one at any of the $56$ unused original coordinates with any different residue, while the eight cost-three triangles allow none. These are complete physical words fixed before the tree starts. The translated baselines are specified samples, not exhaustive baseline enumeration. The sixteen lower-bound DAGs are checked by the modulus-independent local induction (52.3); the witness file additionally records two static completions for each displayed five-query physical trace. The finite residue replays corroborate the universal argument; they do not constitute exhaustive global native-word enumeration, nor is universality inferred from the tested moduli. The new result is the conditional theorem above, with unrestricted exact $44$ sourced to §51.

## 追加锚（本行以下为增补区）

## 53. Clean supported CSS labels: four adaptive versus five fixed physical supplements

This section extends §§51–52 at shared Theory source pin
`254d08ed01e0c8b08a34ce1c3d6fef6c53d07dba`. It adds conditional clean-label
supplement minima and an exact CSS-label continuation on the specified
two-omission fibre. The unrestricted full-current/full-response cap $44$,
the $38+6$ physical construction, and its exact-six sharpness remain the
results of §§51–52. No existing statement or manuscript byte is revised.

### 53.1. Inherited geometry, input and access model

Keep the scalar mixed-relator realization $X$ of Theorem 5, Theorem 15.1
and §30.2: its literal mask, off-mask survivor $u$, digit-stage relations,
graph cylinder, private word discs, oriented simplices and integer
boundaries $B_1,B_2$. Keep the flat $A_5$ connection, frames and
conductances. The native mask has $78$ vertices and $94$ original edges:
rows $(ab,ac,cb,ad,db)$, four internally private paths $(U,P,L,Q)$ of
lengths $(4,5,4,5)$ on each row, and one original vertical per source
vertex. With head-positive source incidence $D$, its circulations obey

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad V=-DS.
\tag{53.1}
$$

The input is one integral circulation, reduced modulo $d=p^k$, for any
prime $p$ and $k\ge1$. One received word on the fixed finite ambient edge
set differs from that same input, extended by zero off the mask, in at
most three actual coordinates. Input and word are fixed before any
private seed. A query reads a fresh original coordinate, with arbitrary
replacement residues allowed; off-mask errors consume the same budget.
Repeated samples of a path below always mean different original segments.

In the inherited prime-power specialization, §§30.2 and 43.5 give

$$
H_1(X;\mathbb Z)=\mathbb Z/p^k[u],\qquad
i_*[z]=p^{k-1}H(z)[u],\qquad H(z)=\sum_e(U_e+Q_e).
\tag{53.2}
$$

For $p^a$-level edge qudits, $a\ge1$, the actual supported logical-$Z$
label of an integral mask cycle is

$$
\ell_a(z)=p^{k-1}H(z)[u]\in\mathbb Z/p^{\min(k,a)}[u].
\tag{53.3}
$$

The supported logical-$X$ quotient is trivial. The supported $Z$ label is
identically zero for $a<k$ and has image of order $p$ for $a\ge k$.
These are inherited composite-coefficient CSS facts, not new support or
geometry claims. A clean label in the theorem means exact classical
side information; it is not an additional substituted edge query or a
quantum recovery operation.

Fix any known integral comparison circulation $b$. Use precisely the
§51 common-row prefix: two prescribed original segments on every
horizontal path except $U_{ac}$ and $L_{ad}$, on each of which only one
segment is read. No vertical is read. After subtracting $b$, the $38$
replies are $\delta$ on $U_{ab}$ and zero elsewhere, with
$0\ne\delta\in\mathbb Z/p^k$. This conditions on the entire fibre
compatible with that transcript, not on an arbitrary restricted list.

By the support classification of §51, the exact residue currents are
$b+\delta w$, where the twelve integer shapes, in the order used below,
are

$$
\begin{aligned}
Z&=0,&A&=U_{ab}-P_{ab},&B&=U_{ab}-L_{ab},&C&=U_{ab}-Q_{ab},\\
C_j&=U_{ab}-U_{ac}-j_{cb},&&&j&\in(U,P,L,Q),\\
D_j&=U_{ab}-L_{ad}-j_{db},&&&j&\in(U,P,L,Q).
\end{aligned}
\tag{53.4}
$$

Every vertical is forced by (53.1). The four row shapes have prefix cost
two and at most one future error; each triangle has prefix cost three
and no future errors. All twelve currents are distinct for every
nonzero $\delta$, including nonunits. Their integral gains are

$$
(0,1,1,0,-1,0,0,-1,0,1,1,0).
\tag{53.5}
$$

For clarity, the inherited completeness argument uses weights two on
paired paths and one on the two omitted-second paths. Three changed
coefficients cost at least four. The omitted paths alone cannot supply
$\delta D_{ab}$ on a forest. A single paired change is on $ab$; a paired
change with an omitted path must complete its triangle through $ab$.
Endpoint equations force both coefficients to be $\delta$, with no
division. Every shape lifts integrally, and so does every comparison
current: lift source-cycle coefficients $x,y$ with totals
$(-x-y,x,x,y,y)$, lift $U,P,L$, and set $Q=T-U-P-L$, $V=-D(U+P)$.

### 53.2. Exact conditional minima at every prime power

**Theorem 53.1 (Clean-label physical supplements and label acquisition).**
On the full prefix fibre (53.4), the following deterministic minima also
hold for pointwise almost-sure exact private randomized policies with a
uniform hard cap.

If $a<k$, or if $p\mid\delta$, the actual label is constant on this fibre.
Its acquisition needs zero further queries. Giving that label leaves the
exact adaptive full-current and full ambient Hodge-response continuation
equal to six, as in §§51–52. For $a<k$ the constant is zero; for
$p\mid\delta$ and $a\ge k$ it is $\ell_a(b)$, which may be nonzero.

If $a\ge k$ and $p\nmid\delta$, subtracting $\ell_a(b)$ and using the
unit $\delta\bmod p$ identifies the relative gain $h=H(w)\bmod p$.
The exact additional physical-query minima for the full residue current,
or equivalently its full ambient response, are:

| prime and supplied relative label | complete candidate fibre | adaptive | fixed |
|---|---|---:|---:|
| every $p$, $h=0$ | $Z,C,C_P,C_L,D_U,D_Q$ | 4 | 5 |
| $p=2$, $h=1$ | $A,B,C_U,C_Q,D_P,D_L$ | 4 | 5 |
| odd $p$, $h=1$ | $A,B,D_P,D_L$ | 4 | 4 |
| odd $p$, $h=-1$ | $C_U,C_Q$ | 1 | 1 |

Here a fixed supplement is chosen after the prefix and clean label are
known, and before any supplement replies. Thus the worst conditional
adaptive supplement is four, and its fixed counterpart is five. Without
being given the clean label, acquiring the nonconstant actual CSS label
from the same prefix has exact adaptive continuation six, although
acquiring the full current also has cap six by §§51–52. These are
conditional minima; no new unrestricted global CSS cap is asserted.

*Proof of the p-adic split.* Formula (53.3) gives relative label
$p^{k-1}\delta H(w)[u]$. It vanishes if $a<k$ or $p\mid\delta$.
Otherwise the relative label is equivalent to $H(w)\bmod p$, yielding
exactly the displayed fibres by (53.5). The only division is by the
unit $\delta\bmod p$ in $\mathbb F_p$. In particular, no cancellation
of a nonunit modulo $p^k$ occurs. A constant supplied label adds no
information, so the §52 two-omission sharpness and §51 upper tree leave
full recovery at six. The remaining minima are proved next.

### 53.3. Four adaptive queries, and the obstruction to three

For $h=0$ set $N_0=Z,N_1=C$, and subtract $b$ from every reply.
On $V_a$ call equality to $\delta$ bit one; on every other coordinate
in this tree call equality to $-\delta$ bit one. Send all other residues
to bit zero. On this fibre every honest prediction is one of those two
named symbols, so a virtual mismatch always implies an actual error.

1. Read the original $V_a$, obtaining $\beta$. For $\beta=0$ read a
   fresh $O=U_{ac}$; for $\beta=1$ read a fresh $O=L_{ad}$.
2. If $O=0$, read a fresh $Q_{ab}$. If its bit equals $\beta$, output
   $N_\beta$. Otherwise read a different fresh $Q_{ab}$ and output
   $N_{\text{last bit}}$.
3. If $O=1$ and $\beta=0$, read $L_{cb}$: bit one identifies $C_L$.
   Otherwise read $P_{cb}$: bit one identifies $C_P$, bit zero identifies
   $Z$.
4. If $O=1$ and $\beta=1$, read $Q_{db}$: bit one identifies $D_Q$.
   Otherwise read $U_{db}$: bit one identifies $D_U$, bit zero identifies
   $C$.

The saturated triangles answer truthfully: $C_P,C_L$ have
$(\beta,O)=(0,1)$ and $D_U,D_Q$ have $(1,1)$, and the partner tests
separate them. A row shape honestly has $O=0$. If it reports $O=1$,
its only future lie was there, so $V_a$ and partner replies are truthful
and the tree returns the right row shape. If $O=0$, all triangles are
excluded. Honest $V_a$ and $Q_{ab}$ bits both equal the row index.
Agreement certifies that index, since the other row would require two
lies. Disagreement exhausts the possible lie, and the second fresh
$Q_{ab}$ reading is truthful. The cap is four, using available original
segments and one vertical.

For $p=2,h=1$, replace

$$
\begin{aligned}
(Z,C,C_P,C_L,D_U,D_Q)&\longmapsto(A,B,C_U,C_Q,D_P,D_L),\\
Q_{ab}&\longmapsto L_{ab},\\
(L_{cb},P_{cb})&\longmapsto(Q_{cb},U_{cb}),\\
(Q_{db},U_{db})&\longmapsto(L_{db},P_{db}).
\end{aligned}
$$

Direct substitution in (53.1) gives the same truth table. Two fresh
$L_{ab}$ segments remain. For odd $p,h=1$ restrict this tree by deleting
$C_U,C_Q$; the upper bound is still four. For odd $p,h=-1$, one fresh
$U_{cb}$ distinguishes the two saturated triangles, and zero queries
cannot distinguish their full currents.

For the lower bound, on each selected fibre every original coordinate
is constant or has two honest consecutive integer values, scaled by
$\delta$ and translated by $b$. The two values remain distinct modulo
$p^k$, even for characteristic two. Restrict replies to those two values;
at a constant coordinate choose any other residue for the second reply.
Off-mask coordinates are constant. A deterministic depth-three policy
has at most eight binary transcripts, padding early stops with fresh
coordinates if necessary. Each of the two row shapes has four legal
transcripts: all truthful, or one flipped reply at any of the three
queries. Each triangle contributes one truthful transcript. Distinct
full currents require disjoint transcript sets. The six-object fibres
need $2\cdot4+4=12$ transcripts and the odd-one fibre needs
$2\cdot4+2=10$, both exceeding eight. Each transcript is realized by a
static whole word on the distinct queried coordinates, with at most one
extra substitution for a row shape. This proves every adaptive lower
bound in the table without a minimax search.

### 53.4. Five fixed queries in the six-object fibres

For $h=0$ query fresh $U_{ab},Q_{ab},U_{ac},L_{ad},V_b$. The following
table lists integer prediction coefficients $w_q$; actual predictions
are $b_q+\delta w_q$, without division by $\delta$ in the residue ring.

| shape | $U_{ab}$ | $Q_{ab}$ | $U_{ac}$ | $L_{ad}$ | $V_b$ | remaining errors |
|---|---:|---:|---:|---:|---:|---:|
| $Z$ | 0 | 0 | 0 | 0 | 0 | 1 |
| $C$ | 1 | -1 | 0 | 0 | -1 | 1 |
| $C_P$ | 1 | 0 | -1 | 0 | 0 | 0 |
| $C_L$ | 1 | 0 | -1 | 0 | -1 | 0 |
| $D_U$ | 1 | 0 | 0 | -1 | 0 | 0 |
| $D_Q$ | 1 | 0 | 0 | -1 | -1 | 0 |

Fixed queried words for two shapes with future allowances $r_i,r_j$
must have Hamming distance at least $r_i+r_j+1$. Necessity follows by
splitting any smaller differing support into substitutions for the two
static completions; sufficiency is the Hamming triangle inequality.
The table has row-row distance three, row-triangle distance at least
two, and triangle-triangle distance at least one. Thus five suffice for
arbitrary replacements, using actual original capacities.

To rule out four, let $S$ consist of types
$\{U_{ab},Q_{ab},V_a,V_b\}$, exactly where $Z,C$ differ. Their one-error
balls force at least three queries in $S$, leaving at most one outside.
If $V_b$ is absent, separating $C_P,C_L$ requires a query in
$\{P_{cb},L_{cb},V_c\}$, and separating $D_U,D_Q$ requires one in
$\{U_{db},Q_{db},V_d\}$. These disjoint sets lie outside $S$, which
is impossible with one outside query. Hence $V_b$ must be queried.

The distance-two requirement for $C_P,Z$ forces a $U_{ab}$ query,
and that for $D_Q,C$ forces a $Q_{ab}$ query. With exactly three in
$S$, they are $U_{ab},Q_{ab},V_b$. The one outside query would have
to lie in both $\{U_{ac},P_{cb}\}$ and $\{L_{ad},Q_{db}\}$ to give
the second distances, an impossibility. With all four in $S$, these
pairs force two $U_{ab}$ readings, two $Q_{ab}$ readings and $V_b$,
already five queries. Thus four fixed queries fail.

The substitutions in §53.3 give the binary-one case, with fixed set
$P_{ab},L_{ab},U_{ac},L_{ad},V_b$. The prediction column for $P_{ab}$
is obtained by the known affine symbol translation $P_{ab}+\delta$;
this is not a new physical observable. The same distance argument
applies. For odd $p,h=1$, the four original queries
$P_{ab},L_{ab},L_{ad},V_b$ pass the unequal-radius distance test, and
the adaptive lower bound already rules out three fixed queries.
The odd-minus-one minimum is one as above.

The six-object zero-relative-label fibre need not have actual label
zero: take the integral baseline $b=A$, with $H(b)=1$. Its six currents
then have the same nonzero label $p^{k-1}[u]$, while remaining distinct
currents and full responses. This retains the four/five separation
within one nonzero supported class.

### 53.5. Exact six to acquire the nonconstant CSS label

The upper bound is the original six-query full-current tree of §51,
followed by (53.5). The lower bound uses saved, independently checkable
finite induction certificates. This is a finite structural proof,
separate from finite residue sampling.

On the twelve integer shapes, every physical coordinate has one value
or two consecutive integer values. Replace a two-value column by its
binary rank vector, identify complementary vectors, and deduplicate.
Include the constant vector. The twenty horizontal types and four
original verticals give $19$ question types, including the constant;
off-mask coordinates add only that constant type. Nonzero scaling
keeps the two honest symbols distinct for every modulus. Grant
unlimited fresh copies of every type, even of vertical types. This
relaxes physical access and is used only for lower bounds.

For $p=2$ the target vector is (53.5) modulo two; for odd $p$ its three
distinct values are $-1,0,1$. Since $\delta$ is a unit modulo $p$,
these are exactly the actual-label distinctions. No additional case
is needed for a larger prime or precision exponent.

A state is $(c,h)$, with $c_i\in\{0,1,2,3,4\}$ recording total
prefix-plus-continuation discrepancies, clipped at four, and $h$
queries left. A candidate is live iff $c_i\le3$. The initial costs
are $(2,2,2,2,3,3,3,3,3,3,3,3)$. On partition $q$ and reply $r$,

$$
S(c,q,r)_i=\min\{4,c_i+\mathbf1_{q_i\ne r}\}.
\tag{53.6}
$$

A state is ambiguous when its live candidates include two different
target labels, not merely two currents. Each saved depth-five lower
DAG contains its root; every saved state is ambiguous; at positive
depth it supplies one reply $r_q$ for every question $q$, with
$(S(c,q,r_q),h-1)$ also saved. At depth zero it is still ambiguous.
Induction on $h$ proves failure against every policy at that state.
There are $7{,}254$ states for the binary CSS target and $7{,}253$
for the odd-prime CSS target. Their roots therefore prove that five
queries fail even with unlimited copies of all question types.

The standard-library checker reconstructs the integer currents,
targets, partitions and root. It checks the exact question lists,
unique state keys, cost and horizon ranges, ambiguity at every node,
all reply-list lengths, and every prescribed successor. State rows
have layout $[c_0,\ldots,c_{n-1},h,\mathrm{replies}]$ for the relevant
candidate count $n$. Its default certificate checker never calls
the minimax solver; the optional generation mode is not needed.

At a nonconstant coordinate undo any complementation and return the
corresponding honest symbol. At a constant coordinate the second
symbol may be any different residue. For every surviving candidate,
assign these replies to the distinct queried original coordinates and
its honest values everywhere else. This is one static whole word
with total discrepancy at most three, including the prescribed prefix.
It extends by zero off-mask if no off-mask errors are requested.
Thus the lower bound does not posit an adversary that changes the
received word during a run. Combined with the §51 tree, it proves
exact six for acquisition of the actual nonconstant CSS label.

The five other saved DAGs independently corroborate full-current six
and the adaptive supplement entries; their state counts are
$7{,}264$ (full), $140$ (zero), $140$ (binary one), $51$ (odd one),
and $1$ (odd minus one). They are unnecessary for the direct four/five
proof above. Physical upper trees are checked separately with the
actual unused-segment capacities and single-use verticals. The relaxed
unlimited game supplies no physical upper-bound claim.

### 53.6. Full ambient response and private randomness

Use the unchanged boundaries and literal zero extension $i$ of
§§39, 43.5 and 45.8. Put

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
G=\sum_{j=0}^{k-1}(-p\Delta_1)^j.
\tag{53.7}
$$

The finite geometric identity gives $GA_p=A_pG=I$ modulo $p^k$,
including $p=2,k=1$. For an integral mask cycle,

$$
B_1i(z)=0,\qquad A_pi(z)-i(z)=B_2\bigl(pB_2^{\mathsf T}i(z)\bigr).
\tag{53.8}
$$

The latter is an actual integral boundary before reduction, so it
also preserves the actual CSS class. The output maps
$z\mapsto A_pi(z)$ and $y\mapsto\operatorname{res}_{\rm mask}(Gy)$
are inverse on the response image and use no queries. They preserve
the same integral input, whole corrupted word, prefix, supplied
label, seed and original coordinate positions. Hence every minimum
above transfers exactly to the full ambient response, including its
off-mask output coordinates. No transformed-coordinate oracle,
harmonic projection or new Hodge construction is introduced.

For fixed finite ambient set, modulus and CSS level, the relevant
residue-current/static-word pairs, including their actual supplied
labels, are finite. Choose an integral representative for each residue
current; the label here is determined by that residue. Intersect
the probability-one correctness and uniform-hard-cap events over
all pairs compatible with the prefix. Any seed in this intersection
gives a deterministic policy with the same cap, contradicting any
of the deterministic lower bounds if a smaller cap were possible.
This establishes the randomized claims without choosing the actual
experimental word after its seed. All upper policies are deterministic.

### 53.7. Exact replay evidence, attribution and limits

The supplied persistent packet is
`complex-phase-mps-20261210/smith-hodge-minimal-probes`: `proof.txt`,
`replay.py`, `certificates.json`, `static_witnesses.json`,
`replay_result.json`, `ambient_replay.py`, `ambient_geometry.py`,
and `ambient_result.json`. The proof has SHA-256
`150f20c44b23c3b590de8845be2a5a732ef66fa2627c1816df25a8a91b84755b`;
the saved certificate has SHA-256
`47ec51f6b6a8a00f33485a111f4371f8759186e7bf87b09d806a92f0481786e5`.
The proof and original reports name earlier source pin
`7d5db07d93915abc55faa0bcd920ad5dcbac8893`. Read-only exact-blob
comparison found both relevant Theory volumes byte-identical there
and at the shared pin of this section. The main-volume SHA-256 is
`474937a9343222180168a826ffcc479e86db0c1050de3de7e0723675a7a30717`;
Continuation I has SHA-256
`195f225feada671f5ee7ae278dc626b1a327d91f10c50669a5c741719a6e4fc0`.
At that pin its highest numbered section is §52, so §53 is unused.
The evidence pins are retained, not silently relabeled.

Both default replays were rerun in isolated Python with bytecode
disabled and receipt writes intercepted in memory. Regenerated
`static_witnesses.json`, `replay_result.json` and `ambient_result.json`
matched the saved files byte-for-byte. The local `audit_replay.py`
repeats these comparisons; `audit-physical-result.json` and
`audit-ambient-result.json` record their successful outcomes. No
certificate generation, build, kernel compilation or publication
was performed for this audit.

The physical replay covers $(p,k)=(2,1),(2,2),(2,3),(2,4),(3,1),
(3,2),(3,3),(5,1),(5,2),(7,1)$ and every nonzero $\delta$ at those
precisions: $96$ complete weighted-support classifications. It
reconstructs the $78$-vertex/$94$-edge mask and forced integer
verticals. For each $(p^k,\delta)$ it enumerates exactly
$12+224(p^k-1)$ whole static $94$-edge completions of the normalized
prefix: the four cost-two row shapes allow no extra error or one
error at any of $56$ unused coordinates with any different residue;
the eight saturated triangles allow none. Counts are $372{,}096$
normalized instances and $372{,}096$ instances after the specified
integral translations, totaling $744{,}192$. No incorrect target or
repeated physical coordinate was found. The translated baselines
are specified samples, not all integral translations.

The default run also checks all seven lower DAGs and their physical
upper trees. Full/CSS games have $19$ relaxed types; the four
supplement games have $11,11,7,2$ types. Exhaustive capacity-respecting
fixed-query tests reject respectively $1{,}418$, $1{,}418$, $136$ and
$1$ useful type multisets below the displayed achieving fixed caps.
Constant or otherwise useless coordinates cannot improve fixed
Hamming distances, so omitting them from this enumeration is sound.
An explicit three-query lower-bound trace at original zero-based
positions $(90,91,2)=(V_a,V_b,\text{third }U_{ab})$ has normalized
replies $(0,0,1)$. The saved completions are $Z$, with errors
$\{0,1,2\}$, and $C_P$, with errors $\{18,40,41\}$. Both have
relative label zero and three actual substitutions. This single
trace illustrates ambiguity; the DAG or transcript count supplies
the bound against every question choice.

The ambient constructor is inherited verbatim from the §43.6 replay
`fixed-mass-petz-wu-20261209/smith/runner/ad629a6e72c89d6d7e34b88e/attempt-1/replay.py`,
whose SHA-256 is
`c673102c321c65a54f61a652104921117600830be264062a2ffd22169af9324a`.
Exact source-segment comparison confirmed every retained function
and the mask class, including `concrete_complex`, unchanged. This
is the same §43.6 generated instance, not a claim of identity with
an unspecified earlier archived face list. Its exact ordered
edge/face digest is
`ad7b21993efe6cfa87739f75f85f2dfed617ee00284142122ada5e2993d93596`.
It has $2{,}303$ vertices, $7{,}930$ edges and $5{,}628$ triangles,
the inherited flat $A_5$ image of order $60$, and a $20$-generator
presentation with nineteen unit Smith factors and nine. The latter
follows from determinant nine and rank nineteen modulo three, not
a numerical Smith reduction of the full ambient boundary matrix.

On this one order-nine complex the ambient run checks all twelve
new witness shapes in $14$ operator/syndrome cases, for $168$ full
responses. The tested precisions are $(2,1),(2,2),(2,4),(3,1),(3,2),
(3,3),(5,2)$, with distinct syndromes from
$\{1,p,p^{k-1}\}\setminus\{0,p^k\}$. Each case has twelve distinct
responses; the checker verifies $B_1x=B_1y=0$, explicit triangular
fillings for $y-x$, and the full geometric inverse on every ambient
edge. At $p=3,k=2,\delta=1$, the baseline $A$ gives six distinct
currents/responses with the same actual nine-level label $3[u]$.
No inverse or chain-identity failure occurred. Tests of the Hodge
operator at other primes do not give this order-nine complex new
nontrivial CSS labels at those primes.

Universality over primes and exponents comes from the inherited
family, support classification, direct trees and distance arguments,
the modulus-independent DAG induction, and (53.7)–(53.8). The finite
residue checks are corroboration. They do not enumerate every global
native word, off-mask substituted word, or integral baseline. The
proof covers arbitrary off-mask substitutions by the same budget
and static-extension argument. The ambient run checks the stated
witness vectors, not every ambient vector or every member of the
prime-power family.

All geometry, integral lifts, marked inclusion and composite CSS
interpretation are credited to §§5, 15, 30.2 and 43.5; the response
and its inverse to §§39, 43.5 and 45.8; the earlier fixed and
one-substitution distinctions to §§40–41 and 43; the cap-$44$ tree
to §51; and exact-six full-current sharpness and the certificate
method to §52. The new claims here are the clean-label supplement
table and exact-six nonconstant CSS acquisition on (53.4). External
context is the CSS construction of Calderbank–Shor and Steane
(DOIs `10.1103/PhysRevA.54.1098`, `10.1098/rspa.1996.0136`) and
combinatorial Hodge theory of Horak–Jost and Jiang–Lim–Yao–Ye
(`10.1016/j.aim.2013.05.007`, `10.1007/s10107-010-0419-x`). Those
works are context, not sources of the sharp supplement minima.

This is an ordinary mathematical proof with exact finite certificates,
not Lean/kernel verification or a literature-priority claim. It
settles no identified external open problem and makes no claim about
arbitrary-prefix supplement formulae, unrestricted clean-label query
complexity, or an efficient quantum correction channel. The audit
and append draft were prepared from the supplied proof and exact
reports without delegation, oracle use, builds or repository mutation.

## 追加锚（本行以下为增补区）

## 54. Sharp conserved clean-prefix recovery with four static substitutions

This section continues the two Smith volumes through §53 at verified Theory
source commit `877b20837965dd2edb045f4fc2e008fae88ac0ea`. The unrestricted
four-substitution scalar cap $55$ is the result of main-volume §§7, 11 and
14, with quotient precision in §19. The unrestricted three-substitution
full-current and full-response cap $44$ is Theorem 51.1; its common-row
continuation sharpness is in §52. The results below concern two prescribed
four-substitution prefixes, with no supplied scalar or CSS label.

**Theorem 54.1 (Exact additional caps eight and seven).** Keep the native
$78$-vertex, $94$-edge mask with rows $(ab,ac,cb,ad,db)$ and internally
private paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$. All paths follow their
source row orientation. Each original vertical is oriented lower to upper.
Over every $R=\mathbb Z/d$, $d\ge2$, an honest input is the residue of an
integral mask circulation, extended by zero to the fixed finite ambient
edge set. One whole received word differs on at most four coordinates and
is fixed before the private seed. Every query reads a fresh original edge.

Take all twenty first readings, then take the remaining row occurrences
`ULQUPQ` of the scalar order `UPLQULQUPQ`, omitting the third $U_{ab}$
and third $Q_{ab}$ readings.
Thus the $48$-query prefix has multiplicities $(2,2,2,2)$ on $ab$ and
$(3,2,2,3)$ on each other row, with no vertical read. Condition only on
agreement of all readings within each path and conservation of the five
reported row totals. The exact additional full-residue-current cap is
eight. For the unmodified clean conserved $50$-query scalar prefix,
with multiplicities $(3,2,2,3)$ on every row, it is seven. The corresponding
fixed-prefix totals are $48+8=56$ and $50+7=57$.

Both equalities hold also for pointwise almost-sure zero-error private
randomization with a uniform almost-sure hard cap. At every prime power
$d=p^k$, including $p=2,k=1$, the same equalities hold for the entire
ambient modular response $A_pi(z)$ on the retained complex of §45.8.

*Proof.* Use the head-positive incidence $D$ and write

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad V=-DS.
\tag{54.1}
$$

The reported path coefficients define a comparison residue current $C$
by (54.1). It is inferred from the actual prefix, without an oracle for
row totals. Every such residue current lifts integrally: write
$T=(-x-y,x,x,y,y)$, lift $x,y,U,P,L$ to integers, then set
$Q=T-U-P-L$ and $V=-D(U+P)$. Subtract $C$ to normalize the prefix to zero.

A changed coefficient costs its full prefix multiplicity, at least two.
At most two coefficients can therefore change. A single changed path
coefficient cannot be conserved; two distinct changed rows form a forest, whose
leaf equation forces a zero coefficient over every $R$. Consequently two
nonzero changes must be opposite and lie on the same row. For the
$48$-prefix the complete compatible-current fibre, with no additional
conditioning on a target or on the true totals, is

$$
\{C\}\ \cup\ \{C+\alpha W:\ 0\ne\alpha\in R,\ W\in\mathcal W\},
\quad
\mathcal W=\{U_{ab}-P_{ab},U_{ab}-L_{ab},U_{ab}-Q_{ab},
P_{ab}-L_{ab},P_{ab}-Q_{ab},L_{ab}-Q_{ab},
P_{ac}-L_{ac},P_{cb}-L_{cb},P_{ad}-L_{ad},P_{db}-L_{db}\}.
\tag{54.2}
$$

Each displayed path difference includes its actual vertical vector from
(54.1) and is an integral circulation. In particular an upper-minus-lower
$ab$ difference has $(V_a,V_b,V_c,V_d)=(1,-1,0,0)$; same-layer connectors
have zero verticals. There are exactly $1+10(d-1)$ distinct residue currents.
Every nonzero member has spent all four substitutions on the prefix, so
all its future replies are honest. The candidate $C$ may have four future
errors. For the $50$-prefix only the five shapes $P_e-L_e$ remain, giving
exactly $1+5(d-1)$ currents with the same respective costs zero and four.

For the upper bound replace each subsequent raw reply at $q$ by its bit
$b=\mathbf1_{r\ne C(q)}$. For a nonzero candidate this is exactly the
support bit of $W$, independently of its nonzero amplitude, including
nonunits and elements of order two. For $C$ each bit one costs one error.
Keep support hypotheses of cost at most four and give cost $c$ weight
$5-c$. On the $48$-prefix query the two original verticals $V_a,V_b$.
The nonzero support groups for replies $00,01,10,11$ have sizes
$2,2,2,4$, respectively. Including $C$, the remaining weights are
$7,6,6,7$. Query the first unused original coordinate separating live
supports. Every reply decreases weight by at least one.

The support words, including zero, have minimum physical binary distance
nine. Indeed they are distinct reductions of integral circulations
modulo two; their differences contain a cycle, and the literal prism
has girth nine. If two live supports agreed on all unused coordinates,
their distance would be at most their combined observed costs, at most
eight. A fresh separating edge therefore always exists. At most six
more queries leave one hypothesis. If it is nonzero, some continuation
reply has bit one, since otherwise $C$ would remain live. That reply is
honest, and its coefficient $W(q)\in\{1,-1\}$ gives
$\alpha=W(q)(r-C(q))$. This recovers the full current in eight additional
queries. For the $50$-prefix, query $V_a$: either reply leaves total weight
seven, since it meets three of the five supports. Six further queries
finish, proving the seven-query upper bound. Every query here is an
original segment or a single-use original vertical.

For the $48$-prefix lower bound, give zero at the first two continuation
queries. At least two shapes of $\mathcal W$ remain unhit. If neither
same-layer $ab$ connector was hit, they suffice. If both were hit, both
queries were on $ab$ horizontals, leaving the four outside shapes unhit.
If exactly one was hit, one query was on its horizontal support; the
other coordinate hits at most three of the four outside shapes, so an
outside shape also remains. Constant ambient queries obey the same bound.

Any two shapes $W,W'$ can be signed so that $0,W,\varepsilon W'$ have
at most two values at every coordinate, with $\varepsilon\in\{1,-1\}$.
Different rows overlap on at most one vertical, whose signs can be
aligned. In one row, two connectors are disjoint, a connector and a
rectangle share at most one path, and two rectangles already agree on
all shared paths and verticals. Fix any $0\ne\delta\in R$ and use the
three distinct admissible currents $C,C+\delta W,C+\varepsilon\delta W'$.
After the two zero replies their remaining error allowances are four,
zero and zero. At every later node restrict replies to the two predicted
values, adding an arbitrary different residue when all predictions agree.
In a depth-five binary adaptive tree, $C$ admits
$\sum_{j=0}^4\binom5j=31$ transcripts; each other current admits its
truthful transcript. Correct recovery requires these $33$ transcripts to
be disjoint across outputs, but there are only $32$ binary strings.
Early stopping can be padded with fresh original coordinates. Thus seven
additional queries cannot suffice. For the $50$-prefix, a single zero
reply leaves at least two of its five shapes unhit, since a vertical
meets at most three and a horizontal at most one. The same five-query
count excludes a total continuation cap of six.

Every finite lower-bound transcript completes to a static whole word:
assign its recorded replies on queried coordinates and that candidate's
honest values elsewhere. Its total discrepancy cost is at most four.
For fixed modulus and finite ambient set there are finitely many relevant
residue-current/whole-word pairs. Choose integral representatives and
intersect their probability-one correctness and cap events for a private
randomized policy. A seed in this intersection would give a deterministic
policy with the same smaller cap on every pair, contradicting the lower
bound. This argument keeps the experimental word fixed before its seed.

Finally use the unchanged full ambient integer boundaries of §45.8:

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
G=\sum_{j=0}^{k-1}(-p\Delta_1)^j,\qquad GA_p=A_pG=I\pmod{p^k}.
\tag{54.3}
$$

For an integral input lift $\widetilde z$, put $x=i(\widetilde z)$.
Then $B_1x=0$ and $A_px-x=B_2(pB_2^{\mathsf T}x)$ is an actual integral
boundary before reduction. Writing $z=\widetilde z\bmod p^k$, the output maps
$z\mapsto A_pi(z)$ and $y\mapsto\operatorname{res}_{\rm mask}(Gy)$ are inverse
on the response image and require no queries. They retain every ambient
output coordinate and the identical input, physical oracle, static word,
prefix and seed. This proves both response equalities. $\square$

The research packet `smith-native-four-current` supplies `proof.txt`,
`certify.py`, `verify.py`, `native_clean_policy.py`, both certificates and
the saved results and static witnesses. The proof SHA-256 is
`25d9ebfcd9636e9f737b229b7d5c42e64784212ad6b66fe81ec125be6c69ff95`;
the $48$- and $50$-prefix certificate hashes are respectively
`559357ca33ee55357598d6946a7c6947ef48e419c5a162edaa172fbe3b4e6b24` and
`fc01757e4971b9037a893c08aac7c84aaefbc5a65ee97698bea2b414dbf028dc`.
An independent review reran the source generator and both isolated
Python checkers on local copies: certificates, results and witnesses
were byte-identical to the originals. The $75$- and $47$-node upper trees
and all $317$ and $25$ lower type patterns passed. On the $94$-edge mask,
the complete normalized binary fibres contain $179{,}457$ and $149{,}991$
static words, respectively; these are not ambient-word enumeration counts.
The source checkers also tested nonzero amplitudes over
$d=2,\ldots,12,16,18$, specified integral translations and third-value
errors, with no incorrect currents or repeated original coordinates.
Finite enumeration corroborates the universal proof; no new ambient
matrix reconstruction or Lean/kernel verification was performed.

The retained geometry and integral model belong to §§5, 15, 30.2, 43.5
and 44.1; the circuit witnesses and unrestricted four-current lower bound
$56$ to §45.2 and (45.19); the weight method to §45.4; and full ambient
response equivalence to §§39 and 45.8. The present contribution is the
complete conserved clean-$48$ fibre and its exact-eight continuation,
together with exact seven for the unmodified clean-$50$ prefix. Source
comparison was bounded to the two Smith volumes through §53 at the stated
pin. The review used one independent mathematical review agent and local
exact checks, with no oracle, build or repository mutation. These are
repo-derived conditional results, without an external priority claim.
They give no unrestricted four-substitution upper bound $56$ or lower
bound $57$, and no unrestricted four-case optimality theorem.

## 追加锚（本行以下为增补区）
## 55. Exact eleven-query continuation of the nonconserved unanimous 48-prefix

This addition uses the two Smith volumes through §54 at immutable Theory
commit `6ca8763ecd08f17f3607b50daa5f94a1b834fd60`. Section 54 gives exact
eight-query continuation when its unanimous $48$-prefix has conserved
reported totals. Here the same prescribed prefix has a nonzero common-row
syndrome. The output is the full residue current, without a supplied
scalar, CSS label, true row total, or candidate identity.

**Theorem 55.1 (Exact conditional cap $48+11=59$).** Retain the literal
$78$-vertex, $94$-edge mask of §54, with source rows $(ab,ac,cb,ad,db)$,
internally private paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$ on each row,
and one original lower-to-upper vertical at each source vertex. Work over
$R=\mathbb Z/d$, for any $d\ge2$. The honest input is an integral mask
circulation reduced modulo $d$ and extended by zero to the fixed finite
ambient edge set. One whole received word differs from it at at most four
original coordinates and is fixed before the private seed. All reads are
of fresh original coordinates.

Take exactly the $48$-prefix in Theorem 54.1: all twenty first path reads,
then the remaining occurrences `ULQUPQ` of `UPLQULQUPQ` on each row,
omitting the third $U_{ab}$ and third $Q_{ab}$ reads. Its multiplicities
are $(2,2,2,2)$ on $ab$ and $(3,2,2,3)$ on every other row; no vertical
has been read. Suppose the readings within each path agree, with reported
coefficients $r$, and their row totals $F$ satisfy

$$
DF=\delta D_{ab},\qquad 0\ne\delta\in R,
\tag{55.1}
$$

where $D$ is the head-positive source incidence matrix. For every such
transcript, the minimum uniform additional hard cap for full-current
recovery is exactly eleven. Its fixed-prefix total is $59$. This includes
nonunit $\delta$ and increments of order two. The same equality holds for
pointwise almost-sure zero-error private randomization with a uniform
almost-sure hard cap. At $d=p^k$, it also holds for the entire ambient
response $A_pi(z)$ on the unchanged retained complex of §45.8.

### 55.1. Integral normalization and the complete $6d$-current fibre

Use the physical equations

$$
T=U+P+L+Q,\qquad DT=0,\qquad V=-D(U+P).
\tag{55.2}
$$

The reported coefficients, with $U_{ab}$ decreased by $\delta$, define a
comparison current $C$ by (55.2). This uses only the actual observations.
Its totals are conserved by (55.1). Every residue solution of (55.2)
lifts integrally: write $T=(-x-y,x,x,y,y)$, lift $x,y,U,P,L$ to integers,
then impose $Q=T-U-P-L$ and $V=-D(U+P)$ over the integers. Thus $C$ and
all candidates below are genuine physical inputs after translation.

Subtract $C$ from each original reply. The normalized prefix is $\delta$
at both sampled $U_{ab}$ segments and zero elsewhere. Put
$r^0=\delta U_{ab}$ for this horizontal coefficient vector. If $h$ is a
compatible normalized honest current, let $\varepsilon=r^0-h$ on the
horizontal paths. A nonzero coefficient of $\varepsilon$ costs the full
prefix multiplicity of its path, at least two. Hence at most two change,
and conservation requires

$$
\sum_q D_{\operatorname{row}(q)}\varepsilon_q=\delta D_{ab}.
\tag{55.3}
$$

The complete list is as follows. Undisplayed errors are zero; each current
has horizontal vector $h=r^0-\varepsilon$ and its forced verticals from
(55.2). Here $i,j$ denote distinct paths in the indicated rows.

| error support | nonzero errors | number of currents | prefix cost |
|---|---|---:|---:|
| one $ab$ path $i$ | $\varepsilon_i=\delta$ | $4$ | $2$ |
| two $ab$ paths $i,j$ | $\varepsilon_i=\alpha$, $\varepsilon_j=\delta-\alpha$, $\alpha\notin\{0,\delta\}$ | $6(d-2)$ | $4$ |
| one path on each row of $(ac,cb)$ or $(ad,db)$ | both errors $\delta$; each path is $P$ or $L$ | $8$ | $4$ |

For exhaustion, a single changed row must be $ab$, since a nonzero
incidence column has exactly its two endpoint positions. Two distinct
changed rows cannot include $ab$: their other row has an endpoint outside
$\{a,b\}$ whose equation would force its nonzero error to vanish. If
neither is $ab$, include $ab$ in (55.3). A leaf of this source support
would force an incident nonzero coefficient to vanish using a unit sign.
The three distinct rows must therefore form a triangle. These are exactly
the two displayed detours, and their endpoint equations force both errors
to equal $\delta$. The budget forces their paths to be $P$ or $L$.
Two changes on one row must both be on $ab$ and sum to $\delta$.
This proof uses no division or field hypothesis. Different error vectors
give different currents, so the cardinality is exactly
$4+6(d-2)+8=6d$.

Name the four cost-two currents

$$
Z=0,\quad A=\delta(U_{ab}-P_{ab}),\quad
B=\delta(U_{ab}-L_{ab}),\quad E=\delta(U_{ab}-Q_{ab}).
\tag{55.4}
$$

Path expressions specify horizontal coefficients, always completed by
the actual verticals. Their predictions are:

| current | $V_a$ | $V_b$ | $U_{ab}$ | $P_{ab}$ | $L_{ab}$ | $Q_{ab}$ |
|---|---:|---:|---:|---:|---:|---:|
| $Z$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $A$ | $0$ | $0$ | $\delta$ | $-\delta$ | $0$ | $0$ |
| $B$ | $\delta$ | $-\delta$ | $\delta$ | $0$ | $-\delta$ | $0$ |
| $E$ | $\delta$ | $-\delta$ | $\delta$ | $0$ | $0$ | $-\delta$ |

These four retain two possible future substitutions. Every other member
is saturated and must answer honestly on all unused coordinates.

### 55.2. A physical upper policy over every modulus

Keep every compatible current, with actual accumulated cost $c\le4$ and
weight $5-c$. Lemma 45.4 finishes a list of total weight $W$ in at most
$W-1$ further queries: query a fresh original coordinate separating live
predictions, update actual mismatch costs, and discard costs above four.
Every reply, including a third residue, decreases weight by at least one.

Such a separator always exists while two currents remain. The full
physical code has distance nine by Lemma 45.1: the support of a nonzero
circulation contains a circuit and this literal mask has girth nine.
If two compatible currents agreed on every unused edge, their distance
would be at most their combined observed costs, at most eight. This also
ensures that the finish never requests an exhausted path or a second use
of a vertical. No contracted coordinate is queried.

The following prelude makes $W$ bounded independently of $d$. All replies
are translated by the known $C$ at their original coordinate. First read
the original $V_a$, obtaining $a$.

If $a\notin\{0,\delta\}$, read the original $V_b$. The only saturated
survivors after $V_a$ are four cross-layer $ab$ splits with upper sum $a$;
they predict $V_b=-a$. Each row current in (55.4) has cost three. Reply
$-a$ at $V_b$ leaves those four row currents saturated and the four
splits, giving $W=8$. Reply $0$ or $-\delta$ leaves only row currents,
with $W=6$; any other reply has $W=4$. Here $-a$ is distinct from both
$0$ and $-\delta$. Finish by weight, using at most $2+7=9$ queries.

If $a=0$, read a fresh $U_{ab}$. Reply $0$ leaves row weight seven and
no saturated extra current. A reply outside $\{0,\delta\}$ leaves row
weight six and exactly one saturated same-upper-layer split, again
$W=7$. In either case finish by weight. If the reply is $\delta$, read a
fresh $P_{ab}$. A nonzero reply leaves only row currents, with $W\le6$.
For reply zero, read the original $V_b$ and then finish by weight.

If $a=\delta$, read a fresh $L_{ab}$. Reply $-\delta$ leaves row weight
seven and no saturated extra current. A reply outside $\{0,-\delta\}$
leaves row weight six and exactly one saturated same-lower-layer split,
so again $W=7$. If the reply is zero, read a fresh $Q_{ab}$. A nonzero
reply leaves only row currents with $W\le6$; for reply zero, read the
original $V_b$ and then finish by weight.

For clarity, the saturated $ab$ splits with $V_a=0$ have
$(U_{ab},P_{ab})=(t,-t)$, $t\notin\{0,\delta\}$. Those with
$V_a=\delta$ have $U_{ab}=\delta$ and
$(L_{ab},Q_{ab})=(-\alpha,\alpha-\delta)$,
$\alpha\notin\{0,\delta\}$. The four cross-layer splits at any
$a\notin\{0,\delta\}$ choose one upper and one lower error path.
For a detour with first path $i$ and second path $j$, each in $\{P,L\}$,

$$
V_a=\delta\bigl(1-\mathbf1_{i=P}\bigr),\qquad
V_b=-\delta\bigl(1-\mathbf1_{j=P}\bigr).
\tag{55.5}
$$

Consequently, on either longest prelude, just before $V_b$, all four row
currents have cost three and four detour currents have cost four. In the
$a=0$ case the first detour path is $P$; in the $a=\delta$ case it is $L$.
The second path is $P$ or $L$. Either reply $0$ or $-\delta$ leaves row
weights $2,2,1,1$ and two saturated detours, totaling eight. A third reply
leaves only four row weights of one. Thus four prelude queries followed
by at most seven weighted queries suffice. Every shorter prelude needs
at most nine queries in total. All prelude horizontal reads have unused
original segments after the prescribed multiplicities.

All amplitude comparisons above are equalities or disequalities in $R$.
In particular $t$, $a$ and $\delta-a$ are not divided out. The argument
survives nonunit amplitudes and $\delta=-\delta$. At $d=2$ the extra
two-$ab$-path splits are simply absent. This proves the universal upper
cap eleven.

### 55.3. A finite physical certificate excluding ten queries

Restrict the compatible fibre to the following ten integer shapes scaled
by the given nonzero $\delta$, with their forced verticals:

$$
\begin{aligned}
&0,\ U_{ab}-P_{ab},\ U_{ab}-L_{ab},\ U_{ab}-Q_{ab},\\
&U_{ab}-P_{ac}-P_{cb},\quad U_{ab}-P_{ac}-L_{cb},\quad
 U_{ab}-L_{ac}-L_{cb},\\
&U_{ab}-P_{ad}-P_{db},\quad U_{ab}-P_{ad}-L_{db},\quad
 U_{ab}-L_{ad}-L_{db}.
\end{aligned}
\tag{55.6}
$$

They remain ten distinct currents for every $d$ and nonzero $\delta$.
Their remaining error allowances are
$b=(2,2,2,2,0,0,0,0,0,0)$. At each physical coordinate the ten integer
predictions are either constant zero or have exactly two values,
$\{0,s\}$ for one fixed $s\in\{1,-1\}$. The mixed $P$-then-$L$
detour has middle vertical $+1$. The reverse mixed detour is deliberately
omitted: it would introduce $-1$ at that same vertical, producing three
symbols in general. Therefore the two symbols after scaling are distinct
even when $\delta$ is a nonunit or has order two.

Restrict replies at a nonconstant coordinate to its two honest symbols,
encoding zero as bit zero and the other symbol as bit one. Group identical
ten-bit prediction columns and sum their actual unused physical
capacities. The unused capacities come from precisely

$$
\begin{aligned}
\ell&=(4,5,4,5)^5\mathbin\Vert(1,1,1,1),\\
u&=(2,2,2,2)\mathbin\Vert(3,2,2,3)^4\mathbin\Vert(0,0,0,0).
\end{aligned}
\tag{55.7}
$$

Here powers mean concatenated repeats, and $\Vert$ denotes concatenation.
The original $46$ unused edges give sixteen nonconstant types with total
capacity $34$; the other twelve edges are constant on (55.6). The type
capacities, in the replay's first-occurrence order, are
$(2,3,2,3,3,2,3,2,3,2,3,2,1,1,1,1)$. In particular all four verticals
are single-use. Types are a bookkeeping device, with no additional copies
or transformed-coordinate access.

A state $(n,c,h)$ records remaining type capacities, additional mismatch
counts clipped at $b_i+1$, and the remaining horizon. Candidate $i$ is live
when $c_i\le b_i$. At most one live current is a winning state. Otherwise
zero horizon loses, and a state wins exactly when some available type
separating its live predictions has both reply successors winning at
horizon $h-1$. Querying type $q$ decreases $n_q$ by one and replaces

$$
c_i\longmapsto\min\{b_i+1,c_i+\mathbf1_{q_i\ne r}\},\qquad r\in\{0,1\}.
\tag{55.8}
$$

Constant questions may be omitted for this lower bound. Their common
honest reply changes no live cost and conveys no information, and the
type remains constant on every later live subset. A question outside the
mask has the same property. Removing such a question leaves more horizon
and no fewer informative coordinates; it cannot obstruct a successful
policy. Identical columns are interchangeable after encoding their own
two actual symbols, which justifies the capacity grouping.

A necessary condition for a binary depth-$h$ winning state is

$$
\sum_{i:c_i\le b_i}\ \sum_{j=0}^{\min(h,b_i-c_i)}\binom hj\ \le\ 2^h.
\tag{55.9}
$$

Indeed each live current has one transcript for every binary mismatch
pattern of weight at most $b_i-c_i$. This remains true for adaptive
questions: the next question and its honest symbol are determined by the
previous replies. Early stops can be padded with fresh physical queries,
retaining their output. There are enough unused coordinates since at
most ten continuation reads are under consideration. Constant questions
can be given an arbitrary second residue for this counting argument.
Different currents require disjoint transcript sets. Every counted
pattern extends to a legal static word, as explained below.

The portable program in §55.5 reconstructs the integer currents, the
actual capacities and the root $(n,0,10)$. Its finite recurrence returns
losing at that root. It then constructs a losing DAG and checks it without
consulting the recurrence solver: every node has at least two live
currents; a volume leaf violates (55.9); and every other node supplies a
losing reply successor for every available separating type, with the
capacity and cost changes (55.8). Horizons decrease by one along every
edge. A node with no such types is losing by the constant-question
argument. Induction proves the root losing, rather than merely failure
of one proposed policy.

The checked DAG has $13{,}843$ nodes, including $9{,}909$ volume leaves.
The generating recurrence visits $35{,}401$ states. These are finite
structural certificates for all moduli, not an extrapolation from residue
tests. Thus ten additional queries are impossible, proving exact eleven.

### 55.4. Static words, private randomness and the unchanged full response

For any live current on a lower-game transcript, assign the recorded
replies to the distinct queried coordinates, including the prescribed
prefix, and its honest values everywhere else in the fixed ambient set.
The prefix cost plus continuation discrepancies is at most four. This
defines one complete static word and the candidate has an integral lift.
Induction on a fixed deterministic policy reproduces the transcript on
that word. Two surviving currents give two such legal fixed inputs and
words, so a common transcript cannot identify the current. The decision
game describes indistinguishability; it does not change an experimental
word during its execution.

For a fixed modulus and finite ambient set there are finitely many
residue-current/static-word pairs. Choose integral representatives and
intersect the probability-one correctness and uniform-hard-cap events
over all these pairs, with the stated conditional-prefix implication.
A seed in this finite intersection would give a deterministic policy
with the same smaller conditional cap, contradicting §55.3. Thus the
lower bound holds for the stated private randomization. The actual word
is fixed before the private seed throughout; the upper policy is
deterministic. Errors outside the mask consume the same budget, and
cannot invalidate the upper bound. Honest off-mask completions already
suffice for the lower bound.

For response precision $p^k$, keep the entire retained integer boundary
matrices and the original zero extension $i$ of §45.8. Set

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad G=\sum_{j=0}^{k-1}(-p\Delta_1)^j.
\tag{55.10}
$$

The finite geometric identity gives $GA_p=A_pG=I\pmod{p^k}$. For an
integral mask input $\widetilde z$, put $x=i(\widetilde z)$. Then
$B_1x=0$ and

$$
A_px-x=B_2\bigl(pB_2^{\mathsf T}x\bigr)
\tag{55.11}
$$

is an actual integral boundary before reduction. On the response image,
$z\mapsto A_pi(z)$ and
$y\mapsto\operatorname{res}_{\rm mask}(Gy)$ are inverse output maps
requiring no queries. They preserve the integral input, received word,
physical query positions, prefix and private seed. Thus both conditional
caps equal $59$ in total for the entire ambient response, including all
off-mask output coordinates. The oracle still reads the original
circulation coordinates. Neither its observations nor the ambient
response operator, complex or output coordinate set is replaced.

### 55.5. Self-contained portable certificate and exact replay

The following is the complete standard-library replay, preserved
byte-for-byte from the research author's `nonconserved_replay.py`.
Save the fenced code as `nonconserved_replay.py` and run
`python3 -I -B nonconserved_replay.py`; it needs Python 3.9 or later and
no repository, certificate download or third-party package. It first
generates and independently checks the lower DAG, then checks the literal
upper policy on the stated finite families. Its certificate-checking
loop does not call `win`; the preceding generation step does.

```python
#!/usr/bin/env python3
"""Exact native nonconserved-48 fibre, small lower game, literal upper replay.

Standard library only. No repository access or full-domain native search.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb
import json

ROWS = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1))
LENGTHS = (4, 5, 4, 5) * 5 + (1,) * 4
USED = (2,) * 4 + (3, 2, 2, 3) * 4 + (0,) * 4
OFFSETS = tuple(sum(LENGTHS[:q]) for q in range(24))
SCREEN = (0, 1, 2, 3, 0, 2, 3, 0, 1, 3)


def current(horizontal, d=None):
    boundary, upper = [0] * 4, [0] * 4
    for q, value in enumerate(horizontal):
        a, b = ROWS[q // 4]
        boundary[a] -= value
        boundary[b] += value
        if q % 4 < 2:
            upper[a] -= value
            upper[b] += value
    assert all(x == 0 if d is None else x % d == 0 for x in boundary)
    answer = tuple(horizontal) + tuple(-x for x in upper)
    return answer if d is None else tuple(x % d for x in answer)


def physical(w):
    return tuple(x for x, n in zip(w, LENGTHS) for _ in range(n))


BASE = [current([0] * 20)]
for j in (1, 2, 3):
    h = [0] * 20
    h[0], h[j] = 1, -1
    BASE.append(current(h))
BASE = tuple(BASE)


def classified_fibre(d, delta):
    """Full normalized fibre: received delta on U_ab, zero elsewhere."""
    assert 0 < delta < d
    received = [0] * 20
    received[0] = delta
    out = {}

    def add(errors):
        h = [(r - errors.get(q, 0)) % d for q, r in enumerate(received)]
        w = current(h, d)
        cost = sum(USED[q] for q, a in errors.items() if a % d)
        assert cost <= 4
        assert sum(USED[q] for q in range(20) if w[q] != received[q]) == cost
        out[w] = cost

    for i in range(4):
        add({i: delta})
    for i, j in combinations(range(4), 2):
        for alpha in range(1, d):
            beta = (delta-alpha) % d
            if beta:
                add({i: alpha, j: beta})
    for left, right in ((1, 2), (3, 4)):
        for i, j in product((1, 2), repeat=2):
            add({4*left+i: delta, 4*right+j: delta})
    assert len(out) == 6*d
    assert Counter(out.values()) == Counter({2: 4, 4: 6*d-4})
    return out


def lower_shapes():
    # Deliberately omit L_left/P_right: its middle vertical has the opposite
    # sign, so keeping it would give THREE symbols except at order two.
    words = list(BASE)
    for left, right in ((1, 2), (3, 4)):
        for i, j in ((1, 1), (1, 2), (2, 2)):
            h = [0] * 20
            h[0], h[4*left+i], h[4*right+j] = 1, -1, -1
            words.append(current(h))
    return tuple(words)


class BinaryGame:
    def __init__(self):
        self.words = lower_shapes()
        self.limits = (2,) * 4 + (0,) * 6
        grouped = {}
        for q, length in enumerate(LENGTHS):
            capacity = length - USED[q]
            raw = tuple(w[q] for w in self.words)
            if not capacity or len(set(raw)) < 2:
                continue
            values = sorted(set(raw))
            assert len(values) == 2 and 0 in values and abs(values[1]-values[0]) == 1
            # Bit 0 is the zero current's reply; bit 1 is the other reply.
            prediction = tuple(int(x != 0) for x in raw)
            grouped.setdefault(prediction, []).append((q, capacity))
        self.predictions = tuple(grouped)
        self.groups = tuple(tuple(grouped[p]) for p in self.predictions)
        self.caps = tuple(sum(n for _, n in group) for group in self.groups)
        self.win = cache(self._win)

    def live(self, costs):
        return tuple(i for i, c in enumerate(costs) if c <= self.limits[i])

    def volume(self, costs, h):
        return sum(sum(comb(h, j) for j in range(min(h, self.limits[i]-costs[i])+1))
                   for i in self.live(costs))

    def choices(self, caps, costs):
        live = self.live(costs)
        qs = [q for q, n in enumerate(caps) if n and
              len({self.predictions[q][i] for i in live}) > 1]
        qs.sort(key=lambda q: abs(sum((1 if self.predictions[q][i] else -1)*
                                      (self.limits[i]+1-costs[i]) for i in live)))
        return qs

    def successor(self, caps, costs, q, reply):
        return (tuple(n-(j == q) for j, n in enumerate(caps)),
                tuple(min(self.limits[i]+1, c+(p != reply))
                      for i, (c, p) in enumerate(zip(costs, self.predictions[q]))))

    def _win(self, caps, costs, h):
        if len(self.live(costs)) <= 1:
            return True
        if not h or self.volume(costs, h) > 2**h:
            return False
        assert self.win.cache_info().misses < 50000, 'small-replay state bound'
        for q in self.choices(caps, costs):
            if all(self.win(*self.successor(caps, costs, q, a), h-1) for a in (0, 1)):
                return True
        return False

    def certificate(self, horizon):
        """Construct a losing DAG, then check it without consulting win()."""
        dag = {}

        def build(caps, costs, h):
            key = caps, costs, h
            if key in dag:
                return
            if self.volume(costs, h) > 2**h:
                dag[key] = None
                return
            branches = []
            for q in self.choices(caps, costs):
                for a in (0, 1):
                    child = (*self.successor(caps, costs, q, a), h-1)
                    if not self.win(*child):
                        branches.append((q, a, child))
                        build(*child)
                        break
                else:
                    raise AssertionError('A winning question invalidates the lower bound')
            dag[key] = tuple(branches)

        root = self.caps, (0,) * 10, horizon
        assert not self.win(*root)
        build(*root)
        # Independent inductive certificate check: every possible separating
        # question has an explicitly certified losing reply. Constant questions
        # have a cost-free common reply and cannot help at any later live subset.
        for (caps, costs, h), branches in dag.items():
            assert len(self.live(costs)) >= 2
            if branches is None:
                assert self.volume(costs, h) > 2**h
            else:
                assert h > 0
                assert {q for q, _, _ in branches} == set(self.choices(caps, costs))
                for q, a, child in branches:
                    assert child == (*self.successor(caps, costs, q, a), h-1)
                    assert child in dag
        return {"nodes": len(dag), "sphere_leaves": sum(v is None for v in dag.values()),
                "horizons": dict(sorted(Counter(k[2] for k in dag).items()))}


def recover(word, d):
    """Literal 48+11 upper policy for the unanimous ab-column branch.

    Derives its comparison current from the actual prefix; no totals or
    candidate identity are supplied. Returns the full 94-coordinate current.
    """
    assert d >= 2 and len(word) == 94
    used, trace = [0] * 24, []
    first = []

    def read(q):
        assert used[q] < LENGTHS[q]
        p = OFFSETS[q] + used[q]
        used[q] += 1
        trace.append(p)
        return word[p] % d

    first = [read(q) for q in range(20)]
    for e in range(5):
        for kind in SCREEN[4:]:
            q = 4*e+kind
            if used[q] < USED[q]:
                assert read(q) == first[q], 'Outside the unanimous branch'
    assert len(trace) == 48 and tuple(used) == USED
    boundary = [0] * 4
    for q, value in enumerate(first):
        a, b = ROWS[q//4]
        boundary[a] -= value
        boundary[b] += value
    delta = boundary[1] % d
    assert delta and tuple(x % d for x in boundary) == (-delta % d, delta, 0, 0)
    h = first.copy()
    h[0] = (h[0]-delta) % d
    baseline = current(h, d)
    live = classified_fibre(d, delta)

    def observe(q):
        r = (read(q)-baseline[q]) % d
        for w in list(live):
            live[w] += (w[q] != r)
            if live[w] > 4:
                del live[w]
        assert live, 'Illegal four-substitution word'
        return r

    a = observe(20)  # Actual V_a.
    if a not in (0, delta):
        observe(21)  # Actual V_b.
    elif a == 0:
        if observe(0) == delta and observe(1) == 0:
            observe(21)
    else:
        if observe(2) == 0 and observe(3) == 0:
            observe(21)
    weight = sum(5-c for c in live.values())
    assert len(trace)-48+weight-1 <= 11
    while len(live) > 1:
        q = next(q for q in range(24) if used[q] < LENGTHS[q] and
                 len({w[q] for w in live}) > 1)
        old_weight = sum(5-c for c in live.values())
        observe(q)
        assert sum(5-c for c in live.values()) < old_weight
    answer = next(iter(live))
    assert len(trace) <= 59 and len(trace) == len(set(trace))
    return physical(tuple((b+x) % d for b, x in zip(baseline, answer))), trace


def received(w, d, delta, suffix_errors=(), shift=None):
    out = list(physical(w))
    for q in range(20):
        for j in range(USED[q]):
            out[OFFSETS[q]+j] = delta if q == 0 else 0
    for p, value in suffix_errors:
        out[p] = value % d
    if shift is not None:
        out = [(a+b) % d for a, b in zip(out, physical(shift))]
    return tuple(out)


def main():
    assert sum(LENGTHS) == 94 and sum(USED) == 48
    game = BinaryGame()
    lower = game.certificate(10)
    assert len(game.predictions) == 16
    fibre_cases = 0
    translated_cases = 0
    for d in range(2, 13):
        h = [0]*20
        h[0], h[1], h[6], h[7] = 2, -2, 3, -3
        shift = current(h, d)
        for delta in range(1, d):
            fibre = classified_fibre(d, delta)
            for w in game.words:
                assert tuple(delta*x % d for x in w) in fibre
            for w, cost in fibre.items():
                answer, _ = recover(received(w, d, delta, shift=shift), d)
                expected = physical(tuple((a+b) % d for a, b in zip(w, shift)))
                assert answer == expected
                translated_cases += 1
            fibre_cases += 1
    fresh = tuple(OFFSETS[q]+j for q in range(24) for j in range(USED[q], LENGTHS[q]))
    assert len(fresh) == 46
    binary_cases, maximum = 0, 0
    witness = None
    for w, cost in classified_fibre(2, 1).items():
        full = physical(w)
        for number in range(5-cost):
            for error_positions in combinations(fresh, number):
                errors = tuple((p, 1-full[p]) for p in error_positions)
                word = received(w, 2, 1, errors)
                answer, trace = recover(word, 2)
                assert answer == full
                binary_cases += 1
                if len(trace) > maximum:
                    maximum = len(trace)
                    witness = {"honest_types": w, "changed_suffix": errors,
                               "received_word": word, "query_positions": trace}
    assert binary_cases == 4336 and maximum == 59
    # Third-value corruptions and nonunit/order-two delta at varied moduli.
    third_cases = 0
    for d in (3, 4, 6, 9, 12):
        for delta in range(1, d):
            for base in BASE:
                w = tuple(delta*x % d for x in base)
                for a, b in product(range(d), repeat=2):
                    errors = ((90, a), (91, b))  # Original V_a,V_b.
                    answer, _ = recover(received(w, d, delta, errors), d)
                    assert answer == physical(w)
                    third_cases += 1
    output = {"result": "Exact continuation 11, fixed-prefix total 59",
              "scope": "unanimous 48-prefix with nonzero syndrome delta*D_ab",
              "lower": {"integer_currents": 10, "binary_types": 16,
                        "horizon_10_wins": False, "certificate": lower,
                        "solver_cache": game.win.cache_info()._asdict()},
              "fibre_checks": {"moduli": [2, 12], "nonzero_delta_cases": fibre_cases,
                               "translated_honest_suffix_cases": translated_cases},
              "upper": {"complete_binary_words": binary_cases,
                        "third_value_cases": third_cases, "maximum_total": maximum,
                        "incorrect_currents": 0, "repeated_coordinates": 0},
              "longest_binary_witness": witness}
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
```

### 55.6. Provenance, independent audit and unresolved scope

The source packet is `petz-smith-jacobi-dec11/smith`, containing
`nonconserved_proof.txt`, `nonconserved_replay.py` and
`nonconserved_replay_result.json`. Their SHA-256 digests, respectively,
are `7c8b1d8966ac6b035eb591f4bb6bde5622c5a263c30c37689fd3c753be22a72e`,
`06094a96d392f7aaa25305eef74e29c947d8a315eaa5f54cd2db7064a0a795e4`,
and `b6669d7b55f0bf1b77ec02a2beaa6cf96a94015cf56cbfe5a1cc9664595e659a`.
The saved independent `smith-review/replay-result.json` has the identical
last digest. The complete replay had already been independently rerun
byte-identically before this audit. This audit checked the all-modulus
classification and prelude algebra, physical capacity grouping, lower
game and volume pruning, static completion, seed quantifiers and output
equivalence, and separately reran only the small lower-certificate check.

The saved replay reports all $4{,}336$ normalized binary static words in
the complete prefix fibre, $3{,}432$ specified translated honest-suffix
cases over $d=2,\ldots,12$ and every nonzero $\delta$, and $9{,}912$
third-value cases over $d=3,4,6,9,12$. It found no incorrect current and
no repeated physical coordinate, with maximum total $59$. It also saves
an explicit longest binary static word and its $59$ original query IDs.
These $17{,}680$ tests corroborate the proof; the nonbinary tests do not
enumerate all legal suffixes, translations or ambient substituted words.
Universality follows from §§55.1–55.4 and the two-symbol certificate.
No new ambient matrix reconstruction or Lean/kernel verification is
claimed.

The geometry, integral lifts and fixed-word model are inherited from
main-volume §§5, 11, 14, 19 and 30 and continuation §§43.5, 44.1 and 45.1.
The weighted continuation is Lemma 45.4, the full-response inverse is
Proposition 45.8, the four-row-current decision obstruction is the method
of §49, and the prescribed conserved-prefix comparison is §54. The new
contribution is the complete nonconserved common-row fibre and its exact
eleven-query continuation, with the ten-current all-modulus certificate.
This is a repo-derived ordinary proof, independently audited here from
the supplied proof and replay using the local Theory writing skill;
it makes no external literature-priority claim.

The unrestricted four-substitution full-current and full-response cap
remains unresolved. The inherited unrestricted lower bound is $56$
from (45.19). This section proves neither an unrestricted upper bound
$56$, $57$ or $59$, nor an unrestricted lower bound $57$, $58$ or $59$.
A global policy can route differently before committing to this prefix;
the present result obstructs extending the conserved-$48$ policy simply
by finishing this nonconserved branch within total $56$ or $57$.
The conserved branch remains exactly $48+8$. Marked-repeat branches,
other source syndromes, attached forests and scalar/CSS optimality are
not settled by this result.

## 追加锚（本行以下为增补区）

## 56. Shared-edge recovery at every fixed stretch: capped allocation and ambient CSS separation

This section extends the joint-detour fixed theorem of the main volume
from stretch tied to substitution budget to an independently fixed stretch.
It also separates two actual ambient realizations with the same abstract
Smith and whole-mask CSS data. The scalar and conditional adaptive results
of §§44–55 keep their original targets and attributions.
The supplied research manuscript is preserved verbatim in
[the author bundle](../../../replay/smith-fixed-stretch-56/author/proof.txt),
with its [antecedent extracts](../../../replay/smith-fixed-stretch-56/author/antecedents.txt).
The present append supplies an independently audited, self-contained statement
and proof; it makes no claim of external priority or Lean acceptance.

### 56.1. Original coordinates, coefficient rings and static words

Fix integers $s\ge1$, $r_1,r_2\ge2$ and a finite source theta whose
three internally disjoint branches from $a$ to $b$ have lengths
$(1,r_1,r_2)$. Attach any finite forest meeting the core only at its
roots, with no new source cycle. Let $m$ count all source edges.
Replace each row by private paths $(U,P,L,Q)$ of lengths
$(s,s+1,s,s+1)$ in the upper, upper, lower and lower layers.
Each source vertex has exactly one actual lower-to-upper vertical.
Every original segment is a separate physical coordinate.
Orient core rows from $a$ to $b$ and write $D$ for head-positive
source incidence. A mask circulation is exactly a word satisfying

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad V=-DS.
$$

Leaf elimination gives zero forest totals and constant core branch
totals $(x_0,x_1,x_2)=(-x-y,x,y)$. Put $H=\sum_f(U_f+Q_f)$.
Every solution over $R=\mathbb Z/d$, $d\ge2$, lifts integrally:
lift $x,y$, use these integral branch totals and zero forest totals,
lift $U,P,L$ independently, and set $Q=T-U-P-L$, $V=-D(U+P)$.
No division or saturation assertion over a finite ring is needed.

Fix one finite ambient edge set. The integral input, an erasure set
of size at most $e$, and a complete received word on its complement
with at most $t$ substituted coordinates are fixed before any private
seed. Honest off-mask input is zero. A query reads one fresh original
coordinate, returning its fixed residue or the erasure flag $\bot$.
Off-mask corruption consumes the same budgets. A fixed readout chooses
its set before any replies. Here $t,e$ are arbitrary nonnegative integers.

Two inputs with different targets and projected Hamming distance $L$
share a legal queried transcript exactly when $L\le2t+e$.
Necessity follows by deleting the at most $e$ flagged positions and
using the triangle inequality. For sufficiency erase up to $e$
differing positions and split the remaining at most $2t$ between two
sets of size at most $t$, selecting the opposite candidate's replies
on each part. Extend unqueried positions honestly separately for the
two candidates. Both full instances are static. Consequently the
required distance is $K=2t+e+1$.

The targets below are $(x,y)\in R^2$, its reduction in
$(\mathbb Z/r)^2$ for a fixed divisor $r>1$ of $d$, and the joint zero
test of either pair. A mark $c(x,y)\in(\mathbb Z/n)^2$ of common order
$r=n/\gcd(n,c)>1$ is equivalent to that quotient when $r\mid d$.
Order-one marks are constant and require zero queries. If $r\nmid d$,
zero and $d$ times a unit source circuit have the same entire residue
word but different marks and zero statuses, so recovery is impossible
even with no corruption. Raw integer totals are not finite-precision targets.

### 56.2. Hyperplane distance and the complete capped minimum

**Lemma 56.1 (Capped branch hyperplane).** For positive integers
$C_0\le C_1\le C_2$ and $K\ge1$, integers $0\le W_i\le C_i$ with
$W_i+W_j\ge K$ for all $i\ne j$ exist exactly when $K\le C_0+C_1$.
When feasible their minimum sum is

$$
M=\max\{\lceil3K/2\rceil,\ 2K-C_0\}.
$$

Proof. The two smallest capacities give feasibility's necessary condition.
Summing the three pair constraints gives $\sum W_i\ge\lceil3K/2\rceil$;
summing those involving $W_0$ gives $\sum W_i\ge2K-W_0\ge2K-C_0$.
For attainment put $a=\min(C_0,\lfloor K/2\rfloor)$ and choose
$(W_0,W_1,W_2)=(a,K-a,K-a)$. If $C_0<\lfloor K/2\rfloor$,
feasibility ensures $K-C_0\le C_1\le C_2$, and the sum is $2K-C_0$.
Otherwise even $K=2h$ gives $(h,h,h)$; odd $K=2h+1$ gives
$(h,h+1,h+1)$, with feasibility forcing $C_1\ge h+1$ when $C_0=h$.
This includes $K=1$.

**Theorem 56.2 (Exact fixed original-coordinate count).** In the model
of §56.1 let

$$
\lambda=s(1+\min(r_1,r_2)),\qquad
M_s(K)=\max\{\lceil3K/2\rceil,\ 2K-s\}.
$$

For every $d\ge2$, the exact fixed-query count for each nonconstant
pair target and joint zero test specified there is $4M_s(K)$ if
$K\le\lambda$, and is infinite otherwise. The same count holds for
pointwise almost-sure zero-error private randomized fixed readouts
with a single uniform almost-sure hard cap. Every optimal fixed set
consists of core horizontals, with the same count $w_f\le s$ on all
four paths of row $f$, $\sum_f w_f=M_s(K)$, and branch sums obeying
all three pair constraints. Positions within each constant path are arbitrary.

Proof. In each upper-layer row take the smaller query count on $U,P$,
and sum these minima along each core branch to obtain $W_i$.
For any two branches, route a signed unit circuit entirely in the
upper layer through a cheaper path on each row. This is an integral
circulation, has zero vertical, forest and off-mask coefficients,
and changes the pair target by a unit, also in every nontrivial quotient.
Its queried support is $W_i+W_j$, so all pair sums must be at least $K$.
Since each row minimum is at most $s$, branch capacities are
$(s,sr_1,sr_2)$, with detours reordered if necessary.
Lemma 56.1 forces at least $2M_s(K)$ upper horizontal queries.
The lower-layer $L,Q$ witnesses force another $2M_s(K)$.
Vertical, forest and ambient queries cannot help these witnesses.
If $K>\lambda$, even the full mask fails the condition.

For attainment distribute the lemma's $W_i$ along branch rows as
integers $0\le w_f\le s$, filling successive rows up to $s$ if desired.
Query $w_f$ distinct segments of each of the four paths in row $f$.
For an arbitrary horizontal-only set, let $w_f$ instead be the minimum
of its four path counts. Its exact projected pair distance is

$$
\min_{i\ne j}(W_i+W_j),\qquad W_i=\sum_{f\in B_i}w_f.
$$

Indeed a difference with different quotient target has nonzero branch
totals on at least two branches. On every row of each such branch,
at least one of the four path coefficients is nonzero, costing at least
$w_f$ discrepancies. This is the hyperplane equation
$x_0+x_1+x_2=0$ and the row sum equation, without division by a nonunit.
Conversely route a unit circuit on a minimizing pair through a cheapest
of all four paths on each row and set the actual verticals to $-D(U+P)$.
Those verticals are unqueried. This integral witness attains the distance
and compares zero with a nonzero target, so the zero tests have the same minimum.
The proposed allocation therefore attains $4M_s(K)$.

At optimal size all lower-bound charges exhaust the available queries:
there are no noncore queries, both layer weight sums are $M_s(K)$,
and the two path counts in each layer agree row by row.
Apply the preceding distance formula to the rowwise minimum of these
two layer counts. Its sum is at least $M_s(K)$ by Lemma 56.1 and
at most each layer sum, so the layers agree on every row.
This proves the asserted characterization; its converse follows from distance.

For the decoder, group the $j$-th selected $U,P,L,Q$ coordinates of
each row and add their four separately charged replies. Flag a group
if any member is erased. The groups are disjoint, so at most $e$ are
flagged and at most $t$ unflagged sums are wrong. Enumerate $(x,y)\in R^2$
and retain pairs whose repeated branch values $(-x-y,x,y)$ disagree
with at most $t$ unflagged sums. The true pair survives. Any two pairs
differ on at least $K$ groups before flags and $2t+1$ afterward,
so exactly one survives. Reduce replies modulo $r$ first for a quotient.
No polynomial bound in $\log d$ is claimed for this finite decoder.

There are finitely many residue inputs, erasure sets and full received
words on the fixed ambient edge set. Choose one integral representative
per input. Intersect their correctness and uniform hard-cap events of
probability one. A seed in this finite intersection gives a deterministic
fixed readout with the same cap, to which the lower bound applies.
This argument asserts no exact adaptive count. When $K>\lambda$,
the shortest unit source circuit and zero share an entire legal word,
so that impossibility also excludes adaptive and randomized recovery.

### 56.3. Two actual simplicial ambient complexes

**Theorem 56.3 (Identical abstract Smith and whole-mask CSS towers).**
For every prime $p$ and integer $k\ge1$ put $n=p^k$, $c=p^{k-1}$.
There are finite simplicial complexes $X_D,X_A$ containing exactly the
same physical mask $G$ such that

$$
H_1(X_D;\mathbb Z)=H_1(X_A;\mathbb Z)=(\mathbb Z/n)^2,
\qquad i_{D*}[z]=c(x,y),\quad i_{A*}[z]=c(H,x).
$$

Their nonunit integral Smith factors are $n,n$ and their abstract
mask inclusions agree after a unimodular domain change, with image
$(c\mathbb Z/n)^2$ and cokernel $(\mathbb Z/c)^2$.
Put a cyclic $q=p^a$ dimensional qudit on every actual ambient edge,
for every $a\ge1$, with vertex coboundary X checks and actual triangle
boundary Z checks. Both codes have dimension $p^{2\min(k,a)}$.
The mask-supported logical Z group is zero for $a<k$ and $(\mathbb Z/p)^2$
for $a\ge k$; its logical X group is zero for every $a$.
Erasure of the entire mask is therefore correctable exactly when $a<k$.
Nevertheless, erasure of the identical $2s+1$ coordinates of a single
upper $U-P$ connector is correctable in $X_D$ and uncorrectable in
$X_A$ whenever $a\ge k$.

Proof. The maps $f_D=(x,y)$ and $f_A=(H,x)$ from the integral mask
cycle lattice to $\mathbb Z^2$ are onto. Two P-only source circuits
give the standard basis for $f_D$. An upper row connector and the
first P-only source circuit give it for $f_A$; these witnesses have zero verticals.
The mask has cycle rank $b=3m+2$. Take its spanning-tree fundamental
circuits $\gamma_j$, and extend the tree by a private anchor path
to two disjoint off-mask three-edge survivor circles $u_1,u_2$.
For either $f$ attach one word disc for each rim

$$
\gamma_j u_1^{-cf(\gamma_j)_1}u_2^{-cf(\gamma_j)_2},
$$

and attach two more for $u_i^n$. Base all walks along the tree.
To realize this by actual simplices, first take a triangulated graph
cylinder and place each rim at its own positive height. For a rim
walk $(v_j)_{j\bmod\ell}$ introduce private occurrence vertices $z_j$,
the triangles $(v_j,v_{j+1},z_{j+1})$ and $(v_j,z_{j+1},z_j)$,
and a fan triangulation of the private polygon $(z_j)$.
Adjacent rim vertices differ and $\ell\ge3$; repeated rim vertices
and edges at different occurrences cause no duplicate simplex because
the occurrence vertices are private. This is a disc with its boundary
attached by the specified walk. Its interior is embedded.
The bottom mask, including each single vertical, is unchanged.
The cylinder retracts to the extended graph, and the relative attachment
sequence gives exactly one rim relation per disc on first homology.
Every $\gamma_j$ relation has its own unit pivot. Eliminate them;
the only remaining relations are $nu_1=nu_2=0$. This proves the stated
homology and actual inclusion maps. Since each $f$ is onto a free group,
it splits integrally and has primitive rank two, proving the abstract
inclusion assertion. These domain identifications do not preserve supports.
No equality of the two ambient boundary matrices, mixed $A_5$ representation,
bounded check weight, or efficient direct-power construction is asserted.

Let $g=p^{\min(k,a)}$. Since $H_0(X;\mathbb Z)=\mathbb Z$ is free,
the coefficient exact sequence gives $H_1(X;\mathbb Z/q)=(\mathbb Z/g)^2$.
Writing $B_1,B_2$ for actual integer boundaries, $B_1B_2=0$ proves check
commutation. The projector rank is

$$
\frac{q^{|E(X)|}}{|\operatorname{im}B_1^T|\,|\operatorname{im}B_2|}
=\frac{|\ker B_1|}{|\operatorname{im}B_2|}=g^2.
$$

Equality of the image sizes of $B_1$ and $B_1^T$ follows from integer
Smith form or finite character duality; $\mathbb Z/p^a$ is not treated
as a field. Mask-supported cycles lift integrally and have logical
class $cf(z)\in(\mathbb Z/g)^2$, giving the asserted Z group.
A mask-supported ambient cocycle vanishes on both off-mask survivor
circles, which generate integral first homology. Its Hom class is zero;
the degree-one universal-coefficient theorem has no Ext term since
$H_0$ is free. Thus it is an ambient coboundary. This also holds on
every subset of the mask and proves the X assertion.

Cyclic generalized Paulis span the full operator algebra. A Pauli
not centralizing the checks has zero code compression by conjugation.
A centralizing Pauli is scalar exactly when its homological and
cohomological logical classes vanish. For a nonzero Z class a character
of $(\mathbb Z/g)^2$ in $\mathbb Z/q$ detects it and gives an X logical
with nontrivial commutation phase. In particular a generator character
has value $q/g$, not necessarily one, on a survivor.
Knill–Laflamme scalar compression therefore proves the whole-mask claim
in every cyclic prime-power dimension, including $p=2,k=1$.
Finally a cycle supported on the upper connector is a multiple of it.
It has $(x,y)=(0,0)$ and $(H,x)=(1,0)$ for the unit multiple.
Its X logical group is already zero. Its class is zero in $X_D$ and
nonzero of order $p$ in $X_A$ for $a\ge k$, proving the proper-subset separation.

### 56.4. Retained qudits, unknown errors and recovery

**Theorem 56.4 (Sharp retained-mask recovery).** For model $D$ and
every $a\ge k$, retain a fixed set $Q\subseteq G$, permanently erase
the remaining mask qudits, protect all off-mask qudits, and permit at
most $t$ arbitrary unknown errors and $e$ additional flagged erasures
on retained qudits. Universal exact quantum recovery exists exactly
when every mask cycle of nonzero logical class has at least $K=2t+e+1$
support hits in $Q$. The exact minimum $|Q|$ is consequently the value
in Theorem 56.2. For $a<k$, zero retained mask qudits suffice.
In model $A$, for $a\ge k$, even retaining the entire mask cannot give this recovery
when $2t+e\ge2s+1$.

Proof. Fix a flag pattern. The error span is generated by Paulis on
permanently erased and flagged positions, times Paulis on at most $t$
further retained positions. Pairwise error products have arbitrary
support on the permanent and flagged sets and at most $2t$ additional
retained positions. Conversely any such additional support splits
between two errors of size at most $t$. Varying the flag patterns of
size at most $e$ gives exactly the threshold in the statement.
Every mask-supported X logical vanishes. Hence a product has nonscalar
compression precisely when its Z part is a mask cycle with nonzero
$c(x,y)\in(\mathbb Z/g)^2$ and at most $2t+e$ hits in $Q$.
For $a\ge k$ this is the common quotient $(x,y)\bmod p$, so Theorem
56.2 applies. This establishes correction for arbitrary errors by the
Pauli span and scalar-compression criterion, not only for Pauli noise.
It is a quantum recovery statement with protected ambient qudits,
not an adaptive classical measurement protocol. For model $A$ the
unit connector supplies the stated size-$2s+1$ nontrivial logical.

For completeness a finite recovery prescription follows from the same
criterion. Take a finite error basis $E_j$, code projector $P$, and
$PE_i^*E_jP=\alpha_{ij}P$. Diagonalize the positive semidefinite matrix
$\alpha$. Normalize each positive-eigenvalue error combination $F_l$
and put $V_l=F_lP$. Then $V_l^*V_m=\delta_{lm}P$ and the range
projectors $\Pi_l=V_lV_l^*$ are orthogonal. For a fixed code state
$\sigma$ the channel

$$
\mathcal R(Y)=\sum_l V_l^*YV_l+
\operatorname{Tr}\!\left((I-\sum_l\Pi_l)Y\right)\sigma
$$

is completely positive and trace preserving. Expanding each error in
the normalized combinations proves that it restores every code state
for every trace-preserving noise in the specified span. Null Gram
directions annihilate the code and require no inverse.

### 56.5. Full ambient Hodge response remains a different target

**Theorem 56.5 (Full-vector response and strict separation).** On each
of its own actual ambient complexes, over $\mathbb Z/p^k$, set

$$
\Delta=B_1^TB_1+B_2B_2^T,\qquad A=I+p\Delta,\qquad
J=\sum_{j=0}^{k-1}(-p\Delta)^j.
$$

The target consisting of the entire vector $Ai(z)$ is equivalent to
the full input current $z$, by query-free inverse maps using $J$.
All off-mask response coordinates are retained. Both targets are
impossible in either model whenever $2t+e\ge2s+1$.
Thus for $2s+2\le K\le\lambda$, model $D$ has finite exact pair/class
readout cost $4M_s(K)$ and the same retained-qudit cost for every $a\ge k$, while model $A$
class recovery and both models' full-current/full-response recovery
are impossible under the same physical corruption budgets.

Proof. The finite geometric series gives $AJ=JA=I$, also for $p=2$
and $k=1$. For a cycle $i(z)$,
$Ai(z)-i(z)=B_2(pB_2^Ti(z))$, so the response is a cycle in its actual
ambient class. Knowing the current computes all of $Ai(z)$; knowing
the full response, apply $J$ and restrict to the original mask.
These operations preserve the input oracle, static word, flags and seed.
$A$ is local to edges sharing a vertex or triangle, and $J$ has that
adjacency radius at most $k-1$. The connector and zero have different
full responses by invertibility. When $2t+e\ge2s+1$, erase and split
their support as in §56.1 to obtain a common entire static word.
This excludes even adaptive policies for full current and response,
and excludes model $A$ class recovery. Theorem 56.4 gives its quantum
counterpart. No truncated response, rational projection, harmonic
replacement, nonunit division, or identification of the two ambient
matrices occurs.

### 56.6. Concrete counts, antecedents and reproducible evidence

For pure substitutions the exact pair count is $12t+8$ for $0\le t\le s$,
then $16t+8-4s$ for $s<t\le\lfloor(\lambda-1)/2\rfloor$, and infinite
thereafter. For $s=4,r_1=r_2=2$ this gives
$8,20,32,44,56,72,\infty,\ldots$; the $72$ value is inherited from
main-volume Theorem 19.3. For two source squares sharing one edge,
$s=4,r_1=r_2=3$, the mask has $7\cdot18+6=132$ original edges and
the sequence is $8,20,32,44,56,72,88,104,\infty,\ldots$.
At six substitutions use branch weights $(4,9,9)$ and row weights
$4;(4,4,1);(4,4,1)$. At seven use $(4,11,11)$ and
$4;(4,4,3);(4,4,3)$. Full current and full ambient response already
fail at five substitutions because the connector has nine edges.
Nonzero nonunit multiples retain its entire current support, while
class impossibility uses a unit multiple so that its order-$p$ class survives.

The distance/error-erasure and homological CSS mechanisms are standard:
[Knill and Laflamme, Theorem 3.2](https://arxiv.org/abs/quant-ph/9604034)
provides scalar compression and constructive recovery;
[Hostens, Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0408190)
provides cyclic composite-dimensional Pauli formalism; and
[Dennis, Kitaev, Landahl and Preskill](https://arxiv.org/abs/quant-ph/0110143)
explains supported homological logicals and distance. The bounded
antecedent extracts preserve exact locations and PDF hashes. The new
claim here is the fixed-stretch capped physical allocation and the
specified paired two-survivor realization relative to the existing
source, not a priority claim about those general principles.

Portable standard-library commands from the repository root are:

```sh
python3 -I -B replay/smith-fixed-stretch-56/author/replay.py
python3 -I -B replay/smith-fixed-stretch-56/check_independent.py
```

The independently rerun author output is byte-identical to
[the submitted result](../../../replay/smith-fixed-stretch-56/author/replay_result.json):
364 capacity triples, 161,070 weight tuples, 4,459 thresholds,
131,050 actual simple circuits, 440,224 binary grouped static words,
172 small mixed-erasure words, 120 coefficient/model cases and four
actual simplicial ambient complexes. The grouped words use four
separately charged original coordinates per group. The ambient checks
keep full vectors, including nonzero off-mask response entries.
The author's recorded Python compatibility launch failure is preserved;
it does not alter the completed result or theorem scope.

The [independent checker](../../../replay/smith-fixed-stretch-56/check_independent.py)
imports no author code. It separately exhausts bounded capped allocations,
row hyperplanes over moduli $2,3,4,6$, mixed physical grouped decoders,
and normalized characters in the coefficient tower. It independently
constructs actual simplicial boundaries at $(p,k)=(2,1),(2,2),(3,2)$
for both models, checks $B_1B_2=0$, contracts a graph tree, and performs
integral unit and Euclidean row operations on the triangle relations.
The residual rank-two presentations have Smith factors $p^k,p^k$;
transporting the actual connector through the same operations gives
order one in $D$ and order $p$ in $A$. It also checks the full-vector
Hodge inverse. This additional audit is distinct from the author's
presentation-only Smith certificate. Exact results, original bytes and
hash provenance are included in the replay bundle.
Finite checks corroborate the arbitrary-parameter proofs above; they
do not establish them by sampling. Existing unrestricted adaptive
questions, frozen coverage and Lean/kernel acceptance remain outstanding.

## 追加锚（本行以下为增补区）

## 57. Unrestricted exact fifty-six-query recovery with four static substitutions

This addition advances the unrestricted question left open in §§45.7 and
55.6 at fixed Theory revision `54ff6d630793348fef98301f08ee10ec8e7593bb`.
The literal mask, coefficient ring, whole-word quantifiers and full-current
target are those of §45.1. The prescribed-prefix equalities in §§54–55
retain their scopes. The policy below makes its decisions after forty
queries, before committing to their longer repetition prefixes. Section
56's fixed pair/class readout theorem is a different target and is not
used as an adaptive full-current bound.

### 57.1. Physical list, exact fibres and the finishing rule

**Lemma 57.1 (Complete forty-read fibres on the original mask).** Orient
the source rows as $(ab,ac,cb,ad,db)$ and use the original twenty paths
$(U,P,L,Q)$, of lengths $(4,5,4,5)$ on each row, together with the four
single lower-to-upper verticals. Work over $R=\mathbb Z/d$, $d\ge2$.
Read one segment of every path and then a second, different segment of
every path. If the two replies on each path agree, let $r$ be these
observed coefficients, let $F_e=\sum_{q\text{ in }e}r_q$, and put
$\sigma=DF$. Every compatible current is exactly

$$
h=r-\varepsilon,\qquad
\sum_qD_{\operatorname{row}(q)}\varepsilon_q=\sigma,
\qquad |\operatorname{supp}\varepsilon|\le2,
\qquad V=-D(U+P).
\tag{57.1}
$$

Its observed discrepancy count is $2|\operatorname{supp}\varepsilon|$.
For $\sigma=0$ there are exactly $1+30(d-1)$ currents: the reporting
current at cost zero and all others at cost four. For
$\sigma=\delta D_e$, $\delta\ne0$, there are exactly $6d+24$ currents
if $e=ab$, and $6d+8$ for each other row. Four have cost two and all
others cost four. At any other legal syndrome all candidates cost four;
each compatible pair of distinct source rows contributes exactly sixteen
currents, with uniquely determined nonzero error amplitudes.

Every current here lifts integrally. At every later transcript, retain
candidates with actual mismatch count $c\le4$ and weight $5-c$. A list
of total weight $W$ is recoverable in at most $W-1$ additional fresh
original-coordinate queries.

**Proof.** A nonzero change to a reported coefficient disagrees with
both observed segments. With budget four, at most two coefficients
change. Conservation is exactly (57.1), and the genuine verticals are
forced. Lemma 45.1 proves integral lifting: lift the source cycle totals,
lift $U,P,L$ freely, and set $Q=T-U-P-L$ and $V=-D(U+P)$ over the
integers. There is no division in $R$.

For zero syndrome a nonzero change on one path cannot be conserved.
Two distinct source rows form a forest; an exclusive endpoint equation
forces a nonzero coefficient to vanish. Thus the two changed paths lie
on the same row with opposite nonzero amplitudes. There are five rows,
six unordered pairs per row and $d-1$ amplitudes, giving $30(d-1)$.

For a single-row syndrome the one-path errors are $\varepsilon_i=\delta$
on any of its four paths. Two changes on that row satisfy
$\varepsilon_i=\alpha$, $\varepsilon_j=\delta-\alpha$ with
$\alpha\notin\{0,\delta\}$, giving $6(d-2)$ choices. Two distinct changed
rows cannot include $e$, by the exclusive endpoint equation. Otherwise
their union with $e$ has no leaf and hence is a source triangle. They
form a two-row detour around $e$. Orient the detour from the tail of $e$
to its head; each detour error is $\delta$, with a known minus sign if
its original row orientation is reversed. There are sixteen path choices
per detour. Row $ab$ has two such detours; every other row has one.
The counts are $4+6(d-2)+32=6d+24$ and $4+6(d-2)+16=6d+8$.
Distinct horizontal errors give distinct physical currents.

For other nonzero syndromes zero or one changed path is impossible,
and two changes on a common row would again give a single-row syndrome.
For two distinct rows, each has an exclusive endpoint, determining its
nonzero amplitude by a unit incidence sign. Every pair therefore gives
exactly $4\cdot4$ horizontal choices, all saturated at cost four.
These arguments hold for nonunits and modular torsion.

Finally the full physical distance is nine, not a distance of compressed
path symbols. As in Lemma 45.1, any nonzero circulation support contains
a circuit: a forest vanishes by leaf deletion over $R$. A two-horizontal-
path circuit on one layer has length at least $4+5=9$, a cross-layer
one uses two original endpoint verticals and has length at least ten,
and three horizontal paths have length at least twelve. A $U-P$
connector attains nine. If two live currents agreed on all unused
physical coordinates, their full distance would be at most the sum of
their observed costs, at most eight. There is therefore an unused
separator. Query the first one in a fixed physical ordering. At least
one live weight decreases for every residue reply; discard cost five.
The honest candidate survives with weight at least one, so $W-1$
queries suffice, exactly as in Lemma 45.4. This argument also prevents
exhausting a path or reusing an original vertical. $\square$

### 57.2. Early endpoints for every single-row observed syndrome

**Proposition 57.2 (Single-row unanimous continuation).** Every legal
unanimous forty-read transcript with $\sigma=\delta D_e\ne0$ has a
full-current continuation of at most sixteen physical queries. If
$e\ne ab$, thirteen suffice.

**Proof.** Decrease reported $U_e$ by $\delta$ to obtain a known
conserved comparison current $C$, including its forced verticals.
Subtract $C$ at each queried original coordinate. The normalized reports
are $r^0=\delta U_e$. The four cost-two currents, with all their verticals,
are

$$
Z=0,\quad A=\delta(U_e-P_e),\quad
B=\delta(U_e-L_e),\quad E=\delta(U_e-Q_e).
\tag{57.2}
$$

Query the original verticals at the tail and head of $e$, obtaining
normalized observed replies $a,b$, in this order. Their predictions and
those of the later horizontal probes are

| current | tail vertical | head vertical | $U_e$ | $L_e$ |
| --- | ---: | ---: | ---: | ---: |
| $Z$ | $0$ | $0$ | $0$ | $0$ |
| $A$ | $0$ | $0$ | $\delta$ | $0$ |
| $B$ | $\delta$ | $-\delta$ | $\delta$ | $-\delta$ |
| $E$ | $\delta$ | $-\delta$ | $\delta$ | $0$ |

These predictions do not declare either reply truthful for a cost-two
current, which still has two substitutions available.

For a saturated detour with first selected path $i$ and last selected
path $j$, the endpoint predictions are

$$
a=\delta(1-\mathbf1_{i\text{ upper}}),\qquad
b=-\delta(1-\mathbf1_{j\text{ upper}}).
\tag{57.3}
$$

This also holds on peripheral rows: reverse the known signs of reversed
detour coordinates and incidence columns together. It is an invertible
normalization of each actual reply, leaving $V=-D(U+P)$ unchanged.
Each ordinary endpoint reply selects a layer, with two paths per layer.
Thus each detour contributes exactly four saturated survivors when
$a\in\{0,\delta\}$ and $b\in\{0,-\delta\}$.

If $a\notin\{0,\delta\}$, only four cross-layer same-row splits survive
among the saturated candidates; all predict $b=-a$. The four currents
(57.2) have cost three after the first endpoint. At the second endpoint,
reply $-a$ makes them cost four and gives $W=8$ including the four
splits; reply $0$ or $-\delta$ gives $W=6$ with no split; any other
reply gives $W=4$. Finish in at most $2+7=9$ queries. If $a$ is ordinary
but $b\notin\{0,-\delta\}$, no saturated candidate survives and $W=6$.

For two ordinary replies the weights of $(Z,A,B,E)$ are

| $(a,b)$ | low-cost weights |
| --- | --- |
| $(0,0)$ | $(3,3,1,1)$ |
| $(0,-\delta)$ | $(2,2,2,2)$ |
| $(\delta,0)$ | $(2,2,2,2)$ |
| $(\delta,-\delta)$ | $(1,1,3,3)$ |

Their sum is eight. The only unspecialized same-row amplitude families
are, respectively at the equal-layer endpoint pairs,

$$
F_0(t)=t(U_e-P_e),\qquad
F_1(t)=\delta U_e-tL_e+(t-\delta)Q_e,
\qquad t\notin\{0,\delta\}.
\tag{57.4}
$$

They have zero cost allowance. Within $F_0$ only $U_e,P_e$ vary; within
$F_1$ only $L_e,Q_e$ vary, including comparison of their actual verticals.
They are absent at $d=2$ and have one member at $d=3$.

If $a=0$, read a third original $U_e$ segment and put $u=\delta$.
If $a=\delta$, read a third original $L_e$ segment and put $u=0$.
All surviving detours predict $u$. A reply different from $u$ eliminates
them. The other distinguished value, zero in the $U$ case or $-\delta$
in the $L$ case, leaves low-cost weight five and no amplitude-family
member. Any third residue leaves low-cost weight four and at most one
saturated amplitude member. In either case $W\le5$ after three queries.

A reply $u$ eliminates both possible amplitude families and leaves
low-cost weight seven. For $e\ne ab$ just four detours remain, so
$W=11$ and $3+10=13$ post-prefix queries suffice. For $e=ab$ eight
remain and $W=15$. Read a third original $P_{ac}$ segment if $a=0$,
or a third original $L_{ac}$ segment if $a=\delta$. Exactly two of
the eight detours predict $-\delta$ there; the other six and all four
low-cost currents predict zero. The weights after this fourth probe are

| reply | $W$ |
| --- | ---: |
| $0$ | $13$ |
| $-\delta$ | $5$ |
| any other residue | $3$ |

Indeed the first reply deletes two saturated candidates. The second
deletes six and subtracts one from each of the four low-cost weights,
leaving $2+(7-4)=5$. A third reply deletes all eight and leaves $7-4=3$.
The longest branch costs $4+(13-1)=16$ after forty.

Every prelude uses a fresh coordinate: after the prefix, path capacities
are $(2,3,2,3)$ per row and vertical capacities are one. In the shared-row
case the fourth probe has physical ID 24 or 29 in the replay's indexing;
the third is ID 2 or 11, and the endpoint IDs are 90,91. The finishing
rule of Lemma 57.1 respects the remaining capacities automatically.
All tests use equality or disequality, including $\delta=-\delta$,
and all costs are actual observed disagreements. $\square$

### 57.3. Zero and all remaining unanimous syndromes

**Proposition 57.3 (Every unanimous branch finishes by fifty-six).**
Every legal unanimous forty-read transcript, regardless of its observed
syndrome, has a full-current continuation using at most sixteen fresh
original coordinates.

**Proof.** Proposition 57.2 handles every nonzero single-row syndrome.
For $\sigma=0$ subtract the reporting current, including its forced
verticals. It has cost zero and weight five. Every competitor is an
opposite two-path change on one row and has cost four. Query $V_a,V_b$.
A same-layer pair has zero verticals; a cross-layer pair has nonzero
opposite verticals precisely at that row's endpoints. The vertices
$\{a,b\}$ cover all five source rows.

If both observed vertical replies are nonzero, only the $ab$ cross-layer
pairs can survive. The observed amplitude determines at most four such
candidates; the reporting current has cost two and weight three. Hence
$W\le7$. If exactly one reply is nonzero, only the two rows incident
to that endpoint but not to the other can survive, with at most eight
saturated candidates. The reporting current has weight four, so
$W\le12$. Inconsistent endpoint values reduce these bounds. Weighted
completion costs at most six or eleven more reads, respectively.

If both replies are zero, cross-layer competitors are eliminated. On
each row read one unused $U$ segment and one unused $L$ segment in a
fixed order, ten probes altogether. Each tests exactly one of the ten
same-layer amplitude families. At the first nonzero reply, its row,
layer and amplitude identify at most one saturated competitor; every
other family predicts zero and is eliminated. The reporting current
then has cost one and weight four. Thus $W\le5$ and four further
weighted reads suffice. Even a first nonzero at the tenth probe costs
at most $2+10+4=16$ after the prefix. If all ten replies are zero,
only the reporting current remains. The observed zeros were not assumed
to be noiseless replies for that candidate.

Now let $\sigma$ be neither zero nor a single-row syndrome. By Lemma
57.1 all candidates are saturated two-distinct-row changes. For each
compatible pair determine its unique amplitudes from its exclusive
endpoint equations, and let $E_\sigma$ be the union of these rows.
This set is known from $\sigma$, not from true row totals.

If $\sigma$ has four nonzero vertex components, each compatible pair
is disjoint. The only possible matchings in the source are
$\{ac,db\}$ and $\{ad,cb\}$, so $|E_\sigma|\le4$.
If its support has three vertices, the two changed rows meet without
cancellation at their common vertex. Both lie in the induced graph
on those vertices, which has at most three rows. If its support has
two vertices, their entries are opposite. Those vertices cannot be
joined by a source row, since that would give a single-row syndrome.
Thus they are $c,d$. The changed rows form a path through $a$ or $b$,
with cancellation at the intermediate vertex; the union has four rows.
One-point support is impossible because incidence columns sum to zero.
These classifications only use zero/nonzero components and unit signs,
so they include arbitrary modular torsion.

Read one unused original segment on each of the four paths of every
row in $E_\sigma$, at most sixteen coordinates. Every compatible
candidate is already saturated, so the actual honest current gives
truthful replies there. Those replies determine all possibly changed
horizontal coefficients; every other coefficient equals its report.
The verticals follow from $V=-D(U+P)$. The full current is therefore
unique by query 56. $\square$

### 57.4. Complete marked-path closure

**Proposition 57.4 (Every marked branch finishes by fifty-three).**
If at least one of the twenty initial pairs disagrees, complete the
readings of precisely those marked paths. There is a full-current
continuation with total cap at most $53$. More specifically the total
bounds for one, two, three and four marked paths are $53,51,50,52$.

**Proof.** Let $k$ be the number of marked paths. Each consumes at least
one discrepancy, so $k\le4$. Completion costs at most $3k$ further
original segments. On completed marked path $i$ let $m_i$ be its minimum
exact mismatch count over coefficients and let $M=\sum_i m_i$. If
$M>4$, no legal word reaches this transcript. Changing an unmarked
coefficient costs two on its initial pair; since $M\ge k\ge1$, at most
one unmarked path can change. Enumerate all coefficient choices with
actual cost at most four and impose conservation, then force the genuine
verticals. This is exactly the compatible list, with integral lifts.

A marked path with $m_i=1$ has a unique mode. Any other coefficient costs
at least three, an increase of at least two, because its length is at
least four. At length four only its unique minority value can cost
three; at length five a nonmodal value costs at least four. A marked
path with $m_i=2$ has at most two modes. These are statements about
observed multiplicities, not assertions that a mode is honest.

For $k=4$, $M=4$ forces four unique modes and no unmarked change;
there is at most one current. Total reads are at most $40+12=52$.
For $k=3$ no unmarked coefficient can change. At $M=3$ all unique
modes are forced since a replacement would increase cost by at least
two. At $M=4$ at most one path has minimum two, with at most two modal
choices; all survivors are saturated. One weighted query suffices,
giving at most $40+9+1=50$.

For $k=2$ first suppose $M\ge3$. All unmarked coefficients are fixed.
If $M=3$, the minima are $1,2$. The first coefficient is its unique
mode; on the other path only costs two and three are permitted.
At length four its multiplicities are $2+2$ or $2+1+1$; a cost-two
choice has total weight two and a cost-three choice weight one.
Their total is at most four. At length five the maximum multiplicity
is three, allowing at most one cost-two value and one cost-three value,
with total weight at most three. If $M=4$ the minima are $1,3$ or
$2,2$ and only modes are possible. In the former case the second path
has at most four modes; in the latter each path has at most two.
All candidates are saturated, so $W\le4$ again. Conservation can
only remove choices. Thus three additional weighted queries suffice.

If $k=2$ and $M=2$, both modes are unique. Form the reporting vector
from those modes and the unmarked reports, and compute its syndrome.
If it is zero, the modal tuple is the only candidate: no single path
change can conserve, and two nonmodal replacements cost at least six.
For nonzero syndrome, a candidate either keeps both modes and changes
one unmarked coefficient, at cost $1+1+2=4$, or changes just one
marked mode to a cost-three minority, at cost $3+1=4$. The syndrome
identifies a unique row and amplitude for the unmarked change if one
exists, giving at most four path choices. There are at most two minority
alternatives. A replacement together with an unmarked change, or two
replacements, costs at least six. Consequently at most six saturated
currents remain. Their weighted finish costs at most five reads,
and the two-mark total is at most $40+6+5=51$.

For $k=1$, conservation uniquely determines a candidate having no
unmarked change, if it exists: the marked row's incidence column has
unit signs. To allow an unmarked change, the marked coefficient must
cost at most two. Fix such a coefficient and compute the syndrome
with every unmarked coefficient reported. A nonzero single-row syndrome
is necessary; it uniquely determines the changed row and amplitude,
with at most four unmarked path choices.

If the minimum marked cost is at least two, at most two marked values
have cost two, and no lower-cost value exists. At most eight candidates
with an unmarked change survive, all saturated. The sole candidate
without such a change has weight at most three. Thus $W\le11$.
If the minimum is one, its unique mode is the only value costing at
most two. At most four candidates with an unmarked change have cost
three and weight two. A no-unmarked-change candidate at that mode
cannot coexist with them, since conservation of the reporting vector
excludes a nonzero one-path change. At any other marked value it costs
at least three and has weight at most two. Hence $W\le10$ in this
case. The one-mark total is at most $40+3+(11-1)=53$.

Apply the physical weighted rule of Lemma 57.1 in all nonunique cases.
Completed marked paths have no residual capacity and are never queried
again. The distance argument supplies an unused separator elsewhere.
No future reading of an unmarked path or vertical was assumed clean
for an unsaturated candidate. $\square$

### 57.5. Exact unrestricted cap, private seeds and the full ambient response

**Theorem 57.5 (Exact unrestricted four-substitution cap).** On the
literal native $78$-vertex, $94$-edge shared-edge theta mask of §45.1,
for every $d\ge2$ the unrestricted deterministic and pointwise almost-
sure zero-error private randomized hard caps for full residue-current
recovery with at most four static substitutions are both exactly $56$.
The integral input and complete received word on the fixed finite ambient
edge set are fixed before the private seed. Honest off-mask input is zero,
and off-mask substitutions consume the same budget. Every query reads
one unused original coordinate. At $d=p^k$ for every prime $p$ and
$k\ge1$, the exact same cap holds for the entire original ambient modular
response $A_pi(z)$ on the retained complex of Proposition 45.8.

**Proof.** The policy reads two distinct segments per path, forty in
all, and decides from the actual replies whether any pair is marked.
Proposition 57.3 handles all unanimous syndromes and Proposition 57.4
handles every marked branch. Both preserve the honest candidate for
every fixed legal word, since only actual queried mismatches are charged.
Errors outside the mask can only use some of the same four discrepancies.
This gives a deterministic cap $56$, and hence the same randomized
upper bound without any seed-dependent choice of experimental word.

The unrestricted lower bound is Theorem 45.2 and Corollary 45.7,
equation (45.19), with $m=5$, minimum vertex cover $\nu=2$, and $t=4$:

$$
\mathcal A_4^{\rm cur}\ \ge\ 2\cdot5\cdot(4+1)+2+4=56.
\tag{57.5}
$$

Its witnesses are genuine integral connectors and cross-layer rectangles
with the single physical endpoint verticals. On the zero-reply branch,
their five-hit obligations force the first simultaneous completion at
$B\ge50+2=52$. Following the delayed witness from query $B$ leaves
zero and the witness compatible through query $B+3$, so at least
$B+4\ge56$ queries are necessary. Lemma 45.1 completes each finite
converse transcript to a whole static word. For a fixed finite ambient
set and ring there are finitely many relevant residue-current/word pairs;
choose integral representatives and intersect their probability-one
correctness and uniform-cap events. A seed in this finite intersection
would turn a smaller randomized cap into a deterministic one on all
pairs, contradicting (57.5). This does not let the actual word depend
on the private seed. Thus the unrestricted lower bound matches the new
upper bound under exactly the original quantifiers.

For the response keep precisely the integer matrices and zero extension
of Proposition 45.8:

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
G=\sum_{j=0}^{k-1}(-p\Delta_1)^j,\qquad
GA_p=A_pG=I\pmod{p^k}.
\tag{57.6}
$$

The geometric identity holds also at $p=2,k=1$. From the recovered
current compute every coordinate of $A_pi(z)$. Conversely apply $G$
to the entire response and restrict to the original mask to recover
$z$. These query-free inverse output maps retain the original input
oracle, word, complex, matrices, physical transcript and seed. In
particular all off-mask response coordinates are retained; the output
is not replaced by its mask restriction, class or scalar gain. Therefore
the unrestricted full-response cap equals the full-current cap $56$.
$\square$

## 58. Provenance, exact replay and scope of the fifty-six-query result

The first Codex research author supplied the early endpoint proof and
checker for the common-row unanimous branch. Root supplied the complete
other-unanimous and marked-path divisions. Their three original texts
are preserved byte for byte in the
[author inputs](../../../replay/smith-unrestricted-57/provenance.json).
The independent publication owner read the requested fixed Theory pin,
audited both new divisions, checked the endpoint tables and physical
capacities, and wrote the combined proof and an independent executable.
The repository's `theory-volume-template` and `codex-theory-ingest`
skills governed writing and native intake. This was a serial author/audit
handoff; no additional agent was delegated. The existing Pro broker
request returned a context-length error, so it supplies no review or
approval. No model consensus is asserted.

The contribution is `repo-derived` relative to this fixed Theory source;
no literature-wide novelty claim is made. Integral lifting, physical
distance, static completion and the seed reduction belong to Lemma 45.1;
weighted completion to Lemma 45.4; the unrestricted lower bound to
Theorem 45.2 and (45.19); and the entire ambient output equivalence to
Proposition 45.8. Sections 54 and 55 retain their exact prescribed-prefix
caps, and §56 retains its fixed pair/CSS scope. The new result is the
unrestricted upper cap matching the inherited lower bound. Full-current
scope is every $\mathbb Z/d$; full-response scope is the specified
$\mathbb Z/p^k$ operator on its original retained complex. No other
modular response operator is inferred.

Run the portable independent replay from the repository root:

```sh
python3 -I -B replay/smith-unrestricted-57/independent_replay.py
```

It imports no author code. It constructs the actual graph with all
$94$ coordinates and independently computes girth nine. Direct sparse
error enumeration checks every possible unanimous fibre over $d=2,\ldots,8$,
its exact cardinality and its at-most-four-row union. It replays every
legal terminal endpoint-prelude trace for the $75$ row/increment cases
over $d=2,\ldots,6$, and all candidates of every one of the $93$ legal
unanimous fibres at $d=2,3,4$. It includes all $5{,}976$ normalized binary
static words in the common-row forty-read fibre. Zero-syndrome tests
include all ten positions of the first nonzero same-layer probe.
Marked tests use both physical lengths and all rows at $d=2,3,4,5,6$,
including one through four marks and all feasible minimum-cost divisions.
A separate exhaustive coefficient recursion compares marked lists using
only actual per-path mismatch counts and conservation. True pair distances
are checked with all path lengths and original verticals charged.

The [saved result](../../../replay/smith-unrestricted-57/independent-result.json)
records $18{,}924$ static-word replays, complete branch coverage, no wrong
current and no repeated original coordinate, with maximum $56$ queries.
The [static witnesses](../../../replay/smith-unrestricted-57/replay-witnesses.json)
save the honest current, full mask word, actual replies and query IDs for
every branch division. The author's earlier endpoint executable was
also rerun and its output compared byte for byte with the supplied result;
its old minimax solver was not invoked. These finite checks corroborate
the arbitrary-modulus ordinary proofs. They are not exhaustive nonbinary
ambient-word tests and do not establish universal claims by sampling.
The physical full-response transfer uses the proved original inverse;
no new ambient matrix construction or numerical replacement is claimed.

This append closes the unrestricted four-substitution current/response
question on this exact native fixture. It changes no scalar optimum,
and proves no attached-forest extension, arbitrary erasure theorem or
adaptive quantum recovery claim. Ordinary Theory publication and exact
finite replay are distinct from Lean/kernel verification and frozen
coverage; none of the latter is claimed here.

## 追加锚（本行以下为增补区）

## 59. Exact four-substitution current recovery with attached forests

The native equality of §57 extends to every rooted-forest attachment
already defined in [the preceding volume, §§11–15](SHARED_EDGE_THETA_SMITH_READOUTS.md#11-exact-scalar-cap-for-the-five-edge-theta-with-attached-trees).
The new upper bound matches the vertex-cover converse of Theorem 45.2.
Its difference from the established supported scalar-label cap is
unbounded even at bounded source degree. All earlier sections retain
their original targets and scopes.

### 59.1. The unchanged physical mask and its compatible lists

Let $J$ be the source with rows $ab,ac,cb,ad,db$, directed along the
three $a$–$b$ branches, with arbitrary finite rooted trees attached.
Each tree meets the core only at its root; there are no further
identifications creating source cycles. Put $m=|E(J)|\ge5$,
$n=|V(J)|=m-1$, and $\nu=\nu(J)$, its minimum vertex-cover size.
Every row retains four private paths $(U,P,L,Q)$ of lengths
$(4,5,4,5)$, in the upper, upper, lower and lower layers. Each source
vertex has one actual lower-to-upper vertical. Thus the mask has
$19m-1$ edges, $16m-2$ vertices and cycle rank $3m+2$.

Work over $R=\mathbb Z/d$, $d\ge2$, with head-positive incidence $D$.
Normalize segment orientations by their known unit signs. Conservation
is precisely

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad V=-DS.
\tag{59.1}
$$

An input is an integral mask circulation reduced modulo $d$, extended
by zero on the fixed finite ambient edge set. The whole received word
has at most four coordinate substitutions, including any off-mask ones.
Input and whole word are fixed before the private seed. Each query reads
one unused original physical coordinate. Computation on finite candidate
sets is unrestricted. The gain $H$ and the integral/CSS inclusion retain
the original orientation signs of the preceding volume; no scalar label,
true total or compressed coordinate is supplied to the policy.

**Lemma 59.1 (Legality and physical continuation on the forest mask).**
Every solution of (59.1) lifts integrally. The physical current code has
distance nine. At a partial transcript, compatible currents of actual
costs $c_i\le4$ and total weight $W=\sum_i(5-c_i)$ admit full-current
completion using at most $W-1$ fresh original-coordinate queries.

**Proof.** Leaf deletion forces tree totals to vanish; the core totals
are $(-x-y,x,x,y,y)$. Lift $x,y,U,P,L$ integrally, then set
$Q=T-U-P-L$ and $V=-D(U+P)$ over the integers. This gives exactly
the residue candidates, with no division in $R$.

A nonzero circulation cannot have forest support, by leaf deletion over
$R$. A physical circuit cannot consist only of verticals, which form a
matching, or of one horizontal path. Two horizontal paths in one layer
have total length at least nine; across layers they require both actual
endpoint verticals and length at least ten. Three horizontal paths cost
at least twelve. A unit $U-P$ connector attains nine. If two compatible
currents agreed on every unused coordinate, their full distance would
be at most $c_i+c_j\le8$, a contradiction. Query an unused separator,
the first in a fixed physical ordering. Every reply lowers at least one
positive weight; discard a current at cost five. The honest candidate
always survives. Thus $W-1$ reads suffice. This is Lemma 45.4 on the
actual enlarged mask, including its single shared verticals. $\square$

Begin by reading two distinct segments of every horizontal path, $8m$
queries. A path is marked when its two replies disagree. If no path is
marked, write $r$ for the observed coefficients, $F$ for their row sums
and $\sigma=DF$. The complete compatible list is

$$
h=r-\varepsilon,\qquad
\sum_q D_{\operatorname{row}(q)}\varepsilon_q=\sigma,
\qquad |\operatorname{supp}\varepsilon|\le2,
\qquad V=-D(U+P).
\tag{59.2}
$$

Each changed path coefficient costs its two observed disagreements,
so its prefix cost is exactly $2|\operatorname{supp}\varepsilon|$.

### 59.2. The conserved unanimous fibre: a cover and its neighbors

**Proposition 59.2 (Conserved-unanimous continuation).** If $\sigma=0$,
the prefix has a full-current continuation of at most $2m+\nu+4$ fresh
physical queries.

**Proof.** Subtract the known conserved reporting current, including
its genuine verticals. The list becomes zero, of cost zero, and the
two-path circulations $\alpha(i-j)$ on individual source rows, with
$\alpha\ne0$, all of cost four. Two distinct source rows have an
exclusive endpoint, so their nonzero incidence columns cannot cancel.
There are consequently no other candidates. There are two same-layer
families per row and four cross-layer families. Each nonzero candidate
is saturated: all its later replies must be honest.

Fix a minimum vertex cover $K$ and an ordering of it. Query its actual
verticals until the first nonzero normalized reply, or exhaustion.
If all are zero, each cross-layer competitor is excluded by at least
one of its nonzero endpoint verticals. Read one fresh $U$ and one fresh
$L$ segment per row, in a fixed order, stopping at the first nonzero.
These $2m$ tests address the remaining same-layer families individually.
At a first nonzero, the row, layer and amplitude fix at most one
saturated competitor; all other families predict zero there. Zero has
cost one and weight four. Total weight is at most five, and four more
weighted queries finish. Even the last possible first nonzero costs
at most $\nu+2m+4$ after the prefix. If all tests are zero, only zero
remains. No observed zero was presumed honest for that candidate.

Otherwise let the first nonzero cover reply be $\eta$ at $v$. Only
zero and saturated cross-layer competitors on rows incident to $v$
survive. A unit incidence sign fixes each competitor's amplitude.
Query unread actual neighbor verticals of $v$, stopping at the first
nonzero; previously read neighbors already reported zero. If all
neighbors report zero, all competitors are excluded. If another
nonzero occurs at $w$, a saturated survivor must lie on the single
row $vw$ and predict $-\eta$ at $w$. At most four saturated path-pair
choices survive. Zero has cost two and weight three, so $W\le7$ and
six weighted reads finish. An inconsistent value only removes choices.
Neither cover nor neighbor replies were assumed clean for zero.

This exit costs at most $\nu+\deg(v)+6$. Since $J$ is simple and
$n=m-1$,

$$
\nu+\deg(v)+6\le\nu+m+4\le\nu+2m+4.
\tag{59.3}
$$

The amplitudes may be nonunits or have order two; the argument uses
only unit signs and nonzero support. $\square$

### 59.3. Every nonconserved unanimous syndrome

**Proposition 59.3 (Other unanimous continuations).** Every legal
unanimous prefix with $\sigma\ne0$ finishes in at most sixteen fresh
physical queries. For $\sigma=\delta D_e\ne0$, thirteen suffice on
a peripheral core row and nine on a forest row.

**Proof.** First suppose $\sigma=\delta D_e\ne0$. Decrease reported
$U_e$ by $\delta$ to obtain a known conserved comparison current $C$,
and subtract $C$ at the actual queried coordinate. Reports now equal
$\delta U_e$. The list consists of the four cost-two currents

$$
Z=0,\quad A=\delta(U_e-P_e),\quad
B=\delta(U_e-L_e),\quad E=\delta(U_e-Q_e),
\tag{59.4}
$$

cost-four same-row splits, and cost-four two-row triangular detours
around $e$, each with its forced actual verticals. Two distinct changed
rows cannot include $e$, by an exclusive endpoint equation. Otherwise
their union with $e$ has no leaf, so those three rows form a triangle.
A forest adds no triangle: $ab$ has two detours, another core row one,
and a forest row none. Thus the normalized list is the §57.2 list or
a sublist, irrespective of nonzero forest coefficients in $C$.

Read the actual tail and head verticals of $e$, giving $a,b$. The
predictions of $(Z,A,B,E)$ there are $(0,0),(0,0),
$(\delta,-\delta),(\delta,-\delta)$. If $a\notin\{0,\delta\}$,
only four saturated cross-layer same-row splits can survive, requiring
$b=-a$. The four low-cost currents each cost three after the first
endpoint. After both reads $W\le8$, so total excess is at most nine.
If $a$ is ordinary but $b\notin\{0,-\delta\}$, no saturated current
survives and $W=6$.

For ordinary replies the low-cost weights are

| endpoint replies | weights of $(Z,A,B,E)$ |
| --- | --- |
| $(0,0)$ | $(3,3,1,1)$ |
| $(0,-\delta)$ | $(2,2,2,2)$ |
| $(\delta,0)$ | $(2,2,2,2)$ |
| $(\delta,-\delta)$ | $(1,1,3,3)$ |

Their sum is eight. The only unspecialized same-row families, at the
equal-layer pairs respectively, are $t(U_e-P_e)$ and
$\delta U_e-tL_e+(t-\delta)Q_e$, with $t\notin\{0,\delta\}$.
Each has zero future error allowance. Each detour leaves four
saturated survivors, selecting either of two paths in the endpoint
layers. Reversed detour rows use their known unit signs together with
their incidence columns.

If $a=0$, read a third $U_e$ segment with distinguished reply
$u=\delta$; if $a=\delta$, read a third $L_e$ with $u=0$.
Every surviving detour predicts $u$. A reply different from $u$
eliminates every detour and leaves $W\le5$, including at most one
same-row amplitude. Reply $u$ removes the amplitude families and
leaves low-cost weight seven. With no detour, total excess is at most
$3+6=9$; with one, at most $3+10=13$.

For the two-detour row $ab$, read a third $P_{ac}$ segment when
$a=0$, or a third $L_{ac}$ when $a=\delta$. Exactly two of the eight
detour survivors predict $-\delta$ there; six and all four low-cost
currents predict zero. Replies $0,-\delta$,other leave weights
$13,5,3$, respectively. Four prelude queries plus twelve weighted
queries give sixteen. These are the actual-coordinate tables of
§57.2. All named third segments exist; subsequent separators are
unused original coordinates by Lemma 59.1.

Now suppose $\sigma$ is neither zero nor a nonzero column multiple.
Every candidate in (59.2) has two changed paths on distinct rows,
cost four, and no future errors. For each compatible row pair its
exclusive endpoint equations determine the two nonzero amplitudes
by unit signs. Let $E_\sigma$ be the union of all compatible pairs.

If the syndrome has four nonzero vertex entries, the rows form a
matching of those vertices. Three distinct matchings would require
$K_4$, impossible in a source of cycle rank two; at most two matchings
use at most four rows. With three nonzero vertices, the rows meet
without cancellation and lie in the induced three-vertex graph,
using at most three rows. With two nonzero vertices, their values
are opposite and the rows cancel at their common intermediate
vertex. The endpoints are nonadjacent, or the syndrome would be
a column multiple. They have at most two common neighbors in the
double triangle; a rooted forest creates no additional two-edge
route. Thus at most four rows occur. One-point support is impossible
because incidence columns sum to zero. Disjoint rows always have
four nonzero endpoints, also over composite rings.

Read one unused segment of every path on each row of $E_\sigma$,
at most sixteen queries. The actual saturated current replies
truthfully. This fixes all possibly changed horizontal coefficients;
all others equal their reports and verticals follow (59.1). $\square$

### 59.4. Every marked-path division on the enlarged mask

**Proposition 59.4 (Marked completion).** If $k\ge1$ initial pairs
are marked, full-current continuation after the $8m$ reads has caps
$13,11,10,12$ for $k=1,2,3,4$, respectively.

**Proof.** Complete only the marked paths, using at most $3k$ further
segments. Let $m_i$ be their minimum full-path mismatch counts and
$M=\sum_i m_i$. Each mark costs at least one, so $k\le4$; $M>4$
is illegal. A changed unmarked coefficient costs two. Since $M\ge1$,
at most one unmarked path can change. Enumerating all actual costs
at most four and imposing (59.1) gives exactly the compatible currents.

A length-four or length-five path of minimum one has a unique mode;
every alternative costs at least three. Only a length-four minority
can cost three in that case. A path of minimum two has at most two
modal values. These are observed multiplicity facts, not assertions
that any mode is honest.

For $k=4$, $M=4$ forces four unique modes and no unmarked change:
one current, at most twelve completion reads. For $k=3$ no unmarked
change fits. At $M=3$ all unique modes are forced, since a replacement
adds at least two. At $M=4$ at most one path has minimum two and
at most two modal choices, all saturated. One weighted read finishes:
at most $9+1=10$ additional queries.

For $k=2,M\ge3$, no unmarked change fits. At $M=3$ the minima are
$1,2$ and the first mode is forced. On the other path only costs two
and three are allowed. At length four its multiplicities are $2+2$
or $2+1+1$, with total weight at most four; at length five the
multiplicities have maximum three and total weight at most three.
At $M=4$ the minima are $1,3$ or $2,2$ and only modes fit, at most
four saturated choices. Conservation only removes choices. Three
weighted reads suffice after at most six completion reads.

For $k=2,M=2$, form the report from the two unique modes and all
unmarked reports. If it conserves, it is the only candidate: a single
path change cannot conserve, and two nonmodal replacements cost at
least six. Otherwise a candidate changes either one unmarked path
at cost $1+1+2=4$, or one marked mode to a cost-three minority at
cost $3+1=4$. Simplicity makes a nonzero column syndrome identify
a unique unmarked row and amplitude, giving at most four path
choices. There are at most two minority alternatives. Hence at most
six saturated currents remain, giving excess at most $6+5=11$.

For $k=1$ there is at most one no-unmarked-change current: conservation
fixes the marked coefficient by a unit incidence entry. An unmarked
change requires marked cost at most two. For each such marked value,
its syndrome identifies a unique changed unmarked row and amplitude,
if any, and at most four path choices. If the marked minimum is at
least two, at most two values cost two, giving at most eight saturated
currents plus the unique no-change current of weight at most three.
Thus $W\le11$. If the minimum is one, only the unique mode costs
at most two. It gives at most four cost-three currents of weight two.
A no-change current at that mode excludes all of them; at another
marked value it costs at least three and has weight at most two.
Thus $W\le10$ in the mixed case, or $W\le4$ alone. The excess
is at most $3+(11-1)=13$.

These are precisely the §57.4 mechanisms with source simplicity
checked on $J$; no bound on the number of source rows is used.
Completed paths have zero remaining capacity. Lemma 59.1 supplies
unused separators elsewhere and charges every later mismatch. $\square$

### 59.5. The unrestricted exact cap and its static-word converse

**Theorem 59.5 (Exact forest-attached full-current cap).** For every
$J$ above and every $d\ge2$, the unrestricted adaptive full-current
hard cap under four static substitutions is exactly

$$
\mathcal A_4^{\rm cur}(J,4,d)=10m+\nu(J)+4.
\tag{59.5}
$$

The deterministic minimum equals the pointwise almost-sure zero-error
private randomized minimum with a uniform almost-sure hard cap.

**Proof.** After the $8m$ physical prefix, Proposition 59.2 gives
excess $2m+\nu+4$. Proposition 59.3 fits because $2m+\nu+4\ge16$;
Proposition 59.4 fits because $8m+13\le10m+\nu+4$. Every legal
word has one of these observed branches, and the honest current is
retained by actual mismatch counts. This proves the deterministic upper.

For the lower bound, retain the attribution to Theorem 45.2. On every
row use the two layer connectors and all four cross-layer rectangles,
closed with the two actual endpoint verticals. All are integral
full-current witnesses, including the scalar-gain-zero rectangles.
On a zero transcript each requires five support hits. Let $B$ be
the first query completing every obligation and $W_B$ the source
vertices whose verticals have been read. The disjoint layer connectors
require $10m$ horizontal hits. A row uncovered by $W_B$ needs an
extra horizontal hit: with only ten, each layer connector has five,
and its cheaper upper and cheaper lower paths have at most two
hits each. Their rectangle would have at most four, a contradiction.
Consequently

$$
B\ge10m+|W_B|+\#\{\text{uncovered rows}\}\ge10m+\nu(J).
\tag{59.6}
$$

Add an endpoint of every uncovered row to obtain the last inequality.
Choose a witness acquiring its fifth hit at $B$, answer zero before
$B$ and follow that witness afterward. Its cost is four; zero still
fits through $B+3$. Their currents differ, so at least $B+4$ queries
are needed. All actual vertical and ambient queries were counted.

For each compatible input, complete a finite converse transcript by
using that input's honest values off the queried set. This is a whole
static word reproducing the deterministic branch, not an experimental
word selected online after a seed. The finite ambient set and finite
ring give finitely many residue input/word pairs. Choose integral
representatives and intersect their probability-one correctness and
uniform-cap events. Any seed in this intersection gives a deterministic
policy on every pair, so the same converse excludes a smaller randomized
cap. This is the fixed-word reduction of Lemma 45.1. $\square$

### 59.6. Actual CSS labels and the full ambient modular response

**Corollary 59.6 (Exact same-complex current/label comparison).** Fix
any prime $p$ and $k\ge1$. Keep the actual simplicial realization $X_t$
of the preceding volume, §§12 and 15, with all original mask edges,
off-mask survivor and word-disc relations, so that

$$
H_1(X_t;\mathbb Z)=\mathbb Z/p^k[u],\qquad
i_*[z]=p^{k-1}H(z)[u].
\tag{59.7}
$$

With physical replies modulo $p^k$, the entire ambient modular Hodge
response $A_pi(z)$ has exact cap $10m+\nu+4$. On this same $X_t$
with $p^a$-level edge qudits, the actual supported logical-$Z$ label
and its zero test each have exact classical acquisition cap $10m+5$
if $a\ge k$, and zero if $a<k$. In the nonconstant case the gap is
exactly $\nu(J)-1$.

**Proof.** Use the unchanged integer simplicial boundary matrices:

$$
\begin{aligned}
B_1B_2&=0,&\Delta_1&=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\\
A_p&=I+p\Delta_1,&G_p&=\sum_{j=0}^{k-1}(-p\Delta_1)^j.
\end{aligned}
\tag{59.8}
$$

The finite geometric identity gives $G_pA_p=A_pG_p=I$ modulo $p^k$,
including $p=2,k=1$. For a cycle,
$A_pi(z)-i(z)=B_2(pB_2^{\mathsf T}i(z))$. Thus these are precisely
the class-preserving modular response maps of §45.8 and the preceding
volume's §39, now applied to the existing enlarged complex. Knowing
$z$ computes the entire response; knowing the entire response, apply
$G_p$ and restrict to the mask to recover $z$. Both output maps cost
no queries and preserve the input-coordinate oracle, word, transcript
and seed. All off-mask response coordinates are retained. Theorem 59.5
therefore gives equality of caps, not merely one upper transfer.

On the same integer complex, universal coefficients with free $H_0$
give homology $\mathbb Z/p^{\min(k,a)}[u]$ and supported label
$p^{k-1}H[u]$. It has order $p$ if $a\ge k$ and is zero otherwise.
The existing graph-cycle lifts and off-mask survivor argument in the
preceding volume's Theorem 15.1 leave the supported logical-$X$ quotient
trivial, including over the composite qudit ring. Its Theorems 14.1
and 15.1 give exact acquisition cap $10m+5$ for the nonconstant label
and its zero test: its order divides the physical reply modulus, and
the original unit-gain lower witnesses remain nontrivial. Those are
the actual inclusion labels, with the original sign conventions.
Subtracting the two caps gives $\nu-1$. $\square$

**Corollary 59.7 (Unbounded separation at source degree three).**
Attach $c-v_1-\cdots-v_{2q}$, $q\ge0$, to the core. On its unchanged
complex the two nonconstant-target caps of Corollary 59.6 are

$$
56+21q\quad\text{and}\quad55+20q,
\tag{59.9}
$$

with exact gap $q+1$ and maximum source degree three.

**Proof.** Here $m=5+2q$. The matching consisting of $ac,db$ and
$v_{2j-1}v_{2j}$, $1\le j\le q$, has size $q+2$. The set
$\{a,b\}\cup\{v_1,v_3,\ldots,v_{2q-1}\}$ covers all rows and
has that size. Thus $\nu=q+2$ without any bipartiteness assumption.
Substitute in Corollary 59.6. The first new example, $q=1$, gives
$77$ versus $75$ on the original $132$-edge mask. $\square$

## 60. Sources, independent exact replay and scope of the forest result

This is a `repo-derived` extension of the immutable Theory revision
`013b719c03379627d4afb6152c666f40ed6ed67f`. The preceding volume's
§§11–15 supply the forest masks, actual simplicial/CSS construction,
cyclic coefficient extension and scalar comparison. Here §§45.1–45.4
supply lifting, physical distance, weighted continuation and the
vertex-cover converse; §§57–58 supply the native local closure.
The new cover-and-neighbor upper bound proves the forest equality.
No prescribed-prefix or fixed-pair optimum is promoted to an
unrestricted full-current lower bound.

The direction-5 Codex research author supplied the complete ordinary
proof and fixture. A separate serial audit checked that exact proof
against both pinned volumes, reproduced its results and witnesses,
and added a small independent check. The publication owner prepared
this append and native scoped intake using the repository's
`theory-volume-template` and `codex-theory-ingest` skills. The
[preserved author and audit bytes](../../../replay/smith-forest-current-59/provenance.json)
identify their exact hashes and original inputs. The proof SHA-256 is
`6a6d71091a9a2d85d0f984f73729ebfaaba25a7e3562e969a400e1a31141a983`.
No Pro approval, additional review seat or model consensus is asserted.

Run from any directory, using the repository-relative path as appropriate:

```sh
python3 -I -B replay/smith-forest-current-59/replay.py
```

The standard-library runner checks preserved artifact hashes and executes
the exact author and independent arithmetic. It relocates only the
author's hardcoded output guard and replaces final artifact writes by
comparisons, so the replay writes no files. All mathematical algorithms,
seeds and finite parameters are unchanged. Results match the saved author
JSON after removing elapsed time; the static witnesses match byte for
byte. The author's fixture checks $476{,}042$ sparse patterns,
$22{,}858$ unanimous fibres, $11{,}196$ conserved and $105{,}864$
column-prelude leaves, $86{,}460$ fixed whole words and $911$ marked
list comparisons by a separate exact coefficient recursion, on seven
masks over $d=2,3,4,6,8,9$. All marked-count and unanimous divisions
occur. Maximum observed count $98$ equals the four-edge-tail cap.

The separate check imports no author code. It covers all multiplicity
partitions of path lengths four and five and $116$ relevant marked
combinations. A separate literal graph constructor checks a degree-eight
star and a reversed three-edge tail, nonzero conserved translations,
every minimum cover and every ordering over $d=4,6,9$: $366$ cases and
$135{,}510$ legal prelude leaves, including $2{,}904$ nonunit-first-
vertical and $968$ order-two branches. It checks conservation, original
query capacities, residual weights and unused separators. These finite
checks corroborate the quantified ordinary proof; they are not an
exhaustive ambient-word enumeration or a numerical ambient Smith/Hodge
matrix construction.

Formalization follow-up belongs to the existing
[shared-edge request #1067](https://github.com/the-omega-institute/trureturing-requests/issues/1067),
whose native full-current supplement this extends; the inherited forest
scalar/CSS work remains associated with
[#1298](https://github.com/the-omega-institute/trureturing-requests/issues/1298).
Their earlier bodies, pins and unresolved targets retain their scopes.
The separate native baseline-label obstruction is outside this append.

The result concerns four substitutions and this precise forest-attached
source class. It asserts no new source-cycle extension, efficient bit
complexity, real scalar heat acquisition, adaptive quantum recovery,
Lean/kernel verification, frozen coverage or official mathematical
acceptance. Keeping the original flat connection, frames and conductances
fixed keeps its connection-heat returns independent of these current
inputs, as in the preceding volume's §§39 and 43.5. The full modular
vector in (59.8) retains its distinct access and output model.

## 追加锚（本行以下为增补区）

## 61. Exact four-query supported-label acquisition on the nonconserved eleven-query fibre

**本批导航。** This repo-derived append is prepared against Theory pin `8b9e42838d2f5511ccfb5bfa266de8257502de63`, whose two volume blobs are preserved byte-for-byte. It adds the exact supported CSS label cost on the literal §55 fibre and compares it with the already published eleven-query full-current result; it does not change §§55–60.

**Theorem 61.1 (Four versus eleven at every prime power).** Let $p$ be prime, $k\ge2$, $d=p^k$, and $0\ne\delta\in pR$ for $R=\mathbb Z/d$. Retain the native graph with oriented source rows $(ab,ac,cb,ad,db)$. For $e:v\to w$, its internally private paths $U_e,P_e:v^+\to w^+$ and $L_e,Q_e:v^-\to w^-$ have lengths $(4,5,4,5)$; each source vertex has just its original vertical $v^-\to v^+$. Every segment is a distinct physical coordinate: this is the full $78$-vertex, $94$-edge mask. Retain the same simplicial complex $X$, integer boundaries $B_1,B_2$, flat connection and conductances. An integral mask circulation, extended by zero to the fixed finite ambient edge set, is received with at most four actual substitutions; the input and the complete received word are fixed before any private seed, and every query reads a fresh original coordinate modulo $d$, normalized by its known orientation sign. Here $D$ is the head-positive source incidence.

Condition on the literal §55 unanimous prefix: all twenty first horizontal-path segments, followed on each row by the remaining occurrences `ULQUPQ` of `UPLQULQUPQ`, omitting the third $U_{ab}$ and third $Q_{ab}$ reads. Each path read uses its next distinct original segment. Thus the multiplicities are $(2,2,2,2)$ on $ab$ and $(3,2,2,3)$ on each other row, no vertical is read, and the reported row totals satisfy $DF=\delta D_{ab}$. No true totals, candidate identity, or actual label is supplied. For every such prefix, acquisition of the actual supported logical-$Z$ label at edge-qudit precision $a\ge k$, and its absolute zero test, has exact additional adaptive deterministic cap $4$. The same pointwise almost-sure zero-error cap holds for private randomization with one uniform almost-sure hard cap. At every precision $1\le a<k$ the supported label is identically zero and both tasks have cap $0$. These label minima hold also when the received word must have exactly four substitutions. For $k=1$ there is no nonzero p-divisible syndrome, so the syndrome hypothesis is empty.

On this identical fibre, the full residue current and the entire ambient modular response have the attributed exact additional cap $11$ from §55, also for exactly four substitutions. Thus for $a\ge k$ the fixed-prefix totals are respectively $48+4=52$ and $48+11=59$, with gap $7$. The eleven-query assertion is antecedent attribution. These are conditional optima from the common prefix, not unrestricted optima or a guarantee that every optimal label tree upgrades in exactly seven reads.

### 61.1. The complete fibre and the actual precision law

Use the unchanged equations

$$
T=U+P+L+Q,\qquad DT=0,\qquad V=-D(U+P),\qquad H=\sum_e(U_e+Q_e).
\tag{61.1}
$$

Subtracting $\delta$ from the reported $U_{ab}$ gives a known conserved comparison circulation $b$ with forced verticals. Every residue solution lifts to an integral one: write $T=(-x-y,x,x,y,y)$, lift $x,y,U,P,L$, then set $Q=T-U-P-L$ and $V=-D(U+P)$ over $\mathbb Z$. Subtract $b$ at each original coordinate, obtaining normalized report $r^0=\delta U_{ab}$. Write $\varepsilon=r^0-h$ for its path discrepancies from a candidate $h$.

A nonzero path discrepancy costs all its two or three sampled physical segments, so at most two paths change and their incidences sum to $\delta D_{ab}$. A single changed row must be $ab$. Two distinct changed rows cannot include $ab$; adjoining $ab$, a source leaf would force a nonzero coefficient to vanish with a unit incidence sign, so the rows must complete one of the two triangles. Their coefficients must both equal $\delta$, and the budget allows only $P,L$. Two changes on one row lie on $ab$ and sum to $\delta$. This is the division-free §55 exhaustion, giving exactly:

- Four cost-two currents $0,\delta(U-P),\delta(U-L),\delta(U-Q)$ on $ab$.
- For each unordered pair $i,j$ of $ab$ paths, $h=r^0-\alpha i-(\delta-\alpha)j$, $\alpha\notin\{0,\delta\}$: $6(d-2)$ cost-four currents.
- $h=r^0-\delta i-\delta j$ on row pairs $(ac,cb)$ or $(ad,db)$ with both paths in $\{P,L\}$: eight cost-four currents.

Every current has its actual forced verticals. Distinct error vectors give distinct currents: this is the whole $6d$ fibre, including nonunit and order-two syndromes. The split $\alpha$ need not be divisible by $p$.

Reduce normalized replies modulo $p$. The four cost-two candidates reduce to zero and retain at most two future substitutions. Every cost-four candidate has an honest suffix; its reduction is either zero or one honest same-row connector $\beta(i-j)$ on $ab$, with $\beta\ne0$ in $\mathbb F_p$. Hence every reduced continuation belongs to: zero with at most two nonzero replies, or an honest two-path connector. The relative gain is $g=H(h)\bmod p$. Restoring $b$, the actual supported label on the retained complex is

$$
\ell_a(z)=p^{k-1}H(z)[u]\in\mathbb Z/p^{\min(k,a)}[u],
\qquad \ell_a(b+h)=\ell_a(b)+p^{k-1}g[u].
\tag{61.2}
$$

The retained scalar mixed-relator realization of the preceding volume's Theorem 5, Theorem 15.1 and Proposition 30.2 uses its original digit-stage relations, graph cylinder and private triangle word discs. Its integer inclusion gives $H_1(X;\mathbb Z)=\mathbb Z/p^k[u]$ and $i_*[z]=p^{k-1}H(z)[u]$. Thus (61.2) is the actual same-complex supported label: it is zero for $a<k$, and its supported image has order $p$ for $a\ge k$. The relative increment is nonzero precisely when $g\ne0$. The supported logical-$X$ quotient remains trivial by the retained off-mask survivor argument. No change of faces, checks, frames, connection or conductances is made.

### 61.2. Four-query policy

Subtract $b$ and reduce each reply modulo $p$. Segment numbers start at one. Query fresh $U_{ab}[3]$, calling its reply $x$. If $x=0$, query $Q_{ab}[3]$, calling it $y$; return $0$ if $y=0$, otherwise query $Q_{ab}[4]$ and return $0$ on a mismatch, then query $Q_{ab}[5]$ and return $y$ on a match and $0$ otherwise. If $x\ne0$, query $P_{ab}[3]$, calling it $s$; if $s=-x$, query $U_{ab}[4]$ and return $x$ on a match and $0$ otherwise; if $s\notin\{0,-x\}$ return $0$; if $s=0$, query $L_{ab}[3]$, calling it $t$, return $0$ when $t\ne-x$, and otherwise query $L_{ab}[4]$ and return $x$ when its reply is $-x$ and $0$ otherwise. The eight possible coordinates $U[3],U[4],P[3],L[3],L[4],Q[3],Q[4],Q[5]$ on $ab$ were all unread. Every branch uses at most four original edges.

For a truthful connector, $x=0,y\ne0$ gives $QP$ or $QL$ with gain $y$, while $x=y=0$ gives $PL$ with gain zero. If $x\ne0$, $P=-x$ gives $UP$ with gain $x$, while $P=0$ leaves $UL$ or $UQ$, separated by $L=-x$ or $L=0$ with gains $x$ or $0$. For a reduced-zero current, a nonzero return would require three nonzero replies (one of $Q,Q,Q$, $U,P,U$, or $U,L,L$), impossible with at most two substitutions. This proves the upper bound in every characteristic, including $p=2$, without division. Return the absolute class (61.2), then test it for zero if required.

### 61.3. Static lower bound and private seeds

Fix a deterministic policy claiming three queries and choose a unit $\beta\in R$ modulo $p$. The two possible pairs of normalized integral currents are

$$
(h_0,h_1)=(0,\,\beta(U-P)),\qquad
(h_0,h_1)=(\delta(U-L),\,\delta U-\beta L+(\beta-\delta)Q),
\tag{61.3}
$$

all on $ab$ with their forced verticals. Each $h_0$ has prefix cost $2$ and relative label zero; each $h_1$ has prefix cost $4$ and relative label $\beta\bmod p$. The differences have the disjoint original supports $U\cup P$ and $L\cup Q$, respectively, since $\beta$ and $\delta-\beta$ are units; both vertical differences vanish. Stopping before a query already confuses a pair. Every first fresh query, including a vertical or off-mask coordinate, misses at least one support. Select that pair. Fix the entire word $w_1$ by imposing the prefix on $h_1$ and taking honest values everywhere else: it has exactly four errors. Simulate the policy on $w_1$ through its stopping time, at most three new reads. Fix $w_0$ by imposing the same prefix and entire queried transcript on $h_0$, honest elsewhere. The first read agrees honestly, so $w_0$ has at most $2+2=4$ errors. Induction on adaptive decisions gives the same transcript. For exactly four errors, pad $w_0$ with nonzero substitutions on unqueried mask coordinates; at least $94-48-3=43$ remain. Translate both inputs and complete words by $b$. The integral lifts and distinct labels remain valid. This constructs static words for a fixed deterministic policy.

For a randomized policy, choose one integral representative of each residue current. The finite ambient set gives finitely many legal residue input/word pairs with this prefix, under either error-count convention. Intersect their probability-one correctness and uniform three-query-cap events. A seed in this intersection gives one deterministic policy correct on all pairs, contradicted by (61.3). This does not choose an experimental word after seeing its private seed. Write $\ell_a(b)=p^{k-1}h_b[u]$. For the absolute zero-test lower bound, take $\beta\bmod p=1$ if $h_b=0$, and $-h_b$ otherwise: exactly one of the two absolute labels is zero. This proves both minima for every translated prefix.

### 61.4. Same-complex Bockstein and full modular response

Since $[u]$ has exact order $p^k$, an integral chain $F$ of original triangles satisfies $B_2F=p^ku$. For $0\to\mathbb Z\xrightarrow{p}\mathbb Z\to\mathbb F_p\to0$, the connecting map satisfies $\beta_p([F\bmod p])=p^{k-1}[u]$. Thus $i_*[z]=\beta_p((H(z)\bmod p)[F\bmod p])$ is the actual Bockstein image on this $X$. Coefficient reduction gives precisely (61.2). No extra filling or observation is introduced.

The eleven-query current cap and lower certificate are Theorem 55.1 and §§55.2–55.5. Put $\Delta_1=B_1^TB_1+B_2B_2^T$, $A=I+p\Delta_1$, $G=\sum_{j=0}^{k-1}(-p\Delta_1)^j$. Then $GA=AG=I$ modulo $p^k$; for an input cycle $x=i(z)$, $Ax-x=B_2(pB_2^Tx)$. Thus full current and the entire ambient modular vector $Ai(z)$, including off-mask outputs, are inverse output postprocessings under the same original input-coordinate oracle, as in §45.8. The exact eleven cap transfers. Its static lower words can be padded to exactly four errors outside the at most ten continuation reads, leaving at least $36$ unused mask coordinates. This preserves its lower bound under the exact-four convention.

## 62. Sources, exact replay and scope of the four-query label result

**文献表态。** This is `repo-derived` ordinary mathematics. Section 55 (Theory PR 1157) supplies the full fibre and eleven-query cap; the preceding volume's §§5, 15 and 30.2 supply the actual simplicial/CSS inclusion. The earlier sibling `native-label-obstruction.txt` supplies the label counts and baseline-label eleven observation; these are antecedents. Sections 57–60 supply the later unrestricted native and forest current results. The new contribution is the four-query tree, direct static three-query lower bound, absolute zero test, and resulting conditional gap.

**产地。** The Codex author supplied `smith-css-label-cost/proof.txt`, SHA-256 `48fa524c7990929f975b5a17f7c44a5b0a5ec00992bb634d33b5a9d1d40f372c`, and its exact replay. A separate serial audit in `smith-css-label-audit/audit.txt` approved this proof, independently reconstructed the graph and ordered prefix, checked incidence and integral lifts, and enumerated complete sparse fibres and full-residue lower transcripts. This preparation uses those preserved inputs and the local Theory append template. No Pro seat or model consensus is asserted.

The portable standard-library runner is prepared for `replay/smith-css-label-61/replay.py`; run `python3 -I -B replay/smith-css-label-61/replay.py` with the appropriate path from any directory. It checks hashes, executes the exact author program and independent constructor/checker in memory, and reuses the byte-identical original §55.5 program. Only path bindings and final output writes are adapted; it writes no files. Saved results match after removing elapsed time and relocating the recorded source pathname; static witnesses match byte-for-byte. The 33 bounded prime-power/nonunit cases check $6{,}348$ honest suffixes, $6{,}348$ nonzero translations and $67{,}892$ observable error words; the author checks $138$ lower witnesses and the independent audit checks $455{,}400$ full-residue lower transcripts. The attributed eleven certificate has $13{,}843$ nodes and $9{,}909$ volume leaves. Finite checks corroborate the quantified proof; they are not enumeration of all ambient words or numerical ambient boundary-matrix reconstruction.

**本批不主张的。** This conditional order-$p$ label result supplies no unit-syndrome or arbitrary-prefix optimum, higher target $H\bmod p^j$ for $j>1$, adaptive quantum recovery, Lean/kernel verification, frozen coverage, official acceptance or literature-wide priority. Exact real finite-time full-vector heat has a different precision obstruction: integral inputs $z$ and $z+p^kW$ have identical residue observations but different real heat vectors for nonzero integral connector $W$, since the finite matrix exponential is invertible. Fixed-connection heat returns are a separate current-independent target. Formalization remains outstanding on existing request #1067, with inherited scalar/CSS context at #1298; this preparation changes neither request nor any external resource.

## 追加锚（本行以下为增补区）

## 63. Exact higher coefficient-Bockstein acquisition: four or ten original reads

This append follows §§61–62 at Theory pin `d35d051981b80385436547aebbb13f3040d42715`. It extends their order-$p$ acquisition result to every target $H\bmod p^j$ on the identical §55 fibre. All earlier statements retain their scopes, including the eleven-read full-current theorem and the original supported logical-$Z$ inclusion.

**theorem 63.1 (Exact two-regime coefficient-Bockstein cap).** For every prime $p$, integer $k\ge2$, $R=\mathbb Z/p^k$, nonzero $\delta\in pR$, $t=v_p(\delta)\in\{1,\ldots,k-1\}$, and integer $1\le j\le k$, retain the actual simplicial complex $X$, integer boundaries $B_1,B_2$, off-mask survivor $u$, connection and conductances of §§61.1, 61.4 and the preceding volume's §§5, 15, 30.2. The mask has oriented source rows $(ab,ac,cb,ad,db)$, internally private upper paths $U,P$ and lower paths $L,Q$ of lengths $(4,5,4,5)$, and one original lower-to-upper vertical at each source vertex: $78$ vertices and $94$ physical edges. For every integral mask circulation $z$, extended by zero to the fixed finite ambient edge set, the input and its entire received $R$-word are fixed before the private seed. At most four distinct original coordinates are substituted; off-mask substitutions consume this same budget. Each adaptive query reads a fresh original input coordinate modulo $p^k$, normalized by its known orientation sign.

Condition on any prescribed unanimous $48$-prefix of §55: all twenty first path segments, then on each row the remaining `ULQUPQ` occurrences of `UPLQULQUPQ`, omitting $U_{ab}[3]$ and $Q_{ab}[3]$; occurrences use successive distinct segments. The multiplicities are $(2,2,2,2)$ on $ab$ and $(3,2,2,3)$ elsewhere, no vertical is read, and the reported totals $F$ satisfy $DF=\delta D_{ab}$ for head-positive incidence $D$. No true total, candidate identity or target is supplied. For every such prefix, the minimum uniform additional adaptive hard cap to acquire $H(z)\bmod p^j$, where $H=\sum_e(U_e+Q_e)$, is exactly $4$ if $1\le j\le t$, and exactly $10$ if $t<j\le k$. This holds for deterministic policies and pointwise almost-sure zero-error private policies with one uniform almost-sure hard cap, both for at most four and for exactly four substitutions. Thus the fixed-prefix totals are $52$ and $58$. The same caps hold for the actual coefficient-Bockstein output $p^{k-j}H(z)[u]\in H_1(X;\mathbb Z)$ defined below. On this same fibre the attributed full-current and entire ambient modular Hodge-response caps remain $11$, with total $59$; the higher regime saves one read. These are conditional optimal caps, without an assertion about upgrading an arbitrary optimal target policy. The nonzero $p$-divisible hypothesis is empty at $k=1$.

*Proof: normalization and complete fibre.* Keep $T=U+P+L+Q$, $DT=0$, $V=-D(U+P)$. Decreasing the reported $U_{ab}$ by $\delta$ gives a known conserved comparison current $b$ with its forced verticals. Every residue solution lifts integrally: write $T=(-x-y,x,x,y,y)$, lift $x,y,U,P,L$, then impose $Q=T-U-P-L$ and $V=-D(U+P)$ over $\mathbb Z$. Subtract $b$ at every physical coordinate. The normalized prefix reports $r^0=\delta U_{ab}$. The full normalized fibre consists of $Z=0,A=\delta(U-P),B=\delta(U-L),E=\delta(U-Q)$ on $ab$, each of prefix cost two; $r^0-\alpha i-(\delta-\alpha)j'$ for the six unordered distinct $ab$-path pairs $i,j'$ and every $\alpha\notin\{0,\delta\}$, each of cost four; and $D^v_{ij'}=r^0-\delta i_{av}-\delta j'_{vb}$ for $v=c,d$ and $i,j'\in\{P,L\}$, each of cost four. Every expression includes its actual forced verticals. A changed path costs at least two prefix errors, so at most two paths change. Their error incidences sum to $\delta D_{ab}$: one row must be $ab$; two distinct rows cannot include $ab$, and adjoining $ab$ they must form one of the two source triangles, since a leaf forces a nonzero error to vanish by a unit sign. Both detour errors equal $\delta$, with only $P,L$ fitting the budget. Two errors on one row lie on $ab$ and sum to $\delta$. This proves the $6p^k$-current exhaustion without division, including nonunits and order-two syndromes.

*Four reads when $j\le t$.* Put $q=p^j$. Modulo $q$, the cost-two currents are zero and can have at most two nonzero future replies; the saturated detours reduce to zero, and the saturated splits reduce to zero or an honest connector $\beta(i-j')$ on $ab$. Here $\beta$ need not be a unit in $\mathbb Z/q$. Use the §61.2 tree on reduced normalized replies: read $U[3]=x$; if $x=0$, read $Q[3]=y$, returning $0$ if $y=0$, otherwise read $Q[4]$, returning $0$ on a mismatch, then $Q[5]$, returning $y$ on a match and $0$ otherwise. If $x\ne0$, read $P[3]=s$; if $s=-x$, read $U[4]$ and return $x$ on a match and $0$ otherwise; if $s\notin\{0,-x\}$ return $0$; if $s=0$, read $L[3]=l$, return $0$ unless $l=-x$, then read $L[4]$ and return $x$ when it equals $-x$, otherwise $0$. All paths here are on $ab$. An honest connector is correctly distinguished by its $P,L,Q$ values. A nonzero answer on a zero current requires three nonzero replies ($QQQ$, $UPU$ or $ULL$), impossible with two errors. Only equality and $x\ne0\Rightarrow-x\ne0$ are used; this works over composite $q$. Restore $H(b)\bmod q$.

For the matching lower bound use the pairs $(0,U-P)$ and $(\delta(U-L),\delta U-L+(1-\delta)Q)$ on $ab$, with forced verticals. Their first members have prefix cost two and gain zero modulo $q$; their second members have cost four and gain one. The difference supports are the disjoint original unions $UP$ and $LQ$, with no vertical difference; $1$ and $\delta-1$ are units. Any first fresh query misses one support. Choose that pair, fix the saturated member's complete word to the prefix and honest suffix, and simulate any deterministic policy of cap three on it. Impose its entire queried transcript on the first member, honest elsewhere. The first read agrees honestly, leaving at most two additional errors and identical transcripts with different targets. Translation by $b$ gives the lower bound for every prescribed prefix.

*Ten-read upper policy for full $H\bmod p^k$.* A compatible current of observed cost $c\le4$ has weight $5-c$. A fresh physical separator decreases total weight $W$ by at least one for every reply, so finishes in at most $W-1$ reads. A separator exists: a nonzero residue circulation has a cycle in its support, and this mask has girth nine. Two compatible currents agreeing on every unread coordinate would instead have distance at most their combined observed costs, at most eight. The actual-cost argument includes third residues, exhausted-path constraints and single-use verticals.

Use the §55.2 prelude in full $R$. Read $V_a=a$. If $a\notin\{0,\delta\}$, read $V_b$ and finish by weight $W\le8$, giving at most nine total. If $a=0$, read $U[3]$; unless it equals $\delta$, $W\le7$, giving at most eight total. If it equals $\delta$, read $P[3]$; a nonzero reply gives $W\le6$, again at most eight total; a zero reply requires $V_b$. If $a=\delta$, use $L[3]$, then $Q[3]$: unless both replies are zero the same bounds apply; otherwise read $V_b$. These bounds follow from the full fibre: the splits at $a=0$ have $(U,P)=(s,-s)$ with $s\notin\{0,\delta\}$, those at $a=\delta$ have $U=\delta$, $(L,Q)=(-\alpha,\alpha-\delta)$, and a third $a$ allows only four cross-layer splits, all predicting $V_b=-a$. No coefficient is divided out.

Before the fourth read in a long branch, all four row currents have one future discrepancy and four saturated detours remain. For a detour, $V_a=\delta(1-\mathbf1_{i=P})$ and $V_b=-\delta(1-\mathbf1_{j'=P})$. A fourth reply outside $\{0,-\delta\}$ leaves $W=4$, hence at most seven total. The four remaining cases, ordered by $(a,V_b)=(0,0),(0,-\delta),(\delta,0),(\delta,-\delta)$, have residual row budgets $(1,1,0,0),(0,0,1,1),(1,1,0,0),(0,0,1,1)$ respectively and two budget-zero detours $D^c_{PP},D^d_{PP}$; $D^c_{PL},D^d_{PL}$; $D^c_{LP},D^d_{LP}$; $D^c_{LL},D^d_{LL}$. Their gains are $(0,\delta,\delta,0,\delta,\delta)$ in row/detour order. In particular the $LP$ cases and their oppositely signed middle verticals are included.

Here are explicit finishing trees in compact notation: $n:X(r,s)$ means query the indicated segment at node $n$ and take children $r,s$ for the ordered reply pair; $o_0,o_1$ return $0,\delta$. For a $U$ query the pair is $(0,\delta)$; for every other displayed query it is $(-\delta,0)$. A third actual residue follows the first child. Unsubscripted paths are on $ab$; begin at node $0$.

Case 1: $0:U[4](1,6)$; $1:P[4](2,o_0)$; $2:P[5](o_1,o_0)$; $6:P[4](o_1,8)$; $8:P[5](o_1,10)$; $10:L[3](o_1,12)$; $12:P_{ac}[3](o_1,14)$; $14:P_{ad}[3](o_1,o_0)$.

Case 2: $0:L[3](1,6)$; $1:L[4](o_1,3)$; $3:Q[3](o_0,o_1)$; $6:Q[3](o_0,8)$; $8:U[4](o_0,10)$; $10:P[4](o_1,12)$; $12:L[4](o_1,14)$; $14:Q[4](o_0,o_1)$.

Case 3: $0:U[3](1,6)$; $1:U[4](o_0,3)$; $3:P[3](o_1,o_0)$; $6:P[3](o_1,8)$; $8:U[4](o_0,10)$; $10:P[4](o_1,12)$; $12:L[4](o_1,14)$; $14:Q[4](o_0,o_1)$.

Case 4: $0:L[4](1,6)$; $1:Q[4](2,o_1)$; $2:Q[5](o_0,o_1)$; $6:Q[4](o_0,8)$; $8:U[3](o_0,10)$; $10:P[3](o_1,12)$; $12:Q[5](o_0,o_1)$.

Propagate each of the six currents through its tree, retaining it exactly while its binary disagreements do not exceed its residual budget. Every retained leaf gain equals the returned gain. This is a finite induction over respectively $17,17,17,15$ nodes with maximum depths $6,6,6,5$; no branch repeats a coordinate or touches the prefix. A third reply disagrees with every prediction, whereas its first-symbol replacement can only undercount discrepancies, so every actual live candidate remains represented. Both saved checkers verify this induction, and the independent port also propagates the third symbol directly. Four prelude reads plus at most six finish reads prove ten for full $H\bmod p^k$, hence every quotient target, after restoring $H(b)$.

*Nine reads cannot suffice when $j>t$.* Restrict to ten integer shapes multiplied by $\delta$: $0,U-P,U-L,U-Q$, followed by $U_{ab}-i_{av}-j'_{vb}$ for $v=c,d$ and $(i,j')=(P,P),(P,L),(L,L)$, always with their actual verticals. Their residual budgets are $r=(2,2,2,2,0,0,0,0,0,0)$ and gain coefficients $\lambda=(0,1,1,0,1,1,1,1,1,1)$. Thus the two target labels $0,\delta\bmod p^j$ are distinct exactly when $j>t$. Every nonconstant original unread column has values $\{0,\delta\}$ or $\{-\delta,0\}$, distinct even at order two. Restricting replies to those two actual $R$-values is a legal lower subexperiment. Orient its bits by sorted integer shape values, with no reduction modulo $p$.

In group order $(U_{ab},P_{ab},L_{ab},Q_{ab},P_{ac},L_{ac},P_{cb},L_{cb},P_{ad},L_{ad},P_{db},L_{db},V_a,V_b,V_c,V_d)$, the remaining physical capacities are $(2,3,2,3,3,2,3,2,3,2,3,2,1,1,1,1)$ and the ten-candidate prediction bitstrings are `0111111111`, `1011111111`, `1101111111`, `1110111111`, `1111001111`, `1111110111`, `1111011111`, `1111100111`, `1111111001`, `1111111110`, `1111111011`, `1111111100`, `0011001001`, `1100100100`, `0000010000`, `0000000010`. These are $34$ distinct usable physical coordinates grouped only by equal predictions; each read consumes one actual segment. The other twelve unread mask coordinates and every off-mask coordinate are constant zero. Both checkers reconstruct the columns from the original geometry rather than trust this table.

A state $(n,c,h)$ has remaining capacities $n$, discrepancy counts $c_i$ clipped at $r_i+1$, and horizon $h$. Live candidates have $c_i\le r_i$; a state is won if its live target labels agree. Querying group $g$ with reply bit $a$ decreases $n_g$ by one and sends $c_i$ to $\min(r_i+1,c_i+\mathbf1_{\mathrm{pred}_{gi}\ne a})$. Groups constant on the live set may be omitted: hard-code their common honest reply, which removes a discrepancy or leaves costs unchanged for every live candidate. They stay constant as candidates disappear. Other capacities may be capped at $h$, since no branch uses more. This also removes initially constant and off-mask queries without helping a lower adversary. A pair of live different-label candidates whose residual budgets sum to at least $h$ is losing: at a differing query choose one candidate's honest reply and charge the other with remaining budget; at an agreeing query use the common reply. Both survive through the horizon.

The compressed `lower-nine-certificate.json.gz` certifies the root $n$ above, $c=0,h=9$. It has $11{,}177$ reachable vertices, $48{,}387$ directed edges and $6{,}336$ pair leaves; horizon counts for $h=0,\ldots,9$ are $(188,1388,2719,2915,2352,1098,398,102,16,1)$. Each nonleaf covers every available separating group with one losing reply and the exact updated, normalized child at horizon $h-1$; each leaf satisfies the different-label pair-budget inequality. Independent reconstruction and verification of every such identity prove by backward induction that the root is losing. This is a finite exact proof for every allowed $p,k,\delta,j>t$: the literal per-column two-value relabeling is injective and the target-label distinction persists. No search flag, identity-of-current terminal test or inference from tested moduli is used.

*Static words, exactly four, and private seeds.* For any deterministic policy of cap nine, follow the losing certificate, omitting constant queries as above and prolonging a pair leaf if necessary. At its stopping time two different-label candidates survive. For each, fix the full ambient word by imposing the prescribed prefix and entire common queried transcript, honest elsewhere; the live-cost inequalities give at most four substitutions. Rerunning the deterministic policy reproduces the transcript by induction. This is a worst-case pair of complete static words for a fixed policy. To require exactly four errors, pad at unqueried honest mask coordinates: at least $94-48-9=37$ remain unqueried, at least $33$ after excluding existing errors. The cap-three pair proof has at least $43$ unqueried coordinates before that exclusion. Translation by $b$ preserves legality and target differences. Upper bounds for at most four cover exactly four automatically. For private policies choose one integral lift per residue current. There are finitely many such currents and whole words on the fixed finite ambient set. Intersect their probability-one correctness and uniform-cap events. A seed in this finite intersection gives a deterministic policy correct on all fixed pairs, contradicting cap three or nine. No experimental word is chosen after its private seed; this is an almost-sure hard-cap result.

*Actual original coefficient-Bockstein and Hodge attachment.* The original integer construction, with its unit digit pivots and mixed exponent matrix $\left(\begin{smallmatrix}-1&3\\2&-5\end{smallmatrix}\right)$ of determinant $-1$, gives $H_1(X;\mathbb Z)=\mathbb Z/p^k[u]$ and the unchanged supported inclusion $i_*[z]=p^{k-1}H(z)[u]$. Since $[u]$ has exact order $p^k$, an integral chain $F$ of original triangles satisfies $B_2F=p^ku$. For the coefficient sequence $0\to\mathbb Z\xrightarrow{p^j}\mathbb Z\to\mathbb Z/p^j\to0$, its actual connecting map obeys $\beta_{p^j}([F\bmod p^j])=[B_2F/p^j]=p^{k-j}[u]$, of exact order $p^j$. Therefore $\beta_{p^j}((H(z)\bmod p^j)[F\bmod p^j])=p^{k-j}H(z)[u]$, and equality of these outputs is equivalent to equality of gains modulo $p^j$. Different fillings differ by an integral cycle and have the same image; changing the integral lift by $p^k$ also leaves this target unchanged. For $j>1$ it generally differs from the old supported logical-$Z$ inclusion. Here higher coefficient-Bockstein denotes this specified connecting map, without a spectral-sequence differential claim or a new face, filling relation, mask or oracle.

For the inherited entire ambient modular response put $\Delta_1=B_1^TB_1+B_2B_2^T$, $A_p=I+p\Delta_1$ and $G_p=\sum_{s=0}^{k-1}(-p\Delta_1)^s$. Then $G_pA_p=A_pG_p=I\bmod p^k$; for the input cycle $x=i(z)$, $A_px-x=B_2(pB_2^Tx)$. Full residue current and the full ambient vector $A_pi(z)$, including all off-mask outputs, are inverse output postprocessings under the same substituted input-coordinate oracle. Theorem 55.1 and §61.4 supply their exact eleven cap, including exact-four padding; the present result changes the acquired target, not that antecedent. This completes the proof.

## 64. Sources, compressed exact replay and scope of the higher target

This is repo-derived ordinary mathematics. Sections 55 and 61–62 supply the fibre, physical weighted finish, ten antecedent lower shapes, eleven-current cap and original four-read tree; the preceding volume's §§5, 15, 30.2 supply the integral simplicial attachment. The new six-read finishes and different-label nine-read certificate are from `smith-higher-bockstein/proof.txt` (SHA-256 `ad7a1b1fefb997c5c2f33ddc8d3aa9f431bc9e3afc8bfb04309b872fb42c66ed`), independently approved in `smith-higher-bockstein-audit/audit.txt` at the stated pin. The Omega Institute / CC-BY-4.0 attribution is retained. Preparation renders that approved result; it supplies no additional independent review of this rendering, Pro judgment or consensus.

The portable standard-library packet at `replay/smith-higher-bockstein-63/` retains those exact proof/audit bytes, both exact original programs, four explicit upper trees, compressed lower DAG, expected results and exactly-four static witnesses. Run `python3 -I -B replay/smith-higher-bockstein-63/replay.py` from any directory. Its declared path/output and audit-harness adaptations run the original mathematical checks in memory without repository reads, network, source writes or an expanded DAG file. Fixed-pin source hashes are a preserved preparation receipt, not a source check repeated by that portable command. The compressed DAG has SHA-256 `a762b0078ba77bec8c05899e120a86f6c407da77d801ffc6b842be0d3c132adf` ($203{,}131$ bytes; $1{,}607{,}793$ expanded in memory); upper-tree JSON has SHA-256 `4c6e4b34f4388e20c72d26101aa184c5a41a2eed6b002349244db124a0f22fee`.

The exact author replay verifies $79{,}084$ full-$H$ ten-policy and $36{,}762$ four-policy observable static transcripts, total $115{,}846$, at $(p,k,\delta)=(2,2,2),(2,3,2),(2,3,4),(2,4,4),(2,4,8),(3,2,3),(3,2,6),(3,3,9),(5,2,5)$, including every small-regime $j$. The independent implementation uses physical incidence, direct sparse-fibre enumeration, residual-budget DAG induction, ternary upper propagation, $5{,}183$ short and $32$ long full-residue preludes, and $504$ honest connectors plus $4{,}975$ reduced-zero transcripts at $q=2,4,8,9,16,25,27$. Both verify the complete DAG and four upper trees. The saved $p=2,k=2,\delta=2,j=2$ full static pair has exactly four substitutions per word, different gain labels and a common nine-read transcript for the displayed ten-read policy. These bounded replays corroborate the quantified proof; the universal lower bound is the checked DAG, not this one-policy witness.

Formalization and freezing remain outstanding on existing request #1067, with #1298 as inherited scalar/CSS context. No unit-syndrome or arbitrary-prefix optimum, other error budget, forest extension, bounded-error or expected-query result, adaptive quantum recovery, exact real heat recovery, numerical full ambient $B_2/F$ reconstruction, Lean/kernel proof, frozen coverage, official acceptance or literature-wide priority follows. The optional separate bounded-error note is outside this append. The preparation leaves the shared checkout read-only and reserves no writer slot; actual append-only ingestion and publication remain with the Theory publisher.

## 追加锚（本行以下为增补区）
