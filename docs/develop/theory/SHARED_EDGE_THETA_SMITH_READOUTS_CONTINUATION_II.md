# Sharp current readouts for the shared-edge theta — Continuation II

This volume continues [Continuation I, §§63–64](SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_I.md#63-exact-higher-coefficient-bockstein-acquisition-four-or-ten-original-reads) and the [original volume](SHARED_EDGE_THETA_SMITH_READOUTS.md). Its immutable preparation base is Theory `432baf5b31db3e2966de0128c4427d8cc401b53a`. The two predecessor manuscripts there are byte-identical to the approved proof and audit's base `108d29641ac1d238cd89029acfcb62ea00e6d085`. Continuation I occupies 4,989 of 5,000 lines; chronological §§65–66 therefore start this continuation, preserving all earlier bytes and historical scopes.

## 65. A fixed ninety-world error bound at nine original reads

**theorem 65.1 (Uniform fixed-world risk at the nine-read hard cap).** Let $p$ be any prime, $k\ge2$, $R=\mathbb Z/p^k$, $0\ne\delta\in pR$, $t=v_p(\delta)$ and $t<j\le k$. Retain the actual simplicial complex $X$, original integer boundaries $B_1,B_2$, off-mask survivor $u$, connection and conductances of the preceding volumes. The original mask has oriented source rows $(ab,ac,cb,ad,db)$, internally private upper paths $U,P$ and lower paths $L,Q$ of lengths $(4,5,4,5)$ on each row, and one original lower-to-upper vertical at each source vertex: exactly $78$ vertices and $94$ physical edges. Integral mask circulations extend by zero to the same fixed finite ambient edge set. The entire received $R$-word and integral input are fixed before the private seed; a query reads a fresh original input coordinate with its known orientation sign. At most four distinct ambient coordinates may be substituted, with off-mask errors consuming the same budget. The conclusion also holds when the number of substitutions is required to be exactly four.

Condition on any prescribed unanimous nonconserved native $48$-prefix of Continuation I §55: all twenty first path segments, followed row-wise by the remaining `ULQUPQ` occurrences of `UPLQULQUPQ`, omitting $U_{ab}[3]$ and $Q_{ab}[3]$. Every occurrence uses its next distinct original segment. Counts are $(2,2,2,2)$ on $ab$, $(3,2,2,3)$ on each other row, and zero on verticals; the reported row totals satisfy $DF=\delta D_{ab}$ for head-positive source incidence $D$. No true total, target label or candidate identity is supplied.

Every private randomized policy with one uniform almost-sure additional hard cap nine on every legal fixed world has worst-fixed-world error at least $1/90$ for acquiring $H(z)\bmod p^j$. The same bound holds for the actual coefficient-Bockstein output and for the entire original ambient modular Hodge response

$$
 \beta_{p^j}\big((H(z)\bmod p^j)[F\bmod p^j]\big)
   =p^{k-j}H(z)[u],\qquad B_2F=p^ku,\qquad
 A_pi(z),\quad A_p=I+p(B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T})\pmod{p^k},
$$

where $F$ is a chain of original triangles. For the absolute zero test of the gain or this Bockstein output, the same bound holds when the known baseline $H(b)\bmod p^j$ below is $0$ or $-\delta$. This is a quantitative lower bound, without an exact minimax-value or matching randomized-policy assertion.

*Proof.* Write $T=U+P+L+Q$. Physical conservation is $DT=0$, with forced verticals $V=-D(U+P)$ and $H=\sum_e(U_e+Q_e)$. Subtract $\delta$ from the reported $U_{ab}$ coefficient and impose these verticals to obtain the known conserved comparison $b$ of §§55.1 and 63. Subtract $b$ from every reply. The normalized prefix is $\delta$ on its two $U_{ab}$ samples and zero elsewhere. This uses observed data only. Every residue circulation, including $b$, has an integral lift: lift $x=T_{ac},y=T_{ad}$, set $T=(-x-y,x,x,y,y)$, lift $U,P,L$, and define $Q=T-U-P-L$, $V=-D(U+P)$ over $\mathbb Z$.

Use six integer shapes, each with its actual forced verticals, then multiply by $\delta$:

$$
 (Z,A,B,E,C_c,C_d)=(0,\ U_{ab}-P_{ab},\ U_{ab}-L_{ab},\ U_{ab}-Q_{ab},\ U_{ab}-P_{ac}-P_{cb},\ U_{ab}-P_{ad}-P_{db}).
