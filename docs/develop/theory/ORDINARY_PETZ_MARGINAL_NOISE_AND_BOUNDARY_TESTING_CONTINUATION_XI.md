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

## 824. Collapse of the retained source with a noncollapsing reference

Use the finite supported partial-trace model of §823. The smaller retained source eigenvalue tends to zero, the smaller retained reference eigenvalue is bounded away from zero, and the true loss tends to zero through positive values. We first work with a positive retained source spectrum. Put $b=\log(q_0/q)$, $a=\log(p_0/p)$, and write the two groups of retained frequencies as
$$
g_k,\ g_k+b,\qquad g_k=\log(p_k/q_0),\quad k=0,1 .
$$
Thus $g_0-g_1=a\to\infty$ and $0\le b\le M$ for one fixed $M$. Group 0 is the high source row, and group 1 is the low source row.

**Lemma 824.1 (A weighted two-frequency bound).** Let $r>0$, $u\ge1$, $q_0=u^2/(1+u^2)$, and let $K$ have diagonal one and off-diagonal entry $k(2\log u)$, with $k$ as in Continuation X §807. For $D=(D_0,D_1)\in\mathbb C^2$ put
$$
E=D^*KD+\int_0^\infty\frac{2t}{1+t}
     \left|\frac{D_0}{r+t}+\frac{D_1}{ru+t}\right|^2dt.
$$
Put $c(u)=\min\{1/12,7/(24u)\}$. Then $|D_0+D_1|^2\le ((17+q_0r^2)/12-c(u))E$.

*Proof.* Set $k=k(2\log u)$. If $k\ge1/2$, the symmetric logistic coordinate bounds the squared sum by $2D^*KD/(1+k)\le 4E/3$. This includes $u=1$ and gives the claimed bound since $c(u)\le1/12$. For $k\le1/2$, change variables $t=rs$ in the integral. It becomes $\int w_r|F|^2d\nu$, with
$$
F(s)=D_0+\frac{1+s}{u+s}D_1,\qquad
d\nu(s)=\frac{2s}{(1+s)^3}ds,\qquad w_r(s)=\frac{1+s}{1+rs}.
$$
Put $\theta=\int(1+s)/(u+s)\,d\nu(s)$ and $\ell=(1/2,1-\theta/2)$. The sum is $\ell D+\frac12\int F\,d\nu$. Cauchy–Schwarz in the direct sum of the logistic and weighted integral spaces bounds its squared modulus by $E$ times
$$
\ell K^{-1}\ell^*+\tfrac14\int w_r^{-1}d\nu .
$$
Since $0\le\theta\le1$, the second component of $\ell$ lies in $[1/2,1]$. The quadratic $1/4+y^2-ky$ is increasing on this interval for $k\le1/2$. Hence
$$
\ell K^{-1}\ell^*\le\frac{5/4-k}{1-k^2}
\le\frac54-\frac38k\le\frac54-\frac{1}{12u^2}-\frac{7}{24u}.
$$
The middle inequality follows from $1-5k/4\ge3/8$. The last uses $k=2u\log u/(u^2-1)\ge1/u$, which follows from $\log v\ge1-v^{-1}$ at $v=u^2$. The probability measure $\nu$ has $\int s/(1+s)\,d\nu=2/3$, so $\tfrac14\int w_r^{-1}d\nu=1/12+r/6$. Finally $2r\le q_0r^2+1/q_0$ and $1/q_0=1+u^{-2}$ give the stated factor with a saving of at least $c(u)$. $\square$

**Theorem 824.2 (Coefficient six for source-only collapse).** For any sequence in the finite supported partial-trace model with $p\to0$, $\liminf q>0$ and $0<\Delta\to0$, the full trace error of the actual ordinary Petz recovery obeys $\limsup e^2/\Delta\le6$. More precisely, if $q\ge q_*>0$ eventually, then $\limsup e^2/\Delta\le6-4c_*$ with $c_*=\min\{1/12,(7/24)\sqrt{q_* /(1-q_*)}\}$. This holds for arbitrary finite environment dimensions and joint ranks, including sequences with pure retained source states.

*Proof.* Use $X=\sqrt A$, $Y=\sqrt B$, and the mixed joint eigenbases of Continuation X §805. Write $A_{kj}=\sqrt{\lambda_a}z_{kj}$ and $B_{kj}=e^{f_{kj}/2}\sqrt{\mu_b}z_{kj}$ for the entrywise source and reference amplitudes, with $z_{kj}=\langle u_a,P_kQ_jv_b\rangle$. Put $D_{kj}=A_{kj}-B_{kj}$. A superscript $C$ denotes the sum over a group's two cells, so $A^C_k=A_{k0}+A_{k1}$ and likewise for $B,D$. Select the nearest group representative to $\beta=\log\lambda_a-\log\mu_b$ on the positive pairs, and select no group at zero joint eigenvalues. Fix a deterministic tie rule. We give the estimates for $p>0$ first.

*Discarded source amplitudes.* Set $L=4096/a$ and $\epsilon=bL$. For late data $|\epsilon|\le1/100$. On scaled time $s\in[1,2]$ a group is described by the functions $1,\phi_\epsilon(s)=(e^{i\epsilon s}-1)/\epsilon$ and the other group by their common phase shift at distance $4096$. At $\epsilon=0$ use $\phi_0(s)=is$. Each diagonal Gram block dominates $I/64$ by Continuation X Theorem 812.1. For any cross pairing, integration by parts bounds its absolute value by $12/4096$: each factor is bounded by two and has derivative bounded by one, giving endpoint sum at most eight and integral of the derivative at most four. The full Gram dominates $I/128$ since two such cross entries per row cost at most $24/4096$.

Apply this Gram bound to the shift difference of the lower-boundary function on $s,v\in[1,2]$, as in Theorem 812.1. The shift subtracts the native term and replaces the two source coefficients of a group by $A_{kj}m_{kj}(v)$, where
$$
m_{kj}(v)=e^{iL(f_{kj}-g_0)v}-e^{iL(\beta-g_0)v}.
$$
If the group is unselected on a positive pair, both scaled frequencies lie at distance at least $2048-1/100$ from the scaled native frequency. Thus $\int_1^2|m_{kj}|^2dv\ge1$ by integration of the exponential. Also $|m_{k1}-m_{k0}|\le|\epsilon|v$. Applying the Gram bound first in $s$ controls
$$
\int_1^2\bigl(|A_{k0}m_{k0}+A_{k1}m_{k1}|^2+|\epsilon A_{k1}m_{k1}|^2\bigr)dv
$$
by a constant times the original squared lower-boundary norm on $[1,4]$ in scaled time. The relation
$A^C_k m_{k0}=A_{k0}m_{k0}+A_{k1}m_{k1}-A_{k1}(m_{k1}-m_{k0})$
then controls $|A^C_k|^2+|\epsilon A_{k1}|^2$ by the same energy up to a universal constant. When the reference eigenvalue vanishes, support inclusion makes the native source entry zero, and the unshifted Gram gives the estimate for both groups. Summing and using the physical lower-boundary weight, which is at least a fixed positive multiple of $L^{-2}$ on $[L,4L]$, gives
$$
\sum_{\text{unselected } k}\left(|A^C_k|^2+L^2|b A_{k1}|^2\right)=O(L\Delta).
$$
The sum is over joint pairs and both groups. The supported lower integral is obtained as in §805, with its zero-reference case.

*Logistic array budget.* Within either group use the uniformly coercive coordinates $1,(e^{itb}-1)/b$ for $0\le b\le M$, as in Theorem 823.2. Cross-group pairings tend to zero uniformly. They are values of $k$, first difference quotients, or second difference quotients across distances at least $a-2M$. The explicit logistic Fourier transform and its first two derivatives decay at infinity. Thus the sum of the full individual group logistic energies is at most $\mathcal L+o(\Delta)$, and
$$
\sum_k(\|D^C_k\|_2^2+\|bD_{k1}\|_2^2)=O_M(\Delta).
$$
In particular, the squared norm of the total root discrepancy is $O_M(\Delta)$.

*Trace localization.* With $S=P^{1/2}Q^{-1/2}Y$, let $D=X-S$. Let $D_{J,k}$ retain the full group discrepancy at selected entries, and $H_k$ retain its reference amplitude at unselected entries with $\mu_b e^{g_k}>\lambda_a$, where $\mu_b$ here denotes the joint reference eigenvalue. Each $H_k$ has norm $O_M(\sqrt\Delta)$, because it is the masked source amplitude minus the masked discrepancy. The other discarded reference amplitudes vanish on zero joint eigenvalues. On positive pairs their representative satisfies $\beta\ge g_k+a/2$. The exact group reference amplitude there satisfies
$$
|B^C_k|\le e^{-a/4}\bigl(|A^C_k|+\tfrac12 e^{M/2}|b A_{k1}|\bigr).
$$
The discarded source bound therefore gives $\|D-\sum_k(D_{J,k}-H_k)\|_2=o(\sqrt\Delta)$. Both amplified terms have $\beta\le g_0-a/2$ on positive source rows. The selected low group also obeys this inequality. Lemma 822.1 with $T=I$ makes all three terms negligible in the source-weighted trace norm. The Gram identity $A-S^*S=XD+D^*X-D^*D$ now yields
$$
e/2\le \|XD_{J,0}\|_1+o(\sqrt\Delta).
$$

Set $x=\beta-g_0$ and fix small $h>0$ with $hM\le1/100$. The selected high group with $x<-4096/h$ contributes $O_M(e^{-2048/h})\sqrt\Delta$ by Lemma 822.1. For $x>4096/h$, use the lower-boundary window $[h,2h]$. On rescaled time the two groups and the native exponential have pairwise representative gaps at least $4096$ for late data. The same integration-by-parts bounds as above, now for block sizes two, two and one, give a uniform positive Gram lower bound. Indeed a row sum of cross entries is at most $4\cdot12/4096<1/64$, and each diagonal block dominates $I/64$. The actual lower-boundary coefficients include $-A_0^C,-hb A_{01}$. The weight on the window has minimum at least $c h^{-2}$ for a universal $c>0$. Consequently the upper tail satisfies
$$
\sum_{J=0,\,x>4096/h}\left(|A_0^C|^2+h^2|bA_{01}|^2\right)
=O(h\Delta).
$$
Since $|D^C_0|\le |A_0^C|+e^{-x/2}e^{M/2}|bA_{01}|/2$ on that tail, its trace contribution is $O_M(\sqrt h+e^{-2048/h}/\sqrt h)\sqrt\Delta$. It suffices to bound the trace of the high group on each fixed compact interval $|x|\le T$ before sending $T=4096/h$ to infinity.

*Hardy energy on the compact high group.* On its selected positive pairs, the terms of the actual lower and quarter boundary functions in the high frequencies $0,b,x$, after demodulation by $g_0$, are
$$
F_\vartheta(t)=A_0^C e^{itx}
 -A_{00}e^{-\vartheta x}
 -A_{01}e^{\vartheta(b-x)}e^{itb},
\qquad \vartheta=0,1/4 .
$$
Replacing the native coefficient $A_0^C+A_1^C$ by $A_0^C$ has weighted error $o(\sqrt\Delta)$ on the lower boundary truncated at $|t|\ge\varepsilon>0$ and on the full quarter boundary. This follows from the discarded grouped source norm and integrability of both indicated weights. The remaining terms of the actual functions are in the low group at frequencies $-a,-a+b$. The coefficients of that group may be kept without a separate smallness estimate.

For either of the two weights, the high span has the stable Newton basis of the exponential at nodes $0,b,x$, using derivatives at repeated nodes. The low span has the stable basis $e^{-iat}$ times $1,(e^{itb}-1)/b$. The diagonal Gram matrices of these bases are uniformly positive definite on the compact parameters $(b,x)$, as follows from their distinct leading Taylor orders and the positivity of the weights on an interval. Cross pairings tend to zero uniformly as $a\to\infty$. Before multiplication by $e^{\pm iat}$ the pairwise products form a compact family in the weighted $L^1$ space, by dominated convergence and polynomial bounds in time from the divided-difference formula. Approximate the family by a finite net and apply the Riemann–Lebesgue lemma. Thus the total squared norm bounds $(1-o(1))$ times the high squared norm, uniformly in all coefficients. The same conclusion holds after summing over the selected compact pairs. For supported singular states apply the faithful regularization of Lemma 817.1 to the exact nonnegative Hardy integrals on the original positive joint pairs. The argument therefore bounds the sum of the truncated lower and full quarter norms of the displayed functions by $\mathcal R+o(\Delta)$.

On the compact range, $F_0(0)=0$. Its Newton coefficients are bounded by its norm on a fixed interval away from zero, with a uniform constant, and the basis derivatives are uniformly bounded on a neighborhood of zero. Thus the deleted lower energy on $|t|<\varepsilon$ is $O_{M,T}(\varepsilon)$ times the lower energy there measured on the fixed interval. First take the sequence limit then $\varepsilon\downarrow0$. The sum of the full high Hardy energies is at most $\mathcal R+o(\Delta)$. By Lemma 820.1 the energy at each pair is the resolvent integral in Lemma 824.1 with $r=e^{-x/2}$ and $u=e^{b/2}$. The formula of Lemma 820.1 uses the two scalar frequencies and holds for the full bounded range of $b$.

*Trace duality.* Restrict the full high group logistic energy to the same compact selected entries. It is nonnegative and the preceding budget bounds it by $\mathcal L+o(\Delta)$. With the Hardy bound, Lemma 824.1 gives pointwise
$$
\frac{|D^C_0|^2}{(17+q_0r^2)/12-c_*}\le E .
$$
For any contraction $W$, Cauchy–Schwarz in the trace dual bounds the squared pairing of $W$ with the compact part of $XD_{J,0}$ by $(\Delta+o(\Delta))$ times
$$
\sum_{a,b}|W_{ab}|^2\left(\frac{17\lambda_a+p_0\mu_b}{12}-c_*\lambda_a\right)
\le\frac{17+p_0}{12}-c_* .
$$
Here $c(u)\ge c_*$, $q_0 r^2\lambda_a=p_0\mu_b$, and the squared row and column sums of a contraction are at most one. Take the supremum over $W$, the sequence limit for fixed $h$, and then $h\downarrow0$ in the two tail bounds. This gives $\limsup\|XD_{J,0}\|_1^2/\Delta\le3/2-c_*$ and the asserted score bound by the Hermitian trace expansion.

Finally, when a datum has singular $P$, replace $A$ by $(1-\tau)A+\tau B$ at fixed $B$, choosing $\tau>0$ separately for each such datum. Its retained source spectrum becomes positive and the support inclusion persists. Both the true loss and the actual ordinary Petz error are continuous under this mixture for each fixed supported datum. Taking $\tau$ small enough to preserve the loss and error up to $o(\Delta)$ and $o(\sqrt\Delta)$, respectively, preserves the normalized limsup and $p\to0$. This proves the claim for sequences that include pure retained source states. $\square$

## 追加锚（本行以下为增补区）

## 825. Reference collapse at a nearly uniform retained source

Keep the finite supported partial-trace model of §823. Use $X=\sqrt A$, $Y=\sqrt B$, and write the retained spectra as $(p_0,p)$ and $(q_0,q)$ with projections $P_0,P_1$ and $Q_0,Q_1$. The source log odds are $a=\log(p_0/p)$ and the reference log odds are $b=\log(q_0/q)$. In this section the column groups $j=0,1$ have representatives $g_j=\log(p_0/q_j)$ and two frequencies $g_j,g_j-a$. Their gap is $g_1-g_0=b$.

**Theorem 825.1 (Strict coefficient below six at uniform source collapse).** Along every sequence with $a\to0$, $b\to+\infty$ and $0<\Delta\to0$, the actual ordinary Petz error satisfies
$$
\limsup\frac{e^2}{\Delta}
\le 4\left(1+\frac{C}{1+C}\right)<6,\qquad
C=\frac12+\frac{\sqrt2}{3}.
$$
The conclusion allows arbitrary finite environment dimensions, joint ranks and complex coherences. It includes exact equality of the two source eigenvalues.

*Proof.* Put $S=P^{1/2}Q^{-1/2}Y$. The two full cell discrepancies in column group $j$ are
$$
D_{kj}=XP_kQ_j-\sqrt{p_k/q_j}\,P_kQ_jY,\qquad
D_j^C=D_{0j}+D_{1j}.
$$
Use nearest group selection as in §824. Let $D_{J,j}$ denote the group discrepancy on its selected joint pairs. Write $\mathcal L$ for the physical logistic energy and $\mathcal R=\Delta-\mathcal L$ for the Hardy remainder.

The doublet estimates in Theorem 824.2 apply to the two present frequency groups with signed internal gap $-a$ and representative distance $b$. Their source estimates depend on the two scaled gaps through their absolute values. In particular, with $L=4096/b$ and with $A_{kj}=\sqrt{\lambda_m}\langle u_m,P_kQ_jv_n\rangle$, the squared discarded grouped source norm is $O(L\Delta)$ and the sum of $L^2|a A_{1j}|^2$ on discarded groups is $O(L\Delta)$. The logistic Gram in coordinates $(D_j^C,-aD_{1j})$ has diagonal limit $(1,1/12)$ in each group, by the second moment of the logistic weight. Its off-diagonal blocks tend to zero by decay of the logistic Fourier transform and its first two derivatives. Consequently, with
$$
\Sigma=\frac1{12}\sum_{j=0}^1\|aD_{1j}\|_2^2,
$$
one has
$$
\|D_0^C\|_2^2+\|D_1^C\|_2^2+\Sigma\le\mathcal L+o(\Delta).
$$
Uniform coercivity in these coordinates gives $\|D_j^C\|_2+\|aD_{1j}\|_2=O(\sqrt\Delta)$, including the zero slope when $a=0$.

For the low group the discarded reference and trace estimates of Theorem 824.2 apply. In detail, the nonamplified discarded reference has Hilbert–Schmidt norm $o(\sqrt\Delta)$ because its entrywise multiplier on the source grouped amplitude and slope is bounded by $e^{-b/4}$ times a bounded factor. On positive joint pairs, an unselected low group requires $\beta\ge g_0+b/2$ and its amplification would require $\beta<g_0$. Thus its amplified part contributes zero there. It also contributes zero after multiplication by $X$ on zero-source rows, and its reference amplitude vanishes on zero-reference columns. Keep the full high discrepancy $D_1^C$. The Gram difference identity for $A-S^*S$ gives
$$
e/2\le w+v+o(\sqrt\Delta),\qquad
w=\|D_1^C\|_2,\quad v=\|XD_{J,0}\|_1 ,
$$
since $\|X-S\|_2=O(\sqrt\Delta)$.

The low group trace and energy can be restricted to compact $x=\beta-g_0$ up to vanishing tail errors in the normalized trace norm. Here the tail calculation of §824 is used with the other representative at $b$. For $x<-T$, Lemma 822.1 gives a bound $O(e^{-T/2}\sqrt\Delta)$. For $x>T=4096/h$ and a fixed small $h>0$, selection of the low group gives $x\le b/2$. Thus on rescaled time in $[1,2]$ the native frequency $hx$ is at least $4096$ from both group representatives $0,hb$, for all sufficiently late data. The Gram bound for the two normalized doublets and the native exponential used in §824 gives $O(h\Delta)$ for the sum of $|A_0^C|^2+h^2|a A_{10}|^2$ there, where $A_0^C=A_{00}+A_{10}$. The resulting trace error is $O((\sqrt h+e^{-T/2}/\sqrt h)\sqrt\Delta)$ because the discrepancy is bounded by the grouped source plus $O(e^{-x/2}|aA_{10}|)$.

On the compact selected set, the proof of the Hardy estimate in §824 applies with the other group at $+b$. The divided-difference spans for the high oscillatory group and the bounded frequencies are asymptotically orthogonal in the two weighted spaces by uniform Riemann–Lebesgue decay. The native coefficient from the discarded group gives an $o(\sqrt\Delta)$ error for fixed lower-boundary truncation. Removing this truncation on the compact surviving group gives a sum of full two-frequency Hardy energies at most $\mathcal R+o(\Delta)$. These arguments use the original positive pairs under the supported faithful regularization of Lemma 817.1. The group estimates at zero reference eigenvalues are the supported estimates of §824. The order is the sequence limit, removal of the lower-boundary truncation for fixed compact range, and then $h\downarrow0$ for the trace tails.

To allocate the derivative budget, let $J=[X,P_1]=XP_1-P_1X$. In the source retained basis $J^*J$ is block diagonal with two blocks of equal trace, given by the products of a single off-diagonal block of $X$ and its adjoint in the two orders. Therefore
$$
\|JQ_0\|_2^2=\|JQ_1\|_2^2=\frac12\|J\|_2^2 ,
$$
because the environment partial trace of $J^*J$ is a scalar on the retained qubit. The physical relation
$$
D_{1j}=P_1D_j^C+JQ_j
$$
implies $\|aD_{1j}-aJQ_j\|_2=o(\sqrt\Delta)$. Hence the squared slope norms of the two column groups differ by $o(\Delta)$. Set $u=e^{-a/2}$ and $c=(1-u)D_{10}$ on the full mixed eigenpairs of the low group. Since $(1-u)/a\to1/2$ with the continuous convention at zero, the logistic slope cost satisfies
$$
\Sigma=\tfrac23\|c\|_2^2+o(\Delta).
$$

On the compact selected set use Lemma 820.1 with $r=e^{-x/2}$. The Hardy energy there is
$$
\mathcal E=\int w_r(s)\left|D_0^C+\frac{c}{u+s}\right|^2d\nu(s),
\qquad
w_r(s)=\frac{1+s}{1+rs},\quad
d\nu(s)=\frac{2s}{(1+s)^3}ds .
$$
Let $\theta_u=\int(u+s)^{-1}d\nu(s)$. The grouped discrepancy is the integral of the displayed field against $\nu$ minus $\theta_u c$. Weighted Cauchy–Schwarz gives
$$
|D_0^C|^2\le
\left(\frac13+\frac{2r}{3}+\frac32\theta_u^2\right)
\left(\mathcal E+\frac23|c|^2\right).
$$
Indeed $\int w_r^{-1}d\nu=(1+2r)/3$. Also $\theta_u\to1/3$ as $u\to1$. For any contraction $W$ the row and column square sums give $\sum|W_{mn}|^2\lambda_m\le1$ and $\sum|W_{mn}|^2\mu_n\le1$. Since $\lambda_m r=e^{g_0/2}\sqrt{\lambda_m\mu_n}$, the complementary trace weight is bounded by $1/3+(2/3)e^{g_0/2}+(3/2)\theta_u^2=C+o(1)$. Taking the trace dual, using the compact Hardy bound and the slope allocation, and removing the trace tails gives
$$
v^2\le C(\mathcal R+\Sigma)+o(\Delta).
$$
The logistic estimate gives $w^2+v^2\le\mathcal L-\Sigma+o(\Delta)$ by Hilbert–Schmidt contraction of the selection and $\|X\|_2=1$. Adding the two estimates yields $w^2+(1+C^{-1})v^2\le\Delta+o(\Delta)$. The weighted scalar Cauchy–Schwarz bound on $(w+v)^2$ proves the theorem. The strict inequality follows from $C<1$. $\square$

In particular, there is a dimension-independent neighborhood of $(a,q,\Delta)=(0,0,0)$ on the positive-loss sector with a uniform strict score gap below six. To see this, set the score threshold at the midpoint between six and the displayed constant. A datum exceeding that threshold in every such neighborhood would give a sequence contradicting Theorem 825.1.

## 追加锚（本行以下为增补区）

## 826. The coherent cross term in reference collapse

Use the model of §823 with $p_0=1-p$, $q_0=1-q$, and $X=\sqrt A$, $Y=\sqrt B$. Suppose $p\ge p_*>0$, $q\to0$, and $0<\Delta\to0$. For each retained reference projection $Q_j$ define the full column discrepancy $D_j=XQ_j-P^{1/2}Q_jY/\sqrt{q_j}$. Define the Hermitian matrices
$$
G=X(D_0Q_0+D_1Q_1)+(D_0Q_0+D_1Q_1)^*X,\qquad
H=\frac{XP^{1/2}Q_1YQ_0+Q_0YQ_1P^{1/2}X}{\sqrt q}.
$$

**Theorem 826.1 (Bound for the projected columns and coherent residual).** Put $u=\sqrt{p_0/p}$, $c(u)=\min\{1/12,7/(24u)\}$, and $\alpha(p)=(17+2p_0p)/12-c(u)$. Along every sequence as above,
$$
\begin{aligned}
\|A-YP_QY-(G-H)\|_1&=o(\sqrt\Delta),\qquad
P_Q=Q^{-1/2}PQ^{-1/2},\\
\frac{\|G\|_1}{2\sqrt\Delta}&\le\sqrt{\alpha(p)}+o(1),\\
\frac{\|H\|_1}{2\sqrt\Delta}&\le
\sqrt{\operatorname{Tr}_{\rm ret}(P^2Q_1)}\,\frac{\|Q_1YQ_0\|_2}{\sqrt{q\Delta}} .
\end{aligned}
$$
In particular the ordinary Petz score has limsup at most $35/6$ when $\|Q_1YQ_0\|_2^2=o(q\Delta)$. This includes references commuting with $Q$. No uniform joint ranks or spectral floors are required.

*Proof.* Group by reference column with the smaller representative $h_j=\log(p/q_j)$ and the two frequencies $h_j,h_j+a$, where $a=\log(p_0/p)$ is bounded by the lower bound on $p$. The representative difference is $b=\log(q_0/q)\to\infty$. For each group let $D_{J,j}$ be its selected part in the mixed joint eigenbasis, with nearest-representative selection and the empty selection when a joint eigenvalue is zero.

The two-doublet source and logistic estimates of Theorem 824.2 apply with representative distance $b$ and internal gap $a$. If $A_{ij}$ and $B_{ij}$ are the source and reference amplitudes of the respective cell, they give a discarded grouped source array of norm $O(\sqrt{\Delta/b})$ and a discarded source slope array of norm $O(\sqrt{b\Delta})$. Here the slope is $a$ times the coefficient of the larger frequency. The full grouped discrepancies have norm $O(\sqrt\Delta)$, and the two full group logistic energies sum to at most $\mathcal L+o(\Delta)$. The estimates depend on the bounded internal gap and the escaping representative distance. The placement of the groups in source rows or reference columns leaves the scalar Gram estimates valid. On zero-reference columns the same lower-boundary estimate follows from support inclusion as in §824.

Write $S=P^{1/2}Q^{-1/2}Y$ and $D=X-S=D_0+D_1$. The Gram expansion $A-S^*S=XD+D^*X-D^*D$ has quadratic term $O(\Delta)$ in trace norm. The physical cross blocks satisfy
$$
D_1Q_0=-P^{1/2}Q_1YQ_0/\sqrt q,\qquad
D_0Q_1=-P^{1/2}Q_0YQ_1/\sqrt{q_0}.
$$
The source floor and group norm bound give $\|Q_1YQ_0\|_2\le\sqrt{q/p}\|D_1\|_2=O(\sqrt{q\Delta})$. By Hermiticity of $Y$, the opposite root block has the same Hilbert–Schmidt norm. Thus $\|XD_0Q_1\|_1=O(\sqrt{q\Delta})$, which yields the first assertion. The last assertion follows by Schatten Hölder from $\|XP^{1/2}Q_1\|_2^2=\operatorname{Tr}_{\rm ret}(P^2Q_1)$.

We bound the projected columns jointly. On positive pairs, the reference amplitude discarded from group $j$ at $\beta\ge h_j+b/2$ is bounded entrywise by $e^{-b/4}$ times the sum of the absolute grouped source coefficient and a fixed multiple of the absolute source slope. Its full norm is therefore $o(\sqrt\Delta)$, with the zero joint cases as in §824. The remaining amplified part has Hilbert–Schmidt norm $O(\sqrt\Delta)$ by its representation as masked grouped source minus masked discrepancy. On positive source rows its frequency satisfies $\beta\le h_j-b/2$. Lemma 822.1 with the physical projection $Q_j$ bounds its projected trace norm by
$$
e^{h_j/2-b/4}\sqrt{\operatorname{Tr}(BQ_j)}\,O(\sqrt\Delta)
=\sqrt p\,e^{-b/4}O(\sqrt\Delta).
$$
Consequently $\|X(D_j-D_{J,j})Q_j\|_1=o(\sqrt\Delta)$ for each $j$. The weighted trace bound applies to the projection on the right for any positive $B$, including $B$ with coherent blocks.

For each selected group set $x_j=\beta-h_j$. The negative tail $x_j<-T$ has projected trace contribution $O(e^{-T/2}\sqrt\Delta)$ by Lemma 822.1, using $e^{h_j}q_j=p$. On $x_j>T=4096/h$ use the five-coordinate lower-boundary window argument of §824 for fixed small $h>0$. In the lower group selection gives $x_j\le b/2$. In the upper group the other representative is below the selected one. Thus the three scaled representatives have the required separations from the native frequency over each positive tail. The bound $O(h\Delta)$ for the squared grouped source and $h$-scaled slope implies a trace tail $O((\sqrt h+e^{-T/2}/\sqrt h)\sqrt\Delta)$ by the same reference-to-source amplitude estimate and Hölder. This proves compact trace localization for both projected columns, with the sequence limit taken first.

For the two compact selected sets, restrict the positive Hardy integrals from Lemma 817.1 to their disjoint union. In each set use the compact Hardy decoupling of Theorem 824.2, with the other group shifted by $+b$ or $-b$. Its uniform Riemann–Lebesgue estimate applies to both signs. The disjoint sets share the same Hardy budget $\mathcal R$. The full compact Hardy energies are obtained by first taking the sequence limit at fixed lower-boundary truncation and then removing the truncation. Adding the corresponding nonnegative restricted logistic energies gives a sum of two-frequency energies $E$ at most $\Delta+o(\Delta)$ for fixed $T$.

On the compact selected pairs of each group use Lemma 824.1 with $r_j=e^{-x_j/2}$ and $u=\sqrt{p_0/p}$. Its reference probability parameter is $u^2/(1+u^2)=p_0$. The pointwise bound on the selected grouped discrepancy is therefore $|D_{J,j}|^2\le ((17+p_0r_j^2)/12-c(u))E$. In the trace dual of the sum pair the $j$th group's $XD_{J,j}$ with $WQ_j$ for a single contraction $W$. Weighted Cauchy–Schwarz over both selected sets bounds the squared pairing by the preceding total energy times
$$
\sum_j\sum_{J=j}|(WQ_j)_{mn}|^2
\left[
  \left(\frac{17}{12}-c(u)\right)\lambda_m
  +\frac{p_0e^{h_j}}{12}\mu_n
\right].
$$
For each fixed source row, summing on all reference columns and then over $j$ gives $\sum_j\|Q_jW^*u_m\|^2\le1$. For a fixed reference column, the source row sum for group $j$ is at most $\|Q_jv_n\|^2$, so its reference-weighted total contributes at most $p_0e^{h_j}q_j/12$. This bounds the complementary weight by $\alpha(p)$. Taking the supremum over $W$ and removing the trace tails gives the claimed bound for $G$, since adding an adjoint costs at most a factor of two. Finally $\alpha(p)\le35/24$ and the coherence hypothesis makes $H=o(\sqrt\Delta)$ in trace norm. $\square$

**Proposition 826.2 (A faithful two-flag family with a leading coherent residual).** Fix $0<p<1/2$. There are faithful joint qubit and binary flag states at every $0<q<1/2$ and $0<t<1$, with retained marginals $P=\operatorname{diag}(p_0,p)$ and $Q=\operatorname{diag}(q_0,q)$, for which, as $q,t\to0$,
$$
\frac{\Delta}{t^2}\to p,\qquad
\frac{\|Q_1YQ_0\|_2^2}{q\Delta}\to\frac1p,\qquad
\frac{\|G\|_1}{\sqrt\Delta}\to0,\qquad
\frac{e^2}{\Delta}\to4p .
$$
Thus the amplified coherent term alone can carry the leading trace error at a fixed, strictly nonuniform source spectrum.

*Proof.* Use two orthogonal equiprobable flags with conditional source $P$ in both flags and conditional references
$$
B_\pm=\begin{pmatrix}q_0&\pm\sqrt{qq_0}\,t\\
\pm\sqrt{qq_0}\,t&q\end{pmatrix}.
$$
Then $A=P/2\oplus P/2$ and $B=B_+/2\oplus B_-/2$. Their retained marginals are exactly $P,Q$ and their joint matrices are faithful by the positive determinants. Both conditional references have smaller eigenvalue $z$ with
$$
q-z=\frac{2qq_0 t^2}{\sqrt{(1-2q)^2+4qq_0t^2}+1-2q}.
$$
Thus $(q-z)/(qt^2)\to1$ and $z/q\to1$. If $s^2$ is the squared overlap of the small reference eigenvector with the first retained coordinate, then $s^2=(q-z)/(1-2z)=O(qt^2)$. Computing the true loss with the two equally weighted flags gives
$$
\Delta=p_0\log\frac{q_0}{1-z}+p\log\frac qz
 +(p_0-p)s^2\log\frac{1-z}{z}.
$$
The first and last terms are $O(qt^2)$ and $O(qt^2|\log q|)$, respectively, and the middle term is $(p+o(1))t^2$.

Set $d=\sqrt{qq_0(1-t^2)}$. The positive square root of $B_\pm$ is $(B_\pm+dI)/\sqrt{1+2d}$ by its characteristic equation. Therefore $\|Q_1YQ_0\|_2^2=qq_0t^2/(1+2d)$. The matrix $H$ has zero diagonal in both flags and off-diagonal entries of modulus $p\sqrt{q_0}\,t/(2\sqrt{1+2d})$, so $\|H\|_1/t\to2p$. The projected discrepancies under multiplication by $X$ are diagonal, with entries equal to $p_j(1-(q_j+d)/\sqrt{q_j(1+2d)})/2$ in each flag. The square-root identity gives
$$
1-\frac{(q_j+d)^2}{q_j(1+2d)}
=\frac{q_{1-j}t^2}{1+2d}.
$$
All diagonal discrepancies are thus $O(t^2)$ and $\|G\|_1=o(\sqrt\Delta)$. The first conclusion of Theorem 826.1 shows that $A-YP_QY$ differs from $-H$ by $o(\sqrt\Delta)$. This gives the claimed score limit. $\square$

## 追加锚（本行以下为增补区）

## 827. A joint bound for the projected columns and the coherent term

Use the supported partial-trace model of §823 and the column discrepancies of §826. Write $p_0=1-p$, $q_0=1-q$, and let $Q_j$ denote the physical retained reference projections also on the joint space. Assume a fixed positive lower bound for $p$ and let $q,\,\Delta\to0$ with positive $\Delta$. Use the bright representative $g_j=\log(p_0/q_j)$ in each reference column group. The other frequency in it is $g_j-a$, where $a=\log(p_0/p)$ stays bounded.

**Lemma 827.1 (Moving a right projection through a compact modular cutoff).** Let $A,B$ be positive finite matrices, $X=\sqrt A$, $Y=\sqrt B$, and let $E$ be an orthogonal projection. For a real representative $g$, let $\mathcal M_\chi$ be the entrywise multiplier $\chi(\log(\lambda_m/\mu_n)-g)$ on positive joint eigenpairs of $A,B$, zero otherwise. Let $\chi$ be of class $C_c^3(\mathbb R)$ and put $\psi(x)=e^{x/2}\chi(x)$, using $\psi(x)=\int\widehat\psi(t)e^{itx}dt$. Then for any matrix $Z$,
$$
\|X\mathcal M_\chi(Z)E-X\mathcal M_\chi(ZE)\|_1
\le e^{g/2}\|Z\|_2\|[Y,E]\|_2
\int_{\mathbb R}\!\sqrt{1+4t^2}\,|\widehat\psi(t)|dt .
$$

*Proof.* On the positive joint eigenpairs, transfer the square-root weight by $X\mathcal M_\chi(Z)=e^{g/2}\mathcal M_\psi(ZY)$. With support powers the difference in the displayed estimate is the Fourier integral of $e^{g/2-itg}A^{it}Z[YB^{-it},E]$ against $\widehat\psi(t)dt$. At zero the function of $Y$ giving $YB^{-it}$ has value zero, and on the positive line it is $s^{1-2it}$. Its derivative has modulus $\sqrt{1+4t^2}$, so it is Lipschitz on the full nonnegative half-line with that constant. In the eigenbasis of $Y$ this bounds the Hilbert–Schmidt commutator of $YB^{-it}$ with $E$ by $\sqrt{1+4t^2}\|[Y,E]\|_2$. Hölder gives the stated estimate and three integrations by parts give the integrability of its Fourier weight. $\square$

**Theorem 827.2 (Reference collapse with source eigenvalue at least one tenth).** Put $v=\sqrt{p/p_0}$, $k=k(2\log(1/v))$ as in §807, and
$$
J(v)=\left(\frac{v}{1-v}\right)^2\frac{1-k}{1+k},
\qquad J(1)=\frac1{12}.
$$
Then the actual ordinary Petz error satisfies
$$
\frac{e^2}{4\Delta}\le
p_0+\frac13+J(v)+\frac{\sqrt{2p_0}}6+o(1).
$$
In particular if $p\ge1/10$ eventually, its asymptotic score is at most $419/70<6$. The conclusion is dimension independent and allows arbitrary joint coherence and singular joint states.

*Proof.* Use the four physical cell discrepancies
$$
D_{ij}=XP_iQ_j-\sqrt{p_i/q_j}P_iQ_jY
$$
in the two column groups, so $D_j=D_{0j}+D_{1j}$. Denote by $K$ the scalar logistic matrix with diagonal entries one and off-diagonal entries $k$. Order the cells inside each group by decreasing frequency. Let $F_j^{\mathrm{log}}(t)=e^{itg_j}(D_{0j}+e^{-ita}D_{1j})$. By §807 the full logistic energy is the integral of $\|F_0^{\mathrm{log}}(t)+F_1^{\mathrm{log}}(t)\|_2^2$ against $w(t)\,dt=\pi(\cosh(2\pi t)+1)^{-1}dt$. The phases depend only on the retained frequencies. The full energy of group $j$ is the integral of $\|F_j^{\mathrm{log}}(t)\|_2^2$ against the same weight, with no selection of joint eigenpairs. For every $t$,
$$
\|F_j^{\mathrm{log}}(t)\|_2^2
=\|F_j^{\mathrm{log}}(t)Q_j\|_2^2+
\|F_j^{\mathrm{log}}(t)(I-Q_j)\|_2^2.
$$
In the high group $j=1$, $D_{i1}Q_0=-\sqrt{p_i/q}\,P_iQ_1YQ_0$. Its two terms have orthogonal left supports. Hence for every $t$ the last summand for that group equals $\|D_1Q_0\|_2^2$. Since $\int w(t)dt=1$, its energy is $\mathcal L_\perp=\|D_1Q_0\|_2^2$. Write $\mathcal L_\parallel$ for the sum of the two integrals with $Q_j$ on the right. These are the two full projected $K$ forms. The two full group energies sum to at most $\mathcal L+o(\Delta)$ by the separated logistic estimate of §824 and §826, so
$$
\mathcal L_{\parallel}+\mathcal L_\perp\le\mathcal L+o(\Delta).
$$
The quadratic term in the ordinary recovery is $O(\Delta)$, and §826 gives $\|XD_0Q_1\|_1=o(\sqrt\Delta)$. We may bound the half trace error by the supremum over Hermitian contractions $W$ of the absolute trace pairing with $X(D_0Q_0+D_1Q_1+D_1Q_0)$, up to $o(\sqrt\Delta)$.

Choose for both groups smooth cutoffs $\chi(x)=1$ on $[-T,T]$, supported on $[-2T,2T]$, with $0\le\chi\le1$. Use $x=\beta-g_j$ in group $j$ and call its multiplier $\mathcal M_j$. The trace localization proof of §826 applies after this bounded change of representatives. It gives
$$
\lim_{T\to\infty}\limsup
 \frac{\sum_j\|X(D_j-\mathcal M_j(D_j))Q_j\|_1}{\sqrt\Delta}=0.
$$
The same proof gives a bound of $\mathcal R+o(\Delta)$ for the two full Hardy energies summed on the disjoint compact selected sets at fixed $T$. The supports of the cutoffs lie in those selected sets for large $b$, regardless of the bounded internal gap $a$. Use the sequence limit at fixed $T$ and fixed lower Hardy truncation first. Removing the truncation on the compact sets and then sending $T\to\infty$ gives the stated Hardy and trace estimates.

On a compact selected pair write $r=e^{-(\beta-g_j)/2}$, and use $s$ as the rescaled resolvent integration variable. Since the group's poles are $r,rv$, its Hardy energy in the notation of Lemma 820.1 is
$$
\mathcal E=\int w_r(s)|F(s)|^2d\nu(s),\qquad
F(s)=D_{0j}+\frac{1+s}{v+s}D_{1j},\quad
w_r(s)=\frac{1+s}{1+rs},\quad d\nu(s)=\frac{2s}{(1+s)^3}ds .
$$
Suppress the joint entry indices in this formula. Put $\Theta=\int(1+s)/(v+s)\,d\nu(s)$ and $\ell=(1/2,1-\Theta/2)$ in the decreasing-frequency order. Then
$$
D_j=\ell(D_{0j},D_{1j})+\tfrac12\int F\,d\nu.
$$
The logistic cost of this linear functional is $\ell K^{-1}\ell^*=\tfrac14+J(v)$ for $v<1$. Indeed partial fractions give
$$
\Theta=\frac{2(1-v+v\log v)}{(1-v)^2},\qquad
1-\Theta/2-k/2=-\frac{v}{1-v}(1-k).
$$
At $v=1$ the logistic matrix is rank one and $\ell=(1/2,1/2)$ has cost $1/4$ on its range. The displayed formula still bounds that cost with the continuous upper value $J(1)=1/12$. In all cases the Hardy cost is $\tfrac14\int w_r^{-1}d\nu=(1+2r)/12$.

Apply the decomposition to pair $X\mathcal M_j(D_j)$ with $WQ_j$. The Hardy functional here uses the original unprojected arrays on the compact selected sets. For the logistic functional let $Z_j=\ell(D_{0j},D_{1j})$ as a full matrix of joint entries. The bounded cost $\tfrac14+J(v)$ and the full group logistic estimate imply $\|Z_j\|_2=O(\sqrt\Delta)$. Also $\|[Y,Q_j]\|_2=O(\sqrt{q\Delta})$ by the physical coherent block bound in §826. Lemma 827.1, twice with $E=Q_j$ and input $Z_j$ or $Z_jQ_j$, shows that replacing $Z_j$ by $Z_jQ_j$ in this logistic functional changes the tested value by $O_T(\Delta)$ uniformly in $W$. This uses $e^{g_j/2}=O(q^{-1/2})$. Thus the logistic costs come from the projected arrays, with total budget at most $\mathcal L_\parallel$. The Hardy costs have budget at most $\mathcal R+o(\Delta)$. This accounts for the energies separately before taking the trace supremum.

The complementary weight of the two tested column functionals is bounded by
$$
\sum_{j,m,n}|\chi(\beta_{mn}-g_j)(WQ_j)_{mn}|^2
\left[\left(\tfrac13+J(v)\right)\lambda_m+\frac{e^{g_j/2}}6\sqrt{\lambda_m\mu_n}\right].
$$
Writing $t_j=\|XWQ_j\|_2^2$ gives $t_0+t_1\le1$. The column estimate $\sum_{m,n}\mu_n|(WQ_j)_{mn}|^2\le q_j$ and scalar Cauchy–Schwarz bound the mixed term for group $j$ by $\sqrt{p_0t_j}/6$. Thus the total weight is at most $1/3+J(v)+\sqrt{2p_0}/6$.

For the coherent functional $XD_1Q_0$ let $E_1$ project onto the range of the retained lift $P^{1/2}Q_1$. Its logistic Hilbert–Schmidt budget is precisely $\mathcal L_\perp$. Its complementary weight is $\|E_1 XWQ_0\|_2^2$, which is bounded by
$$
\operatorname{Tr}(AE_1)=\operatorname{Tr}_{\rm ret}(PE_1)
=\frac{\operatorname{Tr}_{\rm ret}(Q_1P^2)}{\operatorname{Tr}_{\rm ret}(Q_1P)}
\le p_0 .
$$
The equality uses the rank-one retained projection $Q_1$ and $P>0$. Cauchy–Schwarz in the direct sum of the projected logistic, coherent logistic, and compact Hardy forms now gives the asserted bound. Their total energy is at most $\Delta+o(\Delta)$. The cutoff errors vanish in the order of limits above.

For the numerical constant, the second moment of the logistic weight gives $1-k\le a^2/24$. For $v<1$, $-\log v\le (1-v)/\sqrt v$ by $\sinh y\ge y$, so $J(v)\le v/(6(1+k))$. The bound also holds at $v=1$ by continuity. For $p\ge1/6$, $a\le\log 5<2$, hence $k\ge5/6$ and the asserted coefficient for $e^2/(4\Delta)$ is at most $5/6+1/3+13/60+1/11<419/280$. For $1/8\le p\le1/6$, one has $v\le9/20$, $k\ge3/4$ by $a\le\log9<9/4$, and $\sqrt{2p_0}/6\le9/40$. This gives $7/8+1/3+9/40+3/70<419/280$. For $1/10\le p\le1/8$ use $v\le2/5$, the same bound on $k$, and the same square-root bound. The coefficient is then at most $9/10+1/3+9/40+4/105=419/280$. Multiplying by four finishes the proof. $\square$

## 追加锚（本行以下为增补区）

## 828. Ordered spectra and the shared Hardy budget in §§826–827

The spectral conventions for Theorems 826.1 and 827.2 are $0<p\le p_0=1-p$ and $0<q\le q_0=1-q$. In particular the assumed positive lower bound is on the smaller source eigenvalue, so $P\ge pI$. For an unordered positive qubit spectrum, order it first and use its associated projections. The scalar application in §826 starts each column at its smaller frequency $\log(p/q_j)$, so its pole ratio is $\sqrt{p_0/p}\ge1$ as required by Lemma 824.1. The application in §827 starts at its larger frequency and uses the separate calculation with $v=\sqrt{p/p_0}$ there.

**Lemma 828.1 (One Hardy remainder for two compact selected doublets).** In the supported partial-trace model of §§805 and 823, suppose the four retained frequencies form two groups with representatives $h_j$ and frequencies $h_j,h_j+\delta$, $j=0,1$. The internal difference $\delta$ may have either sign and is bounded. Let $h_1-h_0=b\to+\infty$ and $0<\Delta\to0$. For each fixed $T$, select the nearest group as in §824 and retain its positive joint eigenpairs with $|\beta-h_j|\le T$. The union of the two sets has total full two-frequency Hardy energy at most $\mathcal R+o(\Delta)$, where $\mathcal R=\Delta-\mathcal L$ is the single physical remainder of §817. The estimate holds in arbitrary varying finite dimensions.

*Proof.* Write $U_{j,i}$ for the two source amplitudes in group $j$ at one joint pair and $U_j^C$ for their sum. The discarded grouped source estimate of §824 gives
$$
\sum_{\text{unselected }j}|U_j^C|^2=O(\Delta/b).
$$
For the present placements of the groups, the proof of that estimate uses the scaled bases $1,(e^{iL\delta t}-1)/(L\delta)$ and their common phase shifts by $4096$, with $L=4096/b$. The diagonal Gram lower bound uses $|L\delta|\le1/100$, and integration by parts uses absolute separation of the representatives. The native-phase shift cancellation replaces each coefficient by its product with the difference between the cell and native phases. The two cell phase differences of any unselected group each have squared integral at least one on the shift interval, and differ from one another by at most $2|L\delta|$. These are exactly the ingredients in §824 for the bound on the discarded grouped source and its scaled slope, with either sign of $\delta$. They apply to groups defined by reference columns as well as source rows, because the full source amplitude on a positive pair is the sum over the four cells. On a zero-reference column it vanishes by support inclusion, so the unshifted estimate works there.

On a positive pair selecting $j$ put $x=\beta-h_j$ and $\omega=h_{1-j}-h_j=\pm b$. In either Hardy integral the full entry of Lemma 817.1, after demodulation by $h_j$, is
$$
\begin{aligned}
F_j^{(\theta)}(t)&+U_{1-j}^C e^{itx}
 -e^{it\omega}\bigl(B_0+B_1e^{it\delta}\bigr),\\
F_j^{(\theta)}(t)
&=U_j^C e^{itx}
 -U_{j,0}e^{-\theta x}
 -U_{j,1}e^{\theta(\delta-x)}e^{it\delta},\\
B_0&=U_{1-j,0}e^{\theta(\omega-x)},\qquad
B_1=U_{1-j,1}e^{\theta(\omega+\delta-x)} .
\end{aligned}
$$
For $\theta=0$ use the lower weight of §817 truncated to $|t|\ge\varepsilon>0$. For $\theta=1/4$ use its full quarter weight. No bound on the individual tilted outside coefficients $B_0,B_1$ is needed. The native coefficient $U_{1-j}^C$ can be deleted with weighted norm $o(\sqrt\Delta)$ over the union at fixed $\varepsilon$, by the discarded grouped source estimate and integrability of the weights. The positive-pair budget for the original functions follows under faithful regularization and Fatou as in Lemma 817.1.

For either weight, the compact span with nodes $0,\delta,x$ has the three Newton divided differences as a stable basis. Coincident nodes use derivatives. The diagonal Gram has a uniform positive lower bound on $|\delta|\le M$ and $|x|\le T$, since the basis is continuous in the two parameters and its leading Taylor orders are $0,1,2$. The unshifted outside span has the stable basis $1,(e^{it\delta}-1)/\delta$ with the same uniform lower-bound argument. The cross Gram between the compact basis and the outside basis multiplied by $e^{it\omega}$ tends to zero uniformly. Indeed the products of the unshifted basis functions with the weight form a compact family in $L^1(dt)$ by their polynomial bounds in time, continuity, and integrability against the two weights. A finite net and the Riemann–Lebesgue lemma give the uniform decay at both signs of $\omega$. Consequently the total weighted squared norm after deleting the outside native coefficient bounds $(1-o(1))$ times the compact squared norm for either group and both weights. Summation on the disjoint selected sets of positive pairs uses the one original budget $\mathcal R$. The relative Gram error is uniform in the coefficients and the number of joint eigenpairs.

The compact lower function $F_j^{(0)}$ vanishes at zero. As in §824, the uniform Newton Gram estimate on a fixed interval away from zero bounds its basis coefficients, and the uniformly bounded first derivatives near zero bound the deleted energy by $O_{M,T}(\varepsilon)$ times its energy on that interval. Taking the sequence limit at fixed $\varepsilon$ and then removing the truncation gives the assertion for the sum of the full compact group energies. $\square$

This supplies the simultaneous budget used in §§826–827, including the quarter boundary when the other group is at the higher representative. The two-flag family of Proposition 826.2 has the stated ordering and its exact matrix and entropy calculations apply directly.

## 追加锚（本行以下为增补区）

## 829. Separate Hardy duals for the two reference columns

Use the setting and ordered-spectrum conventions of §§827–828. Write $p_0=1-p$, $v=\sqrt{p/p_0}$, $a=2\log(1/v)$, and $k=k(a)$ with the logistic kernel of §807. Define for $0<v<1$
$$
w=\frac{1-k}{(1+k)(1-v)^2}.
$$

**Theorem 829.1 (Reference collapse with a smaller positive source threshold).** Suppose $q\to0$, $0<\Delta\to0$, and $p\ge1/1297$ eventually. Then the full ordinary Petz score satisfies $\limsup e^2/\Delta<6$. On $1/36\le v\le1/3$ the sharper bound is
$$
\frac{e^2}{4\Delta}\le \frac32-p\,\frac{1-2w^2}{1+2w}+o(1).
$$
The bound holds with arbitrary varying finite joint dimensions, complex coherence and singular supports.

*Proof.* Use the compact trace localization, the physical projected logistic allocation, and the shared Hardy budget of §§826–828. In particular the two column Hardy energies may be used alongside $\mathcal L_\parallel$, while the cross term $D_1Q_0$ has the separate logistic budget $\mathcal L_\perp=\|D_1Q_0\|_2^2$. For a trace contraction $W$, put $t_j=\|XWQ_j\|_2^2$. Then $t_0+t_1\le1$. In the notation of §827, the cross functional has complementary weight $\|E_1XWQ_0\|_2^2\le\min(t_0,p_0)$, where $E_1$ is the projection onto the range of $P^{1/2}Q_1$. We keep this joint dependence on the trace test.

We use the scalar Hardy representation in §827 with a constant integral coefficient $\gamma$. Anchor at either pole $r$ and let $\xi$ be the ratio of the other pole to this pole. In this order the field is $F(s)=D_{\rm anchor}+(1+s)D_{\rm other}/(\xi+s)$, so the sum is $\ell D+\gamma\int F\,d\nu$ with $\ell=(1-\gamma,1-\gamma\Theta_\xi)$ and $\Theta_\xi=\int(1+s)/(\xi+s)d\nu$. By the partial fractions and logistic calculation in §827,
$$
\Theta_\xi-k=\frac{2(1-k)}{1-\xi},\qquad
\ell K^{-1}\ell^*=(1-\gamma)^2+
\frac{1-k}{1+k}\left(1-\frac{2\gamma}{1-\xi}\right)^2.
$$
The identity holds for both $\xi=v$ and $\xi=v^{-1}$ because the scalar logistic kernel is even. The Hardy complementary weight for this functional is $\gamma^2(1+2r)/3$. On a fixed compact cutoff the scalar logistic combination is a full matrix of Hilbert–Schmidt norm $O(\sqrt\Delta)$. Lemma 827.1 transfers the right projection inside this logistic combination with trace error $O_T(\Delta)$ as in Theorem 827.2. Thus its energy is the projected column logistic energy. The Hardy part still uses the original two cell amplitudes on the selected compact set, so it has the shared budget of Lemma 828.1.

For column zero anchor at the brighter pole, with $\xi=v$ and representative $\log(p_0/q_0)$. For column one anchor at the dimmer pole, with $\xi=v^{-1}$ and representative $\log(p/q)$. These choices shift a compact cutoff only by bounded $a$ and do not alter the localization limit. In column zero choose
$$
\gamma=\frac12-\frac{vw}{1+2w},
\qquad
A=(1-\gamma)^2+w(1-v-2\gamma)^2+\frac{\gamma^2}3 .
$$
Then its complementary weight in the trace test is at most $At_0+(2/3)\gamma^2\sqrt{p_0t_0}$. This uses $\lambda r=e^{\log(p_0/q_0)/2}\sqrt{\lambda\mu}$ on positive pairs and $\sum\mu|(WQ_0)_{mn}|^2\le q_0$. In column one choose integral coefficient $1/2$. The preceding scalar formula with $\xi=v^{-1}$ gives the logistic cost $1/4+w$, so the complementary weight is at most $(1/3+w)t_1+\sqrt{pt_1}/6$ by $\sum\mu|(WQ_1)_{mn}|^2\le q$. Both reference estimates use the physical projectors on the trace tests and apply without commutation with $B$.

Direct-sum Cauchy–Schwarz and the one physical energy budget therefore bound $e^2/(4\Delta)$, up to vanishing errors, by the maximum on $0\le t\le1$ of
$$
\Phi(t)=\min(t,p_0)+At+(1/3+w)(1-t)
       +\frac23\gamma^2\sqrt{p_0t}+\frac16\sqrt{p(1-t)}.
$$
Here $t=t_0$ and replacing $t_1$ by $1-t_0$ increases the upper bound. The argument uses fixed compact cutoffs before taking the sequence limit and then removes them as in Theorem 827.2. All displayed dual costs stay bounded on a fixed positive $v$ interval separated from one.

The choice of $\gamma$ gives
$$
(1-\gamma)^2+\gamma^2+w(1-v-2\gamma)^2
   =\frac12+\frac{wv^2}{1+2w}.
$$
The derivative at $p_0$ of $\Phi(t)-\min(t,p_0)$ equals $1/12+wv^2/(1+2w)-\gamma^2/3-w$. For $v\le1/3$, one has $(1-v)/2\le\gamma\le1/2$ and $w\ge1/13$. To prove the latter, write $l=-\log v$, use $\sinh l\ge l+l^3/6$ to obtain $(1-k)/(1+k)\ge l^2/(12+l^2)$, and use $l\ge1-v$. Hence the derivative is at most $1/12-1/27-(8/9)/13<0$. If $w\le707/1000$, it is also at least $-w>-1$. By concavity the maximum of $\Phi$ occurs at $p_0$. Inserting $p_0v^2=p$ gives
$$
\Phi(p_0)=\frac32-p\,\frac{1-2w^2}{1+2w}.
$$

For the bound on $w$, set $z=(1-v)/(1+v)$. The exact formula $k=(1-z^2)\operatorname{arctanh}(z)/z$ gives
$$
1-k=\sum_{m=1}^\infty \frac{2z^{2m}}{(2m-1)(2m+1)}.
$$
The quantity $w$ is $(1+z)^2$ times $(1-k)/z^2$ divided by $4(1+k)$. All factors in this expression are nondecreasing in $z$, so on $v\ge1/36$ it is at most its value at $v=1/36$. Define the rational lower bounds
$$
L_2=2\left(\frac13+\frac{1}{3\cdot3^3}+\frac{1}{5\cdot3^5}\right),\qquad
L_3=2\left(\frac12+\frac{1}{3\cdot2^3}
                  +\frac{1}{5\cdot2^5}+\frac{1}{7\cdot2^7}\right).
$$
The same series gives $\log2\ge L_2$ and $\log3\ge L_3$. At $v=1/36$, substituting $\log36\ge2(L_2+L_3)$ into $k=2v\log(1/v)/(1-v^2)$ bounds $w$ above by $1016111952/1438153675<707/1000<1/\sqrt2$. The gap in the displayed score bound is uniformly positive on $1/36\le v\le1/3$. This interval is exactly $1/1297\le p\le1/10$, and Theorem 827.2 handles $p\ge1/10$. Passing to subsequences in these two ranges covers the stated sequences. $\square$

## 追加锚（本行以下为增补区）

## 830. Reference collapse with commuting marginals and the scalar dual limit

Use the finite supported partial-trace model of §§823 and 828. Suppose $p$ stays bounded away from zero, $q\to0$, and the true Umegaki loss satisfies $0<\Delta\to0$. In this section the qubit populations are ordered, so $p$ and $q$ are their respective smaller eigenvalues. Keep the physical column discrepancies $D_j=XQ_j-P^{1/2}Q_jY/\sqrt{q_j}$ with $X=\sqrt A$ and $Y=\sqrt B$.

**Theorem 830.1 (Full reference-collapse bound with commuting retained marginals).** If $[P,Q]=0$ along the sequence, let $\pi_j=\operatorname{Tr}_{\rm ret}(P Q_j)$. Then
$$
\frac{e^2}{\Delta}\le 2+4\pi_1+o(1)\le 6-4p+o(1).
$$
The joint states may have arbitrary complex coherence, singular supports and varying environment dimensions.

*Proof.* Each column has only one nonzero physical cell, at frequency $g_j=\log(\pi_j/q_j)$, because the marginals commute. This holds also for a scalar source marginal by taking its eigenbasis to be the reference basis. The representative gap $g_1-g_0$ tends to infinity since $\pi_j\ge p$. The single-frequency instances of the trace localization and Hardy estimates in §§826–828 therefore apply. In particular both projected column traces admit compact modular cutoffs at $g_j$ with a vanishing normalized trace tail, and their compact Hardy energies together are at most $\mathcal R+o(\Delta)$.

The full-group logistic budgets satisfy
$$
\|D_0Q_0\|_2^2+\|D_1Q_1\|_2^2+\|D_1Q_0\|_2^2
\le\mathcal L+o(\Delta).
$$
This is the same pointwise right-projection identity as in §827, with a single scalar phase in each group. The opposite cross term $XD_0Q_1$ is negligible by §826. The quadratic term in the recovery expansion is $O(\Delta)$ in trace norm.

At a compact selected joint pair of column $j$, put $r=\exp((g_j-\beta)/2)$. The Hardy field after scaling the resolvent variable by $r$ is the constant scalar $D_j$, with weight $w_r(s)\,d\nu(s)$ of §827. Write this scalar as half its logistic coefficient plus half its integral against the probability measure $\nu$. For a trace contraction $W$, pair the compact traces with $WQ_j$. Lemma 827.1 moves $Q_j$ inside the full logistic coefficients with an $O_T(\Delta)$ trace error, so their budget is $\|D_0Q_0\|_2^2+\|D_1Q_1\|_2^2$. The Hardy integral uses the original selected entries and the one Hardy remainder.

Let $t_j=\|XWQ_j\|_2^2$. The complementary weight for column $j$ is at most
$$
\frac13 t_j+\frac16\sqrt{\pi_jt_j}.
$$
Indeed the logistic half contributes $1/4$ times the source weight, and the Hardy half contributes $(1+2r)/12$ times that weight. The term with $r$ uses $\lambda r=e^{g_j/2}\sqrt{\lambda\mu}$ and $\sum\mu|(WQ_j)_{mn}|^2\le q_j$, as in §827. Summing over $j$ gives at most $1/2$, since $t_0+t_1\le1$ and $\pi_0+\pi_1=1$. The coherent cross test has weight at most $\pi_1$, because the range projection of $P^{1/2}Q_1$ is $Q_1$. Its energy is the third, orthogonal logistic contribution above. Cauchy–Schwarz in the direct sum gives the bound for $e/2$ after taking the sequence limit and removing the cutoffs. Multiplication by four proves the stated result. $\square$

## 831. A physical limit at the excess of the independent scalar dual

For $r>0$ and $u>1$ let $T(r,u)=\mathbf1^*(K+H)^{-1}\mathbf1$, where $K$ has diagonal entries one and off-diagonal entry $k(2\log u)$, and
$$
H_{ij}=\int_0^\infty
       \frac{2t\,dt}{(1+t)(r_i+t)(r_j+t)},\qquad
(r_0,r_1)=(r,ru).
$$
This is the squared dual constant for the sum of two freely variable amplitudes in the exact scalar logistic and Hardy form. At $p_0=1-p$, $v=\sqrt{p/p_0}$ and $u=1/v$, the independent scalar test with column weights $(p_0,p)$ and coherent weight $p_0$ has value
$$
C_{\mathrm{sc}}(p)=p_0+p_0T(v,1/v)+pT(1,1/v).
$$

**Proposition 831.1 (A sharp positive excess in the scalar test).** As $p\downarrow0$,
$$
C_{\mathrm{sc}}(p)=\frac32+
 (1+o(1))\frac{p}{\log(1/p)}.
$$
For each fixed $p$, faithful binary-flag data with $q,\Delta\to0$ and positive $\Delta$ realize the column test weights and the two limiting ratios in this formula. Their full ordinary Petz score tends to $4p_0$. The excess is for the auxiliary scalar dual in which the two cell amplitudes are free.

*Proof.* Put $l=\log(1/v)$, so $k=2vl/(1-v^2)$. The diagonal Hardy entry at a pole $x$ is $m(x)=2(x-1-\log x)/(x-1)^2$ with $m(1)=1$. For the poles $(v,1)$, the off-diagonal Hardy entry equals $\Theta_v$ of §827, giving $k+\Theta_v=2+2v(1-k)/(1-v)$. Put $A_*=1+m(v)$ and $C_*=k+\Theta_v$. The lower diagonal entry of the full matrix is $2$. The Schur complement evaluation of its dual gives
$$
T(v,1/v)=\frac12+\frac{(1-C_*/2)^2}{A_*-C_*^2/2}.
$$
The numerator is $(1+o(1))v^2$ and the denominator is $(2+o(1))l$. For the poles $(1,1/v)$ the diagonal entries of the full matrix are $2$ and $1+O(v)$. Its off-diagonal entry is $k+\Theta_{1/v}=O(vl)$ by $\Theta_\xi-k=2(1-k)/(1-\xi)$. Thus $T(1,1/v)=3/2+O(vl)$. Substituting in $C_{\mathrm{sc}}$ gives the result because $p=p_0v^2$, $v l^2\to0$, and $\log(1/p)\sim2l$.

For the physical realization, use the two conditional references $B_\pm$ and the equal flag probabilities of Proposition 826.2 with $P=pQ_0+p_0Q_1$. Let $W$ swap the two retained coordinate lines on each flag. Then $\|XWQ_0\|_2^2=p_0$, $\|XWQ_1\|_2^2=p$, and $\|Q_1XWQ_0\|_2^2=p_0$. The conditional reference eigenvectors converge to the two retained coordinate vectors. The smaller reference eigenvalue is $z\sim q$. In the low group the nonvanishing weight of $WQ_0$ couples the source population $p_0$ with reference eigenvalue $1-z$. For the dim representative $\log(p/q_0)$ the pole pair tends to $(v,1)$. In the high group $WQ_1$ couples source population $p$ with reference eigenvalue $z$ and the pole pair tends to $(1,1/v)$ with representative $\log(p/q)$. The half-flag factors cancel from all eigenvalue ratios. The other matrix entries of these test columns have total squared modulus tending to zero, and their native frequencies leave these compact groups. Thus the limiting selected trace weights at the two pole pairs are precisely $p_0,p$.

The entropy computation of Proposition 826.2 gives $\Delta/t^2\to p_0$ with the swapped source populations. The projected root residual remains $O(t^2)$, and the amplified Hermitian term has trace norm $(2p_0+o(1))t$, by the same explicit qubit square-root formula. The full score therefore tends to $4p_0$. $\square$

## 832. Normalized roots in the two retained bases

**Proposition 832.1 (Common environment root at a separated retained angle).** Assume the setting of §830, with the smaller source eigenvalue in a fixed compact subinterval of $(0,1/2)$. Put $N=P^{-1/2}X$ and $V=Q^{-1/2}Y$. Then
$$
\|N-V\|_2+\sum_i\|[N,P_i]\|_2+\sum_j\|[N,Q_j]\|_2=O(\sqrt\Delta).
$$
If the retained matrix element $|\langle p_0,Q_1p_1\rangle|$ in a source eigenbasis is bounded below by a positive constant, there is an environment density $\tau$ for each datum with
$$
\|N-I\otimes\sqrt\tau\|_2+\|V-I\otimes\sqrt\tau\|_2=O(\sqrt\Delta).
$$
All constants are uniform in the environment dimension and its spectral floors.

*Proof.* The full logistic group bound of §826, with the internal distance bounded away from zero, gives $\|D_{ij}\|_2=O(\sqrt\Delta)$ for each cell because its two-frequency matrix has a uniformly positive smallest eigenvalue. Summing cells yields $\|X-P^{1/2}Q^{-1/2}Y\|_2=O(\sqrt\Delta)$, so the source floor gives $\|N-V\|_2=O(\sqrt\Delta)$. The exact identity $D_{ij}-P_iD_j=[X,P_i]Q_j$ gives the source commutators. Multiplication by $P^{-1/2}$ preserves their order. The physical bound $\|Q_1YQ_0\|_2=O(\sqrt{q\Delta})$ of §826 yields $\|[V,Q_j]\|_2=O(\sqrt\Delta)$ after multiplying by the retained inverse square-root weights on the corresponding rows. The commutators for $N$ follow from the difference estimate.

Pinch $N$ in the source basis to obtain $P_0\otimes Z_0+P_1\otimes Z_1$, where $Z_i=p_i^{-1/2}X_{ii}$ are positive. The removed blocks have norm $O(\sqrt\Delta)$ by the first commutator bounds. The squared Hilbert–Schmidt norm of the pinched matrix's commutator with $Q_1$ is exactly $2|\langle p_0,Q_1p_1\rangle|^2\|Z_0-Z_1\|_2^2$. Thus the assumed angle bound gives $\|Z_0-Z_1\|_2=O(\sqrt\Delta)$. With $Z=(Z_0+Z_1)/2$, both $N$ and $V$ are within $O(\sqrt\Delta)$ of $I\otimes Z$. Since $\|X\|_2=1$ and $X=P^{1/2}N$, it follows that $\|Z\|_2=1+O(\sqrt\Delta)$. For all sufficiently late data use $\tau=Z^2/\|Z\|_2^2$ to obtain the claimed estimate. $\square$

## 追加锚（本行以下为增补区）

## 833. The angle and conditional-root contrast near a retained alignment

Use the reference-collapse setting of §830 with $p$ in a compact subinterval of $(0,1/2)$. Let $\sigma$ be a permutation of $\{0,1\}$ for which $\|P_{1-\sigma(j)}Q_j\|_\infty\to0$ for both $j$. Put
$$
s=\|P_{1-\sigma(0)}Q_0\|_\infty,\qquad
\eta=\|P_0Q_0P_1\|_\infty=s\sqrt{1-s^2},\qquad
Z_i=p_i^{-1/2}X_{ii}.
$$
The $X_{ii}$ are the environment blocks of the physical root $X=\sqrt A$ in the retained source basis. Thus $Z_i$ are positive operators on the same environment.

**Lemma 833.1 (The two cells whose overlaps vanish at alignment).** Write $i_j=1-\sigma(j)$. The discrepancy of each cell $(i_j,j)$ satisfies
$$
D_{i_jj}
=\sqrt{p_{i_j}}\,
  (P_{i_j}Q_jP_{1-i_j})\otimes(Z_{i_j}-Z_{1-i_j})
  +O_{S_2}(s\sqrt\Delta).
$$
In the leading term the first factor denotes the retained qubit operator and the second acts on the environment. In particular
$$
\|D_{i_jj}\|_2
=\sqrt{p_{i_j}}\eta\|Z_0-Z_1\|_2+o(\sqrt\Delta).
$$
The two leading matrices are adjoints up to the ratio of their source square-root populations.

*Proof.* In the notation of Proposition 832.1, let $N_{\mathrm d}=\sum_i P_i\otimes Z_i$. The proposition and its commutator estimate give $\|N-N_{\mathrm d}\|_2+\|V-N_{\mathrm d}\|_2=O(\sqrt\Delta)$. The physical expression is exactly
$$
D_{ij}=P^{1/2}(NP_iQ_j-P_iQ_jV).
$$
For a cell with overlap $s$, replacing $N,V$ by $N_{\mathrm d}$ gives Hilbert–Schmidt error $O(s\sqrt\Delta)$ by multiplication with $P_iQ_j$. The surviving commutator is $P^{1/2}[N_{\mathrm d},P_iQ_j]$, which in the source blocks gives the stated tensor. The two off-diagonal retained factors have norm $\eta$. Because $Q_0+Q_1=I$, the two factors of the surviving cells have opposite adjoint signs. The opposite signs of their environment differences cancel these signs, giving the adjoint relation. $\square$

**Theorem 833.2 (A reference-collapse bound controlled by the angular contrast).** Under the assumptions above put $v=\sqrt{p/p_0}$, $k=k(\log(p_0/p))$ as in §807. Then the full ordinary Petz trace error satisfies
$$
\frac e{2\sqrt\Delta}
\le
\sqrt{\tfrac12+p_{\sigma(1)}}+
\frac{1-k}{(1-v)\sqrt{p_0}}\,
       \frac{\eta\|Z_0-Z_1\|_2}{\sqrt\Delta}
+o(1).
$$
Consequently $\eta\|Z_0-Z_1\|_2=o(\sqrt\Delta)$ gives $e^2/\Delta\le2+4p_{\sigma(1)}+o(1)<6$ in the limsup sense. It suffices that $s=o(\sqrt\Delta)$ even when the two conditional root operators differ by a fixed amount. The proof allows arbitrary finite varying environments and supported singular joint states.

*Proof.* For each reference group use the cell $(\sigma(j),j)$ as the Hardy anchor with frequency $g_j=\log(p_{\sigma(j)}/q_j)$. Write $D_{\mathrm a,j}$ and $D_{\mathrm b,j}$ for the anchor discrepancy and the other discrepancy of group $j$, respectively. The representative shift from §§826–828 is bounded. Use their compact frequency cutoffs and shared Hardy budget on the two disjoint sets. The other-to-anchor pole ratio $\xi_j$ is $v$ for a bright anchor and $1/v$ for a dim anchor. On a compact joint pair put $r=\exp((g_j-\beta)/2)$. The Hardy field from Lemma 820.1 after scaling its variable by $r$ is $F=D_{\mathrm a,j}+(1+s')D_{\mathrm b,j}/(\xi_j+s')$ in the variable $s'$, with weight $w_r\,d\nu$ of §829. Define
$$
M_j=D_{\mathrm a,j}+k D_{\mathrm b,j},\qquad
c_j=1-\frac{\Theta_{\xi_j}+k}{2}
=-\frac{\xi_j}{1-\xi_j}(1-k),
$$
where $\Theta_\xi$ is the scalar integral of §829. The exact scalar decomposition is
$$
D_j=\tfrac12 M_j+\tfrac12\int F\,d\nu+c_j D_{\mathrm b,j}.
$$
Use the same decomposition entrywise on each compact cutoff. The full projected logistic form for each reference group is
$$
\|M_j Q_j\|_2^2+(1-k^2)\|D_{\mathrm b,j}Q_j\|_2^2 .
$$
By §827 the two projected logistic forms and $\|D_1Q_0\|_2^2$ have total energy at most $\mathcal L+o(\Delta)$. The latter pays for the actual coherent cross term, while the opposite cross term has trace norm $o(\sqrt\Delta)$. The quadratic recovery term is $O(\Delta)$.

Pair the compact projected column with $WQ_j$ for one Hermitian contraction $W$. Lemma 827.1 moves the right projection through the logistic combination $M_j$ at $O_T(\Delta)$ trace error since each full group has bounded logistic cost relative to $\Delta$. The compact Hardy functional uses the original selected amplitudes and contributes from the one shared budget $\mathcal R$. The dual weights of the two halves sum for group $j$ to at most
$$
\frac13 t_j+\frac16\sqrt{p_{\sigma(j)}t_j},\qquad t_j=\|XWQ_j\|_2^2,
$$
by the same weight computation as in §830. More explicitly $\lambda r=e^{g_j/2}\sqrt{\lambda\mu}$ and the physical reference test mass is at most $q_j$. Summing gives at most $1/2$ because the two anchor populations sum to one and $t_0+t_1\le1$. The coherent cross term has complementary weight at most $\operatorname{Tr}(Q_1P^2)/\operatorname{Tr}(Q_1P)=p_{\sigma(1)}+o(1)$ by alignment and the positive source floor. Thus the two half functionals and the coherent term give a total trace bound $(\sqrt{1/2+p_{\sigma(1)}}+o(1))\sqrt\Delta$ by direct-sum Cauchy–Schwarz.

For the other term, $\|X\|_2=1$ and the compact entrywise cutoff is a contraction in Hilbert–Schmidt norm. Its absolute tested contribution is bounded by $\sum_j |c_j|\|D_{\mathrm b,j}\|_2$. By Lemma 833.1 and $p=p_0v^2$ this bound equals
$$
\frac{1-k}{1-v}(\sqrt{p_0}+v\sqrt p)\,\eta\|Z_0-Z_1\|_2+o(\sqrt\Delta)
=\frac{1-k}{(1-v)\sqrt{p_0}}\,\eta\|Z_0-Z_1\|_2+o(\sqrt\Delta).
$$
The bound is independent of the compact cutoff. Taking the sequence limit at fixed cutoff and then removing the trace tails proves the inequality. Finally $\|Z_i\|_2\le1$ follows from $\|P_iX\|_2^2=p_i$, giving the last sufficient condition. $\square$

**Proposition 833.3 (A positive-loss family at the angular-contrast scale).** Fix $0<p<1/2$ and distinct faithful environment states $\tau_0,\tau_1$. There are faithful joint states with opposite retained alignment approached as $s,q\to0$ for which $\Delta=s^2 d_p$ exactly, where
$$
d_p=p_0D(\tau_0\Vert\tau_1)+pD(\tau_1\Vert\tau_0)>0 .
$$
The angular contrast in Theorem 833.2 divided by $\sqrt\Delta$ has a positive limit. The actual Petz score converges to
$$
\frac{4\|p_0\tau_0-p\tau_1-(p_0-p)\sqrt{\tau_1}\sqrt{\tau_0}\|_1^2}{d_p}
\le4.
$$

*Proof.* Let $P_i$ be the retained coordinate projections with normalized basis $|i\rangle$, and take $Q_0,Q_1$ onto $s|0\rangle+\sqrt{1-s^2}|1\rangle$ and $\sqrt{1-s^2}|0\rangle-s|1\rangle$. Set $A=p_0P_0\otimes\tau_0+pP_1\otimes\tau_1$ and $B=q_0Q_0\otimes\tau_1+qQ_1\otimes\tau_0$. Both are faithful and their retained traces are the desired marginals. Taking each block logarithm gives the true entropy loss as the sum of $p_i\operatorname{Tr}(P_iQ_j)D(\tau_i\Vert\tau_{1-j})$. The terms with different environment states have weights $s^2p_i$, giving the exact formula. In the source basis $Z_i=\sqrt{\tau_i}$, so the normalized angular contrast tends to $\|\sqrt{\tau_0}-\sqrt{\tau_1}\|_2/\sqrt{d_p}>0$.

In the reference basis, the return has off-diagonal block $\langle q_0,Pq_1\rangle\sqrt{\tau_1}\sqrt{\tau_0}$, since the factors $q_j$ cancel from the two reference square roots and the inverse marginal. Subtracting from the source gives off-diagonal block $s\sqrt{1-s^2}$ times the matrix inside the trace norm in the assertion. Each diagonal difference is $O(s^2)$ in trace norm. The Hermitian matrix with only the two off-diagonal blocks $T,T^*$ has trace norm $2\|T\|_1$, so the limit follows. With $X_i=\sqrt{\tau_i}$ the matrix in question is $p_0(X_0-X_1)X_0+pX_1(X_0-X_1)$, of trace norm at most $\|X_0-X_1\|_2$. Each relative entropy in $d_p$ is at least $\|X_0-X_1\|_2^2$. For faithful states this last inequality follows by Jensen applied to their mixed spectral probability law, giving $D(\tau_i\Vert\tau_{1-i})\ge -2\log\operatorname{Tr}(X_0X_1)\ge 2-2\operatorname{Tr}(X_0X_1)$. Thus the limiting coefficient is at most four. $\square$

## 追加锚（本行以下为增补区）

## 834. The source off-diagonal BKM defect with its retained trace constraint

For positive scalars use the continuous logarithmic mean $L(x,y)=(x-y)/(\log x-\log y)$. Let $a+b=1$, $a,b>0$,. Set $\ell=L(a,b)$ and define
$$
M(x,y)=L(ax,by),\qquad
R(x,y)=\partial_x M(1,1)x+\partial_y M(1,1)y,qquad
C(x,y)=\frac{1+4a}{12}x+\frac{1+4b}{12}y.
$$

**Lemma 834.1 (Affine bound for the logarithmic-mean Schur complement).** For all $x,y>0$,
$$
(M-\ell\sqrt{xy})^2\le(R-M)(C-M).
$$
Here $R\ge M$, with strict inequality when $x\ne y$, and $C\ge M$. The affine majorant $C$ touches the continuous Schur complement $M+(M-\ell\sqrt{xy})^2/(R-M)$ with matching first derivatives at $x=y$.

*Proof.* Both sides are homogeneous and invariant under swapping $(a,x)$ with $(b,y)$. First assume $a<b$, put $y=1$ and write $D=\log(b/a)>0$, $u=(\ell-a)/D$ and $\beta=(1+4a)/12$. Let $M_r=M(r,1)$, so $R(r,1)=\ell+u(r-1)$ and $C(r,1)=1/2+\beta(r-1)$. The integral $M(x,y)=\int_0^1 a^s b^{1-s} x^s y^{1-s}\,ds$ proves $R\ge M$ and strictness off the diagonal by the weighted arithmetic-geometric mean inequality. Differentiating $(D-\log r)M_r=b-ar$ at $r=1$, and writing $h=\ell-2u>0$, gives
$$
M_1=\ell,\quad M'_1=u,\quad M''_1=-h/D,\quad
M'''_1=(-3h/D-3u+2\ell)/D .
$$
The quotient in the Schur complement extends analytically at one because its numerator and denominator vanish to order two with nonzero denominator coefficient. Its value there is $hD/2$ and its first derivative is $(hD/2)(1/D+(\ell/6-u)/h)$, by the second-order Taylor expansion of $M_r-\ell\sqrt r$ and the third-order expansion of $R-M$. Using $D\ell=b-a$ and $Du=\ell-a$ gives value $1/2$ and derivative $\beta$ for the full Schur complement.

Set $r=t^2$, and abbreviate $R=R(t^2,1)$, $C=C(t^2,1)$. Define the polynomials $P(t)=RC-\ell^2t^2$ and $Q(t)=(R+C-2\ell t)(b-at^2)$. Let $H(t)=P(t)(D-2\log t)-Q(t)$. At $t=1$ it has a zero of order at least four, by the value and slope of the Schur complement and the double zero of $R-M$. At $T=\sqrt{b/a}>1$ both terms in $H$ vanish.

Write $P(t)=P_0+P_2t^2+P_4t^4$. Its coefficients satisfy $P_0=(\ell-u)(1/2-\beta)$, $P_4=u\beta$ and $P_2\ge-\ell^2$. The integral defining $M$ gives $u/\ell\le1/2$ by pairing $s$ with $1-s$ under the decreasing weight $a^s b^{1-s}$. Also
$$
\frac{Du}{\ell}=1-\frac{D}{e^D-1}\ge\frac{D}{D+2}\ge\frac12\tanh(D/2)=\frac{D\ell}{2}.
$$
The first inequality uses $e^D-1\ge D+D^2/2$. For the second, use $\tanh(D/2)\le\min(D/2,1)$ and split at $D=2$. Thus $u\ge\ell^2/2$. Since $\beta\ge1/12$, $1/2-\beta\ge1/4$ and $\ell-u\ge\ell/2$, we obtain $144P_0P_4\ge3\ell^3/4>\ell^4$ from $\ell\le1/2$. Thus $24P_0+4P_2t^2+24P_4t^4>0$ for $t>0$. The degree of $Q$ is at most four and direct differentiation gives
$$
H^{(5)}(t)=-2t^{-5}(24P_0+4P_2t^2+24P_4t^4)<0.
$$
The Hermite remainder at the nodes $1,1,1,1,T$ yields $H(t)=H^{(5)}(\xi)(t-1)^4(t-T)/5!$ for a positive $\xi$ between the nodes and $t$. It follows that $H(t)/(D-2\log t)>0$ for $t\notin\{1,T\}$. The ratio is exactly $RC-\ell^2t^2-(R+C-2\ell t)M(t^2,1)$. Continuity treats $1,T$. Expanding this expression gives the desired inequality. Since $R-M>0$ off the diagonal it also proves $C\ge M$ there. On the diagonal $C=1/2\ge\ell$. When $a=b$, continuity of $M$, $R$ and $C$ in $(a,b)$ proves the inequality. In that case $M_r-\ell\sqrt r=O((r-1)^2)$ and $R-M_r$ still has a strict quadratic zero, so the quotient has zero value and derivative at one. The value and derivative of $M_r$ are then $1/2$ and $1/4$. Homogeneity gives the matching derivative in the other variable. $\square$

**Theorem 834.2 (The constrained BKM sector and its trace error).** Let $\tau_0,\tau_1$ be faithful density matrices on any common finite environment, with eigenvalues $x_m,y_n$ and orthonormal eigenvectors $u_m,v_n$. For an arbitrary environment matrix $J$ let $J_{mn}=\langle u_m,Jv_n\rangle$, $z=\operatorname{Tr}J$, and
$$
E_J=\sum_{m,n}\frac{|J_{mn}|^2}{L(a x_m,b y_n)}-\frac{|z|^2}{\ell}.
$$
For every environment test matrix $W$,
$$
\left|\operatorname{Tr}W^*(J-z\sqrt{\tau_0}\sqrt{\tau_1})\right|^2
\le E_J
\left[
\frac{1+4a}{12}\operatorname{Tr}(\tau_0 WW^*)+
\frac{1+4b}{12}\operatorname{Tr}(\tau_1 W^*W)
\right].
$$
In particular the squared trace norm of this sector is at most $E_J/2$.

*Proof.* Put $U_{mn}=\langle u_m,v_n\rangle$, $g_{mn}=\sqrt{x_m y_n}$, $M_{mn}=M(x_m,y_n)$ and $R_{mn}=R(x_m,y_n)$. The marginal trace is $z=\sum\overline{U_{mn}}J_{mn}$. The two normalized spectra and unitarity of $U$ give $\sum R_{mn}|U_{mn}|^2=\ell$, while $d=\sum M_{mn}|U_{mn}|^2\le\ell$. If $d<\ell$, invert the positive quadratic form $M^{-1}-UU^*/\ell$ on vectorized entries. Its inverse is $M+MUU^*M/(\ell-d)$. For the test functional on $J-zgU$, let $c=\langle gU,W\rangle$ in the Hilbert–Schmidt inner product. Its exact dual cost is
$$
\sum M_{mn}|W_{mn}|^2-\ell|c|^2+
\frac{|\langle (M-\ell g)U,W\rangle|^2}{\ell-d}.
$$
Use Cauchy–Schwarz with weight $R-M$ and $\sum(R-M)|U|^2=\ell-d$. Lemma 834.1 bounds the fractional term by $\sum(C-M)|W|^2$. Terms with $R=M$ have $M-\ell g=0$. If $d=\ell$, equality in the weighted arithmetic-geometric bound gives $gU=MU/\ell$ on the support of $U$. The energy is then exactly $\sum |J-zgU|^2/M$ by expansion, so Cauchy–Schwarz gives the smaller dual cost $\sum M|W|^2\le\sum C|W|^2$. In both cases evaluate the affine weight in the two eigenbases, and take the supremum over contractions for the trace norm. $\square$

## 追加锚（本行以下为增补区）

## 835. The physical Petz tangent at a regular retained alignment

Keep the qubit partial trace and ordered retained reference eigenvalues $q_0=1-q,q_1=q$ of §833. In the retained reference basis write
$$
B=\begin{pmatrix}q_0\tau_0&\sqrt{qq_0}\,K^*\\
\sqrt{qq_0}\,K&q\tau_1\end{pmatrix},\qquad
A=\begin{pmatrix}a\tau_0+E_0&J\\J^*&b\tau_1+E_1\end{pmatrix},
$$
where $a=\operatorname{Tr}A_{00}$, $b=\operatorname{Tr}A_{11}=1-a$ and the $E_j$ have zero trace. The normalized conditionals $\tau_j$ are density matrices and $z=\operatorname{Tr}J$ is the off-diagonal entry of the source marginal $P$.

**Theorem 835.1 (Regular reference collapse at angle of order the square root of the loss).** Suppose $q\to0$, $\Delta>0$ tends to zero, and the smaller source eigenvalue tends to $p_*\in(0,1/2)$. Assume both normalized reference conditionals have eigenvalues at least a fixed $\epsilon>0$ and $s=O(\sqrt\Delta)$ at one of the retained alignments in §833. Then
$$
\frac{e^2}{\Delta}\le 4+2b+o(1).
$$
In particular the limiting bound is at most $6-2p_*$. The relative rates of $q$ and $\Delta$ are arbitrary. The two faithful conditionals can be different and can fail to commute.

*Proof.* Put $t=\sqrt\Delta$, $h=\sqrt{q/q_0}$. Proposition 832.1 and Theorem 826.1 give $\|X-P^{1/2}V\|_2=O(t)$ and $\|Y_{10}\|_2=O(\sqrt q\,t)$ for $V=Q^{-1/2}Y$. From $B=Y^2$ and $\|Y\|_\infty\le1$ we obtain $\|K\|_2=O(t)$. Also $z=O(s)=O(t)$ by the retained alignment. In what follows the retained source blocks stay bounded below, and the floor $\epsilon$ also bounds the environment dimension. All estimates can therefore be taken in Hilbert–Schmidt norm or trace norm with constants depending only on the floors.

Here is the block expansion, including its dependence on $h$. Write $B/q_0=\bigl(\begin{smallmatrix}\tau_0&hK^*\\hK&h^2\tau_1\end{smallmatrix}\bigr)$. Its upper spectral subspace is the graph of $hG$, with
$$
K+h^2\tau_1G=G\tau_0+h^2GK^*G,qquad
G=K\tau_0^{-1}+O(h^2\|K\|_2).
$$
The equation has a unique small solution by the implicit function theorem, since at $h=0$ its derivative in $G$ is right multiplication by $-\tau_0$. The constants are uniform on the compact set of faithful conditionals and the formula for the remainder follows from the equation and $G=O(\|K\|_2)$. The graph and its orthogonal complement have isometries $(I,hG)^\intercal(I+h^2G^*G)^{-1/2}$ and $(-hG^*,I)^\intercal(I+h^2GG^*)^{-1/2}$. The graph compression is $H=\tau_0+O(h^2\|K\|_2^2)$. The complementary compression is $h^2S$, where
$$
S=(I+h^2GG^*)^{-1/2}
[\tau_1-GK^*-KG^*+G\tau_0G^*]
(I+h^2GG^*)^{-1/2}
=\tau_1-K\tau_0^{-1}K^*+O(h^2\|K\|_2^2).
$$
Both $H,S$ are faithful with a uniform floor for small $h,t$.

Applying the square root in the two compressions and conjugating back gives
$$
V_{00}=\sqrt{\tau_0}+O(h^2t^2),\qquad
V_{11}=\sqrt{\tau_1}+O(t^2),\qquad
V_{10}=K\tau_0^{-1/2}+O(ht),\qquad V_{01}=O(ht).
$$
For instance the leading lower-left term of the square root of $B/q_0$ comes from $hG\sqrt H$, which becomes $K\tau_0^{-1/2}+O(h^2t)$ upon dividing by $h$. The lower compression contributes $O(ht)$ after this division. The two diagonal estimates follow from the bounds on $H,S$ and the quadratic graph rotations. Now $\|X-P^{1/2}V\|_2=O(t)$ and $z=O(t)$ imply $A=\operatorname{diag}(a\tau_0,b\tau_1)+O(t)$, by approximating $X$ by $\operatorname{diag}(\sqrt{a\tau_0},\sqrt{b\tau_1})$ and squaring. In particular $E_0,E_1,J=O(t)$.

For the logarithm use the same graph and the two blocks $\log H$, $2\log h+\log S$, plus the scalar $\log q_0$. Relative to $B^{\rm d}=\operatorname{diag}(q_0\tau_0,q\tau_1)$ the upper log diagonal differs by $O(h^2(1+|\log h|)t^2)$, the lower log diagonal differs by $-D\log_{\tau_1}[K\tau_0^{-1}K^*]+O(h^2(1+|\log h|)t^2+t^4)$, and the log off-diagonal block is $O(h(1+|\log h|)t)$. These follow by multiplying the two graph isometries with their log blocks and Taylor expanding the logarithm of $S$ on the uniform floor. The log off-diagonal block pairs with $J=O(t)$, so it is $o(t^2)$ in the loss. Using $\operatorname{Tr}\tau_1D\log_{\tau_1}[F]=\operatorname{Tr}F$, we obtain
$$
\operatorname{Tr}A(\log B^{\rm d}-\log B)=b\operatorname{Tr}K\tau_0^{-1}K^*+o(t^2).
$$

For $F$ Hermitian let $g_D(F,F)=\operatorname{Tr} F\,D\log_D[F]$. The pinched loss is
$$
D(A\Vert B^{\rm d})-D(P\Vert Q)
=\operatorname{Tr}A\log A-\operatorname{Tr}P\log P-\sum_j\operatorname{Tr}A_{jj}\log\tau_j.
$$
Taylor expansion at $A^{\rm d}_*=\operatorname{diag}(a\tau_0,b\tau_1)$ and $P^{\rm d}_*=\operatorname{diag}(a,b)$ gives zero constant and linear terms. The off-diagonal divided differences are reciprocals of logarithmic means, and the marginal off-diagonal is $z$. The eigenvalue floors bound the third-order remainders uniformly. Consequently,
$$
\Delta=\tfrac12 g_{a\tau_0}(E_0,E_0)+\tfrac12 g_{b\tau_1}(E_1,E_1)+E_J+
b\operatorname{Tr}K\tau_0^{-1}K^*+o(t^2),
$$
with $E_J$ as in Theorem 834.2. These four terms are nonnegative.

The Petz return is $V^*PV$. The diagonal leading residuals are $E_0,E_1$ and its upper-right leading residual is
$$
J-z\sqrt{\tau_0}\sqrt{\tau_1}-b\tau_0^{-1/2}K^*\sqrt{\tau_1}.
$$
The trace norm of the error in this expansion is $o(t)$ by the expansion of $V$ and $z=O(t)$. Take a Hermitian contraction as the trace test and write its diagonal blocks as $W_0,W_1$ and its upper-right block as $U$. Let $x=\operatorname{Tr}\tau_0 UU^*$ and $y=\operatorname{Tr}\tau_1 U^*U$. In the dual expression for $e/2$, the diagonal terms have combined squared dual cost at most $(a\operatorname{Tr}\tau_0W_0^2+b\operatorname{Tr}\tau_1W_1^2)/2$. This follows from the divided-difference formula and the upper bound of the logarithmic mean by the arithmetic mean. The off-diagonal source term has squared dual cost at most $(1+4a)x/12+(1+4b)y/12$ by Theorem 834.2. The coherent reference term has squared dual cost $by$ by Hilbert–Schmidt Cauchy–Schwarz in $K\tau_0^{-1/2}$. Since the square of the Hermitian test is at most the identity, the sum of these three costs is at most
$$
\tfrac12(1-ax-by)+\tfrac{1+4a}{12}x+\tfrac{1+4b}{12}y+by
\le 1+b/2.
$$
Here $0\le x,y\le1$ and the two affine coefficients sum to $1/2$. Direct-sum Cauchy–Schwarz uses the four energies above and yields the desired bound. $\square$

## 追加锚（本行以下为增补区）

## 836. The sharp uniform coefficient in the regular opposite-alignment regime

**Theorem 836.1 (Sharp orientation-dependent regular bound).** Keep the setting of Theorem 835.1 and suppose the reference line $Q_1$ approaches the larger source eigenline, so $a\to p_*<1/2$ and $b\to1-p_*$. Then $\limsup e^2/\Delta\le 6-4p_*$. This constant is the supremum over the regular families in Theorem 835.1, even with a common two-dimensional classical environment and with the conditionals uniformly bounded away from zero. The bound on the normalized angle may depend on the family.

*Proof of the upper bound.* Keep the joint dual costs from Theorem 835.1. Their sum is at most
$$
\tfrac12+\tfrac{1-2a}{12}x+\tfrac{1+10b}{12}y
\le \tfrac12+b
$$
because $a\le1/2$ for all sufficiently late data and $0\le x,y\le1$. The second inequality uses $a+b=1$. Direct-sum Cauchy–Schwarz therefore bounds the full score by $2+4b+o(1)$.

*Proof of sharpness.* Put $a=p_*$, $b=1-a$, choose $0<\rho<1/2$, and use the binary environment conditionals and test
$$
\tau_0=\tfrac12\operatorname{diag}(1+\rho,1-\rho),\qquad
\tau_1=\tfrac12\operatorname{diag}(1-\rho,1+\rho),\qquad
W=\operatorname{diag}(1,-1).
$$
Use $B$ from Theorem 835.1 with $K=\varepsilon K_0$ and
$K_0=-\sqrt{\tau_1}W\sqrt{\tau_0}$. Its trace is zero since the two products of conditional eigenvalues are equal. The diagonal entries of the source are exactly $a\tau_0,b\tau_1$, and its upper-right block is $\varepsilon J_0$ specified below. For fixed $\rho$, all data are faithful for sufficiently small $\varepsilon$. For $B$ this follows also by congruence with $Q^{1/2}$ from the positivity of the normalized two-by-two block matrix, independently of $q$. The trace-zero condition for $K_0$ gives the exact retained reference $Q=\operatorname{diag}(1-q,q)$. The exact source off-diagonal marginal is $\varepsilon\operatorname{Tr}J_0$.

Put $\ell=L(a,b)$ and
$$
m_+=\tfrac12 L(a(1+\rho),b(1-\rho)),\qquad
m_-=\tfrac12 L(a(1-\rho),b(1+\rho)),\qquad
d=m_++m_-.
$$
Strictness in the tangent bound for the logarithmic mean gives $d<\ell$ for $\rho>0$. In the two diagonal environment entries take the real vectors $\mathbf 1=(1,1)^\intercal$, $w=(1,-1)^\intercal$, and put $M=\operatorname{diag}(m_+,m_-)$. Define $J_0$ to have the two components of the vector $(M^{-1}-\mathbf 1\mathbf 1^*/\ell)^{-1}w$ on the two flags. The operator $(\operatorname{Tr}J_0)\sqrt{\tau_0}\sqrt{\tau_1}$ is orthogonal to $W$. The exact constrained dual calculation of Theorem 834.2 gives the source energy and its tested residual as the same positive scalar
$$
F_\rho=d+\frac{(m_+-m_-)^2}{\ell-d}.
$$
Furthermore $b\operatorname{Tr}K_0\tau_0^{-1}K_0^*=b$, and the coherent reference residual paired with $W$ is also $b$ with the chosen sign. Indeed $-b\tau_0^{-1/2}K_0^*\sqrt{\tau_1}=bW\tau_1$.

Apply the block and entropy expansions from the proof of Theorem 835.1 with small parameter $\varepsilon$. Those expansions require only the explicitly verified conditions $K,J,E_j=O(\varepsilon)$ and the fixed floors, and hence yield, along any $q=q(\varepsilon)\to0$,
$$
\Delta=\varepsilon^2(F_\rho+b)+o(\varepsilon^2),\qquad
e/2\ge \varepsilon(F_\rho+b)+o(\varepsilon).
$$
For the second bound use the Hermitian contraction with off-diagonal blocks $W$ and zero diagonal. It follows that the actual score has liminf at least $4(F_\rho+b)$. The norm angle from opposite alignment is $O(\varepsilon)=O(\sqrt\Delta)$ for every fixed $\rho$, by perturbing the two retained eigenprojections with the fixed gap $b-a>0$.

To finish take $\rho\downarrow0$ across these families. With $u=\partial_x L(ax,b)|_{x=1}$ and $D=\log(b/a)$ as in Lemma 834.1, expansion in $r=(1+\rho)/(1-\rho)$ gives
$$
m_\pm=\ell/2\pm(2u-\ell)\rho/2+M''_1\rho^2+O(\rho^3),
\qquad M''_1=(2u-\ell)/D.
$$
Thus $F_\rho\to\ell+D(\ell-2u)/2=1/2$. The conditional eigenvalues are always at least $1/4$. The sharpness follows by first taking $\varepsilon\to0$ at fixed $\rho$, and then taking the supremum over $\rho$. $\square$

## 追加锚（本行以下为增补区）

## 837. The physical tangent at a separated retained angle

Let $P$ be a faithful qubit density with distinct eigenvalues $p_0,p_1$ and rank-one spectral projections $P_0,P_1$. Let $u,v$ be orthonormal retained vectors, $Q_0=|u\rangle\langle u|$, $Q_1=|v\rangle\langle v|$, and choose an orthonormal eigenbasis of $P$. Assume $\eta=|(Q_1)_{01}|>0$. Write $\pi_j=\operatorname{Tr}(P Q_j)$, $\pi=\pi_1$. For a faithful environment state $\tau$, let $Z=\sqrt\tau$, and let $x_m$ be its eigenvalues in an orthonormal basis. Relative to $(u,v)$ put
$$
A=P\otimes\tau+tF,\qquad
B=\begin{pmatrix}
q_0(\tau+tH_0)&t\sqrt{q_0q}\,K^*\\
t\sqrt{q_0q}\,K&q(\tau+tH_1)
\end{pmatrix},
\qquad q_0=1-q .
$$
Here $F,H_0,H_1$ are Hermitian, $\operatorname{Tr}_E F=0$, $\operatorname{Tr}H_j=0$ and $\operatorname{Tr}K=0$. For fixed bounded perturbations these are faithful states for small $t$ and all $0<q<1/2$. Positivity of $B$ follows by congruence with the square root of $q_0Q_0+qQ_1$. Write $H=Q_0\otimes H_0+Q_1\otimes H_1$.

**Theorem 837.1 (Uniform separated-angle expansion with physical marginal constraints).** As $q,t\downarrow0$ at arbitrary relative rates, the relative entropy loss and the ordinary Petz residual satisfy
$$
\begin{aligned}
\Delta&=t^2\mathcal E+o(t^2),\\
A-\mathcal R_B(P)&=t\mathcal T+o_1(t),\\
\mathcal E
 &=\tfrac12 g_{P\otimes\tau}(F,F)
 -\operatorname{Tr}F\sum_j Q_j\otimes D\log_\tau[H_j]
 +\tfrac12\sum_j\pi_j g_\tau(H_j,H_j)
 +\pi\operatorname{Tr}(K\tau^{-1}K^*),\\
\mathcal T&=F-(I\otimes Z)P V_1-V_1^*P(I\otimes Z),\\
V_1&=\sum_j Q_j\otimes D\sqrt\tau[H_j]+|v\rangle\langle u|\otimes K Z^{-1}.
\end{aligned}
$$
Here $P$ in retained operators is lifted by the identity, $g_D(G,G)=\operatorname{Tr}G D\log_D[G]$, and $o_1(t)$ is in trace norm. The remainders are uniform with fixed positive lower bounds for the eigenvalues of $P,\tau$ and fixed bounds on the perturbations. In particular, a lower bound on the smallest eigenvalues of the two normalized reference diagonal blocks and separation of the retained angle put arbitrary sequences from §832 into this model with $t=\sqrt\Delta$ and bounded perturbations.

*Proof.* For the two expansions write $h=\sqrt{q/q_0}$ and divide $B$ by $q_0$. Its two spectral subspaces are the graph of $hG$ and its orthogonal complement, where
$$
tK+h^2(\tau+tH_1)G
=G(\tau+tH_0)+h^2 t G K^*G .
$$
As in §835, the graph equation has a smooth solution near zero with $G=tK(\tau+tH_0)^{-1}+O(h^2t)$ uniformly. The compressed matrices are $D_0$ and $h^2 D_1$, with
$$
D_0=\tau+tH_0+O(h^2t^2),\qquad
D_1=\tau+tH_1-t^2K\tau^{-1}K^*+O((h^2+t)t^2).
$$
The second formula follows by compressing to the normalized graph columns $(-hG^*,I)^\intercal(I+h^2GG^*)^{-1/2}$. The two compressed densities before the factor $h^2$ have uniform positive floors. Applying square roots gives $Q^{-1/2}\sqrt B=I\otimes Z+tV_1+O_1((h+t)t)$. Expanding its product with $P$ proves the residual formula.

Write $B^{\rm d}$ for $B$ with the off-diagonal blocks removed. The upper diagonal block of $\log B-\log B^{\rm d}$ is $O(h^2(1+|\log h|)t^2)$ and the lower diagonal block is
$$
-t^2D\log_\tau[K\tau^{-1}K^*]+O((h^2(1+|\log h|)+t)t^2).
$$
These estimates follow by applying $\log$ to the two compressed densities and conjugating back. The off-diagonal block is $O(h(1+|\log h|)t)$, with Taylor remainder after its linear term of size $O(h(1+|\log h|)t^2)$. To verify the latter estimate, use the graph isometries and the two logarithms $\log D_0$, $2\log h+\log D_1$. Each cross block has an explicit factor $hG$ or $hG^*$, and the factors remaining after the explicit $h$ have two bounded derivatives in $t$ up to $O(1+|\log h|)$. The implicit equation for $G$ and uniform floors give these derivative bounds on a fixed neighborhood of $t=0$.

In an eigenbasis of $\tau$, the diagonal environment entries of the lower off-diagonal derivative at $t=0$ are
$$
h K_{mm}\frac{\log(h^2 x_m)-\log x_m}{h^2x_m-x_m}.
$$
Their trace against $\tau$ is a scalar multiple of $\operatorname{Tr}K$ and hence vanishes. The other off-diagonal derivative is its adjoint. This removes the potentially leading contribution from the generally nonzero retained off-diagonal block of $P\otimes\tau$. The pairing of $tF$ with the off-diagonal term is $O(h(1+|\log h|)t^2)$. The upper and lower diagonal formulas and $\operatorname{Tr}(\tau D\log_\tau[J])=\operatorname{Tr}J$ now give
$$
\operatorname{Tr}A(\log B^{\rm d}-\log B)
=t^2\pi\operatorname{Tr}(K\tau^{-1}K^*)+o(t^2).
$$

For the pinched loss, subtracting the marginal term cancels the scalar logarithms of $q_0,q$. At $A=P\otimes\tau$ the first-order terms vanish by $\operatorname{Tr}_E F=0$ and $\operatorname{Tr}H_j=0$. Expand the von Neumann entropy term and $\log(\tau+tH_j)$ to second order. The identity
$\operatorname{Tr}(\tau D^2\log_\tau[H_j,H_j])=-g_\tau(H_j,H_j)$ follows by differentiating $\operatorname{Tr}((\tau+tH_j)D\log_{\tau+tH_j}[H_j])=\operatorname{Tr}H_j$. This yields the three pinched terms in $\mathcal E$, and adding the coherent energy proves the assertion.

For the final claim, put $t=\sqrt\Delta$ and apply the common-root estimate in Proposition 832.1. For $V=Q^{-1/2}\sqrt B$ the normalized reference matrix is $VV^*$, so it is within $O(t)$ of $I\otimes\tau_*$ for the common-root density $\tau_*$. The joint source is within $O(t)$ of $P\otimes\tau_*$ by squaring the source-root estimate. Use the first normalized reference condition to replace $\tau_*$ by an exact density $\tau$ at distance $O(t)$ and with a fixed floor. The normalized reference blocks and joint source now have precisely the stated form with bounded $F,H_j,K$ and exact trace constraints. The fixed floors bound the dimensions and make the preceding Taylor estimates uniform. $\square$

For each ordered environment pair put
$$
l=L(x_m,x_n),\quad M_{ik}=L(p_i x_m,p_k x_n),\quad
A_{ik}=\frac{\sqrt{x_m}p_i+\sqrt{x_n}p_k}{\sqrt{x_m}+\sqrt{x_n}},\quad
d=l-M_{01}-M_{10}>0 .
$$
The strict inequality follows by strict concavity of the logarithmic mean on nonproportional positive pairs. Let $q_{ik}=(Q_1)_{ik}$ and let $W$ be a Hermitian contraction on the joint space. Use $W_{ik}^{mn}$ for its entries in the retained and environment eigenbases and $T_W=\langle u|WP|v\rangle$ for the indicated environment operator. Define
$$
\begin{aligned}
\mathcal D(P,Q_1,\tau,W)
={}&\tfrac12\sum_{m,n}\left[
\sum_{i,k}M_{ik}|W_{ik}^{mn}|^2+
\frac{\left|\sum_{i\ne k}\overline{W_{ik}^{mn}}(M_{ik}-lA_{ik})q_{ik}/\eta\right|^2}{d}
\right]+\frac{\operatorname{Tr}(\tau T_W^*T_W)}{\pi}.
\end{aligned}
$$

**Theorem 837.2 (Exact variational criterion after doubling the environment).** At fixed $P,Q_1$ as above, the supremum of the positive-loss limiting ordinary Petz score in Theorem 837.1 over finite faithful environments and tangents equals
$$
4\sup_{\tau,W=W^*,\,\|W\|_\infty\le1}\mathcal D(P,Q_1,\tau,W).
$$
For any one test on an environment of dimension $d_E$, its value on the right is a lower bound realized by a physical tangent on dimension $2d_E$. The reference eigenvalue can tend to zero at any positive rate. The supremum over contractions can be taken over Hermitian unitaries.

*Proof.* Diagonalize $P$ and $\tau$. In a given environment pair, put $h_j=(H_j)_{mn}$ and $\delta h=h_1-h_0$. Completing the square in the first three energy terms of Theorem 837.1 yields
$$
\tfrac12\sum_{i,k}\frac{|G_{ik}|^2}{M_{ik}}+
\frac{\eta^2d}{2l^2}|\delta h|^2,\qquad
G_{ik}=F_{ik}-M_{ik}H_{ik}/l.
$$
Indeed the common part $h_0I$ cancels after using $M_{ii}=p_i l$. The conditional contrast costs $\pi/l-\sum M_{ik}|q_{ik}|^2/l^2$. For a qubit rank-one projection $q_{ii}(1-q_{ii})=\eta^2$ and $|q_{01}|^2=|q_{10}|^2=\eta^2$, giving the displayed contrast cost. Diagonal divided differences for the square-root derivative give the source and conditional part of the residual as
$$
G_{ik}+(M_{ik}/l-A_{ik})q_{ik}\delta h .
$$
The correction vanishes for $i=k$. The common part again cancels. Each ordered environment pair has its reversed conjugate block, and the weights and residual coefficients obey the same symmetry. The dual cost of pairing these residuals with $W/2$ is therefore exactly the ordered-pair sum in $\mathcal D$ before trace constraints. It is attained by the Riesz representatives in $G$ and $\delta h$, which satisfy Hermiticity under the same symmetry.

The coherent energy is $\pi\|K Z^{-1}\|_2^2$ and its half trace functional is the real part of $\operatorname{Tr}(T_W Z K Z^{-1})$, with a sign determined by the source-minus-return residual. Before imposing $\operatorname{Tr}K=0$ its dual cost is $\operatorname{Tr}(\tau T_W^* T_W)/\pi$. The physical trace constraint would subtract $|\operatorname{Tr}(\tau T_W)|^2/\pi$. Thus $\mathcal D$ bounds the full physical dual. For arbitrary regular sequences at fixed limiting retained data, the uniform expansion also gives the upper estimate along the corresponding tangents.

To realize the preconstraint cost of a fixed test, first choose the Riesz representatives in the unconstrained energy coordinates $G,\delta h,K$. Recover $F$ from $G$ by taking $H_0=0,H_1=(\delta h)_{mn}$. The coherent sign can be absorbed in $K$. This gives finite perturbations with energy $\mathcal D$ and tested half residual $\mathcal D$. If $\mathcal D=0$ the lower inequality is immediate. For positive $\mathcal D$, tensor $\tau$ with $I_2/2$, tensor each perturbation with $J/2$ where $J=\operatorname{diag}(1,-1)$, and tensor the test with $J$. All physical trace constraints hold because $\operatorname{Tr}J=0$. The two equal-weight flags preserve the energy and tested residual by homogeneity of divided differences, or by evaluating the two blocks at parameters $t$ and $-t$. The doubled model is faithful for sufficiently small $t$ and Theorem 837.1 gives positive loss and limiting score at least $4\mathcal D$. Taking suprema proves equality. A Hermitian contraction is a convex combination of Hermitian unitaries in its spectral basis. Convexity of the quadratic cost $\mathcal D$ then gives the last claim. $\square$

## 追加锚（本行以下为增补区）

## 838. A rational obstruction to an arithmetic bound for the coupled pair

For one ordered environment pair in §837 let $x,y$ be its two eigenvalues, $a=p_0\le p_1=b$, $l=L(x,y)$, $m_1=L(ax,by)$, $m_2=L(bx,ay)$ and $d=l-m_1-m_2$. In a retained basis with real nonnegative mixed projection entry put $A_1=(a\sqrt x+b\sqrt y)/(\sqrt x+\sqrt y)$, $A_2=1-A_1$, and $v_i=m_i-l A_i$. The part of the dual in §837 coming from the two off-diagonal retained entries is represented, before its common factor $1/2$, by
$$
S=\operatorname{diag}(m_1,m_2)+vv^*/d.
$$

**Proposition 838.1 (Failure of the small-population arithmetic surcharge).** There are $0<a<1/1297$ and faithful environment weights for which
$$
S\nleq C,\qquad
C=\operatorname{diag}((ax+by)/2,(bx+ay)/2)+a(x+y)I/2 .
$$
This comparison would have bounded the entire source and conditional part of the physical dual by $1/2+a$ under a shared Hermitian contraction. The exact coherent term of Theorem 837.2 still enters the physical variational problem.

*Proof.* By homogeneity use $a=1/2048$, $b=2047/2048$ and $(x,y)=(1,16)$. The density weights can be recovered by dividing both $x,y$ by $17$. We have
$$
l=\frac{15}{4\log2},\quad
m_1=\frac{32751}{2048(15\log2-j)},\quad
m_2=\frac{2031}{2048(7\log2-j)},\quad
A_1=\frac{8189}{10240},\qquad j=\log(2048/2047).
$$
For $\log z$, $z>1$, set $r=(z-1)/(z+1)$ and use the rational sum $2\sum_{k=0}^{N}r^{2k+1}/(2k+1)$ with positive error bounded above by $2r^{2N+3}/((2N+3)(1-r^2))$. This follows by integrating the geometric series. Taking $(r,N)=(1/3,8)$ for $\log 2$ and $(1/4095,2)$ for $j$ gives the following rational enclosures.
$$
5410106<10^6l<5410107,\quad
1538148<10^6m_1<1538149,\quad
204409<10^6m_2<204410 .
$$
For $w=(3/20,1)^\intercal$ these imply $w^*v<-129744/10^5$ and $d<366756/10^5$. Also $d>0$. Inserting the lower endpoints of $m_1,m_2$ and the exact rational $C$ in the quadratic expression gives
$$
w^*(S-C)w\ \,>\ \,
\frac{9\cdot1538148}{400\cdot10^6}+\frac{204409}{10^6}
+\frac{(129744/10^5)^2}{366756/10^5}
-\frac{9}{400}C_{11}-C_{22}
\ \,>\ \,
\frac1{100}.
$$
The last inequality is rational.

For the stated implication of the comparison, combine its arithmetic terms with $M_{ii}=p_i L(x,y)\le p_i(x+y)/2$. After summing both orientations, the arithmetic weights are bounded by $\operatorname{Tr}((P\otimes\tau)W^2)/2\le1/2$. The additional off-diagonal weights are bounded by $a$ because each off-diagonal block of the contraction has norm at most one and $\operatorname{Tr}\tau=1$. The counterexample is for this particular ordered-pair comparison. The exact criterion from Theorem 837.2 includes the shared contraction and the coherence cost. $\square$

## 追加锚（本行以下为增补区）

## 839. The sharp separated-angle tangent on equal environment eigenspaces

Keep $P,Q_1,\tau$ from §837 and put $\gamma=\operatorname{Tr}(P^2Q_1)/\operatorname{Tr}(PQ_1)$.

**Theorem 839.1 (Sharp separated-angle coefficient for commuting environment perturbations).** Suppose the perturbations in Theorem 837.1 commute with the unperturbed environment operator. Thus $[F,I\otimes\tau]=0$, and $H_0,H_1,K$ commute with $\tau$. Then every positive-loss tangent has limiting ordinary Petz score at most
$$
2+4\gamma.
$$
The coefficient is attained at every such retained pair by a faithful source and reference perturbation on a two-dimensional tracial environment. In that case every environment perturbation commutes with $\tau$. The upper bound also holds for regular separated-angle sequences with an exactly tracial first normalized reference conditional and a uniform spectral floor.

*Proof.* The full source and reference commute with $I\otimes\tau$. Their Petz residual commutes with it as well. A Hermitian contraction attaining its trace norm can be chosen in this commutant by using the sign of the residual. All contributing environment pairs in the dual of Theorem 837.2 therefore have $x_m=x_n=x$.

Choose phases so that $q_{01}/\eta=q_{10}/\eta=1$ and set $L_P=L(p_0,p_1)$. On one such environment pair, the off-diagonal part of the source and contrast dual, before the common factor $1/2$, is represented by
$$
x\left[L_P I+\frac{1/2-L_P}{2}\mathbf 1\mathbf 1^*\right]\le\frac{x}{2}I,
\qquad \mathbf 1=(1,1)^\intercal.
$$
The larger eigenvalue is $x/2$, with eigenvector $\mathbf 1$. The retained diagonal weights are $p_i x$. Summing shows that the source and contrast dual is at most $\operatorname{Tr}((P\otimes\tau)W^2)/2\le1/2$. For the coherent part, $T_W=\langle u|W P|v\rangle$ has operator norm at most $\|P v\|$, so its dual cost is at most $\|P v\|^2/\pi=\gamma$. The upper bound follows from the common test. For the asserted regular sequences, select the first normalized reference conditional as $\tau$ in the last paragraph of Theorem 837.1. An exactly tracial choice makes the same upper bound applicable to every bounded perturbation from that expansion.

For attainment, start with the scalar environment $\tau=1$ and allow the preconstraint tangent of Theorem 837.2. Choose $v,u$ real in the retained eigenbasis, and let $R$ be a real symmetric orthogonal matrix taking $P v/\|P v\|$ to $u$. Such a matrix is a reflection across a line or the identity. Its two off-diagonal entries coincide, so it uses only the eigendirection with eigenvalue $x/2$ above. The retained diagonal and off-diagonal dual then attain $\operatorname{Tr}(P R^2)/2=1/2$. Also $\langle u|R P|v\rangle=\|P v\|$, which attains the coherent cost $\gamma$. The realization by two opposite, equal-weight flags in Theorem 837.2 transfers this same test and cost to a physical tangent with environment $I_2/2$. The upper bound forces equality in the limiting score. $\square$

## 追加锚（本行以下为增补区）

## 840. The sharp separated-angle coefficient at bounded environment condition number and small source population

**Lemma 840.1 (Arithmetic comparison in a bounded spectral-ratio interval).** Fix a finite $R\ge1$ and put
$$
h=\tfrac12\log R,\qquad C=\cosh h,\qquad r=\tanh(h/2),\qquad
J_R=2C+8C^2(1+r)^2.
$$
If $a=p_0\in(0,1/2)$, $b=1-a$ and $L(a,b)\le 1/J_R$, then for $R^{-1}\le x/y\le R$ the exact two-entry form $S$ of §838 satisfies
$$
S\le\operatorname{diag}((ax+by)/2,(bx+ay)/2).
$$
The explicit population condition $a\le (1+\exp J_R)^{-1}$ suffices.

*Proof.* Normalize $xy=1$ and write $x=e^z$, $y=e^{-z}$. Interchanging the two indices allows $0\le z\le h$. Use $l=\sinh z/z$ with its continuous value at zero, $c=\cosh z$, $u=\tanh(z/2)$, $\delta=a-b$, $\alpha=\delta u$, $s_0=m_1+m_2$, $s_1=m_1-m_2$, and $\Lambda=L(a,b)$. In the orthonormal sum and difference basis the exact form and its arithmetic upper candidate have matrices
$$
\begin{pmatrix}l/2&l\alpha/2\\ l\alpha/2&\beta\end{pmatrix},
\qquad
\begin{pmatrix}c/2&\delta\sinh z/2\\ \delta\sinh z/2&c/2\end{pmatrix},
\qquad
\beta=\frac{s_0}{2}+\frac{(s_1-l\alpha)^2}{2(l-s_0)} .
$$
This follows from $A_1+A_2=1$ and $A_1-A_2=\alpha$. Integrating the weighted arithmetic–geometric mean bound for the two summands in $m_1+m_2$ gives $s_0\le(x+y)\Lambda\le2C\Lambda$. Direct expansion gives
$$
\beta-\tfrac12 l\alpha^2
=\frac{l[m_1(1-\alpha)^2+m_2(1+\alpha)^2]-4 m_1m_2}{2(l-s_0)} .
$$
Using $l\ge1$ and $|\alpha|\le r$ gives
$$
\beta\le\tfrac12 l\alpha^2+\varepsilon,
\qquad
\varepsilon=\frac{C\Lambda(1+r)^2}{1-2C\Lambda}.
$$
The denominator is strictly positive under the hypothesis. For $z>0$ the first diagonal entry of the arithmetic matrix minus the exact one is $(c-l)/2>0$. Its Schur complement is bounded below by
$$
F(z)-\varepsilon,\qquad
F(z)=\frac{1-2\tanh(z/2)/z}{2(\cosh z-\sinh z/z)} .
$$
Indeed the Schur complement is at least
$c/2-l\delta^2 u^2/2-\delta^2(\sinh z-lu)^2/[2(c-l)]-\varepsilon$.
Replacing $\delta^2$ by one decreases this expression. Its resulting value follows from the rank-one determinant with vector $(\sqrt y,\sqrt x)^\intercal/(\sqrt x+\sqrt y)$ and diagonal arithmetic weights $(y/2,x/2)$, or from $\sinh z\,u=c-1$.

For $z>0$, $F(z)\ge1/(8\cosh z)\ge1/(8C)$. The first inequality is equivalent to $3z+\tanh z\ge8\tanh(z/2)$. With $u=\tanh(z/2)$, use $z=2\operatorname{artanh}u\ge2u+2u^3/3$ and $\tanh z=2u/(1+u^2)$. The definition of $J_R$ and $\Lambda\le1/J_R$ give $\varepsilon\le1/(8C)$, which proves the Schur complement nonnegative. At $z=0$ the exact matrix has eigenvalues $1/2,\Lambda$, while the arithmetic matrix is $I/2$. Finally $\Lambda=(b-a)/\log(b/a)\le 1/\log(b/a)$ proves the population condition. $\square$

**Theorem 840.2 (Sharp finite-environment tangent coefficient in this regime).** Keep the fixed retained data of §837, ordered so that $p_0=\lambda_{\min}(P)$. Under $L(p_0,1-p_0)\le 1/J_R$ and $\lambda_{\max}(\tau)/\lambda_{\min}(\tau)\le R$, every positive-loss tangent of Theorem 837.1 has limiting score at most
$$
2+4\gamma\le 6-4p_0,\qquad \gamma=\operatorname{Tr}(P^2Q_1)/\operatorname{Tr}(PQ_1).
$$
The first coefficient is sharp for every such retained pair and every $R\ge1$. No commutation condition is imposed on the tangent matrices.

*Proof.* Choose phases with $(Q_1)_{01}/\eta=1$ and apply Lemma 840.1 to each ordered environment pair in the dual of §837. The retained diagonal parts obey $M_{ii}=p_i L(x,y)\le p_i(x+y)/2$, so the resulting bound on the source and contrast portion is $\operatorname{Tr}((P\otimes\tau)W^2)/2\le1/2$ after summing the ordered pairs with $W=W^*$. The coherence cost is at most $\gamma$ by the same operator norm bound as in Theorem 839.1. Also $\gamma\le\max_i p_i=1-p_0$. Theorem 839.1 attains $2+4\gamma$ with a binary tracial environment, which has condition number one. $\square$

## 追加锚（本行以下为增补区）

## 841. A nonlinear Petz limit with growing environment dimension

Use the partial-trace setup of §837 with reference marginal eigenvalues $(1-q,q)$ and physical blocks $B_{jk}$ in the retained reference basis. Let $d_E$ be the environment dimension. Put $t=\sqrt{\Delta}$ and $h=\sqrt{q/(1-q)}$.

**Theorem 841.1 (Uniform expansion when $d_E\Delta\to0$).** Consider any sequence with $q\to0$, $0<\Delta\to0$, the smaller source eigenvalue in a compact subset of $(0,1/2)$, and $|(Q_1)_{01}|$ uniformly bounded below in a source eigenbasis. Suppose that $B_{00}/(1-q)$ has condition number at most $R<\infty$ and that $d_E\Delta\to0$. Then with $\rho=\sqrt{d_E\Delta}$ one can use the quadratic energy and first-order residual from §837 in normalized trace, with errors
$$
O\big((\rho+h(1+|\log h|))\Delta\big)
\quad\text{in entropy loss},\qquad
O\big((\rho+h)\sqrt\Delta\big)
\quad\text{in trace error of the residual}.
$$
The energy and first-order residual are evaluated directly on the rescaled perturbations. The constants are uniform in $d_E$ under the stated retained and condition-number bounds. If the source population condition of §840 holds with this $R$ eventually, the full ordinary Petz score therefore satisfies
$$
\frac{e^2}{\Delta}\le 2+4\frac{\operatorname{Tr}(P^2Q_1)}{\operatorname{Tr}(PQ_1)}+o(1).
$$

*Proof.* In this proof take all Schatten norms and traces normalized by the denominator $d_E$, including on the joint space. They obey the usual ideal and Hölder inequalities, in particular $\|UV\|_1\le\|U\|_2\|V\|_2$. Rescale the joint matrices by $d_E$, writing $A'=d_E A$, $B'=d_E B$. The physical entropy loss and trace error are the corresponding normalized quantities for these matrices. The common logarithmic shift cancels in the difference of logarithms. Put $S=d_E B_{00}/(1-q)$. Then $\operatorname{spec}(S)\subset[1/R,R]$ by normalization and the condition-number bound.

By Proposition 832.1 there is a common positive environment root for the source and normalized reference root, with original Hilbert–Schmidt errors $O(t)$. After rescaling, the two roots $\sqrt{A'}$ and $V=Q^{-1/2}\sqrt{B'}$ are within $O(t)$ of $\sqrt P\otimes\sqrt{S_*}$ and $I\otimes\sqrt{S_*}$ in normalized $2$-norm, where $S_*$ is the rescaled common environment state. Their operator norm errors are $O(\rho)$ because $\|D\|_\infty\le\sqrt{d_E}\|D\|_2$. The block $V_{00}$ has operator norm at most $\sqrt R$ because $(VV^*)_{00}=S$. Thus $\sqrt{S_*}$ and both rescaled roots have uniformly bounded operator norms. Multiplying each root difference by the bounded factors gives $S-S_*=O_2(t)\cap O_\infty(\rho)$, and perturbations
$$
A'=P\otimes S+F,\qquad
B'/(1-q)=
\begin{pmatrix}
S+H_0&hK^*\\ hK&h^2(S+H_1)
\end{pmatrix},
$$
where $F,H_0,H_1,K$ are $O_2(t)\cap O_\infty(\rho)$. Indeed the normalized reference matrix is $VV^*$ and the joint source is $(\sqrt{A'})^2$. The choice of $S$ makes $H_0=0$, and the formulas below allow a perturbation $H_0$ of the same size. The trace constraints of §837 hold exactly.

For the separated block logarithm, write $L_0=S+H_0$, $L_1=S+H_1$. The high block is the graph of $hG$ with
$$
G=(K+h^2 L_1G-h^2G K^*G)L_0^{-1}.
$$
On the operator ball of radius $C\rho$ the displayed map is a contraction for all sufficiently small $h,\rho$, with $C$ fixed by the spectral bounds for $S$. The ideal inequalities applied to the equation give $G=O_\infty(\rho)\cap O_2(t)$. Let $G_1$ solve $G_1S-h^2 S G_1=K$. The inverse in this Sylvester equation is right multiplication by $S^{-1}$ followed by a Neumann series for $h^2 S(\cdot)S^{-1}$. It is bounded in each of the three norms. The difference equation has right-hand side $h^2 H_1G-GH_0-h^2GK^*G$, so
$$
G-G_1=O_1(t^2),\qquad G-KS^{-1}=O_2((h^2+\rho)t) .
$$
The second estimate also follows directly from the graph equation.

Let $N_0=(I+h^2G^*G)^{-1/2}$ and $N_1=(I+h^2 GG^*)^{-1/2}$. The two graph isometries are $(I,hG)^\intercal N_0$ and $(-hG^*,I)^\intercal N_1$. The compressed matrices of $B'/(1-q)$ are $D_0,h^2 D_1$. Conjugating with these columns gives
$$
D_0=L_0+O_1(h^2t^2),\qquad
D_1=L_1-KS^{-1}K^*+O_1((h^2+\rho)t^2).
$$
For the latter formula use
$D_1=N_1[L_1-GK^*-KG^*+G L_0G^*]N_1$ and the preceding estimate for $G-KS^{-1}$. The same products give $D_0-L_0=O_2(h^2\rho t)$, $D_1-L_1=O_2(\rho t)$, and operator differences $O(h^2\rho^2)$ and $O(\rho^2)$ respectively. One uses $N_j-I=O_1(h^2t^2)\cap O_2(h^2\rho t)\cap O_\infty(h^2\rho^2)$, which follows by applying the scalar inverse square-root function to the positive Gram perturbations. Thus both compressed matrices have uniform rescaled spectral floors.

On bounded positive spectra with a fixed floor, the resolvent formulas for $\log$ and $\sqrt{\cdot}$ bound their first divided differences in each of the three norms. Their second-order remainders are bounded in $1$-norm by a constant times the squared $2$-norm of the perturbation, and in $2$-norm by a constant times the product of its operator and $2$-norms. These assertions follow by two insertions of the perturbation between bounded resolvents, with Hölder and integrable scalar weights. Applying the square root in the compressed blocks and conjugating back, then multiplying rows by the normalized inverse marginal square roots, gives
$$
V=I\otimes\sqrt S+
\sum_j Q_j\otimes D\sqrt S[H_j]+|v\rangle\langle u|\otimes KS^{-1/2}
+O_2((h+\rho)t).
$$
For example, the lower-left leading term is $G\sqrt{D_0}$ after dividing the lower row by $h$. The lower compression gives an additional $O_2(ht)$ there, and the upper-right term is $O_2(ht)$. Products of the $O_2(t)$ root errors have $1$-norm $O(t^2)$, proving the residual estimate.

For the logarithm, use $A_j=N_j\log D_jN_j$ and suppress the common scalar $\log(1-q)$. The lower-left block after graph conjugation is exactly
$$
hG A_0-hN_1(2\log h+\log D_1)N_1G .
$$
Its linear term is $hG_1\log S-h(2\log h+\log S)G_1$. The remainder is $O_1(h(1+|\log h|)t^2)$, since every difference either uses $G-G_1=O_1(t^2)$ or pairs two $O_2(t)$ perturbations with bounded coefficients. The total block is $O_2(h(1+|\log h|)t)$. In the environment eigenbasis, the diagonal entries of $G_1$ satisfy $(G_1)_{mm}=K_{mm}/((1-h^2)S_{mm})$. Hence the trace of the linear off-diagonal log block paired with $S$ vanishes by $\operatorname{Tr}K=0$. Pairing the full block with $F$ costs $O(h(1+|\log h|)t^2)$. The upper log diagonal differs from $\log L_0$ by $O_1(h^2(1+|\log h|)t^2)$. The lower log diagonal differs from $2\log h+\log L_1$ by
$$
-D\log_S[K S^{-1}K^*]+O_1((h^2(1+|\log h|)+\rho)t^2).
$$
Indeed the rotations contribute $O_1(h^2(1+|\log h|)t^2)$ and the divided-difference bound compares $\log D_1$ to $\log L_1$. Replacing the derivative at $L_1$ with that at $S$ costs $O_1(\rho t^2)$ by one resolvent insertion of $H_1$. Pairing with $P\otimes S$ yields $\pi\operatorname{Tr}(K S^{-1}K^*)$ in the entropy loss by normalized trace, and pairing with $F$ costs $O(\rho t^2)$.

For the pinched part, expand the normalized trace of $A'\log A'$ and the products of the diagonal source blocks with $\log L_j$. The first-order terms vanish as in §837. A third-order term paired with the bounded base uses two perturbations in normalized $2$-norm and the remaining one in operator norm, hence is $O(\rho t^2)$. This follows by three resolvent insertions for the logarithm and by the Hessian formula for the trace entropy. The second-order terms are thus precisely the three pinched terms of §837. Adding the coherent term gives the asserted entropy estimate.

Finally the quadratic energy is $\Delta(1+o(1))$. The comparison of §840 is homogeneous in each environment pair of weights and unchanged by the normalized trace and common rescaling. It bounds the first-order residual against that energy for arbitrary dimensions. The trace remainder is $o(\sqrt\Delta)$, completing the proof. $\square$

## 追加锚（本行以下为增补区）

## 842. Eliminating the dimension condition at bounded environment conditioning

For a positive retained marginal $Q$ and a positive joint matrix $G$, define the normalized square root
$$
\mathcal N_Q(G)=Q^{-1/2}\sqrt{Q^{1/2}G Q^{1/2}} .
$$

**Lemma 842.1 (Uniform Schatten continuity of the normalized square root).** Fix $0<m<M<\infty$. Suppose $Q$ is a qubit density with eigenvalues $1-q,q$. For matrices $mI\le G,\widetilde G\le MI$ on any common environment there is a constant depending only on $m,M$ such that, for all sufficiently small $q>0$,
$$
\|\mathcal N_Q(G)-\mathcal N_Q(\widetilde G)\|_1
\le C\|G-\widetilde G\|_1 .
$$
The same inequality holds in normalized trace norm, uniformly in dimension.

*Proof.* Work in the basis of $Q$ and write $G=\bigl(\begin{smallmatrix}L_0&K^*\\K&L_1\end{smallmatrix}\bigr)$, $h=\sqrt{q/(1-q)}$. The positive matrix inside the square root, divided by $1-q$, has blocks $L_0,hK^*,hK,h^2L_1$. The graph operator $J$ solves
$$
J=(K+h^2 L_1 J-h^2J K^*J)L_0^{-1}.
$$
On an operator ball of fixed radius the map is a contraction with constant at most $1/2$ for small $h$, uniformly over these $G$. Differences of graph solutions obey the same contraction estimate in $1$-norm after the changes in the coefficients are separated. Each such coefficient change is bounded by $C\|G-\widetilde G\|_1$, including the inverse of $L_0$ by the resolvent identity. Thus $J$ is uniformly trace-Lipschitz.

Set $N_0=(I+h^2J^*J)^{-1/2}$, $N_1=(I+h^2 JJ^*)^{-1/2}$ and denote the two graph compressions by $D_0,h^2D_1$. They are uniformly trace-Lipschitz as functions of $G$ before the extra factor $h^2$, by their product formulas from §841. Since $J=K L_0^{-1}+O_\infty(h^2)$, $D_0=L_0+O_\infty(h^2)$ and $D_1=L_1-KL_0^{-1}K^*+O_\infty(h^2)$. The Schur complement is at least $mI$ by minimizing the quadratic form of $G$ in the upper variable. Therefore both $D_j$ have a fixed positive floor.

Put $Y_j=N_j\sqrt{D_j}N_j$. Graph conjugation of the square root and row normalization give the exact block formula
$$
\mathcal N_Q(G)=
\begin{pmatrix}
Y_0+h^3J^*Y_1J & hY_0J^*-h^2J^*Y_1\\
JY_0-hY_1J & h JY_0J^*+Y_1
\end{pmatrix}.
$$
All matrix factors are bounded in operator norm and uniformly trace-Lipschitz. For the square roots and inverse square roots this follows by the resolvent formula on their fixed spectral domains. Coefficients in the formula are uniformly bounded, so the norm estimate follows from the ideal inequality. Dividing each trace norm by the same dimension factor preserves the result. $\square$

**Theorem 842.2 (Full ordinary Petz bound at bounded reference condition number).** Keep the separated-angle hypotheses of Theorem 841.1 on the small reference eigenvalue, positive loss, source spectral gap and floor, and retained angle. Suppose $\operatorname{cond}(B_{00}/(1-q))\le R$. There is no restriction on the growth of the finite environment dimensions. If the source population condition of §840 holds eventually for this $R$, then
$$
\frac{e^2}{\Delta}\le 2+4\frac{\operatorname{Tr}(P^2Q_1)}{\operatorname{Tr}(PQ_1)}+o(1).
$$

*Proof.* Work first in the trace normalized by $d=d_E$. Put $t=\sqrt\Delta$, $S=d B_{00}/(1-q)$, $X=\sqrt{d A}$ and $V=Q^{-1/2}\sqrt{d B}$. By §832 the two roots are within $O(t)$ in normalized $2$-norm of $\sqrt P\otimes\sqrt{S_*}$ and $I\otimes\sqrt{S_*}$ for the same rescaled environment state $S_*$. The block $V_{00}$ is positive and $S=V_{00}^2+V_{01}V_{01}^*$. The Powers–Størmer inequality gives $\|\sqrt S-V_{00}\|_2^2\le\|S-V_{00}^2\|_1=\|V_{01}\|_2^2=O(t^2)$. Thus write
$$
X=\sqrt P\otimes\sqrt S+E_X,\qquad
V=I\otimes\sqrt S+E_V,qquad
\|E_X\|_2+\|E_V\|_2=O(t).
$$
The two product roots have uniform operator bounds and $S$ has spectrum in $[1/R,R]$.

Choose $\delta=t^{1/3}$. Take an environment projection $b$ spanning the left singular directions above $\delta$ of each of the four environment blocks of each defect $E_X,E_V$. Let $g=I-b$, $d_g=\operatorname{rank}g$, and $\beta=\operatorname{rank}b/d=O(t^2/\delta^2)=O(t^{4/3})$. This follows by counting singular values with the normalized Hilbert–Schmidt bounds. All good rows of the defects, and in particular their good-by-good blocks, have operator norm $O(\delta)$.

Apply to both states the environment channel
$$
D\longmapsto gDg+\operatorname{Tr}(bD)I_g/d_g ,
$$
with output the good subspace. It is completely positive and trace preserving, and therefore preserves both retained marginals exactly. Denote the resulting states and loss by $A_c,B_c,\Delta_c$, so $0\le\Delta_c\le\Delta$ by data processing. Write $a_b$ and $b_b$ for the retained partial traces of $bX^2b/d$ and $bVV^*b/d$. These matrices are positive with traces $O(\beta+t^2)$, by the two root decompositions. In the original $d$ scaling, the source added by the channel is $(d/d_g)a_b\otimes I_g$ and the normalized reference matrix added is $(d/d_g)b_b\otimes I_g$. Their operator and normalized $2$-norms are $O(\beta+t^2)$. The first normalized reference diagonal becomes $S_c=gSg$ plus a nonnegative scalar multiple of $I_g$, so its condition number is at most $R$. This also gives a uniform floor and upper bound in the $d$ scaling.

The compressed source and normalized reference matrix have perturbations around $P\otimes S_c$ and $I\otimes S_c$ with operator norm $O(\delta)$ and normalized $2$-norm $O(t)$. To see this, write the compressed quadratic products using the good rows of $X$ and $V$. The products of the bounded base and defect rows have the required estimates, and products of two defect rows are bounded by $O(\delta)$ times the $2$-norm of a defect row. Add the two scalar-environment terms and account for $S_c-gSg=O(\beta+t^2)$. The exact trace conditions in §837 hold with this chart since the marginals were preserved. The proof of Theorem 841.1 from the graph equation onward uses only these operator and normalized $2$ bounds on perturbations and the rescaled base floors. In particular, using $O(\delta)$ in place of $O(\rho)$ and keeping $t=\sqrt\Delta$ from the original pair, it gives
$$
\Delta_c=\mathcal E_c+o(t^2),\qquad
A_c-\mathcal R_{B_c}(P)=\mathcal T_c+o_1(t)
$$
in physical units. The Taylor estimates still hold if $\Delta_c$ is smaller than $\Delta$. The normalized trace is still divided by $d$ and is the physical trace after scaling, and $\operatorname{Tr}(S_c)/d=1$. Applying the comparison of §840 in this chart gives
$\|\mathcal T_c\|_1^2\le(2+4\gamma)\mathcal E_c$ for the physical trace norm and $\gamma=\operatorname{Tr}(P^2Q_1)/\operatorname{Tr}(PQ_1)$. Hence $e_c^2\le(2+4\gamma)\Delta+o(t^2)$, including when $\mathcal E_c=0$.

It remains to verify that the channel changes the actual recovery trace error by $o(t)$. For $X^2$ and $V^*P V$ the difference from their retained good-by-good blocks has normalized $1$-norm $O(\beta+t\sqrt\beta+t^2)$. In the product-root contribution this uses the rank and bounded operator norm of the blocks touching $b$. For a linear defect term use its $O(t)$ normalized $2$-norm and the rank bound in each block touching $b$. The remaining quadratic terms have $1$-norm $O(t^2)$ by Hölder. This proves trace proximity of $A$ and the embedded $A_c$ after also adding the trace sent back to $g$.

For the recovered output, the good block of the original product is $V_{gg}^*P V_{gg}+V_{bg}^*P V_{bg}$. The second term has $1$-norm $O(\beta+t^2)$ from the base and defect decompositions. The compressed normalized reference matrix is
$$
G_c=V_{gg}V_{gg}^*+V_{gb}V_{gb}^*+(d/d_g)b_b\otimes I_g.
$$
The last two terms have $1$-norm $O(\beta+t^2)$. The matrix $G_v=V_{gg}V_{gg}^*$ has a fixed floor and upper bound because $V_{gg}$ is within $O(\delta)$ in operator norm of $I\otimes(g\sqrt Sg)$. The matrix $G_c$ has the same floor and a uniform upper bound, using the operator estimate on the good rows of $V$. The product $Q^{1/2}V_{gg}$ is positive, so $\mathcal N_Q(G_v)=V_{gg}$. Lemma 842.1 gives $\|\mathcal N_Q(G_c)-V_{gg}\|_1=O(\beta+t^2)$, and the two normalized roots have bounded operator norms. Their recovery products therefore differ by $O(\beta+t^2)$ in $1$-norm. All estimates are in the normalized norm of the rescaled matrices, which equals the physical norm after undoing the scaling.

Together these estimates give $|e-e_c|=o(t)$ since $\beta=O(t^{4/3})$. Combining with the compressed bound proves the assertion. $\square$

## 追加锚（本行以下为增补区）

## 843. Spectral-window reduction and cross-window coherence

Let $A,B$ be joint states with retained qubit marginals $P,Q$. Write $Q=(1-q)Q_0+qQ_1$, $0<q<1/2$, and let $\tau=B_{00}/(1-q)$ be the first normalized reference block in a basis for $Q$. Put
$$
t=\sqrt{\Delta},\qquad X=\sqrt{A},\qquad V=Q^{-1/2}\sqrt B,\qquad
\mathcal R=A-V^*PV,\qquad e=\|\mathcal R\|_1 .
$$
Retained operators act by tensoring with the environment identity. Environment projections also denote their joint lifts. Norms and traces are ordinary unless an explicitly normalized norm is used after a rescaling.

**Theorem 843.1 (Exact leading spectral-window criterion).** Keep the separated-angle hypotheses of §842 on $P,Q,\Delta$ and let $q,t\to0$ with $t>0$. Suppose the spectral projection $g$ of $\tau$ onto $[a,Ra]$ satisfies $\epsilon=\operatorname{Tr}((I-g)\tau)\to0$ for some $a>0$ along each pair and some common $1\le R<\infty$. There is an environment CPTP channel with output supported on a subprojection of $g$ that preserves both marginals, gives $\Delta_c\le\Delta$, and satisfies
$$
\operatorname{cond}(\tau_c)\le R,\qquad
e_c=\|g\mathcal Rg\|_1+o(t).
$$
For this channel, $e_c=e+o(t)$ if and only if $\|g\mathcal R(I-g)\|_1=o(t)$. Consequently, under the latter condition and the source threshold of §840 for $R$,
$$
\frac{e^2}{\Delta}\le 2+4\frac{\operatorname{Tr}(P^2Q_1)}{\operatorname{Tr}(PQ_1)}+o(1).
$$

*Proof.* By Proposition 832.1 the two roots are within $O(t)$ in Hilbert–Schmidt norm of $\sqrt P\otimes Z_*$ and $I\otimes Z_*$ for a common positive environment root $Z_*$. Write $Z=\sqrt\tau$. The block $V_{00}$ is positive and $\tau=V_{00}^2+V_{01}V_{01}^*$, since $VV^*=Q^{-1/2}B Q^{-1/2}$. The Powers–Størmer bound gives $\|Z-V_{00}\|_2\le\|V_{01}\|_2=O(t)$, so
$$
X=\sqrt P\otimes Z+E,\qquad V=I\otimes Z+U,\qquad \|E\|_2+\|U\|_2=O(t).
$$
In particular $\|\mathcal R\|_1=O(t)$ by the quadratic expansions and cancellation of their common product part. Since $Z$ commutes with $g$, the tail diagonal of this residual satisfies
$$
\|(I-g)\mathcal R(I-g)\|_1=O(t\sqrt{\epsilon}+t^2)=o(t).
$$

Let $d_g=\operatorname{rank}g$. The window and its mass imply
$d_g a\ge(1-\epsilon)/R$ and $d_g Ra\le R$. Put $\delta=t^{1/3}$. Inside $g$, let $k$ span the left singular directions above $\delta$ in each of the four environment blocks of $\sqrt{d_g}\,gU$. This includes the full domain of each block. Its rank fraction $\beta=\operatorname{rank}(k)/d_g$ is $O(t^2/\delta^2)=o(1)$. Set $h=g-k$ and $b=I-h$. The good rows of $\sqrt{d_g}\,U$ relative to $h$ have operator norm $O(\delta)$. Also the mass lost from the window is $\operatorname{Tr}(k\tau)\le R\beta$. In the window the operator norm of $Z$ is $O(d_g^{-1/2})$, so the linear terms of $g\mathcal R g$ touching $k$ have trace norm $O(t\sqrt\beta)$ by the rank bound and their Hilbert–Schmidt norm $O(t/\sqrt{d_g})$. The quadratic terms cost $O(t^2)$. Thus
$$
\|g\mathcal Rg-h\mathcal Rh\|_1=O(t\sqrt\beta+t^2)=o(t).
$$

Write $\tau_h=h\tau h$ on the good subspace and $\mu=\operatorname{Tr}(b\tau)=\epsilon+O(\beta)=o(1)$. Use the environment channel
$$
D\longmapsto hDh+\operatorname{Tr}(bD)\,\frac{\tau_h}{1-\mu}.
$$
This map is completely positive and trace preserving. It gives $\tau_c=\tau_h/(1-\mu)$, with condition number at most $R$ by compression of the window. Both qubit marginals are preserved exactly, so data processing gives $0\le\Delta_c\le\Delta$.

Let $a_b=\operatorname{Tr}_E(bA b)$ and $b_b=\operatorname{Tr}_E(bVV^* b)$ be the two discarded retained matrices, the second in normalized reference coordinates. Expanding their roots against the common bounded-mass products gives
$$
\|a_b-\mu P\|_1+\|b_b-\mu I\|_1=O(t\sqrt\mu+t^2)=o(t).
$$
Indeed, the two compressed base rows have Hilbert–Schmidt norms bounded by $\sqrt\mu$ and $\sqrt{2\mu}$ respectively. Partial trace is trace-norm contractive on the Hermitian errors. Also $\|hAh-P\otimes\tau_h\|_1=O(t)$. Consequently $(1-\mu)A_c=hAh+o_1(t)$, where $o_1$ denotes an error in trace norm on the good subspace.

In reference coordinates, set $G_v=V_{hh}V_{hh}^*$, so the compressed reference matrix is
$$
G_c=G_v+V_{hb}V_{hb}^*+b_b\otimes\frac{\tau_h}{1-\mu}.
$$
The base part of $V_{hb}$ has no columns outside $g$ and the part with columns in $k$ has squared Hilbert–Schmidt norm $O(\beta)$ by the window bounds. Therefore $\|V_{hb}\|_2^2=O(\beta+t^2)$. The same bound holds for $\|V_{bh}\|_2^2$. Moreover
$$
\|G_v-I\otimes\tau_h\|_1=O(t+\beta)
$$
because the compressed product root has square $I\otimes (hZh)^2$, with difference from $I\otimes\tau_h$ given by the positive product through $k$. Using the estimate for $b_b-\mu I$ now gives
$$
\left\|G_c-\frac{G_v}{1-\mu}\right\|_1
=O(\beta+t^2+t\sqrt\mu+\mu(t+\beta))=o(t).
$$
Here $\beta=O(t^{4/3})$ is essential for the reference-root comparison. The eigenvalues of $d_g G_v$ stay between fixed positive constants, since $\sqrt{d_g}\,V_{hh}$ is within $O(\delta)$ in operator norm of $I\otimes \sqrt{d_g}\,hZh$ and the latter has uniformly positive spectrum. The same uniform spectral interval, enlarged by fixed constants, covers $d_g G_c$ and $d_g G_v/(1-\mu)$. The lower bound for $G_c$ follows from positivity of the added terms. The upper bound follows from the good-row bounds for $U$, the bounded scaled window rows of $Z$, and $\|b_b\|_\infty=O(\mu+t\sqrt\mu+t^2)$.

The identity $\mathcal N_Q(G_v)=V_{hh}$ follows from positivity of $Q^{1/2}V_{hh}$, with $\mathcal N_Q$ as in Lemma 842.1. Apply that lemma to the two rescaled matrices $d_g G_c,d_g G_v/(1-\mu)$. Their normalized roots have uniformly bounded operator norms in the rescaling, so the corresponding recovery products have normalized trace difference $o(t)$. Undoing the scale gives
$$
(1-\mu)\mathcal R_{B_c}(P)=V_{hh}^*P V_{hh}+o_1(t)
=h(V^*PV)h+o_1(t),
$$
where the last step uses $\|V_{bh}\|_2^2=O(\beta+t^2)$. Combine the source and recovery estimates to get $(1-\mu)e_c=\|h\mathcal Rh\|_1+o(t)=\|g\mathcal Rg\|_1+o(t)$. Since the latter norm is $O(t)$ and $\mu=o(1)$, this gives the claimed equality.

For the criterion, write $H=g\mathcal Rg$ and $J=g\mathcal R(I-g)$. If $\|J\|_1=o(t)$, the bound for the tail diagonal gives $e=\|H\|_1+o(t)$. Conversely, for $0\le\lambda\le1$, the test with good diagonal $(1-\lambda^2)\operatorname{sign}H$, bad diagonal zero, and upper off-diagonal $\lambda$ times a polar partial isometry for $J$, has operator norm at most one. Indeed its absolute quadratic form is bounded by that of the scalar matrix with entries $1-\lambda^2,\lambda,\lambda,0$, whose largest eigenvalue is one. Hence
$$
e\ge (1-\lambda^2)\|H\|_1+2\lambda\|J\|_1.
$$
Taking $\lambda=1$ gives $2\|J\|_1\le e$. If $e>0$, taking $\lambda=\|J\|_1/e$ and using $\|H\|_1\le e$ gives $\|J\|_1^2\le e(e-\|H\|_1)$. The inequality also holds when $e=0$. Since $e=O(t)$, this proves the converse. Finally apply Theorem 842.2 to the compressed pairs with positive $\Delta_c$, using the same retained data and $\Delta_c\le\Delta$. If $\Delta_c=0$, the equality case of data processing gives $e_c=0$. The trace comparison proves the last inequality in both cases. $\square$

**Proposition 843.2 (Vanishing spectral mass with leading cross-window error).** Fix a faithful qubit marginal $P$ at a separated angle to orthonormal retained vectors $u,v$. Let $\pi=\langle v,Pv\rangle$ and $\gamma=\langle v,P^2v\rangle/\pi$. There are faithful joint states on a two-dimensional environment with $P,Q$ as in Theorem 843.1, a one-eigenvalue window of $\tau$ of mass $1-r$, and $\Delta\to0$, for which
$$
\frac{e^2}{\Delta}\longrightarrow4\gamma .
$$
The tail mass $r$ can tend to zero faster than any prescribed power of $\Delta$. Every environment channel that annihilates the cross-window matrix unit sends the pair to product states with a shared environment factor and gives zero recovery error.

*Proof.* Take $Q=(1-q)|u\rangle\langle u|+q|v\rangle\langle v|$ and orthonormal environment vectors $g_0,b_0$. Put $\tau=\operatorname{diag}(1-r,r)$ in that order, $A=P\otimes\tau$, and $B=Q\otimes\tau$ plus the entry $s\sqrt{(1-q)qr(1-r)}$ between $u\otimes b_0$ and $v\otimes g_0$, with its adjoint. Here $0<s,r<1$, and the trace and the retained marginals remain exact since the perturbation is across distinct environment vectors. Positivity follows from the determinant of the perturbed two-by-two block.

Put $z=q(1-r)/((1-q)r)$ and take $s,r,z\to0$. After dividing the perturbed block by $(1-q)r$ it has matrix
$$
C=\begin{pmatrix}1&s\sqrt z\\s\sqrt z&z\end{pmatrix}.
$$
The larger eigenvalue is $1+O(s^2z)$, the smaller is $z(1-s^2)$ divided by the larger, and the squared angle of the corresponding rotation from the coordinate basis is $O(s^2 z)$. These follow from the characteristic polynomial and the formula for the spectral projection of a two-by-two Hermitian matrix. Thus relative to $\operatorname{diag}(0,\log z)$, the two diagonal corrections to the logarithm are $O(s^2 z(1+|\log z|))$ and $\log(1-s^2)+O(s^2 z(1+|\log z|))$. The off-diagonal correction has zero pairing with $A$ because the perturbed block joins distinct environment coordinates. Since the product pair has zero loss, $\Delta/s^2\to\pi$.

The positive square root of $C$ is $(C+\sqrt{\det C}\,I)/\sqrt{\operatorname{Tr} C+2\sqrt{\det C}}$. Its first and second diagonal entries, after dividing the corresponding rows of $\sqrt B$ by the marginal square roots, differ from the product diagonals $\sqrt{r}$ and $\sqrt{1-r}$ by $O(s^2)$. This follows directly by comparing the formula at $s$ and at zero, using $\sqrt{1-s^2}=1+O(s^2)$. The row $v\otimes g_0$, column $u\otimes b_0$ entry of $V$ equals
$$
\frac{s\sqrt{1-r}}{\sqrt{1+z+2\sqrt{z(1-s^2)}}}=s+o(s).
$$
The transposed entry has the extra factor $\sqrt{q/(1-q)}$ and is $o(s)$. It follows that $V^*PV-A$ equals $s$ times
$$
P|v\rangle\langle u|\otimes|g_0\rangle\langle b_0|
+|u\rangle\langle v|P\otimes|b_0\rangle\langle g_0|
$$
up to $o(s)$ in trace norm. The displayed matrix has trace norm $2\|Pv\|$ by its two off-diagonal environment blocks. This gives the limit $4\gamma$. For example, take $r=\exp(-1/s^2)$ and $q=r^2s^2$. Then $r=o(\Delta^N)$ for every fixed $N>0$. An environment channel annihilating $|g_0\rangle\langle b_0|$ removes precisely the only nonproduct entries of $B$. The two output states are $P\otimes\Phi(\tau)$ and $Q\otimes\Phi(\tau)$, so ordinary recovery is exact. $\square$

## 追加锚（本行以下为增补区）

## 844. The exact tangent bound on separated environment spectral windows

Use the two-entry matrix $S$ of §838 with smaller source eigenvalue $a$, larger eigenvalue $b=1-a$, and write $D=\log(b/a)>0$.

**Lemma 844.1 (Arithmetic domination at extreme spectral ratios).** Suppose $0<a\le1/1297$. The exact pair satisfies
$$
S\le\operatorname{diag}((ax+by)/2,(bx+ay)/2)
\qquad\text{if}\qquad
|\log(x/y)|\ge 2D .
$$

*Proof.* By homogeneity and interchange of the two entries take $x=1$ and $y=e^{-\lambda}$ with $\lambda\ge2D$. Let $l=L(1,y)$, $m_1=L(a,by)$, $m_2=L(b,ay)$ and $d=l-m_1-m_2$. The exact expressions are
$$
l=\frac{1-y}{\lambda},\qquad
m_1=\frac{a-by}{\lambda-D},\qquad
m_2=\frac{b-ay}{\lambda+D},\qquad
d=\frac{D[(b-a)(1+y)\lambda-(1-y)D]}{\lambda(\lambda^2-D^2)} .
$$
In this parameter range $D>7$, $b-a>19/20$, and
$d\ge (9/20)D/\lambda^2$. The diagonal terms satisfy $m_1\le2a/\lambda$, $m_2\le b/\lambda$.

For the rank-one term $vv^*/d$ of §838 use $A_1=a+(b-a)\sqrt{y}/(1+\sqrt{y})$, $A_2=1-A_1$ and $v_i=m_i-lA_i$. Subtracting $a l$ and $b l$ from the two means gives
$$
m_1-a l=\frac{(a-b)y\lambda+aD(1-y)}{\lambda(\lambda-D)},\qquad
m_2-b l=\frac{(b-a)y\lambda-bD(1-y)}{\lambda(\lambda+D)} .
$$
The functions $\lambda e^{-\lambda}$ and $\lambda e^{-\lambda/2}$ decrease for $\lambda\ge2D$. Thus $\lambda y\le2D(a/b)^2$ and $\lambda\sqrt y\le2D a/b$. Applying these bounds and $l\le1/\lambda$ gives
$$
|v_1|\le D(2a+4(a/b)^2+2a/b)/\lambda^2\le5 a D/\lambda^2,\qquad
|v_2|\le D(b+2(a/b)^2+2a/b)/\lambda^2\le2 b D/\lambda^2 .
$$
The last inequalities use $a\le1/1297$. Relative to the positive diagonal $J=\operatorname{diag}(a,b)$, the norm of the source matrix is therefore bounded by
$$
\|J^{-1/2} S J^{-1/2}\|_\infty
\le\frac2\lambda+\frac{20(25a+4b)}9\frac{D}{\lambda^2}
\le\frac{1+(5/9)(25a+4b)}{D}<\frac12 .
$$
The last inequality follows from $25a+4b=4+21a$ and $D>7$. Since the required arithmetic matrix is at least $J/2$, the claim follows. $\square$

**Theorem 844.2 (Sharp tangent coefficient for a union of separated spectral windows).** Fix the retained data of §837 with $a\le1/1297$. Suppose there is a finite $R\ge1$ such that $L(a,b)\le1/J_R$ as in §840. Assume the environment spectrum is contained in a finite union of intervals $[u_j,Ru_j]$ with $u_j>0$, ordered so that $u_{j+1}/(Ru_j)\ge(b/a)^2$. Then every positive-loss tangent of §837 has limiting score at most
$$
2+4\gamma,\qquad
\gamma=\operatorname{Tr}(P^2Q_1)/\operatorname{Tr}(PQ_1).
$$
The bound is independent of the number of windows or their total condition number. The coefficient is attained with two equal-weight flags for every prescribed faithful environment spectrum satisfying the window hypothesis, after doubling that spectrum and dividing the eigenvalues by two.

*Proof.* Within a window the pair ratios are at most $R$, so Lemma 840.1 gives the arithmetic bound. Across windows the larger eigenvalue divided by the smaller is at least $(b/a)^2$, so Lemma 844.1 gives the same bound. In the exact dual of §837 the retained diagonal coefficients already satisfy the arithmetic bound. Summing ordered environment pairs gives source and contrast cost at most $1/2$ for every common Hermitian contraction. The coherent cost is at most $\gamma$, as in Theorem 840.2. This proves the bound.

For sharpness, choose a real symmetric orthogonal retained test taking $Pv/\|Pv\|$ to $u$, as in §839, and tensor it with the environment identity. Only equal eigenvalue pairs contribute to this preconstraint test. Its source and contrast cost is exactly $1/2$ and its coherent cost is exactly $\gamma$, since the normalized environment weights sum to one. The two equal-weight flag construction of Theorem 837.2 realizes both costs by physical perturbations with the exact retained trace constraints. The common factor of two in the environment spectrum changes no spectral ratio. $\square$

## 追加锚（本行以下为增补区）

## 845. Arithmetic comparison away from the resonant environment ratio

Use the exact pair matrix $S$ of §838, with $a=p_0\in(0,1/2)$, $b=1-a$, $k=b-a$, $D=\log(b/a)$ and $\lambda=|\log(x/y)|$. Put $C=\operatorname{diag}((ax+by)/2,(bx+ay)/2)$.

**Lemma 845.1 (Middle-ratio Schur estimate).** If $D-\lambda\ge8k$, then $S\le C$. At $x=y$ the same comparison holds for every $a\in(0,1/2)$.

*Proof.* Normalize $xy=1$ and order $x=e^z,y=e^{-z}$ with $z=\lambda/2\ge0$. Write $c=\cosh z$, $l=\sinh(z)/z$, $u=\tanh(z/2)$ and $U=2c$. At $z=0$, the arithmetic diagonal is $I/2$ and the exact pair eigenvalues are $1/2,L(a,b)$ as in §840. For $z>0$, change to the orthonormal sum and difference basis. The two matrices take the form
$$
S'=\begin{pmatrix}l/2&-klu/2\\-klu/2&lk^2u^2/2+\xi\end{pmatrix},
\qquad
C'=\begin{pmatrix}c/2&-k\sinh z/2\\-k\sinh z/2&c/2\end{pmatrix},
$$
where
$$
\xi=\frac{l[m_1(1+ku)^2+m_2(1-ku)^2]-4m_1m_2}{2d}.
$$
For $D>\lambda$, inserting $m_1=(b e^{-z}-a e^z)/(D-\lambda)$ and $m_2=(b e^z-a e^{-z})/(D+\lambda)$ gives
$$
d=\frac{D(Dl-kU)}{D^2-\lambda^2},\qquad
\xi=\frac{2k}{D(Dl-kU)}
\left[\frac{Dl(2-abU(U-2))}{U+2}-k\right].
$$
These expressions follow by using $m_1+m_2=l-d$ and $u^2=(U-2)/(U+2)$ in the preceding fraction. All denominators in the displayed formulas for $d,\xi$ are positive by $d>0$ and $D>\lambda$.

We show $\xi\le2k/((c+1)(D-\lambda))$. Clearing the positive denominators makes this equivalent to
$$
(U+2)[D(2u-ku^2)-k\lambda]+abDl(D-\lambda)U(U-2)\ge0.
$$
The second term is nonnegative. For the first, put $\psi(s)=s\coth(s/2)$. For $s\ge\lambda$ one has $\psi'(s)\ge\tanh(s/4)\ge u$. In fact, with $w=s/2$, subtracting $\tanh(w/2)$ from $\psi'(s)$ gives $(\sinh w-w)/\sinh^2 w$. Thus $2u\psi(s)-su^2$ is nondecreasing on this interval, and its value at $\lambda$ equals $\lambda$ by the double-angle identity. Since $k=\tanh(D/2)$, multiplying this comparison at $D$ by $k$ proves the first term nonnegative.

The first diagonal entry of $C'-S'$ is $(c-l)/2>0$. Its Schur complement is at least $F(z)-\xi$, where
$$
F(z)=\frac{1-2u/z}{2(c-l)} .
$$
Indeed, before subtracting $\xi$ the Schur complement is $c/2-lk^2u^2/2-k^2(\sinh z-lu)^2/[2(c-l)]$. Replacing $k^2$ by one decreases it to $F(z)$, using $u\sinh z=c-1$. The inequality $F(z)\ge1/[4(c+1)]$ is equivalent to $z(\cosh z+2)\ge3\sinh z$. The power series of the difference has nonnegative coefficients, including zero coefficients at $z$ and $z^3$. Finally $D-\lambda\ge8k$ gives $\xi\le1/[4(c+1)]$. This proves the Schur complement nonnegative. $\square$

**Proposition 845.2 (Extreme ratios and exact resonance).** If $\lambda\ge D+6$, then $S\le(269/300) C$. At the resonant ratio $x/y=b/a$, the inequality $S\le C$ fails for every $a\in(0,1/2)$.

*Proof.* For the first assertion take $x=1,y=e^{-\lambda}$ and write $s_0=\lambda-D\ge6$, $g(s)=\int_0^1 e^{-s v}\,dv$, and $\theta=e^{-\lambda/2}/(1+e^{-\lambda/2})$. Then $m_1=ag(\lambda-D)$, $m_2=bg(\lambda+D)$ and $l=g(\lambda)$. The vector $v$ in the rank-one term is $w+lk\theta(-1,1)^\mathsf T$, where $w=(m_1-al,m_2-bl)^\mathsf T$. Integration over $[0,\infty)$ bounds the positive differences by
$$
0\le w_1\le\frac{aD}{\lambda(\lambda-D)},\qquad
0\le-w_2\le\frac{bD}{\lambda(\lambda+D)} .
$$
Also
$$
d\ge\frac{D(k\lambda-D)}{\lambda(\lambda^2-D^2)} .
$$
To see this, extend the integral of $e^{-\lambda v}(1-ae^{Dv}-be^{-Dv})$ from $[0,1]$ to $[0,\infty)$. The additional integrand is negative, since $ae^{Dv}+be^{-Dv}$ equals one at $v=1$ and increases thereafter. The resulting integral is the displayed lower bound.

Use the squared weighted norm $\|w\|_{p^{-1}}^2=|w_1|^2/a+|w_2|^2/b$. The elementary identities $D/k\le D+2$ and $D(1-k^2)/k\le2$ follow from $e^D-1\ge D$ and $\sinh D\ge D$. Consequently
$$
\frac{\|w\|_{p^{-1}}^2}{d}
\le\frac{D[(k\lambda-D)^2+(1-k^2)\lambda^2]}
{\lambda(\lambda^2-D^2)(k\lambda-D)}
\le\frac1{2s_0}+\frac2{s_0(s_0-2)}
\le\frac16 .
$$
Here the first term uses $k\lambda-D\le k\lambda$ and $\lambda+D\ge2D$. The second uses $k\lambda-D\ge k(s_0-2)$ and $\lambda/(\lambda+D)\le1$. Likewise $l\le1/\lambda$, $\theta^2\le e^{-\lambda}$, and $k/(b^2 D)=(1-e^{-2D})/D\le2$ give
$$
\frac{l^2k^2\theta^2}{ab\,d}
\le4e^{-s_0}\frac{s_0}{s_0-2}\le6e^{-6}<\frac3{200}.
$$
The diagonal of means is at most $C/3$, since $m_1\le a/6$ and $m_2\le b/6$. Also $C\ge\operatorname{diag}(a,b)/2$. By the triangle inequality for the weighted vector norm,
$$
\|C^{-1/2}SC^{-1/2}\|_\infty
\le\frac13+2\left(\sqrt{\tfrac16}+\sqrt{\tfrac3{200}}\right)^2
=\frac{269}{300}.
$$

For resonance take $x=1,y=a/b$. Then $m_1=C_{11}=a$, $A_1=\sqrt{ab}$ and $l=L(a,b)/b$. Thus $v_1=\sqrt{a/b}(\sqrt{ab}-L(a,b))\ne0$ by strict logarithmic–geometric mean inequality for unequal positive inputs. Since $d>0$, the first diagonal of $S$ exceeds $C_{11}$. $\square$

**Corollary 845.3 (Improved population threshold).** If $\operatorname{cond}(\tau)\le R$ and $D\ge\log R+8(1-2a)$, the sharp tangent coefficient in Theorem 840.2 remains $2+4\gamma$. The nonlinear bound in Theorem 842.2 holds under this population condition and its other hypotheses. In particular the explicit sufficient condition is $a\le(1+e^8R)^{-1}$. For the separated windows of Theorem 844.2 one may impose this population condition inside the windows and replace the cross-window spacing by $e^6 b/a$.

*Proof.* Apply Lemma 845.1 on within-window ordered pairs, and Proposition 845.2 across windows in the tangent assertion. The summations and sharpness in §§840 and 844 then apply. The proof of §842.2 uses the population condition only for this arithmetic comparison on the compressed environment. Bounded conditioning is preserved by that compression, so the improved condition gives the nonlinear bound as well. $\square$

## 追加锚（本行以下为增补区）

## 846. A Ky Fan criterion for full nonlinear spectral-window recovery

Use the notation of Theorem 843.1, including $Z=\sqrt\tau$, the spectral window $g$ of mass $1-\epsilon$, $t=\sqrt\Delta$, and the root defects
$$
E=\sqrt A-\sqrt P\otimes Z,\qquad U=(Q^{-1/2}\sqrt B)-I\otimes Z .
$$
For $j\ge0$, let $\vartheta_j$ denote the sum of the largest $\min(j,\operatorname{rank}g)$ eigenvalues of $g\tau g$ on the window. Set $\vartheta_0=0$.

**Lemma 846.1 (Exact weighted cross-window norm).** If $D:(I-g)E_{\mathrm{env}}\to gE_{\mathrm{env}}$ has rank at most $j$, then
$$
\|\sqrt{g\tau g}\,D\|_1\le\sqrt{\vartheta_j}\,\|D\|_2 .
$$
For a domain of dimension at least $\min(j,\operatorname{rank}g)$ this is the optimal coefficient.

*Proof.* Restrict the domain to the support of $|D|$, of dimension at most $j$. In trace duality a rectangular contraction $W$ with the same domain and codomain as $D$ has $\|\sqrt{g\tau g}\,W\|_2^2=\operatorname{Tr}(g\tau g\,WW^*)\le\vartheta_j$. The inequality follows by diagonalizing $g\tau g$, since $0\le WW^*\le I$ and $\operatorname{Tr}(WW^*)\le j$. For equality choose $W$ to be an isometry from a subspace of dimension $\min(j,\operatorname{rank}g)$ onto the top eigenspace and set $D=\sqrt{g\tau g}\,W$ divided by its Hilbert–Schmidt norm. Trace pairing against $W$ then equals $\sqrt{\vartheta_j}$. The zero coefficient case is immediate. $\square$

**Theorem 846.2 (Full bound with negligible effective tail rank).** Keep the separated-angle and spectral-window assumptions of Theorem 843.1. Suppose each of the four retained blocks of each of $gE(I-g)$ and $gU(I-g)$ can be approximated in Hilbert–Schmidt norm by a rank at most $j$ matrix, with sum of the eight approximation errors $o(t)$. If $\vartheta_j\to0$, then the compression of Theorem 843.1 satisfies $e=e_c+o(t)$. In particular this applies if $\operatorname{rank}(I-g)/\operatorname{rank}g\to0$. Under the population hypothesis of Corollary 845.3 for $R$, these nonlinear sequences satisfy
$$
\frac{e^2}{\Delta}\le 2+4\gamma+o(1).
$$

*Proof.* In the expression $\mathcal R=X^2-V^*PV$, expand $X=\sqrt P\otimes Z+E$, $V=I\otimes Z+U$. The common product cancels. Terms quadratic in the defects have trace norm $O(t^2)$ by §843. In the good-row, bad-column block, the linear terms with a factor of $Z$ on the bad side have trace norm $O(t\sqrt\epsilon)$ by Hilbert–Schmidt Hölder and $\|(I-g)Z\|_2=\sqrt\epsilon$. The remaining linear terms have a factor of the window root on the left, and their retained blocks are finite linear combinations of the eight rectangular matrices in the hypothesis after this multiplication. For each, the trace error from replacing its defect by the approximation is at most the Hilbert–Schmidt approximation error, since $\|gZ\|_2\le1$. The low-rank contributions are bounded by $O(t\sqrt{\vartheta_j})$ by Lemma 846.1. Thus
$$
\|g\mathcal R(I-g)\|_1=O\big(t\sqrt\epsilon+t\sqrt{\vartheta_j}+t^2\big)+o(t)=o(t).
$$
The spectral-window criterion now gives $e_c=e+o(t)$. If the discarded environment has rank $j$, the eight rectangular blocks already have rank at most $j$. The window eigenvalues are at most $R/\operatorname{rank}g$, so the stated rank ratio implies $\vartheta_j\to0$. Finally, the compressed problem has condition number at most $R$ and unchanged retained data. Corollary 845.3 applies with $\Delta_c\le\Delta$ and gives the asserted limit, with exact recovery on zero-loss compressed data. $\square$

For instance, a window of $n$ equal eigenvalues $(1-1/\log n)/n$ and one higher eigenvalue $1/\log n$ satisfies both the mass and rank conditions while its condition number tends to infinity. This application places no rate restriction on the growth of $n$ relative to the entropy loss.

## 追加锚（本行以下为增补区）

## 847. An environment-independent tangent bound at small retained population

Use the qubit setting of §837. Put $a=\lambda_{\min}(P)$, $b=1-a$, $D=\log(b/a)$ and $\gamma=\operatorname{Tr}(P^2Q_1)/\operatorname{Tr}(PQ_1)$.

**Lemma 847.1 (One-entry surcharge on the resonant band).** Suppose $D\ge40$. In the notation of §§838 and 845, order the environment weights as $x\ge y$, and set
$$
\delta_a=\frac{4a}{b(D-8)-12}.
$$
For every $x,y>0$ in this order one has $S\le C+x\delta_a\,\operatorname{diag}(1,0)$. For $\lambda=|\log(x/y)|$ outside $[D-8,D+6]$, one can use $S\le C$.

*Proof.* The off-band claim follows from §845. By homogeneity take $x=1$ on the remaining band. Then $\lambda\ge32$, $b>99/100$, $y=\exp(-\lambda)$ and $a\le \exp(6)y<405y$. Also $\lambda\sqrt y\le32\exp(-16)<1/250000$ by monotonicity for $\lambda\ge32$. Thus
$$
m_1\le(a+by)/2\le203 y\le\frac{\sqrt y}{100\lambda},
\qquad
lA_1\le\frac{a+\sqrt y}{\lambda}\le\frac{101\sqrt y}{100\lambda}.
$$
Both quantities are nonnegative, so $|v_1|\le101\sqrt y/(100\lambda)$. The formula for $m_2$ gives $\lambda m_2\le\lambda/(D+\lambda)\le46/86<54/100$. Since $\lambda l=1-y$, it follows that $\lambda d>1/3$.

The identity $v_1+v_2=-d$ gives
$$
S_{12}=-v_1-v_1^2/d,\qquad
S_{22}=l+m_1-2lA_1+v_1^2/d\le2/\lambda .
$$
For the last estimate use $m_1\le\sqrt y/(100\lambda)$ and $v_1^2/d\le3(101/100)^2y/\lambda$ with $y\le\exp(-32)$. In particular $C_{22}-S_{22}\ge b/2-2/\lambda>1/3$. Also $|v_1|/d<1/100$ and $|S_{12}|\le103\sqrt y/(100\lambda)$. The two terms that reduce the first diagonal in the Schur complement satisfy
$$
\frac{v_1^2}{d}+\frac{|S_{12}|^2}{C_{22}-S_{22}}
\le\frac{y}{\lambda}\left[3(101/100)^2+\frac{3(103/100)^2}{32}\right]
<\frac{4y}{\lambda}.
$$

Apply $z(\cosh z+2)\ge3\sinh z$ from §845 to the arithmetic and logarithmic means of $a,by$. This gives $C_{11}-m_1\ge(\sqrt a-\sqrt{by})^2/3$. Put $u=4/\lambda$. Since $b-3u>0$, completing the square gives
$$
uy-\frac{(\sqrt a-\sqrt{by})^2}{3}
\le\frac{au}{b-3u}\le\delta_a .
$$
This pays for the Schur complement of the remaining diagonal. Restoring the factor $x$ proves the assertion. $\square$

**Theorem 847.2 (Tangent bound for arbitrary faithful environment spectra).** Let $D\ge40$ and assume the separated angle and distinct positive eigenvalues of §837. The supremum of the positive-loss limiting ordinary Petz score over the physical tangents of Theorem 837.1 satisfies
$$
2+4\gamma
\ \le\
\sup\lim_{q,t\downarrow0}\frac{\|A-\mathcal R_B(P)\|_1^2}{\Delta}
\ \le\
2+4\gamma+4\delta_a
\ <\ 6-3a.
$$
The environment may have any finite dimension and any faithful spectrum. The gap between the two bounds is $O(a/D)$ uniformly in the retained angle. The bounds refer to the tangent coefficients at fixed retained and environment data.

*Proof.* In the source and contrast part of the dual in Theorem 837.2, the arithmetic weights for all retained entries contribute at most $\operatorname{Tr}((P\otimes\tau)W^2)/2\le1/2$. Real phases for $Q_1$ give the matrix $S$ of the lemma for each pair. The two opposite orientations of a pair with $x_m>x_n$ have their retained off-diagonal entries exchanged and conjugated by Hermiticity. Thus the factor of $1/2$ cancels for the surcharge on that pair. Equal environment weights require no surcharge by Lemma 845.1. The total surcharge is bounded by
$$
\delta_a\sum_{m,n:\,x_m>x_n}x_m|W_{01}^{mn}|^2
\le\delta_a\sum_m x_m=\delta_a ,
$$
since each row of $W_{01}$ has squared norm at most one. The same contraction gives coherent cost at most $\gamma\le b$ as in §839. Now apply Theorem 837.2 and use $b(D-8)-12>16$ to bound $\delta_a<a/4$. The lower bound is the physical tangent on a binary tracial environment in Theorem 839.1. $\square$

## 848. Repeated testing on the attaining Petz tangent

**Proposition 848.1 (Power on the $N\Delta$ scale).** Use the attaining physical tangent of Theorem 839.1 with a binary tracial environment. Let the two hypotheses on each copy be $\mathcal R_B(P)$ under the null and $A$ under the alternative. For any sequence $q,t\downarrow0$, $N\to\infty$ with $N\Delta\to s\in(0,\infty)$, the product of the single-copy binary projection measurement in the proof of Theorem 839.1 has limiting optimal power at size $\alpha\in(0,1)$ equal to
$$
\Phi\bigl(\Phi^{-1}(\alpha)+\sqrt{s(2+4\gamma)}\bigr),
$$
where $\Phi$ is the standard Gaussian distribution function. With equal priors the limiting success probability attained by these measurements is $\Phi(\sqrt{s(2+4\gamma)}/2)$.

*Proof.* Let $W=R\otimes J$ be the attaining Hermitian unitary from Theorem 839.1 and use the measurement with effects $(I\pm W)/2$. The common baseline $P\otimes I_2/2$ gives probability $1/2$ for the positive outcome since $\operatorname{Tr}J=0$. Let $p_0,p_1$ be its probabilities under the null and alternative. The sign of $W$ is chosen so that $p_1>p_0$ for small positive $t$. The attaining property and Theorem 837.1 give $p_0,p_1\to1/2$ and
$$
p_1-p_0=\tfrac12\sqrt{\Delta(2+4\gamma)}+o(\sqrt\Delta).
$$
For $N$ copies the likelihood ratio is increasing in the count of positive outcomes. The Neyman–Pearson rule therefore thresholds this count and randomizes at a tie if needed. Under either hypothesis it is binomial with variance asymptotic to $N/4$. The binomial central limit theorem with probabilities tending to $1/2$ gives the limiting normal tails after centering at $Np_0$ and rescaling by $\sqrt N/2$. The centered mean under the alternative tends to $\sqrt{s(2+4\gamma)}$. Continuity and strict increase of the null limit distribution give convergence of the standardized size-$\alpha$ threshold to $\Phi^{-1}(1-\alpha)$ and vanishing tie probability. This proves the power formula. For equal priors the maximum difference of the two normal tails is attained at the midpoint of their means. The centered binomial distribution functions converge uniformly to those continuous limits, so maximizing the finite-$N$ tail difference has that same limit. The resulting success probability is $\Phi(\sqrt{s(2+4\gamma)}/2)$. $\square$

The tangent comparison and testing transfer are derived from the physical constructions in §§837–839 and the logarithmic-mean estimates in §845.

## 追加锚（本行以下为增补区）

## 849. Exact Fisher information and sequential power of the attaining tangent

For the doubled physical tangent of Theorem 839.1, write $\rho_* = P\otimes I_2/2$ for the common base, $\mathcal T$ for the first derivative of $A-\mathcal R_B(P)$, and $W=R\otimes J$ for the attaining Hermitian unitary. Here $R$ is the retained reflection and $J$ is the sign on the two environment flags. Put $\mathcal J_\rho(H)=(\rho H+H\rho)/2$.

**Proposition 849.1 (SLD of the Petz residual tangent).** The symmetric logarithmic derivative of $\mathcal T$ at $\rho_*$ is $(1+2\gamma)W$. Its Fisher information is $g=(1+2\gamma)^2$. The projection measurement of $W$ attains $g$. For each fixed $N$, its product measurement attains the joint symmetric logarithmic derivative information $Ng$ of the derivative difference of the two $N$-copy paths.

*Proof.* Work first with the scalar environment before adding the two flags. Let $\pi=\langle v,Pv\rangle$, $r=Pv/\sqrt\pi$ and $G=|r\rangle\langle r|$. The gradient in the test of the quadratic cost in Theorem 837.2 is the residual at the associated Riesz tangent. Indeed, differentiating the squared dual norm of the functional $\operatorname{Tr}(W\mathcal T)/2$ in a direction $H$ gives $\operatorname{Tr}(H\mathcal T)$ at that Riesz tangent. The source and contrast cost on real symmetric retained tests $U$ is $\operatorname{Tr}(PU^2)/2$ by §839. The real and imaginary parts of the off-diagonal entry make separate quadratic contributions, so at $R$ its gradient on Hermitian tests is $(PR+RP)/2$. The coherence cost is $\langle r,U Q_0 U r\rangle$ with gradient $Q_0RG+GRQ_0$ at $R$. The equalities $Rr=\|r\|u$ and $Q_0u=u$ identify this gradient with $RG+GR$.

In the real basis $(u,v)$ put $c=\langle u,Pv\rangle$ and $z=\sqrt{c^2+\pi^2}$. The reflection and its traces are
$$
R=z^{-1}\begin{pmatrix}c&\pi\\\pi&-c\end{pmatrix},
\qquad \operatorname{Tr}(PR)=c/z=\operatorname{Tr}(GR)/\gamma .
$$
For two traceless Hermitian $2\times2$ matrices, their anticommutator is their trace pairing times the identity. Applying this to $R$ and $G-\gamma P$ gives $RG+GR=\gamma(RP+PR)$. The scalar residual is therefore $(1+2\gamma)\mathcal J_P(R)$. Multiplication by the signed flag $J/2$ gives $\mathcal T=(1+2\gamma)\mathcal J_{\rho_*}(W)$. Since $W^2=I$, the stated information follows. For its projection measurement the derivative of a probability is the corresponding logarithmic derivative eigenvalue times its baseline probability. This gives the same Fisher information. On $N$ copies the logarithmic derivative of the difference is $(1+2\gamma)\sum_{j=1}^N W^{(j)}$ by differentiation at the common base. The mean of each summand is zero at that base and the copies are independent, giving $Ng$. The product projection resolves this logarithmic derivative. $\square$

**Theorem 849.2 (Optimal local power with classical feedback).** In Proposition 848.1 the limiting optimal power over all sequential single-copy POVMs with classical feedback is $\Phi(\Phi^{-1}(\alpha)+\sqrt{s(2+4\gamma)})$. The limiting optimal equal-prior success is $\Phi(\sqrt{s(2+4\gamma)}/2)$.

*Proof.* Denote the null and alternative states by $\rho_0(t),\rho_1(t)$ along the tangent. Let $L_t$ solve $\mathcal J_{\rho_0(t)}(L_t)=(\rho_1(t)-\rho_0(t))/t$, and put $g_t=\operatorname{Tr}(\rho_0(t)L_t^2)\to g$. The base is faithful. For any chosen single-copy POVM, the likelihood ratio of its outcome is $1+X$ with null mean $\mathbb E_0X=0$, $|X|\le Ct$, and null variance $v\le t^2g_t$. The uniform bound on $X$ follows from $-Ct\rho_0(t)\le\rho_1(t)-\rho_0(t)\le Ct\rho_0(t)$. For an effect $M$, Hilbert–Schmidt Cauchy–Schwarz bounds $|\operatorname{Re}\operatorname{Tr}(\rho_0(t)M L_t)|^2$ by $\operatorname{Tr}(\rho_0(t)M)\operatorname{Tr}(\rho_0(t)L_t M L_t)$. Sum over the effects, or first apply this to every finite partition and then approximate the outcome likelihood in $L^2$.

Conditionally on the previous history, augment the classical data from each POVM by one independent coin, fair under the null and having probabilities $(1\pm\sqrt{t^2g_t-v})/2$ under the alternative. Here $v$ is the null variance for the measurement chosen at that history. The original protocol can be recovered by forgetting the auxiliary coins. Independence conditional on the hypothesis and history makes the augmented likelihood ratio $(1+X)(1+Y)$, where the null variance of the coin ratio minus one is $\mathbb E_0Y^2=t^2g_t-v$. Thus this product minus one has null mean zero, conditional variance $t^2g_t+O(t^4)$, and size $O(t)$, uniformly in history and in the protocol. Taylor expansion gives conditional mean $-t^2g_t/2+O(t^3)$ and variance $t^2g_t+O(t^3)$ for the augmented log likelihood increment under the null.

Write $\mathcal E=(1+2\gamma)/2$ for the energy of the flagged Riesz tangent. As $N\Delta\to s$ we have $Nt^2\to s/\mathcal E$. The centered increments satisfy the martingale central limit theorem because their sizes tend uniformly to zero and the sum of conditional variances tends to $I=s g/\mathcal E$. Hence the augmented log likelihood converges under the null to $\mathcal N(-I/2,I)$. The second moments of the total likelihood ratios are bounded by $(1+O(t^2))^N$ by conditional expectation. This allows likelihood tilting in the limit and gives $\mathcal N(I/2,I)$ under the alternative. The Neyman–Pearson power and the equal-prior success converge to the two Gaussian expressions since both limiting log likelihood laws are continuous. The argument applies to any sequence of sequential protocols, so these quantities bound their limiting optima. Proposition 848.1 gives the matching lower bounds. $\square$

## 850. A collective Stein separation for the same Petz pair

Use $A$ as the null and $\mathcal R_B(P)$ as the alternative. An accepted null has probability at least $1-\alpha$ under $A$ for fixed $\alpha\in(0,1)$. Let $\beta$ be its probability under the alternative. The sequential class of §849 has classical feedback and uses single-copy measurements. The collective class permits any joint POVM.

**Theorem 850.1 (Stein coefficients when $N\Delta\to\infty$).** Along the Riesz tangent of Theorem 839.1 at fixed faithful retained data, the optimal $-\log\beta/(N\Delta)$ tends to $1+2\gamma$ in the sequential class and to
$$
(1+2\gamma)\left[1+\left(\frac{\log(b/a)}{2(b-a)}-1\right)|R_{01}|^2\right]
$$
in the collective class, where $R_{01}$ is the reflection entry in a source eigenbasis with $a<b$. These limits hold jointly as $t,q\downarrow0$ and $N\Delta\to\infty$. The separation is strict exactly when $[P,R]\ne0$.

*Proof.* For a sequential protocol the one-step log likelihood $\log(dA/d\mathcal R_B(P))$ is $O(t)$ uniformly. Under the null its conditional mean is at most $t^2(g+o(1))/2$ and its conditional variance is $O(t^2)$. Indeed, expanding the logarithm of the likelihood ratio in the reverse orientation under the null gives half its conditional chi-square divergence to leading order. The finite-$t$ information bound in Theorem 849.2 applies with the two states exchanged and has the same limit $g$. The martingale variance for the sum of centered increments is $O(Nt^2)$. Consequently, for every $\epsilon>0$, the total log likelihood is at most $Nt^2(g/2+\epsilon)$ with probability tending to one under the null, uniformly over the protocols. Intersecting with the acceptance event and changing measure gives $\beta\ge(1-\alpha-o(1))\exp(-Nt^2(g/2+\epsilon))$. The product projection gives one-step mean $t^2(g+o(1))/2$ and the same variance bound. Thresholding its log likelihood at $Nt^2(g/2-\epsilon)$ yields null acceptance tending to one and alternative acceptance at most $\exp(-Nt^2(g/2-\epsilon))$. Taking $\epsilon\downarrow0$ and using $\Delta/t^2\to\mathcal E$ gives the sequential coefficient.

Let $D_r$ be the Petz Rényi divergence and denote the alternative by $B_{\rm ret}=\mathcal R_B(P)$. For fixed order $r$ near one write $D_r(A\Vert B_{\rm ret})=t^2 d_r+o(t^2)$. At equal faithful states the first derivative along trace-zero perturbations of the first state vanishes. Taylor expansion in $A-B_{\rm ret}$ at fixed $B_{\rm ret}$ therefore gives this expansion using $B_{\rm ret}\to\rho_*$. The Hessian is continuous in $r$ through one because the matrix powers are locally analytic and the logarithmic numerator vanishes identically at $r=1$ on trace-one matrices. At one, $d_1=g_{\rm BKM,\rho_*}(\mathcal T,\mathcal T)/2$ by the second derivative of Umegaki entropy.

For the collective lower bound on the optimal exponent, the positive spectral projection of $A^{\otimes N}-e^\ell B_{\rm ret}^{\otimes N}$ gives $\beta\le e^{-\ell}$. For $0<r<1$, its type-I error is at most $\exp((1-r)(\ell-ND_r(A\Vert B_{\rm ret})))$ by the trace inequality of Audenaert et al. With $\ell=Nt^2(d_1-\epsilon)$ and $r<1$ sufficiently close to one, the type-I bound tends to zero. Conversely for $1<r\le2$ Petz Rényi data processing applied to the binary decision gives
$$
-\log\beta\le ND_r(A\Vert B_{\rm ret})-\frac{r}{r-1}\log(1-\alpha).
$$
After division by $Nt^2$, take $r\downarrow1$ in this upper bound. The collective coefficient is $d_1/\mathcal E$. [Audenaert et al., *The Quantum Chernoff Bound*, arXiv:quant-ph/0610027](https://arxiv.org/abs/quant-ph/0610027)

The signed flags preserve both local metrics from the scalar environment. By Proposition 849.1 the scalar derivative is $(1+2\gamma)\mathcal J_P(R)$. In the $P$ eigenbasis its diagonal BKM contributions sum to $(1+2\gamma)^2|R_{00}|^2$. Its two off-diagonal entries contribute $(1+2\gamma)^2 |R_{01}|^2\log(b/a)/(2(b-a))$ from the logarithmic divided difference. Together with $|R_{00}|^2+|R_{01}|^2=1$, this gives the claimed collective coefficient. Since $\log(b/a)>2(b-a)$ for $a<b$ and $a+b=1$, the two coefficients coincide exactly when $R_{01}=0$. $\square$

## 追加锚（本行以下为增补区）

## 851. The rare cross-window residual as a pure binary experiment

Use the faithful states of Proposition 843.2 with a fixed retained state $P>0$, $r_s=\exp(-1/s^2)$ and $q_s=r_s^2s^2$. Write $\pi=\langle v,Pv\rangle$, $A_s$ for the source, $B_s$ for the reference, and $B_{{\rm ret},s}=\mathcal R_{B_s}(P)$ for the return. The entropy loss satisfies $\Delta_s\sim\pi s^2$.

**Theorem 851.1 (Two-way local comparison for the rare cross-window pair).** If $s\downarrow0$ and $N\Delta_s\to\lambda\in(0,\infty)$, the binary experiment on $A_s^{\otimes N},B_{{\rm ret},s}^{\otimes N}$ converges in both randomization deficiencies to the pure-state pair
$$
|0\rangle,\qquad c|0\rangle+\sqrt{1-c^2}|1\rangle,\qquad c=e^{-\lambda/2}.
$$
In particular the optimal equal-prior success probability tends to $(1+\sqrt{1-e^{-\lambda}})/2$. With $A_s$ as null the limiting optimal power at size $\alpha\in(0,1)$ is
$$
\begin{cases}
(c\sqrt{\alpha}+\sqrt{1-c^2}\sqrt{1-\alpha})^2,&\alpha\le c^2,\\
1,&\alpha>c^2.
\end{cases}
$$

*Proof.* Write $g,b_0$ for the unit environment vectors of weights $1-r_s,r_s$. Define the isometry $J_0x=x\otimes g$ on the retained space and the isometry $J_s$ by
$$
J_su=u\otimes g,\qquad
J_sv=\sqrt{1-s^2}\,v\otimes g+s\,u\otimes b_0 .
$$
The source differs from $J_0PJ_0^*$ by trace distance at most $2Nr_s$ on $N$ copies, by conditioning on the event that every environment flag is $g$.

Put $z=q_s(1-r_s)/((1-q_s)r_s)$ and $d_s=\sqrt{1+z+2\sqrt{z(1-s^2)}}$. In the cross-window two-by-two block, the entries in the $v\otimes g$ row of $V_s=Q_s^{-1/2}\sqrt{B_s}$ at $v\otimes g,u\otimes b_0$ are, respectively,
$$
\frac{\sqrt{1-r_s}\,(\sqrt z+\sqrt{1-s^2})}{d_s},
\qquad \frac{s\sqrt{1-r_s}}{d_s}.
$$
The other row of this block has entries $\sqrt{r_s}(1+\sqrt{z(1-s^2)})/d_s$ on its diagonal and $s\sqrt{r_s z}/d_s$ off its diagonal. The untouched diagonal entries are $\sqrt{1-r_s}$ at $u\otimes g$ and $\sqrt{r_s}$ at $v\otimes b_0$. These formulas follow from the square root used in Proposition 843.2. As $z=O(r_s s^2)$, they give $\|V_s^*-J_sJ_0^*\|_2=o(s)$. The two purification amplitudes $V_s^*\sqrt{P\otimes I}$ and $J_s\sqrt P J_0^*$ have unit Hilbert–Schmidt norm and differ by $o(s)$. Thus the root fidelity of the return and $J_sPJ_s^*$ is at least $1-o(s^2)$. Root fidelity tensorizes, so their trace-norm difference on $N$ copies tends to zero.

The overlap operator between the two product isometries is
$$
C_N=(J_0^*J_s)^{\otimes N}=(I-\delta_s Q_1)^{\otimes N},
\qquad
\delta_s=1-\sqrt{1-s^2}.
$$
In the state $P^{\otimes N}$ its spectral distribution is that of $(1-\delta_s)^M$, where $M$ has the binomial law with $N$ trials of probability $\pi$. This follows by multiplying the expectations of the commuting coordinate projections on different copies, which does not require $[P,Q_1]=0$. The law of large numbers and $N\pi\delta_s\to\lambda/2$ give convergence in probability to $c$. Boundedness then gives
$$
\|(C_N-cI)\sqrt{P^{\otimes N}}\|_2+
\|(\sqrt{I-C_N^2}-\sqrt{1-c^2}I)\sqrt{P^{\otimes N}}\|_2\ \longrightarrow\ 0 .
$$

Use the polar decomposition on the complement of the image of $J_0^{\otimes N}$ to write $J_s^{\otimes N}=J_0^{\otimes N}C_N+K_N\sqrt{I-C_N^2}$. The partial isometry $K_N$ can be extended on the kernel to an isometry into this complement, whose dimension is at least $2^N$. The two summands have orthogonal ranges. Define $J'_N=c J_0^{\otimes N}+\sqrt{1-c^2}K_N$. The preceding norm convergence and Hilbert–Schmidt Hölder imply
$$
\|J_s^{\otimes N}P^{\otimes N}(J_s^{\otimes N})^*
       -J'_N P^{\otimes N}(J'_N)^*\|_1\ \longrightarrow\ 0 .
$$
The images of $J_0^{\otimes N}$ and $K_N$ identify the resulting two states with the pure flag pair tensored with $P^{\otimes N}$. Appending $P^{\otimes N}$ and applying the isometry gives a forward channel. The inverse on its image, with constant replacement on the orthogonal complement and a partial trace of the retained factor, gives a backward channel. The trace estimates give vanishing error in both directions on both hypotheses.

The pure pair gives the stated Helstrom success. For size at most $c^2$, its power is attained by projecting on $\sqrt\alpha\,|0\rangle+\sqrt{1-\alpha}\,|1\rangle$. The upper bound follows by applying Cauchy–Schwarz to an arbitrary binary effect and its complement. If their rejection probabilities are $p_0,p_1$, this gives $c\le\sqrt{p_0p_1}+\sqrt{(1-p_0)(1-p_1)}$, which gives the bound for $p_0\le\alpha\le c^2$. Projection on the alternative itself suffices at larger size. The trace estimates bound the error in both probabilities uniformly, and the pure-pair curve is continuous on $(0,1)$. $\square$

**Theorem 851.2 (Single-copy feedback attains the rare-window curve).** For the states and scaling of Theorem 851.1, sequential single-copy POVMs with classical feedback attain the same limiting power at every size and the same limiting Bayesian success for every fixed prior.

*Proof.* First consider the isometric pair $J_0 P J_0^*, J_s P J_s^*$. On each copy measure the projection on the active subspace spanned by $v\otimes g,u\otimes b_0$. Both hypotheses give probability $\pi$ for it. Outside this subspace their conditional states agree. Inside, the conditional pure vectors are $v\otimes g$ and $\sqrt{1-s^2}\,v\otimes g+s\,u\otimes b_0$. On every active copy apply the single-copy Helstrom measurement with the current posterior weights $p,q$. Write $\rho_0,\rho_1$ for its two pure states, $H=p\rho_0-q\rho_1$, and $S=p\rho_0+q\rho_1$. The eigenvalues of $H$ are $\ell_\pm=(p-q\pm d)/2$, where $d=\sqrt{1-4pq(1-s^2)}$. Since $\operatorname{Tr}S=1$ and $\operatorname{Tr}(SH)=p-q$, the two probabilities of the Helstrom outcomes under the prior mixture are $\ell_+/d$ and $-\ell_-/d$. After either outcome the absolute posterior bias is $d$. Therefore each active trial multiplies the product of the posterior probabilities by $1-s^2$.

Let $p_*,1-p_*$ be the initial weights. The number $M$ of active trials has the same binomial law under both hypotheses. The final Bayesian success on the isometric model is
$$
\mathbb E\!\left[\frac{1+\sqrt{1-4p_*(1-p_*)(1-s^2)^M}}2\right]
\ \longrightarrow\ \frac{1+\sqrt{1-4p_*(1-p_*)e^{-\lambda}}}2 .
$$
This is the collective pure-pair limit. The product trace estimates of Theorem 851.1 allow the same protocol on the original states with vanishing error in both decision probabilities.

For $0<\alpha<c^2$, the optimum of the pure-pair power curve has a finite positive supporting slope. The corresponding prior gives a Helstrom operator with one strictly positive and one strictly negative eigenvalue, so the supported point of the two-state decision set is unique. By the two-way comparison, every subsequential limit of physical decision probabilities belongs to this compact decision set. The feedback protocols attaining each supported Bayes value must therefore converge to its unique supported point. A protocol whose size exceeds $\alpha$ by $o(1)$ can mix with constant null acceptance to meet $\alpha$ at power cost $o(1)$. For $\alpha\ge c^2$, the curve follows by taking sizes increasing to $c^2$ from below. $\square$

## 追加锚（本行以下为增补区）

## 852. The pure experiment under simultaneous population and spectral collapse

**Theorem 852.1 (Varying source population on the rare coherent corner).** On each member of a sequence take arbitrary orthonormal retained vectors $u_s,v_s$, a faithful qubit state $P_s$, and write $\pi_s=\langle v_s,P_s v_s\rangle$. Let $s\downarrow0$ and $r_s>0$ satisfy $r_s=o(\pi_s s^2)$. Use the physical pair of Proposition 843.2 with these data and $q_s=r_s^2s^2$. Then $\Delta_s\sim\pi_s s^2$. At $N\Delta_s\to\lambda\in(0,\infty)$, the conclusions of Theorems 851.1 and 851.2 hold with the same overlap $\exp(-\lambda/2)$. Both the smallest eigenvalue of $P_s$ and the population $\pi_s$ may tend to zero.

*Proof.* Put $r=r_s$, $q=q_s$, and $z=q(1-r)/((1-q)r)=O(rs^2)$. In the logarithm calculation of Proposition 843.2 the diagonal corrections for the two coupled entries are $O(s^2 z(1+|\log z|))$ and $\log(1-s^2)+O(s^2 z(1+|\log z|))$. Their source weights are $(1-\pi_s)r$ and $\pi_s(1-r)$. The off-diagonal correction still has zero pairing with the source, since it connects different environment labels. Consequently
$$
\Delta_s=-\pi_s(1-r)\log(1-s^2)
  +O((r+\pi_s)s^2 z(1+|\log z|)).
$$
The hypothesis gives $r/\pi_s=o(s^2)$, so the displayed remainder is $o(\pi_s s^2)$.

Use the same isometries $J_0,J_s$ as in Theorem 851.1, now defined using $u_s,v_s$. Its exact square-root entries give $\|V_s^*-J_sJ_0^*\|_2=O(\sqrt r+\sqrt z)=O(\sqrt r)$. Multiplication by $\sqrt{P_s\otimes I}$ cannot increase this estimate, as $\|P_s\|_\infty\le1$. Thus the one-copy root fidelity of the return to the isometric model is at least $1-O(r)$. At the given scale $Nr\to0$, so both $N$-copy trace approximations of Theorem 851.1 follow with constants independent of $P_s$.

The overlap in that proof has the spectral law of $(1-\delta_s)^M$, where $M$ is binomial with parameters $N,\pi_s$ and $\delta_s=1-\sqrt{1-s^2}$. Here
$$
N\pi_s\delta_s\ \longrightarrow\ \lambda/2,\qquad
\operatorname{Var}(\delta_s M)\le (N\pi_s\delta_s)\delta_s\ \longrightarrow\ 0 .
$$
Therefore $\delta_s M\to\lambda/2$ in probability. The difference between $M\log(1-\delta_s)$ and $-\delta_s M$ also tends to zero in probability, since $\log(1-\delta_s)+\delta_s=O(\delta_s^2)$. This proves concentration of the overlap at $e^{-\lambda/2}$. The same polar decomposition and channels complete the two-way comparison even with the varying ancillary state $P_s^{\otimes N}$. The feedback rule of Theorem 851.2 is exact for each $s$ on the isometric model. Its Bayesian success has the same limit by the concentration just proved, and the argument for each fixed positive size uses the same limiting curve. $\square$

For an explicit simultaneous collapse, take $P_s=\operatorname{diag}(s,1-s)$, $v_s=(\sqrt{1-s},\sqrt s)^\intercal$ in the source eigenbasis, and $r_s=\exp(-1/s^2)$. Here $\pi_s=2s(1-s)$, so the experiment is on the scale $Ns^3$ of order one. From the two explicit matrices one also has $\|P_s v_s\|^2/\pi_s=1/2$. The leading residual is the cross-window term in Proposition 843.2, whose squared trace norm divided by $\Delta_s$ tends to $2$. To see this directly, replace the return and source by their single-copy isometric models with trace-norm error $O(\sqrt{r_s})=o(s\sqrt{\pi_s})$. The linear cross-block term of their difference has norm $2s\|P_s v_s\|$. The rotation changes the good diagonal by $O(s^2\|P_s v_s\|)$, the bad diagonal by $O(s^2\pi_s)$, and the linear cross-block term by $O(s^3\|P_s v_s\|)$. These errors are $o(s\sqrt{\pi_s})$. The conditional experiment and the residual thus survive together while the reference tail mass is smaller than any power of $\Delta_s$.

## 追加锚（本行以下为增补区）

## 853. Collective comparison at larger environment tail mass

**Theorem 853.1 (A pure limit with an unbounded expected tail count).** Use the physical family of §852 with $q_s=r_s^2s^2$ and allow arbitrary varying faithful $P_s,u_s,v_s$. Assume only $r_s=o(\pi_s)$, where $\pi_s=\langle v_s,P_s v_s\rangle$. Then $\Delta_s\sim\pi_s s^2$. At $N\Delta_s\to\lambda\in(0,\infty)$ the $N$-copy source and return have vanishing deficiencies in both directions to the two pure states of Theorem 851.1. In particular the same collective power curve holds even on sequences with $Nr_s\to\infty$.

*Proof.* The entropy expansion in Theorem 852.1 only uses $z=O(r_s s^2)$ and the two source weights. Its error divided by $\pi_s s^2$ tends to zero when $r_s=o(\pi_s)$. Suppress subscripts on $r_s,\pi_s$ for the matrix calculations.

Let $U_s$ be the identity outside the active subspace spanned by $v_s\otimes g,u_s\otimes b_0$. In that ordered basis its matrix has first column $(\sqrt{1-s^2},s)^\intercal$ and second column $(-s,\sqrt{1-s^2})^\intercal$. Write $Z=\sqrt{\tau_{r_s}}$. The entries in Theorem 851.1 give
$$
\|V_s^*-U_s(I\otimes Z)\|_2=O(s\sqrt r+\sqrt z)=O(s\sqrt r).
$$
Indeed the bright diagonal differs by $O(\sqrt z)$, the bright rotation entry by $O(s\sqrt z)$, the rare diagonal by $O(\sqrt r(s^2+\sqrt z))$, and the reverse rotation entry by $O(s\sqrt r)$. The other two entries on the diagonal agree exactly. Multiplying by $\sqrt{P_s\otimes I}$ gives the same bound for the two purification amplitudes of the return and $U_s A_s U_s^*$. Their root fidelity is at least $1-O(s^2r)$. Since $Ns^2r\to0$, the two return states differ by $o(1)$ in trace norm on $N$ copies. It suffices to compare $A_s$ with $U_s A_s U_s^*$.

Set $p_s=\pi_s(1-r)+(1-\pi_s)r$, the active probability, and set $\delta_s=1-\sqrt{1-s^2}$. The purification overlap of the preceding pair is $\operatorname{Tr}(A_s U_s)=1-\delta_s p_s$. The rotation connects different environment labels, so its off-diagonal terms make zero contribution to the trace with $A_s$. Because $p_s/\pi_s\to1$, the $N$-copy purification overlap tends to $e^{-\lambda/2}$. Inside the span of the purifications, identify their first vector with $|0\rangle$ and write the second in coordinates given by their overlap. This maps the limiting pure pair to the purifications of the actual product pair with vanishing vector error. Partial trace gives a channel from pure flags to the original binary experiment.

For the channel in the other direction, measure the active projection on each copy. The law of the active count $M$ is binomial with parameters $N,p_s$ under both hypotheses. Inside the active sector the conditional null state is $\operatorname{diag}(1-\epsilon_s,\epsilon_s)$ with $\epsilon_s=(1-\pi_s)r/p_s\to0$. The conditional alternative is its rotation by $U_s$. The remaining conditional states can be discarded. On the $M$ active copies, measure the spin-$j$ block of the qubit Schur–Weyl decomposition and discard the multiplicity factor. Rotation preserves the block probabilities. In every block the null spin weights in descending magnetic order are proportional to $1,t_s,\ldots,t_s^{2j}$ where $t_s=\epsilon_s/(1-\epsilon_s)$. This follows by writing the product weights as functions of the total magnetic number. Therefore replacing each spin state by its highest-weight projector, rotated under the alternative, has trace-norm cost at most $2t_s/(1-t_s)$ uniformly in $M,j$. This uses the same block formula as Lemma 17.1 of the opening volume, and here the two spin laws agree exactly. [Spin weights in the opening volume](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#171-spin-labels-at-a-vanishing-eigenvalue)

Under the null, the joint measurement of $j$ and magnetic number $m_z$ gives $M/2-j\le M/2-m_z$. The expectation of the right side conditional on $M$ is $M\epsilon_s$. The binomial variance bound gives $s^2 M\to\lambda$ in probability, and the preceding expectation gives $s^2(M-2j)\to0$ in probability. Thus $2j s^2\to\lambda$. The overlap in the spin-$j$ block is $(\sqrt{1-s^2})^{2j}$, by the symmetric-power representation of the rotation on its highest-weight line. This overlap converges in probability to $e^{-\lambda/2}$. In each block, map the span of its two highest-weight vectors to the flag qubit, using their overlap and a fixed first vector. A one-dimensional span can be mapped to the first flag. Extend each map to the orthogonal complement by constant replacement and forget the labels. The errors are bounded and tend to zero in expectation by overlap concentration, on top of the vanishing highest-weight approximation error. This gives the reverse channel. The testing conclusion follows as in Theorem 851.1. $\square$

## 追加锚（本行以下为增补区）

## 854. A strict measurement separation at larger tail mass

**Theorem 854.1 (Gaussian sequential power and a larger collective value).** Keep a fixed faithful retained state $P$ and orthonormal $u,v$ in the family of Theorem 853.1. Suppose $s^2=o(r_s)$ and $r_s\to0$. At $N\Delta_s\to\lambda\in(0,\infty)$ the limiting optimal power of sequential single-copy POVMs with classical feedback is
$$
\Phi\bigl(\Phi^{-1}(\alpha)+2\sqrt\lambda\bigr),\qquad 0<\alpha<1,
$$
with the source as the null. The optimal equal-prior success in that class tends to $\Phi(\sqrt\lambda)$. The collective success tends to $(1+\sqrt{1-e^{-\lambda}})/2$, strictly greater for every $\lambda>0$.

*Proof.* Work with the trace-close product states of Theorem 853.1, whose one-copy states are $A=P\otimes\tau_{r_s}$ and $U_s A U_s^*$. Put $E_s=U_s A U_s^*-A$ and use $r=r_s$. Let $K$ be the skew-adjoint generator on the active sector, with $K^*K$ equal to its projection. Then $U_s=\exp(\arcsin(s)K)$ and $E_s=s[K,A]+O(s^2)$ in Hilbert–Schmidt and operator norms. The first-order commutator is off-diagonal in the environment. The two blocks of $A^{-1/2}$ on the good and bad sectors are $O(1)$ and $O(r^{-1/2})$ because $P$ is fixed and faithful. Consequently
$$
\|A^{-1/2}E_s A^{-1/2}\|_\infty
  =O(s/\sqrt r+s^2/r)=o(1).
$$
For every single-copy POVM, its outcome likelihood ratio therefore differs from one by at most a quantity tending uniformly to zero.

Let $p_s=\operatorname{Tr}(AK^*K)$ as in Theorem 853.1 and define $g_s=\operatorname{Tr}(E_s\mathcal J_A^{-1}(E_s))$, with $\mathcal J_A$ from §849. The first-order commutator has symmetric logarithmic derivative information at most $4p_s$. Indeed, for Hermitian $H$ one has
$$
|\operatorname{Tr}([K,A] H)|^2
  =|2\operatorname{Re}\operatorname{Tr}((H\sqrt A)^* K\sqrt A)|^2
  \le4p_s\operatorname{Tr}(AH^2).
$$
By duality for the positive quadratic form this is the asserted information bound. The $O(s^2)$ remainder has norm $O(s^2/\sqrt r)=o(s)$ in the quadratic form $\operatorname{Tr}(E\mathcal J_A^{-1}(E))$, with norm defined by taking its square root. Thus $g_s\le 4p_s s^2+o(s^2)$. The conditional chi-square variance of the outcome likelihood in any chosen POVM is at most $g_s$ by the finite-state estimate in Theorem 849.2.

Set $h_s=\max(g_s,4p_s s^2)$, so $Nh_s\to4\lambda$. Augment each adaptive measurement by an independent coin conditional on its preceding history, as in Theorem 849.2. If the original null variance is $v$, the coin's null variance of its likelihood deviation is $h_s-v$. The augmented likelihood ratio minus one has conditional mean zero, variance $h_s+O(h_s^2)$, and uniform magnitude $o(1)$. Its conditional absolute third moment is therefore $o(h_s)$. The log likelihood increments have conditional null means $-h_s/2+o(h_s)$ and variances $h_s+o(h_s)$. The martingale central limit theorem and the bounded second moment of the total likelihood ratio give the same null and tilted Gaussian limits as in Theorem 849.2, with variance $4\lambda$. Forgetting the coins recovers the original protocol, giving the Gaussian upper bound.

For attainment, measure the active sector and within it the balanced vectors $(v\otimes g\pm u\otimes b_0)/\sqrt2$. The unconditional positive and negative probabilities both equal $p_s/2$ under the null. Under the alternative they equal $p_s/2\pm p_s(1-2\epsilon_s)s\sqrt{1-s^2}$, where $\epsilon_s=(1-\pi)r/p_s\to0$ as in §853. The inactive probability agrees under both hypotheses. The independent likelihood increments of this single fixed measurement have the same limiting log likelihood distributions, since their total null variance before the logarithm tends to $4\lambda$ and their maximum size tends to zero. Neyman–Pearson testing gives the stated power and success. The trace approximation transfers both optima to the physical pair. If a transfer changes a fixed positive size by $o(1)$, continuity of the limiting curve yields the same value at that size.

For the strict inequality put $x=\sqrt\lambda>0$. The square of $2\Phi(x)-1$ is $(2/\pi_{\rm circ})$ times the integral of $\exp(-(u^2+v^2)/2)$ on $[0,x]^2$, where $\pi_{\rm circ}$ is the circle constant. This square is strictly contained in the quadrant disk of radius $\sqrt2\,x$. The integral over that disk with the same factor equals $1-e^{-x^2}$. Comparing gives $\Phi(x)<(1+\sqrt{1-e^{-x^2}})/2$. The collective limit follows from Theorem 853.1. $\square$

## 追加锚（本行以下为增补区）

## 855. A strict gap at the critical tail scale

Use the physical pair of Theorem 853.1 at fixed faithful retained state $P$ and fixed $u,v$. Write $\pi=\langle v,Pv\rangle$ and assume $r_s/(\pi s^2)\to\beta\in(0,\infty)$ and $N\Delta_s\to\lambda\in(0,\infty)$. For the estimates below set $A=P\otimes\tau_{r_s}$ and $B=U_s A U_s^*$. Their product experiment differs from the physical source and return by $o(1)$ in trace norm by Theorem 853.1. Write
$$
c_s=\operatorname{Tr}(A U_s)
=1-\bigl(1-\sqrt{1-s^2}\bigr)\operatorname{Tr}(A\Pi),
$$
where $\Pi$ projects on the two-dimensional active subspace. Then $c_s^N\to e^{-\lambda/2}$.

**Lemma 855.1 (Affinity cost of a likelihood jump).** For any single-copy POVM, let $L$ be the square root of its alternative-to-null likelihood ratio and let $f=\mathbb E_0 L$ be its affinity. There are constants, uniform in the POVM and all small $s$, such that $L$ is bounded above and below by positive constants and
$$
f\ge c_s,\qquad
f-c_s\ge c\,\mathbb E_0 |L-1|^4-C s^4,\qquad
\mathbb E_0|L-1|^2=O(s^2).
$$

*Proof.* For an effect $M$ use Hilbert–Schmidt vectors $X=M^{1/2}\sqrt A$ and $Y=M^{1/2}U_s\sqrt A$. Put $p=\|X\|_2^2$, $q=\|Y\|_2^2$ and $d=|\sqrt{q/p}-1|$ when $p>0$. The two matrices $A^{-1/2}U_s^{\pm1}A^{1/2}$ have bounded norms since their cross-environment entries are $O(s/\sqrt{r_s})$ and the remaining entries are bounded. Taking inverses gives two-sided bounds on $q/p$.

Use subscripts $g,b$ to denote columns in the good and tail environment spaces. Write $G=\operatorname{Tr}(M(I\otimes|g\rangle\langle g|))$ and $H=\operatorname{Tr}(M(I\otimes|b_0\rangle\langle b_0|))$. Faithfulness gives $p$ comparable to $G+r_sH$ and $\|X_b\|_2^2$ comparable to $r_sH$. The rotation gives
$$
\|Y_g-X_g\|_2\le C(s\sqrt H+s^2\sqrt G),\qquad
\|Y_b-X_b\|_2\le C\sqrt{r_s}(s\sqrt G+s^2\sqrt H)
\le C s^2\sqrt p .
$$
Thus $\|Y-X\|_2\le C(\|X_b\|_2+s^2\sqrt p)$. It is at least $d\sqrt p$ by the reverse triangle inequality. Consequently
$$
\|Y_b-LX_b\|_2\ge d\|X_b\|_2-\|Y_b-X_b\|_2
\ge (c d^2-C s^2)\sqrt p ,
$$
using boundedness of $d$. The identity
$$
\sqrt{pq}-\operatorname{Re}\operatorname{Tr}(X^*Y)=\frac{\|Y-LX\|_2^2}{2L}
$$
bounds this gap below by $cpd^4-Cs^4p$ upon squaring the positive part. Summing over the effects gives the second claim and the identity also gives the first. General POVMs follow by applying the same estimates to their positive matrix densities with respect to the trace measure. Finally $\mathbb E_0 d^2=2(1-f)\le2(1-c_s)=O(s^2)$. $\square$

**Theorem 855.2 (Strict gap for adaptive single-copy tests).** At the critical scale of this section, the limiting supremum of Bayesian success over sequential single-copy POVMs with arbitrary classical feedback is strictly less than the collective limit for every fixed prior assigning positive probability to both hypotheses. At each fixed size $0<\alpha<1$, their limiting supremum power is strictly less than the collective curve of Theorem 851.1.

*Proof.* For a sequential protocol let $R_j$ be the likelihood ratio of its transcript after $j$ copies, with $R_0=1$. Let $f_j$ be the conditional affinity of the next POVM on the history up to time $j-1$. Then the final affinity $\mathcal A_N=\mathbb E_0\sqrt{R_N}$ satisfies
$$
\mathcal A_N-c_s^N
=\sum_{j=1}^N c_s^{N-j}\mathbb E_0\!\left[\sqrt{R_{j-1}}(f_j-c_s)\right].
$$
All summands are nonnegative. For prior probabilities $p_0,p_1>0$, the classical Bayesian success is at most $(1+\sqrt{1-4p_0p_1\mathcal A_N^2})/2$ by Cauchy–Schwarz. The pure pair of Theorem 851.1 has this value at affinity $e^{-\lambda/2}$. If a sequence of protocols attained that limit, then $\mathcal A_N-c_s^N\to0$. Let $d_j$ denote $|L-1|$ for the $j$th outcome and let $\mathbb E_{j-1}$ mean conditional null expectation. By Lemma 855.1 and the telescoping identity,
$$
\sum_j\mathbb E_0\!\left[\sqrt{R_{j-1}}\mathbb E_{j-1}d_j^4\right]\longrightarrow0.
$$
Here the discarded remainder is $O(Ns^4)$ since $\mathbb E_0\sqrt{R_{j-1}}\le1$, and the weights $c_s^{N-j}$ are uniformly bounded below.

The bounds on the single-copy likelihood ratio and its second moment also show that both conditional chi-square divergences are $O(s^2)$ uniformly in every history. In particular $\mathbb E_0 R_j^{-1}\le(1+Cs^2)^j$. For any $\eta>0$, restrict first to $R_{j-1}\ge\eta$ to remove the square-root weight there. The complementary sum is at most $C\eta Ns^2$, since $\mathbb E_{j-1}d_j^4\le Cs^2$ and $\mathbb P_0(R_{j-1}<\eta)\le C\eta$. Letting $\eta\downarrow0$ gives $\sum_j\mathbb E_0d_j^4\to0$. Also $\sum_j\mathbb E_0d_j^3\to0$ by Cauchy–Schwarz and $\sum_j\mathbb E_0d_j^2=O(1)$.

Let $Z_j=L^2-1$ be the next likelihood deviation and $v_j=\mathbb E_{j-1}Z_j^2$. Put $h_s=8(1-c_s)$ so that $Nh_s\to4\lambda$. Since $Z_j^2=4d_j^2+O(d_j^3)$, we have $v_j\le h_s+C\mathbb E_{j-1}d_j^3$. Augment the classical transcript as in Theorem 849.2 by one coin per copy whose likelihood deviation under the null is a fair sign times $\sqrt{(h_s-v_j)_+}$. It is independent of the original next outcome conditional on the preceding history and hypothesis. Future measurements use the original history. The augmented likelihood deviation has conditional variance $\max(h_s,v_j)+O(s^4)$ and conditional mean zero. Its third absolute moments have vanishing sum in expectation because $|Z_j|\le C d_j$ and the coin is $O(s)$. All its likelihood factors lie in a fixed compact subinterval of $(0,\infty)$.

The conditional log likelihood drifts and variances can now be summed using Taylor expansion with a bounded third-order remainder on this interval. The sums converge in probability to $-2\lambda$ and $4\lambda$ respectively, since $\sum_j(v_j-h_s)_+\to0$ in $L^1$ and $Ns^4\to0$. The sum of centered third moments in absolute value tends to zero as well, giving the martingale Lindeberg condition. The null log likelihood converges to $\mathcal N(-2\lambda,4\lambda)$. The total likelihood ratios have bounded second moments by the conditional variance bounds, so the alternative limit is $\mathcal N(2\lambda,4\lambda)$ by tilting. The resulting Gaussian Bayesian success bounds that of the original protocol because the coins can be forgotten. Its affinity is $e^{-\lambda/2}$, and its Cauchy–Schwarz bound on Bayesian success is strict since the continuous Gaussian likelihood ratio cannot have only two values, as equality would require. This contradicts attainment of the collective value. Applying the contradiction to an approximating sequence of optimizers proves a strict gap in the limiting supremum.

The pure ROC has a finite positive supporting slope at every $0<\alpha<e^{-\lambda}$. That slope corresponds to a nondegenerate prior, so the strict Bayesian bound implies strict power separation there. For $e^{-\lambda}\le\alpha<1$, the pure curve has power one. But $\mathbb E_1 R_N^{-2}=\mathbb E_0R_N^{-1}\le C$ implies that an event of null acceptance probability at least $1-\alpha$ has alternative acceptance probability at least $(1-\alpha)^2/C$. The same estimate holds for randomized tests by including their randomization in the transcript. Thus the gap is strict at these sizes too. The trace approximation in Theorem 853.1 transfers the comparisons to the actual Petz pair. At any fixed size, a change of size by $o(1)$ leaves the strict Bayesian supporting-line bound or the reverse chi-square bound applicable. $\square$

**Proposition 855.3 (Poisson experiments from displaced readout).** For fixed real $x$, measuring the projection onto
$$
-xs(v\otimes g)+\sqrt{1-x^2s^2}\,(u\otimes b_0)
$$
on every copy gives a count that converges in total variation to a Poisson law under each hypothesis. The respective means are
$$
\lambda\bigl((1-\pi)\beta+x^2\bigr),\qquad
\lambda\bigl((1-\pi)\beta+(1-x)^2\bigr).
$$
A finite schedule of blocks can choose its displacement from a fixed finite set using earlier block counts, with the same limiting conditional Poisson laws multiplied by the corresponding block fractions.

*Proof.* In the rotated model, the two active diagonal weights under the null are $\pi(1-r_s)$ and $(1-\pi)r_s$. The alternatives are these weights on the rotated vectors, since the source has zero off-diagonal entry between the two environment labels. The projection probabilities divided by $\pi s^2$ therefore tend to $(1-\pi)\beta+x^2$ and $(1-\pi)\beta+(1-x)^2$. The binomial-to-Poisson limit gives convergence in total variation. For finitely many displacement choices this convergence holds uniformly, so conditional replacement and induction on the blocks give the same statement for the whole count transcript. Contractivity transfers the count law to the original physical experiment. $\square$

## 追加锚（本行以下为增补区）

## 856. The one-step likelihood operator at the critical scale

Keep $P,u,v,\pi,\beta$ fixed as in §855 and set $\kappa=\pi\beta$. Use the rotated one-copy pair $A,B$ of that section. Write $\|\cdot\|_P^2$ for the squared norm induced by $P$. The logarithm of the likelihood ratio under the null changes by $\log(b/a)$ when an outcome has null and alternative probabilities $a,b$. For a bounded smooth function $F$ of the log likelihood, let
$$
T_sF(x)=\sup_{\rm POVM}\mathbb E_0 F(x+\log(b/a)).
$$
For two positive rates define
$$
K_F(x;a,b)=a\left[F(x+\log(b/a))-F(x)-(b/a-1)F'(x)\right].
$$
The subtracted terms sum to zero for any complete POVM. The definition extends by zero when both rates are zero.

Let $\Gamma$ range over trace-one positive matrices on the retained qubit, put $h(\Gamma)=\langle u,\Gamma u\rangle$, and for $\delta\in\mathbb R$, $D\ge0$ set
$$
a=\kappa\operatorname{Tr}(P\Gamma)+D+\pi h(\Gamma)\delta^2,\qquad
b=\kappa\operatorname{Tr}(P\Gamma)+D+\pi h(\Gamma)(\delta+1)^2.
$$
Let $\mathcal K$ be the closure of the resulting triples $(\Gamma,\ell,m)$ with $\ell=\log(b/a)$ and $m=a\ell^2$. Both $\ell$ and $m$ are bounded. A feasible action is a nonnegative measure $\mu$ on $\mathcal K$ with $\int\Gamma\,d\mu\le I$. Define
$$
\begin{aligned}
G_F(x,\ell)&=\frac{F(x+\ell)-F(x)-(e^\ell-1)F'(x)}{\ell^2}\quad(\ell\ne0),\\
G_F(x,0)&=\tfrac12(F''(x)-F'(x)),\qquad
\mathcal L_\mu F(x)=\int mG_F(x,\ell)\,d\mu .
\end{aligned}
$$

**Theorem 856.1 (Exact generator for all single-copy effects).** For each bounded $C^3$ function with bounded derivatives through order three,
$$
\frac{T_sF(x)-F(x)}{s^2}\longrightarrow\sup_\mu\mathcal L_\mu F(x)
$$
uniformly in $x$. For each $x$ the supremum is attained by an action supported on at most five triples. An atom with $\ell=0$ and $m>0$ contributes Gaussian variance $m$ times its action mass.

*Proof.* Write $i_g,i_b$ for the two environment isometries from the retained qubit and put $J=|u\rangle\langle v|$. For an arbitrary positive effect $M$ define $\Gamma=i_b^*Mi_b$. Its null probability is
$$
a_s=(1-r_s)\|M^{1/2}i_g\sqrt P\|_2^2+r_s\operatorname{Tr}(P\Gamma).
$$
Its alternative probability differs by $O(s^2a_s)$ from
$$
b'_s=(1-r_s)\|M^{1/2}(i_g+s i_bJ)\sqrt P\|_2^2+r_s\operatorname{Tr}(P\Gamma).
$$
In the bright columns of the rotated amplitude, the approximation drops a diagonal correction of norm at most $Cs^2\sqrt G$, where $G=\operatorname{Tr}(M i_gi_g^*)$. In the tail columns it drops a rotation of norm at most $Cs\sqrt{r_sG}+Cs^2\sqrt{r_sH}$ with $H=\operatorname{Tr}(M i_bi_b^*)$. The retained state is faithful and $r_s$ is comparable to $s^2$. Thus the two dropped norms are $O(s^2\sqrt{a_s})$. The exact and approximate amplitudes have norms $O(\sqrt{a_s})$ by Lemma 855.1, giving the probability estimate.

The derivative in $b$ of $K_F(x;a,b)$ vanishes at $b=a$. Its second derivative is bounded by $C/a$ on the compact ratio interval supplied by Lemma 855.1, enlarged by a fixed factor to include $b'_s/a_s$. Therefore replacing $b_s$ by $b'_s$ changes the summand by at most $Cs^2(|b_s-a_s|+s^2a_s)$. The sum is $O(s^3)$ by the one-step chi-square bound of §855 and Cauchy–Schwarz. The estimates also hold for matrix densities of general POVMs.

Divide the approximate probabilities by $s^2(1-r_s)$ and put $\kappa_s=r_s/((1-r_s)s^2)$. In the real Hilbert space of matrices, decompose $M^{1/2}i_g\sqrt P/s$ into its projection $\delta Y$ on $Y=M^{1/2}i_bJ\sqrt P$ and its orthogonal remainder of squared norm $D$. Then $\|Y\|_2^2=\pi h(\Gamma)$ and the two rates are exactly the displayed rate formula with $\kappa_s$ in place of $\kappa$. If $Y=0$ the rates agree and the effect contributes zero. Normalizing a nonzero $\Gamma$ by its trace puts that trace into the action mass. The tail effects of a full POVM sum to $I$, and the feasible action permits an inequality so that unused tail mass can be omitted.

In the normalized rates, the background term is at least $\kappa_s\lambda_{\min}(P)$, and $\ell$ is bounded uniformly in $\delta,D$. Moreover $m$ is at most a constant times $(b-a)^2/(a+b)\le C\pi h(\Gamma)$. This proves compactness of $\mathcal K$. The replacement of $\kappa_s$ by $\kappa$ changes the generator by $o(1)$ uniformly. Indeed it changes each rate by $O(|\kappa_s-\kappa|)$ for trace-one directions, and the first derivatives of $K_F$ are bounded uniformly on the compact ratio interval by homogeneity. The action mass is at most two. These estimates prove the upper bound, with a uniform error on bounded sets of $C^3$ functions and derivatives.

Conversely take a finite collection of unnormalized $\Gamma_i$ with $\sum_i\Gamma_i\le I$ and finite $\delta_i,D_i$. Decompose each $\Gamma_i$ as $\sum_k|y_{ik}\rangle\langle y_{ik}|$. Make one effect for index $i$ by summing the rank-one effects with vectors $(s\delta_i\langle u,y_{ik}\rangle v,y_{ik})$ in the two environment blocks, plus a bright-only positive term of norm squared $s^2D_i$ in the $P$ metric. This gives the asserted scaled rates. First multiply all these effects by $1-\epsilon$ with $\epsilon>0$ to make the tail sum strictly below $I$. Their bright and cross blocks vanish with $s$, so the sum is below $I$ for all small $s$. Complete by one effect. Its probability tends to one and its alternative-minus-null probability is $O(s^2)$, giving a contribution $O(s^4)$. Send $\epsilon$ to zero. Atoms in the closure of the rate triples are approximated by finite displacements and background rates. A measure on this compact set is approximated by finite sums, shrinking the sums by a factor tending to one to preserve the matrix bound. This proves the lower bound. Uniformity in $x$ follows because the functions $G_F(x,\cdot)$ are uniformly bounded and equicontinuous in $\ell$ when the first three derivatives of $F$ are bounded. Finally the feasible measure set is compact, and conic Carathéodory preserves the four real coordinates of $\int\Gamma\,d\mu$ and the single real payoff using at most five atoms. The formula at $\ell=0$ gives the Gaussian variance. $\square$

## 857. The exact finite-horizon sequential experiment

For a feasible action $\mu$ of §856, let $P_t^\mu$ be the translation semigroup of the real Lévy process with generator $\mathcal L_\mu$. More explicitly, its variance rate is the mass of $m\,d\mu$ at $\ell=0$, its jump measure has mass $m\,d\mu/\ell^2$ at nonzero $\ell$, and its drift uses the compensation $e^\ell-1$ in §856. With the usual linear compensation $\ell$ on the bounded jump support, the drift is minus half the variance rate minus the integral of $(e^\ell-1-\ell)m/\ell^2$ over nonzero $\ell$. The Lévy–Khintchine formula applies because $\int m\,d\mu$ is uniformly bounded and the jump support is bounded. For each finite deterministic partition of $[0,t]$, one may choose an action at each boundary based on the previous increments. Under the null the next increment has law $P_h^\mu$, for the chosen action and the block length $h$. Its exponential has expectation one. Under the alternative use the corresponding exponential tilt.

**Theorem 857.1 (Controlled Lévy value of critical feedback).** For every nondegenerate prior $p_0,p_1$ and $N\Delta_s\to\lambda>0$ in §855, the optimal sequential single-copy Bayesian success converges to
$$
\sup_{\rm finite\ partitions,\ causal\ actions}
   \mathbb E_0 \max(p_0,p_1 e^{X_t}),\qquad t=\lambda/\pi,
$$
where $X_t$ is the sum of the controlled Lévy increments. The limiting power at each fixed interior size is the upper power envelope of the closure of the decision-probability pairs of these experiments. The physical realization and the converse both allow arbitrary retained $P$ as in §855.

*Proof.* First take any bounded Lipschitz terminal payoff $g$ on the log likelihood. Write $V(t,x)$ for the corresponding controlled Lévy value at initial coordinate $x$. Every fixed schedule with chosen actions, and its optimized value, has the same spatial Lipschitz bound as $g$. In fact a protocol for one starting point can be run at a different starting point with the same choices as functions of the increments. The drift and conditional variance over a block of length $h$ are bounded by $Ch$ uniformly in the actions. Inserting an extra partition boundary while remembering the original action preserves a protocol. Truncating after such a boundary changes its expected payoff by at most $C(\sqrt h+h)$ over a removed interval of length $h$, by the martingale variance bound and the drift bound. The zero action is feasible, so $V$ is also nondecreasing in time.

For each fixed action, $V(t+h)\ge P_h^\mu V(t)$ as functions of the initial coordinate. To see this, restrict the state after the first increment to a compact interval. Select near-optimal continuations for finitely many centers there, using the uniform spatial Lipschitz bound to control nearby states. A common refinement of their deterministic partitions runs every selected continuation. Boundedness controls the tails, and the approximation tends to zero. Convolve this inequality in space with a nonnegative smooth compactly supported mollifier of width $\epsilon$, obtaining $V_\epsilon(t+h)\ge P_h^\mu V_\epsilon(t)$. The spatial derivatives are bounded uniformly in time for fixed $\epsilon$. For these smooth functions,
$$
P_h^\mu F=F+h\mathcal L_\mu F+O_\epsilon(h^{3/2}+h^2)
$$
uniformly over actions. This follows by integrating the generator and bounding its spatial Lipschitz constant using the bounded derivatives in the formula of §856, then using $\mathbb E|X_z|\le C(\sqrt z+z)$. It follows that for $h=s^2$,
$$
T_s V_\epsilon(t)\le V_\epsilon(t+h)+o_\epsilon(h)
$$
uniformly in time on bounded intervals, by the upper generator estimate of Theorem 856.1. Iterate using monotonicity of $T_s$ and its invariance under adding constants. The initial mollification differs from $g$ by $O(\epsilon)$. When $Nh\to t$, first send $s$ to zero and then $\epsilon$ to zero to get the upper bound $V(t,x)$.

For the lower bound fix a finite deterministic partition. A finite atomic action of finite rates and strict matrix slack can be implemented by the completed POVM of Theorem 856.1. For this fixed POVM repeated at every step in one block, the characteristic function of each log increment has infinitesimal expansion $1+h\mathcal L_\mu(e^{i\xi\cdot})(0)+o(h)$. This is the same single-copy calculation with the centered test $e^{i\xi x}$. Its repeated kernel converges weakly to $P_z^\mu$ on a block of length tending to $z>0$. Such finite physical actions are dense among feasible actions, by approximating measures and shrinking slightly to preserve the matrix bound. The characteristic exponent is continuous in the action, so the limiting kernels vary weakly continuously. By compactness, on each fixed block a finite set of physical actions approximates the supremum uniformly on functions of a fixed bound and Lipschitz constant, using the bounded Lipschitz distance of the translation kernels. The continuation functions for the finite partition have these bounds. Work backwards over the partition, replacing its finitely many kernels by the repeated physical measurements. Round block lengths to discrete lengths summing to $N$, which leaves every positive block limit intact. This gives the lower bound for that partition. Taking the supremum over partitions gives $T_s^N g(x)\to V(t,x)$.

For the Bayesian terminal function use $g(x)=\max(p_0,p_1e^x)$ and truncate it at height $M$. The truncation is bounded and Lipschitz. The original likelihood ratios have uniformly bounded second moment on bounded horizons by §855. Under each Lévy action the cumulant at two is $\int m(e^\ell-1)^2/\ell^2\,d\mu$, with continuous value at zero. It is uniformly bounded, so the conditional product gives the same uniform second-moment bound for controlled likelihood ratios. The truncation costs $O(1/M)$ at $x=0$ under all policies. This proves the Bayesian statement with $t=\lambda/\pi$, since $\Delta_s\sim\pi s^2$. The physical approximation from Theorem 853.1 transfers the conclusion.

The sets of the two decision probabilities are convex after allowing initial independent randomization. For finite partitions their convex combinations can be run on a common refinement. After taking closures these sets are compact subsets of $[0,1]^2$. Their support functions in directions of opposite signs are the Bayesian decision optimizations, with a complement of the decision for the reversed signs. Directions of the same sign are optimized by constant decisions. Thus the Bayesian convergence gives convergence of all support functions and convergence of the closed sets in Hausdorff distance. At a fixed size $\alpha\in(0,1)$ the upper envelope converges. For the lower bound an $o(1)$ excess of size is removed by mixing with constant null acceptance, at power cost $o(1)$. This proves the stated power characterization. $\square$

## 追加锚（本行以下为增补区）

## 858. Information and continuity across critical backgrounds

Keep the notation of §§855–857. Write $Q_u=|u\rangle\langle u|$ and $\mathcal J_P(H)=(PH+HP)/2$.

**Proposition 858.1 (Sharp likelihood second-moment rate).** Define
$$
C_\kappa=4\pi+\frac{\pi^2}{\kappa}
  \operatorname{Tr}\!\left[Q_u\mathcal J_P^{-1}(Q_u)\right].
$$
The supremum of the conditional likelihood second-moment cumulant at order two over all actions of §856 is $C_\kappa$. It is attained by a finite physical action in the limit of the one-copy experiment, and a constant action attains the moment $\exp(tC_\kappa)$ at time $t$. The reverse likelihood has the same maximal rate. If one starts each copy by measuring the active projection, the rate instead is $4\pi+\pi^2/(\kappa(1-\pi))$. At fixed faithful $P$ the difference is strict exactly when $[P,Q_u]\ne0$.

*Proof.* For one rate triple the cumulant integrand is $(b-a)^2/a$, with continuous representation $m(e^\ell-1)^2/\ell^2$ on the action closure. Let $H=\pi\operatorname{Tr}(Q_u\Gamma)$ and $A_*=\kappa\operatorname{Tr}(P\Gamma)+D$. Then
$$
\frac{(b-a)^2}{a}
 =\frac{H^2(2\delta+1)^2}{A_*+H\delta^2}
 \le4H+\frac{H^2}{A_*}.
$$
For $H>0$ equality holds at $\delta=2A_*/H$. The upper bound is maximized at $D=0$. The zero signal case contributes zero.

Put $L=\mathcal J_P^{-1}(Q_u)$. For any positive effect $\Gamma$,
$$
|\operatorname{Tr}(Q_u\Gamma)|^2
 =|\operatorname{Re}\operatorname{Tr}(P L\Gamma)|^2
 \le\operatorname{Tr}(P\Gamma)\operatorname{Tr}(P L\Gamma L).
$$
Sum over the action and use $\int\Gamma\,d\mu\le I$. The result is at most $C_\kappa$, since $\operatorname{Tr}(PL^2)=\operatorname{Tr}(Q_uL)$. The spectral projections of $L$ form a complete tail decomposition and make the last Cauchy–Schwarz step an equality. Give each its optimizing displacement, omitting its contribution if $H=0$. The physical construction in §856 and shrinking to strict slack approximate this action. Constant repetition of the limiting action gives the stated exponential moment. The relabeling $\delta\mapsto-1-\delta$ exchanges $a,b$ and proves the reverse statement.

After an active-sector measurement, the inactive state is identical under both hypotheses, and the only tail direction available in the active block is $u$. The one-dimensional resource version of the same rate proof gives its claimed optimum with background $\kappa\langle u,Pu\rangle$ and signal $\pi$. If the two rates agree, the binary tail measurement $(Q_u,I-Q_u)$ must attain the SLD inequality above. Its contribution from $I-Q_u$ on the left vanishes, so equality forces $(I-Q_u)L=0$ by faithfulness. Thus $L$ is a scalar multiple of $Q_u$, and $Q_u=\mathcal J_P(L)$ forces $P$ to commute with $Q_u$. Conversely, in that commuting case the binary measurement attains the bound. $\square$

**Theorem 858.2 (Continuous interpolation of critical feedback).** At fixed faithful $P,u,v$ and $N\Delta_s\to\lambda\in(0,\infty)$, the optimal limiting Bayesian value of Theorem 857.1 is continuous and nonincreasing in $\kappa\in(0,\infty)$. At $\kappa\downarrow0$ it tends to the pure-pair value of Theorem 851.2. At $\kappa\to\infty$ it tends to the Gaussian value with log likelihood means $\mp2\lambda$ and variance $4\lambda$ from Theorem 854.1. The two endpoint limits and continuity are uniform over priors, and the fixed positive-size power has the same continuity and endpoints.

*Proof.* If $0<\kappa_1<\kappa_2$, any rate pair at $\kappa_2$ is obtained at $\kappa_1$ by replacing $D$ with $D+(\kappa_2-\kappa_1)\operatorname{Tr}(P\Gamma)$. This preserves the triple, hence $\mathcal K_{\kappa_2}\subseteq\mathcal K_{\kappa_1}$ after closure. Every feasible control at the larger background is therefore feasible at the smaller one, proving monotonicity.

For any sequence $\kappa_j\to\kappa_*$ in the compactified interval, choose $s_j\downarrow0$ so small that $r_j=\kappa_j s_j^2\to0$ and the physical optimal Bayesian value at $N_j$ copies differs by at most $1/j$ from its limiting value for $\kappa_j$. This choice uses Theorem 857.1 on the auxiliary sequence for each fixed $\kappa_j$, with $N_j$ chosen on the scale $N_j\pi s_j^2\to\lambda$. We can also require $|N_j\Delta_{s_j}-\lambda|\le1/j$ by taking $s_j$ smaller if needed. If $0<\kappa_*<\infty$, Theorem 857.1 applies to this diagonal sequence and identifies its limit as the value for $\kappa_*$. If $\kappa_*=0$, then $r_j=o(\pi s_j^2)$ and Theorem 852.1 applies. If $\kappa_*=\infty$, then $s_j^2=o(r_j)$ and Theorem 854.1 applies. The null and alternative likelihood tilt in all three comparisons identifies the Bayesian value for arbitrary priors. For the Gaussian endpoint, the proof of Theorem 854.1 gives the asserted distributional limits with uniformly integrable likelihood ratios, so it gives all priors by thresholding. Every Bayesian value is uniformly Lipschitz in the prior, being the supremum of affine success probabilities with slopes in $[-1,1]$. Thus these limits hold uniformly over priors. The resulting convergence of support functions yields the power claims at each fixed interior size by the decision-set argument in §857. $\square$

**Proposition 858.3 (Fourth-moment affinity bound without a remainder).** In Lemma 855.1 one may take $f-c_s\ge c\mathbb E_0|L-1|^4$ for a constant uniform over all small $s$ on the critical scale.

*Proof.* Use the matrices $X,Y$ of Lemma 855.1 and let $T=A^{-1/2}U_s A^{1/2}$ so $Y=XT$. Write $U_s=I+(t_s-1)\Pi+sJ$, where $t_s=\sqrt{1-s^2}$ and $J^2=-\Pi$. Put $E=A^{-1/2}\Pi A^{1/2}$ and $K=A^{-1/2}J A^{1/2}$. The norm of $E$ is bounded because $\Pi$ preserves environment labels. The norm of $sK$ is bounded by the critical scaling. For $L>0$ with $L\ne1$ the exact resolvent is
$$
(T-LI)^{-1}
=\frac{I-E}{1-L}
 +\frac{(t_s-L)E-sK}{(t_s-L)^2+s^2}.
$$
Indeed the active and complementary projections are $E,I-E$, and $K^2=-E$. The active denominator equals $(1-L)^2+2L(1-t_s)$ and is at least $(1-L)^2$. As $L$ lies in a compact positive interval, the resolvent norm is at most $C/|1-L|^2$. From $Y-LX=X(T-LI)$ and $\|X\|_2^2=p$ we obtain $\|Y-LX\|_2^2\ge cp|L-1|^4$. The same inequality is trivial at $L=1$. Apply the affinity identity of Lemma 855.1 and sum over outcomes. $\square$

## 追加锚（本行以下为增补区）

## 859. Strict improvement over the Gaussian endpoint

**Theorem 859.1 (The critical curve lies strictly above the Gaussian curve).** For every finite $\kappa>0$, every $\lambda>0$ and every nondegenerate prior, the critical adaptive value of Theorem 857.1 is strictly larger than the Gaussian endpoint value in Theorem 858.2. The same strict inequality holds for the optimal power at each fixed interior size.

*Proof.* Put $t=\lambda/\pi$ and $x_*=\log(p_0/p_1)$. The Gaussian action with variance rate $4\pi$ is feasible by taking $\Gamma=Q_u$, $D=0$ and letting the displacement tend to infinity. It gives a Gaussian null increment of mean $-2\pi h$ and variance $4\pi h$ over any block of length $h$. A second feasible action with $\Gamma=Q_u$, $D=0$ and displacement zero gives two positive rates $a=\kappa(1-\pi)$ and $b=a+\pi$. Its null log likelihood is a Poisson process of rate $a$ with positive jump $\ell=\log(b/a)$ and deterministic drift $-(b-a)$.

Take $0<h<t$ small and keep the Gaussian action until time $t-h$. Consider initial log likelihood for the last block in the fixed interval $I=[x_*-3\ell/4,x_*-\ell/2]$. If the last block uses the Poisson action and it has exactly one jump, then the final log likelihood exceeds $x_*+\ell/8$ for $h(b-a)\le\ell/8$. The Bayesian terminal payoff is always at least $p_0$. This one-jump event therefore gives an excess above $p_0$ of at least $a h e^{-ah}p_0(e^{\ell/8}-1)$ uniformly on $I$. Under a Gaussian last block, an excess is possible only when its increment is at least $\ell/2$. Cauchy–Schwarz with the bounded exponential second moment and the Gaussian tail shows that the expected excess is $O(\exp(-c/h))$ uniformly on $I$. For small $h$ the Poisson block is strictly better throughout $I$.

The initial Gaussian action assigns positive null probability to $I$. Choose the Poisson action on that event and keep the Gaussian action otherwise. This is a two-block protocol in Theorem 857.1 and strictly improves the all-Gaussian Bayesian value.

The critical set of decision probabilities contains the Gaussian set because the Gaussian action is feasible. Suppose their concave upper power envelopes agreed at some interior size. A supporting slope of the critical envelope there is finite and positive. Finiteness holds at interior points. A zero slope would force the envelope to plateau at power one by monotonicity and the constant-rejection decision at size one, which is ruled out at each smaller size by the reverse moment bound of §855 or Proposition 858.1. The common point would then give equality of the two support values for that positive slope, contradicting the strict Bayesian improvement for the corresponding prior. $\square$

## 追加锚（本行以下为增补区）

## 860. A larger small-population range for the exact tangent bound

Use the qubit and environment data of §837 and write $a=\lambda_{\min}(P)$, $b=1-a$, $D=\log(b/a)$ and $\gamma=\operatorname{Tr}(P^2Q_1)/\operatorname{Tr}(PQ_1)$.

**Lemma 860.1 (A uniform Schur estimate for $D\ge14$).** For $D\ge14$ the pair matrix $S$ of §838 satisfies, in the orientation $x\ge y$,
$$
S\le C+\frac{9a}{10}\,x\operatorname{diag}(1,0),\qquad
C=\operatorname{diag}((ax+by)/2,(bx+ay)/2).
$$
If $\lambda=|\log(x/y)|$ is less than $8$, the comparison holds with no added diagonal term.

*Proof.* The estimates of §845 cover the complement of $D-8\le\lambda\le D+6$. On that band use $x=1$, $y=e^{-\lambda}$ by homogeneity. Then $\lambda\ge6$ and $b>999/1000$. Write $w=\sqrt y$. The logarithmic-mean formula for $m_1$ gives
$$
\frac{\lambda m_1}{w}=\lambda\sqrt{ab}\,
  \frac{\sinh((D-\lambda)/2)}{(D-\lambda)/2}
 \le 20e^{-7}\frac{\sinh4}{4}<\frac18 .
$$
Use the continuous value at $D=\lambda$. The bound follows because $(D+6)e^{-D/2}$ decreases for $D\ge14$, $\sqrt{ab}\le e^{-D/2}$ and $\sinh t/t$ increases for $t\ge0$. The identity $\lambda l A_1=(1-w)(a+bw)$ shows $\lambda l A_1\ge(1-w)bw$ and $w<1/20$. Hence $v_1=m_1-lA_1<0$. Also
$$
|v_1|\le\begin{cases}
w/\lambda&\lambda\le D,\\
(102/100)w/\lambda&\lambda\ge D.
\end{cases}
$$
For the first bound use $a\le b w^2$. For the second use $a/w\le e^{-(D-6)/2}\le e^{-4}<2/100$.

The exact formula $m_2=(b-ay)/(D+\lambda)$ gives
$$
\lambda d\ge D/(D+\lambda)-y-\lambda m_1 .
$$
For $\lambda\le D$, the error $y+\lambda m_1$ is less than $1/400+1/160$. As $D/(D+\lambda)\ge1/2$, it follows that
$$
\frac1{\lambda d}\le\frac{102}{100}(1+\lambda/D).
$$
For $\lambda\ge D$, use $y<10^{-6}$ and $\lambda m_1<1/8000$ to obtain $\lambda d>41/100$. In both cases $|v_1|/d<1$. By $v_1+v_2=-d$ we have
$$
|S_{12}|=|v_1|\bigl|1-|v_1|/d\bigr|\le|v_1|,
\qquad S_{22}=l-m_1+2v_1+v_1^2/d\le l.
$$
In particular $C_{22}-S_{22}\ge b/2-1/\lambda>0$.

The loss on the first diagonal in the Schur complement is bounded by $U y$, where one can take
$$
U=\begin{cases}
 \dfrac{102}{100}(1/\lambda+1/D)
       +\dfrac{1}{\lambda^2(b/2-1/\lambda)}
   &\lambda\le D,\\[6pt]
 \dfrac{(102/100)^2}{(41/100)\lambda}
       +\dfrac{(102/100)^2}{\lambda^2(b/2-1/\lambda)}
   &\lambda\ge D .
\end{cases}
$$
This bounds $v_1^2/d+|S_{12}|^2/(C_{22}-S_{22})$. When $6\le\lambda<8$, the first line gives $U<327/1000$ by its maximum at $\lambda=6$, $D=14$, $b=999/1000$. Also $D-\lambda\ge6$, so $m_1\le by/6$ and $C_{11}-m_1\ge by/3>Uy$. This proves the comparison with no added diagonal term. When $8\le\lambda\le D$, the first line at $\lambda=8$, $D=14$, $b=999/1000$ gives $U<243/1000$. For $\lambda\ge D$, the second line at $\lambda=14$, $b=999/1000$ gives $U<1/5$.

It remains to pay at most $(243/1000)y$ in the Schur complement. As in §847, $C_{11}-m_1\ge(\sqrt a-\sqrt{by})^2/3$. With $u=243/1000$, completion of the square gives
$$
uy-\frac{(\sqrt a-\sqrt{by})^2}{3}
 \le\frac{au}{b-3u}<\frac{9a}{10}.
$$
This gives the first diagonal surcharge. Restoring the factor $x$ proves the assertion. $\square$

**Corollary 860.2 (Separated-angle tangent coefficient below six).** At fixed retained data as in §837 with $D\ge14$, the supremum of the positive-loss limiting score over every finite faithful environment and all physical tangents is at most
$$
2+4\gamma+\frac{18a}{5}\ \le\ 6-\frac{2a}{5}.
$$

*Proof.* Use the same Hermitian contraction in the dual of §837 for both terms. The arithmetic pair weights contribute at most $1/2$ to the dual as in Theorem 847.2. The sum of the added terms in Lemma 860.1 is at most $9a/10$, since opposite orientations exchange the off-diagonal entries and the rows of the contraction block have squared norm at most one. The coherence cost is at most $\gamma$. Multiply the resulting bound by four and use $\gamma\le b$. $\square$

## 追加锚（本行以下为增补区）

## 861. A rational certificate for the remaining one-sided comparison above eleven

**Lemma 861.1 (Uniform tangent comparison for $D\ge11$).** In the notation and orientation of Lemma 860.1, if $D\ge11$ then
$$
S\le C+\frac{49a}{50}\,x\operatorname{diag}(1,0).
$$
Consequently the supremum of the separated-angle tangent score is at most $6-2a/25$ at these retained populations.

*Proof.* Use §845 off the band $D-8\le\lambda\le D+6$ and normalize $x=1$, $y=e^{-\lambda}$ on the band. Put $w=\sqrt y$, $g(z)=(1-e^{-z})/z$ for $z>0$ with $g(0)=1$, and $\rho=49/50$. In this proof $b>999/1000$. When $\lambda\le D$, write $t=D-\lambda$ so $m_1=by g(t)$, $0\le t\le8$, and define the signed coefficient $Q=-\lambda v_1/w$. Then
$$
Q=b[(1-w)(1+w e^{-t})-\lambda w g(t)],
\qquad
\lambda d\ge D/(D+\lambda)-y-\lambda m_1.
$$
If $Q>0$ and $Q w<\lambda d$, the identities in §860 imply
$$
S_{22}\le l-|v_1|,\qquad
|S_{12}|=|v_1|(1-|v_1|/d).
$$
For the target surcharge $\rho a$, the available first diagonal after subtracting $m_1$, divided by $y$, is
$$
b\big[(\rho+1/2)e^{-t}+1/2-g(t)\big].
$$
This is at least $b\rho/(1+3\rho)$ by the logarithmic-mean deficit inequality of §847 and completion of the square. The bracket is increasing for $t\ge3$, since its derivative is positive exactly when $e^t>(\rho+1/2)t^2+t+1$. The last inequality and its first two derivative comparisons follow at $t=3$ from $e^3>20$ and then persist.

For $3\le\lambda\le10$ use the $448$ intervals $[L,U]$ given by $L=3+j/64$, $U=L+1/64$, $0\le j<448$. Set $T=11-U$. The bounds on each interval are
$$
\begin{aligned}
d_-&=\frac{11}{11+U}-w_{\max}^2(1+U g(T)),&
d_+&=1-\frac{998}{1000}\frac{L}{2L+8},\\
Q_-&=b_0(1-w_{\max}-U w_{\max}g(T)),&
Q_+&=1-w_{\min}(1-e^{-T}+L g(8)),\\
H_-&=b_0/2-g(L)+Q_-w_{\min}/U,\qquad
& b_0&=999/1000,\quad w_{\min}=e^{-U/2},\quad w_{\max}=e^{-L/2}.
\end{aligned}
$$
Here $d_-\le\lambda d\le d_+$, $Q_-\le Q\le Q_+$ and $H_-\le C_{22}-S_{22}$. For the upper bound on $\lambda d$ use $b-ay>998/1000$ and $D+\lambda\le2\lambda+8$. The lower bounds $Q_->0$ and $Q_+w_{\max}<d_-$ justify the preceding sign conditions. Thus the total first-diagonal Schur loss divided by $y$ is at most
$$
\frac{Q_+^2}{L d_-}
+\frac{Q_+^2(1-Q_- w_{\min}/d_+)^2}{L^2 H_-}.
$$
The following rational calculation verifies the sign conditions and bounds this loss by $999/1000$ of the available lower budget on every interval. It uses only the positive exponential series and a geometric bound on its remaining terms.

```python
from fractions import Fraction as Q

def exp_minus(z):
    term = partial = Q(1)
    for i in range(1, 33):
        term *= z / i
        partial += term
    remainder = term * z / 33 / (1 - z / 34)
    return 1 / (partial + remainder), 1 / partial

def g_bounds(z):
    lower, upper = exp_minus(z)
    return (1 - upper) / z, (1 - lower) / z

b0, rho = Q(999, 1000), Q(49, 50)
g8_lo, _ = g_bounds(Q(8))
for j in range(448):
    L = 3 + Q(j, 64)
    U = L + Q(1, 64)
    T = 11 - U
    w_min, _ = exp_minus(U / 2)
    _, w_max = exp_minus(L / 2)
    t_lo, t_hi = exp_minus(T)
    _, gT_hi = g_bounds(T)
    _, gL_hi = g_bounds(L)
    d_lo = 11 / (11 + U) - w_max**2 * (1 + U * gT_hi)
    d_hi = 1 - Q(998, 1000) * L / (2 * L + 8)
    q_lo = b0 * (1 - w_max - U * w_max * gT_hi)
    q_hi = 1 - w_min * (1 - t_hi + L * g8_lo)
    margin = b0 / 2 - gL_hi + q_lo * w_min / U
    assert d_lo > 0 and 0 < q_lo <= q_hi and margin > 0
    assert q_hi * w_max < d_lo
    ratio = q_lo * w_min / d_hi
    loss = q_hi**2 / (L * d_lo)
    loss += q_hi**2 * (1 - ratio)**2 / (L**2 * margin)
    if T >= 3:
        budget = b0 * ((rho + Q(1, 2)) * t_lo + Q(1, 2) - gT_hi)
    else:
        budget = b0 * rho / (1 + 3 * rho)
    assert loss < Q(999, 1000) * budget
```

For $\lambda\ge10$ and $\lambda\le D$, $m_1\le by$, $Q\in(0,1]$, and $y+\lambda m_1\le11e^{-10}$. Hence $(\lambda d)^{-1}\le(1002/1000)(1+\lambda/D)$ and $|v_1|/d<1$. The same Schur loss divided by $y$ is at most
$$
\frac{1002}{1000}(1/\lambda+1/D)+\frac1{\lambda^2(b/2-1/\lambda)}
<\frac{22}{100}.
$$
This is below the uniform budget $b\rho/(1+3\rho)$.

For $D\le\lambda\le D+6$, write $t'=\lambda-D$. In this case $m_1=a g(t')$. Also $\lambda m_1/w\le17e^{-11/2}\sinh(3)/3<1/4$, while $\lambda l A_1\ge b(1-w)w$. Thus $v_1<0$. Since $\lambda g(6)>1$, subtracting $\lambda m_1$ from $\lambda l A_1\le a+w$ gives $\lambda|v_1|\le w$. The estimate for $\lambda d$ still holds, with $y+\lambda m_1\le18e^{-11}$. Since $D/(D+\lambda)\ge11/28$, now $(\lambda d)^{-1}\le(1001/1000)(1+\lambda/D)$ and again $|v_1|/d<1$. The analogous Schur loss is less than $(21/100)y$, below the uniform budget $yb\rho/(1+3\rho)$ from completion of the square. This concludes the comparison in every case.

Finally apply the ordered-pair summation of Corollary 860.2 with the new surcharge $\rho a$. The limiting score is bounded by $2+4\gamma+4\rho a\le6-2a/25$. $\square$

## 追加锚（本行以下为增补区）

## 862. The shared contraction on the intermediate retained spectrum

Use the data of §837, with $a=p_0<b=p_1$, $D=\log(b/a)$, and choose phases so that $q_{01}/\eta=q_{10}/\eta=1$. Set
$$
r=Pv/\sqrt{\langle v,Pv\rangle},\qquad
\gamma=\|r\|^2,\qquad e=r/\sqrt\gamma,\qquad E=|e\rangle\langle e|,
\qquad
B_*=\frac P2+rr^*+\frac{1-\gamma}{2} I+\frac{Q_0-E}{12}.
$$
The trace of $B_*$ is $3/2$ and $B_*-rr^*\ge P/4$. Indeed $rr^*\le P$ by weighted Cauchy–Schwarz. For $\gamma\ge1/3$ use $E/12\le P/(12\gamma)\le P/4$. For $\gamma<1/3$ the scalar reserve dominates $E/12$.

**Theorem 862.1 (A common matrix majorant through the intermediate populations).** Suppose $7\le D\le11$. For any pair of positive environment weights $x,y$ and any complex retained matrix $Z$,
$$
\begin{aligned}
\sum_{i,k}M_{ik}|Z_{ik}|^2
&+\frac{\big|\sum_{i\ne k}\overline{Z_{ik}}(M_{ik}-lA_{ik})\big|^2}{d}
+y|\langle u,Zr\rangle|^2+x|\langle r,Zu\rangle|^2\\
&\le x\operatorname{Tr}(B_*ZZ^*)+y\operatorname{Tr}(B_*Z^*Z).
\end{aligned}
$$
Here $M_{ik},l,A_{ik},d$ are the pair coefficients of §837.

*Proof.* By homogeneity and simultaneous reversal of the environment pair and adjoint of $Z$, take $x=1$, $y=e^{-\lambda}$. First let $\lambda\ge21$. Then $s_0=\lambda-D\ge10$. The proof of Proposition 845.2 improves the source-pair estimate there to
$$
\|C^{-1/2} S C^{-1/2}\|
\le\frac{2}{s_0}
 +2\left[\sqrt{\frac1{2s_0}+\frac2{s_0(s_0-2)}}+
           \sqrt{\frac{4e^{-s_0}s_0}{s_0-2}}\right]^2 <\frac12,
$$
where $C=\operatorname{diag}((a+by)/2,(b+ay)/2)$. Each displayed term decreases for $s_0\ge10$. At $s_0=10$ the two terms under square roots are bounded by $(11/40)^2$ and $(1/50)^2$. The retained diagonal terms are $p_i l$, and $l\le(1+y)/4$. The entire source and contrast form is therefore bounded by $x\operatorname{Tr}(PZZ^*)/4+y\operatorname{Tr}(PZ^*Z)/4$. The two coherent terms use at most the same two trace terms with $rr^*$ in place of $P/4$. The inequality follows from $B_*-rr^*\ge P/4$.

For $0\le\lambda\le21$ put $N=1+y$ and normalize
$$
\mu=l/N,\quad m_1=M_{01}/N,\quad m_2=M_{10}/N,\quad d_0=\mu-m_1-m_2,\quad
w=\mu A_{01}-m_1,\quad V=4w(d_0-w)/d_0 .
$$
We have $d_0>0$ by the strict logarithmic-mean inequality of §837. Since $A_{01}+A_{10}=1$, the normalized source and contrast form equals
$$
\sum_{i,k}\mu A_{ik}|Z_{ik}|^2-\frac V4|Z_{01}-Z_{10}|^2 .
$$
This follows by expanding the single contrast square, whose two coefficients before division by $d_0$ are $-w$ and $-(d_0-w)$.

Choose the real eigenbasis phases and the sign of $u$ so $v=(\cos\vartheta,\sin\vartheta)$ and $u=(-\sin\vartheta,\cos\vartheta)$. Put $T=e^\mathsf T v>0$ and $C_0=e^\mathsf T u$. Let $S_0$ be the real reflection interchanging $e$ and $u$, set $K_0=(E-Q_0)/T$ and $J=S_0K_0$. The ordered basis $(I,S_0,K_0,J)$ is Frobenius orthogonal with each squared norm two. Define
$$
\begin{gathered}
\kappa=(1-y)/N,\quad H=1/2-\mu,\quad h=\tanh(\lambda/4),
\quad \beta=\kappa/2-\mu h,\quad t=1-\gamma,\\
U=t+H,\quad L_0=1+H,\quad
A_0=H(2\gamma-1)+\gamma-1/6,\quad
F_0=\kappa/6-\beta(2\gamma-1),\quad K_1=\kappa\gamma+\beta .
\end{gathered}
$$
In this basis the matrix of the right side minus the left side, divided by $N$, is
$$
\begin{pmatrix}
U+\gamma T^2 & H C_0 & A_0 T & \kappa\gamma T C_0\\
H C_0 & U & 0 & F_0 T\\
A_0 T & 0 & L_0 & K_1 C_0\\
\kappa\gamma T C_0 & F_0 T & K_1 C_0 & U+\gamma C_0^2+V
\end{pmatrix}.
$$
For verification, in the original real basis $(I,\operatorname{diag}(1,-1),X,\operatorname{diag}(1,-1)X)$ with $X$ the coordinate exchange, the $P/2$ arithmetic cost minus the normalized source form has diagonal $(H,H,H,H+V)$ and off-diagonal entries $(a-b)H$ in position $12$ and $(a-b)\beta$ in position $34$. Changing basis uses $(a-b)(S_0)_{00}=C_0$ and $(a-b)(K_0)_{00}=(2\gamma-1)T$, which follow from the coordinates of $e,u,v$. For $Z=zI+h_0 S_0+k K_0+jJ$, the coherent slack from $rr^*$ is
$$
\gamma\left(|Tz+k+C_0j|^2+y|Tz+k-C_0j|^2\right)/N .
$$
The shift of the arithmetic cost is from $Q_0-E=-TK_0$. Expanding these three contributions and the scalar reserve gives the displayed matrix. The real entries represent the Hermitian quadratic form on complex coefficient vectors as well.

Take the Schur complement of the positive diagonal block $\operatorname{diag}(U,L_0)$ and put
$$
\begin{aligned}
Q&=L_0-A_0^2/L_0,& J_0&=U-F_0^2/U+V,\\
J_1&=L_0-K_1^2/L_0+V,& R_0&=\kappa\gamma-HF_0/U-A_0K_1/L_0.
\end{aligned}
$$
Its remaining entries are $(U-H^2/U)C_0^2+QT^2$, $J_0T^2+J_1C_0^2$, and $R_0TC_0$ off the diagonal. Because $U>H\ge0$ and $T^2+C_0^2=1$, the inequalities $Q>0$, $J_0>0$, $QJ_1-R_0^2>0$ suffice. They contain only $D,\lambda,t$ with $7\le D\le11$, $0\le\lambda\le21$, and $a\le t\le b$. The last constraint follows because $\gamma$ is a weighted average of $a,b$.

The exact interval replay below verifies all three inequalities throughout that domain. Two cancellations used in the replay can be checked directly. Write $z=\sqrt y$ and $K_1-L_0=-3(1-\kappa)/2+2\mu z/(1+z)-\kappa t$. Then
$$
\begin{aligned}
J_1&=3(1-\kappa)+2\kappa t+4\mu a h-4m_1
         -(K_1-L_0)^2/L_0-4w^2/d_0,\\
R_0&=\frac{\mu(\kappa-h)-\kappa t}{6L_0}
       +t[-2\beta+F_0/U+(1+2H)K_1/L_0].
\end{aligned}
$$
The expression $\kappa-h=2z(1-z)/[(1+z)(1+y)]$ avoids subtracting two near-unit quantities. The replay also uses $\kappa^2\le6H$, obtained from $\operatorname{atanh}\kappa\ge\kappa/(1-\kappa^2/3)$ termwise in the power series and $\mu=\kappa/(2\operatorname{atanh}\kappa)$. The identity extends to $\lambda=0$ by continuity. The replay uses endpoints in units of $2^{-90}$, Taylor remainder bounds and integer outward rounding. Each subdivision covers its parent box. It terminates with $4446$ accepted terminal boxes.

```python
from fractions import Fraction
from functools import lru_cache

Q = 1 << 90


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    def __add__(self, other):
        if isinstance(other, int):
            other = point(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, int):
            other = point(other)
        products = (
            self.lo * other.lo, self.lo * other.hi,
            self.hi * other.lo, self.hi * other.hi,
        )
        return Interval(min(products) // Q, -(-max(products) // Q))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, int):
            other = point(other)
        assert other.lo > 0
        return self * Interval(Q * Q // other.hi, -(-Q * Q // other.lo))

    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        hi = max(self.lo**2, self.hi**2)
        return Interval(lo // Q, -(-hi // Q))


def point(n):
    return Interval(n * Q)


ONE = point(1)
HALF = ONE / 2


@lru_cache(maxsize=200000)
def exp_endpoint(z):
    if z < 0:
        return ONE / exp_endpoint(-z)
    # Taylor on [0,1/16], then undo the range reduction.
    n = max(0, (16 * z // Q).bit_length())
    x = Interval(z) / (1 << n)
    term = partial = ONE
    for j in range(1, 21):
        term = term * x / j
        partial = partial + term
    tail = term * x / 21 * 2
    out = Interval(partial.lo, partial.hi + tail.hi)
    for _ in range(n):
        out = out.square()
    return out


def exp_interval(x):
    return Interval(exp_endpoint(x.lo).lo, exp_endpoint(x.hi).hi)


@lru_cache(maxsize=100000)
def g_endpoint(z):
    # g(z)=int_0^1 exp(-zt)dt is decreasing for all real z.
    if abs(z) < Q // 64:
        x = Interval(-z)
        term = partial = ONE
        for j in range(1, 13):
            term = term * x / (j + 1)
            partial = partial + term
        tail = (max(abs(term.lo), abs(term.hi)) * abs(z)) // Q + 2
        return Interval(partial.lo - tail, partial.hi + tail)
    if z > 0:
        return (1 - exp_endpoint(-z)) / Interval(z)
    return (exp_endpoint(-z) - 1) / Interval(-z)


def g_interval(x):
    return Interval(g_endpoint(x.hi).lo, g_endpoint(x.lo).hi)


@lru_cache(maxsize=100000)
def source_bounds(dlo, dhi, llo, lhi):
    D = Interval(dlo, dhi)
    lam = Interval(llo, lhi)
    odds = exp_interval(-D)
    a = odds / (1 + odds)
    b = 1 - a
    root_y = exp_interval(-lam / 2)
    y = exp_interval(-lam)
    denom = 1 + y
    # Using 1/(1+y) and its decreasing counterpart preserves positivity.
    kappa = (1 - y) / denom
    kappa.lo = max(0, kappa.lo)
    # mu=tanh(lambda/2)/lambda decreases with lambda.
    mu_min = g_endpoint(lhi) / (1 + exp_endpoint(-lhi))
    mu_max = g_endpoint(llo) / (1 + exp_endpoint(-llo))
    mu = Interval(mu_min.lo, mu_max.hi)
    H = HALF - mu
    H.lo = max(H.lo, (kappa.square() / 6).lo, 0)
    m1 = a * g_interval(lam - D) / denom
    m2 = b * g_interval(lam + D) / denom
    d = mu - m1 - m2
    if d.lo <= 0:
        return None
    w = mu * ((a + b * root_y) / (1 + root_y)) - m1
    V = 4 * w * (d - w) / d
    alternative = d - (2 * w - d).square() / d
    V = Interval(max(V.lo, alternative.lo), min(V.hi, alternative.hi))
    th = (1 - root_y) / (1 + root_y)
    beta = kappa / 2 - mu * th
    return a, b, kappa, H, beta, V, root_y, y, mu, m1, w, d, th


def test_box(box):
    dlo, dhi, llo, lhi, tlo, thi = box
    tb = source_bounds(dlo, dhi, llo, lhi)
    if tb is None:
        return False, box
    a, b, kappa, H, beta, V, root_y, y, mu, m1, w, d, th = tb
    tlo, thi = max(tlo, a.lo), min(thi, b.hi)
    if tlo > thi:
        return True, box
    box = dlo, dhi, llo, lhi, tlo, thi
    t = Interval(tlo, thi)
    gamma = 1 - t
    U = t + H
    L0 = 1 + H
    A = H * (2 * gamma - 1) + gamma - ONE / 6
    F = kappa / 6 - beta * (2 * gamma - 1)
    K = kappa * gamma + beta
    q = L0 - A.square() / L0
    j0 = U - F.square() / U + V
    j1 = L0 - K.square() / L0 + V
    rem = kappa * gamma - H * F / U - A * K / L0
    # In J1, the terms linear in the root of the environmental ratio cancel.
    one_minus_kappa = 2*y/(1+y)
    gap_K = -3*one_minus_kappa/2 + 2*mu*root_y/(1+root_y) - kappa*t
    tight_j1 = 3*one_minus_kappa + 2*kappa*t + 4*mu*a*th - 4*m1
    tight_j1 = tight_j1 - gap_K.square()/L0 - 4*w.square()/d
    j1 = Interval(max(j1.lo,tight_j1.lo), min(j1.hi,tight_j1.hi))
    kappa_minus_th = 2 * root_y * (1-root_y) / ((1+root_y)*(1+y))
    tight_rem = (mu*kappa_minus_th-kappa*t)/(6*L0)
    tight_rem = tight_rem + t*(-2*beta + F/U + (1+2*H)*K/L0)
    rem = Interval(max(rem.lo,tight_rem.lo), min(rem.hi,tight_rem.hi))
    return q.lo > 0 and j0.lo > 0 and (q*j1 - rem.square()).lo > 0, box


def midpoint(lo, hi):
    return (lo + hi) // 2


def split(box):
    dlo, dhi, llo, lhi, tlo, thi = box
    # Use a relative scale in the angular reserve and in the near-equal ratio.
    weights = (
        Fraction(dhi-dlo, Q),
        Fraction(lhi-llo, max(Q//16, llo)),
        Fraction(thi-tlo, max(Q//8, tlo)),
    )
    index = 2 * max(range(3), key=weights.__getitem__)
    split_point = midpoint(box[index], box[index+1])
    assert box[index] < split_point < box[index+1]
    return (
        (*box[:index+1], split_point, *box[index+2:]),
        (*box[:index], split_point, *box[index+1:]),
    )


stack = [(7 * Q, 11 * Q, 0, 21 * Q, 0, Q)]
count = 0
terms = 0
while stack:
    count += 1
    proved, box = test_box(stack.pop())
    if proved:
        terms += 1
    else:
        stack.extend(split(box))
    assert count < 100000
print("All boxes certified. Terminal boxes:", terms, "visits:", count, flush=True)
```

This proves the matrix inequality on the compact range and on the analytic tail. $\square$

## 863. Consequences for the physical tangent and for bounded conditioning

**Corollary 863.1 (Coefficient six throughout the separated-angle tangent).** For all faithful distinct retained qubit spectra and separated retained angles in §837, every positive-loss tangent on any finite faithful environment obeys
$$
\lim_{q,t\downarrow0}\frac{\|A-\mathcal R_B(P)\|_1^2}{\Delta}\le6 .
$$

*Proof.* For $7\le D\le11$, apply Theorem 862.1 to the retained block $Z=W^{mn}$ of a Hermitian contraction. For opposite orientations the two coherent terms exchange by adjoint. Summing all ordered pairs and dividing by two gives exactly the source, contrast and coherent terms of $\mathcal D$ in §837. The right side becomes $\operatorname{Tr}((B_*\otimes\tau)W^2)\le3/2$ because $B_*\ge0$. Theorem 837.2 gives the bound. The regime $D\ge11$ follows from §861. For $D\le7$ the smaller retained eigenvalue satisfies $a\ge1/(1+e^7)>1/1297$. Theorem 829.1 applies to the physical reference-collapse tangent as $q,t\to0$, since the retained source population is fixed and the physical loss is positive and tends to zero. $\square$

**Corollary 863.2 (Full error for regular separated angles at bounded reference condition number).** Keep the hypotheses of Theorem 842.2 on reference collapse, loss, positive source floor and spectral gap, separated retained angle, and the bound $\operatorname{cond}(B_{00}/(1-q))\le R$. Then
$$
\limsup e^2/\Delta\le6 .
$$
The bound also holds for unbounded global reference conditioning when the spectral-window hypotheses of Theorem 843.1 and its condition $\|g\mathcal R(I-g)\|_1=o(\sqrt\Delta)$ apply.

*Proof.* In the proof of Theorem 842.2, the compression, Taylor remainder and trace approximation hold using the spectral and angle hypotheses of that theorem. In the compressed chart the exact tangent energy and residual obey $\|\mathcal T_c\|_1^2\le6\mathcal E_c$ by Corollary 863.1. To justify the inequality directly for any finite chart, take that chart as fixed perturbation data of §837. For positive energy the limiting tangent score is exactly the ratio in question. For zero energy the linear residual vanishes by the completed-square representation in §837. The constant is uniform in the chart, and the Taylor estimates from §842 give $e_c^2\le6\Delta_c+o(\Delta)$ even at smaller compressed loss. The channel preserves both marginals, so $\Delta_c\le\Delta$ and $|e-e_c|=o(\sqrt\Delta)$ as in §842. This proves the bounded-condition assertion. For the spectral-window assertion use the channel and the residual criterion of §843.1, which reduce to the bounded-condition assertion while preserving the leading full recovery error. $\square$

## 追加锚（本行以下为增补区）

## 864. A nonlinearly coherent tail coupled to a regular main window

Let $P$ be a fixed faithful retained qubit with distinct eigenvalues. Let $u,v$ be orthonormal retained vectors at a separated angle as in §837, and put $\pi=\langle v,Pv\rangle$. Use a fixed orthogonal environment sum $G\oplus D$ with faithful densities $\tau$ on $G$ and $\sigma$ on $D$. Let $F,H_0,H_1,K$ be fixed main-window perturbations satisfying all the constraints of §837. Let $J:D\to G$ be arbitrary. Take $t,r,q\downarrow0$, write $h=\sqrt{q/(1-q)}$ and $\kappa=h^2/r$, and let
$$
A=(1-r)(P\otimes\tau+tF)\oplus rP\otimes\sigma .
$$
In retained order $(u,v)$ let the reference be
$$
\frac B{1-q}=\begin{pmatrix}H&th C^*\\ th C &h^2 L\end{pmatrix},
\qquad
\begin{aligned}
H&=(1-r)(\tau+tH_0)\oplus r\sigma,\\
L&=(1-r)(\tau+tH_1)\oplus r\sigma,\\
C&=\begin{pmatrix}(1-r)K&\sqrt{r(1-r)}\,J\\0&0\end{pmatrix}.
\end{aligned}
$$
The retained marginals are $P$ and $Q=(1-q)Q_0+qQ_1$. These are faithful states for small $t$. For $B$, the normalized off-diagonal operator $L^{-1/2}CH^{-1/2}$ has uniformly bounded norm because its range is in $G$. The Schur complement therefore proves positivity after scaling.

For $y>0,z\ge0$, define
$$
I(y,z)=\int_0^\infty\frac{ds}{(1+s)^2(y+zs)} .
$$
In eigenbases with $\tau$ eigenvalues $x_i$ and $\sigma$ eigenvalues $y_j$, set $M_{ij}(\kappa)=J_{ij}/(\sqrt{\kappa x_i}+\sqrt{y_j})$. Denote by $\mathcal E_G,\mathcal T_G$ the main-window energy and residual of Theorem 837.1.

**Theorem 864.1 (Uniform nonlinear expansion with leading cross-window coherence).** With the physical loss and the ordinary Petz residual of §843, one has
$$
\begin{aligned}
\Delta &=t^2\left(\mathcal E_G+\pi\sum_{i,j}|J_{ij}|^2 I(y_j,\kappa x_i)\right)+o(t^2),\\
\mathcal R &=t\begin{pmatrix}
\mathcal T_G & -P|v\rangle\langle u|\otimes\sqrt{\tau}\, M(\kappa)\\
-\big(P|v\rangle\langle u|\otimes\sqrt{\tau}\, M(\kappa)\big)^* &0
\end{pmatrix}+o_1(t).
\end{aligned}
$$
The remainders hold for all relative rates of $q,r,t$. For a finite positive limit of $\kappa$, the matrix $M(\kappa)$ retains a first-order cross-window residual whenever $J\ne0$.

*Proof.* In the following resolvent computations the $v$-tail block is decoupled, and $L_G$ and $C_G$ denote the low main block and the row of $C$ with range in $G$. Put $H_\xi=H+\xi I$, $L_\xi=h^2 L_G+\xi I$ and
$$
D_\xi=L_\xi-t^2h^2 C_GH_\xi^{-1}C_G^* .
$$
We have $C_G^*C_G\le C_1 H$ for a fixed constant $C_1$, hence $C_GH_\xi^{-1}C_G^*\le C_1 I$. Also $L_G$ has a fixed positive floor. Thus $D_\xi\ge(1-C_2t^2)L_\xi$. The resolvent difference for the coupled block and its pinching has high diagonal $t^2h^2H_\xi^{-1}C_G^* D_\xi^{-1}C_GH_\xi^{-1}$, low diagonal $D_\xi^{-1}-L_\xi^{-1}$, and upper off-diagonal $-th H_\xi^{-1}C_G^*D_\xi^{-1}$. Its low diagonal equals
$$
t^2h^2 L_\xi^{-1}C_GH_\xi^{-1}C_G^* L_\xi^{-1}
$$
plus a positive error bounded in Loewner order by $O(t^2)$ times that expression. This follows by expanding the inverse of $I-t^2h^2L_\xi^{-1/2} C_GH_\xi^{-1}C_G^* L_\xi^{-1/2}$.

For the logarithm integrate the resolvent difference with weight one to obtain $\log B^{\rm d}-\log B$ for the pinched reference $B^{\rm d}$. The high source block is bounded above by a constant times $H$. Using $C_G^*C_G\le C_1 H$ and $D_\xi^{-1}\le C_3(h^2+\xi)^{-1}I$, the high diagonal trace is bounded by a constant times
$$
t^2h^2\int_0^\infty \frac1{h^2+\xi}
 \sum_k\frac{\nu_k^2}{(\nu_k+\xi)^2}\,d\xi
=O\big(t^2h^2(1+|\log h|)\big),
$$
where the finitely many eigenvalues $\nu_k$ of $H$ have a uniform upper bound. The source off-diagonal block pairs with the mixed resolvent only on $G$. There the factors are bounded by constants times $(1+\xi)^{-1}$ and $(h^2+\xi)^{-1}$. Replacing the source and the main factors by their values at $t=0$ gives trace error $O(t^2h(1+|\log h|))$ by the resolvent identities. The resulting first-order pairing vanishes. The unperturbed high-to-low source block on $G$ is $(1-r)\langle u,Pv\rangle\tau$. In the $\tau$ eigenbasis its pairing with the linear lower-left resolvent has a common scalar multiplier on $K_{ii}$, because for $a_i=(1-r)x_i$ the substitution $\xi=a_i z$ gives
$$
a_i\int_0^\infty\frac{d\xi}{(a_i+\xi)(h^2a_i+\xi)}
 =\int_0^\infty\frac{dz}{(1+z)(h^2+z)} .
$$
The sum vanishes by $\operatorname{Tr}K=0$.

For the low diagonal divide by $t^2$ and substitute $\xi=h^2z$. The two factors involving $L_G$ now have bounded norm times $(1+z)^{-1}$. With the uniform bound on $C_GH_\xi^{-1}C_G^*$, replacing the source and main-window coefficients by their values at $t=0$ causes $O(t)$ integrated error. The contribution of $K$ converges to $\pi\operatorname{Tr}(K\tau^{-1}K^*)$ by dominated convergence and the trace identity for $D\log_\tau$. The contribution of $J$, paired with the source low block $\pi(1-r)\tau$, is
$$
\pi(1-r)\sum_{i,j}|J_{ij}|^2 I(y_j,\kappa(1-r)x_i).
$$
Replacing $1-r$ by one changes this by $O(r)$ uniformly in $\kappa$. Indeed the two denominators in the integrals are within a multiplicative factor $1/(1-r)$ and all integrals are bounded by $1/y_j$. The pinched logarithm supplies the main BKM expression as in §837, with the factor $1-r$, and the product tail supplies zero. This proves the loss formula.

For the square root integrate the same resolvent difference with weight $-\sqrt{\xi}/\pi_{\rm circ}$, where $\pi_{\rm circ}$ denotes the circle constant. The high diagonal correction has norm $O(t^2)$ because
$$
\|H_\xi^{-1}C_G^*\|^2
 \le C_4\left((1+\xi)^{-2}+r(r+\xi)^{-2}\right)
$$
and $h^2/(h^2+\xi)\le1$. The low diagonal correction after dividing the low row by $h$ also has norm $O(t^2)$, since the factor to integrate is bounded by $C_5 t^2 h\sqrt{\xi}/(h^2+\xi)^2$. In the normalized lower-left row, replacing $D_\xi^{-1}$ by $L_\xi^{-1}$ and the main matrices by their values at $t=0$ gives $O(t^2)$ error. To see the uniformity, bound the resolvent variations relative to $(h^2+\xi)^{-1}$ by $O(t)$ and use
$$
\int_0^\infty \xi^{-1/2}\|C_G H_\xi^{-1}\|\,d\xi=O(1).
$$
The last bound follows by applying the integral to the two column blocks with respective scales $1$ and $\sqrt r$ and floors of order $1$ and $r$. The remaining divided difference in each entry is the coupling divided by the sum of the two square roots of the corresponding diagonal eigenvalues. On $G$ the normalized coefficient converges to the one in §837. From the low main row to the high tail column it gives
$$
\sqrt{1-r}\,J_{ij}/(\sqrt{\kappa(1-r)x_i}+\sqrt{y_j})
=M_{ij}(\kappa)+o(1)
$$
uniformly in $\kappa$. The transposed mixed row carries the extra factor $h$ and contributes $o(t)$.

For the exact product put $S_0=(1-r)\tau\oplus r\sigma$ and $V_0=I\otimes\sqrt{S_0}$. The estimates for $V=Q^{-1/2}\sqrt B$ give
$$
V=V_0+t\big((V_1\oplus0)+X_\kappa\big)+o(t),
\qquad
(X_\kappa)_{GD}=|v\rangle\langle u|\otimes M(\kappa)
$$
in operator norm, where $V_1$ is from §837 and the remaining environment blocks of $X_\kappa$ are zero. Here replacing the main factor $\sqrt{1-r}$ by one costs $o(t)$. Since $V_0^*PV_0=P\otimes S_0$, the linear return is $V_0^*P(V_1\oplus0+X_\kappa)+(V_1\oplus0+X_\kappa)^*PV_0$. The $GG$ return uses $V_1$ alone and combines with the source variation to give $\mathcal T_G$ in the limit. The $GD$ return is $\sqrt{1-r}\,P|v\rangle\langle u|\otimes\sqrt{\tau}M(\kappa)$ and the $DG$ return is its adjoint. The linear $DD$ block vanishes. The remaining quadratic error is $O(t^2)$ in trace norm because dimensions are fixed and $V-V_0=O(t)$. $\square$

**Lemma 864.2 (Tail energy pays the full root coefficient).** For $y>0,z\ge0$,
$$
I(y,z)\ge(\sqrt y+\sqrt z)^{-2}.
$$

*Proof.* For $u=z/y>0$ with $u\ne1$, direct integration gives $yI(y,z)=(1-u+u\log u)/(1-u)^2$. Subtract $1/(1+\sqrt u)^2$ and multiply by $(1-u)^2$. The numerator is $2\sqrt u(1-\sqrt u+\sqrt u\log\sqrt u)$, nonnegative by $x\log x-x+1\ge0$. Continuity covers $u=0,1$. $\square$

**Corollary 864.3 (Coefficient six for the coherent-tail chart).** Along every positive-loss sequence in Theorem 864.1, $\limsup e^2/\Delta\le6$.

*Proof.* For $D_P=\log((1-a)/a)<7$, where $a=\lambda_{\min}(P)$, Theorem 829.1 applies to the full nonlinear family. For $7\le D_P\le11$ the common Hermitian contraction bound of Theorem 862.1 gives the main dual budget $\operatorname{Tr}((B_*\otimes\tau)W_{GG}^2)$ for a Hermitian contraction $W$ on the total space. Here $B_*\ge R_v=|Pv\rangle\langle Pv|/\pi$ and $\operatorname{Tr}B_*=3/2$. When $D_P\ge11$, order each environment pair so $x\ge y$. The surcharge of Lemma 861.1 uses $x|Z_{01}|^2$ in that orientation, which after pairing with its adjoint orientation sums to at most $\sum_{m,n}x_m|W^{mn}_{01}|^2$ for $W_{GG}$. Equal weights can use either orientation, and the diagonal environment pairs have the factor $1/2$ of the ordered-pair sum. This is bounded by the full row sum $\operatorname{Tr}((P_0\otimes\tau)W_{GG}^2)$. The arithmetic terms give the $P/2$ budget as in §838. The main coherence term is bounded by the $R_v$ budget upon enlarging the output projection $Q_0$ to the identity. Thus in this range the main dual budget uses $B_*=P/2+R_v+(49a/50)P_0$. It dominates $R_v$ and has trace $1/2+\gamma+49a/50\le3/2-a/50$, since $\gamma=\operatorname{Tr}R_v\le1-a$.

The half trace pairing of the cross residual with $W$ is bounded in absolute value by
$$
\sqrt{\pi\|M(\kappa)\|_2^2}
\sqrt{\operatorname{Tr}((R_v\otimes\tau)W_{GD}W_{DG})}.
$$
Indeed, apply Hilbert–Schmidt Cauchy–Schwarz to the matrix element $\langle u|W_{DG}P|v\rangle\sqrt{\tau}$ and then enlarge its output projection to the identity. The first factor is bounded by the square root of the tail energy by Lemma 864.2. Apply Cauchy–Schwarz jointly to the main and tail budgets. Their total dual cost is at most
$$
\operatorname{Tr}((B_*\otimes\tau)(W_{GG}^2+W_{GD}W_{DG}))\le3/2
$$
by $W^2\le I$. Trace norm is the supremum over these Hermitian contractions of the full trace pairing. Squaring that pairing multiplies the squared half-trace bound by four. The expansions therefore give the coefficient six whenever the leading loss is bounded below after division by $t^2$.

It remains to consider subsequences where that leading loss tends to zero. Here $\mathcal E_G=0$. The completed-square energy of §837 forces $K=0$, $H_0=H_1=:H_*$ and $F=P\otimes H_*$. Thus for $\tau_t=\tau+tH_*$ the pinched pair is a product pair with common environment density $(1-r)\tau_t\oplus r\sigma$. If $J=0$ the loss is zero. If $J\ne0$, low leading energy tending to zero requires $\kappa\to\infty$, since the tail integrals are strictly positive uniformly for bounded $\kappa$.

In this case the source has zero pairing with the mixed logarithm difference because the only mixed reference coupling joins distinct environment labels. Each diagonal logarithm contribution is nonnegative by the block inverse formula. Its low diagonal is at least the second-order resolvent term, without an error of either sign. In an eigenbasis of $\tau_t$ with eigenvalues $x_i(t)$, the lower bound on the loss is therefore
$$
\pi t^2(1-r)\sum_{i,j}|J_{ij}(t)|^2 I(y_j,\kappa(1-r)x_i(t)).
$$
The eigenvalues $x_i(t)$ stay on a fixed positive compact interval and the squared entries sum to the fixed positive $\|J\|_2^2$. The formula of Lemma 864.2 gives $\Delta\ge c t^2\log(\kappa)/\kappa$ eventually.

The normalized root difference from the pinched root is $O(t/\sqrt\kappa)$ in operator norm on this subsequence. For the mixed row use $\|C_G\|=O(\sqrt r)$ and integrate $t\sqrt r\sqrt\xi/((h^2+\xi)(r+\xi))$, giving $O(t\sqrt r/(h+\sqrt r))$. The high diagonal bound improves to $O(t^2\sqrt r)$ because only the high tail columns couple. On the low diagonal after dividing by $h$ the integral is bounded by a constant times
$$
 t^2 h\int_0^\infty\frac{\sqrt\xi}{(h^2+\xi)^2}\frac{r}{r+\xi}\,d\xi
 \le C t^2 r/h^2 .
$$
Since the pinched return is exactly $A$, the root-product expansion gives $e=O(t/\sqrt\kappa)$. Consequently $e^2/\Delta\to0$ in this degenerating case. This covers all positive-loss subsequences. $\square$

## 追加锚（本行以下为增补区）

## 865. Coherent recovery with a growing tail and a conditioning test

Keep the fixed faithful retained qubit and the fixed separated angle of §864. Write $c=1-r$ and let $D$ be any finite tail space with faithful positive operator $H_D$ of trace $r$. In the states of §864 replace $r\sigma$ by $H_D$ and the upper-right environment block $\sqrt{cr}J$ of $C$ by $J_r\sqrt{H_D}$. The operator $J_r:D\to G$ may vary with all parameters and has uniformly bounded Hilbert–Schmidt norm. The main-window data are fixed. The source and reference have the same retained marginals as before. The Schur estimate follows from the identity $J_r\sqrt{H_D}\,H_D^{-1}\sqrt{H_D}J_r^*=J_rJ_r^*$.

**Theorem 865.1 (Coefficient six uniformly in tail dimension and conditioning).** For the above families, let $t,r,q\downarrow0$ at arbitrary relative rates. Along positive-loss sequences the score satisfies $\limsup e^2/\Delta\le6$. If the main-window energy vanishes, the stronger bound is $4\gamma$ for $\gamma=\|Pv\|^2/\langle v,Pv\rangle$. The stronger bound is sharp at the fixed retained data.

*Proof.* Set $\pi=\langle v,Pv\rangle$ and $h=\sqrt{q/(1-q)}$. In eigenbases of $\tau,H_D$ write $x_i,d_j$ for their eigenvalues and $b_{ij}$ for the entries of $J_r\sqrt{H_D}$. Define the kernel $I$ as in §864, and put
$$
M_{ij}=\frac{b_{ij}}{\sqrt{d_j}+h\sqrt{c x_i}},
\qquad
E_D=\pi\sum_{i,j}|b_{ij}|^2 I(d_j,h^2 c x_i).
$$
By Lemma 864.2 and $I(d,z)\le1/d$, we have $\pi\|M\|_2^2\le E_D\le\pi\|J_r\|_2^2$.

The logarithmic proof of Theorem 864.1 carries over on the fixed low main space. In the high diagonal trace use $A_{\rm high}\le C_1 H$ and $D_\xi^{-1}\le C_2(h^2+\xi)^{-1}I$. The tail contribution before integration is bounded by a constant times
$$
\frac{t^2h^2}{h^2+\xi}
 \sum_j\frac{\|b_{\cdot j}\|^2d_j}{(d_j+\xi)^2}.
$$
The sum is bounded by $\|J_r\|_2^2$ on $0\le\xi\le1$ and by $\|J_r\|_2^2/\xi^2$ on $\xi\ge1$. The latter uses $d_j\le r\le1$. The resulting trace is $O(t^2h^2(1+|\log h|))$. For the low trace use $\xi=h^2z$ and $C_GH_\xi^{-1}C_G^*\le C_3 I$. Both outer resolvents act on the fixed space $G$, so the replacements of the main source and reference data by their values at $t=0$ give $O(t)$ integrated error after dividing by $t^2$. The resulting tail integral is precisely $E_D$. The mixed logarithm pairs only on $G$ and has the same cancellation as in Theorem 864.1. The pinched loss is $c$ times the main pinched loss. Thus $\Delta=t^2(c\mathcal E_G+E_D)+o(t^2)$, with the error uniform in the tail.

For the normalized lower-left square-root block integrate each tail column separately. The change of the low factor after replacing $D_\xi^{-1}$ by $(h^2 c\tau+\xi I)^{-1}$ is bounded by $C_4 t/(h^2+\xi)$. The scalar identity
$$
\frac1{\pi_{\rm circ}}\int_0^\infty
  \frac{\sqrt{\xi}\,d\xi}{(h^2+\xi)(d+\xi)}
  =\frac1{h+\sqrt d}
$$
gives a column error bounded by $C_5t^2\|b_{\cdot j}\|/(h+\sqrt{d_j})$ from replacing the actual column by $tM_{\cdot j}$. Squaring and summing gives Hilbert–Schmidt error $O(t^2\sqrt{E_D})$ because the $x_i$ remain in a fixed positive interval. The adjoint retained row has the extra factor $h$. For the high diagonal correction the square-root resolvent expression is negative semidefinite, and its trace norm is bounded by the sum of a fixed main contribution $O(t^2)$ and a tail contribution bounded by
$$
C_6t^2\sum_j\|b_{\cdot j}\|^2
 \int_0^\infty\frac{h^2}{h^2+\xi}\frac{\sqrt{\xi}}{(d_j+\xi)^2}\,d\xi
 \le C_7 t^2\sqrt r\,\|J_r\|_2^2 .
$$
This controls the entire high diagonal correction, including its environment cross block. The normalized low diagonal correction is supported on $G$ and has Hilbert–Schmidt norm $O(t^2)$. The main square-root coefficients are as in Theorem 837.1 with factor $\sqrt c$.

With $V_0=I\otimes\sqrt{c\tau\oplus H_D}$ we have $\|V_0\|_2=\sqrt2$ and $\|V-V_0\|_2=O(t)$. Expanding the return with the Schatten product inequality therefore yields an $o_1(t)$ error uniformly in the tail. Its source-minus-return coefficients divided by $t$ are $c\mathcal T_G$ on $GG$, $-\sqrt c\,P|v\rangle\langle u|\otimes\sqrt{\tau}M$ on $GD$, the adjoint on $DG$, and zero on $DD$. For leading energies bounded below, use the proof of Corollary 864.3 with energy components $c\mathcal E_G,E_D$. Their dual budgets are bounded by $c$ times the corresponding main and cross budgets there. As before, Theorem 829.1 covers $D_P<7$.

If $\mathcal E_G=0$, the completed squares of §837 give $K=0$, $H_0=H_1=:H_*$ and $F=P\otimes H_*$. Use the exact pinched product environment $c\tau_t\oplus H_D$, where $\tau_t=\tau+tH_*$. Redefine $M,E_D$ with the eigenvalues and basis of $\tau_t$. The mixed logarithm has zero trace pairing with the product source. The diagonal corrections are positive, and the quadratic low term gives the exact lower bound $\Delta\ge t^2 E_D$.

For the square root the mixed-row error improves to $O(t^3\sqrt{E_D})$ since only the Schur inverse has to be replaced. There is now no high diagonal contribution from $G$ as a column space. Its tail contribution is $O(t^2(h+\sqrt r)\sqrt{E_D})$ by Cauchy–Schwarz in
$$
\sum_j\frac{\|b_{\cdot j}\|^2}{\sqrt{d_j}}
 \le
 \left(\sum_j\frac{\|b_{\cdot j}\|^2}{(h+\sqrt{d_j})^2}\right)^{1/2}
 \left(\sum_j\frac{\|b_{\cdot j}\|^2(h+\sqrt{d_j})^2}{d_j}\right)^{1/2}.
$$
For the normalized low diagonal use
$$
h\int_0^\infty\frac{\sqrt{\xi}}{(h^2+\xi)^2(d+\xi)}\,d\xi
 \le C_8\min(d^{-1},h^{-2})
 \le \frac{4C_8}{(h+\sqrt d)^2}.
$$
The first bound follows by replacing $1/(d+\xi)$ by $1/d$ and by $1/\xi$ in turn. It gives trace norm $O(t^2E_D)$ for this semidefinite correction. The root differs from the pinched root by its leading mixed row plus $o_2(t\sqrt{E_D})$. The product inequality then gives a trace-norm remainder $o_1(t\sqrt{E_D})$. For every Hermitian contraction the half-trace pairing of the main cross term is at most $t\sqrt{c\gamma E_D}$ by the cross estimate of Corollary 864.3. This yields the asserted upper bound even when $E_D$ vanishes. If $E_D=0$ exactly the coupling is zero and the sequence has zero loss at that parameter. Sharpness follows from the single scalar bridge of §864 with $q/r\to0$, whose residual has norm asymptotic to $2t\|Pv\|$ and loss asymptotic to $\pi t^2$. $\square$

**Proposition 865.2 (Uniform conditioning can preserve the score while suppressing both defects).** In the scalar bridge used for sharpness above, write $\Phi$ for any environment CPTP map, allowed to vary with $t,r,q$. If $\operatorname{cond}(\Phi(\operatorname{diag}(1-r,r)))\le R$ on its support for fixed $R$, the trace error recomputed from the output pair satisfies $e_\Phi=O_R(t\sqrt r)$. There exists a fixed such channel with $e_\Phi/e\to0$, $\Delta_\Phi/\Delta\to0$, and $e_\Phi^2/\Delta_\Phi\to4\gamma$.

*Proof.* Set $S_0=\operatorname{diag}(1-r,r)$ and $G_B=Q^{-1/2}BQ^{-1/2}$. The normalized reference has $(1-t)I\otimes S_0\le G_B\le(1+t)I\otimes S_0$ and $\|G_B-I\otimes S_0\|_1=2t\sqrt{r(1-r)}$. After the channel the order bounds and trace-norm bound persist. Put $S=\Phi(S_0)$ and rescale the output normalized reference by the rank of $S$. Its spectrum and that of the rescaled $I\otimes S$ lie between fixed positive bounds determined by $R$. Lemma 842.1 gives the trace-norm continuity of the normalized roots on this interval uniformly in $q$ and dimension. Their operator norms are bounded by the square roots of the normalized reference norms, so their recovery products have the same trace-norm Lipschitz bound up to a fixed factor. Undo the scaling in the trace norm. The source after the channel is $P\otimes S$, giving the stated error estimate.

For the specific channel use dephasing in the two eigenspaces of $X_\theta=e^{i\theta}|g\rangle\langle d|+e^{-i\theta}|d\rangle\langle g|$. It sends $S_0$ to $I/2$ and $|g\rangle\langle d|$ to $e^{-i\theta}X_\theta/2$. The output pair is exactly the physical model of §837 with amplitude $s=t\sqrt{r(1-r)}$, environment density $I/2$, and sole perturbation $K=e^{-i\theta}X_\theta/2$. Hence $\Delta_\Phi\sim\pi s^2$ and $e_\Phi/s$ tends to the trace norm of
$$
e^{-i\theta}P|v\rangle\langle u|+e^{i\theta}|u\rangle\langle v|P.
$$
Here $X_\theta/2$ has trace norm one. Choose $\theta$ with $e^{-i\theta}\langle u,Pv\rangle$ real. In basis $(u,v)$ the displayed retained matrix has trace $2e^{-i\theta}\langle u,Pv\rangle$ and determinant $-\pi^2$. Its trace norm is $2\sqrt{|\langle u,Pv\rangle|^2+\pi^2}=2\|Pv\|$. The two defect ratios and the score limit now follow from the scalar input asymptotics. $\square$

## 追加锚（本行以下为增补区）

## 866. Finite tail replacement and source coherence

**Theorem 866.1 (Finite physical replacement for the growing tail).** Under the hypotheses of Theorem 865.1, let $m=\dim G$. For each positive-loss family there is a physical family with tail dimension at most $m^2+3$, the same main data, the same tail mass and the same retained marginals. Write $e',\Delta'$ for its Petz error and entropy deficit. Along the original positive-loss sequence,
$$
\frac{\Delta'}{\Delta}\longrightarrow1,\qquad
e'-e=o(\sqrt{\Delta}).
$$
In particular the two physical scores differ by $o(1)$.

*Proof.* Use $x_i,d_j,b_{ij},M,E_D$ as in Theorem 865.1. For $\mathcal E_G=0$ use the exact density $\tau_t$ there to define these quantities. For the column $j$ write $M_j=M_{\cdot j}$, $E_j=\pi\sum_i |b_{ij}|^2 I(d_j,h^2cx_i)$, and $U_j=\|b_{\cdot j}\|^2/d_j$. The conic sum of the vectors $(M_jM_j^*,E_j,U_j)$ gives $(MM^*,E_D,\|J_r\|_2^2)$ in a real vector space of dimension $m^2+2$. It has a representation by a subset of at most $m^2+2$ original columns with nonnegative coefficients $w_j$. To see this, whenever the supported vectors are dependent, choose a real linear dependence with a positive coefficient. Subtract a multiple of this dependence from the current coefficients until one becomes zero, keeping every coefficient nonnegative. Iteration gives the bound.

For the selected columns keep the actual eigenvalues $d_j$ and replace each $b_{\cdot j}$ by $\sqrt{w_j}b_{\cdot j}$. The sum of the selected eigenvalues is at most $r$. If it is smaller, include a single extra eigenvalue $r-\sum_jd_j$ with zero coupling. The tail is faithful on its chosen space, the same Schur bound follows from preservation of $\|J_r\|_2^2$, and the model preserves both retained marginals. This constructs a replacement pair of states.

The leading residuals have identical $\|\cdot\|_1$. Indeed $MM^*$ determines the row side of the polar decomposition of $M$. After identifying the right support spaces by an isometry, the two $GD$ blocks coincide. The $GG$ block is unchanged and the directions orthogonal to the right support contribute only zeros. The leading loss in Theorem 865.1 is also unchanged. This proves both approximations for $\mathcal E_G>0$.

For $\mathcal E_G=0$ we need entropy accuracy relative to $t^2 E_D$. The pinched pair is exactly product and the mixed logarithm has zero source trace. The low diagonal trace contribution is between $t^2E_D$ and $(1+C_1t^2)t^2E_D$ by the relative Schur expansion of Theorem 864.1. In the high diagonal trace of Theorem 865.1, rescale $\xi=d_js$. The integral coefficient for column $j$ is $h^2 I(h^2,d_j)\le1$. The uniform upper bound on $x_i(t)$ and Lemma 864.2 give $I(d_j,h^2cx_i(t))\ge 1/[C_2(d_j+h^2)]$. The high contribution is therefore at most $C_3t^2(r+h^2)E_D$, and
$$
\Delta=t^2E_D[1+O(t^2+r+h^2)] .
$$
Positive loss implies $E_D>0$. The relative root argument of Theorem 865.1 gives trace-norm residual errors $o(t\sqrt{E_D})$ for both pairs. Their leading residual norms match by the polar decomposition just used, and preservation of $E_D$ proves both approximations. To compare the scores, use the boundedness of $e/\sqrt\Delta$ from Theorem 865.1. $\square$

**Proposition 866.2 (Source coherence at nonvanishing leading energy).** In the growing-tail setting of Theorem 865.1, let $A_0$ denote its source. Fix the source diagonal environment blocks and add any cross environment block $X$ and its adjoint to give a positive source $A$. If $c\mathcal E_G+E_D$ is bounded below by a positive constant along the sequence, the physical score for $(A,B)$ satisfies $\limsup e^2/\Delta\le6$. The added $X$ can vary arbitrarily subject to positivity.

*Proof.* The perturbation $Z=A-A_0$ has zero retained marginal. Put $E_A=D(A\Vert A_0)$ and denote the loss for $(A_0,B)$ by $\Delta_0$. The exact entropy identity is
$$
\Delta=\Delta_0+E_A-\operatorname{Tr}(Z\log B).
$$
Positivity of $A$ and Cauchy–Schwarz for its two diagonal blocks give $A\le2A_0$. Thus $A_s=A_0+sZ\le2A_0$ for $0\le s<1$. The logarithmic resolvent formula gives $g_{A_s}(Z,Z)\ge g_{A_0}(Z,Z)/2$. For each resolvent parameter the quadratic form in Hilbert–Schmidt coordinates is the tensor product of the resolvent with its transpose. These tensor products respect the order of the positive factors. Integrating the bound for $2A_0$ gives the factor $1/2$ by homogeneity. The linear term vanishes because $Z$ is off diagonal in the environment splitting. Taylor integration and continuity at $s=1$ give $E_A\ge g_{A_0}(Z,Z)/4$. With the main spectrum bounded below and tail eigenvalues at most $r$, each divided difference of $\log$ between these blocks is eventually at least a fixed multiple of $\log(1/r)$. It follows that
$$
\|Z\|_1\le C_4\sqrt{E_A/\log(1/r)} .
$$
Here the rank of either relative off-diagonal block is at most $2m$, so the trace norm bound follows from Hilbert–Schmidt control.

For the reference cross logarithm use the Schur inverse of Theorem 864.1 on the fixed low main space. The low-main to high-tail block has a column estimate, apart from a constant times $t\|(J_r)_{\cdot j}\|$, given by
$$
h\sqrt{d_j}\int_0^\infty
 \frac{d\xi}{(h^2+\xi)(d_j+\xi)}.
$$
For $a_j=d_j/h^2$ this factor is $\sqrt{a_j}\log(a_j)/(a_j-1)$ with continuous value one at equality. It is bounded uniformly on the positive line. The high-main to high-tail block has, apart from a constant times $t^2\|(J_r)_{\cdot j}\|$, factor at most
$$
\sqrt{d_j}\int_0^\infty\frac{d\xi}{(1+\xi)(d_j+\xi)} ,
$$
where we used $h^2/(h^2+\xi)\le1$. This is also uniformly bounded. The low tail is decoupled. Squaring and summing the columns therefore bounds the cross logarithm in Hilbert–Schmidt norm by $O(t)$. By Hilbert–Schmidt duality,
$$
|\operatorname{Tr}(Z\log B)|\le C_5 t\sqrt{E_A/\log(1/r)} .
$$
The hypothesis and the entropy expansion of Theorem 865.1 give $\Delta_0\ge C_6t^2$ eventually. The last pairing is then $o(1)(\Delta_0+E_A)$ by the arithmetic-geometric mean inequality, so $\Delta\ge(1-o(1))(\Delta_0+E_A)$. The Petz return depends only on $P,B$ and is the same for both sources. Consequently
$$
e\le e_0+C_4\sqrt{E_A/\log(1/r)}
 \le (\sqrt6+o(1))\sqrt{\Delta_0+E_A}
$$
by Theorem 865.1 and Cauchy–Schwarz in the two energies. This completes the proof. $\square$

## 追加锚（本行以下为增补区）

## 867. Joint entropy and recovery when the coupled tail lies below the reference scale

**Lemma 867.1 (Pinched entropy controls the full off-diagonal quadratic).** Let $A_0=A_G\oplus A_D$ be a faithful finite density and let $A=A_0+Z$ be positive with $Z=\bigl(\begin{smallmatrix}0&X\\X^*&0\end{smallmatrix}\bigr)$. Then
$$
D(A\Vert A_0)\ \ge\
\int_0^\infty
\operatorname{Tr}\bigl((A_G+sI)^{-1}X(A_D+sI)^{-1}X^*\bigr)\,ds .
$$
This integral is one half of the BKM quadratic form of $Z$ at $A_0$.

*Proof.* The trace of $Z\log A_0$ vanishes and the two traces are equal. The scalar antiderivative of $\log(x+s)$ therefore gives
$$
D(A\Vert A_0)=
\int_0^\infty[\log\det(A_0+sI)-\log\det(A+sI)]\,ds .
$$
At $s>0$ the Schur determinant reduces the integrand to $-\log\det(I-M_s)$ with
$$
M_s=(A_G+sI)^{-1/2}X(A_D+sI)^{-1}X^*(A_G+sI)^{-1/2}.
$$
We have $0\le M_s<I$, so $-\log\det(I-M_s)\ge\operatorname{Tr}M_s$. The scalar antiderivative also applies at zero eigenvalues by continuity of $x\log x$ and integrability of $\log s$ at zero. The BKM resolvent formula gives the last assertion by summing the two off-diagonal blocks. $\square$

**Theorem 867.2 (Vanishing score below the reference scale).** Use the physical states of §865 with the source cross block described in Proposition 866.2. Assume the fixed main-window energy is zero. Write $S=c\tau_t$ for the exact product main density of Theorem 865.1, so $A_0=P\otimes(S\oplus H_D)$. Let $d_*$ be the largest eigenvalue among tail columns of $H_D$ with nonzero coupling to the reference low main block, using $d_*=0$ if all such couplings vanish. Assume $d_*/h^2\to0$. The source can have arbitrary physical cross block $X$ between the environment windows. Along every positive-loss sequence,
$$
\frac{e^2}{\Delta}\longrightarrow0.
$$
The proof is uniform in tail dimension, source rank, the depth of the coupled eigenvalues, and the relative rates of $t,r,h$.

*Proof.* In an eigenbasis of $H_D$ fix the subset of coupled columns, so the reference only mixes $vG$ with $uD_{\rm act}$. Write $D$ for the restriction of $H_D$ to this active tail and $V=thJ_r\sqrt D$ for the coupling on it. The active part of $B/(1-q)$ is
$$
\mathcal B=
\begin{pmatrix}
h^2 S&V\\ V^*&D
\end{pmatrix}.
$$
The pinched reference equals the product reference with common environment $S\oplus H_D$. Lemma 867.1 bounds the source cost $E_A=D(A\Vert A_0)$ by
$$
E_A\ge
\big\|A_G^{-1/2}X(I\otimes(-\log H_D-C_0))^{1/2}\big\|_2^2,
\qquad A_G=P\otimes S ,
$$
with a fixed $C_0$. Indeed its scalar divided difference at a main eigenvalue $a$ and tail eigenvalue $p_k d_j$ is at least $a^{-1}(-\log d_j-C_0)$ for small $r$, because $a$ and the retained eigenvalues $p_k$ have fixed positive bounds.

The large spectral subspace of $\mathcal B$ has dimension $\dim G$, with spectrum in $[c_1 h^2,c_2 h^2]$ for positive fixed constants. The remaining eigenvalues are at most $d_*$. These facts follow from the min–max bounds on the two principal compressions and $\|V\|\le C t h\sqrt{d_*}$. Write a high spectral frame as $(C_0',T_0)^\intercal$ and its compression as $H'$. The equation $V^*C_0'+DT_0=T_0H'$ gives $\|D^{-1/2}T_0\|\le C t/h$ by right multiplication by $(H')^{-1}$ and absorption of the term with $D$. Thus $\|T_0\|\le C t\sqrt{d_*}/h=o(1)$ and $C_0'$ is invertible. Polar alignment within the high frame and canonical orthogonal completion give a block diagonalizer
$$
U=\begin{pmatrix}C&-T^*\\T&E\end{pmatrix},
\qquad
C=(I-T^*T)^{1/2},\quad E=(I-TT^*)^{1/2},
\qquad
U^*\mathcal B U=H'\oplus D'.
$$
The bounds just proved for $T_0$ also hold for $T$.

Set $F=(I+C)^{-1}$ so $E=I-TFT^*$. Then
$\|D^{-1/2}ED^{1/2}-I\|\le C t^2d_*/h^2$. The exact formula
$$
D'=EDE+Th^2ST^*-TVE-EV^*T^*
$$
gives $\|D^{-1/2}(D'-D)D^{-1/2}\|=O(t^2)$ by the weighted bound on $T$ and $V D^{-1/2}=thJ_r$. Consequently $\|\log D'-\log D\|=O(t^2)$ by operator monotonicity of the logarithm. Extend $D'$ to the spectator space by $H_D$ there and extend $T$ by zero. In the lower bound for $E_A$ we can use $H=-\log D'-C_3$ in place of $-\log H_D-C_0$ with a larger fixed constant $C_3$. The minimum of $H$ tends to infinity, since $\|D'\|\le(1+O(t^2))r$ on the full tail.

The high equations $h^2SC+VT=CH'$ and $V^*C=TH'-DT$ yield
$$
\|V\|_2\le C h^2\|T\|_2,\qquad
\|H'-h^2S\|_1\le C h^2\|T\|_2^2 .
$$
For the second inequality use $\|I-C\|_1\le C\|T\|_2^2$ and the Schatten product bound on $VT$. Applying the resolvent trace estimate after scaling by $h^2$, the operator $U_G=\log H'-(\log h^2)I$ satisfies $\|U_G\|\le C$ and $\|U_G-\log S\|_1\le C\|T\|_2^2$.

On the active tail let $L=(\log h^2)I-\log D'$. Its minimum tends to infinity. Conjugating the logarithm by $U$ gives the low main diagonal $(\log h^2)I+CU_GC-T^*LT$ and cross block $K=CU_GT^*+T^*LE$. The difference of the pinched and actual logarithms on the high tail diagonal is positive by the Schur resolvent. The relative entropy identity therefore gives
$$
\Delta\ge E_A-2\operatorname{Re}\operatorname{Tr}(X^*(|v\rangle\langle u|\otimes K))
+\pi\operatorname{Tr}(S T^*L T)-C\|T\|_2^2 ,
$$
where $\pi=\langle v,Pv\rangle$ and $K$ is zero on spectators. Put $Y=A_G(|v\rangle\langle u|\otimes K)(I\otimes H^{-1})$. Completing the square in the lower bound for $E_A$ leaves $\|A_G^{-1/2}(X-Y)(I\otimes H)^{1/2}\|_2^2$ and subtracts $\pi\|S^{1/2}KH^{-1/2}\|_2^2$.

On the active space $H-L=\log(1/h^2)-C_3\to\infty$ is scalar and $0<LH^{-1}\le I$ eventually. In the squared-cost subtraction replace $K$ by $T^*L$ at a cost $O(\|T\|_2^2)$. To justify this, write the error as $M T^*$ with $M=CU_G-T^*LT F$. This matrix is bounded in operator norm. Indeed $D'$ is comparable to $D$, so
$$
\|T^* L T\|
\le C (t^2/h^2)\sup_{0<d\le C d_*} d\log(h^2/d)=o(1).
$$
The mixed term in the squared norm is bounded by $C\|T\|_2^2$ using $LH^{-1}\le I$ inside its trace, and the square of the error uses $H^{-1}\le I$. It follows that
$$
\Delta\ge
\|A_G^{-1/2}(X-Y)(I\otimes H)^{1/2}\|_2^2+
\pi\operatorname{Tr}\bigl(S T^*L(H-L)H^{-1}T\bigr)-C\|T\|_2^2 .
$$
The minimum of $L(H-L)H^{-1}$ on the active space is at least half the smaller of the two diverging lower bounds for $L$ and $H-L$. Also $\|Y\|_2\le C\|T\|_2$ because $KH^{-1}=T^*LH^{-1}+MT^*H^{-1}$. With the fixed bounds on $A_G$ and $S$ and the diverging minimum of $H$, this proves
$$
\Delta\ge L_{\rm eff}(\|X-Y\|_2^2+\|T\|_2^2)
$$
for a positive $L_{\rm eff}\to\infty$.

For the Petz return put $N=Q^{-1/2}\sqrt B$. The normalized low main diagonal in $N$ is $(C\sqrt{H'}C+T^*\sqrt{D'}T)/h$, which differs from $\sqrt S$ by $O(\|T\|_2^2)$ in Hilbert–Schmidt norm. Here the scaled square root of $H'$ uses the fixed spectral bounds and the trace bound for $H'-h^2S$. The normalized low-main to high-tail block is $(C\sqrt{H'}T^*-T^*\sqrt{D'}E)/h$ of Hilbert–Schmidt norm $O(\|T\|_2)$. Its adjoint before row normalization gives the high row with extra factor $h$. The high tail diagonal square-root deficit is positive and has trace at most $Ct^2\sum_j\|b_{\cdot j}\|^2/\sqrt{d_j}$ by the same square-root Schur integral as in Theorem 865.1, with $b=J_r\sqrt D$. This is at most $Ct^2\|b\|_2\|J_r\|_2=O(th\|T\|_2)$ by the estimate on $V=thb$. These comparisons give $\|N-I\otimes\sqrt{S\oplus H_D}\|_2\le C\|T\|_2$. The product root has Hilbert–Schmidt norm $\sqrt2$, so the Schatten product bound gives $e\le C\|T\|_2+2\|X\|_1$. The bound on $\|Y\|_2$ and $\operatorname{rank}X\le 2\dim G$ give
$$
e\le C(\|X-Y\|_2+\|T\|_2).
$$
This and the joint entropy bound prove the limit. When the active space is empty the reference is product, so the source lower bound alone gives the same limit from $e=2\|X\|_1$ and the diverging minimum of $-\log H_D-C_0$. $\square$

## 追加锚（本行以下为增补区）

## 868. Joint recovery estimates for tails spanning the reference scale

**Theorem 868.1 (Sharp coefficient with a logarithmic rate condition).** Use the physical states of §865 with source cross block as in Proposition 866.2 and zero main-window energy. Let $d_{\min}$ be the smallest eigenvalue among tail columns with nonzero coupling to the reference low main block. If all the couplings vanish use $d_{\min}=1$. Define
$$
\Lambda=\log(1/h^2),\qquad
\kappa=1+\frac{\log(1/d_{\min})}{\Lambda}.
$$
If $t^2\kappa\to0$, then along positive-loss sequences
$$
\limsup\frac{e^2}{\Delta}\le4\gamma,
\qquad
\gamma=\frac{\|Pv\|^2}{\langle v,Pv\rangle}.
$$
The source coherence is arbitrary subject to positivity. The bound is attained in this class at the fixed retained data.

*Proof.* Write $s_i$ for the eigenvalues of the exact main density $S=c\tau_t$, $d_j$ for those of $H_D$, and $b=J_r\sqrt{H_D}$. Put $\pi=\langle v,Pv\rangle$, $a_P=\log(\lambda_{\max}(P)/\lambda_{\min}(P))$, and $\ell_{ij}=\log(s_i/d_j)-a_P$. The minimum $\ell_*$ of these numbers over the full tail tends to infinity. Each block $X_{ij}$ acts between two retained qubits. By Lemma 867.1 and the scalar divided differences in bases diagonalizing $P,S,H_D$, the source entropy obeys
$$
D(A\Vert A_0)\ge\mathscr Q(X)
=\sum_{i,j}\frac{\ell_{ij}}{s_i}\operatorname{Tr}(X_{ij}^*P^{-1}X_{ij}).
$$
Indeed the divided difference at $p_as_i,p_bd_j$ is at least $\ell_{ij}/(p_as_i)$ once $d_j<p_as_i/p_b$.

Use the scalar kernels
$$
f(y)=\frac{-\log y}{1-y},\qquad
g(y)=\frac{-\log y-1+y}{(1-y)^2},\qquad
\rho(y)=\frac{1}{1+\sqrt y},
$$
with continuous values at unity. For $y_{ij}=d_j/(h^2s_i)$ and $a_{ij}=tb_{ij}/h$ set $k_{ij}=a_{ij} f(y_{ij})/s_i$. The pure reference energy and the joint quadratic are
$$
\mathscr B
=\pi\sum_{i,j}\frac{|a_{ij}|^2}{s_i}g(y_{ij})=t^2 E_D,
\qquad
\mathscr E(X)=\mathscr Q(X)+\mathscr B
-2\operatorname{Re}\sum_{i,j}\overline{k_{ij}}\langle v,X_{ij}u\rangle .
$$
Here $E_D$ uses the exact main density as in the zero main-energy proof of Theorem 865.1.

We first check the scalar inequalities used to estimate the joint quadratic. For $\ell=\Lambda-\log y-a_P\ge8$ let $F_{\ell,y}(z)=\ell|z|^2-2f(y)\operatorname{Re}z+g(y)$. When $0<y\le1$, put $K=-\log y$ and $w=\sqrt y$. Direct substitution gives
$$
\frac{(f-\rho)^2}{g-\rho^2}
=\frac{(K-1+w)^2}{K-2+2w}\le K+1 .
$$
At $y=1$ the expression is interpreted continuously. The inequality follows from $K-3+4w-w^2\ge0$, whose left side is zero at $w=1$ and has derivative $-2(1-w)^2/w$. Since $\ell\ge K+2$ eventually, completion of the square gives $|z-\rho|^2\le F_{\ell,y}(z)$. In this range also $f^2/g\le K+2$, since $K-2+(K+2)e^{-K}\ge0$ by differentiation. When $y\ge1$, Lemma 864.2 gives $\rho^2\le g$. The bound $f\le2\rho$ follows from $\log y\le2(\sqrt y-1)$. Hence $f^2/g\le4$ and the exact dual squared norm of the functional $z-\rho$ on this completed quadratic is bounded by
$$
\frac1\ell+\frac{(\rho-f/\ell)^2}{g-f^2/\ell}
\le\frac1\ell+\frac1{1-4/\ell}
\le1+\frac9\ell .
$$
This uses $0\le\rho-f/\ell\le\rho$. In both ranges the resulting inequality is $|z-\rho|^2\le(1+9/\ell)F_{\ell,y}(z)$.

On active columns the bounds on $f^2/g$ imply
$$
1-\frac{f(y_{ij})^2}{\ell_{ij}g(y_{ij})}\ge\frac{1}{C\kappa}
$$
for a uniform $C$. For $y\le1$ use $\ell-K=\Lambda-a_P$ and $\ell\le\log(1/d_{\min})+C$ there. For $y\ge1$ use $\ell\ge8$. Inactive columns have $a_{ij}=k_{ij}=0$. Cauchy–Schwarz applied to the cross term in $\mathscr E$ gives
$$
\mathscr Q(X)+\mathscr B\le C\kappa\,\mathscr E(X).
$$

For the residual, write $X_{ij}=z_{ij}P|v\rangle\langle u|+X^\perp_{ij}$ in the orthogonal splitting for the retained $P^{-1}$ inner product. Thus $z_{ij}=\langle v,X_{ij}u\rangle/\pi$. The leading recovered cross block has entries $T_{ij}=P|v\rangle\langle u|\,a_{ij}\rho(y_{ij})$. The scalar inequality applied to $z_{ij}/a_{ij}$ bounds the parallel difference. When $a_{ij}=0$ the same bound follows directly from $\ell_{ij}|z_{ij}|^2$. For any rectangular scalar matrix $Z$, the Schatten product inequality gives $\|Z\|_1^2\le c\sum_{i,j}|Z_{ij}|^2/s_i$ because $\|\sqrt S\|_2^2=c$. The same inequality for $X^\perp$ using $A_G^{1/2}$ gives a trace-norm budget $c/\ell_*$ for the perpendicular energy $\mathscr Q(X^\perp)$. Since $\|P|v\rangle\langle u|\|_1^2=\pi\gamma$, the parallel budget is $c\gamma(1+9/\ell_*)$. Adding the two trace norms and applying Cauchy–Schwarz in the two energies gives
$$
2\|X-T\|_1\le
2\sqrt{c\big(\gamma(1+9/\ell_*)+1/\ell_*\big)}\sqrt{\mathscr E(X)}.
$$

It remains to transfer the joint quadratic to the physical entropy and recovery. As in Theorem 865.1, write
$$
A_\xi=h^2 S+\xi I,\quad D_\xi=H_D+\xi I,\quad
F_\xi=A_\xi-t^2h^2 bD_\xi^{-1}b^* .
$$
Then $(1-Ct^2)A_\xi\le F_\xi\le A_\xi$. The first positive Schur term of the low diagonal logarithm gives $\Delta_0\ge\mathscr B$ exactly. In the cross logarithm use $F_\xi^{-1}thbD_\xi^{-1}$ under the integral. Replacing $F_\xi^{-1}$ by $A_\xi^{-1}$ gives the entries $k_{ij}|v\rangle\langle u|$. The remainder on column $j$ has norm bounded by
$$
Ct^3h\|b_{\cdot j}\|_2
\int_0^\infty\frac{d\xi}{(h^2+\xi)(d_j+\xi)} .
$$
The scalar kernels are comparable when their argument is multiplied by a factor from a fixed compact interval of positive numbers. This follows from their resolvent formulas, or from their positive continuous values and asymptotics at zero and infinity. The $s_i$ lie on such an interval. Dividing the squared estimate by a column weight comparable to $\ell_{ij}$ and using the bounds on $f^2/(\ell g)$ therefore gives squared $\mathscr Q$-dual norm at most $Ct^4\mathscr B$ after summing the columns. Only active columns contribute to this estimate. It follows that
$$
\Delta\ge\mathscr E(X)-Ct^2\sqrt{\mathscr Q(X)\mathscr B}
\ge(1-Ct^2\kappa)\mathscr E(X).
$$

To bound the root error uniformly at the completed energy scale, first observe that $g-f^2/\ell\ge c_0\rho^2$ for a positive fixed $c_0$. When $y\ge1$ use $f^2/g\le4$, $\ell\ge8$ and $g\ge\rho^2$. When $y\le1$, the explicit formula for $g$ gives $g\ge c_1(1+K)$ and the gap factor is at least $(\Lambda-a_P-2)/(\Lambda-a_P+K)$. Their product stays bounded below as $\Lambda\to\infty$. Minimizing the joint quadratic in the source entries now gives
$$
\sigma^2:=\sum_{i,j}\frac{|a_{ij}\rho(y_{ij})|^2}{s_i}
\le C\mathscr E(X).
$$
If $M_{ij}=b_{ij}/(\sqrt{d_j}+h\sqrt{s_i})$, then $\sigma=t\|M\|_2$ and $\|M\|_2^2$ is comparable to $\sum_j\|b_{\cdot j}\|_2^2/(h+\sqrt{d_j})^2$. The normalized mixed-root row differs from $tM$ by $O(t^2\sigma)$ in Hilbert–Schmidt norm. Integrate the Schur replacement of $F_\xi^{-1}$ columnwise with square-root weight, using the bound $Ct^2/(h^2+\xi)$ for the resolvent difference. The reversed row has norm $O(h\sigma)$. For the high diagonal trace deficit the bound $Ct^2\sum_j\|b_{\cdot j}\|_2^2/\sqrt{d_j}$ is at most $Ct(h+\sqrt r)\sigma$ by Cauchy–Schwarz, since $\sum_j\|b_{\cdot j}\|_2^2/d_j=\|J_r\|_2^2$ is uniformly bounded. The normalized low diagonal trace deficit is bounded by $C\sigma^2$, using the squared-denominator integral in Theorem 865.1. Finally $\sigma=O(t)$ by the same bound on $J_r$. Expanding the return around the product root gives
$$
\|\mathcal R_B(P)-A_0-(T+T^*)\|_1\le C(t+h)\sigma .
$$
The product uses the exact $S$ and gives the stated $T$, and the quadratic terms are bounded by the squared Hilbert–Schmidt norm of the root perturbation. Combining this estimate with the trace-norm budget yields
$$
e\le\left[
2\sqrt{c\big(\gamma(1+9/\ell_*)+1/\ell_*\big)}
+C(t+h)
\right]\sqrt{\mathscr E(X)} .
$$
The rate hypothesis proves the asserted bound. The scalar $X=0$ example with $h^2/r\to0$ from Theorem 865.1 has bounded $\kappa$ and attains $4\gamma$. $\square$

**Proposition 868.2 (Rate on the scalar entropy cancellation sequence).** In the scalar-tail example of the same model take $J_r=1$, $h=e^{-n}$, $r=d=e^{-n^2}$, $t=h^2$, $c=1-d$ and
$$
k=th\sqrt d\,\frac{\log(h^2c/d)}{h^2c-d},
\qquad
X=\frac{ck}{n^2}P|v\rangle\langle u| .
$$
Then the physical score satisfies $n^3e^2/\Delta\to8\gamma$.

*Proof.* The source is faithful eventually since the normalized Schur coupling is $O(h)$. Let $s$ be the positive sine of the rotation that diagonalizes the active reference block with diagonal $h^2c,d$ and off-diagonal $th\sqrt d$. Let $\lambda_+,\lambda_-$ be its eigenvalues and $L=\log(\lambda_+/\lambda_-)$. The two eigenvalue formulas give $s\sim h\sqrt d/c$, $L=n^2-2n+O(1)$ and $k=sL+o(s)$. The last statement also follows from the relative eigenvalue shifts $\log(\lambda_+/(h^2c))=O(s^2)$ and $\log(d/\lambda_-)=O(t^2+s^2)$, and from $th\sqrt d/(h^2c-d)=s(1+O(s^2))$.

In the log-determinant proof of Lemma 867.1 the full integral equals the quadratic term times $1+O(h^2)$ because the operator in the determinant has norm $O(h^2)$ uniformly in the resolvent parameter. The pinched logarithmic divided difference for a main eigenvalue $a=cp_i$ and tail eigenvalue $dp_j$ is $n^2/a+O(1)$. Hence the source cost is $c\pi k^2/n^2+O(s^2)$. The actual mixed reference log entry is $s\sqrt{1-s^2}\,L=k+o(s)$, and the trace pairing is $2c\pi k^2/n^2+o(s^2)$. The diagonal reference cost is $c\pi s^2 L+O(s^2)$, since the high tail diagonal contributes only $O(d(t^2+s^2 L))=o(s^2)$. This gives $\Delta=c\pi s^2(L-L^2/n^2)+O(s^2)\sim2c\pi n s^2$.

The normalized low-main root cross entry is
$$
s\sqrt{1-s^2}(\sqrt{\lambda_+}-\sqrt{\lambda_-})/h
=s\sqrt c+o(s/n).
$$
The reverse row has error $O(hs)$ and the two diagonal corrections are $O(s^2+th s)$ by the root estimates in Theorem 867.2. Expanding the product for the actual return, its cross block is $csP|v\rangle\langle u|+o_1(s/n)$ and its diagonal correction is $o_1(s/n)$. The source cross coefficient is $ck/n^2=cs(1-2/n+o(1/n))$. Therefore $e\sim4cs\|Pv\|/n$, giving the limit. $\square$

## 追加锚（本行以下为增补区）

## 869. Many-copy testing of the scalar cancellation pair

**Theorem 869.1 (Detection threshold after scalar entropy cancellation).** Let $A,B$ be the physical pair of Proposition 868.2 and $R=\mathcal R_B(P)$ its ordinary Petz return. Let $s$ be the sine of the active reference rotation, so $s\sim h\sqrt d/c$. For arbitrary sequences of positive integer copy numbers $N=N_n$,
$$
\|A^{\otimes N}-R^{\otimes N}\|_1\longrightarrow0
\quad\Longleftrightarrow\quad Ns^2/n^2\longrightarrow0 .
$$
If $Ns^2/n^2\to\infty$, the trace distance tends to its maximum $2$. If $N\Delta$ is bounded, the trace distance is $O(n^{-3/2})$. Thus the detection scale in units of entropy loss is $N\Delta$ of order $n^3$. A fixed single-copy projection followed by a count test attains that scale.

*Proof.* Let $A_0=P\otimes(c\oplus d)$ and write $N_B=Q^{-1/2}\sqrt B$, $N_0=I\otimes\sqrt{c\oplus d}$. The normalized source cross block has norm $O(h)$ as in Proposition 868.2, so $A\ge(1-O(h))A_0$. The product root of the return is $P^{1/2}N_B$. In
$$
P^{1/2}(N_B-N_0)A_0^{-1/2}
$$
the main-to-tail mixed block has norm $O(s/\sqrt d)=O(h)$. The reverse block has norm $O(hs)$ after this scaling. The main and tail diagonal differences before scaling are respectively $O(s^2)$ and $O(ths)$ by Theorem 867.2. The tail difference divided by $\sqrt d$ is therefore $O(th^2)$. The displayed operator has norm $O(h)$, while $P^{1/2}N_0 A_0^{-1/2}=I$. Consequently $R=N_B^*P N_B\ge(1-O(h))^2 A_0$.

Let $D_s=A-R$. Its $GG$ and $DD$ diagonal blocks are $O(s^2)$ in Hilbert–Schmidt norm. In the recovery product the $GG$ linear correction uses the diagonal root difference $O(s^2)$ and the $DD$ linear correction is $O(\sqrt d\,ths)=O(s^2)$. The quadratic correction costs $O(s^2)$ on both blocks. The mixed block is $O(s/n)$ by the explicit comparison in Proposition 868.2.

Write $L_F$ and $R_F$ for left and right multiplication by $F$ on Hilbert–Schmidt space. The positive Sylvester equation
$$
\sqrt A\,(\sqrt A-\sqrt R)+(\sqrt A-\sqrt R)\sqrt R=D_s
$$
shows in the eigenbases of $A,R$ that
$$
\|\sqrt A-\sqrt R\|_2^2
\le \langle D_s,(L_A+R_R)^{-1}D_s\rangle
\le C\langle D_s,(L_{A_0}+R_{A_0})^{-1}D_s\rangle .
$$
The first comparison uses $(\sqrt a+\sqrt b)^2\ge a+b$ for each scalar denominator and the second uses the positive lower bounds by $A_0$ and order reversal under inversion. The main and mixed denominators in the last expression are bounded below by a positive constant, and the tail diagonal denominators are of order $d$. We obtain
$$
\|\sqrt A-\sqrt R\|_2^2=O(s^4+s^2/n^2+s^4/d)=O(s^2/n^2)
$$
because $s^2/d=O(h^2)$. Both states have trace one. Their affinity $\operatorname{Tr}(\sqrt A\sqrt R)=1-\|\sqrt A-\sqrt R\|_2^2/2$ lies in $[0,1]$ and tensorizes. Hence the squared root distance on $N$ copies is at most $N$ times the one-copy squared root distance. The trace norm of the difference of the two densities is at most twice the Hilbert–Schmidt norm of the root difference, by expanding the product of roots. This gives the upper bound $C\sqrt N\,s/n$. Using $\Delta\sim2c\pi n s^2$ proves the stated estimate at bounded $N\Delta$.

For the lower bounds put $w=Pv/\|Pv\|$. Make the two-outcome measurement of the projection onto the unit vector whose main coordinate is $w/\sqrt2$ and whose tail coordinate is $u/\sqrt2$. The two Bernoulli probabilities converge to $p=\langle w,Pw\rangle/2\in(0,1)$. By the mixed residual coefficient in Proposition 868.2 and the diagonal error $O(s^2)$, their difference in absolute value is asymptotic to $2c\|Pv\|s/n$. On $N$ copies take the count and put the threshold halfway between the means. If $Ns^2/n^2\to\lambda\in(0,\infty)$, then $N\to\infty$ and the standardized binomial counts converge to a standard normal under both hypotheses. This follows from the bounded Bernoulli summands and their variances tending to $p(1-p)>0$. The acceptance probabilities differ in the limit by
$$
2\Phi\!\left(\frac{\|Pv\|\sqrt\lambda}{\sqrt{p(1-p)}}\right)-1>0 ,
$$
where $\Phi$ is the standard normal distribution function. If $Ns^2/n^2\to\infty$, Chebyshev's inequality shows that both errors tend to zero. The quantum trace norm is at least twice the difference in the acceptance probabilities of this test. Finally any sequence on which $Ns^2/n^2$ fails to vanish has a subsequence with limit in $(0,\infty]$. Its trace distance is bounded away from zero by the respective lower bound. $\square$

## 追加锚（本行以下为增补区）

## 870. The collective and feedback experiments at the cancellation threshold

**Theorem 870.1 (Pure binary limit at the scalar cancellation threshold).** Use the actual physical scalar pair $A,B$ of Proposition 868.2 and its ordinary Petz return $R=\mathcal R_B(P)$. Let $N\Delta/n^3\to\mu\in(0,\infty)$. The binary experiment on $A^{\otimes N},R^{\otimes N}$ converges in both randomization deficiencies to the pure pair
$$
|0\rangle,\qquad C|0\rangle+\sqrt{1-C^2}|1\rangle,\qquad C=e^{-\mu}.
$$
At any fixed prior $p,1-p$ the optimal collective success tends to
$$
\frac{1+\sqrt{1-4p(1-p)e^{-2\mu}}}{2}.
$$
With $A$ as the null, the limiting power at fixed size $\alpha\in(0,1)$ is $(C\sqrt\alpha+\sqrt{1-C^2}\sqrt{1-\alpha})^2$ for $\alpha\le C^2$, and one for $\alpha\ge C^2$.

*Proof.* Write $A_0=P\otimes(c\oplus d)$ and let $U_\theta$ rotate $vG$ towards $uD$ by angle $\theta$, with the identity on the orthogonal complement. Set $\theta_A=\arcsin(k/n^2)$ and $\theta_R=\arcsin s$ using $k,s$ from Proposition 868.2. Let $\delta=\theta_R-\theta_A$, so $\delta\sim2s/n$. We first compare $A,R$ respectively to the two rotations $A_1=U_{\theta_A}A_0U_{\theta_A}^*$ and $R_1=U_{\theta_R}A_0U_{\theta_R}^*$.

For both angles the rotated density has diagonal environment changes from $A_0$ of order $s^2$. Its mixed block has the form
$$
c\sin(\theta)\,P|v\rangle\langle u|
    +O(d|\sin\theta|+|\sin\theta|^3)
$$
in Hilbert–Schmidt norm, by multiplying the rotation with the two environment blocks. The source has the displayed leading block of $A_1$ exactly. The return has that of $R_1$ up to $o(s/n)$ by Proposition 868.2. The diagonal environment changes of $R$ are $O(s^2)$ by Theorem 869.1. Hence the mixed errors in both comparisons are $o(s/n)$, and the diagonal errors are $O(s^2)$. The normalized difference $A_0^{-1/2}(U_\theta A_0U_\theta^*-A_0)A_0^{-1/2}$ has norm $O(s/\sqrt d+s^2/d)=O(h)$, and the actual densities $A,R$ have the lower bounds by $A_0$ proved in Theorem 869.1. Applying its Sylvester root bound separately to the two comparisons gives squared Hilbert–Schmidt root errors
$$
o(s^2/n^2)+O(s^4/d)=o(s^2/n^2).
$$
The last equality uses $s^2/d=O(h^2)$. The hypothesis and $\Delta\sim2c\pi n s^2$, $\pi=\langle v,Pv\rangle$, give $Ns^2/n^2\to\mu/(2\pi)$. Tensorization of affinity as in Theorem 869.1 makes the two product trace errors vanish.

Conjugating both rotated densities by $U_{\theta_A}^*$ leaves $A_0,U_\delta A_0U_\delta^*$. The active probability in $A_0$ is $p_n=c\pi+d(1-\pi)\to\pi$. Thus $Np_n\sin^2\delta\to2\mu$. Here is the two-way comparison of this rotated product model, using the construction of Theorem 853.1. The two canonical purifications have inner product $\operatorname{Tr}(A_0U_\delta)=1-p_n(1-\cos\delta)$. Their $N$-copy inner product tends to $e^{-\mu}$. Mapping the flag-qubit span into the span of the two purifications and discarding the purifying register gives the channel to the rotated experiment with vanishing error on both hypotheses.

For the reverse channel measure the active projection on every copy. It has the same binomial count $M$ under both hypotheses. The active conditional state under the null is diagonal with smaller eigenvalue $\epsilon_n=d(1-\pi)/p_n\to0$, and under the alternative it is its rotation by $\delta$. On the $M$ active copies take the spin-$j$ Schur–Weyl block and discard the multiplicity space. The weights in descending magnetic order are proportional to $1,\tau_n,\ldots,\tau_n^{2j}$ with $\tau_n=\epsilon_n/(1-\epsilon_n)$, so the highest-weight substitution costs at most $2\tau_n/(1-\tau_n)$ in trace norm, uniformly in the two labels $M,j$ and both hypotheses. The block laws agree. As in Theorem 853.1, $M/2-j\le M/2-m_z$ under the null magnetic readout and the latter has conditional mean $M\epsilon_n$. This and the count variance give $2j\sin^2\delta\to2\mu$ in probability. The highest-weight overlap is $(\cos\delta)^{2j}$, which tends in probability to $C$. The flag map on the two-vector span in each block therefore gives vanishing average error, after forgetting the label. Finally conjugate and use the earlier trace approximations to transfer both channels to the actual pair. The pure-state Helstrom formula and the size-constrained calculation from Theorem 851.1 give the claimed tests. $\square$

**Theorem 870.2 (Strict collective gain over single-copy feedback).** Under the hypotheses of Theorem 870.1, sequential single-copy POVMs with arbitrary classical feedback have limiting optimal power
$$
\Phi\bigl(\Phi^{-1}(\alpha)+2\sqrt{2\mu}\bigr),\qquad 0<\alpha<1,
$$
and optimal equal-prior success tending to $\Phi(\sqrt{2\mu})$. The collective equal-prior success of Theorem 870.1 is strictly greater for every $\mu>0$.

*Proof.* The product trace comparisons in Theorem 870.1 hold for transcript probabilities of every protocol. Its common unitary conjugation is a per-copy operation. It is therefore enough to apply the estimates from Theorem 854.1 to the pair $A_0,U_\delta A_0U_\delta^*$. The two numerical hypotheses used in that proof are $\sin^2\delta=o(d)$ and $Np_n\sin^2\delta\to2\mu$. The first follows from $\delta\sim2s/n$ and $s^2/d=O(h^2)$. For clarity, the relative likelihood deviations of all single-copy measurements tend uniformly to zero by the bound $O(|\delta|/\sqrt d+\delta^2/d)$ on the source-normalized operator difference. The symmetric logarithmic derivative estimate of Theorem 854.1 bounds its information by $4p_n\sin^2\delta+o(\delta^2)$. Augment each chosen measurement by the independent conditional coin of that proof to bring its null likelihood variance to a common value of this order. The martingale log likelihood limit then has variance $8\mu$ and null and alternative means $-4\mu,4\mu$. This gives the upper bound for every feedback strategy, by forgetting those coins. The three-outcome measurement formed by the balanced active vectors and the inactive space attains the same Gaussian limit. Indeed its shifted active outcome probabilities are $p_n/2\pm p_n(1-2\epsilon_n)\sin\delta\cos\delta$, and the other probability is unchanged. The binomial variance and likelihood expansion give the Gaussian power curve. The strict comparison follows from the disk and square integration inequality in Theorem 854.1 at $x=\sqrt{2\mu}$. $\square$

## 追加锚（本行以下为增补区）

## 871. Rate-free entropy comparison for mixed reference tails

**Lemma 871.1 (Positive remainder for a block logarithm).** Let
$$
\mathcal B=\begin{pmatrix}M&V\\V^*&D\end{pmatrix}>0,\qquad
\mathcal B_0=M\oplus D .
$$
For $\xi>0$ put $A_\xi=M+\xi I$, $D_\xi=D+\xi I$, and $E_\xi=V D_\xi^{-1}V^*$. There is a Loewner lower bound
$$
\log\mathcal B_0-\log\mathcal B
\ \ge\
\int_0^\infty
\begin{pmatrix}
A_\xi^{-1}E_\xi A_\xi^{-1}&-A_\xi^{-1}V D_\xi^{-1}\\
-D_\xi^{-1}V^* A_\xi^{-1}&0
\end{pmatrix}d\xi .
$$

*Proof.* Write $F_\xi=A_\xi-E_\xi$, which is positive by the Schur complement. Set $G_\xi=A_\xi^{-1}E_\xi F_\xi^{-1/2}$ and $W_\xi=F_\xi^{-1/2}V D_\xi^{-1}$. The Schur inverse formula and the twice-iterated resolvent identity give
$$
(\mathcal B+\xi I)^{-1}-(\mathcal B_0+\xi I)^{-1}
-\begin{pmatrix}
A_\xi^{-1}E_\xi A_\xi^{-1}&-A_\xi^{-1}V D_\xi^{-1}\\
-D_\xi^{-1}V^* A_\xi^{-1}&0
\end{pmatrix}
=
\begin{pmatrix}G_\xi\\-W_\xi^*\end{pmatrix}
\begin{pmatrix}G_\xi\\-W_\xi^*\end{pmatrix}^{*}.
$$
Indeed the top diagonal difference after subtraction is $G_\xi G_\xi^*$, the off-diagonal remainder is $-G_\xi W_\xi$, and the bottom diagonal difference is $W_\xi^*W_\xi$. Integrate to get the logarithm formula. At fixed faithful matrices all displayed integrals converge, by a positive spectral floor at zero and decay of order at least $\xi^{-2}$ at infinity. $\square$

**Theorem 871.2 (Sharp pure-bridge coefficient without a depth condition).** Use the physical states of §865 with the source cross block described in Proposition 866.2 and with zero fixed main-window energy. Then for arbitrary positive sources of that form and all relative rates of $t,h,r\downarrow0$, along positive loss,
$$
\limsup\frac{e^2}{\Delta}\le4\gamma,\qquad
\gamma=\frac{\|Pv\|^2}{\langle v,Pv\rangle}.
$$
The coefficient is attained. The dimension and smallest eigenvalue of the reference tail may vary arbitrarily within the hypotheses of §865.

*Proof.* Let $S=c\tau_t$ be the exact product main density and write $A=A_0+Z$ with $A_0=P\otimes(S\oplus H_D)$ and $Z$ the added off-diagonal source part. The reference has the pinched form $B_0=Q\otimes(S\oplus H_D)$. Because $\operatorname{Tr}(Z\log B_0)=0$ and both retained marginals agree with their respective product marginals, the actual loss satisfies
$$
\Delta=E_A+\operatorname{Tr}\bigl(A(\log B_0-\log B)\bigr),
\qquad E_A=D(A\Vert A_0).
$$
The reference logarithms differ only on the active space $vG\oplus uD$, where after dividing both reference matrices by $1-q$ the blocks are as in Lemma 871.1 with $M=h^2 S$, $D=H_D$ and $V=thJ_r\sqrt{H_D}$. The compression of the actual source to this space is positive. Its upper diagonal block is $\pi S$ with $\pi=\langle v,Pv\rangle$, and its cross block is $X_{vu}$, the retained $v,u$ entry of the added source block $X$. Thus it pairs nonnegatively with the positive remainder in Lemma 871.1. In the notation of Theorem 868.1, the upper diagonal of the displayed lower bound gives $\mathscr B$ on tracing against $\pi S$. Its mixed blocks give $-2\operatorname{Re}\sum_{ij}\overline{k_{ij}}\langle v,X_{ij}u\rangle$. These are precisely the corresponding Schur integrals evaluated in the eigenbases of $S,H_D$. The full pinched entropy estimate gives $E_A\ge\mathscr Q(X)$, so
$$
\Delta\ge\mathscr E(X)
$$
with the joint quadratic of Theorem 868.1.

The scalar estimates and the normalized-root bound of Theorem 868.1 hold before applying its rate hypothesis. They give
$$
e\le\left[2\sqrt{c\bigl(\gamma(1+9/\ell_*)+1/\ell_*\bigr)}
     +C(t+h)\right]\sqrt{\mathscr E(X)},
\qquad
\ell_*=\min_{ij}\{\log(s_i/d_j)-a_P\}\longrightarrow\infty ,
$$
where $s_i,d_j$ are the spectra of $S,H_D$ and $a_P=\log(\lambda_{\max}(P)/\lambda_{\min}(P))$. In particular the filtered root energy is bounded by the completed energy for every spectrum, as shown there by $g-f^2/\ell\ge c_0\rho^2$. The new exact entropy bound and $c\to1$ yield the asserted coefficient. Sharpness follows from the scalar construction with $X=0$ in Theorem 865.1. $\square$

**Corollary 871.3 (Arbitrary physical source coherence throughout the fixed-main-data chart).** Use the states of §865 with fixed main perturbations and add an arbitrary physical source cross block with its adjoint as in Proposition 866.2. Then $\limsup e^2/\Delta\le6$ on the positive-loss sequences covered by that chart.

*Proof.* The main-window energy is fixed. If it is positive, then $c\mathcal E_G+E_D$ is bounded below, so Proposition 866.2 gives the result. If it is zero, apply Theorem 871.2 and $\gamma\le\|P\|_\infty\le1$. $\square$

## 追加锚（本行以下为增补区）

## 872. A common comparison for finitely many physical cancellation labels

**Theorem 872.1 (Finite-label pure experiment on a common retained marginal).** Keep the scalar reference $B$ of Proposition 868.2, its rotation sine $s$, and the background $A_0=P\otimes(c\oplus d)$. Fix finitely many distinct real labels $a_i$ and take $A(a_i)=A_0+X(a_i)+X(a_i)^*$ at each label, where the added upper cross block between environment windows is
$$
X(a_i)=cs(1-a_i/n)P|v\rangle\langle u|.
$$
The states are faithful eventually and have the same retained marginal $P$. Let $Ns^2/n^2\to\lambda\in(0,\infty)$. Then the $N$-copy experiment converges in both deficiencies, with a common channel for all labels in each direction, to the pure states with Gram matrix
$$
G_{ij}=\exp\bigl(-\tfrac12\pi\lambda(a_i-a_j)^2\bigr),
\qquad \pi=\langle v,Pv\rangle .
$$
If the label set contains $a=2$, its state may instead be the actual scalar cancellation source of Proposition 868.2.

*Proof.* The normalized added source cross is $O(s/\sqrt d)=O(h)$ at every fixed label. Thus the states are faithful and partial trace gives $P$ exactly.

For label $a_i$ let $\theta_i=\arcsin(s(1-a_i/n))$. The comparison of Theorem 870.1 shows that the physical crossed states are trace-close on $N$ copies to $U_{\theta_i}A_0U_{\theta_i}^*$ on $N$ copies. Its argument uses an $O(s^2)$ diagonal error and a mixed error $O(ds+s^3)=o(s/n)$. The optional replacement at label two changes the mixed block by $o(s/n)$ by Proposition 868.2, with the same comparison. A common conjugation by $U_{\arcsin s}^*$ leaves rotation angles $\delta_i=\theta_i-\arcsin s$ whose differences satisfy $(\delta_i-\delta_j)/(s/n)\to-(a_i-a_j)$.

A useful finite-dimensional fact is that finite families of unit vectors with Gram matrices converging to a positive definite $G$ can be compared by a single isometry on their spans with vector errors tending to zero. Let $T_n$ have the vectors as columns. Then $T_n(T_n^*T_n)^{-1/2}$ is an isometry on the abstract label space for all sufficiently large $n$. Its columns give a common ambient identification, with column coordinates $(T_n^*T_n)^{1/2}e_i$. Continuity of the matrix square root gives the claim. The Gaussian matrix $G$ is positive definite for distinct labels. For example it is the Gram matrix of the functions $e^{ia_i x}$ of a real Gaussian variable of positive variance. A nonzero finite linear combination of these functions cannot vanish almost everywhere, since analyticity and the Vandermonde matrix of derivatives at zero would force all its coefficients to vanish.

Use canonical purifications of the rotated states, choosing the same purifying factor for all labels. Their $N$-copy Gram entries are $(1-p_n(1-\cos(\delta_i-\delta_j)))^N$ for $p_n=c\pi+d(1-\pi)$. They converge to $G_{ij}$. The isometry just constructed followed by partial trace gives a forward channel. For the reverse channel, use the active projections and spin blocks from Theorem 870.1. The laws of their labels $M,j$ agree for all hypotheses. The highest-weight replacement on each block has the same vanishing uniform error there. The Gram entries of the rotated highest-weight vectors are $\cos(\delta_i-\delta_j)^{2j}$. As $2js^2/n^2\to\pi\lambda$ in probability, these Grams converge jointly in probability to $G$. On blocks whose Gram is close enough to $G$, use the same polar isometry construction as above, now in reverse. Extend the channel by a constant state outside the spanned space. On the remaining blocks the entire output may be replaced by a constant. Their common probability tends to zero and all errors are bounded. Forgetting the labels and transferring back from the rotated models gives the two-way comparison. $\square$

**Corollary 872.2 (Strict three-label loss under the same partial trace).** Let $a_1=-b$, $a_2=0$, $a_3=b$ in Theorem 872.1 and suppose $\exp(-\pi\lambda b^2/2)\le1/24$. At the scale of that theorem, the asymptotically optimal common recovery deficiency from the retained experiment is at least $7/12$, with trace distance normalized by $1/2$. Every two-label restriction has deficiency at most $1/2$. The partial trace is the same channel on all three physical states at every parameter.

*Proof.* Because all retained outputs equal $P^{\otimes N}$, any common decoder has the same output density at all three labels. Conversely, constant replacement realizes every density as this common output. The deficiency is therefore the infimum over all densities of the maximum of the three normalized trace distances. This radius changes by at most $\varepsilon$ under two-way comparison with error at most $\varepsilon$ on every label, by contractivity applied to any candidate common output in each direction. Its limit is thus the radius of the pure experiment of Theorem 872.1.

Realize that experiment by the vectors $G^{1/2}e_i$ in three dimensions. The row-sum bound gives $\|G-I\|\le2/24$, and the spectral square-root identity gives $\|G^{1/2}-I\|\le2/24$. The normalized trace distance between the projector onto each such vector and the corresponding coordinate projector is at most their vector distance, hence at most $1/12$. The radius of the three orthogonal coordinate projectors is $2/3$. Indeed a coordinate measurement makes the distance to the $i$th one at least $1-\langle e_i,\sigma e_i\rangle$ for a proposed center $\sigma$, and the maximally mixed state attains $2/3$. The triangle inequality gives radius at least $2/3-1/12=7/12$ for the pure three-label experiment. For two states their arithmetic mean always has radius at most $1/2$. $\square$

## 追加锚（本行以下为增补区）

## 873. Uniform comparison on a compact interval of cancellation labels

In the forward-channel constructions of §§870 and 872, use a single purification $|\Psi_0\rangle$ of the common background $A_0$. For a rotation angle $\delta_i$ the purification is $(U_{\delta_i}\otimes I)|\Psi_0\rangle$. This specifies the common purifying coordinates and gives the overlaps $\operatorname{Tr}(A_0 U_{\delta_i}^*U_{\delta_j})$ used there.

**Theorem 873.1 (Compact-label pure experiment).** Keep the scalar states $A(a)$ of Theorem 872.1 and let $a$ range over a fixed compact real interval $I$. At $Ns^2/n^2\to\lambda\in(0,\infty)$ the physical product experiment and the pure Gaussian Gram experiment of §872 have both randomization deficiencies tending to zero uniformly over $I$. Each comparison uses one channel for the entire interval. All physical states have retained marginal $P$.

*Proof.* Set $\delta(a)=\arcsin(s(1-a/n))-\arcsin s$. Uniformly on $I$, the $N$-copy comparison in Theorem 872.1 has vanishing error. Indeed its one-copy bounds use only a uniform bound on $|a|$, and the mixed error is $O(ds+s^3)$ while the diagonal error is $O(s^2)$. Apply the product Sylvester bound of Theorem 870.1. After common conjugation the compared states are $U_{\delta(a)}A_0 U_{\delta(a)}^*$ on each copy. On the given interval,
$$
|\delta(a)-\delta(b)|\le C(s/n)|a-b|.
$$
Write $\sigma_{n,a}$ for the product of the rotated states. The above purifications of $\sigma_{n,a},\sigma_{n,b}$ have overlap
$$
\bigl(1-p_n(1-\cos(\delta(a)-\delta(b)))\bigr)^N,\qquad
p_n=c\pi+d(1-\pi).
$$
Contractivity under partial trace and the pure trace-distance formula show that their normalized trace distance is at most $C|a-b|$, uniformly in $n$ sufficiently large. Here use $1-(1-x)^{2N}\le2Nx$ and $Ns^2/n^2=O(1)$. Thus the original physical experiments have this modulus up to a uniform $o(1)$ error. For the pure limit, take the functions $\psi_a(x)=e^{iax}$ in the Hilbert space of a centered real Gaussian of variance $\pi\lambda$. Their Gram entries are as in Theorem 872.1 and their normalized trace distance has the same Lipschitz bound.

For any fixed mesh width $\varepsilon>0$, take a finite $\varepsilon$-net in $I$ and apply Theorem 872.1 on the net. Regard the limiting finite span there as a subspace of the Gaussian Hilbert space. The forward channel from this subspace extends to the full Hilbert space by replacing its orthogonal complement with a fixed output. The reverse channel is followed by the inclusion into the same Hilbert space. For any $a\in I$, choose a net point within $\varepsilon$. Contractivity for each fixed channel and the two moduli bound its error at $a$ by its net error plus $C\varepsilon+o(1)$. Taking the limit superior in $n$, then sending $\varepsilon$ to zero, proves both uniform deficiency limits. The retained marginal identity holds at every label exactly as in Theorem 872.1. $\square$

**Corollary 873.2 (Recovery radius on widening intervals).** Let $D_M$ be the limiting common reverse deficiency from the fixed retained experiment on $a\in[-M,M]$, with trace distance normalized by $1/2$. For fixed $\lambda>0$ it satisfies $D_M\to1$ as $M\to\infty$.

*Proof.* Theorem 873.1 and the constant retained output identify $D_M$ with the radius of the corresponding family of pure states under trace distance. For any integer $k\ge2$, take $k$ equally spaced labels separated by $b$ in the interval, once $M$ is large enough. The row-sum norm of their Gram matrix minus the identity is bounded by
$$
2\sum_{m\ge1}e^{-\pi\lambda b^2m^2/2}.
$$
Choose $b$ large enough that this is at most $1/k$. As in Corollary 872.2, their pure projections can be identified with states within $1/k$ in normalized trace distance of $k$ orthogonal projections. The orthogonal radius is $1-1/k$ by the coordinate measurement and the uniform state. The same lower bound and comparison remain valid in the full Gaussian Hilbert space, since the coordinate measurement may include the complement as an additional outcome. Thus $D_M\ge1-2/k$ eventually for each $k$. The upper bound is one. $\square$

## 追加锚（本行以下为增补区）

## 874. Joint widening of the physical cancellation experiment

**Theorem 874.1 (Uniform comparison on simultaneously widening intervals).** In the scalar model of Theorem 872.1, use the explicit physical source $A(a)$ for every label $a\in[-M_n,M_n]$. Let $Ns^2/n^2\to\lambda\in(0,\infty)$ and assume
$$
n h(1+M_n/n)^2\longrightarrow0 .
$$
Then the two deficiencies to the pure Gaussian experiment with Gram function $\exp(-\pi\lambda(a-b)^2/2)$ tend to zero uniformly over the full interval. Each direction uses one channel for all its labels at that $n$. The marginal after the physical partial trace is the same $P^{\otimes N}$ for every label. If also $M_n\to\infty$, the common reverse deficiency from that marginal tends to one, using half the trace norm.

*Proof.* Write $F_n=1+M_n/n$ and keep $d=e^{-n^2}$, $h=e^{-n}$ and $s\sim h\sqrt d/c$ as in §868. Put
$$
\theta(a)=\arcsin(s(1-a/n)),\qquad \delta(a)=\theta(a)-\arcsin s .
$$
The arguments of these inverse sines have absolute value at most $s F_n=o(1)$ uniformly. The rotated physical background $U_{\theta(a)}A_0U_{\theta(a)}^*$ has diagonal block differences $O(s^2 F_n^2)$ from $A(a)$ and mixed block difference $O(ds F_n+s^3 F_n^3)$, by the rotation formula from Theorem 870.1. The two states have a common lower bound $(1-o(1))A_0$. Indeed the relative diagonal error is $O(s^2 F_n^2/d)$ and the relative mixed scale is $O(s F_n/\sqrt d)$, both tending to zero. The Sylvester product comparison used in Theorem 870.1 now bounds the $N$-copy trace error by
$$
C\sqrt N\bigl(s^2 F_n^2/\sqrt d+ds F_n+s^3 F_n^3\bigr)=o(1).
$$
For the first term use $\sqrt N=O(n/s)$ and $s/\sqrt d=O(h)$. For the other terms use $F_n=o((nh)^{-1/2})$ from the hypothesis and the explicit size of $d,s$. Positivity of the actual crossed states also follows directly from the same relative mixed bound. Conjugate the rotated model by the common $U_{\arcsin s}^*$.

We use a common comparison of symmetric tensor vectors with coherent states. Write
$$
|z\rangle=e^{-z^2/2}\sum_{l\ge0}\frac{z^l}{\sqrt{l!}}|l\rangle
$$
for real $z$ in the number basis. In the symmetric space on $k$ qubits use the isometry into this basis sending the weight-$l$ unit vector to $|l\rangle$. Then the image of $(\sqrt{1-x^2}|0\rangle+x|1\rangle)^{\otimes k}$ differs from $|\sqrt k\,x\rangle$ in squared vector norm by at most $2 k x^4$. Indeed the squared coefficients are binomial and Poisson probabilities of mean $kx^2$, with common signs on their shared support. The sum of squared differences of their square roots is bounded by the sum of absolute probability differences. The total variation bound $kx^4$ follows by comparing each Bernoulli variable of mean $x^2$ with an independent Poisson variable of that mean and taking the sum. The inverse of the symmetric-space isometry, followed by constant replacement on the complement of its range, defines a reverse channel with the same vanishing trace error whenever $k x^4\to0$.

For the channel from the pure limit to the physical experiment, first use a single purification $|\Psi\rangle$ of $A_0$. Suppress the tensor identity on its auxiliary factor. Let $\Pi$ be the active projection, let $K$ be the skew-adjoint generator of its real rotation, and put $p_n=\|\Pi\Psi\|^2=c\pi+d(1-\pi)$. Then $K\Psi$ is orthogonal to $\Psi$ since $\operatorname{Tr}(A_0K)=0$, and its norm is $\sqrt{p_n}$. The rotated purification is
$$
U_\delta|\Psi\rangle=|\Psi\rangle+(\cos\delta-1)\Pi|\Psi\rangle+\sin\delta\,K|\Psi\rangle.
$$
Its vector distance from $\sqrt{1-p_n\sin^2\delta}\,|\Psi\rangle+\sin\delta\,K|\Psi\rangle$ is $O(\delta^2)$. Both are unit vectors, so the trace error of their $N$-fold pure powers is $O(\sqrt N\,\delta^2)$. This tends to zero uniformly, since $\sup|\delta|\le C sM_n/n$ and $sM_n^2/n=o(1)$. Apply the symmetric-space comparison at $k=N$, $x=\sqrt{p_n}\sin\delta$, and discard the purifying registers. This is one channel from the coherent-state family with amplitudes $z_{n,a}=\sqrt{Np_n}\sin\delta(a)$ to the rotated experiment. Its error vanishes uniformly.

For the other direction use the active count $M$ and spin block $j$ of Theorem 870.1. Replace each spin state by the corresponding rotated highest-weight vector at the same uniform error, and map its symmetric space of $2j$ qubits into the number basis. Its image is uniformly close to the coherent state of amplitude $\sqrt{2j}\sin\delta(a)$ by the same binomial comparison, since $2j\le N$ and $N\sup_a\sin^4\delta(a)=o(1)$. The two amplitudes can be compared before forgetting the block label. The inequality $|\sqrt x-\sqrt y|\le|x-y|/\sqrt y$ for $y>0$, the binomial variance and the magnetic-number argument of Theorem 870.1 give
$$
\mathbb E|\sqrt{2j}-\sqrt{Np_n}|
\le \frac{\mathbb E|M-Np_n|+2\mathbb E(M/2-j)}{\sqrt{Np_n}}
\le C(1+\sqrt N\,\epsilon_n),
\qquad \epsilon_n=d(1-\pi)/p_n.
$$
The normalized trace distance of two real coherent states is at most the absolute difference of their amplitudes. The averaged amplitude error is bounded by $C(sM_n/n+M_n\epsilon_n)$, which tends to zero. The channel in this direction therefore reaches the same family $|z_{n,a}\rangle$ uniformly.

It remains to compare the coherent labels without a rate condition on convergence of $Ns^2/n^2$. Put $\kappa_n=\sqrt{Np_n}s/n\to\kappa=\sqrt{\pi\lambda}$. The mean value formula for $\sin(\arcsin(s(1-a/n))-\arcsin s)$ shows that
$$
\sup_{|a|\le M_n}|z_{n,a}+\kappa_n a|\le C M_n s^2 F_n^2=o(1).
$$
For changing the slope, realize the real coherent family in the unitarily equivalent Gaussian representation $g(x)e^{izx}$ in $L^2(\mathbb R,dx)$, where $g$ is the square root of the standard normal density. Both representations have the same Gram function $\exp(-(z-w)^2/2)$, so the span identification is isometric. The Gaussian representation has dense span by Fourier uniqueness, and the coherent vectors span densely by their power series. Dilation $f(x)\mapsto \sqrt r\,f(rx)$ with $r=\kappa/\kappa_n$ changes the slope to $\kappa$ with vector error $\|\sqrt r\,g(r\,\cdot)-g\|_2=o(1)$ independently of the label. The inverse comparison uses inverse dilation. Reflection adjusts the common sign. Composition proves the two uniform deficiencies.

The partial trace of the added cross block vanishes, giving the stated retained output. For $M_n\to\infty$, use the same $k$ separated labels for all large $n$, as in Corollary 873.2. Their limiting lower bound $1-2/k$ on the common reverse deficiency applies to the full interval for each $k$. Letting $k$ grow proves the result. $\square$

## 追加锚（本行以下为增补区）

## 875. Two directions of reference coupling at a product background

**Theorem 875.1 (Two-way bridge bound at arbitrary spectral depth).** Let $P$ be a fixed faithful retained qubit and let $u,v$ be an orthonormal pair as in §865. On the fixed main space take $S=c\tau_t$ with uniformly positive spectral bounds and trace $c=1-r$. On the finite tail space take $D>0$ of trace $r$, with arbitrary dimension and smallest eigenvalue. The source is $A=A_0+X+X^*$ with $A_0=P\otimes(S\oplus D)$ and arbitrary physical cross block $X$ between the environment windows. In the reference $B/(1-q)$ take the product pinching with retained diagonal blocks $S\oplus D$ and $h^2(S\oplus D)$, where $q=h^2/(1+h^2)$. Add the two disjoint bridges
$$
V_f=th J_f\sqrt D\ \text{from }uD\text{ to }vG,\qquad
V_b=th J_b\sqrt D\ \text{from }vD\text{ to }uG .
$$
Assume both $J_f,J_b$ have bounded Hilbert–Schmidt norm. Then for all relative rates of $t,h,r\downarrow0$, along positive loss,
$$
\limsup \frac{e^2}{\Delta}\le4\gamma,\qquad
\gamma=\frac{\|Pv\|^2}{\langle v,Pv\rangle}.
$$
The coefficient is sharp over this chart. With only $V_b$ present, the ratio tends to zero.

*Proof.* The two active reference subspaces are orthogonal and the relative norm of each off-diagonal bridge from its product diagonal is $O(t)$. Hence the reference is faithful eventually. Partial trace of either cross block vanishes, so the source and reference have retained marginals $P$ and $Q$ respectively. Denote $\pi_v=\langle v,Pv\rangle$, $\pi_u=\langle u,Pu\rangle$, the eigenvalues of $S,D$ by $s_i,d_j$, and set $b_f=J_f\sqrt D$, $b_b=J_b\sqrt D$. Write $\ell_{ij}=\log(s_i/d_j)-a_P$ with $a_P$ from Theorem 868.1 and $\ell_*=\min_{ij}\ell_{ij}\to\infty$. By Lemma 867.1 the pinched-source entropy lower bound is the same $\mathscr Q(X)$ as in §868.

In each environment block use the retained inner product $\operatorname{Tr}(Y^*P^{-1}Z)$. The directions $P|v\rangle\langle u|$ and $P|u\rangle\langle v|$ are orthogonal because their right vectors are orthogonal. Their squared norms are $\pi_v,\pi_u$. Decompose $X$ in these directions with scalar components $z_{f,ij},z_{b,ij}$ and a perpendicular component $X^\perp$. The source term $\mathscr Q$ splits exactly accordingly. The loss is $D(A\Vert A_0)+\operatorname{Tr}(A(\log B_0-\log B))$ with the pinched product reference $B_0$. The two logarithmic corrections are supported on the separate active spaces.

On $vG\oplus uD$, use Lemma 871.1 paired with the positive source compression. The first diagonal term and linear mixed pairing, combined with the forward source component, give exactly the parallel completed energy $\mathscr E_f$ of §868. Here and below the perpendicular and reverse source costs are kept separate from $\mathscr E_f$. With $\sigma_f=t\|M_f\|_2$ and $(M_f)_{ij}=(b_f)_{ij}/(\sqrt{d_j}+h\sqrt{s_i})$, §868 gives $\sigma_f^2\le C\mathscr E_f$ and
$$
2\|X_f-T_f\|_1\le 2\sqrt{c\gamma(1+9/\ell_*)}\sqrt{\mathscr E_f},
\qquad (T_f)_{ij}=t\sqrt{s_i}(M_f)_{ij}P|v\rangle\langle u|.
$$
Here $X_f$ is the forward projection of $X$.

On $uG\oplus vD$, keep both of the second-order diagonal terms in the reference logarithm. Let $A_\xi=S+\xi I$, $D_\xi=h^2D+\xi I$, $E_\xi=V_bD_\xi^{-1}V_b^*$, and $F_\xi=A_\xi-E_\xi$. Then $(1-Ct^2)A_\xi\le F_\xi\le A_\xi$. The inverse identity in Lemma 871.1 gives the top quadratic and the additional top diagonal $G_\xi G_\xi^*$ with $G_\xi=A_\xi^{-1}E_\xi F_\xi^{-1/2}$. The bottom inverse difference is $W_\xi^*W_\xi$ with $W_\xi=F_\xi^{-1/2}V_bD_\xi^{-1}$. It is bounded below by its quadratic version with $F_\xi^{-1}$ replaced by $A_\xi^{-1}$. The nonlinear mixed remainder is $-G_\xi W_\xi$. We can retain the stated lower bound for the bottom diagonal and absorb the nonlinear mixed remainder into the additional top term. In detail,
$$
\int_0^\infty W_\xi^*W_\xi\,d\xi\le Ct^2 I
$$
by $F_\xi^{-1}\le C/(1+\xi)$, $J_b^*J_b\le CI$ and $h^2d_j\int_0^\infty(h^2 d_j+\xi)^{-2}d\xi=1$. Pair the mixed remainder with $X_{uv}$, the retained $u,v$ entry of $X$. Cauchy–Schwarz with $S^{1/2}G_\xi$ and $W_\xi X_{uv}^* S^{-1/2}$, followed by completion against $\pi_u\int\|S^{1/2}G_\xi\|_2^2$, gives a loss at most $Ct^2\|X_{uv}\|_2^2$.

To evaluate the reverse quadratic, put $y=h^2d_j/s_i$, $a=th(b_b)_{ij}$ for each $(i,j)$, and use $f,g$ of §868. Its top diagonal trace is $\pi_u |a|^2g(y)/s_i$, and the linear mixed coefficient is $a f(y)/s_i$. The bottom quadratic trace is
$$
\pi_v\frac{t^2|(b_b)_{ij}|^2}{s_i}
\int_0^\infty\frac{dx}{(1+x)^2(1+yx)}.
$$
These are obtained by substituting $\xi=s_i x$ and $\xi=h^2d_j x$ on the respective diagonal terms. Let $\mathscr E_b$ be their sum with the reverse source cost and its signed linear pairing. Completing in each $z_{b,ij}$ gives center $a f(y)/\ell_{ij}$ and residual coefficient
$$
\pi_u\frac{|a|^2}{s_i}\left(g(y)-f(y)^2/\ell_{ij}\right)
+\pi_v\frac{t^2|(b_b)_{ij}|^2}{s_i}
\int_0^\infty\frac{dx}{(1+x)^2(1+yx)}.
$$
The integral tends to one uniformly because $y\le C h^2 r$. Set $\Lambda=\log(1/h^2)$ and $K=-\log y=\ell_{ij}+\Lambda+a_P$. For all sufficiently small parameters $g(y)\ge K-1$ and $f(y)\le K+1$, so
$$
g(y)-f(y)^2/\ell_{ij}
\ge-(\Lambda+a_P+3)-(\Lambda+a_P+1)^2/\ell_{ij}.
$$
Multiplying this bound by $h^2$ gives $o(1)$ uniformly in $i,j$. Thus $\mathscr E_b$ controls $\sigma_b^2=t^2\|b_b\|_2^2$ and the whole reverse weighted squared distance to its center. The center has Hilbert–Schmidt norm at most $C h(1+\Lambda)\sigma_b$, using the formula and $\ell_*\ge1$ eventually. This and the weighted distances give $\|X_b\|_1=o(\sqrt{\mathscr E_b})$ because the main dimension is fixed. The perpendicular source cost gives $\|X^\perp\|_1\le C\sqrt{\mathscr Q(X^\perp)/\ell_*}$. Also $X_{uv}$ depends only on the reverse component, since the other retained directions are orthogonal to $P|u\rangle\langle v|$. Consequently for $\mathscr E=\mathscr E_f+\mathscr E_b+\mathscr Q(X^\perp)$ the preceding entropy bounds yield
$$
\Delta\ge\mathscr E-Ct^2\|X_{uv}\|_2^2\ge (1-o(1))\mathscr E .
$$

It remains to compare the recovered state, for which the two square-root blocks are still separate before multiplication by $P$. The forward normalized root, with the root correction measured in Hilbert–Schmidt norm, has total defect $O(\sigma_f)$ from the corresponding product root. Its leading returned cross block is $T_f$ and the error in the return around that product is $O((t+h)\sigma_f)$ by the proof of Theorem 868.1. The reverse mixed root in its upper row has norm $O(h\sigma_b)$ and in its lower row after division by $h$ has norm $O(\sigma_b)$. Indeed the integral weight for the mixed resolvent is $\sqrt{\xi}$ and each column uses
$$
\int_0^\infty\frac{\sqrt{\xi}\,d\xi}{(1+\xi)(h^2d_j+\xi)}
=\frac{\pi_{\rm circ}}{1+h\sqrt{d_j}}.
$$
Here $\pi_{\rm circ}$ is the circle constant. The main diagonal square-root correction has trace norm $O(t^2h^2\|b_b\|_2^2)$, using the integral with $(1+\xi)^{-2}(h^2d_j+\xi)^{-1}$. The tail diagonal correction after division by $h$ has trace norm at most
$$
C t^2h\sum_j\|(b_b)_{\cdot j}\|_2^2
       \int_0^\infty\frac{\sqrt{\xi}\,d\xi}{(h^2d_j+\xi)^2}
\le C t^2\sum_j \|(b_b)_{\cdot j}\|_2^2/\sqrt{d_j}
\le Ct\sigma_b .
$$
These diagonal bounds follow from positivity of the diagonal resolvent differences and $F_\xi^{-1}\le C/(1+\xi)$. The final inequality uses $\sum_j\|(b_b)_{\cdot j}\|_2^2/d_j=\|J_b\|_2^2$. In the return product the reverse lower mixed row meets the product root on the tail, which has operator norm at most $\sqrt r$. The upper mixed row contributes $O(h\sigma_b)$ there by Schatten Hölder. Therefore the reverse linear return correction has trace norm $O((t+h+\sqrt r)\sigma_b)$, including the diagonal corrections. The quadratic mixed products of the two normalized-root defects cost $O((\sigma_f+\sigma_b)^2)=O(t(\sigma_f+\sigma_b))$. The full return is consequently $A_0+T_f+T_f^*$ up to $o(\sqrt{\mathscr E})$ in trace norm.

Combining the forward residual bound with the negligible reverse and perpendicular source components gives $e\le(2\sqrt\gamma+o(1))\sqrt{\mathscr E}$, which proves the assertion. If $V_f=0$, the forward source term has only its weighted quadratic and is also negligible at the same scale. The attaining sequence in §865 has $V_b=0$ and belongs to this chart. $\square$

## 追加锚（本行以下为增补区）

## 876. A Poisson experiment at the positivity boundary

**Theorem 876.1 (Support opening and failure of uniform Gaussian comparison).** Use the physical scalar states of Theorem 872.1, with $Ns^2/n^2\to\lambda\in(0,\infty)$. Define
$$
m=\langle u,P^{-1}u\rangle,\quad
\kappa_0=\pi m,\quad x_*=\sqrt{cd/\kappa_0},\quad
a_*=n(1-x_*/(cs)).
$$
Here $a_*$ is the left endpoint of the physical positivity interval. For $\eta\in[0,L]$ with fixed finite $L$, take the labels
$$
a_{n,\eta}=a_*+\frac{h}{n}(\eta+1/n).
$$
The states at all these labels are faithful and have retained marginal $P$. The product experiment converges in both deficiencies, uniformly on $\eta\in[0,L]$, to the classical Poisson experiment of means
$$
\omega\eta,\qquad
\omega=\frac{2\lambda\pi m^2}{\sqrt{\kappa_0}\,\|P^{-1}u\|^2}>0 .
$$
For the widening interval $[-M_n,M_n]$ with $M_n=-a_*-h/n^2$, every state is faithful eventually. If $L\ge1$, the deficiency from the pure Gaussian experiment of §874 to the physical experiment on this interval has limit inferior at least $(1-e^{-\omega})/2$, in the convention of half the trace norm.

*Proof.* Use environment block order. The source diagonal is $cP\oplus dP$ and the upper mixed block is $x P|v\rangle\langle u|$ with $x=cs(1-a/n)$. Its Schur complement on the tail is $dP-(x^2\pi/c)|u\rangle\langle u|$. Positivity is exactly $|x|\le x_*$, and is strict in the interior. At $x=x_*$ write $A_*$ for the rank-three boundary state. A kernel vector is
$$
w_*=\bigl(-x_*m v/c,\ P^{-1}u\bigr),\qquad
Z_*=\|w_*\|^2 .
$$
Let $E_*$ be its unit-vector projection. At an inward displacement $a-a_*$ the probability of $E_*$ is exactly
$$
p(a)=\frac{2x_*s\pi m^2}{n Z_*}(a-a_*).
$$
Indeed its expectation at the endpoint vanishes and the mixed block changes by $-cs(a-a_*)P|v\rangle\langle u|/n$. The linear pairing with the kernel vector gives the displayed formula. As $s\sim h\sqrt d/c$, this proves $Np(a_{n,\eta})\to\omega\eta$ uniformly on the compact interval.

We compare the actual source at these labels to the orthogonally supported mixture
$$
L_{n,\eta}=(1-p(a_{n,\eta}))A_*+p(a_{n,\eta})E_* .
$$
Put $w=1-x/x_*$, so $0<w=O(h^2/n^2)$ uniformly. Then $p(a)$ is bounded above and below by positive constants times $dw$, using the same exact formula. The difference of the actual state from $A_*$ has only environment cross blocks, of Hilbert–Schmidt size $O(\sqrt d\,w)$. To handle this difference at the kernel, split the space into the two high eigenvectors of $A_*$ and its two-dimensional low spectral subspace. The high eigenvalues have a positive uniform floor, and the other positive eigenvalue is of order $d$. To see these facts, the block Schur congruence takes $A_*$ to the direct sum of $cP$ and its rank-one tail Schur complement. The multiplier and its inverse are uniformly bounded, and the positive eigenvalue of that complement is a fixed positive multiple of $d$. The low eigenvectors have main component $O(\sqrt d)$, by solving their upper eigenvector equation using the main spectral floor. The low-to-low compression of the difference from $A_*$ is consequently $O(dw)$ in Hilbert–Schmidt norm. The same bounds hold for $A(a)-L_{n,\eta}$, since adding the mixture correction has norm $O(dw)$, and its kernel-to-kernel entry is zero by definition of $p(a)$.

In this common spectral basis, the relative operator $L_{n,\eta}^{-1/2}(A(a)-L_{n,\eta})L_{n,\eta}^{-1/2}$ has norm $O(\sqrt w)$. For entries meeting the kernel, use the respective high-to-low and low-to-low bounds divided by $\sqrt{dw}$ and by $\sqrt{d\cdot dw}$. For all other entries the normalized errors are $O(w)$ using the positive floors above. Thus the Sylvester bound of Theorem 869.1 applies with background $L_{n,\eta}$. On entries meeting the high subspace the denominator has a positive floor and the numerator has squared norm $O(dw^2)$. On low-to-low entries with at least one nonkernel index the denominator has floor of order $d$ and the squared norm is $O(d^2w^2)$. The remaining entry vanishes exactly. Hence the one-copy squared Hilbert–Schmidt root error is $O(dw^2)$ uniformly. Since $Nd=O(n^2/h^2)$, the product trace error tends to zero.

The mixture product experiment is exactly equivalent to the binomial count with parameters $N,p(a)$. The channel to the count measures $E_*$ on each copy. The channel back uses the count to choose uniformly the occupied positions, puts $E_*$ in these positions, and puts $A_*$ in the others. This reproduces the mixture product. The binomial-to-Poisson total variation bound is $Np(a)^2$, tending to zero uniformly, and Poisson laws converge uniformly here as their bounded means converge, by the coupling for a change of mean. Counts exceeding $N$ can be mapped to a fixed output in the reverse channel. This proves the two-way Poisson limit.

For the final claim the entire interval $[-M_n,M_n]$ lies strictly inside the positivity interval $[a_*,2n-a_*]$, and it contains the labels $a_{n,0},a_{n,1}$ for all large $n$. Their Gaussian states have normalized trace distance tending to zero because their label separation is $h/n$. The physical trace distance has limit inferior at least $1-e^{-\omega}$ by the two Poisson laws. Any common channel from the Gaussian experiment must preserve their vanishing distance up to twice its maximal approximation error, by contractivity and the triangle inequality. This proves the claimed deficiency lower bound. Partial trace is constant on the physical interval since changing the mixed environment block leaves it unchanged. $\square$

## 追加锚（本行以下为增补区）

## 877. Two tail directions at a nonproduct fixed main window

**Lemma 877.1 (Relative Hilbert–Schmidt linearization of the square root).** Let $B_0>0$, $B=B_0+W>0$, and $T=B_0^{-1/2}WB_0^{-1/2}$, with $\|T\|_\infty\le1/2$. Let $Y$ solve $\sqrt{B_0}Y+Y\sqrt{B_0}=W$. In arbitrary finite dimension,
$$
\|B_0^{-1/2}(\sqrt B-\sqrt{B_0})\|_2\le\sqrt2\,\|T\|_2,\qquad
\|B_0^{-1/2}(\sqrt B-\sqrt{B_0}-Y)\|_2\le2\|T\|_2^2.
$$
The subscript $2$ denotes the Hilbert–Schmidt norm.

*Proof.* Set $J=\sqrt B-\sqrt{B_0}$. Its exact mixed Sylvester equation is $\sqrt{B_0}J+J\sqrt B=W$. In left and right eigenbases of $B_0$ and $B$ respectively, the entries of $B_0^{-1/2}J$ are those of $B_0^{-1/2}WB^{-1/2}$ multiplied by $\sqrt{\lambda_j(B)}/(\sqrt{\lambda_i(B_0)}+\sqrt{\lambda_j(B)})$. Each multiplier is at most one. Also $B\ge B_0/2$, so $\|B_0^{1/2}B^{-1/2}\|_\infty\le\sqrt2$. This proves the first estimate. The equal-diagonal Sylvester equation for $J-Y$ has right-hand side $-J^2$. The same entrywise comparison now bounds its relative Hilbert–Schmidt norm by $\|B_0^{-1/2}J^2 B_0^{-1/2}\|_2$. Since $J$ is Hermitian, the latter is bounded by $\|B_0^{-1/2}J\|_2^2$. $\square$

**Theorem 877.2 (Coefficient six with two-way tails and fixed main perturbations).** In the setting of §865 let $c=1-r$, let $D$ denote the tail density of trace $r$, and write
$$
\begin{aligned}
H&=c(\tau+tH_0)\oplus D,\qquad L=c(\tau+tH_1)\oplus D,\\
C&=\begin{pmatrix}cK_0&J_f\sqrt D\\ \sqrt D J_b^*&0\end{pmatrix},\qquad
B/(1-q)=\begin{pmatrix}H&th C^*\\ th C&h^2 L\end{pmatrix}.
\end{aligned}
$$
The main data $P,\tau,F,H_0,H_1,K_0$ are fixed in the chart, with $K_0$ the main coupling of §864. Both $J_f,J_b$ have uniformly bounded Hilbert–Schmidt norm. Take
$$
A^d=c(P\otimes\tau+tF)\oplus (P\otimes D)
$$
and add any cross-window block $X$ and its adjoint to obtain a physical source $A$. Along arbitrary relative rates $t,h,r\downarrow0$ with positive loss, the actual ordinary Petz score has $\limsup e^2/\Delta\le6$. When the fixed main energy vanishes, the bound is the sharp $4\gamma$ of Theorem 875.1.

*Proof.* Let $B_f$ be the reference obtained by setting $J_b=0$. Both references have their original retained marginal $Q$, since each additional environment cross block has zero partial trace. The source has retained marginal $P$. Write $\mathcal B=B/(1-q)$, $\mathcal B_f=B_f/(1-q)$ and $\mathcal B_0=H\oplus h^2 L$. Their off-diagonal perturbations $W=\mathcal B-\mathcal B_0$ and $W_f=\mathcal B_f-\mathcal B_0$ have relative Hilbert–Schmidt norm $O(t)$ with respect to $\mathcal B_0$. In fact the entries of $L^{-1/2}CH^{-1/2}$ are bounded in Hilbert–Schmidt norm. The main part uses the uniform main spectral floor, and the factors $\sqrt D$ cancel the tail inverse roots on the two cross directions. These estimates also give positivity of both references eventually. Put $W_b=W-W_f$ and let $b=J_b\sqrt D$.

Normalize the square-root rows by $R_h=\operatorname{diag}(I,h^{-1}I)$, so $Q^{-1/2}\sqrt B=R_h\sqrt{\mathcal B}$ in the retained order. The operator $R_h\sqrt{\mathcal B_0}=\sqrt H\oplus\sqrt L$ has bounded operator norm. Lemma 877.1 shows that the difference of the two normalized roots is the normalized linear square-root term for $W_b$, up to $O(t^2)$ in Hilbert–Schmidt norm. That linear term joins high main to low tail. Its entries in the spectral bases have numerator $th b_{ij}$ and denominator $\sqrt{\lambda_i(H_G)}+h\sqrt{d_j}$. The main floor makes the Hilbert–Schmidt estimate after row normalization $O(t\|b\|_2)=O(t\sqrt r)$. The two normalized roots consequently differ by $o(t)$. Their squared Hilbert–Schmidt norms both equal two, since $\operatorname{Tr}(Q^{-1}B)=\operatorname{Tr}(Q^{-1}B_f)=2$. The trace norm of the difference of the Petz returns is $o(t)$ by the Schatten product inequality with $P$ in the middle.

We next compare the reference entropy terms on $A^d$. For a Hermitian perturbation $K=W$ or $W_f$, put $R_\xi=(\mathcal B_0+\xi I)^{-1}$ and $U_\xi=R_\xi^{1/2} K R_\xi^{1/2}$. Uniformly $\|U_\xi\|_\infty\le Ct$. The exact resolvent difference is $R_\xi^{1/2}[(I+U_\xi)^{-1}-I]R_\xi^{1/2}$. Its linear term is $-R_\xi K R_\xi$, and its quadratic term is $R_\xi K R_\xi K R_\xi$. The remaining Hermitian term lies between the quadratic term multiplied by $-Ct$ and by $Ct$, by applying the scalar identity for $(1+u)^{-1}$ to $U_\xi$. We may integrate and pair with $A^d$ within these two bounds.

The linear term for $W_b$ has zero trace with $A^d$ because it changes the environment window. In the quadratic trace the mixed terms between $W_b$ and $W_f$ also vanish. The two tail directions occupy disjoint pairs of spaces, while a product of the reverse direction with the main coupling has one main and one tail end. The diagonal environment and retained entries of $A^d$ are bounded by a constant on the main and by a constant times $D$ on the tail. The reverse quadratic trace is at most
$$
C t^2 h^2\sum_j\|b_{\cdot j}\|^2
  \int_0^\infty\frac{d\xi}{(1+\xi)^2(h^2d_j+\xi)}
+
C t^2 h^2\sum_j d_j\|b_{\cdot j}\|^2
  \int_0^\infty\frac{d\xi}{(1+\xi)(h^2d_j+\xi)^2}.
$$
The second term is at most $Ct^2\|b\|_2^2=O(t^2r)$. The first is bounded by $Ct^2 h^2\sum_j \|b_{\cdot j}\|^2(1+|\log(h^2d_j)|)=o(t^2)$. This follows from $\|b_{\cdot j}\|^2=d_j\|(J_b)_{\cdot j}\|^2$, $d_j\le r$, and the vanishing of $x|\log x|$ at zero. For the forward and main directions the quadratic trace is $O(t^2)$. For their low main diagonal integral, bound $C_G(H+\xi I)^{-1}C_G^*$ in operator norm and integrate $h^2/(h^2+\xi)^2$. For their high diagonal trace, each coupled high column of weight $d$ has squared norm at most $C d$ times its squared relative coupling column. This bounds the trace by $Ct^2h^2\int_0^\infty (h^2+\xi)^{-1}(1+\xi)^{-2}d\xi$. The main columns obey the same bound, and all relative coupling columns have bounded sum of squared norms. Here $C_G$ consists of the main rows of $C$ with $J_b$ removed. The integrated logarithm remainders are therefore $O(t^3)$ for both references. In particular
$$
\operatorname{Tr}\bigl(A^d(\log B_f-\log B)\bigr)=o(t^2).
$$

Let $Z=A-A^d$ and $E_A=D(A\Vert A^d)$. The lower bound of Lemma 867.1 applies to this pinched source. Its main block has a fixed positive lower bound, and its tail eigenvalues are at most $r$. Their logarithmic divided differences and the bounded main rank yield $\|Z\|_1\le C\sqrt{E_A/\log(1/r)}$. Relative operator order $(1-Ct)\mathcal B_0\le\mathcal B\le(1+Ct)\mathcal B_0$ gives $\|\log\mathcal B-\log\mathcal B_0\|_\infty\le Ct$ by operator monotonicity. Since $\log\mathcal B_0$ is environment block diagonal, it pairs to zero with $Z$. Hence $|\operatorname{Tr}(Z\log B)|\le Ct\sqrt{E_A/\log(1/r)}$.

If the fixed main energy $\mathcal E_G$ is positive, let $\Delta_f,e_f$ denote the loss and return error on $(A^d,B_f)$. Theorem 865.1 gives $\Delta_f\ge c_1t^2$ eventually and $e_f\le(\sqrt6+o(1))\sqrt{\Delta_f}$. The exact entropy identity and the estimates just proved give
$$
\Delta\ge \Delta_f+E_A-o(t^2)-Ct\sqrt{E_A/\log(1/r)}
         \ge (1-o(1))(\Delta_f+E_A).
$$
The last inequality uses the lower bound for $\Delta_f$ and the arithmetic-geometric mean inequality. The actual recovery error is bounded by $e_f+o(t)+C\sqrt{E_A/\log(1/r)}$, which is at most $(\sqrt6+o(1))\sqrt{\Delta_f+E_A}$ by Cauchy–Schwarz. This proves the assertion on the positive branch. When $\mathcal E_G=0$, the exact characterization in §865 gives $H_0=H_1$, $F=P\otimes H_0$ and $K_0=0$. The two bridges then lie on the disjoint active spaces of Theorem 875.1 at the exact product background, giving its sharper conclusion. $\square$

## 追加锚（本行以下为增补区）

## 878. Widening of the physical support-opening layer

**Lemma 878.1 (Uniform change of intensity for Poisson experiments).** If $r_n\to1$ with $r_n>0$, the two experiments $\operatorname{Pois}(\mu)$ and $\operatorname{Pois}(r_n\mu)$ on $\mu\ge0$ have both randomization deficiencies tending to zero, uniformly in the intensity.

*Proof.* For $0<r\le1$, independent thinning of each count with retention probability $r$ gives the exact channel from mean $\mu$ to $r\mu$. For $r\ge1$, from an observed $K$ append a conditionally independent Poisson count of mean $(r-1)K$ and output their sum. The ideal extra count has constant mean $(r-1)\mu$ and is independent of $K$. The total variation distance between the two outputs is bounded by the average conditional total variation distance of the added counts. For two Poisson means $a,b$ the affinity is $\exp(-(\sqrt a-\sqrt b)^2/2)$ by summing the series for the two laws. Cauchy–Schwarz gives their total variation distance at most $|\sqrt a-\sqrt b|$. Thus the average conditional error is at most
$$
\sqrt{r-1}\ \mathbb E|\sqrt K-\sqrt\mu|\le\sqrt{r-1}.
$$
For $\mu>0$ use $(\sqrt K-\sqrt\mu)^2\le(K-\mu)^2/\mu$, and $\mu=0$ gives equality of the outputs. Apply these two channels also to the reverse ratio $r_n^{-1}$. $\square$

**Theorem 878.2 (Uniform Poisson layer and maximal Gaussian deficiency).** Use the physical states and parameters of Theorem 876.1 with $Ns^2/n^2\to\lambda>0$, and now let $0\le\eta\le L_n$, where $L_n$ may grow and
$$
(h/n)(1+L_n)\longrightarrow0 .
$$
For the labels $a_{n,\eta}=a_*+(h/n)(\eta+1/n)$, the states are eventually faithful uniformly, and the physical product experiments and $\operatorname{Pois}(\omega\eta)$ are equivalent in both randomization deficiencies with error tending to zero uniformly over this layer. The rate $\omega$ is that of Theorem 876.1. If $L_n\to\infty$, the deficiency from the pure Gaussian experiment of §874 to the physical experiment on the entire faithful interval from Theorem 876.1 tends to one. The same conclusion holds when the input experiment is the fixed retained marginal.

*Proof.* Keep the notation $E_*,A_*,x_*,p(a)$ of Theorem 876.1. The relative inward displacement $w=1-x/x_*$ satisfies $0<w\le C(h^2/n^2)(L_n+1/n)=o(1)$ uniformly, so the states lie strictly inside the positivity interval. The one-copy estimates in that proof are uniform for all sufficiently small $w$. In particular the comparison with $(1-p(a))A_*+p(a)E_*$ gives squared root distance at most $Cdw^2$. Thus the product trace error is bounded by $C(h/n)(L_n+1/n)$, using $Nd=O(n^2/h^2)$. The same count and conditional preparation channels compare the mixtures with their binomial count. Here $Np(a)^2\le C d(h/n)^2(L_n+1/n)^2=o(1)$, so the Poisson approximation remains uniform.

The Poisson means at this step are exactly $\omega_n(\eta+1/n)$, where
$$
\omega_n=\frac{2N x_*s\pi m^2 h}{n^2 Z_*}\longrightarrow\omega.
$$
The additive shift has uniform total variation effect at most $\omega_n/n$ by a coupling with an independent Poisson count. Lemma 878.1 gives the common forward and reverse changes of scale between $\omega_n\eta$ and $\omega\eta$. This proves the two error bounds with no additional rate requirement on $\omega_n$.

To see the deficiency claim, fix $k\ge2$ and $\varepsilon>0$. Choose $k$ finite values $\eta_i$ such that the Poisson laws of means $\omega\eta_i$ can be distinguished with error at most $\varepsilon$ under every label. For example, choose the means as $i^2 b^2$ for $i=1,\ldots,k$, place disjoint count intervals with radii smaller than half the consecutive gaps, and use Chebyshev with variance equal to the mean as $b$ grows. These labels belong to the layer and to the faithful interval eventually. The Poisson comparison gives a physical count decision of average success at least $1-\varepsilon-o(1)$ with equal priors. The Gaussian states at the same labels all have distance $o(1)$ from a single Gaussian state, since the original label gaps are of order $h/n$ for these fixed $\eta_i$. Any decision from the Gaussian experiment has average success at most $1/k+o(1)$ by contractivity. If a common channel to the physical experiment has maximal normalized trace error $\delta_n$, applying the physical decision after the channel changes each success probability by at most $\delta_n$. Hence $\liminf\delta_n\ge1-\varepsilon-1/k$. Sending $\varepsilon$ to zero and $k$ to infinity gives the maximal value one. The retained outputs are identical at these labels, so the same argument applies to that input experiment. $\square$

**Corollary 878.3 (Classical Gaussian shifts inside the high-count boundary layer).** Under Theorem 878.2 assume $L_n\to\infty$. Let $\eta_n\to\infty$ satisfy $\eta_n\le L_n/2$ eventually. For bounded real $u$ set $\eta=\eta_n+u\sqrt{\eta_n}$ in the physical layer. Then the resulting experiment is equivalent in both deficiencies, uniformly on every fixed compact interval of $u$, to real normal laws of variance one and means $\sqrt\omega\,u$.

*Proof.* By Theorem 878.2 it suffices to compare the Poisson laws of mean $m=\omega\eta_n+\omega u\sqrt{\eta_n}$. Write $m_0=\omega\eta_n$. Append an independent uniform variable on $[-1/2,1/2]$ to the count and center by $m_0$ and divide by $\sqrt{m_0}$. The resulting density converges in total variation to the stated normal density uniformly in bounded $u$. Indeed on any fixed bounded interval of the normalized coordinate, Stirling's formula on count cells with $k=m_0+O(\sqrt{m_0})$ gives
$$
\sqrt{m_0}\ \Pr(\operatorname{Pois}(m)=k)
=\frac1{\sqrt{2\pi}}\exp\!\left(-\frac{((k-m_0)/\sqrt{m_0}-\sqrt\omega\,u)^2}{2}\right)+o(1)
$$
uniformly there. Changing from the cell center to a point in the cell has uniformly vanishing effect. The tails are uniformly small as the bounded interval grows, by Chebyshev and the normal tail bound. The reverse channel rescales and rounds, with all negative rounded counts sent to zero. This recovers the original count exactly from the jittered law. Contractivity thus gives the other deficiency. $\square$

## 追加锚（本行以下为增补区）

## 879. Vanishing main energy for an environment-pinched source

**Theorem 879.1 (Relative coefficient-six bound with variable main perturbations).** In the chart of Theorem 877.2 take the environment-pinched source $A=A^d$. Allow the main perturbations $F,H_0,H_1,K_0$ to vary in bounded sets subject to the same physical trace constraints. Keep the fixed faithful $P,\tau$ and the fixed separated retained angle. Let the two bridges vary independently with uniformly bounded Hilbert–Schmidt norms for $J_f,J_b$. Along every positive-loss sequence with $t,h,r\to0$, the score satisfies $\limsup e^2/\Delta\le6$. The conclusion is uniform in tail dimension and spectral depth and holds when the main energy and both bridge energies tend to zero together.

*Proof.* Absorb the common product tangent by setting $\widehat\tau=\tau+tH_0$, $S=c\widehat\tau$, $F^\#=F-P\otimes H_0$, and $H^\#=H_1-H_0$. Put $a^2=\|F^\#\|_2^2+\|H^\#\|_2^2+\|K_0\|_2^2$. Let $\mathcal E_G,\mathcal T_G$ be the main energy and residual from Theorem 837.1 at $\widehat\tau$ for $(F^\#,0,H^\#,K_0)$. The completed squares in §837 give $c_1 a^2\le\mathcal E_G\le c_2 a^2$ for uniform positive constants. Indeed the kernel after fixing the high conditional tangent to zero is trivial, and the background ranges over a compact set of faithful densities. When $a>0$, use Theorem 837.1 with small parameter $ta$ and perturbations divided by $a$. Its estimates are uniform for bounded normalized perturbations and a compact faithful background by the uniform resolvent bounds on the main matrices. If only the main coupling is present, the full loss is therefore $t^2 c\mathcal E_G+o(t^2a^2)$, and the residual is $tc\mathcal T_G$ on the main block up to $o_1(ta)$. The tail is exactly recovered in this comparison. These statements hold with zero errors at $a=0$.

Use the scale $\mathcal B=B/(1-q)$. Let $R$ be its retained-block pinching, and let $W_m,W_f,W_b$ be the main, forward and reverse couplings in $\mathcal B=R+W_m+W_f+W_b$, including their adjoints and the factors $th$. Write $R_\xi=(R+\xi I)^{-1}$ and
$$
T_i=\int_0^\infty\operatorname{Tr}(A^d R_\xi W_i R_\xi W_i R_\xi)\,d\xi,
\qquad i=m,f,b .
$$
Each $T_i$ is nonnegative. The linear log terms of $W_f,W_b$ have zero pairing with $A^d$. The mixed quadratic terms also pair to zero. A main–bridge product changes the environment window, and the two bridge supports are disjoint. The relative operator norm of $W_m+W_f+W_b$ at $R$ is $O(t)$ by the same cancellation of the tail inverse square roots as in §877. The resolvent estimate in Theorem 877.2 bounds the absolute log remainder by $Ct(T_m+T_f+T_b)$. With the two bridges omitted the bound is $Ct T_m$. On the fixed main space $T_m\le C t^2\|K_0\|_2^2$. In fact the low diagonal trace uses $h^2/(h^2+\xi)^2$ as an integrable majorant, up to a constant, and the high diagonal trace uses $h^2/[(1+\xi)^2(h^2+\xi)]$. Subtract the exact loss with only the main coupling, keeping the bridge quadratics. This gives
$$
\Delta\ge (1-o(1))\,t^2c\mathcal E_G+(1-Ct)(T_f+T_b).
$$

Write $b_f=J_f\sqrt D$, $b_b=J_b\sqrt D$, and let $s_i,d_j$ be the eigenvalues of $S,D$. With $\pi=\langle v,Pv\rangle$ define
$$
E_f=\pi\sum_{i,j}|(b_f)_{ij}|^2 I(d_j,h^2s_i),
\qquad
M_{ij}=\frac{(b_f)_{ij}}{\sqrt{d_j}+h\sqrt{s_i}},
$$
with the kernel of §864. The low main diagonal contribution to $T_f$ is at least $(1-Cta)t^2 E_f$. To see this, its outer resolvent sandwich of the source is $L_\xi^{-1}A_{vv,G}L_\xi^{-1}$ with $L_\xi=h^2(S+ctH^\#)+\xi I$. The corresponding sandwich with background $\pi S$ and resolvent $(h^2 S+\xi I)^{-1}$ has lower floor $c_3/(h^2+\xi)^2$. The resolvent identity and $\|A_{vv,G}-\pi S\|_\infty\le Cta$ bound the operator norm difference by $Cta/(h^2+\xi)^2$. The remaining factor $b_f(D+\xi I)^{-1}b_f^*$ is positive. In the background eigenbases the integral gives exactly $t^2E_f$. For the reverse bridge, the low tail diagonal term of $T_b$ is bounded below by $c_4t^2\|b_b\|_2^2$. On each tail column restrict to $0\le\xi\le h^2d_j$, use the main high resolvent lower floor on this interval, and integrate $h^2d_j/(h^2d_j+\xi)^2$ to obtain $1/2$. Consequently, writing $E=c\mathcal E_G+E_f+\|b_b\|_2^2$, we have both $\Delta\ge c_5t^2 E$ and $\Delta\ge (1-o(1))t^2(c\mathcal E_G+E_f)$.

For the recovery product we need a relative square-root remainder. Let $J=\sqrt{\mathcal B}-\sqrt R$, let $Y$ be the linear Sylvester term at $R$, and put $R_h=\operatorname{diag}(I,h^{-1}I)$ in the retained order. Since $R_h$ commutes with $R$, the eigenbasis calculation in Lemma 877.1 for the equation with right-hand side $-J^2$ gives
$$
\|R_h(J-Y)\|_2\le\|R_hJ^2 R^{-1/2}\|_2
\le\|R_hJ\|_2\|JR^{-1/2}\|_\infty
\le Ct\|R_hJ\|_2.
$$
The last step uses the dimension-free relative Hilbert–Schmidt estimate in Lemma 877.1 and bounded relative Hilbert–Schmidt norm $O(t)$ of the total coupling. Absorption gives $\|R_h(J-Y)\|_2\le Ct\|R_hY\|_2$.

The three linear Sylvester contributions have normalized Hilbert–Schmidt bounds $Cta$, $Ct\sqrt{E_f}$, and $Ct\|b_b\|_2$, respectively. For the forward term the lower retained row is $tM$ up to $O_2(t^2a\sqrt{E_f})$. In the tail eigenbasis the resolvent identity bounds the error per column by $Ct^2a\|(b_f)_{\cdot j}\|_2/(h+\sqrt{d_j})$ by the square-root integral of §865. In the fixed main spectral interval the squared sum of these column bounds is at most $C t^4a^2 E_f$ by Lemma 864.2. The transposed row carries a factor $h$. For the reverse term the entry denominator is $\sqrt{s_i}+h\sqrt{d_j}$. Its upper retained row is thus $O_2(th\|b_b\|_2)$, and its lower retained row is $O_2(t\|b_b\|_2)$ and lies in the tail.

Write $V_0=I\otimes\sqrt{S\oplus D}$ and $V=Q^{-1/2}\sqrt B$. The retained pinched term $R_h\sqrt R-V_0$ has Hilbert–Schmidt norm $O(ta)$ and is supported on the main space. The preceding estimates give $\|V-V_0\|_2=O(t\sqrt E)$, with $E=O(1)$. In $V^*PV$ the quadratic term and the relative Sylvester remainder cost $o_1(t\sqrt E)$ by Schatten Hölder. The linear term of the reverse bridge is also $o_1(t\sqrt E)$. Its upper row is suppressed by $h$, and its lower tail row meets $\sqrt D$, of operator norm at most $\sqrt r$, in multiplication by $V_0^*P$. This last product has rank bounded by the main rank, so its Hilbert–Schmidt bound also bounds its trace norm up to a fixed factor. The main linear term gives the residual $tc\mathcal T_G$ up to $o_1(ta)$ by comparison with the main-only expansion above. The remaining leading residual is the forward cross block $-t P|v\rangle\langle u|\otimes\sqrt S M$ and its adjoint.

For the fixed retained data with $D_P<7$, Theorem 829.1 applies since $\Delta\to0$. Otherwise use the common contraction estimate of Corollary 864.3 at $\widehat\tau$. For a Hermitian contraction $U$, the main half-trace cost has squared dual budget $c\operatorname{Tr}((B_*\otimes\widehat\tau)U_{GG}^2)$ against energy $c\mathcal E_G$. The forward half-trace cost has squared dual budget $c\operatorname{Tr}((R_v\otimes\widehat\tau)U_{GD}U_{DG})$ against energy $E_f$. Their sum is at most $3/2$ since $R_v\le B_*$, $\operatorname{Tr}B_*\le3/2$, and $U^2\le I$. It follows that
$$
e\le \sqrt6\,t\sqrt{c\mathcal E_G+E_f}+o(t\sqrt E)
\le (\sqrt6+o(1))\sqrt\Delta .
$$
The relative scale for the error includes the reverse quadratic even when it is larger than the main and forward energies. $\square$

**Corollary 879.2 (A common product recovery at the vanishing-energy scale).** In the chart of Theorem 879.1 suppose the reference $B$ is common to the labels $\theta$. The retained sources $P_\theta$ may vary over a fixed compact set of faithful qubit densities with the same separated-angle condition, uniformly, and the other hypotheses hold with common bounds. Put $\Delta_*=\sup_\theta\Delta_\theta$. For all sufficiently small chart parameters and every $N\ge1$, the deficiency from the retained $N$-copy experiment to the physical $N$-copy experiment is at most
$$
\sqrt{1-(1-C\Delta_*)_+^{2N}}
$$
for a uniform constant $C$. The forward deficiency is zero. In particular, if $N\Delta_*\to0$, the physical and retained experiments have vanishing two-way deficiency, uniformly in the labels.

*Proof.* Use $\sqrt{A_\theta}$ and $\sqrt{P_\theta}V$ as Hilbert–Schmidt unit vectors, with $P_\theta$ acting on the retained component. For a matrix $M$ the vector $\sum_i e_i\otimes M^*e_i$ in the tensor product of a copy of the row space with the physical space has physical marginal $M^*M$. Thus the two vectors purify the physical source and its ordinary Petz return, and their inner product has real part $1-\|\sqrt{A_\theta}-\sqrt{P_\theta}V\|_2^2/2$. On the fixed main space the source root differs from $\sqrt{P_\theta}V_0$ by $O_2(ta)$ by the uniform source floor and a Sylvester estimate. On the tail they agree exactly. The relative estimate of Theorem 879.1 bounds $\|V-V_0\|_2$ by $Ct\sqrt E$ and bounds $t^2 E$ by $C\Delta_\theta$. For these estimates the constants depend only on the stated compact data and the Hilbert–Schmidt bounds. The absolute overlap is therefore at least $(1-C\Delta_\theta)_+$. Tensoring the purifications and taking their physical marginals bounds their normalized trace distance by $\sqrt{1-(1-C\Delta_\theta)_+^{2N}}$. The channel used on the retained copies is $\mathcal R_B^{\otimes N}$, independent of the label. Partial trace supplies the exact forward channel. $\square$

## 追加锚（本行以下为增补区）

## 880. Poisson equivalence throughout the vanishing relative boundary layer

**Theorem 880.1 (Common Poisson reconstruction by the small eigenvalue).** Take the scalar physical source family of Theorem 876.1, put $w=1-x/x_*$, and let $A(w)$ denote its state at inward displacement $w$. Write $p(w)=\operatorname{Tr}(E_*A(w))$ for the probability of its fixed boundary kernel effect. For $0\le w\le W$ with $W\to0$, the physical $N$-copy experiment and the Poisson experiment of means $Np(w)$ have both deficiencies tending to zero, uniformly in $N\ge1$. The boundary state at $w=0$ is included. In the faithful labels of §878 this replaces its widening hypothesis by $(h^2/n^2)(1+L_n)\to0$.

*Proof.* Write $d$ for the source tail mass and $c=1-d$. In environment order the family has diagonal $cP\oplus dP$ and upper cross block $\sqrt d(1-w)F$, where $F=(x_*/\sqrt d)P|v\rangle\langle u|$ is smooth in $d$ near zero. Write $\lambda(w)$ for the smallest eigenvalue, $E(w)$ for its rank-one eigenprojection, and $S(w)=(A(w)-\lambda(w)E(w))/(1-\lambda(w))$. There is a fixed $w_0>0$ such that, on $[0,w_0]$ for small $d$, one has
$$
\lambda(0)=0,\qquad c_0 d\le\lambda'(w)\le C_0d,\qquad |\lambda''(w)|\le C_0d .
$$
Indeed for a low eigenvalue $dy$ the rescaled Schur matrix is
$$
P-yI-(1-w)^2 F^*(cP-dyI)^{-1}F .
$$
At $w=d=0$ its determinant has two distinct roots, zero and the positive eigenvalue of the boundary tail Schur complement after division by $d$. The implicit function theorem gives uniformly smooth roots in a neighborhood. At zero the derivative of the small eigenvalue is $p'(0)$ by the simple-eigenvalue derivative identity for $A(w)$. The explicit expression in Theorem 876.1 gives $p(w)=\kappa dw$, where $\kappa$ is bounded above and below by fixed positive constants. These facts prove the derivative bounds and imply that $\lambda(w)/p(w)$, extended at zero with value one, is $1+O(W)$ and has uniformly bounded Lipschitz constant.

The square roots of the two conditional states obey
$$
\|\sqrt{E(w)}-\sqrt{E(z)}\|_2\le C|w-z|,\qquad
\|\sqrt{S(w)}-\sqrt{S(z)}\|_2\le C\sqrt d\,|w-z| .
$$
To verify the first estimate, choose the normalized low eigenvector from the kernel of the rescaled Schur matrix, whose other eigenvalue stays bounded away from zero. Its main component is obtained by multiplication by $-\sqrt d(1-w)(cP-dyI)^{-1}F$. This gives a uniformly bounded derivative of the normalized projection and applies to the other low projection as well. The other low eigenvalue is of order $d$ and has derivative $O(d)$ by the second implicit branch. Its contribution to the derivative of $\sqrt{S(w)}$ is $O(\sqrt d)$. For the high spectral cluster, use the contour formula with a fixed contour around its positive spectrum and separated from zero. Since $\|A'(w)\|_2=O(\sqrt d)$, differentiating its resolvent gives the same $O(\sqrt d)$ bound for this part of the square root. Multiplication by $(1-\lambda(w))^{-1/2}$ adds an $O(d)$ derivative. These estimates prove the two inequalities, including at $w=0$.

The forward channel measures $E_*$ and counts successes. It gives $\operatorname{Bin}(N,p(w))$. The binomial-to-Poisson total variation bound $(1-e^{-Np})p$ tends to zero uniformly in $N$ because $p\le C dW$. Use the same bound with $p$ replaced by $\lambda(w)$ below. [Barbour and Hall, *On the rate of Poisson convergence*](https://doi.org/10.1017/S0305004100061806)

For the reverse channel first convert $\operatorname{Pois}(Np(w))$ to $\operatorname{Pois}(N\lambda(w))$. Assume $W>0$ and put $\varepsilon=\sqrt W$. Given $K\sim\operatorname{Pois}(N\kappa dw)$, estimate $w$ by projecting $K/(N\kappa d)$ to $[0,W]$. Denote the estimate by $\widehat w$. Its mean square error is at most $w/(N\kappa d)$. Retain each of the $K$ counts independently with probability
$$
r(\widehat w)=(1-2\varepsilon)\frac{\lambda(\widehat w)}{p(\widehat w)} .
$$
For sufficiently small $W$, these probabilities belong to $[1/2,1-\varepsilon]$. The ideal thinning with true probability $r(w)$ would yield a Poisson count of mean $(1-2\varepsilon)N\lambda(w)$. Conditional on $K$, the two binomial thinnings have total variation distance bounded by $C\sqrt{K/\varepsilon}\,|\widehat w-w|$, by the product Bernoulli affinity and the Lipschitz bound on $r$. Averaging and applying Cauchy–Schwarz gives $Cw/\sqrt\varepsilon$. Apply Lemma 878.1 to undo the common factor $1-2\varepsilon$. This costs $O(\sqrt\varepsilon)$ independently of the mean. For $W=0$ both experiments are constant.

For a count $k\le N$ in the next step, use its spectral estimate $z$ obtained by projecting $k/N$ to $\lambda([0,W])$ and inverting $\lambda$. Place $E(z)$ at a uniformly chosen $k$-subset of the $N$ positions, and $S(z)$ on the others. For counts exceeding $N$, use any fixed preparation. Under an ideal binomial count $K'\sim\operatorname{Bin}(N,\lambda(w))$, the preparation with true parameter $w$ instead of $z$ gives exactly $A(w)^{\otimes N}$. The conditional trace error in the half-trace norm is at most
$$
C\sqrt{Nd+k}\,|z-w|
$$
by tensoring the conditional positive roots, using the two root bounds, and then mixing over the positions. The spectral estimate has mean squared error at most $Cw/(Nd)$ by the derivative bound and the binomial variance. Since $\mathbb E(Nd+K')\le C Nd$, the mean error is $O(\sqrt w)$ by Cauchy–Schwarz. Replacing the binomial input by its Poisson comparison adds $O(dW)$ by contractivity, completing the reverse proof.

In the labels of §878 the exact identity $w=(cs h/(x_*n^2))(\eta+1/n)$ gives $w=O((h^2/n^2)(L_n+1/n))$ uniformly, since $s\sim h\sqrt d/c$ and $x_*\asymp\sqrt d$. The means $Np(w)$ are $\omega_n(\eta+1/n)$ as before, and the common rescaling of Lemma 878.1 and the vanishing additive shift give the same limit with means $\omega\eta$. This proves the enlarged faithful layer at the original sample scale. $\square$

## 追加锚（本行以下为增补区）

## 881. Variable main perturbations with a coherent source

**Theorem 881.1 (Relative coefficient six with two-way tails and a coherent source).** Allow all the variable main and tail data of Theorem 879.1 and add any physical source cross block $X$ and its adjoint as in Theorem 877.2. Then along every positive-loss sequence as $t,h,r\to0$, $\limsup e^2/\Delta\le6$. The estimate holds for arbitrary tail dimension and spectral depth and along arbitrary relative rates of vanishing main and bridge energies.

*Proof.* Rebase the main background as in Theorem 879.1 and use its notation $a,\widehat\tau,S,\mathcal E_G,\mathcal T_G$. Let $A^d=A_G\oplus(P\otimes D)$ and let $B_m$ have both bridges omitted. The entropy loss splits as
$$
\Delta=\Delta_m+D(A\Vert A^d)+\operatorname{Tr}A(\log B_m-\log B),\qquad
\Delta_m=t^2c\mathcal E_G+o(t^2a^2),
$$
where $\Delta_m$ uses $A^d,B_m$. This is an identity before the asymptotic estimate since $\log B_m$ is environment block diagonal. In the entropy calculation divide the references by the common scalar $1-q$. Apply the graph diagonalization of Theorem 837.1 to the main block of $B_m/(1-q)$. In the new coordinates its two blocks are $H'\oplus h^2L'$ with uniform positive floors on $H',L'$. The unitary change of basis has off-diagonal blocks $O(th a)$ and diagonal blocks $I+O(t^2h^2a^2)$. Indeed the graph in §837 is $hG$ with $G=O(t\|K_0\|_2)$, and the diagonal blocks come from the graph normalizations. Also $H'-S=O(ta)$ and $L'-S=O(ta)$ by the estimates there. Write $A_G'$ and $X'$ for the source blocks in these coordinates. The main floor and all trace expressions are preserved. The tail reference block is $\operatorname{diag}(D,h^2D)$ and the tail source remains $P\otimes D$.

Index the tail columns separately in the two retained directions using an eigenbasis of $D$. Write $\beta_j$ for a reference tail eigenvalue, either $d_j$ or $h^2d_j$, and $V_j$ for the matching column of the full rotated bridge including its factor $th$. Let $M$ denote the rotated reference main block. Put
$$
z_j=(A_G')^{-1/2}X'_j,\qquad
f_j(\xi)=(A_G')^{1/2}(M+\xi I)^{-1}V_j,\qquad
T_j=\int_0^\infty\frac{\|f_j(\xi)\|^2}{\beta_j+\xi}\,d\xi,\qquad
k_j=\int_0^\infty\frac{f_j(\xi)}{\beta_j+\xi}\,d\xi .
$$
Lemma 867.1 bounds the source entropy from below by $\sum_j\ell_j\|z_j\|^2$ with $\ell_j=\log(1/d_j)-C_0$ for a fixed $C_0$. In the source spectral basis the divided difference between a main eigenvalue $b$ and a tail eigenvalue $p_i d_j$ is at least $\ell_j/b$ by the main floor. This weight is independent of the retained tail index, so the bound remains valid in the reference tail basis. Write $\ell_*=\min_j\ell_j$, which tends to infinity.

Use the inverse factorization in Lemma 871.1 on the entire main–tail split. The top quadratic and the linear mixed term give precisely $\sum_j(T_j-2\operatorname{Re}\langle z_j,k_j\rangle)$. In the remaining positive block factorization use the notation $G_\xi,W_\xi$ of that lemma. Completing the mixed term against the top term paired with $A_G'\ge c_0 I$ costs at most $C\int\|W_\xi(X')^*\|_2^2\,d\xi$, retaining the bottom term. This cost is at most $Ct^2\|X'\|_2^2$. In fact the Schur inverse is at most $C(M+\xi I)^{-1}$ by relative bridge order. In the original coordinates this inverse is at most a constant times the inverse of $\operatorname{diag}(S,h^2(S+ctH^\#))+\xi I$. The forward and reverse bridge columns respectively give the operator upper bounds $Ct^2D(D+\xi I)^{-2}$ and $Ct^2h^2D(h^2D+\xi I)^{-2}$ for the two diagonal forms of $W_\xi^*W_\xi$. Their integrals are bounded by $Ct^2 I$. The full operator bound follows from the two-term square inequality. The retained bottom term is at least $c_b t^2\|b_b\|_2^2$ for a uniform $c_b>0$, where $b_b=J_b\sqrt D$. To see this directly, pair $W_\xi^*W_\xi$ with the lower bound $p_{\min}(I\otimes D)$ on the tail source. In the original retained coordinates set $R_m=\operatorname{diag}(S,h^2(S+ctH^\#))$ and write $V^{\rm orig}$ for the full bridge. The main reference is at most $C R_m$ in Loewner order, since its main coupling has relative norm $O(ta)$. The inverse of its Schur complement is therefore at least $C^{-1}(R_m+\xi I)^{-1}$, as the positive Schur subtraction can only decrease the main block. In the resulting trace each reverse tail column contributes at least
$$
C^{-1}p_{\min}\frac{d_j}{(h^2d_j+\xi)^2}
\big\langle V^{\rm orig}_{v,j},(R_m+\xi I)^{-1}V^{\rm orig}_{v,j}\big\rangle ,
$$
where $V^{\rm orig}_{v,j}=th\,|u\rangle\otimes(b_b)_j$. The forward bridge has zero column at $v,j$, and the trace against $I\otimes D$ sums separate columns. Thus the bound holds independently of the relative sizes of the two bridges. Restrict the reverse integral to $0\le\xi\le h^2d_j$. The high resolvent has a fixed lower bound there, and the integral of $h^2d_j/(h^2d_j+\xi)^2$ over that interval is $1/2$. Thus
$$
\Delta\ge\Delta_m+c_b t^2\|b_b\|_2^2+
\sum_j\bigl(\ell_j\|z_j\|^2+T_j-2\operatorname{Re}\langle z_j,k_j\rangle\bigr)
-Ct^2\|X'\|_2^2 . \tag{1}
$$

First evaluate the terms in (1) using the principal component of each $V_j$, namely its low-main component for forward columns and its high-main component for reverse columns. Use a superscript $0$ for these quantities. For a principal block at scale $b=h^2$ or $b=1$ let $u_j=f_j^0(0)$. Its finite spectral interval and the main source floor give
$$
\|f_j^0(\xi)\|\asymp \frac{b}{b+\xi}\|u_j\|,\qquad
\|f_j^0(\xi)-u_j\|\le C(\xi/b)\|u_j\|\quad(0\le\xi\le b).
$$
For $\beta_j\le b$ and $K_j=\log(b/\beta_j)$, splitting the integrals at $b$ then gives
$$
T_j^0=\|u_j\|^2(K_j+O(1)),\qquad
k_j^0=u_j K_j+O(\|u_j\|).
$$
The estimates use $\int_0^b \xi/[b(\beta_j+\xi)]\,d\xi\le1$ and the stated decay after $b$. In addition $(\|k_j^0\|^2/T_j^0)\le C(1+\max(0,\log(b/\beta_j)))$ whenever $T_j^0>0$. To check this for $\beta_j\le b$, the scalar integral for the square of the curve is bounded below by $c(1+K_j)$ after dividing by $\|u_j\|^2$, by integrating separately up to $b$ and on $[b,2b]$. If $\beta_j\ge b$, the square integral has lower bound $c b/\beta_j$ by restricting to $[0,b]$. The unsquared integral is at most $C(b/\beta_j)(1+\log(\beta_j/b))$ by splitting at $b,\beta_j$. Its squared ratio to the lower bound is bounded uniformly. These statements are vacuous for zero coupling.

For a forward column put $K_j=\max(0,\log(h^2/d_j))$. Call it shallow for $K_j\le\sqrt{\ell_*}$. In these columns the loss of retaining the full two terms $T_j^0+\ell_j\|z_j\|^2$ after the mixed pairing is relative $o(1)$ by Cauchy–Schwarz and $\|k_j^0\|^2/(\ell_j T_j^0)=o(1)$ uniformly. Let $S$ have eigenvalues $s_i$, and write $(b_f)_{ij}=(J_f\sqrt D)_{ij}$. The principal top term here is
$$
T_j^0=(1+O(ta))t^2 E_{f,j},\qquad
E_{f,j}=\pi\sum_i |(b_f)_{ij}|^2 I(d_j,h^2s_i).
$$
For the comparison, the diagonal graph block multiplying the principal bridge is $I+O(t^2h^2a^2)$, the low block of $A_G'$ is $\pi S+O(ta)$, and $L'=S+O(ta)$. The difference of the outer resolvent sandwiches of the main source is at most $Cta/(h^2+\xi)^2$ in operator norm by the resolvent identity. The background sandwich has a lower floor of this order without the factor $ta$. Pair with the positive column form and integrate as in §879.

For deep forward columns, complete exactly about the center $k_j^0/\ell_j$. Their remaining coefficient satisfies
$$
T_j^0-\|k_j^0\|^2/\ell_j
\ge \|u_j\|^2\left[\frac{K_j(\ell_j-K_j)}{\ell_j}-C_1\right].
$$
Here $\ell_j-K_j=\Lambda-C_0$ with $\Lambda=\log(1/h^2)\to\infty$. The bracket grows uniformly since $K_j>\sqrt{\ell_*}$ and $K_j(\ell_j-K_j)/\ell_j$ is at least half the smaller of its two positive factors $K_j,\ell_j-K_j$. Denote the displayed lower bound by $R_j$. Then $\|k_j^0/\ell_j\|=O(\|u_j\|)=o(\sqrt{R_j})$ uniformly on deep columns. Also $\|u_j\|\asymp t\|(b_f)_j\|/h$, which controls the normalized forward linear root on these columns.

For reverse columns, $K_j=\log(1/(h^2d_j))=\ell_j+\Lambda+C_0$ and $\|u_j\|=O(th\|(b_b)_j\|)$. The possibly negative completed coefficient satisfies
$$
T_j^0-\|k_j^0\|^2/\ell_j
\ge-C\|u_j\|^2[1+\Lambda+(1+\Lambda)^2/\ell_j]
=-o(t^2\|(b_b)_j\|^2)
$$
uniformly. Thus the bottom term in (1) pays this deficit while retaining a uniform positive cost proportional to $R_j=c_b t^2\|(b_b)_j\|^2$. The center is $O(th(1+\Lambda)\|(b_b)_j\|)=o(\sqrt{R_j})$. On shallow columns write $R_j=T_j^0$.

Let $\mathscr E$ be the sum of $t^2c\mathcal E_G$, the $R_j$, the shallow source energies $\ell_j\|z_j\|^2$, and the deep and reverse centered energies $\ell_j\|z_j-k_j^0/\ell_j\|^2$. These quantities give a lower bound $(1-o(1))\mathscr E$ on the principal right-hand side of (1) before the term $-Ct^2\|X'\|_2^2$. The centered estimates and all center bounds give $\|X'\|_2=o(\sqrt{\mathscr E})$. Since the main rank is fixed the same estimate holds in trace norm. For each principal column $T_j^0\le C(1+\log(1/d_j))R_j$. This is immediate in the shallow case, follows from the growing completed coefficient in the deep case, and uses $h^2(1+\Lambda)=O(1)$ in the reverse case.

We now estimate the omitted opposite main components. Their column norms are at most $Ct^2h^2a\|(b_f)_j\|$ and $Ct^2h^2a\|(b_b)_j\|$, respectively, by the off-diagonal graph bound. Their quadratic contribution $T_j^1$ and squared integrated linear norm $\|k_j^1\|^2$ are bounded respectively by
$$
Ct^4a^2 d_j\|(J_{f/b})_j\|^2 (1+\log(1/d_j))^k,\qquad k=1,2 .
$$
Use the previous integral estimates at the opposite scale. For forward columns that scale is one and $\beta_j=d_j$. For reverse columns it is $h^2$ and $\beta_j=h^2d_j$, so the loss of $h^{-2}$ in the linear curve cancels the $h^2$ in the omitted column norm. The cross term in the top quadratic is bounded by $2\sum_j\sqrt{T_j^0 T_j^1}$. Using the bound on $T_j^0/R_j$ and Cauchy–Schwarz over the columns makes this $o(ta\sqrt{\mathscr E})$, since $d(1+\log(1/d))^2$ tends uniformly to zero for $0<d\le r$ and both $J$ have bounded Hilbert–Schmidt norms. The same moment bound gives $\bigl(\sum_j\|k_j^1\|^2\bigr)^{1/2}=o(ta)$. Its pairing with the $z_j$ is $o(\mathscr E)$ by the bound on $X'$. The quadratic terms $T_j^1$ are nonnegative. Thus (1) yields $\Delta\ge(1-o(1))\mathscr E$.

For the recovery return to the original retained basis. The relative weighted Sylvester argument of §879 bounds the nonlinear recovery remainder by $o(\sqrt{\mathscr E})$. Indeed the diagonal perturbation and the normalized linear square-root term have Hilbert–Schmidt size bounded by a constant times
$$
ta+t\left(\sum_j\|(b_f)_j\|^2/(h+\sqrt{d_j})^2\right)^{1/2}
+t\|b_b\|_2 .
$$
Each term is $O(\sqrt{\mathscr E})$ by the retained energies just established, and this sum tends to zero by bounded perturbations. The deep forward columns cost $o(\sqrt{\mathscr E})$ by their growing coefficient and the bounded main rank. The reverse linear return gains $h+\sqrt r$ as in §879, and the source cross norm is $o(\sqrt{\mathscr E})$. The main residual and the shallow forward cross term are therefore the only leading terms. Their common half-trace dual budgets are those of Corollary 864.3 at $\widehat\tau$. The main energy is $t^2c\mathcal E_G$ and the shallow forward budget uses $t^2\sum_{j\ {\rm shallow}}E_{f,j}=(1+o(1))\sum_{j\ {\rm shallow}}R_j$. The total dual budget is at most $3/2$, by squaring the same Hermitian contraction. When $D_P<7$ Theorem 829.1 applies directly: the loss tends to zero by the uniform log perturbation order and $D(A\Vert A^d)\to0$ by the vanishing tail mass. For the latter, the entropy increase under a binary pinching is at most the binary entropy of the pinching probabilities, by purifying the state and adjoining the two-outcome record. This proves $e\le(\sqrt6+o(1))\sqrt\Delta$ on all the asserted sequences. $\square$

**Corollary 881.2 (Common product recovery for coherent sources).** The conclusion of Corollary 879.2 holds also for the coherent sources of Theorem 881.1 under the corresponding common-reference and compactness hypotheses.

*Proof.* In the original environment order write $A_T=P\otimes D$ and form the Schur factor
$$
F_A=
\begin{pmatrix}
\sqrt{A_G}&A_G^{-1/2}X\\
0&\sqrt{A_T-X^*A_G^{-1}X}
\end{pmatrix}.
$$
The physical source is $F_A^*F_A$ by block multiplication, and the bottom square root exists by positivity of its Schur complement. If $0\le C\le D_0$, then $\|\sqrt{D_0}-\sqrt C\|_2^2\le\operatorname{Tr}(D_0-C)$ because square root is operator monotone and $\operatorname{Tr}(\sqrt{D_0}\sqrt C)\ge\operatorname{Tr}C$. Applying this inequality on the tail gives
$$
\|F_A-\sqrt{A^d}\|_2^2\le2\|A_G^{-1/2}X\|_2^2=o(\mathscr E)
$$
by the source estimate in Theorem 881.1. The pinched source root differs from the product root $\sqrt P V_0$ by $O(ta)$ on the main block and agrees on the tail. The normalized reference estimate in Theorem 881.1 gives $\|V-V_0\|_2=O(\sqrt{\mathscr E})$. Combining the three terms and using $\mathscr E\le C\Delta$ bounds $\|F_A-\sqrt P V\|_2^2$ by $C\Delta$. The constants are uniform over the compact chart data in Corollary 879.2. Use $F_A$ as the physical purification factor in that corollary, with the same label-independent product Petz channel. $\square$

## 追加锚（本行以下为增补区）

## 882. Poisson insufficiency near the interior product state

**Theorem 882.1 (A physical measurement separates the interior from the boundary count).** In the scalar family of Theorem 880.1 let $d\to0$ and $Nd\to\infty$, and fix $b>0$. Take the two faithful labels $w_\pm=1\pm b/\sqrt{Nd}$. Write $m=\langle u,P^{-1}u\rangle$ and $\kappa=2m/\|P^{-1}u\|^2$. The reverse deficiency from $\operatorname{Pois}(Np(w_\pm))$ to $A(w_\pm)^{\otimes N}$ obeys
$$
\liminf \delta_{\mathrm{rev}}\ge \Phi(2b/\sqrt m)-\Phi(b\sqrt\kappa)>0 ,
$$
where $\Phi$ is the standard normal distribution function and the trace-distance convention is half the trace norm. The same lower bound holds with $\operatorname{Bin}(N,p(w_\pm))$ in place of the Poisson counts. Thus a common reverse channel for the count used at the boundary cannot be uniform across a physical interval containing these interior labels.

*Proof.* At $w=1$ the state is the faithful product background $A_1=cP\oplus dP$. Its derivative $G$ has zero diagonal environment blocks and upper cross block $-x_*P|v\rangle\langle u|$. Let $L_d$ be the Hermitian symmetric logarithmic derivative at $A_1$, defined by $A_1 L_d+L_d A_1=2G$. It is off diagonal between the environment windows. In the retained eigenbasis of $P$ write its eigenvalues as $p_i$. The quantum Fisher information $\mathcal I_d=\operatorname{Tr}(A_1 L_d^2)$ satisfies
$$
\frac{\mathcal I_d}{d}
=\frac{4x_*^2}{d}
 \sum_{i,j}\frac{p_i^2|\langle i,v\rangle|^2|\langle j,u\rangle|^2}{cp_i+dp_j}
\longrightarrow \frac4m .
$$
Here the limit uses $x_*^2=cd/(\pi m)$ and $\pi=\langle v,Pv\rangle$. The same Sylvester entry denominators show that $\|L_d/\sqrt d\|_\infty$ is uniformly bounded. Measure the observable $L_d/\sqrt d$ on every physical copy and declare the positive label when the sum of the outcomes is positive. Its mean under $w=1+\theta/\sqrt{Nd}$ is exactly $\theta\mathcal I_d/(d\sqrt N)$. Indeed the mean at $A_1$ is zero, the family is affine in $w$, and $\operatorname{Tr}GL_d=\mathcal I_d$. Its variance is $\mathcal I_d/d-O(1/N)$ since $L_d^2$ is environment block diagonal and hence orthogonal to $G$ in trace. Bounded outcomes and the positive limiting variance give the triangular-array central limit theorem, so this physical decision has equal-prior success tending to $\Phi(2b/\sqrt m)$.

The fixed boundary effect has probability $p(w)=\kappa_d d w$ with $\kappa_d=2m/Z_*\to\kappa$ by the kernel formula of §876. For the Poisson pair the central mean $N\kappa_d d$ tends to infinity and the standardized mean shifts tend to $\pm b\sqrt\kappa$. The jitter-and-round argument in the proof of Corollary 878.3 gives total variation convergence of the standardized jittered counts to the two normal shifts and recovers the counts by rounding. It follows that the equal-prior optimal count success tends to $\Phi(b\sqrt\kappa)$. The same holds for the binomial pair by the total variation bound of Theorem 880.1. Composing any common reverse channel with the physical decision changes each success probability by at most its normalized trace error, yielding the asserted lower bound. Finally $\|P^{-1}u\|^2\ge m^2$ by Cauchy–Schwarz, hence $\kappa\le2/m<4/m$. $\square$

## 追加锚（本行以下为增补区）

## 883. Count insufficiency throughout the faithful interior

**Theorem 883.1 (An interior information gap at every fixed label).** Use the scalar physical family of §880. Let $w_0\in(0,2)$, $d\to0$, $Nd\to\infty$, and $b>0$. For labels $w=w_0\pm b/\sqrt{Nd}$, define
$$
z=1-w_0,\qquad G=|u\rangle\langle u|/m,\qquad L=P-z^2G,\qquad
J(w_0)=4/m+\operatorname{Tr}(L S_L^2),
$$
where $LS_L+S_LL=4zG$ defines the Hermitian $S_L$. The reverse deficiency from the fixed boundary count, whether binomial or Poisson, to the physical product experiment has
$$
\liminf\delta_{\rm rev}\ge
\Phi(b\sqrt{J(w_0)})-\Phi(b\sqrt{\kappa/w_0})>0,
\qquad J(w_0)-\kappa/w_0\ge1/m .
$$
Here $m,\kappa$ are as in §882. The estimates for the local comparisons are uniform when the given center $w_0$ ranges over a fixed compact subset of $(0,2)$.

*Proof.* Put $F_d=(x_*/\sqrt d)P|v\rangle\langle u|$ and $F=\lim_{d\to0} F_d$, so $F^*P^{-1}F=G$. The high and low spectral blocks of $A(w_0)$ have a block diagonalizing unitary with upper-right block $-\sqrt d\,z(cP)^{-1}F_d+O(d^{3/2})$ and the opposite adjoint in its lower-left block. The high block of the graph is obtained by solving its Sylvester graph equation with diagonal floors on $cP$ and the size $O(d)$ for the tail block. Equivalently, for the low graph $T$ its equation is $cP T+\sqrt d\, zF_d=T(dP+\sqrt d\,z F_d^*T)$ and the small solution is $T=-\sqrt d\,z(cP)^{-1}F_d+O(d^{3/2})$. Its normalized frame gives the asserted unitary, with diagonal blocks $I+O(d)$. In this basis the high reference block of the physical state is $P+O(d)$ and the low block divided by $d$ converges to $L>0$. The low complement is positive because $P-G\ge0$ and $|z|<1$. Transform the derivative of $A(w)$ at $w_0$ using this fixed frame. Its upper-right block divided by $\sqrt d$ tends to $-F$. Its upper diagonal block is $O(d)$ and its lower diagonal block divided by $d$ tends to $2zG$, by multiplication with the low graph column.

Let $\mathbb L_d$ be the SLD of the physical state at $w_0$, using the Sylvester convention of §882. In the rotated frame its high diagonal is $O(d)$, its upper-right divided by $\sqrt d$ tends to $-2P^{-1}F$, and its low block tends to $S_L$. These follow by continuity of the finite-dimensional Sylvester inverse on the displayed spectral floors, rescaling the low equation by $d$. The information $\mathcal I_d=\operatorname{Tr}A(w_0)\mathbb L_d^2$ obeys $\mathcal I_d/d\to J(w_0)$, with the high contribution of the mixed square equal to $4\operatorname{Tr}(F^*P^{-1}F)=4/m$. The low contribution of the mixed square is $O(d^2)$.

For the boundary effect write $a=P^{-1}u$ and $E_a=|a\rangle\langle a|/\|a\|^2$. Its kernel vector in the original physical environment order is proportional to $(-\sqrt d\,(cP)^{-1}F_da,a)$. Hence in the rotated frame its upper-right projection block divided by $\sqrt d$ tends to $-w_0P^{-1}F E_a$, by the preceding graph change. With $A=A(w_0)$ and $p=p(w_0)$, the binary score observable is
$$
K_E=\frac{p'(w_0)}{p(1-p)}(E_*-pI).
$$
It is the orthogonal projection of $\mathbb L_d$ onto the real line spanned by $E_*-pI$ for the inner product $\operatorname{Re}\operatorname{Tr}(A H_1H_2)$ on Hermitian observables. Indeed the score has zero mean, its inner product with $E_*$ is $p'(w_0)$ by the SLD identity, and the centered projector has squared norm $p(1-p)$. Consequently the difference between the quantum and binary classical informations equals $\operatorname{Tr}A(\mathbb L_d-K_E)^2$. The classical multiplier tends to $1/w_0$ by $p(w)=\kappa_d dw$. The mixed block of the score difference divided by $\sqrt d$ therefore tends to $-P^{-1}F(2I-E_a)$. In the block diagonal state, the high trace of the square of that mixed block alone contributes at least
$$
\liminf \frac{\operatorname{Tr}A(\mathbb L_d-K_E)^2}{d}
\ge\|P^{-1/2}F(2I-E_a)\|_2^2\ge\operatorname{Tr}G=1/m .
$$
The last inequality uses $(2I-E_a)^2\ge I$. The binary information divided by $d$ tends to $\kappa/w_0$. More precisely, the high contribution of the mixed residual is $\operatorname{Tr}(G(2I-E_a)^2)=4/m-3\kappa/2$ since $\operatorname{Tr}(GE_a)=m/\|a\|^2$. The high diagonal of the residual is $O(d)$, and its low diagonal tends to $S_L-E_a/w_0$. Thus the same calculation gives the identity
$$
J(w_0)-\kappa/w_0
=4/m-3\kappa/2+\operatorname{Tr}\bigl(L(S_L-E_a/w_0)^2\bigr).
$$

Measure $\mathbb L_d$ on each copy, with the center $w_0$ given. Its mean under $w_0+\theta/\sqrt{Nd}$ is exactly $\theta\mathcal I_d/\sqrt{Nd}$ by affinity. Its variance is $\mathcal I_d+o(d)$. In fact the square of the score has mixed blocks $O(\sqrt d)$ and bounded diagonal blocks, so its trace pairing with the derivative of $A$ in the rotated basis is $O(d)$. The squared mean is $O(d/N)$. The outcomes are bounded uniformly because the SLD has uniformly bounded norm. Their centered third moment is $O(d)$ by boundedness and the variance bound. Thus the Berry–Esseen error for the sum is $O(1/\sqrt{Nd})$. The sign of the sum gives equal-prior binary success tending to $\Phi(b\sqrt{J(w_0)})$. The binomial and Poisson success tends to $\Phi(b\sqrt{\kappa/w_0})$ by the same jitter-and-round argument as §882, using center intensity $N\kappa_d d w_0$. The normalized trace error of any common reverse channel bounds the difference of these two successes. Each floor and coefficient estimate above is uniform on compact sets of centers, proving the assertion. $\square$

## 追加锚（本行以下为增补区）

## 884. Noncommuting reference conditionals in the tail

**Theorem 884.1 (Coefficient six with a nonproduct tail).** Keep the fixed faithful main chart and variable main data of Theorem 881.1. On the tail replace the two normalized reference conditionals $D,D$ by any faithful $H_D,L_D$ of trace $r$. They may fail to commute and have arbitrary spectral depth. Replace the tail of $A^d$ by any physical $A_T$ of trace $r$ and retained marginal $rP$. In the retained order define $R_T=\operatorname{diag}(H_D,L_D)$ and assume fixed positive constants $c_*,C_*$ satisfy $c_*R_T\le A_T\le C_*R_T$. Take the bridge columns to be $b_f=J_f\sqrt{H_D}$ from $uD$ into $vG$ and $b_b=J_b\sqrt{L_D}$ from $vD$ into $uG$, both with the common coefficient $th$ and bounded Hilbert–Schmidt norms for $J_f,J_b$. Permit arbitrary physical $X$ between source windows. Then, along positive loss with $t,h,r\to0$, $\limsup e^2/\Delta\le6$ for the actual Petz return. With a common reference and compact retained data as in Corollary 879.2, the same finite-copy common recovery bound holds.

*Proof.* Keep the main rebasing of Theorem 881.1. With both bridges removed, the normalized main and tail pairs each have marginals $P,Q$. Thus the loss of the environment pinched source with this reference splits as $\Delta_G+\Delta_T$, where $\Delta_G=t^2c\mathcal E_G+o(t^2a^2)$ and
$$
\Delta_T=\operatorname{Tr}A_T(\log A_T-\log R_T)-r\operatorname{Tr}P\log P\ge0 .
$$
The expression follows because the reference tail is $Q R_T$, with $Q$ lifted by the identity and commuting with $R_T$. Its ordinary Petz return is $V_T^*PV_T$ with $V_T=\sqrt{R_T}$. Both the loss and this return are therefore independent of the retained probabilities in $Q$. In particular they agree for $Q=I/2$, which still gives a physical reference with the prescribed equal retained weights after division by $r$.

In the equal-weight tail problem the logistic comparison of Continuation X, Theorem 807.1, controls the difference of the physical source root and the ordinary Petz factor. In detail, there are just the two retained frequencies $\log(2p_i)$, or one when the two populations coincide. For two frequencies the Gram has diagonal one and nonnegative off-diagonal $k$, where $k$ is the logistic Fourier correlation in that theorem. Its eigenvalue on the sum mode is $1+k\ge1$. Thus $|D_0+D_1|^2\le 2D^*KD$ on each joint eigenpair. The one-frequency case has multiplier one. Summing, using the comparison energy bounded by the normalized loss, and restoring mass $r$, gives
$$
\|\sqrt{A_T}-\sqrt P V_T\|_2^2\le2\Delta_T .
$$
Both roots have squared Hilbert–Schmidt norm $r$. The Gram difference gives tail residual at most $2\sqrt{2r\Delta_T}$ in trace norm. This estimate uses no relation between the eigenbases of $H_D$ and $L_D$.

For the full loss, split as in Theorem 881.1 using the exact reference with bridges removed. The first term is now $\Delta_G+\Delta_T$. Rotate only the reference main block by its graph unitary. In the tail use independently an eigenbasis of $H_D$ in the $u$ columns and of $L_D$ in the $v$ columns. Denote the eigenvalues in each of the corresponding column lists by $d_j$ and the reference values by $\beta_j=d_j$ and $h^2d_j$, respectively. This is a spectral basis of both $R_T$ and the reference tail resolvent. It need not diagonalize the tail source.

The source entropy lower bound in Theorem 881.1 still holds for $\ell_j=\log(1/d_j)-C_0$ and $z_j=(A_G')^{-1/2}X'_j$. Indeed, in the integral of Lemma 867.1 use $(A_T+\xi I)^{-1}\ge(C_*R_T+\xi I)^{-1}$. The resulting scalar logarithmic divided difference has tail eigenvalue $C_*d_j$ and gives the claimed weight by the fixed main floor. For the reverse payment, first use $A_T\ge c_*R_T$ in the bottom trace of Lemma 871.1. This leaves the same separate reverse columns weighted by $d_j$ as in Theorem 881.1. The Schur mixed-term cost stays at most $Ct^2\|X'\|_2^2$. The uniform integral bound for $W_\xi^*W_\xi$ uses $H_D(H_D+\xi I)^{-2}$ on the $u$ columns and $h^2L_D(h^2L_D+\xi I)^{-2}$ on the $v$ columns, which integrate to the identity on their respective spaces. Both bounds follow from the relative Schur comparison and the two-term square estimate exactly as in §881.

These are the only uses of the product tail source in the entropy calculation. The principal forward curves at scale $h^2$ and reverse curves at scale one use the respective $\beta_j$, with the same $\ell_*\ge\log(1/r)-C_0$. The main graph rotates the two bridges one column at a time and the opposite components still satisfy the moment estimates with $d_j(1+\log(1/d_j))^2$. The shallow, deep, and reverse completions in §881 apply in the separate spectral bases with these eigenvalues. Write $\mathscr E$ for the resulting energy of §881, excluding $\Delta_T$. Its proof gives
$$
\Delta\ge\Delta_T+(1-o(1))\mathscr E,\qquad
\|X\|_1=o(\sqrt{\mathscr E}).
$$
The estimates have their zero interpretation if all relevant energy terms vanish. No term from $\Delta_T$ was used for completing the source-cross pairing.

For the normalized square root keep the original retained order. The retained pinched reference commutes with the retained row weight as in Theorem 879.1. The relative Sylvester remainder remains $o(\sqrt{\mathscr E})$ in Hilbert–Schmidt norm by the same weighted estimate, with the actual tail eigenvalues in the separate column sums. Expand the Petz return around $V_0$ with main component $I\otimes\sqrt S$ and tail component $V_T$. The reverse normalized linear row meets a tail root of operator norm at most $\sqrt r$ in the return, exactly as in §879. The deep forward terms are negligible by their retained energy. The main residual and shallow forward cross term still use the common half-trace budget of Corollary 864.3, since its trace test uses only the main root and the forward coupling columns. Their energies are the main energy and the shallow forward terms in $\mathscr E$. The baseline tail residual costs at most $2\sqrt{2r\Delta_T}$ by the first part. Thus for retained data with $D_P\ge7$,
$$
e\le(\sqrt6+o(1))\sqrt{\mathscr E}+2\sqrt{2r\Delta_T}
\le(\sqrt6+o(1))\sqrt\Delta .
$$
For $D_P<7$ apply Theorem 829.1. The true loss tends to zero here because $\Delta_T=O(r)$ by $A_T\le C_*R_T$ and the equal-weight reference comparison, the pinching entropy is at most the binary entropy of $r$, and adding the bridges changes the reference logarithm by $O(t)$ in operator norm.

Finally use the same Schur purification factor as in Corollary 881.2 with this $A_T$. Its squared distance from $\sqrt{A^d}$ is $o(\mathscr E)$. The main source root differs from the main product baseline by $O(ta)$ and the tail source root differs from $\sqrt P V_T$ in squared norm by at most $2\Delta_T$. The normalized reference root estimate gives $\|V-V_0\|_2=O(\sqrt{\mathscr E})$. Therefore the squared purification error is $O(\Delta_T+\mathscr E)=O(\Delta)$ uniformly in the compact data. Tensoring as in Corollary 879.2 gives the asserted common reverse deficiency. $\square$

## 追加锚（本行以下为增补区）

## 885. Singular tail sources under an upper order bound

**Theorem 885.1 (The tail recovery loss pays for the reverse Schur term).** In Theorem 884.1 it suffices to assume $0\le A_T\le C_*R_T$, with the same trace and retained marginal $rP$. The coefficient-six and common finite-copy recovery bounds hold even if $A_T$ has a kernel.

*Proof.* The tail reference is faithful. Its isolated loss and recovery factor are unchanged by replacing the retained reference weights by equal weights, exactly as in Theorem 884.1. The supported version of the logistic comparison in Continuation X, Theorem 807.1 gives
$$
\|\sqrt{A_T}-G_T\|_2^2\le2\Delta_T,\qquad G_T=\sqrt P\,\sqrt{R_T}.
$$
This estimate includes singular tail sources. The source entropy estimate across the two windows still holds. For Lemma 867.1 one may first restrict its background to the support of $A^d=A_G\oplus A_T$, since positivity implies that $X$ vanishes on the kernel of $A_T$. Equivalently its Schur determinant formula uses positive resolvent parameter and applies directly to this supported pair. In the integral the upper bound $A_T\le C_*R_T$ still gives the lower resolvent estimate used in §884.

The positive reference Schur remainder of Lemma 871.1 still gives the full bottom term $\operatorname{Tr}A_T W_\xi^*W_\xi$ up to the same cost $Ct^2\|X\|_2^2$. To bound this bottom term write
$$
\|W_\xi\sqrt{A_T}\|_2^2
\ge \tfrac12\|W_\xi G_T^*\|_2^2
   -\|W_\xi(\sqrt{A_T}-G_T^*)\|_2^2 .
$$
This is the squared triangle estimate in Hilbert–Schmidt space. As in Theorem 884.1, $\int W_\xi^*W_\xi\,d\xi\le Ct^2 I$ on the tail, an estimate using only the reference and its bridge norms. Consequently the integrated last term is at most $Ct^2\|\sqrt{A_T}-G_T^*\|_2^2\le 2Ct^2\Delta_T$. The first term is paired with $G_T^*G_T\ge p_{\min} R_T$. The reverse-column bound of §881 in the separate tail eigenbases therefore yields
$$
\int\operatorname{Tr}A_T W_\xi^*W_\xi\,d\xi
\ge c_b t^2\|b_b\|_2^2-Ct^2\Delta_T
$$
with a uniform positive $c_b$. This proof of the reverse payment uses the isolated tail loss through the actual Petz amplitude, and applies regardless of how the source tail support intersects the reverse bridge.

The rest of the scalar completion and graph estimates of §881 are independent of the omitted lower order bound. They give an energy $\mathscr E$ as in §884, now using the reverse budget just proved. Hence
$$
\Delta\ge(1-Ct^2)\Delta_T+(1-o(1))\mathscr E,
\qquad \|X\|_1=o(\sqrt{\mathscr E}).
$$
The isolated tail trace residual still costs at most $2\sqrt{2r\Delta_T}$, by the first root estimate. The proof of the trace bound in Theorem 884.1 now applies with $(1-Ct^2)\Delta_T$ in the lower bound, which yields the same limiting coefficient. For the common product recovery the Schur purification factor of Corollary 881.2 exists for any positive source, including a singular one. The same root estimates still give squared error $O(\Delta_T+\mathscr E)=O(\Delta)$, and hence the same tensorized bound. $\square$

## 追加锚（本行以下为增补区）

## 886. A growing upper order comparison at the reference scale

**Theorem 886.1 (Coefficient six under a scale-dependent upper comparison).** In Theorem 885.1, allow the upper comparison constant $C_h\ge1$ to grow, provided $h^2C_h\to0$. Keep the physical marginal and trace constraints, and use $0\le A_T\le C_h R_T$. Then the asymptotic coefficient-six bound and the common finite-copy recovery bound still hold. There is no required rate between $r$ and $h$.

*Proof.* The isolated tail loss, its root bound, and the reverse Schur payment in Theorem 885.1 are unchanged. In particular the loss of keeping the positive reverse term is still at most $Ct^2\Delta_T$, with a constant independent of the upper comparison.

For a positive definite $A_T$ the two bounds $A_T\le rI$ and $A_T\le C_hR_T$ give
$$
2A_T^{-1}\ge r^{-1}I+(C_hR_T)^{-1}.
$$
Thus
$$
A_T\le2(r^{-1}I+(C_hR_T)^{-1})^{-1}.
$$
The same inequality holds for singular $A_T$ by replacing it by $A_T+\epsilon I$, using the two upper matrices enlarged by $\epsilon I$, and taking $\epsilon\downarrow0$ at fixed reference. The upper matrix is diagonal in the two separate retained tail bases of §884. Its eigenvalue in column $j$ is at most $2\min(r,C_h d_j)$. Use it in the inverse comparison in the source integral of Lemma 867.1, with the support as in §885. The logarithmic penalty for the source column is therefore at least
$$
\ell_j=\max\{\log(1/r),\log(1/d_j)-\log C_h\}-C_0
$$
for a fixed constant $C_0$. In particular $\ell_*\to\infty$ uniformly over all columns.

Use the shallow and deep cutoff of Theorem 881.1 with these weights. For deep forward columns $K_j=\log(h^2/d_j)>\sqrt{\ell_*}$. Writing $\Lambda=\log(1/h^2)$ gives
$$
\ell_j-K_j\ge\Lambda-\log C_h-C_0\longrightarrow\infty .
$$
The deep completed coefficient $K_j(\ell_j-K_j)/\ell_j-C_1$ grows uniformly by the same harmonic-mean bound as in §881. The shallow forward comparison still has relative loss $o(1)$ since its ratio is at most $C(1+\sqrt{\ell_*})/\ell_*$. In reverse columns $K_j=\log(1/(h^2d_j))$ obeys $K_j-\ell_j\le\Lambda+\log C_h+C_0\le2\Lambda+C_0$ eventually. Inserting this upper bound into the reverse square completion yields a possible deficit at most
$$
C h^2t^2\|(b_b)_j\|^2[1+\Lambda+(1+\Lambda)^2/\ell_j]
=o(t^2\|(b_b)_j\|^2).
$$
Indeed if $K_j\le\ell_j$ the leading expression $K_j-K_j^2/\ell_j$ is already nonnegative. The reverse center is at most $Cth(1+\Lambda)\|(b_b)_j\|=o(t\|(b_b)_j\|)$ as before. The opposite-component errors still use $d_j(1+\log(1/d_j))^2$, since the principal raw-to-retained ratio is bounded by $C(1+\log(1/d_j))$ in all three cases. Thus the proofs of Theorems 881.1 and 885.1 give
$$
\Delta\ge(1-Ct^2)\Delta_T+(1-o(1))\mathscr E,\qquad
\|X\|_1=o(\sqrt{\mathscr E}),
$$
with the same energy and relative normalized-root estimates. The common dual budget for $D_P\ge7$, the isolated tail trace bound, and the common purification argument are unchanged.

For $D_P<7$ the bound of Theorem 829.1 gives coefficient six on subsequences with loss tending to zero. On any subsequence bounded away from zero, the recovery error itself tends to zero. In fact $\|V-V_0\|_2=O(t)$ by the relative root and linear column estimates, the baseline main residual is $O(ta)$, and the baseline tail residual is at most $2r$. Positivity gives $\|X\|_1\le\sqrt{(1-r)r}$ by Schur factorization and Schatten Hölder. The product formula for the return now gives $e\to0$. This covers all positive-loss sequences and does not use any rate assumption forcing $\Delta_T$ to vanish. $\square$

## 追加锚（本行以下为增补区）

## 887. The tail Gibbs comparison without source order bounds

**Lemma 887.1 (A source split preserving the depth penalty and the tail root budget).** Let $P>0$ be a retained qubit density, let $R_T=\operatorname{diag}(H_D,L_D)$ with both conditionals faithful and of trace $r$, and let $A=\left(\begin{smallmatrix}A_G&X\\X^*&A_T\end{smallmatrix}\right)\ge0$, with $A_G\ge m I$ for a fixed $m>0$. Assume $\operatorname{Tr}_D A_T=rP$. Write
$$
M_X=X^*A_G^{-1}X,\quad C=A_T-M_X,\quad Z=\exp(\log R_T+\log P),\quad
\mathcal H=D_{\rm u}(C\Vert Z)+r-\operatorname{Tr}Z ,
$$
where $P$ is lifted to the tail and $D_{\rm u}(C\Vert Z)=\operatorname{Tr}[C(\log C-\log Z)-C+Z]$. Let $A^d=A_G\oplus A_T$, and let $\Delta_T$ be the isolated tail loss in §884. Then $\mathcal H\ge0$ and
$$
\begin{aligned}
\Delta_T+D(A\Vert A^d)&\ge
\mathcal H+\operatorname{Tr}M_X(\log m\,I-\log R_T-\log P),\\
\|\sqrt{A_T}-\sqrt P\sqrt{R_T}\|_2^2&\le C_1(\mathcal H+\operatorname{Tr}M_X).
\end{aligned}
$$
The second inequality has an absolute constant. There is no source order restriction.

*Proof.* Use the Schur factor $F_A$ of Corollary 881.2, with lower diagonal $\sqrt C$. The matrices $A=F_A^*F_A$ and $F_AF_A^*$ have equal spectra, and the environment pinching of $F_AF_A^*$ is
$$
(A_G+A_G^{-1/2}XX^*A_G^{-1/2})\oplus C.
$$
Pinching can only decrease the trace of $x\log x$. By convexity of the trace entropy and the floor on $A_G$, the increase in its high block is at least $(1+\log m)\operatorname{Tr}M_X$. Thus
$$
\operatorname{Tr}A\log A-\operatorname{Tr}A_G\log A_G
\ge \operatorname{Tr} C\log C+(1+\log m)\operatorname{Tr}M_X .
$$
By the definition in §884,
$$
\Delta_T=\operatorname{Tr}A_T(\log A_T-\log R_T)-r\operatorname{Tr}P\log P.
$$
Since $\operatorname{Tr}A_T\log P=r\operatorname{Tr}P\log P$, adding $D(A\Vert A^d)$ cancels the term $\operatorname{Tr}A_T\log A_T$. The sum of losses is the left side of the preceding trace inequality minus $\operatorname{Tr}A_T\log Z$. Substitute $A_T=C+M_X$ and $\operatorname{Tr}C=r-\operatorname{Tr}M_X$ to obtain the result. For singular source blocks, positivity makes $A$ supported on the support of $A^d$, so the same trace identity holds. Golden–Thompson gives $z_0:=\operatorname{Tr}Z\le\operatorname{Tr}P R_T=r$, and nonnegativity of $D_{\rm u}$ gives $\mathcal H\ge0$.

For the second claim, first $\|\sqrt{A_T}-\sqrt C\|_2^2\le\operatorname{Tr}M_X$ by the ordered root inequality in Corollary 881.2. Also $\|\sqrt C-\sqrt Z\|_2^2\le D_{\rm u}(C\Vert Z)$. To verify the latter, diagonalize $C,Z$ in separate bases. Their trace expressions are weighted by the squared basis overlaps, and the scalar inequality is $(\sqrt x-\sqrt y)^2\le x\log(x/y)-x+y$ for $x\ge0$, $y>0$.

It remains to compare $\sqrt Z$ with the actual Petz factor. Let $P_Z$ be the retained marginal of $Z/z_0$ and use reference $R_T/(2r)$ with retained marginal $I/2$. The true normalized tail loss of $Z/z_0$ is
$$
\begin{aligned}
\Delta_Z&=D(Z/z_0\Vert R_T/(2r))-D(P_Z\Vert I/2)\\
&=\bigl[\log(2r/z_0)+\operatorname{Tr}P_Z\log P\bigr]
-\bigl[\log 2+\operatorname{Tr}P_Z\log P_Z\bigr]\\
&=\log(r/z_0)-D(P_Z\Vert P)\ge0 .
\end{aligned}
$$
The last inequality is data processing under the partial trace, whose two images are $P_Z$ and $I/2$. For this pair the logistic comparison energy of Continuation X, Theorem 807.1, is at most $\Delta_Z$. In each mixed joint eigenpair the discrepancy of the two recovery amplitudes is the sum of the two retained-frequency coefficients. Their logistic quadratic has Gram matrix with diagonal one and real off-diagonal $k\ge0$. The squared sum is at most $2/(1+k)$ times this quadratic, since the sum mode has eigenvalue $1+k$. At coincident frequencies the single grouped coefficient is controlled with constant one. Summing the entries bounds the squared difference of the normalized amplitudes by $2\Delta_Z$ with no joint eigenvalue or frequency separation constant. Scaling by $z_0$ gives
$$
\|\sqrt Z-\sqrt{z_0/r}\sqrt{P_Z}\sqrt{R_T}\|_2^2
\le2z_0\Delta_Z\le2(r-z_0).
$$
The final inequality uses $z_0\log(r/z_0)\le r-z_0$. Because $\operatorname{Tr}_D R_T=rI$, the squared Hilbert–Schmidt distance from the second factor to $\sqrt P\sqrt{R_T}$ equals $r\|\sqrt{z_0/r}\sqrt{P_Z}-\sqrt P\|_2^2$. The triangle inequality bounds this by
$$
2z_0\|\sqrt{P_Z}-\sqrt P\|_2^2 + 2(\sqrt r-\sqrt{z_0})^2
\le 4(r-z_0).
$$
Use the scalar trace comparison just proved and $D(P_Z\Vert P)\le\log(r/z_0)$. Combining the distances proves the root budget. $\square$

**Theorem 887.2 (Coefficient six for arbitrary physical tails with fixed retained marginal).** In Theorem 884.1 omit both order comparisons on $A_T$. Assume only that $A_T\ge0$, $\operatorname{Tr}_D A_T=rP$, and the complete source with cross block $X$ is physical. Keep arbitrary faithful reference tail conditionals $H_D,L_D$ of trace $r$, and the same two bridge factorizations and uniform Hilbert–Schmidt bounds. Then the coefficient-six bound and the common finite-copy recovery bound hold along all relative rates of $t,h,r\to0$.

*Proof.* Use the exact loss split of Theorem 884.1 before estimating its source-cross term. Replace the isolated tail loss and the source pinching cost together by Lemma 887.1. In the separate eigenbases of $H_D,L_D$, its first estimate gives the full source penalty with weights
$$
\ell_j=\log(1/d_j)-C_0
$$
and also retains the nonnegative budget $\mathcal H$. Indeed $\log P\le\log(p_{\max})I$, so $\operatorname{Tr}M_X(\log m\,I-\log R_T-\log P)$ is at least $\sum_j\ell_j\|z_j\|^2$ with $z_j=(A_G')^{-1/2}X'_j$ in the main graph coordinates of §881. There is no weakening of the logarithmic coefficient.

In the Schur factorization of the reference, the mixed term still costs at most $Ct^2\|X\|_2^2$ by the uniform reference-only integral $\int W_\xi^*W_\xi\le Ct^2 I$. For the retained bottom term use the proof of Theorem 885.1 with the new tail root budget. Namely the comparison of $\sqrt{A_T}$ to $G_T=\sqrt P\sqrt{R_T}$, and $G_T^*G_T\ge p_{\min}R_T$, give
$$
\int\operatorname{Tr} A_T W_\xi^*W_\xi\,d\xi
\ge c_b t^2\|b_b\|_2^2-Ct^2(\mathcal H+\operatorname{Tr}M_X).
$$
The independent reverse payment again uses the separate reverse columns of the physical bridge. The other reference terms and their principal and opposite graph components are exactly those estimated in §881 in the separate tail bases. Its square completions, shallow and deep cutoff, and graph estimates therefore give the same energy $\mathscr E$. To state the uniform absorption explicitly, put $\ell_*=\min_j\ell_j\ge \log(1/r)-C_0$ and $\Lambda=\log(1/h^2)$. The centered terms cost at most $C\mathscr E/\ell_*$ in unweighted squared norm. For deep forward columns, the fitted center is $O(\|u_j\|)$ and its retained energy bounds $\|u_j\|^2$ times $\frac12\min\{\sqrt{\ell_*},\Lambda-C_0\}-C_2$, which grows uniformly. For reverse columns the fitted center is $O(th(1+\Lambda)\|(b_b)_j\|_2)$ against energy $c_bt^2\|(b_b)_j\|_2^2$. These are the separate bounds of §881. Summing them gives
$$
\operatorname{Tr}M_X=\sum_j\|z_j\|^2
\le C\left(\ell_*^{-1}+
\big[\tfrac12\min\{\sqrt{\ell_*},\Lambda-C_0\}-C_2\big]^{-1}
+h^2(1+\Lambda)^2\right)\mathscr E=o(\mathscr E)
$$
for sufficiently small parameters. The fixed main dimension and bounded main source norm give $\|X\|_1=o(\sqrt{\mathscr E})$. Thus all the Schur error terms are absorbed and
$$
\Delta\ge (1-Ct^2)\mathcal H+(1-o(1))\mathscr E .
$$

The main and shallow forward recovery terms again use the common half-trace budget of Corollary 864.3. The relative root remainder, reverse and deep forward terms are negligible at scale $\sqrt{\mathscr E}$, since their root estimates did not use a source tail order bound. The isolated tail trace error is at most $C\sqrt{r(\mathcal H+\operatorname{Tr}M_X)}$ by the second part of Lemma 887.1 and the equal physical factor norms $\sqrt r$. This vanishes relative to $\sqrt{\mathcal H+\mathscr E}$. The common dual estimate proves coefficient six for $D_P\ge7$. For $D_P<7$, use Theorem 829.1 on small-loss subsequences and $e\to0$ on subsequences bounded away from zero, as in §886. The latter proof uses only trace mass and the reference bridge bounds.

Finally, the Schur purification factor of Corollary 881.2 differs from the pinched source root by at most $2\operatorname{Tr}M_X$ in squared Hilbert–Schmidt norm. The main root estimate and the new tail root estimate give squared distance to the common ordinary Petz factor at most $C(\mathcal H+\mathscr E)\le C'\Delta$. All estimates are uniform in the compact chart data of Corollary 879.2. Tensoring gives its stated common finite-copy recovery bound. $\square$

## 追加锚（本行以下为增补区）

## 888. Different retained marginals on the source windows

**Theorem 888.1 (Coefficient six with an unrestricted physical source tail).** Use the reference of Theorem 887.2, with fixed faithful main background $\tau$, bounded variable main reference perturbations, arbitrary faithful tail conditionals of trace $r$, and both bridges with their bounded Hilbert–Schmidt factorizations. Let the total source have fixed faithful retained marginal $P$ and let its tail $A_T$ be any positive block of trace $r$. Write $P_G$ for the actual retained marginal of $A_G/c$, where $c=1-r$. Assume the main source has the form $A_G=c(P_G\otimes\tau+tF)$, with $F$ bounded and $\operatorname{Tr}_G F=0$. Keep the fixed separated angle for the total retained $P$, and permit arbitrary cross block $X$ making the complete source physical. Along arbitrary relative rates $t,h,r\to0$ with positive loss the actual Petz score has $\limsup e^2/\Delta\le6$. The common finite-copy recovery estimate of Corollary 879.2 also holds with its compactness and common-reference hypotheses.

*Proof.* The cross block disappears under partial trace, so $cP_G+\operatorname{Tr}_D A_T=P$. In particular $P_G=P+O(r)$ and its spectral floor and separated angle are uniform for small parameters. Rebase the main data as in §879 using $P_G$ in the source. Let $\Delta_{G}$ be the isolated main loss with actual main marginal $P_G$, including its factor $c$. Its expansion is $t^2c\mathcal E_G+o(t^2a^2)$ as in that theorem, uniformly in the moving marginal. Omit the reference bridges temporarily, calling this reference $B_m$. Define
$$
\Psi_T=\operatorname{Tr}A_T(\log A_T-\log R_T)-\operatorname{Tr}A_T\log P .
$$
The exact loss after omitting the bridges is
$$
D(A\Vert B_m)-D(P\Vert Q)
=D(A\Vert A^d)+\Delta_G+cD(P_G\Vert P)+\Psi_T .
$$
Indeed the reference tail is $QR_T$. The main marginal subtraction is $cD(P_G\Vert Q)$, and the sum of the main and tail retained terms involving $\log Q$ cancels its total trace against $P$. The remaining terms in $\log P$ give $cD(P_G\Vert P)$ and the displayed tail expression. The term $cD(P_G\Vert P)$ is nonnegative.

Use $M_X,C,Z,\mathcal H$ from Lemma 887.1, with the total $P$ in $Z=\exp(\log R_T+\log P)$. The proof of that lemma gives
$$
\Psi_T+D(A\Vert A^d)
\ge\mathcal H+\operatorname{Tr}M_X(\log m\,I-\log R_T-\log P),
\qquad
\|\sqrt{A_T}-\sqrt P\sqrt{R_T}\|_2^2\le C_1(\mathcal H+\operatorname{Tr}M_X).
$$
In its entropy proof, $\Psi_T+D(A\Vert A^d)$ is exactly the entropy difference after subtracting $\operatorname{Tr}A_T\log Z$. Its proof of the root bound uses the actual marginal $P_Z$ of the normalized Gibbs state, the fixed total $P$, and $\operatorname{Tr}_D R_T=rI$. Neither proof here uses a relation between $P$ and the tail marginal.

The lost mass in the tail Gibbs comparison also pays for the change of retained marginal. To see this let $z_0=\operatorname{Tr}Z$ and $\mu=\operatorname{Tr}M_X\le r$. Since $\operatorname{Tr} C=r-\mu\le r$ and $z_0\le r$,
$$
\|C-Z\|_1\le2\sqrt r\,\|\sqrt C-\sqrt Z\|_2\le2\sqrt{r\mathcal H}.
$$
Also data processing for the normalized Gibbs pair as in §887 gives $D(P_Z\Vert P)\le\log(r/z_0)$. Pinsker and $z_0\log(r/z_0)\le r-z_0$ yield
$$
\|z_0 P_Z-rP\|_1\le z_0\sqrt{2\log(r/z_0)}+r-z_0
\le(\sqrt2+1)\sqrt{r(r-z_0)}.
$$
Contract partial trace on $C-Z$, add $\|M_X\|_1=\mu$, and use $c(P_G-P)=rP-\operatorname{Tr}_D A_T$. This proves
$$
\|P_G-P\|_1\le C_2\sqrt{r(\mathcal H+\mu)}
$$
uniformly.

The reference Schur factorization and the proof of Theorem 887.2 now apply with the same logarithmic weights and reverse term. The main graph rotation does not change the floor of $A_G$. Use $P_G$ in its main and shallow forward energy, since the main source block is $\langle v,P_Gv\rangle S+O(ta)$ in its low retained part. The top quadratic and the linear reference terms from the full reference are computed in the same separate tail spectral bases. The bottom reverse term uses the root budget with $P$, so it independently supplies $c_b t^2\|b_b\|_2^2$ up to $Ct^2(\mathcal H+\mu)$. The source center estimates are unchanged, giving $\mu=o(\mathscr E)$ and $\|X\|_1=o(\sqrt{\mathscr E})$ for the completed energy with actual $P_G$ in its main terms. The nonnegative $cD(P_G\Vert P)$ can be dropped. Thus
$$
\Delta\ge(1-Ct^2)\mathcal H+(1-o(1))\mathscr E .
$$

To estimate the trace residual, evaluate the Petz return first at $P_G$. Its distance from the actual return at $P$ is at most $\|P_G-P\|_1$, by contractivity of the physical Petz channel. In the leading main and shallow forward terms the common half-trace budget is now Corollary 864.3 at $P_G$. The tail baseline recovered at $P$ costs at most $C\sqrt{r(\mathcal H+\mu)}$, as in §887. Replacing that tail baseline by the one at $P_G$ costs at most $r\|P_G-P\|_1$, since $V_T^*(\cdot)V_T/r$ is a channel on the tail. Thus both replacements and the tail residual are negligible at the scale $\sqrt{\mathcal H+\mathscr E}$. If $D_P>7$, then $D_{P_G}\ge7$ eventually, and the main and shallow common budget proves coefficient six. If $D_P\le7$, use Theorem 829.1 for small-loss subsequences, with the actual $P$. For losses bounded away from zero the same $e\to0$ argument as in §886 applies, now also using $\|P_G-P\|_1=O(r)$.

For the common recovery estimate, the source Schur purification is within a squared distance $O(\mu)$ of the pinched source root. On the main its root differs from $\sqrt{P_G}(I\otimes\sqrt S)$ by $O(ta)$ in Hilbert–Schmidt norm. Replacing $P_G$ there by $P$ costs $O(\|P_G-P\|_1)$ since both retained spectra have uniform floors. On the tail the root bound with the total $P$ applies already. Combining these with the original relative normalized reference root estimate gives squared purification error $O(\mathcal H+\mathscr E)=O(\Delta)$. The channel uses the common reference and the actual retained source of each label, exactly as in Corollary 879.2. $\square$

## 追加锚（本行以下为增补区）

## 889. The Gibbs budget for a coherent reference tail

**Theorem 889.1 (An order-free Gibbs budget with actual retained reference coherence).** Let the retained space have dimension $d$ and let $B_T>0$ be an arbitrary reference tail of trace $r$, with retained marginal $rQ$. Let $P>0$ be a retained density and let $A=\left(\begin{smallmatrix}A_G&X\\X^*&A_T\end{smallmatrix}\right)\ge0$, with $A_G\ge mI$ for $m>0$ and $\operatorname{Tr}A_T=r$. The joint operators $P,Q$ below are lifted by the identity. Set
$$
\begin{aligned}
A^d&=A_G\oplus A_T,\qquad M_X=X^*A_G^{-1}X,\qquad C=A_T-M_X,\qquad \mu=\operatorname{Tr}M_X,\\
Z&=\exp(\log B_T+\log P-\log Q),\qquad z=\operatorname{Tr}Z,\qquad
\mathcal H=D_{\rm u}(C\Vert Z)+r-z,\\
\Psi_T&=\operatorname{Tr}A_T(\log A_T-\log B_T-\log P+\log Q),\qquad
G_T=\sqrt P\,Q^{-1/2}\sqrt{B_T}.
\end{aligned}
$$
Then $0<z\le r$, $\mathcal H\ge0$, and
$$
\begin{aligned}
\Psi_T+D(A\Vert A^d)
&\ge\mathcal H+\operatorname{Tr}M_X(\log m\,I-\log B_T-\log P+\log Q),\\
\|\sqrt{A_T}-G_T\|_2^2&\le C_d(\mathcal H+\mu),\\
\|\operatorname{Tr}_D A_T-rP\|_1&\le C_0\sqrt{r(\mathcal H+\mu)} .
\end{aligned}
$$
The first right-hand side is at least $\mathcal H+\mu\log(m/(dr))$. One can take $C_d=(d+2)^2+2$ and $C_0=\sqrt{8+2\sqrt2}$, independent of joint and retained spectral floors and tail dimension.

*Proof.* Write $P_Z=\operatorname{Tr}_D(Z/z)$. Both $Z/z$ and $B_T/r$ are physical states. Their true data-processing loss is
$$
\begin{aligned}
\Delta_Z&=D(Z/z\Vert B_T/r)-D(P_Z\Vert Q)\\
&=\log(r/z)+\operatorname{Tr}P_Z(\log P-\log Q)
-\operatorname{Tr}P_Z(\log P_Z-\log Q)\\
&=\log(r/z)-D(P_Z\Vert P)\ge0.
\end{aligned}
$$
This gives both $z\le r$ and the Gibbs marginal bound without a commutativity hypothesis. The Schur factor switch in Lemma 887.1 gives
$$
\operatorname{Tr}A\log A-\operatorname{Tr}A_G\log A_G
\ge\operatorname{Tr}C\log C+(1+\log m)\mu .
$$
Now $\Psi_T+D(A\Vert A^d)$ is the trace difference on the left minus $\operatorname{Tr}A_T\log Z$. Substitute $A_T=C+M_X$ and $\operatorname{Tr}C=r-\mu$ to obtain the first estimate. This works on the source support when the source is singular. To bound its penalty from below, the retained spectral-block pinching in an eigenbasis of $Q$ gives $B_T\le d\,\operatorname{diag}_Q B_T$. Each diagonal block has trace $rq_i$ and hence is at most $rq_i I$. Therefore $B_T\le dr Q$ on the joint space. Operator monotonicity of the logarithm gives $\log B_T-\log Q\le\log(dr)I$. Also $\log P\le0$, which proves the claimed penalty bound.

For the root estimate, use the logistic comparison for the actual pair $(Z/z,B_T/r)$ as in Continuation X, Theorem 807.1. Its distinct retained frequencies are $\log(p_i^{(Z)}/q_j)$, at most $d^2$ in number, with coincident frequencies grouped. The frozen point evaluation $ \texttt{PetzLogisticEvaluation.weighted\_evaluation}$ bounds the value of an exponential sum at zero in squared norm by its number of frequencies times the logistic quadratic. Apply it to each mixed joint eigenpair of the two amplitudes and sum. Scaling by $z$ gives
$$
\|\sqrt Z-\sqrt{z/r}\sqrt{P_Z}\,Q^{-1/2}\sqrt{B_T}\|_2^2
\le d^2 z\Delta_Z\le d^2(r-z).
$$
The difference from the second amplitude to $G_T$ has squared norm exactly $r\|\sqrt{z/r}\sqrt{P_Z}-\sqrt P\|_2^2$, since $\operatorname{Tr}_D[Q^{-1/2}B_TQ^{-1/2}]=rI$. The same trace-root inequality and scalar calculation as in Lemma 887.1 bound this by $4(r-z)$. Finally $\|\sqrt{A_T}-\sqrt C\|_2^2\le\mu$ and $\|\sqrt C-\sqrt Z\|_2^2\le D_{\rm u}(C\Vert Z)$ as in that lemma. The triangle inequality bounds the distance by $\sqrt\mu+\sqrt{D_{\rm u}(C\Vert Z)}+(d+2)\sqrt{r-z}$. Cauchy–Schwarz gives $C_d$.

For the marginal estimate, $\|C-Z\|_1\le2\sqrt{r\mathcal H}$ by comparing the two roots and using their trace masses at most $r$. Also $\|zP_Z-rP\|_1\le(\sqrt2+1)\sqrt{r(r-z)}$ by Pinsker, $D(P_Z\Vert P)\le\log(r/z)$ and $z\log(r/z)\le r-z$. Partial trace contracts the first trace distance. Adding the marginal of $M_X$ costs $\mu\le\sqrt{r\mu}$ because $0\le M_X\le A_T$. Cauchy–Schwarz in the three quantities $D_{\rm u}(C\Vert Z),r-z,\mu$ gives $C_0$. $\square$

## 追加锚（本行以下为增补区）

## 890. Two-way bridges with coherent reference flags

**Theorem 890.1 (Coefficient six for coherent reference tails in a common flag basis).** Keep the variable main and physical source assumptions of Theorem 888.1, including arbitrary source tail and cross-window coherence and the total retained marginal $P$. In the reference tail choose any finite flag weights $d_j>0$ of sum $r$. In each flag, the tail block of $B/(1-q)$ is
$$
N_j=d_j\begin{pmatrix}1&h\overline{k_j}\\ hk_j&h^2\end{pmatrix},
\qquad |k_j|\le \kappa<1,\qquad \sum_j d_j k_j=0 .
$$
The complex $k_j$ and the weights can vary. Keep the two main-to-tail bridges of Theorem 881.1 with columns $(b_f)_j=\sqrt{d_j}(J_f)_j$ and $(b_b)_j=\sqrt{d_j}(J_b)_j$ in the original retained order. The bridge factors have uniformly bounded Hilbert–Schmidt norms. Then along arbitrary relative rates of $t,h,r\to0$ the actual ordinary Petz score has $\limsup e^2/\Delta\le6$ on positive loss, and the common finite-copy recovery of Corollary 879.2 holds in its stated compact chart.

*Proof.* The reference tail has actual retained marginal $rQ$ by the zero sum in the statement. Before the bridges are added use Theorem 889.1 on the physical reference tail $B_T=(1-q)\bigoplus_j N_j$, with the total $P$. The exact marginal subtraction is that of Theorem 888.1 with $\Psi_T$ as in §889. The actual source main marginal is $P_G=P+O(r)$. With $D$ diagonal of eigenvalues $d_j$, the tail is comparable in operator order to $Q\otimes D$, with constants $1-\kappa,1+\kappa$. Therefore
$$
\log B_T-\log Q\le I\otimes\log D+C_0 I .
$$
The entropy inequality of §889 gives the source column weights $\ell_j=\log(1/d_j)-C_1$ and the independent nonnegative budget $\mathcal H$. The weights are scalar within each retained flag, and hence unchanged by rotating the retained basis separately at every flag. The same theorem bounds the tail recovery-factor error squared by $C(\mathcal H+\mu)$, and the retained marginal mismatch by $C\sqrt{r(\mathcal H+\mu)}$, where $\mu=\operatorname{Tr}M_X$. This gives all baseline bounds used below.

Rotate the main reference by its graph unitary of §881. The main floor and its upper and lower retained scales remain bounded multiples of $1,h^2$. Independently diagonalize each $N_j$. Its high eigenvalue is $\beta_j^+=d_j(1+O(h^2))$ and its low eigenvalue is $\beta_j^-=h^2 d_j\theta_j$, where $\theta_j$ is bounded above and below by fixed positive constants. Its unitary has diagonal entries $1+O(h^2)$ and off-diagonal entries $O(h)$. These statements follow from the spectral gap and determinant $h^2d_j^2(1-|k_j|^2)$.

In the reference Schur factorization of Lemma 871.1, let $V$ denote the full bridge, $N=\bigoplus_j N_j$, and $M$ the main reference block. In the original tail basis the comparison of the inverse main block with its retained pinching gives $V^*(M+\xi I)^{-1}V\le Ct^2\,\operatorname{diag}(D,h^2D)\le Ct^2N$. Indeed the forward column has factor $h^2/(h^2+\xi)$ and the reverse column factor $h^2/(1+\xi)$, and the two-term square inequality bounds the mixed blocks. The Schur inverse is comparable to the unperturbed main inverse by the same order. Hence $\int W_\xi^*W_\xi\le Ct^2I$, integrating $N(N+\xi I)^{-2}$. The mixed Schur remainder therefore costs at most $Ct^2\|X\|_2^2$ as before.

On each flag the ordinary baseline tail factor is $G_T=\sqrt P Q^{-1/2}\sqrt{B_T}$. Its square $G_T^*G_T$ is at least a fixed positive multiple of $d_j I$ on that flag. Indeed $Q^{-1/2}B_T Q^{-1/2}\ge(1-\kappa)d_j I$, so both squared singular-value matrices of $Q^{-1/2}\sqrt{B_T}$ have this floor per flag. The root estimate of §889 and the argument of §885 therefore lower-bound the integrated bottom term by a fixed multiple of its trace against $I\otimes D$, up to $Ct^2(\mathcal H+\mu)$. In the low tail column of flag $j$, the bridge into the original high main block is $th(b_b)_j(1+O(h^2))$. The forward bridge there lies in the original low main block, so the diagonal main inverse lower bound makes these contributions nonnegative separately. Restricting the reverse column integral to $0\le\xi\le \beta_j^-$ gives the same positive budget $R_{b,j}=c_b t^2\|(b_b)_j\|^2$ as in §881, since $\beta_j^-\asymp h^2d_j$. This calculation is in the original main retained order and does not require that the two bridge sizes be comparable.

It remains to complete the source columns with the principal top quadratic and linear mixed terms. In the main graph rotation, for the moment keep only its diagonal blocks on the incoming bridges. In one tail spectral column with eigenvalue $\beta$, write its main weighted resolvent curve as $f(\xi)=f_L(\xi)+f_H(\xi)$, the low and high main parts. Set $u=f_L(0),v=f_H(0)$. Uniformly in the curve, the scale bounds of §881 give $\|f_s(\xi)\|\le C b_s/(b_s+\xi)\|f_s(0)\|$ for $b_L=h^2,b_H=1$. The approximation at zero has error at most $C\xi\|f_s(0)\|/b_s$ for $0\le\xi\le b_s$. Although the two curves need not be orthogonal in the source metric, these estimates apply by the main source floor. When $\beta\le h^2$, put $K=\log(h^2/\beta)$ and $\Lambda=\log(1/h^2)$. Splitting at $h^2$ and $1$ gives
$$
\begin{aligned}
k&=\int_0^\infty f(\xi)\frac{d\xi}{\beta+\xi}
  =K(u+v)+\Lambda v+O(\|u\|+\|v\|),\\
T&=\int_0^\infty\|f(\xi)\|^2\frac{d\xi}{\beta+\xi}
  =K\|u+v\|^2+\Lambda\|v\|^2+O((\|u\|+\|v\|)^2).
\end{aligned}
$$
On $[0,h^2]$ the comparison curve is $u+v$, and the error integrates to $O(\|u\|+\|v\|)$ because it is bounded by $C\xi/h^2$ times that norm. On $[h^2,1]$ the comparison curve is $v$ and the errors have factors $h^2/\xi$ and $\xi$. Their integrals against $(\beta+\xi)^{-1}$ are bounded. After $1$ the tails are integrable by the resolvent decay. These observations give the analogous squared estimate as well.

For a high tail column, $u$ is proportional in norm to $t\|(b_f)_j\|/h$, and $\|v\|\le Ct h^2\|(b_b)_j\|$ by the tail rotation. Put $\ell_*=\min_j\ell_j\to\infty$. Call the high column deep when $\log(h^2/\beta_j^+)>\sqrt{\ell_*}$, and shallow otherwise.

In a deep high column $K+\Lambda=\ell_j+O(1)$. Substituting the two-scale formulas into $T-\|k\|^2/\ell_j$ cancels the leading terms in $\|v\|^2$ and $\operatorname{Re}\langle u,v\rangle$. The result is bounded below by
$$
\|u\|^2\,\frac{K(\ell_j-K)}{\ell_j}-C(\|u\|+\|v\|)^2 .
$$
Here $\ell_j-K=\Lambda+O(1)$, so the positive coefficient grows uniformly. Keep, for instance, half this growing coefficient times $\|u\|^2$ as the forward budget $R_{f,j}$. The negative $C\|v\|^2$ costs $o(R_{b,j})$. The center $k/\ell_j$ is bounded by $C(\|u\|+\|v\|)$ and thus negligible at scale $\sqrt{R_{f,j}+R_{b,j}}$.

In a shallow high column, ignore the high main curve temporarily and use the top quadratic $T_L$ for the low main curve. As in §881, its linear squared norm divided by $\ell_j T_L$ is $o(1)$, because its positive log depth is at most $\sqrt{\ell_*}$. The high main curve has quadratic and squared linear norm divided by $\ell_j$ bounded by $C\|v\|^2(1+\log(1/d_j))$. In shallow columns $\log(1/d_j)\le \Lambda+\sqrt{\ell_*}+C$, and $\ell_*\le\log(1/d_j)+C$, hence $\log(1/d_j)\le C(1+\Lambda)$. Consequently its contributions cost $o(R_{b,j})$ and the cross top quadratic is $o(T_L+R_{b,j})$ by Cauchy–Schwarz. Keep $R_{f,j}=T_L$. Its main outer resolvent comparison in §881 gives
$$
T_L=(1+o(1))t^2\,\langle v_{\rm ret},P_Gv_{\rm ret}\rangle
\sum_i |(b_f)_{ij}|^2 I(\beta_j^+,h^2s_i),
$$
where $v_{\rm ret}$ is the low retained unit vector. The factors $1+O(h^2)$ from the flag rotation are included in the relative error. This pays the actual normalized forward linear root in these columns, since Lemma 864.2 applies to $\beta_j^+$. It also shows, together with the deep estimate, that all columns satisfy
$$
t^2\|(b_f)_j\|^2\le C(h^2+r)R_{f,j}.
$$

In a low tail column, the high main curve is the reverse bridge with $\|v\|\le Ct h\|(b_b)_j\|$. The low main curve is the rotated forward term, with $\|u\|\le Ct\|(b_f)_j\|$. Now $K=\ell_j+O(1)$. Substitution into the same two-scale formulas shows that the completed coefficient is bounded below by
$$
-C\left[(1+\Lambda+\Lambda^2/\ell_j)\|v\|^2
 +(1+\Lambda)\|u\|\|v\|+\|u\|^2\right].
$$
This includes the $O(\|u\|+\|v\|)$ error in the linear integral, since $\ell_j$ grows uniformly. The three terms are $o(R_{f,j}+R_{b,j})$ by the previous forward bound and $h(1+\Lambda)\to0$. Its fitted center is bounded by $C(\|u\|+(1+\Lambda)\|v\|)$ and is likewise negligible. The centered source energy in both completed cases remains $\ell_j$ times the squared distance to the center. Shallow columns retain their full uncentered source weights up to $1-o(1)$.

Let $\mathscr E$ be the main energy $t^2c\mathcal E_G$, all the retained column energies, and their centered or uncentered source energies. The preceding estimates give $\mu=o(\mathscr E)$. Restore the off-diagonal blocks of the main graph rotation. Their column sizes from each original bridge are at most $Ct^2h^2 a\sqrt{d_j}\|(J_{f/b})_j\|$ by §881. At the opposite scale their integrated quadratic and squared linear norm are bounded by $Ct^4a^2 d_j(\|(J_f)_j\|+\|(J_b)_j\|)^2(1+\log(1/d_j))^k$, for $k=1,2$ respectively. For the low main scale the factor $h^2$ cancels its inverse. At the high scale a possible additional $\Lambda$ is absorbed by the $h^2$ in the amplitude. The principal raw quadratic in either column is at most $C(1+\log(1/d_j))(R_{f,j}+R_{b,j})$ by the displayed two-scale formulas and the shallow integral bounds. Thus the same moment bound $\sup_{0<d\le r}d(1+\log(1/d))^2\to0$ gives $o(\mathscr E)$ errors by Cauchy–Schwarz, including the linear pairing with the source. We obtain
$$
\Delta\ge(1-Ct^2)\mathcal H+(1-o(1))\mathscr E .
$$

For the weighted square-root expansion, rotate only the tail by the flag unitary $U_T$. The reference baseline becomes diagonal in each retained scale on the main and in each flag on the tail. The row weight $\widetilde R_h$ that is one on the high and $h^{-1}$ on the low rows commutes with that baseline. The map from the rotated normalized rows to the actual normalized rows has bounded operator norm, because $R_hU_T\widetilde R_h^{-1}$ is uniformly bounded by the $O(h)$ rotation. Thus the weighted Sylvester estimate from §879 gives a relative remainder in the actual rows as well. The main perturbation and the normalized forward high-tail row have Hilbert–Schmidt size $O(\sqrt{\mathscr E})$. The adjoint forward row carries an additional $h$. The reverse low-tail row has normalized size $O(t\|b_b\|_2)$ and its linear return is suppressed by $\sqrt r$ from multiplication by the baseline tail root, whose operator norm is $O(\sqrt r)$ by the relative order. The rotated forward low-tail row has size $O(t\|b_f\|_2)$ and the rotated reverse high-tail row has size $O(th^2\|b_b\|_2)$, both negligible at scale $\sqrt{\mathscr E}$. These size bounds follow directly from the Sylvester denominators, which are the sums of the two square roots at the respective scales. The main linear term and the shallow forward high-tail row are therefore the only leading terms. In the latter, the right flag rotation can be retained in the Hermitian test as a unitary identification of the high-tail columns. Its half-trace bound is the forward half-trace budget of Corollary 864.3 with the kernel $I(\beta_j^+,h^2s_i)$. Both budgets use one contraction on the whole space and sum to at most $3/2$.

The source cross norm, the baseline tail residual, and the retained marginal replacement $P_G$ by $P$ are negligible at scale $\sqrt{\mathcal H+\mathscr E}$ by Theorems 888.1 and 889.1. This proves coefficient six when $D_P>7$. In the remaining range apply Theorem 829.1 on small-loss subsequences and use $e\to0$ on subsequences bounded away from zero, as in §886. Finally the same weighted normalized root bound and the Schur purification factor give squared distance $O(\mathcal H+\mathscr E)$ to the common actual Petz factor. Tensoring proves the stated common recovery bound. $\square$

## 追加锚（本行以下为增补区）

## 891. Unequal conditional masses in coherent reference flags

**Theorem 891.1 (Coefficient six with unequal coherent flag masses).** Keep the main and source hypotheses of Theorem 890.1. In the reference tail take flag blocks of $B/(1-q)$ of the form
$$
N_j=
\begin{pmatrix}
a_j&h\sqrt{a_j b_j}\,\overline{k_j}\\
h\sqrt{a_j b_j}\,k_j&h^2 b_j
\end{pmatrix},
\qquad
a_j,b_j>0,\quad \sum_j a_j=\sum_j b_j=r,
$$
where $|k_j|\le\kappa<1$ and $\sum_j\sqrt{a_j b_j}\,k_j=0$. The original forward bridge into the low main block uses $f_j=\sqrt{a_j}(J_f)_j$ on the high tail input. The original reverse bridge into the high main block uses $g_j=\sqrt{b_j}(J_b)_j$ on the low tail input. Their common factor in the reference is $th$, with both $J$ uniformly bounded in Hilbert–Schmidt norm. Put $\Lambda=\log(1/h^2)$ and assume
$$
\epsilon_h(1+\Lambda)^2=O(1),\qquad
\epsilon_h=\max_j h^2 b_j/a_j .
$$
Then the actual ordinary Petz score has $\limsup e^2/\Delta\le6$ on positive loss as $t,h,r\to0$. The common product recovery estimate of Corollary 879.2 holds under its compactness and common-reference hypotheses. The ratio $a_j/b_j$ can grow without a rate constraint.

*Proof.* Write $\rho_j=b_j/a_j$ and let $\beta_j^+,\beta_j^-$ be the high and low eigenvalues of $N_j$. The max condition implies $\epsilon_h\to0$. The normal form bounds give $\beta_j^+\asymp a_j$ and $\beta_j^-\asymp h^2 b_j$. A flag unitary has diagonal entries $1+O(\theta_j^2)$ and off-diagonal entries bounded by $\theta_j=C h\sqrt{\rho_j}$. Indeed the unperturbed gap is $a_j-h^2b_j\ge a_j/2$ eventually, and the determinant is $h^2a_jb_j(1-|k_j|^2)$. All constants below are uniform in the allowed flag data.

Use the physical reference tail $B_T=(1-q)\bigoplus_jN_j$, with actual marginal $rQ$. The upper order comparison $B_T\le(1+\kappa)Q R_T$ holds with $R_T$ diagonal, taking values $a_j,b_j$ in the original retained flag coordinates. The source penalty in Theorem 889.1 is therefore at least the penalty with operator $-\log R_T-C_0I$. On a flag the change of this operator under the spectral rotation has norm at most $C\theta_j|\log\rho_j|$. For $\rho_j\le1$ it is $O(h)$ by boundedness of $\sqrt x|\log x|$ on $(0,1]$. For $\rho_j\ge1$, one has $\log\rho_j\le\Lambda$ eventually, and $\theta_j\Lambda=O(1)$. Thus in the rotated coordinates the source penalty is bounded below by diagonal weights
$$
\ell_{a,j}=\log(1/a_j)-C_1,\qquad
\ell_{b,j}=\log(1/b_j)-C_1
$$
on high and low columns respectively. Their common minimum $\ell_*$ tends to infinity. The independent budget $\mathcal H$, the source-mass parameter $\mu$, and the estimates on the baseline tail factor and mismatch of retained marginals are those of Theorem 889.1. The main source marginal is $P_G$, and the exact marginal subtraction is the split of Theorem 888.1.

The mixed Schur remainder is controlled as in §890. Indeed the reference-only bound on $V^*(M+\xi I)^{-1}V$ is $Ct^2\bigoplus_j\operatorname{diag}(a_j,h^2b_j)\le Ct^2 N$. It follows from the bridge factors $\sqrt{a_j},\sqrt{b_j}$, the two main resolvent scales, and Cauchy–Schwarz on the two contributions. The relative Hilbert–Schmidt norm of the bridge is $O(t)$ by the same factorizations and the lower comparison of $N$ with its diagonal. Thus $\int W_\xi^*W_\xi\,d\xi\le Ct^2I$, with $W_\xi$ the Schur remainder factor of Lemma 871.1. The cost of its mixed term is at most $Ct^2\|X\|_2^2$.

For the reverse payment write $N_\xi=N+\xi I$ and $F_\xi=M+\xi I-VN_\xi^{-1}V^*$. Then $W_\xi=F_\xi^{-1/2}VN_\xi^{-1}$. For the baseline factor $G_T=\sqrt P Q^{-1/2}\sqrt{B_T}$ the squared triangle inequality gives

$$
\int\operatorname{Tr}A_T W_\xi^*W_\xi\,d\xi
\ge \tfrac12\int\|W_\xi G_T^*\|_2^2\,d\xi
-\operatorname{Tr}\!\left[(\sqrt{A_T}-G_T^*)^*
  \left(\int W_\xi^*W_\xi\,d\xi\right)(\sqrt{A_T}-G_T^*)\right].
$$

The error is at most $Ct^2(\mathcal H+\mu)$ by Theorem 889.1 and $\|\sqrt{A_T}-G_T^*\|_2=\|\sqrt{A_T}-G_T\|_2$. Let $\Pi_H$ be the original high main projection. For $\xi\le1$, the inverse order $F_\xi^{-1}\ge(M+\xi I)^{-1}\ge c\Pi_H$ follows from the retained diagonal comparison for $M$. Apply it by congruence with $VN_\xi^{-1}G_T^*$. Since $G_T^*G_T\ge p_{\min}\sqrt N R_h^2\sqrt N$, this gives

$$
\|W_\xi G_T^*\|_2^2
\ge c p_{\min}\bigl\|R_h\sqrt N N_\xi^{-1} V^*\Pi_H\bigr\|_2^2
\ge c p_{\min} t^2 h^2\sum_j\|g_j\|^2
 \left|\langle v_{\rm ret}, R_h\sqrt{N_j}(N_j+\xi I)^{-1}v_{\rm ret}\rangle\right|^2 .
$$

The last step keeps only the original low row in each flag. The forward bridge is absent from $V^*\Pi_H$. For $0\le\xi\le\beta_j^-$ the retained row has modulus
$$
h^{-1}\sum_{\sigma=\pm}
\frac{\sqrt{\beta_j^\sigma}}{\beta_j^\sigma+\xi}
|\langle v_{\rm ret},e_{j,\sigma}\rangle|^2
\ \ge\ \frac{c}{h\sqrt{\beta_j^-}} .
$$
The two summands have the same sign, and $|\langle v_{\rm ret},e_{j,-}\rangle|$ is bounded below. Integrate each nonnegative summand over its own interval $[0,\beta_j^-]$ to retain $R_{b,j}=c_bt^2\|g_j\|^2$ with a fixed $c_b>0$. The estimate uses no spectral order lower bound on the physical source tail.

Rotate both the main graph and the flags for the entropy calculation. Temporarily keep only the diagonal blocks of the main graph rotation on the incoming bridges as in §890. For the weighted main curve $f_L(\xi)+f_H(\xi)$ of a tail spectral column, put $u=f_L(0)$ and $v=f_H(0)$. For $\beta\le h^2$ use the two-scale formula of §890 with $K=\log(h^2/\beta)$ and $L=K+\Lambda$. The linear integral $k$ has leading term $Ku+Lv$ with error $O(\|u\|+\|v\|)$. The top quadratic $T$ has leading term $K\|u+v\|^2+\Lambda\|v\|^2$. At source weight $\ell$ the following is the completed coefficient after subtracting $\|k\|^2/\ell$:

$$
\frac{K(\ell-K)}{\ell}\|u\|^2
+\frac{2K(\ell-L)}{\ell}\operatorname{Re}\langle u,v\rangle
+\frac{L(\ell-L)}{\ell}\|v\|^2
+O\!\left((\|u\|+\|v\|)^2+
\frac{\|Ku+Lv\|}{\ell}(\|u\|+\|v\|)\right).
$$

This follows by expanding the norm square and using $\ell\ge1$ for small $r$. In deep high columns $L=\ell_{a,j}+O(1)$, so the error is $O((\|u\|+\|v\|)^2)$. In low columns $K=\ell_{b,j}+O(1)$, so the extra error from the linear integral has size at most $C(\Lambda/\ell_{b,j})\|v\|(\|u\|+\|v\|)$, which is covered by the displayed low-column deficit below.

In a high tail column $\|u\|\asymp t\|f_j\|/h$ and $\|v\|\le Ct h\theta_j\|g_j\|$. For deep columns $K>\sqrt{\ell_*}$, one has $K+\Lambda=\ell_{a,j}+O(1)$. The leading mixed terms cancel in the completed quadratic exactly as in §890. The retained forward budget $R_{f,j}$ is a uniformly growing multiple of $\|u\|^2$, and the negative $O(\|v\|^2)$ is $o(R_{b,j})$. Both fitted-center terms are negligible in unweighted norm at their retained scales. For shallow high columns the low-main linear squared norm divided by $\ell_{a,j}$ is $o(T_L)$, with $T_L$ its top quadratic. The high-main contaminant has quadratic and weighted linear squared costs bounded by $C\|v\|^2(1+\log(1/a_j))$. Shallowness implies $\log(1/a_j)\le C(1+\Lambda)$ as in §890, so these costs and mixed terms are negligible relative to $T_L+R_{b,j}$. Retain $R_{f,j}=T_L$ in this case. Its low-main resolvent comparison uses the actual $\beta_j^+$, with the flag projection factor $1+O(\epsilon_h)$, so it pays the same forward trace budget from §864. Also, by Lemma 864.2 in shallow columns and the growing coefficient in deep columns,
$$
t^2\|f_j\|^2\le C(h^2+a_j)R_{f,j}.
$$

In a low tail column the reverse high-main part satisfies $\|v\|\le Ct h\|g_j\|$. The extra low-main forward term satisfies $\|u\|\le Ct\sqrt{\rho_j}\|f_j\|$. Therefore
$$
\|u\|^2\le C(h^2\rho_j+b_j)R_{f,j}\le C(\epsilon_h+r)R_{f,j}.
$$
Here $K=\ell_{b,j}+O(1)$. Substituting into the two-scale completion gives the same possible deficit as in §890, bounded by a constant times
$$
(1+\Lambda+\Lambda^2/\ell_{b,j})\|v\|^2+
(1+\Lambda)\|u\|\|v\|+\|u\|^2 .
$$
The bounds on $u,v$ make this $o(R_{f,j}+R_{b,j})$, because $h(1+\Lambda)\to0$ and $\epsilon_h+r\to0$. Its center is bounded by $C(\|u\|+(1+\Lambda)\|v\|)$ and is negligible at the same energy scale. Let $\mathscr E$ consist of the retained forward and reverse budgets, the main energy and the centered or uncentered source energies, as in §890. The preceding centers and the growing $\ell_*$ imply $\mu=o(\mathscr E)$.

We detail the error from restoring the off-diagonal main graph blocks because the two flag depths need not be comparable. Write $L_a=1+\log(1/a_j)$ and $L_b=1+\log(1/b_j)$. The principal raw quadratic is at most $C L_a(R_{f,j}+R_{b,j})$ in the high tail column and $C L_b(R_{f,j}+R_{b,j})$ in the low column, by the two-scale formula and the shallow bounds. The opposite main components have amplitudes bounded by $Ct^2h^2 a(\|f_j\|+\theta_j\|g_j\|)$ in the high column and $Ct^2h^2 a(\theta_j\|f_j\|+\|g_j\|)$ in the low column, where $a$ is the rebased main perturbation size. At the low main scale the $h^2$ cancels when taking the resolvent at zero. At the high main scale a factor $h^2$ absorbs a possible additional $\Lambda$ in the low column. Thus the quadratic error times its column factor $L_a$ or $L_b$, and the squared error of the linear integral, are controlled after summation by $Ct^4a^2$ times the largest of
$$
a_j L_a^2,\qquad b_j\theta_j^2 L_a^2,\qquad
b_j L_b^2,\qquad a_j\theta_j^2 L_b^2 .
$$
The Hilbert–Schmidt bounds on $J_f,J_b$ are used here. These four quantities tend to zero uniformly. For the second, if $a_j\ge b_j$ use $L_a\le L_b$. Otherwise $L_a\le L_b+\Lambda$ eventually and $\theta_j^2\Lambda^2=O(1)$. For the last, $\theta_j^2 a_j\le Ch^2 b_j$. The other two are bounded by the usual $x(1+\log(1/x))^2$ moment on $x\le r$. Cauchy–Schwarz against the principal raw energies and the source proves $o(\mathscr E)$ errors. As in §890 this yields
$$
\Delta\ge(1-Ct^2)\mathcal H+(1-o(1))\mathscr E .
$$

For the normalized root, rotate the tail only and use a commuting row weight $T_h$ with values $1+\sqrt{\rho_j}$ on its high flag eigenvector and $h^{-1}$ on its low eigenvector, with the original $R_h$ on the main rows. If $U_j=\left(\begin{smallmatrix}c_j&-\overline{s_j}\\s_j&c_j\end{smallmatrix}\right)$ is the flag unitary, the left multiplier from the weighted spectral rows to the actual normalized rows is the block

$$
R_h U_j T_{h,j}^{-1}
=\begin{pmatrix}
c_j/(1+\sqrt{\rho_j})&-h\overline{s_j}\\
s_j/(h(1+\sqrt{\rho_j}))&c_j
\end{pmatrix}.
$$

Since $|s_j|\le C h\sqrt{\rho_j}$, its operator norm is uniformly bounded. The per-flag weights themselves can diverge. To see why the Sylvester remainder is nevertheless uniform, write $R$ for the rotated baseline, $W$ for the perturbation, $J=\sqrt{R+W}-\sqrt R$, and $Y$ for the linear Sylvester term, all in the rotated coordinates. The main and bridge factorizations give $\|R^{-1/2}WR^{-1/2}\|_2\le Ct$, as in the Schur estimate above. Lemma 877.1 gives $\|J R^{-1/2}\|_\infty\le Ct$. Since $T_h$ commutes with $R$, the entrywise Sylvester estimate of §879 gives

$$
\|T_h(J-Y)\|_2\le\|T_h J^2 R^{-1/2}\|_2
\le Ct\|T_h J\|_2
\le Ct\bigl(\|T_h Y\|_2+\|T_h(J-Y)\|_2\bigr).
$$

Absorb the last term. The multiplier just displayed and the right unitary then give the same relative remainder in the actual rows, with constant independent of the largest flag ratio.

The leading forward high-tail root on the main low rows has size at most $Ct\|f_j\|/(h+\sqrt{a_j})$, against $R_{f,j}$. Its tail adjoint row gains $h(1+\sqrt{\rho_j})\le h+\sqrt{\epsilon_h}$. The rotated forward low-tail root is at most $Ct\sqrt{\rho_j}\|f_j\|$ in either weighted row, negligible by the bound against $(\epsilon_h+r)R_{f,j}$. The reverse high-tail contamination is at most $Ct(h\sqrt{\epsilon_h}+\epsilon_h)\|g_j\|$ in either row. The reverse principal low-tail row is $O(t\|g_j\|)$ and its linear return gains $\sqrt r$ from the baseline normalized tail factor, as in §890. Its main high adjoint row is $O(th\|g_j\|)$. Thus only the main and shallow high-tail forward terms can contribute at leading order. The left row change is the identity on the main part, and its remaining right unitary identification with the spectral tail leaves the single contraction budget in Corollary 864.3 unchanged. Its sum is at most $3/2$.

The baseline tail error and the change of marginal from $P_G$ to $P$ are negligible by Theorem 889.1. The remainder of the trace proof and the common purification argument is exactly the one of Theorem 890.1. For $D_P\le7$ and losses not tending to zero use the same vanishing absolute error bound as there. These arguments preserve the original relative recovery estimate and prove both conclusions. $\square$

## 追加锚（本行以下为增补区）

## 892. Joint completion of the two flag logarithms

**Theorem 892.1 (Coefficient six under a mass-weighted separation condition).** In Theorem 891.1 replace the hypothesis $\epsilon_h(1+\Lambda)^2=O(1)$ by
$$
\epsilon_h\longrightarrow0,\qquad r\epsilon_h(1+\Lambda)^2\longrightarrow0 .
$$
The coefficient-six and common finite-copy recovery conclusions hold. In particular $\epsilon_h(1+\Lambda)^2$ may diverge.

*Proof.* The flag eigenvalues, rotations, reverse Schur payment, and weighted square-root argument in §891 use only $\epsilon_h\to0$. In the entropy calculation keep the two source columns of a flag together. The original lower logarithmic penalty from §889 is $\operatorname{diag}(\ell_a,\ell_b)$, with $\ell_a=\log(1/a_j)-C_0$ and $\ell_b=\log(1/b_j)-C_0$. In spectral tail coordinates its matrix is
$$
L=U_j^*\operatorname{diag}(\ell_a,\ell_b)U_j.
$$
Throughout this proof $\ell_*$ is the minimum of all these weights and grows without bound. If $a_j\ge b_j$, the additive rotation comparison in §891 still works, since $h\sqrt{b_j/a_j}|\log(b_j/a_j)|=O(h)$. We treat only $b_j>a_j$ below.

Use $k_+,k_-$ for the two linear integrals of the principal main graph components in one flag and put $k=(k_+,k_-)$. If $x$ is the matrix of weighted source columns in the same flag, the exact completion of its logarithmic penalty is
$$
\operatorname{Tr}(xLx^*)-2\operatorname{Re}\operatorname{Tr}(x k^*)
=\|(x-kL^{-1})L^{1/2}\|_2^2-\operatorname{Tr}(k L^{-1} k^*).
$$
We compare only the subtracted centre energy with the scalar completion of §891. Put $l=\ell_a-\ell_b=\log(b_j/a_j)\in[0,\Lambda]$ eventually, $d=l/(\ell_a\ell_b)$, and let $\theta$ be the bound on the off-diagonal entry of $U_j$ from §891. Then
$$
\operatorname{Tr}(k L^{-1}k^*)-
\left(\|k_+\|^2/\ell_a+\|k_-\|^2/\ell_b\right)
\le d\bigl(\theta^2\|k_+\|^2+2\theta\|k_+\|\|k_-\|\bigr).
$$
Indeed the diagonal entries of $L^{-1}-\operatorname{diag}(1/\ell_a,1/\ell_b)$ are $d|s_j|^2$ and $-d|s_j|^2$, and its off-diagonal entry has modulus at most $d\theta$.

For this comparison use the size parameters $H=t\|f_j\|/h$ and $V=t h\|g_j\|$. Write $A,B$ for the norms of the forward and reverse pieces of $k_+$, and $C,D$ for those of $k_-$. The spectral bounds in §891 give
$$
B\le C_1 \ell_a\theta V,\qquad
C\le C_1 \ell_b\theta H,\qquad
D\le C_1(\ell_b+\Lambda)V.
$$
The respective high-main curves have scale one, with logarithmic depths $\ell_a+O(1)$ and $\ell_b+\Lambda+O(1)$. The low-main curve in the low column has depth $\ell_b+O(1)$ and its zero-resolvent norm is at most $C_1\theta H$. Also $V^2\le C_1 h^2 R_{b,j}$ and $\theta^2 H^2\le C_1(\epsilon_h+r)R_{f,j}$ by the scalar budgets of §891.

For the low-main curve in the high column, if $\beta_j^+\le h^2$, put $K=\log(h^2/\beta_j^+)$ and $m=1+K$. We have $K=\ell_b+l-\Lambda+O(1)\le\ell_b+O(1)$, and $A\le C_2mH$. In deep columns $R_{f,j}\ge c_2 K\Lambda H^2/\ell_a$ by the growing completed coefficient of §891, where $m\asymp K$. In shallow columns $R_{f,j}=T_L\ge c_2mH^2$ from its low-main resolvent integral. If instead $\beta_j^+\ge h^2$, write $x_0=h^2/\beta_j^+\le1$. Splitting the integral at $h^2$ and $\beta_j^+$ gives
$$
A\le C_2x_0(1+\log(1/x_0))H,\qquad R_{f,j}\ge c_2x_0 H^2 .
$$
The latter follows by integrating the square over $[0,h^2]$. In this regime $\theta^2\le C_2 b_j x_0$ since $\beta_j^+\asymp a_j$.

These estimates make the added centre cost negligible. We give the component bounds to account for arbitrary ratios of the bridge sizes. For the forward terms,
$$
\theta^2 d A^2+\theta d A C
\le C_3(\epsilon_h+r)R_{f,j}.
$$
When $\beta_j^+\le h^2$, the left side is at most $C\theta^2(l/\ell_a)m H^2$, since $m\le C\ell_b$, and in deep columns use $l\le\Lambda$. When $\beta_j^+\ge h^2$, the diagonal part is at most $C\theta^2 R_{f,j}$ by boundedness of $x_0(1+\log(1/x_0))^2$. The mixed part is at most $C b_jR_{f,j}$ by $\theta^2\le Cb_jx_0$ and boundedness of $x_0(1+\log(1/x_0))$. For the reverse terms,
$$
\theta^2 d B^2+\theta d B D
\le C_4 h^2(1+\Lambda)^2 R_{b,j},
$$
using $\ell_a/\ell_b=1+l/\ell_b$, $\theta=O(1)$ and $\ell_b\ge1$. The cross part of the high diagonal square is covered by doubling the two pure bounds. In the off-diagonal term, $A/\ell_a\le C_5\sqrt{R_{f,j}}$ in all regimes, so
$$
\theta d A D\le C_5 h(1+\Lambda)^2\sqrt{R_{f,j}R_{b,j}}.
$$
For the other mixed term use $\theta H\le C_5\sqrt{\epsilon_h+r}\sqrt{R_{f,j}}$ to get
$$
\theta d B C\le C_5 h(1+\Lambda)\sqrt{R_{f,j}R_{b,j}} .
$$
All coefficients tend to zero. This proves that using the exact rotated weight changes the subtracted centre energy by at most $o(R_{f,j}+R_{b,j})$, uniformly in the flag. The uncentered shallow energy used in §891 can be recast in centred form here. In those shallow high columns $\|k_+\|^2/\ell_a=o(R_{f,j}+R_{b,j})$ by §891, so the same forward and reverse budgets are retained.

The fitted centre remains negligible in unweighted norm. The diagonal inverse gives terms bounded by $A/\ell_a+B/\ell_a+C/\ell_b+D/\ell_b$. The first is $o(\sqrt{R_{f,j}})$ by the shallow ratio of §891 or the growing deep coefficient, the third is bounded by $C\theta H$, and the two reverse terms are $O((1+\Lambda)V)$. The correction to the centre has size at most $C\theta d(A+B+C+D)$. Here $A/\ell_b\le C H$ when $\beta_j^+\le h^2$ and $A/\ell_b\le C\sqrt{R_{f,j}}$ otherwise. Also $B/\ell_b\le C(1+\Lambda)\theta V$, $d\le1/\ell_b$, and the preceding bounds apply to the remaining terms. Consequently the centre costs $o(\sqrt{R_{f,j}+R_{b,j}})$. The centred source penalty controls the unweighted square by the factor $1/\ell_*$, since the spectrum of $L$ is $\{\ell_a,\ell_b\}$. This again proves $\mu=o(\mathscr E)$.

To restore the off-diagonal main graph terms, the proof of §891 needs only the four vanishing moments listed there. For the one that involves both logarithmic depths, when $b_j>a_j$ we have
$$
b_j\theta^2(1+\log(1/a_j))^2
\le C\left[b_j(1+\log(1/b_j))^2+
r\epsilon_h\Lambda^2\right]\longrightarrow0
$$
uniformly. The other moments vanish as before. The same weighted Cauchy–Schwarz argument restores all graph terms with cost $o(\mathscr E)$. This proves the loss bound of §891 under the stated hypotheses. Its sharp trace estimate and common purification argument then give both conclusions. $\square$

## 追加锚（本行以下为增补区）

## 893. Scale-specific estimates for the main graph rotation

**Theorem 893.1 (Coefficient six under spectral separation).** In Theorem 891.1 assume only $\epsilon_h=\max_j h^2 b_j/a_j\to0$. Its coefficient-six bound and common finite-copy recovery estimate hold.

*Proof.* Apply the joint completion of §892. Up to restoration of the off-diagonal blocks of the main graph rotation, all its estimates use only $\epsilon_h\to0$. We refine the estimate for the low-main component in the high tail column that comes from the reverse bridge.

For a tail eigenvalue $\beta$ and a main scale $s\in\{h^2,1\}$ define $M_s(\beta)=1+\log_+(s/\beta)$, with $\log_+(x)=\max(0,\log x)$. If a weighted main resolvent curve has norm at most $u\,s/(s+\xi)$ at $\xi\ge0$, its integral with measure $d\xi/(\beta+\xi)$ has norm at most $C uM_s(\beta)$. Its squared norm integral is at most $C u^2M_s(\beta)$. Split each integral at $s$, bound the curve on $[0,s]$ by $u$, and use decay as $s/\xi$ on $[s,\infty)$.

Put $L_a=1+\log(1/a_j)$ and $L_b=1+\log(1/b_j)$ for each flag. In the high tail column $\beta_j^+\asymp a_j$, so $M_{h^2}(\beta_j^+)\le C\min(L_a,L_b)$. The bound by $L_b$ follows from $\beta_j^+\gtrsim h^2b_j$. Also $h^2L_a\le C L_b$ since $a_j\ge h^2b_j$ and $h^2\Lambda$ is bounded. The principal low-main contribution to the raw quadratic is exactly $R_{f,j}$ in shallow columns. In deep columns it is at most $C M_{h^2}(\beta_j^+)H^2$, where $H=t\|f_j\|/h$, and $R_{f,j}\gtrsim H^2$ by the growing completed coefficient in §891. The principal high-main contribution is at most $C L_a\theta_j^2 h^2R_{b,j}$ by the zero-resolvent bound in §892. Thus the whole principal high-column raw quadratic satisfies both
$$
T_+^0\le C L_a(R_{f,j}+R_{b,j}),\qquad
T_+^0\le C L_b(R_{f,j}+R_{b,j}).
$$
For the low tail column $\beta_j^-\asymp h^2 b_j$, the low-main curve has depth $M_{h^2}(\beta_j^-)\le C L_b$ and zero-resolvent squared norm $O((\epsilon_h+r)R_{f,j})$. The high-main curve has depth $O(L_b+\Lambda)$ and zero-resolvent squared norm $O(h^2 R_{b,j})$. Hence $T_-^0\le C L_b(R_{f,j}+R_{b,j})$.

Let $a$ be the rebased main perturbation size of §891. The off-diagonal main graph bound of that section gives the following zero-resolvent norm bounds, with the common multiplier $Ct^2a$ omitted:
$$
\begin{array}{c|cc}
 & \text{high main} & \text{low main} \\
 \text{high tail} & h^2\|f_j\| & \theta_j\|g_j\| \\
 \text{low tail} & h^2\theta_j\|f_j\| & \|g_j\|
\end{array}
$$
Each summand satisfies the resolvent curve bound at its listed main scale. In the high tail column pair the high-main error with the $L_a$ estimate on $T_+^0$, and pair the low-main error with the $L_b$ estimate on $T_+^0$. Their integral depths are bounded by $C L_a$ and $C L_b$, respectively. In the low tail column use $L_b$ for $T_-^0$. Its low-main error has depth at most $C L_b$. For its high-main error, the depth is $O(L_b+\Lambda)$ and $h^2(L_b+\Lambda)\le C L_b$.

For each of the four errors, the squared linear integral and its raw quadratic multiplied by the selected depth factor of the principal quadratic are therefore bounded by $Ct^4a^2$ times the corresponding expression
$$
a_j L_a^2\|(J_f)_j\|^2,\quad
b_j\theta_j^2 L_b^2\|(J_b)_j\|^2,\quad
a_j\theta_j^2 L_b^2\|(J_f)_j\|^2,\quad
b_j L_b^2\|(J_b)_j\|^2 .
$$
All four scalar weights tend uniformly to zero because $\theta_j$ is bounded, $a_j\theta_j^2\le C h^2 b_j$, and $\sup_{0<x\le r}x(1+\log(1/x))^2\to0$. The Hilbert–Schmidt bounds on the bridges and $ta=O(\sqrt{\mathscr E})$ give a combined linear error of norm $o(\sqrt{\mathscr E})$. Its pairing with the weighted source columns costs $o(\mathscr E)$ since their squared norm is $\mu=o(\mathscr E)$ by §892. The four mixed quadratic terms with the principal curves cost $o(\mathscr E)$ by Cauchy–Schwarz over the integrals and the flags using the selected depth factors. The squared quadratic of the sum of the error curves is nonnegative. This yields the same lower bound on $\Delta$ as in §892. The normalized root and product factor estimates in §891 already use only $\epsilon_h\to0$ and now give the asserted conclusions. $\square$

## 追加锚（本行以下为增补区）

## 894. Coherent reference tails without a common flag basis

**Lemma 894.1 (Compressed square-root resolvent integral).** Let $N,D>0$ on a finite-dimensional Hilbert space, with $cD\le N\le CD$ for $0<c\le C<\infty$. Let $\Pi$ be any orthogonal projection commuting with $D$. Then
$$
\int_0^\infty \|\Pi\sqrt N(N+\xi I)^{-1}v\|^2\,d\xi
\ \ge\ c_0\|v\|^2\qquad(v\in\operatorname{ran}\Pi)
$$
for a constant $c_0>0$ depending only on $c,C$.

*Proof.* Operator monotonicity of the logarithm gives $\|\log N-\log D\|\le K$, where $K=\max(|\log c|,|\log C|)$. Put $\xi=e^y$ and $k(y)=1/(2\cosh(y/2))$. Multiplication of the integrand vector by $e^{y/2}$ gives $\Pi k(y-\log N)v$. Under the unitary Fourier transform in $y$ this becomes $\widehat k(s)\Pi N^{-is}v$ by spectral calculus. The Duhamel formula for the difference of unitary exponentials gives $\|N^{-is}-D^{-is}\|\le K|s|$. Since $\Pi D^{-is}v=D^{-is}v$, the transformed vector has norm at least $|\widehat k(s)|\|v\|/2$ for $|s|\le 1/(2(1+K))$. The function $\widehat k$ is continuous and has strictly positive value at zero since $k$ is positive and integrable. Plancherel therefore gives the asserted lower bound with dimension-independent constant. $\square$

**Theorem 894.2 (Coefficient six for a deep coherent tail).** Keep the main and source hypotheses of Theorem 890.1. In the reference tail of $B/(1-q)$ take
$$
N=\begin{pmatrix}
A_0 & h A_0^{1/2}K^* B_0^{1/2}\\
h B_0^{1/2}K A_0^{1/2} & h^2 B_0
\end{pmatrix},
\quad
A_0,B_0>0,\quad
\operatorname{Tr}A_0=\operatorname{Tr}B_0=r.
$$
Assume $\|K\|\le\kappa<1$ and $\operatorname{Tr}(B_0^{1/2}K A_0^{1/2})=0$. The forward bridge from the high retained tail space to the low main space is $th J_f A_0^{1/2}$. The reverse bridge from the low retained tail space to the high main space is $th J_b B_0^{1/2}$. The Hilbert–Schmidt norms of $J_f,J_b$ are uniformly bounded. If $\|A_0\|/h^2\to0$, the coefficient-six and common finite-copy recovery conclusions of Theorem 890.1 hold without simultaneous diagonalization of the tail blocks.

*Proof.* Write $D=\operatorname{diag}(A_0,h^2 B_0)$ and let $\Pi_L$ project onto the low retained tail space. We have $(1-\kappa)D\le N\le(1+\kappa)D$. The actual retained marginal is $rQ$ by the trace constraint. Theorem 889.1 and log monotonicity with the upper comparison give the independent $\mathcal H$ and the source penalty with operator
$$
L=\operatorname{diag}(-\log A_0,-\log B_0)-C_0 I.
$$
Its least eigenvalue $\ell_*$ goes to infinity. The actual marginal split and the baseline tail and marginal estimates are those of §§888–889. Denote the original forward and reverse bridge factors by $F=J_f A_0^{1/2}$ and $G=J_b B_0^{1/2}$. The reference bridge $V$ satisfies $V^*(M+\xi I)^{-1}V\le Ct^2D\le Ct^2N$ by the main resolvent order and the two factors above. The Schur mixed error is therefore bounded by $Ct^2\|X\|_2^2$ as in §891.

For the bottom term use the baseline factor $G_T$ and the squared triangle estimate of §891. Its error is at most $Ct^2(\mathcal H+\mu)$ by §889. For $\xi\le1$, the main inverse lower bound on the original high main projection eliminates the forward bridge from the lower bound for the baseline contribution. The resulting integrand is at least $c t^2$ times the squared Hilbert–Schmidt norm of $\Pi_L\sqrt N(N+\xi I)^{-1}G^*$, with the columns of $G^*$ in the low retained tail space. Here $h$ in the bridge cancels $h^{-1}$ from the row normalization. By Lemma 894.1 the integral over all $\xi$ is bounded below by $c_0\|G\|_2^2$. The integral over $\xi>1$ is bounded by $\|N\|\|G\|_2^2$ since $\|\sqrt N(N+\xi I)^{-1}\|\le\sqrt{\|N\|}/\xi$. Thus we retain $R_b=c_b t^2\|G\|_2^2$ for a fixed $c_b>0$.

Rotate the main graph and retain its diagonal blocks on the incoming curves. In original tail coordinates let $u$ and $v$ be the low and high principal main resolvent curves at zero in the weighted source metric. They have support on the high and low tail spaces respectively. Their sizes satisfy $\|u\|_2\asymp t\|F\|_2/h$ and $\|v\|_2\le Ct h\|G\|_2$. For the first comparison use the fixed floor of the main source and the invertible diagonal block of the main graph rotation on the low main input. Write
$$
\Lambda=\log(1/h^2),\qquad J_N=\log(h^2)I-\log N,
\qquad J_D=\log(h^2)I-\log D.
$$
Both depths are positive for small parameters since $\|N\|/h^2\to0$. Their operator-norm difference is at most a constant by log monotonicity. Use the two-scale integrals of §890 on each spectral column of $N$. Their linear integral $k$ and raw quadratic $T$ satisfy
$$
\begin{aligned}
\|k-uJ_N-v(J_N+\Lambda I)\|_2&\le C(\|u\|_2+\|v\|_2),\\
\big|T-\operatorname{Tr}[(u+v)J_N(u+v)^*]-\Lambda\|v\|_2^2\big|
&\le C(\|u\|_2+\|v\|_2)^2.
\end{aligned}
$$
These bounds follow by squaring and summing the uniform linear errors and summing the quadratic errors in the spectral basis. They hold even when the number of spectral columns increases. Replacing $J_N$ by $J_D$ costs the same displayed errors by the operator-norm bound. In the leading raw quadratic the mixed term now vanishes because $J_D$ is block diagonal and $u,v$ have disjoint column supports.

Complete the source square exactly with $L$ as in §892. For each eigenvalue $\alpha$ of $A_0$, the forward leading completed coefficient on that column of $u$ is
$$
K_\alpha-\frac{K_\alpha^2}{K_\alpha+\Lambda-C_0}
=\frac{K_\alpha(\Lambda-C_0)}{K_\alpha+\Lambda-C_0},
\qquad K_\alpha=\log(h^2/\alpha).
$$
These coefficients tend uniformly to infinity since $\min_\alpha K_\alpha\to\infty$ and $\Lambda\to\infty$. Keep half their quadratic sum as $R_f$. On a low physical tail column of eigenvalue $\beta$ of $B_0$, the reverse leading coefficient is
$$
-\frac{(K_\beta+\Lambda)(\Lambda+C_0)}{K_\beta-C_0},
\qquad K_\beta=\log(1/\beta),
$$
whose negative contribution is bounded by $C(1+\Lambda)^2\|v\|_2^2=o(R_b)$. The leading fitted center $k_0L^{-1}$ for $k_0=uJ_D+v(J_D+\Lambda I)$ has norm at most $C(\|u\|_2+(1+\Lambda)\|v\|_2)$. The replacement of $k_0$ by $k$ in the completed constant thus costs at most $C(\|u\|_2+\|v\|_2)(\|u\|_2+(1+\Lambda)\|v\|_2)$. This is $o(R_f+R_b)$ because $\|u\|_2^2=o(R_f)$ and $(1+\Lambda)^2\|v\|_2^2=o(R_b)$, with zero terms interpreted by the associated bounds. The exact center is also $o(\sqrt{R_f+R_b})$. Let $\mathscr E$ be the main energy, $R_f+R_b$, and the centered source energy. Since $L\ge\ell_* I$, we again have $\mu=o(\mathscr E)$.

To restore the opposite main graph blocks, for a spectral column of $N$ of eigenvalue $\gamma$ write $m_\gamma=1+\log(h^2/\gamma)$. The scale bounds of §890 and the integral estimate of §893 give its principal raw quadratic $T^0_\gamma\le C m_\gamma(\|u_\gamma\|^2+(1+\Lambda)\|v_\gamma\|^2)$. In particular $\sum_\gamma T^0_\gamma/m_\gamma\le C(R_f+R_b)$. The omitted opposite main curves have zero-resolvent norm bounds $Ct^2 a h^2\|F_\gamma\|$ at scale one and $Ct^2 a\|G_\gamma\|$ at scale $h^2$, where $F,G$ are extended by zero to the other physical tail space and $a$ is the rebased main perturbation size. The squared norm of their combined linear integrals plus $\sum_\gamma m_\gamma T^1_\gamma$ for their combined raw quadratic is at most
$$
Ct^4a^2\big(\|F(I+J_N)\|_2^2+\|G(I+J_N)\|_2^2\big).
$$
Indeed the depth at scale one is $m_\gamma+\Lambda$ with $h^2(m_\gamma+\Lambda)\le C m_\gamma$, and the other depth is $m_\gamma$. The two norms on the right tend uniformly to zero. Replace $J_N$ by $J_D$ using the bounded log difference and $\|F\|_2+\|G\|_2=O(\sqrt r)$. For $J_D$ the claim follows from the Hilbert–Schmidt bounds and
$$
\sup_{0<x\le r} \sqrt x(1+\log(1/x))\longrightarrow0,
$$
since $0<\log(h^2/\alpha)\le\log(1/\alpha)$ on the forward block. Cauchy–Schwarz with the reciprocal depths on $T^0_\gamma$ gives $o(\mathscr E)$ for the quadratic crossing. The linear crossing has the same bound by $\mu=o(\mathscr E)$ and $ta=O(\sqrt{\mathscr E})$. We obtain $\Delta\ge(1-Ct^2)\mathcal H+(1-o(1))\mathscr E$.

For the normalized root take the baseline with the retained pinching of the main block and the full physical tail $N$. Use the commuting weight $h^{-1}I$ on the whole tail and the original retained row weight on the main. Its conversion to actual rows is a contraction on the tail. The relative Hilbert–Schmidt perturbation is $O(t)$ by the bridge factorizations and $N\asymp D$, so the weighted Sylvester remainder estimate of §891 applies. The forward linear root has weighted norm $O(t\|F\|_2/h)=o(\sqrt{R_f})$, by the denominator at least a constant times $h$. The reverse linear root has main-row norm $O(th\|G\|_2)$ and tail-row norm $O(t\|G\|_2)$ by its high main denominator. The latter's linear return is multiplied by the normalized baseline tail root. This has operator norm $O(\sqrt r)$ by the order $Q^{-1/2}B_TQ^{-1/2}\le C\operatorname{diag}(A_0,B_0)$. Hence the reverse linear return is $o(\sqrt{R_b})$. Only the main term contributes at leading order, and the main half-trace dual budget of §864 at $P_G$ is at most $3/2$. The baseline tail and marginal replacements use §889. The remaining estimates, including the bounded $D_P$ cases and the same common product recovery channel, follow as in §891. $\square$

**Corollary 894.3 (Coefficient six for arbitrary positive flag mass ratios).** In Theorem 891.1 drop the assumption on $\epsilon_h$. Both conclusions hold.

*Proof.* Partition the physical flags into $a_j\le h^2\sqrt r$ and its complement, with tail projections $E_1,E_2$. Then $\|A_0 E_1\|/h^2\le\sqrt r$, $\|B_0 E_1\|\le r$, and $h^2b_j/a_j\le\sqrt r$ in the second group. Use the deep estimates of Theorem 894.2 on the first group and the separated estimates of §§892–893 on the second group inside the original physical experiment.

Apply the actual-marginal and Gibbs split once to the whole tail, using global trace balance and zero retained coherence. The individual groups can have different masses and nonzero retained coherence. The baseline comparison for the bottom contribution also uses the whole source tail and pays $Ct^2(\mathcal H+\mu)$ once. Apply Lemma 894.1 on the entire unperturbed tail to retain the payment $R_b=c_b t^2\|G\|_2^2$. This payment splits as $R_b=\sum_i c_b t^2\|GE_i\|_2^2$. Choose the fixed $c_b$ small enough for both local estimates.

In the graph coordinates for the main and original coordinates for the tail, write $x_i=xE_i$ for the weighted source matrix, $k_i=kE_i$ for the principal linear integral, and $T_i$ for the principal raw quadratic of group $i$. The spectral calculus of the tail preserves both groups. Use the original logarithmic penalty as $L$, with the following lower comparison in the separated flags with $a_j\ge b_j$. On those flags one may use the diagonal logarithmic weights in spectral coordinates, decreased by a fixed constant as in §892, and rotate this lower penalty back to the physical coordinates. This choice still gives a lower bound on the global source penalty. Since $L$ commutes with $E_i$, the fitted-centre penalty satisfies
$$
\operatorname{Tr}(xLx^*)-2\operatorname{Re}\operatorname{Tr}(xk^*)+\sum_i T_i
=\sum_{i=1}^2\left(\|(x_i-k_iL^{-1})L^{1/2}\|_2^2+
T_i-\operatorname{Tr}(k_iL^{-1}k_i^*)\right).
$$
In particular the inverse introduces no cross term between the two groups. The deep estimate uses only log comparison and the upper spectral bounds on that group. The separated argument uses the exact two-column completion for $b_j>a_j$ and the bounded rotation-weight comparison for $a_j\ge b_j$. Thus the completed terms and their portion of $R_b$ retain the respective forward and reverse energies with uniform $o(1)$ relative losses. The squared norms of the fitted centres sum over the groups and are $o(\mathscr E)$ for the single energy $\mathscr E$ consisting of the main energy and all retained tail and centred source energies. This gives $\mu=o(\mathscr E)$.

Restore the main graph terms on the full tail using the two groups' integral estimates. The original main supports put the forward graph error in the high main block and the reverse graph error in the low main block. In each group the Hilbert–Schmidt bounds on the bridge factors make the weighted quadratic crossings and the pairing with $x_i$ cost $o(\mathscr E)$, as in §893 and the proof of Theorem 894.2. There is one main energy and one lower bound
$$
\Delta\ge (1-Ct^2)\mathcal H+(1-o(1))\mathscr E.
$$

For the square-root perturbation assemble the commuting row weights from the two groups into one weight on the baseline. The deep forward and both groups' reverse returns are negligible at scale $\sqrt{\mathscr E}$. Let $S$ consist of the separated group's shallow forward spectral columns after the unitary identification of §891, and let $G$ in the subscripts below denote the main space. The leading trace estimate uses one Hermitian contraction $W$ on the full space. The main squared dual budget of Corollary 864.3 uses $W_{GG}^2$ with $B_*$ at the actual $P_G$. The shallow forward budget uses $W_{GS}W_{SG}$ with $R_v\le B_*$. Consequently their sum is bounded by
$$
\operatorname{Tr}\!\left((B_*\otimes\widehat\tau)
[W_{GG}^2+W_{GS}W_{SG}]\right)
\le \operatorname{Tr} B_*\le 3/2,
$$
where $\widehat\tau$ is the rebased main environment density and the compression of $W^2$ to the main space dominates the bracket. Cauchy–Schwarz against the retained energies gives the same coefficient six, with the bounded $D_P$ and remaining marginal estimates handled as in §891. Combining the weighted root and source-factor bounds uses one actual common physical reference, so the product recovery estimate follows as in §891. $\square$

## 追加锚（本行以下为增补区）

## 895. Sharp logarithmic cost of nearly singular tail coherence

**Proposition 895.1 (Sharp order of the compressed reverse resolvent bound).** In Lemma 894.1 write $M=\max(|\log c|,|\log C|)$. Its lower bound can be taken at least $c_1/(1+M)$ with an absolute $c_1>0$. For the physical tails in Theorem 894.2 as $\kappa\uparrow1$, the smallest squared norm of the compressed resolvent on a unit low retained input can have order $1/\log(1/(1-\kappa))$, even under the deep-tail and exact retained-marginal conditions. An actual reverse bridge in the same tail family attains this order in the bottom Schur contribution relative to its squared bridge budget.

*Proof.* With $k$ and the unitary transform of Lemma 894.1, take an absolute $s_0\in(0,1/2]$ so that $|\widehat k(s)|\ge|\widehat k(0)|/2$ for $|s|\le s_0$. Keep the interval $|s|\le s_0/(1+M)$ in the Plancherel integral. On this interval both the Fourier weight and the norm of the compressed unitary on a unit vector have positive absolute lower bounds. This gives $c_1/(1+M)$.

For the matching order, take $N_*=\operatorname{diag}(e^{-j})_{0\le j<n}$ and the unit vector $v=n^{-1/2}(1,\ldots,1)$. Compress to its span and use the orthogonal complement as the high space. For $\phi(x)=x/(2\sinh(x/2))$ with $\phi(0)=1$, scalar integration gives
$$
\int_0^\infty
\big|\langle v,\sqrt{N_*}(N_*+\xi I)^{-1}v\rangle\big|^2\,d\xi
=\frac{1}{n^2}\sum_{i,j=0}^{n-1}\phi(i-j).
$$
Indeed for positive unequal $\lambda,\mu$ the integral of
$\sqrt{\lambda\mu}/[(\lambda+\xi)(\mu+\xi)]$ is
$\log(\lambda/\mu)/(2\sinh(\log(\lambda/\mu)/2))$, with continuous value one at equality. The sum is between $1/n$ and $C/n$ because all terms are positive and $\sum_{j\in\mathbb Z}\phi(j)<\infty$.

Let $A_*$ be the high principal block and $d_*=\langle v,N_*v\rangle$ the low scalar block. If $w$ is the high-to-low off-diagonal column in the block decomposition, its relative coherence squared is $\kappa_n^2=w^*A_*^{-1}w/d_*$. The exact low Schur complement gives
$$
1-\kappa_n^2=\frac{1}{d_*\langle v,N_*^{-1}v\rangle}\asymp n^2e^{-n}.
$$
Here the first scalar factor is of order $1/n$ and the inverse moment is of order $e^n/n$ by their geometric sums. Thus $\log(1/(1-\kappa_n))\asymp n$.

To obtain a physical tail with equal high and low environment dimensions, add $n-2$ positive uncoupled low directions of eigenvalue $d_*/n^2$ each. Let $d_{\mathrm{tot}}$ be the trace of this extended low block and put $h^2=d_{\mathrm{tot}}/\operatorname{Tr}A_*\asymp1/n$. Identify the high and low environment spaces by taking the high basis vector paired with $v$ orthogonal to the unique coupled high vector $w$. This makes the retained off-diagonal trace vanish. Scale the entire tail operator by $n^{-2}$, put $A_0=n^{-2}A_*$, and take $B_0$ to be the extended low block divided by $h^2n^2$. Then $\operatorname{Tr}A_0=\operatorname{Tr}B_0=r\to0$ and $\|A_0\|/h^2=O(1/n)$. Padding leaves the compressed resolvent norm on $v$ unchanged, and overall scaling leaves its $\xi$ integral unchanged by substitution. Relative coherence is also unchanged. This realizes the upper bound of the same logarithmic order on physical tails.

For the actual bottom contribution, keep this $N$ and take a two-dimensional retained main block, with one environment label. Use the product reference main block $M=(1-r)\operatorname{diag}(1,h^2)$ in the normalization of $B/(1-q)$. Let $u$ be the unit high main vector and choose the reverse bridge $V=th g\,|u\rangle\langle v|$, with $g^2=\langle v,B_0v\rangle$. This is $J_b=|u\rangle\langle v|$ on the low physical tail, of Hilbert–Schmidt norm one, and $J_f=0$. The reference bridge has zero retained partial trace since it connects orthogonal environment labels. The relative reference bridge bound is $O(t/\sqrt{1-\kappa_n})$ by $N\ge(1-\kappa_n)\operatorname{diag}(A_0,h^2B_0)$. Choose positive $t=t_n\to0$ with $t_n/\sqrt{1-\kappa_n}\to0$. The full reference is then faithful, and its relative normalization has exact retained marginal $Q$.

Fix a faithful retained source $P$ as in the main chart. On the tail choose the actual source block $A_T=G_T^*G_T$ with $G_T=\sqrt P Q^{-1/2}\sqrt{B_T}$. Its trace is $r$ since $B_T$ has retained marginal $rQ$. Take source cross block zero and source main block $(1-r)P_G$, with $P_G=(P-\operatorname{Tr}_D A_T)/(1-r)$. This is faithful for small $r$ and gives exact total retained marginal $P$. It fits the one-environment-label main chart with source perturbation zero.

With $F_\xi=M+\xi I-V(N+\xi I)^{-1}V^*$ as in §891 and $W_\xi=F_\xi^{-1/2}V(N+\xi I)^{-1}$, the actual bottom contribution is
$$
\int_0^\infty\operatorname{Tr}(A_T W_\xi^*W_\xi)\,d\xi
=t^2 h^2 g^2 \int_0^\infty
\langle u,F_\xi^{-1}u\rangle
\|G_T(N+\xi I)^{-1}v\|^2\,d\xi .
$$
The high main coefficient is bounded above uniformly in $\xi$ and below by a positive constant for $\xi\le1$, using the rank-one high main Schur correction and the choice of $t_n$. Write $S_\xi=\sqrt N(N+\xi I)^{-1}$ and let $\Pi_H,\Pi_L$ be the physical retained tail projections. The fixed positive spectral bounds on $P$ give
$$
h^2\|G_T(N+\xi I)^{-1}v\|^2
\asymp h^2\|\Pi_H S_\xi v\|^2+\|\Pi_L S_\xi v\|^2 .
$$
The full uncompressed integral is $\int_0^\infty\|S_\xi v\|^2\,d\xi=1$ by spectral calculus. The low compressed integral has order $1/n$ by the computed sum. Its part over $\xi>1$ has size at most $\|N\|=O(n^{-2})$. Since $h^2\asymp1/n$, the actual bottom contribution is bounded above and below by constant multiples of $t^2g^2/n$. This proves the stated sharpness for the reverse Schur payment. $\square$

## 追加锚（本行以下为增补区）

## 896. Mixed spectral scales in a noncommuting reference tail

**Theorem 896.1 (Coefficient six throughout the coherent-tail chart).** In Theorem 894.2 drop the hypothesis $\|A_0\|/h^2\to0$. Keep the fixed relative coherence bound $\|K\|\le\kappa<1$, the actual retained marginals, and all main, source and bridge assumptions of that theorem. The asymptotic ordinary Petz estimate $\limsup e^2/\Delta\le6$ holds on positive loss. The common finite-copy recovery estimate of Corollary 879.2 holds under its stated hypotheses. The conclusion allows arbitrary noncommuting $A_0,B_0,K$ and arbitrary simultaneous shallow and deep tail spectra.

*Proof.* Write $s=h^2$, $\Lambda=\log(1/s)$, $D=\operatorname{diag}(A_0,sB_0)$, and let $P_H,P_L$ be the physical high and low retained tail projections. As in §894, $N\asymp D$, the source logarithmic penalty is $L=\operatorname{diag}(-\log A_0,-\log B_0)-C_0I$, and $L\ge\ell I$ for $\ell=\log(1/r)-C_0\to\infty$. Use Theorems 888.1 and 889.1 once on the actual joint states. They give the independent Gibbs energy $\mathcal H$, the source mass $\mu=\|x\|_2^2$ with $x$ the weighted source cross block, and the estimates on the baseline Petz factor and retained marginal. The bottom Schur payment in §894 uses only $\|N\|\to0$ when restricting Lemma 894.1 to $\xi\le1$. It therefore gives $R_b=c_b t^2\|G\|_2^2$ on the whole tail, where $F=J_f A_0^{1/2}$ and $G=J_b B_0^{1/2}$ are extended by zero to the other physical retained space. The Schur mixed error remains $Ct^2(\mathcal H+\mu)$ by the order $V_{\rm br}^*(M+\xi I)^{-1}V_{\rm br}\le Ct^2D$. Here $V_{\rm br}$ denotes the entire reference bridge.

In the main graph coordinates keep the diagonal blocks of the rotation on the incoming bridges. Let $U,V$ be the zero-resolvent weighted main curves of the principal forward and reverse bridges, with $U=UP_H$ and $V=VP_L$. The two main scales of §890 give $\|U\|_2\asymp t\|F\|_2/h$ and $\|V\|_2\le Ct h\|G\|_2$. All curve estimates below use the same positive main source metric, whose upper and lower spectral bounds are fixed. Let
$$
d=\sqrt\ell,\qquad E_S=\mathbf1_{[s e^{-d},\infty)}(N),\qquad E_D=I-E_S,\qquad J=\log(s)I-\log N,\quad J_0=\log(s)I-\log D.
$$
Operator log comparison gives $\|J-J_0\|\le C$. Write $U_D=UE_D$ and use $T_S$ for the forward raw quadratic integrated over $E_S$. The forward linear integral is $k_S+k_D$, with the two terms supported on $E_S$ and $E_D$. Denote the full reverse linear integral by $k_b$.

For a scale $z$ put $a_z(\beta)=\int z/(z+\xi)\,d\xi/(\beta+\xi)$ and $b_z(\beta)=\int [z/(z+\xi)]^2\,d\xi/(\beta+\xi)$, with both integrals over the nonnegative real axis. With $x_0=\beta/z$, the ratio $a_z^2/b_z$ equals $\log^2 x_0/(x_0-1-\log x_0)$ and is at most $2+\log_+(1/x_0)$. For $x_0\ge1$ use $e^x-1-x\ge x^2/2$ for $x\ge0$. For $x_0=e^{-x}$ with $x\ge0$, the difference $(x+2)(x-1+e^{-x})-x^2=x-2+(x+2)e^{-x}$ is nonnegative by its derivative. Also $b_z(\beta)\gtrsim\min(1,z/\beta)$ by integrating up to the smaller of the two scales when $\beta\le z$ and up to $z$ when $\beta\ge z$. Diagonalizing the fixed low main resolvent window at scales comparable to $s$ and using the two spectral bounds of the main source metric gives
$$
\|k_S\|_2^2\le C(1+d)T_S,\qquad
\|U E_S m(N)\|_2^2\le C T_S,\qquad m(\beta)=\min(1,\sqrt{s/\beta}).
$$
The comparison here only bounds the errors. In $T_S$ itself keep the actual forward resolvent and its exact kernel at the rebased main eigenvalues.

Let $B_{\log}=-\log B_0$ and extend operators on the physical low space by zero when adjacent to $P_L$. The identity $P_LNP_L=sB_0$ implies
$$
\|U_D P_L (1+B_{\log})^{1/2}\|_2
=\|U E_S P_L(1+B_{\log})^{1/2}\|_2\le C\delta\sqrt{T_S},
\qquad \delta^2=e^d r(1+\log(1/r))\to0.
$$
The equality uses $UP_L=0$. For the inequality insert $m(N)m(N)^{-1}$ on $E_S$ and use $E_S m(N)^{-2}\le e^d N/s$. The squared operator norm left after the insertion is bounded by $e^d\|B_0(1+B_{\log})\|$. This gives the estimate even if individual eigenvalues of $B_0$ have arbitrarily large logarithms.

On $E_D$, the two-scale integrals give $k_D=U_DJ+E_f$, with $\|E_f\|_2\le C\|U_D\|_2$ and $E_f=E_f E_D$. The forward quadratic on that part is $\operatorname{Tr}(U_D J U_D^*)+O(\|U_D\|_2^2)$. These follow from the low curve at zero by splitting the integral at $s$, using its relative variation $O(\xi/s)$ below $s$ and decay $O(s/\xi)$ above $s$.

Set
$$
R_N=(-\log N-C_0I)^{-1},\qquad R_0=(-\log D-C_0I)^{-1},\qquad
L^{-1}=R_0+P_L M_L P_L,\qquad
M_L=\frac{\Lambda}{(B_{\log}-C_0I)(B_{\log}+(\Lambda-C_0)I)}.
$$
The last fraction denotes functional calculus on the low space. Both log resolvents have norm $O(1/\ell)$. The resolvent identity and $\|U_D J R_N\|_2\le C\|U_D\|_2$ give
$$
\|U_D J(R_0-R_N)\|_2\le C\ell^{-1}\|U_D\|_2,\qquad
\big|\operatorname{Tr}(U_DJ(R_0-R_N)J U_D^*)\big|
\le C\|U_D\|_2^2 .
$$
For the second estimate use $R_0 J E_D=(I+O_{\mathrm{op}}(\ell^{-1}))R_N J E_D$, which follows from $R_0=R_N+R_0(R_N^{-1}-R_0^{-1})R_N$. There is no dimension factor. For the remaining correction, $J P_L=P_L B_{\log}+(J-J_0)P_L$, $M_L\le C/\ell$, and $B_{\log}^2 M_L\le C(1+B_{\log})$. Thus
$$
\|k_D P_L M_L^{1/2}\|_2
\le C(\delta\sqrt{T_S}+\ell^{-1/2}\|U_D\|_2),\qquad
\|k_D P_L M_L\|_2
\le C(\delta\sqrt{T_S}+\ell^{-1}\|U_D\|_2).
$$
The same latter bound holds with $M_L$ replaced by $(B_{\log}-C_0I)^{-1}$. It follows that $\|k_D L^{-1}\|_2\le C(\|U_D\|_2+\delta\sqrt{T_S})$ and, since $R_N$ commutes with the actual spectral split,
$$
\|k_D L^{-1} E_S\|_2\le C(\ell^{-1}\|U_D\|_2+\delta\sqrt{T_S}).
$$
In this estimate $E_fR_NE_S=0$, and its terms with $R_0-R_N$ and $M_L$ are covered by the bounds above.

The leading deep forward completed quadratic for $R_N$ is exactly the functional calculus of
$$
j-\frac{j^2}{j+\Lambda-C_0}=\frac{j(\Lambda-C_0)}{j+\Lambda-C_0},\qquad j\ge d .
$$
It is bounded below by a fixed multiple of $\min(d,\Lambda)\|U_D\|_2^2$ for small parameters. The correction to the completed term from $E_f$ and $R_0-R_N$ is $O(\|U_D\|_2^2)$. The correction from $M_L$ costs $O(\delta^2 T_S+\ell^{-1}\|U_D\|_2^2)$. Keep $R_D'=c_1\min(d,\Lambda)\|U_D\|_2^2$ for a sufficiently small absolute $c_1>0$. The shallow fitted energy costs $O((1+d)T_S/\ell)=o(T_S)$. The deep-shallow crossing costs at most
$$
C\sqrt{1+d}\sqrt{T_S}\,(\ell^{-1}\|U_D\|_2+\delta\sqrt{T_S})=o(T_S+R_D').
$$
Consequently the entire forward completed quadratic retains $(1-o(1))(T_S+R_D')$. Its fitted centre has norm $o(\sqrt{T_S+R_D'})$, by the deep centre bound and $\|k_S L^{-1}\|_2\le C\sqrt{1+d}\sqrt{T_S}/\ell$.

For the reverse curve all eigenvalues of $N$ are small on its main scale one. Its linear integral is $k_b=V(-\log D)+E_b$, with $\|E_b\|_2\le C\|V\|_2$, and its raw quadratic is $\operatorname{Tr}(V(-\log D)V^*)+O(\|V\|_2^2)$. This is the one-scale integral estimate followed by the bounded log difference. In the physical low coordinates its leading completed coefficient at an eigenvalue $b$ of $B_{\log}$ is
$$
(b+\Lambda)-\frac{(b+\Lambda)^2}{b-C_0}=-\frac{(b+\Lambda)(\Lambda+C_0)}{b-C_0}.
$$
For $b\ge\ell+C_0$ this is bounded below by $-C(1+\Lambda)^2$, so the bound sums in squared Hilbert–Schmidt norm. The error from $E_b$ obeys the same bound since $\|V(-\log D)L^{-1}\|_2\le C(1+\Lambda)\|V\|_2$. Thus the reverse deficit is $o(R_b)$ and its fitted centre is $o(\sqrt{R_b})$.

The shallow forward-reverse raw crossing has size at most $C\sqrt{1+d}\sqrt{T_S}\|V\|_2$, by the same bound on $a_s^2/b_s$ and bounded reverse curve. The shallow fitted crossing is bounded by $C\sqrt{1+d}\sqrt{T_S}(1+\Lambda)\|V\|_2$, which is negligible. In these two estimates when $E_S\neq0$, $s e^{-d}\le\|N\|\le Cr$ implies $d=O(\sqrt{1+\Lambda})$. For a deep eigenvector $e_\beta$ of $N$, let $f_\beta(\xi)$ and $g_\beta(\xi)$ be the two principal curves on that column. The fixed main spectral windows and source metric give
$$
\|f_\beta(\xi)\|\le C\frac{s}{s+\xi}\|Ue_\beta\|,
\qquad
\|g_\beta(\xi)-Ve_\beta\|\le C\min(\xi,1)\|Ve_\beta\|.
$$
The second bound follows by multiplying the high main resolvent identity at zero by the source root, using its fixed condition number. Therefore replacing $g_\beta(\xi)$ by $Ve_\beta$ in the raw crossing costs at most
$$
C\|Ue_\beta\|\|Ve_\beta\|
\int_0^\infty \frac{s}{s+\xi}\frac{\min(\xi,1)}{\beta+\xi}\,d\xi
\le C s(1+\Lambda)\|Ue_\beta\|\|Ve_\beta\|.
$$
On $[0,s]$ the integrand is at most one. On $[s,1]$ it is at most $s/\xi$, and above one it is at most $s/\xi^2$. Summing in the orthonormal actual tail spectral basis by Cauchy–Schwarz gives an error $O(s(1+\Lambda)\|U_D\|_2\|V\|_2)$. The remaining term is exactly $2\operatorname{Re}\operatorname{Tr}(k_D V^*)$. This estimate uses $Ve_\beta$ itself, with the physical low projection in its definition. Its difference with the fitted crossing pairs $k_D$ with $V-k_b L^{-1}=-(\Lambda+C_0)V(B_{\log}-C_0I)^{-1}-E_b L^{-1}$. The deep low-block inverse estimate and the bound on $\|k_D L^{-1}\|_2$ show that the difference is at most
$$
C(1+\Lambda)\|V\|_2(\|U_D\|_2+\delta\sqrt{T_S})=o(T_S+R_D'+R_b).
$$
We used $\|V\|_2^2\le CsR_b$ and $h(1+\Lambda)^m\to0$ for fixed $m$. Complete the full source square using $k=k_S+k_D+k_b$. The exact centre has norm $o(\sqrt{\mathscr E})$, where $\mathscr E$ is the main energy, the retained $T_S+R_D'+R_b$, and the squared centred source energy with weight $L$. Since $L\ge\ell I$, this yields $\mu=o(\mathscr E)$.

For graph restoration use weight one on each shallow column and $1+j$ on each deep column of $J$ with eigenvalue $j$. The principal raw quadratic divided by these weights sums to $O(T_S+R_D'+R_b)$. For the deep part this follows from the scale integrals and $(1+\Lambda)\|V\|_2^2=O(R_b)$. For the shallow part the reverse raw quadratic is $O((1+\Lambda+d)\|V\|_2^2)$ and the forward part is $T_S$. Here $a$ is the rebased main perturbation size. The off-diagonal blocks of the main graph unitary have operator norm $O(th a)$ by §881. They send the incoming $thF$ to the high main scale and the incoming $thG$ to the low main scale. For every actual spectral column this gives opposite-curve bounds
$$
Ct^2a s\|F e_\beta\|\,\frac{1}{1+\xi},
\qquad
Ct^2a\|G e_\beta\|\,\frac{s}{s+\xi}
$$
after the main resolvent and source root. Put $D_z(\beta)=1+\log_+(z/\beta)$. Integrating the scale factor $z/(z+\xi)$ or its square against $d\xi/(\beta+\xi)$ costs at most $C D_z(\beta)$ in either case. With weight $w_\beta=1$ on shallow columns and $1+j$ on deep columns, the squared linear error plus $w_\beta$ times the raw quadratic error is consequently at most
$$
Ct^4a^2\left[
s^2\big(D_1(\beta)^2+w_\beta D_1(\beta)\big)\|Fe_\beta\|^2
+\big(D_s(\beta)^2+w_\beta D_s(\beta)\big)\|Ge_\beta\|^2
\right].
$$
The two-term square inequality covers any alignment between the two error curves. On a deep column $w_\beta=D_s(\beta)\le D_1(\beta)$, and summation in the orthonormal spectral basis gives the weighted Hilbert–Schmidt norms below. For the deep error, its raw quadratic multiplied by the selected weight and its squared linear integral sum to at most
$$
Ct^4a^2\left[s^2\|F(1-\log N)E_D\|_2^2+\|G(1+J)E_D\|_2^2\right]=o(t^2a^2).
$$
The integral depths are $1+j+\Lambda$ and $1+j$, respectively. Replace the two logarithms by their counterparts for $D$, at bounded operator-norm cost. On the physical support of $F$ the logarithm is $\log A_0$, and on the physical support of $G$ the depth is $-\log B_0$. Both weighted norms tend to zero from the bridge factorizations and $\sup_{0<x\le r}\sqrt{x}(1+\log(1/x))\to0$. For the shallow error the integral depths are at most $C(1+\Lambda+d)$ and $C(1+d)$, respectively. Use $\|F\|_2+\|G\|_2=O(\sqrt r)$ and $d=O(\sqrt{1+\Lambda})$ when the subspace is present. The factor $s$ on the first error and $(1+d)\sqrt r\to0$ on the second again give $o(t^2a^2)$. Cauchy–Schwarz with reciprocal depth weights, $\mu=o(\mathscr E)$, and $ta=O(\sqrt{\mathscr E})$ now restore the graph terms. We obtain the lower bound $\Delta\ge(1-Ct^2)\mathcal H+(1-o(1))\mathscr E$.

For the normalized root take the same commuting weight as in §894, equal to $h^{-1}I$ on the entire physical tail and the retained weight on the main baseline. Its conversion to the actual rows has norm at most one on the tail. The relative perturbation is $O(t)$ in Hilbert–Schmidt norm by $N\asymp D$, so this gives the uniform Sylvester remainder by §891. The weighted linear root also tends to zero in Hilbert–Schmidt norm. For the forward part its quotient in each spectral column is bounded by $Ct\|F_\beta\|/\sqrt\beta$ and $\|F N^{-1/2}\|_2$ is uniformly bounded by the relative order and the factorization of $F$. The reverse and main parts are $O(t)$ directly. In a tail spectral column of eigenvalue $\beta$, the weighted forward term is bounded by $Ct\|F_\beta\|/(h+\sqrt\beta)$ on both the main and tail rows. Its shallow square sum is $O(T_S)$ by the preceding lower bound on the real kernel. Its deep square sum is $O(\|U_D\|_2^2)=o(R_D')$. All the forward tail rows in the linear return meet one baseline normalized tail root with operator norm $O(\sqrt r)$, by the relative order $Q^{-1/2}B_TQ^{-1/2}\le C\operatorname{diag}(A_0,B_0)$. The reverse root terms are controlled as in §894, with the same $\sqrt r$ factor for the tail-row return and an $h$ factor for the main-row return. Thus only the main and shallow forward main-row terms remain at leading order. Write $\pi=\langle v_{\rm ret},P_G v_{\rm ret}\rangle$ for the retained low population and let $s_i$ be the eigenvalues of the rebased main reference block. The outer resolvent comparison of §881 is uniform over tail columns and gives
$$
T_S=(1+O(ta))\,t^2\pi\sum_{i,\ \beta\in\mathscr S}|F_{i\beta}|^2 I(\beta,h^2s_i),
$$
where $\mathscr S$ denotes the shallow spectral columns including multiplicities. The reference sandwich of the main source is of order $(h^2+\xi)^{-2}$ before including the bridge factors, and the main graph correction to it has relative size $O(ta)$. The forward main-row half-trace pairing is the Hilbert–Schmidt pairing of the Sylvester coefficients $tF_{i\beta}/(h\sqrt{s_i}+\sqrt\beta)$ with the compression of the same test to the shallow columns and the low retained main row, after the main multiplier from §864. Lemma 864.2 pays its squared energy from $T_S$. More explicitly, write the shallow forward part of the linear return as a map from $\mathscr S$ to the main space,
$$
(P_G|v_{\rm ret}\rangle\otimes\sqrt{c\,\widehat\tau})\,X,
\qquad X_{i\beta}=\frac{tF_{i\beta}}{h\sqrt{s_i}+\sqrt\beta},
$$
up to the relative main errors of §881, with $c=1-r$. The Hermitian adjoint supplies the other block of the return. The half-trace pairing with a single Hermitian contraction $W$ is therefore bounded by
$$
\sqrt{\pi}\|X\|_2\,
\frac{\|(\langle v_{\rm ret}|P_G\otimes\sqrt{c\,\widehat\tau})W_{G\mathscr S}\|_2}{\sqrt{\pi}}
\le \sqrt{(1+o(1))T_S}\,
\sqrt{\operatorname{Tr}((R_v\otimes\widehat\tau) W_{G\mathscr S}W_{\mathscr S G})}.
$$
The first inequality uses one Hilbert–Schmidt pairing over all shallow coordinates, and the last bound uses $c\le1$ and Lemma 864.2. Any orthonormal actual tail spectral basis gives this same contraction block. The main squared dual cost uses $B_*\otimes\widehat\tau$ against $W_{GG}^2$, with $R_v\le B_*$ and $\operatorname{Tr}B_*\le3/2$. The sum is at most $3/2$ since both blocks use one full-space contraction $W$. The baseline and actual-marginal errors use §889 as before. For the bounded $D_P$ cases use the reduction in §891. The same weighted normalized root and source-factor estimates give squared purification distance $O(\Delta)$ to the common actual Petz factor. Its product recovery estimate follows as in Corollary 879.2. $\square$

## 追加锚（本行以下为增补区）

## 897. Coherent tails approaching singular relative order

**Corollary 897.1 (Coefficient six with increasing relative coherence).** In Theorem 896.1 allow the upper bound $\kappa<1$ on the relative coherence to vary, and put $\omega=1+\log(1/(1-\kappa))$. Assume
$$
\omega=o\!\left(\min\{\log(1/r),\log(1/h^2)\}\right),
\qquad
t\sqrt{\frac{\omega}{1-\kappa}}\longrightarrow0 .
$$
Then $\limsup e^2/\Delta\le6$ on positive loss in the same physical chart. Under the common-reference assumptions of Corollary 879.2, the common product return has normalized trace-distance error at most $\sqrt{1-(1-C\Delta_*)_+^{2N}}$ for $N$ copies, with $C$ uniform in $\kappa$. Its two-way deficiency tends to zero when $N\Delta_*\to0$.

*Proof.* Write $s,\Lambda,L,\ell,J,J_0$ as in §896. The upper comparison $N\le2D$ keeps the same uniform logarithmic penalty $L$. The lower comparison $N\ge(1-\kappa)D$ gives $\|J-J_0\|\le C\omega$. Use depth $d=\sqrt{\omega\ell}$ in the spectral split of §896. Then $\omega=o(d)$, $d=o(\ell)$ and $\omega=o(\Lambda)$. The shallow low-space leakage parameter still satisfies $e^d r(1+\log(1/r))\to0$, even after multiplication by any fixed power of $d$ or $\ell$. If the shallow subspace is nonzero, $se^{-d}\le Cr$ gives $\ell\le\Lambda+d+C$ and hence $d=o(\Lambda)$.

In the reference Schur bound the relative bracket has norm $O(t/\sqrt{1-\kappa})=o(1)$. The integrated mixed error costs at most
$$
C\frac{t^2}{1-\kappa}(\mathcal H+\mu).
$$
Indeed $V_{\rm br}^*(M+\xi I)^{-1}V_{\rm br}\le Ct^2D\le Ct^2N/(1-\kappa)$, which bounds the integral of the Schur-remainder form in §894. The global comparison of the source tail with the baseline factor costs the same bound. Proposition 895.1 gives a compressed integral lower bound $c/\omega$. Its discarded part beyond $\xi=1$ is $O(r)=o(1/\omega)$. Thus retain
$$
R_b=\frac{c_b}{\omega}\,t^2\|G\|_2^2 .
$$

The forward raw and linear scalar estimates of §896 are independent of $\kappa$. Its two log inverses still have norm $O(1/\ell)$, and the resolvent identity changes the linear inverse comparison error to $O(\omega\|U_D\|_2/\ell)$ and the quadratic error to $O(\omega(1+\omega/\ell)\|U_D\|_2^2)$. The low-space square correction has cost $O(\delta^2 T_S+\omega^2\|U_D\|_2^2/\ell)$, with the same $\delta$ as in §896 at the new cutoff. Both deep costs are absorbed by $R_D'=c_1\min(d,\Lambda)\|U_D\|_2^2$ since $\omega=o(\min(d,\Lambda))$. The norm of the deep-shallow inverse crossing is bounded by $C(\omega\|U_D\|_2/\ell+\delta\sqrt{T_S})\sqrt{(1+d)T_S}$. When it is present, $d=o(\Lambda)$, so $\min(d,\Lambda)=d$ eventually. This and $\omega=o(\ell)$ make the crossing $o(T_S+R_D')$. The unweighted deep centre remains $O(\|U_D\|_2+\delta\sqrt{T_S})$. Thus the forward completed energy and negligibility of its centre persist.

The reverse replacement by $V(-\log D)$ has linear error $C(1+\omega)\|V\|_2$ and raw quadratic error $C(1+\omega)\|V\|_2^2$. Together with the low physical inverse, these give a deficit at most $C(1+\Lambda)^2\|V\|_2^2=o(R_b)$ and fitted centre $o(\sqrt{R_b})$. Here $\omega=o(\Lambda)$ and $\|V\|_2^2\le Cs\omega R_b$. In the deep forward-reverse crossing the low physical inverse gives $C(\delta\sqrt{T_S}+(\omega/\ell)\|U_D\|_2)$ in place of the corresponding fixed-$\kappa$ estimate in §896. The error from the reverse log replacement couples with $\|k_D L^{-1}\|_2$ and so costs at most $C(1+\omega)\|V\|_2(\|U_D\|_2+\delta\sqrt{T_S})$. All mixed terms are negligible by $h$ times any fixed power of $\Lambda$ tending to zero. The shallow terms use $d=o(\Lambda)$ when present. This proves $\mu=o(\mathscr E)$ for the completed global energy with the new reverse payment.

The graph-restoration estimate retains the same reciprocal depth factors. Replacing logarithms by those of $D$ now costs at most $C\omega(\|F\|_2+\|G\|_2)=O(\omega\sqrt r)=o(1)$ in its bridge moment bounds. The raw reverse quadratic divided by the depth factors is controlled by $C(1+\Lambda)\|V\|_2^2=o(R_b)$. Consequently the proof yields $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$.

For the normalized Sylvester term the shallow forward, deep forward, and main bounds are as in §896. The reverse part has weighted norm $O(\sqrt{\omega R_b})$. Its linear return is suppressed by $h+\sqrt r$, so the reverse return is still $o(\sqrt{\mathscr E})$. The relative perturbation in the square-root expansion is $O(t/\sqrt{1-\kappa})$. It multiplies the weighted linear scale $O(\sqrt{\omega\mathscr E})$ in the nonlinear remainder, which therefore is $o(\sqrt{\mathscr E})$ by the second hypothesis. The quadratic return has the same bound since the weighted linear term is also $O(t/\sqrt{1-\kappa})$ in absolute norm by the relative order and the bridge factorizations. The leading main and shallow energy and their common contraction budget are identical to those in §896. This proves the coefficient-six estimate, including the bounded-$D_P$ case of §891. For the common recovery, use the freedom to choose the row space of a purification. Let $M=\sqrt P Q^{-1/2}\sqrt B$ be the actual Petz factor and let $M_0$ be its baseline factor, block diagonal in the main and tail environment split. The main block $M_{0,G}$ has a fixed singular-value floor after retained normalization. The normalized baseline tail block has norm $O(\sqrt r)$. The reverse linear tail-row, main-column block $D_{TG}$ in $M-M_0$ has norm $O(\sqrt{\omega R_b})$ in Hilbert–Schmidt norm and $O(t)$ in operator norm, by the high-main square-root denominator and the bound on $\|G\|_2$. The rest of $M-M_0$ is $O(\sqrt{\mathscr E})$ in Hilbert–Schmidt norm by the preceding root estimates.

Set $Z=D_{TG}M_{0,G}^{-1}$ and let $S_{\rm row}$ be skew-adjoint with blocks $(S_{\rm row})_{TG}=-Z$, $(S_{\rm row})_{GT}=Z^*$ and zero diagonal blocks. Then $\|S_{\rm row}\|=O(t)$, and $S_{\rm row}M_0$ cancels $D_{TG}$ while adding an opposite block of size at most $C\sqrt{r\omega R_b}=o(\sqrt{\mathscr E})$. Furthermore,
$$
\begin{aligned}
\|(e^{S_{\rm row}}-I-S_{\rm row})M_0\|_2
&\le C\|S_{\rm row}\|\|S_{\rm row}M_0\|_2,\\
\|(e^{S_{\rm row}}-I)(M-M_0)\|_2
&\le C\|S_{\rm row}\|\|M-M_0\|_2.
\end{aligned}
$$
Both bounds are $O(t\sqrt{\omega\mathscr E})=o(\sqrt{\mathscr E})$. Hence the row-rotated factor $e^{S_{\rm row}}M$ lies within $C\sqrt{\mathscr E}$ of $M_0$. It purifies the same ordinary Petz return since the rotation is unitary. The source factor is within $C\sqrt{\mathcal H+\mathscr E}$ of the baseline by the source and marginal estimates of §889. Thus the physical source and actual return admit purifications at squared distance $O(\Delta)$ with uniform constant. The row rotation is a choice of purification for each source. The channel remains the same ordinary Petz return for all labels. Tensoring these purifications proves the stated bound. $\square$

## 追加锚（本行以下为增补区）

## 898. Relative size of the actual bridges

**Corollary 898.1 (Coefficient six under a measured relative bridge bound).** In Corollary 897.1 let $M_0$ be the retained pinching of the reference main block of $B/(1-q)$ and let $\mathcal V$ be the actual main-to-tail bridge of $B/(1-q)$. Replace the second rate condition by
$$
\eta\sqrt{\omega}\longrightarrow0,\qquad
\eta=t+\|M_0^{-1/2}\mathcal V N^{-1/2}\|_2 .
$$
Then both the coefficient-six conclusion and the uniform common finite-copy recovery estimate hold. This condition applies to some physical families for which $t\sqrt{\omega/(1-\kappa)}$ diverges.

*Proof.* The main reference $M$ is relatively comparable to $M_0$ by the main chart, with fixed constants. Hence
$$
\mathcal V^*(M+\xi I)^{-1}\mathcal V
\le C\mathcal V^*M_0^{-1}\mathcal V\le C\eta^2 N
$$
for every $\xi\ge0$. The second inequality uses the operator norm bounded by the Hilbert–Schmidt norm in the definition of $\eta$. The same estimate holds in the graph coordinates by unitary conjugation on the main space. Thus the Schur comparison and its integrated remainder form cost $C\eta^2(\mathcal H+\mu)$ by the same calculation as in §897. The reference still has $N\ge(1-\kappa)D$. Proposition 895.1 and the restriction to $\xi\le1$ supply the same reverse budget $R_b=c_b t^2\|G\|_2^2/\omega$ after that global comparison. The log comparison, actual low-marginal bound, square completion, graph restoration and their vanishing coefficients in §897 use only the first rate condition and the actual bridges. They therefore give the same $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$.

Take the baseline $M_0\oplus N$ for the normalized root. Its relative Hilbert–Schmidt perturbation is $O(\eta)$, because its two off-diagonal blocks have relative norm bounded by $\eta$ and the main relative perturbation is $O(t)$. In the physical retained order the forward bridge lies in the low main rows of $\mathcal V$ and the reverse bridge in the high main rows. Projecting $M_0^{-1/2}\mathcal V N^{-1/2}$ onto the low main rows gives
$$
t\|F N^{-1/2}\|_2\le C\eta
$$
since the low block of $M_0$ is comparable to $h^2 I$ and the bridge there is $thF$. Thus the absolute bound for the weighted forward linear root is $C\eta$, by its column denominator at least $\sqrt\beta$ for each actual tail eigenvalue $\beta$. The absolute bounds for the main and reverse linear roots are $O(t)$ as in §897. The energy-compatible bound for their sum remains $O(\sqrt{\omega\mathscr E})$, including the $O(\sqrt{\omega R_b})$ reverse contribution. The weighted Sylvester remainder and quadratic return are consequently bounded by $C\eta\sqrt{\omega\mathscr E}=o(\sqrt{\mathscr E})$. The linear reverse return gains $h+\sqrt r$ as before. The main and shallow contributions use the same Hermitian contraction and actual trace kernel of §896. This proves the same coefficient-six estimate. The main source and reference baseline factors meet the uniform bounds in §897. Its purification row rotation still has operator norm $O(t)$ and cancels the same reverse block, with error $O(t\sqrt{\omega\mathscr E})=o(\sqrt{\mathscr E})$. The common product return therefore has the same uniform finite-copy bound.

For a strict physical example, take a three-dimensional tail environment, put $A_0=B_0=r I_3/3$, and let $K=\kappa\operatorname{diag}(1,-1,0)$ in its environment basis. The retained coherence trace vanishes. Choose a one-label reference main block $(1-r)\operatorname{diag}(1,h^2)$ and choose both bridge factors to have their input supported on the third environment vector, with fixed nonzero Hilbert–Schmidt norms. On this tail flag the reference is diagonal with entries $r/3,h^2 r/3$. The two relative bridge blocks therefore have sizes comparable to $t$, with constants independent of $\kappa$. The other tail flags have no bridge. Taking $r=h^2=e^{-n^2}$, $\kappa=1-e^{-n}$ and $t=n^{-1}$ gives $\omega=1+n$, $\eta=O(n^{-1})$ and the two rate conditions of this corollary. The original sufficient quantity $t\sqrt{\omega/(1-\kappa)}$ diverges. The relative bridge norm tends to zero, so the complete reference is faithful for large $n$. Its actual retained marginal is $Q=\operatorname{diag}(1,h^2)/(1+h^2)$ since the bridges connect distinct environment labels. As physical source take the product of a fixed faithful retained density from the main chart and an environment density of mass $1-r$ on the main label and mass $r/3$ on each tail label. This gives the exact other retained marginal and has zero source cross block. $\square$

## 追加锚（本行以下为增补区）

## 899. Relative coherence on the reducing space of the bridges

**Theorem 899.1 (Coefficient six with an arbitrarily singular uncoupled tail).** Keep the main, source and bridge hypotheses of Theorem 896.1. In its reference tail write $D=\operatorname{diag}(A_0,h^2B_0)$ and allow the relative contraction $K$ to have norm at most one. The tail must have the actual marginal $rQ$ as before. In particular the full reference may be singular. Assume the original source is supported on that reference and its data-processing loss is finite. Let $E$ be an orthogonal projection on the tail that reduces $N$ and the physical retained projections $P_H,P_L$. Require $F=FE$ and $G=GE$ for the two physical bridge factors. On $E$ assume
$$
(1-\kappa_E)D_E\le N_E\le 2D_E,\qquad \kappa_E<1.
$$
In these inequalities and in inverses on $E$ one can restrict to the support of $D_E$. Put $\omega_E=1+\log(1/(1-\kappa_E))$ and
$$
\eta_E=t+\|M_0^{-1/2}\mathcal V E N_E^{-1/2}\|_2 .
$$
Here $M_0$ and $\mathcal V$ are the actual normalized main pinching and bridge of §898. Assume
$$
\omega_E=o\!\left(\min\{\log(1/r),\log(1/h^2)\}\right),\qquad
\eta_E\sqrt{\omega_E}\longrightarrow0 .
$$
Then $\limsup e^2/\Delta\le6$ on positive loss in the chart. The common finite-copy recovery estimate of Corollary 879.2 holds with constant independent of the inactive spectrum. Both conclusions allow arbitrary relative coherence on $E^\perp$, including norm one.

*Proof.* First take a faithful reference. The projection $E$ reduces $D=P_HNP_H+P_LNP_L$. From the relative contraction representation, $N\le2D$ on the whole tail. This upper comparison gives the lower logarithmic penalty $L$ and the global Gibbs and marginal estimates of §889, with the actual $P,Q$. The proof of §888 subtracts the true retained marginal once, using the full $rQ$. The lower operator comparison on $E$ will only enter the bridge terms.

The full bridge in main graph coordinates vanishes on $E^\perp$. The resolvent of $N$ commutes with $E$. The measured relative bound gives $\mathcal V^*(M+\xi I)^{-1}\mathcal V\le C\eta_E^2N$ on the whole tail, by the comparison with $M_0$ on the main and the zero bridge on $E^\perp$. The global comparison of the source tail with $G_T=\sqrt P Q^{-1/2}\sqrt{B_T}$ and the integrated Schur remainder thus cost $C\eta_E^2(\mathcal H+\mu)$. For the reverse lower bound the main high projection removes the forward bridge. Use $G_T^*G_T\ge c\sqrt N R_h^2\sqrt N$ and keep the physical low rows, as in §894. Because $P_L$ reduces $E$ and $G=GE$, the compressed square-root resolvent of the reverse bridge is exactly the one for $N_E,D_E$. Proposition 895.1 gives the lower bound of order $1/\omega_E$. Dropping $\xi>1$ costs at most $C r\|G\|_2^2$, since $\|N_E\|\le\|N\|\le2r$. The reverse payment retained is $R_b=c_b t^2\|G\|_2^2/\omega_E$.

For the entropy calculation the principal and restored main curves have columns in $E$. Hence their linear integral $k$ satisfies $k=kE$. Also $L$ commutes with $E$ since it is a function of the two blocks of $D$. In the global weighted source square the contribution on $E$ is the exact completion with the inverse of $L_E$. The contribution on $E^\perp$ is the positive penalty $\|x(I-E)L^{1/2}\|_2^2$ with zero fitted centre. In the active completion use §896 with the spectral split of $N_E$, and §897 with $\omega_E$. Its leakage estimate uses
$$
P_L E\,N_E\,E P_L=h^2(B_0)_E
$$
on the active physical low space, whose operator norm is at most $h^2r$. Its logarithmic weight is bounded by the same moment $\sup_{0<b\le r} b(1+\log(1/b))$. The two log inverses and all graph moments involve $N_E,D_E$ only. None of these estimates uses equality of the high and low active masses. The main energy, shallow forward energy, deep surplus and retained reverse budget therefore combine with the entire centred source penalty to give $\mathscr E$, with $\mu=o(\mathscr E)$ and $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$.

For the normalized root the matrix of $B/(1-q)$ is a direct sum of the main and active coupled block, and the inactive reference block $N_{I-E}$. The latter is identical in the baseline and perturbed roots. Thus the Sylvester remainder and its relative size use only the coupled block, with measured $\eta_E$ as in §898. The main and shallow dual uses one full-space Hermitian contraction and the actual active spectral columns. The normalized baseline tail root on the entire tail has norm $O(\sqrt r)$ by $N\le2D$, so the reverse and forward tail-row linear returns have exactly the suppressions used in §897. Its row-space rotation can be defined on the whole purification row space using that baseline tail bound. The entropy and marginal estimates used on the source factor are still those of the global comparison in §889. Thus $e\le(\sqrt6+o(1))\sqrt\Delta$ and the squared purification distance to the actual ordinary Petz return is $O(\Delta)$, including every admissible common label. This calculation works even if $E$ corresponds to different environment subspaces in the two retained blocks, since the source estimates use the full physical partial trace.

For a possibly singular reference let $B_{\mathrm{diag}}$ have the same main reference block, zero bridges, and tail $rQ\otimes I/n$ on a tail environment of dimension $n$. Apply the faithful argument to $B_\varepsilon=(1-\varepsilon)B+\varepsilon B_{\mathrm{diag}}$. The actual marginal stays $Q$. The two tail diagonal blocks are mixed with $rI/n$, so $E$ still reduces both physical blocks and the tail. Their measured comparison on $E$ holds with the same $\kappa_E$, since the added tail has identical $N$ and $D$. The bridge is multiplied by $1-\varepsilon$. Its factorization through the new physical conditionals has Hilbert–Schmidt bounds at most those of the original factors, by the order $A_{0,\varepsilon}\ge(1-\varepsilon)A_0$ and the corresponding order for $B_0$. The support of $N_E$ is the support of $D_E$. It commutes with the two retained projections and hence with the added isotropic conditional tail. The bridge vanishes on the orthogonal complement of this support. Using $N_{E,\varepsilon}\ge(1-\varepsilon)N_E$ on the support and the factor $1-\varepsilon$ on the bridge, the squared measured relative bridge norm decreases by at least a factor $1-\varepsilon$. Thus the constants in the faithful proof are uniform in $\varepsilon$.

At each fixed supported pair, lower semicontinuity of relative entropy and
$$
D(A\Vert B_\varepsilon)\le D(A\Vert B)-\log(1-\varepsilon)
$$
give convergence of the loss. The inequality follows from the log order $B_\varepsilon\ge(1-\varepsilon)B$ on the source support, obtained first with a positive scalar regularization on both matrices. Square-root continuity with the same faithful retained $Q$ gives convergence of the actual Petz return. On positive-loss sequences choose the regularizations small enough that the errors in loss and trace residual are $o(\Delta)$ and $o(\sqrt\Delta)$, respectively. This transfers the coefficient-six bound. For a common reference the loss upper bound is uniform in the labels. For each fixed datum and number of copies let $\varepsilon\downarrow0$ in the uniform product bound, and then take the supremum over labels. This gives the same finite-copy bound for the actual singular reference.

For a physical instance take $A_0=B_0=rI_3/3$ and $K=\operatorname{diag}(1,-1,0)$ on a three-label environment, with both nonzero bridges supported on the third label. The first two tail flags are rank one, and their opposite off-diagonal traces cancel. Choose the one-label main block $(1-r)\operatorname{diag}(1,h^2)$ of $B/(1-q)$, with fixed positive bridge amplitudes $f,b$ after their physical tail weights are factored out. The third flag is diagonal and has $\kappa_E=0$ with relative bridge norm $O(t)$. The full reference is positive with those two inactive kernels for small $t$ by the Schur comparison on the coupled block. It has the exact retained marginal $Q$. Choose the source tail $A_T=G_T^*G_T$ and the source main block $(1-r)P_G$ with $P_G=(P-\operatorname{Tr}_D A_T)/(1-r)$, and set the source cross block to zero. This gives exact retained marginal $P$ and support inclusion in the reference. With positive real forward bridge amplitude the actual Petz return has a nonzero main–tail entry on the active forward bridge pair. In the forward pair, order the main low row before the tail high row and write its physical reference square root as $\left(\begin{smallmatrix}a&z\\z&b'\end{smallmatrix}\right)$ with $a,b',z>0$. The return entry is $z(a P_{LL}/q_L+b'P_{HH}/q_H)>0$. The reference root is block diagonal over the bridge pairs, and in this pair the two rows have distinct environment labels. This gives precisely the two diagonal weights displayed. Thus the loss is positive by equality in data processing. Replacing $K$ on the first two labels by $(1-e^{-n^3})K$ and taking $r=h^2=e^{-n^2}$ and $t=1/n$ gives a faithful version that violates the global logarithmic rate in §897 and satisfies the hypotheses here. $\square$

## 追加锚（本行以下为增补区）

## 900. Bounded relative mixing with an uncoupled tail

**Theorem 900.1 (The coefficient-six bound under tail mixing).** In Theorem 899.1 replace the reducing hypothesis on $N$ by the following condition. The projection $E$ reduces the physical retained projections and $D$, and $F=FE$, $G=GE$. Put
$$
N_{\mathrm p}=ENE+(I-E)N(I-E).
$$
Require $N\ge c N_{\mathrm p}$ for a fixed $c>0$. Use the comparison $(1-\kappa_E)D_E\le ENE\le2D_E$ and its $\omega_E$ as before, but measure the actual bridge by $\eta=t+\|M_0^{-1/2}\mathcal V N^{-1/2}\|_2$ on the reference support. Under the two rate conditions of Theorem 899.1 with this $\eta$, the actual ordinary Petz coefficient is asymptotically at most six. The common finite-copy recovery bound holds with a constant independent of the inactive spectrum. The conclusions include supported singular references.

*Proof.* Start with faithful matrices. All Gibbs, tail and marginal estimates are applied to the actual reference with tail $N$, using $N\le2D$ from positivity. The measured bridge bound with $N$ gives the global Schur comparison as in §898. The reverse payment uses the actual compressed resolvent. To bound it, let $D' = D_E\oplus N_{I-E}$ on the split by $E$. The pinching upper order $N\le2N_{\mathrm p}$ and the assumed lower order imply $\|\log N-\log N_{\mathrm p}\|\le C$. The active order gives $\|\log N_{\mathrm p}-\log D'\|\le C\omega_E$. For a vector $v$ in the active low space, $(D')^{iu}v$ stays in that low space for every real $u$. Thus the Plancherel proof of Lemma 894.1 compares $\Pi_L N^{iu}v$ to a unitary orbit supported in the low space, and gives the same lower squared-integral order $1/\omega_E$ by Proposition 895.1. This argument uses the low-space invariance of the comparison orbit for that input. It applies even when the inactive block of $D'$ has physical retained coherence. After removing $\xi>1$ and comparing against the actual baseline factor as in §899, retain $R_b=c_b t^2\|G\|_2^2/\omega_E$.

Let $R=(N+\xi I)^{-1}$, $R_{\mathrm p}=(N_{\mathrm p}+\xi I)^{-1}$, and $W=N-N_{\mathrm p}$. For a main-side bridge curve $f(\xi)=f(\xi)E$ define its linear term and raw quadratic using $R$ or $R_{\mathrm p}$, writing
$$
k_i(f)=\int_0^\infty f(\xi)R_i\,d\xi,\qquad
T_i(f)=\int_0^\infty\operatorname{Tr}(f(\xi)R_i f(\xi)^*)\,d\xi,
\qquad
Z(f)=\int_0^\infty\|f(\xi)R_{\mathrm p}N_{\mathrm p}^{1/2}\|_2^2\,d\xi .
$$
Use $i=N,\mathrm p$ with $R_N=R$. The relative operator norm of $N_{\mathrm p}^{-1/2} W N_{\mathrm p}^{-1/2}$ is bounded by a constant depending only on the pinching comparison. The resolvent identity gives
$$
\|k_N(f)-k_{\mathrm p}(f)\|_2\le C\sqrt{Z(f)}.
$$
Indeed, pair the integral of $fR_{\mathrm p} W R$ with an arbitrary Hilbert–Schmidt test, insert the relative factor of $W$, and apply Cauchy–Schwarz in $\xi$. The first factor is $Z(f)^{1/2}$. The second is bounded by a constant times the Hilbert–Schmidt norm of the test, since $\int_0^\infty R N_{\mathrm p} R\,d\xi\le C\int_0^\infty R N R\,d\xi=CI$. The second resolvent identity
$$
R=R_{\mathrm p}-R_{\mathrm p}W R_{\mathrm p}+R_{\mathrm p}W R W R_{\mathrm p}
$$
shows that $T_N(f)-T_{\mathrm p}(f)$ is a positive quadratic form in $f$. The linear term vanishes because $R_{\mathrm p}$ preserves $E$ and $EWE=0$. Moreover $W R W\le C N_{\mathrm p}$ by $R\le C R_{\mathrm p}$ and the relative norm of $W$, so
$$
0\le T_N(f)-T_{\mathrm p}(f)\le C Z(f).
$$
In particular its mixed pairings satisfy Cauchy–Schwarz with the same quadratic form.

In the actual main graph coordinates split the principal forward curve by the active spectral projections of $N_{\mathrm p}$ at the cutoff of §897, using $\omega_E$. Write it as $f_S+f_D$ and let $g$ be the principal reverse curve. The low and high zero-resolvent curves are $U,V$ as in §896. Denote the shallow forward raw energy for $N_{\mathrm p}$ by $T_S^{\mathrm p}$ and the deep forward retained energy by $R_D'$. The estimates in §§896–899 apply to these *forms* with $N_{\mathrm p}$, using the physical lower penalty $L$ and the already retained actual reverse payment. Indeed the only tail upper bounds used in the active calculus are those of $D_E,N_E$ and $r$, and the inactive source penalty has zero centre. They give the completed lower bound with forward energies $T_S^{\mathrm p},R_D'$ and reverse energy $R_b$, with negligible centre in unweighted Hilbert–Schmidt norm. Denote by $\mathscr P$ the sum of these energies and the main energy. Restoring the opposite main graph curves for $N_{\mathrm p}$ changes the raw energy by $o(\mathscr P)$ from below and changes the linear integral by $o(\sqrt{\mathscr P})$, by the reciprocal depth estimate of §896. Hence the full pinched linear term $k_{\mathrm p}$ satisfies $\|k_{\mathrm p}L^{-1}\|_2=o(\sqrt{\mathscr P})$, and its completed lower bound retains all those energies.

For the new comparison, on a spectral column of $N_{\mathrm p}$ of eigenvalue $\beta$, the scalar kernel in $Z$ is $\beta/(\beta+\xi)^2$. Integrating the square of the low curve against it costs at most $C\min(1,h^2/\beta)$ times its squared zero-resolvent size. Use its integral one and, if $\beta\ge h^2$, the upper bound $1/\beta$ together with the low-scale square decay. Thus $Z(f_S)\le C T_S^{\mathrm p}$ by the actual shallow kernel and $Z(f_D)\le C\|UE_D\|_2^2=o(R_D')$. The high curve has $Z(g)\le C\|V\|_2^2=o(R_b)$ by its bounded amplitude and $h^2\omega_E\to0$. If $f_{\rm err}$ denotes the graph errors, their amplitudes from §896 and the same kernel of integral one give
$$
Z(f_{\rm err})\le Ct^4a^2(h^4\|F\|_2^2+\|G\|_2^2)=o(\mathscr P).
$$
These bounds sum over an orthonormal spectral basis with dimension-independent constants.

Apply the positive raw difference to $f=f_S+f_D+g+f_{\rm err}$. Cauchy–Schwarz in that quadratic form yields
$$
T_N(f)-T_{\mathrm p}(f)\ge T_N(f_S)-T_{\mathrm p}(f_S)-o(\mathscr P),
\qquad T_N(f_S)\le C T_S^{\mathrm p}.
$$
The same estimates give $\|\delta k\|_2=O(\sqrt{\mathscr P})$ for $\delta k=k_N(f)-k_{\mathrm p}(f)$. Its correction to the fitted energy is bounded in modulus by
$$
2\|\delta k\|_2\|k_{\mathrm p}(f)L^{-1}\|_2+\|\delta k\|_2^2/\ell=o(\mathscr P)
$$
with $\ell$ the global lower bound of $L$. The unweighted actual centre changes by $O(\sqrt{\mathscr P}/\ell)$. Completing the actual source square therefore retains the *actual* shallow forward energy $T_N(f_S)$, the deep and reverse budgets, and the entire centred source penalty. Together with the main energy these give a lower bound $\mathscr E$ with $\mu=o(\mathscr E)$ and $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$.

For the normalized root use the actual tail $N$ and the measured relative Sylvester remainder of §898. Decompose the forward bridge into $F E_S+F E_D$ using the active spectral split of $N_{\mathrm p}$. The deep part has weighted linear root norm bounded by $Ct\|F E_D\|_2/h=O(\|UE_D\|_2)=o(\sqrt{R_D'})$, because each actual square-root denominator is at least a fixed multiple of $h$. For $F E_S$ express the Sylvester coefficients in the full actual tail eigenbasis of $N$. The main sandwich comparison of §881 and Lemma 864.2 pay the resulting forward root from $T_N(f_S)$, with the exact actual kernel. Its half-trace pairing uses the whole main-to-tail block of a single Hermitian contraction $W_{\rm test}$, in that orthonormal tail basis. The main cost uses $W_{\rm test,GG}^2$, and the main compression of $W_{\rm test}^2$ dominates its sum with the tail-block product. Thus the dual budget remains $3/2$. All tail-row linear suppressions and the purification rotation of §897 use the actual global normalized baseline, whose tail block is of order $\sqrt r$ in operator norm. The nonlinear remainder is $o(\sqrt{\mathscr E})$ by the same measured hypothesis as in §898. This proves both conclusions for faithful references.

For a singular reference use the regularization of §899. Its added diagonal tail commutes with $E$, has the same actual marginal, and preserves $N\ge cN_{\mathrm p}$ with $c$ replaced by $\min(c,1)$. The local active comparison is preserved, and the measured bridge size has the same uniform bound as in §899. To see the latter, positivity of the full reference gives $\mathcal V\ker N=0$. Insert a positive scalar regularization on both sides of $N_\varepsilon\ge(1-\varepsilon)N$, take the inverse order, and sandwich by $\mathcal V,\mathcal V^*$. Let the scalar regularization vanish. This gives $\mathcal V N_\varepsilon^{-1}\mathcal V^*\le(1-\varepsilon)^{-1}\mathcal V N^+ \mathcal V^*$, where $N^+$ is the supported inverse. This argument works for any original reference support. Thus loss continuity on each supported pair, continuity of the Petz return, and the uniform one-sided loss comparison again transfer both conclusions.

For a strict example choose $A_0=B_0=rI_3/3$ and, in the environment basis $e_1,e_2,e_3$, use
$$
K=\begin{pmatrix}\kappa&0&\zeta\\0&-\kappa&0\\\zeta&0&0\end{pmatrix},
\qquad \zeta=\tfrac14\sqrt{1-\kappa}.
$$
The projection $E$ consists of both retained directions on $e_3$, supporting both nonzero bridge factors. It reduces $D$ and the physical retained projections. The pinched active block is diagonal, so $\kappa_E=0$. The opposite inactive diagonal coherences give exact trace zero. In the coordinates normalized by $D^{-1/2}$ the inactive pinching has lower bound $(1-\kappa)I$ and the active part is the identity. Hence the norm of the cross block relative to both pinched blocks is at most $\zeta/\sqrt{1-\kappa}=1/4$. In particular $N\ge(3/4)N_{\mathrm p}>0$. Choose the main product block of §898 and fixed nonzero bounded factors $J_f,J_b$ with inputs supported on $e_3$. The physical factors are $F=\sqrt{r/3}\,J_f$ and $G=\sqrt{r/3}\,J_b$ on their respective retained spaces. The resulting reference is faithful for small $t$ by the measured relative bridge bound. It has $\eta=O(t)$ and the exact marginal $Q$. A product source with the same environment masses, as in §898, has exact retained marginal $P$. Its data-processing loss is positive. The isolated second flag of its ordinary Petz return, after division by $r/3$, has determinant $\det(P)(1-\kappa^2)$ by the relative block determinant identity, while the corresponding source determinant is $\det(P)$.

Any projection reducing both $N$ and the physical retained projections and containing the actual two bridge ranges contains both retained directions on $e_1$. Apply $N$ to the two supported directions on $e_3$ and take the opposite retained projections to obtain those on $e_1$. Thus its active relative coherence is at least $\kappa$. Taking $r=h^2=e^{-n^2}$, $\kappa=1-e^{-n^3}$ and $t=n^{-1}$ satisfies the hypotheses of this theorem and violates the logarithmic rate of Theorem 899.1 for every such reducing projection. $\square$

## 追加锚（本行以下为增补区）

## 901. Degenerating comparison with the pinched tail

**Corollary 901.1 (Coefficient six with increasing relative mixing).** In Theorem 900.1 allow the lower comparison $N\ge c N_{\mathrm p}$ to vary with $0<c\le1$. Set $\rho=1/c$, $\Omega=\omega_E+\log\rho$, and let $\eta$ measure the actual bridge as in that theorem. Assume
$$
\omega_E+\rho=o\!\left(\min\{\log(1/r),\log(1/h^2)\}\right),\qquad
\eta\sqrt{\Omega}\longrightarrow0 .
$$
Then both conclusions of Theorem 900.1 hold, including the uniform common finite-copy bound and the extension to supported singular reference states.

*Proof.* Use the notation of §900. The operator log comparison with $D'$ now costs $C\Omega$. The inactive block still matches $N_{\mathrm p}$ there, and the active comparison orbit of a low input stays in the low physical space. Proposition 895.1 and the same orbit proof therefore retain $R_b=c_b t^2\|G\|_2^2/\Omega$ after restricting the integral to $\xi\le1$, since $r\Omega\to0$. The actual Schur upper comparison uses $\eta$ as before.

Write $m_0=\omega_E+\rho$ and use depth $d=\sqrt{m_0\ell}$ in the active spectral split of $N_{\mathrm p}$, with $\ell=\log(1/r)-C_0$ and $\Lambda=\log(1/h^2)$. Then $m_0=o(m)$ for $m=\min(d,\Lambda)$ and $d=o(\ell)$. When the shallow subspace is present, $h^2e^{-d}\le 2r$ implies $d=o(\Lambda)$. Thus the active completion of §897 with the new reverse budget is valid, since the log error on $E$ has size $O(\omega_E)$ and the reverse squared amplitude obeys $\|V\|_2^2\le C h^2\Omega R_b$. In the notation of §900, denote the sum of retained energies before including the mixed shallow increment by $\mathscr P$. The deep energy $R_D'$ is a fixed positive constant times $m\|UE_D\|_2^2$.

The relative norm of $W=N-N_{\mathrm p}$ in the $N_{\mathrm p}$ coordinates is at most one, since it is an off-diagonal part of a positive two-block matrix with normalized diagonal blocks equal to identity. Tracking $R\le \rho R_{\mathrm p}$ in the two comparison proofs of §900 gives
$$
\|\delta k(f)\|_2^2\le C\rho Z(f),\qquad
0\le T_N(f)-T_{\mathrm p}(f)\le C\rho Z(f).
$$
For $q=f_D+g+f_{\rm err}$, the estimates there give
$$
\rho Z(q)\le C\rho\left(\|UE_D\|_2^2+h^2\Omega R_b+t^4a^2 r\right)=o(\mathscr P).
$$
Here $\rho=o(m)$, $h^2\rho\Omega\to0$ and $ta=O(\sqrt{\mathscr P})$. Put $I_S=T_N(f_S)-T_{\mathrm p}(f_S)\ge0$. Cauchy–Schwarz in the positive quadratic comparison gives
$$
T_N(f_S+q)-T_{\mathrm p}(f_S+q)\ge I_S-o(\mathscr P+I_S).
$$
This keeps the actual shallow energy even when $I_S/T_S^{\mathrm p}$ is unbounded.

The unweighted pinched centre has the stronger bound $\sqrt\rho\,\|k_{\mathrm p}L^{-1}\|_2=o(\sqrt{\mathscr P})$. For the deep centre use $C\|UE_D\|_2+C\delta\sqrt{T_S^{\mathrm p}}$ from §897 with $\rho=o(m)$ and $\delta^2=e^d r(1+\log(1/r))$. The shallow centre costs at most $C\sqrt{1+d}\sqrt{T_S^{\mathrm p}}/\ell$, and $\rho(1+d)/\ell^2\to0$. The reverse centre costs $C(1+\Lambda)\sqrt{h^2\Omega R_b}$, and multiplying by $\sqrt\rho$ still gives $o(\sqrt{R_b})$. The graph correction has unweighted linear-integral norm $o(\sqrt{\mathscr P})$ and is then multiplied by $L^{-1}$, of norm at most $1/\ell$. The actual change in the linear integral has norm $O(\sqrt{\rho\mathscr P})$. The fitted-energy change is therefore $o(\mathscr P)$ by the centre bound and $\rho/\ell\to0$. The actual centre still tends to zero relative to $\sqrt{\mathscr P}$. Completing the full source square gives $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$ with the main, deep and reverse energies, actual shallow energy $T_N(f_S)$ and global centred source penalty in $\mathscr E$.

The final root estimates in §900 use the actual shallow energy and relative bridge size. The absolute weighted remainder and quadratic return cost $C\eta\sqrt{\Omega\mathscr E}$ as in §§897–898, and the reverse linear suppression and purification row rotation are valid because $(h+\sqrt r)\sqrt\Omega\to0$ and $t\sqrt\Omega\to0$. No upper comparison of $T_N(f_S)$ to $T_S^{\mathrm p}$ is needed. The single full-space trace contraction yields the same coefficient and the common physical channel yields the same tensorized bound. The supported regularization preserves $c$ and the measured hypotheses, so §900 gives the singular case.

For an example with degenerating comparison for the specified split, in §900 choose $\zeta=(1-c)\sqrt{1-\kappa}$ instead of its fixed quarter fraction. In the $D$-normalized coordinates the inactive $e_1$ retained pair has eigenvalues $1\pm\kappa$, and the cross block to $e_3$ is $\zeta$ times the two-coordinate interchange. Thus the relative cross-block norm is exactly $1-c$ and the optimal lower comparison with $N_{\mathrm p}$ for this $E$ is $c$. Take $r=h^2=e^{-n^2}$, $\kappa=1-e^{-n^3}$, $c=1/n$ and $t=n^{-2}$. The active comparison has $\omega_E=1$, and $\eta=O(t\sqrt n)$ by $N\ge cN_{\mathrm p}$. The main and bridge choices of §900 preserve positivity and the two actual marginals, and the isolated second flag again gives positive loss. Here $\Omega=1+\log n$ and both rate hypotheses hold. $\square$

## 追加锚（本行以下为增补区）

## 902. Logarithmic comparison on a deep bridge sector

**Corollary 902.1 (Deep bridge sectors with a logarithmic mixing cost).** In the setting of Theorem 900.1 allow $0<c\le1$ to vary. Define $\Omega=\omega_E+\log(1/c)$ and let $d_*=\log(h^2/\|ENE\|)$ on the nonzero active support. If that support is zero take $d_*=\infty$. Assume
$$
\Omega=o\!\left(\min\{d_*,\log(1/r),\log(1/h^2)\}\right),
\qquad \eta\sqrt{\Omega}\longrightarrow0
$$
with the actual measured bridge $\eta$ of Theorem 900.1. Then the same asymptotic coefficient six and uniform common finite-copy bound hold, including supported singular references.

*Proof.* For a faithful reference put $s=h^2$, $\Lambda=\log(1/s)$, $\ell=\log(1/r)-C_0$ and use the notation of §900. Apply the same actual Gibbs, source and marginal estimates, the measured Schur upper comparison, and the active low orbit comparison with $D'$. The log difference of $N$ and $D'$ has norm $O(\Omega)$, so the reverse payment is $R_b=c_b t^2\|G\|_2^2/\Omega$ after removing $\xi>1$, since $r\Omega\to0$.

For the pinched entropy calculation every active forward column is deep. Set $m=\min(d_*,\Lambda)$ with the convention for $d_*=\infty$ above. With $\omega_E=o(m)$, the exact deep completion from §§894 and 896–897 retains a forward energy of order $m\|U\|_2^2$. The log comparison on the active space costs $O(\omega_E)$. The reverse completed deficit and forward-reverse fitted crossing are negligible by $\|V\|_2^2\le C s\Omega R_b$. The pinched costs therefore retain a joint budget $\mathscr P$ consisting of the main energy, the deep forward energy, and $R_b$. In particular
$$
\|U\|_2^2\le C\mathscr P/m,\qquad
\|k_{\mathrm p}L^{-1}\|_2\le C\big(\|U\|_2+(1+\Lambda)\|V\|_2\big)+o(\sqrt{\mathscr P})/\ell .
$$
For the second bound complete the principal curves as before and then restore the graph. Its linear-integral error has size $o(\sqrt{\mathscr P})$ by the pinched graph moments of §896.

We use a separate comparison for the actual linear integral. For each main eigenvalue $z>0$ recall
$$
a_z(x)=\int_0^\infty\frac{z}{z+\xi}\frac{d\xi}{x+\xi}.
$$
It is operator monotone decreasing by the resolvent integral. Its scalar derivative satisfies $|x a_z'(x)|\le\int_0^\infty x/(x+\xi)^2\,d\xi=1$. The comparisons $c N_{\mathrm p}\le N\le2N_{\mathrm p}$ therefore imply
$$
\|a_z(N)-a_z(N_{\mathrm p})\|\le \max\{\log(1/c),\log 2\}.
$$
Indeed sandwich the difference by $a_z(2N_{\mathrm p})-a_z(N_{\mathrm p})$ and $a_z(cN_{\mathrm p})-a_z(N_{\mathrm p})$, which can be estimated on the same eigenvalues. Diagonalize the main resolvent windows. Each main curve is a sum of terms $z/(z+\xi)$ times a fixed matrix. The square sum of the norms of these fixed matrices before multiplying by the main source root is the squared norm of the corresponding zero-resolvent amplitude in that main spectral basis. The main source root has fixed upper and lower bounds and the main dimension is fixed. Hence the operator comparison gives
$$
\|k_N-k_{\mathrm p}\|_2
\le C\Omega\big(\|U\|_2+\|V\|_2+t^2 a(s\|F\|_2+\|G\|_2)\big),
$$
where $a$ is the rebased main perturbation size. This applies also to the graph curves, whose scaled amplitudes are those of §896. The square of the parenthesis times $\Omega$ is $o(\mathscr P)$, since $\Omega=o(m)$, $s\Omega^2\to0$, $ta=O(\sqrt{\mathscr P})$ and $\Omega r\to0$. Also $\sqrt{\Omega}\|k_{\mathrm p}L^{-1}\|_2=o(\sqrt{\mathscr P})$ by the centre bound, the reverse factor $s$, and $\Omega=o(\ell)$. Thus the linear change costs $o(\mathscr P)$ in the fitted energy by
$$
2\|k_N-k_{\mathrm p}\|_2\|k_{\mathrm p}L^{-1}\|_2+
\|k_N-k_{\mathrm p}\|_2^2/\ell.
$$
It changes the unweighted centre by $o(\sqrt{\mathscr P})$ as well. The raw quadratic for the full graph curves is greater for $N$ than for the pinching, by the positive difference identity of §900, since every curve is supported on $E$. Completing with the actual centre therefore gives $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$, where $\mathscr E$ includes $\mathscr P$ and the entire centred source penalty. Again $\mu=o(\mathscr E)$.

The actual weighted forward root is $O(t\|F\|_2/h)=O(\|U\|_2)$ using the main low denominator, so its return is negligible against the deep forward energy. The reverse linear return and the row rotation obey the bounds of §901 with $\Omega$. The weighted nonlinear remainder and quadratic return are $O(\eta\sqrt{\Omega\mathscr E})=o(\sqrt{\mathscr E})$. The main half-trace bound of Corollary 864.3 proves the coefficient-six conclusion. The common product recovery uses the same squared purification distance $O(\Delta)$ as in §901. The supported regularization preserves all rate estimates. At each datum its size can be chosen so that $\|EN_\varepsilon E\|$ approaches $\|ENE\|$, with arbitrary small relative error when the original active norm is positive. If the original active norm is zero then the bridges vanish and the regularized norm can be made arbitrarily small. This supplies the deep comparison in the limit and completes the supported case as in §900.

For a strict enlargement at the same split use the family of §901 with $r=e^{-n^3}$, $h^2=e^{-n^2}$, $\kappa=1-e^{-n^4}$, $c=e^{-n}$ and $t=e^{-n}$. Its optimal comparison with the specified pinching is $c$ by the same relative block calculation. The active reference is diagonal with largest eigenvalue $r/3$, so $d_*=n^3-n^2+\log3$. Also $\omega_E=1$, $\Omega=1+n$ and $\eta=O(e^{-n/2})$ by the lower comparison with the pinching. The rates here hold, while $1/c$ exceeds the logarithmic scales in Corollary 901.1. Both nonzero bridges and the exact marginals are retained, and the isolated second flag again gives positive loss. $\square$

## 追加锚（本行以下为增补区）

## 903. Logarithmic comparison on a mixed-depth bridge sector

**Theorem 903.1 (Coefficient six with a logarithmic mixing cost at all active depths).** In the setting of Theorem 900.1 allow the relative lower comparison $N\ge cN_{\mathrm p}$ to vary with $0<c\le1$. Define $\Omega=\omega_E+\log(1/c)$ and use the actual measured bridge $\eta$ of that theorem. Assume
$$
\Omega=o\!\left(\min\{\log(1/r),\log(1/h^2)\}\right),
\qquad \eta\sqrt{\Omega}\longrightarrow0 .
$$
Then the same asymptotic coefficient six and uniform common finite-copy recovery bound hold for arbitrary active spectral depth, including supported singular references.

*Proof.* First take a faithful reference. Use $s=h^2$, $\Lambda=\log(1/s)$, $\ell=\log(1/r)-C_0$ and the notation of §900. The actual global Gibbs estimate and the measured Schur upper bound use the entire physical reference. In the low orbit comparison with $D'=D_E\oplus N_{I-E}$, operator monotonicity gives $\|\log N-\log D'\|\le C\Omega$, from the active comparison and $cN_{\mathrm p}\le N\le2N_{\mathrm p}$. Proposition 895.1 in the orbit proof of §900 gives an integral lower bound of order $1/\Omega$ on active low inputs. Restricting the integral to $\xi\le1$ costs $O(r)$, since $\|N\|\le2r$. Retain $R_b=c_b t^2\|G\|_2^2/\Omega$ in the actual bottom Schur term. Its source-comparison cost is $C\eta^2(\mathcal H+\mu)$ as in §898.

For any bridge curve $f(\xi)=f(\xi)E$, write $R=(N+\xi I)^{-1}$, $R_{\mathrm p}=(N_{\mathrm p}+\xi I)^{-1}$ and define $k_i(f),T_i(f)$ as in §900. The raw difference
$$
B(f)=T_N(f)-T_{\mathrm p}(f)
$$
is a positive quadratic form in such curves, by the second resolvent identity. We first prove a bound for the full linear-integral difference with only a logarithmic cost against the actual raw energy.

Set $R_2=(2N_{\mathrm p}+\xi I)^{-1}$, $A_N=R-R_2$ and $A_{\mathrm p}=R_{\mathrm p}-R_2$. Both $A_i$ are positive. Integrating the resolvent differences gives
$$
\int_0^\infty A_N\,d\xi=\log(2N_{\mathrm p})-\log N\le\log(2/c)I,\qquad
\int_0^\infty A_{\mathrm p}\,d\xi=(\log 2)I .
$$
For a fixed Hilbert–Schmidt test matrix $Y$, apply Cauchy–Schwarz to the two factors $f(\xi) A_i^{1/2}$ and $Y A_i^{1/2}$ inside the integral. Since $A_i\le R_i$, the first squared integral is at most $T_i(f)$. The second is bounded by $\|\int A_i\|\,\|Y\|_2^2$. Taking the supremum over unit Hilbert–Schmidt tests gives
$$
\|k_N(f)-k_{\mathrm p}(f)\|_2
\le \sqrt{\log(2/c)T_N(f)}+\sqrt{(\log 2)T_{\mathrm p}(f)}
\le C\sqrt{\Omega T_N(f)} .
$$
The last step uses $B(f)\ge0$. This estimate controls the error on the whole tail, including columns outside $E$.

In the actual main graph coordinates decompose the full bridge curve as $f_S+f_D+g+f_{\rm err}$ using the spectral split of $N_E$ at depth $d=\sqrt{\Omega\ell}$ for the forward principal curve. The other terms are the reverse principal and graph error curves of §900. Put $m=\min(d,\Lambda)$. Then $\Omega=o(m)$ and $d=o(\ell)$. When shallow columns are present, $se^{-d}\le2r$ gives $d=o(\Lambda)$. On the pinched side use the completed estimates of §§896–897 and 899, with active log error $O(\omega_E)$ and reverse amplitude $\|V\|_2^2\le Cs\Omega R_b$. Thus the completed form retains the shallow pinched raw energy $T_S^{\mathrm p}=T_{\mathrm p}(f_S)$, the deep energy $R_D'$ comparable to $m\|UE_D\|_2^2$, and the actual reverse payment $R_b$. Let $\mathscr P$ be their sum together with the main energy. The pinched graph corrections have the same bounds as in §900. In particular the full pinched centre satisfies
$$
\sqrt{\Omega}\,\|k_{\mathrm p}L^{-1}\|_2=o(\sqrt{\mathscr P}) .
$$
For the deep centre multiply its bound $C(\|UE_D\|_2+\delta\sqrt{T_S^{\mathrm p}})$ from §896 by $\sqrt\Omega$, using $\Omega=o(m)$ and $\delta^2=e^d r(1+\log(1/r))$. For the shallow centre use $\Omega(1+d)/\ell^2\to0$. The reverse bound is $C(1+\Lambda)\sqrt{s\Omega R_b}$ before multiplication. The graph linear error is $o(\sqrt{\mathscr P})$ before the factor $1/\ell$. All these estimates are uniform in the tail.

Write $q=f_D+g+f_{\rm err}$. Diagonalize the fixed main spectral windows as in §902. Each curve in $q$ is a sum of terms $z/(z+\xi)$ times a fixed matrix with columns in $E$. The sum of their squared norms is at most a constant times
$$
H_q^2=\|UE_D\|_2^2+\|V\|_2^2+t^4a^2(s^2\|F\|_2^2+\|G\|_2^2),
$$
where $a$ is the rebased main size. This follows before applying the main source root from orthogonality of the main spectral projections, and after applying it from its fixed upper and lower bounds. Since the main dimension is fixed, the squared sum inequality introduces only a fixed factor. The identity
$$
0\le\int_0^\infty E(R-R_{\mathrm p})E\,d\xi
=E(\log N_{\mathrm p}-\log N)E\le\log(1/c)E
$$
controls $B(q)$ by $C\Omega H_q^2$, using the scalar profiles bounded by one and positivity of the integrand on $E$. The operator-monotone integral comparison of §902 also gives $\|k_N(q)-k_{\mathrm p}(q)\|_2\le C\Omega H_q$. Here $\Omega H_q^2=o(\mathscr P)$ by $m\gg\Omega$, $s\Omega^2\to0$, $ta=O(\sqrt{\mathscr P})$ and the bounds on the physical bridge factors.

Put $I_S=B(f_S)\ge0$. The quadratic Cauchy–Schwarz inequality for $B$ now gives $B(f_S+q)\ge I_S-o(\mathscr P+I_S)$. The linear change $\delta k$ on the full curve satisfies
$$
\|\delta k\|_2\le C\sqrt{\Omega(\mathscr P+I_S)}
$$
from the actual-energy bound for $f_S$ and the logarithmic comparison for $q$. Consequently its contribution to the fitted energy is $o(\mathscr P+I_S)$, using
$$
2\|\delta k\|_2\|k_{\mathrm p}L^{-1}\|_2+\|\delta k\|_2^2/\ell
$$
and $\Omega=o(\ell)$. The actual centre differs from the pinched centre by $\delta kL^{-1}$, whose unweighted Hilbert–Schmidt norm is at most $C\sqrt{\Omega(\mathscr P+I_S)}/\ell=o(\sqrt{\mathscr P+I_S})$. Completing the actual source square retains the deep and reverse energies and the full actual shallow energy $T_N(f_S)=T_S^{\mathrm p}+I_S$. Including the main and entire centred source energies yields $\mathscr E$ with $\mu=o(\mathscr E)$ and $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$.

Use the actual $N$ in the root and evaluate the shallow forward bridge selected by $N_{\mathrm p}$ in the full actual tail eigenbasis. As in §900 its exact Sylvester kernel is paid by $T_N(f_S)$ and its half-trace contribution uses the same full-space contraction as the main term. The resulting squared half-trace budget is at most $3/2$. The deep root is negligible since $m\to\infty$. The weighted nonlinear remainder and quadratic return cost $C\eta\sqrt{\Omega\mathscr E}=o(\sqrt{\mathscr E})$. The reverse linear suppression and purification row rotation of §901 depend on $(h+\sqrt r)\sqrt\Omega\to0$ and $t\sqrt\Omega\to0$ as before. They give the same squared purification distance $O(\Delta)$ to the common actual return. The bounded-$D_P$ argument is unchanged. The singular regularization of §900 preserves the local comparison, the lower comparison with the pinching, the measured bridge bound, and both exact marginals. At each fixed supported input the true loss converges by lower semicontinuity and $\Delta_\varepsilon\le\Delta-\log(1-\varepsilon)$. The retained reference $Q$ is fixed and faithful, so square-root continuity gives convergence of the actual Petz return in trace norm. For a common reference the same one-sided loss bound holds uniformly in the labels. Passing to the limit for each fixed copy count and label and taking their supremum yields the stated recovery bound.

For a strict example at the specified split use four tail labels. Put $A_0=B_0=\operatorname{diag}(a,a,a,b)$ with $a=(r-b)/3$. Use the first three labels of the contraction in §901 and zero on the fourth, so $\zeta=(1-c)\sqrt{1-\kappa}$. Let $E$ contain both retained components of labels three and four. The pinched active block is diagonal, so $\omega_E=1$. Its supported forward factor $J_f$ has fixed nonzero entries on both labels three and four, and the reverse factor $J_b$ has a fixed nonzero entry on label three. The physical bridge factors include the square roots of the corresponding conditional masses. To check the optimal comparison, whiten both $N$ and $N_{\mathrm p}$ by $D^{-1/2}$. In the order of the two retained coordinates on label three followed by those on label one, the pinched diagonal blocks are $I_2$ and $S_\kappa=\left(\begin{smallmatrix}1&\kappa\\\kappa&1\end{smallmatrix}\right)$. The omitted cross block is $\zeta X$ with $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. The whitened relative comparison has eigenvalues $1\pm \sigma_j(\zeta X S_\kappa^{-1/2})$ on this pair of labels. Its smallest eigenvalue is $1-\zeta/\sqrt{1-\kappa}=c$. The other labels have relative comparison one. Take
$$
r=s=e^{-n^2},\qquad b=e^{-n^3},\qquad
\kappa=1-e^{-n^3},\qquad c=e^{-n},\qquad t=e^{-n}.
$$
Then $\Omega=1+n=o(n^2)$ and $\eta=O(t/\sqrt c)=O(e^{-n/2})$. The forward component on label three is shallow and the one on label four is deep. The lower comparison and measured bridge bound ensure faithful positivity. The opposite diagonal coherences on labels one and two cancel, and the bridges have zero retained partial trace. With the main product mass and source of §900 the two marginals are exact, and the isolated second flag gives strictly positive loss by the same determinant calculation. At this $E$, $1/c$ exceeds the logarithmic scales of §901 and the active norm is of order $s$, so the all-deep hypothesis of §902 also fails. $\square$

## 追加锚（本行以下为增补区）

## 904. Logarithmic distortion of the actual tail and its pinching

**Theorem 904.1 (Coefficient six under an intrinsic logarithmic comparison).** In Theorem 903.1 replace the two lower relative-order conditions by equality of the supports of $N$ and $N_{\mathrm p}$, and equality of the supports of $N_E$ and $D_E$. Define on the respective common supports
$$
b=\|\log N-\log N_{\mathrm p}\|,\qquad b_E=\|\log N_E-\log D_E\|,\qquad\Omega=1+b+b_E .
$$
Keep the two rate conditions of §903 with this $\Omega$ and the measured actual bridge $\eta$. Then the same asymptotic coefficient six and uniform common finite-copy recovery hold, including supported singular references. There are faithful physical mixed-depth families with both bridges nonzero and $b,b_E$ bounded where the logarithmic costs of both optimal lower relative comparisons exceed the scales in the rates.

*Proof.* First assume faithfulness. The pinching upper bound $N\le2N_{\mathrm p}$ always holds, and all actual Gibbs, marginal and measured Schur estimates of §903 continue to apply. The low input orbit comparison there costs $C\Omega$ since $D'$ agrees with $N_{\mathrm p}$ off the active block and $\|\log N_{\mathrm p}-\log D'\|=b_E$. Thus the actual reverse payment is $R_b=c_b t^2\|G\|_2^2/\Omega$ as before.

Use the positive resolvent differences $A_N,A_{\mathrm p}$ from §903. The bounds needed there now read
$$
0\le\int A_N=\log 2\,I+\log N_{\mathrm p}-\log N\le(\log 2+b)I,\qquad
\int A_{\mathrm p}=(\log 2)I .
$$
They give the same actual-energy bound for the shallow linear change. The full raw difference on active curves remains positive, with
$$
0\le\int_0^\infty E(R-R_{\mathrm p})E\,d\xi\le bE .
$$
For the linear comparison on the other curves use the same positive differences. For each $z>0$ the scalar profile $z/(z+\xi)$ lies between zero and one. It follows that
$$
-(\log 2)I\le a_z(N)-a_z(N_{\mathrm p})\le(\log 2+b)I .
$$
This gives the bound $C\Omega H_q$ for their integrated linear change, with the notation of §903. In the pinched completion the log comparison on the active block is exactly $b_E$. Its low leakage estimate uses $P_LN_EP_L=s(B_0)_E$ and its graph moments reduce to those of the physical factors through the active log comparison. The unused source columns retain their positive penalty. The reverse amplitude is paid by $R_b$ with $\Omega$. The root bounds use the actual measured bridge size and the actual shallow energy. Thus the estimates of §903 hold with the new $\Omega$.

For a supported singular reference use the faithful mixing of §900. The added positive diagonal tail $J_*$ commutes with $E$, so pinching commutes with the mixing. We verify the only new limiting estimate,
$$
\log\big((1-\varepsilon)N+\varepsilon J_*\big)
-\log\big((1-\varepsilon)N_{\mathrm p}+\varepsilon J_*\big)
\ \longrightarrow\
(\log N_S-\log (N_{\mathrm p})_S)\oplus0
$$
on $S\oplus S^\perp$, where $S$ is the common support. At fixed data, for either $H=N$ or $N_{\mathrm p}$ the low spectral subspace of $(1-\varepsilon)H+\varepsilon J_*$ has projection within $O(\varepsilon)$ of that on $S^\perp$. This follows by the resolvent identity on a circle about zero of radius smaller than the positive spectral floor of $H_S$. The corresponding near-identity unitary identification in the two-block decomposition differs from identity by $O(\varepsilon)$. Under this identification the small block is $\varepsilon(J_*)_{S^\perp}+O(\varepsilon^2)$ and the large block tends in norm to $H_S$. To see the small-block estimate, the low spectral graph over $S^\perp$ has norm $O(\varepsilon)$, so both its two insertions into $H$ and its first-order insertions into $\varepsilon J_*$ cost $O(\varepsilon^2)$. Its logarithm therefore equals $(\log\varepsilon)I+\log(J_*)_{S^\perp}+O(\varepsilon)$. Conjugating back costs at most $O(\varepsilon(1+|\log\varepsilon|))$ in norm. Subtracting the two expansions gives the asserted convergence.

Apply the same convergence on $E$ to $N_E,D_E$, with the diagonal active part of $J_*$. Their common support gives convergence of the active log cost as well. For each datum choose the mixing small enough that the two log costs increase by at most an arbitrarily small absolute amount. The actual bridge and marginal bounds pass as in §900 since positivity forces the bridge to annihilate the original kernel of $N$. The uniform one-sided loss bound and continuity of the actual Petz factor then transfer both conclusions, with fixed-label limits and the label supremum taken as in §899.

We construct the strict physical family. First consider the dimension-$n$ positive diagonal matrix $A=\operatorname{diag}(4^{-j})_{j=0}^{n-1}$ and the positive vector $w$ with $w_j=\sqrt{4^{-j}p_j}$, where $p_j=2^{-j}/\sum_{i=0}^{n-1}2^{-i}$. Put $c=2^{-n}$ and $\kappa=1-c$. The positive block pair $\begin{pmatrix}A&\kappa ww^*\\\kappa ww^*&A\end{pmatrix}$ has optimal relative lower comparison $c$ to $A\oplus A$, since $A^{-1/2}w$ is a unit vector. Yet its logarithm differs from $\log(A\oplus A)$ by a uniformly bounded operator. Indeed a fixed Hadamard unitary diagonalizes it into $A+\kappa ww^*$ and $A-\kappa ww^*$. The plus block lies between $A$ and $2A$. For the minus block the resolvent rank-one identity gives
$$
\log A-\log(A-\kappa ww^*)=
\int_0^\infty \frac{\kappa R_A w w^* R_A}{1-\kappa w^*R_A w}\,d\xi,
\qquad R_A=(A+\xi I)^{-1}.
$$
Writing $a_j=4^{-j}$, the denominator equals $c+\kappa\sum_j p_j\xi/(a_j+\xi)$. On $[a_{k+1},a_k]$ it is at least a constant times $p_k$. After multiplying the vector $R_A w$ by $\sqrt{a_k/p_k}$, its $j$th entry is bounded by $C2^{-|j-k|/2}$. For $j\le k$ use the denominator $a_j$, and for $j\ge k$ use $\xi\ge a_k/4$. On $[0,a_{n-1}]$ the same estimate holds with $k=n-1$ from $c\asymp p_{n-1}$. Thus each of these intervals contributes entries bounded by $C2^{-(|i-k|+|j-k|)/2}$. Summing first in $j$ and then $k$ bounds the absolute row sums uniformly. For $\xi\ge1$ the denominator is at least one half and the integrand entries are bounded by $C\xi^{-2}|w_i w_j|$, whose integrated row sums are uniformly bounded. This proves the dimension-independent log bound. Overall scalar multiplication does not change the log difference.

Embed two copies of the pair on physical high spaces $\mathcal X,\mathcal X'$ and physical low spaces $\mathcal Y,\mathcal Y'$, all from orthogonal environment spaces of dimension $n$. Add a further tail label $e_*$ and set $r=s=e^{-\sqrt n}$. On $\mathcal Y,\mathcal Y'$ take the conditional $B_0=\alpha A$ on each space with $\alpha=r/(8\operatorname{Tr} A)$. On $\mathcal X,\mathcal X'$ take the conditional $A_0=s\alpha A$ on each space. In the other retained block on each space use scalar diagonal fillers of trace $r/8$. Assign the remaining positive mass of each conditional to $e_*$. The relative contraction is
$$
K=\kappa\big(|u_{\mathcal Y}\rangle\langle u_{\mathcal X}|
+|u_{\mathcal Y'}\rangle\langle u_{\mathcal X'}|\big),\qquad u=A^{-1/2}w.
$$
Both off-diagonal pairs have zero environmental trace. Let $E$ contain both physical retained directions on $\mathcal X,\mathcal X',\mathcal Y'$ and $e_*$. One rank-one pair crosses $E$, the other is internal to it. Each is the displayed positive block pair scaled by $s\alpha$. Consequently both $b$ and $b_E$ are bounded, while the optimal relative comparison of each of the two pairs in the theorem equals $c$.

The active high columns on $\mathcal X$ have eigenvalues at most $sr/8$, whereas the high column on $e_*$ has mass comparable to $r=s$. Choose the normalized forward factor with nonzero components on the first $\mathcal X$ column and on $e_*$, and the reverse factor on $e_*$. Use the main product block of §898 and take $t=c=2^{-n}$. The relative lower comparison to the physical block diagonal gives $\eta=O(t/\sqrt c)$, so the full reference is faithful for large $n$. The zero coherence trace and the distinct main and tail labels give its exact marginal $Q$. A fixed faithful retained source $P$ in the chart tensored with a positive environment density diagonal in the chosen labels, with main mass $1-r$, gives its exact marginal $P$. Its main-to-tail cross block is zero. For the latter, the reverse bridge is an isolated two-coordinate reference block on the main high and tail low $e_*$ coordinates, with positive off-diagonal amplitude. Its ordinary Petz return has a nonzero cross entry on this pair by the calculation of §899, whereas the source cross entry vanishes. Here $\Omega=O(1)$ and $\eta\sqrt\Omega\to0$. But the relative-order logarithmic costs for the chosen split are both $n\log2$, which exceed the scales $\log(1/r)=\log(1/s)=\sqrt n$. $\square$

**Proposition 904.2 (Sharp dimension order of the comparison gap).** Let $N$ be positive and let $N_{\mathrm p}$ be its two-block pinching, with the same support of rank $d>0$. If $c$ is the best lower relative comparison and $b=\|\log N-\log N_{\mathrm p}\|$ on the support, then
$$
-\log(c(2-c))\le \operatorname{Tr}(\log N_{\mathrm p}-\log N)\le db .
$$
The linear dimension order of the exponent is attained with bounded $b$ by a rank-one cross block.

*Proof.* The common support reduces the two pinching projections. Whiten on the support by $N_{\mathrm p}^{-1/2}$, so that the diagonal blocks are identities and the cross block is an operator $T$. Each singular value $\sigma_j$ of $T$ gives a pair $1\pm\sigma_j$ of eigenvalues, with identity eigenvalues on any remaining directions. Thus $c=1-\|T\|$ and
$$
\operatorname{Tr}(\log N_{\mathrm p}-\log N)
=-\log\det(N_{\mathrm p}^{-1/2}N N_{\mathrm p}^{-1/2})
=-\sum_j\log(1-\sigma_j^2).
$$
Every summand is nonnegative and the largest is $-\log(c(2-c))$. The trace upper bound follows from the operator norm. The rank-one $2n$-coordinate spine above has $-\log c=n\log2$ and uniformly bounded $b$, giving the claimed dimension order. $\square$

## 追加锚（本行以下为增补区）

## 905. Unequal tail supports with a positive completion on the kernel

**Theorem 905.1 (Coefficient six for supported bridges crossing a singular split).** Keep the physical chart, actual marginals, supported source, finite loss and measured actual bridge of Theorem 900.1. Work on the support of the physical retained pinching $D=\operatorname{diag}(A_0,sB_0)$ with $s=h^2$. Let $S=\operatorname{supp}N$. Allow $\operatorname{supp}N\subsetneq\operatorname{supp}N_{\mathrm p}$. Suppose there is a positive matrix $H$ supported on $S^\perp$ such that $\widehat N=N+H$ is faithful on the support of $D$ and $H\le C D$ for a uniform $C$. Write $\widehat N_{\mathrm p}$ for its pinching by $E$ and $\widehat D=\operatorname{diag}(\widehat A_0,s\widehat B_0)$ for the physical retained pinching of $\widehat N_{\mathrm p}$. Set
$$
b=\|\log\widehat N-\log\widehat N_{\mathrm p}\|,\qquad
b_E=\|\log(E\widehat N E)-\log\widehat D_E\|,\qquad \Omega=1+b+b_E .
$$
The active logarithms are on the active part of the support of $D$. Use these costs in place of the two lower order comparisons of Theorem 900.1. Under the two rate conditions of Theorem 903.1 with this $\Omega$ and the actual measured bridge $\eta$, both the asymptotic coefficient six and the common finite-copy recovery bound hold for the original reference. The constants can be chosen uniformly over completions with the same upper bound $C$.

*Proof.* The support of $D$ reduces $E$ and the retained projections. All matrices in the calculation are restricted to it on the tail. The two pinchings commute because $E$ reduces the retained projections. The original $D$ reduces $E$, so two applications of positivity of pinching give $D\le\widehat D\le(1+C)D$. In particular $\widehat L$ below commutes with $E$. Hence both completed conditional norms and traces are $O(r)$. The original source cross block and the actual reference bridge annihilate $S^\perp$. For the source this follows from reference support inclusion, since every tail vector in $S^\perp$ is in the kernel of the full reference. For the reference bridge it follows from positivity of that reference. In particular the principal forward and reverse curves and the main graph correction curves all annihilate $S^\perp$ before the spectral splitting.

Use the Gibbs energy, source tail comparison and measured relative Schur bound for the original reference as in §§889 and 898. In particular the baseline tail factor in the lower Schur contribution is the original $G_T$. Its low-row lower bound involves only $\Pi_L\sqrt N(N+\xi I)^{-1}G^*$, exactly the same matrix as $\Pi_L\sqrt{\widehat N}(\widehat N+\xi I)^{-1}G^*$ for $\xi>0$, because $G^*$ takes values in $S$. The comparison generator on the completed space is the logarithm of $\widehat D_E\oplus(\widehat N)_{I-E}$. Its orbit on an active physical low input stays in the low space. Its log distance to $\widehat N$ is at most $b+b_E$. Proposition 895.1 and the tail integral above $\xi=1$, which costs $O(r)\|G\|_2^2$, give $R_b=c_b t^2\|G\|_2^2/\Omega$ in the original Schur estimate.

For the top Schur quadratic and the linear term apply the identity
$$
f(\xi)(N+\xi I)^{-1}=f(\xi)(\widehat N+\xi I)^{-1}
$$
to the full curve before splitting it. The original source weight $L$ can be decreased to $\widehat L=\operatorname{diag}(-\log\widehat A_0,-\log\widehat B_0)-C_0I$ by operator log monotonicity. Its floor is $\ell=\log(1/r)-O(1)$. The proof of §903 with the log costs of §904 now applies to these forms on the completed space. Specifically, $\widehat N\le2\widehat N_{\mathrm p}$ gives the positive resolvent differences with integrated bounds $\log 2+b$ and $\log 2$, and the raw difference is positive on every curve with columns in $E$. Split the forward curve using the spectrum of $E\widehat NE$ as in §903. The physical low projection on $E$ compresses this operator to $s(\widehat B_0)_E$. The graph moment estimates still follow from the original factorizations because $A_0\le\widehat A_0$ and $B_0\le\widehat B_0$. For example, $F\widehat A_0^{-1/2}$ has bounded Hilbert–Schmidt norm by contraction of $A_0^{1/2}\widehat A_0^{-1/2}$, and the argument for $G$ is identical. The pinched completion, followed by the positive raw difference and linear-centre bounds of §903, retains the shallow raw energy for $\widehat N$, the deep surplus, $R_b$, the main energy and the centred source energy with $\widehat L$. Thus $\mu=o(\mathscr E)$ and $\Delta\ge(1-o(1))(\mathcal H+\mathscr E)$, with $\mathcal H$ from the actual tail. The individual split terms are allowed to have columns in the kernel of $N$.

Here is a faithful limiting justification for the singular Schur calculation. Mix the physical reference with a bridge-free reference with the same main block and a strictly positive retained-diagonal tail filler $J_*$ on the support of $D$. Choose each filler conditional to have trace $r$, using the normalized identity on the corresponding conditional support. The physical retained marginal remains $Q$, the physical tail becomes $N_\varepsilon=(1-\varepsilon)N+\varepsilon J_*$, and the bridge is multiplied by $1-\varepsilon$. The measured Schur bound is uniform by $N_\varepsilon\ge(1-\varepsilon)N$ and support of the bridge. For fixed data the small spectral projection of $N_\varepsilon$ differs from the projection onto $S^\perp$ by $O(\varepsilon)$ and its eigenvalues are comparable to $\varepsilon$. Each original uncut curve is a sum of bounded main spectral profiles times fixed matrices annihilating $S^\perp$. Its linear integral on the small spectral block is therefore $O(\varepsilon(1+|\log\varepsilon|))$, using the scalar integrated profile against $(\lambda+\xi)^{-1}$. The corresponding raw quadratic is $O(\varepsilon^2(1+|\log\varepsilon|))$. On the large spectral block the two terms converge by continuity to the integrals on $S$, hence to the completed integrals displayed above. In the reverse term the analogous small-block Hilbert–Schmidt norm in $L^2(d\xi)$ is $O(\varepsilon)$, using $\int_0^\infty\lambda(\lambda+\xi)^{-2}\,d\xi=1$. On the large block the reverse integral converges on $[0,1]$ by the fixed spectral floor there. The original physical logarithmic source penalty converges after this mixing and bounds $\widehat L$ from below.

For the Gibbs term, in the decomposition by $S$, $\log B_{T,\varepsilon}$ has a bounded large block tending to $\log (B_T)_S$, a small block equal to $\log\varepsilon$ times the identity plus a bounded block, and an off-diagonal block of size $O(\varepsilon(1+|\log\varepsilon|))$, as in §904. Adding the bounded fixed matrix $\log P-\log Q$ gives bounded off-diagonal blocks. The spectral gap of order $|\log\varepsilon|$ between the blocks makes the projection onto the upper spectral block converge to $S$. Under its near-identity graph identification, the upper block tends to $(\log B_T)_S+P_S(\log P-\log Q)P_S$ on $S$. This follows from the graph norm $O(|\log\varepsilon|^{-1})$: two insertions into the lower diagonal block and one into an off-diagonal block each give $O(|\log\varepsilon|^{-1})$. Exponentiation kills the lower block and gives the Gibbs limit on $S$. The entropy term involving $\log Z_\varepsilon$ converges by support of the Schur source remainder on $S$. Positivity and the one-sided entropy estimate of §899 give loss convergence. All these passages are at fixed data, after using uniform constants in the faithful bounds.

For the root, add the same $H$ to the normalized actual reference and to its main-pinched baseline. Both matrices are block diagonal with the identical $H$ on $S^\perp$ because the whole bridge vanishes there. Their square-root difference is exactly the original square-root difference. The linear Sylvester solution also agrees, by the same block decomposition. Thus the weighted §898 perturbation bounds use the measured actual $\eta$, and the split forward solution may be calculated with $\widehat N$. The actual baseline tail root has normalized operator norm $O(\sqrt r)$ and is used in every physical linear and quadratic return. The same shallow Sylvester kernel is paid by the completed shallow raw term. Evaluate the split shallow factor in the entire spectral basis of $\widehat N$, with the whole tail block $W_{GT}$ of the same test contraction. The squared dual budget is at most $\operatorname{Tr}[(R_v\otimes\widehat\tau)W_{GT}W_{TG}]$. Adding the main budget gives at most $3/2$ since $R_v\le B_*$ and $W_{GG}^2+W_{GT}W_{TG}\le I$ on the main space. The deep part and the weighted nonlinear remainder have the same vanishing bounds, using $\Omega=o(\min(\ell,\Lambda))$ and $\eta\sqrt{\Omega}\to0$. The finite-copy argument uses the actual root and the actual source factor, with the same reverse row rotation. The label-independent constants pass to the actual reference for each fixed label and copy count, after which one takes the label supremum. This proves both conclusions. $\square$

**Proposition 905.2 (A physical split whose separate curves reach the kernel).** There is a family in Theorem 905.1 with positive loss, nonzero forward and reverse bridges, and bounded $b,b_E$ in which $\operatorname{supp}N$ is properly contained in $\operatorname{supp}N_{\mathrm p}$. Both the original pinched split and the completed pinched split put nonzero parts of the supported forward curve into $\ker N$. Using the original resolvent on either separated piece gives infinite raw energy.

*Proof.* Let $r=s=e^{-n^2}$, $a=r/8$, $b_0=sr/8$, $\theta=1/2$, and $t=r$. On three coordinates $x_1,x_2,y$ of three distinct environment labels, the first two physical high and the third physical low, place the block
$$
N_*=\begin{pmatrix}
a&\theta\sqrt{a b_0}&\theta\sqrt{a b_0}\\
\theta\sqrt{a b_0}&b_0&b_0\\
\theta\sqrt{a b_0}&b_0&b_0
\end{pmatrix}.
$$
Its kernel is spanned by $k=(x_2-y)/\sqrt2$. Use a fourth tail label. In each physical retained block distribute the remaining conditional mass equally among its other coordinates, so the total conditional traces are $r$ and $r$. All fillers are positive. Give $E$ both physical directions of the first, second and fourth labels and exclude both directions of the third. It reduces the two physical diagonals. In the block above the pinching removes the couplings to $y$ and has full rank, whereas the corresponding block of $N$ has rank two. All high-to-low coherences have zero environmental trace.

Choose $H=b_0|k\rangle\langle k|$. Whitening the displayed block by $\operatorname{diag}(a,b_0,b_0)$ gives a fixed positive semidefinite matrix with kernel along $(0,1,-1)$. The whitened completion adds the projection onto that kernel, giving a fixed faithful matrix. The whitened $D$ and $\widehat D$ also have fixed positive lower and upper spectral bounds. Consequently $H\le C D$ and $\widehat N,\widehat N_{\mathrm p},\widehat D$ are comparable to $D$ with fixed constants. The log costs are bounded by log monotonicity, including for $E\widehat N E$ versus $\widehat D_E$.

Take the one-label main product reference as in §899. The forward factor is a fixed positive multiple of $\sqrt a\,x_1^*$, and the reverse factor a fixed positive multiple of the square root of the low conditional mass on the isolated fourth label times its coordinate functional. These satisfy the physical factorization bounds. The measured forward norm is $O(t)$ because on the support of $N_*$ the restriction to $x_1,(x_2+y)/\sqrt2$ is comparable to $\operatorname{diag}(a,b_0)$. The reverse measured norm is $O(t)$ by the isolated diagonal low mass and the factor $h$ in the bridge. Hence the joined reference is positive by the measured Schur bound and has exact retained marginal $Q$. For the source use the actual baseline tail $G_T^*G_T$, the corrected faithful main retained marginal of §899, and zero cross block. Its support is included in the reference and its retained marginal is exactly $P$. On the isolated reverse pair the actual Petz return has a strictly positive cross entry by the two-by-two root calculation of §899, so loss is positive by equality in data processing.

On the active $x_1,x_2$ block the original pinched matrix has diagonal $(a,b_0)$, and the completed one $(a,3b_0/2)$. Both have off-diagonal $\theta\sqrt{a b_0}$. They each have eigenvalues of orders $a$ and $b_0$ on opposite sides of the §903 cutoff $s e^{-d}$ for large $n$. Since the off-diagonal is nonzero, each of the two orthogonal spectral projections of $x_1$ has a nonzero $x_2$ component. The component along $k$ is therefore nonzero on each piece, while the sum annihilates $k$. The original resolvent has eigenvalue $1/\xi$ there, and the forward profile tends to a nonzero value as $\xi\downarrow0$. Thus the raw integral of either separated piece against the original resolvent diverges. $\square$

## 追加锚（本行以下为增补区）

## 906. Logarithmic cost of an admissible kernel completion

**Proposition 906.1 (The shorted operator gives a criterion up to absolute factors).** Use the setting of §905 and write $K=\ker N$, working on the support of $D$. Assume $K\ne0$ and $N_{\rm p}=D$. Define $Q_K=(P_KD^{-1}P_K|_K)^{-1}$ and let $\Gamma$ be the maximum of
$$
\big\|\log N_S-P_S\log D\,P_S\big\|,\qquad
\|P_S\log D\,P_K\|,\qquad
\big\|P_K\log D\,P_K-\log Q_K\big\|.
$$
For any fixed $C>0$, the infimum of the global cost $b(H)$ in §905 over positive definite completions on $K$ with $H\le CD$ satisfies
$$
\Gamma-\log(1+C)-\log_+ C\ \le\ \inf_H b(H)\
\le\ 2\Gamma+\log_+(1/C)+\log(1+C).
$$
Here $\log_+x=\max(0,\log x)$. There is also a split-independent lower estimate whenever $E$ reduces $D$ and the retained projections and $(I-E)N(I-E)=D_{I-E}$. In this case $b(H)+b_E(H)$ is at least $\|P_K\log D\,P_K-\log Q_K\|-\log C$ for every allowed $H$.

*Proof.* The Schur complement of $D_{SS}$ shows that $H\le CD$ is equivalent to $H|_K\le C Q_K$. Operator concavity of $\log$ applied to the compression of $D^{-1}$ gives $\log Q_K\le P_K\log D\,P_K$. Also $D\le(N+H)_{\rm p}\le(1+C)D$ under $N_{\rm p}=D$, so replacing the pinched logarithm by $\log D$ costs at most $\log(1+C)$. In $S\oplus K$, the logarithm of $N+H$ is $\log N_S\oplus\log H|_K$. The first two terms in $\Gamma$ are block compressions of its difference from $\log D$. For the third, the lower right block of $\log D-\log(N+H)$ is at least $P_K\log D\,P_K-\log Q_K-(\log C)I$. This proves the lower estimate. With $H|_K=\min(C,1)Q_K$, the block diagonal difference has norm at most $\Gamma+\log_+(1/C)$, and the off-diagonal block matrix has norm at most $\Gamma$. This proves the upper estimate.

For the last claim, the inactive pinched block of $N+H$ is at least $D_{I-E}$. On the active block its logarithm is at least $\log\widehat D_E-b_E I$, where $\widehat D_E\ge D_E$. Hence $\log(N+H)_{\rm p}\ge\log D-b_E I$. The definition of $b$ and compression to $K$ imply $\log H|_K\ge P_K\log D\,P_K-(b+b_E)I$. Combine this with $\log H|_K\le\log Q_K+(\log C)I$ and the positivity just proved. $\square$

**Theorem 906.2 (The same relative degeneration permits bounded or divergent log costs).** There are two families in the physical chart of §905, with an actual singular reference, exact retained source and reference marginals, positive finite loss, and nonzero bridges in both directions. In both families the least eigenvalue $\beta$ of $Q_K$ relative to $D_{KK}$ is of order $2^{-n}$. The first admits a completion with bounded $b+b_E$ and has the coefficient-six and common finite-copy bounds of §905. The second has only four coordinates in its coupled singular tail block. For every fixed $C>0$, every admissible $H\le CD$ and every $E$ reducing $D$ and the retained projections and containing the two bridge inputs, the combined cost $b+b_E$ is bounded below by $\frac12 n\log 2-O_C(1)$. The families can be chosen with $\log(1/r)=\log(1/s)=\sqrt n$.

*Proof.* Start with a positive diagonal $A=\operatorname{diag}(a_j)$ and a vector $w_j=\sqrt{a_jp_j}$ for a strictly positive probability vector $p$. Use the physical coupled pair with diagonal blocks $A,A$ and off-diagonal $ww^*$. Its retained pinching is $D=A\oplus A$ on the pair. The Hadamard rotation gives the blocks $A+ww^*,A_-=A-ww^*$. Put $U=\sum_j p_j/a_j$, $V=\sum_j p_j/a_j^2$ and $v=A^{-1}w/\sqrt U$. The kernel in the minus block is the unit line $v$. Its compressions of $D$ and the shorted operator are $1/U$ and $q=U/V$, respectively, so $\beta=U^2/V$. For every $y\perp v$ the equality $A_-A^{-1}y=y$ gives $\langle y,A_-^+ y\rangle=\langle y,A^{-1}y\rangle$ by projecting $A^{-1}y$ onto the support of $A_-$. Here $A_-^+$ denotes the supported inverse extended by zero.

There is a uniform comparison of $L=A_-+qvv^*$ with $M=A_-+\beta ww^*$. In the decomposition by $v^\perp$ and $v$, whitening $M$ by $L$ gives diagonal blocks $I+uu^*$ and $1$, and off-diagonal $u$. Indeed $w^*v=1/\sqrt U$ gives the lower diagonal exactly. With $w_\perp=w-v/\sqrt U$, the preceding inverse identity gives $w_\perp^* A_-^+ w_\perp=V/U^2-1$. Thus $\|u\|^2=1-\beta$. The whitened form is the Gram matrix of a triangular map with both its norm and its inverse norm at most $2$. Consequently $\|\log L-\log M\|\le\log 4$ by log monotonicity.

For the first family take $a_j=4^{-j}$ and $p_j$ proportional to $2^{-j}$ for $0\le j<n$. Then $U\asymp2^n$, $V\asymp 8^n$ and $\beta\asymp2^{-n}$. The logarithm estimate of §904 for $A-(1-c)ww^*$ applies to $M$ with $c=2^{-n}$ at an additional bounded cost, since $A_-+\beta ww^*$ and $A_-+2^{-n}ww^*$ are relatively comparable with fixed constants. Hence $\|\log L-\log A\|=O(1)$. The plus block is between $A$ and $2A$. In the physical coordinates use the maximal completion $Q_K$ and an $E$ separating the pair. Its global log cost is bounded by this comparison and $D\le(N+H)_{\rm p}\le2D$. The active log cost is zero since the active block is physically diagonal by retained sectors.

For the second family take $A=\operatorname{diag}(1,\epsilon)$, $v=(1,1)/\sqrt2$, $w=Av/\sqrt{v^*Av}$, with $\epsilon=2^{-n}$. Here $\beta=4\epsilon/(1+\epsilon)^2$ and $q=2\epsilon/(1+\epsilon)$. For the unit physical kernel vector $(v,-v)/\sqrt2$ the last term of $\Gamma$ is exactly $\tfrac12\log\epsilon-\log(2\epsilon/(1+\epsilon))$. Proposition 906.1 then gives the stated lower bound for every split whose inactive compression is physically diagonal.

We detail the common physical embedding. Use two disjoint tail environment sets $X,Y$ of the size of $A$ and a single remaining label $e_*$. The displayed pair acts on high coordinates of $X$ and low coordinates of $Y$, scaled by $s\alpha$, where $\alpha=r/(8\operatorname{Tr}A)$. In the high conditional put $s\alpha A$ on $X$ and a scalar diagonal of total mass $r/8$ on $Y$. In the low conditional put $\alpha A$ on $Y$ and a scalar diagonal of total mass $r/8$ on $X$. Put the remaining positive conditional masses on $e_*$. Each conditional has trace $r$, and the off-diagonal retained block has zero environmental trace by disjoint labels. These scale choices preserve the shorted eigenvalue ratio and the logarithmic comparisons of the coupled pair. An initial $E$ contains both retained directions on $X$ and $e_*$ and excludes $Y$, giving $N_{\rm p}=D$.

In the forward factor on high $X$ take $\sqrt{s\alpha}\,f^*$, where $f=e_0-(v_0/v_1)e_1$ in the first family and $f=\sqrt\epsilon(e_0-e_1)$ in the second. Thus $f\perp v$ and $\|A^{-1/2}f\|=O(1)$ in both. The supported inverse identity above and $A+ww^*\ge A$ show that the squared supported inverse norm on each forward row, divided by its physical factor, is uniformly bounded. Include the square root of the high mass on $e_*$ in the forward factor and that of the low conditional mass on $e_*$ in the reverse factor. Both are supported by construction. The measured $\eta$ is $O(t)$ with the one-label main product reference of §899, so its Schur complement is positive on the support for sufficiently small $t$. Distinct main and tail labels make the bridge trace vanish, giving the exact retained reference $Q$. Use tail source $G_T^*G_T$ for the actual baseline factor and main source $P-\operatorname{Tr}_{\mathrm{env}}(G_T^*G_T)$ for a fixed faithful retained $P$ from the chart. The source has exact marginal, positive main block for small $r$, support inclusion and zero main to tail cross block. The isolated reverse root block on the high main and low $e_*$ coordinates gives a nonzero cross entry in the Petz return by §899, so equality in data processing is impossible. Take $r=s=e^{-\sqrt n}$ and $t=r$. This gives the rate conditions of §905 in the bounded-cost branch.

In the second family both high coordinates of $X$ occur in the forward row and have distinct diagonal eigenvalues in their physical sector, separated from the padded masses for large $n$. Every admissible $E$ therefore contains both, by reducing $D$ and the retained sectors. The only coherent tail pair connects high $X$ to low $Y$, so the inactive compression is physically diagonal for every such $E$. The last estimate in Proposition 906.1 applies regardless of how the low coordinates are assigned. $\square$

**Corollary 906.3 (Uniform finite-copy recovery along the divergent-cost family).** The divergent-cost family of Theorem 906.2, with its specified bridge amplitudes, has $\limsup e^2/\Delta\le6$ for every label in any prescribed finite set of faithful retained labels in the chart. The same ordinary Petz reverse channel for these labels gives the finite-copy bound of §879.2.

*Proof.* Remove the high $X$ component of the forward bridge, calling the reference $\bar B$. Both star bridges remain nonzero. The star is a reducing active sector of the tail with zero log cost, so §899 gives both bounds for $\bar B$ and the prescribed retained labels. The source of each label is independent of this removal. On the isolated reverse pair write the square root of its reference block as $\left(\begin{smallmatrix}a&z\\z&b'\end{smallmatrix}\right)$. The two-by-two formula $\sqrt M=(M+\sqrt{\det M}\,I)/\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}$ gives $a\gtrsim1$ and $z\gtrsim t\sqrt{sr}$. The original source cross entry is zero, so the return entry from §899 gives $\bar e_j\gtrsim t\sqrt{sr}$, uniformly over the prescribed labels. Here a Hermitian test on the two off-diagonal coordinates bounds the trace norm below by twice the magnitude of the entry. By the coefficient bound for $\bar B$, $\bar\Delta_j\gtrsim t^2sr=r^4$.

Let $T$ be the four-coordinate coupled singular tail block and let $U$ consist of the main low and star high coordinates. Adding back the prescribed forward row changes only the reference on $U\oplus T$, and pinching across this cut sends $B$ to $\bar B$. The source on this summand has zero $U$-to-$T$ block. Its main-to-tail block is zero, and its star-to-$T$ block is zero because both the tail reference root and the retained weight $\smash{Q^{-1/2}P_jQ^{-1/2}}$ preserve the star label in the tail. For the log trace difference one may therefore compress the source to $U\oplus T$ and use operator concavity of $\log$ under the pinching. Equivalently, on the common reference support use $U\oplus\operatorname{supp}(N|_T)$, which reduces the pinching. This yields $\operatorname{Tr} A_j(\log\bar B-\log B)\ge0$. All data have the same retained reference $Q$, hence $\Delta_j\ge\bar\Delta_j$.

The trace norm of the reference difference is twice the norm of its added row, of order $t s\sqrt{r\epsilon}$ since the bad-branch $f$ has norm $\sqrt{2\epsilon}$. Powers–Størmer gives $\|\sqrt B-\sqrt{\bar B}\|_2^2\le\|B-\bar B\|_1$. Thus the squared Hilbert–Schmidt distance of the actual normalized Petz factors $\sqrt{P_j}Q^{-1/2}\sqrt B$ and $\sqrt{P_j}Q^{-1/2}\sqrt{\bar B}$ is $O(t\sqrt{r\epsilon})=o(r^4)$, using $q_L=s/(1+s)$ and $\epsilon=2^{-n}$. Both factors have norm one. Their Gram states differ in trace norm by at most twice the factor distance. The error is $o(\sqrt{\bar\Delta_j})$, so the coefficient-six bound transfers from $\bar B$ using $\bar\Delta_j\le\Delta_j$. The Hilbert–Schmidt triangle inequality also transfers the $O(\Delta_j)$ squared purification bound of §899 to the same actual common $B$. Tensorizing overlaps gives reverse deficiency at most $\sqrt{1-(1-C_1\Delta_*)_+^{2m}}$ for $m$ copies and $\Delta_*=\max_j\Delta_j$, while the forward channel is the exact partial trace. The same bound controls the excess optimal binary Helstrom risk at every prior by applying the common reverse channel before the optimal full-state measurement. $\square$

## 追加锚（本行以下为增补区）
