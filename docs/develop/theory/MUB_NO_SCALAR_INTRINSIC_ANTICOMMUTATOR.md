# No scalar intrinsic anticommutator in an all-independent quaternionic MU quartet

Dec30 07:40 SGT. Final result closing the entire intermediate isoclinic chart. In any quaternionic MU quartet in H³ for which all four triples are independent, **no two of its six intrinsic pair complex structures have scalar normalized Hermitian anticommutator**. Equivalently no two structures meet at a common scalar eigenangle across all three quaternionic dimensions. In particular every hypothetical common-Kramers complex MUB6 quartet obeys this by the actual independent-triple theorem #1629. This is stronger than the earlier pairwise neither commute nor anticommute result. It does not exclude general nonscalar anticommutator spectra, so unrestricted MUB6 and the full common-Kramers problem remain open.

## 1. Exact reduction to intermediate disjoint rank-four/rank-four case

The unique intrinsic quaternion-linear complex structure of a MU pair and the normalized anticommutator A=-(J1 J2+J2 J1)/2 were established earlier. Adjacent pair structures in an actual independent quaternionic triple I,F,D_pF are diag(I) and diag(p_i I p_i*), so A=diag(2x_i−1), x_i=|alpha_i|² all distinct by #1639. A is nonscalar directly. Thus only opposite links AB,CD of a quartet require proof.

Suppose A=lambda Id for opposite links. Earlier independent proofs exclude lambda=±1 (commuting structures, by projection rank and dependent triple contradiction) and lambda=0 (anticommuting structures, by the complete fifteen-plane singular cubic classification). Thus 0<|lambda|<1, and lambda real. The intermediate isoclinic inverse graph theorem gives r_X,r_Y∈{3,4} for the two actual real-symmetric projections in the normalized chart J1=i, J2=lambda i+sqrt(1-lambda²)j. Put k_X=4-r_X, k_Y=4-r_Y, d=3-k_X-k_Y. It gives the orthogonal decompositions
 W=L_X⊕L_Y⊕W0, dim W=5, I=O_X⊕O_Y⊕I0, dim I=3,
 dim O_X=k_X, dim O_Y=k_Y, dim L_X=1+k_Y, dim L_Y=1+k_X, dim W0=dim I0=d.
In real Frobenius singular bases R_i of W0 and I_i of I0, unit matrices, the coupled directions of the two actual complex pair spaces are
 H_i=(R_i+a_i I_i)/sqrt(1+a_i²), K_i=(R_i+b_i I_i)/sqrt(1+b_i²),
 a_i>0, b_i=-1/(lambda a_i).
The remaining pure operator basis directions are exactly L_X,O_X and L_Y,O_Y respectively. These are actual centered projector spaces of the complex MU pair representations (the second pair after scalar quaternion rotation Q); no arbitrary pair-subspace model is presumed to be a physical quartet.

The actual pair-space tight square moment and its comparison with conjugation (proved in preceding rank33/rank34 note, independently audited) yield, with I_i=i[e_i]_cross/sqrt(2), e_i real orthonormal,
 sum_i kappa_X,i R_i e_i=0,  sum_i kappa_Y,i R_i e_i=0,       (1)
 kappa_X,i=a_i/(1+a_i²), kappa_Y,i=b_i/(1+b_i²),
 sum_i w_i D_i=0, D_i=R_i²-I_i²,                            (2)
 w_i=1-rho_i²-eta_i²>0, rho_i²=1/(1+a_i²), eta_i²=1/(1+b_i²).
For clarity, any real Frobenius orthonormal basis of a complex MU pair's centered projector space has square sum 4/3 Id; each individual traceless Cartan contributes 2/3 Id. Comparing with its complex conjugate gives (1) by R[e]_cross+[e]_cross R=-[R e]_cross (traceless R). Adding the two pair moments and comparing to the full traceless complex Hermitian orthonormal basis square sum 8/3 Id gives (2) by taking its real part. All w_i are positive by the reciprocal slope identity and |lambda|<1.

The rank (3,3) case is exactly excluded by the independently audited proof in dec30-mub-isoclinic-rank33-rank34.md §§2–3: d=1, the odd equation R e=0 makes R a real traceless Pauli on the other two skew axes f,g. Both pairs have one missing imaginary skew coordinate, giving actual common row-phase forms. For nonzero diagonal Pauli coefficient the literal projector coefficient quadratic forces a packet ray in each of the four bases to have zero e coordinate, a dependent quaternionic triple. Zero diagonal coefficient locks the common row phase of both bases of a pair, impossible real Hadamard3. This already closes every rank33 lambda, with the actual row-phase and column-support proof in the cited note. We give a shorter moment proof for rank34 below and the remaining rank44 in full.

## 2. A useful norm identity specific to traceless Hermitian dimension three

For any real symmetric traceless unit Frobenius 3x3 matrix R, diagonalization and eigenvalue sum zero give Tr R^4=(Tr R²)^2/2=1/2. This follows from the elementary identity for three real eigenvalues with zero sum, or directly by Newton sums. For I=i[e]_cross/sqrt(2) with real unit e, I²=(Id-P_e)/2, so Tr I^4=1/2. Therefore the exact difference D=R²-I² has
 ||D||_F² = Tr R^4 + Tr I^4 −2Tr(R² I²)
           = 1−[Tr R²−e^T R² e]
           = ||R e||².                                   (3)
No commutation of R,I is required. In particular D=0 iff R e=0. We use this identity to turn the vector constraints (1) into precise lengths of the matrix summands in (2).

