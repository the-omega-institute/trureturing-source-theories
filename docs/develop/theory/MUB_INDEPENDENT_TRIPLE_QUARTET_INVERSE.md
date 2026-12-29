# Exact reconstruction of an independent quaternionic MU triple from anchor moments

Dec30 continuation of the independently reviewed anchor-invariant discriminant theorem #1639. Actual protected KramersCommonPhaseAutocorrelation and new KramersTripleVandermonde native core already separately verified; actual MUB source #1629 excludes every repeated/dependent prior quaternionic triple for a full common-Kramers complex fourth. The present theorem is a substantial inverse classification of the remaining independent quaternionic **triple**, and a coupled four-face compatibility condition. It does not assert existence or nonexistence of a fourth quaternionic or complex basis, or resolve unrestricted MUB6.

## 1. Moment data and exact moduli inversion

For the literal symmetric real triple tensor of #1639, with fixed labels (m,b,c), write
 T=Re(A omega^(m-b+c)+B omega^(m-b-c)+C omega^(-m-b+c)+D omega^(-m-b-c)).
The signed intrinsic discriminant is delta_signed=6 sqrt(3) tau, tau=Im(A^3)=Im(D^3)=-Im(B^3)=-Im(C^3); tau!=0 for independent triples. Let x^(i) be the three component-square profile at each anchor i, k_i=2 mean(x^(i))-1, and v_i=sum(x^(i)-mean(x^(i)))^2. The prior norm-minor formula gives
 v_i=6|P_i|^2, 4|P_i|^2=1-2T0+k_i^2,
 T0=|A|^2+|B|^2+|C|^2+|D|^2=(1+k_i^2)/2-v_i/3.
Here P_m=A conj(C)-B conj(D), P_b=-conj(AD-BC), P_c=A conj(B)-C conj(D).
T0 is intrinsic across all three anchor cyclic changes by the actual Fourier coefficient transport.

Thus the five oriented real numerical invariants tau, k_m,k_b,k_c,T0 (equivalently one v_i in place of T0) fix all four squared coefficient magnitudes, exactly by a Hadamard inversion. Put a=|A|^2,b=|B|^2,c=|C|^2,d=|D|^2. The exact cyclic tuples give
 k_m=a+c-b-d, k_b=b+c-a-d, k_c=a+b-c-d.
Consequently
 a=(T0+k_m-k_b+k_c)/4, b=(T0-k_m+k_b+k_c)/4,
 c=(T0+k_m+k_b-k_c)/4, d=(T0-k_m-k_b-k_c)/4.
In an actual independent triple every coefficient cube has nonzero imaginary part and all six real pair sums of the cubes are strictly positive, since every alpha and beta support is full at every anchor. In particular a,b,c,d>0 and a^3,b^3,c^3,d^3>=tau^2.

## 2. The individual cube values are uniquely fixed

Let R_A=Re(A^3), and similarly R_B,R_C,R_D. The magnitudes of these four real parts are sqrt(a^3-tau^2), etc., fixed by the data. The prior exact pair-product identities give
 R_X+R_Y>0 for every distinct X,Y in {A,B,C,D}.
Thus at most one of the four real parts is nonpositive. If one is strictly negative, its magnitude must be strictly smaller than each of the other three positive magnitudes. There is at most one eligible negative real part (the unique strict minimum of the four magnitudes). A zero real part has no sign choice and positivity allows at most one zero.
The exact sum-cube identity of #1639 gives
 R_A+R_B+R_C+R_D=(3T0-1)/2.
Among the all-nonnegative choice and the possible unique negative choice, their sums differ by twice a strictly positive magnitude; hence at most one qualifies. If no choice qualifies, the proposed data are impossible. Therefore for every actual independent triple, all four complex cubes are uniquely reconstructed:
 A^3=R_A+i tau, B^3=R_B-i tau, C^3=R_C-i tau, D^3=R_D+i tau.
No individual cube-root phase has yet been chosen.

## 3. The residual phase is uniquely fixed (including the degenerate case)

Define U=A conj(C), V=B conj(D), P=U-V, X=U conj(V)=AD conj(BC). The four magnitudes are positive, so |U|^2=ac, |V|^2=bd and |X|^2=abcd are strictly positive. Moreover U^3,V^3 and X^3=U^3 conj(V^3) are fixed by the reconstructed individual cubes.

