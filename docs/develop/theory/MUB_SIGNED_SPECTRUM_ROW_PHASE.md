# Exact row-phase and coupled face restrictions inside the signed-spectrum (1,1) kernel chart

Dec30 07:54 SGT. Refines the signed spectrum {lambda,-lambda,-lambda}, 0<|lambda|<1, in an all-independent quaternionic MU quartet. Previous exact kernel theorem leaves k_X=k_Y=1 for the 2D cross imaginary kernel. Here suppose one pair's *total* pure-imaginary skew intersection has dimension at least2, i.e. its rank-six projection contains a nonzero pure skew mode on L in addition to its cross kernel. Then the other pair obeys exact common row-phase forms, a strict phase sine gap, and coupled face invariant equations below. This is necessary in that subcase; the remaining (1,1) chart is NOT excluded. It does not assume constant physical axial links. No full MUB6 claim.

## 1. Pure skew on L forces opposite pair row phases

Use canonical signed chart of the previous theorem: J1=i, J2=lambda D i+s j with D=diag(1,-1,-1), s=sqrt(1-lambda²), exceptional quaternionic line E and plane L. In corresponding two complex charts, the cross pairing map T acts on real symmetric entries with coefficients1 on diagonal blocks and s on E-L cross, on imaginary skew L entries by -lambda, and on imaginary skew E-L cross entries by zero. In real dimension8 its kernel is that last 2D plane.

