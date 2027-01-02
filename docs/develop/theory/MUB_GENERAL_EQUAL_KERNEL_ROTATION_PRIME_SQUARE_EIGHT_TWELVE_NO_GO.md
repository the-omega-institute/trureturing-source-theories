# General equal-kernel exclusion for three distinct quaternionic modal groups; prime-square, eight- and twelve-outcome rank-two 4-UM no-go

## Exact new result and dependencies

**Local theorem.** Let three proper orthonormal frames (a_i,b_i,d_i), i=1,2,3, have no common corresponding unoriented axis line between any two distinct frames. Form the six-by-three coefficient matrix with rows (a_q·b_r, a_p·d_r, b_p·d_q) for the six permutations (p,q,r) of (1,2,3). Its kernel does not contain a nonzero vector whose three entries have equal absolute values. This applies regardless of rank, including singular cases. It strengthens the boundary/rotation classification of the prior prime-square/n9 dossier.

**Physical consequences.** For positive common complex rank two, every algebraic 4-UM with n>2 squarefree outcomes was already excluded by the earlier squarefree theorem (not repeated). Here we exclude every prime-square outcome p² with p odd, all n=8 and all n=12. By heredity each excludes k≥4; algebraic/spectral equivalence transfers the statements to spectral k-UM. The existing independent n9 proof is included in the generalized prime-square theorem, not a separate KPI. No arbitrary-rank, arbitrary nonsquarefree, or unrestricted Designolle–Farkas existence verdict. The n4 arbitrary-rank nonexistence is Rupawalla's Nov6 2026 result, not credited here.

Actual physical prerequisites: source #2165 (rank-two common quaternionic modal SVD and literal fourth-cycle tensor equation); the squarefree dossier (distinct triad groups share no corresponding axis line; each group is a uniform partition, h_G≥2, h_G|n, h_Gh_H|n, sum(h_G−1)=n−1; one group impossible); and the local coefficient rank-one classification in the prime-square/n9 dossier §§1–6. The local theorem below is an elementary independent exact rotation argument, with no numerical solver requirement.

## 1. From equal moduli to all-plus geometric equations

An equal-modulus kernel vector has three nonzero real entries, and by dividing by their common magnitude they are signs. Recall proper frame columns (a,b,d=−c). The actual fourth tensor equation is (a_q·b_r)U+(a_p·d_r)V−(b_p·d_q)W=0. Negate the W coefficient when passing to the plus convention. One can normalize arbitrary equal kernel signs to all plus by proper frame sign flips at one group: in the physical chart, independent column signs in U,V,W at that group transform the three tensor coordinates by those signs and transform axes (a,b,d) by their corresponding pair products. Thus the enum of signs is absorbed; equivalently the pair product map surjects onto all proper diagonal axis signs, and global sign of the kernel vector is irrelevant. Applying the same proper diagonal axis sign to two groups preserves the set of all six all-plus equations (for each permutation, every term gains the same sign). Reordering the three groups preserves the set, and arbitrary common proper left rotation preserves dot products. Permuting axis labels preserves the set as well: exchanging a,b is equivalent to exchanging q,r in each row; exchanging b,d to exchanging p,q, with common conjugation by that permutation restoring proper orientation if necessary.

We therefore seek three proper frames F1,F2,F3 satisfying
 (a_q·b_r)+(a_p·d_r)+(b_p·d_q)=0
 for all six permutations. If Q=F1ᵀF2 is a relative rotation whose unit quaternion has any zero coordinate, gauge F2 and F3 simultaneously by a proper diagonal sign (right multiplication by a coordinate quaternion up to sign) to move that zero to the scalar coordinate, without disturbing the equations. Then Q is a rotation by π about a unit axis. If Q is identity or a proper diagonal sign, the frames already share axis lines, forbidden. If its rotation quaternion has all four coordinates nonzero, choose its sign for scalar w>0 and write the vector part as √(1−w²)n with n=(a,b,c) unit and all components nonzero; 0<w<1. Both cases are covered below.

## 2. Midpoint equations, derived from literal rotations

