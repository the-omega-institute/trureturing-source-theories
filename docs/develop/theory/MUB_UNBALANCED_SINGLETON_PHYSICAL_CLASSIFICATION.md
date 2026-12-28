# Complete single-support unbalanced common-Kramers physical triple classification

<a id="generic-v1"></a>

## Scope

Canonical actual quaternion frame model A=I3, B=F3, C=D_U F3, U_i=alpha_i+beta_i J unit, F3(i,j)=omega^(ij)/sqrt(3), omega primitive cubic root. Genuine physical orientation n=r I r* of each individual pair of complex rays is carried under right frame-gauge changes; actual physical gate on normalized quaternion overlap g is n_left dot R_g n_right=0 (actual KramersBlochDeterminant supplier blob 52647b23aa8cebf38869936ca1bbccb68e02e0b9). The previous exact mass domain and balanced Fourier feasibility are #1522/#4122. We classify here the entire positive-spectrum single-support branch: one complex component of U has exactly one nonzero row, the other has positive spectral mass. The result contradicts an all-unbalanced-central-chart no-go: actual three MUBs exist in this unequal spectral class, and the class has a precise continuous projective conic. No fourth basis, new general three-MUB existence, or unrestricted MUB6 resolution is asserted.

## 1. Exact normalization preserving the physical model

Assume first alpha supported at a singleton. Cyclic common row permutation moves it to i=0: F3 rows shifted cyclically differ only by a diagonal complex right column phase, with the A row permutation/reset tracked. Since U1,U2 unit, beta1,beta2 unit. Scalar beta Fourier profile flat implies its cyclic autocorrelation zero. beta0 cannot be zero, because then exactly one nonzero term remains. Write beta1=e^(i phi), beta2=e^(-i phi) after removing a global phase, beta0=r e^(i psi), r>0. The autocorrelation gives
 e^(2i phi)+2r cos(psi)e^(-i phi)=0.
Thus e^(3i phi) real and beta1/beta2=e^(2i phi) is a cubic root. Multiply each row U_i by a left complex factor omega^(s i) to make beta1=beta2 (choose s mod3); this is common left diagonal unitary of all frames, A restored by right inverse each row, B restored by a cyclic Fourier column permutation, and C becomes the corresponding modified U without altering any physical ray inner product. Independent constant component phases can be removed by left/right constant complex unit factors l,r0 since l U r0 multiplies alpha by l r0 and beta by l conj(r0); any desired pair of phases has a solution by complex square root. Common left lI restores A,B by right conj(l), C right r0 commutes F3; all actual orientations transported by inverse right-frame rotation. Set beta1=beta2=1 and alpha0 positive real. Then beta autocorrelation gives 1+2 Re(beta0)=0, and unit rows give precisely
 U1=U2=J, U0=A+B J, A>0, B=-1/2+I t, A²=3/4-t², |t|<sqrt(3)/2.
Conversely all such rows are unit with both scalar Fourier profiles flat, the alpha singleton automatically, and beta by zero autocorrelation. The spectral masses are a=A²/3, b=1-a. Hence this is the full normalized abstract singleton chart. If beta is the singleton instead, right multiplication of every C column quaternion frame by J followed by Fourier column reversal gives D_(U J)F3, since F3 J=J conjugate(F3). It changes alpha,beta into -beta,alpha with actual orientations transported by the inverse J rotation. Thus both singleton possibilities are exactly covered; no physical complex rays are mixed in this bookkeeping.

## 2. All actual gates force the two non-singleton rows A1,A2 axial

Normalized overlap g_(p,j)=sqrt(3)(F3* D_U F3)_(p,j) equals g0 if p+j=0 mod3, g1 otherwise, with
 g0=(A+(B+2)J)/sqrt(3), g1=(A+(B-1)J)/sqrt(3).
Both unit, with component masses a,b as above. Reindex C columns temporarily by j=-p. The AB gate requires B_p perpendicular to V_(p,i)=R_(omega^(-ip)) A_i. AC at i=1,2 requires C_(-p) perpendicular to R_(omega^(ip)) R_J A_i = R_J V_(p,i), because U_i*= -J and conjugation by J reverses complex rotations. If V_(p,1),V_(p,2) independent, then each pair of orthogonalities forces C_(-p) line R_J B_p. The diagonal BC gate would then require B_p dot R_(g0 J) B_p=0 up to a nonzero sign. But Re(g0 J)=-Re(B+2)/sqrt(3)=-sqrt(3)/2, so for every unit imaginary n,
 n dot R_(g0 J)n = (2 Re(g0 J)^2-1)+2(n dot Im(g0 J))² >=1/2>0.
Therefore for every p the two V directions are collinear. At p=0, A1 and A2 same line. At p=1, that line fixed by conjugation by omega (rotation of order three). The only real invariant line of a nontrivial order-three rotation is its axis I: restriction on a real invariant line would be a real scalar ±1 of cube1, hence +1. Consequently A1,A2 axial I, independently of the actual ray signs. AB and AC at these rows force every B_p and C_j transverse to I (since R_J I=-I). The only remaining AB and AC gates are those at row0.

## 3. Unbalanced singleton parameter rigidity: t=0

