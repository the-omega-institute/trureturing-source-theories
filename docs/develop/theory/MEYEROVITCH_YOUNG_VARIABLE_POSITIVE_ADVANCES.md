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
## 14. Signed advances and stationary periods

Use the offline game [1, equation (6) and Question 6.1] of §1. Alice
chooses her entire walk in the primitive graph $H$ before Bob minimizes
over his entire walk in $G$. Both players have free endpoints. Keep
the complete two-state Bob graph and fee $f_i(e)+c\mathbf 1_{i\ne j}$,
with fixed $c>0$ and all data in $K=\mathbb Q(\sqrt 2)$. In §2's
coordinates the literal start is $(a_0,a_1)=(0,0)$, or $z=U/2$ with
score mean zero. An edge has output $z'=\operatorname{clip}(z+D_e,[0,U])$
and gain $q_e(z)=g_e-h|z+D_e-z'|/2$. At the final score the free
terminal minimum is the accumulated gain minus $|hz'-c|/2$. The
comparison of §2 bounds the difference between the original payoff and
the spatial gain of the same word from any virtual start by $c$.

For every eligible edge $|D_e|\le U$, write $D_e=k_e+m_e\alpha$ with
$k_e,m_e\in\mathbb Z$ and common irrational $\alpha\in K$, $0<\alpha<1$.
The closed no-clipping (NC) guard is $0\le z+D_e\le U$. The complementary
strict inequalities define resets. Each reset, including a strict use
of an eligible edge, has actual duration one. The boundary labels
$(v,z)$, $z\in\{0,U\}$, retain their vertex and endpoint even when their
phases agree. Let $A_n$ be the best free-start NC gain at actual duration
$n$, with $A_0=0$. A word's feasible starting interval is the intersection
of $[0,U]$ with its translates by the negatives of the prefix displacements.
This gives an exact finite computation of $A_n$, including singleton
intervals. Splitting words gives subadditivity and
$\mu=\lim_n A_n/n=\inf_{n\ge1} A_n/n$ when all horizons are feasible.
The score comparison gives $V\ge\mu$.

**theorem 14.1 (strictly positive cycle totals).** Suppose every directed
cycle of eligible edges has positive sum of its $m_e$. Choose integers
$s\ge1$ and $\pi(v)$ with $M_e=sm_e+\pi(\operatorname{dst}e)-\pi(\operatorname{src}e)\ge1$.
Use the residue-zero returns below. For supplied $L\ge1$, require a
nonempty active residue-zero carrier in every generic fiber and full
support and additive rank one on every generic $L$-return rectangle
at the free actual-edge mean. The fixed-$L$ certificate is decidable
without supplying the mean. On success it computes $\mu,V\in K$ with
all literal contacts and strict resets.

For a simple eligible cycle $C$ put $m(C)=\sum_{e\in C} m_e$. The least
possible subdivision is
$$
s_{\min}=\max\bigl(\{1\}\cup
  \{\lceil |C|/m(C)\rceil : C\text{ simple eligible cycle}\}\bigr)
  \le |A|,
$$
where $A$ is the vertex set of $H$. Summation gives necessity. For
sufficiency assign the reversed constraint arc of $e$ weight $sm_e-1$.
Every reversed cycle has nonnegative weight. Distances from an added
zero-cost source give integral $\pi$ satisfying
$\pi(\operatorname{src}e)-\pi(\operatorname{dst}e)\le sm_e-1$.

Put $\beta=\alpha/s$ and use the shifted score $X=z+\pi(v)\beta$ in
$I_v=[\pi(v)\beta,\pi(v)\beta+U]$. The new displacement is
$\Delta_e=k_e+M_e\beta$. Use §2's delayed transfer with these intervals
and advances and with $R\theta=\{\theta+\beta\}$. A ready track over $v$
has residue $\pi(v)\bmod s$. A dummy $(e,j,a)$ at offset $a$ has residue
$\pi(\operatorname{src}e)+a\bmod s$. Its backward-recovered source
$X_0=j+R^{-a}\theta$ and committed target $X_0+\Delta_e$ satisfy the
original shifted interval guards. Every transition advances the
residue by one. Thus $s$ columns return to residue zero and rotate
by $T\theta=\{\theta+\alpha\}$. The return matrix $B_\theta$ maximizes
over legal intermediate tracks, with $g_e-\lambda$ charged at entry
and zero on continuation. The one-step cuts $C_0$ include shifted
ready endpoints, entry and carry cuts, the seam, and their translates
for backward reconstruction and delays. A return window includes
$\bigcup_{0\le i\le s}R^{-i}C_0$, including its terminal fiber.
Generic itineraries avoid all tested cuts, including both endpoints.
At singletons use the literal closed guards.

Full generic $L$-support implies a finite entry in each generic
one-return row and column by using that return first and last.
It supplies a track on a complete return at each intermediate
residue of a generic itinerary. Individual tracks outside residue
zero can have empty rows or columns. The forced residue advance
precludes full support on an all-residue rectangle when $s>1$.
Test nonemptiness before the rectangle identities so the scalar
maxima are defined.

For $t$ virtual columns and $j$ charged entries, the remaining delay
$d$ of §2 satisfies $t=\sum M_e+d(\mathrm{start})-d(\mathrm{end})$.
For $N$ returns and $M=\max_e M_e$ this gives
$$
\max(0,(sN-M+1)/M)\le j\le sN.
$$
Drop a leading forced continuation and finish a charged terminal
delay at zero further cost and zero further entries. A fragment
confined to an initial delay realizes the empty physical word.
Each correction uses at most $M-1$ columns and preserves the recorded
gain and actual time. A literal path has at most $s-1$ steps before
its first residue-zero slice and after its last one. Paths with no
slice or no full return use bounded direct fragments.

**theorem 14.2 (nonnegative cycle totals).** Suppose every eligible
Alice cycle has nonnegative column total. Use the nonnegative
reweighting and stationary threshold $z_*$ below, assume a generically
legal positive entry, and supply $L\ge1$. Require every generic fiber
to be nonempty and every generic $L$-column product of closure-and-advance
matrices to be full and additive rank one at one of these prices.

- In (a) the price is $\lambda\ge z_*$ with advancing mean $\eta(\lambda)=0$.
- In (b) the price is the finite $z_*$ with $\eta(z_*)<0$.

This certificate is decidable. In (a), $\mu=\lambda$. In (b), $\mu=z_*$.
The test computes $\mu,V\in K$. A stationary tie at $\eta(z_*)=0$
belongs to (a).

Use reversed weights $m_e$ in the shortest-distance construction.
The advances $N_e=m_e+\pi(\operatorname{dst}e)-\pi(\operatorname{src}e)$
are nonnegative and $X=z+\pi(v)\alpha$. At fixed phase, freeze
the $N_e=0$ graph on active ready tracks in each open cell and literal
singleton. Let $z_*$ be its greatest simple-cycle mean over all cells,
or $-\infty$ if none exists. A frozen cycle returns to the same row
and vertex and repeats at that exact score. The phase test enforces
zero net physical translation and the common closed guard. A
stationary period can occur at a singleton contact.

At $\lambda\ge z_*$, remove zero-column closed subwalks of nonpositive
adjusted weight. Each best closure entry is attained by a simple
path of length at most $r-1$, including the empty path, where $r$
counts ambient ready tracks. The closure $Z_\theta$ charges
$g_e-\lambda$ per actual zero edge and acts as identity on dummies,
with no ready–dummy entries. In source-row convention use
$C_\theta=Z_\theta M_\theta$ with the delayed positive transfer
$M_\theta$. Allow a terminal $Z_\theta$ at ready, including at column
zero and at literal delay completion. The generic cuts now include
zero-edge guards. The start and end delay corrections of Theorem 14.1
apply, preserving every charged terminal entry. With
$M=\max_{N_e>0}N_e$, a realizing $N$-column path has between
$\max(0,(N-M+1)/M)$ and $N$ positive entries and at most $rN+r$
actual edges after simple closures. Every original NC word of $n$
edges satisfies $N\le Mn$, even with repeated stationary cycles.
At its price the compressed optimum bounds that word's excess above.

**Proof of the price tests and the mean in Theorems 14.1–14.2.**
Use §10 with $B$ and $T$ in Theorem 14.1, and $C$ and rotation by
$\alpha$ in Theorem 14.2. Entries are the finite envelopes of
$G_j-j\lambda$ indexed by actual entry count, including every zero
edge in Theorem 14.2. Support is price-independent. With $S_j$ the
unrestricted maximum of $j$ factors starting $L$ factors before
$\theta$, put $\rho_\lambda(\theta)=S_{L+1}-S_L$. At a rank-one price
the first-$L$ and last-$L$ groupings give (2) for the normalized row
$p_\lambda$. Refine by the preceding $L$ factors and the current
factor and integrate the open-cell step values to get $\eta(\lambda)$.
Solve the rectangle equations and $\eta=0$ on the closed common
affine price cells in $[\min_e g_e-1,\max_e g_e+1]$, intersected
with $[z_*,\infty)$ when $z_*$ is finite in Theorem 14.2. Include
every breakpoint. Branch (b) uses a direct test at $z_*$. All
calculations are over $K$.

Between synchronized prices the same finite path families give
secant slopes in $[-s,-s/M]$ for the return mean, and an upper
secant slope of $-1/M$ for the closure mean. For returns one can
sharpen the interval to $[-s/M_{\min},-s/M_{\max}]$ using the extreme
simple eligible Alice cycle means of $M_e$. The charged edges form
an Alice walk. Erasing cycles leaves at most $|A|-1$ edges and the
delay identity absorbs the endpoint error. The asymptotic count
per return is between $s/M_{\max}$ and $s/M_{\min}$. Thus a certified
zero is unique and in $K$. A negative advancing mean at $z_*$
excludes a certified zero at any larger price.

By §3 a synchronized price has uniform literal upper bound
$(\eta+\epsilon)N+C_\epsilon$ per $N$ factors, with bounded end
fragments. Mark factors meeting a base cut and allow $L$ steps for
a new profile on each intervening run. Each base cut occurs at
most once on the factor orbit. In Theorem 14.2 the finite closure
also bounds the gain of arbitrarily long waits at that phase. A
generic orbit has a tight infinite ray by maximizing predecessors
in (2) and finite branching as in §3. At zero integral the ray
gives adjusted gain $o(n)$ at actual horizons, using the entry
bounds and bounded closure lengths, and the literal bound gives
the matching upper rate since virtual length is at most $Mn$.
In Theorem 14.1 either nonzero sign of $\eta$ gives the same strict
sign for $\mu-\lambda$ by the two-sided time conversion. This proves
equivalence to the test at the unknown mean. In branch (b) the
literal bound is $-\delta N+C$ for effective $\delta>0$ in virtual
columns. This bounds the excess of every original NC word at $z_*$,
even on stationary runs. A maximizing frozen cycle proves $\mu=z_*$.

**Literal resets in Theorems 14.1–14.2.** At a zero integral use
§4 on the scalar step function with rotation by $\alpha$. For a
jump class modulo $\mathbb Z+\mathbb Z\alpha$ with nonzero total $J$
and index width $w$, the $q$-term sum has at least $q-w$ jumps of
size $J$. Quadratic norm separation gives spacing at least $\kappa/q$
between distinct translated cuts and hence an $L^1$ lower bound
$|J|\kappa(q-w)/(4q)$. This contradicts a bounded forward supremum
by the measurable coboundary argument of §4. Search for large
positive surplus on open itineraries. Complete a charged terminal
delay and close the physical Alice word with a primitive connector
as in §4 to obtain a strict literal lower rate $L_0>\mu$.

When all jump sums vanish, the cumulative jumps of §4 give a bounded
piecewise-affine $H$ with $\rho=H-H\circ T$, with $T$ the rotation by
$\alpha$. In Theorem 14.1 take the literal seed $X_P=z_P+\pi(v)\beta$
to its first residue-zero slice after $a\equiv-\pi(v)\pmod s$,
$0\le a<s$. Test every earlier exit. The slice may contain only
dummies or be empty. At slice $k\ge0$ propagate another $b$ steps
for each $0\le b<s$ and test exits from reached ready tracks at time
$a+sk+b$. The physical score there is $j+R^b\theta-\pi(u)\beta$.
In Theorem 14.2 start at the single literal seed and apply terminal
$Z$ at the exit column. Test each final edge with its original
displacement, strict inequality and overshoot, subtracting $\mu$ once.

