# No interior quaternionic fourth frame for the repeated-row fixed+swapped MUB triple

<a id="generic-v1"></a>

Suppliers inspected: protected trureturing dev 80a01398... (later 244d5975... during research), source-theories #1613 actual fixed+swapped row involution, #1617 one-ray strict upper, #1620 virtual fixed tetrahedron normalization, and new #1627 virtual-coordinate external-ray fiber theorem (actual prior horizontal quaternion circle and external column mass equations). The present proof does not repackage individual ray constraints: it couples all THREE columns of a hypothetical fourth orthonormal quaternion frame and gives a complete no-go for the interior, hence closes the full repeated-row common-Kramers physical quartet chart. No assertion about arbitrary fourth bases not sharing Kramers symmetry, triples with no repeated row, or unrestricted MUB6.

## Theorem

Take a normalized prior quaternionic fixed+swapped triple of the actual repeated-row common-Kramers type, as in #1627. At the quaternionic packet-mass level, an orthonormal quaternionic fourth frame mutually unbiased to all nine prior quaternion packet lines must have at least one minus mass ell_j=1/2. In particular no such frame lies wholly in the strict virtual triangle. By the actual physical single-ray theorem #1617, every ray of an actual external MU basis has ell<20000/40221<1/2, independently of that basis's symmetry. Thus if the fourth is a full common-Kramers quaternion frame, NO actual fourth exists. This closes all D profiles (same-slot repeated, different-slot repeated, and all-distinct) for this actual repeated-row prior triple.

More generally at the mass-only level: if the three horizontal prior phases p_i are projectively distinct, the only possible minus-mass multiset of a quaternionic fourth frame is (0,1/2,1/2), and this boundary is realized. If at least two p_i projective directions coincide, every boundary profile with at least one ell=1/2, the other two summing 1/2, is realizable at the quaternion mass level. No such boundary frame is asserted to admit the actual complex orientation lift. The main physical no-go needs only the interior exclusion and the prior strict upper theorem.

## 1. Literal virtual coordinate gauge and mass equations

Use the exact virtual tetrahedral coordinate gauge of #1627, writing the three prior fixed lines and their orthogonal plus complements as
  f_i=(1/sqrt(3),sqrt(2/3)omega^i,0),
  s_i=(−sqrt(2/3)omega^(−i),1/sqrt(3),0),  i∈Z/3,
and choose w_0 as the third quaternion coordinate unit (minus line). The two prior orbit packet line representatives are v_{i,±}=(s_i±w_0 p_i)/sqrt(2). Pairwise quaternion packet MU of the prior triple forces the vertical i-component of conj(p_i)p_j to vanish since <s_i,s_j>=±i/sqrt(3). Gauge p_0=1 and the remaining horizontal imaginary components are collinear; thus every p_i lies on one real horizontal circle
  p_i=cos(theta_i)+J sin(theta_i),  J i=−i J,
exactly as in #1627. Actual complex orientations are not needed for the mass-only theorem after this point.

Suppose there exists a full fourth orthonormal quaternion frame of columns d_j=(x_j,y_j,z_j), j=1,2,3. Each fixed quaternion mass is 1/3. Summing the three fixed equations yields |x_j|²+2|y_j|²=1, and the unit column norm gives |y_j|²=|z_j|²=ell_j and |x_j|²=1−2ell_j. Thus every ell_j≤1/2 even at the mass-only level.

Assume all ell_j<1/2, so every x_j≠0. Right multiplying each quaternion COLUMN by a unit quaternion makes x_j>0 real and preserves fourth quaternion orthogonality and every mass (this is a line representative gauge, not a physical complex axis change). Then the three fixed mass equations each force Re(omega^(−i)y_j)=0, because the norm sum part is already 1/3 and x_j>0. Since these three vertical complex directions span that real plane, the complex scalar part of y_j vanishes. Write y_j=c_j J with c_j complex. Thus a hypothetical whole fourth has literal matrix form
   columns (x_j, c_j J, z_j),   x_j>0 real,   |c_j|²=|z_j|²=(1−x_j²)/2.