$$

Their prefix costs are $(2,2,2,2,4,4)$ and gain coefficients $(0,1,1,0,1,1)$. Only $B,E$ have nonzero verticals, $(V_a,V_b)=(1,-1)$ before scaling. Begin each full received word with the prescribed normalized prefix, honest everywhere else. For $Z,A,B,E$ make exactly two additional flips by the following complete recipe. Unsubscripted $U,P,L,Q$ are on $ab$. A pair $(X,Y)$ means every choice of one fresh physical coordinate on each listed path; for $X=Y$ it means every unordered pair of distinct fresh coordinates. At $U,V_a$ a flip exchanges $0,\delta$; at $P,L,Q$, exterior $P$ paths and $V_b$ it exchanges $-\delta,0$.

For $Z$ use $(U,U),(U,P),(U,L)$; $(U,P_{ac}),(U,P_{cb}),(U,P_{ad}),(U,P_{db})$; $(L,L)$; $(P_{ac},P_{ac}),(P_{ac},P_{cb}),(P_{cb},P_{cb})$; and $(P_{ad},P_{ad}),(P_{ad},P_{db}),(P_{db},P_{db})$. The respective counts are $1+6+4+6+6+6+6+1+3+9+3+3+9+3=66$.

For $A$ use $(P,P)$, giving $3$ words. For $B$ use $(L,L),(L,V_a),(L,V_b),(V_a,V_b)$, giving $1+2+2+1=6$. For $E$ use $(L,V_a),(L,V_b),(Q,Q),(Q,V_a),(Q,V_b)$, giving $2+2+3+3+3=13$. For $C_c,C_d$ make no suffix flips, giving one word each. Thus there are $90$ complete fixed worlds, with shape counts $(66,3,6,13,1,1)$ and relative gain-label counts $(79,11)$.

Every word has exactly four actual discrepancies: two prefix and two suffix for the first four shapes, four prefix and none for the detours. Every other mask coordinate and every off-mask coordinate is honest. Each nonzero integer discrepancy is $\pm1$ before scaling. Each fresh column's integer letters are a singleton, $\{0,1\}$ or $\{-1,0\}$, so multiplying by any nonzero $\delta$ preserves all discrepancies and local distinctions, including order two and $p=2$. The labels $0,\delta\bmod p^j$ differ because $j>t$. Adding any integral lift of $b$ gives ninety legal complete static worlds for every prescribed prefix, with targets $H(b),H(b)+\delta$. No world or padding depends on a policy, stopping time or realized seed.

Here is the finite exact obstruction for this received-word prior. It is distinct from §63's ten-current residual-budget certificate. `worlds.json` lists the physical flip positions. The portable checker reconstructs every original vertex, oriented edge, prefix occurrence, current, vertical and target. Of the $46$ fresh mask coordinates, exactly these $24$ vary on this prior, in zero-based original edge order:

$$
 2,3,6,7,8,11,12,15,16,17,24,25,26,42,43,44,60,61,62,78,79,80,90,91.
$$

All other fresh mask and off-mask coordinates are constant. A certificate node $(S,h)$ asserts that no policy can be correct on every complete world in the nonempty set $S$ with at most $h$ reads. At $h=0$ it supplies two members with different independently computed gains. At $h>0$ it covers every physical column nonconstant on $S$, supplying a reply, its exact restricted world set, and a losing child of horizon $h-1$. The child may be the restricted set transported by a recorded sequence of adjacent swaps of fresh segments on the same original path. For each allowed swap the checker verifies the full ninety-world bijection, unchanged input shape and gain. Since honest values are constant along that path, this is an actual exchange of static corruption positions. It fixes the prefix and uses neither row permutations nor path-total queries. Transporting a policy by the inverse coordinate permutation preserves its read count.

A column constant on $S$ can be hard-coded and omitted from any purported successful policy. This assertion concerns complete received words, so it assumes no unseen corruption-budget inference. Previously read coordinates are constant on a consistent surviving set; allowing all separating physical coordinates at every abstract child only strengthens the class of policies excluded. Early stopping on a mixed-label set also fails. Backward induction therefore proves every certified node losing: every possible separating first query has a checked losing reply, its transported child loses at horizon $h-1$, and the zero-horizon pair establishes the base. Strict horizon descent terminates all witnesses.

