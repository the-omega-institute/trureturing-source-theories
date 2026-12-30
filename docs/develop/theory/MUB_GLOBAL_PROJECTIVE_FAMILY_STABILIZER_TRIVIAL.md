# All common projective involutions and the global quaternionic family stabilizer

Let four actual quaternionic MU bases in H^3 be all-independent (every ray triple from three different bases quaternionically independent). We prove no projective quaternionic unitary involution preserves the four-basis family setwise, including the previously open possibility of preserving each basis. Consequently their common projective per-basis stabilizer is trivial and their full projective quaternionic unitary family stabilizer, if nontrivial, is cyclic of order three. This uses the independently reviewed full double-exchange and single-exchange theorems. No unrestricted MUB6 assertion, nor claim that such an order-three family rotation exists.

## 1. Per-basis involution with W²=+I

A non-scalar Hermitian involution W has one distinguished quaternionic eigenline and an opposite two-plane (after global sign). Its action on three rays of each preserved basis is identity or transposition. A raywise fixed basis contains the distinguished eigenline (each invariant quaternionic ray lies wholly in one real eigenspace), hence at most one basis raywise fixed. In each transposed basis the unique fixed ray lies in common opposite two-plane: if it were distinguished eigenline, the other rays lie in scalar opposite eigenspace and would both be fixed. At least three different bases therefore have fixed rays in the same quaternionic 2-plane, forbidden by all-independent. Scalar W is projectively identity and is not an involution.

## 2. Per-basis involution with W²=-I, universal fixed-ray chart

Normalize the actual quaternionic complex structure W to left multiplication by j on H³. Write C=C_j, the commuting complex field, and choose perpendicular unit i so i z=conj(z)i and i²=-1. Any W-fixed quaternionic ray has a unit representative a in C³: if Wq=q r with r²=-1, right multiplication by a unit quaternion conjugating r to j gives Wq'=q'j, so every coordinate commutes j. For each preserved basis, W permutation is identity or a transposition.

If there are at most two transposed bases, at least two actual full bases are raywise W-fixed. Thus W itself is their intrinsic common complex structure (up to sign, by actual intrinsic-pair uniqueness). Every other preserved basis has a W-fixed ray, which is invariant under this foreign intrinsic structure. The prior all-independent foreign-invariant-ray obstruction immediately contradicts this. This includes three or four fully fixed bases.

Suppose instead there are at least three transposed bases. Each has a unique fixed ray with representative a∈C³ and two swapped rays. Decompose a normalized unit vector on one swapped ray as q=u0+h0 i, with u0,h0∈C³; the other ray is represented by the normalized W image after right phase, q'=u0−h0 i. Orthogonality gives
<q,q'>=||u0||²−||h0||²−2<u0,h0> i=0.
The decomposition H=C⊕C i is direct, hence u= sqrt2 u0,h=sqrt2 h0 are complex unit orthogonal vectors. Orthogonality of a to swapped rays gives a complex-orthogonal to both u,h. Thus each transposed basis is represented by fixed complex ray a and literal swapped pair (u±h i)/sqrt2. Choose the phase of a (only this fixed ray, leaving both swapped vectors unchanged) so the complex unitary frame [a,u,h] has determinant one in a single fixed global complex coordinate frame. This can be done independently for every transposed basis.

## 3. A universal transported minor identity from actual swapped-ray MU

For two transposed bases represented by [a,u,h] and [b,v,k], the actual quaternion overlap of the signed swapped rays is
<(u+s h i)/sqrt2,(v+t k i)/sqrt2>
= ( <u,v>+s t conjugate(<h,k>)+( t<u,k>−s conjugate(<h,v>) ) i )/2,
where in the displayed formula i multiplies only the parenthesized second (complex) coefficient; equivalently it is one half of the sum of complex first coefficient and (complex second coefficient) times i. Here s,t∈{±1}. Direct expansion uses i z=conjugate(z)i and i²=-1. Squared quaternion norm is sum of squared magnitudes of the two complex coefficients, divided by four. The coefficient of s t is
(1/2) Re[ <u,v><h,k>−<u,k><h,v> ].
Mutual unbiasedness of all actual swapped-ray pairs makes all four squared overlaps exactly1/3, so that coefficient vanishes.

