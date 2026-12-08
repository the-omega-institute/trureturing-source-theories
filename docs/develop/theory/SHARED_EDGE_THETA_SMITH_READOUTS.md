# Sharp current readouts for the shared-edge theta

The exact fixed thresholds are $12t+8$ queries for the joint detour totals and $2m(2t+1)+\tau(J)$ for the full residue current or the scalar gain and its integral mark. Here $m$ is the number of source edges, $\tau(J)$ is the vertex-cover number, and the bounds hold for every $t\ge1$ and every prime $p$ and integer $k\ge1$ over $\mathbb Z/(p^k)$. With four substitutions, the exact adaptive scalar threshold on simple triangle-free sources with $m\ge1$ is $10m+5$ for odd $p$ and $k\ge2$. The simplicial realization carries both a correctable CSS erasure for $k\ge2$ and surjective based $A_5$ holonomy on the same physical mask.

## Physical model

Fix a prime $p$ and integers $k\ge1$ and $t\ge1$. Let $J$ be a theta with three internally vertex-disjoint paths $B_0,B_1,B_2$ from $a$ to $b$, of lengths $1,r_1,r_2$ with $r_i\ge2$, and with arbitrary trees attached to its vertices. Orient the paths from $a$ to $b$ and the tree edges arbitrarily. The adaptive theorem will allow an arbitrary finite simple triangle-free $J$.

For each source vertex create upper and lower copies with a vertical oriented from lower to upper. Replace each source edge $e$ by four private paths oriented as $e$. In order $U_e,P_e,L_e,Q_e$ these run in the upper, upper, lower and lower layers, with lengths $(t,t+1,t,t+1)$. The mask $G$ consists of all horizontal and vertical edges, with each segment a separate physical coordinate. Give one segment on each $U_e$ and $Q_e$ gain one in its oriented direction and every other edge gain zero. Write $U_e,P_e,L_e,Q_e$ also for the signed coefficients, constant along a path by conservation. Let $D$ be the head-positive incidence of $J$, let $T_e=U_e+P_e+L_e+Q_e$, and let $S_e=U_e+P_e$. The conservation equations are

$$
DT=0,\qquad V=-DS,\qquad H=\sum_e(U_e+Q_e).
$$

On a theta, $T=0$ on each tree edge by leaf elimination. The value of $T$ is constant $x_i$ on $B_i$ and $x_0+x_1+x_2=0$. Thus $(x_1,x_2)$ are the coefficients in the source circuit basis $B_1-B_0,B_2-B_0$.

The input is an integral circulation supported on $G$, and a probe sees a signed residue in $R=\mathbb Z/(p^k)$. Write $c=p^{k-1}$. A full substituted word differs from the honest word in at most $t$ physical coordinates. The input and this word are fixed before any private seed. Each edge can be queried once. Honest ambient values outside $G$ are zero. A compatible adaptive prefix extends to a full static word for each candidate by taking honest replies elsewhere. A fixed readout determines its target exactly when every pair with distinct target values has Hamming distance at least $2t+1$. The converse uses the triangle inequality, and necessity follows by splitting at most $2t$ differing coordinates into two sets of size at most $t$ to make a common reply. These statements also give lower bounds for zero-error randomized hard caps. There are only finitely many residue inputs and substituted words on a fixed finite graph, so a seed in the intersection of their probability-one events works for them all. The model permits every prior on these static inputs and words.

Every residue circulation lifts to an integral one. Expand $T$ in a source fundamental-cycle basis by subtracting a circuit with the appropriate coefficient at each non-tree edge. The remaining forest current vanishes by leaf elimination. Lift the coefficients of that expansion, then lift $U,P,L$ independently, take $Q=T-U-P-L$ and take $V=-DS$ over the integers. This argument also applies to disconnected sources, using a spanning forest.

## Theorem 1. Exact fixed joint detour threshold

The minimum fixed size for recovering $(x_1,x_2)$ or testing whether both entries vanish is $12t+8$. It is also the minimum for recovering $(cx_1,cx_2)$ or testing their joint vanishing. Every optimal set is horizontal and uses a common count $w(e)$ on all four paths of each core row. Its branch sums are $(t,t+1,t+1)$ in the order $B_0,B_1,B_2$, and it uses no tree queries.

For each layer and row take the lesser of its two horizontal query counts and sum these minima on each branch to obtain $W_i$ in that layer. For each pair $i,j$, the cycle that takes $B_i$ forward and $B_j$ backward solely in that layer can use a cheapest path on each row. It has distance exactly $W_i+W_j$ from zero and changes at least one detour coordinate by a unit. The unit witness also works after multiplication by $c$. Hence every pair sum is at least $2t+1$ in each layer. The sum of the three weights in a layer is at least $3t+2$ by integrality, and the number of horizontal queries there is at least twice that sum. This forces at least $4(3t+2)$ queries. At equality no queries lie outside the core horizontals.

For any horizontal set let $w(e)$ be the minimum count among its four paths and $W_i=\sum_{e\in B_i}w(e)$. Its exact distance for the joint target is $\min_{i\ne j}(W_i+W_j)$. Different totals change at least two branches, and some path must change on each row of each changed branch. For the reverse bound put unit totals $+1,-1$ on the minimizing branches, route each row's total through a cheapest path and take $V=-DS$. This unit witness works for the zero tests and the scaled pair as well. At optimal size the sum of the four-path minima is at least $3t+2$, so equality in the physical count forces all four counts equal on each row. Since $W_i+W_j\ge2t+1$ and $\sum W_i=3t+2$, each weight is at most $t+1$ and the weights are a permutation of $(t,t+1,t+1)$. The shared edge has weight at most $t$. Conversely these weights suffice. One assignment uses $t$ on the shared edge, and $t$ and one on the first two rows of each detour.

For a direct decoder, group the four replies at each copy index on a row and add them. The groups are disjoint and each wrong sum spends at least one physical substitution. This gives repeated observations of $x_i$ with list sizes $(t,t+1,t+1)$. If $M_i(v)$ is the multiplicity of $v$ on branch $i$, find a triple with zero sum and $\sum_i(W_i-M_i(x_i))\le t$. It exists and is unique by the distance bound. Every feasible triple uses observed values on at least two branches because two missing coordinates alone cost more than $t$. Enumerating two observed values and inferring the third gives a polynomial number of ring operations, including when the modulus is supplied in binary.

For a single chosen detour coordinate $x_i$, the exact fixed cost is $8t+8$ if $r_i=2$ and $8t+4$ if $r_i\ge3$, also for its scaled mark and either zero test. In each layer only the two witnesses pairing $B_i$ with the other branches are needed. They give a total layer weight of at least $2t+1$ and, if $r_i=2$, the bound $W_i\le 2t$ raises the total to at least $2t+2$. Common four-path row weights attain these bounds. Use weight $2t$ on $B_i$ and one on each other branch in the length-two case, and put $2t+1$ entirely on $B_i$ in the longer case. Each time $x_i$ changes some other branch changes, so the required distance follows.

For a set that includes verticals, label one segment on each of the four paths of a chosen row of $B_1$ by $(1,0)$ and similarly label a row of $B_2$ by $(0,1)$. All other edges have label zero. The distance for the joint detour readout is the minimum queried weight of a simple mask circuit of nonzero label sum in $R^2$. Indeed a difference can be decomposed into oriented fundamental circuits within its own nonzero support. If its label sum is nonzero some circuit has nonzero label sum and weight no greater than that of the difference. Each such circuit is an integral input that can be compared with zero.

## Theorem 2. Exact fixed full current and scalar threshold

The exact fixed size is $2m(2t+1)+\tau(J)$ for the full residue circulation, $H$, $cH$, the zero test of either scalar, and the marked triple $(cx_1,cx_2,cH)$ or its joint zero test. An optimum from Theorem 1 extends to this size. For the bare shared-edge pair of triangles the two sizes are $12t+8$ and $20t+12$. An adaptive full-current upper bound is $2m(2t+1)+1$.

A connector traverses the two horizontal paths in a single layer of one row in opposite directions. It has gain $\pm1$ and exactly $2t+1$ segments, all mandatory even for the scalar zero tests. A rectangle traversing $U,L$ in opposite directions and closing with both endpoint verticals also has gain $\pm1$. Its horizontals give only $2t$ hits, so a vertical is required at one endpoint. The chosen verticals therefore form a source vertex cover. These witnesses have zero source total and distinguish the marked triple from zero in its third coordinate. On the five-edge bare pair of triangles the two shared endpoints form a cover, and degree at most three rules out a cover of size one.

Read all horizontals and the verticals of a minimum cover. Use Theorem 1 to find the totals, with zero on tree edges. On each row list tuples of that total disagreeing with at most $t$ horizontal replies. Any candidate has observed values on at least three paths, since two absent path values cost at least $2t>t$. Enumerate three and infer the fourth. Two distinct tuples of fixed total differ on at least two paths, with distance at least $2t$. If two fit the replies, all candidates cost exactly $t$, and any pair differs only on the two paths of length $t$, namely $U,L$. Thus at most one row is ambiguous. Its true row spends all $t$ substitutions, leaving a truthful cover vertical at one endpoint. The decoded rows and $V=-DS$ determine $S_e$ there with unit coefficient. All candidates share $P_e,Q_e$, so this fixes $U_e,L_e$ and hence the entire current. The operations are polynomial in the number of observed values. If the endpoint query is chosen after the horizontal stage, a single vertical suffices whenever ambiguity occurs.

## Theorem 3. Exact adaptive scalar threshold for four substitutions

Let $t=4$, $p$ be odd, $k\ge2$, and $J$ be finite, simple and triangle-free with $m\ge1$ edges. Each of $H$, $cH$ and the zero test of either scalar has exact adaptive hard cap $10m+5$, also under zero-error randomization in the static model. For a shared-edge theta this applies when both detours have length at least three, with all its tree attachments. The adaptive argument treats scalar gain. The fixed theorem covers the joint detour readout, the full marked triple and the bare pair of triangles.

Read one copy of each path on every row and let $F$ be the vector of reported sums. At each stage, enumerate compatible residue circulations with at most four discrepancies to test uniqueness of $T$. If $T$ is already unique, flag each wrong-sum row at length four. For every other row, continue in the order below, stopping at the first repeat that disagrees with its first reply.

```text
U P L Q U L Q U P Q
```

When the first stage leaves $T$ ambiguous, reserve $e$ if $DF=\delta D_e$ for $\delta\ne0$, with $D_e$ the incidence column of $e$. The two nonzero positions identify at most one edge by simplicity, also over the residue ring. Screen every unreserved row by repeats alone. Before screening a reserved row, test uniqueness again. If totals are unique and its sum is wrong, flag it at four. In all other cases use the repeat screen there.

This schedule guarantees the following property. A row whose first sum is wrong can go beyond four only if each compatible candidate with that wrong sum has a discrepancy outside the row. For an unreserved row $f$, a candidate agreeing everywhere else would have caused $DF=(F_f-T_f)D_f$ and reserved $f$. For the deferred row, suppose such a candidate exists with wrong first sum. All other rows are then unanimous with their sums correct for that candidate. Any different total differs on at least four rows, since the support of a nonzero source circulation has minimum incident degree two on its nonisolated vertices and therefore contains a cycle. At least three changed rows lie outside the reserved edge. The other candidate has at least two discrepancies on each of those unanimous rows, exceeding four. So the totals are unique before the reserved row is screened, and the wrong sum triggers a flag at four.

*Ambiguous totals after screening.* Compare two compatible circulations with different totals. A changed unanimous row costs at least two combined discrepancies because every path has at least two copies. A changed flagged row also costs at least two, since each candidate disagrees with at least one reply. Every differing support has at least four rows and the combined budget is eight. The support is exactly a four-cycle, each changed row costs exactly two combined, and there are no discrepancies elsewhere. Every candidate can be paired with one of different totals, and so each has spent all four errors.

Every flagged row costs one per candidate, and all paths except the flagged one are truthful. A disagreement on the third copy determines that coefficient by majority. A disagreement on the second copy occurs by position nine, so a third copy fits within ten probes and is truthful. On a changed unanimous row, one candidate has the reported sum, since both having a wrong sum would cost at least four combined there. The candidate with the correct sum equals the reported row, since a change at fixed sum costs at least four. The other changes only one of $P,L$, the two paths with two copies. Thus the unanimous gain is correct for every candidate. This exit costs at most $10m$. In particular it can leave detour totals ambiguous even when the gain is zero. On a source square, compare zero with a unit circuit wholly on the $P$ paths, reporting the circuit on both copies of two rows and zero elsewhere. Each input fits with four substitutions, and both have gain zero.

*Unique totals after screening.* Use the following local bounds with the now-known row total $K$. A local budget counts row disagreements and discrepancies on any endpoint verticals used. Normalize an endpoint vertical at vertex $v$ by applying $-\sigma(r+O_v)$ to raw reply $r$, where $\sigma=D[v,e]\in\{-1,1\}$ and $O_v$ is the known upper incidence from other rows. The ideal value is $W=U+P$. The caps include all prefix probes.

| Flag | Budget | Available endpoint verticals | Cap |
| --- | --- | --- | --- |
| Sum flag at four, or first repeat flag with correct initial sum | 4 | 2 | 15 |
| Sum flag at four, or first repeat flag with correct initial sum | 3 | 1 | 12 |
| Sum flag at four, or first repeat flag with correct initial sum | 2 | 0 | 10 |
| First repeat flag with wrong initial sum | 3 | 0 | 12 |
| First repeat flag with wrong initial sum | 2 | 0 | 10 |

Charge one discrepancy to each flagged row and two to each wrong-sum unanimous row. With any positive charge, all unflagged correct-sum rows are fully determined, since changing one costs at least four plus outside evidence. If the total charge is zero, all gains are correct as reported because a change in gain at fixed sum costs at least five. A sole flag is ordinary by the reservation property and can use both endpoint verticals at cap 15. For two flags and no other evidence, each local budget is at most three. By simplicity each flag has an endpoint outside the other flagged row, so the two ordinary completions can use distinct normalized probes. Wrong-sum repeat flags at this budget use no vertical. For at least three flags or a charge-two row, each flagged row has budget at most two. Outside charges bound the combined cost of the local row and any used verticals because those charges count only horizontal discrepancies on other rows.

A wrong-sum unanimous row has budget at most three. With outside evidence that follows by subtracting the evidence. With no outside evidence, the reservation property guarantees an actual discrepancy outside the row. At budget two, both gain paths of count three are correct. At budget three, exactly one path has a coefficient different from its consensus. Probe the fourth $U$. If it agrees, $U$ is correct. Probe $Q$ again, using a second extra $Q$ only on disagreement. Two extra disagreements certify that $Q$ is changed, as an unchanged $Q$ and a change on a different path would cost at least four. Either extra agreement certifies the consensus, since changing $Q$ already costs three. The changed coefficient is truthful on its extra probes. If the fourth $U$ disagrees, $Q$ cannot be changed. Probe one more $P$ and $L$, stopping on disagreement. Such disagreement rules out a changed $U$, as its old copies would spend all three errors. If both agree, a change of $P$ or $L$ would cost three on that path plus the fourth $U$, so the new $U$ is truthful. This rule costs at most 13. At most one wrong-sum unanimous row can have budget three since two such rows already charge two apiece. Summing the row caps gives excess over $10m$ of at most five for a sole flag, four for two flags, or three from a wrong-sum unanimous row.

*Lower bound.* Follow a zero transcript and let $B$ be the first query by which each connector and each direct/direct and alternate/alternate rectangle has five hits. Each is a unit-gain witness, so a correct policy must reach $B$. The connectors are disjoint and force $B\ge10m$. If $B\ge10m+1$, take a witness with fifth hit at $B$. Follow zero through $B-1$ and that witness afterwards. Through $B+3$ both the witness and zero are compatible, forcing at least $B+4$ queries.

If $B=10m$, every connector has exactly five hits and there are no verticals in the prefix through $B$. The two rectangles force exactly five hits on the two direct paths together and on the two alternate paths together. The four counts are therefore $(a,b,b,a)$ with $a+b=5$ and $1\le a,b\le4$. On the pending probe $B$ of path $j$, reply $+1$ in path orientation. Either of the two row circuits with $+1$ on $j$ and $-1$ on one of the opposite-gain paths now fits with four errors. Their physical supports away from $j$ are disjoint. During the next four probes give $+1$ on $j$ until the first probe outside it, then choose a circuit that reads zero there and follow it. Through $B+4$ that circuit fits, and so does zero since at most four of the five new replies are nonzero. If all four probes stay on $j$, it was an alternate path with count one at $B$. The same-gain partner also had count one, and the zero-gain row circuit using $+1$ on $j$ and $-1$ on that partner fits with one discrepancy. An opposite-gain circuit still fits. Both continuations require at least $B+5$ queries. The gain-zero and unit-gain alternatives also have distinct scaled scalar zero status.

*Verification of the local bounds.* For known $K=T_e$, write

$$
(U,P,L,Q,W)=(x,w-x,y-w,K-y,w),\qquad U+Q=K+x-y.
$$

Translate the four potentials $(0,x,y,w)$ by $(0,u,u+p_0+\ell,u+p_0)$, where $u,p_0,\ell$ are the first $U,P,L$ replies. This makes those replies zero as potential differences. Use the signed reply $K-Q$ for the fourth type. At a wrong initial sum its normalized first value is the nonzero symbol $q=K-F_e$, and the expected repeat on $Q$ is then $q$. Other repeated expectations are zero.

The verifier below works with families of feasible potential systems. Each system stores connected components, relative offsets as integral forms in reply symbols, and a count of skipped equations. An equation across components can be imposed by joining them with the given offset. Within a component it forces a form. Each branch keeps the possible matches and all skips within budget, retaining the least cost for identical systems. For an actual evaluation of the symbols, this union represents precisely the feasible tuples, since any feasible tuple skips only its mismatches. The search declines a probe if two distinct forced forms have an unresolved equality. Otherwise each reply either equals a unique forced form or introduces a fresh symbol different from all forced forms. The inequalities stored by the verifier are exactly differences witnessed to be nonzero, up to sign. Thus every actual reply follows a certified branch even when some ring elements are nonunits. Extra symbolic branches only strengthen the check. When all feasible systems give the same formal value of $x-y$, evaluate it and undo the translation to return $H$ on the row. An empty family is an infeasible transcript. Recursion on remaining depth proves that a successful search specifies a legal adaptive strategy. The capacity of $W$ counts available distinct endpoint probes.

The following standard-library Python block gives the full finite verification. A successful run verifies the seven ordinary flag lengths for each of the two vertical budgets and 37 horizontal completions, including both formal equalities and fresh replies at wrong-sum flags.

```python
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, zip_longest

# Potentials (0, x, y, w). Probe types are U, P, L, -Q, W, then the target.
PAIRS = ((1, 0), (3, 1), (2, 3), (2, 0), (3, 0), (1, 2))
CAPACITY = (4, 5, 4, 5, 2)
SCREEN = (0, 1, 2, 3, 0, 2, 3, 0, 1, 3)
ZERO = ()
INITIAL = tuple((node, ZERO) for node in range(4))


def trim(coefficients):
    coefficients = tuple(coefficients)
    end = len(coefficients)
    while end and not coefficients[end - 1]:
        end -= 1
    return coefficients[:end]


def add(left, right):
    return trim(a + b for a, b in zip_longest(left, right, fillvalue=0))


def neg(form):
    return tuple(-coefficient for coefficient in form)


def sub(left, right):
    return add(left, neg(right))


def sign_normal(form):
    return neg(form) if form and form[-1] < 0 else form


# A system stores the least vertex in each known component and offsets from it.
def difference(system, head, tail):
    root_head, offset_head = system[head]
    root_tail, offset_tail = system[tail]
    return sub(offset_head, offset_tail) if root_head == root_tail else None


def connect(system, head, tail, reply):
    root_head, offset_head = system[head]
    root_tail, offset_tail = system[tail]
    assert root_head != root_tail
    root_difference = add(sub(reply, offset_head), offset_tail)
    if root_head < root_tail:
        losing, winning, shift = root_tail, root_head, neg(root_difference)
    else:
        losing, winning, shift = root_head, root_tail, root_difference
    return tuple((winning, add(offset, shift)) if root == losing else (root, offset)
                 for root, offset in system)


def canonical(systems, budget):
    costs = {}
    for system, cost in systems:
        costs[system] = min(costs.get(system, budget), cost)
    return tuple(sorted(costs.items()))


def branches(families, probe, fresh, unequal, budget):
    """Return the possible replies and children or decline this probe."""
    head, tail = PAIRS[probe]
    forced = defaultdict(list)
    free = []
    for system, cost in families:
        value = difference(system, head, tail)
        if value is None:
            free.append((system, cost))
        else:
            forced[value].append((system, cost))
    values = tuple(sorted(forced))
    # Declining an unresolved collision makes the search conservative.
    if any(sign_normal(sub(left, right)) not in unequal
           for left, right in combinations(values, 2)):
        return None

    unnamed = (0,) * fresh + (1,)
    outcomes = []
    for reply in (*values, unnamed):
        children = [(connect(system, head, tail, reply), cost) for system, cost in free]
        children.extend((system, cost + 1) for system, cost in free if cost < budget)
        for value, systems in forced.items():
            if value == reply:
                children.extend(systems)
            else:
                children.extend((system, cost + 1) for system, cost in systems if cost < budget)
        if reply == unnamed:
            known = unequal | {sign_normal(sub(reply, value)) for value in values}
            outcomes.append((None, (canonical(children, budget), fresh + 1, known)))
        else:
            outcomes.append((reply, (canonical(children, budget), fresh, unequal)))
    return outcomes


def targets(families):
    return {difference(system, *PAIRS[-1]) for system, _ in families}


@lru_cache(maxsize=12000)
def strategy(remaining, depth, families, fresh, unequal, budget):
    possibilities = targets(families)
    if not possibilities or (len(possibilities) == 1 and None not in possibilities):
        return 'stop'
    if not depth:
        return None
    for probe in range(len(remaining)):
        if not remaining[probe]:
            continue
        children = branches(families, probe, fresh, unequal, budget)
        if children is None:
            continue
        shorter = consume(remaining, probe)
        if all(strategy(shorter, depth - 1, *child, budget) is not None for _, child in children):
            return probe
    return None


def consume(remaining, probe):
    return remaining[:probe] + (remaining[probe] - 1,) + remaining[probe + 1:]


def start(budget, verticals):
    """The first three queries are the spanning tree U, P, L, normalized to zero."""
    families = ((INITIAL, 0),)
    remaining = CAPACITY[:-1] + (verticals,)
    for probe in SCREEN[:3]:
        head, tail = PAIRS[probe]
        children = [(connect(system, head, tail, ZERO), cost) for system, cost in families]
        children.extend((system, cost + 1) for system, cost in families if cost < budget)
        families = canonical(children, budget)
        remaining = consume(remaining, probe)
    return remaining, families, 0, frozenset()


def verify_ordinary():
    for budget, cap, verticals in ((4, 15, 2), (3, 12, 1)):
        for length in range(4, len(SCREEN) + 1):
            state = start(budget, verticals)
            for index, probe in enumerate(SCREEN[3:length], start=4):
                remaining, families, fresh, unequal = state
                options = branches(families, probe, fresh, unequal, budget)
                assert options is not None
                expected = None if index == length else ZERO
                child = next(child for value, child in options if value == expected)
                state = (consume(remaining, probe), *child)
            assert strategy(state[0], cap - length, *state[1:], budget) is not None
        strategy.cache_clear()
        print(f'Seven ordinary flag lengths at budget {budget}, cap {cap}')


def verify_horizontal():
    checked = 0
    for budget, cap in ((2, 10), (3, 12)):
        for wrong in (False, True):
            state = start(budget, 0)
            for length, kind in enumerate(SCREEN[3:], 4):
                remaining, families, fresh, unequal = state
                options = branches(families, kind, fresh, unequal, budget)
                assert options is not None
                expected = None if wrong and length == 4 else (1,) if wrong and kind == 3 else ()
                remaining = consume(remaining, kind)
                for value, child in options:
                    if value != expected and not (length == 4 and (wrong or budget == 3)):
                        # The length-four budget-three case uses one endpoint.
                        assert strategy(remaining, cap - length, *child, budget) is not None
                        checked += 1
                    if value == expected:
                        state = (remaining, *child)
            if budget == 2:
                target, = targets(state[1])
                assert target == ((-1,) if wrong else ())
            strategy.cache_clear()
    assert checked == 37
    print(f'{checked} horizontal flag completions')


if __name__ == "__main__":
    verify_ordinary()
    verify_horizontal()
```

## Proposition 4. Transferring a core decoder across attached trees

Let a connected simple core with at least one edge have a static cap $b$ for full current, gain, scalar mark or its zero test, at any $t\ge1$. Attach trees with $b_F$ new edges and let $\tau_F$ be their minimum vertex-cover size using only noncore vertices. The cap transfers with surcharge $2b_F(2t+1)+\tau_F$. For the scalar targets, the unanimous-screen exit below has surcharge $2b_F(t+1)$.

The branch totals are zero. Read all branch horizontals and the cover verticals to decode the branches by the row-list argument of Theorem 2. An ambiguous branch uses a noncore endpoint, where every other incident upper contribution is known. This branch budget is also the exact fixed cost of decoding the branch gain, its mark or its zero test using only branch horizontals and noncore verticals. The same connector and rectangle witnesses force the whole horizontal set and the restricted cover.

For the faster screen let $a=\lceil(t+1)/2\rceil$ and $d=\lfloor(t+1)/2\rfloor$ and read counts $(a,d,d,a)$ on every branch row. Check that the copies agree and their row sums vanish. A gain change at fixed total affects at least two paths including one of $U,Q$, so it costs at least $a+d=t+1$. Each wrong estimated upper current spends at least $2d$ discrepancies on its row. On a failed screen fill out the unconditional branch readout.

On a core vertical add the estimated outside upper incidence to its raw reply. Each inaccurate branch estimate affects at most one core vertex and uses at least one already-spent branch discrepancy. Thus the resulting word has at most $t$ discrepancies for the isolated core circulation, including its actual core horizontal substitutions. The induced word on all potential core queries is fixed by the original static word and the completed branch phase. A randomized zero-error core policy can fix a common seed as above. For a gain or class output, add the recovered branch contribution. For zero testing, translate the core circulation and all its replies by the known branch gain times an integral gain-one connector, using an integer lift for the gain. This preserves every discrepancy and makes the new core gain equal to the full gain. To recover the full current use the unconditional branch readout, then combine the decoded rows and recompute the full verticals.

## Theorem 5. Same simplicial realization of the Smith marks, CSS erasure and flat holonomy

There is a finite simplicial complex $X$ with the stretched physical graph $G$ as its mask. In the scalar realization $H_1(X;\mathbb Z)=\mathbb Z/(p^k)$, generated by $[u]$, and the masked class is $cH[u]$. In the three-survivor realization the group is $(\mathbb Z/(p^k))^3$ with masked class

$$
c x_1[u_1]+c x_2[u_2]+cH[u_3].
$$

Both realizations can be equipped with a flat $A_5$ connection whose based holonomy from masked circuits is surjective. On each of these mixed-relator realizations the edge CSS code corrects erasure of $G$ for $k\ge2$, with one or three logical qupits respectively. For $k=1$ that erasure is uncorrectable. For source degree at most three the realization has uniformly bounded check weight. If also $k\ge2$, it admits refinements of growing quantum distance retaining the same physical mask coordinates.

*Integer presentation.* Pick a spanning tree of $G$ in its connected gain-zero subgraph. The upper $P$ paths, lower $L$ paths and all verticals connect the layer vertices, and each remaining gain-zero segment is connected to them. Orient the masked fundamental circuits $\gamma_j$ along their chords. Let $a_j$ be their vectors of gain sums for $H$ alone or for $(x_1,x_2,H)$. The labels for $x_i$ are those of Theorem 1. These vectors have bounded entries because each $x_i$ is supported on four marked segments and the $H$ gain on a fundamental circuit is the gain of its sole chord.

Extend $G$ to a graph $\Gamma$ by a path of private anchors beginning at a mask vertex. At the anchors put unfilled three-edge circles for the survivors and their auxiliary generators. Extend the tree along this path and along two edges of every circle. Each survivor $u$ has $k$ stages of digit relators for multiplication by $p$. With initial stage circle $x$ set $y=x$. For each binary digit $b$ of $p$ after its leading one, attach the word $y^2x^b z^{-1}$ with $z$ a fresh circle, then use $z$ as the new $y$. All excursions are based via the tree. Its relation $[z]=2[y]+b[x]$ is an integer unit pivot. Thus the successive stage ends represent $p^i[u]$. Write $u'$ for the stage-$k-1$ circle, using $u$ if $k=1$, and kill the stage-$k$ circle by one disc. Define the compensator $C(a)$ for a vector $a$ as the product of $(u')^{-a}$ over the survivor families in fixed order. The basic mask relation for $\gamma_j$ is $\gamma_j C(a_j)$.

*Mixed relators.* Choose distinct masked fundamental circuits $s,v$. Replace their basic mask relations by

$$
(sv)^2s^{-3}C(-a_s+2a_v),\qquad
s^3v^{-5}C(3a_s-5a_v).
$$

The exponent columns on $s,v$ form the matrix

$$
\begin{pmatrix}-1&3\\2&-5\end{pmatrix}
$$

of determinant $-1$. These columns preserve the mask inclusion $[\gamma_j]=c\sum_i(a_j)_i[u_i]$ on both replaced generators by integral elimination. The other mask columns are unit pivots, and each survivor's only remaining relation is $p^k[u]=0$. This gives the stated Smith factors.

Use right-to-left permutation composition. Put $S_0=(135)$ and $T_0=S_0^{-1}(12)(34)$ on the two chosen mask chords, with all other chords and tree edges assigned identity. Then $S_0,T_0,S_0T_0$ have orders $3,5,2$ respectively. For instance $T_0^{-1}=(12)(34)S_0=(1\,4\,3\,5\,2)$. Both replacement words have identity product, and every other relation has identity product as well. The group they generate has order a multiple of $30$, hence $30$ or $60$. An index-two subgroup would give a nontrivial map $A_5\to C_2$, which kills every 3-cycle although 3-cycles generate $A_5$. For the latter fact, pair transpositions in any even permutation. A pair sharing a point is a 3-cycle or the identity, and a pair of disjoint transpositions is a product of two 3-cycles. Thus the masked images generate $A_5$.

*Simplicial realization and flat connection.* Take $\Gamma$ times a finite interval of integer levels, triangulating each edge times a unit interval by a diagonal. Put one relator at each distinct positive level. For its cyclic rim walk $v_0,\ldots,v_{\ell-1}$ use private vertices $z_j$ and triangles $\{v_j,v_{j+1},z_{j+1}\}$ and $\{v_j,z_{j+1},z_j\}$ with cyclic indices. Fill the private polygon by removing alternating ears from its two ends in cyclic order. Adjacent rim vertices are distinct and $\ell\ge3$ for these words. Privacy of the $z_j$ means that only the rim is identified with the cylinder. Each attached disc contributes one relative two-dimensional generator whose connecting boundary is its signed rim word, and has zero relative first homology. The cylinder retracts to $\Gamma$. The relative sequence therefore yields the displayed abelian relations over both $\mathbb Z$ and $\mathbb F_p$. Van Kampen yields the word presentation of the fundamental group. Consequently the chord assignment descends to a representation of $\pi_1(X)$. Extend the bottom tree to a spanning tree of the whole one-skeleton, and assign to each edge the image of the based loop defined using that tree. The fundamental-group relation on every actual triangle gives identity transport around it. On the bottom mask the two selected based loops retain their products $S_0,T_0$. This flat connection uses the mixed-relator complex for which the marked abelian calculation was made.

*CSS erasure.* Put a $p$-level qudit on every actual edge. The CSS $X$ checks use the vertex-edge incidence, and the $Z$ checks use triangular boundaries over $\mathbb F_p$. They commute by $\partial_1\partial_2=0$. For $k\ge2$, the field presentation leaves the survivor classes independent and kills the image of every masked cycle because $p\mid c$. The survivor circles lie off-mask. A mask-supported $Z$ Pauli commuting with the checks is a masked cycle and has zero field homology class. A mask-supported $X$ Pauli commuting with the checks is a cocycle and evaluates to zero on the survivor basis, so it is a coboundary. Thus both are stabilizers up to phase. Paulis on the erased qudits span their operator space. Those failing to commute with a check compress to zero on the code space, and the centralizing ones compress to scalars. The error-correction criterion for the whole mask erasure follows. The number of logical qupits is the dimension of first field homology. At $k=1$ the integral unit-gain connector has a nonzero field mark, giving a supported nontrivial $Z$ logical.

*Locality and distance.* With source degree at most three, each mask vertex has degree at most seven. The anchor path, cylinder and word strips increase degree by bounded amounts. Indeed, at a single word level each word traverses only a bounded number of simple tree paths, fundamental circuits and circle excursions, because its exponents and gain entries are bounded. Each occurrence adds at most two private neighbors, and the alternating ears give bounded degree on the private polygon. Each level contains at most one relator. The binary stages use a number of auxiliaries polynomial in the mask size and $\log(p^k)$. Vertex stars and triangles have bounded size and every edge meets a bounded number of checks.

For $k\ge2$ and a power of two $L\ge4$, add $L$ empty cylinder levels, then subdivide each ambient edge into $L$ segments and each triangle by its compatible triangular lattice mesh. Each survivor has $L$ edge-disjoint representatives in the added levels. A nonzero cohomology class hits at least one edge of every representative for some survivor, giving $d_X\ge L$. In the ambient mesh any connected cycle support of fewer than $L/3$ edges lies in a coarse open star. Choose a coarse barycentric coordinate at least $1/3$ at some support vertex. It changes by at most $1/L$ along each fine edge and remains positive on the whole support. That open star contracts to its coarse vertex, so the support contributes zero homology.

To retain each original mask edge as a single coordinate, attach a collar from a disjoint coarse $G$ to its fine copy. First use $\log_2 L$ bisection bands. Over an edge $ab$ with upper copies $a',b'$ and midpoint $w$, the band has faces $\{a,b,w\},\{a,w,a'\},\{b,b',w\}$. Then use $L$ ordinary graph-cylinder bands over the fine mask, gluing the final upper graph to the ambient mesh. The collar retracts onto that final graph, fixing it, so the coarse bottom mask has the original integral marks and field image. The flat representation pulls back by retraction and subdivision. The bounded degree persists, since a band adds only a bounded number of neighbors per incident edge and triangular lattice subdivision has bounded degree. A connected support of fewer than $L/3$ edges cannot meet both the bisection bands and the ambient mesh. If it meets the bisection bands it is contained in the collar, whose field image vanishes. Otherwise project the ordinary bands into the fine mask with no support increase and apply the open-star argument. Every connected support component of a cycle is itself a cycle. Hence $d_Z\ge L/3$, while the disjoint representatives still give $d_X\ge L$.

## Proposition 6. Filling depth and folded Smith readouts

For an integral mask cycle $z$ and $j\ge1$, filling modulo $p^j$ in $X$ is equivalent to $[z]\in p^jH_1(X;\mathbb Z)$. Thus a nonzero masked class of Theorem 5 has order $p$, fills rationally, and fills modulo $p^j$ precisely for $j<k$. Raw precision $p^j$ with $j<k$ loses the unscaled gain and exact detour totals even with all physical probes. Field readings suffice for the scaled marks at the corresponding robust fixed thresholds.

Indeed a modular filling lifts to $z-\partial_2 f=p^j w$ over the integers, with $\partial_1w=0$ since the vertex group is torsion-free. The converse is reduction of that identity. In the displayed Smith groups the nonzero masked classes have valuation $k-1$ in at least one coordinate, proving the filling claims. For lower-precision readouts compare zero with $p^j$ times a connector or in-layer detour circuit of unit target. All raw answers agree modulo $p^j$. For the marks, multiplication by $c$ only uses the target modulo $p$, so the fixed decoders over $\mathbb F_p$ give the upper bounds with the same physical counts.

For an integer $d\ge1$, suppose the only retained quantities are $x_1+x_2$ and $x_1+(1-d)x_2$. The integer map has Smith factors $1,d$ by subtraction and a unit pivot. Put $s=\min(k,v_p(d))$. Its kernel over $R$ consists of $(-h,h)$ for $h\in p^{k-s}R$. If $s=0$ the two readings already suffice. If $s>0$ the two inputs zero and $p^{k-s}$ times a circuit on $B_2-B_1$ have the same retained values and distinct raw words. The minimum number of extra clean linear summaries is then one. The summary $\alpha x_1+\beta x_2$ works exactly when $p\nmid(\beta-\alpha)$, since it acts by that difference on the nontrivial kernel. A signed detour total supplies such a summary.

Raw coordinates on any edge set of a graph give a saturated image of the integral cycle lattice. An assigned vector extends precisely when its boundary sums to zero on each connected component of the graph of complementary edges, including isolated vertices. Summing incidence proves necessity, and routing the opposite boundary on a spanning forest of the complement proves sufficiency over the integers. This is a kernel of a map into a free group, so its nonzero Smith factors are units. The nonunit factors above occur in the folded aggregates and the simplicial boundary quotient.

## Provenance and replay

This companion develops the December 1, 2026 research manuscript *Sharp physical readouts for the shared-edge double cycle* (shared-edge-smith-proof.txt), with the scope and folded-kernel correction from the saved December 1 independent theory audit. It preserves the static substitution model. The stretched mask, word-disc and distance collar are due to the earlier *mask-vertex-cover-arbitrary-errors* manuscript. The modular boundary argument, mixed $A_5$ relators and CSS criterion use *masked-integral-css-holonomy-20261123*. The adaptive lower witnesses and potential-system verifier reuse *mask-adaptive-four-errors* and *mask-four-short-cycle-decision*, with the latter supplying the horizontal completions. The reservation and four-cycle continuation extend those local policies to all simple triangle-free sources. The residue oracle in these theorems reads additive signed currents. The based holonomy is supplied by the specific simplicial construction.

The archived exact replay is `shared-edge-replay.py` in the research packet `theory-smith-gluing-20261201`. Its SHA-256 is `c20546a3577d9d727bf87b87a645fd5a3a971ddf71965394d272fd3b90242a76`. The delivered proof source `shared-edge-smith-proof.txt` has SHA-256 `bd0eae8469b154059cd7e0f9796bb7fdda16616a29dbcfd4c30d9993d7d4b3d9`. The archived transcript `theory-terminal-proof.txt` records `python3 -B -u shared-edge-replay.py` in the original research workspace. One replay dependency resolves through that workspace. The finite proof verifier in Theorem 3 runs directly from the volume.

The prior exact replay enumerated 28,552 actual simple mask cycles, 9,570 fixed transcripts including 2,250 requiring a vertical, 84 folded kernels and 180 adaptive transcripts including four with ambiguous totals. The simplicial face matrices at $(p,k,t)=(2,2,1)$ and $(3,2,2)$ had three Smith factors equal to $4$ and $9$ respectively. The replay checked the 17 marked circuit classes and every mixed $A_5$ rim word on each of those instances. The embedded finite verifier discharges the local adaptive bounds used in Theorem 3.

## 追加锚（本行以下为增补区）

## 7. Exact adaptive cap on the bare pair of triangles

This addition to Theorem 3 treats the source with $r_1=r_2=2$ and no attached edges. Section 8 gives the extra local certificate used in the proof. [PR #136](https://github.com/the-omega-institute/trureturing-source-theories/pull/136)

**Theorem 7.1 (Exact adaptive scalar cap on the bare pair of triangles).** Let $p$ be an odd prime, $k\ge2$, $R=\mathbb Z/(p^k)$, and $c=p^{k-1}$. On the physical mask with path lengths $(4,5,4,5)$ and at most four static substitutions, each of $H$, $cH$, and the zero test of either has exact adaptive hard cap $55$. Here $cH$ is the coordinate of the marked class on the generator of Theorem 5. A deterministic decoder attains the cap, and the lower bound also holds for hard-cap zero-error randomization.

**Proof.** Use the signed coordinates of the physical model, with $D$ head-positive, $T=U+P+L+Q$, $S=U+P$ and $V=-DS$. A candidate is a residue circulation with at most four discrepancies on the queried coordinates. All such candidates lift and their consistent prefixes extend to static words by the physical model. We can enumerate the candidates whenever the proof tests their totals. The difference of two totals is a source circulation. A vertex incident to precisely one edge of its nonzero support would force the coefficient there to vanish. Thus a difference has at least three support edges, and a difference with exactly three is supported on a triangle. These facts use only incidence signs.

*Initial queries and reservation.* Query $U,P,L,Q$ once on each row and write $F$ for the vector of first sums. Reserve the row $e$ if $DF=\delta D_e$ for some nonzero $\delta$. The two support vertices of $DF$ identify $e$ by simplicity and an incidence entry determines $\delta$. The conserved vector with $T_e=F_e-\delta$ and $T_f=F_f$ for $f\ne e$ is denoted $T^0$. This is the only possibility for a total that differs from $F$ on exactly one row.

*Screen orders.* Stop each row at its first repeat disagreement, called a flag. The displayed orders include the first four replies.

~~~text
standard    U P L Q U L Q U P Q
balanced    U P L Q U L Q P U Q
extended    U P L Q U L Q U P Q P L
~~~

A peer-pair screen takes one row to eight in the balanced order. If it flags, use the standard screen on the other row. If it reaches eight unanimously, use the extended screen on the other row. If that row flags, resume the short row in balanced order through ten or its flag. A successful pair screen has two copies per path on the short row and three per path on the long row. After a failed pair screen all its clean rows have $(3,2,2,3)$ copies, and at most one flag can be late, at position 11 or 12 on the third copy of $P$ or $L$.

*Schedule and reserved exits.* With no reservation, screen every row in the standard order. If the reservation is an unshared edge, first screen the two rows outside its triangle in the standard order. At a flag there, use the standard order on all remaining rows. If both outside rows are unanimous, run the peer-pair screen on the other two rows of the triangle through $e$. At failure use the standard screen on $e$. At success the four rows outside $e$ have used $10+10+8+12=40$ probes. A candidate with $T\ne T^0$ either differs from $T^0$ on a support triangle through $e$ or differs on at least three rows outside $e$. The former spends at least $2+3$ on its peers and the latter at least six outside $e$. Thus $T=T^0$. The wrong first sum on $e$ costs one, and changing a correct-sum row with at least two copies per path costs four. All outside rows are therefore exact. Apply Theorem 3's ordinary sum-flag cap 15 on $e$ from its initial four replies. Each endpoint's actual vertical gives one probe of $S_e$ after subtracting the known incidence contribution and accounting for its sign. This costs at most $40+15$.

If the reservation is the shared edge, run the peer-pair screen on one detour $A$. At failure screen all other rows by the standard order. At success, both rows of $A$ are exact before any repeats on the other detour. Their totals coincide when the detours are oriented from $a$ to $b$. Their first sums likewise coincide because they equal their entries of $T^0$. Changing this common total would cost at least five on $A$. Since $DF\ne0$, with the totals on $A$ correct there is at least one discrepancy elsewhere. A coefficient change at fixed total costs at least four on either row of $A$. This fixes all their coefficients.

Take a reference circulation $z^0$ whose horizontals are the initial replies except that $Q_e$ is decreased by $\delta$. Its totals are $T^0$ and its vertical vector is $V^0=-DS^0$. Subtract the reference from each reply of the three remaining rows and their three vertices. On the horizontals in $A$ the actual difference is zero, and on the vertical at the internal vertex of $A$ it is zero as well. Writing $D_\triangle$ for incidence on the remaining triangle, its actual vertical vector is
$$
(V-V^0)|_\triangle=-D_\triangle\big((S-S^0)|_{E(\triangle)}\big).
$$
At the shared endpoints this uses the original physical vertical once each, with the whole reference vertical subtracted, including the known contribution of $A$. The difference is therefore a circulation on the bare triangle. Each normalized reply comes from its corresponding original physical coordinate by translation and, for cyclic horizontal orientations, possibly negation. The static discrepancies on those coordinates are preserved. The first four replies of each triangle row are already available. Its cyclic first sums on the two peers are equal and its shared row is an outlier. The triangle policy below uses at most 35 queries including those first replies and any vertex probes. The successful detour screen adds 20. Add the known gain of $z^0$ to the triangle result.

*Regular screen exits.* At each such exit every clean row has $(3,2,2,3)$ copies and each flagged row has one repeat disagreement. At most one flag is late. Unless a sole flag is handled immediately as described below, confirm a second-copy flag by taking a third copy on that path. Third-copy flags already have their triples. A normal flagged row then uses at most ten probes since its latest second-copy flag is at position nine. A late flag uses at most twelve. A flagged triple with a majority fixes a unique row of cost one, obtained by using its majority coefficient and using the first values on the other paths. At cost at most two, this majority row can change in at most one coefficient. A triple with three distinct values requires cost at least two. For a late flag the first gain is already correct at cost at most three. A gain change would cost three on one gain path in addition to the flag discrepancy.

With no flags there is no reservation. Each wrong clean sum costs two, so either zero or two sums are wrong. In the first case a gain change at fixed sum needs at least five discrepancies. In the second case each wrong row spends exactly two and can change only $P$ or $L$. Thus the first gains suffice at 50 probes.

With at least two flags, all clean gains are exact because changing a gain path on a clean row costs three in addition to the flag costs. With three or four flags all clean sums are also exact. Relative to the majority rows, at most one flagged row can have cost at least two, including a row with three distinct replies. If there is a three-distinct row, all other flags have cost one and only the total on that row is unspecified by the majorities. Otherwise any two candidate totals can differ on at most two rows, and hence agree by conservation. At the known totals a flagged row of cost at most two with majority sum equal to its total must equal its majority. The exceptional row, if present, spends two in addition to the other two flags, so fresh $U,Q$ probes are truthful. The cost is at most 54, using at most two probes beyond the screen and confirmations.

With exactly two flags, a candidate total with a wrong clean sum must use the two majority rows and have just one wrong clean sum of cost two. The total is unique among such candidates since two of them could differ only on two clean rows. There is also at most one total with every clean sum correct, by the same support argument on the two flags. If both totals occur, their difference is a triangle on the two flags and the wrong clean row. The all-correct-clean total must therefore differ from each flagged majority sum and spend at least two at each flag. Both alternatives have used all four errors. Read fresh $U,Q$ on each normal flagged row and use the first gain on a late row, if present. This uses at most $50+4$ or $52+2$. If the total is unique, each flag has local budget at most three. On normal flags use the confirmed horizontal cap 12 from Section 8. A late flag needs no more probes. The total is at most $30+12+12$.

With a sole flag, test before confirming it whether a candidate has all clean sums correct. For such a candidate, comparison with any other total changes at most the flag and one clean row, so the total is unique. All clean rows are exact because of the flag discrepancy. In an unreserved schedule the flagged first sum must be correct, since a sole wrong first sum would reserve that row. In a reserved schedule the regular exit already has a flag outside the reservation. If this is the sole flag, the all-correct-clean candidate is impossible by the defining defect $DF=\delta D_e$. Thus this exit uses an unconfirmed standard repeat flag with correct initial sum. Apply the cap-15 ordinary continuation with the two normalized endpoint verticals, for at most $40+15$ probes.

In the other sole-flag exits every candidate has exactly one wrong clean sum, since two wrong clean sums and a flag would cost at least five. Confirm the flag. If the total is now unique, the flag has local budget at most two, so use the confirmed horizontal cap 12 on a normal flag or keep the first gain on a late flag. The wrong-sum clean row has local budget at most three and uses the cap 13 rule below. The other three rows cost ten each, giving $30+12+13=55$.

If totals remain ambiguous, two different vectors must have different wrong clean rows and differ on exactly the triangle containing those two rows and the flag. A third wrong clean row would give a different triangle sharing the flag and one of the first pair of clean rows, impossible in a simple graph. The same wrong clean row cannot support two different totals. The two rows off the active triangle are exact. Take any feasible total vector as reference, and subtract its entries on the active triangle from the $Q$ coordinates there. After signing the rows cyclically, the two candidates have common cyclic totals equal to the two different clean first sums. Only horizontal probes are used below for this case. This transformation preserves all discrepancy counts and the gain is restored using the known offsets and orientation signs. The triangle continuation takes at most 35 including its screen and confirmation. The two outside rows add 20.

*Unanimous completion at cap 13.* With a known wrong first sum, ten unanimous replies and budget three, exactly one coefficient differs from the consensus. Read the fourth $U$. If it disagrees, $Q$ is exact because a changed $Q$ would leave no substitution for this $U$ reply. Read one fresh copy each of $P,L$, stopping at the first disagreement. A disagreement excludes changed $U$, which would have exhausted the budget. With two agreements a change on $P$ or $L$ would cost three copies on its own path plus the false fourth $U$. Hence $U$ changed and its fourth reply is truthful. If the fourth $U$ agrees, $U$ is exact. Read a fresh $Q$ and read one more only on disagreement. Two disagreements force a changed $Q$, since an unchanged $Q$ would use two extra substitutions above the cost of changing another path. An agreement forces the consensus $Q$, since a changed $Q$ already spends three. All continuations fit the remaining capacities.

*Triangle continuation when the two clean sums differ.* Work in cyclic coordinates and let $a,b$ be the clean first sums. Let $X$ be the confirmed flagged row. The common total is $a$ or $b$ by the budget, and the correct-sum clean row is exact. The other clean row differs in only one coefficient. If $X$ has no majority or its majority sum lies outside $\{a,b\}$, it costs at least two. The wrong-sum clean row spends exactly two on $P$ or $L$, and fresh $U,Q$ on $X$ are truthful. This costs at most $32+2$.

Otherwise name the clean rows $A,B$ so that the majority sum on $X$ is $a$. At total $a$, $X$ equals its majority because a same-sum change there costs at least three. The change on $B$ either spends three on a gain path, exhausting the budget with $X$, or spends two on $P$ or $L$, leaving one substitution. At total $b$, $B$ is exact and both $X$ and $A$ cost two, with the change on $A$ confined to $P$ or $L$. All future probes at total $b$ are truthful.

Read a fresh $U$ on $B$. A disagreement forces total $a$ and fixes $Q$ at the consensus. Read fresh $P,L$ on $B$, stopping on a disagreement, to distinguish changed $U$ from a corrupt fresh $U$ by the same discrepancy counts as in the cap-13 rule. If the new $U$ agrees, keep its consensus and read fresh $Q$ on $B$. A disagreement forces total $a$. A second fresh $Q$ decides between a changed $Q$ on two disagreements and the consensus on agreement. These disagreement exits add at most three probes.

If both gain probes on $B$ agree, $B$ has its consensus gain. On $X$, test any gain path on which changing its majority coefficient by $b-a$ would fit the local cost of two. At a late flag there are no such paths. Otherwise test each once until a disagreement with the majority. Agreements exclude each tested deviation. A disagreement uses the last substitution at total $a$ and is truthful at total $b$. Another fresh copy of that path, if available, gives the truthful coefficient. If the path is exhausted it is $U$, since $Q$ has length five. In that case the three earlier copies of $U$ could support the deviation only if $U$ itself was flagged. Such a flag was confirmed by query nine on its row, so the screen and confirmation used at most 29 on the triangle. Read $P$ and $L$ on $A$. A disagreement from its first values identifies total $b$ and validates the new $U$ on $X$. If both agree, the majority on $X$ is correct. With a fresh copy available the normal screen bound is $30+2+2+1=35$. With $U$ exhausted it is $29+2+2+2=35$. A late flag uses at most $32+3=35$.

*Full bare-triangle policy.* After one probe of each path on each row, use standard screens if the cyclic first sums are all equal or all distinct. With an outlier, run the peer-pair screen on the two equal-sum rows. If it succeeds, changing their common total would cost five. Any fixed-sum change would cost four in addition to the outlier discrepancy, so the peers are exact. Use cap 15 on the outlier with the two real normalized endpoint verticals for $8+12+15=35$. If the pair screen fails, screen the outlier by the standard order. The regular screen bounds above apply with three rows, saving 20 probes from the five-row counts in the zero-, two-, and three-flag cases. With one flag and equal clean sums, the correct total is their common sum and both clean rows are exact. This case comes from the all-equal initial pattern, since any failed outlier screen has a peer flag and hence different clean sums when only one flag occurs. Use the unconfirmed cap-15 continuation for $20+15$. With one flag and different clean sums, use the triangle continuation just proved. Each of these policies determines the gain of each triangle row and so allows the original orientation signs in the sum.

*Sharpness.* The lower-bound witnesses in Theorem 3 are integral circulations supported on one row and possibly its two endpoint verticals, so they apply on the five-row source. On a zero transcript let $B$ be the first query by which each upper and lower connector and each direct/direct and alternate/alternate rectangle has five hits. Each witness has gain $\pm1$. Below five hits its word can imitate zero, so a correct strategy must reach $B$. The ten disjoint connector obligations give $B\ge50$. If $B\ge51$, follow zero through $B-1$ and then follow a witness with fifth hit at $B$. Both words fit through $B+3$, which forces at least $B+4\ge55$ probes.

If $B=50$, the query prefix through $B$ is entirely horizontal. The connector and rectangle inequalities force the counts on every row to be $(a,b,b,a)$ with $a+b=5$ and $1\le a,b\le4$. On path $j$ queried at $B$, answer $+1$ in path orientation. The two row circulations with $+1$ on $j$ and $-1$ on either path of opposite gain, and with the required verticals, each have four earlier discrepancies. One is a connector and one is a rectangle. Their supports off $j$ are disjoint. During the next four probes answer $+1$ on $j$ until the first probe off it. At that probe choose a circulation that is zero there and follow it thereafter. It fits through $B+4$, as does zero since among the five replies from $B$ at least one is zero. If all four probes stay on $j$, the path has length five and had count one at $B$. The other path of the same gain also had count one. A circulation with $+1$ on $j$ and $-1$ on that partner has gain zero and fits with one discrepancy, while an opposite-gain circulation still fits. Each ambiguous prefix extends to the two static words. A unit gain is distinct from zero both before and after multiplication by $c$. The finite seed argument of the physical model gives the same lower bound for every listed objective under zero-error randomization.

## 8. Confirmed local states and sources for Theorem 7.1

The potential-system verifier of Theorem 3 tracks the known-total row and the exact remaining physical capacities. Its equations use additions and unit signs, so the same checks apply to nonunit reply differences. The cap 15 states are the seven ordinary states checked by `verify_ordinary`. A second-copy repeat flag followed by one more read creates additional states. The check below uses Theorem 3's verifier to cover those states, including every equality class of the confirmation reply, both possible first-sum conditions, and the late flags. A terminal state imposes one value of the target difference on every feasible family. The budgets count all probes already taken on that row.

~~~python
def verify_confirmed():
    balanced = (0, 1, 2, 3, 0, 2, 3, 1, 0, 3)
    schedules = (
        (SCREEN, range(5, 11), (14, 32)),
        (balanced, range(5, 11), (14, 32)),
        (SCREEN + (1, 2), (11, 12), (2, 4)),
    )
    budget, cap = 3, 12

    def split(state, kind):
        remaining, families, fresh, unequal = state
        options = branches(families, kind, fresh, unequal, budget)
        assert options is not None
        remaining = consume(remaining, kind)
        return [(value, (remaining, *child)) for value, child in options]

    for order, flag_lengths, expected_counts in schedules:
        for wrong_sum, expected_count in zip((False, True), expected_counts):
            state = start(budget, 0)
            checked = 0
            for length, kind in enumerate(order[3:], 4):
                options = split(state, kind)
                expected = ()
                if wrong_sum and kind == 3:
                    expected = None if length == 4 else (1,)
                state = next(child for value, child in options if value == expected)
                if length not in flag_lengths:
                    continue
                for value, child in options:
                    if value == expected or not child[1]:
                        continue
                    if order[:length].count(kind) == 2:
                        completions = split(child, kind)
                        prefix_length = length + 1
                    else:
                        completions = [(value, child)]
                        prefix_length = length
                    for _, confirmed in completions:
                        remaining, families, fresh, unequal = confirmed
                        policy = strategy(remaining, cap - prefix_length,
                                          families, fresh, unequal, budget)
                        assert policy is not None
                        checked += 1
            assert checked == expected_count
    print('98 confirmed cap-12 states using horizontal probes only')

verify_confirmed()
~~~

The reserved-row schedule and the five-row support analysis are from the December 1, 2026 research proof `smith-double-triangle-screen-20261201/proof.txt` (SHA-256 `035ead9375303b64f52b9d9a9d92e8e7873f66f012601e504211103dc6cb3e4a`). The triangle policy and confirmed-state enumeration develop the November 26 research packet `mask-bare-triangle-four-error-exact` (proof SHA-256 `350c4f16a10639b0dc435a0d1ec845499c708ae4b905d9fb301207e8f248dcb2`). The cap-13 rule and the lower witnesses come from Theorem 3. The December 1 independent audit replayed the 105 ordinary and confirmed symbolic starting states and the signed triangle policy. Its separate exact checks over $\mathbb Z/9$ used both unit and nonunit differences. The general cap is a proof result. The scope here is the scalar readout on the five-edge bare source, with finite residue enumeration for candidate tests.

## 追加锚（本行以下为增补区）

## 9. Oriented heat returns on the cap-55 mask

**Theorem 9.1 (Two returns and sharp short-time error scale).** Fix an odd prime $p$, $k\ge2$, and $c=p^{k-1}$. Use the scalar mixed-relator realization of Theorem 5 on the physical mask of Theorem 7.1, with the two marked connectors and empty cylinder levels specified below. For every fixed assignment of positive finite symmetric conductances to the full one-skeleton, two collocated heat returns at the oriented root $r=a^+$, at times $h$ and $2h$, determine the prescribed oriented $A_5$ five-cycle class. More precisely, there are $h_0,c_0,C_0>0$ for this weighted complex such that, for every $0<h\le h_0$, the same pair of queries succeeds under additive operator-norm error $\varepsilon\le c_0h^{11}$ per block. If $\varepsilon\ge C_0h^{11}$, the two classes admit identical replies at every vertex and every time in $(0,2h]$, including with the whole residue word supplied. Exact returns have minimum worst-case budget two, also for measurable private randomized strategies with pointwise zero error. In a correct deterministic strategy every realized branch queries the root at least twice.

*Physical mask and placement.* The bare source has the rows $ab,ac,cb,ad,db$, oriented from $a$ to $b$ along the shared edge and both detours. Each row has the four paths $U,P,L,Q$ of lengths $(4,5,4,5)$ in the upper, upper, lower and lower layers. The mask consists of their 90 actual horizontal segments and the four actual verticals oriented from minus to plus. Mark the first oriented segment of every $U$ and $Q$ with scalar gain one. The two based circuits used for holonomy are $s=U_{ab}P_{ab}^{-1}$ and $v$, which goes down the vertical at $a$, follows $Q_{ac}L_{ac}^{-1}$ and returns up the same vertical. Their integral chains are $U_{ab}-P_{ab}$ and $Q_{ac}-L_{ac}$. Removing the positive marked segment from each connector leaves two disjoint trees. Together with the vertical at $a$ they form a gain-zero forest. Extend it to a gain-zero spanning tree using connectivity from the $P,L$ paths, the verticals and the remaining $U,Q$ tails. Then $s,v$ are the based fundamental circuits of the two removed chords.

Start the anchor path of Theorem 5 at $r$ and write $u'$ for the stage-$(k-1)$ circle based along the tree. The two gain-one circuits replace their basic relations by

$$
(sv)^2s^{-3}(u')^{-1},\qquad s^3v^{-5}(u')^2.
$$

Put their word discs at cylinder heights 6 and 7 and the other word discs at distinct heights at least 8. Use the graph cylinder over the extended bottom graph $\Gamma$ with the strip-and-ear discs of Theorem 5. Each projected cylinder edge traverses at most one bottom edge. Both physical layers belong to the bottom graph, so $a^+,a^-$ each have cylinder height zero.

The mixed words have exponent columns $(-1,2)$ and $(3,-5)$ on $s,v$, with determinant $-1$. Together with the displayed $u'$ coefficients they give $[s]=[v]=[u']$. The other mask chords eliminate against their gains times $[u']$. The digit-stage unit pivots and the final cap give $[u']=c[u]$ and $H_1(X;\mathbb Z)=\mathbb Z/(p^k)$ on $[u]$. Both marked circuits have zero source totals and the same nonzero Smith mark of order $p$. The entire mask has zero image in $H_1(X;\mathbb F_p)$, and the off-mask circle $u$ generates that group. Consequently the edge CSS code of Theorem 5 corrects erasure of the original 94 coordinates and encodes one qupit. Indeed a centralizing $Z$ operator supported on the mask represents zero in field homology, and a centralizing $X$ operator there evaluates to zero on the off-mask generator and hence represents zero in field cohomology.

*Connection and observations.* With right-to-left permutation composition put $S=(135)$ and $T=S^{-1}(12)(34)=(1\,2\,5\,3\,4)$ on the two oriented chords, and identity on every other bottom edge. These transport labels are separate from the scalar gains. The orders of $S,T,ST$ are $3,5,2$, so both mixed words and all other relators have identity transport. The identity $(TS)^2=1$ gives the same check when a walk is multiplied in traversal order on column vectors. The subgroup generated by $S,T$ has order divisible by $30$ in $A_5$. An index-two subgroup would induce a quotient of order two, which kills every 3-cycle and hence all of $A_5$. Thus the based holonomy is surjective.

Use the bottom transports pulled back under cylinder projection, giving identity on the height edges. On each abstract rim polygon copy the prefix transport of its $i$th occurrence to the private strip vertex $z_i$. The trivial rim product makes these prefix frames cyclically consistent, and transports across the disc are the differences of the endpoint frames. This gives identity on all triangles. Repetition of a rim vertex causes no edge-label conflict because the two cylinder neighbors of a private strip vertex are consecutive, distinct rim vertices, and private vertices from different occurrences remain distinct.

Represent each permutation by $P_ge_i=e_{g(i)}$ on $\mathbb R^5$ and restrict to $V=\{x\in\mathbb R^5:\sum_i x_i=0\}$ with its Euclidean metric, oriented by $b_i=e_i-e_5$ for $1\le i\le4$. Use the same notation for the restricted operators. The two inputs are the connection just constructed and its simultaneous conjugate by the restriction $Q$ of one fixed odd permutation. Its determinant on $V$ is $-1$. Both inputs use the same complex, vertex masses and conductances. The target is the $A_5$ conjugacy class of the five-cycle on $v$, with these classes identified using the reference orientation.

At $r$ a block is recorded in an unknown oriented orthonormal frame, with coordinate change in $\mathrm{SO}(4)$. At every other vertex the coordinate change can be any member of $\mathrm O(4)$, independently at each vertex. Each vertex uses one stationary frame for all times and for both injection and observation. A heat query returns a single full $4\times4$ diagonal block at one vertex and one positive time. A residue query reads one signed physical coordinate of a word modulo $p^k$ which differs from the honest circulation on at most four coordinates. Every pair of honest circulation and admissible substituted word can accompany either connection and any allowed frames. The frames, scalar input and static substituted word are fixed before any private seed. The error lower bound below uses one fixed admissible reading for each vertex and time. The recovery guarantee holds with arbitrary admissible errors on the queried blocks.

*First return coefficients.* For the transport $U_{yx}$ from $x$ to $y$ and edge conductance $w_{xy}=w_{yx}>0$, use unit vertex masses and the Laplacian

$$
L_{xx}=d_x I,\qquad d_x=\sum_{y\sim x}w_{xy},\qquad L_{yx}=-w_{xy}U_{yx}\quad(x\sim y).
$$

Its quadratic form is the sum of $w_{xy}\|f_y-U_{yx}f_x\|^2$ over unoriented edges, so $0\le L\le MI$ for $M=2\max_x d_x$. Set $B_x(t)=(e^{-tL})_{xx}$, $B(t)=B_r(t)$, and $C_j=((-L)^j)_{rr}$. Define $A=S+S^{\mathsf T}$ and $D_5=T+T^{\mathsf T}$ on $V$. The walk expansion gives

$$
\begin{aligned}
C_j&\in\mathbb R I &&(0\le j\le8),\\
C_9&\in\mathbb R I+\alpha A &&(\alpha>0),\\
C_{10}&\in\operatorname{span}_{\mathbb R}\{I,A\},\\
C_{11}&\in\operatorname{span}_{\mathbb R}\{I,A\}+\beta D_5 &&(\beta>0).
\end{aligned}\tag{9.1}
$$

A move in a walk term carries its positive conductance and its transport. A hold carries $-d_x I$ with the degree taken in the full graph. A closed walk of at most eleven factors starting at height zero cannot reach height six, because its ascent and descent would cost at least twelve moves. Project to $\Gamma$, delete stationary projections and cancel backtracks. The transport is preserved. Each marked segment appearing after cancellation belongs to a full traversal of its horizontal path because the internal bottom vertices of the path have degree two. Anchor excursions have identity transport. The complete horizontal traversals project to a closed source walk with at most two row traversals, since each costs at least four moves. One traversal cannot close and two must traverse the same row in opposite directions. Reusing a marked path in reverse cancels its label. Thus the nonidentity terms through order eleven use only $S^{\pm1}$ or only $T^{\pm1}$.

A traversal of $U_{ab}$ with its upper companion $P_{ab}$ costs nine, and a lower companion costs at least ten including the physical verticals. A traversal of $Q_{ac}$ requires five edges, at least four edges for its companion and at least two physical vertical moves from the upper root and back. The lower connector with the stem at $a$ and the rectangle with upper return along $U_{ac}$ attain eleven. Their bottom lifts, and the bottom lift of the upper connector at order nine, occur in the full expansion. At each first occurrence all factors are moves, so the coefficients there are strictly positive sums of conductance products. Reversal preserves the scalar factors, including any holds at later orders, and interchanges each label with its inverse. This proves (9.1).

*Exact recovery.* For the commutator $[E,F]=EF-FE$, (9.1) gives

$$
[B(h),B(2h)]
=\lambda h^{20}[A,D_5]+O(h^{21}),\qquad
\lambda=\frac{(2^{11}-2^9)\alpha\beta}{9!\,11!}>0. \tag{9.2}
$$

All scalar terms commute and the first noncommuting terms pair orders nine and eleven. In the order $12,13,14,23,24,34$, direct multiplication of the permutation matrices gives the upper entries of $b_i^{\mathsf T}[A,D_5]b_j$ as $(-1,0,-4,-3,-3,-3)$ and those of $b_i^{\mathsf T}(T-T^{\mathsf T})b_j$ as $(-2,1,1,2,1,-2)$. Substituting in $K_{12}K_{34}-K_{13}K_{24}+K_{14}K_{23}$ gives Pfaffians $15$ and $5$. The Gram determinant of the $b_i$ is $5$, so the corresponding oriented orthonormal values are $3\sqrt5$ and $\sqrt5$.

The Pfaffian of a skew form transforms by $\operatorname{Pf}(FKF^{\mathsf T})=\det(F)\operatorname{Pf}(K)$, by the top exterior power. The centralizer in $S_5$ of a five-cycle is its cyclic group of order five, which lies in $A_5$. Thus the $S_5$ class splits into two $A_5$ classes, distinguished by the sign of $\operatorname{Pf}(T-T^{\mathsf T})$ in this representation. Inversion preserves that sign in dimension four. Equation (9.2) gives

$$
\operatorname{Pf}([B(h),B(2h)])=3\sqrt5\,\lambda^2h^{40}+O(h^{41})
$$

on the reference connection and the opposite sign on its odd conjugate. The stationary root frame preserves the sign, so the two exact blocks recover the class for all sufficiently small positive $h$.

*Perturbed returns.* Symmetrize each reply, subtract one fourth of its trace times $I$, then take the Pfaffian of their commutator. Symmetrization and trace removal give error at most $2\varepsilon$ per centered block, and scalar subtraction has no effect on the exact commutator. The spectral Taylor remainder after degree $j$ is bounded in norm by $(tM)^{j+1}/(j+1)!$. By (9.1) each exact centered block at $h$ or $2h$ has norm at most $K_0h^9$, where $K_0=2(2M)^9/9!$. The commutator error is at most $8K_0h^9\varepsilon+8\varepsilon^2$. Put $g=\lambda\sigma_{\min}([A,D_5])>0$ and take $0<h_0\le1$ so that the scaled exact commutator in (9.2) is within $g/4$ of its limit for $0<h\le h_0$. Choose $c_0>0$ with $8K_0c_0+8c_0^2\le g/4$. Under $\varepsilon\le c_0h^{11}$ the scaled measured commutator is within $g/2$ of the limit in the actual root frame and for the chosen hypothesis. The line segment between them is skew and invertible throughout, so the sign is preserved.

*Matching error bound.* Choose one reflection $R_0$ in an eigenline of the symmetric matrix $A$. With identity frames on the reference input, take $R_0Q^{\mathsf T}$ at the root of the mirror and $Q^{\mathsf T}$ elsewhere. The nonroot blocks agree for all times. The two root blocks are $B(t)$ and $R_0B(t)R_0^{\mathsf T}$, whose Taylor polynomials through degree ten coincide by (9.1). Their difference has norm at most $2(tM)^{11}/11!$. At the root, use their midpoint as the common reply for every $0<t\le2h$. This incurs error at most $C_0h^{11}$ for $C_0=(2M)^{11}/11!$. These choices give the same whole stream before any queries or seed. The same honest current and static substituted word can accompany both streams. Thus arbitrary adaptive schedules in the window have identical observations for these two instances.

*Exact lower bound.* An exact root return at any single time is real symmetric and has an odd eigenline reflection $R_1$ in its commutant. Given reference frames $F_x$, the mirror frames $F_xQ^{\mathsf T}$ away from the root match all nonroot data. The root frame $F_rR_1Q^{\mathsf T}$ matches the sole root reading and has determinant $+1$. For any deterministic transcript with at most one root query these choices reproduce that transcript on the other class, including all decisions and any interleaved scalar queries. Correctness therefore forces at least two root queries on every realized branch.

For the randomized worst-case claim, fix a residue instance, including its static word. Draw the hidden frames independently with Haar laws on $\mathrm{SO}(4)$ at $r$ and $\mathrm O(4)$ elsewhere, independently of the private seed. The nonroot streams have the same joint law under the two classes. Given the seed and nonroot observations, the first root-query time is independent of its Haar frame. At any such time the symmetric blocks have the same $\mathrm{SO}(4)$ conjugation orbit by the reflection argument, so its reply also has the same conditional law. The stopped transcript up to the request for a second root query includes any earlier halt and its output. It has the same law under both classes. Pointwise zero error implies zero average error over frames. Since the targets differ, an earlier halt has probability zero under these distributions. In particular a uniform hard cap of one exact return is impossible.

**Theorem 9.2 (Joint adaptive cap).** With unit cost for either a physical residue coordinate or a full collocated return block, the exact joint hard cap for the class and the Smith mark $cH$ is $57$. The same cap holds for the class paired with any one of $H$, the zero test of $H$ or the zero test of $cH$ in $\mathbb Z/(p^k)$. This holds also for measurable private randomized strategies with pointwise zero error. The cap is attained with bounded block errors at the recovery scale of Theorem 9.1.

**Proof.** Use the 55 physical probes of Theorem 7.1 and the two returns of Theorem 9.1. For a deterministic lower bound, fix a connection and its frames. All exact heat answers are then fixed independently of the current and substituted word. Every realized branch spends at least two queries on root returns, so a cap of 56 would induce a scalar-only hard cap of 54 by simulating the heat replies. For a randomized strategy, use the exact Haar experiment above with a single reference connection. For each scalar instance the events of correctness, compliance with the hard cap and using at least two root returns have probability one. The set of scalar residue words and admissible static substitutions is finite, so some fixed frames and seed lie in the intersection of those events for all scalar instances. Keeping just the resulting choices and outputs on the finitely many scalar prefixes gives a deterministic scalar decision tree of depth at most 54 under a joint cap of 56. Both contradictions use the physical-coordinate lower bound of Theorem 7.1. The exact inputs are admissible for any nonnegative error tolerance, so the same lower bound applies in the noisy recovery range.

## 10. Calibration and disc placement

**Proposition 10.1 (Calibrated root).** For the weighted realization of Theorem 9.1, one exact root return at any sufficiently small positive time suffices when the root frame is known and common to the two hypotheses and the weighted graph and fixed conjugator are known. In that frame the first coefficient distinguishing the two hypotheses is at order nine or eleven. It is at order nine for the mirror by $(12)$.

**Proof.** If $QAQ^{\mathsf T}=A$ and $QD_5Q^{\mathsf T}=D_5$, then $Q$ preserves the commutator of these matrices, although its odd determinant reverses the nonzero Pfaffian. Thus $Q$ changes at least one of $A,D_5$. By (9.1), a change in $A$ distinguishes the order-nine coefficients. If $Q$ preserves $A$, the coefficients through order ten coincide and the change in $D_5$ distinguishes the order-eleven coefficients. Analyticity then gives distinct blocks at every sufficiently small positive time, and comparison with the two known blocks gives the decoder. With no query the two classes share the entire residue word, so one is also necessary. For $(12)$, the conjugator changes the support of $S$ from $\{1,3,5\}$ to $\{2,3,5\}$ and changes $S+S^{-1}$ on $\mathbb R^5$. The two sums agree on the constant line, so the change persists on $V$. For a fixed finite subgroup of admissible oriented frame changes, comparison of the two finite orbits also suffices at small positive times. Apply the same leading-coefficient argument to each of the finitely many odd conjugators obtained by comparing a reference frame with a mirror frame, and take the smallest of the resulting time bounds.

*Scope of the frame and query rules.* If the root also admits $\mathrm O(4)$, the frame $Q^{\mathsf T}$ everywhere on the mirror matches every exact local return of the reference. If the oriented root permits a different frame at each time, choose the eigenline reflection separately at each time to obtain the same equality. Individual return spectra and the full heat spectrum agree under odd conjugation. An oracle returning the entire exact heat kernel at one known positive time has a different budget. Its symmetric logarithm gives $-tL$ in the vertex frames, and the normalized off-diagonal edge blocks of $L$ give the transports whose product around $v$ yields the rooted five-cycle. The time window in Theorem 9.1 limits the matching error bound. Two sufficiently small fixed positive times give a positive tolerance independent of a separate shrinking time parameter. The constants in Theorem 9.1 concern the fixed weight assignment, since multiplying all weights by $\tau>0$ replaces time $t$ by $\tau t$.

**Proposition 10.2 (Shallow word discs).** The coefficient structure (9.1), with its strictly positive first coefficients, still holds when every word disc is at cylinder height at least five. There are unit-conductance scalar realizations of Theorem 5 with the same mask and labels for which (9.1) fails when the first mixed word is at height one or four. With the placements specified below, at height one $C_5$ is nonscalar, and at height four $C_{11}$ lies outside $\operatorname{span}_{\mathbb R}\{I,A,D_5\}$.

**Proof.** Assign each strip vertex its word-disc height. From level zero a visit to a private vertex at height $\ell$ needs at least $\ell+1$ moves, and a return needs at least as many. At $\ell\ge5$ no private vertex contributes through order eleven. A changed cylinder degree at height five can enter through a hold. Its walk has at most ten moves and hence projected label in $\{I,S,S^{-1}\}$ by the same path count. The additional terms are in $\operatorname{span}\{I,A\}$ by reversal. The positive shortest-walk contributions to $A$ at order nine and to $D_5$ at order eleven are unchanged.

For the counterexamples take $(p,k)=(3,2)$ and put the two mixed words first at successive heights starting at $f=1$ or $f=4$. Put the remaining words at distinct greater heights. For every oriented bottom edge $x\to y$ choose the cylinder diagonal from $(x,i)$ to $(y,i+1)$. Orient the anchor path away from the root and each of its three circles from its anchor around the oriented triangle. The tree includes the first two edges of each such triangle. The first word uses the second circle, $u'$, and all traversals in the words retain their tree excursions. Fill each private polygon by first removing the left ear of its index interval, then the right ear, alternating until a triangle remains. At $f=1$, for instance, a five-move return goes by a cylinder diagonal from the root to the first interior vertex of $U_{ab}$ at level one, then along the private edge via $z_{66},z_8$, then via the first interior vertex of $P_{ab}$ back to the root. The two spokes are identity and the two private occurrences have prefix $S$, so the return carries $S$.

The exact calculation below accounts also for all the other walks and holds. For unit weights let $F^{(j)}_x$ carry the four columns obtained after applying $(-L)^j$ to root inputs $b_i$ supported only at the root. With $F^{(0)}_r=(b_1,\ldots,b_4)$ and all other $F^{(0)}_x=0$, use $F^{(j+1)}_x=-d_xF^{(j)}_x+\sum_{y\sim x}U_{xy}F^{(j)}_y$. The root pairings give the rows below. All quantities are computed on integer vectors in $\mathbb R^5$.

| First height $f$ | $j$ | $b_1^{\mathsf T}C_jb_2$ | $b_1^{\mathsf T}C_jb_3$ | $b_1^{\mathsf T}C_jb_4$ |
| --- | --- | ---: | ---: | ---: |
| 1 | 5 | $-1510746$ | $-1510744$ | $-1510745$ |
| 4 | 11 | $-41298143394748$ | $-41298143394478$ | $-41298143394520$ |

At $f=1$ the first two entries differ although $b_1^{\mathsf T}b_2=b_1^{\mathsf T}b_3=1$. At $f=4$ the last two entries minus twice the first give $498$. This combination vanishes on $I,A,D_5$ by direct evaluation on $b_1,\ldots,b_4$. The examples preserve the attaching words and hence the homology and flatness calculation of section 9.

*Exact replay for Proposition 10.2.* The recurrence needs only the cylinder through height $\lfloor j/2\rfloor+1$ and the first two discs. The higher omitted discs are private above the reachable heights, and the extra cylinder level accounts for the degrees on the highest reachable vertices. The following uses the column $b_1$ and pairs it with $b_2,b_3,b_4$. The root block is symmetric, so these are the entries in the table.

~~~python
from collections import defaultdict

identity = tuple(range(5))
S = (2, 1, 4, 3, 0)
T = (1, 4, 3, 0, 2)

def product(g, h):
    return tuple(g[h[i]] for i in identity)

def inverse(g):
    return tuple(g.index(i) for i in identity)

def compose_walk(*walks):
    return walks[0] + [vertex for walk in walks[1:] for vertex in walk[1:]]

def replay(first, order):
    paths, bottom = {}, {}
    for row in ("ab", "ac", "cb", "ad", "db"):
        for name, layer, length in (("U", "+", 4), ("P", "+", 5),
                                    ("L", "-", 4), ("Q", "-", 5)):
            path = [row[0] + layer] + [(row, name, i) for i in range(1, length)]
            path.append(row[1] + layer)
            paths[row, name] = path
            for edge in zip(path, path[1:]):
                bottom[edge] = identity
    root = ("a+", 0)
    for vertex in "abcd":
        bottom[vertex + "-", vertex + "+"] = identity
    bottom[tuple(paths["ab", "U"][:2])] = S
    bottom[tuple(paths["ac", "Q"][:2])] = T
    anchor = "a+"
    for i in range(3):
        a, b, c = ("anchor", i), ("b", i), ("c", i)
        for edge in ((anchor, a), (a, b), (b, c), (c, a)):
            bottom[edge] = identity
        anchor = a
    a0, a1 = ("anchor", 0), ("anchor", 1)
    u = ["a+", a0, a1, ("b", 1), ("c", 1), a1, a0, "a+"]
    s = compose_walk(paths["ab", "U"], paths["ab", "P"][::-1])
    v = ["a+"] + compose_walk(paths["ac", "Q"], paths["ac", "L"][::-1]) + ["a+"]
    rims = [compose_walk(s, v, s, v, *([s[::-1]] * 3), u[::-1]),
            compose_walk(s, s, s, *([v[::-1]] * 5), u, u)]

    neighbors = defaultdict(dict)
    def add(x, y, g):
        assert y not in neighbors[x] or neighbors[x][y] == g
        neighbors[x][y], neighbors[y][x] = g, inverse(g)

    vertices = {x for edge in bottom for x in edge}
    top = order // 2 + 1
    for level in range(top + 1):
        for (x, y), g in bottom.items():
            add((x, level), (y, level), g)
            if level < top:
                add((x, level), (y, level + 1), g)
        if level < top:
            for x in vertices:
                add((x, level), (x, level + 1), identity)

    for level, loop in enumerate(rims, first):
        rim = [(vertex, level) for vertex in loop]
        size = len(rim) - 1
        strip = [("private", level, i) for i in range(size)]
        prefix = [identity]
        for i in range(size):
            g = neighbors[rim[i]][rim[i + 1]]
            prefix.append(product(g, prefix[-1]))
            add(rim[i], strip[i], identity)
            add(rim[i], strip[(i + 1) % size], g)
            add(strip[i], strip[(i + 1) % size], g)
        assert prefix[-1] == identity

        def ear(x, y, z):
            for i, j in ((x, y), (y, z), (z, x)):
                add(strip[i], strip[j], product(prefix[j], inverse(prefix[i])))

        left, right = 0, size - 1
        while right - left > 2:
            ear(left, left + 1, right)
            left += 1
            if right - left > 2:
                ear(left, right - 1, right)
                right -= 1
        ear(left, left + 1, right)

    state = {root: [1, 0, 0, 0, -1]}
    for _ in range(order):
        step = defaultdict(lambda: [0] * 5)
        for x, vector in state.items():
            for i in identity:
                step[x][i] -= len(neighbors[x]) * vector[i]
            for y, g in neighbors[x].items():
                for i in identity:
                    step[y][g[i]] += vector[i]
        state = step
    return tuple(state[root][i] - state[root][4] for i in (1, 2, 3))

assert replay(1, 5) == (-1510746, -1510744, -1510745)
assert replay(4, 11) == (-41298143394748, -41298143394478, -41298143394520)
~~~

*Provenance.* The physical model and mixed-word construction are from Theorem 5 and the exact scalar cap is from Theorem 7.1. Sections 9–10 use the December 1, 2026 research packet `smith-cap55-twisted-observations-20261201`, with proof SHA-256 `920be358eae5a9f02b2c3ca5921d782ed4df58e90e88cfbbbfb196fffceb6d2e` and independent audit SHA-256 `c2efb5ca19b5695d81907b164b793a7819bf8936d650b39e00f01cc2e3419c2c`. The antecedent integral filling, CSS erasure and holonomy problems are in `masked-integral-css-holonomy-20261123`. Its two-snapshot proofs use directed transfer on a different mask. The observable here uses the commutator of the two symmetric collocated returns on the scalar cap-55 realization. [Theory #136](https://github.com/the-omega-institute/trureturing-source-theories/pull/136) · [Theory #150](https://github.com/the-omega-institute/trureturing-source-theories/pull/150)

## 追加锚（本行以下为增补区）

## 11. Exact scalar cap for the five-edge theta with attached trees

This batch extends Theorem 7.1 to every finite rooted forest attached to its five-edge source and includes the scalar case $k=1$. Here $t\ge0$ counts attached **source edges**, $m=5+t$, and the substitution budget is always four; $t$ does not denote the error parameter used earlier in this volume. Section 12 treats erasure on the corresponding enlarged simplicial complex. No earlier manuscript bytes or claims are replaced.

**定理 11.1 (Exact adaptive scalar cap with a rooted forest).** Let $p$ be an odd prime, $k\ge1$, $R=\mathbb Z/(p^k)$ and $c=p^{k-1}$. Start with the source edges $ab,ac,cb,ad,db$, with the three branches directed from $a$ to $b$. Attach finite trees, each meeting the core at its root alone, with no further identifications creating a source cycle; their total edge count is $t$. Arbitrary depths, degrees, distinct roots and multiple branches at a root are allowed. Every source edge, including every attached edge, has the four private physical paths $U,P,L,Q$ of lengths $(4,5,4,5)$, respectively in the upper, upper, lower and lower layers. Each source vertex has exactly one actual vertical, directed from lower to upper.

An input is an integral circulation supported on this physical mask $G_t$. A query reads one actual oriented edge coordinate modulo $p^k$, at most once per coordinate. A full response word differs from that input's honest word on at most four coordinates, including possible vertical or off-mask coordinates. The input and entire response word are fixed before any private seed. Computation on finite candidate sets is unrestricted. For each of the four separate targets $H\in R$, $\mathbf 1_{H=0}$, the integral class $cH[u]\in H_1(X_t;\mathbb Z)=\mathbb Z/(p^k)[u]$ of Section 12, and $\mathbf 1_{cH[u]=0}$, the exact adaptive hard cap is

$$
A_4(G_t)=10m+5=55+10t.
$$

A deterministic policy attains this cap. The lower bound also holds for private randomized policies with pointwise almost-sure zero error and an almost-sure uniform hard cap. In particular $t=0$ gives $55$, and one attached source edge gives $65$. An instance sampled before the private seed satisfies the same statement by conditioning on that instance.

*Proof.* Normalize physical segment orientations by their individual signs. A source edge reversed to the working direction contributes its original sign $\epsilon_e$ when its gain is returned. With head-positive incidence $D$, conservation is exactly

$$
T_e=U_e+P_e+L_e+Q_e,\qquad S_e=U_e+P_e,\qquad DT=0,\qquad V=-DS,\qquad H=\sum_e\epsilon_e(U_e+Q_e).
$$

The signs are unit changes of coordinates preserving every discrepancy. Leaf elimination forces $T_e=0$ on every attached edge. The five core totals are exactly $(-x-y,x,x,y,y)$. Every such residue circulation has an integral lift: lift $x,y$, impose these exact integer totals and zero tree totals, lift $U,P,L$ independently, then set $Q=T-U-P-L$ and $V=-D(U+P)$ over the integers. Thus residue candidates introduce no spurious inputs. Before vertical queries, a proposed total vector is feasible precisely when the sum of its rowwise minimum horizontal discrepancy costs is at most four. After vertical queries include the actual equations $V=-DS$. A compatible prefix extends to a full static word by retaining its observed values and taking honest values elsewhere.

Use the standard screen $UPLQULQUPQ$, stopping at the first repeat unequal to its path's first reply. A completed clean row has counts $(3,2,2,3)$. At the correct total a changed row costs at least four discrepancies, and a changed gain at least five. A clean row with wrong total costs at least two. The known-total local policies of Theorem 3 have total caps $15,12,10$ for an ordinary flag at budgets $4,3,2$ with respectively two, one, zero endpoint verticals; a wrong-first-sum repeat flag has caps $12,10$ at budgets $3,2$, using horizontals alone. These caps include the entire unconfirmed prefix. A wrong-total clean row has its first gain at budget two and an elementary total cap $13$ at budget three: probe the fourth $U$; on agreement resolve $Q$ with at most two fresh copies; on disagreement probe $P,L$, stopping at a disagreement. The discrepancy counts in Theorem 3 prove each decision, and the required copies exist.

These local facts and the bare cap $55$ also hold at $k=1$. Indeed, in the parameterization $(U,P,L,Q,W)=(x,w-x,y-w,K-y,w)$ the certificate records difference equations on the four potentials $(0,x,y,w)$ and charges one per skipped equation. Every compatible assignment is represented by skipping its actual mismatches. Every reply belongs to a forced-value branch or its complement. A split with potentially coincident forced forms is declined unless their inequality was already witnessed; a terminal family forces a common formal $x-y$. Induction on these finite decision trees is valid in any additive coefficient group. The global bare-theta proof uses those policies, unit-sign translations, support and discrepancy counts. None of these operations requires $k\ge2$ or division by a nonzero residue. This supplies the extension beyond the wording of Theorem 7.1, rather than assuming that wording covers it.

Screen every tree row first, adding a sum flag at four whenever its first sum is nonzero. Do not query any core coordinate or vertical during this phase.

If no tree row flags, every reported tree gain is exact by the five-discrepancy bound, although its reported upper sum $\widehat S_e$ need not be exact. Run the bare cap-$55$ policy on direct core horizontals and the following simulated core verticals, each supplied by one query to the actual whole-mask vertical:

$$
\widetilde r_v=r_v+\sum_{e\text{ attached}}D_{ve}\widehat S_e.
$$

The desired honest value is $-\sum_{e\text{ core}}D_{ve}S_e$. If $d_F$ errors occurred on the screened tree horizontals, a wrong $\widehat S_e$ costs at least four there. Every attached source edge touches at most one core vertex, so at most $d_F$ core offsets can be wrong. Actual errors on core horizontals and core verticals total at most $4-d_F$. Their union with the induced offset errors has size at most four. Fixing the original full word fixes the tree estimates and all simulated replies simultaneously before the core policy begins. This is a full static word, even at unqueried vertices. The isolated honest core input is integral by the lift above. Add the exact tree gain to the decoded core gain, using at most $10t+55$ queries. A clean tree row can hide $P=d,L=-d,U=Q=0$ by changing its two screened $P$ and two screened $L$ copies to zero; the offset charge, rather than a claim that all clean coefficients are exact, handles this case.

If a tree flag occurs, screen every core row by repeats alone, then test feasible total vectors. Suppose the total vector is unique. Let $h\ge1$ be the number of flags and $r$ the number of wrong-total clean rows. Such clean rows lie in the core. Disjoint horizontal charges give $h+2r\le4$. Every correct-total clean row is fully exact, since a change would cost four in addition to the tree flag. If $r\ge1$, then $r=1$, each flag has local budget at most $4-2r-(h-1)\le2$ and uses cap ten without verticals, while the wrong clean row has budget at most three and cap thirteen. The total is at most $10m+3$.

For $r=0,h=1$, the only flag is an ordinary tree flag and all outside rows are exact. At each of its two distinct endpoints $v$, with $\sigma=D_{ve}$ and known outside upper incidence $O_v$, transform the actual reply to $-\sigma(r_v+O_v)$, whose honest value is $S_e$. Cap fifteen gives $10m+5$. For $h=2$, each flagged edge has an endpoint not incident to the other, by simplicity; those two endpoints are distinct and have exact outside contributions. Ordinary flags use their one-vertical cap twelve, and wrong-sum repeat flags use their horizontal cap twelve, giving $10m+4$. For $h\ge3$, each flag has budget at most two and cap ten. All local budgets include errors on any vertical used. Charges subtracted from other rows are on disjoint horizontal coordinates. No root vertical is duplicated.

It remains to treat ambiguous totals after a tree flag. For two compatible candidates $A,B$ with different totals, their difference support $C$ lies in the core and has at least three edges: a nonzero source circulation support has no vertex of degree one, even for nonunit coefficients. On each changed clean row the combined cost is at least two, and on each repeat-flagged core row each candidate costs at least one. Every flagged tree row also costs at least one for each candidate. Hence

$$
8\ge\operatorname{cost}(A)+\operatorname{cost}(B)
\ge2|C|+2\#\{\text{tree flags}\}\ge8.
$$

Equality forces a triangle, exactly one tree flag, and cost four already spent on horizontals by each candidate. Every compatible candidate has a partner of different total and is therefore saturated. All subsequent unqueried coordinates are truthful. A changed clean row has combined cost two: one candidate has its reported total and cost zero, and the other changes only a two-copy $P$ or $L$. Thus its first gain is correct. Rows outside the difference support, except the tree flag, have cost zero. Pairing every candidate proves that all clean gains are fixed over the entire feasible set. On a repeat-flagged row each candidate has cost one, so only that path can be wrong; a third-copy flag is resolved by its first two agreeing copies, and a second-copy flag is resolved by one fresh truthful third copy. These flags occur at positions five, six, seven or nine, so the row uses at most ten probes. A sum-flagged tree row uses one fresh truthful $U$ and $Q$, six probes total. This exit uses at most $10m$ queries. It does not assume a unique changed triangle or disjointness of the two core triangles. This completes the upper bound for every forest.

For sharpness use, on each source row, the two layer connectors $U-P,L-Q$ and the rectangles $U-L,P-Q$ closed with the two actual endpoint verticals. Each is an integral mask circulation of gain $\pm1$, including on a source bridge; its mark $c[u]$ is nonzero. On a zero transcript every witness must acquire five support hits before stopping. Let $B$ be the first query satisfying all these obligations. The $2m$ disjoint horizontal connectors force $B\ge10m$. If $B\ge10m+1$, follow zero through $B-1$ and then a witness acquiring its fifth hit at $B$. Through $B+3$ it and zero each fit four errors and have distinct targets, forcing at least $B+4\ge10m+5$ probes.

If $B=10m$, all these probes are horizontal, each connector has five hits, and the rectangle obligations force row counts $(a,b,b,a)$ with $a+b=5$ and $1\le a,b\le4$. At the pending $B$th query on path $j$, reply $+1$. The two circuits with $+1$ on $j$ and $-1$ on either opposite-gain path each have four old discrepancies; their supports away from $j$ are disjoint, including actual verticals. For the next four queries reply $+1$ on $j$ until the first query off $j$, choose a witness zero there, and follow it thereafter. Through $B+4$ that witness and zero both fit, forcing $B+5$. If all four queries stay on $j$, its length is five and its prefix count was one, as was its same-gain partner's. The circuit $+1$ on $j$ and $-1$ on that partner, with its actual closing verticals, has gain zero and one old discrepancy. An opposite-gain witness has unit gain and four old discrepancies. Both still fit and again force $B+5$. These are also distinct zero-test answers. Every such prefix has a full static extension for each candidate; arbitrary shared-vertical and off-mask queries are included. For private randomization, intersect the probability-one correctness and hard-cap events over the finitely many residue inputs and static words on the fixed finite complex. A seed in this intersection gives a deterministic policy to which the lower bound applies. No corruption is selected after observing the private seed. Recovering $H$ supplies the other three upper bounds, while the unit witnesses give all four lower bounds. $\square$

## 12. Exact prime-power CSS erasure on the enlarged complex

**定理 12.1 (Same-complex integral mark and exact erasure threshold).** Under the hypotheses of Theorem 11.1 the actual enlarged mask has $94+19t$ edges, $78+16t$ vertices and integral cycle rank $17+3t$. There is a finite simplicial complex $X_t$ retaining every one of these mask edges, with an off-mask three-edge circle $u$, such that

$$
H_1(X_t;\mathbb Z)=\mathbb Z/(p^k)[u],\qquad
i_*[z]=p^{k-1}H(z)[u]\quad(z\in Z_1(G_t;\mathbb Z)).
$$

For each integer $s\ge1$, put one $p^s$-level qudit on every actual edge of this same $X_t$, with vertex coboundaries as $X$ checks and signed boundaries of its actual triangles as $Z$ checks. The joint $+1$ code has dimension $p^{\min(k,s)}$. Erasure of **all** $94+19t$ physical mask edges is correctable exactly when $s\le k-1$. In particular the $p$-level code encodes one qupit, corrects this erasure for $k\ge2$, and fails at $k=1$.

*Proof.* There are $18m$ horizontal edges and $4+t$ verticals. Each row contributes fourteen private internal vertices, in addition to two copies of each source vertex. The connected mask therefore has the asserted counts and rank. Its gain-zero subgraph is connected: the $P,L$ paths and verticals connect the source endpoints, and both pieces of a $U$ or $Q$ cut at its marked segment remain attached to them. Choose a spanning tree in that subgraph. Orient its $17+3t$ fundamental mask circuits $\gamma_j$ so their gains $a_j$ are zero or one.

Apply the scalar construction of Theorem 5 to this whole mask. Along a private anchor path add off-mask three-edge circles and multiplication-by-$p$ digit relators $y^2x^b z^{-1}$, $b\in\{0,1\}$, with fresh output $z$. Unit elimination gives stage ends $x_i=p^i u$. Kill $x_k$ and impose $\gamma_jx_{k-1}^{-a_j}$ for **every** mask circuit, including the additional $3t$ generators. These unit pivots leave precisely $\mathbb Z/(p^k)[u]$ and the displayed inclusion. The mixed-relator option of Theorem 5 can be retained: replace two gain-one core relations by $(sv)^2s^{-3}x_{k-1}^{-1}$ and $s^3v^{-5}x_{k-1}^{2}$. Their exponent block $(-1,2;3,-5)$ has determinant $-1$ and forces $s=v=x_{k-1}$ in abelianization. It preserves the same mark and may retain the original surjective flat $A_5$ holonomy; holonomy is not needed for either conclusion here.

This is a simplicial realization, not a substituted abstract chain complex. Use the graph cylinder of Theorem 5, one rim word at each distinct positive height, its two-triangle strips with private vertices for each rim occurrence, and its private polygon ear fillings. Every bottom mask edge remains unmodified. Private occurrence vertices keep triangles distinct even for repeated rim edges. Each attached word disc has relative first homology zero and one relative two-dimensional generator with connecting boundary its signed rim word; the cylinder retracts to the graph. Thus the above presentation computes the homology of the actual simplicial boundary operators, over the integers and after every coefficient reduction.

For $R_s=\mathbb Z/(p^s)$ the same eliminations give $H_1(X_t;R_s)\cong\mathbb Z/(p^{\min(k,s)})$, with mask image generated by $p^{k-1}[u]$. Every modular mask cycle lifts to an integral graph cycle by a fundamental-cycle basis. The image vanishes exactly when $s\le k-1$; otherwise a gain-one connector represents a class of exact order $p$. A mask-supported centralizing $Z$ Pauli is precisely a mask cycle, and is a triangle-boundary stabilizer exactly when its class vanishes. A mask-supported centralizing $X$ Pauli is an ambient cocycle. It evaluates to zero on the edge-disjoint $u$. Since $H_0(X_t;\mathbb Z)$ is free, $H^1(X_t;R_s)=\operatorname{Hom}_{\mathbb Z}(H_1(X_t;\mathbb Z),R_s)$; hence this cocycle is a coboundary, over the composite ring as well. Equivalently zero evaluations on graph cycles integrate along a spanning tree to a vertex potential. Thus both supported Pauli centralizers are stabilizers at the claimed threshold; it is their logical quotient, not the centralizer itself, that is trivial.

The checks commute by $\partial_1\partial_2=0$. A supported Pauli not centralizing them has zero code compression, and a supported centralizing Pauli has scalar compression at the threshold. Generalized $p^s$-level Paulis span the entire erased operator algebra, proving the full erasure criterion. Conversely the connector gives a nonscalar supported logical $Z$ for $s\ge k$. For $s>k$ a valid detecting character is $u\mapsto p^{s-k}$, rather than $u\mapsto1$; at $s=k$ use $u\mapsto1$. Its commutation phase on the connector has order $p$. The code basis is indexed by cycles modulo boundaries, so its dimension is $|H_1(X_t;R_s)|=p^{\min(k,s)}$, without using vector-space rank over a composite ring. $\square$

## 13. Sources, verification and boundaries of this batch

This is a repo-derived extension of the scalar cap in Theorem 7.1 and the realization in Theorem 5, with the coefficient distinction of [Smith CSS Permutation Cocycle Obstruction, Theorem 24.1](SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md#24-exact-prime-power-css-threshold-and-the-lifting-scope). The reference baseline is Theory commit `fce69ad359d686205f2e856feddbe8c19b608f9f`. The complete December 3 proof is [proof.txt](../smith-theta-tree-20261203/proof.txt), SHA-256 `a790e61cdbc1de52a574f13fb4ebe54fa197bb484b5f849daa8483042dec9fba`; the separate [audit.txt](../smith-theta-tree-20261203/audit.txt), SHA-256 `a31590913cfd46fd0213b925f4f45ae47d4b13dbf90f6f897233c5bfe9098b1f`, supplies an independent proof and the clarification about centralizers modulo stabilizers. The [companion manifest](../smith-theta-tree-20261203/companion-manifest.json) identifies exact source bytes, the replay dependency closure and verification logs. This append was prepared from those two completed sources; no additional review worker was commissioned for it.

The supplied transfer replay passes 850 literal static-word cases, attaining 65 at one attachment and 85 at three. The independent audit adds 510 cases and 102 full-residue terminal joins, checks 19,560 lower-adversary continuations and the local certificates, and eliminates actual integer triangle columns on enlarged simplicial examples at $(p,k,t)=(3,1,1),(3,2,1),(5,2,2)$. The final degree-four example verifies that the old degree-three helper restriction is not a theorem hypothesis. The retained initial audit failure is that helper's assertion, followed by its documented independent mask-constructor correction and a passing final run. These are finite corroborations of the quantified proofs, not proofs by sampling, Lean acceptance or frozen coverage.

The result treats exactly four substitutions and the specified five-edge core with rooted tree attachments. It asserts no new exact cap for another error budget, an added source cycle, an arbitrary triangle-bearing source, joint detour totals, the full marked triple or the entire physical current. It does not transfer the joint heat/Smith cap 57 of Theorem 9.2 to attached trees. The marked target is the integral class on $X_t$ before any additional face kills it; a zero class on a subsequently modified complex has query cost zero even though physical $H$ retains its scalar problem. The $p^s$ erasure statement changes the local qudit dimension on the same $X_t$, not the scalar readout modulus or target. No binary extension, random-complex all-sheet repair conclusion, uniform vertex-check weight for unbounded source degree, or unchanged numerical locality/distance constants from the old 94-edge mask is claimed. Mathematical proofs are supplied; formalization remains outstanding.

## 追加锚（本行以下为增补区）

## 14. Exact adaptive current readout over every finite cyclic modulus

**定理 14.1 (Cyclic coefficient extension of the exact theta cap).** Let $G_t$ be the physical mask of §11, with $t$ attached source edges and $m=5+t$. For every $n\ge2$, query an integral mask circulation one physical coordinate at a time modulo $n$, with at most four substitutions in a full word fixed before the private seed. The exact adaptive hard cap is $10m+5$ for $H$ and its zero test. The same cap holds for $cH\bmod n$ and its zero test for every integer $c\not\equiv0\bmod n$. A deterministic policy attains the cap. The lower bound applies to pointwise almost-sure zero-error private randomization with a uniform almost-sure hard cap.

*Proof.* The physical equations and integral lift of §11 use integer addition and unit signs. Over $\mathbb Z/n$, lift the two free core totals $x,y$ and the first three path coefficients per row, then impose the integer totals $(-x-y,x,x,y,y)$ on the core and zero on the attached edges. Recover the fourth coefficient and the verticals from conservation. Every residue candidate thus has an integral lift. Any compatible prefix extends to a full static word by filling unqueried coordinates with that candidate's honest values.

In each known-total local certificate of Theorem 3 and §8, with total $K$, write $(U,P,L,Q,W)=(x,w-x,y-w,K-y,w)$. The available endpoint reply $W$ is a normalized physical vertical. Matching a reply imposes a difference equation on the potentials $(0,x,y,w)$. Within a connected component such an equation has a forced offset. Between components it joins them by addition and subtraction. A family can also skip the equation by charging one mismatch. Thus every actual feasible tuple follows a family which imposes its honest replies and skips its mismatches. The certificate separates forced reply forms only when their pairwise differences are already recorded as actual disequalities, up to sign. Hence those values are genuinely distinct in the residue group at that node. A reply either matches one of them or becomes the new symbol in the complement. A terminal family must force the same formal target $x-y$ as every other surviving family. Evaluation then gives the same gain $K+x-y$ for the actual candidates. Specializing to a smaller group may remove a branch whose disequalities cannot be realized. The preservation argument applies at every realized branch. It uses the same certificates, query budgets and physical capacities, including the confirmed and exhausted-path states of §8.

The bare cap-55 policy in §7 also applies over this residue group. The reservation $DF=\delta D_e$ with $\delta\ne0$ identifies $e$ from the two support vertices and determines $\delta$ from a unit incidence entry, including when $\delta=-\delta$. A nonzero difference of feasible totals has no vertex of degree one in its support, so it uses at least three edges and a three-edge support is a triangle. A change on the common total of the screened detour peers costs at least $2+3$, and fixed-total changes have the same path multiplicity costs. Subtracting the full reference vertical vector at the shared endpoints gives the same physical triangle continuation. The regular exits in §7 use the multiplicities $(3,2,2,3)$, equality or disequality of replies, and the minimum support bound. In the ambiguous triangle exit its two totals $a,b$ are distinct observed sums. The only possible single-coefficient change from the majority to total $b$ is addition of the nonzero difference $b-a$. Its feasibility is checked against the actual replies. The fresh checks, including the exhausted fourth-$U$ case, use these comparisons and the remaining mismatch counts. These arguments give all the same exits even when opposite increments coincide.

For the attached-tree transfer, screen every tree row as in §11. On a clean row the true and reported totals are zero. A gain change costs at least $3+2$ errors, and a wrong upper sum in a clean row costs at least four errors. If all tree rows are clean, add their exact gains and feed the bare policy the actual core verticals corrected by the screened tree contributions. An erroneous tree offset affects at most one core vertex per contributing tree edge. Charge each induced error to already spent tree errors. The simulated word is fixed by the full original word and has at most four errors. The total is at most $10t+55$.

With a tree flag, screen the core and enumerate feasible totals. For a unique total vector, write $h$ for the flag count and $r$ for the number of wrong-total clean rows. The disjoint horizontal charges give $h+2r\le4$. Every clean row whose first sum is correct is exact because a fixed-total change needs four errors in addition to the tree flag. When $r=1$ the wrong-total row takes at most thirteen probes and each flagged row at most ten. When $r=0$ and $h=1$, the sole tree flag uses the inclusive cap fifteen with its two actual endpoint verticals. With $r=0$ and $h=2$, choose distinct endpoints outside the other flagged row and use the inclusive cap twelve for each flagged row. With at least three flags each local budget is at most two and cap ten suffices. All endpoint corrections use known outside contributions and unit incidence signs.

When two compatible candidates have different totals, their difference support $C$ lies in the core. Each changed clean row costs at least two between the two candidates, and each flagged row costs at least one per candidate. As in §11 the combined cost is at least $2|C|+2$ from $C$ and the tree flag, and at most eight. Equality forces a triangle, one tree flag and saturation of both candidates. Pair each candidate with one of different totals to see that every remaining reply is honest. On changed clean rows the cost split is zero and two, and the cost-two change can occur only on $P$ or $L$. Every clean gain is exact. A repeat flag is resolved by a truthful third copy or by the two older agreeing copies. A sum flag needs just one fresh $U$ and $Q$. This uses at most ten queries per row. The transfer uses only equality, signed sums and the minimum support bound over the coefficient group.

For sharpness the integral connectors and rectangles of §11 have gain $\pm1$ and retain their supports under reduction modulo every $n\ge2$. Each must acquire five support hits on a zero transcript. The $2m$ disjoint horizontal connectors force the first time $B$ of satisfying all obligations to be at least $10m$. If $B\ge10m+1$, switch from zero at time $B$ to a witness with its fifth hit there. Both candidates fit through $B+3$. If $B=10m$, the horizontal counts in each row are $(a,b,b,a)$ with $a+b=5$. On the pending path $j$ the two opposite-gain witnesses, normalized to $+1$ on $j$, each cost four before $B$ and have disjoint support off $j$. Reply $+1$ on $j$ from $B$ and switch at the first query off $j$ to a witness zero at that query. If this happens by $B+4$, both zero and the selected witness still fit through $B+4$. If all five queries from $B$ stay on $j$, its count at $B$ was one, as was its same-gain partner's. The circuit closed through that partner has gain zero and one old discrepancy and fits the five replies, together with either opposite-gain witness. This again forces $B+5$. In both cases the target separates zero from a unit gain, which multiplication by any nonzero residue $c$ preserves. Every ambiguous prefix extends to both full static words. For private seeds, intersect the probability-one correctness and hard-cap events over the finitely many physical residue inputs and static words. The deterministic lower bound applies to any seed in that intersection.

## 15. Exact composite-qudit erasure on the same mask

**定理 15.1 (Same-mask CSS erasure and residue precision).** For every $n\ge2$ and $1\le c<n$, there is a finite simplicial complex $X$ containing the literal mask $G_t$ and an off-mask cycle $u$, such that $H_1(X;\mathbb Z)=\mathbb Z/n[u]$ and the inclusion sends $z$ to $cH(z)[u]$. The complex supports a flat $A_5$ connection with surjective based mask holonomy. For bounded source degree its check weights and the number of checks meeting an edge are uniformly bounded in $n,c,t$.

For $q\ge2$ use $q$-level edge qudits, vertex $X$ checks and triangle $Z$ checks on this same $X$. Let $g=\gcd(n,q)$ and $r=g/\gcd(g,c)$. The codespace has dimension $g$. The supported $Z$ logical labels form a cyclic group of order $r$, and erasure of the entire physical mask is correctable exactly when $r=1$, equivalently $g\mid c$. If $r>1$, then for physical coordinate replies modulo any $d\ge2$ with the static error model of Theorem 14.1, the logical label and its zero test each have cap $10m+5$ when $r\mid d$. When $r\nmid d$, neither is identifiable even from the whole honest residue word. For $r=1$ both targets are constant.

*Proof.* Use the connected gain-zero spanning tree of Theorem 5, orienting each mask chord so its fundamental cycle has gain zero or one. Extend the graph by a path of private anchors with unfilled auxiliary circles, including $u$. Build integer multiples $nu$ and $cu$ in the abelian presentation by binary digits, starting a chain at $u$ and adding a fresh circle $z$ for each relation $y^2u^b z^{-1}$, where $b$ is the next bit. Cap the terminal circle for $n$. Each output coefficient is an integral unit pivot. For each mask generator $\gamma$ of gain $a$ use $\gamma u_c^{-a}$, where $u_c$ represents $cu$ and can be $u$ itself. Replace two of the mask relations by the mixed pair of Theorem 5, using $u_c$ as compensator. Its integer $2\times2$ block has determinant $-1$ and gives the same two mask inclusions. Eliminating these pivots gives the asserted cyclic group and the inclusion of every mask cycle, including all attached-tree coordinates.

Use the graph cylinder and distinct-height word discs from Theorem 5. The strip has private vertices for the separate occurrences on each rim. The polygon ears fill the disc with bounded degree. The relative boundary of each disc is its signed word on the cylinder, which retracts to the original graph and anchors. Hence the presentation computes the integral inclusion for the actual simplicial chain complex. Each word uses a bounded number of simple paths and circle or fundamental-cycle traversals. There is at most one rim per level. A bounded source degree therefore gives bounded vertex degree, bounded vertex-check weight and bounded incidence of triangle checks at an edge. Assign identity $A_5$ holonomy to $u$ and the auxiliary circles. With the two distinguished mask chords assigned the generators of Theorem 5, all digit, individual and mixed relators have identity product. This yields the flat connection with mask image $A_5$.

The clock and shift operators at dimension $q$ have commutator phase $\exp(2\pi i/q)$, and the checks commute by $\partial_1\partial_2=0$. The stabilizer has no nonidentity scalar because its commuting pure $X$ and pure $Z$ groups have that property and their product can be scalar only when both exponent vectors vanish. Character orthogonality gives $|\operatorname{im}\partial_1^{\mathsf T}|=|\operatorname{im}\partial_1|$ over $\mathbb Z/q$. Taking the trace of the stabilizer average therefore gives
$$
\dim\mathcal C
=\frac{q^{|E(X)|}}{|\operatorname{im}\partial_1^{\mathsf T}|\,|\operatorname{im}\partial_2|}
=\frac{|\ker\partial_1|}{|\operatorname{im}\partial_2|}
=|H_1(X;\mathbb Z/q)|=g.
$$
The last group is cyclic with survivor $[u]$, by integral universal coefficients with free $H_0$. A supported commuting $Z$ Pauli is a graph cycle over $\mathbb Z/q$ and lifts integrally by the graph fundamental-cycle basis. Its possible homology classes are exactly $\langle c[u]\rangle$: a unit-gain connector realizes the generator. A supported commuting $X$ Pauli is a cocycle that vanishes on the off-mask $u$, hence on all homology. Integrate on a spanning tree of the ambient one-skeleton to produce a vertex potential. The cocycle minus its coboundary vanishes on the tree and then on each chord by evaluating the corresponding fundamental cycle. Thus the supported $X$ logical group is trivial at every $q$.

The tensor Weyl operators span the full operator algebra on the erased sites. A Pauli with a nontrivial check commutator compresses to zero on the code and stabilizers compress to scalars. For $r>1$ the unit connector has nonscalar compression: on the cyclic homology group a character sending $[u]$ to $q/g$ in $\mathbb Z/q$ detects $c[u]$, and it lifts to a cocycle by universal coefficients with free $H_0$. Its Weyl phase with the connector is $\exp(2\pi i c/g)\ne1$. The scalar-compression criterion gives exact erasure correctability iff $r=1$.

Finally $cH[u]$ in $\mathbb Z/g$ is determined exactly by $H\bmod r$. If $r\mid d$, recover $H\bmod d$ via Theorem 14.1 and reduce. The same unit-gain lower witnesses have distinct logical labels and zero tests. If $r\nmid d$, multiply the integral unit-gain connector by $d$. It has the all-zero honest word modulo $d$, yet its label and zero test differ from those of zero. At $(n,c,q)=(p^k,p^{k-1},p^s)$ this gives $r=1$ for $s<k$ and $r=p$ for $s\ge k$.

## 16. Sources and replay for the cyclic extension

The cap extends §§7–8 and §11 by checking their physical certificates at coinciding opposite increments and at nonunit total differences. The simplicial construction extends Theorem 5 and §12 by implementing $n$ and $c$ with unit-pivot digit relations and checking both supported Pauli groups over composite coefficients. These are extensions of the repository proofs. The cap concerns scalar coordinate queries with four substitutions. The CSS statement concerns full physical erasure on the same edges.

[Exact finite replay](../smith-theta-cyclic-20261203/replay.py) uses the previously published transfer code, including its independent terminal join. It checks signed static words, sharp continuations at the tested tree sizes, and unit and nonunit increments at binary powers and mixed moduli. The quantified result follows from the proofs above.

## 追加锚（本行以下为增补区）

## 17. Simultaneous composite-qudit distance transition

**引理 17.1 (Minimum support of a nonzero mask gain).** Over every $\mathbb Z/q$ with $q\ge2$, a cycle on $G_t$ of nonzero gain has at least nine supported edges. A unit-gain cycle of support nine exists on every source row.

*Proof.* At each internal path vertex the boundary equation uses two unit signs, so after normalization the coefficients are constant along each horizontal path. A nonzero coefficient occupies the entire path. If the source total vector $T$ is nonzero, its support has no degree-one vertex because its equation there would be $\pm T_e=0$. Since the source is simple, that support has at least three rows. Each such row uses at least four physical edges, giving at least twelve edges.

If $T=0$ and the gain is nonzero, some row has $U+Q\ne0$. On that row $P+L=-(U+Q)$ is also nonzero. The path pairs $UP,UL,QP,QL$ have total lengths $9,8,10,9$ respectively. Three horizontal paths use at least twelve edges. With at most eight edges the only possible support is the full $U$ and $L$ paths of this row. It has no verticals. At the upper tail of the row, the sole surviving incident coefficient is the signed nonzero $U$, a contradiction. All comparisons take place in $\mathbb Z/q$, including the test for $T=0$ and the case of increments of order two. The signed upper connector $U-P$ has unit gain and nine edges.

**定理 17.2 (Same-complex distance for all coefficient dimensions).** Fix the complex of Theorem 15.1 and a power of two $L>27$. There is a single refinement $X_L$ retaining the entire original $G_t$ and its integral inclusion and flat $A_5$ holonomy. For every $q\ge2$ with $g=\gcd(n,q)>1$, its CSS distances satisfy
$$
d_X\ge L,\qquad
\begin{cases}
d_Z\ge\lceil L/3\rceil & g\mid c,\\
d_Z=9 & g\nmid c.
\end{cases}
$$
Here $d_X,d_Z$ are the minimum support sizes of nontrivial logical Paulis of each type. The same mask has the erasure and precision properties of Theorem 15.1. For bounded source degree, the check weights and participation per edge are bounded uniformly in $L,n,c,t,q$.

*Proof.* Use the refinement of Theorem 5. Add $L$ empty cylinder levels with edge-disjoint copies of the off-mask survivor $u$. Subdivide ambient edges into $L$ segments and use the compatible triangular lattice in each ambient triangle. Attach the coarse mask to its meshed copy by $\log_2 L$ bisection bands followed by $L$ ordinary graph-cylinder bands. A bisection band over $ab$ has triangles $\{a,b,w\}$, $\{a,w,a'\}$, and $\{b,b',w\}$, where $a',b'$ are the endpoint copies and $w$ is the upper midpoint. This is a cylinder from the coarse graph to its subdivision. One may realize its three triangles in the rectangle over $ab$ with $w$ halfway along the top side. The bottom and top inclusions are homotopy equivalences of the collar. Retracting the collar onto the fine top graph preserves the integral inclusion, the flat representation up to gauge, and the survivor classes. Pulling the representation back by this retraction gives the flat structure on the refined complex. Mesh valence is bounded inside each old simplex. The incident old edges and faces at the old vertices and edges were bounded, and each band meets only its neighbors, which gives the uniform locality bounds.

A nontrivial cocycle over $\mathbb Z/q$ has nonzero evaluation on the survivor $[u]$. It therefore occupies at least one edge in each of its $L$ disjoint representatives, giving $d_X\ge L$.

Each connected component of a cycle support is a cycle. Take a connected cycle support of fewer than $L/3$ edges. If it touches the bisection bands it cannot reach outside the collar. To do so it would have to cross all $L$ ordinary bands, with each edge changing level by at most one. If it avoids the bisection bands, project the ordinary bands onto their common fine graph in the ambient mesh, fixing the mesh. The graph projection is simplicial and is a deformation retraction on this part of the complex. The image of the supporting subgraph is connected and has at most as many edges. Use this entire subgraph before any coefficient cancellation. At any selected vertex of that image, one coarse barycentric coordinate is at least $1/3$. That coordinate is defined on the entire complex by piecewise interpolation and is zero on coarse simplices without its vertex. Along each fine edge it changes by at most $1/L$. Fewer than $L/3$ edges therefore keep it positive everywhere in the image. The image lies in the contractible open star of its coarse vertex and has trivial ambient homology class.

For the collar case, the bottom mask maps onto the collar homology and its ambient image is $\langle c[u]\rangle$. If $g\mid c$ that image is zero, proving $d_Z\ge\lceil L/3\rceil$. If $g\nmid c$ the nine-edge connector is a nontrivial $Z$ logical. For the matching bound, a support of at most eight edges in the collar can be projected simplicially to the bottom mask. Project the ordinary bands to the first level and each bisection band down by sending endpoint copies to their originals and each midpoint to one of its two endpoints. Each simplex maps to a simplex, so the support cannot increase. The composite fixes the bottom inclusion, which is a homotopy equivalence, and induces its inverse on collar homology. Lemma 17.1 kills the gain of the projected cycle and hence its ambient class. Thus $d_Z=9$ in this regime and, since $L>27$, the Pauli distance is nine.

## 18. Oriented heat on the same refined complex

**定理 18.1 (Joint cap across the coefficient and erasure transition).** Use the realization of Theorem 15.1 with the two gain-one connectors, mixing words and height placement of §9, and a refinement $X_L$ as in Theorem 17.2. Under the stationary oriented root-frame model of §9 and arbitrary fixed positive finite conductances, two returns at $h,2h$ determine the oriented $A_5$ five-cycle class for small $h$ with additive operator-norm error at most $c_0h^{11}$. At error at least $C_0h^{11}$ the two classes can supply the same full stream for every time in $(0,2h]$ even with every scalar reply. The constants are for the fixed weighted complex. The same conclusions hold before refinement.

Pair the heat class with $H\bmod d$, its zero test, or either target for any nonzero multiple of $H\bmod d$, where $d\ge2$ is the modulus of the physical replies. The exact joint hard cap is $10m+7$ in the static four-substitution model. More generally, take the scalar target to be the integral mark or the CSS label, or their zero tests, and put $r$ equal to its order on a unit-gain connector. The joint cap is $10m+7$ for $r>1$ and $r\mid d$, and two for $r=1$. If $r\nmid d$, the joint target is already unidentifiable with all honest data. The finite cap statements allow measurable pointwise zero-error private randomization with an almost-sure uniform hard cap and also hold in the stated small-error heat range.

*Proof.* The connectors are the upper $U_{ab}P_{ab}^{-1}$ and the lower $Q_{ac}L_{ac}^{-1}$ based over the $a$ vertical. Start the gain-zero tree with their chord-deleted parts and that vertical, then extend using the connected gain-zero subgraph. Put the mixed discs at heights 6 and 7 and all other discs, including the digit and cap relators, at distinct heights at least 8. The mixed compensators are $u_c^{-1},u_c^2$ on the two words in §9. The prior integer presentation and $A_5$ assignments hold on this literal enlarged mask.

Before refinement a closed root walk with at most eleven moves cannot reach height six. Projection to the bottom graph at these levels sends moves to single edges or holds and preserves the product along the closed walk. On $X_L$ such a walk cannot reach past the collar. The simplicial projection of that collar onto its coarse bottom sends each move to at most one edge, fixes the basepoint and induces the inverse of the bottom inclusion on based fundamental groups. The refined flat connection restricted to the collar and the pullback of the bottom connection along this projection have the same based representation. They are gauge equivalent by a vertex gauge equal to identity at the root. To see this, choose a path from the root to each vertex and compare its transports in the two assignments. Equality of based loop transports makes that comparison conjugate the two edge assignments on every edge. Extend the gauge to the other vertices. Thus on the collar we can use the actual bottom-edge transport on each edge projecting to an edge, and identity on edges projecting to a point. This conjugates the weighted Laplacian vertexwise and preserves the root block in its fixed frame. In either case the bottom graph controls the first eleven orders of the heat expansion.

Delete projected stationary steps and backtracks. Each remaining internal subdivision vertex of a path has degree two in the bottom mask, so a marked segment used by the projected walk occurs in a complete path traversal. Any complete horizontal traversal costs at least four factors and gives one traversal of a source row. The source walk is closed, hence with at most two traversals they must use the same row in opposite directions. This excludes using both of the distinguished marked rows in the first eleven orders. The upper mark first occurs at order nine via its same-layer companion. The lower marked path has length five, needs a companion of length at least four, and needs at least two physical layer switches because the root is upper. It first occurs at order eleven. The bottom connectors realize both lengths on actual edges of the refined complex.

Write $C_j=((-L_{\mathrm{conn}})^j)_{rr}$ for the coefficients before the factorials, where $L_{\mathrm{conn}}$ is the actual weighted connection Laplacian. A walk factor is either $w_{xy}$ times the edge transport on a move or $-d_xI$ on a hold, with $d_x$ the full weighted degree. For every $j\le11$, the projection classification allows only the transports $I,S,S^{-1},T,T^{-1}$. Before order nine it allows only $I$, and before order eleven it excludes $T^{\pm1}$. Reversing a closed walk pairs inverse transports with equal real weight, since the conductances are symmetric and holds have the same factors. Define $A=S+S^{\mathsf T}$ and $D_5=T+T^{\mathsf T}$. The refined coefficients obey
$$
\begin{aligned}
C_j&=\gamma_j I && (j\le8),\\
C_9&=\gamma_9 I+\alpha A,\qquad
C_{10}=\gamma_{10}I+\alpha_{10} A,\\
C_{11}&=\gamma_{11}I+\alpha_{11} A+\beta D_5.
\end{aligned}
$$
Here $\alpha$ is the sum of the weight products of the actual order-nine walks of transport $S$, and $\beta$ is the corresponding sum for $T$ at order eleven. Every walk in either sum consists entirely of moves by the minimum length bound. Each sum is bounded below by the positive product of the conductances on one literal bottom connector walk, counting the root stem twice where used. Thus neither coefficient cancels, even if the other coefficients contain holds. The two directions $A,D_5$ are the same fixed matrices as in §9. In the oriented orthonormal representation, $\operatorname{Pf}([A,D_5])=3\sqrt5$. Hence the first nonzero commutator term of the two refined returns is
$$
\frac{(2^{11}-2^9)\alpha\beta}{9!\,11!}\,h^{20}[A,D_5].
$$
Its Pfaffian has a strictly positive leading coefficient on the reference input, and changes sign on the odd conjugate. The norm estimates of §9 give survival of the sign for error at most $c_0h^{11}$. Its reflection commuting with the order-nine term also commutes with the root expansion through degree ten. Using the two reflected/mirrored midpoint blocks gives the same full stream above the stated lower error bound. The scalar word can be fixed identically because the scalar experiment and the connection are independent.

For the joint upper bound use the two returns and the sharp scalar policy of Theorem 14.1. For an integral or CSS mark the scalar target is a function of $H\bmod r$, and a unit gain distinguishes its values and its zero test when $r>1$. If $r\nmid d$, compare a zero circulation with the unit-gain connector multiplied by $d$, keeping one fixed heat instance. Their honest scalar streams coincide but the targets differ.

For a deterministic lower bound every correct branch needs two root queries. At every other vertex a mirror frame cancels the simultaneous odd conjugation, and at a sole root query the real symmetric reply admits an odd reflection in its commutant. Hence any branch with at most one root reply has a matching transcript under the opposite class. For private randomized strategies draw independent stationary Haar frames as in §9. For a fixed scalar instance and seed, the transcript before the first root query then has the same law under the two classes. The time of that query is independent of the root frame, and its conditional reply law is the same by the single-block reflection. The stopped transcript before a second root query also has the same law, so pointwise zero error forces two such queries almost surely. The scalar input and static word have finitely many residue possibilities. Intersect the probability-one events over all of them on one fixed class. Fix a tuple of frames and seed in that intersection. Simulating its heat replies turns the strategy into a deterministic scalar decoder whose hard cap is reduced by at least two, proving the matching joint lower bound. The same reasoning uses exact heat replies inside the permitted noisy model.

## 追加锚（本行以下为增补区）

## 19. Five-substitution ambiguity, cyclic label cosets and fixed detour recovery

Retain the literal mask $G_t$ of §§11–15: the source has edges $ab,ac,cb,ad,db$, directed along the three $a$–$b$ branches, and a rooted forest with $t\ge0$ attached source edges. Put $m=5+t$. Each row has paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$ and each source vertex has its actual lower-to-upper vertical. The mask has $94+19t$ physical coordinates. In working orientations, with head-positive source incidence $D$,

$$
T=U+P+L+Q,\qquad DT=0,\qquad V=-D(U+P),\qquad H=\sum_e\epsilon_e(U_e+Q_e),
$$

where $\epsilon_e\in\{\pm1\}$ restores the original source orientation. All distance statements count actual physical coordinates, including the verticals. For every reply modulus $d\ge2$, an input is an integral mask circulation read modulo $d$; a coordinate is queried at most once. The input and entire substituted reply word are fixed before any private seed. Zero-error randomized policies mean pointwise almost-sure correctness with a uniform almost-sure hard cap. Finite candidate-set computation is unrestricted.

Every residue circulation lifts integrally: its core totals are $(-x-y,x,x,y,y)$ and its tree totals vanish. Lift $x,y,U,P,L$ to integers, impose those exact totals, and set $Q=T-U-P-L$ and $V=-D(U+P)$. Thus the residue candidates below are genuine reductions of physical integral inputs. The complete source is [the five-substitution proof](../theta-five-substitution-list-20261204/proof.txt); the four-error comparison uses the cyclic theorem of §14, not an inference from prime-power coefficients alone.

**定理 19.1 (All-moduli short differences and the sharp residue-current list).** For every $t\ge0$ and $d\ge2$, every nonzero residue circulation supported on at most ten coordinates is $\delta W$, with $0\ne\delta\in\mathbb Z/d$, for exactly one row direction $W$ in the following table. Unlisted path coefficients and verticals are zero.

$$
\begin{array}{c|c|c|c}
W&\text{path coefficients on row }e&\text{actual verticals}&|\operatorname{supp}W|\\ \hline
A_e&U=1,\ P=-1&0&9\\
B_e&Q=1,\ L=-1&0&9\\
C_e&U=1,\ L=-1&V_v=1,\ V_w=-1\quad(e:v\to w)&10
\end{array}
$$

Each has integral gain $H(W)=\epsilon_e$. For a full mask reply word $\rho$, define

$$
\mathcal L_5(\rho)=\{z\in Z_1(G_t;\mathbb Z/d):\operatorname{dist}(z,\rho)\le5\}.
$$

Then $|\mathcal L_5(\rho)|\le2$, sharply for every $t,d$. Two candidates differ by one of the table's nonzero multiples and have the same source totals, hence the same detour pair $(x,y)\bmod d$.

There is an exhaustive description of two-candidate reply words. If their difference support has size $L$, let $a,b$ count positions on it matching respectively the first and second candidate, let $h$ count positions matching neither, and let $f$ count mismatches with their common values outside it. For $L=9$ one has $f=0$ and

$$
(a,b,h)\in\{(4,5,0),(5,4,0),(4,4,1)\};
$$

the last case is possible only when $d\ge3$. For $L=10$ one has $f=h=0$ and $a=b=5$. Conversely these patterns give distance at most five from both candidates.

*Proof.* A nonzero path coefficient occupies its entire path because internal conservation has unit signs. If $T\ne0$, the support of the source circulation has no degree-one vertex: its conservation equation there would force its sole nonzero coefficient to vanish. The source is simple, so at least three rows have nonzero totals, costing at least twelve horizontal coordinates. Thus $T=0$. Each occupied row then has at least two occupied paths. Two occupied rows cost at least sixteen horizontals, and three paths in one row cost at least thirteen. Only one row and two paths remain. Their coefficients are opposite, and their support sizes, including the actual forced verticals, are

$$
UP:9,\quad LQ:9,\quad UL:10,\quad UQ:11,\quad PL:11,\quad PQ:12.
$$

This proves the classification, including nonunit coefficients and characteristic two. The displayed vertical signs follow directly from $V=-D(U+P)$.

For distinct table directions $W,W'$ and any nonzero $\delta,\eta$,

$$
|\operatorname{supp}(\delta W-\eta W')|\ge11.
$$

Different rows retain at least sixteen horizontal positions. On one row, $A,B$ retain eighteen; $A,C$ retain all of $P,L$ and both verticals, totaling eleven; $B,C$ retain $Q,U$ and both verticals, again eleven. Shared-path cancellation cannot remove those positions. Any two radius-five candidates differ on at most ten positions. Fixing two candidates, the classification and this separation force every further one onto their same affine circuit line $z_0+\alpha W$. Its support length is $L=9$ or $10$, and distinct parameters have distinct values at every support position, since all coefficients there are units $\pm1$. Each radius-five candidate must match $\rho$ on at least $L-5$ such positions. Three candidates would require $3(L-5)>L$ disjoint matching positions, impossible.

For two candidates the distance inequalities are exactly

$$
a+b+h=L,\qquad b+h+f\le5,\qquad a+h+f\le5.
$$

They imply precisely the listed patterns. At $d=2$ there is no third symbol for $h=1$; at $d\ge3$ such a symbol exists. To attain two, choose an integral nine-coordinate connector $W$ sign-normalized by $H(W)=1$. Let $\rho$ equal $W\bmod d$ on four of its support coordinates and zero elsewhere. Its distances from $0$ and $W\bmod d$ are four and five. Both integral codewords and the entire common reply word are fixed before any private seed. Querying all $94+19t$ mask coordinates and enumerating residue circulations returns the exact list, so the optimal guaranteed residue list size is two. This is an attainable query upper bound, not an optimal list-query cap. $\square$

**定理 19.2 (All compatible cyclic labels and the scalar boundary on the native complex).** Let the target be $\lambda H$, where $\lambda$ has finite order $r\ge1$, identifying its cyclic values with $H\bmod r$. Put $a=\gcd(r,d)$. For every full reply word $\rho$, its complete set of integral-input labels compatible with at most five substitutions is exactly

$$
\mathcal C_5(\rho)=
\bigcup_{z\in\mathcal L_5(\rho)}
\left(H(\widetilde z)+\langle d\rangle\right)
\subseteq\mathbb Z/r,
$$

where $\widetilde z$ is any integral lift and $\langle d\rangle$ is the subgroup generated by $d$ modulo $r$. Each coset has $r/a$ elements. With two residue candidates the cosets coincide exactly when their lifted gains agree modulo $a$. The exact maximum, over admissible full words, is

$$
\max_\rho|\mathcal C_5(\rho)|=\min(2,a)\frac r a.
$$

For both the label and its zero test, the exact adaptive hard caps with four or five substitutions are

$$
\begin{array}{c|c|c}
\text{arithmetic condition}&A_4&A_5\\ \hline
r=1&0&0\\
r>1,\ r\mid d&10m+5&\infty\\
r>1,\ r\nmid d&\infty&\infty
\end{array}
$$

Here $\infty$ means unidentifiable even from all physical coordinates.

In particular retain the native simplicial construction of §§14–15, for $n\ge2$ and $1\le c<n$:

$$
H_1(X;\mathbb Z)=\mathbb Z/n[u],\qquad i_*[z]=cH(z)[u].
$$

For the integral mark and the same-complex $q$-level CSS mask label, respectively, use

$$
r_{\rm int}=\frac n{\gcd(n,c)},\qquad
r_{\rm CSS}=\frac g{\gcd(g,c)},\qquad g=\gcd(n,q),\quad q\ge2.
$$

The CSS code dimension is $g$, and erasure of the entire physical mask is correctable exactly when $r_{\rm CSS}=1$. These readout caps concern scalar coordinate queries for logical labels.

*Proof.* Two integral lifts of a fixed residue current differ coordinatewise by multiples of $d$, so their gains differ by a multiple of $d$. Conversely adding $djW$ for an integral unit-gain connector realizes every gain in $H(\widetilde z)+d\mathbb Z$ without changing its residue word. This proves the exact union, including every compatible coset, and its independence of the chosen lifts. The subgroup has index $a$ and size $r/a$. Theorem 19.1 gives at most two cosets, among $a$ available cosets. If $a=1$, any honest residue word already permits all $r$ labels. If $a\ge2$, the fixed zero/unit-connector word in Theorem 19.1 realizes the distinct cosets indexed by $0,1\bmod a$, attaining the bound.

When $r\mid d$ and $r>1$, §14's cyclic four-error decoder applies after reducing replies modulo $r$, which cannot increase the number of substitutions. It gives $10m+5$. Its signed integral unit lower witnesses retain their supports modulo every $d$ and distinguish these labels and their zero tests, giving the same lower bound, including private randomization as in §14. This uses the established all-cyclic theorem, with its difference-equation certificates and witnessed disequalities; it requires neither division by nonunits nor distinct opposite increments. If $r\nmid d$, the integral inputs $0,dW$ have identical honest words modulo $d$ and distinct labels and zero statuses. This proves impossibility even without errors.

For five substitutions and any $r>1$, the fixed inputs $0,W$ and fixed common word from Theorem 19.1 have distinct labels and zero statuses. Set every off-mask reply to their common honest value zero as well. Every adaptive policy sees the same answers in both instances. Private randomization produces identical output distributions, which cannot be almost surely correct for both. The codewords and corruptions were fixed before the seed; no seed-dependent adversary is needed. A constant target requires zero queries.

The native map is the integral inclusion supplied by the same unit-pivot digit relations and unimodular mixed block of §15, realized by its actual graph cylinder and private strip-and-ear simplicial attachments; none of these is replaced here. Reducing those integer relations gives $H_1(X;\mathbb Z/q)=\mathbb Z/g[u]$, with mask image generated by $c[u]$. These generators have precisely the stated orders. The CSS basis is indexed by cycles modulo triangle boundaries, so the dimension is $g$, also over composite $q$. Every modular mask cycle lifts integrally, hence the supported $Z$ logical group vanishes exactly when $g\mid c$. A mask-supported ambient cocycle evaluates to zero on the off-mask generator $u$, so it is a coboundary; thus the supported $X$ logical group always vanishes. Composite-dimensional Weyl operators span the erased operator algebra, giving the full erasure criterion of §15. All mask edges, the inclusion map and the off-mask representative are unchanged. $\square$

**定理 19.3 (Exact fixed five-substitution detour recovery and an adaptive upper bound).** For every $t\ge0$ and $d\ge2$, the genuine source detour pair $(x,y)\bmod d$, with core totals $(-x-y,x,x,y,y)$, has exact minimum fixed query count

$$
N^{\rm fixed}_5(x,y)=72.
$$

A deterministic fixed allocation attains it on the actual mask. Consequently $A^{\rm detour}_5\le72$. No adaptive lower bound for detour recovery is asserted here.

*Proof.* On each of the four paths of core row $e$, query $w_e$ distinct physical coordinates, where

$$
(w_{ab},w_{ac},w_{cb},w_{ad},w_{db})=(4,4,3,4,3).
$$

The lengths $(4,5,4,5)$ permit this allocation, using $4(4+4+3+4+3)=72$ queries. Its three branch weights are $(4,7,7)$. A nonzero difference of source totals changes at least two branches. On each changed row at least one path coefficient changes, costing at least $w_e$ queried discrepancies. Thus different detour pairs have queried words at distance at least $4+7=11$. Radius-five decoding determines the pair uniquely, irrespective of vertical or tree currents.

For necessity fix any query set. In the upper layer let each row weight be the smaller of its query counts on $U,P$; in the lower layer use the smaller count on $L,Q$. In either layer write $W_0,W_1,W_2$ for the sums along the shared branch $ab$ and the two detour branches $ac,cb$ and $ad,db$. Each pair of branches carries an actual integral unit source circuit, routed entirely through the cheaper path on every row of that layer. Its vertical current is zero since the routed source flow is itself conserved. It changes the detour pair and meets exactly $W_i+W_j$ queried coordinates. If this were at most ten, a single queried reply word could be split within five substitutions of both it and zero; extend separately by honest values on unqueried coordinates to obtain two full static admissible words. Fixed recovery therefore requires

$$
W_i+W_j\ge11\qquad(i\ne j).
$$

The shared branch is one row and its shorter path has length four, so $W_0\le4$. Consequently

$$
W_0+W_1+W_2\ge W_0+2(11-W_0)=22-W_0\ge18.
$$

Each row's two path query counts sum to at least twice its smaller count. Each layer thus requires at least $36$ core horizontal queries, totaling $72$. These witnesses have zero vertical, tree and off-mask coordinates, so such probes cannot reduce the lower bound. If the fixed query set is privately randomized, there are finitely many possible sets on the fixed complex; any deficient set of positive probability supplies a fixed ambiguous input/word pair contradicting pointwise almost-sure zero error. The lower bound concerns fixed sets only; the displayed allocation supplies the stated adaptive upper bound. $\square$

## 追加锚（本行以下为增补区）

## 20. Sharp six-substitution lists and cyclic ambiguity on the native mask

Retain the five-edge source core $ab,ac,cb,ad,db$, its three branches directed from $a$ to $b$, and arbitrary finite rooted trees, each meeting the core only at its root and creating no further source cycle. Here $t\ge0$ continues to count attached source edges, $m=5+t$, and the substitution budget is six. Every source row has the original four private paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$ and every source vertex has its actual lower-to-upper vertical. Thus the unchanged mask $G_t$ has $94+19t$ physical coordinates. In working orientations, with head-positive incidence $D$ and original source-orientation signs $\epsilon_e\in\{\pm1\}$,

$$
T=U+P+L+Q,\qquad DT=0,\qquad
V=-D(U+P),\qquad H=\sum_e\epsilon_e(U_e+Q_e).
$$

Let $R=\mathbb Z/d$ for an arbitrary $d\ge2$. Inputs are integral mask circulations, read modulo $d$, and a coordinate can be queried at most once. The input and the entire substituted word are fixed before any private seed. Randomized zero error means pointwise almost-sure correctness with a uniform almost-sure hard cap. Computation on finite candidate sets is unrestricted. For a full physical mask reply $\rho$, put

$$
\mathcal L_6(\rho)=
\{z\in Z_1(G_t;R):\operatorname{dist}(z,\rho)\le6\}.
$$

Distances count individual physical segments and actual verticals. If ambient off-mask replies are included, their discrepancies from the common honest value zero also spend the same budget; all sharp witnesses below set these replies to zero. Partitioning a list by $T$, or describing the case of a common $T$, conditions on the candidates in this full reply list. No source total, path coefficient or normalized endpoint value is supplied as an additional observation.

Every residue candidate has an integral lift. Its core totals are $(-x-y,x,x,y,y)$ and its tree totals vanish. Lift $x,y$ and the three independent path coefficients $U,P,L$ on each row to integers, impose these exact integral totals, and set $Q=T-U-P-L$ and $V=-D(U+P)$. This preserves every physical residue coordinate and proves $DT=0$ integrally.

**定理 20.1 (All short differences and the sharp six-substitution current list).** Every nonzero residue circulation of support at most twelve is one of the following:

1. A circulation on a single source row $e:v\to w$ using exactly two paths. In the table, the first named path has coefficient $\delta$, the second has coefficient $-\delta$, where $0\ne\delta\in R$; all other paths and verticals vanish.

   $$
   \begin{array}{c|c|c|c}
   \text{paths}&(V_v,V_w)&\text{physical support}&H\\ \hline
   UP&(0,0)&9&\epsilon_e\delta\\
   LQ&(0,0)&9&-\epsilon_e\delta\\
   UL&(\delta,-\delta)&10&\epsilon_e\delta\\
   UQ&(\delta,-\delta)&11&0\\
   PL&(\delta,-\delta)&11&0\\
   PQ&(\delta,-\delta)&12&-\epsilon_e\delta
   \end{array}
   $$

2. A nonzero multiple of the signed unit circulation around one of the two core triangles, carried entirely by its three $U$ paths or entirely by its three $L$ paths. It has twelve horizontal coordinates and no vertical support.

Consequently,

$$
\max_{\rho:\,\mathcal L_6(\rho)\ne\varnothing}
|\mathcal L_6(\rho)|=4
\qquad(t\ge0,\ d\ge2).
$$

If two detour pairs occur in a list, the list has exactly two currents. They differ by a circulation of type 2 on one triangle and one layer. Their common reply agrees with each on exactly six of the twelve differing coordinates and agrees with their common values everywhere else. Conversely every such six/six split is compatible with the two currents. If all detour pairs agree, translating by any candidate places every nonzero difference on one common source row. The two-path supports either are all one fixed pair, or are distinct and form a subfamily of a three-edge star or a triangle on the four path positions, with equal coefficients at every shared position. This is a statement about actual full replies.

*Proof.* Internal path conservation has unit signs, so a nonzero path coefficient occupies its entire path. Any two members of $\mathcal L_6(\rho)$ differ on at most twelve physical coordinates. First classify all circulations within this support bound.

If $T=0$, every occupied row has at least two nonzero paths. Two occupied rows cost at least sixteen horizontal coordinates, and three nonzero paths on one row cost at least $4+4+5=13$. Hence precisely one row and two paths remain, with opposite nonzero coefficients. Their upper sum is zero for $UP,LQ$ and is $\delta$ for the other four pairs in the stated convention. Since $D_{v,e}=-1$ and $D_{w,e}=1$, the actual verticals forced by $V=-D(U+P)$ are exactly the displayed ones. This gives all six support sizes and gains. It also proves that every displayed nonzero multiple retains its support, including nonunits and elements of order two.

If $T\ne0$, its source support has no degree-one vertex: the equation there would force its sole nonzero coefficient to vanish. Thus it has at least three rows, each costing at least four horizontal coordinates. The bound twelve forces exactly three rows, one length-four path on each, and no verticals. These source rows form a triangle. Attached trees create no cycles, so it is one of the two core triangles. The only length-four choices are $U,L$. Since $V=0$, the rows using $U$ themselves form a source circulation. A nonempty proper subset of a triangle has a leaf, so all three rows use $U$ or all three use $L$. Triangle conservation fixes their coefficients to a common nonzero $\delta$ times its signed unit direction. This proves the exhaustive short-difference classification without division in $R$.

Suppose $z_0,z_1$ have different totals. If $T(z_2)=T(z_0)$, both $z_1-z_0$ and $z_1-z_2$ have the same nonzero total. That total determines the triangle and its signed coefficient. Its only two short realizations are the all-$U$ and all-$L$ ones. Equal realizations give $z_2=z_0$; distinct realizations differ on twenty-four horizontal coordinates, which is impossible in a radius-six list. Applying this argument with either total shows that every total group is a singleton whenever different totals occur.

Fix $z_0$ in that case. Every other candidate differs from it along one triangle in one layer. Two such differences in different layers have disjoint twelve-coordinate supports and mutual distance twenty-four. On different triangles in the same layer, the four nonshared source rows alone give mutual distance at least sixteen. Thus all candidates lie on one affine triangle line, of physical length twelve. Distinct line parameters give distinct values at every position of that support, because its direction entries are units $\pm1$. Each candidate must match $\rho$ on at least six such positions, and these matching positions are disjoint across distinct parameters. There are at most two candidates. For two, the triangle inequality is saturated: each has six discrepancies, the reply uses only their respective values on the support, and no discrepancy occurs outside it. This proves both necessity and sufficiency of the stated split.

Now suppose all totals agree and fix $z_0$. Every nonzero $z-z_0$ is of type 1. Two such differences on different rows would have mutual distance at least sixteen on horizontals, so they share one source row. Record them by their four path coefficients. Each has exactly two nonzero entries, opposite in sign. Every pair differs in exactly two path coefficients, since three occupied paths would cost at least thirteen horizontal coordinates.

If all nonzero differences have one fixed two-path support, the candidates lie on an affine row-circuit line of physical length $L\in\{9,10,11,12\}$. Each must match on at least $L-6$ support positions, disjoint across distinct parameters. Hence

$$
|\mathcal L_6(\rho)|\le
\left\lfloor\frac{L}{L-6}\right\rfloor\le3.
$$

Otherwise their two-element supports intersect pairwise: disjoint supports would leave four nonzero path coefficients in a mutual difference. At a shared position their coefficients must agree, since the two exclusive positions already differ. There cannot be two distinct nonzero differences with one support and a third with another support, because agreement at the shared position would fix both coefficients of the first two. Thus all these supports are distinct. A pairwise intersecting family of two-subsets of four positions has at most three members: either all share one position, forming a star, or three of them form a triangle. Including $z_0$ gives at most four currents and proves the asserted structure.

For sharpness choose any row $e:v\to w$ and an integral coefficient $\beta=1$. Take four integral currents, zero off that row and its endpoints, with the following working path coefficients and actual verticals. Let the full common reply have value $\beta$ on all four $U$ segments, actual endpoint replies $(\rho_{V_v},\rho_{V_w})=(\beta,0)$, and zero elsewhere.

$$
\begin{array}{c|c|c|c}
\text{current}&(U,P,L,Q)&(V_v,V_w)&
\operatorname{dist}(z\bmod d,\rho)\\ \hline
z_0&(0,0,0,0)&(0,0)&4+1=5\\
z_P&(\beta,-\beta,0,0)&(0,0)&5+1=6\\
z_L&(\beta,0,-\beta,0)&(\beta,-\beta)&4+1=5\\
z_Q&(\beta,0,0,-\beta)&(\beta,-\beta)&5+1=6
\end{array}
$$

These are four distinct residue currents for every $d\ge2$. Restoring each original horizontal segment sign is a coordinatewise bijection and preserves all four distances; the table already uses the actual lower-to-upper verticals. This attains the upper bound with fixed integral inputs and one fixed full word before any seed. Querying all $94+19t$ mask coordinates and enumerating the residue circulations returns the exact mask list, with optimal guaranteed list size four. This supplies a query upper bound, without asserting a minimum query count for list recovery. $\square$

**定理 20.2 (Exact cyclic ambiguity, native labels and pre-seed impossibility).** Let the target be $\lambda H$, where $\lambda$ has finite order $r\ge1$, identifying its values with $H\bmod r$, and put $a=\gcd(r,d)$. For every full reply word, the complete compatible integral-input label set is

$$
\mathcal C_6(\rho)=
\bigcup_{z\in\mathcal L_6(\rho)}
\bigl(H(\widetilde z)+\langle d\rangle\bigr)
\subseteq\mathbb Z/r,
$$

where $\widetilde z$ is any integral lift and $\langle d\rangle$ is generated by $d$ modulo $r$. Each coset has $r/a$ elements; two cosets coincide exactly when their lifted gains agree modulo $a$. Thus the exact label count for a given word is $(r/a)$ times the number of distinct such gain classes modulo $a$, and

$$
\max_{\rho:\,\mathcal L_6(\rho)\ne\varnothing}
|\mathcal C_6(\rho)|=
\min(3,a)\frac r a.
$$

A four-current list has at most two gain classes. Three distinct gain classes can occur only for three currents on an affine nine-coordinate connector line.

The genuine detour pair and the full residue current are unidentifiable after six substitutions, even from the entire physical word. For the cyclic label and its zero test the six-substitution adaptive hard cap is zero when $r=1$ and is infinite when $r>1$. These impossibilities hold under the stated private randomization model, with fixed witnesses before the seed. If $r\nmid d$, the cyclic label and its zero test are already unidentifiable without substitutions.

For the native simplicial construction with $n\ge2$ and $1\le c<n$,

$$
H_1(X;\mathbb Z)=\mathbb Z/n[u],\qquad
i_*[z]=cH(z)[u],
$$

the integral mark has order $r_{\rm int}=n/\gcd(n,c)$. On the same complex at qudit dimension $q\ge2$, put $g=\gcd(n,q)$. Its supported CSS $Z$ label has order $r_{\rm CSS}=g/\gcd(g,c)$. Substituting either order for $r$ gives exactly the displayed ambiguity and impossibility statements. The CSS codespace still has dimension $g$, and whole-mask erasure is correctable exactly when $r_{\rm CSS}=1$; these are scalar coordinate-readout assertions for the unchanged physical mask.

*Proof.* Two integral lifts of a fixed residue current differ coordinatewise by multiples of $d$, so their integral gains differ by a multiple of $d$. Conversely choose an integral unit-gain connector $W$. Adding $djW$, for any $j\in\mathbb Z$, preserves the entire residue word and realizes every gain in $H(\widetilde z)+d\mathbb Z$. Thus each residue current contributes exactly the stated coset, independently of its chosen lift. The subgroup has index $a$ and size $r/a$. This proves the exact union, including all compatible integral lifts.

It remains to bound the number of distinct gain classes. Lists with different totals have at most two currents. For a common total and one row-circuit line, there are at most three currents; only length nine can permit three. The length-nine directions are the unit-gain connectors, up to sign.

For the other common-total configurations, translate by $z_0$ and write the row gain functional as $\epsilon_e$ times the sum of the $U,Q$ entries. In a star, let the common path coordinate have nonzero value $b$. Every exclusive coordinate then has value $-b$. If the common coordinate belongs to $\{U,Q\}$, the possible gain increments are $0,\epsilon_e b$; otherwise they are $0,-\epsilon_e b$. These include the zero increment of $z_0$.

For three supports forming a triangle, denote its path positions by $i,j,k$. Agreement on shared positions and opposite coefficients on each pair force the three vectors to have the form

$$
b(\mathbf e_i-\mathbf e_j),\qquad
b(\mathbf e_i-\mathbf e_k),\qquad
b(\mathbf e_j-\mathbf e_k),\qquad 2b=0,
$$

with $b\ne0$. Their gains, together with zero, lie in $\{0,\epsilon_e b\}$. With only two nonzero supports the star argument applies. Consequently every four-current list has at most two residue gains, and every list has at most three. Reducing modulo $a\mid d$ cannot increase these counts. There are only $a$ cosets in total, yielding the upper bound $\min(3,a)r/a$ and the stated condition for three distinct gain classes.

For sharpness when $a\ge3$, take an integral connector $W$ with $H(W)=1$ and support nine. Partition its physical support into three groups of three. On group $j\in\{0,1,2\}$ let the common reply be $jW\bmod d$, and put zero elsewhere. The three fixed integral inputs $0,W,2W$ each have exactly six physical discrepancies. Their gains $0,1,2$ are distinct modulo $a$, so they contribute three disjoint cosets. When $a=2$, use $0,W$ and a reply equal to $W$ on four of its support coordinates and zero elsewhere. Its distances are four and five, giving both gain classes modulo two. When $a=1$, every single admissible residue current already permits all $r$ labels through its integral lifts. These constructions prove the exact maximum in every case, including $r=1$.

For detour impossibility choose an integral signed unit core-triangle circulation $K$ entirely on its $U$ paths, with zero verticals. It has twelve physical coordinates and a nonzero detour pair modulo every $d\ge2$. Fix the reply to equal $K$ on any six of these coordinates and zero elsewhere. The integral inputs $0,K$ both fit this same full word with exactly six substitutions, and have distinct detour pairs and currents. All off-mask replies are fixed to zero. This is the sharp five-to-six detour transition: five substitutions still permit unique recovery, whereas six fail even after every physical coordinate has been read.

For the cyclic label with $r>1$, the fixed connector inputs $0,W$ and the four/five-discrepancy word above have distinct labels and distinct zero statuses. They remain admissible with a six-substitution budget. If $r\nmid d$, the integral inputs $0,dW$ instead have identical honest words modulo $d$ and distinct labels and zero statuses. A constant target needs no queries. In every nonconstant ambiguous pair, every adaptive policy receives exactly the same full static reply word in the two instances. Its output distributions under private seeds are identical, so they cannot both be almost surely correct. No corruption depends on the private seed.

Finally the native integral inclusion identifies the scalar mark with $H\bmod r_{\rm int}$. Reducing the same integral presentation modulo $q$ leaves $H_1(X;\mathbb Z/q)=\mathbb Z/g[u]$ and mask image $\langle c[u]\rangle$, of order $r_{\rm CSS}$. Every modular mask cycle lifts integrally, and a unit-gain connector realizes this image generator. The off-mask survivor $u$ forces every mask-supported ambient cocycle to have zero homology evaluation and hence to be a coboundary. Thus the supported $X$ logical group is trivial, while the supported $Z$ logical group is exactly the displayed cyclic image. Cycles modulo boundaries index a codespace of size $g$, and the supported Pauli criterion gives whole-mask erasure precisely when that image vanishes. The label substitution therefore uses the actual integral inclusion and actual physical coordinates. $\square$

The physical hypotheses, orientation conventions and native integral/CSS realization are those of §§11, 14–15 and 19, at Theory commit `fa81e89d31487d0b5b11d785bcae79d5362943fd`. The five-error detour recovery and exact fixed count $72$ remain Theorem 19.3; no optimal adaptive five-error detour cap is inferred. For nontrivial cyclic labels with $r\mid d$, the established four-error cap is $10m+5$, while five and six substitutions are unidentifiable; insufficient precision $r\nmid d$ already fails for honest replies. These are the comparisons with Theorems 14.1 and 19.1–19.3. The present proofs incorporate the six-substitution derivation and its independent audit; neither a conditional known-total calculation nor a four-current maximum is being used as a count of compatible cyclic labels.

## 追加锚（本行以下为增补区）

## 21. Seven-substitution lists and variable-budget ambiguity on the native mask

Retain exactly the physical mask and conventions of §§19–20. Its source has rows $ab,ac,cb,ad,db$ and a finite rooted forest meeting the core only at its roots. Let $t$ count attached source edges, $m=5+t$, and $N=94+19t$. Each row has private paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$; each source vertex has one actual lower-to-upper vertical, also when several rows meet there. In working horizontal orientations, with head-positive source incidence $D$,

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad V=-DS,
\qquad H=\sum_e\epsilon_e(U_e+Q_e),\quad \epsilon_e\in\{\pm1\}.
$$

Let $R=\mathbb Z/d$, $d\ge2$. Inputs are integral mask circulations, queried modulo $d$, with each physical coordinate queried at most once. The input and whole substituted word are fixed before any private seed. For a full mask word $\rho$ define

$$
\mathcal L_E(\rho)=\{z\in Z_1(G_t;R):\operatorname{dist}(z,\rho)\le E\}.
$$

Distance counts individual segments and the single vertical at each vertex. Off-mask replies, if queried, have common honest value zero and spend the same error budget; all lower witnesses set them to zero. Grouping candidates by source totals supplies no extra observations. Tree totals vanish, and core totals are $(-x-y,x,x,y,y)$. Every residue candidate lifts integrally: lift $x,y,U,P,L$, impose these exact integer totals and zero tree totals, and set $Q=T-U-P-L$, $V=-D(U+P)$ over $\mathbb Z$.

**定理 21.1 (Sharp seven-substitution full lists).** For every $t\ge0$ and $d\ge2$,

$$
\max_\rho|\mathcal L_7(\rho)|=4,
\qquad
\max_\rho|\{(x(z),y(z)):z\in\mathcal L_7(\rho)\}|=2.
$$

A four-current list can contain two detour pairs, with all four distances exactly seven and one shared vertical used in the reply. Querying all $N$ mask coordinates and enumerating the displayed equations returns the exact list. This is a sharp list-size bound, without a claim of minimum list-recovery query count.

*Proof.* First classify nonzero differences supported on at most fourteen physical coordinates. A nonzero path coefficient occupies its whole path by internal conservation with unit signs. If $T=0$, each occupied row has at least two nonzero paths. Two rows cost at least sixteen horizontals. Three paths on one row cost at least thirteen horizontals; their upper sum $S$ is nonzero, since according to the missing path it equals $U,P,-L$ or $-Q$. Both endpoint verticals are then nonzero, raising the support to at least fifteen. Four paths cost eighteen. Thus precisely two paths on one row occur, with opposite nonzero coefficients $\delta,-\delta$. Their support sizes, including actual verticals, are

$$
UP:9,\quad LQ:9,\quad UL:10,\quad UQ:11,\quad PL:11,\quad PQ:12.
$$

For a first-named upper path with coefficient $\delta$ and a second-named lower path with coefficient $-\delta$, the verticals at the row's tail and head are $(\delta,-\delta)$; the same-layer pairs have none.

If $T\ne0$, its source support has no degree-one vertex, since conservation there would force its sole nonzero coefficient to vanish. Trees contribute no cycles. At least three rows are occupied, and four rows already cost sixteen horizontals. Consequently there are exactly three rows, forming one of the two core triangles, with exactly one occupied path per row: a second path would cost at least $8+4+4=16$. The coefficients are a common nonzero $\delta$ times the triangle's signed unit direction. If $k$ paths have length five and $\chi$ indicates that both layers occur, the exact support is

$$
L=12+k+2\chi\le14. \tag{21.1}
$$

Indeed a single layer has no verticals, whereas a mixed triangle has exactly two switch vertices, each with vertical $\pm\delta$. Thus mixed routes use only $U,L$, and single-layer routes have at most two long paths. This classification never divides by $\delta$ and includes elements of order two.

Any two radius-seven candidates differ on at most fourteen coordinates. Suppose first that all their totals agree. Translate by one candidate $z_0$. All nonzero differences are two-path circuits on one common row, since differences on different rows retain at least sixteen horizontal coordinates. If their path support is one fixed pair, the candidates lie on an affine circuit line of length $L\in\{9,10,11,12\}$. Distinct parameters have different values at every one of its $L$ coordinates, whose direction entries are $\pm1$. Each candidate matches $\rho$ on at least $L-7$ such positions, with disjoint matching sets. Hence their number is at most $\lfloor L/(L-7)\rfloor\le4$.

Otherwise the two-element supports of the nonzero differences intersect pairwise; disjoint supports would leave four occupied paths. At a shared path the coefficients agree, since the exclusive paths already give two differences and a third is forbidden by the classification. Two different coefficients on one support cannot coexist with a different support: agreement at its shared path fixes both coefficients. All supports are therefore distinct. A pairwise intersecting family of two-subsets of four positions has at most three members, forming a star or triangle. Including $z_0$ gives at most four currents.

Now partition by $T$. All total vectors lie on one affine triangle line: nonzero differences from a fixed group cannot use different triangles, because their mutual difference would retain four nonshared rows and at least sixteen horizontals. After unit sign changes on the triangle rows write their varying total as $\alpha$. Between different groups, each row's four path coefficients differ at exactly one position.

If three groups existed, choose representatives with three distinct $\alpha$. On each row, three pairwise distance-one path vectors must vary the same coordinate; changes at different coordinates relative to the first would have mutual distance two. Comparing any further candidate with representatives of two other groups forces it onto that same coordinate. Its total determines its value there, and all coordinates outside the triangle agree. Thus there is one candidate per group, all on one affine routed-triangle line. Its direction has unit nonzero entries and physical length $L\ge12$. Three candidates would require $3(L-7)\le L$, impossible. There are at most two total groups.

Let these groups be $A,B$, with fixed $A_0,B_0$. On triangle row $e$ write $\delta_e$ for their nonzero signed total difference and $j_e$ for the path used by $B_0-A_0$. For suitable path choices $k_e,\ell_e$ every candidate has

$$
A_e=(A_0)_e+\delta_e(\mathbf e_{j_e}-\mathbf e_{k_e}),
\qquad
B_e=(B_0)_e+\delta_e(\mathbf e_{\ell_e}-\mathbf e_{j_e}). \tag{21.2}
$$

These follow by comparing with the opposite group's fixed representative. No candidate differs outside the triangle. Within a nonsingleton group, all variation is on a single row: each difference from its representative uses one row, and variation on different rows would produce a forbidden two-row zero-total difference.

If one group is a singleton, the other varies a path on one row while the other two triangle paths stay fixed. If these fixed paths use different layers, (21.1) permits only $U,L$. If they use one layer, it permits at most its two paths and the short path in the opposite layer; any mixed route with a long path costs at least fifteen. The other group has at most three members, giving four in total.

If both groups vary on the same row, put $j=j_e$. Nontrivial choices $k,\ell\ne j$ give cross-group difference $\delta_e(\mathbf e_k+\mathbf e_\ell-\mathbf e_j)$. For $k\ne\ell$ three paths survive, contrary to the required one-path difference. Thus both groups have the same sole possible nontrivial choice and at most two members each. When $k=\ell$, a one-path difference requires $2\delta_e=0$; this does not enlarge either group.

If they vary on different rows, every pair of choices yields a permitted routed triangle with the third path fixed. Three choices in either group would include a long path and both layers. Its long choice forces every choice of the other group and the fixed third path into that long path's layer. The other group has at least two choices, hence includes that layer's long path. This in turn forces every choice of the first group into the same layer, a contradiction. Both groups have at most two members. The four-current upper bound follows in all cases.

For simultaneous sharpness of both maxima, choose any integer $\beta\not\equiv0\pmod d$ and use the triangle $ab,ac,cb$. All unlisted paths and tree rows are zero. Take

$$
\begin{aligned}
z_0&=0,\\
z_A&:\ U_{ac}=\beta,\ L_{ac}=-\beta,\\
z_B&:\ U_{ab}=-\beta,\ U_{ac}=\beta,\ U_{cb}=\beta,\\
z_C&:\ U_{ab}=-\beta,\ U_{ac}=\beta,\ L_{cb}=\beta.
\end{aligned}
$$

The actual verticals are $(V_a,V_c)=(\beta,-\beta)$ for $z_A$, $(V_c,V_b)=(-\beta,\beta)$ for $z_C$, and zero for $z_0,z_B$. Fix $\rho$ to be $\beta$ on all four $U_{ac}$ segments, $-\beta$ on two $U_{ab}$ segments, $-\beta$ on the single $c$ vertical, and zero elsewhere. Then

$$
\begin{array}{c|c}
z&\operatorname{dist}(z,\rho)\\ \hline
z_0&4(U_{ac})+2(U_{ab})+1(V_c)=7\\
z_A&4(L_{ac})+2(U_{ab})+1(V_a)=7\\
z_B&4(U_{cb})+2(U_{ab})+1(V_c)=7\\
z_C&4(L_{cb})+2(U_{ab})+1(V_b)=7
\end{array}
$$

These are four distinct integral currents, with detour pairs $(0,0)$ and $(\beta,0)$. Each vertical in the table is one physical coordinate. Independent restoration of horizontal signs preserves every distance. The construction remains valid for order-two and nonunit $\beta$. $\square$

**定理 21.2 (Exact cyclic labels and the native CSS/heat interfaces).** For a target $\lambda H$ with $\lambda$ of finite order $r\ge1$, identify its values with $H\bmod r$ and put $a=\gcd(r,d)$. The complete compatible integral-input label set is

$$
\mathcal C_7(\rho)=\bigcup_{z\in\mathcal L_7(\rho)}
\bigl(H(\widetilde z)+\langle d\rangle\bigr)\subseteq\mathbb Z/r,
\qquad
\max_\rho|\mathcal C_7(\rho)|=\min(4,a)\frac r a,
$$

where $\widetilde z$ is any integral lift. Thus the sharp maximum exceeds the six-substitution value exactly when $a\ge4$.

For the unchanged complex of Theorem 15.1 use

$$
H_1(X;\mathbb Z)=\mathbb Z/n[u],\qquad i_*[z]=cH(z)[u],
\qquad r_{\rm int}=\frac n{\gcd(n,c)},\qquad
r_{\rm CSS}=\frac g{\gcd(g,c)},\quad g=\gcd(n,q).
$$

Substituting either order gives the corresponding exact label maximum. The $q$-level CSS codespace still has dimension $g$, and erasure of the whole physical mask is correctable exactly when $r_{\rm CSS}=1$. The classical substitution budget does not change these quantum erasure properties.

In the stationary oriented root-frame heat model of Theorem 18.1 on this same complex or its specified refinement, scalar witnesses can share one fixed connection and fixed frames, so their heat returns agree at every vertex and time. In that theorem's small-time range and operator-norm noise bound $c_0h_{\rm time}^{11}$, two heat returns together with all $N$ scalar coordinates recover the heat class and the exact scalar label list. This is an attainable $N+2$ bound; the sharp scalar list-size lower bound persists. A single nonconstant scalar label, or its zero test, remains unidentifiable; for a constant label only the established two-return heat task remains.

*Proof.* Integral lifts of one residue current differ coordinatewise by multiples of $d$, so their gains differ by a multiple of $d$. An integral connector $W=\epsilon_e(U_e-P_e)$ has support nine, unit gain, and zero verticals. Adding $djW$ realizes every lift gain in $H(\widetilde z)+d\mathbb Z$ without changing the residue word. Thus one current contributes exactly a coset of size $r/a$, and the cosets are indexed by gains modulo $a$. Theorem 21.1 bounds their number by $\min(4,a)$.

When $a\ge4$, use $0,W,2W,3W$. Partition the nine support positions into sizes $3,2,2,2$ and assign the reply on group $j$ to $jW$. The distances are $(6,7,7,7)$, and the four gains are distinct modulo $a$. For $a=3$ use three groups of three and $0,W,2W$; for $a=2$ use a four/five split for $0,W$; for $a=1$ any honest word supplies its sole coset. All other replies are zero. This proves sharpness, including $r\nmid d$.

The displayed native inclusion gives the integral order directly. Reducing its same integer presentation modulo $q$ gives $H_1(X;\mathbb Z/q)=\mathbb Z/g[u]$, with mask image $\langle c[u]\rangle$ of the asserted CSS order. Every modular mask cycle lifts integrally and a unit-gain connector realizes the image generator. A mask-supported ambient cocycle evaluates to zero on the off-mask survivor $u$, hence on all homology, and is a coboundary. The supported $X$ logical group is therefore trivial; the supported $Z$ group is precisely the displayed image. Cycles modulo boundaries index a codespace of dimension $g$. The composite-dimensional Weyl basis and scalar-compression criterion of §15 give full-mask erasure exactly when that image vanishes. No new chain complex or separate row code is introduced.

For $(n,c,q)=(p^k,p^{k-1},p^s)$ the orders are $p$ integrally and $1$ for $s<k$, $p$ for $s\ge k$ in CSS. For replies modulo any $p^h$, $h\ge1$, a nontrivial mark consequently has at most and sharply $\min(4,p)$ compatible labels: two for $p=2$, three for $p=3$, and four for $p\ge5$. A four-current list does not imply four binary labels.

The scalar current and connection are independent inputs in §18. Fixing the latter and its frames for every witness preserves all scalar ambiguities even with arbitrary heat queries. The two-return heat mechanism and full scalar enumeration give the upper mechanism under that section's hypotheses; heat error is a separate operator-norm bound, not part of the substitution budget. For any $r>1$, the fixed currents $0,W$ have distinct labels and zero statuses and share a reply with distances four and five. They remain ambiguous at seven. If $r\nmid d$, $0,dW$ already have identical honest residue words and distinct labels. The witnesses and connections are fixed before the seed. $\square$

**定理 21.3 (Exact connector-line calculation for every budget).** On any affine integral unit-connector line $z_{\rm base}+\alpha W$, $\alpha\in R$, the maximum number of compatible residue currents is

$$
M_d(E)=
\begin{cases}
\min\!\left(d,\left\lfloor\dfrac9{9-E}\right\rfloor\right),&0\le E<9,\\
d,&E\ge9.
\end{cases}
$$

The exact maximum number of compatible integral-lift labels on this restricted line is $\min(a,M_d(E))r/a$. In particular $E=8$ permits $\min(d,9)$ currents and $\min(a,9)r/a$ labels in one full word. These are local maxima and global lower bounds; for $d\ge5$ the global four-current bound cannot extend to eight substitutions.

*Proof.* Distinct line parameters disagree at each of the nine support positions and agree elsewhere. Let $f$ count off-support discrepancies and $n_\alpha$ count support positions matching $\alpha$. Since the direction entries are units $\pm1$, every support reply matches exactly one parameter. Hence

$$
\sum_{\alpha\in R}n_\alpha=9,\qquad
\operatorname{dist}(z_{\rm base}+\alpha W,\rho)=9-n_\alpha+f.
$$

For $E<9$, every admitted parameter needs at least $9-E+f\ge9-E$ positions, giving the stated bound. Conversely choose $M_d(E)$ distinct parameters and partition the nine positions into that many groups, each of size at least $9-E$; assign each group its parameter's word and use honest off-support replies. For $E\ge9$ the base word admits all $d$ parameters. For labels there are at most $a$ gain classes modulo $a$ and at most $M_d(E)$ currents. Choose $\min(a,M_d(E))$ parameters distinct modulo $a$ and the same partition construction; their integral lifts realize the corresponding full cosets. $\square$

**定理 21.4 (Variable-budget product witnesses and private seeds).** Choose $0\le b\le m$ distinct source rows and integers $2\le q_i\le d$. Put $e(q)=9-\lfloor9/q\rfloor$. One fixed full word admits $\prod_iq_i$ distinct integral-input residue currents at budget $\sum_i e(q_i)$. Another fixed word admits $4^b$ currents at budget $6b$, including when the selected rows share endpoints. These are lower bounds for adaptive zero-error list decoders with pointwise almost-sure inclusion and a uniform almost-sure list-size cap.

For $d=p^h$, $b\le m$ and $p^b\mid a$, one can obtain $p^b$ distinct gain classes modulo $a$, and at least $p^b r/a$ compatible labels, at budget $b(9-\lfloor9/p\rfloor)$.

*Proof.* On each chosen row let $W_i$ be its integral unit-gain $UP$ connector. Its nine horizontal coordinates are disjoint from other rows' connector supports, and all verticals vanish, including at shared endpoints. Choose $q_i$ distinct parameters and partition its support into $q_i$ balanced groups. Give each group its parameter's connector value and put zero elsewhere. Each current $\sum_i\alpha_iW_i$ has at most

$$
\sum_i\bigl(9-\lfloor9/q_i\rfloor\bigr)
$$

discrepancies. If $q_i>9$, empty groups are permitted and the row costs nine. Disjoint horizontal supports make all tuples distinct.

For the prime-power label family replace $W_i$ by $p^{i-1}W_i$, $i=1,\ldots,b$, and use digits $\alpha_i\in\{0,\ldots,p-1\}$. Since $p^b\mid a\mid p^h$, all $p$ digit values are distinct on every support position modulo $d$, even for the nonunit coefficients. Balanced partitions give the stated budget. The gains are the integers $\sum_i\alpha_i p^{i-1}=0,\ldots,p^b-1$, distinct modulo $a$. Their disjoint lift cosets give the label count.

For the $4^b$ family, on each row $e:v\to w$ use the four integral currents $0,U-P,U-L,U-Q$ and local center $\rho_e$ equal to one on its four $U$ segments and on the actual tail vertical $V_v$, zero elsewhere. Their actual endpoint verticals are respectively $(0,0),(0,0),(1,-1),(1,-1)$, so the distances are $(5,6,5,6)$. Let $z$ be any sum of one current per selected row and let $\rho=\sum_e\rho_e$, using the same single coordinate whenever vertical endpoints coincide. Then

$$
\operatorname{supp}(z-\rho)\subseteq
\bigcup_e\operatorname{supp}(z_e-\rho_e),\qquad
\operatorname{dist}(z,\rho)\le\sum_e\operatorname{dist}(z_e,\rho_e)\le6b.
$$

Cancellation at shared verticals can reduce the error count. Horizontal supports remain disjoint, and the four horizontal patterns on each row are distinct over every $R$, giving $4^b$ distinct currents. This uses one global budget and the actual summed verticals.

In each construction the finite integral input family and the whole common word are fixed before the private seed. Every adaptive query, including a shared vertical or ambient edge, receives the same reply in every witnessed instance. Fix the same heat connection and frames when that interface is included. The pointwise probability-one events that the decoder includes each true current have a common probability-one intersection over the finite witness family. On it the output list must contain the whole family. For labels select one integral lift per distinct witnessed label and apply the same finite intersection. Thus a smaller uniform list cap is impossible without any seed-dependent adversary. $\square$

The global maxima at budgets $E\ge8$ and minimum query counts for optimal seven-error list recovery remain unresolved here. The exact four-error scalar cap and the five- and six-error conclusions of §§14 and 19–20 are unchanged. All new bounds above follow from the actual mask and its induced equations; no Lean/kernel verification or literature-wide novelty claim is made.

## 追加锚（本行以下为增补区）

## 22. Exact finite reduction at eight substitutions and the first unbounded radius

Use the actual mask and notation of §21 over $R=\mathbb Z/d$, $d\ge2$: five core rows $ab,ac,cb,ad,db$, arbitrary finite rooted trees, private path lengths $(4,5,4,5)$, and one shared physical vertical per source vertex. Thus

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad
V=-DS,\qquad H=\sum_e\epsilon_e(U_e+Q_e).
$$

Tree totals vanish. Write $\mathcal L_E(\rho)$ for the full residue-current list at physical Hamming radius $E$. Inputs and the full word are fixed before any private seed.

**Theorem 22.1 (Exact bounded-mask reduction).** Every nonempty $\mathcal L_8(\rho)$ on an arbitrary attached forest has a bijection with a full radius-eight list on a legal mask having at most $32$ attached source rows. The bijection preserves each candidate's distance, core detour pair $(x,y)$ and scalar gain $H$ in $R$. For every fixed finite target order $r$, it also preserves the complete compatible integral-lift label set in $\mathbb Z/r$.

*Proof.* Choose an anchor $a\in\mathcal L_8(\rho)$ and translate to $\rho^0=\rho-a$ and candidates $z^0=z-a$. Let $B_h$ be the nonzero horizontal coordinates of $\rho^0$, and $B_v$ its nonzero vertical vertices; put $h=|B_h|$, $v=|B_v|$, so $h+v\le8$. Let $B$ contain the four core vertices, $B_v$, and both endpoints of each row containing a coordinate of $B_h$. Keep the core and the forest rows whose two endpoints belong to $B$.

An omitted row has no marked horizontal. If a candidate is nonzero there, its zero tree total requires at least two nonzero paths. Their horizontal discrepancies cost at least eight. Equality forces precisely $U=x,L=-x$, with $x\ne0$, and uses the whole budget. Choose an endpoint $w\notin B$. Every other row incident to $w$ has no marked horizontal; any nonzero coefficient on such a row would add discrepancies beyond eight. All its other contributions to $DS$ therefore vanish. The single actual vertical at $w$ is consequently $\pm x$, whereas $\rho^0_w=0$. This contradiction proves that every candidate is zero on every omitted row. In particular, cancellation at a shared vertical cannot evade the budget argument.

There are $q\le2h+v\le16$ noncore vertices in $B$. Retain all of $B$, including isolated vertices. Each component of the retained forest has at most one core root. Attach each rootless component to one fixed core vertex by a two-edge path through its own fresh separator; copy the old replies on retained coordinates and put zero on all new coordinates. If $s$ is the retained forest-edge count and $c$ the number of rootless components, tree counting gives $s=q-c$, hence

$$
t'=s+2c=q+c\le2q\le32.
$$

Every attachment row is unmarked and touches an unmarked separator. If it changed, its eight horizontal discrepancies would force the other row at that separator to be zero, leaving an additional nonzero actual vertical there. Thus all attachment rows are zero in every new candidate. Restriction and extension by zero are inverse maps between the two shifted lists. The actual vertical equations at $B$ agree, and deleted vertices and fresh separators contribute no discrepancy. Distances, core totals and $H$ are preserved, retaining each kept row's orientation and gain sign.

To restore absolute data, restrict the old anchor's path coefficients to the core and retained forest rows and put zero on attachments, obtaining an anchor $a'_0$ with verticals set by $V=-DS$. This is a circulation with the old core totals, because every forest total is zero. On any core row let $W$ have $U=\epsilon_e$, $P=-\epsilon_e$, $L=Q=0$. Then $T(W)=S(W)=0$ and $H(W)=1$. Set

$$
a'=a'_0+\bigl(H(a)-H(a'_0)\bigr)W.
$$

Adding $a'$ to the new shifted word and candidates preserves every distance and restores the absolute core detours and residue gains. By the integral lifting and unit-connector argument of §21.2, a residue current contributes exactly

$$
H(\widetilde z)+\langle d\rangle\subseteq\mathbb Z/r.
$$

Equality of residue gains modulo $d$ makes these cosets equal, including when $r\nmid d$. Thus the whole integral-label set is preserved. $\square$

**Degree-preserving variant.** If a specified maximum source degree must also be respected, $64$ attached rows suffice. At each core root take the minimal original subtree spanning that root and its $b$ marked noncore vertices. Discard irrelevant branches and suppress unmarked degree-two vertices. Its unmarked branching vertices number at most $b-1$, so the reduced tree has at most $2b-1$ edges when $b>0$. Whenever suppression would create an edge between two vertices of $B$, retain one unmarked separator on that path. This at most doubles the edge count, giving at most $4b$ rows. Summing $b\le16$ gives $64$. Degrees do not increase. Original $B$--$B$ rows are retained, and every other row has an unmarked endpoint and zero received horizontals, so the same budget argument forces it to be zero. The actual vertical equations at $B$, the list bijection and anchor restoration therefore remain valid. Pruned zero rows need not retain their literal incidences. This gives finite reduction within each specified maximum-degree class as well.

**Theorem 22.2 (Finite arithmetic determination and its boundary).** Let $M_8(d)$ be the maximum full current-list size over all allowed attached forests and words. If $\mathfrak M_{32}$ denotes the finite family of allowed masks with at most $32$ attached rows, then

$$
M_8(d)=\max_{G\in\mathfrak M_{32}}\max_{\rho\in R^{N(G)}}
|\mathcal L_8^G(\rho)|,
\qquad
\min(d,9)\le M_8(d)\le K:=\sum_{i=0}^{8}\binom{702}{i}.
$$

It admits an exact finite arithmetic prescription using fixed integer matrices, polynomial/gcd counts, positivity tests and a bounded maximum. At radius nine, current lists are unbounded as the number of attached rows increases, for each fixed $d\ge2$.

*Proof.* Theorem 22.1 gives the equality of maxima; every bounded mask is itself allowed. Such a mask has at most $94+19\cdot32=702$ coordinates. By §20.1 the minimum nonzero current support is nine. Two distinct radius-eight candidates cannot have the same mismatch set relative to $\rho$, since their difference would then have support at most eight. This injects the list into coordinate subsets of size at most eight and proves the $d$-independent bound $K$. The lower bound is the connector-line construction of §21.3.

For completeness, an exact arithmetic prescription need not enumerate residue symbols separately for every $d$. For each bounded mask and $1\le k\le K$, choose $k$ mismatch sets of size at most eight and, for each candidate pair, a coordinate witnessing their inequality. Use variables for the common received word and the $k$ physical currents. Incidence equations, agreement outside the mismatch sets, and disagreement inside them, together with the pair witnesses, form homogeneous integer linear equations and finitely many nonzero linear-form constraints modulo $d$.

For each such finite pattern $\alpha$, inclusion-exclusion over its nonzero constraints counts its realizations. If forcing a subset $J$ of those forms to zero gives a matrix on $n_\alpha$ variables of rational rank $s_{\alpha,J}$ and nonzero Smith factors $a_{\alpha,J,i}$, the count is

$$
C_\alpha(d)=\sum_J(-1)^{|J|}
d^{\,n_\alpha-s_{\alpha,J}}
\prod_{i=1}^{s_{\alpha,J}}\gcd(d,a_{\alpha,J,i}).
$$

All these matrices are fixed independently of $d$. Each $C_\alpha(d)$ is a nonnegative integer counting the indicated solutions. Sum over the finitely many patterns for $k$ to obtain $F_k(d)$. Then

$$
M_8(d)=\max\{1\le k\le K:F_k(d)>0\}.
$$

This establishes exact finite determination without evaluating these counts or the resulting sharp maximum.

At radius nine take the zero full word. On each of the $5+t$ source rows and for every $x\in R\setminus\{0\}$, use $U=x,P=-x,L=Q=0$, with all other rows zero. Here $T=S=V=0$ globally and the physical support has size $4+5=9$. These distinct residue currents all lift integrally by §21. Together with zero they give

$$
|\mathcal L_9(0)|\ge1+(5+t)(d-1).
$$

Thus nine is the first integer radius with no current-list bound uniform in the attached forest: all smaller radii inherit the radius-eight bound. This divergence concerns current lists; a label set for a fixed finite target still has at most $r$ elements. $\square$

The sharp evaluated value of $M_8(d)$ remains unresolved here. The connector-line value $\min(d,9)$ is a lower bound, and $K$ is an upper bound. The bounded-mask construction uses the full received word and establishes no minimum adaptive query count. These are mathematical arguments without a Lean/kernel-verification claim.

## 追加锚（本行以下为增补区）

## 23. Sharp radius-nine lists, uniform eventual maximizers and saturated gain labels

Keep the literal mask of §§19–22. The source has the five core rows
$ab,ac,cb,ad,db$ and a finite forest of $t\ge0$ attached rows, each
tree meeting the core only at its root. Put $m=5+t$. Each source row
has four private paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$, and each
source vertex has its one actual lower-to-upper vertical. Thus the
mask has $N=94+19t$ physical coordinates. Over $R=\mathbb Z/d$,
$d\ge2$, the equations in working orientations are

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad
V=-DS,\qquad H=\sum_e\epsilon_e(U_e+Q_e),
\quad\epsilon_e\in\{\pm1\}.
$$

For one full physical received word $\rho$, write

$$
\mathcal L_9(\rho)=
\{z\in Z_1(G_t;R):\operatorname{dist}(z,\rho)\le9\},\qquad
L_9(G_t,d)=\max_\rho|\mathcal L_9(\rho)|.
$$

The count is of distinct residue currents. Every such current has
the integral lift described in §§19–21: lift the two core detour
coefficients and $U,P,L$, impose the exact integer source totals,
then set $Q=T-U-P-L$ and $V=-D(U+P)$. Compatible integral lifts are
all retained when forming target labels. The integral input and
entire received word are fixed before any private seed. No source
totals, path coefficients or normalized verticals are added as
observations.

Set the absolute integers

$$
\begin{aligned}
C_0&=\sum_{k=0}^{8}\binom{436}{k},&
C_9&=\binom{436}{9},& B&=C_0+C_9.
\end{aligned}
$$

**Theorem 23.1 (Honest lists and a uniform eventual global maximum).**
For every allowed forest, every $d\ge2$ and every honest received
codeword $c$,

$$
|\mathcal L_9(c)|=1+2m(d-1).
\tag{23.1}
$$

For every received word $\rho$ which is not a codeword,

$$
|\mathcal L_9(\rho)|\le t+C_0+C_9(d-1).
\tag{23.2}
$$

Consequently, simultaneously for all moduli $d\ge2$ and all allowed
forests with $t>B$,

$$
L_9(G_t,d)=1+2(5+t)(d-1),
\tag{23.3}
$$

and the maximizing received words are exactly the codewords.
The same threshold works within every specified maximum-source-degree
class for which such masks exist. No evaluation of the small-$t$
global maximum is asserted.

*Proof.* First classify every nonzero current of physical weight at
most nine. Leaf elimination gives $T=0$ on the forest. If $T$ were
nonzero on the core, its source support could have no degree-one
vertex: conservation there would read $\pm T_e=0$. Since the source
is simple, at least three rows would have nonzero totals. Each such
row has a nonzero path of length at least four, giving at least
twelve horizontal coordinates. Hence $T=0$ everywhere.

Each active row now has at least two nonzero paths, costing at least
eight horizontal coordinates. There is only one active row, and
three paths on that row already cost at least thirteen. For two paths,
their residues are $x,-x$, with $x\ne0$. Including the forced actual
endpoint verticals, the six pair costs are

$$
UP:9,\quad LQ:9,\quad UL:10,\quad
UQ:11,\quad PL:11,\quad PQ:12.
\tag{23.4}
$$

Indeed the same-layer pairs $UP,LQ$ have $S=0$. Every cross-layer
pair has nonzero $S$ and, with no other active row, two nonzero
endpoint verticals. This proves that the complete weight-at-most-nine
list is zero and the two connector families on every row:

$$
\begin{array}{c|c|c|c}
\text{family}&(U,P,L,Q)&(T,S,V)&H\\ \hline
\text{upper}&(x,-x,0,0)&(0,0,0)&\epsilon_e x\\
\text{lower}&(0,0,x,-x)&(0,0,0)&-\epsilon_e x
\end{array}
\qquad x\in R\setminus\{0\}.
\tag{23.5}
$$

All $2m(d-1)$ currents are distinct, including at characteristic two.
Translation by $c$ proves (23.1), and also proves that the physical
minimum distance of this residue-current code is exactly nine for
every $d\ge2$.

For (23.2) an empty list needs no argument. Otherwise choose one
anchor $a\in\mathcal L_9(\rho)$ and translate by it. Put
$\rho^0=\rho-a$ and $z^0=z-a$. The word $\rho^0$ has at most nine
nonzero physical coordinates and is still not a codeword. Let $B_h$
be its nonzero horizontal coordinates and $B_v$ its nonzero vertical
vertices, with $h=|B_h|$, $v=|B_v|$, so $h+v\le9$. Let $B$ contain
the four core vertices, $B_v$, and both endpoints of each row meeting
$B_h$. There are at most

$$
q=|B\setminus V_{\rm core}|\le2h+v\le18
$$

marked noncore vertices. Retain the five core rows and precisely the
forest rows with both endpoints in $B$. All marked horizontals are
retained. The retained forest has at most $q$ rows: each of its
components has at most one core root, and tree counting gives this
bound also when marked vertices are isolated. There are at most
$23$ retained rows and at most $22$ vertices in $B$. This is only a
partition of the original mask. No row is contracted, duplicated or
newly attached.

An omitted forest row has zero received horizontals and at least
one endpoint outside $B$. If a candidate is active there, its zero
forest total forces at least two nonzero paths, hence at least eight
horizontal mismatches. Two active omitted rows would cost at least
sixteen. Thus each candidate has at most one active omitted row $e$.
There are two cases which must both be considered.

*Nine horizontal mismatches.* If the cost on $e$ is at least nine,
it is exactly nine, and every coordinate outside these horizontals
matches $\rho^0$. The row has a length-four and a length-five path.
Choose an endpoint $w\notin B$. Every other row incident to $w$ has
zero received horizontals, and its candidate horizontals must match
them. Those rows therefore contribute zero to $DS$ at $w$. Also
$V_w=\rho^0_w=0$. The actual vertical equation gives
$0=-D_{we}S_e$, hence $S_e=0$. Among the four possible short/long
pairs this permits exactly $UP$ or $LQ$. Its row current is itself
a zero-vertical connector codeword. Subtracting that connector from
$z^0$ gives exactly $\rho^0$, which would then be a codeword. Thus
this case is excluded at the noncodeword centers under consideration.
It is a real possibility at honest centers, even when both endpoints
of $e$ lie outside $B$; it cannot be omitted from the case analysis.

*Eight horizontal mismatches.* Equality at eight forces
$U_e=x,L_e=-x,P_e=Q_e=0$, with $x\ne0$ and $S_e=x$.
At most one mismatch remains. At an endpoint $w\notin B$, every
other incident row has zero received horizontals. Any nonzero path
on any such row would cost at least four additional mismatches, so
all its contributions at $w$ vanish. Hence

$$
V_w=-D_{we}x\ne0=\rho^0_w.
$$

This is one actual vertical mismatch. The two endpoints cannot both
be outside $B$, since that would require two such mismatches. Thus
$e$ has a unique outside endpoint and an inside endpoint $u\in B$.
The one remaining mismatch has been spent; every other coordinate,
including the actual vertical at $u$, matches $\rho^0$.

For a fixed omitted row $e$, all other path coefficients are therefore
determined by the received horizontals, or no candidate exists. Put
$O_u=\sum_{f\ne e}D_{uf}S_f$ and $\sigma=D_{ue}\in\{\pm1\}$.
The single physical equation at $u$ is

$$
\rho^0_u=-O_u-\sigma x,
\qquad x=-\sigma(\rho^0_u+O_u).
\tag{23.6}
$$

It admits at most one residue $x$ over every $\mathbb Z/d$, since
$\sigma$ is a unit. This uses the summed contributions of all other
rows to the same physical vertical. It supplies no separate endpoint
measurement for any incident row. There is at most one escaping
candidate per omitted forest row, hence at most $t$ in total.

Every remaining candidate is zero on all omitted rows. All its
possibly nonzero coordinates, and all nonzero coordinates of the
received mask word, are among the retained row horizontals and the
verticals in $B$. Their number is at most

$$
N_0=18\cdot23+22=436.
\tag{23.7}
$$

Partition these localized candidates by their exact mismatch set
$F$ within those coordinates. If $|F|=k<9$, two candidates with the
same $F$ would differ on at most eight physical coordinates,
contradicting minimum distance nine. Thus there is at most one.
If $|F|=9$, any two distinct candidates with that mismatch set must
differ at every position of $F$. At any chosen position of $F$, their
symbols are therefore distinct and all differ from the received
symbol. Evaluation there injects the candidates into $d-1$ symbols.
Consequently the localized count is at most

$$
\sum_{k=0}^{8}\binom{436}{k}
+\binom{436}{9}(d-1)=C_0+C_9(d-1).
\tag{23.8}
$$

Adding the escaping count proves (23.2). A coarser consequence is
$|\mathcal L_9(\rho)|\le t+B d^9$, with an absolute coefficient,
but (23.8) gives the needed uniform comparison.

Write $a_d=d-1\ge1$. Subtracting the right-hand side of (23.2) from
the honest count gives the exact expression

$$
\begin{aligned}
&1+2(5+t)a_d-\bigl(t+C_0+C_9a_d\bigr)\\
&\hspace{1em}=t+11-B+(a_d-1)(2t+10-C_9)>0
\qquad(t>B).
\end{aligned}
\tag{23.9}
$$

Both terms have the required sign independently of the modulus.
For an explicit coarse threshold,

$$
\begin{aligned}
C_0&=30\,936\,771\,343\,890\,826,\\
C_9&=1\,443\,845\,996\,430\,431\,880,\\
B&=1\,474\,782\,767\,774\,322\,706.
\end{aligned}
$$

Thus $t\ge1\,474\,782\,767\,774\,322\,707$ suffices uniformly.
This threshold is not claimed optimal. The proof uses no degree
bound and keeps every original incidence, so the same comparison
holds under any allowed maximum-source-degree restriction. $\square$

**Theorem 23.2 (Exact gain fibers and complete integral-label saturation).**
At every honest center $c$, all $d$ residue gains occur, with exact
multiplicities

$$
\bigl|\{z\in\mathcal L_9(c):H(z)=h\}\bigr|=
\begin{cases}
1,&h=H(c),\\
2m,&h\ne H(c).
\end{cases}
\tag{23.10}
$$

For a finite cyclic target $\lambda H$ of order $r\ge1$, identify
its values with $H\bmod r$ and put $a_r=\gcd(r,d)$. For every full
word its complete compatible integral-input label set is

$$
\mathcal C_9(\rho)=
\bigcup_{z\in\mathcal L_9(\rho)}
\bigl(H(\widetilde z)+\langle d\rangle\bigr)
\subseteq\mathbb Z/r,
\tag{23.11}
$$

where $\widetilde z$ is any integral lift and each coset has $r/a_r$
elements. Already for every $t\ge0$ and every honest center,

$$
\mathcal C_9(c)=\mathbb Z/r,
\qquad \max_\rho|\mathcal C_9(\rho)|=r.
\tag{23.12}
$$

*Proof.* Each family in (23.5) maps its nonzero parameter bijectively
onto the nonzero gain increments, by a coefficient $\epsilon_e$ or
$-\epsilon_e$. The zero increment comes only from $c$. This proves
(23.10) without requiring nonzero residues to be units.

Two integral lifts of a residue current differ coordinatewise by
multiples of $d$, so their gains differ by a multiple of $d$.
Conversely the integral connector
$W_e=\epsilon_e(U_e-P_e)$ has $H(W_e)=1$ and zero verticals.
Adding $djW_e$ realizes every lift gain in
$H(\widetilde z)+d\mathbb Z$ without changing the full residue word.
This proves (23.11). At an honest center (23.10) supplies all gains
modulo $d$, hence all $a_r$ cosets modulo $r$, proving (23.12).
Equivalently, from any fixed integral lift of $c$, adding $jW_e$
for arbitrary integers $j$ stays within radius nine and realizes
every integer gain increment. $\square$

For the unchanged native complex of §§15 and 21, retain

$$
H_1(X;\mathbb Z)=\mathbb Z/n[u],\qquad
i_*[z]=cH(z)[u],\qquad
r_{\rm int}=\frac n{\gcd(n,c)},\qquad
r_{\rm CSS}=\frac g{\gcd(g,c)},\quad g=\gcd(n,q).
$$

Substitute either order for $r$ in (23.11)–(23.12). The sharp maximum
size of the compatible integral mark set is $r_{\rm int}$, and that
of the same-complex CSS supported-$Z$ label set is $r_{\rm CSS}$,
both already attained at every honest center. The CSS codespace
still has dimension $g$ and
whole-mask erasure is correctable exactly when $r_{\rm CSS}=1$,
as established in §15. The classical substitution radius changes
neither the complex nor its quantum erasure criterion.

For full ambient words, off-mask coordinates of every input are zero.
Their fixed discrepancies consume budget. Omitting that common
charge gives the same upper bounds above; localized candidates are
still distinguished by their mismatch sets inside (23.7). All sharp
witnesses have zero off-mask replies. For private zero-error list
decoders, the finite family in (23.5) shares one fixed full word.
Intersecting its pointwise probability-one inclusion events forces
the entire family into the output list almost surely. For cyclic
labels choose one fixed integral lift per label in (23.12) and use
the same finite-intersection argument. Thus these are genuine
static-input list lower bounds. Reading all $N$ mask coordinates
and enumerating the current equations returns the exact lists;
no minimum adaptive list-query count is asserted.

**Sources and scope.** The physical mask, signs, integral lifts and
native integral/CSS inclusion are those of §§11, 14–15 and 19–22,
at Theory commit `795f143dcc623e0721939e549b125e29e6f0efd4`, with
the earlier mathematical attributions in *Provenance and replay*
retained. The starting sharp-radius-nine derivation and marked-row
strategy are the supplied `smith-radius9-sharp.txt` (December 6,
2026); this appendix incorporates its independent audit, including
both same-layer connectors, the zero-$S$ omitted-row case, the
single-vertical residue equation and the modulus-independent
comparison. It strengthens §22.2's one-connector growth lower bound.
The shared main-library comparison was fixed at
`bed19e64f554fd32d45b8407987b9e17534ffb4e`. These are complete
mathematical arguments with finite exact checks; no Lean/kernel
verification or literature-wide novelty claim is made.

## 追加锚（本行以下为增补区）

## 24. Sharp growth exponent at every fixed substitution budget

Retain the literal physical mask of §§19–23: the five source rows
$ab,ac,cb,ad,db$, with finite rooted trees attached only at their roots,
$t\ge0$ attached source rows, and $m=5+t$. Each row has four private
paths $(U,P,L,Q)$ of lengths $(4,5,4,5)$. There is exactly one actual
lower-to-upper vertical at each source vertex, including every shared
root and branch vertex. Thus there are $N=94+19t$ physical coordinates.
In working orientations, with head-positive source incidence $D$,

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad
V=-DS,\qquad H=\sum_e\epsilon_e(U_e+Q_e),
\quad\epsilon_e\in\{\pm1\}.
$$

For $R=\mathbb Z/d$, $d\ge2$, and an integer $E\ge0$, put

$$
\mathcal L_E^G(\rho)=
\{z\in Z_1(G;R):\operatorname{dist}(z,\rho)\le E\},
\qquad L_E(G,d)=\max_{\rho\in R^N}|\mathcal L_E^G(\rho)|.
$$

Distance counts individual horizontal segments and the single physical
vertical at each vertex. The integral input and entire received word
are fixed before any private seed. Tree totals are zero, and the core
totals are $(-x-y,x,x,y,y)$. As in §§11, 14 and 21, every residue
candidate has an integral lift: lift $x,y$ and the first three path
coefficients on each row, impose the exact integer totals, and set
$Q=T-U-P-L$ and $V=-D(U+P)$ over $\mathbb Z$. This uses only addition
and unit signs and applies to every $d$, including composite moduli.
Independent restoration of the physical segment orientations preserves
all distances.

**Theorem 24.1 (Uniform fixed-budget growth).** For every fixed pair of
integers $E\ge0$ and $d\ge2$, uniformly over all these attached forests,

$$
L_E(G_t,d)=\Theta_{E,d}\bigl((1+t)^{\lfloor E/9\rfloor}\bigr).
$$

There is no restriction on source degrees or tree depths. More
explicitly, define

$$
k=\lfloor E/9\rfloor,\qquad
K=E+\lfloor E/8\rfloor,\qquad
A=4+2E,\qquad q_E=A+k.
$$

For every allowed mask and every $t\ge0$,

$$
\sum_{b=0}^{\min(k,m)}\binom mb[2(d-1)]^b
\ \le\ L_E(G_t,d)\ \le\
d^{17+3K}(q_E+1)^{q_E}\sum_{j=0}^{k}[2(1+t)]^j.                 \tag{24.1}
$$

In particular, when $m\ge k$, the lower bound includes
$\binom mk[2(d-1)]^k$.

*Proof.* We first bound a nonempty list at an arbitrary center. Choose
an anchor $a\in\mathcal L_E^G(\rho)$ and translate to
$\rho^0=\rho-a$ and $z^0=z-a$. The translated word has at most $E$
nonzero physical coordinates, and all candidate distances are
unchanged. Henceforth work with these translated currents and word.

Let $h$ and $v$ be the numbers of nonzero received horizontal and
vertical coordinates. Let $B$ contain the four core vertices, every
vertex with a nonzero received vertical, and both endpoints of every
source row with a nonzero received horizontal segment. Then

$$
h+v\le E,\qquad |B|\le4+2h+v\le A.
$$

If a source row has an endpoint outside $B$, all its received private
horizontal coordinates are zero. An outside vertex also has received
vertical zero. No individual path is collapsed into one observation.

Call a forest row active if one of its four candidate path coefficients
is nonzero. Summing $DT=0$ over the tree cut of a forest row proves
$T_e=0$, over $R$ as well as over $\mathbb Z$. Consequently every active
forest row has at least two nonzero paths. An active row with unmarked
private horizontals costs at least eight discrepancies. There are at
most $\lfloor E/8\rfloor$ such rows, and at most $h\le E$ rows with
marked private horizontals. Thus every active forest support $F$
satisfies

$$
|F|\le K.                                                   \tag{24.2}
$$

For a fixed $F$, zero on every other forest row, there are exactly
$d^{17+3|F|}$ residue currents before imposing activity and distance
conditions: choose the two core total parameters and $U,P,L$ on the
five core rows and on the $|F|$ forest rows. The remaining path values
and all verticals are forced by the displayed equations. Therefore
$d^{17+3K}$ is an upper bound for the candidate count on any one
support. In particular this count requires no division by a nonunit.

It remains to count where $F$ can be placed in the original forest.
Consider its connected components with at least two edges. Call a
leaf free if its vertex lies outside $B$. Its incident active row has
zero received private horizontals. If the row costs at least nine
horizontal discrepancies, charge nine of them to this leaf. If its
horizontal cost is eight, its only nonzero paths are

$$
U_e=x,\qquad L_e=-x,\qquad P_e=Q_e=0,
\qquad x\ne0.
$$

Then $S_e=x$. At the free leaf there is no other active forest row and
no core row. All other incident row coefficients vanish. Its one
actual vertical is consequently $-D[w,e]x\ne0$, while its received
vertical is zero. Charge this vertical and the eight private
horizontal discrepancies, again nine in total. Nonzero $x$ suffices;
it need not be a unit and may have order two.

Two different leaves of a component with at least two edges have
different incident edges. Their charged horizontals are therefore
disjoint, and their charged verticals are at different vertices.
Different active components also have disjoint vertices and private
horizontals. If a component consists of a single edge with an endpoint
outside $B$, apply the same argument at one such endpoint and charge
nine discrepancies **once for that component**, even if both endpoints
are outside $B$. A single-edge component with both endpoints in $B$
gets no charge. Thus, with

$$
j(F)=\#\{\text{free leaves of components with at least two edges}\}
 +\#\{\text{single-edge components with an endpoint outside }B\},
$$

all charges use disjoint physical coordinates, and

$$
9j(F)\le\operatorname{dist}(z^0,\rho^0)\le E,
\qquad j(F)\le k.                                         \tag{24.3}
$$

Shared-vertex cancellation elsewhere does not affect these charges:
the only charged verticals occur at vertices with exactly one
incident active row. No vertical is duplicated or counted per row.

We now give an encoding with no degree bound. For every free leaf in
a component with at least two edges record its literal host-forest
vertex. For every isolated active edge with an endpoint outside $B$
record its literal host-forest edge. There are exactly $j(F)$ tagged
records. The host forest has $t$ edges and $t$ noncore vertices, so an
ordered record has at most $2(1+t)$ possible values. Fix an arbitrary
ordering of the host vertices and edges to order the records
canonically; allowing all ordered sequences only overcounts.

For every component not already given by a literal isolated-edge
record, label all its vertices in $B$ and all its recorded free leaves
by the same component label in $\{1,\ldots,q_E\}$. Give unused vertices
of $B$ label zero. Such a component contains at least two terminals:
all its leaves belong to $B$ or are recorded free leaves. This includes
an isolated $B$--$B$ edge, whose two endpoints are terminals. There
are at most $|B|+j(F)\le q_E$ labeled objects and at most $q_E$ components,
so at most $(q_E+1)^{q_E}$ choices of group labels suffice. Edge records
need no group label; giving their positions dummy labels merely
increases this bound.

A finite tree is precisely the union of the unique simple paths
between its leaves. The same is true if additional vertices of that
tree are included as terminals. Hence each component in the preceding
grouping is uniquely the minimal subtree of the **original host
forest** spanning its declared terminals. The data are invalid if
terminals lie in different host trees, components overlap, or any
other specified condition fails. Invalid data are simply discarded.
The literal edge records determine all remaining isolated components.
In particular isolated edges between marked vertices are encoded by
their endpoint group, and isolated edges with an unmarked endpoint
are located by an actual edge index, not by an unspecified neighbor
of a high-degree vertex. Every valid active support has such an
encoding, and each encoding determines at most one support. Thus

$$
\#\{F\}\le(q_E+1)^{q_E}\sum_{j=0}^{k}[2(1+t)]^j.                \tag{24.4}
$$

This is only a counting argument on the existing forest: it neither
contracts paths nor changes any physical incidence. Combining
(24.2)--(24.4) with the residue-assignment bound proves the upper
inequality of (24.1). Empty lists satisfy the same bound.

For the lower inequality use the single honest zero word. Choose any
$b\le\min(k,m)$ distinct source rows. On each chosen row independently
choose $x\in R\setminus\{0\}$ and one of

$$
(U,P,L,Q)=(x,-x,0,0)
\quad\text{or}\quad
(U,P,L,Q)=(0,0,x,-x).
$$

Every such row has $T=S=0$. Therefore every actual vertical is zero,
including at adjacent chosen rows and shared roots. Its nine nonzero
horizontal segments are private to its row. The resulting current
has physical weight exactly $9b\le E$, and the row choices, two
connector types and nonzero coefficients give distinct currents over
every $R$. The construction itself lifts integrally by taking integer
representatives $x$ and their exact negatives. It contributes
$\binom mb[2(d-1)]^b$ currents; different $b$ have different active-row
counts, so their contributions add.

For fixed $E,d$ and $k>0$, the $b=k$ term has positive leading
coefficient $[2(d-1)]^k/k!$ as a polynomial in $t$. The upper bound
has degree at most $k$ in $1+t$. The finitely many initial values with
$m<k$ are covered by the zero current and a smaller positive lower
constant. For $k=0$, both bounds are positive constants independent
of $t$. This proves the asserted geometry-uniform asymptotic law.
$\square$

**Corollary 24.2 (Critical radii, integral labels and private seeds).**
The polynomial degree of worst full-current list growth increases
exactly at $E=9,18,27,\ldots$. In particular $0\le E<9$ has a uniform
finite bound, consistent with the exact radius-eight reduction of §22.
At radius nine the sharper eventual value in §23 applies. The theorem
asserts the exponent for all fixed budgets, not an exact maximum or
sharp leading coefficient at larger budgets.

For an integral target $\lambda H$ with $\lambda$ of finite order
$r\ge1$, put $a=\gcd(r,d)$. Its complete compatible label set at any
budget is still

$$
\mathcal C_E(\rho)=
\bigcup_{z\in\mathcal L_E^G(\rho)}
\bigl(H(\widetilde z)+\langle d\rangle\bigr)
\subseteq\mathbb Z/r,
\qquad
|\mathcal C_E(\rho)|=
\frac r a\,\bigl|\{H(z)\bmod a:z\in\mathcal L_E^G(\rho)\}\bigr|.
$$

Indeed two integral lifts differ coordinatewise by multiples of $d$.
Conversely, adding $d\ell W$ for an integral unit-gain connector $W$
realizes every gain in the same coset without changing any residue
coordinate. Since $a\mid d$, $H(z)\bmod a$ is well defined. Thus
current multiplicity is not label multiplicity. Already at $E=9$ the
zero word admits all $xW$, $x\in R$, whose gains cover every residue
modulo $a$. For every $E\ge9$,

$$
\max_\rho|\mathcal C_E(\rho)|=r.
$$

These formulas use the original integral lifts and, when a native
Smith or CSS label is chosen, the original inclusion of §15. They
introduce no new complex or quantum-erasure assertion.

Reading all $N$ mask coordinates and enumerating the displayed finite
circulation equations yields the exact residue list and then these
label cosets. If ambient coordinates are included in the word, their
honest values are zero and their discrepancies only reduce the budget
available on the mask; the lower witnesses set them to zero. This
provides an attainable full-word list mechanism, without claiming a
minimum adaptive query count.

For the corresponding adaptive lower bound, choose one integral lift
for every residue current in the finite zero-word witness family.
All inputs and the same whole word are fixed before the private seed,
and every queried coordinate has the same reply for every witnessed
instance. Intersect the probability-one true-input inclusion events
for this finite family with the probability-one uniform list-cap
event. On that intersection the output must contain the entire
family. For label lower bounds choose one integral lift per distinct
label and use the same finite intersection. Thus private zero-error
randomization cannot evade the witnessed list sizes. If the heat
interface of §18 is also present, keep its connection and frames fixed
across the family, as in §21.

*Sources and verification boundary.* This section develops the saved
fixed-budget growth argument `smith-fixed-budget-growth.txt` and the
physical equations and integral lifting in §§11, 14 and 21–22 of this
volume, read at shared Theory commit
`795f143dcc623e0721939e549b125e29e6f0efd4`. The companion main-repository
snapshot is `bed19e64f554fd32d45b8407987b9e17534ffb4e`; this manuscript
path is absent from that snapshot, so it is not a second source copy
or a kernel certificate for this result. The proof above uses the
literal mask, arbitrary-degree forest paths and disjoint physical
charges. No Lean/kernel verification, evaluated radius-eight maximum,
or literature-wide novelty claim is made.

## 25. Single-vertical defects and the same-mask logical target

This section follows the separate radius-nine and fixed-budget appends
§§23–24. It adds the exact single-vertical-defect list, the resulting
bound for nonhonest centers at bounded source degree, and its exact
integral/CSS target image. The honest-center theorem, eventual global
maximum, fixed-budget growth exponent and honest-center label saturation
remain the results of those preceding sections.

Retain their literal mask: the five source rows $ab,ac,cb,ad,db$ and
finite rooted trees meeting the core only at their roots. Let $t$ count
attached source rows and $m=5+t$. The four private paths on each row
are $(U,P,L,Q)$ with lengths $(4,5,4,5)$; every source vertex has one
actual lower-to-upper vertical. Over $R=\mathbb Z/d$, $d\ge2$, use
head-positive incidence $D$ and the physical equations of §§11 and 14:

$$
T=U+P+L+Q,\qquad DT=0,\qquad S=U+P,\qquad
V=-DS,\qquad H=\sum_e\epsilon_e(U_e+Q_e),
\quad\epsilon_e\in\{1,-1\}.
$$

Write $C_G(d)=Z_1(G_t;R)$ and
$\mathcal L_9(\rho)=\{z\in C_G(d):\operatorname{dist}(z,\rho)\le9\}$.
The center is the entire $N=94+19t$ coordinate word, and distances count
individual segments and the single actual vertical at each vertex.
Every residue current has the integral lift in §§11 and 14. No totals,
path values or separate endpoint readouts are additional observations.
All inputs and words are fixed before any private seed.

**Proposition 25.1 (Exact single-vertical-defect list).** Let $w\in C_G(d)$,
let $v$ be a source vertex, and let $0\ne\alpha\in R$. Let $\delta_v$
be the word supported with value one on its actual vertical. Then
$\rho=w+\alpha\delta_v$ is not a codeword, and

$$
\begin{aligned}
\mathcal L_9(\rho)
 &=\{w\}\ \cup\ \{w+A_{e,v}(\alpha):e\ni v\},\\
(U_e,P_e,L_e,Q_e)(A_{e,v}(\alpha))
 &=(x_e,0,-x_e,0),\qquad x_e=-D[v,e]\alpha,\\
|\mathcal L_9(\rho)|&=1+\deg_J(v).
\end{aligned}
\tag{25.1}
$$

All other row paths in $A_{e,v}(\alpha)$ vanish; its verticals are
forced by $V=-DS$. The candidate $w$ has distance one, and every
other displayed candidate has distance exactly nine. The representation
$w+\alpha\delta_v$ with $\alpha\ne0$ is unique.

*Proof.* Translate by $w$. Any candidate has physical weight at most
ten. If its source total vector were nonzero, the nonzero-total support
could have no degree-one vertex. The source is simple, so at least
three rows would be occupied, costing at least twelve horizontal
coordinates. Thus all row totals vanish. Two active rows cost at least
sixteen horizontal coordinates, and three nonzero paths on one row cost
at least thirteen. A nonzero candidate of weight at most ten must
therefore use two opposite nonzero coefficients on a single row.

The physical pair costs from §23 are $9,9,10,11,11,12$ for
$UP,LQ,UL,UQ,PL,PQ$, respectively, including their actual endpoint
verticals. Only $UP,LQ,UL$ need consideration. The first two have no
verticals and are at distance ten from $\alpha\delta_v$. The $UL$
rectangle has eight nonzero horizontals and two nonzero endpoint
verticals. Its distance is at most nine exactly when $v$ is an endpoint
and its value there equals $\alpha$. The equation
$-D[v,e]x_e=\alpha$ gives precisely (25.1); the other endpoint then has
value $-\alpha$ and is the ninth discrepancy. Different rows give
different private horizontal supports. A lone nonzero vertical is not
a circulation, so the center is nonhonest. Finally two representations
would give a nonzero circulation supported on at most two verticals,
which is impossible, proving uniqueness. Only multiplication by unit
signs was used; nonunits and increments of order two are included.
$\square$

**Theorem 25.2 (All other nonhonest centers are uniformly localized).**
Put

$$
K_9(d)=d^{17}+18d^{20}+153d^{23}.
$$

For every allowed forest and every center $\rho$ which is neither a
codeword nor of the form in Proposition 25.1,

$$
|\mathcal L_9(\rho)|\le K_9(d).
\tag{25.2}
$$

Consequently, on every source with maximum degree at most $\Delta$,
**every nonhonest center** satisfies

$$
|\mathcal L_9(\rho)|\le\max\{1+\Delta,K_9(d)\}.
\tag{25.3}
$$

For fixed $d$ and $\Delta$ this is independent of the number, depth and
shape of the attached trees.

*Proof.* An empty list needs no argument. Otherwise choose an anchor
$a\in\mathcal L_9(\rho)$ and translate to $\rho^0=\rho-a$ and
$z^0=z-a$. Then $\operatorname{wt}(\rho^0)\le9$ and every translated
candidate has weight at most eighteen. Let $B$ contain the four core
vertices, all vertices with nonzero received vertical, and both
endpoints of every row containing a nonzero received horizontal
coordinate. There are at most eighteen noncore vertices in $B$.
Retain the five core rows and the forest rows with both endpoints in
$B$. There are at most eighteen retained forest rows: orient each
host tree away from its core root and assign every retained forest
edge to its distinct noncore child in $B$.

Suppose a candidate is active on an omitted forest row $e$. Its
received horizontals are zero. Its total is zero by the tree-cut
equation, so it has at least two nonzero paths, costing at least eight
discrepancies. Three paths cost at least thirteen. At an endpoint
$s\notin B$, no other incident row has marked received horizontals;
any other active incident row would add at least eight discrepancies,
since $s$ is noncore and every such row is a forest row. Thus all its
other incident contributions vanish. If $S_e\ne0$, the one actual
vertical at $s$ is a nonzero discrepancy.

For $UP$ or $LQ$, the nine horizontal discrepancies exhaust the budget
and $S_e=0$. Subtracting that same-layer connector from $z^0$ gives
exactly $\rho^0$ on every coordinate. Hence $\rho$ is a codeword,
one of the excluded cases. For $UQ$ or $PL$, nine horizontals and the
outside endpoint vertical already cost ten; $PQ$ costs ten horizontals.
These cases are impossible.

The remaining case is $U_e=x,L_e=-x$, $P_e=Q_e=0$, with $x\ne0$.
It has eight horizontal discrepancies. There can be only one endpoint
$s\notin B$, whose vertical is the ninth discrepancy; write $v\in B$
for the other endpoint. Every coordinate outside these nine agrees
with $\rho^0$. Subtract the complete $UL$ rectangle, including both
of its actual verticals, from $z^0$ to get a codeword $b$. At $s$ this
removes the whole vertical value, leaving received zero. At $v$ it
changes the previously matching vertical by $D[v,e]x$. Consequently

$$
\rho^0=b+\alpha\delta_v,\qquad \alpha=-D[v,e]x\ne0.
$$

Adding back $a$ puts the original center in Proposition 25.1, the
second excluded case. Thus no candidate under the theorem's hypotheses
is active on an omitted forest row. This is the required additional
exception to a blanket localization assertion for nonhonest centers.

Each translated active forest row uses at least eight nonzero
horizontals, so weight at most eighteen permits at most two such rows.
Among at most eighteen retained forest rows, choose $j=0,1,2$ active
rows. For any chosen support the ambient current space, allowing zero
coefficients on the chosen rows, has exactly $d^{17+3j}$ elements:
choose the two core total parameters and the first three path
coefficients on the five core rows and those $j$ forest rows. The
fourth coefficients and all verticals are forced. This is a count over
$\mathbb Z/d$, without field ranks or division. Summing the upper
counts gives

$$
\sum_{j=0}^2\binom{18}{j}d^{17+3j}=K_9(d).
$$

Translation preserves list sizes. Applying Proposition 25.1 to the
excluded nonhonest centers proves (25.3). $\square$

The degree restriction in (25.3) is necessary. Attach an outward star
at a core root $v$ and use the fixed nonhonest word $\alpha\delta_v$.
Its list has exactly $1+\deg_J(v)$ elements. Thus nonhonesty alone
does not give a bound independent of mask size at unrestricted degree.
Together with the honest-center result in §23, Theorem 25.2 says that,
at fixed $d$, every family of centers outside these two exceptional
types has bounded lists. Within a fixed degree class, only the honest
type can have lists unbounded in mask size.

Fixing $d$ also matters. On a fixed mask take $\rho$ to have a single
nonzero reply $\beta$ on one horizontal segment of an upper $UP$
connector and zero elsewhere. Zero is within distance one, and all
$d-1$ nonzero currents on that connector are within distance nine:
eight other segments differ, and the marked segment adds at most one.
This nonhonest center has at least $d$ candidates even on a degree-three
source. No bound independent of both $d$ and mask size is asserted.

**Proposition 25.3 (Exact target cosets for a vertical defect).** Let a
cyclic integral target $\lambda H$ have order $r\ge1$, identify its
values with $\mathbb Z/r$, and put $a_r=\gcd(r,d)$. For the same center
and the same current list as (25.1), write

$$
h=H(w)\bmod a_r,\quad \bar\alpha=\alpha\bmod a_r,\quad
\Sigma_v=\{-\epsilon_eD[v,e]:e\ni v\}\subseteq\{1,-1\}.
$$

The complete compatible integral-input target set is exactly

$$
\mathcal C_9(\rho)=\pi_{a_r}^{-1}\bigl(\{h\}\cup
\{h+\sigma\bar\alpha:\sigma\in\Sigma_v\}\bigr)
\subseteq\mathbb Z/r,
\qquad \pi_{a_r}:\mathbb Z/r\longrightarrow\mathbb Z/a_r.
\tag{25.4}
$$

Every source vertex has positive degree, so its cardinality is

$$
|\mathcal C_9(\rho)|=\frac r{a_r}
\begin{cases}
1,&\bar\alpha=0,\\
2,&\bar\alpha\ne0\text{ and }
       (2\bar\alpha=0\text{ or }|\Sigma_v|=1),\\
3,&\bar\alpha\ne0,\ 2\bar\alpha\ne0,\ |\Sigma_v|=2.
\end{cases}
\tag{25.5}
$$

The sign set is computed before reduction; coincident signs in
characteristic two are handled by the displayed $2\bar\alpha=0$ case.
In particular the number of distinct cosets, unlike the current count,
is at most three regardless of degree. If $a_r=1$, only the first case
occurs and the set is the whole target group, of size $r$.

*Proof.* Apply the complete integral-lift coset formula of §§21.2,
23.2 and 24.2 to the exact list (25.1). On $A_{e,v}(\alpha)$ the gain
increment is $\epsilon_ex_e=-\epsilon_eD[v,e]\alpha$. Each residue
current contributes precisely one fiber of $\pi_{a_r}$, of size
$r/a_r$: two lifts differ in gain by a multiple of $d$, and adding
$djW$ for an integral gain-one connector $W$ realizes every such
multiple without changing any physical residue coordinate. Thus
(25.4) holds with all lifts included. The possible offsets are
$0,\bar\alpha,-\bar\alpha$. A nonzero offset never equals zero;
the two signed offsets coincide exactly when $2\bar\alpha=0$.
This proves the exhaustive cases (25.5). $\square$

For the native simplicial complex $X$ of Theorem 15.1, retain exactly
its cylinder, private word discs, unit-pivot digit relations,
unimodular mixed block, and off-mask survivor $u$. Its already proved
inclusion is

$$
H_1(X;\mathbb Z)=\mathbb Z/n[u],\qquad i_*[z]=cH(z)[u],
\qquad n\ge2,\quad1\le c<n.
$$

For $q$-level qudits on its actual edges, $q\ge2$, set

$$
g=\gcd(n,q),\qquad
r_{\rm int}=\frac n{\gcd(n,c)},\qquad
r_{\rm CSS}=\frac g{\gcd(g,c)}.
\tag{25.6}
$$

Substitute $r=r_{\rm int}$ or $r=r_{\rm CSS}$ into (25.4)–(25.5).
This gives the exact integral mark set or supported logical-$Z$ label
set for the **same** physical received word and the **same** compatible
integral inputs. It does not count distinct lifts as distinct residue
currents. When $r\mid d$ each residue current has one label; otherwise
each has $r/\gcd(r,d)>1$ possible labels, even before substitutions.
The case $r=1$ is a constant target with one label.

For completeness the physical-support bridge from §15 is as follows.
Reducing that same integer presentation gives
$H_1(X;\mathbb Z/q)=\mathbb Z/g[u]$. Every graph cycle over
$\mathbb Z/q$ supported on $G_t$ lifts integrally, for example by a
graph fundamental-cycle basis; its ambient class is $cH[u]$.
A unit-gain connector realizes $c[u]$. Thus the supported centralizing
$Z$ Paulis, modulo all ambient triangle-boundary stabilizers, have
exactly the image $\langle c[u]\rangle$ of order $r_{\rm CSS}$.
The stabilizer used to certify triviality need not itself be supported
inside the mask.

A mask-supported ambient cocycle evaluates to zero on the off-mask
$u$. Since $H_0(X;\mathbb Z)$ is free, universal coefficients identify
$H^1(X;\mathbb Z/q)$ with
$\operatorname{Hom}(H_1(X;\mathbb Z),\mathbb Z/q)$. Its class is zero,
so it is a vertex coboundary. Therefore the supported logical-$X$
quotient is trivial. This concerns centralizers **modulo stabilizers**,
not the vanishing of the centralizers themselves.

In the cycle basis, triangle stabilizers identify precisely homology
classes, giving codespace dimension $g$ over composite $q$ as well.
A supported Pauli with a nontrivial check commutator has zero code
compression, and a stabilizer compresses to a scalar. If
$r_{\rm CSS}>1$, the valid character $u\mapsto q/g$ in $\mathbb Z/q$
is represented by an ambient cocycle and detects the connector with
phase $\exp(2\pi i c/g)$ of exact order $r_{\rm CSS}$. Hence the
connector acts nonscalarly. Weyl operators span the full operator
algebra on the erased edges, so the scalar-compression erasure
criterion gives the previously established equivalence

$$
\text{erasure of the whole physical mask is correctable}
\quad\Longleftrightarrow\quad r_{\rm CSS}=1
\quad\Longleftrightarrow\quad g\mid c.
\tag{25.7}
$$

This also includes $g=1$, when the codespace is one dimensional.
Using $u\mapsto1$ in place of $q/g$ would fail when $g<q$; no such
character is assumed. No new complex, independent row qudits,
duplicated shared vertical or additional error budget is introduced.
The quantum erasure property is a property of $X,G_t,n,c,q$; classical
list size or substitution radius does not change it.

If full ambient words are included, every honest off-mask coordinate
is zero. If $f$ such replies are nonzero, the exact list on the mask
has radius $9-f$, or is empty when $f>9$. For $f\ge1$ it is a subset
of a radius-eight list, whose localization in §22 gives a uniform
bound; the same $K_9(d)$ bound also follows by the marked-set counting
above at budget at most eight. Thus (25.3) remains valid for nonhonest
full ambient words. The exact formulas (25.1) and (25.4) concern the
specified mask center with zero off-mask replies; if that mask center
has any nonzero ambient reply, its list is just $\{w\}$ for $1\le f\le8$
and is empty for $f\ge9$, by the distances in Proposition 25.1.

*Sources, correction and verification boundary.* The starting additional
claims are the December 6, 2026 research packet `smith/proof.txt`,
§4, Theorem 4.2(B)–(C), its bounded-degree consequence after
Corollary 4.3, and §5, especially (5.6)–(5.9), with proof SHA-256
`cd078d5f054644a35e5d8f068c420bcb95434eab13da800ced82a6c4a2eac1e9`.
Theorem 4.2(B)–(C) survives this audit with its two exclusions intact.
The exact signed
coset cases (25.5) make its at-most-three observation exhaustive.
The single-vertical family must be retained as an exception to any
degree-free assertion that all nonhonest centers are uniformly bounded;
an unconditional bounded-degree statement is (25.3). The complete
cosets, order-two coincidences, constant target and $g=1$ cases above
prevent the corresponding missing-case target assertions.

The physical equations and integral lifts are from
`docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md`, §§11 and 14;
the actual composite CSS realization and support argument are
Theorem 15.1 and the proof of Theorem 21.2; the retained-row argument
extends Theorem 22.1. All were read at Theory commit
`795f143dcc623e0721939e549b125e29e6f0efd4`. The same pin's
`docs/develop/theory/SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md`,
Theorem 24.1, supplies the earlier composite-coefficient,
original-support and detecting-character distinctions. Earlier
mathematical attribution in this volume's *Provenance and replay* and
§§13 and 16 is retained.

The companion main snapshot is
`bed19e64f554fd32d45b8407987b9e17534ffb4e`.
Its `Library/Quantum/knilllaflamme1997correction.md` records the
scalar error-product criterion, attributed to E. Knill and R. Laflamme,
*Theory of quantum error-correcting codes*, Phys. Rev. A **55**, 900
(1997), DOI `10.1103/PhysRevA.55.900`; its
`Library/Quantum/choijohnstonkribs2009multiplicative.md` records the
related exact-correction anchor of M.-D. Choi, N. Johnston and D. W.
Kribs, J. Phys. A **42**, 245303 (2009), DOI
`10.1088/1751-8113/42/24/245303`. Neither library entry is a proof of
this particular physical-mask classification.

The separate source packets `smith-radius9-sharp.txt` and
`smith-fixed-budget-growth.txt`, and their appends §§23 and 24, are
antecedents, not new results republished here. The independent finite
replay accompanying this append checks actual physical graph cycles,
single-vertical lists and signed lift-coset degeneracies, including
binary and composite coefficients. It corroborates the mathematical
proofs; it is not a Lean/kernel certificate or a fresh simplicial-CSS
build. No exact small-mask global maximum, new growth exponent,
minimum adaptive list-query count or literature-wide novelty is claimed.

## 追加锚（本行以下为增补区）

## 26. Sharp-cap recovery from partial radius-nine physical readouts

This append extends the radius-nine classification of §§23 and 25 to
subsets of the same physical coordinates. It gives an exact optimum
among all fixed readouts and an exact adaptive optimum within a stated
two-stage architecture. The latter supplies a strict adaptive/fixed
separation over Z/4 at source degree three. It does not establish the
unrestricted adaptive optimum or a new fixed-budget growth exponent.

### 26.1. Physical inputs and the current-list objective

Keep the five source rows ab,ac,cb,ad,db, with finite trees attached
only at their roots. Write m=5+t, v=m-1, and let Delta be the maximum
source degree. Each row has the original four private paths U,P,L,Q
of lengths 4,5,4,5, and every source vertex has its single actual
lower-to-upper vertical. Thus N=18m+v=19m-1. Over R=Z/d, d>=2,
including composite moduli, the working-orientation equations remain

 T=U+P+L+Q,  DT=0,  S=U+P,  V=-DS,
 H=sum_e epsilon_e(U_e+Q_e),  epsilon_e in {1,-1}.          (26.1)

Here D is head-positive incidence. Restoring physical orientation
signs is an invertible coordinatewise symbol change. Every residue
current has an integral lift: lift the two core total parameters and
U,P,L independently, and set Q and V by the integer equations (26.1).
This uses no division by a nonunit.

The integral input and full substituted word are fixed before any
private seed. At most nine individual physical coordinates are changed;
all replacement symbols are allowed and every coordinate is queried
at most once. No path sum, total, normalized endpoint value, duplicated
vertical or altered chain complex is an observation. For a queried
subset Q and its replies y define the exact transcript list

 L_Q(y)={z in C_G(d): dist_Q(z,y)<=9}.                    (26.2)

Every member has a full static extension: keep y on Q and use that
candidate's honest word elsewhere. For a deterministic adaptive path
this extension reproduces the same path. Consequently a correct output
must include all of (26.2); unread coordinates cannot be treated as
known zero. The output cap below counts distinct residue currents,
not distinct integral lifts or target labels. It need not reproduce
the exact list for an unobserved full corrupted word.

Put

 M=1+2m(d-1),  K(d)=d^17+18d^20+153d^23.                 (26.3)

The sharp-cap optimum statements assume M>=K(d). This is a sufficient,
unevaluated-as-optimal size threshold. By §§23 and 25 the full-word
maximum is then exactly M: honest centers have M currents and all
nonhonest full centers have at most max{K(d),1+Delta}<=M. The full
zero-word family also makes M necessary for every zero-error adaptive
policy, with or without private randomization. No huge finite mask is
allocated in the corroborating computations below.

### 26.2. All projected center types and their exact stopping criterion

Read every U,L segment and every vertical. On each P and Q path read
either all five segments or four prescribed segments. Let eta_e=1
when the P path is shortened and theta_e=1 when Q is shortened; let
s=sum_e(eta_e+theta_e) and ell=2m-s. This readout has
16m+v+ell queries. Its path lengths are 4,5-eta_e,4,5-theta_e;
projection is injective on currents because each path is still read.

For a queried horizontal coordinate i on row e define kappa_i by

 U: 1+theta_e;  P: eta_e(1+theta_e);
 L: 1+eta_e;    Q: theta_e(1+eta_e).

For the actual vertical at w define

 kappa_w=sum_{e incident w}(1+eta_e)(1+theta_e).           (26.4)

Let I_i=1 precisely when i is on an unshortened same-layer connector
(UP if eta_e=0, LQ if theta_e=0); otherwise I_i=0, including at every
vertical. Write

 F(eta,theta)=max_{queried i}((d-1)I_i+kappa_i).           (26.5)

**Theorem 26.1 (Projected classification).** For every allowed forest
and every d>=2 the following hold.

(i) Each projected honest center has exactly M compatible currents;
the minimum nonzero projected weight is at least eight.

(ii) A center at distance one from the projected code has a unique
representation y=w|Q+beta delta_i, beta!=0. Its exact list is w plus
all nonzero parameters on every shortened same-layer connector, all
nonzero parameters on the unshortened same-layer connector containing
i if there is one, and one parameter on each projected weight-ten
rectangle containing i, namely the parameter matching beta there.
In particular its exact size is

 1+s(d-1)+(d-1)I_i+kappa_i.                              (26.6)

(iii) Every other nonhonest center, namely every center at distance at
least two from the projected code, has at most K(d) compatible currents.
Empty lists are included.

Under M>=K(d), the exact maximum over all projected centers is

 max{M,1+s(d-1)+F(eta,theta)}.                           (26.7)

This readout attains uniform cap M exactly when

 F(eta,theta)<=ell(d-1).                                (26.8)

At an individual transcript in this class, stop at an honest center
or one at distance at least two. At a distance-one center, stop
exactly when (26.6)<=M. These are necessary and sufficient conditions
for a cap-M output at that transcript.

*Proof.* A nonzero source total cannot have support with a degree-one
vertex. The source is simple, so a nonzero core total occupies at
least three rows and costs at least twelve queried horizontals.
Forest totals vanish by tree cuts. A zero-total active row uses at
least two nonzero paths and costs at least eight queried horizontals;
two active rows cost at least sixteen and three paths on one row cost
at least twelve. A current of projected weight at most ten therefore
has opposite nonzero coefficients x,-x on two paths of one row. Its
complete projected weight, including the actual endpoint verticals,
is

 UP:9-eta, LQ:9-theta, UL:10,
 UQ:11-theta, PL:11-eta, PQ:12-eta-theta.                 (26.9)

The first two families have S=0; every other family has S=+/-x and
two nonzero endpoint verticals. Multiplication by a sign cannot kill
a nonzero zero divisor. Thus the only words of weight at most nine
are zero and the two connector families, proving (i). Minimum weight
eight also proves uniqueness in (ii).

Translate a distance-one center by w. Every candidate has weight at
most ten. A weight-eight connector fits irrespective of i. A
weight-nine connector fits precisely when it contains i, for every
nonzero parameter, whether its value there matches beta or not.
A weight-ten rectangle fits precisely when it contains i and matches
beta. Its direction entry is a unit sign, giving exactly one nonzero
parameter. The weight-ten rectangle types are UL always, PL when
eta=1, UQ when theta=1, and PQ when eta=theta=1. Their actual incidence
counts give (26.4), without counting any shared vertical twice as an
observation. Distinct types and rows have different horizontal
supports, even for order-two parameters. This proves the exact list
and count (ii).

For (iii), choose an anchor in a nonempty list and translate it to
zero. The received word now has weight at most nine, and all candidate
weights are at most eighteen. Mark the four core vertices, every
nonzero received vertical, and both endpoints of every row containing
a nonzero received horizontal. At most eighteen noncore vertices are
marked. Retain the core and precisely those forest rows with two
marked endpoints. There are at most eighteen retained forest rows,
assigning each to its distinct noncore child in the original forest.
No physical row is moved or contracted.

If a candidate is active on an omitted row e, its received horizontals
are zero and its own horizontals spend at least eight discrepancies.
An unmarked endpoint is noncore; every other incident row is a forest
row without marked horizontals. An active such row would add at least
eight discrepancies, so all its contributions vanish. If S_e!=0, the
single actual vertical at that endpoint is therefore a mismatch.

A same-layer pair costs eight or nine. Subtracting that whole
zero-vertical connector leaves a codeword within distance at most one
of the center. Three active paths are too costly. A cross-layer pair
with at least nine horizontal discrepancies is impossible because
its unmarked-endpoint vertical costs one more. A cross-layer pair with
eight horizontal discrepancies uses the remaining budget at that
endpoint. Its other endpoint must be marked, and its actual vertical
there agrees with the center. Subtracting the whole rectangle now
leaves a codeword differing from the center only at that marked
vertical, by a nonzero sign times x. Both possible escapes contradict
distance at least two. Thus every candidate vanishes on omitted rows.

Weight at most eighteen permits at most two active forest rows.
For any chosen j=0,1,2 of the at most eighteen retained rows, the two
core total parameters and U,P,L on the five core and j forest rows
give d^(17+3j) currents before imposing distance or nonzero activity.
Q and every vertical are forced. Summing gives
sum_{j=0}^2 binom(18,j)d^(17+3j)=K(d). This works over Z/d without
a field-rank argument. The three center types exhaust all cases;
(26.7), (26.8), and the stopping criterion follow. QED.

In particular distance-one projected centers must all be retained as
exceptions. With shortened connectors their lists can grow with m
even at bounded degree. Applying §25's full-word bounded-degree
nonhonest bound indiscriminately to these projected centers would be
incorrect. Setting eta=theta=0 recovers the full single-vertical
list 1+deg(w) from Proposition 25.1.

### 26.3. The optimum over all fixed physical readouts

**Theorem 26.2 (All fixed readouts).** Under M>=K(d), the minimum number
of queries over all fixed physical readouts attaining current cap M is

 16m+v+min{ell: eta,theta in {0,1}^m,
                  F(eta,theta)<=ell(d-1),
                  ell=2m-sum_e(eta_e+theta_e)}.           (26.10)

*Proof.* On a zero transcript all M full honest-center currents must
be included, so any additional compatible current violates the cap.
A unit UL rectangle has exactly ten physical coordinates: all eight
U,L segments and the two endpoint verticals. Missing even one admits
this additional current within nine queried discrepancies. Hence
every U,L segment and every vertical are mandatory. A PL rectangle
has eleven coordinates, six already mandatory, and forces at least
four P segments. Similarly UQ forces at least four Q segments.
Consequently the on-mask part of every admissible fixed readout has
the form of §26.2. Off-mask queries cannot defeat these witnesses,
whose off-mask replies are zero, and cannot improve the minimum.
Theorem 26.1 now supplies both necessity and sufficiency. An attaining
decoder enumerates (26.2). If (26.8) fails, a distance-one center
attaining F gives more than M indistinguishable currents, each with
its own valid full static integral-input extension. QED.

The same zero-transcript witnesses give the unrestricted adaptive
lower bound B0=16m+v. They do not force an adaptive policy to complete
this entire base readout before reacting to a nonzero reply.

### 26.4. Exact two-stage adaptation and a composite separation

**Theorem 26.3 (Specified two-stage architecture).** Assume d>=3 and
M>=K(d). Fix a base readout Q0 containing every U,L segment, four
prescribed segments of each P,Q, and every actual vertical. Among
policies required to query this entire Q0 before choosing remaining
fifth segments, the exact uniform query hard cap for a cap-M output is

 B0+ceil(4 Delta/(d+1)),   B0=16m+v=17m-1.               (26.11)

*Proof.* At Q0, eta=theta=1. Stop at honest centers and centers at
distance at least two. Otherwise write its unique distance-one
decomposition as w|Q0+beta delta_i. Maintain this known w. If any new
reply differs from w, the enlarged transcript is at distance at least
two from every projected codeword: a distance-at-most-one codeword
would restrict to the unique w on Q0, which already has the old
discrepancy. Injectivity on Q0 then forces the same full current w,
contradicting the new discrepancy. Part (iii) permits an immediate
stop for every replacement symbol on this branch.

On the branch where all further replies agree with w, a horizontal
defect needs one extra query. If it lies on an upper path, query the
fifth Q segment on that row; if on a lower path, query the fifth P.
Its own connector stays shortened, I_i stays zero, kappa_i falls from
two to one, and s decreases by one. The exact list size becomes
M-(d-1)+1<=M; before this query it was M+2.

For a vertical defect at w0 of degree delta, query one fifth segment
on each of distinct incident rows. Each query reduces its row's
vertical contribution from four to two and decreases s by one.
After l such queries the exact count is

 M+4delta-l(d+1),  0<=l<=delta.                          (26.12)

Thus ceil(4delta/(d+1)) queries suffice. For d>=3 this is at most
delta, so the incident rows exist. Together with the horizontal and
new-mismatch cases this proves the upper bound.

For the matching lower bound in this architecture, take input zero
and one fixed full substituted word beta delta_w0 at a maximum-degree
vertex, beta!=0. All fifth replies are zero. After any l fifth-segment
queries the vertical kappa has decreased by at most 2l: the first
query on an incident row changes 4 to 2, the second changes 2 to 1,
and a nonincident query makes no change. Formula (26.6) therefore
leaves at least M+4Delta-l(d+1) currents. This exceeds M when
l<ceil(4Delta/(d+1)), and each candidate has a static extension as
in (26.2). QED.

For a concrete degree-three separation over Z/4, attach at c a full
binary tree with seven internal vertices by one edge to its root,
and prolong a leaf by a path until 1+6m>=K(4). There are ten
degree-three vertices, namely a,b,c and the seven internal tree
vertices; the maximum degree stays three. This is a symbolic family
of original permitted masks. Numerically

 K(4)=10786226248351744,
 m>=1797704374725291 suffices.                            (26.13)

If a fixed readout used at most three extra fifth segments, their
source rows would touch at most six vertices. Some degree-three
vertex would have no incident extra query, leaving kappa=12, whereas
ell(d-1)<=9. Criterion (26.8) fails. Conversely any four extra fifth
segments suffice: all vertical kappas are at most twelve and every
horizontal (d-1)I_i+kappa_i is at most five, while ell(d-1)=12.
Thus the exact fixed optimum is B0+4. Theorem 26.3 gives B0+3, exactly
within its two-stage class. The lower transcript may take beta=2,
a nonunit of order two in Z/4. No parameter inversion is hidden here.

The achievable adaptive upper bound is unrestricted, so this proves
a strict adaptive/fixed separation on the same masks at the same cap
and error budget. The proved unrestricted adaptive interval remains
B0 to B0+3. An unrestricted policy might improve on the two-stage
value; (26.11) must not be presented as its exact optimum.

### 26.5. Integral and actual CSS target images

For any exact transcript list and any cyclic integral target of order
r, put a_r=gcd(r,d). Its complete compatible integral-input target
set is

 C_Q(y)=union_{z in L_Q(y)}(H(z_tilde)+<d>) in Z/r,
 |C_Q(y)|=(r/a_r)*|{H(z) mod a_r: z in L_Q(y)}|.           (26.14)

Every current lifts integrally. Two lifts differ in gain by a
multiple of d, and adding djW for an original integral unit-gain
connector W realizes every such value while preserving all physical
residue coordinates. Each displayed coset therefore has r/a_r
elements. This includes r not dividing d and the constant target r=1.

Keep the native X of Theorem 15.1, including its original integral
boundary, cylinder, private word discs, unit-pivot digit relations,
unimodular mixed block, and off-mask survivor u. Its inclusion is
H_1(X;Z)=Z/n[u], i_*[z]=cH(z)[u]. For its actual q-level edge-qudit
CSS code put

 g=gcd(n,q),  r_int=n/gcd(n,c),
 r_CSS=g/gcd(g,c).                                       (26.15)

Use r_int or r_CSS in (26.14) for the respective target. The codespace
dimension remains g; the mask-supported logical-Z quotient has order
r_CSS and the supported logical-X quotient is trivial. Whole-mask
erasure is correctable exactly when g divides c. These are reused
same-complex results, not consequences of a classical list count.
Centralizers are quotiented by all ambient stabilizers, whose
witnessing boundaries need not be supported in the mask. The valid
detecting character is u -> q/g, with phase exp(2 pi i c/g).

For n=p^k,c=p^(k-1), the integral target order is p and the q=p^b CSS
target is constant for b<k and has order p for b>=k. These moduli and
targets are distinct from the readout alphabet Z/(p^h). For example
n=16,c=8 gives r_int=2, q=4 gives r_CSS=1, and q=16 gives r_CSS=2,
even when the current readout is modulo four. Increment two can
change the current while leaving its order-two target label fixed.

The query separation is for a current-list cap M. Full radius-nine
label sets already attain all r labels by §23, and the cap-r label
task has zero-query solution. At a projected distance-one center,
one shortened connector, together with w, already supplies every
gain residue and hence every target label. A smaller label-cap task
must use (26.14), not (26.6), as its criterion. In particular a constant
CSS target has one value and zero query cost. Keeping the flat A5
connection, root frames and conductances fixed preserves the antecedent
heat observations without adding information about these currents.

### 26.6. Static randomness, provenance and verification boundary

All upper policies are deterministic. For lower bounds choose one
integral lift and one static full extension for every candidate.
These choices precede any seed. There are finitely many residue
inputs and substituted words on a finite mask. Intersecting their
probability-one correctness events with the uniform hard-cap event
gives one seed correct for all of them. The deterministic fixed and
two-stage lower bounds therefore apply also to private zero-error
randomization. No adversary observes the seed. Honest off-mask replies
are zero; off-mask queries cannot improve the lower bounds, and an
upper policy can ignore them while retaining its nine-error guarantee.

The source is the December 6 packet ../smith/proof.txt, SHA-256
a65c0b8053c0ab1def5e1d333c969323328875bac2fa4983e7fc12af674506e8,
and its replay.py, SHA-256
ab2a34aef7aeab19426556241f69f4e8e30c2a53d85c52abfc119e684d8eea62.
Its claims were audited independently against main
7f65599f032474631ce2be7d0be76cbc9612afd3 and Theory
af0f748319efb0e7acfca23c447b906b0bf96233. The physical and integral
antecedents are §§11,14,15,21; the sharp full honest list and label
saturation are §23, the fixed-budget exponent is §24, and the
localization and CSS distinctions are §25. Theory's
SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md §24 supplies the earlier
composite-coefficient and detecting-character distinctions. Main's
Knill--Laflamme and Choi--Johnston--Kribs library anchors supply the
general exact-correction context. Its binary CssMonicPushoutLdpc
development is a different problem. Earlier attribution is retained.

The supplied replay passed with its advertised finite coverage.
The independent replay constructs literal physical endpoints, reverses
selected physical orientations, and enumerates all conserved currents
of base projected weight at most eighteen on the tested masks by
exhausting up to four occupied paths. It does not import that replay
or assume a one-row circuit classification in this enumeration.
It includes nonzero core totals and two active forest rows. It checks
every one of the 1024 fifth-segment patterns on the bare core over
Z/2 and Z/4, six patterns on a seven-row Z/4 mask, and 366743 exact
single-defect lists. It checks all 62127 two-coordinate centers on
the latter base readout and further selected centers against the
localization assertion, 4911 adaptive subset counts, 1008 nonzero
new-reply branches, and all 102091 sets of at most four extra queries
on the finite twenty-row degree-three source. All 91390 four-query
sets pass the criterion and all smaller sets fail. Additional exact
checks cover integral boundaries, stopping arithmetic and lift cosets.
See independent_replay.py, independent_checks.json and
independent_terminal.log in the companion review target.

These finite computations corroborate the written universal proofs;
they are not enumeration of a huge threshold-sized mask, all codewords,
or all received words. They do not build the native simplicial complex
anew and make no Lean/kernel or official formal-acceptance claim.
No efficient decoder is asserted. The optimal threshold replacing
M>=K(d), exact small-mask global maxima, unrestricted adaptive optimum,
smaller label-cap optima and the unrestricted permutation cocycle
problem remain open here. This append is a standalone proposed text
after §25; no repository file or Git state was modified.

## 追加锚（本行以下为增补区）

## 27. Radius ten: exact eventual lists over every cyclic alphabet

This append changes only the classical substitution budget in §§23–26,
from nine to ten. It retains the literal mask, individual physical
coordinates, integral-input model and same simplicial realization.
The growth exponent at this radius is already covered by §24; the
new conclusions are the degree-sensitive exact maximum and the exact
all-coordinate recovery threshold. Statements here hold over every
R=Z/d with integer d>=2, including mixed composites, nonunit increments
and elements of order two. No vector-space rank over R is used.

### 27.1. Physical equations and all short currents

The simple source J has core rows ab,ac,cb,ad,db and arbitrary finite
rooted tree attachments, each meeting the core only at its root. Put
t=|E(J)\E(core)|, m=5+t, v=|V(J)|=m-1, and Delta=max_s deg_J(s).
Thus m>=5 and Delta>=3. Each row has private U,P,L,Q paths of lengths
4,5,4,5. Each source vertex has exactly ONE lower-to-upper vertical.
The total physical mask size is N=18m+v=19m-1.

With head-positive source incidence D, the working-orientation equations
for C=C_G(d)=Z_1(G;R) are

 T=U+P+L+Q,  DT=0,  S=U+P,  V=-DS,
 H(z)=sum_e epsilon_e(U_e+Q_e),  epsilon_e in {1,-1}.     (27.1)

The single value V_s is the sum of ALL contributions at s. In particular,
an incident row is not given an extra endpoint observation. Reversing
original physical edge orientations is a coordinatewise sign change
and preserves every Hamming distance and count below.

Forest cuts force T=0 on forest rows. In the displayed core orientations,
the core totals are (-x-y,x,x,y,y), for arbitrary x,y in R. This also
proves integral lifting: lift x,y and U,P,L to integers, use these exact
integer totals, then put Q=T-U-P-L and V=-D(U+P) over Z. Every residue
current and every witness below is therefore the reduction of an actual
integral circulation on the original mask.

For a full mask word rho let

 L_10(rho)={z in C:dist(z,rho)<=10},
 L_10(G,d)=max_rho |L_10(rho)|,
 M10=1+3m(d-1),
 D10=1+2m(d-1)+Delta(d+1),
 K10(d)=d^17+20d^20+190d^23,
 A10=max(M10,D10).                                     (27.2)

**Lemma 27.1 (Complete classification through weight twelve).** Every
nonzero current of full physical weight at most twelve is either:

(a) supported on one source row, with opposite nonzero coefficients
x,-x on one of the six path pairs, whose full costs are

 UP:9,  LQ:9,  UL:10,  UQ:11,  PL:11,  PQ:12;           (27.3)

or (b) one of the two source core triangles, routed entirely on U or
entirely on L, with one signed nonzero circuit coefficient x.
Each of these four triangle families has weight twelve. Every listed
family contains exactly d-1 distinct currents. In particular the
minimum physical distance of C is nine.

*Proof.* If T is nonzero, its support cannot have a degree-one source
vertex, since conservation there would be +/-T_e=0. All forest totals
are zero and the source is simple, so there are at least three nonzero
total rows, costing at least twelve horizontal segments. Weight at most
twelve forces exactly three such rows, one length-four path on each,
and no other nonzero path or vertical. The source support must be one
of its two triangles. The set of its rows routed on U must itself be
a circulation, because V=-DS=0. A proper nonempty subset of a triangle
has a degree-one vertex, so all three paths lie on U or all on L.
The coefficients are fixed, up to one nonzero x, by the unit incidence
signs around the triangle.

If T=0, any active row uses at least two nonzero paths and at least
eight horizontal segments. Two active rows cost sixteen, and three
paths on one row cost at least thirteen. There is exactly one active
row with two opposite coefficients. UP and LQ have S=0 and no verticals.
Every cross-layer pair has S=+/-x and exactly its two actual endpoint
verticals are nonzero. This gives (27.3). Nonzero x need not be a unit;
only signs are multiplied. Distinct families have different private
horizontal supports, also when x=-x. The UP family attains weight nine.
QED.

**Corollary 27.2 (Honest lists and gain fibers).** For every w in C,
L_10(w) consists exactly of w and w plus each UP,LQ,UL current.
Consequently |L_10(w)|=M10. The gain fiber at H(w) has size one and
each other residue gain has fiber size 3m.

*Proof.* Apply Lemma 27.1 and translation by w. The gain increments on
UP,LQ,UL are respectively epsilon_e*x,-epsilon_e*x,epsilon_e*x.
Each is a bijection on nonzero residues. UQ and PL, which first appear
at weight eleven, both have gain zero. QED.

### 27.2. Exact distance-one lists and a distance-two bound

**Lemma 27.3 (All distance-one centers).** A center at distance one
from C has a unique representation rho=w+beta delta_i, with w in C
and beta!=0. Its exact radius-ten list size is

 |L_10(w+beta delta_i)|=
  1+2m(d-1)+d,                    i on U or L;
  1+2m(d-1)+1,                    i on P or Q;
  1+2m(d-1)+deg_J(s)(d+1),        i the vertical at s.   (27.4)

In particular its maximum is D10, attained at every maximum-degree
vertical with any nonzero beta, including a nonunit.

*Proof.* Uniqueness follows from minimum distance nine. Translate w
to zero. Every candidate has weight at most eleven. All weight-nine
UP,LQ currents fit, whether or not they contain i. A weight-ten UL
current fits exactly when its support contains i; then all d-1 of its
parameters fit, including those not matching beta. A weight-eleven
UQ or PL current fits exactly when it contains i and its value there
equals beta. In any such family that equation has exactly one solution
x, because that coordinate is +/-x. At a U or L segment there is one
UL family and one weight-eleven family. At a P or Q segment there is
only one weight-eleven family. At the single vertical at s, there are
deg_J(s) UL families and 2deg_J(s) weight-eleven families. These are
different full currents, not different copies of the vertical. Include
zero and sum. Since Delta>=3, the vertical maximum dominates the
horizontal expressions. QED.

**Lemma 27.4 (Distance-two centers).** Every center at distance two
from C satisfies

 |L_10(rho)|<=B2=10+3(d-1)+2Delta<D10.                 (27.5)

*Proof.* Translate a closest codeword to zero, so rho has exactly two
nonzero coordinates i,j. Every candidate has weight at most twelve,
and Lemma 27.1 is exhaustive. For a candidate z let h be the number
of its support coordinates in {i,j}, and let a be the number matching
the corresponding nonzero received symbols. Then

 dist(z,rho)=wt(z)+2-h-a.                              (27.6)

A weight-nine connector must contain a defect. Each horizontal lies
in one connector family; a vertical lies in none. Thus at most two
families contribute, for at most 2(d-1) currents.

A UL current of weight ten with h=1 must match that symbol, giving
at most one parameter per family. For h=2 all d-1 parameters are
allowed. At most 2Delta UL families meet a defect, and at most one
contains both: for two verticals this follows from source simplicity,
and a horizontal fixes its row. An upper bound is therefore
2Delta+(d-1), allowing overcounting.

A UQ or PL current of weight eleven needs h=2 and a>=1. At most two
such families contain both defects, each with at most two parameters
matching one of the symbols. This contributes at most four. A PQ
current of weight twelve must match both symbols and contributes
at most one, since its row, if any, is unique. The four triangle
families contribute at most one parameter each. Together with zero
these bounds sum to B2. Order-two coincidences reduce these counts.
Finally

 D10-B2=(2m+Delta-3)(d-1)-9>=10(d-1)-9>0.

QED.

### 27.3. Localization while retaining the actual shared verticals

**Lemma 27.5 (Uniform bound for every farther center).** If
dist(rho,C)>=3, then |L_10(rho)|<=K10(d), independently of the
number, shape, depth and degrees of the attached trees.

*Proof.* If the list is nonempty, choose an anchor a in it and translate
rho and all candidates by a. Write rho^0=rho-a and z^0=z-a. Then
wt(rho^0)<=10, wt(z^0)<=20, and dist(rho^0,C)>=3.

Let B contain all four core vertices, every vertex with a nonzero
received vertical, and both endpoints of every row containing a
nonzero received horizontal segment. If rho^0 has h nonzero horizontal
and k nonzero vertical coordinates, then |B\V(core)|<=2h+k<=20.
Retain the five core rows and exactly those forest rows with both
endpoints in B. At most twenty forest rows are retained: orient the
forest away from its core roots and assign each retained forest row
to its distinct noncore child in B. This partitions the existing mask;
it neither contracts an edge nor creates a new observation.

Suppose z^0 is active on an omitted forest row e. All received
horizontals there are zero. T_e=0 forces at least eight horizontal
discrepancies. Three nonzero paths cost at least thirteen, so e uses
exactly a pair. Choose an endpoint s outside B. It is noncore and all
received vertical and incident horizontal coordinates there are zero.
Any other active incident row is a zero-total forest row and would
cost at least eight more discrepancies. Thus every other incident
row is inactive, and the actual vertical value at s is precisely
-D[s,e]S_e. This is nonzero for a cross-layer pair, by a unit sign.

Let R_e be the COMPLETE one-row pair current, including BOTH of its
actual endpoint verticals when present, with the coefficients that
z^0 has on e. The difference b=z^0-R_e is an ambient graph codeword.
Use the following exhaustive cases.

* UP or LQ has nine horizontal discrepancies and no verticals.
  Subtraction removes all nine and changes nothing elsewhere. Hence
  dist(b,rho^0)<=1, a contradiction.

* UL has eight horizontal discrepancies. If both endpoints are outside
  B, the two forced vertical discrepancies spend the remaining two;
  subtraction removes all ten and b=rho^0. If exactly one endpoint s
  is outside, the eight horizontals and its vertical spend nine.
  Remove those nine. There was at most one remaining discrepancy.
  At the inside endpoint u, subtraction changes its ONE actual vertical
  from -D[u,e]S_e-sum_{f!=e}D[u,f]S_f to
  -sum_{f!=e}D[u,f]S_f. This can create at most one further discrepancy,
  even when the row contributions had canceled. Thus dist(b,rho^0)<=2,
  again a contradiction. No claim that this inside vertical stays
  matched is needed or made.

* UQ or PL has nine horizontal discrepancies and a nonzero outside
  vertical, exhausting the ten. Both endpoints cannot be outside B.
  Subtraction removes those ten discrepancies and changes only the
  previously matching inside vertical, giving dist(b,rho^0)<=1.

* PQ has ten horizontal discrepancies and a nonzero outside vertical,
  already exceeding ten.

Every case contradicts dist(rho^0,C)>=3. Therefore every candidate
vanishes on all omitted forest rows. Since wt(z^0)<=20 and each
active zero-total forest row uses at least eight nonzero horizontals,
at most two retained forest rows are active.

Choose j=0,1,2 of at most twenty retained forest rows. For any such
chosen support, allow all five core rows and those j forest rows.
Choose x,y and U,P,L independently on those 5+j rows, then force Q
and all actual verticals by (27.1). This gives exactly d^(17+3j)
assignments before imposing nonzero support and distance conditions.
It is a free additive parametrization, valid over Z/d without field
rank or division. Counting extra assignments and repeated supports
only enlarges the upper bound. Thus

 |L_10(rho)|<=sum_{j=0}^2 binom(20,j)d^(17+3j)=K10(d).

The empty list also satisfies the bound. QED.

The distance-three hypothesis is substantive. For example attach two
leaves to a common core root s, with outward rows e,f. Let R_e(x)
and R_f(-x) be their UL currents. Their root vertical contributions
cancel. Take rho to equal R_f(-x) except set its root vertical to zero
and add a nonzero reply at an unrelated core horizontal. Then rho has
weight ten, R_e(x)+R_f(-x) is at distance ten from rho, and e is omitted
by the marking rule. Subtracting R_e(x) leaves R_f(-x) at distance
exactly two from rho. Minimum distance nine shows dist(rho,C)=2.
This works for every nonzero x, also for nonunits of order two.
It refutes an attempted extension of the localization lemma to all
nonhonest centers, while agreeing with Lemmas 27.4–27.5.

**Theorem 27.6 (Exact sufficiently-large global maximum).** For every
allowed source and every d>=2,

 A10<=L_10(G,d)<=max(A10,K10(d)).                       (27.7)

In particular, whenever A10>=K10(d),

 L_10(G,d)=max{1+3m(d-1),1+2m(d-1)+Delta(d+1)}.         (27.8)

In that regime honest centers attain the maximum if and only if
m(d-1)>=Delta(d+1). If both m(d-1)>Delta(d+1) and M10>K10(d), the
maximizing centers are exactly the codewords. At equality of M10
and D10, maximum-degree single-vertical centers also maximize.

*Proof.* Classify EVERY full center by its distance 0,1,2 or at least
3 from C. Apply Corollary 27.2 and Lemmas 27.3–27.5; (27.5) is strictly
below D10. Honest words attain M10 and the single-vertical words attain
D10. This proves (27.7) and (27.8). Subtracting gives
M10-D10=m(d-1)-Delta(d+1). Under the two stated strict inequalities,
all three nonhonest center classes are strictly smaller than M10.
No exact small-mask global maximum or optimal sufficient threshold
is asserted. QED.

## 28. Radius-ten recovery: every physical coordinate is necessary

The objective in this section is a list of FULL residue currents,
with a prescribed uniform output cap. A list may contain extras but
must contain the true current. It is not a scalar-gain or logical-label
objective. The integral input and entire substituted word are fixed
before the private seed, and at most ten individual physical coordinates
are changed. Each edge may be queried once.

For Q subset E(G) and replies y put

 L_Q^10(y)={z in C:dist_Q(z,y)<=10}.                    (28.1)

Every successful deterministic policy must include all these full
currents at its transcript. For each such candidate, choose its
integral lift and extend the observed replies by its honest residues
on unqueried coordinates. This is a valid full static word with at
most ten substitutions. Induction on the replies shows that it gives
the same deterministic adaptive transcript. This does not require
unqueried residues to be zero. Zero off-mask replies give the same
argument even when off-mask queries are permitted.

**Theorem 28.1 (Exact fixed and unrestricted adaptive hard caps).**
Assume

 M10>=K10(d) and m(d-1)>=Delta(d+1).                    (28.2)

Then the smallest attainable uniform full-current list cap is M10.
At this cap the exact minimum fixed query count and the exact minimum
unrestricted adaptive query hard cap are both

 N=19m-1.                                             (28.3)

*Proof.* Reading every physical mask coordinate and enumerating the
finite parameter space in (27.1), retaining exactly the currents at
distance at most ten, attains the cap by Theorem 27.6. This is a
deterministic fixed policy. No efficient decoding algorithm is asserted.
Ignoring off-mask replies preserves this upper guarantee.

For the lower bound let F=L_10(0), so |F|=M10. All its currents have
queried distance at most ten from the all-zero replies for EVERY Q.
If any physical mask coordinate i is unqueried, choose a one-row
weight-eleven current B_i containing i as follows:

 i on U_e or Q_e:  (U_e,P_e,L_e,Q_e)=(x,0,0,-x);
 i on P_e or L_e:  (U_e,P_e,L_e,Q_e)=(0,x,-x,0);
 i the vertical at s: choose any incident row and its UQ current.

Here x is any fixed nonzero residue. Both actual endpoint verticals
are nonzero, and B_i has exactly eleven physical support coordinates.
Since i is unqueried, its queried distance from zero is at most ten.
It is distinct from every member of F. Hence, for every proper Q,

 |L_Q^10(0)|>=M10+1.                                  (28.4)

This rules out every smaller fixed set. For an unrestricted adaptive
policy follow the static honest zero input and the full zero word.
Before all N mask coordinates are read, (28.4) prevents any cap-M10
output. The argument applies at every stopping time and imposes no
base-readout or two-stage architecture. Off-mask queries only add to
the total query count on this transcript.

Finally the full zero word itself is a valid radius-ten received word
for every member of F. Thus no smaller uniform list cap can be met,
even with all queries. Together with the upper construction this
proves both optimalities. QED.

The lower bound (28.4) holds without (28.2). The role of (28.2) is to
ensure that cap M10 is attainable on ALL full received words. If D10>M10,
Lemma 27.3 already proves that cap impossible, even after all N queries.

**Proposition 28.2 (Exact projected honest list and supplementary cap).**
Use the §26 base readout Q0: all U,L segments, four prescribed segments
of each P,Q path, and every actual vertical. Thus |Q0|=B0=17m-1 and
exactly 2m fifth segments are omitted. After querying any subset of
these fifths, let eta_e,theta_e indicate that the P,Q fifth segment
on row e, respectively, is still omitted. At a projected honest word,
the exact list of full currents has size

 M10+(d-1)sum_e(eta_e+theta_e+eta_e theta_e).             (28.5)

For EVERY source this gives a lower bound of 2m supplementary queries
for a cap-M10 continuation on the honest zero transcript. Under the
explicit hypothesis (28.2), the exact worst-case supplementary hard
cap is 2m for fixed, two-stage and unrestricted continuations from Q0.

*Proof.* Translate the projected honest word to zero. The six full
pair costs in (27.3) become

 9-eta_e, 9-theta_e, 10, 11-theta_e,
 11-eta_e, 12-eta_e-theta_e,                            (28.6)

in the same pair order. All UP,LQ,UL parameters remain. Additional
PL currents are admitted exactly when eta_e=1, UQ exactly when
theta_e=1, and PQ exactly when both are one. A nonzero source total
still requires at least three rows and twelve observed horizontals.
At zero total, two active rows cost at least sixteen observed
horizontals, while three nonzero paths on one row cost at least
twelve. Thus the displayed pair families exhaust the projected list
and give (28.5), with d-1 distinct parameters per family.

After ell distinct fifth-segment queries there are 2m-ell omissions.
If b counts rows with both fifths omitted, the excess is
(d-1)(2m-ell+b), with b>=max(0,m-ell). This is positive whenever
ell<2m, regardless of the chosen subset or adaptation. Under (28.2),
reading all fifths gives the full readout and attains the cap by
Theorem 28.1. The upper assertion therefore retains exactly that
hypothesis; (28.5) alone is not a global-cap upper bound. QED.

**Corollary 28.3 (Private zero-error randomization, static words).**
The exact hard caps in Theorem 28.1 and Proposition 28.2 also hold for
private randomized policies which are correct with probability one
for each fixed admissible integral input and fixed full received word,
and whose output cap and query bound hold almost surely. In fact every
such policy must read all mask coordinates almost surely on the fixed
honest zero input/zero-word instance.

*Proof.* Fix a finite ambient complex and alphabet. Before examining
any seed, choose one integral lift for each of the finitely many
residue currents, and consider EVERY full residue word within ten
changes of each chosen input, including off-mask coordinates if they
are allowed. This is one finite collection of fixed static instances.
Intersect their probability-one inclusion, output-cap, termination
and query-bound events. The intersection still has probability one.
For every seed in it the resulting deterministic policy is correct
on ALL these static instances simultaneously.

On the zero instance, stopping before N mask queries would leave a
candidate B_i in (28.4), together with F. Each candidate's extension
along this deterministic transcript is among the full words in the
already fixed finite collection. Correctness for all of them forces
more than M10 outputs, a contradiction. Thus stopping cannot occur
before all N queries on any seed in the probability-one intersection.
The same argument after Q0 requires all 2m fifths. The extensions may
be selected in this proof after a seed is fixed; the event intersection
was taken over all of them beforehand. No adversary is allowed to
observe the seed. This concerns almost-sure hard caps, not bounded-error
algorithms or an unproved exchange of a random seed with an adversary.
QED.

## 29. Two comparisons that the fixed-budget exponent does not detect

**Proposition 29.1 (The same cubic composite family loses all savings).**
Use the symbolic degree-three source in §26.4: attach a full binary
tree with seven internal vertices to c by an edge, then prolong a
leaf by a path. It has ten degree-three vertices, namely a,b,c and
those seven internal vertices. Set d=4 and

 m=1,797,704,374,725,291.

On that SAME mask, at the respective smallest uniform current-list
caps, radius nine has exact fixed optimum B0+4 and exact two-stage
optimum B0+3 as in §26, while radius ten has exact fixed AND
unrestricted adaptive optimum B0+2m=N.

*Proof.* The exact integers are

 K9(4)=10,786,226,248,351,744,
 K10(4)=13,392,068,806,180,864,
 M9=1+6m=10,786,226,248,351,747,
 M10=1+9m=16,179,339,372,527,620.

Thus the sufficient hypotheses of §26 and (28.2) both hold; here
Delta=3 and 3m>=15. For radius nine, at most three extra fifth-segment
queries touch at most six source vertices, leaving a degree-three
vertex with no incident extra query. The §26 fixed criterion then
fails. Any four extra fifth queries satisfy it. The exact two-stage
extra count is ceil(12/5)=3. These are the antecedent theorems.
For radius ten apply Theorem 28.1. Numerically,

 B0=30,560,974,370,329,946;
 radius nine fixed:      30,560,974,370,329,950;
 radius nine two-stage:  30,560,974,370,329,949;
 radius ten fixed and unrestricted adaptive:
                        34,156,383,119,780,528.

The source is specified symbolically, without allocating this enormous
graph. The comparison uses different radii and their respective
optimal caps M9,M10. Imposing M9 at radius ten would be impossible
even at an honest full word. The radius-nine unrestricted adaptive
optimum is still only known here to lie between B0 and B0+3; its
two-stage value is not promoted to an unrestricted optimum. QED.

**Proposition 29.2 (Failure of a uniform honest-maximizer extension).**
Attach t leaves directly to a. Then m=5+t, Delta=t+3=m-2, and a full
single-vertical defect at a has exact excess over the honest count

 D10-M10=(m-2)(d+1)-m(d-1)=2(m-d-1).                  (29.1)

For each fixed d, every m>d+1 therefore gives a nonhonest full center
with strictly more candidates than any honest center. For d=4 this
already occurs for every t>=1. For all sufficiently large m the exact
global maximum on these stars is D10 by Theorem 27.6.

*Proof.* Its exact list is (27.4); subtraction gives (29.1). D10 grows
linearly in m at fixed d, while K10(d) is fixed, so (27.8) eventually
applies. No projection or missing coordinate is involved in this
example. The degree-three family of Proposition 29.1 and this star
family have different locality hypotheses: no uniform vertex-check
weight is asserted for unbounded-degree stars. The radius-nine
uniform eventual honest-maximizer theorem of §23 thus cannot be
extended unchanged to radius ten. Section 24 already gives exponent
one at both radii; that exponent determines neither the maximizing
center type nor the exact recovery query threshold. QED.

## 30. Integral labels and an actual recovery channel on the same CSS complex

### 30.1. Target cosets remain distinct from full-current counts

**Proposition 30.1 (Exact target image for every partial transcript).**
Let an integral-input cyclic target be H modulo r, r>=1, and put
a_r=gcd(r,d). For any Q,y under the radius-ten model its compatible
label set is exactly

 C_Q(y)=union_{z in L_Q^10(y)}(H(z_tilde)+<d>) in Z/r,
 |C_Q(y)|=(r/a_r)|{H(z) mod a_r:z in L_Q^10(y)}|.        (30.1)

Here z_tilde is any integral lift and <d> is the subgroup of Z/r
generated by d. The global full-word maximum label count is r,
already attained at every honest full center. Consequently the
label-cap-r task has a zero-query output consisting of all r labels.

*Proof.* Every residue current lifts by (27.1). Two integral lifts
of the same current differ coefficientwise by a multiple of d, so
their gains differ by a multiple of d. Conversely take an ORIGINAL
integral unit-gain connector W; adding djW preserves every physical
residue and realizes every label in that coset. Thus (30.1) is the
exact union, with each coset of size r/a_r and cosets indexed by gain
modulo a_r. This includes r not dividing d and r=1. Corollary 27.2
provides all gains modulo d, hence all cosets modulo a_r, and these
give all r labels. QED.

The weight-eleven omission witnesses UQ and PL in Theorem 28.1 have
H=0 even integrally. They change the FULL current but cannot separate
its Smith or CSS labels. The N-query lower bound must therefore not
be relabeled as a scalar, integral-mark or quantum-decoding bound.

### 30.2. The retained integer boundary and the physical CSS code

Keep exactly the scalar realization X of Theorem 15.1: the literal
mask G, off-mask survivor u, graph cylinder, distinct-height private
word discs and their actual simplicial boundary maps. The digit
relations have integer unit pivots. On the two mixed mask generators
the exponent columns form

 [ -1  3 ]
 [  2 -5 ],  determinant -1.                           (30.2)

Use the original compensators. Integral elimination gives

 H_1(X;Z)=Z/n[u],  i_*[z]=cH(z)[u],
 n>=2, 1<=c<n.                                        (30.3)

These are the same-complex antecedents, not a replacement by a field
presentation, saturated lattice, pushout, independent row qudits or
a new face list. The flat A5 connection is also unchanged: with
right-to-left composition its selected chord values are
S0=(135), T0=S0^(-1)(12)(34), of orders 3,5, with S0T0 of order 2.
The mixed relators have identity holonomy and the mask holonomy is
surjective A5. Keeping this connection, frames and conductances fixed
keeps their heat/transport data fixed across our current witnesses.
This does not assert blindness for an observer given the actual CSS
checks or face list, nor any new A5 supplement threshold.

**Proposition 30.2 (Retained composite CSS support interpretation).**
On this SAME X place q-level qudits on its actual edges, q>=2, with
vertex X checks and oriented triangular-boundary Z checks over Z/q.
Put

 g=gcd(n,q), r_int=n/gcd(n,c), r_CSS=g/gcd(g,c).          (30.4)

The codespace dimension is g. The mask-supported logical-Z quotient
has order r_CSS, and the mask-supported logical-X quotient is trivial.
The entire physical mask is an exactly correctable erasure if and
only if g divides c. These properties do not change when the classical
substitution radius is increased from nine to ten. Formula (30.1)
with r=r_int or r=r_CSS gives the respective integral-input label
images from radius-ten residue transcripts.

*Proof.* The checks commute by the actual integer identity
partial_1 partial_2=0. Stabilizer averaging and character orthogonality
over the finite abelian groups give

 dim C_X=q^|E(X)|/(|im partial_1^T| |im partial_2|)
        =|ker partial_1|/|im partial_2|
        =|H_1(X;Z/q)|=g.                               (30.5)

Here |im partial_1^T|=|im partial_1| by the perfect finite character
pairing, not vector-space rank. The pure X and Z groups commute and
their product contains no nonidentity scalar. The final homology is
Z/g[u] by (30.3) and universal coefficients, since H_0(X;Z) is free.

A Z centralizer supported on G is a graph cycle over Z/q. Graph cycles
lift integrally, and its ambient homology class is cH[u]. A unit-gain
connector realizes c[u]. The GROUP of such supported classes is
therefore exactly <c[u]> in Z/g, of order r_CSS. Quotient by ALL
ambient triangle stabilizers, even if a boundary witnessing triviality
extends outside G.

An X centralizer supported on G is an ambient cocycle vanishing on
the off-mask u. Universal coefficients identify H^1(X;Z/q) with
Hom(H_1(X;Z),Z/q). Since u generates integral homology, the cocycle
class is zero, hence it is an ambient vertex coboundary. Equivalently
one can integrate on an ambient spanning tree and evaluate each chord
cycle. This proves triviality of the supported logical-X quotient,
not the absence of supported X centralizers.

When g|c, both supported logical quotients vanish. A Pauli on the
erased edges which fails to centralize a check has zero compression
to the code. A centralizing Pauli has both its X and Z factors in
ambient stabilizers and compresses to a scalar. Tensor Weyl operators
span the full erased operator algebra also for composite q, so every
erased operator has scalar compression. Conversely, when g does not
divide c, the valid character u -> q/g in Z/q is represented by an
ambient cocycle and pairs with the unit-gain connector with phase
exp(2 pi i c/g), of exact order r_CSS>1. Both operators centralize
the checks; their nontrivial commutator on the code shows that the
supported connector acts nonscalarly. The erasure scalar-compression
criterion therefore gives exactly g|c. An invalid character u->1
is not used when g<q. This also covers g=1.

The integer/current lifts for (30.1) concern the SAME mask inclusion
(30.3), which gives the two targets in (30.4). They do not equate the
classical readout modulus d with q or n. For a prime p and integers
k,b>=1, put n=p^k,c=p^(k-1),q=p^b. The erasure is correctable for b<k
and r_CSS=p for b>=k. For example
n=16,c=8 gives r_int=2, r_CSS=1 at q=4, and r_CSS=2 at q=16, even
with d=4 throughout. All these conclusions are the support argument
of §§15,25–26, retained here with its composite coefficients. QED.

**Proposition 30.3 (Explicit finite erasure-recovery prescription).**
If g|c, there exists the following actual completely positive
trace-preserving recovery map for erasure of G on the code of
Proposition 30.2. This uses its physical code projector and erasure
channel, and is independent of classical current-list enumeration.

*Proof and construction.* Let V:C^g -> H_G tensor H_R be a physical
encoding isometry for that code, with R the actual unerased edge
system. For an orthonormal basis {|a>} of H_G define
E_a=(<a| tensor I_R)V. Scalar compression gives

 E_a^*E_b=lambda_ab I_g,

where lambda is positive and has trace one: positivity follows by
testing any linear combination of the E_a, and trace one follows from
sum_a E_a^*E_a=I_g. Choose a unitary U with
U^*lambda U=diag(lambda_mu), and put F_mu=sum_a E_a U_a,mu. This is
a unitary mixing of the erasure Kraus operators, so

 F_mu^*F_nu=lambda_mu delta_mu,nu I_g,
 Tr_G(V rho V^*)=sum_mu F_mu rho F_mu^*.

Ignore the zero eigenvalues, whose F_mu vanish. Set
W_mu=F_mu/sqrt(lambda_mu). Then W_mu are isometries into H_R with
mutually orthogonal ranges. Put Pi=sum_mu W_mu W_mu^* and choose any
physical code density matrix tau. On operators sigma on H_R define

 R_G(sigma)=sum_mu V W_mu^* sigma W_mu V^*
             +Tr((I_R-Pi)sigma) tau.                  (30.6)

The first term is completely positive, and the second is a positive
functional followed by state preparation, hence completely positive.
The adjoint Kraus sum of the first term is Pi, and the second term
has trace Tr((I_R-Pi)sigma), so their sum is trace preserving. On an
erased code state,

 Tr_G(V rho V^*)=sum_mu lambda_mu W_mu rho W_mu^*,
 R_G(Tr_G(V rho V^*))=(sum_mu lambda_mu)V rho V^*
                    =V rho V^*.

This constructs a finite exact recovery channel. When g does not
divide c, the nonscalar supported connector in Proposition 30.2
violates the necessary compression condition, so no exact erasure
recovery map exists for the whole code. No efficiency or new quantum
distance estimate follows from this prescription. QED.

The original bounded-source-degree combinatorial check-weight bounds
and the coefficient-dependent collar/distance qualifications of §17
are retained. Increasing a classical error budget changes neither
the physical simplices nor the quantum code. No assertion of spatial
Euclidean locality, unbounded-degree uniform vertex checks, or new
quantum distance is added.

## 31. Provenance, independent checks and exact remaining scope

The source is the December 6 radius-ten packet ../smith/proof.txt,
SHA-256 7aa41f3260d44e66d2128225557c481ff912e578e80453fe5b5766640b5ac91f.
This append independently audits it against SHARED_EDGE_THETA_SMITH_READOUTS
at Theory commit 09b168735ba5bf4c8f1acea50b08c367085ae315. The original
file's SHA-256 is
d61ab5958111b54039b750dcd19f3a58650b57dcf7569a2a49245bb34920a395.
It was read using GIT_NO_LAZY_FETCH=1 and GIT_OPTIONAL_LOCKS=0 from
that exact local Git object. The supplied baseline-sections23-26.txt
is byte-for-byte the suffix beginning at §23 in that object.

The physical and integral antecedents are §§11,14–15,19–22; the sharp
radius-nine honest lists and label saturation are §23; the all-budget
growth exponent is §24; the vertical exceptions, localization and
actual CSS quotient distinctions are §25; and the projected radius-nine
classification, exact fixed optimum, specified two-stage optimum and
static-randomness model are §26. Earlier authorship and attribution
remain as recorded in those sections. The present append does not
claim a new proof of the older simplicial realization or a new
permutation-cocycle stability theorem.

The companion independent_replay.py constructs the literal physical
horizontal endpoints and the unique vertical at each source vertex,
then independently reverses selected physical edge orientations. It
does not import the supplied replay. It exhausts all nonzero path
supports of horizontal weight at most twelve and their residues before
imposing conservation, and compares the resulting full short-current
set with Lemma 27.1. On bare-core alphabets Z/6,Z/10,Z/12, and on
seven-row star and chain examples over Z/6, it checks every single
defect, every missing-coordinate weight-eleven witness and the tested
two-defect bounds. It exhausts all 109275 two-defect centers on the
bare Z/6 mask, further 15066 two-defect centers on the other masks,
and all 1024 fifth-segment patterns on the bare Z/6 mask. It explicitly
checks the shared-vertical cancellation/distance-two example following
Lemma 27.5, including nonunits of order two, and 7803 target-coset and
composite CSS quotient arithmetic cases. Exact output and scope are
in independent_checks.json and independent_terminal.log in the
companion review directory.

These are finite corroborations of the quantified written arguments.
They do not enumerate all full received words, allocate a threshold-sized
source, reconstruct the entire simplicial X, prove efficient decoding,
or constitute Lean/kernel or official formal acceptance. The all-center
upper bound comes from Lemmas 27.3–27.5, not finite sampling.

The exact global maximum when A10<K10(d), the optimal sufficient
threshold, and efficient decoding remain unsettled here. When D10>M10,
Theorem 27.6 gives the sharp cap in its stated size regime, but queries
at that larger cap are not optimized. The radius-nine unrestricted
adaptive optimum remains as in §26, not the radius-ten result proved
here. Smaller cyclic-label-cap optima require (30.1), not current counts.
Unique current recovery is not asserted under ten substitutions.
The unrelated unrestricted permutation cocycle question, including
Y(n,n^(-3/4)), arbitrary-target flexible comparisons and general coding
or locality problems remain untouched. No source, target, geometry or
probability hypothesis is weakened to claim their resolution.

This is ready-to-append source text, with local theorem atoms in the
companion theorem_atoms.json. No ingestion, ledger mutation, formal
settlement, Git mutation, build, new worktree or external posting was
performed by this audit.

## 追加锚（本行以下为增补区）

## 32. Shortest circuits decide fixed readout distance

**Theorem 32.1 (Weighted circuit criterion).** Let $G$ be a finite
oriented mask graph, with a signed additive gain on each edge in
$\mathbb Z/r$, where $r>1$. The integral input is a circulation, and
fixed probes $S$ read its physical edge coefficients modulo $d$.
If $r\mid d$, the minimum projected Hamming distance between distinct
total gains equals
$$
 \delta(S)=\min_{\substack{C\text{ simple circuit in }G\\
                         H(C)\ne0\bmod r}} |C\cap S| .
\tag{32.1}
$$
The same distance applies to the zero test. The minimum of an empty
set is infinity. The fixed readout recovers either target under
$\tau$ arbitrary static substitutions if and only if
$\delta(S)\ge 2\tau+1$. If $r\nmid d$ and an integral circuit has
unit total gain, even the full honest residue word cannot recover
either target.

Proof. Take any difference of two compatible residue circulations
with different gains. In its nonzero support choose a spanning
forest and subtract the appropriate multiples of the fundamental
circuits. The remaining forest circulation is zero by leaf
elimination. This works in $\mathbb Z/d$, including nonunits.
Reduction to $\mathbb Z/r$ is a group map, so at least one of
those simple circuits has nonzero gain. Its queried support is
contained in the projected difference support. Conversely that
unit circuit already gives an integral input against zero
with the stated distance and distinct zero status. The distance
criterion follows by the triangle inequality. Two distinct
targets at projected distance at most $2\tau$ admit a common
static transcript by splitting the differing positions into sets
of size at most $\tau$. Extend that transcript honestly outside
$S$ for each of the two inputs. If $r\nmid d$, add $d$ times a
unit-gain circuit to zero to obtain the impossibility.

**Proposition 32.2 (Shortest circuit calculation over a binary-encoded modulus).**
For nonnegative weights $w_e$, the least weight of a simple
circuit with nonzero gain is computable in polynomial bit
complexity in the graph, integer weight encoding, and $\log r$.
Allow parallel edges, loops and zero weights.

Proof. For each root $s$ construct a shortest-path tree in its
component, breaking zero-weight ties using the number of edges.
Write $d_s(v)$ for its distance and $\ell_s(v)$ for the gain
of its root path modulo $r$. For each oriented edge $uv$ in
the component with $\ell_s(u)+H(uv)-\ell_s(v)\ne0$, record
$d_s(u)+w_{uv}+d_s(v)$. Every such value is the weight of a
closed walk of nonzero gain. Splitting at repeated vertices
gives a simple circuit of nonzero gain of no larger weight.
In the other direction, let $s$ be a vertex of a least-weight
nonzero-gain circuit $C$. The edge inconsistencies sum around
$C$ to its gain, so some edge $uv$ is inconsistent. The two
arcs from $s$ to its endpoints along $C$ without that edge
give an upper bound $w(C)-w_{uv}$ for $d_s(u)+d_s(v)$.
Taking the minimum gives equality. A shortest-path search
and gain arithmetic per root suffice, independent of the
number of possible gain residues.

A promised transcript can be decoded for fixed $\tau$ in
polynomial bit complexity with $d$ supplied in binary.
Enumerate the subsets of at most $\tau$ queried coordinates
to leave unconstrained. The prescribed remaining entries
extend to a residue circulation exactly when their boundary
sums to zero in every connected component of the complement.
A spanning forest routes the missing boundary and therefore
constructs a compatible candidate on each feasible branch.
When (32.1) certifies recovery, every feasible branch gives
the same gain. This uses at most
$\sum_{j=0}^{\tau}\binom{|S|}{j}$ component and forest calculations.

## 33. All substitution radii at a fixed physical stretch

**Theorem 33.1 (Exact fixed query counts with geometry held fixed).**
Let $J$ be any finite simple source graph with $m\ge1$ edges
and minimum vertex-cover size $\nu(J)$. Orient its edges as
in the physical mask model. Stretch each row into paths
$(U,P,L,Q)$ of lengths $(s,s+1,s,s+1)$ for a fixed integer
$s\ge1$. Keep the single physical vertical at each source
vertex. Gain one is carried by $U$ and $Q$, and gain zero
by $P$ and $L$. Suppose $r>1$ divides the physical reply
modulus $d$. The exact minimum fixed size for the gain
modulo $r$ and for its zero test is
$$
 \begin{cases}
  2m(2\tau+1),&0\le\tau<s,\\
  2m(2s+1)+\nu(J),&\tau=s .
 \end{cases}
\tag{33.1}
$$
For $\tau>s$ recovery is impossible. The lower bounds also
hold for zero-error randomized fixed readouts with uniform
hard caps.

Proof. Each source row has two disjoint single-layer
connectors of length $2s+1$, each with unit gain up to sign.
Each needs at least $2\tau+1$ queries by Theorem 32.1.
Thus more than $s$ substitutions are impossible and the
first line is a lower bound. At $\tau=s$ every horizontal
is required. The rectangle between $U$ and $L$ has $2s$
horizontals and both endpoint verticals. It has gain one,
so the chosen verticals must cover every source edge.

For $\tau=0$, use one segment of each $U$ and $Q$.
For $1\le\tau<s$ take counts
$(\tau,\tau+1,\tau+1,\tau)$ in path order and no verticals.
If a residue difference has nonzero source totals $T$,
source conservation forces at least three active rows,
because the source is simple. Each has some nonzero path,
so the cost is at least $3\tau\ge2\tau+1$. If every total
is zero, some row has nonzero gain modulo $r$ when the
difference has nonzero gain. That row has at least two
nonzero paths. With exactly two, their types must lie in
opposite gain classes $\{U,Q\}$ and $\{P,L\}$, giving cost
$2\tau+1$. Three or more also give the required cost.

At $\tau=s$, choose all horizontals and a vertex cover.
When $T$ is nonzero, at least three rows cost at least $s$
each. When $T=0$ and the gain is nonzero, at least one row
is active and contributes nonzero gain. The only such row
support of horizontal weight below $2s+1$ has exactly $U,L$.
If any other row is active, it costs at least another $2s$.
If this row is alone, the shared vertical equations force
a nonzero coefficient at both endpoints. A cover vertex
then gives the missing query. All witnesses and opposite
responses are finite residue words and can be fixed before
a private seed. Intersect the probability-one success and
cap events on this finite set for the randomized bound.

## 34. The same distance governs CSS errors and erasures

**Theorem 34.1 (Exact mixed-error correction on the native CSS mask).**
Keep the actual simplicial realization of Proposition 30.2
with $H_1(X;\mathbb Z)=\mathbb Z/n[u]$ and mask inclusion
$[z]\mapsto cH(z)[u]$. Use cyclic $q$-level edge qudits and
the given vertex and face checks. Put $g=\gcd(n,q)$ and
$r=g/\gcd(g,c)$. Fix a retained part $S$ of the physical
mask, erase the complement of $S$ in that mask, and allow
arbitrary unknown errors supported on at most $\tau$ of the
coordinates in $S$. Ambient edges outside the mask are
protected. Exact recovery on the entire code is possible if
and only if $\delta(S)\ge2\tau+1$, with (32.1) computed for
gain modulo $r$. When $r=1$, the distance is infinity.
For $r>1$, on the same stretched geometry the exact minimum
number of retained mask coordinates is (33.1).

Proof. An erased qudit can be represented by an arbitrary
operator in the error family on its known position, followed
by replacing it by a fixed qudit. Generalized shift and phase
operators span all local operators for every cyclic dimension $q$.
The Knill–Laflamme products of pairs of admissible errors
therefore span the Pauli operators on the erased set plus
any subset of $S$ of size at most $2\tau$. For the converse
span inclusion, split that last subset between two supports
of size at most $\tau$.

A Pauli operator that fails to commute with a stabilizer check
has zero code compression, by its nontrivial commutation
phase. In the centralizer the compression is scalar exactly
for the trivial logical class. The whole mask has trivial
supported logical-X quotient by Proposition 30.2. A Pauli
supported in the indicated subsets thus has a nontrivial
logical class exactly when its $Z$ part is a residue current
with $cH\ne0$ in $\mathbb Z/g$, equivalently $H\ne0$ in
$\mathbb Z/r$. Since $r\mid q$, Theorem 32.1 applies to this
same physical support. Its nonzero-gain circuits give explicit
logical witnesses attaining the obstruction, and the
Knill–Laflamme criterion gives the asserted decoder when
there is no such witness. Equation (33.1) is the resulting
optimization on retained coordinates. For instance on the
native $s=4$ five-row core, the retained counts for
$\tau=0,1,2,3,4$ are $10,30,50,70,92$ whenever the mask has
a nontrivial supported logical class.

## 35. Sources and replay

The physical currents, literal verticals and integral inclusion
are the ones in the physical model and Theorem 15.1. The minimum
at maximal substitution radius retains the same vertex-cover
constraint as Theorem 2. Sections 32–34 keep the subdivision
fixed across all radii and transfer its distances to mixed
erasures and errors. The finite replay compares the shortest-path
calculation with simple-circuit enumeration, including composite
moduli, and verifies the achieving readouts on representative
stretched masks.

## 追加锚（本行以下为增补区）

## 36. Nearest integral lifts on the unchanged physical mask

This batch continues §§32–35 of this manuscript at Theory commit
`fd2b9512d8ca51461b0de77028f425d2d278c5bc`. It adds a weighted
nearest-lift certificate, an exact energy separation inside one nonzero
CSS class, and a local modular Hodge response with exact fixed readout
costs. The principal example has minimum energy $288$ in one complete
residue-current fiber and minimum energy $9$ among all mask currents
in the same CSS class. The gap is $279$ and the ratio is $32$.
The full-current readout theorem below extends Theorem 2 to smaller
substitution radii while keeping the subdivision fixed. The CSS
readout counts remain those of Theorems 33.1 and 34.1.

The source graph has vertices $a,b,c,d$ and directed rows, in order,
$ab,ac,cb,ad,db$. Its three directed $a$-to-$b$ branches are
$B_0=ab$, $B_1=ac+cb$ and $B_2=ad+db$. Each source vertex has upper
and lower copies and exactly one vertical, directed from lower to
upper. Each row has upper paths $U,P$ and lower paths $L,Q$, of
lengths $(4,5,4,5)$, with private internal vertices. Thus the mask
$G$ has $90$ horizontal segments, four verticals and $78$ vertices.
Every one of its $94$ physical edges remains a separate coordinate.
The theta circuits $B_1-B_0$ and $B_2-B_0$ share the actual row $ab$;
no copy of that row or of a source vertical is introduced.

Conservation at private vertices makes a circulation constant on each
path. For the head-positive source incidence $D$, write

$$
\begin{aligned}
T_e&=U_e+P_e+L_e+Q_e,& S_e&=U_e+P_e,\\
DT&=0,& V&=-DS,& H&=\sum_e(U_e+Q_e).
\end{aligned}
\tag{36.1}
$$

The gain is one on one actual segment of each $U$ and $Q$ path and
zero elsewhere. Equations (36.1) hold over the integers and over
every residue ring. In particular the vertical current is determined
by all rows incident to its source vertex, rather than by separate
row-wise vertical variables.

Keep the scalar simplicial realization $X$ of Theorems 5 and 15.1,
specialized to $n=9,c=3$. Its integral inclusion is

$$
H_1(X;\mathbb Z)=\mathbb Z/9[u],\qquad
i_*[z]=3H(z)[u].
\tag{36.2}
$$

The cylinder, private word discs, mixed integer block of determinant
$-1$, off-mask survivor $u$ and all actual simplicial boundaries are
retained. For nine-level edge qudits, Proposition 30.2 identifies the
mask-supported logical-$Z$ labels with $\langle3[u]\rangle$ in
$H_1(X;\mathbb Z/9)=\mathbb Z/9[u]$; their order is three. The
mask-supported logical-$X$ quotient is trivial. These are properties
of the previously constructed complex, used here as premises. At
three-level qudits on this same $X$, the mask label is instead zero:
$\gcd(9,3)=3$ divides $c=3$. The nontrivial-class comparison below
uses both replies and edge qudits modulo nine.

## 37. A weighted certificate for every nearest lift and every tie

Let $G'$ be a finite oriented graph with incidence $D_{G'}$, let
$q=p^k$ for a prime $p$ and $k\ge1$, and let
$y\in\ker(D_{G'}\bmod q)$. Give each physical edge a real weight
$\rho_e>0$, put $R=\operatorname{diag}(\rho_e)$, and fix a real
edge vector $b$. Define

$$
\begin{aligned}
\mathcal L_q(y)&=\{z\in\mathbb Z^{E(G')}:D_{G'}z=0,
                                      \ z\bmod q=y\},\\
\langle v,w\rangle_R&=\sum_e\rho_ev_ew_e,\qquad
E_b(z)=\|z-b\|_R^2.
\end{aligned}
\tag{37.1}
$$

Here and below a signed simple circuit denotes its integer unit
circulation $C$, with coordinates $0,1,-1$. Write
$\ell_R(C)=\sum_{e\in C}\rho_e$.

**Lemma 37.1 (Integral fibers and conformal circuits).** The set
$\mathcal L_q(y)$ is nonempty, and for any $z\in\mathcal L_q(y)$ it
equals $z+q\ker(D_{G'}:\mathbb Z^{E(G')}\to\mathbb Z^{V(G')})$.
Every integer circulation is a finite conformal sum of signed simple
unit circuits: on each edge the nonzero summands have the sign of
the original circulation.

Proof. Choose a spanning forest. For each nonforest edge subtract
its residue coefficient times the fundamental circuit oriented to
have coefficient one there. The remainder is a forest circulation
and vanishes by successive leaf deletion, over $\mathbb Z/q$ as
well as over $\mathbb Z$. Lift the fundamental-circuit coefficients
to integers and sum the corresponding integer circuits. This lifts
$y$. If two lifts differ by $qw$ coordinatewise, their boundaries
give $qD_{G'}w=0$ in the torsion-free integer vertex group, so
$D_{G'}w=0$. The converse is immediate.

For the last assertion, orient each nonzero edge according to the
sign of the integer circulation and give it multiplicity equal to
the absolute coefficient. Incoming and outgoing multiplicities
balance at each vertex. Following edges produces a directed circuit;
extract a simple one and subtract its unit multiplicities. The
remaining flow is balanced, and its total multiplicity has decreased.
Iteration terminates and gives the asserted conformal decomposition.

**Theorem 37.2 (Exact weighted nearest-lift certificate).** A lift
$z\in\mathcal L_q(y)$ minimizes $E_b$ if and only if every signed
simple circuit satisfies

$$
\bigl|2\langle z-b,C\rangle_R\bigr|\le q\ell_R(C).
\tag{37.2}
$$

The minimum is unique exactly when all these inequalities are strict.
For two distinct minima $z,z'$, the circulation $(z'-z)/q$ has every
coordinate in $\{0,1,-1\}$ and is a conformal sum of edge-disjoint
simple circuits. Each circuit, oriented toward $z'$, satisfies
$2\langle z-b,C\rangle_R=-q\ell_R(C)$. Conversely, adding $q$
times any nonempty edge-disjoint collection of signed simple circuits
with this equality produces a distinct minimum.

Proof. The lift set is nonempty by Lemma 37.1. Positive weights make
each bounded energy sublevel contain only finitely many integer
vectors, so a minimum exists. Comparing $z$ with $z+qC$ gives

$$
E_b(z+qC)-E_b(z)
 =2q\langle z-b,C\rangle_R+q^2\ell_R(C).
\tag{37.3}
$$

Comparison with both signs of $C$ proves necessity of (37.2).
For sufficiency, write an arbitrary integer circulation as a
conformal sum $w=\sum_{j=1}^h C_j$. On each edge,
$\sum_j(C_j)_e^2=|w_e|\le w_e^2$. Therefore

$$
\begin{aligned}
E_b(z+qw)-E_b(z)
 &=2q\langle z-b,w\rangle_R+q^2\sum_e\rho_ew_e^2\\
 &\ge\sum_{j=1}^h
   \left(2q\langle z-b,C_j\rangle_R+q^2\ell_R(C_j)\right)
 \ge0.
\end{aligned}
\tag{37.4}
$$

If all inequalities are strict, every nonzero $w$ has at least one
circuit and gives a strictly positive last sum. If one inequality
is an equality at a minimum, one sign of $qC$ gives a distinct lift
of the same energy by (37.3). Finally, equality in (37.4) forces
$w_e^2=|w_e|$ on every edge, since every $\rho_e$ is positive, and
forces every circuit summand to have zero energy increment. Thus
the coefficients of $w$ are $0,1,-1$ and its conformal circuits
are edge-disjoint. For an edge-disjoint collection the first
inequality in (37.4) is itself an equality, proving the converse
description of all ties.

**Proposition 37.3 (Graph Hodge dependence and the fixed CSS class).**
Let $P_R$ be the real $R$-orthogonal projection onto
$\ker D_{G'}$. For every real circulation $z$,

$$
E_b(z)=\|z-P_Rb\|_R^2+\|b-P_Rb\|_R^2.
\tag{37.5}
$$

Replacing $b$ by $P_Rb$ leaves (37.2) unchanged. On the native
complex $X$, all integral lifts of a single complete residue word
have the same ambient mod-$q$ CSS class.

Proof. The vector $b-P_Rb$ is orthogonal to every real circulation,
so expansion of the square proves (37.5), and pairing it with $C$
proves the certificate assertion. More explicitly,

$$
(\ker D_{G'})^{\perp_R}=R^{-1}\operatorname{im}D_{G'}^{\mathsf T}.
\tag{37.6}
$$

Inclusion follows by pairing $R^{-1}D_{G'}^{\mathsf T}v$ with a
cycle; equality follows by comparing dimensions using rank-nullity.
For the CSS assertion, two integral lifts differ by $qw$ by Lemma
37.1. Their extensions to $X$ are identical as mod-$q$ chains and
hence represent the same homology class, which is the logical-$Z$
label in Proposition 30.2.

Thus (37.5) is the weighted cycle/gradient decomposition of the mask
graph, with its literal edge weights. The nearest-lift problem
optimizes within one CSS class subject to the stronger constraint
of a full residue word. The circuit proof is an application of
integer flow optimality; it asserts neither a new general lattice
theorem nor a polynomial bit-complexity bound for this optimization.

## 38. The exact minimum separation: 288 versus 9

Return to the unchanged five-row mask of §36 and use unit physical
edge weights and $b=0$. Define an integer edge vector $f$ by its
$U$ path coefficients in row order:

$$
(f_{U_{ab}},f_{U_{ac}},f_{U_{cb}},f_{U_{ad}},f_{U_{db}})
 =(2,3,3,4,4).
\tag{38.1}
$$

All $P,L,Q$ coefficients and all vertical coefficients are zero.
Each displayed coefficient occurs on four distinct segments.
The boundary is $-9$ at $a^+$ and $+9$ at $b^+$, and is zero
elsewhere. Hence $y=f\bmod9$ is a residue circulation. The vector
$f$ uses the unique centered representative in $[-4,4]$ at every
coordinate, but is not an integer circulation. Its energy is

$$
\|f\|^2=4\cdot2^2+8\cdot3^2+8\cdot4^2=216.
\tag{38.2}
$$

Let $z_*$ have $U$ coefficients $(2,3,3,-5,-5)$ in the same order
and all other coefficients zero. The branch totals $2,3,-5$ sum
to zero. Since $S=T$ here, both $DT$ and $DS$ vanish and the actual
verticals have coefficient zero. Directly,

$$
\begin{aligned}
z_*\bmod9&=y,& H(z_*)&=2+2\cdot3-2\cdot5=-2,\\
3H(z_*)&\equiv3\pmod9,&
\|z_*\|^2&=4\cdot2^2+8\cdot3^2+8\cdot5^2=288.
\end{aligned}
\tag{38.3}
$$

**Theorem 38.1 (A unique nearest fiber inside a cheaper nonzero class).**
For this complete residue circulation $y$,

$$
\begin{aligned}
\min_{z\in\mathcal L_9(y)}\|z\|^2&=288,
       &&\text{with unique minimizer }z_*,\\
\min_{\substack{z\in\mathbb Z^{E(G)},\ D_Gz=0\\
                  [i(z)\bmod9]=3[u]}}\|z\|^2&=9.
\end{aligned}
\tag{38.4}
$$

Both minima concern integer currents supported on the original mask.
The class $3[u]$ is nonzero of order three. The difference of the
minima is exactly $279$, and their ratio is exactly $32$.

Proof. Every lift of $y$ can be written $f+9w$, where $w$ is an
integer edge vector whose boundary is $+1$ at $a^+$ and $-1$ at
$b^+$. For a coordinate with centered value $h\in\{0,2,3,4\}$,

$$
\begin{aligned}
(h+9w_e)^2-h^2
 &=18hw_e+81w_e^2\\
 &\ge(81+18h)\max(w_e,0)
       +(81-18h)\max(-w_e,0).
\end{aligned}
\tag{38.5}
$$

Equality holds exactly for $|w_e|\le1$. Interpret the last line as
a directed cost: a positive correction follows the edge at cost
$81+18h$, and a negative correction reverses it at cost $81-18h$.
All costs are strictly positive. The per-segment reverse-$U$ costs
on $B_0,B_1,B_2$ are respectively $45,27,9$. A segment on which
$f$ is zero costs $81$ in either direction; a forward-$U$ segment
costs at least $117$.

Orient the support of $w$ by its sign, with multiplicities $|w_e|$.
It contains a directed path from $b^+$ to $a^+$. Indeed, otherwise
the set reachable from $b^+$ has no outgoing positive-multiplicity
edge and excludes $a^+$, contradicting its net outflow of one.
Subtract a simple such path. The remaining multiplicities balance
at every vertex and decompose into directed circuits by Lemma 37.1.
Their costs are positive. The total cost is therefore at least the
least directed $b^+$-to-$a^+$ path cost, with equality requiring a
least path alone and no circuits.

The reverse $U$ path along $B_2$ has eight segments of cost nine,
for total $72$. Any competitor using a zero-$f$ segment already
costs at least $81$, and one using a forward-$U$ segment costs at
least $117$. A path using only reverse-$U$ segments must follow one
complete branch, since the interiors are private and the detours
meet only at the branch endpoints. The three costs are
$4\cdot45=180$, $8\cdot27=216$ and $8\cdot9=72$.
Thus the least path is unique. Setting $w=-1$ on precisely the
eight $U$ segments of $B_2$ and zero elsewhere gives $z_*$ and
attains equality in every instance of (38.5). Its energy is
$216+72=288$. Any other correction has strictly greater energy.

For the second minimum, first note that the mask girth is nine.
A simple circuit without verticals lies in one layer. After private
paths are suppressed, it either uses the two parallel paths of one
row, costing $4+5=9$, or uses a source circuit, costing at least
three rows of four segments, hence at least twelve. A circuit using
verticals uses at least two. Between successive verticals it joins
distinct source vertices within a layer, so there are at least two
horizontal portions of length at least four. Its length is at least
ten. By Lemma 37.1 a nonzero integer circulation contains a simple
circuit in its support. Every nonzero integer edge contributes at
least one to the squared norm, giving energy at least nine.

A current in class $3[u]$ is nonzero. Conversely, on any single
row take $U_e=1,P_e=-1$ and every other coefficient zero. It has
$T=S=0$, no vertical component, gain one and class $3[u]$ by
(36.2). Its energy is $4+5=9$, attaining the bound.

Finally, every lift of $y$ has $H\equiv7\pmod9$, so its class is
$3H[u]=3[u]$. The unit connector attaining energy nine has this
same class but does not reduce to the full word $y$. This proves
both minima and the asserted exact separation.

The length-eight correction is cheaper than the length-four shared
route because the residue marginal costs differ. The infeasible
energy $216$ is the coordinatewise rounding value, not a competing
circulation minimum. Equation (38.4) does not minimize over arbitrary
ambient representatives or assert a largest ratio over other fibers,
weights, primes or precisions.

## 39. A local modular Hodge response preserving the actual CSS class

Use the actual integer simplicial boundary matrices of the same $X$:

$$
B_1:C_1(X;\mathbb Z)\longrightarrow C_0(X;\mathbb Z),\qquad
B_2:C_2(X;\mathbb Z)\longrightarrow C_1(X;\mathbb Z),\qquad
B_1B_2=0.
\tag{39.1}
$$

With unit simplex metrics, for any prime $p$ and $k\ge1$ put

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1\quad\text{over }\mathbb Z/p^k.
\tag{39.2}
$$

For a residue mask current $z$, the specified target is the full
ambient edge vector $A_p i(z)$, where $i$ extends $z$ by zero.
The probes still read physical coordinates of $z$ on $G$; they do
not directly probe response coordinates. The response is permitted
to have nonzero coordinates outside the mask.

**Theorem 39.1 (Local invertible response and transcript equivalence).**
The modular operator $A_p$ is invertible, with

$$
A_p^{-1}=\sum_{j=0}^{k-1}(-p\Delta_1)^j.
\tag{39.3}
$$

It preserves cycles and induces the identity on
$H_1(X;\mathbb Z/p^k)$. Its forward edge output depends only on
input edges sharing a vertex or a triangle with that edge. The
inverse uses at most $k-1$ such adjacency steps. Exact recovery
of $A_p i(z)$ from a physical-coordinate transcript is equivalent
to exact recovery of $z$, with no additional probes. This
equivalence holds for each static substituted word and private seed.

Proof. Multiplying the series in (39.3) by $I+p\Delta_1$ gives
$I-(-p\Delta_1)^k=I$ modulo $p^k$, in both orders. This includes
$p=2$ and $k=1$ and uses no division or spectral hypothesis.
The chain identity gives

$$
B_1\Delta_1=B_1B_1^{\mathsf T}B_1.
\tag{39.4}
$$

Hence $\Delta_1$ preserves cycles. For a cycle $x$,

$$
A_px-x=pB_2B_2^{\mathsf T}x
       =B_2(pB_2^{\mathsf T}x),
\tag{39.5}
$$

an actual boundary over the residue ring. In particular $A_p$ maps
boundaries to boundaries and acts as the identity on homology. The
inverse polynomial also preserves cycles; applying the identity
$[A_px]=[x]$ to $x=A_p^{-1}y$ shows that the inverse preserves their
classes as well.

An entry of $B_1^{\mathsf T}B_1$ can couple only edges meeting a
common vertex. An entry of $B_2B_2^{\mathsf T}$ can couple only
edges contained in a common triangle. Matrix powers expand into
walks in this adjacency relation, which proves both locality claims.
All matrices use the existing simplices. The bounded simplex
incidence supplied by Theorems 5 and 15.1 is retained; no check,
long edge or new face is added. The inverse radius is allowed to
depend on $k$.

Knowing $z$, compute $A_pi(z)$ by (39.2). Knowing the full response,
apply (39.3) and restrict to the mask to recover $z$. Both operations
are deterministic postprocessing. Thus distinct mask residue currents
give distinct response targets, and the same transcript determines
one target exactly when it determines the other. Applying these
operations after a successful readout preserves its query set,
static-error guarantee and seed-by-seed success.

**Corollary 39.2 (Different local responses in one nonzero class).**
On the nine-level specialization, the residue of $z_*$ and the unit
connector from Theorem 38.1 have different $A_3i(z)$ responses and
the same response class $3[u]$. Here
$A_3^{-1}=I-3\Delta_1$ modulo nine.

Proof. The two residue mask currents differ, and $i$ is injective
on edge chains. Invertibility of $A_3$ preserves this difference.
Their classes are both $3[u]$ by Theorem 38.1 and remain so by
(39.5). The inverse formula is (39.3) at $p=3,k=2$.

This observable is a full, current-dependent modular vector. It is
not a scalar heat return, an ambient harmonic projection or a real
heat-semigroup observation. Indeed (36.2) gives
$H_1(X;\mathbb R)=0$: tensoring the finite cyclic integral homology
with $\mathbb R$ gives zero, and $H_0(X;\mathbb Z)$ is free. If a
real cycle $x$ is ambient harmonic, write $x=B_2v$; then
$B_2^{\mathsf T}x=0$ implies
$\|x\|^2=\langle v,B_2^{\mathsf T}x\rangle=0$. Thus no nonzero
ambient real harmonic cycle is supplied by the torsion class.
The graph projection in (37.5) and the modular response in (39.2)
are different operations. Keeping a connection and conductances
fixed also keeps their transport and connection-heat data fixed
across these current witnesses, as already noted in §30.2.

## 40. Exact fixed full-current readout at a fixed stretch

For this section let $J$ be any finite simple source graph with
$m\ge1$ edges and minimum vertex-cover size $\nu(J)$. Orient its
edges arbitrarily. Construct the physical mask with path lengths
$(s,s+1,s,s+1)$, $s\ge1$, and the single actual vertical at every
source vertex. The reply ring is $\mathbb Z/q$, $q\ge2$; it need
not be a field. A fixed query set contains distinct physical edges.
The input and full word, differing on at most $\tau$ coordinates,
are fixed before any private seed, as in the physical model.

**Lemma 40.1 (All-circuit distance for the full current).** For a
fixed physical set $S$, the minimum projected distance between
distinct residue currents is

$$
\delta_{\rm cur}(S)=\min_{C\text{ simple mask circuit}}|C\cap S|.
\tag{40.1}
$$

The set $S$ recovers the full residue current under $\tau$ static
substitutions exactly when $\delta_{\rm cur}(S)\ge2\tau+1$.

Proof. A nonzero residue circulation cannot have forest support:
leaf deletion would make every coefficient zero over any ring.
Thus its nonzero support contains a simple circuit, whose queried
edges are contained in the support of the projected current.
Conversely, a signed unit circuit is an integral circulation and
remains nonzero modulo every $q\ge2$. Comparing it with zero gives
the reverse inequality in (40.1). Lemma 37.1 ensures that every
residue current considered here is an allowed integral input modulo
$q$; its proof does not require $q$ to be a prime power.

If the distance is at least $2\tau+1$, the Hamming triangle
inequality prevents two different currents from being compatible
with the same queried word within $\tau$ substitutions. The true
current is compatible, so this defines an exact decoder, with no
efficiency assertion. If two projected words differ on at most
$2\tau$ positions, split those positions into two sets of size at
most $\tau$ and choose a common queried word agreeing with one or
the other input on the two parts. Complete it honestly outside $S$
for each input. Both full substituted words are static and valid,
and their queried transcripts coincide. This proves necessity.

**Theorem 40.2 (The exact fixed full-current count).** With geometry
held fixed and $1\le\tau\le s$, the minimum fixed number of
physical queries for the full residue current is

$$
F_\tau=2m(2\tau+1)+\nu(J).
\tag{40.2}
$$

For $q=p^k$, this is also the minimum for the full response
$A_pi(z)$ of §39 on a retained native simplicial realization.
For $\tau>s$ neither target is recoverable even from the complete
physical word. The same minima apply to zero-error randomized fixed
readouts with uniform almost-sure hard caps.

Proof. Put $K=2\tau+1$. In each row, the upper connector $U-P$
and lower connector $Q-L$ are disjoint unit circuits. Lemma 40.1
requires at least $K$ queried segments on each, hence at least
$2mK$ horizontal queries. Let $W$ be the set of source vertices
whose actual vertical is queried, and let $u(W)$ count the source
edges with neither endpoint in $W$.

For an uncovered row, each of its four upper/lower path-pair
rectangles must have at least $K$ horizontal hits, since neither
endpoint vertical is queried. That row requires at least $2K+1$
horizontal hits. Otherwise its two connector sums must each equal
$K$; in each layer one path then has at most $\tau$ hits because
$K$ is odd. The rectangle using those two paths has at most
$2\tau$ hits, contradicting Lemma 40.1. Consequently every valid
set has size at least

$$
2mK+|W|+u(W)\ \ge\ 2mK+\nu(J).
\tag{40.3}
$$

To obtain the last inequality, add to $W$ one endpoint of every
uncovered edge; the resulting vertex cover has size at most
$|W|+u(W)$.

For an achieving set, on every row query respectively
$\tau,\tau+1,\tau,\tau+1$ actual segments of $U,P,L,Q$, and query
the verticals of a minimum vertex cover. These counts fit the
unchanged paths because $\tau\le s$. Consider a nonzero residue
circulation difference and use (36.1). If its source total $T$ is
nonzero, its nonzero source support has no degree-one vertex by
conservation, so it contains a source circuit. Simplicity forces
at least three active rows. Each contributes at least $\tau$
horizontal hits, giving $3\tau\ge2\tau+1$.

If $T=0$, every active row has at least two nonzero paths. Three
or more paths give at least $3\tau+1$ hits. Two give at least
$2\tau+1$, except for the pair $U,L$, which gives $2\tau$.
Two active rows already give $4\tau\ge2\tau+1$. The only remaining
case is a single active row with opposite nonzero $U,L$ values.
Here $S=U$ on that row, so (36.1) makes both endpoint vertical
coefficients nonzero. The vertex cover queries at least one of
them and supplies the final hit. Lemma 40.1 proves sufficiency and
(40.2). Isolated source vertices carry zero vertical current and
affect none of the arguments.

If $\tau>s$, a single-layer unit connector has complete support
$2s+1\le2\tau$. Its honest full word and that of zero admit a
common full substituted word by the same split construction.
Theorem 39.1 transfers all these statements to the full response.

For a randomized fixed scheme, there are finitely many residue
currents and full static substituted words. Intersect their
probability-one correctness and hard-cap events. A seed in that
intersection gives a deterministic fixed query set correct on all
these inputs with the same cap, and hence obeys (40.3). The
deterministic construction attains the bound. This seed argument
does not turn (40.2) into a lower bound for adaptive policies.

## 41. Exact comparison with the supported CSS label

Suppose the nontrivial supported logical-$Z$ label is
$cH[u]\in\mathbb Z/g[u]$, with
$r=g/\gcd(g,c)>1$, and $r\mid q$. These are precisely the
conditions of Proposition 30.2 and Theorems 33.1–34.1 when
the physical reply modulus is $q$. Two gains give the same label
exactly when their difference is divisible by $r$: writing
$g=d_0r,c=d_0c_0$ with $\gcd(c_0,r)=1$ reduces
$g\mid c(H-H')$ to $r\mid H-H'$. Thus recovering the label is
equivalent to recovering $H\bmod r$. In the example,
$g=q=9,c=3,r=3$.

**Proposition 41.1 (The existing CSS counts in the same query model).**
On the fixed stretched geometry of §40, the supported CSS label
has exact minimum fixed readout size

$$
C_\tau=
\begin{cases}
2m(2\tau+1),&0\le\tau<s,\\
2m(2s+1)+\nu(J),&\tau=s.
\end{cases}
\tag{41.1}
$$

For $\tau>s$ it is not recoverable. These are the label counts of
Theorem 33.1, and Theorem 34.1 gives the same numerical retained
coordinate counts in its separate mixed quantum error/erasure model.

Proof. To spell out the reduction, take a residue current difference
whose gain modulo $r$ is nonzero. Use a spanning forest of its
nonzero support and eliminate its nonforest coefficients by
fundamental circuits, as in Lemma 37.1. This expresses the difference
as a residue linear combination of simple circuits within that
support. Since $r\mid q$, reduction of coefficients to $\mathbb Z/r$
is well-defined. At least one circuit has nonzero gain modulo $r$.
Conversely every such unit circuit is an allowed difference against
zero with a different label. The label distance is therefore the
minimum of $|C\cap S|$ over nonzero-gain simple circuits, and the
static distance threshold is $2\tau+1$ by the split argument in
Lemma 40.1. This is exactly Theorem 32.1 in the present notation.

Both single-layer connectors on every row have gain $1$ up to sign,
so each needs $K=2\tau+1$ hits. This gives the lower bound $2mK$.
At $\tau=s$, these connector constraints require every horizontal
segment. The rectangle using $U,L$ and the actual endpoint
verticals has gain one and $2s$ horizontals; at least one endpoint
vertical must be queried. Thus the queried verticals form a vertex
cover, giving the second lower bound. A unit connector also proves
impossibility for $\tau>s$.

At $\tau=0$, query one segment of every $U$ and $Q$, whose replies
sum to $H\bmod r$. For $1\le\tau<s$, query respectively
$\tau,\tau+1,\tau+1,\tau$ segments of $U,P,L,Q$, without verticals.
The counts fit since $\tau+1\le s$. If a residue difference has
nonzero $T$, at least three rows are active and give at least
$3\tau\ge2\tau+1$ hits. If $T=0$ and the gain is nonzero, some
row has nonzero gain modulo $r$ and at least two nonzero paths.
For exactly two, the coefficients are opposite; nonzero row gain
forces one path in $\{U,Q\}$ and the other in $\{P,L\}$.
Their query counts sum to $2\tau+1$. Three or more paths cost at
least $3\tau+1$. Hence this set has the required label distance.
At $\tau=s$, the set of Theorem 40.2 recovers the entire current
and therefore the label. This proves both upper bounds. The finite
seed intersection from Theorem 40.2 proves the same lower bounds
for zero-error randomized fixed readouts.

The quantum statement quoted here is the already established
Theorem 34.1: its distance applies to the nontrivial supported
logical-$Z$ quotient, with the supported logical-$X$ quotient
trivial, and to Knill–Laflamme products supported on the erased
part plus at most $2\tau$ retained coordinates. The classical
full-current target and the vector $A_pi(z)$ introduce no additional
quantum recovery requirement.

**Corollary 41.2 (Exact numbers on the native stretch-four core).**
For $q=9$, nine-level qudits and the unchanged $94$-edge mask,
the exact fixed query minima are as follows.

| Static substitutions $\tau$ | Full residue current | Full modular Hodge response | Supported CSS label |
| --- | --- | --- | --- |
| $0$ | $17$ | $17$ | $10$ |
| $1$ | $32$ | $32$ | $30$ |
| $2$ | $52$ | $52$ | $50$ |
| $3$ | $72$ | $72$ | $70$ |
| $4$ | $92$ | $92$ | $92$ |

For $\tau>4$ all three targets are unrecoverable even from the full
word. For $\tau=1,2,3$ the extra cost for the full current or its
class-preserving response is exactly two queries.

Proof. Here $m=5$ and $\nu(J)=2$. The pair $\{a,b\}$ covers all
five source edges, and no single vertex does. Equations (40.2)
and (41.1) give the positive-radius entries and the CSS entry at
zero. For the full current at zero errors, the unqueried graph must
be a forest: an unqueried unit circuit would be indistinguishable
from zero. Conversely, if the unqueried graph is a forest, the
difference of two currents agreeing on the queried edges vanishes
by leaf deletion. A forest on the $78$ physical vertices has at
most $77$ edges, and a spanning tree attains this because the mask
is connected. The minimum is therefore $94-77=17$. Theorem 39.1
gives the response column, including the zero-error entry.

The gain-zero rectangles explain why the first three positive-radius
gaps do not contradict optimal CSS readout. In the CSS-achieving
set, $U,Q$ each have $\tau$ hits. Their rectangle on a single row,
with no verticals queried, has $2\tau$ hits and gain $1-1=0$.
It changes the full current and hence the modular response while
preserving the label. The analogous $P,L$ rectangle also has gain
zero. In contrast, for the full-current set the low-count pair is
$U,L$ and its missing hit is supplied by the source vertex cover.
All these witnesses use existing segments and the shared physical
verticals. No repeated probe or replicated vertical is used.

## 42. Sources, exact replay and remaining scope

The mathematical source for §§36–41 is the supplied English
`proof.txt`, SHA-256
`8c550069d624978d750c48f3d88dece6aaa73a968b2f0c00c5c446d631e01620`.
This append reorganizes its ordinary proofs without changing the
mask or the comparison targets. The canonical baseline is
[SHARED_EDGE_THETA_SMITH_READOUTS.md at the pinned Theory commit](https://github.com/the-omega-institute/trureturing-source-theories/blob/fd2b9512d8ca51461b0de77028f425d2d278c5bc/docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS.md),
whose exact blob ends in §35 and the append anchor. Its SHA-256 is
`a1e3c84bc61fc395f56a3a5b2d24a1b7b244b1fc244e44a6494c71f708f55e7c`.
The related comparison source is
[SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md at the same commit](https://github.com/the-omega-institute/trureturing-source-theories/blob/fd2b9512d8ca51461b0de77028f425d2d278c5bc/docs/develop/theory/SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md).
Its SHA-256 is
`f8a82c24760bfd2ee920f3d3aeda2f1df17e6a20bd4544916a2f64571e28172e`.

Theorem 5, Theorem 15.1 and Proposition 30.2 supply the same-complex
integral inclusion and CSS interpretation. Theorem 32.1 and
Proposition 32.2 already supply the nonzero-gain circuit distance,
its shortest-path computation and a compatible-current decoder for
fixed error radius. Theorems 33.1 and 34.1 supply the label and
mixed quantum counts. They are antecedents, not new results of this
append. Theorem 40.2 extends the full-current assertion of Theorem 2
below maximal radius; its maximal-radius vertex-cover formula
deliberately agrees with that theorem.

The weighted certificate is elementary graphical integer-flow
optimality, proved here in the precise integral fiber used by the
example. The concrete separation is the unique energy-$288$ fiber
inside a nonzero native CSS class with energy minimum nine. The
additional transfer is the explicit local prime-power response on
the actual simplicial chain complex. This is an assessment against
the cited pinned sources, not a literature-wide novelty claim.

In the comparison manuscript, Proposition 24.2 concerns compatible
lifts of flat additive characters and a different permutation lift;
it is not an obstruction to lifting graph currents or to optimizing
their integer energy. Its Theorem 24.1 concerns a one-face variant,
and Theorem 25.1 treats unchanged flat $A_5$ transport sets across
that addition and a faithful transitive product-action supplement.
Here the face list is fixed and no face is added. Those transport
statements are not a full-current Hodge-readout theorem, and the
present argument adds no permutation-cocycle stability or detector
sheet-count conclusion.

The existing `verify.py`, SHA-256
`3751632a9a126ea40c9b5a283485db9fee11d2a39a0852f682efe011ede5048e`,
is replayed by `python3 -I -B verify.py` in the companion research
directory. It reads exact local pinned Git blobs using
`GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`. Besides the Theory pin,
it checks the main manifest at
`742ddded4d3a421f428407c0f2f931f562c81429`, which records Mathlib
`56a005855ea17e0b0958f73ec801ae140b0a1679`. No Mathlib theorem or
build is used in these proofs.

The exact replay constructs the $94$-edge, $78$-vertex graph and
checks integer and mod-nine boundaries, gains, energies and the
unique directed correction of cost $72$. It enumerates all $1,566$
unoriented simple mask circuits, verifies girth nine and nonzero-class
girth nine, and finds

$$
\min_C\left(9|C|-2|\langle z_*,C\rangle|\right)=12>0.
\tag{42.1}
$$

This is finite corroboration of the strict certificate at $z_*$.
For radii one through four the displayed full-current and CSS sets
have distances respectively $3,5,7,9$ for their intended targets.
The CSS-achieving sets have all-current distances $2,4,6,9$.
The universal lower bounds, weighted certificate and modular Hodge
identities follow from the ordinary proofs above, not from sampling
these finite cases. The replay does not assemble the full ambient
Hodge matrix or reconstruct $X$ numerically; (39.1)–(39.5) use the
actual simplicial chain identity of the retained realization.

The exact adaptive hard cap for the full current or this response at
$s=4$ and $\tau=1,2,3$ remains open in this append. The fixed gap of
two does not settle it. The largest possible nearest-fiber/class
energy ratio as primes and precisions vary, and general weighted
nearest-lift bit complexity, also remain unsettled. ## 追加锚（本行以下为增补区）
## 43. Exact one-substitution adaptive current and marked-gain caps

This section continues the volume at Theory commit
`07e2d05c0af925630170bef88a56b0ec126a1d9a`. It settles the
one-substitution adaptive full-current and full modular-response case
left open in §42, on the unchanged stretch-four double triangle and
its attached trees. The sharp caps are $4m+2$ for the full current
and $4m+1$ for a nontrivial marked gain. The fixed minima in §§40–41
remain unchanged. The adaptive radii two and three remain open here.

### 43.1. Signed physical coordinates and static errors

Let $J$ be a finite simple source graph, with $m\ge1$ edges and an
arbitrary orientation. At each source vertex $v$ put $v^+,v^-$ and
one actual vertical $v^-\longrightarrow v^+$. A source edge $e:v\to w$
has four internally private directed paths: $U_e,P_e$ from $v^+$ to
$w^+$ and $L_e,Q_e$ from $v^-$ to $w^-$. Their respective lengths
are $(s,s+1,s,s+1)$ for a fixed $s\ge1$. Every segment is a distinct
physical coordinate; verticals at common endpoints are shared.
Orienting an ambient simplex differently merely changes the sign
used to normalize its reply into this convention.

Fix $R=\mathbb Z/d$, $d\ge2$. The input is an integral circulation
on this literal mask $G$, reduced modulo $d$, and extended by zero
to any fixed finite ambient edge set. A full reply word differs on at most
one physical coordinate, including vertical and ambient coordinates.
The input and word are fixed before a private seed is drawn. A policy
queries distinct physical edges and must return its target exactly.
A randomized hard cap $K$ means pointwise almost-sure correctness
and at most $K$ queries almost surely for each allowed input/word
pair; the same $K$ applies to all pairs.

Internal conservation makes a path coefficient constant after sign
normalization. With head-positive source incidence $D$, write

$$
T=U+P+L+Q,\qquad S=U+P,\qquad
DT=0,\qquad V=-DS,\qquad H=\sum_e(U_e+Q_e).
\tag{43.1}
$$

These are necessary and sufficient physical conservation equations:
the upper boundary is $DS+V$, the lower boundary is $D(T-S)-V$,
and internal path vertices have zero boundary. In particular $V_v$
is one shared physical coefficient, not a collection of row copies.
The scalar targets below are residues of $H$, not its unrecoverable
integer value from residue probes.

Every residue solution of (43.1) is an allowed integral input.
Choose a spanning forest of $J$ and eliminate each nonforest
coefficient of $T$ using its integral fundamental circuit. The
remaining forest circulation is zero by leaf deletion, over any
cyclic ring. Lift the circuit coefficients to integers, lift
$U,P,L$ arbitrarily, and set $Q=T-U-P-L$ and $V=-D(U+P)$ over
$\mathbb Z$. Thus no saturation or field assumption is implicit.

### 43.2. Full-current recovery and its causal converse

**Theorem 43.1 (Sharp one-substitution full-current cap).** In the
model of §43.1, for every $s\ge1$ and $d\ge2$, the exact adaptive
hard cap for the full residue circulation is

$$
\mathcal A_{\mathrm{cur},1}(J,s,d)=4m+2.
\tag{43.2}
$$

A deterministic policy attains it. The lower bound also holds for
zero-error randomized policies with the hard-cap convention above.

Proof. First read one segment of every $U,P,L,Q$ path, for $4m$
queries. Write their normalized reports as $a_U,a_P,a_L,a_Q$, set
$F=a_U+a_P+a_L+a_Q$, and compute $b=DF$ in $R$.

If $b=0$, all these reports are honest. Indeed, a nonzero discrepancy
$\eta$ on a single initially queried path in row $e$ would give
$b=\eta D_e\ne0$: $D_e$ has two distinct endpoints and unit entries
$-1,1$. An error at an unqueried segment, vertical or ambient edge
does not affect this argument. Return the reported coefficients on
all their path segments and the verticals $-D(a_U+a_P)$.

If $b\ne0$, the unique erroneous initial coordinate lies on a row
$e$, with $b=\eta D_e$ and $\eta\ne0$. The two support vertices
identify $e$ by simplicity of $J$, including in characteristic two.
Either incidence entry determines $\eta$ by a sign. All initial
reports outside $e$ are honest, and the single replacement has been
spent, so every subsequent probe is truthful. We know

$$
T_e=F_e-\eta.
\tag{43.3}
$$

Choose an endpoint $v$ of $e$ and compute the known outside upper
incidence $O_v=\sum_{f\ne e}D_{vf}(a_{U,f}+a_{P,f})$. Query its
single actual vertical. Equation (43.1) gives

$$
S_e=-D_{ve}(V_v+O_v).
\tag{43.4}
$$

This uses $D_{ve}^2=1$, with no division by $\eta$. Every other
incident row, including both detours and any attached trees, is
included in $O_v$. Comparing $a_{U,e}+a_{P,e}$ with $S_e$ now
identifies the affected layer: its difference is $\eta$ for an
upper-path error and zero for a lower-path error. These are distinct.

In the upper case read a fresh segment of $P_e$, set $P_e$ to that
truthful reply and $U_e=S_e-P_e$. Keep the honest lower reports.
In the lower case read a fresh segment of $Q_e$, set $Q_e$ to that
reply and $L_e=T_e-S_e-Q_e$. Keep the honest upper reports.
Both $P_e,Q_e$ have at least two segments, even when $s=1$.
Recompute all verticals from (43.1). This uses exactly two more
distinct probes in the exceptional branch and returns the full word.
The arithmetic uses a linear number of ring operations and polynomial
bit complexity in the graph description and $\log d$. Nonunit
discrepancies such as $3,6$ modulo nine require no special branch.

For necessity, fix a deterministic correct policy and follow its
all-zero transcript. On every row consider the six two-path circuits:
the upper connector $U-P$, the lower connector $L-Q$, and the four
upper/lower pairs closed by the two actual endpoint verticals.
For any two distinct row paths $j,k$, the corresponding circuit
$C_{jk}$ has coefficients $+1$ on $j$, $-1$ on $k$, zero on other
paths, and $V=-DS$. These are integral signed simple circuits.
Other incident rows have coefficient zero even at shared vertices.

Before stopping on the zero transcript the policy must hit each
of these circuits in at least two physical coordinates: with at most
one hit the circuit and zero both fit the replies within one error
and have different current targets. Let $B$ be the first query at
which all these two-hit obligations hold. The $2m$ single-layer
connectors have pairwise disjoint horizontal supports. Each needs
two hits, so $B\ge4m$.

Suppose first that $B\ge4m+1$. Choose a circuit receiving its second
hit at $B$. Keep replies zero through $B-1$, then answer its signed
unit coefficient at the pending $B$-th coordinate. Zero fits with
one discrepancy at $B$, and that circuit fits with one discrepancy
at its sole earlier hit. The targets differ. Thus the policy must
continue beyond $B$, forcing at least $4m+2$ queries on some input.

It remains to rule out cap $4m+1$ if $B=4m$. Then all $B$ queries
are horizontal, each layer connector has exactly two hits, and no
vertical was queried. Let $(u,p,l,q)$ be the four path-hit counts
on one row. The six circuit obligations imply

$$
u+p=l+q=2,\qquad u+l,u+q,p+l,p+q\ge2.
\tag{43.5}
$$

Taking the least count in each layer gives
$\min(u,p)+\min(l,q)\ge2$, while each minimum is at most one.
Hence all four counts are one. Exactly one segment of every path
has been read by query $B$.

Let $j$ be the path on row $e$ receiving the pending $B$-th query.
Answer $+1$ in its path orientation, with all earlier replies zero.
There are four distinct compatible currents: zero and the three
$C_{jk}$, one for each other path $k$ of row $e$. Zero uses its
one discrepancy at $B$; $C_{jk}$ uses its one discrepancy at the
already queried segment of $k$. They remain distinct for every
$d\ge2$. No one additional physical query separates them:

- On a fresh segment of $j$, all three circuits answer $+1$.
- On another row-$e$ path $k$, zero and the other two circuits
  answer zero.
- On an endpoint vertical, zero and the same-layer connector
  answer zero; the two cross-layer circuits share the other answer.
- Every other physical or ambient coordinate is zero on all four.

Choose a shared answer in each case. At least two distinct targets
then fit through query $4m+1$, and this extra answer adds no
discrepancy for either. A path without a fresh segment simply
offers no such query. This excludes every available last query.

The converse uses static whole words. For each surviving candidate,
assign the displayed replies on the distinct queried coordinates and
its honest values everywhere else. The resulting full word differs
from that candidate on at most one coordinate. With the deterministic
policy it produces exactly the constructed causal transcript.
Constructing witnesses from a decision tree is therefore valid
without an adversary replacing values during execution.

For a randomized policy, the fixed finite ambient edge set and finite
ring give only finitely many residue-current/full-word pairs. Choose
one integral representative for each residue current. Intersect their
probability-one correctness and cap events. A seed in this finite
intersection defines a deterministic policy correct on every pair
with the same cap, and hence obeying the proved lower bound. This
argument fixes universal correctness of a seed; it does not allow
the actual input or corruption to depend on the private seed. QED.

### 43.3. The exact marked-gain comparison

**Theorem 43.2 (Sharp marked-gain cap).** For $s\ge3$, each of
$H\bmod d$, $H\bmod r$ for $1<r\mid d$, and their zero tests has
exact one-substitution adaptive hard cap $4m+1$. The same holds
for a supported label $cH[u]\in\mathbb Z/g[u]$ when
$r=g/\gcd(g,c)>1$ and $r\mid d$. Zero-error randomization does
not lower these caps.

Proof. Read two distinct segments on every $U$ and $Q$, for $4m$
queries. If each pair agrees, its common value is honest: corrupting
both would require two replacements. Otherwise there is exactly one
disagreeing pair. Read a third segment of that path; its reply is
truthful since the disagreement has already spent the sole error.
All other target paths were honest. Summing recovers $H\bmod d$
within $4m+1$ queries, and reduction gives the other outputs.
The third segment exists since $U$ has length at least three and
$Q$ has length at least four.

For necessity use the four unit-gain circuits $U-P,L-Q,U-L,P-Q$
on every row, including the actual endpoint verticals for the latter
two. Each has gain $\pm1$, so changes every stated target from
zero. On the zero transcript each must receive at least two hits.
The disjoint layer connectors force their completion time $B\ge4m$.
At the pending last required hit, reply with the completing circuit's
signed unit value, leaving previous replies zero. Zero and that
circuit then each fit with one discrepancy and have different gains
and zero status. A further query is necessary, giving $4m+1$.
The static completion and finite-seed arguments from Theorem 43.1
apply verbatim. Finally $c(H-H')=0$ modulo $g$ holds exactly when
$H-H'=0$ modulo $r$, proving the label assertion. QED.

### 43.4. The actual shared-edge double triangle

**Corollary 43.3 (Twenty-two versus twenty-one on the native mask).**
Take the five source edges, oriented along their $a$-to-$b$ branches,

$$
ab,\quad ac,\quad cb,\quad ad,\quad db,
\qquad s=4.
\tag{43.6}
$$

The literal physical graph has $94$ edges, $78$ vertices and cycle
rank $17$. Its exact one-substitution adaptive caps are $22$ for
the full current and $21$ for every nontrivial marked gain covered
by Theorem 43.2. The joint task of recovering current and label has
cap $22$. With $b$ attached rooted-tree source edges the respective
caps are $22+4b$ and $21+4b$. The fixed full-current and nontrivial
label minima at this stretch remain $6m+\nu(J)$ and $6m$.

Proof. There are $18$ horizontal segments per source edge and one
vertical per source vertex, giving $5\cdot18+4=94$ edges. The four
paths contribute $14$ internal vertices per row, giving
$2\cdot4+5\cdot14=78$ vertices. The mask is connected, so its
rank is $94-78+1=17$. Its source totals have the actual shared-edge
form $(-x-y,x,x,y,y)$ in the order (43.6), and zero totals on
attached trees. No two disjoint triangles replace this geometry.
Theorems 43.1–43.2 give the adaptive counts with $m=5+b$.
The full current determines its label, proving the joint count.
Theorems 40.2 and 33.1 give the fixed counts with radius one.
On the bare source, $\{a,b\}$ is a vertex cover and no singleton
is, so these fixed counts are $32$ and $30$. QED.

The one-query difference compares the optimal tasks. It does not
claim that every optimal $21$-query scalar policy extends to a
current policy by just one more query. The policy in Theorem 43.1
instead exploits one actual endpoint vertical after detecting the
erroneous row, subtracting all other incident rows as in (43.4).

### 43.5. Transfer on the retained simplicial complex

**Proposition 43.4 (Same-complex modular response and CSS labels).**
For a prime $p$ and $k,a\ge1$, keep exactly the scalar mixed-relator
realization $X$ of Theorem 5,
Theorem 15.1 and Proposition 30.2: the mask, off-mask survivor,
digit-stage word discs, graph cylinder and actual oriented simplices.
In the prime-power specialization,

$$
H_1(X;\mathbb Z)=\mathbb Z/(p^k)[u],\qquad
i_*[z]=p^{k-1}H(z)[u].
\tag{43.7}
$$

For physical replies modulo $p^k$, the full modular Hodge response
of §39 has exact one-substitution adaptive cap $4m+2$. On the same
$X$ with $p^a$-level edge qudits, the codespace dimension is
$p^{\min(k,a)}$. The supported logical-$X$ quotient is trivial,
and the supported logical-$Z$ label is
$p^{k-1}H[u]\in\mathbb Z/p^{\min(k,a)}[u]$. Its classical
adaptive readout cap is zero if $a<k$, and $4m+1$ if $a\ge k$
and $s\ge3$. The entire mask erasure is correctable exactly when
$a<k$.

Proof. Let $B_1,B_2$ be the unchanged integer simplicial boundaries.
On all actual ambient edges put

$$
\Delta_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T},\qquad
A_p=I+p\Delta_1,\qquad
A_p^{-1}=\sum_{j=0}^{k-1}(-p\Delta_1)^j
\quad\text{over }\mathbb Z/p^k.
\tag{43.8}
$$

The geometric-series identity proves invertibility, including $p=2$
and $k=1$. For a cycle $x=i(z)$, the actual chain identity
$B_1B_2=0$ gives

$$
A_px-x=B_2(pB_2^{\mathsf T}x),\qquad [A_px]=[x].
\tag{43.9}
$$

The forward operator couples only edges sharing a vertex or triangle;
its inverse has adjacency radius at most $k-1$, as in Theorem 39.1.
Given the current, compute the full ambient response $A_pi(z)$;
given that full response, apply (43.8) and restrict to the mask.
These inverse postprocessings use no probes and preserve every
transcript and seed. Theorem 43.1 therefore gives the exact response
cap. Probes still read physical input edges, not response entries.

For the CSS statements apply Proposition 30.2 on these same boundary
maps with $n=p^k,c=p^{k-1},q=p^a$. Universal coefficients give
$H_1(X;\mathbb Z/p^a)=\mathbb Z/p^{\min(k,a)}[u]$, since
$H_0(X;\mathbb Z)$ is free. Stabilizer character counting gives
the stated dimension. A mask-supported $Z$ centralizer is a graph
cycle, lifts integrally, and has the class (43.7); a unit-gain
connector realizes its generator. A mask-supported $X$ centralizer
is a cocycle vanishing on the off-mask generator $u$, so its class
in $\operatorname{Hom}(H_1(X;\mathbb Z),\mathbb Z/p^a)$ is zero
and it is an ambient coboundary. Thus both supported quotients
vanish exactly when $p^{\min(k,a)}$ divides $p^{k-1}$, namely
$a<k$. The Pauli scalar-compression criterion then gives precisely
the whole-mask erasure assertion. If $a\ge k$, the supported label
has order $p$, and recovering it is equivalent to $H\bmod p$.
Theorem 43.2 gives $4m+1$ with replies modulo $p^k$; if $a<k$
the label is identically zero. QED.

For example the unchanged $94$-edge mask at $p=3,k=2$ has adaptive
current and full-response cap $22$ modulo nine. Its nine-level
supported label has cap $21$, while its three-level supported label
is zero and needs no probes. The separate quantum mixed-error/erasure
model of Theorem 34.1 retains a fixed minimum of $30$ qudits for
one unknown arbitrary retained-qudit error when the supported label
is nontrivial. Adaptive classical residue queries do not establish
a $21$- or $22$-qudit quantum recovery channel.

There is a direct obstruction to replacing the full current by its
class: zero and $C_{UQ}$ on row $ab$ have the same $H=0$, hence
the same class, but different residue currents and, by (43.8),
different full modular responses. Their forced endpoint verticals
are included. Keeping the pinned flat $A_5$ connection, frames and
conductances fixed keeps its transport and connection-heat data
fixed across these current inputs. The mixed-word holonomies and
surjective $A_5$ factor from Theorem 5 persist on the same $X$;
no new face, check, independent vertical or permutation display is
introduced. The response here is a full modular vector, not a scalar
real heat return or an ambient harmonic projection.

### 43.6. Sources, exact replay and scope

The source is the supplied research packet
`fixed-mass-petz-wu-20261209/smith/runner/ad629a6e72c89d6d7e34b88e/attempt-1`.
Its `proof.txt` has SHA-256
`8a6ed16140b838532884d95348d46884ed7701b9118a014756be5433b5fabef2`.
The pinned volume was checked against the exact local Git blob at
`07e2d05c0af925630170bef88a56b0ec126a1d9a`; its SHA-256 is
`fe067aa9cac42c86f2c3ba5a48a1709b2c193fb856307d3c69f2b09ab21dc5b9`.
Theorems 43.1–43.2 are the new ordinary-proof conclusions relative
to that pin. The physical equations, integral lifts, marked inclusion,
CSS support calculation, modular response and fixed counts are
repo-derived antecedents cited above; no literature-wide priority
claim is made.

The packet's existing `replay.py`, SHA-256
`c673102c321c65a54f61a652104921117600830be264062a2ffd22169af9324a`,
was rerun with isolated Python and bytecode disabled. Its sole final
receipt write was intercepted and verified in memory against the
existing `replay-results.json`, SHA-256
`af2614932f927b539eb1f68b8558b88fb3eefdb9a35aff51f787c639954d0056`;
the source attempt was not modified. It passed $19\,725$ full-current
policy transcripts, including translated nonzero integral inputs,
characteristic two and nonunit discrepancies, and $6\,000$ checks
of the four-candidate branch against the next physical query.
The native maximum was $22$ distinct input-edge probes. Marked-gain
policy checks were also included at stretches with three fresh copies.

That replay additionally constructs one explicit $p=3,k=2$ member
of the pinned mixed-relator construction: $2\,303$ vertices,
$7\,930$ edges and $5\,628$ triangles, with the same $94$-edge
bottom mask. Its $20$-generator presentation has determinant nine,
rank nineteen modulo three, and Smith factors nineteen units and
nine. It verifies all $5\,628$ face holonomies, generated group
order $60$, and exact modular-response inverses on three witness
currents. This generated instance is not claimed byte-identical
to an earlier archived face list; the proofs and transfers above
apply to the retained pinned $X$ without reconstructing or changing
its simplices. The replay's presentation/relative-homology argument
does not claim a numerical Smith reduction of a full ambient matrix.

This is an append-only mathematical write-up using the pinned
`theory-volume-template` skill and the supplied proof/replay, with
no delegated or independent review, Lean/kernel compilation, build,
worktree creation, repository write or publication. Universal inputs,
cyclic moduli, static-word converses and randomized lower bounds are
covered by the proofs, not inferred from the finite replay. No new
adaptive radius-two/three cap, real-heat class decoder or quantum
adaptive-recovery theorem is asserted.

## 追加锚（本行以下为增补区）
