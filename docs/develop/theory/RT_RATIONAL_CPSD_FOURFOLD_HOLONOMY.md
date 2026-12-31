# Exact fourfold rational CPSD-rank inflation on a triangle with a tail

## Claim and scope

For every integer \(r\ge3\), an explicitly constructed rational nonnegative \(5r\times5r\) matrix \(M_r\) has real symmetric completely positive semidefinite rank exactly \(r\) and rational-restricted symmetric CPSD rank exactly \(4r\). Here rational-restricted means that **each symmetric PSD Gram factor has rational entries**. This is a family-specific exact rank separation, not a universal upper bound, not a statement about asymmetric PSD rank, and not an additional open-problem KPI.

This strengthens the repo's exact rank-doubling family in trureturing-source-theories `docs/develop/theory/RT_RATIONAL_PSD_RANK_THREE_AND_CPSD_DOUBLING.md`, protected source dev 9d52fabdb9074922a6b7f486287ff598956b9e67, blob efec352313dfd63574983c2b75ae193ffdaca979, PR #2079. The sharp minimum asymmetric real PSD-rank of rational-field separation (PR #2084) is a separate result; the present symmetric rank gap is not re-counted. Protected native dev checked at ce538cd999ce5050310af721058e7e4b658c0219. Organization PR searches for rational/CPSD/rank and fourfold/rational/CPSD found the cited doubling and prior unrelated complex Clifford constructions, no matching fourfold family. Public searches for rational CPSD rank, rational-restricted symmetric PSD Gram factorizations and number-field lower bounds found Gouveia–Fawzi–Robinson arXiv:1404.4864 (asymmetric PSD rank separation), Prakash–Sikora–Varvitsiotis–Wei arXiv:1604.07199 (CPSD rank definitions/general rank constructions), Gribling–de Laat–Laurent doi:10.1007/s10208-018-09410-y (tracial rank hierarchies), and rational ordinary CP factorization literature, not this specific field-sensitive rank ratio. These are bounded searches, not a global priority certification; no new public open problem is claimed.

## 1. Literal real rank-one Gram

Use standard orthonormal vectors \(e_1,\ldots,e_r\in\mathbb R^r\), and let the connected simple graph have triangle edges \((1,2),(2,3),(1,3)\) and tail edges \((3,4),\ldots,(r-1,r)\). This graph has exactly \(r\) edges. Label each edge \(i<j\) with \(a=1/4\) on the special edge \((1,3)\), \(a=1/5\) on all other edges; put \(b=\sqrt{a(1-a)}\). Include the \(r\) coordinate unit vectors and four rays on each edge:

\[
u_\pm=\sqrt a\,e_i\pm\sqrt{1-a}\,e_j,
\qquad
v_\pm=\sqrt{1-a}\,e_i\mp\sqrt a\,e_j .
\]

For every label \(w\), set \(A_w=ww^T\). Define \(M_r(w,z)=\operatorname{tr}(A_wA_z)=(w^Tz)^2\). In the two coordinate slots of an edge the projectors of \(u_\pm\) have diagonal \((a,1-a)\) and off-diagonal \(\pm b\), and those of \(v_\pm\) have diagonal \((1-a,a)\) and off-diagonal \(\mp b\). Distinct edges in a simple graph overlap in at most one vertex; hence their projector trace product is the product of the corresponding diagonal entries (or zero), which is rational. For labels on a single edge, the off-diagonal trace contribution is \(0\) or \(\pm2b^2\), rational. Axis entries are likewise rational. Thus the literal matrix is rational and entrywise nonnegative. The displayed factors furnish CPSD rank at most \(r\). The coordinate labels form an \(r\times r\) identity Gram corner, so in any PSD factorization their factors are pairwise orthogonal in trace and nonzero. For PSD matrices trace orthogonality implies product zero: if \(X,Y\succeq0\) then \(\operatorname{tr}(XY)=\|X^{1/2}Y^{1/2}\|_F^2\), so zero forces \(XY=YX=0\). Consequently the axis ranges are orthogonal and require ambient dimension at least \(r\). Real CPSD rank is exactly \(r\).

## 2. Forced edge transport in any rational factorization

