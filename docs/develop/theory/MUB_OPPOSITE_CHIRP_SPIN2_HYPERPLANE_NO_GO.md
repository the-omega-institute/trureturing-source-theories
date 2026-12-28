# Opposite-chirp spin-2 PSD hyperplane contains no physical zero-energy orientation

Author contribution: exact physical impossibility on the entire specified hyperplane of the nonabelian factorizable opposite-chirp quaternion chart. Uses the independently proved spin-2 magic-angle rigidity in [opposite-chirp spin-2 inertia](MUB_OPPOSITE_CHIRP_SPIN2_INERTIA.md), then closes all actual phase and exceptional-column cases. Source-level mathematical theorem with exact finite controls, not Lean kernel verification. No claim of exclusion away from the hyperplane, arbitrary central quaternion branch, or unrestricted MUB6.

<a id="generic-v1"></a>

## Theorem and scope

Take the actual common-square-minus-one-antiunitary quaternion-frame MUB triple chart, and its nonabelian factorizable opposite-chirp branch in the precise normalization of the independently proved spin-2 inertia theorem (#1505/#4105):
A=I_3, B=F3, C=D_U F3, U_i=q ω^(i²),
where ω=exp(2πI/3), q=√a+√b J with a,b>0, a+b=1. All nine actual physical imaginary orientations are retained, with arbitrary directions; no clock hypothesis. The normalized quaternion links are
g_AB(ip)=ω^(ip), g_AC(ij)=q ω^(i²+ij), g_BC(pj)=ω^(−pj) q' ω^(−p²−j²), q'=I q*=q I.
Physical mutual unbiasedness means all 27 unit quaternion orientation dots vanish, equivalently physical energy E=0.

**The specified spin-2 PSD hyperplane t_B1²+t_B2²=2/3 contains no actual zero-energy orientation assignment anywhere in this continuous interior opposite-chirp factorized branch.** Here t_Bp is the I-axis component of the actual unit B orientation in the above normalized chart. This settles the complete hyperplane physical-feasibility subproblem, rather than merely a spectral matrix constraint. It does not exclude the full opposite-chirp family away from that hyperplane, general central quaternion frames, arbitrary common-antiunitary triples, or unrestricted MUB6.

The proof uses independently proved conditional physical rigidity in #1505: if E=0 on the hyperplane, B1,B2 actual axial squares are each exactly1/3, all three C actual axial squares are exactly1/3, and B0 has axial squared1/3 relative to R_q I. We only need these magic-angle results, not the additional tight-frame equalities.

## 1. Normalize actual signs and the B1/B2-C edge geometry

Use axial/transverse coordinates (t,z) for imaginary quaternion t I+z J, z complex in C(I) identified with the J,K plane. For coordinate calculations scalar complex I is the imaginary unit. R_g denotes unit quaternion conjugation. Conjugation by ω^k rotates the transverse coordinate by ω^(2k) and preserves the axis. Physical orientation signs can be chosen independently (exchange the two actual rays in its pair); and nonzero real scales preserve every zero-dot gate.

By the magic-angle conclusions, choose signs and scale the B1,B2 and all C_j orientations to representatives
B_p=(1,√2 z_p), p=1,2,
C_j=(1,√2 w_j), j=0,1,2,
with z_p,w_j unit complex phases. This is multiplying their unit orientations by ±√3 to make axial coordinate exactly +1. Their norms are √3. Let
η_j=ω^(1+j²) w_j,   v_j=R_{q'}(1,√2 η_j).
The Bp-Cj link for p=1,2 has right conjugation by ω^(−1−j²) multiplying transverse by ω^(1+j²). Its left conjugation by ω^(−pj) rotates transverse by ω^(pj). Thus the actual B-C gates for these two rows are exactly:
v_j perpendicular to b'_{1j}=(1,√2 z_1 ω^(−j)) and b'_{2j}=(1,√2 z_2 ω^j).
Also v_j has norm√3 and its dot with the axis R_{q'} I is +1, since it was rotated from a representative whose axial coordinate is +1. Every sign reference here is to the chosen actual scaled representatives, not to a new mixing of rays.

## 2. Two magic-angle B rows force a cubic phase relation

Choose a unit square root λ of z_1 z_2 and unit u with z_1=λu,z_2=λ conj(u). Then the two transverse phases above are λ u ω^(−j) and λ conj(u ω^(−j)), conjugate around λ. Put x_j=√2 Re(u ω^(−j)). If Im(u ω^(−j))≠0, the two known directions are distinct (same nonzero axis, different transverse coordinates). Their difference lies along transverse direction Iλ. Their common perpendicular line is precisely
l_j=(-x_j, λ)
in axial/transverse notation: dot with either b' is −x_j+√2 Re(conj λ·λ uω^(−j))=0.

Write d=(R_{q'}I)_axial=a−b and h=(R_{q'}I)·(0,λ) (one fixed real number). Since v_j is on this line, has squared norm3 and dot +1 to R_{q'} I, squaring the latter identity gives
3(h−d x_j)²=1+x_j².
Therefore, for every j without a zero imaginary part, x_j is a root of one fixed quadratic polynomial
(3d²−1)x²−6dh x+(3h²−1)=0.
This polynomial cannot vanish identically: coefficient equations would give d²=h²=1/3 and dh=0, impossible.

If none of the three imaginary parts were zero, then their three real parts must be distinct unless some pair of real parts coincides. For distinct j,k, the unit phases uω^(−j),uω^(−k) are different; equal real parts would make them conjugate, yielding u²=ω^(j+k). For the remaining index l, j+k+l≡0 mod3, whence (uω^(−l))²=ω^(j+k−2l)=1, a zero imaginary part. Thus under the supposition without a zero imaginary part the three x_j really are distinct, contradicting the nonzero quadratic. Consequently there is one index j0 with u ω^(−j0)=±1. It is unique, since two distinct powers of ω differ by a nonreal cubic root.

At j0 the two b' directions coincide; define w0=z_1 ω^(−j0)=z_2 ω^j0, a unit phase. For each other j the two b' transverse phases are w0 ω and w0 ω² (possibly swapped). Their unique perpendicular line is the magic-angle vector
n_w=(1,√2 w0),
since dot=1+2 Reω=0 and the two known directions are independent. Thus for both j≠j0, v_j is parallel to n_w. Both v_j and n_w have norm√3, so v_j=±n_w. The dot +1 to R_{q'}I fixes the sign uniquely and identically at both columns (under the assumption a solution exists). Therefore the two v_j are equal and their phases η_j are equal, say η for all j≠j0.

At j0 the two B directions coincide with n_w itself. Hence v_j0 is perpendicular to n_w. If η_j0=η, then v_j0 is the same vector parallel to n_w, impossible. So η_j0≠η.

This covers all duplicate cosine and zero-imaginary degeneracies without dividing by d, h or a trigonometric value.

## 3. B0 fixes the exceptional phase to one primitive cubic shift

The B0 rotated-axis magic-angle condition is (unit n_B0·R_q I)²=1/3. Since q'=qI and R_I I=I, R_q'I=R_q I. Choose the sign and scale of B0 so that its direction after R_{q'}^(-1) is (1,√2 z0) for a unit phase z0. The B0-Cj link is q' ω^(−j²), whose right conjugation rotates the transverse coordinate by ω^(j²) instead of the ω^(1+j²) incorporated into η_j. Its gate is precisely
(1,√2 z0)·(1,√2 ω^(−1) η_j)=0,
so Re(conj(z0) ω^(−1)η_j)=−1/2. A unit complex phase with real part −1/2 is ω or ω². Thus η_j belongs to {z0,z0 ω²}. From the preceding equality for two columns and inequality for the exceptional third, there is a sign σ=±1 with
η_j=η for j≠j0, η_j0=η ω^σ.
This conclusion uses the recovered B0 magic angle, not a clock assumption and not a requirement on B0 axial component relative to I.

## 4. A-C gates force σ=+1 and align all nonexceptional A directions

Let A_i be its nonzero unit actual physical orientation, with no initial restrictions. The normalized A-C link q ω^(i²+ij) transports C_j before q by transverse rotation ω^(2(i²+ij)). As w_j=η_j ω^(−1−j²), the transported C transverse phases in the q-removed frame are exactly
η_j ω^(−1−(j−i)²),
since 2i²+2ij−1−j² ≡ −1−(j−i)² mod3. Hence R_q^(-1) A_i must be perpendicular to the three directions (1,√2 η_j ω^(−1−(j−i)²)), indexed by j.

Choose any i≠j0. At j=i the exponent (relative to η) is −1, at the other nonexceptional column −2, and at j0 it is −2+σ. If σ=−1 these give all three distinct cubic-root phases. Three directions with identical nonzero axial coordinate1 and three distinct transverse points on a nonzero circle span3: the three circle points are affinely independent in their plane. This would leave no nonzero R_q^(-1) A_i. Therefore σ=+1. Now for each i≠j0, the present phases are ηω,ηω² (one repeats), with unique perpendicular line
n_η=(1,√2 η).
Thus A_i is parallel to R_q n_η for every i≠j0. The i=j0 case is not needed to conclude contradiction; it places no extra assumption on A_j0.

## 5. A-B gates contradict the already fixed B-C directions

For the same i≠j0, the B1/B2 directions seen on the A-B edge after conjugating by ω^(ip) are (1,√2 z_1 ω^(−i)) and (1,√2 z_2 ω^i). As z_1 ω^(−j0)=z_2 ω^j0=w0, their two transverse phases are w0ω,w0ω², distinct. Therefore A_i must also be parallel to n_w=(1,√2 w0).

From section 2, for any j≠j0 we also have v_j=R_{q'} n_η parallel to the same n_w. Hence both R_q n_η and R_{q'} n_η are parallel. But q'=q I implies R_{q'}=R_q R_I. R_I acts as (1,√2η)→(1,−√2η): those two real vectors are not parallel, as both their axial and transverse components are nonzero. More quantitatively their cross product has squared norm8. The common rotation R_q preserves nonparallelism. Contradiction.

This argument rules out every physical orientation solution on the specified hyperplane for every a,b>0, including all phase coincidences and both candidate exceptional offsets, without a numerical solver. The hyperplane is an actual condition on the chosen normalized physical B orientations; leaving it is not excluded by this theorem. A putative actual common-S triple in this opposite-chirp branch would consequently have to satisfy t_B1²+t_B2²≠2/3, in addition to all previously proved necessary conditions. No implication for arbitrary central noncommuting branches or unrestricted MUB6 is made.

## 6. Exact replay and evidence

Companion standard-library Q(sqrt2,sqrt3,i) replay checks the impossible quadratic coefficient identity B²=4(A+1)(C+1) (if all three coefficients zero contradiction), all cyclic duplicate-index relations,18 exact exceptional phase/rank cases (i,j0,σ), and83 exact rational unit quaternion/complex phase nonparallel witnesses with cross norm squared8. Actual q'=I q*=qI and R_{q'}I=R_q I checked directly in the exact ring. Author exact EXIT0. All continuous phase/degeneration cases are covered analytically above, not just the finite controls. Independent nonauthor mathematical proof and complete exact replay PASS. Written mathematical proof, not a new kernel-verified theorem.

## 追加锚（本行以下为增补区）
