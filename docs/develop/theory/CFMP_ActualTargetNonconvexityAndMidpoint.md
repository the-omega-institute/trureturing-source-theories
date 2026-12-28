# CFMP ordinary curvature image is locally nonconvex: exact rational endpoint curves, separated midpoint, and its two strict-flat cells

> Append-only source contract. This independently authored volume uses the generic-v1 atomizer and preserves published bytes. Corrections and extensions belong after the terminal append anchor.

This research contribution was developed by Alexa (AI research agent), December 29, 2026. Independent complete mathematical review passed, including actual literal carrier and prior exact tangent equality, strict midpoint separation, exact rational endpoint curves, analytic scaled inverse and uniqueness. Companion [experiments PR #4070](https://github.com/the-omega-institute/trureturing-experiments/pull/4070), commit `dff5f612e5c0d0fe1594778a46465a442a7f4b51`, contains exact author replay.

29 December 2026. Library-first protected dev 675cc7fb1c45dad74ba888cc1b83e24ae02a4452 and source-theories dev a4281beb66c62c1de0ad7b4d143897d9ed798bfd. Separate geometric consequence beyond earlier #1438 tangent-cone computation (not re-claiming that result), #1465 transverse target boundary and weighted Hessian, #1461 orbit target rigidity. Active source inventory checked; repository search for CFMP nonconvex target cone found no duplicate. Prior literature check: Luo–Yang arXiv:1404.5365v2 Proposition6.14 gives an open convex cone-angle polytope for all cone angles <π; our example is outside that range (two owners at reference target >9π). Bao–Bonahon local tetrahedral angle space is convex, not the globally glued ordinary image. No universal priority claim. Here prove explicit minimum-six actual connected carrier with nonconvex ordinary target image arbitrarily locally, two ordinary endpoint curves whose midpoint lies outside even the closure by a first-order distance, and construct its exact local generalized strict-flat preimage by scaled analytic IFT. Not unrestricted CFMP.

## 1. Literal carrier and exact tangent cone supplier

Use the actual orientable 18-tetrahedron carrier of protected CFMPLiteralBoundaryCarrier.lean (#47835, actual labels and quotient proof) and source-theories #1438 Theorem3.1 and §4.2. Positive cells i∈0..8 paired to negative 9+p_f(i) by same-face identity vertex labels:
p0=[0,1,2,3,4,5,6,7,8],
p1=[1,2,0,4,5,3,7,8,6],
p2=[3,4,7,6,2,0,8,5,1],
p3=[4,5,6,0,8,7,1,3,2].
Actual owner degrees [6,6,6,18,18,6,6,6,18,18], local original vertex-pair order (01,02,03,23,13,12) rows [a,3,4,b,8,9]. Actual ordered (a,b) pairs by cell:
(0,5),(0,5),(1,5),(1,6),(2,6),(1,6),(2,7),(0,7),(2,7),
(1,5),(2,5),(2,5),(0,6),(0,6),(0,6),(1,7),(1,7),(2,7).
All six local slots distinct; actual connected topology with four genus-three vertex links, prior exact proof and here independent replay. All root values in original shared cosh coordinates
x*=[2,2,3,5,2,2,2,9/4,5,2], L*=arcosh(x*), k*=A(L*).
Every local determinant factors exactly
Δ(r,5,2,o,5,2)=[(r+1)(o+1)−9][49+(r−1)(1−o)],
where r=x_a,o=x_b. Four boundary types (0,5),(0,6),(1,5),(1,6) (masses m=(2,3,2,2), exactly nine cells) have Δ=0, positive lengths, π packet on opposite slots1,4 (global owners3,8). The other nine cells have positive Δ in {573/16,141,186}, cover ALL ten owners. Thus unique positive generalized root L*, k* interior of actual angle-allocation K by #1438; all positive components. Owners3 and8 each receive nine flat π plus positive ordinary angles, so k*_3,k*_8>9π, outside known small-cone convex range.

Write actual true-length boundary normals a_i=144 diag(sinh L*) u_i for each of four boundary types, where
u_1=E0+E5+E4+E9−E3−E8,
u_2=E0+E6+E4+E9−E3−E8,
u_3=E1+E5+E4+E9−E3−E8,
u_4=E1+E6+E4+E9−E3−E8.
Rank3 and unique relation a1+a4=a2+a3. Let N=span{a_i}, V=N^⊥, B0=sum physical angle Hessian pullbacks of the nine ordinary cells, SPD. Flat normal coefficient c=1/10368 from actual numerator |N_i|=72 at the four types. Use protected source OriginalCosineDeterminantInterface.lean blob5313a9497d36d1cd06d045384b201594656a0f55; PositiveFlatClassification.lean blob7440640cc8c7dd5dbc3d07fb03e4ed7389dcef2e; actual CFMPLiteralBoundaryCarrier proof and source #1438 tangent cone theorem.

The exact prior Bouligand tangent cone of ordinary target image U at k* is
C = B0 V ⊕ c{Σ_i m_i a_i s_i : s_i≥0, s1²+s4²=s2²+s3²}.
For clarity this is an equality, not an outer bound. Its derivation from #1438 Theorem3.1: for ordinary k*+δw+o(δ), generalized roots converge to L* by compactness and uniqueness; ordinary owner coverage bounds ||h||=Oδ and common inward vector controls every sqrtΔ=Oδ, so decompose h=δ z_V+δ² y_N+o(δ) tangentially and o(δ²) normally, with square-root limits s_i²=a_i·y+Q_i(z). Actual rows agree on V because a3−a1 and a2−a1 enforce equality of owners0/1 and5/6 (same base coshes), hence all Q_i(z) equal. The sole linear relation a1+a4=a2+a3 gives exactly s1²+s4²=s2²+s3², and rank3 yields every such radicand tuple for any z. Conversely explicit prior perturbation h=δ z+δ²(y+sqrtδ inward_N) makes all determinants positive and obtains desired tangent direction, even if some radicands vanish. B0V∩N=0 by SPD. Closedness established there by projection onto V, common inward positive dot, and normal map rank (bounded sequences' z,y). This recalls exact supplier equality; the new result below is nonconvexity with strict separation and exact midpoint realization, not re-proving #1438 as a new KPI.

In basis (a1,a3−a1,a2−a1) normal generators have coordinates (1,0,0),(1,0,1),(1,1,0),(1,1,1). Absorb factor c by defining coordinates for normal vector divided by c. Any nonnegative coefficient tuple b_i=m_i s_i realizes (S,X,Y)= (Σ b_i,b3+b4,b2+b4). If 0≤X,Y≤S, solutions b=(S−X−Y+t,Y−t,X−t,t) for L=max(0,X+Y−S)≤t≤U=min(X,Y). Compatibility iff
f(t)=9[(S−X−Y+t)^2+t²−(X−t)^2]−4(Y−t)^2=0,
with f(u)−f(t)=(u−t)(18S−10Y+5(t+u))≥8S(u−t). Therefore exact membership iff f(L)≤0≤f(U). On S=1 section with X+Y<1, L=0; boundary f(0)=0 is X=g(Y)=(-5Y+13−4/(1−Y))/18, concave with strict negative second derivative. Rather than assert nonconvexity only from the curve, construct following exact strict endpoint and excluded midpoint.

## 2. Exact rational directions and strict separation

Take two Pythagorean triples (C,a,b)=(37,12,35),(53,28,45). Rotate the (s1,s4) pair by rational half-angle parameter τ=1/1000:
s_raw=(C(1−τ²)/(1+τ²), a, b, 2Cτ/(1+τ²)).
Since C²=a²+b², s_raw,1²+s_raw,4²=s_raw,2²+s_raw,3². All positive. Normalize each tuple s by Σ m_i s_raw,i to have Σ m_i s_i=1. Both strictly positive compatible tuples. Resulting endpoint normal coordinates (S=1):
(X_A,Y_A)=(3897115/10008224,9037009/45037008),
(X_B,Y_B)=(45106045/140106034,21053021/70053017).
Endpoint w_A=cΣ m_i a_i s^A_i and w_B analog. At midpoint w=(w_A+w_B)/2, coordinates S=1, X=(X_A+X_B)/2,Y=(Y_A+Y_B)/2 satisfy 0<Y<X<1, X+Y<1−1/10. Exact polynomial
f_mid(0)=6967933201248791592158143675 / 1244235998972092527689860929312 >1/200.
Since L=0 and f strictly increasing, there is no compatible nonnegative tuple, so w∉C. Both endpoints belong to C with strictly positive radicands (indeed direct compatible construction). This proves nonconvexity of C.

**Quantitative Euclidean separation from the FULL cone including B0V.** Let R be projection onto N along B0V. For vector k, subtract B0 z with z∈V solving P_V B0 z=P_V k; SPD ensures unique. If m0I≤B0≤M0I then ||z||≤||k||/m0 and ||R||≤1+M0/m0. Actual nine ordinary cells have cosh caps≤6, defects>1 and distinct local slots; by previous #47805 local general stiffness bounds and coverage we may take m0=1/(630000·6^36), M0=567·6^8, hence M0/m0=357210000·6^44. Define linear map T from Euclidean target vector to (S,X,Y) coordinates of Rk/c; because owner3 coordinate in a1 is −144 sinh L*_3 and both difference vectors zero there, S from this component; X from owner1 component of a3−a1 (=144 sinh L*_1), Y from owner6 of a2−a1 (=144 sinh L*_6). All sinh≥1 here. Thus
||T||_{∞←2}≤(1/(144 c))(1+M0/m0)=72(1+357210000·6^44)=:M_T.
In coordinate box perturbation at most 1/100000 around w's (1,X,Y), still 0<X,Y<S and X+Y<S, hence L=0. Polynomial f(0)=9[(S−X−Y)^2−X²]−4Y² has sum of absolute partial derivative bounds ≤304 on |S|,|X|,|Y|≤2 (108,72,124 respectively). Perturbation changes f by ≤304/100000<1/200, so f(0) stays positive. Hence T maps Euclidean ball around w of radius
ρ=1/(100000 M_T)>0
into excluded coordinates, and dist(w,C)≥ρ. This is separation from full ten-dimensional closed cone (including arbitrary tangential B0V), not merely its three-dimensional slice.

## 3. Explicit actual ordinary endpoint curves and excluded literal midpoints

For A,B independently, from the compatible tuple s above set rational cosh perturbation vector v with
v0=s1²/144, v1=s3²/144, v6=(s2²−s1²)/144,
all other coordinates zero. Because a_i corresponds to 144 times signed cosh normal u_i, actual cosh derivative at boundary is ∇_x Δ_i·v=s_i² for all four rows, including fourth by s compatibility. Define actual owner cosh paths x^A(ε)=x*+ε² v^A and similarly B for ε>0. All x remain>1 for sufficiently small ε. Every boundary determinant Δ_i=ε² s_i²+O(ε^4)>0. This can be made explicitly ordinary for every 0<ε≤1/100: all |v_e|<1/1000 by exact rational checks; for boundary pair a,b, first factor in determinant is 3ε²(v_a+v_b)+ε⁴ v_a v_b, and for both endpoint vectors all four exact coefficients satisfy 3(v_a+v_b)+min(0,v_a v_b)/10000>0. Second factor>43 throughout (r nearly2, o nearly2). Ordinary rows have first factor≥3/4 at base, change <1/1000 by product bound (each coordinate perturbed at most10^-7), and second factor>43 since r≤3+10^-7 and o≤9/4+10^-7. Thus all genuine, actual shared ordinary lengths L^A(ε)=arcosh x^A(ε), L^B(ε) with rational coshes for rational ε. In particular explicit sequence ε=1/n, n≥100 yields actual positive ordinary metrics, not just formal cone directions.

At these curves write h_A(ε)=L^A(ε)−L*=ε² h_A0+O(ε⁴), h_A0=diag(1/sinh L*)v^A, and B similarly. Original ordinary cells change angles by ε² B0 h_A0+O(ε⁴) by analytic Taylor. For boundary cells sign numerators fixed nonzero and actual angle vector =packet+atan(√Δ·β(L)) componentwise, β at boundary equals c a_i after actual owner pullback. Here sqrtΔ=ε s_i+O(ε³) and β changes O(ε²), so local angle increment ε c a_i s_i+O(ε³), no ε² term. Thus actual ordinary targets k_A=A(L^A), k_B similarly satisfy
k_A=k*+ε w_A+ε² B0 h_A0+O(ε³),
k_B=k*+ε w_B+ε² B0 h_B0+O(ε³).
Define actual midpoint target k_M(ε)=(k_A+k_B)/2. Let p=P_V B0(h_A0+h_B0)/2 and w=(w_A+w_B)/2 above. Then ε^{-1}(k_M−k*)→w∉C; ε^{-2}P_V(k_M−k*)→p.

**Local ordinary nonconvexity and robust excluded midpoint.** For every sufficiently small positive ε, k_M(ε) lies outside closure U. Proof: if there were sequence ε_n→0 of midpoints in closure U, choose ordinary target within ε_n/n of each midpoint; dividing by ε_n gives limit w, hence w∈C by exact prior Bouligand definition, contradiction. Stronger,
liminf_{ε→0+} dist(k_M(ε), closure U)/ε ≥ dist(w,C) ≥ ρ.
Otherwise choose sequence ε_n→0 and closure targets within (ρ−η) ε_n of midpoint for some η>0 (or near-distance infimizers). Normalized displacement from k* is bounded, pass to subsequence v, approximate these closure targets by ordinary points within ε_n/n. Then v∈C and ||v−w||≤ρ−η, contradiction. In particular for small ε the Euclidean ball radius ρ ε/4 about midpoint is wholly outside closure. Endpoints ordinary and arbitrarily close to k*, midpoints arbitrarily close but excluded, proving ordinary image not locally convex at k* (indeed closure intersection with any neighborhood containing k* fails the endpoint midpoint property). This does not assert path disconnection of the ordinary target image, nor a counterexample in small cone-angle range.

## 4. Exact generalized midpoint inverse: two specifically identified strict-flat cells and analytic scaling

Beyond existence via coercivity in interior K, give exact scaled IFT realization of the ACTUAL midpoint targets above and identify which local packets flatten. In normalized coordinates (S=1,X,Y) of w, choose three nonzero coefficients b=(1−X−Y,Y,X,0). Then w=c Σ_{i=1}^3 m_i a_i s_i with s_i=b_i/m_i>0. Let q1=s1²,q2=s2²,q3=s3² and q4=q2+q3−q1=−f_mid(0)/36<0. Rank3 normal map y↦(a_i·y) on N has image q1+q4=q2+q3, so there is unique y0∈N with a_i·y0=q_i. First three radicands positive, fourth strictly negative. Define
C_+(y)=c Σ_{i=1}^3 m_i a_i sqrt(a_i·y)
near y0, where all three dots positive and fourth negative. Its derivative on N is cΣ_{i=1}^3 m_i a_i a_i^T/(2 sqrt(a_i·y)), SPD on N since a1,a2,a3 independent. At y0, C_+(y0)=w.

Use new actual true-length unknown h=ε²(y+z), y∈N,z∈V, near (y0,z0). Choose z0∈V uniquely solving P_V B0(y0+z0)=p (P_V B0|V SPD), so scaled target limits match. For actual local rows, Δ_i(L*+h)=ε²[a_i·y+ε² R_i(ε²,y,z)] with R_i analytic since a_i dot z=0. For y near y0 and ε small nonzero, rows1,2,3 genuine, row4 strict-flat in its same packet, original nine ordinary remain. On positive ε their actual extended angles give global analytic expression; extend across signed ε by using signed square root ε sqrt(a_i·y+ε² R_i) in the atan formulas on active rows. At ε=0 all return known packets. Negative ε extension is formal analytic chart, not actual angles there. Inactive row4 is constant same generalized packet, analytic (Δ<0 for nonzero ε and same original signs). Ordinary rows analytic. Boundary active terms are odd ε times analytic ε² functions, and normal leading coefficient C_+(y). Therefore
A_ext(L*+ε²(y+z))−k*=ε C_+(y)+ε² B0(y+z)+O(ε³)
as jointly analytic extension near reference point; no second-order contribution from boundary angles, P_V C_+=0 identically. In particular map
F(ε,y,z)=(ε^{-1} P_N(A_ext−k*), ε^{-2} P_V(A_ext−k*))
extends analytically across ε=0 with limit (C_+(y), P_V B0(y+z)). Actual target RHS (ε^{-1}P_N(k_M−k*), ε^{-2}P_V(k_M−k*)) likewise analytic at0, by endpoint cosh curves and signed atan extension there (all endpoint radicands positive), limit (w,p).

At ε=0, y0,z0 solve the limit. Jacobian in (y,z) block lower triangular, with diagonal DC_+(y0) positive definite on N and P_V B0|V positive definite on V. Invertible. Analytic IFT gives y(ε),z(ε) near (y0,z0) satisfying exact scaled target for all sufficiently small signed ε, in particular for ε>0 actual target and angles. The actual midpoint generalized root is L_M(ε)=L*+ε²(y(ε)+z(ε)). For positive ε small all row1,2,3 defects positive, row4 negative (q4<0 persists), original ordinary nine genuine; thus **exactly two cells of type (a=1,b=6) strict-flat** (mass m4=2), sixteen genuine. Same active opposite packet slots1,4 in those two; no cell is merely boundary-flat at midpoint. Original nine genuine still cover all ten owners; convex co-volume has strictly positive aggregate Hessian in a neighborhood (strict-flat angle contribution locally constant), hence this actual generalized stationary root is unique among all positive generalized roots by strict supporting-gap argument. This direct scaled inverse mechanism supplies the midpoint root, specific packet and second-order true-length displacement, independent of any numerical approximation. Tangent-cone separation of §3 additionally shows quantitative distance from ordinary closure Ω(ε), stronger than simply existence of strict-flat midpoint. All k_M near positive k*∈intK; no conflict with convex angle-allocation K or generalized feasible set.

## 5. Scope and prior art

The new theorem concerns one actual finite connected orientable minimum-six carrier and its literal ordinary target image; yields local nonconvexity, quantitative excluded midpoint distance and exact strict-flat midpoint packet/analytic scaling. Uses already proven equality of prior #1438 tangent cone, not merely its outer bound; new strict Pythagorean witnesses and direct actual rational cosh curves, norm separation and analytic midpoint inverse are independent additions. Earlier #1465 same-average transverse strict-flat separation did not prove a midpoint between TWO ordinary targets; present result does. Small cone-angle convex polytope Luo–Yang Proposition6.14 not contradicted (reference k*_3,k*_8>9π). Literature search for explicit nonconvex curvature image of fixed hyperideal triangulations located classical rigidity/small-cone convexity and local tetrahedral angle polytope, not claiming absence of every prior result. No world-first claim, no general CFMP/min-six ordinary existence at full turn, no ordinary target image connectedness claim. Author replay PASS 108 actual face-owner identities, 18 base determinants, 54 selected boundary role signs, 6 boundary gradient entries, 12 all-small-epsilon factor checks, 432 exact rational path determinant checks, 1,938 compatible quadratic cone controls. Both ordinary endpoint paths and generalized midpoint direction model verified; the latter is specifically NOT the exact endpoint-target midpoint until the analytic IFT correction. Theory is rigorous analytic proof plus exact replay of finite algebra/topology; no heavy native attempt in this cycle.


## 追加锚（本行以下为增补区）
