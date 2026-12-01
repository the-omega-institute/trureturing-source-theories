Exact Meyerovitch–Young values with variable positive column advances
====================================================================

For primitive offline games with two Bob states and a common switching
toll, we give an exact value algorithm on rotation strips with variable
positive integer advances and a finite rank-one certificate. It retains
closed no-clipping contacts, treats strict resets in actual edge time,
and admits forward crossings of several virtual columns between
certified components. For a supplied window horizon, a finite affine
test decides whether the generic certificate holds at the unknown
no-clipping mean without requiring a price or price interval as input.
Two primitive examples have isolated certificate prices. A contrasting
fixture has exact physical value (179−54 sqrt(2))/100, attained by a
25-edge reset cycle.

1. Scope and theorem

Let K = Q(sqrt(2)). Use the primitive-graph offline game of
Meyerovitch–Young v1, §4 and equation (6) [1]. Alice has a finite
primitive directed multigraph H with vertex set A. Bob's graph G has
two vertices and one directed edge for each of the four ordered pairs.
Bob's fee on transition i→j against an Alice edge e is
f_i(e)+c 1_{i≠j}, with c>0 and all fees in K. Alice chooses an entire
n-edge walk p first and Bob sees p before choosing his entire n-edge
walk q. Both endpoints of both walks are free. Writing P(q_k,p_k) for
the edge-pair fee and W_n(J) for the n-edge walks in a graph J gives

  V_n = max_{p∈W_n(H)} min_{q∈W_n(G)} sum_{k=1}^n P(q_k,p_k),
  V   = lim_{n→∞} V_n/n.

Write g_e=(f_0(e)+f_1(e))/2, choose h>0 in K and set
U=2c/h and D_e=(f_0(e)-f_1(e))/h.

Fix a quadratic rotation Rθ={θ+α} modulo one, with α∈K irrational and a
positive sqrt(2) coefficient. For every e with |D_e|≤U suppose
D_e=k_e+m_e α with k_e∈Z and m_e a positive integer. The condition includes
|D_e|=U. Edges with |D_e|>U may have arbitrary displacements in K. Put
M=max m_e over closed no-clipping eligible edges. The certificate below
requires nonempty generic virtual fibers and implies there is such an edge.

A supplied positive integer L and compact interval I=[a,b] with endpoints in K are
a certificate when every generic L-column product on the delayed strip
defined in §2 is finite on its full active source-target rectangle and
has additive rank one for every real λ∈I. The virtual weights are
g_e−λ at entry and zero on each continuation. Check also that the mean
adjusted virtual growth has opposite weak signs at a and b.

Theorem. The certificate is decidable by finite exact arithmetic. For a
passing certificate the free-start no-clipping mean, the limit of the
best gain per actual edge over no-clipping words with arbitrary start
(v,z)∈A×[0,U], is the unique zero μ of the adjusted virtual growth in I.
At this field-valued root the jump sums of the normalized scalar
cocycle are computable. A nonzero
sum implies V>μ. When all sums vanish, the exact real supremum of
adjusted gain between each ordered pair of strict reset labels is
computable in K∪{−∞}, including whether a finite supremum is attained.
Then V=μ exactly when the finite graph of reset suprema has no positive
cycle. In either strict branch a finite search over simple cycles of
actual reset segments computes V∈K and produces an attaining reset
cycle in the spatial dynamics. Section 7 proves the value theorem for
an acyclic order of internally certified components, including guarded
long crossings and literal contacts. Section 10 proves the fixed-horizon
certificate theorem with the price absent from the input.

The exact algorithms here cover certified subclasses of Question 6.1.
That question allows arbitrary primitive Bob graphs and arbitrary
K-valued edge-pair fees. Sources and audit records appear in §13.

2. Spatial normalization, delay tracks, and actual time

For a fixed Alice word the minimum Bob terminal scores start at
(a_0,a_1)=(0,0) and update by a'_0=min(a_0+f_0,a_1+f_1+c) and
a'_1=min(a_0+f_0+c,a_1+f_1). Set z=(a_0-a_1+c)/h and
s=(a_0+a_1)/2. The physical start is z=U/2. The update from z∈[0,U] is
  z'=clip(z+D_e,[0,U]),  r=z+D_e-z',
  s'-s=q_e(z)=g_e-h|r|/2.
This follows by comparing y_i=a_i+f_i. If |y_0−y_1|≤c both scores
equal their respective y_i. Otherwise the larger score drops by
|y_0−y_1|−c, the absolute overshoot in original units. The free minimum
is s−|hz−c|/2. A start with mean zero at any z∈[0,U] differs from the game
start (0,0) by at most c/2 in score sup norm. The min-plus update is
monotone and commutes with common translations, so it is sup norm
nonexpansive. Therefore the spatial gain on the same Alice word at
any such starting z differs from its original offline payoff by at most c
at every horizon. In particular exact spatial cycles may be repeated
from a virtual start. A no-clipping edge (abbreviated NC) has r=0,
including either equality. A strict reset has r≠0 and lands at a boundary.

The ready track (v,j) is active at θ∈[0,1) when 0≤j+θ≤U. To enter e
from this track require src(e)=v and 0≤j+θ+D_e≤U, with both endpoints
included. For m_e=1 go directly to the ready track
(dst(e), floor(j+θ+D_e)) in the next column. For m_e>1 the entry goes
to the dummy track (e,j,1). At virtual offset 1≤s<m_e the dummy
(e,j,s) is active at t exactly when the original entry from
(src(e),j) was legal at θ=R^(−s)t. In particular it stores its original
source row and its chosen edge, even if that edge is parallel to another.
Its only next step increases s or, at s=m_e−1, reaches
(dst(e), floor(j+R^(−s)t+D_e)). That ready endpoint has phase Rt.
All transitions increase the virtual column by one. Dummy continuation
simply uses the pre-chosen edge and source. There is no spatial guard at
an artificial intermediate position. The backward entry test specifies
the active fiber and recovers its literal phase. It imposes precisely
the original closed entry guard. A strict reset is available only at a
ready track, with the actual edge reward q_e(z), and consumes one actual
edge whether or not an m_e has been assigned.

Each ready-to-ready virtual path is in bijection, with edge identities
retained, with a physical NC path from the same spatial phase. Its
virtual length is the sum of the m_e and its adjusted weight is
Q−λn, with Q the physical NC gain and n the actual edge count.
For arbitrary virtual endpoints define d(track)=0 at ready and
d(e,j,s)=m_e−s at a dummy. If a path has virtual length N and counts
n entries, then
  N = sum_{entries e} m_e + d(start) − d(end).                 (1)
Indeed each virtual transfer uses one unit of remaining length and an
entry creates m_e units just before it uses one. Consequently
  max(0,(N−M+1)/M) ≤ n ≤ N.
A free virtual path starting in a dummy can drop its forced initial
continuation as far as the first ready track, at zero weight and
with zero entries removed. If it never reaches ready it has zero weight
and length at most M−1. A path with an entry can append the remaining
forced steps at its terminal dummy up to the ready destination. The
entry was legal when taken. This adds zero weight and zero entries
and produces a genuine physical NC path. Each endpoint correction
uses at most M−1 columns. The resulting first Alice vertex and z
may be chosen in a free-start comparison. For a prescribed boundary
seed one must instead start at its single literal ready state. A
virtual prefix ending in a dummy in such a computation cannot exit
there. It can only finish the chosen edge before any new opportunity.
The comparison above explains both the cost bookkeeping and the reset
opportunities, including a literal contact at the completion of a delay.

3. Exact certificate and the actual-edge mean

