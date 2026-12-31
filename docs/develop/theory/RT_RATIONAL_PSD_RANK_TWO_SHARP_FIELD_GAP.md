# Sharp minimum real PSD rank for a rational-versus-real factorization gap

## Theorem and scope

Every entrywise nonnegative rational matrix M of real (symmetric) PSD rank at most two admits a rational symmetric PSD factorization of the same size. Together with the explicit rational 6 by 6 matrix of real PSD rank three and rational PSD rank greater than three in the companion dossier, the minimum real PSD rank at which the two fields can differ is exactly three. This is about independent row and column PSD factors, not a symmetric CPSD factorization and not rational Cholesky vectors. The 2014 Fawzi–Gouveia–Robinson general field-separation result is credited; this is a sharp low-rank refinement, not another solution of that already-settled general question.

The proof below includes strictly positive matrices, all genuine-zero contact boundary patterns, and ordinary ranks below three. Related primary references: Fawzi et al., arXiv:1407.4095, Prop. 2.8 (ordinary rank two), §2.2 (field separation); Gouveia–Fawzi–Robinson, arXiv:1404.4864, Lemma 2 and Prop. 6 (real PSD rank four example); Kubjas–Robeva–Robinson, arXiv:1512.08766, Thm. 3.6 and Prop. 3.8 (nested-ellipse boundary and uniqueness); recent arXiv:2611.24237 (semialgebraic rank-two description, no occurrence of rational/irrational in the accessible PDF). The proof here does not require their boundary criterion, deriving the stronger alternating-contact dichotomy directly. Bounded exact priority searches found no published full rank-two rationality theorem; the OpenGoat Dec25 public disjunction already has a historical general answer and is not counted again.

## 1. Reduction and genuine zero contacts

Delete zero rows and columns, reinsert zero factors at the end. The zero matrix is immediate. In ordinary rank at most two, the rational nonnegative rank equals ordinary rank: in rank two the rational nonzero columns generate a pointed two-dimensional cone inside the nonnegative orthant. Its two extreme rays can be chosen among the original rational columns; all coefficient pairs are nonnegative and rational by linear independence. Rank one is immediate. Diagonal factors then suffice. Thus suppose ordinary rank is three, the maximum possible in size-two symmetric PSD factors.

Choose a rational rank factorization M_ij=x_i dot y_j, with both families spanning Q^3. For any real size-two PSD factorization X_i,Y_j, both sets span Sym(2,R) because their pairing matrix has rank three. They define dual inverse linear bijections A(x_i)=X_i and B(y_j)=Y_j satisfying Tr(A(x)B(y))=x dot y for all x,y. Indeed linear relations are preserved because pairing with the other spanning family detects zero. All trace pairing coordinates can be expressed over Q in the basis E11,E12+E21,E22, whose metric is diag(1,2,1).

Suppose a zero entry exists (row and column are both nonzero after deletion). Reorder it to (1,1), choose a rational basis so x_1=e1,y_1=e3 in their dual coordinates (extend x_1 to a basis of ker(y_1), then add a third vector with y_1-dot one). The rank-one, mutually orthogonal factors X_1,Y_1 can be normalized by dual invertible real congruences to E11,E22. In this gauge A(x,y,z) has upper-left x+alpha*y+beta*z, off-diagonal gamma*y+delta*z and lower-right z. Invertibility gives gamma!=0. The shear [[1,-delta],[0,1]] preserving both anchors removes delta. Put g=gamma^2>0. Dual pairing fixes
A(x,y,z)=[[x+alpha*y+beta*z,gamma*y],[gamma*y,z]],
B(a,b,c)=[[a,(b-alpha*a)/(2gamma)],[(b-alpha*a)/(2gamma),c-beta*a]].

Every row has z>=0; if z=0 then feasibility forces y=0,x>=0 and these are parameter independent. For z_i>0 put t_i=y_i/z_i,r_i=x_i/z_i; the PSD condition is beta>=g t_i^2-alpha t_i-r_i. Every column has a>=0; if a=0 then b=0,c>=0. For a_j>0 set s_j=b_j/a_j,q_j=c_j/a_j; the PSD condition is beta<=q_j-(s_j-alpha)^2/(4g). The genuine contact and nonzero row/column guarantee both positive-coordinate sets nonempty.

In an existing feasible lift choose a row i maximizing the lower bound (t=t_i,r=r_i), set beta equal to its lower bound, and set h=alpha-2gt so alpha=h+2gt,beta=g t^2-alpha t-r. Every other row k with t_k=t gives the consistent constant r<=r_k. For t_k!=t it gives the affine upper bound g<=L_k(h)=(-h(t-t_k)-r+r_k)/(t-t_k)^2. Every column gives
(h-s_j)^2<=4g C_j, C_j=r+q_j+s_j t=M_{ij}/(z_i a_j)>=0.
If C_j=0 this fixes h=s_j rational; otherwise g>=f_j(h)=(h-s_j)^2/(4C_j). Thus the active chart is exactly g>0 together with all these rational affine upper, quadratic nonnegative lower, and rational equality constraints.