Suppose S_X has a second odd direction beyond its one-dimensional kernel intersection. Since the imaginary skew space has dimension3, that direction has nonzero L skew coefficient. Cross orthogonality <X,T Y>=0 for every X in S_X and Y in S_Y then forces every Y to have zero L skew coefficient (X's other odd coefficients are in ker T, and lambda nonzero). Thus for each actual pure projector of the Y pair of frames its two L coordinates have relative complex phase real. As in the row-phase lemma, column phases make both L rows real; orthogonality forces the E row one common complex phase. Denote the two Y complex MU bases
 C=D(theta)O, D'=D(psi)P,
 D(theta)=diag(e^(i theta),1,1), O,P real orthogonal.
These are in the Y chart of intrinsic J2. The actual foreign J1 there is lambda D i - s j (up to common complex phase sign of j). The squared exceptional-coordinate weights p_i=O_(E,i)^2, q_i=P_(E,i)^2 are each strictly in (0,1). Indeed E-pure ray is preserved by J1; a ray with E weight0 lies in L with real coordinates, also invariant under the uniform foreign structure -lambda i -s j there. Either would contradict the independent-triple invariant-ray lemma. The entire argument uses actual quaternionic projector matrices, not a putative real realization of complex spin states.

## 2. Exact qutrit complex MU phase constraint

Set phi=psi-theta, u=O^T e_E, v=P^T e_E, so p_i=u_i²,q_i=v_i² and both sum1. The literal relative complex MU matrix U=O^T D(phi) P is unitary flat. It follows
 UU^T = Id + gamma u u^T, U^T U=Id+gamma v v^T,
 gamma=e^(2i phi)-1, G=|gamma|²=4 sin²(phi), Re gamma=-G/2.
Any complex order-three flat unitary is Fourier-equivalent by diagonal phases and row/column permutations (the normalized complex qutrit pair classification used throughout). For such U, the matrix UU^T has
  |(UU^T)_ii| = |(UU^T)_jk| for complementary distinct i,j,k.
Indeed in U=D_a P_a F P_b D_b, the inner F D_b'^2 F^T is a Hankel matrix whose entry depends only on the sum of indices in Z3. The indices 2i and j+k agree mod3 if i,j,k distinct; row permutations preserve this combinatorial fact, and phases preserve moduli. The same also holds for U^T U.

Squaring that identity using the displayed rank-one perturbation gives
 1-G p_i(1-p_i)=G p_j p_k,
 hence 1=4 sin²(phi) sum_(i<j) p_i p_j,
 and likewise 1=4 sin²(phi) sum_(i<j) q_i q_j.          (1)
As both probability triples sum1, this proves exact equality of second moments:
  sum p_i²=sum q_i²=1-1/(2 sin²(phi)).
The universal pair sum <=1/3 gives sin²(phi)>=3/4 without dividing by a possibly vanishing coordinate. Below we strengthen it to strict.

## 3. Foreign-structure compression forces strict phase gap and exact face relations

For a unit C ray, its E squared amplitude p_i has phase theta, and its L components are real. The imaginary quaternion <c_i,J1 c_i> has axial i component lambda(2p_i-1); its j-transverse component has norm s times |(1-p_i)+p_i e^(-2i theta)| (the minus sign of foreign j changes no norm). Thus its exact squared norm is
  |q_comp,i|²=1-4 p_i(1-p_i) K_theta,
  K_theta=lambda²+(1-lambda²)sin²(theta)>0.               (2)
The same holds with weights q_i and K_psi for D'. This compression is in the literal intrinsic J2 chart and is invariant in norm under changing packet representative phase.

If p is uniform, (2) makes every foreign compression norm equal. In the actual opposite-pair quaternionic triple AB,C, the previously proved compression DFT formula gives an identical constant axial part and a beta DFT of v_i=2I conj(alpha_i)beta_i. Equal compression norms force constant beta DFT modulus, hence zero cyclic autocorrelation of v and inner-product orthogonality of the two original zero-mean cyclic product arrays. Their row-leverage identities force all x_i=|alpha_i|² equal if they were distinct, contradicting independence. Thus p cannot be uniform, nor q. More precisely (2) cannot be constant on its three indices: equality of all p_i(1-p_i) with each p_i>0 and sum1 implies all p equal (a distinct complementary pair would leave third weight zero). Consequently by (1)
  sin²(phi)>3/4,
 i.e. phase difference modulo pi lies strictly between pi/3 and 2pi/3. This is an exact necessary gap at every admitted lambda.

For the complementary actual quaternionic triple AB,C let x_i be the actual component profile in AB=I,F normalization, u_i=2x_i-1, and define face quantity
 M_C=2-3 mean(u)^2+mean(u²).
The earlier exact foreign-compression Parseval formula gives sum_i |q_comp,i|²=3 mean(u)^2+1-mean(u²)=3-M_C. Sum (2) and use (1):
  4 K_theta (1-sum p_i²)=M_C,
  M_C=2 K_theta / sin²(phi).                              (3)
Likewise for the actual triple AB,D', its corresponding normalized u profile gives M_D=2 K_psi / sin²(phi). These are actual cross-face coupling equations. The means refer to the fixed opposite pair AB normalization and are not assumed anchor invariant.

## 4. Exact elimination of both row phases to a coupled polynomial condition

Let z=sin²(phi)=1/[2(1-sum p_i²)] in (3/4,1], equal also from q's second moment. Put
 a=(z M_C/2-lambda²)/(1-lambda²), b=(z M_D/2-lambda²)/(1-lambda²).
Equation (3) gives a=sin²(theta), b=sin²(psi), so both lie in [0,1]. The exact phase-difference identity cos(2phi)=cos(2theta)cos(2psi)+sin(2theta)sin(2psi), squared after subtracting the cos product, yields the necessary coupled polynomial
 (a+b-z-2ab)^2 = 4ab(1-a)(1-b).                          (4)
It handles all boundary phase signs without dividing by sin or cos. This is a real necessary angle/profile relation with both auxiliary row phases eliminated; the signs of the sine products would be needed for a sufficient reconstruction. Further, a+b=1-cos(theta+psi)cos(phi), so |a+b-1|<=sqrt(1-z)<1/2. In particular 1/2<a+b<3/2. All terms in (4) are determined from lambda², the actual exceptional-ray second moment, and the two complementary triple compression profiles. One can combine with the independently established intrinsic face-discriminant packet leakage bound 1-|q_comp,i|² >=(5/3)delta_C^(2/3) to get K_theta p_i(1-p_i)>=(5/12)delta_C^(2/3), and similarly D'. These are exact quantitative constraints on all three exceptional-coordinate weights.

No assertion that either pair necessarily has a second pure imaginary skew mode is made. If both projected ranges are graphs over real rank-three spaces, this row-phase subcase need not apply. Nor is (4) asserted sufficient for any physical or quaternionic quartet.

## 5. Exact replay

dec30-mub-signed-spectrum-row-phase-replay.py actual Python/SymPy1.14 stdin EXIT0 verifies the rank-one phase diagonal/offdiagonal identity, symbolic pair-sum strictness, exact foreign quaternion compression polynomial and equality factor for p_i(1-p_i). General MU Fourier-Hankel, rank, and phase relations are analytic as above.