For each prior i and each j put
  S_{ij}=−sqrt(2/3) x_j omega^i + c_j J/sqrt(3).
The two relative packet overlaps are (S_{ij}±conj(p_i) z_j)/sqrt(2). Their squared quaternion masses are both 1/3 iff the norm sum is 2/3 (automatic) and
  Re(conj(S_{ij}) conj(p_i) z_j)=0.
These equations are purely literal quaternionic packet-mass consequences of actual MU. They are the same single-column equations as #1627, now coupled by fourth-frame row unitarity.

## 2. Whole-frame row unitarity forces a complex conjugate row

Use x,c,z for the three row arrays (with middle actual quaternion row c J). A square orthonormal quaternion column matrix is unitary on both sides, so its rows are orthonormal. Hence sum x_j²=1, sum |c_j|²=1, and sum x_j c_j=0 by orthogonality of the first two rows. Also each |c_j|²=(1−x_j²)/2.

Consider the real symmetric matrix
  E=Re(c^* c)−(I−x x^T)/2,
where c is the complex row and x the real unit row/column as appropriate. Its diagonal is zero by the coordinate masses. Moreover E x=0 since c x=0. In dimension three a real symmetric zero-diagonal matrix killing a vector with all three x_j>0 must vanish: writing off-diagonal entries e12,e13,e23 and the three product equations, the first two give e13=−e12 x2/x3 and e23=−e12 x1/x3; the third becomes −2 e12 x1 x2/x3=0. Thus all three vanish. Consequently

  Re(c^* c)=(I−xx^T)/2.

Write c=(a+i b)/sqrt(2) with real rows a,b. This identity says a^T a+b^T b=I−xx^T, the orthogonal rank-two projection onto x^perp. Both a,b lie in that plane, and the two-row real matrix of a,b has two nonzero singular values one. Equivalently its restriction to the plane is a square isometry. Thus a,b are real orthonormal unit rows perpendicular to x, and sum c_j²=0.

Now left multiply the second quaternion row c J by J. It becomes the complex row −conj c, since J c J=−conj c. This is a unit row phase change, preserving row orthogonality. The three COMPLEX rows x,−conj c,c form an orthonormal complex basis by x·c=0 and sum c_j²=0. They are equally a quaternionic orthonormal basis of the quaternion row module. The actual remaining quaternion row z is orthogonal to the first two, hence lies in the left one-dimensional quaternion span of c: expanding in that basis, its first two quaternion coefficients are zero and the remaining coefficient is a unit quaternion q. Therefore
  z_j = q c_j for EVERY j.

This is the crucial whole-frame constraint not present for one external ray. No commutativity of arbitrary quaternion coefficients has been assumed.

## 3. A real-linear orientation-preserving map of determinant two

Let q_i=conj(p_i) q=u_i+v_i J with complex components u_i,v_i. Insert z_j=q c_j and S_{ij} into the exact mass constraint in Section1. Using conj(c_j J)=−c_j J and J v_i J=−conj(v_i), its complex scalar real part reads
  −sqrt(2/3) x_j Re(omega^(−i) u_i c_j)
    +(1/sqrt(3)) Re(conj(v_i) c_j²)=0.
Therefore for every i,j,
  sqrt(2) x_j Re(omega^(−i) u_i c_j) = Re(conj(v_i) c_j²).

Define two real-linear maps from the complex plane to the real sum-zero plane in R³:
  L(w)_j = sqrt(2) x_j Re(w c_j),
  R(v)_j = Re(conj(v) c_j²).
The sums vanish by sum x_j c_j=0 and sum c_j²=0. Their matrices in the real/imaginary domain basis, using c=(a+i b)/sqrt(2), have real columns
  L: (x_j a_j)_j, (−x_j b_j)_j,
  R: ((a_j²−b_j²)/2)_j, (a_j b_j)_j.

