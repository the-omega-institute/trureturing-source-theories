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


## 108. Stationary joins and three-endpoint activity

**theorem 108.1 (stationary joins and three-endpoint activity).** For the exact noncommuting Jacobi–KMS family and same physical cut of §§103–105, optimizing the stationary join strength and depth gives the sharp supremum of the third-label angular gain at each fixed allowed weight. A finite tree of three original labels strictly improves the optimized pair and every midpoint-depth converse at the prescribed weight for every fixed $D>0$ and sufficiently large fixed $C$. Every fixed finite binary geometric-mean tree has a leading large-$C$ coefficient optimized by the three stated endpoint labels. Tensor powers of the synthetic means are dominated at each length by genuine whole-power mixtures of the original states.

Proof. The original inverse chart, physical cutoff and grouped tensor-power hypotheses are retained. Section 105 established the three-label advantage at midpoint joins. This section derives the free-strength stationary optimum and finite-tree activity.

```text
WEAK STATIONARY JOINS IMPROVE THE ORIGINAL THREE-LABEL JACOBI CONVERSE
AND A CONSTRAINED THREE-ENDPOINT ACTIVITY THEOREM

Author: this Codex research execution, 12 December 2026.
Read-only Theory pin: 950ce6e54f90a05788e8df8ed781229806f4fcd2.
Canonical checkout: /Users/macstudio/omega/trureturing-source-theories.
Every source read was by exact git show; no repository changes, new checkout,
Lean, Oracle, or additional agent dispatch were used.

0. Result and comparison with the actual pinned antecedents

The premise that three labels can beat the pair envelope is ALREADY proved
in pinned Continuation II, Section 105. It is not a new claim of this work.
Sections 106 and 107 treat exact centers and measured critical risk, not
optimization of the stationary mean iteration. The new statements here are:

(i) An explicit sharp supremum of the third-label angular gain over every
finite depth and every stationary join strength, at fixed 0<w<=1/2. It is
strictly greater than the best midpoint-depth gain. In particular it gives
a finite three-original-label converse that, for sufficiently large fixed
C and every fixed D>0, strictly improves BOTH (104.5) and every midpoint
depth of Section 105 at that section's prescribed weight w_*.

(ii) For every fixed finite binary geometric-mean tree, the leading
large-C coefficient is optimized using just the three labels
(1,C+D), (2,C), (2,C+D). Every low-gap/branch-1 leaf has positive activity
coefficient. Thus only branch 2 can require both endpoints in this class.
A one-branch finite tree cannot give a positive M_m-scale loss at all.
These are constrained witness/activity results, not an unrestricted
least-favorable whole-power mixture support theorem.

The finite-tree operators below are synthetic, generally unnormalized
comparison operators. Their tensor powers are dominated by genuine convex
mixtures of whole powers of the ORIGINAL states, at EVERY tensor length.
Thus their converse is valid for all coherent physical effects. No
one-copy-average power replaces a mixture of whole powers.

1. Literal physical hypotheses, exact roots, and unaltered cut

Retain ALL hypotheses of preceding-volume Proposition 2.1 and Continuation I
(103.1)-(103.4), (104.1)-(104.3). In particular the inverse temperature is
one. The reference H_0 is the same connected zero-onsite Jacobi half-line:
positive sufficiently small hopping t_ref, with 0<s_ref<t_ref on (4,5), in
the prescribed smallness order. E retains sites 2,3,...; O observes physical
sites 1,2. The allowed perturbations W use precisely the original four onsite
and first-two-bond coordinates in a single faithful interior inverse chart.
With f_0(x)=(1+exp(x))^{-1} and g_0(x)=sqrt(x(1-x)), the reference and map are

 D_0=f_0(H_0), B_0=E*D_0E,
 A_0=g_0(D_0) E g_0(B_0)^{-1},
 R_W=D_0+A_0(E*f_0(H_0+W)E-B_0)A_0*,
 F(W)=(O*f_0(H_0+W)O, O*R_W O).

This is the actual ordinary Petz return; it is not a fitted recovery.
Here and below the star on a map denotes its adjoint. Use the fixed (H,L)
orbital order. Define

 V=p(1-p), alpha=p^2, beta_p=(1-p)^2, delta=1-2p>0,
 xi=2 log((1-p)/p), theta=log(p/(1-p)),
 K=diag(1-p,p), rho=diag(V,beta_p,alpha,V),
 I_1(x)=log(1-p+p exp(x))-px,
 I_2(x)=log(1+2V(cosh(x)-1)),
 I_1(a)=I_2(b)=I>0, 0<a<xi,
 u=(xi-a)/2, v=xi/2, d=v-u>0.                         (1)

The parameters must be source-admissible; arbitrary numerical u,v are not
asserted realizable. All subsequent theorems hold for EVERY such u,v.

Fix finite D>0 and sufficiently large finite C>2. Let h_m -> 0,
sqrt(m) h_m^2 -> infinity and M_m=m h_m^2. For c in [C,C+D] set
s_1(c)=c, s_2(c)=c-1, and use the EXACT nearby roots

 I_1(t_1)+delta(xi-t_1)sin^2(c h_m)=I,
 I_2(t_2)+delta xi sin^2((c-1)h_m)=I.                 (2)

Let ell(x)=(1+exp(-x))^{-1},
q_1(t)=(1-p,ell(theta+t)), q_2(t)=(ell(-theta+t),ell(theta+t)),

 L_{j,c,m}=Rot(-s_j(c)h_m) diag(q_j(t_j)) Rot(-s_j(c)h_m)^T,
 W_{j,c,m}=F^{-1}(K,L_{j,c,m}),
 tau_{j,c,m}=Dens(L_{j,c,m}),
 Dens(L)=det(1-L) direct-sum [L-det(L)1_2] direct-sum det(L). (3)

In their own axes the four masses are
(V,beta_p,alpha exp(t_1),V exp(t_1))/Z_1(t_1), and
(V exp(-t_2),beta_p,alpha,V exp(t_2))/Z_2(t_2), respectively.
Thus every full-density entropy D(rho||tau_{j,c,m}) is EXACTLY I.
The half-gaps are u+O(h_m^2), v, uniformly at fixed C,D. Scalar sectors,
normalization, and the full two-dimensional middle block are retained.

Use EXACTLY the original common bond deletion (N_m,N_m+1) in H_0 and EVERY
H_0+W. Recompute the ordinary Petz map with that cut reference and retained
compression. Denote the actual cut nulls and alternatives by rhohat_lambda,m
and tauhat_lambda,m. For the original B_m=o(m^{-1/2}), the inherited bounds are

 exp(-K_0 B_m) tau_lambda,m <= tauhat_lambda,m
                         <= exp(K_0 B_m) tau_lambda,m,
 sup_lambda D_tr(rhohat_lambda,m^{tensor m},rho^{tensor m})
                  <= K_0 sqrt(m) B_m = eta_m -> 0.             (4)

No cut is reselected in this argument. The existing sufficient contour rule
N_m-4-log(m)/(2 kappa) -> infinity may be used as in the source. Only its
stated B_m condition is needed. In particular m B_m=o(sqrt(m))=o(M_m), and
B_m=o(|h_m|). The original correlations and nonzero leading commutators
survive. Distinct endpoint labels of branch 2 also have different axes when
D>0, with nonzero leading commutator. The nulls after cutting need not agree.

H_m^epsilon(C,D) is precisely the original all-effects exponent: all effects
0<=T<=1 with EVERY cost Tr(tauhat_lambda,m^{tensor m} T)<=exp(-R), and
sup_lambda Tr(rhohat_lambda,m^{tensor m}(1-T))<=epsilon.
Fix 0<epsilon<1. A label is fixed on the entire row.

2. General stationary loop: exact whole-power budget and angular gain

For positive matrices X,Y let X#_qY=X^{1/2}(X^{-1/2}YX^{-1/2})^qX^{1/2}.
Fix 0<w<1, and a join strength 0<t<1. Define

 H=u+wd, z=sinh(wd)/sinh(d) * sinh(v)/sinh(H),
 beta_t=tw/(1-w+tw), r_t=(1-t)(1-w)/(1-w+tw),
 chi_t=sinh((1-t)wd)/sinh(wd)
                    * sinh((1-w)d)/sinh((1-w+tw)d).           (5)

Write A_m=tau_{1,C+D,m}, B_m^lab=tau_{2,C,m},
E_m=tau_{2,C+D,m}. Do not confuse B_m^lab with cutoff error B_m. Set

 S_0=A_m#_w E_m,
 S_{n+1}=(S_n#_t A_m)#_{beta_t} B_m^lab, n>=0.                (6)

Every n below is a fixed FINITE integer. For every tensor length l>=1,

 S_n^{tensor l} <= (1-w) A_m^{tensor l}
       +w(1-r_t^n)(B_m^lab)^{tensor l}+w r_t^n E_m^{tensor l}. (7)

Proof. The mean is tensor multiplicative and obeys X#_qY<=(1-q)X+qY.
Apply this inequality at every node on the l-copy carrier, not just on one
copy. Each cycle retains r_t of the old coefficients and adds
((1-beta_t)t,beta_t,0). The identities
r_t(1-w)+(1-beta_t)t=1-w and r_t w+beta_t=w give (7) by induction.
All three coefficients are positive for n>=1. Tracing (7) against any
positive effect transfers the three original costs to S_n^{tensor m}.
Neither the effect nor the original alternatives must commute. QED.

If E_m=B_m^lab, all iterates are A_m#_w B_m^lab EXACTLY. Indeed along the
same positive geodesic G_s=A#_sB,
G_s#_qG_t=G_{(1-q)s+qt}, by congruence reduction to powers of A^{-1/2}BA^{-1/2}.
The outer geodesic coordinate is (1-beta_t)(1-t)w+beta_t=w.

For determinant-one middle blocks of half-gaps x,y, the first-order output
axis of a mean at weight q is (1-z_0)s+z_0 k, where

 z_0=[sinh(q(y-x))/sinh(y-x)] sinh(y)/sinh((1-q)x+qy).       (8)

This follows from the exact 2 by 2 Cayley-Hamilton formula

 X#_qY=[sinh((1-q)L)/sinh L]X+[sinh(qL)/sinh L]Y,
 L=arcosh(Tr(X^{-1}Y)/2).                                  (9)

All apparent zero-gap singularities have their continuous values.
The limiting half-gap in one loop is H -> J=u+(1-t)wd -> H.
Applying (8) at the two joins shows that the retained old-axis derivative
is exactly chi_t in (5). Thus changing only E's offset by D changes the
root axis by z chi_t^n D. Its arithmetic whole-row weight is w r_t^n.
Put

 e_{n,t}=wv r_t^n-Hz chi_t^n.                              (10)

The midpoint case t=1/2 is precisely Section 105, including its r,chi and e_n.
Strict convexity of sinh gives 0<chi_t<r_t<1. In addition

 Hz-wv = [sinh u sinh v/sinh d]
       * [(1-w)f(u)+w f(v)-f(H)] >0, f(x)=x coth x,          (11)

because f''(x)=2 csch^2(x)(x coth x-1)>0. Denote Acal=Hz/(wv)>1.

3. Sharp optimization over stationary strengths AND depths

THEOREM A. For fixed 0<u<v and 0<w<=1/2, define

 lambda_w=w(1-w)d[coth(wd)+coth((1-w)d)]>1,
 L_* = log(lambda_w Acal)/(lambda_w-1),
 E_* = wv(1-1/lambda_w)(lambda_w Acal)^(-1/(lambda_w-1)).    (12)

Then

 sup {e_{n,t}: 0<t<1, n a finite nonnegative integer}=E_*>0. (13)

Every individual e_{n,t} is STRICTLY below E_*. The supremum is approached
by finite constructions: at integer depth N set

 r_N=exp(-L_*/N),
 t_N=(1-w)(1-r_N)/(1-w+w r_N),
 e_N=wv exp(-L_*)-Hz chi_{t_N}^N.                         (14)

There is an explicit error bound. With
 B_d=(sinh d/d)(coth d-1/d)>0, a_0=wd,

 0<E_*-e_N <= Hz exp(-lambda_w L_*)
                  [exp(B_d a_0 L_*^2/N)-1].               (15)

Hence to ensure e_N>E_*-sigma, for any sigma>0, it suffices to take a positive
integer

 N > B_d a_0 L_*^2 /
          log(1+sigma exp(lambda_w L_*)/(Hz)).              (16)

Proof. Write a_0=wd, b_0=(1-w)d and x=(1-t)a_0. Then

 r_t=(b_0/a_0)x/(d-x),
 chi_t=(sinh b_0/sinh a_0)sinh x/sinh(d-x).

As x increases from 0 to a_0, r and chi increase from 0 to 1. Their
logarithmic differential ratio is

 lambda(x)=d log chi/d log r
   = x(d-x)/d [coth x+coth(d-x)]
   = (sinh d/d)[x/sinh x][(d-x)/sinh(d-x)].                (17)

Let k(x)=coth x-1/x. It is strictly increasing since
k'(x)=1/x^2-csch^2 x>0, and k(0+)=0. Therefore

 d log lambda(x)/dx = k(d-x)-k(x)>0  for 0<x<d/2.          (18)

Because a_0<=d/2, lambda(x)<lambda(a_0)=lambda_w for every x<a_0.
Also lambda_w=(1-w)f(wd)+w f((1-w)d)>1, since f(y)>1 for y>0.
Integration from x to a_0 gives the strict bound

 log chi_t > lambda_w log r_t, equivalently chi_t>r_t^{lambda_w}. (19)

For n>=1 put L=-n log r_t>0. Then

 e_{n,t}<wv exp(-L)-Hz exp(-lambda_w L)=:g(L).

The derivative g'(L)=-wv exp(-L)+lambda_w Hz exp(-lambda_w L)
changes sign exactly once, at L_*. It is positive before and negative
after L_*. Its maximum is exactly (12). For n=0 the gain is wv-Hz<0.
This proves the upper bound and strictness in (13).

For (14), log r_N=-L_*/N. The corresponding x_N satisfies
x_N=r_N a_0 d/(b_0+a_0 r_N), so x_N -> a_0. Formula (17) yields
N log chi_{t_N} -> -lambda_w L_*; hence e_N -> E_*.
No physical m limit is involved in this scalar construction limit.

For the explicit bound note from (17)-(18) that
0<=lambda'(x)<=B_d on (0,a_0): both ratios y/sinh y are at most one,
and k(d-x)-k(x)<=k(d). Furthermore

 a_0-x_N=a_0 b_0(1-r_N)/(b_0+a_0 r_N)<=a_0 L_*/N.

Consequently Delta_N=N log chi_{t_N}+lambda_w L_*>0 obeys

 Delta_N=N integral_{x_N}^{a_0}(lambda_w-lambda(x)) d log r(x)
       <=B_d(a_0-x_N)L_*<=B_d a_0 L_*^2/N.

Since E_*-e_N=Hz exp(-lambda_w L_*)[exp(Delta_N)-1], (15)-(16)
follow. This also proves existence of a suitable fixed finite N without
using numerical evidence. QED.

COROLLARY A1 (strict gain over every midpoint depth). Put t_0=1/2,
r_0=r_{t_0}, chi_0=chi_{t_0}, and

 tau=log[Acal(1-chi_0)/(1-r_0)]/log(r_0/chi_0),
 n_mid=floor(tau)+1,
 E_mid=wv r_0^{n_mid}-Hz chi_0^{n_mid}.                     (20)

Then E_mid=max_{n>=0}e_{n,1/2}>0 and E_*>E_mid. If tau is an integer,
tau and tau+1 both maximize, so this convention is still valid.
Choose sigma=(E_*-E_mid)/2 in (16). The resulting finite N satisfies

 e_N>E_mid+(E_*-E_mid)/2>0.                               (21)

Proof. The sign of e_{n+1,1/2}-e_{n,1/2} is the sign of
Acal(1-chi_0)/(1-r_0) (chi_0/r_0)^n-1. Thus (20) gives a maximum.
Some finite n has positive gain because chi_0/r_0<1 and Acal>1.
It is attained at a finite n, and Theorem A is strict at that n.
Equations (15)-(16) prove (21). QED.

4. The full-density coefficient and its transfer to the actual physical test

For completeness here is a finite recurrence specifying the coefficient,
including its constant term; no spin-sector normalization is used.
For gaps x,y>0 and 0<q<1 put D_0=y-x, H_0=(1-q)x+qy and

 aa=sinh((1-q)D_0)/sinh D_0, bb=sinh(qD_0)/sinh D_0,
 aa'=((1-q)cosh((1-q)D_0)-aa cosh D_0)/sinh D_0,
 bb'=(q cosh(qD_0)-bb cosh D_0)/sinh D_0,
 z_0=bb sinh y/sinh H_0,
 T_0=-2 sinh x sinh y/sinh D_0
                       * (aa' cosh x+bb' cosh y)/sinh H_0,
 P_{x,y;q}=4(H_0 z_0-qy),
 Q_{x,y;q}=2qy-2H_0 z_0^2-T_0.                            (22)

The primes differentiate D_0 while q is fixed, just as (104.4); this is
not total differentiation of all gaps. At x=y the continuous values are
z_0=q, P=0, Q=2q(1-q)(x-sinh x cosh x). Formula (22) also applies when
y<x by its signed-gap continuation.

Represent a leaf by (half-gap,axis,defect coefficient)=(x,s,0), and define

 JOIN_q((x,s,K),(y,k,L))=
  ((1-q)x+qy, (1-z_0)s+z_0 k,
   (1-q)K+qL+P_{x,y;q}s(s-k)+Q_{x,y;q}(s-k)^2).            (23)

Start with (u,C+D,0), (v,C-1,0), (v,C+D-1,0), and perform (6).
Call its last coordinate K_{n,t}(C,D;w). Then exactly as a coefficient,

 I-D(rho||S_n)=delta K_{n,t}(C,D;w) h_m^2+O_{C,D,n,t,w}(h_m^4),
 K_{n,t}(C,D;w)=C[(D+1)P_w+4D e_{n,t}]+b_{n,t}(D;w),
 P_w=4(Hz-wv),
 b_{n,t}=K_{n,t}(0,D;w), using only formal offsets at C=0. (24)

Proof of (23)-(24). On determinant-one matrices X=diag(exp x,exp(-x)),
Y=Rot(omega)diag(exp y,exp(-y))Rot(omega)^T, (9) has
cosh L=cosh(y-x)+2 sinh x sinh y sin^2 omega.
Its positive log eigenvalue is H_0-T_0 omega^2+O(omega^4) and its axis
is z_0 omega+O(omega^3). If the null high axis relative to X is zeta,
the defect between its mean log and the weighted individual logs has
high-null diagonal entry

 (H_0-T_0 omega^2)cos(2zeta-2z_0 omega)
 -(1-q)x cos(2zeta)-qy cos(2zeta-2omega)
 =P_{x,y;q} zeta omega+Q_{x,y;q}omega^2
                                      +O((|zeta|+|omega|)^4).

Setting zeta=s h_m, omega=(s-k)h_m proves the local defect in (23).
Prior subtree defects telescope with weights (1-q),q, giving the rest.

To justify FULL-density cancellation let alpha_i be the arithmetic leaf
weights. Direct-sum compatibility makes the vacuum and double log entries
of S exactly sum_i alpha_i log tau_i. The determinant identity
det(X#_qY)=det(X)^{1-q}det(Y)^q does the same for the middle scalar log.
The remaining middle log defect is traceless. Thus

 I-D(rho||S)=Tr rho[log S-sum_i alpha_i log tau_i]
           =delta[log S-sum_i alpha_i log tau_i]_{HH}.       (25)

This uses the EXACT equality D(rho||tau_i)=I before any expansion.
At aligned axes that defect vanishes identically for arbitrary positive
gaps and masses. Analyticity and simultaneous angle reversal show that
the exact O(h_m^2) root/gap shifts in (2) change its diagonal defect only
at order h_m^4. Analyticity on the compact faithful chart gives a true
bounded remainder for each fixed finite tree.

For the affine identity remove the common angle -C h_m. With offsets q_i,
limiting gaps x_i, root gap H and root axis offset q_out, the leading
off-diagonal defect is 2[sum alpha_i x_i q_i-H q_out]h_m.
Rotating back adds 4C[sum alpha_i x_i q_i-H q_out]h_m^2 to its high diagonal.
There is no C^2 term because the zeroth-order defect vanishes. When E=B,
the geodesic identity reduces the tree to A#_wB, and this bracket is
(D+1)(Hz-wv). Moving only E's offset from -1 to D-1 changes it by
D[wv r_t^n-Hz chi_t^n]=D e_{n,t}. This proves (24).

THEOREM B (new physical lower bound on the loss). At w=w_* from (104.6),
0<w_*<1/2. Choose N by (16),(21), fix t=t_N, and set
K_ref(C,D)=K_{N,t_N}(C,D;w_*). Then for all sufficiently large fixed C,

 K_ref(C,D)>K_pair(C,D),
 K_ref(C,D)>sup_{n>=0} K_{n,1/2}(C,D;w_*),                 (26)

and for the ORIGINAL full physical continuum and actual common cut,

 H_m^epsilon(C,D)<=mI-delta K_ref(C,D)M_m+o(M_m).           (27)

More strongly, at R_m=mI-kM_m+o(M_m), k<delta K_ref, every family-feasible
collective effect has rejection tending to one under EVERY actual cut
null, uniformly over labels and effects. The new lower side of the gap is

 delta K_ref <= liminf_m (mI-H_m^epsilon)/M_m
            <= limsup_m (mI-H_m^epsilon)/M_m
            <= delta inf_q L_D(C,q).                       (28)

The right side is exactly the independently attainable readout of
Theorem 103.2, unchanged here. All preparation parameters, w_*, N,t_N,
D and C are fixed BEFORE m -> infinity. The comparison C -> infinity
is successive, with D fixed.

Proof of the strict comparisons. The source gives
K_pair=C(D+1)P_*+O_D(1). Equation (24) and e_N>0 imply the first
inequality eventually. To compare ALL midpoint depths, their constant
terms b_{n,1/2} are uniformly bounded. Indeed run (23) at C=0; every axis
lies in [-1,D] by 0<=z_0<=1, and the two intermediate gaps are the fixed
H,J. A cycle gives b_{n+1}=r_0 b_n+f_n with |f_n|<=F_0 independent of n.
For example for Delta=D+1 and Q0=max(1,D), a join's local term is bounded by
|P|Q0 Delta+|Q|Delta^2. Sum these bounds for the two joins with the outer
weight (1-beta_0) on the first to obtain F_0. Therefore
|b_n|<=|b_0|+F_0/(1-r_0)=:B_mid. Since e_{n,1/2}<=E_mid,

 sup_n K_{n,1/2} <= C[(D+1)P_*+4D E_mid]+B_mid.

The finite new tree has b_ref finite and e_N-E_mid>0. Thus, in addition
to the source's sufficiently-large-C requirements, it suffices for the
second comparison to take
C>(B_mid-b_ref)/(4D(e_N-E_mid)). This also makes (26) quantified.
No uniform asymptotic-in-m remainder over growing midpoint depths is used.

Proof of the all-effects physical converse. By (4), a cut-feasible effect
has the three uncut costs at threshold R'=R-K_0 m B_m. Equation (7)
therefore gives Tr S_N^{tensor m}T<=exp(-R'). The synthetic S_N is NOT
normalized. Uniform faithfulness gamma 1<=tau_i<=1, monotonicity and the
arithmetic bound give gamma 1<=S_N<=1; hence its spectral log ratios
against rho have bounded one-copy variance and all finite moments.

For spectral resolutions rho=sum rho_a |a><a|, S=sum s_b |b><b|, the
masses rho_a |<a,b>|^2 give a probability law on log(rho_a/s_b), of mean
D(rho||S), even when Tr S is not one. Its tensor law has mean mD and
variance O(m). The spectral triangle inequality (104.14) reads, at cost
exp(-R'), for every g>0,

 sqrt(Pr{L_m<=R'-g}) <= sqrt(Tr rho^{tensor m}(1-T))+exp(-g/2). (29)

One obtains it by splitting each overlap <a,b> through (1-T) and T,
applying the weighted l^2 triangle inequality on the indicated spectral
set, then using T^2<=T, (1-T)^2<=1-T and the cost bound. Thus it applies
to arbitrary coherent effects, not just diagonal tests.

By (24), R'-mD(rho||S_N)=(delta K_ref-k)M_m+o(M_m).
Choose g a fixed smaller positive multiple of M_m. Chebyshev makes the
probability in (29) tend to one because m/M_m^2=1/(m h_m^4)->0.
The ideal rejection tends to one uniformly over such effects. Equation
(4) transfers this uniformly to every actual cut null. For fixed epsilon
one also gets directly

 H_m^epsilon<=mI-delta K_ref M_m
                +O(mh_m^4)+O_epsilon(sqrt(m))+O(m B_m).

All errors are o(M_m). This proves (27)-(28). At finer sqrt(m) scale one
must keep EXACT mD(rho||S_N); this proof does not substitute its quadratic
expansion at that scale. It requires neither mh_m^4=o(sqrt(m)) nor
mB_m=o(1). QED.

The explicit successive large-displacement consequence is

 liminf_{C->infinity} (1/C) liminf_{m->infinity}
       (mI-H_m^epsilon(C,D))/M_m
 >= delta[(D+1)P_*+4D E_*].                              (30)

To prove (30), first fix any sigma>0 and one finite construction from
(16), use (24),(27), then let C -> infinity with that construction fixed,
and finally let sigma decrease to zero. This is a family of finite
witness inequalities. It does not use any depth growing with m or exchange
the copy and displacement limits. The gain 4delta D E_* is positive for
every source-admissible u,v and every D>0, and is strictly larger than
4delta D E_mid from all the midpoint depths at w_*.

5. Constrained activity in the entire finite binary mean-tree class

THEOREM C. Fix any finite rooted binary tree of # means, with internal
weights strictly between zero and one. Leaves may repeat labels freely,
with limiting half-gaps x_i in {u,v} and offsets q_i in [0,D] for branch 1,
[-1,D-1] for branch 2. Let alpha_i>0 be the arithmetic leaf weights,
w=sum_{i:x_i=v}alpha_i, H=(1-w)u+wv. Suppose 0<w<1.
Write q_out=sum_i b_i q_i for the first-order root axis, b_i>0,
sum b_i=1, and define

 gamma_i=alpha_i x_i-H b_i.                              (31)

Then gamma_i>0 for EVERY branch-1 leaf, sum_i gamma_i=0, and

 sum_{x_i=u}gamma_i=Hz_w-wv=P_w/4,
 sum_{x_i=v}gamma_i=-P_w/4.                              (32)

For this tree the largest leading C coefficient over all original leaf
coordinates is exactly

 max_{q_i} lim_{C->infinity} K_tree(C;q_i)/C
       =(D+1)P_w+4D sum_{x_i=v}(gamma_i)_+.              (33)

It is attained with all branch-1 leaves at (1,C+D), positive-gamma
branch-2 leaves at (2,C+D), and negative-gamma branch-2 leaves at (2,C).
Zero-gamma branch-2 leaves are indifferent at this order. A strict gain
over (D+1)P_w REQUIRES both signs among branch-2 leaves. If a tree uses
only one branch, its entire M_m coefficient K_tree is nonpositive.

Proof. On an edge where a child has gap x, sibling gap y, and arithmetic
weight a in (0,1), formula (8) gives its angular response factor

 k_edge=[sinh(a(x-y))/sinh(x-y)] sinh x/sinh H_parent.

If g(x)=sinh x/x, then

 H_parent k_edge/(a x)=g(x)/g(H_parent) * kappa_edge,
 kappa_edge=sinh(a(x-y))/(a sinh(x-y)) in (0,1].           (34)

At x=y it equals one; otherwise strict convexity of sinh gives a strict
inequality. Multiplying down a root-to-leaf path telescopes the g factors:

 H b_i/(alpha_i x_i)=g(x_i)/g(H) product_path kappa_edge. (35)

The function g is strictly increasing on positive arguments. For x_i=u,
H>u, so the right side is strictly less than one and gamma_i>0.
The sum of gamma is sum alpha_i x_i-H sum b_i=0.

If all leaves in each branch are assigned the same axis and same state,
every node lies on one A,B geodesic. The geodesic identity proved after
(7) reduces the root EXACTLY to A#_wB. Thus its pooled derivative from
branch 2 is z_w of (5): sum_{x_i=v} b_i=z_w. This identity is about the
limiting derivative. Exact physical root changes of order h_m^2 do not
change it. Equations (31)-(32) follow.

As in the proof of (24), the common rotation shows
K_tree(C;q)=4C sum_i gamma_i q_i+b_tree(q), with b_tree a continuous
quadratic expression in the bounded offsets for this finite tree.
The maximization of the C coefficient is separable and linear. Every
positive gamma chooses its right endpoint and every negative gamma its
left endpoint. For branch 1 the contribution is D P_w/4. For branch 2,
writing E=sum(gamma_i)_+, its contribution is
(D-1)E- sum_{gamma_i<0}gamma_i =D E+P_w/4. This proves (33).
It also implies max_q K_tree=C[(D+1)P_w+4D E]+O_tree,D(1), since the
constant term is uniformly bounded on the compact offset box.

For a single branch all limiting gaps, including all internal gaps, are
the same x. In (23) every P=0 and
Q=2q(1-q)(x-sinh x cosh x)<0. Starting from leaf coefficient zero,
induction gives K_tree<=0 at every C and offset assignment. The exact
calibration gap shifts affect the diagonal defect only at order h_m^4
as already established. QED.

For the stationary tree of Sections 2-4, the initial E leaf has
gamma_E=wv r_t^n-Hz chi_t^n=e_{n,t}; whenever it is positive it is a
strict right-endpoint branch-2 witness in (33). Equation (32) also forces
negative branch-2 activity. This explains the third label's gain within
the finite-tree class, without making an unrestricted support inference.

6. Numerical evidence, exact-source evidence, and literature/version check

replay.py is an independent-from-Section-105-code implementation of the
new formulas, with direct spectral matrix functional calculus on all four
Fock masses, not just the scalar coefficient recurrence. It records exact
git-show SHA-256 receipts for the three source volumes and the pinned
Section-105 author proof, audit and correction in replay-output.json.
It also checks genuine 16-dimensional whole-power Loewner order against
a complex effect that fails to commute with an alternative. The replay is
supporting finite arithmetic, not an independent research audit and not
a directed interval or half-line inverse-radius certificate.
The final replay passed 170 checks at 85 decimal digits. The direct
16-dimensional whole-power comparison had minimum eigenvalue
0.0000028877693312871797356...; its tested complex effect did not commute
with A_m^{tensor 2}. The explicit sufficient prescription (16), rather
than choosing a depth by search, gives N=396 in the illustration below;
it yields e_N=1.4571041723715421574... *10^{-7}>E_mid. The smaller N=32
below is an additional directly evaluated finite example.

At the source's algebraic illustration p=.4, a=.2 (not a certified physical
chart instance), u=.3054651081..., v=.4054651081...,
w_*=.4988267956621368415..., the new quantities are

 lambda_w=1.0008331898879492087...,
 L_*=7.0520120916944471967...,
 E_mid=7.2489856688695609178... * 10^{-8}, n_mid=7,
 E_*=1.4575907903647708687... * 10^{-7},
 E_*/E_mid=2.01075137536... .

Already N=32, t_N=.1099730880206459672... gives
e_N=1.4135338887840120333... *10^{-7}>E_mid.
At C=100,D=3, K_ref=1.4120205361295150042... .
For comparison the pinned n=8 midpoint coefficient is
1.4120187496403898637..., and the optimized pair coefficient printed in
Section 105 is 1.4119851911097918907... . The first 40 midpoint depths
have their largest finite-C coefficient at n=8 in this illustration;
the theorem about all depths is asymptotic in C and proved analytically,
not extrapolated from this finite enumeration. The n=7 maximizing E_mid
and n=8 maximizing that finite-C example are intentionally distinguished.

At h=10^{-6} and h=5*10^{-7}, exact-root full-matrix normalized errors
|(I-D(rho||S_N))/(delta h^2)-K_ref| are respectively
1.69490462949... *10^{-7} and 4.23726108790... *10^{-8}; their ratio tends
to four, and reversing h gives the same result. These are illustrations
of the fourth-order remainder, not its proof. The theorem applies to
all admissible physical parameters by the analytic arguments above.

literature-evidence.json records successful primary HTTP reads and hashes.
Checked version records on 12 December 2026:
 * Frenkel--Mosonyi--Vrana--Weiner, arXiv:2503.13379, latest v5,
   6 October 2026; primary HTML v5, I.2 and IX, was inspected. Iterated
   tensor-multiplicative means and their AM-GM error comparisons are
   established there; a general maximal three-operator description is
   still explicitly open. No new general operator-mean framework is claimed.
 * Mosonyi--Szilagyi--Weiner, arXiv:2011.04645, latest v2, 12 May 2021;
   comparison use in IV.A (IV.95)-(IV.97) and Lemma IV.1 is the inherited
   source attribution; this execution verified the version record.
 * Swingle--Wang, arXiv:1811.04956, latest v3, 21 February 2019;
   ordinary Gaussian Petz attribution remains Eq. (7) and III. This
   execution verified the version record and retained the source physics.
 * Berta--Brandao--Hirche, arXiv:1709.07268, latest v2, 23 July 2021;
   whole-power composite testing and regularization context are prior work.
   This execution verified the version/abstract record; its stationary
   theorem is not used as a uniform triangular-array theorem here.

The specific original three-label cycle and full-density recurrence are
credited to pinned Section 105, its original author proof and independent
audit. Sections 103-104 supply the exact physical continuum, spectral
triangle, pair envelope and attainable PVM. The new contribution is the
free-strength stationary-loop optimization (12)-(21), the resulting strict
physical improvement (26)-(30), and constrained finite-tree activity
(31)-(35). Novelty is relative to these inspected works and pinned
neighbors; no exhaustive worldwide priority claim is made.

7. Scope and unresolved part

This strictly improves a concrete converse side of (104.15), beyond the
already published Section-105 improvement, using the same three actual
noncommuting branch labels and legitimate all-whole-power comparison.
It also determines which endpoints suffice at leading large C in the
entire fixed finite binary mean-tree class. The closed supremum E_* is
only for the specified stationary-loop class with fixed w<=1/2. It is
not claimed optimal among arbitrary multivariate comparisons or trees.

The sharp unrestricted coefficient, its existence for each finite C,D,
matching coherent achievability, and unrestricted least-favorable mixture
support remain open. The finite-tree constrained activity theorem cannot
be promoted to unrestricted support. Dense-set deletion still makes
individual points nonessential in the original continuum. At D=0 all
width gains vanish and (6) collapses to the two-label weighted mean, as
the published two-operator comparison obstruction requires.

The scalar refinement N->infinity is used to select fixed finite witnesses
or prove a supremum of their coefficients, never to grow depth with m.
Every application fixes temperature, interaction, collar, original cut
sequence, D,C,tree and exact roots before the physical copy limit. No
new square-root centering claim, refitted cut, unnormalized physical
state, formal verification or official acceptance is asserted.
```

