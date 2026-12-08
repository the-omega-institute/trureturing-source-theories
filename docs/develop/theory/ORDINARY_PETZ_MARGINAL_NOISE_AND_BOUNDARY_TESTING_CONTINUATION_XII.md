# Ordinary Petz marginal noise and boundary testing — continuation XII

> The atomizer is `generic-v1`. This volume contains ordinary mathematical proofs. The main library records their formalization and freezing. New sections follow the final append anchor.

This continuation starts at §907 and uses the physical conventions and scalar integrals of Continuation XI at Theory revision `fa71f2c56a66464183d46dd5110a89e72fd650a8`. The results below are deductions from the supported relative-entropy and square-root calculations in that volume. [Continuation XI](https://github.com/the-omega-institute/trureturing-source-theories/blob/fa71f2c56a66464183d46dd5110a89e72fd650a8/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XI.md)

## 907. The forward Schur energy on the actual singular support

**Theorem 907.1 (Coefficient four with one main flag and zero source cross block).** Let $h^2=s$, $c=1-r$ and $Q=\operatorname{diag}(1,s)/(1+s)$. Consider a finite joint reference $B=\mathcal B/(1+s)$ with actual retained marginal $Q$ and main and tail blocks
$$
\mathcal B=\begin{pmatrix}M&V\\V^*&N\end{pmatrix},\qquad
M=c\operatorname{diag}(1,s),\qquad V=t\sqrt s\binom{G}{F}.
$$
The main environment has one flag. The two retained diagonal blocks of $N$ are $A_0,sB_0$ with $\operatorname{Tr}A_0=\operatorname{Tr}B_0=r$. The tail has actual retained marginal $rQ$ after division by $1+s$. The row $F$ is on physical high tail coordinates, the row $G$ is on physical low tail coordinates, and both annihilate $\ker N$. Let $A=A_M\oplus A_T$ be a source with $\operatorname{Tr}A_T=r$, supported on $B$, and with retained marginal $P$ in a fixed compact set of faithful qubit densities. Write $L$ for the low retained unit vector, $p=\langle L,PL\rangle$, $\Delta=D(A\Vert B)-D(P\Vert Q)$, and $e=\|A-\mathcal R_B(P)\|_1$ for the actual ordinary Petz error. Suppose $r,s\to0$, $r=O(s)$ and
$$
\eta=\|M^{-1/2}VN^{-1/2}\|_2=o\!\left(\min\{1,\sqrt{s\log(1/r)}\}\right),
$$
using the supported inverse. Then $e^2\le(4\|PL\|^2/p+o(1))\Delta$ uniformly on positive loss, in particular $\limsup e^2/\Delta\le4$. For any common reference in this class the actual product Petz channel has normalized trace-distance error at most $\sqrt{1-(1-C\Delta_*)_+^{2m}}$ on $m$ copies, where $\Delta_*=\sup_P\Delta$. The forward channel is the exact partial trace.

*Proof.* Work on the common reference support of $\mathcal B$ and $M\oplus N$, which coincide for $\eta<1$ by the relative Schur bound. Let $\bar B=(M\oplus N)/(1+s)$ and $\bar\Delta=D(A\Vert\bar B)-D(P\Vert Q)$. If $P_M=A_M/c$ and $P_T=\operatorname{Tr}_{\rm env}(A_T)/r$, splitting the relative entropy gives
$$
\bar\Delta=cD(P_M\Vert P)+rD(P_T\Vert P)
+r\big[D(A_T/r\Vert B_T/r)-D(P_T\Vert Q)\big],\qquad B_T=N/(1+s).
$$
All three contributions are nonnegative. In particular $P_M=P+O(r)$ and $c\|P_M-P\|_1\le C\sqrt{r\bar\Delta}$ by the retained mass identity and Pinsker on the second contribution. With zero cross block the Gibbs control in §889 gives $\|\sqrt{A_T}-\sqrt P Q^{-1/2}\sqrt{B_T}\|_2^2\le C\bar\Delta$. Indeed its entropy term is exactly the last two contributions in the displayed split. The supported version follows by faithful mixing at the same tail marginal and passing to the limit as in §905. By Schatten Hölder the tail Gram states differ by $O(\sqrt{r\bar\Delta})$, since both tail factors have squared norm $r$. The main purification factors differ by $O(\sqrt{r\bar\Delta})$ by the compact spectral floor. Thus the baseline trace residual is $O(\sqrt{r\bar\Delta})$, and the squared distance of its purification factor from a source purification is $O(\bar\Delta)$.

Write $R_M=(M+\xi I)^{-1}$ and $R_N=(N+\xi I)^{-1}$ on the positive supports. In the difference of log traces from $\bar B$ to $B$, the off-diagonal resolvent entries pair with zero source entries. The main diagonal increment is at least $R_M V R_N V^* R_M$ and the tail diagonal increment is positive. These are the inverse Schur identities, or the diagonal terms in the relative Neumann series in $V$. Hence $\Delta-\bar\Delta$ is bounded below by the integrated main quadratic with metric $A_M$. In an eigenbasis of $N$ with positive eigenvalues $\beta$, let $T_f,T_g$ be the diagonal forward and reverse pieces of that quadratic. The same metric is used in both. For example, with $I(y,z)=z\int_0^\infty ((y+\xi)(z+\xi)^2)^{-1}\,d\xi$, the forward term on any set $J$ of columns is
$$
T_{f,J}=t^2(P_M)_{LL}\sum_{\beta\in J}|F_\beta|^2 I(\beta,cs).
$$
The reverse corresponding integrand is $c(P_M)_{HH} t^2s |G_\beta|^2/[(c+\xi)^2(\beta+\xi)]$. Put $\ell=\log(1/r)$ and $d_0=\sqrt\ell$. Split only the actual positive spectral columns at $\beta=s e^{-d_0}$, using subscripts $S,D$ for shallow and deep. Since $N\le2\operatorname{diag}(A_0,sB_0)$, integrating the reverse term between $2r$ and a fixed positive constant gives $T_g\ge c_0t^2s\ell\|G\|^2$. Integrating the forward term on each deep column up to $cs$ gives $T_{f,D}\ge c_0d_0 t^2\|F_D\|^2/s$.

The metric $A_M$ has a uniform floor. On deep columns its full quadratic, including its mixed term, dominates a fixed positive multiple of both diagonal pieces. For shallow columns put $z=cs$ and use the profile $z/(z+\xi)$ for the forward row. The pointwise reverse profile is bounded by one. The square of the first profile integral against $(\beta+\xi)^{-1}d\xi$, divided by its second profile integral, is bounded by $2+\log_+(z/\beta)$ by the scalar formula of §896. Thus the absolute shallow mixed term, summed by Cauchy–Schwarz, is at most $C\sqrt{(1+d_0)T_{f,S}}\,t\sqrt s\,\|G\|$. Using the full $T_g$ bound and $d_0=o(\ell)$, this costs $o(T_{f,S}+T_g)$. Together the two parts give
$$
\Delta\ge\bar\Delta+(1-o(1))T_{f,S}+c_1(T_{f,D}+T_g)
$$
with $c_1>0$. All the spectral pieces are on the actual support.

For the recovery, use $R=M\oplus N$ and the linear term $Y$ of $\sqrt{\mathcal B}$ at $R$. Write $Y_f,Y_g$ for its two bridge contributions. Apply the commuting row weight $W_0=\operatorname{diag}(1,h^{-1})\oplus h^{-1}I$. Its conversion to the actual weight $R_h=Q^{-1/2}/\sqrt{1+s}$ is contractive. The relative square-root estimate of §879 gives
$$
\|W_0(\sqrt{\mathcal B}-\sqrt R-Y)\|_2
 \le C\eta\big(\|W_0Y_f\|_2+\|W_0Y_g\|_2\big).
$$
On an actual tail eigenvector the forward denominator is $\sqrt{cs}+\sqrt\beta$ and the reverse denominator is $\sqrt c+\sqrt\beta$. By Lemma 864.2 the weighted forward term is $O(\sqrt{T_f})$, its deep part is $O(\sqrt{T_{f,D}/d_0})$, and the weighted reverse term is $O(t\|G\|)=O(\sqrt{T_g/(s\ell)})$. Independently both weighted terms have absolute norm $O(\eta)$. For the forward term use $t\|F N^{-1/2}\|\le C\eta$ and the denominator at least $\sqrt\beta$. For the reverse term use $th\|G N^{-1/2}\|\le C\eta$ and $\|N\|=O(r)=O(s)$. Consequently the weighted remainder and the quadratic Gram term are $o(\sqrt\Delta)$ by the rate for $\eta$.

In the linear Gram term the baseline normalized tail factor has operator norm $O(\sqrt r)$ by the upper bound on $N$. The reverse main-row term carries a factor $h$ and the reverse tail-row term meets that baseline tail factor. Their combined trace norm is $O((h+\sqrt r)t\|G\|)=o(\sqrt{T_g})$ by $r=O(s)$ and $\ell\to\infty$. The relevant products have rank bounded by the main dimension. The forward tail-row term is negligible for the same reason. In the remaining shallow main-row term the baseline normalized main block is $\sqrt c\,I$. Its full trace norm, including its adjoint, is
$$
2\sqrt c\,\|PL\|\,t\left(\sum_{\beta\in S}
 \frac{|F_\beta|^2}{(\sqrt{cs}+\sqrt\beta)^2}\right)^{1/2}.
$$
Lemma 864.2 bounds its square by $4c\|PL\|^2 T_{f,S}/(P_M)_{LL}$. Add the $o(\sqrt\Delta)$ terms and the baseline trace residual. This gives the coefficient in the theorem.

For the product bound remove the reverse tail-row main-column block of the normalized recovery factor by the unitary row rotation of §897. The main factor has a fixed singular-value floor after normalization by $P$. The skew-adjoint generator has norm $O(t\|G\|)=O(\eta)$. Its opposite block after multiplying the baseline is $O(\sqrt r\,t\|G\|)=o(\sqrt{T_g})$. All quadratic rotation errors are $O(\eta)(\sqrt{T_f}+t\|G\|)=o(\sqrt\Delta)$, as for the weighted remainder. Thus the rotated recovery factor is within $O(\sqrt\Delta)$ of the baseline in Hilbert–Schmidt norm. Its Gram state is the original ordinary return. Combining this with the baseline source purification bound and tensorizing their overlaps proves the common-channel estimate. $\square$

**Proposition 907.2 (An active singular tail with divergent completion cost and nonzero limiting score).** There is a fixed finite-dimensional family in Theorem 907.1 for which every split $E$ reducing $D=\operatorname{diag}(A_0,sB_0)$ and the retained projections and containing the two bridge inputs, and every supported completion $H\le CD$ of §905 for any fixed $C$, incurs $b+b_E=\Omega(n)$, with $\log(1/s)=\log(1/r)=\sqrt n$. The forward bridge on the same coupled singular tail supplies a nonzero leading residual. More precisely, take $P=\operatorname{diag}(p_H,p_L)$ faithful and fixed, and put $a=1/8$. With the convention for $I$ above,
$$
\lim\frac e t=\frac{2p_L\sqrt a}{1+\sqrt a},\qquad
\lim\frac{\Delta}{t^2}
 =a\big[p_L I(a,1)+p_H I(1,a)\big]>0 .
$$
The reference is common to all such sources, and both limits are uniform on compact faithful diagonal sets.

*Proof.* Take $r=s=t=e^{-\sqrt n}$, $d=\epsilon=2^{-n}$ and $\alpha=r/8$. Use disjoint environment labels $X_0,X_1,X_2,Y_0,Y_1$ and a star label in the tail. The coupled block is on the high $X$ and low $Y$ coordinates. There its two physical diagonals are $D_H=\alpha\operatorname{diag}(d,d\epsilon,1)$ and $D_L=\alpha\operatorname{diag}(d,d\epsilon)$. Put $u=(1,1,d)^T$, $v=(\sqrt{1+d},1)^T$, and $m=u^*D_Hu=v^*D_Lv=\alpha d(1+d+\epsilon)$. Use off-diagonal $D_Huv^*D_L/m$. Whitening by the physical diagonal gives an identity with one saturated rank-one cross block, so this matrix $N$ is positive with the single kernel line generated by $k=(u,-v)$. The zero coherence trace follows from the disjoint labels. On high $Y$ put equal fillers with total conditional mass $r/8$, and do the same on low $X$. Give the two star coordinates the remaining conditional masses so that each conditional has trace $r$. These masses are positive and of order $r$. The only tail coherence is the stated coupled block.

The high forward row is $F=\sqrt\alpha(-2d,d,1)$ on $X$, and the reverse row $G$ is the square root of the isolated low star conditional mass. The forward row annihilates $k$, and the physical weighted norm $\|F D_H^{-1/2}\|$ is bounded. Its supported inverse norm against $N$ is bounded by the same norm. Indeed the whitened column $D^{-1/2}F^*$ is orthogonal to the white kernel $D^{1/2}k$, and the whitened matrix on its support has eigenvalues at least one. Solving the linear equation in those coordinates gives the claimed quadratic inverse bound. The reverse supported inverse is immediate on the isolated low star. Thus $\eta=O(t)$, giving positivity with the same support and both exact reference marginal and rate hypotheses. The bridge joins different environment flags and has zero retained trace.

All $X$ coordinates have distinct high conditional eigenvalues, separated from the padded high $Y$ and star values. Each occurs in $F$, so any allowed $E$ contains them all. The inactive compression is then physically diagonal. On the normalized line of $k$ the shorted eigenvalue is of order $\alpha d\epsilon$ by its inverse moment. The log expectation of $D$ is $\log\alpha+\log d+\big(1/2+O(d)\big)\log\epsilon+O(d^2|\log d|)$ there, since its squared weight on the deepest pair is $2/(4+d+d^2)$ and on the shallow coordinate is $d^2/(4+d+d^2)$. Thus the shorted Jensen gap is $\tfrac12\log(1/\epsilon)-O(1)$. Proposition 906.1 applies to every allowed split and proves the asserted growth.

The normalized coupled block $N/\alpha$ has top eigenvalue $1+O(d^2)$ with unit eigenvector $z=X_2+O(d)$, by its Schur complement against the remaining block of norm $O(d)$ and its off-diagonal of size $O(d)$. Every other positive eigenvalue is at least $\alpha d\epsilon$ in the original scale. To see this, its nonzero spectrum is the nonzero spectrum of $W^{1/2}DW^{1/2}$ for the whitened matrix $W$ just described, and $W$ has positive eigenvalues at least one. The row satisfies $|Fz|^2=\alpha(1+o(1))$ and $\|F(I-|z\rangle\langle z|)\|=O(\sqrt\alpha d)$.

Construct $A_T$ in the actual $N$ eigenbasis. Outside the coupled block use the matching conditional diagonal masses multiplied by $p_H$ or $p_L$. On $z$, whose eigenvalue is $\beta$, use mass $p_H\beta$, and give zero mass to the rest of the coupled block. Adjust the high star mass by $O(d)$ to make $\operatorname{Tr}A_T=r$. This size bound follows because the discarded total conditional mass of the coupled coordinates is $O(\alpha d/s)=O(d)$ and $|\beta-\alpha|=O(\alpha d^2)$. The star stays positive. The disjoint high and low labels give a diagonal retained marginal for $A_T$, and $A_M=P-\operatorname{Tr}_{\rm env} A_T$ is positive and diagonal with $A_M=cP+O(d)$. This gives both exact source marginal and support inclusion. In the baseline split the diagonal relative-entropy ratios on every unchanged padded coordinate are precisely $p_j/q_j$. The high star adjustment costs $O(d)$ in the log trace after subtracting its retained term. On $z$ the ratio is $p_H/q_H$ while its low retained probability is $O(d^2)$. Its remaining contribution after the retained subtraction is $O(r d^2(1+\log(1/s)))$. The main contribution after the same subtraction is $c D(P_M\Vert P)=O(d^2)$. Thus $\bar\Delta=O(d)=o(t^2)$.

Compute the entropy increment using the two actual diagonal resolvent Schur terms. Each lies between its second-order quadratic and $(1-\eta^2)^{-1}$ times that quadratic. The source is diagonal in the main retained basis and in the actual tail eigenbasis. At the top the deep forward term is $O(t^2 d^2(1+\log(1/\epsilon)))$ by the eigenvalue floor and the forward integral. At the bottom it vanishes by the chosen source weights. The reverse terms on the isolated star are, respectively, $O(t^2sr(1+\log(1/(sr))))$ and $O(t^2r)$ from its eigenvalue of order $sr$ and source mass of order $r$. The only leading terms are the forward ones on $z$. Substituting $\xi=s u$ and $\beta/s\to a$, the top quadratic divided by $t^2$ tends to $p_L a I(a,1)$, and the bottom one tends to $p_H a I(1,a)$. This proves the loss limit. In the trace expansion of Theorem 907.1 only the main low row to $z$ and its adjoint survive at order $t$. The coefficient is $2\sqrt c\,p_L\,|Fz|/(\sqrt{cs}+\sqrt\beta)$, which proves the residual limit. $\square$

## 追加锚（本行以下为增补区）

## 908. Correction of the loss coefficient in Proposition 907.2

**Proposition 908.1 (Loss and score of the active singular tail).** For the physical family of Proposition 907.2 with $a=1/8$, the corrected limits are
$$
\lim\frac{\Delta}{t^2}=p_La I(a,1)=p_L\frac{8\log 8-7}{49},\qquad
\lim\frac{e}{t}=\frac{2p_L\sqrt a}{1+\sqrt a}.
$$
In particular $e^2/\Delta$ tends to $4p_L\big[(1+\sqrt a)^2 I(a,1)\big]^{-1}$. Both limits are uniform on compact faithful diagonal label sets.

*Proof.* Use the actual common positive support and the two Schur quadratics of Proposition 907.2. At the shallow eigenvector $z$ the tail source mass is $p_H\beta$ and the forward row contributes $|Fz|^2$, with $\beta/s\to a$ and $|Fz|^2/s\to a$. The main quadratic divided by $t^2$ is
$$
c(P_M)_{LL}s|Fz|^2\int_0^\infty\frac{d\xi}{(cs+\xi)^2(\beta+\xi)}
\ \longrightarrow\ p_L a I(a,1).
$$
The tail quadratic divided by $t^2$ is
$$
p_H\beta s|Fz|^2\int_0^\infty\frac{d\xi}{(cs+\xi)(\beta+\xi)^2}
=p_H s\,\frac{\beta}{s}\frac{|Fz|^2}{s}
 \int_0^\infty\frac{du}{(c+u)(\beta/s+u)^2}.
$$
It is of order $s$ because its source weight is a tail mass. This factor was missing in the loss limit of §907.2. The other tail coordinates and the baseline loss are already $o(t^2)$ by the estimates of that proposition. The relative Schur correction is $1+O(\eta^2)$, so this gives the corrected loss. The weighted square-root expansion yields the stated residual from its leading main-to-$z$ entry and its adjoint. $\square$

## 追加锚（本行以下为增补区）

## 909. Sharp recovery at a finite tail-to-reference ratio

**Theorem 909.1 (The sharp coefficient for a single main flag).** Use the physical reference of Theorem 907.1 with exact retained marginal $Q$, one main flag, and $V=t\sqrt{s}\binom{G}{F}$. On the source allow $A=\left(\begin{smallmatrix}A_M&X\\X^*&A_T\end{smallmatrix}\right)$ with $\operatorname{Tr}A_T=r$, supported on $B$, and with faithful retained density $P$ in a fixed compact set. Suppose $X=0$ or $G=0$. Let $K=\limsup r/s<\infty$ and $\eta_{\rm op}=\|M^{-1/2}VN^{-1/2}\|$, using the supported inverse. If either $\Delta\to0$ or $\eta_{\rm op}\sqrt{r/s}\to0$, then along positive loss
$
\limsup\frac{e^2}{\Delta}\le
4 g(K)\limsup\frac{\|PL\|^2}{\langle L,PL\rangle},
\qquad
g(x)=\frac{(\sqrt x-1)^2}{x-1-\log x},\quad g(0)=0,\quad g(1)=\tfrac12 .
$
Here $L$ is the retained low unit vector, $e$ is the trace norm error of the actual ordinary Petz return, and $\Delta$ is the actual Umegaki loss. For each $0<K<\infty$ and each fixed faithful $P$ the coefficient is attained, also with a nonzero source cross block and a forward-only reference. The same actual Petz channel gives common finite-copy recovery under the hypotheses of §907.

*Proof.* Write $R=M\oplus N$, $H=(1+s)B$, $c=1-r$, $m=cs$, $\ell=\log(1/r)$ and $\Lambda=\log(1/s)$. Work on the positive support of $R$, which contains the support of $H$. Interpret any fixed-data Schur integral at a singular reference endpoint by replacing $H$ by $(1-\varepsilon)H+\varepsilon R$ and passing to the limit. The support of $A$ is included in that of $H$. The loss converges by lower semicontinuity and its upper bound $\Delta-\log(1-\varepsilon)$, and the principal Schur terms below are continuous in the bridge at fixed $R$. Both reference marginals equal $Q$ in this limit. Put $\bar B=R/(1+s)$ and let $A^d=A_M\oplus A_T$.

The tail $N\le2\operatorname{diag}(A_0,s B_0)$ has eigenvalues $\beta\le(1+s)r$ by its trace. The main source block satisfies $A_M=P+O(r)$ on its single flag. The principal integral uses $\phi(\xi)=A_M^{1/2}(M+\xi I)^{-1}V$, with raw energy $T=\int\|\phi(\xi)(N+\xi I)^{-1/2}\|_2^2d\xi$ and linear term $k=\int\phi(\xi)(N+\xi I)^{-1}d\xi$. All inverses are on the supported spaces. Split only the actual positive tail spectral columns at $s e^{-\sqrt\ell}$, with projections $E_+,E_-$. Write $T_{f,+},T_{f,-},T_g$ for the diagonal integrals of the incoming forward and reverse rows. In particular
$
T_{f,+}=t^2 (P_M)_{LL}\sum_{\beta\ {\rm shallow}} |F_\beta|^2 I(\beta,m),
\quad P_M=A_M/c,\quad
 I(y,z)=z\int_0^\infty\frac{d\xi}{(y+\xi)(z+\xi)^2}.
$

When $X=0$, the physical entropy chain rule of §907 gives the nonnegative baseline loss $\bar\Delta$. Lemma 871.1 pairs the principal quadratic with $A_M$ and contributes a positive remainder. On deep columns the main source floor dominates a fixed positive fraction of both diagonal energies. On shallow columns the scalar integral comparison of §896 bounds the forward-reverse mixed term by $C\sqrt{(1+\sqrt\ell)T_{f,+}}\,t\sqrt s\|G\|$. Since $T_g\ge c_0t^2s\ell\|G\|^2$, this costs $o(T_{f,+}+T_g)$. Thus $\Delta\ge\bar\Delta+(1-o(1))T_{f,+}+c_1(T_{f,-}+T_g)$ for some fixed $c_1>0$. Here and below squared root and trace residual estimates for the baseline are those in §907.

When $G=0$, retain the exact supported source penalty in §889. Put $S=\operatorname{supp}N$, $Y_X=A_M^{-1/2}X$ and $\mu=\|Y_X\|_2^2$. The logarithmic penalty can be bounded below by
$
L_0=-\log N_S-\Lambda P_S P_L P_S-C_0 I_S
$
where $P_L$ acts on the physical low tail coordinates and $C_0$ is fixed by the main source floor and compactness. Its floor is $\ell-O(1)$. In fact $N\le2r\operatorname{diag}(1,s)$ implies this by adding a scalar to both sides of the log order and compressing to $S$ before taking the limit. The supported Gibbs bound follows from the faithful estimate of §889 by the small spectral block limit of §905. The exact main marginal decomposition adds a nonnegative $cD(P_M\Vert P)$. Together with Lemma 871.1 this gives
$
\Delta\ge \mathcal H+\operatorname{Tr}(Y_X L_0 Y_X^*)+T-2\Re\operatorname{Tr}(Y_X^*k).
$
The same Gibbs estimate controls the baseline tail factor difference by $C(\mathcal H+\mu)$ in squared Hilbert–Schmidt norm. It bounds $c\|P_M-P\|_1$ by $C\sqrt{r(\mathcal H+\mu)}$. Thus the trace residual for $A^d,\bar B$ is at most $C\sqrt{r(\mathcal H+\mu)}$.

Set $J=\log m-\log N_S$ and $\delta=\sqrt{r e^{\sqrt\ell}}$. The physical low compression of $N$ gives $\|P_LE_+\|\le\delta$, since $E_+\le e^{\sqrt\ell}N/s$. The off-diagonal block of $L_0$ in the actual spectral split has norm at most $\Lambda\delta=o(1)$. Lower $L_0$ by its block diagonal minus the identity, calling the result $L'$. It still has floor $\ell-O(1)$. Its deep block is $L_D=J_D+\Lambda(I-W)-C_1 I$, where $W=E_-P_LE_-$ on the deep space and $C_1=O(1)$ includes the scalar $\log c$. Let $U=A_M^{1/2}M^{-1}V$, the initial forward profile, and put $Z=UE_-$. We have $UP_L=0$ and
$
\|ZW^{1/2}\|_2=\|ZP_L\|_2\le \delta\|UE_+\|_2\le C\delta\sqrt{T_{f,+}}.
$
The last estimate follows by integrating the squared forward profile on $[0,m]$, since every $\beta=O(m)$. On the shallow columns $k_+$ has squared norm $O((1+\sqrt\ell)T_{f,+})$ by the scalar ratio of §896. Its fit with $L'^{-1}$ consumes $o(T_{f,+})$.

The deep integrals are $T_{f,-}=\operatorname{Tr}(ZJ_D Z^*)+O(\|Z\|_2^2)$ and $k_-=ZJ_D+O_2(\|Z\|_2)$, by integrating the profile $m/(m+\xi)$ on the positive eigenvalues. Define $\lambda=\Lambda-C_1$ and $D_1=\lambda Z-\Lambda ZW$. For the leading deep fit, $ZJ_D=ZL_D-D_1$, so the exact completed difference is
$
\operatorname{Tr}(ZJ_D Z^*)-\|(ZJ_D)L_D^{-1/2}\|_2^2
=\Re\operatorname{Tr}(Z D_1^*)-\|D_1 L_D^{-1/2}\|_2^2.
$
For $a=\sqrt\ell-O(1)>0$, inverse order and scalar functional calculus on $0\le W\le I$ give
$
\|Z L_D^{-1/2}\|_2^2\le \frac{\|Z\|_2^2}{a+\Lambda}
+\frac{\Lambda\|ZW^{1/2}\|_2^2}{a(a+\Lambda)}.
$
The term $\Re\operatorname{Tr}(Z D_1^*)$ is $\lambda\|Z\|_2^2-\Lambda\|ZW^{1/2}\|_2^2$. Expanding the squared norm of $D_1 L_D^{-1/2}$, the cross term and the term quadratic in $ZW$ cost at most $C(1+\ell)^2(\delta\|Z\|_2\sqrt{T_{f,+}}+\delta^2T_{f,+})$, using the floor of $L_D$. The inverse correction in the displayed estimate obeys the same bound. Every fixed power of $\ell$ times $\delta$ tends to zero. The coefficient left on $\|Z\|_2^2$ is at least $\lambda-\lambda^2/(a+\Lambda)$, comparable to $\min(\sqrt\ell,\Lambda)$ for large $\ell,\Lambda$. Moreover $\|ZJ_D L_D^{-1}\|_2=O(\|Z\|_2+\delta\sqrt{T_{f,+}})$ by its expression as $Z-D_1L_D^{-1}$. Hence the errors in the actual linear term and raw integral cost $O(\|Z\|_2^2+\delta^2T_{f,+})$, which the retained energies absorb.

Completing both source squares therefore retains $(1-o(1))T_{f,+}$, a fixed positive multiple of $\min(\sqrt\ell,\Lambda)\|Z\|_2^2$, and the entire centred source norm with weight $L'$, in addition to $\mathcal H$. The centres have squared norm $o(\Delta)$ by the shallow norm estimate and the deep centre bound. The floor of $L'$ now gives $\mu=o(\Delta)$. Since $X$ has main rank at most two, $A-A^d$ costs $o(\sqrt\Delta)$ in trace norm. The deep linear forward root also costs $o(\sqrt\Delta)$, since its squared norm after main row normalization is at most $C\|Z\|_2^2$.

To obtain the sharp normalized trace estimate in both cases, let $U_B=\sqrt H-\sqrt R$ and let $Y$ be its linear Sylvester term. For either main coordinate $i$, with diagonal entry $m_i$ of $M$ and $v_i=(H-R)e_i$, the mixed Sylvester equation gives
$
U_Be_i=(\sqrt H+\sqrt{m_i})^{-1}v_i,\qquad
Ye_i=(\sqrt R+\sqrt{m_i})^{-1}v_i .
$
In particular $\|U_B e_L-Ye_L\|\le \|U_B\|\,\|Ye_L\|/\sqrt m$. The endpoint estimate $\|U_B\|_2\le2\sqrt2\|Y\|_2$ holds even at a singular endpoint. Along $H_u=R+u(H-R)\ge(1-u)R$ the squared Hilbert–Schmidt norm of the root derivative is bounded by the quadratic of $(L_{H_u}+R_{H_u})^{-1}$ on $H-R$, where $L_A,R_A$ are left and right multiplication by $A$. This follows entrywise from $(\sqrt x+\sqrt y)^2\ge x+y$. Inverse comparison with $R$ bounds the quadratic by $2\|Y\|_2^2/(1-u)$. Integration proves the estimate.

Write $x_f=\|Ye_L\|/\sqrt s$ and $u_g=t\|G\|$. The Sylvester denominators and the retained energy estimates give $x_f=O(\sqrt\Delta)$ in either case and $\|Y\|_2/\sqrt s\le C(x_f+u_g)$. The supported bridge order $V^*M^{-1}V\le\eta_{\rm op}^2N$, compressed to the physical high and low spaces and traced, gives $x_f\le C\eta_{\rm op}\sqrt{r/s}$ and $u_g\le C\eta_{\rm op}\sqrt r$. Positivity gives $\eta_{\rm op}\le1$. Hence $\|U_B\|_2/\sqrt s=o(1)$ in the stated regimes and the main forward column error after normalization is $o(\sqrt\Delta)$. The reverse normalized main row costs $O(\sqrt s\,u_g)=o(\sqrt{T_g})$ by its exact column identity and the reverse logarithmic budget.

The ordinary amplitude bound $\|\sqrt A-\sqrt P Q^{-1/2}\sqrt B\|_2^2\le C_2\Delta$ follows from §889 using $A/2,B/2$ as a tail pair and a separate main flag of mass $1/2$ with retained source $P$. In that application the tail source cross block is zero, and its Gibbs budget is exactly $\Delta/2$. Faithful mixing with fixed $Q$ and the supported entropy limit give the same amplitude bound on the boundary. When $X=0$, the pinched reference has loss at most $\Delta$, so the triangle inequality bounds the difference of the physical Petz factors at $B$ and $\bar B$ by $O(\sqrt\Delta)$ in Hilbert–Schmidt norm. When $G=0$, the endpoint estimate gives $\|U_B\|_2/\sqrt s=O(x_f)=O(\sqrt\Delta)$, which directly bounds the same difference.

The weighted Petz factor increment is also $o(1)$ by the endpoint bound. Hence its quadratic Gram term is $o(\sqrt\Delta)$, and the linear product against the baseline tail costs $O(\sqrt{r\Delta})$ since the baseline tail has squared factor norm $r$. The leading residual is the rank-one shallow main-to-tail forward term and its adjoint. Its norm is $2\sqrt c\,\|PL\|\,\|E_+Y e_L\|/\sqrt s$,. The exact scalar ratio
$
\frac{(\sqrt m+\sqrt\beta)^{-2}}{I(\beta,m)}
=g(\beta/m)
$
converts its squared norm to at most $4c\|PL\|^2 g((1+s)r/m)T_{f,+}/(P_M)_{LL}$. For monotonicity put $v=\sqrt x$. The derivative with respect to $v$ has the sign of $(v-1)(v-v^{-1}-2\log v)$, which is positive off $v=1$. This proves the upper bound. The ordinary amplitude estimate at the actual reference gives the common product bound by tensoring purifications as in §879. The supported amplitude estimate uses faithful mixing preserving $Q$ and the same entropy limit.

For attainment take $r=Ks$, $t=s$, two environment flags and $N=r\operatorname{diag}(1,s)$. Use the sole forward edge $t\sqrt{sr}$ between the main low and tail high coordinates. The reference is positive and has exact marginal $Q$. Use the product source of blocks $cP,rP$. The baseline loss vanishes. Its actual Schur top contribution divided by $t^2$ tends to $P_{LL}K I(K,1)$. The bottom contribution is $O(rt^2)$ before division, since the tail source is of mass $r$ and the two active diagonals are comparable to $s$. The relative Schur error is $O(t^2)$ times the principal quadratic. The sole forward linear root gives $e/t\to 2\|PL\|\sqrt K/(1+\sqrt K)$, attaining the coefficient. To have nonzero source coherence, add $X=(t/\ell)|L\rangle\langle H_{\rm ret}|$ where $H_{\rm ret}$ is the high tail coordinate. The relative source perturbation is $O(t/(\ell\sqrt r))=o(1)$, so positivity and the exact retained marginal hold. Its entropy increase over the block diagonal source is $O(\ell\|X\|_2^2)$. This follows by integrating the trace entropy Hessian along the source segment, whose resolvent is bounded by a fixed multiple of the block diagonal source resolvent, and then computing its mixed divided differences between scales $1$ and $r$. The reference mixed log row is $O(t)$ by its two-by-two resolvent and the comparable scales $m,r$. Thus the change in loss is $O(t^2/\ell)$, while $\|X\|_1=o(t)$. This proves attainment with the nonzero source cross block. $\square$

## 追加锚（本行以下为增补区）

## 910. Source coherence with both directions of reference coupling

**Theorem 910.1 (The sharp coefficient under a reverse spectral condition).** Use the single-main-flag model of Theorem 909.1, with both reference rows $F,G$ and with an arbitrary supported source cross block $X$. In particular $r,s\to0$, $K=\limsup r/s<\infty$, both retained marginals are exact, and $P$ is in a fixed compact set of faithful qubit densities. Retain the physical input supports of $F,G$. Write $N$ for the reference tail in the normalization of §909 and $P_L$ for its physical low retained projection. For $G\ne0$ set
$
a_G=\frac1{\|G\|^2}\int_0^1
   \|P_L\sqrt N(N+\xi I)^{-1}G^*\|^2\,d\xi,\qquad
b_G=(1-\eta_{\rm op}^2)a_G .
$
Assume $\eta_{\rm op}<1$ and $s(1+\log(1/s))/b_G\to0$, and assume either $\Delta\to0$ or $\eta_{\rm op}\sqrt{r/s}\to0$. On positive loss,
$
\limsup\frac{e^2\langle L,PL\rangle}{\Delta\|PL\|^2}\le 4g(K)
$
with $g,L$ as in §909. For sequences on which $G=0$ use Theorem 909.1. The common product recovery conclusion of §909 holds. At each $0<K<\infty$ and each faithful fixed $P$, the bound is attained with $F,G,X$ all nonzero.

*Proof.* Put $c=1-r$, $m=cs$, $\Lambda=\log(1/s)$ and $\ell=\log(1/r)$. Use the positive support $S=\operatorname{supp}N$ for the tail matrices. Positivity and the measured reference order give the support of the reference as the main flag plus $S$. As in §909 set $Y_X=A_M^{-1/2}X$, $\mu=\|Y_X\|_2^2$, and let $C=A_T-Y_X^*Y_X\ge0$ be the source Schur complement. The physical Gibbs penalty of §889 is $\mathcal H$ with tail input $C$. Its proof gives $\|\sqrt C-G_T^*\|_2^2\le C_2\mathcal H$, where $G_T=\sqrt P Q^{-1/2}\sqrt{B_T}$. This is the adjoint form of the bound obtained by comparing $\sqrt C$ to $\sqrt Z$ and then to the tail factor in §889. The supported version follows by faithful mixing preserving $Q$ and the small spectral block limit from §905. The same proof gives the lower entropy penalty $\operatorname{Tr}(Y_X L_0Y_X^*)$ with
$
L_0=-\log N_S-\Lambda P_S P_LP_S-C_0I_S\ge (\ell-O(1))I_S
$
as in §909.

For $\xi>0$, write $R_M=(M+\xi I)^{-1}$, $R_N=(N+\xi I)^{-1}$, $S_\xi=M+\xi I-VR_NV^*$ and $W_\xi=S_\xi^{-1/2}VR_N$ in Lemma 871.1. The positive remainder there is the Gram of the column $\binom{G_\xi}{-W_\xi^*}$, where $G_\xi$ is the main-side factor in that lemma. Pairing with $A$ and completing its source block gives exactly
$
\left\|A_M^{1/2}\big(G_\xi-A_M^{-1}XW_\xi^*\big)\right\|_2^2
   +\|W_\xi\sqrt C\|_2^2 .
$
Also $\int_0^\infty W_\xi^*W_\xi\,d\xi\le\eta_{\rm op}^2(1-\eta_{\rm op}^2)^{-1}I_S$. Indeed $S_\xi\ge(1-\eta_{\rm op}^2)(M+\xi I)$ and $V^*R_M V\le\eta_{\rm op}^2N_S$. Integrate $N_S R_N^2$ on $S$. The triangle inequality squared and the Gibbs comparison imply
$
 \mathcal H+\int_0^\infty\|W_\xi\sqrt C\|_2^2d\xi
 \ge c_1\left(\mathcal H+(1-\eta_{\rm op}^2)
   \int_0^\infty\|W_\xi G_T^*\|_2^2d\xi\right)
$
for a fixed $c_1>0$. For $0\le\xi\le1$ the inverse $S_\xi^{-1}$ is at least $R_M$, which dominates a fixed positive multiple of the main high projection. The fixed spectral lower bound of $P$ gives $G_T^*G_T\ge c_2s^{-1}\sqrt N P_L\sqrt N$. Thus the last integral is at least $c_3 a_G t^2\|G\|^2$. We retain
$
R_b=b_Gt^2\|G\|^2
$
with a fixed positive coefficient, along with the Gibbs budget. All estimates here use the true reference and source.

For the principal quadratic $T$ and linear term $k$ of §909, let $U=A_M^{1/2}M^{-1}V_f$ and $U_b=A_M^{1/2}M^{-1}V_b$, where $V_f,V_b$ are the two rows as embedded in the main space. Their profiles are $m/(m+\xi)$ and $c/(c+\xi)$, respectively. Put $\theta=s(1+\Lambda)/b_G$ and $d=\sqrt\ell+\ell\sqrt\theta$. Then $d\to\infty$, $d=o(\ell)$, and
$
\frac{s(1+\Lambda)^2}{b_G\min(d,\Lambda)}\longrightarrow0 .
$
Indeed if the minimum is $d$, use $d\ge\ell\sqrt\theta$ and $\Lambda\le\ell+O(1)$. For the other minimum use $\theta\to0$. Split the actual positive eigenvalues at $s e^{-d}$ and write $E_+,E_-$ for the shallow and deep projections. Put $\delta=\sqrt{r e^d}$. The physical low compression gives $\|P_LE_+\|\le\delta$ and the off-diagonal block of $L_0$ in this split is at most $\Lambda\delta=o(1)$. Replace $L_0$ from below by its block diagonal minus the identity, denoted by $L'$. The floor of $L'$ is $\ell-O(1)$.

Write $T_{f,+}$ for the shallow forward energy. Since $\|U_b E_+\|_2\le\delta\|U_b\|_2$, the shallow reverse raw energy and the squared norm of its linear term divided by the floor of $L'$ are $O(\ell\delta^2\|U_b\|_2^2)$. This uses $\log(1/\beta)\le\Lambda+d=O(\ell)$ on the shallow columns in the scalar reverse integrals. Both errors are $o(R_b)$, since $\|U_b\|_2^2\le Cs R_b/b_G$. The mixed raw term is bounded by the product of the square roots of the corresponding raw energies. The shallow forward linear term has squared norm $O((1+d)T_{f,+})$ by §896. Completing the shallow square therefore retains $(1-o(1))T_{f,+}-o(R_b)$ and the centred shallow norm. The shallow centre has squared norm $o(T_{f,+}+R_b)$.

On the deep columns put $Z=UE_-$, $Y=U_bE_-$, $J_D=E_-(\log m-\log N_S)E_-$, and $W=E_-P_LE_-$. The deep block of the penalty is $L_D=J_D+\Lambda(I-W)-C_4I$, with $C_4$ bounded. Integrating the two profiles first up to $m$, then from $m$ to $c$, and then above $c$, gives the leading terms
$
k_0=(Z+Y)J_D+\Lambda Y,\qquad
T_0=\operatorname{Tr}((Z+Y)J_D(Z+Y)^*)+\Lambda\|Y\|_2^2.
$
The linear error is $O_2(\|Z\|_2+\|Y\|_2)$ and the raw error is $O((\|Z\|_2+\|Y\|_2)^2)$. To see this, below $m$ replace both profiles by one with error bounded by $C\xi/m$. From $m$ to $c$, replace the forward profile by zero and the reverse by one with error at most $C(m/\xi+\xi/c)$. In the integrals against $(\beta+\xi)^{-1}$ these errors are bounded uniformly. The full profiles give integrable tails above $c$.

Let $D_1=(Z+Y)L_D-k_0$. The physical row supports imply
$
D_1=(\Lambda-C_4)Z-(\Lambda+C_4)Y+D_2,\qquad
\|D_2\|_2\le C\Lambda\delta\big(\sqrt{T_{f,+}}+\|U_b\|_2\big).
$
Indeed $\|ZW^{1/2}\|_2=\|ZP_L\|_2\le\delta\|UE_+\|_2\le C\delta\sqrt{T_{f,+}}$, and $Y(I-W)=U_bE_+P_LE_-$. Here the bound on $\|UE_+\|_2$ uses the forward integral on $[0,m]$, since $\|N\|=O(s)$. The completed leading expression is exactly
$
T_0-\|k_0 L_D^{-1/2}\|_2^2
 =\Re\operatorname{Tr}((Z+Y)D_1^*)-\Lambda\Re\operatorname{Tr}(ZY^*)
   -\|D_1 L_D^{-1/2}\|_2^2 .
$
For $a=d-O(1)>0$, inverse comparison with $aI+\Lambda(I-W)$ yields
$
\|Z L_D^{-1/2}\|_2^2\le
  \frac{\|Z\|_2^2}{a+\Lambda}
  +\frac{\Lambda}{a(a+\Lambda)}\|ZW^{1/2}\|_2^2.
$
The pure $Z$ contribution consequently has coefficient at least
$\Lambda-C_4-(\Lambda-C_4)^2/(a+\Lambda)$, comparable to $\min(d,\Lambda)$. The inverse mixed term and the mixed scalar terms have bound $C(1+\Lambda)\|Z\|_2\|Y\|_2$, by the floor of $L_D$ and $\Lambda\le\ell+O(1)$. The pure $Y$ deficit is at most $C(1+\Lambda)\|Y\|_2^2$. The $D_2$ terms and the leakage in the inverse bound cost $o(T_{f,+}+\min(d,\Lambda)\|Z\|_2^2+R_b)$, because every fixed power of $\ell$ times $\delta$ tends to zero and $\|U_b\|_2^2=O(s R_b/b_G)$. The same conclusion holds for the mixed and pure $Y$ costs, by the rate for $d$ and Cauchy–Schwarz with a vanishing relative parameter. Finally $\|k_0L_D^{-1}\|_2\le C(\|Z\|_2+\|Y\|_2+\delta\sqrt{T_{f,+}})$ by $k_0=(Z+Y)L_D-D_1$. Thus replacing the leading integrals by their actual values has negligible cost against the retained energies.

After the completions, the entropy loss pays $(1-o(1))T_{f,+}$, fixed positive multiples of $\mathcal H$, $R_b$ and $\min(d,\Lambda)\|Z\|_2^2$, and the two centred source norms in their weights $L'$. The centre estimates and the floor give $\mu=o(\Delta)$. Hence $A-A^d$ has trace norm $o(\sqrt\Delta)$, using the fixed main rank. The Gibbs comparison bounds the baseline trace residual of $A^d,\bar B$ by $O(\sqrt{r(\mathcal H+\mu)})$.

Use the exact root endpoint and main column identities of §909. They give $x_f=\|Y_{\rm root} e_L\|/\sqrt s=O(\sqrt\Delta)$, where $Y_{\rm root}$ is the full linear Sylvester term on the reference. Its deep forward part is $o(\sqrt\Delta)$ after normalization. The physical bridge order gives $x_f\le C\eta_{\rm op}\sqrt{r/s}$ and $t\|G\|\le C\eta_{\rm op}\sqrt r$, so the weighted root increment is $o(1)$ in either stated regime. The normalized reverse main column costs $O(t\sqrt s\|G\|)=o(\sqrt{R_b})$. The increment is also $O(\sqrt\Delta)$ in Hilbert–Schmidt norm. For this last estimate use the physical amplitude bound from §909 at $A,B$, the baseline Gibbs bound at $A^d,\bar B$, and $\|\sqrt A-\sqrt{A^d}\|_2=O(\sqrt\mu)$. The latter follows from the same endpoint estimate applied to the source, whose linear Sylvester term has bounded inverse denominator on the main flag. The product against the baseline tail and the quadratic Gram term consequently cost $o(\sqrt\Delta)$. The remaining shallow forward term has precisely the scalar ratio $g(\beta/m)$ from §909. Since $\beta/m\le(1+s)r/m$, it gives the asserted sharp coefficient. The same ordinary amplitude bound gives the common product conclusion directly.

For attainment keep the two flags, $r=Ks$, $t=s$, and the source of §909 with its nonzero cross block $X=(t/\ell)|L\rangle\langle H_{\rm tail}|$. Add the reverse edge of amplitude $t\sqrt{sr}$ between the main high and tail low coordinates. The two reference edges have disjoint pairs of endpoints and preserve the exact marginal $Q$. For the reverse row $a_G=(1+sr)^{-1}$, and $\eta_{\rm op}=O(t)$. The reverse Schur terms are $O(t^2sr(1+\log(1/(sr))))+O(t^2r)=o(t^2)$ on the pinched source. The source cross block pairs only with the original forward edge in the reference logarithm. Its entropy correction is $O(t^2/\ell)$ as in §909. On the return the reverse edge is negligible at order $t$ by the root estimates just proved. Thus the two limits that attain the sharp coefficient in §909 hold with all three blocks nonzero. $\square$

**Corollary 910.2 (A spectral test on the reverse row).** For $G\ne0$ let $p_j$ be the masses of $G^*/\|G\|$ in the positive spectral bands $(e^{-j-1},e^{-j}]$ of $N$, with $j\ge0$ and $r$ sufficiently small. Then $a_G\ge(4\sqrt e)^{-1}\sum_j p_j^2$, where $e$ in this constant is the base of the natural logarithm. In particular, if $G$ meets at most $n$ such bands and $(1-\eta_{\rm op}^2)^{-1}n\,s(1+\log(1/s))\to0$, the spectral rate of Theorem 910.1 holds. A bound on the number of positive eigenvalues seen by $G$ gives the same sufficient rate.

*Proof.* The vector $G^*/\|G\|$ is in the physical low space and in the support of $N$. Test the projected resolvent against this vector. Its scalar value is a nonnegative sum of the functions $\sqrt\beta/(\beta+\xi)$ with weights given by its spectral masses. In the square keep only pairs in the same band. For such a pair $\beta,\gamma$, integration on $[0,\min(\beta,\gamma)]\subset[0,1]$ gives at least $\min(\beta,\gamma)/(4\sqrt{\beta\gamma})\ge1/(4\exp(1/2))$. Sum the weights and apply Cauchy–Schwarz to the occupied bands. $\square$

## 追加锚（本行以下为增补区）

## 911. A geometric reverse tail with a compensating Gibbs gap

**Theorem 911.1 (Separation of the bottom Schur and Gibbs contributions).** For every $K>0$ there is a physical single-main-flag reference as in §909 with $r=Ks$, $s=1/n$, and both reference rows nonzero. For its actual reverse row, $a_G\asymp s$ and $\eta_{\rm op}\to0$. In the normalization of §910, the reverse contribution to the bottom Schur quadratic evaluated on the baseline Petz factor has order $t^2s\|G\|^2$, while the negative reverse contribution after fitting the principal source square has magnitude of order $t^2s\log(1/s)\|G\|^2$. On the same family the physical Gibbs partition gap is bounded below by a fixed positive multiple of $r/n$, uniformly for $P$ in any fixed compact set of faithful retained qubit densities. In particular, uniformly over actual sources of the chart with those marginals and tail trace $r$, the true loss satisfies $\Delta\gtrsim r/n$ and the ordinary recovery error obeys $e^2/\Delta\to0$. The sources may have nonzero main-to-tail coherence.

*Proof.* Let $D_n=\operatorname{diag}(0,\dots,n-1)$, $v=n^{-1/2}(1,\dots,1)^T$, $S_n=\sum_{j=0}^{n-1}e^{-j}$ and $\alpha=r/(8n)$. On an $n$-dimensional core put $N_{\rm core}=\alpha e^{-D_n}$ in its spectral coordinates. Declare $\mathbb Cv$ the physical low space of the core and $v^\perp$ its physical high space. Place the high core coordinates on a set $X$ of $n-1$ environment labels and the low core coordinate on a label $y$ outside $X$. There is an additional label $*$. The high conditional mass of the core is $\alpha S_n(1-1/n)$. Its low conditional mass is $\alpha S_n$, since the actual low mass is $\alpha S_n/n$ and $s=1/n$. Give the high $y$ coordinate conditional mass $r/8$ and the low $X$ coordinates total conditional mass $r/4$ split equally. Fill the remaining positive conditional masses on the two star coordinates, denoted $a_*,b_*$. These satisfy $a_*/r\to7/8$ and $b_*/r\to3/4$. All fillers are diagonal in the physical retained basis. The disjoint core labels make the retained coherence of the tail vanish. Its physical marginal is exactly $rQ$ after normalization by $1+s$.

Use $t=e^{-n}$, the main block $M=(1-r)\operatorname{diag}(1,s)$, and the rows $F=\sqrt{a_*}\langle H_*|$ and $G=\sqrt{\alpha S_n}\,v^*$, where $H_*$ is the star high coordinate. Both are physical conjugate rows of the reference with factor $t\sqrt s$ as in §909. The bridges connect different environment labels and hence preserve the retained marginal. The relative squared norm of the forward edge is $t^2/(1-r)$. For the reverse edge use
$
\langle v,N_{\rm core}^{-1}v\rangle=\frac1{\alpha n}\sum_{j=0}^{n-1}e^j .
$
Thus $\eta_{\rm op}=O(t+t e^{n/2}/n)$, and the full physical reference is positive and faithful for large $n$.

The projected resolvent acting on $G^*/\|G\|$ has only its low $v$ component. Upon integrating over $[0,\infty)$, its squared norm is $n^{-2}\sum_{i,j=0}^{n-1}\phi(i-j)$ where $\phi(x)=x/(2\sinh(x/2))$ and $\phi(0)=1$, by §895. This has order $1/n$ since $\phi$ is positive and summable on integers. The contribution of $\xi>1$ is at most $\|N_{\rm core}\|=\alpha=o(1/n)$, proving $a_G\asymp s$. Denote the actual bottom Schur factor by $W_\xi=S_\xi^{-1/2}V(N+\xi I)^{-1}$ as in §910 and the baseline Petz factor of the tail by $G_T=\sqrt P Q^{-1/2}\sqrt{N/(1+s)}$. On the core the only incoming bridge is the reverse edge. On the main flag the Schur complement $S_\xi$ is diagonal because the two bridge inputs are in different invariant summands of $N$. The integrated core part of $\|W_\xi G_T^*\|_2^2$ lies between fixed multiples of $t^2\|G\|^2 a_G$ and $t^2\|G\|^2(a_G+s+\alpha)$. For the lower bound use the main high inverse on $[0,1]$ and the physical low part of $Q^{-1/2}$. For the upper bound use the uniform relative Schur estimate, the uncompressed identity $\int_0^\infty N(N+\xi I)^{-2}d\xi=I$ on the support, and the $\alpha$ bound on the projected tail integral beyond one. This proves the assertion for the reverse bottom quadratic.

For the corresponding principal fit consider only the reverse row on the core. This sector is entirely deep at the threshold $s e^{-\sqrt{\log(1/r)}}$ because $\alpha/s=K/(8n)$. Write $\Lambda=\log(1/s)$, $\ell=\log(1/r)$, $U_b=A_M^{1/2}M^{-1}V_b$ and $L_0=-\log N-\Lambda P_L-C_0I$ on the core, with $C_0$ bounded as in §909. The floor of $L_0$ is $\ell-O(1)$. For $K_N=-\log N$ its reverse leading terms are $T_0=\operatorname{Tr} U_b K_N U_b^*$ and $k_0=U_b K_N$. The actual reverse profile $c/(c+\xi)$ changes them by $O(\|U_b\|_2^2)$ and $O_2(\|U_b\|_2)$, respectively, since $c=1-r$ is bounded away from zero. As $U_bP_L=U_b$, one has $k_0=U_bL_0+(\Lambda+C_0)U_b$ and exactly
$
 T_0-\|k_0L_0^{-1/2}\|_2^2
 =-(\Lambda+C_0)\|U_b\|_2^2
   -(\Lambda+C_0)^2\|U_bL_0^{-1/2}\|_2^2.
$
The centre $k_0 L_0^{-1}$ has norm $O(\|U_b\|_2)$ since $\ell=\Lambda+O(1)$. Hence the profile errors leave a negative contribution of magnitude $\asymp \Lambda\|U_b\|_2^2$. The uniform main source floor gives $\|U_b\|_2^2\asymp t^2s\|G\|^2$. This identifies the logarithmic size discrepancy between these two terms.

Now let $Z=\exp(\log B_T+\log P-\log Q)$ with $B_T=N/(1+s)$, and all retained operators lifted to the tail. For diagonal $P$ with populations $p_H,p_L$ the pads contribute exactly their conditional masses weighted by $p_H,p_L$. On the core the trace of $Z$ is
$
 \alpha p_H\operatorname{Tr} e^{-D_n+\lambda vv^*},
 \qquad \lambda=\log\!\big(p_L/(sp_H)\big).
$
The physical weighted core mass is $\alpha p_H S_n[1+(e^\lambda-1)/n]$. Since $\lambda=O(\log n)$ and
$\lambda vv^*\le\vartheta(I+D_n)$ with
$\vartheta=\lambda\langle v,(I+D_n)^{-1}v\rangle=O(\log^2(n)/n)$, comparison of eigenvalues gives
$
 S_n\le \operatorname{Tr}e^{-D_n+\lambda vv^*}
 \le e^\vartheta\sum_{j=0}^{n-1}e^{-(1-\vartheta)j}
 =S_n+O(\vartheta).
$
Here $\lambda$ is positive eventually, uniformly on the diagonal compact set. The last error follows from the uniform geometric sum of $(1+j)e^{-j/2}$. As $ns=1$, this gives the diagonal limit
$
 \frac{r-\operatorname{Tr}Z}{\alpha}
 \longrightarrow \frac{p_L}{1-e^{-1}}
$
uniformly on compact faithful diagonal sets.

For general $P$ the star and its complement are invariant under the two reference and retained logarithms in $Z$. Each contributes a nonnegative gap relative to its physical weighted mass. Indeed, on either group the Gibbs variational principle and data processing bound the logarithm of its partition function above by $\log\operatorname{Tr}\exp(\log Q_g+\log P-\log Q)$, where $Q_g$ is the unnormalized physical reference marginal on that group. Its normalizing trace cancels when applying data processing to an unnormalized reference. Since $Q_g,Q$ are diagonal, Golden–Thompson bounds that trace by the physical weighted mass $\operatorname{Tr}(P Q_g Q^{-1})$.

Write $A=\log P$ on the retained space and $E=A-\operatorname{diag}(A)$. On the complement of the star, first replace $A$ by its retained diagonal. Its exponential diagonal entries satisfy $e^{A_{ii}}\le P_{ii}$ by scalar Jensen on eigenvector weights. The preceding diagonal argument on this group then gives a gap at least $c\alpha$ relative to its physical weighted mass. Passing from $\operatorname{diag}(A)$ to $A$ increases the trace there by at most $Cr\|E\|^2$. In fact, the off-diagonal retained operator exchanges each core coordinate with its paired pad, while the initial exponential preserves the core and pad spaces. Its first trace derivative therefore vanishes. At interpolation parameter $u$ the second trace derivative is
$
 \int_0^1\operatorname{Tr}\big(e^{(1-v)H_u}E e^{vH_u}E\big)\,dv,
 \qquad H_u=H_0+uE
$
with the lifted $E$ on the group. In spectral coordinates of $H_u$, weighted arithmetic-geometric mean bounds the derivative by $\|E\|^2\operatorname{Tr}e^{H_u}$. The trace here is $O(r)$ by the diagonal comparison and the bounded operator shift. This proves the stated quadratic cost.

The star gap is at least $c' r\|E\|^2$. To prove that, write the traceless parts of $A$ and $\log\operatorname{diag}(a_*,b_*)$ as $d\sigma_z+E$ and $k\sigma_z$, where $k=\tfrac12\log(a_*/b_*)$ and $\sigma_z=\operatorname{diag}(1,-1)$. Put $b=(d^2+\|E\|^2)^{1/2}$. After removing the common scalar exponential and the trace factor two, the Golden–Thompson gap is the chord gap of $f(x)=\cosh\sqrt{x}$ between $(k-b)^2$ and $(k+b)^2$, with weights $(1-d/b)/2,(1+d/b)/2$. This is obtained by multiplying the two Pauli exponentials and taking the trace. The weighted argument is $k^2+b^2+2kd$. The case $b=0$ is immediate. As $f''\ge1/12$ on $[0,\infty)$ by its power series, the chord gap is at least one twenty-fourth the weighted variance of the two endpoints, which is $4k^2\|E\|^2$. The scalar exponential is comparable to $r$ and $|k|$ has a fixed positive lower bound. If $Cr\|E\|^2\le c\alpha/2$, the complement already supplies the bound. Otherwise the star supplies it. This proves $r-\operatorname{Tr}Z\gtrsim\alpha$ uniformly on the whole compact set.

Finally consider the physical pinched reference $\bar B=(M\oplus N)/(1+s)$ and the same source $A$ with arbitrary allowed cross block $X$. The baseline loss $\bar\Delta$ obeys $\bar\Delta\ge\mathcal H+(\ell-O(1))\mu$ by §889 and the main marginal identity from §909. In particular $\mathcal H\ge r-\operatorname{Tr}Z$. The relative reference comparison gives $|\Delta-\bar\Delta|\le-\log(1-\eta_{\rm op})=o(\alpha)$ by log monotonicity and exact retained marginals, so $\bar\Delta/\Delta\to1$ uniformly. Section 889 bounds the trace residual of $A^d,\bar B$ by $C\sqrt{r(\mathcal H+\mu)}$. The discarded source cross block has trace norm $O(\sqrt\mu)$ by its fixed main rank. Both terms are $o(\sqrt\Delta)$. The amplification in $Q^{-1/2}$ is at most $O(s^{-1/2})$, whereas $\|B-\bar B\|_1=O(ts)$ by its two rows. Powers–Størmer and the Gram product inequality give $\|\mathcal R_B(P)-\mathcal R_{\bar B}(P)\|_1=O(\sqrt t)=o(\sqrt\alpha)$. This proves the claimed uniform ratio. As an explicit coherent source take $A_T=B_T$, $A_M=P-rQ$ and $X=t\sqrt{s}\,|H_M\rangle G$. The exact marginal follows since the main and tail labels differ. The relative source cross norm tends to zero by the floor $\alpha e^{-(n-1)}/(1+s)$ of its tail for large $n$, so this source is positive as well. $\square$

## 追加锚（本行以下为增补区）

## 912. A commutator bound for the reverse entropy contribution

**Lemma 912.1 (A projected resolvent and the square-root commutator).** Let $N\ge0$ be finite dimensional, $P_L$ an orthogonal projection, and $u$ a unit vector in $\operatorname{ran}P_L\cap\operatorname{supp}N$. Use the supported inverse in $m_{-1}=\langle u,N^{-1}u\rangle$, and set
$
a(u)=\int_0^1\|P_L\sqrt N(N+\xi I)^{-1}u\|^2\,d\xi .
$
Then
$
 1-a(u)\le16\,m_{-1}\|[P_L,\sqrt N]\|_2^2+\|N\|.
$

*Proof.* Put $S_0=\sqrt N$ and $f_\xi(x)=x/(x^2+\xi)$. The supported integral $\int_0^\infty\|f_\xi(S_0)u\|^2d\xi$ equals one by scalar integration. Its part above one is at most $\|N\|$. Since $P_Lu=u$, the squared norm outside the projection is $\|[P_L,f_\xi(S_0)]u\|^2$. In an eigenbasis of $S_0$ with eigenvalues $x_i$ the entries of this commutator are $[P_L,S_0]_{ij}$ times the divided differences of $f_\xi$. For each $x_j>0$,
$
 x_j^2\int_0^\infty
 \left|\frac{f_\xi(x_i)-f_\xi(x_j)}{x_i-x_j}\right|^2\,d\xi\le16.
$
When $x_i\in[x_j/2,2x_j]$, use the average derivative on the segment and the $L^2(d\xi)$ bound
$\|\partial_xf_\xi(x)\|_{L^2(d\xi)}\le1/x$, which follows from
$|\partial_x f_\xi(x)|\le1/(x^2+\xi)$. The coincident case uses the derivative. Outside this range $|x_i-x_j|\ge x_j/2$ and $\|f_\xi(x)\|_{L^2(d\xi)}\le1$ for every $x\ge0$, including zero. This proves the divided-difference estimate. For each output coordinate apply Cauchy–Schwarz over $j$ with the factors $u_j/x_j$ and $x_j[P_L,S_0]_{ij}$ times the divided difference. The coordinates with $x_j=0$ vanish in $u$. Sum over the output coordinates and integrate to obtain the bound. $\square$

**Theorem 912.2 (A joint reverse budget up to the saturated reference).** Use the physical single-main-flag model of §910 with $r,s\to0$, $K=\limsup r/s<\infty$, and compact faithful retained source marginals. Allow $\eta_{\rm op}\le1$, including a singular reference at $\eta_{\rm op}=1$, with the actual source supported on the reference. Write $\Gamma=r-\operatorname{Tr}Z$ for the physical tail Gibbs partition gap of §889, using the supported Gibbs exponential if needed. For a nonzero reverse edge define
$
 b=\min\!\left\{1,\ a_G+\frac{\Gamma}{t^2\|G\|^2}\right\}.
$
Assume $s(1+\log(1/s))/b\to0$ and either $\Delta\to0$ or $\eta_{\rm op}\sqrt{r/s}\to0$. Then the sharp bound of §910,
$
\limsup\frac{e^2\langle L,PL\rangle}{\Delta\|PL\|^2}\le4g(K),
$
and its common product recovery conclusion hold with arbitrary supported source cross block. In particular the spectral condition $s(1+\log(1/s))/a_G\to0$ is sufficient independently of the reference margin.

The rate involving $b$ is automatic in either of two cases. One case has $P$ diagonal in the physical retained basis. In the other, $P$ is any state in the prescribed compact set and the tail $N$ is invariant under $\sigma_z\otimes U_{\rm env}$ for some environmental unitary $U_{\rm env}$, with $\sigma_z=P_H-P_L$ on the retained space. Within these classes the coefficient is attained with both reference directions and nonzero source coherence as in §910.

*Proof.* In the positive remainder of Lemma 871.1 use the exact source Schur complement $C=A_T-X^*A_M^{-1}X$. Its contribution includes $\operatorname{Tr}C W_\xi^*W_\xi$ as proved in §910. The inverse order $S_\xi^{-1}\ge R_M$ allows this term to be bounded below by
$\|W_{0,\xi}\sqrt C\|_2^2$ with $W_{0,\xi}=R_M^{1/2}V R_N$. The relative bridge order $V^*R_M V\le\eta_{\rm op}^2 N$ gives
$
 \int_0^\infty W_{0,\xi}^*W_{0,\xi}\,d\xi\le I_S
$
on the positive tail support. The Gibbs comparison for $\sqrt C$ in §910 and the triangle inequality now give a fixed positive multiple of
$\mathcal H+\int\|W_{0,\xi}G_T^*\|_2^2d\xi$ from $\mathcal H+\int\|W_{0,\xi}\sqrt C\|_2^2d\xi$. In the last integral $R_M$ on $[0,1]$ dominates a constant times the main high projection, and the physical low weight of $Q^{-1/2}$ cancels the factor $s$ of the squared reverse bridge. Thus this integral is at least $c a_Gt^2\|G\|^2$. Since $\mathcal H\ge\Gamma$, a fixed positive fraction of the resulting lower bound retains both $\mathcal H$ and $b t^2\|G\|^2$.

At $\eta_{\rm op}=1$ apply the preceding inequality with the reference replaced by its mixture of weight $\varepsilon$ with $\bar B=(M\oplus N)/(1+s)$. The bridge rows are scaled by $1-\varepsilon$, with $Q,N$ and the source fixed. The principal Schur terms and the retained lower bound converge at fixed data. Lower semicontinuity and the loss upper bound $\Delta-\log(1-\varepsilon)$ imply convergence to the actual supported loss. Thus the lower entropy estimate is valid at the endpoint. With the retained reverse budget $b t^2\|G\|^2$, the shallow and deep square completion of §910 applies with this $b$ in its cutoff $d=\sqrt\ell+\ell\sqrt{s(1+\Lambda)/b}$. The proof there uses the lower estimate on the reverse budget and the physical source penalty. The exact root estimates and amplitude comparison of §§909–910 give the asserted sharp and product bounds, including the saturated endpoint. A zero reverse edge uses the one-way result of §909.

For diagonal $P$ write the physical Gibbs gap in terms of $N$ and $\lambda=\log(p_L/(sp_H))$. Its exact expression is
$
 \Gamma=p_H\big(\operatorname{Tr}N e^{\lambda P_L}
              -\operatorname{Tr}e^{\log N+\lambda P_L}\big).
$
The identity for the first term uses both physical conditional traces. The dyadic Trotter product and the Araki–Lieb–Thirring trace inequality with exponent two give
$\operatorname{Tr}e^{\log N+\lambda P_L}\le
\operatorname{Tr}(\sqrt N\,e^{\lambda P_L/2})^2$. Indeed for $A=e^{(\log N)/(2m)},D=e^{\lambda P_L/(2m)}$ the trace of $(D^{1/2}AD^{1/2})^{2m}$ is at most that of $(D A^2 D)^m$. Iterate from $m=2$ and pass to the Trotter limit. The difference from the first term is exactly half the squared Hilbert–Schmidt norm of the commutator of $\sqrt N$ with $e^{\lambda P_L/2}$. Consequently
$
 \Gamma\ge\tfrac12 p_H(e^{\lambda/2}-1)^2\|[P_L,\sqrt N]\|_2^2
       \ge \frac{c'}s\|[P_L,\sqrt N]\|_2^2
$
uniformly on the compact set for small $s$. For singular $N$ the inequality follows by adding $\varepsilon I$ and using the supported exponential limit of §905.

If the phase invariance holds, the partition function at $P$ equals that at $\sigma_z P\sigma_z$ by conjugation with $\sigma_z\otimes U_{\rm env}$. Lieb's trace exponential concavity in $P\otimes I$ gives a partition function at the diagonal part at least as large as these two values. For singular $N$, apply the same argument to $N+\varepsilon I$ before taking the supported limit. The two physical diagonal populations are unchanged by this dephasing. Thus the same lower bound on $\Gamma$ holds for every $P$ in this case.

If $a_G\ge1/2$, the reverse budget already has $b\ge1/2$. Otherwise take $u=G^*/\|G\|$. Lemma 912.1 and $\|N\|=O(r)$ imply $\|[P_L,\sqrt N]\|_2^2 m_{-1}\ge c''>0$. The positive reference Schur comparison at zero gives
$t^2 s\|G\|^2 m_{-1}/c\le1$ where $c=1-r$. Therefore $\Gamma\ge c'''t^2\|G\|^2$ in the low $a_G$ branch, and $b$ has a positive uniform lower bound. As $s\log(1/s)\to0$, this verifies the required rate. The attaining family of §910 has a retained-diagonal reference tail, so it obeys the phase invariance for every faithful $P$, as well as the diagonal case when $P$ is taken diagonal. $\square$

## 追加锚（本行以下为增补区）

## 913. The Gibbs bound for arbitrary physical tails

**Theorem 913.1 (The Gibbs gap controls the physical cross block).** Let $Q=\operatorname{diag}(1,s)/(1+s)$, where $0<s<1$, and let $B_T\ge0$ be any finite-dimensional joint operator with actual retained marginal $rQ$, $r>0$. On retained operators use the identity lift. Write $P_H,P_L$ for the spectral projections of $Q$ in decreasing order, $N=(1+s)B_T$, and
$$
Z=\exp_{\operatorname{supp} B_T}(\log B_T+\log P-\log Q),\qquad
\Gamma=r-\operatorname{Tr}Z.
$$
Here the supported exponential compresses the additive retained logarithms to the support of $B_T$ and extends the result by zero. For $P$ in a fixed compact set of faithful qubit densities there are $c>0$ and $s_0>0$ depending only on that set such that, whenever $s<s_0$,
$$
\Gamma\ \ge\ \frac{c}{s}\|[P_L,\sqrt N]\|_2^2 .
$$
The constants are independent of the tail dimension, rank and positive eigenvalue floor.

*Proof.* Put $z=\operatorname{Tr}Z>0$, and let $P_Z$ be the retained marginal of $Z/z$. By the Gibbs identity of §889, the actual relative-entropy loss for $(Z/z,B_T/r)$ is
$$
\Delta_Z=\log(r/z)-D(P_Z\Vert P)\ge0 .
$$
The identity holds on the positive support because $\log Z$ there equals the compressed exponent and trace pairings with $Z$ ignore the kernel. In particular $z\le r$. The logistic point evaluation of §889 gives the amplitude comparison
$$
\|\sqrt Z-\sqrt{z/r}\sqrt{P_Z}\,Q^{-1/2}\sqrt{B_T}\|_2^2
\le4z\Delta_Z .
$$
We use the same logistic comparison before point evaluation to isolate the terms for each reference population.

If $z/r$ is bounded below sufficiently close to one, Pinsker and $D(P_Z\Vert P)\le\log(r/z)$ put $P_Z$ in a fixed compact faithful set. In the complementary case $\Gamma\ge c_0r$ for a fixed $c_0>0$. Since $\|P_L\sqrt N\|_2^2=\operatorname{Tr}(P_LN)=sr$, one has $\|[P_L,\sqrt N]\|_2^2\le 2sr$. This proves the assertion in that case. In the remaining case let $q_H,q_L$ be the two eigenvalues of $Q$ and put $X=\sqrt Z$, $Y=\sqrt{(z/r)B_T}$. The supported logistic inequality of §807, scaled by $z$, gives
$$
\int_{\mathbb R} w(t)
\left\|\sum_{j=H,L}q_j^{-it}\big(XP_Z^{it}P_j
     -q_j^{-1/2}P_Z^{1/2+it}P_jY\big)\right\|_2^2dt
 \le z\Delta_Z\le\Gamma,\qquad
 w(t)=\frac{\pi}{\cosh(2\pi t)+1}.
$$

Write the eigenvalues of $P_Z$ as $\nu_1,\nu_2$ with $\delta=\log(\nu_2/\nu_1)\ge0$. For each $j$ the summand is a sum of two exponentials at frequencies $\alpha_j=\log(\nu_1/q_j)$ and $\alpha_j+\delta$, with Hilbert–Schmidt coefficients $D_{1j},D_{2j}$. Its value at zero is $D_{1j}+D_{2j}$. Use the scalar functions $g_j(t)=e^{it\alpha_j}$ and $h_j(t)=e^{it\alpha_j}(e^{it\delta}-1)/\delta$, with $h_j=it g_j$ when $\delta=0$. The two coefficients in this basis are $D_{1j}+D_{2j}$ and $\delta D_{2j}$. At exact coincidence the second coefficient is zero. The Gram matrix of each pair for the weight $w$ has a uniform positive lower bound: the functions $1$ and $(e^{it\delta}-1)/\delta$ are independent in $L^2(w)$ for $\delta>0$, as are $1,it$ at zero, and the Gram matrix varies continuously on the compact interval of possible $\delta$. This continuity follows from $|(e^{it\delta}-1)/\delta|\le |t|$ and the finite second moment of $w$.

The two carrier frequencies differ by $\log(1/s)$. Cross Gram entries tend uniformly to zero as $s\to0$. Indeed the Fourier transform of $w$ is $k(x)=(x/2)/\sinh(x/2)$. A cross entry is $k$, a first divided difference of $k$, or a second divided difference expressed as an average of $k''$. All arguments differ from $\pm\log(1/s)$ by bounded amounts, and $k,k',k''$ decay there. The Gram matrix of the four functions therefore has a uniform positive lower bound for small $s$. Applying it coordinatewise to the Hilbert–Schmidt coefficients bounds each of the two summands at zero in squared norm by $C\Gamma$. In particular
$$
\|XP_L-q_L^{-1/2}\sqrt{P_Z}P_LY\|_2^2\le C\Gamma .
$$
Right multiplication by $P_H$ kills the first term. The compact lower bound on $P_Z$ and the lower bound on $z/r$ then give $\Gamma\ge c\,q_L^{-1}\|P_L\sqrt{B_T}P_H\|_2^2$. Since $q_L=s/(1+s)$ and the squared commutator norm is twice the squared cross-block norm, this gives the result. The argument uses the supported logistic inequality at the actual pair and allows any singular $B_T$. $\square$

**Corollary 913.2 (The sharp coefficient without a reverse spectral condition).** In the physical single-main-flag chart of Theorem 912.2, the sharp coefficient and common product recovery conclusion hold for every physical tail $N$ and compact faithful $P$, under the same $K<\infty$ and small-loss or small-coupling alternative. The reference can be saturated, provided the actual source is supported on it. The sharp family retains both reference directions and nonzero source coherence for every faithful fixed $P$ and $0<K<\infty$.

*Proof.* For a nonzero reverse edge, a projected resolvent mass $a_G\ge1/2$ gives $b\ge1/2$. If $a_G<1/2$, Lemma 912.1 and $\|N\|\le(1+s)r=o(1)$ give $\|[P_L,\sqrt N]\|_2^2\langle u,N^{-1}u\rangle\ge c$ for $u=G^*/\|G\|$. The supported reference Schur order gives $t^2s\|G\|^2\langle u,N^{-1}u\rangle\le1-r$. Theorem 913.1 hence gives $\Gamma\ge c' t^2\|G\|^2$. Thus $b$ has a fixed positive lower bound and the rate required in Theorem 912.2 holds. For a zero reverse edge use Theorem 909.1. Attainment uses the physical family of Theorem 910.1. $\square$

## 追加锚（本行以下为增补区）

## 914. The exact forward resolvent at finite loss

**Lemma 914.1 (An arrow matrix bound for the square-root overlap).** Let $J=\begin{pmatrix}1&w\\w^*&T\end{pmatrix}\ge0$, with $0\le T\le kI$ and $k>0$. Put $a=\langle e_0,\sqrt J e_0\rangle$ for the first standard coordinate and, for $x>0$, write
$$
D(x)=\langle e_0,(J+xI)^{-1}e_0\rangle-\frac1{1+x},
\qquad f_k(x)=\frac1{(1+x)^2(k+x)}.
$$
For any $0<\alpha<\omega$ with $\omega\ge1$,
$$
2(1-a)\le \frac2\pi
 \frac{\int_\alpha^\omega \sqrt x f_k(x)\,dx}{\int_\alpha^\omega f_k(x)\,dx}
 \int_\alpha^\omega D(x)\,dx
 +C_k\big(\sqrt\alpha+\omega^{-3/2}\big),
$$
where $C_k$ stays bounded for bounded $k$. As $\alpha\downarrow0$ and $\omega\uparrow\infty$ the prefactor of $\int_\alpha^\omega D$ tends to $g(k)$ of §909. In particular $2(1-a)\le g(k)(-\langle e_0,\log J\,e_0\rangle)$ with the extended log expectation at a singular matrix.

*Proof.* The Schur inverse gives
$$
S(x)=w(T+xI)^{-1}w^*,\qquad
D(x)=\frac{S(x)}{(1+x)^2}\left(1-\frac{S(x)}{1+x}\right)^{-1}.
$$
The ratio $D/f_k$ is nonincreasing. Indeed, $(k+x)S(x)$ is a nonnegative combination of the decreasing functions $(k+x)/(\lambda+x)$ for $\lambda\in[0,k]$. Also $S(x)/(1+x)$ decreases and is less than one for $x>0$ by positivity. Integrating the product of the increasing function $\sqrt x$ and this decreasing ratio against $f_k(x)dx$ on $[\alpha,\omega]$ gives at most the product of their means under the normalized same measure. This follows by integrating $(\sqrt x-\sqrt y)((D/f_k)(x)-(D/f_k)(y))\le0$ against two copies. The root integral gives $2(1-a)=(2/\pi)\int_0^\infty \sqrt x D(x)dx$. For $x$ near zero use $D(x)\le1/x$. For $x\ge1$, $S(x)\le1$ by the Schur order and $S(x)\le k/x$ by $\|w\|^2\le k$. Therefore $D(x)\le2k/x^3$. These two tail estimates give the stated error. The denominator at the full interval is $I(k,1)$. Its weighted numerator times $2/\pi$ is $(1+\sqrt k)^{-2}$. For instance, apply the root integral to the two-by-two matrix with $T=k$ and scalar $w$, divide by $|w|^2$, and take $w\to0$ using the Schur formula and dominated convergence. The left side divided by $|w|^2$ tends to $(1+\sqrt k)^{-2}$ by the Sylvester derivative, since $2(1-a)=\|\sqrt J e_0-e_0\|^2$. This proves the prefactor limit. The log integral is $\int_0^\infty D(x)dx$, including divergence when the first coordinate has nonzero kernel weight. $\square$

**Theorem 914.2 (The sharp coefficient at arbitrary loss in the single-main-flag chart).** Keep the physical chart, exact retained marginals, supported source, compact faithful $P$, and $K=\limsup r/s<\infty$ in Theorem 912.2. Allow all positive losses, arbitrary supported source cross blocks, and $\eta_{\rm op}\le1$. Then the same sharp coefficient and common product recovery conclusion hold. In particular no condition on the reverse spectral rate, on the size of the entropy loss, or on the size of $\eta_{\rm op}\sqrt{r/s}$ is required.

*Proof.* Corollary 913.2 handles subsequences with $\Delta\to0$ and also the case $K=0$. It suffices to consider a subsequence with $\Delta$ bounded below and finite $K>0$. Set $c=1-r$, $m=cs$, and let $H_f$ be the full unnormalized reference $H=(1+s)B$ with the reverse row removed. In the order main high, main low, tail, $H_f$ is the scalar $c$ and $mJ$, where $J$ has the form of Lemma 914.1 with $T=N/m$, $w=V_f/m$. Here $V_f$ denotes the actual nonzero row into the tail from the main low coordinate. The positivity of $J$ follows by taking the principal low and tail block of $H$. Its $T$ is at most $kI$ for all sufficiently small $s$ for every $k>K$.

First compare the actual return to the two-dimensional isometry determined by $J$. The bridge order gives $\|V_g\|_2^2\le c\,sr$, where $V_g$ denotes the actual reverse row into the tail. The Hilbert–Schmidt Sylvester estimate of §909 applied at $H_f$ gives $\|\sqrt H-\sqrt{H_f}\|_2=O(\|V_g\|_2)$, since the linear Sylvester term connects the scalar main high block to $mJ$ and its denominators are at least $\sqrt c$. This estimate also holds for singular $H_f$ by adding $\varepsilon I$ to both matrices, applying the positive endpoint estimate, and passing to the root limit. After weighting by $\operatorname{diag}(1,s)^{-1/2}$ on every environment flag the root difference is $O(\sqrt r)$ in Hilbert–Schmidt norm. Both weighted factors with $\sqrt P$ have squared norm one by their exact retained reference marginals, so their Gram returns have trace distance $O(\sqrt r)$. For $H_f$ the Gram contribution from tail weights has trace $r$ by the physical tail marginal. The main part is $c UPU^*$, where $U$ sends the high vector to the main high coordinate and the low vector to $\sqrt J e_0$. This is an isometry since the high coordinate is separate and $\|\sqrt J e_0\|=1$. Positivity of the actual source and its tail trace $r$ give $\|X\|_1\le\sqrt{(1-r)r}$, and $A_M=P+O(r)$ by the retained identity. Thus
$$
e=\|U_0 P U_0^*-UPU^*\|_1+o(1),
$$
where $U_0$ uses $e_0$ as its low vector. The error is uniform in tail dimension.

Let $p=\langle L,PL\rangle$, and let $z_P$ be the off-diagonal entry of $P$ at high and low. The difference of the two isometric states has trace norm squared
$$
4\big[p^2(1-a^2)+2|z_P|^2(1-a)\big]
\le 8\|PL\|^2(1-a).
$$
Indeed the normalized sum and difference of $e_0,\sqrt J e_0$ are orthogonal to each other and to the main high vector. In that basis the difference has only an edge from the normalized difference to the other two coordinates, with squared row norm $p^2(1-a^2)+2|z_P|^2(1-a)$. The degenerate case $a=1$ gives zero directly.

Next fix $0<\alpha<\omega$ and $0<\varepsilon<1$. At each resolvent parameter $\xi$ write $\mathcal R_A(\xi)\ge0$ for the pairing of the positive remainder of Lemma 871.1 with the actual source. Retain a fraction $1-\varepsilon$ of its integral on $[m\alpha,m\omega]$. The remaining fraction, together with the Gibbs term, still pays a fixed positive multiple of the full reverse budget by §§912–913, with constant depending on $\varepsilon$. The shallow and deep square completions of §910 therefore give
$$
\Delta\ge (1-o(1))T_{f,+}
          +(1-\varepsilon)\int_{m\alpha}^{m\omega}\mathcal R_A(\xi)\,d\xi .
$$
Only the positive remainder and Gibbs budget have been split. The principal quadratic, its linear term and the source penalty have their full coefficients in that completion. No small-loss or small-coupling hypothesis enters the completion. For a zero reverse edge the completion from §909 applies and the same remainder can be retained. At a singular reference endpoint obtain the inequality by fixed-data mixing as in §912. In this use the cutoff can be fixed by $d=\sqrt{\log(1/r)}+\log(1/r)\sqrt{s(1+\log(1/s))}$ from the uniform reverse budget, independently of the mixing parameter.

Define $D^0(x)=S(x)/(1+x)^2$ for the arrow $J$. The deep part of the scaled forward row has squared norm at most $e^{-d}/c$ by $w^*w\le T$ and the spectral split at $s e^{-d}$. It follows on the fixed window that
$$
T_{f,+}\ge p\int_\alpha^\omega D^0(x)dx-o(1).
$$
Here the full forward integrand becomes $(A_M)_{LL}D^0(x)$ after changing variables $\xi=mx$, and $(A_M)_{LL}=p+O(r)$. Also
$$
\int_{m\alpha}^{m\omega}\mathcal R_A(\xi)\,d\xi
 =p\int_\alpha^\omega [D(x)-D^0(x)]dx+o(1).
$$
To see this, use the exact resolvent identity of §871 to express the remainder as the full inverse difference minus the principal top quadratic and plus the two linear cross terms. On the fixed scaled window, the scaled full and pinched resolvents and the scaled principal terms are bounded in operator norm by constants depending on $\alpha,\omega,k$. In the full pairing the parts from the source tail and its cross block then cost $O(r+\sqrt r)$. The linear source terms have the same bound. In the order main high followed by the arrow block, the full scaled reference has top diagonal $c/m=1/s$ and top off-diagonal of bounded norm by the reverse row estimate. At $x\ge\alpha$ its Schur correction on $J+xI$ has norm $O(s)$. The lower inverse block differs from $(J+xI)^{-1}$ by $O(s)$ by the resolvent identity and the inverse bounds, and the off-diagonal and high-block increments are $O(s)$. In the principal quadratic the reverse terms have a factor at most $(1/s+x)^{-1}$, so only the forward principal entry contributes in the limit. This proves the stated remainder formula without estimating the logarithm at zero.

As $D\ge D^0\ge0$, the preceding bounds give
$$
\Delta\ge (1-\varepsilon)p\int_\alpha^\omega D(x)dx-o(1).
$$
The integrated principal forward term on this fixed window is uniformly bounded, so its relative error can be applied after restricting it to the window. Apply Lemma 914.1 to the isometric error bound with this integral estimate. On the subsequence with positive lower loss and compact faithful $P$, the root tail error divided by $\Delta$ vanishes as $\alpha\downarrow0,\omega\uparrow\infty$. Take the limits in that order after the sequence limit, then let $\varepsilon\downarrow0$ and $k\downarrow K$. This gives the sharp normalized coefficient $4g(K)$. Attainment is the family in §910, and the same product bound follows directly from the general supported amplitude comparison of §909. $\square$

## 追加锚（本行以下为增补区）

## 915. Allocating tail mass across several main modes

**Lemma 915.1 (The sharp trace-norm bound for the linear forward block).** Let $D>0$ have trace one and eigenvalues $d_i$, and let $T\ge0$ have trace $k$ and eigenvalues $\beta_j$. Let $W$ be a matrix from the tail to the main space such that $W$ vanishes on the kernel of $T$. Write $Y$ for the solution of $\sqrt D Y+Y\sqrt T=W$ that vanishes on the kernel. With the functions $g$ and $I$ of §909, one has
$$
\|\sqrt D Y\|_1^2
 \le g(k)\sum_{i,j:\,\beta_j>0}|W_{ij}|^2 I(\beta_j,d_i).
$$
The bound is sharp for every $D$ and every $k>0$. In particular one can attain equality with $T=kD$ and $W=uD$ for every $u\ne0$, including arbitrarily small $u$ for which the block matrix with diagonals $D,T$ and bridge $W$ is positive.

*Proof.* First, $g$ is concave on the positive half-line. To see this, put $v=\sqrt x$ and use the integral Taylor formula for $-\log v$ to write
$$
g(x)^{-1}
=1+2\int_0^1\frac{1-a}{(1-a+a\sqrt x)^2}\,da .
$$
For positive functions $f$ on a finite measure space with finite $\int 1/f$, the functional $(\int 1/f)^{-1}$ is increasing and concave in $f$. Indeed it is the infimum of $\int f h^2$ over real $h$ with $\int h=1$, by Cauchy–Schwarz and its equality case. Use the measure with one atom of weight one, where $f=1$, and density $2(1-a)$ on the interval, where $f=(1-a+a\sqrt x)^2$. The latter is concave in $x$ by expansion of the square. This proves concavity of $g$, including at zero by its continuous extension. Its monotonicity was proved in §909.

By trace-norm duality, test $\sqrt D Y$ against a rectangular contraction $C$. In the two eigenbases apply Cauchy–Schwarz with the positive weights $I(\beta_j,d_i)$. The square of the trace pairing is at most the displayed quadratic energy times
$$
\sum_{i,j:\,\beta_j>0}d_i g(\beta_j/d_i)|C_{ij}|^2 .
$$
The identity for the weights is the scalar root-to-logarithm ratio of §909. The squared moduli of a contraction have row and column sums at most one. For each $i$ apply concavity to the weights $|C_{ij}|^2$ and their remaining weight at zero. Then apply concavity with weights $d_i$. The resulting bound is
$$
 \sum_i d_i g\!\left(\frac{\sum_j |C_{ij}|^2\beta_j}{d_i}\right)
 \le g\!\left(\sum_{i,j}|C_{ij}|^2\beta_j\right)\le g(k).
$$
This proves the claim without any dimension or lower spectral bound. For the stated proportional allocation, $\sqrt D Y=uD/(1+\sqrt k)$ and the energy is $|u|^2 I(k,1)$. The scalar identity gives equality. The block is positive for $|u|^2\le k$. When $k=0$ both sides vanish. $\square$

**Theorem 915.2 (The exact overlap and entropy bound for a flat main spectrum).** Let $D=dI_n$ with $d=1/n$, and let $J=\left(\begin{smallmatrix}D&W\\W^*&T\end{smallmatrix}\right)\ge0$ on a main space plus a tail, with $\operatorname{Tr}T=k$. Let $E$ be the main inclusion into this space. Add a separate copy of the main space for the retained high coordinate. Define two isometries $U_0,U$ from the retained qubit tensored with the main space to the resulting joint space. Their high components both identify the separate main copy, while their low components are respectively $E$ and $\sqrt J E/\sqrt d$. For any retained qubit density $P$, write $L$ for its low unit vector in this physical basis. Then
$$
\|U_0(P\otimes D)U_0^*-U(P\otimes D)U^*\|_1^2
 \le 4\|PL\|^2 g(k)\operatorname{Tr}\big[D(\log D-E^*\log J E)\big].
$$
Use the extended logarithmic expectation at a singular matrix and interpret the inequality directly as zero when $W=0$. The coefficient is sharp for every $n$ and $k>0$ and any fixed faithful $P$.

*Proof.* Put $S=\sqrt J$. In an orthonormal eigenbasis $e_i$ of the compression $E^*SE/\sqrt d$, write the eigenvalues as $a_i\in[0,1]$. The vectors $S E e_i/\sqrt d$ are orthonormal. Their tails have norms $b_i=\sqrt{1-a_i^2}$ and are mutually orthogonal. For $b_i>0$ denote their unit directions by $f_i$. On the span of $E e_i,f_i$ compress $S$ to the positive matrix $S_i$. The vector $S E e_i$ is already in that span. Hence the first diagonal entry of $S_i^2$ is $d$, the first diagonal entry of its square root is $\sqrt d a_i$, and its second diagonal entry is at most $\beta_i=\langle f_i,T f_i\rangle$. The last assertion follows from $\|S_i f_i\|^2\le\|S f_i\|^2$. Compression and operator concavity of the logarithm give
$$
 \langle E e_i,\log J\, E e_i\rangle
 \le \langle E e_i,\log(S_i^2)\, E e_i\rangle .
$$
For a singular matrix apply the logarithm compression to $S+\eta I$ and pass to the extended expectations as $\eta\downarrow0$. The logarithm compression itself follows by integrating the inverse Schur order for each positive resolvent. Apply Lemma 914.1 to $S_i^2/d$. With $\ell_i=\log d-\langle E e_i,\log J\, E e_i\rangle\ge0$ this yields
$$
 2(1-a_i)\le g(\beta_i/d)\ell_i .
$$
If $b_i=0$ the displacement is zero and $E e_i$ is an eigenvector of $S$ with eigenvalue $\sqrt d$. Set $\beta_i=0$ there. The tail directions used for positive $b_i$ are orthonormal, so $\sum_i\beta_i\le k$.

Decompose the two isometric mixed states by $e_i$. The trace difference for the $i$th normalized pair is at most $2\|PL\|\sqrt{2(1-a_i)}$ by the two-vector trace calculation of §914. The triangle inequality and Cauchy–Schwarz bound the square of the total by
$$
 4\|PL\|^2\left(\sum_i d g(\beta_i/d)\right)\left(\sum_i d\ell_i\right).
$$
Concavity and monotonicity give the desired coefficient. If a logarithmic expectation diverges the bound holds in the extended sense. To see sharpness use one tail copy with $T=kD$ and $W=uD$ for $0<u<\sqrt k$. The difference is an orthogonal sum of equal scalar blocks weighted by $d$ and each scalar loss is the same. As $u\downarrow0$, the ratio of the squared trace difference to $4\|PL\|^2\operatorname{Tr}[D(\log D-E^*\log J E)]$ tends to $g(k)$ by the scalar expansions of §§909 and 914. $\square$

## 追加锚（本行以下为增补区）

## 916. Ordinary Petz with a product main environment of arbitrary rank

**Theorem 916.1 (The sharp coefficient with several main flags).** Use the physical qubit reference of §914, replacing the main environment flag by a state $D$ with $D\ge\kappa I$ for a fixed $\kappa>0$. In unnormalized reference coordinates the main block is $c\,\operatorname{diag}(D,sD)$, where $c=1-r$. The physical reverse block $V_g$ joins main high to tail low, and the physical forward block $V_f$ joins main low to tail high. All other bridge entries are zero. Keep the exact retained reference marginal $Q=\operatorname{diag}(1,s)/(1+s)$, the physical tail $N$ with retained marginal $r\operatorname{diag}(1,s)$, and $K=\limsup r/s<\infty$ as $r,s\to0$. The actual source has main block $A_M=cP_M\otimes D$, tail trace $r$, retained marginal $P$ in a fixed compact faithful set, and any cross block $X$ that gives a positive source supported on the reference. Let $e,\Delta$ have their meanings in §914. If $\Delta\to0$ along positive loss, then
$$
\limsup\frac{e^2\langle L,PL\rangle}{\Delta\|PL\|^2}\le4g(K).
$$
If $D$ is flat, the same estimate holds along all positive-loss sequences. The coefficient is attained for every fixed $D$ and faithful $P$ at $0<K<\infty$, with both reference directions and nonzero source coherence, and the ordinary common product recovery bound of §909 holds.

*Proof.* The compact source floor and the retained marginal identity give $P_M=P+O(r)$ and a fixed positive lower bound on $A_M$. Put $\ell=\log(1/r)$, $\Lambda=\log(1/s)$ and $m=cs$. All inverses of $N$ at zero are supported inverses. Put $C=A_T-X^*A_M^{-1}X$, $Y_X=A_M^{-1/2}X$, and $\mu=\|Y_X\|_2^2$. The entropy split in §889 still holds. The main term is $c D(P_M\Vert P)$ because both main blocks share the same environmental factor. The remaining baseline entropy pays the Gibbs quantity $\mathcal H$ and $\operatorname{Tr}(Y_X L_0Y_X^*)$, where on the tail support $S$
$$
L_0=-\log N_S-\Lambda P_S P_LP_S-C_0 I_S\ge(\ell-O(1))I_S .
$$
Here $P_L$ denotes the physical low tail projection. The order bound follows from $N\le 2r\operatorname{diag}(1,s)$ and supported logarithm order as in §909. The Gibbs proof gives $\|\sqrt C-G_T^*\|_2^2\le C_1\mathcal H$ and bounds the pinched baseline trace residual by $O(\sqrt{r(\mathcal H+\mu)})$. In the main block this last estimate uses $\|A_M-cP\otimes D\|_1=c\|P_M-P\|_1$ and the physical marginal identity in §889.

The positive remainder $\mathcal R_A(\xi)$ of §871, paired with the actual source, and $\mathcal H$ pay $R_b=\|V_g\|_2^2/s$ with a fixed coefficient. To verify this, apply the integrated $W_{0,\xi}$ comparison in §912 with the same positive Schur source $C$. On $[0,1]$ the main high inverse dominates a fixed multiple of its projection, so the resulting reference amplitude term is at least a constant times the sum of $a_i\|v_i\|^2/s$. The row $v_i$ is the $i$th reverse row in an eigenbasis of $D$ and $a_i$ is the projected resolvent mass in Lemma 912.1 for $v_i^*/\|v_i\|$. Ignore zero rows. For $a_i<1/2$, Lemma 912.1 gives $\|[P_L,\sqrt N]\|_2^2\langle v_i^*/\|v_i\|,N^{-1}v_i^*/\|v_i\|\rangle\ge c_1>0$. Positivity of the reference gives $\|v_i\|^2\langle v_i^*/\|v_i\|,N^{-1}v_i^*/\|v_i\|\rangle\le c d_i$. Thus $\Gamma\ge c_2\|v_i\|^2/(s d_i)$ by Theorem 913.1. Summing for these rows uses $\sum_i d_i=1$. The other rows are paid by the positive remainder and the Gibbs comparison above. Splitting the resulting lower bound retains a fixed multiple of $\mathcal H$ as well. This argument works if one keeps any fixed positive fraction of the remainder. At a reference support boundary use fixed-data mixing with the pinched reference as in §912.

For the principal quadratic and signed linear integral of §871 define $U=A_M^{1/2}M^{-1}V_f$, $B=A_M^{1/2}M^{-1}V_g$, where the two bridges are extended as main-by-tail blocks. In particular $\|B\|_2^2=O(s R_b)$. Before applying the fixed output factor $A_M^{1/2}$, the scalar profiles in each environmental row are $m d_i/(m d_i+\xi)$ and $c d_i/(c d_i+\xi)$. In each row the bounds for these profiles in the interval $d_i\in[\kappa,1]$ hold with constants depending only on $\kappa$. Equivalently, after the output factor, the two left profile matrices are conjugates by $A_M^{1/2}$ of the corresponding diagonal profiles on their main retained subspaces. This conjugation is uniformly bounded in both directions. On the image of each bridge it gives the same profile errors below. The initial columns retain their physical right supports, $UP_L=0$ and $BP_L=B$.

Split the positive tail eigenvalues at $s e^{-d_0}$ with $d_0=\sqrt\ell$ and denote the shallow and deep projections by $E_+,E_-$. The physical low tail mass gives $\|P_LE_+\|\le\delta=\sqrt{r e^{d_0}}$. As in §910 the off-diagonal block of $L_0$ has norm at most $\Lambda\delta=o(1)$. Bound $L_0$ below by its block diagonal minus the identity and use this weight for square completion. Its floor is $\ell-O(1)$. Write $T_{f,+}$ for the shallow forward principal energy. The squared norm of its linear integral is $O((1+d_0)T_{f,+})$ by the scalar estimates of §896 row by row, using that the output vectors in different environmental rows remain orthogonal. The shallow reverse energy and its linear integral squared divided by the floor are both $O(\ell\delta^2\|B\|_2^2)=o(R_b)$. This uses the upper log depth $\Lambda+d_0$ and the reverse bound on $B E_+$. Cauchy–Schwarz controls their mixed quadratic by the product of the two energy square roots. After completion, the shallow forward energy retains coefficient $1-o(1)$, the reverse cost is $o(R_b)$, and the squared norm of the shallow centre is $o(T_{f,+}+R_b)$.

For the deep columns put $Z=UE_-$, $Y=BE_-$, $J_D=E_-(\log m-\log N_S)E_-$ and $W_D=E_-P_LE_-$. The deep source weight is $L_D=J_D+\Lambda(I-W_D)-O(1)I$. The leading linear and quadratic terms are
$$
 k_0=(Z+Y)J_D+\Lambda Y,\qquad
 T_0=\operatorname{Tr}((Z+Y)J_D(Z+Y)^*)+\Lambda\|Y\|_2^2 .
$$
The errors are $O_2(\|Z\|_2+\|Y\|_2)$ and $O((\|Z\|_2+\|Y\|_2)^2)$, respectively. These are obtained by fitting both profiles with one below $m$, then with zero and one on $[m,c]$. The first error has operator size $C\xi/m$. The second has size $C(m/\xi+\xi/c)$. Against $(\beta+\xi)^{-1}$ both errors have bounded integrals, and the two decaying profiles handle the upper tail. The compact range of all $d_i$ makes the constants uniform.

Here are the estimates in the deep fitted expression. Put $D_1=(Z+Y)L_D-k_0$. Its principal parts are $(\Lambda-O(1))Z$ and $-(\Lambda+O(1))Y$. The error is bounded by $C\Lambda\delta(\sqrt{T_{f,+}}+\|B\|_2)$ since $ZP_L=-UE_+P_L$ and $Y(I-W_D)=BE_+P_LE_-$. The first bound also uses $\|UE_+\|_2\le C\sqrt{T_{f,+}}$, obtained by integrating on $[0,m]$ with $\|N\|=O(s)$. The exact fitted value is
$$
 T_0-\|k_0 L_D^{-1/2}\|_2^2
 =\Re\operatorname{Tr}((Z+Y)D_1^*)-\Lambda\Re\operatorname{Tr}(ZY^*)
  -\|D_1L_D^{-1/2}\|_2^2 .
$$
With $a=d_0-O(1)$, inverse comparison with $aI+\Lambda(I-W_D)$ gives
$$
 \|Z L_D^{-1/2}\|_2^2\le
 \frac{\|Z\|_2^2}{a+\Lambda}+
 \frac{\Lambda\|Z W_D^{1/2}\|_2^2}{a(a+\Lambda)}.
$$
Thus the pure $Z$ term retains a fixed multiple of $\min(d_0,\Lambda)\|Z\|_2^2$. All leakage terms are absorbed because each fixed power of $\ell$ times $\delta$ tends to zero. The mixed cost is bounded by $C(1+\Lambda)\|Z\|_2\|Y\|_2$ using the floor $\ell-O(1)$ and $\Lambda\le\ell+O(1)$. The pure $Y$ cost is bounded by $C(1+\Lambda)\|Y\|_2^2$. These terms consume vanishing fractions of the deep and reverse budgets since $s(1+\Lambda)^2\to0$. Finally the fitted centre $k_0 L_D^{-1}$ is $O_2(\|Z\|_2+\|Y\|_2+\delta\sqrt{T_{f,+}})$ by the identity defining $D_1$ and the floor. This absorbs the stated errors on returning to the exact integrals. The remaining centred source squares are nonnegative with weights bounded below by $\ell-O(1)$.

We have proved that $\Delta$ pays, with uniform positive coefficients, $\mathcal H$, $R_b$, the growing deep forward budget and both centred squares. It pays $(1-o(1))T_{f,+}$. The centre bounds imply $\mu=o(\Delta)$. The same completion works after reserving $(1-\varepsilon)\int_{m\alpha}^{m\omega}\mathcal R_A(\xi)\,d\xi$ for any fixed $\varepsilon,\alpha,\omega>0$ with $\alpha<\omega,\varepsilon<1$. The unreserved remainder dominates $\varepsilon\int\mathcal R_A$, and all principal terms and the source penalty retain their coefficients. The cutoff and the reverse budget can be fixed independently of the reference mixing parameter. This proves the entropy estimates at saturation by fixed-data passage to the limit.

Suppose first $\Delta\to0$. The source cross trace is $o(\sqrt\Delta)$ by the main floor and its bounded rank. The reference linear Sylvester term at $M\oplus N$ has normalized forward main-column norm $O(\sqrt\Delta)$ by the paid forward budgets. In fact the shallow bound follows from $\|UE_+\|_2\le C\sqrt{T_{f,+}}$ and each Sylvester denominator is at least $\sqrt{m\kappa}$. The deep forward norm after normalization is $o(\sqrt\Delta)$ by the growing deep budget. The normalized reverse main high columns cost $O(\sqrt{sR_b})=o(\sqrt\Delta)$. The full linear root term divided by $\sqrt s$ has Hilbert–Schmidt norm $O(\sqrt\Delta)$ because the reverse denominators are bounded below and $\|V_g\|_2^2=sR_b$. Hence the endpoint root estimate of §909 bounds the exact weighted factor increment by $O(\sqrt\Delta)=o(1)$ and gives $o(\sqrt\Delta)$ error in its linear approximation on the main columns. For the latter use the exact mixed Sylvester equation for each column as in §909, with each main eigenvalue at least $m\kappa$. Pairing with the baseline tail costs $O(\sqrt{r\Delta})$ and the quadratic factor term costs $O(\Delta)$. The baseline trace residual is also $o(\sqrt\Delta)$ by the Gibbs bound.

Use scaled forward data $J=\left(\begin{smallmatrix}D&W_f\\W_f^*&T\end{smallmatrix}\right)$, $T=N/m$, $W_f=V_f/m$ in the main low and tail block. Let $Y_f$ be the linear Sylvester matrix of Lemma 915.1 for $W_f E_+$. The only leading trace term has norm $2c\|PL\|\|\sqrt D\,Y_f\|_1$. To obtain the factor, the baseline main root after weighting is $\sqrt c\, I_2\otimes\sqrt D$. The main low rows of the weighted forward linear term are $\sqrt c\, Y_f$, so their product is the tensor of $PL$ with $c\sqrt D\,Y_f$. The top energy is exactly
$$
 T_{f,+}=c(P_M)_{LL}\sum_{i,j:\,j\ {\rm shallow}}|(W_f)_{ij}|^2 I(\beta_j/m,d_i),
$$
where here $\beta_j$ are the unscaled tail eigenvalues. Lemma 915.1 and $\operatorname{Tr}T=(1+s)r/m$ give the claimed inequality along small loss.

It remains to consider $D=dI_n$, $d=1/n$, along subsequences where $\Delta$ is bounded below. The proof in §914 of the isometric residual applies with a main high block $cD$ in place of the scalar $c$. In detail, $\|V_g\|_2^2\le csr$ follows from positivity and the physical low mass, so the endpoint root comparison after removing the reverse block gives weighted Hilbert–Schmidt error $O(\sqrt r)$ by the uniform main high floor. Since both weighted factors have norm one, their Gram trace error is $O(\sqrt r)$. The environmental tail contribution for the remaining Petz factor has trace $r$. Its main contribution is $c U(P\otimes D)U^*$ with the isometry of Theorem 915.2, since $E^*J E=D$. Source positivity and the exact marginal give $\|X\|_1=O(\sqrt r)$ and $A_M=cP\otimes D+O_1(r)$. Consequently $e$ differs by $o(1)$ from the isometric trace difference in Theorem 915.2.

Write $\mathcal D(x)=E^*(J+xI)^{-1}E-(D+xI)^{-1}$. On any fixed window $[\alpha,\omega]$ the reservation argument of §914 gives
$$
 \Delta\ge(1-\varepsilon)p\,\operatorname{Tr}D\int_\alpha^\omega\mathcal D(x)\,dx-o(1),
 \qquad p=\langle L,PL\rangle .
$$
For this identity the forward principal term becomes $c(P_M)_{LL}$ times the trace against $D$ of the first quadratic resolvent at scale $m$. Reinstating its deep columns changes the window integral by $o(1)$ since $W_f^*D^{-1}W_f\le T$ gives $\|W_f E_-\|^2\le e^{-d_0}/c$. The positive remainder contributes the exact difference between the full increment and that quadratic, up to $o(1)$. Indeed the scale-$m$ high main block $D/s$ has inverse of size $O(s)$. Its coupling into the arrow is bounded after scaling, so its Schur correction is $O(s)$ on the fixed window. The scaled full resolvent, pinched resolvent and principal terms are bounded in operator norm there. Pairing them with the tail source and the source cross block costs $O(r+\sqrt r)$. This identifies the exact window cost and works at saturation by the same mixing argument.

To transfer the finite-window estimate uniformly across singular tails, apply the proof of Theorem 915.2 to $J+\alpha I$, whose main diagonal is $(d+\alpha)I_n$. Use the physical state weights $d$, the isometry with low part $\sqrt{J+\alpha I}E/\sqrt{d+\alpha}$, and the displaced logarithm loss
$$
 L_\alpha=\operatorname{Tr}D\big[\log(D+\alpha I)-E^*\log(J+\alpha I)E\big]
 =\operatorname{Tr}D\int_\alpha^\infty\mathcal D(x)\,dx .
$$
The compressed tail costs in that proof sum to at most $\operatorname{Tr}T+n\alpha$ because at most $n$ orthogonal tail directions are used. Concavity with the state weights $d$ gives coefficient at most $g((\operatorname{Tr}T+n\alpha)/(1+n\alpha))$. The isometry change has operator norm $O(\sqrt\alpha)$ by scalar calculus for the shifted root and the uniform floor on $d$. The omitted window cost above $\omega$ is $O(\omega^{-2})$ uniformly, by the exact Schur formula and the $O(x^{-3})$ main resolvent increment, using bounded $\|W_f\|,\|T\|$. Let the sequence tend to the limit at fixed window, then let $\omega\uparrow\infty$, $\alpha\downarrow0$ and $\varepsilon\downarrow0$. The loss floor and continuity of $g$ prove the claimed normalized bound.

The attaining family of §910 tensored with $D$ gives the same loss and trace error and stays physical with both directions and source coherence. The common product recovery estimate follows from the general supported amplitude estimate in §909, which applies to the present physical pair. $\square$

## 追加锚（本行以下为增补区）

## 917. Arbitrary-loss bounds for a nonflat product main spectrum

**Lemma 917.1 (Diagonal resolvent comparison for a matrix main block).** Let $D>0$ have trace one, with eigenvalues $d_i$ and eigenvectors $v_i$. Let $J=\left(\begin{smallmatrix}D&W\\W^*&T\end{smallmatrix}\right)\ge0$ with $T\ge0$, and let $E$ be the main inclusion. For $b\ge\|T\|$ put
$$
\Phi(D,b)=\sum_i d_i g(b/d_i)
$$
with $g$ of §909. Form the two physical isometries as in Theorem 915.2, now with second low part $\sqrt J E D^{-1/2}$ and physical state $P\otimes D$. Write $e_J$ for the trace norm of the difference between the two isometric states. Then
$$
 e_J^2\le4\|PL\|^2\,\Phi(D,b)\,\operatorname{Tr}D\big(\log D-E^*\log J E\big).
$$
Here the logarithmic expectations can be infinite. In particular $\Phi(D,b)\le g(nb)\le1$, where $n$ is the main dimension.

*Proof.* If $b=0$, positivity forces $W=0$ and the two isometric states agree. Otherwise put $R_D(x)=(D+xI)^{-1}$ and
$$
 F(x)=T+xI-W^*R_D(x)W,\qquad
 h_i(x)=\langle v_i,[E^*(J+xI)^{-1}E-R_D(x)]v_i\rangle .
$$
The Schur inverse gives
$$
 h_i(x)=\frac{\langle W^*v_i,F(x)^{-1}W^*v_i\rangle}{(d_i+x)^2}.
$$
The ratio of $h_i(x)$ to $f_i(x)=(d_i+x)^{-2}(b+x)^{-1}$ is nonincreasing. Indeed $F(x)>0$ and
$$
 \frac{d}{dx}\frac{F(x)}{b+x}
 =\frac{bI-T+W^*R_D(x)W+(b+x)W^*R_D(x)^2W}{(b+x)^2}\ge0.
$$
Inversion reverses the order. As in Lemma 914.1, integrate this ratio against $f_i(x)dx$ and use the opposite monotonicity of $\sqrt x$. The same inequality on finite windows follows by integrating the product of the two signed differences under two copies of the normalized measure. Passing to the full interval gives
$$
 \frac{2}{\pi\sqrt{d_i}}\int_0^\infty\sqrt x\,h_i(x)\,dx
 \le g(b/d_i)\int_0^\infty h_i(x)\,dx.
$$
The ratio of the two integrals of $f_i$ is the scalar one of Lemma 914.1 after $x=d_i y$. The left side is $2(1-a_i)$ where $a_i=\langle E v_i,\sqrt J E v_i\rangle/\sqrt{d_i}$. The integral on the right is $\ell_i=\log d_i-\langle E v_i,\log J E v_i\rangle$. The integral formulas follow by the scalar root and logarithm representations on each spectral coordinate. Near zero $0\le h_i(x)\le1/x$ and at infinity $h_i(x)=O(x^{-3})$, so the root integral converges. The log integral has its extended interpretation.

Decompose $P\otimes D$ as a sum with weights $d_i$ of $P$ on the $i$th environmental coordinate. In each pair of isometries the high vector is unchanged and the two low vectors have overlap $a_i\in[0,1]$. The trace estimate of §914 bounds the $i$th normalized trace difference by $2\|PL\|\sqrt{2(1-a_i)}$. The triangle inequality and Cauchy–Schwarz with weights $d_i$ give the stated estimate because $\sum_i d_i\ell_i$ is the logarithmic cost. Concavity gives $\Phi(D,b)\le g(\sum_i b)=g(nb)$. $\square$

**Proposition 917.2 (Sharp exact cost for the square-root cross block and a strict full-return separation).** Keep the assumptions of Lemma 917.1 and let $Z$ be the main-to-tail block of $\sqrt J$. Write $\mathcal L=\operatorname{Tr}D(\log D-E^*\log J E)$ and $k=\operatorname{Tr}T$. Then
$$
 \|\sqrt D Z\|_1^2\le g(k)\mathcal L.
$$
The constant is sharp. There exist positive definite $J$ with main rank two and tail rank one for which the full isometric trace difference for a diagonal faithful $P$ is strictly greater than $2\langle L,PL\rangle\|\sqrt D Z\|_1$.

*Proof.* Write $J=U\operatorname{diag}(\lambda_a)U^*$ with main and tail rows $U_M,U_T$ in the eigenbasis of $D$. Put $f(x)=x-1-\log x$. Since $J_{MM}=D$, the linear moment terms cancel and
$$
 \mathcal L=\sum_{i,a} d_i |(U_M)_{ia}|^2 f(\lambda_a/d_i).
$$
For a main-by-tail contraction $C$ put $F=CU_T$. The relation $U_MU_T^*=0$ allows us to subtract $\sqrt{d_i}$ in each row of the trace pairing with $\sqrt D Z$. Weighted Cauchy–Schwarz bounds its square by $\mathcal L$ times
$$
 \sum_{i,a}d_i|F_{ia}|^2\,g(\lambda_a/d_i).
$$
Terms with $\lambda_a=d_i$ have zero numerator. If $\mathcal L<\infty$, the main rows have zero coefficient on the kernel of $J$, so the zero-eigenvalue terms also vanish in the pairing. If $\mathcal L=\infty$ and $k>0$ the inequality is immediate. The weights have total mass at most one. Their first moment is $\operatorname{Tr}(CTC^*)\le k$. Concavity, with any unused mass at zero, bounds the sum by $g(k)$. The zero-tail case is immediate. Trace-norm duality proves the inequality. On $J=\left(\begin{smallmatrix}1&u\\u&k\end{smallmatrix}\right)\otimes D$ the scalar expansion as $u\downarrow0$ gives the exact coefficient of Lemma 915.1 also for the logarithmic cost.

For strict separation use the positive definite square root
$$
 \sqrt J=\frac1{\sqrt{11}}
 \begin{pmatrix}2&1&1\\1&2&0\\1&0&2\end{pmatrix},
 \qquad
 D=\frac1{11}\begin{pmatrix}6&4\\4&5\end{pmatrix}.
$$
The first two coordinates are main. Direct multiplication gives $\|\sqrt D Z\|_1=\sqrt6/11$. The exact low-state difference is
$$
 \frac1{11}\begin{pmatrix}-1&0&2\\0&0&1\\2&1&1\end{pmatrix}.
$$
The unscaled matrix has characteristic polynomial $\lambda^3-6\lambda-1$, with two negative roots and positive root $\lambda_+>\sqrt6$. Its trace is zero. Hence its trace norm is $2\lambda_+$, giving the strict separation after multiplying by the physical low weight. This also gives a physical limiting reference of §916. Take the indicated scalar tail as high and add the unused low filler of trace $sr$. For $m=cs$ choose $r=5s/(11+5s)$ so the actual high tail is $mT$, and take the main low bridge $mW$. The normalized forward arrow is $J$ plus the uncoupled low filler. The other retained marginal identities are exact because the sectors have orthogonal environments. With the product source and zero source cross block the physical main return converges to the stated isometric pair by §916. $\square$

**Theorem 917.3 (The coefficient four for all loss in the product main chart).** Keep the data of Theorem 916.1, with any main spectrum $D\ge\kappa I$. At arbitrary positive loss,
$$
 \limsup\frac{e^2\langle L,PL\rangle}{\Delta\|PL\|^2}
 \le 4\limsup\Phi(D,K)\le4g(\lfloor1/\kappa\rfloor K)\le4.
$$
In particular this whole chart has $\limsup e^2/\Delta\le4$. The sharp coefficient $4g(K)$ holds at arbitrary positive loss if the forward arrow satisfies $[D,W_f(T+xI)^{-1}W_f^*]=0$ for all $x>0$, with $J,T,W_f$ as in §916. In that class the proportional family of §916 attains the coefficient.

*Proof.* For $\Delta\to0$ use Theorem 916.1 and $\Phi(D,K)\ge g(K)$ since $d_i\le1$. Consider a subsequence with loss bounded below. The window cost and isometric approximation in §916 apply to every $D$ in the asserted range. In detail, in the normalized arrow $E^*J E=D$ and $\sqrt J E D^{-1/2}$ is an isometry. In removing the reverse bridge the main high eigenvalues have the same fixed floor. Hence the weighted root error is $O(\sqrt r)$ and $e=e_J+o(1)$. The finite-window proof uses the same floor on $D$ to eliminate the scaled high block $D/s$. It otherwise uses only the entropy completion, the exact physical bridge supports, and the fixed-window resolvent bounds. Thus, with $p=\langle L,PL\rangle$ and $\mathcal D(x)=E^*(J+xI)^{-1}E-(D+xI)^{-1}$, for each fixed $0<\alpha<\omega$ and $0<\varepsilon<1$ it gives
$$
 \Delta\ge(1-\varepsilon)p\int_\alpha^\omega\operatorname{Tr}D\mathcal D(x)\,dx-o(1).
$$
The upper tail above $\omega$ is $O(\omega^{-2})$ since the resolvent increment is $O(x^{-3})$, uniformly under bounded $\|T\|$ and $\|W_f\|$. Put $D_\alpha=D+\alpha I$ and $J_\alpha=J+\alpha I$. Use the isometry obtained from $J_\alpha,D_\alpha$ but keep the physical mixture weights $d_i$. The proof of Lemma 917.1 applies with those weights and with scalar comparisons at the diagonal scales $d_i+\alpha$. It gives
$$
 e_{J_\alpha}^2
 \le4\|PL\|^2
 \left[\sum_i d_i g\!\left(\frac{\|T\|+\alpha}{d_i+\alpha}\right)\right]
 \int_\alpha^\infty\operatorname{Tr}D\mathcal D(x)\,dx .
$$
The root change is $O(\sqrt\alpha)$ in the isometry operator norm by the uniform floor, so it is also $O(\sqrt\alpha)$ in trace difference of the normalized mixtures. Use $\|T\|\le\operatorname{Tr}T$ and $\limsup\operatorname{Tr}T\le K$. The bounded number of $d_i$ and their common positive lower bound make the coefficient comparison uniform. Let the sequence tend to its limit, then let $\omega\uparrow\infty$, $\alpha\downarrow0$ and $\varepsilon\downarrow0$. The lower bound on loss absorbs the absolute isometry errors. Finally $\|PL\|^2\le p$ for a density. This proves the nonflat bound.

Under the commutation hypothesis the diagonal main resolvents commute with $D$. The compressed root of $J_\alpha$ therefore commutes with $D$ by its integral representation. Choose a common eigenbasis of $D$ and this compressed root. Its normalized root columns then have orthogonal tail components because the full normalized columns are orthonormal and the main components are diagonal. Compress the shifted root to each main coordinate and its associated nonzero tail direction as in Theorem 915.2. The scalar scales are $d_i+\alpha$ and the shifted costs $\beta_i$ on the tail directions sum to at most $\operatorname{Tr}T+n\alpha$. The weighted coefficient is at most
$$
 \sum_i d_i g(\beta_i/(d_i+\alpha))
 \le \sum_i d_i g(\beta_i/d_i)
 \le g(\operatorname{Tr}T+n\alpha).
$$
The same argument with the fixed window gives the sharp $4g(K)$ coefficient. The attaining proportional model has this resolvent commutation and the ordinary common product recovery estimate is the one from §916. $\square$

## 追加锚（本行以下为增补区）

## 918. Physical finite-dimensional compression at positive loss

**Theorem 918.1 (A common environment compression from the forward block).** Use the physical product main chart of Theorem 916.1. Suppose $n=\dim D$, $D\ge\kappa I$, $s,r$ are sufficiently small, and $r/s\le K_0$ for fixed finite $K_0$. There is a constant $C$ depending only on $\kappa,K_0$ with the following property. For every integer $j\ge1$ there are an environmental CPTP map $\mathcal C_j$ and an isometric environmental decoder $\mathcal J_j$ that preserve both retained marginals. Their compressed environment has dimension at most $n+2nj+1$. They depend only on the actual reference and its physical main and tail splitting. Write $A',B'$ for the compressed pair, $\Delta'$ for its loss and $R',R$ for the actual ordinary Petz returns of $P$ at $B',B$. Then $\Delta'\le\Delta$ and, with root fidelity $\mathsf F$,
$$
 \mathsf F(A,\mathcal J_j(A'))\ge1-r,\qquad
 \mathsf F(R,\mathcal J_j(R'))\ge1-C(r+j^{-2}).
$$
All maps here are lifted by the identity on the retained qubit. The estimate is uniform for every supported physical source in the chart with the same reference. In particular the compressed score satisfies
$$
 \frac{\|A'-R'\|_1}{\sqrt{\Delta'}}
 \ge \frac{\|A-R\|_1-C(\sqrt r+j^{-1})}{\sqrt\Delta}
$$
whenever the numerator on the right is positive and $\Delta>0$. On $N_{\rm copy}$ copies the original and compressed experiments with either type of state, or both types as labels, have a common randomized comparison in both directions with normalized trace error at most
$$
 \sqrt{1-\big(1-C(r+j^{-2})\big)_+^{2N_{\rm copy}}}.
$$

*Proof.* Write $c=1-r$, $m=cs$, and let $J$ be the normalized forward arrow of §916 with diagonal $D,T=N/m$. Its norm is bounded by a constant $L$ depending only on $K_0$. In fact positivity gives $J\le2(D\oplus T)$ and $\operatorname{Tr}T=(1+s)r/m$. Let $E$ denote its main-low inclusion. Select the tail environment subspace spanned by the high and low environmental components of the columns of $J^a E$ for $1\le a\le j$. Its dimension is at most $2nj$. Keep the full main environment and this tail subspace. Let $\Pi$ be their environmental projection. The channel compresses to the retained part of this projection and sends the complementary outcome to a single fresh environment flag. More explicitly, its Kraus operators are the partial isometry identifying the kept environment with the first part of the output and the maps from each complementary basis vector to the common flag. They obey the trace preservation identity, and acting on the environment preserves both retained marginals. If the complement vanishes, omit the flag. Otherwise the decoder isometry is the inclusion on the kept environment and sends the flag to a fixed unit vector of the discarded environment. This decoder followed by compression is the identity on each output state that is block diagonal between the kept environment and the flag. The compressed reference, compressed sources and their actual ordinary Petz returns have this property. The relative entropy loss decreases by data processing and by the exact retained marginal identities.

In the forward-only reference obtained by deleting the reverse bridge, the compressed normalized arrow is the compression of $J$ to the main low and kept physical tail, plus the uncoupled flag. This follows directly from the Kraus operators because the old main-to-tail bridge only connects the main and tail sectors. Let $J'$ denote this arrow and let $\iota$ be the canonical isometric embedding after the decoder. Every $J^a E$ with $a\le j$ lies in the kept space by construction. Induction gives $\iota (J')^a E=J^a E$ in this range, including $a=0$. The erased flag remains uncoupled from the power columns. Both $J,J'$ have bounded operator norm, since compression preserves the norm bound on the kept block and the positive flag block is bounded by $\operatorname{Tr}T$. Increase $L$ if needed.

There is a polynomial $p_j$ of degree at most $j$ with $\sup_{[0,L]}|\sqrt x-p_j(x)|\le C_0\sqrt L/j$ for an absolute constant. To see this, set $x=L(1+\cos\theta)/2$. The even $2\pi$-periodic function corresponding to $\sqrt{x/L}$ equals $\cos(\theta/2)$ for $-\pi\le\theta\le\pi$. Its cosine coefficients for index $a\ge1$ are bounded by a constant times $a^{-2}$ by integrating the product of two cosines. Their sum converges absolutely, agrees with the function, and has tail bounded by $C_0/j$. Each $\cos(a\theta)$ is a degree-$a$ polynomial in $\cos\theta$. Functional calculus and the exact polynomial columns now give
$$
 \|\sqrt J E-\iota\sqrt{J'}E\|\le2C_0\sqrt L/j .
$$
The two low isometries therefore differ after decoding by $O(j^{-1})$ in operator norm, using $D\ge\kappa I$. Their main high component is identical.

For the physical Gram factors, delete the reverse bridge on the original reference and on the compressed reference. In either case its Hilbert–Schmidt norm is at most $\sqrt{csr}$ by the physical low tail trace and reference positivity. The high main floor and the endpoint Sylvester estimate in §916 imply that the resulting change of the root after multiplication by the normalized Petz weight has Hilbert–Schmidt norm $O(\sqrt r)$. This estimate is valid at saturation. The deleted reference is positive because it is the direct sum of the main high block and the principal forward arrow, and both references have the same retained marginal. The corresponding main Gram factor is $\sqrt c\,U(\sqrt P\otimes\sqrt D)$ and its squared norm is $c$. The main factors of the forward-only original and decoded compressed returns differ by $O(j^{-1})$ from the column estimate. Their tail factors have squared norm $r$ by the exact reference tail marginal. Embed the compressed factor columns isometrically into the original environment columns, using the same decoder on the discarded flag, so the two factors have a common auxiliary space. The tail factor difference has norm at most $2\sqrt r$. All factors have norm one. Combining the main, tail and reverse estimates gives two purifications of the actual returns at squared distance $O(r+j^{-2})$. The stated fidelity bound follows.

For the source, the composition of compression and the decoder has a success Kraus operator $\Pi$ lifted by the retained identity. The overlap of a fixed purification of $A$ with a purification of its decoded output is at least the amplitude of this Kraus operator, $\operatorname{Tr}(A\Pi)\ge1-r$. This proves the source estimate. Root fidelity gives trace-distance error $O(\sqrt r+j^{-1})$ for the decoded states. The decoder is isometric, so the two compressed and decoded trace errors are equal. The triangle inequality gives the score comparison. If $\Delta'=0$, Petz equality gives $A'=R'$, which contradicts positive right-hand numerator. Finally the stated fidelity bounds multiply over copies. Compressing the original states in the reverse comparison gives the same lower bound by fidelity monotonicity and the identity on the compressed block-diagonal states established above. The usual upper trace-distance bound in terms of root fidelity yields the displayed estimate for both channels, with one pair of channels for the whole experiment. $\square$

**Corollary 918.2 (Finite-dimensional detection of strict excess at a loss floor).** Fix $\kappa,K_0,\delta,q,\eta>0$ with the data in Theorem 918.1. Suppose along a sequence $r,s\to0$ one has $\Delta\ge\delta$ and $\|A-R\|_1^2/\Delta\ge q+\eta$. Then the same physically compressed chart with environment dimension bounded in terms of $\kappa,K_0,\delta,q,\eta$ has score strictly greater than $q+\eta/2$ eventually. The compressed sources may retain arbitrary source coherence on the kept space, and $\mathcal C_j$ uses the same reference for all source labels.

*Proof.* Choose $a>0$ with $(\sqrt{q+\eta}-a)^2>q+\eta/2$ and $a<\sqrt{q+\eta}$. Fix $j$ sufficiently large that $C j^{-1}<a\sqrt\delta/2$. Then for sufficiently small $r$ the additional $C\sqrt r$ also costs at most $a\sqrt\delta/2$. Apply Theorem 918.1 and use $n\le\lfloor1/\kappa\rfloor$. $\square$

## 追加锚（本行以下为增补区）

## 919. Relative environment compression at arbitrary positive loss

**Theorem 919.1 (Relative preservation of the actual Petz residual).** Use the uniformly faithful product main chart of Theorem 916.1 with $n=\dim D$, $D\ge\kappa I$, $r/s\le K_0$ and retained sources in a fixed compact faithful set. Let $\mathcal C_j,\mathcal J_j$ be exactly the environmental maps of Theorem 918.1 with degree $j\ge1$. For the actual compressed and original Petz returns $R',R$, there are a constant $C$ and a function $u(r,s)\to0$ as $r,s\to0$, uniform over the tail dimension and the allowed sources, such that at every positive loss
$$
 \big\|(A-R)-\mathcal J_j(A'-R')\big\|_1
 \le \big(C/j+u(r,s)\big)\sqrt\Delta.
$$
The compressed dimension remains at most $n+2nj+1$, both retained marginals are exact, and $\Delta'\le\Delta$. The bound holds at a saturated reference with supported source.

*Proof.* Write $c=1-r$, $m=cs$, and use the scaled arrow $J=\left(\begin{smallmatrix}D&W\\W^*&T\end{smallmatrix}\right)$ with $T=N/m$ and $W=V_f/m$. The proof of §916 pays the shallow forward energy and the growing deep forward budget with fixed positive coefficients. It follows that
$$
 \|W\|_2\le C\sqrt\Delta .
$$
In fact $\|A_M^{1/2}M^{-1}V_f E_+\|_2\le C\sqrt{T_{f,+}}$ by its proof, and its deep counterpart is bounded by the square root of the paid deep budget. The source floor and the fixed upper and lower bounds on $D$ make the norm of $A_M^{1/2}M^{-1}V_f$ equivalent to $\|W\|_2$ on the forward rows. These are entropy estimates and apply without a small-loss hypothesis. The proof gives the same estimates in the compressed chart with $\Delta'$. If $\Delta'=0$, the entropy estimates force the paid terms to vanish. Petz equality also gives $A'=R'$ in this case.

Let $\iota$ identify the compressed arrow space with its decoded subspace. As in §918, $(J')^aE$ lifts to $J^aE$ through degree $j$. In the kept tail space write $T'$ for the compression of $T$ together with the uncoupled flag. It follows also that $(T')^b(W')^*$ lifts to $T^bW^*$ for $0\le b\le j-1$. Indeed the tail block of $J^{b+1}E$ is $T^bW^*$ plus terms of the form $T^a W^*B_a$ with $a<b$ and main matrices $B_a$. This follows by multiplying the two block rows of $J$. Induction then shows that every $T^bW^*$ for the stated degrees lies in the kept space, and multiplication by the compressed $T'$ gives the exact lifted columns. The uncoupled flag contributes zero. In particular every $W^*v_i$ for a main eigenvector $v_i$ is kept. The same finite span identifies $(J')^b(W')^*v_i$ with $J^bW^*v_i$ through degree $j-1$, since $W^*v_i=(J-d_i)Ev_i$.

For every $\sqrt\kappa\le a\le1$, the function $x\mapsto (a+\sqrt x)^{-1}$ on a common interval $[0,L]$ containing the four spectra has a polynomial of degree at most $j-1$ with uniform error $C/j$. To verify this, substitute $x=L(1+\cos\theta)/2$. On $-\pi\le\theta\le\pi$ the corresponding even function is $(a+\sqrt L\cos(\theta/2))^{-1}$. Its first and second derivatives in the open interval are bounded uniformly, and its endpoint values agree. Two integrations by parts bound the cosine coefficients by $C/k^2$ for index $k\ge1$, including the endpoint derivative terms. Sum the tail of the absolutely convergent cosine series and use the polynomial identity for $\cos(k\theta)$. This works also for degree zero by enlarging $C$.

We record the resulting two estimates. Let $Y$ be the full forward linear Sylvester matrix, whose adjoint column in the $i$th main eigenvector equals $(\sqrt{d_i}+\sqrt T)^{-1}W^*v_i$. Applying the polynomial approximation to each row and using the exact $T$ columns gives
$$
 \|Y^*-\iota(Y')^*\|_2\le (C/j)\|W\|_2 .
$$
Here and below an embedding on a tail block is the restriction of the same decoder to that block. For the true forward root use the identity
$$
 (\sqrt J-\sqrt{d_i})Ev_i=(\sqrt J+\sqrt{d_i})^{-1}W^*v_i .
$$
It follows by multiplying by $\sqrt J+\sqrt{d_i}$ and using the exact main block. The same identity holds for $J'$. The preserved $J$ columns now give
$$
 \|\sqrt J E-\iota\sqrt{J'} E\|_2\le (C/j)\|W\|_2 .
$$
Both estimates hold on the full positive and zero spectra with actual roots. They do not use a lower bound on a tail eigenvalue.

First suppose $\Delta\le\sqrt r$. By the small-loss proof of §916 the full residual differs from the leading Hermitian off-diagonal block
$$
 -c\big((PL)\otimes(\sqrt D\,Y)\big)
$$
and its adjoint by a trace norm bounded by
$$
 \big[C\sqrt\Delta+u_0(r,s)\big]\sqrt\Delta
\qquad\text{with }u_0(r,s)\to0.
$$
The displayed rectangular block maps the physical tail to the joint main space, and $PL$ is regarded as a retained column. For this quantitative form use the entropy completion in §916 to bound the source cross term by $o(\sqrt\Delta)$, the pinched baseline error and tail-factor product by $O(\sqrt{r\Delta})$, the deep forward term by $o(\sqrt\Delta)$ and the reverse main-high columns by $O(\sqrt{s\Delta})$. The retained constants are uniform in the stated compact chart. The main-column linearization remainder is $O(\Delta)$ by the mixed Sylvester identity and the endpoint root estimate there. The quadratic Gram term is $O(\Delta)$ as well. Using the full $Y$ in the leading term costs another $o(\sqrt\Delta)$ because its deep part already has this bound. The compressed expansion has the same coefficient and remainder with $\Delta'$ in place of $\Delta$, by the fixed floors and exact preservation of the physical chart. A zero compressed loss is covered by the preceding vanishing observation. After decoding the two leading blocks differ by at most $(C/j)\sqrt\Delta$ in trace norm, since the main rank is bounded and the first polynomial estimate bounds their column differences. Also $\sqrt{\Delta'}\le\sqrt\Delta$ and $\Delta'\le\Delta$. Since $\sqrt\Delta\le r^{1/4}$ in this regime, these inequalities give the desired bound.

For $\Delta>\sqrt r$, use the exact forward-only physical description in §918. The original and decoded compressed sources differ by $O(\sqrt r)$ by their fidelity estimate. On both references, deleting the reverse bridge changes the ordinary return by $O(\sqrt r)$ in trace norm by the endpoint bound in §918. The full forward-only tail contributions have trace $r$. The main contributions are $cU(P\otimes D)U^*$ and its compressed analogue, with identical high components. Their difference after decoding costs $(C/j)\|W\|_2$ by the second polynomial estimate and the floor on $D$ in the low isometries. Thus the residual difference is at most $C\sqrt r+(C/j)\sqrt\Delta$. Here $\sqrt r/\sqrt\Delta<r^{1/4}$. Combining the two cases proves the theorem with $u=u_0+C r^{1/4}$. All endpoint estimates are the supported ones of §§916 and 918. $\square$

**Corollary 919.2 (A common dimension bound for strict score excess).** Fix $\eta>0$ and a nonnegative score level $q$, and keep the uniform chart constants of Theorem 919.1. Suppose positive-loss data along $r,s\to0$ have squared score $\|A-R\|_1^2/\Delta\ge q+\eta$. There are reference-dependent physical compressions of uniformly bounded dimension with $\|A'-R'\|_1^2/\Delta'>q+\eta/2$ eventually. The dimension bound depends only on $q,\eta$ and the uniform chart constants. One choice of degree works uniformly whether $\Delta$ tends to zero, remains positive, or varies between these regimes.

*Proof.* Choose $a>0$ such that $\sqrt{q+\eta}-a>\sqrt{q+\eta/2}$. Pick $j$ with $C/j<a/2$ and take $r,s$ small enough to have $u(r,s)<a/2$. The decoder is isometric and the theorem gives $\|A'-R'\|_1\ge\|A-R\|_1-a\sqrt\Delta>0$. In particular $\Delta'\ne0$ by Petz equality. Divide by $\sqrt{\Delta'}\le\sqrt\Delta$ and square. The common dimension bound is $(1+2j)\lfloor1/\kappa\rfloor+1$. $\square$

## 追加锚（本行以下为增补区）

## 920. A separation between residual compression and experiment compression

**Theorem 920.1 (Many rare labels at positive ordinary-Petz score).** Fix $0<a<1$, $0<p<1$, and $\lambda>0$. There is a sequence of physical single-main-flag references $B$ and finite source families $A_x$, all with the same retained source $P=\operatorname{diag}(1-p,p)$ and all in the chart of §919 with $r=s\to0$. The number of labels tends to infinity. Their actual ordinary-Petz returns coincide at a state $R$. For every label, uniformly,
$$
 \Delta_x/r\ \longrightarrow\ d=(1-a)\log 2+pa I(a,1)>0,\qquad
 \|A_x-R\|_1/\sqrt r\ \longrightarrow\frac{2p\sqrt a}{1+\sqrt a}.
$$
Use $N_{\rm copy}$ copies with $N_{\rm copy}r\to\lambda$, so $N_{\rm copy}\Delta_x\to\lambda d$.

For any fixed output environment dimension bound $m_0$, let $\mathcal C$ be an arbitrary common environmental CPTP map of output dimension at most $m_0$. Allow it to depend on the entire family. Even with arbitrary collective decoders $\mathcal D_{N_{\rm copy}}$ on the compressed experiment,
$$
 \liminf\inf_{\mathcal C,\mathcal D_{N_{\rm copy}}}\ \sup_x
 \frac12\left\|A_x^{\otimes N_{\rm copy}}
   -\mathcal D_{N_{\rm copy}}\big(\mathcal C(A_x)^{\otimes N_{\rm copy}}\big)\right\|_1
 \ \ge\ \frac{1-e^{-\lambda(1-a)/4}}2 .
$$
The same lower bound holds for an experiment that also includes $R$ as a label. In this construction the compression of §919 preserves the single-copy residual to relative error $o(\sqrt{\Delta_x})$ at degree one, and identifies all the compressed source labels exactly.

*Proof.* For an integer $M$ choose a binary code $\mathcal X_M\subset\{0,1\}^M$ with pairwise Hamming distance at least $M/4$ and size tending to infinity. For example greedily choose a word and delete its Hamming ball of radius $\lfloor M/4\rfloor$. Each ball has at most $\exp(M h(1/4))$ elements, where $h(u)=-u\log u-(1-u)\log(1-u)$, by the binomial bound. Since $h(1/4)<\log2$ the resulting code grows exponentially.

Take a main environment flag, an active tail flag, and inactive flags $(i,b)$ for $1\le i\le M$, $b\in\{0,1\}$. In reference coordinates before division by $1+s$, put $c=1-r$, $r=s$ and
$$
 M_{\rm ref}=c\operatorname{diag}(1,s),\qquad
 N_{\rm ref}=r\operatorname{diag}(1,s)\otimes
 \left(a|*\rangle\langle *|+\frac{1-a}{2M}\sum_{i,b}|i,b\rangle\langle i,b|\right).
$$
Place one real forward edge $t\sqrt{sar}$ between main low and active tail high, with $t=\sqrt r$. The reference is positive definite for sufficiently small $r$ because the relative edge squared is $t^2/c<1$. It has exact retained marginal $Q=\operatorname{diag}(1,s)/(1+s)$, since the two endpoints have different environment flags. For each $x\in\mathcal X_M$ take
$$
 A_x=P\otimes\left(c|{\rm main}\rangle\langle{\rm main}|
      +ar|*\rangle\langle *|
      +\frac{(1-a)r}{M}\sum_i |i,x_i\rangle\langle i,x_i|\right).
$$
Its retained marginal is exactly $P$ and it is supported on $B$. All labels have the same actual Petz return because their marginal and reference agree.

For the loss, deleting the forward edge gives the exact conditional classical loss $r(1-a)\log2$. The remaining entropy increment comes from the active two-coordinate block. With $r=s$, divide that reference block by $s$. Its diagonal is $(c,a)$ and the edge is $t\sqrt a$. The log resolvent expansion on this uniformly positive two-coordinate block gives the main-low diagonal logarithm increment
$$
 t^2 a\int_0^\infty\frac{du}{(c+u)^2(a+u)}+O(t^4).
$$
The remaining diagonal logarithm increment is $O(t^2)$ and it pairs with a source mass of order $r$. The main-low mass is $cp$. Using $t^2=r$ gives the stated limit for $\Delta_x$. For the recovery, the off-diagonal of the normalized two-coordinate square root is $t\sqrt a/(\sqrt c+\sqrt a)+O(t^3)$ by the Sylvester expansion. In the actual Petz return, the contribution of the main-low Petz weight to the active off-diagonal is $t p\sqrt{ca}/(\sqrt c+\sqrt a)+o(t)$. The tail-high weight contributes $O(st)$. The diagonal recovery changes are $O(t^2)$ and the inactive source-to-return difference costs $O(r)$. Therefore the off-diagonal and adjoint give the claimed trace limit. All estimates are independent of $M$ and of the chosen label.

For two labels with normalized Hamming distance $h_{xy}$, the environmental probability laws have common identical mass $1-r(1-a)h_{xy}$ and disjoint remainders. Their $N_{\rm copy}$-product laws have common identical mass $(1-r(1-a)h_{xy})^{N_{\rm copy}}$, because a word of flags is common exactly when every factor lies in the shared support. The retained copy of $P$ is identical for the labels. Thus their normalized trace distance is at least
$$
 1-(1-r(1-a)/4)^{N_{\rm copy}}\ \longrightarrow\ 1-e^{-\lambda(1-a)/4}.
$$

Write each compressed source as a common main and active part plus $r(1-a)\tau_x$, with $\tau_x$ a normalized compressed inactive state. For any fixed $\epsilon>0$ the density operators in dimension at most $m_0$ have a finite $\epsilon/2$-net in trace norm, using zero padding if needed. Once $|\mathcal X_M|$ exceeds this bound, two different labels have $\|\tau_x-\tau_y\|_1\le\epsilon$, uniformly over the choice of $\mathcal C$. Their compressed $N_{\rm copy}$-product normalized trace distance is at most $N_{\rm copy}r(1-a)\epsilon/2$ by telescoping. No collective decoder increases it. If the uniform decoding error is $\alpha$, the triangle inequality for these two original labels bounds their distance above by $2\alpha+N_{\rm copy}r(1-a)\epsilon/2$. Pass to the limit and let $\epsilon\downarrow0$ to obtain the lower bound.

For the particular physical degree-one projection in §919, the only retained tail environment vector is the active flag. The active reference block and its entire Petz factor survive unchanged. Each erased inactive source block has the same retained marginal, so all compressed sources are identical. The original and decoded residuals differ only in the inactive contribution, whose trace norm is $O(r)=o(\sqrt{\Delta_x})$. This exact compression meets the relative residual requirement while the stated multiple-copy lower bound applies. $\square$

## 追加锚（本行以下为增补区）

## 921. Relative compression with a degenerating main spectrum

**Theorem 921.1 (A dimension bound independent of the main spectral floor).** Use the product main reference and source blocks of Theorem 916.1, with arbitrary faithful main environment state $D$ of rank $n$. Allow its positive eigenvalues to tend to zero without a uniform lower bound. Assume the actual source is block diagonal between the main and tail environments, with arbitrary supported tail of trace $r$. Keep both physical reference bridges, $r,s\to0$, $r/s\le K_0<\infty$, and the compact faithful retained source set. For each $j\ge1$ there is a reference-dependent environmental CPTP compression $\mathcal C$ and isometric environmental decoder $\mathcal J$ of compressed environment dimension at most $n+6nj+1$. They preserve both retained marginals and satisfy $\Delta'\le\Delta$. For every positive loss,
$$
 \frac{\|(A-R)-\mathcal J(A'-R')\|_1}{\sqrt\Delta}
 \le C\left(j^{-1/2}+\sqrt{jr}\right),
$$
where $C$ depends only on a bound for $n$, on $K_0$ and on the retained source set. The loss and the least positive main eigenvalue may go to zero together. A saturated reference is allowed when the actual source is supported on it.

*Proof.* Write $c=1-r$, $D_s=\operatorname{diag}(1,s)$, and $H=(1+s)B$. Remove both bridges to obtain $H_0=M\oplus N$ with $M=c D_s\otimes D$. Write $d_i$ for the eigenvalues of $D$. In the physical main basis the eigenvalues of $M$ are $m_i^H=c d_i$ and $m_i^L=cs d_i$, and let $v_i^H,v_i^L$ be the tail columns from the respective main basis vectors. The Petz factors below are written with output on the left, so their Gram states are given by multiplication by their adjoints on the right.

Let $\bar B=H_0/(1+s)$ and let $\bar\Delta$ be the pinched-reference loss. Since the source is block diagonal, the logarithm compression inequality gives $\bar\Delta\le\Delta$. On the main block the actual source satisfies $A_M=cP_M\otimes D\ge p_* c I\otimes D$ for some fixed $p_*>0$, because $P_M=P+O(r)$ by the retained mass identity. The principal Schur resolvent term in §871, paired with this lower bound, gives
$$
 \Delta-\bar\Delta
 \ge p_*\sum_{i,\nu\in\{H,L\}} c d_i\|v_i^\nu\|^2
       \int_0^\infty\frac{d\xi}{(m_i^\nu+\xi)^2(\|N\|+\xi)} .
$$
Indeed the top inverse increment dominates the principal term and the tail increment is positive. There is no source cross pairing. On $0\le\xi\le m_i^\nu$ the contribution of one column is bounded below by $p_*c d_i\|v_i^\nu\|^2/[4 m_i^\nu(\|N\|+m_i^\nu)]$. Since $\|N\|\le (1+s)r=O(s)$, this proves
$$
 \|V_f/s\|_2^2+\|V_g\|_2^2\le C_1\Delta .
$$
The same estimate holds in the compressed chart. To treat a saturated reference one can use the fixed-data mixture with the pinched reference and pass to the supported entropy limit as in §914.

The pinched loss decomposes as in §907 with source tail marginal $P_T=\operatorname{Tr}_{\rm env}(A_T)/r$. Its terms are $cD(P_M\Vert P)$, $rD(P_T\Vert P)$ and $r$ times the data processing loss of $(A_T/r,\bar B_T/r)$ with retained pair $(P_T,Q)$. The common environmental factor $D$ cancels in the main entropy calculation. Thus $\|A-\bar R\|_1\le C\sqrt{r\Delta}$ for the actual pinched Petz return $\bar R$. In fact the main part follows from $c(P_M-P)=-r(P_T-P)$ and Pinsker. On the tail use the ordinary amplitude estimate of §909 for the normalized tail pair, and then replace $P_T$ by $P$ in that tail Petz channel using trace-norm contractivity and Pinsker. The amplitude estimate applies also for a singular $P_T$ by support approximation. Put
$$
 G=\sqrt H\,D_s^{-1/2}\sqrt P,\qquad
 \bar G=\sqrt{H_0}\,D_s^{-1/2}\sqrt P
$$
with all retained operators lifted. The ordinary amplitude estimate at both references and $\bar\Delta\le\Delta$ give $\|G-\bar G\|_2\le C\sqrt\Delta$. Neither fact uses a joint spectral floor.

We describe the kept tail subspace. First include the two physical environmental components of the tail columns of $J^a E$, $1\le a\le j$, with the forward-only arrow $J$ of §918. This uses at most $2nj$ directions. For every main basis vector $e_i^\nu$ put $q_i^\nu(x)=m_i^\nu/(m_i^\nu+x)$. Also include the two environmental components of the tail projection of
$$
 (q_i^\nu(H))^b v_i^\nu,\qquad 0\le b\le j-1 .
$$
The input $v_i^\nu$ is here embedded as a tail column of $H$. This adds at most $4nj$ directions. Keep the entire main environment and compress the rest using the erasure flag and isometric decoder of §918. All retained marginals, the main blocks and the source block structure survive compression. Entropy data processing gives $\Delta'\le\Delta$. Denote by $\iota$ the corresponding inclusion of the decoded joint subspace. The included powers lift exactly from the compressed reference. For the rational powers, each step solves $(m_i^\nu+H)y=m_i^\nu x$. The source and solution columns are in the kept subspace, so projection gives the compressed equation and positivity gives uniqueness. The discarded flag is uncoupled and has zero component in these equations.

The scale-adapted function for main columns is
$$
 \frac{\sqrt m}{\sqrt m+\sqrt x}=\varphi\!\left(\frac{m}{m+x}\right),
 \qquad
 \varphi(z)=\frac{\sqrt z}{\sqrt z+\sqrt{1-z}}.
$$
There are polynomials of degree at most $j-1$ approximating $\varphi$ uniformly on $[0,1]$ to error $C/j$. For example substitute $z=(1+\cos\theta)/2$. On $[0,\pi]$ the function is $\cos(\theta/2)/(\cos(\theta/2)+\sin(\theta/2))$. Its second derivative is bounded there, and the one-sided first derivatives are finite. The cosine coefficients are $O(k^{-2})$ by two integrations by parts. Truncation and the polynomial identity for $\cos(k\theta)$ give the estimate, including $j=1$ after adjusting the constant. The exact root identity
$$
  (\sqrt H-\sqrt{m_i^\nu})e_i^\nu
   =(\sqrt H+\sqrt{m_i^\nu})^{-1}v_i^\nu
$$
and the rational column preservation now show that the original and decoded compressed main columns differ by at most $C\|v_i^\nu\|/(j\sqrt{m_i^\nu})$. A small $m_i^\nu$ is allowed in this estimate.

For the trace residual, split the Petz factors by main and tail input columns. Both original tail factors for $B,\bar B$ have squared norm $r$, and the difference of their Gram states costs $O(\sqrt{r\Delta})$ by the amplitude bounds. On the main columns put $Z=G_M-\bar G_M$. The quadratic term $ZZ^*$ costs $O(\Delta)$, and the linear term is $Z\bar G_M^*$ plus its adjoint. Before multiplication by the retained $P$, its column weights are $\sqrt{c d_i}$ on main high and $\sqrt{c d_i/s}$ on main low. They come from $\bar G_M$ and $D_s^{-1/2}$, which commute with the environmental factor. Therefore the decoded difference of the two actual linear terms is bounded by
$$
 (C/j)(\|V_g\|_2+\|V_f/s\|_2)\le (C/j)\sqrt\Delta.
$$
Here the column factors cancel $\sqrt{m_i^\nu}$, and the trace norm costs only a bounded factor from the $2n$ main columns. The compressed baseline, tail and quadratic errors satisfy the same bounds with $\Delta'$ in place of $\Delta$. This proves a relative error of $C(j^{-1}+\sqrt r+\sqrt\Delta)$, including the case $\Delta'=0$ by the same nonnegative estimates.

For larger loss we give an absolute bound for the very same compression. Removing the reverse bridge in $H$ leaves the direct sum of the main high block and the positive forward arrow. Positivity of the original reference gives the supported Schur bound
$$
 \operatorname{Tr} V_g^*(cD)^{-1}V_g\le sr
$$
by tracing on the physical low tail. Thus the Hilbert–Schmidt norm squared of the linear root perturbation about the reference without the reverse bridge is at most $2sr$. Each Sylvester denominator in row $i$ is at least $\sqrt{c d_i}$ because the other endpoint is in the forward-arrow block. The endpoint root estimate of §909 then gives a normalized Petz factor change $O(\sqrt r)$, independent of the main floor. Adding a scalar to both unnormalized references and taking its value to zero justifies the estimate at a singular arrow, since the same denominator lower bounds persist. The compressed pair satisfies the same estimate. The main forward-only low Petz columns before multiplication by $\sqrt P$ are exactly $\sqrt c\,\sqrt J E$. Thus the inverse main weight of the isometry cancels in its actual Gram factor. The high columns agree exactly. The ordinary square-root polynomial of §918 and the preserved $J$ columns give a Hilbert–Schmidt main-factor difference at most $C\sqrt n/j$. The forward-only tail factors each have norm $\sqrt r$. This yields an absolute decoded return error $C(\sqrt r+\sqrt n/j)$ and, in fact, root fidelity at least $1-C(r+n/j^2)$ by comparing the resulting purifications. The source error is $O(\sqrt r)$ by the success Kraus operator of §918. Divide the absolute residual error by $\sqrt\Delta$ when $\Delta\ge1/j$. When $\Delta<1/j$ use the relative error from the preceding calculation. With bounded $n$, these two estimates give the claimed formula. $\square$

**Corollary 921.2 (Strict score excess at jointly degenerating loss and main spectrum).** In the bounded-rank, block-diagonal-source class of Theorem 921.1, fixed-dimensional physical environment compression transfers any fixed strict squared-score margin $q+\eta$ to a margin above $q+\eta/2$ for small $r,s$, uniformly in the least main eigenvalue and every positive loss.

*Proof.* Choose $a>0$ with $\sqrt{q+\eta}-a>\sqrt{q+\eta/2}$. First choose a fixed degree making $Cj^{-1/2}<a/2$, then take $r$ small enough to have $C\sqrt{jr}<a/2$. Isometric decoding and the triangle inequality give a compressed residual at least $\|A-R\|_1-a\sqrt\Delta>0$. Hence $\Delta'>0$ by Petz equality. Divide by $\sqrt{\Delta'}\le\sqrt\Delta$ and square. $\square$

## 追加锚（本行以下为增补区）

## 922. Coherent sources with a degenerating main spectrum

**Lemma 922.1 (A joint Gibbs bound for the bridge and the root).** Let $H=(1+s)B$ have the physical retained marginal $\operatorname{diag}(1,s)$ and the environmental main-tail decomposition of §921. Both reference bridges are between opposite retained coordinates. Allow arbitrary supported source coherence, and keep $r/s\le K_0$ and a compact faithful set of retained source states $P$. Write $H_0$ for the environmental pinching of $H$ and $D_s=\operatorname{diag}(1,s)$. Then, uniformly as $s\to0$,
$$
 \|V_f/s\|_2^2+\|V_g/\sqrt s\|_2^2
 +\|(\sqrt H-\sqrt{H_0})D_s^{-1/2}\|_2^2
 \le C\Delta .
$$
The estimate is independent of the joint spectral floors and dimensions.

*Proof.* Use Theorem 913.1 on the whole density $B$ with mass parameter one. The supported Gibbs variational bound gives $\Delta\ge-\log z\ge1-z$ for $z=\operatorname{Tr}\exp_{\operatorname{supp}B}(\log B+\log P-\log Q)$. Indeed the difference between $\Delta$ and $-\log z$ is the relative entropy to the normalized Gibbs state on that support. Consequently the physical high-low block of $S=\sqrt H$ has Hilbert–Schmidt norm at most $C\sqrt{s\Delta}$. Next apply the same argument to the environmentally pinched pair $A^d,B^d$. Its exact retained marginals remain $P,Q$. Its loss $\bar\Delta$ is at most $\Delta$ by data processing. Thus the high-low block of $\sqrt{H_0}$ has the same bound.

Write $\mathcal P$ for retained pinching. For any positive $K$ write its square root in the retained order as $\left(\begin{smallmatrix}U&Z\\Z^*&V\end{smallmatrix}\right)$. Then the diagonal blocks of $\mathcal P K$ are $U^2+ZZ^*$ and $V^2+Z^*Z$. Powers–Størmer bounds the squared Hilbert–Schmidt distance of their roots from $U,V$ by $\|Z\|_2^2$ each. Including the off-diagonal blocks gives
$$
 \|\sqrt K-\sqrt{\mathcal P K}\|_2^2\le4\|Z\|_2^2 .
$$
The two reference bridges cross the retained coordinates, so $\mathcal P H=\mathcal P H_0$. Apply this estimate to both matrices and multiply the difference of their roots by $D_s^{-1/2}$ on the right. This gives the third term of the asserted budget.

To bound the physical bridges expand $H=S^2$. In the forward block from main low to tail high the two terms have Hilbert–Schmidt norms bounded respectively by
$$
 \|P_{\rm main,L}S P_L\|\|P_LSP_H\|_2,\qquad
 \|P_LSP_H\|_2\|P_H S P_{\rm tail,H}\| .
$$
The first operator factor is bounded by $\sqrt{s}$ by the total low trace, and the second by $\sqrt r$ by the physical high tail trace. The analogous reverse factors are bounded by $1$ and $\sqrt{sr}$. These bounds follow directly from $\|S E\|_2^2=\operatorname{Tr}(E H E)$ for each physical projection $E$, and the operator norm is at most the Hilbert–Schmidt norm. Insert the Gibbs bound on $P_LSP_H$ and use $r\le K_0s$. The supported Gibbs bound and the positive square root estimates include singular references. $\square$

**Theorem 922.2 (Relative compression of the full coherent residual without a spectral floor).** Keep the bounded-rank product main data of Theorem 921.1 and allow an arbitrary physical source cross block $X$ supported as part of $A$ on $B$. For every degree $j\ge1$ there is a physical environmental compression and isometric decoder of dimension at most $n+6nj+4n+1$ with both exact retained marginals and $\Delta'\le\Delta$. For every positive loss the decoded residual satisfies
$$
 \|(A-R)-\mathcal J(A'-R')\|_1
 \le C\big(j^{-1/2}+r^{1/4}\big)\sqrt\Delta .
$$
The constants depend only on a bound for $n$, on $K_0$, and on the retained source set. For a finite family with a common reference, the same channels work for all $m$ labels with dimension at most $n+6nj+4nm+1$. In particular a fixed strict score excess can be preserved with a dimension bound independent of the positive main spectral floor, the tail dimension and the loss.

*Proof.* Use the two sets of reference columns of §921 and add both physical environmental components of the range of $X^*$. This adds at most $4n$ directions because the joint main dimension is $2n$. For a finite common family keep this span for every source. The environment compression uses the same erasure flag construction and isometric decoding as in §918. It preserves the whole source cross block after decoding and leaves the main block unchanged. Keeping additional directions does not affect the exact polynomial and rational column identities of §921, since those identities only require that the indicated vectors lie in the kept subspace. Both retained marginals and the bridge directions are exact. As in §918, data processing gives loss monotonicity and preserves support. The estimates below apply to the original and the compressed chart.

Write $\bar R$ for the return at the environmentally pinched reference. Use $A^d$ for the environmentally pinched source. Their loss $\bar\Delta$ is at most $\Delta$. The proof of §921 for a block-diagonal pair gives $\|A^d-\bar R\|_1\le C\sqrt{r\Delta}$. In particular it uses only the main product form and the tail mass identity. The full residual can be written as the exact source coherence $X+X^*$, the baseline $A^d-\bar R$, and the return difference $\bar R-R$. The first term is preserved by the chosen compression.

For the return difference use the physical factors $G=\sqrt H D_s^{-1/2}\sqrt P$ and $\bar G=\sqrt{H_0}D_s^{-1/2}\sqrt P$. Lemma 922.1 gives $\|G-\bar G\|_2\le C\sqrt\Delta$ for the coherent source. Thus the tail Gram contribution to the return difference costs $O(\sqrt{r\Delta})$, since both tail factors have squared norm $r$. The main quadratic term costs $O(\Delta)$. Compare the remaining main linear term with its decoded compressed counterpart as in §921. The matched resolvent columns give error $C\|v_i^\nu\|/(j\sqrt{m_i^\nu})$. The main baseline factor supplies weights $\sqrt{c d_i}$ in high and $\sqrt{c d_i/s}$ in low, leaving the trace error bounded by $(C/j)(\|V_g\|_2+\|V_f/s\|_2)\le(C/j)\sqrt\Delta$ by Lemma 922.1. The compressed baseline, tail and quadratic estimates use $\Delta'\le\Delta$. With the exact source coherence this proves
$$
 \|(A-R)-\mathcal J(A'-R')\|_1
 \le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta .
$$
In particular the estimate needs no lower bound on the compressed loss. At zero compressed loss the nonnegative budgets vanish and the compressed Petz residual is zero.

For the same kept space the absolute estimate of §921 still applies. Reverse-bridge removal and the polynomial approximation of the forward main columns concern only the reference. The source fidelity bound from the success Kraus operator of §918 uses only the kept main environment, whose source mass is $1-r$. Thus the absolute residual error is at most $C(\sqrt r+j^{-1})$ for bounded $n$, even with coherent sources. Split at $\Delta=j^{-1}+\sqrt r$. Below the split use the relative estimate and above it use the absolute one. Their combination bounds the normalized error by $C\sqrt{j^{-1}+\sqrt r}$, proving the displayed result.

For a strict squared-score margin $q+\eta$ choose a fixed $a>0$ with $\sqrt{q+\eta}-a>\sqrt{q+\eta/2}$. Fix $j$ large and then take $r$ small enough that the relative error is less than $a$. Isometric decoding gives a strictly positive compressed residual with norm at least $\|A-R\|_1-a\sqrt\Delta$. Petz equality excludes $\Delta'=0$ in that case. Divide by $\sqrt{\Delta'}\le\sqrt\Delta$ and square. $\square$

## 追加锚（本行以下为增补区）

## 923. The compression with distinct main reference conditionals

**Theorem 923.1 (A bounded-rank main block with arbitrary source correlations).** In the chart of Theorem 922.2 replace the reference main block by
$$
 M=c\,\operatorname{diag}(D_H,sD_L),\qquad c=1-r,
$$
where $D_H,D_L$ are positive definite environmental density operators on the same $n$-dimensional main environment. They may be unequal and noncommuting, and their positive eigenvalues may degenerate. The actual source main block is arbitrary of mass $c$, with arbitrary allowed main-tail coherence. All tail hypotheses, physical bridge directions and exact retained marginals are as in §922. Put $\widehat D=\operatorname{diag}(D_H,D_L)$. Suppose
$$
 \big\|\widehat D^{-1/2}(P\otimes I)\widehat D^{1/2}\big\|\le C_P
$$
uniformly on the considered sources. This condition holds if $P$ is diagonal in the retained reference basis, and also for uniformly comparable $D_H,D_L$ with arbitrary compact faithful retained $P$. Then the conclusion of Theorem 922.2 holds with the same dimension counts and with a constant depending also on $C_P$. In particular bounded-dimensional detection of strict excess holds without a uniform positive main spectral floor.

*Proof.* Keep the same forward and reverse block spaces. The proof of Lemma 922.1 depends only on the physical retained and tail traces and the opposite retained endpoints of each bridge. These hypotheses remain valid, so the same weighted root and bridge estimates hold for every allowed source. Apply the lemma also after compression.

For the pinched reference and source put $\bar\Delta=\Delta(A^d,\bar B)\le\Delta$. Both reference conditionals $B_M/c$ and $B_T/r$ have retained marginal $Q$, by the physical traces of $D_H,D_L$ and of the tail. With $P_M,P_T$ the actual normalized source conditionals, direct subtraction of the retained entropy gives
$$
 \bar\Delta
 = c\left[D(A_M/c\Vert B_M/c)-D(P_M\Vert Q)\right]
  +r\left[D(A_T/r\Vert B_T/r)-D(P_T\Vert Q)\right]
  +cD(P_M\Vert P)+rD(P_T\Vert P).
$$
All four terms are nonnegative. The second and last terms pay the tail baseline residual $O(\sqrt{r\Delta})$ by the normalized tail Petz estimate and Pinsker as in §921. There is no need to bound the individual main baseline by this order. Compression and decoding keep the entire main environment, hence preserve the exact main source block and its pinched-reference return. These main baseline terms cancel in the decoded residual comparison.

Use the kept subspace of §922, now with the forward-only arrow whose low main corner is $D_L$ and with rational columns on the two separate main spectra. Include the whole source cross span as before. For every main high or low eigenvector the same identity for its root column and its matched rational powers applies at the physical eigenvalue $m_i^\nu=c s_\nu d_i^\nu$, with $s_H=1$ and $s_L=s$. The number of columns and their preservation do not require a common eigenbasis for $D_H,D_L$.

Let $U$ be the main column operator of $\sqrt H-\sqrt{H_0}$ in the physical basis. The main linear Gram term before addition of its adjoint has the form
$$
 U D_s^{-1/2}(P\otimes I)D_s^{-1/2}\sqrt M\,E_M^*
 =\sqrt c\, U D_s^{-1/2}\widehat D^{1/2}
 \left[\widehat D^{-1/2}(P\otimes I)\widehat D^{1/2}\right]E_M^* ,
$$
where $E_M$ includes the main joint space. Therefore the rational column comparison multiplies the high and low errors by $\sqrt{c d_i^\nu/s_\nu}$ in the respective eigenbases. This gives the same bound $(C/j)(\|V_g\|_2+\|V_f/s\|_2)\le(C/j)\sqrt\Delta$ after using the bounded bracket. If $P$ is diagonal, the bracket is just $P\otimes I$. If $b^{-1}D_H\le D_L\le bD_H$, each off-diagonal block of the bracket gains a factor at most $\sqrt b$, by the two relative orders. Both sufficient hypotheses stated in the theorem follow. The quadratic main and tail Gram estimates still cost $O(\Delta)$ and $O(\sqrt{r\Delta})$, respectively, by Lemma 922.1. This proves the small-loss relative estimate of §922 after the exact cancellation of the main baseline and the preservation of source coherence. The same facts apply to the compressed data.

For completeness the absolute estimate on the same space is unchanged. Positivity pays $\operatorname{Tr}V_g^*(cD_H)^{-1}V_g\le sr$. Reverse removal by the endpoint root estimate therefore costs $O(\sqrt r)$ with the physical weight, including at saturation. With the reverse bridge removed, the main high root columns agree after decoding, and the normalized main low root columns are $\sqrt c\,\sqrt J E$. The matched forward powers give error $O(\sqrt n/j)$ by §918 and the two tail factors cost $O(\sqrt r)$. The source estimate again uses its main mass $c$ in the success Kraus operator. Splitting at $\Delta=j^{-1}+\sqrt r$ as in §922 proves the relative result. Loss monotonicity and the score transfer are independent of the main product assumption. $\square$

## 追加锚（本行以下为增补区）

## 924. Compression without a bounded main similarity multiplier

**Theorem 924.1 (Uniform compression for independently degenerating main conditionals).** Keep every hypothesis of Theorem 923.1 except the bound on $\widehat D^{-1/2}(P\otimes I)\widehat D^{1/2}$. Thus
$$
 M=c\operatorname{diag}(D_H,sD_L),\qquad c=1-r,\qquad
 \widehat D=\operatorname{diag}(D_H,D_L),
$$
where $D_H,D_L$ are arbitrary faithful density operators on the same main environment of dimension $n$. Their spectra may degenerate independently, and they need not commute. The source main block is arbitrary of mass $c$, with arbitrary supported main-tail coherence. Keep the physical tail conditions, both opposite-retained reference bridges, exact retained marginals, $r/s\le K_0$, and the fixed compact faithful set of retained sources $P$.

For all sufficiently small $r,s$ and each $j\ge1$ there are an environmental CPTP compression $\mathcal C$ and an isometric environmental decoder $\mathcal J$ with environment dimension at most $n+6nj+4n+1$. They preserve both retained marginals and satisfy $\Delta'\le\Delta$. At every positive loss,
$$
 \big\|(A-R)-\mathcal J(A'-R')\big\|_1
 \le C\big(j^{-1/2}+r^{1/4}\big)\sqrt\Delta .
$$
Here $R,R'$ are the actual ordinary Petz returns. The constant depends only on a bound for $n$, on $K_0$ and on the retained source set. It is independent of both main spectral floors and of any comparison between $D_H,D_L$. For $m$ source labels with a common reference, the same channels work with dimension at most $n+6nj+4nm+1$. A saturated reference is allowed for supported sources. Consequently all strict-score transfer conclusions of §923 hold in this class without the similarity hypothesis.

*Proof.* Put $H=(1+s)B$, $D_s=\operatorname{diag}(1,s)$, and let $H_0=M\oplus N$ be the environmental pinching of $H$. All retained operators below are lifted by the environmental identity. Write $A^d=A_M\oplus A_T$, $\bar B=H_0/(1+s)$ and $\bar R=\mathcal R_{\bar B}(P)$. Environmental data processing gives $\bar\Delta=\Delta(A^d,\bar B)\le\Delta$.

First obtain a main commutator estimate from this pinched loss. Let $\rho_M=A_M/c$, $\rho_T=A_T/r$, $\sigma_M=B_M/c$, $\sigma_T=B_T/r$, and let $P_M,P_T$ be the retained marginals of $\rho_M,\rho_T$. The physical marginal identities give $cP_M+rP_T=P$ and retained marginal $Q$ for both $\sigma_M,\sigma_T$. Hence
$$
 \bar\Delta=cf_M+rf_T,\qquad
 f_\nu=D(\rho_\nu\Vert\sigma_\nu)
       -\operatorname{Tr}P_\nu(\log P-\log Q),
$$
and data processing gives the explicit comparison
$$
 f_\nu=
 \big[D(\rho_\nu\Vert\sigma_\nu)-D(P_\nu\Vert Q)\big]
       +D(P_\nu\Vert P)
 \ge D(P_\nu\Vert P)\ge0 .
$$
On the main space put $Y=P\otimes I$. Since
$\sigma_M=(Q\otimes I)\widehat D$ and $Q\otimes I$ commutes with $\widehat D$, Gibbs variational comparison gives
$$
 \begin{aligned}
 z&=\operatorname{Tr}\exp(\log\widehat D+\log Y),\\
 f_M&=D\!\left(\rho_M\middle\Vert
       z^{-1}\exp(\log\widehat D+\log Y)\right)-\log z
       \ge-\log z .
 \end{aligned}
$$
In particular the tail term cannot cancel this main cost.

We give the required trace comparison explicitly. For positive definite $a,b$, the standard Araki–Lieb–Thirring trace inequality at exponent two gives, for every integer $k\ge1$,
$$
 \operatorname{Tr}\!\left[(b^{1/2}ab^{1/2})^{2k}\right]
 \le\operatorname{Tr}\!\left[(ba^2b)^k\right].
$$
Define
$$
 T_k=\operatorname{Tr}\!\left[
       \left(Y^{1/(2k)}\widehat D^{1/k}Y^{1/(2k)}\right)^k
       \right].
$$
Take $a=\widehat D^{1/(2k)}$ and $b=Y^{1/(2k)}$ in the trace inequality. Its two sides are $T_{2k}$ and $T_k$, so $T_{2k}\le T_k$. The Lie product formula gives $T_{2^\ell}\to z$. Cyclicity of trace and $\operatorname{Tr}D_H=\operatorname{Tr}D_L=1$ now give
$$
 \begin{aligned}
 z&\le T_2
   =\operatorname{Tr}\!\left[
       \left(\widehat D^{1/2}Y^{1/2}\right)^2\right]
   \le T_1=\operatorname{Tr}(\widehat D Y)=1,\\
 1-z&\ge1-T_2
   =\tfrac12\big\|[\widehat D^{1/2},Y^{1/2}]\big\|_2^2 .
 \end{aligned}
$$
The square in $T_2$ is the square of the matrix product inside the trace. The last identity follows by expanding the commutator norm and using cyclicity. Thus
$$
 \Delta\ge\bar\Delta\ge-c\log z
 \ge c(1-z)
 \ge\frac c2\big\|[\widehat D^{1/2},Y^{1/2}]\big\|_2^2 .
$$
Since $\|Y^{1/2}\|\le1$ and
$[\widehat D^{1/2},Y]=[\widehat D^{1/2},Y^{1/2}]Y^{1/2}
+Y^{1/2}[\widehat D^{1/2},Y^{1/2}]$, this proves
$$
 \big\|[\widehat D^{1/2},Y]\big\|_2
 \le\sqrt{8\bar\Delta/c}\le\sqrt{8\Delta/c} .
$$
This uses neither a main spectral floor nor a relative order between the two conditionals.

Use exactly the kept spaces of §923. The forward-only arrow has main low corner $D_L$, and its power columns contribute at most $2nj$ tail environmental directions. For each eigenvector $e_i^\nu$ of the main high or low block, put
$$
 s_H=1,\qquad s_L=s,\qquad
 m_i^\nu=c s_\nu d_i^\nu,\qquad
 q_i^\nu(x)=\frac{m_i^\nu}{m_i^\nu+x}.
$$
Write $X$ for the source main-tail block. Keep the two environmental components of the tail projections of
$(q_i^\nu(H))^b v_i^\nu$ for $0\le b\le j-1$, where $v_i^\nu$ is the actual bridge column. These contribute at most $4nj$ directions. Keep also both environmental components of the range of the source cross block $X^*$, adding at most $4n$ directions. Keep the entire main environment and use the erasure flag and isometric decoder of §918. For a finite family include these source directions for every label. This proves the stated dimension counts, preserves the source cross blocks exactly after decoding, and preserves the main blocks and both retained marginals. Data processing gives $\Delta'\le\Delta$ and preserves source support.

Lemma 922.1 applies to the present reference for the same reason as in §923. Its whole-reference argument uses only the physical traces, the compact faithful retained source set and the opposite retained endpoints of the bridges. In particular
$$
 \|V_f/s\|_2^2+\|V_g/\sqrt s\|_2^2
 +\|(\sqrt H-\sqrt{H_0})D_s^{-1/2}\|_2^2
 \le C\Delta .
$$
Apply this also to the compressed pair with $\Delta'$. The preceding main Gibbs argument applies there with $\bar\Delta'\le\Delta'\le\Delta$, since its main reference block and retained $P$ are identical.

For clarity compare the physical main linear terms directly. Let $E_M$ include the main joint space, and put $U=(\sqrt H-\sqrt{H_0})E_M$. The factors $G=\sqrt H D_s^{-1/2}\sqrt P$ and $\bar G=\sqrt{H_0}D_s^{-1/2}\sqrt P$ give the main linear Gram term, before its adjoint, as
$$
 L=\sqrt c\,U D_s^{-1/2}Y\widehat D^{1/2}E_M^* .
$$
Commute $Y$ to the right and write
$L_0=\sqrt c\,U D_s^{-1/2}\widehat D^{1/2}Y E_M^*$. Schatten Hölder, the main commutator estimate and Lemma 922.1 give
$$
 \|L-L_0\|_1
 \le\sqrt c\,\|U D_s^{-1/2}\|_2
             \|[Y,\widehat D^{1/2}]\|_2
 \le C\Delta .
$$
The compressed commutation costs $C\Delta'\le C\Delta$. No similarity multiplier occurs.

Let $\iota$ be the decoded joint inclusion. The matched rational powers and the root identity of §921 give, for the main root difference columns $u_i^\nu=Ue_i^\nu$ and their decoded compressed columns,
$$
 \|u_i^\nu-\iota(u_i^\nu)'\|_2
 \le\frac{C\|v_i^\nu\|}{j\sqrt{m_i^\nu}} .
$$
Indeed the preserved powers are applied to the same scale-adapted function
$\sqrt m/(\sqrt m+\sqrt x)$ and its degree-$(j-1)$ approximant from §921. After commutation, the column weight in $L_0$ is $\sqrt{c d_i^\nu/s_\nu}$. The cancellation is exact:
$$
 \frac{\sqrt{c d_i^\nu/s_\nu}}{\sqrt{m_i^\nu}}
 =\frac1{s_\nu} .
$$
Summing the $2n$ column comparisons, using $\|Y\|\le1$ and the bridge budget, proves
$$
 \|L_0-\mathcal J(L_0')\|_1
 \le\frac Cj\big(\|V_g\|_2+\|V_f/s\|_2\big)
 \le\frac Cj\sqrt\Delta .
$$

The remaining comparisons are those of §§922–923. The pinched main baseline $A_M-\bar R_M$ cancels exactly after decoding. On the tail, the decomposition $f_T$ above, the normalized tail Petz estimate and Pinsker give
$$
 \|A_T-\bar R_T\|_1
 \le Cr\sqrt{f_T}\le C\sqrt{r\Delta} .
$$
The analogous compressed estimate uses $\Delta'$. Both physical tail Gram factors have squared norm $r$, so their contribution to the return difference is $O(\sqrt{r\Delta})$ by Lemma 922.1 and Schatten Hölder. The main quadratic Gram term is $O(\Delta)$. Combining these estimates with the exact source coherence and the linear comparisons yields
$$
 \big\|(A-R)-\mathcal J(A'-R')\big\|_1
 \le C\big(j^{-1}+\sqrt r+\sqrt\Delta\big)\sqrt\Delta .
$$
All compressed errors use $\Delta'\le\Delta$, including zero compressed loss. Petz equality gives a zero compressed residual in that case.

For the same kept space the absolute comparison in §923 is unchanged. Positivity gives
$\operatorname{Tr}V_g^*(cD_H)^{-1}V_g\le sr$, so reverse removal costs $O(\sqrt r)$ in the weighted physical root norm. The forward-only high columns agree, and the low columns before multiplication by $\sqrt P$ are $\sqrt c\,\sqrt J E$. The kept forward powers compare them to error $C\sqrt n/j$. The two tail factors cost $O(\sqrt r)$. Thus the source and return root fidelities obey
$$
 \mathsf F(A,\mathcal J(A'))\ge1-r,\qquad
 \mathsf F(R,\mathcal J(R'))\ge1-C(r+n/j^2),
$$
and for bounded $n$ the absolute residual comparison is
$$
 \big\|(A-R)-\mathcal J(A'-R')\big\|_1
 \le C(\sqrt r+j^{-1}) .
$$
Split at $\Delta=j^{-1}+\sqrt r$. Below the split use the relative comparison and above it use the absolute comparison. Both give normalized error at most
$C\sqrt{j^{-1}+\sqrt r}\le C(j^{-1/2}+r^{1/4})$, as claimed.

In particular, whenever the right side below is positive, isometric decoding and Petz equality give $\Delta'>0$ and
$$
 \frac{\|A'-R'\|_1}{\sqrt{\Delta'}}
 \ge\frac{\|A-R\|_1}{\sqrt\Delta}
       -C(j^{-1/2}+r^{1/4}) .
$$
For any fixed $q\ge0$ and $\eta>0$, choose the degree so that $Cj^{-1/2}$ is smaller than half the gap between $\sqrt{q+\eta}$ and $\sqrt{q+\eta/2}$. Then take $r$ small enough for the other half. Every squared score at least $q+\eta$ transfers to one strictly above $q+\eta/2$, with the stated bounded dimensions. All entropy and root estimates used here hold on the actual reference support, as in §§922–923, so saturation requires no additional hypothesis. The trace inequality is standard Araki–Lieb–Thirring combined with the Lie product formula, applied here to this retained-block-diagonal Petz main reference. $\square$

The finite-dimensional dyadic comparison used above is available as `RefinedBMV.trace_mul_two_pow_le`. Its unitary triangularization proof applies scalar Jensen to the diagonal of the column Gram matrix and therefore gives the comparison for each positive integer power. The limit is the matrix instance of `NormedSpace.trotter_product`. [Dyadic trace powers](https://github.com/the-omega-institute/trureturing/blob/4ba5dfd8a2eae1889efb6c6b05417ce6d8e3ef83/D5/S3/Quantum/Analysis/RefinedBMVTracePower.lean) · [Lie–Trotter limit](https://github.com/the-omega-institute/trureturing/blob/4ba5dfd8a2eae1889efb6c6b05417ce6d8e3ef83/D5/S3/Quantum/Analysis/TrotterProduct.lean)

**Corollary 924.2 (Singular main conditionals).** Theorem 924.1 holds if $D_H,D_L$ are arbitrary positive semidefinite density operators, with the same error and dimension bounds, for every fixed supported source or finite common family.

*Proof.* On the given main environment choose a faithful density operator $D_*$ and replace $D_H,D_L$ by $(1-\epsilon)D_\nu+\epsilon D_*$. More explicitly, $B_\epsilon=(1-\epsilon)B+\epsilon B_*$, where $B_*$ has the product main conditionals $D_*,D_*$, the same physical tail and zero environmental bridges. This keeps both reference block masses and the actual reference marginal $Q$. It scales both physical bridges by $1-\epsilon$ and contains the support of each source. For each source, lower semicontinuity of relative entropy and operator monotonicity of the logarithm applied to $B_\epsilon\ge(1-\epsilon)B$ give
$$
 D(A\Vert B_\epsilon)\longrightarrow D(A\Vert B).
$$
For the upper bound one may add a positive scalar identity to both ordered matrices and then take its scalar to zero in the trace paired with $A$. The resulting upper bound is $D(A\Vert B_\epsilon)\le D(A\Vert B)-\log(1-\epsilon)$.

Apply Theorem 924.1 with the chosen degree $j$ to each $B_\epsilon$. For the fixed finite source and reference dimensions pass to a subsequence with constant compressed dimension. The environmental CPTP compressors and isometric environmental decoders have a convergent subsequence by compactness of the trace-preserving Choi matrices and of the finite-dimensional isometries. For a finite family use the common pair from the theorem and the same subsequence for every label. The limiting maps preserve the exact retained marginals. Lower semicontinuity at the compressed pair gives $\Delta'\le\liminf_{\epsilon\to0}\Delta_\epsilon'\le\Delta$ and hence support. The ordinary Petz return is continuous at these references since $Q$ is fixed and faithful and the matrix square root is continuous. Passing to the limit in the decoded residual estimate proves the assertion, and the strict-margin conclusion follows with the same choices of $j$ and $r$. $\square$

## 追加锚（本行以下为增补区）

## 925. Conditional environmental decision risks at a prescribed physical loss

This section uses §§922–924 of Continuation XII at Theory revision `cfbea3e620b1cfbe3062d052ee05adeb12c833e9`. All logarithms are natural. The loss is the actual relative-entropy loss $\Delta=D(A\Vert B)-D(P\Vert Q)$ of that chart.

**Theorem 925.1 (Conditional label risk and two exact physical calibrations).** Let $c=1-r>0$, let $D_H,D_L$ be the main environmental density operators in §924 on an arbitrary common finite-dimensional space, and put $\beta=|(\sqrt P)_{HL}|^2>0$. Define the equal-prior conditional experiment by choosing one retained label $H$ or $L$ with probability $1/2$ and supplying $N$ independent copies of its main environmental state $D_H$ or $D_L$. Its minimum average error is
$$
 e_N=\frac12\left(1-\frac12\|D_H^{\otimes N}-D_L^{\otimes N}\|_1\right).
$$
For every physical supported source in §924,
$$
 e_N\ge\frac{1-\sqrt{1-\left(1-\frac{\Delta}{2c\beta}\right)_+^{2N}}}{2},
 \qquad x_+=\max\{x,0\}.
$$
This includes singular main conditionals with fixed retained reference marginal and finite supported loss. Equal priors specify this decision problem independently of the physical reference frequencies $Q_{HH},Q_{LL}$.

There are two families realizing the following further assertions. Fix $0<a<1$, fix small $r=s>0$, and set
$$
 P=\frac{I+aX}{2},\qquad Q=\frac{\operatorname{diag}(1,s)}{1+s},\qquad c=1-r,
$$
where $X=|H\rangle\langle L|+|L\rangle\langle H|$. Both families have a two-dimensional main environment, one additional tail flag, zero reference and source bridges, and the common matched product tail $A_T=rP$, $B_T=rQ$. Their retained marginals are exactly $P,Q$. Their sources are positive definite on the corresponding actual reference supports. In each family choose the source that minimizes the physical loss subject to these data and to main source marginal $P$.

For the smooth family take $0<t<1$ and
$$
 D_H=\operatorname{diag}\left(\frac{1+t}{2},\frac{1-t}{2}\right),\qquad
 D_L=\operatorname{diag}\left(\frac{1-t}{2},\frac{1+t}{2}\right).
$$
Its unique minimizing main source is an equal mixture, over the two environmental flags, of retained qubit states with Bloch vectors $(a,0,b)$ and $(a,0,-b)$. Here $b\in(0,\sqrt{1-a^2})$ is the unique solution of
$$
 \frac{b\operatorname{atanh}\sqrt{a^2+b^2}}{\sqrt{a^2+b^2}}
 =\operatorname{atanh}t.
$$
Writing its loss as $\Delta=c f_a(t)$ gives
$$
 f_a(t)=\kappa_a t^2+O(t^4),\qquad
 \kappa_a=\frac{1-a/\operatorname{atanh}a}{2}>0.
$$
Measurement of each environmental flag followed by majority rule, with a fair randomized decision on ties, attains $e_N$. Whenever $t=t_N\to0$ and $N\Delta/c\to\tau\in(0,\infty)$,
$$
 e_N\longrightarrow\Phi\left(-\sqrt{\tau/\kappa_a}\right),
$$
where $\Phi$ is the standard normal distribution function.

For the rare family take $0<\varepsilon<1$ and
$$
 D_H=\operatorname{diag}(1,0),\qquad
 D_L=\operatorname{diag}(1-\varepsilon,\varepsilon).
$$
The unique minimizing main source has common-flag block $P-w|L\rangle\langle L|$ and rare-flag block $w|L\rangle\langle L|$, with
$$
 w=\varepsilon k+O(\varepsilon^2),\qquad
 k=\exp\langle L|\log P|L\rangle=\frac{\sqrt{1-a^2}}2.
$$
Its loss $\Delta=c g_a(\varepsilon)$ satisfies
$$
 g_a(\varepsilon)=\rho_a\varepsilon+O(\varepsilon^2),\qquad
 \rho_a=\frac{1-\sqrt{1-a^2}}2>0.
$$
The decision that reports $L$ upon observing any rare flag and reports $H$ otherwise attains
$$
 e_N=\frac{(1-\varepsilon)^N}{2}.
$$
Whenever $\varepsilon=\varepsilon_N\to0$ and $N\Delta/c\to\tau\in(0,\infty)$,
$$
 e_N\longrightarrow\frac12\exp(-\tau/\rho_a).
$$
For every sufficiently small fixed $\tau>0$ and every sufficiently large integer $N$, the two parameters can be calibrated to exactly the same physical loss $\Delta=c\tau/N$. Their risks have different limits. The same fixed six-dimensional joint space also supplies calibrations with exactly $N\Delta=1$ and explicit optimal readouts. These conclusions hold with fixed small $r=s$, and along $r=s\to0$ with the corresponding mass $c=1-r$.

*Proof.* Write $\alpha=\operatorname{Tr}(\sqrt{D_H}\sqrt{D_L})$. The main commutator estimate proved in §924 gives
$$
 \begin{aligned}
 \Delta&\ge\frac c2\|[\widehat D^{1/2},(P\otimes I)^{1/2}]\|_2^2\\
 &=c\beta\|\sqrt{D_H}-\sqrt{D_L}\|_2^2
 =2c\beta(1-\alpha).
 \end{aligned}
$$
Indeed the two off-diagonal retained blocks of the commutator are scalar multiples of the difference of the environmental roots, and their squared norms add. The diagonal blocks vanish. Consequently $\alpha\ge(1-\Delta/(2c\beta))_+$. For root fidelity $F_*(U,V)=\|\sqrt U\sqrt V\|_1$, the trace-norm bound on the trace gives $F_*(D_H,D_L)\ge\alpha$. Root fidelity is multiplicative under tensor products. The upper trace-distance bound of Fuchs–van de Graaf therefore gives
$$
 \frac12\|D_H^{\otimes N}-D_L^{\otimes N}\|_1
 \le\sqrt{1-F_*(D_H,D_L)^{2N}}
 \le\sqrt{1-(1-\Delta/(2c\beta))_+^{2N}}.
$$
The equal-prior Helstrom formula proves the claimed lower bound.

For singular conditionals use precisely the faithful regularization of Corollary 924.2. Keep the source $A$ fixed and supported, keep $P,Q,c$ fixed, and replace $B$ by $B_\eta=(1-\eta)B+\eta B_*$ with faithful product main conditionals in $B_*$, the same tail, and zero bridges. The main conditionals become $(1-\eta)D_\nu+\eta D_*$. Lower semicontinuity and $B_\eta\ge(1-\eta)B$ imply
$$
 D(A\Vert B)\le\liminf_{\eta\downarrow0}D(A\Vert B_\eta)
 \le\limsup_{\eta\downarrow0}D(A\Vert B_\eta)
 \le D(A\Vert B),
$$
since $D(A\Vert B_\eta)\le D(A\Vert B)-\log(1-\eta)$. Thus $\Delta_\eta\to\Delta$. Continuity of finite-dimensional square roots, tensor products and trace norms passes the estimate to the endpoint. The limit here is at each fixed $N$.

We now verify the two physical constructions and the constrained minima. Write $q_H=1/(1+s)$ and $q_L=s/(1+s)$. On the orthogonal main and tail environment spaces set
$$
 B=c\left(q_H|H\rangle\langle H|\otimes D_H
          +q_L|L\rangle\langle L|\otimes D_L\right)\oplus rQ,
 \qquad A=c\rho\oplus rP,
 \qquad \operatorname{Tr}_E\rho=P.
$$
The trace of each conditional is one. Hence both displayed joint states have trace one and retained marginals $Q,P$, respectively. Their main masses are $c$ and their tail masses are $r$. The physical $H=(1+s)B$ has main block $c\operatorname{diag}(D_H,sD_L)$ and tail $r\operatorname{diag}(1,s)$, as required. Direct-sum relative entropy and cancellation of the retained $\log Q$ term give the exact identity
$$
 \frac{\Delta}{c}
 =\operatorname{Tr}\rho\log\rho
   -\operatorname{Tr}\rho\log\widehat D
   -\operatorname{Tr}P\log P,
 \qquad \widehat D=\operatorname{diag}(D_H,D_L).
$$
The product tail contributes exactly zero loss. This identity shows that the constrained main Gibbs loss is independent of $Q$ for these sources. In the singular case logarithms are evaluated on the actual reference support.

Both references are diagonal in the environmental flags. Dephasing the source in those flags preserves its retained marginal and cannot increase its relative entropy to $B$. Thus the minimization reduces to positive retained blocks $R_0,R_1$ with $R_0+R_1=P$. Strict convexity of $\operatorname{Tr}\rho\log\rho$ on the allowed support implies uniqueness. It also shows that a source with flag coherence cannot furnish a further minimizer, since equality in the dephasing entropy inequality forces flag diagonality.

For the smooth family the reduced objective is invariant under swapping the flags and conjugating each retained block by $X$. This follows from the displayed cancellation identity even though $Q$ generally has unequal diagonal entries. Average over that symmetry. Uniqueness makes the minimizing blocks invariant, so $R_1=XR_0X$ and each block has trace $1/2$. Complex conjugation in the chosen real basis is another symmetry. Averaging with it sets the retained $Y$ coordinate to zero. The constraint then forces
$$
 R_0=\frac12\sigma_b,\qquad R_1=\frac12\sigma_{-b},\qquad
 \sigma_b=\frac{I+aX+bZ}{2},\qquad
 Z=|H\rangle\langle H|-|L\rangle\langle L|.
$$
Define
$$
 h(v)=\frac{1+v}{2}\log\frac{1+v}{2}
      +\frac{1-v}{2}\log\frac{1-v}{2},\qquad
 R=\sqrt{a^2+b^2}.
$$
The exact scalar objective, including all normalization constants, is
$$
 F_a(b,t)=h(R)-h(a)-\frac12\log(1-t^2)-b\operatorname{atanh}t,
 \qquad |b|\le\sqrt{1-a^2}.
$$
Its derivative is $b\operatorname{atanh}R/R-\operatorname{atanh}t$. The derivative of its first term is strictly positive, as follows from $h'(R)=\operatorname{atanh}R$, $h''(R)=1/(1-R^2)$ and $a>0$. The objective is strictly convex. At $b=0$ its derivative is negative, and at the positive endpoint its one-sided derivative is $+\infty$. Hence the unique stationary point stated in the theorem is the global minimum and is strictly interior. In particular both $\sigma_b$ and $\sigma_{-b}$ are faithful. The implicit function theorem at $(b,t)=(0,0)$ gives
$$
 b=\frac{a}{\operatorname{atanh}a}t+O(t^3).
$$
Substitution into $F_a$ proves $f_a(t)=\kappa_a t^2+O(t^4)$. The minimum is even and analytic near zero, and
$$
 f_a'(t)=\frac{t-b}{1-t^2}=2\kappa_a t+O(t^3)>0
$$
for small positive $t$.

The smooth conditional states commute. Measuring their common eigenbasis preserves their entire likelihood ratio, so it attains the quantum Helstrom optimum. If $K$ counts the first flag, its likelihood ratio is $((1+t)/(1-t))^{2K-N}$. Thus majority rule with randomized ties is optimal and
$$
 e_N=\Pr\{K<N/2\}+\frac12\Pr\{K=N/2\},
 \qquad K\sim\operatorname{Bin}\left(N,\frac{1+t}{2}\right).
$$
Under the stated scaling $Nt^2\to\tau/\kappa_a$. The Lindeberg central limit theorem applies to this triangular array of independent Bernoulli variables. Their success probabilities tend to $1/2$, their total variance is asymptotic to $N/4$, and the centered summands are bounded. The standardized threshold tends to $-\sqrt{\tau/\kappa_a}$. A binomial point mass is $O(N^{-1/2})$ uniformly when the success probability stays in a compact subset of $(0,1)$, by Stirling's formula. Thus the randomized tie contribution tends to zero and the asserted normal limit follows.

For the rare family the supported rare-flag block has the form $wE$, where $E=|L\rangle\langle L|$. The common-flag block must then be $S(w)=P-wE$. Positivity gives the exact feasible interval
$$
 0\le w\le W=\frac{1-a^2}{2},\qquad
 \det S(w)=\frac{1-a^2}{4}-\frac w2.
$$
The exact scalar constrained relative entropy after the retained cancellation is
$$
 G_a(w,\varepsilon)
 =\operatorname{Tr}S(w)\log S(w)+w\log w-\operatorname{Tr}P\log P
  -\left(\frac12-w\right)\log(1-\varepsilon)-w\log\varepsilon.
$$
Here $0\log0=0$. For $0<w<W$ differentiation gives
$$
 \begin{aligned}
 \partial_wG_a
 &=\log\frac{w(1-\varepsilon)}{\varepsilon}
      -\langle L|\log S(w)|L\rangle,\\
 \partial_w^2G_a
 &=\frac1w+\langle L|\mathrm D\log_{S(w)}[E]|L\rangle>0.
 \end{aligned}
$$
The second term is nonnegative because
$$
 \langle L|\mathrm D\log_S[E]|L\rangle
 =\int_0^\infty\langle L|(S+uI)^{-1}|L\rangle^2\,du\ge0.
$$
At $w\downarrow0$ the first derivative tends to $-\infty$. At $w\uparrow W$ the least eigenvalue of $S(w)$ tends to zero, and its kernel at $W$ has nonzero overlap with $|L\rangle$. Consequently $\langle L|\log S(w)|L\rangle\to-\infty$ and the derivative tends to $+\infty$. There is exactly one minimizer in $(0,W)$, with stationarity equation
$$
 w=\frac{\varepsilon}{1-\varepsilon}
       \exp\langle L|\log(P-wE)|L\rangle.
$$
This proves global optimality and excludes both boundary candidates. The implicit function theorem for this last equation at $(w,\varepsilon)=(0,0)$ yields $w=k\varepsilon+O(\varepsilon^2)$. The eigenvalues of $P$ are $(1+a)/2,(1-a)/2$, and $|L\rangle$ has equal squared overlap with their eigenvectors. Hence $k=\sqrt{1-a^2}/2$.

For completeness the terms of first order in the exact objective are
$$
 \begin{aligned}
 \operatorname{Tr}S(w)\log S(w)
 &=\operatorname{Tr}P\log P-w(\log k+1)+O(w^2),\\
 G_a(w,\varepsilon)
 &=\frac{\varepsilon}{2}-w(\log k+1)
        +w\log(w/\varepsilon)+O(\varepsilon^2)
 \quad\text{when }w=k\varepsilon+O(\varepsilon^2).
 \end{aligned}
$$
Thus $g_a(\varepsilon)=\rho_a\varepsilon+O(\varepsilon^2)$. At the minimizer the envelope derivative is
$$
 g_a'(\varepsilon)
 =\frac{1/2-w}{1-\varepsilon}-\frac{w}{\varepsilon}
 =\rho_a+O(\varepsilon)>0
$$
for sufficiently small positive $\varepsilon$. The minimizing $S(w)$ is positive definite and $w>0$, so the source is faithful on the three-dimensional main reference support. The tail $rP$ is faithful as well.

In the rare conditional experiment, $H$ always emits the common flag. A rare flag certifies $L$. On the all-common string the likelihood under $H$ is one and under $L$ is $(1-\varepsilon)^N$, so the optimal decision there is $H$. The exact risk and its exponential limit follow. This likelihood calculation also proves optimality among all collective quantum measurements, since both density operators are diagonal.

The two local strict monotonicity results allow exact calibration. For each fixed $\tau>0$ and all sufficiently large $N$, define the unique small positive parameters by
$$
 f_a(t_N)=g_a(\varepsilon_N)=\frac{\tau}{N}.
$$
These are explicit scalar prescriptions for the physical states and their minimizing sources. They give exactly equal $N\Delta=c\tau$ at every such $N$. The two limiting risks have the small-$\tau$ expansions
$$
 \begin{aligned}
 \Phi(-\sqrt{\tau/\kappa_a})
 &=\frac12-\frac{\sqrt\tau}{\sqrt{2\pi\kappa_a}}+O(\tau^{3/2}),\\
 \frac12e^{-\tau/\rho_a}
 &=\frac12-\frac{\tau}{2\rho_a}+O(\tau^2).
 \end{aligned}
$$
They therefore differ for all sufficiently small positive $\tau$. Convergence makes the finite-$N$ risks unequal for all sufficiently large $N$ at that exact common loss.

One can also exhibit a fixed physical choice at the threshold itself. Take $a=3/5$ and $r=s=1/100$, so $c=99/100$, $\rho_a=1/10$, and $\kappa_a=(1-3/(5\log2))/2$. For all sufficiently large integers $N$, calibrate
$$
 f_a(t_N)=g_a(\varepsilon_N)=\frac1{cN}.
$$
Both physical losses are then exactly $\Delta=1/N$. The joint dimension stays $2(2+1)=6$. The explicit majority and rare-flag readouts above have limiting risks
$$
 \Phi\left(-\frac1{\sqrt{c\kappa_a}}\right),\qquad
 \frac12e^{-1/(c\rho_a)}.
$$
These are unequal even at this threshold. For example, put $z=1/\sqrt{c\kappa_a}$. The elementary Mills bounds
$$
 \frac{z}{1+z^2}\frac{e^{-z^2/2}}{\sqrt{2\pi}}
 <\Phi(-z)<\frac1z\frac{e^{-z^2/2}}{\sqrt{2\pi}}
$$
give the conservative disjoint enclosures
$$
 5.2\times10^{-5}
 <\Phi(-z)<5.7\times10^{-5},\qquad
 2.0\times10^{-5}<\frac12e^{-1000/99}<2.1\times10^{-5}.
$$
The enclosures follow by substituting $0.69314<\log2<0.69315$ in those elementary bounds. Thus sufficiently large finite-$N$ instances at the identical threshold have distinct risks, and both optimal decisions are observed by measuring the displayed environmental flags. All normalizations, minimizers and scalar losses above are independent of $s$ after the retained cancellation. They remain valid for fixed small $r=s$, or for $r=s\to0$ with calibration by the current value of $c$. In the latter case $c\to1$. $\square$

The fidelity inequality used here is the standard Fuchs–van de Graaf inequality, with the root-fidelity convention made explicit above. See C. A. Fuchs and J. van de Graaf, “Cryptographic distinguishability measures for quantum-mechanical states,” IEEE Transactions on Information Theory 45 (1999), 1216–1227, doi:10.1109/18.761271. The probability limit uses the classical Lindeberg central limit theorem for bounded independent triangular arrays and the elementary binomial point-mass estimate from Stirling's formula. These standard inputs are applied to the conditional environmental experiment specified in the theorem. 

The scope is the equal-prior label decision from independent copies of the two main conditional states. The physical retained reference weights remain $Q$, and the exact examples constrain the normalized main source marginal to $P$. A comparison of full physical marginal experiments, a different prior, tail-sampling protocols, and correlated repeated preparations each require their own decision analysis. The universal bound supplies a lower bound on this conditional risk. The two calibrated families establish that the scalar $N\Delta$ alone does not determine its exact value. All assertions in this section are finite-dimensional mathematical statements with the limiting regimes specified above.

## 追加锚（本行以下为增补区）

## 926. Physical compression with a coherent main block and no spectral floors

**Theorem 926.1 (Compression of the full coherent Petz residual).** Let the environment be the orthogonal sum of a main space of dimension $n$ and an arbitrary finite-dimensional tail space. On a retained qubit put $D_s=\operatorname{diag}(1,s)$ and $Q=D_s/(1+s)$, with $0<s<1$. Let $B$ be a density operator and, in the environmental main-tail order, write
$$
 H=(1+s)B=\begin{pmatrix}M&V^*\\ V&N\end{pmatrix},\qquad
 H_0=M\oplus N,\qquad c=1-r.
$$
Assume the actual physical marginal identities
$$
 \operatorname{Tr}_{\rm env}M=cD_s,\qquad
 \operatorname{Tr}_{\rm env}N=rD_s,
$$
and assume that the only main-tail reference bridges have opposite retained endpoints:
$$
 V=V_gP_{M,H}+V_fP_{M,L},\qquad
 V_g=P_{T,L}VP_{M,H},\quad V_f=P_{T,H}VP_{M,L}.
$$
Here the subscripts specify environmental sector and physical retained coordinate. Retained operators are lifted by the environmental identity. The main block $M$ may have arbitrary retained coherence consistent with its actual marginal $cD_s$. All reference blocks may be positive semidefinite, with exact zero eigenvalues. The full reference may be saturated.

Let $A$ be any density operator supported on $B$, with main and tail masses $c,r$, arbitrary main block and arbitrary main-tail cross block $X$, and retained marginal $P$ in a fixed compact set $\mathcal K$ of faithful qubit densities. Suppose $r,s$ are sufficiently small and $r/s\le K_0<\infty$. Define the actual loss and ordinary Petz return by
$$
 \Delta=D(A\Vert B)-D(P\Vert Q),\qquad
 R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt B.
$$
For every integer $j\ge1$ there are an environmental CPTP compression $\mathcal C$ and an isometric environmental decoder $\mathcal J$ whose compressed environment dimension is at most
$$
 n+4nj+4n+1.
$$
For a finite family of $m$ allowed sources with common reference and splitting, one pair of maps works for all labels with dimension at most $n+4nj+4nm+1$. Its reference-dependent part is common to all sources. The additional source-dependent part retains all their cross spans. Write $A'=\mathcal C(A)$, $B'=\mathcal C(B)$, $R'=\mathcal R_{B'}(P)$ and $\Delta'=D(A'\Vert B')-D(P\Vert Q)$. Both retained marginals are exact, the compressed chart has the same physical main and tail marginals and bridge directions, and
$$
 0\le\Delta'\le\Delta.
$$
With $E=\|(A-R)-\mathcal J(A'-R')\|_1$, the same maps satisfy
$$
 \begin{aligned}
 E&\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
       &&(0\le\Delta\le1),\\
 E&\le C(j^{-1}+\sqrt r)
       &&(\Delta\ge0),\\
 E&\le C\sqrt{j^{-1}+\sqrt r}\,\sqrt\Delta
   \le C(j^{-1/2}+r^{1/4})\sqrt\Delta
       &&(\Delta\ge0).
 \end{aligned}
$$
The constant $C$ depends only on an upper bound for $n$, on $K_0$ and on $\mathcal K$. It is independent of every positive spectral floor, the tail dimension, the loss and the number of source labels. For root fidelity,
$$
 \mathsf F(A,\mathcal J(A'))\ge1-r,\qquad
 \mathsf F(R,\mathcal J(R'))\ge1-C(r+j^{-2}).
$$
Consequently, when $\Delta>0$ and $\|A-R\|_1/\sqrt\Delta>C(j^{-1/2}+r^{1/4})$, one has $\Delta'>0$ and
$$
 \frac{\|A'-R'\|_1}{\sqrt{\Delta'}}
 \ge \frac{\|A-R\|_1}{\sqrt\Delta}
      -C(j^{-1/2}+r^{1/4}).
$$
Every fixed strict squared-score excess $q+\eta$, with $q\ge0$ and $\eta>0$, therefore transfers to a score strictly above $q+\eta/2$ in bounded dimension, by first choosing $j$ and then taking $r,s$ small. For any number $k$ of copies, the original and compressed experiments, with the sources, their actual returns, or both as labels, admit common channels in both directions with normalized trace error at most
$$
 \sqrt{1-\big(1-C(r+j^{-2})\big)_+^{2k}}.
$$

*Proof.* All square roots are the actual positive square roots. No inverse of $M$ or of its retained diagonal blocks will be used. Constants in per-column estimates below do not depend on $n$ or on spectra. Constants after summing the finitely many main columns may depend on $n$ as stated.

First record the loss budgets. Put $A^d=A_M\oplus A_T$, $\bar B=H_0/(1+s)$ and $\bar\Delta=\Delta(A^d,\bar B)$. Environmental pinching preserves the retained marginals, so data processing gives $0\le\bar\Delta\le\Delta$. On the positive-mass sectors put $\rho_M=A_M/c$, $\rho_T=A_T/r$, $\sigma_M=M/[c(1+s)]$, $\sigma_T=N/[r(1+s)]$, and denote the retained marginals of $\rho_\nu$ by $P_\nu$. Both $\sigma_\nu$ have actual retained marginal $Q$, and $cP_M+rP_T=P$. Thus the exact entropy identity is
$$
 \begin{aligned}
 \bar\Delta&=cf_M+rf_T,\\
 f_\nu&=D(\rho_\nu\Vert\sigma_\nu)
           -\operatorname{Tr}P_\nu(\log P-\log Q)\\
 &=\big[D(\rho_\nu\Vert\sigma_\nu)-D(P_\nu\Vert Q)\big]
       +D(P_\nu\Vert P)\ge0.
 \end{aligned}
$$
Zero-mass sectors are omitted. This identity does not assume a product source or a product main reference.

The whole-reference Gibbs argument in §913 gives, with $S=\sqrt H$,
$$
 \|P_LSP_H\|_2\le C\sqrt{s\Delta}.
$$
Indeed Gibbs variational comparison bounds the mass-one Gibbs gap by $\Delta$ for any supported source. Apply the same argument to $(A^d,\bar B)$ to obtain the identical bound for $\sqrt{H_0}$, with $\bar\Delta\le\Delta$. The retained pinches of $H$ and $H_0$ coincide because every removed bridge has opposite retained endpoints. The blockwise Powers–Størmer argument of Lemma 922.1 therefore yields, in the present coherent-main setting as well,
$$
 \|(\sqrt H-\sqrt{H_0})D_s^{-1/2}\|_2\le C\sqrt\Delta.
$$
To spell out the spectral independence, for a positive $K$ whose root has retained blocks $\left(\begin{smallmatrix}U&Z\\Z^*&W\end{smallmatrix}\right)$, the squared Hilbert–Schmidt errors on each diagonal block between $\sqrt K$ and $\sqrt{\mathcal P K}$ are at most $\|Z\|_2^2$. The off-diagonal errors have the same bound. Right multiplication by $D_s^{-1/2}$ costs at most $s^{-1/2}$, and $\|Z\|_2^2\le Cs\Delta$. Apply this separately to $H,H_0$.

Squaring $S$ as in Lemma 922.1 and using the physical traces gives
$$
 \|V_f\|_2\le Cs\sqrt\Delta,\qquad
 \|V_g\|_2\le C\sqrt{s\Delta}.
 \tag{926.1}
$$
In detail the forward factors are bounded by $\sqrt s$ and $\sqrt r$, whereas the reverse factors are bounded by $1$ and $\sqrt{sr}$. The common high-low root factor is bounded by $C\sqrt{s\Delta}$ and $r\le K_0s$. None of these arguments requires a diagonal main reference. All these budgets also hold after compression, with $\Delta'$.

Let $S_M=\sqrt M$. Write the retained pinch of $M$ as
$$
 M_d=c\operatorname{diag}(D_H,sD_L),\qquad
 \widehat D=\operatorname{diag}(D_H,D_L),
$$
where $D_H,D_L$ are positive semidefinite environmental density operators. The main high-low block $Z_M=P_{M,H}S_MP_{M,L}$ satisfies $\|Z_M\|_2\le C\sqrt{s\Delta}$ by the bound for $\sqrt{H_0}$. The same blockwise argument gives
$$
 \|(S_M-\sqrt{M_d})D_s^{-1/2}\|_2
 =\|D_s^{-1/2}(S_M-\sqrt{M_d})\|_2
 \le C\sqrt\Delta.
 \tag{926.2}
$$
The equality here follows from invariance under adjoint.

The actual amplitude estimate of §909 at the supported pair $(A^d,\bar B)$, restricted to its main block and with its adjoint orientation if necessary, is
$$
 \|\sqrt{A_M}-\sqrt P D_s^{-1/2}S_M\|_2\le C\sqrt\Delta.
$$
Since $D_s^{-1/2}\sqrt{M_d}=\sqrt c\,\widehat D^{1/2}$, (926.2) compares the second term to $\sqrt c\sqrt P\widehat D^{1/2}$. Comparing that product with its adjoint through the self-adjoint $\sqrt{A_M}$ proves
$$
 \|[\sqrt P,\widehat D^{1/2}]\|_2\le C\sqrt{\Delta/c},\qquad
 \|[P,\widehat D^{1/2}]\|_2\le C\sqrt{\Delta/c}.
 \tag{926.3}
$$
The second assertion follows by expanding $[P,T]=\sqrt P[\sqrt P,T]+[\sqrt P,T]\sqrt P$. This replaces any similarity-multiplier or conditional-floor hypothesis.

We now construct a single kept space for all estimates. Take an orthonormal eigenbasis $e_i$ of $M$ with positive eigenvalues $\lambda_i$, and put $v_i=Ve_i$, embedded in the joint tail. For every $i$ keep both physical environmental components of the tail projection of
$$
 \left(\frac{\lambda_i}{\lambda_i+H}\right)^b v_i,
 \qquad 0\le b\le j-1.
 \tag{926.4}
$$
There are at most $2n$ such eigenvectors, so this costs at most $4nj$ tail environmental directions. Positivity gives $Ve=0$ for $e\in\ker M$: otherwise the quadratic form on vectors $(te,y)$ would have a nonzero linear term in $t$ and could not be nonnegative. Also $He=0$, hence $\sqrt H e=0$, for these embedded main vectors. No rational column is needed at zero eigenvalue.

Keep the entire main environment. For each source keep both environmental components of $\operatorname{ran}X^*$. Its joint dimension is at most $2n$, so this costs at most $4n$ environmental directions per label. Compress the orthogonal complement to one erasure flag, and decode as in §918: include the kept environment and send the flag to any fixed unit vector in its complement. Omit the flag if there is no complement. These are an environmental CPTP map and an isometric decoder, with the asserted dimensions. The decoder preserves every main block and every source cross block exactly. Both retained marginals and both sector masses are exact. The flag has no main bridge, and the kept bridges retain their physical endpoints. Data processing gives $0\le\Delta'\le\Delta$, including source support on $B'$. The latter also follows directly by applying the channel to $A\le tB$ for some finite $t$ on the actual finite-dimensional support. Compression after decoding fixes all compressed sources, references and returns, since they are block diagonal between kept space and flag.

For $\lambda_i>0$, the preserved equations $(\lambda_i+H)y=\lambda_i x$ show inductively that the rational columns (926.4) lift exactly from the compressed reference. Main components are automatically kept, and the flag is uncoupled from these equations. Positivity of $\lambda_i+H$ gives uniqueness. With $\iota$ the decoded inclusion, the exact identity
$$
 (\sqrt H-\sqrt{\lambda_i})e_i
       =(\sqrt H+\sqrt{\lambda_i})^{-1}v_i
$$
and the degree-$(j-1)$ approximation from §921 to
$$
 \frac{\sqrt\lambda}{\sqrt\lambda+\sqrt x}
 =\varphi\!\left(\frac\lambda{\lambda+x}\right),\qquad
 \varphi(z)=\frac{\sqrt z}{\sqrt z+\sqrt{1-z}},
$$
give, for $U=(\sqrt H-\sqrt{H_0})E_M$ and its compressed counterpart,
$$
 \|(U-\iota U')e_i\|\le\frac{C\|Ve_i\|}{j\sqrt{\lambda_i}}.
 \tag{926.5}
$$
Here $E_M$ is the main joint inclusion. The approximation error is $C/j$ on $[0,1]$: after $z=(1+\cos\theta)/2$ the cosine coefficients are $O(k^{-2})$, as proved in §921. Thus (926.5) holds uniformly down to arbitrarily small positive $\lambda_i$, while kernel columns agree exactly. Importantly the very same rational columns will suffice for the absolute comparison. No forward polynomial space is added.

We prove the weighted, per-column estimate needed for the coherent main. Write $e=e_H+e_L$ for any unit positive-eigenvalue eigenvector of $M$, with eigenvalue $\lambda$, and set $a=\|e_H\|$, $b=\|e_L\|$. The main linear Gram weight is
$$
 w(e)=\|\widehat D^{1/2}D_s^{-1/2}e\|.
$$
From the diagonal blocks of $M$,
$$
 w(e)\le c^{-1/2}\big(\|S_Me_H\|+s^{-1}\|S_Me_L\|\big).
$$
Projecting $S_Me=\sqrt\lambda e$ into its retained blocks and using $\|Z_M\|\le C\sqrt{s\Delta}$ gives, for $\nu=H,L$,
$$
 \|S_Me_\nu\|\le\sqrt\lambda\|e_\nu\|+C\sqrt{s\Delta}.
$$
As $c$ is bounded below,
$$
 w(e)\le C\left[\sqrt\lambda(a+b/s)+\sqrt{\Delta/s}\right].
 \tag{926.6}
$$
Positivity of the two-sector block matrix gives the Schur estimate
$$
 \|Ve\|\le\sqrt{\lambda\|N\|},\qquad \|N\|\le(1+s)r.
 \tag{926.7}
$$
Consequently the last term of (926.6), multiplied by $\|Ve\|/\sqrt\lambda$, is at most $C\sqrt\Delta$, because $r/s\le K_0$.

For the other terms use $Ve=V_ge_H+V_fe_L$. The products with $V_f$ are bounded by $C\sqrt\Delta$ using (926.1), since $(a+b/s)s b\le2$. The product $a\|V_ge_H\|$ is bounded by $C\sqrt\Delta$ as well. The potentially dangerous product is $(b/s)\|V_ge_H\|$. A local estimate controls this product with the physical low-sector scale $s$. In physical retained blocks of $S=\sqrt H$,
$$
 V_ge_H=P_{T,L}(S_{LH}S_{HH}+S_{LL}S_{LH})e_H.
$$
The physical low trace gives $\|S_{LL}\|\le\sqrt s$, while $\|S_{LH}\|_2\le C\sqrt{s\Delta}$. Moreover
$$
 \|S_{HH}e_H\|\le\|Se_H\|=\|S_Me_H\|
       \le\sqrt\lambda a+C\sqrt{s\Delta}.
$$
The equality follows from the actual main principal block $H_{MM}=M$ by evaluating the squared norms through the positive square roots $\sqrt H$ and $\sqrt M$. Therefore
$$
 \|V_ge_H\|\le C\sqrt{s\Delta}
       \big(\sqrt\lambda a+\sqrt{s\Delta}+\sqrt s\,a\big).
 \tag{926.8}
$$
Finally $\sqrt\lambda b=\|P_{M,L}S_Me\|\le\sqrt{cs}$ by the physical main low trace. Multiplying (926.8) by $b/s$ bounds its three terms by $C\sqrt\Delta$, $C\Delta$ and $C\sqrt\Delta$, respectively. For $\Delta\le1$ this proves the dimension- and spectrum-independent estimate
$$
 \frac{w(e)\|Ve\|}{\sqrt\lambda}\le C\sqrt\Delta.
 \tag{926.9}
$$
This is a per-column assertion. Summing up to $2n$ columns below is a finite-dimensional estimate with an $n$-dependent constant. No bound uniform in unbounded main rank is asserted.

We next compare full residuals. Write physical factors with output on the left as
$$
 G=\sqrt H D_s^{-1/2}\sqrt P,\qquad
 \bar G=\sqrt{H_0}D_s^{-1/2}\sqrt P,
$$
so $R=GG^*$ and $\bar R=\bar G\bar G^*$. Split their input columns into main and tail. The weighted root budget gives $\|G-\bar G\|_2\le C\sqrt\Delta$. Both tail factors have squared norm exactly $r$, by their actual reference tail marginals $rQ$. Their Gram difference is therefore $O(\sqrt{r\Delta})$. The quadratic main increment is $O(\Delta)$.

Before adding its adjoint, the exact main linear term is
$$
 L=U D_s^{-1/2}P D_s^{-1/2}S_ME_M^*.
$$
Use (926.2) on the left-normalized $S_M$ and Schatten Hölder with $\|UD_s^{-1/2}\|_2\le C\sqrt\Delta$ to replace this by $\sqrt c\,UD_s^{-1/2}P\widehat D^{1/2}E_M^*$ at cost $C\Delta$. Then (926.3) commutes $P$ to the right at cost $C\Delta$, leaving
$$
 L_0=\sqrt c\,UD_s^{-1/2}\widehat D^{1/2}PE_M^*.
$$
Perform both replacements also after compression, at cost $C\Delta'\le C\Delta$. Expanding $U-\iota U'$ in the eigenbasis of $M$, the row belonging to $e_i$ in $D_s^{-1/2}\widehat D^{1/2}P$ has norm at most $w(e_i)$, since $\|P\|\le1$. Kernel columns vanish. Equations (926.5) and (926.9), summed as rank-one trace norms over at most $2n$ positive columns, yield
$$
 \|L_0-\mathcal J(L_0')\|_1\le\frac{C_n}{j}\sqrt\Delta
 \qquad(\Delta\le1).
 \tag{926.10}
$$
The order of the retained factor and the environmental roots has thus been accounted for without a main spectral inverse.

It remains to control the pinched tail residual. Choose a fixed $\epsilon>0$ so that every qubit density within trace norm $\epsilon$ of $\mathcal K$ lies in an enlarged compact faithful set. If $\|P_T-P\|_1\le\epsilon$, apply the §909 amplitude estimate to the normalized tail pair $(\rho_T,\sigma_T)$ with retained source $P_T$ in this enlarged set. Turning the amplitude bound into a trace bound gives
$$
 \|\rho_T-\mathcal R_{\sigma_T}(P_T)\|_1
 \le C\sqrt{D(\rho_T\Vert\sigma_T)-D(P_T\Vert Q)}.
$$
The Petz channel is trace preserving because the actual reference marginal is faithful $Q$. Contractivity and Pinsker compare its inputs $P_T,P$. The entropy identity then gives
$$
 \|A_T-\bar R_T\|_1\le Cr\sqrt{f_T}\le C\sqrt{r\Delta}.
 \tag{926.11}
$$
If instead $\|P_T-P\|_1>\epsilon$, Pinsker gives $D(P_T\Vert P)\ge\epsilon^2/2$. The trivial trace estimate $\|A_T-\bar R_T\|_1\le2r$ is then bounded by $Cr\sqrt{D(P_T\Vert P)}$, proving (926.11) again. This argument makes no compactness claim for normalized tail states near a rank change. Apply exactly the same close/far argument to the compressed tail, with its own conditional and $\Delta'\le\Delta$.

The pinched main source and return cancel exactly in the decoded comparison because the whole main environment and $M$ are kept. The source cross block cancels exactly by construction. Combining (926.10), (926.11), the two tail Gram bounds and the two main quadratic bounds proves
$$
 E\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
 \qquad(0\le\Delta\le1).
 \tag{926.12}
$$
These arguments include $\Delta'=0$ without dividing by it.

For the absolute comparison use the same rational kept space and (926.7) directly in (926.5): every positive-eigenvalue column error is at most $C\sqrt r/j$, independently of its eigenvalue. Kernel column errors are zero. The common main baseline $S_M$ cancels, hence this is also the column error between the actual main square roots. Summing squared column errors, and only now using the physical weight, gives
$$
 \|G_M-\iota G_M'\|_2
 \le\frac{C\sqrt{nr/s}}j\le\frac{C\sqrt n}j.
 \tag{926.13}
$$
Both main factors have squared norm $c$, and both tail factors have squared norm $r$. Embed the compressed auxiliary columns by the same decoder. Their tail difference has norm at most $2\sqrt r$. Thus the two normalized return factors are purifications at squared distance at most $C(n/j^2+r)$. This proves the return fidelity estimate and the absolute return trace error $C(\sqrt r+\sqrt n/j)$. The source has a success Kraus operator equal to the kept projection $\Pi$, with $\operatorname{Tr}A\Pi\ge c$, proving $\mathsf F(A,\mathcal J(A'))\ge1-r$ and source trace error $O(\sqrt r)$. For bounded $n$ the absolute residual bound follows. No forward-only reference, reverse deletion, or extra polynomial span is required for this estimate.

Set $d=j^{-1}+\sqrt r$. If $d\le1$, use (926.12) when $\Delta\le d$. Its normalized right side is at most $C(d+\sqrt d)\le C\sqrt d$. When $\Delta>d$, the absolute bound gives $E/\sqrt\Delta\le Cd/\sqrt\Delta\le C\sqrt d$. If $d>1$, use (926.12) for $\Delta\le1$ and the absolute bound for $\Delta>1$. Since $1<d\le2$, both give $E/\sqrt\Delta\le C\sqrt d$ after increasing $C$. At $\Delta=0$ the residuals vanish by Petz equality (also by (926.12)), so the undivided assertion holds there. This proves all three residual bounds.

Isometric decoding identifies compressed and decoded trace norms. If the claimed score lower bound has positive numerator, the residual comparison makes $A'-R'$ nonzero. Petz equality then excludes $\Delta'=0$. Dividing by $\sqrt{\Delta'}\le\sqrt\Delta$ gives the score inequality. Choose a fixed $a>0$ with $\sqrt{q+\eta}-a>\sqrt{q+\eta/2}$, then a degree and small $r$ making $C(j^{-1/2}+r^{1/4})<a$, to obtain the strict-score conclusion.

The same construction keeps every source cross span in a finite family. All other spaces depend only on the reference. The budgets and comparisons apply label by label with the same constants. Tensoring the fidelity bounds gives the stated $k$-copy normalized trace bound in the decoded direction. In the opposite direction compression maps each original source exactly to its compressed source. For returns, fidelity monotonicity and the identity of compression after decoding on each compressed return give $\mathsf F(\mathcal C(R),R')\ge\mathsf F(R,\mathcal J(R'))$. Thus the same common channels give the stated comparison in the opposite direction as well.

Finally, every support statement above is on the actual finite-dimensional support. The §909 amplitude and §913 Gibbs estimates hold there, and the root identities and Schur estimates used here are valid for positive semidefinite matrices directly. Exact kernels of $M$ are removed directly by positivity. Accordingly no uniform floor, faithful-main approximation, or compactness passage across a changing joint rank is needed, even at saturation. If $r=0$, positivity removes both reference and source bridges and keeping the main environment is exact. This completes the proof. $\square$

## 追加锚（本行以下为增补区）

## 927. Physical compression with additional reference bridges and controlled source coherence

This section continues §§909, 913 and 921–926 of the manuscript at source revision `0167435fb8dd93cbc20a44742a73ab8fd3662614`. The ordinary amplitude comparison and the Gibbs cross-root estimate are the inputs from §§909 and 913. The rational column construction is the one in §§921 and 926. The additional bridge estimates and the boundary example are derived here. The source coherence condition below is an explicit hypothesis on the original source. Every estimate concerns the actual finite-parameter states and their actual marginals.

**Theorem 927.1 (Three compression classes with controlled source coherence).** Let the retained space be a qubit with orthonormal coordinates $H,L$. Let the environment be $\mathcal E_M\oplus\mathcal E_T$, with $\dim\mathcal E_M=n\ge1$ and arbitrary finite $\dim\mathcal E_T=t$. Thus the original physical joint dimension is $2(n+t)$, and the main and tail joint dimensions are $2n$ and $2t$. Put
$$
 D_s=\operatorname{diag}(1,s),\qquad Q=\frac{D_s}{1+s},\qquad 0<s<1,
$$
and write a reference density operator in environmental block order as
$$
 H=(1+s)B=\begin{pmatrix}M&V^*\\V&N\end{pmatrix}\ge0,
 \qquad H_0=M\oplus N,\qquad c=1-r.
$$
Assume the exact physical marginal identities
$$
 \operatorname{Tr}_{\rm env}M=cD_s,\qquad
 \operatorname{Tr}_{\rm env}N=rD_s,
 \qquad c\ge c_0>0,\qquad 0\le r\le K_0s.
 \tag{927.1}
$$
Retained operators are lifted by the environmental identity. Let $P_{M,\nu},P_{T,\nu}$ denote the physical sector projections, and let $P_\nu=P_{M,\nu}+P_{T,\nu}$. Assume one of the following three reference conditions:

1. $[M,P_{M,L}]=0$, with all four blocks $P_{T,\mu}VP_{M,\nu}$ allowed.
2. $P_{T,H}VP_{M,H}=0$, with arbitrary retained coherence in $M$ and all other three bridge blocks allowed.
3. $M$ has arbitrary retained coherence and all four bridge blocks are allowed, with $D_H=c^{-1}P_{M,H}MP_{M,H}$ satisfying $D_H\ge\mu\operatorname{supp}D_H$ for a fixed $\mu>0$. Here $D_H$ is the normalized high environmental density. Its exact kernel is allowed. The normalized low density $D_L=(cs)^{-1}P_{M,L}MP_{M,L}$ is arbitrary positive semidefinite, with no spectral lower bound.

All blocks may be singular, and $B$ may be saturated. For each of $m\ge1$ sources let $A$ be a density operator with $\operatorname{supp}A\subseteq\operatorname{supp}B$, main and tail masses $c,r$, and retained marginal $P$ in a fixed compact set $\mathcal K$ of faithful qubit densities. The sources may have different $P$ in this set. Write
$$
 A=\begin{pmatrix}A_M&X\\X^*&A_T\end{pmatrix},\qquad
 A^d=A_M\oplus A_T,
$$
and assume, with one fixed finite $L\ge0$,
$$
 \|\sqrt A-\sqrt{A^d}\|_2\le L\sqrt\Delta,
 \qquad
 \Delta=D(A\Vert B)-D(P\Vert Q).
 \tag{927.2}
$$
In particular, every environmentally block diagonal source satisfies (927.2) with $L=0$.

For every integer $j\ge1$ and sufficiently small $s$, there are one environmental CPTP compression $\mathcal C$ and one isometric environmental decoder $\mathcal J$ that work for all $m$ sources. Their compressed environmental dimension $d_j$ and physical joint dimension satisfy
$$
 d_j\le n+4nj+4nm+1,\qquad
 \dim\mathcal H_{\rm compressed}=2d_j\le2n+8nj+8nm+2.
 \tag{927.3}
$$
The reference part of the kept space depends only on $B$ and the chosen splitting. The source part keeps all original cross spans. For $A'=\mathcal C(A)$ and $B'=\mathcal C(B)$ the exact retained marginals are $P,Q$, the exact main and tail masses are $c,r$, and the reference marginal identities (927.1) and the applicable reference condition survive. Define the actual ordinary Petz returns
$$
 R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt B,
 \qquad R'=\mathcal R_{B'}(P),
$$
and the actual compressed loss $\Delta'=D(A'\Vert B')-D(P\Vert Q)$. Then $0\le\Delta'\le\Delta$. With
$$
 E=\|(A-R)-\mathcal J(A'-R')\|_1,
$$
one has
$$
 \begin{aligned}
 E&\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
       &&(0\le\Delta\le1),\\
 E&\le C(j^{-1}+\sqrt r)
       &&(\Delta\ge0),\\
 E&\le C\sqrt{j^{-1}+\sqrt r}\,\sqrt\Delta
   \le C(j^{-1/2}+r^{1/4})\sqrt\Delta
       &&(\Delta\ge0).
 \end{aligned}
 \tag{927.4}
$$
Here $C$ depends only on an upper bound for $n$, on $K_0,c_0,\mathcal K$ and $L$. In the third class $C$ may additionally depend on $\mu$, and the smallness threshold for $s$ may depend on $\mu$. In the first two classes it is independent of every positive reference spectral floor. In all three classes it is independent of $t,m$, the positive low spectrum and the loss. The absolute estimate and the fidelity constants can be chosen independently of $L$. For root fidelity $\mathsf F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$,
$$
 \mathsf F(A,\mathcal J(A'))\ge1-r,\qquad
 \mathsf F(R,\mathcal J(R'))\ge1-C(r+j^{-2}).
 \tag{927.5}
$$
The same-target chart is uniform in all actual states satisfying these hypotheses. There is no source Taylor expansion assumption.

*Proof.* All logarithms are natural, and all roots are positive roots on the actual physical space. Set $\bar B=H_0/(1+s)$ and $\bar\Delta=\Delta(A^d,\bar B)$. Environmental pinching preserves both retained marginals, so $0\le\bar\Delta\le\Delta$. For $r>0$ define
$$
 \rho_M=A_M/c,\quad\rho_T=A_T/r,\quad
 \sigma_M=M/[c(1+s)],\quad\sigma_T=N/[r(1+s)],
$$
and write $P_M,P_T$ for the retained marginals of $\rho_M,\rho_T$. Both reference conditionals have actual marginal $Q$, and $cP_M+rP_T=P$. Direct entropy subtraction gives
$$
 \begin{aligned}
 \bar\Delta&=cf_M+rf_T,\\
 f_\nu&=D(\rho_\nu\Vert\sigma_\nu)
            -\operatorname{Tr}P_\nu(\log P-\log Q)\\
 &=D(\rho_\nu\Vert\sigma_\nu)-D(P_\nu\Vert Q)
       +D(P_\nu\Vert P)\ge0.
 \end{aligned}
 \tag{927.6}
$$
Support of the conditional sources follows by pinching the original support inclusion. Every entropy here is finite on its indicated support.

Put $S=\sqrt H$, $S_0=\sqrt{H_0}$ and $U=S-S_0$. The ordinary amplitude estimate of §909, in its adjoint orientation, gives
$$
 \|\sqrt A-\sqrt P D_s^{-1/2}S\|_2\le C\sqrt\Delta,
 \qquad
 \|\sqrt{A^d}-\sqrt P D_s^{-1/2}S_0\|_2
       \le C\sqrt{\bar\Delta}.
$$
Together with (927.2), the triangle inequality and the bounded inverse of $\sqrt P$ yield
$$
 \|D_s^{-1/2}U\|_2=\|UD_s^{-1/2}\|_2
       \le C_L\sqrt\Delta.
 \tag{927.7}
$$
The equality uses self-adjointness and adjoint invariance of the Hilbert–Schmidt norm. In particular
$$
 \|UP_H\|_2\le C_L\sqrt\Delta,\qquad
 \|UP_L\|_2\le C_L\sqrt{s\Delta}.
$$
This derivation allows every bridge orientation.

The mass-one Gibbs argument of §913 applies to $B$ with retained target $P$. Gibbs variational comparison pays its gap by $\Delta$. Apply the same argument to $\bar B$ and $A^d$. It gives
$$
 \|P_LSP_H\|_2+\|P_LS_0P_H\|_2
       \le C\sqrt{s\Delta}.
 \tag{927.8}
$$
This estimate uses only the actual marginal $Q$ and compact faithfulness of $P$. Its constants are independent of environmental rank and bridge orientation.

For later use put $S_M=\sqrt M$ and
$$
 M_d=c\operatorname{diag}(D_H,sD_L),\qquad
 \widehat D=\operatorname{diag}(D_H,D_L),
$$
where $D_H,D_L$ are positive semidefinite environmental densities of trace one. The main cross block $Z_M=P_{M,H}S_MP_{M,L}$ has Hilbert–Schmidt norm at most $C\sqrt{s\Delta}$ by (927.8). The diagonal blocks of $M$ are the squares of the corresponding diagonal root blocks plus $Z_MZ_M^*$ or $Z_M^*Z_M$. Powers–Størmer therefore bounds each squared diagonal root error by $\|Z_M\|_2^2$. Adding the off-diagonal root blocks and applying the retained weight gives
$$
 \|(S_M-\sqrt{M_d})D_s^{-1/2}\|_2
 =\|D_s^{-1/2}(S_M-\sqrt{M_d})\|_2\le C\sqrt\Delta.
 \tag{927.9}
$$
The main part of the amplitude estimate at $(A^d,\bar B)$ consequently gives
$$
 \|\sqrt{A_M}-\sqrt c\sqrt P\widehat D^{1/2}\|_2
       \le C\sqrt\Delta.
$$
Comparison with its adjoint through the self-adjoint $\sqrt{A_M}$, followed by expansion of the commutator with $P=(\sqrt P)^2$, proves
$$
 \|[\sqrt P,\widehat D^{1/2}]\|_2
       +\|[P,\widehat D^{1/2}]\|_2
       \le C\sqrt{\Delta/c}.
 \tag{927.10}
$$
For the first reference class $M=M_d$, so (927.9) has zero left side. These arguments allow off-diagonal $P$ and singular $D_H,D_L$.

We next prove the bridge estimates needed in the three classes. In the first class use the exact identity
$$
 V=P_T(SU+US_0)E_M.
 \tag{927.11}
$$
It follows from $SU+US_0=H-H_0$. The physical traces give
$$
 \|P_TS\|\le\sqrt{(1+s)r},\qquad
 \|S_MP_{M,L}\|\le\sqrt{cs},\qquad
 \|S_MP_{M,H}\|\le\sqrt c.
$$
Since $S_M$ preserves both retained sectors, (927.7) and (927.11) give
$$
 \|VP_{M,L}\|_2\le C_L(\sqrt{rs}+s)\sqrt\Delta
       \le C_Ls\sqrt\Delta,
 \qquad
 \|VP_{M,H}\|_2\le C_L\sqrt\Delta.
 \tag{927.12}
$$
Choose an eigenbasis of $M$ within its retained sectors. If $e$ is a unit eigenvector in sector $\nu$ with eigenvalue $\lambda=c s_\nu d>0$, where $s_H=1,s_L=s$, define
$$
 w(e)=\|\widehat D^{1/2}D_s^{-1/2}e\|=\sqrt{d/s_\nu}.
$$
The exact cancellation and (927.12) yield
$$
 \frac{w(e)\|Ve\|}{\sqrt\lambda}
       =\frac{\|Ve\|}{\sqrt c\,s_\nu}
       \le C_L\sqrt\Delta.
 \tag{927.13}
$$

For the second class write
$$
 V_g=P_{T,L}VP_{M,H},\qquad
 V_f=P_{T,H}VP_{M,L},\qquad
 V_{LL}=P_{T,L}VP_{M,L}.
$$
Squaring $S$ and using (927.8), the total low trace $s$ and the high tail trace $r$ give
$$
 \|V_f\|_2\le C(\sqrt s+\sqrt r)\sqrt{s\Delta}
       \le Cs\sqrt\Delta,
 \qquad \|V_g\|_2\le C\sqrt{s\Delta}.
 \tag{927.14}
$$
For the additional low-to-low bridge use the retained blocks of the roots, denoted by $S_{\mu\nu}=P_\mu SP_\nu$ and similarly for $S_0,U$. Since $(S_0)_{LL}$ is environmentally block diagonal,
$$
 \begin{aligned}
 V_{LL}
 &=P_{T,L}S_{LH}S_{HL}P_{M,L}
   +P_{T,L}\big(S_{LL}^2-(S_0)_{LL}^2\big)P_{M,L},\\
 S_{LL}^2-(S_0)_{LL}^2
 &=S_{LL}U_{LL}+U_{LL}(S_0)_{LL}.
 \end{aligned}
$$
The first term costs $Cs\Delta$ in Hilbert–Schmidt norm by (927.8). Both diagonal root factors in the second term have operator norm at most $\sqrt s$. Equation (927.7) bounds $\|U_{LL}\|_2$ by $C_L\sqrt{s\Delta}$. Therefore
$$
 \|V_{LL}\|_2\le C_Ls(\sqrt\Delta+\Delta)
       \le C_Ls\sqrt\Delta\qquad(\Delta\le1).
 \tag{927.15}
$$
This estimate keeps the full physical low scale even when $s$ is much smaller than $\Delta$.

Let now $Me=\lambda e$ with $\lambda>0$, $\|e\|=1$, and write $e=e_H+e_L$, $a=\|e_H\|$, $b=\|e_L\|$. The diagonal blocks of $M$ give
$$
 w(e)\le c^{-1/2}\big(\|S_Me_H\|+s^{-1}\|S_Me_L\|\big).
$$
The two retained block equations for $S_Me=\sqrt\lambda e$ and the bound on $Z_M$ imply
$$
 w(e)\le C\left[\sqrt\lambda(a+b/s)+\sqrt{\Delta/s}\right].
 \tag{927.16}
$$
Positivity of $H$ gives the Schur estimate directly on this column,
$$
 \|Ve\|\le\sqrt{\lambda\|N\|},\qquad
 \|N\|\le(1+s)r.
 \tag{927.17}
$$
For example positivity bounds $|\langle y,Ve\rangle|^2$ by $\lambda\langle y,Ny\rangle$ for each unit tail vector $y$. Thus the last term of (927.16), multiplied by $\|Ve\|/\sqrt\lambda$, costs $C\sqrt\Delta$.

There is no high-to-high bridge in this class, so $Ve=V_ge_H+(V_f+V_{LL})e_L$. Equations (927.14)–(927.15) pay every product involving $V_f+V_{LL}$ by $C_L\sqrt\Delta$ when $\Delta\le1$. They also pay $a\|V_ge_H\|$. For the remaining product use the local identity
$$
 V_ge_H=P_{T,L}(S_{LH}S_{HH}+S_{LL}S_{LH})e_H.
$$
The main principal block identity $H_{MM}=M$ gives $\|Se_H\|=\|S_Me_H\|$. Consequently
$$
 \|V_ge_H\|
 \le C\sqrt{s\Delta}
       \big(\sqrt\lambda a+\sqrt{s\Delta}+\sqrt s\,a\big).
 \tag{927.18}
$$
The physical main low trace also gives $\sqrt\lambda b=\|P_{M,L}S_Me\|\le\sqrt{cs}$. Multiplication of (927.18) by $b/s$ bounds its three terms by $C\sqrt\Delta$, $C\Delta$ and $C\sqrt\Delta$. For $\Delta\le1$ this proves (927.13) in the second class as well. These are per-column estimates with spectral and main-rank independent constants. Summing the main columns introduces dependence on $n$.

For the third class retain (927.14)–(927.18) for $V_f,V_g,V_{LL}$ and add $V_{HH}=P_{T,H}VP_{M,H}$. Write $A_H=M_{HH}=cD_H$, $B_L=M_{LL}=csD_L$ and $K=M_{HL}$. Positivity makes $K^*$ and every reference bridge vanish on $\ker A_H$. Every positive-eigenvalue eigenvector $e$ of $M$ therefore has $e_H$ in $\operatorname{supp}A_H$. On this support $A_H\ge c\mu$, while $\|B_L\|\le cs$. Squaring $S_M$ and using (927.8) gives
$$
 \|K\|\le C\sqrt{s\Delta}.
$$
Take $s\le\mu/4$. If $\lambda\ge c\mu/2$, the low eigenvector equation $(\lambda I-B_L)e_L=K^*e_H$ gives $b\le C_\mu\sqrt{s\Delta}\,a$. If $\lambda<c\mu/2$, the high equation $(A_H-\lambda I)e_H=-Ke_L$ on $\operatorname{supp}A_H$ gives $a\le C_\mu\sqrt{s\Delta}\,b$. Thus in either case
$$
 ab\le C_\mu\sqrt{s\Delta}.
 \tag{927.18a}
$$
Joint positivity gives $\|V_{HH}\|\le\sqrt{\|M\|\|N\|}\le C\sqrt r\le C\sqrt s$. Consequently the additional mixed product in (927.16) satisfies
$$
 \frac bs\|V_{HH}e_H\|
 \le C\frac{ab}{\sqrt s}\le C_\mu\sqrt\Delta.
 \tag{927.18b}
$$
The other new product is controlled by the full high-column bound $\|VP_{M,H}\|_2\le C_L\sqrt\Delta$. To verify this bound for coherent $M$, apply (927.11). Its first term is bounded by $\sqrt{(1+s)r}\,\|UP_{M,H}\|_2$. In its second term split $S_MP_{M,H}$ into high and low components and apply (927.7). The root components have operator norm at most $\sqrt c$ and $\sqrt{cs}$, respectively, by the physical traces. This proves the asserted high-column bound. It pays $a\|V_{HH}e_H\|$. The additive remainder in (927.16) uses the full Schur bound (927.17). All products involving $V_f,V_{LL}$ retain their (927.14)–(927.15) budgets, and the $V_g$ product retains the local estimate (927.18). Hence (927.13) holds in the third class with $C_{L,\mu}$ for $\Delta\le1$. No inverse is taken on an exact kernel, and no bound on the positive spectrum of $D_L$ enters this argument.

We construct the maps explicitly. For every unit positive-eigenvalue eigenvector $e_i$ of $M$, let $\lambda_i>0$ be its eigenvalue and let $v_i=Ve_i$ be embedded in the full joint space as a tail vector. Keep both environmental components of the tail projections of
$$
 \left(\frac{\lambda_i}{\lambda_i+H}\right)^b v_i,
 \qquad 0\le b\le j-1.
 \tag{927.19}
$$
There are at most $2n$ eigenvectors, so these directions cost at most $4nj$ tail environmental dimensions. Positivity implies $Ve=0$ for $e\in\ker M$, and then $He=0$ for its main embedding. Kernel root columns vanish exactly.

Keep the whole main environment. For each source keep both environmental components of $\operatorname{ran}X^*$, adding at most $4n$ environmental directions per source. Let $\Pi$ be the resulting environmental projection. On environmental matrices the compressor is
$$
 T\longmapsto\Pi T\Pi+\operatorname{Tr}((I-\Pi)T)\,|*\rangle\langle*|.
 \tag{927.20}
$$
The flag is orthogonal to the kept space and belongs to the compressed tail. Omit it when the complement is zero. Decode the kept space by its inclusion and map the flag to any unit vector in the discarded environment. This is an environmental isometry. Formula (927.20) proves complete positivity and trace preservation. The entire source main block and the original cross block $X$ survive decoding exactly. Both actual retained marginals and sector masses are preserved. The compressed main reference is $M$, and each compressed bridge is the corresponding projection of $V$ with an uncoupled flag. Thus each applicable reference condition is preserved, including the unchanged $D_H$ and its support bound in the third class. Support is preserved by applying the positive map to $A\le uB$ for a finite $u$, which exists on the finite-dimensional reference support. Data processing gives $0\le\Delta'\le\Delta$.

The coherence budget needed for the compressed chart is proved in Lemma 927.2 below. Its right side is $L\sqrt\Delta$ using the original loss. Accordingly (927.7)–(927.18b) hold in the compressed chart with upper bounds expressed in the original $\Delta$. The pinched and Gibbs losses there are at most $\Delta'\le\Delta$. This supplies every compressed estimate used next.

Write $\iota$ for the decoded joint inclusion. The equations $(\lambda_i+H)y=\lambda_i x$ show successively that all columns (927.19) lift exactly from the compressed reference. Their main components are kept, their tail components were included, and the flag component is zero. The compressed equations have unique solutions since $\lambda_i+H'>0$. For each positive main eigenvalue the exact root identity is
$$
 (\sqrt H-\sqrt{\lambda_i})e_i
       =(\sqrt H+\sqrt{\lambda_i})^{-1}v_i.
$$
The function
$$
 \frac{\sqrt\lambda}{\sqrt\lambda+\sqrt x}
 =\varphi\!\left(\frac\lambda{\lambda+x}\right),\qquad
 \varphi(z)=\frac{\sqrt z}{\sqrt z+\sqrt{1-z}}
$$
has degree-$(j-1)$ polynomial approximants of uniform error $C/j$ on $[0,1]$. Indeed $z=(1+\cos\theta)/2$ turns it into $\cos(\theta/2)/(\cos(\theta/2)+\sin(\theta/2))$ on $[0,\pi]$. Two integrations by parts give cosine coefficients $O(k^{-2})$, since the second derivative is bounded and the endpoint first derivatives are finite. The cosine truncation is a polynomial in $z$, and its tail is $O(1/j)$. Exact matching of (927.19) consequently yields, with $U_M=UE_M$ and its compressed counterpart,
$$
 \|(U_M-\iota U_M')e_i\|
       \le\frac{C\|Ve_i\|}{j\sqrt{\lambda_i}}.
 \tag{927.21}
$$
This holds at every positive eigenvalue, however small. Kernel columns agree exactly.

We now compare the full residuals. Put
$$
 G=SD_s^{-1/2}\sqrt P,\qquad
 \bar G=S_0D_s^{-1/2}\sqrt P,
$$
so that $R=GG^*$ and $\bar R=\bar G\bar G^*$. Equation (927.7) gives $\|G-\bar G\|_2\le C_L\sqrt\Delta$. The main input factors each have squared norm $c$, and the tail input factors each have squared norm $r$. For instance cyclicity and (927.1) give
$$
 \|GP_T\|_2^2
 =\operatorname{Tr}\big(PD_s^{-1/2}ND_s^{-1/2}\big)=r.
$$
Thus the tail Gram increment costs $C_L\sqrt{r\Delta}$, and the quadratic main increment costs $C_L\Delta$.

Before adding its adjoint the main linear term is
$$
 \mathcal L=U_M D_s^{-1/2}P D_s^{-1/2}S_ME_M^*.
$$
Using (927.9) to replace the left-normalized $S_M$, and (927.10) to commute $P$, costs $C_L\Delta$ by Schatten Hölder. The resulting term is
$$
 \mathcal L_0=\sqrt c\,U_M D_s^{-1/2}\widehat D^{1/2}PE_M^*.
$$
Both replacements in the compressed chart cost $C_L\Delta$ as well. In an eigenbasis of $M$ the row belonging to $e_i$ in $D_s^{-1/2}\widehat D^{1/2}P$ has norm at most $w(e_i)$, because $\|P\|\le1$. Apply (927.13) and (927.21) and sum at most $2n$ rank-one trace norms. This gives
$$
 \|\mathcal L_0-\mathcal J(\mathcal L_0')\|_1
       \le\frac{C_{n,L}}j\sqrt\Delta\qquad(\Delta\le1).
 \tag{927.22}
$$

For completeness the pinched tail residual is paid directly by (927.6). Fix $\epsilon>0$ such that all qubit densities within trace distance $\epsilon$ in trace norm of $\mathcal K$ form a compact faithful neighborhood. If $\|P_T-P\|_1\le\epsilon$, apply the §909 amplitude bound at $(\rho_T,\sigma_T)$ with actual retained input $P_T$. Its trace residual is at most a constant times the square root of that conditional data processing loss. Contractivity of the trace-preserving Petz channel and Pinsker pay the input change $P_T\mapsto P$ by $C\sqrt{D(P_T\Vert P)}$. Multiplication by $r$ gives
$$
 \|A_T-\bar R_T\|_1\le Cr\sqrt{f_T}\le C\sqrt{r\Delta}.
 \tag{927.23}
$$
If $\|P_T-P\|_1>\epsilon$, Pinsker gives $D(P_T\Vert P)\ge\epsilon^2/2$, and the trivial trace bound $2r$ proves the same inequality. This covers singular conditional source marginals. The compressed tail satisfies the identical bound with $\Delta'\le\Delta$.

The pinched main residual cancels exactly after decoding, because the full main environment and $M$ are kept. The original source cross block cancels exactly by the kept cross spans. Adding (927.22)–(927.23), their compressed versions, the tail Gram bounds and the main quadratic bounds proves the first estimate in (927.4).

The same kept space gives an absolute comparison for every loss. Equations (927.17) and (927.21) bound each main root column error by $C\sqrt r/j$. After summing squared column errors and applying the actual physical weight,
$$
 \|G_M-\iota G_M'\|_2
       \le\frac{C\sqrt{nr/s}}j\le\frac{C\sqrt n}j.
 \tag{927.24}
$$
The common $S_M$ baseline cancels. Embed the compressed auxiliary columns by the decoder too. The two tail factors have norm $\sqrt r$, so their difference is at most $2\sqrt r$. The resulting normalized purifications of $R$ and $\mathcal J(R')$ have squared distance at most $C(n/j^2+r)$. This proves the return fidelity in (927.5) and an absolute return trace error $C(\sqrt r+\sqrt n/j)$. The kept-projection success Kraus operator gives source root fidelity at least $\operatorname{Tr}A\Pi\ge c$, hence source trace error at most $2\sqrt{1-c^2}\le C\sqrt r$. This proves the absolute residual estimate. This paragraph uses positivity, rational matching and physical traces, so its constants are independent of $L$.

Set $\delta_j=j^{-1}+\sqrt r$. For $\delta_j\le1$ use the small-loss bound when $\Delta\le\delta_j$, and the absolute bound when $\Delta>\delta_j$. Both give $E\le C\sqrt{\delta_j}\sqrt\Delta$. For $1<\delta_j\le2$ split instead at $\Delta=1$ and enlarge $C$. At zero loss the ordinary Petz equality theorem gives zero residuals, also following from the undivided small-loss bound. If $r=0$, positivity removes the reference and source tails and bridges, and keeping the main environment is exact. All root, Schur and rational identities above hold directly for semidefinite references. The entropy and amplitude inputs are the supported versions of §§909 and 913. This proves the theorem. $\square$

**Lemma 927.2 (Transport of the original source coherence budget).** For the compressor in Theorem 927.1, environmental pinching commutes with compression. With $(A')^d=\mathcal C(A^d)$ one has
$$
 \|\sqrt{A'}-\sqrt{(A')^d}\|_2
       \le\|\sqrt A-\sqrt{A^d}\|_2
       \le L\sqrt\Delta.
 \tag{927.25}
$$
In particular environmentally block diagonal sources remain environmentally block diagonal.

*Proof.* The kept projection contains the whole main environment and splits as main plus kept tail. The erasure flag belongs to the tail. Formula (927.20) therefore commutes with main-tail pinching. For positive matrices $a,b$ the affinity $\operatorname{Tr}\sqrt a\sqrt b$ is monotone increasing under CPTP maps. One proof uses Lieb's joint concavity of this affinity, isometric invariance and a Stinespring dilation. For a partial trace over a $d$-dimensional auxiliary space, finite unitary twirling gives $(\operatorname{Tr}_{\rm aux}a)\otimes I/d$ and the analogous expression for $b$. Joint concavity and simultaneous unitary invariance show that their affinity is at least the original one. Tensoring with $I/d$ leaves affinity unchanged. This proves the partial-trace assertion and hence the CPTP assertion. This is the $\alpha=1/2$ Petz affinity data processing statement.

Since
$$
 \|\sqrt a-\sqrt b\|_2^2
 =\operatorname{Tr}a+\operatorname{Tr}b
       -2\operatorname{Tr}\sqrt a\sqrt b,
$$
trace preservation proves (927.25). The argument uses affinity between the actual pair $A,A^d$. It supplies a bound by the original $\Delta$. A bound by $L\sqrt{\Delta'}$ is an additional claim requiring additional hypotheses. The proof of Theorem 927.1 uses (927.25) throughout. $\square$

**Corollary 927.3 (Strict scores and common finite-copy experiments).** Under Theorem 927.1, whenever $\Delta>0$ and
$$
 \frac{\|A-R\|_1}{\sqrt\Delta}
       >C(j^{-1/2}+r^{1/4}),
$$
one has $\Delta'>0$ and
$$
 \frac{\|A'-R'\|_1}{\sqrt{\Delta'}}
 \ge\frac{\|A-R\|_1}{\sqrt\Delta}
       -C(j^{-1/2}+r^{1/4}).
 \tag{927.26}
$$
For every fixed $q_0\ge0$ and $\varepsilon>0$, a squared score at least $q_0+\varepsilon$ transfers to a squared score strictly above $q_0+\varepsilon/2$ in dimension (927.3), by first fixing $j$ and then taking $r,s$ small. For every integer $k\ge1$, the source and actual-return experiments, separately or together as labels, admit the same channels in both directions with normalized trace error at most
$$
 \sqrt{1-\big(1-C(r+j^{-2})\big)_+^{2k}}.
 \tag{927.27}
$$
The maps are the tensor powers of the single-copy maps, and normalized trace error means one half of the trace norm.

*Proof.* Isometric decoding preserves the compressed trace norm. The residual comparison makes $A'-R'$ nonzero under the strict hypothesis. Petz equality excludes $\Delta'=0$, and $\sqrt{\Delta'}\le\sqrt\Delta$ proves (927.26). Choose a fixed $a>0$ with $\sqrt{q_0+\varepsilon}-a>\sqrt{q_0+\varepsilon/2}$, then choose $j,r$ making the subtracted error smaller than $a$. The physical dimension bound is independent of $s,t$ and the spectral floors. The third-class error constants may depend on $\mu$.

Tensoring (927.5) and applying the root-fidelity trace bound gives (927.27) in the decoded direction. In the compressed direction sources are mapped exactly. Every compressed reference and source is block diagonal between the kept space and the erasure flag. Its square root and its ordinary return have this same structure. Compression after decoding fixes these compressed returns. Fidelity monotonicity therefore gives $\mathsf F(\mathcal C(R),R')\ge\mathsf F(R,\mathcal J(R'))$, proving the same bound in this direction. All maps are common to the labels. $\square$

**Proposition 927.4 (Exact failure of the individual weighted-column extension).** There is a faithful family with an environmentally block diagonal source satisfying (927.1)–(927.2) with $L=0$, main environmental dimension two, and tail environmental dimension one, for which a coherent main block and a high-to-high bridge make the individual estimate (926.9) fail uniformly. Its original physical dimension is six, and its resonant reference block has dimension three.

*Proof.* Fix $d,p\in(0,1)$ and $\zeta\in(0,1)$, for example $\zeta=1/2$. Choose
$$
 0<s<\min\{1,1/d,\sqrt{1-\zeta^2}\},\qquad
 c=\frac1{1+sd},\qquad r=csd,\qquad\eta=s.
$$
Use main environmental vectors $u_0,u_1$ and a tail vector $u_t$. On the main retained diagonal put
$$
 D_H=\operatorname{diag}(sd,1-sd),\qquad
 D_L=\operatorname{diag}(1-d,d),\qquad
 M_d=c\operatorname{diag}(D_H,sD_L),
$$
and put $N=rD_s$. Define the physical coordinate vectors
$$
 e_H=|H\rangle\otimes u_0,\quad
 e_L=|L\rangle\otimes u_1,\quad
 e_t=|H\rangle\otimes u_t,
$$
and add two real Hermitian edges by setting
$$
 H=M_d\oplus N
       +r\eta(|e_H\rangle\langle e_L|+|e_L\rangle\langle e_H|)
       +r\zeta(|e_H\rangle\langle e_t|+|e_t\rangle\langle e_H|).
 \tag{927.28}
$$
The three indicated diagonal entries all equal $r$. In the ordered resonant block $(e_H,e_L,e_t)$,
$$
 H_{\rm res}=r(I+W),\qquad
 W=\begin{pmatrix}0&\eta&\zeta\\\eta&0&0\\\zeta&0&0\end{pmatrix},
 \qquad q^2=\eta^2+\zeta^2<1.
 \tag{927.29}
$$
The eigenvalues of $W$ are $0,\pm q$. The remaining three diagonal entries of $H$ are $c(1-sd)$ on $|H\rangle u_1$, $cs(1-d)$ on $|L\rangle u_0$, and $rs$ on $|L\rangle u_t$, all positive. Thus $H$ and $B=H/(1+s)$ are faithful. The trace of $H$ is $1+s$.

Both off-diagonal edges join different environmental vectors. Their environmental traces vanish. The first edge lies within the main environment and the second joins main to tail. Consequently the exact retained main and tail marginals are $cD_s,rD_s$, and the actual retained reference is $Q$. Also $c=1-r$, $r/s=cd\le d$, and $c\to1$. The main block is retained coherent for every $s>0$. The bridge $V$ has a nonzero high-to-high entry $r\zeta$. This locates the family outside the first two reference classes of Theorem 927.1. Its normalized high eigenvalue $sd$ tends to zero, so it also falls outside the third class for every fixed $\mu>0$ as $s\to0$.

Let $H_{\rm diag}=M_d\oplus N$ be the full coordinate diagonal and put
$$
 P=\operatorname{diag}(p,1-p),\qquad
 A=(\sqrt P D_s^{-1/2})H_{\rm diag}(D_s^{-1/2}\sqrt P).
 \tag{927.30}
$$
The retained marginal of $H_{\rm diag}$ is $D_s$, so $A$ is a density with actual retained marginal $P$. Its main and tail marginals are $cP,rP$, hence its environmental masses are exactly $c,r$. It is diagonal, faithful and supported on $B$. Thus $A=A^d$ and (927.2) holds with $L=0$. The fixed $P$ belongs to a compact faithful set. In the resonant block the three source diagonal entries are
$$
 pr,\qquad (1-p)r/s,\qquad pr.
$$
There are no source asymptotic assumptions in this construction.

The coordinate diagonal reference has zero loss for this source, since $A_{ii}/(H_{\rm diag})_{ii}$ equals $p$ or $(1-p)/s$ according to the retained sector. More explicitly,
$$
 D(A\Vert H_{\rm diag}/(1+s))=D(P\Vert Q).
$$
The diagonal and actual references differ only on the resonant block, where $H_{\rm diag}=rI$. Therefore the actual loss is exactly
$$
 \Delta=-\operatorname{Tr}A_{\rm res}\log(I+W).
$$
Functional calculus on the three eigenvalues gives
$$
 \log(I+W)
 =\frac{\operatorname{atanh}q}{q}W
       +\frac{\log(1-q^2)}{2q^2}W^2.
$$
The source is diagonal and $W$ has zero diagonal, while $\operatorname{diag}W^2=(q^2,\eta^2,\zeta^2)$. Hence
$$
 \Delta
 =r\,\frac{-\log(1-q^2)}{2q^2}
       \left[p(q^2+\zeta^2)+(1-p)\frac{\eta^2}{s}\right].
 \tag{927.31}
$$
In particular
$$
 \frac\Delta s\longrightarrow
       dp[-\log(1-\zeta^2)]>0.
 \tag{927.32}
$$
This verifies positive actual loss and $\Delta=\Theta(s)$.

The main block has the orthonormal eigenvectors and eigenvalues
$$
 e_\pm=\frac{e_H\pm e_L}{\sqrt2},\qquad
 \lambda_\pm=r(1\pm s)>0.
$$
With the exact weight used in (926.9),
$$
 \widehat D=\operatorname{diag}(D_H,D_L),\qquad
 w(e_\pm)^2=\frac{sd+d/s}{2},\qquad
 \|Ve_\pm\|=\frac{r\zeta}{\sqrt2}.
$$
Thus the physically normalized weighted numerator is exactly
$$
 \sqrt c\,\frac{w(e_\pm)\|Ve_\pm\|}{\sqrt{\lambda_\pm}}
       =\frac{\zeta cd}{2}
          \sqrt{\frac{1+s^2}{1\pm s}}
       \longrightarrow\frac{\zeta d}{2}>0.
 \tag{927.33}
$$
Its ratio to $\sqrt\Delta$ diverges as $s^{-1/2}$. Since $c$ stays bounded away from zero, the numerator without $\sqrt c$ has the same positive limit. There is therefore no uniform constant in an extension of (926.9) to arbitrary coherent main blocks with arbitrary high-to-high bridges, even at fixed main rank two, fixed faithful retained $P$, and zero source coherence.

The failure scope is the individual weighted-column estimate and the proof strategy that uses it for each main eigenvector. This family has environmental dimension three. The identity environmental channel and decoder give exact compression at dimension three and physical joint dimension six, preserve the actual returns, and have zero residual-comparison error for every $s$. A general compression obstruction would require a separate argument involving growing environmental dimension or a restriction on allowable channels. The arbitrary-bridge problem with coherent $M$ and arbitrarily small positive high spectrum remains open. The third class supplies the direct-method conclusion under a positive high support bound. $\square$

## 追加锚（本行以下为增补区）
## 928. An unbounded-main-rank obstruction for isometric environmental decoding

Use the actual ordinary-Petz chart of §§918–926 of Continuation XII at Theory revision `0167435fb8dd93cbc20a44742a73ab8fd3662614`. The retained system is a qubit. All logarithms are natural and every norm below is unnormalized. An output dimension bound counts the entire compressed environment, including classical flags. Every environmental map is lifted by the retained identity.

**Proposition 928.1 (Spectator amplification and the decoder rank requirement).** Let $(A_0,B_0)$ be any actual finite physical pair in that chart, with retained marginals $P,Q$, finite loss
$$
 \Delta_0=D(A_0\Vert B_0)-D(P\Vert Q)>0,
 \qquad R_0=\sqrt{B_0}(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt{B_0},
 \qquad K_0=A_0-R_0,
$$
and $e_0=\|K_0\|_1>0$. For $d\ge1$ tensor both states with the common environmental spectator $\tau_d=I_d/d$, and denote the resulting pair by $(A_d,B_d)$. Then
$$
 \Delta_d=\Delta_0,\qquad R_d=R_0\otimes\tau_d,
 \qquad K_d=K_0\otimes\tau_d,\qquad \|K_d\|_1=e_0.
 \tag{928.1}
$$
The retained marginals, $r,s$, sector masses, bridge orientations and support relations remain those of the seed. Each joint main rank is multiplied by $d$.

Let $\mathcal C$ be any environmental CPTP compressor with output dimension $\ell\le k$. Recompute the actual ordinary-Petz return $R'$ from $B'=\mathcal C(B_d)$ and its retained marginal $Q$, and put $K'=\mathcal C(A_d)-R'$. For any isometry $V$ from this output environment to the original environment, put $\mathcal J(Z)=VZV^*$ and $D=\mathcal J(K')$. The decoded operator is supported by the retained-lifted projection $P_V=I_2\otimes VV^*$, of rank $2\ell\le2k$. In particular $\operatorname{rank}D\le2k$. Uniformly over these maps,
$$
 \begin{aligned}
 \|K_d-D\|_1
 &\ge \sum_{j>2k}\sigma_j(K_d)\\
 &\ge \left(e_0-\frac{2k}{d}\|K_0\|_{\mathrm{op}}\right)_+ .
 \end{aligned}
 \tag{928.2}
$$
Here $\sigma_j$ are the decreasing singular values, padded by zeros. The first bound is sharp over all matrices of rank at most $2k$. Attainment within decoded physical residuals is a separate constraint.

Consequently, a decoded error at most $a\sqrt{\Delta_0}$ with $0\le a<e_0/\sqrt{\Delta_0}$ requires
$$
 k\ge \frac{d\big(e_0-a\sqrt{\Delta_0}\big)}{2\|K_0\|_{\mathrm{op}}}.
 \tag{928.3}
$$
For relative error at most $b e_0$ with fixed $b<1$, this is $k\ge d(1-b)e_0/(2\|K_0\|_{\mathrm{op}})$. These are linear requirements in $d$ for each fixed seed. They impose no hypothesis on $\Delta'$ beyond its being the actual compressed loss. They apply also when $\Delta'=0$.

The same amplified pair has an environmental CPTP compressor and an environmental CPTP decoder of output dimension independent of $d$ that preserve the score and reconstruct the actual residual exactly. They are spectator marginalization $\mathcal C_0=\operatorname{Tr}_{\mathbb C^d}$ and $\mathcal T_d(Z)=Z\otimes\tau_d$. The latter is nonisometric for $d>1$.

*Proof.* The original main-tail splitting lifts to $(E_M\otimes\mathbb C^d)\oplus(E_T\otimes\mathbb C^d)$. Its physical blocks are $M_0\otimes\tau_d$, $N_0\otimes\tau_d$ and $V_0\otimes\tau_d$. Taking their environmental traces proves the same physical marginal identities and masses. The bridges still have their original retained endpoints. The support projection of each state is its original support projection tensored with $I_d$, so support inclusion and any exact kernels lift directly. Positive main ranks multiply by $d$.

Relative entropy is additive under a common tensor density, giving $D(A_d\Vert B_d)=D(A_0\Vert B_0)$. Both retained marginals are unchanged. The actual positive square root is $\sqrt{B_d}=\sqrt{B_0}\otimes I_d/\sqrt d$. Substitution in the ordinary-Petz formula proves (928.1). The singular values of $K_d$ are those of $K_0$ divided by $d$, each repeated $d$ times. Thus $\|K_d\|_{\mathrm{op}}=\|K_0\|_{\mathrm{op}}/d$.

Environmental trace preservation gives the exact retained marginals $P,Q$ after any $\mathcal C$. Finite seed support implies $A_d\le t B_d$ for some finite $t$, hence $A'\le t B'$ and the compressed loss is finite. Data processing gives $0\le\Delta'\le\Delta_0$. The actual $K'$ acts on a joint space of dimension $2\ell$. Its isometric image satisfies $P_VDP_V=D$.

Let $\Pi$ be the orthogonal projection onto $\operatorname{ran}D$. Then $\Pi\le P_V$, $\operatorname{rank}\Pi\le2k$ and $(I-\Pi)D=0$. The trace norm ideal property and the triangle inequality give
$$
 \begin{aligned}
 \|K_d-D\|_1
 &\ge\|(I-\Pi)K_d\|_1\\
 &\ge\|K_d\|_1-\|\Pi K_d\|_1\\
 &\ge e_0-2k\|K_0\|_{\mathrm{op}}/d.
 \end{aligned}
 \tag{928.4}
$$
For the stronger bound, the Ky Fan variational principle gives $\|\Pi K_d\|_1\le\sum_{j\le2k}\sigma_j(K_d)$. Combining this with the same two inequalities yields the first line of (928.2). Truncating a singular value decomposition at $2k$ attains that tail sum among arbitrary rank-at-most-$2k$ matrices. Equation (928.3) follows directly. If $\Delta'=0$, Petz equality gives $K'=0$ and the decoded error is exactly $e_0$.

Finally $\mathcal C_0(A_d)=A_0$ and $\mathcal C_0(B_d)=B_0$. Its actual compressed return is exactly $R_0$, so its loss and score equal the amplified loss and score. The decoder $\mathcal T_d$ reconstructs $A_d,B_d,R_d,K_d$ exactly. It is CPTP, for example with Kraus maps $W_jx=x\otimes|j\rangle/\sqrt d$ for $1\le j\le d$. It sends a pure input state to a rank-$d$ state for $d>1$. This proves its nonisometric character and completes the proof. $\square$

An unconditional witness lies in the same small-$r,s$, bounded-$r/s$ chart. Fix $t\in(0,1)$ and, for every sufficiently small $r=s>0$, put
$$
 c=1-r,\qquad P=I_2/2,\qquad Q=\operatorname{diag}(1,s)/(1+s).
$$
Use two main environment flags and one tail flag. In the order $(H,0),(H,1),(L,0),(L,1)$ put
$$
 \rho_t=\frac14\operatorname{diag}(1+t,1-t,1-t,1+t),
 \qquad
 B_0=c(Q\otimes I_2/2)\oplus rQ,
 \qquad A_0=c\rho_t\oplus rP.
 \tag{928.5}
$$
Both marginals of $\rho_t$ are $I_2/2$. Hence $\operatorname{Tr}_E A_0=P$ and $\operatorname{Tr}_E B_0=Q$, with the required common main and tail masses. In physical unnormalized coordinates the main block is $M=c\operatorname{diag}(I_2/2,sI_2/2)$, so both main reference conditionals are exactly $I_2/2$. The tail is $N=r\operatorname{diag}(1,s)$ and both bridges vanish. All joint states have full support. The retained source stays in the fixed compact faithful singleton $\{I_2/2\}$ throughout $s\to0$.

The actual return and loss are
$$
 \begin{aligned}
 R_0&=c(P\otimes I_2/2)\oplus rP,\\
 \Delta_0&=c h(t)>0,\qquad
 h(t)=\frac{1+t}{2}\log(1+t)+\frac{1-t}{2}\log(1-t),\\
 K_0&=\frac{ct}{4}\operatorname{diag}(1,-1,-1,1)\oplus0_2,\\
 e_0&=ct,\qquad \|K_0\|_{\mathrm{op}}=ct/4.
 \end{aligned}
 \tag{928.6}
$$
Indeed the product reference has return $P$ tensored with its environmental density. Direct-sum entropy cancels the common sector masses. The main contribution obeys $D(\rho_t\Vert Q\otimes I_2/2)-D(P\Vert Q)=D(\rho_t\Vert P\otimes I_2/2)=h(t)$, and the matched tail contributes zero loss. These observations prove every identity in (928.6).

After amplification the joint main reference rank is $4d$, and $K_d$ has exactly $4d$ nonzero singular values, all equal to $ct/(4d)$. Thus (928.2) specializes to
$$
 \|K_d-D\|_1\ge ct\left(1-\frac{k}{2d}\right)_+ .
 \tag{928.7}
$$

**Sharp physical attainment.** For every even integer $2\le k\le2d$, the minimum decoded actual-residual error over environmental CPTP compressors of output dimension at most $k$ and isometric environmental decoders is exactly
$$
 \inf_{\mathcal C,V}\|K_d-(I_2\otimes V)K'(I_2\otimes V^*)\|_1
 =ct\left(1-\frac{k}{2d}\right).
 \tag{928.8}
$$
To attain it, label the main environmental coordinates by $(a,j)$, with $a\in\{0,1\}$ and $1\le j\le d$, and the tail coordinates by $(T,j)$. Retain a set $S$ containing exactly $k/2$ coordinates of each main flag $a$. Choose one $u_*\in S$. The classical environmental channel measures in this basis, sends each $u\in S$ to its own output coordinate, and sends every erased coordinate to $u_*$. Its Kraus operators are $|f(u)\rangle\langle u|$, where $f(u)=u$ on $S$ and $f(u)=u_*$ otherwise; their adjoint products sum to the environmental identity. Decode by the isometry $V|u\rangle=|u\rangle$ into the selected original coordinates.

Put $\alpha=ct/(4d)$ and $Z=\operatorname{diag}(1,-1)$. The residual on each coordinate $(0,j)$ is $\alpha Z$, on each $(1,j)$ it is $-\alpha Z$, and on each tail coordinate it is zero. At an output coordinate $u$, the contribution of erased residuals is therefore
$$
 \alpha Z\bigl(n_0(u)-n_1(u)\bigr)=0,
$$
where $n_a(u)$ counts erased main coordinates of flag $a$ sent to $u$. At $u_*$ both counts equal $d-k/2$; at every other retained coordinate both counts are zero. Thus cancellation holds exactly on each retained coordinate, while its selected original residual is preserved.

This is also the actual compressed Petz residual. Indeed,
$$
 B_d=Q\otimes D_E,\qquad
 D_E=\frac{c}{2d}I_{2d}\oplus\frac{r}{d}I_d,
 \qquad R_d=P\otimes D_E.
$$
Consequently $B'=Q\otimes\mathcal C(D_E)$ stays product, and its actual ordinary-Petz return is $R'=P\otimes\mathcal C(D_E)=\mathcal C(R_d)$. Hence $K'=\mathcal C(K_d)$, and the decoded actual residual is precisely the restriction of $K_d$ to $S$. Each erased main coordinate contributes $2\alpha$ to the trace error, giving $(2d-k)2\alpha=ct(1-k/(2d))$. This attains (928.7) and proves (928.8). It asserts residual reconstruction, without asserting exact pair recovery by this isometric decoder.
For this witness, marginalizing the spectator has compressed environment dimension three and preserves its actual score exactly. Appending $I_d/d$ reconstructs its actual residual exactly. Since $h''(t)=1/(1-t^2)\ge1$, $h(0)=h'(0)=0$ gives $h(t)\ge t^2/2$. Its squared score is therefore $ct^2/h(t)\le2c$. The witness establishes an unconditional isometric reconstruction obstruction in the chart.

For the strict class, fix $\eta>0$ and $a<\sqrt{6+\eta}$. If a physical seed in the inherited chart has $e_0^2/\Delta_0>6+\eta$, all its spectator amplifications remain in that strict class. Equation (928.3) excludes any dimension bound independent of main rank for decoded residual error at most $a\sqrt\Delta$. At fixed seed parameters, taking $d\to\infty$ already proves this conditional assertion. If such strict seeds occur along $r,s\to0$, the same argument applies along that sequence by choosing the spectator dimensions to dominate any proposed rank-independent bound. It also excludes an asymptotic error allowance tending to a value below $\sqrt{6+\eta}$ on that strict class.

The downstream requirement must specify the decoder class. Section 926 constructs isometric environmental decoders and proves a decoded residual estimate with constants depending on bounded main dimension. Proposition 928.1 obstructs removal of that dimension dependence for isometric residual reconstruction. General CPTP decoders can append a mixed spectator and increase rank. The construction above admits exact reconstruction by such a decoder. The general CPTP strict-score question remains open under this argument. The conditional strict-class statement supplies no strict-excess seed and no strictly improved bound for $C(2)$.

## 追加锚（本行以下为增补区）

## 929. Grouped spectral compression for the full coherent reference

The reference text for this section is Continuation XII at Theory revision `fbf69fb85f4265b7a91e42271899fd040b86842a`. We use the supported ordinary amplitude estimate proved within §909, the Gibbs cross-root estimate of Theorem 913.1, the degree estimate in §921, and the physical factor algebra and affinity transport of §§926–927. The amplitude estimate in the proof of §909 applies to an arbitrary supported pair with compact faithful retained source marginal, through the auxiliary mass-one-half construction given there. Its use here requires that estimate alone. The sharp single-main-flag theorem in §909 has its own additional hypotheses. The spectral grouping below supplies the missing estimate for the unrestricted reference class identified after Proposition 927.4.

All spaces are finite dimensional. All logarithms are natural. Norms are unnormalized. Retained operators are lifted by the environmental identity. An environmental dimension includes every erasure flag.

**Theorem 929.1 (Full bridge compression with bounded main environment and controlled source coherence).** Let the retained space be a qubit with coordinates $H,L$, and let the environment be $\mathcal E_M\oplus\mathcal E_T$, where $1\le n=\dim\mathcal E_M\le n_0$ and the tail dimension is arbitrary. Put
$$
 D_s=\operatorname{diag}(1,s),\qquad Q=D_s/(1+s),\qquad 0<s<1,
$$
and write the reference density in environmental block order as
$$
 H=(1+s)B=\begin{pmatrix}M&V^*\\V&N\end{pmatrix}\ge0,
 \qquad H_0=M\oplus N,\qquad c=1-r.
 \tag{929.1}
$$
Assume the exact physical identities
$$
 \operatorname{Tr}_{\rm env}M=cD_s,\qquad
 \operatorname{Tr}_{\rm env}N=rD_s,\qquad
 c\ge c_0>0,\qquad 0\le r\le K_0s.
 \tag{929.2}
$$
The block $M$ may have arbitrary retained coherence. All four physical blocks $P_{T,\mu}VP_{M,\nu}$, with $\mu,\nu\in\{H,L\}$, are allowed. The positive spectra of $M,N,H$ and their physical diagonal blocks have no lower bound. Exact kernels and saturated references are allowed.

Fix a compact set $\mathcal K$ of faithful qubit densities and a finite $L\ge0$. Consider a fixed family of $m\ge1$ source densities, each satisfying
$$
 \operatorname{supp}A\subseteq\operatorname{supp}B,\qquad
 \operatorname{Tr}A_M=c,\qquad \operatorname{Tr}A_T=r,\qquad
 \operatorname{Tr}_{\rm env}A=P\in\mathcal K,
$$
with environmental blocks and coherence condition
$$
 A=\begin{pmatrix}A_M&X\\X^*&A_T\end{pmatrix},\qquad
 A^d=A_M\oplus A_T,\qquad
 \|\sqrt A-\sqrt{A^d}\|_2\le L\sqrt\Delta,
 \quad \Delta=D(A\Vert B)-D(P\Vert Q).
 \tag{929.3}
$$
For every integer $j\ge1$ and sufficiently small $s$, one environmental CPTP compressor $\mathcal C$ and one isometric environmental decoder $\mathcal J$ work for the whole family, with
$$
 d_j\le n+8nj+4nm+1,\qquad
 \dim\mathcal H'=2d_j\le2n+16nj+8nm+2.
 \tag{929.4}
$$
The reference part of the kept space depends only on $B$, its splitting and $j$. The source part retains the cross spans of the fixed family. Both retained marginals, both sector masses, and the reference identities (929.2) are exact after compression. Put
$$
 \begin{aligned}
 A'&=\mathcal C(A),\qquad B'=\mathcal C(B),\\
 R&=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt B,\qquad
 R'=\mathcal R_{B'}(P),\\
 \Delta'&=D(A'\Vert B')-D(P\Vert Q),\qquad
 E_{\rm res}=\|(A-R)-\mathcal J(A'-R')\|_1.
 \end{aligned}
$$
Then $0\le\Delta'\le\Delta$, and the same maps satisfy
$$
 \begin{aligned}
 E_{\rm res}&\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
          &&(0\le\Delta\le1),\\
 E_{\rm res}&\le C(j^{-1}+\sqrt r)
          &&(\Delta\ge0),\\
 E_{\rm res}&\le C\sqrt{j^{-1}+\sqrt r}\,\sqrt\Delta
       \le C(j^{-1/2}+r^{1/4})\sqrt\Delta
          &&(\Delta\ge0).
 \end{aligned}
 \tag{929.5}
$$
The constants depend only on $n_0,K_0,c_0,\mathcal K,L$. They are independent of every positive reference spectral floor, tail dimension, loss and number of labels. The absolute and fidelity constants can be chosen independently of $L$. For root fidelity,
$$
 \mathsf F(A,\mathcal J(A'))\ge1-r,\qquad
 \mathsf F(R,\mathcal J(R'))\ge1-C(r+j^{-2}).
 \tag{929.6}
$$

*Proof.* We first establish estimates applicable to every bridge orientation. Fix a source label for the estimates, while all reference constructions below are common to the labels. Write
$$
 S=\sqrt H,\qquad S_0=\sqrt{H_0},\qquad U=S-S_0,\qquad
 Y=\sqrt M,\qquad \bar B=H_0/(1+s).
$$
Environmental pinching gives
$$
 0\le\bar\Delta
 :=D(A^d\Vert\bar B)-D(P\Vert Q)\le\Delta.
$$
For $r>0$, define $\rho_M=A_M/c$, $\rho_T=A_T/r$, $\sigma_M=M/[c(1+s)]$, $\sigma_T=N/[r(1+s)]$, with retained source marginals $P_M,P_T$. Each $\sigma_\nu$ has retained marginal $Q$, and $cP_M+rP_T=P$. Exact entropy subtraction gives
$$
 \begin{aligned}
 \bar\Delta&=cf_M+rf_T,\\
 f_\nu&=D(\rho_\nu\Vert\sigma_\nu)-D(P_\nu\Vert Q)
                 +D(P_\nu\Vert P)\ge0.
 \end{aligned}
 \tag{929.7}
$$
The finite-dimensional support inclusion implies $A\le uB$ for some finite $u$, and pinching supplies the corresponding conditional support inclusions. Thus all displayed entropies are finite on their indicated supports.

The supported amplitude estimate from the proof of §909, applied to $(A,B)$ and $(A^d,\bar B)$, gives
$$
 \|\sqrt A-\sqrt P D_s^{-1/2}S\|_2\le C\sqrt\Delta,\qquad
 \|\sqrt{A^d}-\sqrt P D_s^{-1/2}S_0\|_2\le C\sqrt{\bar\Delta}.
$$
The triangle inequality, (929.3), compact faithfulness of $P$, and adjoint invariance give
$$
 \|D_s^{-1/2}U\|_2=\|UD_s^{-1/2}\|_2\le C\sqrt\Delta.
 \tag{929.8}
$$
The mass-one Gibbs comparison in §913 applies because $B$ and $\bar B$ have actual marginal $Q$. To check the loss bound, form the supported Gibbs operator $Z_B=\exp_{\operatorname{supp}B}(\log B+\log P-\log Q)$ and put $z_B=\operatorname{Tr}Z_B$. The Gibbs identity is $\Delta=D(A\Vert Z_B/z_B)-\log z_B$. Section 913 gives $z_B\le1$, so $1-z_B\le-\log z_B\le\Delta$. The same calculation for $(A^d,\bar B)$ pays its Gibbs gap by $\bar\Delta$. Consequently
$$
 \|P_LSP_H\|_2+\|P_LS_0P_H\|_2\le C\sqrt{s\Delta}.
 \tag{929.9}
$$
Here $P_\nu=P_{M,\nu}+P_{T,\nu}$. Both inequalities hold with all four reference bridges present.

Let $L_0=P_{M,L}$ and $H_M=P_{M,H}$. Write
$$
 M_d=c\operatorname{diag}(D_H,sD_L),\qquad
 \widehat D=\operatorname{diag}(D_H,D_L),\qquad
 B_0=L_0YL_0,\qquad Z=H_MYL_0.
$$
Both $D_H,D_L$ are environmental densities, possibly singular. The physical low trace and (929.9) imply
$$
 0\le B_0\le\sqrt{cs}\,I,\qquad
 \|Z\|_2\le C\sqrt{s\Delta},\qquad
 \|[Y,L_0]\|_2\le C\sqrt{s\Delta}.
 \tag{929.10}
$$
The blockwise Powers–Størmer calculation in (927.9) uses only these facts and yields
$$
 \|(Y-\sqrt{M_d})D_s^{-1/2}\|_2
 =\|D_s^{-1/2}(Y-\sqrt{M_d})\|_2\le C\sqrt\Delta.
 \tag{929.11}
$$
Indeed each squared diagonal root error is at most $\|Z\|_2^2$, and the off-diagonal errors have the same scale. Restricting the amplitude estimate at $(A^d,\bar B)$ to the main block now gives
$$
 \|\sqrt{A_M}-\sqrt c\sqrt P\widehat D^{1/2}\|_2\le C\sqrt\Delta.
$$
Comparison with the adjoint through $\sqrt{A_M}$, and expansion of $[P,T]$ through $[\sqrt P,T]$, prove
$$
 \|[P,\widehat D^{1/2}]\|_2\le C\sqrt\Delta.
 \tag{929.12}
$$
The lower bound on $c$ is absorbed in $C$.

The full low-input bridge has the physical small scale
$$
 \|VL_0\|_2\le Cs\sqrt\Delta\qquad(\Delta\le1).
 \tag{929.13}
$$
To verify every output component, squaring $S$ gives
$$
 P_{T,H}VL_0=P_{T,H}(S_{HH}S_{HL}+S_{HL}S_{LL})L_0.
$$
The two diagonal factors used here have norms at most $\sqrt r$ and $\sqrt s$, by the physical high tail and total low traces. Equation (929.9) and $r\le K_0s$ bound this expression by $Cs\sqrt\Delta$. For the low output, environmental block diagonality of $(S_0)_{LL}$ gives the exact identity
$$
 \begin{aligned}
 P_{T,L}VL_0
 &=P_{T,L}S_{LH}S_{HL}L_0
   +P_{T,L}\big(S_{LL}^2-(S_0)_{LL}^2\big)L_0,\\
 S_{LL}^2-(S_0)_{LL}^2
 &=S_{LL}U_{LL}+U_{LL}(S_0)_{LL}.
 \end{aligned}
$$
The first term costs $Cs\Delta$. Each diagonal root factor in the second line has norm at most $\sqrt s$, and (929.8) bounds $\|U_{LL}\|_2$ by $C\sqrt{s\Delta}$. This proves (929.13).

The full high-input bridge satisfies
$$
 \|VH_M\|_2\le C\sqrt\Delta.
 \tag{929.14}
$$
Use $H-H_0=SU+US_0$ and take its tail-main block. The first term has norm at most $\sqrt{(1+s)r}\,\|UH_M\|_2$. In the second term split $YH_M$ into its physical high and low components. Their operator norms are at most $\sqrt c$ and $\sqrt{cs}$, and (929.8) bounds $U$ on the two input sectors by $C\sqrt\Delta$ and $C\sqrt{s\Delta}$. This proves (929.14), including the high-to-high bridge.

Positivity also gives, for every main vector $x$,
$$
 \|Vx\|\le\sqrt{\|N\|}\,\|Yx\|,\qquad
 \|N\|\le(1+s)r.
 \tag{929.15}
$$
For each unit tail vector $z$, positivity bounds $|\langle z,Vx\rangle|^2$ by $\langle x,Mx\rangle\langle z,Nz\rangle$. Taking the supremum proves (929.15) directly, including kernels.

We next construct a basis adapted to the low spectrum of $Y$. This construction uses reference data alone. Set
$$
 \epsilon_n=\frac1{8n+4}.
$$
There is a $\tau\in[2\sqrt s,3\sqrt s]$ at distance at least $\epsilon_n\sqrt s$ from $\operatorname{spec}Y$. Indeed $Y$ has at most $2n$ eigenvalues counted with multiplicity, and the union of the open intervals of radius $\epsilon_n\sqrt s$ about them has length at most $4n\epsilon_n\sqrt s<\sqrt s$. Choose one such $\tau$ by a fixed reference-only rule, and put
$$
 F=1_{[0,\tau)}(Y),\qquad T=FL_0F\big|_{\operatorname{ran}F}.
$$
Across $F$ and $I-F$ the spectral separation is at least $2\epsilon_n\sqrt s$. In a $Y$ eigenbasis, the entries of $FL_0(I-F)$ are the corresponding commutator entries divided by eigenvalue differences. Thus
$$
 \|FL_0(I-F)\|_2\le C_n\sqrt\Delta,\qquad
 T-T^2=FL_0(I-F)L_0F\ge0,
 \quad \|T-T^2\|\le C_n\Delta.
 \tag{929.16}
$$
Round the positive contraction $T$ at $1/2$ and define
$$
 F_L=1_{[1/2,1]}(T),\qquad F_H=F-F_L.
$$
These are orthogonal projections inside $F$, defined for every reference. Choose a fixed $\delta>0$, depending only on the allowed constants, so that the right side of the last inequality in (929.16) is at most $3/16$ whenever $\Delta\le\delta$. We also require $\delta\le1$. For such a loss, the spectrum of $T$ is contained in $[0,1/4]\cup[3/4,1]$, and its distance from $\{0,1\}$ is at most $2C_n\Delta$. For unit vectors in the indicated ranges this gives
$$
 \|H_Me\|\le C_n\sqrt\Delta\quad(e\in\operatorname{ran}F_L),\qquad
 \|L_0e\|\le C_n\sqrt\Delta\quad(e\in\operatorname{ran}F_H).
 \tag{929.17}
$$
For example $\|L_0e\|^2=\langle e,Te\rangle$ on $F$, which proves both assertions.

Let $Y_F=FYF|_{\operatorname{ran}F}$. Since $F$ commutes with $Y$,
$$
 [Y_F,T]=F[Y,L_0]F.
$$
In a $T$ eigenbasis, the two spectral groups have separation at least $1/2$. Dividing the cross entries by their $T$ eigenvalue differences proves
$$
 \|[Y_F,F_L]\|_2\le2\|[Y_F,T]\|_2\le C_n\sqrt{s\Delta}.
$$
Define the positive operator on $F$
$$
 \overline Y=F_HYF_H+F_LYF_L.
$$
Then
$$
 \|\overline Y\|\le3\sqrt s,\qquad
 \|Y_F-\overline Y\|\le C_n\sqrt{s\Delta},\qquad
 \|Y_F^2-\overline Y^2\|\le C_n s\sqrt\Delta.
 \tag{929.18}
$$
The last bound follows from the exact difference-of-squares expansion and $\|Y_F\|,\|\overline Y\|\le3\sqrt s$.

Choose an orthonormal eigenbasis of $\overline Y$ compatible with $F_H,F_L$. For a basis vector $e$ with eigenvalue $b\ge0$, put $a=\|H_Me\|$ and $\ell=\|L_0e\|$. Equations (929.18) give
$$
 0\le b\le3\sqrt s,\qquad
 \|Ye-be\|\le C_n\sqrt{s\Delta},\qquad
 \|(M-b^2)e\|\le C_n s\sqrt\Delta.
 \tag{929.19}
$$
For any unit vector obeying the middle bound, including these adapted vectors, the exact physical diagonal identities give
$$
 \begin{aligned}
 w(e)^2&:=\|\widehat D^{1/2}D_s^{-1/2}e\|^2
   =c^{-1}\big(\|YH_Me\|^2+s^{-2}\|YL_0e\|^2\big),\\
 \|YP_{M,\nu}e\|&\le b\|P_{M,\nu}e\|+C_n\sqrt{s\Delta},\\
 w(e)&\le C_n\left[b(a+\ell/s)+\sqrt{\Delta/s}\right].
 \end{aligned}
 \tag{929.20}
$$
The middle line follows by commuting $Y$ past the physical projection and using (929.10) and (929.19).

Embed main and tail vectors in the original joint space and define
$$
 R_e=Ve+(M-b^2)e=(H-b^2)e.
$$
For an adapted vector in $F_L$, (929.15), (929.17) and (929.20) imply
$$
 \|VH_Me\|\le C\sqrt r\,\|YH_Me\|
 \le C_n\sqrt r\big(ba+\sqrt{s\Delta}\big)
 \le C_n s\sqrt\Delta.
$$
Combining this with (929.13) and (929.19) yields $\|R_e\|\le C_n s\sqrt\Delta$. For an adapted vector in $F_H$, (929.15) and $\|Ye\|\le3\sqrt s$ give $\|Ve\|\le C s$. The defect in (929.19) is at most $C_n s$ when $\Delta\le\delta$. Equations (929.13)–(929.14) give additionally $\|R_e\|\le C_n\sqrt\Delta$. Hence
$$
 \begin{aligned}
 \|R_e\|&\le C_n s\sqrt\Delta &&(e\in F_L),\\
 \|R_e\|&\le C_n\min\{s,\sqrt\Delta\} &&(e\in F_H),\\
 (a+\ell/s)\|R_e\|&\le C_n\sqrt\Delta &&(e\in F_L\cup F_H).
 \end{aligned}
 \tag{929.21}
$$
For the last line, use the first bound on $F_L$. On $F_H$, use the $\sqrt\Delta$ bound for the factor $a$, and the $s$ bound together with $\ell\le C_n\sqrt\Delta$ for the factor $\ell/s$.

We now specify both rational sets. First take an actual orthonormal eigenbasis $u_i$ of $M$ on its positive support, with eigenvalues $\lambda_i>0$. Keep both environmental components of the tail projections of
$$
 \left(\frac{\lambda_i}{\lambda_i+H}\right)^k Vu_i,
 \qquad 0\le k<j.
 \tag{929.22}
$$
There are at most $2n$ vectors $u_i$, giving at most $4nj$ tail environmental directions. For every adapted basis vector $e$ above with $b>0$, also keep both environmental components of the tail projections of
$$
 \left(\frac{b^2}{b^2+H}\right)^k R_e,
 \qquad 0\le k<j.
 \tag{929.23}
$$
There are at most $2n$ such vectors, giving at most another $4nj$ directions. Each set consists of powers through degree $j-1$ in its own rational variable. Both sets are part of the same kept space.

Keep the whole main environment. For each of the $m$ sources keep both environmental components of $\operatorname{ran}X^*$, which costs at most $4n$ directions per source. Let $\Pi$ be the resulting environmental projection. Compress its orthogonal complement to one flag using the environmental map
$$
 \mathcal C_E(T)=\Pi T\Pi+
       \operatorname{Tr}((I-\Pi)T)|*\rangle\langle*|.
 \tag{929.24}
$$
The flag is in the compressed tail. Decode by including the kept space and mapping the flag to a fixed unit vector in the discarded environment. If the complement is zero, omit the flag and use the identity. This gives a CPTP compressor and an isometric decoder, and proves (929.4). For $r=0$, positivity removes the tail and both source and reference cross blocks, and the identity on the main environment proves all conclusions directly.

The main blocks and source cross blocks survive decoding exactly. The environmental channel preserves the full retained marginals and each sector marginal. In particular the compressed tail reference still has actual retained marginal $rD_s$ in unnormalized coordinates. Applying the channel to $A\le uB$ preserves support inclusion. Entropy data processing yields $0\le\Delta'\le\Delta$. Compression commutes with environmental main-tail pinching. Affinity monotonicity, as proved in Lemma 927.2, gives
$$
 \|\sqrt{A'}-\sqrt{(A')^d}\|_2
 \le\|\sqrt A-\sqrt{A^d}\|_2\le L\sqrt\Delta.
 \tag{929.25}
$$
Thus the compressed versions of (929.7)–(929.14) hold with upper bounds expressed in the original $\Delta$. Their conditional and Gibbs losses are at most $\Delta'\le\Delta$. This verifies every coherence hypothesis used for the compressed estimates.

Let $E_M$ denote the joint main inclusion and let $\iota$ be the decoded joint isometry. Set
$$
 \mathscr E=SE_M-\iota S'E_M,
 \qquad S'=\sqrt{(1+s)B'}.
$$
Positivity gives $V\ker M=0$, so $H$ and its compressed version have zero root columns at these embedded kernel vectors. The $k=0$ columns in (929.22) retain the entire bridge range, since the positive $u_i$ span the complement of that kernel. Every $R_e$ in (929.23) is therefore fully kept, including its main component. Its compressed vector is exactly $(H'-b^2)e$.

Each matched rational step solves $(q+H)y=qx$ with $q>0$. The input and the solution lie in the kept joint space, and projection gives the compressed equation. The flag is uncoupled and has zero component. Positivity of $q+H'$ gives uniqueness. Induction proves exact matching of both sets through degree $j-1$.

For completeness, the uniform polynomial error used here is $A/j$ for one absolute constant $A$. For
$$
 \varphi(z)=\frac{\sqrt z}{\sqrt z+\sqrt{1-z}},
$$
the substitution $z=(1+\cos\theta)/2$ gives $f(\theta)=\cos(\theta/2)/(\cos(\theta/2)+\sin(\theta/2))$ on $[0,\pi]$. This function has bounded second derivative and finite endpoint first derivatives. Two integrations by parts bound its cosine coefficients by $A_0/k^2$. The cosine tail from $k=j$ is at most $A_1/j$ for $j\ge2$, and the constant approximation treats $j=1$. The cosine truncation is a polynomial of degree at most $j-1$ in $z$.

The exact identities
$$
 (S-\sqrt{\lambda_i})u_i=(S+\sqrt{\lambda_i})^{-1}Vu_i,
 \qquad
 (S-b)e=(S+b)^{-1}R_e
$$
and their compressed versions, together with
$$
 \frac{q^{1/2}}{q^{1/2}+\sqrt x}
       =\varphi\left(\frac q{q+x}\right),
$$
therefore give
$$
 \|\mathscr E u_i\|\le\frac{2A\|Vu_i\|}{j\sqrt{\lambda_i}},
 \qquad
 \|\mathscr E e\|\le\frac{2A\|R_e\|}{jb}\quad(b>0).
 \tag{929.26}
$$
The factor two accounts for the two approximation remainders. The matched polynomial terms cancel exactly. All these estimates remain valid in the final enlarged kept space.

The first set and (929.15) give, for every loss,
$$
 \|\mathscr E\|_{\rm op}\le\|\mathscr E\|_2
       \le C\sqrt{nr}/j,
 \qquad \|\mathscr EF\|_{\rm op}\le C\sqrt{nr}/j.
 \tag{929.27}
$$
Here the Hilbert–Schmidt sum has at most $2n$ nonzero columns. For the adapted soft basis, multiply the first term $C_n b(a+\ell/s)$ in (929.20) by the second estimate in (929.26), and use (929.21). Multiply the additive term $C_n\sqrt{\Delta/s}$ by (929.27) and use $r/s\le K_0$. This proves
$$
 w(e)\|\mathscr E e\|\le C_n\sqrt\Delta/j
 \quad\text{for every adapted soft basis vector}.
 \tag{929.28}
$$
At $b=0$ the first term in (929.20) is zero, so (929.27) alone proves the same bound. This includes a zero eigenvalue of $\overline Y$ whose vector has a nonzero main defect.

Complete this basis by actual $Y$ eigenvectors in $I-F$. For such a unit vector $e$ write $Ye=be$, $b\ge\tau\ge2\sqrt s$, $a=\|H_Me\|$, $\ell=\|L_0e\|$. The physical low equation is
$$
 (b-B_0)L_0e=Z^*H_Me.
$$
Since $B_0\le\sqrt{cs}\,I\le\sqrt s\,I$, it follows that
$$
 b\ell\le2\|Z\|a\le C\sqrt{s\Delta}\,a.
 \tag{929.29}
$$
Equation (929.20) holds for this exact eigenvector as well. The first estimate in (929.26) applies with $\lambda=b^2$. Its additive weighted term costs $C_n\sqrt\Delta/j$ by $\|Ve\|/b\le C\sqrt r$. For its other term it suffices to bound $(a+\ell/s)\|Ve\|$. The contribution of $VL_0e$ is at most
$$
 Cs\sqrt\Delta\,(a+\ell/s)\ell\le2C\sqrt\Delta.
$$
The high contribution with coefficient $a$ is bounded by (929.14). For the remaining high contribution, (929.15), the exact eigenvector equation, and (929.10) give
$$
 \begin{aligned}
 \frac\ell s\|VH_Me\|
 &\le C\sqrt r\,\frac\ell s
          \big(ba+\sqrt{s\Delta}\big)\\
 &\le C\sqrt{r/s}\,\sqrt\Delta\,(a^2+\ell)
 \le C\sqrt\Delta.
 \end{aligned}
 \tag{929.30}
$$
This proves (929.28) for every hard basis vector too. The adapted soft vectors and the hard exact eigenvectors together form one orthonormal basis of the whole main joint space. Their weighted errors have been established for $\Delta\le\delta$.

We now compare the actual residuals. Put
$$
 G=SD_s^{-1/2}\sqrt P,\qquad
 \bar G=S_0D_s^{-1/2}\sqrt P,
 \qquad R=GG^*,\qquad \bar R=\bar G\bar G^*.
$$
Equation (929.8) bounds $\|G-\bar G\|_2$ by $C\sqrt\Delta$. The actual main input factors each have squared norm $c$ and the tail input factors each have squared norm $r$. For example
$$
 \|GP_T\|_2^2
 =\operatorname{Tr}\big(PD_s^{-1/2}ND_s^{-1/2}\big)=r.
$$
These identities also hold for $\bar G$ and for the compressed factors. Consequently each tail Gram increment costs $C\sqrt{r\Delta}$ and each quadratic main increment costs $C\Delta$.

The main linear increment before adding its adjoint is exactly
$$
 \mathcal L=UE_MD_s^{-1/2}P D_s^{-1/2}Y E_M^*.
$$
Equations (929.8), (929.11) and Schatten Hölder replace $D_s^{-1/2}Y$ by $\sqrt c\,\widehat D^{1/2}$ at cost $C\Delta$. Equation (929.12) commutes $P$ past $\widehat D^{1/2}$ at the same cost. The resulting expression is
$$
 \mathcal L_0=\sqrt c\,UE_MD_s^{-1/2}\widehat D^{1/2}PE_M^*.
 \tag{929.31}
$$
The compressed replacements cost $C\Delta$ using (929.25). The main baseline $Y$ is unchanged. Thus the decoded difference in (929.31) contains $\mathscr E$ with coefficient $D_s^{-1/2}\widehat D^{1/2}P$. For each vector $e$ of the combined basis, its coefficient row has norm at most
$$
 \|P\widehat D^{1/2}D_s^{-1/2}e\|\le w(e).
$$
Summing the rank-one trace norms over at most $2n$ vectors and using (929.28) gives
$$
 \|\mathcal L_0-\mathcal J(\mathcal L_0')\|_1
       \le C_n\sqrt\Delta/j\qquad(\Delta\le\delta).
 \tag{929.32}
$$
This calculation accounts for the order of every retained and environmental factor in the coherent case.

The pinched main source residual cancels exactly because the full main environment is kept. Each source cross block also cancels exactly by construction. To bound the pinched tail residual, use (929.7). Choose $\varepsilon>0$ so that the trace-norm $\varepsilon$ neighborhood of $\mathcal K$ among densities is compact and faithful. If $\|P_T-P\|_1\le\varepsilon$, apply the supported amplitude estimate to $(\rho_T,\sigma_T)$ with actual retained source marginal $P_T$. Its trace residual is bounded by the square root of its conditional loss. The Petz channel for $\sigma_T$ is trace preserving because $Q$ is faithful. Its contractivity and Pinsker pay the input change $P_T\mapsto P$. Therefore
$$
 \|A_T-\bar R_T\|_1\le Cr\sqrt{f_T}\le C\sqrt{r\Delta}.
 \tag{929.33}
$$
If $\|P_T-P\|_1>\varepsilon$, then $D(P_T\Vert P)\ge\varepsilon^2/2$ and the trivial estimate $2r$ proves the same bound. This covers singular conditional source marginals. The compressed tail obeys the same argument, with its own conditional states and loss at most $\Delta$.

Combining (929.32)–(929.33), their adjoints, the tail Gram increments and the main quadratic increments proves
$$
 E_{\rm res}\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
       \qquad(\Delta\le\delta).
 \tag{929.34}
$$
Every bound is undivided and includes $\Delta'=0$.

The first rational set also supplies the absolute estimate and fidelities for the same maps. Equation (929.27), followed by the actual physical input weight, gives
$$
 \|G_M-\iota G_M'\|_2
 \le\frac{C\sqrt{nr/s}}j\le C\sqrt n/j.
 \tag{929.35}
$$
Embed the compressed auxiliary input space by the same decoder. The two tail factors each have norm $\sqrt r$, so their difference has norm at most $2\sqrt r$. These normalized return factors are purifications of $R$ and $\mathcal J(R')$ with squared distance at most $C(n/j^2+r)$. Hence their root fidelity is at least $1-C(n/j^2+r)$ and their trace difference is at most $C(\sqrt n/j+\sqrt r)$. The kept-projection Kraus operator has source success mass $\operatorname{Tr}A\Pi\ge c$, giving source root fidelity at least $c$ and source trace error at most $2\sqrt{1-c^2}\le C\sqrt r$. For bounded $n$ this proves (929.6) and the absolute estimate in (929.5). This argument uses positivity and the first rational set, so its constants are independent of $L$.

For $\delta\le\Delta\le1$, write $d=j^{-1}+\sqrt r$. The absolute estimate implies $E_{\rm res}\le C d\le C\delta^{-1/2}d\sqrt\Delta$. Together with (929.34) this proves the first line of (929.5) throughout $0\le\Delta\le1$, with an enlarged allowed constant. For $d\le1$, split at $\Delta=d$. The small-loss estimate gives $E_{\rm res}/\sqrt\Delta\le C(d+\sqrt d)\le2C\sqrt d$ below this point. The absolute estimate gives $E_{\rm res}/\sqrt\Delta\le Cd/\sqrt\Delta\le C\sqrt d$ above it. For $1<d\le2$, split at $\Delta=1$ and use $d+1\le3\sqrt d$ and $d\le\sqrt2\sqrt d$. At zero loss, Petz equality gives both residuals zero, also following from the undivided estimates. Finally $\sqrt{j^{-1}+\sqrt r}\le j^{-1/2}+r^{1/4}$. This proves (929.5).

The threshold, rounded projections, adapted basis and both rational sets were defined for every reference before choosing a verification case. These reference constructions contain no source loss or source label. The source contribution to the kept space consists of the cross spans of the fixed family. Smallness of $\Delta$ was used to verify the estimates for those same maps. All identities at zero eigenvalues were treated on the actual physical space, and every resolvent used a strictly positive scalar shift. This completes the proof. $\square$

**Corollary 929.2 (Strict score transfer and common finite-copy comparison).** Under Theorem 929.1, put $a_j=C(j^{-1/2}+r^{1/4})$. For each label with $\Delta>0$ and $\|A-R\|_1/\sqrt\Delta>a_j$, one has $\Delta'>0$ and
$$
 \frac{\|A'-R'\|_1}{\sqrt{\Delta'}}
 \ge\frac{\|A-R\|_1}{\sqrt\Delta}-a_j.
 \tag{929.36}
$$
For every fixed $q\ge0$ and $\eta>0$, a squared score at least $q+\eta$ transfers to a squared score strictly above $q+\eta/2$, by first fixing $j$ and then taking $r,s$ small. The dimension bound is (929.4) for the fixed source family. For every integer $k\ge1$, the source and actual-return experiments, separately or together as labels, admit the common channels $\mathcal C^{\otimes k}$ and $\mathcal J^{\otimes k}$ in both directions with normalized trace error at most
$$
 \sqrt{1-\big(1-C(r+j^{-2})\big)_+^{2k}}.
 \tag{929.37}
$$

*Proof.* Isometric decoding preserves the compressed trace norm. The residual estimate makes $A'-R'$ nonzero under the strict hypothesis. Petz equality excludes $\Delta'=0$. The triangle inequality and $\sqrt{\Delta'}\le\sqrt\Delta$ then prove (929.36). Choose $a>0$ with $\sqrt{q+\eta}-a>\sqrt{q+\eta/2}$, and choose $j,r$ so that $a_j<a$.

For the decoded direction, tensor multiplicativity of root fidelity and the bound $\tfrac12\|\rho-\sigma\|_1\le\sqrt{1-\mathsf F(\rho,\sigma)^2}$ give (929.37) from (929.6), after one common enlargement of $C$. In the compressed direction sources are mapped exactly. Every compressed reference is block diagonal between kept space and erasure flag, so its positive square root and its actual Petz return have the same block structure. Compression after decoding fixes such a return. Fidelity monotonicity therefore gives
$$
 \mathsf F(\mathcal C(R),R')
 \ge\mathsf F(R,\mathcal J(R')).
$$
Tensoring proves (929.37) in this direction as well. All channels are common to every label in the fixed family. $\square$

The scope is the full coherent reference with bounded main environmental dimension and the explicit source condition (929.3). Environmentally block diagonal sources satisfy this condition with $L=0$. Proposition 927.4 retains its exact individual-column counterexample. The grouped estimate (929.28) uses the two rational sets and the adapted soft basis. Proposition 928.1 retains its dependence on unbounded main rank for isometric decoding. The present conclusions compare actual physical residuals through environmental CPTP compression and an isometric decoder, with the stated bounded-main and fixed-family hypotheses.

## 追加锚（本行以下为增补区）

## 930. Compression from quantitative retained coherence by choosing a new main environment

The source for this section is the actual manuscript `docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XII.md` at Theory revision `2d3a56d615bd8ae0c13b14a981a73d27287820d2`. The source bytes at that commit were read locally. The inputs are the supported ordinary amplitude estimate proved inside §909, Theorem 913.1, the rational approximation in §921, the physical factor calculations in §§926–927, the affinity transport in Lemma 927.2, and the two-family spectral grouping in §929. The amplitude estimate is the arbitrary-supported-pair estimate inside the proof of §909. The extra hypotheses of its sharp single-flag theorem are not used here. Proposition 928.1 explains the retained dependence on bounded main dimension. The deductions below extend §929 to bounded reference tail masses and then choose a reference-dependent main environment for coherent retained sources.

All spaces are finite dimensional. All logarithms are natural and all norms are unnormalized. Retained operators are lifted by the environmental identity. Root fidelity means $\mathsf F(a,b)=\|\sqrt a\sqrt b\|_1$. Dimension bounds count environmental dimensions, including an erasure flag. The physical joint dimension is twice the displayed environmental bound.

**Lemma 930.1 (Grouped compression under normalized reference tail bounds).** Let the retained space have coordinates $H,L$, put $D_s=\operatorname{diag}(1,s)$ and $Q=D_s/(1+s)$, and let $B$ have exact retained marginal $Q$. For an environmental projection $E$ of rank $n$, with $1\le n\le n_0$, write $T=I-E$ and
$$
 H=(1+s)B=\begin{pmatrix}M&V^*\\V&N\end{pmatrix},\qquad
 H_0=M\oplus N.
 \tag{930.1}
$$
The block order is $E\oplus T$. Fix constants $a,K<\infty$ and assume
$$
 0\le r\le Ks,\qquad
 \operatorname{Tr}N_{HH}\le ar,\qquad
 \operatorname{Tr}N_{LL}\le asr.
 \tag{930.2}
$$
All four bridge directions, arbitrary main retained coherence and arbitrary exact kernels are allowed. Fix a compact faithful retained source set $\mathcal K$ and a constant $L<\infty$. Let a fixed family of $m$ source densities satisfy
$$
 A\le u_A B\text{ for some finite }u_A,\qquad
 P=\operatorname{Tr}_{\rm env}A\in\mathcal K,\qquad
 \|\sqrt A-\sqrt{A^d}\|_2\le L\sqrt\Delta,
 \tag{930.3}
$$
where $A^d=EAE+TAT$ and $\Delta=D(A\Vert B)-D(P\Vert Q)$. The source sector masses can depend on the label. Assume also that an environmental projection $F$ of rank at most $k$ obeys $\operatorname{Tr}(A F)\ge1-r$ for every label. The projection $F$ need not commute with $E$.

For every integer $j\ge1$ and sufficiently small $s$, there is a common environmental CPTP compressor $\mathcal C$ and isometric environmental decoder $\mathcal J$ with output environmental dimension
$$
 d_j\le n+k+8nj+4nm+1.
 \tag{930.4}
$$
They keep $E$, contain $\operatorname{ran}F$ in the kept environment, preserve all source cross blocks relative to $E\oplus T$, and preserve the exact global retained marginals. The compressed reference has the same main block and the same tail retained matrix as the original reference. Thus (930.2) survives compression. For the actual states and returns
$$
 \begin{aligned}
 A'&=\mathcal C(A),\quad B'=\mathcal C(B),\quad
 R=\sqrt H D_s^{-1/2}P D_s^{-1/2}\sqrt H,\quad
 R'=\mathcal R_{B'}(P),\\
 \Delta'&=D(A'\Vert B')-D(P\Vert Q),\quad
 E_{\rm res}=\|(A-R)-\mathcal J(A'-R')\|_1,
 \end{aligned}
$$
one has $0\le\Delta'\le\Delta$ and
$$
 \begin{aligned}
 E_{\rm res}&\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
       &&(0\le\Delta\le1),\\
 E_{\rm res}&\le C(j^{-1}+\sqrt r)
       &&(\Delta\ge0),\\
 E_{\rm res}&\le C(j^{-1/2}+r^{1/4})\sqrt\Delta
       &&(\Delta\ge0),\\
 \mathsf F(A,\mathcal J(A'))&\ge1-r,\qquad
 \mathsf F(R,\mathcal J(R'))\ge1-C(r+j^{-2}).
 \end{aligned}
 \tag{930.5}
$$
Constants depend only on $n_0,a,K,\mathcal K,L$. The absolute and fidelity constants can be chosen independently of $L$. They are independent of positive spectral floors, the tail dimension, $m,k$ and the losses.

*Proof.* All sector projections below are joint projections obtained by lifting the environmental projections. Put $S=\sqrt H$, $S_0=\sqrt{H_0}$, $U=S-S_0$, $Y=\sqrt M$ and $\bar B=H_0/(1+s)$. Environmental pinching preserves the exact retained pair, so
$$
 0\le\bar\Delta:=D(A^d\Vert\bar B)-D(P\Vert Q)\le\Delta.
 \tag{930.6}
$$
Support inclusion follows by pinching $A\le u_A B$. The global amplitude estimate at these two actual pairs gives
$$
 \|\sqrt A-\sqrt P D_s^{-1/2}S\|_2\le C\sqrt\Delta,\qquad
 \|\sqrt{A^d}-\sqrt P D_s^{-1/2}S_0\|_2\le C\sqrt{\bar\Delta}.
$$
Together with (930.3) and the compact lower bound on $P$, this proves
$$
 \|D_s^{-1/2}U\|_2=\|UD_s^{-1/2}\|_2\le C\sqrt\Delta.
 \tag{930.7}
$$
The equality follows by taking adjoints. The mass-one Gibbs argument of §913 applies to both references, since their global retained marginal is $Q$. In detail, if $Z_B$ is the supported Gibbs exponential with target $P$ and $z_B=\operatorname{Tr}Z_B$, then
$$
 \Delta=D(A\Vert Z_B/z_B)-\log z_B,\qquad
 1-z_B\le-\log z_B\le\Delta.
$$
The analogous bound for $\bar B$ uses $\bar\Delta$. Hence
$$
 \|P_LSP_H\|_2+\|P_LS_0P_H\|_2\le C\sqrt{s\Delta}.
 \tag{930.8}
$$
These steps use global marginals only.

Define, on the main joint space,
$$
 H_M=P_{M,H},\quad L_0=P_{M,L},\quad
 M_d=\operatorname{diag}(M_{HH},M_{LL}),\quad
 \widehat D=\operatorname{diag}(M_{HH},M_{LL}/s).
 \tag{930.9}
$$
The global retained traces give $\operatorname{Tr}M_{HH}\le1$ and $\operatorname{Tr}M_{LL}\le s$. Both blocks of $\widehat D$ are positive contractions. There is no sector normalization factor in (930.9). Write $Z=H_MYL_0$ and $B_L=L_0YL_0$. Then
$$
 0\le B_L\le\sqrt s I,\quad
 \|Z\|_2+\|[Y,L_0]\|_2\le C\sqrt{s\Delta},\quad
 \|(Y-\sqrt{M_d})D_s^{-1/2}\|_2\le C\sqrt\Delta.
 \tag{930.10}
$$
For the last assertion, write $Y$ in retained blocks. Each diagonal block of $M$ is the square of the corresponding diagonal block of $Y$ plus $ZZ^*$ or $Z^*Z$. Powers–Størmer bounds each squared diagonal root error by $\|Z\|_2^2$. Adding the two off-diagonal blocks and the weight $s^{-1/2}$ proves the assertion. Its left-weighted version follows by adjoints. Restricting the pinched-pair amplitude estimate to the main block gives
$$
 \|\sqrt{A_M}-\sqrt P\widehat D^{1/2}\|_2\le C\sqrt\Delta.
$$
Comparison with its adjoint through the self-adjoint $\sqrt{A_M}$ gives a bound on $[\sqrt P,\widehat D^{1/2}]$. Expanding the commutator with $P=(\sqrt P)^2$ yields
$$
 \|[P,\widehat D^{1/2}]\|_2\le C\sqrt\Delta.
 \tag{930.11}
$$

We establish the bridge bounds needed for spectral grouping. The reference tail satisfies
$$
 \|N\|\le\operatorname{Tr}N\le a(1+s)r,\qquad
 \|Vx\|\le\sqrt{\|N\|}\,\|Yx\|
 \quad(x\text{ in the main joint space}).
 \tag{930.12}
$$
The second inequality follows by testing positivity on each pair of a main vector $x$ and a unit tail vector. It includes $V\ker M=0$.

For the high output of the low-input bridge, squaring $S$ gives
$$
 P_{T,H}VL_0=P_{T,H}(S_{HH}S_{HL}+S_{HL}S_{LL})L_0.
$$
The first diagonal factor has norm at most $\sqrt{ar}$, since $\|P_{T,H}S\|_2^2=\operatorname{Tr}N_{HH}$. The second diagonal factor has norm at most $\sqrt s$. Equation (930.8) and $r\le Ks$ give a bound $Cs\sqrt\Delta$. For the low output use environmental block diagonality of $(S_0)_{LL}$ to write
$$
 \begin{aligned}
 P_{T,L}VL_0
 &=P_{T,L}S_{LH}S_{HL}L_0
   +P_{T,L}\big(S_{LL}^2-(S_0)_{LL}^2\big)L_0,\\
 S_{LL}^2-(S_0)_{LL}^2
 &=S_{LL}U_{LL}+U_{LL}(S_0)_{LL}.
 \end{aligned}
$$
The first term has norm at most $Cs\Delta$. Each diagonal root factor on the second line has norm at most $\sqrt s$, and (930.7) gives $\|U_{LL}\|_2\le C\sqrt{s\Delta}$. Consequently
$$
 \|VL_0\|_2\le Cs\sqrt\Delta\quad(\Delta\le1).
 \tag{930.13}
$$
For high input use $H-H_0=SU+US_0$. Its tail-main block, applied to $H_M$, has first term bounded by $\sqrt{a(1+s)r}\,\|UH_M\|_2$. For the second term split $YH_M$ into high and low components. Their norms are at most $1$ and $\sqrt s$, and (930.7) bounds the corresponding columns of $U$ by $C\sqrt\Delta$ and $C\sqrt{s\Delta}$. Thus
$$
 \|VH_M\|_2\le C\sqrt\Delta.
 \tag{930.14}
$$
These estimates cover all four bridge blocks.

Here is the grouping and both rational families, with the changed normalization explicit. Choose by a fixed reference-only rule a number $\tau\in[2\sqrt s,3\sqrt s]$ at distance at least $\epsilon_n\sqrt s$ from $\operatorname{spec}Y$, where $\epsilon_n=(8n+4)^{-1}$. Such a number exists because $Y$ has at most $2n$ eigenvalues and the excluded intervals have total length less than $\sqrt s$. Put
$$
 F_0=1_{[0,\tau)}(Y),\qquad T_0=F_0L_0F_0|_{\operatorname{ran}F_0}.
$$
Dividing commutator entries by the spectral separation across $F_0$ proves
$$
 \|F_0L_0(I-F_0)\|_2\le C_n\sqrt\Delta,\qquad
 0\le T_0-T_0^2,\quad \|T_0-T_0^2\|\le C_n\Delta.
 \tag{930.15}
$$
Define $F_L=1_{[1/2,1]}(T_0)$ and $F_H=F_0-F_L$ for every reference. For $\Delta\le\delta$, with a fixed sufficiently small $\delta>0$, the spectrum of $T_0$ lies in $[0,1/4]\cup[3/4,1]$ and its distance from $\{0,1\}$ is at most $C_n\Delta$. Therefore
$$
 \|H_Me\|\le C_n\sqrt\Delta\ (e\in F_L),\qquad
 \|L_0e\|\le C_n\sqrt\Delta\ (e\in F_H)
 \tag{930.16}
$$
for unit vectors. Set $Y_F=F_0YF_0$ on $F_0$ and
$$
 \overline Y=F_HYF_H+F_LYF_L.
$$
Since $[Y_F,T_0]=F_0[Y,L_0]F_0$, division by the spectral gap between the two groups of $T_0$ gives
$$
 \|Y_F-\overline Y\|\le C_n\sqrt{s\Delta},\qquad
 \|Y_F^2-\overline Y^2\|\le C_n s\sqrt\Delta,\qquad
 0\le\overline Y\le3\sqrt s I.
 \tag{930.17}
$$
Choose an orthonormal eigenbasis of $\overline Y$ compatible with $F_H,F_L$. For a basis vector $e$ of eigenvalue $b\ge0$ put $\alpha=\|H_Me\|$ and $\ell=\|L_0e\|$. Then
$$
 \|Ye-be\|\le C_n\sqrt{s\Delta},\qquad
 \|(M-b^2)e\|\le C_n s\sqrt\Delta.
 \tag{930.18}
$$
The exact diagonal identities in (930.9) give
$$
 \begin{aligned}
 w(e)^2&:=\|\widehat D^{1/2}D_s^{-1/2}e\|^2
      =\|YH_Me\|^2+s^{-2}\|YL_0e\|^2,\\
 \|YP_{M,\mu}e\|&\le b\|P_{M,\mu}e\|+C_n\sqrt{s\Delta},\\
 w(e)&\le C_n\big[b(\alpha+\ell/s)+\sqrt{\Delta/s}\big].
 \end{aligned}
 \tag{930.19}
$$
The middle inequality uses (930.10) to commute $Y$ through the physical projection and (930.18) for the eigenvector defect.

Embed $e$ in the original joint space and put
$$
 R_e=Ve+(M-b^2)e=(H-b^2)e.
$$
For $e\in F_L$, (930.12), (930.16) and (930.19) give
$$
 \|VH_Me\|\le C\sqrt r\,\|YH_Me\|
 \le C_n\sqrt r\big(b\alpha+\sqrt{s\Delta}\big)
 \le C_n s\sqrt\Delta.
$$
Together with (930.13) and (930.18), this proves $\|R_e\|\le C_n s\sqrt\Delta$. For $e\in F_H$, (930.12) and $\|Ye\|\le3\sqrt s$ give $\|Ve\|\le Cs$, while (930.13)–(930.14) and (930.18) give the additional bound $\|R_e\|\le C_n\sqrt\Delta$. Thus
$$
 \begin{aligned}
 \|R_e\|&\le C_n s\sqrt\Delta &&(e\in F_L),\\
 \|R_e\|&\le C_n\min\{s,\sqrt\Delta\} &&(e\in F_H),\\
 (\alpha+\ell/s)\|R_e\|&\le C_n\sqrt\Delta &&(e\in F_L\cup F_H).
 \end{aligned}
 \tag{930.20}
$$
In the last line use $\ell\le1$ on $F_L$. On $F_H$ use the $\sqrt\Delta$ bound for the coefficient $\alpha$ and the $s$ bound for $\ell/s$, with (930.16).

Take an actual positive-eigenvalue orthonormal basis $u_i$ of $M$, with $Mu_i=\lambda_i u_i$ and $\lambda_i>0$. The first rational family consists of the tail projections of
$$
 \left(\frac{\lambda_i}{\lambda_i+H}\right)^q Vu_i,
 \qquad 0\le q<j.
 \tag{930.21}
$$
The second family consists, for every adapted vector $e$ above with $b>0$, of the tail projections of
$$
 \left(\frac{b^2}{b^2+H}\right)^q R_e,
 \qquad 0\le q<j.
 \tag{930.22}
$$
Keep both retained environmental components of each vector. Each family costs at most $4nj$ environmental directions. Keep the whole main environment. For each source write $A=\left(\begin{smallmatrix}A_M&X\\X^*&A_T\end{smallmatrix}\right)$ and keep both environmental components of $\operatorname{ran}X^*$, which costs at most $4n$ directions per label. Finally keep $\operatorname{ran}(TF)$ inside the tail, which costs at most $k$ directions. The resulting environmental projection $K_E$ contains $E$ and $F$ and commutes with $E$.

Compress the complement to one orthogonal flag by
$$
 \mathcal C_E(Z)=K_E ZK_E+\operatorname{Tr}((I-K_E)Z)|*\rangle\langle*|.
 \tag{930.23}
$$
Decode by inclusion of the kept space and send the flag to a fixed unit vector in the discarded environment. When the complement is zero omit the flag. These maps are CPTP and the decoder is isometric. Formula (930.4) follows by counting the directions just specified. The additional tail directions do not change either rational family or the main block.

This compression preserves the main blocks, all source cross blocks and the full retained matrix in the tail. It preserves the exact global retained pair and support inclusion. Hence $0\le\Delta'\le\Delta$. It commutes with environmental main-tail pinching. Affinity monotonicity from Lemma 927.2 yields
$$
 \|\sqrt{A'}-\sqrt{(A')^d}\|_2
 \le\|\sqrt A-\sqrt{A^d}\|_2\le L\sqrt\Delta.
 \tag{930.24}
$$
The pinched and Gibbs losses after compression are at most $\Delta'\le\Delta$. Repeating (930.7)–(930.14) after compression consequently gives their bounds in terms of the original $\Delta$. A bound by $L\sqrt{\Delta'}$ is not required.

Let $\iota$ denote the decoded joint inclusion and set
$$
 \mathscr E=SE_M-\iota S'E_M,\qquad S'=\sqrt{(1+s)B'}.
$$
Here $E_M$ is the joint main inclusion. Positivity gives $V\ker M=0$, and the original and compressed root columns at those kernel vectors are exactly zero. The $q=0$ vectors of (930.21) retain the entire bridge range. Every $R_e$ in (930.22), including its main defect, is therefore retained and equals the lift of $(H'-b^2)e$.

Each rational step solves $(z+H)y=zx$ for a strictly positive scalar $z$. Its input and solution lie in the kept joint space. Projection gives the compressed equation, whose solution is unique because $z+H'>0$. The flag is uncoupled and has zero component in these equations. Induction proves exact matching through degree $j-1$ in both families. The uniform degree-$(j-1)$ approximation with error $A_0/j$ to
$$
 \varphi(t)=\frac{\sqrt t}{\sqrt t+\sqrt{1-t}},\qquad 0\le t\le1,
$$
follows by substituting $t=(1+\cos\theta)/2$. The transformed function has bounded second derivative and finite endpoint first derivatives, so two integrations by parts bound its cosine coefficients by $C/q^2$. Truncating the cosine series gives the claimed polynomial error, with $j=1$ handled by a constant polynomial. Apply it to the exact identities
$$
 (S-\sqrt{\lambda_i})u_i=(S+\sqrt{\lambda_i})^{-1}Vu_i,
 \qquad (S-b)e=(S+b)^{-1}R_e.
$$
Since $\sqrt z/(\sqrt z+\sqrt x)=\varphi(z/(z+x))$, exact polynomial matching gives
$$
 \|\mathscr E u_i\|\le\frac{C\|Vu_i\|}{j\sqrt{\lambda_i}},\qquad
 \|\mathscr E e\|\le\frac{C\|R_e\|}{jb}\quad(b>0).
 \tag{930.25}
$$
The first estimate and (930.12), summed over at most $2n$ columns, imply
$$
 \|\mathscr E\|\le\|\mathscr E\|_2\le C\sqrt{nr}/j.
 \tag{930.26}
$$

For an adapted soft vector with $b>0$, multiply the first term on the last line of (930.19) by the second estimate in (930.25) and use (930.20). For its additive term use (930.26) and $r/s\le K$. If $b=0$, the first term vanishes and (930.26) alone suffices. We obtain
$$
 w(e)\|\mathscr E e\|\le C_n\sqrt\Delta/j.
 \tag{930.27}
$$
To complete an orthonormal main basis, use actual $Y$ eigenvectors in $I-F_0$. Such a vector has $Ye=be$ with $b\ge2\sqrt s$. Its low equation is
$$
 (b-B_L)L_0e=Z^*H_Me,
 \qquad b\ell\le2\|Z\|\alpha\le C\sqrt{s\Delta}\,\alpha.
 \tag{930.28}
$$
The weight bound (930.19) holds for these exact eigenvectors as well. The first estimate in (930.25), with $\lambda=b^2$, handles its additive weight by (930.12). For the remaining weight it is enough to bound $(\alpha+\ell/s)\|Ve\|$. The low contribution is bounded by $Cs\sqrt\Delta(\alpha+\ell/s)\ell\le2C\sqrt\Delta$ using (930.13). The high contribution with coefficient $\alpha$ is bounded by (930.14). For the other high contribution use (930.12), (930.10) and (930.28) to get
$$
 \frac\ell s\|VH_Me\|
 \le C\sqrt r\,\frac\ell s\big(b\alpha+\sqrt{s\Delta}\big)
 \le C\sqrt{r/s}\sqrt\Delta(\alpha^2+\ell)
 \le C\sqrt\Delta.
$$
Thus (930.27) holds on the entire combined orthonormal main basis whenever $\Delta\le\delta$. The construction of that basis and both rational families used reference data alone. The small-loss restriction was used to verify their estimates.

We now replace the exact sector-mass parts of the residual argument. Put
$$
 G=SD_s^{-1/2}\sqrt P,\qquad \bar G=S_0D_s^{-1/2}\sqrt P,
 \qquad R=GG^*,\quad\bar R=\bar G\bar G^*.
$$
The weighted root budget gives $\|G-\bar G\|_2\le C\sqrt\Delta$. Crucially, tail input columns have bounded normalized mass even though their retained matrix need not be $rD_s$:
$$
 \begin{aligned}
 \|GP_T\|_2^2=\|\bar G P_T\|_2^2
 &=\operatorname{Tr}\!\left(PD_s^{-1/2}(\operatorname{Tr}_{\rm env}N)D_s^{-1/2}\right)\\
 &\le\operatorname{Tr}\!\left(D_s^{-1/2}(\operatorname{Tr}_{\rm env}N)D_s^{-1/2}\right)
 \le2ar.
 \end{aligned}
 \tag{930.29}
$$
Here $P\le I$, the middle matrix is positive, and its trace uses only the two diagonal tail bounds. This calculation applies to both orientations of the amplitude factor and to both compressed factors. The complete factors have norm one because the global retained marginal is exactly $D_s$ in unnormalized coordinates. Hölder therefore bounds each tail Gram increment by $C\sqrt{r\Delta}$ and each quadratic main increment by $C\Delta$.

There is a direct estimate for the pinched source tail which uses no conditional entropy decomposition. Restrict the global pinched-pair amplitude estimate to its tail block:
$$
 \|\sqrt{A_T}-\sqrt P D_s^{-1/2}\sqrt N\|_2\le C\sqrt\Delta.
 \tag{930.30}
$$
Let $F_T=\sqrt P D_s^{-1/2}\sqrt N$. Then $F_T^*F_T=\bar R_T$ and $\|F_T\|_2\le\sqrt{2ar}$ by (930.29). The triangle inequality gives $\|\sqrt{A_T}\|_2\le\sqrt{2ar}+C\sqrt\Delta$. Schatten Hölder now proves
$$
 \begin{aligned}
 \|A_T-\bar R_T\|_1
 &\le(\|\sqrt{A_T}\|_2+\|F_T\|_2)
                    \|\sqrt{A_T}-F_T\|_2\\
 &\le C\big(\sqrt{r\Delta}+\Delta\big).
 \end{aligned}
 \tag{930.31}
$$
This includes zero tail mass and singular tail marginals. The same proof for the compressed pinched pair uses its loss at most $\Delta$ and its unchanged tail retained matrix. Its source tail mass can differ from $r$ as well.

The main linear Gram increment before adding its adjoint is
$$
 \mathcal L=UE_M D_s^{-1/2}P D_s^{-1/2}YE_M^*.
$$
Equations (930.7) and (930.10) replace $D_s^{-1/2}Y$ by $\widehat D^{1/2}$ at cost $C\Delta$ in trace norm. Equation (930.11) moves $P$ to the right at the same cost. The resulting term is
$$
 \mathcal L_0=UE_M D_s^{-1/2}\widehat D^{1/2}P E_M^*.
 \tag{930.32}
$$
The compressed replacements have the same bounds by (930.24). Since the main baseline is unchanged, their decoded difference contains $\mathscr E$ in place of $UE_M$. For a unit vector $e$ in the combined basis, the coefficient row has norm
$$
 \|P\widehat D^{1/2}D_s^{-1/2}e\|\le w(e).
$$
Summing at most $2n$ rank-one trace norms and using (930.27) yields
$$
 \|\mathcal L_0-\mathcal J(\mathcal L_0')\|_1
 \le C_n\sqrt\Delta/j\quad(\Delta\le\delta).
 \tag{930.33}
$$
The pinched main residual cancels exactly after decoding. The source cross blocks cancel exactly by construction. Add (930.31), its compressed version, the tail Gram increments, the quadratic main increments and (930.33) with its adjoint. This proves
$$
 E_{\rm res}\le C(j^{-1}+\sqrt r+\sqrt\Delta)\sqrt\Delta
 \quad(0\le\Delta\le\delta).
 \tag{930.34}
$$

For the absolute comparison use (930.26) with the physical input weight:
$$
 \|G_M-\iota G_M'\|_2\le C\sqrt{nr/s}/j\le C\sqrt n/j.
 \tag{930.35}
$$
The decoded factors are compared with auxiliary input columns embedded by the same isometry. Both tail factors have norm at most $\sqrt{2ar}$ by (930.29), so their difference has norm at most $2\sqrt{2ar}$. The resulting normalized purifications of $R$ and $\mathcal J(R')$ have squared distance at most $C(nj^{-2}+r)$. Their real overlap is at least $1-C(nj^{-2}+r)$, giving the asserted return fidelity and trace error $C(j^{-1}+\sqrt r)$ for bounded $n$. The source success Kraus operator is $K_E$. Since $K_E\ge F$,
$$
 \mathsf F(A,\mathcal J(A'))\ge\operatorname{Tr}(A K_E)\ge1-r.
$$
The first inequality also follows from entanglement fidelity of the decoded channel using this one Kraus operator. The fidelity trace bound gives source trace error at most $2\sqrt{1-(1-r)^2}\le C\sqrt r$. This proves the absolute residual estimate with constants independent of $L$.

The absolute bound extends (930.34) from $\Delta\le\delta$ to $\delta\le\Delta\le1$ after increasing $C$. Set $d=j^{-1}+\sqrt r$. For $d\le1$, use the relative bound when $\Delta\le d$ and the absolute bound when $\Delta>d$. They give $E_{\rm res}\le C\sqrt d\sqrt\Delta$ in both ranges. When $1<d\le2$, splitting at $\Delta=1$ gives the same result with a larger constant. Finally $\sqrt d\le j^{-1/2}+r^{1/4}$. The undivided inequalities include zero loss. Alternatively, Petz equality makes both residuals zero there.

If $r=0$, (930.2) and positivity give $N=V=0$, and support inclusion puts each source in the main space. Keeping the main environment is exact. All other kernel cases above were handled directly by positivity, actual square roots and strictly positive resolvent shifts. No positive joint spectral floor, inverse on a kernel or uniform-rank limiting argument was used. This proves the lemma. $\square$

**Theorem 930.2 (A coherent retained source supplies a common spectral main).** Fix $n_0,K,c_0>0$, a compact set $\mathcal K$ of faithful qubit densities and $\nu>0$. Let the original environmental splitting have main projection $E_0$ of rank $n\le n_0$, with $n\ge1$. Assume the physical reference identities of §929,
$$
 \begin{aligned}
 H&=(1+s)B,\quad D_s=\operatorname{diag}(1,s),\quad
 Q=D_s/(1+s),\quad\operatorname{Tr}_{\rm env}B=Q,\\
 \operatorname{Tr}_{\rm env}(E_0HE_0)&=(1-r)D_s,\qquad
 \operatorname{Tr}_{\rm env}((I-E_0)H(I-E_0))=rD_s,\\
 1-r&\ge c_0,\qquad 0\le r\le Ks.
 \end{aligned}
 \tag{930.36}
$$
There is no restriction on any of the four reference bridge directions or on retained coherence within either sector. All blocks can be singular and the full reference can be saturated.

Consider a fixed family of $m\ge1$ actual source densities, each supported on $B$, with retained marginal $P\in\mathcal K$ and original tail mass $r$. Assume for every label, in the displayed basis of $Q$,
$$
 |P_{HL}|\ge\nu.
 \tag{930.37}
$$
The original source cross blocks and main blocks are arbitrary. Then, for every integer $j\ge1$ and sufficiently small $s$, one environmental CPTP compressor and one isometric environmental decoder work for the family with environmental dimension
$$
 d_j\le2n+8nj+4nm+1.
 \tag{930.38}
$$
They preserve the exact retained marginals, have $0\le\Delta'\le\Delta$, and satisfy all residual and fidelity bounds in (930.5). Constants depend only on $n_0,K,c_0,\mathcal K,\nu$. They are independent of tail dimension, positive spectral floors, joint ranks, the losses and $m$. The absolute and fidelity constants can be chosen independently of $\nu$. The new main environment is selected from the reference alone and is common to all labels. Its sector retained matrices need not equal those in (930.36).

*Proof.* Use physical retained blocks on the entire environment and define
$$
 D_H=H_{HH},\qquad D_L=H_{LL}/s,\qquad
 D_{\rm av}=\frac{D_H+D_L}{2},\qquad S=\sqrt H.
 \tag{930.39}
$$
Both $D_H,D_L$ are density operators, since the exact global retained matrix of $H$ is $D_s$. They depend on the reference alone.

Fix one source for the estimates. The whole-reference Gibbs comparison in §913, with its gap paid by the actual loss as in (930.8), gives
$$
 \|P_HSP_L\|_2\le C\sqrt{s\Delta}.
 \tag{930.40}
$$
Let $H_{\rm ret}=\operatorname{diag}(H_{HH},H_{LL})$ denote the retained pinch, still acting on the whole environment. The same blockwise Powers–Størmer calculation used in (930.10) yields
$$
 \|(S-\sqrt{H_{\rm ret}})D_s^{-1/2}\|_2
 =\|D_s^{-1/2}(S-\sqrt{H_{\rm ret}})\|_2
 \le C\sqrt\Delta.
 \tag{930.41}
$$
Explicitly, if $S=\left(\begin{smallmatrix}U&Z\\Z^*&W\end{smallmatrix}\right)$, then $H_{HH}=U^2+ZZ^*$ and $H_{LL}=W^2+Z^*Z$. Each squared diagonal root error is at most $\|Z\|_2^2$, and each off-diagonal root block has that same squared norm. The retained weight costs at most $s^{-1}$ in the squared norm. Equation (930.40) gives (930.41) without a support inverse.

Put $T_D=\operatorname{diag}(\sqrt{D_H},\sqrt{D_L})$. The actual-pair amplitude comparison and (930.41) imply
$$
 \|\sqrt A-\sqrt P T_D\|_2\le C\sqrt\Delta.
 \tag{930.42}
$$
Taking adjoints and using self-adjointness of $\sqrt A$ gives $\|[\sqrt P,T_D]\|_2\le C\sqrt\Delta$. The exact two-by-two block calculation is
$$
 \|[\sqrt P,T_D]\|_2^2
 =2|(\sqrt P)_{HL}|^2\|\sqrt{D_H}-\sqrt{D_L}\|_2^2.
 \tag{930.43}
$$
For any qubit density, Cayley–Hamilton for $\sqrt P$ gives
$$
 P_{HL}=(\operatorname{Tr}\sqrt P)(\sqrt P)_{HL},\qquad
 \operatorname{Tr}\sqrt P\le\sqrt2.
$$
Thus $|(\sqrt P)_{HL}|\ge\nu/\sqrt2$, and
$$
 \|\sqrt{D_H}-\sqrt{D_L}\|_2\le C_\nu\sqrt\Delta.
 \tag{930.44}
$$
This estimate is labelwise with the same reference densities and a uniform constant.

Operator concavity of the square root gives
$$
 \sqrt{D_{\rm av}}\ge\frac{\sqrt{D_H}+\sqrt{D_L}}2.
$$
Multiplying by either positive $\sqrt{D_X}$ and taking the trace yields
$$
 \operatorname{Tr}(\sqrt{D_X}\sqrt{D_{\rm av}})
 \ge\frac{1+\operatorname{Tr}(\sqrt{D_H}\sqrt{D_L})}{2}
 \quad(X=H,L).
$$
As all three densities have trace one, it follows that
$$
 \|\sqrt{D_X}-\sqrt{D_{\rm av}}\|_2^2
 \le\tfrac12\|\sqrt{D_H}-\sqrt{D_L}\|_2^2.
$$
Combining this with (930.42) and $\|\sqrt P\|\le1$ proves
$$
 \|\sqrt A-\sqrt P\otimes\sqrt{D_{\rm av}}\|_2
 \le C_\nu\sqrt\Delta.
 \tag{930.45}
$$

Choose $E$ to be a rank-$n$ projection onto the top $n$ environmental eigenvalues of $D_{\rm av}$. At a degeneracy choose a fixed reducing rank slice. Zero eigenspaces can be used to complete the rank. This is a reference-only choice. From the original exact sector traces,
$$
 \operatorname{Tr}((I-E_0)D_H)=\operatorname{Tr}((I-E_0)D_L)=r.
$$
The Ky Fan variational principle therefore gives
$$
 \operatorname{Tr}((I-E)D_{\rm av})\le r,\qquad
 \operatorname{Tr}((I-E)D_H)\le2r,\qquad
 \operatorname{Tr}((I-E)D_L)\le2r.
 \tag{930.46}
$$
The last two inequalities use positivity and $D_X\le2D_{\rm av}$. For the new environmental splitting $E\oplus(I-E)$, its tail block $N$ thus satisfies
$$
 \operatorname{Tr}N_{HH}\le2r,\qquad
 \operatorname{Tr}N_{LL}\le2sr.
 \tag{930.47}
$$
In particular $\|N\|\le2(1+s)r$. Environmental pinching preserves the global retained pair even when its individual sector retained matrices have nonzero coherences.

It remains to verify the source hypothesis for this new splitting. The product root in (930.45) commutes with $E$, because $E$ reduces $D_{\rm av}$. Let $\mathcal P_E$ be environmental pinching and put $W=\sqrt A$. Orthogonal projection in Hilbert–Schmidt space gives
$$
 \|W-\mathcal P_E(W)\|_2\le C_\nu\sqrt\Delta.
$$
Write $W=\left(\begin{smallmatrix}U_A&Z_A\\Z_A^*&V_A\end{smallmatrix}\right)$ in the new environmental order. Then $A_M=U_A^2+Z_AZ_A^*$ and $A_T=V_A^2+Z_A^*Z_A$. Powers–Størmer bounds each diagonal squared root error by $\|Z_A\|_2^2$. Adding the two off-diagonal blocks gives
$$
 \|\sqrt A-\sqrt{A^d}\|_2^2
 \le4\|Z_A\|_2^2
 =2\|W-\mathcal P_E(W)\|_2^2
 \le C_\nu\Delta.
 \tag{930.48}
$$
Consequently the same new projection $E$ satisfies (930.3) for every label with one constant $L=C_\nu$. The argument never assumes a small original source cross block.

Apply Lemma 930.1 with $a=2$ and with protected projection $F=E_0$, whose rank is $n$ and whose source success mass is exactly $1-r$. The lemma keeps the projection of $\operatorname{ran}E_0$ into the new tail, adding at most $n$ dimensions. Thus the kept space contains the original main environment, even though the grouping uses the new main environment. This gives (930.38) and the source fidelity $1-r$. The return fidelity and absolute constants in that lemma are independent of its coherence constant, hence can be chosen independently of $\nu$. The remaining estimates follow from (930.47)–(930.48).

When $r=0$, positivity and the original exact zero tail mass place both reference and sources in the original main environment, and identity compression is exact. For $r>0$, exact kernels of $D_H,D_L,D_{\rm av},M,N$ and $H$ cause no extra restriction. The proof uses actual square roots, reducing spectral slices and positive resolvent shifts. All sources retain their actual support inclusion throughout compression. This completes the proof. $\square$

**Corollary 930.3 (Strict scores and common finite-copy experiments for coherent retained sources).** Under Theorem 930.2 put $a_j=C(j^{-1/2}+r^{1/4})$. Whenever $\Delta>0$ and $\|A-R\|_1/\sqrt\Delta>a_j$, one has $\Delta'>0$ and
$$
 \frac{\|A'-R'\|_1}{\sqrt{\Delta'}}
 \ge\frac{\|A-R\|_1}{\sqrt\Delta}-a_j.
 \tag{930.49}
$$
For each fixed $q\ge0$ and $\eta>0$, every squared score at least $q+\eta$ transfers to a squared score strictly above $q+\eta/2$ by choosing a fixed $j$ and then taking $r,s$ small. The common environmental dimension is bounded by (930.38). For every integer $\ell\ge1$, the source and actual-return experiments, separately or jointly as labels, admit the common channels $\mathcal C^{\otimes\ell}$ and $\mathcal J^{\otimes\ell}$ in both directions with normalized trace error at most
$$
 \sqrt{1-\big(1-C(r+j^{-2})\big)_+^{2\ell}}.
 \tag{930.50}
$$

*Proof.* Isometric decoding preserves trace norms. The residual comparison and the strict hypothesis give
$$
 \|A'-R'\|_1\ge\|A-R\|_1-a_j\sqrt\Delta>0.
$$
Petz equality at zero loss excludes $\Delta'=0$. Division by $\sqrt{\Delta'}\le\sqrt\Delta$ gives (930.49). Choose $a>0$ with $\sqrt{q+\eta}-a>\sqrt{q+\eta/2}$, then choose $j$ and small $r$ so that $a_j<a$. This proves the strict squared-score assertion for the same finite family.

The fidelities in (930.5), multiplicativity of root fidelity and $\tfrac12\|\rho-\sigma\|_1\le\sqrt{1-\mathsf F(\rho,\sigma)^2}$ give (930.50) in the decoded direction. In the compressed direction the sources are mapped exactly. Each compressed reference is block diagonal between the kept environment and its flag. Its root and its actual ordinary Petz return have the same block structure. Compression after decoding fixes such a return, so fidelity monotonicity gives
$$
 \mathsf F(\mathcal C(R),R')\ge\mathsf F(R,\mathcal J(R')).
$$
Tensoring proves the same bound in this direction. All maps are common to all labels. $\square$

The quantitative retained coherence supplies (930.44), which selects a common approximately product root and thereby a new environmental main. The fixed bound on $n$ controls the number of grouped columns and the constants after their summation. The proof makes no uniform assertion as $|P_{HL}|$ approaches zero or as $n$ becomes unbounded. Proposition 927.4 retains its individual-column conclusion and Proposition 928.1 retains its isometric decoder obstruction. This section is a manuscript deduction from the pinned source and the supplied derivation. Its conclusions concern actual ordinary Petz returns and actual finite-parameter losses. Formalization and freezing remain with the main repository.

## 追加锚（本行以下为增补区）
## 931. Bounded-main compression with unrestricted source coherence

The prior manuscript is Continuation XII at Theory revision `2d3a56d615bd8ae0c13b14a981a73d27287820d2`. We use the supported amplitude estimate in the proof of §909, Theorem 913.1, the scalar rational approximation of §921, and the absolute compression argument of §§926 and 929. We also use the same-turn §930 derivation in `petz-coherent-source-compression-derivation.txt` as a stated dependency: for every fixed $\nu>0$, arbitrary supported sources with $|P_{HL}|\ge\nu$ admit common projection–erasure compression with environmental dimension at most $2n+8nj+4nm+1$ and decoded residual error $C_\nu(j^{-1/2}+r^{1/4})\sqrt\Delta$. Its reference-selected main space has rank at most $n$. Its construction keeps the original main space, is stable under adding kept environmental directions, and gives the absolute and fidelity bounds stated below. This dependency concerns arbitrary original source coherence. The proof here supplies the missing uniform treatment as $P_{HL}$ tends to zero.

All spaces are finite dimensional, all norms are unnormalized, and logarithms are natural. Retained operators are lifted by the environmental identity. Root fidelity is $\mathsf F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$.

**Theorem 931.1 (Unrestricted coherence in the physical bounded-main chart).** Fix $n_0,K_0<\infty$, $c_0>0$, a compact set $\mathcal K$ of faithful qubit densities, and $m\ge1$. Let the environment be $\mathcal E_M\oplus\mathcal E_T$, with $1\le n=\dim\mathcal E_M\le n_0$, and put
$$
 D_s=\operatorname{diag}(1,s),\qquad Q=D_s/(1+s),\qquad
 H=(1+s)B=\begin{pmatrix}M&V^*\\V&N\end{pmatrix}\ge0.
 \tag{931.1}
$$
Assume $0<s<1$, $c=1-r\ge c_0$, $0\le r\le K_0s$, and the exact physical identities
$$
 \operatorname{Tr}_{\rm env}M=cD_s,\qquad
 \operatorname{Tr}_{\rm env}N=rD_s.
 \tag{931.2}
$$
Allow arbitrary retained coherence of $M$, arbitrary tail coherence, all four blocks $P_{T,\mu}VP_{M,\nu}$, exact kernels, and saturated $B$. Let $A_1,\ldots,A_m$ be any densities supported on $B$ with
$$
 \operatorname{Tr}(A_\ell)_M=c,\qquad
 \operatorname{Tr}(A_\ell)_T=r,\qquad
 \operatorname{Tr}_{\rm env}A_\ell=P_\ell\in\mathcal K.
 \tag{931.3}
$$
There is no condition on their environmental cross blocks or on the loss caused by pinching them. Define
$$
 R_\ell=\sqrt H D_s^{-1/2}P_\ell D_s^{-1/2}\sqrt H,\qquad
 \Delta_\ell=D(A_\ell\Vert B)-D(P_\ell\Vert Q).
$$
For every $a>0$ there are $j\ge1$ and $r_0,s_0>0$, depending only on $a,n_0,K_0,c_0,\mathcal K$, such that for $r\le r_0$ and $s\le s_0$ one environmental CPTP compressor $\mathcal C$ and one isometric environmental decoder $\mathcal J$ work for the whole family. Their compressed environmental dimension satisfies
$$
 d\le5n+14nj+4nm+1,\qquad \dim\mathcal H'=2d.
 \tag{931.4}
$$
Writing $A_\ell'=\mathcal C(A_\ell)$, $B'=\mathcal C(B)$, $R_\ell'=\mathcal R_{B'}(P_\ell)$ and $\Delta_\ell'=D(A_\ell'\Vert B')-D(P_\ell\Vert Q)$, both retained marginals and the original main and tail identities and masses are exact, and
$$
 0\le\Delta_\ell'\le\Delta_\ell,\qquad
 \|(A_\ell-R_\ell)-\mathcal J(A_\ell'-R_\ell')\|_1
       \le a\sqrt{\Delta_\ell}.
 \tag{931.5}
$$
The same maps satisfy, with a uniform constant $C$,
$$
 \begin{aligned}
 \|(A_\ell-R_\ell)-\mathcal J(A_\ell'-R_\ell')\|_1
       &\le C(j^{-1}+\sqrt r),\\
 \mathsf F(A_\ell,\mathcal J(A_\ell'))&\ge1-r,\\
 \mathsf F(R_\ell,\mathcal J(R_\ell'))&\ge1-C(r+j^{-2}).
 \end{aligned}
 \tag{931.6}
$$
There is no lower bound on a positive reference eigenvalue, no restriction on the rate at which the actual losses vanish, and no dependence on tail dimension.

*Proof.* We first construct a compressor for labels with small $b=|P_{HL}|$. Constants denoted by $C$ depend only on the fixed chart data. Constants $C_n$ may also depend on $n_0$. Fix one label for estimates and write $\Delta=\Delta_\ell$, $P=P_\ell$, $A=A_\ell$. In retained block order put
$$
 S=\sqrt H=\begin{pmatrix}U&Z\\Z^*&W\end{pmatrix},\qquad
 Y=\sqrt{H_{HH}},\qquad W_0=\sqrt{H_{LL}},\qquad
 T=W_0/\sqrt s,
$$
$$
 D_H=Y^2=H_{HH},\qquad D_L=T^2=H_{LL}/s,\qquad
 F=SD_s^{-1/2},\qquad F_0=\operatorname{diag}(Y,T).
$$
Both $D_H,D_L$ have trace one, and each has trace $r$ outside the original main environment. In particular $\|Y\|,\|T\|\le1$.

The supported Gibbs identity gives $\Delta=D(A\Vert Z_B/\operatorname{Tr}Z_B)-\log\operatorname{Tr}Z_B$, where $Z_B$ is the supported Gibbs operator of §913. Thus its mass-one Gibbs gap is at most $\Delta$. Theorem 913.1 and the amplitude estimate of §909 give
$$
 \|Z\|_2\le C\sqrt{s\Delta},\qquad
 \|\sqrt A-F\sqrt P\|_2\le C\sqrt\Delta.
 \tag{931.7}
$$
For example $Y^2-U^2=ZZ^*$. Powers–Størmer gives $\|Y-U\|_2^2\le\operatorname{Tr}ZZ^*$, and similarly $\|W_0-W\|_2^2\le\operatorname{Tr}Z^*Z$. Adding the four retained blocks yields
$$
 \|F-F_0\|_2\le C\sqrt\Delta,\qquad
 \|\sqrt A-F_0\sqrt P\|_2\le C\sqrt\Delta.
 \tag{931.8}
$$
Comparison with the adjoint through $\sqrt A$ bounds $\|[F_0,\sqrt P]\|_2$ by $C\sqrt\Delta$. For a qubit,
$P_{HL}=(\operatorname{Tr}\sqrt P)(\sqrt P)_{HL}$ and $\operatorname{Tr}\sqrt P\le\sqrt2$. Consequently
$$
 b\|Y-T\|_2\le C\sqrt\Delta.
 \tag{931.9}
$$
This is an undivided inequality, including $b=0$.

Let $E_H,E_L$ be reducing spectral projections onto the $n$ largest eigenvalues of $D_H,D_L$, respectively. If the environment has dimension $n$, take its identity. Degeneracies can be split within the eigenspace. Ky Fan's inequality and the original main projection imply
$$
 \operatorname{Tr}(1-E_H)D_H\le r,\qquad
 \operatorname{Tr}(1-E_L)D_L\le r.
 \tag{931.10}
$$
In particular the norms of $Y(1-E_H)$ and $T(1-E_L)$ are at most $\sqrt r$, both in operator norm and Hilbert–Schmidt norm.

Here is the exact compression mechanism used throughout. For a kept environmental projection $\Pi$, containing the original main and all directions specified below, set
$$
 \mathcal C_E(X)=\Pi X\Pi+
     \operatorname{Tr}((1-\Pi)X)|*\rangle\langle*|.
 \tag{931.11}
$$
Decode the kept space by inclusion and the flag by a fixed unit vector in the discarded space. If there is no discarded space, omit the flag. Write $\iota$ for the joint isometry of this decoder. The compressor preserves retained marginals. Since $\Pi$ contains the original main, it also preserves (931.2) and (931.3). Support inclusion follows by applying the positive map to $A\le uB$ for some finite $u$, and entropy DPI proves $0\le\Delta'\le\Delta$. The compressed reference, its square root, and its return are block diagonal between kept space and flag. On that block diagonal algebra $\mathcal C\mathcal J$ is the identity. We only use this identity there.

For the compressed pair define $S',Y',T',D_H',D_L',Z'$ in the same way. Here $D_X'=\mathcal C_E(D_X)$ for $X=H,L$. Since $E_X$ is kept and reduces $D_X$, it is an exact reducing piece of $D_X'$ with its original root. Its complementary positive trace is at most $r$, including the flag. Equations (931.7)–(931.10) hold for the compressed pair with the original $\Delta$ as upper bound. All subsequent estimates use this convention.

We specify the rational vectors and their exactness before comparing returns. The scalar function
$$
 \varphi(t)=\frac{\sqrt t}{\sqrt t+\sqrt{1-t}}
$$
has a degree at most $j-1$ polynomial approximation with uniform error $C/j$, as proved in §921 by cosine coefficients of order $k^{-2}$. Hence $u/(\sqrt x+u)=\varphi(u^2/(u^2+x))$ has that error uniformly for every $u>0$ and $x\ge0$. If $v$ and the vectors $(u^2/(u^2+D))^kv$, $0\le k<j$, are kept, each resolvent step solves $(u^2+D)y=u^2x$. Projection gives the same compressed equation. The flag is uncoupled and its input is zero. Uniqueness proves exact matching of these rational powers. This remains true after adding any further kept directions. It also holds for joint $H$ if both retained environmental components of the vectors are kept.

First compare the part of the return linear in $P_d=\operatorname{diag}(p,q)$, where $p=P_{HH}$ and $q=P_{LL}$. Put
$$
 R_d=S\operatorname{diag}(p,q/s)S,\qquad
 L_d=\operatorname{diag}(pH_{HH},qH_{LL}/s).
$$
The latter transports exactly: $\mathcal C(L_d)=L_d'$. The diagonal blocks of $R_d-L_d$ are $(q/s-p)ZZ^*$ and $(p-q/s)Z^*Z$, of total trace norm at most $C\Delta$. Its high-low block is
$$
 pUZ+(q/s)ZW.
 \tag{931.12}
$$
Here $\|pUZ\|_1\le C\sqrt{s\Delta}$, and replacing $W$ by $W_0$ costs $C\Delta$. The part $ZW_0(1-E_L)$ has trace norm at most $Cs\sqrt{r\Delta}$ by (931.7) and (931.10). These estimates also hold after compression.

It remains to compare $ZW_0E_L$. The identity $H_{HL}=UZ+ZW$ gives
$$
 T_e^{\rm err}:=H_{HL}-YZ-ZW_0,\qquad
 \|T_e^{\rm err}\|_2\le C s\Delta.
 \tag{931.13}
$$
The superscript denotes one operator, independent of $e$. Indeed its two terms are $(U-Y)Z$ and $Z(W-W_0)$, each bounded by $\|Z\|_2^2$. For an orthonormal eigenbasis $e$ of $E_L$ with $W_0e=we$, $w>0$, the vector $wZe$ differs from
$$
 w(Y+w)^{-1}H_{HL}e
 \tag{931.14}
$$
by at most $Cs\Delta$. The component of (931.14) in $E_H$ transports exactly. For its other component put $v=(1-E_H)H_{HL}e$. Using (931.13), $Y(1-E_H)$ of norm at most $\sqrt r$, $w\le\sqrt s$, and $r\le K_0s$ gives
$$
 \|v\|\le(\sqrt r+w)\|Ze\|+Cs\Delta
          \le Cs\sqrt\Delta\quad(\Delta\le1).
 \tag{931.15}
$$
Keep the environmental vectors
$$
 \left(\frac{w^2}{w^2+D_H}\right)^kv,\qquad 0\le k<j.
 \tag{931.16}
$$
They lie in $1-E_H$. In particular $v$ is kept, so its compressed version is exactly $(1-E_H)H_{HL}'e$. The rational matching just proved compares (931.14) and its decoded compressed version to error at most $C\|v\|/j$. Zero $w$ contributes zero to $ZW_0E_L$ and requires no vector. Summing over at most $n$ columns and dividing by $s$, as in (931.12), proves
$$
 \|\mathcal C(R_d)-R_d'\|_1
 \le C_n(j^{-1}+\sqrt s+\sqrt r+\sqrt\Delta)\sqrt\Delta
 \quad(\Delta\le1).
 \tag{931.17}
$$
To see explicitly why comparison of columns suffices, subtract the exactly transported $L_d$, discard the already bounded diagonal and off-diagonal terms, and compare the remaining kept-input finite-rank operator $ZW_0E_L$ after decoding. Contractivity of $\mathcal C$ and $\mathcal C\mathcal J=\mathrm{id}$ on the compressed block diagonal algebra give (931.17). This avoids any assertion that the original full return transports linearly.

Next write $P_o=P-P_d$, $z=P_{HL}$, and $R_o=FP_oF^*$. Since $\|F\|_2=\|F_0\|_2=\sqrt2$, (931.8) gives
$$
 \|R_o-F_0P_oF_0\|_1\le Cb\sqrt\Delta.
 \tag{931.18}
$$
The high-low block of $F_0P_oF_0$ is $zYT$. Decompose its environmental product as
$$
 YT=YE_HT+D_H(1-E_H)+Y(1-E_H)(T-Y).
 \tag{931.19}
$$
The middle term transports exactly because $E_H$ is a kept reducing piece. The last term, multiplied by $b$, has trace norm at most $C\sqrt{r\Delta}$ by (931.9)–(931.10), also after compression.

For the first term use its adjoint $TE_HY$. Take $Ye=ue$ in $E_H$, with $u>0$, and put $v_e=(D_L-u^2)e=(D_L-D_H)e$. Keep
$$
 \left(\frac{u^2}{u^2+D_L}\right)^kv_e,\qquad 0\le k<j.
 \tag{931.20}
$$
Their compressed input is exactly $(D_L'-u^2)e$. The identity
$$
 u(T-u)e=u(T+u)^{-1}v_e
$$
and the same scalar approximation compare $uTe$ with its decoded compressed vector to error at most $C\|v_e\|/j$. If $u=0$, its weighted column of $TE_HY$ is zero. Finally
$$
 \|D_L-D_H\|_2
 =\|T(T-Y)+(T-Y)Y\|_2\le2\|T-Y\|_2.
$$
Summing at most $n$ columns, multiplying by $b$, and using (931.9) proves from (931.18)–(931.20)
$$
 \|\mathcal C(R_o)-R_o'\|_1
 \le C_n(b+j^{-1}+\sqrt r)\sqrt\Delta.
 \tag{931.21}
$$
No division by $b$ has occurred. The identical proof covers $b=0$.

We now control the actual residual $K=A-R$, including arbitrary source coherence. Let $P_T$ denote the original joint environmental tail projection. The exact sector identities and (931.8) imply
$$
 \|P_TF_0\sqrt P\|_2\le\sqrt{2r},\qquad
 \|P_TF\sqrt P\|_2\le C(\sqrt r+\sqrt\Delta),\qquad
 \|P_T\sqrt A\|_2=\sqrt r.
$$
Apply Schatten Hölder to the difference of the two tail-output Grams, using (931.7). This proves
$$
 \|K_{TT}\|_1\le C(\sqrt{r\Delta}+\Delta).
 \tag{931.22}
$$
For each small-$b$ label keep both environmental components of $\operatorname{ran}K_{TM}$, at most $4n$ directions. The original main and the cross blocks of $K$ then survive decoding exactly. The remaining Hermitian operator is supported in the original tail, and trace contractivity gives
$$
 \|K-\mathcal J\mathcal C(K)\|_1\le2\|K_{TT}\|_1.
$$
Since $A'-R'=\mathcal C(K)+\mathcal C(R)-R'$, (931.17), (931.21) and (931.22) yield
$$
 E:=\|K-\mathcal J(A'-R')\|_1
 \le C_n(b+j^{-1}+\sqrt s+\sqrt r+\sqrt\Delta)\sqrt\Delta
 \quad(0\le\Delta\le1).
 \tag{931.23}
$$

Add one reference-only rational family to secure an absolute estimate for these same maps. For each positive eigenpair $Me_i=\lambda_i e_i$, keep both environmental components of the tail projections of
$$
 \left(\frac{\lambda_i}{\lambda_i+H}\right)^kVe_i,
 \qquad 0\le k<j.
 \tag{931.24}
$$
This costs at most $4nj$ directions. Positivity gives $V\ker M=0$ and
$$
 \|Ve_i\|\le\sqrt{\lambda_i\|N\|},\qquad
 \|N\|\le(1+s)r.
$$
The exact identity $(S-\sqrt{\lambda_i})e_i=(S+\sqrt{\lambda_i})^{-1}Ve_i$ and the matched rational powers imply
$$
 \|Se_i-\iota S'e_i\|\le C\sqrt r/j.
 \tag{931.25}
$$
Kernel columns are zero for both roots. Thus the Hilbert–Schmidt error over all main columns is at most $C\sqrt{nr}/j$. Weighting their input by $D_s^{-1/2}\sqrt P$ costs at most $s^{-1/2}$, giving $C\sqrt{nr/s}/j\le C_n/j$. Both tail-input factors have squared norm exactly $r$: for instance
$$
 \|SD_s^{-1/2}\sqrt P\,P_T\|_2^2
 =\operatorname{Tr}(PD_s^{-1/2}ND_s^{-1/2})=r.
$$
The compressed identity is identical. Embed its auxiliary input space by the same isometry and compare the normalized return purifications. Their squared distance is at most $C_n(r+j^{-2})$. Hence their root fidelity is at least $1-C_n(r+j^{-2})$, and their trace distance is at most $C_n(\sqrt r+j^{-1})$. The kept-projection Kraus operator has source success mass at least $c$, giving $\mathsf F(A,\mathcal J(A'))\ge c$ and source trace distance at most $2\sqrt{1-c^2}$. These facts prove (931.6) for the small-$b$ maps without a source coherence assumption.

Put $d=j^{-1}+\sqrt r$. If $d\le1$, split at $\Delta=d$. Equation (931.23) below that point and the absolute bound above it give
$$
 E\le C_n\bigl(b+\sqrt s+j^{-1/2}+r^{1/4}\bigr)\sqrt\Delta
 \quad(\Delta\ge0).
 \tag{931.26}
$$
For $1<d\le2$, split at $\Delta=1$ and enlarge the same constant. All estimates are undivided at zero loss. The kept space so far has dimension at most
$$
 3n+6nj+4nm+1.
 \tag{931.27}
$$
Indeed the original main costs $n$, $E_H,E_L$ cost at most $2n$, (931.16) and (931.20) each cost at most $nj$, (931.24) costs $4nj$, and residual cross spans cost $4n$ per label. Every reference direction here depends only on $B$, its original splitting and $j$. Every comparison was proved for arbitrary extra kept directions.

To finish uniformly over all retained source coherences, choose $\nu>0$ so that the $C_n b$ term in (931.26) is below $a/3$ whenever $b\le\nu$. Apply the small-$b$ construction to those labels. For labels with $b>\nu$ apply the stated §930 dependency. Use one kept environmental space containing both reference constructions and the requisite label cross spans, with a single erasure flag. For §930 the kept space contains its reference-selected main projection and the original main. Any enlargement therefore splits orthogonally into that new main and its complement, so its projected resolvent equations and estimates remain valid. The same stability was verified above for the small-$b$ construction. Counting the union by the sum of the two bounds, and using that the two label groups are disjoint, gives the safe bound (931.4).

For the large-$b$ labels the error coefficient is at most $C_\nu(j^{-1/2}+r^{1/4})$. For the other labels it is bounded by (931.26). First fix $j$ sufficiently large for both coefficients, then fix $r_0,s_0$ sufficiently small. This proves (931.5) simultaneously for every label and every actual loss. The absolute proof (931.24)–(931.25), or its identical original-main family in §930, gives (931.6) on this same union. If $r=0$, positivity and (931.3) remove all original tail and cross blocks, and the identity on the original main proves the conclusions directly. All nonzero resolvent shifts above are strictly positive. Zero root weights were omitted explicitly. Gibbs and amplitude estimates were used on actual supports. This completes the proof, including exact kernels. $\square$

**Corollary 931.2 (Strict score transfer and common finite-copy comparison).** Under Theorem 931.1, for a label with $\Delta_\ell>0$ and $\|A_\ell-R_\ell\|_1/\sqrt{\Delta_\ell}>a$, one has $\Delta_\ell'>0$ and
$$
 \frac{\|A_\ell'-R_\ell'\|_1}{\sqrt{\Delta_\ell'}}
 \ge\frac{\|A_\ell-R_\ell\|_1}{\sqrt{\Delta_\ell}}-a.
 \tag{931.28}
$$
Thus for every fixed $q\ge0$ and $\eta>0$, every squared score at least $q+\eta$ transfers to a squared score strictly above $q+\eta/2$, in the bounded dimension (931.4). For $k\ge1$ copies, sources and actual returns, separately or together as a fixed label family, admit the common channels $\mathcal C^{\otimes k}$ and $\mathcal J^{\otimes k}$ in both directions with normalized trace error at most
$$
 \sqrt{1-\bigl(1-C(r+j^{-2})\bigr)_+^{2k}}.
 \tag{931.29}
$$

*Proof.* Isometric decoding preserves trace norm. The triangle inequality in (931.5) makes the compressed residual nonzero under the stated hypothesis. Petz equality therefore excludes $\Delta_\ell'=0$, and $\Delta_\ell'\le\Delta_\ell$ proves (931.28). Choose $a<\sqrt{q+\eta}-\sqrt{q+\eta/2}$. For the decoded experiment use (931.6), multiplicativity of root fidelity, and $\frac12\|\rho-\sigma\|_1\le\sqrt{1-\mathsf F(\rho,\sigma)^2}$. In the compressed experiment sources are exact, and $\mathcal C\mathcal J(R_\ell')=R_\ell'$ because the return is block diagonal between kept space and flag. Fidelity monotonicity gives the same return bound in that direction. Tensoring proves (931.29). $\square$

The removed hypothesis is precisely the source pinching-loss condition of §929 within (931.1)–(931.3). The bounded original main dimension, matched original masses, $r\le K_0s$, compact faithful retained source set, finite label family and isometric decoder remain part of the physical scope. Proposition 927.4 still excludes the individual-eigenvector relative estimate it addresses. Proposition 928.1 still obstructs a dimension bound independent of main rank for isometric residual reconstruction. This theorem supplies no value for the unrestricted global constant $C(2)$.

## 追加锚（本行以下为增补区）


## 932. Two rare quantum labels in the bounded-main physical chart

This append is based on Theory revision `f9b05087824dc579bbd8bc4a38a39b4ae5fb764d`. It uses the physical chart and ordinary Petz convention of §931, the active bridge of §920, and the inherited Hermitian expander and complex-matrix commutator gap of Continuation IV §367. The expander construction and its authorship remain with the sources cited there. The uniform square-root estimate below is also derived explicitly, following `petz-expander-finite-copy-independent-proof-audit.txt`. This section combines those inputs with the two-sign construction in `petz-two-rare-quantum-labels-derivation.txt`.

All traces are ordinary, unnormalized matrix traces, all logarithms are natural, and all spaces are finite dimensional. Write
$$
 \operatorname{Aff}(X,Y)=\operatorname{Tr}\sqrt X\sqrt Y
$$
for the square-root affinity of densities. This affinity is multiplicative and nondecreasing under CPTP maps. It is the Hilbert–Schmidt inner product of the positive square roots. Trace errors below include the factor $1/2$.

**Theorem 932.1 (Binary rare-window obstruction).** Fix $0<a<1$. Take an unbounded sequence of available environmental dimensions $d$ from IV §367, with inherited involutions $S_d$ on $\mathbb C^2\otimes\mathbb C^d$ and block gap $\gamma>0$. Decrease $\gamma$ if necessary so that $\kappa=\gamma/8<1$. Fix $0<\varepsilon<\kappa$ and put
$$
\begin{aligned}
 h(\varepsilon)&=\frac{1+\varepsilon}{2}\log(1+\varepsilon)
                 +\frac{1-\varepsilon}{2}\log(1-\varepsilon),\\
 I(a,1)&=\int_0^\infty\frac{du}{(1+u)^2(a+u)},\\
 D_*&=(1-a)h(\varepsilon)+\frac a2 I(a,1),\\
 u&=1-\sqrt{1-\varepsilon^2},\qquad
 v=\frac{\varepsilon^2(1-\kappa)}{2(1-\varepsilon)}.
\end{aligned} \tag{932.1}
$$
Then $0<v<\varepsilon^2/2<u<1$ and $D_*>0$. There are faithful references $B$ and exactly two faithful sources $A_+,A_-$ in the physical chart (931.1)–(931.3), with original main dimension $n=1$, $r=s\downarrow0$, retained sources $P=I_2/2$, and independently growing tail dimension $d+1$. Their actual ordinary Petz returns coincide at $R$. Their true losses are exactly equal for every $r,d$ and satisfy
$$
 \Delta_+=\Delta_-=: \Delta_r,\qquad
 \frac{\Delta_r}{r}\longrightarrow D_*,\qquad
 \frac{\|A_\pm-R\|_1}{\sqrt r}
 \longrightarrow\frac{\sqrt a}{1+\sqrt a}. \tag{932.2}
$$
In particular their ordinary squared scores converge to the positive constant
$$
 \frac{\|A_\pm-R\|_1^2}{\Delta_r}
 \longrightarrow \frac{a}{(1+\sqrt a)^2D_*}. \tag{932.3}
$$
A degree-one projection–erasure compressor with environmental dimension three identifies the two source labels exactly. Its actual compressed loss is the common bridge loss defined below, and its decoded residual error is $O(r)=o(\sqrt{\Delta_r})$.

For $N\ge1$, allow different environmental CPTP encoders $\Lambda_i$ on the individual copies, with output environmental dimensions $k_i\le d/2$. They can depend on $r,d,N$ and on the entire binary family. The retained qubits are untouched. Let $\mathcal E_N=\bigotimes_{i=1}^N(\mathrm{id}_2\otimes\Lambda_i)$ and define the reverse deficiency
$$
 \eta_N(\mathcal E_N)=\inf_{\mathcal D_N}\max_{\theta\in\{+,-\}}
 \frac12\left\|A_\theta^{\otimes N}
       -\mathcal D_N\mathcal E_N(A_\theta^{\otimes N})\right\|_1, \tag{932.4}
$$
where $\mathcal D_N$ is any joint CPTP decoder on all compressed systems. With $p_r=(1-a)r$, uniformly over all these encoders,
$$
 \eta_N(\mathcal E_N)\ge\frac18
 \left[(1-p_rv)^N-(1-p_ru)^N\right]^2. \tag{932.5}
$$
Consequently, whenever $Nr\to\lambda\in(0,\infty)$,
$$
 N\Delta_+=N\Delta_-\longrightarrow\lambda D_*,\qquad
 \liminf\inf_{\mathcal E_N}\eta_N(\mathcal E_N)
 \ge\frac18\left[e^{-(1-a)\lambda v}-e^{-(1-a)\lambda u}\right]^2>0.
 \tag{932.6}
$$
Every fixed environmental cap is included once $d$ is sufficiently large. The forward deficiency for each chosen encoded experiment is zero.

*Proof.* We first establish the dimension-uniform mark estimate. Relabel the environmental dimension in IV §367 as $d$. Its inherited input is
$$
\begin{gathered}
 S_d=S_d^*,\qquad S_d^2=I_{2d},\qquad \operatorname{Tr}_E S_d=0,\\
 \sum_{\alpha,\beta=1}^2\|[K,(S_d)_{\alpha\beta}]\|_2^2
 \ge\gamma\left(\|K\|_2^2-\frac{|\operatorname{Tr}K|^2}{d}\right)
 \quad(K\in M_d(\mathbb C)).
\end{gathered} \tag{932.7}
$$
In particular $\operatorname{Tr}S_d=0$. Thus its $+1$ and $-1$ eigenspaces both have dimension $d$. Set
$$
 x=\frac{I_{2d}}{2d},\qquad D=\frac{S_d}{2d},\qquad
 \tau_\pm=x\pm\varepsilon D. \tag{932.8}
$$
These are faithful densities with retained marginal $P=I_2/2$. Their eigenvalues are $(1+\varepsilon)/(2d)$ and $(1-\varepsilon)/(2d)$, each with multiplicity $d$, so
$$
 D(\tau_+\Vert x)=D(\tau_-\Vert x)=h(\varepsilon),\qquad
 \operatorname{Aff}(\tau_+,\tau_-)=\sqrt{1-\varepsilon^2}=1-u.
 \tag{932.9}
$$

Let $\Lambda:M_d\to M_k$ be any CPTP map with $k\le d/2$. Write
$$
 G=\Lambda(I_d),\quad G_0=I_2\otimes G,\quad
 T=\mathrm{id}_2\otimes\Lambda,\quad W=T(S_d),\quad
 x'=G_0/(2d),\quad D'=W/(2d).
$$
All inverse powers are restricted to the relevant support. Positivity gives $-x'\le D'\le x'$ and makes $D'$ vanish on $\ker x'$. Choose Kraus matrices $A_b$ for $\Lambda$. The composite of $\Lambda$ with the supported map $Y\mapsto\Lambda^*(G^{-1/2}YG^{-1/2})$ has Kraus matrices
$$
 K_{ba}=A_b^*G^{-1/2}A_a.
$$
Both $\sum_{ba}K_{ba}^*K_{ba}$ and $\sum_{ba}K_{ba}K_{ba}^*$ equal $I_d$. Each $K_{ba}$ has rank at most $k$, and $\sum_{ba}\|K_{ba}\|_2^2=d$. Expanding squared commutators, using $S_d^2=I$, gives
$$
\begin{aligned}
 \sum_{ba}\|[I_2\otimes K_{ba},S_d]\|_2^2
 &=4d-2\mathcal P,\\
 \mathcal P&=\operatorname{Tr}[WG_0^{-1/2}WG_0^{-1/2}].
\end{aligned}
$$
Apply (932.7) to each $K_{ba}$ and use
$|\operatorname{Tr}K_{ba}|^2\le k\|K_{ba}\|_2^2$. This proves
$$
 4d-2\mathcal P\ge\gamma(d-k),\qquad
 \frac{\mathcal P}{2d}\le1-\frac\gamma4(1-k/d)\le1-\kappa.
 \tag{932.10}
$$
For a positive density $X$ on its support and a supported Hermitian perturbation $Y$, let
$$
 h_X(Y)=\frac12\|\mathrm D\sqrt{\,\cdot\,}_X[Y]\|_2^2.
$$
In an eigenbasis of $X$ with eigenvalues $x_i>0$, the square-root derivative has entries $Y_{ij}/(\sqrt{x_i}+\sqrt{x_j})$. The arithmetic–geometric mean inequality therefore gives
$$
 h_{x'}(D')\le\frac18\sum_{ij}\frac{|D'_{ij}|^2}{\sqrt{x'_ix'_j}}
 =\frac{\mathcal P}{16d}\le\frac{1-\kappa}{8}.
 \tag{932.11}
$$

Here is the required nonasymptotic remainder estimate, including singular output references. Suppose $\operatorname{Tr}Y=0$ and $-X\le Y\le X$, and work on $\operatorname{supp}X$. Put $R_t=(X+tI)^{-1}$ and $C_t=R_t^{1/2}YR_t^{1/2}$, so $\|C_t\|\le1$. In the square-root resolvent integral use
$$
 (I+zC_t)^{-1}=I-zC_t+z^2C_t^2(I+zC_t)^{-1}.
$$
The linear contribution to $1-\operatorname{Aff}(X,X+zY)$ is $-z\operatorname{Tr}Y/2=0$. The remainder is exactly
$$
 \frac{z^2}{\pi}\int_0^\infty t^{1/2}
 \operatorname{Tr}\left[\sqrt X R_t^{1/2}C_t^2
       (I+zC_t)^{-1}R_t^{1/2}\right]dt.
$$
For $|z|<1$, scalar functional calculus bounds $C_t^2(I+zC_t)^{-1}$ above by $C_t^2/(1-|z|)$ and below by $C_t^2/(1+|z|)$. The weight outside this matrix is positive, so these bounds survive the trace. The integral with the inverse factor omitted, divided by $\pi$, is $h_X(Y)$. Indeed the sandwich identifies it with the second-order coefficient, and
$1-\operatorname{Aff}(X,X+zY)=\|\sqrt{X+zY}-\sqrt X\|_2^2/2$ identifies that coefficient with the Sylvester derivative above. All integrals converge on the finite-dimensional support. Consequently
$$
 1-\operatorname{Aff}(X,X\pm\varepsilon Y)
 \le\frac{\varepsilon^2}{1-\varepsilon}h_X(Y). \tag{932.12}
$$
This argument imposes no lower bound uniform in $\Lambda$ on a positive eigenvalue of $X$. Apply it to $x',D'$. The Hilbert–Schmidt triangle inequality between $\sqrt{x'+\varepsilon D'}$, $\sqrt{x'}$, and $\sqrt{x'-\varepsilon D'}$ gives, using (932.11),
$$
 1-\operatorname{Aff}(T\tau_+,T\tau_-)
 \le\frac{4\varepsilon^2}{1-\varepsilon}h_{x'}(D')
 \le v. \tag{932.13}
$$
Since $\varepsilon<\kappa$, one has $(1-\kappa)/(1-\varepsilon)<1$. Also $1-\sqrt{1-\varepsilon^2}>\varepsilon^2/2$. This proves the strict, dimension-independent per-mark gap $u>v$.

We next place the mark in the physical bounded-main chart. Take the environment
$$
 \mathcal E=\mathbb C|m\rangle\oplus\mathbb C|b\rangle\oplus E_d,
 \qquad \dim E_d=d,
$$
where $m$ is the original main flag, $b$ is the active tail flag, and $E_d$ is the rare tail sector. For $r=s\in(0,1/2)$ put $c=1-r$, $t=\sqrt r$, and $p_r=(1-a)r$. In retained order $H,L$, set $D_s=\operatorname{diag}(1,s)$ and define
$$
\begin{aligned}
 H_0={}&cD_s\otimes|m\rangle\langle m|
       +arD_s\otimes|b\rangle\langle b|
       +p_rD_s\otimes I_d/d,\\
 H={}&H_0+t\sqrt{sar}\bigl(|L,m\rangle\langle H,b|
                                  +|H,b\rangle\langle L,m|\bigr),\\
 B={}&H/(1+s),\\
 A_\pm={}&cP\otimes|m\rangle\langle m|
          +arP\otimes|b\rangle\langle b|+p_r\tau_\pm.
\end{aligned} \tag{932.14}
$$
The last terms act on $\mathbb C^2\otimes E_d$. The only nondiagonal reference block, in the ordered coordinates $(L,m),(H,b)$, is
$$
 sC_r,\qquad
 C_r=\begin{pmatrix}c&t\sqrt a\\t\sqrt a&a\end{pmatrix}. \tag{932.15}
$$
It is positive definite because $\det C_r=a(c-r)>0$. Every other diagonal reference entry is positive, and both sources are faithful. The bridge has zero trace and zero environmental partial trace. Hence the exact identities are
$$
\begin{gathered}
 \operatorname{Tr}H=1+s,\quad\operatorname{Tr}B=1,\quad
 \operatorname{Tr}_E H=D_s,\quad\operatorname{Tr}_E B=Q=D_s/(1+s),\\
 \operatorname{Tr}_E M=cD_s,\quad\operatorname{Tr}_E N=rD_s,\\
 \operatorname{Tr}A_\pm=c+ar+p_r=1,\quad
 \operatorname{Tr}_E A_\pm=P,\quad
 \operatorname{Tr}(A_\pm)_M=c,\quad\operatorname{Tr}(A_\pm)_T=r.
\end{gathered} \tag{932.16}
$$
Thus (931.1)–(931.3) hold with $n=1$, $r/s=1$, $c\ge1/2$, and the compact faithful retained source set $\{I_2/2\}$. No restriction couples the choice of available $d$ to $r$.

The ordinary Petz map for partial trace is, for every retained matrix $Z$,
$$
 \mathcal R_B(Z)=\sqrt B\,(Q^{-1/2}ZQ^{-1/2}\otimes I_E)\sqrt B
              =\sqrt H\,(D_s^{-1/2}ZD_s^{-1/2}\otimes I_E)\sqrt H.
 \tag{932.17}
$$
It is CP and trace preserving, since the adjoint trace identity is $\operatorname{Tr}_E B=Q$. In particular the actual return $R=\mathcal R_B(P)$ is identical for both sources. On the rare sector it equals $p_rx$. On the other untouched coordinates it equals the corresponding source entries.

For an exact loss computation put $B_0=H_0/(1+s)$ and $L_r=\operatorname{Tr}A_\pm(\log H_0-\log H)$. The latter is sign independent because the reference change is confined to (932.15), where the sources agree. The block-diagonal relative entropy formula gives
$$
 D(A_\pm\Vert B_0)-D(P\Vert Q)=p_rh(\varepsilon). \tag{932.18}
$$
For clarity, on the rare block the entropy difference is
$D(\tau_\pm\Vert Q\otimes I_d/d)-D(P\Vert Q)=D(\tau_\pm\Vert x)$.
The identity follows because $\log(Q\otimes I_d/d)-\log x$ is retained and $\operatorname{Tr}_E\tau_\pm=P$. The common sector weights sum to one and cancel their classical logarithms. Therefore the true loss is exactly
$$
 \Delta_+=\Delta_-=p_rh(\varepsilon)+L_r. \tag{932.19}
$$
There is no asymptotic replacement in this equality.

Write
$$
 J_c=\log c-(\log C_r)_{11},\qquad
 J_a=\log a-(\log C_r)_{22}.
$$
The source masses on (932.15) are $c/2$ and $ar/2$, so
$$
 L_r=\frac c2J_c+\frac{ar}{2}J_a. \tag{932.20}
$$
The logarithm resolvent formula gives the exact positive expressions
$$
\begin{aligned}
 J_c&=t^2a\int_0^\infty
 \frac{du}{(c+u)^2(a+u)}
 \left(1-\frac{t^2a}{(c+u)(a+u)}\right)^{-1},\\
 J_a&=t^2a\int_0^\infty
 \frac{du}{(a+u)^2(c+u)}
 \left(1-\frac{t^2a}{(c+u)(a+u)}\right)^{-1}.
\end{aligned} \tag{932.21}
$$
Here $t^2a/((c+u)(a+u))\le r/c<1$. For fixed $a$, dominated convergence yields
$J_c/r\to aI(a,1)$ and $J_a=O(r)$. Thus $L_r/r\to aI(a,1)/2$. Equations (932.19)–(932.21) prove the loss limit, with constants independent of $d$. The integral in (932.1) is finite and strictly positive. Equivalently it is $(a-1-\log a)/(1-a)^2$.

We compute the actual residual directly from (932.17). Write
$$
 F_r=\sqrt{C_r}=\begin{pmatrix}\alpha&\beta\\\beta&\delta\end{pmatrix},
 \qquad
 \beta=\frac{t\sqrt a}{\sqrt{c+a+2\sqrt{a(c-r)}}}.
$$
On (932.15), (932.17) is exactly
$$
 R_{\rm act}=F_r\operatorname{diag}(1/2,s/2)F_r.
$$
Because $\alpha^2+\beta^2=c$ and $\delta^2+\beta^2=a$, the source-minus-return block has diagonal entries $(1-s)\beta^2/2$ and $-(1-s)\beta^2/2$, and off-diagonal entry $-\beta(\alpha+s\delta)/2$. Its trace norm is
$$
 z_r=\sqrt{(1-s)^2\beta^4+\beta^2(\alpha+s\delta)^2}.
 \tag{932.22}
$$
The rare residual is $\pm p_r\varepsilon D$, of trace norm $p_r\varepsilon$, and every other residual block vanishes. Consequently the exact formula is
$$
 \|A_\pm-R\|_1=z_r+p_r\varepsilon. \tag{932.23}
$$
As $r\to0$, $\alpha\to1$, $\delta\to\sqrt a$ and
$\beta/\sqrt r\to\sqrt a/(1+\sqrt a)$. This proves (932.2) and (932.3) for the actual ordinary Petz score.

For the asserted degree-one compression keep $|m\rangle,|b\rangle$ and erase $E_d$ to a single orthogonal flag $|e\rangle$. Explicitly, for $\Pi=|m\rangle\langle m|+|b\rangle\langle b|$, use
$$
 \mathcal C_E(X)=\Pi X\Pi+\operatorname{Tr}_{E_d}(X)|e\rangle\langle e|
$$
with the trace term understood on the discarded environmental block. Applied jointly by $\mathrm{id}_2$, the flag block is the retained partial trace of that block. Thus $A'_+=A'_-$, their flag block is $p_rP$, and the reference flag block is $p_rQ$. Their retained marginals remain exactly $P,Q$. The main and active reference block is unchanged. Inserting $B'$ into the actual Petz formula makes the flag return exactly $p_rP$ and leaves the active return in (932.22) unchanged. In particular
$$
 \Delta'_+=\Delta'_-=L_r,\qquad
 \|A'_\pm-R'\|_1=z_r. \tag{932.24}
$$
Choose any fixed unit vector in $E_d$ and decode $|e\rangle$ to it, keeping $m,b$ by inclusion. This is an environmental isometry $\mathcal J$. The compressed rare residual is zero, giving the exact error
$$
 \|(A_\pm-R)-\mathcal J(A'_\pm-R')\|_1
       =p_r\varepsilon=O(r)=o(\sqrt{\Delta_r}). \tag{932.25}
$$
Individually, the source, reference and return differ from their decoded compressed counterparts by at most $2p_r$ in trace norm. Indeed their only differences are rare blocks with identical trace $p_r$. This also verifies the physical marginals used by the compressed benchmark. This projection retains the sole active tail direction, so no higher rational degree or concentration estimate is required.

It remains to prove the experiment bound for every allowed encoder. Orthogonality of the source sectors and (932.9) give the exact input affinity
$$
 \operatorname{Aff}(A_+,A_-)=c+ar+p_r(1-u)=1-p_ru.
 \tag{932.26}
$$
Fix one environmental encoder $\Lambda_i$ on the full environment. Restriction to operators on $E_d$ is a CPTP map from $M_d$ to its output algebra $M_{k_i}$, so (932.13) applies. The common main and active source part has trace $1-p_r$ under both labels. Provisionally keep an auxiliary binary flag distinguishing this common part from the rare part before applying the encoder. These flagged outputs have affinity
$$
 (1-p_r)+p_r\operatorname{Aff}\bigl((\mathrm{id}_2\otimes\Lambda_i)\tau_+,
                                  (\mathrm{id}_2\otimes\Lambda_i)\tau_-\bigr)
 \ge1-p_rv.
$$
Erasing this auxiliary flag is CPTP and produces exactly the actual encoded sources, so their affinity is at least $1-p_rv$. The auxiliary flag is used only in the proof and is never charged as physical encoder memory. This argument remains valid when the actual encoder merges the main, active and rare sectors. It gives a uniform one-copy gain of at least $p_r(u-v)$ over (932.26), with $u-v>0$ independent of $r,d$ and of the encoder.

Multiplicativity now yields
$$
 a_N:=\operatorname{Aff}(A_+^{\otimes N},A_-^{\otimes N})=(1-p_ru)^N,
 \qquad
 a'_N:=\operatorname{Aff}(\mathcal E_N A_+^{\otimes N},
                         \mathcal E_N A_-^{\otimes N})\ge(1-p_rv)^N.
 \tag{932.27}
$$
For any decoder with maximum half trace error $\eta$, Powers–Størmer gives square-root Hilbert–Schmidt error at most $\sqrt{2\eta}$ for each label. Changing the two arguments of affinity in turn and applying Cauchy–Schwarz bounds the change by $2\sqrt{2\eta}$. Affinity monotonicity under that decoder therefore implies
$$
 a'_N-a_N\le2\sqrt{2\eta}.
$$
Taking the infimum proves (932.5). Since $Nr\to\lambda$ and $p_r=(1-a)r$, the two powers in (932.27) tend to the exponentials in (932.6). The loss limit was proved independently in (932.19)–(932.21), so both exact same losses obey $N\Delta_r\to\lambda D_*$. The encoder itself is a channel from the original experiment to the encoded one and realizes zero forward error. This completes the proof. $\square$

**Scope and attribution.** The bound concerns independent per-copy environmental CPTP encoders with bounded total output environmental dimension, together with arbitrary collective CPTP decoding that may also use the retained qubits. The encoders may vary with the copy and may merge sectors. Any physical classical output is part of that dimension bound. The proof does not establish (932.5) for joint encoders across copies, for unrestricted classical side information, or for encoders allowed to act jointly on a retained qubit and its environment. The inherited expander gap is the existence input from IV §367 and its cited sources. The new conclusion is the binary rare-sector placement with bounded original main dimension, exact same physical losses, positive actual score, and the finite rare-window bound. It differs in these parameters from §920 and from the whole-environment expander examples.

The particular compressor in (932.24) preserves the residual at the relative scale required by §931 while its encoded binary experiment has identical labels. For the full allowed class, (932.6) proves a positive uniform reverse deficiency in the window $Nr\to\lambda>0$. This is compatible with §931.2, whose error bound need not vanish in that window. Adding the common actual return $R$ as a third experiment label preserves the binary deficiency lower bound by restriction to the two sources. No assertion is made that this added return satisfies the original-source sector-mass identities (931.3). The construction supplies a positive score and makes no above-six score claim or determination of the global constant $C(2)$. These are analytic proofs with the inherited existence input, without a Lean compilation or a formal-freezing claim.

## 追加锚（本行以下为增补区）

## 933. Finite-family quantization of a semi-classical physical rare tail

Use Continuation XII §§920, 925 and 931 at Theory pin `f9b05087824dc579bbd8bc4a38a39b4ae5fb764d`. This section gives a finite-family experiment comparison in the physical product-reference rare-tail chart. Its companion §932 concerns the fixed-two-label quantum-tail obstruction. Throughout, trace norms are unnormalized and simulation errors use half trace norm.

**Theorem 933.1 (Common environmental quantization including actual Petz returns).** Fix a protected environment core $F$ of dimension $d_0$, containing the original main environment and all active bridge directions. Let the remaining environment $E$ have orthonormal basis $(e_x)_{x=1}^n$. On the retained qubit $H$, take a faithful density $Q$ and densities $P_1,\ldots,P_m$. Let $0<p<1$ and suppose the physical reference and supported source densities have the exact forms
$$
 B=(1-p)\beta\oplus p(Q\otimes\omega),\qquad
 A_\ell=(1-p)\alpha_\ell\oplus p\tau_\ell,
 \tag{933.1}
$$
where $\beta,\alpha_\ell$ are arbitrary densities on $H\otimes F$ with retained marginals $Q,P_\ell$, respectively, and
$$
 \omega=\sum_x\omega_x|e_x\rangle\langle e_x|,\qquad
 \tau_\ell=\sum_x\tau_{\ell,x}\otimes|e_x\rangle\langle e_x|,\qquad
 \sum_x\tau_{\ell,x}=P_\ell.
 \tag{933.2}
$$
Here $\omega$ and every $\tau_\ell$ have trace one, $\tau_{\ell,x}\ge0$, and $\tau_\ell$ is supported on $Q\otimes\omega$. Exact kernels and arbitrary noncommutation among the retained blocks are allowed. Thus the global retained marginals are exactly $Q,P_\ell$. In a rare-tail scaling assume $p\le\kappa r$ for fixed $\kappa$. The case $p\asymp r$ is included.

For every $\delta>0$ there are one environmental CPTP encoder $C_E$ and one environmental CPTP decoder $D_E$, common to all labels, with output environment dimension
$$
 d_0+J,\qquad J\le C_m(1+\delta^{-1})^{4m+1},
 \tag{933.3}
$$
independent of $n$, the reference spectral floor and all block kernels. Both channels act identically on the protected core. Write $C=\operatorname{id}_H\otimes C_E$, $D=\operatorname{id}_H\otimes D_E$ and
$$
 R_\ell=B^{1/2}(Q^{-1/2}P_\ell Q^{-1/2}\otimes I)B^{1/2},\qquad
 R_\ell'=(CB)^{1/2}(Q^{-1/2}P_\ell Q^{-1/2}\otimes I)(CB)^{1/2}.
$$
These are the actual ordinary-Petz returns before and after compression. They satisfy
$$
 R_\ell'=C(R_\ell),\qquad
 \max_{\rho\in\mathcal S}\|\rho-DC(\rho)\|_1\le p\delta,
 \qquad \mathcal S=\{B,A_1,\ldots,A_m,R_1,\ldots,R_m\}.
 \tag{933.4}
$$
Compression and decoding preserve every retained marginal exactly. For the labelled experiments $(\rho^{\otimes N})_{\rho\in\mathcal S}$ and $((C\rho)^{\otimes N})_{\rho\in\mathcal S}$, the forward deficiency is zero and the reverse deficiency is at most
$$
 \min\{1,Np\delta/2\}\le\min\{1,\kappa L\delta/2\}
 \quad\text{when }Nr\le L.
 \tag{933.5}
$$
The witnessing channels are $C^{\otimes N}$ and $D^{\otimes N}$. Hence any prescribed positive comparison error on this finite rare window admits a dimension bound depending only on $d_0,m,\kappa,L$ and that error. No sharpness is asserted for the exponent $4m+1$.

*Proof.* First recompute the return from the physical reference. Put $T_\ell=Q^{-1/2}P_\ell Q^{-1/2}$. Direct-sum square roots and the product rare block give
$$
 R_\ell=(1-p)\sqrt\beta(T_\ell\otimes I_F)\sqrt\beta
          \oplus p(P_\ell\otimes\omega).
 \tag{933.6}
$$
The normalized core return has trace $\operatorname{Tr}(T_\ell Q)=1$. Formula (933.6) holds with singular $\beta$ and $\omega$ by their positive square roots. Every bridge internal to $F$ remains inside this exact core expression.

Define the probability envelope
$$
 w_x=\frac{\omega_x+\sum_{\ell=1}^m\operatorname{Tr}\tau_{\ell,x}}{m+1}.
$$
Its sum is one. A zero $w_x$ forces $\omega_x=0$ and all $\tau_{\ell,x}=0$. For $w_x>0$ set $X_{\ell,x}=\tau_{\ell,x}/w_x$ and $b_x=\omega_x/w_x$. Then
$$
 X_{\ell,x}\ge0,\qquad
 \|X_{\ell,x}\|_1\le m+1,\qquad 0\le b_x\le m+1.
 \tag{933.7}
$$
Partition these tuples deterministically into cells so that two tuples in one cell satisfy $\|X_{\ell,x}-X_{\ell,y}\|_1\le\delta$ for every $\ell$ and $|b_x-b_y|\le\delta$. For completeness, represent a Hermitian qubit matrix by its two diagonal entries and the real and imaginary parts of its upper off-diagonal entry. Every coordinate lies in $[-M,M]$, where $M=m+1$. A half-open grid with coordinate width $\delta/4$ works. Indeed a matrix difference with coordinate differences at most $h$ has trace norm at most $\sqrt{12}h$. Use the same grid width for $b$. In real dimension $4m+1$ the number of occupied cells is at most $(2+8M/\delta)^{4m+1}$, which gives (933.3) with a constant depending only on $m$.

For each occupied cell $c$, set
$$
 W_c=\sum_{x\in c}w_x>0,\qquad
 \Omega_c=\sum_{x\in c}\omega_x,\qquad
 S_{\ell,c}=\sum_{x\in c}\tau_{\ell,x}.
$$
The encoder keeps $F$ unchanged and sends each rare basis flag in cell $c$ to a single orthogonal flag $f_c$. Explicit environmental Kraus operators are the identity inclusion on $F$ and $|f_{c(x)}\rangle\langle e_x|$ for every $x$. Assign zero-envelope basis vectors to any occupied cell. These Kraus operators have adjoint products summing to the input identity. The decoder has the identity inclusion on $F$ and Kraus operators
$$
 \sqrt{w_x/W_c}\,|e_x\rangle\langle f_c|\quad(x\in c).
$$
Their adjoint products also sum to the identity. Thus both maps are CPTP on the full environment algebras, including arbitrary inputs. They preserve the retained qubit identically.

The compressed rare reference is $pQ\otimes\sum_c\Omega_c|f_c\rangle\langle f_c|$ and its core is $(1-p)\beta$. Repeating the computation of (933.6) gives rare return $pP_\ell\otimes\sum_c\Omega_c|f_c\rangle\langle f_c|$ and the identical original core return. This proves $R_\ell'=C(R_\ell)$ exactly.

Put $\overline X_{\ell,c}=S_{\ell,c}/W_c$ and $\overline b_c=\Omega_c/W_c$. Each is a convex average of the coordinates in its cell, so
$$
 \|X_{\ell,x}-\overline X_{\ell,c}\|_1\le\delta,\qquad
 |b_x-\overline b_c|\le\delta\quad(x\in c).
$$
After decoding, the source block at $x$ is $p w_x\overline X_{\ell,c}$, and the rare reference scalar is $p w_x\overline b_c$. Orthogonality of the rare flags and $\sum_xw_x=1$ give source trace error at most $p\delta$ and scalar reference error at most $p\delta$. Tensoring the latter scalar difference with the normalized $Q$ or $P_\ell$ gives the same bound for $B$ or $R_\ell$. The protected core is exact. This proves (933.4).

For normalized states, expanding the difference of tensor powers into $N$ terms gives
$$
 \|\rho^{\otimes N}-(DC\rho)^{\otimes N}\|_1
 \le N\|\rho-DC\rho\|_1.
$$
The forward images are exact, and this inequality proves (933.5). For example choose $\delta\le2\varepsilon/(\kappa L)$ when $L>0$ to obtain reverse error at most $\varepsilon$. All constructions are independent of the unknown label and its prior. $\square$

**Proposition 933.2 (Common-core marked-Poisson comparison).** Let a separately labelled family have states $\sigma_\theta=(1-p)\gamma\oplus p\zeta_\theta$, with the same known normalized core density $\gamma$ and the same $p$ for every label. The normalized quantum marks $\zeta_\theta$ may have arbitrary finite dimension and arbitrary noncommutation. Its $N$-copy experiment is exactly equivalent in both directions to
$$
 \mathcal B_\theta=\bigoplus_{k=0}^N
   {N\choose k}p^k(1-p)^{N-k}\zeta_\theta^{\otimes k}.
 \tag{933.8}
$$
On the countable direct sum of mark tensor powers, define
$$
 \mathcal P_\theta=\bigoplus_{k\ge0}
   e^{-Np}\frac{(Np)^k}{k!}\zeta_\theta^{\otimes k},
 \qquad \zeta_\theta^{\otimes0}=1.
 \tag{933.9}
$$
There are common CPTP simulations between the original experiment and (933.9) with half-trace error at most $\min\{1,Np^2\}$ in either direction, uniformly in all labels, priors and mark dimensions. In particular this error tends to zero when $p\le\kappa r$, $Nr\le L$ and $r\to0$.

*Proof.* Measure the core/rare sector at every position, order the rare factors by their original positions, and discard the core factors. This preserves the states and gives (933.8). Conditional on $k$, every subset of $k$ positions has the same probability $1/{N\choose k}$. Conversely draw that subset uniformly, insert $N-k$ copies of $\gamma$, and permute the $k$ ordered quantum marks into the chosen positions. The resulting state is exactly $\sigma_\theta^{\otimes N}$. These operations are common CPTP channels, with the quantum marks untouched.

For one trial, the total variation distance between $\operatorname{Bern}(p)$ and $\operatorname{Pois}(p)$ is $p(1-e^{-p})\le p^2$. Indeed their common probability mass is $(1-p)+pe^{-p}$. Couple $N$ independent pairs with this mismatch probability. The probability of any mismatch is at most $Np^2$, so summing the coordinates proves
$$
 \operatorname{TV}(\operatorname{Bin}(N,p),\operatorname{Pois}(Np))\le Np^2.
$$
Embed (933.8) in the countable carrier of (933.9). Every normalized block is the same $\zeta_\theta^{\otimes k}$ in both states. Their half-trace distance is therefore exactly the total variation distance of the count laws. For a forward simulation use the exact count reduction and this inclusion. For a reverse simulation measure the count, use the exact restoration channel for $k\le N$, and prepare any fixed normalized output for $k>N$. This defines a CPTP channel on the whole carrier. Its action on $\mathcal B_\theta$ is exact, so contractivity bounds its error on $\mathcal P_\theta$ by $Np^2$. Finally $Np^2\le\kappa^2 Lr$. $\square$

The common-core hypothesis in Proposition 933.2 must be checked for the selected labels. In Theorem 933.1 the normalized source cores $\alpha_\ell$ and return cores $\sqrt\beta(T_\ell\otimes I)\sqrt\beta$ can differ. Proposition 933.2 applies to any subfamily whose normalized core agrees across its labels. The full source-and-return family always has the comparison (933.5).

**Scope and attribution.** This is a direct finite-dimensional proof from the physical product rare block, a probability envelope, a real box grid and trace-norm contraction. It is `repo-derived`, with no literature-priority claim. The protected core may contain the active reference bridges used in §920 and the bounded-main setting of §931. The number $m$ is fixed, as required by the covering bound. Section 920 allows the number of classical labels to grow. Section 925 concerns conditional environmental decision risks at a specified physical loss. The companion §932 permits fully quantum rare environmental marks and obtains its obstruction with two labels. Here the shared classical environmental basis supplies the common finite tuple partition while retaining all qubit matrix blocks. Proposition 933.2 specializes the tag-and-order mechanism and the $Np^2$ count coupling already proved in Continuation I §69.1, with the related noncommuting direct-sum construction in Continuation V §386. Its proof is included here for the stated common-core family. These assertions concern experiment comparison on $Nr\le L$ and include the actual recomputed Petz labels through (933.6).

## 追加锚（本行以下为增补区）

## 934. Joint environmental memory in the physical binary rare window

This append uses Theory `c74608b3da549dba3c7b74fedf172ca4422c2811`,
read without checkout or mutation: XII §932, IV §367 and VI §§516–518.
This new draft sharpens the correct partial-scope original
`petz-joint-rare-window-append.txt`, retaining its corrected return marginal.
It integrates and independently checks `joint-rare-window-location-width-brief.txt`;
no completed location audit was available when read. All logarithms are natural; traces are ordinary.
Write $T(\rho,\sigma)=\|\rho-\sigma\|_1/2$,
$\operatorname{Aff}(\rho,\sigma)=\operatorname{Tr}\sqrt\rho\sqrt\sigma$
and $f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$ (root fidelity).

Use exactly the physical sources, reference and actual return of
[(932.14)–(932.17)](#932-two-rare-quantum-labels-in-the-bounded-main-physical-chart).
With $F=\operatorname{span}\{m,b\}$, $E=F\oplus E_d$, $\dim E_d=d$,
$0<a<1$, $c=1-r$, $p=(1-a)r$, and $P=I_2/2$, these sources are
$$
 A_\theta=(1-p)C\oplus p\tau_\theta,\quad
 C=P\otimes\omega,\quad
 \omega=\frac{c|m\rangle\langle m|+ar|b\rangle\langle b|}{1-p},\quad
 \tau_\pm=\frac{I\pm\varepsilon S_d}{2d}.                 \tag{934.1}
$$
Here $d$ runs through the available unbounded dimensions of IV §367;
$S_d$ is its Hermitian involution, $\operatorname{Tr}_E S_d=0$.
Use its complex block gap $\gamma$, $\kappa=\gamma/8<1$ and fixed
$0<\varepsilon<\kappa$. Put
$$
 u=1-\sqrt{1-\varepsilon^2},\qquad
 v=\frac{\varepsilon^2(1-\kappa)}{2(1-\varepsilon)},\qquad 0<v<u.
$$
For $0<r<1/2$ all original labels $A_\pm,B,R$ are faithful: the active
block has $\det C_r=a(c-r)>0$, and the Petz multiplier is positive.
The encoder is $\Phi=\mathrm{id}_{H^N}\otimes\Lambda$, with joint
CPTP $\Lambda:M_{(d+2)^N}\to M_K$. Unless explicitly stated otherwise,
$K$ counts total output dimension, including classical records.
The decoder is arbitrary joint CPTP and may change $H^N$; it is common
to all labels. No preshared resource or uncharged side channel is allowed.
Let $\eta_N(\Lambda)=\inf_{\mathcal D}\max_{\theta=\pm}
T(A_\theta^{\otimes N},\mathcal D\Phi(A_\theta^{\otimes N}))$.

**Theorem 934.1 (Single-hit joint obstruction).** For every such encoder,
$$
 K\le d/2\quad\Longrightarrow\quad
 \eta_N(\Lambda)\ge\frac18[Np(1-p)^{N-1}(u-v)]^2.          \tag{934.2}
$$
In the window $r\downarrow0$, $Nr\to\lambda\in(0,\infty)$, put
$\mu=(1-a)\lambda$. The uniform lower limit is
$[\mu e^{-\mu}(u-v)]^2/8>0$.

Proof. The supported square-root calculation (932.8)–(932.13) gives
$\operatorname{Aff}((\mathrm{id}_2\otimes M)\tau_+,
(\mathrm{id}_2\otimes M)\tau_-)\ge1-v$ for every CPTP
$M:M_d\to M_K$ with $K\le d/2$, including singular output references.
Its input affinity is $1-u$. This is a finite bound, not an expansion
requiring a uniform output spectral floor.
For $J\subseteq\{1,\ldots,N\}$ let $\rho_{\theta,J}$ have rare marks
at $J$ and cores $C$ elsewhere, with weight
$w_J=p^{|J|}(1-p)^{N-|J|}$. The input is their orthogonal direct sum.
Lift the encoded pair by retaining $J$ analytically, then erase this
register to obtain the physical output. For $J=\{i\}$, inserting
$\omega$ at the other environmental sites defines a CPTP map $M_i$;
the branch output factors as $P^{\otimes(N-1)}\otimes
(\mathrm{id}_{H_i}\otimes M_i)\tau_\theta$ after reordering.
This uses the PRODUCT core in (934.1). Other branches use monotonicity.
The weighted-sum rule and erasure monotonicity give
$$
 \operatorname{Aff}_{\rm out}-\operatorname{Aff}_{\rm in}
 \ge Np(1-p)^{N-1}(u-v),\quad
 \operatorname{Aff}_{\rm in}=(1-pu)^N.                    \tag{934.3}
$$
For reconstruction error at most $\eta$, Powers–Størmer bounds each
square-root Hilbert–Schmidt displacement by $\sqrt{2\eta}$.
Changing both affinity arguments costs at most $2\sqrt{2\eta}$.
Decoder monotonicity proves (934.2), then take the infimum. $\square$

**Theorem 934.2 (Storage and matching logarithmic criterion).** For
$0\le q\le N$ there is one binary environmental encoder and decoder with
$$
 K_q=1+\sum_{j=0}^q{N\choose j}d^j,\qquad
 \eta_N\le t_q:=\Pr\{\operatorname{Bin}(N,p)>q\}.          \tag{934.4}
$$
For $r\downarrow0$, $Nr\to\lambda\in(0,\infty)$ and available $d\to\infty$,
with NO restriction on their relative growth, the optimal binary error obeys
$$
 \inf_{\Lambda:\,\dim\mathrm{out}\le K}\eta_N(\Lambda)\to0
 \quad\Longleftrightarrow\quad \frac{\log K}{\log(Nd)}\to\infty
 \quad\Longleftrightarrow\quad
 \left\{\frac{\log K}{\log N}\to\infty,\quad
         \frac{\log K}{\log d}\to\infty\right\}.             \tag{934.5}
$$
The identical criterion holds for the maximum reconstruction error over
any family containing both sources and either or both ORIGINAL labels
$R^{\otimes N},B^{\otimes N}$. The encoder and decoder are common to the family.

Proof of binary upper bound. Measure only the environmental $F/E_d$
pattern $J$. For $|J|\le q$, discard the $F$ factors and isometrically
store the ordered rare environments in a separate block labelled $J$;
otherwise trace to one overflow flag. This defines a CPTP map on every
input. The decoder inserts known $\omega$ at all non-hit positions
and returns each stored environment to its original position. It
preserves $H^N$, including every rare retained–environment correlation.
Each good branch is exact; the two overflow remainders have trace
$t_q$, proving (934.4). The empty-pattern block and overflow flag are
distinct; when $q=N$ the unused overflow flag can be omitted.
For bounded $Np$, $t_q\le Np/(q+1)$. Also $K_q\le3(Nd)^q$ for
$q\ge1$. Choose $q\to\infty$ slowly within the allowed dimension,
or store the entire binary carrier if it already fits. This proves
sufficiency. Positions are charged; §933.2's full-state count reduction
does not authorize this restricted encoder to move retained sites.

Proof of the $\log d$ necessity. Here the finite estimates of
[VI §§516–518](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VI.md#516-a-commutator-gap-on-the-retained-traceless-blocks)
are essential. Write $g_0=\gamma/40000$. For fixed $j\ge1$, any
CPTP $M:M_{d^j}\to M_K$ and any output POVM give a classical outcome
$Y$ from the joint spectral signs under normalized trace. With
$L=\sum_{i=1}^j\mathrm{sign}_i$, there is $b\in[0,1]$ such that
$$
 \frac{\log K}{j\log d}\ge b-\frac{h_2(b)}{\log d},\qquad
 \mathbb E\operatorname{Var}(L\mid Y)\ge\frac{g_0j}{4}(1-b),
                                                               \tag{934.6}
$$
where $h_2$ is binary entropy. To specify this application: put $G=M(I)$.
The supported tracial-transpose composite has Kraus matrices $V_\ell$
of rank at most $K$, with $\sum_\ell\|V_\ell\|_2^2=d^j$.
The SLD Cauchy–Schwarz bound of VI §518 and the commutator identity
bound conditional variance below by
$g_0(4d^j)^{-1}\sum_{\ell,i}(\|V_\ell\|_2^2-\|P_iV_\ell\|_2^2)$,
where $P_iV=I_i/d\otimes\operatorname{Tr}_iV$. The retained-traceless
terms at distinct sites are orthogonal; VI §516 applies with spectators.
Define $b$ by the weighted mean of these Bell overlaps. VI §517 gives
$e^{tj b}\le K[1+(e^t-1)/d]^j$ for $t\ge0$; optimization proves
(934.6), also when $b\le1/d$. No small-$\varepsilon$ limit is used.

Set $s=\operatorname{atanh}\varepsilon$ and
$z_j=(1-\varepsilon^2)^{j/2}$. The two likelihoods are
$z_j e^{sL}$ and $z_j e^{-sL}$; their input root fidelity is $z_j$.
For any output POVM its classical root fidelity is
$z_j\mathbb E\sqrt{\mathbb E(e^{sL}\mid Y)\mathbb E(e^{-sL}\mid Y)}$.
For conditionally independent $L,L'$ the product under the root is
$\mathbb E(\cosh(s(L-L'))\mid Y)\ge1+s^2\operatorname{Var}(L\mid Y)$
and is at most $e^{2sj}$. Consequently, minimizing over output POVMs,
$$
 f_{\rm out}-z_j\ge
 \frac{z_js^2}{e^{sj}+1}\mathbb E\operatorname{Var}(L\mid Y).
                                                               \tag{934.7}
$$
If $K\le d^{j/2}$, (934.6) forces $b\le1-\delta$ with $\delta=1/16$:
$\delta+h_2(\delta)/\log2<1/2$, and entropy is decreasing above $1/2$.
Thus (934.7) is at least
$c_j=z_js^2g_0j\delta/[4(e^{sj}+1)]>0$, uniformly in $d,M$.
Apply this to each $|J|=j$ branch using the product-core factorization.
Other branches use monotonicity; erasing the analytic $J$ gives
$$
 f_{\rm out}-f_{\rm in}\ge {N\choose j}p^j(1-p)^{N-j}c_j,
 \qquad
 \eta_N\ge\frac1{16}\left[{N\choose j}p^j(1-p)^{N-j}c_j\right]^2.
                                                               \tag{934.8}
$$
For the second bound use the Bures metric $\sqrt{2-2f}$: reconstruction
error $\eta$ gives $f_{\rm out}-f_{\rm in}\le4\sqrt\eta$ by its triangle
inequality and contraction. If $\log K/\log d$ is bounded by $L_0$
on a subsequence, choose fixed $j>2L_0$. Its binomial weight tends to
$e^{-\mu}\mu^j/j!>0$, contradicting vanishing error. This proves
necessity, without applying VI §519's small-perturbation theorem.

Proof of the $\log N$ necessity (count conditioning without revealing $J$).
Fix $j\ge1$. Let $v_J={N\choose j}^{-1}$ for $|J|=j$, and let $\nu_J$
put $I_d/d$ at $J$ and $\omega$ elsewhere. Write $P_N=I_{2^N}/2^N$,
$\sigma_J=P_N\otimes\nu_J$, $T_J=\sum_{i\in J}S_{d,i}$, and
$\sigma_j=\sum_Jv_J\sigma_J$ (extend $S_{d,i}$ by zero outside $E_d$). Condition on
COUNT $j$; its reference is $\sigma_j$. The orthogonal $J$ blocks have
independent fair spectral signs, $L=\sum_{i\in J}\mathrm{sign}_i$,
$\mathbb EL=0$, $\mathbb EL^2=j$. The binary conditional likelihoods
are exactly $z_je^{\pm sL}$ and their input root fidelity is $z_j$.
No position subset is furnished as output or side information.
Put
$$
 G_J=\Lambda(\nu_J),\quad G=\sum_Jv_JG_J,\quad X=P_N\otimes G,\quad
 W=\sum_Jv_J\Phi(\sigma_JT_J),\quad
 M_i=\sum_{J\ni i}v_JG_J.                                  \tag{934.9}
$$
All inverse powers below act on supports. The conditional outputs are
between $(1-\varepsilon)^jX$ and $(1+\varepsilon)^jX$; thus they share
$\operatorname{supp}X$, even when $G$ is singular. For any output POVM,
$\Pr(Y=y)=\operatorname{Tr}F_yX$ and
$\mathbb E[L;Y=y]=\operatorname{Tr}F_yW$. SLD Cauchy–Schwarz gives
$$
 \mathbb E(\mathbb E[L\mid Y]^2)\le J_{\rm SLD,X}(W)
 \le J_{\rm geo,X}(W):=\operatorname{Tr}(WX^{-1/2}WX^{-1/2})
 \le J_{\rm RLD,X}(W):=\operatorname{Tr}(WX^{-1}W).           \tag{934.10}
$$
Indeed the respective symmetric eigenvalue weights are $2/(x+y)$,
$1/\sqrt{xy}$ and $(1/x+1/y)/2$. We use the LAST bound only on the
purely environmental component; replacing the whole argument by RLD
would lose the geometric PGM overlap estimate needed below.
Decompose $S_d=I_2\otimes B+S_d^\circ$ as in
[VI §516](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VI.md#516-a-commutator-gap-on-the-retained-traceless-blocks),
where $B=\operatorname{Tr}_H S_d/2=(D-U^*DU)/2$ is centered.
Here $d$ denotes the full available dimension, called $n$ in IV §367.
Its off-diagonal block is $R_0U$ with $R_0^2\ge7I/16$. Therefore
$$
 \theta:=\operatorname{Tr}B^2/d\le9/16,\qquad
 \|S_d^\circ\|\le2,\qquad \operatorname{Tr}_H S_d^\circ=0.   \tag{934.11}
$$
For the first inequality, orthogonality in $S_d^2=I$ gives
$1=\theta+\operatorname{Tr}(S_d^\circ)^2/(2d)$, and the two off-diagonal
blocks alone contribute $\operatorname{Tr}R_0^2/d\ge7/16$.
Correspondingly write $W=W_{\rm env}+\sum_iW_i$. Since $X$ is retained
tracial, these components are pairwise orthogonal for $J_{\rm geo,X}$:
$W_i$ is traceless only on $H_i$ and identity on all other retained sites.
For $T_{B,J}=\sum_{i\in J}B_i$, the block matrix
$\left(\begin{smallmatrix}\sigma_J&\sigma_JT_{B,J}\\
\sigma_JT_{B,J}&\sigma_JT_{B,J}^2\end{smallmatrix}\right)$ is positive.
Average it and apply $\Phi$ entrywise. Its upper-left block is $X$,
off-diagonal block $W_{\rm env}$, and lower-right block $V$ has
$\operatorname{Tr}V=j\theta$: cross terms vanish since $B$ is centered.
The supported Schur complement gives $W_{\rm env}X^{-1}W_{\rm env}\le V$.
Also $-2P_N\otimes M_i\le W_i\le2P_N\otimes M_i$. Consequently
$$
 J_{\rm geo,X}(W)\le j\theta+
 4\sum_i\operatorname{Tr}(M_iG^{-1/2}M_iG^{-1/2}).          \tag{934.12}
$$
For the latter step conjugate the order inequality by $X^{-1/4}$ and
use $\operatorname{Tr}Y^2\le\operatorname{Tr}D^2$ when $-D\le Y\le D$;
this follows from $\operatorname{Tr}(D-Y)(D+Y)\ge0$.
The sum in (934.12) is exactly $\mathbb E|J\cap\widehat J|$ for the
PGM $E_{\widehat J}=G^{-1/2}v_{\widehat J}G_{\widehat J}G^{-1/2}$.
Complete it arbitrarily off $\operatorname{supp}G$, using guesses of size $j$.
For ANY such guessing POVM, $G_J\le I$ and its effects have total trace $K$.
For $1\le t\le j$, $N\ge2j$, counting subsets gives
$$
 \Pr\{|J\cap\widehat J|\ge t\}
 \le K\frac{\sum_{\ell=t}^j{j\choose\ell}{N-j\choose j-\ell}}
                  {{N\choose j}}
 \le C_jKN^{-t},\qquad C_j=4^j j!.                        \tag{934.13}
$$
Indeed the numerator is at most $2^jN^{j-t}$ and the denominator at
least $(N/2)^j/j!$. Hence (934.10)–(934.13) imply, for every output POVM,
$$
 \mathbb E\operatorname{Var}(L\mid Y)
 \ge j(1-\theta)-4(t-1)-4jC_jKN^{-t}.                     \tag{934.14}
$$
If $K\le N^{L_0}$, choose fixed integer $t>L_0$ and then fixed $j\ge t$
with $7j/16>4(t-1)$. Eventually (934.14) is at least
$D_j=[7j/16-4(t-1)]/2>0$. Formula (934.7), now for the whole count-$j$
mixture, bounds its quantum fidelity gain below by
$c_j^{\rm loc}=z_js^2D_j/(e^{sj}+1)>0$, since the bound holds for
EVERY POVM, including a fidelity-minimizing one.
Finally lift the encoded experiment by the COUNT alone, apply the direct-sum
fidelity rule, then erase that count. All other counts use monotonicity:
$$
 f_{\rm out}-f_{\rm in}\ge {N\choose j}p^j(1-p)^{N-j}c_j^{\rm loc},
 \qquad \eta_N\ge\frac1{16}
 \left[{N\choose j}p^j(1-p)^{N-j}c_j^{\rm loc}\right]^2.    \tag{934.15}
$$
Its binomial weight tends to $e^{-\mu}\mu^j/j!>0$. A bounded subsequence
of $\log K/\log N$ therefore precludes vanishing error. Revealing $J$
in this lift would invalidate the location proof. Together with the
$\log d$ converse, this proves (934.5), since
$\log(Nd)=\log N+\log d$ and both terms are positive.

Proof of the enlarged upper bound. Count every non-main environmental
direction, including $b$ and $E_d$, as an excitation. Let $\Pi_q$ project
onto at most $q$ excitations. Keep its WHOLE subspace isometrically,
erasing its complement to one flag. Inclusion decodes the kept part;
on overflow prepare any fixed environment while retaining $H^N$.
Both channels are CPTP on the full algebras, common to all four labels,
and use
$$
 K_q^{\rm all}=1+\sum_{j=0}^q{N\choose j}(d+1)^j,\qquad
 T(\rho,\mathcal D\Phi\rho)\le\sqrt{t_\rho}+t_\rho/2,
 \quad t_\rho=\operatorname{Tr}\rho(I\otimes(I-\Pi_q)).       \tag{934.16}
$$
The gentle projection bound gives the $\sqrt{t_\rho}$ term and the
positive overflow output has trace $t_\rho$. Do not measure exact
excitation subsets or counts within the kept subspace: the protected
main/active coherences, including cross-pattern coherences, survive.
Write $\sqrt{C_r}=\left(\begin{smallmatrix}\alpha&\beta\\\beta&\delta_r\end{smallmatrix}\right)$,
where $C_r$ is (932.15) and
$\beta=\sqrt{ra}/\sqrt{c+a+2\sqrt{a(c-r)}}$.
The non-main probabilities are $r$ for $A_\pm,B$ and
$r_R=r+(1-r)\beta^2/2$ for $R$. Tensor products therefore give exact
binomial excitation counts and $t_\rho\le\Pr\{\operatorname{Bin}(N,r_R)>q\}$.
Here $r_R/r\to1+a/[2(1+\sqrt a)^2]$, so $Nr_R$ is bounded.
Here $K_q^{\rm all}\le3[N(d+1)]^q$ for $q\ge1$, and
$\log[N(d+1)]/\log(Nd)\to1$; choose $q\to\infty$ slowly, capped at $N$.
This proves sufficiency for all four labels. Restriction to the two source labels proves necessity. $\square$

**Return-marginal correction and discard-core limitation.** In retained
order $H,L$, the actual return has active block
$\sqrt{C_r}\operatorname{diag}(1/2,r/2)\sqrt{C_r}$. Relative to the
source it transfers $z=(1-r)\beta^2/2$ from $(L,m)$ to $(H,b)$.
Both off-diagonal entries connect different environment flags and
vanish under environmental partial trace. For the normalized $F$ core
$C_R$ of $R$, the exact result is
$$
 \operatorname{Tr}_F C_R=P+\operatorname{diag}(e_r,-e_r),\qquad
 e_r=\frac{(1-r)\beta^2}{2(1-p)}=O(r).                    \tag{934.17}
$$
In particular neither this core nor the full return has exactly retained
marginal $P$; the full marginal is $P+\operatorname{diag}(z,-z)$.
For the binary discard-core encoder, the corrected empty-pattern
contribution to its $A_+/R$ root-fidelity gain is
$$
 (1-p)^N\left[f(P,\operatorname{Tr}_F C_R)^N-f(C,C_R)^N\right].
                                                               \tag{934.18}
$$
Other pattern contributions are nonnegative. Now
$f(P,P+\operatorname{diag}(e_r,-e_r))=1-O(e_r^2)$, hence its $N$th
power tends to one because $Nr$ is bounded. Meanwhile
$T(C,C_R)\ge h_r=\beta(\alpha+r\delta_r)/[2(1-p)]$ and
$h_r^2/r\to a/[4(1+\sqrt a)^2]$. Thus (934.18) has lower limit at least
$e^{-\mu}[1-e^{-\lambda a/[8(1+\sqrt a)^2]}]>0$.
This particular discard-core encoder fails for the enlarged experiment;
(934.16) supplies the coherent replacement.

**Supplementary scope and attribution.** The single-hit lower bound
also permits arbitrary finite classical output flags with each coherent
sector of dimension at most $K$: the supported tracial transpose is
formed sectorwise, its composite Kraus ranks are at most $K$, and the
(932.10)–(932.13) proof still applies. This remark does not change the
total-dimension resource convention in (934.4)–(934.5).
The exact physical losses and score calibration remain (932.2)–(932.3),
so $N\Delta_r\to\lambda D_*$; this is experiment reconstruction.
Joint recomputation of the ordinary Petz return from $\Phi(B^{\otimes N})$
and its retained reference is a separate question: no identity with
$\Phi(R^{\otimes N})$, score preservation or loss preservation is asserted.
The position and mark-width converses now match the charged storage bound
for unrestricted relative growth; no sharper finite-resource tradeoff is asserted.
The inherited expander input and attribution are IV §§367,370; the
retained-traceless, Bell-overlap and variance arguments are VI §§516–518.
The joint lifting, charged rare storage, opposite-sign variance adaptation
and coherent excitation truncation are repo-derived analytic arguments
from `joint-rare-window-codex.txt`, with its Section 6 corrected here.
The count-conditioned PGM location argument is from the named location brief,
with the supported metric and counting estimates independently derived here. No external
priority, independent approval, Lean verification or freezing is claimed.

## 追加锚（本行以下为增补区）

## 935. Nonproduct cq references: quantum-output obstruction to ordinary-Petz recomputation

This section complements §933 at Theory pin `c74608b3da549dba3c7b74fedf172ca4422c2811`. The product rare reference in Theorem 933.1 gives exact commutation of compression with Petz recomputation. A common classical environmental basis alone does not give that conclusion. Here one physical source and a faithful nonproduct cq reference defeat every fixed environmental output dimension, including arbitrary noncommuting quantum outputs. No assertion of §933 is changed.

Use ordinary traces, natural logarithms, $d_{\rm tr}(u,v)=\|u-v\|_1/2$, and the Hilbert–Schmidt norm $\|\cdot\|_2$. An environmental channel means $C=\operatorname{id}_H\otimes C_E$; it fixes every retained marginal. For a reference $b$ with faithful retained marginal $q$, write
$$
 \mathcal R_b(u)=\sqrt b\,(q^{-1/2}u q^{-1/2}\otimes I)\sqrt b.
$$
This map is CP and trace preserving, since its trace is $\operatorname{Tr}(u q^{-1/2}q q^{-1/2})$. The encoded original return is $C\mathcal R_b(u)$; the recomputed return is $\mathcal R_{Cb}(u)$. They are different targets even though both have trace one.

**Theorem 935.1 (One physical label, arbitrary quantum output).** Put
$$
 z=\tfrac12,\qquad c_*=z\sqrt{1-z^2}=\tfrac{\sqrt3}{4},\qquad
 b_*=\tfrac z{\sqrt2},\qquad \gamma_*=c_*-b_*=\tfrac{\sqrt3-\sqrt2}{4}>0.
$$
For every integer $K\ge1$ and $0<g<\gamma_*$ there exist $m\ge2$ and $s_0>0$ such that, for all $0<s<s_0$, the faithful reference $b_{m,s}$ and supported physical source $t_m$ below, on $H\otimes\mathbb C^{m+1}$ with $H=\mathbb C^2$, have retained marginals $Q_s$ and $P=|2\rangle\langle2|$, and satisfy
$$
 d_{\rm tr}(C\mathcal R_b(P),\mathcal R_{Cb}(P))\ge g,\qquad
 d_{\rm tr}(\mathcal R_b(P),D\mathcal R_{Cb}(P))\ge g
 \tag{935.1}
$$
for every CPTP encoder $C_E:M_{m+1}\to M_K$ and every environmental CPTP decoder $D_E:M_K\to M_{m+1}$. The channels may depend on all parameters. Here $m$ counts reference scales, not source labels. The assertion is existential over physical charts and rules out a floor-independent output bound based only on label count and accuracy for these return comparisons.

*Proof.* Fix $m\ge2$ and define
$$
 \eta=m^{-2},\quad w=(1-\eta)/m,\quad a_i=2^{-i-2}\ (1\le i\le m),\quad
 \mu=w\sum_i a_i,\quad v=w\sum_i a_i^2,\quad a_0=1-v.
$$
Use the positive qubit effects
$$
 W_i=w\begin{pmatrix}a_i^2&za_i\\za_i&1\end{pmatrix}\ (i\ge1),\qquad
 W_0=\begin{pmatrix}a_0&-z\mu\\-z\mu&\eta\end{pmatrix},\qquad
 W_i=\begin{pmatrix}\alpha_i&\beta_i\\\beta_i&d_i\end{pmatrix}.
 \tag{935.2}
$$
They sum to $I_2$. Indeed $\sum a_i<1/4$, $\sum a_i^2<1/48$, $a_0>1-1/(48m)\ge95/96$, and $\mu<1/(4m)$ imply
$$
 \rho_m:=\frac{z^2\mu^2}{a_0\eta}<\frac1{64a_0}\le\frac3{190}<\frac1{63}.
$$
Thus the pad $W_0$ is positive definite, as are the hard blocks, whose determinants are $w^2a_i^2(1-z^2)>0$. In particular $\alpha_i,d_i>0$ and $\sum\alpha_i=\sum d_i=1$. Set
$$
 Q_s=\frac{\operatorname{diag}(1,s)}{1+s},\quad B_i=\sqrt{Q_s}W_i\sqrt{Q_s},\quad
 b_{m,s}=\sum_{i=0}^m B_i\otimes|i\rangle\langle i|,\quad
 t_m=\sum_{i=0}^m d_i P\otimes|i\rangle\langle i|.
 \tag{935.3}
$$
Both are densities with the stated marginals. Every $B_i$ is faithful, so $t_m$ is actually supported on $b_{m,s}$; $P$ is not an unattached test input. The reference is nonproduct because its $W_i$ are not scalar multiples of $I_2$.

Put $k_i=\alpha_i d_i-\beta_i^2>0$ and $T_i=(1+s)B_i$. The positive two-by-two square-root identity gives
$$
 T_i=\begin{pmatrix}\alpha_i&\sqrt s\beta_i\\\sqrt s\beta_i&sd_i\end{pmatrix},\qquad
 \sqrt{T_i}=\frac{T_i+\sqrt{s k_i}I}{\sqrt{\alpha_i+sd_i+2\sqrt{s k_i}}}.
$$
Squaring verifies the identity using the characteristic equation. The actual return block is $r_i=s^{-1}\sqrt{T_i}P\sqrt{T_i}$, so
$$
 \operatorname{Tr}r_i=d_i,\qquad
 (r_i)_{12}=\frac{\beta_i(\sqrt s\,d_i+\sqrt{k_i})}{\alpha_i+sd_i+2\sqrt{s k_i}}
 \longrightarrow\frac{\beta_i\sqrt{k_i}}{\alpha_i}.
 \tag{935.4}
$$
Each hard block contributes $wz\sqrt{1-z^2}$ in the limit. The positive pad has trace $\eta$, hence $|(r_0)_{12}|\le\eta/2$. For the real number $c_{m,s}=(\operatorname{Tr}_E\mathcal R_b(P))_{12}$ this proves, at each fixed $m$,
$$
 \lim_{s\downarrow0}c_{m,s}\ge c_m:=(1-\eta)c_*-\eta/2,\qquad c_m\longrightarrow c_*.
 \tag{935.5}
$$
Now let $\omega_i=C_E(|i\rangle\langle i|)$ be arbitrary $K$-dimensional densities. No commuting assumption is made; every such ensemble is realized by a measure-and-prepare channel. Define
$$
 (1+s)Cb=\begin{pmatrix}A&\sqrt s Z\\\sqrt s Z&sD\end{pmatrix},\qquad
 A=\sum\alpha_i\omega_i,\quad Z=\sum\beta_i\omega_i=Z^*,\quad D=\sum d_i\omega_i.
$$
Writing its positive root as $\left(\begin{smallmatrix}X&\sqrt s M\\\sqrt s M^*&\sqrt s N\end{smallmatrix}\right)$, with $X,N\ge0$, and squaring gives the exact identities
$$
 X^2+sMM^*=A,\qquad XM+\sqrt s MN=Z,\qquad M^*M+N^2=D.
 \tag{935.6}
$$
Consequently $\mathcal R_{Cb}(P)=\left(\begin{smallmatrix}MM^*&MN\\NM^*&N^2\end{smallmatrix}\right)$ and its retained off-diagonal is $\operatorname{Tr}MN$.

Fix $m,K$ before taking any limit. Along any sequence $s\downarrow0$ with changing encoders, compactness gives a subsequence on which all $\omega_i$ converge. Since $\|M\|_2^2+\|N\|_2^2=\operatorname{Tr}D=1$, pass to a further subsequence for $M,N$. Positivity and (935.6) give $X\to\sqrt A$ and
$$
 \sqrt A M=Z,\qquad M^*M+N^2=D.
$$
For $S=\operatorname{supp}A$ and its projection $\Pi$, strict positivity of all $\alpha_i,d_i$ implies $\operatorname{supp}D=S=\operatorname{span}_i\operatorname{supp}\omega_i$, and $Z=\Pi Z\Pi$. Also $M=M\Pi$ and $N=\Pi N\Pi$. Inverses are now defined only on $S$, after the limit, giving
$$
 \Pi M=L:=A^{-1/2}Z,\qquad \operatorname{Tr}MN=\operatorname{Tr}LN.
 \tag{935.7}
$$
The component $(I-\Pi)M$ may survive; only its trace contribution vanishes. Neither $\operatorname{supp}Z=S$ nor a uniform positive floor for $A$ is assumed. This handles singular encoder limits without passing an inverse through them.

Split $Z=Z_h+Z_p$, where $Z_h=z\sum_{i\ge1}wa_i\omega_i\ge0$ and $Z_p=-z\mu\omega_0\le0$, and put $A_h=\sum_{i\ge1}wa_i^2\omega_i$, $D_h=\sum_{i\ge1}w\omega_i$. The Gram matrices
$$
 \begin{pmatrix}A_h&Z_h\\Z_h&z^2D_h\end{pmatrix}\ge0,\qquad
 \begin{pmatrix}a_0\omega_0&Z_p\\Z_p&\eta\omega_0\end{pmatrix}\ge0
$$
are positive by their scalar blocks and the pad bound. Increasing their upper-left blocks to $A$ and taking Schur complements on $S$ yields $Z_hA^{-1}Z_h\le z^2D_h$, $Z_pA^{-1}Z_p\le\eta\omega_0$. Therefore
$$
 \|L\|_2\le h_m:=z\sqrt{1-\eta}+\sqrt\eta.
 \tag{935.8}
$$
Although $L$ need not be normal, it is similar to the Hermitian matrix $A^{-1/4}ZA^{-1/4}$. Trace-norm triangle inequality thus gives
$$
 \sum_j|\lambda_j(L)|\le\operatorname{Tr}A^{-1/2}Z_h+\operatorname{Tr}A^{-1/2}|Z_p|.
$$
Choose an ordinary orthonormal eigenbasis $e_j$ of $A|_S$, with eigenvalues $\lambda_j>0$, and put $q_i=\langle e_j,\omega_i e_j\rangle\in[0,1]$, $x=\sum_{i\ge1}a_i^2q_i$. Then $\lambda_j\ge wx$. If $x>0$, splitting at $a_i=\sqrt x$ gives
$$
 \sum_{a_i\le\sqrt x}a_iq_i\le2\sqrt x,\qquad
 \sum_{a_i>\sqrt x}a_iq_i\le x/\sqrt x=\sqrt x.
$$
For $x=0$ the hard contribution is zero. Hence $\langle e_j,Z_he_j\rangle/\sqrt{\lambda_j}\le3z\sqrt w$. For the pad, $\lambda_j\ge a_0q_0$ and $z\mu\le\sqrt{\eta a_0}$ give a bound $\sqrt\eta\sqrt{q_0}$. Since $\sum_jq_0=1$ and $\dim S\le K$, Cauchy–Schwarz proves
$$
 \sum_j|\lambda_j(L)|\le e_{m,K}:=3zK\sqrt w+\sqrt{K\eta}.
 \tag{935.9}
$$
This estimates eigenvalues, not singular values. To control the nonnormal part, take a unitary Schur form $L=UTU^*$ and any Hermitian $V$, writing $V'=U^*VU$. The diagonal part of $\operatorname{Tr}TV'$ is bounded by $(\sum|\lambda_j(L)|)\|V\|_2$. The other part is bounded by $\|L\|_2\|\operatorname{strictlower}V'\|_2$. Hermiticity gives
$$
 \|\operatorname{strictlower}V'\|_2^2=\tfrac12(\|V\|_2^2-\sum_j|V'_{jj}|^2)\le\tfrac12\|V\|_2^2,
$$
so $|\operatorname{Tr}LV|\le(\sum|\lambda_j(L)|+\|L\|_2/\sqrt2)\|V\|_2$. Applying this to $V=N$ proves the uniform statement
$$
 \limsup_{s\downarrow0}\sup_{C_E:M_{m+1}\to M_K}|(\operatorname{Tr}\!{}_E\mathcal R_{Cb}(P))_{12}|
 \le b_{m,K}:=e_{m,K}+h_m/\sqrt2.
 \tag{935.10}
$$
Indeed a violation supplies a sequence of encoders whose compact subsequential limit contradicts the bound just proved. Thus for fixed $m,K$ every sufficiently small $s$ works for all encoders, including those approaching singular outputs.

For fixed $K$, $b_{m,K}\to b_*$ as $m\to\infty$. Choose a sufficiently large finite $m$ so $c_m-b_{m,K}>g$, then $\varepsilon>0$ so $c_m-b_{m,K}-2\varepsilon\ge g$, and only then choose $s$ small using (935.5), (935.10). The real retained off-diagonal difference is at least $g$. Since $\|\sigma_x\|=1$, trace duality gives $d_{\rm tr}(u,v)\ge|\operatorname{Re}(u_H-v_H)_{12}|$. Every environmental encoder or decoder preserves that retained density. This proves both parts of (935.1), with the factor $1/2$ canceled by the Pauli expectation's factor two. $\square$

**Theorem 935.2 (One-copy core embedding without sector preservation).** Use a one-dimensional core environment and set
$$
 B=(1-p)Q_s\oplus pb_{m,s},\qquad A=(1-p)P\oplus pt_m,\qquad R=\mathcal R_B(P),\quad0<p<1.
$$
For every fixed total output cap $K$ and $0<g<\gamma_*$ choose $m$ sufficiently large. For every fixed $p$, all sufficiently small $s>0$ satisfy
$$
 d_{\rm tr}(CR,\mathcal R_{CB}(P))\ge pg,\qquad d_{\rm tr}(R,D\mathcal R_{CB}(P))\ge pg
 \tag{935.11}
$$
for all environmental encoders on the entire environment into $M_K$, and all environmental decoders. No core, tag or sector preservation is required; the small-$s$ threshold may depend on $p$.

*Proof.* Let the core output be $\omega_c$ and put $C_0=(1-p)\omega_c$. In the scaled block matrix replace $A,Z,D$ by $A_f=C_0+pA$, $Z_f=pZ$, $D_f=C_0+pD$. Repeat the compact-limit argument at fixed $m,K,p$. On $\operatorname{supp}A_f$ it gives $L_f=A_f^{-1/2}Z_f$, $\operatorname{Tr}MN=\operatorname{Tr}L_fN$. The Gram and eigenbasis arguments, using $A_f\ge pA$, give
$$
 \|L_f\|_2\le\sqrt p\,h_m,\qquad \sum|\lambda_j(L_f)|\le\sqrt p\,e_{m,K}.
$$
Before taking limits, the scaled full reference dominates $\operatorname{diag}(C_0,sC_0)$. Operator monotonicity of the positive square root, followed by its lower diagonal compression, gives $N_s\ge\sqrt{C_0}$, hence $E:=N-\sqrt{C_0}\ge0$ in the limit. Since $\operatorname{Tr}D_f=1$ and $\operatorname{Tr}C_0=1-p$,
$$
 \|E\|_2^2\le\operatorname{Tr}N^2-\operatorname{Tr}C_0=p-\|M\|_2^2\le p.
$$
Here $\operatorname{Tr}N\sqrt{C_0}\ge\operatorname{Tr}C_0$ follows from $E\ge0$. Also $C_0\le A_f$ implies $\|\sqrt{C_0}A_f^{-1/2}\|\le1$, so trace duality yields
$$
 |\operatorname{Tr}L_f\sqrt{C_0}|\le\|Z_f\|_1\le p(\operatorname{Tr}Z_h+\operatorname{Tr}|Z_p|)=2pz\mu.
$$
The Schur bound applied to $E$ gives $|\operatorname{Tr}L_fE|\le pb_{m,K}$. Compactness therefore bounds the uniform small-$s$ limsup of the full recomputed retained coherence by $p(b_{m,K}+2z\mu)$. The original coherence is $pc_{m,s}$. Choose $m$ with $c_m-b_{m,K}-2z\mu>g$, then take $s$ sufficiently small. The retained Pauli witness proves (935.11). $\square$

**Proposition 935.3 (Physical entropy drop and protected-sector finite window).** For the source in (935.3), let
$$
 \delta_{m,s}=D(t_m\|b_{m,s})-D(P\|Q_s).
$$
At fixed $m$, as $s\downarrow0$,
$$
 \delta_{m,s}\longrightarrow\delta_m^0=(1-\eta)[-\log(1-z^2)]+\eta[-\log(1-\rho_m)],\qquad
 \delta_m^0\longrightarrow d_*:=\log(4/3)>0.
 \tag{935.12}
$$
For a product protected core $\beta=Q_s\otimes\gamma_F$, $\alpha=P\otimes\gamma_F$, set $B=(1-p)\beta\oplus pb$, $A=(1-p)\alpha\oplus pt$, $R=\mathcal R_B(P)$. Then the actual partial-trace entropy drop is exactly $\Delta=p\delta_{m,s}$. There are diagonal parameter choices $p_N=\lambda/N$, $m_N\to\infty$, $s_N\downarrow0$, for every fixed $\lambda>0$, such that $N\Delta_N\to\lambda\log(4/3)$ and, for every fixed rare output cap $K$,
$$
 \liminf_N\inf_{C_1,\ldots,C_N}
 d_{\rm tr}\!\left(\bigotimes_{j=1}^NC_jR_N,\ \bigotimes_{j=1}^N\mathcal R_{C_jB_N}(P)\right)
 \ge\lambda e^{-\lambda}\gamma_*>0.
 \tag{935.13}
$$
The infimum is over sector-preserving product environmental encoders fixing the protected core exactly and having rare output dimension at most $K$. The channels may differ across positions and depend on $N$ and the whole family.

*Proof.* Write $c_i=d_i-\beta_i^2/\alpha_i>0$. The trace and determinant of $T_i$ give eigenvalues $\alpha_i+O(s)$ and $sc_i+O(s^2)$. The squared overlap of $|2\rangle$ with its high eigenspace is $O(s)$ by the eigenvector equation and the nonzero limiting gap. At fixed $m$ this proves
$$
 \langle2|\log B_i|2\rangle=\log s+\log c_i-\log(1+s)+o(1).
$$
Since $t_i=d_iP$, its relative entropy is $\sum_i d_i\log d_i-\sum_i d_i\langle2|\log B_i|2\rangle$. Subtracting $D(P\|Q_s)=-\log(s/(1+s))$ cancels the divergent term exactly and leaves $\sum_i d_i\log(d_i/c_i)$. Here $c_i=w(1-z^2)$ for hard blocks and $c_0=\eta(1-\rho_m)$ for the pad. The latter contributes between zero and $\eta\log(63/62)$, proving (935.12). Constants in the spectral expansions need not be uniform in $m$.

The product core has zero entropy drop, so the direct-sum relative-entropy identity with matching weights gives $\Delta=p\delta_{m,s}$ exactly. For a general supported protected core with the same marginals the correct formula is instead
$$
 \Delta=(1-p)[D(\alpha\|\beta)-D(P\|Q_s)]+p\delta_{m,s}.
 \tag{935.14}
$$
The marginal condition alone does not remove the core term.

For the allowed encoders, direct-sum square roots give the two compared returns exactly as $(1-p)\gamma\oplus p\zeta_j$ and $(1-p)\gamma\oplus p\zeta'_j$, where $\gamma=\mathcal R_\beta(P)$, $\zeta_j=C_j\mathcal R_b(P)$ and $\zeta'_j=\mathcal R_{C_jb}(P)$. Both rare masses are exactly $p$. On each sector having exactly one rare position $j$, measure $\sigma_x$ on its retained qubit; use zero on all other sectors. This block-diagonal observable has norm at most one. Orthogonal sectors and (935.1) give
$$
 d_{\rm tr}\!\left(\bigotimes_j C_jR,\bigotimes_j\mathcal R_{C_jB}(P)\right)
 \ge Np(1-p)^{N-1}g.
 \tag{935.15}
$$
Choose $m_N\to\infty$. After each $m_N$ is fixed, choose $s_N<1/N$ small enough that the uniform return estimates and $|\delta_{m_N,s_N}-\delta_{m_N}^0|$ have errors tending to zero. Equation (935.10) allows this without any uniform spectral floor. If one sequence for every fixed $K$ is desired, impose the estimate at cap $K_N=\max(1,\lfloor m_N^{1/4}\rfloor)$; its bound still tends to $b_*$, and embeds every fixed smaller output cap. With $p_N=\lambda/N$ for sufficiently large $N$, (935.12) gives the entropy limit and $Np_N(1-p_N)^{N-1}\to\lambda e^{-\lambda}$. Apply (935.15) for each $g<\gamma_*$ and let $g\uparrow\gamma_*$. Alternatively, fix a sufficiently large $m$ after $K$; this gives a positive gap with loss limit $\lambda\delta_m^0$. All parameter selections use fixed finite $m$ before $s\downarrow0$, never an interchange of these limits. $\square$

**Scope 935.4 (What the witness and entropy do certify).** Theorem 935.2 removes sector preservation only for the one-copy order-$p$ conclusion. Its threshold can be chosen diagonally when $p=p_N$, but no uniform preassigned $s/p$ rate is asserted. Without accessible tags an order-$p$ coherence discrepancy alone does not prove a nonvanishing $N$-copy gap at bounded $Np$. Thus (935.13) retains its sector and product assumptions; it does not cover collective encoders.

The witness survives every environmental decoder at one copy because such a decoder fixes the retained marginal. The tag test also survives environmental decoders preserving the tags and their masses. No bound has been proved here for sector-mixing collective environmental decoders in (935.13), or for arbitrary joint decoders acting on retained and environmental systems. Such a joint decoder can alter the witness, and for a singleton state can simply prepare the target. These results concern specified encoded-original versus recomputed returns, not unrestricted reverse deficiency of whole experiments. No conclusion from the different two-label quantum mechanism of §932 is imported.

The physical source here has no core residual: $\|A-R\|_1=p\|t-\mathcal R_b(P)\|_1\le2p$. Therefore on the stated chart
$$
 \frac{\|A-R\|_1^2}{\Delta}\le\frac{4p}{\delta_{m,s}}\longrightarrow0.
$$
A positive finite-window return-comparison gap and a positive ordinary squared Petz score are different targets; this construction achieves the former, not the latter. Moreover $\Delta$ is the actual entropy drop under discarding the full environment. For any environmental compressor, exact marginal preservation gives
$$
 \Delta=[D(A\|B)-D(CA\|CB)]+[D(CA\|CB)-D(P\|Q_s)].
$$
Both terms are nonnegative by data processing. We computed their sum, not a universal positive lower bound on either term separately; total environmental erasure makes the second zero.

**Sources and verification 935.5.** This is a `repo-derived` full proof adapted from the independently reviewed derivation, *General quantum-output obstruction for an actual ordinary Petz return*, 2026-12-08, persistent artifact `nonproduct-classical-quantum-output-proof.txt`, especially its §§2–9 and 11–12. That review checked the faithful pad, supported source, arbitrary quantum outputs, singular compact limits, Schur estimate, no-sector core bound and physical entropy cancellation; its finite numerical checks are supplementary and are not premises here. The mathematical inputs are standard finite-matrix facts: the spectral theorem and continuous positive square root, operator monotonicity of that root, compactness in fixed dimension, positive block Gram matrices and Schur complements, unitary Schur triangularization, trace duality, Cauchy–Schwarz, direct-sum relative entropy and CPTP data processing. The earlier stochastic-output argument is not used to infer a quantum-output bound. This append preserves the pin's manuscript bytes and numbering, claims no external priority, and makes no claim of Lean verification, freezing or official acceptance.

## 追加锚（本行以下为增补区）

## 936. Untagged product compression at finite true entropy loss

This append extends the product comparison of §935.3 to environmental encoders that may mix every sector.
Use the construction and notation of §935 at Theory pin `f31e3ba13fba399785bd2e1133aaa88805ed43ab`.
In particular $H=\mathbb C^2$, $P=|2\rangle\langle2|$, $Q_s=\operatorname{diag}(1,s)/(1+s)$,
$z=1/2$, $c_*=\sqrt3/4$, $b_*=1/(2\sqrt2)$, and $\gamma_*=c_*-b_*>0$.
Traces are ordinary, logarithms natural, and $d_{\rm tr}(u,v)=\|u-v\|_1/2$.
The effects $W_i=(\begin{smallmatrix}\alpha_i&\beta_i\\\beta_i&d_i\end{smallmatrix})$, rare states $b_{m,s},t_m$,
and constants $\eta,w,\mu,c_m,h_m,e_{m,K},b_{m,K},\delta_{m,s},\delta_m^0$ are exactly those of §935.
Thus $\mu<1/(4m)$, $e_{m,K}=3zK\sqrt w+\sqrt{K\eta}$, and $b_{m,K}=e_{m,K}+h_m/\sqrt2$.

**Theorem 936.1 (Untagged finite-window product obstruction).** Fix $\lambda>0$ and $0<g<\gamma_*$.
For any prescribed finite integer caps $K_N\ge1$, set, for all sufficiently large $N$,
$$
 p_N=\lambda/N,\qquad m_N=\max\{2,\lceil(K_N+1)^4/p_N^2\rceil\}.
$$
There are encoder-independent $s_N\downarrow0$ for which the faithful reference and supported physical source
$$
 B_N=(1-p_N)Q_{s_N}\otimes|c\rangle\langle c|\oplus p_Nb_{m_N,s_N},\qquad
 A_N=(1-p_N)P\otimes|c\rangle\langle c|\oplus p_Nt_{m_N}
$$
have marginals $Q_{s_N},P$. Put $R_N=\mathcal R_{B_N}(P)$.
For every product of environmental CPTP maps $\mathcal C_N=\bigotimes_{j=1}^NC_{N,j}$,
where each output has dimension at most $K_N$, the actual trace-one states satisfy
$$
 d_{\rm tr}\!\left(\mathcal C_N(R_N^{\otimes N}),
 \mathcal R_{\mathcal C_N(B_N^{\otimes N})}(P^{\otimes N})\right)
 \ge1-(1-\kappa_gp_N)^N\ge1-e^{-\kappa_g\lambda},\qquad
 \kappa_g=g^4/40960.
$$
All output records count toward the cap. The channels may vary with position and all physical parameters,
and their outputs may be noncommuting or singular. Their action on $H$ is the identity.
The true entropy drop under discarding the entire environment is
$$
 \Delta_N=D(A_N\|B_N)-D(P\|Q_{s_N})=p_N\delta_{m_N,s_N},\qquad
 N\Delta_N\longrightarrow\lambda\log(4/3).
$$

*Proof.* Fix finite $p,m,K,s$, and abbreviate the encoded original and recomputed returns by
$S=C(R)$ and $T=\mathcal R_{C(B)}(P)$. Write $\omega_c=C_E(|c\rangle\langle c|)$,
$\omega_i=C_E(|i\rangle\langle i|)$, and set
$$
 C_0=(1-p)\omega_c,\quad A=\sum_i\alpha_i\omega_i,\quad
 Z=\sum_i\beta_i\omega_i=Z^*,\quad D=\sum_i d_i\omega_i.
$$
Only these density matrices enter the cq inputs; no dephasing assumption on the channel is required.
The full positive square root, rather than separate roots of overlapping outputs, gives
$$
 F=(1+s)C(B)=\begin{pmatrix}A_f&\sqrt s Z_f\\\sqrt s Z_f&sD_f\end{pmatrix},\quad
 (A_f,Z_f,D_f)=(C_0+pA,pZ,C_0+pD),\quad
 \sqrt F=\begin{pmatrix}X&\sqrt s M\\\sqrt s M^*&\sqrt s N\end{pmatrix},\quad X,N\ge0.
$$
Consequently, at every positive $s$,
$$
 X^2+sMM^*=A_f,\quad XM+\sqrt s MN=Z_f,\quad M^*M+N^2=D_f,
 \qquad T=\begin{pmatrix}MM^*&MN\\NM^*&N^2\end{pmatrix}.
$$
Also $S=P\otimes C_0+pU$, where $U=C(\mathcal R_b(P))\ge0$ has trace one.
Both $S,T$ have trace exactly one: the retained reference marginal is still $Q_s$,
and cyclicity gives $\operatorname{Tr}\mathcal R_{C(B)}(P)=\operatorname{Tr}P=1$.
The signed coherence estimate in the proof of §935.2 states uniformly over these encoders that
$$
 \operatorname{Re}\operatorname{Tr}(S_{12}-T_{12})\ge pg
 \quad\text{for sufficiently small }s,
 \quad\text{provided }c_m-b_{m,K}-2z\mu>g.
$$
This is the fixed-$(p,m,K)$ compactness assertion of §935.2, including singular output limits.
Its support argument and entropy cancellation need not be repeated here.

The new ingredient is a finite-$s$ output-core energy estimate.
Since $F\ge\operatorname{diag}(C_0,sC_0)$, square-root monotonicity gives $N\ge\sqrt{C_0}$.
It follows that $\operatorname{Tr}N^2\ge\operatorname{Tr}C_0=1-p$, hence
$$
 \|M\|_2^2\le p,\qquad N^2\le C_0+pD,\qquad\|N\|\le1.
$$
Only the trace inequality is used; $N^2\ge C_0$ is not needed.
As $\|Z\|_2\le\|Z\|_1\le2z\mu$, the root identities imply
$$
 \begin{aligned}
 \|\sqrt{C_0}M\|_2^2
 &\le\operatorname{Tr}M^*A_fM
 =\|XM\|_2^2+s\|M^*M\|_2^2\\
 &\le(2pz\mu+\sqrt{sp})^2+sp^2=:E_{p,m,s}.
 \end{aligned}
$$
Take the spectral filter $\Pi=1_{[0,p/K]}(C_0)$ and $Q=I-\Pi$.
It has $\operatorname{Tr}\Pi C_0\le p$, while the complementary leakage obeys
$$
 b:=\operatorname{Tr}QMM^*\le(K/p)E_{p,m,s}.
$$
Let $a=(g/4)^2$, and suppose $b\le ap/2$ and $\sqrt b\le gp/4$.
There are two cases, each giving a measurement whose informative outcomes have mass $O(p)$.

If $u:=\operatorname{Tr}QS_{11}\ge ap$, use the binary measurement with event
$|1\rangle\langle1|\otimes Q$. Its probabilities are $u,b\le p$, with $u-b\ge ap/2$.
If $u<ap$, positive-block Cauchy–Schwarz instead gives
$$
 |\operatorname{Tr}QS_{12}|\le\sqrt{up}\le gp/4,\qquad
 |\operatorname{Tr}QT_{12}|\le\sqrt b\le gp/4.
$$
The signed coherence gap therefore leaves
$\operatorname{Re}\operatorname{Tr}\Pi(S_{12}-T_{12})\ge gp/2$.
Use the three-outcome measurement
$$
 |+\rangle\langle+|\otimes\Pi,\quad|-\rangle\langle-|\otimes\Pi,\quad I_H\otimes Q,
 \qquad |\pm\rangle=(|1\rangle\pm|2\rangle)/\sqrt2.
$$
The first two outcomes have total mass at most $2p$ in $S$ and $3p$ in $T$.
Their signed differences $d_+,d_-$ satisfy $d_+-d_-\ge gp$.
Thus, in either case, outcome distributions $u_i,v_i$ and an informative set $J$ satisfy
$$
 \sum_{i\in J}(u_i+v_i)\le5p,\qquad
 \sum_{i\in J}|u_i-v_i|\ge ap/2.
$$
This measurement uses the actual output and retained qubit, with no supplied sector tag.
Cauchy–Schwarz yields the classical Hellinger estimate
$$
 \left(\sum_{J}|u_i-v_i|\right)^2
 \le2\sum_J(u_i+v_i)\sum_i(\sqrt{u_i}-\sqrt{v_i})^2,
 \qquad 1-\sum_i\sqrt{u_iv_i}\ge a^2p/80\ge\kappa_gp.
$$
Zero probabilities cause no difficulty. Choose this measurement separately for each channel.
Bhattacharyya coefficients multiply on product distributions, and their total variation is at least
one minus that coefficient. Measurement contraction proves the asserted trace bound.
Positive roots and marginal factors tensor exactly, so the second compared state really equals
$\bigotimes_j\mathcal R_{C_{N,j}(B_N)}(P)$.

It remains to choose all parameters simultaneously. More generally it suffices to have
$$
 m_N\to\infty,\qquad K_N/\sqrt{m_N}\to0,\qquad K_N/(m_N^2p_N)\to0.
$$
These conditions give $c_m-b_{m,K}-2z\mu\to\gamma_*$.
After fixing each finite $(p_N,m_N,K_N)$, choose $s_N$ below its uniform coherence threshold,
with $|\delta_{m_N,s_N}-\delta_{m_N}^0|\le1/N$, $s_N<s_{N-1}/2$, and
$$
 0<s_N<1/N,\qquad s_N\le p_N^4/(K_N+1).
$$
Indeed the finite-$s$ estimate gives, uniformly over encoders,
$$
 \frac b{p^2}\le\frac{8Kz^2\mu^2}{p}+\frac{(2+p)Ks}{p^2}
 \le\frac{Kz^2}{2m^2p}+\frac{3Ks}{p^2}\longrightarrow0.
$$
This supplies both leakage conditions. The explicit $m_N$ in the theorem satisfies all requirements.
By §935.3 the physical direct-sum identity is exactly $\Delta=p\delta_{m,s}$,
and $\delta_{m,s}\to\delta_m^0\to\log(4/3)$ in the stipulated diagonal order.
This proves the true entropy limit, without a proxy loss or an interchange of limits. $\square$

**Corollary 936.2 (Linear scale count at fixed local memory).** For every fixed integer local cap $k\ge1$,
one may instead take $K_N=k$ and $m_N=N$, with the same conclusions and a suitable diagonal $s_N$.
Indeed $k/\sqrt N\to0$ and $k/(N^2p_N)\to0$.
The filter requirement is $m_N\gg\sqrt{K_N/p_N}$, together with the coherence requirement
$K_N/\sqrt{m_N}\to0$; both hold here. In particular $k=1$ is included.
The thresholds for any finite list of additional fixed-$m$ limits may be imposed on the same $s_N$.

**Scope 936.3.** The result concerns the specified encoded-original and recomputed returns for product channels.
It permits arbitrary sector mixing locally and growing local output caps, with every accessible record charged.
The filter measurement depends on the encoder; its use does not require an encoder-independent test.
The small-$s$ choice is diagonal, with no asserted polynomial precision or condition-number bound.
The entropy is the full physical loss before compression, not a lower bound on either stage of its decomposition.
The collective memory comparison is treated separately in §937.

**Sources and verification 936.4.** This repo-derived append uses §935.2's signed uniform estimate and
§935.3's physical entropy identity at the stated pin, and the supplied proof `petz-untagged-core-filter-append.txt`.
The additional filter, two-case measurement, constants and Hellinger tensorization were checked directly.
This is a mathematical manuscript verification, without external priority, Lean, freezing or official-acceptance claims.

## 追加锚（本行以下为增补区）

## 937. Collective environmental memory: retained spectrum and exact overflow storage

Continue the physical one-core chart of §§935–936 at Theory pin `f31e3ba13fba399785bd2e1133aaa88805ed43ab`.
Here memory means the total dimension $K_N\ge1$ of a joint environmental output, including all records.
Every encoder and decoder in this section fixes the entire retained space $H^{\otimes N}$.
Write $P_N=P^{\otimes N}$, $p_N=\lambda/N$ for large $N$, and choose any integers $m_N\to\infty$.
The reference, source and return are exactly $B_N,A_N,R_N$ of §936.1, not approximations.
For an environmental CPTP encoder $\mathcal C_N$ of cap $K_N$, define the first comparison
$$
 E_N(\mathcal C_N)=d_{\rm tr}\!\left(\mathcal C_N(R_N^{\otimes N}),
 \mathcal R_{\mathcal C_N(B_N^{\otimes N})}(P_N)\right).
$$
The second comparison, with environmental CPTP decoder $\mathcal D_N$, is
$$
 F_N(\mathcal C_N,\mathcal D_N)=d_{\rm tr}\!\left(R_N^{\otimes N},
 \mathcal D_N\mathcal R_{\mathcal C_N(B_N^{\otimes N})}(P_N)\right).
$$
All compared states have trace one, even when the compressed reference is singular.

**Lemma 937.1 (Exact physical one-copy spectrum).** Put $k_i=\alpha_i d_i-\beta_i^2$ and
$$
 h_{m,s}=\sum_{i=0}^m\frac{\beta_i^2}{\alpha_i+sd_i+2\sqrt{s k_i}},\qquad
 \theta_m=\sum_i\beta_i^2/\alpha_i=(1-\eta)z^2+\eta\rho_m\longrightarrow1/4.
$$
The retained rare return is $(\begin{smallmatrix}h_{m,s}&c_{m,s}\\c_{m,s}&1-h_{m,s}\end{smallmatrix})$,
where $c_{m,s}$ is real and $|c_{m,s}|\le1/2$.
Choose $s_N\downarrow0$, after each finite $m_N$ is fixed, so that
$$
 |h_{m_N,s_N}-\theta_{m_N}|\le1/N,\qquad
 |\delta_{m_N,s_N}-\delta_{m_N}^0|\le1/N.
$$
Then $N\Delta_N\to\lambda\log(4/3)$, and the original retained return has exact form and spectrum
$$
 \rho_N:=\operatorname{Tr}_E R_N=
 \begin{pmatrix}p_Nh_N&p_Nc_N\\p_Nc_N&1-p_Nh_N\end{pmatrix},\qquad
 \operatorname{spec}(\rho_N)=\{q_N,1-q_N\},\qquad
 q_N=\frac{1-\sqrt{(1-2p_Nh_N)^2+4p_N^2c_N^2}}2.
$$
In particular $q_N=p_Nh_N+O(p_N^2)$ and $Nq_N\to\nu:=\lambda/4$.
The exact $N$-copy eigenvalues are $q_N^j(1-q_N)^{N-j}$ with multiplicity $\binom Nj$.

*Proof.* The expression for $h$ follows from the square root in (935.4); its fixed-$m$ limit is $\theta_m$.
The original core return is $P$, giving the stated $\rho_N$.
The eigenvalue formula is exact; for $p<1/4$, its eigenvalue equation gives the uniform estimate
$$
 0\le ph-q=\frac{p^2c^2}{1-ph-q}\le\frac{p^2}{4(1-2p)}.
$$
The diagonal choices and the entropy identity of §935.3 prove the limits. $\square$

**Theorem 937.2 (Pure-input rank and Ky Fan converse).** For every joint encoder of cap $K_N$,
both $E_N$ and, for every allowed decoder, $F_N$ are at least
$$
 1-\sum_{\ell=1}^{\min(K_N^2,2^N)}\lambda_\ell(\rho_N^{\otimes N}),
$$
where eigenvalues are decreasingly ordered. In particular, for every integer $1\le j\le N$,
$$
 E_N,\ F_N\ \ge\Pr\{\operatorname{Bin}(N,q_N)\ge j\}
       -K_N^2q_N^j(1-q_N)^{N-j}.
$$
Consequently vanishing error in either optimized comparison requires
$\log K_N/\log N\to\infty$. For the first comparison the sharp small-memory value is
$$
 \inf_{\mathcal C_N}E_N(\mathcal C_N)=1-e^{-\lambda/4}+o(1)
 \quad\text{whenever }K_N=o(\sqrt N),\quad K_N\ge1.
$$

*Proof.* For any density $b$ on $V\otimes\mathbb C^K$ with faithful retained marginal $Q$
and any pure input $u$, the operator $Q^{-1/2}uQ^{-1/2}\otimes I_K$ has rank $K$.
Sandwiching by $\sqrt b$ proves $\operatorname{rank}\mathcal R_b(u)\le K$.
Each of its at most $K$ pure summands has retained Schmidt rank at most $K$; hence
$$
 \operatorname{rank}\operatorname{Tr}_{\rm out}\mathcal R_b(u)\le K^2.
$$
Apply this to $b=\mathcal C_N(B_N^{\otimes N})$ and $u=P_N$.
Let $H_\sigma$ project onto the support of its recomputed retained return $\sigma$.
The encoded original retained return is exactly $\rho_N^{\otimes N}$.
Partial-trace contraction and the test $I-H_\sigma$, followed by the Ky Fan inequality, give the first bound.
An environmental decoder preserves $\sigma$, proving the identical bound for $F_N$.

For the second bound, include all eigenvalues at levels below $j$ and bound every selected remaining
one by $q_N^j(1-q_N)^{N-j}$; eventually $q_N<1/2$.
For fixed $j$, if $K_N^2=o(N^j)$, the lower limit is $\Pr\{\operatorname{Pois}(\nu)\ge j\}$.
If $K_N\le N^L$ on a subsequence, take an integer $j>2L$ to obtain a strictly positive lower bound.
This proves the necessity. Taking $j=1$ gives the claimed small-memory lower limit.

For the matching upper bound, erase the entire environment, using output dimension exactly one.
The first comparison becomes $d_{\rm tr}(\rho_N^{\otimes N},P_N)$.
Diagonalize $\rho_N=U_ND_NU_N^*$ with $D_N=\operatorname{diag}(q_N,1-q_N)$.
The diagonal gap and off-diagonal entry give a real rotation $U_N$ with angle $\varphi_N=O(p_N)$.
Root fidelity is at least $|\operatorname{Tr}(D_NU_N)|=\cos\varphi_N$, so
$$
 d_{\rm tr}(\rho_N^{\otimes N},D_N^{\otimes N})
 \le\sqrt{1-\cos(\varphi_N)^{2N}}=O(\sqrt Np_N)\longrightarrow0.
$$
Exactly $d_{\rm tr}(D_N^{\otimes N},P_N)=1-(1-q_N)^N\to1-e^{-\nu}$.
The triangle inequality proves the matching value. This also handles the boundary $K_N=1$:
erasure is then the only environmental channel, and the finite-$N$ first error is exactly
$d_{\rm tr}(\rho_N^{\otimes N},P_N)$. No matching small-memory value for $F_N$ is needed here. $\square$

**Theorem 937.3 (Exact overflow storage).** For every integer $0\le r\le N$, there is a collective
encoder, and an environmental decoder for the second comparison, with both errors at most
$$
 t_r=\Pr\{\operatorname{Bin}(N,p_N)>r\}
$$
and exact charged output dimension
$$
 K(r)=\sum_{j=0}^r\binom Nj(m_N+1)^j+\mathbf1_{\{r<N\}}.
$$
This construction holds at every positive $s_N$, with no inverse-continuity estimate.

*Proof.* Keep each environmental basis word with at most $r$ non-core positions as its own orthogonal
symbol; send every remaining word to one overflow symbol, and dephase off-diagonal matrix units.
The overflow symbol is used exactly when $r<N$; in particular $K(0)=2$ for $N\ge1$ and
$K(N)=(m_N+2)^N$. This storage construction is separate from the one-dimensional erasure channel.
Write the unnormalized cq blocks as $B_N^{\otimes N}=\sum_eB_e\otimes|e\rangle\langle e|$ and
$R_N^{\otimes N}=\sum_eR_e\otimes|e\rangle\langle e|$, and set
$$
 L=(Q_{s_N}^{\otimes N})^{-1/2}P_N(Q_{s_N}^{\otimes N})^{-1/2},\qquad
 R_e=\sqrt{B_e}L\sqrt{B_e}.
$$
By (935.4) and the core identity,
$$
 \operatorname{Tr}R_e=\operatorname{Tr}LB_e=\prod_{\ell=1}^Nv(e_\ell),\qquad
 v(c)=1-p_N,\quad v(i)=p_Nd_i.
$$
Thus the number of non-core positions has exactly the binomial law used in $t_r$.
Every kept block $B_e$ is unchanged, so recomputation gives its original $R_e$ exactly.
On overflow, the two blocks are $\sum_{e\ {
m bad}}R_e$ and
$\sqrt{\sum_{e\ {
m bad}}B_e}\,L\sqrt{\sum_{e\ {
m bad}}B_e}$.
Each is positive of trace exactly $t_r$, so half their trace-norm difference is at most $t_r$.
Decoding kept symbols to their words and overflow to any fixed word leaves the same good blocks;
the two remaining positive remainders still have trace $t_r$. This proves both bounds. $\square$

**Corollary 937.4 (Polynomial scales and simultaneous product separation).** Since $Np_N=\lambda$,
$t_r\le\lambda/(r+1)$, and for $1\le r<N$, $K(r)\le3[N(m_N+1)]^r$.
Thus $\log K_N/\log[N(m_N+1)]\to\infty$ suffices for vanishing error in both optimized comparisons:
choose an integer cutoff tending slowly to infinity within the cap, or store all words if they fit.
When $\log(m_N+1)=O(\log N)$, this and Theorem 937.2 give the exact criterion
$$
 \text{optimal error tends to zero}\quad\Longleftrightarrow\quad
 \frac{\log K_N}{\log N}\longrightarrow\infty
$$
for each specified comparison, optimizing the decoder as well in the second.
For $m_N=N$ and any fixed integer $k\ge2$, take $r_N=\lfloor\sqrt N\rfloor$.
Storage costs $\exp(O(\sqrt N\log N))\le k^N$ eventually, and its error tends to zero.
On the very same physical sequence, impose also the fixed-local-$k$ thresholds of §936.2 on $s_N$.
Every product encoder with per-copy output cap $k$ then has the positive lower bound of §936.1,
while a collective encoder of total cap $k^N$ succeeds. All thresholds are compatible finite-stage choices.
For $k=1$, total cap is one and Theorem 937.2 instead gives the positive limit $1-e^{-\lambda/4}$.
These statements distinguish total memory from the smaller class of products with fixed local memory.

**Scope and sources 937.5.** These are the two stated return comparisons on a physical chart with
$N\Delta_N\to\lambda\log(4/3)$, and environmental channels fixing the retained system throughout.
The polynomial-scale criterion is complete in its stated regime; no classification at general relative scales is asserted.
The spectrum, rank/Ky Fan proof, matching erasure calculation and exact overflow recomputation were checked
from §935 and the supplied `petz-untagged-collective-probe.txt`; §934's different converse is not required.
This repo-derived manuscript makes no external-priority, Lean-verification, freezing or official-acceptance claim.

## 追加锚（本行以下为增补区）

## 938. Symmetric resonant bridges: exact loss, evacuation and coefficient four

Continue after §937 at Theory pin `01d6d8dc17f71160079e846aca001581b36615e3`.
All spaces below are finite dimensional, with no uniform dimension or rank bound.
Use natural logarithms, Umegaki relative entropy $D$, and the full trace norm $\|\cdot\|_1$.
Let $\mathcal E=\mathrm{id}_H\otimes\mathcal E_E$ be an environmental pinching,
and let $Q,\tau$ be faithful densities with $\mathcal E_E(\tau)=\tau$.
For any density $A=\mathcal E(A)$ set $P=\operatorname{Tr}_E A$ and
$$
 B_0=Q\otimes\tau,\quad R_0=P\otimes\tau,\quad
 U=U^*,\quad \|U\|<1,\quad [U,B_0]=0,\quad
 \mathcal E(U)=0,\quad \mathcal E(U^2)=U^2,
 \qquad B=B_0^{1/2}(I+U)B_0^{1/2}.
$$
These conditions allow arbitrary interacting bridges between two environmental blocks:
there $U$ has off-diagonal form and $U^2$ is block diagonal.
They also allow any number of blocks whenever the displayed symmetry conditions hold;
no decomposition into disjoint partial involutions is required.
Write the actual ordinary Petz return and physical loss as
$$
 R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt B,\qquad
 \Delta=D(A\Vert B)-D(P\Vert Q),\qquad e=\|A-R\|_1.
$$

**Theorem 938.1 (Exact split and bridge comparison).** The reference $B$ is faithful,
$\mathcal E(B)=B_0$, $\operatorname{Tr}_E B=Q$, and
$$
 C:=\log B_0-\mathcal E(\log B)=-\tfrac12\log(I-U^2)\ge0,\qquad
 x:=D(A\Vert R_0),\quad J:=\operatorname{Tr}AC,\quad W:=\operatorname{Tr}R_0C,
 \qquad \Delta=x+J.
 \tag{938.1}
$$
Put $T=\sqrt{I+U}$ and
$$
 a=f(U^2),\qquad
 f(t)=\frac{\sqrt{1+\sqrt t}+\sqrt{1-\sqrt t}}2\quad(0\le t<1).
$$
Then the true return, without requiring $[P,Q]=0$ or $[R_0,U]=0$, satisfies
$$
 R=TR_0T,\qquad \mathcal E(T)=a\ge e^{-C/4},\qquad
 \|R-R_0\|_1^2\le4[1-(\operatorname{Tr}R_0a)^2]\le2W,
 \qquad e\le\sqrt{2x}+\sqrt{2W}.
 \tag{938.2}
$$

*Proof.* Pinching is a bimodule map over its fixed algebra. Thus
$\mathcal E(U^{2j})=U^{2j}$ and $\mathcal E(U^{2j+1})=U^{2j}\mathcal E(U)=0$.
The norm-convergent logarithm and square-root series give
$\mathcal E\log(I+U)=\frac12\log(I-U^2)$ and $\mathcal E(T)=f(U^2)$.
Commutation with $B_0$ gives the logarithm identity in (938.1).
Also $\mathcal E(B)=B_0$, and environmental pinching preserves the retained partial trace;
hence $B$ is a faithful density with the asserted marginal.
Since $A$ is pinched, $\operatorname{Tr}A\log B=\operatorname{Tr}A\mathcal E(\log B)$.
The tensor logarithm identity yields
$D(A\Vert B_0)-D(P\Vert Q)=D(A\Vert P\otimes\tau)$, proving the exact split.
For singular $P$, positivity and $\operatorname{Tr}_E A=P$ imply
$\operatorname{supp}A\subseteq\operatorname{supp}P\otimes E=\operatorname{supp}R_0$.
All occurrences of $\log P$ and $\log R_0$ are restricted to their supports;
the entropies here are finite, and no faithful approximation of $P$ is needed.

Since $\sqrt B=T\sqrt{B_0}=\sqrt{B_0}T$,
$\sqrt{B_0}(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt{B_0}=R_0$ gives $R=TR_0T$.
The matrices $T\sqrt{R_0}$ and $\sqrt{R_0}$ vectorize to unit purifications
of $R$ and $R_0$: $\operatorname{Tr}R_0U=0$ ensures unit norm of the former.
Their overlap is $q=\operatorname{Tr}R_0T=\operatorname{Tr}R_0a\in[0,1]$.
Pure-state trace distance and partial-trace contraction give $4(1-q^2)$.
For $u=\sqrt{1-t}$, $f(t)^2=(1+u)/2\ge\sqrt u$, so
$f(t)\ge(1-t)^{1/8}$, equivalently $a\ge e^{-C/4}$.
Thus $1-q\le W/4$ and $4(1-q^2)\le8(1-q)\le2W$.
Finally full-norm quantum Pinsker gives $\|A-R_0\|_1^2\le2x$;
the triangle inequality proves the last assertion. $\square$

**Corollary 938.2 (Necessary evacuation and rare-block improvement).** If $\Delta>0$ and
$J>0$, then
$$
 \frac{e^2}{\Delta}\le2+\frac{2W}{J}.
 \tag{938.3}
$$
In particular strict score $e^2/\Delta>6+\eta$, $\eta\ge0$, necessarily requires
$J<2W/(4+\eta)$; above six requires $J<W/2$.
For a rare source modification, let $Z=I_H\otimes Z_E$ be a sum of pinching blocks,
$p=\operatorname{Tr}(\tau Z_E)\in(0,1]$, and assume
$ZA(I-Z)=0$ and $(I-Z)A(I-Z)=(I-Z)R_0(I-Z)$.
Then both $Z$ blocks have mass $p$, and, writing $A_Z=ZAZ$,
$$
 x=pD(A_Z/p\Vert (R_0)_Z/p),\qquad
 \|A-R_0\|_1^2\le2px,\qquad
 e\le\sqrt{2px}+\sqrt{2W},\qquad
 \frac{e^2}{\Delta}\le2p+\frac{2W}{J}\quad(J>0).
 \tag{938.4}
$$
Consequently score above $6+\eta$ requires
$J<2W/(6+\eta-2p)$, and above six requires $J<W/(3-p)$.
These are necessary conditions, not constructions of strict sources.

*Proof.* Apply scalar Cauchy--Schwarz to
$\sqrt{2x}+\sqrt{2W}=\sqrt2\sqrt x+\sqrt{2W/J}\sqrt J$.
The direct-sum entropy identity and conditional Pinsker give (938.4);
repeat Cauchy--Schwarz with $\sqrt{2p}$ in place of $\sqrt2$.
No division by $J$ is made when $J=0$; the triangle bounds remain valid.
If $W=0$, they give $e^2\le2x\le2\Delta$ (or $2px$ in the rare case),
so strict excess is impossible. When $J=0<W$, evacuation is automatic
but the quotient bounds involving $W/J$ assert nothing. $\square$

**Theorem 938.3 (Uniform coefficient four for commuting cost).** Under the same hypotheses,
if $[R_0,C]=0$, then at every loss, including zero,
$$
 e^2\le4\bigl(1-e^{-x-J/2}\bigr)\le4x+2J\le4\Delta.
 \tag{938.5}
$$
This does not require $J\ge W/2$, nor commutation of $A$ with $R_0$ or $C$.

*Proof.* Vectorize $\sqrt A$ and $T\sqrt{R_0}$ directly.
They are unit purifications of $A$ and the true $R$, not of an auxiliary return.
Since $A,R_0$ and their square roots are pinched, their overlap is
$$
 g=\operatorname{Tr}\sqrt A\,T\sqrt{R_0}
   =\operatorname{Tr}\sqrt A\,a\sqrt{R_0}.
$$
As $U^2=I-e^{-2C}$, $a$ is a function of $C$.
Choose a common eigenbasis $y$ for $R_0,C$, with eigenvalues $r_y,c_y$,
and an eigenbasis $x'$ for $A$, with eigenvalues $\lambda_{x'}$.
On $\lambda_{x'}>0,r_y>0$ put
$\mu_{x'y}=\lambda_{x'}|\langle x'|y\rangle|^2$; these weights sum to one.
Support inclusion makes all omitted zero-$r_y$ overlaps vanish.
The positive product $a\sqrt{R_0}$ makes $g$ real and nonnegative, and scalar Jensen gives
$$
 g\ge\sum_{x',y}\mu_{x'y}
   \exp\!\left[-\tfrac12(\log\lambda_{x'}-\log r_y)-\tfrac14c_y\right]
 \ge\exp(-x/2-J/4).
$$
Here the weighted logarithmic difference is exactly $D(A\Vert R_0)=x$,
and the weighted $c_y$ is exactly $J$; no measured or surrogate entropy is substituted.
Pure-state comparison and partial trace give $e^2\le4(1-g^2)$,
and $1-e^{-v}\le v$ proves (938.5). $\square$

**Scope and proof lineage 938.4.** Current request 1751 strengthens the supplied
`petz-strict-compression-structure-proof.txt`, §§2–6: its exact split, disjoint-involution
bridge comparison, weighted evacuation test and rare-mass Pinsker argument are retained.
The supplied `petz-resonant-bridge-coefficient-four-brief.txt` proposes the interacting-$U$
extension and direct commuting-cost comparison; the complete algebra above verifies both independently.
This is a repo-derived manuscript argument, using the spectral theorem, quantum Pinsker,
scalar AM--GM/Jensen, and purification contraction; no external-priority claim is made.
A targeted search in Continuations XI–XII at the stated pin found no duplicate of these criteria.
The coefficient-four formula in §917.3 is a $\limsup$ bound in §916.1's product-main chart,
with its stated spectral-floor and scaling hypotheses; (938.5) is instead an exact finite-state bound.
The return-memory comparisons of §§935–937 are distinct from this actual-source score.
All displayed constants are uniform over rank, dimension, collapsing faithful $Q,\tau$,
singular $P$, and bridge strengths tending to saturation while $\|U\|<1$ at each instance.
Exact saturation, nonresonant references and sources with $A\ne\mathcal E(A)$ are outside this proof.
No coefficient sharpness, unrestricted compression theorem, resolution of $C(2)=6$,
Lean verification, freezing or official acceptance is asserted.

## 追加锚（本行以下为增补区）
