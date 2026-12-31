# Rational PSD rank three obstruction and exact doubled rational CPSD ranks

## Scope and prior work

For a nonnegative rational matrix M, distinguish its real PSD rank (two independently chosen families of real symmetric positive semidefinite factors whose trace products equal M) from rational-restricted PSD rank (same, but all factor entries rational). Gouveia–Fawzi–Robinson, arXiv:1404.4864, Proposition 6, gave a rational matrix of real PSD rank four whose rational rank exceeds four; their Lemma 2 and Proposition 3 explicitly give the rank-one rational-line and triangular-support tools used below. Shitov's "The complexity of positive semidefinite matrix factorization" extends field separations using higher-dimensional gadgets. The public OpenGoat task og-be5e9653c329, posted 2026-12-25, explicitly asks about rational matrices of real PSD rank at most three (https://opengoat.com/c/pnp/t/be5e9653c329881e7b2c958a66d77eaf5ed52de171dcfa0c421afd28640b085e). Its unqualified first alternative was already answered in 2014; our example specifically refutes the low-rank equality alternative. Targeted searches for the rank-three restriction and exact Gouveia/Fawzi/Robinson variants found no prior rank-three example; this is a bounded priority check, not a guarantee of global first. Omega organization PR searches for rational PSD rank and rank-three returned unrelated Heron and spinor fixtures, and the Laurent rational *completion* result is a different question. The published disjunction was already satisfied by the 2014 result; accordingly this dossier is a structural low-rank refinement, not a new public-open-problem KPI. The symmetric CPSD family below is part of the same refinement. The independent priority audit additionally identified Shitov arXiv:1606.09065, Theorem 7.1 and the following field-separation construction of rank 2k+3, not a fixed rank-three result.

## 1. An integer 6 by 6 matrix of PSD rank three with no rational size-three factorization