Eliminate g: require L_k(h)>0 for each upper bound and f_j(h)<=L_k(h) for each pair. These are open rational half-lines and closed intervals from rational quadratics with positive leading coefficient, intersected with the rational equalities. If a feasible h interval has more than one point, choose rational h inside. If it is a singleton, it must be rational: a linear equality or a double root is rational, otherwise the singleton is simultaneously a lower endpoint and upper endpoint of two closed nondegenerate quadratic intervals. An irrational common endpoint would force the two rational quadratics to have the same irreducible degree-two factor, hence be positive multiples (same positive leading sign) and so have identical endpoints with the same orientation, contradiction. Open half-lines cannot supply an included singleton endpoint. If the relevant lists are empty, there is no corresponding restriction. At rational h all upper bounds are positive and all lower bounds rational; choose rational g>0 in the feasible interval (or sufficiently large if no upper bounds). Then alpha,beta are rational too.

No square root of g is needed for actual rational factors: use
A'(x,y,z)=[[x+alpha*y+beta*z,y],[y,z/g]],
B'(a,b,c)=[[a,(b-alpha*a)/2],[(b-alpha*a)/2,g(c-beta*a)]].
They have the same trace pairing, and their PSD determinants and diagonal conditions are exactly the scalar inequalities just proved, including zero coordinates. This completes every genuine-zero case. A separate more detailed note and exact irrational-chart replay are retained under Rational PSD rank two in the presence of a genuine zero contact.

## 2. Strictly positive matrices: a quartic contact perturbation dichotomy

Now suppose all M_ij>0. Fix any real size-two PSD factors X_i,Y_j. Their nonzero factors are either positive definite or rank one. For every rank-one row write X_i=u_i u_i^T and mark its projective line [u_i] in RP^1 as a row contact. For every rank-one column write Y_j=v_j v_j^T and mark [v_j^perp] as a column contact, where (a,b)^perp=(-b,a). The two sets of contacts are disjoint: coincident lines give u_i dot v_j=0, hence M_ij=0. Duplicates within one contact type may be discarded.

For a real linear endomorphism T of Sym(2), define the homogeneous binary quartic f_T(u)=(u^perp)^T T(uu^T)u^perp. EVERY homogeneous real degree-four binary form occurs. In coordinates X=[[a,b],[b,c]], the matrix T(X) can independently choose its three entries as arbitrary linear forms in a,b,c. Writing u=(x,y),
f_T(u)=y^2 T(uu^T)_{11}-2xy T(uu^T)_{12}+x^2 T(uu^T)_{22}.
To obtain coefficients k0 x^4+k1 x^3y+k2 x^2 y^2+k3 xy^3+k4 y^4, simply take T(X)_{22}=k0*a+k1*b+k2*c, T(X)_{11}=k3*b+k4*c, T(X)_{12}=0.

Let L_e=I+eT for small positive real e, an invertible linear map. Replace rows by L_e X_i and columns by (L_e^*)^{-1}Y_j, where star denotes adjoint for the Hilbert–Schmidt trace pairing. This preserves every M entry exactly. At a rank-one row, the derivative at e=0 of the determinant is f_T(u_i) by the 2 by 2 cofactor identity adj(uu^T)=u^perp(u^perp)^T. At a rank-one column it is -f_T(v_j^perp), since the derivative of inverse adjoint is -T^*, and
-Tr(adj(Y_j)T^*Y_j)=-Tr(T(v_j^perp(v_j^perp)^T) v_jv_j^T)=-f_T(v_j^perp).
The trace of each nonzero rank-one factor stays positive under sufficiently small perturbation. A strictly positive determinant derivative therefore makes it positive definite for sufficiently small positive e. Factors already positive definite stay so by openness. Finiteness allows one common e.

Read the distinct contacts in cyclic order on the projective circle RP^1. The number of changes of type is even. If it is zero, two, or four, choose one real projective root in each open gap between opposite-colored adjacent contacts. The product of the corresponding real homogeneous linear forms has precisely those simple roots and changes sign across each root. Its even degree makes the sign well-defined on projective lines, and a global sign gives positive at the row contacts and negative at column contacts. Multiply by (x^2+y^2) to a suitable power to obtain degree four (constant sign if one contact type or neither is present). This includes roots in the wraparound gap, since the construction is projective and does not require a common finite slope chart. Realize this quartic by T. The perturbation then makes all factors positive definite. With the rational rank coordinates x_i,y_j from section 1, approximate the real invertible coordinate map A by a rational invertible map sufficiently closely. Its trace-dual inverse B is rational (matrix metric diag(1,2,1)) and varies continuously. All finitely many PD row and column factors remain PD. This is a rational factorization.