Include every strict-exit and carry cut, with the $R^{-b}$ pullbacks
for returns. In shifted ready coordinates the exit boundaries have
phases $\{\pi(u)\beta-D_e\}$ and $\{\pi(u)\beta+U-D_e\}$ in Theorem 14.1.
Use $\alpha$ instead of $\beta$ in Theorem 14.2. Refine also by
profile and scalar cuts and the cuts of $H$ and $H\circ T$ where used.
Compute every hit on a seed's factor orbit by comparing the
$\sqrt2$ coefficients and testing the rational remainder modulo one.
Evaluate the literal prefix and all exits before a cutoff past the
last hit with $L$ further generic factors. A dead row stays dead.
Otherwise all active tracks are reachable on the remaining open
itinerary. At zero integral the row there has exact form
$K_P-H(\theta)+p_i(\theta)$. After the finite terminal operations
each exit candidate is affine on its open cell. Density gives the
larger one-sided endpoint limit as its supremum. An early literal
record or a constant maximizing open-cell candidate gives attainment.
An excluded contact contributes only its limit to this calculation.

In branch (b), test existence by the same literal prefix and open
exit cells after synchronization. Every nonempty eligible open cell
is visited by density. For each feasible pair obtain a finite
witness of excess $B_0$. The bound $-\delta N+C$, including terminal
closure and the strict edge in $C$, discards $N>(C-B_0)/\delta$.
The inclusive search gives an attained maximum even when extra
stationary cycles preserve the excess at fixed virtual length.
The reset-label test and strict exact value calculation are in §16.

## 15. Mixed-direction strips

**theorem 15.1 (finite frontier and single-vertex separators).** With
arbitrary signed $m_e$, each bounded induced strip interval admits an
exact finite-state weighted frontier transfer for simple paths and
simple cycles. Suppose a supplied phase-cell set $C$ with endpoints
in $K$ and one designated track at each of its phases satisfy the
following conditions, including at literal singletons.

- Every orbit has a selected column in each $B\ge1$ consecutive
  columns. Each designated track is active. No edge skips a selected
  column and every intercolumn edge incident there uses that track.
- Between successive selected columns there are directed crossings
  both ways using only the designated tracks at the two ends.

This geometric certificate is decidable by finite local tests and
gives $\mu,V\in K$, including the strict-reset branches. It permits
cycles of opposite signed totals in the same strip component.

For phase $\theta$, column $b\in\mathbb Z$ has phase
$\theta_b=\{\theta+b\alpha\}$. A track $(v,j)$ there represents score
$j+\theta_b\in[0,U]$. An eligible edge moves to column $b+m_e$ and
adds $k_e+\lfloor\theta_b+m_e\alpha\rfloor$ to the row, with the closed
guard. Irrationality makes the full column–vertex–row state unique
for each $(v,z)$ on that orbit. Put $J=\max(1,\max_e|m_e|)$ and let $D$
bound the number of tracks per column. A bounded window is computed
on the finite refinement of guard and carry cuts, with literal
tests on singletons. Test the gap condition by the cover by
$R^{-i}C$ for $0\le i<B$, where here $R\theta=\{\theta+\alpha\}$.
It gives $|C|\ge1/B$. Examine radius $J$ for incidence and skipping
and windows of span at most $B$ for the two reachability tests.

In the frontier transfer introduce a column and decide each labelled
edge at its larger endpoint column, including loops and parallel edges.
Forget vertices once their last possible incident edge has been decided.
At most $(J+1)D$ vertices are present. Record selected vertices, partial
in/out degrees at most one, the partition by weak connectivity through
processed edges, and in path mode the unique source and sink roles.
Apply final degree tests at forgetting, with $(0,1)$ at the source,
$(1,0)$ at the sink and $(1,1)$ elsewhere. A loop increments both
degrees. Preserve equivalences through forgotten vertices. A part
can lose its last representative only as the sole selected component.
Seal it and forbid further selections. Accept a single sealed
component with the required endpoint roles. The degrees and
connectivity give exactly one simple directed path or one simple
cycle by following successors. Conversely each such path or cycle
passes these tests. Test empty paths separately. Each selected
edge contributes $(1,g_e)$. Keep the exact duration/gain pairs, the
best intercept by duration, or the envelope $\max_d(G_d-d\lambda)$.
The frontier control states are finite while the gain and duration
records can grow with the window.

In a general signed strip, deleting repeated full vertices gives
$\mu$ as the maximum of the supremum of simple-cycle means and the
limiting supremum of simple-path means as span tends to infinity,
over all phases. A simple path of span $S$ has at most $D(S+1)-1$
edges, and $S\le Jn$ for $n$ edges. At any price above both terms,
cycles and sufficiently wide paths have nonpositive excess and
the bounded-span remainder has bounded excess. Repeated cycles and
paths of unbounded span give the reverse inequality by subadditivity
of $A_n$. Empty contributions have value $-\infty$.

Under the certificate, partition into intervals between consecutive
selected columns with their designated end vertices, and same-column
graphs at selected columns. Assign loops at a designated vertex to
its same-column graph. The pieces meet only at designated vertices.
A simple cycle lies in one piece. A simple path meets consecutive
designated vertices in monotone order, with two bounded end fragments.
Each piece has at most $D(B+1)$ vertices. Let $z_{\rm loc}$ be the
greatest local cycle mean over all types including singletons. At
the left phase $\theta\in C$ of each interval piece, let
$F_\pm(\theta,\lambda)$ be the best adjusted simple crossing in the
indicated direction. Extend both by zero off $C$. The envelopes on
$C$ have durations from $1$ to $D(B+1)-1$. Their integrals
$\eta_\pm(\lambda)$ are continuous piecewise affine over $K$, with
decrease at least $|C|$ per unit price and opposite weak signs at the
extreme eligible edge gains. Compute their unique zeros $\mu_\pm$.
Then
$$
\mu=\max(z_{\rm loc},\mu_+,\mu_-).
$$
Both directions sum their own signed rewards anchored at the left
column of each piece. Maximizing crossings concatenate. Uniform
denominator-block averaging bounds crossing excess at $\mu$ by
$\epsilon S+O_\epsilon(1)$ for span $S$. End pieces and literal
cut hits add bounded error. Cycle deletion and $S\le Jn$ prove the
upper rate in actual time. A long maximizing crossing at its
directional root takes at least $S/B$ edges, so its $o(S)$ excess
proves the directional lower rate. Repeating a local cycle gives
the remaining lower term.

At $\mu$ apply §14's jump test to each direction with zero integral.
A nonzero class sum gives unbounded positive NC excess by concatenating
crossings and trimming to selected endpoints at bounded cost. The
primitive connector gives $L_0>\mu$. Otherwise critical crossing
sums telescope with transfers $H_\pm$. A negative-mean direction
has effective upper bound $-\delta S+O(1)$, $\delta>0$. Thus all
NC words have bounded excess above at $\mu$.

For each literal seed delete nonpositive centered NC cycles from a
reset prefix. This preserves the strict exit at the same physical
vertex and score. Include the crossing, separator, transfer, carry
and strict-exit cuts, and the pullbacks needed for the finite terminal
windows. Find all integer hit columns on the seed's orbit. Choose
selected columns $b_-<0<b_+$ strictly outside the seed and hit range.
Enumerate simple paths ending in the core $[b_-,b_+]$ using the next
selected column beyond each end. Going farther would repeat an
outer designated vertex before reaching the endpoint. Compute the
finite optimal heads to the two core gates.

A tail consists of its head, complete crossings and a terminal
fragment. Anchor a right interior endpoint at the piece's left
gate and a left endpoint at its right gate. The terminal path may
visit the opposite gate and return within the piece before the
strict exit. At a selected-column endpoint use its same-column
graph. At the first tail anchors keep only outside-core endpoints.
The pieces used meet only at their joins, so the maxima concatenate.
For anchor $r$ the critical crossing sum is
$H_+(\theta_{b_+})-H_+(\theta_r)$ on the right and
$H_-(\theta_r)-H_-(\theta_{b_-})$ on the left. Add the locally affine
terminal candidate with its literal strict guard and one-edge
charge. Each orbit tail is dense, giving exact one-sided affine
endpoint suprema. In a negative direction an absent head or empty
open exit family makes the tail infeasible. Otherwise find a finite
record by density and use the negative span bound to discard
anchors unable to match it. The finite core handles the actual cut
hits. The reset-pair suprema thus lie in $K\cup\{-\infty\}$.

## 16. Exact reset-cycle bound in actual time

In the bounded-excess branches of §§14–15 put an edge of weight
$E(P,Q)$ on the boundary label graph for each finite reset-pair
supremum, centered at $\mu$. A positive simple label cycle gives
compatible literal segments of positive total excess by approximating
each weight within half the cycle margin divided by its length.
Their repetition supplies $L_0>\mu$. If there is no positive cycle,
cycle deletion leaves at most $2|A|-1$ bounded inter-reset segments.
The initial NC piece and terminal suffix have bounded excess, as
does the one final reset on the initial piece. Thus $V=\mu$.
The test permits unattained suprema.

In every strict branch choose $\mu<b<t<L_0$ in $K$. Search for an
actual horizon $N$ with $A_N\le bN$, using the closed word test
of §14. Convergence to $\mu$ proves termination. Set
$$
K_1=\max_{0\le d<N}(A_d-bd),\qquad
K_2=K_1+\max(0,\max_e g_e-b).
$$
Subadditivity gives $A_n\le bn+K_1$, and a segment of actual
duration $d$ has gain at most $bd+K_2$. The uniform literal virtual
bounds in the delay cases give the same form directly at per-column
error at most $(b-\mu)/M$. In the return case let $K_B$ count the
return cuts, $W=\max_e|g_e-\mu|$ over eligible edges, and
$F=\max_I|\rho(I)|$, $D_\rho=6\sum_I|\rho(I)|$ on scalar open cells.
For a convergent denominator $q$ with $D_\rho/q\le s\epsilon$,
a literal path of virtual length $t_v$ has adjusted gain at most
$\epsilon t_v+C_\epsilon$, where
$$
C_\epsilon=[2(s-1)+sK_B+sL(K_B+1)]W+(K_B+1)qF.
$$
The grid discrepancy is at most six visits per interval per
denominator block. The terms bound the end fragments, cut returns,
synchronization and scalar remainders. Greedy decomposition into
convergent-denominator blocks also gives $O(\log(2+t_v))$ excess,
since the quadratic rotation has effectively bounded partial
quotients. In the stationary case the
actual bound permits arbitrary repeated stationary cycles because
closure at $\mu$ can only improve their adjusted gain.

Any simple reset-label cycle of rate at least $t$ has total actual
duration at most
$$
\left\lfloor\frac{2|A|K_2}{t-b}\right\rfloor .
$$
Enumerate literal physical NC prefixes and strict exits through
this inclusive cap, retaining the best gain at each pair and actual
duration. Enumerate simple label cycles within the total cap.
The maximum of $t$ and their rates bounds $V$ above by cycle deletion,
since the remaining pieces have the rate bound $b$ with boundedly
many additive corrections. Since $V\ge L_0>t$, an enumerated cycle
attains the bound. Repeat it and apply §2 to get the exact original
value in $K$.

## 17. Physical fixtures and the fixed-span obstruction

In the fixtures use $h=U=1$, $c=1/2$, $\alpha=\sqrt2-1$, unless a
different interval or rotation is specified. A pair $(D,g)$ denotes
the actual fees $f_0=g+D/2$, $f_1=g-D/2$, with the same switch toll
on both switch edges. The physical midpoint is $z=1/2$.

