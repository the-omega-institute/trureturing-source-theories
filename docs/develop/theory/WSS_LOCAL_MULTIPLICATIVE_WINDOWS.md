# Uniform multiplicative-window abundance of non-Wall–Sun–Sun primes

## Result
Let W be the Fibonacci Wall–Sun–Sun primes p>5, and let N(a,b)=#{non-WSS primes in [a,b]}. Unconditionally:
 liminf_{X→infinity} N(X,(19/6)X) / (pi((19/6)X)-pi(X)) >= 5709079/3253250000 > 0.00175,
 liminf_{X→infinity} N(X,(10/3)X) / (pi((10/3)X)-pi(X)) >= 77371579/3503500000 > 0.022.
In particular every sufficiently large multiplicative interval [X,(19/6)X] contains non-WSS primes, indeed at least (0.0038-o(1)) X/log X, and every such interval with ratio 10/3 has at least (0.0515-o(1)) X/log X. The result is for all sufficiently large X, not infinitely many scales or a global cumulative lower density. No RH/abc assumption. The protected >19.37% global liminf alone would only yield non-WSS in every sufficiently large [X,r X] for r>1/0.1937, i.e. >5.16. This is a distinct local abundance consequence of the actual weighted determinant profile, not another global density parameter tune and no new WSS solution/KPI. No explicit numerical threshold X because PNT asymptotics.

Library-first actual protected source-theories/dev docs/develop/theory/WSS_PARTIAL_CLEARING_REFLECTION_DENSITY.md #2206, and WSS_REFLECTED_ODD_POLE_SCHUR_DENSITY.md #2188. These give the underlying rational determinant identities and all unconditional/WSS rank bounds; do not repeat them or claim new rank geometry. Primary Nishibuchi arXiv:2612.24870v2, original non-WSS count >4.07%, and Ogarko arXiv:2612.36233v2 base-2 determinant weighted method credited. Bounded search of WSS non-WSS prime multiplicative intervals and latest protected WSS PRs found no same local-window bound; no independent first-solve claim.

## 1. Actual donor budget
For legal L multiples of 3, the two actual nonsingular cleared integer harmonic determinant matrices on I={odd indices <=4L/3} union {even indices <=2L/3}, each of size L, have individual logarithmic determinant upper bound (G+o(1))L² with G=89/27. Their shapes exchange split/inert p modulo5. At large p the actual reflected-odd-pole Schur theorem supplies
 v_p(det A_i) >= L (b_shape(p/L) + 1_W(p) q_shape(p/L)) - O(1),
for each individual matrix i. Profiles and actual clearing conditions established in donor #2188, no new synthetic lower bound. The unconditional G budget is reduced by:
 * averaged unconditional rank profile integral B=661/1638,
 * fixed prime2 contribution >77/250,
 * full reflection disjoint prime interval lower 69041/10^6,
 * #2206 additional partial-clearing reflection lower 13/540 in disjoint interval 2/3<x<=1.
