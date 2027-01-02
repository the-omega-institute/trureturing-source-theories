# Prime-square rank-two 4-UM residual and complete nine-outcome rank-two exclusion

This gives a strictly scoped exact reduction of the merged squarefree modal chart for all prime squares, followed by complete nonexistence at nine outcomes. The written quaternionic common SVD and single-edge no-sharing/partition theorem are inherited from source #2165 and the squarefree source dossier. Rupawalla's November 6, 2026 arbitrary-rank four-outcome exclusion is prior, not an achievement here.

## 1. Saturated prime-square charts
For n=p², p prime, and at least two groups, the integer conditions h_G≥2, h_G|n, h_G h_H|n, sum(h_G−1)=n−1 force h_G=p for every group and g=p+1. For p≥3 there are at least four groups. In each of the three contrast bases the group projection kernel is K_G(x,y)=(p·1_same_cell−1)/n. For any three distinct groups G,H,L, pair-cell intersections consist of a single outcome. Therefore the squared Frobenius norm of the restriction of the actual multiplication tensor to G×H×L is

  Σ_{x,y} K_G(x,y)K_H(x,y)K_L(x,y)
    = [p³n −3p²n +3p(n²/p)−n²]/n³
    = (p−1)/p² > 0.

In particular all three restricted tensors have identical nonzero norms. The six projected fourth-cycle equations from the actual modal chart have the same coefficient matrix M for every modal triple in G×H×L, because axes may be sign-aligned and rotated within a group. Each of its three columns is nonzero: if for example a_j·b_k=0 for all ordered distinct j,k among three groups, the b_k are perpendicular to all three a's (including own), hence all b lines coincide (the three a's span at least a 2-plane, since groups do not share axes); similarly for the other two colors. This is forbidden by the prior shared-axis theorem. Hence rank(M) is either one or two. If rank two, its one-dimensional kernel must have three entries of equal nonzero modulus by the equal Frobenius norms.

We use proper frame columns (a,b,d=−c). The six equations become
 (a_q·b_r)U+(a_p·d_r)V−(b_p·d_q)W=0.
Absorb the last sign into the column of M for geometric classification. In rank-two kernel case, normalize all three coefficient signs to + by permissible mode-column sign flips. A group axis frame can be right multiplied by any diagonal sign matrix of determinant +1 through three independent real contrast basis column signs. For three groups, applying the same sign change to two groups preserves the all-plus equations: each term in a given permutation is multiplied by the same sign. Global color permutations preserve the set of six all-plus equations, and left rotation of every frame preserves all dot products.

## 2. Relative rotation rows and rank-one dichotomy
Fix three proper frames F1,F2,F3; define A=F1^T F2, B=F2^T F3, C=F3^T F1. The six rows (using the plus convention for all columns) are, in one order,
 (B01,C20,A12), (B10,A02,C21), (C10,B02,A21),
 (C01,A20,B12), (A01,B20,C12), (A10,C02,B21).
If M has rank one, write its rows as λ_i(u,v,w), i=1,...,6. None of u,v,w is zero, since columns are nonzero. Put X=u²,Y=v²,Z=w² and a,b,c,d,e,f=λ_1²,...,λ_6². Compare the norms of row and column 0 and row and column 1 in each of A,B,C. These give
 X(e−f)=Y(d−b)=Z(a−c),
 X(a−b)=Y(e−c)=Z(d−f),
 X(d−c)=Y(a−f)=Z(e−b).
Subtract λ_1² from each unknown to form a six-by-five homogeneous matrix. The six maximal minors (deleting rows in reverse order, or equivalently enumerating five-row subsets in increasing lexicographic order) are
 (X−Y)D²,(X−Z)D²,(X−Y)D²,(X−Z)D²,(X−Y)D²,(X−Z)D²,
 where D=XY+XZ+YZ>0. Exact symbolic expansion is in the replay. If X,Y,Z are not all equal, all λ_i² coincide and are positive. Thus each of A,B,C has symmetric off-diagonal magnitudes, identical across the three matrices for each unordered color pair. For any unit rotation quaternion (s,x,y,z), equality |R01|=|R10| implies sxyz=0. No pair of distinct groups shares an axis, hence at least three quaternion coordinates are nonzero; exactly one is zero.

If X=Y=Z, equations imply a=d=e and b=c=f. Each of A,B,C then has a common cyclic forward off-diagonal magnitude α and reverse magnitude β. These include zero possibilities but not both zero. If α=β, all six λ_i² again coincide; the rotation quaternion has one zero and its remaining three coordinate moduli equal (after gauging scalar zero, the three pairwise products of its vector coordinates have identical moduli).