Since x,a,b are an orthonormal real frame, a×b=σ x for σ=±1. The cross product of L's two columns is exactly
  −σ x_1 x_2 x_3 (1,1,1).
For R's two columns, a two-row determinant at distinct indices j,k is
  [(a_j²−b_j²)a_kb_k−(a_k²−b_k²)a_jb_j]/2
  = (a_j a_k+b_j b_k)(a_j b_k−a_k b_j)/2.
The first factor is −x_j x_k by orthogonality of the real frame's rows/columns, and the second is the signed component σ x_l at the remaining index. Thus R's column cross product is exactly
  −(σ/2)x_1 x_2 x_3 (1,1,1).
Because all x_j>0, both maps are invertible onto the same real two-dimensional plane. For T=R^(-1)L the ratio of their oriented areas is exactly
  det_R T = 2.
In particular T is orientation preserving (the sign is essential).

Every real-linear complex-plane map has form T(w)=alpha w+beta conj(w), with alpha=(T(1)−iT(i))/2, beta=(T(1)+iT(i))/2. Direct real-coordinate determinant expansion gives det_R T=|alpha|²−|beta|². Consequently
  |alpha|²−|beta|²=2, hence |alpha|>|beta|.

The original mass equations for all j are precisely R(v_i)=L(omega^(−i)u_i), so
  v_i = alpha omega^(−i)u_i + beta omega^i conj(u_i).
In particular u_i≠0 because T(0)=0 and q_i is unit.

## 4. Horizontal circle dependence contradicts its own vertical overlap

Because p_i=cos(theta_i)+J sin(theta_i), the three actual q_i=conj(p_i)q lie in the real two-dimensional plane span(q,Jq). There is a nonzero real relation with coefficients lambda_i, sum lambda_i q_i=0. In complex components,
  sum lambda_i u_i=0,    sum lambda_i v_i=0.

Set Z=sum lambda_i omega^(−i) u_i. The latter equation and the exact relation v_i=T(omega^(−i)u_i) give
  alpha Z+beta conj(Z)=0.
As |alpha|>|beta|, taking absolute values forces Z=0. Thus the complex length-three sequence lambda_i u_i has vanishing Fourier modes at exponents zero and minus one. By the exact three-root Fourier inverse it follows
  lambda_i u_i = kappa omega^(−i)
for a complex kappa. It is nonzero because some lambda_i is nonzero and every u_i is nonzero. This also proves all three lambda_i are nonzero, automatically excluding any two-vector dependence. Substituting into the exact v_i relation,
  lambda_i v_i = alpha kappa omega^i + beta conj(kappa) omega^(−i).

But independently q_i conj(q_j) = conj(p_i) p_j lies in the horizontal quaternion circle, so its vertical i-coordinate is zero for every distinct pair. That remains true after multiplication by the real factors lambda_i lambda_j. The complex scalar component of this weighted quaternion product is
  (lambda_i u_i)conj(lambda_j u_j) + (lambda_i v_i)conj(lambda_j v_j).

Insert the two explicit Fourier forms. The first term is |kappa|² omega^(j−i). The second is
  |alpha kappa|² omega^(i−j) + |beta kappa|² omega^(j−i)
    + alpha conj(beta) kappa² omega^(i+j)
    + beta conj(alpha) conj(kappa)² omega^(−i−j).
The last two terms are conjugates and their sum is real. Hence the vertical imaginary component of the entire actual weighted product is exactly
  |kappa|² (1+|beta|²−|alpha|²) Im(omega^(j−i))
  = −|kappa|² Im(omega^(j−i)),
which is nonzero for every distinct i,j. Contradiction with the horizontal circle constraint.

This proves no interior quaternionic fourth mass frame exists. The argument uses the actual shared coordinate orientations of the prior quaternion lines through the horizontal circle; it does not presume any generic position, strict rank condition of a single-ray mass fiber, or equal/repeated profiles of D. In particular the previous same-slot result is strictly subsumed for a full common-Kramers fourth.

