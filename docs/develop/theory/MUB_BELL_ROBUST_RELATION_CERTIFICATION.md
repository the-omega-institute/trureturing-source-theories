# Dimension-independent robustness of the three-fold Bell relation test

This strengthens the sealed exact Bell 3-UM relation test, not a new independent count of the same public question. Let epsilon be its observed Bell loss L_n>=0, for n>=2. On a purification psi of any finite original strategy, write the original Bob effects A_{a|i}. We prove explicit, dimension- and n-independent state-dependent operator-error bounds for every selected original effect P,Q,R from distinct settings (and similarly Alice):

    ||(P^2-P)psi|| <=5 sqrt(epsilon),
    ||(PQP-P/n)psi|| <=97 sqrt(epsilon),
    ||(P(QR+RQ)P-2P/n^2)psi|| <=6840 sqrt(epsilon).

All operators on Bob are tensored with Alice identity, and the norm is the Hilbert-space norm, equivalently the weighted Hilbert-Schmidt norm of the operator on Bob with density rho_B. The claim is approximate algebraic relation certification, not the existence of a nearby exact 3-UM or a quantitative nearest-isometry self-test. Constants are deliberately loose for simple exact arithmetic.

## 1. Exact Bell SOS provides vector errors

Use the common local Naimark dilations and purification in the sealed proof. Temporarily denote the dilated Bob projectors by P_e, Alice mirror projectors by M_e. Put t=1/n in (0,1/2]. The Bell SOS gives, for every event e and every selected pair or triple s,

    ||(P_e-M_e)psi|| <= sqrt(epsilon),
    ||(S_s-H_s^B)psi|| <= sqrt(2 epsilon),
    sum_e ||(P_e-M_e)psi||^2 <= epsilon.

Here S_s is the sum of selected distinguished Bob projections and H_s^B, H_s^A are the Bob/Alice auxiliary spectral sums with the specified labels. The sum of squared labels is 2+2t for a pair or 3+6t for a triple. Cauchy--Schwarz therefore gives

    ||(S_s-H_s^A)psi||
        <= (sqrt(2)+sqrt(sum_lambda lambda^2)) sqrt(epsilon)
        <= 4 sqrt(epsilon).

S_s and H_s^A commute and are positive operators bounded by m I, m=2 or 3. For a real polynomial f(x)=sum_j a_j x^j vanishing on the auxiliary spectrum,

    f(S_s)psi = [f(S_s)-f(H_s^A)]psi.

Factoring differences of powers, the norm is at most

    4 sqrt(epsilon) sum_{j>=1} |a_j| j m^{j-1}.

For m=2 take f_2=x^3-2x^2+(1-t)x. Its coefficient bound is <=21, hence ||f_2(S)psi||<=84 sqrt(epsilon). For m=3 take f_3=x^4-3x^3+(3-3t)x^2-(1-3t+2t^2)x. Its coefficient bound is <=208, hence ||f_3(S)psi||<=832 sqrt(epsilon). Also ||f_3(S)||<=192 by summing absolute coefficients times 3^j. These are exact integer upper bounds for the whole range 0<t<=1/2.

We repeatedly use approximate transport: for any length-l word W=P_{e_1}...P_{e_l} of Bob projectors and its reversed Alice mirror W'=M_{e_l}...M_{e_1}, one has ||(W-W')psi||<=l sqrt(epsilon). Proof by replacing the rightmost P by its mirror, commuting that Alice operator to the left, and recursively continuing. All factors are contractions. Every Bob operator E commutes with W', hence

    ||E W psi|| <= ||E psi|| + l ||E|| sqrt(epsilon).

This is a vector bound and needs no assumption that the approximately synchronized reduced support is exactly invariant.

## 2. Pair relation

For selected distinct-setting projectors P,Q the exact expansion is

    E=f_2(P+Q)=PQP+QPQ-t(P+Q),  ||E||<=3.

With R_0=PQP, the exact compressed identity is

    P E P = (R_0-tP)(R_0+P).

On ran P, R_0+P is positive definite with inverse norm<=1. On its orthogonal complement both R_0-tP and PEP vanish. Thus

    ||(PQP-tP)psi|| <= ||P E P psi||
                     <= ||E psi||+||E||sqrt(epsilon)
                     <=87 sqrt(epsilon).

This applies in both orientations. The operator E_{ij}=P_i P_j P_i-tP_i itself has norm<=1, since 0<=P_i P_j P_i<=P_i and 0<t<=1/2.

