# Exact elimination of six physical orientation vectors in unbalanced common-Kramers triples

<a id="generic-v1"></a>

## Actual chart and scope

This theorem follows the exact abstract mass parameterization and balanced-spectrum physical feasibility of MUB_BALANCED_SPECTRUM_VARIABLE_ROW.md (#1522, replay #4122); see actual KramersBlochDeterminant physical orientation gate in native supplier blob 52647b23aa8cebf38869936ca1bbccb68e02e0b9. It is a finite algebraic feasibility reduction for all unbalanced common-S normalized triples, not an exclusion of them or of arbitrary complex MUB quartets.

Take A=I3, B=F3, C=D_U F3, row units U_i, with positive unequal constant scalar Fourier masses 3a,3b (a+b=1 and a!=b), and genuine physical orientations A_i,B_p,C_j arbitrary unit vectors in imaginary quaternions. Define V_{p,i}=R_(omega^(-ip)) A_i, W_{j,i}=R_(omega^(-ij)) R_(U_i*) A_i. Let P_p=span_i V_{p,i} and Q_j=span_i W_{j,i}, all nonzero. Let g_{p,j}=sqrt(3)(F3* D_U F3)_{p,j}, a unit quaternion. Then by actual Bloch balance the AB/AC gates are exactly B_p perpendicular P_p and C_j perpendicular Q_j; BC gates are B_p dot R_g C_j=0. The axial coordinate I dot R_(g_{p,j}) I is exactly a-b, independent p,j because each normalized quaternion overlap has constant component masses a,b. We work projectively with any nonzero homogeneous representatives; unit normalization is unnecessary in rank/minor equations (one can always normalize afterward).

## 1. Complete rank-one degeneracy classification and exclusivity

Necessary first tests are dim P_p,dim Q_j <=2 for all p,j. For a general three-vector profile n_i of unit directions and cyclic rotated spans span_i R_(omega^(-ip)) n_i, suppose some p0 has rank one. Then n_i=±R_(omega^(ip0)) n for a fixed unit n. At any other p, the vectors, up to signs, are the three rotations of n by angles 0,+120°,−120° around I. If n=t I+zJ with t!=0, z!=0, they span R³: their sum is 3t I and their transverse differences span I-perp. This violates rank<=2. Therefore either all n_i axial I (all three spans rank one), or all transverse with an orbit line profile at p0 (the other two spans have rank two and equal I-perp, hence their associated B/C normal is I). No other rank-one configuration exists under the necessary rank tests. Conversely these two profiles have exactly the stated ranks. This applies to both n_i=A_i and n_i'=R_(U_i*) A_i; no sign or orientation convention assumes aligned actual rays.

In an unbalanced profile, the P and Q sides cannot both have any rank-one span. Suppose both do. Four cases:
1. Both underlying profiles A and A' are entirely axial I. Then R_Ui I=±I for every i, so each row is pure alpha or pure beta, because the axial coordinate of R_Ui I is |alpha_i|²-|beta_i|² and the row is unit. Both components have positive spectral masses and therefore both nonempty supports; their disjoint union has three indices, so one component has exactly two nonzero entries. Its cyclic shift autocorrelation contains exactly one nonzero term, contradicting constant scalar Fourier squared magnitudes (inverse DFT implies nontrivial autocorrelations zero).
2. One underlying profile entirely axial and the other entirely transverse. For every i we get I dot R_Ui I=0, so |alpha_i|²=|beta_i|²=1/2. By Parseval a=b=1/2, contradiction. The same applies with U_i* since its axial coordinate is the same.
3. Both profiles transverse. Each has exactly two rank-two spans I-perp, so at least one B_p and at least one C_j line are axial I. Their physical BC gate is ±I dot R_g I=±(a-b), nonzero. Contradiction.
Thus after rank<=2 tests (if both sides have a rank-one span), reject outright. This does not rely on any earlier physical clock theorem.

## 2. Exact elimination when ranks are two

For each p,j with dim P_p=dim Q_j=2 let H_{p,j} be the mixed 3x3 Gram matrix with entries
  H_{p,j}(i,k)= V_{p,i} dot R_(g_{p,j}) W_{j,k}.
The BC physical gate holds iff rank H_{p,j}<=1, equivalently all nine 2x2 minors zero.

Proof: P_p and R_g Q_j are two-dimensional planes. Regard the 3x3 array H as the bilinear form of their inner product in redundant spanning sets. Its rank is the rank of orthogonal projection R_g Q_j -> P_p: the two surjective spanning maps do not change rank. The projection has nonzero kernel iff R_g Q_j intersects the one-dimensional P_p-perp nontrivially, iff the normal B_p is in R_g Q_j, iff B_p is perpendicular the normal R_g C_j. Since the plane dimension is two, nonzero kernel iff rank<=1. This is precisely the actual BC gate. In fact rank cannot be zero, because two 2D planes in R³ cannot be orthogonal. All representative scalings harmless. Equivalently each minor is (V_i cross V_i') dot R_g(W_k cross W_k') by the exact Lagrange identity, so these are homogeneous degree-four equations in the three A representatives for fixed U (and polynomial in quaternion U coordinates and normalized overlaps, since R_g is quadratic in unit quaternion coordinates; the factors omega and sqrt3 are fixed exact radicals).

## 3. All remaining rank-one exceptional columns

By §1 at most one side has any rank-one spans. If all ranks are two, §2 covers every BC gate with no reconstruction freedom beyond independent signs; choose any unit normal in each plane, and all physical gates hold if those minors vanish.

If the P side has rank one at any p, then every Q_j has rank two. Choose nonzero q_j normal to Q_j by cross product of any independent pair W_{j,k},W_{j,k'}. For all rank-two P_p test §2. For every rank-one P_p let v_p be any one nonzero V_{p,i}. The remaining B_p must lie perpendicular to the four real vectors
  v_p, R_(g_{p,0})q_0, R_(g_{p,1})q_1, R_(g_{p,2})q_2.
Such a nonzero vector exists iff their span has dimension at most two, i.e. every 3x3 determinant of three of the four vectors vanishes. It can then be chosen and normalized independently for each exceptional p; no BC gate couples two different B columns. This includes the all-axial rank-one profile with three exceptional p. The converse is immediate from all perpendicularities.

If the Q side has rank-one spans, interchange roles: all P_p have rank two, choose nonzero p_p normal to P_p, and for each rank-one Q_j test rank<=2 of w_j, R_(g_{0,j}*)p_0,R_(g_{1,j}*)p_1,R_(g_{2,j}*)p_2. All other gates use §2. Normalize arbitrary nonzero null vector for C_j.

This completes exact necessary-and-sufficient elimination of all six B/C actual physical orientations in the entire positive unbalanced Fourier chart. It has no remaining branch treated heuristically. The initial abstract scalar chart has three real mass coordinates and at most 36 ordered-root cases after tracked global phases (previous theorem). The only continuous genuine orientation variables in this test are three A projective lines, each in RP², with no B/C unknowns. Moreover any side with rank one permits either a fixed all-I profile or one transverse projective line plus a discrete cyclic position, because the profile is exactly the rotated transverse orbit from §1. If this is the Q side, A_i are recovered by R_Ui of the chosen A'_i. Thus every degenerate unbalanced branch uses at most one real orientation parameter, not six; generic all-rank-two branch uses six. It remains necessary to solve those polynomial tests over the continuous mass domain; no actual unbalanced infeasibility or new MUB existence is inferred from this elimination theorem.

## Finite replay

Exact controls independently test the mixed-plane minor/normal identity, determinant span criterion and reconstruction, rank-one rotation classification for axis/transverse/mixed directions, and support autocorrelation obstruction. The continuous theorem is the proof above, not a finite sample claim.

## 追加锚（本行以下为增补区）
