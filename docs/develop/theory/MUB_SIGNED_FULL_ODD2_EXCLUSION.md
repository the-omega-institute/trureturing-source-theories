# Complete signed-spectrum total odd-two exclusion

Dec31 cycle. In the actual all-independent quaternionic MU quartet signed opposite-spectrum chart normalized Hermitian anticommutator {lambda,-lambda,-lambda} with 0<|lambda|<1, neither complex pair centered-Cartan space can have a two-dimensional total pure-imaginary skew intersection. This eliminates the entire total-odd2 chart, including the previously unresolved oblique graph plane. The preceding product-zero exclusion #1772/4375 rules out product-zero singular odd planes. The graph-type classification is used as actual previous math: such a plane makes ordinary conjugation K exchange the actual bases A,B, and determines their common row-phase form. This proof does not require matching or orthogonal kernel axes. Both remaining quotient-real graph spaces can have rank3; they are not eliminated here. No unrestricted MUB6 assertion.

## 1. Pair-space reduction and graph axis normalization

Use canonical chart J1=i,J2=lambda diag(1,-1,-1)i+s j, s=sqrt(1-lambda²) in (0,1), E the exceptional line and L its real two-plane. The pairing T weights real block-diagonal by1, real E-L cross by s, imaginary skew within L by -lambda, and imaginary E-L cross by0. Each actual pair space S_X,S_Y has dimension4 and meets the two-dimensional cross imaginary kernel N in exactly one dimension by #1743. Distinct actual invariant-ray obstruction: any actual real ray supported wholly in E or L in either chart is invariant under the foreign structure and prohibited in the all-independent quartet. Every actual complex MU pair space is the orthogonal sum of its two centered Cartan subspaces.

Suppose S_X has total odd dimension2. Its odd plane is singular, classified as graph-type or product-zero by earlier exact binary-cubic classification; product-zero is impossible by #1772. Thus ordinary complex conjugation exchanges A,B and preserves S_X. Let g be a real unit axial vector complementary to the odd plane, so every actual projector of A has zero imaginary coefficient along g. The two rows perpendicular to g can be made real by column phases, and the g row is a common phase times one real row by orthogonality. In coordinates adapted to g, A=D_g(theta)O, B=conj A, O real orthogonal. Their flat relative unitary is a rank-one phase perturbation of Id, giving |O_(g,j)|²=1/3 and cos² theta=1/4 exactly (all offdiagonal squares1/3). Consequently the even part of S_X is a dimension-two plane. For any centered real diagonal data d with sum d=0 put H=O diag(d) O^T and P=Re(D_g(theta) H D_g(theta)^*). Then g^T H g=0 by uniformity of g row, g^T P g=0, and ||H g||²=sum d_j²/3. Hence ||P g||²=sum d_j²/12. Also the corresponding A and B Cartan matrices are Frobenius-orthogonal by actual MU, so their average P has ||P||_F²=sum d_j²/2. Injectivity follows, and the resulting two-dimensional image equals the entire even plane of S_X. Thus every P in it obeys the two exact relations
    g^T P g=0,                 ||P g||²=||P||_F²/6.       (1)

Because the S_X odd plane meets N in exactly one line, it has a nonzero L-skew component. Cross orthogonality forces all of S_Y to have zero L-skew component. Thus its total odd intersection equals its one-dimensional kernel N intersection, and real projection has dimension3. Its two actual bases have row-phase form C=D_E(alpha)O_C, D'=D_E(beta)O_D, O_C,O_D real orthogonal. This follows from vanishing imaginary skew between the two L rows, column phases making both rows real, then orthogonality. Their real E row weights are strictly between0 and1 by actual foreign invariant-ray obstruction.

## 2. Unique real intersection, phase boundaries and equal moduli

Let R_C,R_D be the real projections of the two centered Cartan spaces. Each projection is injective. Indeed a nonzero pure imaginary traceless Hermitian 3x3 matrix has three simple eigenvalues (0,+a,-a); in S_Y it must lie in N, and its real zero eigenray lies in L, forbidden for any individual Cartan. Both real images have dimension2 and together span the dimension-three real projection of S_Y. Their intersection is exactly one-dimensional. Choose arbitrary nonzero shared real symmetric traceless matrix R, with actual lifts H_C,H_D in the corresponding individual centered Cartans.