The ambient set of tracks is finite. Choose a finite base cut set C0⊂K
modulo one, including 0, such that active fibers and transitions are
constant on its open cells. One construction, for each e, includes the
fiber cuts 0,{U}, entry cuts {−D_e},{U−D_e}, and endpoint carry cut
{−m_e α}, and the forward translates of these cuts through offsets
0,...,m_e. Ready activities and all backward reconstructions are then
constant in discrete data on each cell. Membership and every literal
transfer at cuts use the closed inequalities themselves. A generic
N-column product has all N+1 phases outside C0, including both
endpoints. Refine by R^(−t) C0 for 0≤t≤N. On each open cell any field
midpoint gives the exact transfers. At a cut use the actual phase.
Thus both open and singleton itineraries are effectively tested
even for windows feasible only at a contact.

For max-plus matrices in row-source convention,
(PQ)_(i,j)=max_k(P_(i,k)+Q_(k,j)). The one-step matrix M_λ(θ)
maximizes the allowed one-step weights between each active pair.
An absent transfer has weight −∞. A finite rectangular matrix has
additive rank one if P_(i,j)=u_i+v_j for source and target vectors
u and v. Equivalently all its rectangle identities hold. With fixed
pivots i_0,j_0, take u_i=P_(i,j_0) and
v_j=P_(i_0,j)−P_(i_0,j_0).

For each phase cell and endpoint pair an N-product entry is
  max_n (G_n−nλ),
where G_n is the largest gain at entry count n, with missing values
represented by −∞. The list is computed by max-plus dynamic programming
retaining the integer count and its best intercept in K. Full support
requires each list to be nonempty. Form the union of I's endpoints and
all pairwise intersections of lines with unequal slopes in these lists
that lie in I. They belong to K. Each entry is affine between consecutive
mesh points and continuous on I. The identities
P_ij+P_kl=P_il+P_kj are affine there, so checking them at the mesh
points is equivalent to the rank-one requirement for every real λ∈I.
After the full-support test, identities against one fixed source and
one fixed target suffice for the rank test.

Fix λ∈I. At generic phase θ, normalize the all-zero row sent through
the preceding L factors by subtracting its maximum to obtain p_λ(θ).
Any nonempty incoming row through such a product has this profile.
Every generic one-step matrix has a finite entry in each row and column
because it is respectively the first and last factor of full products.
To extend a step's open itinerary in either direction one may choose a
phase in the same cell outside the orbit of C0, with identical one-step
data. Grouping L+1 factors by their first L or last L yields
  p_λ(θ) M_λ(θ)=ρ_λ(θ)+p_λ(Rθ),   max p_λ=0.                (2)
This identity uses the preceding L factors and the current factor with
all endpoint phases outside C0. The finite scalar and profile partition
uses translates R^(−t) C0 for −L≤t≤1.
For a scalar cell define S_j(λ) as the largest j-column gain from the
all-zero row at R^(−L)θ, with the λ charge already included. Then
ρ_λ(θ)=S_(L+1)(λ)−S_L(λ). Maxima here are again finite envelopes.
Set η(λ)=∫ρ_λ(θ)dθ by summing the open-cell values times their lengths.
A common refinement of the envelope intersections for these two
maxima over the finitely many cells expresses η as continuous
piecewise affine with all coefficients and mesh in K. The affine
pieces of η have no local integer-slope requirement.

For fixed λ, the average sums of this step function tend uniformly
to η on the circle. For a convergent P/q to α, the first q rotated
points are within 1/q of the corresponding q equally spaced points.
For each interval, expanding or contracting by 1/q and using the
equally spaced count bounds the visit discrepancy by a constant
independent of q and start. Summing the finitely many weighted
discrepancies and splitting long sums into q-blocks gives uniformity
as q grows. On a generic virtual stretch with at least L steps, the
first L optimal rewards from any single starting track are bounded
in absolute value by L times the maximum absolute virtual weight.
All later best gains add (2). Terms at the endpoints of an arbitrary
long literal stretch require care. An orbit visits each point of C0 at
most once. Mark the edges with source or target in C0 and split at
these at most 2|C0| marks. On each remaining stretch use its first L
steps to synchronize and then (2), which is valid for any finite
open itinerary by verification. Short stretches and marked edges have
bounded total contribution. For each ε>0 this gives a uniform upper
N(η(λ)+ε)+C_ε on every literal virtual path of length N, even when
a cut is met unusually late. On wholly generic phases the optimal
adjusted virtual gain from a free active row has limit per column
η(λ), with matching lower growth. These arguments apply at each price
where the support and rank hypotheses hold.

The one-sided count estimates from (1) apply to every competing path
in the same generic products. For b'>a' in I the difference of their
maximal N-column adjusted gains is between −N(b'−a') and
−max(0,(N−M+1)/M)(b'−a'). Dividing by N and taking the generic limit gives
  −(b'−a') ≤ η(b')−η(a') ≤ −(b'−a')/M.                      (3)
Hence η is strictly decreasing. Check the signs at the endpoints
of I, then solve the unique zero μ by exact interpolation in its mesh,
including the possibility of a zero at a mesh point. A singleton
interval is accepted exactly when its value is zero.

At μ the uniform virtual upper becomes εN+C_ε. A physical NC path of
n edges has N≤Mn and therefore gain at most (μ+Mε)n+C_ε.
For a matching lower at every actual horizon, choose a wholly generic
phase, meaning outside the full orbit of C0. For each final track,
(2) supplies a maximizing predecessor. Finite backward tracing gives
paths of all lengths with every transfer tight in (2). The finitely
branching tree of these forward tight paths has an infinite branch.
Its virtual prefix weight is the sum of ρ_μ plus the difference of
the terminal and initial profiles, which is bounded independently of
length because p_μ takes finitely many values. Its mean per column is
zero. Discard a possible initial dummy tail. The branch then has a
completed ready-to-ready prefix at each actual edge count n, because
each edge finishes within M steps. Its adjusted gain is o(n) by
n≤N≤Mn. Thus the limit of free-start NC maxima per actual edge exists
and equals μ. The spatial comparison gives V≥μ. All upper estimates
also hold for arbitrary real spatial starts, with no lattice restriction.

4. The jump-class test at μ

Write ρ=ρ_μ and p=p_μ. The step function ρ is centered. At each circular
cut c let J(c)=ρ(c+)−ρ(c−). Group cuts modulo Z+Zα. To test whether
c−c' equals a translate jα modulo one, divide the sqrt(2) coefficient
of the difference by that of α, require an integer j, then require
an integral remaining rational part. This gives the unique translate
index when it exists. In particular this handles unrelated field cut
offsets and rational coefficients of sqrt(2).

