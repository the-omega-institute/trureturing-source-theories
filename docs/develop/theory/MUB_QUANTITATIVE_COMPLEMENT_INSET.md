# Quantitative inset of the actual fourth-complement triangle

<a id="generic-v1"></a>

Prior suppliers: protected source-theories #1613, `MUB_VIRTUAL_ORBIT_STRICT_COMPLEMENT_TRIANGLE.md`, Sections 1–4; #1611 actual repeated-row symmetry; #1573 no Fourier-pair endpoints; protected native `VirtualOrbitTetraBargmann` blob 187a5b7335a02b8715890e954057bad021bfa0a9 (exact tetrahedral case only). New theorem below is an actual uniform strict margin, not just continuity or a numerical scan. The native supplier excludes exact tetrahedral matched triangles; the new approximate geometry and estimates are written mathematics.

## Theorem (uniform quantitative complement inset)

In the actual common-Kramers (square-minus-one antiunitary) dimension-six setting of #1613, assume a hypothetical fourth mutually unbiased basis D complements an actual no-Fourier repeated-row triple A,B,C. In the literal quaternionic row gauge where the fixed triple is preserved by the common involution T swapping rows 1 and 2, let ell_j be the squared norm of the minus-sector projection of the jth D quaternion packet. Then, for every j,

  221/40221 < ell_j < 20000/40221.

Consequently the actual correlation xi in #1613 lies in a strictly smaller open equilateral triangle, with every barycentric coordinate b_j > 221/40221 and all b_j < 39779/40221. This is a uniform improvement over the previous open triangle, not a claim about generic arbitrary MUB6, or arbitrary common-Kramers triples without the repeated-row symmetry.

### 1. Four minus qubit directions with one unequal packet mass

The actual A,B,C each supply two T-swapped complex ray pairs (four orthonormal rays), written

  v_{i,a,±}=(s_{i,a} ± w_{i,a})/sqrt(2),   i=1,2,3, a=0,1,

where s_{i,0},s_{i,1} are orthonormal in T's complex four-dimensional plus sector, and w_{i,0},w_{i,1} are full orthonormal bases in its complex two-dimensional minus sector. This is the same actual triple reduction as #1613; relative pair phases can be chosen as in its proof.

Fix one D quaternion packet, with literal orthogonal Kramers rays d_0,d_1. For contradiction assume its minus mass ell >= 20000/40221. By previous #1613's fixed-line Cauchy argument ell <= 1/2; in fact strict, but not needed here. In particular q=1-ell >=1/2 and ell>0. The projections to each sector commute with the common skew antiunitary. Thus d_0,d_1 have equal plus/ minus masses q,ell respectively, and the normalized projections s_{4,a}=P_+d_a/sqrt(q), w_{4,a}=P_-d_a/sqrt(ell) are individually orthonormal pairs in the two sectors: whenever J is antiunitary and J²=-I, any x and Jx are orthogonal, and commutation ensures the projected rays are such a pair. Full d_a and Td_a are NOT asserted orthogonal. We use the literal d_a only.

For i≤3 and a,b∈{0,1} put A_{ab}=<s_{i,a},s_{4,b}>, B_{ab}=<w_{i,a},w_{4,b}>. Both prior rays v_{i,a,+},v_{i,a,-} are unbiased to d_b, since D is actual MU to that basis. Thus

  |sqrt(q) A_{ab} ± sqrt(ell) B_{ab}|²=1/3,

with both signs. Sum and difference give

  q |A_{ab}|² + ell |B_{ab}|²=1/3,
  Re(A_{ab} conj(B_{ab}))=0.

The latter holds since q,ell>0. Hence |B_{ab}|²≤1/(3ell). Since B is a unitary 2×2 overlap between the full minus bases, the complementary entry of each row sums to one and |B_{ab}|²≥1-1/(3ell). For i,j≤3 the same exact calculation with both masses 1/2 gives |B|²∈[1/3,2/3].

For i=1,2,3,4 let n_i be the ordinary Bloch unit direction of the minus ray w_{i,0}; the other ray has direction −n_i. The qubit Born rule gives |B_{00}|²=(1+n_i·n_j)/2 for every pair, including the unequal fourth. Therefore all six off-diagonal dot magnitudes are bounded by c=3407/10000, because

  2/(3ell)-1 ≤ 2/(3*(20000/40221))-1 = 3407/10000,

and 1/3<c. There is no assumption whatsoever of orthogonality between d_a and Td_a or that D is T-invariant.

### 2. Quantitative Welch rigidity forces a consistent sign choice

Let G=(n_i·n_j) be the real PSD 4×4 unit-diagonal Gram, rank at most three. Its nonzero eigenvalues have sum 4, so tr G²>=16/3 by Cauchy. Hence sum over the six unordered pairs g_ij² >= 2/3. Since all other five squares ≤c², every individual square is at least 2/3-5c² > (22/75)². The last strict rational inequality follows from direct cross multiplication (see replay).