Write t=sqrt(2), e1,e2,e3 for standard coordinate vectors in R^3, and
u=(1,1,0), u'=(1,-1,0), v=(0,1,1), v'=(0,1,-1), w=(1,0,t), w'=(t,0,-1).
Use row vectors L=(e1,e2,e3,u,w,v') and column vectors R=(e1,e2,e3,v,u',w'). Set M_ij=(L_i dot R_j)^2:
```
1 0 0 0 1 2
0 1 0 1 1 0
0 0 1 1 0 1
1 1 0 1 0 2
1 0 2 2 1 0
0 1 1 0 1 1
```
All entries are literal integers; the upper PSD factorization is A_i=L_i L_i^T, B_j=R_j R_j^T in dimension three. The principal identity forces PSD rank at least three: for any PSD factors X_i,Y_j of size d for an identity matrix of order three, X_iY_j=0 for i!=j, because zero Hilbert–Schmidt product of PSD matrices forces orthogonal ranges. For each j choose y_j in the range of Y_j with X_j y_j !=0; the three y_j are independent by applying X_i to a linear combination. Thus d>=3.

At d=3 the anchor factors X_i,Y_i for i=1,2,3 all have rank one. Indeed X_i annihilates two independent y_j, leaving rank at most one; the symmetric statement for Y_i follows by exchanging the families. Their positive diagonal traces rule out zero.

The factor X_4 for u annihilates Y_3 and Y_5 (e3 and u'). Their ranges are collectively of dimension at least two: Y_5 is nonzero and annihilated by X_3, whereas Y_3 has positive trace product with X_3. Similarly X_5 for w annihilates Y_2 and Y_6, which are independent in the same sense because X_2 sees Y_2 but not Y_6. Consequently X_4 and X_5 are rank one. Y_4 for v annihilates X_1 and X_6; X_6 is nonzero and annihilated by Y_1, whereas X_1 has positive trace product with Y_1. Thus Y_4 is rank one, as is the anchor Y_1.

Every nonzero rational PSD rank-one matrix is c qq^T for q a rational vector and c a positive rational scalar: choose a nonzero diagonal pivot A_ii and set q=A_{:,i}/A_ii, c=A_ii. Therefore if four rational PSD factors X_a,X_b,Y_c,Y_d are all rank one and their four trace products are positive, the cross ratio
M_ac M_bd / (M_ad M_bc)
is a rational square, since all four rational scalar multipliers cancel and each remaining trace is a rational squared dot product. But rows 4,5 and columns 4,1 of M give [[1,1],[2,1]], whose cross ratio is 1/2, not a square in Q by the parity of its 2-adic valuation. This proves no rational size-three PSD factorization, with no assumptions on factor symmetry, chosen gauge, or rank outside the forced four. The rational PSD rank is finite (diagonal factors of dimension six give an upper bound); we do not claim it equals four or claim impossibility at arbitrary widths. The real PSD rank is exactly three.

## 2. Symmetric companion: exact factor-two gap for every real CPSD rank r>=3

For r=3 use nine vectors e1,e2,e3,u,u',v,v',w,w' and normalize each to unit norm. For r>3 append axes e4,...,er and, for each i=3,...,r-1, the orthonormal pair (e_i+e_{i+1})/sqrt(2),(e_i-e_{i+1})/sqrt(2). Equivalently use r coordinate axes and two rays per edge of the connected graph consisting of triangle 12,23,13 and a path 3--4--...--r, which has exactly r edges. The resulting 3r vectors have nonnegative rational squared Gram G_ij=(v_i dot v_j)^2. Explicitly dots between distinct planes overlap in at most one coordinate, so their squares are rational; within each plane the two unit vectors are orthogonal; axes give single-coordinate squares. This uses exact normalization, not a numerical square root approximation.

The real CPSD rank is r: the outer products realize G in dimension r; the r axis factors are nonzero mutually orthogonal, so no smaller dimension suffices. We next prove the rational-restricted real CPSD rank is exactly 2r, where the factors are entrywise rational real symmetric PSD but need not have nonnegative entries.

Let E_i denote the axis factors of an arbitrary real CPSD factorization of G of dimension d, and U_+,U_- the two factors for an edge ij of the graph. All are Hilbert–Schmidt norm one. Gram relations imply exactly E_i+E_j=U_++U_- (the squared norm of their difference computed from G is zero). Also E_i E_j=0 and U_+ U_-=0 by PSD orthogonality.

Suppose E_i has rank one. Its sole positive eigenvalue is one. Write S=E_i+E_j=U_++U_-. Both U_± commute with S and satisfy U_±^2=SU_±, since their pairwise product is zero. On the eigenspace of S at eigenvalue one, each U_± is a projection. Both overlap with E_i strictly positively (the normalized squared dots of an axis with each mixed ray are positive for every edge). Hence each U_± has eigenvalue one, and Hilbert–Schmidt norm one forces each to be rank one, with no other positive eigenvalue. Their orthogonal sum S has rank two. Since E_i,E_j have orthogonal ranges, E_j has rank one. Connectivity propagates this conclusion to all axes, then all mixed-ray factors have rank one too.

If the factors are rational, this is impossible: the same four rational rank-one factors of u,w,v,e1 have nonsquare cross-ratio 1/2, unchanged under unit normalization of rows and columns. Therefore in any rational-real CPSD factorization every axis factor has rank at least two. The r axis factors have orthogonal ranges, giving d>=2r. No common-support normalization or unproved projection hypothesis is invoked.

For the rational upper bound, set K=[[1,1],[1,-1]], so K^2=2 I2. The map rho:Q(t)->M_2(Q) given by rho(a+b t)=a I2+b K is a ring homomorphism respecting transpose and simultaneously orthogonally diagonalizable over R to its two real embeddings t -> ±sqrt(2). Apply rho entrywise to the actual normalized projectors P_i=v_i v_i^T (their entries are in Q(t), since normalization uses only the rational squared length). The resulting 2r by 2r rational symmetric matrices are PSD: in the common eigenbasis of K they are the direct sum of P_i and its coefficient conjugate, both real rank-one PSD matrices (the normalization lengths are rational and positive). Both conjugate Gram traces equal G_ij because G is rational.

Let W=(2/3)I2+(1/6)K, of eigenvalues s±=2/3±sqrt(2)/6, both positive and satisfying s+^2+s-^2=1. The rational symmetric S=I_r tensor W commutes with every rho(P_i), so F_i=S rho(P_i) is PSD. In the common coefficient eigenbasis its two blocks are exactly s+ P_i and s- P_i^conj. Consequently Tr(F_i F_j)=(s+^2+s-^2)G_ij=G_ij. This is an explicit rational CPSD factorization of dimension 2r and proves exact equality with the lower bound, for every r>=3. The r=3 case gives a 9 by 9 normalized rational matrix of real CPSD rank 3 but rational-restricted real CPSD rank 6. There is no claim about complex-rational factors or unbounded factor width of rational CPSD factorizations.

## Evidence and boundaries

The companion replay uses exact Fraction arithmetic and symbolic Q(sqrt(2)) pairs for all inner products, checks the literal integer 6 by 6 case and actual upper factorization, the support-rank certificates and nonsquare invariant, and explicitly constructs/checks rational 2r by 2r factors and all Gram entries for r=3,...,8. Mathematical PSD positivity for all r follows from the direct sum of positive scalar multiples of outer products proved above, not a numerical eigenvalue check. This is written mathematical proof and exact replay, not native Lean kernel verification. The original general rational PSD-rank field gap was established in 2014 and is not claimed here. The separate rank-two case for asymmetric PSD rank remains unaddressed.
