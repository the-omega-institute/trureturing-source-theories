# Pairwise noncommuting intrinsic quaternionic complex structures in every all-independent quartet

Dec30 06:58 SGT, strengthened 07:00 SGT. In any quaternionic MU quartet in H³ for which all four triples are independent (no dependent triple of rays chosen one per basis), all six intrinsic quaternion-linear pair complex structures are pairwise NONCOMMUTING. In particular this is necessary for any hypothetical complex MUB6 quartet sharing a skew antiunitary of square -I by the actual physical independent-triple exclusion #1629. The theorem is substantially stronger than the original target of two disjoint physical constant-axial links: no constant axial hypothesis is needed. It does not rule out arbitrary noncommuting structures or every common-Kramers quartet. Its main proof is linear algebra, not numerical enumeration or any unverified general MUB claim.

## 1. A unique complex structure per quaternionic MU pair

A quaternion-linear complex structure is a skew-Hermitian quaternionic unitary J with J²=-Id. For a quaternionic MU pair normalized as I,F with F_ij=omega^(ij)/sqrt(3), there is such a structure preserving each of its six quaternionic packet lines, namely left multiplication by the complex imaginary unit i in these coordinates.

Conversely any preserving structure must be diagonal q_i in I coordinates, and satisfy q_i F_ij=F_ij r_j for unit pure imaginary r_j. Taking j=0 and i=0 gives q_i=r_j=q independent of both labels; then i=j=1 gives q omega=omega q. Thus q lies in the complex subfield and q²=-1 gives q=±i. This proves uniqueness up to sign, not a choice of unrelated local spin gauge. The structure transports under the actual common quaternionic unitary normalizations. Its axial direction on each packet line is the literal physical Fourier axial projection direction used in the constant-pair theorem, so changing its sign has no effect on squared axial magnitudes.

If J_AB=±J_CD, all four quaternionic frames possess complex representatives in a shared complex H³ chart: for each quaternionic line invariant under J=i, select a unit representative v with left i action iv=vi, achievable by right unit quaternion phase. Hence A,B,C form a complex qutrit MU triple, with C=D_alpha F in the standard quaternionic normal form and beta=0. This has zero intrinsic discriminant and is dependent by the credited dependent-triple criterion in #1639; the all-independent hypothesis forbids it (and this hypothesis holds in the physical quartet by #1629). Thus the two structures cannot be equal up to sign.

Assume for contradiction they commute. In the J_AB complex chart, J_CD is a complex skew-Hermitian unitary, with eigenvalues ±i, diagonalizable by a complex unitary. After the irrelevant sign of J_CD, there is an exceptional complex line E where J_CD=-J_AB and a complex two-plane E⊥ where J_CD=J_AB. We regard E and E⊥ also as their quaternionic spans of quaternion dimensions1 and2. The common real space W of traceless Hermitian quaternionic matrices commuting with both structures is the complex block-diagonal Hermitian space of the split E⊕E⊥, dimension 1+4−1=4.

## 2. Actual MU orthogonality implies two orthogonal images in W

For a quaternionic basis X let V_X be the real span of its three centered rank-one packet projectors P_x−Id/3. It has real dimension2. The real Frobenius product is ReTr(HK) on Hermitian matrices. Quaternionic unbiasedness means ReTr(P_x P_y)=1/3; therefore V_X,V_Y are orthogonal for distinct MU bases. Define S_AB=V_A⊕V_B and S_CD=V_C⊕V_D, both real dimension4, and let pi be orthogonal projection onto W.

Because the A,B projectors commute with J_AB, their matrices are complex in the chosen chart. The C,D projectors commute with J_CD, so in the E⊕E⊥ split their block-diagonal entries are complex, but their off-diagonal entries anticommute with i and lie in the orthogonal j,k real plane. This follows componentwise from iX=X(-i) or iX=Xi. In the real Frobenius pairing, off-diagonal complex and off-diagonal anti-complex quaternion entries contribute zero. Hence for X in S_AB and Y in S_CD,
  <pi X,pi Y>=<X,Y>=0.