The norm equation fixes the real part:
 Re X=(ac+bd-|P|^2)/2.
The full complex P^3 is also fixed, not only its imaginary part. Write q=(1+k_m)/2=mean(x^(m)). Then
 x_m=q-2Re(P omega^(2m)),
 product(x)=q^3-3q |P|^2-2Re(P^3)=R_A+R_C.
Hence
 Re(P^3)=(q^3-3q|P|^2-R_A-R_C)/2, Im(P^3)=tau.
All terms are now data.

The following exact identity is decisive:
 P^3=U^3-V^3-3 U^3 conj(X)/|U|^2+3 V^3 X/|V|^2.                 (2)
Indeed U^3 conj(X)/|U|^2=U^2 V and V^3 X/|V|^2=UV^2, using U,V nonzero. Substitute X=r+iy with known r. The coefficient of y in (2) is 3i(U^3/|U|^2+V^3/|V|^2). If nonzero, (2) is an injective affine map from the real y-line into the complex plane. This determines y uniquely if any solution exists. In addition one must check the prescribed X^3 and |X|^2; arbitrary real input parameters need not pass.

If the coefficient vanishes, its two terms have equal modulus; since |U^3/|U|^2|=|U|, this gives |U|=|V|>0 and U^3=-V^3. Hence X^3=-|U|^6, and X/|U|^2 is one of -1, exp(i pi/3), exp(-i pi/3). Their real parts are respectively -1,1/2,1/2. The two latter roots cannot occur in an actual independent triple. In that situation (2) gives P^3=U^3(2-6 Re X/|U|^2)=-U^3. But
 Im(U^3)=Im((R_A+i tau)(R_C+i tau))=tau(R_A+R_C),
 so Im(P^3)=tau would imply 1=-(R_A+R_C), contradicting the strictly positive actual alpha product. Therefore the only possible X in the degenerate case is the real value -|U|^2; it is unique, and still subject to the other exact equations. This deals with the only possible two-candidate cosine tie and never divides by a vanishing complex coefficient.

Consequently every actual independent triple's four individual cubes and the complex residual X are uniquely determined by the five oriented real invariants.

## 4. Cyclic relabel quotient and actual quaternionic line equivalence

Each nonzero complex cube has precisely three cube roots. Suppose two quadruples (A,B,C,D) have the same individual cube values and same X. Their four ratios are omega^e_A,...,omega^e_D with exponents in Z3 satisfying
 e_A+e_D-e_B-e_C=0.
This is exactly the image of independent cyclic shifts of the three literal label indices (m,b,c) by (u,v,w):
 (e_A,e_B,e_C,e_D)=(u-v+w,u-v-w,-u-v+w,-u-v-w).
The linear map over F3 has rank3 (e.g. its first three equations determine u,v,w since 2 invertible), and its image lies in that three-dimensional kernel. Thus the fiber consists of one cyclic-relabel orbit of size27. The orientation of ray labels is retained: label reversals would change the signed tau and certain k signs, and are not silently included in this quotient.

Knowing the four coefficients determines all 27 entries of the intrinsic real Bargmann tensor up to those relabels. More is true: it determines the actual quaternionic MU triple up to quaternionic unitary equivalence and right line rephasing. Normalize the two triples to I,F,D_p F. Ray cyclic shifts in this model preserve the form: a row-label shift by u permutes coordinate rows and shifts each Fourier column by the constant right factor omega^(ub) or omega^(uc), while shifts of the F and D_p F column labels by v,w are restored by a common left row modulation omega^(-mv), changing p_m to omega^(-mv) p_m omega^(mw). These are actual quaternionic line transformations, including the obvious permuted p if the rows shift. Hence arrange that their T tensors and coefficient quadruples coincide. Then the two adjacent component-product vectors L_m=conj(alpha_(m+1))*alpha_(m+2) and M_m=conj(beta_(m+1))*beta_(m+2) coincide. The full support gives the x_m from the mean and minor formula; thus both alpha vectors have the same nonzero individual magnitudes and the exact same adjacent conjugate products. Their entrywise ratios are unit phases and the three product equalities force all those phases equal; likewise beta. Write alpha'=eta alpha, beta'=xi beta for unit complex eta,xi. There exist unit complex l,r with lr=eta, l conj(r)=xi; select l^2=eta xi and take r=eta/l. Then p'_m=l p_m r, exactly under the quaternion convention alpha+beta J since J r=conj(r)J. Common left l on every row preserves the standard quaternion lines and F lines (l commutes with every Fourier root); the common right r on p commutes with F and is just right line rephasing of D_p F. Therefore the two actual quaternionic line triples are equivalent. This is not a claim that their arbitrary chosen physical complex lifts are equivalent: those extra orientations remain separate variables.