### Shorter area proof of the same contradiction (independent reviewer derivation)

There is also a direct pairwise determinant argument, avoiding the Fourier dependence step. Write det(z,w)=Im(conj(z)w) and dot(z,w)=Re(conj(z)w) in the auxiliary real complex plane. The vertical imaginary part of the complex scalar component of q_i conj(q_j) vanishes by the actual prior horizontal condition, so exactly
  det(v_i,v_j)=−det(u_i,u_j).
By v_i=T(omega^(−i)u_i) and det_R T=2 it follows
  det(omega^(−i)u_i,omega^(−j)u_j)=−(1/2)det(u_i,u_j).
On the other hand ordinary two-dimensional rotation gives
  det(omega^(−i)u_i,omega^(−j)u_j)
    = cos(−2 pi (j−i)/3) det(u_i,u_j)
       +sin(−2 pi (j−i)/3) dot(u_i,u_j).
For distinct prior indices the cosine is −1/2 and the sine is nonzero, so all three u_i must be pairwise real-orthogonal. Every u_i is nonzero because q_i is unit and v_i=T(omega^(−i)u_i). Three nonzero pairwise orthogonal vectors in a real two-dimensional plane are impossible. This independently closes the interior without a projective dependence or a phase-rank split. Both proofs rely on the actual positive oriented determinant 2, not merely its absolute area ratio.

## 5. Exact mass-only boundary classification (optional strengthening)

Every quaternion-mass fourth must therefore have some x_j=0, or ell_j=1/2. If two x_j=0, the remaining has squared norm one because x is a unit row, giving exactly minus multiset (0,1/2,1/2). This boundary is ALWAYS attainable at the mass level for any prior horizontal circle:
  d_1=(1,0,0), d_2=(0,1,i)/sqrt(2), d_3=(0,1,−i)/sqrt(2).
They form an orthonormal quaternion frame. The fixed masses of each are 1/3 by direct substitution. For d_1 orbit mass holds with zero minus projection; for d_2,d_3, real cross term is proportional to Re(conj(p_i)i)=0 because p_i lies on the horizontal circle. Thus every packet mass is 1/3. This is not a physical complex MU frame claim.

For exactly one x-coordinate zero, choose x=(t,u,0) with t,u>0, t²+u²=1 by column permutation/gauge. The other two fixed-coordinate equations and row orthogonality force the actual rows to have form
  y=(u Y,−t Y,Y_3)/sqrt(2),
  z=(u Z,−t Z,Z_3)/sqrt(2),
where Y,Z,Y_3,Z_3 unit quaternions and Y is horizontal, write Y=e^(i phi)J. Indeed the first two masses are u²/2 and t²/2; x⊥y and x⊥z give the related representatives, and the first two y entries are horizontal because corresponding x entries positive. Row orthogonality y⊥z gives Y_3 conj(Z_3)=−Y conj(Z), or equivalently
  Z_3=−Z conj(Y) Y_3.

For each prior label i, define
  C_i=Re(omega^(−i) conj(p_i) Z),
  D_i=Re(conj(Y) conj(p_i) Z).
The two orbit cross equations of the first two columns, with A=sqrt(2/3), B=1/sqrt(3), are respectively
   −A tu/sqrt(2) C_i+B u²/2 D_i=0,
   +A tu/sqrt(2) C_i+B t²/2 D_i=0.
Adding gives D_i=0, then C_i=0 because t,u>0. Conversely these imply both earlier column equations, and the third column orbit cross equation too: by the relation for Z_3 and real-part cyclicity, Re(conj(Y_3) conj(p_i) Z_3)=−D_i=0. Its fixed equation also holds automatically with x_3=0 and |y_3|²=1/2. Thus these two real equations for each prior i are the complete residual mass constraints for an exactly-one-boundary fourth.