## 3. Rank-one cases with a zero quaternion coordinate
Under all three matrices having identical off-diagonal pair magnitudes, gauge F1 to identity, F2 and F3 independently by proper diagonal signs so that their relative rotation quaternions have scalar zero. This is possible because right multiplication by a coordinate imaginary quaternion permutes coordinates up to signs; it does not change any off-diagonal entry modulus. Let n,m be the two unit axes. All components are nonzero and the three pairwise absolute products |n_i n_j| and |m_i m_j| match; thus |n_i|=|m_i|. Distinct group frames imply m not ±n, so after a global sign on the quaternion m differs from n in exactly one coordinate, say first. Then the third relative quaternion, up to harmless signs and inversion, has coordinates
 (1−2n1²,0,−2n1n3,2n1n2).
Compare its off-diagonal magnitudes to the pure rotation about n: the |R12| equality forces 4n1²=1 (the other two coordinates nonzero); the other magnitudes then agree when |1−2n1²|=1/2. Thus the differing coordinate has square 1/4.

In particular the X=Y=Z and α=β subcase is impossible because n1²=n2²=n3²=1/3. In the unequal X,Y,Z case, relative pairs have one zero coordinate and the sign flip criterion applies.

## 4. Rank-one equal-modulus normal direction with α≠β
For a relative unit quaternion with squared coordinates s²,x²,y²,z², the equality of the three unordered sums of squared off-diagonal entries gives
 x²y²+s²z²=x²z²+s²y²=y²z²+s²x².
Equivalently (x²−s²)(y²−z²)=0 and (y²−s²)(x²−z²)=0. By inspection at least three squared coordinates coincide. α≠β implies all four coordinates nonzero by the difference formula. Gauge the exceptional coordinate to the scalar, writing q=(w,x ε1,x ε2,x ε3), w,x>0 and w²+3x²=1. Put t=x². The common α,β across all three pairs determine t uniquely:
 (α²+β²)/8=t(1−2t), (α²−β²)²/256=t³(1−3t).
The first equation has roots t and 1/2−t. The difference of their second expressions is −(4t−1)^3/16, so no unequal roots both satisfy.

Gauge F2 and F3 relative to F1 as above, with same t and positive w. Their sign patterns differ in 1, 2, or 3 positions (0 would make same group). In one flip, the third quaternion magnitudes have two copies of 2t, one 2w√t and one |1−2t|. To have three copies of √t forces 2t=√t, i.e. t=1/4. In two flips, the relative quaternion has a zero component (impermissible). In three flips, the vector consists of three equal magnitudes 2w√t; requiring three copies of √t implies w=1/2 and t=1/4. Thus t=1/4 in every remaining rank-one equal-modulus case. In this case every relative rotation is a signed cyclic permutation with zero diagonal (same unordered axis lines, but no corresponding axis line shared).

## 5. Rank-two equal kernel: exclude a relative zero quaternion coordinate
After normalizing all signs, use the six equal-kernel equations
 B01+C20+A12=0, B10+A02+C21=0, C10+B02+A21=0,
 C01+A20+B12=0, A01+B20+C12=0, A10+C02+B21=0.
If some relative quaternion coordinate is zero, simultaneously gauge the two relevant non-reference frames by a proper diagonal sign to make that pair scalar zero while preserving the equations. Relabel group positions to make the pair p,q. Work in their geodesic midpoint frame: F_p=Rot(n,−π/2), F_q=Rot(n,+π/2), F_r=R proper. The six sums and differences under exchanging p and q yield for each cyclic (i,j,k)
 n_i(n·R(e_j+e_k))=−2 n_j n_k,
 (n×e_i)·R(e_j−e_k)=0.
If any n_i=0, the first equations force at most one nonzero component, a shared axis. Otherwise set l=R^T n. Solving the three first equations gives
 l_i=n_j n_k/n_i−n_i n_k/n_j−n_i n_j/n_k.
The exact identity
 (∥l∥²−∥n∥²)n1² n2² n3²
 = (3/2)[(n1²n2²−n1²n3²)²+(n1²n2²−n2²n3²)²+(n1²n3²−n2²n3²)²]
 forces |n_i|=1/√3 (both n,l unit). Write n_i=ε_i/√3, t=ε1ε2ε3 and m=(1,1,1)/√3. Then l=−t m. The second equations, since e_j−e_k=√3 m×e_i, yield (n×e_i)·R(m×e_i)=0. Use Rm=−t n and proper cross-product equivariance to conclude R_ii=n_i l_i. Then D=diag(ε_i) gives D R m=−t m, det(D R)=t, and all diagonal entries −t/3. Its restriction to m⊥ is a real determinant −1 orthogonal plane operator, hence symmetric reflection. Consequently H=D R+t m m^T is symmetric, Hm=0, diagonal zero. A real symmetric 3×3 matrix with zero row sums and diagonal zero must vanish (three equations in the three off-diagonal entries). But H restricts to a reflection on m⊥, contradiction.

