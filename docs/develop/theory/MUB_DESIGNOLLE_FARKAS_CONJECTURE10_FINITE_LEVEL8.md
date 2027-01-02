# Explicit hierarchy level eight suffices: finite strengthening of the Designolle–Farkas counterexample

This separate refinement strengthens the already-audited main Conjecture 10 refutation (final source SHA d787a57725a2a88f5f6466be9972293bb593c4260c262534053af99959353716). The original source and its proofs remain unchanged. We prove
\[
\boxed{\chi^g_{4,8}(3)>\lambda_{4,3}/4.}
\]
Level eight is an explicit sufficient finite cutoff; it is not asserted minimal. The positive numeric gap remains uncomputed. This is the same public Conjecture 10 counterexample, not another KPI.

The improvement is twofold: a truncated null can pair with a longer left word by a split Cauchy–Schwarz argument; and the final finite linear system needs pair/cubic nulls only at one end, not any right transport. A slightly shorter derivation directly centralizes the product of the density and the sum. Together they give all required degree-eight selected trace values already at hierarchy Gram degree eight.

## 1. Truncated conventions and the split pairing lemma

Throughout put \(t=8\). Positivity means Gram positivity on amplitudes of degree at most \(t\), with moments defined through \(2t=16\). Suppose a finite equality dual at the donor value \(\lambda/4\) exists. The main proof's finite SDP Slater argument, exact level-three lower certificate, symmetrization, normalization, donor contacts and singleton identities apply verbatim if the level-eight optimum equals that value. Use its notation and rescale so \(Y_i(I)=1,\ \Psi_s(I)=3\lambda-4\). We assume the equality dual only for contradiction; there is no all-level limit in this refinement.

For a polynomial \(f\) of degree at most \(m\le t\) with zero squared moment \(\phi(f^*f)=0\), truncated Cauchy–Schwarz gives \(\phi(Gf)=0\) whenever \(\deg G\le t\), and \(L f\) is null whenever \(m+2\deg L\le t\), since \(\phi((Lf)^*Lf)=\phi(f^*L^*L f)\) pairs the original null with a test of that degree. In particular, for any left word \(W\) of length
\[
|W|\le T_m:=t+\left\lfloor\frac{t-m}{2}\right\rfloor
\]
one can split \(W=UV\) with \(|U|\le t,\ |V|\le\lfloor(t-m)/2\rfloor\). The latter left transport \(Vf\) is null by the preceding rule and has degree ≤t, so \(\phi(Wf)=\phi(U(Vf))=0\). Apply termwise to polynomial \(W\) with the same bound. Adjoints give the reverse-side pairing. All tested words have total moment degree ≤\(T_m+m\le2t\). No right transport of a null is assumed. In particular
\[
T_2=11,\qquad T_3=10.
\]

## 2. Initial finite nulls

The following is a complete direct finite reduction using only the protected degree-three donor contacts and the main refutation’s literal polynomial definitions. We spell out every test budget at \(t=8\).

With \(S=\sum_{j=1}^4X_j,\ p(z)=z^2+(\lambda-4)z+(\lambda-2)^2\), the donor selected contacts \(X_jp(S)\) and \(e_{jk}=X_jX_kX_j-X_j/3\) have degree at most three. Their sum \(r=Sp(S)\) is null. The singleton low-order moments give \(\Psi(\mu_4(S))=0\) exactly as in the main proof, and \(\mu_4(S)=r-\lambda p(S)\); thus \(\Psi(p(S))=0\). Then \(\Psi(p(S)^2)=\Psi(Sr)+(\lambda-4)\Psi(r)+(\lambda-2)^2\Psi(p(S))=0\), by tests of degrees at most one against the null \(r\). Both \(p(S)\) and \(\mu_4(S)\) are null. The literal identity \(\mu_4(S)-F_4=\sum_{j\ne k}e_{jk}\) gives null \(F_4\).