The bracketed complex expression is the lower-right 2×2 minor in the relative unitary complex matrix [a,u,h]^*[b,v,k]. Both frames have determinant1 by chosen fixed phases; its determinant is1 and inverse=adjoint, so the cofactor is exactly conjugate(<a,b>). Consequently Re<a,b>=0 in these simultaneously chosen fixed-ray phases. This is true for every pair of transposed bases, with no further phase choice per edge.

Take any three transposed bases, with their fixed representatives a,b,c. Every pair overlap squared is1/3 by actual MU, and all three overlaps are pure imaginary complex numbers. Their Bargmann product <a,b><b,c><c,a> is therefore pure imaginary. The complex Gram determinant is
1−|<a,b>|²−|<b,c>|²−|<c,a>|²+2Re(<a,b><b,c><c,a>)=0.
The actual fixed rays are complex linearly dependent, hence quaternionically dependent. This contradicts all-independent. Thus W²=-I cannot preserve every basis either. This proof covers all possible relations of W to opposite intrinsic structures, without a sign-case split.

## 4. Full projective family stabilizer

Let G be the projective quaternionic unitary stabilizer of the four ray bases as an unordered family, modulo its real center {±I}. It acts on the twelve distinct actual rays. That action is faithful: if a quaternionic unitary W fixes all twelve rays, it sends each intrinsic opposite-pair structure J1,J2 to itself or negative by uniqueness. It cannot negate J1 because then in that actual complex qutrit pair chart it acts as an antiunitary fixing all rays of both complex MU bases. Normalize the first basis to coordinate rays and rephase it so the antiunitary is ordinary conjugation (an antiunitary fixing coordinate rays can be diagonal-phase normalized), then the second fixed raywise basis also has real representatives, impossible real flat orthogonal order3. Hence W commutes J1. In that complex chart it is complex unitary, diagonal in the first basis and fixes each actual flat column in the second raywise. A single flat column has all coordinates nonzero, already forcing diagonal entries to be a common scalar e^{i theta}. The previously established noncommutation and nonanticommutation of opposite intrinsic structures say both J1-commuting and J1-anticommuting parts of J2 are nonzero. Conjugation by e^{i theta} fixes the commuting part, so W J2 W^-1 cannot equal -J2; and fixes the anticommuting part only if e^{2i theta}=1. Thus W=±I. Faithfulness follows, so G finite as a subgroup of S12.

A projective element of order two is represented by W²=±I. Its permutation of the four bases is either identity, one transposition, or two disjoint transpositions. The identity case is excluded in sections1–3, single-transposition case in the previous two complete commuting/anticommuting complementary-structure proofs, double-transposition case in the prior complete double-swap theorem. Hence G has no element of order two and is of odd order by Cauchy's theorem.

Let H be the kernel of G's action on the four bases. Each element of H has odd order, and its sign action on any actual opposite intrinsic structure therefore must be +1 (sign homomorphism to {±1}). Hence it commutes each actual intrinsic structure. Its permutation on each ray basis is identity or a 3-cycle. A 3-cycle is transitive and, by commutation with the foreign intrinsic structure of the opposite pair, forces all compression norms of that basis to coincide under unitary conjugation. The prior exact constant-foreign-compression obstruction for all-independent quartets excludes this (the previously verified #1734 and normalizer-copy rotation proof). Thus every H element fixes all twelve rays and is projectively trivial by faithfulness. The full G therefore injects into S4 and has odd order dividing 24, hence order1 or3. In the order-three case it must act as a cycle of three bases fixing the fourth. No claim that this last possibility is realized.

## Final order-three family rotation exclusion

# Complete order-three family rotation exclusion in an all-independent quaternionic MU quartet

Let four actual quaternionic MU bases of H³ be all-independent (each triple of rays from three distinct bases quaternionically independent). In the preceding global projective involution theorem, the full projective quaternionic unitary family stabilizer was reduced to order1 or order3, using the full single/double exchange exclusions and the faithful odd per-basis argument. We exclude the remaining order-three family rotation, hence the full projective quaternionic unitary stabilizer is trivial. No claim of existence/nonexistence of unrestricted MUB6.

## 1. Actual order-three action: fixed basis must be cyclic, moving bases have a high ray

