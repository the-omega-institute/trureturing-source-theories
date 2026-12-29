# RT uniform sparsity of separated-from-unit projective radii

Actual ordinary CP-rank-gap positive-price rank-two reciprocal no-lock recovery row with positive-price zero and pair-only zero law (all positive-price zeros pair-only in this CP-gap scope by #1571/#1599). Arbitrary levels and m>=7 projective axes. For any epsilon in (0,1], number of axes having high normalized squared radius >=1+epsilon is bounded independently of total number of axes, multiplicities, branch sizes, or prices.

## 1. Universal minimum-price-source cap

Select one actual label per signed ray on every axis and fixed zero. The two normalized radii per axis are r,1/r with r>=1. Minimum W selected label is source of each strict pair and floor contributes zero. If fixed zero is minimum, own plus 2m strict entries gives delta<=1/(4m+1). If nonzero source radius p, another axis has directional cosine z to its high ray, two dots p r z and -p z/r. Their sum p(r−1/r)z>=−1: for z<0 use actual floor p r z>=−1, then sum>=−(1−1/r²)>=−1; for z>=0 obvious. Thus pair's total active B>=delta[2(1+t)−2]/t=2delta. Own B>=delta, zero strict B>=2delta. Actual source cost coefficients >=1, hence
 delta<=1/[2(m−1)+1+2]=1/(2m+1),
 t>=14/15.
The previously established universal normalized radius cap R<4/t^(5/4) then implies all squared normalized radii A=R²<20, since 16²*15^5<20²*14^5. This uses the actual reciprocal cap theorem unchanged.

## 2. Uniform separation of actual high vectors

If m<160/epsilon, the desired axis count is already bounded. Otherwise delta A <=20/(2m+1)<epsilon/16. From each axis of high normalized squared radius >=1+epsilon choose one high signed feature vector. Suppose two such vectors v_a,v_b from distinct axes have Euclidean distance <=d=epsilon/(16 sqrt20). Their dot satisfies
 v_a·v_b=(||v_a||²+||v_b||²−||v_a−v_b||²)/2>=1+epsilon−d²/2.
Therefore
 t(v_a·v_b)>=v_a·v_b−delta A>1+9epsilon/10.
For every actual middle feature vector x (including zero), the normalized gain difference |ell_ax−ell_bx|<=||x|| d<sqrt20 d=epsilon/16=:E. The selected pair has strictly positive dot and forces actual true co-contact. A duplicate atom has no positive distinct-ray pair and is impossible; any zero contact in this CP-gap scope is pair-only and cannot contain the selected non-antipodal pair. Actual planar arity and ordered support thus give three or four distinct nonzero rays, with consecutive ell<1. The pair cannot be consecutive, and if they are nonouter in the ordered support a third label beyond both would give |ell_ax−ell_bx|>=ell_ab>1 via exact normalized ordered triangle, contradict E<=1/16. Thus pair outer. For its first middle x, ell_ax<1 and ell_xb<=ell_ax+E<1+E. Exact triangle ell_ab=ell_ax+ell_xb+(delta/t)ell_ax ell_xb implies t(v_a·v_b)<1+E<=1+epsilon/16, contradiction. Thus selected high vectors are pairwise separated by distance >d.

## 3. Finite uniform packing

All selected vectors lie in square [−sqrt20,sqrt20]^2. Divide each coordinate into intervals of length at most d/2; number of intervals <=ceil(4 sqrt20/d)+1=ceil(1280/epsilon)+1. Each square cell diameter <=d/sqrt2<d and hence contains at most one chosen vector. Thus
 # axes with high normalized squared radius >=1+epsilon <= max(ceil(160/epsilon),(ceil(1280/epsilon)+1)^2).
This is an explicit uniform O(epsilon^−2) bound. If a sequence of actual rows has unbounded projective axis count, for every fixed epsilon>0 only a bounded number of axes can remain that far from normalized radius one; it does not claim the maximum radius tends to one. The absolute heterogeneity gap ensures some exceptional radii persist. No unrestricted RT or complete multi-level closure is claimed.