$\square$

## 109. Source and scope of the append

The original inverse chart, physical cutoff and grouped tensor-power hypotheses are retained. Section 105 established the three-label advantage at midpoint joins. This section derives the free-strength stationary optimum and finite-tree activity.

The mathematical proof and its independent audit have SHA-256 digests `ef5ae2e4a7c692b60b376f3e7d15e7606641fcc905178ffb0d3cf28c2bb022f3` and `676fe2674576cc587b9df2e3e4f3a067247bc0732196ced5af1cb4d3c914a315`. The unrestricted whole-power coefficient and unrestricted support remain open. The comparison takes C large after the stated large-copy limit.

## 追加锚（本行以下为增补区）

## 110. A common-effect obstruction at the finite-critical Jacobi switch

**theorem 110.1 (finite-critical physical three-label comparison).** For the same physical nonproduct Jacobi–KMS family, geometric-mean trees of original labels yield the Gaussian all-effects converse below when the rotations vanish with a finite critical copy limit. At the binary error-level switch a stationary three-label tree gives a strict positive gap to simultaneous attainment of the individual binary benchmarks. The correct weight optimization uses the variance of the actual comparison spectral law.

**Proof.**

```text
FINITE-CRITICAL PHYSICAL OBSTRUCTION AT THE TRUE BINARY LABEL SWITCH
Stationary three-label joins, with variance-aware comparison weights
13 December 2026; ordinary mathematical proof, proposed for independent audit

Author: this Codex research execution. Source pin:
fdd18786774cd911508d2fc8365ad83199965346, shared read-only checkout
/Users/macstudio/omega/trureturing-source-theories.

RESULT AND PRECISE SCOPE

For the actual nonproduct Jacobi--KMS/ordinary-Petz states of Continuation
II Sections 106--109, a fixed finite stationary three-label tree supplies
an explicit finite-critical Gaussian lower bound on the rejection of
EVERY common quantum effect. At the true binary error-level switch,
epsilon=1/2, it gives a strict positive rejection gap and a strictly
negative common square-root exponent coefficient, although every genuine
label separately has zero coefficient. Thus no common physical test can
attain the individual-label binary envelope at this switch. The obstruction
also holds on an explicitly specified open interval on both sides of it.

This is a strict physical obstruction to JOINT BINARY-ENVELOPE ATTAINMENT.
It is not an obstruction to the existence of feasible common tests. It
does not evaluate the exact unrestricted common risk, its least-favourable
whole-power mixture, or that mixture's support. The explicit Gaussian is
the limit of a spectral comparison probability and a lower bound for the
original risk, not a claimed equality for that risk. In particular no
scalar Schur proxy is substituted for the actual quantum experiment.

There is also a variance-aware refinement: at this finite-critical switch
one must optimize P_w/sigma_w rather than the supercritical coefficient
P_w alone. At a maximizing weight, one finite stationary three-label tree
strictly strengthens EVERY single two-label geometric-mean converse for
sufficiently large FIXED C. All physical copy limits are taken after C,
D, the chart and the finite tree have been fixed.

1. UNCHANGED ORIGINAL PHYSICAL HYPOTHESES

Retain every smallness, positive-bond and faithful-interior inverse-chart
hypothesis of the base volume Proposition 2.1 and Continuation I
(103.1)--(103.4), (104.1)--(104.3). In particular inverse temperature is
one; H_0 is the connected zero-onsite Jacobi half-line, with sufficiently
small positive hopping t_ref except 0<s_ref<t_ref on (4,5), chosen in the
original order. E retains sites 2,3,... and O observes physical sites 1,2.
The allowed W have the original four onsite and first-two-bond coordinates.
Use the SAME analytic inverse branch of

 D_0=f(H_0), B_0=E*D_0E, A_0=g(D_0)E g(B_0)^(-1),
 C_W=f(H_0+W),
 R_W=D_0+A_0(E*C_WE-B_0)A_0*,
 F(W)=(O*C_WO,O*R_WO),
 f(x)=(1+exp(x))^(-1), g(x)=sqrt(x(1-x)).                 (1)

Stars denote adjoints. Work in one compact faithful subchart strictly
inside the inherited positive-bond chart. R_W is the actual ordinary
Petz return for that reference and retention. No map is fitted anew.

In the fixed (H,L) orbital order put

 V=p(1-p), delta=1-2p>0, xi=2log((1-p)/p),
 theta=log(p/(1-p)), rho=diag(V,(1-p)^2,p^2,V),
 I_1(t)=log(1-p+p exp(t))-pt,
 I_2(t)=log(1+2V(cosh(t)-1)),
 I_1(a)=I_2(b)=I>0, 0<a<xi, b>0,
 u=(xi-a)/2, v=xi/2, d=v-u>0.                           (2)

All parameters are source-admissible. No arbitrary numerical p,a is
asserted to belong to the physical chart. The switch and variance-aware
comparison below use sufficiently small positive admissible a, as allowed
by the original analytic construction. The main tree converse does not
need this additional small-a condition.

Fix finite D>0 and C>2. Put S=C+D, s_1(c)=c, s_2(c)=c-1.
For each c in [C,S] and small real h use the EXACT nearby roots

 I_1(t_1)+delta(xi-t_1)sin^2(ch)=I,
 I_2(t_2)+delta xi sin^2((c-1)h)=I.                       (3)

Writing ell(x)=(1+exp(-x))^(-1), define

 q_1(t)=(1-p,ell(theta+t)),
 q_2(t)=(ell(-theta+t),ell(theta+t)),
 L_{j,c,h}=Rot(-s_j(c)h) diag(q_j(t_j)) Rot(-s_j(c)h)^T,
 W_{j,c,h}=F^(-1)(diag(1-p,p),L_{j,c,h}),
 tau_{j,c,h}=Dens(L_{j,c,h}),
 Dens(L)=det(1-L) direct-sum [L-det(L)1_2] direct-sum det(L). (4)

All four Fock masses, including vacuum and double occupation, remain.
The common uncut input is rho and D(rho||tau_{j,c,h})=I EXACTLY. These
are spatially correlated states on the original physical sites, despite
the convenient orbital diagonal notation at h=0. Their original leading
nonzero commutators persist for nonzero h.

At each m delete the SAME original bond (N_m,N_m+1) in the reference and
every preparation and recompute ordinary Petz from that cut reference.
Keep the actual states rhohat_{j,c,m}, tauhat_{j,c,m} and the ORIGINAL
uniform estimates, with one constant kappa_cut,

 exp(-kappa_cut B_m)tau_{j,c,h_m} <= tauhat_{j,c,m}
                 <= exp(kappa_cut B_m)tau_{j,c,h_m},
 sup_{j,c} D_tr(rhohat_{j,c,m}^{tensor m},rho^{tensor m})
                 <= eta_m <= kappa_cut sqrt(m)B_m ->0,
 B_m=o(m^(-1/2)).                                       (5)

Here <= is Loewner order and D_tr=||.||_1/2. In particular the original
sufficient contour rule N_m-4-log(m)/(2 kappa_0)->infinity can be kept.
There is no stronger requirement m B_m->0 and no reselected regulator.
In (6), B_m=o(|h_m|). The three endpoint axis separations are
(D+1)h_m, h_m and Dh_m, with fixed positive limiting gaps, so their
nonzero leading commutators survive the O(B_m) actual-cut errors.

The NEW copy regime is

 h_m->0, lambda_m=sqrt(m)h_m^2 -> lambda in (0,infinity).  (6)

The stationary-tree identities and analytic expansions used below hold
near h=0 independently of the supercritical condition in the statement
of Section 108's earlier application. We prove the new critical transfer;
we do not insert (6) into its rejection-one conclusion.

2. A GENERAL FINITE-TREE CRITICAL CONVERSE

Let T be any FIXED finite rooted binary tree of weighted geometric means
X#_qY=X^(1/2)(X^(-1/2)YX^(-1/2))^q X^(1/2), with all internal
weights in (0,1). Leaves are original states tau_{j_i,c_i,h}, repeated
leaves allowed, with positive arithmetic path weights alpha_i summing
to one. Let w=sum_{j_i=2}alpha_i and assume 0<w<1. Denote the synthetic
root by S_h and suppose

 D(rho||S_h)=I-delta K_T h^2+O(h^4).                    (7)

K_T is the exact full-density coefficient. Section 4 below defines and
computes it for the stationary trees. The comparison operator S_h is
usually unnormalized and is never declared to be a physical state.

Define

 sigma_1=a sqrt(V), sigma_2=b sqrt(2V),
 sigma_w^2=V[((1-w)a+wb)^2+(wb)^2]>0.                   (8)

THEOREM 1 (explicit critical obstruction for all physical effects).
Give the distinct genuine leaf labels budgets
R_{i,m}=mI+sqrt(m)x_i, with fixed finite x_i, consistent when a label
is repeated. Every effect 0<=T_m<=1 satisfying the corresponding ACTUAL
cut costs Tr tauhat_{j_i,c_i,m}^{tensor m}T_m<=exp(-R_{i,m}) obeys

 liminf_m inf_{j,c} Tr rhohat_{j,c,m}^{tensor m}(1-T_m)
   >= Phi((sum_i alpha_i x_i+delta lambda K_T)/sigma_w). (9)

The bound is uniform over feasible effects and actual cut nulls. Phi is
the standard normal CDF. Consequently it bounds the minimax rejection
from below if every continuum label is imposed. For common budgets
R_m=mI+sqrt(m)x and original unrestricted common exponent H_m^epsilon,

 liminf_m pi_m(R_m) >= Phi((x+delta lambda K_T)/sigma_w),
 limsup_m (H_m^epsilon-mI)/sqrt(m)
           <= sigma_w Phi^(-1)(epsilon)-delta lambda K_T. (10)

Proof. Two exact facts suffice. Scalar homogeneity at every node and
tensor multiplicativity of # give, for arbitrary positive leaf scalars,

 Tree(c_i tau_i)=(product_i c_i^alpha_i)S_h,
 S_h^{tensor l} <= sum_i alpha_i tau_i^{tensor l}
                         for every integer l>=1.        (11)

The second inequality is proved by applying operator AM--GM at each
node on the l-copy carrier. It compares WHOLE powers of original leaves.
Apply it instead to c_i=exp(R'_{i,m}/m), where cut feasibility and (5)
give uncut budgets R'_{i,m}=R_{i,m}-kappa_cut mB_m. Taking a trace against
T_m shows the exact inequality

 Tr S_{h_m}^{tensor m}T_m
        <= exp(-sum_i alpha_i R'_{i,m}).                 (12)

Thus the unequal-budget extension of the pair inequality (104.13) holds
for every finite tree without changing any physical state or cost.

For spectral resolutions rho=sum r_a |a><a|, S_h=sum s_b |b><b|,
the masses r_a |<a,b>|^2 are a probability distribution. On it let
Y_h=log(r_a/s_b). Even when S_h is unnormalized,

 E Y_h=D(rho||S_h),
 Var(Y_h)=Tr rho(log rho-log S_h-D(rho||S_h))^2.          (13)

For any positive S, any effect T with Tr S^{tensor m}T<=exp(-R'),
and any g>0, splitting each overlap <a,b> through (1-T) and T gives

 sqrt(Pr{sum_{k=1}^m Y_{h_m,k}<=R'-g})
           <= sqrt(Tr rho^{tensor m}(1-T))+exp(-g/2).    (14)

Indeed the restricted weighted squared norm of the first overlap term
is at most Tr rho(1-T)^2<=Tr rho(1-T), on the m-copy carrier. On the
spectral event r_a<=exp(R'-g)s_b, the second is at most
exp(R'-g)Tr S^{tensor m}T^2<=exp(-g). The triangle inequality proves
(14). This is a spectral probability argument, not a simultaneous
measurement of noncommuting log densities.

At h=0 all leaves commute, the two branch states are independent of c,
and log S_0=(1-w)log tau_{1,0}+w log tau_{2,0}.
Their centered log ratios under rho are respectively

 -a(X_L-p), -b(X_H+X_L-1),
 X_L~Bernoulli(p), X_H~Bernoulli(1-p), independently.    (15)

This proves (8) and the limit of (13). Faithfulness gamma 1<=tau_i<=1
and monotonicity/AM--GM give gamma 1<=S_h<=1. Spectral log ratios hence
have uniformly bounded third moments, and their variances converge to
sigma_w^2>0; continuous eigenvectors are unnecessary. Berry--Esseen
for the row-wise iid spectral law yields

 Pr{sum Y<=mI+sqrt(m)xbar-kappa_cut mB_m-g_m}
   -> Phi((xbar+delta lambda K_T)/sigma_w),
 xbar=sum_i alpha_i x_i, g_m=2log(m+1).                 (16)

Here (7) gives sqrt(m)(I-D(rho||S_h))=delta K_T lambda_m
+O(sqrt(m)h_m^4), and sqrt(m)h_m^4->0 in (6). Also g_m/sqrt(m)->0
and sqrt(m)B_m->0. Equations (12),(14) now give the ideal rejection
bound uniformly over effects. Changing the null to ANY actual cut null
costs at most eta_m. This proves (9). Strict monotonicity and continuity
of Phi bracket the supremal common exponent and give (10). QED.

In particular (16) is an explicit finite-critical LIMIT. The original
pi_m is only bounded below by that limit; no equality is asserted.
For each fixed tree the convergence in the first line of (10) can also
be stated uniformly in x with a vanishing additive error: use the
uniform Berry--Esseen bound, continuous variance, and uniform normal-CDF
translation/scale continuity in the preceding proof.

3. THE ACTUAL BINARY SWITCH AND A STRICT COMMON-TEST OBSTRUCTION

PROPOSITION 2 (genuine-label binary limit). For EVERY fixed original
label (j,c), the all-effects binary rejection at cost
mI+sqrt(m)x converges to Phi(x/sigma_j), and its exponent at level
epsilon has coefficient sigma_j z_epsilon, z_epsilon=Phi^(-1)(epsilon).
The same limit holds if worst rejection over all the actual cut nulls
is required for this single alternative cost.

Proof. For the lower bound use (14) with S=tau_{j,c,h_m}, whose entropy
is exactly I. Its variance tends to sigma_j^2 by (15). For achievability
use the literal Schur PVM with axis -qh_m, q=s_j(c), retaining its
normalized complete Fock outcome law. The singleton specialization of
the proved score identity (107.11)--(107.13) gives

 (log(P_m/Q_{j,c,m})-mI)/sqrt(m) => N(0,sigma_j^2),       (17)

because ell_{g_j}(s_j(c);s_j(c))=0. This specialization uses the
per-label uniform score lemma, not a claim that the full-continuum
maximum H_j(q) vanishes. Accept when the true normalized likelihood is
at least R_m+kappa_cut mB_m+2log(m+1). Change of measure gives every
required finite-row actual cost <=exp(-R_m)/(m+1)^2. Equation (17),
(5) and the vanishing normalized slack give rejection Phi(x/sigma_j)
under all actual cut nulls. Gaussian bracketing gives the exponent.
This supplies both directions for these triangular states; no stationary
binary theorem is presumed uniform in a moving physical family. QED.

For sufficiently small positive admissible a, expanding the EXACT tie
I_1(a)=I_2(b) gives

 b=a/sqrt(2)+delta a^2/(6sqrt(2))+O(a^3),
 sigma_2>sigma_1.                                      (18)

For clarity I_1(a)=Va^2/2+V delta a^3/6+O(a^4) and
I_2(b)=Vb^2+O(b^4), which prove (18). Thus the smaller actual binary
coefficient is branch 2 for epsilon<1/2 and branch 1 for epsilon>1/2;
both are zero at epsilon=1/2. Every fixed c in a branch has this same
limiting coefficient. This is a switch of genuine binary benchmarks,
not an identification of an unrestricted least-favourable mixture.

COROLLARY 3 (strict physical obstruction at and across the switch).
For any fixed tree with K_T>0, every full-continuum common test at
R_m=mI has

 liminf worst rejection >= Phi(delta lambda K_T/sigma_w)>1/2,
 limsup (H_m^(1/2)-mI)/sqrt(m)<=-delta lambda K_T<0.      (19)

Meanwhile each single genuine label has limiting rejection 1/2 at
that budget and binary exponent coefficient zero. Consequently no
common collective test attains the binary envelope there.

More quantitatively set Delta_sigma=max_{j=1,2}|sigma_w-sigma_j|>0.
Whenever

 |z_epsilon| < delta lambda K_T/Delta_sigma,             (20)

the common upper coefficient in (10) is STRICTLY smaller than both
binary coefficients, by at least
delta lambda K_T-Delta_sigma |z_epsilon|>0. This is an explicit open
interval of error levels on both sides of the genuine switch.

For separately calibrated branch budgets R_j=mI+sqrt(m)sigma_j z,
put sigmabar=(1-w)sigma_1+w sigma_2. Since the covariance in (15) has
correlation 1/sqrt(2), sigmabar>sigma_w. Equation (9) gives

 liminf rejection >= Phi((sigmabar z+delta lambda K_T)/sigma_w).
                                                               (21)

This is larger than the individual target Phi(z) whenever
delta lambda K_T+(sigmabar-sigma_w)z>0, including every z>=0.
It uses the same actual states, with no one-copy averaged substitute.

4. EXPLICIT STATIONARY THREE-LABEL TREES AND THEIR COEFFICIENTS

Here we retain and credit the stationary construction of Section 108;
its new use is Theorem 1 and the switch obstruction. Fix 0<w<=1/2 and
0<t<1 and put

 H=u+wd,
 z=sinh(wd)/sinh(d) * sinh(v)/sinh(H),
 beta_t=tw/(1-w+tw), r_t=(1-t)(1-w)/(1-w+tw),
 chi_t=sinh((1-t)wd)/sinh(wd)
                        *sinh((1-w)d)/sinh((1-w+tw)d),
 A_h=tau_{1,C+D,h}, B_h=tau_{2,C,h}, E_h=tau_{2,C+D,h},
 S_0=A_h#_w E_h,
 S_{n+1}=(S_n#_t A_h)#_{beta_t}B_h.                     (22)

For any fixed n>=1 its three pooled arithmetic weights are

 alpha_A=1-w, alpha_B=w(1-r_t^n), alpha_E=w r_t^n,       (23)

all strictly positive. Therefore the new three-budget bound is exactly
(9) with xbar=(1-w)x_A+w(1-r_t^n)x_B+w r_t^n x_E.
This is positive activity in a necessary supporting inequality, not
point-deletion essentiality or exact least-favourable support.

The coefficient can be computed with no large tensor powers. For child
gaps x,y>0 and join weight q define Delta=y-x, H0=(1-q)x+qy and

 A0=sinh((1-q)Delta)/sinh Delta,
 B0=sinh(q Delta)/sinh Delta,
 A0'=((1-q)cosh((1-q)Delta)-A0 cosh Delta)/sinh Delta,
 B0'=(q cosh(q Delta)-B0 cosh Delta)/sinh Delta,
 z0=B0 sinh(y)/sinh(H0),
 T0=-2sinh(x)sinh(y)/sinh Delta
                         *(A0'cosh(x)+B0'cosh(y))/sinh(H0),
 P_{x,y;q}=4(H0 z0-qy), Q_{x,y;q}=2qy-2H0 z0^2-T0.      (24)

At x=y use z0=q, P=0,
Q=2q(1-q)(x-sinh(x)cosh(x)); signed Delta is otherwise allowed.
Represent a leaf by (gap,offset,coefficient)=(x,s,0) and use

 JOIN_q((x,s,K),(y,k,L))=
 (H0,(1-z0)s+z0 k,
  (1-q)K+qL+P_{x,y;q}s(s-k)+Q_{x,y;q}(s-k)^2).          (25)

Apply the tree (22) to (u,C+D,0), (v,C-1,0), (v,C+D-1,0).
Its last coordinate K_{n,t} is K_T in (7), and

 K_{n,t}(C,D;w)
    =C[(D+1)P_w+4D e_{n,t}]+b_{n,t}(D;w),
 P_w=4(Hz-wv)>0, e_{n,t}=wv r_t^n-Hz chi_t^n,
 b_{n,t}(D;w)=K_{n,t}(0,D;w).                           (26)

For completeness, (24)--(26) describe full Dens matrices, not normalized
middle blocks. On determinant-one 2x2 blocks the exact formula is

 X#_qY=[sinh((1-q)L)/sinh L]X+[sinh(qL)/sinh L]Y,
 cosh L=cosh(y-x)+2sinh(x)sinh(y)sin^2(omega).

Its output axis is z0 omega+O(omega^3) and half-gap is
H0-T0 omega^2+O(omega^4). The high-null diagonal log defect is
P_{x,y;q} zeta omega+Q_{x,y;q}omega^2+O((|zeta|+|omega|)^4).
Substitute zeta=s h, omega=(s-k)h and telescope subtree defects to
obtain (25). Vacuum and double-sector logs agree EXACTLY with arithmetic
leaf log averages; the determinant identity gives the same middle scalar
log. The remaining log defect is traceless in the middle, so its rho
expectation is delta times its high diagonal. All leaf entropies equal
I, proving (7). At aligned axes the defect vanishes for arbitrary gaps;
the O(h^2) exact-root shifts thus affect this defect only at O(h^4).
Analyticity and simultaneous reversal of angles bound the remainder
for each fixed finite tree.

Removing and reinstating the common angle -Ch adds
4C[sum alpha_i x_i q_i-H q_out] to the coefficient, where the q_i
here are offsets (not budgets). The branch-2 endpoint E changes the
root axis by z chi_t^n D and its arithmetic gap-weight by wv r_t^n D.
When E=B the exact geodesic identity reduces the tree to A#_wB. These
facts give the affine identity (26), including its constant term.

There are EXPLICIT finite choices giving e_{n,t}>0 and the stronger
stationary improvement. In the notation of Section 108 put

 Acal=Hz/(wv)>1,
 Lambda_w=w(1-w)d[coth(wd)+coth((1-w)d)]>1,
 Lstar=log(Lambda_w Acal)/(Lambda_w-1),
 Estar=wv(1-1/Lambda_w)(Lambda_w Acal)^(-1/(Lambda_w-1)),
 Bd=(sinh(d)/d)(coth(d)-1/d), a0=wd.

Choose an integer

 N > Bd a0 Lstar^2 / log(1+(Estar/2)exp(Lambda_w Lstar)/(Hz)),
 r_N=exp(-Lstar/N),
 t_N=(1-w)(1-r_N)/(1-w+w r_N).                          (27)

The proved Section-108 bound is
0<Estar-e_{N,t_N}<=Hz exp(-Lambda_w Lstar)
                         [exp(Bd a0 Lstar^2/N)-1],
so e_{N,t_N}>Estar/2>0. These are fixed finite numbers; N is not the
physical cut N_m and never grows with m. Since P_w>0, (26) makes K_T>0
for every sufficiently large fixed C, proving nonempty PHYSICAL scope
for Corollary 3 for every fixed D>0. Taking a smaller tolerance than
(Estar-E_mid)/2 in (27)'s denominator instead recovers a fixed finite
tree beating every midpoint depth at the SAME w; their Gaussian lower
bounds have the same sigma_w and hence improve strictly at every finite
x and lambda>0 once the source's sufficiently-large-C comparison holds.

5. THE CORRECT WEIGHT AT THE FINITE-CRITICAL SWITCH

The new switch obstruction should not be optimized by silently using
Section 104's supercritical w_*. Define instead

 J(w)=P_w/sigma_w, 0<=w<=1,
 choose any w_dagger in argmax J(w).                    (28)

Under (18), EVERY maximizer lies in (0,1/2). No uniqueness is claimed.
The maximum exists, is positive, and an interior maximizer satisfies

 2P'_w sigma_w^2-P_w (sigma_w^2)'=0.                   (29)

Proof of the localization. P vanishes at the endpoints and is positive
inside. Write f(x)=x coth(x), Rcal=sinh(u)sinh(v)/sinh(d). Then
P_w=4Rcal[(1-w)f(u)+wf(v)-f(u+wd)]. As proved in (104.11),
f''>0 and f'''<0 on positive arguments. For 0<w<1/2,

 P_w-P_{1-w}=4Rcal{f(v-wd)-f(u+wd)
                              -(1-2w)[f(v)-f(u)]}>0.    (30)

Indeed f' is strictly concave. Its average on a centered proper
subinterval of [u,v] is strictly larger than its average on [u,v]:
the average of f'(mid+t) and f'(mid-t) strictly decreases with t,
and then so does its average over 0<=t<=radius. This proves (30).
Also

 sigma_{1-w}^2-sigma_w^2
                   =(1-2w)(sigma_2^2-sigma_1^2)>0.      (31)

Thus J(w)>J(1-w), excluding w>1/2. At 1/2, strict concavity of f'
gives P'_{1/2}<0, whereas (sigma_w^2)' at 1/2 equals
sigma_2^2-sigma_1^2>0. Hence J'(1/2)<0 and 1/2 is also excluded.

COROLLARY 4 (strict finite-critical three-label improvement).
At w=w_dagger choose the fixed finite stationary tree (27). For every
fixed D>0 and sufficiently large fixed C its Gaussian lower obstruction
at R_m=mI is strictly larger than the lower obstruction obtained from
ANY single two-label weighted-geometric-mean comparison of original
labels, including optimization of both labels and their weight.

Proof. By (104.12), for all sufficiently large C, the largest cross-
branch coefficient at any weight w uses (1,C+D),(2,C) and equals

 K_pair(w;C,D)=(C+D)(D+1)P_w+(D+1)^2 Q_w.

This coordinate optimization is unchanged by dividing by sigma_w,
which is independent of the chosen c values. Continuity of P,Q and the
positive variance floor on [0,1] give the UNIFORM expansion

 max_w K_pair(w;C,D)/sigma_w
                  =C(D+1) max_w J(w)+O_D(1).            (32)

Single-branch means have K<=0 and do not improve the lower risk 1/2 at
this switch; zero-weight endpoints have K=0. In contrast (26) gives

 K_T/sigma_{w_dagger}
 =C[(D+1)max J+4D e_{N,t_N}/sigma_{w_dagger}]+O_D,T(1). (33)

The slope gain is strictly positive. For sufficiently large fixed C,
(33) strictly exceeds (32). Since Phi is strictly increasing and
delta lambda>0, Theorem 1 proves the assertion. QED.

This is a sharper CONVERSE CLASS at the original switch. It does not
identify a least-favourable distribution or establish matching quantum
achievability. In particular the arithmetic weights in (23) are
comparison weights; they are not asserted to be operational minimax
mixture weights. Dense-set deletion in the physical continuum remains
possible as in Sections 105--108.

6. SOURCE COMPARISON, PRIMARY REFERENCES, AND VERIFICATION

The base volume Proposition 2.1 owns physical realization and ordinary
Petz. Its Sections 23--26 ALREADY give a joint three-score Gaussian
critical-angle mean converse and physical examples strictly below the
two-score envelope. No first discovery of a critical incompatibility is
claimed here. Continuation I 91.2, especially (91.15), already gives
an exact-center Gaussian necessary halfspace; 91.3 gives the binary
comparison. Continuation I 103.1 owns the genuine whole-power quantum spectral
criterion; 104.5 already contains the unequal-budget PAIR inequality,
spectral triangle and limiting pair variance. Continuation II 105 owns
the first strict three-label gain. Sections 106--107 own the normalized
Schur score laws and exact measured risk; 108 owns stationary strengths,
the sharp Estar and the finite-tree activity algebra; 109 records scope.
None of those observations is presented here as a new theorem.

The additions are the extension of those Gaussian converses to the
stationary finite trees and their positive three-budget profile (9), its
positive three-budget supporting inequality, the actual binary-switch
obstruction (19)--(21), and variance-aware comparison (28)--(33). These
do not follow by treating the scalar q-sharp score device of Section 106
as a state or by claiming that its Gaussian union law is the quantum
optimum. The only CLT used for the converse is the exact spectral
probability (13), separately defined for each synthetic operator.

The shared checkout was clean at the pin; the read-only remote dev query
returned this exact pin as well. Thus no newer dev Theory was available
at that check. Exact file hashes, the remote response, bounded primary
version/full-text receipts and mathematical checks accompany this proof.

Primary antecedents retained:
 * Frenkel--Mosonyi--Vrana--Weiner, arXiv:2503.13379v5, particularly
   tensor-multiplicative weighted means, comparison bounds and the
   nontrivial three-operator scope. Latest abstract record checked: v5.
 * Mosonyi--Szilagyi--Weiner, arXiv:2011.04645v2, Section IV.A,
   (IV.95)--(IV.97), Lemma IV.1; latest record checked: v2.
 * Swingle--Wang, arXiv:1811.04956v3, Eq. (7), Section III;
   latest record checked: v3; ordinary Gaussian Petz attribution.
 * Berta--Brandao--Hirche, arXiv:1709.07268v2, whole-power composite
   testing and regularization; latest record checked: v2.
 * Ke Li, arXiv:1208.1400v3, second-order quantum testing and the
   spectral classical probability method. The present triangular-family
   direct part was instead explicitly obtained from the normalized
   Section-107 score lemma in Proposition 2.

The primary checks are bounded, not an exhaustive priority search.
replay.py passed 1,025 checks: 740 exact rational and 285 numerical at
100 decimal digits. The exact checks include a subnormalized full-Fock
spectral triangle on tensor powers against a noncommuting coherent
effect, path weights, and covariance/reflection identities. A separate
four-sector matrix implementation checks exact entropy roots and the
coefficient recurrence, rather than substituting a scalar score device.

In the explicitly NON-chart-certified algebraic fixture p=.4,a=.2,
C=10^6,D=3, the critical-ratio maximizer is
w_dagger=.49807713660545416107..., distinct from
w_star=.49882679566213684153.... Formula (27) selects N=199,
e_N=1.4403967630171062396...e-7>0 and
K_T=16361.810133302092318.... With the fixed positive choice
lambda=sigma_w/(delta K_T), the tree risk lower bound is Phi(1)
=.84134474606854294859..., while the numerically optimized single-pair
stationary point gives .84131918471645175893.... These decimals are
supporting calculations, not certified global optimization or physical
inverse-radius evidence. The global comparison is proved by (32)--(33).

An independently derived mathematical audit by a separate Codex
execution approved the complete proof and its precise scope. This is
same-model-family review, with no Pro/model-diversity claim. The finite
replay checks algebra and supporting examples; it is not an
inverse-radius certificate, proof of uniform limits by sampling, Lean
verification or official acceptance. The all-effects common optimal
profile, its exact finite-critical switch/support, and matching
achievability to the strengthened converse remain open.

ANSWER TO THE ITERATION QUESTION

Resolved: in the SAME actual physical family, temperature, interaction,
collar and regulator, simultaneous attainment of the genuine binary
second-order benchmarks is impossible at their error-level switch and
on the explicit neighboring interval (20). A finite stationary three-
endpoint construction gives the explicit quantitative all-effects
obstruction and improves the entire single-pair mean-converse class
there after the correct variance-aware weight optimization.
Unresolved: the exact optimal common quantum experiment and its
least-favourable whole-power-label switch/support.
```

$\square$

## 111. Scope of this addition

The comparison is a lower bound for physical common-test risk. The optimum and least-favourable whole-power mixture remain open.

## 追加锚（本行以下为增补区）
