# Signed rank33 balanced perpendicular-axis exclusion by the two exact hyperplane moments and binary cubic harmonic invariant

Dec31 cycle. Continues actual all-independent quaternionic MU quartet signed opposite intrinsic spectrum {lambda,-lambda,-lambda}, 0<|lambda|<1. Earlier results leave pure odd intersection1 and imaginary projection rank3 on both sides. Balanced pure odd decomposition (equal squared norms 1/2 in its two actual Cartans) supplies an auxiliary conjugation exchanging them, uniform phased real row g in its real chart, and residual real rotation of the support plane plus one phase on the kernel line n. The earlier aligned theorem excluded physical E parallel g. Here we exclude the entire other endpoint, physical E perpendicular g (g∈L), with every residual degree and phase boundary handled. The genuinely tilted balanced branch remains, as do unequal decomposition norms. No unrestricted MUB6 claim.

## 1. Actual physical chart and literal image basis

Use the independently preceding balanced normalization: in auxiliary real coordinates g,m,n with phased row g, the actual two-Cartan space is spanned by the two odd unit matrices H=i(gm^T−mg^T)/sqrt2, K=i(gn^T−ng^T)/sqrt2, and real even matrices
 R1=[[0,C/sqrt2,S/sqrt2],[C/sqrt2,1,0],[S/sqrt2,0,-1]],
 R2=[[0,S/sqrt2,-C/sqrt2],[S/sqrt2,0,1],[-C/sqrt2,1,0]],
 C²+S²=1.
H is the actual pure odd kernel operator and n its real zero line in L. The complex unitary centralizer of H is support real rotation and a relative phase on n, up to irrelevant global phase. In the perpendicular aligned branch choose physical real axes E,g,n with local m=−E; arbitrary orientation signs are absorbed by the real axes, C,S and phase. The remaining change is D_n(phi), p=cos phi,q=sin phi. As before q≠0 or both odd directions remain physically pure, violating total-odd2 exclusion.

Let s=sqrt(1-lambda²), l=−lambda, t=1/sqrt2. Actual cross pairing T weights real E-L cross by s, imaginary L skew by l, imaginary E-L cross by0, and other real blocks by1. Apply it to the literal phased H,K,R1,R2. H vanishes, and the image U (dimension3) has basis
 A=[[0,0,0],[0,0,q+i l p],[0,q-i l p,0]],
 B=[[1,-s C t,0],[-s C t,0,S t(p-i l q)],[0,S t(p+i l q),-1]],
 Z=[[0,-s S t,-s p],[-s S t,0,-C t(p-i l q)],[-s p,-C t(p+i l q),0]].
A is sqrt2 times the K image; B,Z are the exact real-even images. No nonzero scalar division in defining basis. Their independence follows from actual kernel dimension1. Simultaneous sign reversal of l or q merely changes conjugation/axis convention, and the algebra below treats both signs.

An actual opposite pair implies U is a hyperplane of its actual complement complex two-Cartan space. Thus the prior exact forward fourth-square moment and hyperplane commutator isometry conditions both apply: for basis Gram G, D=det G>0 and K0=Σ adj(G)_ij X_i X_j, Xi=A,B,Z, we have 2tr(4D I/3−K0)²−D²=0. In wedge basis (A∧B,A∧Z,B∧Z), W is the induced wedge Gram and Kc the actual commutator Gram, so W−Kc≥0 and det(W−Kc)=0. The latter follows from exact actual hyperplane commutator spectrum {1,r,1−r} (all endpoint cases previously proved).

## 2. Exact moment reduction and coefficient signs

Write x=C²∈[0,1], y=p²∈[0,1), z=s²∈(0,1), with S²=1−x, q²=1−y,l²=1−z. Literal symbolic products of the above matrices, reducing only those three circle identities, give
 2tr(4D I/3−K0)²−D² = (4/3) D N,
 N = x(y² z³−2 y z−z+2)−4 y² z²+5 y z²−z².           (1)
Since D>0, N=0. The coefficient a(y,z)=y² z³−2 y z−z+2 of x is strictly positive: its z derivative 3y² z²−2y−1≤(y−1)(3y+1)<0, and its value at z=1 is (1−y)²>0. Thus with x≥0, N=0 forces constant term −z²(4y−1)(y−1)≤0, so y≤1/4. This includes x=0,y=1/4; we have not divided by x or y.

## 3. Complete determinant elimination, with positive Bernstein certificate

Let M=W−Kc. Direct calculation after unit identities gives its diagonal entries
 a0=−x y z²−x z+2x−2yz+2z,
 b0=x y z²+x z−2x−2y² z²−y z²+2yz+z,
 d0=−(2x y² z²−4x y z²+4xz−2x−2y² z²+y z²−6yz+z²−3z)/2.