If the sum J_* in some class is nonzero, the q-column sum of ρ has
q−O(1) distinct jumps of size J_* from that class, for all sufficiently
large q. In fact if its nonzero jumps have translate indices in [l,r],
each index from r−q+1 through l receives all those jumps exactly once.
Different classes never cancel a jump at that position. The q-fold
translates of all finitely many cuts are separated on the circle by
at least κ/q for some κ>0. To see this, choose a common denominator
D for all cuts and α. A shortest signed nonzero circular difference
d of these translates has Dd∈Z[sqrt(2)], |d|≤1/2 and conjugate
|d'|=O(q) by the coefficient bound. Its nonzero algebraic norm yields
|d|≥1/(D²|d'|). On at least one adjacent interval of each of the
q−O(1) jumps, the absolute sum is at least |J_*|/2. Each such interval
has length at least κ/q and is counted at most twice. The L¹ norm of
the q-column sums is therefore bounded away from zero.

If positive prefix sums were essentially bounded uniformly, their
supremum H, including length zero, would be bounded measurable with
H≥ρ+H∘R. Integration forces equality. Along the convergent denominators
q, the q-column sum H−H∘R^q tends to zero in L¹ by continuity of
translations. This contradicts the jump bound. Arbitrarily large
positive virtual prefix sums thus occur on open itinerary cells.
A free active row dominates p. Using (2) and the endpoint corrections
from §2 converts those sums to arbitrarily large physical NC excesses
Q−μn, with actual duration n. The enclosing generic virtual horizon
and its maximizing path are effectively enumerable. For the physical
lower bound, primitivity supplies a common connector length J between
any ordered pair of Alice vertices. If p_min is the smallest one-edge
Bob fee then the NC word closed by such a connector has repeated-word
lower rate
  L0 = (Q−c+J p_min)/(n+J).
The minimum Bob cost of compatible concatenated words is at least
the sum of the separate free minima, by restriction of a Bob walk.
For an arbitrary horizon n'=r(n+J)+s with 0≤s<n+J, repeat the closed
word r times and append its first s edges. The residual part contributes
at least s p_min. Thus a finite exact search for excess beyond
c+J(μ−p_min) gives L0>μ. Any independently certified physical lower
rate above μ can also start the strict scan.

If every class sum vanishes, at translate index j take a transfer jump
d_j=sum_{k≥j} J_k in its class. These lists have finite support. Give H a
constant slope minus the sum of all its jumps and any initial constant,
with those jumps at their field positions. This defines a bounded
piecewise affine periodic H over K. The jumps of H−H∘R are d_j−d_(j+1),
the slopes cancel, and integration sets the remaining constant to zero.
Hence ρ=H−H∘R on all open refined cells. Together with (2) this bounds
the adjusted gain of arbitrary NC paths by a uniform constant, by the
same finite splitting after adding the jumps of H and their R^(−1)
translates to the base cut set.

5. Supremum of literal reset segments

A boundary label is P=(v,z_P) with z_P∈{0,U}. Each segment from P to Q
is an NC prefix from that exact state followed by one strict reset.
Let E(P,Q) be the supremum of gain minus μ times actual duration, with
−∞ for an empty family. Here assume the zero-class branch. Refine the
scalar cuts by the jumps of H and their R^(−1) translates, plus the exit
guard cuts {−D_e},{U−D_e} of every physical edge. Include C0 and the seam.
Each boundary seed θ_P={z_P} encounters each such cut at at most one
nonnegative virtual time. Compute those times by the class index test
in §4. Choose N past every such time with at least L further ordinary
steps. Start the literal weighted DP from the single ready state at
time zero and evaluate strict exits from reachable ready tracks at
times 0,...,N−1. This treats every literal equality by the real guard.
Maximizing entries with different actual counts is valid here because
the entry weights already subtract μ per actual edge. No travel-time
denominator is used in this DP.

If the row vanishes at N, there are no later exits. Otherwise full
support gives its exact profile at N. Let w_N be its best adjusted
weight and B_P=w_N+H(θ_N). For all t≥N the row at track i is exactly
  B_P−H(θ_t)+p_i(θ_t).
An exit e from a ready track i=(v,j) with strict sign fixed on its cell
and boundary destination Q has total adjusted gain
  B_P−H(θ)+p_i(θ)+g_e−μ−h|j+θ+D_e−z_Q|/2.                 (4)
The virtual orbit of the seed has dense forward tail because α is
irrational, and every active track has finite weight on that tail.
Thus the supremum on an eligible cell is the larger of its two
one-sided affine endpoint limits. This computes the unrestricted real
supremum over literal segments exactly. A limiting contact is only a
limit from the strict side. The actual equality remains NC. Arbitrary
reset-only edges enter (4) with their own D_e and no virtual delay.
The maximum of early records and tail candidates is E(P,Q). A finite
supremum is attained exactly when an early record attains it or some
maximizing open cell has zero affine slope for its corresponding
candidate. Each reachable DP entry at each time is a finite maximum.

6. Reset cycles and strict exact value

Form the finite label graph with weights E(P,Q) when available. A
positive simple cycle of suprema can be approximated along its edges
by actual segments, by taking error per segment less than half the
positive margin divided by the cycle length. Exact enumeration then
finds actual segments yielding a cycle rate L0>μ. Conversely if there
is no positive cycle, repeated labels can be removed along any play
split at strict resets without decreasing the sum of the bounds on
its intervening segments. The remaining simple label path has at
most |A×{0,U}|−1 segments. The initial piece through its first reset
and the last NC suffix have bounded centered gains. This gives
uniform gain at most nμ+O(1) in actual time, so V=μ. A zero cycle of
suprema can be unattained.

For either strict branch take any certified physical lower rate L0>μ.
Set t=(μ+L0)/2, β=(μ+t)/2, ε=(β−μ)/M>0. For integer K0 compute U_K0,
the largest adjusted gain at μ over all virtual paths of that length.
Use all open cells and literal endpoints, and allow dummy endpoints
when taking this upper bound. Search until U_K0/K0<ε. The uniform upper
growth at μ proves termination. Let B0 be the maximum of zero and all
virtual one-step adjusted rewards at μ, and G=max_e g_e over actual
edges. By splitting into K0-blocks and a remainder, any NC virtual
prefix of N columns has adjusted reward at most εN+K0 B0. A physical
NC prefix of n edges has N≤Mn, hence actual gain ≤βn+K0 B0. A reset
segment of actual duration d has gain at most βd+C, where
  C=K0 B0+max(0,G−β).
The same bounds hold for the initial piece and the final suffix.
There are B=|A×{0,U}| labels. A simple reset cycle with rate ≥t has
total actual duration at most floor(B C/(t−β)).

For each seed run a physical NC dynamic program up to that actual
duration bound. Its state records exact spatial position and Alice
vertex. Add every strict exit and retain the best segment gain for
each ordered pair and actual duration, with edge predecessors for a
maximizing word. Finite enumeration of simple label cycles and choices
of durations under the bound gives a finite maximum and its witness.
To verify sufficiency, let R be the maximum of t and
all enumerated cycle rates. Every simple actual reset cycle has rate
at most R by the bound. Removing such cycles from any reset chain
leaves at most B−1 intervening segments, and the outside pieces and
remaining segments are bounded by β times their durations plus a
uniform constant. Hence V≤R. Because V≥L0>t, some enumerated cycle
attains R≥L0. Repeating its actual edges from its literal boundary
label and applying the spatial comparison gives V=R. Intermediate
horizons differ from full repetitions by a bounded number of edges.
The same proof computes the strict value when the lower bound first
comes from a nonzero rotation jump class.

7. Acyclic component extension with guarded crossing blocks

7.1. The order and internal certificate

In the virtual-track partition formulation, partition the ambient tracks
into finitely many ordered components, each with nonempty generic active
fibers. In every open base cell an intercomponent transfer must go
forward. Each component has a supplied internal full-support rank-one
horizon L_i, with a common compact field interval I and its own endpoint
bracketing test.

The order assumption applies to generic transfers. A generically
active delay track and its two neighbours along the chosen edge
belong to the same component. In particular any generically legal
edge of advance greater than one lies in a single component for
that entry itinerary. Contact-only delay chains may cross the
partition at literal phases. In all cases the entry accounts for
the physical edge exactly once.

A generic dummy has a unique incoming and outgoing transfer. Internal
full support forces both transfers to be internal by giving its target
column and source row finite entries. Apply this along the delay chain
on each generic itinerary. Thus generic crossings in this formulation
are single-column physical moves. The full literal dynamics retains
every transfer selected by the closed guard, with either order allowed
at a cut.

The guarded-block formulation permits generic long crossings. First
partition ready tracks into ordered components, each with nonempty
generic ready fibers. For each guard-legal physical entry from (v,j)
at phase θ, reconstruct its ready destination at R^(m_e) θ. Classify
the entry by the components of its two ready endpoints, refining entry
cells by the destination row. The certified internal strip of a component
contains its internal entries and their dummies. Each generic crossing
physical move must go forward. It forms a fixed guarded block of m_e
virtual columns, with g_e−λ charged at its single closed entry guard and
zero on its forced continuations. Its dummies belong to the full strip
outside the certified internal strips. Include entry, endpoint and
delay cuts in the full strip. The block classification of any dummy is
recovered from its stored entry coordinates. Check the forward order
on every open entry cell. At literal phases use the exact closed guard
and actual ready endpoints, allowing crossings in either order. The
internal strips use the same supplied L_i and common interval
requirements as in the partition formulation. The order and internal
interval certificates are finite tests by §3.

7.2. Mean, jump test and strict cap

Compute the internal roots μ_i by §3 and set μ=max_i μ_i. A critical
component has μ_i=μ. For a subcritical component write Δ_i=μ−μ_i>0
and δ_i=Δ_i/(2M). At its own root the literal internal upper bound is
εN+C_i(ε) for arbitrary virtual endpoints. To compute C_i(ε), search
for a length k whose closed internal block maximum at μ_i is <kε.
Include open and singleton phase itineraries and ready and dummy
endpoints, as in §6. The uniform upper bound guarantees termination.
Take C_i(ε)=k B_i, where B_i bounds zero and the one-step internal
adjusted rewards at μ_i. This accounts for the remainder in block
division. Use ε=δ_i. Repricing at μ subtracts Δ_i per entry, so by (1)

  W_i(N;μ) ≤ C_i(δ_i)+Δ_i(M−1)/M−δ_i N.                      (5)

The estimate applies with arbitrary virtual endpoints, including
already-paid dummy commitments. It uses synchronization at μ_i and
also applies to the pointwise internal certificates of §10.

For an arbitrary literal path mark steps incident to a full-strip
base cut. At most 2|C0| steps are marked on any rotation orbit. Set
aside the marked steps and, in the guarded-block formulation, all
crossing blocks meeting those marks and any partially traversed
crossing block at a free endpoint. There are uniformly finitely many
such pieces. Each block has at most M columns and at most one charge.
The remaining ordinary stretches use only forward crossings and visit
each component at most once per stretch. Critical runs have upper
bound εN+C_i(ε), and subcritical runs satisfy (5). Thus the whole
strip has literal virtual upper bound εN+C'_ε. This holds for arbitrary
real phases and virtual endpoints, so the closed block search in §6
terminates.

A critical tight infinite path with the endpoint corrections in §2
gives the matching lower NC rate at each actual horizon. The full
free-start NC mean is μ. If any critical component has a nonzero
jump class sum, §4 converts its arbitrarily large virtual excesses
into physical NC excesses by the same endpoint corrections. This
gives V>μ and §6 computes V. With all critical class sums zero, the
following calculation gives all exact reset suprema and attainment,
and §6 computes the full value.

7.3. Reset optimization when all critical jump sums vanish

Center costs at μ per entry and use (5) for each subcritical run.
For a critical component, the exact generic internal product entry
for length n≥L_i from active track a to active track b is

  A_(i,a)(θ)+B_(i,b)(R^n θ),
  A_(i,a)(θ)=max_d (P_(i,L_i)(θ))_(a,d)+H_i(R^(L_i) θ),
  B_(i,b)(φ)=p_(i,b)(φ)−H_i(φ),

where H_i is the transfer function of §4. The first L_i factors
give the maximum in A and the normalized profile. For the remaining
factors use (2) and telescope H_i−H_i∘R. This holds also for dummy
endpoints. Both endpoint functions are bounded and piecewise affine
over K. For n<L_i use the finite product. For the uniform bound on
arbitrary literal paths, add the H_i cuts and their R^(−1) translates
to the marked phases. The count of marks is still uniformly bounded.
The critical endpoint formula and (5) then give the uniform O(1)
upper bound at μ needed for the initial and final pieces in §6.

For a fixed boundary seed, assemble the full base cuts, the component
profile, scalar and endpoint-function cuts, and all strict exit cuts.
Compute its nonnegative hit times by §4 and take N beyond all of them.
Run the full literal centered DP through column N and record every
strict exit at times less than N. It uses closed NC guards throughout,
including literal crossings in either order. Every later segment
passes through a surviving track at N. An internal dummy can start
an internal run. If the head ends in a crossing dummy, finish its
forced block at zero further charge and advance by exactly the
remaining columns to its ready destination. The head already contains
its entry charge. That exact ready track and its advanced phase start
the tail. A strict exit occurs at ready, including at the first ready
completion at or after N.

After N the seed orbit avoids every listed cut. A fixed future
product or crossing block can add finitely many backward translates
of these cuts, one for each tested column offset. Any hit on such a
translate at the phase under test would give a later hit on a listed
cut. Thus tail feasibility and weights use open tests.

Enumerate the surviving head tracks, the finite increasing component
chains, all internal run endpoints, the crossing edges with their
ready endpoints, and the final strict exit. Each crossing block e
has a fixed length m_e and terminal phase R^(m_e) θ from entry phase θ.
It carries g_e−μ once. In the partition formulation the generic
crossings have m_e=1. First designate each internal run as fixed of
length 0,...,L_i−1 or flexible of length at least L_i. Consecutive
fixed pieces form a chunk of known total length, with each crossing
adding its full m_e columns. The phases tested in the chunk are known
nonnegative iterates of the exact initial tail phase or of the
preceding flexible terminal phase.

Assign one variable to each flexible terminal phase. Pull back the
fixed guard and activity cuts by the corresponding offsets, including
the m_e columns of each crossing. This gives finitely many open boxes
over K on which feasibility is constant. Tests depending only on the
initial phase use its literal value. For a flexible run, active
endpoints suffice because full support at L_i propagates to all longer
durations by nonempty generic columns. Choose durations successively
along the same orbit. From the actual current phase, any prescribed
terminal interval occurs on its dense forward tail after any given
lower duration bound. Execute the following fixed chunk with the
stated offsets, then choose the next flexible duration. This
realizes each feasible box and gives density in it by applying the
same argument to smaller open boxes. A fixed run's endpoints stay
tied by its prescribed rotation. An entirely fixed chain is evaluated
from its literal initial phase. These tests decide tail existence
and supply a witness by exact search in each nonempty family. This
is the common-orbit argument of [3, Theorem 2.1 and §2.3] with
virtual columns and a price charge per actual edge.

For each nonempty family fix a witness of excess E_0, early or late.
A computable upper bound for any tail is C−∑_i δ_i n_i, where C
bounds the head, the bounded crossing and exit charges and the
internal constants, and the sum runs over subcritical durations in
virtual columns. Thus a tail that can match E_0 has total subcritical
duration at most floor((C−E_0)/min_i δ_i) if there are subcritical
components. Keep the witness even when the bound excludes all tail
candidates. In the second pass fix subcritical lengths within that
finite bound, keeping critical short runs fixed and critical long
runs flexible. Refine the boxes by pulling back the weight cuts of
fixed products and critical endpoint functions. The objective on
each box is affine over K, and density gives its supremum as the
largest corner value of the affine extension. It is attained on the
open box exactly if the objective is constant. Compare these results
with early exits, entirely fixed chains and the retained witness.
This gives E(P,Q) and its attainment, and §6 then applies with the
duration cap in actual edges.

8. Primitive mixed-advance fixtures and obstruction

All examples use one Alice vertex with loops (hence primitive), h=1,
and all four Bob transitions with switching toll c=U/2. For every
listed loop set f_0=g+D/2 and f_1=g−D/2. Thus these are actual offline
games with fees in K. The proof and exact replay use closed endpoints.

8.1. A three-column certificate with both advances used by optimizers.
Let α=sqrt(2)−1, U=1 and give the loops D=α, α−1, 2α gains 0,0,k
respectively, with k>0. The advances are 1,1,2. Each generic column has
one ready track and has a dummy exactly on (α,1−α). The unit loops
connect ready to ready everywhere generically. The dummy at a given
column has a legal arrival from the preceding ready and a forced
departure to the following ready. Two consecutive generic columns
cannot both carry a dummy, because 3α>1. Thus every three-column
product has exactly one available track at at least one of its
two intermediate columns. Every source and target can reach and
be reached through that track, using unit moves after any initial
continuation and before any final entry. The product therefore
factors additively across it, for all real λ.

On the open entry interval (0,ℓ), ℓ=1−2α, both the one-column and
the two-column moves are legal. A shortcut has adjusted gain k−λ
instead of −2λ and saves one actual edge compared with two unit moves.
Shortcut entry opportunities cannot be on consecutive columns,
and all may be selected simultaneously. At any generic start,
using ready endpoints, the optimal excess over the unit-only
baseline −λ N is exactly max(0,k+λ) times the number of entry
opportunities whose two steps fit in the horizon. Allowing dummy
endpoints changes that formula by a bounded amount. Thus
  η(λ)=−λ+ℓ max(0,k+λ),   μ=kℓ/(1−ℓ)=k(√2−1)/2.
The interval [−2k,k] brackets the root and contains the change of
slope at −k. At μ every complete interior shortcut opportunity is
strictly profitable. A positive fraction ℓ of virtual columns take
the shortcut and a positive fraction 1−2ℓ take unit edges. The two
irrational coefficients are unequal, so no common rescaling can
turn these displacements into a single positive advance.

The phase emission −μ+(k+μ)1_(0,ℓ) and the normalized scalar ρ
have the same jump-class sums. Indeed the optimal free-endpoint
adjusted sum differs from the emission sum by a bounded amount
by the shortcut construction, and also differs from the ρ sum by
a bounded amount by (2). Apply the jump obstruction to their
centered step-function difference. Here ℓ=R^(−2)0, so the jump
sums are zero.

At k=1/32 the replay gives E in boundary order (0,U) as
  [[0,s], [−s,0]],  s=(1+sqrt(2))/64.
All four suprema are unattained, and the graph has maximum simple
cycle excess zero. Thus V=μ=(sqrt(2)−1)/64. At k=1 the same certificate
gives μ=(sqrt(2)−1)/2 and V=2−sqrt(2)>μ. For an independent value
check, always staying in Bob mode 1 bounds each payoff above by
1−α, attained as a rate by repeating the two-column loop at the
upper boundary where each actual traversal strictly resets.

8.2. Nonzero jump classes with both advances. Let α=3sqrt(2)−4,
U=3/2 and w=U−1. Use unit-column loops D=α−1,α,α+1 with gain zero.
Use the two-column loop D=1+2α of gain k=5/4 and a reset-only loop
D=−3, g=−3. The two-column entry interval is (0,ℓ), with ℓ=w−2α>0.
It starts on row zero and arrives on row one. The dummy interval
(α,w−α) lies inside (0,w). The unit edges connect all ready pairs
generically. Before wrap use D=α+j'−j. At wrap the source has row
zero since w<1−α, and D=α−1+j' reaches either available target row.
Because 3α>w and w+α<1, every sequence of four consecutive generic
phases has one in (w,1), with only one ready track and no dummy.
The five-column product therefore has full support and rank one
by the same factorization. The shortcut entry opportunities are
nonconsecutive and may all be collected, since the unit transfer
can choose the next needed ready track. The adjusted growth has
the same expression in terms of ℓ as in §8.1. Now ℓ=1/2−2α,
so its cut is in a different class from zero. The jump sums are
±(k+μ), by the bounded-difference argument above. The replay finds
μ=(40sqrt(2)−55)/84 and V=19/4−3sqrt(2). Again the latter is both
the greatest fixed mode-1 fee and the gain per actual upper reset
of the bonus loop.

8.3. Literal contact exclusively through a long edge. In §8.2 set
U=1+3α, k=1/32, and add a loop D=U, m=3, g=3. It goes from z=0 to
z=U as an NC edge only at that literal contact. Its dummies exist at
phases α and 2α and do not appear on any generic open interval.
The generic certificate is still length five. Four consecutive
phases cannot all be in (0,3α), where there is no wrap across a
next step inside that interval. The shortcut now has ℓ=α and
the class sums vanish. Its exact NC mean is
(3sqrt(2)−2)/224. The contact-only loop is also a strict upper
reset when used from z=U. It attains V=(17−9sqrt(2))/2, which is
the maximum fixed mode-1 fee. The strictly illegal D=−3 loop
remains available as an actual reset. Exact replay checks the
two dummy states, the literal contact and reset, and the strict
value via actual-duration enumeration.

8.4. Delay support obstruction. Keeping all dummy labels active
at every phase fails even in §8.1. For phases outside the translated
entry guard a dummy column cannot be reached from any entry. With
the correct activation rule there is a further genuine obstruction.
Take α=sqrt(2)−1, U=1 and gain-zero loops of D=2α,2α−1,4α−1.
Advances 2 and 4 are legal on overlapping open sets. The graph
is primitive. Give ready tracks color zero and dummies color equal
to their elapsed offset modulo two. Every generic transition flips
the color. For odd L a ready source cannot reach a ready target.
For even L choose a generic terminal phase with a first dummy
active, which is possible on an open interval, and take a ready
source at its L-fold backward phase. Its required odd-color
destination is unreachable. Hence no full-support window exists
for this fixed base rotation. Even gcd one for the list of all
closed-legal advances is insufficient. Enlarge U to sqrt(2) and
add D=U with advance one. The added edge is NC only at the
singleton contact. It never changes the generic coloring.

9. Exact replay

The command python3 -B replay.py reproduces replay.log for the four
single-component cases in §8. The exact replay uses the ordered-field
arithmetic and offline Bob enumerator of [2]. It tests breakpoints,
means, jump classes, reset suprema and the strict-cycle duration caps.
Section 13 records the independent comparisons and the additional
acyclic and pointwise checks.

10. Detecting a pointwise certificate at the unknown mean

Theorem. In the strip of §§1–2, supply the exact game, the rotation
and a positive integer L. There is a finite exact test for whether
the generic L-products have full support and additive rank one at
the actual-edge NC mean. The input requires neither that mean nor a
price interval. Upon success the algorithm computes μ∈K and the
original value V∈K, including literal contacts and all strict reset
cases. Searching L=1,2,... for the supplied rotation semidecides
existence of such a certificate. The same test applies internally
to each supplied horizon for either formulation in §7.

Proof. Reject an empty generic fiber or missing L-product support.
Support is independent of price and is tested by the existence
of a path on each open itinerary. If there are no NC-eligible
edges the nonempty full-support test fails as well. Use the
computable interval I_0=[min_e g_e−1,max_e g_e+1], which contains
the mean of any strip with arbitrarily long NC words. Form the
finite list G_n−nλ for each finite L-product entry. Compute the
following candidate scalar on the refinement by offsets −L
through 1 relative to θ, using maxima over both endpoint tracks.

  ρ_λ(θ) = S_(L+1)(R^(−L)θ,λ)−S_L(R^(−L)θ,λ),
  η(λ) = ∑_(open cells J) |J| ρ_λ(J).

Here S_j(φ,λ) is the maximum j-column adjusted gain from
phase φ. Full L-support implies the one-step row and column
conditions in §3, so both scalar maxima are finite. Up to this
point the formulas use only path envelopes and apply at every
price. The growth interpretation uses (2) at certified prices.

Form a common mesh on I_0 of the crossings of distinct slopes
within every L-entry envelope and within the lists for S_L and
S_(L+1) on all scalar cells, and include both interval endpoints.
On each closed parameter cell solve simultaneously all rank-one
rectangle equations for the generic L-products and η(λ)=0.
The equations are affine over K on each such cell. Retain exact
solutions in the cell, including its endpoints by continuity.

For correctness, full generic support supplies arbitrarily
long NC paths by extension, hence complete physical prefixes of
every actual count after the corrections in §2. Let F_n be the
best free-start physical NC gain at actual length n. It is finite
and subadditive by splitting words. Dividing into blocks of a
fixed length plus a bounded remainder proves that F_n/n converges
to inf_n F_n/n and stays in [min_e g_e,max_e g_e].

At any price passing the rank and support equations, (2) holds
pointwise on the required ordinary phase itineraries. By §3
the literal upper bound at that price is N(η(λ)+ε)+C_ε over
virtual length N, and the wholly generic tight trajectory has
gain Nη(λ)+o(N). Its complete ready prefixes supply each actual
count n with n≤N≤Mn.

  If η(λ)=0, use the uniform upper with ε→0 and the tight
  prefixes to obtain the actual-edge mean λ.

  If η(λ)>0, the tight trajectory gives adjusted gains at least
  η(λ)N/2≥η(λ)n/2 for all sufficiently long complete prefixes.
  The actual-edge mean is greater than λ.

  If η(λ)<0, take ε=−η(λ)/2. The literal upper gives adjusted
  gains at most η(λ)n/2+C_ε. The actual-edge mean is less than λ.

This proves equivalence of the joint affine test to passing the
certificate at the unknown mean. It forces every solution to be
the same real number and rules out a nondegenerate solution
interval. The root lies in K as a mesh endpoint or a solution
of a nonconstant affine equation. At any two certified prices
the comparison (3) also holds, using the same path sets and
taking the generic limits at those two prices.

Run §§4–6 at the singleton [μ,μ]. The centered scalar identity
suffices for the jump obstruction, the literal reset suprema
and attainment, and the positive-cycle test. In either strict
branch, the literal upper at μ suffices for the closed virtual
block search and the cap on actual duration. Equivalently, for
b>μ, repricing subtracts at least (b−μ)(N−M+1)/M at virtual
length N by (1). The block upper at b is bounded by

  [ε−(b−μ)/M]N+C_ε+(b−μ)(M−1)/M.

Choosing ε<(b−μ)/M gives an exact search for a block with
strictly negative adjusted upper gain at b.

For an internal strip in §7, define F_n using internal virtual
paths with exactly n entries and arbitrary active endpoints.
Their lengths are at most Mn+M−1 by (1). Full support supplies
every count n, and splitting just after the nth entry proves
subadditivity. The upper bound and generic tight paths give
the same sign test by (1), since a bounded endpoint offset has
no effect on the limiting rate. Apply the affine solve to the
supplied L_i of each component and use μ=max_i μ_i. Critical
components use their profiles at μ and subcritical ones use
(5). The full literal head, guarded blocks and tail optimization
are those proved in §7. This proves the ordered extension with
pointwise certificates at the separately recovered prices. [5]

11. Two primitive isolated-price games

Both examples have U=h=1 and c=1/2. The Bob fee is
g_e+D_e/2 at source 0 and g_e−D_e/2 at source 1, plus the
common switching toll when the target differs from the source.

11.1. One vertex with advances two and three

Use one Alice vertex, α=sqrt(2)−1, and four parallel loops.

  loop     m_e      D_e               g_e
   2+       2     2 sqrt(2)−2       3 sqrt(2)−1
   2−       2     2 sqrt(2)−3       3 sqrt(2)−2
   3+       3     3 sqrt(2)−4       4 sqrt(2)−3
   3−       3     3 sqrt(2)−5       4 sqrt(2)−4

For each m=2,3, set d_m={mα}. The pair with displacements
d_m and d_m−1 has two closed legal domains that meet at
z=1−d_m. At that exact contact the positive edge arrives at
z=1 and the negative edge at z=0, each after m virtual columns
and one actual edge. Both graphs are primitive. A generic
fiber has one ready track R, an advance-two dummy A, and
advance-three dummies B,C in elapsed order. The support is
R→A→R and R→B→C→R, with entry charges on the arrows out of R.

Let a_*=1+sqrt(2), so g_e=a_*+D_e. Assign potential z to a
ready track and the committed arrival coordinate to a dummy.
Every virtual step has weight equal to the target potential
minus the source potential, plus a_*−λ on an entry. All
potentials lie in [0,1]. Thus μ=a_* by the telescoping formula
for NC words and the existence of infinite NC words.

The sets of entry counts of length-six paths, ordered by
(R,A,B,C) at both ends, are

  {2,3}  {3}  {3}  {3}
  {2}    {3}  {3}  {2}
  {2}    {2}  {2}  {2}
  {2}    {3}  {3}  {2}.

All entries are finite and at λ=a_* the product consists of
potential differences. The rectangle P_AA+P_BR−P_AR−P_BA
cancels the potentials and equals a_*−λ for every real λ and
every generic window. Hence the rank-one locus at L=6 is exactly
{a_*}, where the R,R envelope also changes slope. The normalized
scalar at a_* is the difference of the successive maximal
track potentials, and its integral is zero.

Bob staying in mode 1 bounds every original n-edge payoff by
n max_e f_1(e)=n(a_*+d_2/2)=n·2 sqrt(2). Repeating loop 2+
makes every Bob transition cost at least that per edge, with
equality by staying in mode 1. Thus V_n=n·2 sqrt(2) for each n
and V=2 sqrt(2)>μ. The loop 2+ is also a strict self-reset
from z=1 with that same physical gain.

For a segment from z_P to z_Q with final signed overshoot r,
telescoping gives adjusted gain z_Q−z_P+r−|r|/2. The advance-two
pair alone gives a dense NC phase tail from either seed. This
approaches a lower guard from its strict side, and approaches
z=1 from below for the 2+ upper exit. The largest upper overshoot
is d_2, from z=1 via 2+. With rows and columns in order (0,1),

  E = [[0, 1+d_2/2], [−1, d_2/2]],
  attained = [[false, false], [false, true]].

Lower equality is a closed NC contact. A positive-length NC
prefix from z=0 cannot reach z=1, since its virtual duration
is a positive integer and α is irrational. The upper self-reset
from 1 attains its cap in one actual edge. The four-loop fixture
and its replay are due to the independent fixed-horizon audit
in [5, §6].

11.2. Two vertices with constant gain and advances one and two

Let a=sqrt(2)−1 and α=a. At each of two Alice vertices i=0,1
take two loops of displacements a,a−1 and two edges to the
other vertex of displacements 2a,2a−1. Give all eight edges
gain 2. Both graphs are primitive. Each ready vertex admits
one move of each advance generically. The delayed support is

  R_i → R_i,   R_i → D_i,   D_i → R_(1−i).

The two transfers from R_i have weight p=2−λ and the forced
continuation has weight zero. A literal contact can activate
both options for one advance. For a pair with displacements
d and d−1, where d={m a}, its meeting point z=1−d has both
legal arrivals 1 and 0 after m columns, with one entry counted.

At L=4 all ordered pairs are connected. Distinct tracks have
a path through a ready track in at most three steps and can
pad at a ready loop. A dummy returns to itself around the
four-step cycle, and a ready track can loop four times. The
product is identically zero at λ=2. At p>0 its ready-to-ready
diagonals equal 4p and its off-diagonals equal 3p, since a
crossing replaces two unit columns with a single entry. At
p<0 the diagonals equal 2p, by two crossings, and the
off-diagonals equal 3p, since one crossing is required.
The ready rectangle therefore isolates λ=2.

For every L≥4 full support persists by the nonempty one-step
columns. At p>0 the optimal entry counts are L on the diagonal
and L−1 off it. At p<0 the smallest entry count uses the
largest crossing count allowed for the endpoint parity.
The two parities use floor(L/2) and floor(L/2)−1 crossings,
respectively, and so differ in entry count by one. The
rectangle isolates the same price for every L≥4. At L<4 a
dummy cannot return to itself. Thus the isolated price persists
at all full-support horizons.

Each physical spatial step gains at most 2, giving V_n≤2n
from the original initial scores. From the exact physical start
z=1/2, legal unit loops stay NC indefinitely along the irrational
orbit with gain 2 per edge. The terminal-minimum correction is
at most 1/4, giving V_n≥2n−1/4 and V=μ=2. One can also take a
legal crossing of advance two and follow the orbit from the new
vertex. This is the independent two-vertex construction in
[6], with its literal contacts retained by §2.

12. Independent checks of literal crossings and a strict value

12.1. A generic two-column guarded crossing

Take a=sqrt(2)−1, U=h=1, c=1/2, ℓ=1−2a and b=1−a.
At each of two vertices A,B use the three loops of §8.1 with
k=1/32. Add A→B with D=2a and B→A with D=−2, both with g=0.
The first added edge crosses forward from A to B by a two-column
guarded block. The second is a strict lower reset everywhere.
The Alice graph is primitive. Each component's internal horizon
is three by §8.1.

From (A,0), take 17 internal unit steps to −24+17 sqrt(2)
in (0,ℓ/2), then the guarded block to (B,−26+19 sqrt(2)).
Take 11 internal unit steps there to −42+30 sqrt(2) in (b/2,b).
These two chosen terminal phases are R^17(0) and R^30(0)
on the same orbit, with the crossing itself advancing two
columns. The NC prefix takes 30 virtual columns and 29 actual
edges. The final B→A strict exit reaches (A,0) in one more
actual edge, giving a segment of actual duration 30. These
are the exact sample runs of [4, §5].

12.2. A backward three-column crossing at literal contact

Take α=3 sqrt(2)−4, U=1+3α and h=1, c=U/2. At A and at B use
the internal NC loops of §8.3, namely D=α−1,α,α+1 with g=0
and D=1+2α with bonus k_A=1/16 and k_B=1/32, respectively.
Their exact internal L=5 certificates each have 13 phase cells
on I=[−1/8,1/8]. The roots are α k_i/(1−α). Add A→B with
D=α−1, B→A with D=U, and a reset-only loop D=−3 at each
vertex, all with g=0. The Alice graph is primitive.

The B→A edge is NC exactly at z=0, arriving at z=U after
three columns. Its dummy phases are α and 2α and its arrival
phase is 3α. In the virtual-track partition the two dummies
may lie in B, giving a backward transfer on the final literal
step. With guarded blocks it is a literal backward block.
Both formulations retain this contact in the full literal DP.
For z>0 the same edge is a strict upper exit to (A,U) in
one actual edge.

Starting at B and the physical midpoint U/2, take B's D=−3
loop to reach (B,0). From that seed take the contact B→A and
then A's D=−3 reset. The segment from (B,0) to (A,0) takes two
actual edges, with a three-column NC prefix and segment gain
(U−3)/2. Dropping the literal backward transfer makes this
reset-pair family empty, since the only remaining move from B
to A is a strict upper exit. The independent audit compared
the exact clipped updates and original Bob terminal minima
through the contact and exit. This fixture gives a reachable
literal seed where imposing the generic order on the head
changes the answer. [4, §5]

12.3. A four-loop interval certificate with V strictly above μ

Use one Alice vertex, h=U=1, c=1/2, a=α=sqrt(2)−1,
ℓ=1−2a and b=1−a. Take the following four loops.

  loop       A       B       C       D
  D_e        a       a−1     2a      2a−1
  m_e        1       1       2       2
  g_e        1       1       9/8     0

The primitive physical input and 59-edge witness come from [7].
The reset suprema and exact optimum below come from its
independent reanalysis in [4, §6]. In particular g_C=9/8 is the
mean fee before clipping. Its physical gain at z=1 is 9/8−a.

For generic θ the one-step matrix on the ready and dummy tracks
is [[u,w(θ)],[0,−∞]], with u=1−λ. Here w=9/8−λ on the high
arc (0,ℓ) and w=−λ on the rest. The two-step rectangle defect
is max(0,w(θ)−2u), which vanishes on the low arc throughout
I=[3/4,5/4] and is max(0,λ−7/8) on the high arc. Consecutive
generic phases cannot both be high. A low-first pair gives
a full finite rank-one two-step subproduct in every three-step
window, and the remaining step preserves this property by its
nonempty rows and columns. So L=3 passes throughout I. The audit
found eight matrix cells and the price breakpoint 7/8. The
L=2 certificate holds at 3/4 and fails for λ>7/8 in I.

Against two unit steps, a high long edge has surplus λ−7/8.
A low long edge is dominated by the two units throughout I.
High opportunities never overlap and their frequency is ℓ.
This gives the full formula on I,

  η(λ)=1−λ+ℓ max(0,λ−7/8),
  μ=(15+sqrt(2))/16,    S=(1+sqrt(2))/16,    μ−1=ℓ S.

At the root both advances occur with positive density. The
cut ℓ=R^(−2)0 is in the zero cut's orbit class. The centered
emission and the scalar cocycle have the same jump sums by
the bounded-sum argument of §8.1, so all jump-class sums vanish.

For a direct reset calculation, for integer N≥2 set
θ=R^N(0) and index the literal boundary seed by P∈{0,1}.
The maximum adjusted gain of a complete NC prefix of N
columns is

  W_P(θ)=S(2θ−1_[a,1)(θ)−P).

This follows by summing 1_[0,ℓ)−ℓ using
H_0(θ)=−{θ−b}−{θ}, for which H_0−H_0∘R=1_[0,ℓ)−ℓ
off the cuts. Subtract the lost time-zero high opportunity
at P=1 and any high entry in the last column, which cannot
finish by N. At N=0 the gain is zero and at N=1 it is 1−μ.
The audit checked this expression by an independent ready-state
DP through column 80 from both seeds.

For the unit lower exit B the affine candidates at a^− and
b^− differ by T=S(2a−ℓ)−ℓ/2=(−21+15 sqrt(2))/16>0 in favor
of a^−. At that first limit the adjusted cap is T−P S.
The low long exit D gives a smaller cap. For the upper exits
A and C the C limit at ℓ^+ dominates and gives S(1−P).
Comparing the early literal exits at N=0,1 leaves the cap
values unchanged and gives one attained cap, from upper seed
1 to lower seed 0 via BB. In boundary order (0,1),

  E = [[T,S],[T−S,0]],
  attained = [[false,false],[true,false]].

For the original 59-edge strict lower witness, start at 0 and use

  CBABCBABCBABABCBABCBABABCBABCBABCBABABCBABCBABABCBABCBABCBB

The first 58 moves are NC. The last B starts at −100+71 sqrt(2),
has raw coordinate −102+72 sqrt(2)<0, and strictly resets to 0.
The counts of A,B,C are 16,30,13. Thus the NC prefix has 71
virtual columns and the full duration is 59 actual edges.
The clipped recurrence and the original two terminal minima
give total spatial gain 77/8+36 sqrt(2) and excess
(517 sqrt(2)−731)/16>0, since 2·517²−731²=217. Repetition
gives the physical lower rate L_0=(77+288 sqrt(2))/472>μ.

Every simple reset cycle has excess at most 0 or T by E,
so any simple cycle with rate at least L_0 has total actual
duration at most floor(T/(L_0−μ))=84. For each boundary seed
enumerate the best NC prefix gain at each exact coordinate and
each actual depth up to 83. Test every strict exit and record
the best gain for its ordered pair and total actual duration.
Compare the two types of boundary self-cycle and all pairs
of opposite-direction segments of total duration at most 84.
The audit performed this enumeration using separate quadratic
arithmetic. An exact rerun gave these maxima by cycle type.

  reset cycle type        maximum mean gain           actual duration
  lower self-cycle        (77+288 sqrt(2))/472         59
  upper self-cycle        (1233−396 sqrt(2))/656        82
  alternating cycle       (179−54 sqrt(2))/100          25

The maximizing alternating cycle is

  0 → 1   CBABCBABCBABABCBABCBABC   23 actual edges
  1 → 0   BB                        2 actual edges

Each prefix before its final edge is NC. The prefixes have 27
and one virtual columns, respectively. The last raw coordinates
are −40+29 sqrt(2)>1 and −3+2 sqrt(2)<0. The spatial gains
are 177/4−29 sqrt(2)/2 and 1/2+sqrt(2), confirmed using the
original Bob terminal-minimum recurrence. Thus the exact rate is

  V=(179−54 sqrt(2))/100 > L_0 > μ.

For the upper bound, remove simple cycles from any reset chain.
All cycles below L_0 already obey this rate bound. All others
were included under the 84-edge cap. The initial and terminal
pieces have bounded excess at μ, and the remaining simple label
path has bounded total excess. The lower bound follows by
repeating the listed 25-edge cycle, with the free-score comparison
of §2 valid at every horizon.

12.4. Direct check of the unattained equality caps

For the narrow k=1/32 fixture of §8.1, put a=α, ℓ=1−2a,
b=1−a and S=k+μ=(1+sqrt(2))/64. The adjusted gain of a
complete NC prefix from boundary seed P∈{0,1} has the same
formula W_P as in §12.3 at N≥2. Its unit baseline is now −μ
with μ=ℓ S. At N=0 the gain is 0 and at N=1 it is −μ.
The orbit at N≥2 avoids 0,ℓ,a,b.

For the lower exit the unit edge of displacement a−1 adds
−μ−(b−θ)/2 for θ<b. The pieces have positive slope and
the candidates are a^− and b^−. Their difference is
S(2a−ℓ)−ℓ/2<0, so b^− gives the cap −P S. For the upper
exit the positive unit edge gives −P S as θ→b^+, and the
long edge gives S(1−P) as θ→ℓ^+. The long-edge objective
decreases between cuts and jumps down at a, so it gives
the upper cap. The exact exits at N=0,1 are strictly below
the respective caps. All four winning limits come from
nonconstant affine pieces, giving [[0,S],[−S,0]] with every
entry unattained. Every cycle in the graph of suprema has weight
zero. This is the independent reset calculation in [4, §4].

13. Sources and exact replay evidence

[1] Tom Meyerovitch and Aidan Young, Rationality and computability
of the covering radius for sofic shifts, arXiv:2603.21449v1,
22 March 2026. Section 2.2 gives the graph conventions with
parallel edges and self-loops. Section 4 gives the offline
max–min in the display preceding (6) and its limit in (6).
The display places Bob in G, as used here. Question 6.1
asks for a terminating exact algorithm and quadratic-field
membership for arbitrary primitive graphs and K-valued fees.
https://arxiv.org/html/2603.21449v1#S2.SS2
https://arxiv.org/html/2603.21449v1#S4.E6
https://arxiv.org/html/2603.21449v1#S6.Thmlemma1

[2] ../q61-weighted-strip-sshx-20261201/proof.txt, §§2–8,
and its replay.py. The unit-advance proof supplies the
spatial, scalar jump and reset arguments extended here using
the delay-track count identity (1).

[3] ../q61-reducible-marked-rotation-20261201/manuscript.txt,
Theorem 2.1 and §§2.1–2.5. It supplies the unit-advance ordered
component proof and the successive phase choice on one orbit.

[4] proof.txt and independent audit.txt in this directory.
The bracketed variable-advance theorem and the single-component
replay originate in proof.txt. The independent audit establishes
the precise obstruction to splitting generic delay chains,
the guarded-block correction and contact checks (§5), and
computes the contrasting physical optimum (§6).

[5] ../q61-detectable-single-price-synchronization-20261201/proof.txt
and its independent audit.txt, §§1–5 for the pointwise theorem,
§5 for the subcritical estimate, and §6 for the four-loop
isolated-price construction and verification. Its replay.py
implements the fixed-horizon finite affine solve on that fixture.

[6] ../q61-detectable-single-price-synchronization-20261201/isolated-fixture.txt.
The two-vertex constant-gain construction isolates the price 2
at every horizon with full support.

[7] ../q61-variable-advance-physical-fixture-20261201/proof.txt
and strict-cycle.txt for the physical four-loop input and the
59-edge strict lower witness. The full price function across
the breakpoint and the exact 25-edge optimum are from [4, §6].

The independent variable-advance audit matched python3 -B replay.py
with replay.log byte for byte, as did the rerun for this manuscript.
Its finite checks in the order of §8 were

  fixture                    rank cells  direct Bob  NC samples  block/cap
  narrow equality                 8           360          7          —
  narrow strict                   8           360          7        5/98
  wide nonzero jump class        20         2,340         17       17/366
  wide literal advance three    15         4,662         19       17/200

The direct enumeration covers 7,722 comparisons across all
four cases. The NC samples compare literal and delayed states
through five actual edges. The block lengths are virtual
columns and each cap bounds actual total reset-cycle duration.
The audit also derived all four unattained equality suprema
directly and checked the equality and contrasting NC prefix
formulas through column 80 from both seeds. The guarded-block
extension has the proof in §7 and the exact crossing and contact
checks in §§12.1–12.2. The prior unit-advance acyclic replay
passed on rerun, including 2,180 direct comparisons and 52
finite reset-pair checks through actual duration 2048.

The four-loop pointwise replay was rerun using
python3 -B ../q61-detectable-single-price-synchronization-20261201/replay.py.
It recovered 1+sqrt(2) directly from the physical loop inputs
and supplied L=6, with 13 generic matrix cells, 14 scalar
cells and 12 price mesh points. It confirmed the obstructing
rectangle and both literal contact directions at both advances.
Independent Bob-walk enumeration agreed with the clipped
recurrence on all 340 Alice words of lengths one through four.
The replay uses the ordered quadratic arithmetic of [2] and
constructs its own physical delayed products and joint affine
solve. The independent audit also ran the variable-advance
reset computation at the recovered singleton and verified the
four reset suprema and attainment flags. The constant-gain
fixture has the direct support and rectangle proof in §11.2,
with a further in-memory check of the delayed product at L=4
and direct Bob comparison. In-memory checks also reproduced
the crossing times in §§12.1–12.2 and the exact 84-edge scan
in §12.3.

The SHA-256 identifiers of the audited local inputs and output are

  proof.txt   fe2104ed3b013b42411ec608653b06cbf960f494feaf46c22750143393352caa
  audit.txt   434e6f0622d2acfee908c8b135837a3cf42a97ab6093bf418243d5bf2f5856f5
  replay.py   e0a1459f48287edb49af28dc4e30f3499f7998728cdc7ea2d9838dcb6fc3d816
  replay.log  593d947514d4466ca134c2f375b5e21b4ed06e8e1a8481b0bdbfadf04254ea07

The local primary-source HTML used by the independent audit is
../q61-nondiscrete-two-coordinate-next/independent-review/primary.html,
SHA-256 584c699f38874f3bb2ee38ae7ee13a51c831685f994fbf3894b3280362f28543.
