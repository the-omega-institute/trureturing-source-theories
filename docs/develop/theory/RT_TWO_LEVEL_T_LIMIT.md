# RT exact two-level positive-zero CP-gap subclass cannot approach t=1

Dec 30 2026. Actual rank-two reciprocal no-both-active recovery rows on positive-price support with a fixed positive-price zero and pair-only zero atoms. Exactly two squared normalized radii a and 1/a, a>1. Use the previous uniform absolute heterogeneity theorem (a>=1+epsilon_* for absolute epsilon_*>0), previous physical large-ratio cutoff (a<5/3), and actual 3–6 distinct axis exclusions. The result here is a new uniform upper separation t<=1-kappa, kappa>0 nonconstructive, independent of branch sizes, radii within this two-level class, and multiplicities. It does not exclude all intermediate t, arbitrary more-than-two levels, or unrestricted RT.

## 1. A uniformly close reciprocal pair and its actual atom support

Suppose a sequence of such actual rows has t_n→1, delta_n=1-t_n→0. Set epsilon=min(epsilon_*,2/3). Then a_n∈[1+epsilon,5/3]. There are m_n≥7 distinct axes, hence m_n high rays. Some two consecutive among the high-only rays have actual angular difference gamma_n≤2pi/m_n≤2pi/7<44/49 (using pi<22/7). Their reciprocal low directions have the same angular difference. Let z_n=cos gamma_n≥1-gamma_n²/2>5/9>1/2. Both pairs have strictly positive dot and force an actual atom. Normalize all features by sqrt(delta_n), use l_ij=1+v_i·v_j≥0 and exact ordered triangle l_ik=l_ij+l_jk+(delta_n/t_n)l_ij l_jk.

A selected positive distinct-axis pair cannot sit in an atom containing a paired axis by the actual #1599 rank-two support law, and #1632 excludes duplicate blocks because their only positive pair is on one identical ray. Zero feature labels can be removed from a true atom without changing positive balance or the order of the nonzero support. Thus the actual residual classification leaves three or four distinct nonzero rays, with the exact ordered constraints and consecutive gains l<1. The selected positive pair is nonconsecutive. No global bound on copy counts or total label counts is needed: the chosen residual supports have uniformly bounded size.

A three-ray atom positively balances three nonzero planar directions. The third direction lies in the opposite closed minor cone between the two endpoint antipodes (strictly inside when both endpoint coefficients positive). Its cosine with each selected direction is at most -z_n. For high selected endpoints the norm product with the third is at least 1, so both middle gains are at most 1-z_n. Hence the sum of these gains is <1, uniformly, whereas the endpoint l>1. For low selected endpoints the norm product with the third is at least 1/a_n, so each gain ≤1-z_n/a_n. Their sum is at most 2-2z_n/a_n, while endpoint l=1+z_n/a_n. The difference is 3z_n/a_n-1, bounded uniformly positive because z_n≥1-(44/49)^2/2>5/9 and a_n≤5/3. The additional ordered triangle term is ≤delta_n/t_n→0 (both middle gains nonnegative and ≤1). Thus no such three-ray atom exists for sufficiently large n.

If a selected pair occupies nonouter positions in a four-ray ordered atom, nonconsecutivity implies positions 1,3 or 2,4. In either case some third label x is strictly beyond both and the exact normalized triangle implies |l_ax-l_bx|≥l_ab. But Cauchy gives for high endpoints |l_ax-l_bx|≤2a_n sin(gamma_n/2)≤a_n gamma_n<1+a_n z_n=l_ab; indeed a_n(gamma_n-z_n)≤(5/3)(44/49-1+(44/49)^2/2)<1. For low endpoints Cauchy gives ≤2 sin(gamma_n/2)≤gamma_n<1<l_ab. So the two selected endpoint pairs each belong to an actual four-ray atom as the two outer ordered labels.

## 2. Limit equations and eliminated polynomials

Take a common subsequence with a_n→a∈[1+epsilon,5/3], gamma_n→gamma∈[0,44/49], z=cos gamma>5/9. The middle level choices in the two atoms are constant along a further subsequence; there are three unordered choices for each atom. Rotate and reflect the two atoms independently with actual ordered endpoints A_vec=(p,-u), B_vec=(p,u), p=sqrt(A(1+z)/2)>0,u=sqrt(A-p²)≥0, A the endpoint squared radius (a or 1/a). Components of the middle vectors are bounded, so extract convergent subsequences. The exact ordered triangle equations converge to their additive versions, regardless of whether any coordinate, gain or angle degenerates. The middle components X=(s,v), Y=(s,-w) with possibly signed v,w obey
  L=(A+1)/(2p)>0, s=p-L,
  v²=B-s², w²=C-s²,
  (v+u)(w+u)=L².