The root is all ninety worlds at horizon nine. The compressed exact certificate has $25{,}629$ reachable nodes, $268{,}639$ query edges, $9{,}330$ different-label pair leaves and $182{,}791$ recorded adjacent transpositions. Horizon counts for $h=0,\ldots,9$ are $(9330,6938,4568,2644,1326,563,196,53,10,1)$. The checker verifies all query coverage, exact restrictions, permutations, horizon descents, base pairs and reachability; it trusts no search flag or solver. Thus every deterministic cap-nine policy makes at least one error on these ninety already fixed worlds.

For a private policy intersect its ninety probability-one cap events. For each seed in this probability-one intersection, including any private output randomization, its restriction is a deterministic tree using at most nine reads on all ninety worlds. Consequently, for their uniform prior,

$$
 \frac1{90}\sum_{w=1}^{90}\Pr_{\rm seed}(\text{error on fixed }w)
 =\mathbb E_{\rm seed}\!\left[\frac1{90}\sum_{w=1}^{90}\mathbf1_{\rm error}(w,\mathrm{seed})\right]\ge\frac1{90}.
$$

Some fixed world has risk at least $1/90$. It may depend on the policy's law, never its realized seed. Only cap events were intersected; no simultaneous correctness event was assumed. The same exactly-four prior proves the bound in both error-count conventions. Uniformity over all stated prime powers follows from the per-column injective two-letter encoding and distinct targets, not from bounded modular fixtures or division by $\delta$.

On the original complex, the preceding volume's §§15 and 30.2 and Continuation I §§61.4 and 63 give $H_1(X;\mathbb Z)=\mathbb Z/p^k[u]$ and $B_2F=p^ku$ for original triangles. The coefficient sequence $0\to\mathbb Z\xrightarrow{p^j}\mathbb Z\to\mathbb Z/p^j\to0$ sends $[F\bmod p^j]$ to $p^{k-j}[u]$, of exact order $p^j$. Equality of the stated actual Bockstein outputs is therefore equivalent to equality of gains modulo $p^j$. This is the specified coefficient connecting map; the original supported CSS inclusion remains $i_*[z]=p^{k-1}H(z)[u]$. Indeed all ninety worlds have the same supported CSS label since $p^{k-1}\delta=0$ in $R$. No quantum erasure-correction conclusion is drawn from the probability bound. The two gain/Bockstein outputs have different absolute zero-test labels exactly at the two stated baseline residues.

Finally put $\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T}$ and $G_p=\sum_{s=0}^{k-1}(-p\Delta_1)^s$. The finite geometric identity gives $G_pA_p=A_pG_p=I-(-p\Delta_1)^k=I\pmod{p^k}$ on the entire original ambient module. A correct full response yields $i(z)$, then $H(z)\bmod p^j$, without another query. Its postprocessed gain error is at most its full-response error on each fixed world, so the same prior-average and worst-fixed-world bound transfers. All off-mask outputs remain included, and queries still read substituted input coordinates. For cycles, $A_px-x=B_2(pB_2^{\mathsf T}x)$ on the same complex. This completes the proof.

## 66. Exact sources, small replay and formalization follow-up

This result is `repo-derived` ordinary mathematics. The immutable two source/book precedents at `432baf5b31db3e2966de0128c4427d8cc401b53a` are the original volume, source `shared-edge-theta-smith-readouts`, SHA-256 `474937a9343222180168a826ffcc479e86db0c1050de3de7e0723675a7a30717`, and Continuation I, source `shared-edge-theta-smith-readouts-continuation-i`, SHA-256 `5f5bb5ddfad7991a1a16fde6fb14ba6f318c7439edd79db64f496cc4a0c90aa4`. Both use native `generic-v1`. The exact existing full parent atoms are original-volume `定理/15.1` = `da13911ae0bede0ebf5f26c603d351a41dcddcadd84b10ac66f5417f2a6ca353` and `proposition/30.2` = `b3971563c1849af021ebe9e8bb37bcf083c7745c2006a12bf88fe2e280bbfbe7`; Continuation I `theorem/55.1` = `172ce0239f3b3c9bdbd52aa6064a3070a90b706b2cc01cb39363bb003b01db1e`, `theorem/61.1` = `92c91047b8c46c61d26b84679aab5168b907aabec12cada0f45aef7ebc88832e`, and `theorem/63.1` = `348dd9c24994165eefdfe1616e0a2a060e855e6f3c3d9242a0708d1cc6f4da5a`. Each raw object is `Meta/Digestion/atoms/sha256/<id>`; its exact source version, byte span and native context path are recorded in the packet's `source-receipt.json`.

