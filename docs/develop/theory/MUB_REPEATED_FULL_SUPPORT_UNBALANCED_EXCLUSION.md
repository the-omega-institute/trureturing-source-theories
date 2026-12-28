# Exact continuous full-support repeated-row exclusion and genuinely three-anchor-unbalanced open obstruction

<a id="generic-v1"></a>

## Scope

Use the actual common-fixed-S quaternion frame model A=I3,B=F3,C=D_U F3 with unit rows, F3(i,j)=omega^(ij)/sqrt(3), omega=-1/2+I sqrt(3)/2. Physical ray orientations are genuine unit imaginary quaternion directions, with all gates n_left dot R_g n_right=0 on the normalized quaternion overlaps. Actual KramersBlochDeterminant.actual_bloch_balance_iff supplier blob 52647b23aa8cebf38869936ca1bbccb68e02e0b9. This is the full-support unequal repeated-row slice where the repeated quaternion row itself has equal component masses. We prove actual physical feasibility iff the other row also balances the whole scalar Fourier spectrum. In particular the exclusion includes an explicit abstract triple with all three intrinsic anchor imbalances nonzero, and hence an open relative neighborhood in the admissible abstract chart, not just a single exact point. No claim about all repeated-row triples with unequal component masses on the repeated row, all-anchor-unbalanced triples generally, or arbitrary C6 quartets follows.

## 1. Complete normalization and actual repeated-row collinearity

