# Physical H2 partitions, antiunitary synchronization, and an exact all-mixed slope chart

<a id="generic-v1"></a>

This is an analytic reduction of actual complex mutually unbiased ray bases in dimension six. We use Karlsson's established H2 normal form (arXiv:1003.4177, Proposition 4 and 7) and Jaming et al. (arXiv:0902.0882, Theorem 1.4, Fourier pair exclusion). We do not use the disputed claim about the number of order-two Hadamard minors of quartet members. The new conclusion is that compatible H2 ray partitions across a hypothetical quartet force a *single* common ray-preserving Kramers antiunitary. The general existence of coherent H2 partitions across an arbitrary quartet is not inferred.

## 1. Physical pair partitions: rank one or Fourier pair

An H2 partition of an actual MU pair means that the six rays in each basis are partitioned into three unordered pairs, and each resulting 2x2 overlap block is proportional to a Hadamard matrix. Reorder and scale the whole relative matrix to have entries of modulus one. If H_ij denotes a block, then H_ij/sqrt(2) is unitary. We use changes of ray phase and order only for physical equivalence; temporary unitary changes of coordinates within a two-dimensional packet are bookkeeping, never substitutions for the actual rays.

Karlsson Proposition 4 gives the dephased matrix with blocks
    [F2, Z1, Z2; Z3, Z3 A Z1/2, Z3 B Z2/2;
     Z4, Z4 B Z1/2, Z4 A Z2/2].
Here F2=[[1,1],[1,-1]], Z1,Z2=diag(1,z) F2, Z3,Z4=F2 diag(1,z), all |z|=1, and
    A=F2(-Id/2+i sqrt(3) Lambda/2),
    B=F2(-Id/2-i sqrt(3) Lambda/2)
with Lambda a Hermitian unitary 2x2. This form for the specified partition follows by row/column ray phases (the entries in first row and column are made one) and literal order within its packets, then the block algebra of Karlsson's proposition. Equivalently, unitary bookkeeping dephases the blocks H_ij/sqrt(2) to first row/column Id; row/column orthogonality yields inner blocks [U,V;V,U], U+V=-Id, U=-Id/2+i sqrt(3) Lambda/2 and V its adjoint. In the traceless case, det U=det V=1. Thus the nine block determinant phases form a rank-one matrix of unit phases before bookkeeping as well (left and right block unitaries multiply determinants by separate row/column scalars).

By the physical rank-one criterion of MUB #1477, this gives one common antiunitary S with S²=-Id, acting within the specified ray pairs and interchanging the actual rays in each. For clarity, on an ordered orthonormal ray pair a skew antiunitary is scalar phase times J2 conjugation, J2=[[0,1],[-1,0]]. For a unitary 2x2 block T, T J2 T^T=det(T) J2. Hence phases s_i,t_j can satisfy s_i=det(T_ij)t_j exactly when the determinant phase matrix has rank one. The normalized overlap blocks differ from actual overlap blocks by a common positive scalar and obey the same equation s_i J2 conjugate(T_ij)=T_ij t_j J2. This is a phase-only physical construction, and fixes exactly the specified pairings, not arbitrary bookkeeping directions.

If Lambda=±Id, the inner U,V are scalar cubic roots. Karlsson Proposition 7 (4.1) gives (1-z_r²)(1-z_s²)=0 for r=1,2 and s=3,4. Thus either z1,z2∈{±1} or z3,z4∈{±1}. Changing signs by the permitted within-packet ray swaps makes the corresponding pair both one. In this scalar case the canonical blocks are omega^(epsilon i j) Zleft_i F2 Zright_j, with Zleft_i=Id or a diagonal phase on the row entries, Zright_j=Id or a diagonal phase on the columns (and with Zleft and Zright replaced by their conjugation by F2 if needed). More explicitly, for z1=z2=1, a=omega F2 diag(1,z3), etc., because Z3 A F2/2=omega Z3. The nine blocks are omega^(epsilon i j) F2 diag(1,z_{row i}), after taking z_row0=1. For z3=z4=1 the transpose statement gives omega^(epsilon i j) diag(1,z_{col j}) F2. The entries are (-1)^(ab) omega^(epsilon i j) z_i^b or its transpose, with i,j modulo3, a,b modulo2; reversing i for epsilon=-1 and the same CRT indexing as #1573 gives literal F(x,y) or its transpose. These matrices cannot occur in any four mutually unbiased complex bases by the credited Fourier theorem. Thus in a hypothetical quartet *every specified H2 partition of each pair* must admit its physical common S; the scalar branch is already excluded.

