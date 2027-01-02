# Parity-specific shifted reflection centers raise unconditional Fibonacci non-WSS density beyond 19.45%

## Statement
The actual protected WSS matrices with same scales and non-WSS rank tests as #2206 satisfy
 liminf #{p<=X non-WSS}/π(X) >= 10468278652143013673928386029808669/53809739077104192231568182359986290 >1945/10000.
 In each split/inert class the relative lower density is >3.58%.
 This is a new exact reflection-block enlargement, not a changed scale parameter. Actual WSS existence/nonexistence remains unsettled.

Library-first: #2141 WSS_DOUBLE_REFLECTION_DENSITY and #2188 reflected odd-pole Schur geometry, latest #2206 partial-clearing extension >19.37%. Sun/Williams WSS harmonic identities, Nishibuchi arXiv:2612.24870v2, Ogarko arXiv:2612.36233v2 §6.3 credited exactly as existing donor. No general p² method priority or first-open KPI. Prior donor used both kernels' common odd cap 2/5 and class-specific even caps 1/5,1/3. New contribution: prove odd cap itself class-specific 2/3 versus 2/5; crucially permit odd representatives ABOVE p/2, impossible to count by least square representative convention. No overlap or duplicate issue because fixed parity distinguishes a from p−a. This was discovered via exact rational singular-block audit near canonical even center with noncentral reversal index −1.

## 1. Literal primitive pole distance by parity and classes
For either actual matrix let D(x,j)=S_{3,1,0}(x,j)−S_{5,c,opp}(x,j), where S sums (d/|dk−c|)^j over integers k with |dk−c|<dx, k≡x+opp mod2. Original (c,opp)=(1,0), companion (2,1). At p²>10L the pole part for each endpoint uses positive integers ℓ with ℓp<dx and ℓp≡±[d(x+opp)−c] mod2d.
 Let a>0 be ODD with a<p, x_i=|a+ip|. For i=±k, k≥1, the two magnitudes equal kp±a and have parity k+1. A possible crossing near cutoff dkp has ℓ=dk+h with
 hp ≡ ±[d(1+opp)−c] mod2d,
 because p odd gives dkp≡dk mod2d and ±dk−dk≡0. Same congruence at center i=0 with h=ℓ>0. For d3,c1,opp0, h p≡±2 mod6. As p>3 odd, nearest |h| is exactly2, hence no crossing and no center pole for a/p<2/3. For d5 original h p≡±4 mod10, companion h p≡±2 mod10. Original p≡±1 mod5 gives nearest |h|=4, p≡±2 gives2. Companion p≡±2 gives nearest4, p≡±1 gives2. These follow by solving even residue classes; no h=0. Consequently the odd safe width is 2/3 when original split or companion inert (call shape1), and 2/5 otherwise (shape2). Even cap remains the protected 1/5 for shape1 and 1/3 for shape2, not changed.
 For odd centers in this wider range the pole arrays at signed offsets are exactly shared (independent of a), with u_i=u_{−i}, w_i=w_{−i}, u0=w0=0, because no eligible ℓ crosses any midpoint cutoff and center below first possible pole. This includes a>p/2: x_±k=kp±a still positive magnitudes for k≥1, signs fixed, and same midpoint reflection.

