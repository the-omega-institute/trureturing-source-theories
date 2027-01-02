# Separate positive lower densities of non-Wall–Sun–Sun primes in both quadratic character classes

## Result

Let W be the Fibonacci Wall–Sun–Sun primes p>5, and C_+= {p>5:(5/p)=1}, C_−={p>5:(5/p)=−1}, the split and inert rational primes in Q(√5). Let π_C(X) count primes of type C up to X. Unconditionally, for EACH C separately,

 liminf_{X→∞} #(C∩W^c∩[2,X])/π_C(X)
 ≥ 206305739/10395000000 > 99/5000 = 1.98%.

In fact for every large X the same lower count is supported in the fixed multiplicative interval [4X/45−O(1),X], in the sense
 #(C∩W^c∩[4X/45−4,X]) ≥ (206305739/20790000000−o(1)) X/log X.

Thus both split and inert non-WSS primes are individually infinite with positive relative lower natural density. This is not implied by the previously averaged >15.44% among all primes: a positive global lower density could have come entirely from one character class. The new structural step retains the two different determinant inequalities rather than averaging them, and uses their complementary large-profile assignment to separate the arithmetic classes. It does not improve the global 15.44% lower bound, does not prove existence/nonexistence of WSS primes, and is not a new public-open first-solve count.

## 1. Exact protected donor and individual determinant bounds