Use the midpoint frame of F1,F2: the two frames are Rot(n,−θ/2), Rot(n,+θ/2), where θ is their angle and w=cos(θ/2)≥0. Set s=sin(θ/2)>0 and R=F3 in these midpoint coordinates. Their column sums (at index i) equal 2 S0 e_i, where S0=wI+(1−w)nnᵀ, and differences (second minus first) equal 2s n×e_i. Their relative rotation is Rot(n,θ) with symmetric off-diagonal part (1−cosθ)n_i n_j=2s² n_i n_j and antisymmetric off-diagonal part sinθ [n]×=2sw[n]×.

For each cyclic (i,j,k) = (1,2,3),(2,3,1),(3,1,2), the sum and difference of the two all-plus equations exchanging F1,F2 give exactly
 E_i := (S0 e_i)ᵀ R(e_j+e_k) = −2(1−w²)n_j n_k,
 F_i := (n×e_i)ᵀ R(e_j−e_k) = 2w n_i.
These formulas hold including w=0; the difference was divided by 2s, nonzero because distinct nonidentical frames. They follow e.g. i=1 from
 (a_2+a_1)·(b_3+d_3)+(b_1·d_2+b_2·d_1)=0
 and
 (a_2−a_1)·(b_3−d_3)+(b_1·d_2−b_2·d_1)=0;
 use b_1·d_2−b_2·d_1=−4sw n_1. For i=2 and i=3 reorder axis and group roles as indicated; direct signs are replayed. No actual frame is replaced by an unrelated orthogonal one.

## 3. Scalar-zero boundary

When w=0, E_i becomes n_i(l_j+l_k)=−2n_jn_k where l=Rᵀn. A zero n_i forces at most one nonzero component of n, hence shared axis lines. Otherwise solve
 l_i=n_j n_k/n_i−n_i n_k/n_j−n_i n_j/n_k.
Because n,l unit, the exact identity
 (∥l∥²−∥n∥²)a²b²c²
 = (3/2)[(a²b²−a²c²)²+(a²b²−b²c²)²+(a²c²−b²c²)²]
 forces all |n_i|=1/√3. Write n_i=ε_i/√3, h=ε_1ε_2ε_3, m=(1,1,1)/√3. Then l=−h m and Rm=−h n. F_i=0 and e_j−e_k=√3(m×e_i), so by proper cross-product equivariance,
 0=(n×e_i)·R(m×e_i)=−h(n×e_i)·(n×R e_i)
 =−h(R_ii−n_i l_i).
Therefore R_ii=n_i l_i. Let D=diag(ε_i). Then DRm=−h m, det(DR)=h, all diagonal entries of DR equal −h/3. The restriction of DR to m⊥ is a real determinant −1 orthogonal plane map, therefore a symmetric reflection. H=DR+h mmᵀ is symmetric, has zero row sums and zero diagonal. A 3×3 symmetric zero-diagonal matrix with zero row sums is zero, but H restricts to that reflection on m⊥. Contradiction. This handles all cases where a relative quaternion has a zero coordinate.

## 4. Nonzero quaternion coordinates: exact fixed trace and symmetric part

Now 0<w<1, n=(a,b,c) unit and abc≠0. Let P=abc, P2=a²b²+a²c²+b²c², P3=P², t=1−w², s=w²,
 T=s+tP2, A=sP2+tP3.
Define the explicit real matrix
 S=2w diag(1/a,1/b,1/c) − 1·(w/n+(1−w)n)ᵀ,      S'=P S
where 1 is the 3-vector of ones and w/n is coordinatewise division. Its diagonal entries are w/n_i−(1−w)n_i; column j off its diagonal is constantly −w/n_j−(1−w)n_j.

All E_i,F_i constraints fix the symmetric part C=(S'R+(S'R)ᵀ)/2. For cyclic (i,j,k),
 C_ii=T−2B_i, B_i=t n_j²n_k²+s n_i²,
 C_ij=t n_i²n_j²−s n_k².
Here is a direct derivation without symbolic nullspace or optimization. To isolate (SR)_ii from the six linear equations, take the combination
 (1/n_i) E_i−(1/n_j) E_j−(1/n_k) E_k
 −w/(n_j n_k) F_i+w/(n_i n_k) F_j+w/(n_i n_j) F_k.