If the three p_i are projectively distinct, they span the horizontal circle plane span(1,J). The D_i equations then mean Z conj(Y) lies in its real orthogonal complement, so write Z=(alpha i+beta K)Y with real alpha,beta, alpha²+beta²=1, K=iJ. In fact the same holds whenever at least two projective prior phases differ. Direct quaternion multiplication gives, for Y=e^(i phi)J,
  Z=−beta i e^(−i phi) + alpha i e^(i phi) J.
Using p_i=cos(theta_i)+J sin(theta_i), the complex scalar part of conj(p_i)Z is
  −i e^(−i phi)(beta cos(theta_i)+alpha sin(theta_i)).
Thus the C_i=0 equations are exactly
  sin(phi+2 pi i/3)(beta cos(theta_i)+alpha sin(theta_i))=0
(up to an irrelevant overall sign). At most one of the three sine factors vanishes. Hence two distinct prior indices must have auxiliary circle phase directions orthogonal to the same nonzero vector (beta,alpha), which in a real two-plane means their projective phase directions coincide. This is impossible if all three p_i projective directions are distinct.

Conversely suppose exactly two projective phase directions coincide. Choose phi to zero the sine factor of the singleton label, and choose unit (beta,alpha) perpendicular to the common two labels' (cos theta,sin theta) phase direction. Set Y=e^(i phi)J, Z=(alpha i+beta K)Y. By construction every C_i and D_i vanish. For all t,u>0 with t²+u²=1, take any unit Y_3 and set Z_3=−Z conj(Y)Y_3. The displayed three rows are orthonormal (unit norms, exact x-y/x-z cancellation, exact y-z cancellation), hence form an actual quaternionic fourth orthonormal frame at the mass level and all nine prior packet mass equations hold. If all three prior p_i projectively coincide, gauge them to ±1 and simply take Y=J,Z=K, again all C_i,D_i vanish. This realizes every exactly-one-boundary profile ell=(u²/2,t²/2,1/2).

Combining these with the always-realized two-boundary profile gives the stated complete mass-only profile classification. Physical actual fourth frames are excluded because they cannot contain ANY ell=1/2 by #1617; no complex physical lift of a mass-only boundary witness is asserted.

## 6. What is and is not settled

All orthonormal quaternion frames in the normalized repeated-row fixed+swapped prior chart are excluded as actual physical fourths. In particular this no-go covers every possible D profile, including all-distinct and different repeated slots, not simply the same-slot branch. For a full actual common-Kramers fourth, quaternion columns are a full orthonormal quaternion frame, so the proof applies. If a fourth complex basis does not share the common Kramers symmetry, its six rays need not form three orthonormal quaternion packet lines, and the whole-frame row argument is not applicable. The arbitrary-fourth individual-ray mass margins remain valid separately. The unrestricted MUB6 problem and the common-Kramers quartets whose triples have no repeated-row normalized fixed+swapped structure remain open.

Exact supplemental arithmetic independently checks the determinant-two map on rational real orthonormal frames, Fourier scalar obstruction in the cyclotomic field, and literal quaternion mass-only boundary frames for distinct and repeated prior phases. It is not a numerical optimization or a claimed complex physical fourth.

Independent nonauthor mathematical review PASS of §§1–5 and the optional exact mass-only boundary-profile theorem. The reviewer independently derived the shorter signed determinant argument (without DFT) and verified the determinant identity in 341 exact rational frames (2,387 controls). Author exact replay PASS 21,576 assertions, 488 rational frames, 1,464 area checks, 2,928 quaternion Fourier obstruction products, 1,464 rotation determinant pairs, 9 explicit mass-boundary fourth frames and 1,053 literal prior/fourth mass checks. The physical fourth-frame impossibility uses actual #1617 strict upper on each ray and common Kramers symmetry; no arbitrary nonsymmetric fourth, unrelated chart, or unrestricted MUB6 claim.