In particular the projected image subspaces are orthogonal in dimension4. The same projection pi is the literal block-diagonal compression on either of the respective complex Hermitian charts (changing the exceptional coordinate by a quaternionic unit to conjugate J_CD to standard i does not change the real inner product or the block-diagonal complex space). We now classify its smallest possible rank for a complex MU qutrit pair and arbitrary E.

## 3. Exact projection rank classification for one complex MU qutrit pair

Normalize the pair as I,F in its own complex chart. Let W_E denote traceless block-diagonal complex Hermitian matrices relative to an arbitrary unit complex line E. Within the 8-dimensional real space of traceless complex Hermitian matrices, the orthogonal complement of S_IF consists exactly of matrices H with zero diagonal in I and F. Write their three cyclic entries
 H_(0,1)=z0, H_(1,2)=z1, H_(2,0)=z2, with opposite entries their conjugates.
The F diagonal condition is Re((z0+z1+z2) omega^j)=0 for each j; hence z0+z1+z2=0, and this gives the full 4-real-dimensional complement. Since membership in W_E is exactly that H preserves E, the rank of projection S_IF→W_E is
  r(E)=4−dim_R{H zero diagonal, z0+z1+z2=0, H E⊂E}.          (1)
Indeed the kernel of the adjoint projection W_E→S_IF is precisely this intersection.

Claim: r(E)≥2 for every E, with equality exactly at fifteen complex lines:
- six chirp lines (omega^(sigma i²+b i))_i, sigma=±1,b in Z3;
- nine reflection lines, with one coordinate zero and the other two equal absolute value and ratio −omega^b, up to cyclic shift.
The second class is equivalently a line orthogonal to exactly one I ray and one F ray, with other squared overlaps 1/2 in each frame.

Full support proof. Write a unit representative e_i=u_i e^(i phi_i), u_i>0, and put r_i=e^(i(phi_i−phi_(i+1))). In the diagonal-dephased coordinates e=(u0,u1,u2), write w_i=conj(phase_i) z_i phase_(i+1). The Hermitian eigenline equation H e=lambda e splits into real and imaginary parts. Multiplying each row by its positive u_i gives the three real pair-sum equations, and the three imaginary flow equality equations. Their complete solution is
 Re w_i = lambda (u_i²+u_(i+1)²−u_(i+2)²)/(2u_i u_(i+1)),
 Im w_i = t/(u_i u_(i+1)),
with arbitrary real lambda,t. Thus the real space preserving E before imposing sum z=0 has dimension2. The sum z=0 is a linear condition on lambda,t, so equality r(E)=2 holds exactly when both complex coefficients vanish. Multiply the equations by u0u1u2 and use sum u_i²=1 to obtain
 sum_i r_i u_(i+2)=0,   sum_i r_i u_(i+2)³=0.              (2)
If the three nonzero complex numbers r_i u_(i+2) are not real-collinear, their real-linear relation space has dimension1. From the first relation (1,1,1) spans it; the second hence forces all u_i² equal. If they are real-collinear, their positive lengths must satisfy one equals the sum of the other two. The cubed length equality from the second relation then contradicts the strict positive mixed terms in (a+b)³. Therefore u_i are all equal; the unit r_i have sum0 and product1, so they are the three distinct cube roots {1,omega,omega²}. The six possible orders are exactly the consecutive phase ratios of the six exhibited chirps (ratio exponent −sigma(2i+1)−b). Conversely each chirp gives (2) and rank2.

One zero proof. By cyclic row shift let e=(u,v e^(i theta),0) with u,v>0. The first two eigenline equations force either u=v or lambda=z0=0. If unequal, the last row equation and z2=−z1 imply −z1 u+conj(z1) v e^(i theta)=0, hence z1=0 by unequal absolute values. The kernel is zero. If equal, z0=lambda e^(−i theta); the last row equation becomes
  −z1 + e^(i theta) conj(z1) = lambda e^(−i theta).
The left side lies on the real line i e^(i theta/2) R and its kernel in z1 has real dimension1. The additional real lambda variable gives total dimension2 precisely when e^(−i theta) belongs to that line, i.e. cos(3theta/2)=0 or e^(3i theta)=−1. Otherwise lambda=0 and dimension1. This is exactly the reflection class. Two zero coordinates force both adjacent cyclic entries zero, and the sum condition gives H=0. This proves the complete classification including every support boundary. For a reflection, the first pair of nonzero components also has exactly one cancelling Fourier coefficient (ratio minus a cubic root); the remaining two squared overlaps equal1/2.