Its coefficient columns other than i vanish; its column i is twice row i of S (transposed), because u_i=S0e_i and v_i=n×e_i satisfy n·u_i=n_i, and e_j−e_k orientation is cyclic. Substituting right sides, dividing by 2 and multiplying by P gives the displayed C_ii. To isolate (SR)_ij+(SR)_ji, take
 −E_k/n_k−w F_k/(n_i n_j).
Its coefficients are row i of S in column j, row j of S in column i, zero otherwise. Substitute right sides, multiply by P/2 to obtain C_ij. Both coefficient identities are symbolically checked for all three cyclic choices, so signs and normalization are explicit.

Since Σ_i B_i=T, tr C=3T−2T=T. Thus the six geometric equal-kernel equations force tr(S'R)=T.

## 5. Exact Davenport trace certificate

Write d=(bc,ac,ab) and u=w d+(1−w)P n. Then S'=2w diag(d)−1 uᵀ. The following exact invariants are valid using n·n=1 and d_i n_i=P:
 ∥S'∥_F²=3A;
 det S'=−4w²P²;
 ∥adj S'∥_F²=8w²P² T.
For the first, d·d=P2, d·u=wP2+3(1−w)P², u·u=w²P2+(1−w)(1+5w)P², expand the rank-one subtraction. For determinant use the rank-one determinant lemma and uᵀ diag(d)^{-1}1=1+2w. The inverse from the rank-one inverse formula gives
 adj S'=2wP diag(n)[1 vᵀ−I], v_i=w+(1−w)n_i².
Its squared norm is 4w²P²(1−2∑n_i²v_i+∑v_i²)=8w²P²[s+tP2], as claimed. All denominators are nonzero.

For any real 3×3 M, write proper rotations U,V giving signed singular value form U diag(d1,d2,d3) Vᵀ (the d_i may be signed, their absolute values singular values). The functional tr(MR) on unit rotation quaternions is given by a real symmetric 4×4 Davenport matrix H(M). In signed diagonal form its four eigenvalues are
 d1+d2+d3, d1−d2−d3, −d1+d2−d3, −d1−d2+d3.
Indeed the rotation diagonal entries are scalar-square plus one vector-coordinate square minus the other two. Multiplication of a unit quaternion left or right by fixed unit quaternions is orthogonal in R⁴, so proper left/right rotations preserve this quadratic form spectrum. Expanding the four factors gives the exact characteristic polynomial
 det(λI−H(M))=λ⁴−2∥M∥²_F λ²−8 det(M) λ+∥M∥⁴_F−4∥adj M∥²_F.
This is also an explicit symbolic replay check in three independent signed diagonal variables.

Apply to S' and the invariants:
 det(λI−H(S'))=(λ²−3A)²+32w²P²(λ−T).
For every λ>T this expression is strictly positive (w,P nonzero), so H has no eigenvalue above T. Since tr(S'R)=T is attained by a unit rotation quaternion, T must be an eigenvalue (indeed largest), forcing T²=3A. If T²≠3A no solution. No inference from floating point or a black-box optimizer.

## 6. Complete exceptional equality exclusion

At T²=3A, R maximizes tr(S'R) among proper rotations. For every real skew K, R exp(τK) is a proper rotation and the two-sided derivative at τ=0 vanishes; hence tr(S'R K)=0 for every skew K and S'R is symmetric. Thus the already fixed symmetric part C is exactly S'R, and C²=S'R RᵀS'ᵀ=S'S'ᵀ.

From the explicit S'=2w diag(d)−1uᵀ, the diagonal of S'S'ᵀ is A and the off-diagonal ij for remaining k is s(2 n_i²n_j²−P2)+tP3. Direct expansion of the explicit C gives for i≠j
 (C²−S'S'ᵀ)_ij=(s n_k²−t n_i²n_j²)(T−3 B_k).
For example C_ii+C_jj=2B_k by n_i²+n_j²+n_k²=1; thus (C²)_ij=C_ij(C_ii+C_jj)+C_ik C_jk, and expanding yields the stated factor. Verified symbolically using only norm relation.

Let the positive squared coordinates of Q be α0=s, αi=t n_i² (i=1,2,3), and σ2,σ3 their elementary symmetric sums of degrees 2,3. Because Σα=1 we have T=σ2/t, A=σ3/t². Hence T²=3A means σ2²=3σ3. Each off-diagonal matrix equality gives
 (α0αk−αiαj)[ σ2−3(α0αk+αiαj) ]=0.
Set m1=α0α1+α2α3, m2=α0α2+α1α3, m3=α0α3+α1α2. If they are not all equal, at least two differ from their average σ2/3. For those two, their paired products must equal. Relabel the vector indices so these are m1,m2. The equalities α0α1=α2α3 and α0α2=α1α3, with all α positive, imply α1=α2 and α0=α3. Write these values b,a respectively. Then m1=m2=2ab and m3=a²+b²; if m3 differs, it too differs from the average and forces a²=b², contradiction. Thus all three matching sums equal.

Equality m1=m2 and m1=m3 gives (α0−α3)(α1−α2)=0 and (α0−α2)(α1−α3)=0. By case split at least three of the four α equal: if α0 differs from both α2,α3 then α1=α2=α3; if α0 equals both, clear; if equals precisely one, the other equality forces α1 to equal that common value. Write the three equal coordinates b and remaining a, all strictly positive and a+3b=1. Then
 σ2²−3σ3 = [3ab+3b²]²−3[3ab²+b³]=−12ab³<0.
This contradicts the exceptional equation σ2²=3σ3. Thus the full nonzero branch is impossible too, proving the local theorem including all equality/boundary cases.

## 7. Prime-square consequence

In n=p², p odd prime, the partition arithmetic gives g=p+1≥4 groups of h=p. Each chart's triple product restriction between any three distinct groups has squared norm (p−1)/p²: this was derived in the independent n9 dossier using K_G(x,y)=(p·1_same_cell−1)/p² and pair-cell intersections of size one. Therefore each local six-row matrix has nonzero kernel; if rank two, tensor equality of norms forces a kernel vector of equal moduli, now impossible. All triples would have rank one. The earlier exact local rank-one classification forces every rank-one triple either:
- unequal normal magnitudes: all relative pairs have exactly one zero quaternion coordinate, pure gauges share absolute coordinate moduli, and a distinct sign flip requires that coordinate square 1/4;
- equal normal magnitudes: all relative pairs are cyclic signed permutations on a common unordered triad.

If any local triple has the first type, every triple containing one of its special zero-coordinate pairs must have that same type (cyclic type has four nonzero coordinates). Fix such a pair and gauge as above. Each additional group is one of at most two sign flips of a coordinate squared 1/4 in the fixed pure-vector axis. If there are two additional groups, their two distinct flip coordinates have squares 1/4,1/4 and the remaining square 1/2. Up to overall sign the two additional groups differ at only the remaining coordinate and have relative quaternion with one zero coordinate, so their triple with the reference must again be first type; 1/2≠1/4 is contradiction. Thus at most three groups. If a triple has the second type, every triple containing a cyclic pair must also second type, forcing every group onto the same three unordered axis lines with distinct corresponding first axes. Again at most three groups. Contradiction to p+1≥4. This covers all odd prime squares, no previous finite n9 double count.

## 8. Eight-outcome consequence

The allowed mixed partition profile h=4+2+2+2+2 was completely excluded in the separate exact mixed n8 dossier: binary products live in H, six relevant triples have equal positive tensor norms; their zero-coordinate/cyclic rank-one branches cannot accommodate three further binary groups, and the repeated color flatness parity also yields a cyclic contradiction. The newly proved local theorem simplifies it further because rank-two equal kernels cannot occur at all. The only other partition profile is seven binary groups (h=2 each).

In a chart of seven binary contrast columns, multiplying by √8 and adjoining the constant column produces a real 8×8 Hadamard sign matrix. Normalize constant and one reference row to all +. For any three distinct balanced pairwise orthogonal sign columns, each of the 8 sign patterns has count (8+t ε1ε2ε3)/8, where t is the integral sum of their triple product; this follows by expanding the pattern indicator (1+ε1 f1)(1+ε2 f2)(1+ε3 f3)/8. Thus t≡8=0 mod8, so t∈{−8,0,8}. For any pair of distinct contrast columns, their pointwise sign product is centered, orthogonal to the pair, and has squared Euclidean norm 8. Parseval in the 8 sign columns gives sum of squared triple product sums over the 5 remaining modes =64. Exactly one of these sums is ±8 and the rest zero. Hence each chart has a Steiner triple system of 7 supported unordered triples (21 pairs, each triple covers 3). No classification of Hadamard or Fano plane is required.

A triple supported by only one of U,V,W is impossible: its coefficient vector has just one nonzero entry, so the corresponding coefficient column of M must vanish. As in the local group geometry, if all a_q·b_r vanish over distinct q,r, the b axes are perpendicular to all three a axes including own and hence share a line, forbidden. The other colors similarly. Across the three charts, total support multiplicity is 21, odd; support multiplicities are only 2 or 3, so at least one triple has multiplicity 3. At that triple all three normalized tensor entries have exactly the same nonzero absolute value 1/√8. The local equal-kernel theorem forbids it. Thus all-binary profile impossible, completing n=8.

## 9. Twelve-outcome consequence

Integer partition constraints allow only:
- eleven h=2 groups;
- one h=6 group and six h=2 groups;
- one h=3 group and nine h=2 groups.
Indeed h=4 cannot coexist with h=2 (8∤12), can coexist with at most one h=3 (9∤12), and these dimensions sum at most 5<11. h=6 can coexist only with h=2, and h=3 at most once; h=12 is the already excluded one-group case.

In the h=6 mixed branch each H cell has size two, each binary sign column has one + and one − in each cell by group independence. Orthogonality of six such binary sign columns gives a 6×6 real Hadamard sign matrix by keeping one row per cell: either order the two outcomes arbitrarily or use the first binary sign as reference, the omitted row is the negative of the retained row. No real Hadamard order 6 exists: normalize one column to all +, in another balanced column there are three + and three −, then any third column orthogonal to both has zero sum on each of these two odd-sized sets, impossible.

In the h=3 mixed branch each H cell has size four. Each binary sign column is balanced within each cell. Fix the three orthogonal dimension-three Walsh sign directions on four elements (the six balanced sign columns are precisely these directions with either sign). Thus each binary column restricts to ± one direction in each of the three cells. The nine binary columns constitute an orthogonal integer sign family in the full 9-dimensional complement of H+constant. Writing them in the nine local Walsh directions gives a 9×9 integral matrix W with one ±1 entry in each three-row cell block per column. Orthonormalizing local directions gives WᵀW=3I (each column has three nonzero signs; binary orthogonality makes off-diagonal zero). This is impossible since det(W)²=3⁹ is not an integer square.

In the all-binary chart, adjoin the constant to obtain order-12 sign Hadamard. The same pattern count identity for any three distinct balanced orthogonal columns implies their triple product sum t≡12 mod8, so |t|≥4. For any pair of distinct binary modes, their pointwise product is centered and orthogonal to the two factors. Parseval gives ∑ t²=12² across the nine remaining binary modes. Each of the nine is at least16, so equality forces every |t|=4. Therefore every triple has three equal nonzero absolute tensor entries across the three charts. Local equal-kernel theorem gives contradiction. All n=12 branches excluded.

The h=6/h=3 arguments actually generalize the analogous mixed profiles for n=4p with p odd prime: h=2p plus 2p binaries would give impossible Hadamard order 2p (each half p odd); h=p plus 3p binaries gives integral WᵀW=pI of odd size 3p, determinant square p^{3p} impossible. The all-binary case for larger 4p is not concluded.

## Priority and boundaries
Bounded searches on quaternionic rank-two 4-UM, prime-square outcomes, eight- and twelve-outcome higher unbiased measurements found no matching stated theorem in primary literature. Designolle–Farkas arXiv:2609.20728v1 §VI leaves unrestricted genuinely higher-order nonbinary existence open; Rupawalla November 6, 2026 establishes arbitrary-rank n=4 only. The classical balanced sign orthogonality, Walsh/Hadamard facts, and proper Procrustes/Davenport quaternion trace spectrum are standard elementary ingredients; explicit proofs given for required identities. All conclusions are rank-two scope. No claim of global first priority certainty, no count of synchronized/special cases as separate solved public-open KPIs.