If cos alpha=cos beta=0 then C,D' have identical row phases modulo pi, making their relative unitary real, impossible flat order3. If just one cosine vanishes, R has no E-L cross entry by its construction. The other cosine is nonzero, so the lift in that other Cartan is precisely the real block-diagonal R. Every nonzero real block-diagonal traceless 3x3 symmetric matrix has a simple eigenvalue, and its simple eigenspace necessarily lies in E or L (it cannot mix different invariant blocks for a simple eigenvalue). That ray belongs to the actual basis diagonalizing it, contradicting foreign invariant-ray obstruction. Both cosines are therefore nonzero.

Write R=[[r,v^T],[v,M]], M real symmetric 2x2, tr M=-r. Then
 H_C=[[r,a v^T],[bar a v,M]], H_D=[[r,b v^T],[bar b v,M]],
 a=1+i tan alpha, b=1+i tan beta.
The cross vector v cannot vanish, by the same block-diagonal obstruction. If |a|=|b|, then phases agree modulo pi (impossible flat real), or b=bar a. In the latter case H_D=conj H_C. If H_C has simple spectrum, the actual bases C,D' must be conjugates up to phases/permutation since they diagonalize conjugate Hermitian matrices. Such a MU pair has two-dimensional total odd intersection: conjugation exchanges its orthogonal two Cartans and the subspace of their differences is precisely anti-invariant. But S_Y has total odd dimension1. Contradiction.

If H_C has repeated spectrum, its simple eigenline is conjugated to the simple eigenline of H_D. In the real O_C,O_D bases this means there is a common real line u, with p=|u_E|² in (0,1). Orient and label it as first column of both real bases. Since alpha,beta are opposites modulo pi, absorb real row signs to identify modulo pi representatives. In the relative unitary
 U=O_C^T D_E(beta-alpha) O_D,
 entries from common column u to the other two orthogonal real columns equal (e^{i(beta-alpha)}-1) times the product of the two E components. Flatness therefore forces both complementary E-row weights in O_D equal (1-p)/2, and by reversing row/column roles likewise O_C. A real orthonormal basis of u-perp whose two members have identical squared projection onto E is unique up to signs and permutation: the nonzero projection of E into u-perp bisects its two axes, which are exactly the two projective lines at angles ±pi/4 to that projection. Thus the two real bases coincide as ray sets, and C,D' are again full conjugate bases. This is impossible as before. Consequently |a|²≠|b|².

## 3. Exact shared operator normal form

Actual MU gives tr H_C H_D=0 and tr H_C H_D²=tr H_D H_C²=0 (the square of a Cartan matrix, after subtracting its scalar trace, lies in the same Cartan, and the other Cartan is traceless). Put t=v^Tv>0 and B=r t+v^T Mv. Direct block multiplication yields
 tr H_C H_D=r²+tr M²+2 Re(a bar b)t=0,
 tr H_C H_D²=r³+tr M³+(|b|²+2Re(a bar b))B=0,
 tr H_D H_C²=r³+tr M³+(|a|²+2Re(a bar b))B=0.
Subtracting the last two and using unequal moduli gives B=0 and r³+tr M³=3r det M=0.

If r≠0, det M=0, and tr M=-r gives M eigenvalues -r,0. The identity B=0 forces v orthogonal to its zero eigenspace (since B=r times squared projection there). Both actual H_C,H_D have that zero eigenspace as a kernel ray in L, and their remaining 2x2 block on E and the nonzero M eigenline has determinant -r²-|a|²t<0, so the kernel ray is simple and belongs to both actual bases. This is forbidden (also contradicts MU directly). Thus r=0. If M=0, each H is nonzero pure cross and again has a simple real kernel ray in L; forbidden. So M is a nonzero real traceless symmetric 2x2 matrix. Choose its L coordinates so v=(sqrt(t),0), M=[[0,m],[m,0]], m nonzero, by B=v^TMv=0. Change sign of second L coordinate to make m>0. Set c=sqrt(t)>0. Then
 H_C=[[0,a c,0],[bar a c,0,m],[0,m,0]], and H_D analogously.
