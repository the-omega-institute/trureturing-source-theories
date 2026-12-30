# Anisotropic double-low sheet families: exact length and volume asymptotics with persistent degree-six edges

Prospective statement recorded before full proof in parent message. Actual library first: the independently reviewed adjacent double-low guard 16-cell base and its full above-fullturn independent cone target theorem (same day manuscript); positive ordinary rigidity/existence and Schläfli/covolume are Luo–Yang as cited there. Primary comparison Feng–Lin–Wu, *The sharp valence bound for geometric ideal triangulations*, arXiv:2612.24869, https://arxiv.org/pdf/2612.24869, Theorems1.3–1.4 and §9 (all minimum valences tending to infinity); their regular limit and covolume at all zero lengths §9 p37 are used. Our actual family has 2n edges of valence SIX, with nonzero finite limiting lengths, while only two high valences diverge. This is a different partial singular limit and does not assert new unrestricted CFMP or world priority.

We prove an all-n literal closed oriented carrier family with 16n tetrahedra, degree sequence (48n,36n,6 repeated2n), one closed orientable vertex link χ=4−28n, ordinary fullturn hyperideal metric, and two distinct high labels e_0,e_1, all lows identical metric lengths. As n→∞:
 l_0=π/(23n)+O(n^(−3)),
 l_1=4π/(69n)+O(n^(−3)),
 cosh l_low=2+2π²/(1587n²)+O(n^(−4)),
 l_low=arcosh 2 +2π²/(1587 sqrt(3)n²)+O(n^(−4)).
In fact all high lengths have convergent odd real analytic expansions in 1/n near0, all low coshes converge through an even real analytic expansion, and volume
 Vol(M_n)=n V_0−7π²/(138n)+O(n^(−3)),
 V_0=16 v_8−6 ∫_0^(π/3) arcosh(sec β) dβ,
 where v_8 is the regular ideal octahedron volume. Equivalently with Lobachevsky Λ(t)=−∫_0^t log(2 sin s) ds,
 V_0=104Λ(π/4)+12[Λ(π/12)+Λ(5π/12)].
The full convergent even expansion of the base cone volume gives corresponding odd inverse-n corrections to this family. These are geometric statements for actual metric carriers, not synthetic length assignments.

## 1. Actual cyclic sheet topology

Use the verified 16-cell base of adjacent-double-low proof §5. Physical slots (01,02,03,23,13,12). Literal rows and record list (zero-based) reproduced:
```
[0,0,1,1,1,0]
[0,0,1,1,1,0]
[0,0,1,1,1,0]
[0,0,1,1,1,0]
[1,1,0,0,0,1]
[1,1,0,0,0,1]
[1,1,0,0,0,1]
[1,1,0,0,0,1]
[0,1,1,0,1,0]
[0,1,1,0,1,0]
[2,3,0,0,0,1]
[2,3,0,0,0,1]
[2,3,0,0,0,1]
[2,1,0,0,0,3]
[2,1,0,0,0,3]
[2,1,0,0,0,3]
```
Face records (tet,face,tet,face,p):
```
[7,3,6,3,[0,2,1,3]]
[5,3,4,3,[0,2,1,3]]
[15,3,10,3,[1,0,2,3]]
[14,3,12,3,[1,0,2,3]]
[13,3,11,3,[1,0,2,3]]
[9,2,0,0,[2,1,0,3]]
[9,1,2,0,[3,0,1,2]]
[8,2,3,0,[2,1,0,3]]
[8,1,2,1,[3,1,2,0]]
[3,2,1,1,[0,2,1,3]]
[3,1,0,1,[2,1,0,3]]
[2,2,1,2,[1,0,2,3]]
[1,0,0,2,[2,1,0,3]]
[3,3,2,3,[1,0,2,3]]
[1,3,0,3,[0,2,1,3]]
[15,1,6,0,[1,0,2,3]]
[14,1,11,0,[1,0,2,3]]
[13,1,7,1,[2,1,0,3]]
[12,0,8,0,[0,1,3,2]]
[10,0,4,0,[0,2,1,3]]
[9,3,4,2,[1,3,0,2]]
[9,0,4,1,[1,2,3,0]]
[8,3,5,0,[2,3,1,0]]
[7,2,5,1,[0,2,1,3]]
[7,0,6,2,[2,1,0,3]]
[6,1,5,2,[0,2,1,3]]
[15,0,13,0,[0,2,1,3]]
[14,0,10,1,[1,0,2,3]]
[12,1,11,1,[2,1,0,3]]
[15,2,14,2,[1,0,2,3]]
[13,2,12,2,[1,0,2,3]]
[11,2,10,2,[1,0,2,3]]
```
Take n sheets of these arrays, cyclic coordinate s mod n. In ONLY face-records1 and7 place the target in s+1; all other records link equal s. All original maps odd and label preservation unchanged. Each literal edge slot has exactly two face crossing incidences, so its actual owner circuit is degree-two connected cycle. In the base edge-circuit traversal (actual signed record occurrence, and same directed endpoint traversal), the signed incidence totals on records1,7 are respectively:
 high0 (0,+1), high1 (+1,0), low2 (0,0), low3 (0,0).
