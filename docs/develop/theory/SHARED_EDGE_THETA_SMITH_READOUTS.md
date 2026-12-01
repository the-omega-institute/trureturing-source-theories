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