The ninety-world recipe, new complete-word loss DAG and $1/90$ bound come from `smith-hodge-bounded-error/proof.txt`, SHA-256 `e7ac2e1ce11fb3623047d85a17e773bca3349dd4e1648db6370c5efcc1e0bb68`, independently approved in `smith-hodge-bounded-error-audit/audit.txt`, SHA-256 `467d3b367e8578e8a6f91c8f62c97ab531662a20e63131959a76e5b50b40c75f`. Their exact original bytes are retained. The prior geometry, complete fibre, integral lifts, original coefficient map, supported inclusion and Hodge inverse retain The Omega Institute / CC-BY-4.0 attribution. The separate earlier $1/2390$ and $1/4146$ note is antecedent context, not the certificate used here.

The self-contained standard-library packet is `replay/smith-hodge-bounded-error-65/`. Run `python3 -I -B replay/smith-hodge-bounded-error-65/replay.py` from any directory, giving an absolute script path when outside the repository. It executes the supplied independent checker verbatim except for one declared input-directory binding, reconstructing physical words, labels, same-path actions and every DAG identity without importing author code or a solver. All mathematical output fields match its retained original result. Only elapsed time and peak RSS are excluded from that equality. Its original audit pin remains explicit; the source-byte bridge to the preparation pin is a receipt, not a source check repeated by the portable command. The replay also checks the complete sparse fibre and integral lifts in eight prime-power fixtures, all $720$ resulting full modular words, and bounded Hodge inverse-polynomial identities. These corroborate the all-parameter arguments above.

The DAG remains compressed: SHA-256 `ceab804636a9e42423b87a0c0581460ffcabefd7e558f1d2167440224d23c142`, $805{,}764$ bytes, $5{,}791{,}047$ expanded only in memory. Replay needs only the local packet, reads without writes or network, and creates no expanded DAG, cache or build product. Original independent-checker bytes, expected result and exact payload identities are retained in `provenance.json`.

Continue the existing [Requests #1067](https://github.com/the-omega-institute/trureturing-requests/issues/1067), specifically its [higher coefficient-Bockstein follow-up](https://github.com/the-omega-institute/trureturing-requests/issues/1067#issuecomment-7628682226). The additional formalization target is the proposed source `shared-edge-theta-smith-readouts-continuation-ii`, locator `theorem/65.1`: the fixed ninety-world embedding for every translated native prefix; exact-four legality; physical-query/permutation DAG induction; finite cap-event intersection and integration; and actual Bockstein/Hodge consumer transfers. Search and reuse the existing trureturing geometry, lift, homology and response results before proving the missing scope. #1298 remains inherited scalar/CSS context. Native ingestion has not run and no new canonical atom ID or frozen coverage is claimed; publication and any request post remain the owner's decision.

The supplied independent audit approves the original result; it is context-informed and not blind or model-diverse consensus. This preparation uses the repository's `theory-volume-template` skill, renders that proof, and reruns its supplied checker; it adds no further independent review, Pro judgment or delegated seat. The bound does not settle exact nine-read minimax risk. The existing zero-error caps remain four for $j\le t$, ten for higher gain/Bockstein, and eleven for full current/response on this prefix. Unit syndromes, arbitrary prefixes, other budgets, expected-query bounds and general absolute zero testing remain outside the result. No numerical full ambient $B_2/F$ reconstruction, Lean/kernel verification, official acceptance, literature-wide priority or quantum recovery theorem is asserted.

## 追加锚（本行以下为增补区）

## 67. A fixed exact-four prior at the ten-read hard cap

This append extends §65's fixed-world method from nine to ten additional original-coordinate reads for full current and the entire ambient response. Write M for the original volume, C for Continuation I and D for this volume through §66, all pinned at Theory `68c58f89f8ff752eed829672d93f76b2945c5a8a`. C §§55, 61, 63 and D §65 retain their original scopes and attribution.

**theorem 67.1 (Ten-read quantitative full-current and whole-Hodge obstruction).** For every prime $p$, $k\ge2$, $R=\mathbb Z/p^k$, $0\ne\delta\in pR$ and $t=v_p(\delta)$, retain the original simplicial complex $X$, integer $B_1,B_2$, off-mask survivor $u$, connection, conductances and zero extension $i$ of M and C. The original theta mask has rows $(ab,ac,cb,ad,db)$, path lengths $(U,P,L,Q)=(4,5,4,5)$ per row and four shared lower-to-upper verticals: $78$ vertices and $94$ physical edges. Condition on any prescribed C §55 unanimous nonconserved ordered $48$-prefix with reported totals $DF=\delta D_{ab}$: all twenty first segments, then row-wise remaining `ULQUPQ` occurrences of `UPLQULQUPQ`, omitting $U_{ab}[3],Q_{ab}[3]$. Each occurrence uses its next fresh segment; counts are $(2,2,2,2)$ on $ab$, $(3,2,2,3)$ elsewhere, with no vertical read.

An integral mask circulation and its entire received ambient $R$-word are fixed before the private seed. Each continuation query reads a fresh original input coordinate with its known orientation sign. Off-mask substitutions consume the same four-error budget. For either at most four or exactly four static substitutions, every private randomized policy with one uniform almost-sure additional hard cap ten on every legal fixed world has worst-fixed-world error at least $1/2250$ for each of

$$
 i(z)\bmod p^k,\qquad A_pi(z),\qquad
 A_p=I+p\Delta_1,\quad \Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T}\pmod{p^k},