We now prove that a simultaneous sign switch makes all off-diagonal entries negative, rather than assuming the approximate tetrahedral sign pattern. Take a real nonzero kernel vector z of G and normalize max_i |z_i|=1. The row at a maximum index gives 1≤c sum_{j≠i}|z_j|, so each other |z_j|≥1/c−2. Since c<1/2, all entries of z are nonzero. Switch signs of n_i according to sign(z_i), so the new kernel vector has all entries positive and all ≥1/c−2 (the maximum 1 is also ≥ this, since c≥1/3). This is exactly a swap of a=0,1 in each corresponding paired data, including the plus and minus s,w of the same pair; the actual norm and phase equations are unchanged.

If a switched off-diagonal g_ij≥0, that row satisfies

  0 = z_i+sum_{k≠i}g_ik z_k >= z_i−2c >= 1/c−2−2c >0,

contradiction. Here we used the nonnegative edge contribution and max z_k=1 for each of the other two terms, and 1/c−2−2c>0 is another strict rational inequality. Thus all six switched off-diagonal entries are strictly negative. In particular for the three prior pairs, which have |g_ij|≤1/3 exactly, we have

  −1/3 ≤ g_ij < −22/75 = −1/3 + 1/25.

Write e_ij=(g_ij+1/3)/2 for these three pairs, so 0≤e_ij<1/50, and set S=e_12+e_23+e_31, 0≤S<3/50.

### 3. Prior plus Gram determinant is quantitatively small

For the three PRIOR sets after consistent swaps, let A_ij=<s_{i,0},s_{j,0}> and B_ij=<w_{i,0},w_{j,0}> on oriented off-diagonal pairs. Their equations are literal original equal-half orbit equations:

  |A_ij|²+|B_ij|²=2/3,   Re(A_ij conj(B_ij))=0.

By the minus qubit formula,

  |B_ij|²=1/3+e_ij,  |A_ij|²=1/3−e_ij.
  
For opposite indices across prior sets, |<w_{i,0},w_{j,1}>|²=2/3−e_ij and hence |<s_{i,0},s_{j,1}>|²=e_ij. The analogous same/opposite relations hold upon swapping both indices. In particular the same-sign opposite-label plus overlap |<s_{i,1},s_{j,1}>|²≤1/3.

Choose two prior labels i,j for which e_ij is minimal (≤S/3). Let P be the orthogonal projection in the plus C^4 onto the span of s_{i,1},s_{j,1}. Their two-column Gram K has unit diagonals and off-diagonal modulus ≤1/sqrt(3)<3/5, so is invertible and its smallest eigenvalue exceeds 2/5. For any u in plus C^4, writing a=(<s_{i,1},u>,<s_{j,1},u>), the exact orthogonal projection formula gives ||Pu||²=a* K^{-1} a ≤ (5/2)||a||². Apply this to u=s_{k,0}, k=1,2,3. The own-label overlaps vanish exactly; for the other labels the squared masses are e. Summing the six coordinates, the edge ij appears twice and the other two once, so

  sum_k ||P s_{k,0}||² ≤ (5/2)(S+e_ij) ≤ (10/3) S.

This uses only normalized prior rays, not projections of the fourth or any assumed completion for it.

The complement of rank-two P is complex dimension two. Thus the three vectors (I−P)s_{k,0} admit a nontrivial complex linear dependence; normalize its coefficients t_k by sum |t_k|²=1. If H is the 3×3 Gram of the s_{k,0}, then t* H t=||sum t_k s_{k,0}||²=||sum t_k P s_{k,0}||² ≤ sum ||P s_{k,0}||² by Cauchy. Therefore its smallest eigenvalue lambda satisfies 0≤lambda≤(10/3)S<1/5. The other eigenvalues are nonnegative with sum 3−lambda, so

  det H ≤ lambda(3−lambda)²/4 = f(lambda).

On [0,1/5], f(t)=t(3−t)²/4 increases, since f'(t)=(3−t)(3−3t)/4≥42/25>0. Thus det H ≤ f((10/3)S). On S∈[0,3/50], g(S)=f((10/3)S)−S also increases, since g'(S)≥(10/3)*(42/25)−1=23/5>0. Consequently

  0≤det H,   det H−S ≤ g(3/50)= f(1/5)−3/50 = 83/250.

The proof uses just finite-dimensional PSD Gram spectral facts and exact projection operations, no approximate eigenstates.

### 4. Both oriented Bargmann cycles must be too imaginary for relative phase orthogonality

Let A=A_12 A_23 A_31 and B=B_12 B_23 B_31. A literal 3×3 Hermitian unit-diagonal Gram determinant expansion is

  det H = 1−sum |A_ij|² +2 Re A = S+2 Re A.

For the three minus rays, their 3×3 Gram has determinant zero (they live in C²), and 0=1−sum |B_ij|²+2 Re B=−S+2 Re B. Thus

  −3/100 ≤ Re A ≤ 83/500,  and   0≤Re B≤3/100.