Fix omitted anchor \(i\), \(P=X_i,\ q_i=P-I/3,\ A=\sum_{j\ne i}X_j,\ B=A^2-A\). Recall the exact multilinear expansion \(F_4=F_0+F_1\) in the main proof, with \(F_1\) containing a single centered anchor per summand. In the actual marginal, donor nulls include \(P-I,\ PQP-I/3,\ P(QR+RQ)-2I/9,\ QRQ-Q/3\). Therefore \(PQ-I/3\) is null by subtracting the left transport \(PQ(P-I)\) (test degree \(1+2\cdot2=5\)). Consequently \(PA-I\) and \(PB-2I/3\) are null. The substitution into \(F_1\) uses only these nulls with left prefixes of length at most two: explicitly, write \(F_1=q_iB+\sum_{j\ne k}X_j q_i X_k+Bq_i-2(q_iA+Aq_i)+2q_i\); replace \(P-I,\ PX_k-I/3,\ PA-I\) by their null vectors, obtaining \(PB-2I/3\). Every such left transport has test degree at most \(3+2\cdot2=7\le8\). Thus \(F_1\) is null.

Take \(W=F_0^*\) of degree at most three. The selected \(F_4\) null and singleton gluing yield \(\Psi(F_0^*F_0)=0\). Pair this new \(F_0\) null with the test \(q_i F_0^*\) (degree at most four) and use singleton gluing again to get \(Y_i(q_iF_0^*F_0)=0\). The donor \(P-I\) null paired with \(F_0^*F_0\) of degree at most six identifies this with \((2/3)Y_i(F_0^*F_0)\). Hence \(F_0\) is null for the marginal. The literal identity \(\mu_3(A)-F_0=\sum_{j\ne k,\ j,k\ne i}e_{jk}\), \(\mu_3(z)=z^3-3z^2+2z-2/9\), and the pair donor nulls give \(\mu_3(A)\) null for both selected and marginal. All operations in this paragraph have degree bounds within eight.

## 3. Density relation and finite centrality through word degree seven

As in the main proof, set \(g(z)=z^2+(\lambda-10/3)z+(\lambda-2)^2+(\lambda-3)/3\), \(d=2\lambda-3\). The literal expansion
\[
p(S)=g(A)+Aq_i+q_i A+(\lambda-3)q_i
\]
and singleton gluing give
\[
\Psi(Wg(A))=\tfrac13Y_i(W(A+d))
\tag{1}
\]
for every polynomial \(W\) in the other three selected projectors with degree at most \(T_2=11\), not just degree eight. Indeed \(p(S)\) is a degree-two null and the difference of the anchor-containing expression \(Aq_i+q_iA+(\lambda-3)q_i\) from \((A+d)/3\) is
\[
A(P-I)+(PA-I)+(\lambda-3)(P-I),
\]
a degree-two marginal null by the initial contacts and left rule. Both linear relations can therefore be paired with \(W\) through degree 11 by §1; singleton gluing operates within total degree 13≤16.

All \(\mu_3\) roots positive and \(d>0\). Choose \(\ell(z)\) of degree≤2 with \(\ell(z)(z+d)=1+\alpha\mu_3(z)\) (constant \(\alpha\)). Let \(h_0\) of degree≤2 be the remainder of \(3\ell g\) modulo \(\mu_3\). Their difference is \(\mu_3\) times a polynomial of degree≤1. Taking the test \(W\ell(A)\) in (1) gives
\[
Y_i(W)=\Psi(W h_0(A))=\Psi(h_0(A)W)\qquad(\deg W\le9).
\tag{2}
\]
In fact \(W\ell(A)\) has degree≤11. All extra \(\mu_3(A)\) null remainders are paired with tests of degree≤9 or ≤10 after multiplying by their remainder quotient, allowed by \(T_3=10\). The second equality is by adjoint symmetry. Consequently \(h_0(A)\) centralizes \(\Psi\) against all tests of degree≤9, and \(h_0(A)^2\) against all tests of degree≤7 by moving one degree-two factor at a time.