**Sharp subdivision.** Take a directed Alice $n$-cycle, $n\ge2$.
Its first link has the two displacements $\{-\alpha\},\{-\alpha\}-1$
of advance $-1$, its last link has $\{2\alpha\},\{2\alpha\}-1$ of
advance $2$, and each intervening link has displacement and advance
zero. All these gains are $2$. A displacement-$2$, gain-zero loop
at vertex $0$ makes $H$ primitive and is reset-only. Every simple
eligible cycle has total advance $1$ in $n$ edges, so $s_{\min}=n$.
At $s=n$ use $\pi(0)=0$, $\pi(v)=n+v$ for $1\le v<n$. The advances
are all one and the residues run through $0,\ldots,n-1$. Each
generic residue-zero fiber has one ready track and each return
has weight $n(2-\lambda)$ by the complementary choices, so $L=1$.
From the literal midpoint those choices give return scores
$\{1/2+k\alpha\}$, use a negative displacement on the first
link and have gain $2$ per edge. The upper $q_e\le2$ proves
$\mu=V=2$. Even a change to a common irrational base $\alpha'$
with the same unit row period and real vertex offsets would
have to satisfy $\alpha+\text{integer}=a\alpha'$ with integer
$a\ge n$ if all reweighted integer advances are positive.

**Resets through dummy slices.** On one Alice vertex take
$(\alpha,2),(\alpha-1,2),(2,3),(-2,3)$. Use any $s\ge2$ and
$\pi=r$, $0\le r<s$. For $r>0$ a generic residue-zero fiber is a
single dummy of offset $s-r$. The return completes its edge and
admits the next, giving $2-\lambda$ and $L=1$, $\mu=2$. Both
literal boundary seeds reach a dummy at their first slice
$a=s-r$. Later ready exits require $b=r$. For $r=0$ the slices
are ready and $a=b=0$. After $j\ge1$ NC edges either seed has
score $\{j\alpha\}$. The displacement $2$ and $-2$ resets have
respective excess $(1-z)/2$ and $z/2$, and the other edges have
nonpositive reset excess. All four reset-pair suprema equal $1/2$.
The off-diagonal values are attained at time zero, and the diagonal
values are unattained. Alternating the two reset-only edges realizes
$V=5/2$, the one-edge upper bound. Thus exits at other residues are
essential when $r>0$.

**Support boundary.** With one vertex, one loop of displacement
$\alpha=3\sqrt2-4$, $U=1/3$, $s=1$ and $\pi=0$, the ready arc and its
backward two-step translate are disjoint since $U<2\alpha<1-U$.
The $L=2$ rectangle equations hold vacuously while their scalar
maxima are undefined. For the closure test the same phenomenon
occurs with $U=1/10$, $\alpha=\sqrt2/100$ and $L=10$, even though
the positive loop is legal on an open set. Also, adding a vertex
with shift one to the sharp $n=2$ fixture via reset-only links
of displacement $2$ in both directions preserves the residue-zero
certificate. Its active ready track at residue one has empty
NC row and column, and its reset seed dies before the next slice.

**Stationary threshold with two positive advances.** At each
ordered pair of Alice vertices $A,B$, including loops, put
$(\alpha,1),(\alpha-1,1),(2\alpha,9/8),(2\alpha-1,0)$.
Add $A\to B$ of displacement $1$ and gain $21/16$, and
$B\to A$ of displacement $-1$ and gain $19/16$, both of advance
zero. Then $(A,0)\to(B,1)\to(A,0)$ is a two-edge stationary
period of mean $z_*=5/4$ at closed contacts. Those zero edges
are absent on generic fibers.

Write $\ell=1-2\alpha$, $a=1-\lambda$ and $b(\theta)=9/8-\lambda$
on $(0,\ell)$, $-\lambda$ elsewhere on open cells. A ready source
has weight $a$ to either ready destination and weight $b(\theta)$
to each appropriate dummy. Each dummy goes to its ready
destination at zero cost. In a generic two-step product a ready
source has weights $\max(2a,b(\theta))$ to each ready target and
$a+b(R\theta)$ to each dummy target. The corresponding dummy-source
weights are $a$ and $b(R\theta)$. Thus $b(\theta)\le2a$ gives full
rank one. The high arc is never consecutive, and the low arc
satisfies this inequality at the two prices below. Every generic
three-step product is full and rank one, since each one-step
factor has nonempty rows and columns and one adjacent pair is
rank one.

At $z_*$ the centered gain per virtual column is
$$
\eta(z_*)=-1/4+(3/8)\ell=(7-6\sqrt2)/8<0.
$$
Indeed each available high long edge improves on two units by
$3/8$ and the high entries are disjoint. The low long edge loses
$3/4$ relative to two units. Long and unit entries have positive
densities $\ell$ and $1-2\ell$ per advancing column. Removing
the stationary pair gives NC mean $\mu_{\rm adv}=(15+\sqrt2)/16$
from $\eta(\lambda)=(1-\ell)(1-\lambda)+\ell/8$ near the root.
Changing the two stationary gains to $\mu_{\rm adv}\pm1/16$
gives the separate tie case (a), with both witnesses at that rate.

In branch (b) the potential $F(A)=0,F(B)=1/16$ gives
$q_e-5/4\le F(\operatorname{dst}e)-F(\operatorname{src}e)$, with an
extra loss of at least $1/16$ on positive edges. From $(A,1/2)$
the two-edge stationary word starts with one strict reset to
$(B,1)$ and uses closed contacts thereafter. The actual Bob
minimum at horizon $n\ge1$ is $5n/4-7/16$ for odd $n$ and
$5n/4-1/2$ for even $n$. This gives $V=z_*$. For the literal
exit test at zero columns, from $(A,0)$ use its zero edge and
then the $B\to B$ upper strict unit $\alpha$. This gives
$-3/16-\alpha/2$ at actual duration two. Alternatively the
long wrap from $(B,1)$ enters its paid delay and completes at
$(A,2\alpha)$ after two positive virtual columns.

For an exact check of the strict-pair maxima set $u=\sqrt2$.
The potential bounds every segment of $N$ advancing columns by
$F(Q)-F(P)-N/32$ at price $z_*$. Records through column six give
row caps $18,20,17,18$. The inclusive computation in order
$A0,A1,B0,B1$ gives the attained excesses
$$
\begin{pmatrix}
u-27/16&5/16-u/2&u-31/16&3/8-u/2\\
u-2&1/4-u/2&u-2&5/16-u/2\\
u-27/16&13/8-3u/2&u/2-5/4&5/16-u/2\\
u-7/4&1/4-u/2&u-2&5/16-u/2
\end{pmatrix}.
$$
Each lies strictly below its potential difference.

**Signed separator with a two-column shortcut.** On one vertex
take $(\alpha,2),(\alpha-1,2),(-\alpha,1),(1-\alpha,1),(2\alpha,3)$.
The shortcut skips exactly columns with phase in
$[\alpha,1-\alpha]$. The separator set is
$(0,\alpha)\cup(1-\alpha,1)$, excluding also the seam at zero.
Complementary units cross both ways. Generic omissions are
isolated and the exceptional run $1-\alpha,0,\alpha$ has selected
neighbors, so the sharp gap is $B=4$. A generic shortcut replaces
two units. Thus $\eta_+=2-\lambda+\ell\max(0,\lambda-1)$ and
$\eta_-=1-\lambda$. A cycle with $p$ positive units and $m$
shortcuts has $p+2m$ negative units and mean
$(3p+5m)/(2p+3m)\le5/3$. A shortcut and two reverse units attain
$5/3$ from $1/2-\alpha$, reachable from the literal midpoint by
one reverse unit. The two signs occur in one strip component.
The forward root gives $\mu=(3+\sqrt2)/2$.

