# Transverse-switch monotone flat propagation and signed comparison obstruction

## Scope
Follow-up to merged source-theories #1715 ordered flat-packet dominance, exact positive local flat classification and protected OriginalCosineDeterminantInterface.lean blob5313a9497d36d1cd06d045384b201594656a0f55, prior #1409 saturation, Feng–Lin Thm3.6 positive generalized minimum. New operation changes actual transverse arrangement without coordinatewise decrease, and yields a signed comparison obstruction independent of total owner-order enumeration. Exact six-cell min6 example is excluded by new switches but NOT by #1715 dominance alone; it **is already covered by the previous equitable shape theorem** and is accordingly a methods-strength witness, not a newly solved carrier across all known project criteria. No general CFMP or new valence threshold claim.

## 1. Exact local transverse switch
In the physical original six-cosh frame (01,02,03,23,13,12), write (r,a,b,o,c,d), each >1. Previous actual denominator formulas D1=r²+a²+d²+2rad−1, D2=r²+b²+c²+2rbc−1 positive, N=ab+cd+r(ac+bd)−(r²−1)o. The selected flat packet opposite r,o occurs exactly when S=N+√(D1D2)≤0, including equality. The generalized positive angle classification gives π at both selected slots and zero otherwise.

Consider swapping either a↔d OR b↔c, keeping the other four coordinates fixed. These are not generally induced by tetrahedral vertex permutation; they are comparisons of two genuinely different six-cosh packets. Each switch leaves D1,D2 individually unchanged, and interchanges the two transverse sums ab+cd and ac+bd. Thus
```
N_new−N_old=(r−1)[(ab+cd)−(ac+bd)]
            =(r−1)(a−d)(b−c).
```
Since r>1, if (a−d)(b−c)≤0 then S_new≤S_old. Consequently a selected flat packet remains selected flat after either such switch. If strict sign, S decreases strictly; if equality, identical raw target, still valid. Compare actual positive coshes throughout, not a fictitious relabeling of true carrier cells; local algebra allows any positive six-tuple and any intermediate packet independent of global gluing. Reframe by a true vertex permutation preserving selected opposite pair as a set (possibly exchanging r,o), and iterate. The only new operation is the stated switch; prior coordinatewise monotonicity can be interleaved with these actual local implications.

## 2. Finite comparison theorem without additional geometric assumptions
Fix finite actual owner list and an arbitrary total order of its labels weakly respecting the unknown cosh values (ties broken arbitrarily). Encode every actual local frame by its six owner ranks. Since actual values obey the weak order, the sign condition for a switch follows whenever (rank(a)−rank(d))(rank(b)−rank(c))≤0. Even with ties in actual values this inference is safe.

For a selected packet of a given actual cell, take all its true selected-pair frames. Close under the switch and true selected-pair reframes; then compare the generated rank tuples to a prospective target actual cell/frame by the earlier coordinatewise monotonicity (both selected coordinates may increase, all four transverse coordinates may decrease). This adds necessary directed flat implications. In the most general version, allow coordinatewise changes among finite owner ranks at ANY step, not only last. With d owner ranks, closure lives in at most d^6 six-tuples (finite); there is no assumption that intermediate tuples are actual cells. Every edge of this finite closure preserves the selected flat condition by the local theorem or #1715 coordinatewise monotonicity. Therefore any reached actual target frame is forced flat at its selected pair.

Apply the exact prior #1715 state conditions: one ordinary/flat-pair choice for each actual cell, no locally pruned pair, all directed implications respected, actual selected π count k_e≤2, saturated k_e=2 forces every incident cell flat, and every nonempty flat state's some k_e=1 by strict-allocation owner saturation. If every owner order excludes every nonempty state, the actual generalized positive fullturn minimizer is ordinary, unique by convexity/ordinary Hessian. This proof is independent of how the finite closure and state tests are enumerated. The witness below uses only switch-before-dominance, strictly weaker than the full interleaved variant; no unmeasured stronger replay claim.

## 3. Signed comparison obstruction, independent of full owner-order enumeration
Let a proposed flat state contain source flat X, but its prospective target Y is NOT flat with the indicated selected pair (ordinary or different selected pair). Suppose true selected-pair frames of X and Y have identical actual owner IDs at unchanged slots and differ by one of the two transverse switches above. Then necessarily
```
(cosh l_a−cosh l_d)(cosh l_b−cosh l_c)>0.
```
Indeed if nonpositive, the switch forces the excluded selected packet at Y. All comparisons strict. If either comparison uses identical owner labels, the state is immediately impossible. Otherwise assign a formal sign to each unordered distinct owner pair, taking orientation by a fixed reference ordering of owner IDs. The above equation says two oriented comparison signs agree; expressed in canonical orientation it is a parity constraint σ_i σ_j=±1, with the right side determined only by whether each displayed ordered owner pair matches canonical orientation or is reversed. Use ALL actual source-flat/target-not-selected switch pairs, retaining references to frames. A cycle of these signed constraints whose product of right sides is −1 forbids the state, independent of every total-order enumeration or any choice of cosh values: multiplying along cycle, left side is 1. This includes a contradictory self-loop. Conversely the parity graph alone is feasible iff all signed cycles positive, by choosing root sign in each component and propagating. Even then signs may violate transitivity of real lengths or additional metric inequalities, so feasibility of this necessary graph is NOT a sufficient realization.