$$

where the second target is the entire original ambient vector, including all off-mask output coordinates. Full current and full response have identical achievable randomized risk-versus-cap functions on this fibre. For every $t<j\le k$, the gain $H(z)\bmod p^j$ and the actual coefficient-Bockstein output $p^{k-j}H(z)[u]$ have inherited zero-error cap ten on the full legal fibre by C §63.1. Thus for $0\le\varepsilon<1/2250$ full current and full response have minimum cap eleven, using the inherited eleven-read upper policy of C §§55, 61; the higher gain/Bockstein targets admit cap ten. The inherited cap four for $j\le t$ is unchanged. These upper policies and zero-error caps are antecedents, not new zero-error results.

*Proof.* Use $T=U+P+L+Q$, $DT=0$, $V=-D(U+P)$ and $H=\sum_e(U_e+Q_e)$. Decrease the reported $U_{ab}$ by $\delta$ and impose its forced verticals to obtain the known conserved comparison $b$. After subtracting $b$, the prefix reports $\delta$ on its two $U_{ab}$ segments and zero elsewhere. Every residue circulation lifts integrally: lift $x=T_{ac},y=T_{ad}$, set $T=(-x-y,x,x,y,y)$, lift $U,P,L$, and define $Q=T-U-P-L$, $V=-D(U+P)$ over $\mathbb Z$. Adding an integral lift of $b$ translates all worlds below to the prescribed prefix without changing coordinates or discrepancies.

Take ten original integral shapes, including all forced verticals, and scale them by $\delta$:

$$
 Z=0,\quad A=U_{ab}-P_{ab},\quad B=U_{ab}-L_{ab},\quad E=U_{ab}-Q_{ab},\quad
 C^v_{ij}=U_{ab}-i_{av}-j_{vb},\quad v=c,d,\quad(i,j)=(P,P),(P,L),(L,L).
$$

Their prefix costs are $(2,2,2,2,4,4,4,4,4,4)$ and gain coefficients $(0,1,1,0,1,1,1,1,1,1)$. Distinct horizontal supports make all ten full residue currents distinct for every nonzero $\delta$, including order two, without division. Among the $46$ fresh mask coordinates, exactly $34$ coordinates $Q^*$ vary across the ten honest shapes. Each has alphabet $\{0,s_q\delta\}$ for a coordinate-specific $s_q\in\{-1,1\}$; the other twelve are identically zero.

For each of $Z,A,B,E$ and every unordered pair of distinct coordinates in $Q^*$, start with the prescribed prefix and honest suffix, then exchange the two letters at precisely that pair. For each of the six saturated detours use its honest suffix. All off-mask received coordinates are zero before translation. This defines a policy-independent prior of $4\binom{34}{2}+6=2250$ complete words, each with its fixed integral input. Every word has exactly four discrepancies: two prefix and two suffix, or four prefix and none. Multiplication by any nonzero $\delta$ preserves these counts because each local two-letter encoding is injective. No world depends on a seed, stopping time or query choice.

