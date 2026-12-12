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

## 69. Exact physical erasure reliability

**theorem 69.1 (exact physical erasure reliability).** On the same 94-edge mask, for clean replies modulo $2^k$ with $k\ge3$, the retained coordinates determine $\beta_4$ and leave $\beta_8$ ambiguous exactly when the contracted erased graph has one of the two specified patterns. Every such erasure is correctable for the actual CSS code at all dimensions $2^a$. Under independent physical erasures the exact separation probability is $2\theta^{29}(1-\theta^4)^7(1-\theta^5)^7(1-\theta)^2$. The proof gives the full reliability functions and their strict comparisons in the stated coefficient regimes.

Proof. The argument retains the original physical model and the quantified bounds below.

```text
EXACT ERASURE RELIABILITY AND A TWO-PATTERN BETA_4 / BETA_8 SEPARATION
12 December 2026. Ordinary finite mathematics with exact replay.

0. Exact source, antecedents, and the object being retained

All shared Theory reads used `git show` at the exact immutable commit
8a6bc2931828defef1987185b4e2f15b878c2f7f, in the read-only checkout
/Users/macstudio/omega/trureturing-source-theories. No repository files
were written. The exact source paths, with SHA-256 of their full bytes, are:

M = docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md
    474937a9343222180168a826ffcc479e86db0c1050de3de7e0723675a7a30717
C = docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_I.md
    5f5bb5ddfad7991a1a16fde6fb14ba6f318c7439edd79db64f496cc4a0c90aa4
D = docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_II.md
    968db9b942e32e227b9b8b410d76617c2cc61ed15fa7e3654f7bcef455324c34
O = docs/develop/theory/SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md
    99e17f4d4d24c9aa7b60b27b522335aa4ceed1538c6d49e5e12bd2ed44cc08e5

These are repository-derived antecedents, credited to The Omega Institute
and the source authors under their retained CC-BY-4.0 attribution. Their
prior proofs and finite certificates are not new results of this attempt.

Latest-result check: C §§57,59 already settle unrestricted four-substitution
full-current recovery, C §§61,63 give supported-label/higher-coefficient
acquisition on the nonconserved prefix, and D §§65,67 give fixed-world
randomized-risk obstructions (including 1/2250 at ten additional reads).
They are not replaced or reproved here. O §30 already distinguishes scalar
connection heat from oriented class recovery. This result instead gives an
exact loss-channel probability and a complete physical erasure pattern
classification, without changing a connection or introducing heat queries.
No independent-erasure reliability calculation of the following kind was
found in the four pinned volumes.

The specific ambient X used below is M §30.2's actual scalar realization of
M Theorem 15.1, at n=p^k and c=p^(k-1), with its original integer simplicial
matrices B_1,B_2. Its literal mask G is the 94-edge stretch-four bare theta,
not an independent-row code, a saturated lattice, or a new realization.
The retained same-object antecedents are:

  H_1(X;Z)=Z/p^k[u],     i_*[z]=p^(k-1) H(z)[u],
  H(z)=sum_e(U_e+Q_e),   B_1 B_2=0.                       (0.1)

The generator u is represented off G. M Proposition 30.2 proves that at
edge-qudit dimension p^a the whole mask has trivial supported logical-X
quotient; its supported logical-Z labels are H mod p when a>=k, and zero
when a<k. M Theorem 34.1 gives the precise subset-erasure criterion. We also
prove the needed specialization below, checking both Pauli types.
M Theorem 39.1 gives the original full ambient modular Hodge response.
C §63 gives, for a chain F of ORIGINAL triangles with B_2 F=p^k u, the actual
coefficient connecting-map target

  beta_(p^j)((H(z) mod p^j)[F mod p^j])=p^(k-j)H(z)[u],
                    1<=j<=k.                            (0.2)

This is an ordinary coefficient connecting map, not a newly identified
spectral-sequence differential. We do not identify X with some other
ambient triangulation appearing in O: its p-power/CSS and conductor results
are antecedent context, and no cross-complex identity is required here.
All geometry, face relations, off-mask outputs, connection, and conductances
of the chosen X remain fixed.

1. The new theorem

Fix p=2, k>=3, and clean coordinate replies modulo 2^k. Fix ANY erased
subset E of the original 94 mask edges. Protect every ambient edge outside
G. The erasure flags are known; read each retained original segment or
vertical once. These are at most 94 primitive physical-coordinate queries,
with no aggregate path, Wilson, Bockstein, or response-vector oracle. This
is the zero-substitution specialization of the original coordinate model.
The integral input and E are fixed before any private seed. No assertion
below supplies robustness against additional substitutions.

Write D_r(E), for r|2^k, for the following uniform property: the honest
retained-coordinate transcript determines H(z) mod r for every integral
mask circulation z. By (0.2), D_(2^j) is exactly the property of determining
the actual beta_(2^j) output on X. Write K(E) for uniform recovery of the
full mask residue current, or equivalently the entire original ambient
response A_2 i(z), where A_2=I+2(B_1^T B_1+B_2 B_2^T).

For a physical path, call it COMPLETE if all its segments lie in E.
Keep all four original verticals separately. The contracted erased graph
has upper/lower copies of a,b,c,d and just those twenty complete paths
and those erased verticals. This graph is only a loss-pattern computation;
it is not a new CSS object or a new query coordinate.

THEOREM 1 (exact two-pattern separation). D_4(E) holds and D_8(E) fails
if and only if that contracted erased graph is exactly one of

 C_1 = {P_ab,L_ab,Q_ac,U_cb,U_ad,Q_db,V_c,V_d},
 C_2 = {P_ab,L_ab,U_ac,Q_cb,Q_ad,U_db,V_c,V_d}.             (1.1)

Thus the displayed six paths must be complete, the other fourteen paths
must each have at least one retained segment, V_c,V_d are erased, and
V_a,V_b are retained. Partial erasures on those other paths are allowed.
Each E satisfying this condition is an exactly correctable erasure for the
ACTUAL whole CSS code on X at EVERY edge-qudit dimension 2^a, a>=1.
Nevertheless K(E) fails, even when all retained coordinates are read
honestly. For every legal retained current transcript, the beta_4 target
is determined and the beta_8 target and full response are ambiguous.
The minimum such E has 29 edges, and exactly two size-29 sets attain it.
There are exactly 2*465^7 = 9,401,576,103,243,281,250 such physical E in total.

If each of the 94 physical mask edges is erased independently with
probability theta, the exact probability of this event is

  Pr[D_4 and not D_8]
     = 2 theta^29 (1-theta^4)^7 (1-theta^5)^7 (1-theta)^2.  (1.2)

It is positive for every 0<theta<1. At theta=1/2 it equals

  4700788051621640625 / 9903520314283042199192993792
     = approximately 4.746582934597585e-10.                (1.3)

The small probability is exact; it is not claimed to be a typical loss
mechanism. The same finite geometry also gives substantially larger
CSS-versus-current separations in Theorem 2 below.

2. Fixed-support algebra, with quantifiers preserved

For any reply modulus d>=2 and divisor r>1 of d, D_r(E) is equivalent to

  every simple circuit of G contained in E has H(C)=0 mod r. (2.1)

Indeed differences of compatible residue currents are exactly circulations
over Z/d supported on E. In that nonzero support choose a spanning forest.
Subtract its fundamental circuits, multiplied by the coefficients on the
non-tree edges. The remainder vanishes by leaf elimination. This uses no
field division and works for nonunits. Every fundamental circuit is a
simple circuit supported on E. If each has gain zero mod r, so does every
difference, proving uniform determinacy. Conversely a simple circuit of
nonzero gain is itself an integral current with coefficients +/-1, and is
indistinguishable from zero on all retained edges. Adding it to ANY input
preserves its retained transcript and changes the target. Thus failure is
not just for a selected baseline. This is M Theorem 32.1 at radius zero.
The target's zero test has the same uniform determinacy condition.

Similarly K(E) holds exactly when the erased subgraph is a forest. A forest
supports no nonzero residue circulation by leaf elimination. Any simple
circuit supplies a unit integral ambiguity over every d>=2. All residue
currents in these arguments lift integrally on the original mask: lift the
two source branch totals x,y, set T=(-x-y,x,x,y,y), lift U,P,L, and set
Q=T-U-P-L and V=-D(U+P) over Z. There is no loss of the integral-input
quantifier.

The full original response gives precisely the same determination event:

  A_p^(-1)=sum_(ell=0)^(k-1) (-p Delta_1)^ell mod p^k,
  Delta_1=B_1^T B_1+B_2 B_2^T.                            (2.2)

Multiplying gives I-(-p Delta_1)^k=I in both orders. Thus current and full
response are inverse output postprocessings on the same original ambient
module, including off-mask outputs, without another query. No scalar heat
operator is substituted for A_p.

A physical simple circuit cannot enter a private path and stop internally:
all those internal vertices have degree two. It therefore uses a complete
path or none of it. A partial path contributes only trees to the erased
graph. Consequently all simple circuits, their integer gains, and both
criteria above are preserved exactly by the 24-edge contracted graph.
The four shared verticals stay SINGLE edges throughout this argument.

3. The finite graph lemma and its complete replay

Index upper vertices by (a,b,c,d)=(0,1,2,3), lower by (4,5,6,7).
For each oriented row ab,ac,cb,ad,db, the effective edges are

  U: upper tail -> upper head, gain 1, physical length 4;
  P: upper tail -> upper head, gain 0, physical length 5;
  L: lower tail -> lower head, gain 0, physical length 4;
  Q: lower tail -> lower head, gain 1, physical length 5.

The vertical at each source vertex goes lower -> upper, gain 0, length 1.
This specifies all 24 edges, including distinct parallel choices. Expanding
their paths gives exactly 78 vertices and 94 edges.

FINITE LEMMA. This effective graph has 1,566 distinct unoriented simple
circuits, including the two-edge parallel circuits. Their absolute integer
gains are in {0,1,2,3,4}. The only gain-four circuits are C_1,C_2 of (1.1).
The minimum physical lengths and numbers at that minimum are

 abs gain                 0    1    2    3    4
 minimum physical length 11    9   13   24   29
 number at that minimum  10   10    2    8    2.           (3.1)

Moreover neither C_i admits any extra effective edge while remaining
balanced modulo four. A complete finite proof is supplied by
separation_replay.py. It enumerates, for each size 2,...,8, every ordering
(s,v_1,...,v_(ell-1),s) of distinct internal vertices all greater than the
least vertex s. For each consecutive pair it enumerates all actual parallel
edge choices, rejects an edge used twice, and records the edge set with its
physical length and absolute signed gain. Every simple circuit appears in
this enumeration (start it at its least vertex), and every recorded edge
set is a simple circuit. Reversal gives the same absolute gain and length,
which is checked before deduplication. Thus this is an exhaustive finite
proof, not a search-success or solver flag. The code is short, uses only
standard-library finite loops and integer arithmetic, and also checks the
following maximality certificate independently of circuit counts.

For C_2, the eight vertex potentials modulo four are

  (0,0,1,3,2,2,1,3);

for C_1 they are

  (0,0,3,1,2,2,3,1).

For each potential assignment, the effective edges satisfying
potential(head)-potential(tail)=gain mod 4 are EXACTLY the eight edges of
that C_i. The checker evaluates this assertion on all 24 edges. Each C_i
spans all eight vertices, so any balanced mod-four supergraph would have
these same potentials up to a common additive constant. No extra edge is
possible. Both circuits have three paths of length four, three of length
five and two verticals. Their expanded coefficients +/-1 give an actual
integral circulation of gain +/-4, with its forced shared verticals.

Now suppose D_4 but not D_8. By (2.1) and the finite lemma there is a simple
circuit whose gain is divisible by four but not eight, so its absolute gain
is four. It is one of C_1,C_2. Maximality forces the entire contracted erased
graph to equal it. Conversely either such graph has only its one simple
circuit, of gain +/-4, so is balanced modulo four and unbalanced modulo
eight. This proves the complete fixed-support classification.

Each C_i forces 3*4+3*5+2=29 erased segments. The other seven length-four
paths have 2^4-1 choices of incomplete erased subsets each; the other seven
length-five paths have 2^5-1 each. V_a,V_b cannot be erased. Hence each
pattern represents 15^7*31^7=465^7 physical erased sets. The two pattern
events are disjoint. Independence on the literal physical edges gives
(1.2), since a complete length-ell path has probability theta^ell and an
incomplete one has probability 1-theta^ell. The exact fraction (1.3) follows
by substituting theta=1/2. This proves all counting claims.

4. Actual CSS recovery and actual Bockstein separation

Place 2^a-level qudits on the original edges of X, with vertex X checks and
original signed triangle-boundary Z checks. They commute by B_1B_2=0.
Generalized Weyl operators span the erased operator algebra for every a.
An erased Pauli failing to commute with a check compresses to zero on the
code, by its nontrivial commutation phase. For centralizers, its Z component
is a residue graph cycle supported on E. If a<k, (0.1) already kills EVERY
mask class. If a>=k, its class is zero exactly when its gain is zero modulo
two, by M Proposition 30.2. D_4 implies D_2, so every such class is zero.
Its X component is an ambient cocycle supported in E subset G. It evaluates
to zero on the disjoint survivor u. Because u generates H_1(X;Z), its class
in Hom(H_1(X;Z),Z/2^a) is zero, so it is an ambient vertex coboundary. Thus
BOTH supported logical quotients vanish, and every erased operator has
scalar code compression. This proves exact erasure recovery for the whole
code, rather than just recovery of a homology label.

For completeness it gives a finite physical recovery prescription. Let
V:C^g -> H_E tensor H_R be an encoding isometry for this original CSS code,
where g=gcd(2^k,2^a). Set E_b=(<b| tensor I_R)V. Scalar compression gives
E_b^* E_c=lambda_bc I_g, with lambda positive and trace one. Diagonalize
lambda unitarily, obtaining Kraus operators F_mu with
F_mu^*F_nu=lambda_mu delta_(mu,nu) I_g. On positive eigenvalues put
W_mu=F_mu/sqrt(lambda_mu) and Pi=sum W_mu W_mu^*. The W_mu are orthogonal
isometries. For any fixed physical code density matrix tau, the map

 R_E(sigma)=sum_mu V W_mu^* sigma W_mu V^*
                 +Tr((I_R-Pi)sigma) tau                 (4.1)

is completely positive and trace preserving. On erased encoded states it
gives (sum lambda_mu)V rho V^*=V rho V^*. This is M Proposition 30.3's
finite Gram-matrix construction applied to this E. It adds no simplex and
makes no efficiency claim. It uses the actual code projector, not a
stand-in field presentation.

On the other hand, let z_i be the expanded integral C_i current. Then
H(z_i)=+/-4. The two original inputs z and z+z_i have identical retained
transcripts but different full residue currents, so K(E) fails. Their
original supported CSS labels agree, whereas (0.2) gives

 beta_4 difference = 2^(k-2)(+/-4)[u] = 0,
 beta_8 difference = 2^(k-3)(+/-4)[u] = 2^(k-1)[u] != 0.

The last element has exact order two. These are classes on the SAME X,
with an actual chain of its original triangles satisfying B_2F=2^k u.
The code recovery, full-vector obstruction and coefficient separation
therefore concern one actual object and one primitive input oracle.
This finishes the proof of Theorem 1.

5. The full exact finite reliability theorem

THEOREM 2. Keep the same physical mask, let d>=2 and r>1 divide d. For a
static independent erasure with parameter theta, let R_r(theta)=Pr[D_r(E)]
and R_cur(theta)=Pr[K(E)]. For r>=5 all R_r coincide; call this function
R_int. At prime-power replies d=p^k, 1<=j<=k, the same R_(p^j) is the exact
uniform-recovery probability for (0.2). For the actual CSS code at edge
qudit dimension p^a, the exact erasure-correction probability is

  1,                 a<k;
  R_p(theta),        a>=k.                              (5.1)

These are whole-code quantum erasure probabilities, not probabilities of
identifying an unknown quantum state from classical coordinate replies.
The entire original ambient modular Hodge-response probability is R_cur.
For every 0<theta<1 there are strict inequalities

  R_2 > R_4 > R_int > R_cur,       R_3 > R_int.           (5.2)

The following exact positive differences specify their first terms:

  R_int - R_cur = 10 theta^11 + O(theta^12),
  R_2 - R_4     =  2 theta^13 + O(theta^14),
  R_3 - R_int   =  8 theta^24 + O(theta^25),
  R_4 - R_int   =  2 theta^29(1-theta^4)^7
                              (1-theta^5)^7(1-theta)^2. (5.3)

An exact finite expression for ALL these functions, not just an asymptotic,
is as follows. For an effective erased subgraph F, let h(F) be the gcd of
the signed integer gains of a fundamental circuit basis, with gcd of zero
values (including no circuits) equal to zero. Let a,b,v count its selected
length-four, length-five and vertical edges. Define

 N_h(a,b,v) = #{F: h(F)=h and these counts are a,b,v},
 W_h(theta) = sum_(a,b,v) N_h(a,b,v) theta^(4a+5b+v)
          (1-theta^4)^(10-a)(1-theta^5)^(10-b)(1-theta)^(4-v).
                                                               (5.4)

Only h=0,2,3,4 can contribute to a nonconstant recoverable target. The full
expression is

  R_int=W_0,   R_2=W_0+W_2+W_4,
  R_3=W_0+W_3, R_4=W_0+W_4.                             (5.5)

For R_cur use the same sum with N replaced by the number of FORESTS at
(a,b,v). The complete coefficient tables, and also the counts of correctable
physical erased sets of each cardinality 0,...,94, are in erasure-result.json.
Its field `integer` denotes R_int. The raw N_2,N_3,N_4 tables are respectively
`r2-r4`, `r3-integer`, and `r4-integer`; `integer` is N_0. Therefore these
finite table outputs completely specify (5.4) without numerical fitting.

The independently reproducible effective subset totals are

 h=0: 261686; h=2: 61368; h=3: 184; h=4: 2;
 forests (a subset of h=0): 112064.

All remaining 16453976 of the 2^24 effective subsets have h=1. These totals
are not physical erasure probabilities: (5.4) supplies the required path
weights. For example at theta=1/2 the exact physical probabilities are

 R_cur = 298985236375982577232078125 / 309485009821345068724781056
       ~= 0.9660734022257697;
 R_int = 9627171660192001771019638395 / 9903520314283042199192993792
       ~= 0.9720959168738731;
 R_2   = 1204102302797944992678491685 / 1237940039285380274899124224
       ~= 0.9726660941454252;
 R_3   = 9627173699962996871359363395 / 9903520314283042199192993792
       ~= 0.9720961228381091;
 R_4   = 2406792916223197455660319755 / 2475880078570760549798248448
       ~= 0.9720959173485314.

Proof of Theorem 2. The subgroup of Z formed by cycle gains in F is exactly
h(F)Z, since a spanning forest's fundamental circuits form an integral basis.
All cycles have gain zero modulo r precisely when r divides h(F). By the
finite lemma every nonzero simple circuit gain has absolute value at most
four. Thus positive h is in {1,2,3,4}, giving (5.5) and R_r=R_int for r>=5.
The h=1 branches cannot contribute for any r>1. The support proofs of §2
and §4 establish the current, response, and CSS interpretations, with
p replacing two in the latter. The events defining R_int are contained in
those for R_4 and R_3, and those for R_4 are contained in those for R_2.
A simple gain-zero circuit separates R_int from forests; simple gain-two,
gain-three, and gain-four circuits separate the other indicated pairs.
Each exact erased support has positive probability when 0<theta<1, so
all inequalities in (5.2) are strict. The minimal witnesses in (3.1) give
the leading terms (5.3): at minimum physical size there are precisely the
listed simple circuits; a graph with a nonzero cycle subgroup contains a
simple circuit of a permitted nonzero gain. Formula for W_4 is already
Theorem 1. Finally the independent path events have exactly the weights in
(5.4), which proves the full expression for all theta in [0,1]. QED.

6. Replay algorithms and exact evidence boundary

Run in this directory, without dependencies or network:

  python3 -I -B separation_replay.py
  python3 -I -B erasure_replay.py

The first performs the entire small finite lemma, verifies all-24-edge
maximality of both gain-four circuits, and proves the count/fraction in
Theorem 1. It writes nothing. It uses a vertex-permutation enumeration,
separate from the second script's recursive edge-walk circuit enumeration.

The second enumerates effective erased subsets with a rollback integer
potential union/find. For an edge u->v of gain g, if their roots differ,
it joins the components with potential offset g+potential(u)-potential(v).
If the roots agree, it updates h to gcd(h,g+potential(u)-potential(v)).
These are exactly the signed gains of a fundamental circuit basis. The
include/omit recursion covers every subset once. A branch with h=1 is
pruned because later gcd operations cannot make it divisible by any r>1,
and it is already cyclic. Every surviving terminal contributes to the
appropriate (a,b,v) tables; a separate cyclic flag gives the forest table.
This is a complete induction on 24 binary choices. It visits 756737 nodes.

For physical cardinality coefficients, a complete path contributes x^ell,
and an incomplete path contributes (1+x)^ell-x^ell. For each table entry
(a,b,v) it therefore adds

 N(a,b,v) x^(4a+5b+v)
  ((1+x)^4-x^4)^(10-a) ((1+x)^5-x^5)^(10-b).            (6.1)

Thus coefficient e counts exactly the recoverable physical erased sets of
size e, not a bound. All coefficients are checked between zero and C(94,e).
The result gives each reliability as sum_e c_e theta^e(1-theta)^(94-e).
At theta=1/2 it is sum c_e / 2^94, computed as an exact fraction. The script
also checks 221820 fixtures by a direct component-potential traversal
against independently enumerated circuit obstruction predicates for
p=2,3,5,7 on every effective subset of size at most five. This finite
cross-check supplements, rather than substitutes for, the all-subset
recursion and the proof of its invariant.

Observed replay: separation_replay.py PASS; erasure_replay.py PASS in
18.296 seconds. All math used exact integers/Fractions; no floating-point
inequality is an input to a theorem. Approximate decimal displays above
are only for readability. This is not a Lean/kernel proof, external
referee approval, literature-wide priority claim, or official acceptance.
No full numeric B_2/F reconstruction was performed; their original-object
properties are the explicitly pinned antecedents (0.1),(0.2). The new
finite geometry, erasure classification, exact probabilities and tables
are proved here. The theorem concerns clean retained classical coordinates
and the actual quantum erasure channel. It asserts no improvement of
four-substitution query caps, randomized minimax risks, arbitrary-port heat
recovery, or correction of extra unknown quantum errors. All query budgets
refer to original edges and are at most 94; no aggregate readout is silently
charged as one edge query.

Only this own research directory and the explicitly required worker-artifact
attempt directory were written. No repository mutation, worktree, Lean,
Oracle, external dispatch, or sub-agent was used. Persistent proof, source
snapshots and replay evidence are retained as deliverables. No worktree or
other temporary build/download material was created; incidental Python
bytecode is removed at closeout.
```

