# Exact high-scale Farey conductor fringe, periodic knot obstructions

Repository-first: actual protected DAG_FAREY_ALL_DETERMINANTS.md (blob 5a48496dbececf53f9d1f0daf1c8c3c75aba1575) proves universal positive own-lattice box scale iff the Farey adjacent grid test, and exact determinant sharpness via literal categorical cactus. Adjacent denominators are coprime; a missed interval is exactly failure of nonnegative coin representation. Equivalently for this universal test use all positive coprime q,e≤b (a determinant-one interval with those denominators contains an adjacent Farey interval of order b, and the determinant-one cone converts a grid point to a nonnegative coin pair). Current protected source and active PR survey did not identify this high-scale knot classification. No worldwide priority assertion.

## Exact theorem
Fix integer K≥3 and b>(K+1)^2. For integers m≥b²−Kb, write a gap for a positive scale that fails the universal strict-box test. All gaps in this entire linear-width fringe are exactly

 m=b²−t b+A,  3≤t≤K,
 A=i(t−i)+r w,
 i≥0, r≥1, 2i+r≤t−2, 1≤w≤t−1−2i−r, gcd(b−i,r)=1.

In particular t and A are unique for a gap, no gap with A=0, and accepted status of every fixed offset in the fringe is periodic in b modulo lcm(1,...,K−2) once b>(K+1)^2. This classification covers ALL actual universal positive-box scales in the window (not only consecutive pair tests) and applies equally when max full minor required exactly b.

For each t let J=floor((t−3)/2), H_t=floor(t²/4)−1−[t even]. In the band m=b²−t b+A, all A=1,...,H_t fail except possibly the interior knots A=j(t−j), 1≤j≤J. Such a knot fails iff some i with 0≤i<j, writing l=j−i, a=t−j−i, has a divisor r of l a with l<r<a and gcd(b−i,r)=1. Every offset outside 1..H_t is not a gap of this band. In particular at the first knot j=1 (when t≥5), the scale b²−tb+t−1 fails exactly if t−1 is composite and has some prime divisor not dividing b. For prime t−1 it is universally accepted. Thus the near-conductor gap pattern has an explicit factorization/period structure within the universal lattice realization problem.

## Proof
For positive coprime q,e, any nonnegative integer m has a unique integral representation m=q u+e v with 0≤v<q. If u≥0 it represents m; otherwise u≤−1, and F(q,e)−m=q(−u−1)+e(q−v−1)≥0 is a nonnegative representation, where F=qe−q−e. Conversely F cannot be represented nonnegatively because the uniquely reduced coefficient v=q−1 has u=−1. Thus gaps are EXACTLY F−u q−v e≥0 for u,v≥0.

A pair causing failure in our window has q,e>1 since unit coin represents all positive integers. Write q=b−i,e=b−j, 0≤i,j≤b−2, ordered i<j without loss (q=e>1 not coprime). Put s=i+j. Because m≤F=(q−1)(e−1)−1≤(2b−s−2)^2/4−1, if s≥K−1 then F≤b²−(K+1)b+(K+1)^2/4−1<b²−Kb. Hence s≤K−2.

Expand F−u q−v e=b²−t b+ij+s+u i+v j with t=s+u+v+2. If t≥K+1 then u+v≥K−s−1, and since both q,e≥b−s,
 m≤F−(K−s−1)(b−s)
 =b²−(K+1)b+ij+s+(K−s−1)s
 ≤b²−(K+1)b+K s
 <b²−Kb.
So t≤K. Rewrite j=i+r and u+v=t−2−2i−r. Then A=i(t−i)+r(v+1). Put w=v+1. Pair coprimality is precisely gcd(b−i,r)=1. Conversely every displayed parameter gives nonnegative u=t−1−2i−r−w and v=w−1, a coprime pair with q,e≥2, and the indicated m≥b²−Kb>0 is a genuine gap. This proves equality. In fixed K, A≥1 and A<(K+1)^2<b, so bands are disjoint and t,A unique. Dependence on b only via gcd(b−i,r) with r≤K−2, proving periodicity.

For band t, r+w≤t−1−2i. The product rw≤floor((t−1−2i)^2/4) gives A≤floor((t−1)^2/4)+i≤floor((t−1)^2/4)+J=H_t. For r=1 coprimality is automatic. For each 0≤i≤J these offsets fill the full integer interval [i(t−i)+1,(i+1)(t−i−1)−1]. Successive intervals are separated by exactly the knot j(t−j); their union fills 1..H_t except the J knots. At a knot, any parameter must have i<j since i(t−i) increases strictly for relevant i and rw>0. Now rw=j(t−j)−i(t−i)=(j−i)(t−j−i)=l a. Its sum condition r+w≤t−1−2i=l+a−1 is equivalent (by multiplying positive r) to r²−(l+a)r+la<0, i.e. l<r<a. Hence precisely the stated divisor criterion. First knot has i=0 only: a=t−1,l=1, so a proper nontrivial divisor r coprime to b exists exactly when t−1 composite has at least one prime factor not dividing b.

## Exact independent algorithm
Replay compares direct coin residue feasibility for EVERY coprime pair q,e≤b that can obstruct (classical exact F threshold, proof above), to the parameter formula and the knot criterion. It does not use the fringe polynomial to calculate ground truth. 80 panels K3..12, b=(K+1)^2+1..+8, 62,300 distinct panel scales, 232,877 direct pair/scale checks, 560 knot controls, 3,662 gaps across panels: exact PASS. All integers within safe range; no approximation. This is a structural description for arbitrary K and all sufficiently large b, not finite numerical extrapolation. Independent mathematical review passed, including an independently implemented actual Farey-neighbor recurrence on 56 further panels, 3,890,346 adjacent intervals and 26,563,032 exact interval checks. It adds explicit near-conductor arithmetic beyond the global asymptotic.