## 4. Orthogonal rank-two image planes: only reflection/reflection remains

By Section2 and rank≥2, both pair projection images in W have rank2 and are orthogonal complementary planes. Apply the classification at each pair's own complex coordinates. Let S=P_E−Id/3; this is a nonzero vector in W representing the scalar split direction. The 3-dimensional Pauli-only subspace is S⊥ within W.

In the chirp class E is unbiased to both bases of the pair. Every centered packet projector has zero inner product with S, so its projection lies in S⊥. Two chirp image planes cannot be orthogonal inside that dimension3 subspace.

In the reflection class let a,b be the unique retained packet rays orthogonal to E in the two bases. Then X=P_a−Id/3 and Y=P_b−Id/3 themselves lie in W. They are mutually orthogonal, each has squared norm2/3, and both have <S,X>=<S,Y>=−1/3. They already span this rank-two image plane. The scalar S is not in their span, since its projection onto that span has squared norm 1/3 whereas ||S||²=2/3. Consequently the orthogonal complementary plane contains S⊥ in at most a one-dimensional intersection (the linear functional <S,·> on that plane is nonzero). Thus a reflection image plane cannot be orthogonal to a chirp image plane either. These facts force the reflection class at both pairs.

## 5. Immediate contradiction and general global noncommutation theorem

The reflection/reflection conclusion gives four retained quaternionic rays a,b,c,d, one from each basis, all orthogonal to the common exceptional line E. They therefore lie in the same quaternionic two-plane E⊥. Any three are a dependent quaternionic triple, contradicting the all-independent hypothesis directly. This closes every commuting possibility for the two intrinsic structures of any disjoint pair of links, without invoking constant axial magnitudes, physical orientation or further classification. The argument is purely quaternionic and applies to every all-independent quartet.

For two incident pair links AB,AC use the actual normalized independent quaternionic triple I,F,D_p F with p_i=alpha_i+beta_i J. Their respective complex structures are diag(i) and diag(p_i i p_i*) in the anchor A coordinates (each unique up to sign). Set x_i=|alpha_i|², so the imaginary unit axes have scalar dot product 2x_i−1. The quaternion imaginary commutator identity gives
 ||[J_AB,J_AC]||_F²=4 sum_i(1−(2x_i−1)²)=16 sum_i x_i(1−x_i)>0,