We have established an injective oriented five-real-invariant classification for existing independent quaternionic MU triples, modulo independent cyclic label shifts and actual allowed quaternionic line equivalence. It is stronger than merely saying the profile shape or Vandermonde is shared. It does not assert that every five-real tuple is realized.

## 5. A finite exact realization criterion, not unrestricted existence

The preceding argument gives a finite necessary and sufficient test for whether proposed five real invariants arise from an independent quaternionic MU triple, as follows.

1. Require tau!=0, compute a,b,c,d via the displayed inverse and ensure all positive with each a_i^3>=tau^2. Determine the unique eligible sign pattern of the real cube parts using all strict pair sums and total real sum. If no such pattern, reject.
2. Compute p2=(1-2T0+k_m^2)/4, require p2>=0; compute Re(P^3), Im(P^3)=tau and Real X as above. Obtain U^3,V^3,X^3 from the four proposed cube values. Enumerate the three complex cube roots of X^3 and retain those satisfying the norm and real part and equation (2), with |U|^2=ac,|V|^2=bd. At most one survives by Section3; if none reject. This finite check can be used even in the zero leading-coefficient case, avoiding division.
3. Enumerate the cube roots of the four coefficients and select one quadruple with AD conj(BC)=X. An elementary phase consistency check suffices; if none reject. Any two such choices are in the one cyclic-shift orbit of Section4. Form L_m=A omega^m+C omega^(-m), M_m=B omega^m+D omega^(-m), P=A conj C-B conj D and x_m=q-2Re(P omega^(2m)). Check 0<x_m<1 at every m and all three exact norm relations |L_m|^2=x_(m+1)x_(m+2), |M_m|^2=(1-x_(m+1))(1-x_(m+2)). Also require products L0 L1 L2=prod x and M0 M1 M2=prod(1-x), as exact real positive values. For existence the checks must hold; they need not be inferred just from the preceding aggregate constraints. Because the checks are permuted by cyclic label shifts, one representative suffices.
4. The checks suffice: choose alpha_0=sqrt(x0)>0, alpha_1=L2/alpha_0, alpha_2=conj(L1)/alpha_0. The norm equations give the three required squared magnitudes. The real cyclic product gives conj(alpha_1)*alpha_2=conj(L1 L2)/x0=L0, so all three adjacent conjugate products are realized. Analogously construct beta from M and 1-x. The Fourier sums of L and M vanish identically, because each is a nonzero-mode sum. Thus p=alpha+beta J has unit entries and both cyclic autocorrelations vanish; the literal quaternionic frames I,F,D_p F are pairwise MU. They have the required anchor data by the tensor formula and exact coefficient transport, and are independent because tau!=0. This reconstructs a genuine quaternionic triple, not a generic scalar array. It makes no assertion concerning complex physical orientations inside quaternion lines or any extension to a further basis.

All steps use exact algebraic operations for algebraic inputs, with at most a constant finite number of phase branches; no effectivity claim is made for arbitrary oracle representations of real numbers. The theorem is a mathematical finite criterion including necessary consistency checks, not a broad existence guarantee.

## 6. Four-face cross-anchor compatibility beyond common row shape

Suppose there were four quaternionic line frames in a common-Kramers complex quartet surviving #1629, hence all four quaternionic triples independent. Index each face t by its three involved bases. For its intrinsic discriminant magnitude delta_t=6 sqrt(3)|tau_t|>0 and coefficient moment T_t, let k_it and v_it be the mean offset and centered squared norm of its component profile at each incident anchor i. These are actual profile means with the tracked positive-orientation gauge from #1639.