For fixed literal paired ray sets, this S is projectively unique for a pair of MU bases: the quotient of two such operators is unitary, diagonal in both bases (indeed scalar on each packet), and the nonzero overlap entries force all its eigenvalues equal.

## 2. Coherent triangle and intrinsic clock alternatives

Suppose three actual MUBs A,B,C come with one specified partition of each into three ray pairs, and each pair link has an H2 partition with those packet assignments. If any scalar branch of section 1 occurs the Fourier exclusion already applies. Otherwise take the corresponding antiunitaries S_AB,S_BC,S_CA. Define complex linear unitaries
    D_A=S_CA S_AB^{-1}, D_B=S_AB S_BC^{-1}, D_C=S_BC S_CA^{-1}.
Their product in that order is identity by cancellation of compositions. Each D_X is diagonal scalar on each physical pair of X: on that ordered pair both antiunitaries are phases times the same J2 conjugation, and their quotient is a scalar unitary. This assertion does not equate phases across different packets or bases.

Let x_X=tr(D_X)/6. In any other actual MU basis the diagonal entries of D_X all equal x_X, because each squared overlap is 1/6. From D_A D_B=D_C^{-1}, taking diagonal entries in A gives lambda_{Ai} x_B=conjugate(x_C) for every packet eigenvalue lambda_{Ai}. The cyclic rotations give the corresponding statements. If D_A is nonscalar then x_B=x_C=0; now D_B is nonscalar, so x_A=0 as well. If all D_X are scalar, the three antiunitaries agree up to global phase, which is the synchronized alternative. In the other alternative each has zero trace, so its three unit-modulus eigenvalues, each repeated twice, are a common phase times the three distinct cubic roots: indeed three unit complex numbers of sum zero must be an equilateral triple by |u+v|=1. Multiplying S_AB,S_BC,S_CA by global phases changes the D_X by arbitrary scalar phases whose product is one. We can normalize D_A,D_B independently and then D_C is fixed by the product relation. We now analyze exactly this nonsynchronized alternative.

## 3. Literal eigenspaces of the nonsynchronized triangle