using the strict x_i in (0,1) of an independent triple (#1639). This is an exact quantitative local formula, not a chosen projection gauge. Any two edges in K4 are incident or disjoint; thus all six pair complex structures are pairwise noncommuting. The actual #1629 result turns this into a necessary condition for every hypothetical common-Kramers MUB6 quartet. No assertion that all quaternionic quartets are independent, or that pairwise noncommutation itself is sufficient, is made.

## 6. Optional independent physical tetrahedral spin gate contradiction for constant links

The following argument does not need the independent-triple exclusion for the final reflection/reflection case. It is redundant for the main theorem above, but derives an actual complex spin obstruction directly if the two disjoint links are constant. It uses the complete physical constant-side law y=(1-x)/(1+3x), and is useful as an alternative local control only (not a separate breakthrough).

Choose the four quaternionic retained packet rays a,b,c,d, one from each basis, all orthogonal to E. Thus they lie in the common quaternionic two-plane E⊥. On that plane J_CD=J_AB, and the four lines are invariant under this same complex structure, so they have representatives in a common complex 2-dimensional space. Their pairwise squared overlaps are exactly 1/3 by actual quaternionic MU. These are the usual complex tetrahedral four lines (their Bloch dot products are -1/3), independent of any additional tetrahedron coordinate assumption.

Label the first retained line a as 0 and the remaining b,c,d as 1,2,3. Choose the complex representative phases so all overlaps with line0 are real and positive. For i,j≥1 distinct, the three complex vectors (0,i,j) in complex dimension2 have Gram determinant zero. Its expansion is 1−3*(1/3)+2 Re(<0,i><i,j><j,0>)=0, so the nonzero overlap <i,j> is pure imaginary in this gauge. Consequently its normalized quaternion conjugation is rotation by pi about the intrinsic complex axial direction I. With real positive anchor overlaps the corresponding anchor rotation is identity.

Let n_i be the actual unit imaginary Bloch orientation of the first chosen complex ray in each retained Kramers packet, in these quaternionic line representatives. The other chosen ray is its orthogonal Kramers partner. For quaternionic overlap q of norm 1/sqrt(3), both complex components having squared modulus 1/6 is exactly n_i dot Ad_(q/|q|)(n_j)=0, the actual packet-pair complex MU gate (protected KramersBlochDeterminant and earlier Fourier physical notes). Thus the complex MU condition between these FOUR actual retained packets gives
 n_0 dot n_i=0 (i=1,2,3),     n_i dot R n_j=0 (1<=i<j<=3),
 R=diag(1,-1,-1) in axial/transverse coordinates. The common plane n_0⊥ is real 2-dimensional. Let x=(n_0 dot I)². Restriction of this real bilinear form to that plane has eigenvalues -1 and 1−2x: R=−Id+2 I I^T and the projected axial vector has squared norm 1−x. The conclusion remains valid at all endpoint orientations by this formula.

Since a,b are the actual retained rays of constant link AB, and c,d of constant link CD, their squared physical axial values in this one common axis satisfy
 x_b=f(x), x_d=f(x_c), f(u)=(1−u)/(1+3u).
The sign of a structure or complex representative phase changes at most the axial sign or a transverse rotation, not these squares. Neither constant link is Fourier, so all side values are strictly in (0,1). But:

- x>1/2: the restricted form is negative definite on a real 2-plane; three nonzero pairwise orthogonal vectors cannot fit.
- x<1/2: the restricted form is nondegenerate indefinite. If any two of n_1,n_2,n_3 were linearly independent, the third, orthogonal to both for a nondegenerate form, would be zero. Hence all are proportional, and pairwise orthogonality makes their common line null. For each unit vector on that null line n dot R n=2(n dot I)²−1=0, so all three have axial square 1/2. In particular x_c=x_d=1/2, contradicting f(1/2)=1/5.
- x=1/2: the restricted form has rank1 negative semidefinite. Pairwise orthogonality allows at most one of the three vectors to have a nonzero component in its single nonzero eigendirection; at least two must lie in its radical, hence have axial square 1/2. But x_b=f(1/2)=1/5, so b cannot be one of those two. Therefore c,d both have 1/2, again contradicting their reciprocal law.

Every case contradicts the actual physical four-packet constraints. Thus J_AB and J_CD cannot commute for two disjoint constant physical links. The argument used no equality or near-equality of the two link constants; it excludes the entire commuting structure stratum. It leaves the noncommuting stratum open. As a side consequence for a general all-independent common-Kramers quartet with commuting pair structures, Section4 still forces reflection/reflection and the exact four-packet equations above. If only AB is constant, they force its two squared constants to be {1/5,1/2}: for x<1/2 all other axial squares half gives x=f(1/2)=1/5, and for x=1/2 x_b=1/5. The retained C,D values are both half in either case, but their FULL links need not be constant. No conclusion is claimed about arbitrary nonconstant quartet physical orientation beyond these conditional facts.

## 7. Exact replay

dec30-mub-disjoint-constant-complex-structures-replay.py ran via actual Python/SymPy1.14 stdin EXIT0, output PASS 6 chirps, 9 reflections, 26 generic full-support, 9 one/two-zero exclusions, exact reflection Gram and tetrahedron, restricted bilinear. The rank test independently assembles literal Hermitian matrices from four real parameters and computes exact real rank of e cross H e. It checks all fifteen exceptional lines, representative generic full-support and one/two-zero exclusions; the unrestricted rank classification is the analytic argument above, not the finite test. The replay also checks exact reflection Gram inner products and scalar orthocomplement norm, literal normalized tetrahedron overlaps and their pure-real/pure-imaginary phases, and the restricted bilinear matrix entries and reciprocal f(1/2).