Here is the complete finite loss witness for ten physical reads, refining C §55.3's full-current game rather than C §63's scalar game or D §65's ninety-world game. Encode each coordinate's two letters by $0,1$; its ten honest prediction bits define a type. Grouping equal columns gives $16$ types of total capacity $34$. A query consumes one original coordinate of its type, never a path total. Let $r=(2,2,2,2,0,0,0,0,0,0)$. A node $(n,c,h)$ records remaining capacities, clipped suffix discrepancy counts and horizon. Current $i$ is live iff $c_i\le r_i$. A reply $a\in\{0,1\}$ to type $q$ updates

$$
 n'_q=n_q-1,\qquad c'_i=\min(r_i+1,c_i+\mathbf1_{\mathrm{pred}(q,i)\ne a}),\qquad h'=h-1.
$$

The compressed certificate in [the ten-read replay packet](../../../replay/smith-hodge-ten-read-67/) has $13{,}843$ reachable nodes, $36{,}709$ directed query edges and $9{,}909$ volume leaves. Every node has at least two live currents and $\sum_q n_q=24+h$. Every nonleaf covers every available type separating live predictions, giving one losing reply child with exactly the displayed update. A volume leaf verifies

$$
 \sum_{i\ \mathrm{live}}\ \sum_{a=0}^{\min(h,r_i-c_i)}\binom ha>2^h.
$$

For each live current every adaptive binary mismatch pattern of weight at most its residual budget generates a different length-$h$ transcript. Correct full-current recovery requires disjoint transcript sets for distinct current identities, contradicting that inequality. Early stops can be padded with fresh coordinates and their unchanged output, since $24+h$ coordinates remain. A type constant on live predictions can be simulated with the common honest reply and omitted; this charges no live current. The same applies to the twelve constant mask coordinates and off-mask queries. Omitting these queries only grants more horizon in this lower game. This is not a claim of stochastic irrelevance under every prior. Backward induction proves every certified node losing; the root has the full capacities, $c=0$ and $h=10$.

To realize the game inside the already fixed prior, a live cost-two shape fills its missing part of two suffix flips at unread coordinates of $Q^*$. At most ten informative coordinates were read, leaving at least $34-10=24$, while at most two flips are missing. Saturated detours need no padding. Other queried coordinates were simulated honestly. Hence every such completion is an existing prior member with exactly four errors, and replaying the policy on it follows the same transcript. At a losing leaf two different full-current identities share a transcript, either directly or by the volume argument, so at least one fixed world is misclassified. This also applies when the hard cap is guaranteed only on the prior: every simulated prefix completes inside it, so an eleventh read would already violate that guarantee.

For a randomized policy intersect only the $2250$ probability-one cap events. Almost every seed, including private output randomness, then gives a deterministic cap-ten policy on all prior worlds. Therefore

$$
 \frac1{2250}\sum_w\Pr_{\rm seed}(\mathrm{error\ on\ fixed}\ w)
 =\mathbb E_{\rm seed}\!\left[\frac1{2250}\sum_w\mathbf1_{\mathrm{error}(w,\mathrm{seed})}\right]\ge\frac1{2250}.
$$

Some fixed world has risk at least $1/2250$; its selection may depend on the policy law, never its realized seed. No correctness events are intersected. The exact-four construction proves both error-count conventions and concerns a hard cap, not expected queries.

For the whole ambient response set $G_p=\sum_{a=0}^{k-1}(-p\Delta_1)^a$. On the entire ambient edge module, $G_pA_p=A_pG_p=I-(-p\Delta_1)^k=I\bmod p^k$. A correct full response yields $i(z)$ by $G_p$, while current yields response by $A_p$, with no new query. Since these maps are inverse on the entire ambient module, both conversions preserve each correct/incorrect event. Thus the achievable risks coincide under the identical input-coordinate oracle, received word, prefix and seed. For cycles $x=i(z)$, $A_px-x=B_2(pB_2^{\mathsf T}x)$ on the same complex.

The original $H_1(X;\mathbb Z)=\mathbb Z/p^k[u]$ and original triangle chain $B_2F=p^ku$ give