They are checked by traversing each actual edge slot circuit from a literal occurrence to return, including opposite signs on reverse crossings, not inferred from face-label multiplicities. Base cycle lengths48,36,6,6, each endpoint traversal has the same signed totals and exact cycle length, two distinct base endpoint circles. Thus high circle monodromy +1 on sheet labels, one full n-fold cycle for each high; each low monodromy identity, n separate degree-six circles of its nominal type. All unreversed actual edges remain unreversed because original directed endpoint circuits already return to the same endpoint; their voltage lifts have same wind and degree.

Connected corner/link proof for all n: the base corners one connected component. At a corner on high0 endpoint, its base directed endpoint circuit follows actual face corner identifications and winds +1, hence connects that corner to all its sheet copies by iterating. Any base corner is reached by a corner graph path, whose lift maps fiber sheets bijectively (each traversed face translates sheet coordinate). Therefore all lifted corners connected. Connected dual follows, since the corner path crosses only mapped faces. Truncation links closed orientable surfaces by odd face maps and circular edge-end sectors (unreversed). There is one link, Euler 2(2+2n)−2(16n)=4−28n. Actual degrees are as stated. This is a branched cycle/ideal face lift, NOT asserted unbranched manifold cover of base (the high degrees change).

## 2. Ordinary metric from actual base cone system

For continuous parameter 0<u≤1 use the actual base with high cone targets 2πu for each high, low targets 2π for each low. All satisfy the strict independent allocation theorem on that actual base (indeed full positive box to 2π+1/500). Each has unique ordinary metric. At u=1/n assigning these base lengths to the sheet lift gives every high cone angle n·2π/n=2π (entire n-wound owner circle), and each low degree-six cone angle 2π unchanged. Every tetrahedron is the same genuine base tetra lifted, and face lengths respect actual maps, so this is unique genuine fullturn metric on the new carrier. No topological covering metric theorem invoked.

Write high coshes x0,x1, lows z2,z3. The six low-containing base cells each contain exactly the same two adjacent low labels, with high0 on the edge from the shared low endpoint to the fourth vertex and on the two edges opposite these lows, and high1 on the edge between the other low endpoints. Indeed their two printed rows differ by actual swapping vertices0,1; low2/3 symmetry inside each such cell is vertex swap of the two distal low endpoints, preserving both high label sets. Therefore swapping low2 and low3 length values leaves the entire base actual high angle sums unchanged and interchanges the two low sums (local angle values permuted by those tetrahedral vertex maps; no assumption face-map automorphism). Since both targets equal, uniqueness of ordinary metric forces z2=z3=z. All six occurrences of either low have equal angle, hence angle exactlyπ/3. This applies also for any common positive low target τ≤2π, with angle τ/6, since high and low cone targets still in same strict box. Thus all sheet low owners have identical length in lifted fullturn solution.

As u↓0 high coshes x_h=1+O(u²). Indeed four same-partner high triangle grafts provide twelve angle contributions, each angle strictly larger than arccos sqrt((x_h+1)/(4x_h−2)) from #1852. Their sum bounded by 2πu, so
 3(x_h−1)/(4x_h−2) < sin²(πu/6) = O(u²).