Suppose rational symmetric PSD matrices \(E_i,U_\pm,V_\pm\) in an arbitrary ambient dimension give the same literal Gram. A linear identity among the model projectors is preserved by their Gram representation: the squared Frobenius norm of the corresponding linear combination is zero by the Gram identity. In particular, on each edge,

\[
U_\pm+V_\pm=E_i+E_j,\qquad
U_++U_-=2aE_i+2(1-a)E_j,
\qquad U_\pm V_\pm=0.
\]

The last equation follows from trace orthogonality and PSD. Similarly all distinct \(E_i,E_j\) have product zero and \(\operatorname{tr}(E_i^2)=1\). Let \(W_i=\operatorname{im} E_i\), a nonzero rational subspace, and \(W=\bigoplus_i W_i\); define \(S=\sum_i E_i\). Every factor is supported on \(W\): on each edge \(0\preceq U_\pm,V_\pm\preceq E_i+E_j\), implying its range lies in \(W_i\oplus W_j\). Here PSD domination implies kernel inclusion by quadratic form zero and PSD. Work on \(W\), where \(S\) is invertible and positive definite. All calculations use rational linear maps on rational subspaces, not a rational orthonormal basis: choose any rational basis of each \(W_i\); the restricted inner product has a rational positive definite Gram matrix and adjoints are rational. The orthogonal projections \(P_i\) onto \(W_i\) are rational, and \(E_i=SP_i\). Products and inverse on the rational support are rational.

Because \(U_\pm V_\pm=0\), each commutes with their sum \(E_i+E_j\), hence with \(S\) as an operator supported on the pair. Consequently \(P_\pm=S^{-1}U_\pm\) are self-adjoint idempotents: restricted to the pair, \(U_\pm^2=U_\pm S\), and \(S^{-1}\) commutes with \(U_\pm\). Write

\[
D=aP_i+(1-a)P_j,\qquad R=(P_+-P_-)/2,
\qquad P_\pm=D\pm R.
\]

Both \(P_\pm^2=P_\pm\) imply

\[
R^2=D-D^2=b^2(P_i+P_j),\qquad DR+RD=R.
\]

Also \(R=R^*\), \(RS=SR\). The diagonal \(ii\) block of the second identity gives \((2a-1)R_{ii}=0\); the \(jj\) block similarly vanishes since \(a\ne1/2\). Outside the pair \(R=0\). Thus its off-diagonal block \(B_{ji}:W_i\to W_j\), with rational adjoint \(B_{ji}^*:W_j\to W_i\), satisfies

\[
B_{ji}^*B_{ji}=b^2I_{W_i},\qquad B_{ji}B_{ji}^*=b^2I_{W_j},\qquad
B_{ji}S_i=S_jB_{ji},
\]

where \(S_i=S|_{W_i}\). Each \(B_{ji}\) is an isomorphism, so connectedness implies all dimensions equal the same integer \(d>0\). On ordinary edges \(L_{ji}=(5/2)B_{ji}\) is a rational isometry (and either reverse direction may be chosen as its adjoint). On the special edge \(L_{ji}=4B_{ji}\) is a rational similarity with \(L_{ji}^*L_{ji}=3I\). Compose the similarity along any consistently oriented triangle cycle starting at 1, with the two ordinary isometries, to obtain a rational endomorphism \(T:W_1\to W_1\):

\[
T^*T=3I, \qquad TS_1=S_1T.
\]

Taking determinants in the same rational basis on \(W_1\), \(\det(T^*)=\det(T)\), since the metric Gram conjugates the transpose. Hence \((\det T)^2=3^d\), forcing \(d\) even by the parity of the 3-adic valuation of a rational square. We now exclude the only positive even value below 4.

## 3. Exclude fiber dimension two

Suppose \(d=2\), and note \(S_1\) is rational self-adjoint positive definite with \(\operatorname{tr} S_1^2=\operatorname{tr}E_1^2=1\).