The individual prior cycle masses are nonzero and give

  |A|² ≥ (47/150)^3,
  |B|² ≥ 1/27.

The first bound uses 1/3−1/50=47/150. By direct exact rational arithmetic,

  (Im A)² ≥ (47/150)^3−(83/500)^2 > 3/1000,
  (Im B)² ≥ 1/27−(3/100)^2 > 1/30.

But each of the three actual same-sign edge relative products A_ij conj B_ij is purely imaginary, by the physical gate from the prior three actual MU swapped orbit sets. Their product A conj B is purely imaginary as well. Its real part is Re A Re B + Im A Im B, hence

  (Im A)²(Im B)² = (Re A)²(Re B)².

The left side exceeds (3/1000)*(1/30)=1/10000, whereas the right side is at most (83/500)^2*(3/100)^2 < 1/10000. Contradiction.

This rules out every D packet with ell at least 20000/40221 in a hypothetical fourth complement, with no hypothesis on its profile other than the actual physical quartet.

### 5. Inset triangle and exact scope

The three minus masses sum one because D is a full orthonormal quaternionic 3-frame and the minus sector is quaternion rank one. Since each ell_j<20000/40221, each is also >1−2*(20000/40221)=221/40221. From the literal formula in #1613, b_{−j}=1−2ell_j are the three barycentric weights of xi relative to the cubic roots. They therefore all exceed 221/40221, and since they sum one, each is <1−2*(221/40221)=39779/40221. Equivalently xi lies strictly inside the homothetic triangle scaled about its centroid by 1−3*(221/40221)=39558/40221. The endpoint of this strict inequality is excluded as well. No claim is made that the smaller triangle suffices for a fourth, nor that every inner point can be realized, nor that every common-Kramers quartet has the repeated-row symmetry. This is a uniform exclusion band for actual arbitrary fourth complements of the stated triple, not an unrestricted MUB6 theorem.

Exact arithmetic companion replay checks the rational cap, Welch and kernel margins, both monotonic derivative lower constants, end polynomial, both imaginary lower bounds, product contradiction, and exact barycentric geometry. It is supplemental to the written proof, not a search for actual quartets.

Independent mathematical review checked the normalized unequal fourth minus basis, positive-kernel sign switches, exact projection trace, determinant bounds, actual Bargmann phase contradiction, and the literal previous barycentric formula. The exact rational replay passed. Native finite proof remains separate; full physical proof is written.

Reproduction: [exact experiment PR #4217](https://github.com/the-omega-institute/trureturing-experiments/pull/4217), [sealed code](https://github.com/the-omega-institute/trureturing-experiments/tree/8f9f0dc8cdc0d7566f6af3a1e58f4438d9d6e707/experiments/mub-quantitative-complement-inset).

## 追加锚（本行以下为增补区）
## 6. Stronger single-ray partial-orbit theorem

**Theorem 6.1.** Assume only the three mutually unbiased partial swapped-orbit sets from Section 1, with four-dimensional plus and two-dimensional minus sectors of the common involution. Every unit *complex ray* $d$ unbiased to their twelve rays satisfies $\|P_-d\|^2<20000/40221$. No fourth partner, orthogonality of T-images, common skew antiunitary for $d$, or fourth-basis completion is needed.

Proof. If $\ell=\|P_-d\|^2$ is at least the threshold, choose the single unit minus vector $w_4=P_-d/\sqrt{\ell}$. For each prior $i$ and $a=0,1$ write $A_{ia}=\langle s_{i,a},P_+d\rangle$ and $B_{ia}=\langle w_{i,a},w_4\rangle$, using the same inner product convention. Literal unbiasedness to both prior signed rays gives $|A_{ia}\pm\sqrt{\ell} B_{ia}|^2=1/3$, hence $|A_{ia}|^2+\ell|B_{ia}|^2=1/3$. Both prior minus rays form a full qubit basis, so their two squared overlaps with $w_4$ sum to one. Each therefore lies in $[1-1/(3\ell),1/(3\ell)]$. Consequently the single Bloch direction of $w_4$ satisfies the exact same three off-diagonal dot caps $c=3407/10000$ as in Section 1, without any normalized plus projection or paired fourth ray. The other three pair caps are unchanged. The Section 2 sign switch for the fourth direction is only an abstract reversal of that real Bloch vector; the prior three corresponding swaps exchange their actual $s,w$ data together as before. Every subsequent step in Sections 2–4 concerns the three prior physical arrays, not any fourth ray. Their Gram/projector and exact Bargmann phase contradiction therefore proves the single-ray upper bound. The independent rational replay is unchanged.

This applies in particular to each ray in an arbitrary fourth MUB complement of the repeated-row triple, even without common-Kramers symmetry of the fourth basis. The strict lower packet bound and correlation barycentric conclusions of Section 5 still require the actual common-Kramers three-packet frame and its sum-one mass identity. No unrestricted MUB6 assertion is made. Independent root mathematical review of this strengthened normalization and unchanged prior-array argument passed.

## 追加锚（本行以下为增补区）

