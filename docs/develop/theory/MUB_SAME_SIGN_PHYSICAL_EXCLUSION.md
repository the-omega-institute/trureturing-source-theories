# Complete same-projective-sign constant-axial incident pair exclusion

This improves the previous exact same-sign rotor rigidity and the five-/triangle-link results. In a hypothetical actual complex common-Kramers quartet in dimension six, ANY two incident constant-axial physical links must have DISTINCT projective axial sign columns, even if their target-target link is nonconstant and even if the anchor has only two constant incident links. It removes the previous equal-magnitude/opposite-chirp same-sign residual by the actual physical B1-C2 and B2-C1 complex mutual-unbiasedness gates. It does not assume the missing third link constant, and does not settle unrestricted MUB6.

Consequently every constant-axial graph vertex of degree two has at most one low side from the existing distinct-sign no-two-low theorem. In particular, the remaining four-edge triangle-free C4 configuration must now be a DIRECTED four-cycle in the low→high orientation, ruling out all source/sink C4 orientations. The directed C4 itself is not excluded here.

## 1. Actual equal same-sign rotor chart and mass equations

All induced quaternionic triples are independent by #1629. The established same-projective-sign rotor rigidity (actual four-component quaternion rows, unchirped cyclic triangle area on the unit circle) shows that any two incident same-sign constant links have equal squared source axial magnitude k∈(0,1) and opposite quadratic chirps when their global sign representatives are chosen equal. Set t=√k>0, C=√(1−k)>0. Both actual source rotors are the same R, whose positive axial component is t and transverse length C. After the earlier tracked standard Fourier gauge and target cyclic shifts, their common relative source ratios all have form z_i=cos(theta_i)+i sin(theta_i), not z_i J, because signs agree in every packet. Swapping the two targets if necessary, use opposite rotor chirps f_B=i²,f_C=−i², so with omega=(-1+i√3)/2 the literal raw B-C quaternion rows have complex components
 alpha_i=omega^(2 i²)(cos(theta_i)+i t sin(theta_i)),
 beta_i=C sin(theta_i).
These are the previous literal same-sign quaternion component formulas for equal rotors, including the actual left/right chirp multipliers. Both component arrays must be cyclic-autocorrelation zero by quaternion mutual unbiasedness and the established invertible two-index Fourier map.

Write a=cos(theta_0), b=sin(theta_0). For rows1,2 write theta_1=psi+theta, theta_2=psi−theta, and P=cos psi, Q=sin psi, c=cos theta, d=sin theta. The shifted alpha squared masses in rows1/2 differ by independence; because |alpha_i|²=1−(1−k)sin²(theta_i), this implies sin(2psi)sin(2theta)≠0, in particular P,Q,c,d are all nonzero. In the mass-normalized alpha array only minority row0 gets multiplier omega; its real/imag coordinates are p0=(−a−e t b)/2,q0=(e a−t b)/2 for e=√3. Beta is real and unchirped. Exact cyclic closure equations are the imaginary-alpha, real-alpha, and real-beta equations:
 t c=q0 Q+t p0 P,
 (1+k)c²+(k−1)Q²−k+2c(p0 P+t q0 Q)=0,
 Q²−1+c²+2b Q c=0.
The common unit phase stripped from alpha does not change these equations or squared masses.

Define p=P/c,q=Q/c, both nonzero. Then p²+q²=1/c² and real-beta gives p²=1+2bq. Define
 r=t p/(e q), A=e a q/t, B=bq, X=q².
Here r≠0. Dividing imaginary-alpha by c and using definitions yields (1−r)A−(1+3r)B=2. If r=1, then B=−1/2 and p²=0, contradiction. The real-alpha equation divided by c² and the beta equation now give exactly
 3r² X=k(1+2B),
 (1−r)A−(1+3r)B=2,
 1+k−(1+3r²)X+(k−r)A−(3r+k)B=0.        (1)
Also a²+b²=1 yields k A²/3+B²=X.

Let D=9kr³−3kr²+kr−k−6r³. The exact determinant or direct elimination in the three linear equations (1) gives
 D X=k(3k+1)(r−1).
Since k>0 and r≠1, D≠0; no singular linear-system branch is lost. Solving gives
 A=−3(6kr²−kr+k+9r³+r²)/(2D),
 B=(3r−1)(−2kr−k+3r²)/(2D),
 X=k(3k+1)(r−1)/D.