Suppose nontrivial projective W rotates three bases A,WA,W²A while preserving the fourth D. Up to changing real sign, take W³=I. Set E=ker(W−I); the real polynomial orthogonal projector onto E is P=(I+W+W²)/3. Since W unitary, W+W*=3P−I. For each moving basis unit ray representative x, its actual orbit x,Wx,W²x is MU and independent. Its cyclic overlaps are the same quaternion q=<x,Wx> with |q|²=1/3. The positive-definite quaternionic Gram matrix of these three rays has Moore determinant 1−3|q|²+2Re(q³)=2Re(q³)>0; equivalently this follows by the 2×2 Hermitian Schur complement of the first diagonal entry (all offdiagonals cyclic q). Put t=||P x||² and r=Re q=(3t−1)/2. Then Re(q³)=4r³−3r|q|²=r(4r²−1), so t belongs to (0,1/3) or (2/3,(1+2/sqrt3)/3]. Call the latter high, former low.

The sum of t over each moving basis is rank_H(E), an integer from0 to3. Rank0 impossible since all t>0, rank3 would mean W=I. Rank2 impossible: all three high gives sum>2, and with ≤2 high the sum is <2 because each high upper bound is <5/6 and each low <1/3. Hence rank1, each moving basis has exactly one high ray (all low sum<1, at least two high sum>1).

The fourth basis D cannot be raywise fixed by W: for an invariant quaternion ray the real polynomial P either fixes it or annihilates it (a restriction of a rank-one orthogonal projector to an invariant quaternion line is identity or zero). A full fixed basis contains the actual rank-one E ray, then MU forces t=1/3 for all moving rays, contrary strict intervals. Thus W cyclically permutes the three D rays. Choosing representatives e_0,e_1=W e_0,e_2=W²e_0 gives actual orthonormal coordinate D basis where W acts as literal cyclic row shift.

## 2. Exact quaternionic Fourier chart and cyclic increments

In the D coordinates the moving basis A is a quaternionic flat unitary matrix. Choose its high ray as column0. The standard dimension-three quaternionic Hadamard dephasing argument is elementary: multiply row and column phases to make its first row and column all1 after scale sqrt3. A noninitial row (1,a,b) obeys 1+a+b=0 and |a|=|b|=1, hence Re(a)=-1/2 and b=conjugate(a). Its imaginary direction picks a complex unit i. The corresponding column sum fixes the other noninitial row as (1,b,a). Thus A=Diag(q_l) F up to independent right column phases, where each q_l unit quaternion, F the normalized complex Fourier3 matrix in C_i (choose sign of i appropriately). Those right phases do not affect rays, and the high ray remains column0, whose vector is (q_0,q_1,q_2)/sqrt3. W shifts row l from previous l−1 cyclically.

Put v_l=conjugate(q_l) q_{l−1} (indices mod3). These unit quaternions have v_0 v_2 v_1=1 by telescoping. Relative A with WA is, up to right complex unit-modulus column phases from shifting F, the actual matrix F*Diag(v_l)F. Decompose v_l=a_l+b_l j in C_i⊕C_i j, j perpendicular i. In row r and column s its two complex components are Fourier coefficients of a at frequency s−r, and b at frequency −s−r (both divided by3 in unnormalized Fourier sums). Since this frequency pair runs bijectively over Z_3², actual MU flatness says |a_hat(d)|²+|b_hat(e)|²=1/3 for all d,e. Hence a,b individually have constant Fourier magnitudes (not necessarily same energy). Equivalently each has exact zero complex cyclic autocorrelation.

Write r_l=Re(v_l), w_l=Im(v_l)∈R³; R=sum r_l, P=sum_{l<m}r_l r_m, Q0=product r_l. The high ray x column0 satisfies q=<x,Wx>=(v_0+v_1+v_2)/3; high t implies Re(q)>1/2, so R>3/2.

By unit-quaternion product identity, Re(v_l v_m)=r_n whenever l,m distinct and n remaining (using cyclic reversed product1 and real part commuting two quaternion factors). Thus w_l·w_m=r_l r_m−r_n. The real parts of the two zero autocorrelations add to sum Re(v_l conjugate(v_{l+1}))=sum(2r_l r_{l+1}−r_{l+2})=0. Therefore P=R/2. In particular r_l not all equal, because equality would force each r=0 or1/2, contradict R>3/2.

## 3. Degenerate increment-vector case

