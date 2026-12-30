# Nonzero and quantitatively coupled coordinate projections of the even tangent

Let A,B,C,D be an actual all-independent quaternionic MU quartet in H³. Work in D coordinates, with the D ray q=e₀. Write the three fixed bases U=A,B,C in the standard D-normalized Fourier form, columns p^u_i ω^{ij}/√3, with unit quaternions p^u_i. For r=1,2 define the real two-plane L_{u,r}=p^u_r C conj(p^u_0) in H; its unit vectors x satisfy x ν(p^u_0) conj(x)=ν(p^u_r). Its orthogonal complementary plane p^u_r C J conj(p^u_0) instead satisfies x ν(p^u_0) conj(x)=−ν(p^u_r).

A horizontal tangent to HP² at q is δq=(0,ξ_1,ξ_2). The differential of each U ray expectation at q is (2/3) times the real pairing with the corresponding sum of the two rotating directions; explicitly
Re(conj(p^u_r ω^{rj} conj(p^u_0)) ξ_r)
summed over r=1,2. These three equilateral directions in each plane have squared-pairing sum (3/2)||Proj_{L_{u,r}} ξ_r||². On the even level each sum is zero for j=0,1,2. Therefore, for every U,
                  ||Proj_{L_{u,1}} ξ_1|| = ||Proj_{L_{u,2}} ξ_2||.
The cancellation is entrywise before taking squared norms, since the two real pairing arrays are negatives.

For a unit quaternion x and any unit imaginary a,b with L={y:y a=b y}, the deviation ||x a conj(x)+b|| equals 2||Proj_L x|| exactly. Indeed the orthogonal decomposition x=l+m into the + and − intertwining planes gives x a+b x=2 b l; right multiplication by conj(x) is an isometry. Apply this with a=ν(p^u_0), b=ν(p^u_r). For distinct fixed bases U,V, let Δ_{UV,r}=|ν(p^u_0)·ν(p^v_0)−ν(p^u_r)·ν(p^v_r)|. By conjugation invariance and the elementary unit-vector dot difference bound,
 Δ_{UV,r} ≤ 2(||Proj_{L_{u,r}}x||+||Proj_{L_{v,r}}x||).
All these Δ are strictly positive because the actual face D,U,V is independent (its three D-anchor profile values are distinct).

Scaling to ξ_r, and using the cancellation identity to replace the two projection norms by those at the other coordinate, gives
       Δ_{UV,r}||ξ_r|| ≤ 4||ξ_{3−r}||.
This holds including zero coordinates (without division). Taking the maximum over U,V supplies a strict positive slope lower bound and its reciprocal counterpart. In particular each projection of the even tangent into H at coordinate one or two is injective: a vector supported in one coordinate must vanish. By the established even-gradient rank-six theorem this tangent has real dimension two, hence it is the graph of a real linear isomorphism between two real two-dimensional subspaces of H. On the globally compact independent quartet locus the positive slope bounds are uniform, by continuity in actual projective ray representatives and finite label sets. No explicit uniform constant is asserted beyond the displayed intrinsic local inequalities.

This removes a potential zero-coordinate exceptional chart from the remaining horizontal odd-alignment problem. It does not assert that the final alignment derivative has rank two.