$\square$

## 70. Provenance and scope

Exact erasure reliability separates the two primary Bockstein layers, the ambient modular response, and the whole CSS code on the original positive-loss patterns.

The result uses clean retained coordinates and the original static erasure flags.

The proof and independent audit SHA-256 digests are `7a4d1647998efdc5d750158e098cdf77c1ac04149195bd9bae12281aa64aa11e` and `d029eb07d10cc84ad66caefe214adaf5c938b9f9488c38fcd766af48993792b1`.


## 71. Exact standalone replay

Save each code listing under its stated filename and run it with Python 3. Both listings use the standard library.

### separation_replay.py

```python
#!/usr/bin/env python3
"""Small independent finite proof of the two-pattern precision separation.
Run: python3 -I -B separation_replay.py. No solver, dependencies, writes, or network.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product

ROWS=((0,1),(0,2),(2,1),(0,3),(3,1))
NAMES=('ab','ac','cb','ad','db')
edges=[]; names=[]
for row,(u,v) in zip(NAMES,ROWS):
    for typ,tail,head,g,length in (
        ('U',u,v,1,4),('P',u,v,0,5),
        ('L',u+4,v+4,0,4),('Q',u+4,v+4,1,5)):
        edges.append((tail,head,g,length));names.append(typ+'_'+row)
for v,name in enumerate('abcd'):
    edges.append((v+4,v,0,1));names.append('V_'+name)
assert len(edges)==24 and sum(e[3] for e in edges)==94
adj={}
for i,(u,v,g,_) in enumerate(edges):
    adj.setdefault((u,v),[]).append((i,g))
    adj.setdefault((v,u),[]).append((i,-g))

# Enumerate vertex orders (rather than the long replay's recursive edge walk).
# The least vertex starts each order; parallel-edge choices remain distinct.
circuits={}
for size in range(2,9):
    for s in range(8):
        for middle in permutations(range(s+1,8),size-1):
            order=(s,)+middle+(s,)
            steps=[adj.get((u,v),()) for u,v in zip(order,order[1:])]
            if any(not step for step in steps):continue
            for choice in product(*steps):
                ids=tuple(i for i,g in choice)
                if len(set(ids))<size:continue
                key=frozenset(ids)
                record=(sum(edges[i][3] for i in ids),abs(sum(g for i,g in choice)))
                assert key not in circuits or circuits[key]==record
                circuits[key]=record
assert len(circuits)==1566
assert set(g for length,g in circuits.values())==set(range(5))
minima={}
for gain in range(5):
    length=min(length for length,g in circuits.values() if g==gain)
    count=sum(g==gain and length==l for l,g in circuits.values())
    minima[gain]=(length,count)
assert minima=={0:(11,10),1:(9,10),2:(13,2),3:(24,8),4:(29,2)}
expected={frozenset((1,2,7,8,12,19,22,23)),
          frozenset((1,2,4,11,15,16,22,23))}
actual={ids for ids,(length,gain) in circuits.items() if gain==4}
assert actual==expected

for ids in sorted(actual,key=lambda z:sorted(z)):
    # A spanning connected gain-four cycle fixes vertex potentials modulo four.
    potential={0:0};todo=[0]
    while todo:
        u=todo.pop()
        for (a,b),choices in adj.items():
            if a!=u:continue
            for i,g in choices:
                if i not in ids:continue
                want=(potential[u]+g)%4
                if b not in potential:potential[b]=want;todo.append(b)
                else:assert potential[b]==want
    assert len(potential)==8
    allowed={i for i,(u,v,g,length) in enumerate(edges)
             if (potential[v]-potential[u]-g)%4==0}
    assert allowed==ids  # no extra effective erased edge preserves mod-4 balance
    # Actual integral circulation, including the two shared verticals.
    # Find a traversal and check its signed 94-coordinate expansion.
    circ_adj={}
    for i in ids:
        u,v,g,length=edges[i]
        circ_adj.setdefault(u,[]).append((v,i,1))
        circ_adj.setdefault(v,[]).append((u,i,-1))
    u=0;used=set();coeff={};gain=0
    while len(used)<len(ids):
        v,i,sign=next(z for z in circ_adj[u] if z[1] not in used)
        coeff[i]=sign;used.add(i);gain+=sign*edges[i][2];u=v
    assert u==0 and abs(gain)==4
    boundary=[0]*8
    for i,sign in coeff.items():
        u,v,_,_=edges[i];boundary[u]-=sign;boundary[v]+=sign
    assert boundary==[0]*8
    assert Counter(edges[i][3] for i in ids)=={4:3,5:3,1:2}
    print('gain-four circuit:',','.join(names[i] for i in sorted(ids)),
          'potentials_mod4=',[potential[v] for v in range(8)])

# Exactly the complete paths above, every other path incomplete, V_a,V_b retained.
count=2*(2**4-1)**7*(2**5-1)**7
probability=Fraction(count,2**94)
assert count==9401576103243281250
assert probability==Fraction(4700788051621640625,9903520314283042199192993792)
print('circuits =',len(circuits),'gain_minima =',minima)
print('exact_erasure_sets =',count,'half_erasure_probability =',str(probability))
print('PASS: full finite circuit classification and the exact two-pattern theorem')
```