The three relative edge profiles at a fixed anchor are affinely proportional in their centered parts with positive scaling. Write their common adjacent spacing ratio rho_i=(x_mid-x_low)/(x_high-x_mid)>0. For any one profile with lower gap a=rho_i b and upper gap b, its centered squared norm is (2/3)(a^2+ab+b^2) by elementary expansion, while delta_t=ab(a+b). Therefore
 v_it = c(rho_i) delta_t^(2/3),
 c(rho)=(2/3)(rho^2+rho+1)/(rho^2(1+rho)^2)^(1/3).
The local norm-minor identity gives k_it^2=2T_t-1+(2/3)v_it, hence
            k_it^2/delta_t^(2/3) = (2T_t-1)/delta_t^(2/3) + (2/3)c(rho_i).     (3)
This is a genuinely global separability constraint for the 4x4 incidence table (missing the four nonincident entries): each normalized squared mean is an anchor-only shape contribution plus a face-only coefficient contribution. In particular for any two anchors i,j and two faces t,u containing both,
 k_it^2/delta_t^(2/3)-k_jt^2/delta_t^(2/3)
 =k_iu^2/delta_u^(2/3)-k_ju^2/delta_u^(2/3).
There are six such anchor-pair rectangle constraints; they have rank five. The incidence graph is K4,4 minus a perfect matching, i.e. a cube graph, with these six rectangles its square faces; their oriented boundaries span the real cycle space of dimension 12-8+1=5 (also independently checked by exact rational row reduction). Equivalently an arbitrary normalized squared-mean table on this graph is additive iff all its five independent cycle sums vanish. Thus once only the local discriminant/affine-shape constraints have been imposed, these are five real linear restrictions on the twelve normalized squared means. They are consequences, not independent additional axioms, if the full anchor-invariant tensor norm identity of #1639 has already been imposed at every face and anchor; the new contribution is the explicit global mean compatibility and its rank. No independent degrees of freedom may be assigned to the squared means at different anchors once face weights and shapes are fixed. This does not determine the signs of k_it, nor prove arbitrary positive face weights and shapes can coexist.

The exact inverse criterion in Sections1-5 now reduces each of the four quaternionic face tensors to one shift-equivalence class if its corresponding five moments are specified and realizable. Equation(3) couples those moments across all four anchors. A quaternionic quartet still requires the four triples' actual frame gauges to coexist, and a common-Kramers complex quartet additionally requires compatible actual physical Bloch orientations. Neither condition is claimed to follow from the separable moment constraints. A no-go for the all-independent quartet remains open; the result removes a continuous phase freedom in the intrinsic face classification and states new necessary cross-face equations for a future proof.

## 7. Exact independent-testable replay

Companion dec30-mub-independent-triple-inverse-replay.js is standalone BigInt arithmetic in the same exact number field Q[t,s,w]/(t^4-3,s^2-2,w^2+w+1). The sign decisions use certified positive rational brackets for t=3^(1/4),s=sqrt(2), checked by exact fourth and square powers. Hosted result: {"status":"PASS","assertions":2417,"actualIndependentTriple":1,"threeAnchors":3,"signPatterns":48,"phaseBranches":243,"phaseOrbitMatches":81,"degenerateControls":128,"rectRank":5,"cycles":96,"variancePanels":144,"signControls":333,"globalGatePanels":81,"globalGateRows":243,"orderAlignments":36,"shiftChecks":243}. It uses the literal algebraic independent H^3 MU triple of #1639, reconstructs the four squared coefficient magnitudes from the three anchor means, checks the full P^3 identities, tests all 81 cube-root choices at each of the three anchor orientations (exactly 27 in each one cyclic-shift orbit), and checks both actual component-product reconstruction identities. Degenerate opposite-cube/cosine-tie controls are explicitly algebraic tests, not alleged quaternionic triples. Further exact tests include every sign ambiguity pattern on integer magnitudes 0..3, the five-dimensional rectangle rank, and normalized shape variance identities. As with the earlier replay, these controls supplement the analytic proof; they do not constitute exhaustive search of the quartet manifold.

## 8. Global inverse realization: at most two actual quaternionic quartet candidates for fixed face moments