## 6. Rank-two equal kernel: exclude a cyclic signed-permutation pair
If some relative rotation is a signed cyclic permutation, simultaneously gauge the relevant two non-reference frames to remove all coordinate signs (the permutation has determinant +1 and sign product +1), preserving all equal-kernel equations. Color relabeling reverses cycle if necessary. Put F1=I, Q=F2=[[0,0,1],[1,0,0],[0,1,0]], R=F3. Thus A=Q, B=Q^T R, C=R^T. The six equations above solve linearly to
 R=[[-u,-1/2,-v],[-w,v,-1/2],[-1/2,u,w]].
Each row has unit norm; hence u²=v²=w²=3/8. But the inner product of rows 1 and 2 equals uw, nonzero, contradiction.

## 7. Consequence for saturated prime squares
In a saturated p² chart every distinct group triple has rank one or two, equal nonzero Frobenius norms. If a pair has one zero relative quaternion coordinate, every triple containing this pair must be rank one unequal normal-modulus by §§3–6. Fix one such pair F1,F2 and gauge F1=I and F2 to pure axis n. Every other group may be gauged to a pure axis m with the same absolute coordinates, differing (up to sign) from n at exactly one coordinate whose square is 1/4. If there are two additional distinct groups, they must flip two distinct coordinates, each squared 1/4, with the remaining square 1/2. Their mutual pair also has a zero quaternion coordinate (cross product of two equal-absolute-coordinate vectors with one sign change up to global sign). The triple of F1 and these two groups must therefore be rank one unequal, applying the same criterion to their differing coordinate (the remaining square 1/2). Contradiction. Thus no such pair if there are ≥4 groups.

If a pair is cyclic signed-permutation, every triple containing it must be rank one equal-normal-modulus; §§3,6 exclude both other alternatives, and §4 forces every participating frame onto the same unordered three axis lines with no repeated corresponding line. There are at most three such groups: the corresponding a-line choices must all be distinct. Thus no cyclic pair if ≥4 groups.

It follows that for every prime p≥3, any actual rank-two fourfold measurements with n=p² must have rank(M)=2 for every three distinct triad groups, with all kernel entry moduli equal, and all relative rotation quaternions have four nonzero coordinates and are noncyclic. This is a significant exact reduction; it does not rule out the remaining equal-kernel all-nonzero noncyclic geometry. No global rank-two or unrestricted 4-UM conclusion, no new public-open KPI.

## 8. Complete n=9 rank-two exclusion

For p=3, four groups each have two modes and three equal cells. The four group partitions in each chart form an OA(9,4,3,2). This OA has the following elementary unique labeled-group model: use the first two cell labels as (x,y)∈F₃² (every pair intersects in one outcome). A third partition is a Latin square of order 3, meaning each row and column is a permutation of F₃. Each permutation of F₃ is affine with slope ±1 (all 6 maps of this form exhaust permutations). Distinct rows of the Latin square must have equal slope (different slopes meet in one column, forbidden); row offsets are themselves a permutation, hence affine. Thus the third label is αx+βy+γ, with α,β∈{±1}. Relabel x,y and the third symbol to make x+y. The fourth label is another affine expression with both nonzero slopes, and pair independence with x+y forces nonproportional coefficients, hence after relabeling is x−y. This proves the exact standard model with fixed group ordering, separately in each of U,V,W.

By §7 all four triples of distinct groups have rank-two M and equal-modulus kernel. Thus the restricted tensor in V equals ± that in U, and in W equals ± that in U. These four signs per chart can all be removed simultaneously by flipping both basis columns of chosen groups in that chart (real signs and compatible axis sign changes do not alter physical matrices). Indeed over F₂ the 4×4 incidence matrix between triples and groups is J−I (or J+I mod 2); its square is I because J²=0 mod 2. Thus we may assume all four cross tensors of U,V,W are identical.

Use the real orthonormal Fourier cosine/sine pair in each group, corresponding to the nonzero F₃ line representative
 v1=(1,0), v2=(0,1), v3=(1,1), v4=(1,−1).
Joint real within-group orthogonal changes can make U canonical. The respective V and W charts, each with its own outcome relabeling, differ by an O(2) matrix in every group. In complexified normalized modes, these matrices either multiply χ_{v_i} by e^{iβ_i} or send it to e^{iβ_i}χ_{−v_i}. The trilinear tensor on a triple of distinct groups has exactly two nonzero complexified coordinates: sign choices for the three character frequencies summing to zero. Indeed any two distinct lines are independent, so their unique linear relation with the third has all coefficients nonzero, and coefficients over F₃ are ±1, with the two choices opposite. The equality of U and V cross tensors therefore forces reflection choices either all positive or all negative on every triple (the two support patterns must coincide). Overlapping triples force common reflection across the four groups. If all are negative, relabel the chart's outcomes by x↦−x. The four exact phase relations are then
 β1+β2−β3=0, β1−β2−β4=0, β1+β3+β4=0, β2+β3−β4=0 mod 2π.