Its offdiag entries are
 M12=−C S (y z²+z−2),
 M13=sqrt2 C p q z(z+8)/2,
 M23=sqrt2 S p q z(2 y z+z+6)/2.
These exact signs are used in the triple offdiag term of the determinant. Let Δ=det M, polynomial in x,y,z (the squared entries and triple product remove signed roots). The exact resultant in x, calculated in the replay by finite polynomial arithmetic directly from these formulas, factors as
 Res_x(N,Δ) =
 −18 y z³ (y−1)(yz−1)² (y z²+z−2) P(y,z),
 P=8y³ z²−2y² z³+2y² z²−16y² z−y z³−11y z²+28y z−8y+z²−3z+2.
Every factor apart from y and P is nonzero for 0≤y≤1/4,0<z<1: y−1<0, yz−1<0 and y z²+z−2≤1/4+1−2<0. There is no lost zero leading coefficient of N (strict positivity proved), and resultant necessity itself is unconditional at common root.

Prove P>0 on this rectangle. Put u=4y∈[0,1], v=1−z∈(0,1). Its degree-(3,3) Bernstein coefficient matrix (rows u index 0..3 and columns v index 0..3) is exactly
 [[0,1/3,1,2],
  [2/3,11/12,10/9,4/3],
  [1,31/24,10/9,2/3],
  [9/8,3/2,1,0]].
The companion replay derives these sixteen rational numbers by monomial-to-Bernstein binomial transform; all are nonnegative. For every v∈(0,1), every one-dimensional degree-three Bernstein basis function of v is positive. For any u∈[0,1], at least one row basis function is positive and every row has positive coefficients, so P strictly positive (including both u endpoints). Hence simultaneous N=0,Δ=0 forces y=0. With y=0, N=(2−z)x−z²=0, giving exactly x=z²/(2−z)∈(0,1) (since z<1). Thus C,S both nonzero, and p=0,q=±1. All phase boundary possibilities accounted.

## 4. Unique unit-bracket supporting plane and actual binary cubic contradiction

At y=0 the commutator difference M is block diagonal, its upper 2x2 block
 [[a,f],[f,b]], a=z(z+2)>0, b=z(1−z)>0, f=C S(2−z),
 with ab=f² by x=z²/(2−z). Its remaining diagonal entry is exactly
 3 z(1−z)(z+2)/(2(2−z))>0.
Consequently kernel M is precisely one line in span(A∧B,A∧Z), represented by A∧V with V=−f B+a Z. By the actual hyperplane commutator spectrum this eigenvalue1 is simple, and its supporting two-plane span(A,V) must be the two individual Cartan intersection lines of the actual complement pair (possibly different coordinates inside that plane). Its cubic must therefore be diagonalizable by an orthogonal basis change to a sum of two pure cubes.

We show this is impossible. Choose q=1 without loss for trace invariants (q=−1 negates A and conjugates B,Z's imaginary cross entries, leaving following necessary polynomial unchanged up to an overall nonzero sign). Then the literal A is real cross(g,n), B has real diagonal E1,n−1, real E-g cross and purely imaginary g-n cross, Z has zero diagonal, real E-g cross and purely imaginary g-n cross. Hence A,V orthogonal, tr A³=0 and tr A V²=0, because V²'s g-n entry is purely imaginary. Also tr A² V=f≠0 by its n diagonal and zero g diagonal. In normalized A,V coordinates the binary trace cubic is alpha u² v+beta v³, with
 alpha=3 tr(A² V)/(||A||²||V||), beta=tr(V³)/||V||³, alpha≠0.
A necessary condition for such a binary cubic to become a sum of two pure cubes by orthogonal basis change is alpha=3 beta. Proof: on unit circle, its first-harmonic magnitude is |alpha+3 beta|/4 and third-harmonic magnitude |alpha−beta|/4 (use sine triple-angle). For a diagonal cubic gamma x³+delta y³, their magnitudes are 3 sqrt(gamma²+delta²)/4 and sqrt(gamma²+delta²)/4. Orthogonal coordinate change (rotation or reflection) preserves both magnitudes. Thus 9(alpha−beta)²=(alpha+3beta)², i.e. alpha=0 or alpha=3beta. The first is excluded. Consequently actual pair would require
 tr(A² V)||V||²−||A||² tr(V³)=0.
Literal exact calculation and reduction using x=z²/(2−z), C²+S²=1,l²+s²=1 gives
 tr(A² V)||V||²−||A||² tr(V³)
 = −12 C S s^6 (s−1)(s+1)(s²+2),
 which is nonzero because C S≠0 and 0<s<1. Contradiction. The replay verifies this exact expression via multiplication and polynomial remainder, with 2−z>0 denominator already established.

This excludes every balanced subchart with physical E perpendicular to the auxiliary uniform phased axis g. Combined with prior parallel-aligned theorem, neither endpoint alignment is possible. The oblique support orientation remains genuinely open; no inference that all balanced decompositions are excluded.