The uniform high cap from guard theorem gives x_h bounded, proving x_h−1=O(u²), l_h=O(u). All lows have coshes≤3 uniformly. It is critical this argument uses actual triangle witnesses and holds independently of every low partner and its target.

## 3. Exact low equation, convergence and derivative

At low target edge in nominal row (z,z,x0,x0,x0,x1), the exact raw cosine simplifies to
 cos(α_low)=x0 sqrt((z+1)(x1+1))/sqrt((2z²+x1−1)(z−1+2x0²)).
Indeed take target r=z, opposite o=x0, transverses a=z,b=x0,c=x0,d=x1. Actual numerator x0(z+1)(x1+1); denominator factors (x1+1)(2z²+x1−1) and (z+1)(z−1+2x0²). All factors positive. As x0,x1→1, raw tends1/z uniformly over compact z∈[1,3]. Fullturn low angleπ/3 forces every subsequential z→2, so z→2. Explicit exact squared equation at π/3 is
 F(z,x0,x1)=(2z²+x1−1)(z−1+2x0²)−4x0²(z+1)(x1+1)=0.
At (2,1,1), F=0 and exact partials F_z=24, F_x0=−16, F_x1=−9. Analytic implicit-function theorem therefore gives unique z as real analytic function near (x0,x1)=(1,1) with
 z=2+(2/3)(x0−1)+(3/8)(x1−1)+O((|x0−1|+|x1−1|)²).
Previous actual convergence puts every small-u metric on this branch. For a common variable low target τ∈(0,2π], same reasoning gives z→sec(τ/6) pointwise as u→0 (positive cosine). Also if τ→0 jointly with u→0 then z→1 directly from compactness and the raw equation.

## 4. Actual anisotropic local angle linearization and analytic system

At any high target r=cosh l_h near1, independent surrounding coshes a,b,c,d,o near their limiting values (1 for high,2 for low), actual raw f(r) equals1 at r=1 identically, because N0=(a+d)(b+c), D10=(a+d)^2,D20=(b+c)^2. Its negative derivative at1 is
 S(a,b,o,c,d)=(1+ad)/(a+d)^2+(1+bc)/(b+c)^2−(ac+bd−2o)/[(a+d)(b+c)].
This follows by differentiation of actual raw numerator and both denominator factors. At every high slot of our base S>0, exactly:
- all-high cells: S=1 (every slot);
- low-containing cells: high0 factor sqrt(S)=1 at each edge opposite a low, sqrt(S)=2/3 at the edge from common low endpoint to fourth vertex; high1 factor sqrt(S)=3/4 at the edge between the two other low endpoints.
These rational factors follow by substituting high coshes1 and low coshes2 into formula (exact replay uses each actual printed row and each target vertex permutation). There are 30 all-high occurrences of each high (ten all-high cells with three each); six low cells contribute respectively two factors1 and one2/3 to high0, one3/4 to high1. Thus sum factors exactly S0=46, S1=69/2 (distinct from valences48,36).

Analytic justification at this zero-length boundary: raw f analytic around r=1 and neighboring bounded coshes because denominators nonzero; 1−f=(r−1) times an analytic function with strictly positive limiting S. With r=cosh l_h, write 1−f=(l_h²/2) times a positive analytic function of l0²,l1² after substituting analytic z of §3. Thus α=2 arcsin sqrt((1−f)/2) equals l_h times a real analytic function of l0²,l1² on positive l_h branch, extending odd in own signed l_h. Leading factor sqrt(S), explicit above. Sum actual high angles in base to form analytic map F_h(l0,l1). It vanishes at0 and has diagonal Jacobian diag(46,69/2) there (each angle leading only its own high variable). Hence analytic IFT gives unique small solution F_0=F_1=2πu near0. Actual ordinary solution tends0 and so belongs to this analytic branch. Simultaneous sign reversal of both lengths negates F while preserving coshes and z; uniqueness gives l_h(-u)=-l_h(u). Convergent real odd expansions with
 l0=(π/23)u+O(u³), l1=(4π/69)u+O(u³).
Then x0−1=l0²/2+O(u⁴), x1−1=l1²/2+O(u⁴); substitute exact low derivative:
 z=2+[ (π/23)^2/3+(3/16)(4π/69)^2 ]u²+O(u⁴)
 =2+(2π²/1587)u²+O(u⁴).
