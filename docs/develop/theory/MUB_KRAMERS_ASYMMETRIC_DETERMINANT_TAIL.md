# Uniform asymptotic obstruction to extension of asymmetric minimal-shape triples

This is a stronger structural range of the actual minimal-anchor nonextension theorem. Let the actual independently realizable triple have unique minimal shape c=2^(1/3) and deviations r,t>0 of its other two distinct shapes, so they are c(1+√3 r),c(1+√3 t). Fix p=rt<1. The prior exact triple realization criterion establishes actual independent quaternionic MU triples for every such r,t. We show that, for every p>4−2√3, sufficiently asymmetric triples with that fixed p cannot be extended to an all-independent quaternionic quartet. In fact any extension with p>1/2 must satisfy the explicit inequality (7) below. This is not a claim about arbitrary dependent fourth bases or unrestricted complex MUB6.

## 1. Actual middle and endpoint data

If there is an all-independent fourth, its shape deviation s is positive by the prior pairwise-distinct shape theorem. At the minimal anchor the actual unit Bloch columns have increasing-profile middle and endpoints as proved in the preceding minimal-face Gram theorem. Switching individual column signs gives midpoint off-diagonals k_12=−√(rt), k_13=−√(rs), k_23=−√(ts). The two endpoint Grams G±H have unit diagonal, H diagonal zero, and h_ij=ε_i ε_j d(r_i,r_j), ε_i∈{±1}, (r_1,r_2,r_3)=(r,t,s). Each independent face determines its positive d via
 d(x,y)^4 + 2 A(x,y) d(x,y)^2 = 3(1−xy)^2,                 (1)
 A(x,y)=3+2√3(x+y)+3xy.
All xy∈(0,1) by full support. From actual midpoint PSD (or the preceding explicit native sum-of-squares factor) one has
 rt+rs+ts+2rts≤1.                                         (2)
Thus s≤(1−p)/(r+t+2p); if p>1/2, since t=p/r, also s<r. No assumption about the relative skew signs or any actual fourth orientation is needed.

## 2. Average determinant and unequal scales

Write a=d(r,t), b=d(r,s), c'=d(t,s). All three positive magnitudes are below one, as A≥3 and 2A d²≤3. By A(r,t),A(t,s)≥2√3 t,
 a²,c'²≤√3/(4t)<1/t.                                     (3)
The actual real endpoint unit-vector Grams have nonnegative determinant (the square of their actual column matrix determinant). For any symmetric 3×3 matrix with diagonal one, det=1−Σ x_ij²+2x_12 x_13 x_23. Averaging the two actual determinant identities gives the necessary inequality
 0≤1−Σ(k_ij²+d_ij²)+2(k_12 k_13 k_23
       +k_12 h_13 h_23+k_13 h_12 h_23+k_23 h_12 h_13).     (4)
Since the k product is negative, omit it for an upper bound. Because all |k_ij|≤1, b<1 and a,c'≤1/√t, the three mixed terms after their factor two are bounded above by 2/√t,2/t,2/√t respectively, uniformly over all coherent signs. Dropping other nonpositive square terms in (4) therefore yields
                         p+b²≤1+4/√t+2/t.                (5)

Now put u0=2√3−3∈(0,1); it solves u0²+6u0=3. Let u=b², A=A(r,s). From (1), A≥3 and the monotonicity of u²+6u, one has 0<u≤u0. Subtracting the two equations exactly gives
 (u0−u)(u0+u+6)=2(A−3)u+3(2rs−r²s²).
The right side is at most 2(A−3)u0+6rs; divide by the positive factor at least six. Since s<r, A−3<4√3 r+3r² and √3<7/4, we obtain
                      u0−u < 3r+2r².                     (6)
Combining (5) and (6), using t=p/r>1/(2r), hence 4/√t<6√r (as 32<36) and 2/t<4r, proves the explicit strictly necessary condition for any actual extension:
           p < 4−2√3 + 6√r + 7r + 2r²        (p>1/2).    (7)

Therefore at every fixed p∈(4−2√3,1), sufficiently small positive r with t=p/r cannot meet (7), and the corresponding infinitely many actual independent triples cannot have an all-independent quaternionic fourth. The threshold 4−2√3 lies strictly between 1/2 and 1 (square comparisons). One may choose any positive rational r with 6√r+7r+2r²≤p−(4−2√3); there is always such r. For a concrete exact widening, take p≥3/5 and 0<r≤1/20000. Then 4−2√3<27/50 (using √3>173/100), and √r<1/140. The bound 27/50+6/140+7/20000+2/400000000<3/5 is strict. Thus all actual triples with 3/5≤rt<1 and 0<r≤1/20000 are nonextendible in the stated scope.

This improves the earlier factor-two Cauchy tail threshold (5/2−√3)^2 by using both actual endpoint determinants jointly. Neither threshold is asserted sharp or sufficient for extension below it. The proof is independent of the global phase-cylinder tests, which may exclude further regions.