Repository-first: actual source-theories protected dev WSS_LITERAL_POLE_SCHUR_DENSITY.md (latest default index commit 1b65442ef42d6d91d48f62defca2ceda51d3fa5f, source #2155, read explicit dev), especially §6, supplies the two literal nonsingular integer-cleared Fibonacci harmonic matrices A_orig and A_comp, each with upper logarithmic determinant budget G=89/27 under θ=2/3 and legal L a multiple of3. Their shape-1 assignment is exactly split p≡±1 mod5 for original and inert p≡±2 for companion; shape2 is the other class. These are actual matrix inequalities, not artificial rank surrogates or numerical fitting. Donor proof §6 gives for all p above sqrt(10L) in the support of the profiles, with uniform O(1) rounding,
 v_p(det A_K) ≥ L[b_i(x)+1_{p∈W} q_i(x)]−O(1),
 x=p/L, i=i(K,p)∈{1,2}, and q=h−b≥0. Each matrix is nonsingular; log|det A_K|=(Σ_p v_p(det A_K)log p) and limsup L^−2 log|det A_K|≤G. We use each separately, not a statement of the averaged determinant alone.

For shape (α,β,τ)=(1/5,1/3,2/3) or (1/3,3/5,2/5), copy the exact donor profiles (asterisk labels dropped):
 O=min(2/3,τx/2), E=min(1/3,αx/2), t=(β−α)x/2,
 z=max(0,min(1/3,βx/2)−αx/2),
 u_o=max(0,min(4/3,τx,x−2/3,2x−4/3))/2,
 u_e=max(0,min(2/3,αx,x−4/3))/2,
 j=O+E, u=u_o+u_e, m=t−z,
 h=max(0,2j+z−1−min(u,m)),
 b=max(0,2j+z−1−min(u,m+2 min(u_o,u_e))).
These are nonnegative, x≤2/3 gives zero, x≥15 gives zero (donor). Exact piecewise-affine reduction gives
 q1(x)=0 on [0,4/3],
 x−4/3 on [4/3,5/3],
 x/5 on [5/3,10/3],
 2/3 on [10/3,5],
 1−x/15 on [5,15],
 and zero thereafter.
Consequently ∫q1=16/3 and max q1=2/3. Also exact integrals ∫b1=59/84, ∫b2=1/792, average B=(∫b1+∫b2)/2=3901/11088, and ∫q2=229/132 (not needed beyond q2≥0). The replay independently splits every min/max crossing into rational affine segments and checks against the literal profile formula.

## 2. The fixed prime and reflection budgets hold INDIVIDUALLY

This is important, since one cannot assume an averaged lower determinant contribution holds for each matrix. In protected WSS_DYADIC_DETERMINANT_DENSITY.md (#2135) §1–2, the divided-difference proof applies verbatim to both actual kernels (original boundary (d,c)=(5,1), companion (5,7)), proving v_2(det A_K)≥4(1−θ)²L²−O(L log L) for EACH K. Thus either individual determinant receives lower leading contribution 4/9 log2 >77/250. The replay verifies strict rational lower using first three terms of arctanh(1/3) series.

In protected WSS_DOUBLE_REFLECTION_DENSITY.md (#2141), §2–4 the actual second-order null-vector row/column divisibility proves for EACH K, p/L∈[2/123,2/3],
 v_p(det A_K)≥2 max(r_odd,r_even)
 = p·max(w_o(r),w_e(r))−O(1), r=2L/(3p)∈[1,41],
 with w_o=min(2/5,dist(r,odd),dist(2r,even)), w_e=min(cap,dist(r,even),dist(2r,odd)).
 Here cap=1/5 in one character class for a given K and 1/3 in the other, swapped by K, as proved on literal pole arrays. The exact shape-to-cap mapping: even cap1/3 permitted for original inert and companion split; cap1/5 otherwise. All this holds regardless WSS status. The prime number theorem in arithmetic progressions mod5 gives density 1/2 for each class, so FOR EITHER INDIVIDUAL determinant, the normalized summed reflection contribution tends to a lower bound
 C_double=(2/9)∫_1^41 [max(w_o,w_{e,1/5})+max(w_o,w_{e,1/3})] r^−3 dr >69041/10^6.
This equals the previous averaged bound, not by inferring individual from average, but because exchanged assignments have the same limit under PNT separately in both classes. Exact replay recomputes all distance-to-parity crossings and rational integral. Reflection prime range disjoint from profiles' support x>2/3, and p2 is excluded from both for large L. The same O(1) rounding and finite exceptional primes as donors cost o(L²).

For b_i baseline, likewise PNT separately in the two classes gives for either individual matrix leading baseline B=(∫b1+∫b2)/2. For compact continuous or piecewise continuous profile f, we use the standard weighted PNT-AP identity L^−1 Σ_{p∈C} f(p/L)log p→(1/2)∫ f. This follows by step approximation against Chebyshev θ_C(y)~y/2. No assertion of equidistribution of WSS primes in classes.

## 3. Keep the asymmetric WSS-only term

Fix C split and use original determinant, or C inert and use companion determinant, so its shape1 occurs precisely in C. The determinant lower bounds plus individual upper G of §1–2 give
 limsup_{L→∞ legal} L^−1 Σ_{p∈W∩C} q1(p/L)log p ≤ G−B−77/250−69041/10^6,
by dropping the nonnegative WSS-only shape2 term from the other character class. This is the only step that changes the earlier averaged density strategy. For all primes C, weighted PNT-AP gives the same q1 sum tending to ∫q1/2=8/3. Subtract the preceding limsup inequality to obtain
 liminf_{L→∞ legal} L^−1 Σ_{p∈C∩W^c} q1(p/L)log p
 ≥ Δ=8/3−89/27+3901/11088+77/250+69041/10^6
 =206305739/2079000000>0.
This positive weighted mass is an individual-class consequence unavailable from that total global lower density.

For arbitrary X large choose L=3 floor(X/45), so legal, 15L≤X, L/X→1/15. q1 nonzero only p/L∈(4/3,15), bounded by 2/3, and log p≤log X. Therefore
 (2/3)(log X)/L · #(C∩W^c∩[4L/3,X]) ≥ Δ−o(1).
Since 4L/3≥4X/45−4, the claimed interval statement follows with absolute coefficient (3/2)Δ/15=Δ/10. Divide by π_C(X)~X/(2 log X) to get relative liminf Δ/5=206305739/10395000000>99/5000. This applies to both classes separately and all X, not merely an infinite subsequence or logarithmic density.

## 4. Prior and scope

Primary Nishibuchi arXiv:2612.24870v2 Thm1.1 gives global >4.07% and uses separate prime residue classes mod5 in its determinant argument, but does not state this separate lower density. Ogarko arXiv:2612.36233v2 base-2 non-Wieferich determinant, dyadic/reflection/scale and pole elimination methods credited in all donors; no method-priority claim. #2155 literal Fibonacci pole Schur refinement supplies this result's exact profiles; both kernels and all budgets from protected #2082,#2094,#2135,#2141,#2155 are expressly credited and not re-counted. Bounded public searches for non-WSS split/inert separately, mod5 classes and positive density found Nishibuchi global theorem and related Lucas rank-density and primitive divisor questions, not this individual-class statement; no historical certainty claim. Organization search across trureturing/source-theories/books/research for split/inert non-WSS density returned the averaged donors and distinct rank/spectral topics, no matching statement. New classwise split/inert separation is real structural synthesis of the protected results, not another solution to WSS existence or independently posed new open problem. Written proof and exact arithmetic replay; no new Lean/CI claim.