### erasure_replay.py

```python
#!/usr/bin/env python3
"""Exact finite replay on the original 94-edge mask; standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import hashlib, json, time

PIN = '8a6bc2931828defef1987185b4e2f15b878c2f7f'
ROWS = ((0,1),(0,2),(2,1),(0,3),(3,1))  # ab, ac, cb, ad, db
# effective edge = tail, head, integer gain, physical length, type (4,5,vertical)
EDGES = []
for u,v in ROWS:
    EDGES += [(u,v,1,4,0),(u,v,0,5,1),
              (u+4,v+4,0,4,0),(u+4,v+4,1,5,1)]
EDGES += [(v+4,v,0,1,2) for v in range(4)]
assert len(EDGES)==24 and sum(e[3] for e in EDGES)==94


def cycles():
    adj=[[] for _ in range(8)]
    for i,(u,v,g,_,_) in enumerate(EDGES):
        adj[u].append((v,i,g)); adj[v].append((u,i,-g))
    found={}
    def walk(start,u,seen,ids,gain):
        for v,i,g in adj[u]:
            if i in ids: continue
            if v==start and len(ids)>=1:
                mask=sum(1<<j for j in ids+(i,))
                val=(sum(EDGES[j][3] for j in ids+(i,)), abs(gain+g))
                assert mask not in found or found[mask]==val
                found[mask]=val
            elif v>start and not (seen>>v)&1:
                walk(start,v,seen|(1<<v),ids+(i,),gain+g)
    for s in range(8): walk(s,s,1<<s,(),0)
    return found


def enumerate_histogram():
    # Rollback union/find stores integer potential(vertex)-potential(parent).
    # h is gcd of all cycle gains; cyclic records whether ANY cycle exists.
    parent=list(range(8)); size=[1]*8; potential=[0]*8
    hist=Counter(); forest=Counter(); visited=0
    def find(x):
        z=0
        while x!=parent[x]: z+=potential[x]; x=parent[x]
        return x,z
    def visit(i,a,b,v,h,cyclic):
        nonlocal visited
        visited+=1
        if i==24:
            hist[h,a,b,v]+=1
            if not cyclic: forest[a,b,v]+=1
            return
        visit(i+1,a,b,v,h,cyclic)
        u,w,g,_,kind=EDGES[i]
        ru,du=find(u); rw,dw=find(w)
        aa,bb,vv=a+(kind==0),b+(kind==1),v+(kind==2)
        if ru==rw:
            hh=gcd(h,g+du-dw)
            if hh!=1: visit(i+1,aa,bb,vv,hh,True)
            return
        delta=g+du-dw
        if size[ru]<size[rw]: ru,rw=rw,ru; delta=-delta
        oldsize=size[ru]
        parent[rw]=ru; potential[rw]=delta; size[ru]+=size[rw]
        visit(i+1,aa,bb,vv,h,cyclic)
        parent[rw]=rw; potential[rw]=0; size[ru]=oldsize
    visit(0,0,0,0,0,False)
    return hist,forest,visited


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


def add_shift(dest,src,shift,scale):
    for i,x in enumerate(src): dest[i+shift]+=scale*x


@lru_cache(None)
def incomplete(length,count):
    # ((1+x)^length - x^length)^count
    p=[comb(length,i) for i in range(length)]
    out=[1]
    for _ in range(count): out=mul(out,p)
    return out


def cardinality_coefficients(hist):
    # coefficient e is number of correctable erased edge sets of size e.
    out=[0]*95
    for (a,b,v),n in hist.items():
        p=mul(incomplete(4,10-a),incomplete(5,10-b))
        # absent verticals must not be erased and contribute 1.
        add_shift(out,p,4*a+5*b+v,n)
    assert all(0<=n<=comb(94,e) for e,n in enumerate(out))
    return out


def direct_check(selected,p):
    # Independent traversal-based gain consistency, no DSU.
    adj=[[] for _ in range(8)]
    for i in selected:
        u,v,g,_,_=EDGES[i]
        adj[u].append((v,g));adj[v].append((u,-g))
    label={}; cyc=False
    for s in range(8):
        if s in label: continue
        label[s]=0; todo=[s]
        while todo:
            u=todo.pop()
            for v,g in adj[u]:
                if v not in label: label[v]=label[u]+g;todo.append(v)
                elif (label[v]-label[u]-g) % p: return False
    return True


def main():
    start=time.monotonic()
    cs=cycles(); census=Counter(cs.values())
    gains=sorted({g for _,g in cs.values()})
    hist,forest,visited=enumerate_histogram()
    by_gcd=Counter()
    for (h,a,b,v),n in hist.items():by_gcd[h]+=n
    classes={'integer':lambda h:h==0,'r2':lambda h:h%2==0,
             'r3':lambda h:h%3==0,'r4':lambda h:h%4==0}
    tables={name:Counter() for name in classes}
    for (h,a,b,v),n in hist.items():
        for name,test in classes.items():
            if test(h): tables[name][a,b,v]+=n
    coeff={name:cardinality_coefficients(t) for name,t in tables.items()}
    coeff['current']=cardinality_coefficients(forest)
    # Physical construction check, independent graph representation.
    physical=[];nextv=8
    for u,v,g,length,kind in EDGES:
        vs=[u]+list(range(nextv,nextv+length-1))+[v]
        nextv+=length-1
        physical.extend((vs[i],vs[i+1],g if i==0 else 0) for i in range(length))
    assert nextv==78 and len(physical)==94
    # Exhaustive all effective subsets of up to 5 edges, direct consistency
    # versus the independently enumerated simple-cycle obstruction.
    checked=0
    for size in range(6):
        for selected in combinations(range(24),size):
            mask=sum(1<<i for i in selected)
            for p in (2,3,5,7):
                forbidden=any((mask&c)==c and g%p for c,(_,g) in cs.items())
                assert direct_check(selected,p)==(not forbidden)
                checked+=1
    assert max(gains)<5
    assert sorted(by_gcd)==[0,2,3,4]
    for name in ('integer','r2','r3','r4','current'):
        assert coeff[name][:9]==[comb(94,e) for e in range(9)]
    for name in ('integer','r2','r3','r4'):
        assert all(a>=b for a,b in zip(coeff[name],coeff['current']))
    result={
      'pin':PIN,'physical_vertices':nextv,'physical_edges':len(physical),
      'effective_edges':len(EDGES),'simple_circuits':len(cs),
      'simple_circuit_absolute_gains':gains,
      'cycle_census':[{'length':l,'abs_gain':g,'count':n} for (l,g),n in sorted(census.items())],
      'subset_gcd_counts':dict(sorted(by_gcd.items())),
      'forest_effective_subsets':sum(forest.values()),'dfs_nodes':visited,
      'independent_fixture_checks':checked,
      'cardinality_counts':coeff,
      'half_erasure_success':{n:str(Fraction(sum(c),2**94)) for n,c in coeff.items()},
      'effective_histograms':{n:[[*k,v] for k,v in sorted(t.items())] for n,t in tables.items()},
      'forest_histogram':[[*k,v] for k,v in sorted(forest.items())],
      'seconds':round(time.monotonic()-start,3)}
    Path('erasure-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['cardinality_counts','effective_histograms','forest_histogram','cycle_census']},indent=2))
    print('leading_failures', {n:[comb(94,e)-c[e] for e in range(9,14)] for n,c in coeff.items()})
    print('leading_gaps', {n:[c[e]-coeff['current'][e] for e in range(9,15)] for n,c in coeff.items() if n!='current'})

if __name__=='__main__':main()
```

## 追加锚（本行以下为增补区）

## 72. Exact supplementary readouts on the two gain-four physical fibres

**theorem 72.1 (clean-fibre minimax under four static substitutions).** On either gain-four mask with a certified-clean retained transcript, the exact minimax curve at extra hard caps $h=1,\dots,29$ is the four-error hypergeometric majority risk. The sharp zero-error additional cap is nine, or one for certified-clean supplementary readings. This determines higher Bockstein, full gain, full current and ambient Hodge response on the same physical fibre.

Proof.