Hence 3β1=3β2=0 mod 2π and (β1,β2) are phases of translation in F₃². A chart translation removes all four phases. Identical argument for W. Thus after row relabeling U=V=W equal the canonical real Fourier chart; all original axis changes from gauge remain in the frames.

For each of the three colors let its four unit axes be a_i, b_i, c_i. Write S_a=Σ_i a_i etc. The centered transition X at outcome difference 0 is 2S_a/9; at any nonzero difference exactly one direction g is orthogonal to it, giving (3a_g−S_a)/9. The actual flat norm² is 8/81, so ∥S_a∥²=2 and a_g·S_a=1/2 for each g. The same holds for b,c. In each color subtract S/4 from all four axes: the four resulting vectors in S⊥ have equal norm √(7/8) and sum zero. Four planar vectors of equal positive norm summing zero must pair antipodally: if first two sum zero the assertion is immediate; else the unordered pair of equal-length plane vectors with prescribed nonzero sum is unique by orthogonal decomposition along that sum, so the other pair is their negatives. No duplicate axes in a color by prior no-sharing. Thus there is a unique balanced pairing and the four axes span R³: their S projection is nonzero, centered vectors span S⊥ (else four distinct equal-norm vectors on one real line impossible). Each color's 3×4 axis matrix consequently has rank 3 and kernel generated by one of the three balanced sign vectors
 k0=(1,1,−1,−1), k1=(1,−1,1,−1), k2=(1,−1,−1,1).
For a paired axis pair, a_g+a_h=S/2 and a_g·a_h=−3/4. If all colors have the same pairing, relative proper frame rotation of one such pair has trace −9/4<−1, impossible. Globally relabel groups so the first color has pairing k0.

Put d_i=−c_i, proper frames (a,b,d). With U,V,W identical on every triple, the original scalar equations become a_q·b_r+a_p·d_r−b_p·d_q=0 for every distinct p,q,r (divide by at least one nonzero tensor entry, known from positive Froben norm). Apply global proper diagonal column signs (1,−1,−1) to every frame; this turns each equation into its negative with all plus signs. Colorwise pairings and ranks are unchanged. Denote the resulting color axis matrices A₀,B₀,D₀∈R^{3×4}, and X=A₀ᵀB₀, Y=A₀ᵀD₀, Z=B₀ᵀD₀. They have zero diagonal and obey
 X_{jk}+Y_{ik}+Z_{ij}=0 for every distinct i,j,k,
 k_aᵀX=0, X k_b=0, k_aᵀY=0, Y k_d=0, k_bᵀZ=0, Z k_d=0.
These are homogeneous linear equations in 36 off-diagonal entries. There are eight remaining pairing patterns (k_b,k_d) after fixing k_a=k0 and excluding all identical. The exact replay eliminates all eight using rational Gaussian elimination. For patterns (1,2),(2,1) nullity is zero. For (0,1),(1,0),(1,1) nullity is one, with X a multiple of
 [[0,1,1,0],[-1,0,0,-1],[-1,0,0,-1],[0,1,1,0]];
 for (0,2),(2,0),(2,2) nullity one, with X a multiple of
 [[0,-1,0,-1],[1,0,1,0],[0,-1,0,-1],[1,0,1,0]].
 In each one-dimensional case Y=−X and Z=X, up to common scalar. Every X has rank ≤2. But A₀ and B₀ each have rank 3, so A₀ᵀ is injective and B₀ surjective over their three-dimensional spaces. Therefore rank(A₀ᵀB₀)=3, contradiction.

This eliminates every actual rank-two 4-UM at n=9 (C¹⁸ complex Hilbert space, common complex rank 2) and k≥4 by heredity. It is not arbitrary rank n=9, general nonsquarefree, or a solution of Designolle–Farkas's unrestricted nonbinary existence question. No new public-open KPI without independent audit and priority verification.

## Priority
Bounded searches for nine-outcome rank-two fourfold unbiased measurements and quaternionic 4-UM with 9 outcomes found no matching prior result. The original higher-order existence setting is Designolle–Farkas arXiv:2609.20728v1 §VI; Rupawalla's Nov6 2026 paper proves n=4 arbitrary-rank nonexistence only. OA(9,4,3,2) itself is classical, for example the explicit L9 example in Veach, *Robust Monte Carlo Methods for Light Transport Simulation* (1997), §2.6.3; Hall, *MUBs and Hjelmslev planes* (thesis), figure on affine plane order three. The elementary fixed-group uniqueness proof here requires only the fact all six permutations of F₃ are affine. This work does not claim new OA theory. Protected source #2165 and the subsequent squarefree source supply the actual physical chart and uniform group partitions; no new or unverified interface assumed.
