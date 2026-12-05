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
