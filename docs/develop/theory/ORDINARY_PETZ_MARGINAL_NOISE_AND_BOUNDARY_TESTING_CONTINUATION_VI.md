# Ordinary Petz marginal noise and boundary testing, continuation VI: actual likelihood centralizers and a faithful retained-qubit fidelity obstruction

> This volume continues continuation V, §§462–466, without changing that volume. Its first numbered section is §467. The intended publication format is `generic-v1`, with explicit statement/proof boundaries and append-only amendments after publication. This runner-owned text is an ordinary-mathematics draft for the owner's approval and delivery. It asserts no formal verification or publication status.

## 467. Scope, actual objects and finite-dimensional conventions

Continuation V has 4,985 lines and ends its numbered text at §466. The present continuation isolates the part of its complementary-entropy argument that precedes every commutation assumption, and uses that part in three further sectors. The hypotheses concern the actual pulled-back likelihood or its compression. A separate Sylvester identity gives a conditional quadratic estimate. Finally an exact rational seed is placed on two complementary physical blocks with the same two output marginals, producing a faithful two-qubit obstruction to a universal quadratic fidelity correction.

The source arguments are `likelihood-centralizer.txt`, `quadratic-budget.txt`, `worker-proof.txt` and `physical-coescape-qubit.txt` in the persistent `petz-q61-exact-scales-20261206/petz-proof` directory. Section 478 identifies their precise paths, roles and fingerprints. The new statements below extend the input-commuting result of Theorem 462.1 and the invariant-support result of Theorem 464.1; they do not replace those statements. The physical decoder is the same ordinary map as in §421 and Corollary 465.1.

**Definition 467.1 (actual ordinary channel, loss and score).** Let $\mathcal H,\mathcal K$ be finite-dimensional Hilbert spaces, let $\rho,\sigma$ be density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and let $\Phi$ be a completely positive trace-preserving map. Restrict input and output to the reference supports

$$
\mathcal H_\sigma=\operatorname{supp}\sigma,
\qquad \mathcal K_S=\operatorname{supp}S,
\qquad X=\Phi(\rho),\quad S=\Phi(\sigma).
$$

Every operator denoted by an inverse is inverted on its stated support. The adjoint is with respect to the trace pairing, and its input value is compressed to $\mathcal H_\sigma$. Define

$$
\begin{aligned}
M&=S^{-1/2}XS^{-1/2},& C&=\Phi^*(M),\\
\mathcal R(B)&=\sqrt\sigma\,\Phi^*(S^{-1/2}BS^{-1/2})\sqrt\sigma,
&\Gamma&=\mathcal R(X)=\sqrt\sigma C\sqrt\sigma,\\
a&=D(\rho\Vert\sigma)-D(X\Vert S),
&Z&=\sqrt\rho C\sqrt\rho.
\end{aligned}
\tag{467.1}
$$

Thus $C$ is an actual adjoint likelihood, not a freely selected positive operator. In particular,

$$
\operatorname{Tr}(\sigma C)=1,\qquad
\mathcal R(S)=\sigma,\qquad \operatorname{Tr}\Gamma=1.
\tag{467.2}
$$

The map $\mathcal R$ is CP and trace preserving on $\mathcal K_S$: cyclicity gives

$$
\operatorname{Tr}\mathcal R(B)
=\operatorname{Tr}S S^{-1/2}BS^{-1/2}
=\operatorname{Tr}B.
$$

An ambient CPTP extension, if desired, sends the orthogonal complement of $\mathcal K_S$ to a fixed density. None of the evaluated states uses that extension. The supported restriction of $\Phi$ is itself CPTP. Indeed, each Kraus operator sends $\mathcal H_\sigma$ into $\mathcal K_S$: a vector orthogonal to $\mathcal K_S$ has zero expectation in the positive sum $\Phi(\sigma)$, and $\sigma$ is positive definite on $\mathcal H_\sigma$.

All logarithms are natural. For a density $A$ and a positive, possibly unnormalized reference $B$,

$$
D(A\Vert B)=\operatorname{Tr}A(\log A-\log B),
$$

with value $+\infty$ unless $\operatorname{supp}A\subseteq\operatorname{supp}B$. Logarithms inside this trace are evaluated on the appropriate supports. In particular $Z$ need not be a density. For densities define root fidelity and half trace distance by

$$
f(A,B)=\|\sqrt A\sqrt B\|_1
=\operatorname{Tr}\sqrt{\sqrt A B\sqrt A},
\qquad h(A,B)=\tfrac12\|A-B\|_1.
$$

The trace norm $\|\cdot\|_1$ elsewhere is unhalved. The squared trace score is $\|\rho-\Gamma\|_1^2/a$ when $a>0$. In a physical partial-trace example this is the actual entropy-loss denominator, not an independently assigned small parameter.

**Lemma 467.2 (standard inequalities in the conventions used here).** For densities $A,B$,

$$
\begin{gathered}
D(A\Vert B)\ge\tfrac12\|A-B\|_1^2,\qquad
-2\log f(A,B)\le D(A\Vert B),\\
1-f(A,B)\le h(A,B)\le\sqrt{1-f(A,B)^2}.
\end{gathered}
\tag{467.3}
$$

Relative entropy decreases under CPTP maps. The same data-processing inequality holds with a positive unnormalized reference: normalize that reference and cancel its logarithmic mass on both sides. For Hermitian $U,V$, Golden–Thompson gives $\operatorname{Tr}e^{U+V}\le\operatorname{Tr}e^Ue^V$.

Proof and reference boundary. Data processing, Golden–Thompson and the two Fuchs–van de Graaf inequalities are the standard finite-dimensional results cited in §478. The normalization of Pinsker can also be checked by measuring in the positive spectral projection of $A-B$ and applying binary classical Pinsker. For that binary inequality the second derivative of binary relative entropy as a function of its first probability is $1/[u(1-u)]\ge4$, so integration from its minimizer gives $D\ge2(u-v)^2$; the measured trace distance is $2|u-v|$.

For the entropy–fidelity inequality, diagonalize $A=\sum_i a_i|u_i\rangle\langle u_i|$ and $B=\sum_j b_j|v_j\rangle\langle v_j|$. The numbers $a_i|\langle u_i,v_j\rangle|^2$ are probability weights on the terms with $a_i>0$. Exponential Jensen gives

$$
\operatorname{Tr}\sqrt A\sqrt B
=\sum_{i,j}a_i|\langle u_i,v_j\rangle|^2
\exp\!\left[-\tfrac12\log(a_i/b_j)\right]
\ge e^{-D(A\Vert B)/2}.
$$

The trace is nonnegative and at most $f(A,B)$. The infinite-relative-entropy case is immediate; the remaining singular cases follow by restriction or continuity. This proves the middle assertion with root, rather than squared, fidelity. $\square$

## 468. The pre-commutation entropy comparison and the trace Golden–Thompson lemma

**Proposition 468.1 (complementary entropy before commutation).** In Definition 467.1, with no commutation hypothesis at input or output,

$$
D(\rho\Vert\sigma)+D(\rho\Vert Z)\le a.
\tag{468.1}
$$

In particular the second relative entropy is meaningful with its unnormalized reference. This is the pre-commutation content of the proof of Theorem 462.1, equivalently its order-one complementary argument from continuation I, Theorem 59.2.

Proof. First suppose $\rho>0$ on $\mathcal H_\sigma$. Then $\rho\ge c\sigma$ for some $c>0$, hence $X\ge cS>0$ on $\mathcal K_S$. Put

$$
T=\sqrt X S^{-1/2}\sqrt X,
\qquad
\Psi(B)=\sqrt\rho\,\Phi^*(X^{-1/2}BX^{-1/2})\sqrt\rho.
$$

The map $\Psi$ is CPTP on these supports. Its trace identity uses $\Phi(\rho)=X$, and unitality of the supported adjoint gives

$$
\Psi(X)=\rho,\qquad
X^{-1/2}T^2X^{-1/2}=S^{-1/2}XS^{-1/2},
\qquad \Psi(T^2)=Z.
$$

Data processing, after normalizing $T^2$ if necessary, therefore yields

$$
D(\rho\Vert Z)\le D(X\Vert T^2).
\tag{468.2}
$$

We give the other comparison directly. Diagonalize

$$
T^{-1}=X^{-1/2}\sqrt S X^{-1/2}=\sum_j c_jP_j,
\qquad u_j=\operatorname{Tr}(XP_j)>0,
\qquad \tau_j=\sqrt X P_j\sqrt X/u_j.
$$

The classical-to-quantum preparation channel $\mathcal P$ sending label $j$ to the density $\tau_j$ sends the list $(u_j)$ to $X$ and the positive list $(c_ju_j)$ to $\sqrt S$. Data processing with that possibly unnormalized second list gives

$$
D(X\Vert\sqrt S)
\le \sum_j u_j\log(1/c_j)
=\operatorname{Tr}X\log T.
\tag{468.3}
$$

Consequently,

$$
\begin{aligned}
D(X\Vert T^2)
&=\operatorname{Tr}X\log X-2\operatorname{Tr}X\log T\\
&\le\operatorname{Tr}X\log X-2D(X\Vert\sqrt S)\\
&=-D(X\Vert S).
\end{aligned}
$$

Together with (468.2) this proves (468.1). No logarithm of a product was split in this argument, and no commutation was used.

For a singular source take $\rho_\varepsilon=(1-\varepsilon)\rho+\varepsilon\sigma$, with $0<\varepsilon<1$, keeping $\sigma$ and $\Phi$ fixed. The actual quantities are

$$
\begin{aligned}
X_\varepsilon&=(1-\varepsilon)X+\varepsilon S,&
C_\varepsilon&=(1-\varepsilon)C+\varepsilon I,\\
\Gamma_\varepsilon&=(1-\varepsilon)\Gamma+\varepsilon\sigma,&
Z_\varepsilon&=\sqrt{\rho_\varepsilon}C_\varepsilon\sqrt{\rho_\varepsilon}.
\end{aligned}
\tag{468.4}
$$

The relative entropies defining $a_\varepsilon$ and $D(\rho_\varepsilon\Vert\sigma)$ are continuous on the fixed finite reference supports. Also $Z_\varepsilon\to Z$. Lower semicontinuity of $D(\rho_\varepsilon\Vert Z_\varepsilon)$ now proves (468.1). Lower semicontinuity remains valid for unnormalized references, since the usual nonnegative extended relative entropy differs from this trace convention by the continuous mass term $-\operatorname{Tr}\rho_\varepsilon+\operatorname{Tr}Z_\varepsilon$. In particular the finite right side of (468.1) forces $\operatorname{supp}\rho\subseteq\operatorname{supp}Z$. $\square$

**Lemma 468.2 (trace Golden–Thompson bound without commutation).** In the same setting,

$$
e^{-a/2}
\le A:=\operatorname{Tr}\sqrt\sigma\sqrt Z
\le \|\sqrt\sigma\sqrt\rho\sqrt C\|_1.
\tag{468.5}
$$

The middle expression is a real nonnegative trace. It is the trace itself that is bounded below. The lemma does not identify that trace, or the last trace norm, with physical fidelity in general.

Proof. For faithful $\rho$, the preceding argument also has $C>0$ and $Z>0$. Define

$$
G=\exp\!\left(\tfrac12(\log\sigma+\log Z)\right),
\qquad g=\operatorname{Tr}G.
$$

By direct expansion and nonnegativity of relative entropy to the density $G/g$,

$$
\begin{aligned}
a&\ge D(\rho\Vert\sigma)+D(\rho\Vert Z)\\
&=2D(\rho\Vert G/g)-2\log g
\ge-2\log g.
\end{aligned}
$$

Golden–Thompson gives $g\le\operatorname{Tr}\sqrt\sigma\sqrt Z$, proving the first inequality. A trace of two positive matrices is real and nonnegative. Finally, the trace is at most $\|\sqrt\sigma\sqrt Z\|_1$, and

$$
\|\sqrt\sigma\sqrt Z\|_1
=\operatorname{Tr}\sqrt{\sqrt\sigma Z\sqrt\sigma}
=\|\sqrt\sigma\sqrt\rho\sqrt C\|_1,
$$

since the matrices inside the latter trace-norm expressions have the same product with their adjoints. For singular $\rho$, apply the faithful trace inequality to (468.4) and use continuity of $a_\varepsilon$ and of all square roots. This passage imposes no commutation on the approximants. $\square$

**Corollary 468.3 (the separate weighted root-commutator budget).** Define the actual quantity

$$
d=\|[\sqrt\sigma,\sqrt\rho]\sqrt C\|_1.
$$

Then, writing $x_+=\max\{x,0\}$,

$$
\begin{aligned}
f(\rho,\Gamma)&\ge(e^{-a/2}-d)_+,\\
\|\rho-\Gamma\|_1^2
&\le4\left[1-(e^{-a/2}-d)_+^2\right].
\end{aligned}
\tag{468.6}
$$

Proof. The ordinary return has square amplitude $\sqrt\sigma\sqrt C$, so

$$
f(\rho,\Gamma)=\|\sqrt\rho\sqrt\sigma\sqrt C\|_1.
\tag{468.7}
$$

The difference between this amplitude and the last amplitude in (468.5) is $[\sqrt\sigma,\sqrt\rho]\sqrt C$. The trace-norm triangle inequality proves the fidelity bound, and (467.3) proves the trace bound. The $d$ in this corollary is different from the Sylvester budget introduced in §472. $\square$

## 469. Centralizing the source: coefficient four and its physical sharpness

**Theorem 469.1 (actual likelihood centralizes the source).** In Definition 467.1 suppose

$$
[\rho,C]=0
\quad\hbox{on }\mathcal H_\sigma.
\tag{469.1}
$$

There is no assumption that $\rho$ commutes with $\sigma$, that $C$ commutes with $\sigma$, or that $X$ commutes with $S$. Then

$$
-2\log f(\rho,\Gamma)\le a,
\qquad
\|\rho-\Gamma\|_1^2\le4(1-e^{-a})\le4a.
\tag{469.2}
$$

Proof. Commutation gives $\sqrt Z=\sqrt C\sqrt\rho$. Lemma 468.2 and cyclicity yield

$$
e^{-a/2}
\le\operatorname{Tr}\sqrt\sigma\sqrt C\sqrt\rho
=\operatorname{Tr}\sqrt\rho\sqrt\sigma\sqrt C
\le\|\sqrt\rho\sqrt\sigma\sqrt C\|_1
=f(\rho,\Gamma).
$$

The middle trace is nonnegative because it equals the positive trace in Lemma 468.2. Fuchs–van de Graaf proves (469.2). The trace lemma was already proved for singular sources; the proof therefore does not require a faithful perturbation preserving the single commutation (469.1). $\square$

**Proposition 469.2 (sharp four with faithful noncommuting physical inputs and a retained qubit).** The supremum of the actual squared trace score in Theorem 469.1 is four. It is already four when $\Phi=\operatorname{Tr}_E$, $\dim E=\dim R=2$, and $\rho,\sigma$ are faithful on the entire product and noncommuting.

Proof. First use the actual diagonal pinching channel $\Phi_0$ on one qubit. For $0<u<1/4$ let

$$
\rho_u=\begin{pmatrix}1-u&0\\0&u\end{pmatrix},
\qquad
\sigma_u=\begin{pmatrix}u&u^2\\u^2&1-u\end{pmatrix}.
\tag{469.3}
$$

Their determinants are positive and their commutator is nonzero. Their actual outputs and likelihood are

$$
X_u=\rho_u,\quad S_u=\operatorname{diag}(u,1-u),\quad
C_u=\operatorname{diag}((1-u)/u,u/(1-u)).
$$

In particular $[\rho_u,C_u]=0$, although $[\rho_u,\sigma_u]\ne0$. Let $a_u$ and $\Gamma_u$ be the actual loss and return for this pinching channel.

Here is the required small-parameter estimate, with the reference positive throughout. The smaller eigenvalue of $\sigma_u$ is

$$
\lambda_-=u-\frac{u^4}{1-2u}+O(u^8),
$$

and the squared first-coordinate component of its larger-eigenvalue eigenvector is $O(u^4)$. Thus the diagonal entries of the logarithm satisfy

$$
\begin{aligned}
(\log\sigma_u)_{11}&=\log u-u^3+O(u^4|\log u|),\\
(\log\sigma_u)_{22}&=\log(1-u)+O(u^4|\log u|).
\end{aligned}
$$

These assertions follow directly by expanding
$\sqrt{(1-2u)^2+4u^4}$ in the two eigenvalues and using the spectral projection formula for a two-by-two Hermitian matrix. Since $\rho_u=X_u$ is diagonal,

$$
a_u=\operatorname{Tr}\rho_u(\log S_u-\log\sigma_u)
=u^3(1+o(1)).
\tag{469.4}
$$

For any positive two-by-two density $B$,

$$
\sqrt B=\frac{B+\sqrt{\det B}\,I}{\sqrt{1+2\sqrt{\det B}}}.
\tag{469.5}
$$

The two diagonal entries of $\sqrt{\sigma_u}$ are asymptotic to $\sqrt u$ and $1$, and its off-diagonal entry is asymptotic to $u^2$. Consequently

$$
(\Gamma_u)_{12}
=(\sqrt{\sigma_u})_{12}
\left[\frac{1-u}{u}(\sqrt{\sigma_u})_{11}
+\frac{u}{1-u}(\sqrt{\sigma_u})_{22}\right]
=u^{3/2}(1+o(1)).
$$

A traceless Hermitian two-by-two matrix with diagonal entries $v,-v$ and off-diagonal entry $z$ has squared trace norm $4(v^2+|z|^2)$. Therefore the ratio $\|\rho_u-\Gamma_u\|_1^2/a_u$ has lower limit at least four. Theorem 469.1 supplies upper limit at most four, so the ratio tends to four.

We now make the channel a literal partial trace with faithful ambient inputs. In $E\otimes R$ use

$$
V_0|j\rangle=|j\rangle_E|j\rangle_R,
\qquad V_1|j\rangle=|1-j\rangle_E|j\rangle_R,
\qquad j=0,1.
$$

Their ranges are orthogonal and exhaust the four-dimensional product. For $0<\varepsilon<1$ set

$$
\begin{aligned}
\widehat\rho_{u,\varepsilon}
&=(1-\varepsilon)V_0\rho_uV_0^*
+\varepsilon V_1X_uV_1^*,\\
\widehat\sigma_{u,\varepsilon}
&=(1-\varepsilon)V_0\sigma_uV_0^*
+\varepsilon V_1S_uV_1^*.
\end{aligned}
\tag{469.6}
$$

Both are faithful and noncommuting on all of $E\otimes R$. Partial trace on either block is diagonal pinching, so their actual retained states are exactly $X_u,S_u$, independent of $\varepsilon$. The actual pulled-back likelihood is $I_E\otimes C_u$, which commutes with the diagonal source $\widehat\rho_{u,\varepsilon}$. It preserves both ranges and restricts to $C_u$ on each. Direct evaluation therefore gives

$$
\begin{aligned}
\widehat\Gamma_{u,\varepsilon}
&=(1-\varepsilon)V_0\Gamma_uV_0^*
+\varepsilon V_1X_uV_1^*,\\
\widehat a_{u,\varepsilon}&=(1-\varepsilon)a_u,\\
\|\widehat\rho_{u,\varepsilon}-\widehat\Gamma_{u,\varepsilon}\|_1
&=(1-\varepsilon)\|\rho_u-\Gamma_u\|_1.
\end{aligned}
$$

The entropy identity uses identical block weights in source and reference and subtracts the unchanged output entropy $D(X_u\Vert S_u)$. The score is exactly $(1-\varepsilon)\|\rho_u-\Gamma_u\|_1^2/a_u$. Taking, for example, $\varepsilon=u$ and then $u\downarrow0$ proves physical sharpness with fixed dimensions. Every evaluated state has $u,\varepsilon>0$. $\square$

The same-output completion in (469.6) is an exact version of the support-completion argument in `likelihood-centralizer.txt`. Its block mechanism will also be used, with different seed states, in §476.

## 470. Centralizing both states: a coefficient-two sector

**Theorem 470.1 (two actual likelihood commutations).** In Definition 467.1 assume

$$
[C,\rho]=0,\qquad [C,\sigma]=0.
\tag{470.1}
$$

Then, even if $[\rho,\sigma]\ne0$,

$$
D(\rho\Vert\Gamma)\le a,
\qquad \|\rho-\Gamma\|_1^2\le2a,
\qquad -2\log f(\rho,\Gamma)\le a.
\tag{470.2}
$$

The coefficient two in this sector is sharp. It does not assert that an unrestricted retained-dimension constant equals two.

Proof. For faithful $\rho$ the actual $C$ is positive definite. Each logarithm can be split using exactly the commutation it requires:

$$
\log Z=\log\rho+\log C,
\qquad \log\Gamma=\log\sigma+\log C.
$$

No commutation between $\log\rho$ and $\log\sigma$ is needed. Proposition 468.1 now reads

$$
a\ge\operatorname{Tr}\rho(\log\rho-\log\sigma-\log C)
=D(\rho\Vert\Gamma).
$$

Pinsker and the entropy–fidelity inequality in (467.3) prove the remaining bounds.

For singular $\rho$ use (468.4). Both commutations in (470.1) imply that $C_\varepsilon$ commutes with $\rho_\varepsilon$ and with $\sigma$. Apply the faithful proof, then use lower semicontinuity of $D(\rho_\varepsilon\Vert\Gamma_\varepsilon)$ and continuity of $a_\varepsilon$, fidelity and trace norm. This proves all supported cases.

For sharpness let $\sigma=I_2/2$, $\rho=\operatorname{diag}(1/2+v,1/2-v)$, and let $\Phi$ be any fixed-output preparation channel. Then $C=I$, $\Gamma=\sigma$ and

$$
a=D(\rho\Vert\sigma)=2v^2+O(v^4),\qquad
\|\rho-\Gamma\|_1^2=4v^2.
$$

Their quotient tends to two as $v\to0$, with faithful inputs for $|v|<1/2$. $\square$

**Proposition 470.2 (noncommuting inputs and noncommuting actual outputs in the sector).** Let $\mathcal H=\bigoplus_j\mathcal H_j$, let $P_j$ be the block projections, and choose faithful conditional densities $r_j,s_j$ and positive probability vectors $p,q$. Put

$$
\rho=\bigoplus_jp_jr_j,\qquad \sigma=\bigoplus_jq_js_j,
\qquad \Phi(B)=\sum_j\operatorname{Tr}(P_jB)\tau_j,
\tag{470.3}
$$

where each $\tau_j$ is an output density. This is an actual measure-and-prepare CPTP map. Its actual likelihood and return are

$$
\begin{aligned}
X&=\sum_jp_j\tau_j,&S&=\sum_jq_j\tau_j,\\
c_j&=\operatorname{Tr}(\tau_jS^{-1/2}XS^{-1/2}),&
C&=\bigoplus_jc_jI_{\mathcal H_j},\\
\Gamma&=\bigoplus_jq_jc_js_j.
\end{aligned}
$$

Thus (470.1) holds. The $r_j,s_j$ need not commute and neither need $X,S$.

Proof. The formula for $\Phi^*$ is $\Phi^*(M)=\bigoplus_j\operatorname{Tr}(\tau_jM)I_{\mathcal H_j}$, proving the assertions. To give exact faithful data, take two two-dimensional blocks and

$$
\begin{gathered}
p=(2/3,1/3),\qquad q=(1/3,2/3),\\
r_0=\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix},\quad
s_0=\operatorname{diag}(3/4,1/4),\\
r_1=\operatorname{diag}(2/5,3/5),\quad
s_1=\begin{pmatrix}1/2&-1/8\\-1/8&1/2\end{pmatrix},\\
\tau_0=\operatorname{diag}(4/5,1/5),\qquad
\tau_1=\begin{pmatrix}1/2&1/5\\1/5&1/2\end{pmatrix}.
\end{gathered}
\tag{470.4}
$$

These give

$$
X=\begin{pmatrix}7/10&1/15\\1/15&3/10\end{pmatrix},\qquad
S=\begin{pmatrix}3/5&2/15\\2/15&2/5\end{pmatrix},
\qquad [X,S]_{12}=1/25\ne0.
$$

Already $[r_0,s_0]\ne0$, so $[\rho,\sigma]\ne0$. The actual likelihood is nonscalar as well. For $A=\tau_0-\tau_1$, one has $X=S+A/3$ and

$$
c_0-c_1
=\tfrac13\operatorname{Tr}(A S^{-1/2}A S^{-1/2})
=\tfrac13\operatorname{Tr}\left[(S^{-1/4}A S^{-1/4})^2\right]>0.
$$

For a literal physical realization, choose Kraus operators $K_\ell$ for (470.3) and the isometry $Vv=\sum_\ell|\ell\rangle_E\otimes K_\ell v$. Then

$$
\operatorname{Tr}_E(VBV^*)=\Phi(B),\qquad
V^*(I_E\otimes M)V=\Phi^*(M).
$$

For the physical states $V\rho V^*,V\sigma V^*$ the supported likelihood is $VCV^*$, and the actual ordinary partial-trace return is $V\Gamma V^*$. All inequalities transport isometrically. These embedded states are faithful on their reference support; no full-ambient-faithfulness assertion is needed for this realization. $\square$

## 471. Scalar likelihood compression on a reference-invariant source support

**Theorem 471.1 (mixed-output extension of Theorem 464.1).** In Definition 467.1 let $P=\operatorname{supp}\rho$ and suppose

$$
[P,\sigma]=0,\qquad PCP=cP\quad\hbox{for some }c>0.
\tag{471.1}
$$

Put $s=\operatorname{Tr}(P\sigma)$, $\sigma_P=P\sigma P/s$ and $\gamma=sc$. Then $0<\gamma\le1$ and

$$
\begin{gathered}
P\Gamma P=\gamma\sigma_P,\qquad
f(\rho,\Gamma)=\sqrt\gamma\,f(\rho,\sigma_P),\\
a\ge D(\rho\Vert\sigma_P)-\log\gamma,\\
-2\log f(\rho,\Gamma)\le a,\qquad
\|\rho-\Gamma\|_1^2\le4(1-e^{-a})\le4a.
\end{gathered}
\tag{471.2}
$$

The actual output $X$ may be mixed of any rank. The assumption is a scalar compression of the actual $C$, and does not require that $C$ globally commute with $\rho$ or with $\sigma$.

Proof. Since $\sqrt\rho$ is supported on $P$, (471.1) gives $Z=c\rho$ and $D(\rho\Vert Z)=-\log c$. Since $P$ reduces $\sigma$,

$$
D(\rho\Vert\sigma)=D(\rho\Vert\sigma_P)-\log s.
$$

Proposition 468.1 yields the middle inequality in (471.2). The same reduction implies that $P$ commutes with $\sqrt\sigma$, so

$$
P\Gamma P=P\sqrt\sigma P\,C\,P\sqrt\sigma P
=cP\sigma P=\gamma\sigma_P.
$$

Its trace is $\gamma$ and $\Gamma$ is a density, proving $\gamma\le1$. Sandwiching $\Gamma$ by $\sqrt\rho$ gives the exact fidelity factor in (471.2). In particular no cross-support entry of $\Gamma$ has been discarded in computing the physical fidelity. Finally,

$$
-2\log f(\rho,\Gamma)
=-\log\gamma-2\log f(\rho,\sigma_P)
\le-\log\gamma+D(\rho\Vert\sigma_P)\le a.
$$

Fuchs–van de Graaf finishes the proof. $\square$

**Proposition 471.2 (a sufficient erasure condition, including pure output).** A sufficient condition for $PCP=cP$ is

$$
\Phi(A)=\operatorname{Tr}(A)X
\quad\hbox{for every operator }A=PAP.
\tag{471.3}
$$

Under this condition,

$$
P\Phi^*(B)P=\operatorname{Tr}(XB)P,\qquad
c=\operatorname{Tr}(X S^{-1/2}X S^{-1/2})>0.
\tag{471.4}
$$

If the actual $X$ is pure, (471.3) follows automatically. Thus, under the same invariant-support assumption $[P,\sigma]=0$, Theorem 471.1 contains Theorem 464.1 and also covers mixed outputs under the explicit condition (471.1) or (471.3).

Proof. Equation (471.4) is trace duality applied to (471.3), followed by $B=M$. Positivity of $c$ follows because $S^{-1/4}XS^{-1/4}$ is a nonzero positive matrix and $c$ is the trace of its square.

For the pure-output assertion, each positive $A=PAP$ obeys $A\le k\rho$ for some finite $k$, because $\rho$ is faithful on $P$. Positivity gives $0\le\Phi(A)\le kX$. A positive matrix dominated by a rank-one matrix is a nonnegative multiple of it, and trace preservation fixes that multiple to $\operatorname{Tr}A$. Linearity gives (471.3) for all supported operators. For mixed $X$, (471.3) is a genuine additional condition; the rank of $X$ alone does not imply it. A channel preparing any fixed mixed density on all inputs provides the simplest mixed-output example. $\square$

## 472. An exact Sylvester identity for the actual amplitude

**Lemma 472.1 (identity, signed budget and fidelity).** In Definition 467.1 put

$$
L=\sqrt\rho\sqrt C,\qquad
H=\tfrac12(L+L^*),\qquad
J=\frac{L-L^*}{2i},\qquad
B=\sqrt{LL^*}=\sqrt Z.
\tag{472.1}
$$

Assume $H>0$ on $\mathcal H_\sigma$. Let $W$ be the unique solution of

$$
HW+WH=\sqrt\sigma,
\qquad E=B-H.
$$

Then $W>0$, and the following are exact identities:

$$
\begin{aligned}
W&=\int_0^\infty e^{-uH}\sqrt\sigma e^{-uH}\,du,\\
HE+EH&=J^2+i[J,H]-E^2,\\
\operatorname{Tr}\sqrt\sigma(B-H)
&=\operatorname{Tr}WJ^2+i\operatorname{Tr}[H,W]J
-\operatorname{Tr}WE^2.
\end{aligned}
\tag{472.2}
$$

The signed real number and its positive part

$$
b_{\rm Syl}=\operatorname{Tr}WJ^2+i\operatorname{Tr}[H,W]J,
\qquad \beta=(b_{\rm Syl})_+
\tag{472.3}
$$

satisfy

$$
f(\rho,\Gamma)\ge(e^{-a/2}-\beta)_+.
\tag{472.4}
$$

These quantities use the actual $C$. In particular $J$ is the anti-Hermitian part of $\sqrt\rho\sqrt C$, whereas $d$ in Corollary 468.3 contains $[\sqrt\sigma,\sqrt\rho]\sqrt C$.

Proof. In an eigenbasis of $H$ the Sylvester operator $W\mapsto HW+WH$ multiplies entry $(j,k)$ by the positive number $h_j+h_k$, giving uniqueness. The integral converges and solves the equation by differentiation under the integral. It is positive definite because $\sqrt\sigma>0$ on the input reference support.

Since $L=H+iJ$,

$$
B^2=LL^*=(H+iJ)(H-iJ)=H^2+J^2+i[J,H].
$$

Expanding $B^2=(H+E)^2$ gives the second identity of (472.2). Trace pairing with $W$ gives the last identity, since

$$
\operatorname{Tr}W(HE+EH)=\operatorname{Tr}\sqrt\sigma E,
\qquad \operatorname{Tr}W[J,H]=\operatorname{Tr}[H,W]J.
$$

The last summand $\operatorname{Tr}WE^2$ is nonnegative. Also the second term defining $b_{\rm Syl}$ is real: $[H,W]$ is anti-Hermitian and $J$ is Hermitian. Thus

$$
\operatorname{Tr}\sqrt\sigma(B-H)\le b_{\rm Syl}\le\beta.
$$

The actual fidelity amplitude (468.7), cyclicity and taking a real part give

$$
f(\rho,\Gamma)
\ge\operatorname{Re}\operatorname{Tr}\sqrt\rho\sqrt\sigma\sqrt C
=\operatorname{Tr}\sqrt\sigma H.
$$

Lemma 468.2 gives $\operatorname{Tr}\sqrt\sigma B\ge e^{-a/2}$. Subtracting the preceding budget proves (472.4), with the positive part justified by nonnegativity of fidelity. $\square$

**Proposition 472.2 (quadratic branch and a general explicit estimate).** Under Lemma 472.1, if $[H,\sigma]=0$ then

$$
[H,W]=0,\qquad
\beta=b_{\rm Syl}
=\tfrac12\operatorname{Tr}\sqrt\sigma H^{-1}J^2\ge0.
\tag{472.5}
$$

For arbitrary $H\ge hI$ with $h>0$,

$$
\beta\le
\frac{\|\sqrt\sigma\|_\infty\|J\|_2^2
+\|[H,\sqrt\sigma]\|_2\|J\|_2}{2h}.
\tag{472.6}
$$

Here $\|\cdot\|_2$ is Hilbert–Schmidt norm. The first expression is quadratic in $J$; the second displays explicitly the extra term when the indicated commutation is absent.

Proof. If $[H,\sigma]=0$, functional calculus and the integral imply $W=\sqrt\sigma H^{-1}/2$, proving (472.5). For (472.6), the integral gives $\|W\|_\infty\le\|\sqrt\sigma\|_\infty/(2h)$, and

$$
H[H,W]+[H,W]H=[H,\sqrt\sigma].
$$

Entrywise inversion in an eigenbasis of $H$ gives
$\|[H,W]\|_2\le\|[H,\sqrt\sigma]\|_2/(2h)$.
Apply these bounds to $\operatorname{Tr}WJ^2$ and use Hilbert–Schmidt Cauchy–Schwarz on $\operatorname{Tr}[H,W]J$. The resulting nonnegative upper bound also bounds the positive part of $b_{\rm Syl}$. $\square$

## 473. The conditional coefficient-six estimate and a noncommuting fixture

**Corollary 473.1 (a sufficient Sylvester budget for six).** Under Lemma 472.1 suppose

$$
0<a<2/3,\qquad \beta\le a/4.
\tag{473.1}
$$

Then

$$
\|\rho-\Gamma\|_1^2\le6a.
\tag{473.2}
$$

For $a\ge2/3$, (473.2) holds for every pair of density matrices $\rho,\Gamma$ by their trace diameter. If $a\downarrow0$ along models satisfying Lemma 472.1 and $\beta=o(a)$, then

$$
\|\rho-\Gamma\|_1^2\le(4+o(1))a.
\tag{473.3}
$$

Proof. Under (473.1) the number $q=e^{-a/2}-\beta$ is positive: it is at least $e^{-1/3}-1/6>0$. By (472.4) and Fuchs–van de Graaf,

$$
\begin{aligned}
\tfrac14\|\rho-\Gamma\|_1^2
&\le1-q^2\\
&=1-e^{-a}+2\beta e^{-a/2}-\beta^2\\
&\le a+2\beta\le3a/2.
\end{aligned}
$$

The diameter bound is $\|\rho-\Gamma\|_1^2\le4$. The same calculation gives (473.3) when $\beta=o(a)$. At $a=0$, if the lemma applies and $\beta=0$, (472.4) directly gives $\rho=\Gamma$. $\square$

**Proposition 473.2 (the quadratic branch permits both noncommutations).** For qubit diagonal pinching take

$$
\sqrt\rho=\begin{pmatrix}7/10&1/10\\1/10&7/10\end{pmatrix},
\qquad
\sigma=\begin{pmatrix}4/5&-9/70\\-9/70&1/5\end{pmatrix}.
\tag{473.4}
$$

These are faithful densities after squaring the displayed $\sqrt\rho$. Their actual likelihood satisfies $[\rho,C]\ne0$ and their inputs satisfy $[\rho,\sigma]\ne0$. Nevertheless $H>0$, $[H,\sigma]=0$ and $J\ne0$ in (472.1). Thus the exact quadratic branch (472.5) is not restricted to either input commutation or source–likelihood commutation.

Proof. Squaring gives $\rho_{11}=\rho_{22}=1/2$ and $\rho_{12}=7/50$. Its eigenvalues are $16/25,9/25$. Also $\det\sigma=703/4900>0$. For this actual channel,

$$
X=\operatorname{diag}(1/2,1/2),\quad
S=\operatorname{diag}(4/5,1/5),\quad
\sqrt C=\sqrt{5/8}\operatorname{diag}(1,2).
$$

Writing $k=\sqrt{5/8}$ gives

$$
H=k\begin{pmatrix}7/10&3/20\\3/20&7/5\end{pmatrix},
\qquad
J=k\begin{pmatrix}0&-i/20\\i/20&0\end{pmatrix}.
$$

The determinant of $H/k$ is $383/400>0$, so $H>0$. Its commutator with $\sigma$ has off-diagonal entry
$(-7/10)(-9/70)+(3/20)(-3/5)=0$, and diagonal entries zero. The nonzero off-diagonal of $\rho$ and the distinct diagonals of $C$ give $[\rho,C]\ne0$. Also $[\rho,\sigma]_{12}=-21/250\ne0$.

The basis-copy isometry $V_0$ from §469 realizes this same pinching as a partial trace on the reference support and preserves the actual $C$ and all these quantities. This fixture verifies the hypotheses of (472.5). Application of the numerical coefficient six still requires its separate budget condition (473.1), or another sufficient estimate for that condition; the fixture alone is not a replacement for the budget. $\square$

## 474. One ordinary decoder on products and recomputed benchmark labels

**Corollary 474.1 (the same reverse at every copy count).** Let $\mathcal R$ be the actual ordinary map in Definition 467.1. If Theorem 469.1 or Theorem 471.1 applies, then for every positive integer $N$,

$$
h(\rho^{\otimes N},\mathcal R^{\otimes N}(X^{\otimes N}))
\le\sqrt{1-e^{-Na}}.
\tag{474.1}
$$

Under Theorem 470.1 the right side can be replaced by

$$
\min\{1,\sqrt{Na/2},\sqrt{1-e^{-Na}}\}.
\tag{474.2}
$$

Under Lemma 472.1, put $q=(e^{-a/2}-\beta)_+$. Then the corresponding bound is

$$
h(\rho^{\otimes N},\mathcal R^{\otimes N}(X^{\otimes N}))
\le\sqrt{1-q^{2N}}.
\tag{474.3}
$$

Proof. The recovered source is exactly $\Gamma^{\otimes N}$. Root fidelity is multiplicative, so Fuchs–van de Graaf proves (474.1) and (474.3). In the double-centralizer sector, relative entropy is additive and $D(\rho^{\otimes N}\Vert\Gamma^{\otimes N})\le Na$; Pinsker supplies the extra bound in (474.2). The one-copy map is the same throughout. $\square$

**Proposition 474.2 (exact physical benchmark and direction of the risk bound).** For the physical environment compressor

$$
\Phi=T\otimes\mathrm{id}_R:E_0\otimes R\longrightarrow F_0\otimes R,
$$

define the actual retained marginals and recomputed benchmarks by

$$
\begin{aligned}
P_R&=\operatorname{Tr}_{E_0}\rho,&Q_R&=\operatorname{Tr}_{E_0}\sigma,
&L_R&=Q_R^{-1/2}P_RQ_R^{-1/2},\\
Y&=\sqrt\sigma(I_{E_0}\otimes L_R)\sqrt\sigma,
&Y_1&=\sqrt S(I_{F_0}\otimes L_R)\sqrt S.
\end{aligned}
$$

Then $Y,Y_1$ are densities and the same ordinary map satisfies

$$
\mathcal R(Y_1)=Y.
\tag{474.4}
$$

Let $\varepsilon_N$ be any applicable bound in (474.1)–(474.3). For the experiments

$$
\mathsf O_N=(\rho^{\otimes N},Y^{\otimes N}),\qquad
\mathsf C_N=(X^{\otimes N},Y_1^{\otimes N}),
$$

every finite decision problem with losses in $[0,1]$ and source prior $\pi\in[0,1]$ has optimal risks satisfying

$$
r_{\mathsf C_N}\le r_{\mathsf O_N}+\pi\varepsilon_N.
\tag{474.5}
$$

Proof. Both benchmark traces are $\operatorname{Tr}Q_RL_R=1$. In substituting $Y_1$ into $\mathcal R$, the intermediate sandwich is $P_S(I_{F_0}\otimes L_R)P_S$. Each Kraus image of the input reference support lies in $P_S\mathcal K$, so these projections may be removed between the outside $\sqrt\sigma$ factors. Finally trace preservation of $T$ gives

$$
\Phi^*(I_{F_0}\otimes L_R)=I_{E_0}\otimes L_R,
$$

which proves (474.4), including singular references. Tensor powers recover the benchmark label exactly. Pull any decision POVM on the original carrier back by $\mathcal R^{\otimes N}$. The benchmark conditional loss is unchanged, and the source conditional loss changes by at most $\varepsilon_N$. Weighting by $\pi$ and taking infima proves (474.5). The benchmark used here is the actual recomputation $Y_1$; a general forward image $\Phi(Y)$ need not equal it. $\square$

For clarity about scales, put

$$
\Delta=D(\rho\Vert\sigma)-D(P_R\Vert Q_R),\quad
\Delta_T=D(X\Vert S)-D(P_R\Vert Q_R),\quad
a=\Delta-\Delta_T.
$$

On bounded $N\Delta$ windows with $\Delta\downarrow0$, $a=o(\Delta)$ suffices in the exact sectors of §§469–471. In the Sylvester sector, $a+\beta=o(\Delta)$ suffices, since for $q=e^{-a/2}-\beta>0$ one has $1-q^2\le a+2\beta$, and $1-q^{2N}\le N(1-q^2)$. These are consequences under the stated hypotheses, not an unrestricted approximation theorem.

## 475. The exact rational seed and what its certificate proves

**Proposition 475.1 (faithful binary seed for a linear fidelity gap).** Let $\Phi_0$ be diagonal pinching in the qubit coordinate basis and set

$$
\rho_0=\frac1{10000}\begin{pmatrix}2003&3996\\3996&7997\end{pmatrix},
\qquad
\sigma_0=\frac1{10006}\begin{pmatrix}10001&-102\\-102&5\end{pmatrix}.
\tag{475.1}
$$

These are faithful noncommuting densities. Their exact actual data are

$$
\begin{gathered}
p=(2003/10000,7997/10000),\qquad
q=(10001/10006,5/10006),\\
X_0=\operatorname{diag}p,\qquad S_0=\operatorname{diag}q,\qquad
H_0=\begin{pmatrix}100&-1\\-1&2\end{pmatrix},\\
\sqrt{\sigma_0}=H_0/\sqrt{10006},\qquad
C_0=T_0=10006\operatorname{diag}(p_0/10001,p_1/5),\\
\Gamma_0=\sqrt{\sigma_0}T_0\sqrt{\sigma_0}
=H_0\operatorname{diag}(p_0/10001,p_1/5)H_0.
\end{gathered}
\tag{475.2}
$$

Write

$$
a_0=D(\rho_0\Vert\sigma_0)-D(X_0\Vert S_0),\quad
f_0=f(\rho_0,\Gamma_0),\quad
d_0=\|[\sqrt{\sigma_0},\sqrt{\rho_0}]\sqrt{T_0}\|_1.
$$

Then the following strict rational enclosures hold:

$$
\frac{7465}{10000}<a_0<\frac{7466}{10000},\qquad
\frac{5852}{10000}<f_0<\frac{5853}{10000},\qquad
15<d_0<16.
\tag{475.3}
$$

In particular, for $b_0=1-f_0$,

$$
b_0-a_0/2>1/40,\qquad b_0/a_0>1/2.
\tag{475.4}
$$

Proof. The trace and determinant checks are exact. The eigenvalues of $\rho_0$ are $1999/2000,1/2000$, and

$$
\det\sigma_0=39601/10006^2>0,
\qquad H_0^2=\begin{pmatrix}10001&-102\\-102&5\end{pmatrix}.
$$

The positive definite $H_0$ is therefore the asserted square-root numerator. Direct multiplication shows $[\rho_0,\sigma_0]\ne0$. Equations (475.2) follow from the actual pinching adjoint. The return is a positive density because its trace is $p_0+p_1=1$.

For the enclosures (475.3) we use the existing finite rational certificate, specifically `exact_certificate()` in `petz-proof/rational-certificate.py`, whose SHA-256 is recorded in §478. It checks these exact matrices and all three strict rational bounds by integer and rational arithmetic. Here are the scalar identities and enclosure rules, so that the cited calculation has a specified mathematical scope.

For positive two-by-two densities, the fidelity identity is

$$
f_0^2=\operatorname{Tr}(\rho_0\Gamma_0)
+2\sqrt{\det\rho_0\det\Gamma_0}.
\tag{475.5}
$$

If

$$
r=\sqrt{((\sigma_0)_{11}-(\sigma_0)_{22})^2
+4(\sigma_0)_{12}^2},\qquad \lambda_\pm=(1\pm r)/2,
$$

spectral calculus gives

$$
\operatorname{Tr}\rho_0\log\sigma_0
=\tfrac12\log\det\sigma_0
+\frac{\operatorname{Tr}(\rho_0\sigma_0)-1/2}{r}
\log(\lambda_+/\lambda_-).
\tag{475.6}
$$

Together with the exact eigenvalues of $\rho_0$ and the classical value $D(p\Vert q)$, this computes $a_0$. Formula (469.5) computes $\sqrt{\rho_0}$. For the real two-by-two matrix
$K=[\sqrt{\sigma_0},\sqrt{\rho_0}]\sqrt{T_0}$, one uses

$$
\|K\|_1^2=\operatorname{Tr}(KK^*)+2|\det K|
\tag{475.7}
$$

to compute $d_0$.

Every square root is enclosed between adjacent rationals with denominator $10^{36}$ by integer square-root arithmetic. For $1\le u\le2$, putting $z=(u-1)/(u+1)$ gives

$$
\log u=2\sum_{j=0}^{n-1}\frac{z^{2j+1}}{2j+1}+R_n,
\qquad
0\le R_n\le\frac{2z^{2n+1}}{(2n+1)(1-z^2)}.
\tag{475.8}
$$

The certificate takes $n=48$ and reduces other positive rational arguments by powers of two, enclosing $\log2$ in the same way. Monotonicity encloses logarithms and square roots of rational intervals. Rational interval addition, multiplication and division then evaluate (475.5)–(475.7). In particular the strict assertions in (475.3) are exact rational comparisons, not decimal output from a sampled search. The interval assertions in that existing function were rerun for this draft; `certificate-check.json` in the runner records that successful execution. Neither its repository-pinning entry point nor its numerical supplement was invoked.

Finally, (475.3) already implies

$$
1-f_0-a_0/2>1-5853/10000-7466/20000
=414/10000>1/40,
$$

proving (475.4). $\square$

The certificate supports precisely this seed and these strict numerical inequalities. The physical lift and the all-small-parameter statements that follow are proved algebraically; they are not inferred from a numerical scan of physical states.

## 476. Two complementary blocks with the same actual output marginals

**Theorem 476.1 (faithful retained-qubit realization).** Fix the seed of §475. On $E\otimes R=\mathbb C^2\otimes\mathbb C^2$ let

$$
V_0|j\rangle=|j\rangle_E\otimes|j\rangle_R,
\qquad
V_1|j\rangle=|1-j\rangle_E\otimes|j\rangle_R,
\qquad j=0,1.
\tag{476.1}
$$

For every $0<t<1$ define the actual physical input densities

$$
\begin{aligned}
\rho_t&=tV_0\rho_0V_0^*+(1-t)V_1X_0V_1^*,\\
\sigma_t&=tV_0\sigma_0V_0^*+(1-t)V_1S_0V_1^*.
\end{aligned}
\tag{476.2}
$$

Use the fixed physical channel $\Phi=\operatorname{Tr}_E$. The states are faithful on the whole four-dimensional carrier and are noncommuting. Their actual retained states are exactly $X_0,S_0$ for every $t$, so the actual adjoint likelihood is

$$
C_t=I_E\otimes T_0.
\tag{476.3}
$$

Their actual ordinary return, entropy loss, fidelity and root-commutator budget obey

$$
\begin{aligned}
\Gamma_t
&=\sqrt{\sigma_t}(I_E\otimes T_0)\sqrt{\sigma_t}
=tV_0\Gamma_0V_0^*+(1-t)V_1X_0V_1^*,\\
a_t=\Delta_t
&=D(\rho_t\Vert\sigma_t)-D(X_0\Vert S_0)=t a_0,\\
f_t:=f(\rho_t,\Gamma_t)&=1-t+t f_0=1-tb_0,\\
d_t:=\|[\sqrt{\sigma_t},\sqrt{\rho_t}]\sqrt{C_t}\|_1&=t d_0,\\
\|\rho_t-\Gamma_t\|_1&=t\|\rho_0-\Gamma_0\|_1.
\end{aligned}
\tag{476.4}
$$

Thus this is a fixed retained qubit and a fixed environment qubit with faithful ambient inputs, not only a supported realization of a three-coordinate channel.

Proof. The ranges of $V_0,V_1$ are the orthogonal subspaces spanned by $\{|00\rangle,|11\rangle\}$ and $\{|10\rangle,|01\rangle\}$. They exhaust the product. For either isometry and every two-by-two matrix $B$,

$$
\operatorname{Tr}_E(V_iBV_i^*)=\operatorname{diag}(B_{00},B_{11}).
\tag{476.5}
$$

Indeed an off-diagonal $|j\rangle\langle k|$ has orthogonal environment coordinates for $j\ne k$. In particular the first source block and the second source block have the same output $X_0$, while the two reference blocks have the same output $S_0$. This proves the actual marginal identities without an approximation or a limiting reset.

Each seed block and each diagonal block is positive definite, and both weights are positive. Thus $\rho_t,\sigma_t$ are faithful on the full product. Their commutator on the first block is $t^2V_0[\rho_0,\sigma_0]V_0^*\ne0$; the second block commutes.

Because $T_0$ is diagonal, $I_E\otimes T_0$ preserves both block ranges and restricts to $T_0$ on each. Applying the block square-root formula to $\sigma_t$ proves the first line of (476.4), since $\sqrt{S_0}T_0\sqrt{S_0}=X_0$ on the second block.

For positive blocks with the same source and reference weight $w$, the two $\log w$ terms in relative entropy cancel. Therefore

$$
D(\rho_t\Vert\sigma_t)
=tD(\rho_0\Vert\sigma_0)+(1-t)D(X_0\Vert S_0).
$$

Subtracting the unchanged actual output entropy proves $a_t=ta_0$. Here $\Phi$ is the retained partial trace itself, so its compression loss is precisely the true physical loss $\Delta_t$.

Root fidelity of equally weighted orthogonal block pairs is the weighted sum of their root fidelities. The second block in the return is exactly $X_0$, so this gives $f_t=tf_0+(1-t)$. The two physical square roots have factors $\sqrt t$ on the first block and $\sqrt{1-t}$ on the second. Their commutator is consequently $tV_0[\sqrt{\sigma_0},\sqrt{\rho_0}]V_0^*$, with zero second block. Multiplication by $\sqrt{C_t}$ restricts to $\sqrt{T_0}$ and preserves that block, giving $d_t=td_0$. Finally the residual has only its first block, equal to $tV_0(\rho_0-\Gamma_0)V_0^*$. Trace-norm additivity on orthogonal blocks proves the last identity. $\square$

## 477. Linear fidelity loss, order of limits and the vanishing trace score

**Theorem 477.1 (failure of a uniform quadratic fidelity correction).** For the faithful physical family in Theorem 476.1,

$$
\begin{gathered}
\Delta_t=a_t\downarrow0,\qquad
d_t^2=o(\Delta_t),\qquad
\frac{d_t}{\Delta_t}=\frac{d_0}{a_0},\\
e^{-\Delta_t/2}-f_t>t/40,\qquad
-2\log f_t-\Delta_t>t/20.
\end{gathered}
\tag{477.1}
$$

For every fixed $K\ge0$, all sufficiently small positive $t$ violate both proposed bounds

$$
f_t\ge e^{-\Delta_t/2}-K d_t^2,
\qquad
-2\log f_t\le\Delta_t+K d_t^2.
\tag{477.2}
$$

More generally either proposed bound fails with its correction replaced by any function $\omega(d_t)=o(d_t)$. At $K=1$, $t=1/20000$ is an explicit rational physical counterexample for both bounds in (477.2).

Proof. All scaling identities are exact in (476.4), and $a_0>0$. Since $e^{-x}\ge1-x$,

$$
e^{-ta_0/2}-(1-tb_0)
\ge t(b_0-a_0/2)>t/40.
$$

Also $-\log(1-y)\ge y$ for $0\le y<1$, so

$$
-2\log(1-tb_0)-ta_0
\ge t(2b_0-a_0)>t/20.
$$

Here $0<b_0<1$ and $0<t<1$. Since $d_0<16$, $Kd_t^2<256Kt^2$. For $K>0$ it suffices to take

$$
0<t<\min\{1,1/(10240K)\}.
\tag{477.3}
$$

This makes the quadratic correction smaller than $t/40$ and hence smaller than both strict gaps. The case $K=0$ follows directly from the gaps. The rational value $t=1/20000$ meets (477.3) for $K=1$. Its two input densities in (476.2) have exact rational entries and remain faithful on the entire product.

Finally $d_t=td_0$ with $d_0>0$, so $\omega(d_t)/t\to0$. The two positive lower bounds proportional to $t$ therefore also exclude every correction $o(d_t)$. $\square$

**Corollary 477.2 (the product limit uses the actual loss).** Fix $\Lambda\in(0,\infty)$ and choose integers $N=N(t)$ such that $N\Delta_t\to\Lambda$ as $t\downarrow0$. Then

$$
\begin{aligned}
f(\rho_t^{\otimes N},\Gamma_t^{\otimes N})
&=(1-tb_0)^N\longrightarrow
\exp[-\Lambda b_0/a_0]
<e^{-\Lambda/2},\\
Nd_t^2&\longrightarrow0.
\end{aligned}
\tag{477.4}
$$

In particular the same ordinary reverse has a positive limiting lower bound on its product half trace error:

$$
\liminf_{t\downarrow0}h(\rho_t^{\otimes N},\Gamma_t^{\otimes N})
\ge1-\exp[-\Lambda b_0/a_0]>0.
\tag{477.5}
$$

Proof. The hypothesis gives $Nt\to\Lambda/a_0$ and $Nt^2\to0$. Thus

$$
N\log(1-tb_0)=-Ntb_0+O(Nt^2)\longrightarrow-\Lambda b_0/a_0.
$$

Root fidelity multiplies, and $b_0/a_0>1/2$ by (475.4), proving the strict comparison. Also $Nd_t^2=Nt^2d_0^2\to0$. The lower Fuchs–van de Graaf inequality gives (477.5). $\square$

**Proposition 477.3 (the squared trace score tends to zero).** In this same obstruction,

$$
\frac{\|\rho_t-\Gamma_t\|_1^2}{\Delta_t}
=t\frac{\|\rho_0-\Gamma_0\|_1^2}{a_0}
\longrightarrow0.
\tag{477.6}
$$

Consequently this family does not give a positive limiting trace score, a score above six, or an unrestricted conclusion about $C(2)$ or $C(3)$.

Proof. Substitute the last and second identities of (476.4). The finite seed residual has trace norm at most two, and $a_0>0$. $\square$

The order of limits is part of these assertions. First fix the exact faithful seed (475.1), its actual binary measurement outputs and its actual ordinary return. Next form (476.2) for each positive $t$ and evaluate its actual partial-trace map, entropy and fidelity. Only then send $t\downarrow0$; in the product assertion simultaneously choose integers with $Nta_0\to\Lambda$. No entropy or inverse is evaluated at the singular endpoint $t=0$, and no limiting Petz map at that endpoint replaces the actual maps at positive $t$. There is no extra ambient-faithfulness regularization parameter in this obstruction. For $K=1$ the finite rational choice is made before any limit.

This is an obstruction to the entropy–fidelity coefficient with a uniform sublinear-in-$d$ correction. It does not refute a criterion that assumes both $a=o(\Delta)$ and $d^2=o(\Delta)$: in this family $a=\Delta$ exactly. It also does not refute the conditional Sylvester estimate, whose budget is $\beta$ under $H>0$, not the square of $d$. The product fidelity gap and the vanishing one-copy squared trace score are simultaneous features of the same actual states.

## 478. Sources, mathematical boundaries and verification status

The supplied mathematical contributions are attributed to their source manuscripts. The present text supplies statement boundaries, supported-channel details, connected ordinary proofs and the explicitly stated limits. No literature-priority claim is made. In the template's terminology, these deductions are `repo-derived`; the standard inequalities listed below are `literature-attested` within their stated scopes.

The persistent source root is
`/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-q61-exact-scales-20261206/petz-proof`.

| Source under that root | Precise use in this continuation |
| --- | --- |
| `likelihood-centralizer.txt`, “Proof of the upper bound” and “Sharpness” | Theorem 469.1, the pinching asymptotics in Proposition 469.2, and the supported physical realization. The same-output faithful completion in (469.6) is proved explicitly here. |
| `worker-proof.txt`, §1 | Proposition 468.1, the preparation-channel proof, the singular-source extension, and Corollary 468.3. That manuscript also credits continuation V, Theorem 462.1 and continuation I, Theorem 59.2. |
| `worker-proof.txt`, §2, Theorem A | Theorem 470.1, the measure-and-prepare sector, and the fixed-reverse product consequence. |
| `worker-proof.txt`, §3, Theorem B | Theorem 471.1 and the mixed-output erasure condition extending continuation V, Theorem 464.1. |
| `quadratic-budget.txt` | The exact identities in §472, the conditional coefficient-six estimate and the rational noncommuting fixture in §473. |
| `worker-proof.txt`, §4, equations (8)–(11) | The exact rational seed, exact return, interval bounds and positive fidelity surplus in §475. |
| `physical-coescape-qubit.txt` | The two complementary physical blocks, identical marginals, faithful ambient realization and exact dilution identities in §476; the obstruction, product limit and vanishing trace score in §477. |
| `worker-proof.txt`, §5, equations (12)–(15) | The earlier three-coordinate dilution and its limit logic. Its retained-dimension-three and supported-faithfulness limitations are not attributed to that construction as if they were qubit conclusions; the qubit strengthening is proved in §476 from the separate supplied manuscript. |
| `rational-certificate.py`, `exact_certificate()` and its scalar interval routines | The finite rational assertions (475.3), the seed surplus, and the $K=1$ finite margin. Its separate `numerical_sector()` is not a proof of the general theorems. |

The filenames in the older worker's prose use `replay.py` for its certificate. In the supplied current directory the exact certificate used here is `rational-certificate.py`; the current `replay.py` is a separate high-precision sharp-four pinching replay. The exact function cited above removes that filename ambiguity.

The source fingerprints read for this draft are:

| File | SHA-256 |
| --- | --- |
| `likelihood-centralizer.txt` | `f9e3d50394f19fc5a06ef5de37644c4c02147cb7db707c6b7e98e26216a3efbe` |
| `quadratic-budget.txt` | `557b5abcb0010997612c470ffe3a1cddaa103b802383c24d705b28cbc3a915e6` |
| `worker-proof.txt` | `ba57ef45a5554215a85d8750d61241e6bb50a59e8eb01c200ea78453fa028a5c` |
| `physical-coescape-qubit.txt` | `aa650b3ccedca008469e97fce6df35bdbf7eb53ce2aeb7ac89ebbcd18339eeb3` |
| `rational-certificate.py` | `d8e3b0f194e8c0f1acfd539c94d3dc5c10278c5049df0dc3438abebf1144a9ed` |

The prior published-theory input is
`/Users/macstudio/omega/trureturing-source-theories/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_V.md`,
with 4,985 lines and SHA-256
`03a191f9a8420c80f75ee6f9b89c41348f65b8a2d529c2445fcb567b03c8fa47`.
The older worker identifies its theory snapshot as `0642486f811acdb9457f158e973b59d0ca438b46`; that is its recorded source pin, not a new repository operation by this writer. The relevant published statements are Theorem 462.1, Proposition 463.1, Theorem 464.1, Corollary 465.1 and the decoder identity in §421. All new deductions needed here have been written out, so their proofs do not require the reader to reconstruct those earlier proofs.

| Standard reference | Exact mathematical role |
| --- | --- |
| G. Lindblad, “Completely positive maps and entropy inequalities,” Communications in Mathematical Physics 40 (1975), 147–151, DOI: `10.1007/BF01609396` | Finite-dimensional CPTP data processing for Umegaki relative entropy, used twice in Proposition 468.1. Unnormalized-reference use follows by the normalization argument stated here. |
| P. J. Forrester and C. J. Thompson, “The Golden–Thompson inequality,” arXiv:`1408.2008` | The two-Hermitian-matrix trace inequality used in Lemma 468.2. It does not by itself identify the trace with the actual ordinary fidelity. |
| C. A. Fuchs and J. van de Graaf, “Cryptographic distinguishability measures for quantum-mechanical states,” IEEE Transactions on Information Theory 45 (1999), 1216–1227, DOI: `10.1109/18.761271`; arXiv:`quant-ph/9712042`, Theorem 1 | $1-f\le\|A-B\|_1/2\le\sqrt{1-f^2}$ in the root-fidelity convention, used for the actual ordinary return and its products. |
| J. Watrous, The Theory of Quantum Information, Cambridge University Press (2018), Theorem 5.38; `https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf` | Quantum Pinsker, converted to natural logarithms as in (467.3). The entropy–fidelity bound used here has also been proved directly in Lemma 467.2. |

The readable statement boundaries are as follows. Proposition 468.1 and Lemma 468.2 assume no commutation. Theorem 469.1 requires $[\rho,C]=0$ and has sharp trace coefficient four. Theorem 470.1 additionally requires $[\sigma,C]=0$ and has coefficient two. Theorem 471.1 requires reference-invariant source support and scalar compression of the actual likelihood. Lemma 472.1 requires $H>0$, and Corollary 473.1 additionally requires its small-loss budget; (472.5) is quadratic under $[H,\sigma]=0$. Theorem 476.1 and Theorem 477.1 concern the explicit faithful two-qubit family and a fidelity correction, with trace score tending to zero by Proposition 477.3. None of these statements is an unrestricted $C(2)$ or $C(3)$ result.

Production and verification boundary. This draft was prepared by one implementation runner using the supplied `theory-volume-template` skill. The four source manuscripts and the named prior theory sections were read, and the existing exact certificate function was executed with its rational assertions intact. Exact rational algebra also checked the physical marginals, likelihood restrictions, residual dilution and fixture commutators. The supplied high-precision pinching replay was executed as a numerical supplement to the sharpness proof; its last sampled ratio was about $3.999200776684$ at $u=10^{-8}$. This sample is not the proof of the limiting constant. No independent reviewer or multi-seat consensus is claimed. Standard references support the listed standard ingredients; the new sector and obstruction proofs are the displayed ordinary mathematics. No Lean run, repository edit, commit, network write, ingestion, formal acceptance or publication was performed. The owner retains approval, integration and delivery authority. The runner-owned draft and its exact-certificate evidence are retained in the attempt directory for that review; no worktree or build cache was created.

## 追加锚（本行以下为增补区）

## 479. Logarithmic budgets and the supported ordinary decoder

This append extends §§467–478 of *Ordinary Petz marginal noise and boundary testing, continuation VI*, at Theory revision `f52ca0fd47a76caac3a166927adf01453ddb9399`. It adds source-dependent logarithmic estimates, a decoder-only certificate valid on an entire marginal fibre, strict faithful physical examples, and a fixed-marginal obstruction to small source-dependent corrections. The coefficient-six conclusions below are sufficient-sector results. The original unrestricted retained-qubit problem $C(2)\le6$ remains open in this manuscript.

**Definition 479.1 (reference supports, entropy and testing conventions).** Let $\Phi:\mathcal B(\mathcal H)\to\mathcal B(\mathcal K)$ be a finite-dimensional CPTP map, let $\sigma$ be a density, and write

$$
P=\operatorname{supp}\sigma,\qquad S=\Phi(\sigma),\qquad Q=\operatorname{supp}S.
$$

All sources satisfy $\operatorname{supp}\rho\subseteq P$. The retained source $X=\Phi(\rho)$ is assumed positive definite on $Q$ throughout this append. Neither $\sigma$ nor $S$ need be faithful outside their reference supports. For a density $\omega$ and a positive, possibly unnormalized operator $A$, define

$$
D(\omega\Vert A)=\operatorname{Tr}\omega\log\omega-
\operatorname{Tr}\omega\log A,
\qquad
\operatorname{Tr}\omega\log\omega=\sum_{\lambda_i>0}\lambda_i\log\lambda_i.
\tag{479.1}
$$

The value is $+\infty$ if the support inclusion fails. The logarithm of $A$ is evaluated on its support. There is no added mass term $\operatorname{Tr}A-1$ in this convention. If $z=\operatorname{Tr}A>0$, then

$$
D(\omega\Vert A/z)=D(\omega\Vert A)+\log z.
\tag{479.2}
$$

Consequently this entropy need not be nonnegative when its second argument is unnormalized. All logarithms are natural. Write

$$
h(\omega,\eta)=\frac12\|\omega-\eta\|_1,
\qquad f(\omega,\eta)=\|\sqrt\omega\sqrt\eta\|_1.
\tag{479.3}
$$

Testing errors use half trace norm $h$; the coefficient-six estimate uses the squared, unhalved trace norm.

**Proposition 479.2 (support restriction and the actual decoder).** The restriction $\Phi_{P,Q}:\mathcal B(P)\to\mathcal B(Q)$ is CPTP. In the rest of this append $\Phi$ denotes this restriction and $\Phi^*$ its unital adjoint. Define

$$
\begin{aligned}
W&=S^{-1/2}XS^{-1/2},& C&=\Phi^*(W),\\
\mathcal R_\sigma(Y)&=\sqrt\sigma\,
\Phi^*(S^{-1/2}YS^{-1/2})\sqrt\sigma,
&\Gamma&=\mathcal R_\sigma(X)=\sqrt\sigma C\sqrt\sigma,\\
\Delta&=D(\rho\Vert\sigma)-D(X\Vert S).
\end{aligned}
\tag{479.4}
$$

Then $W,C,\Gamma$ are positive definite on their stated spaces, $\mathcal R_\sigma$ is CPTP, and

$$
\operatorname{Tr}\sigma C=\operatorname{Tr}SW=1,
\qquad \mathcal R_\sigma(S)=\sigma,\qquad \Delta\ge0.
\tag{479.5}
$$

These are the same physical return and reference recovery as before restriction.

Proof. Every positive input $Y$ supported on $P$ satisfies $Y\le c\sigma$ for some finite $c$, so $\Phi(Y)\le cS$ has support in $Q$. This proves that the restriction is trace preserving as well as completely positive. Its adjoint sends the identity of $Q$ to that of $P$. Since $W\ge\lambda_{\min}(W)I_Q>0$, one has $C\ge\lambda_{\min}(W)I_P>0$. Congruence by $\sqrt\sigma$ proves positivity of $\Gamma$. The trace identity

$$
\operatorname{Tr}\mathcal R_\sigma(Y)
=\operatorname{Tr}SS^{-1/2}YS^{-1/2}=\operatorname{Tr}Y
$$

proves trace preservation, and substitution of $S$ proves exact reference recovery. Positivity and the trace pairing give the remaining normalization identities; entropy data processing gives $\Delta\ge0$. $\square$

## 480. Source-dependent signed logarithmic estimates

**Theorem 480.1 (two source-dependent budgets).** In §479 suppose additionally that $\rho>0$ on $P$. Set

$$
\begin{aligned}
Z&=\sqrt\rho C\sqrt\rho,\\
R&=\operatorname{Tr}\rho(\log Z-\log\rho-\log C),\\
L&=\operatorname{Tr}\rho(\log\Gamma-\log\sigma-\log C),\\
J&=\log\operatorname{Tr}\rho C-\operatorname{Tr}\rho\log C,\\
\kappa&=R-L,\qquad \overline\kappa=J-L.
\end{aligned}
\tag{480.1}
$$

Then

$$
\begin{gathered}
0\le R\le J,\\
D(\rho\Vert\Gamma)\le\Delta+\kappa\le\Delta+\overline\kappa,\\
\|\rho-\Gamma\|_1^2\le2(\Delta+\kappa)
\le2(\Delta+\overline\kappa).
\end{gathered}
\tag{480.2}
$$

In particular, each of $\kappa\le2\Delta$, $\overline\kappa\le2\Delta$, or the pair $L\ge0$, $J\le2\Delta$, is sufficient for $\|\rho-\Gamma\|_1^2\le6\Delta$. No commutation or positivity of the Hermitian part $H=(\sqrt\rho\sqrt C+\sqrt C\sqrt\rho)/2$ is assumed.

Proof. For a faithful density $A$ and positive definite $B$, diagonalize $A^{-1/2}BA^{-1/2}=\sum_jc_jP_j$, put $u_j=\operatorname{Tr}AP_j$, and use the preparation channel with output states $\sqrt A P_j\sqrt A/u_j$. It sends the lists $(u_j)$ and $(c_ju_j)$ to $A$ and $B$. Normalize the second list if necessary and apply entropy data processing. By (479.2), the normalization masses cancel, giving

$$
D(A\Vert B)\le-\operatorname{Tr}A\log(A^{-1/2}BA^{-1/2}).
\tag{480.3}
$$

For completeness, the pre-commutation comparison from Proposition 468.1 follows directly from this fact. Put

$$
T=\sqrt X S^{-1/2}\sqrt X,\qquad
\Psi(Y)=\sqrt\rho\,\Phi^*(X^{-1/2}YX^{-1/2})\sqrt\rho.
$$

This map is CPTP because its trace identity uses $\Phi(\rho)=X$. It sends $X$ to $\rho$ and $T^2$ to $Z$. Apply data processing and then (480.3) with $A=X$, $B=\sqrt S$ to obtain

$$
\begin{aligned}
D(\rho\Vert Z)&\le D(X\Vert T^2),\\
D(X\Vert\sqrt S)&\le\operatorname{Tr}X\log T,\\
D(X\Vert T^2)&\le-D(X\Vert S).
\end{aligned}
$$

Thus the possibly signed complementary entropy satisfies

$$
\mathcal Q:=D(\rho\Vert\sigma)+D(\rho\Vert Z)\le\Delta.
\tag{480.4}
$$

Direct expansion, without splitting any logarithm of a product, gives

$$
D(\rho\Vert\Gamma)=\mathcal Q+R-L.
\tag{480.5}
$$

Applying (480.3) to $A=\rho$, $B=Z$ proves $R\ge0$. If $z=\operatorname{Tr}Z=\operatorname{Tr}\rho C$, then

$$
J-R=D(\rho\Vert Z)+\log z=D(\rho\Vert Z/z)\ge0.
$$

This proves the entropy estimates. Pinsker in natural logarithms, $\|\rho-\Gamma\|_1^2\le2D(\rho\Vert\Gamma)$, proves the trace estimates. In particular both displayed upper budgets are nonnegative, even though their corrections are signed. $\square$

The less expensive correction has the form

$$
J-L=\log\operatorname{Tr}\rho C+
\operatorname{Tr}\rho(\log\sigma-\log\Gamma).
\tag{480.6}
$$

It removes $\log Z$ and $\log\rho$ from the correction. It is a sufficient source-dependent estimate, rather than an assertion that its correction is automatically small. The all-rank theorem in §481 will avoid these source logarithms altogether.

**Proposition 480.2 (actual binary likelihood and spectral envelopes).** If $C=mF+M(I-F)$ with $0<m<M$, let $k=M/m$ and $w=\operatorname{Tr}\rho(I-F)$. Then

$$
J=g_k(w):=\log(1+(k-1)w)-w\log k.
\tag{480.7}
$$

For a general spectrum in $[m,M]$, the same expression bounds $J$ from above with $w=(\operatorname{Tr}\rho C-m)/(M-m)$. In particular

$$
J\le\log\frac{k-1}{\log k}-1+\frac{\log k}{k-1},
\qquad J\le\frac{(\log k)^2}{8}.
\tag{480.8}
$$

The first bound is sharp over spectral weights. Thus, for example, $L\ge0$ together with $(\log k)^2\le16\Delta$ suffices for six in Theorem 480.1. For a physical partial trace with retained dimension two, $C=I_E\otimes W$ has at most two eigenvalues, so (480.7) is exact. A general CPTP map with qubit output need not have this property after applying its adjoint. If $C$ is scalar, normalization forces $C=I$ and Theorem 480.1 gives coefficient two.

Proof. The binary formula is direct evaluation on the two spectral spaces. For the general case use the concavity chord

$$
\log C\ge(\log m)I+\frac{\log k}{M-m}(C-mI).
$$

The strictly concave function $g_k$ has its unique maximum at $w=1/\log k-1/(k-1)\in(0,1)$, which gives the first bound in (480.8), with equality for those binary weights. For the second bound let $Y$ have the spectral distribution of $\log C$ under $\rho$ and set $u(t)=\log\mathbb E e^{tY}-t\mathbb E Y$. Under exponential tilting, $u''(t)$ is a variance and is at most $(\log k)^2/4$. Indeed, for any variable in $[a,b]$, $\mathbb E[(Y-a)(b-Y)]\ge0$ implies $\operatorname{Var}Y\le(\mathbb EY-a)(b-\mathbb EY)\le(b-a)^2/4$. Integrate twice from $u(0)=u'(0)=0$. $\square$

## 481. Decoder-only variational and oscillation tests on an entire marginal fibre

**Definition 481.1 (fixed marginal data).** Fix $\sigma,\Phi$ and an attainable density $X>0$ on $Q$. Keep $S,W,C,\Gamma$ as in (479.4), and define on the reference supports

$$
\begin{aligned}
B&=\log\Gamma-\log\sigma-\log C,\\
\ell&=\operatorname{Tr}\Gamma B,
&b&=\lambda_{\max}(B)-\lambda_{\min}(B),\\
K&=D(X\Vert S)-\operatorname{Tr}X\log W,
&Q_s&=\log\operatorname{Tr}\exp(\log\Gamma-sB),\quad s>1.
\end{aligned}
\tag{481.1}
$$

These quantities depend only on the reference, the channel and the retained source; they do not depend on the choice of $\rho$ in the fibre $\Phi(\rho)=X$.

**Theorem 481.2 (variational self-bound at every source rank).** Every density $\rho$ supported on $P$ with $\Phi(\rho)=X$, including a singular density, satisfies $\ell\ge0$, $K\ge0$ and, for every $s>1$,

$$
\begin{aligned}
D(\rho\Vert\Gamma)
&\le E_s:=\frac{s(\Delta+K)+Q_s}{s-1}\\
&\le\frac{s}{s-1}(\Delta+K-\ell)
+\frac{s^2b^2}{8(s-1)}.
\end{aligned}
\tag{481.2}
$$

In particular $E_s\ge0$ for an attainable fibre. No inverse of $\rho$ occurs in the assertion or proof.

Proof. Unital operator Jensen for the logarithm gives

$$
q_\rho:=\operatorname{Tr}\rho\log C-\operatorname{Tr}X\log W\ge0.
\tag{481.3}
$$

Expand the entropies using the finite convention (479.1). The source entropy term cancels, even for singular $\rho$, leaving the exact identity

$$
D:=D(\rho\Vert\Gamma)=\Delta+K-q_\rho-\operatorname{Tr}\rho B.
\tag{481.4}
$$

The normalized Gibbs density $\omega_s=\exp(\log\Gamma-sB-Q_s)$ is faithful. Entropy nonnegativity $D(\rho\Vert\omega_s)\ge0$ gives

$$
D\ge-s\operatorname{Tr}\rho B-Q_s.
$$

Substitute (481.4) and rearrange:

$$
(s-1)D\le s(\Delta+K-q_\rho)+Q_s
\le s(\Delta+K)+Q_s.
\tag{481.5}
$$

Golden–Thompson and the scalar variance argument in Proposition 480.2, now applied to the spectral law of $B$ under $\Gamma$, give

$$
Q_s\le\log\operatorname{Tr}\Gamma e^{-sB}
\le-s\ell+\frac{s^2b^2}{8}.
\tag{481.6}
$$

This scalar use of the spectral law does not assume $[B,\Gamma]=0$.

It remains to verify both signs with the unnormalized-reference convention. Set $A_0=e^{\log\sigma+\log C}$. Golden–Thompson gives $z_0=\operatorname{Tr}A_0\le\operatorname{Tr}\sigma C=1$. Since $D(\Gamma\Vert A_0)=\ell$, equation (479.2) yields $\ell\ge-\log z_0\ge0$. Similarly $A_1=e^{\log S+\log W}$ has trace $z_1\le\operatorname{Tr}SW=1$ and $D(X\Vert A_1)=K$, so $K\ge-\log z_1\ge0$. All second arguments and all logarithms used here are faithful on their fixed reference supports. This proves the theorem for every source rank. $\square$

**Corollary 481.3 (coefficient six from decoder data).** Each of the following is sufficient for every source in the same fibre to obey

$$
D(\rho\Vert\Gamma)\le3\Delta,
\qquad \|\rho-\Gamma\|_1^2\le6\Delta:
\tag{481.7}
$$

$$
Q_{3/2}\le-\frac32K;
\tag{481.8}
$$

$$
\log\operatorname{Tr}\Gamma e^{-3B/2}\le-\frac32K;
\tag{481.9}
$$

$$
\ell\ge K+\frac{3b^2}{16}.
\tag{481.10}
$$

The implications are (481.10) $\Rightarrow$ (481.9) $\Rightarrow$ (481.8). They are sufficient tests, not equivalences or necessary conditions. More precisely, if $\delta=\ell-K-3b^2/16$, then

$$
D(\rho\Vert\Gamma)\le3\Delta-3\delta,
\qquad \|\rho-\Gamma\|_1^2\le6\Delta-6\delta.
\tag{481.11}
$$

Proof. At $s=3/2$, (481.2) gives $D\le3(\Delta+K)+2Q_{3/2}$, and (481.6) gives $D\le3\Delta-3\delta$. Pinsker proves the trace assertions. If $[X,S]=0$ then $e^{\log S+\log W}=X$, so $K=0$ exactly. No such commutation is required for the corollary. $\square$

In particular, the fibre conclusion includes all coherences and all source ranks compatible with the fixed output. It does require $X$ faithful on $Q$; a singular retained marginal requires a separate logarithmic formulation. Theorem 480.1, Corollary 481.3 and the earlier $H>0$ Sylvester budget certify their respective sufficient sectors, whose union is also a sufficient sector. None establishes that this union contains every physical retained-qubit source/reference pair.

## 482. One actual decoder on products and binary experiment comparison

**Theorem 482.1 (same ordinary decoder, both labels, all copy numbers).** In §479 suppose $D(\rho\Vert\Gamma)\le E$ for some finite $E\ge0$. This includes $E=E_s$ from Theorem 481.2 at every source rank; $E=3\Delta$ under Corollary 481.3; and $E=\Delta+\kappa$ or $\Delta+\overline\kappa$ under Theorem 480.1. For every integer $N\ge1$ let

$$
\epsilon_N(E)=\min\left\{\sqrt{\frac{NE}{2}},\sqrt{1-e^{-NE}}\right\}.
\tag{482.1}
$$

The forward map $\Phi^{\otimes N}$ sends the two labels of

$$
\mathsf E_N=(\rho^{\otimes N},\sigma^{\otimes N})
\quad\hbox{to}\quad
\mathsf F_N=(X^{\otimes N},S^{\otimes N})
\tag{482.2}
$$

exactly. One and the same reverse map $\mathcal R_\sigma^{\otimes N}$ satisfies

$$
\begin{aligned}
h\bigl(\rho^{\otimes N},\mathcal R_\sigma^{\otimes N}(X^{\otimes N})\bigr)
&=h(\rho^{\otimes N},\Gamma^{\otimes N})\le\epsilon_N(E),\\
h\bigl(\sigma^{\otimes N},\mathcal R_\sigma^{\otimes N}(S^{\otimes N})\bigr)&=0.
\end{aligned}
\tag{482.3}
$$

Thus the maximum reverse label error, measured in half trace norm, is at most $\epsilon_N(E)$; the forward label error is zero. In particular the coefficient-six fibre certificate gives $\epsilon_N(3\Delta)$ without imposing a new oscillation test on the $N$-copy carrier.

Proof. The Petz map for $\sigma^{\otimes N}$ and $\Phi^{\otimes N}$ factorizes as $\mathcal R_\sigma^{\otimes N}$, by the tensor-product formulas for square roots, inverse square roots and adjoints. It returns $\Gamma^{\otimes N}$ on the source output and $\sigma^{\otimes N}$ on the reference output. Entropy additivity gives

$$
D(\rho^{\otimes N}\Vert\Gamma^{\otimes N})
=ND(\rho\Vert\Gamma)\le NE.
$$

Pinsker gives the first term in (482.1). The inequalities $f\ge e^{-D/2}$ and $h\le\sqrt{1-f^2}$ give the second. These standard inequalities have the conventions and proof boundary stated in Lemma 467.2. $\square$

**Corollary 482.2 (decision-theoretic direction and equal priors).** For an effect $0\le M\le I$ on the input experiment, the effect $\mathcal R_\sigma^{*\otimes N}(M)$ on the retained experiment reproduces its reference-label probability exactly and its source-label probability to within $\epsilon_N(E)$. If $r(\mathsf E_N)$ and $r(\mathsf F_N)$ are the optimal equal-prior binary error probabilities, then

$$
0\le r(\mathsf F_N)-r(\mathsf E_N)\le\frac{\epsilon_N(E)}2.
\tag{482.4}
$$

Proof. For trace-zero Hermitian $A$, $|\operatorname{Tr}MA|\le\|A\|_1/2$ for every effect. Apply this to the two differences in (482.3). The equal-prior risk is

$$
\frac12\operatorname{Tr}\rho^{\otimes N}(I-M)
+\frac12\operatorname{Tr}\sigma^{\otimes N}M.
$$

Pull back an optimal input effect through the reverse map to obtain the upper bound. Pull back any retained effect through the exact forward map to obtain the lower bound. $\square$

These are comparisons of the source/reference experiments. The source/return testing problem in §485 is a separate binary pair, with its own explicitly stated equal-prior risk. For either application, $NE\to0$ suffices for the bound (482.3) to vanish. The source-dependent budgets need not have this behavior merely because $\Delta\to0$.

## 483. Strict faithful physical separation and rational certificates

Use two qubits $E,R$, the fixed physical channel $\Phi=\operatorname{Tr}_E$, and the isometries

$$
V_0|j\rangle=|j\rangle_E|j\rangle_R,
\qquad V_1|j\rangle=|1-j\rangle_E|j\rangle_R.
\tag{483.1}
$$

The ranges are orthogonal and exhaust $E\otimes R$. For faithful real two-by-two densities $r,s$ let $p=\operatorname{diag}r$, $q=\operatorname{diag}s$, viewed as diagonal matrices, and set

$$
\begin{aligned}
t&=\frac45,\qquad T=\operatorname{diag}(p_j/q_j),\qquad G=\sqrt s T\sqrt s,\\
\rho&=tV_0rV_0^*+(1-t)V_1pV_1^*,\\
\sigma&=tV_0sV_0^*+(1-t)V_1qV_1^*.
\end{aligned}
\tag{483.2}
$$

The actual retained states are $X=p$, $S=q$. The two Kraus operators $K_e=\langle e|_E\otimes I_R$ obey $\sum_eK_e^*K_e=I$, and give exactly

$$
C=I_E\otimes T,\qquad
\Gamma=tV_0GV_0^*+(1-t)V_1pV_1^*.
\tag{483.3}
$$

Each state in (483.2) and (483.3) is faithful on the entire four-dimensional space. Thus these are actual partial-trace examples, with no freely assigned loss or independently selected return.

**Proposition 483.1 (source-dependent sector with indefinite $H$).** Take

$$
r=\frac1{1000}\begin{pmatrix}977&-143\\-143&23\end{pmatrix},
\qquad A=\begin{pmatrix}12&-1\\-1&38\end{pmatrix},
\qquad s=\frac{A^2}{1590}.
\tag{483.4}
$$

In (483.2), $L>0$ and $J<2\Delta$, while $H$ is indefinite and each of $[\rho,\sigma]$, $[\rho,C]$, $[\sigma,C]$ is nonzero. More strongly, the two source-dependent bounds certify

$$
2(\Delta+\kappa)<\frac{17}{5}\Delta,
\qquad
2(\Delta+\overline\kappa)<\frac{22}{5}\Delta.
\tag{483.5}
$$

Proof. The determinants $\det r=1011/500000$, $\det A=455$ are positive, and $A>0$, so $\sqrt s=A/\sqrt{1590}$ and $G$ in (483.3) is rational. Block logarithms give

$$
\Delta=t\Delta_{\rm seed},\quad R=tR_{\rm seed},\quad
L=tL_{\rm seed},\quad J=J_{\rm seed}.
\tag{483.6}
$$

In particular $J$ does not scale by $t$. The rational interval procedure in §484 certifies

$$
\begin{aligned}
0.0634183&<\Delta<0.0634184,&
0.0398761&<L<0.0398763,\\
0.1158938&<J<0.1158939,&
0.0443000&<\kappa<0.0443003,\\
0.0760175&<\overline\kappa<0.0760178,&
-0.022070&<\det H_{\rm seed}<-0.022069,
\end{aligned}
\tag{483.7}
$$

where $H_{\rm seed}=(\sqrt r\sqrt T+\sqrt T\sqrt r)/2$. These rational bounds imply all asserted strict inequalities, including (483.5). On the first block the full $H$ restricts to $\sqrt t H_{\rm seed}$; the negative determinant makes it indefinite. Nonzero commutators already occur on the first block: $r$ and $s$ do not commute, and each has a nonzero off-diagonal entry in the basis where $T$ has two distinct diagonal entries. $\square$

**Proposition 483.2 (strict decoder-only fibre certificate outside the positive-$H$ sector).** Instead take

$$
\begin{aligned}
r&=\frac1{1000}\begin{pmatrix}900&-299\\-299&100\end{pmatrix},
&A&=\begin{pmatrix}36&1\\1&36\end{pmatrix},\\
s&=\frac{A^2}{2594}
=\frac1{2594}\begin{pmatrix}1297&72\\72&1297\end{pmatrix},
&p&=\operatorname{diag}(9/10,1/10),\quad q=I_2/2,\\
T&=\operatorname{diag}(9/5,1/5),&G&=A(T/2594)A.
\end{aligned}
\tag{483.8}
$$

For the fixed reference (483.2) and fixed retained source $X=p$, one has $K=0$ and the strictly positive rational margin

$$
\ell-K-\frac{3b^2}{16}>
\frac{1378}{10^7}=0.0001378.
\tag{483.9}
$$

Consequently every density $\omega$ on $E\otimes R$ with $\operatorname{Tr}_E\omega=p$, of any rank, obeys (481.7) for its actual ordinary return (483.3). For the particular source (483.8), $H$ is indefinite and $L=\operatorname{Tr}\rho B<0$, so both the earlier positive-$H$ hypothesis and the simpler source-sign test $L\ge0$ fail.

Proof. Here $\det r=599/10^6>0$ and $\det A=1295>0$. The full reference spectrum is exactly

$$
\left\{\frac45\left(\frac12+\frac{36}{1297}\right),
\frac45\left(\frac12-\frac{36}{1297}\right),\frac1{10},\frac1{10}\right\}.
\tag{483.10}
$$

Its smallest eigenvalue is $1/10$. The actual likelihood spectrum is $\{9/5,1/5\}$ with both multiplicities two. Since $X,S$ commute, $K=0$. In the two parity blocks, the full $B$ is $B_0\oplus0$, where

$$
B_0=\log G-\log s-\log T.
$$

The identity $\det G=\det s\det T$ proves $\operatorname{Tr}B_0=0$ exactly. Its two eigenvalues have opposite signs, as also certified below, so the squared oscillation of the full $B$ is

$$
b^2=((B_0)_{00}-(B_0)_{11})^2+4(B_0)_{01}^2,
\qquad \ell=\frac45\operatorname{Tr}GB_0.
\tag{483.11}
$$

The rational certificate gives

$$
\begin{aligned}
0.0004605&<\ell<0.0004607,\\
0.0017212&<b^2<0.0017214,\\
0.0001378471330773053877436
&<\ell-\frac{3b^2}{16}
<0.0001378471330773053877437,\\
0.2838485&<\Delta<0.2838487,\\
-0.010379&<L<-0.010378,\\
\det H_{\rm seed}&<-0.00236.
\end{aligned}
\tag{483.12}
$$

Even the first two coarse intervals imply a strictly positive margin, since $0.0004605-(3/16)0.0017214=0.0001377375>0$; the sharper interval proves (483.9). Corollary 481.3 now applies on the entire fibre, without a parity-block restriction on $\omega$. The remaining sign and determinant assertions give the stated separation. All three pairwise commutators among $\rho,\sigma,C$ are nonzero by the same first-block check as in Proposition 483.1. $\square$

All faithfulness, noncommutation and negative-determinant assertions in these examples are strict. The margins and the positive-matrix logarithms are continuous on fixed faithful supports. Therefore the strict properties persist on open neighborhoods of the displayed faithful pairs, with the physical channel unchanged. The decoder-only margin is continuous in the reference and retained marginal, so nearby fibres are certified as well. Noncommuting retained marginals occur in that neighborhood: keep the second source fixed and replace its reference by

$$
\sigma_\varepsilon=\sigma+\varepsilon\frac{I_E}{2}\otimes
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{483.13}
$$

For sufficiently small nonzero real $\varepsilon$ it is a faithful density, its retained reference is $S_\varepsilon=I_2/2+\varepsilon\begin{pmatrix}0&1\\1&0\end{pmatrix}$, and $[X,S_\varepsilon]\ne0$. The strict fibre margin and indefinite $H$ persist. The exact floor $1/10$ in (483.10) is asserted for the displayed fixed reference, not for every perturbation.

## 484. Reproducing the finite rational margin

The following self-contained Python certificate uses only integers and rational numbers for acceptance. Decimal endpoints in its assertions are parsed as exact rationals. Interval endpoints are rounded outwards to the grid $10^{-50}\mathbb Z$. Square-root endpoints are obtained by integer square root and checked by squaring. For $1\le u\le2$, with $z=(u-1)/(u+1)$, the logarithm enclosure uses

$$
0\le\log u-2\sum_{j=0}^{63}\frac{z^{2j+1}}{2j+1}
\le\frac{2z^{129}}{129(1-z^2)}.
\tag{484.1}
$$

Powers-of-two reduction handles every other positive argument. For a real positive definite two-by-two matrix $M$, the eigenvalue formula and affine spectral interpolation give $\log M$ exactly before interval evaluation; square roots use

$$
\sqrt M=\frac{M+\sqrt{\det M}I}{\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}}.
\tag{484.2}
$$

Thus the strict assertions constitute a finite rational certificate, rather than a floating-point sample. The physical identities and full faithfulness are exact consequences of (483.1)–(483.3) and the positive two-by-two determinants; the code also checks the seed normalizations and return determinant identities. The general theorems are established by their proofs, not by these finite examples.

```python
from fractions import Fraction as F
from math import isqrt

GRID = 10**50

def down(x):
    return F((x.numerator * GRID) // x.denominator, GRID)

def up(x):
    return -down(-x)

class I:
    def __init__(self, lo=0, hi=None):
        lo, hi = F(lo), F(lo if hi is None else hi)
        assert lo <= hi
        self.lo, self.hi = down(lo), up(hi)
    def __add__(self, y):
        y = iv(y)
        return I(self.lo+y.lo, self.hi+y.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo)
    def __sub__(self, y):
        return self + -iv(y)
    def __rsub__(self, y):
        return iv(y) + -self
    def __mul__(self, y):
        y = iv(y)
        v = [a*b for a in (self.lo,self.hi) for b in (y.lo,y.hi)]
        return I(min(v), max(v))
    __rmul__ = __mul__
    def __truediv__(self, y):
        y = iv(y)
        assert not y.lo <= 0 <= y.hi
        return self * I(1/y.hi, 1/y.lo)
    def __rtruediv__(self, y):
        return iv(y) / self
    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2,self.hi**2)
        return I(lo, max(self.lo**2,self.hi**2))
    def sqrt(self):
        assert self.lo >= 0
        return I(sqrt_point(self.lo)[0], sqrt_point(self.hi)[1])
    def log(self):
        assert self.lo > 0
        return I(log_point(self.lo).lo, log_point(self.hi).hi)

def iv(x):
    return x if isinstance(x,I) else I(x)

def sqrt_point(x):
    k = isqrt((x.numerator*GRID*GRID)//x.denominator)
    lo = F(k,GRID)
    hi = lo if lo*lo == x else F(k+1,GRID)
    assert lo*lo <= x <= hi*hi
    return lo, hi

def log_unit(x):
    assert 1 <= x <= 2
    z = I((x-1)/(x+1))
    z2, power, total = z.square(), z, I(0)
    for j in range(64):
        total = total + 2*power/(2*j+1)
        power = power*z2
    tail = 2*power/(129*(1-z2))
    return I(total.lo,(total+tail).hi)

LOG2 = log_unit(F(2))

def log_point(x):
    k = x.numerator.bit_length()-x.denominator.bit_length()
    u = x/F(2)**k
    while u < 1:
        u *= 2
        k -= 1
    while u >= 2:
        u /= 2
        k += 1
    return log_unit(u)+k*LOG2

def mat(rows):
    return [[iv(x) for x in row] for row in rows]

def exact(rows):
    return [[F(x) for x in row] for row in rows]

def eye():
    return exact([[1,0],[0,1]])

def add(A,B):
    return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]

def sub(A,B):
    return [[A[i][j]-B[i][j] for j in range(2)] for i in range(2)]

def scale(c,A):
    return [[c*x for x in row] for row in A]

def mul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]

def tr(A):
    return A[0][0]+A[1][1]

def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

def root(A):
    d = iv(det(A)).sqrt()
    return scale(1/(iv(tr(A))+2*d).sqrt(),add(A,scale(d,eye())))

def logm(A):
    a = iv(tr(A))
    g = (iv(A[0][0]-A[1][1]).square()+4*iv(A[0][1]).square()).sqrt()
    assert g.lo > 0
    lp, lm = ((a+g)/2).log(), ((a-g)/2).log()
    return add(scale((lp+lm)/2,eye()),
               scale((lp-lm)/g,sub(A,scale(a/2,eye()))))

def entropy(A,B):
    return tr(mul(A,sub(logm(A),logm(B))))

def between(x,lo,hi):
    x = iv(x)
    assert F(lo) < x.lo <= x.hi < F(hi)

def fixture(r,A,d,whole):
    t = F(4,5)
    s = scale(1/F(d),mul(A,A))
    p, q = [r[j][j] for j in range(2)], [s[j][j] for j in range(2)]
    T = exact([[p[0]/q[0],0],[0,p[1]/q[1]]])
    G = mul(mul(A,scale(1/F(d),T)),A)
    assert tr(r) == tr(s) == tr(G) == 1
    assert r[0][0] > 0 and det(r) > 0
    assert A[0][0] > 0 and det(A) > 0
    assert det(G) == det(s)*det(T)
    assert sub(mul(r,s),mul(s,r)) != exact([[0,0],[0,0]])
    assert r[0][1] != 0 and s[0][1] != 0 and T[0][0] != T[1][1]
    ri, si, Ti, Gi = mat(r),mat(s),mat(T),mat(G)
    B = sub(sub(logm(Gi),logm(si)),logm(Ti))
    loss = t*(entropy(ri,si)-sum(iv(p[j])*iv(p[j]/q[j]).log()
                               for j in range(2)))
    L = t*tr(mul(ri,B))
    sr, sc = root(ri), root(Ti)
    H = scale(F(1,2),add(mul(sr,sc),mul(sc,sr)))
    assert tr(H).lo > 0
    if not whole:
        Z = mul(mul(sr,Ti),sr)
        R = t*tr(mul(ri,sub(sub(logm(Z),logm(ri)),logm(Ti))))
        J = iv(sum(p[j]*T[j][j] for j in range(2))).log()
        J = J-sum(iv(p[j])*iv(T[j][j]).log() for j in range(2))
        kappa, bar = R-L, J-L
        between(loss,'0.0634183','0.0634184')
        between(L,'0.0398761','0.0398763')
        between(J,'0.1158938','0.1158939')
        between(kappa,'0.0443000','0.0443003')
        between(bar,'0.0760175','0.0760178')
        between(det(H),'-0.022070','-0.022069')
        assert L.lo > 0 and J.hi < (2*loss).lo
        assert (2*(loss+kappa)).hi < (F(17,5)*loss).lo
        assert (2*(loss+bar)).hi < (F(22,5)*loss).lo
        print('source-dependent strict certificate: PASS')
    else:
        assert q == [F(1,2),F(1,2)]
        assert det(r) == F(599,10**6)
        spectrum = [t*(F(1,2)+F(36,1297)),
                    t*(F(1,2)-F(36,1297)),F(1,10),F(1,10)]
        assert sum(spectrum) == 1 and min(spectrum) == F(1,10)
        ell = t*tr(mul(Gi,B))
        b2 = (B[0][0]-B[1][1]).square()+4*B[0][1].square()
        assert ((tr(B)+b2.sqrt())/2).lo > 0
        assert ((tr(B)-b2.sqrt())/2).hi < 0
        margin = ell-F(3,16)*b2
        between(ell,'0.0004605','0.0004607')
        between(b2,'0.0017212','0.0017214')
        between(margin,'0.0001378471330773053877436',
                       '0.0001378471330773053877437')
        between(loss,'0.2838485','0.2838487')
        between(L,'-0.010379','-0.010378')
        assert det(H).hi < F('-0.00236')
        assert margin.lo > F(1378,10**7)
        print('whole-fibre strict certificate: PASS')
        print('rational margin endpoints:',str(margin.lo),str(margin.hi))

fixture(scale(F(1,1000),exact([[977,-143],[-143,23]])),
        exact([[12,-1],[-1,38]]),1590,False)
fixture(scale(F(1,1000),exact([[900,-299],[-299,100]])),
        exact([[36,1],[1,36]]),2594,True)
```

## 485. A fixed-marginal positive logarithmic baseline and its Gaussian testing risk

**Lemma 485.1 (strict complementary negativity at a reversible qubit pair).** If $x,s$ are faithful noncommuting qubit densities and $T=\sqrt x s^{-1/2}\sqrt x$, then the identity channel has actual $Z=T^2$ and

$$
D(x\Vert s)+D(x\Vert T^2)
=2\bigl[D(x\Vert\sqrt s)-\operatorname{Tr}x\log T\bigr]<0.
\tag{485.1}
$$

Proof. Put $A=x^{-1/2}\sqrt s x^{-1/2}=\lambda_0P_0+\lambda_1P_1$. Noncommutation implies $\lambda_0\ne\lambda_1$, since otherwise $\sqrt s$ would be proportional to $x$. Let

$$
u_j=\operatorname{Tr}xP_j,\qquad
v_j=\frac{\lambda_ju_j}{\operatorname{Tr}\sqrt s},\qquad
\tau_j=\frac{\sqrt x P_j\sqrt x}{u_j}.
$$

Both $u,v$ are strictly positive probability vectors and are linearly independent. The preparation channel sends them to $x$ and $\sqrt s/\operatorname{Tr}\sqrt s$. If data processing were equality, the finite-dimensional Petz equality theorem would give a recovery channel recovering both classical distributions. Its composite with preparation, followed by diagonal readout, is a two-by-two stochastic map fixing the two independent vectors $u,v$, and therefore is the identity. It would perfectly distinguish the pure states $\tau_0,\tau_1$.

These states are not orthogonal. Their overlap vanishes precisely if the off-diagonal matrix entry of $x$ in the eigenbasis of $A$ vanishes. That would give $[x,A]=0$ and then $[x,\sqrt s]=0$, contradicting the hypothesis. Thus data processing is strict. Undoing the common trace normalization gives

$$
D(x\Vert\sqrt s)<-\operatorname{Tr}x\log A
=\operatorname{Tr}x\log T.
$$

Since $A=T^{-1}$, this proves (485.1) by expansion. $\square$

**Theorem 485.2 (positive signed-budget baseline with fixed faithful marginals).** On two qubits choose

$$
x=\operatorname{diag}(2/3,1/3),\qquad
s=\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix},\qquad
H_0=\operatorname{diag}(1,-1),
$$

and, for $0<\eta<1/6$, set

$$
\begin{aligned}
\sigma&=\frac{I_E}{2}\otimes s,\\
\rho_\eta&=\frac{|0\rangle\langle0|}{2}\otimes(x+\eta H_0)
+\frac{|1\rangle\langle1|}{2}\otimes(x-\eta H_0),
\qquad \Phi=\operatorname{Tr}_E.
\end{aligned}
\tag{485.2}
$$

The reference and both source marginals are fixed, all inputs are faithful, and the actual ordinary return is $\Gamma=I_E/2\otimes x$, independent of $\eta$. The actual entropy loss satisfies

$$
\begin{aligned}
\Delta_\eta
&=D(\rho_\eta\Vert\sigma)-D(x\Vert s)
=D(\rho_\eta\Vert\Gamma)\\
&=\frac12D(x+\eta H_0\Vert x)+\frac12D(x-\eta H_0\Vert x)
=\frac94\eta^2+O(\eta^4)>0.
\end{aligned}
\tag{485.3}
$$

Nevertheless the corrections (480.1) have a positive baseline:

$$
\kappa_\eta\longrightarrow\kappa_0>0,
\qquad
\liminf_{\eta\downarrow0}\overline\kappa_\eta\ge\kappa_0.
\tag{485.4}
$$

In particular neither correction admits a uniform upper bound by any function of $\Delta$ tending to zero as $\Delta\downarrow0$, even under these fixed-reference, fixed-marginal and uniformly faithful restrictions.

Proof. Partial trace gives $X=x$ and the environment marginal $I_E/2$. The product reference has $C=I_E\otimes s^{-1/2}xs^{-1/2}$, and congruence gives exactly $\Gamma=I_E/2\otimes x$. The logarithms of the two blocks in $\rho_\eta$ give (485.3). The Taylor expansion is even in $\eta$, and its quadratic coefficient is $\tfrac12(1/x_0+1/x_1)=9/4$. Strict entropy positivity holds for every $\eta\ne0$.

At $\eta=0$, the source equals $\Gamma$, the loss is zero, and the two complementary entropies factor across $E$. Lemma 485.1 gives

$$
\mathcal Q_0=D(x\Vert s)+D(x\Vert T^2)<0.
$$

Equation (480.5) then yields $\kappa_0=-\mathcal Q_0>0$. All positive-matrix square roots and logarithms are continuous near this faithful pair, so $\kappa_\eta\to\kappa_0$. Since $\overline\kappa_\eta\ge\kappa_\eta$, the second assertion follows.

There is no spectral degeneration: $\lambda_{\min}(\sigma)=1/8$, $\lambda_{\min}(\rho_\eta)>1/12$, and the output likelihood and $Z_\eta$ stay in compact positive definite sets as $\eta\downarrow0$. Finally

$$
\|\rho_\eta-\Gamma\|_1=2\eta,
\qquad \frac{\|\rho_\eta-\Gamma\|_1^2}{\Delta_\eta}\longrightarrow\frac{16}{9}.
\tag{485.5}
$$

Thus the obstruction concerns the uncentered signed-budget method: the actual return remains close, and its exact entropy is $\Delta_\eta$. $\square$

**Theorem 485.3 (equal-prior Gaussian risk for the same source/return pair).** Let $N\to\infty$ and $\eta=\eta_N\downarrow0$ satisfy $N\eta_N^2\to\tau\in(0,\infty)$. In the binary test between $\rho_{\eta_N}^{\otimes N}$ and its actual ordinary return $\Gamma^{\otimes N}$, with priors $1/2,1/2$, the optimal error converges to

$$
\Phi_{\rm G}\!\left(-\frac{\sqrt{\tau I}}2\right)
=\Phi_{\rm G}\!\left(-\frac{3\sqrt{2\tau}}4\right),
\qquad I=\frac92,
\tag{485.6}
$$

where $\Phi_{\rm G}$ is the standard normal distribution function. Equivalently,

$$
h(\rho_{\eta_N}^{\otimes N},\Gamma^{\otimes N})
\longrightarrow1-2\Phi_{\rm G}\!\left(-\frac{3\sqrt{2\tau}}4\right),
\qquad N\Delta_{\eta_N}\longrightarrow\frac94\tau.
\tag{485.7}
$$

Proof. Both hypotheses are diagonal in the product basis indexed by $(e,j)$. Under $\Gamma$, coordinate $(e,j)$ has probability $x_j/2$. Its source likelihood is $1+\eta U(e,j)$, with

$$
U(0,0)=1/x_0,\quad U(0,1)=-1/x_1,\quad
U(1,0)=-1/x_0,\quad U(1,1)=1/x_1.
$$

Thus $\mathbb E_\Gamma U=0$ and $\mathbb E_\Gamma U^2=1/x_0+1/x_1=I=9/2$. The log likelihood ratio is

$$
L_N=\sum_{i=1}^N\log(1+\eta U_i)
=\eta\sum_{i=1}^NU_i-\frac{\eta^2}{2}\sum_{i=1}^NU_i^2+O(N|\eta|^3),
\tag{485.8}
$$

with a uniform deterministic remainder because $U$ is bounded. Since $N|\eta|^3\to0$, the central limit theorem and law of large numbers give under $\Gamma^{\otimes N}$

$$
L_N\ \Rightarrow\ \mathcal N(-\tau I/2,\tau I).
$$

Under the source, $\mathbb E_{\rho_\eta}U=\eta I$ and $\operatorname{Var}_{\rho_\eta}U\to I$. The bounded triangular-array central limit theorem and the corresponding law of large numbers applied to (485.8) give

$$
L_N\ \Rightarrow\ \mathcal N(+\tau I/2,\tau I).
$$

For equal priors the likelihood-ratio threshold is zero, so each limiting conditional error equals $\Phi_{\rm G}(-\sqrt{\tau I}/2)$. Ties have vanishing probability since the limiting laws are continuous. Dephasing in the common diagonal basis leaves both states unchanged; the diagonal part of every quantum effect has the same expectations. Hence the likelihood-ratio test is an optimal collective POVM among all quantum tests, which proves the converse as well as achievability. Finally the exact equal-prior formula $P_{\rm err}=(1-h)/2$ and (485.3) give (485.7). $\square$

For this source/return pair, partial trace gives $x$ under both hypotheses, so the retained experiment has optimal error exactly $1/2$. The same ordinary decoder returns $\Gamma$ from this common output. The nondegenerate risk in (485.6) concerns precisely the signal lost on that compression. It coexists with bounded $N\Delta_\eta$ and the strictly positive source-dependent correction baseline. It neither refutes the ordinary-return estimate nor changes the separate decoder-only hypotheses of §481.

## 追加锚（本行以下为增补区）

## 486. Appendix: signed physical compression with the actual ordinary return

This append continues §485 of *Ordinary Petz marginal noise and boundary testing, continuation VI* at Theory revision `340f8ed506f2bdfe5c55952575c5016e26096714`. Sections 487–490 construct polynomial and resolvent environment records for a signed ordinary-return test, including their exact dimension and entropy-loss budgets. Sections 491–492 compute the binary-record drift and prove a supported entropy bound for its optimized flag test. Section 493 separates the exact reference-commutation sector, where coefficient two already holds. Section 494 gives a faithful rational example with favorable drift. No earlier statement or byte is amended.

**Definition 486.1 (physical pair, norms, loss and recomputed label).** Use Definition 391.1 and Proposition 474.2, with the tensor factors displayed in the order $R\otimes E$ instead of $E\otimes R$. Let $\rho,\sigma$ be finite-dimensional densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Restrict $R$ to $\operatorname{supp}Q$, where

$$
\begin{aligned}
P&=\operatorname{Tr}_E\rho,& Q&=\operatorname{Tr}_E\sigma,
&B&=Q^{-1/2}PQ^{-1/2},\\
W&=B\otimes I_E,&Y&=\sqrt\sigma W\sqrt\sigma,
&\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q),\\
e&=\|\rho-Y\|_1,&s&=\|\sigma\|_\infty>0,
&d_R&=\dim R.
\end{aligned}
\tag{486.1}
$$

These states are supported on this physical product carrier: positivity and the zero marginal on $\ker Q$ imply that both joint states vanish there. All logarithms are natural, all inverse powers are support inverses, and $\|\cdot\|_1$ is unhalved. Thus the testing distance of §§467 and 479 is $h(U,V)=\|U-V\|_1/2$, and the actual squared trace score is $e^2/\Delta$ only when $\Delta>0$. Write $L=\|B\|_\infty$ and $\operatorname{osc}(B)=\lambda_{\max}(B)-\lambda_{\min}(B)$ on this retained carrier, including zero eigenvalues if $P$ is singular. In particular $L>0$.

For an environmental CPTP map $T:E\to E_T$, put $\mathcal C=\mathrm{id}_R\otimes T$ and define

$$
\begin{aligned}
\rho_T&=\mathcal C(\rho),&\sigma_T&=\mathcal C(\sigma),
&W_T&=B\otimes I_{E_T},\\
Y_T&=\sqrt{\sigma_T}W_T\sqrt{\sigma_T},
&e_T&=\|\rho_T-Y_T\|_1,
&\Delta_T&=D(\rho_T\Vert\sigma_T)-D(P\Vert Q).
\end{aligned}
\tag{486.2}
$$

Here $P,Q,B$ are the actual retained data after compression as well. The benchmark is the recomputation $Y_T$, which can differ from $\mathcal C(Y)$. No positive definiteness of $B$ is assumed until Theorem 492.2.

**Proposition 486.2 (exact physical and ordinary-decoder identities).** For every such $T$ and every joint input operator $X$,

$$
\operatorname{Tr}_{E_T}\mathcal C(X)=\operatorname{Tr}_E X,
\quad \operatorname{Tr}Y=\operatorname{Tr}Y_T=1,
\quad 0\le\Delta_T\le\Delta,
\quad a:=\Delta-\Delta_T
=D(\rho\Vert\sigma)-D(\rho_T\Vert\sigma_T).
\tag{486.3}
$$

The same supported ordinary decoder as in Proposition 474.2 satisfies

$$
\begin{aligned}
\mathcal R_{\sigma,\mathcal C}(X)
&=\sqrt\sigma\,\mathcal C^*
   (\sigma_T^{-1/2}X\sigma_T^{-1/2})\sqrt\sigma,\\
\mathcal R_{\sigma,\mathcal C}(\sigma_T)&=\sigma,
\qquad \mathcal R_{\sigma,\mathcal C}(Y_T)=Y.
\end{aligned}
\tag{486.4}
$$

It is CPTP on $\operatorname{supp}\sigma_T$, with a CPTP completion on its orthogonal complement. Also, $\Delta_T=0$ implies $\rho_T=Y_T$.

**Proof.** If $V_\ell:E\to E_T$ are Kraus operators of $T$, then $\sum_\ell V_\ell^\dagger V_\ell=I_E$. Taking partial traces, or testing against every operator on $R$, proves the first identity for all $X$. The two benchmark traces are $\operatorname{Tr}QB=\operatorname{Tr}P=1$. Support containment survives a CP map, since $\rho\le c\sigma$ for some finite $c$. Apply relative-entropy data processing first to $\mathcal C$, then to the output retained partial trace. This gives all entropy assertions in (486.3).

Let $\Pi_\sigma,\Pi_T$ be the reference support projections. Every Kraus operator $A_\ell=I_R\otimes V_\ell$ satisfies $A_\ell\Pi_\sigma=\Pi_TA_\ell\Pi_\sigma$: this follows from positivity of the sum defining $\mathcal C(\sigma)$. The decoder is CP, and for $X$ supported on $\Pi_T$ its trace is

$$
\operatorname{Tr}\sigma_T\sigma_T^{-1/2}X\sigma_T^{-1/2}
=\operatorname{Tr}X.
$$

Its ambient completion adds $\operatorname{Tr}((I-\Pi_T)X)\omega$ for a fixed input density $\omega$. Substitution of $Y_T$ into the supported formula inserts $\Pi_TW_T\Pi_T$. The Kraus support identity removes both projections between the outside $\sqrt\sigma$ factors. Since $\mathcal C^*(W_T)=W$, this gives the second identity of (486.4); the same calculation with identities instead of $B$ gives the first. Finally equality in relative-entropy data processing for the actual retained partial trace is the finite-dimensional Petz equality theorem, so $\Delta_T=0$ gives its ordinary recovery $\rho_T=Y_T$. This uses exactly the equality theorem already invoked in Proposition 421.2. $\square$

**Proposition 486.3 (actual Stinespring lift).** The following compression theorems also apply to an arbitrary finite-dimensional channel $\Phi_0:\mathcal B(H)\to\mathcal B(R)$ by first taking its actual Stinespring isometry $V:H\to R\otimes E$ and lifting both input states by $V$.

**Proof.** The lifted partial traces are $P=\Phi_0(\rho)$ and $Q=\Phi_0(\sigma)$. Functional calculus gives $\sqrt{V\sigma V^\dagger}=V\sqrt\sigma V^\dagger$ on the image, zero off it. Hence the lifted return is

$$
V\sqrt\sigma\,\Phi_0^*(B)\sqrt\sigma V^\dagger,
$$

the isometric image of the actual original ordinary return. Isometries preserve trace norm, relative entropy, positive spectral rank and $\|\sigma\|_\infty$. Thus $e,\Delta,s$ and the positive-cut ranks used below are the actual lifted values. $\square$

## 487. Polynomial approximation and a signed compression theorem

**Lemma 487.1 (uniform square-root polynomial with its constant).** For every integer $n\ge0$ there is a real polynomial $p_n$ of degree at most $n$ with

$$
\sup_{0\le t\le1}|\sqrt t-p_n(t)|
\le\varepsilon_n:=\frac1{\pi(n+1/2)}.
\tag{487.1}
$$

**Proof.** With $T_j(\cos\theta)=\cos(j\theta)$, direct cosine integration of $\cos(\theta/2)$ on $[0,\pi]$ gives

$$
\sqrt t=\frac2\pi+
\sum_{j=1}^\infty
\frac{(-1)^{j+1}}{\pi(j^2-1/4)}T_j(2t-1).
\tag{487.2}
$$

Indeed $\sqrt{(1+\cos\theta)/2}=\cos(\theta/2)$ there. The constant coefficient is $\pi^{-1}\int_0^\pi\cos(\theta/2)d\theta=2/\pi$; for $j\ge1$, the coefficient is $(2/\pi)\int_0^\pi\cos(\theta/2)\cos(j\theta)d\theta$, the displayed value. The coefficients are absolutely summable, so their series is uniformly convergent. Fourier uniqueness for the continuous even periodic extension identifies it with the function, including its endpoints. Truncate after $n$. Since $|T_j|\le1$ on $[-1,1]$ and

$$
\sum_{j=n+1}^\infty\frac1{j^2-1/4}
=\sum_{j=n+1}^\infty
\left(\frac1{j-1/2}-\frac1{j+1/2}\right)
=\frac1{n+1/2},
$$

the tail has the claimed bound. $\square$

**Theorem 487.2 (polynomial compression of an arbitrary signed cut).** In Definition 486.1 let $F$ be any orthogonal projection of rank $r\ge1$ on $R\otimes E$ and let $n\ge0$ be an integer. There is an environmental CPTP map $T$ with

$$
\dim E_T\le d_Rr(n+1)+1
\tag{487.3}
$$

and an output projection $F_T$ such that (486.3)–(486.4) hold and

$$
\operatorname{Tr}F_T(\rho_T-Y_T)
\ge\operatorname{Tr}F(\rho-Y)-E_n(F),
\tag{487.4}
$$

where one can take the smaller of

$$
E_n(F)=\min\left\{
\frac{4\sqrt{sLr}}{\pi(n+1/2)},\quad
\frac{2\operatorname{osc}(B)\sqrt{sr\,\operatorname{Tr}(F\sigma)}}
{\pi(n+1/2)}\right\}.
\tag{487.5}
$$

In particular, if $F$ is the positive spectral projection of $\rho-Y$,

$$
e_T\ge e-\frac{8\sqrt{sLr}}{\pi(n+1/2)}.
\tag{487.6}
$$

**Proof.** Choose an orthonormal basis $f_1,\ldots,f_r$ of $\operatorname{ran}F$. In a fixed orthonormal retained basis write each $\sigma^jf_i$, $0\le j\le n$, as a sum of $d_R$ retained basis vectors tensored with environmental coefficients. Let $K\subseteq E$ be the span of all these coefficients. Then $\dim K\le d_Rr(n+1)$. Let $H$ be its orthogonal projection and $J=I_R\otimes H$. Every $f_i$ belongs to $R\otimes K$, so $F\le J$.

Take $E_T=K\oplus\mathbb C|\perp\rangle$ and

$$
T(X)=HXH\big|_K\ \oplus\
\operatorname{Tr}((I-H)X)|\perp\rangle\langle\perp|.
\tag{487.7}
$$

An inclusion of $K$ into the kept output and the Kraus operators $|\perp\rangle\langle u|$, for an orthonormal basis $u$ of $K^\perp$, exhibit complete positivity and completeness. Thus this is literally an environment-only CPTP record. The flag can be omitted if $K=E$. Proposition 486.2 gives the exact retained marginals and entropy statements; no reference block-diagonality before this record was assumed.

The kept reference block is $A=J\sigma J|_{R\otimes K}$. The discarded reference block is $\operatorname{Tr}_E((I-J)\sigma(I-J))$ on $R$, tensored with the flag. Consequently the kept block of the actual recomputed $Y_T$ is

$$
\sqrt A(B\otimes I_K)\sqrt A.
\tag{487.8}
$$

Let $F_T$ be $F$ embedded in this block, zero on the flag. Its source expectation is exactly $\operatorname{Tr}F\rho$.

For $0\le j\le n$, induction gives $A^jf_i=\sigma^jf_i$: at each induction step $\sigma^{j+1}f_i$ is still in $R\otimes K$. Thus $p(A)F=p(\sigma)F$ for every polynomial of degree at most $n$. Both positive spectra lie in $[0,s]$. Apply Lemma 487.1 to $p(t)=\sqrt s\,p_n(t/s)$ and embed the kept operators back into $R\otimes E$. With $U=\sqrt A F$, $V=\sqrt\sigma F$, one obtains

$$
\|U-V\|_2\le2\varepsilon_n\sqrt{sr},
\qquad \|U\|_2^2=\|V\|_2^2
=\omega:=\operatorname{Tr}(F\sigma).
\tag{487.9}
$$

For the equality use $F\le J$ and $\operatorname{Tr}FA=\operatorname{Tr}F\sigma$. The squared norms of $W^{1/2}U,W^{1/2}V$ are respectively $\operatorname{Tr}F_TY_T$ and $\operatorname{Tr}FY$, each at most one by actual normalization. Therefore

$$
\left|\operatorname{Tr}F_TY_T-\operatorname{Tr}FY\right|
\le(\|W^{1/2}U\|_2+\|W^{1/2}V\|_2)
\|W^{1/2}(U-V)\|_2
\le4\varepsilon_n\sqrt{sLr}.
\tag{487.10}
$$

For the second bound subtract the scalar $cI$ from $W$, where $c$ is the midpoint of the extreme eigenvalues of $B$. The scalar quadratic terms cancel by (487.9), while $\|W-cI\|_\infty=\operatorname{osc}(B)/2$. Expanding the difference of quadratic forms and applying Hilbert–Schmidt Cauchy–Schwarz bounds its absolute value by

$$
\frac{\operatorname{osc}(B)}2(\|U\|_2+\|V\|_2)\|U-V\|_2
\le2\varepsilon_n\operatorname{osc}(B)\sqrt{sr\omega}.
\tag{487.11}
$$

This proves (487.4)–(487.5). The Hermitian difference $\rho-Y$ has trace zero, so its positive spectral projection measures $e/2$. For the output difference, the variational formula gives $e_T/2\ge\operatorname{Tr}F_T(\rho_T-Y_T)$. Multiply (487.4) by two to obtain (487.6). $\square$

## 488. A root-exponential rational square-root quadrature

**Lemma 488.1 (uniform rational estimate with explicit constants).** For an integer $m\ge1$ set $h=\pi/\sqrt m$ and

$$
r_m(t)=\frac{2h}{\pi}\sum_{k=-m}^m
\frac{t e^{kh}}{t+e^{2kh}}.
\tag{488.1}
$$

Then

$$
\sup_{0\le t\le1}|\sqrt t-r_m(t)|
\le6e^{-\pi\sqrt m}.
\tag{488.2}
$$

**Proof.** The value at $t=0$ is exact. For $t>0$, put $\theta=\tfrac12\log t$ and

$$
g_t(x)=\frac{t e^x}{t+e^{2x}}
=\frac{\sqrt t}{2}\operatorname{sech}(x-\theta).
$$

Substitution $u=e^x/\sqrt t$ gives

$$
\frac2\pi\int_{\mathbb R}g_t(x)\,dx
=\frac{2\sqrt t}{\pi}\int_0^\infty\frac{du}{1+u^2}
=\sqrt t.
\tag{488.3}
$$

In the Fourier convention $\widehat f(\xi)=\int f(x)e^{-i\xi x}dx$,

$$
\widehat{\operatorname{sech}}(\xi)
=\pi\operatorname{sech}(\pi\xi/2).
\tag{488.4}
$$

Here is a direct derivation of its constant. For $\xi\ge0$ integrate $e^{-i\xi z}/\cosh z$ clockwise around a rectangle between imaginary parts $0$ and $-\pi$, then send the vertical sides to infinity. The lower horizontal integral is $e^{-\pi\xi}$ times the upper one; the vertical integrals vanish exponentially. The only pole is $-i\pi/2$, with residue $i e^{-\pi\xi/2}$. Thus $(1+e^{-\pi\xi})\widehat{\operatorname{sech}}(\xi)=2\pi e^{-\pi\xi/2}$. Evenness proves the remaining $\xi$ and gives (488.4).

The periodization of $g_t$ is smooth and absolutely convergent with its derivatives, and its Fourier coefficients decay exponentially by (488.4). Expanding that periodization in its Fourier series and evaluating at zero gives Poisson summation. Consequently the infinite quadrature error is at most

$$
\begin{aligned}
\left|\frac{2h}{\pi}\sum_{k\in\mathbb Z}g_t(kh)-\sqrt t\right|
&\le2\sqrt t\sum_{\ell\ge1}\operatorname{sech}(\pi^2\ell/h)\\
&\le\frac4{e^{\pi^2/h}-1}.
\end{aligned}
\tag{488.5}
$$

The shift by $\theta$ affects only unit-modulus Fourier factors, so this bound is uniform even as $t\downarrow0$. For $0\le t\le1$, $g_t(kh)\le e^{-|k|h}$: for $k\ge0$ use the denominator $e^{2kh}$, and for $k\le0$ use the denominator $t$ when $t>0$. The two omitted tails therefore satisfy

$$
\frac{2h}{\pi}\sum_{|k|>m}g_t(kh)
\le\frac{4h}{\pi}\frac{e^{-mh}}{e^h-1}
\le\frac4\pi e^{-mh}.
\tag{488.6}
$$

With $a=\pi\sqrt m=mh=\pi^2/h\ge\pi$, the sum of (488.5) and (488.6) is bounded by

$$
\left(\frac4{1-e^{-\pi}}+\frac4\pi\right)e^{-a}
<6e^{-a}.
$$

For example $\pi>3$ and $e^3>20$ bound the parenthesis by $80/19+4/3<6$. This proves the uniform estimate, with no positive lower cutoff on $t$. $\square$

## 489. Resolvent compression of the same signed cut

**Theorem 489.1 (finite physical record at rational scales).** In Theorem 487.2 replace $n$ by an integer $m\ge1$. There is an environmental CPTP record and a kept projection $F_T$ with

$$
\dim E_T\le d_Rr(2m+2)+1,
\qquad
\operatorname{Tr}F_T(\rho_T-Y_T)
\ge\operatorname{Tr}F(\rho-Y)-E_m^{\rm rat}(F),
\tag{489.1}
$$

where

$$
E_m^{\rm rat}(F)=\min\left\{
24\sqrt{sLr}\,e^{-\pi\sqrt m},\quad
12\operatorname{osc}(B)\sqrt{sr\,\operatorname{Tr}(F\sigma)}
\,e^{-\pi\sqrt m}\right\}.
\tag{489.2}
$$

All exact identities (486.3)–(486.4) hold. For the full positive spectral projection,

$$
e_T\ge e-48\sqrt{sLr}\,e^{-\pi\sqrt m}.
\tag{489.3}
$$

**Proof.** Set $h=\pi/\sqrt m$ and $c_k=s e^{2kh}>0$. Take the environmental span of the coefficient vectors in $f_i$ and in

$$
u_{ik}=(\sigma+c_kI)^{-1}f_i,
\qquad 1\le i\le r,\quad -m\le k\le m.
\tag{489.4}
$$

These inverses are on the entire physical product carrier; they are well-defined even for singular $\sigma$. There are $2m+2$ vectors per $i$, so its environmental dimension is at most $d_Rr(2m+2)$. Use exactly the CPTP kept-space-plus-flag map (487.7), and again write $A=J\sigma J|_{R\otimes K}$.

Both $f_i$ and $u_{ik}$ belong to $R\otimes K$, and

$$
(A+c_kI_K)u_{ik}=J(\sigma+c_kI)u_{ik}=f_i.
$$

Here $I_K$ denotes the identity of the kept joint carrier $R\otimes K$. Positivity makes $A+c_kI_K$ invertible, so the original and compressed resolvents agree on every $f_i$. Since $A(A+c_kI_K)^{-1}=I_K-c_k(A+c_kI_K)^{-1}$, the two scaled approximants $\sqrt s\,r_m(A/s)F$ and $\sqrt s\,r_m(\sigma/s)F$ agree exactly. Lemma 488.1 and the triangle inequality give

$$
\|(\sqrt A-\sqrt\sigma)F\|_2
\le12\sqrt{sr}\,e^{-\pi\sqrt m}.
$$

The equal-norm identity in (487.9), actual normalization of both benchmarks, and the scalar cancellation in (487.11) continue to hold. Repeating their two quadratic-form estimates gives (489.2). The source term is still exact, and the trace-norm variational formula doubles the signed-test error, giving the constant $48$ in (489.3). $\square$

## 490. Effective positive-cut rank and dimension at a strict score

**Corollary 490.1 (explicit conditional dimension bounds).** Suppose the actual source has $\Delta>0$ and

$$
e^2>(6+\eta)\Delta,\qquad \eta>0,
\qquad a_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}>0.
\tag{490.1}
$$

Choose $b\ge0$, $a>0$ with $b+a<a_\eta$. Define the effective cut rank by

$$
r_b=\min\left\{\operatorname{rank}F:
F\le\mathbf1_{(0,\infty)}(\rho-Y),\quad
2\operatorname{Tr}F(\rho-Y)\ge e-b\sqrt\Delta\right\}.
\tag{490.2}
$$

The minimum is over orthogonal projections; it exists and satisfies $1\le r_b\le r_0\le\operatorname{rank}\rho$. Put

$$
\begin{aligned}
n_a&=\max\left\{0,
\left\lceil\frac{8\sqrt{sLr_b}}{\pi a\sqrt\Delta}-\frac12\right\rceil\right\},\\
m_a&=\max\left\{1,
\left\lceil\frac1{\pi^2}
\left[\log_+\!\left(\frac{48\sqrt{sLr_b}}{a\sqrt\Delta}\right)\right]^2\right\rceil\right\},
\qquad \log_+x=\max\{0,\log x\}.
\end{aligned}
\tag{490.3}
$$

There is a polynomial record of dimension at most $d_Rr_b(n_a+1)+1$, and there is a resolvent record of dimension at most $d_Rr_b(2m_a+2)+1$, each satisfying

$$
0<\Delta_T\le\Delta,
\qquad e_T>\sqrt{(6+\eta/2)\Delta},
\qquad e_T^2/\Delta_T>6+\eta/2.
\tag{490.4}
$$

**Proof.** For a trace-zero Hermitian matrix, its positive spectral projection measures half the unhalved trace norm. Its positive subspace has dimension at most $\operatorname{rank}\rho$: otherwise that subspace meets $\ker\rho$ nontrivially, where $\rho-Y$ has nonpositive quadratic form. The full positive projection is admissible in (490.2). The lower bound $e-b\sqrt\Delta>0$ follows from (490.1) and $b<a_\eta<\sqrt{6+\eta}$, so a minimizing projection has positive rank.

For such a projection put $\delta_F=e/2-\operatorname{Tr}F(\rho-Y)$, so $2\delta_F\le b\sqrt\Delta$. The same proofs as (487.6) and (489.3) give respectively

$$
\begin{aligned}
e_T&\ge e-2\delta_F-\frac{8\sqrt{sLr_b}}{\pi(n+1/2)},\\
e_T&\ge e-2\delta_F-48\sqrt{sLr_b}\,e^{-\pi\sqrt m}.
\end{aligned}
\tag{490.5}
$$

The integer choices (490.3) make the respective final term at most $a\sqrt\Delta$. Thus $e_T\ge e-(b+a)\sqrt\Delta>\sqrt{6+\eta/2}\sqrt\Delta$. Proposition 486.2 gives $\Delta_T\le\Delta$; its equality statement rules out $\Delta_T=0$ because $e_T>0$. This proves (490.4) with the actual denominator. $\square$

For $b=0$ this uses the full positive rank. One may instead choose an effective cut carrying all but $b\sqrt\Delta/2$ of its positive mass. At a fixed loss scale the degree depends on $\sqrt{sLr_b/\Delta}$, while the number of resolvent scales depends on $1+\log_+^2(48\sqrt{sLr_b/\Delta}/a)$. The environmental dimension still multiplies that count by $d_Rr_b$; control of the ratio $sLr_b/\Delta$ alone does not give a uniform dimension bound if $d_Rr_b$ diverges.

There is no quantitative floor assumption on $\sigma$, $P$ or $Q$. This does not remove the displayed likelihood dependence: on the physical retained carrier $L\le\|P\|_\infty/\lambda_{\min}(Q)\le1/\lambda_{\min}(Q)$. A retained floor is a sufficient way to bound $L$, not a hidden hypothesis eliminating it. Also $s\le1$ may be used for a weaker bound. A uniform dimension conclusion follows, for example, if $d_Rr_b$ and $sLr_b/\Delta$ are uniformly bounded with fixed $a,b,\eta$. Simultaneous small loss, growing effective rank and uncontrolled likelihood remain outside that conclusion. For the original retained-qubit question take $d_R=2$. The corollary is conditional on a strict source; it produces no strict above-six seed and supplies no quantitative source-recovery guarantee for the decoder (486.4).

## 491. Exact binary environment drift without reference commutation

**Theorem 491.1 (signed drift of the actual binary record).** In Definition 486.1 let $\Pi$ be any environmental orthogonal projection, put $F=I_R\otimes\Pi$, $S=\sqrt\sigma$, and set

$$
t=\operatorname{Tr}F(\rho-Y),\qquad
\delta=e/2-t\ge0,\qquad
K=FS(I-F),\qquad \gamma=\|K\|_2^2.
\tag{491.1}
$$

Let $T_\Pi$ make the actual binary record

$$
T_\Pi(X)=\operatorname{Tr}(\Pi X)|+\rangle\langle+|
+\operatorname{Tr}((I-\Pi)X)|-\rangle\langle-|,
\tag{491.2}
$$

and let $F_T=I_R\otimes|+\rangle\langle+|$. With the actual $Y_T$ from (486.2),

$$
\begin{aligned}
\operatorname{Tr}F_T(\rho_T-Y_T)&=t-j,\\
j&=\operatorname{Tr}WKK^\dagger-\operatorname{Tr}WK^\dagger K,
\qquad |j|\le\operatorname{osc}(B)\gamma.
\end{aligned}
\tag{491.3}
$$

In addition to $0\le\Delta_T\le\Delta$ and exact retained marginals,

$$
\begin{aligned}
e_T&\ge2|t-j|,\\
e_T&\ge e-2\delta-2\max\{j,0\}
\ge e-2\delta-2\operatorname{osc}(B)\gamma.
\end{aligned}
\tag{491.4}
$$

**Proof.** The two measurement effects sum to the identity, so (491.2) is CPTP and Proposition 486.2 applies. The first reference block is $Q_+=\operatorname{Tr}_E(F\sigma F)$, and its recomputed benchmark trace is $\operatorname{Tr}BQ_+=\operatorname{Tr}WF\sigma F$. The source trace is $\operatorname{Tr}F\rho$. Meanwhile $\operatorname{Tr}FY=\operatorname{Tr}WSFS$.

In the decomposition $F\oplus(I-F)$ write $S=\begin{pmatrix}A&K\\K^\dagger&D\end{pmatrix}$. The diagonal blocks of $F\sigma F$ are $A^2+KK^\dagger,0$, and those of $SFS$ are $A^2,K^\dagger K$. Since $W$ commutes with $F$, it is block diagonal in this decomposition. Their $W$-weighted trace difference is precisely $j$, proving the signed equality. The two positive operators $KK^\dagger,K^\dagger K$ have equal trace $\gamma$, so both $W$ expectations lie in $[\lambda_{\min}(B)\gamma,\lambda_{\max}(B)\gamma]$. Subtracting gives the oscillation bound.

Both residuals have trace zero. The Helstrom variational formula gives $\delta\ge0$ and $e_T/2\ge|t-j|$, hence also $e_T\ge e-2\delta-2j$. Replacing $j$ by its positive part and then by its oscillation upper bound proves (491.4). $\square$

**Corollary 491.2 (conditional strict-score transfer by two flags).** Under (490.1), if for some projection $\Pi$ and some $0<a<a_\eta$,

$$
2\delta+2\max\{j,0\}\le a\sqrt\Delta,
\tag{491.5}
$$

then the dimension-two environment record has $\Delta_T>0$ and $e_T^2/\Delta_T>6+\eta/2$. In particular a projection $F=I_R\otimes\Pi$ attaining the global Helstrom maximum $\operatorname{Tr}F(\rho-Y)=e/2$, with $j\le0$, preserves at least the original score, provided the original loss is positive and $e>0$.

**Proof.** Inequality (491.4) gives $e_T\ge e-a\sqrt\Delta>\sqrt{6+\eta/2}\sqrt\Delta$. Apply the actual entropy comparison and equality clause of Proposition 486.2 exactly as in Corollary 490.1. In the final case the stronger equality (491.3) gives $e_T\ge e$, so $0<\Delta_T\le\Delta$ proves the score comparison. Existence of such a projection for an arbitrary strict source is not asserted. $\square$

## 492. Optimizing the flag test and its supported entropy bound

**Proposition 492.1 (the exact effective environmental pair).** For any $B\ge0$ of Definition 486.1 define

$$
\rho_E=\operatorname{Tr}_R\rho,\qquad
\tau_E=\operatorname{Tr}_R(W^{1/2}\sigma W^{1/2}).
\tag{492.1}
$$

Then $\tau_E$ is a density, and also equals $\operatorname{Tr}_R(W\sigma)$; the latter expression is interpreted by the partial-trace cyclic identity, not as positivity of $W\sigma$. For every environmental effect $0\le\Pi\le I$, its actual binary-record flag test has expectation

$$
\operatorname{Tr}\Pi(\rho_E-\tau_E).
\tag{492.2}
$$

For (491.1) the original sign deficit is $e/2-\operatorname{Tr}\Pi(\rho_E-Y_E)$ with $Y_E=\operatorname{Tr}_R Y$. Optimizing the flag probability can leave a positive original sign deficit. Its maximum over all such effects and binary records is $\|\rho_E-\tau_E\|_1/2$, attained by the positive spectral projection. The full compressed trace norm may be larger than twice this particular flag expectation.

**Proof.** Positivity follows from the first expression, and its trace is $\operatorname{Tr}QB=1$. Testing the partial trace against an arbitrary environmental operator and cycling the two $W^{1/2}$ factors proves the second expression. For an effect $\Pi$, the first output reference block is $Q_+=\operatorname{Tr}_E((I_R\otimes\sqrt\Pi)\sigma(I_R\otimes\sqrt\Pi))$. Its recomputed return trace is $\operatorname{Tr}BQ_+=\operatorname{Tr}\Pi\tau_E$. Subtract the source flag probability and use the trace-zero Hermitian variational formula. The projection maximizer is among these admissible effects. This test reads the flag alone and discards retained-system information, which explains the final limitation. $\square$

**Theorem 492.2 (flag entropy, including singular joint references).** Assume $B>0$ on $R=\operatorname{supp}Q$, with no uniform lower eigenvalue bound. Put

$$
\kappa_{\rm out}=D(P\Vert Q)-\operatorname{Tr}P\log B\ge0.
\tag{492.3}
$$

Then, on the actual effective environmental support,

$$
\begin{aligned}
\operatorname{supp}\rho_E&\subseteq\operatorname{supp}\tau_E,
\\
D(\rho_E\Vert\tau_E)&\le\Delta+\kappa_{\rm out},
\\
\|\rho_E-\tau_E\|_1^2&\le2(\Delta+\kappa_{\rm out}).
\end{aligned}
\tag{492.4}
$$

If $P,Q$ commute and are faithful on this common retained support, $\kappa_{\rm out}=0$. Thus four times the square of the optimized flag expectation in Proposition 492.1 is at most $2\Delta$. This bounds that flag test; it does not bound the full $e_T$ of a quantum retained-system-plus-flag record.

**Proof.** First verify the supports. If $b_-,b_+>0$ are the extreme eigenvalues of $B$, partial-trace cyclicity and positivity imply

$$
b_-\sigma_E\le\tau_E\le b_+\sigma_E,
\qquad \sigma_E=\operatorname{Tr}_R\sigma.
\tag{492.5}
$$

For example, each environmental vector tests $B$ against the positive retained matrix obtained from $\sigma$ by that vector. Thus $\operatorname{supp}\tau_E=\operatorname{supp}\sigma_E$. Also $\rho\le c\sigma$ for finite $c$, so $\rho_E\le c\sigma_E$. Restrict $E$ to $E_{\rm eff}=\operatorname{supp}\sigma_E$, of dimension $q\ge1$. Both joint states are supported on $R\otimes E_{\rm eff}$; $\tau_E$ is strictly positive there. The joint reference can still be singular.

For any Hermitian $H$ on $E_{\rm eff}$ the Gibbs variational inequality and Golden–Thompson give

$$
D(\rho\Vert\sigma)-\operatorname{Tr}P\log B
\ge\operatorname{Tr}\rho_EH-\log\operatorname{Tr}\tau_Ee^H.
\tag{492.6}
$$

To justify this even when the joint reference is singular, let $D_0=\dim(R\otimes E_{\rm eff})$ and $\sigma_\varepsilon=(\sigma+\varepsilon I)/(1+\varepsilon D_0)>0$. Apply Gibbs with the Hermitian perturbation $A=\log B\otimes I+I\otimes H$. The two summands of $A$ commute, so

$$
\operatorname{Tr}e^{\log\sigma_\varepsilon+A}
\le\operatorname{Tr}\sigma_\varepsilon e^A
=\operatorname{Tr}\sigma_\varepsilon(B\otimes e^H).
$$

Insert this upper bound in the Gibbs inequality and let $\varepsilon\downarrow0$. Supported $\rho$ has $D(\rho\Vert\sigma_\varepsilon)\to D(\rho\Vert\sigma)$, and the last partition trace tends to the positive number $\operatorname{Tr}\tau_Ee^H$. This proves (492.6) without taking a logarithm of $\sigma$ outside its support.

A single-copy supremum of the right side of (492.6) is not, in general, the quantum relative entropy of a noncommuting pair. The following tensor-power argument supplies the missing step. Apply (492.6) to $\rho^{\otimes n},\sigma^{\otimes n},B^{\otimes n}$, allowing an arbitrary Hermitian $H$ on $E_{\rm eff}^{\otimes n}$. Its left side is

$$
nC,\qquad C=D(\rho\Vert\sigma)-\operatorname{Tr}P\log B
=\Delta+\kappa_{\rm out}.
$$

Let $\alpha=\rho_E$, $\beta=\tau_E$, and pinch $\alpha^{\otimes n}$ by the spectral projections of $\beta^{\otimes n}$, obtaining $\bar\alpha_n$. If $v_n$ is their number, then $v_n\le(n+1)^{q-1}$: the $q$ eigenvalue multiplicities are determined by the first $q-1$ counts. The pinching inequality is

$$
\alpha^{\otimes n}\le v_n\bar\alpha_n.
\tag{492.7}
$$

Indeed for orthogonal projections $P_j$ summing to the identity, Cauchy–Schwarz gives $\|\sqrt\omega\sum_jP_jz\|^2\le v_n\sum_j\|\sqrt\omega P_jz\|^2$ for every vector $z$. Operator monotonicity of the logarithm, with restriction or positive regularization on zero eigenvalues, now gives

$$
\begin{aligned}
nD(\alpha\Vert\beta)-D(\bar\alpha_n\Vert\beta^{\otimes n})
&=D(\alpha^{\otimes n}\Vert\bar\alpha_n)\\
&\le\log v_n.
\end{aligned}
\tag{492.8}
$$

The identity uses that $\log\bar\alpha_n$ and $\log\beta^{\otimes n}$ are block diagonal for the pinching, so their expectations are unchanged by it. For $u>0$ take

$$
H_u=\log(\bar\alpha_n+uI)-\log\beta^{\otimes n}.
$$

The two matrices in this expression commute. Consequently $\operatorname{Tr}\beta^{\otimes n}e^{H_u}=1+u q^n$, and $\operatorname{Tr}\alpha^{\otimes n}H_u\to D(\bar\alpha_n\Vert\beta^{\otimes n})$ as $u\downarrow0$. Substitute in the $n$-copy version of (492.6) and then use (492.8). It follows that

$$
nC\ge nD(\alpha\Vert\beta)-\log v_n.
$$

Divide by $n$ and let $n\to\infty$, using $\log v_n/n\le(q-1)\log(n+1)/n\to0$. This proves the entropy inequality in (492.4). Pinsker in the unhalved convention proves its norm consequence.

Finally, apply Gibbs and Golden–Thompson on the retained carrier with perturbation $\log B$. Since $\operatorname{Tr}QB=1$, one has

$$
D(P\Vert Q)\ge\operatorname{Tr}P\log B
-\log\operatorname{Tr}e^{\log Q+\log B}
\ge\operatorname{Tr}P\log B.
$$

This proves (492.3). If $P,Q$ commute then $B=PQ^{-1}$ and $\log B=\log P-\log Q$, so the correction is zero. The support and logarithm argument above requires $B>0$ on the retained reference support; no finite entropy assertion of this form for arbitrary singular $B$ is being inferred from $\log B$ on a smaller, possibly non-invariant support. $\square$


**Corollary 492.3 (Commuting retained marginals with singular source).** If $P,Q$ commute, $D(\rho_E\Vert\tau_E)\le\Delta$ and $\|\rho_E-\tau_E\|_1^2\le 2\Delta$, including singular $P$.

**Proof.** Mix $\rho$ with $\varepsilon\sigma$ at fixed $\sigma$. The actual likelihood becomes $(1-\varepsilon)B+\varepsilon I$ on the reference support and the mixed retained marginals still commute. Apply Theorem 492.2 with zero correction. The losses converge by continuity on the two fixed reference supports. The environmental pairs converge, so lower semicontinuity of relative entropy gives the claimed bound. Pinsker gives the norm estimate. $\square$

## 493. The exact reference-commutation sector already has coefficient two

**Proposition 493.1 (commutation gives the actual entropy identity).** In Definition 486.1, allow singular $B$ and assume $[\sigma,W]=0$. Then $[Q,B]=0$, $[P,Q]=0$ and

$$
D(\rho\Vert Y)=\Delta,\qquad e^2\le2\Delta.
\tag{493.1}
$$

Thus this exact commutation sector contains no positive-loss source with actual squared trace score greater than two, in particular no strict above-six source.

**Proof.** Partial trace of $\sigma W=W\sigma$ gives $QB=BQ$. Since $P=\sqrt Q B\sqrt Q$, it follows that $P=QB$ and $P,Q$ commute. Let $G=\operatorname{supp}B=\operatorname{supp}P$ on the retained carrier. Positivity and the source marginal imply $\rho$ is supported on $G\otimes E$. The joint reference commutes with this projection and with $W$. Therefore on $\operatorname{supp}\sigma\cap(G\otimes E)$ the product $Y=\sigma W$ is strictly positive and

$$
\log Y=\log\sigma+\log W.
$$

This space contains $\operatorname{supp}\rho$, so every entropy in (493.1) is well-defined and finite. The simultaneous retained logarithms give $\operatorname{Tr}\rho\log W=\operatorname{Tr}P\log B=D(P\Vert Q)$. Substitution proves the identity; Pinsker gives the bound. No logarithm is evaluated on $\ker B$. $\square$

The hypotheses of Theorems 487.2, 489.1 and 491.1 do not impose this commutation. A score-preserving statement restricted to $[\sigma,W]=0$ would be vacuous as a localization mechanism for a strict above-six seed. Commuting retained marginals alone only give the flag-test statement in Theorem 492.2 and are not identified with this full commutation hypothesis.

## 494. An independently recomputed faithful rational drift example

**Proposition 494.1 (favorable drift under genuine recomputation).** Order coordinates as $(R0E0,R0E1,R1E0,R1E1)$ and let

$$
S_0=\begin{pmatrix}2&0&0&1\\0&2&0&0\\0&0&2&0\\1&0&0&2\end{pmatrix},
\quad \sigma=S_0^2/18,\quad B=\operatorname{diag}(1/2,3/2),
\quad W=B\otimes I_E,
$$

$$
Y=S_0WS_0/18,\qquad
\rho=Y+\frac{|R1E0\rangle\langle R1E0|-|R0E1\rangle\langle R0E1|}{18}.
\tag{494.1}
$$

These are faithful densities with the actual marginals $Q=I_R/2$ and $P=\operatorname{diag}(1/4,3/4)$, so $B$ really is $Q^{-1/2}PQ^{-1/2}$. For $F=I_R\otimes|E0\rangle\langle E0|$,

$$
e=1/9,\quad t=1/18,\quad\delta=0,
\quad\gamma=1/18,\quad j=-1/18,
\quad [\sigma,W]\ne0,\quad[\sigma,F]\ne0.
\tag{494.2}
$$

After the actual binary environment record, using the same coordinate order with $E$ replaced by its flag,

$$
\begin{aligned}
\sigma_T&=\frac1{36}\operatorname{diag}(10,8,8,10),\\
\rho_T&=\frac1{36}\operatorname{diag}(7,2,14,13),\\
Y_T&=\frac1{36}\operatorname{diag}(5,4,12,15),\\
\rho_T-Y_T&=\frac1{18}\operatorname{diag}(1,-1,1,-1),
\qquad e_T=2/9=2e.
\end{aligned}
\tag{494.3}
$$

Both actual losses are strictly positive, $\Delta_T\le\Delta$, and the actual squared score increases by at least a factor four. This example lies below strict above-six and has no such seed implication.

**Proof.** Independent multiplication gives

$$
S_0^2=\begin{pmatrix}5&0&0&4\\0&4&0&0\\0&0&4&0\\4&0&0&5\end{pmatrix},
\quad
Y=\frac1{36}\begin{pmatrix}7&0&0&8\\0&4&0&0\\0&0&12&0\\8&0&0&13\end{pmatrix},
\quad
\rho=\frac1{36}\begin{pmatrix}7&0&0&8\\0&2&0&0\\0&0&14&0\\8&0&0&13\end{pmatrix}.
\tag{494.4}
$$

In particular $\operatorname{Tr}S_0^2=18$, which fixes the denominator. All three densities have trace one. The eigenvalues of $S_0$ are $1,2,2,3$, so its positive square root relation is $\sqrt\sigma=S_0/\sqrt{18}$ and $\lambda_{\min}(\sigma)=1/18$. The nontrivial block of $\rho$ has determinant $27/36^2>0$ and eigenvalues $(10\pm\sqrt{73})/36$; its other eigenvalues are $1/18,7/18$. Hence $\rho$ is faithful, with minimum eigenvalue $(10-\sqrt{73})/36>0$. Partial traces of (494.4) give exactly the stated $P,Q$. The uncorrected retained diagonal of $Y$ is $(11/36,25/36)$; it is not the source marginal.

The residual before recording is $\operatorname{diag}(0,-1,1,0)/18$. Thus $F$ measures all its positive mass, even though it also includes a zero residual coordinate. Since $FS(I-F)$ has its single nonzero matrix entry $1/\sqrt{18}$ from coordinate $4$ to coordinate $1$, $\gamma=1/18$ and $j=(1/2-3/2)/18=-1/18$. The reference entry $\sigma_{14}=2/9$ links distinct $W$ eigenvalues and opposite $F$ sectors, proving both noncommutations.

Recording the environment erases this off-diagonal entry and gives the first two matrices in (494.3). Each reference block is diagonal on $R$, so the actual benchmark diagonal is exactly $W_T\sigma_T$, yielding its displayed four entries. The first-flag signed expectation is $1/9=t-j=e_T/2$, so the flag test attains the output trace norm. For completeness the effective pair is

$$
\rho_E=\operatorname{diag}(7/12,5/12),\qquad
\tau_E=\operatorname{diag}(17/36,19/36),
\quad \|\rho_E-\tau_E\|_1=2/9.
\tag{494.5}
$$

The diagonal output also permits an exact expression for the true denominator:

$$
\Delta_T=D(\rho_T\Vert Y_T)
=\frac{7\log(7/5)+2\log(1/2)+14\log(7/6)+13\log(13/15)}{36}>0.
\tag{494.6}
$$

The identity follows either by expanding the three diagonal entropies or from Proposition 493.1 applied to the recorded reference; strict positivity follows because the two faithful densities differ. Data processing gives $\Delta\ge\Delta_T>0$. With $\lambda_\pm=(10\pm\sqrt{73})/36$, the original true denominator is independently

$$
\begin{aligned}
\Delta={}&\lambda_+\log\lambda_++\lambda_-\log\lambda_-
+\frac7{18}\log\frac7{18}
-\frac12\log\frac12-\frac49\log\frac29\\
&-\frac14\log\frac12-\frac34\log\frac32.
\end{aligned}
\tag{494.7}
$$

To check this expression, the two eigenvectors of the reference's $(1,4)$ block are $(|1\rangle\pm|4\rangle)/\sqrt2$, with eigenvalues $1/2,1/18$. Their source expectations are respectively $1/2,1/18$; the other reference eigenvalues are both $2/9$. Insert these expectations and the source eigenvalues into $D(\rho\Vert\sigma)$, then subtract $D(P\Vert Q)=\tfrac14\log(1/2)+\tfrac34\log(3/2)$.

It follows exactly that

$$
\frac{e_T^2/\Delta_T}{e^2/\Delta}=4\frac\Delta{\Delta_T}\ge4.
$$

Moreover Proposition 493.1 on the output gives $e_T^2\le2\Delta_T$, so $e^2/\Delta\le1/2$ and $e_T^2/\Delta_T\le2$. These rigorous upper bounds already place both scores below six without numerical entropy estimates. $\square$

**Corollary 494.2 (arbitrary faithful spectator size, with its floor dependence).** Tensor both states in Proposition 494.1 with any faithful density $\omega$ on an arbitrary finite environment $A$, and use the record $T_\Pi\circ\operatorname{Tr}_A$ on $E\otimes A$. All quantities in (494.2)–(494.7), both retained marginals and the recorded states stay the same. The source and reference remain faithful on the full enlarged product.

**Proof.** The actual likelihood is still $B$, the ordinary return is $Y\otimes\omega$, and the residual is $(\rho-Y)\otimes\omega$. Trace norms multiply by $\operatorname{Tr}\omega=1$, and the common spectator entropy cancels in the loss. With the sign $F\otimes I_A$, the root off-block is $K\otimes\sqrt\omega$, so its Hilbert–Schmidt square and the drift remain unchanged. Tracing out $A$ before recording recovers (494.3). Faithfulness follows by tensoring positive definite matrices. There is no uniform full joint floor in unbounded spectator dimension: the reference floor is $\lambda_{\min}(\omega)/18$, which is at most $1/(18\dim A)$. The retained reference floor stays $1/2$. $\square$

## 495. The same measured experiment on products

**Corollary 495.1 (Finite measured source/return experiment).** Let $F_1,\ldots,F_l$ be effects with sum at most identity, let $r_i=\operatorname{rank}F_i$, and use the complementary effect $F_0=I-\sum_{i=1}^lF_i$. For any $m\ge1$ there is one physical compression of environment dimension at most $d_R(2m+2)\sum_i r_i+1$, and a corresponding output POVM with the same outcome labels. It preserves the source probabilities exactly. If $b,b_T$ are the original and recomputed benchmark probabilities and
$$
\epsilon=\min\left\{1,\ 24\sqrt{sL}\,e^{-\pi\sqrt m}\sum_{i=1}^l\sqrt{r_i}\right\},
$$
then $\operatorname{TV}(b,b_T)\le\epsilon$ and $\operatorname{TV}(b^{\otimes N},b_T^{\otimes N})\le\sqrt{2N\epsilon}$ for all $N\ge1$. The two measured binary experiments on $N$ copies admit the identity comparison on the common classical labels with this maximum label error in both directions.

**Proof.** Include in the span of Theorem 489.1 the environmental coefficients of a basis of each $\operatorname{ran} F_i$ and of its specified resolvent vectors. On the output keep the same effects on the retained block and complete them with their complement. The adjoint pulls back each effect exactly, including the complement, so all source probabilities agree. In the approximation argument replace the right factor by $\sqrt{F_i}$. It has Hilbert–Schmidt norm at most $\sqrt{r_i}$ and lies in the span on which the rational approximants agree. Thus $|b_i-b_{T,i}|\le 24\sqrt{s Lr_i}e^{-\pi\sqrt m}$. The change in outcome zero is the negative of the sum of the other changes. This proves the one-copy total variation bound. Classical root fidelity is at least $1-\epsilon$ and multiplies on products, so total variation on products is at most $\sqrt{1-(1-\epsilon)^{2N}}\le\sqrt{2N\epsilon}$. The source probabilities still agree exactly. The comparison uses the measured experiments, and for a prior $\pi$ on the benchmark label the optimal Bayes risks differ by at most $\pi\sqrt{2N\epsilon}$. In particular the error vanishes along bounded $N\Delta$ windows whenever $\epsilon=o(\Delta)$. $\square$

## 追加锚（本行以下为增补区）

## 496. Weighted reference corners and a direct signed compression

This batch continues §495 at Theory pin `bb001b7bd06e074b114c507721edf26358339bd0`. It gives a reference-tail alternative to the source-cut resolvent records of §§489–490, an analytic limitation of the chosen hard record, and a smooth record for collective experiments.

**Definition 496.1 (supported physical data and weighted tail).** Let $\rho,\sigma$ be densities on $R\otimes E$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and restrict $R$ to $\operatorname{supp}Q$. Put

$$
\begin{aligned}
P&=\operatorname{Tr}_E\rho,&Q&=\operatorname{Tr}_E\sigma,&B&=Q^{-1/2}PQ^{-1/2},&W&=B\otimes I_E,\\
Y&=\sqrt\sigma W\sqrt\sigma,&e&=\|\rho-Y\|_1,&\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q),&d&=\dim R.
\end{aligned}
$$

Inverse powers are support inverses, logarithms are natural, and trace norms are unhalved. Neither $\rho,\sigma$ nor $P$ need be faithful; positivity puts both joint states on the displayed physical carrier. Let $H$ be a rank-$r$ orthogonal projection commuting with $\sigma$, allowing subprojections in degenerate eigenspaces. Define

$$
Y_h=HYH,\qquad \tau=\operatorname{Tr}(W\sigma(I-H))=1-\operatorname{Tr}Y_h\in[0,1],\qquad g(t)=\sqrt{t(4-3t)}.
$$

The corner has trace $1-\tau$ and remains unnormalized throughout the signed argument. The tail is weighted by the actual retained likelihood $B$, rather than just by reference mass.

**Lemma 496.2 (sharp corner estimate).** For any density $Z$ and projection $H$, if $t=\operatorname{Tr}((I-H)Z)$, then $\|Z-HZH\|_1\le g(t)$.

Proof. Purify $Z$ by a unit vector $v=h+\ell$ whose two components are the projections by $H\otimes I$ and its complement. Their squared norms are $1-t,t$. In their normalized span, $|v\rangle\langle v|-|h\rangle\langle h|$ has matrix

$$
\begin{pmatrix}0&\sqrt{t(1-t)}\\ \sqrt{t(1-t)}&t\end{pmatrix},
$$

of trace norm $g(t)$. Partial trace contracts the Hermitian trace norm; the endpoints follow directly. Sharpness already occurs for actual Petz data: $E=\mathbb C$, $\sigma=Q=\operatorname{diag}(1/3,2/3)$, $\rho=P=|v\rangle\langle v|$, $v=(3/5,4/5)$, and $H=|0\rangle\langle0|$. Here $Y=\rho$, $t=16/25$, and the corner error is $8\sqrt{13}/25$. This proves sharpness of the corner estimate, not of a compression constant or a positive-loss score. $\square$

**Theorem 496.3 (hard reference-tail record).** There is an environment-only CPTP map $T$ with $\dim E_T\le2dr+1$ such that, writing $\mathcal C=\mathrm{id}_R\otimes T$,

$$
\begin{gathered}
\rho_T=\mathcal C(\rho),\quad\sigma_T=\mathcal C(\sigma),\quad P_T=P,\quad Q_T=Q,\quad W_T=B\otimes I_{E_T},\\
Y_T=\sqrt{\sigma_T}W_T\sqrt{\sigma_T},\quad
\operatorname{Tr}Y_T=\operatorname{Tr}Y=1,\quad 0\le\Delta_T\le\Delta,\\
e_T:=\|\rho_T-Y_T\|_1\ge e-2g(\tau),\qquad
\Delta_T=D(\rho_T\Vert\sigma_T)-D(P\Vert Q).
\end{gathered}
$$

Proof. Let $F=\mathbf1_{(0,\infty)}(Y_h-\rho)$. Its rank is at most $r$: a larger positive subspace would meet $\ker Y_h$, where the quadratic form is nonpositive. Let $K\subseteq E$ span all environmental coefficients of bases of $\operatorname{ran}H$ and $\operatorname{ran}F$. Thus $\dim K\le d(r+\operatorname{rank}F)\le2dr$. With $\Pi=\Pi_K$, use literally

$$
T(X)=\Pi X\Pi|_K\ \oplus\ \operatorname{Tr}((I-\Pi)X)|\perp\rangle\langle\perp|.
$$

The Kraus operators are the kept projection and $|\perp\rangle\langle u|$ for an orthonormal basis of $K^\perp$; their adjoint squares sum to $I_E$. Hence $\operatorname{Tr}_{E_T}\mathcal C(X)=\operatorname{Tr}_E X$ for every joint operator $X$, preserving both actual marginals, including off-diagonal entries. Omit the flag if $K=E$.

Put $J=I_R\otimes\Pi$. Since $H,F\le J$ and $[H,\sigma]=0$, the kept reference $A=J\sigma J|_{R\otimes K}$ satisfies $AH=HA=\sigma H$. Spectral calculus and $[J,W]=0$ give, under the kept identification,

$$
HY_TH=HYH=\mathcal C(Y_h),\qquad \operatorname{Tr}((I-H)Y_T)=\tau.
$$

This uses the square root of the actual output reference; no identity $Y_T=\mathcal C(Y)$ is presumed. Lemma 496.2 bounds both $\|Y-Y_h\|_1$ and $\|Y_T-\mathcal C(Y_h)\|_1$ by $g(\tau)$.

For $Z=Y_h-\rho$, $\operatorname{Tr}Z=-\tau$. The kept copy $F_T$ satisfies $\mathcal C^*(F_T)=F$. The Hermitian variational formula, with the trace term retained, gives

$$
\|\mathcal C(Z)\|_1\ge2\operatorname{Tr}(F_T\mathcal C(Z))-\operatorname{Tr}\mathcal C(Z)
=2\operatorname{Tr}(FZ)-\operatorname{Tr}Z=\|Z\|_1.
$$

CPTP contraction gives equality. Two triangle inequalities now prove $e_T\ge e-2g(\tau)$, without an extra $\tau$ penalty. Support containment survives $\mathcal C$; data processing through $\mathcal C$ and then retained partial trace gives $0\le\Delta_T\le\Delta$. Equality $\Delta_T=0$ implies $\rho_T=Y_T$ by the ordinary Petz equality theorem, as in Proposition 486.2. $\square$

## 497. Strict scores, prior transfer and genuinely growing ranks

**Corollary 497.1 (explicit strict-score budget).** Suppose $\Delta>0$, $e^2>(6+\eta)\Delta$, and $\eta>0$. Set $\gamma=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. Either of the following conditions suffices:

$$
4\tau(4-3\tau)\le\gamma^2\Delta,\qquad\text{or, more simply,}\qquad
\tau\le\gamma^2\Delta/16.
$$

Then the record of Theorem 496.3 satisfies $0<\Delta_T\le\Delta$ and $e_T^2/\Delta_T>6+\eta/2$.

Proof. The budget implies $2g(\tau)\le\gamma\sqrt\Delta$, so $e_T>\sqrt{(6+\eta/2)\Delta}$. Zero output loss would force $e_T=0$; dividing by the actual positive $\Delta_T\le\Delta$ proves the claim. The dimension estimate uses the reference-corner rank and the displayed weighted-tail budget, with arbitrary source rank and supported retained likelihood. $\square$

**Proposition 497.2 (one record for finitely many priors).** For priors $p_1,\ldots,p_q\in[0,1]$, include the coefficients of $F_j=\mathbf1_{(0,\infty)}((1-p_j)Y_h-p_j\rho)$ along with those of $H$. One map of dimension at most $dr(q+1)+1$ satisfies, for every $j$,

$$
\|p_j\rho_T-(1-p_j)Y_T\|_1\ge
\|p_j\rho-(1-p_j)Y\|_1-2(1-p_j)g(\tau).
$$

Proof. Each $F_j$ has rank at most $r$. Apply the exact signed-corner preservation argument with its actual trace $(1-p_j)(1-\tau)-p_j$, then the two benchmark triangle inequalities. Thus optimal Bayes error increases by at most $(1-p_j)g(\tau)$. Include $1/2$ among the priors to retain the original sign without an additional span. A prior grid of mesh $\delta$ gives all-prior norm loss at most $2g(\tau)+4\delta$, since both testing norms are $2$-Lipschitz; this is approximate, rather than exact all-prior preservation at fixed dimension. $\square$

**Proposition 497.3 (non-spectator rational family).** For $m\ge1$, let $E=\bigoplus_{j=0}^m\mathbb C^2$ and define

$$
\begin{gathered}
P=\operatorname{diag}(3/5,2/5),\quad Q=I_2/2,\quad B=2P,\quad k=1000(m+1),\\
a=(k^2-3)/(k^2+3),\quad b=2k/(k^2+3),\quad a^2+3b^2=1,\\
G=|\Phi^+\rangle\langle\Phi^+|,\quad \Phi^+=(|00\rangle+|11\rangle)/\sqrt2,\quad S=bI_4+(a-b)G,\\
\sigma_0=S^2,\quad Y_0=S(B\otimes I_2)S,\quad \rho(p)=P\otimes\operatorname{diag}(p,1-p),\\
\epsilon=[10^6(m+1)^2]^{-1},\quad w_0=1-\epsilon,\quad w_j=\epsilon/m,\\
p_0=1/2,\quad p_j=1/3+j/[3(m+1)]\ (1\le j\le m),\\
\rho_m=\bigoplus_{j=0}^m w_j\rho(p_j),\qquad \sigma_m=\bigoplus_{j=0}^m w_j\sigma_0.
\end{gathered}
$$

Both joint states are rational and faithful of rank $4(m+1)$, with actual retained marginals $P,Q$. For the rank-one $H=G$ in the first summand, $\tau=1-w_0a^2\to0$, whereas the positive rank of $\rho_m-Y_m$ is $3(m+1)$. The hard record has environment dimension three for every $m$ and actual outputs

$$
\rho_T=w_0\rho(1/2)\oplus\epsilon P,\quad
\sigma_T=w_0\sigma_0\oplus\epsilon Q,\quad Y_T=w_0Y_0\oplus\epsilon P.
$$

Proof. $S$ is the positive root with eigenvalues $a,b,b,b$, and $\operatorname{Tr}_E\sigma_0=Q$. The head even block of $Y_h-\rho_m$ has determinant $w_0^2(3/50-a^2/4)<0$, while all other directions are negative. Its positive vector and $H$ therefore have coefficient span exactly the head environmental $\mathbb C^2$. In each full block of $\rho_m-Y_m$, both odd entries are positive; the expectations in $\Phi^+$ and $\Phi^-$ have opposite signs, using $a^2>2/5$ and $b^2<2/15$. Thus that block has positive rank three. Taking actual partial traces of the discarded blocks gives the displayed outputs. In contrast, $\mathcal C(Y_m)=w_0Y_0\oplus\epsilon\operatorname{Tr}_E Y_0$, and $\operatorname{Tr}_E Y_0\ne P$. The high/low coherence is nonzero. The source conditionals $p_j$ vary across the displayed environment blocks, so the sector label is correlated with its source block state. $\square$

The exact true losses, rather than Hessian substitutes, are

$$
\begin{aligned}
c(p)&=(2+p)/10,\quad d(p)=p\log p+(1-p)\log(1-p)-\log2-c(p)\log a^2-(1-c(p))\log b^2,\\
\Delta_m&=w_0d(1/2)+(\epsilon/m)\sum_{j=1}^m d(p_j),\quad
\Delta_T=w_0d(1/2),\quad e_T=w_0\|\rho(1/2)-Y_0\|_1.
\end{aligned}
$$

These follow by diagonalizing $\sigma_0$ and cancelling $D(P\Vert Q)$. They give positive-loss coverage, not an above-six seed: $b<10^{-3}$ and $c(p)\le4/15$ imply $d(p)\ge(11/15)\log10^6-2\log2>2/3$, while $e\le2$.

An exactly disposable spectator limits the hypothesis: tensor any fixed pair with $I_s/s$ on an extra environment. Its marginals, $e,\Delta$ are unchanged and partial trace disposes of it exactly, but every rank-$r$ projection obeys $\operatorname{Tr}(HY_s)\le r\|Y\|_\infty/s$. Thus $\tau\ge1-r\|Y\|_\infty/s$, even when $H$ reduces the new reference. This obstructs fixed-rank weighted tails, not compression itself; its application to a strict class is conditional on a strict seed existing.

## 498. Analytic square-root obstruction for the chosen hard map

**Proposition 498.1 (physical loss of order $\sqrt\tau$).** The hard high-plus-sign record in Theorem 496.3 need not have an $O(\tau)$ residual loss, even for $d=2$ and $r=1$.

Proof. Take $E=\mathbb C^3$, $h=|0\rangle e_0$, $v=|1\rangle e_1$, $\xi=1/10$, and

$$
C_0=\begin{pmatrix}3&1&1\\1&3&-1\\1&-1&3\end{pmatrix},\qquad
A=C_0^2/66,\qquad \operatorname{spec}C_0=\{1,4,4\},\qquad\operatorname{Tr}A=1/2.
$$

For $0<t<1$ let $\rho_t$ be the pure state of $\sqrt{1-t^2}h+tv$. Set $\sigma_t=(|h\rangle\langle h|/2+\sigma_\ell(t))/(1+t^2)$, where on $\mathbb C|0\rangle e_2\oplus(|1\rangle\otimes E)$,

$$
\sigma_\ell(t)=\begin{pmatrix}t^2&\xi t e_2^\dagger\\\xi t e_2&A\end{pmatrix},\qquad
P_t=\begin{pmatrix}1-t^2&0\\0&t^2\end{pmatrix},\qquad
Q_t=\frac1{1+t^2}\begin{pmatrix}1/2+t^2&\xi t\\\xi t&1/2\end{pmatrix}.
$$

Put zero on the unused $|0\rangle e_1$. The Schur margin is exactly $1-\xi^2(A^{-1})_{22}=301/400>0$, so this is a supported physical pair with the displayed actual marginals. $H=|h\rangle\langle h|$ reduces $\sigma_t$. Taylor expansion of $Q_t^{-1/2}$ at $I/2$ yields

$$
(B_t)_{01}=-2\xi t+O(t^2),\quad (B_t)_{00}=2+O(t^2),\quad (B_t)_{11}=O(t^2),\quad \tau_t=O(t^2).
$$

For $\alpha_t=1-\tau_t>0$, the $h,v$ block of $Y_h-\rho_t$ has determinant $-\alpha_t t^2<0$ and nonzero off-diagonal entry $-t\sqrt{1-t^2}$. Thus its positive vector has both coordinates nonzero and the specified hard kept space is exactly $K=\operatorname{span}(e_0,e_1)$, with a literal flag for $e_2$.

The low reference root tends to $0\oplus A^{1/2}$. The low-to-high column of the actual return is $-\sqrt2\xi t(|1\rangle\otimes A^{1/2}e_0)+o(t)$: the $|0\rangle$ part of $W_th$ stays wholly in $H$, while its $|1\rangle$ coefficient is $-2\xi t+O(t^2)$. Both diagonal residual blocks have trace norm $O(t^2)$. Consequently, with $A_K$ the principal $e_0,e_1$ block,

$$
e(t)=2t\|e_1+\sqrt2\xi A^{1/2}e_0\|+o(t),\qquad
e_T(t)=2t\|e_1+\sqrt2\xi A_K^{1/2}e_0\|+o(t).
$$

The second expansion uses the actual compressed reference, whose kept low block is $A_K/(1+t^2)$, and the unchanged $B_t$. Exactly,

$$
\begin{gathered}
\operatorname{spec}A_K=\{16/66,6/66\},\quad
\|A^{1/2}e_0\|^2=\|A_K^{1/2}e_0\|^2=1/6,\\
\langle e_1,A^{1/2}e_0\rangle=1/\sqrt{66},\qquad
\langle e_1,A_K^{1/2}e_0\rangle=(4-\sqrt6)/(2\sqrt{66}),\\
e(t)-e_T(t)=c_0t+o(t),\qquad
c_0=2\left[\sqrt{\frac{301}{300}+\frac1{5\sqrt{33}}}
-\sqrt{\frac{301}{300}+\frac{4-\sqrt6}{10\sqrt{33}}}\right]>0.
\end{gathered}
$$

The strict sign follows from $\sqrt6>2$. Together with Theorem 496.3, $c_0t+o(t)\le4\sqrt{\tau_t}$ implies $\tau_t=\Theta(t^2)$; hence the loss is $\Theta(\sqrt{\tau_t})$. This is an analytic asymptotic proof. The symbolic replay checks the exact physical marginal, Schur positivity, determinant and root-overlap signs; finite replay values do not establish the asymptotic order. The example concerns this chosen hard map, whose input environment already has dimension three. It is neither a lower bound over all comparable environment channels nor an above-six seed. $\square$

## 499. Smooth shells and a common collective statistical experiment

**Theorem 499.1 (smooth achievability).** Assume $r\ge1$, $\tau<1$, and let $L\ge1$ be an integer. There is an environment-only forward channel $\mathcal C=\mathrm{id}_R\otimes T$ of environment dimension at most $2dr(1+d^2)^{L-1}+1$, preserving both actual marginals, the high corner, and Theorem 496.3's one-copy bound. A common joint CPTP decoder $\mathcal D$ gives the following comparison of the experiments $\{\rho^{\otimes N},Y^{\otimes N}\}$ and $\{\rho_T^{\otimes N},Y_T^{\otimes N}\}$ for every $N\ge1$.

Proof. Choose $K_0$ from $H,F$ as before and $S=\sqrt\rho$. Enlarge $K_j$ to $K_{j+1}$ by all environmental coefficients of $S(R\otimes K_j)$, retaining $K_j$. Then $\dim K_{j+1}\le(1+d^2)\dim K_j$. Put $J_j=I_R\otimes\Pi_{K_j}$ and use shells $G_0=J_0$, $G_j=J_j-J_{j-1}$ for $1\le j<L$, $G_L=I-J_{L-1}$. Self-adjointness gives $G_iSG_j=0$ for $|i-j|>1$. Set

$$
U=\sum_{j=0}^L\cos(\pi j/(2L))G_j,\qquad
V=\sum_{j=0}^L\sin(\pi j/(2L))G_j,\qquad U^2+V^2=I.
$$

Both are environment-only; $U$ is supported on $R\otimes K_{L-1}$, equals identity on $H,F$, and $V$ vanishes there. The forward map sends $X$ to the kept block $UXU$ and the flag block $\operatorname{Tr}_E(VXV)$ on $R$. Its environmental Kraus squares sum to identity. Therefore $P_T=P$, $Q_T=Q$, $0\le\Delta_T\le\Delta$, and the output likelihood is exactly $W_T=B\otimes I_{E_T}$. Since $UH=HU=H$ and $[H,\sigma]=0$, $H$ still reduces $\sigma_T$ and $HY_TH=Y_h$. Also $\mathcal C^*(F_T)=F$, so the same direct signed-corner proof gives the one-copy bound.

The decoder first dephases kept/flag sectors, embeds the kept block, and sends a flag input $X_R$ to $\operatorname{Tr}(X_R)\omega_V$, where $\omega_V=V\rho V/\operatorname{Tr}(V\rho V)$ if the denominator is positive, and is any fixed joint density otherwise. Thus it discards the flag's retained system and prepares a joint state; it is a joint statistical decoder, with no environment-only claim. It satisfies

$$
\mathcal D\mathcal C(Y_h)=Y_h,\qquad
\rho_{\rm out}:=\mathcal D\mathcal C(\rho)=U\rho U+V\rho V.
$$

Use root fidelity $F_{\rm rt}$. The amplitudes $[SU,SV]$ and $[US,VS]$ purify $\rho,\rho_{\rm out}$ on a common auxiliary space. Their Hilbert–Schmidt overlap is

$$
\sum_{i,j}\cos(\pi(i-j)/(2L))\|G_iSG_j\|_2^2\ge\cos(\pi/(2L)),
$$

because only adjacent shells contribute and the squared norms sum to one. For $Y_*=Y_h/(1-\tau)$ use the amplitude $M=\sqrt\sigma\sqrt W$, so $MM^\dagger=Y$. Its overlap with $HM/\sqrt{1-\tau}$ is $\sqrt{1-\tau}$. The same calculation for the actual output yields

$$
F_{\rm rt}(Y,Y_*)\ge\sqrt{1-\tau},\qquad
F_{\rm rt}(Y_T,\mathcal C(Y_*))\ge\sqrt{1-\tau}.
$$

Fidelity monotonicity, multiplicativity, and the fidelity-to-trace-distance inequality now give, with $h_N(\tau)=\sqrt{1-(1-\tau)^N}$,

$$
\begin{aligned}
\mathcal C^{\otimes N}(\rho^{\otimes N})&=\rho_T^{\otimes N},\\
\tfrac12\|\mathcal C^{\otimes N}(Y^{\otimes N})-Y_T^{\otimes N}\|_1&\le2h_N(\tau),\\
\tfrac12\|\mathcal D^{\otimes N}(Y_T^{\otimes N})-Y^{\otimes N}\|_1&\le2h_N(\tau),\\
\tfrac12\|\mathcal D^{\otimes N}(\rho_T^{\otimes N})-\rho^{\otimes N}\|_1
&\le\sqrt{1-\cos^{2N}(\pi/(2L))}\le\sqrt N\sin(\pi/(2L)).
\end{aligned}
$$

For each benchmark direction, compare through the common normalized high state, transported by the corresponding channel. Pullback of effects proves the statements for arbitrary collective POVMs. For source prior $p$, the forward and reverse risk errors are bounded respectively by $2(1-p)h_N(\tau)$ and $p\sqrt N\sin(\pi/(2L))+2(1-p)h_N(\tau)$; cap each label error by one. $\square$

In a small-loss sequence, $N\Delta=O(1)$, $\tau=o(\Delta)$ and $L\sqrt\Delta\to\infty$ imply vanishing errors, since $h_N\le\sqrt{N\tau}$ and $\sqrt N/L\to0$. The dimension bound can grow exponentially in $L$; no fixed-dimension collective theorem is inferred. The hard one-copy record is $L=1$. At $\tau=0$ the benchmark comparisons are exact. At $\tau=1$, $Y_*$ is undefined and only trivial unit bounds apply; $r=0$ likewise supplies only the trivial one-copy/benchmark assertions. Singular ranks require no inverse of $\rho$ or $Y_h$.

## 500. Sources, concrete coverage and the open queue

The source packet is `petz-reference-tail-20261206` in the persistent research directory. The first proof, `codex/proof.txt`, supplies §§496–497: the direct unnormalized norm identity, strict-score budget, finite-prior transfer, rational rank-growing family and spectator limitation. `collective-transfer.txt` supplies §499's smooth shells, joint replacement decoder and collective bounds. `physical-square-root-obstruction.txt` supplies §498's analytic asymptotic proof; `replay-obstruction.py` checks exact algebraic signs. These scopes do not require copying every experiment or replay fixture into the volume.

The independent Pro audit `oracle/followup.txt` supports the corner estimate and smooth transfer, subject to its flag-domain clarification and endpoint exclusions. Its high-state amplitude is transposed in one passage: the convention used here is $M=\sqrt\sigma\sqrt W$, not $\sqrt W\sqrt\sigma$. The first proof and smooth-transfer source use the correct ordering. The direct norm proof is the established first argument, rather than a result attributed to that audit.

At the pinned Theory revision, Proposition 486.2 supplies the supported equality-at-zero-loss and ordinary-decoder identities; §§489–490 supply the source-sign resolvent alternative, with effective source-cut rank and likelihood dependence. Here the opposite cut $Y_h-\rho$ has rank bounded by the reference corner, and exact high-root agreement replaces rational approximation. Neither mechanism subsumes the other without its own hypotheses. The earlier supplier `docs/develop/petz-sharp-head-root-compression-20261204/proof.txt` pays source and weighted reference environmental tails and already warns about disposable spectators; the present argument has a different, reference-only tail premise. No blanket first-solution or literature-priority claim is made.

Concrete coverage consists of the conditional strict-score theorem, simultaneous finite-prior tests, non-spectator rank growth in a three-dimensional output, the sharp order for the specified hard map, and smooth collective simulation on the displayed $N\Delta$ window. The general strict-excess localization problem remains open: no above-six seed, automatic uniform tail bound, unconditional dimension bound for all strict sources, or conclusion $C(2)=6$ is supplied. The joint statistical decoder is not an environment-only recovery guarantee, nor a source-error assertion for the ordinary decoder of Proposition 486.2.

The formalization queue is the supported physical setup, rank/sign geometry and exact corner norm identity, purification corner estimate, shell fidelity and tensor-product transfer, and exact fixture certificates. The supplied first proof records native suppliers at pin `fe355ed3f0818167b170fc9b7c6d2343f6c1c07e`, including `PetzBenchmarkDecoder.lean`, `SignedTestRecordDimension.lean` and `SpectralTestLeakage.lean`; their existence is not a formalization of this batch. Lean verification and Blueprint coverage are outstanding.

## 追加锚（本行以下为增补区）

## 501. Conditional modular closure and the exact environmental quotient

This batch appends after §500 and its existing empty anchor at Theory pin `fe7da05315dc6f1c5f443a31a9893adc96c87573`. It gives an attained minimum for exact recovery of both full joint inputs, then a conditional stability theorem for any proposed multiplicity quotient.

**Definition 501.1 (physical data and conditional experiment).** Let $\rho,\sigma$ be densities on finite-dimensional $R\otimes E$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Restrict $R$ to $\operatorname{supp}Q$ and put

$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad B=Q^{-1/2}PQ^{-1/2},\quad W=B\otimes I_E,\quad Y=\sqrt\sigma W\sqrt\sigma,\quad e=\|\rho-Y\|_1,\quad \Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
$$

All logarithms are natural, inverse powers are support inverses, and trace norms are unhalved. Fix a positive informationally complete POVM $(M_a)$ on $R$. For $Z\in\{\rho,\sigma\}$ form $t_{Z,a}=\operatorname{Tr}_R((M_a\otimes I)Z)$ and collect their nonzero normalized versions in $\mathcal S$. Let $\omega$ be a convex average with strictly positive weights on this finite family. Restrict $E$ to its joint support $S$, where $\omega$ is faithful, and write $m=\dim S$.

**Theorem 501.2 (finite modular construction).** Define $\mathscr L(X)=\omega X\omega^{-1}$ and the unital complex star algebra

$$
\mathcal A_{\min}=\operatorname{alg}^{*}\{\mathscr L^{\ell}(s\omega^{-1}):s\in\mathcal S,\ 0\le\ell<m^2\}.
$$

There is an orthogonal decomposition $S=\bigoplus_j L_j\otimes M_j$ in which $\mathcal A_{\min}=\bigoplus_j\mathcal B(L_j)\otimes I_{M_j}$ and

$$
\omega=\bigoplus_j\omega_j^L\otimes\tau_j,\qquad s=\bigoplus_j s_j^L\otimes\tau_j\quad(s\in\mathcal S),\qquad Z=\bigoplus_j Z_j^{RL}\otimes\tau_j\quad(Z=\rho,\sigma).
$$

Here each $\tau_j$ is a fixed faithful density and the left factors are positive, possibly unnormalized.

Proof. Partial-trace cyclicity replaces $M_a$ by a sandwich with $\sqrt{M_a}$, proving $t_{Z,a}\ge0$. A dual tomography family $(G_a)$ satisfies $Z=\sum_aG_a\otimes t_{Z,a}$. Thus a linear environment map fixes both joint states exactly if and only if it fixes every member of $\mathcal S$. Also $\sum_a t_{Z,a}=Z_E$, so the indicated support is exactly the joint environmental support.

On the $m^2$-dimensional operator space, Cayley–Hamilton with nonzero constant term makes the span of the displayed generators invariant under both $\mathscr L$ and $\mathscr L^{-1}$. Multiplicativity and $\mathscr L(X^{\dagger})=(\mathscr L^{-1}X)^{\dagger}$ extend both invariances to $\mathcal A_{\min}$. In an eigenbasis of $\omega$, $\mathscr L$ is diagonal with positive eigenvalues. Interpolation on this finite spectrum expresses $\mathscr L^{it}$ as a polynomial in $\mathscr L$. Consequently $\omega^{it}\mathcal A_{\min}\omega^{-it}=\mathcal A_{\min}$ for all real $t$.

The structure theorem for finite-dimensional star algebras gives the stated $L_j,M_j$ decomposition. Modular conjugation fixes each minimal central projection: its continuous orbit lies in a finite set. Thus $H=\log\omega$ is block diagonal and $[H_j,X\otimes I]$ belongs to $\mathcal B(L_j)\otimes I$. Set $H_j^L=\operatorname{Tr}_{M_j}H_j/\dim M_j$. Taking this normalized partial trace shows $[H_j,X\otimes I]=[H_j^L,X]\otimes I$. The remainder commutes with all $X\otimes I$, hence $H_j=H_j^L\otimes I+I\otimes H_j^M$. Exponentiation and normalization give the product expression for $\omega$.

Since $s\omega^{-1}\in\mathcal A_{\min}$, multiplying by $\omega$ gives the same spectator $\tau_j$ in every $s$. Positivity of each left factor follows by testing product vectors against faithful $\tau_j$. Tomography then yields the claimed expression for each full joint input, with positive left factors obtained by partial trace. $\square$

**Proposition 501.3 (attaining channels and ordinary benchmark).** Put $K=\bigoplus_j L_j$ and define environment-only CPTP maps

$$
C(X)=\bigoplus_j\operatorname{Tr}_{M_j}(\Pi_jX\Pi_j),\qquad J(T)=\bigoplus_j(\pi_jT\pi_j)\otimes\tau_j.
$$

Extend $C$ off $S$ by preparing any density on $K$ with the discarded trace. All subsequent channel symbols include the identity on $R$ when applied to joint operators. The composition $CJ$ is sector pinching on $K$, hence the identity on its block-diagonal range. These maps preserve every retained marginal, recover both joint inputs, and satisfy

$$
J(Y_C)=Y,\quad Y_C=\sqrt{C\sigma}(B\otimes I_K)\sqrt{C\sigma},\quad e_C=e,\quad\Delta_C=\Delta.
$$

Proof. Sector pinching, partial trace and fixed-density insertion are CPTP, as is the stated support extension. Trace preservation gives $\operatorname{Tr}_K(CZ)=\operatorname{Tr}_EZ$ for every joint operator; the same statement holds for $J$. In each block $\sqrt{\sigma_j^{RL}\otimes\tau_j}=\sqrt{\sigma_j^{RL}}\otimes\sqrt{\tau_j}$ and $W$ acts trivially on $M_j$, proving the benchmark identity with the actual $P,Q$. On block-diagonal $T$, $\|JT\|_1=\sum_j\|T_j\|_1\operatorname{Tr}\tau_j=\|T\|_1$. Direct-sum logarithms cancel the spectator terms, giving $D(JX\Vert JZ)=D(X\Vert Z)$ for supported block-diagonal densities. Equivalently two-direction data processing proves entropy equality. Product channels therefore simulate both $\{\rho,\sigma\}$ and $\{\rho,Y\}$ exactly at every copy number, including arbitrary collective POVMs and all priors. $\square$

## 502. The lower bound against arbitrary encoders and algebraic decidability

**Theorem 502.1 (least exact dimension).** Among all environment-only CPTP encoders $C_0:E\to K_0$ admitting one common environment-only CPTP decoder $D_0$ that recovers both full joint inputs, the minimum is

$$
d_{\min}=\sum_j\dim L_j.
$$

Proof. Set $\Psi=D_0C_0$. Conditional tomography makes $\Psi(s)=s$ for every $s\in\mathcal S$ and $\Psi(\omega)=\omega$. Its restriction to $S$ is a channel: for $X\ge0$ on $S$, $X\le a\omega$ for some $a$, so $0\le\Psi(X)\le a\omega$ has support in $S$. Let $U=\Psi^{\dagger}$ on this restricted space and $\mathcal F=\operatorname{Fix}U$.

For $A\in\mathcal F$, Schwarz gives $U(A^{\dagger}A)-A^{\dagger}A\ge0$. Its $\omega$ expectation is zero by invariance; faithfulness makes the difference zero. The same holds for $AA^{\dagger}$. The multiplicative-domain identities follow, for example by applying Schwarz to $A+zX$ and varying complex $z$ after the constant defect vanishes. They give $U(AX)=AU(X)$ and $U(XA)=U(X)A$. Products and adjoints of fixed operators are fixed; hence $\mathcal F$ is a unital star algebra.

The Cesàro averages of $U$ converge to an $\omega$-preserving conditional expectation $\mathbb E$ onto $\mathcal F$: unital complete positivity makes all powers norm bounded, excludes nontrivial Jordan blocks on the unit circle, and averages every eigenvalue other than one to zero. Multiplicative-domain identities make this projection $\mathcal F$-bimodular. Write $\mathcal F=\bigoplus_i\mathcal B(L_i')\otimes I_{M_i'}$. Bimodularity kills off-sector blocks. In a diagonal block $\mathbb E(I\otimes T)$ commutes with all $X\otimes I$, so equals $f_i(T)I$; positivity and unitality give $f_i(T)=\operatorname{Tr}(\tau_i'T)$ for a density $\tau_i'$. Multiplying on the left by matrix units determines $\mathbb E$ on every block.

The dual projection therefore has range $\bigoplus_i z_i\otimes\tau_i'$. Every $\Psi$-fixed density is fixed by this dual projection, in particular $\omega$ and all $s$. Faithfulness of $\omega$ makes its left factors and $\tau_i'$ faithful. Their common product form implies $s\omega^{-1}\in\mathcal F$ and $\mathscr L(\mathcal F)=\mathcal F$. The finite generating formula gives $\mathcal A_{\min}\subseteq\mathcal F$.

For any $X\in\mathcal F$ and test operator $Z$, bimodularity and invariance give $\operatorname{Tr}(U(Z)X\omega)=\operatorname{Tr}(U(ZX)\omega)=\operatorname{Tr}(ZX\omega)$. Thus $X\omega$ is fixed by $\Psi$. For each canonical block choose an orthonormal basis $(a)$ of $L_j$ and take $X_{ja}=(|a\rangle\langle a|(\omega_j^L)^{-1})\otimes I$, zero elsewhere. This lies in $\mathcal A_{\min}$, so every density $z_{ja}=|a\rangle\langle a|\otimes\tau_j=X_{ja}\omega$ is fixed.

There are $\sum_j\dim L_j$ such densities with pairwise orthogonal supports. Their pairwise trace distances are two. Contractivity through $C_0$ and then $D_0$ forces $\|C_0z_{ja}-C_0z_{kb}\|_1=2$ for distinct labels. Two densities have distance two only if their supports are orthogonal: an optimal effect has expectation one on the first and zero on the second, so their supports lie in its eigenvalue-one and eigenvalue-zero spaces. Thus $K_0$ contains that many nonzero mutually orthogonal supports. This proves the lower bound; Proposition 501.3 attains it. Support restriction changes no minimum because compression onto $S$ with off-support density preparation and its inclusion are CPTP and fix the inputs. $\square$

**Corollary 502.2 (finite rational/algebraic decision).** For rational or exactly specified algebraic input matrices, $d_{\min}$ and the predicate $d_{\min}\le k$ are computable by finite exact algebraic operations.

Proof. Choose a rational Hermitian basis $(H_a)$ of norm at most one on $R$. The effects $(I\pm tH_a)/(2n)$, with rational $0<t<1$ and $n$ basis elements, form a positive rational informationally complete POVM. Exact support, normalization and a positive rational average give algebraic $s,\omega$. Compute the finitely many $\mathscr L^{\ell}(s\omega^{-1})$, their adjoints and multiplication-span closure; dimension never exceeds $m^2$. Solve linear commutation equations for the center. Algebraic spectral decomposition of finitely many commuting Hermitian central generators splits its minimal projections $p_j$. The complex dimension of $p_j\mathcal A_{\min}$ is $(\dim L_j)^2$, determining $d_{\min}$. All ranks, equality tests and spectral operations are exact in the algebraic number field or a finite algebraic extension. No comparison of logarithmic expressions is required; no complexity bound is asserted. $\square$

## 503. Modular enlargement and unbounded exact dimension at retained qubit

**Example 503.1 (replayed nontracial closure).** The finite modular step can enlarge the initial star algebra. Let

$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad H=T\otimes I_2,\quad A_0=\operatorname{diag}(1,2),\quad A_1=\begin{pmatrix}2&1\\1&2\end{pmatrix},\quad \Omega=H\operatorname{diag}(A_0,A_1)H^{\dagger},\quad \omega=\Omega/11,
$$

and $s=H\operatorname{diag}(A_0,2A_1)H^{\dagger}/19$, $s'=2\omega-s$. Both are faithful densities: $s'$ is the congruence of $\operatorname{diag}(27A_0,16A_1)/209$, and the displayed traces are one. They occur as conditional states of the faithful retained-qubit pair $\rho=(|0\rangle\langle0|\otimes s+|1\rangle\langle1|\otimes s')/2$, $\sigma=I_2\otimes\omega/2$, using the six Pauli effects $(I\pm X)/6,(I\pm Y)/6,(I\pm Z)/6$. All other conditionals equal $\omega$.

Before this draft, `exact-replay.py` passed exact symbolic multiplication-and-rank closure: $\operatorname{alg}^{*}\{s\omega^{-1},s'\omega^{-1}\}$ has complex dimension four, while adding $\mathscr L^{\ell}$ for $0\le\ell<16$ gives dimension sixteen. This is a finite algebraic fixture for the construction, not a floating-point inference or a substitute for Theorem 501.2.

**Proposition 503.2 (commuting global pair, arbitrary exact local dimension).** For every $m\ge2$ there is a faithful commuting joint pair with $\dim R=2$ and $d_{\min}=m$.

Proof. On $E=\mathbb C^m$ take $U=\operatorname{diag}((2i+1-m)/m)_{i=0}^{m-1}$ and let $V$ be half the real path adjacency matrix. Set

$$
\sigma=I_{2m}/(2m),\qquad \rho=\bigl[I+(X_R\otimes U+Z_R\otimes V)/4\bigr]/(2m).
$$

Both $U,V$ are traceless contractions, so these are normalized, faithful, commute globally, and have retained marginals $I_2/2$ and environmental marginals $I_m/m$. Indeed the perturbation norm is at most $1/2$. The six Pauli POVM conditionals from $\rho$ include $(I\pm U/4)/m$ and $(I\pm V/4)/m$; the others and all $\sigma$ conditionals equal $I/m$. Their symmetric average is $\omega=I/m$. Consequently $\mathcal A_{\min}$ contains $U,V$. Distinct eigenvalues of $U$ give every diagonal matrix unit by polynomial interpolation; sandwiching $V$ gives $E_{i,i+1}/2$ and its adjoint. Products give all matrix units, so $\mathcal A_{\min}=\mathcal B(\mathbb C^m)$ and Theorem 502.1 proves the claim. This obstructs uniform exact joint recovery dimension even at retained qubit; it does not settle strict-score localization. $\square$

## 504. Any proposed multiplicity quotient: exact Pythagoras and source stability

**Theorem 504.1 (relative-order and actual-loss hypothesis).** Fix any decomposition $E=\bigoplus_jL_j\otimes M_j$ and any spectator densities $\tau_j$, with the corresponding channels $C,J$ of Proposition 501.3; canonical minimality is not assumed. Set

$$
A=JC\sigma,\quad\rho^{\#}=JC\rho,\quad\delta=D(\rho\Vert\sigma)-D(C\rho\Vert C\sigma),\quad h=D(\rho\Vert\rho^{\#}),\quad x=\|\rho-\rho^{\#}\|_1.
$$

Suppose $(1-\epsilon)A\le\sigma\le(1+\epsilon)A$ with $0\le\epsilon<1$. Then $\delta\ge0$, and with $U=\log\sigma-\log A$ on their common support,

$$
\begin{aligned}
D(\rho\Vert A)&=D(\rho\Vert\rho^{\#})+D(C\rho\Vert C\sigma),& h&=\delta+\operatorname{Tr}\rho U,\\
c&=\tfrac12\log\frac{1+\epsilon}{1-\epsilon},& \tfrac12x^2&\le h\le\delta+cx,\\
x&\le x_*:=c+\sqrt{c^2+2\delta},& h&\le h_*:=\delta+cx_*.
\end{aligned}
$$

Proof. The order hypothesis identifies $\operatorname{supp}\sigma=\operatorname{supp}A$, containing $\operatorname{supp}\rho$. Positivity implies that each diagonal block of $\rho$ is supported on the support of its $M_j$ partial trace, tensored with $M_j$; zero quadratic forms also kill all cross terms involving the complement. The support of $A$ further restricts the spectator to $\operatorname{supp}\tau_j$. Thus $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho^{\#}$, including singular blocks.

On each support the difference $\log\rho^{\#}-\log A$ is $(\log(C\rho)_j-\log(C\sigma)_j)\otimes I$: the $\log\tau_j$ terms cancel. Its expectation against $\rho$ is therefore $D(C\rho\Vert C\sigma)$, proving the exact Pythagoras identity and the formula for $h$. Equivalently the second term is $D(\rho^{\#}\Vert A)$. These statements use supported expectations, without assigning finite logarithms on kernels.

Data processing of $\rho^{\#},\sigma$ through $C$ gives $D(\rho^{\#}\Vert\sigma)\ge D(C\rho\Vert C\sigma)=D(\rho^{\#}\Vert A)$, hence $\operatorname{Tr}\rho^{\#}U\le0$. Operator monotonicity gives $\log(1-\epsilon)I\le U\le\log(1+\epsilon)I$. Subtract the interval center $a=\tfrac12\log(1-\epsilon^2)$: $\|U-aI\|_\infty\le c$. Since $\operatorname{Tr}(\rho-\rho^{\#})=0$, $\operatorname{Tr}\rho U\le\operatorname{Tr}(\rho-\rho^{\#})(U-aI)\le cx$. Quantum Pinsker gives $x^2/2\le h$; it follows by measuring the positive part of $\rho-\rho^{\#}$, data processing and binary Pinsker in natural logarithms. Solving the resulting quadratic proves both bounds. $\square$

## 505. Weighted resolvent control of the recomputed ordinary benchmark

**Lemma 505.1 (relative square-root diagonal bound).** Under Theorem 504.1, put $D_0=\sqrt\sigma-\sqrt A$ and $S_0=A^{-1/2}(\sigma-A)A^{-1/2}$. For every unit eigenvector $u$ of $A$ with eigenvalue $a>0$,

$$
\langle u,D_0^2u\rangle\le a\kappa,\qquad\kappa=\frac{\epsilon^2}{1-\epsilon}.
$$

Proof. Work on $\operatorname{supp}A$ and write $H_0=\sigma-A$, $R_t=(A+tI)^{-1}$, $D_t=(A/(A+tI))^{1/2}$, and $K_t=R_t^{1/2}H_0R_t^{1/2}=D_tS_0D_t$. Since $\|S_0\|\le\epsilon$ and $0\le D_t\le I$, $K_t^2=D_tS_0D_t^2S_0D_t\le D_tS_0^2D_t\le\epsilon^2D_t^2$. The exact identity $(I+K)^{-1}=I-K+K^2(I+K)^{-1}$ gives

$$
(\sigma+tI)^{-1}=R_t-R_tH_0R_t+R_t^{1/2}K_t^2(I+K_t)^{-1}R_t^{1/2},\qquad
0\le R_t^{1/2}K_t^2(I+K_t)^{-1}R_t^{1/2}\le\kappa R_tAR_t.
$$

Here $I+K_t\ge(1-\epsilon)I$ and its inverse commutes with $K_t^2$, explaining the denominator. The square-root integral and scalar substitution $t=az$ give

$$
\sqrt\sigma-\sqrt A=\frac1\pi\int_0^\infty\sqrt t\,[R_t-(\sigma+tI)^{-1}]\,dt,\qquad
\frac1\pi\int_0^\infty\frac{\sqrt t}{(a+t)^2}\,dt=\frac1{2\sqrt a}.
$$

Consequently $\langle u,\sqrt\sigma u\rangle\ge\sqrt a+\langle u,H_0u\rangle/(2\sqrt a)-\kappa\sqrt a/2$. Expanding $\langle u,D_0^2u\rangle=2a+\langle u,H_0u\rangle-2\sqrt a\langle u,\sqrt\sigma u\rangle$ cancels the linear term and proves the bound. Both roots vanish on $\ker A$. $\square$

**Theorem 505.2 (likelihood-weighted amplitude bound).** Write $A=\bigoplus_j A_j\otimes\tau_j$, where $A_j$ acts on $R\otimes L_j$, and set $b=\max_j\operatorname{rank}A_j\le d\max_j\dim L_j$, $d=\dim R$. Define $Y_A=\sqrt A W\sqrt A$ and $v=b\epsilon^2/(1-\epsilon)$. Then

$$
Y_A=JY_C,\qquad \|(\sqrt\sigma-\sqrt A)\sqrt W\|_2^2\le v,\qquad \|Y-Y_A\|_1\le2\sqrt v,\qquad F_{\rm rt}(Y,Y_A)\ge(1-v/2)_+.
$$

Proof. In a product eigenbasis of $A_j,\tau_j$, Lemma 505.1 bounds every diagonal entry of the positive matrix $G=A^{-1/2}D_0^2A^{-1/2}$ by $\kappa$. A cell with fixed sector $j$ and fixed spectator eigenvector has support dimension at most $b$, so its compression of $G$ has operator norm at most its trace, at most $b\kappa$. The matrix $T=A^{1/2}WA^{1/2}$ is block diagonal in these cells; $W$ need not commute with $A_j$. Therefore

$$
\|D_0\sqrt W\|_2^2=\operatorname{Tr}(TG)\le b\kappa\operatorname{Tr}T=b\kappa,
$$

because the actual retained marginal of $A$ is $Q$, and $\operatorname{Tr}(WA)=\operatorname{Tr}(BQ)=1$. The same equality holds for $\sigma$, so $M=\sqrt\sigma\sqrt W$ and $N=\sqrt A\sqrt W$ have Hilbert–Schmidt norm one and satisfy $MM^{\dagger}=Y$, $NN^{\dagger}=Y_A$. Expanding $MM^{\dagger}-NN^{\dagger}=(M-N)M^{\dagger}+N(M-N)^{\dagger}$ and using Schatten Cauchy–Schwarz proves the trace bound. These amplitudes purify their Gram states; their real overlap is $1-\|M-N\|_2^2/2$, proving the root-fidelity bound. The block product root proves $JY_C=Y_A$ as before. No minimum eigenvalue, spectator dimension or likelihood norm enters these estimates. $\square$

## 506. Strict-score budgets and one common environment-only collective decoder

**Theorem 506.1 (actual score and collective simulation).** Under Theorem 504.1, with the quantities above,

$$
e_C=\|C\rho-Y_C\|_1\ge e-x_*-2\sqrt v,\qquad 0\le\Delta_C=\Delta-\delta\le\Delta.
$$

If $e^2>(6+\eta)\Delta$, $\Delta>0$, $\eta>0$, and $x_*+2\sqrt v\le(\sqrt{6+\eta}-\sqrt{6+\eta/2})\sqrt\Delta$, then $\Delta_C>0$ and $e_C^2/\Delta_C>6+\eta/2$. For every integer $N\ge1$, the same forward map $C^{\otimes N}$ and the same environment-only reverse map $J^{\otimes N}$ satisfy

$$
\begin{aligned}
C^{\otimes N}(\rho^{\otimes N})&=(C\rho)^{\otimes N},\\
\tfrac12\|C^{\otimes N}(Y^{\otimes N})-Y_C^{\otimes N}\|_1&\le\min\{1,\sqrt{Nv}\},\\
\tfrac12\|J^{\otimes N}(Y_C^{\otimes N})-Y^{\otimes N}\|_1&\le\min\{1,\sqrt{Nv}\},\\
\tfrac12\|J^{\otimes N}((C\rho)^{\otimes N})-\rho^{\otimes N}\|_1&\le\sqrt{1-e^{-Nh}}\le\min\{1,\sqrt{Nh_*}\}.
\end{aligned}
$$

Proof. The trace-norm isometry of $J$ on block-diagonal operators identifies $e_C=\|\rho^{\#}-Y_A\|_1$; two triangle inequalities give the first bound. Marginal preservation identifies $\Delta-\Delta_C=\delta$; data processing gives both signs. The strict budget yields $e_C>\sqrt{(6+\eta/2)\Delta}$. If $\Delta_C=0$, the supported ordinary Petz equality theorem forces $C\rho=Y_C$, a contradiction. Division by the actual positive output loss proves the score claim.

Root fidelity multiplies on products. Purification followed by trace contraction gives half trace distance at most $\sqrt{1-F_{\rm rt}^2}$, so Theorem 505.2 bounds the benchmark distance by $\sqrt{1-(1-v/2)_+^{2N}}\le\min\{1,\sqrt{Nv}\}$. Apply $C^{\otimes N}$ and use $CY_A=Y_C$ for the forward direction; use $JY_C=Y_A$ for the reverse direction.

For completeness $F_{\rm rt}(\rho,\rho^{\#})\ge e^{-h/2}$ follows by scalar Jensen in their eigenbases: with weights $r_i|\langle i|j\rangle|^2$, $h$ is the average of $\log(r_i/q_j)$ and $\operatorname{Tr}\sqrt\rho\sqrt{\rho^{\#}}$ is the average of its negative half exponential. The latter is at least $e^{-h/2}$ and no larger than root fidelity. Product fidelity gives the source bound, using $1-e^{-Nh}\le Nh\le Nh_*$. Pulling back any collective POVM by these channels gives the same label errors for its outcome distributions. For source prior $p$, the forward risk error is at most $(1-p)\min\{1,\sqrt{Nv}\}$ and the reverse error at most this quantity plus $p\min\{1,\sqrt{Nh_*}\}$. The decoder acts as identity on every retained system throughout. $\square$

**Corollary 506.2 (loss-scale regime).** Along a sequence $\Delta\downarrow0$ with fixed retained dimension and bounded maximum kept block width, $\epsilon=o(\sqrt\Delta)$ and $\delta=o(\Delta)$ imply vanishing two-direction simulation errors on every bounded $N\Delta$ window. Indeed $b=O(1)$, $c=O(\epsilon)$, $x_*=o(\sqrt\Delta)$, $v=o(\Delta)$ and $h_*=o(\Delta)$. The strict-score budget eventually holds for every fixed positive margin. The sector count, and hence $\sum_j\dim L_j$, need not be bounded by these error hypotheses.

## 507. Exact qubit scale obstruction, provenance and the remaining condition

**Proposition 507.1 (linear benchmark drift is necessary).** Take retained and environmental qubits, discard the entire environment with spectator $I_E/2$, and for $0<\epsilon<1$ put

$$
\sigma_\epsilon=(I+\epsilon X_R\otimes Z_E)/4,\qquad \rho=P\otimes I_E/2,\qquad P=\operatorname{diag}(3/4,1/4).
$$

Then $A=I/4$, $Q=I/2$, $W=2P\otimes I_E$, and the relative-order hypothesis attains both extremes. The recomputed quotient benchmark reattaches to $Y_A=\rho$, whereas

$$
Y-\rho=\frac\epsilon4X_R\otimes Z_E+\frac{\sqrt{1-\epsilon^2}-1}{8}Z_R\otimes I_E,\qquad
\|Y-\rho\|_1=\sqrt{\epsilon^2+\frac{(1-\sqrt{1-\epsilon^2})^2}{4}}\ge\epsilon.
$$

Proof. Write $T=X_R\otimes Z_E$ and $\sqrt\sigma=(aI+bT)/2$, with $a=(\sqrt{1+\epsilon}+\sqrt{1-\epsilon})/2$ and $b=(\sqrt{1+\epsilon}-\sqrt{1-\epsilon})/2$. Then $a^2+b^2=1$, $a^2-b^2=\sqrt{1-\epsilon^2}$ and $ab=\epsilon/2$. Expanding the actual $\sqrt\sigma W\sqrt\sigma$, using $W=I+Z_R\otimes I_E/2$, proves the displayed difference. Its two Pauli terms anticommute and square to identity, so its four singular values equal the Euclidean norm of their coefficients, giving the exact norm. Also $\operatorname{Tr}(T(Y-\rho))=\epsilon$ directly certifies the lower bound.

Since $\log\sigma=-\log4\,I+\tfrac12\log(1-\epsilon^2)I+\operatorname{arctanh}(\epsilon)T$ and $\operatorname{Tr}(\rho T)=0$, cancellation of $D(P\Vert I/2)$ gives $\delta=\Delta=-\tfrac12\log(1-\epsilon^2)>0$, while $\Delta_C=0$. Thus linear $O(\epsilon)$ benchmark drift cannot generally be improved to $o(\epsilon)$. This example lies at $\epsilon=\Theta(\sqrt\Delta)$ and loses all entropy excess, outside Corollary 506.2; it supplies no strict above-six seed. $\square$

The mathematical owner source is `petz-multiplicity-quotient-20261206/exact-and-stability.txt`; its finite algebraic modular construction and elementary fixed-algebra/orthogonal-encoding argument supply §§501–502. The local publication implementation expands its proof steps, collective bounds and exact qubit formula. `exact-replay.py` passed before drafting: nontracial closure dimensions four and sixteen, full conditional algebras for environmental dimensions two, three and four, and the exact qubit benchmark witness at $\epsilon=3/5$. Finite examples check algebraic fixtures, not the general theorems or asymptotic quantifiers.

Koashi and Imoto's decomposition of a sufficient quantum experiment supplies the structural precedent. The present proof computes the modular algebra of the conditional family and derives the environmental lower bound for arbitrary exact encoders. GPT Pro independently checked the bounded generator, arbitrary-decoder lower bound, singular-support entropy identity, weighted resolvent constant and collective simulation in broker task `595d4b7d-89cb-4706-a967-c3ab5bcf9743`. A separate Codex CLI derivation obtains the same amplitude bound by a Sylvester equation and eigenbasis pinching and verifies 106 checks on supported physical fixtures. [Koashi and Imoto, arXiv:quant-ph/0101144v2](https://arxiv.org/abs/quant-ph/0101144v2)

The general strict-excess problem still requires a uniform construction of suitable quotients for arbitrary sources. Theorem 506.1 gives the finite-margin conditions on the actual relative-order error and lost entropy. Corollary 506.2 gives the small-loss regime. Lean verification and Blueprint coverage are outstanding.

## 追加锚（本行以下为增补区）

## 508. Logarithmic kept-block width and a matching prescribed-quotient obstruction

This batch follows §§501–507 and uses the weighted-reference predecessor §§496–500 at Theory pin `fe7da05315`. It improves the width dependence, gives correlated disposable flags, and then applies Theorem 496.3 after the quotient.

**Convention 508.1 (supported physical quotient).** Let $\rho,\sigma$ be densities on $R\otimes E$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $P=\operatorname{Tr}_E\rho$, $Q=\operatorname{Tr}_E\sigma$, $B=Q^{-1/2}PQ^{-1/2}$, $W=B\otimes I_E$, $Y=\sqrt\sigma W\sqrt\sigma$, $e=\|\rho-Y\|_1$, and $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. Logs are natural, trace norms unhalved, and inverses and logs act on their supports; restrict $R$ to $\operatorname{supp}Q$.
Fix $E=\bigoplus_j L_j\otimes M_j$ and spectator densities $\tau_j$. The environment-only CPTP map $C$ pinches sectors and traces $M_j$; its physical decoder $J$ pinches the compressed sectors and appends $\tau_j$. Maps on joint states include $\mathrm{id}_R$.
Put $A=JC\sigma=\bigoplus_j A_j\otimes\tau_j$, $\rho^\#=JC\rho$, $b=\max_j\operatorname{rank}A_j\ge1$, and assume $0\le\epsilon<1$ and $(1-\epsilon)A\le\sigma\le(1+\epsilon)A$.
Thus $\operatorname{supp}A=\operatorname{supp}\sigma$ and $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho^\#$. With the actual removed entropy $\delta=D(\rho\Vert\sigma)-D(C\rho\Vert C\sigma)\ge0$, set $c=\tfrac12\log((1+\epsilon)/(1-\epsilon))$ and $x_*=c+\sqrt{c^2+2\delta}$.
The recomputed quotient return is $Y_C=\sqrt{C\sigma}(B\otimes I)\sqrt{C\sigma}$, with $J(Y_C)=\sqrt A W\sqrt A=:Y(A)$ and $\operatorname{Tr}(WA)=\operatorname{Tr}(W\sigma)=1$.

**Lemma 508.2 (rectangular staircase).** For an arbitrary finite row set and $q\ge1$ ordered columns, the Schur mask retaining the first $k_i\in\{0,\ldots,q\}$ columns in row $i$ has operator norm at most $\ell(q)=1+\lceil\log_2q\rceil$, independently of the number of rows.

Proof. The one-column mask is a row projection, of norm at most one. Split the columns into adjacent intervals of sizes $m=\lfloor q/2\rfloor$ and $q-m$, and split rows according to $k_i\le m$ or $k_i>m$.
The upper-right rectangle is zero and the lower-left is an unchanged compression of the input matrix. The other two rectangles form a block diagonal operator, each block a staircase with at most $\lceil q/2\rceil$ columns.
Consequently its multiplier bound satisfies $L(q)\le1+\max\{L(m),L(q-m)\}$ for $q>1$. Induction gives $L(q)\le\ell(q)$; empty row sets cause no change. $\square$

**Theorem 508.3 (logarithmic benchmark modulus).** Under Convention 508.1, put

$$
v=\min\{b,\ell(b)^2\}\frac{\epsilon^2}{1-\epsilon}.
\qquad
\|(\sqrt\sigma-\sqrt A)\sqrt W\|_2^2\le v,
\qquad \|Y-J(Y_C)\|_1\le2\sqrt v.
$$

Proof. On the common support let $D_0=\sqrt\sigma-\sqrt A$ and $T_0=\sigma^{-1/2}(\sigma-A)A^{-1/2}$. Writing $S=A^{-1/2}(\sigma-A)A^{-1/2}$ gives $\|S\|\le\epsilon$ and $\|\sigma^{-1/2}\sqrt A\|\le(1-\epsilon)^{-1/2}$, hence $\|T_0\|\le\epsilon/\sqrt{1-\epsilon}$.
In the left eigenbasis of $\sqrt\sigma$ and right eigenbasis of $\sqrt A$, with eigenvalues $x_i,y_j>0$, the Sylvester equation $\sqrt\sigma D_0+D_0\sqrt A=\sigma-A$ gives

$$
(D_0A^{-1/2})_{ij}=\frac{x_i}{x_i+y_j}(T_0)_{ij},\qquad
\frac{e^u}{1+e^u}=\int_{\mathbb R}\mathbf1_{\{u\ge t\}}\frac{e^t}{(1+e^t)^2}\,dt.
$$

For any $q$-column eigen-coordinate projection $\Pi$, sort its $y_j$ increasingly. Each threshold mask for $u=\log x_i-\log y_j$ is a rectangular staircase. The integral is against a probability measure, so Lemma 508.2 gives $\|D_0A^{-1/2}\Pi\|\le\ell(q)\epsilon/\sqrt{1-\epsilon}$.
In the product eigenbasis of $A_j$ and $\tau_j$, each supported sector/spectator cell has at most $b$ columns. The positive weight $Z_W=\sqrt A W\sqrt A$ is block diagonal in these cells and has trace one. Taking its expectation against $A^{-1/2}D_0^2A^{-1/2}$ proves the $\ell(b)^2$ bound.
The preceding eigenvector estimate $\langle u,D_0^2u\rangle\le a\epsilon^2/(1-\epsilon)$ for $Au=au$, $\|u\|=1$, bounds each cell's positive compression by $b\epsilon^2/(1-\epsilon)$, giving the minimum. Both roots vanish on $\ker A$.
Finally the amplitudes $\sqrt\sigma\sqrt W,\sqrt A\sqrt W$ have Hilbert–Schmidt norm one; expanding their Gram difference proves the trace bound. Their root fidelity is at least $(1-v/2)_+$. $\square$

In particular the earlier physical score and simulation estimates hold with this $v$: $e_C\ge e-x_*-2\sqrt v$ and $\Delta_C=\Delta-\delta\ge0$.
For $N$ copies, the same environment-only $C,J$ have benchmark errors at most $\min\{1,\sqrt{Nv}\}$ in half trace norm in both directions; $C$ is exact on the source and $J$ has source error at most $\sqrt{N(\delta+cx_*)}$, capped at one. These statements concern the actual recomputed ordinary returns and arbitrary collective tests.

**Proposition 508.4 (retained-qubit logarithmic lower example).** There are faithful references with $\dim R=2$, kept joint width $b=4n-2$ and one discarded classical bit such that, for the prescribed quotient and actual retained likelihood,

$$
\lim_{\epsilon\downarrow0}\frac{\|Y-J(Y_C)\|_1}{\epsilon}
\ge\frac{[\log(n/2)-2]_+}{4\sqrt2}\qquad(n\ge2).
$$

Proof. On a core of dimension $4n-2$, take mutually orthogonal $U,V,F$ of dimensions $n,n,2n-2$. On $U,V$ give $A_0$ eigenvalues $a_i=4^i$, $1\le i\le n$.
Let $v_0=n^{-1/2}\sum_i e_i^V$, $w=A_0^{-1/2}v_0/\|A_0^{-1/2}v_0\|$, $\alpha=\langle w,A_0w\rangle$, and give $A_0$ eigenvalue $\lambda=\alpha/(2n-2)$ on $F$. Define $A_c=A_0/\operatorname{Tr}A_0$.
Identify the retained-zero sector with $\mathbb Cw\oplus F$ and its environmental basis with $w$ and eigenvectors of $F$. In the retained-one sector pair $w$ with a unit vector in $U$, and complete arbitrarily in its orthogonal complement. Thus $L$ has dimension $2n-1$ and $Q=\operatorname{Tr}_L A_c$ is diagonal: the paired $w,U$ entry and every paired $F$ entry of $A_c$ vanish.
Use $P=|0\rangle\langle0|$ and source $\rho=P\otimes I_L/(2n-1)\otimes I_2/2$. Its actual likelihood on the core is $W_c=\Pi_{\mathbb Cw\oplus F}/Q_{00}$, with $Q_{00}=2\alpha/\operatorname{Tr}A_0$. The $w$ column has $A_c$-weighted mass $1/2$, and all $F$ columns together have mass $1/2$.
Let $H_{ij}=1/[4(i-j)]$ for $i\ne j$ and $H_{ii}=0$. Its norm is at most $\pi/4$: the bilateral convolution with coefficients $1/k$ has bounded sawtooth symbol $i(\pi-\theta)$, up to Fourier sign; integration by parts gives these coefficients and Parseval bounds its finite sections.
Let $S$ have $U,V$ block $H$, $V,U$ block $H^\dagger$, and vanish elsewhere. Set $\sigma_\pm=A_c\pm\epsilon\sqrt{A_c}S\sqrt{A_c}$ and $\sigma=(\sigma_+\oplus\sigma_-)/2$, meaning two classical environmental blocks $\sigma_+/2,\sigma_-/2$.
Each $\sigma_\pm$ is a faithful density for $0<\epsilon<1$, since $\|S\|\le\pi/4<1$ and its perturbation has trace zero. Here $C$ discards the sign, $J$ attaches its balanced law, and $A=JC\sigma=A_c\otimes I_2/2$ satisfies the relative-order hypothesis. The actual retained marginal is the displayed $Q$, since the two perturbations cancel.
Let $G=\left.\frac{d}{d\epsilon}\sqrt{\sigma_+}A_c^{-1/2}\right|_{\epsilon=0}$. The Sylvester equation gives $G_{ij}=H_{ij}/(1+2^{j-i})$ on $U,V$, and $G$ vanishes on $F$.
For $i\ge\lfloor n/2\rfloor+1$, the below-diagonal loss and the above-diagonal negative tail are each bounded by $\sum_{k\ge1}2^{-k}/k\le1$. Therefore

$$
(Gv_0)_i\ge\frac{H_{i-1}-2}{4\sqrt n},\qquad
H_{i-1}=\sum_{k=1}^{i-1}\frac1k\ge\log i,\qquad
\|Gv_0\|\ge\frac{[\log(n/2)-2]_+}{4\sqrt2}.
$$

There are at least $n/2$ such rows; when the right-hand side is positive, sum their squared bounds. The normalized $w$ amplitude is $v_0/\sqrt2$, so the derivative of $\sqrt{\sigma_+}W_c\sqrt{\sigma_+}$ is $(|Gv_0\rangle\langle v_0|+|v_0\rangle\langle Gv_0|)/2$; $F$ contributes zero.
The vector $v_0$ lies in $V$. The Sylvester derivative sends $V$ into the orthogonal sector $U$, so $Gv_0\perp v_0$ in the joint space. This gives two nonzero eigenvalues $\pm\|Gv_0\|/2$ whenever $Gv_0$ is nonzero. The unhalved trace norm is $\|Gv_0\|$. The two equally weighted signs give opposite derivatives and the same total norm. At each fixed $n$, analytic differentiability of the positive square root proves the displayed limit, in fact equal to $\|Gv_0\|$. $\square$

This lower bound is for this prescribed quotient and its actual benchmark drift; the limit is taken at fixed $n$. It gives logarithmic sharpness of the width modulus, not a lower bound over alternative quotients or a high-score source.

## 509. Correlated even flags with raw tail tending to one

**Proposition 509.1 (small actual entropy cost, large raw weighted tail).** Fix a supported physical base pair $\rho_0,\sigma_0$ on $R\otimes E_0$, and choose a nonzero traceless Hermitian $H=\sqrt{\sigma_0}U\sqrt{\sigma_0}$ with $U=U^\dagger$, $\|U\|\le1$ on $\operatorname{supp}\sigma_0$. For $0<\epsilon<1$ and even $M$, choose half the signs $s_i=+1$ and half $s_i=-1$, and set

$$
\rho=\bigoplus_{i=1}^M\rho_0/M,\qquad
\sigma=\bigoplus_{i=1}^M(\sigma_0+s_i\epsilon H)/M,\qquad
C=\operatorname{Tr}_{\mathrm{flag}},\quad J(X)=X\otimes I_M/M.
$$

These are physical supported densities with $C\rho=\rho_0$, $C\sigma=\sigma_0$, $A=JC\sigma=\sigma_0\otimes I_M/M$, and the relative-order hypothesis. Their actual retained marginals equal those of the base pair. Each flag has probability $1/M$, but the reference is correlated with the flag because $H\ne0$ is traceless and hence not proportional to $\sigma_0$.
Writing $Y$ for the actual ordinary return, every rank-$r$ reducing spectral projection $H_0$ of the raw reference, including choices across degenerate eigenspaces, obeys

$$
\operatorname{Tr}(H_0Y)\le\frac{r(1+\epsilon)}M,\qquad
\tau=1-\operatorname{Tr}(H_0Y)\ge1-\frac{r(1+\epsilon)}M,\qquad
0\le\delta\le\frac{\epsilon^2}{1-\epsilon^2}.
$$

Proof. Put $W_0=(Q_0^{-1/2}P_0Q_0^{-1/2})\otimes I_{E_0}$. The $i$th block of $Y$ has trace $M^{-1}\operatorname{Tr}[W_0(\sigma_0+s_i\epsilon H)]\le(1+\epsilon)/M$, since $\operatorname{Tr}(W_0\sigma_0)=1$.
Positivity bounds the norm of each block by its trace, hence $\|Y\|_\infty\le(1+\epsilon)/M$. This proves the projection bound even without reduction; in particular fixed raw rank forces $\tau\to1$.
On $\operatorname{supp}\sigma_0$ write $R_t=(\sigma_0+tI)^{-1}$ and $K_t=\epsilon R_t^{1/2}HR_t^{1/2}$. The centered logarithmic resolvent identity is exactly

$$
\log\sigma_0-\tfrac12\{\log(\sigma_0+\epsilon H)+\log(\sigma_0-\epsilon H)\}
=\int_0^\infty R_t^{1/2}K_t^2(I-K_t^2)^{-1}R_t^{1/2}\,dt.
$$

Indeed the average of $(I+K_t)^{-1}$ and $(I-K_t)^{-1}$ is $(I-K_t^2)^{-1}$. Writing $K_t=\epsilon D_tUD_t$, $D_t=(\sigma_0/(\sigma_0+tI))^{1/2}$, gives $K_t^2\le\epsilon^2D_t^2$ and $\|K_t\|\le\epsilon$.
Thus the integrand is positive and bounded above by $\epsilon^2R_t\sigma_0R_t/(1-\epsilon^2)$. The latter integrates to $\epsilon^2I/(1-\epsilon^2)$ on the support. Taking the $\rho_0$ expectation is exactly $\delta$, by the direct-sum logarithms and cancellation of the source and $\log M$ terms. This proves the actual entropy bound, uniformly in ranks and spectra. $\square$

Tracelessness ensures matched flag probabilities and genuine correlation; balanced signs alone already normalize the total reference and give the tail and entropy estimates. The construction presupposes the stated nonzero $H$ exists.
If $\Delta_0>0$ is the base loss, then $\Delta=\Delta_0+\delta$. Along any sequence with bounded base width $b=\operatorname{rank}\sigma_0$ and $\epsilon=o(\sqrt{\Delta_0})$, one has $\delta=o(\Delta_0)$ and vanishing quotient simulation errors on bounded $N\Delta$ windows, uniformly in $M$.
Here $JC\rho=\rho$ exactly and the reverse map is the single physical environment-only $J$ above. No raw fixed-rank tail condition or exact common reference spectator factorization is required.

## 510. Quotient first, then a weighted reference cut

**Theorem 510.1 (sequential physical compression).** Under Convention 508.1, let $H_C$ be a rank-$r$ orthogonal projection reducing $C\sigma$, $r\ge1$, and let $\tau_C=\operatorname{Tr}((I-H_C)Y_C)$. Theorem 496.3 applied to the actual compressed pair gives an environment-only CPTP map $T$ such that

$$
\begin{gathered}
\dim E_{TC}\le2(\dim R)r+1,\quad P_{TC}=P,\quad Q_{TC}=Q,\\
Y_{TC}=\sqrt{TC\sigma}(B\otimes I_{E_{TC}})\sqrt{TC\sigma},\qquad
0\le\Delta_{TC}\le\Delta-\delta,\\
e_{TC}\ge e-x_*-2\sqrt v-2\sqrt{\tau_C(4-3\tau_C)}.
\end{gathered}
$$

Proof. Explicitly let $F_C=\mathbf1_{(0,\infty)}(H_CY_CH_C-C\rho)$ and let $K$ span the environmental coefficients of $\operatorname{ran}H_C$ and $\operatorname{ran}F_C$. Since $\operatorname{rank}F_C\le r$, $\dim K\le2(\dim R)r$.
With $\Pi=\Pi_K$, the physical cut is $T(X)=\Pi X\Pi|_K\oplus\operatorname{Tr}((I-\Pi)X)|\perp\rangle\langle\perp|$, omitting the flag when unnecessary. It preserves every retained marginal. Theorem 496.3 yields $e_{TC}\ge e_C-2\sqrt{\tau_C(4-3\tau_C)}$ and $0\le\Delta_{TC}\le\Delta_C$; Theorem 508.3 and the quotient source estimate finish the proof.
In particular the last benchmark uses the square root of the actual $TC\sigma$ and the unchanged actual $P,Q$; it is not replaced by $T(Y_C)$. $\square$

**Corollary 510.2 (conditional strict-score transfer).** If $\Delta>0$, $e^2>(6+\eta)\Delta$, $\eta>0$, and

$$
x_*+2\sqrt v+2\sqrt{\tau_C(4-3\tau_C)}
\le\bigl(\sqrt{6+\eta}-\sqrt{6+\eta/2}\bigr)\sqrt\Delta,
$$

then $\Delta_{TC}>0$ and $e_{TC}^2/\Delta_{TC}>6+\eta/2$.

Proof. Theorem 510.1 gives $e_{TC}>\sqrt{(6+\eta/2)\Delta}$. Zero final loss would force $e_{TC}=0$ by supported Petz equality. Divide by $0<\Delta_{TC}\le\Delta$. $\square$

The number of quotient sectors may be unbounded: only $b=\max_j\operatorname{rank}A_j$ enters $v$, while the final dimension uses the rank chosen after quotienting. The first-stage decoder is the physical $J$ of Convention 508.1; Theorem 510.1 asserts no reverse recovery theorem for the subsequent hard cut.

The proof uses the entropy and amplitude bounds of §§504–506 and the weighted reference cut of Theorem 496.3. Pro review `83497e16-c8c2-41a2-8fe0-cf9bc7eb200b` checked the rectangular multiplier and the normalization of the physical example. Its reading of the derivative placed $v_0$ and $Gv_0$ in the same coordinate space. The actual Sylvester derivative places them in $V$ and $U$ respectively, as shown above. Exact rational replay verifies the derivative row inequalities at $n=8,32,128$ and the full joint rank-two norm calculation at $n=4$. Lean verification and Blueprint coverage are outstanding.

## 追加锚（本行以下为增补区）

## 511. Appendix: actual entropy retention for the inherited expander

This appendix follows §510 at Theory pin `a5d74bef9371619534da527e626766cb39bde725`. Continuation IV §§367–369 already supply the environmental expander and the unconditional and conditional exact-score twins. The entropy loss gives a matching quantum-width threshold for fresh-copy acquisition followed by collective reverse decoding.

**Convention 511.1 (physical family, width and benchmark).** Let $R=\mathbb C^2$, $E_n=\mathbb C^n$, and let $n\to\infty$ through the inherited available dimensions $n=4d$. Use the self-adjoint involutions $S_n$ of IV §367, whose retained blocks satisfy

$$
\operatorname{Tr}_{E_n}S_n=0,\qquad
\sum_{p,q=0}^1\|[X,(S_n)_{pq}]\|_2^2
\ge\gamma\left(\|X\|_2^2-\frac{|\operatorname{Tr}X|^2}{n}\right),
\qquad \gamma=\frac1{80000},
\tag{511.1}
$$

for every complex $n\times n$ matrix $X$. For $0<\epsilon<1$ put

$$
\sigma_n=\frac{I_{2n}}{2n},\qquad
\rho_{n,\epsilon}=\frac{I_{2n}+\epsilon S_n}{2n},\qquad
d(\epsilon)=\frac{(1+\epsilon)\log(1+\epsilon)+(1-\epsilon)\log(1-\epsilon)}2.
\tag{511.2}
$$

An environmental encoder $C$ is CPTP into $\bigoplus_a\mathcal B(\mathbb C^{k_a})$, with quantum width $\max_a k_a\le k$. The number of classical sectors is arbitrary and finite, with no probability lower bound. Maps on joint states include $\mathrm{id}_R$. All logarithms are natural; $d_{\rm tr}(X,Y)=\|X-Y\|_1/2$, while ordinary scores use the unhalved norm. We use $D(X\Vert Z)=\operatorname{Tr}X(\log X-\log Z)$ on the reference support, with $\operatorname{supp}X\subseteq\operatorname{supp}Z$.

For any joint pair write $P=\operatorname{Tr}_E\rho$, $Q=\operatorname{Tr}_E\sigma$, $Y=\sqrt\sigma((Q^{-1/2}PQ^{-1/2})\otimes I_E)\sqrt\sigma$ and $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. In (511.2) the actual retained matrices are $P=Q=I_R/2$, so the actual ordinary return is $Y=\sigma_n$. Every encoder preserves these actual marginals; consequently its recomputed ordinary return is exactly $Y_C=C\sigma_n$, including on singular output supports. Thus

$$
\Delta=d(\epsilon),\qquad \|\rho_{n,\epsilon}-Y\|_1=\epsilon,
\qquad \frac{\epsilon^2}{d(\epsilon)}\le2,\qquad
\frac{\epsilon^2}{d(\epsilon)}\longrightarrow2.
\tag{511.3}
$$

Indeed $S_n$ has eigenvalues $\pm1$ with equal multiplicities, and $d''(\epsilon)=1/(1-\epsilon^2)\ge1$. This is an unconditional low-score family. For one encoder abbreviate

$$
G=C(I_n),\quad G_0=I_R\otimes G,\quad F=C(S_n),\quad
R_0=\frac{G_0}{2n},\quad H=\frac F{2n},\quad
w=1-\frac{\min(k,n)}n.
\tag{511.4}
$$

Here $C\rho_{n,\epsilon}=R_0+\epsilon H$, $-R_0\le H\le R_0$, $\operatorname{Tr}H=0$, and $\operatorname{Tr}R_0=1$. All inverse powers below act on $\operatorname{supp}R_0$; both output densities are faithful there.

**Lemma 511.2 (inherited energy estimate with free classical flags).** For every such encoder,

$$
\begin{aligned}
E_C&=\operatorname{Tr}(F G_0^{-1/2}F G_0^{-1/2})
\le2n-\frac\gamma2\bigl(n-\min(k,n)\bigr),\\
J_C&=\operatorname{Tr}(H R_0^{-1/2}H R_0^{-1/2})
=\frac{E_C}{2n}\le1-\frac\gamma4w.
\end{aligned}
\tag{511.5}
$$

Proof. On each supported output sector compose the encoder with its reference reverse $X\mapsto C_a^*(G_a^{-1/2}XG_a^{-1/2})$ and sum over sectors. The composite Kraus matrices $K_\ell$ have rank at most $\min(k,n)$ and $\sum_\ell\|K_\ell\|_2^2=n$. The precise calculation in IV §367, before trace-norm Hölder, gives

$$
4n-2E_C=\sum_{\ell,p,q}\|[K_\ell,(S_n)_{pq}]\|_2^2
\ge\gamma\bigl(n-\min(k,n)\bigr),
$$

using (511.1) and $|\operatorname{Tr}K_\ell|^2\le\min(k,n)\|K_\ell\|_2^2$. The normalization in (511.4) gives $J_C=E_C/(2n)$. No bound on the number or masses of sectors enters. $\square$

## 512. A positive-part integral for the actual lost entropy

**Theorem 512.1 (uniform finite-amplitude entropy floor).** For the physical pair and encoder of Convention 511.1, let

$$
\begin{aligned}
\Delta_C&=D(R_0+\epsilon H\Vert R_0),&
L_C(\epsilon)&=\Delta-\Delta_C,\\
h_C(t)&=\frac{1-t}{2}-\operatorname{Tr}(H-tR_0)_+\quad(-1\le t\le1),&
J_{\rm BKM}&=\operatorname{Tr}\bigl(H\,\mathrm D\log_{R_0}[H]\bigr).
\end{aligned}
$$

Then $h_C\ge0$ and

$$
\begin{gathered}
L_C(\epsilon)=\epsilon^2\int_{-1}^1\frac{h_C(t)}{1+\epsilon t}\,dt,
\qquad \int_{-1}^1h_C(t)\,dt=\frac{1-J_{\rm BKM}}2,\\
\frac{\epsilon^2(1-J_{\rm BKM})}{2(1+\epsilon)}
\le L_C(\epsilon)\le
\frac{\epsilon^2(1-J_{\rm BKM})}{2(1-\epsilon)},\qquad
L_C(\epsilon)\ge\frac{\epsilon^2\gamma w}{8(1+\epsilon)}.
\end{gathered}
\tag{512.1}
$$

These bounds are uniform over pair-dependent encoders, output spectra and supports.

Proof. The input positive-part trace of $S_n/(2n)-t\sigma_n$ is $(1-t)/2$ on $[-1,1]$. Its contraction under $C$ proves $h_C\ge0$ by the effect variational formula. Outside this interval the input and output positive-part traces agree, by $-R_0\le H\le R_0$ and their traces. Subtract Frenkel's finite-dimensional relative-entropy formulas, in the forward-profile form of base-volume (24.2). The affine trace terms cancel. The substitution $u=1+\epsilon t$ gives the first identity in (512.1), with one factor $\epsilon$ from homogeneity and one from $du$.

Fix the channel and its support temporarily. Differentiating $\operatorname{Tr}X\log X$ gives

$$
D(R_0+\epsilon H\Vert R_0)=\tfrac12\epsilon^2J_{\rm BKM}+o(\epsilon^2),
\qquad d(\epsilon)=\tfrac12\epsilon^2+o(\epsilon^2).
$$

Dominated convergence in the exact integral proves the area identity. In an eigenbasis $R_0=\operatorname{diag}(r_i)$ on its support,

$$
J_{\rm BKM}=\sum_{i,j}|H_{ij}|^2\frac{\log r_i-\log r_j}{r_i-r_j}
\le\sum_{i,j}\frac{|H_{ij}|^2}{\sqrt{r_ir_j}}=J_C,
\tag{512.2}
$$

with the diagonal coefficient $1/r_i$. The inequality follows because the logarithmic mean dominates the geometric mean, equivalently $\sinh x/x\ge1$. Bounding $1+\epsilon t$ between $1-\epsilon$ and $1+\epsilon$ and then applying (511.5) proves the claim. The expansion was used only at each fixed channel to identify an exact area; no uniform Taylor expansion in the output spectrum is assumed. $\square$

## 513. Measured Fisher information and collective reverse deficiency

**Lemma 513.1 (uniform root-fidelity estimate).** Let $R_0,H$ be as in Convention 511.1. For a POVM $(M_j)$ set $p_j=\operatorname{Tr}(M_jR_0)$ and $x_j=\operatorname{Tr}(M_jH)$, omitting zero-$p_j$ terms. If $L$ solves $H=(R_0L+LR_0)/2$, then

$$
\sum_j\frac{x_j^2}{p_j}\le J_{\rm SLD}:=\operatorname{Tr}(R_0L^2)
=\sum_{i,j}\frac{2|H_{ij}|^2}{r_i+r_j}\le J_C,
\qquad
f(R_0+\epsilon H,R_0)\ge1-\frac{\epsilon^2J_C}{8(1-\epsilon)^{3/2}},
\tag{513.1}
$$

where $f(X,Y)=\|\sqrt X\sqrt Y\|_1$ is root fidelity. The supremum of the measured quadratic form is $J_{\rm SLD}$; it is not being identified with $J_{\rm BKM}$.

Proof. Since $x_j=\operatorname{Re}\operatorname{Tr}(M_jLR_0)$, Hilbert–Schmidt Cauchy–Schwarz gives $x_j^2\le p_j\operatorname{Tr}(M_jLR_0L)$. Sum over $j$; the spectral measurement of $L$ attains equality. The arithmetic/geometric mean inequality proves $J_{\rm SLD}\le J_C$. Also $|x_j|\le p_j$. Taylor's inequality for $\sqrt{1+z}$ on $[-\epsilon,\epsilon]$ and $\sum_jx_j=0$ therefore give

$$
\sum_j\sqrt{p_j(p_j+\epsilon x_j)}
\ge1-\frac{\epsilon^2J_C}{8(1-\epsilon)^{3/2}}.
$$

Root fidelity is the minimum of these classical affinities over POVMs. On the common support a minimizing measurement consists of the eigenprojections of $R_0^{-1/2}\sqrt{R_0^{1/2}(R_0+\epsilon H)R_0^{1/2}}R_0^{-1/2}$: its scalar likelihood ratios are the squares of those eigenvalues. Cauchy–Schwarz gives the opposite inequality for every POVM, proving this characterization and the stated bound. $\square$

**Theorem 513.2 (positive reverse error at positive average width deficit).** Take $n\to\infty$, $\epsilon\to0$ and $N\epsilon^2\to\lambda\in(0,\infty)$. Apply independently chosen, label-independent encoders $C_1,\ldots,C_N$ of widths at most $k_i$, and put

$$
\bar w_N=\frac1N\sum_{i=1}^N\left(1-\frac{\min(k_i,n)}n\right),\qquad
\delta_N=\inf_{\mathcal D_N}\max_{X\in\{\rho_{n,\epsilon},\sigma_n\}}
d_{\rm tr}\left(\mathcal D_N\left(\bigotimes_{i=1}^NC_iX\right),X^{\otimes N}\right).
$$

The infimum allows one arbitrary collective CPTP decoder on all retained and encoded registers. If $\liminf\bar w_N\ge a>0$, then

$$
\liminf\delta_N\ge
\frac18\left(
\sqrt{2-2e^{-\lambda/8}}-
\sqrt{2-2e^{-(1-\gamma a/4)\lambda/8}}
\right)^2>0.
\tag{513.2}
$$

There is no restriction on the finite classical output counts. The two hypotheses are the actual source and its actual ordinary benchmark, because $Y=\sigma_n$ and $Y_{C_i}=C_i\sigma_n$.

Proof. The input one-copy fidelity is exactly

$$
f(\rho_{n,\epsilon},\sigma_n)=\frac{\sqrt{1+\epsilon}+\sqrt{1-\epsilon}}2,
\qquad f(\rho_{n,\epsilon},\sigma_n)^N\longrightarrow e^{-\lambda/8},
\qquad N\Delta\longrightarrow\lambda/2.
$$

By (511.5), (513.1), multiplicativity and $N\epsilon^3\to0$, uniformly over the encoders,

$$
\log f\left(\bigotimes_iC_i\rho_{n,\epsilon},\bigotimes_iC_i\sigma_n\right)
\ge-\frac{N\epsilon^2}{8}\left(1-\frac\gamma4\bar w_N\right)+o(1).
\tag{513.3}
$$

Use the Bures metric $b(X,Y)=\sqrt{2-2f(X,Y)}$, its CPTP contraction, and $b(X,Y)\le\sqrt{2d_{\rm tr}(X,Y)}$. If both reconstruction errors are at most $d$, the triangle inequality bounds the input Bures separation by the encoded separation plus $2\sqrt{2d}$. Taking limits gives (513.2), including its factor $1/8$. The acquisition in this theorem is a product of per-copy encoders. $\square$

## 514. A physical keep-plus-flag construction and the width criterion

**Proposition 514.1 (entropy attainment by an environmental projection).** For $1\le k<n$, choose an environmental projection $\Pi$ of rank $r=k$ when the flag occupies its own classical sector, or rank $r=k-1$ when the total output dimension is limited to $k$. Put $m=n-r$. The environmental encoder

$$
C(X)=\Pi X\Pi|_{\operatorname{ran}\Pi}\ \oplus\ \operatorname{Tr}((I-\Pi)X)|\perp\rangle\langle\perp|
\tag{514.1}
$$

has quantum width at most $k$ in either case. Its environmental decoder includes the kept block and sends the flag to $(I-\Pi)/m$. Their composite $\mathcal E$ fixes $\sigma_n$, preserves every retained marginal, and, with $J=I_R\otimes\Pi$, acts on joint matrices as

$$
\mathcal E(X)=JXJ+
\operatorname{Tr}_{E_n}((I-J)X(I-J))\otimes\frac{I-\Pi}{m}.
$$

For $\rho^\#=\mathcal E(\rho_{n,\epsilon})$,

$$
L_C(\epsilon)=D(\rho_{n,\epsilon}\Vert\rho^\#)
\le\frac{\epsilon^2}{1-\epsilon}\left(1-\frac{r}{n}\right).
\tag{514.2}
$$

For $k\ge n$ use the identity, with zero loss and error. Theorem 512.1 and (514.2) place the infimal lost entropy with free classical flags between
$$
\frac{\epsilon^2\gamma}{8(1+\epsilon)}(1-k/n)
\quad\text{and}\quad \frac{\epsilon^2}{1-\epsilon}(1-k/n)
\qquad(1\le k<n).
$$
For total output dimension $k<n$, the upper bound increases by at most a factor of two because $n-k\ge1$.

Proof. The composite is the tracial conditional expectation onto
$(\mathcal B(R)\otimes\mathcal B(\operatorname{ran}\Pi))\oplus(\mathcal B(R)\otimes\mathbb C I_{\operatorname{ran}(I-\Pi)})$, hence a unital Hilbert–Schmidt orthogonal projection. Since $S_n^2=I$, the row and column masses meeting the tail each equal $\operatorname{Tr}(I-J)=2m$. Thus

$$
\|S_n-\mathcal E(S_n)\|_2^2
\le\|S_n-JS_nJ\|_2^2\le2\operatorname{Tr}(I-J)=4m.
\tag{514.3}
$$

Both $\rho_{n,\epsilon}$ and $\rho^\#$ are at least $(1-\epsilon)I_{2n}/(2n)$. The resolvent formula for $\mathrm D\log$ bounds the entropy Hessian along their line by $2n/(1-\epsilon)$ times the squared Hilbert–Schmidt norm. Taylor integration, with kernel integral $1/2$, gives

$$
D(\rho_{n,\epsilon}\Vert\rho^\#)
\le\frac{\epsilon^2\|S_n-\mathcal E(S_n)\|_2^2}{4n(1-\epsilon)}.
$$

Finally $\log\rho^\#$ belongs to the expectation algebra and $\sigma_n$ is fixed. Trace orthogonality gives
$D(\rho_{n,\epsilon}\Vert\sigma_n)-D(\rho^\#\Vert\sigma_n)=D(\rho_{n,\epsilon}\Vert\rho^\#)$.
The compressed pair and its decoded pair have equal relative entropy, by the explicit normalized-tail blocks. This proves (514.2). $\square$

**Corollary 514.2 (necessary and sufficient average width).** Suppose $n\to\infty$, $\epsilon\to0$ and
$0<\liminf N\epsilon^2\le\limsup N\epsilon^2<\infty$.
For per-copy caps $k_i\ge1$, the following are equivalent: $\bar w_N\to0$; there exist admissible independent encoders and common collective decoders with maximum half-trace reconstruction error tending to zero; there exist admissible independent encoders with relative removed entropy $\sum_i L_{C_i}(\epsilon)/(Nd(\epsilon))\to0$.
The same explicit encoders attain both vanishing requirements. For a common cap the criterion is exactly $\min(k,n)/n\to1$.

Proof. Choose (514.1) separately on each copy, using the identity when $k_i\ge n$. Its summed decoded relative entropy and summed removed entropy coincide and are at most

$$
\frac{N\epsilon^2}{1-\epsilon}\left(\bar w_N+\frac1n\right).
\tag{514.4}
$$

The product decoder has benchmark error zero. Additivity and Pinsker bound its source half-trace error by the square root of half of (514.4), which vanishes if $\bar w_N\to0$. Since $d(\epsilon)\sim\epsilon^2/2$, its relative removed entropy also vanishes. Conversely (512.1) gives

$$
\frac{\sum_iL_{C_i}(\epsilon)}{Nd(\epsilon)}
\ge\frac{\gamma\epsilon^2\bar w_N}{8(1+\epsilon)d(\epsilon)}.
$$

If $\bar w_N$ fails to tend to zero, choose a subsequence with a fixed positive deficit, then a further subsequence with $N\epsilon^2\to\lambda\in(0,\infty)$. Theorem 513.2 prevents vanishing reverse error there. This proves both converses. The existence assertion does not say that every encoder of sufficient width is reversible, and makes no assertion about a correlated acquisition channel across copies. $\square$

**Corollary 514.3 (feedback from classical acquisition outcomes).** Both converses in Corollary 514.2 hold if the encoder at stage $i$ can depend on the full transcript of earlier classical outcomes. Each instrument acts on the fresh environment only, has width cap $k_i$, and leaves previously retained quantum outputs available for collective decoding. Independent channels from Proposition 514.1 attain the same criterion.

Proof. For a fixed transcript prefix $h$, write $p_{s,i,h}(b)$ and $Z_{s,i,h,b}$ for the next classical outcome probability and the normalized conditional quantum output under hypothesis $s\in\{0,1\}$. The single-stage root fidelity is the sum over $b$ of $\sqrt{p_{0,i,h}(b)p_{1,i,h}(b)}f(Z_{0,i,h,b},Z_{1,i,h,b})$. A zero probability contributes zero. Lemma 513.1 gives the same lower bound for this sum at every prefix, using the fixed cap $k_i$.

The final quantum state conditional on a transcript is a tensor product of the one-stage conditional states. Root fidelity of the transcript direct sum therefore sums products of the same one-stage factors along paths. Summing backward from the final stage lower bounds it by the product of the uniform stage bounds. This gives (513.3) and the Bures converse. The actual retained marginals of the global channel both equal $I_R^{\otimes N}/2^N$, so the recomputed benchmark is its reference output.

Relative entropy of the transcript direct sum separates into the classical transcript relative entropy and the source average of the conditional quantum relative entropies. The classical chain rule and product additivity combine them into the sum of the expected one-stage output relative entropies, where each expectation uses the source prefix law. Subtracting from $Nd(\epsilon)$ gives the sum of the expected one-stage entropy losses. Theorem 512.1 bounds every stage loss uniformly in its prefix, which gives the entropy converse. $\square$

## 515. Conditional strict twins, provenance and remaining questions

**Theorem 515.1 (actual lost-entropy floor for the existing strict twins).** Let a supported joint density pair have environmental direct-sum form

$$
\begin{gathered}
\rho=(1-\theta)\widehat\rho_s\oplus\theta\rho_h,\qquad
\sigma=(1-\theta)\widehat\sigma_s\oplus\theta\sigma_h,\qquad 0<\theta<1,\\
\rho_h=\frac{I+S_n/2}{2n},\qquad \sigma_h=\frac{I}{2n},\qquad n=4d,
\end{gathered}
$$

where $\widehat\rho_s,\widehat\sigma_s$ are normalized and $S_n$ satisfies (511.1). Define $P,Q,\Delta$ as in Convention 511.1, and $\Delta_C=D(C\rho\Vert C\sigma)-D(P\Vert Q)$. Every environmental CPTP encoder of quantum width at most $k\le n$, allowing arbitrary mixing of input summands and arbitrary finite classical outputs, satisfies

$$
\Delta-\Delta_C\ge\frac{\theta\gamma}{48}\left(1-\frac kn\right),
\qquad n\ge2k\ \Longrightarrow\ \Delta-\Delta_C\ge\frac{\theta\gamma}{96}.
\tag{515.1}
$$

In particular this bound persists under any further restriction of the encoder class and after forgetting the input labels. Conditionally on a faithful finite above-six seed, the compensated hard twins of IV Theorem 368.1 have exactly this form with fixed $\theta>0$. Those twins retain the seed's exact original $P,Q$, one fixed positive true loss, one common exact score greater than $6+\eta$, and the inherited joint statistical equivalence of the source/reference/return triples. The whole strict twin need not have $P=Q$: its ordinary return must still be recomputed from its actual reference and $Q^{-1/2}PQ^{-1/2}$.

Proof. Restrict the encoder to each input environmental summand; each restriction is CPTP of the same output width. First keep the input summand label as an additional classical output. Its probabilities are the same under both hypotheses, namely $1-\theta$ and $\theta$. Direct-sum entropy additivity makes the removed entropy the corresponding weighted sum of the two nonnegative restricted-channel losses. The hard restriction contributes at least $\theta$ times (512.1) at $\epsilon=1/2$, namely $\theta\gamma(1-k/n)/48$. Forgetting the additional label is a channel and can only increase removed entropy. The unchanged retained entropy cancels in $\Delta-\Delta_C$. This proof uses the hard summand's physical entropy pair, and assumes no equality between its own likelihood and the global twin's likelihood. $\square$

The inherited easy twin still has exact environmental reconstruction at cap $r+4$, and the specified hard-twin encoder of IV (368.6) still preserves strict score at cap $r+1$, where $r$ is the seed's environmental dimension. Its actual lost entropy is $\theta d(1/2)>0$. Thus (515.1) obstructs uniformly small lost-entropy budgets at bounded width on these conditional hard twins; it does not settle general strict score-only localization. The unrestricted coefficient-six problem and existence or exclusion of a genuine above-six seed remain open.

The expander existence, its complex block gap and the exact-score twins are inherited from IV §§367–370 and their cited authors and audits. In particular the passage from Hastings's expander input to (511.1) belongs to that inherited proof. The present independent finite-matrix deductions are recorded in `petz-expander-entropy-threshold-20261206/expander-entropy-and-width.txt`: the new content is (512.1), the uniform measured/SLD/geometric-Fisher route to collective deficiency, the matching average-width criterion, and the conditional physical entropy floor. Frenkel's literature input is Theorem 6 of *Integral formula for quantum relative entropy implies data processing inequality*, arXiv:2208.12194v4, in the supported forward form already given by base-volume (24.2). No new literature-priority claim is made.

The exact replays in that directory's `exact-replay.py` passed and reproduce `replay.txt`. The noncommuting two-qubit fixture uses $S=Z\otimes Z$, $Z=\operatorname{diag}(1,-1)$, and an environmental measurement followed by preparation of $|0\rangle$ or $(3|0\rangle+4|1\rangle)/5$. It gives $J_{\rm SLD}=16/25$, $J_{\rm BKM}=(8/15)\log4$, $J_C=4/5$, and profile area $(1-(8/15)\log4)/2$. The physical flag replay checks the retained marginal, the Hilbert–Schmidt projection identity and equality in the row–column bound (514.3). These fixtures check the finite identities, not expander existence or a strict seed. GPT Pro checked the normalized energy estimate, the noncommuting area identity under the stated trace-zero hypothesis, the entropy floor and both directions of the width threshold in task `01bdaef4-5bdb-4dc8-888d-203c6b7975be`. Corollary 514.3 gives the separate classical feedback argument. Lean verification and Blueprint coverage are outstanding.

## 追加锚（本行以下为增补区）

## 516. A commutator gap on the retained-traceless blocks

Use the same two retained levels and the same $S_n$ from IV (367.1), along the available $n=4d$. Write $D=D_n$, $U=U_d$, $R_0=R_n$, $C_0=R_0U$, $A=(D+U^*DU)/2$ and $B=(D-U^*DU)/2$. Decompose $S_n=I_2\otimes B+S_n^\circ$, where

$$
 S_n^\circ=\begin{pmatrix}A&C_0\\ C_0^*&-A\end{pmatrix}.
$$

**lemma 516.1 (gap after taking the retained-traceless part).** With the inherited $\gamma$ of IV (367.2), every complex environment matrix $X$ satisfies

$$
 \sum_{a,b=1}^2\|[X,(S_n^\circ)_{ab}]\|_2^2
 \ \ge\ g_0\left(\|X\|_2^2-\frac{|\operatorname{Tr}X|^2}{n}\right),
 \qquad g_0=\frac{\gamma}{40000}.
 \tag{516.1}
$$

Proof. Put $e^2=\|[X,A]\|_2^2+\|[X,C_0]\|_2^2+\|[X,C_0^*]\|_2^2$. Let $P_o$ select the outer indices $(1,4)$ and $P_i=I-P_o$ select $(2,3)$. The two values of $R_0^2=C_0C_0^*$ differ by $1/2$. Thus $\|[X,P_o]\|_2\le 2\sqrt2\, e\le3e$. The pinching $X^{\rm b}=P_oXP_o+P_iXP_i$ has $\|X-X^{\rm b}\|_2\le3e$. The two values of $R_0^{-1}$ differ by less than one and $\|R_0^{-1}\|<2$. Therefore $U=R_0^{-1}C_0$ satisfies $\|[X,U]\|_2\le5e$, and

$$
 \|[X^{\rm b},U]\|_2\le11e,\qquad
 \|[X^{\rm b},A]\|_2\le6e
 \tag{516.2}
$$

by $\|A\|\le3/4$. With block identities on $\mathbb C^d$ implicit, the outer-to-outer and outer-to-inner blocks of $U$ and the outer block of $A$ are

$$
 U_{oo}=J/\sqrt3,\quad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \qquad
 U_{io}=-\sqrt{2/3}\,H,\quad H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
 \qquad
 A_{oo}=\begin{pmatrix}-1/4&-1/12\\-1/12&1/4\end{pmatrix}.
$$

These are obtained by matrix multiplication in IV (367.1), using the identity column multipliers on indices $1,4$. Write $X_o,X_i$ for the diagonal blocks of $X^{\rm b}$. By (516.2), $\|[X_o,J]\|_2\le20e$ and $\|X_i-HX_oH^*\|_2\le14e$. Averaging $X_o$ with $JX_oJ^*$ moves it at most $10e$ to $X_o^{\rm c}=I_2\otimes Y+J\otimes Z$ for matrices $Y,Z$. The matrix $A_{oo}$ anticommutes with $J$ and has both singular values $\sqrt{10}/12>1/4$. Consequently

$$
 2(\sqrt{10}/12)\|J\otimes Z\|_2
 =\|[X_o^{\rm c},A_{oo}]\|_2
 \le 6e+20e\|A_{oo}\|\le12e.
$$

It follows that $\|X_o-I_2\otimes Y\|_2\le34e$, $\|X_i-I_2\otimes Y\|_2\le48e$ and $\|X-I_4\otimes Y\|_2\le85e$. Since $I_4\otimes Y$ commutes with $D$, we obtain $\|[X,D]\|_2\le128e$. The product rule with (516.2)'s pre-pinching bound gives $\|[X,U^*DU]\|_2\le136e$. The squared sum of the four original block commutators is therefore at most $(128^2+136^2+1)e^2<40000e^2$. Apply IV (367.2) and use that the sum on the left of (516.1) is at least $e^2$. This also proves the estimate with an arbitrary matrix spectator by expansion in a Hilbert–Schmidt orthonormal basis of the spectator matrices. $\square$

## 517. Bell projections bound the logarithmic width rate

For $\mathcal H=(\mathbb C^n)^{\otimes N}$ use the isometric vectorization of the Hilbert–Schmidt space into $\mathcal H\otimes\overline{\mathcal H}$. Let $P_j$ denote the projection onto the normalized maximally entangled vector on the two local factors at site $j$, with identity on the others. As an operator on matrices it sends $M$ to $I_j/n\otimes\operatorname{Tr}_j M$. Write $P_J=\prod_{j\in J}P_j$.

**lemma 517.1 (Bell overlaps of a bounded-rank matrix).** Let a probability mixture of normalized matrix vectors have each matrix of rank at most $K$. If $\bar p$ is its mean single-site expectation of $P_j$, then for every $t\ge0$,

$$
 t\bar p\le\frac{\log K}{N}+\log\!\left(1+\frac{e^t-1}{n}\right).
 \tag{517.1}
$$

In particular, with $h(p)=-p\log p-(1-p)\log(1-p)$, it satisfies

$$
 \frac{\log K}{N\log n}\ \ge\ \bar p-\frac{h(\bar p)}{\log n}.
 \tag{517.2}
$$

Proof. For normalized $M$, projection duality and the trace-norm bound on a rank-$K$ matrix give

$$
 \|P_J M\|_2
  =\sup_{\|Y\|_2=1}\big|\operatorname{Tr}((I_J/\sqrt{n^{|J|}}\otimes Y)^*M)\big|
  \le \sqrt{K/n^{|J|}}.
$$

Thus the joint distribution of the commuting binary projections has probability of all successes in any fixed $J$ at most $K/n^{|J|}$. The bound survives the mixture. For the count $L$ of successes, expand the product for $\mathbb E e^{tL}$ with nonnegative coefficients and apply Jensen:

$$
 e^{tN\bar p}\le \mathbb E e^{tL}
   =\sum_J(e^t-1)^{|J|}\mathbb E P_J
   \le K(1+(e^t-1)/n)^N.
$$

When $\bar p\ge1/n$, optimizing over $t\ge0$ in (517.1) gives $\log K/N\ge D_{\rm Ber}(\bar p\Vert1/n)\ge\bar p\log n-h(\bar p)$. For $\bar p\le1/n$, the right side of (517.2) is nonpositive since $h(p)\ge-p\log p$. This also covers both endpoints. $\square$

## 518. A variance deficit for arbitrary joint environmental acquisition

Let $\tau$ be the normalized trace on $(\mathbb C^2\otimes\mathbb C^n)^{\otimes N}$. For $0<\epsilon<1$, put

$$
 X_N=\prod_{j=1}^N(I+\epsilon S_{n,j}),\quad Z_N=\epsilon\sum_{j=1}^N S_{n,j},
 \qquad
 \sigma_N=\frac{I}{(2n)^N},\quad \rho_N=\frac{X_N}{(2n)^N}.
 \tag{518.1}
$$

The two actual retained marginals both equal $I/2^N$, since $\operatorname{Tr}_E S_n=0$. Their ordinary Petz benchmark is $\sigma_N$. Let $T$ be any joint CPTP environmental encoder on $(\mathbb C^n)^{\otimes N}$ with finitely many output sectors, each of dimension at most $K$. The retained system is carried through intact. Set $\Phi={\rm id}\otimes T$, so the new benchmark is exactly $\Phi(\sigma_N)$. The width bound concerns the maximum sector dimension and permits any finite number of classical outcomes.

**proposition 518.1 (uniform measured loss of variance).** There is a $\bar p\in[0,1]$ obeying (517.2) for which every output POVM satisfies

$$
 \mathbb E\operatorname{Var}(Z_N\mid j)\ \ge\ \frac{g_0}{4}\,N\epsilon^2(1-\bar p).
 \tag{518.2}
$$

The law here is obtained by taking the joint spectral outcomes of the commuting signs in (518.1) under $\tau$, then the classical outcome $j$ given those signs through the lifted POVM.

Proof. Put $G=T(I)$ and $G_{\mathrm{all}}=I_{2^N}\otimes G$. All inverses below act on the supports, including each sector. For the output POVM effects $F_j$ put $r_j=\operatorname{Tr}(F_j G_{\mathrm{all}})/(2n)^N$ and $a_j=\operatorname{Tr}(F_j\Phi(Z_N))/(2n)^N$. These give the outcome probability and the unnormalized conditional mean. The distribution has joint weights $\tau(\Pi_\omega\Phi^*(F_j))$, with $\Pi_\omega$ the input sign projections. They are nonnegative and sum to one. The estimate for measured Fisher in §513 applies to any Hermitian tangent and gives

$$
 \sum_{r_j>0}\frac{a_j^2}{r_j}
 \le\frac{\operatorname{Tr}(\Phi(Z_N)G_{\mathrm{all}}^{-1/2}
                              \Phi(Z_N)G_{\mathrm{all}}^{-1/2})}{(2n)^N}.
$$

Indeed the symmetric logarithmic derivative bound follows by Hilbert–Schmidt Cauchy–Schwarz on each effect, and its weight $2/(u+v)$ is at most $1/\sqrt{uv}$.

Let $\mathcal U=T^*(G^{-1/2}T(\cdot)G^{-1/2})$. It is unital and trace preserving on the environmental input algebra, by $G=T(I)$ and support restriction. In a Kraus representation obtained by composing sectorwise Kraus families, each Kraus matrix $M_\ell$ of $\mathcal U$ has rank at most $K$. Their Hilbert–Schmidt squared norms sum to $n^N$. The preceding upper bound equals $\tau(Z_N({\rm id}\otimes\mathcal U)Z_N)$. Expanding the commutator square and using bistochasticity gives

$$
 \tau(Z_N^2)-\tau(Z_N({\rm id}\otimes\mathcal U)Z_N)
  =\frac{1}{2(2n)^N}\sum_\ell\|[Z_N,I\otimes M_\ell]\|_2^2.
 \tag{518.3}
$$

In each commutator inside the sum, the terms from $S_{n,j}^\circ$ at different sites are Hilbert–Schmidt orthogonal, since they are traceless on distinct retained factors. They are orthogonal to the sum of the identity-on-retained terms from $B$. Apply (516.1) at every site with the other environmental factors as spectators. The retained identities at the other sites multiply the squared norm by $2^{N-1}$. This bounds the right side of (518.3) below by

$$
 \frac{g_0\epsilon^2}{4n^N}
 \sum_{\ell,j}\big(\|M_\ell\|_2^2-\|P_jM_\ell\|_2^2\big).
$$

Use the mixture of normalized $M_\ell$ with weights $\|M_\ell\|_2^2/n^N$, dropping zero terms. The result follows from (517.2) and the conditional variance identity. $\square$

## 519. Necessary and sufficient coherent width, with actual entropy and reverse error

**theorem 519.1 (coherent acquisition threshold).** Suppose $\epsilon\to0$ and $0<\liminf N\epsilon^2\le\limsup N\epsilon^2<\infty$, along any sequence of available $n=4d$ from IV §367, including fixed $n$. For caps $K\ge1$ on any joint environmental encoder of §518, the following are equivalent.

1. The rate $\min(1,\log K/(N\log n))$ tends to one.
2. There are admissible encoders and common CPTP decoders, with access to all retained systems and the encoder output, whose maximum half-trace reconstruction error on the actual pair tends to zero.
3. The infimum over admissible encoders of the actual removed Umegaki entropy tends to zero.

If the rate is at most $1-\alpha$ for a fixed $\alpha>0$, along a subsequence on which $N\epsilon^2$ stays in a compact subinterval of $(0,\infty)$, both errors in items 2 and 3 are bounded below by positive constants. The one pair (518.1) works for every allowed joint encoder. The exact entropy of the input pair is $Nd(\epsilon)$ with $d$ in (511.4), so the same criterion applies to the fraction of actual loss removed. The result includes a single quantum output register as well as arbitrary finite classical sectors.

Proof. First suppose that the rate is at most $1-\alpha$. Choose $\delta\in(0,1/2)$ sufficiently small that $\delta+h(\delta)/\log2<\alpha$. Since $n\ge2$, (517.2) forces $\bar p\le1-\delta$. Let $v>0$ be a lower bound for $g_0\delta N\epsilon^2/4$. We show that every output POVM loses a fixed positive fidelity amount. Under the input tracial law the eigenvalues of $S_{n,j}$ are independent fair signs, because each $S_n$ is a traceless involution. Hence the log likelihood is

$$
 L_N=\log X_N=\tfrac N2\log(1-\epsilon^2)
       +\frac{\operatorname{arctanh}\epsilon}{\epsilon}\,Z_N.
 \tag{519.1}
$$

Here we use $X_N,Z_N,L_N$ also for the scalar spectral values. For any POVM, conditionally on its outcome $j$ draw independent copies $(X_N,L_N)$ and $(X_N',L_N')$. Their unconditional marginals equal the input tracial law. Then $\mathbb E(L_N-L_N')^2\ge2v$ by (518.2) and $\operatorname{arctanh}\epsilon/\epsilon\ge1$. For $\epsilon\le1/2$ and $N\epsilon^2\le\Lambda$ we have the uniform bound

$$
 \|L_N\|_4 \le \tfrac23\Lambda+\tfrac43\,3^{1/4}\sqrt\Lambda=:C_\Lambda .
$$

This uses $\mathbb E(\sum_j S_{n,j})^4=3N^2-2N$ in the tracial law. Cauchy–Schwarz and Markov give

$$
 \mathbb E\!\left[(L_N-L_N')^2\,1_{\{\max(|L_N|,|L_N'|)>u\}}\right]
 \le \frac{4\sqrt2 C_\Lambda^4}{u^2}.
$$

Choose $u$ so that this is at most $v$. The classical root fidelity after the POVM is $\mathbb E\sqrt{\mathbb E[X_N\mid j]}$ and the input root fidelity is $\mathbb E\sqrt{X_N}$. Their difference is at least the expected midpoint concavity gap for $\sqrt{\cdot}$ on the conditional pair $X_N,X_N'$, by conditional Jensen. The gap is nonnegative everywhere. On the event $\max(|L_N|,|L_N'|)\le u$ it is at least

$$
 \frac{(X_N-X_N')^2}{32e^{3u/2}}
 \ge \frac{e^{-7u/2}}{32}(L_N-L_N')^2 .
$$

The first inequality uses the lower bound $1/(4e^{3u/2})$ on the negative second derivative of the square root. The second uses the lower derivative of the exponential on $[-u,u]$. The fidelity gap is therefore at least $c=e^{-7u/2}v/32$. Choosing a fidelity-attaining output measurement on the support as in §513 proves the same separation for the actual encoded root fidelity.

The input Bures distance exceeds the encoded Bures distance by at least $c/\sqrt2$, using $b=\sqrt{2-2f}$ and $b\le\sqrt2$. Thus the maximum half-trace reconstruction error is at least $c^2/16$ by Bures contraction, triangle and $b\le\sqrt{2d_{\rm tr}}$. Universal recoverability for the actual encoder supplies a decoder exact on $\sigma_N$ with source half trace error at most $\sqrt{1-e^{-\ell}}$, where $\ell=D(\rho_N\Vert\sigma_N)-D(\Phi\rho_N\Vert\Phi\sigma_N)$. Use the fidelity form of the recovery inequality of Junge, Renner, Sutter, Wilde and Winter, arXiv:1509.07127v3, Theorem 2.1, and the fidelity–trace inequalities. Consequently the same lower bound on reverse error forces $\ell$ to be bounded away from zero. The benchmark identification in §518 ensures this is the difference of the true losses, including the retained marginal subtraction.

Conversely, keep $m=\min(N,\lfloor\log K/\log n\rfloor)$ full environmental copies and discard the rest. This has one output register of dimension $n^m\le K$. The decoder appends the maximally mixed environment on the discarded sites. It is exact on the benchmark. On the source the dropped sites have tracial retained marginal and reconstruct to the reference. Thus the lost relative entropy and the source-to-reconstruction relative entropy both equal $(N-m)d(\epsilon)$. The rate condition implies $m/N\to1$. As $Nd(\epsilon)$ stays bounded, the entropy and by Pinsker the source half-trace error both vanish. This proves all implications. $\square$

## 520. Provenance and remaining scope

This batch uses the hard block and existence assumption inherited and attributed in IV §§367 and 370. §§516–519 keep the original two retained levels, then use the retained-traceless commutator gap, the Bell overlap moment bound and the conditional likelihood estimate for the coherent joint encoder. The entropy consequence uses the finite-dimensional recovery theorem already cited in this volume. The theorem concerns the actual equal-marginal experiment. The uniform finite-dimensional localization of a genuinely above-six score with arbitrary source rank and its existence remain open.

## 追加锚（本行以下为增补区）

## 521. Paying for physical erasure with the true removed loss

Sections 521–524 present the finite-dimensional argument of the local research note *Score-only localization: paying for an actual physical erasure* (6 December 2026), §§3–6. They extend the sufficient localization tests of §§497, 504, 506, 508 and 510 without changing their conclusions.

Use retained-first order $R\otimes E$, natural logarithms and the unhalved trace norm. For joint densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, restrict $R$ to the support of $Q=\operatorname{Tr}_E\sigma$ and put

$$
\begin{gathered}
 P=\operatorname{Tr}_E\rho,\qquad B=Q^{-1/2}PQ^{-1/2},\qquad
 Y=\sqrt\sigma(B\otimes I_E)\sqrt\sigma,\\
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad e=\|\rho-Y\|_1.
\end{gathered}
$$

For an environmental CPTP map $T$, write $C={\rm id}_R\otimes T$, $\rho_C=C\rho$, $\sigma_C=C\sigma$ and recompute

$$
 Y_C=\sqrt{\sigma_C}(B\otimes I)\sqrt{\sigma_C},\qquad
 \Delta_C=D(\rho_C\Vert\sigma_C)-D(P\Vert Q),\qquad
 e_C=\|\rho_C-Y_C\|_1,\qquad \delta=\Delta-\Delta_C.
$$

Every such channel preserves both original $P,Q$ on every input. Supported DPI gives $0\le\Delta_C\le\Delta$, and supported ordinary Petz equality gives $\Delta_C=0\Rightarrow e_C=0$. Both ordinary returns are densities, so $e,e_C\le2$. Scores $S=e^2/\Delta$ and $S_C=e_C^2/\Delta_C$ are used only at positive true loss. No commutation of $P,Q$ or of $B$ with the joint reference is assumed.

**lemma 521.1 (signed threshold surplus).** For $c>0$, put $F_c=e^2-c\Delta$, $F_{c,C}=e_C^2-c\Delta_C$ and $\ell=e-e_C$, which may have either sign. Then

$$
 F_{c,C}-F_c=c\delta-2e\ell+\ell^2
             =c\delta-(e+e_C)\ell.
 \tag{521.1}
$$

If an actual channel satisfies $0\le\ell\le q$, its gain is at least $c\delta-4q$. In particular $\delta\ge4q/c$ suffices for nondecrease. A strictly positive output surplus implies $\Delta_C>0$ and $S_C>c$.

Proof. Substitute $e_C=e-\ell$ and $\Delta_C=\Delta-\delta$. The bound uses $e+e_C\le4$. If $\Delta_C=0$, supported equality forces $e_C=0$, excluding positive surplus. $\square$

**proposition 521.2 (a large-loss branch for an exact reference quotient).** Let $C,J$ be the environmental multiplicity quotient and spectator reset of §504, with $JC\sigma=\sigma$ exactly, and put $\rho^\#=JC\rho$. If $\Delta>0$ and $S>c>2$, then $t=\delta/\Delta<1$ and

$$
 S_C\ge\frac{(\sqrt S-\sqrt{2t})^2}{1-t}.
 \tag{521.2}
$$

Thus $t\ge8c/(c+2)^2$ implies $S_C>c$. At $c=6$, removing at least three quarters of the true loss preserves a strictly above-six score.

Proof. The exact product form and §504's Pythagoras identity give

$$
 \delta=D(\rho\Vert\rho^\#),\qquad
 \|\rho-\rho^\#\|_1\le\sqrt{2\delta},\qquad
 JY_C=Y,\qquad e_C=\|\rho^\#-Y\|_1\ge e-\sqrt{2\delta}.
$$

Here $J$ is trace-norm isometric on the direct-sum output, and the product form also gives $CY=Y_C$. The last lower bound is positive because $S>2$ and $0\le t\le1$. Consequently $t=1$ would contradict $\Delta_C=0\Rightarrow e_C=0$. Squaring and dividing by $\Delta_C=\Delta(1-t)>0$ proves (521.2). At $S=c$ the difference between its numerator and $c(1-t)$ is $(c+2)t-2\sqrt{2ct}$, nonnegative for the stated range; increasing $S$ makes it strict. This preserves the threshold, and need not preserve the original numerical score. It supplies no existence theorem for a bounded-output exact quotient. $\square$

## 522. One flag erases a balanced tracial tail

Let $R=\mathbb C^2$, $E=E_0\oplus E_n$, $\dim E_0=r$, $\dim E_n=n$, and $0<\theta<1$. Let $\rho_0,\sigma_0\ge0$ on $R\otimes E_0$ have trace $1-\theta$ and supported source. For a Hermitian involution $S_n$ with $\operatorname{Tr}_{E_n}S_n=0$ and $0<\epsilon<1$, set

$$
\begin{gathered}
 H_n=\frac{I+\epsilon S_n}{2n},\qquad K_n=\frac{I}{2n},\qquad
 \rho=\rho_0\oplus\theta H_n,\qquad \sigma=\sigma_0\oplus\theta K_n,\\
 d(\epsilon)=\frac{(1+\epsilon)\log(1+\epsilon)+(1-\epsilon)\log(1-\epsilon)}2.
\end{gathered}
$$

The inherited expander involutions are examples; their block gap is not needed for the following erasure.

**theorem 522.1 (uniform surplus gain and conditional strict score improvement).** There is an environmental CPTP map to dimension $r+1$ that keeps $E_0$ and erases $E_n$ to one orthogonal flag. With the actual global likelihood $B$ and both recomputed physical losses,

$$
 \delta=\theta d(\epsilon),\qquad
 0\le\ell=e-e_C\le\theta\epsilon,\qquad
 F_{c,C}-F_c\ge\theta[c\,d(\epsilon)-4\epsilon]\quad(c>0).
 \tag{522.1}
$$

At $\epsilon=999/1000$, every $c\ge6$ satisfies

$$
 F_{c,C}-F_c>\theta/8.
 \tag{522.2}
$$

If additionally $\Delta>0$ and $S\ge6$, then $\Delta_C>0$ and

$$
 S_C>S+\frac{\theta}{8\Delta_C}>S.
 \tag{522.3}
$$

Proof. With environmental summand projections $\Pi_0,\Pi_n$, define on all environmental matrices

$$
 T(X)=(\Pi_0X\Pi_0)|_{E_0}
       \oplus\operatorname{Tr}(\Pi_nX\Pi_n)|f\rangle\langle f|.
 \tag{522.4}
$$

Its Kraus operators are the kept inclusion composed with $\Pi_0$ and $|f\rangle\langle u|$ for an orthonormal basis $u$ of $E_n$. Their adjoint products sum to $I_E$. Thus $T$ is CPTP, including on cross-summand inputs, and $C$ preserves the retained marginal on every joint input. For the displayed pair,

$$
\begin{gathered}
 P=\operatorname{Tr}_{E_0}\rho_0+\theta I_R/2,\qquad
 Q=\operatorname{Tr}_{E_0}\sigma_0+\theta I_R/2,\\
 \rho_C=\rho_0\oplus\theta I_R/2,\qquad
 \sigma_C=\sigma_0\oplus\theta I_R/2.
\end{gathered}
$$

These exact global $P,Q$ are faithful even when the head is singular. Direct calculation gives, with $Y_0=\sqrt{\sigma_0}(B\otimes I_{E_0})\sqrt{\sigma_0}$,

$$
 Y=Y_0\oplus\frac{\theta(B\otimes I_{E_n})}{2n},\qquad
 Y_C=Y_0\oplus\frac{\theta B}{2}.
 \tag{522.5}
$$

In particular $CY=Y_C$ is established for this reference and channel by calculation. Neither tail return is replaced by its reference unless $B=I$. Put

$$
 a=\|\rho_0-Y_0\|_1,\qquad z=\tfrac12\|I_R-B\|_1,\qquad
 v=\frac{\|I+\epsilon S_n-B\otimes I_{E_n}\|_1}{2n}.
$$

Direct-sum additivity gives the exact residuals $e=a+\theta v$ and $e_C=a+\theta z$. The normalized tail contrast has partial trace $(I_R-B)/2$, so Hermitian trace-norm contraction gives $z\le v$. The triangle inequality and the involution's $2n$ unit singular values give $v\le z+\epsilon$. Thus $0\le\ell\le\theta\epsilon$ uniformly for arbitrary, possibly noncommuting global $B$, without a bound on its norm or spectral floor.

The involution is traceless and hence has $n$ eigenvalues of each sign. Therefore $D(H_n\Vert K_n)=d(\epsilon)$, and direct-sum logarithms give both true losses exactly:

$$
\begin{aligned}
 \Delta&=D(\rho_0\Vert\sigma_0)+\theta d(\epsilon)-D(P\Vert Q),\\
 \Delta_C&=D(\rho_0\Vert\sigma_0)-D(P\Vert Q)
           =\Delta-\theta d(\epsilon)\ge0.
\end{aligned}
 \tag{522.6}
$$

For equal-trace positive blocks, $D(A\Vert Z)=\operatorname{Tr}A(\log A-\log Z)$ on the reference support; equal weights cancel inside logarithms. The output nonnegativity in (522.6) follows from physical DPI on the normalized output pair, rather than treating the head alone as a normalized pair with global marginals. Lemma 521.1 proves (522.1).

For a strict rational certificate at $\epsilon=999/1000$, put $u=1/2000$. Then $d(\epsilon)=\log2-H_{\rm bin}(u)$. The positive series $\log2=2\sum_{m\ge0}(1/3)^{2m+1}/(2m+1)$ gives $\log2>56/81$. Also $-(1-u)\log(1-u)\le u$ and $\log2000<8$, so $H_{\rm bin}(u)<9/2000$. The last logarithmic bound follows from $\exp(1)>8/3$, by its first five Taylor terms, and $(8/3)^8>2000$. Consequently

$$
 6d(999/1000)-4(999/1000)
 >6\left(\frac{56}{81}-\frac9{2000}\right)-\frac{999}{250}
 =\frac{3379}{27000}>\frac18.
 \tag{522.7}
$$

Since $d(\epsilon)>0$, this proves (522.2) for every $c\ge6$. If $S\ge6$, take $c=S$ so that $F_c=0$. Positive output surplus excludes zero true output loss by supported equality; dividing by that positive loss proves (522.3). $\square$

**proposition 522.2 (exact merging of finitely many tails).** Replace the single tail by finitely many balanced tracial tails $\theta_jH_{n_j},\theta_jK_{n_j}$ at the same amplitude $\epsilon=999/1000$, with $\theta_j>0$, $\Theta=\sum_j\theta_j<1$, and a supported head pair of common trace $1-\Theta$. The exact global marginals are $P=\operatorname{Tr}_{E_0}\rho_0+\Theta I_R/2$ and $Q=\operatorname{Tr}_{E_0}\sigma_0+\Theta I_R/2$. They can all be erased to the same single flag, still at environmental dimension $r+1$. The output tail pair is exactly $\Theta I_R/2,\Theta I_R/2$ and its return is $\Theta B/2$. With $v_j$ defined as above for each tail and $z=\|I_R-B\|_1/2$,

$$
\begin{gathered}
 e=a+\sum_j\theta_jv_j,\qquad e_C=a+\Theta z,\qquad
 \ell=\sum_j\theta_j(v_j-z)\in[0,\Theta\epsilon],\\
 \Delta=D(\rho_0\Vert\sigma_0)+\sum_j\theta_jd(\epsilon)-D(P\Vert Q),\qquad
 \Delta_C=D(\rho_0\Vert\sigma_0)-D(P\Vert Q).
\end{gathered}
 \tag{522.8}
$$

Thus $\delta=\Theta d(\epsilon)$ and (522.2)–(522.3) hold with $\theta$ replaced by $\Theta$, independently of the number and dimensions of the tails.

Proof. Use the kept Kraus operator and $|f\rangle\langle u|$ for a basis of each tail. Their adjoint products again sum to the input identity. Every tail has retained source and reference $I_R/2$, so merging gives the stated pair and return. Direct-sum entropy and residual additivity before merging, and $z\le v_j\le z+\epsilon$, prove (522.8) and the claims. $\square$

## 523. Conditional compensated twins with a strictly larger score

**theorem 523.1 (erasure improves the conditional high-amplitude twins).** Assume a faithful finite seed pair $(\rho_s,\sigma_s)$ with environmental dimension $r$, positive true loss and score greater than six. The compensated construction of IV §368, using a balanced tracial expander tail at amplitude $\epsilon=999/1000$, has the seed's exact original $P,Q$. For all sufficiently small positive $\theta$ its score remains above six. Whenever the augmented input has positive true loss and score at least six, its encoder keeping the seed register and erasing the hard register to one flag strictly increases the actual numerical score as in (522.3), at total environmental dimension $r+1$, independently of the expander size.

Its completed reference Petz reverse resets the hard flag to $I_n/n$ and appends any exactly disposable core spectator. Its source residual and true entropy removal are exactly

$$
 q=\theta\|H_n-K_n\|_1=\theta\epsilon,\qquad
 \delta=\theta d(\epsilon)>0.
 \tag{523.1}
$$

For the inherited expander with $\gamma=1/80000$, every environmental encoder of maximum quantum width $k\le n$, allowing arbitrary finite classical flags, still satisfies

$$
 \Delta-\Delta_C\ge
 \frac{\theta\epsilon^2\gamma}{8(1+\epsilon)}\left(1-\frac kn\right).
 \tag{523.2}
$$

Proof. Set $\xi=I_R/2\otimes I_r/r$ and take the head $\rho_0=\rho_s-\theta\xi$, $\sigma_0=\sigma_s-\theta\xi$. Faithfulness permits positive $\theta$ below a common seed floor. The removed retained matrices are both $\theta I_R/2$, exactly the marginals of the appended tail. Thus both original $P,Q$ are unchanged. Apply the inherited controlled twist in the eigenbasis of this actual $B$. Its hard reference is tracial, its hard marginal remains $I_R/2$, and the twist commutes with $B\otimes I$. The exact triple equivalence and common modular law argument of IV §368 consequently applies with weights $(1+\epsilon)/2,(1-\epsilon)/2$ at ratios $1+\epsilon,1-\epsilon$.

At $\theta=0$ the score is the seed's strictly above-six score. Finite-dimensional continuity gives the asserted small positive choices. A maximally mixed independent seed spectator can be discarded exactly; after that discard, Theorem 522.1 gives the improvement with no further small-margin estimate once the input score is known. For this product reference the supported reverse of the erasure appends $I_n/n$ to the hard flag and reconstructs it as $\theta K_n$. The head is recovered exactly, including its independent spectator, so the residual is precisely (523.1).

Finally, keep the input summand label first, apply §512.1 at amplitude $\epsilon$ to the hard restriction, and then forget that label. Direct-sum entropy additivity and DPI give (523.2), exactly as in §515.1. The retained entropy cancels because every environmental channel preserves the global $P,Q$; equality of the hard block's isolated likelihood $I$ and the whole pair's likelihood $B$ is unnecessary. Thus the inherited entropy obstruction coexists with an explicit increase of score on this conditional family. $\square$

## 524. Attribution and remaining scope

The signed surplus balance, exact-quotient branch, high-amplitude erasure inequality and conditional improvement above are the deductions of the local research note named in §521. The expander existence, block gap, controlled twist and exact-score twin construction remain credited to IV §§367–370 and their cited authors; the supported reverse and equality convention comes from the base volume, and the entropy obstruction from VI §§512 and 515. These are ordinary finite-dimensional proofs; Lean verification and frozen coverage are outstanding, and no external priority claim is made. The remaining general problem is to construct, for every above-six physical pair, a bounded-output environmental map with adequate recomputed residual and true removed entropy. An arbitrary pair need not have a product tail or a suitable exact quotient; the given core dimension $r$ is not bounded by the strict margin. This conditional result supplies neither an above-six seed, a proof that $C(2)\le6$, nor an obstruction to every alternative score-preserving encoder.

## 追加锚（本行以下为增补区）

## 525. Score-only erasure with correlated tails and unequal weights

**theorem 525.1 (exact tail budget and signed surplus).** Let a finite supported pair have environmental direct sums
$\rho=\rho_h\oplus a\rho_t$ and $\sigma=\sigma_h\oplus b\sigma_t$, with $a,b>0$ and normalized tail densities $\rho_t,\sigma_t$ on $R\otimes E_t$. The retained dimension, tail ranks, phases and correlations are arbitrary. The tail can itself comprise multiple environmental sectors. Write $P_t,Q_t$ for its marginals and $B=Q^{-1/2}P Q^{-1/2}$ for the whole pair's likelihood on the reference support. Let $\mathcal R_t$ be the supported ordinary Petz channel of the tail reference for the partial trace, completed off the support by a reset. Define the local true loss and unhalved ordinary residual by

$$
 \Delta_t=D(\rho_t\Vert\sigma_t)-D(P_t\Vert Q_t),\qquad
 q_t=\|\rho_t-\mathcal R_t(P_t)\|_1 .
$$

The environmental channel $C$ keeping the head and erasing the whole tail into one flag has total dimension $\dim E_h+1$. Let $\Delta,e$ and $\Delta_C,e_C$ denote the true losses and unhalved ordinary residuals. Then

$$
 \Delta-\Delta_C=a\Delta_t,\qquad e-e_C\le a q_t,\qquad
 (e_C^2-c\Delta_C)-(e^2-c\Delta)
 \ge a\big[c\Delta_t-(e+e_C)q_t\big]\ge a(c\Delta_t-4q_t)
 \tag{525.1}
$$

for every $c>0$. Thus if $\Delta>0$, $e^2/\Delta\ge c$ and $c\Delta_t>4q_t$, the recomputed score exists and exceeds $c$. If $P_t=Q_t$, the quantities in (525.1) are $\Delta_t=D(\rho_t\Vert\sigma_t)$ and $q_t=\|\rho_t-\sigma_t\|_1$.

Proof. The physical channel compresses to the head and takes the trace on the complementary environmental sector into the flag. The whole retained pair $P,Q$ is preserved. Relative entropy in the tail is $aD(\rho_t\Vert\sigma_t)+a\log(a/b)$ before erasure and $aD(P_t\Vert Q_t)+a\log(a/b)$ afterwards. Their difference is $a\Delta_t$.

The tail terms of the recomputed source and benchmark are $aP_t$ and $b\sqrt{Q_t} B\sqrt{Q_t}$. The factors of $b$ in the normalized reference cancel in the supported Petz decoder. More explicitly, with $B$ compressed to $\operatorname{supp}Q_t$ inside the formula, it satisfies

$$
 \mathcal R_t(\sqrt{Q_t}B\sqrt{Q_t})
    =\sqrt{\sigma_t}(B\otimes I)\sqrt{\sigma_t}.
$$

The support restriction is valid because $\sigma_t$ is supported on $\operatorname{supp}Q_t\otimes E_t$. Extend this joint decoder by the identity on the kept head after reading its flag. It returns the old ordinary benchmark exactly and has source error $a q_t$. Contraction of the unhalved trace norm and the triangle inequality give $e-e_C\le a q_t$. Use the exact signed identity $c(\Delta-\Delta_C)-(e+e_C)(e-e_C)$ and $e,e_C\le2$ to obtain (525.1). Positive surplus excludes $\Delta_C=0$ by supported Petz equality. For the last assertion use $\mathcal R_t(Q_t)=\sigma_t$. $\square$

**proposition 525.2 (when erasing the benchmark agrees with recomputing it).** On the tail support define

$$
 F(X)=Q_t^{-1/2}\operatorname{Tr}_{E_t}
        \big(\sqrt{\sigma_t}(X\otimes I)\sqrt{\sigma_t}\big)Q_t^{-1/2}.
$$

Write $H_{ij}$ for the environment blocks of $\sqrt{\sigma_t}$ and set $A_{ij}=H_{ij}Q_t^{-1/2}$. The erased original benchmark agrees with the recomputed benchmark if and only if the restriction of $B$ to $\operatorname{supp}Q_t$ commutes with every $A_{ij}$.

Proof. The head terms agree. The tail identity is equivalent to $F(B)=B$ by conjugation with the supported $Q_t^{-1/2}$. The map $F(X)=\sum_{i,j}A_{ij}^*X A_{ij}$ is unital because $\operatorname{Tr}_{E_t}\sigma_t=Q_t$. Its trace adjoint fixes the faithful $Q_t$, since $\operatorname{Tr}(Q_t F(X))=\operatorname{Tr}(\sigma_t(X\otimes I))=\operatorname{Tr}(Q_t X)$. If $F(B)=B$, Kadison's inequality makes $F(B^2)-B^2$ positive, while invariance makes its $Q_t$-expectation zero. Thus this difference vanishes. Expanding the sum of the positive squares of $BA_{ij}-A_{ij}B$ gives that difference. Each square vanishes. Conversely commutation and unitality imply $F(B)=B$. $\square$

## 526. An exact score change at zero removed entropy

**proposition 526.1 (erasing two noncommuting-with-$B$ flags quadruples the score).** Let the three environmental flags have weights $1/2,1/4,1/4$ for both labels. The first flag has retained source $|0\rangle\langle0|$ and reference $I_2/2$. On the last two flags both labels are $|+\rangle\langle+|$ and $|-\rangle\langle-|$, respectively, for the two real equal-amplitude vectors. Combining the last two flags into one has $\Delta_C=\Delta=(3/4)\log(4/3)>0$. The residual rises from $1/4$ to $1/2$ and hence the score is multiplied by four.

Proof. The retained pair is $P=\operatorname{diag}(3/4,1/4)$, $Q=I_2/2$ and $B=\operatorname{diag}(3/2,1/2)$. The tail source and reference agree both before and after erasure, so the full relative entropy stays $\log(2)/2$. Subtracting the retained divergence gives the displayed loss. The whole benchmark on the head is $B/4$ both before and after erasure, contributing residual $1/4$. Since $\langle\pm|B|\pm\rangle=1$, the old ordinary return agrees with the source on each tail flag. The new single flag has source $I_2/4$ and ordinary return $B/4$, contributing another $1/4$. $\square$

The equal-marginal expander erasure uses the same tail budget with $a=b$ and a tracial reference. The correlated-tail statements give a sufficient bound when a block decomposition is available. A uniform bound on the head dimension for arbitrary strict sources remains open.

## 追加锚（本行以下为增补区）

## 527. Exact entropy retention and the joint sufficient algebra

Let $\rho,\sigma$ be finite joint densities on $R\otimes E$ with $\operatorname{supp}\rho\subseteq S=\operatorname{supp}\sigma$, and let $V:S\hookrightarrow R\otimes E$ be the inclusion. In formulas on $S$, use $\rho,\sigma$ for their restrictions and put $\lambda=(\rho+\sigma)/2$. Both $\lambda$ and $\sigma$ are faithful on $S$. The joint algebra

$$
 \mathcal M=\operatorname{alg}^{*}\{\lambda^{it}\sigma^{-it}: t\in\mathbb R\}
 \subseteq\mathcal B(S)
$$

has unit $I_S$. It is the sufficient algebra used below. Replacing $\rho$ by $\lambda$ only in this construction permits singular $\rho$. A common linear decoder fixes $\rho,\sigma$ exactly if and only if it fixes $\lambda,\sigma$ exactly.

**lemma 527.1 (finite modular algebra and sufficient expectation).** Put $s=\dim S$ and $L(X)=\lambda X\sigma^{-1}$. The algebra $\mathcal M$ is generated by the $s^2$ operators $L^\ell(I_S)$ for $0\le\ell<s^2$. It is invariant under $\sigma^{it}(\cdot)\sigma^{-it}$. On the Wedderburn decomposition $S=\bigoplus_a L_a\otimes F_a$ of $\mathcal M$, the three input states have the form $\bigoplus_a \rho_a\otimes\tau_a$, $\bigoplus_a \sigma_a\otimes\tau_a$ and $\bigoplus_a \lambda_a\otimes\tau_a$ for the same spectator densities $\tau_a$. Consequently the trace expectation onto $\mathcal M$ preserves their pairwise relative entropies whenever finite.

Proof. The spectrum of $L$ consists of ratios of the positive eigenvalues of $\lambda,\sigma$, because left multiplication by $\lambda$ and right multiplication by $\sigma^{-1}$ commute and are Hilbert–Schmidt self-adjoint. In the decomposition of $I_S$ into its spectral components, $L^{it}(I_S)=\lambda^{it}\sigma^{-it}$ is their linear combination with coefficients $e^{it\log r}$. These functions for distinct $r>0$ are linearly independent, by differentiating at zero and the Vandermonde matrix on the distinct $\log r$. Thus the span of the orbit contains all its spectral components, and its span equals that of the ordinary powers by Vandermonde on the $r$. Invariance follows from $\lambda^{i(t+u)}\sigma^{-i(t+u)}=(\lambda^{it}\sigma^{-it})\,\sigma^{it}(\lambda^{iu}\sigma^{-iu})\sigma^{-it}$ and the inverse time. As in §501, $\log\sigma$ fixes the central blocks and decomposes as $H_a\otimes I+I\otimes K_a$ on each. Exponentiating gives $\sigma_a\otimes\tau_a$. Since $L(I)=\lambda\sigma^{-1}\in\mathcal M$, $\lambda$ shares the spectator factors. So does $\rho=2\lambda-\sigma$. The trace expectation discards these spectators and reinserts normalized identities. Partial trace followed by preparation of the specified $\tau_a$ recovers all three densities. Two-direction data processing proves the relative-entropy assertion. $\square$

## 528. A finite test for the prescribed environmental encoder

Write the actual encoder as $\Phi={\rm id}_R\otimes C$. A finite classical output is allowed by giving each sector an orthogonal output subspace and using Kraus operators with range within one sector. View $C$ as a channel into the direct sum of those subspaces. In the absence of flags use one sector. For the environment Kraus operators $K_i:E\to E'$ of $C$, define the supported joint Kraus operators $T_i=(I_R\otimes K_i)V$. Write $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and $\Delta_C=D(\Phi\rho\Vert\Phi\sigma)-D(P\Vert Q)$, with the unchanged actual retained marginals $P,Q$. A joint decoder has access to the retained system and the encoder output.

**theorem 528.1 (Kraus overlaps characterize exact entropy retention).** The following are equivalent.

1. $\Delta_C=\Delta$.
2. A common joint CPTP decoder recovers $\rho,\sigma$ exactly.
3. For all $i,j$ the compressed overlaps $V^*(I_R\otimes K_i^*K_j)V$ lie in $\mathcal M'$ on $S$.

The condition is independent of the Kraus representation. The supported reference Petz decoder also recovers the recomputed benchmark $Y_C=\sqrt{\Phi\sigma}(B\otimes I_{E'})\sqrt{\Phi\sigma}$, where $B=Q^{-1/2}P Q^{-1/2}$, and therefore $e_C\ge e$ for the actual ordinary residuals.

Proof. The first two assertions are equivalent by equality in supported relative-entropy data processing. Under exact recovery the supported ordinary Petz decoder for $\Phi,\sigma$ recovers $\rho,\sigma$. Its adjoint formula or the transitivity in §392 gives that it also sends the recomputed ordinary benchmark to the original one. Contractivity proves $e_C\ge e$.

To prove the equivalence with the third assertion, restrict the input to $S$ and the output to the support of $\Phi\sigma$, the span of the ranges of $T_i$. A common exact decoder maps this output support into $S$, since its faithful reference there is sent to $\sigma$. Let $D$ be this restriction of the decoder and $U=(D\Phi)^*$ on $\mathcal B(S)$. Its fixed points form a unital star algebra $\mathcal F$ because Schwarz and the faithful invariant $\sigma$ make each fixed point lie in the multiplicative domain. The Cesàro average is a bimodular expectation onto $\mathcal F$. As in Theorem 502.1 its fixed states have common spectator factors, so the fixed states $\lambda,\sigma$ have all their relative modular unitaries in $\mathcal F$. Thus $\mathcal M\subseteq\mathcal F$.

For $X\in\mathcal M$, the Schwarz inequalities for $D^*$ and $\Phi^*$ give

$$
 X^*X\le\Phi^*(D^*(X)^*D^*(X))\le\Phi^*(D^*(X^*X))=X^*X.
$$

The same holds for $XX^*$. Therefore $D^*(X)$ is in the multiplicative domain of $\Phi^*$, and its image is $X$. The Stinespring identity in the Kraus representation is $D^*(X) T_i=T_i X$ for each $i$. It follows that $T_i^*T_j$ commutes with $X$.

Conversely, assume the overlap condition. Let $W:\bigoplus_i S\to \operatorname{supp}\Phi\sigma$ send $(x_i)$ to $\sum_i T_i x_i$. The blocks of $W^*W$ are $T_i^*T_j$, so it commutes with every $\bigoplus_i X$ for $X\in\mathcal M$. The partial isometry in the polar decomposition of $W$ identifies $\operatorname{supp} W^*W$ with $\operatorname{supp}\Phi\sigma$. Transporting $\bigoplus_i X$ on this support gives a unital star representation $J(X)$ satisfying $J(X)T_i=T_i X$, and therefore $\Phi^*J(X)=X$. Compose $J$ with the trace expectation onto $\mathcal M$ from Lemma 527.1 to define the adjoint of a CPTP map on the output support. Its dual recovers the trace-expected states. The common spectator preparation from that lemma recovers the true pair. Any fixed state preparation on the orthogonal output support supplies a CPTP completion. The overlap criterion is the supported correctable-algebra condition, with a direct proof given here for the physical constrained encoder. [Bény, Kempf and Kribs, arXiv:quant-ph/0608071v2](https://arxiv.org/abs/quant-ph/0608071v2) $\square$

## 529. Minimum exact quantum width with free classical sectors

**theorem 529.1 (positive effects give the exact width test).** Suppose that any finite number of classical output sectors is permitted. The least exact quantum width is the least integer $k\ge1$ for which there are positive environment effects $G_1,\ldots,G_m$ satisfying

$$
 \sum_j G_j=I_E,\qquad
 \operatorname{rank}G_j\le k,\qquad
 V^*(I_R\otimes G_j)V\in\mathcal M'\quad\text{for all }j.
 \tag{529.1}
$$

It suffices to take $m\le(\dim E)^2$. For a single quantum register of dimension $k$, the exact condition is to find at most $k\dim E$ environment Kraus matrices $K_i:E\to\mathbb C^k$ with $\sum_i K_i^*K_i=I_E$ and all the overlaps in Theorem 528.1. Both minimizations are finite algebraic decision problems on exactly specified algebraic input matrices.

Proof. For any admissible exact instrument, split its Kraus operators into individual flags. Each effect $K_i^*K_i$ has rank bounded by the width and satisfies the overlap condition for $i=j$. Conversely implement (529.1) by sending $\sqrt{G_j}$ to its range in the $j$th output sector. Cross-sector Kraus overlaps vanish. Theorem 528.1 gives a common exact decoder. The cone generated by admissible effects lies in the real vector space of dimension $(\dim E)^2$ of Hermitian matrices. Conic Carathéodory bounds the number of terms in a representation of $I_E$. Scaling preserves every condition. Equivalently, use a real linear relation among excessive nonzero effects and move coefficients until at least one vanishes, keeping all coefficients nonnegative. Rank and positivity can be encoded by polynomial equations and inequalities. For a single register the Choi rank is at most $k\dim E$, and Theorem 528.1 imposes the finitely many overlap constraints on that representation. With algebraic inputs an algebraic orthonormal basis for $S$, the generators of Lemma 527.1 and their linear slices are computable exactly. Quantifier elimination over the reals decides feasibility, and the identity channel supplies an initial finite upper bound. $\square$

## 530. A closed formula on faithful joint support

Suppose $\sigma$ is faithful on $R\otimes E$, and let $\mathcal A$ be the unital star algebra generated in $\mathcal B(E)$ by all retained matrix blocks of the modular unitaries $\lambda^{it}\sigma^{-it}$. Equivalently take the retained blocks of the finite list of powers in Lemma 527.1. Write $\mathcal A=\bigoplus_b\mathcal B(K_b)\otimes I_{Z_b}$ under an environmental unitary identification.

**theorem 530.1 (minimum dimension and width).** The minimum total output environment dimension for exact $\Delta_C=\Delta$ is $\sum_b\dim K_b$. The least quantum width with free classical sectors is $\max_b\dim K_b$. Both are attained by the same environmental quotient, which reads the central sector and discards its multiplicity register.

Proof. Since $\mathcal M\subseteq\mathcal B(R)\otimes\mathcal A$, the trace expectations onto $\mathcal N=\mathcal B(R)\otimes\mathcal A$ and onto $\mathcal M$ compose to the latter. This follows from the Hilbert–Schmidt orthogonality of these projections onto nested subspaces. The DPI chain and Lemma 527.1 give exact entropy on $\mathcal N$. The environmental quotient, with a reset of each discarded multiplicity by its tracial state, realizes this trace expectation, so the quotient also has exact entropy.

Conversely $V=I_{R\otimes E}$ in Theorem 528.1. Taking retained matrix entries of the commutation identities shows that each $K_i^*K_j$ commutes with $\mathcal A$. Apply the same polar-decomposition construction of Theorem 528.1 to the environment alone and its Kraus operators $K_i$. It gives a unital star representation of $\mathcal A$ on the supported output $C(I_E)$, satisfying $J(A)K_i=K_i A$ for all $A\in\mathcal A$. This representation is faithful, since $\sum_i K_i^*K_i=I_E$ and its composition with $C^*$ is the identity. For classical sectors the representation is block diagonal, by applying the construction to each sector, since cross-sector Kraus overlaps vanish. A faithful representation of this finite algebra needs at least one copy of each simple matrix block, so its total dimension is at least their summed dimension. With classical sectors some sector must represent each simple factor, so the width is at least the largest size. The quotient attains both lower bounds. $\square$

## 531. An unbounded operational separation at fixed retained qubit

**proposition 531.1 (joint decoder of width two and environment-only dimension $2n$).** For every $n\ge2$ there are faithful physical pairs on $R=\mathbb C^2$ and $E=K\otimes F$ with $\dim K=2$, $\dim F=n$, whose least exact dimension and exact width with a joint decoder are both two. Their minimum environment-only decoder dimension is $2n$. They have the same actual retained marginals $P=Q$ and positive true loss that can be made arbitrarily small.

Proof. On $F$ take $q$ diagonal with probabilities proportional to $2^{-j^2}$ for $1\le j\le n$. Let $H$ be half the path adjacency, and set $q'=\sqrt q (I+\tfrac12H)\sqrt q$. Faithfulness, positivity and trace one follow from $\|H\|\le1$ and its zero diagonal. On $K$ let $Z,X$ be the Pauli matrices and set $r_0=(I+\epsilon Z)/2$, $r_1=(I+\epsilon X)/2$ for $0<\epsilon<1$. Take $q_0=q$, $q_1=q'$. In retained label $b$ use weight $1/2$ for both states, with $\sigma_b=I_K/2\otimes q_b$ and $\rho_b=r_b\otimes q_b$. The ordinary return is $\sigma$, and the exact $(e,\Delta)$ equals $(\epsilon,d(\epsilon))$ with $d$ in §511. The cocycle of $\lambda,\sigma$ has retained diagonal blocks on $K$ that generate both $Z$ and $X$, since taking the exponent $L(I)$ gives their nontrivial affine translates. Its spectator factor on $F$ is identity. Theorem 530.1 gives width and dimension two, attained by discarding $F$. A concrete joint decoder attaches $q_b$ conditional on the retained classical label.

For an environment-only decoder, conditional tomography gives the exact environment family $I_K/2\otimes q_b,r_b\otimes q_b$. In the fixed-algebra proof of Theorem 502.1, one may use the faithful member $\omega=(I_K/2)\otimes q$ as the reference. That proof then shows that the fixed algebra contains every $s\omega^{-1}$ and is invariant under $\omega X\omega^{-1}$. It contains $Z\otimes I$ from $r_0$, $I\otimes q'q^{-1}$ from the second reference, and $X\otimes I$ by multiplying the second source likelihood by the inverse of $I\otimes q'q^{-1}$. Thus it contains $\mathcal B(K)\otimes I_F$. The $q$-conjugation eigenvalues on the adjacent oriented matrix units are $2^{2j+1}$ and $2^{-(2j+1)}$, distinct for all these units. They isolate each unit from $q'q^{-1}-I$ by polynomial interpolation in the conjugation map. Products generate $\mathcal B(F)$, so the fixed algebra contains all of $\mathcal B(E)$. The orthogonality argument of Theorem 502.1 gives minimum dimension $2n$, attained by the identity. The score of this family tends to two as $\epsilon\to0$. $\square$

## 532. A singular support separation and the scope of the exact result

**proposition 532.1 (a Bell spectator at singular support).** Let $R,F,K$ each be qubits. Take $\sigma=|\Phi^+\rangle\langle\Phi^+|_{RF}\otimes I_K/2$ and $\rho=|\Phi^+\rangle\langle\Phi^+|_{RF}\otimes\operatorname{diag}(p,1-p)$ with $0<p<1$ and $p\ne1/2$. The least exact total environment dimension is two and the least flagged quantum width is one. Slicing the supported joint cocycles as zero-extended operators on the ambient tensor product would instead give matrix-block sizes two and two.

Proof. The retained marginals agree. Measuring $K$ in its diagonal basis and erasing $F$ produces a binary classical sector with the same loss $D(\operatorname{diag}(p,1-p)\Vert I_K/2)>0$. The joint decoder prepares the Bell state and the indicated sector of $K$. Total output dimension one would yield precisely the retained comparison and zero loss. On the support the two cocycle components distinguish the two $K$ labels. Their zero extensions have the Bell spectator factor, whose retained slices span the whole matrix algebra on $F$. The environmental star algebra generated by the slices is consequently $\mathcal B(F)\otimes\mathbb C^2$. Formula (529.1) uses the support compression of the actual Kraus overlaps, and gives the correct width in this situation. $\square$

The formulas concern exact preservation, including positive true loss and singular inputs. When an above-six instance has a bounded exact width or total dimension, Theorem 528.1 transfers its strict score, with the retained marginals and recomputed benchmark. Bounded-dimensional score localization that permits nonzero removed entropy remains open.

## 追加锚（本行以下为增补区）

## 533. Finite optimization at fixed input and quantum width

**proposition 533.1 (attained score surplus with finitely many classical sectors).** Fix the actual finite supported pair on $R\otimes E$ and a maximum output quantum width $k$. Over all physical environmental instruments of that width with arbitrary finite classical outputs, the supremum of $e_C^2-c\Delta_C$ is attained for each fixed threshold $c>0$. Some optimizer uses at most $(\dim E)^2$ classical sectors. The same sector bound attains the maximum retained relative entropy. For that objective the optimizer may use a single environment Kraus operator per sector. In particular if $k$ fails (529.1), the infimal removed entropy at this fixed input and width is strictly positive.

Proof. Pad the output of each sector to $\mathbb C^k$. A sector is specified by a CP map $G:\mathcal B(E)\to\mathcal B(\mathbb C^k)$ with positive effect $G^*(I)$, and the collection is an instrument precisely when the effects sum to identity. Write $e_G$ for its unhalved contrast with the block benchmark $\sqrt{({\rm id}\otimes G)\sigma}(B\otimes I)\sqrt{({\rm id}\otimes G)\sigma}$, and $d_G$ for the block relative entropy of the two actual subnormalized outputs. Both quantities are homogeneous of degree one in $G$, including at zero. The retained likelihood $B$ is that of the fixed whole pair.

Normalize each nonzero map by the trace of its effect. The resulting CP maps correspond to positive Choi matrices of trace one in a fixed dimension, a compact set. On this set both $e_G$ and $d_G$ are continuous, including rank changes. To see the entropy assertion, choose $L$ with $\rho\le L\sigma$ on the input. For sector outputs $A,D$ we have $A\le LD$. In $\operatorname{Tr} A\log D$, replacing the supported logarithm by $\log(D+\varepsilon I)$ has uniform error at most $L\dim(R)k\varepsilon$: use positivity of the difference on the support, $A\le LD$, and $x\log(1+\varepsilon/x)\le\varepsilon$. The term $\operatorname{Tr}A\log A$ is continuous with $0\log0=0$. This proves uniform continuity by regularization.

The convex hull of $(G^*(I),e_G,d_G)$ for normalized maps is compact in its finite real vector space. The effect normalization $\sum_jG_j^*(I)=I_E$ cuts out the fiber with effect $I_E/\dim E$ in that hull. Rescaling by $\dim E$ recovers the physical instrument and its total pair of scalar values. Thus the surplus and the entropy objective attain maxima. At a surplus optimizer with contrast $u=e_C$, the affine functional $2u e_C-c\sum_jd_{G_j}$ has a maximum there, by $v^2\ge2uv-u^2$ for all $v$. Keep this affine value nondecreasing while eliminating real dependencies among the active effects, retaining nonnegative coefficients, exactly as in the proof of (529.1). Once there are no dependencies, at most $(\dim E)^2$ terms remain. Total effect stays $I_E$, so the retained pair remains the true $P,Q$ throughout. The original nonlinear surplus cannot have fallen because of the same affine minorant. For the entropy objective first refine every sector to individual Kraus flags. Forgetting those flags is a channel and cannot increase entropy. One may now apply the same dependence elimination directly to the affine entropy objective. The last assertion follows from attainment, Theorem 528.1 and (529.1). $\square$

## 追加锚（本行以下为增补区）

## 534. Exact width for coherent acquisition across copies

For faithful $\rho,\sigma$ on $R\otimes E$, use the relative modular unitary $U_t=\rho^{it}\sigma^{-it}$. The proofs of Lemma 527.1 and Theorem 530.1 apply with $\rho$ in place of the faithful mixture. Fix a retained basis, write $U_{ab}(t)$ for its environmental blocks, and let $\mathcal A$ be their unital star algebra. Write $\mathcal B$ for the unital star algebra generated by $U_{ab}(t)U_{cd}(t)^*$ and $U_{ab}(t)^*U_{cd}(t)$ for all $a,b,c,d$ and real $t$. For the $N$-copy pair let $\mathcal A_N$ be its exact environmental algebra. The encoder may operate on the whole $E^{\otimes N}$ at once with one common joint decoder.

**theorem 534.1 (local product algebras bound the exact collective dimension).** The inclusions
$$
 \mathcal B^{\otimes N}\ \subseteq\ \mathcal A_N\ \subseteq\ \mathcal A^{\otimes N}
$$
hold for every integer $N\ge1$. The minimum total environmental dimension and flagged quantum width are each bounded below by the $N$th power of the corresponding minimal representation dimension and largest simple block size of $\mathcal B$. They are bounded above by the corresponding powers for $\mathcal A$. If $\mathcal B=\mathcal A$, these bounds coincide.

Proof. The modular unitary of the product pair is $U_t^{\otimes N}$, whose retained matrix blocks are tensor products of the single-copy blocks at the same $t$. This gives the upper inclusion. For the lower inclusion, fix a site and a product $U_{ab}(t)U_{cd}(t)^*$ on that site. On every other site choose a fixed row $i$ of $U_t$ and form the sum of products of the two tensor blocks using the same varying column $j$ there. The sum factors and each other site gives $\sum_j U_{ij}(t)U_{ij}(t)^*=I_E$. Thus the one-site desired product tensored with identities belongs to $\mathcal A_N$. Column unitarity gives the products in the reversed adjoint order. All sites generate the tensor algebra. A faithful representation of a finite algebra restricts faithfully to its subalgebra, proving the dimension comparisons by Theorem 530.1. $\square$

**corollary 534.2 (exact coherent memory on the original expander).** For the original qubit expander experiment of §518 at every $0<\epsilon<1$, the minimum exact total environmental dimension and the minimum exact flagged quantum width after $N$ copies are both $n^N$.

Proof. Here $\sigma=I/(2n)$ and $U_t=(I+\epsilon S_n)^{it}$. Since $S_n^2=I$,
$$
 U_t=\exp\big(i t\log(1-\epsilon^2)/2\big)
 \big(\cos(b t)I+i\sin(b t)S_n\big),\qquad b=\operatorname{arctanh}\epsilon>0.
$$
Differentiate $U_{ab}(t)U_{ii}(t)^*$ at zero for $a\ne b$, and $U_{11}(t)U_{22}(t)^*$ at zero. Their derivatives are respectively $ib(S_n)_{ab}$ and $ib((S_n)_{11}-(S_n)_{22})$, which belong to the finite-dimensional closed algebra $\mathcal B$. These are the retained-traceless block generators of §516. Their commutant is scalar by (516.1), so $\mathcal B=\mathcal B(E)$ by the finite-dimensional double commutant theorem. Theorem 534.1 gives the lower bound and the identity encoder attains it. This uses the same physical pairs as the critical approximate-width theorem in §519. $\square$

For comparison, if $R$ is one-dimensional and the two faithful diagonal densities have just two distinct likelihood values with unequal ratio, the $N$-copy likelihood has exactly $N+1$ values. Its algebra is commutative and the sufficient statistic is the count of one likelihood value. Theorem 530.1 gives total dimension $N+1$ and flagged width one. This verifies that the upper tensor bound in Theorem 534.1 can be strict.

## 追加锚（本行以下为增补区）

## 535. A source-exact physical quotient and its supported reference decoder

This append continues §534 at Theory pin `6feccedc7bd8e2f9ba49e8706bb3ec3dc38e3e49`, with main-repository decoder context pinned at `90789112339253a9b91369309f6d6429de354358`. It applies the spectral-overlap argument of [continuation I, Theorem 38.1 and Corollary 38.2](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#38-spectral-weights-of-the-product-source) to the actual entropy removed by an environmental quotient. The source may be correlated. The physical quotient and reset are those used in §§501 and 504–508, but the decoder theorem here assumes exact resetting of the source and does not assume a relative-order bound on the reference. The sharpness example and the conditional strictly-above-six transfer theorem have separate hypotheses.

All spaces are finite-dimensional, logarithms are natural, and trace norms are unhalved. Let $\rho,\sigma$ be densities on $R\otimes E$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Restrict the retained space to $\operatorname{supp}Q$, where $P=\operatorname{Tr}_E\rho$ and $Q=\operatorname{Tr}_E\sigma$. Set

$$
\begin{gathered}
 B=Q^{-1/2}PQ^{-1/2},\qquad W=B\otimes I_E,\qquad
 Y=\sqrt\sigma W\sqrt\sigma,\\
 e=\|\rho-Y\|_1,\qquad
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
 \tag{535.1}
\end{gathered}
$$

Choose $E=\bigoplus_j L_j\otimes M_j$ and a faithful density $\tau_j$ on every $M_j$. The environment-only channel $C$ measures the sector and traces $M_j$, with output $E'=\bigoplus_j L_j$. Its Kraus operators are the sector projections followed by $I_{L_j}\otimes\langle m|$, for an orthonormal basis of $M_j$; their adjoint products sum to $I_E$. The environment-only reset $J$ appends $\tau_j$ in sector $j$. On joint operators these maps include $\mathrm{id}_R$. Assume exactly

$$
 \rho=J(C\rho),\qquad r=C\rho,\quad s=C\sigma,\quad A=Js.
 \tag{535.2}
$$

Thus $r=\bigoplus_j r_j$, $s=\bigoplus_j s_j$ and

$$
 \rho=\bigoplus_j r_j\otimes\tau_j,\qquad
 A=\bigoplus_j s_j\otimes\tau_j.
 \tag{535.3}
$$

The joint blocks $r_j,s_j$ are subnormalized. The reference $\sigma$ may have coherences between the environmental sectors and need not have the spectator states $\tau_j$.

**lemma 535.1 (supports, true removed entropy and the actual decoder).** In (535.1)–(535.3), $\operatorname{supp}r_j\subseteq\operatorname{supp}s_j$ and $\operatorname{supp}\sigma\subseteq\operatorname{supp}A$. Use inverse powers and logarithms only on their actual supports, and extend inverse powers by zero. The actual output quantities are

$$
\begin{gathered}
 W_C=B\otimes I_{E'},\qquad Y_C=\sqrt s W_C\sqrt s,\qquad
 e_C=\|r-Y_C\|_1,\\
 \Delta_C=D(r\Vert s)-D(P\Vert Q),\qquad
 \delta=\Delta-\Delta_C
 =D(\rho\Vert\sigma)-D(r\Vert s)\ge0.
 \tag{535.4}
\end{gathered}
$$

The same original $P,Q,B$ occur at the output. Moreover

$$
\begin{aligned}
 D(\rho\Vert A)&=D(r\Vert s),\qquad
 \delta=\operatorname{Tr}\rho(\log A-\log\sigma),\\
 K:=A^{-1/2}\rho A^{-1/2}
 &=\bigoplus_j(s_j^{-1/2}r_js_j^{-1/2})\otimes I_{M_j}
 =C^*(s^{-1/2}rs^{-1/2}),\\
 \operatorname{Tr}(KA)&=\operatorname{Tr}(K\sigma)=1.
 \tag{535.5}
\end{aligned}
$$

Here the displayed identity for $K$ uses the zero extensions on each $\operatorname{supp}s_j$. Write $H_s$ for the support projection of $s$. A completed supported reference-Petz decoder is

$$
 \mathcal D_\sigma(Z)=
 \sqrt\sigma\,C^*(s^{-1/2}Zs^{-1/2})\sqrt\sigma
 +\operatorname{Tr}((I-H_s)Z)\,\zeta,
 \tag{535.6}
$$

where $\zeta$ is any fixed joint density. It is CPTP, and

$$
 \mathcal D_\sigma(r)=\sqrt\sigma K\sqrt\sigma,\qquad
 q_{\rm dec}:=\|\rho-\mathcal D_\sigma(r)\|_1.
 \tag{535.7}
$$

The completion contributes zero at $r$. Although $C,J$ act only on the environment, $\mathcal D_\sigma$ is in general a joint reference-dependent decoder.

Proof. Finite-dimensional support containment gives $\rho\le L\sigma$ for some finite $L$; applying $C$ gives $r\le Ls$. For the other containment, let $\sigma_{jj}$ be a diagonal sector compression of $\sigma$. If $u\in\ker s_j$, then
$\sum_m\langle u\otimes m,\sigma_{jj}(u\otimes m)\rangle=0$.
Every term is nonnegative. Positivity therefore makes $\sigma$ annihilate each $u\otimes m$, including all cross-sector matrix elements involving these vectors. Hence $\sigma$ is supported on $\bigoplus_j\operatorname{supp}s_j\otimes M_j=\operatorname{supp}A$, the equality using faithfulness of $\tau_j$.

The block logarithms of (535.3) give $D(\rho\Vert A)=D(r\Vert s)$: the $\log\tau_j$ terms cancel, with the original sector weights. This is the source-exact case of the Pythagoras identity proved in Theorem 504.1; no relative-order estimate is used in this cancellation. Subtracting entropies proves the trace formula for $\delta$, and data processing under $C$ proves its nonnegativity. The tensor inverse calculation gives $K$ in (535.5), so

$$
 \operatorname{Tr}(K\sigma)
 =\operatorname{Tr}(s^{-1/2}rs^{-1/2}s)=\operatorname{Tr}r=1.
$$

The same computation with $A$ gives one. The first term of (535.6) is CP and has trace $\operatorname{Tr}(H_s Z)$; its completion is CP and supplies the complementary trace. This proves the channel assertion and (535.7). No full-rank approximation is needed. $\square$

## 536. Actual lost entropy controls the source decoder

**theorem 536.1 (nonnegative real spectral weights).** Under §535, let $E_a$ and $\Pi_\lambda$ be the full spectral projections of $A$ and $\sigma$ at positive eigenvalues $a,\lambda$. Define

$$
 w(\lambda,a)=\operatorname{Re}\operatorname{Tr}(\rho\Pi_\lambda E_a),
 \qquad y(\lambda,a)=\sqrt{\lambda/a}.
 \tag{536.1}
$$

If every $w(\lambda,a)\ge0$, then

$$
 q_{\rm dec}^2\le4(1-e^{-\delta})\le4\delta.
 \tag{536.2}
$$

The sufficient condition $[r,s]=0$ guarantees these nonnegative weights. It imposes neither $[P,Q]=0$ nor $[\sigma,W]=0$. The bound is independent of all dimensions, spectral floors and retained likelihood norms.

Proof. Zero-eigenvalue weights vanish by the support containments in Lemma 535.1. Full spectral projections already account for multiplicity. Summing the positive-spectrum weights and their logarithmic moment gives

$$
 \sum_{\lambda,a}w(\lambda,a)=1,\qquad
 \sum_{\lambda,a}w(\lambda,a)\log y(\lambda,a)=-\delta/2.
 \tag{536.3}
$$

Indeed the second sum is $\tfrac12\operatorname{Tr}\rho(\log\sigma-\log A)$. Define the Hilbert–Schmidt amplitudes

$$
 N=\sqrt A\sqrt K,\qquad M=\sqrt\sigma\sqrt K.
$$

They have squared norms $\operatorname{Tr}(KA)=\operatorname{Tr}(K\sigma)=1$ and Gram states $NN^*=\rho$, $MM^*=\mathcal D_\sigma(r)$. Their overlap $z=\operatorname{Tr}(N^*M)$ has real part

$$
\begin{aligned}
 \gamma:=\operatorname{Re}z
 &=\operatorname{Re}\operatorname{Tr}(K\sqrt A\sqrt\sigma)\\
 &=\operatorname{Re}\operatorname{Tr}(\rho\sqrt\sigma A^{-1/2})
 =\sum_{\lambda,a}w(\lambda,a)y(\lambda,a).
 \tag{536.4}
\end{aligned}
$$

For nonnegative weights, scalar Jensen and (536.3) give $\gamma\ge e^{-\delta/2}$. Vectorizing $N,M$ gives unit purifications of their Gram states. The trace distance of these pure states is $2\sqrt{1-|z|^2}$, and partial trace contracts trace norm. Thus $q_{\rm dec}^2\le4(1-|z|^2)\le4(1-e^{-\delta})$. The last inequality in (536.2) follows from $1-e^{-\delta}\le\delta$.

If $[r,s]=0$, (535.3) implies $[\rho,A]=0$. Consequently $E_a\rho$ is positive, and $w(\lambda,a)=\operatorname{Tr}(\Pi_\lambda E_a\rho)\ge0$. This is the same positive-weight mechanism as continuation I, Theorem 38.1, now with the genuine quotient loss $\delta$ and its actual source decoder. $\square$

## 537. A conditional debit for signed spectral weights

**theorem 537.1 (signed-weight control).** Retain §535 without requiring nonnegative weights. With (536.1), put

$$
 c=e^{-\delta/2},\qquad g(z)=z-1-\log z,\qquad
 N_-=\sum_{w(\lambda,a)<0}|w(\lambda,a)|\,
             g\big(y(\lambda,a)/c\big).
 \tag{537.1}
$$

Then, with $u_+=\max(u,0)$,

$$
 q_{\rm dec}^2\le4\left[1-e^{-\delta}(1-N_-)_+^2\right].
 \tag{537.2}
$$

In particular, for any $\nu\ge0$, the additional actual budget $N_-\le\nu\delta$ implies

$$
 q_{\rm dec}\le2\sqrt{(1+2\nu)\delta}.
 \tag{537.3}
$$

Proof. The moment identities (536.3)–(536.4) still hold for signed weights. They give $\sum w\log(y/c)=0$ and hence

$$
 \sum w g(y/c)=\gamma/c-1\ge-N_-.
 \tag{537.4}
$$

Here $g\ge0$, so discarding the nonnegative-weight contribution proves the inequality. If $N_-<1$, then $\gamma\ge c(1-N_-)>0$ and $|z|\ge c(1-N_-)$. If $N_-\ge1$, use $|z|\ge0$. Thus in both cases $|z|\ge c(1-N_-)_+$, and the same purification argument proves (537.2). No nonnegative lower bound on the real overlap is asserted when $N_-\ge1$.

If $\nu\delta\le1$, then

$$
 1-e^{-\delta}(1-\nu\delta)^2
 \le (1-e^{-\delta})+1-(1-\nu\delta)^2
 \le(1+2\nu)\delta.
$$

If $\nu\delta>1$, the trivial $q_{\rm dec}\le2$ suffices for (537.3). This reuses the signed $g$-debit calculation of continuation I, Corollary 38.2. Source exactness alone supplies no uniform bound on $N_-/\delta$; the budget in (537.3) remains an independent hypothesis. $\square$

## 538. Reverse benchmark transitivity and genuinely strict transfer

**lemma 538.1 (supported reverse benchmark identity).** The completed decoder (535.6) satisfies

$$
 \mathcal D_\sigma(Y_C)=Y,\qquad e_C\ge e-q_{\rm dec}.
 \tag{538.1}
$$

Proof. This is the benchmark transitivity used in Theorem 528.1, with its support factors made explicit. Let $V_i=I_R\otimes C_i$ be the physical quotient Kraus operators. Since $s=\sum_iV_i\sigma V_i^*$, positivity implies

$$
 (I-H_s)V_i\sqrt\sigma=0\quad\text{for every }i.
$$

The supported cancellation is $s^{-1/2}Y_Cs^{-1/2}=H_s W_C H_s$. Therefore

$$
\begin{aligned}
 \mathcal D_\sigma(Y_C)
 &=\sum_i\sqrt\sigma V_i^*H_s W_C H_sV_i\sqrt\sigma\\
 &=\sqrt\sigma C^*(W_C)\sqrt\sigma
 =\sqrt\sigma W\sqrt\sigma=Y.
 \tag{538.2}
\end{aligned}
$$

The completion term vanishes because $Y_C$ is supported on $H_s$. Environmental unitality gives $C^*(W_C)=W$. Contractivity yields $\|\mathcal D_\sigma(r)-Y\|_1\le e_C$; the triangle inequality proves (538.1). The proof uses reverse recovery of the benchmark and does not assert the generally false forward identity $C(Y)=Y_C$. $\square$

**theorem 538.2 (conditional above-six implication).** Suppose the original physical source satisfies

$$
 \Delta>0,\qquad e^2>(6+\eta)\Delta,\qquad \eta>0.
 \tag{538.3}
$$

Assume source exactness as in §535 and the signed-weight budget $N_-\le\nu\delta$. Define $\epsilon_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. If

$$
 \frac{\delta}{\Delta}
 \le\frac{\epsilon_\eta^2}{4(1+2\nu)},
 \tag{538.4}
$$

then the actual recomputed output has

$$
 \Delta_C>0,\qquad \frac{e_C^2}{\Delta_C}>6+\eta/2.
 \tag{538.5}
$$

For nonnegative spectral weights one may take $\nu=0$.

Proof. Lemma 538.1 and (537.3) give

$$
\begin{aligned}
 e_C&\ge e-2\sqrt{(1+2\nu)\delta}\\
 &>\sqrt{(6+\eta)\Delta}-\epsilon_\eta\sqrt\Delta
 =\sqrt{(6+\eta/2)\Delta}>0.
\end{aligned}
$$

Physical data processing gives $0\le\Delta_C=\Delta-\delta\le\Delta$. If $\Delta_C=0$, equality for the supported partial trace from $R\otimes E'$ to $R$ forces $r=Y_C$, so $e_C=0$, a contradiction. This is the supported equality step already used in Theorem 506.1 and Corollary 510.2. Division by the actual positive output loss proves (538.5). $\square$

Consequently, for any sequence of genuinely strict sources with a fixed margin $\eta>0$, bounded $\nu$ and $\delta=o(\Delta)$, these source-exact quotients transfer strictness eventually. There is no bound on $\|B\|$, sector count or discarded dimension in this implication. It neither constructs such a quotient for every strict source nor supplies an above-six source. Uniform quotient selection and uniform signed-weight control remain outstanding.

## 539. A faithful physical family and its exact source decoder error

Let $R,L,G$ be qubits, with $R$ retained, $L$ retained by the environmental quotient and $G$ a discarded classical sign bit. For $0<b,h\le1/4$, set

$$
\begin{gathered}
 c_b=\frac{1-b^2}{1+b^2},\qquad s_b=\frac{2b}{1+b^2},\qquad
 U_b=\begin{pmatrix}c_b&-s_b\\s_b&c_b\end{pmatrix},\\
 F_b=I_R\otimes|0\rangle\langle0|_L
       +U_b\otimes|1\rangle\langle1|_L,\\
 D_s=\operatorname{diag}\left(\frac b2,\frac b2,
                          \frac{1-b}2,\frac{1-b}2\right),\qquad
 D_r=\operatorname{diag}\left(\frac13,\frac16,\frac16,\frac13\right),\\
 X_{01}=|00\rangle\langle01|+|01\rangle\langle00|,\\
 s=F_bD_sF_b^*,\quad r=F_bD_rF_b^*,\quad
 H_b=\frac b2 F_bX_{01}F_b^*,\quad T_\pm=s\pm hH_b.
 \tag{539.1}
\end{gathered}
$$

The coordinate order in $D_s,D_r$ is retained-first $00,01,10,11$ on $R\otimes L$. On $R\otimes L\otimes G$ take

$$
 \rho=r\otimes I_G/2,\qquad
 \sigma=\tfrac12T_+\otimes|+\rangle\langle+|_G
       +\tfrac12T_-\otimes|-\rangle\langle-|_G,
 \tag{539.2}
$$

where $|+\rangle,|-\rangle$ are just the two orthonormal classical labels. Let $C$ trace $G$, and $J$ append $I_G/2$. Then $C\rho=r$, $C\sigma=s$, $A=s\otimes I_G/2$ and $\rho=Jr$ exactly.

**proposition 539.1 (faithfulness and the exact square-root debit).** Both physical inputs in (539.2) are faithful, $[r,s]=0$, and

$$
 \delta=-\frac14\log(1-h^2),\qquad
 q_{\rm dec}^2=\frac{h^2}{4}
                +\frac{(1-\sqrt{1-h^2})^2}{36}.
 \tag{539.3}
$$

Proof. Unitary conjugation by $F_b$ preserves the diagonal spectra of $r,s$ and gives their commutation. The eigenvalues of $\rho$ are those of $D_r/2$, each repeated for the two signs. The rare two-dimensional cell of each $T_\pm/2$ has eigenvalues $b(1+h)/4,b(1-h)/4$; its other two eigenvalues are $(1-b)/4$. Thus all eight eigenvalues of each input are positive, and both traces equal one.

Work in the $F_b$ eigen-coordinates on $R\otimes L$. Only the first two coordinates vary with $h$. On this rare cell write

$$
 R_0=\operatorname{diag}(1/3,1/6),\qquad
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 v=\sqrt{1-h^2}.
$$

Here the quotient reference is $(b/2)I_2$, its source is $R_0$, and the sign reference blocks are $(b/4)(I_2\pm hX)$. Since

$$
 \log(I_2\pm hX)=\tfrac12\log(1-h^2)I_2
                   \pm\operatorname{arctanh}(h)X,
$$

the logarithmic terms odd in $X$ have zero expectation in $R_0$. Summing the two sign blocks of source $R_0/2$, of total rare mass $\operatorname{Tr}R_0=1/2$, gives $\delta=-\log(1-h^2)/4$. All remaining coordinates cancel exactly.

The supported decoder is (535.6), not the reset $J$. Its rare core likelihood is $(2/b)R_0$. Write the positive roots

$$
 S_\pm=\sqrt{I_2\pm hX}=aI_2\pm dX,
 \quad a^2=\frac{1+v}{2},\quad d^2=\frac{1-v}{2},\quad 2ad=h.
$$

In each sign block the decoded rare matrix is $S_\pm R_0S_\pm/2$. Direct multiplication gives

$$
 R_0-S_\pm R_0S_\pm
 =\begin{pmatrix}
 (1-v)/12&\mp h/4\\
 \mp h/4&-(1-v)/12
 \end{pmatrix}.
 \tag{539.4}
$$

Its eigenvalues are $\pm\sqrt{(1-v)^2/144+h^2/16}$. The actual source residual in each sign is half this matrix; adding the two sign trace norms gives

$$
 q_{\rm dec}=2\sqrt{(1-v)^2/144+h^2/16}.
$$

On the other two core coordinates the decoder recovers the source exactly. Squaring proves (539.3), including all physical block weights. $\square$

## 540. Exact noncommuting marginals, positive output loss and its limit

**proposition 540.1 (marginal and output-loss calculation).** For (539.1)–(539.2), the original physical retained marginals, independent of $h$, are

$$
\begin{aligned}
 P&=\operatorname{diag}(1/3,1/6)
       +U_b\operatorname{diag}(1/6,1/3)U_b^*,\\
 Q&=\operatorname{diag}(b/2,(1-b)/2)
       +U_b\operatorname{diag}(b/2,(1-b)/2)U_b^*.
 \tag{540.1}
\end{aligned}
$$

They satisfy

$$
\begin{gathered}
 [P,Q]_{01}=-\frac{(1-2b)c_bs_b}{6}\ne0,\qquad
 p_\pm:=\lambda_\pm(P)=\frac12\pm\frac{s_b}{6},\\
 q_b:=\lambda_{\min}(Q)=\frac{1-(1-2b)c_b}{2}
       =\frac{b(1+b-b^2)}{1+b^2}=b+O(b^2),\\
 P=I_R/2+O(b),\qquad \|B\|\sim\frac1{2b}\longrightarrow\infty.
 \tag{540.2}
\end{gathered}
$$

The true output loss is positive for every $0<b,h\le1/4$. With $d_0=\tfrac53\log2-\log3>0$, it has the explicit formula and asymptotics

$$
\begin{aligned}
 \Delta_C={}&\frac23\log2-\log3
       -\big(p_+\log p_++p_-\log p_-\big)
       +\frac12\log\frac{q_b(1-q_b)}{b(1-b)},\\
 \Delta_C={}&d_0+b/2+O(b^2),\qquad
 D(P\Vert Q)=-\tfrac12\log b-\log2+O(b^2).
 \tag{540.3}
\end{aligned}
$$

Proof. Tracing the physical sign bit first cancels the two perturbations, so it suffices to trace $r,s$ over $L$. This gives (540.1), without modifying either marginal. Let $Z=\operatorname{diag}(1,-1)$ and $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. Direct multiplication gives

$$
 P=\tfrac12I+\tfrac16(s_b^2Z-c_bs_bX),\qquad
 Q=\tfrac12I-\tfrac12(1-2b)c_b(c_bZ+s_bX).
 \tag{540.4}
$$

These formulas prove the commutator and eigenvalues in (540.2). More explicitly, the rotation

$$
 V_b=\frac1{\sqrt{1+b^2}}\begin{pmatrix}1&-b\\b&1\end{pmatrix}
$$

gives the exact simultaneous coordinate descriptions

$$
\begin{gathered}
 V_b^*QV_b=\operatorname{diag}(q_b,1-q_b),\qquad
 V_b^*PV_b=\begin{pmatrix}1/2&-s_b/6\\-s_b/6&1/2\end{pmatrix},\\
 V_b^*BV_b=
 \begin{pmatrix}
 1/(2q_b)&-s_b/(6\sqrt{q_b(1-q_b)})\\
 -s_b/(6\sqrt{q_b(1-q_b)})&1/(2(1-q_b))
 \end{pmatrix}.
 \tag{540.5}
\end{gathered}
$$

The off-diagonal entry of the last matrix is $O(\sqrt b)$, its upper diagonal entry is $1/(2b)+O(1)$, and its lower one is $1/2+O(b)$. This proves the likelihood asymptotic. In particular, this is not a hidden bounded-likelihood example.

Because $r,s$ commute with the spectra in (539.1), their relative entropy is exactly

$$
 D(r\Vert s)=\frac23\log2-\log3-\frac12\log(b(1-b)).
 \tag{540.6}
$$

The two diagonal entries of $V_b^*PV_b$ are exactly $1/2$, so

$$
 D(P\Vert Q)=p_+\log p_++p_-\log p_-
                   -\tfrac12\log(q_b(1-q_b)).
 \tag{540.7}
$$

Subtracting (540.7) from (540.6) proves the first line of (540.3). The exact determinant ratio is

$$
 \frac{q_b(1-q_b)}{b(1-b)}
 =1+\frac{b(1-2b)^2}{(1-b)(1+b^2)^2}
 =1+b+O(b^2).
 \tag{540.8}
$$

Also $p_+\log p_++p_-\log p_-=-\log2+O(b^2)$ and $q_b(1-q_b)=b+O(b^3)$. These give both expansions in (540.3), displaying the cancellation of the diverging marginal relative entropy.

For strict positivity at every stated $b$, suppose $\Delta_C=0$. Supported Petz equality for the partial trace over $L$ gives $r=Y_C$. Reorder into the two $L$ blocks and put $D_b=\operatorname{diag}(b/2,(1-b)/2)$. The $L=0$ block forces

$$
 B=\operatorname{diag}\left(\frac{2}{3b},\frac1{3(1-b)}\right),
$$

whereas the $L=1$ block forces

$$
 U_b^*BU_b=\operatorname{diag}\left(\frac1{3b},\frac2{3(1-b)}\right).
$$

Their traces could agree only at $b=1/2$, outside the parameter range. Thus equality is impossible, and data processing implies $\Delta_C>0$. $\square$

## 541. Complete benchmark asymptotics and sharp square-root order

**proposition 541.1 (the faithful sharpness family at diverging likelihood).** In §539,

$$
 e_C=\frac13+O(\sqrt b),\qquad
 |e-e_C|\le\frac{4h}{\sqrt{1-h}}.
 \tag{541.1}
$$

Along $h=t$, $b=t^4$ as $t\downarrow0$, all inputs are faithful, $[P,Q]\ne0$, $\Delta_C>0$, and

$$
\begin{gathered}
 \|B\|\sim\frac1{2t^4},\qquad
 \delta=\frac{t^2}{4}+O(t^4),\qquad
 q_{\rm dec}^2=\frac{t^2}{4}+O(t^4),\qquad
 \frac{q_{\rm dec}}{\sqrt\delta}\longrightarrow1,\\
 \Delta_C=d_0+\frac{t^4}{2}+O(t^8),\qquad
 \Delta=\Delta_C+\delta=d_0+\frac{t^2}{4}+O(t^4),\\
 e_C\longrightarrow\frac13,\qquad e\longrightarrow\frac13,\qquad
 \frac{e^2}{\Delta},\ \frac{e_C^2}{\Delta_C}
       \longrightarrow\frac1{9d_0}<2.
 \tag{541.2}
\end{gathered}
$$

Thus a uniform improvement $q_{\rm dec}=o(\sqrt\delta)$ is impossible even in the faithful source-exact subclass with nonnegative spectral weights, positive output loss and diverging retained likelihood. This is sharpness of the square-root order, not a claim that the coefficient four in (536.2) is optimal.

Proof. In $L$-block order, with $D_b$ as in the proof of Proposition 540.1 and $R_0=\operatorname{diag}(1/3,1/6)$, $R_1=\operatorname{diag}(1/6,1/3)$, the actual output source and recomputed benchmark are

$$
\begin{aligned}
 r&=R_0\oplus U_bR_1U_b^*,\\
 Y_C&=Z_0\oplus Z_1,\\
 Z_0&=\sqrt{D_b}B\sqrt{D_b},\\
 Z_1&=U_b\sqrt{D_b}(U_b^*BU_b)\sqrt{D_b}U_b^*.
 \tag{541.3}
\end{aligned}
$$

To evaluate these blocks without a false continuity assertion at singular $Q$, use (540.5). Since $V_b=I+O(b)$, in the original retained coordinates

$$
 B_{00}=\frac1{2b}+O(1),\quad
 B_{11}=\frac12+O(b),\quad B_{01}=O(1).
 \tag{541.4}
$$

The same three estimates hold for $U_b^*BU_b$, since $U_b=I+O(b)$. Multiplication by $\sqrt{D_b}$ gives diagonal entries $1/4+O(b)$ and off-diagonal entries $O(\sqrt b)$. Consequently $Z_0=I_2/4+O(\sqrt b)$ and $Z_1=I_2/4+O(\sqrt b)$ in operator norm. Formula (541.3) and finite-dimensional trace-norm continuity now give

$$
 e_C=\|R_0-I_2/4\|_1+\|R_1-I_2/4\|_1+O(\sqrt b)
     =\frac16+\frac16+O(\sqrt b).
$$

For the input benchmark, $-s\le H_b\le s$ in (539.1), so

$$
 (1-h)A\le\sigma\le(1+h)A.
$$

There is one quotient sector, with core reference rank four. Apply the likelihood-weighted amplitude bound proved in §505, Theorem 505.2, with its rank parameter equal to four and relative-order parameter $h$. It gives

$$
 \|Y-JY_C\|_1\le2\sqrt{\frac{4h^2}{1-h}}
                   =\frac{4h}{\sqrt{1-h}}.
 \tag{541.5}
$$

Because $\rho=Jr$ and appending a density preserves the trace norm of a Hermitian operator, $\|\rho-JY_C\|_1=e_C$. The reverse triangle inequality proves the second part of (541.1). This separate benchmark comparison is essential: the one-sided decoder inequality (538.1) alone would not prove $e-e_C\to0$.

The expansions of (539.3) give $\delta=t^2/4+O(t^4)$ and $q_{\rm dec}^2=t^2/4+O(t^4)$. Proposition 540.1 gives the likelihood and loss expansions in (541.2); (541.1) gives the two residual limits. Finally

$$
 d_0=D\big((2/3,1/3)\Vert(1/2,1/2)\big)>1/18.
$$

For this strict binary Pinsker inequality, the second derivative of $D((u,1-u)\Vert(1/2,1/2))$ is $1/[u(1-u)]\ge4$, strictly larger away from $u=1/2$; integration from $1/2$ to $2/3$ gives $d_0>2(1/6)^2$. Hence $1/(9d_0)<2$. This completes the sharpness derivation and the actual input/output score calculation. $\square$

The sequence in (541.2) has $\delta=o(\Delta)$ and nonnegative weights, but both scores are eventually below two. This sharpness argument supplies no strictly-above-six source for (538.3), no obstruction to every environmental encoder, and no resolution of the unrestricted retained-qubit question $C(2)\le6$. Theorem 538.2 concerns an already strict physical source satisfying its own quotient and weight hypotheses. Diverging retained likelihood alone is not an additional small-lost-entropy decoder obstruction in that stated class; choosing suitable quotients for arbitrary strict sources remains open.

The mathematical source is the [source-exact quotient proof](petz-source-exact-quotient-evidence/proof.txt); the [Pro audit](petz-source-exact-quotient-evidence/petz-oracle-answer.txt) checks its central decoder, signed-weight, strict-transfer and rare-cell calculations and requests the explicit asymptotics supplied above. The scalar spectral-weight and signed-debit methods are inherited from continuation I, Theorem 38.1 and Corollary 38.2, with the fidelity precedent in [base Theorem 37.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#37-ordinary-petz-fidelity-for-blocks-with-distinct-environment-labels). The entropy cancellation, benchmark amplitude comparison and supported zero-loss step reuse the proofs of [VI Theorem 504.1](#504-any-proposed-multiplicity-quotient-exact-pythagoras-and-source-stability), [Theorem 505.2](#505-weighted-resolvent-control-of-the-recomputed-ordinary-benchmark) and [Theorem 506.1](#506-strict-score-budgets-and-one-common-environment-only-collective-decoder), respectively; [VI Theorem 528.1](#528-a-finite-test-for-the-prescribed-environmental-encoder) supplies the earlier benchmark-transitivity context. The [portable replay](petz-source-exact-quotient-evidence/portable-replay.py) and its [saved output](petz-source-exact-quotient-evidence/portable-replay.json) distinguish exact algebraic identities from finite high-precision physical checks. The quantified statements and limits are proved here analytically. This append makes no Lean or kernel-verification claim.

## 追加锚（本行以下为增补区）