Let G be real Gram of the three w_l, with diagonal1−r_l² and offdiagonal r_l r_m−r_n. If singular, the w_l are collinear: indeed v_0 v_2 v_1=1 gives w_1 as the negative linear combination r_0 w_2+r_2 w_0+w_0×w_2; if w_0,w_2 independent the cross term makes all three independent. If all w=0 then r_l∈{±1}, impossible together P=R/2 and R>3/2. Otherwise write w_l=t_l n0 on a real unit direction n0. Let n=i be the Fourier complex axis. The imaginary parts of a are p_l=w_l·n=k t_l with real k. The b sequence is t_l times one common complex factor (projection of n0 into perpendicular direction). If this factor nonzero, its zero autocorrelation gives sum t_l t_{l+1}=0, but real autocorrelation of a then says P+k² sum t_l t_{l+1}=P=0, contradict R>3/2. Thus b identically zero, all v_l∈C_i. Their telescoping definition implies q_l=q_0 z_l with z_l∈C_i unit. So A has all rays in the common complex chart q_0 C_i³, whose scalar intrinsic structure is J=q_0 i q_0^-1. D coordinate rays also invariant under J, and WA,W²A under J because W real shift commutes J. By actual intrinsic uniqueness of D,A, a ray in either other basis is foreign-invariant, forbidden by all-independent. Degenerate case excluded.

## 4. Nondegenerate case: exact autocorrelation elimination

Suppose G positive definite. Put r=(r_0,r_1,r_2)^T,e=(1,1,1)^T,n=i unit Fourier direction, p_l=w_l·n. The real part of a autocorrelation gives P+sum p_l p_{l+1}=0. The imaginary part gives
(r_1−r_2)p_0+(r_2−r_0)p_1+(r_0−r_1)p_2=0,
hence p∈span(e,r) because r not constant. For b, choose oriented perpendicular coordinates (j,k) to n. Its imaginary cyclic autocorrelation is, up to sign, n·sum(w_l×w_{l+1})=0. Let M be real 3×3 matrix with columns w_l. Then sum(w_l×w_{l+1})=det(M) M^(-T)e (take dot with each of the three w_l). Since p=M^T n and M invertible, the b imaginary equation yields p^T G^(-1)e=0. Also ||n||²=1 gives p^T G^(-1)p=1.

Write A0=e^T adj(G)e>0, B0=r^T adj(G)e, C0=r^T adj(G)r, Delta=det(G)>0. The above line and orthogonality imply p=s(A0 r−B0 e) for a real s. Its norm condition is s² A0(A0 C0−B0²)=Delta. Since e,r independent and G PD this denominator is strictly positive. Its real a autocorrelation gives
P+s²(A0²P−2A0 B0 R+3B0²)=0.
Thus
P A0(A0 C0−B0²)+Delta(A0²P−2A0 B0 R+3B0²)=0.

## 5. Exact symmetric polynomial contradiction

The companion exact replay computes adj(G), determinant and their symmetric expressions in R,P,Q0, with no approximation. In particular
Delta=(1+2Q0−R²+2P)^2.
After P=R/2, the necessary last expression factors as
R (2Q0−R²+R+1)^3 (96 Q0 R+72 Q0+16R^4−24R^3−24R²+12R+9)/2.
Since R>3/2 and Delta>0, the first and second factors are nonzero. Thus
Q0=−(16R^4−24R^3−24R²+12R+9)/(24(4R+3)).
The cubic with the actual real roots r_l is z³−R z²+(R/2)z−Q0. Its exact discriminant under this Q0 equals
−(2R−3)^2 (8R³−18R−9)^2/[192(4R+3)^2].
Since R>3/2 and 1+2Q0−R²+R=−(2R+3)(8R³−18R−9)/(12(4R+3)) is nonzero by Delta>0, this discriminant is strictly negative. A cubic with three real roots has discriminant equal to product of their squared differences, nonnegative even repeated; contradiction. No missed singular roots, since G singular was independently excluded in section3. All divisions explicitly positive/nonzero.

This eliminates the remaining order-three family rotation. Together with the preceding proof that the full projective quaternionic unitary stabilizer is at most cyclic order3, it proves the full stabilizer is trivial for any all-independent actual quaternionic MU quartet. This is a complete global symmetry obstruction, not an exclusion of the general nonsymmetric quartet.