By S_AB use quaternionic coordinates, with block representation Q(alpha+beta J)=[[alpha,beta],[-conjugate(beta),conjugate(alpha)]]. The three packet frames of A are coordinate blocks, and B may be put in quaternionic Fourier form F3=(omega^(i j)/sqrt(3)) by common unitary and quaternionic packet-coordinate changes as in the proved common-S pair normal form (#1482). Physical rays are retained as the two columns of unitary matrices in these packets; their phases can be adjusted to make these SU(2), and their orientations are unoriented unit Bloch lines. Dephasing quaternionic frames is purely bookkeeping. D_A and D_B are scalar on packets, so their eigenvalues are unchanged by all these internal changes. After absorbing global phases each is omega^(s i),omega^(t j) with s,t in {±1}. Reversing both packet indices i,j changes both signs while maintaining omega^(i j); and applying common quaternionic conjugation by J to the coordinates, with J^{-1} right reset on all abstract packet frames, conjugates omega to its inverse. Reversing just the B packet indices then restores F3 and changes t alone. These transformations transport the actual rays, not mix them; scalar eigenvalues of D_A and D_B remain unchanged except their reindexing. Thus we may use s=t=1. A cyclic shift of i by i0, with corresponding B packet phases and D_A global phase reset, is also permitted to locate any exceptional A orientation at row 0.

In the two spin coordinates the B quaternion frame is the ordinary scalar Fourier matrix F and its conjugate. D_A acts as multiplication omega^i in both coordinates. D_B acts on the plus spin sequence by shift v_i -> v_(i+1), and on the minus spin sequence by v_i -> v_(i-1), directly from the Fourier sum. Since D_C=(D_A D_B)^(-1), its packet eigenvalue omega^k (relabel C packets) has orthonormal spin-coordinate eigenvectors
   v^+_(i k)=omega^(i^2-(k+1)i)/sqrt(3),
   v^-_(i k)=omega^(-i^2+(k-1)i)/sqrt(3).
Indeed omega^i v^+_(i+1)=omega^(-k) v^+_i and omega^i v^-_(i-1)=omega^(-k) v^-_i; each of the two spin eigenspaces is one-dimensional by the cyclic recurrence, so their direct sum is exactly the actual C packet, not an additional assumption on C. Retain arbitrary SU(2) ray coordinates within these C packets.

Consequently the relative block frames for the three pair links are diagonal complex matrices, all scalar times unitaries, with diagonal entry ratios
    AB: omega^(2 i j);
    AC: omega^(-i^2+k i);
    BC: -omega^(1+(j+k)^2).
For BC, the plus block is (1/3) sum_i omega^(i^2-(k+j+1)i)
= i/sqrt(3) times omega^(-(k+j+1)^2), and the minus block is
-i/sqrt(3) times omega^((k+j-1)^2). Their ratio is precisely the third formula by reduction modulo three. Thus actual Bloch orientations a_i,b_j,c_k in these respective packet coordinates must obey the nine orthogonality gates on each link with exactly those transverse rotations. For a diagonal unitary with entry ratio z, conjugation multiplies the transverse coordinate by z and preserves the axial coordinate. Multiplying the block by a complex scalar phase does not affect these gates. This is the literal complex overlap condition: a normalized SU(2) block has all four squared entry moduli 1/2 iff the transported target orientation has zero dot product with the source orientation.

For each of AC and BC the original specified partition separately has rank-one block determinant phases by Section1 (otherwise the scalar Fourier branch has already excluded the fourth). Multiplying packet scalar phases on the ray coordinates, chosen as square roots of the row/column determinant phases, therefore makes every normalized diagonal block determinant one, without changing any underlying orientation line. The resulting quaternion unitary is in the common complex subfield, since every block is diagonal. The corresponding 3x3 complex unitary has flat entries, and ordinary diagonal phase dephasing and permutations put it into F3 or its conjugate (the unique 3x3 complex Hadamard equivalence class, directly by the three-term zero-sum rule). These abstract diagonal quaternion frame changes rotate about the same I axis; actual physical ray coordinates are transported. Thus the axial or transverse status of each line in the tables equals its status in a normalized actual F3 pair chart. In particular no arbitrary entrywise scalar stripping is asserted to preserve physical matrix equivalence; the rank-one determinant criterion supplies the actual phase gauges. Hence if any axial orientation occurs in any of these three tables, the actual pair is Fourier-equivalent by #1573 (literal ray overlap equality), ruling out *any* fourth complex MUB by Jaming et al.

## 4. Exact exclusion of the zero-axial nonsynchronized triangle

Assume no axial line in any packet coordinate of these tables. A transverse line has zero axial coordinate. By #1573 Section 1 two transverse lines on either side force an axial line on the opposite side: their rotated transverse lines are independent at at least two cube indices because the ratio of two distinct cubic phases is nonreal; perpendicular target lines are then axial. Thus each side has at most one transverse line.

For any mixed orientation write its slope p=z/t, where the unit imaginary quaternion is t I+z J, t real nonzero and z nonzero complex. This slope is independent of the sign of the oriented representative. For mixed target slope q a diagonal block ratio R gives gate
    Re(p conjugate(q) conjugate(R))=-1.
When the target is transverse, its corresponding homogeneous gate merely requires the rotated source transverse components to be perpendicular to a fixed nonzero complex direction. We must not divide by a vanishing target axial coordinate.

If one A orientation is transverse, shift it to row0 and apply a common rotation about I to take it to J. The other two A slopes p1,p2 are finite nonzero. The AB table is omega^(2ij), and the row0 gate implies each B direction has transverse coordinate a nonzero real multiple of i. The remaining gates, comparing rows1 and2 at all j after dividing by the respective source axial coordinates and the target's nonzero transverse coefficient, give p2=-conjugate(p1) by equality of real parts of three cubic rotations (as in #1573 Section5; reversing j does not change this identity). For AC the row0 gate is identical, and the effective source slopes are p'_i=p_i omega^(i²); the column rotation uses -k instead of j, again irrelevant to the relation. Thus p'_2=-conjugate(p'_1), while p'_1=omega p1,p'_2=omega p2. These require omega=conjugate(omega), impossible because p1 is nonzero. This includes a transverse B or C target; the argument never divided by that target's axial coordinate.