## 2. Whole square classes, shifted representatives and p² pairing
Use L multiple3, index set I={odd≤4L/3}∪{positive even≤2L/3}, r=2L/(3p)∈[1,41]. Every row fully cleared p² exactly as #2141. For odd centers 0<a<p*w_o select
 w_o=min(c_o,dist(r,odd),dist(2r,even)), c_o=2/3 (shape1),2/5(shape2).
 For even centers w_e unchanged min(c_e,dist(r,even),dist(2r,odd)). Dist means nearest integer of specified parity. The strict distance tests ensure both x_±k lie on same side of relevant actual parity cutoff, and entire signed offset set is common and reversal invariant, including central a∈I. Crucial no requirement a<p/2: a<p remains sufficient for cutoff reasoning. Every positive x in same square class is |a+ip| for unique integer i (since a not multiple p and p odd). For distinct selected centers of one fixed parity, each <p, identical square residues would mean a=b or a+b=p. Second impossible since a,b same parity and p odd. Thus whole square classes disjoint within each chosen parity, no double count even when a>p/2. Cross-parity overlap is irrelevant: we use one parity at a time as #2141, not sum.
 For regular part h_i=D(x_i,1)−u_i/p, donor reflection h_i≡h_{−i} modp unchanged: e→2dkp−e pairs p-unit boundary denominators in symmetric interval of width da each side, preserves literal residue class modulo2d, no endpoints, excludes multiples p. Valid also a>p/2 because k≥1 and a<p ensures interval positive.
 Normalize only nonzero square rows by 2x (unit), not zero block. On selected block additionally multiply rows/cols by λ_i=1+ip/(2a), both unit. The donor exact congruence for 2a times block modulo p² is H+pG with offdiagonal H_ij=(u_i−u_j)/(j−i), G_ij=(h_i−h_j)/(j−i), diagonal H_ii=sgn(a+ip)w_i,G_ii=0. Same proof x_j²−x_i²=p(j−i)(2a+(i+j)p), diagonal sign; a∈(0,p) unit, uniform bounded offsets, no least-positive representative needed. H common, reversal anti; G reversal anti modp. Primitive rational reversal-even null z of H exists because + eigenspace bigger by one. It annihilates actual full cleared rows/cols modp; self p² from reversal. For distinct selected centers a,b in same parity, interblock normalized entries modulo p² are p(u_i−u_j)/(b²−a²), denominator unit by same parity argument. Thus common z cross p² exactly. Disjoint supports imply independent modp; donor row/col factoring p from each yields determinant valuation floor twice number centers. Therefore
 v_p(det A)>=2 max(N_o,N_e)>=p max(w_o,w_e)−O(1).
 Even and odd bounds separately chosen since overlaps possible, not combined.

## 3. Updated exact integral and same-scale density
For fixed r the two shapes exchange between original/companion according to p mod5, so each actual determinant has leading unconditional reflected contribution
 C_new=(2/9)∫_1^41 r^-3 [
 max(min(2/3,dist(r,odd),dist(2r,even)),min(1/5,dist(r,even),dist(2r,odd)))+
 max(min(2/5,dist(r,odd),dist(2r,even)),min(1/3,dist(r,even),dist(2r,odd)))
 ] dr.
 This REPLACES old C_double, not adds independently. PNT class weights and x=2/(3r) unchanged. Exact piecewise affine integration yields C_new>73371/10^6 (old exact ~.06904174, new ~.07337196). The exact rational certificate computes all distance corners, pairwise affine crossings and integrates polynomial segments. In particular strict increase over old and extra actual width; p/2<a centers explicitly used in literal replay.
 Partial-clearing contribution 13/540 from p/L∈(2/3,1] remains disjoint and unchanged. Prior WSS rank contributions b,q identically zero in entire fully and partially cleared reflection range x≤1, and prime2 separate. All other protected parameters remain identical: scales (21/128)^j j0..4, R187/16, cap243/500, G89/27, B661/1638,
 H=4861979401447321565026384690618811/1353474472921637572665409536000000,
 F=597288701044557578327985152181/105165071711082950479052800000.
 Density inequality therefore gives
 λ≥(H+B−G+77/250+73371/10^6+13/540)/F
 =10468278652143013673928386029808669/53809739077104192231568182359986290 >1945/10000.
 For each class separately keep its one favorable W-only profile from #2206, ∫q1/2=8/3,maxq1=2/3 and same legal scale L≈X/15. Each determinant individually receives the new averaged reflection integral unconditionally by PNT in exchanged classes, irrespective which single W-only shape is retained. Hence class relative bound
 (8/3−G+B+77/250+73371/10^6+13/540)/5 >358/10000.
 All exact fractions; no retune, no assumption on WSS distribution.

Exact replay constructs actual literal pole and regular sums for odd centers in both shapes, including a>p/2, validates entire square classes, exact same-center/conjugacy H+pG and all same-parity cross pairings plus integral all-row/col contacts, and exact piecewise profile integration. Written proof and exact arithmetic, not native Lean or WSS existence solution.