On the three roots \(\rho_j\) of \(\mu_3\), \(h_0(\rho_j)=3g(\rho_j)/(\rho_j+d)\), with distinct values by the exact main proof rational intervals. Here we directly interpolate the product rather than first centralizing the sum for \(\Psi\). Let \(k_2\) be a real polynomial of degree≤2 with \(k_2(h_0(\rho_j))=\rho_j h_0(\rho_j)\). Then
\[
k_2(h_0(z))-zh_0(z)=\mu_3(z)b(z),\quad \deg b\le1
\]
since the difference has degree≤4 and vanishes at the three roots. For every word \(W\) of degree≤7,
\[
\begin{split}
Y_i(AW)&=\Psi(AW h_0(A))=\Psi(h_0(A)A W)\\
&=\Psi(k_2(h_0(A))W)=\Psi(W k_2(h_0(A)))\\
&=\Psi(W A h_0(A))=Y_i(WA).
\end{split}
\tag{3}
\]
The first and last uses of (2) have test degree ≤8≤9; moving \(h_0(A)\) across \(AW\) is likewise within degree eight. Replacing \(Ah_0(A)\) by its interpolant only pairs the degree-three null \(\mu_3(A)\) against \(W\) times \(b(A)\), degree≤8≤10, in either order by adjoint. Finally \(k_2(h_0(A))\) is a linear combination of \(I,h_0(A),h_0(A)^2\), which centralizes \(\Psi\) against \(W\) through degree seven as above. Thus the desired finite sum-centrality reaches the full degree-seven test space without right transports.

## 4. Shorter exact linear elimination forces all needed selected trace moments

Fix the marginal state and any one outcome from each of its three other settings, denoting the selected projectors \(X,Y,Z\). We use only the following literal selected moment identities through degree eight:

- \(Y_i(W e_{XY})=0\) for each ordered pair residual \(e_{XY}=XYX-X/3\) and every left word \(W\) of degree≤5, and their adjoints;
- \(Y_i(WF_0)=0\) for every left word \(W\) of degree≤5, and their adjoints, where \(F_0=\sum_{j,k,l\text{ distinct}}X_jX_kX_l-\sum_{j\ne k}X_jX_k+(2/3)A-2I/9\) is the reduced cubic, already shown null in §2;
- the sum-centrality (3) for every test \(W\) of degree≤7.

The first two follow from degree-three nulls by ordinary truncated Gram Cauchy–Schwarz (tests of degree at most five); no new right pair or cubic transport is needed. Setting-permutation and real-conjugation averaging identify renamings and adjoint reversal on any selected literal moment. Independent outcome symmetry and completeness give \(Y_i(I)=1,\ Y_i(X)=1/3,\ Y_i(XY)=1/9\) for distinct settings.

The new exact script replay_selected_trace_level8.py reduces adjacent repetitions, enumerates only 187 pair-end and 187 cubic-end contexts (empty left OR empty right, using adjoints), and 382 sum-centrality tests. The resulting 103 distinct homogeneous rational equations on the 80 canonical literal moment slots have exact rank 79. With normalization, the solution is unique. The script verifies every slot equals the local trace recurrence from the main proof: cyclic projective reduction \(XYX\to X/3\) and residual three-cycle moments \(t_0=1/3,\ t_1=1/27,\ t_m=(2/9)t_{m-1}-(1/27)t_{m-2}\). All word moments through degree eight therefore equal those explicit local trace values. This is a finite moment statement; no local or global trace of the underlying indefinite-cutoff functional is assumed.

Apply the unchanged exact replay_tracial_obstruction.py of the main refutation: all its selected-centered moments through degree eight are now fixed to the required values. Its actual other-outcome pair and cubic Fourier vector-null equations are obtained by Fourier summing the literal degree-three nulls from §2 over outcome choices, and paired only with left words of degree≤5. All these tests are valid at hierarchy level eight. The exact polynomial
\[
(UVW-UWV-VUW+VWU+WUV-WVU)-2(U^2[V,W]U^2+V^2[W,U]V^2+W^2[U,V]W^2)
\]
of degree four has squared expectation \(-18\), contradicting positive semidefiniteness of the finite marginal Gram.

Thus an equality dual cannot exist at level eight. Finite Slater attainment and the already-verified lower certificate imply the strict inequality asserted above. No explicit improved visibility number, smaller cutoff, or second KPI is claimed. For reproduction, execute the main package's donor-span, exact polynomial/root and degree-eight tracial-obstruction scripts, then the present shortened selected trace elimination. All finite calculations are exact rational/symbolic; the degree accounting and split-pairing argument are analytic.