* If its two eigenvalues coincide, diagonalizability by self-adjointness implies \(S_1=\lambda I\), with rational \(\lambda\). Then \(2\lambda^2=1\), impossible by parity of the 2-adic valuation.
* If the distinct eigenvalues are rational, their rational eigenspaces are lines. The rational commuting operator \(T\) preserves each line. On a nonzero rational eigenvector it acts by a rational scalar \(t\), and from \(T^*T=3I\) and positive definite norm follows \(t^2=3\), impossible.
* Otherwise the characteristic polynomial of \(S_1\) is irreducible quadratic over \(\mathbb Q\). The commutant of \(S_1\) among rational endomorphisms is the span of \(I,S_1\): any nonzero rational vector and its image under \(S_1\) form a rational basis, and a commuting map is determined by the image of this vector. Thus \(T\) is a rational linear polynomial in \(S_1\), hence self-adjoint in the **inherited rational metric**. It follows that \(T^2=3I\). Its minimal polynomial is the irreducible \(X^2-3\) (a rational scalar solution is impossible), hence \(\operatorname{tr}T=0\). By the same commutant argument for \(T\), \(S_1=\alpha I+\beta T\) for rational \(\alpha,\beta\). Its squared trace norm then requires
\[
1=\operatorname{tr}S_1^2=2(\alpha^2+3\beta^2).
\]
This conic has no rational point. Writing \(\alpha=x/z,\beta=y/z\) with primitive integers \((x,y,z)\), \(z\ne0\), gives \(z^2=2x^2+6y^2\). Modulo 3, only \(x\equiv z\equiv0\) is possible (2 is nonsquare mod 3); substitute and divide by 3 to get \(3z'^2=6x'^2+2y^2\), so \(y\equiv0\pmod3\) also, contradicting primitivity.

All cases contradict \(d=2\). Therefore \(d\ge4\), whence every rational symmetric PSD Gram factorization has dimension at least \(4r\). The lower proof does not assume Euclidean orthonormal coordinates on a rational support.

## 4. Exact rational representation of dimension four times r

Use \(r\) orthogonal coordinate blocks of dimension four. Set \(E_i=\frac12 I_4\) on block \(i\) and zero elsewhere. For an edge let \(D\) be block diagonal \(aI_4,(1-a)I_4\), \(D'\) the swapped diagonal. Define the symmetric off-diagonal operator \(R\) with lower-left block \(B\) and upper-right \(B^T\), where \(B=(2/5)I_4\) on ordinary edges and \(B=Q/4\) on the special edge. One explicit integer quaternion-multiplication matrix is
\[
Q=\begin{pmatrix}
0&-1&-1&-1\\
1&0&-1&1\\
1&1&0&-1\\
1&-1&1&0
\end{pmatrix},\qquad Q^TQ=QQ^T=3I_4.
\]
Here the quaternion notation is just a way to display the integer identity, not an assumption about field embedding. Consequently \(R^2=b^2 I\) on the pair and \(DR+RD=R\). Define \(P_{u_\pm}=D\pm R\) and \(P_{v_\pm}=D'\mp R\), zero elsewhere. They are symmetric idempotents by these identities, hence PSD; set the rational factors to \(\frac12 P_w\). Their Gram agrees with the literal rank-one Gram entry-by-entry: each diagonal slot is replicated by \(I_4\) and multiplied by \(1/2\); hence trace products carry factor \(4/4=1\). For two labels on the same edge the off-diagonal pair contributes \(\pm2\operatorname{tr}(B^TB)/4=\pm2b^2\), precisely the scalar model. For labels on different edges there are no off-diagonal trace contributions, because the unordered endpoint pairs differ. Axis factors satisfy \(\operatorname{tr}(E_i^2)=1\) and cross terms are as in the diagonal model. Thus all entries match, and there exists a rational symmetric PSD representation in dimension \(4r\).

Combining with the lower bound yields the exact rank ratio \(4\) for every \(r\ge3\). There is no claim of minimum matrix order, that every rational CPSD matrix admits rational factors, or that a fourfold increase universally suffices.

## 5. Independent exact finite controls

Replay uses only integer arithmetic: multiply every projection by 20, so all entries are integral and PSD follows from exact scaled idempotence \(P^2=20P\). The scaled Gram of physical rational factors is \(\operatorname{tr}(P_wP_z)/1600\), independently compared against the scalar real projectors using rational diagonal contributions and same-edge \(b^2\) (scaled by 400). The script also checks the quaternion matrix, all edge relations/transport, and the two modular impossibility steps. Finite controls verify selected dimensions; the analytic proof above establishes all dimensions.