At row0 let A0'=R_(U0*) A0. All transverse B_p perpendicular to A0, all transverse C_j perpendicular to A0'. If A0 is not axial, its transverse projection defines a unique orthogonal transverse line, so all B_p share one line b. If A0' not axial, all C_j share one line c. At least one of these is true: if A0 and A0' were both axial then R_U0 I axial, implying a pure quaternion component in U0. But A>0 and B has real part -1/2, so both nonzero. Thus at least one of the two families is common-line. For every counterpart in the other family, the BC gates against all three members of the common-line family include both g0 and g1, because exactly one of p+j=0 and two of p+j!=0 occur at fixed other index. We may consequently take a single pair of nonzero transverse directions b,c satisfying both gates.

Write the directions as bJ,cJ for complex b,c. For quaternion q=alpha+beta J with real alpha the transverse part of R_q(cJ) is (alpha² c+beta² conj(c))J, by direct quaternion multiplication. Accordingly the difference of the two transverse maps here is
 ((B+2)^2-(B-1)^2) conj(c)/3 = (2B+1) conj(c)=2I t conj(c).
If t!=0, subtracting the two BC gates gives Re(conj(b) I conj(c))=0, so b is a nonzero real scalar multiple of conj(c). Substitute in the g1 gate, cancel that real scalar:
 A² Re(c²)+Re((B-1)²)|c|² =0.
However Re((B-1)²)=9/4-t²=A²+3/2>A², while |Re(c²)|<=|c|². The left side is >=(3/2)|c|²>0. Contradiction. Therefore t=0, A=sqrt(3)/2, B=-1/2, and exactly a=1/4,b=3/4 (or the swapped values for beta singleton). The row component alpha masses are (3/4,0,0), not constant. This is a physically necessary spectral ratio for the entire branch, not a prior assumption.

## 4. Complete continuous physical classification and converse

At t=0, U0=(sqrt(3)-J)/2 and g0=(1+sqrt(3)J)/2, g1=(1-sqrt(3)J)/2. Both g maps on the transverse plane have the same compression: J -> J, K -> -K/2 under transverse projection. Use a nonzero projective representative A0=(tau,x,y) in (I,J,K), normalized only at the end. Its rotated counterpart A0'=R_(U0*) A0 has transverse coordinates (x,y'), y'=(y-sqrt(3)tau)/2; R_(U0*) is rotation by +60 degrees about J (J I=-K). If both transverse projections nonzero, AB and AC force every B_p line -y J+x K, every C_j line -y' J+x K. BC then reduces to
  y y' - x²/2=0, or y²-sqrt(3)tau y=x².              (1)
Conversely (1) with these nonzero directions gives all AB/AC/BC gates exactly: A1,A2 axial, B,C transverse, row0 dot perpendicular by construction, every BC compression as above. If projection of A0 zero, then x=y=0, (1) holds, and A0' transverse nonzero along K. Then C all J, BC forces B all K. If projection of A0' zero, x=y'=0, (1) holds and A0 transverse along K, B all J, BC forces C all K. Both projections cannot vanish (proved above), so these exhaust degeneracies. Conversely each degenerate choice satisfies every physical gate. Independent signs of each of the nine genuine orientations are arbitrary, corresponding to ray-pair swaps; no other solutions modulo tracked frame gauges occur.

Thus the entire singleton branch is feasible exactly at the stated spectral ratio, and all orientations form projective conic (1). Explicit parametrization: for y!=0 set y=1, take arbitrary real x and tau=(1-x²)/sqrt(3); the only remaining point has y=x=0, A0 axial. The conic is genuine continuous actual physical C6 MUB triples, not abstract quaternion flatness alone.

## 5. Literal exact complex witness

Take A0=J+K, A1=A2=I, B_p=-J+K, C_j=-J+2K (the latter proportional to -J/2+K); normalize each orientation. For a transverse projective complex direction zJ, put raw representative r=|z|+(I z)J, norm² 2|z|², with unnormalized R_r I=2|z| zJ. Use
 A representatives r0=sqrt(2)+I(1+I)J, r1=r2=1,
 B representatives sqrt(2)+I(-1+I)J,
 C representatives sqrt(5)+I(-1+2I)J.
Divide each representative by its positive norm. The literal complex bases are Q(D_rA), Q(F3 D_rB), Q(D_U F3 D_rC), with Q(alpha+beta J)=[[alpha,beta],[-conj(beta),conj(alpha)]] in every block. Since Q preserves multiplication and adjoint, these are complex unitaries. The physical gate proof above verifies actual pairwise unbiasedness; the independent exact replay also checks every raw complex Gram and relative entry after positive normalization, 108 Gram and 108 relative entries with normalized squared magnitudes 1/6.

Additional exact replay verifies 50 complete conic profiles (49 rational x and the projective missing point), all 1350 physical AB/AC/BC gates, plus 41 algebraic singleton parameter panels including endpoint controls (205 diagonal positive identities, 123 transverse difference identities). These numerical-free finite checks supplement the continuous analytic classification.

The remainder with neither Fourier component supported on one row remains unresolved in the unequal spectral case. No general common-S or arbitrary quartet theorem follows.

## 追加锚（本行以下为增补区）