## 3. Short rank(3,4) and rank(4,3) contradiction

Take k_X=1,k_Y=0,d=2 (other case by exchange). Then L_X is a single real symmetric traceless unit Frobenius matrix L; O_X⊕I0 is the full imaginary skew Hermitian space dimension3. Its orthonormal squared sum is Id (for the three axes, sum (Id-P_e)/2=Id).

If a1≠a2, the ratios kappa_X,i/kappa_Y,i=-(1+lambda² a_i²)/(lambda(1+a_i²)) are distinct since lambda²≠1. Thus the two vector equations (1) force R_i e_i=0 individually. By (3), D_i=0. If a1=a2, then w1=w2>0, and (2) gives D1+D2=0; also rho1²=rho2². In either case sum rho_i² D_i=0. Take the REAL part of the actual X square moment:
  L² + sum_(O_X orthonormal) O² + sum_i (I_i² + rho_i² D_i) = 4/3 Id.
Hence L²+Id=4/3 Id, or L²=Id/3. This is impossible since a real symmetric traceless 3x3 matrix with that square must have each eigenvalue ±1/sqrt(3), and the sum of three such eigenvalues cannot be zero. This supplies a shorter proof of both rank34 and43, independent of the previous orientation case proof.

## 4. Rank(4,4): repeated singular slopes impossible

Now k_X=k_Y=0,d=3. Both L_X,L_Y are single traceless real symmetric unit matrices; I0 is the full imaginary skew space. As above the actual X real moment gives
  L_X² = Id/3 − sum_i rho_i² D_i.                         (4)
If all three slopes equal, (2) gives sum_i D_i=0 and all rho_i² equal; hence L_X²=Id/3, impossible. If exactly two slopes equal, relabel a1=a2≠a3. The two distinct coefficient ratios in (1) give R1 e1+R2 e2=0 and R3 e3=0. Thus D3=0 by (3). The equal positive weights w1=w2 in (2) force D1+D2=0, and rho1²=rho2². Again (4) gives impossible L_X²=Id/3. Therefore all three positive slopes must be distinct.

## 5. Rank(4,4): strict triangle violation for distinct slopes

Order the three positive slopes a1<a2<a3, set t_i=a_i². The coefficient ratios in (1) are pairwise distinct, so the real 2x3 matrix of the two equations has rank2, and its one-dimensional nullspace has all coordinates nonzero (any two columns independent). Componentwise in the real Euclidean vector space this implies the three vectors R_i e_i are either all zero or nonzero collinear with a common scalar relation. If all zero, every D_i=0 by (3) and (4) gives impossible L_X²=Id/3. Thus write R_i e_i=c_i n for a unit real n, all c_i nonzero.

Define exact real scalars
 d_i=c_i a_i / [(1+t_i)(1+lambda² t_i)].
Since b_i=-1/(lambda a_i), the two vector coefficient equations (1) reduce to
  sum_i d_i (1+lambda² t_i)=0,
  sum_i d_i (1+t_i)=0
(the second after dividing the nonzero factor -lambda). As 1-lambda²≠0 this is exactly
  sum_i d_i=0, sum_i t_i d_i=0.
With t1<t2<t3 the nullspace is
 (d1,d2,d3)=q (t3−t2, -(t3−t1), t2−t1), q real nonzero.

The exact weights in (2), computed from the reciprocal singular slopes, are
  w_i=(1-lambda²)t_i/[(1+t_i)(1+lambda² t_i)].
By (3), ||D_i||=|c_i|, so the three matrix-vector lengths in the even zero sum (2) are
 ||w_i D_i||=w_i|c_i|=(1-lambda²) a_i |d_i|.
Consequently the middle matrix-vector is strictly LONGER than the sum of the other two:
  ||w_2 D_2|| - ||w_1 D_1|| - ||w_3 D_3||
   = (1-lambda²)|q| [a2(t3−t1)−a1(t3−t2)−a3(t2−t1)]
   = (1-lambda²)|q| (a2−a1)(a3−a2)(a3−a1) >0.            (5)
The final identity is an exact polynomial expansion using t_i=a_i²; equivalently strict concavity of sqrt. But (2) says w_2 D_2=−w_1 D_1−w_3 D_3, whose norm is at most the sum of the other two by the Frobenius triangle inequality. Contradiction. No optimization, approximate comparison, or genericity exception is involved. This closes the entire distinct-slope rank44 stratum, including any relative axial directions and any sign of lambda.

## 6. Conclusion and exact evidence

All rank cases 33,34,43,44 are excluded. Together with the previously proved impossibility of smaller projection ranks and scalar endpoints/zero, every opposite pair's normalized anticommutator is nonscalar. Adjacent links are nonscalar by the exact independent profile calculation in Section1; hence all six structures of any all-independent quartet are pairwise nonisoclinic. This strict conclusion goes beyond the previous noncommuting and nonanticommuting statements. The scalar-angle stratum is fully excluded; no assertion about arbitrary nonscalar eigenangle spectra or full MUB6.

Standalone exact replay dec30-mub-no-scalar-intrinsic-anticommutator-replay.py actual Python/SymPy1.14 stdin EXIT0 verifies the universal real traceless fourth-moment identity symbolically, difference norm identity before unit specialization, exact singular graph weight formula, exact positive three-factor identity in (5), and 105 ordered rational slope panels including both signs of nonzero lambda. The independent rank33/34 proof has its separate exact replay as cited. All general deductions in this final proof are analytic consequences of actual projector-space moment identities and the triangle inequality, not finite-sample inference.