Now every A slope p_i is finite nonzero. For each AB column j the three real vectors (1,Re(p_i omega^(ij)),Im(p_i omega^(ij))) have a nontrivial common perpendicular because of the actual B gate, with or without B transverse. Thus their determinant is zero. For any complex numbers u_i this determinant is zero iff Im(sum_i u_i conjugate(u_(i+1)))=0 (overall nonzero sign depends on row convention). Requiring all three cubic rotations of this imaginary part to vanish gives
    sum_i p_i conjugate(p_(i+1))=0.
For AC the same condition holds for p'_i=p_i omega^(i²). Writing d_i=p_i conjugate(p_(i+1)), the two conditions say sum d_i=0 and sum omega^i d_i=0, because (i²-(i+1)²) ≡ i-1. The common nullspace is the complex line d_i=D omega^i. Since all slopes are nonzero, D≠0. Equal neighboring absolute products force all |p_i| equal. And d0 d1 d2=|p0p1p2|² strictly positive implies D/|D| is a cubic root. Integrating adjacent ratios gives exactly
    p_i=P omega^(i²+r i), P≠0, r in Z/3.
For each j the three rotated slopes p_i omega^(ij) take two noncollinear complex directions (their phase exponents after square completion differ by one). Therefore B cannot be transverse, as its transverse coordinate would have to be perpendicular to both; similarly C cannot be transverse. All B and C slopes are finite nonzero.

For AB, i²+(r+j)i=(i-r-j)^2-(r+j)^2 modulo three. The two distinct phase values are an adjacent pair separated by omega. Equality of their real products with conj(q_j) to -1 gives the unique complex constant
    P conj(q_j)=2 omega^(1+(r+j)^2).
For AC the exponent -i²+(r-k)i has values (r-k)^2 and (r-k)^2-1; equality to -1 gives
    P conj(c_k)=2 omega^(-1-(r-k)^2).
Thus q_j=(2/conj(P)) omega^(-1-(r+j)^2), c_k=(2/conj(P)) omega^(1+(r-k)^2). For BC the actual gate would require the real part of
    q_j conj(c_k) conj(-omega^(1+(j+k)^2))
    = -(4/|P|²) omega^((r-j+k)^2)
to be -1 at every j,k. For the six pairs with r-j+k≠0 it is +2/|P|², strictly positive. Contradiction. This exhausts the no-axial case including the transverse boundary and all phases.

**Theorem.** Any actual coherent-H2 MUB triangle is either synchronized by one common physical Kramers antiunitary interchanging the specified ray pairs, or contains a Fourier-equivalent actual complex MU pair (possibly transpose), and in the latter case cannot have ANY complex MUB fourth basis. Applied to a hypothetical complex quartet possessing a coherent H2 partition assignment (one fixed three-pair partition per basis used in every pair link), every link must admit its ray-preserving S by Section1, every triangle must synchronize by Sections2--4, and projective uniqueness plus shared edges of triangles gives one common S on all four. This is a strictly scoped bridge; the existence of coherent H2 partitions for general quartets and the remaining synchronized zero-axial chart are not resolved.

## 5. Explicit complete all-mixed actual MU pair geometry

