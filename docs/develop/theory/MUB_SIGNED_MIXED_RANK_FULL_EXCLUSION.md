# Complete signed-spectrum mixed rank(2,3) exclusion by a fourth-square moment certificate

Dec31 cycle. Continues signed opposite intrinsic-spectrum chart {lambda,-lambda,-lambda}, 0<|lambda|<1, of an all-independent quaternionic MU quartet. Prior independently reviewed and submitted total-odd2 exclusion leaves both pair spaces as graphs over three-dimensional real images; each actual imaginary projection rank is at least2. Prior rank22 exclusion rules out both rank2. Here we rule out both mixed rank(2,3) orientations by proving that if EITHER side has rank2 then the other must have rank≤2. Thus the only surviving signed-spectrum branch is rank(3,3). No claim full signed spectrum or unrestricted MUB6.

## 1. Physical rank2 normal form and literal complement space

Use canonical signed chart J1=i,J2=lambda diag(1,-1,-1)i+s j, s=sqrt(1-lambda²) in (0,1). E exceptional real axial line, L common real plane. Cross pairing T weights the three-dimensional real block-diagonal part by1, two-dimensional real E-L cross part by s, imaginary skew within L by -lambda, and imaginary cross E-L by0. Let Z=i(l n^T-n l^T)/sqrt2 denote the unit imaginary skew within L in any orthonormal coordinates E,l,n. Sign of Z is irrelevant.

Assume X has imaginary projection rank2. Its pure odd intersection is dimension1 and lies in the imaginary cross E-L kernel N. The independently reviewed rank22 normal form (only requiring one side rank2 at this step) gives orthonormal real axes g,m,n, with n in L the pure odd axial direction, and S_X spanned by its pure odd generator H, two real matrices R,W, and mixed V'+aK. In g,m,n coordinates, t=1/sqrt2,
 R=[[0,t,0],[t,0,1],[0,1,0]],
 W=[[0,0,t],[0,1,0],[t,0,-1]],
 V'=[[1,0,-t],[0,0,0],[-t,0,-1]],
 K=i(gn^T-ng^T)/sqrt2,
 a=6/(u+w) nonzero, u w=-3 with u+w≠0.
Here H axial n vanishes under T. These three real matrices R,W,V' are mutually orthogonal, norm²3; together they span X's real projection. Because both pair spaces are quotient-real graphs, the X graph functional into the sole nonkernel imaginary Z direction is nonzero: if it vanished the three-dimensional positive-metric real images of X and Y would be mutually orthogonal in real dimension5. In particular T(V'+aK) has nonzero imaginary Z coefficient e (equivalently K's axial m has nonzero E coordinate). Therefore
 P1=T_R R, P2=T_R W, P3=T_R V'+e Z,
where T_R is real cross attenuation by s, are independent Hermitian traceless operators. Independence follows immediately from T_R invertible and R,W,V' independent real projections.

By actual quaternionic MU cross pairing, each P_i is orthogonal to S_Y in the full ordinary complex Hermitian traceless operator inner product, i.e. lies in S_Y^perp. Crucial fact: for any actual complex qutrit MU pair, its pair-space orthocomplement is itself a two-Cartan centered sum of two actual complex MU bases. Proof: normalize first basis to identity and second to standard complex Fourier by row/column phases and labels (every 3x3 flat unitary Fourier equivalent). The two other quadratic Fourier chirp bases in the standard dimension-three MUB quadruple are mutually unbiased to both. Their two centered Cartans are four-dimensional in sum, mutually orthogonal, and orthogonal to the initial four-dimensional pair space, so exhaust its complement. Undo all unitary/column gauges. For any real orthonormal basis of such a centered two-Cartan sum, the sum of its four operator squares equals 4I/3, since each individual traceless diagonal Cartan contributes 2I/3 and orthogonal operator basis changes preserve square sum. Hence this square identity holds for S_Y^perp, independently of Y's projection rank.

## 2. Intrinsic Gram-invariant fourth-square moment

Write G=(tr P_iP_j) real positive definite and D=det G>0. Let Q be a real-unit operator completing the span of P_i to an orthonormal decomposition of S_Y^perp. Choose any real orthonormal basis of span P_i, whose square sum is
 Σ_(i,j) (G^{-1})_ij P_i P_j.
(This follows by a real coefficient matrix of orthonormal basis; its transpose-product is exactly G^{-1}; no assumption of matrix commutativity.) Consequently the Hermitian matrix
 B=4D I/3−Σ_(i,j) adj(G)_ij P_i P_j