Taylor arcosh at z=2 (derivative1/sqrt3) proves low length statement. Thus actual all-n family has high lengths vanishing but finite persistent degree-six low lengths, not uniform high-valence expansion.

## 5. Exact singular volume constant and asymptotic

Let V(u,τ) be sum of actual ordinary tetrahedral volumes of base with high target2πu and common low target τ; take V(u)=V(u,2π). At positive targets ordinary angle-length map smooth locally by positive-definite co-volume Hessian: every ordinary local tetra Hessian is PD and total owner restriction injective when all owner occurrences present, so summed Hessian PD, IFT; same actual rigidity proof as Luo–Yang and Feng–Lin–Wu Proposition2.1. No singular differentiability at zero assumed; use previous analytic high branch near u=0.

Schläfli summed over actual literal angle occurrences gives along fixed τ=2π
 V'(u)=−π(l0+l1).
Hence V0=lim_{u↓0}V(u) exists (derivative integrable near0) and integration of the convergent analytic odd high expansions yields convergent even expansion for V(u) near0,
 V(u)=V0−π[(π/23)+(4π/69)]u²/2+O(u⁴)
 =V0−7π²u²/138+O(u⁴).
All n sheet tetra volumes identical to their base cells at u=1/n, so Vol(M_n)=n V(1/n)=nV0−7π²/(138n)+O(n^−3), with convergent inverse-n expansion for sufficiently large n.

To evaluate V0 exactly, for fixed u>0 vary common low target τ∈[2πu,2π]. All actual metrics ordinary by independent target box, and Schläfli gives ∂_τ V(u,τ)=−l_low(u,τ) since exactly two low owners. Integrate:
 V(u,2π)=V(u,2πu)−∫_(2πu)^(2π) l_low(u,τ) dτ.
As u↓0 all lengths along diagonal τ=2πu tend0 (high cap argument and z→1 in §3). Local co-volume is continuous at all-zero length vector, value cov(0)=2v8 as explicitly recalled by Feng–Lin–Wu §9 p37 via prior volume formula and Luo–Yang extension. Since actual volume=(cov−Σl α)/2 and α bounded, therefore each of 16 base tetra volumes tends v8. This use only local zero-length covolume continuity, not their uniform all-fullturn valence asymptotic. Meanwhile for each τ>0 fixed, l_low(u,τ)→arcosh(sec(τ/6)) by §3. Every such low cosh≤3 uniformly, so dominate the integrand by arcosh3 on finite interval (extend it by zero below2πu). Dominated convergence gives
 V0=16v8−∫_0^(2π) arcosh(sec(τ/6)) dτ
 =16v8−6∫_0^(π/3) arcosh(sec β) dβ.
For β∈[0,π/3], arcosh(sec β)=log(sec β+tan β)=log tan(π/4+β/2). Substitution and Λ'(θ)=−log(2sin θ) show integral =2[2Λ(π/4)−Λ(5π/12)−Λ(π/12)]. Since v8=8Λ(π/4), exact V0 formula in statement follows. This provides full leading volume and first correction of an actual anisotropic degree-six family, not claiming minimal triangulations or topological inequivalence beyond different literal sizes.

## 6. Exact evidence

Standalone `experiments/cfmp-double-low-anisotropic-sheet-asymptotic/replay.js` checks base directed edge and endpoint circuits and exact wind records, actual n-sheet lift for n1..12, all owner/end counts/corner connectivity, exact high-slot derivative factors by rational arithmetic, low polynomial differential via exact dual number arithmetic, first correction constants. Hosted actual PASS: winds [[1,48,[0,1]],[1,36,[1,0]],[0,6,[0,0]],[0,6,[0,0]]],12 carriers/1248 cells, high0 factors1×42 and2/3×6, high1 factors1×30 and3/4×6, totals46/69/2, polynomial constant and derivatives0,24,−16,−9, z coefficient π²·2/1587, volume coefficient π²·7/138. All-n topology and analytic proof above universal, not inference from finite length samples. Independent full mathematical and exact replay review passed; no native analytic claim.