```text
EXACT PHYSICAL SUPPLEMENTS ON THE TWO GAIN-FOUR ERASURE FIBRES
12 December 2026. Ordinary mathematics and a finite integer certificate.

Result in brief. On each of the two original 29-edge gain-four circuits,
the clean-retained-coordinate fibre is exactly a one-parameter repetition
experiment on 29 DISTINCT original coordinates. With four static
substitutions, its exact private-randomized minimax error at additional
hard caps h=0,...,9 for beta_8 is

  1/2, 4/29, 4/29, 11/261, 11/261, 35/3393, 35/3393,
  5/3393, 5/3393, 0.                                      (A)

It stays zero for larger caps. The same values for h>=1 hold for every
nonconstant higher coefficient-Bockstein target, full gain, full current,
and the entire original modular Hodge response on these fibres. One
certified-clean original cycle edge is necessary and sufficient without
substitutions; nine fresh cycle edges are necessary and sufficient with
four. Adaptivity does not improve (A). This is a conditional supplementary
observation theorem on the original graph, NOT a global minimax solution
for arbitrary corrupted prefixes. A four-error counterexample below proves
why the word 'clean' cannot be dropped. Actual ambient abelian Wilson data
and supported CSS labels do not supply the missing coefficient.

1. Stable sources, authorship, and the previous scopes

All repository payloads were read by read-only `git show` from
/Users/macstudio/omega/trureturing-source-theories at the single pin

  64a3bf182934ba0ba41462e7a3361569f859be33.

Full payload SHA-256 hashes and local snapshots are in source-receipt.json.
The mathematical sources used here are:

M: docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md
   SHA-256 474937a9343222180168a826ffcc479e86db0c1050de3de7e0723675a7a30717
C: docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_I.md
   SHA-256 5f5bb5ddfad7991a1a16fde6fb14ba6f318c7439edd79db64f496cc4a0c90aa4
D: docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_II.md
   SHA-256 9c864a186486bf321b49579be5092a431a6fae1b7235d92fd5d23208b420dc18
O: docs/develop/theory/SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md
   SHA-256 99e17f4d4d24c9aa7b60b27b522335aa4ceed1538c6d49e5e12bd2ed44cc08e5

M's provenance credits the December 1 shared-edge-smith-proof, the earlier
mask-vertex-cover-arbitrary-errors construction, and
masked-integral-css-holonomy-20261123. The four-error causal witnesses and
local certificates are credited there to mask-adaptive-four-errors and
mask-four-short-cycle-decision; M §§7-8 include the triangle continuation.
I also read the exact archived long-cycle/four-error and bare-triangle
proofs and O's actual nonabelian/CSS supplement and its audit at this pin;
their bytes and identities are retained in the receipt. The earlier
four-error source initially proved long-girth/forest cap 10m+5; its triangle
successor proves cap 35 on one triangle, and M Theorem 7.1 gives cap 55 on
the shared pair for odd p, k>=2, for gain and marked-class tasks. These are
antecedents, not new results of this attempt.

C §§57,59 have already closed the unrestricted four-substitution full-
current cap (56 on the bare mask and its stated forest extension). C
§§55,61,63 concern the prescribed nonconserved 48-prefix, with additional
caps eleven for current, four for the supported label, and four or ten
for the appropriate coefficient-Bockstein precision. D §§65,67 give
fixed-world positive-error lower bounds, not exact global minimax values.
In particular (A) neither replaces those fibres nor sharpens their bounds.

D §§69-71 prove the two gain-four erasure patterns, the 1,566-circuit
classification, exact erasure reliability, and actual CSS erasure
correctability. Their original experiment has known erasure flags and
CLEAN retained replies. It does not promise correction of four unknown
substitutions on the retained replies. The exact pinned finite checker
in D §71 was extracted without modification and run as
prior-separation-replay.py: PASS, including both maximal gain-four
patterns, their 29-edge sizes, and the full finite circuit census.

O Theorem 25.1 concerns equality of actual pure-A5 flat-cochain sets before
and after a specified face addition. Its cyclic supplement has a conductor
condition and a minimum 5p^t only among faithful TRANSITIVE permutation
displays of A5 x C_(p^t). O §30 distinguishes scalar CONNECTION heat,
oriented Wilson observations on an unknown cycle, and physical additive
current replies. Its one-query Wilson cap is for an additional supplied
aggregate observable. Its primitive character on the original mask sees
p^(k-1)H, not the unscaled H. These qualifications matter below.

The inspected source notices credit The Omega Institute and the antecedent
source authors, retaining their declared CC-BY-4.0 attribution. No named
human author is inferred from an agent name or file owner. This attempt
claims only the deductions proved in §§3-7 below; it does not claim
authorship of the geometry, CSS realization, finite circuit classification,
or the classical repetition-testing method. No literature-wide novelty,
new independent review, Lean verification, or official acceptance is
claimed.

The four exact source-ID metadata records were also read at the same pin:
Meta/Digestion/backfill/<source-id>/source.toml, for the four source IDs
corresponding to M,C,D,O. They identify the expected paths and generic-v1
atomizer and have no individual-author field. Their authenticated bytes
are retained; attribution above follows the manuscripts' own notices.

2. Literal geometry and ambient targets

Keep D §69's chosen actual scalar realization X of M §30.2, at p=2,
k>=3. All its original simplices, integer B_1,B_2, off-mask survivor u,
conductances, and fixed flat A5 connection remain unchanged. The retained
antecedents on this X are

  H_1(X;Z)=Z/2^k[u],        i_*[z]=2^(k-1)H(z)[u],
  B_2 F=2^k u,             H(z)=sum_e(U_e+Q_e).           (2.1)

Here F uses ORIGINAL triangles and i is zero extension of mask currents.
The actual coefficient target is

  beta_(2^j)((H(z) mod 2^j)[F mod 2^j])
       =2^(k-j)H(z)[u],         1<=j<=k.                 (2.2)

This is a coefficient connecting map. It is not the supported inclusion
i_* and not an asserted new spectral-sequence differential.

The source rows are ab,ac,cb,ad,db. Each has internally private upper U,P
and lower L,Q paths of lengths 4,5,4,5. There is ONE lower-to-upper vertical
V_v at each of a,b,c,d. Thus G has 78 vertices and 94 original edges, with
cycle rank 17 and the original bounded source degree. Its equations are

  T=U+P+L+Q,     DT=0,     V=-D(U+P),     H=sum(U+Q).   (2.3)

The two specific contracted erased patterns are

  C1={P_ab,L_ab,Q_ac,U_cb,U_ad,Q_db,V_c,V_d},
  C2={P_ab,L_ab,U_ac,Q_cb,Q_ad,U_db,V_c,V_d}.             (2.4)

Each expands to a single simple physical circuit of length 29. Orient its
integral unit circulation c_i so H(c_i)=+4. Its 29 nonzero physical
coefficients are +1 or -1, with its actual shared verticals included.
The geometry certificate in replay.py lists every sign and position,
checks boundary zero, gain four, connectedness and cycle rank one.

One may take E to be exactly the 29 physical edges of C_i. More generally
E can be ANY of the physical erasure sets with contracted erased graph
C_i in D §69: the six specified paths are completely erased, every other
path is incomplete, V_c,V_d are erased and V_a,V_b retained. The extra
partial erased paths are trees, possibly with components disjoint from
the circuit. They create no additional erased circulations.

3. Exact clean fibre and actual supplementary observations

Let R=Z/2^k. Fix ANY legal clean retained transcript b on G\E. Its
cleanliness is a hypothesis supplied by the erasure experiment, not an
inference from agreement of untrusted replies. Choose any mask residue
circulation z0 extending b. Such a completion exists by legality and can
be found by the original incidence equations. It has an integral lift by
M's graph-circuit lifting argument; the same holds for every completion.

LEMMA 1. The entire compatible residue-current set is exactly

             z0 + alpha c_i,            alpha in R.     (3.1)

Proof. A difference vanishes outside E and is a residue circulation on its
erased subgraph. Delete the leaves of every attached tree and of every
tree component. Conservation forces the current on every such edge to
zero over R, without division. On the remaining simple circuit each
successive coefficient equals the preceding one after its known sign
normalization. Thus the difference is alpha c_i. Conversely each such
difference is a circulation supported on E. All its residues have genuine
integral lifts: add an integer lift of alpha times the integral c_i to an
integral lift of z0. This also proves the statement for every legal b.
QED.

Consequently H(z)=H(z0)+4alpha mod 2^k. The targets beta_2 and beta_4 are
constant on this fibre. For 3<=j<=k, beta_(2^j) is exactly equivalent to
alpha modulo 2^(j-2), with a known affine offset, because its difference
is 2^(k-j+2)alpha[u], whose coefficient has order 2^(j-2). In particular
beta_8 is equivalent to alpha mod 2. Full gain is equivalent to alpha mod
2^(k-2), and full residue current to alpha mod 2^k.

On the entire original ambient module put

  Delta_1=B_1^T B_1+B_2 B_2^T,       A_2=I+2 Delta_1.

The polynomial sum_(s=0)^(k-1)(-2 Delta_1)^s is a two-sided inverse of A_2
modulo 2^k, since their product is I-(-2 Delta_1)^k=I. Thus the entire
ambient response A_2 i(z), INCLUDING its off-mask output coordinates,
is equivalent to the full current as an output, without any extra query.
No inverse is applied to unqueried corrupted input coordinates.

THEOREM 1 (necessary and sufficient clean supplements). For a fixed set
of additional clean original-coordinate readings, any nonconstant target
just listed is determined exactly when the set meets C_i. Every original
coordinate in C_i suffices alone; no collection disjoint from it suffices.
The adaptive or private pointwise-zero-error clean supplement hard cap
is therefore exactly one. Constant targets need zero.

Proof. At e in C_i the affine normalized reply

             c_i(e) (z(e)-z0(e)) = alpha in R            (3.2)

is obtained by subtraction and a known sign. All other original current
coordinates are constant over (3.1). Thus the asserted fixed-set criterion
holds. Zero queries have the same output law on z0 and z0+c_i, which have
different nonconstant targets, so cannot be almost surely right on both.
This proves the adaptive and randomized converse as well. QED.

A useful exact linear-observation version makes the strength requirement
explicit. Suppose the additional clean data are finitely many actually
specified linear readings ell_l(z) in R. Put lambda_l=ell_l(c_i) and
v=min_l v_2(lambda_l), with v_2(0)=k and v=k for an empty family. The joint
kernel on alpha is 2^(k-v)R. Hence these readings determine beta_(2^j),
j>=3, if and only if

                         v <= k-j+2.                   (3.3)

They determine the full current if and only if v=0. This follows because
the kernel must be contained in 2^(j-2)R or be zero, respectively. A unit
factor is invertible over R; no division by a nonunit is used. Formula
(3.3) classifies a SUPPLIED observation; it does not charge an aggregate
ell_l as a single original-edge query. The original-edge realization is
precisely (3.2).

4. Four static substitutions: exact minimax value

Retain the certified-clean transcript of §3. Now use the ORIGINAL static
replacement rule on the remaining access: an integral input z and a whole
received ambient R-word w are fixed before the private seed. Their Hamming
distance is at most four (or exactly four), w agrees with z on the already
certified-clean retained coordinates, and every new query reads a fresh
original coordinate, once. Off-mask errors and errors on the erased tree
parts consume the same four-error budget. They are permitted. No answer
or corruption location may depend on the seed. Only the extra hard cap h
is being counted; the clean prelude costs |G\E| original reads (65 when
|E|=29). This is a precisely restricted subexperiment of the static model.

For a nonconstant target equivalent to alpha mod q, with q a divisor of
2^k and q>=2, define V_q(h) as infimum over these private randomized
policies, with a uniform almost-sure additional cap h on every allowed
fixed world, of the supremum of their error probabilities over fixed
worlds. The targets above have q=2^(j-2), 2^(k-2), or 2^k.

THEOREM 2 (exact value, arbitrary adaptive policies). V_q(0)=1-1/q. For
every 1<=h<=29, in both the at-most-four and exactly-four conventions,

  V_q(h)=1/C(29,h) * [
        sum_(r>h/2) C(4,r) C(25,h-r)
        + (1/2) 1_(h even) C(4,h/2) C(25,h/2) ].         (4.1)

Binomial coefficients outside their natural ranges mean zero. In
particular V_q(h)=0 for h>=9. For beta_8, q=2, this gives (A), including
h=0. The minimum zero-error additional hard cap for every nonconstant
listed target is nine; every fixed set of nine distinct C_i edges attains
it. A fixed set containing fewer than nine C_i edges cannot attain it,
regardless of its other original-coordinate queries. There is no strict
adaptive improvement over a uniform random fixed subset in this case.

Proof of upper bound. Select h of the 29 original circuit edges uniformly
without replacement using the private seed. Normalize each observed reply
by (3.2), then reduce it modulo q. At most four of the 29 normalized
positions disagree with alpha mod q. Output the most frequent reported
residue, breaking ties uniformly among those of maximum multiplicity.
This is a legal policy on every complete static word.

If r of the h sampled positions disagree with the true target, the output
is correct when r<h/2. If r=h/2, its error probability is at most 1/2:
the honest value has h/2 occurrences, so either wins or ties with exactly
one other value. If r>h/2, the error probability is at most one. Let s<=4
be the total number of effective wrong positions, after reduction modulo
q. The count r is hypergeometric with parameters (29,s,h). The stated
loss bound is nondecreasing in r; enlarging a bad set from s to four
couples r to a greater or equal count. This proves (4.1) as an upper bound
for every q, every fixed input/word, all corruption values, and errors
anywhere allowed. For h=0 guess uniformly among the q affine target
values, giving 1-1/q. Constant targets can always be output exactly.

Proof of lower bound. For each b in {0,1}, take the genuine integral input
z_b=z0+b c_i. Choose a four-subset S of the 29 circuit coordinates and set
the normalized whole received word on that circuit to b except that its
value is 1-b at S. Everywhere else use the honest word of z_b. This
defines 2*C(29,4)=47,502 complete, policy-independent worlds, each with
EXACTLY four actual physical discrepancies and the same clean prelude.
The two target labels differ for every q>=2. Put equal mass on these
complete worlds. Neither b nor S depends on a policy or a seed.

All as-yet unread circuit positions are exchangeable under this prior,
even conditional on previous replies and on any deterministic adaptive
choice of coordinate names. This follows directly by permuting the
unread positions of S. The sign normalization is fixed and known.
Every other coordinate is constant under this prior, hence gives no
information. After any ordered h circuit samples with r ones, the
numbers of consistent prior worlds under b=0 and b=1 are

  N0=C(29-h,4-r),            N1=C(29-h,4-h+r).           (4.2)

Therefore every adaptive acquisition rule obtains the same binary
sampling experiment when it uses h informative queries. A policy stopping
earlier can be allowed extra samples, which only strengthens its decision
problem and still fits the hard cap. Queries on constant columns can be
hard-coded and omitted. Any null sets in an almost-sure cap guarantee
can be removed simultaneously for these finitely many prior worlds.

The minimum Bayes error after h samples is consequently

  sum_(r=0)^h C(h,r) min(N0,N1) / (2 C(29,4)).          (4.3)

For h<=8 the likelihood ratio is increasing in r on its common support
and equals one at r=h/2, when that is an integer. For instance the ratio
of successive ratios in hypergeometric form is

       (25-r)(26-h+r) / ((4-r)(5-h+r)) > 1

where both likelihoods are positive and the next terms exist. Reversing
bits exchanges r and h-r. Thus majority, with a fair tie, is Bayes optimal.
For h>=9 the supports r<=4 and r>=h-4 are disjoint and Bayes error is zero.
Under b=0 the resulting error is exactly (4.1); bit symmetry gives the
same under b=1. This also proves directly the identity (4.3)=(4.1).

Every randomized policy has average risk at least this Bayes value: fix
its seed outside the finite union of cap exceptions, apply the preceding
decision bound, and integrate. Some fixed world then has risk at least
the prior average. That world may depend on the policy's law, never the
realized seed. This proves the minimax lower bound for both error-count
conventions. At h=0, the q possible target labels have identical empty
transcripts, so one has success probability at most 1/q. QED for the value.

For a fixed query set with at most eight C_i positions, compare z0 and
z0+c_i and split those positions into two groups of size at most four.
Report one word's value on the first group and the other's on the second.
Each input has a complete static extension with at most four errors and
the same queried transcript; every queried position outside C_i is already
the same. For exactly four, pad at unused circuit positions; at least
21 are available. The two target labels differ. Nine C_i positions have
pairwise distance nine between any distinct target classes and majority
recovers alpha, so they suffice. This proves the fixed-set zero-error
criterion. Positivity of (4.1) through h=8 proves its unrestricted
adaptive/private-randomized counterpart. QED.

The classical binary-output versus multi-output distinction at h=0 must
not be suppressed: beta_8 has two possible values, whereas full current
has 2^k. For h>=1 the least favourable two-value attacks already attain
the upper bound for every listed nonconstant target.

5. What the actual CSS/holonomy bridge does and does not observe

Every pair in (3.1) has the SAME actual integral ambient homology class:

  i_*[alpha c_i]=2^(k-1)*4alpha[u]=0 in Z/2^k[u].       (5.1)

Consequently all its supported logical-Z labels are equal at every
edge-qudit dimension 2^a. For a<k all mask labels already vanish; for
a>=k (5.1) applies. The supported logical-X quotient remains trivial.
D §69 proves more: each such E is correctable for the actual WHOLE CSS
code at every 2^a. Its proof checks both Pauli types; this is a statement
about a quantum erasure channel, not the identification of alpha from
classical replies with unknown replacements.

For any actual flat abelian ambient connection, its oriented evaluation
on an integral current is a character of H_1(X;Z). Equation (5.1) implies
that ALL such readings are constant across (3.1), even if the character
has full conductor 2^k and all such characters are supplied. In particular
one must not replace (2.1) by the incorrect identity i_*[z]=H(z)[u].
A claimed 'primitive Wilson readout of H' on this actual mask would make
precisely that error. The actual character sees 2^(k-1)H; beta_8 in (2.2)
can distinguish z0 and z0+c_i although these Wilson readings cannot.

Data of any fixed connection, including its A5 edge transports, Wilson
values on fixed prescribed loops, and all scalar connection heat returns,
also remain unchanged when only the input current changes. Such data
therefore cannot implement the missing supplementary current observation.
This statement does NOT concern an extra nonabelian Wilson experiment on
an unknown ordered loop. A general integral circulation is not itself a
canonically based ordered loop. No such oracle is supplied or excluded
by this argument. In particular O §25's A5 blindness is its stated
face-addition theorem; it is not being extended to all unknown-loop
measurements on the present C_i.

Likewise O §30's heat experiment changes an unknown connection on its
specified occurrence-split complex. Here X and its connection are fixed
and the current is unknown. I do not identify two differently presented
ambient complexes or transfer a coefficient map merely from equal Smith
groups. The actual positive supplementary observation here is (3.2),
on an original edge of the already fixed X. Its necessary/sufficient
strength is (3.3), and its static-substitution cost is (4.1).

6. A precise barrier to dropping certified cleanliness

Take minimal E=C1 or C2 and suppose instead that the 65 retained replies
are merely untrusted replies under the original four-error rule. Let

                         w0=U_ab-P_ab

be the integral row connector: coefficients +1 on all four U_ab segments,
-1 on all five P_ab segments, and zero on every other path and vertical.
Its total and upper sum are zero, so (2.3) holds integrally; H(w0)=1.
The P_ab path is in E, while the four U_ab coordinates are retained.
Corrupt exactly those four U_ab coordinates to zero. The entire retained
transcript is now zero, just as for the honest zero current. These are
complete static worlds chosen before any seed. With an exactly-four
convention, pad the zero-current world at four unseen E coordinates.

Yet w0 is not a member of the clean fibre alpha c_i: it is nonzero on
retained U_ab. Moreover beta_4 differs from the zero input by
2^(k-2)[u], which is nonzero of order four. Thus even the alleged
constant beta_4 conclusion fails when 'certified clean' is replaced by
'the retained replies look clean'. The same example prevents importing
(4.1) into the unpromised 65-reply fibre. Replay verifies its actual
boundary, its four precise mismatch locations, and gain one for both
patterns. This is an original-geometry obstruction, not a numerical or
technical failure. The unrestricted noisy fibre requires its additional
row-current alternatives and remains outside the new minimax theorem.

7. Exact certificate and reproducibility

Run, from this research directory (or by absolute script paths):

  python3 -I -B prior-separation-replay.py
  python3 -I -B replay.py

The first is the exact pinned D §71 small circuit checker. It reconstructs
the 24 effective edges, exhausts vertex orderings and parallel choices,
finds all 1,566 simple circuits, and checks both gain-four maximality
potentials, their minimum physical lengths, and the exact erasure count.
It is an antecedent checker, not a new claim of independent review.

The second uses only the standard library and writes nothing. It
authenticates the retained source bytes, reconstructs all 94 physical
edges and 78 vertices independently, emits the signed C_i expansions,
checks their boundaries, gains and physical cycle ranks, and checks
every alpha at k=3,4,5,7 (184 coefficients per pattern). It also verifies
the untrusted-prefix connector obstruction on each pattern.

For the finite minimax certificate it uses exact integer prior counts.
At state (a zeros,b ones), with n=29 and t=4, the remaining two hypothesis
counts are C(n-a-b,t-b), C(n-a-b,t-a). At a leaf their minimum is the
unavoidable error count. At a nonleaf the certificate compares this
stopping error with the SUM of the two child error counts; every unread
coordinate has exactly these children by permutation symmetry. Strict
depth descent proves the entire DP, including early stopping. Its root
error divided by 2*C(29,4) equals (4.3) and (4.1) at every h=0,...,29.
At h=8 it has only 45 distinct states. The complete node counts for h=8
and h=9 are emitted in verification.json, including both hypothesis
populations and the minimum number of error worlds at every state.
This is a counting certificate, not a search success flag or a solver
assertion.

The checker separately enumerates ALL 23,751 four-subsets and counts the
majority/tie losses for each fixed first-h set, verifying the exact
hypergeometric sum at every h. These supports specify all 47,502 fixed
prior worlds per pattern by the complete recipe in §4. It checks the
at-most-four upper-bound monotonicity and 1,837 additional exact repetition
identities on other n,t,h. verification.json is its retained exact output.
These finite checks corroborate the universal proof; bounded modular
fixtures are not an extrapolation to all k. Ambient B_2,F and quantum
recovery use precisely the pinned proven antecedents, without a new
full numeric simplicial reconstruction.

This settles a genuine exact conditional minimax and an actual necessary/
sufficient physical supplement on the two shared-cycle mask. The
unrestricted arbitrary-prefix minimax problem, unknown-loop nonabelian
measurement contracts, and an unconditional smallest adaptive/physical
separation are not claimed settled. The explicit §6 obstruction records
the exact boundary of the remaining transfer.

Only this own persistent research folder and the explicitly required
runner-artifact directory were written. No repository mutation, extra
checkout, Lean, Oracle, external message, dispatch or sub-agent was used.
The source snapshots, proof, replay and exact certificate output are
retained deliverables; no worktree or temporary build/download material
was created.
```