By row permutation place the equal rows at indices 0,1. With tracked global complex left/right phases (as in #1522), assume the repeated row has both equal component masses and is
 q=(1+J)/sqrt(2).
Flat scalar Fourier profiles imply zero cyclic autocorrelation. Therefore the real part of each component of U2 is minus half of the corresponding component of q. Write
 U0=U1=q, U2=r=(-1/(2sqrt(2))+I A)+(-1/(2sqrt(2))+I B)J,
 A,B real, A²+B²=3/4.
Conversely every such row triple is abstract quaternion Fourier-flat: both scalar cyclic autocorrelations zero, all rows unit. Both scalar components have full row support (each real part nonzero). The scalar Fourier fractions are a=(9/8+A²)/3, b=(9/8+B²)/3 (two repeated masses 1/2 each plus 1/8+A² or B²). Thus unbalanced iff D=8 A²-3=4(A²-B²) is nonzero. We treat every real A,B on the circle.

For any repeated unit quaternion q (not yet assuming its component masses equal), flatness and row units give Re(r q*)=-1/2 in this repeated-row model, because the sum of the two cyclic scalar autocorrelation equations equals 1+2 Re(r q*)=0. At B-C normalized overlap for p=j=0,
 g00=(2q+r)/sqrt(3), Re(g00 q*)=sqrt(3)/2.
The AB and AC gates at i=0,1 yield B0 perpendicular to the corresponding A0,A1 orientations, and C0 perpendicular to R_(q*) A0,R_(q*) A1. If A0,A1 independent, these two pairs of constraints force C0 line R_(q*) B0. The BC gate at p=j=0 would then require B0 dot R_(g00 q*) B0=0 up to sign. For any unit imaginary n and unit quaternion h,
 n dot R_h n = 2 Re(h)^2-1+2(n dot Im(h))².
Here this is at least 1/2>0, contradiction. Thus in every actual solution A0,A1 have the same projective line, which may be represented by a common unit n=(x,y,z) in axes (I,J,K), x²+y²+z²=1; flipping one genuine ray-pair sign is immaterial to all gates. In the chosen q balanced-component slice, n'=R_(q*)n=(-z,y,x).

## 2. Exact four BC gates depend only on this common line

For p=1,2 define b_p=n cross R_(omega^(-p)) n; similarly c_j=n' cross R_(omega^(-j)) n' for j=1,2. These are the cross-normal vectors from the AB/AC gates at the two repeated rows, irrespective of A2. If nonzero, any actual B_p or C_j respectively is a nonzero real multiple of that vector. If either zero, the cross-normal dot equation is automatically zero. Consequently in every actual solution all four polynomial equations
 L_(p,j)=b_p dot R_(g_(p,j)) c_j=0, p,j in {1,2}
are necessary, including every degeneracy. No assumption that these equations are sufficient is made.

Put alpha_plus=(sqrt(3)/(2sqrt(2)))+I A/sqrt(3), alpha_minus=-(sqrt(3)/(2sqrt(2)))+I A/sqrt(3), and beta_plus,beta_minus identically with B replacing A. Direct scalar DFT of (q,q,r) gives normalized quaternion overlap
 g_(p,j)=(alpha_plus if j=p else omega^(2(j-p)) alpha_minus)
       +(beta_plus if p+j=0 else omega^(-2(p+j)) beta_minus)J.
All unit, as already shown by Fourier flatness. Quaternion rotations are computed by R_h(v)=(a_h²-|w_h|²)v+2w_h(w_h dot v)+2a_h(w_h cross v), h=a_h+w_h. With these literal expressions, expanding yields the following exact quartic combinations (the replay verifies all coefficients symbolically modulo A²+B²=3/4):
 L11=L22, L12=L21,
 L11+L12=-(3 sqrt(2)/2)y[A(x-z)(P-p)-B(x+z)(P+p)],
 L12-L11=-(1/8)[D(y² P+5p²)+p(16 A B(x²-z²)+18P-6y²)],
 where P=x²+y²+z² and p=xz. These identities have been obtained without dividing by any orientation coordinate or cross-normal norm. For direct coefficient reproduction the cross normals are given by the above cross products with the explicit order-three rotation; the replay uses symbolic polynomial arithmetic over Q(sqrt(2),sqrt(3),I), reducing B²=3/4-A² at the end, rather than evaluation on approximate numeric points. Set P=1 henceforth.

## 3. The quartic equations force entirely axial degenerate directions if unbalanced

Assume D!=0. From the sum and difference identities,
 y[A(x-z)(1-p)-B(x+z)(1+p)]=0,
 D(y²+5p²)+p[16AB(x²-z²)+18-6y²]=0.
The bracket in the second expression is strictly positive: |16AB|<=6 and |x²-z²|<=1-y², hence bracket >=18-6y²-6(1-y²)=12.

If y!=0 and x=z=0, the second equation is D=0, contradiction. Otherwise s=x²+z²>0, and squaring the first equation gives exactly
 (A²-B²)[s(1+p²)+4p²]=(A²+B²) 2p(s+1+p²).
The bracket left is strictly positive and A²+B²=3/4>0, so p has the same nonzero sign as D. Then the two terms in the second equation have that same strict sign (y²+5p²>0 and bracket>=12), impossible. Thus y=0.

If p!=0 now, divide the second equation by p to require
 5 D p+16AB(x²-z²)+18=0.
But |D|<=3, |p|<=1/2, |16AB|<=6 and |x²-z²|<=1, giving absolute value of the first two terms at most 15/2+6=27/2<18. Impossible. Consequently xz=0 and since P=1, n lies on either the I or the K axis. These are the degenerate cases where some cross normals vanish, which must be handled by the original physical gates rather than by inference from quartic zeros.

## 4. Both degenerate axes contradict actual BC gates

If n is axial I, all B_p must be transverse to I by AB at i=0,1. The transformed repeated direction n'=K up to sign is transverse. Its nontrivial order-three rotations are not collinear, hence C1,C2 must both be axial I by AC at those two repeated rows. Consequently B1, which is nonzero transverse, must be perpendicular to two transverse projections of R_(g11)I and R_(g12)I. For quaternion h=alpha+beta J the transverse coordinate of R_h I is -2I alpha beta. Both factors in every g are nonzero. From the overlap formula, g11 has alpha_plus and omega² beta_minus; g12 has omega² alpha_minus and beta_plus. The two transverse directions are collinear iff the nonzero complex ratio alpha_plus beta_minus/(alpha_minus beta_plus) is real. As alpha_minus=-conj(alpha_plus), beta_minus=-conj(beta_plus), this ratio is z0/conj(z0) for z0=alpha_plus conj(beta_plus). Its real part Re(z0)=3/8+AB/3>=1/4>0, using |AB|<=3/8, and Im(z0)=(A-B)/(2sqrt(2)). Thus z0/conj(z0) real iff Im(z0)=0 (for nonzero z0 with positive real part), i.e. A=B. This contradicts A²!=B². Hence there is no common perpendicular nonzero transverse B1.

If n lies on K, then n' lies on I; now every C_j transverse and B1,B2 axial. Fix C1. It must be perpendicular to the transverse projections of R_(g11*)I and R_(g21*)I. The transverse coordinate of R_(h*) I is 2I conj(alpha) beta. The overlap phases of g11 and g21 give the ratio conj(alpha_plus) beta_minus/(conj(alpha_minus) beta_plus) = conj(z1)/z1 with z1=alpha_plus beta_plus. Here Re(z1)=3/8-AB/3>=1/4, and Im(z1)=(A+B)/(2sqrt(2)). Reality forces A=-B, again contradicting D!=0. Hence C1 cannot be a nonzero transverse common perpendicular.

This completes the exact exclusion of all unbalanced points of the repeated-row balanced-component full-support slice. When D=0, the entire scalar Fourier spectrum balances, so the established #1522 actual physical construction gives a triple for every such U with B,C axes I and A perpendicular to I and R_U I. Thus existence on this exact continuous abstract slice is iff A²=B², including all four real sign choices. This is a complete physical feasibility classification of the slice, not a classification of every orientation choice in the balanced case.

## 5. Genuine all-three-anchor imbalance and open relative exclusion

Choose A=sqrt(3)/2, B=0. Both components have full row support. Direct scalar profile yields a=5/8, b=3/8, so intrinsic mu_A=1/8. Using #1532 exact intrinsic rebase formulas on H and H*, the alternative-anchor row alpha mass vectors are respectively
 (1/2-sqrt(2)/8,1/2+sqrt(2)/4,1/2+sqrt(2)/4),
 (1/2+sqrt(2)/8,1/2-sqrt(2)/4,1/2-sqrt(2)/4).
Their means are 1/2+sqrt(2)/8 and 1/2-sqrt(2)/8. Thus both other anchor invariants equal sqrt(2)/8>0. These values are independently checked using exact quaternion dephasing; not inferred from a numerical example. This point is not in any anchor-rebase of the balanced clock-bearing abstract class and has no physical common-S triple orientation by the proof above, even allowing clockless orientations.

There is an open neighborhood of this point in the full admissible quaternion Fourier-flat row space (relative topology) with no actual physical triple orientation, both components fully supported, all three anchor imbalances nonzero. Proof: the actual nine orientation vectors lie in the compact product of unit spheres (or their projective quotient); physical gates depend continuously on U and these vectors. If arbitrarily nearby admissible U admitted actual orientations, a sequence converging to the point would have an orientation subsequence converging by compactness to an actual orientation at the excluded point, contradicting the proved no-go. Thus physical infeasibility persists on a relative open neighborhood, not merely within the repeated slice. Full-support masses and all three explicit invariant expressions are continuous and strictly positive at the chosen point, so shrink the same neighborhood to retain these conditions. No explicit radius is asserted; this open extension is a compactness theorem, not a finite numerical scan. The general all-anchor-unbalanced region remains unresolved.

## Evidence

Exact symbolic replay verifies coefficient identities of the four quartic gate combinations, the squared sign identity, four degenerate projection phase coefficient formulas, all three intrinsic imbalance values of the literal abstract point and 27 exact flat/dephase entries, and all four balanced endpoint constructive orientations (108 actual physical gates). Continuous full-support no-go and open-neighborhood exclusion rely on the analytic proof above.

## 追加锚（本行以下为增补区）
