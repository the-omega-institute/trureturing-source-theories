# Further genuinely closed slope regions, irrespective of subgroup parity

Use signed-digit reduction, core z=b−δ, target z=b, and transitions pz'=z+aS+bT, S,T≥0, S+T≤p−1 established in the main even-order proof. The interior bad set is always invariant under T=0 permutation (multiplication by p or p^{-1} modulo a), without needing −1. Boundary and exterior arguments from the main proof apply unchanged once no bad interior remains.

## b=1, any p, coprime a and p

Core x=δ∈[−(a−1),1]. Every x≤0 has signed-digit representation using only R digits because the negative coefficient is −1. Thus all interior are good, and the endpoint x=1 follows from general boundary argument. Reflect to a−b=1.

## b=p, any p, a>p coprime a and p

Suppose a nonempty bad interior set B exists. For y∈B, let S=floor(py/a) and z=py−aS∈[1,a−1]. Then z∈B by T=0 permutation. Every T=0,...,p−1−S is admissible from z, since b=p and (z+aS+pT)/p=y+T. Hence
[y,y+p−1−floor(py/a)]∩Z ⊂ B.
Let U=ceil(a(p−1)/p). If an entire H orbit lay above or at U, multiplication by p would act by py−a(p−1)<y at every interior point, impossible for a finite cycle. Thus there exists y∈B with y<U. For any such y the displayed interval rule yields y+1∈B, so U∈B. Now 1≤p U−a(p−1)≤p−1, since p∤a; this is another member of B by orbit invariance. Since U≥p for a≥p+1, the same interval closure from this small point forces p∈B. But p=b is the good target, contradiction. Thus interior entirely good, and only bad endpoint is z=a (x=−A) because p divides b. Reflect to a−b=p.

## b=2, p odd, a odd prime with a>p

Suppose interior bad z even. Repeatedly use S=0 and unique T∈[0,p−1] with z+2T divisible by p. The successors stay positive, even, and interior. For z>2, z'≤2+(z−2)/p, strictly reducing integer distance to [0,2]. Therefore eventually z=2, impossible. Thus every interior bad z is odd.

From a bad odd z, consider S=1 and unique T∈[0,p−1] with z+a+2T≡0 mod p. If T≤p−2, the transition is admissible, giving an even bad successor because z and a are odd and p odd, impossible. So T=p−1, which forces z≡2−a mod p for every bad z. On each T=0 orbit this congruence makes S_0 (the unique solution z+aS_0≡0 mod p) constant. The map z↦(z+a S_0)/p is an affine contraction; for a cycle of length L, solving z=(z+aS_0(1+p+...+p^{L−1}))/p^L gives z=aS_0/(p−1). Since prime a>p, gcd(a,p−1)=1, so integer z requires S_0=0 or p−1; neither gives an interior point. Contradiction. Thus all interior good. For odd p and b=2, endpoint possibilities are exactly the two original branches (p∤2, so only p|a−2 may arise). For p=2, b=2 is already covered. For p>a, He–Yuan Theorem 1.6 already gives universal nonvanishing. Reflect to a−b=2.

These results combine with the even-order theorem into a substantially larger region: all prime a≠p, with either −1∈<p> or min(b,a−b)∈{1,2,p}, admit exactly the original two branches. The general remaining odd-order regime with other slopes is not claimed solved. Extensive computations suggest min(b,a−b)≤p suffices, but no general proof here; this empirical pattern is not a theorem.