equals D Q². Every unit traceless Hermitian 3x3 Q satisfies tr Q⁴=1/2: for its real eigenvalues x+y+z=0, sum squares 1, the exact symmetric polynomial identity x⁴+y⁴+z⁴=(x²+y²+z²)²/2 follows by substituting z=−x−y. Thus
    2 tr B²−D²=0.                                      (1)
This is a necessary scalar polynomial condition on the known physical images, involving no choice of Q or unknown Y data.

## 3. Exact factorization excludes tilted g

Since n lies in L, choose physical real coordinates E,l,n and in-plane rotation so g=(c,z,0),m=(-z,c,0),n=(0,0,1), c²+z²=1. Signs of the exceptional and l axes can be chosen consistently; changing the orientation convention for imaginary L mode simply changes e sign. In these coordinates form R,W,V' by conjugating the explicit matrices above by rotation O=[[c,-z,0],[z,c,0],[0,0,1]]; form P_i by multiplying real E-l and E-n cross slots by s, and adding eZ to third. In this convention e is a real independent nonzero coefficient, and Z has entries Z_ln=i/sqrt2,Z_nl=−i/sqrt2.

The companion replay computes the actual Gram, adjugate, and B entrywise, reducing only modulo z²+c²−1, and verifies exactly the identity
 2tr B²−D² = − c² e² D L /3,
 L=16 c⁴(s⁴+s²−2)−24 c² s⁴+24 c² s²+9s⁴−36s².
Equivalently the independent symbolic identity is checked as the vanishing polynomial remainder of 3(2tr B²−D²)+c² e² D L under z²+c²−1. The replay does not assume nonzero c or divide by its value. D strictly positive and e nonzero follow above from actual operator structure. For 0<s²<1, c² in [0,1], the first term of L is nonpositive since s⁴+s²−2<0. The middle sum equals 24c² s²(1−s²)≤24s²(1−s²). Hence L≤−12s²−15s⁴<0. From (1), c=0. Therefore g lies in L and m is parallel E. This conclusion applies even if Y's total imaginary projection rank is3.

## 4. The literal remaining fourth operator is pure odd

Orient physical E,l,n so at c=0 we have z=1, g=l,m=−E; these are signs of axes, not assumptions on the original frames. The actual P_i become
 P1=s [[0,−t,−1],[−t,0,0],[−1,0,0]],
 P2=[[1,0,0],[0,0,t],[0,t,−1]],
 P3=[[0,0,0],[0,1,−t+i e t],[0,−t−i e t,−1]].
Their Gram is diagonal (3s²,3,3+e²). Their orthonormal square sum hence gives exactly
 Q²=4I/3−P1²/(3s²)−P2²/3−P3²/(3+e²)=diag(1/2,1/2,0),
verified directly in the replay (denominators positive). As Q Hermitian, Q²_33=||Q n||²=0 implies Q n=0. Thus it is supported on real coordinate plane E,l. Orthogonality to P2 implies Q_EE=0 because the n row/column is zero. Traceless then gives Q_ll=0. Orthogonality to P1, s>0 and t>0, implies its E-l offdiagonal real part is zero. Therefore this unit Q is a nonzero pure imaginary skew on E-l, lying in S_Y^perp.

For any pure imaginary skew operator Q in S_Y^perp, its ordinary inner products with S_Y depend only on their imaginary parts. Thus its existence implies the imaginary projection of S_Y has orthogonal complement at least one-dimensional in the real dimension-three imaginary subspace, i.e. imag rank≤2. By prior quotient graph structure rank≥2, so Y rank2. This proves rank2 on one side forces rank2 on the other. The preceding independently audited rank22 theorem excludes the latter. Hence neither side can have imaginary projection rank2, completing both mixed rank exclusions.

## 5. Replay and scope

The companion exact SymPy replay verifies the 3x3 physical Gram and adjugate square identity by polynomial remainders modulo only z²+c²−1, the sign-bound expression, the c=0 literal Gram and fourth square. No rounded quantities, numerical search, or external candidate no-go theorem. The use of complete standard qutrit MUB and ordinary centered Cartan square moment is explicit and does not assume a fourth MUB in complex dimension six. Only rank(3,3) remains in the particular signed spectrum; no conclusion on other nonscalar spectra or unrestricted MUB6.
