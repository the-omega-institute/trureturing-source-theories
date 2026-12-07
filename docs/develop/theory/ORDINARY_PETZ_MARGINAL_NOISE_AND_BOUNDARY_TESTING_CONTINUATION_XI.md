# Ordinary Petz marginal noise and boundary testing — continuation XI

> **Permanent source contract.** The atomizer is `generic-v1`. This manuscript contains ordinary mathematical proofs. The main repository records formalization and freezing. New numbered sections follow the final append anchor.

This continuation begins at §823 and uses the physical model, separation bounds and Hardy identity of Continuation X §§805–822 at Theory revision `e9e5fab2d29bb2959d47daa78239b202db878a52`. The main-library pin is `0037ae00bd990aacced5c7a6f73191447d3a502d`, with Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. All logarithms are natural. [Continuation X](https://github.com/the-omega-institute/trureturing-source-theories/blob/e9e5fab2d29bb2959d47daa78239b202db878a52/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_X.md)

The trace localization and simultaneous-collapse bound in §823 are analytic deductions. The external boundary input is Yang's identity for the Umegaki deficit and the vanishing of the Schwarz defects for a partial-trace adjoint. [Tai-Hsuan Yang, *Quantum data processing equality*, arXiv:2609.33815v2, Theorem II.1 and Appendix A](https://arxiv.org/html/2609.33815v2#S2.Thmtheorem1)

## 823. The simultaneous qubit collapse

Consider supported, finite joint states $A,B$ with retained qubit marginals $P,Q$. Use their positive population pairs $(p_0,p)$ and $(q_0,q)$ and write $a=\log(p_0/p)$, $b=\log(q_0/q)$, $\delta=b-a$, and $g_0=\log(p_0/q_0)$. Define the true loss $\Delta=D(A\Vert B)-D(P\Vert Q)$ and the ordinary Petz trace error $e=\|A-\sqrt BQ^{-1/2}PQ^{-1/2}\sqrt B\|_1$. The retained operators in joint products are lifted by the environment identity.

**Lemma 823.1 (Compact frequency suppression of a physical rare discrepancy).** Let $X=\sqrt A$, $Y=\sqrt B$, and $Z$ be any scalar multiple of the full physical cell discrepancy $D_1=XP_1Q_1-\sqrt{p/q}\,P_1Q_1Y$. Put $x=\beta_{ab}-g_0=\log(\lambda_a/\mu_b)-g_0$ on the positive joint eigenpairs. Define $\mathcal M_\psi$ to multiply an entry there by $\psi(x)$ and to set the other entries to zero. If $\psi$ is twice continuously differentiable with compact support, then
$$
\|X\mathcal M_\psi(Z)\|_1
\le\left(\sqrt p\,\|\widehat\psi\|_{L^1}
+e^{g_0/2}\sqrt q\,\|\widehat{e^{x/2}\psi}\|_{L^1}\right)\|Z\|_2 .
$$
Use the Fourier normalization $\psi(x)=\int_{\mathbb R}\widehat\psi(t)e^{itx}\,dt$. The two Fourier norms are bounded uniformly on any fixed compact support with uniform bounds on the function and its first two derivatives.

*Proof.* On the two positive joint supports the multiplier is the Fourier average of $N\mapsto e^{-itg_0}A^{it}NB^{-it}$. Thus its trace-norm operator bound is $\|\widehat\psi\|_{L^1}$, including the support compressions. The same holds for $e^{x/2}\psi$. Splitting the full $Z$ on the right gives
$$
X\mathcal M_\psi(Z)
=\mathcal M_\psi(XZQ_0)+e^{g_0/2}\mathcal M_{e^{x/2}\psi}(ZQ_1Y).
$$
The second identity uses the exact entrywise relation $\sqrt{\lambda_a}=e^{(x+g_0)/2}\sqrt{\mu_b}$. The source term in $D_1Q_0$ vanishes since $Q_1Q_0=0$. Hence $ZQ_0=P_1ZQ_0$, and $\|XZQ_0\|_1\le\sqrt p\,\|Z\|_2$. Also $\|ZQ_1Y\|_1\le\|Z\|_2\sqrt q$. The Fourier bound follows by the triangle inequality. The uniformity of the Fourier norms follows from the direct $L^1$ estimate at low frequency and two integrations by parts at high frequency. $\square$

**Theorem 823.2 (Coefficient six in simultaneous collapse with unrestricted log-odds difference).** For any sequence of such states with $a,b\to+\infty$ and $0<\Delta\to0$,
$$
\limsup \frac{e^2}{\Delta}\le6.
$$
The finite environment dimension, source rank and joint coherence can vary without a uniform bound.

*Proof.* First fix a bound $|\delta|\le M$ along the sequence. Use the central group $C=\{00,11\}$ at $g_0$ and the low and high singleton representatives $g_0-a,g_0+b$. Their minimum spacing $d=\min(a,b)$ tends to infinity. The notation $D_0,D_1,D_-,D_+$, $D_{J,C}$ and $H_i$ is from Continuation X §§812–815. The physical difference $\Delta-\mathcal L$ is $\mathcal R$.

The lower-boundary estimate of Theorem 812.1 applies once $|\delta|1024/d\le 1/100$, so the norm of the discarded group source array is $O(\sqrt{\Delta/d})$. For the logistic comparison, use the four scalar coordinates of Proposition 812.2 with the central coefficients $D_C=D_0+D_1$ and $\delta D_1$. On $|\delta|\le M$ the two central functions $1,(e^{it\delta}-1)/\delta$, with derivative value $it$ at zero, form a continuous family with uniformly positive Gram matrices. Indeed each pair is independent on the full real line and the parameter interval is compact. Their pairings with each singleton vanish uniformly as $d\to\infty$ by decay of the logistic Fourier transform $k$ and of $k'$, as in Proposition 812.2. The other off-diagonal singleton entry vanishes as well. Consequently $\|D_C\|_2+\|\delta D_1\|_2+\|D_-\|_2+\|D_+\|_2=O_M(\sqrt\Delta)$, and the total energy of the central block and the two singletons is at most $\mathcal L+o(\Delta)$. The central block energy is exactly
$$
\|D_0+k(\delta)D_1\|_2^2+(1-k(\delta)^2)\|D_1\|_2^2 .
$$
For $\delta=0$ the expression gives $\|D_C\|_2^2$.

For bounded $\delta$ the trace decomposition follows directly from the group masks. Write $D=X-S$, where $S=P^{1/2}Q^{-1/2}Y$. The three full group discrepancies sum to $D$, so $\|D\|_2=O_M(\sqrt\Delta)$. Let $D_J$ sum the selected discrepancies and let $H$ sum the amplified reference amplitudes $H_i$ over the three groups. Their Hilbert–Schmidt norms are $O_M(\sqrt\Delta)$. For $D_J$ this follows from the full group estimates. For each $H_i$, write the masked reference array as the masked source array minus the masked discrepancy array. The resulting bound uses Theorem 812.1 and the full group estimates.

The difference $D-D_J+H$ consists of the discarded source arrays and the discarded reference arrays with $\mu_b e^{g_i}\le\lambda_a$. The latter are zero on zero joint eigenvalues. On other entries of those arrays, unselectedness gives $\beta_{ab}\ge g_i+d/2$. The reference amplitude is at most $e^{-d/4}$ times the source amplitude for a singleton. In the central group its absolute value is at most
$$
e^{-d/4}\bigl(|A_0+A_1|+\tfrac12 e^{M/2}|\delta A_1|\bigr),
\qquad A_i=\sqrt{\lambda_a}z_i.
$$
Theorem 812.1 bounds the two terms on unselected central pairs in Hilbert–Schmidt norm by $O(\sqrt{\Delta/d})$ and $O(\sqrt{d\Delta})$, respectively. Thus $\|D-D_J+H\|_2=o(\sqrt\Delta)$, and $A-S^*S=XD+D^*X-D^*D$ gives the linear trace expansion with an $o(\sqrt\Delta)$ remainder.

For the central and lower groups, their high-reference masks on positive source rows satisfy $\beta_{ab}\le g_0-d/2$. Selection of the low group gives $\beta_{ab}\le g_0-a/2$. Thus Lemma 822.1 with $T=I$ makes all three terms negligible in trace norm. Set $G=D_{J,+}-H_+$ and $w=\|G\|_2$. Then
$$
e/2\le w+\|XD_{J,C}\|_1+o(\sqrt\Delta),\qquad
w^2+\|D_0+k(\delta)D_1\|_2^2\le\mathcal L+o(\Delta).
$$
The second estimate uses that $G=D_++o(\sqrt\Delta)$ in Hilbert–Schmidt norm by the discarded source and low reference estimates for the high singleton.

We localize the central trace. Fix small $h>0$ such that $hM\le 1/100$ and set $T=1024/h$. For selected central pairs with $x<-T$, Lemma 822.1 and the central group norm bound give an $O_M(e^{-T/2})\sqrt\Delta$ trace contribution. For $x>T$, the lower boundary functions of Lemma 817.1 apply for bounded $\delta$ because its outside cells are the two discarded singletons, with the same source and reference estimates. On $[h,2h]$ rescale time by $h$ and use the Gram bound $I/128$ for $1,(e^{it\delta}-1)/(h\delta),e^{itx}$ from the estimates of Theorem 812.1, since $hx>1024$ and $|h\delta|\le 1/100$. With $A_i=\sqrt{\lambda_a}z_i$ and $A_C=A_0+A_1$, the three coefficients are $(-A_C,-h\delta A_1,A_C)$. Because the weight is bounded below by a positive constant times $h^{-2}$, this gives
$$
\sum_{J=\{C\},\,x>T}\bigl(|A_C|^2+h^2|\delta A_1|^2\bigr)
\le O(h)\bigl(\mathcal R+o(\Delta)\bigr).
$$
Here the little-oh is for fixed $h$. The discrepancy obeys $|D_C|\le |A_C|+e^{-x/2}e^{M/2}|\delta A_1|/2$ for $x>T$. For a smooth cutoff $\chi$ equal to one on $[-T,T]$, between zero and one everywhere and supported in $[-2T,2T]$, these tail bounds and Hölder give
$$
\limsup\frac{\|XD_{J,C}-X\mathcal M_\chi(D_C)\|_1}{\sqrt\Delta}
\le C_M\left(e^{-T/2}+\sqrt h+e^{-T/2}/\sqrt h\right).
$$
For large enough $d$ the whole support of this multiplier selects the central group. Here $C_M$ is independent of $h$.

For fixed $h$, Lemma 823.1 with $Z=(1-k(\delta))D_1$ shows that $X\mathcal M_\chi(D_C)$ differs from $X\mathcal M_\chi(D_0+k(\delta)D_1)$ by $o(\sqrt\Delta)$. This follows since $(1-k(\delta))/\delta$ is bounded with continuous value at zero and $\|\delta D_1\|_2=O_M(\sqrt\Delta)$. At exact coalescence $Z=0$. The multiplier is a contraction in Hilbert–Schmidt norm, so the logistic budget above and Hölder give $w^2+\|XD_{J,C}\|_1^2\le\mathcal L+o(\Delta)$ after taking the sequence limit followed by $h\downarrow0$.

For the Hardy budget use the exact two-cell resolvent identity of Lemma 820.1. On the compact support of $\chi$, set $r=e^{-x/2}$, $u=e^{\delta/2}$, $c=(1-u)D_1$ and $w_r(s)=(1+s)/(1+rs)$. With the probability measure $d\nu(s)=2s(1+s)^{-3}\,ds$, write $m(r)=\int w_r\,d\nu$ and $\alpha(r,u)=(\int w_r(s)/(u+s)\,d\nu(s))/m(r)$. Pointwise Cauchy–Schwarz in the resolvent representation gives
$$
m(r)|D_C+\alpha(r,u)c|^2
\le \int w_r(s)\left|D_C+\frac{c}{u+s}\right|^2\,d\nu(s)=\mathcal E.
$$
Here $\mathcal E$ is the sum of the full lower and quarter Hardy energies of the selected group at that pair. The uniform truncation needed to sum $\mathcal E$ on the compact support is the argument of Theorem 821.2. In detail, the three Newton divided differences in frequencies $0,\delta,x$ extend continuously to coincident nodes. Their Taylor expansions in time start at distinct orders $0,1,2$ with nonzero leading coefficients. They therefore have uniformly positive Gram matrix on a fixed interval away from zero over the compact $(\delta,x)$ range. Their derivatives on a neighborhood of zero are uniformly bounded. Since the lower function vanishes at zero, its deleted lower energy on $|t|<\epsilon$ is at most a constant times $\epsilon$ times its energy on the fixed interval. Apply Lemma 817.1 on the compact selected set and take the sequence limit then $\epsilon\downarrow0$ to bound the sum of $\mathcal E$ by $\mathcal R+o(\Delta)$.

The singleton bound of Theorem 818.1 gives $m(r)\ge 3/(2+r^2)$. In the trace dual of $X\mathcal M_\chi(D_C+\alpha(r,u)c)$ the complementary weight is accordingly bounded by $(2\lambda_a+e^{g_0}\mu_b)/3$. The row and column square sums of a contraction are at most one and $|\chi|\le1$, so the trace norm squared is at most $((2+e^{g_0})/3)(\mathcal R+o(\Delta))$. The error $X\mathcal M_{\chi\alpha(r,u)}(c)$ is $o(\sqrt\Delta)$ by Lemma 823.1. Indeed $c$ is the stated scalar multiple of the physical rare discrepancy, its Hilbert–Schmidt norm is $O_M(\sqrt\Delta)$, and the multiplier has uniform first and second derivative bounds since $r,u$ range over compact positive intervals. This argument uses $p,q\to0$. Thus $v=\|XD_{J,C}\|_1$ satisfies $v^2\le\mathcal R+o(\Delta)$ after taking the sequence limit and then $h\downarrow0$.

Combine the Hardy and logistic bounds to get $w^2+2v^2\le\Delta+o(\Delta)$. The trace expansion and $(w+v)^2\le(3/2)(w^2+2v^2)$ give the claim for bounded $\delta$. For a sequence with unrestricted $\delta$, extract a subsequence attaining the limsup and then one with $\delta$ convergent in the extended real line. A finite limit uses the bounded case, a negative infinite limit uses Theorem 818.1, and a positive infinite limit uses Theorem 822.2. This proves the asserted bound for the full simultaneous collapse. $\square$

## 追加锚（本行以下为增补区）