The inverse theorem can be coupled through the actual common quaternionic frame gauge. For this new theorem the input comprises the five oriented real invariants of EACH of the four faces of a prospective quaternionic MU quartet, with all tau_t nonzero. We prove that these data determine at most TWO quaternionic quartet equivalence classes (common quaternionic unitary, right line phase, and allowed cyclic ray relabels), and give an exact finite necessary and sufficient test for such a quaternionic quartet with the prescribed moments. This is not a claim that every input has a quartet or that the continuous family of all possible inputs is empty. A common-Kramers complex quartet requires the additional physical orientation lift at the end.

### 8.1 Canonical coherent order and stabilizer

First perform the unique choice of independent label reversals making all four tau_t positive, as in #1639. Its effect on the numerical data is explicit: reversing one index flips tau of every incident face; in a face, the anchor mean offset k_i flips iff one of the OTHER two basis labels is reversed (both reversals cancel). The anchor's own reversal reverses cyclic row order, not its mean. This follows directly from the two frequency-pair groupings that define k_i; they distinguish the signs of the OTHER two indices. T_t, as squared Fourier norm, is unchanged. Independent cyclic label shifts leave all five invariants unchanged. This canonical orientation procedure is an actual relabeling, not a physical rotation.

Fix the first three prospective bases A,B,C to a representative I,F,D_pF obtained by the exact Section5 inverse for the ABC face; any existing ABC line triple can be taken there by a quaternion unitary/equivalence and independent cyclic shifts. The A and B ray labels are now fixed to this representative. Independently reconstruct a representative I,F,D_qF for ABD. Its intrinsic tensor is a single cyclic-label orbit.

At each anchor, the three incident profiles of a genuine independent quartet have common strict row ordering by #1639, after the four-face positive-tau gauge. In particular the ABC and ABD component profiles at A must have that same ordering for the three literal A packet labels, and at B they must also have the same ordering in the B labels. The three possible cyclic shifts of a three-entry distinct profile give three distinct orders. The comparison fixes the unique shift of the A labels and, independently, the unique shift of the B labels in the ABD representative that could agree with ABC. If no shift qualifies, reject the data. There is no hidden interaction: under cyclic shifts (u,v,w) of the three face indices the four frequency coefficients change by the signs in Section4, and the anchor minor P_i is multiplied by the corresponding omega^(2 times that anchor shift); the other two shifts cancel in the minor. Thus the component profile at anchor i is permuted only by its OWN cyclic shift. All positive-tau profiles have the same order parity, so candidate alignment is well-defined. The D labels may still be shifted cyclically, which only permutes the D line representatives and does not affect these invariants. Such cyclic shifts of A,B in the represented triple can be realized in I,F gauge by the row permutations and complex phase resets detailed in Section4, so the result is again a representative I,F,D_qF sharing the literal fixed labels of A,B.

Now the pointwise projective stabilizer of the quaternion line pair I,F with fixed labels is exactly the common LEFT unit complex phase. A quaternion unitary preserving each standard right-coordinate line e_m H is diagonal with unit quaternion entries u_m. Preserving the labeled Fourier column b=0 requires u_m equal to one common unit quaternion u for all rows. For Fourier column b=1, comparison at row0 fixes its right phase to u, and comparison at row1 gives u omega=omega u. The centralizer of nonreal omega in H consists exactly of the same complex subfield C (write u=alpha+beta J and use J omega=conj(omega)J; beta must vanish). Conversely all unit complex u on the left preserve the two labeled quaternion line frames. Thus after the preceding cyclic alignments, every prospective D is precisely of the form D_(l q)F for some single unit complex l, as a quaternionic line frame. Individual right-column phases do not change its lines. This argument proves the gauge reduction rather than assuming a scalar parametrization of four independent quaternionic frames.

### 8.2 One actual cross-mass gate leaves at most two candidates

The individually reconstructed ACD face gives its anchor-A profile of three distinct component masses. By the common strict order at A, there is exactly one cyclic shift of this profile consistent with the fixed ABC representative, if a compatible quartet exists. Denote the thus aligned numbers x_0,x_1,x_2, known from the five ACD moments by the inverse criterion. In the actual C-D relative overlap (D_pF)^*(D_(lq)F)=F^* D_(conj p·lq) F, write p_m=a_m+b_m J, q_m=c_m+d_m J. Independence of ABC and ABD implies all a_m,b_m,c_m,d_m nonzero (as already proved by the cyclic support argument).

