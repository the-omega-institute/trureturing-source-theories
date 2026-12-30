# Global minimal-anchor Gram gate and exact shape chamber exclusions

Continue the actual all-independent quaternionic MU quartet in H³, with all four intrinsic anchor shape constants distinct (#1873), common positive discriminant orientation and coherent skew signs, and the new minimal-anchor unique scale/forced mean-sign theorem. We derive an exact three-shape inequality from the physical middle-row Gram, the explicit endpoint Gram entries, exclude an entire continuous near-minimal chamber independently of skew signs, and exclude a wide all-same-skew comparable-deviation chamber. This is an obstruction to an actual quaternionic quartet itself, not merely arbitrary scalar tensor data; no general quaternionic quartet or unrestricted complex MUB6 exclusion is asserted.

## 1. Exact mean products and variance on the minimal-anchor edges

Let A be the unique minimal-shape anchor c=2^(1/3) (the other three anchors B_i have shape a_i>c distinct). Write their coherent nonzero skew signs ε_i∈{±1}, and put r_i=(a_i−c)/(sqrt(3)c)>0. For each face A B_i B_j, at anchor A the centered skew is zero and the shape c is minimal. Let its actual variance be v=v_ij, mean offset k=k_ij, and shape scale h=v/c. The exact product identity of #1874 (μ=0 specialization) gives
 (k_{B_i}²−k²)(k_{B_j}²−k²)=4 k² v²/3.
Since variance differences are 3/2 times mean-square differences and v_{B_i}=h a_i, division by v²>0 gives exactly
 k_ij²=(a_i−c)(a_j−c)/(3c²)=r_i r_j.
The previous minimal-anchor sign theorem gives sign k_ij=−ε_i ε_j, so
                    k_ij=−ε_i ε_j sqrt(r_i r_j).
Each product r_i r_j<1 by actual full support. The product of the three signs k_ij is negative.

The actual variance sum transition at A with μ=0 and v_{B_i}+v_{B_j}=v(a_i+a_j)/c yields
 v²+[3+2sqrt(3)(r_i+r_j)+3r_i r_j]v−(3/4)(1−r_i r_j)²=0.
Its coefficient A_ij=3+2sqrt(3)(r_i+r_j)+3r_i r_j is positive and its constant strictly negative; thus it determines the unique positive variance. Write d_ij=sqrt(2v_ij)>0, p_ij=sqrt(r_i r_j)>0. Equivalently
 d_ij⁴+2A_ij d_ij²−3(1−p_ij²)²=0.
These identities are for each actual face; no arbitrary independent assignments of means or widths are allowed.

## 2. Actual middle and endpoint Bloch Gram matrices

At anchor A choose its normalized row Hopf vectors for the three other quaternionic line bases as in #1639. Each row Gram has diagonal one and three off-diagonal entries equal to the literal relative component-square offsets (twice the masses minus one). Since the centered profiles at A are all equally spaced and strictly co-oriented, after sorting the same three rows for all faces their off-diagonal entries are
              G_low: k_ij−d_ij; G_mid: k_ij; G_high: k_ij+d_ij.
Indeed a centered equally spaced three-profile is (−s,0,s), its variance is 2s², and the corresponding Bloch-dot displacement is 2s=sqrt(2v). These are actual Gram matrices of three unit real 3-vectors, so all three PSD. As existing #1639 argument, G_mid is strictly PD: it is strict average of PSD endpoints, whose difference has zero diagonal and strictly positive off-diagonals 2d_ij, hence nonzero determinant. A common kernel is impossible.

Switch each of the three vector coordinate signs by ε_i (just a Gram congruence, not a new assignment of physical rays). The middle Gram off-diagonals become −sqrt(r_i r_j). Thus for u_i=sqrt(r_i),
               switched G_mid = diag(1+r_i)−u u^T.
Congruence by diag((1+r_i)^(-1/2)) shows strict PD precisely when sum r_i/(1+r_i)<1. Equivalently the determinant formula gives the necessary global shape inequality
                 r_1 r_2+r_1 r_3+r_2 r_3+2 r_1 r_2 r_3 < 1.
This is strictly stronger than the separate per-face product bounds. The two endpoint Gram matrices are also now fully specified by the three shape deviations and their coherent skew signs (up to the common sign of ε, which does not change the pair products). Their PSD remains necessary; nothing here asserts these matrices suffice for the actual quaternionic fourth basis.

## 3. Entire near-minimal shape chamber impossible for all skew signs

Suppose every r_i≤r0=5/28. Since the mean k signs have negative product, either all negative or exactly one negative. In the latter case label its endpoints i,j and the remaining index l. Normalize u_s=sqrt(r_s/r0)∈(0,1]. Then
 Σ_{i<j} k_ij /r0 = −u_i u_j+u_l(u_i+u_j)
   ≤ u_i+u_j−u_i u_j = 1−(1−u_i)(1−u_j)≤1.
In the all-negative case the sum is already negative. Thus always Σ k_ij ≤ r0, a consequence of the actual rank-one product magnitudes rather than an independent sign bound.

For every edge use sqrt(3)<26/15 (exact square). A_ij≤A0=3+4(26/15)r0+3r0², and (1−p_ij²)²≥(1−r0²)². Set d0=(3/2+r0)/3=47/84, v0=d0²/2. Exact rational evaluation:
 v0²+A0 v0−(3/4)(1−r0²)²=−2495/49787136<0.
The actual positive-root quadratic for v is strictly increasing on v≥0, and its value at v0 is at most this negative expression. Hence each actual v_ij>v0 and d_ij>d0. The actual low-row Gram therefore has off-diagonal sum
       Σ (k_ij−d_ij) < r0−3d0 = −3/2.
Its quadratic form on (1,1,1) is 3+2Σ(k−d)<0, contradiction to PSD. Thus at least one r_i>5/28, equivalently
            max a_i > c(1+5 sqrt(3)/28).
This excludes all actual quartet configurations with one minimal anchor and all other three shape constants within the specified relative interval, with no prescribed skew-sign pattern, no equality assumption and exact strict boundary.

## 4. Wide comparable-deviation chamber impossible if all three skew signs agree

Now suppose the three ε_i are equal and their positive deviations satisfy rmax/rmin≤100. Then all k_ij=−p_ij. For any pair, q=sqrt(r_i/r_j) belongs to [1/10,10]; the inequality q+q^(-1)≤101/10 follows from (q−1/10)(q−10)≤0 after dividing by q>0. Thus
 A_ij =3+2sqrt(3)p_ij(q+q^(-1))+3p_ij² ≤3+36p_ij+3p_ij²,
using sqrt(3)<7/4 and (7/2)(101/10)<36. We prove p+d>1/2 for each actual edge. If p≥1/2, strict because d>0. Otherwise 0<p<1/2, test t=1/2−p>0 in the actual d-quartic, bounding it above by
 f(p)=(1/2−p)^4+2(3+36p+3p²)(1/2−p)²−3(1−p²)².
Put p=z/[2(1+z)] with z>0. Exact expansion gives
 −16(1+z)^4 f(p)=27z⁴+144z³+90z²+23>0.
Thus the actual quartic at t is negative and strictly increasing on d>0, so actual d>t and p+d>1/2. Every actual low-row off-diagonal k−d=−p−d<−1/2, hence the low-row Gram again fails PSD on (1,1,1). Therefore any minimal-anchor quartet with all three other skew signs equal would require
                         rmax/rmin>100.
This is a complete exclusion of that comparable-deviation, equal-skew-sign chamber (not a claim excluding all sign assignments). Together with Sections2–3 it gives three exact global gates on the minimal-anchor region.

Companion replay verifies the exact mean-product/variance equations, determinant structure, rational threshold and quartic positivity identity. It is not a numeric or exhaustive search of the full remaining shape domain.