For the full game the potential $z/2$ gives
$q_e(z)-(z'-z)/2\le g_e-D_e/2\le 3-\alpha$. The shortcut from
the midpoint resets to $1$ and stays there with gain $3-\alpha$
thereafter. Thus $V=4-\sqrt2>\mu$. At $\mu$ the right crossing
transfer is $H(\theta)=(w-1)\theta-\{\theta+\alpha\}
+w\{\theta-\alpha\}$ with $w=2-\mu$. Its difference under rotation
is the forward excess on open cells. The reverse excess across
$d$ columns is $d(1-\mu)$. The finite core bounded by columns
$-7,7$ on the boundary orbit, with outer columns $-8,8$, and
the one-sided tail limits give excesses
$(u/2,\ 9/2-2u,\ -1/2,\ 4-5u/2)$ in order $00,01,10,11$ with
$u=\sqrt2$. The core maxima in that order are $(u-1)/2$,
$12-15u/2$, $-1/2$, $4-5u/2$ by the finite simple-prefix test.
The left-tail bound $8(1-\mu)+(3-\mu)$ is below all four.
The two right head gains are $9/2-5u/2$ and $4-3u$.
The maximizing local right-tail expressions minus $H$ approach
their suprema as the anchor phase approaches $\alpha$ from below.
They use the lower unit wrap for exit to $0$ and the shortcut for
exit to $1$. The limit at $1$ from below is lower by $1/2-\alpha$.
The interior terminal alternatives in the longer piece give no
increase. Adding each right head and $H(\theta_7)$ gives the four
suprema. The first two are unattained and the last two tie their
literal core records. The affine comparisons are in [9]. For the
strict scan, $A_0,\ldots,A_4=0,3,5,7,9$. With $b=9/4$ and
$t=12/5$, §16 gives $K_1=3/4$, $K_2=3/2$ and the actual cap $20$.
The maximizing reset cycle is the one-edge shortcut at $1$.

**proposition 17.1 (fixed-span obstruction).** On two Alice
vertices $A,B$ put the forward complementary loops of gain $3$
at $A$, the backward complementary loops of gain $1$ at $B$,
and the two displacement-zero, gain-zero switches between vertices.
This primitive graph has both signs in one strongly connected
NC strip on the orbit of $1/2$. With span at most an integer
$B_0\ge0$ the exact maximum simple-cycle mean is
$2B_0/(B_0+1)$. The unrestricted cycle supremum is $2$ and is
unattained. Simple paths with zero net column displacement have
unbounded actual duration. The full value and NC mean are both $3$.

From the midpoint take $m$ forward edges, switch, take $m$ reverse
edges and switch back. This simple cycle has span $m$, gain $4m$
and duration $2m+2$. Omitting the final switch gives a simple
path with zero net displacement of duration $2m+1$. For the
upper bound any cycle uses equal forward and reverse counts and
at least two switches. At each cut between adjacent columns at
least one endpoint column is off the seam by irrationality.
That column has a single track on each lane, so the degree
bounds allow at most one crossing in either direction per cut
even when the other column has two rows per lane. Thus a cycle
of span at most $B_0$ uses at most $B_0$ forward edges, and
the construction with $m=B_0$ attains the bound. Following the
forward complementary loops alone gives gain $3$ per edge,
matching the upper bound on every physical increment. The
distinct lane tracks prevent the single-vertex separator test.

## 18. Sources and remaining question

Sections 14–18 continue the variable-positive-advance manuscript
published in Theory #167. They use its original notation, physical
comparison, scalar jump proof and actual-time reset reduction.

Theorems 14.1, 14.2 and 15.1 concern three sufficient certificates
for the literal two-state fixed-toll subclass of [1]. The finite
frontier computes each bounded-window contribution in arbitrary
signed strips. Optimizing the cycle and large-span path terms
over unbounded windows without the separator certificate remains
open in this argument. Proposition 17.1 concerns the separate
cycle term and the failure of net displacement to bound actual
time. It has a field-valued full optimum. The exact algorithm and
field membership asked for in unrestricted Question 6.1 remain open
here.

[8] The residue-return and stationary extensions use the independently
audited proof.txt and audit.txt in the local research directories
q61-residue-return-synchronization-20261201 and
q61-nonnegative-cycle-zero-advance-20261201. The latter audit's
replay.py checks the rank cells, all 16 reset maxima, the tie and
the original Bob recurrence.

[9] The mixed-direction argument and fixtures use proof.txt and
audit.txt in q61-signed-mixed-cycle-crossings-20261201. The
independent audit matches the weighted frontier to exact direct
enumeration in 800 cases across 160 multigraphs and checks the
separator fixture through the 20-edge cap. The primary problem is
Meyerovitch–Young, arXiv:2603.21449v1, equation (6) and Question 6.1.
https://arxiv.org/html/2603.21449v1#S6.Thmlemma1

## 追加锚（本行以下为增补区）

## 19. Separated losses on signed multivertex strips

Let $K=\mathbb Q(\sqrt2)$. In the game of (6), Alice chooses a whole length-$n$
walk in a finite primitive directed multigraph before Bob minimizes over
his whole legal walk. Bob's graph has both loops and both cross edges on
two vertices. His fee on $i\to j$ against Alice's edge $e$ is literally
$f_i(e)+c\mathbf1_{i\ne j}$ for a single fixed $c>0$ and $K$-valued data.
Both Bob endpoints are free. Alice's start can be free or prescribed and
her terminal vertex is free. Write $V$ for the limiting maximum of Bob's
minimum divided by $n$.

Choose a normalization $h>0$ in $K$ and set $U=2c/h$,
$D_e=(f_0(e)-f_1(e))/h$ and $g_e=(f_0(e)+f_1(e))/2$. The certificate gives a
price $\lambda\in K$, bounded piecewise-affine potentials $H_v$ on $[0,U]$
with finitely many $K$-valued cuts, slopes, intercepts and literal cut values,
and $\delta>0$ in $K$. For each edge $e:v\to w$ and each real $z$ with
$0\le z,z+D_e\le U$, it requires

$$

L_e(z)=\lambda+H_w(z+D_e)-H_v(z)-g_e\ \in\ \{0\}\cup[\delta,\infty). \tag{61}
$$

A no-clipping edge is tight when $L_e(z)=0$. Check (61) on the finite
refinement into open cells and singletons. On an open cell the affine loss
must either vanish identically or have infimum at least $\delta$, determined
by its two one-sided limits. Test each singleton with its literal value.
Displacements can have either sign, and the strip can have multivertex
separators.

**theorem 19.1 (exact value from a separated-loss certificate).** For the
literal two-state fixed-toll game above, a passing certificate gives a finite
algorithm deciding $V<\lambda$, $V=\lambda$, or $V>\lambda$. Whenever
$V\ge\lambda$ it returns $V$ exactly in $K$. The algorithm decides whether
tight no-clipping walks have unbounded actual edge length. If they do, their
free-start no-clipping rate is $\lambda$ and it returns $V$ exactly. For
each pair of boundary labels it also computes, in $K$ or as $-\infty$, the
supremum of centered reward for a no-clipping prefix followed by one strict
reset to the designated target. A finite supremum can be unattained.

Finite certificates over $K$ can be enumerated and checked. Thus on the
promise that a passing certificate with unbounded tight length exists, the
search halts and proves both exact computation and field membership for
$V$. A passing certificate with bounded tight length still gives the stated
comparison and computes the value on the branch $V\ge\lambda$.

### 19.1 Genuine scores and the two types of physical step

For an Alice word, let a_i be Bob's conditional minimum ending at i.
Start with $(a_0,a_1)=(0,0)$. The next score at j is
$\min_i(a_i+f_i(e)+c\mathbf1_{i\ne j})$. If $z=(a_0-a_1+c)/h$ and $s=(a_0+a_1)/2$,
then

$$
\begin{aligned}
y&=z+D_e,& z'&=\operatorname{clip}(y,[0,U]),& r&=y-z',\\
s'-s&=q_e(z)=g_e-h|r|/2,& \min_i a_i&=s-|hz-c|/2.
\end{aligned} \tag{62}
$$

Indeed the two candidates before the cross toll differ by h y−c.
When their difference in absolute value exceeds c, exactly the
larger conditional score is reduced by the excess over c. This
gives (62) and the clipped difference. Initially z=U/2 and s=0.
The strict reset guard is $r\ne0$. At $y=0$ or $y=U$ the step stays in the
no-clipping graph, even if this is its only feasible start.

For a virtual z in [0,U], the mean-zero initial scores
$((hz-c)/2,-(hz-c)/2)$ differ from the physical zero scores by at
most c/2 in sup norm. The score maps are monotone and commute with
addition of a common scalar, giving sup-norm nonexpansiveness.
The terminal correction in (62) is at most c/2. Hence the true
free-endpoint minimum for the very same word differs from its
virtual sum of q by at most c for every length. A virtual
boundary-to-boundary cycle repeats at its exact label (Alice
vertex, score). If a start vertex is fixed, prepend a single
Alice connector. Primitivity gives connectors of a common length J
between every ordered vertex pair. The minimum Bob payoff on a
connector is at least J times the smallest input fee, and the
minimum on concatenated legal Alice words is at least the sum of
the separate Bob minima. These comparisons justify all lower
bounds at the genuine initial scores and prescribed Alice start.

With Alice's start free, write $A_n$ for the maximum Bob minimum. If J is
the common connector length and $f_{\min}$ the smallest literal fee, then
for n ≥ J the fixed-start maximum lies between $A_{n-J}+J f_{\min}$ and $A_n$.
After n steps both conditional scores are at most $A_n+c$, since
the spread is at most c. Thus $A_{n+m}\le A_n+A_m+c$, so $A_n/n$ has a
limit by subadditivity. The one-time fixed-length connector
transfers this limit to a fixed Alice start. The same comparison
shows that an arbitrary free-start no-clipping gain of λn+O(1)
for every n gives V≥λ. A repeating reset label cycle of rate ρ
gives V≥ρ by the same-word comparison on its powers and the
existence of the limit.

For any move P=(v,z)→Q=(w,z'), define its adjusted reward by

$$

q_e(z)-\lambda+H_v(z)-H_w(z').
$$

Its sum along a word equals the centered reward plus the initial
potential minus the final potential. For a no-clipping edge it is
$-L_e(z)$. A strict reset has bounded adjusted reward. Its reward
as a function of the score before the reset is piecewise affine
over K, with exact strict guards and literal cut values.

### 19.2 The exact signed strip and finite frontiers

Take a positive integer L such that $LU$, all $LD_e$ and all scaled
cuts used in the tests lie in $\mathbb Z[\sqrt2]$. This includes the field
cuts of the potential, loss and strict reset tests. Such cuts are
obtained from finitely many affine refinements and are known before
the strip is constructed. On a prescribed finite no-clipping word
the successive scores are z plus fixed partial sums. Any finite
collection of cell choices for these scores gives, as a condition
on z, an interval with endpoints in (1/L)$\mathbb Z[\sqrt2]$ or a singleton
in that lattice. A nonempty open part contains a lattice point by
density. Thus the existence of arbitrary free-start finite tight
words can be tested on this single lattice strip. A segment seeded
at an actual boundary score already belongs to the lattice until
its next reset.

Use $\alpha=\sqrt2-1$, F(b)=floor(bα), $\theta_b=\{b\alpha\}$ and
$w_b=F(b+1)-F(b)$ for b∈Z. The lattice score at column b on track
(v,j) is $z=(j+\theta_b)/L$, with integer 0≤j≤floor(L U) and
$0\le j+\theta_b\le LU$. The column b is the coefficient of $\sqrt2$ in L z.
For $LD_e=p+q\sqrt2$, the target column is b+q and target row is
j+p+q+F(b+q)−F(b). Each original edge is a separate label.

Only bounded windows of the coding w and finitely many fixed
positions are needed for the geometric and guard tests. In fact
F(b+k)−F(b) is a signed sum of |k| consecutive coding bits. For a
fractional part β={Bα} of a scaled cut, one has

$$

F(b-B)-F(b)=-F(B)+\lfloor\theta_b-\beta\rfloor.
$$

The floor separates $\theta_b<\beta$ from $\theta_b\ge\beta$. Equality occurs precisely
at b=B. Track existence, all cut comparisons including singleton
cells, and row changes follow. At either physical boundary the
seed column and row are obtained directly from L z. When L U is
integral the two end rows at phase zero are distinct vertices.
Large strict-reset displacements use the original formula (62) in
the terminal test.

Fold the strip to positions n=|b|≥0, recording the sign of b in
the track and representing b=0 once. A bounded jump stays a bounded
distance apart after folding. Put $u=w_1w_2\cdots$ and number its word
positions from zero. The reflected bits satisfy $w_{-j-1}=w_j$
for j≥1, with $w_0=0$ and $w_{-1}=1$. Thus the same bounded windows
read both sides of the strip. The fixed positions in the guard
tests are implementable by a finite counter stopped after the
largest relevant position. In any finite prefix of $u$, defer selection
decisions until the full coding window is available, with the explicit start conventions at the fold.
Forbid selected vertices in the unscannable right margin and finalize
all selected degrees before accepting. Every finite graph
witness fits into a sufficiently long prefix. Every accepted
selection in such a prefix is a genuine graph witness.

Here are the frontier states used in the proof. A left-to-right
scan selects original labelled edges once when both endpoints are
visible and before either expires. A fixed buffer provides all
coding bits needed by a decision. Keep a selected vertex's two
partial degrees and the partition of active selected vertices by
weak connectivity including through forgotten vertices. For a
path choose one source and one sink, with degree pairs (0,1) and
(1,0). All other selected vertices require degree (1,1), as do all
selected vertices in cycle mode. Check final degrees at forgetting.
When a component loses its last active representative, allow
sealing only if it is the unique component present and prohibit
any subsequent selection. Enforce the required number of endpoints
and one sealed nonempty component at acceptance. A finite weakly
connected digraph with these degrees is a vertex-simple directed
path or a simple directed cycle respectively. With path degrees,
following successors from the source must reach the sink, since a
first repetition would violate the in-degree restriction. No
other vertex can attach to this directed path. With cycle degrees,
successors form a permutation and connectivity leaves one orbit.
The empty path is a separate single-vertex mode. Path endpoints
may be prescribed or marked. The scan can count actual edges
and track marked edge labels, source tracks and local affine cells.
Lookahead, end checks and the optional existential selection bits
give finite word automata, with a count of selected edges if needed.
There is no charge per scan column. In a return query, select the
no-clipping path and evaluate one physical strict exit at its sink,
using its actual reward and one additional edge.

### 19.3 Tight cycle existence and the unbounded path count

The word u is the fixed point of σ(0)=01, σ(1)=010 starting in 0.
To verify it, the kth 1 of u (one-based) is at floor(k/α), by
telescoping the coding bits. Each σ-image has its only 1 in second
position and length 2 plus its input bit. The kth 1 of σ(u) is at
2k+floor(kα)=floor(k/α), using 1/α=2+α. The words $\sigma^N(0)$ are
nested prefixes with unbounded lengths. Hence a finite automaton
has a witness in the strip iff it accepts at one of these levels,
when it is used with the padding convention of §19.2. Boolean
transition matrices of $\sigma^N(0)$ and $\sigma^N(1)$ evolve by a finite
deterministic recurrence. Testing the orbit through its first
repeat decides existence, including the tight cycle query.
A tight cycle can be repeated to arbitrary actual length.

In the absence of a tight cycle, all tight walks are simple paths.
The following count test decides whether the accepted edge counts
of the path automaton are unbounded. It also works with zero-weight
padding and with choices in the automaton. Let $X_N(a,i,j)$ be the
maximum count along an automaton run from i to j on σ^N(a), with
−∞ for infeasible. Each update is a max of finite sums of entries
over intermediate states, by the fixed children of σ(a). Counts
are nonnegative integers. Clip all positive counts to 1. With
the order −∞<0<1, max and saturating addition implement the same
recurrence for clipped counts. This finite state sequence is
eventually periodic, of period p, with known preperiod.

For each residue in the periodic part, compose p updates. Omit
terms containing an infeasible child. The remaining coordinates
have a fixed clipped status and the untruncated update is a max
of sums of feasible child occurrences. Make a graph with an edge
from a parent coordinate to every child occurrence of each feasible
term. Label that edge if some other occurrence in its term has
positive clipped count. Multiple occurrences count separately.
An accepted output at this residue has unbounded count precisely
if one of its coordinates can reach a directed cycle with a
labelled edge. To prove sufficiency, each parent can take its
chosen term and gain at least one over its chosen child on a
labelled edge, uniformly at every level in that residue. Iterate
the dependency cycle and then use the path from the accepting
coordinate. For necessity, restrict to coordinates reachable from
the output and work up their strongly connected components. Terms
with no internal child are bounded by the previously treated
components, since there are finitely many terms. An internal
edge cannot be labelled, since it lies on a cycle. Therefore when
a term has any internal child, every other occurrence is always
zero and the term equals that child's value. The component's
initial maxima and the bounded exit terms bound all its later
values by induction. The finite preperiod does not affect
unboundedness. This proves the decision including path automata
with several initial and final states. Large padding on its own
never increases the count.

### 19.4 Exact joint readout of finitely many marked positions

The required arithmetic statement is as follows. Given a finite
automaton on prefixes of u with k named position marks, each used
exactly once, and field coefficients, one can compute the supremum
of an affine function of the k phases $\theta_{\pm n_i}$ over all accepted
markings of all $\sigma^N(0)$. The signs can be fixed first or taken from
finite tracks. One may constrain each phase by a field interval
with literal endpoint flags, or by a singleton. Marks may share
a position. The result is in K or −∞. The proof keeps all marks in
one accepted word, which retains their correlations.

For a letter a let $L_j(a)$ and $P_j(a)$ be the length and number of
ones of $\sigma^j(a)$. The errors satisfy

$$
\alpha L_j(a)-P_j(a)=(-\alpha)^j E_0(a),\qquad
E_0(0)=\alpha,\quad E_0(1)=\alpha-1. \tag{63}
$$

The identity at one level follows from α²=1−2α and the two images.
The identity at all levels follows by additivity on children.
The unmarked prefix before a mark at n contributes the sum of
errors over its preceding sibling subtrees along the path to the
root. For the $i$th mark define

$$

E_i=\sum_{j=0}^{N-1}(-\alpha)^j d_{i,j},
$$

where $d_{i,j}$ sums $E_0$ of the letters preceding its child in the
parent image at that level. Then $E_i$ is $\alpha n_i$ minus the number of
ones in the raw prefix of length n_i. In particular the required
phase is $\{E_i\}$ or $\{-E_i\}$ for $b=+n_i$ or $b=-n_i$.

A single finite automaton reads the joint addresses from leaves
to root and produces the digit vector ($d_{i,j}$) at each step.
For clarity, determinize the marked-word automaton and use its
transition monoid, with transformations composed in word order.
At depth zero partition the mark names according to their shared
leaves. For each part choose the glyph of its leaf and initialize
its marked transition transformation. At later depths maintain
a partition of the names into the occupied subtrees at that
level, and for every part keep its root glyph and the transition
transformation of its marked expansion. Also keep the two unmarked
transformations of $\sigma^j(a)$, updated deterministically at each level.
To ascend, group the occupied subtrees into parents, choose a
parent glyph for each group and inject the grouped subtrees into
distinct child slots of the matching glyph. Compose in child
order, using the unmarked transformations in vacant slots. The
digit for each mark is the preceding-sibling sum for its child
slot, including both occupied and vacant preceding slots. At
the top require one part containing all marks, root glyph 0 and
an accepting marked transformation. Every accepted construction
expands to one genuine marked $\sigma^N(0)$, with common depth N and
one placement of every name. Conversely the marked subtrees of
any accepted word give these transitions. Depth zero is allowed.
There are finitely many states since k is fixed. No bound on N
or on the distance between marks is imposed.

Here is the exact arithmetic on that automaton. Each $E_i$ lies
in a known bounded interval because the digit alphabet is finite
and β=−α has |β|<1. Comparisons to any constant t in K can be
made by finite states. Read $r_0=t$ and $r_{j+1}=(r_j-d_j)/\beta$,
tracking the parity of j. If $|r_j|$ exceeds a uniform upper bound
for all possible suffix digit sums in absolute value, the parity
and sign decide the comparison permanently. Otherwise the
conjugate $r_j'$ is uniformly bounded since |1/β'|=α<1. All $r_j$
lie in one denominator-cleared lattice because 1/β=−(2+α)
belongs to $\mathbb Z[\sqrt2]$. The two bounded embeddings leave finitely
many possibilities, effectively enumerated. When the word ends,
compare the remaining suffix zero to $r_j$ with its parity. This
decides strict, weak and exact comparisons. Apply the test in
parallel to each relevant coordinate and bound, negating digits
for a negative sign if needed. Choose an integer bucket [l,l+1)
for each signed $E_i$. There are finitely many possibilities, and
the bucket condition is decided by the comparison automaton.
Within a bucket the phase is the signed error minus l. The
same comparison construction enforces any added guard.

For each feasible bucket tuple the objective is a fixed field
constant plus a discounted sum of a fixed linear combination
of the joint digits. Use parity to change the discount from
−α to α with signed immediate rewards. In the resulting
finite directed graph remove all states with no accepting
continuation. Each accepting state may stop with reward zero.
Every retained state has a continuation or this stopping action.
The Bellman maximum over one-step reward plus α times the value
of the next state, including stopping when available, is a
contraction. Its fixed point gives the supremum over finite
accepted words. The values from finite accepted words are
bounded, and their suprema satisfy exactly this Bellman equation
by conditioning on the first action. Choose a maximizing action
at each state and solve the resulting finite linear system.
A stopping row has value zero. All coefficients are in K and
the policy equation is a contraction, hence nonsingular. For
an exact algorithm, enumerate the finite policies and check
the Bellman inequalities for the computed values. A policy from
the fixed point will pass. Add the constant and maximize over
nonempty bucket tuples and initial choices. In particular this
procedure computes a finite-word supremum even when it is only
approached at arbitrarily large depths. Strictness of a guard is
checked before the supremum is taken.

### 19.5 Exact boundary-to-boundary suprema

For boundary labels P and Q, let E(P,Q) denote the supremum of
adjusted reward at λ of a no-clipping prefix from P followed
by one strict reset to Q. Add H(Q)−H(P) to get the corresponding
centered reward supremum. An empty prefix is allowed. Deleting a
closed subwalk returns to the same full score and Alice vertex.
Its adjusted reward is nonpositive by (61), so deletion preserves
the last edge's strict guard and can only improve the result.
It follows that simple prefixes suffice.

First test feasibility by the Boolean frontier path automaton
with literal source and strict terminal guard. If feasible,
enumerate finite segments from P until finding one with adjusted
gain W. This is a finite terminating witness search. Let M be
any uniform upper bound for the adjusted reward of a strict
reset, found by the finite affine cell tests. Every competing
segment of gain at least W has at most floor((M−W)/δ) non-tight
edges by (61). Keep only simple prefixes whose number of such
edges is within this cap. The kept segment supremum is exactly
E(P,Q), since a simple segment of gain at least W exists, and
no omitted segment can improve the supremum.

For each possible count and choice of labels, source tracks and
affine cells, put a named mark at the source of every non-tight
selected edge and one mark at the terminal score. The finite
frontier verifies that all the named edges are selected and
that every non-tight selected edge has exactly one name. It
also verifies that the terminal label and literal guard agree
with Q. Distinct edges may have marks on the same folded
position. Track identity remembers sign and row. The bound on
the count does not constrain tight edge count, magnitudes of
negative rewards, or the number of columns scanned. The objective
is the sum of the named affine losses with a minus sign and
the terminal adjusted reward. For each mark, $z=(j+\theta_b)/L$ with
the known signed track, so the objective is an affine function
of the jointly marked phases. Apply §19.4, treating a literal
value as a constant on its singleton. Take the maximum over
the finite choices. This proves field membership and exact
computation for each E(P,Q). The calculation requires no common
discrete subgroup for the centered weights.

### 19.6 Comparing the certificate price and computing the original value

If tight no-clipping walks have arbitrarily large actual
length, their prefixes give all lengths. By (61) their unadjusted
gain is λn+O(1), and all free-start no-clipping words have gain
at most λn+O(1), with a common constant from H. Thus the free
no-clipping rate is λ and V≥λ by the score comparison.

Put the finite weights E(P,Q) on the boundary graph wherever
a segment is feasible. If this graph has a positive cycle, it
has a positive simple cycle. Choose actual segments approaching
its finitely many suprema closely enough that the sum is
positive. This finite witness can be found by enumeration.
The actual reset outputs are exactly the next seeds, and
potentials telescope around the label cycle. Its rate $L_0$ is a
field lower bound for V, with $L_0>\lambda$. If there is no positive
cycle, split a physical trajectory at strict resets. A trajectory with
no strict reset has nonpositive adjusted gain by (61). The
adjusted gain through the first reset is at most M and the
suffix after the last has nonpositive adjusted gain. Bounding
each intervening segment by E and deleting nonpositive cycles
leaves a bounded number of terms from a finite graph. The
adjusted gain of every trajectory is then bounded uniformly
above. Restoring the potential and using §19.1 proves V≤λ. This
gives equality in the tight branch even when some zero-weight
edges or cycles of suprema are unattained.

The other branch of §19.3 yields some N≥1 for which no length-N
tight walk exists anywhere. Find N by enumerating original
finite words and their actual tight feasible subsets of [0,U],
using the finite intersection of interval and singleton guards.
The absence of unbounded tight length proves termination.
Every N-step no-clipping block then loses at least δ in adjusted
units. Telescoping and splitting into blocks yields a bound

$$
\text{gain}\le \beta d+C,\qquad \beta=\lambda-\delta/N<\lambda,
$$

on all no-clipping words of d original edges with a known
constant C. For example C=δ+sup H−inf H suffices. Both the
construction and the count test include exact contacts.

In the tight branch with $L_0>\lambda$, a uniform no-clipping bound of
the same form is also computable with $\lambda<\beta<L_0$. In this case
use gain≤λd+sup H−inf H. In both cases choose a field t with
$\beta<t<L_0$ in the strict branch, or β<t<λ in the branch with no
unbounded tight length. By enlarging C to $C_1\ge0$ using the
supremum of the unadjusted strict one-edge gain, each segment
of duration d, including its one strict reset, gains at most
βd+$C_1$. The same bound works for the piece leading up to the
first reset and for the final no-clipping suffix. If m is the
number of boundary labels, a simple reset-label cycle of rate
at least t has total duration at most $m C_1/(t-\beta)$. Enumerate
all such cycles up to the integer cap, retaining their exact
gains and lengths. Each segment in the list is computed by
finite enumeration from its literal label, with all intermediate
no-clipping tests weak and the last overshoot strict.

Let R be the maximum of t and the enumerated rates. Any reset
chain splits into simple label cycles and a path of at most
m−1 segments. All cycles have rate at most R, and the path
and outside pieces contribute at most a uniform additive
constant above R times their lengths. Thus V≤R. If R>t an
actual cycle of rate R gives V≥R. In the tight strict branch,
$V\ge L_0>t$ implies R>t and the exact value is R. In the case with
no unbounded tight length, if R<λ the answer is V<λ, and if
R≥λ then R>t and V=R. This proves all assertions of the theorem.
The threshold comparison tests literal equality by exact field
arithmetic, with weak guards in the no-clipping graph and strict
overshoot in the return graph. Whenever V is computed, comparison
against any supplied field threshold uses the same exact arithmetic.

## 20. Primitive four-vertex test with coupled phase marks

Take h=U=1, c=1/2, $\alpha=\sqrt2-1$ and four Alice vertices A,B,C,E.
Choose A as the fixed start. Use the literal input fees
$f_0=g+D/2$ and $f_1=g-D/2$ on each of the following labelled edges.
The parameter ξ will take the values 0 and α/2.

| Edge | Displacement $D$ | Mean fee $g$ |
| --- | --- | --- |
| $A\to A$ | $\alpha$ | $0$ |
| $A\to A$ | $\alpha-1$ | $0$ |
| $B\to B$ | $-\alpha$ | $-\alpha/4$ |
| $B\to B$ | $1-\alpha$ | $(1-\alpha)/4$ |
| $A\to B$ | $0$ | $-1$ |
| $B\to A$ | $0$ | $-\sqrt2$ |
| $A\to C$ | $0$ | $-1$ |
| $C\to E$ | $\alpha$ | $\alpha$ |
| $E\to A$ | $2$ | $3/2-\alpha/2+\xi$ |

Alice is strongly connected and has a loop. Thus Alice is
primitive, and Bob's complete two-state graph is primitive.
At $\lambda=0$ take $H_A=0$, $H_B=z/4$, $H_C=H_E=z$. All no-clipping
horizontal edges and the no-clipping C→E edge are tight.
The other allowed no-clipping edges A→B, B→A and A→C have
losses 1+z/4, $\sqrt2$−z/4 and 1+z, respectively. In particular
δ=1 works and there are tight walks of arbitrary length. Both
signed directions occur in the same strongly connected strip
component on each generic orbit. Each generic column has distinct
$A$ and $B$ tracks incident to intercolumn edges, so every such column fails the one designated-track
condition of Theorem 15.1. The underlying undirected strip has two
vertex-disjoint lanes between its ends. A vertex deletion can block
one directed crossing direction, for example left-to-right through a
deleted A vertex. The strip has bounded width and a whole column
separates across nearest-column moves.

No common affine displacement adjustment at price zero makes
the residual gains discrete. For any slope κ, the closed
A→B→A walk has residual gain −1−$\sqrt2$. A second type of
closed walk takes one eligible forward A edge, switches, takes
its inverse B edge, and switches back. For the two eligible
values D=α and D=α−1 the residual gains are
−1−$\sqrt2$−D/4. Both are physically feasible, with total
displacement zero. Their difference in absolute value is 1/4.
A discrete subgroup of R containing 1/4 and −1−$\sqrt2$
would give a rational ratio between these two numbers. This
is impossible. Adding Alice vertex offsets does not affect
the obstruction because all three witnesses are closed.

For a three-edge detour A→C→E→A begun at score z, let
y=clip(z+α,[0,1]) be the score at E. The final edge is
strict and returns to A at 1. From (62) the gain of the whole
detour is exactly

$$
-1+\alpha-(z+\alpha-y)/2+3/2-\alpha/2+\xi-(y+1)/2
=\xi-z/2. \tag{64}
$$

Here $z+\alpha-y\ge0$. For $z=1-\alpha$, the $C\to E$ contact is no-clipping.
For $0<z<1-\alpha$, a return from $A_1$ through a tight positive-length
$A$ prefix and this detour is one strict-reset segment. The two affine marks of this tight-prefix return
have weights

$$
\underbrace{-1-z}_{\text{negative entry loss}},\qquad
\underbrace{1-\alpha/2+\xi+y/2}_{\text{adjusted strict reset reward}},
$$

and y=z+α. By density of the irrational rotation the pairs are dense
along the line segment y=z+α for 0≤z≤1−α. Maximizing the contributions
over their separate projections gives ξ+(1−α)/2. Maximizing jointly
using (64) gives ξ. At ξ=0 dropping the correlation creates a strictly
positive spurious self-cycle in the reset graph at the exact threshold.

For a finite witness, use the entry mark from the return with n=5 and
the terminal mark from the return with n=1. Their source scores are
$z_5=5\alpha-2$ and $z_1=\alpha$, both in (0,1−α). The genuine gains are $-z_5/2$
and $-z_1/2$. The mixed marks give

$$

z_1/2-z_5=(13-9\sqrt2)/2>0.
$$

Even within one pair of positive-sign fractional-part buckets one can
mix the entry at n=29 with the terminal at n=5. The two source scores
lie in (0,1−2α) and both raw marked errors lie in [0,1). The mixed gain
is $(75-53\sqrt2)/2>0$.

The positive column rotation
samples miss the exact upper contact, since (n+1)α is never integral
for n>0. The closed contact occurs in a literal six-edge return

$$

A_1\longrightarrow B_1\longrightarrow B_{1-\alpha}\longrightarrow
A_{1-\alpha}\longrightarrow C_{1-\alpha}\longrightarrow E_1\longrightarrow A_1.
$$

The B loop has displacement −α. The C source is at column −1, row 0,
and the contact at E has score 1 at column 0, row 1. The preceding moves
have zero overshoot and only E→A is strict, with overshoot 2.

The true cap $E((A,1),(A,1))$ is zero at $\xi=0$. For the upper
bound, if the final reset is an A loop, its adjusted gain
is strictly negative and its prefix has nonpositive adjusted
gain. Otherwise the final reset is E→A. Its prefix must end
with A→C→E. The no-clipping subprefix before the detour has
nonpositive adjusted gain by (61), with zero potential at both A
endpoints. Its unadjusted gain is therefore nonpositive. Equation (64)
bounds the detour gain by zero. For the lower bound, follow the
tight A rotation from A1 for n>0 steps to $z=\{n\alpha\}$, and use
the detour when z<1−α. These scores approach zero through
positive values. The cap is unattained. Equality in (64) at
ξ=0 would require z=0 and zero loss on the preceding prefix.
Such a prefix from A1 stays on the forward A track, which
never reaches score zero from 1 without clipping. The
first step reaches α and all later scores are nonzero by
irrationality. All these returns therefore have negative gain.

For a direct all-horizon check of V, on the A and B loops
the adjusted gain as in §19.1 is at most zero even with clipping.
This follows from q−(H_v(z')−H_v(z))=$s_v r-|r|/2$ with
slopes $s_A=0$ and $s_B=1/4$. Switches have negative adjusted
gain. Each completed detour has zero change in potential,
and has gain at most zero by (64) at ξ=0. Initial and final
partial detours have bounded gain. Thus V≤0, and the genuine
no-clipping A rotation from the physical z=1/2 gives V≥0.

For ξ=α/2, a return based at A1 using two A loops of
displacement α−1 before the detour attains rate

$$

L_0=(3\alpha-1)/10>0.
$$

The first loop is no-clipping and the second clips to zero
with overshoot 1−2α. Every period between two successive
detour outputs at A1 has one detour and a preceding walk on
A and B. If that walk visits B, the two switches cost in
adjusted units at least 1+$\sqrt2$−1/4, and the period has
negative gain. Otherwise the period uses n A loops followed
by the detour and earns at most ξ. Any rate at least $L_0$
therefore has duration at most $\lfloor\xi/L_0\rfloor=8$, so n≤5.
If O is the total absolute overshoot on the A loops and z
is their final score, the best gain for that n is ξ minus
one half the minimum of O+z. Exact finite enumeration gives

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\min(O+z)$ | $1$ | $\alpha$ | $1-2\alpha$ | $3\alpha-1$ | $2-4\alpha$ | $5\alpha-2$ |

The maximum of the gains divided by n+3 is $L_0$, at n=2.
Longer periods have rate less than $L_0$ by the cap. Splitting
any trajectory at detour outputs gives the same upper rate
with bounded outside gain, since all A/B portions have
nonpositive adjusted gain and at most one detour is needed
before the first output. The witnessing period repeats after one three-edge
detour from the fixed genuine start. Including the free terminal correction, the original
Bob minimum is $\xi-1/2+k(3\alpha-1)/2$ at horizon $3+5k$ on this word. Thus the
original value at ξ=α/2 is $(3\sqrt2-4)/10$. This also shows a
strict branch on the same signed strip and with the same
loss certificate.

## 21. Scope, sources and exact replay

The input-specific promise in Theorem 19.1 extends the signed strips of
Theorem 15.1 by using separated losses and the joint readout in §19.4.
The general lemma on bounded-width frontier transfers and the actual-time
reset reduction come from §§15–16. The multi-mark readout couples every
marked score to the same accepted return, including marks in the same
column. [Theory #175](https://github.com/the-omega-institute/trureturing-source-theories/pull/175)

The unrestricted question in Meyerovitch–Young v1 quantifies over arbitrary
primitive Bob and Alice graphs and arbitrary $K$-valued payoff tables.
This appendix handles the literal two-state fixed-toll model under the
stated certificate. Unconditional exact computation and field membership
within the full two-state fixed-toll model remain open here.
For arbitrary primitive inputs, field membership remains open here.
Theory #68 independently supplies an undecidability result for unrestricted
exact-value computation with decidable zero comparison, using a complete
nine-state Bob and a fixed finite payoff alphabet. It is compatible with
the algorithm for the certified two-state class proved here.
[Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) ·
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) ·
[Theory #68](https://github.com/the-omega-institute/trureturing-source-theories/pull/68)

The companion proof is the original research input. The independent audit
rederives the algorithm and checks the fixture in exact arithmetic. This
appendix incorporates its clarifications about weak connectivity, prefix
loss, joint density and the literal seam. The companion replay adds the
six-edge contact witness and the finite false positive to the audited
fixture checks. It checks the six duration minima, 238 coupled phase
pairs and 960 direct offline Bob payoffs against the score recurrence.
The general algorithm and termination proof are in §19.
[Original proof](../q61-signed-multivertex-separators-20261202/proof.txt) ·
[Independent audit](../q61-signed-multivertex-separators-20261202/audit.txt) ·
[Replay](../q61-signed-multivertex-separators-20261202/replay.py)

From the Theory checkout run
`python3 -B docs/develop/q61-signed-multivertex-separators-20261202/replay.py`.

## 追加锚（本行以下为增补区）

## 22. Exact values with edge-dependent clipping

Set $K=\mathbb Q(\sqrt{2})$ and $\alpha=\sqrt{2}-1$. We extend Theorem
19.1 to edge-dependent clipping intervals and positive losses that may
tend to zero. The signed strip, finite frontier, joint readout and
actual-duration bound build on §§19.2–19.6. [Theory #196](https://github.com/the-omega-institute/trureturing-source-theories/pull/196)

**theorem 22.1 (exact value with finitely many marked translation losses).**
Let $H$ be a finite primitive directed multigraph for Alice and let $G$
have two Bob vertices with one edge for each ordered pair. For each
Alice edge $e:v\to w$ take $g_e,D_e,l_e,u_e\in K$, with
$0\le l_e\le u_e\le1$. Put $f_0=g_e+D_e/2$ and $f_1=g_e-D_e/2$.
The literal payoff from Bob to Alice is $P((i,j),e)=M_e[i,j]$, where
Bob's source is the row of

$$
M_e=\begin{pmatrix}
f_0 & f_0+1/2-l_e\\
f_1+u_e-1/2 & f_1
\end{pmatrix}.
$$

Alice chooses a whole length-$n$ walk in $H$. Bob sees it and
minimizes the sum of these entries over whole length-$n$ walks
in $G$ with both endpoints free. Alice's terminal vertex is free.
The normalized limiting value $V$ is the same with a free or any
prescribed Alice start.

Supply $\lambda\in K$, bounded piecewise-affine potentials $H_v$
on $[0,1]$ with field coefficients, cuts and literal cut values,
and a finite field partition of each translation guard
$l_e\le z+D_e\le u_e$ into intervals and singletons. Put

$$
L_e(z)=\lambda+H_w(z+D_e)-H_v(z)-g_e
$$

on that guard. Require $L_e\ge0$. Each cell is designated identically
zero, uniformly costly with $L_e\ge\delta$ for a common $\delta>0$ in
$K$, or eligible for marking with only $L_e\ge0$. Suppose the number
of eligible selections is bounded on vertex-simple translation paths
that avoid the uniformly costly cells. Path vertices are full states
$(v,z)$, and an eligible selection counts even at a zero of its loss.
Also suppose tight translation walks, whose edges all have loss zero,
have unbounded actual edge length.

Both path conditions and the pointwise certificate are decidable.
On this class the value is exactly computable in $K$, and
$V\ge\lambda$. The algorithm computes each feasible one-reset segment
supremum at $\lambda$ and decides $V=\lambda$ or $V>\lambda$, including
unattained suprema. It can compare $V$ with any field threshold.

**Proof.** Let $a_i$ be the Bob minimum conditional on the current
vertex $i$, with physical start $(a_0,a_1)=(0,0)$. Set
$z=a_0-a_1+1/2$ and $m=(a_0+a_1)/2$. For the next edge put
$y=z+D_e$, $z'=\min(u_e,\max(l_e,y))$ and $r=y-z'$.
The diagonal candidates $U=a_0+f_0$ and $W=a_1+f_1$ differ by $y-1/2$.
The column minima are $U-\max(0,y-u_e)$ and $W-\max(0,l_e-y)$. Thus

$$
m'-m=q_e(z)=g_e-|r|/2,\qquad \min_i a_i'=m'-|z'-1/2|/2.
$$

The recurrence inductively computes both conditional optima over
entire Bob walks. The physical start is $z=1/2$ and $m=0$. A strict
reset occurs exactly at $y<l_e$ or $y>u_e$. Equality is a translation
to the literal score, including a singleton guard when $l_e=u_e$.

A virtual $z\in[0,1]$ has mean-zero scores within $1/4$ in sup norm
of the physical start. Monotonicity and common translation equivariance
preserve this distance under the same Alice word. The virtual terminal
correction is at most $1/4$, so its sum of mean increments differs
from the physical Bob minimum by at most $1/2$ for every word.
Let $A_n$ be the free-Alice-start maximum Bob minimum. Both
conditional scores after any length-$n$ prefix are at most $A_n+1/2$,
since their spread is at most $1/2$. This gives
$A_{n+m}\le A_n+A_m+1/2$. Subadditivity of $A_n+1/2$ and the linear
bounds from the smallest and largest payoff entries give a finite limit.
From a prescribed start use a common connector length $J$ from
primitivity. The length-$n$ maximum is between $A_{n-J}+Jp_{\min}$
and $A_n$ for $n\ge J$, where $p_{\min}$ is the smallest entry.
Every Bob response over a connector followed by an optimal word
pays at least the separate offline minima on the two pieces. This
also transfers rates from virtual long words or repeated virtual cycles.

### 22.1 Signed strip and path tests

Refine the cells at guard boundaries, translated potential cuts, loss
zeros and strict-reset reward cuts. Clear a common denominator $S>0$
so that translations, cuts and reset outputs lie in
$(1/S)\mathbb Z[\sqrt2]$. A finite translation itinerary with fixed
cells restricts the initial score to an interval or singleton with
endpoints in this lattice. Density supplies a lattice point for an
interval of positive length, and a singleton is already in the
lattice. Repeated full states depend only on vertices and partial
displacements, so this replacement preserves simplicity. Reset seeds
already lie in the lattice.

Write $F(b)=\lfloor b\alpha\rfloor$. In column $b$, the coefficient
of $\sqrt2$ in $Sz$, the score rows are $z=(j+\{b\alpha\})/S$.
A displacement $SD_e=p+q\sqrt2$ takes $b$ to $b+q$ and $j$ to
$j+p+q+F(b+q)-F(b)$. Compare integer rows first. For a fractional
cut $\{B\alpha\}$ use

$$
F(b-B)-F(b)+F(B)=\lfloor\{b\alpha\}-\{B\alpha\}\rfloor.
$$

The fractional parts are equal exactly at $b=B$. Retain both rows
when a column contains both strip endpoints. These tests use bounded
windows of $w_b=F(b+1)-F(b)$ and finitely many named column positions.
Fold to $|b|$ on signed tracks, representing column zero once.
The inverse-side bits satisfy $w_{-j-1}=w_j$ for $j\ge1$, with
$w_0=0$ and $w_{-1}=1$. The strip, buffers and cut tests of §19.2
recognize each literal guard, including each strict reset exit.

The frontier selects original labelled edges in a bounded buffer.
Keep the partial degrees and weak connectivity of active selected
vertices, including connections through forgotten vertices. Enforce
path source and sink degrees and one weakly connected component,
checking final degrees at forgetting and prohibiting further selections
once the component seals. These conditions select exactly a vertex-simple
directed path. In cycle mode all selected vertices have in-degree and
out-degree one. A zero-length path is a separate single-vertex mode.
The scan forbids selections in the unscannable right margin, and
every finite witness fits into a sufficiently long prefix.

The positive coding $w_1w_2\cdots$ is the fixed point of
$\sigma(0)=01,\ \sigma(1)=010$. Its $k$th one is at one-based
position $\lfloor k/\alpha\rfloor$. The images each have one
one in second position and length two plus their input letter,
so substitution puts the $k$th one at
$2k+\lfloor k\alpha\rfloor=\lfloor k/\alpha\rfloor$. The two
Boolean transition matrices of $\sigma^N(0)$ and $\sigma^N(1)$
repeat under a finite recurrence, deciding existence of an
accepting run.

For counts, the updates are maxima of sums over child occurrences.
Clip positive counts to one and retain zero and infeasibility separately.
The clipped matrices are eventually periodic. At each residue compose
one period of the exact updates and omit infeasible terms. Draw a
dependency from a parent to each child occurrence of a feasible term,
labelled if another occurrence in its term has positive count. A
labelled dependency cycle reachable from an accepting coordinate
gives unbounded count by gaining at least one per circuit. Otherwise
a term with a dependency internal to a reachable strongly connected
component only copies that child, since its other occurrences have
zero count. Terms using only downstream components are bounded by
induction. This proves the test even for repeated child occurrences.

Delete uniformly costly cells and count eligible selections to test
boundedness. If bounded, finite saturating-counter tests for at least
$k$ selections give a numerical bound $B$ at the first impossible
$k$. A tight cycle gives unbounded tight length. Without one every
tight walk is simple, so the unit edge count in the tight path
frontier decides unbounded length. All pointwise loss tests use exact
affine endpoints and one-sided limits with separate literal cut values.

### 22.2 One-reset suprema with coupled marks

Use adjusted gain $q_e(z)-\lambda+H_v(z)-H_w(z')$, equal to $-L_e(z)$
on translations. Reset labels are the finitely many possible output
states $(w,l_e)$ and $(w,u_e)$. For an ordered pair $P,Q$, consider
a translation prefix from $P$ and one strict reset to $Q$. The
final adjusted reward is piecewise affine with a computable uniform
upper bound $M$. Erase closed subwalks inside the prefix. Their
adjusted gain is nonpositive and erasure preserves the exit state.
Thus simple prefixes suffice. Test feasibility by the frontier with
an empty-prefix mode and a strict terminal guard, then enumerate one
feasible return of gain $W$.

A simple contender earning at least $W$ uses at most
$k=\lfloor(M-W)/\delta\rfloor$ uniformly costly edges. Removing them
leaves at most $k+1$ simple pieces. This bounds prefix marks by
$k+B(k+1)$, plus one separate strict exit mark. The bound includes
eligible contacts of zero loss. The kept set has a baseline of
gain at least $W$ and includes all simple contenders that could
improve it. There is no bound on zero-loss walk lengths.

Choose each marked edge label, signed track, row and affine cell,
including literal singleton values. The frontier enforces every mark
on the same accepted path and accounts for every costly or eligible
selection. The objective is one affine function of the resulting
joint phases. In the §19.4 readout the finite address state groups
all names at a common depth. It retains the root letter and marked
transition transformation of each occupied subtree and the two
unmarked transformations at that depth. At depth zero names may
share a leaf. Parent composition uses the same substitution
expansion, respecting child slots and word order. Accept at one
root of type zero with an accepting transformation. This gives
exactly the joint placements in accepted finite expansions.

For a mark at position $n$, its error is $n\alpha$ minus the number
of preceding ones. Each preceding sibling subtree contributes its
depth-zero letter error $\alpha$ or $\alpha-1$ times $(-\alpha)^j$
at depth $j$. Thus the error is a discounted sum of finitely many
possible digits per step. Its literal fractional part gives the
phase on the positive track, and the fractional part of its
negation gives the negative-track phase. For a field cut $t$, let
$\beta=-\alpha$ and use $r_0=t$, $r_{j+1}=(r_j-d_j)/\beta$ for
digit $d_j$. Exceeding the real suffix bound decides the comparison
with parity. The undecided remainders have bounded real and conjugate
embeddings since $|1/\beta'|=\alpha<1$, and stay in a fixed
denominator-cleared lattice since $1/\beta\in\mathbb Z[\sqrt2]$.
This is a finite effectively enumerable set. At termination the
suffix is zero, so the comparison includes exact equality.

Choose half-open integer buckets for the signed errors. Within
each feasible tuple the objective is a field constant plus one
discounted sum of joint digits. Parity replaces the signed
discount by $\alpha>0$. Remove states without accepting
continuations and allow a zero-reward stop at accepting states.
The suprema over finite accepted continuations satisfy the
Bellman contraction by first-action decomposition. Enumerate
policies, solve their nonsingular field-linear systems and check
the Bellman inequalities. A maximizing policy exists at the fixed
point. The finite maximum over choices computes the adjusted
return supremum $E(P,Q)$ in $K$, even at an excluded exit face
or if otherwise unattained. Infeasible pairs contribute no edge.
Add $H(Q)-H(P)$ for the centered supremum.

### 22.3 Exact rate comparison

Tight walks give every horizon by taking prefixes. Their gain is
$\lambda n+O(1)$, giving $V\ge\lambda$. If the reset graph weighted
by $E$ has no positive cycle, erase cycles from the reset-label
chains using those edge bounds. The remaining chains have bounded
length. The prefix through the first strict reset has adjusted
gain at most $M$ and the final translation suffix at most zero.
Translation-only words also have adjusted gain at most zero.
Restoring the bounded potential gives $V=\lambda$.

If a simple reset-label cycle has positive weight, approximate its
finitely many suprema closely enough with actual segments to keep
the sum positive. The full score labels agree at the joins, and
enumeration finds a realized cycle of rate $\rho>\lambda$.
Choose $\lambda<t<\rho$ in $K$. Each segment or outside piece
after splitting at resets has centered gain at most
$C=\operatorname{osc}(H)+\max(0,M)$. A simple cycle of $m_0$
reset labels earning rate at least $t$ has actual duration at
most $\lfloor m_0 C/(t-\lambda)\rfloor$. Enumerate actual segments
and simple cycles up to this bound with $m_0$ replaced by the
number of labels. The maximum of $t$ and their rates bounds $V$
above by simple cycle removal in any actual chain, leaving a
bounded residual gain. The enumeration includes the witness
of rate $\rho$, so its maximum exceeds $t$ and is attained.
Repeating that cycle gives the matching lower bound in the
literal game.

## 23. A primitive family with positive losses tending to zero

**theorem 23.1 (exact threshold and two maximizing periods).** On the
primitive graph pair of §20, use the matrices of Theorem 22.1 on the
following nine physical Alice edges. The prescribed Alice start is
$A$, and a blank interval means $[0,1]$. Let the parameters belong to
$K$ with $0<l_0<1/2<u_0<1$, $0<s<1/2$ and $\xi\in K$.

| Edge | Alice endpoints | $D_e$ | $g_e$ | $[l_e,u_e]$ |
| --- | --- | --- | --- | --- |
| + | $A\to A$ | $\alpha$ | $0$ | |
| - | $A\to A$ | $\alpha-1$ | $0$ | |
| a | $B\to B$ | $-\alpha$ | $-s\alpha$ | |
| b | $B\to B$ | $1-\alpha$ | $s(1-\alpha)$ | |
| x | $A\to B$ | $0$ | $s l_0$ | $[l_0,1]$ |
| y | $B\to A$ | $0$ | $-s u_0$ | $[0,u_0]$ |
| c | $A\to C$ | $0$ | $-1$ | |
| e | $C\to E$ | $\alpha$ | $\alpha$ | |
| r | $E\to A$ | $2$ | $3/2-\alpha/2+\xi$ | |

This family is decidable on the displayed labelled graph. Its literal
offline value is exactly computable in $K$ and satisfies $V=0$ if and
only if $\xi\le0$. At price zero, every bounded piecewise-affine
potential with finitely many pieces and nonnegative translation losses
has positive losses arbitrarily near zero on reachable translations.

For $l_0=1/3$, $s=1/32$, $\xi=1/20$ and
$u_0=1-\alpha-\epsilon$ with $\epsilon\in K$ and
$|\epsilon-1/1000|\le 1/1000000$, both periods
`-xbay-cer` and `-xaby-cer` maximize the rate from $A_1=(A,1)$
and repeat after a genuine-start detour. The exact value is

$$
V=\frac{\xi-s(\alpha-l_0)-(1-s)\epsilon}{9}.
$$

At $\epsilon=1/1000$ this equals $8707/864000-\sqrt2/288$.

**Proof.** The parallel loops are distinct edges. The table and
formula for $M_e$ specify all 36 literal payoff entries. Alice can
reach $A$ from every vertex in at most two moves and go from $A$
to every vertex in at most two, padding at $A$ to give $J=4$.
Bob is primitive with $J=1$. The diagonals recover $g_e,D_e$ and the
within-row differences recover $l_e,u_e$. A $B$ loop recovers $s$
and the $r$ mean recovers $\xi$. All remaining tests are in $K$.
For a fixed toll the absolute alternating sum of a matrix is the
same $2c$ on each Alice edge. It is invariant under row and column
additive changes and under index swaps. Here it is $u_e-l_e$, taking
value $1$ on the loops, $1-l_0$ on $x$ and $u_0$ on $y$.

At $\lambda=0$ take $H_A=0$, $H_B(z)=sz$ and $H_C(z)=H_E(z)=z$.
The $A$ and $B$ translations are tight. When a loop clips its
adjusted gain is $-|r|/2$ on $A$ or $sr-|r|/2$ on $B$, with $r$
here the overshoot. The translation loss on $x$ is $s(z-l_0)$, and
below $l_0$ the clipped adjusted gain is $-(l_0-z)/2$. On $y$ the
translation loss is $s(u_0-z)$, and above $u_0$ its clipped adjusted
gain is $-(1/2-s)(z-u_0)$. Both switching contacts are tight
translations. Edge $c$ has loss $1+z$, edge $e$ is tight on its
closed translation guard, and edge $r$ always resets strictly to
$A_1$.

Designate $c$ uniformly costly with $\delta=1$ and $x,y$ eligible.
For a simple translation path on $A,B$ the scores are in an orbit
of the form base plus $k\alpha$ plus an integer. Irrationality
makes $k$ unique. Each column $k$ has one score per lane, apart
from at most one exceptional column with both scores $0$ and $1$.
An $A$ loop advances one column and a $B$ loop retreats one. Switches
preserve the column. Three successive switches $x,y,x$ off the
exceptional column would have columns $i,j,k$ with $j\le i$, $j\le k$.
For $k\ge i$ the second $A$ part revisits $A$ at $i$. For $k<i$ the
last switch revisits $B$ at $k$ in the previously used interval
$[j,i]$. Interchanging directions gives the corresponding exclusion
of $y,x,y$. Thus a piece off the exceptional column uses at most
two switches. Cutting at at most four exceptional states leaves at
most five such pieces and at most eight incident edges, so $18$
bounds eligible selections, including contacts. A translation
extension by $c,e$ adds none. Tight $A$ rotations give every length.
On a generic orbit, density supplies an $x$ to the right and a $y$
to the left of any finite range. They join the $A$ and $B$ chains
in a directed cycle through both lanes across that range. Both
lanes cross each generic column inside the same directed component,
outside the single designated-track condition of Theory #175.
[Theory #175](https://github.com/the-omega-institute/trureturing-source-theories/pull/175)

Consider any bounded piecewise-affine potential at price zero with
nonnegative translation losses. Subtract $0$ on $A$ and $sz$ on $B$
from the respective potentials. On each rotation the residual
increments are nonnegative and telescope to a bounded sum. If a
piecewise-affine increment were positive anywhere on an open cell,
it would have a positive lower bound on a smaller interval, which
the irrational rotation visits infinitely often. Hence increments
vanish on all open cells. A dense orbit avoiding the finitely many
breakpoints and their translates makes each residual potential one
constant on all its open cells, say $c_A,c_B$. The right limit of
the loss at the $x$ contact is $c_B-c_A$. The left limit at the $y$
contact is $c_A-c_B$. Nonnegativity forces both to vanish. In open
one-sided neighborhoods the losses are then $s(z-l_0)>0$ and
$s(u_0-z)>0$, tending to zero. The argument permits separate
literal values at cuts. The genuine $A$ rotation reaches $x$
entrances arbitrarily close above $l_0$. After a legal $x$ the $B$
rotation reaches $y$ entrances arbitrarily close below $u_0$.
Thus a positive uniform gap at price zero fails even on reachable
translations.

### 23.1 Literal threshold and exact evaluation

A detour `cer` begun at $(A,z)$ ends at $A_1$. With
$w=\min(1,z+\alpha)$ its mean gain, including possible clipping on
$e$, is

$$
-1+\alpha-\frac{z+\alpha-w}{2}
+\frac32-\frac{\alpha}{2}+\xi-\frac{w+1}{2}
=\xi-\frac z2.
$$

At $z=1-\alpha$ the contact at $E_1$ has zero overshoot. A period
between detour outputs is an $A/B$ walk from $A_1$ to $(A,z)$ and a
detour. It gains at most $\xi$, since the $A/B$ adjusted gains are
nonpositive and both $A$ potentials vanish. The two outside pieces
have bounded gain by the bounded potential and at most one detour
apiece. This proves $V\le0$ for $\xi\le0$, with $V\ge0$ from the
tight $A$ rotations and the physical payoff comparison.

For $\xi>0$, follow the tight $A$ rotation from $A_1$ to a score
$0<z<\min(2\xi,1-\alpha)$ and use the detour. Density ensures
the word search for such a score terminates. Its positive rate
$R_0$ is exact in $K$. A period with rate at least $R_0$ has
duration at most $\lfloor\xi/R_0\rfloor$. Enumerate the physical
$A/B$ prefixes allowed by this bound and take the greatest
full-period rate. Every trajectory has this upper rate with
bounded outside gain, and the maximizing period repeats after a
detour from the physical start. This evaluates $V$ for every
parameter in the family, with exact zero returned for $\xi\le0$.

### 23.2 Coupled returns at equality

At $\xi=0$ and $l_0=1/3$, the supremum of the one-reset returns
from $A_1$ to $A_1$ is zero and unattained. A strict $A$-loop exit
has negative adjusted gain. Otherwise the exit is $r$, with total
gain at most $-z/2$ for the score entering $c$. To attain zero
requires $z=0$ after a tight $A/B$ prefix. A first tight $x$
would need $z=1/3$, outside the orbit $1+\mathbb Z\alpha+\mathbb Z$.
The empty prefix stays at $1$ and a nonempty tight $A$ prefix
lands at $\{n\alpha\}>0$. These scores approach zero through
positive values, proving the claimed supremum.

For the tight $A$ prefixes with $0<z<1-\alpha$ the two marks
are $-1-z$ at $c$ and $1-\alpha/2+\xi+w/2$ at $r$, where
$w=z+\alpha$. Their joint sum is $\xi-z/2$. The closure of the
paired scores is the segment $w=z+\alpha$, $0\le z\le1-\alpha$.
Optimizing the two projections independently gives the spurious
cap $\xi+(1-\alpha)/2$. Even finite mixing gives a false positive
at $\xi=0$. Take the entry from the prefix of length five and
the exit from the prefix of length one. The two actual scores
are $z_5=5\alpha-2$ and $z_1=\alpha$. The mixed gain is
$z_1/2-z_5=(13-9\sqrt2)/2>0$, whereas each actual pair has
negative gain. Mixing the entry at length 29 and exit at length
five gives $(75-53\sqrt2)/2>0$ even within a common tuple of
positive-track fractional buckets.

At the frozen clipping parameters, the word `xaay+cer`
is a one-reset witness from $A_1$ carrying the two eligible
switch marks, the costly $c$ mark and the strict $r$ mark. Its scores, including the initial score,
are $1,\ 1-\alpha,\ 1-2\alpha,\ 1-2\alpha,\ 1-\alpha,\ 1-\alpha,\ 1,\ 1$.
Its $e$ reaches the literal contact $E_1$ and only $r$ is strict,
with overshoot $2$. The four adjusted marks in order are

$$
-s(1-l_0),\quad -s(u_0-(1-2\alpha)),\quad -2+\alpha,\quad 3/2-\alpha/2
$$

at $\xi=0$. The short seam word of §20 clips at its $y$ in these
matrices. The new witness checks the contact with both switch marks
in the same accepted return.

### 23.3 The nine-edge periods and perturbation interval

At the frozen parameters the $A/B$ prefixes of the maximizing
periods visit these scores after each edge, starting at $A_1$.

| Prefix | Successive scores |
| --- | --- |
| -xbay- | $\alpha,\alpha,1,1-\alpha,u_0,0$ |
| -xaby- | $\alpha,\alpha,0,1-\alpha,u_0,0$ |

The first four moves are translations, including the $B_1$ and
$B_0$ contacts respectively at move three. In each full period the
overshoots are $0,0,0,0,\epsilon,-\epsilon,0,0,\sqrt2$.
The $A/B$ gain is $-s(\alpha-l_0)-(1-s)\epsilon$, and the
detour from $A_0$ contributes $\xi$ and returns to $A_1$.
The resulting rate $R=8707/864000-\sqrt2/288$ satisfies
$9R\le\xi<10R$.

For prefix length $n$ compute the maximum mean gain $T_n(v,z)$
from $A_1$ to $(v,z)$. Initialize $T_0(A,1)=0$, all other records
absent. For each retained record and legal $A/B$ edge, use the
literal $z'$ and $q_e(z)$ and maximize $T_n(v,z)+q_e(z)$ into
$T_{n+1}(w,z')$. The same scan can enumerate all words without
merging scores. The best rate is $(\xi-S_n/2)/(n+3)$ for
$S_n=\min_z(z-2T_n(A,z))$. The duration cap gives the following
finite comparison.

| $n$ | Prefixes ending at $A$ | $S_n$ | All minimizing prefixes |
| --- | --- | --- | --- |
| 0 | 1 | $1$ | empty |
| 1 | 2 | $\alpha$ | - |
| 2 | 5 | $1-2\alpha$ | -- |
| 3 | 14 | $3\alpha-1$ | -+- |
| 4 | 41 | $1997/48000$ | -xay |
| 5 | 122 | $5\alpha-2$ | -+-+- |
| 6 | 365 | $\alpha/16-907/48000$ | -xbay-, -xaby- |

Exact comparison of rational pairs gives the greatest rate $R$,
attained by both displayed nine-edge periods. The greatest rate
of any distinct enumerated competitor is $2803/672000$, attained
by `-xaycer`, and is strictly less than $R-1/100000$.
Also $10R-\xi>1/100000$. At the genuine start, `cer` gives mean
gain $\xi-1/4$ and reaches $A_1$. The prelude followed by $k$
copies of either period has literal offline payoff
$\xi-1/2+9kR$, including the free terminal correction.

Over the closed perturbation interval only the $y$ matrix varies.
Each entry changes by at most the absolute change in $\epsilon$.
The min-plus updates then change the mean gain of any fixed
word, divided by its duration, by at most that change. The
finite competitor gap loses at most $2/1000000$, excluding
every distinct competitor of duration at most nine, including the
other duration-nine words. The two witnesses keep their clip
overshoots and their gain formula. In particular $10R-\xi$ loses
at most $10(1-s)/(9\cdot1000000)$, leaving the cutoff against
every duration at least ten in force.

At the frozen parameters the closed translation words $xy$ and
$+xay$ from $(A,l_0)$ earn $s(l_0-u_0)$ and $s(l_0-u_0-\alpha)$.
Their difference is $-s\alpha$. The ratio of the first gain to
$s\alpha$ is irrational because $l_0-1+\epsilon$ is a nonzero
rational. Thus no discrete additive subgroup contains both gains.
A displacement correction or vertex offset cancels on each
closed word. The two $A$ loop displacements also generate a
nondiscrete subgroup.

## 24. Q6.1 scope, sources and replay

Meyerovitch and Young pose Question 6.1 in arXiv:2603.21449v1 for arbitrary
primitive $G,H$ and $K$-valued payoff tables. We use the displayed
equation (6), with Bob walking in $G$ as in §5. The nearby prose
names $H$ for Bob. Theorems 22.1 and 23.1 give exact computation
on the stated certified two-state class, including the decidable
four-vertex family. Field membership for arbitrary primitive games
remains open here, and the full two-state domain is outside the
proved hypotheses. Theory #68, Theorem 22.1 in its own manuscript,
rules out unrestricted exact output with decidable zero comparison
even on promised $K$-valued instances. It uses a complete
nine-state Bob. Its computability obstruction leaves field
membership open. [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) ·
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) ·
[Theory #68](https://github.com/the-omega-institute/trureturing-source-theories/pull/68)

The manuscript incorporates the independent audit's second
maximizing word, same-duration gap, literal contact witness and
certificate scope. The archived proof and audit retain their input
bytes. The publication replay extends the audited script to check
both periods from the genuine start. It checks the contacts and
exact finite table and compares 1,440 short Alice words with
exhaustive offline Bob payoffs. The independent audit also checked
both conditional terminal scores against 1,076,892 Alice word and
Bob path combinations. The general strip, count and coupled Bellman
algorithm is proved in §22.
[Original proof](../q61-edge-dependent-toll-20261202/proof.txt) ·
[Independent audit](../q61-edge-dependent-toll-20261202/audit.txt) ·
[Replay](../q61-edge-dependent-toll-20261202/replay.py)

Run `python3 -B docs/develop/q61-edge-dependent-toll-20261202/replay.py`
from the Theory checkout.

## 追加锚（本行以下为增补区）