The literal first complex component of the relative row quaternion is
 alpha_h(m)=l conj(a_m)c_m+conj(l)b_m conj(d_m).
Since l is unit, set z=l^2. Its actual squared magnitude is therefore
 |alpha_h(m)|^2=|conj(a_m)c_m|^2+|b_m conj(d_m)|^2
                       +2 Re(z conj(a_m b_m)c_m d_m).              (4)
The complex multiplier conj(a_m b_m)c_m d_m is strictly nonzero at EVERY m. Matching the aligned ACD profile means (4) equals the already specified x_m. A single such gate, e.g. m=0, cuts out an affine real line in the complex z-plane. Its intersection with |z|=1 has at most two points, including the tangency and empty cases; this uses no numerical approximation. Thus all genuine quaternionic quartet candidates with the prescribed oriented moments occur among AT MOST TWO z. Each z has two opposite unit square roots l, but changing l to -l multiplies all D column representatives by the same right real -1 and leaves the quaternion line basis unchanged. Therefore there are at most two actual quartet equivalence classes for fixed five-real data on all four independent faces. No extra discrete relative gauge cases are missing: the two anchor cyclic shifts have already been fixed by their strict profile orders, the D shift is harmless, the pair stabilizer is exactly the circle, and the square-root signs are identical quaternion line frames.

### 8.3 Exact sufficiency checks and physical limitation

This gives a finite realization algorithm for the quaternionic quartet, not only a necessary cardinality bound. After the four face inversions and the fixed-order alignments of 8.1, generate the at most two unit z from the single affine-line equation (4). For each choose either unit square root l, form the actual D frame D_(lq)F, and test the other two relative row masses and both actual cyclic complex autocorrelations of h=conj(p) l q. The latter are equivalent to the full quaternionic C-D unbiasedness, not merely selected scalar conditions. The A,B,C are already a genuine MU triple, A-D and B-D remain MU because the common left l preserves A and B, and D itself is unitary. If these tests pass, compute the actual symmetric quaternion Gram triple tensors and all five oriented moments of the remaining ACD and BCD faces (e.g. by quaternion Fourier normal form or directly taking the eight real tensor Fourier modes), and compare with the prescribed data. The ABC and ABD moments were already ensured; the allowed cyclic label shifts do not change them. A candidate passing these exact tests is consequently an actual quaternionic MU quartet with precisely the requested moment data. Conversely every such quartet necessarily appears among the tested candidates by the preceding normalization and gate. Thus the tests are necessary AND sufficient for this fixed-data quaternionic realization problem. There may be zero, one, or two inequivalent surviving candidates; no existence of an all-independent quartet and no claim that two is sharp are made.

For algebraic input data this is an exact finite arithmetic decision procedure (including the finite face inverse tests). For arbitrary real-number representations no effective complexity claim is made. In particular, while this removes the relative continuous phase freedom for fixed moments, the moment parameters themselves range continuously; no finite global enumeration of all quartets follows.

Finally a complex physical common-Kramers quartet is a strictly stronger object: for every actual quaternion packet of each of the four frame bases one must choose a unit imaginary Bloch axis for the two designated physical complex rays. For each cross-basis quaternion overlap q_{ij}, with norm 1/sqrt(3), the orientation condition is n_i·R_{sqrt(3) q_{ij}} n_j=0. All such literal constraints must hold simultaneously, in the actual candidate quaternion frames. They are exact real polynomial unit-vector and transported-dot conditions for algebraic frame coefficients, but are NOT guaranteed by the preceding quaternionic moment tests. No such physical lift, nor exclusion of every possible continuous moment input, has been proved here. This is the correct remaining common-Kramers problem.

Section8 exact replay extension: 81 actual full-support shared-I,F quaternion-triple phase panels with 243 literal relative quaternion row gate checks; 243 tensor coefficient shift/profile checks and all 36 relative order-alignment permutations. These panels verify the phase formula and label-gauge controls exactly, not the existence of a fourth unbiased quaternion frame. The at-most-two theorem is analytic via the line-circle intersection and pointwise stabilizer proof.