## 3. Triple relation: global block Gram without division by a small singular value

For selected P_1,P_2,P_3 use the actual direct sum of ranges and T,G=T*T=I+K_0 as in the exact proof; tensor each block by Alice identity in the argument below. No exact pair identities are assumed. Let mu_3(1+x)=x^3-3t x-2t^2. The diagonal block D_i of mu_3(G) is exactly the restriction of

    P_i(P_jP_k+P_kP_j)P_i - 2t^2 P_i

to ran P_i. The off-diagonal block O_ij is the restriction from ran P_j to ran P_i of

    E_ij P_j + P_i E_jk + E_ik P_j,

where k is the other setting and E_ab=P_aP_bP_a-tP_a. This follows by listing the three length-three off-diagonal walks in K_0^3; each ideal tK_ij term is subtracted. Therefore on the vector in ran P_j obtained by applying P_j to psi,

    ||O_ij P_j psi|| <= 88 sqrt(epsilon)+87 sqrt(epsilon)
                         +88 sqrt(epsilon) <=264 sqrt(epsilon).

For the middle term use E_jk P_j=E_jk; the other two use length-one transport and ||E_ab||<=1.

The exact matrix identity, with f_3(x)=x mu_3(x), is

    T* f_3(S) T = G^2 mu_3(G),   S=TT*.

This avoids dividing by S or any nonzero eigenvalue of G. Apply it to the direct-sum vector supported at component i and equal there to P_i psi. Its left side is T* f_3(S) P_i psi. Since ||T||=sqrt(||S||)<=sqrt(3)<2, the degree-four polynomial and length-one transport estimates above give norm at most

    2 (832 +192) sqrt(epsilon)=2048 sqrt(epsilon).

The i-th component on the right is exactly

    (G^2)_ii D_i P_i psi
               + sum_{j!=i} (G^2)_ij O_ji P_i psi.

The operator (G^2)_ii=I+sum_{j!=i} K_ij K_ji is positive definite on ran P_i and has inverse norm<=1 (empty outcomes are vacuous). Every other block of G^2 has norm<=||G||^2<=9. Consequently

    ||D_i P_i psi|| <= (2048+2*9*264)sqrt(epsilon)
                      =6800 sqrt(epsilon).

This is the claimed approximate triple equation for actual dilated projectors, at every selection and anchor, regardless of ranks or smallest nonzero Gram eigenvalues.

## 4. Descent to arbitrary original effects, without exact support invariance

Embed the original Bob space into its common dilation by V and write J=VV*. The lifted shared vector has J psi=psi. For every dilated Bob projector P, its compressed effect is B=JPJ (acting as zero on the complement), with operator norm<=1. Its embedded original action on psi agrees with that of A=V*PV. Since Alice's matching M commutes with J,

    ||(P-B)psi||=||(I-J)P psi||
                  =||(I-J)(P-M)psi|| <= sqrt(epsilon).

Also ||P-B||<=2. For any length-l suffix W of raw Bob projectors, use approximate transport to obtain ||(P-B) W psi||<=(1+2l)sqrt(epsilon). Telescope a word of length m, replacing one factor at a time, with compressed contractions to its left and raw projectors to its right. Since sum_{l=0}^{m-1}(1+2l)=m^2, replacement of all factors by original compressed effects costs at most m^2 sqrt(epsilon).

The exact identity P^2-P=0 thus gives the original projectivity error (4+1)sqrt(epsilon)=5 sqrt(epsilon). The pair relation has one degree-three word and one degree-one term of coefficient -t; replacement costs at most (9+t)sqrt(epsilon), so its total is at most 87+9+t<=97 times sqrt(epsilon). The triple relation has two degree-four words and one degree-one term of coefficient -2t^2; the replacement cost is at most (32+2t^2)sqrt(epsilon), so its total is at most 6800+32+2t^2<=6840 times sqrt(epsilon). Compressed operator expressions acting on the embedded state identify isometrically with expressions in the original effects and original state. Purifying on the other party gives the symmetric result for Alice. Thus the stated bounds apply directly to arbitrary original POVMs, not only their dilated projections.

These quantitative bounds are independent of dimension, ranks and n; their analytic proof does not assume that a zero score exists. They do not imply the realization is close to an exact algebraic 3-UM tuple in operator norm or diamond norm, nor do they assert any nearest-exact stability theorem. The relation certifier may still have a uniform positive loss gap at an unrealizable outcome number.