A complementary order-free strict linear constraint follows at every selected flat: N≤−√(D1D2)<0 yields ro>ac+bd, hence
```
(log cosh l_r)+(log cosh l_o)−(log cosh l_a)−(log cosh l_c)>0,
(log cosh l_r)+(log cosh l_o)−(log cosh l_b)−(log cosh l_d)>0.
```
Let v be the two corresponding signed actual-owner coefficient rows per selected cell (multiplicity counted). Any nonzero nonnegative rational combination of these v equal to zero is an exact contradiction by summing their strict dot inequalities. In particular any directed cycle of selected to transverse opposite-owner multiset products is impossible. This is the standard strict homogeneous linear alternative applied to actual local flat inequalities, not a theorem that absence of such cycles suffices for metric realization. The full signed-row conic condition is stronger than directed cycle detection alone, because cancellation can occur between different owner multisets. These two order-free necessary certificates complement #1715's rank-order comparisons and may be used before enumerating orders; they do not replace geometry or claim full sufficient closure for arbitrary carriers.

## 4. Explicit six-cell min6 witness separating old and switch dominance
Literal face pair records (t,f;s,g;p):
```
[3,0,2,1,[1,2,3,0]]
[1,1,0,1,[0,1,3,2]]
[0,3,5,0,[1,2,3,0]]
[0,2,4,2,[0,3,2,1]]
[4,1,1,0,[3,0,1,2]]
[1,3,2,3,[2,1,0,3]]
[5,2,5,3,[2,0,3,1]]
[0,0,4,3,[3,2,0,1]]
[2,2,3,2,[1,0,2,3]]
[4,0,3,3,[3,1,2,0]]
[2,0,5,1,[1,3,0,2]]
[1,2,3,1,[2,3,1,0]]
```
All 24 faces matched exactly once, p(f)=g and all p odd, dual graph connected. Signed ordered-end quotient unreversed and endpoint adjacency degree two ensures circular stars; the 24 corner triangles have one connected orientable link, 36 sides and six vertices, Euler characteristic −6, genus4. Actual owner rows:
```
0 1 0 0 1 2
0 0 1 0 2 1
1 0 0 1 2 0
1 1 2 0 0 1
0 2 0 1 1 1
1 1 0 2 1 0
```
Degrees(15,15,6). Equal-share strict allocation 2π/degree has max local vertex sum18π/30=3π/5. All data actual finite carrier.

Exact earlier order-dominance test on this carrier has ONE nonempty feasible state in its necessary relaxation, over all six owner orders: order 0<1<2, only cell5 (zero-based) flat at opposite slots0,3, selecting actual owners1,2. All other cells ordinary and k=(0,1,1). No claim that this state is real geometry. Exact new switch condition excludes it, very directly: choose true vertex frame of the cell5 packet yielding actual row
```
(r,a,b,o,c,d) = (2,1,0,1,1,0).
```
The proposed order yields weak actual sign (a−d)(b−c)≤0, strict as rank comparison (actual equality still valid). Switch a↔d gives
```
(2,0,0,1,1,1).
```
This is EXACTLY a true frame of cell3 opposite packet2 (slots2,5) and of cell4 opposite packet1 (slots1,4), computed by actual vertex permutations. Both packets must therefore be flat, each selects owners1,2. Three distinct actual tetrahedra would contribute three π occurrences to each of those owners, violating 2π full-turn. In particular contradiction already when using just one switch and no coordinatewise change. All other old models absent. Exact new criterion supplies ordinary metric here. Note again that this carrier is already equitable with owner block {0,1} and singleton {2}, so it demonstrates strictly stronger order-transport logic, not a new carrier beyond the union of all previous sufficient criteria.

## Replay and limits
Companion `dec31-cfmp-transverse-switch-dominance-replay.js`, independent finite geometry and combinatorial certificate: verified all face/edge-end incidence, owner rows, strict angle allocation, six total owner orders, exactly one old and zero switch-dominance model, explicit true vertex frames and exact single switch over-cap. Hosted actual PASS. An exploratory read-only scan of distinct-degree candidates found no additional non-equitable witness for switch-before-dominance; no claim of absence or exhaustiveness beyond actual explicit example. General interleaved closure and order-free signed comparison/log-conic obstructions proved above, not computationally classified for all carriers. No native compilation or global CFMP assertion.