Otherwise there are at least six changes of contact type around RP^1. Choosing six contacts from six consecutive alternating runs gives three row and three column contacts in strict cyclic alternating order. We show these six alone guarantee a rational factorization of the ENTIRE M.

## 3. Alternating contacts force square-class rigidity

Label the chosen row lines [u1],[u2],[u3] and column contact lines [z1],[z2],[z3], in cyclic order u1,z1,u2,z2,u3,z3. Choose a cut in the gap before u1 and an orthogonal coordinate rotation putting its direction at infinity. Then all six have finite real slopes in the resulting affine chart, ordered
t1<s1<t2<s2<t3<s3.
Choose the signs of the actual real rank-one factors' generating vectors so that u_i is a positive scalar multiple of (1,t_i) and v_j is a positive scalar multiple of (-s_j,1) (perpendicular to z_j). Such choices do not change their outer products. The real 3 by 3 signed inner-product matrix S_ij=u_i dot v_j has squared entries equal to the corresponding strictly positive rational entries of M. It has rank exactly two: the three pairwise distinct row lines span R^2, as do the three pairwise distinct v_j lines. Its sign pattern is
```
- - -
+ - -
+ + -
```
Thus the six determinant terms, including permutation signs, have five negative and exactly one positive sign (the positive permutation is (2,3,1) in one-based indexing). Since det(S)=0, one positive square root of a positive rational number equals a sum of five positive square roots of positive rational numbers.

Square roots of distinct rational square classes are linearly independent over Q: reduce each to a rational multiple of a square root of a squarefree positive integer. The products of subsets of square roots of the finitely many involved distinct primes form a Q-basis of their multiquadratic field. For completeness the induction on primes uses that if a new sqrt(p) belonged to the earlier field, every earlier prime-sign automorphism acts on it by plus or minus; it would be a simultaneous eigenspace vector and hence a rational multiple of one existing basis monomial, contradicting the prime square classes. Thus each adjunction doubles the degree and supplies all sign automorphisms and the basis. All six determinant term magnitudes must consequently lie in the SAME rational square class (otherwise another class has strictly positive total on the five-term side but zero on the one-term side).

For any two rows and two columns of the selected 3 by 3 matrix, compare the two determinant products fixing the remaining row-column entry and swapping the chosen columns. Since both magnitudes belong to the same square class, their signed ratio is rational. Cancelling the fixed nonzero entry proves that the signed 2 by 2 cross ratio S_ij S_kl / (S_il S_kj) is rational for EVERY such submatrix.

Scale each row by d_i=1/S_i1 and each column by e_j=S_11/S_1j; these real nonzero scales have positive rational squares because the entries of S have rational squares. The resulting matrix S'_ij=S_ij*S_11/(S_i1*S_1j) is rational, and still has rank two.

## 4. Transfer rationality to all row and column factors

Take an ordinary rational rank factorization S'=U' V'^T with rational row vectors u_i',v_j' in Q^2. It is related to the scaled original real rank factorization whose rows are d_i u_i,e_j v_j by a single invertible real linear coordinate change on R^2 and its dual inverse. Explicitly, in column-vector notation there is L in GL(2,R) with u_i'=L(d_i u_i), v_j'=L^{-T}(e_j v_j).

Therefore the rational PSD rank-one matrices u_i'u_i'^T/d_i^2 and v_j'v_j'^T/e_j^2 are precisely the congruence-transformed original selected factors L X_i L^T and L^{-T}Y_j L^{-1}; their denominators are positive rational. Apply the same dual congruence to EVERY original row and column factor of M. This preserves all PSD conditions and all trace products.

The three selected row outer products span Sym(2), as do the three selected column outer products: any three distinct lines in RP^1 give linearly independent degree-two Veronese vectors (a homogeneous real quadratic form vanishing on three distinct projective lines must be zero). Congruence preserves this independence. Hence any transformed row factor is uniquely determined by its three trace pairings with the selected rational column factors, whose values are entries of rational M. This is an invertible rational 3 by 3 linear system in the three entries of the transformed symmetric matrix, so those entries are rational. The same argument with the selected rational row factors rationalizes every column factor. PSD is already preserved by the actual congruence, not deduced from an approximate reconstruction.

Both possibilities exhaust every strictly positive M with real PSD rank two. Combined with the genuine-zero contact proof and ordinary-rank reduction, this establishes equality of rational and real PSD ranks at ranks one and two universally. The 6 by 6 exact rank-three obstruction establishes sharpness. No claim about minimum matrix order, rational symmetric CPSD rank at rank two, or equality at real PSD rank three is made beyond the explicit counterexample.
