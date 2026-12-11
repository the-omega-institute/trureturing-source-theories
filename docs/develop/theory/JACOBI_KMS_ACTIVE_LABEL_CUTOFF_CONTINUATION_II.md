# Jacobi KMS active-label cutoff — Continuation II

This append-only successor continues [Continuation I, §§91–104](JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md), whose 4,962 lines leave insufficient capacity for this proof. Existing numbering, manuscript bytes and source attribution are retained. The atomizer is `generic-v1`; corrections and further results belong after the terminal append anchor. These are ordinary mathematical proofs and finite supporting checks. Lean/kernel coverage and frozen acceptance remain outstanding.

## 105. Three original labels strictly improve the optimized pair converse

This section continues §104 at immutable Theory revision `013b719c03379627d4afb6152c666f40ed6ed67f`. It publishes the [original author proof](../../../replay/jacobi-105/proof.txt), with its [independent audit](../../../replay/jacobi-105/audit.txt) and [minor numerical correction](../../../replay/jacobi-105/correction.txt). It improves a converse within the original physical continuum; the sharp unrestricted coefficient and matching achievability remain open. The existing formalization track is [request #1126](https://github.com/the-omega-institute/trureturing-requests/issues/1126).

### 105.1. Literal physical family and fixed-parameter limits

Retain [preceding-volume Proposition 2.1](JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md) and every smallness, positive-bond inverse-chart and faithful-collar hypothesis of (104.1)–(104.3). At inverse temperature one, $H_0$ is the connected zero-onsite Jacobi half-line, with hopping $t_{\rm ref}>0$ except $0<s_{\rm ref}<t_{\rm ref}$ on $(4,5)$. The retained inclusion $E$ starts at physical site $2$, and $O$ observes physical sites $1,2$. The fixed reference and actual ordinary Petz map are

$$
\begin{gathered}
D_0=f_0(H_0),\quad B_0=E^*D_0E,\quad A_0=g_0(D_0)E g_0(B_0)^{-1},\\
C_W=f_0(H_0+W),\quad R_W=D_0+A_0(E^*C_WE-B_0)A_0^*,\quad
\mathcal F(W)=(O^*C_WO,O^*R_WO),\\
f_0(x)=(1+e^x)^{-1},\qquad g_0(x)=\sqrt{x(1-x)}.
\end{gathered}\tag{105.1}
$$

All preparations use this one fixed $\mathcal F^{-1}$, with four onsite and first-two-bond coordinates, on a compact faithful interior subchart. In the fixed $(H,L)$ orbital order put

$$
\begin{gathered}
V=p(1-p),\quad \delta=1-2p>0,\quad \theta=\log\frac p{1-p},\quad
\xi=-2\theta,\quad \rho=\operatorname{diag}(V,(1-p)^2,p^2,V),\\
I_1(t)=\log(1-p+pe^t)-pt,\quad I_2(t)=\log(1+2V(\cosh t-1)),\\
I_1(a)=I_2(b)=I>0,\quad 0<a<\xi,\quad u=(\xi-a)/2,\quad v=\xi/2,\quad d=v-u>0.
\end{gathered}\tag{105.2}
$$

Fix finite $D>0$ and sufficiently large finite $C>2$ before $m\to\infty$. Write $\Lambda=\{1,2\}\times[C,C+D]$, $s_1(c)=c$, $s_2(c)=c-1$. Assume $h_m\to0$, $\sqrt m\,h_m^2\to\infty$, and set $M_m=mh_m^2$. Either sign of $h_m$ is allowed. For each original label use the unique nearby **exact** roots

$$
\begin{gathered}
I_1(t_1)+\delta(\xi-t_1)\sin^2(ch_m)=I,\qquad
I_2(t_2)+\delta\xi\sin^2((c-1)h_m)=I,\\
q_1(t)=(1-p,(1+e^{-\theta-t})^{-1}),\quad
q_2(t)=((1+e^{\theta-t})^{-1},(1+e^{-\theta-t})^{-1}),\\
L_{j,c,m}=\operatorname{Rot}(-s_j(c)h_m)\operatorname{diag}q_j(t_j)
\operatorname{Rot}(-s_j(c)h_m)^{\mathsf T},\\
W_{j,c,m}=\mathcal F^{-1}(\operatorname{diag}(1-p,p),L_{j,c,m}),\quad
\tau_{j,c,m}=\operatorname{Dens}(L_{j,c,m}),\\
\operatorname{Dens}(L)=\det(I-L)\oplus[L-\det(L)I_2]\oplus\det L.
\end{gathered}\tag{105.3}
$$

The common uncut null is $\rho$ and every full-density center is exactly $D(\rho\Vert\tau_{j,c,m})=I$. The first branch has middle half-gap $u+O_{C,D}(h_m^2)$; the second has exactly $v$. All four Fock sectors and positive preparation bonds remain present. Arbitrarily large finite $C$ is compatible with the fixed chart because its angles still tend to zero. This does not assert a physical realization of arbitrary numerical $u,v$ outside the inherited chart.

Choose one physical cut $N_m$ for the reference and every preparation, delete $(N_m,N_m+1)$, and recompute (105.1) with that cut reference and its retained compression. Denote the actual cut states by $\widehat\rho_{\lambda,m},\widehat\tau_{\lambda,m}$. The inherited uniform bounds are

$$
e^{-K B_m}\tau_{\lambda,m}\preceq\widehat\tau_{\lambda,m}\preceq e^{K B_m}\tau_{\lambda,m},\qquad
\sup_\lambda D_{\rm tr}(\widehat\rho_{\lambda,m}^{\otimes m},\rho^{\otimes m})
\le K\sqrt m B_m=o(1),\quad B_m=o(m^{-1/2}).\tag{105.4}
$$

One sufficient choice is $N_m-4-(\log m)/(2\kappa)\to\infty$ for the contour rate $B_m\le C_0e^{-\kappa(N_m-4)}$. Cut nulls need not coincide. Define $H_m^\varepsilon(C,D)$ exactly as in §104: the largest $R$ attainable by a physical effect $0\preceq T\preceq I$ with every separate cost $\operatorname{Tr}\widehat\tau_{\lambda,m}^{\otimes m}T\le e^{-R}$ and worst cut-null rejection at most $\varepsilon$. One original label is chosen for the entire tensor row.

### 105.2. A finite tree with exact original budgets

For $X,Y>0$ let $X\#_tY=X^{1/2}(X^{-1/2}YX^{-1/2})^tX^{1/2}$. Choose fixed $w\in(0,1)$ and put

$$
\begin{gathered}
\beta=\frac w{2-w},\qquad r=\frac{1-w}{2-w},\\
A_m=\tau_{1,C+D,m},\quad B_m^{\rm lab}=\tau_{2,C,m},\quad E_m^{\rm lab}=\tau_{2,C+D,m},\\
S_{0,m}=A_m\#_wE_m^{\rm lab},\qquad
S_{n+1,m}=(S_{n,m}\#_{1/2}A_m)\#_\beta B_m^{\rm lab}.
\end{gathered}\tag{105.5}
$$

Here $B_m$ without the superscript still denotes the cutoff error in (105.4). The iteration depth $n$ is finite and fixed independently of $m$ and of the physical cut position $N_m$.

**Lemma 105.1 (Three whole-row costs).** For every integer $n\ge0$, every row and every integer $\ell\ge1$,

$$
S_{n,m}^{\otimes\ell}\preceq(1-w)A_m^{\otimes\ell}
+w(1-r^n)(B_m^{\rm lab})^{\otimes\ell}+wr^n(E_m^{\rm lab})^{\otimes\ell}.\tag{105.6}
$$

*Proof.* The mean respects direct sums and tensor powers, is monotone, and satisfies $X\#_tY\preceq(1-t)X+tY$. Apply this arithmetic bound at every node directly on the $\ell$-copy carrier. One cycle multiplies the previous leaf coefficients by $r=(1-\beta)/2$ and adds $(r,\beta,0)$. Starting from $(1-w,0,w)$, the identities $r(1-w)+r=1-w$ and $rw+\beta=w$ give (105.6). Its right side consists of whole powers of the three true preparations. Tracing against any positive effect transfers their separate equal budgets to $S_{n,m}^{\otimes m}$ without a prefactor or any commutation assumption. The synthetic mean is not normalized or asserted to be a physical return. $\square$

If $E_m^{\rm lab}=B_m^{\rm lab}$ then every cycle equals $A_m\#_wB_m^{\rm lab}$ exactly. Indeed, with $G_t=A\#_tB$,

$$
G_s\#_qG_t=G_{(1-q)s+qt},\qquad (1-\beta)w/2+\beta=w.\tag{105.7}
$$

Congruence reduction to powers of $A^{-1/2}BA^{-1/2}$ proves the geodesic identity even for noncommuting $A,B$.

### 105.3. Angular attenuation and the exact sign threshold

Put $H=u+wd$, $J=u+wd/2$ and

$$
z=\frac{\sinh(wd)}{\sinh d}\frac{\sinh v}{\sinh H},\qquad
\chi=\frac{\sinh(wd/2)}{\sinh(wd)}
\frac{\sinh((1-w)d)}{\sinh((1-w/2)d)},\qquad
e_n=wv r^n-Hz\chi^n.\tag{105.8}
$$

**Lemma 105.2 (Strict attenuation and eventual gain).** For every $0<u<v$ and $0<w<1$, $0<\chi<r<1$ and $Hz>wv$. The influence of the third label's axis on $S_{n,m}$ to first order in $h_m$ is $z\chi^n$. Writing $\mathcal A=Hz/(wv)>1$ and $\kappa_{\rm loop}=\log(r/\chi)>0$, one has exactly

$$
e_n=wv r^n[1-\exp(\log\mathcal A-n\kappa_{\rm loop})],\qquad
e_n>0\ \Longleftrightarrow\ n>\frac{\log\mathcal A}{\kappa_{\rm loop}}.\tag{105.9}
$$

Equality and the opposite strict inequality hold at and below the real threshold respectively. The minimal strictly positive integer depth is its floor plus one.

*Proof.* On determinant-one middle matrices, (104.8) gives the first-order output axis for gaps $x,y$ and axes $s,q$ as $(1-z_0)s+z_0q$, where

$$
z_0=\frac{\sinh(t(y-x))}{\sinh(y-x)}\frac{\sinh y}{\sinh((1-t)x+ty)}.
$$

The base gaps in one cycle are $H\to J\to H$. The two retained-axis factors have product $\chi$; the intermediate $\sinh H/\sinh J$ cancels its inverse. The initial third-label response is $z$. Strict convexity of $\sinh$ and $\sinh0=0$ make the first factor of $\chi$ strictly smaller than $1/2$ and the second strictly smaller than $(1-w)/(1-w/2)$. Their product is less than $r$. For $f(x)=x\coth x$ and $\mathcal R=\sinh u\sinh v/\sinh d$, the identity from (104.4) gives

$$
Hz-wv=\mathcal R[(1-w)f(u)+wf(v)-f(H)]>0,
$$

since $f''(x)=2\operatorname{csch}^2x(x\coth x-1)>0$. Factoring $e_n$ proves every sign assertion. $\square$

There is no depth uniform over near-coincident gaps. For fixed $u>0,w\in(0,1)$ and $d\downarrow0$, $\log(\chi/r)=-wd^2/6+O(d^4)$ and $\log\mathcal A=(1-w)(\coth u-1/u)d+O(d^2)$, so the threshold is $6(1-w)(\coth u-1/u)/(wd)+O(1)$. After becoming positive, $e_n/(wv r^n)\to1$ while $e_n\to0$; optimal depth is not evaluated.

### 105.4. Exact full-density coefficient

For positive gaps $x,y$ and weight $t$, use $P_{x,y;t},Q_{x,y;t}$ from (104.4), with their analytic signed-gap continuation for $y<x$. Explicitly let $d_0=y-x$, $H_0=(1-t)x+ty$ and

$$
\begin{gathered}
a_0=\frac{\sinh((1-t)d_0)}{\sinh d_0},\quad b_0=\frac{\sinh(td_0)}{\sinh d_0},\\
a'_0=\frac{(1-t)\cosh((1-t)d_0)-a_0\cosh d_0}{\sinh d_0},\quad
b'_0=\frac{t\cosh(td_0)-b_0\cosh d_0}{\sinh d_0},\\
\mathcal R_0=\frac{\sinh x\sinh y}{\sinh d_0},\quad
z_0=\frac{b_0\sinh y}{\sinh H_0},\quad
T_0=-\frac{2\mathcal R_0(a'_0\cosh x+b'_0\cosh y)}{\sinh H_0},\\
P_{x,y;t}=4(H_0z_0-ty),\qquad Q_{x,y;t}=2ty-2H_0z_0^2-T_0.
\end{gathered}\tag{105.10}
$$

At $x=y$ the removable values are $z_0=t$, $P=0$ and $Q=2t(1-t)(x-\sinh x\cosh x)$. Represent a leaf by $(x,s,K)=(\text{half-gap},\text{axis},0)$, and define

$$
(x,s,K)\operatorname{JOIN}_t(y,q,L)
=\big((1-t)x+ty,(1-z_0)s+z_0q,
(1-t)K+tL+P_{x,y;t}s(s-q)+Q_{x,y;t}(s-q)^2\big).\tag{105.11}
$$

Start with $(u,C+D,0),(v,C-1,0),(v,C+D-1,0)$ and perform the joins in (105.5). Call the final third coordinate $K_n(C,D;w)$.

**Proposition 105.3 (Full Fock expansion and affine displacement).** For the exact family (105.3),

$$
I-D(\rho\Vert S_{n,m})=\delta K_n(C,D;w)h_m^2+O_{C,D,n,w}(h_m^4),\qquad
K_n(C,D;w)=C[(D+1)P_w+4De_n]+b_n(D;w),\tag{105.12}
$$

where $P_w=P_{u,v;w}$ and $b_n$ is the recurrence (105.11) with the polynomial offsets $(D,-1,D-1)$, equivalently its value at $C=0$.

*Proof.* Let $\alpha=(1-w,w(1-r^n),wr^n)$. Direct-sum compatibility makes the vacuum and double-sector logarithms the exact weighted scalar logs. The identity $\det(X\#_tY)=(\det X)^{1-t}(\det Y)^t$ makes the middle logarithmic defect traceless. Therefore, on the complete Fock carrier,

$$
\Delta=\log S_{n,m}-\sum_i\alpha_i\log\tau_i,\qquad
I-D(\rho\Vert S_{n,m})=\operatorname{Tr}\rho\Delta=\delta\Delta_{HH}.\tag{105.13}
$$

Scalar middle masses cancel; no conditioning on one particle occurs. The single-join angular expansion (104.9) supplies the last two terms of (105.11), and telescoping the subtree defects supplies the weighted prior coefficients. At aligned axes the defect vanishes identically for arbitrary gaps and scalar masses. Analyticity on the faithful chart, simultaneous angle reversal and the even exact roots imply that inserting their $O(h_m^2)$ gap shifts affects this diagonal defect only at order $h_m^4$. This proves the first expansion uniformly on the fixed compact label interval, including coincident or reversed intermediate gaps.

For the affine assertion remove the common rotation $-Ch_m$ and let $q_i$ be the three remaining offsets and $s_{\rm out}$ the output axis. The first off-diagonal logarithmic defect is $2[\sum_i\alpha_i x_iq_i-Hs_{\rm out}]h_m$. Rotating back contributes $4C[\sum_i\alpha_i x_iq_i-Hs_{\rm out}]h_m^2$ to its $HH$ entry. There is no $C^2$ term because the zeroth-order defect vanishes. When the third leaf equals $B_m^{\rm lab}$, (105.7) gives the bracket $(Hz-wv)(D+1)$. Raising only its offset by $D$ changes the weighted sum by $wv r^nD$ and the output term by $Hz\chi^nD$. Since $P_w=4(Hz-wv)$, (105.12) follows. These offset coordinates do not assert a physical experiment at $C=0$. $\square$

### 105.5. Strict improvement over all single two-label means

Let $w_*\in(0,1/2)$ be the unique maximizer of $P_w$ from (104.6), characterized by $f'(u+w_*d)=(f(v)-f(u))/d$, and set $P_*=P_{w_*}$. Choose a fixed integer $n$ satisfying (105.9) at $w=w_*$. The optimized pair envelope is exactly

$$
K_{\rm pair}(C,D)=\max_{0\le w\le1}\{(C+D)(D+1)P_w+(D+1)^2Q_w\}
=C(D+1)P_*+O_D(1).\tag{105.14}
$$

This is Theorem 104.1's maximum over both original label coordinates and all weights, not merely the midpoint or the fixed weight $w_*$. For completeness its global coordinate step uses the continuous endpoint extension of $Q_w/P_w$. With $K_0=\max_{[0,1]}|Q_w/P_w|$, $C>D+1+2K_0(D+1)$ makes $F_w(s,t)=P_ws(s-t)+Q_w(s-t)^2$ strictly increasing in $s$ and decreasing in $t$ on $[C,C+D]\times[C-1,C+D-1]$, uniformly in interior $w$. Same-branch coefficients are nonpositive. Strict concavity of $P_w$ and bounded $Q''_w$ give the optimized weight and expansion (104.6).

**Theorem 105.4 (Strict three-label physical converse).** For every source-admissible pair $0<u<v$ and every fixed finite $D>0$, the finite depth just chosen has, for every sufficiently large fixed finite $C$,

$$
K_3:=K_n(C,D;w_*)>K_{\rm pair}(C,D),\qquad
K_3-K_{\rm pair}=4De_n C+O_D(1),\quad e_n>0.\tag{105.15}
$$

With the original exact entropy roots, full Fock states and physical common cuts, for every fixed $0<\varepsilon<1$,

$$
H_m^\varepsilon(C,D)\le mI-\delta K_3M_m+o(M_m).\tag{105.16}
$$

More strongly, if $R_m=mI-kM_m+o(M_m)$ with $k<\delta K_3$, the rejection of every family-feasible collective effect tends to one under every actual cut null, uniformly over labels and effects. All parameters $u,v,D,n,C$ are fixed before the copy limit; the successive large-$C$ comparison holds $D$ fixed.

*Proof.* Proposition 105.3 and (105.14) give the positive slope gain (105.15), including optimization of the finite-$C$ pair weight. An explicit sufficient bound can be given. Put

$$
\overline Q=4v+\frac{4\sinh v\cosh d(\cosh u+\cosh v)}{\sinh^2d},\quad
B_{\rm pair}=D(D+1)P_*+(D+1)^2\overline Q.
$$

The positive interpolation coefficients give $0\le z_w\le1$; their derivatives in (104.4) have absolute value at most $2\cosh d/\sinh d$. Hence $|Q_w|\le\overline Q$, and $K_{\rm pair}\le C(D+1)P_*+B_{\rm pair}$. In addition to the coordinate threshold above and $C>2$, it suffices to take $C>(B_{\rm pair}-b_n)/(4De_n)$.

For the physical converse, an actual-cut feasible effect has all three uncut costs at threshold $R'_m=R_m-KmB_m$ by (105.4). Lemma 105.1 supplies that cost for $S_{n,m}^{\otimes m}$. If the true densities are at least $\gamma I$, monotonicity gives $S_{n,m}\succeq\gamma I$, and the arithmetic bound gives $S_{n,m}\preceq I$. Its spectral log-ratio law against $\rho$ has mean $mD(\rho\Vert S_{n,m})$ and variance $O(m)$, including when $S_{n,m}$ is unnormalized. Equation (104.14) applies to every effect:

$$
\sqrt{\Pr\{L_m\le R'_m-g\}}\le
\sqrt{\operatorname{Tr}\rho^{\otimes m}(I-T)}+e^{-g/2}.
$$

By (105.12), $R'_m-mD(\rho\Vert S_{n,m})=(\delta K_3-k)M_m+o(M_m)$. Choose $g$ a fixed smaller positive multiple of $M_m$. Chebyshev makes the probability tend to one since $m/M_m^2=1/(mh_m^4)\to0$. Rejection under $\rho^{\otimes m}$ tends to one, and (105.4) transfers this uniformly to every actual cut null. At fixed $\varepsilon$, the quantitative threshold bound is

$$
H_m^\varepsilon\le mI-\delta K_3M_m
+O(mh_m^4)+O_\varepsilon(\sqrt m)+O(mB_m).
$$

Every error is $o(M_m)$: $mB_m=o(\sqrt m)=o(M_m)$ and $mh_m^4=o(M_m)$. Neither $mB_m=o(1)$ nor $mh_m^4=o(\sqrt m)$ is required. The exact entropy must remain the center of any finer $\sqrt m$ expansion. The physical common-cut commutators survive because $B_m=o(|h_m|)$. $\square$

The independently attainable readout of Theorem 103.2 therefore strengthens (104.15) to

$$
\delta K_3\le\liminf_m\frac{mI-H_m^\varepsilon}{M_m}
\le\limsup_m\frac{mI-H_m^\varepsilon}{M_m}
\le\delta\inf_q L_D(C,q),\qquad K_3>K_{\rm pair}.\tag{105.17}
$$

### 105.6. Zero width, continuum activity and attribution

At $D=0$ the third label is exactly the second and (105.7) collapses the tree to one weighted mean. Every finite binary mean tree whose leaves use only the two original operators likewise collapses to $A\#_tB$ at its aggregate $B$ weight. The broader all-tensor comparison obstruction is published: [Frenkel–Mosonyi–Vrana–Weiner, arXiv:2503.13379v5, Theorem V.2](https://arxiv.org/html/2503.13379v5) implies that a positive $X$ satisfying $\operatorname{Tr}X^{\otimes\ell}F\le\max(\operatorname{Tr}A^{\otimes\ell}F,\operatorname{Tr}B^{\otimes\ell}F)$ for every $\ell\ge1$ and every positive $F$ obeys $X\preceq A\#_tB$ for some $t$. Operator monotonicity of log then prevents an entropy gain beyond the pair envelope in that class. This does not evaluate the unrestricted testing optimum or comparisons admissible only at the current tensor length.

For positive width the three distinct labels are finite witnesses. They are not an identified support of a least-favorable whole-power mixture. As in §104.6, continuity makes constraints on a dense subset equivalent to the whole continuum; deleting finitely many individual points leaves the exponent unchanged. No point-deletion essentiality is asserted.

The literature-attested comparison framework and tensor properties retain [Mosonyi–Szilágyi–Weiner, arXiv:2011.04645v2, §IV.A, (IV.95)–(IV.97), Lemma IV.1](https://arxiv.org/html/2011.04645v2), and [Frenkel–Mosonyi–Vrana–Weiner v5, §§I.2, IV–VI, IX](https://arxiv.org/html/2503.13379v5). The latter version is dated 6 October 2026 and explicitly discusses the many admissible multivariate means; a general description remains open already for three operators. Ordinary Gaussian Petz retains [Swingle–Wang, arXiv:1811.04956v3, Eq. (7), §III](https://arxiv.org/html/1811.04956v3#S1.E7). Physical realization, common-cut estimates, spectral triangle and readout are inherited from the preceding volumes.

The addition relative to these inspected fixed-pin antecedents is the specific stationary cycle, its strict angular-versus-weight attenuation, exact eventual third-label gain, full-density recurrence and strict physical improvement over (104.5). Finite iteration and general multivariate admissibility are not new framework results. No worldwide priority claim is made.

### 105.7. Exact and numerical support, provenance and remaining work

For the exact analytic fixture $u=\log R$, $v=3\log R$, $w=1/2$, $R>1$,

$$
r=\tfrac13,\qquad \chi=\frac R{R^2+R+1},\qquad
z=1-\frac{R^2}{(R^2+1)^2},\qquad
\frac{e_1}{u}=\frac{(R-1)^4}{2(R^2+1)^2}>0.
$$

At $R=2$, $z=21/25$, $\chi=2/7$, $e_1=\log2/50$. These rational and polynomial identities are exact; this fixture is not a certified physical chart instance.

The separate full-density illustration takes $p=.4$, $a=.2$, the exact tied $b=0.142307479971596779\ldots$, $C=100$, $D=3$, $w_*=0.4988267956621368415\ldots$, and $n=8$. The first positive-slope depth is $7$, $e_8=5.011599060262936777\ldots\times10^{-8}$, and

$$
K_{\rm pair}=1.4119851911097918906856864004\ldots,\quad
K_3=1.4120187496403898637040059083\ldots,\quad
K_3-K_{\rm pair}=0.0000335585305979730183195079\ldots .
$$

All four density sectors and exact entropy roots are used. The normalized coefficient errors at $h=10^{-7}$ and $h=5\times10^{-8}$ are $1.693311750019142135\ldots\times10^{-9}$ and $4.233279370188332071\ldots\times10^{-10}$, with the same value for negative $h$. Thus the original proof's first rounded error should read $1.6933\times10^{-9}$, rather than $1.6934\times10^{-9}$; its original bytes are preserved and the correction is linked above.

The portable [author replay](../../../replay/jacobi-105/replay.py) retains all 97 checks. The separately derived [independent replay](../../../replay/jacobi-105/independent_check.py) retains all 336 checks using determinant/trace matrix jets instead of the author's logarithmic-jet recurrence; it checks exact loop weights, the sign threshold, complete densities, optimized pair weight, scalar cancellation, fourth-order errors and a direct 16-dimensional tensor inequality with a complex noncommuting effect. The [finite Petz replay](../../../replay/jacobi-105/finite_petz_check.py) has 13 checks including the full 32-dimensional ordinary Petz sandwich before and after one common deletion and the effect of incorrectly reusing the uncut reference. Its small arbitrary perturbations are not a certified inverse image of the exact tied family. Decimal calculations are high precision, not directed interval certificates or an infinite-half-line inverse-radius certification. The analytic hypotheses and proofs above supply the general physical theorem.

The [provenance receipt](../../../replay/jacobi-105/provenance.json) records the immutable source and original author/audit hashes, versioned paper checks and the publication-only replay changes. Author construction and independent audit were sequential separate Codex executions of the same model family; this is not a model-diversity or consensus claim. The writing and intake skills organize publication and do not supply the mathematical proof. Raw author proof, attribution and existing manuscript bytes are retained.

The sharp unrestricted coefficient and its existence for every fixed $C,D$, matching achievability, optimal depth or multivariate witness, and unrestricted least-favorable mixture support remain open. The result does not exchange the $m,C$ limits or allow growing depth or width. Formalization and Lean/kernel coverage are outstanding on request #1126; no acceptance or closure of that request is claimed.

## 追加锚（本行以下为增补区）

## 106. One common Schur readout through a label switch: exact centers and a quartic obstruction

This section appends to §105 at immutable Theory revision `69a89706fff14ae184c2e42d11af1789b3400ea7`. It renders the [supplied author proof](../../../replay/jacobi-106/proof.txt) and its [independent audit](../../../replay/jacobi-106/audit.txt), preserving their fixed-measurement scope. The result matches **all classical postprocessings of one literal collective PVM**, with every cost in the original positive-width continuum and worst rejection over the actual common-cut nulls. It supplies an attainable guarantee for the coherent problem, but its converse and obstruction apply to that PVM class. The unrestricted coherent optimum, matching achievability to §105 and unrestricted least-favorable support remain outstanding.

The ancestry is the actual published §105 and [its preserved proof, audit, correction and provenance](../../../replay/jacobi-105/provenance.json), together with preceding-volume Proposition 2.1 and Continuation I §§92.4, 103–104. In particular, the PVM coefficient is **Theorem 103.2 in subsection 103.3**; subsection 103.2 is the distinct all-effects spectral criterion. The addition here is an exact analytic center and a continuum-uniform square-root error theorem, followed by an entropy-tied quartic split, marginal binary switch and strict obstruction to quadratic recentering. It does not re-prove or promote §105's three-label converse into an optimum theorem. The existing formalization track is [Requests #1126](https://github.com/the-omega-institute/trureturing-requests/issues/1126); the exact proposed target is specified in §106.8.

### 106.1. The unchanged physical family and positive-width common cut

Keep every smallness, faithfulness and positive-bond inverse-chart hypothesis of preceding-volume Proposition 2.1, (103.1)–(103.4) and (105.1)–(105.4). At inverse temperature one, the single connected zero-onsite Jacobi half-line reference has hopping $t_{\rm ref}>0$ except $0<s_{\rm ref}<t_{\rm ref}$ on bond $(4,5)$. The retained inclusion $E$ starts at physical site $2$ and $O$ observes sites $1,2$. All preparations use the same six-coordinate analytic inverse branch of

$$
\begin{gathered}
D_0=f_0(H_0),\quad B_0=E^*D_0E,\quad A_0=g_0(D_0)E g_0(B_0)^{-1},\\
C_W=f_0(H_0+W),\quad R_W=D_0+A_0(E^*C_WE-B_0)A_0^*,\\
\mathcal F(W)=(O^*C_WO,O^*R_WO),\qquad
f_0(x)=(1+e^x)^{-1},\quad g_0(x)=\sqrt{x(1-x)}.
\end{gathered}\tag{106.1}
$$

This is the inherited analytic physical realization, on one compact faithful interior subchart; it is not a numerical inverse-radius certificate. The four onsite and first-two-bond coordinates, reference, temperature, interaction, retention, observation and ordinary Petz map remain fixed. Orbital diagonal notation does not make these spatially correlated physical preparations site products.

Use natural logarithms and the fixed $(H,L)$ orbital order. Put

$$
\begin{gathered}
V=p(1-p),\quad\alpha=p^2,\quad\beta=(1-p)^2,\quad
\delta=\beta-\alpha=1-2p>0,\\
\xi=\log(\beta/\alpha),\quad\theta=\log\frac p{1-p},\quad
\rho=\operatorname{diag}(V,\beta,\alpha,V),\\
I_1(t)=\log(1-p+pe^t)-pt,\quad I_2(t)=\log[1+2V(\cosh t-1)],\\
I_1(a)=I_2(b)=I>0,\qquad 0<a<\xi,\quad b>0,\quad g_1=\xi-a,\quad g_2=\xi.
\end{gathered}\tag{106.2}
$$

Fix finite $C>2$ and $D>0$ before the copy limit and write $S=C+D$, $\Lambda=\{1,2\}\times[C,S]$, $s_1(c)=c$, $s_2(c)=c-1$. For every sufficiently small real $h$, take the nearby **exact** roots and full Fock states

$$
\begin{gathered}
I_1(t_1)+\delta(\xi-t_1)\sin^2(ch)=I,\qquad
I_2(t_2)+\delta\xi\sin^2((c-1)h)=I,\\
q_1(t)=(1-p,\ell(\theta+t)),\quad
q_2(t)=(\ell(-\theta+t),\ell(\theta+t)),\qquad \ell(x)=(1+e^{-x})^{-1},\\
L_{j,c,h}=\operatorname{Rot}(-s_j(c)h)\operatorname{diag}q_j(t_j)
\operatorname{Rot}(-s_j(c)h)^{\mathsf T},\\
W_{j,c,h}=\mathcal F^{-1}(\operatorname{diag}(1-p,p),L_{j,c,h}),\quad
\tau_{j,c,h}=\operatorname{Dens}(L_{j,c,h}),\\
\operatorname{Dens}(L)=\det(I-L)\oplus[L-\det(L)I_2]\oplus\det L.
\end{gathered}\tag{106.3}
$$

Thus the common uncut null is $\rho$ and $D(\rho\Vert\tau_{j,c,h})=I$ exactly on the full four-dimensional carrier. No vacuum or double-occupancy mass is conditioned away. One original label is chosen for the entire $m$-copy row, and the same accepting effect must meet every separate alternative cost.

Choose **one physical cut** $N_m$ for the reference and every preparation, delete $(N_m,N_m+1)$, and recompute (106.1) with that cut reference and its retained compression. Write the actual states as $\widehat\rho_{\lambda,m},\widehat\tau_{\lambda,m}$ and set $\tau_{\lambda,m}=\tau_{j,c,h_m}$. Retain the uniform inherited estimates

$$
\begin{gathered}
e^{-K B_m}\tau_{\lambda,m}\preceq\widehat\tau_{\lambda,m}
\preceq e^{K B_m}\tau_{\lambda,m},\\
\eta_m:=\sup_\lambda D_{\rm tr}(\widehat\rho_{\lambda,m}^{\otimes m},\rho^{\otimes m})
\le K\sqrt m B_m,\qquad B_m=o(m^{-1/2}),
\end{gathered}\tag{106.4}
$$

where $D_{\rm tr}=\frac12\|\cdot\|_1$. If $B_m\le K_0e^{-\kappa_0(N_m-4)}$, it suffices that $N_m-4-(\log m)/(2\kappa_0)\to\infty$. Actual cut nulls need not coincide. No condition $mB_m=o(1)$ or enlarged thermal tail window is imposed. Except where an additional scale is stated, the theorem below holds for **every** sequence $h_m\to0$.

### 106.2. The literal PVM and its exact analytic centers

Use the null-axis Schur occupation PVM of §92.4, equivalently the $q=0$ specialization of Theorem 103.2. First measure vacuum/single/double patterns. On the $l$ single slots measure the Schur label $r$, degree $d=l-2r$, and the null-axis excitation $k=0,\ldots,d$ on $\operatorname{Sym}^d(\mathbb C^2)$, retaining all multiplicities

$$
v_{l,r}=\binom lr-\binom l{r-1},\qquad 0\le r\le\lfloor l/2\rfloor.
\tag{106.5}
$$

These physical collective projections $\Pi_{m,y}$, including entangled spin sectors, act on the original Fock tensor power. The sequence of PVMs depends on $\rho,m$ alone, independently of $h,c,j$, threshold and error level. The allowed accepting effects in this section are exactly

$$
T_m(t)=\sum_y t(y)\Pi_{m,y},\qquad 0\le t(y)\le1.
\tag{106.6}
$$

For a return write its vacuum/double masses as $u,w$, middle eigenvalues as $B>A>0$, middle matrix as $M=\left(\begin{smallmatrix}b'&x\\\overline x&a'\end{smallmatrix}\right)$, and $g=\log(B/A)$. With $z=\sin^2(s_j(c)h)$ and $K(g)=1-e^{-g}$,

$$
b'=B[1-K(g)z],\qquad \det M=AB=uw,\qquad
G(g,z)=gz+\log[1-K(g)z].\tag{106.7}
$$

Define four positive numbers and score coefficients

$$
q^\sharp=(u,b',AB/b',w),\quad P=(V,\beta,\alpha,V),\quad
f_{j,c,h}(v)=\log\frac{P(v)}{q^\sharp_{j,c,h}(v)}.
\tag{106.8}
$$

This $q^\sharp$ is only an algebraic score device. Its sum is $1-|x|^2/b'$, generally less than one; it is neither a physical density nor a measured alternative outcome law. All testing below uses the normalized PVM laws.

**Lemma 106.1 (Exact centers and uniform score representation).** For every small $h$, uniformly in the fixed continuum,

$$
\begin{gathered}
d_j(c,h):=\sum_vP(v)f_{j,c,h}(v)
=I-\delta G(g_j(t_j),\sin^2(s_j(c)h)),\\
d_j(h):=d_j(S,h)=\min_{c\in[C,S]}d_j(c,h).
\end{gathered}\tag{106.9}
$$

For the normalized uncut PVM laws $P_m,Q_{\lambda,m}$ and exact log likelihood $\mathcal L_{\lambda,m}=\log(P_m/Q_{\lambda,m})$, there are counts $N=(n_0,N_H,N_L,n_2)$ having exactly $\operatorname{Multinomial}(m;V,\beta,\alpha,V)$ marginal such that, on $\{k\le L\}$,

$$
\sup_\lambda\left|\mathcal L_{\lambda,m}-\sum_vN_vf_{\lambda,h}(v)\right|
\le K(L+1)\log(m+1),\qquad
P_m\{k>L\}\le\frac{e^{-\xi(L+1)}}{1-e^{-\xi}}.
\tag{106.10}
$$

Moreover the actual unconditioned measured entropy satisfies

$$
D(P_m\Vert Q_{j,c,m})=m d_j(c,h)+O(\log(m+1))
\tag{106.11}
$$

uniformly. Equation (106.9) is an exact analytic center, not an exact finite-$m$ equality between measured entropy and $md_j$.

*Proof.* The true middle log expectation under $\rho$ is $\beta\log B+\alpha\log A-\delta gz$. The expression using $q^\sharp$ is $\beta\log B+\alpha\log A+\delta\log(1-Kz)$. Subtract and retain both scalar sectors and the exact quantum entropy $I$, obtaining (106.9).

For the endpoint assertion,

$$
G_z=g-\frac K{1-Kz}>0,\quad
G_g=\frac{Kz(1-z)}{1-Kz}\ge0,\quad
\frac{dt_1}{dz}=-\frac{\delta(\xi-t_1)}{I_1'(t_1)-\delta z}<0.
\tag{106.12}
$$

The first sign holds for sufficiently small $z$, for example $z<(g-K)/(gK)$. On the nearby branch-1 root the denominator in (106.12) stays positive, so $g_1(t_1)=\xi-t_1$ increases with $z$; branch 2 has constant gap $\xi$. For small $|h|$, both $\sin^2(ch)$ and $\sin^2((c-1)h)$ increase with $c$. Compactness makes all signs uniform, proving the minimum at $S$. At $h=0$ all within-branch means coincide.

For an individual pattern, §92.4's exact formula (92.16) is

$$
\begin{aligned}
p_y&=V^{n_0+n_2}v_{l,r}(\alpha\beta)^r\beta^{d-k}\alpha^k,\\
q_{\lambda,y}&=u^{n_0}w^{n_2}v_{l,r}(AB)^rF_{d,k}(M),\\
F_{d,k}(M)&=\sum_{i=0}^{\min(k,d-k)}\binom{d-k}{i}\binom ki
(b')^{d-k-i}(a')^{k-i}|x|^{2i}.
\end{aligned}\tag{106.13}
$$

Aggregating patterns multiplies both laws by the same multinomial factor. No normalization, sector or multiplicity is removed. For $k\le L$, the $i=0$ term and uniform positive diagonal floors give a lower bound for $F_{d,k}/(b')^d$ whose logarithm is $-O(L)$. Each positive summand is bounded using $\binom ni\le(m+1)^L$, and there are at most $L+1$ terms. Hence

$$
|\log F_{d,k}-d\log b'|\le K(L+1)\log(m+1).
\tag{106.14}
$$

Conditional on the pattern and degree, $k$ has the exact truncated geometric law of ratio $q=\alpha/\beta=e^{-\xi}<1$, giving the tail bound in (106.10). Put $N_H=r+d-k$, $N_L=r+k$. Summing $v_{l,r}$ through $\min(N_H,N_L)$ telescopes to $\binom l{N_L}$; the count marginal is exactly the asserted multinomial. Direct cancellation in the full likelihood gives

$$
\mathcal L_{\lambda,m}-\sum_vN_v f_{\lambda,h}(v)
=-\log\frac{F_{d,k}(M)}{(b')^d}+k\log\frac{AB}{(b')^2}.
\tag{106.15}
$$

This proves the remaining bound in (106.10). Applying the bound with $L=k$ and using the uniformly bounded geometric mean of $k$ gives (106.11). $\square$

Take $L_m=\lceil3\log(m+1)/\xi\rceil$. Its lost mass is $O(m^{-3})$ and the deterministic likelihood remainder is $O(\log^2(m+1))=o(\sqrt m)$. Thus no fixed part of $\varepsilon$ is sacrificed to a fixed-$L$ thermal truncation.

### 106.3. Joint Gaussian law and a matching measured-risk theorem

Uniform analyticity in $h^2$ gives $f_{j,c,h}-f_{j,S,h}=O(h^2)$. Consequently, for

$$
W_{j,m}=m^{-1/2}\sum_v(N_v-mP_v)f_{j,S,h_m}(v),
\tag{106.16}
$$

the supremum over $c$ of the difference from the centered $c$-score is bounded by $K h_m^2\|(N-mP)/\sqrt m\|$. The norm has bounded expectation. This difference is $o_{P_m}(1)$ for every $h_m\to0$, even when the deterministic differences of means exceed $\sqrt m$.

At $h=0$ the two centered scores are $-a(X_L-p)$ and $-b(X_H+X_L-1)$, with independent Bernoulli orbital occupations of means $p$ and $1-p$. Thus

$$
W_m\Longrightarrow Z\sim N(0,\Sigma),\qquad
\Sigma=V\begin{pmatrix}a^2&ab\\ab&2b^2\end{pmatrix},\qquad
\det\Sigma=V^2a^2b^2>0.
\tag{106.17}
$$

These are ordinary joint scores on the common normalized PVM outcome space. No joint diagonalization of noncommuting quantum log densities is asserted. Bounded four-point scores, a covariance floor and the two-dimensional convex-set Berry–Esseen bound give rectangle error $O(m^{-1/2})$ relative to the moving covariance $\Sigma_m$. Since $\Sigma_m=\Sigma+O(h_m^2)$, its Gaussian law differs in total variation from $N(0,\Sigma)$ by $O(h_m^2)$.

Allow two separate branch budgets $R_1,R_2\in\mathbb R$. Define $\pi_{\rm PVM,m}(R_1,R_2)$ as the infimum, over (106.6) satisfying

$$
\operatorname{Tr}\widehat\tau_{j,c,m}^{\otimes m}T_m(t)\le e^{-R_j}
\quad\text{for every }j,c,
\tag{106.18}
$$

of $\sup_\lambda\operatorname{Tr}\widehat\rho_{\lambda,m}^{\otimes m}(I-T_m(t))$. Write

$$
\Gamma(x_1,x_2)=\Pr\{Z_1\le x_1\ \text{or}\ Z_2\le x_2\}.
\tag{106.19}
$$

**Theorem 106.2 (Exact-center continuum-uniform PVM error).** Under (106.1)–(106.4), for every $h_m\to0$, uniformly over all real $R_1,R_2$,

$$
\begin{aligned}
\pi_{\rm PVM,m}(R_1,R_2)
&=\Gamma\left(\frac{R_1-md_1(h_m)}{\sqrt m},
                 \frac{R_2-md_2(h_m)}{\sqrt m}\right)+e_m(R_1,R_2),\\
\sup_{R_1,R_2}|e_m(R_1,R_2)|
&\le K\left[|h_m|+\frac{\log^2(m+1)}{\sqrt m}+\sqrt m B_m\right]=o(1).
\end{aligned}\tag{106.20}
$$

The rate is not claimed optimal. It compares actual rejection errors across switches, with every continuum cost and the worst actual cut null.

*Proof.* First work uncut. Accept precisely when $\mathcal L_{j,c,m}\ge R_j$ for **all** $j,c$. Continuity on the compact interval makes this measurable. For every separate normalized alternative, change of measure on this same outcome space gives cost at most $e^{-R_j}$. Neither a union penalty nor a one-copy mixture is introduced.

The means satisfy $d_j(c,h)\ge d_j(h)$. Equations (106.10), (106.15)–(106.16) therefore imply that both endpoint scores exceeding their normalized thresholds by a vanishing margin force acceptance except on a vanishing-probability event, uniformly over the entire continuum. This proves the upper risk bound.

For the converse retain just the two genuine endpoint alternatives $(1,S),(2,S)$. For any randomized postprocessing $t$ at their costs and any $\gamma>0$,

$$
E_{P_m}\!\left[t\,1_{\{\mathcal L_{j,S,m}<R_j-\gamma\}}\right]
\le e^{-\gamma}.
\tag{106.21}
$$

Hence rejection is at least the probability of the union of the two displayed likelihood events minus $2e^{-\gamma}$. Take $\gamma=2\log(m+1)$. The uniform score bound and joint Gaussian convergence give the matching lower bound for every postprocessing, without claiming that the threshold rule is a finite-row optimizer.

For the rate, outside null mass $O(m^{-3})$, the normalized deterministic error is $K\log^2(m+1)/\sqrt m$. Markov's inequality puts $K h_m^2\|(N-mP)/\sqrt m\|$ below a margin $K|h_m|$ except with probability $O(|h_m|)$; at $h_m=0$ it is identically zero. Moving either Gaussian coordinate boundary by $\eta$ changes $\Gamma$ by at most $K\eta$, uniformly in both thresholds. Combine this anti-concentration with Berry–Esseen and the moving-covariance comparison.

Finally let $\pi_{0,m}$ denote uncut PVM risk. Tensor Loewner order in (106.4) gives the finite sandwich

$$
\begin{aligned}
\pi_{0,m}(R_1-KmB_m,R_2-KmB_m)-\eta_m
&\le\pi_{\rm PVM,m}(R_1,R_2)\\
&\le\pi_{0,m}(R_1+KmB_m,R_2+KmB_m)+\eta_m.
\end{aligned}\tag{106.22}
$$

Tightening the internal thresholds meets every actual cut cost; the lower comparison holds for every actual-cut feasible postprocessing. Uniform trace-distance transport controls worst rejection over the actual, possibly unequal cut nulls. After division by $\sqrt m$, the threshold shift is $K\sqrt m B_m$, absorbed by the same anti-concentration estimate. This proves (106.20). $\square$

For a common budget define $H_{\rm PVM,m}^{\varepsilon}=\sup\{R:\pi_{\rm PVM,m}(R,R)\le\varepsilon\}$, with $0<\varepsilon<1$. If $\Delta_m=\sqrt m(d_2-d_1)\to\Delta\in\mathbb R$ and $x_\varepsilon(\Delta)$ solves $\Gamma(x,x-\Delta)=\varepsilon$, then

$$
H_{\rm PVM,m}^{\varepsilon}=md_1(h_m)+\sqrt m\,x_\varepsilon(\Delta)+o(\sqrt m).
\tag{106.23}
$$

Every finite crossing is unique and strict by positive definiteness of $\Sigma$. A moving crossing $x_\varepsilon(\Delta_m)$ also works on compact $\Delta_m$ ranges. If $\Delta_m\to+\infty$, the coefficient relative to $md_1$ is $\sigma_1\Phi^{-1}(\varepsilon)$; if $\Delta_m\to-\infty$, use $md_2$ and $\sigma_2\Phi^{-1}(\varepsilon)$, where $\sigma_1=a\sqrt V$, $\sigma_2=b\sqrt{2V}$ and $\Phi$ is the standard normal CDF. These conclusions evaluate the measured problem.

### 106.4. An admissible tied quadratic loss with a strict quartic split

Write $\kappa(g)=g-1+e^{-g}>0$. Choose a sufficiently small positive physical $a$ and its exactly entropy-tied $b$, then set **once, before the copy limit**,

$$
\begin{gathered}
S=\frac{\sqrt{\kappa(g_2)}}{\sqrt{\kappa(g_2)}-\sqrt{\kappa(g_1)}},\qquad
D=1,\quad C=S-1,\\
A_*=\kappa(g_1)S^2=\kappa(g_2)(S-1)^2.
\end{gathered}\tag{106.24}
$$

At fixed physical $p$, $S\sim2\kappa(\xi)/[K(\xi)a]\to\infty$ as $a\downarrow0$. Thus $C>2$ and any fixed finite lower bound on $C$ can be met. The chosen $S$ is finite, $S h_m\to0$, and every preparation eventually stays in the same physical chart. This is a genuinely positive fixed width. It uses neither a simultaneous $a_m\to0,C_m\to\infty$ limit nor a growing width, and it does not impose §105's separate sufficiently-large-$C$ optimization for the strict tree comparison.

**Proposition 106.3 (Entropy-tied quartic split).** For the fixed admissible choice (106.24), let

$$
\begin{gathered}
J_1=\frac{\delta g_1K(g_1)}{I_1'(a)}-\frac{K(g_1)^2}{2}-\frac{\kappa(g_1)}3,
\qquad J_2=-\frac{K(g_2)^2}{2}-\frac{\kappa(g_2)}3,\\
Q_1=S^4J_1,\qquad Q_2=(S-1)^4J_2.
\end{gathered}\tag{106.25}
$$

Then for sufficiently small fixed physical $a$,

$$
d_j(h)=I-\delta[A_*h^2+Q_jh^4+O(h^6)],\qquad Q_1>0>Q_2.
\tag{106.26}
$$

*Proof.* Expanding the exact branch-1 root in $z$ gives

$$
\begin{aligned}
t_1(z)&=a-\frac{\delta g_1}{I_1'(a)}z+O(z^2),\\
G(g_1(t_1(z)),z)&=\kappa(g_1)z+
\left[\frac{\delta g_1K(g_1)}{I_1'(a)}-\frac{K(g_1)^2}{2}\right]z^2+O(z^3),\\
G(g_2,z)&=\kappa(g_2)z-\frac{K(g_2)^2}{2}z^2+O(z^3).
\end{aligned}\tag{106.27}
$$

Insert $\sin^2(sh)=s^2h^2-s^4h^4/3+O(h^6)$ and the exact quadratic tie. This proves the coefficients. The second sign is immediate, while $I_1'(a)=Va+O(a^2)$ gives $J_1=\delta\xi K(\xi)/(Va)+O(1)>0$.

For an explicit sufficient bound, if $0<a\le\xi/2$ then $I_1'(a)\le a/4$, $g_1\ge\xi/2$ and $K(g_1)\ge K(\xi/2)$, so

$$
J_1\ge\frac{2\delta\xi K(\xi/2)}a-\frac12-\frac\xi3.
\tag{106.28}
$$

Taking $a<2\delta\xi K(\xi/2)/(1/2+\xi/3)$ suffices, in addition to all inherited physical-chart and small-$a$ hypotheses. The algebraic fixture $p=2/5,a=1/50$ has $K(\xi/2)=1/3$ and $\xi=\log(9/4)>10/13$, making the lower bound strictly greater than $341/78>0$. The logarithm inequality follows from the derivative $(x-1)^2/[x(x+1)^2]$ of $\log x-2(x-1)/(x+1)$. This exact rational sign check is not a certificate that this numerical fixture lies in the physical inverse chart. Physical existence follows from the analytic sufficiently-small-$a$ construction. $\square$

Every true uncut quantum entropy remains exactly $I$. The strict opposite quartic signs are a readout effect, not an entropy-root calibration error.

### 106.5. The finite-quartic common error and marginal binary switch

Retain $h_m\to0$ and the supercritical condition $\sqrt m h_m^2\to\infty$ of the original comparison problem. Suppose $k_m=\sqrt m h_m^4\to k<\infty$. At the common threshold

$$
R_m=mI-\delta A_*mh_m^2+\sqrt m\,x,
\tag{106.29}
$$

(106.20) and (106.26) have remaining normalized error $O(k_mh_m^2)\to0$.

**Corollary 106.4 (Joint crossing through the switch).** With the fixed physical parameters above,

$$
\begin{gathered}
\pi_{\rm PVM,m}(R_m,R_m)\longrightarrow
F_k(x):=\Gamma(x+\delta Q_1k,x+\delta Q_2k),\\
H_{\rm PVM,m}^{\varepsilon}=mI-\delta A_*mh_m^2+
\sqrt m\,x_\varepsilon(k)+o(\sqrt m),\qquad F_k(x_\varepsilon(k))=\varepsilon.
\end{gathered}\tag{106.30}
$$

The crossing is unique and strict. A sufficiently slowly vanishing threshold margin enforces the finite-row rejection constraint, so this is a matching exponent statement at level $\varepsilon$, as well as a limiting risk comparison.

For each branch alone the measured binary coefficient is

$$
B_j(\varepsilon,k)=-\delta Q_jk+\sigma_j\Phi^{-1}(\varepsilon),\qquad
\sigma_1=a\sqrt V,\quad\sigma_2=b\sqrt{2V}.
\tag{106.31}
$$

For sufficiently small fixed physical $a$, $b=a/\sqrt2+\delta a^2/(6\sqrt2)+O(a^3)$, so $\sigma_2>\sigma_1$. Their marginally worse-branch ranking switches exactly at

$$
\varepsilon_*(k)=\Phi\left(-\frac{\delta k(Q_1-Q_2)}{\sigma_2-\sigma_1}\right).
\tag{106.32}
$$

Branch 2 has the smaller measured binary coefficient below $\varepsilon_*(k)$, branch 1 above it, and the two agree at equality. At $k=0$ the switch is $1/2$; at $k>0$ it lies strictly below $1/2$. Nevertheless, for every finite $k\ge0$ and every $0<\varepsilon<1$, including the switching error,

$$
x_\varepsilon(k)<\min_{j=1,2}B_j(\varepsilon,k).
\tag{106.33}
$$

*Proof.* Theorem 106.2 and the normalized remainder above prove (106.30); nonsingularity gives strict crossings. Equation (106.31) is its single-coordinate specialization. Expanding $I_1(a)=I_2(b)$ to cubic order proves the stated $b$ expansion; solving $B_1=B_2$ yields (106.32) and its orientation. At either binary quantile its own coordinate rejects with probability $\varepsilon$, and the other coordinate rejects on an additional open rectangle of strictly positive Gaussian mass where the first accepts. Thus $F_k$ at either binary coefficient is greater than $\varepsilon$, proving (106.33). $\square$

Both costs influence the finite-$k$ common crossing even at the binary switch. The law is the **joint union probability**, not the minimum of two binary quantiles. The marginal ranking here concerns this PVM's measured experiments; it does not identify the all-effects binary centers or a unique unrestricted least-favorable preparation or whole-power mixture.

### 106.6. Strict obstruction to a quadratic-centered square-root window

When $k_m\to0$, (106.30) becomes $\Gamma(x,x)$. Within the supercritical regime a sufficient angle window is $m^{-1/4}\ll|h_m|\ll m^{-1/8}$. At $h_m=H m^{-1/8}$ with fixed $H>0$, $k=H^4$ and the two opposite, nonzero quartic shifts in (106.30) remain; in particular the error-level switch (106.32) changes despite exact equality of the quantum entropies.

**Corollary 106.5 (Quadratic-recentering obstruction and exact-center restoration).** If $k_m=\sqrt m h_m^4\to\infty$, then for **every finite real** $x$,

$$
\pi_{\rm PVM,m}\big(mI-\delta A_*mh_m^2+\sqrt m x,
                        mI-\delta A_*mh_m^2+\sqrt m x\big)\longrightarrow1.
\tag{106.34}
$$

For example $h_m=m^{-1/10}$ satisfies the original supercritical angle condition. Keeping the exact center instead yields

$$
\begin{gathered}
\pi_{\rm PVM,m}(md_1(h_m)+\sqrt m x,md_1(h_m)+\sqrt m x)
\longrightarrow\Phi(x/\sigma_1),\\
H_{\rm PVM,m}^{\varepsilon}=md_1(h_m)+\sqrt m\,\sigma_1\Phi^{-1}(\varepsilon)+o(\sqrt m).
\end{gathered}\tag{106.35}
$$

*Proof.* At the quadratic center, the first normalized argument of (106.20) is $x+\delta Q_1k_m[1+O(h_m^2)]\to+\infty$ and the second is $x+\delta Q_2k_m[1+O(h_m^2)]\to-\infty$. The uniform-in-threshold theorem gives (106.34). This uses the exact-center theorem and sign-stable relative expansion, rather than substituting $k=\infty$ into a finite-$k$ limit. Also

$$
\sqrt m(d_2-d_1)=\delta(Q_1-Q_2)k_m[1+O(h_m^2)]\longrightarrow+\infty.
\tag{106.36}
$$

Relative to $md_1$ the second Gaussian boundary therefore escapes to $-\infty$, proving (106.35) and its strict single-coordinate crossing. $\square$

An order-$mh_m^2$ formula with an unspecified $o(mh_m^2)$ remainder cannot establish the quadratic-centered $\sqrt m$ window, even with exact quantum entropy calibration. A stricter angle window or the exact analytic center is necessary **for this readout**. If higher normalized powers also diverge, retain the exact roots and logarithm in (106.9), rather than a quartic truncation. The obstruction does not establish failure of unrestricted coherent effects.

### 106.7. Endpoint quantifiers, ancestry, credit and reproducible evidence

The upper construction imposes the full positive-width continuum. The two actual right-endpoint labels $(1,S),(2,S)$ witness the matching PVM converse at square-root scale. This is asymptotic sufficiency for the risk comparison, not uniqueness of a finite-row worst label or point-deletion essentiality. At each finite row the costs are continuous in $c$, so a dense subset, including the interval with finitely many points removed, imposes the same constraints. For finite $k$, both branch constraints continue to affect the common crossing; when $k_m\to\infty$, only branch 1 stays at finite distance from the smaller exact center. None of these statements identifies unrestricted least-favorable mixture support.

The physical connected collar, inverse realization, full Fock formula, same-cut Loewner transport, Schur PVM and its leading measured loss belong to the preceding volumes and actual §105 ancestry. §105's construction is an all-effects three-original-label converse at fixed finite depth and sufficiently large fixed $C$, strictly stronger than its optimized pair-mean envelope; it still leaves the unrestricted optimum and matching achievability open. The present null-axis theorem has its own fixed-parameter quantifiers and supplies an attainable measured guarantee. It neither assumes nor claims that its tied $C=S-1,D=1$ choice meets every extra threshold of §105's strict tree comparison.

Ordinary Gaussian Petz retains Brian Swingle and Yixu Wang, *Recovery Map for Fermionic Gaussian Channels*, [arXiv:1811.04956v3, Eq. (7), §III](https://arxiv.org/html/1811.04956v3#S1.E7), DOI [10.1063/1.5093326](https://doi.org/10.1063/1.5093326). General spectrum-estimation Schur antecedents include Michael Keyl and Reinhard F. Werner, *Estimating the spectrum of a density operator*, [quant-ph/0102027v1](https://arxiv.org/abs/quant-ph/0102027v1); the specific normalized spin diagonal used here is (92.16).

The classical information-spectrum antecedent retains Te Sun Han and Ryo Nomura, *First- and Second-Order Hypothesis Testing for Mixed Memoryless Sources with General Mixture*, [arXiv:1703.06279v2, Theorem II.2 and Corollary VI.1](https://arxiv.org/html/1703.06279v2), DOI [10.3390/e20030174](https://doi.org/10.3390/e20030174); their Theorem II.2 credits Han's general information-spectrum formula. See also Han, *Information-Spectrum Methods in Information Theory*, Springer, 2003. The triangular measured laws here are not asserted to satisfy a fixed-memoryless-mixture theorem's full hypotheses: the necessary finite inequalities are proved in (106.21) and the common change-of-measure argument. The convex-set Berry–Esseen input is Bentkus, *On the dependence of the Berry–Esseen bound on dimension*, J. Statist. Plann. Inference **113** (2003), 385–402, already cited in §90. The geometric-mean framework retains the Mosonyi–Szilágyi–Weiner and Frenkel–Mosonyi–Vrana–Weiner attributions and exact versioned references in §105.6; no new mean theorem is claimed.

The preserved [citation extracts](../../../replay/jacobi-106/citation-extracts.txt) and [receipts](../../../replay/jacobi-106/citation-receipts.json) document the supplied author's primary-source checks; this preparation made no new network or exhaustive priority search. Established joint Gaussian crossing principles, earlier binary switches and §105 are credited antecedents. The scoped additions are (106.9), (106.20), (106.24)–(106.26), and their finite-quartic switch and strict centering obstruction.

The [portable author replay](../../../replay/jacobi-106/replay.py) passed all **1,415** checks. Its only publication changes are the source pin, portable repository selection and lookup of the already-published original §105 proof; mathematical functions and checks are unchanged. It reads immutable objects only at `69a89706fff14ae184c2e42d11af1789b3400ea7`, with lazy fetch and optional locks disabled, and records their hashes. The [replay receipt](../../../replay/jacobi-106/replay-receipt.json) confirms exact equality to supplied mathematical output, excluding source metadata and the changed pin detail. Exact rational checks cover full Schur normalization, multiplicities, multinomial coupling, thermal tails, complete-density likelihood identities and polynomial Taylor/sign identities. The 75-digit decimal checks supplement entropy-root, quartic and Gaussian calculations; they are not directed interval certificates.

The byte-identical, independently derived [audit replay](../../../replay/jacobi-106/independent_check.py) passed **737** checks: **725 exact rational** checks and **12 decimal** checks at 100-digit precision, with all saved output fields matching the supplied audit. It imports no author code. Its homogeneous-polynomial Schur diagonals, complete Fock powers through $m=6$, exact finite randomized two-cost primal/dual witnesses and complex Cauchy extraction from physical density diagonals are preserved in the [independent output](../../../replay/jacobi-106/independent-verification.json). The strict two-cost $m=2$ fixture has common optimal acceptance $333/625$, below both binary optima $56967/105625$ and $765702/1425625$. Finite tests and decimal jets support the analytic proofs; they do not prove uniform continuum quantifiers by sampling or certify a half-line inverse radius.

For the separate algebraic fixture $p=.4,a=.02$, the replay gives $S=45.83513352445718\ldots$, $Q_1=78325849.23342508\ldots$, $Q_2=-967567.40323124\ldots$. At $k=(\sigma_2-\sigma_1)/[\delta(Q_1-Q_2)]$, the switch is $\varepsilon_* =\Phi(-1)=0.1586552539314570514\ldots$, the two binary coefficients equal $-0.00980437347784877154\ldots$, and the common crossing is $-0.01232678534613623279\ldots$. An independently evaluated conditional Gaussian integral checks this strict gap. These numerical values carry no physical inverse-chart certification.

Run from `replay/jacobi-106/` in the Theory checkout, or set `JACOBI_THEORY_REPO` to an existing checkout containing the immutable source objects:

```sh
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  VECLIB_MAXIMUM_THREADS=1 python3 -B replay.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  VECLIB_MAXIMUM_THREADS=1 python3 -B independent_check.py
```

Original proof/audit bytes, paper-check extracts, portable scripts, successful outputs and compact provenance form the permanent replay packet. No extra §105 evidence tree is duplicated: its original proof/audit/correction/provenance are referenced at their existing published paths and pinned hashes. The original construction and audit were sequential separate Codex executions of the same model family; this is not a model-diversity or consensus claim. This serial preparation adds rendering and reproducibility plumbing, not another independent review. Existing attribution and license notices remain in force.

### 106.8. Exact target for Requests #1126 and the open coherent problem

The request is **`the-omega-institute/trureturing-requests#1126`**, at [this exact issue](https://github.com/the-omega-institute/trureturing-requests/issues/1126), inherited from §105. The proposed source target is **§106 of `docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_II.md`**, source ID **`jacobi-kms-active-label-cutoff-continuation-ii`**, atomizer **`generic-v1`**. The new scoped formalization targets are Lemma 106.1 (exact center and normalized score/tail bounds), Theorem 106.2 (all-postprocessing PVM risk with full continuum and actual cuts), Proposition 106.3 (admissible quadratic tie and strict quartic split), Corollary 106.4 (joint crossing, marginal switch and strict two-cost gap), and Corollary 106.5 (quadratic-recentering obstruction and exact-center restoration). They correspond respectively to author-proof equations (7)–(13), (14)–(15), (16)–(20), (21)–(25), and (26) plus the exact-center conclusion. No atom ID is invented before ingestion.

These ordinary mathematical proofs and finite replays do not constitute Lean/kernel coverage, a frozen theorem, official acceptance or closure of Requests #1126. In particular, even the fixed-measurement claims above remain to be formally verified there. Separately, the unrestricted scientific target remains the coherent all-effects risk/exponent with every original whole-row cost and worst actual cut-null rejection: the sharp coefficient and its existence for each fixed $C,D$, matching coherent achievability to §105's converse, optimal multivariate witness/depth, and unrestricted least-favorable whole-power mixture support. The genuine quantum-mixture spectral object in Theorem 103.1 remains the relevant all-effects criterion. Neither the measured Gaussian law nor its marginal label ranking evaluates it.

All parameters are fixed before the copy limit. No exchanged $m,C$ limits, growing depth/width, independently refitted recovery map, unique unrestricted label or worldwide priority claim is supplied. §105 and its correction retain their exact prior bytes and scope; §106 adds the fixed-measurement result and makes the finer centering requirement explicit.

## 追加锚（本行以下为增补区）

## 107. Finite-critical error laws for rotated Schur readouts

This addition is based on immutable Theory revision `307658b0a57b45aeb397a3619837766bea533645`. It renders the [completed author proof](../../../replay/jacobi-107/proof.txt) and the separately derived [approving audit](../../../replay/jacobi-107/audit.txt). At every fixed finite rotation parameter and positive finite critical scale it evaluates the optimum over **all randomized classical postprocessings of that specified PVM**, with the full physical continuum and every original separate cost. A sufficiently small fixed negative rotation strictly improves on the optimum over all null-axis postprocessings. The result supplies attainable effects for unrestricted testing; the unrestricted optimum remains outstanding. All prior bytes, including §106, retain their original attribution and scope.

### 107.1. Fixed faithful experiment, exact roots and actual costs

Retain the entire physical chart of §106.1, preceding-volume Proposition 2.1 and Continuation I (103.1)–(103.4), including all original smallness, faithful-interior and positive-bond restrictions. There is one connected zero-onsite Jacobi half-line reference $H_0$, at inverse temperature one, with hopping $t_{\rm ref}>0$ except $0<s_{\rm ref}<t_{\rm ref}$ on bond $(4,5)$. The retained inclusion $E$ starts at site $2$ and $O$ observes sites $1,2$. Every preparation uses the same analytic inverse branch on the four onsite and first-two-bond coordinates of the ordinary Gaussian Petz experiment

$$
\begin{gathered}
D_0=f_0(H_0),\quad B_0=E^*D_0E,\quad A_0=g_0(D_0)E g_0(B_0)^{-1},\\
C_W=f_0(H_0+W),\quad R_W=D_0+A_0(E^*C_WE-B_0)A_0^*,\\
\mathcal F(W)=(O^*C_WO,O^*R_WO),\qquad
f_0(x)=(1+e^x)^{-1},\quad g_0(x)=\sqrt{x(1-x)}.
\end{gathered}\tag{107.1}
$$

Work inside the same compact faithful interior subchart. The reference, interaction, temperature, retention, observation and recovery map are fixed; none is refitted to a label. The analytic physical realization is inherited, without asserting a numerically certified inverse radius. Orbital diagonal notation retains the spatial correlations and positive preparation bonds.

With natural logarithms and $(H,L)$ orbital order, use the parameters of (106.2):

$$
\begin{gathered}
V=p(1-p),\quad \alpha=p^2,\quad\beta=(1-p)^2,\quad
\delta=\beta-\alpha=1-2p>0,\quad\xi=\log(\beta/\alpha),\\
\theta=\log[p/(1-p)],\quad \rho=\operatorname{diag}(V,\beta,\alpha,V),\\
I_1(t)=\log(1-p+pe^t)-pt,\quad I_2(t)=\log[1+2V(\cosh t-1)],\\
I_1(a)=I_2(b)=I>0,\quad0<a<\xi,\quad b>0,\quad g_1=\xi-a,\quad g_2=\xi.
\end{gathered}\tag{107.2}
$$

Fix admissible finite $C>2,D>0$, put $S=C+D$, $s_1(c)=c,s_2(c)=c-1$, and retain **every** $c\in[C,S]$. Assume $h_m\to0$ and $\lambda_m=\sqrt m h_m^2\to\lambda\in(0,\infty)$. For all sufficiently large $m$, take the nearby exact roots, uniformly in $c$,

$$
\begin{gathered}
I_1(t_1)+\delta(\xi-t_1)\sin^2(ch_m)=I,\qquad
I_2(t_2)+\delta\xi\sin^2((c-1)h_m)=I,\\
q_1(t)=(1-p,\ell(\theta+t)),\quad q_2(t)=(\ell(-\theta+t),\ell(\theta+t)),\quad\ell(x)=(1+e^{-x})^{-1},\\
L_{j,c,m}=\operatorname{Rot}(-s_j(c)h_m)\operatorname{diag}q_j(t_j)
\operatorname{Rot}(-s_j(c)h_m)^{\mathsf T},\\
W_{j,c,m}=\mathcal F^{-1}(\operatorname{diag}(1-p,p),L_{j,c,m}),\quad
\tau_{j,c,m}=\operatorname{Dens}(L_{j,c,m}),\\
\operatorname{Dens}(L)=\det(I-L)\oplus[L-\det(L)I_2]\oplus\det L.
\end{gathered}\tag{107.3}
$$

Thus every full-density entropy $D(\rho\Vert\tau_{j,c,m})$ is **exactly** $I$. The implicit-function theorem gives $t_1=a+O(h_m^2)$ and $t_2=b+O(h_m^2)$ uniformly. The complete ordered eigenmass vectors, with $g_1(t)=\xi-t,g_2(t)=\xi$, are

$$
\begin{gathered}
Q_1^{\rm eig}(t)=(V,\beta,\alpha e^t,Ve^t)/Z_1(t),\quad Z_1(t)=1-p+pe^t,\\
Q_2^{\rm eig}(t)=(Ve^{-t},\beta,\alpha,Ve^t)/Z_2(t),\quad Z_2(t)=1+2V(\cosh t-1),\\
Q_j^{\rm eig}=(u_j,B_j,A_j,w_j),\quad B_j>A_j>0,\quad B_jA_j=u_jw_j.
\end{gathered}\tag{107.4}
$$

Use **one** physical cut $N_m$ for the reference and every preparation, delete $(N_m,N_m+1)$ and recompute (107.1) with the cut reference and retained compression. The actual states obey exactly the inherited estimates (106.4): $e^{-KB_m}\tau_{j,c,m}\preceq\widehat\tau_{j,c,m}\preceq e^{KB_m}\tau_{j,c,m}$ and $\eta_m:=\sup_{j,c}D_{\rm tr}(\widehat\rho_{j,c,m}^{\otimes m},\rho^{\otimes m})\le K\sqrt mB_m=o(1)$, with $B_m=o(m^{-1/2})$. The sufficient logarithmic cut in §106.1 still applies. Actual cut nulls may differ; $mB_m\to0$ is unnecessary. Here $B_m=o(|h_m|)$, preserving the inherited leading nonzero commutators. No vacuum or double sector is removed.

For fixed finite $q\in\mathbb R$, use the particle-pattern/Schur/number PVM of Continuation I §92.4, now with number axis at angle $-qh_m$ as in Theorem 103.2. Write its physical projections as $\Pi^{(q)}_{m,y}$ and allow every $T_m(t)=\sum_y t(y)\Pi^{(q)}_{m,y}$ with $0\le t(y)\le1$. Define $\pi_{q,m}(R_1,R_2)$ as the infimum of $\sup_{j,c}\operatorname{Tr}\widehat\rho_{j,c,m}^{\otimes m}(I-T_m)$ subject to $\operatorname{Tr}\widehat\tau_{j,c,m}^{\otimes m}T_m\le e^{-R_j}$ for **each** $j,c$. One original label is used for the whole $m$-copy row. Costs are never summed over labels or imposed on powers of a one-copy mixture. Set $R_j=mI+\sqrt m x_j$ for fixed finite real $x_1,x_2$.

Retain the loss already introduced in Continuation I (103.8), with continuous endpoint conventions:

$$
\begin{gathered}
K_g=1-e^{-g},\quad Z_g=e^g+e^{-g}-2,\quad H(t)=-t\log t-(1-t)\log(1-t),\\
\Phi(A,z)=\max_{0\le x\le A}\{x(1+\log(z/x))+AH(x/A)\},\quad\Phi(0,z)=\Phi(A,0)=0,\\
\ell_g(q;s)=g(s^2-q^2)-K_g(s-q)^2+\Phi(q^2,Z_g(s-q)^2),\\
H_j(q)=\max_{c\in[C,S]}\ell_{g_j}(q;s_j(c)).
\end{gathered}\tag{107.5}
$$

Here $H_j(q)$ denotes a loss supremum, not a Hamiltonian or entropy. For arbitrary $q$ the full interval maximum is retained. All parameters and the finite axis are fixed before the copy limit.

### 107.2. Exact rotated counts and the saddle with its proper baseline

**Lemma 107.1 (Full rotated occupation law and uniform spin correction).** For an individual pattern with $n_0$ vacuum, $l$ single and $n_2$ double slots, put $d=l-2r$, $v_{l,r}=\binom lr-\binom l{r-1}$. If $M=\left(\begin{smallmatrix}b'&x\\\overline x&a'\end{smallmatrix}\right)$ is the middle block in the measured axis, its exact outcome probability is

$$
u^{n_0}w^{n_2}v_{l,r}(\det M)^rF_{d,k}(M),\qquad
F_{d,k}(M)=\sum_{i=0}^{\min(k,d-k)}\binom{d-k}{i}\binom ki
(b')^{d-k-i}(a')^{k-i}|x|^{2i}.
\tag{107.6}
$$

Under the normalized uncut measured null law $P_m$, exactly

$$
N=(n_0,r+d-k,r+k,n_2)\sim\operatorname{Multinomial}(m;P^{q,h_m}),\quad
P^{q,h}=(V,\beta-\delta\sin^2(qh),\alpha+\delta\sin^2(qh),V).
\tag{107.7}
$$

Let $T=dh_m^2$. On one common typical event,

$$
d=m\delta+O_{P_m}(\sqrt m)+O_{P_m}(1),\quad
T/\sqrt m\to\delta\lambda,\quad k/T\to q^2,\quad\log(d+1)/T\to0.
\tag{107.8}
$$

For middle eigenvalues $B>A>0$, gap $g=\log(B/A)$ and relative angle $wh_m$, uniformly over bounded $w$ and compact positive gap intervals,

$$
\frac{\log F_{d,k}(M)-(d-k)\log B-k\log A}{T}
\xrightarrow{P_m}-K_gw^2+\Phi(q^2,Z_gw^2).
\tag{107.9}
$$

*Proof.* Pairing words with $i$ swaps in each direction in the normalized symmetric $k$-vector gives (107.6). Aggregation of patterns multiplies every hypothesis by the same $m!/(n_0!l!n_2!)$; scalar sectors, determinants and Schur multiplicities remain present. Completeness of the Schur decomposition gives the character identity $\sum_r v_{l,r}(\det M)^rz^r\sum_k F_{l-2r,k}(M)z^k=(b'+za')^l$. Equivalently, summing at fixed total low occupation $r+k$ gives its entire measured-axis occupation eigenspace. Including the scalar patterns proves (107.7); no independence of full Schur outcomes is asserted.

The Schur degree marginal is axis independent. In the null-axis conditional thermal spin state, $N_0=d/2-J_z$ has truncated geometric ratio $e^{-\xi}$ and uniformly bounded first two moments. The original counts give the first assertion in (107.8). Since the symmetrized $J_z,J_x$ covariance vanishes and $EJ_x^2=(d/2+dEN_0-EN_0^2)/2$, rotation yields $E[k\mid d]=d\sin^2(qh_m)+\cos(2qh_m)EN_0$ and $\operatorname{Var}(k\mid d)=O_q(1+dh_m^2)$. Thus (107.8) follows from $T\sim\delta\lambda\sqrt m\to\infty$; for $q=0$ the stronger $k=O_{P_m}(1)$ holds.

Factor $F=(b')^{d-k}(a')^k\sum_i\binom{d-k}{i}\binom ki\zeta^i$, where $b'=B[1-K_g\sin^2(wh_m)]$ and $\zeta=|x|^2/(b'a')$, so $\zeta/h_m^2\to Z_gw^2$ uniformly. For $x=i/T$, Stirling and falling-factor estimates give the log summand divided by $T$ as $x(1+\log(z/x))+(k/T)H(i/k)+o(1)$, with uniform error $O(\log(d+1)/T+k^2/(dT))=o(1)$. The log number of summands is $o(T)$, giving $\Phi$ by maximization. At $z=0$ the sum equals one. Monotonicity, a finite $z$ grid and continuity extend convergence through $z=0$ and every alignment $s_j(c)=q$; the variational upper bound handles $q=0$. Finally $(d-k)\log(b'/B)/T\to-K_gw^2$ and $k\log(a'/A)/T=o_{P_m}(1)$, proving (107.9).

For $A,z>0$ the optimizer satisfies $x^2=z(A-x)$ and $\Phi(A,z)=x+A\log[A/(A-x)]$. At $A=q^2,z=Z_\xi q^2$ this gives $x=K_\xi q^2$ and

$$
-K_\xi q^2+\Phi(q^2,Z_\xi q^2)=\xi q^2.
\tag{107.10}
$$

This is the null correction **relative to $\beta^{d-k}\alpha^k$**. Relative to $\beta^d$ there is the additional $-\xi q^2$, making the correction zero. Keeping these baselines distinct is essential. $\square$

### 107.3. Retaining the joint Gaussian fluctuation at finite critical scale

**Lemma 107.2 (Continuum-uniform critical score).** Let $Q_{j,c,m}$ be the normalized uncut PVM laws and $\mathcal L_{j,c,m}=\log(P_m/Q_{j,c,m})$. There are common scores $W_m=(W_{1,m},W_{2,m})\Rightarrow Z\sim N(0,\Sigma)$ with

$$
\Sigma=V\begin{pmatrix}a^2&ab\\ab&2b^2\end{pmatrix},\quad
\det\Sigma=V^2a^2b^2>0,\qquad
\sup_{j,c}\left|\frac{\mathcal L_{j,c,m}-mI}{\sqrt m}-W_{j,m}
+\delta\lambda_m\ell_{g_j}(q;s_j(c))\right|\xrightarrow{P_m}0.
\tag{107.11}
$$

*Proof.* Put $P=(V,\beta,\alpha,V)$ and $\mathcal B_{j,c,m}=\sum_vN_v\log[P_v/Q^{\rm eig}_{j,v}(t_j)]$. Exact scalar, determinant and multiplicity cancellation in (107.6), followed by (107.9)–(107.10), gives uniformly

$$
\begin{aligned}
\mathcal L_{j,c,m}&=\mathcal B_{j,c,m}
+T[\xi q^2+K_{g_j}(s_j(c)-q)^2-\Phi(q^2,Z_{g_j}(s_j(c)-q)^2)]+o_{P_m}(\sqrt m),\\
\frac{E\mathcal B_{j,c,m}}m
&=I_j(t_j)-\delta[\xi-g_j(t_j)]\sin^2(qh_m)\\
&=I-\delta[g_js_j(c)^2+(\xi-g_j)q^2]h_m^2+O(h_m^4).
\end{aligned}\tag{107.12}
$$

The mean uses the **exact roots before expansion**. The high-minus-low score is $\xi-g_j(t_j)$, so the rotated mean correction is $-\delta t_1\sin^2(qh_m)$ on branch 1 and zero on branch 2. Uniformly $g_j(t_j)=g_j+O(h_m^2)$, and $mh_m^4=O(1)=o(\sqrt m)$. Replacing $T$ by $m\delta h_m^2$ changes the displayed score by $O_{P_m}(1)$.

Let $f_j^*(v)=\log[P_v/Q^{\rm eig}_{j,v}(a)]$ on branch 1 and use $b$ on branch 2. Define $W_{j,m}=m^{-1/2}\sum_v(N_v-mP_v^{q,h_m})f_j^*(v)$. The exact multinomial marginal (107.7) gives a bounded triangular-array joint CLT. At zero angle its centered scores are $-a(X_L-p)$ and $-b(X_H+X_L-1)$ for independent $X_H\sim\operatorname{Bernoulli}(1-p)$, $X_L\sim\operatorname{Bernoulli}(p)$, yielding $\Sigma$. The moving tilt scores differ by $O(h_m^2)$ uniformly in $c$, and centered counts divided by $\sqrt m$ are tight. Thus the centered baseline is $W_{j,m}+o_{P_m}(1)$. The deterministic sign in (107.11) follows from

$$
-gs^2-(\xi-g)q^2+\xi q^2+K_g(s-q)^2-\Phi(q^2,Z_g(s-q)^2)
=-\ell_g(q;s).
\tag{107.13}
$$

This retains the $O_{P_m}(\sqrt m)$ fluctuation discarded in the supercritical (103.11); it is not obtained by substituting finite $\lambda$ in that theorem. $\square$

### 107.4. Matching risk over every postprocessing and a feasible physical projection

**Theorem 107.3 (Finite-critical optimum for each fixed rotated PVM).** Under §107.1, for every fixed finite $q,x_1,x_2$ and $0<\lambda<\infty$, define $\Gamma(y_1,y_2)=\Pr\{Z_1\le y_1\text{ or }Z_2\le y_2\}$ using (107.11). Then

$$
\pi_{q,m}(mI+\sqrt m x_1,mI+\sqrt m x_2)
\longrightarrow\Gamma(x_1+\lambda\delta H_1(q),x_2+\lambda\delta H_2(q)).
\tag{107.14}
$$

The explicit physical accepting projection

$$
T^{\rm acc}_{q,m}=\sum_{y:\ \mathcal L_{j,c,m}(y)\ge R_j+KmB_m+2\log(m+1)\ \forall j,c}
\Pi^{(q)}_{m,y}
\tag{107.15}
$$

has every actual cut whole-row cost at most $e^{-R_j}/(m+1)^2$ and worst actual cut-null rejection converging to (107.14).

*Proof.* Uncut, accept iff every score is at least $R_j$. Continuity in $c$ on the compact interval makes the conjunction measurable. For **each** label, change of measure gives $Q_{j,c,m}(\mathrm{accept})=E_{P_m}[e^{-\mathcal L_{j,c,m}}1_{\mathrm{accept}}]\le e^{-R_j}$, without a continuum cardinality penalty. By (107.11), $(\inf_c\mathcal L_{j,c,m}-mI)/\sqrt m=W_{j,m}-\delta\lambda_mH_j(q)+o_{P_m}(1)$. The nonsingular Gaussian has zero boundary mass, giving the upper bound.

Conversely choose a maximizer $c_j$ of each compact branch loss. Any randomized feasible postprocessing $t$ satisfies $E_{P_m}[t1_{\{\mathcal L_{j,c_j,m}<R_j-\gamma_m\}}]\le e^{-\gamma_m}$, where $\gamma_m\to\infty$ and $\gamma_m=o(\sqrt m)$. The union of these **two** events gives a lower bound on rejection equal to its null probability minus $2e^{-\gamma_m}$. The same joint CLT proves the matching lower bound for all postprocessings.

Writing $\pi^{\rm uncut}_{q,m}$ for the uncut optimum, tensor Loewner order and uniform null trace distance give

$$
\begin{aligned}
\pi^{\rm uncut}_{q,m}(R_1-KmB_m,R_2-KmB_m)-\eta_m
&\le\pi_{q,m}(R_1,R_2)\\
&\le\pi^{\rm uncut}_{q,m}(R_1+KmB_m,R_2+KmB_m)+\eta_m.
\end{aligned}\tag{107.16}
$$

Indeed cut feasibility implies uncut cost at most $e^{KmB_m-R_j}$, and uncut feasibility at $R_j+KmB_m$ implies actual cut feasibility at $R_j$. Both $K\sqrt mB_m$ and $\eta_m$ vanish; bracketing shifted normalized thresholds proves (107.14). The additional $2\log(m+1)$ in (107.15) gives its claimed exact actual costs, while the entire threshold slack is $o(\sqrt m)$. The same trace bound transfers rejection to each actual cut null and hence their worst case. $\square$

### 107.5. Strict improvement over the null-axis optimum

**Corollary 107.4 (One fixed negative axis strictly improves both branches).** There exist $q_*<0$ and $a_*>0$, depending only on the fixed physical parameters and continuum interval, such that for every fixed $q\in(q_*,0)$,

$$
H_j(q)\le H_j(0)-a_*|q|<H_j(0),\quad j=1,2,\qquad
H_1(0)=(g_1-K_{g_1})S^2,\quad H_2(0)=(g_2-K_{g_2})(S-1)^2.
\tag{107.17}
$$

For each fixed finite $x_1,x_2$ and each fixed positive finite $\lambda$, the projection (107.15) eventually has strictly smaller worst actual cut-null rejection than the optimum over **all** null-axis-PVM postprocessings at the identical physical budgets. The same fixed negative $q$ works pointwise for all these pairs and scales. No uniform positive gap or common finite-$m$ cutoff over unbounded thresholds or $\lambda\downarrow0$ is asserted.

*Proof.* For $0<A\le e^{-1}$ and $0\le z\le M$, the variational formula gives $0\le\Phi(A,z)\le A[1+\log\max(1,M)+\log(1/A)+\log2]$. Consequently, uniformly on the two bounded positive $s$ intervals,

$$
\ell_g(q;s)-\ell_g(0;s)
=2K_gsq-(g+K_g)q^2+\Phi(q^2,Z_g(s-q)^2)
=2K_gsq+o(|q|).
\tag{107.18}
$$

Since $s\ge C-1>0$ and both gaps are positive, choose $a_*=(C-1)\min_jK_{g_j}>0$ and then a sufficiently small negative interval. Every loss decreases by at least $a_*|q|$; taking maxima proves (107.17), without assuming fixed maximizers or endpoint maximization for arbitrary $q$. The sign agrees with §95 after its convention change $v=-q$.

The Gaussian union probability is strictly increasing in each finite coordinate: its first partial derivative is the positive $Z_1$ marginal density times $\Pr\{Z_2>y_2\mid Z_1=y_1\}>0$, and similarly for the second. Thus (107.17) and $\lambda\delta>0$ give a strictly positive limiting risk gap. Theorem 107.3 at $q=0$ matches the entire null-axis postprocessing class, while (107.15) attains the smaller rotated limit, proving eventual strict superiority. For common budgets the continuous strictly increasing profile $x\mapsto\Gamma(x+\lambda\delta H_1(q),x+\lambda\delta H_2(q))$ has a unique crossing for every $0<\varepsilon<1$; its rotated crossing is strictly larger, giving a strict square-root common-exponent improvement. $\square$

### 107.6. Credit, evidence and exact Requests #1126 targets

The native antecedents are Continuation I §§95–96 (rotated readout, saddle, loss and supercritical strict gain), **Theorem 103.2 in subsection 103.3** (uniform physical-continuum coefficient), and §106 here (null-axis exact centers and joint Gaussian law). Subsection 103.2 instead contains **Theorem 103.1**, the genuine all-effects quantum-mixture spectral criterion; measured scores do not evaluate that quantum spectrum. The all-effects Theorems 89.1 and 90.1 concern a different diagonal/coherent pair, and §105 is a supercritical converse. The addition here is the retained-fluctuation, finite-positive-critical law for the exactly entropy-tied positive-width two-coherent physical continuum and its operational comparison with the full null-axis postprocessing class. Established Schur algebra, information-spectrum change of measure, CLT/Gaussian crossings, binary second-order testing and Petz physics retain prior attribution.

The [literature receipts](../../../replay/jacobi-107/literature-receipts.json) preserve the author's bounded checks, principally six primary arXiv abstract/version records, and explicitly record unsuccessful or irrelevant broader searches. The inherited primary extracts remain at the §106 packet's [existing citation path](../../../replay/jacobi-106/citation-extracts.txt). This preparation makes no new literature or worldwide priority claim. The original construction and independent audit are separate sequential Codex executions of the same model family; the audit imports no author code. They are not Pro, model-diversity consensus, formal verification or official acceptance. This preparation supplies rendering and portable replay plumbing, not a further independent mathematical review. Existing authorship and license notices remain in force.

The [portable author replay](../../../replay/jacobi-107/replay.py) passed **3,747** checks: **3,346 exact rational**, **397 numerical** and **4 immutable-source checks**. The [portable independent replay](../../../replay/jacobi-107/independent_check.py) passed **2,451**: **2,272 exact rational**, **128 high-precision**, **46 asymptotic numerical** and **5 source/proof checks**. Only immutable-source pin/path plumbing changes; mathematical functions and checks are preserved. The [provenance](../../../replay/jacobi-107/provenance.json), [replay receipt](../../../replay/jacobi-107/replay-receipt.json) and [manifest](../../../replay/jacobi-107/manifest.json) distinguish original evidence from preparation. All mathematical output fields match the supplied runs; finite algebra and rounded decimal checks supplement the analytic proofs, without certifying uniform asymptotics or a physical inverse-chart radius.

For the algebraic fixture $p=.4,a=.02,C=5,D=.75,q=-.05,\lambda=.003$, $x_1=-.2a\sqrt V,x_2=-.1b\sqrt{2V}$, both programs give null-axis rejection $0.7281317005348962084\ldots$, rotated rejection $0.7223558295525427858\ldots$, and strict gap $0.00577587098235342260885\ldots$. General $q$ retains the full maxima (107.5). Run from `replay/jacobi-107/` in a Theory checkout, or set `JACOBI_THEORY_REPO` to an existing checkout containing the pinned objects:

```sh
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  VECLIB_MAXIMUM_THREADS=1 python3 -B replay.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  VECLIB_MAXIMUM_THREADS=1 python3 -B independent_check.py
```

The exact request is [**`the-omega-institute/trureturing-requests#1126`**](https://github.com/the-omega-institute/trureturing-requests/issues/1126). The proposed source target is **§107 of `docs/develop/theory/JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_II.md`**, source ID **`jacobi-kms-active-label-cutoff-continuation-ii`**, atomizer **`generic-v1`**. Its four new formalization targets are **Lemma 107.1**, exact full rotated multinomial law, conditional concentration and uniform ordered-baseline saddle, (107.6)–(107.10), corresponding to author-proof (10)–(19); **Lemma 107.2**, retained joint Gaussian and full continuum score with exact-root centering, (107.11)–(107.13), author (20)–(23); **Theorem 107.3**, all-postprocessing matching risk, actual-cut transport and explicit original-budget projection, (107.14)–(107.16), author (8), (24)–(27); and **Corollary 107.4**, strict two-branch loss decrease and eventual operational/common-exponent improvement, (107.17)–(107.18) and the crossing conclusion, author (9), (28)–(30) and §7. Each target retains every hypothesis of §107.1. No atom ID is assigned before actual ingestion.

These ordinary proofs and replays do not provide Lean/kernel coverage, frozen status, Requests acceptance or closure. The unrestricted coherent critical risk/exponent, optimality over all or $m$-dependent axes, unrestricted whole-power least-favorable support, and matching coherent achievability to §105 remain open here. No growing $C,D,q$, exchanged copy/width limits, all-budget uniform rate or independent $\lambda=0$ novelty claim is supplied. Publication remains the owner's decision.

## 追加锚（本行以下为增补区）