Their exact unit relation reduces to
 k A²/3+B²−X=3(k+3r²)(3k+1)(3r−1)L/(4D²),
 L=4kr²+kr+k+3r³−r².
Because k>0 and D≠0, a genuine solution must have (3r−1)L=0.

## 2. Actual physical two-gate difference (not just quaternion mass)

The complex Fourier transition of the B-C relative quaternion rows above has, up to the common positive Fourier scaling, at target rows j,k the quaternion with complex components
 alpha_{jk}=sum_i alpha_i omega^{i(k−j)}, beta_{jk}=sum_i beta_i omega^{−i(k+j)}.
Their actual physical target Bloch axes are determined by the actual central-star pair slope formula previously proved: at B_j they are (0,C,−t,e t) for j=0 and (0,C,−t,−e t) for j=1,2; at C_k the last sign is opposite. These are positively scaled imaginary quaternions (the physical ray sign is irrelevant to gate zero). For j,k=(1,2) or (2,1) both target axes are therefore the same fixed pair
 n=(0,C,−t,−e t), m=(0,C,−t,+e t).
Both literal complex MU gates n·(g_{jk} m conjugate(g_{jk})) must vanish. Compute their exact difference by direct Hamilton products. Using a,b,P,Q,c,d,t,e and C²+t²=1,e²=3, the difference H12−H21 is 2d times
 6P² c e t³+2P² c e t+3P a e t³+P a e t+9P b t⁴+3P b t²
 +6Q² c e t³−14Q² c e t+15Q a t²−3Q a+3Q b e t³−7Q b e t.
This identity is independently reproducible in the companion exact symbolic replay directly from the above actual Fourier sums, actual target axes, and Hamilton products. Both gates zero imply this expression zero; divide only by nonzero 2d c e t. Substitute P=p c,Q=q c, c²=1/(p²+q²)=k/[X(k+3r²)], p=e r q/t, p a=r A, p b=e r B/t, q a=t A/e, q b=B. The resulting exact equation is
 [(6k+2)3r²+(6k−14)k]/(k+3r²)
 +[(3k+1)r+5k−1]A+[(9k+3)r+3k−7]B=0.
Here X=q²>0 and k+3r²>0. Substituting the just-derived linear solutions gives
 −12 N / [(k+3r²)D]=0,
 where
 N=6k³r²−k³r+k³+18k²r⁴+18k²r³−2k²r²+k²r−k²
     +27kr⁵−3kr⁴−6kr³+9r⁵−3r⁴.
Thus N=0. This uses an ACTUAL physical gate pair of the relative B-C complex bases, whose link itself need not be constant. All denominators canceled are proved nonzero by independence, rotor interior, or (1).

## 3. Complete exact algebraic elimination

If L=0, then the two univariate-in-r polynomials L,N would share the actual finite real root. But their full degree3/5 Sylvester resultant is exactly
 Res_r(L,N)=576 k^5(k−1)^2(3k+1)^2(4k³+5k+5).
Every factor is nonzero for 0<k<1, contradiction. The formula is a complete exact integer-polynomial identity independently replayable; degree drops cannot permit a common root with nonzero full homogeneous resultant. Therefore r=1/3 from the unit relation. At this value
 N=4k(3k−1)(3k+1)/27,
so the only possible interior k is 1/3. The established exact central-star physical pair equivalence at this balanced value is Brierley–Weigert D0, which their credited primary restricted theorem excludes from a hypothetical quartet. Thus no same-projective-sign incident constant pair is possible in the actual common-Kramers quartet.

We make no claim excluding a stand-alone complex MU triple at the balanced value; the credited D0 prior theorem is explicitly quartet-scoped. All nonbalanced same-sign cases, including different rotor magnitudes, are covered by the preceding mass rigidity plus this equal-rotor physical gate difference.

## 4. Consequence for residual C4

Any two incident constant links now have distinct projective signs. Their exact unequal-rotor necessary F_eps condition and no-two-low inequality proved earlier apply at every vertex. The balanced case excluded above makes low→high orientation well-defined. A triangle is already excluded by the previous full physical finite-root certificate; in a four-edge triangle-free C4 each vertex has degree two and cannot have two outgoing low edges. Total outdegree four therefore forces every vertex outdegree one, so it is a directed C4. This removes every acyclic or source/sink four-cycle orientation, irrespective of the other two nonconstant links. Its remaining four low parameters must form a cyclic chain obeying the same signed resultant relation with reciprocal high sides. A directed four-cycle remains open here.