Their nonzero eigenvalues are opposite and their simple zero eigenrays are respectively proportional to (m,0,-bar a c),(m,0,-bar b c). Their MU squared inner product is 1/3. The trace-two orthogonality gives Re(a bar b)c²=-m². Define x=c²/m²>0, u=tan alpha, w=tan beta, so u w=-1-1/x. Set A=x(1+u²),B'=x(1+w²). The zero-ray overlap equation becomes
 (AB'-1)/((1+A)(1+B'))=1/3, i.e. 2AB'-A-B'-4=0.
On substituting uw, the last polynomial factors exactly as
 (2x-1)(2x+2+x(u²+w²))=0.
The second factor is strictly positive. Thus x=1/2, c=m/sqrt2, uw=-3.

## 4. Literal opposite real image and weighted X-even plane

Rescale the shared matrices by positive m to make m=1 and c=1/sqrt2. The shared real part is
 R=[[0,1/sqrt2,0],[1/sqrt2,0,1],[0,1,0]].
The real traceless squares of the two lifts are
 W(h)=diag(h,h+1,1)-2(h+1)Id/3 + (E n^T+n E^T)/sqrt2,
 h=|a|²/2 or |b|²/2, in the chosen E,m,n coordinates (the label m here denotes the first L axis, not the positive scalar rescaled away). Because h differs, their difference spans diag(1,1,-2), denoted V. Therefore the full Y real image is span of R,V,W(0): they belong to it, are independent by distinct offdiag slots and diagonals, and dimension3. There is no additional assumption on either Cartan; this is a forced normal form of its real projection.

X even real symmetric traceless matrices must be orthogonal to this span under T_R (weight s on cross E-L, 1 elsewhere). Orthogonality to V means the n diagonal is zero. Writing free entries r,z,y on E diag, E-m and E-n, the other two scalar conditions are m-n=-s z/sqrt2 and r=s sqrt2 y. Thus every X-even matrix has form
 P(y,z)=[[2k y,z,y],[z,-2k y,-k z],[y,-k z,0]], k=s/sqrt2.
The X even plane has dimension2, so it equals this exact two-dimensional family, in particular both P_y=P(1,0) and P_z=P(0,1) occur.

## 5. No possible graph axis

Write g=(f,b,d), f²+b²+d²=1. The two null conditions g^T P_z g=g^T P_y g=0 from (1) are
 b(f-k d)=0, k(f²-b²)+f d=0.
The norm constraint for P_z from (1) is
 ||P_z g||²=(1+k²)/3,
 because ||P_z||_F²=2(1+k²). Also 0<k²<1/2.

If b=0 then f(k f+d)=0. If f=0, |d|=1, ||P_z g||²=k², forcing k²=1/2, excluded. If f≠0, d=-k f, f²=1/(1+k²), so ||P_z g||²=1+k², contradicting target /3. If b≠0, f=k d, and second null equation gives b²=(1+k²)d². Unit norm gives b²=1/2. Thus ||P_z g||²=(1+k²)/2, again not (1+k²)/3. All graph axis options contradict (1).

Therefore total-odd2 is impossible for X (and symmetrically Y). Total odd dimension3 is already impossible because each S meets N in dimension1. Each pair hence has pure imaginary intersection exactly1. This implies its projected range in W+RZ has injective real projection and dimension3: a pure quotient Z would lift to an actual pure imaginary skew direction outside N, impossible. The only remaining signed-spectrum chart is both quotient-real graphs dimension3, with possibly rank2 or rank3 total imaginary projections. The previous eigenmode/rank2 exclusion within that residual remains valid. This is a complete full oblique and pure total-odd plane exclusion, not a resolution of the quotient-real chart or general MUB6.