$\square$

## 73. Provenance and scope

The two gain-four erasure masks give exactly the same 29-coordinate repetition experiment on their respective certified-clean retained fibres. Its private-randomized four-substitution minimax law includes adaptive acquisition and transfers to the higher coefficient Bockstein and ambient Hodge response.

The arbitrary corrupted-prefix minimax problem and extra nonabelian Wilson experiments on an unknown ordered loop remain open.

Proof SHA-256 `bade3b8e9f18425bea27d564272797d8301fdd1f50aabf7ecc982c88eac8254f`.

Independent audit SHA-256 `d018ddd77f7591b039eb48a9124fd466a6b3c69671c929ec82aab223443442d9`.

[Requests #1067](https://github.com/the-omega-institute/trureturing-requests/issues/1067)

## 追加锚（本行以下为增补区）

## 74. Original-coordinate recovery after an untrusted zero prefix

**theorem 74.1 (exact corrupted fibre and fixed edge cap).** An untrusted zero reported prefix outside either 29-edge circuit gives precisely the stated finite sparse-current fibre. The sharp zero-error nonadaptive cap is 26 for higher coefficient Bockstein, gain, current and ambient Hodge response under four static substitutions. An adaptive policy recovers the full response within 18 reads.

Proof.

```text
THE ZERO REPORTED PREFIX IS NOT A CLEAN FIBRE:
EXACT SPARSE-CURRENT CLASSIFICATION, 26-SAMPLE FIXED DESIGNS,
AND ADAPTIVE BOUNDS ON THE ORIGINAL SHARED-EDGE THETA
12 December 2026. Ordinary mathematics, with exact finite replay.

Main results. Let R=Z/2^k, k>=3. Retain the actual scalar simplicial
realization X, its original boundaries, triangles, off-mask survivor,
connection and conductances from the cited source. Read the 65 original
mask coordinates outside either minimal 29-edge gain-four circuit, and
suppose ALL REPORTED residues are zero. They are not certified clean.
The integral input and the complete received ambient word are fixed before
the private seed; at most, or exactly, four coordinates are replaced.

The compatible CURRENT fibre has exactly

                 |R|^3 + 7|R|(|R|-1)                         (0.1)

members. Its gain ranges over all of R. In particular beta_4 has four,
and beta_8 eight, possible values, rather than the clean-fibre answers.
For every fixed set Q of additional fresh original edges we give a necessary
and sufficient uniform zero-error recovery criterion. For beta_4, beta_8,
full gain, full current and the entire original Hodge response, it is the
SAME six inequalities (4.1) below. The exact minimum is 26; each circuit
has exactly 100 minimal 26-edge designs. This includes both replacement-
count conventions and private randomized nonadaptive pointwise-zero-error
acquisition.

Adaptivity improves this: explicit policies use at most 18 additional
edges for beta_4 or beta_8 (indeed any gain precision), AND for full
current or the entire Hodge response. Every private adaptive policy
with uniform almost-sure cap ten has worst-fixed-world error at least
1/54810 for any of these targets. Thus adaptive zero-error caps for all these targets lie in
[11,18]. Their exact optima and the intermediate
positive-error minimax curve are not settled here. At zero additional
samples we do give the exact minimax values (3.4).

1. Source pin, actual object and inherited statements

Read-only git show used the single exact Theory commit

       76ca6c4407f9c84018dc285f5530da5e08b615aa

in /Users/macstudio/omega/trureturing-source-theories, with
GIT_OPTIONAL_LOCKS=0 and GIT_NO_LAZY_FETCH=1. The full manuscript snapshot
source-continuation-ii.txt and provenance.json record its SHA-256 and path:

 docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_II.md.

Sections 65-68 concern the different nonconserved 48-prefix and its fixed
90- and 2250-world priors. Sections 69-71 give the original 94-edge geometry,
the two minimal gain-four circuits and the finite 1566-circuit census.
Sections 72-73 reproduce the certified-clean-retained fibre theorem and
explicitly leave arbitrary corrupted-prefix inference open. We also read
../../dec12-crossover/smith/proof.txt and replay.py, the source of that
last supplement. Their exact byte hashes are in provenance.json. Their
clean-fibre minimax law is not imported into the present untrusted fibre.

Geometry, ambient realization, integral lifting, coefficient map and Hodge
inverse retain the manuscripts' attribution to The Omega Institute and
antecedent source authors, with their CC-BY-4.0 notice. The new claims here
are the untrusted zero-prefix classification, exact fixed-design theorem,
constructive adaptive bounds and the new finite lower prior. No literature-
wide priority, external audit, Lean/kernel proof or official acceptance is
claimed.

The source rows are ab,ac,cb,ad,db. On each row there are upper U,P paths
and lower L,Q paths, of lengths 4,5,4,5. All private internal vertices have
degree two. There is one SINGLE lower-to-upper vertical V_v at each of
a,b,c,d. The actual mask has 78 vertices and 94 edges. Its equations are

 T=U+P+L+Q,       DT=0,       V=-D(U+P),       H=sum(U+Q).    (1.1)

The same ambient X satisfies

 H_1(X;Z)=Z/2^k[u],        i_*[z]=2^(k-1)H(z)[u],
 B_2 F=2^k u,             beta_(2^j)(H[F mod 2^j])
                              =2^(k-j)H[u].               (1.2)

F consists of ORIGINAL triangles; beta is the coefficient connecting map.
Thus beta_(2^j) is equivalent to H mod 2^j, not to the supported inclusion.
Write A_2=I+2 Delta_1, Delta_1=B_1^T B_1+B_2 B_2^T. On the ENTIRE ambient
edge module modulo 2^k its inverse is sum_(r=0)^(k-1)(-2 Delta_1)^r.
Consequently full current and entire ambient Hodge response have identical
achievable query/risk functions. Off-mask OUTPUTS are included. These
are inverse output postprocessings, not observations of corrupted input.
Off-mask input currents are zero; off-mask replacements still consume the
same budget and yield no improvement to the uniform bounds proved below.

2. Exact sparse retained circulation

It suffices to prove everything for

 C=C1={P_ab,L_ab,Q_ac,U_cb,U_ad,Q_db,V_c,V_d}.               (2.1)

The automorphism interchanging c and d gives C2, with every statement and
query set transported literally. Expand paths into their actual segments.
Orient the integral circuit c so H(c)=4. Starting at upper a, its traversal
and positions on the 29-edge circle are

 interval   path       traversal sign
 [0,4)      U_ad          +
 [4,5)      V_d           -
 [5,10)     Q_db          +
 [10,14)    L_ab          -
 [14,19)    Q_ac          +
 [19,20)    V_c           +
 [20,24)    U_cb          +
 [24,29)    P_ab          - .                             (2.2)

For a current z define x(s)=c(s)z(s) on these positions. Thus x is the
actual signed normalized coordinate; every edge still costs one sample.
Let d_a,d_b be the following integral circulations:

 retained coefficient   normalized C coefficients              gain
 V_a=1                  +1_[0,14)                                2
 V_b=1                  -1_[10,24)                              -2.

For each retained length-four path p, define d_p by coefficient +1 on ALL
four actual p segments and the following normalized C coefficients:

 p       C coefficients                  g_p=H(d_p)
 U_ab    -1_[0,24)                            -3
 U_ac    -1_[0,20)                            -2
 L_ac    -1_[14,19)                           -1
 L_cb    +1_[10,19)                            1
 L_ad    +1_[5,14)                             1
 U_db    -1_[4,24)                            -2
 L_db    -1_[5,10)                            -1 .        (2.3)

All other retained coefficients are zero in each definition. These tables
specify actual integer currents, including shared verticals. Replay checks
their integer boundaries and gains on all 94 expanded original edges.

THEOREM 1 (the complete untrusted fibre). The possible residue inputs after
the zero reported 65-prefix are exactly the DISJOINT union

 A: z=alpha c+a d_a+b d_b,             alpha,a,b in R;
 B_p: z=alpha c+t d_p,                alpha in R, 0!=t in R,
                                         p in the seven rows of (2.3).
                                                               (2.4)

The forced number s of prefix errors and remaining allowance r are

 A: s=1_(a!=0)+1_(b!=0),   r=4-s;
 B_p: s=4,                r=0.                            (2.5)

The true C gain is respectively

                  4alpha+2a-2b,   or   4alpha+g_p t.      (2.6)

Proof. Conservation at each private degree-two vertex forces one constant
coefficient on a complete physical path, also over R and for nonunits.
Contract all C edges. Since C contains all eight source vertices, the
retained graph becomes a bouquet: seven loops of length four, seven of
length five, and the two single-edge loops V_a,V_b. Each other vertex is
internal to one of those private loops. Its circulations are freely and
independently the constant coefficients on these sixteen loops. Thus the
inclusion-minimal nonempty retained supports modulo currents on C are
EXACTLY those sixteen individual loops. Nine have size at most four:
the two vertical loops and seven length-four loops. This is a structural
enumeration, not an assumption about generic field coefficients.

The zero replies force one replacement at EVERY retained coordinate whose
true residue is nonzero. Therefore a length-five coefficient must vanish;
a nonzero length-four coefficient exhausts four errors, so no other
retained loop can be active. Otherwise only V_a,V_b can be active.
Conversely d_a,d_b,d_p extend each permitted retained vector; subtracting
the corresponding lift leaves a circulation supported on C, necessarily
alpha c by leaf elimination around a circle. Distinct retained vectors
or alpha give distinct full currents. The tables prove (2.6).

Every residue input lifts integrally by taking integer representatives of
the displayed coefficients in the integral basis currents. At most four
replacements realize every input by making the prefix zero and being
honest on C. For exactly four, also corrupt any 4-s of the 29 unread C
coordinates to a distinct residue. These complete words are fixed before
any seed. Thus both conventions give precisely the same input fibre.
QED.

3. Exact information already present, including a minimax endpoint

Counting (2.4) proves (0.1). For k=3 the count is 904. The A branch has even
gain; its beta_4 is 2(a-b) mod four and can be nonzero, already contradicting
clean-fibre constancy. The B_(L_ac) branch, together with zero, realizes
EVERY gain in R because g_(L_ac)=-1 is a unit. Hence the prefix alone does
not restrict H, beta_2, beta_4 or beta_8 to a proper subset of their full
ranges. Full current still has the exact sparse restriction (2.4).

For any further queried C subset Q and reported vector y_Q, exact candidate
membership in the AT-MOST convention is simply

 z in (2.4),       d_H(y_Q,z_Q) <= 4-s(z).                 (3.1)

This retains actual coefficient values; it never divides by t or identifies
nonzero residues with a unit. In the exactly-four convention a candidate
also needs enough as-yet unread coordinates to pad the missing errors:

 4-s(z)-d_H(y_Q,z_Q) <= number of unqueried ambient edges. (3.2)

The off-mask true values used for such padding are zero. If any queried
off-mask coordinates are present, include their actual nonzero replies in
the discrepancy count. Formula (3.2) states the literal exact convention;
no silent replacement of 'exactly' by 'at most' is made. Before any new
queries, its right side is at least 29, so Theorem 1 is unchanged.

In the sequel policies may use the larger candidate set (3.1), which gives
valid upper bounds in both conventions. Lower witnesses below explicitly
have exactly four discrepancies. An exact target on a PARTICULAR transcript
is determined iff all candidates satisfying (3.1), or (3.1)-(3.2), have the
same actual target. This, together with (2.4), is also a finite exact decoder
for every k, albeit no computational-efficiency claim is needed.

Let V_T(0) denote infimum worst-fixed-world error of a private policy using
no additional sample. Uniform guessing among all possible target values
and the common-prefix lower bound give exactly

 V_beta4(0)=3/4,      V_beta8(0)=7/8,
 V_H(0)=1-1/|R|,
 V_full_Hodge(0)=1-1/(|R|^3+7|R|(|R|-1)).                 (3.4)

The last follows from invertibility of A_2. This applies to both conventions.

4. Necessary and sufficient original-edge FIXED supplements

Let n_p be the number of queried segments of physical path p in C, and
n_(V_c),n_(V_d) be zero or one. No retained coordinate can be queried again.
A query outside the mask reads an unknown substituted zero coordinate;
for necessity we take it honest, and for sufficiency it is not needed.

THEOREM 2 (exact fixed-set criterion). Uniform exact recovery of ANY of
beta_4, beta_8, H mod 2^j for 2<=j<=k, full current, or entire ambient Hodge
response is equivalent to all six conditions

 n_(P_ab)=5,           n_(Q_ac)=5,           n_(Q_db)=5,
 n_(L_ab)>=3,
 n_(U_cb)+n_(V_c)>=4,       n_(U_ad)+n_(V_d)>=4.           (4.1)

The criterion concerns recovery on ALL complete static worlds with this
reported prefix; it need not be necessary on an individual transcript.
The optimal fixed cap is therefore 26. Its minimal designs read all fifteen
edges in the three specified five-paths, any three of the four L_ab edges,
any four of the five edges U_cb union {V_c}, and any four of the five edges
U_ad union {V_d}. There are 4*5*5=100 such physical designs for C1, and
100 transported designs for C2.

Here is the general support proof and its small exact finite certificate.
For an effective simple circuit D write m_Q(D) for the number of its actual
C segments queried, and v(D)=|D intersect {V_a,V_b}|. A circuit is relevant
for gain modulo q when its INTEGER gain is not divisible by q. For full
current every circuit is relevant, including gain zero. Put P equal to the
seven retained length-four paths. The exact criterion is

 AA: m_Q(D)+v(D)>=9,   D subset C union {V_a,V_b};
 AB: m_Q(D)+v(D)>=5,   D subset C union {V_a,V_b,p}, p in P;
 BB: m_Q(D)>=1,        D subset C union {p,q}, p,q in P,   (4.2)

in each case for every relevant simple circuit. A repeated p=q is allowed.
A path in these displays means its full actual expansion; no path total
is an observation. The integer gains are the actual H, with signs.

To prove sufficiency, take two candidates with different targets and the
same reported Q vector. Their C difference has support size at most the
sum of their remaining allowances. If both belong to A, its nonzero
retained support consists of at most the active verticals of the two inputs,
and m_Q(d)+v(d)<=8. If one is in A and the other B_p, then
m_Q(d)+v(d)<=4. If they are in B_p,B_q, their Q difference is zero.
A residue circulation is a linear combination of integral fundamental
simple circuits supported on its nonzero edges, by subtracting each
non-tree coefficient and then eliminating forest leaves. This uses no
division and is valid over R. Nonzero gain modulo q requires at least one
such circuit with gain not divisible by q. A nonzero full-current difference
requires a circuit in its support. That circuit contradicts the respective
inequality in (4.2). Thus all candidates have the same target.

For necessity, a violating simple circuit has an actual unit integral
current d. For AA compare zero and d: their prefix costs are 0 and v(D),
and their differing queried C positions, at most 8-v(D), can be split into
two sets of sizes at most 4 and 4-v(D). Report one input's value on each
of the two groups. For AB decompose d=z_A-z_B by its coefficient on p;
z_B is a multiple of d_p and z_A uses only C,V_a,V_b. If p occurs, the
prefix costs are 4 and v(D). Report z_B honestly on Q; z_A needs at most
4-v(D) changes. If p does not occur the AA obstruction already applies.
For BB decompose along the p and q coefficients into two B or pure-C
currents. Their queried C vectors agree; a zero path coefficient is simply
an A current, with more available errors. The two targets differ in all
cases, since d has a relevant unit circuit target. These are complete
physical inputs, not an aggregate or an adaptive corruption oracle.

For EXACTLY four, pad each world's unused errors at unread C positions.
This padding is always possible even when Q is large. The physical mask
has girth nine (also verified by the exhaustive circuit census). If S is
the sum of the two constructed actual prefix costs and m their differing
queried positions, their unit-circuit difference has S retained edges and
at least 9-S physical C edges. Hence at least 9-S-m unread C positions
remain. The two worlds' TOTAL padding deficit is 8-S-m, no larger than
that number minus one. The preceding allocations have nonnegative deficits,
so each can be filled at distinct unread positions with a different residue.
This proves exact-four necessity with all off-mask received coordinates
honest, regardless of which off-mask coordinates a fixed design queries.

It remains to evaluate (4.2), a genuinely small graph computation. The
replay exhausts all 1566 effective simple circuits, retaining their signed
traversals and integer gains, and then every subgraph in (4.2). For each
circuit it records the mask of its C groups and right side in (4.2). It
checks the implication from (4.1) to ALL these inequalities on every one
of the 108000 possible group-count vectors (for q=4, q=8, and full current).
For q>=8, gains have absolute value at most four, so the relevant circuits
are exactly those for q=8. Necessity of the six displayed conditions needs
only these six small circuits, each of gain one up to sign:

 P_ab:          U_ab-P_ab,
 L_ab:          U_ab-L_ab, with V_a,V_b,
 Q_ac:          L_ac-Q_ac,
 U_cb,V_c:     U_cb-L_cb, with V_b,V_c,
 U_ad,V_d:     U_ad-L_ad, with V_a,V_d,
 Q_db:          L_db-Q_db.                               (4.3)

Their AB inequalities are respectively 5,3,5,4,4,5 on the indicated C
groups. This proves the equivalence, not just a numerical optimum search.
It also explains why every target in the theorem has the same fixed cap.
The finite certificate uses explicit exhaustive loops with integer
arithmetic; no optimizer's success flag or modular fixture extrapolation
is used.

A private randomized nonadaptive uniform cap at most 25 cannot have
pointwise zero error. For each possible physical fixed Q there is a finite
exact-four pair just constructed. There are finitely many such Q, including
possible constant off-mask queries on the fixed finite ambient complex.
Intersect the correctness and cap events for their finite union of worlds.
A seed in that probability-one intersection would provide a deterministic
correct fixed design with cap at most 25, contradicting (4.1). Thus 26 is
also the private nonadaptive pointwise-zero-error optimum. The constructed
26-edge deterministic design attains it.

5. A constructive adaptive cap of 18, including the entire Hodge response

Use the C group order

 (P_ab,L_ab,Q_ac,U_cb,U_ad,Q_db,V_c,V_d).                  (5.1)

For coefficient targets start by reading, in any fixed order and at any
fixed distinct segments within each group, the counts

                         (3,3,3,1,1,3,1,1),             (5.2)

sixteen actual edges. The following properties are checked by precisely
the same cycle criterion, and the proof of (4.2):

 (i) All A candidates consistent with these replies have the same gain
     modulo every 2^j, j>=2. Their full currents need not be identical.
 (ii) There is at most ONE full B current consistent with these replies,
      across all seven B_p. B currents are honest on C.
 (iii) A pure-C current whose initial sixteen replies are honest cannot
       coexist with a different full A current consistent with them:
       every circuit in C union {V_a,V_b} has initial weighted length >4.

To implement the policy, enumerate the finite candidates (2.4) with their
actual residual budgets. If only A candidates remain, output their common
target. If only one B current remains and there is no A target ambiguity,
output it. If both a B current and a different A target remain, the B
current has nonzero coefficient on a UNIQUE p, by (ii)-(iii). Then read
the following additional fresh physical segments:

 candidate p     additional group and count
 U_ab             P_ab: 2
 U_ac             U_cb: 1
 L_ac             Q_ac: 2
 L_cb             U_cb: 2
 L_ad             U_ad: 2
 U_db             U_ad: 1
 L_db             Q_db: 2.                               (5.3)

If B is eliminated, all surviving A candidates still have their initial
common target. If B survives, all its C replies are fixed and honest.
For each specified p, (5.2) plus its row (5.3) satisfies EVERY AB inequality
for graph C union {V_a,V_b,p}, even for full current. Thus no A candidate
with a different target can remain. Other B currents were already excluded.
The final target is unique and the hard cap is at most 18.

Full current and Hodge admit the SAME cap 18, using the following extra
structural fact. Whenever an honest B word survives (5.2), there is at most
ONE A current consistent with it, despite the possible A/A ambiguity on
other received words. Here is an all-R proof of that fact.

In C union {V_a,V_b}, the only circuit with initial weighted length at most
eight is D0=P_ab union L_ab union {V_a,V_b}, of gain zero and weight eight.
All other circuits have weight at least nine; replay checks this finite
statement. If two distinct A currents coexist, their difference has weighted
support at most eight, so it must be t times the D0 circulation, 0!=t in R.
Indeed every simple circuit in its support must be D0, and all other support
edges would be bridges and carry zero. Their C predictions differ on exactly
three P_ab and three L_ab readings, and on both retained verticals. Their
prefix costs have sum at least two. The Hamming triangle inequality then
forces their prefix costs to sum to EXACTLY two and their total suffix
mismatches to equal six. All other initial readings are honest for both,
and each differing reading equals one of the two predictions.

An honest B word is constant within each of P_ab and L_ab. It must therefore
choose one candidate's letter throughout each three-sample group. Choosing
the same candidate on both would charge the other six errors, impossible.
It chooses opposite candidates on the two groups, charging three errors
to each. Both A candidates consequently have prefix cost one. Up to
interchanging them, their parameters must have the form

 A1: (alpha,a,b)=(v,t,0),       A2: (v+t,0,t),    0!=t.

On the four macrointervals [0,10), [10,14), [14,24), [24,29), the common
outer predictions are v+t, v, respectively, while the inner L_ab and P_ab
predictions are interchanged. An honest B word in their intersection must
therefore have group-constant values either

                       (v+t,v,v,v),   or
                       (v+t,v+t,v,v+t).                  (5.4)

The first has its only nonconstant C arc between upper a and lower b;
the second has its only nonconstant arc between lower a and upper b.
A B_p current has a nonzero step exactly at the two endpoints of p, as
(2.3) shows. Every p is horizontal, so neither of those pairs is possible.
Every C group has been sampled, so a jump at some other terminal cannot
hide. This excludes an honest B word in that intersection, over all R,
including nonunits and elements of order two. A pure-C honest word is
already handled by (iii).

The full-current policy is now explicit. Start with sixteen readings (5.2).
If no B current survives, take ONE further L_ab segment. The resulting
counts (3,4,3,1,1,3,1,1) satisfy all AA full-current inequalities, so the
surviving A current is unique, at cap 17. If a B current survives, the lemma
gives at most one A current. If they differ, take (5.3); the AB full-current
inequalities ensure that one is eliminated within two additional readings.
Thus the entire original response is recovered with hard cap 18 as well.

All policies are uniform for every k>=3, arbitrary replacement residues,
and both counting conventions. Candidate enumeration may be large; these
are query upper bounds, not running-time claims. Queries remain fresh
original coordinates. The policies happen to be deterministic; their
inputs and corruptions remain fixed before any optional private seed.

6. A finite fixed exact-four prior: adaptive cap ten is impossible

Use d_a of (2.3). Let I=[0,14) on the normalized C circle and J=[14,29).
For each (x,y) in {0,1}^2 define the integral input

                      z_xy = y c+(x-y)d_a.               (6.1)

Its normalized true replies are x at the 14 I edges and y at the 15 J
edges, its sole possible nonzero retained coefficient is V_a=x-y, and
H(z_xy)=2(x+y). Let s_xy=1_(x!=y), r_xy=4-s_xy.
For EVERY r_xy-subset S of C, define a complete received word by the zero
65-prefix, flipping the normalized binary letter at precisely S on C,
and being honest off-mask. These are

                  N=2*C(29,4)+2*C(29,3)=54810            (6.2)

fixed complete worlds. Each has exactly s_xy+r_xy=4 actual discrepancies,
including the forced shared V_a when x!=y. No choice depends on a policy
or seed. The four input gains are 0,2,2,4, and all original integral inputs
and replacement counts are checked in replay.

For a deterministic adaptive cap-ten policy omit queries on the constant
off-mask columns and grant ten fresh C queries, padding any early stop.
For input xy, every binary mismatch pattern of length ten and weight at
most r_xy is realizable: fill the missing flips at the nineteen or more
unread C positions to obtain one of its fixed prior words. This is also
why the cap promise on all prior worlds suffices for this simulation.
The mismatch patterns generate different reply transcripts, even with
adaptive coordinate choices: the transcript determines all queried
positions and hence all mismatches relative to xy.

A correct beta_4 policy must have disjoint transcript sets between different
targets. Its only same-target input pairs are 00/11 and 01/10. In each of
these pairs the honest binary predictions are complements at EVERY C
position. A common length-ten transcript would therefore require ten
mismatches in total. The two remaining-budget sums are respectively eight
and six, so these same-target transcript sets are disjoint as well.
For beta_8, or any higher gain precision, the 00/11 targets differ, and
the only possible repeated label 01/10 is already disjoint. Full current
has four distinct labels. Thus, for every target in question, ALL four
input transcript sets must be disjoint if the policy is correct. But their
cardinalities have total

      2*sum_(i=0)^4 C(10,i)+2*sum_(i=0)^3 C(10,i)
                   =2*386+2*176=1124 > 2^10=1024.         (6.3)

This is a contradiction. It uses only binary replies that are members of
the same already fixed prior, not an adaptive replacement adversary.

For a private policy intersect its N probability-one cap events. Almost
every seed gives a deterministic cap-ten policy on all prior worlds and
must err on at least one of them. Integrating its error indicators gives

       (1/N) sum_w Pr_seed(error on fixed world w) >= 1/N. (6.4)

Some fixed world has error at least 1/54810. It may depend on the policy's
law, never on the realized seed. This applies unchanged to exactly and at
most four. Hodge inherits it by its inverse output map. In particular every
pointwise-zero-error private adaptive policy needs at least eleven new
original samples. This is a lower bound, not an assertion that eleven
suffices.

7. Replay, remaining quantifiers and scope

Run from any directory:

              python3 -I -B /absolute/path/to/replay.py

The program uses only Python's standard library, reads local source and
provenance, writes nothing, and prints exact JSON. verification.json retains
its actual output. It reconstructs both physical circuits, every basis
current in (2.3), all 1566 effective simple circuits and their lengths and
gains. For BOTH patterns and all three target predicates it derives (4.2)
and checks its equivalence to (4.1) on all 108000 group-count vectors.
It counts the 100 minimal physical designs with exact binomial weights,
checks every inequality and the circuit/endpoints lemma behind Section 5,
and checks all 54810 prior worlds'
exact errors and the binary volume bound. Modular current fixtures at
k=3,4 check every member of the sparse fibre, actual boundaries, gains and
cardinality; they corroborate the general integral-basis proof rather
than extrapolate it. No numerical full ambient B_2,F reconstruction is
claimed; these are the explicitly pinned original-object antecedents.

Decided quantifiers: the entire input fibre after THIS untrusted zero
65-prefix; its target images and zero-query minimax values; an iff criterion
for EVERY fixed fresh original-edge supplement; the exact optimal fixed
cap, including private nonadaptive pointwise zero error; adaptive uniform
upper caps; and a fixed-world positive-error obstruction through cap ten.
The new exact fixed designs have 91 total prefix-plus-supplement samples;
the adaptive policies have total hard cap 83. They are conditional
on the 65 reported zeroes and do not improve an unrestricted global cap.

Not decided: the exact adaptive zero-error cap within [11,18] for coefficients
and full response, the full intermediate minimax risk curve,
nonzero arbitrary prefixes, other prefix locations, unknown-loop Wilson
experiments, or a new quantum recovery claim. The gain-four clean-fibre
repetition law is a proper restricted experiment; its constancy of beta_4
and its nine-edge supplement do not hold on this reported-zero fibre.

Only this own persistent research folder and the required sshx completion
files were written. No repository mutation, checkout, Lean build, external
message, delegation or other owner's files were used as a write target.
No worktree, download or build product was created. Source, proof, replay,
provenance and exact verification output are retained deliverables; the
exploratory script is removed at closeout.
```

$\square$

## 75. Provenance and scope

The untrusted zero reported prefix on each original gain-four mask has an exact sparse-current classification. Four substitutions require 26 fixed supplemental reads for each stated nonconstant target, while a single adaptive policy recovers the full current and Hodge response within 18.

The exact adaptive cap and positive-error minimax curve of arbitrary corrupted prefixes remain open.

Proof SHA-256 `3d0821450138f4100afcad3e97bb550dfc58f6896c04c9c880ccf28e762d9b28`.

Independent audit SHA-256 `8d2cfc1376cc3d874d290d1c9d7f01cc83be43e33dc84af20e92ec754b21c40f`.

[Requests #1067](https://github.com/the-omega-institute/trureturing-requests/issues/1067)

## 追加锚（本行以下为增补区）

## 76. An adaptive lower bound for the untrusted zero prefix

**theorem 76.1 (adaptive cap thirteen and fixed-world risk).** Keep the original mask, ambient simplicial complex, and reported-zero 65-edge prefix from Theorem 74.1. For either complementary 29-edge circuit and every $k\ge3$, a private policy with an almost-sure cap of twelve new original-coordinate reads has worst-fixed-world error at least $1/27405$ on each of the following targets. The targets are the coefficient Bockstein $\beta_{2^j}$ for $2\le j\le k$, the gain modulo $2^k$, the full current, and the entire ambient Hodge response. This holds under either the exact-four or the at-most-four substitution convention. The adaptive zero-error cap for the full experiment lies in $[13,18]$. The four-input family used for the lower bound has exact cap thirteen even for full current.

**Proof.** Use the oriented circuit $c$ and the circulation $d_a$ in §74. Their gains are $4$ and $2$. The only retained nonzero edge of $d_a$ is $V_a$, where its coefficient is $1$. In the known signed coordinates of the 29-edge circuit, $c$ is constant $1$ and $d_a$ is the indicator of the first fourteen edges $I$. Write $J$ for the fifteen remaining edges. The integer current
$$
z_{xy}=y c+(x-y)d_a,\qquad x,y\in\{0,1\},
$$
has normalized letters $x$ on $I$ and $y$ on $J$. Its gain is $2(x+y)$ and the zero prefix consumes $\mathbf{1}_{x\ne y}$ substitutions. For each current, fix every received word obtained by flipping exactly $r_{xy}=4-\mathbf{1}_{x\ne y}$ of the 29 signed letters and reporting zero on every other ambient coordinate. There are $2\binom{29}{4}+2\binom{29}{3}=54810$ worlds. Every flipped letter and every forced prefix substitution differs by a unit modulo $2^k$. The interchange of $c,d$ as vertex names in the original graph gives the other circuit and transports the construction edge by edge.

Under any deterministic policy, a history fixes its physical queries. Let $n_I,n_J$ count queried edges in the two regions and $o_I,o_J$ count the respective ones. The disagreements in input order $00,01,10,11$ are
$$
(e_{00},e_{01},e_{10},e_{11})
=(o_I+o_J,\ o_I+n_J-o_J,\ n_I-o_I+o_J,\ n_I+n_J-o_I-o_J).
$$
At depth $t=n_I+n_J$, the exact number of worlds at input $xy$ consistent with the history is $\binom{29-t}{r_{xy}-e_{xy}}$, where an invalid lower argument gives zero. The queried disagreement positions are forced, and the remaining flips are chosen among the unqueried physical coordinates. This also shows that the minimization can use counts alone. Every choice of a fresh coordinate of the same region has exactly the same descendant counts. Either region is available at every nonterminal history of depth less than thirteen. Constant reports outside these two regions can be supplied internally, and early answers can be padded with ignored fresh queries to the fixed horizon.

Give each world equal weight. The minimum terminal error count is the total consistent mass less the largest mass with a common target label. Before the horizon, sum the error counts of both reply branches and minimize over the two possible query regions. The branches partition the static worlds at the node. Induction on the remaining depth proves the recurrence, including its lower bound for policies whose choices depend on coordinate identities and reply order. In input order $00,01,10,11$, the $\beta_4$ labels can be encoded as $0,1,1,0$ because the gains are $0,2,2,4$ and the coefficient map is the one from §74. The full-current labels are $0,1,2,3$. The following complete integer replay evaluates both cases.

```python
from functools import cache
from math import comb

def minimum_errors(horizon, labels):
    allowances = (4, 3, 3, 4)

    @cache
    def solve(read_i, read_j, ones_i, ones_j):
        if read_i + read_j == horizon:
            errors = (ones_i + ones_j, ones_i + read_j - ones_j,
                      read_i - ones_i + ones_j, read_i - ones_i + read_j - ones_j)
            mass = [0] * (max(labels) + 1)
            for label, allowance, observed in zip(labels, allowances, errors):
                if observed <= allowance:
                    mass[label] += comb(29 - horizon, allowance - observed)
            return sum(mass) - max(mass)
        return min(
            solve(read_i + 1, read_j, ones_i, ones_j)
            + solve(read_i + 1, read_j, ones_i + 1, ones_j),
            solve(read_i, read_j + 1, ones_i, ones_j)
            + solve(read_i, read_j + 1, ones_i, ones_j + 1),
        )

    return solve(0, 0, 0, 0)

assert [minimum_errors(h, (0, 1, 1, 0)) for h in (10, 11, 12)] == [132, 26, 2]
assert minimum_errors(13, (0, 1, 2, 3)) == 0
```

Intersect the probability-one cap events over the 54810 worlds. For almost every private seed the deterministic error count on this family is at least two. After integration some single world has risk at least $2/54810$, independently of the realized seed. Each listed gain precision determines the parity label. Full current determines its gain, and the ambient Hodge response is $(I+2\Delta_1)i(z)$, where the original current is included by $i$. The inverse $\sum_{m=0}^{k-1}(-2\Delta_1)^m$ recovers $i(z)$ modulo $2^k$ on the entire ambient edge module. These deterministic output maps transfer the lower bound. The zero at depth thirteen gives a deterministic attaining policy for the four-input family by keeping a minimizing query at every nonterminal node. The full experiment inherits the cap eighteen from Theorem 74.1. $\square$

## 77. Source and remaining adaptive gap

The geometry, coefficient map, and four-input construction are from §§74–75 at [Theory edff1d53e830](https://github.com/the-omega-institute/trureturing-source-theories/blob/edff1d53e830ae00a4143ec25628b0df0301b84a/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_II.md#74-original-coordinate-recovery-after-an-untrusted-zero-prefix). The new part is the weighted decision-tree calculation on the static family and its quantitative transfer to all the original targets. The full-fibre adaptive cap and its positive-error minimax risk remain open. The prefix hypothesis here is that the 65 reported coordinates are zero.

## 追加锚（本行以下为增补区）

## 78. Fifteen reads for current and the entire ambient response

**theorem 78.1 (nineteen-state physical obstruction).** Keep Theorem 74.1's original simplicial complex, integer boundaries, gain, connection, unit conductances, and untrusted reported-zero prefix of 65 mask edges. For either complementary circuit and every $k\ge3$, a private adaptive policy with additional cap fourteen almost surely on each fixed legal world has worst-fixed-world error at least $1/1497328$ for the full residue current and for the entire ambient response $(I+2\Delta_1)i(z)$. This holds with exactly four substitutions and with at most four. Their uniform pointwise-zero-error adaptive caps for the full experiment therefore lie in $[15,18]$, or $[80,83]$ including the prefix. The finite static family defined below has exact cap fifteen for these two targets and exact cap thirteen for each $\beta_{2^j}$, $2\le j\le k$, and the gain modulo $2^k$. A thirteen-read policy on that family even recovers its integer gain. For the full experiment the latter targets retain the interval $[13,18]$ and §76's cap-twelve error bound $1/27405$.

**Proof.** Use the actual integral circulations $c,d_a,d_b$ from §74. On $C_1$, the oriented 29-edge traversal is
$$
 U_{ad},-V_d,Q_{db},-L_{ab},Q_{ac},V_c,U_{cb},-P_{ab},
$$
with lengths $4,1,5,4,5,1,4,5$. Normalize each queried original coordinate by its known traversal sign. The first fourteen edges run from upper $a$ to lower $a$. Closing with $V_a$ gives $d_a$. The reversed arc from position ten to position twenty-four closes with $V_b$ and gives $d_b$. Thus their integer boundaries vanish, their only retained coefficients are respectively $V_a=1$ and $V_b=1$, and their gains are $4,2,-2$ for $c,d_a,d_b$. Gain counts one distinguished segment on each $U,Q$ path. The verticals $V_a,V_b$ are the shared original edges. Interchanging source vertices $c,d$ gives the literal construction on $C_2$.

Let
$$
 T=\{(u,v,w,x)\in\{0,1,2\}^4:u+w=v+x\text{ as integers}\},\qquad
 z_t=xc+(u-x)d_a+(x-w)d_b.
$$
There are $1^2+2^2+3^2+2^2+1^2=19$ inputs. Their normalized letters on the four regions $[0,10),[10,14),[14,24),[24,29)$ are $u,v,w,x$, with physical capacities $(10,4,10,5)$. Their only possibly nonzero retained coefficients and their gains are
$$
 V_a=u-x,\qquad V_b=x-w,\qquad H(z_t)=2(u+w).
$$
Put $s_t=\mathbf1_{u\ne x}+\mathbf1_{w\ne x}$ and $r_t=4-s_t$. For each input fix every complete received word that reports zero on the retained prefix and off the mask, and replaces exactly $r_t$ circuit letters by either of the other two ternary letters. These are all fixed worlds before any policy or private seed. Nonzero differences have absolute value one or two, so each word has exactly four actual residue discrepancies for every $k\ge3$. Distinct inputs remain distinct modulo $2^k$. The residual budgets occur with multiplicities $(3,12,4)$ for $r=4,3,2$, giving
$$
 N=3\binom{29}{4}2^4+12\binom{29}{3}2^3+4\binom{29}{2}2^2=1497328.
$$
The world is the pair consisting of its input and complete received word; within each input the discrepancy support and alternative letters are unique. Hence this count has no duplication.

For a particular adaptive history of $m\le15$ fresh circuit reads, let $e_t$ be its observed discrepancies from input $t$. Exactly
$$
 \binom{29-m}{r_t-e_t}2^{r_t-e_t}
$$
worlds of that input realize the history, taking an invalid binomial as zero. Indeed the observed disagreements are forced and the remaining discrepancies can occupy any unread coordinates. Since $29-m\ge14>4$, feasibility is exactly $e_t\le r_t$. This counts members of the already fixed family. Matching a deterministic policy's replies at its recorded physical coordinates forces the same choices inductively, including choices that depend on identities or order. Consequently the sufficient state consists of the remaining capacities and residual candidate budgets; every fresh coordinate in a given region has the same successor problem. Queries outside the circuit give constant zero on this family and can be simulated internally. Early stopping can be padded with ignored fresh circuit reads.

At a monochromatic candidate state the target is known. Otherwise, with no remaining reads it is unknown. At any other state, recovery is possible precisely when some region with positive remaining capacity has all three reply successors recoverable. The short replay below evaluates this exact recurrence, without an external certificate: current loses at fourteen and wins at fifteen; parity of $u+w$ loses at twelve, while the integer sum wins at thirteen. It explicitly decrements each physical capacity. Its sole additional losing rule is the following pair bound. For two surviving inputs with distinct target labels and residual budgets $a,b$, let $d$ be the total remaining capacity in regions where their predictions differ. If $\min(h,d)\le a+b$, both can survive any future policy: answer their common prediction on equal regions, and on a differing region choose one prediction, charging one error to the other while it has budget. At most $\min(h,d)$ such charges occur. Exact-four completion remains available at the audited depths. Hence this pair bound is valid, and induction on $h$ proves the replay's Boolean answers. Choosing a successful region at each winning state and the first unread physical edge of that region constructs the attaining policy.

For a private cap-fourteen policy, intersect its probability-one cap events over the finite $N$ worlds. For almost every seed its deterministic restriction fails on at least one world, since the current root loses. Thus $\sum_w\Pr(\mathrm{error}\mid w)\ge1$, and one single fixed world has risk at least $1/N$. Its choice can depend on the policy's law, never on its realized seed. This proves the full-experiment lower bound in either substitution convention. The winning strategy proves the restricted upper bound; the global upper bound eighteen remains Theorem 74.1.

Use the original entire ambient matrices $\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T}$. For every $k$,
$$
 G_k=\sum_{m=0}^{k-1}(-2\Delta_1)^m,\qquad
 (I+2\Delta_1)G_k=G_k(I+2\Delta_1)=I-(-2\Delta_1)^k=I\pmod{2^k}.
$$
The last power has every entry divisible by $2^k$. Applying $G_k$ to a correct entire response and restricting recovers the current; conversely the current gives the response by zero extension and $I+2\Delta_1$. These deterministic output maps preserve the static word, seed, and read count, including all off-mask output entries. They prove both Hodge conclusions on the original complex, without assuming a numerical surrogate for its triangles or treating outputs as input observations.

Finally the original triangle chain $F$ satisfies $B_2F=2^k u_0$, with $[u_0]$ of exact order $2^k$. The original coefficient connecting map gives
$$
 \beta_{2^j}(H[F\bmod2^j])=2^{k-j}H[u_0].
$$
Thus the coefficient target determines exactly $H\bmod2^j$. On this family its partition is $(u+w)\bmod2$ for $j=2$, $(u+w)\bmod4$ for $j=3$, and the five integer sums for $j\ge4$. Gain modulo $2^k$ has the second partition when $k=3$ and the five-sum partition when $k\ge4$. Each target determines parity; each is determined by the integer sum. The replay therefore proves exact restricted cap thirteen for all of them. They do not inherit the nineteen-current obstruction at fourteen. §76 supplies their already merged quantitative cap-twelve bound, which is preserved. $\square$

## 79. Pinned sources and standalone replay

The geometric and ambient antecedents retain The Omega Institute and prior authors' attribution and CC-BY-4.0 notice. The exact source pins are Theory `edff1d53e830ae00a4143ec25628b0df0301b84a` for original-volume Physical model and Theorem 39.1 and this volume §74; and `5f79bb0ada49b380cba8bf52a776aef9911a21c2` for the merged §§76–77. At the former pin, the original-volume SHA256 is `474937a9343222180168a826ffcc479e86db0c1050de3de7e0723675a7a30717` and this volume's is `e381e11443a029e36c67fe0f5caef9662588fb538987e66872fc9d30bccce927`; at the latter pin this volume's is `c4e5580b959b370b471430c69eadfcd21a99528cc6079c42b5a625bb64f875df`. The nineteen-state extension and its finite capacity analysis are the new scope. The full-fibre exact optimum and positive-error minimax curve remain open.

Save the following as a Python file and run `python3 -I -B` on it. It uses only the standard library and writes nothing. Output is `PASS 1497328 current caps 14/15: False/True; parity cap12: False; sum cap13: True`. The proof above justifies its finite states and pair bound; it needs no author program or certificate file.

```python
from functools import cache
from itertools import product
from math import comb

T = tuple(t for t in product(range(3), repeat=4) if t[0]+t[2] == t[1]+t[3])
C = (10, 4, 10, 5)
R = tuple(4-(u != x)-(w != x) for u, v, w, x in T)
assert len(T) == 19
N = sum(comb(29, r)*2**r for r in R)
assert N == 1497328

def recoverable(H, label):
    @cache
    def W(c, live):
        if len({label[i] for i, r in live}) <= 1:
            return True
        h = H-29+sum(c)
        if h == 0:
            return False
        if h <= 8 or len(live) <= 4:
            for p, (i, a) in enumerate(live):
                for j, b in live[:p]:
                    d = sum(c[q] for q in range(4) if T[i][q] != T[j][q])
                    if label[i] != label[j] and min(h, d) <= a+b:
                        return False
        queries = sorted((q for q in range(4) if c[q]), key=lambda q: (
            max(sum(T[i][q] == a for i, r in live) for a in range(3)),
            -c[q], -q))
        for q in queries:
            nc = tuple(n-(p == q) for p, n in enumerate(c))
            children = [tuple((i, r-(T[i][q] != a)) for i, r in live
                              if r >= (T[i][q] != a)) for a in (2, 1, 0)]
            children.sort(key=lambda x: -len(x))
            if all(W(nc, child) for child in children):
                return True
        return False
    answer = W(C, tuple(enumerate(R)))
    W.cache_clear()
    return answer

identity = tuple(range(19))
parity = tuple((u+w) % 2 for u, v, w, x in T)
integer_sum = tuple(u+w for u, v, w, x in T)
assert recoverable(14, identity) is False
assert recoverable(15, identity) is True
assert recoverable(12, parity) is False
assert recoverable(13, integer_sum) is True
print('PASS', N, 'current caps 14/15: False/True; parity cap12: False; sum cap13: True')
```

## 追加锚（本行以下为增补区）