All three contributions disjoint from W-only shape profiles and each other (as proved in donor #2206); no adding two matrices as if independent. Average the two determinant inequalities; b and q become pointwise arithmetic mean after exchange of shapes, so no assumption on distribution of W between the split and inert classes. PNT for ordinary primes gives unconditional b integral. The O(1) valuation losses sum weighted log p to O(L)=o(L²) because support bounded and p~L; all fixed/secondary donor contributions already asymptotic. Thus, for q=(q1+q2)/2,
 limsup_{L→infinity,3|L} 1/L sum_{p∈W} q(p/L) log p
 <= G-B-77/250-69041/10^6-13/540
 = 226739269/91000000 =: C.
This is exactly the old protected global weighted budget BEFORE its multiscale liminf density argument. We use only one legal matrix scale and do not optimize parameters across scales.

## 2. Exact affine profile and local integrals
For comparison with the literal donor, define shape parameters (alpha,beta,tau)=(1/5,1/3,2/3) or (1/3,3/5,2/5). Its leading counts are
 O=min(2/3,tau*x/2), E=min(1/3,alpha*x/2), j=O+E,
 t=(beta-alpha)x/2,
 zE=max(0,min(2/3,beta*x)-alpha*x)/2,
 zO=max(0,beta*x-max(alpha*x,x-4/3))/2,
 v=max(0,min(2/3,beta*x)-max(alpha*x,x-4/3))/2,
 z=zE+zO, m=t-z+2v,
 uo=max(0,min(4/3,tau*x,x-2/3,2x-4/3))/2,
 ue=max(0,min(2/3,alpha*x,x-4/3))/2, u=uo+ue,
 h=max(0,2j+z-1-min(u,m)),
 b=max(0,2j+z-1-min(u,m+2min(uo,ue))), q_shape=h-b.
From direct max/min affine algebra on these exact definitions the averaged q profile is:
 [0,4/3]: 0,
 [4/3,5/3]: x-4/3,
 [5/3,2]: 3x/5-2/3,
 [2,5/2]: x/10+1/3,
 [5/2,10/3]: x/30+1/2,
 [10/3,5]: -x/15+5/6,
 [5,15/2]: -x/10+1,
 [15/2,15]: -x/30+1/2,
 [15,infinity): 0.
Adjacent expressions agree at every endpoint, so assigning endpoint to either gives same value. This finite partition is derived by recursively splitting min/max intersections of exact rational affine pieces (see replay); raw donor function cross-check at 15001 rational mesh points supplementary, not numerical proof of equality. Exact max q=11/18 and integral of q over whole support 34/9 agree with prior table. In particular,
 ∫_[3,19/2] q dx=1799/720, with surplus Δ1=1799/720-C=5709079/819000000>0;
 ∫_[3,10] q dx=931/360, with surplus Δ2=931/360-C=77371579/819000000>0.
These are exact rational integrations of pieces above, not extrapolated numerics.

## 3. Local lower bound from restricted weighted sum
For any fixed 0<a<b<=15 and Δ=∫_a^b q-C>0, all legal L tending infinity satisfy
 (1/L) sum_{aL<=p<=bL, p non-WSS} q(p/L) log p >= Δ-o(1).
Indeed the unrestricted prime weighted sum over this interval divided by L tends to ∫_a^b q by PNT/partial summation, since q continuous piecewise affine (endpoints at individual primes irrelevant O(log L)/L). The WSS component inside this interval cannot exceed its FULL weighted budget C+o(1), because q>=0 everywhere; subtracting gives the asserted bound. This neither assumes nor imposes any lower bound on WSS status outside the interval.
Since q<=Q=11/18 and log p<=log(bL), the ordinary count satisfies
 N(aL,bL)>= (Δ-o(1)) L/(Q log(bL)).
The ordinary prime count in this interval is (b-a+o(1))L/log L. Hence
 liminf_{3|L,L→infinity} N(aL,bL)/(pi(bL)-pi(aL)) >= Δ/(Q(b-a)).
Now take arbitrary real X tending infinity, choose legal L=3 floor(X/(3a)) (positive eventually), so aL=X+O(1), bL=(b/a)X+O(1), uniformly bounded absolute errors. Endpoints shift by O(1) integers and thus O(1) prime counts; this is o(X/log X), uniformly. Therefore
 liminf_{X→infinity} N(X,(b/a)X)/(pi((b/a)X)-pi(X)) >= Δ/(Q(b-a)).
No suitable subsequence of X is assumed; the original protected determinant budget holds at every legal L and PNT yields the limit along all of them. Single endpoints may be counted by N inclusive while pi difference excludes lower endpoint, harmless at this asymptotic scale.

Substitute a=3,b=19/2, b/a=19/6:
 Δ1/[Q*(13/2)] =5709079/3253250000 >175/100000,
 Δ1/(Q*3)=5709079/1501500000 >38/10000.
Thus >0.175% local relative lower density and asymptotic count coefficient >0.0038 X/log X. For a=3,b=10, ratio10/3:
 Δ2/(Q*7)=77371579/3503500000 >22/1000,
 Δ2/(Q*3)=77371579/1501500000 >515/10000.
Thus >2.2% local relative lower density and count coefficient >0.0515 X/log X. In both cases, strict positive lower bound implies every sufficiently large window contains non-WSS. The exact replay checks all piece arithmetic and fractions. Written mathematical deduction with exact arithmetic only; no claimed Lean formalization, no numerical finite threshold, no proof of existence/nonexistence of WSS primes.

## Appendix. every large multiplicative window has non-WSS primes in EACH split/inert class

Under the same protected individual determinant budget #2206 used in jan03-wss-local-multiplicative-window-proof.md, let C be either the split or inert rational prime class in Q(sqrt5). Then
 liminf_{X→infinity} #{non-WSS p in C∩[X,(25/4)X]}/#{p in C∩[X,(25/4)X]}
 >= 240642139/51597000000 > 0.00466.
In particular each of these two classes separately contributes non-WSS primes in EVERY sufficiently large [X,25X/4], indeed count at least (0.01224-o(1))X/logX per class. This is a local classwise distribution consequence, not independent KPI. No RH/abc or WSS-existence claim.

Proof: choose one of actual original/companion integer determinant matrices assigning shape1 to the given class C. Its unconditional averaged-in-prime-classes budget is the same G-B-dyadic-reflection-partial =226739269/91000000 = D by PNT/AP and protection #2206; the individual (not merely matrix-averaged) proof gives identical leading unconditional pole and reflection integrals because split/inert prime density each 1/2 and shape swap exchanges integrals. Drop the nonnegative W-only contribution of the OTHER class to obtain
 limsup_{3|L,L→infinity} 1/L sum_{p∈W∩C} q1(p/L) log p <= D.
The exact shape1 q1 affine profile from same donor formulas:
 [0,4/3]:0; [4/3,5/3]:x−4/3; [5/3,10/3]:x/5;
 [10/3,5]:2/3; [5,15]:1−x/15; [15,infinity):0.
Its maximum is 2/3. PNT/AP gives half the unrestricted q1 integral over any fixed interval on C. Take a=9/4,b=225/16, hence b/a=25/4. Exact integral
 (1/2)∫_a^b q1=115661/46080,
 surplus Δ=240642139/13104000000>0.
Nonnegativity and the individual budget therefore force class C weighted non-W mass on [aL,bL] >= (Δ−o(1))L, so count >= (Δ−o(1))L/[(2/3)log(bL)]. Total primes in class on interval =(b−a+o(1))L/(2log L), giving relative liminf 2Δ/[(2/3)(b−a)]=240642139/51597000000. Count after changing arbitrary X to legal L as in main theorem is >=(Δ/[(2/3)a]−o(1))X/logX = (240642139/19656000000−o(1))X/logX. Exact arithmetic. No independence of prime class and W status assumed. Previous global classwise >3.5% bound would only guarantee local existence for ratios >28.5, so this is a stronger uniform local conclusion for each class. Same proof dossier as main local-window bound, not a separate result or open-problem closure.