Here B,C are the middle squared radii (a or 1/a). Explanation: both additive endpoint-middle identities give the same horizontal projection from 1+A z=2+2p s. The middle gain identity l_XY=l_AY-l_AX gives 1+s²-vw=u(v+w), hence (v+u)(w+u)=1+s²+u²=L²; last equality uses p²+u²=A and 2pL=A+1. This derivation makes no sign assumption on v,w and remains valid at gamma=0.

Put U=u², V=v², W=w², K=L² and T=v+u. Then T²−2uT+u²−V=0 and K²−2uKT+(u²−W)T²=0. The resultant in T must vanish, even when a leading coefficient specializes to zero, because an actual finite common root T exists. Its exact value is
 R=K^4−4K³U−2K²VW−2K²VU−2K²WU+6K²U²−4KVWU+4KVU²+4KWU²−4KU³+V²W²−2V²WU+V²U²−2VW²U+4VWU²−2VU³+W²U²−2WU³+U⁴.
Substitute p²=A(1+z)/2, U=A-p², K=(A+1)²/(4p²), s²=p²−A−1+K, V=B−s²,W=C−s². The exact rational identities in the accompanying symbolic replay yield (nonzero rational factors stripped; z>5/9 means the common extra factor z is nonzero):

High endpoint A=a:
 H0=2a²z²−a²−2az+1 (both middles high),
 H1=a⁴+4a³z²−4a³z−4a³+4a²z²+2a²−4az+1 (one high one low),
 H2=(a²+1)z−2a (both low).
Low endpoint A=1/a:
 L0=(a²+1)z−2a (both high),
 L1=a⁴−4a³z+4a²z²+2a²+4az²−4az−4a+1 (one of each),
 L2=a²−2az+2z²−1 (both low).

## 3. Exact compatibility exclusion

For some i,j in {0,1,2}, both H_i and L_j vanish at the same real z. The exact resultants in z, by row i then column j, are:
  (0,0) = -(a−1)³(a+1)³
  (0,1) = 4a²(a−1)³(a+1)² [a⁵+a⁴−a³−5a²−4a−4]
  (0,2) = 4(a−1)^4(a+1)^4
  (1,0) = (a−1)²(a+1)² [a⁴−4a³−2a²+1]
  (1,1) = 16a²(a−1)^6(a+1)^6
  (1,2) = 4(a−1)³(a+1)² [4a⁵+4a⁴+5a³+a²−a−1]
  (2,0) = 0
  (2,1) = (a−1)²(a+1)² [a⁴−2a²−4a+1]
  (2,2) = (a−1)³(a+1)³.
Every displayed nonzero factor stays nonzero for 1<a≤5/3. To check the first quintic, put x=a−1∈(0,2/3]; it becomes x⁵+6x⁴+13x³+8x²−8x−12<0 because the sum of its positive terms at x=2/3 is <12. The first quartic is negative since a<4 and 1−2a²<0. The second quintic is positive since 4a⁵>4 and a²−a−1>=−1 and other terms positive. The last quartic is negative since a⁴−2a²≤(7/9)a²≤(35/27)a, giving an upper bound (35/27−4)a+1<0. All other factors are obvious nonzero at a>1. Thus only pair (H2,L0) remains.

For that pair common root z=2a/(a²+1) gives a z>1 because a>1. In the HIGH endpoint atom, its limiting middle horizontal coordinate
 s=(a z−1)/(2p)>0,
 and both endpoint horizontal coordinates p>0. Therefore every one of its four actual normalized support vectors has strictly positive horizontal projection for all sufficiently large n (in the moving endpoint-aligned coordinate chart). No positive combination of those four actual vectors can vanish, contrary to actual atom balance. This contradiction does not pass the atom weights to the limit and does not require any limiting weights to remain positive.

The assumed sequence cannot exist. Hence there is some absolute kappa>0 such that t≤1−kappa for the entire stated exact two-level class. The proof uses the established absolute heterogeneity gap; without that, a_n→1 could make the resultants vanish and is not excluded by this argument. Together with previous t≥1/sqrt2 and finite nonzero-label bound, the remaining two-level class is bounded in both scalar parameters and count. It is not a proof of total impossibility, no claim about the number or values of integer branch parameters, and no general RT solution.

## Replay

The companion symbolic Python replay reconstructs the first elimination by an exact resultant in T, verifies all six polynomial identities including removed nonzero rational factors, independently computes and factors the nine compatibility resultants, and checks every rational constant used in the angular and sign bounds. No approximate roots, floats, or LP tolerance.