For use on that synchronized residual chart, use a relabeling j->-j of the second abstract Fourier frame so that the slope equations are Re(p_i conj(q_j) omega^(2ij))=-1. Here both sides mixed. The determinant argument of Section4 proves sum cyclic p_i conj(p_(i+1))=0. By scalar Fourier autocorrelation, this is exactly
    p_i=(rho/sqrt(3)) sum_k x_k omega^(ik), rho>0, |x_k|=1.
Indeed the squared moduli of the three Fourier coefficients are equal iff the cyclic off-zero autocorrelation vanishes; the norm is nonzero. Put X=prod x_k. The mean coefficient in p_i omega^(2ij) is rho x_j/sqrt(3), since -2j=j modulo three. Requiring the real part of p_i omega^(2ij) conj(q_j) constant gives
    x_(j+1) conj(q_j)+conj(x_(j-1)) q_j=0,
    Re(x_j conj(q_j))=-sqrt(3)/rho.
As |x|=1 this is q_j/conj(q_j)=-X/x_j and
    (x_j-X/x_j²) conj(q_j)=-2 sqrt(3)/rho.
Thus the exact solution is
    q_j=2 sqrt(3) X x_j / [rho (x_j³-X)].
No denominator may vanish on the all-mixed chart. Conversely these formulas, with every x_j³≠X, satisfy the two displayed Fourier equations and hence all nine physical gates. Every p_i is nonzero: if its sum of three unit phases vanished, those three phases would be equilateral, which implies every x_j³ equals X, forbidden. Every q_j is finite nonzero. Unit Bloch representatives (I+p_i J)/sqrt(1+|p_i|²) and (I+q_j J)/sqrt(1+|q_j|²) reconstruct actual physical rays by any unit SU(2) representatives of those lines. The common rotation gauge is multiplication of all x_j by a unit phase; this multiplies p_i and q_j by that phase, and preserves all actual overlaps up to the common abstract frame gauges and literal ray phases. The remaining four raw real parameters are rho and the three phase angles; one common rotation removes one real parameter for physical pair equivalence.

The boundary with all source slopes mixed and a transverse target j has exactly x_j³=X. Indeed the harmonics of the perpendicularity gate require q_trans/conj(q_trans)=-X/x_j for the nonzero transverse coordinate, and the real mean must vanish instead of -sqrt(3)/rho. These are compatible iff x_j-X/x_j²=0, giving a unique projective transverse line. Conversely if x_j³=X one uses precisely that line instead of the diverging slope. If two such poles occur then the third occurs (product x_j³=X³), and the p_i must contain zeros or be all nonzero? If all three x_j³=X, the x_j are a common phase times cubic roots; with product normalized, the cubic root labels either all equal or all distinct. In the all-equal case p has two zero entries; in distinct case the sequence is geometric and p has two zero entries as well. Thus there can be at most one pole when all source orientations are mixed. An exactly one-transverse source side instead uses #1573 Section5, covering all no-axial remaining pair geometries including when both sides have one transverse.

This four-parameter exact slope chart is not a quartet exclusion by itself. The synchronization theorem is independent of assuming every pair all-mixed and includes the exact one-transverse boundary.

## Evidence and scope

Primary supplier Karlsson arXiv:1003.4177, Proposition4, Corollary6, Proposition7; classical Fourier no-four Jaming--Matolcsi--Mora--Szollosi--Weiner arXiv:0902.0882 Theorem1.4 (Fourier transpose equivalence by swapping reference and conjugating all rays). Repository #1477 actual determinant rank-one phase criterion, #1482 physical orientation quaternion Fourier chart, #1573 axial pair Fourier reduction and one-transverse geometry. The routine exact replay uses the rational field Q(i,sqrt(3)), verifies both spin eigensystem recurrences, literal Fourier overlaps and Gauss ratios, cyclic nullspace and forced-slope sign contradiction, all-mixed reconstruction including poles, plus scalar determinant normal form controls. These are exact supplementary tests; Sections1--5 are the continuous analytic argument, not a native Lean proof or unrestricted MUB6 result.

## 追加锚（本行以下为增补区）