$$
 \beta_{p^j}\big((H\bmod p^j)[F\bmod p^j]\big)=p^{k-j}H[u].
$$

The image of $[F\bmod p^j]$ has exact order $p^j$, so this output is equivalent to $H\bmod p^j$. C §63.1 supplies its ten-read upper policy on the entire prescribed fibre, and C §§55, 61 supply full-current/response cap eleven. These inherited policies with the lower bound prove the claimed error-range separation. Moreover all $2250$ worlds have the same original supported CSS label $i_*[z]=p^{k-1}H(z)[u]$, since their relative gains are $0$ or $\delta$ and $p^{k-1}\delta=0$. The quantitative obstruction lies inside one actual supported CSS class. This asserts no quantum recovery channel or correctability of the whole mask erasure.

## 68. Ten-read sources, exact replay and formalization scope

The new `repo-derived` ordinary-mathematics result is the fixed $2250$-world exact-four prior and its ten-read positive-error transfer. Geometry, normalization, integral lifting, the full-current structural game and eleven-read upper policy are credited to C §§55, 61; higher coefficient-Bockstein acquisition to C §63; the ninety-world bounded-error method and $1/90$ nine-read bound to D §65. The Omega Institute / CC-BY-4.0 and antecedent authorship are retained. No claim of literature-wide priority is made.

The supplied source is `smith/proof.txt`; its independent approval is section B of `one-read-and-smith-audit.txt`. The audit's named receipt defect was corrected by freezing `smith/replay.py` to ten reads and regenerating matching `smith/verification.json`: four pinned payloads verified, PASS. Proof, audit, frozen program and result hashes, and all four pinned payload identities at `68c58f89f8ff752eed829672d93f76b2945c5a8a`, are retained in [source-receipt.json](../../../replay/smith-hodge-ten-read-67/source-receipt.json). M, C and D are mathematical source dependencies. The fourth payload, the existing §65 `worlds.json`, is an antecedent research-reproduction fixture, not an input to the ten-read certificate or prior construction.

Run `python3 -I -B replay/smith-hodge-ten-read-67/replay.py` from the repository, or use its absolute path from any directory. The portable wrapper retains the frozen program verbatim and replaces only its full-source loading block with explicit receipt-only handling. It checks the compressed certificate and all mathematical fields against the corrected frozen result; it does not claim to load or authenticate the four source preimages. No manuscript snapshots are duplicated. The $187{,}903$-byte certificate (about $184$ KiB), SHA-256 `be03c7a1117c00f66f1d7e29dbbc7610c2cd2d64bcec4b167a9d389b2545df33`, expands only in memory. The standard-library checker reconstructs geometry, all $2250$ whole integer words, all node updates, coverage, volume inequalities and reachability; eight prime-power fixtures check $18{,}000$ modular words and the common supported CSS labels. It uses no solver, search, network or writes. Uniformity in all prime powers follows from the proof's injective physical alphabets and integral lifting, not fixture extrapolation. Ambient Hodge and coefficient-Bockstein transfers are symbolic arguments using the pinned original matrices and homology, not a numerical reconstruction of full ambient $B_2,F$.

The exact additional formalization target for [Requests #1067](https://github.com/the-omega-institute/trureturing-requests/issues/1067) is `shared-edge-theta-smith-readouts-continuation-ii`, locator `theorem/67.1`: every translated prescribed prefix; ten-current physical geometry; the policy-independent exact-four prior; certificate/volume induction with fresh-coordinate capacities; completion inside the fixed prior; finite intersection of cap events and integration over seeds; and whole ambient Hodge, actual coefficient-Bockstein and common supported CSS transfers. Search and reuse existing trureturing results before proving missing scope. Native atom IDs are provided by scoped ingestion and publication readback; no Lean/kernel or frozen coverage is claimed here.

The supplied independent approval is context-informed, not blind or model-diverse consensus. This rendering and portable source-loading adaptation add no further independent review or Pro judgment. The later weighted nine-read calculation remains a separate research checkpoint with review pending and is not included. No exact global minimax value, new zero-error theorem, sharp claim at $\varepsilon=1/2250$, unit-syndrome result, arbitrary-prefix optimum, other error budget, expected-query result, general absolute zero-test bound, new spectral-sequence differential or quantum recovery theorem is asserted.

## 追加锚（本行以下为增补区）
