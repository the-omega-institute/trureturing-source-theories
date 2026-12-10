# Ordinary Petz marginal noise and boundary testing — Continuation XXI

This volume continues [Continuation XX, §§1128–1131](https://github.com/the-omega-institute/trureturing-source-theories/blob/cbe2a04d7d6b62ec9aeb1501d934044c3a275fe6/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XX.md). It supplies an exact balanced-pair certificate for the adaptive operator weight and a neighborhood of balanced environmental ratios at every compact faithful retained spectrum. The preceding volume remains unchanged.

The manuscript is an append-only reference input for `generic-v1` digestion. Its existing text, claim numbers and source identity are to remain fixed after publication; subsequent corrections and extensions belong after its terminal append anchor. These are ordinary mathematical proofs, with a finite exact polynomial certificate. No Lean kernel verification or frozen status is asserted. Traces are ordinary, logarithms natural, and trace norms unhalved.

## 1132. The balanced adaptive weight at every faithful qubit radius

### 1132.1. Setting, exact antecedents and statement

For positive numbers define the logarithmic mean by

$$
m(x,y)=\int_0^1x^t y^{1-t}\,dt.
$$

Write a faithful qubit, initially in real gauge, as

$$
p=\frac12\begin{pmatrix}1+r\cos\omega&r\sin\omega\\r\sin\omega&1-r\cos\omega\end{pmatrix},\quad
0<r<1,\quad 0\le\omega\le\pi.
$$

Put $\alpha=(1+r)/2$, $\beta=(1-r)/2$, $\Lambda=\log(\alpha/\beta)$, $m=m(\alpha,\beta)=r/\Lambda$, $u=\cos^2(\omega/2)$, $v=\sin^2(\omega/2)$, $\theta=\sin\omega/2$, $s=uv=\theta^2$, and $a=\alpha u+\beta v=p_{00}$. If $E=|0\rangle\langle0|$ and $P_\pm$ are the spectral projections of $p$, use exactly the weight of (1129.3), equivalently (1130.4):

$$
\begin{gathered}
b_+=\frac{4(\alpha-m)}{\Lambda},\qquad b_-=\frac{4(m-\beta)}{\Lambda},\qquad
\delta=\frac{2\beta rv}{a},\\
\mathcal A_p=\frac{4pEp}{a}+b_+P_++b_-P_-+\delta I,
\qquad \operatorname{Tr}\mathcal A_p=K(r)=4(\alpha+m).
\end{gathered}
\tag{1132.1}
$$

This weight is positive. The trace identity follows from $b_++b_-=4m$ and $r^2uv=a(1-a)-\alpha\beta$. At $r=0$ its continuous expression in the original retained basis is $\mathcal A_{I/2}=\operatorname{diag}(3,1)$ and $K(0)=4$.

Here $q_p$ is the scalar squared dual (1128.9), including all Hermitian test coordinates. For precision, with $B_p=\mathrm D\log_p$, it is the squared dual of $\operatorname{Tr}DN_p(A,s_0,w)$ for the real positive quadratic cost

$$
\begin{gathered}
\lambda_p(A,s_0,w)=\tfrac12\operatorname{Tr}AB_p(A)-s_0A_{00}+\tfrac a2s_0^2+a|w|^2,\\
N_p(A,s_0,w)=A-\begin{pmatrix}as_0&cs_0/2+a\bar w\\cs_0/2+aw&2c\operatorname{Re}w\end{pmatrix},
\quad A=A^*,\quad\operatorname{Tr}A=0,\quad s_0\in\mathbb R,\quad w\in\mathbb C,
\end{gathered}
$$

where $c=p_{01}$. The pair quantity $q_{xy}$ is the squared dual of $2\operatorname{Re}\operatorname{Tr}Z^*M_{xy}$ for the full complex cost and residual (1128.10). Explicitly, for traceless complex $X=\left(\begin{smallmatrix}h_0&z_0\\q_0&-h_0\end{smallmatrix}\right)$ and independent $s_0,w,w'\in\mathbb C$, define

$$
\begin{gathered}
\mathcal B_{xy}(X)=\sum_{i,l}\frac{P_iXP_l}{m(p_ix,p_ly)},\qquad
f_x=\frac{\sqrt x}{\sqrt x+\sqrt y},\quad f_y=1-f_x,\\
L_{xy}=\operatorname{Tr}X^*\mathcal B_{xy}(X)-\frac{2\operatorname{Re}(\bar h_0s_0)}{m(x,y)}
+\frac{a|s_0|^2}{m(x,y)}+\frac{a|w|^2}{x}+\frac{a|w'|^2}{y},\\
M_{xy}=X-\begin{pmatrix}as_0&cf_ys_0+a\sqrt{x/y}\,w'\\cf_xs_0+a\sqrt{y/x}\,w&c(\sqrt{y/x}\,w+\sqrt{x/y}\,w')\end{pmatrix}.
\end{gathered}
\tag{1132.2}
$$

The supremum of the squared pairing divided by $L_{xy}$ is $q_{xy}(Z)$. In physical coordinates $w=W_{jk}$ and $w'=\overline{W_{kj}}$ are independent. Neither $X$ nor $Z$ is restricted to be Hermitian.

**Theorem 1132.1 (Every balanced pair and a uniform adjacent ratio strip).** The weight (1132.1) satisfies

$$
q_p(D)\le\operatorname{Tr}\mathcal A_pD^2\quad(D=D^*),\qquad
q_{xx}(Z)\le x\operatorname{Tr}\mathcal A_p(ZZ^*+Z^*Z)\quad(x>0,\ Z\in M_2(\mathbb C))
\tag{1132.3}
$$

for every faithful $p$, including $r=0$, and every coherence phase. For $0<r<1$ the normalized balanced gap is positive definite except at $\omega=0$, where exactly its two cross coordinates have zero eigenvalue.

For every $I=[r_0,r_1]\subset(0,1)$ there are $\varepsilon_I,c_I>0$ such that, for $x+y=1$, $\eta=\log(x/y)$, every orientation and $|\eta|\le\varepsilon_I$, the exact full complex pair gap satisfies

$$
\mathcal M(r,\omega,\eta)\succeq c_I\bigl[\sin^2(\omega/2)+\eta^2\bigr]I_4.
\tag{1132.4}
$$

In particular the pair budget with $x\ne y$ in (1129.5) holds on this strip. For every $R<1$ there is also $\varepsilon(R)>0$ such that both budgets hold simultaneously at all $0\le r\le R$, every orientation and phase, and $|\log(x/y)|\le\varepsilon(R)$, without an asserted positive uniform matrix gap at $r=0$.

Consequently, for each fixed finite faithful environmental density $\tau$, every admissible physical tangent of Theorem 1128.1 obeys

$$
\max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(r),\qquad
\|M_{\rm phys}\|_1^2\le K(r)L_{\rm phys},
\tag{1132.5}
$$

whenever either $\tau=I_n/n$ and $p$ is any faithful qubit, or $r\in I$ and $\log(\lambda_{\max}(\tau)/\lambda_{\min}(\tau))\le\varepsilon_I$. The latter condition may instead use $0\le r\le R$ and $\varepsilon(R)$. Environment dimension is arbitrary and finite. These are bounds for the physical Hessian with both original marginal constraints, and for its pointwise limiting actual ratio. They do not assert a nonlinear universal bound on $C(2)$.

### 1132.2. The original complex gap and the positive-base reduction

*Proof of Theorem 1132.1.* We first recall the exact matrix being certified, so that the normalization and the complex coordinates are explicit. Normalize $x+y=1$ and use the ordered eigenbasis $(+,-)$ of $p$. With $z=(Z_{++},Z_{+-},Z_{-+},Z_{--})^T$, set

$$
\begin{gathered}
h=m(x,y),\quad n_+=m(\alpha x,\beta y)/h,\quad n_-=m(\beta x,\alpha y)/h,\quad\gamma=1-n_+-n_-,\\
f_+=\frac{\alpha\sqrt x+\beta\sqrt y}{\sqrt x+\sqrt y},\quad
f_-=\frac{\beta\sqrt x+\alpha\sqrt y}{\sqrt x+\sqrt y},\quad d=a^2+\gamma s,\\
R=(a\alpha,\theta(f_+-n_+),\theta(f_--n_-),a\beta)^T,\\
S=\begin{pmatrix}\alpha\beta&0&0&-\alpha\beta\\0&n_+&0&0\\0&0&n_-&0\\-\alpha\beta&0&0&\alpha\beta\end{pmatrix},\\
F=(\alpha u,\alpha\theta,\beta\theta,\beta v)^T,\qquad G=(\alpha u,\beta\theta,\alpha\theta,\beta v)^T.
\end{gathered}
$$

The exact gap, with no discarded coordinates, is (1129.7):

$$
\begin{aligned}
\mathcal M={}&\operatorname{diag}(b_++\delta,xb_++yb_-+\delta,xb_-+yb_++\delta,b_-+\delta)\\
&+\frac4a(xFF^T+yGG^T)-4h(S+RR^T/d).
\end{aligned}
\tag{1132.6}
$$

For clarity, the source inverse in (1132.2), after the retained trace constraint, is $\Omega_0=hS$. Completing the independent complex $s_0$ square leaves its scalar cost $d/h$ and residual vector $R$. The source dual is thus $4h(S+RR^T/d)$. The independent $w,w'$ duals leave the positive slack $4(xFF^T+yGG^T)/a$ from the $4pEp/a$ budget. This explains the pairing factor four and the original order of the two environmental eigenvalues. For $z=z_R+iz_I$, the real symmetric matrix satisfies $z^*\mathcal Mz=z_R^T\mathcal Mz_R+z_I^T\mathcal Mz_I$.

At $x=y=1/2$, exactly $h=1/2$, $n_+=n_-=m$, and $f_+=f_-=1/2$. Put

$$
g=1-2m,\qquad b_+=(1-g)(r+g)/r,\qquad b_-=(1-g)(r-g)/r.
$$

Thus $\gamma=g$ depends on $r$; it is not a free physical parameter. The gap commutes with exchange of its two cross coordinates. On their antisymmetric vector it has eigenvalue

$$
\lambda_a=\delta+2r^2s/a.
\tag{1132.7}
$$

On the orthonormal ordered slice $(++, (+- + -+)/\sqrt2, --)$ it is

$$
\begin{gathered}
M_s=P+\frac4a ww^T-\frac2d R_sR_s^T,\qquad d=a^2+gs,\\
P=\begin{pmatrix}b_++\delta-2\alpha\beta&0&2\alpha\beta\\0&\delta&0\\2\alpha\beta&0&b_-+\delta-2\alpha\beta\end{pmatrix},\\
w=(\alpha u,\sqrt{s/2},\beta v)^T,\qquad R_s=(a\alpha,g\sqrt{s/2},a\beta)^T.
\end{gathered}
\tag{1132.8}
$$

The mean inequalities proved below imply $0\le g\le G=1-\sqrt{1-r^2}<r^2$. The outside block of $P-\delta I$ is $\operatorname{diag}(b_+,b_-)-2\alpha\beta(1,-1)(1,-1)^T$. Its determinant is

$$
b_+b_--2\alpha\beta(b_++b_-)=(1-g)f(g),\qquad
f(g)=r^2-g-\frac{g^2(1-g)}{r^2}.
$$

Both $b_\pm>0$. On $[0,G]$, $f'(g)=-1+(3g^2-2g)/r^2<0$, because $3g^2-2g\le g<r^2$. Since $r^2=G(2-G)$,

$$
f(G)=\frac{G(1-G)^2}{2-G}>0.
$$

The outside block is positive definite: conjugating its rank-one subtraction by $\operatorname{diag}(\sqrt{b_+},\sqrt{b_-})^{-1}$ leaves $I-tt^T$, whose only nonunit eigenvalue is its positive determinant. Consequently $P>0$ whenever $v>0$, because $\delta>0$. Set $B=P+4ww^T/a>0$.

The rank-one criterion is necessary and sufficient. Indeed, congruence by $B^{-1/2}$ sends $M_s$ to $I-2qq^T/d$, $q=B^{-1/2}R_s$. Its eigenvalues are $1,1,1-2\|q\|^2/d$. Hence $M_s\succeq0$ if and only if $2R_s^TB^{-1}R_s\le d$, and $M_s>0$ if and only if the inequality is strict. Sherman–Morrison makes that last inequality exactly

$$
2R_s^TP^{-1}R_s-
\frac{(8/a)(R_s^TP^{-1}w)^2}{1+(4/a)w^TP^{-1}w}<d.
\tag{1132.9}
$$

It remains to prove this scalar inequality. A determinant suffices here precisely because the positive matrix has only one downdate direction.

### 1132.3. Cleared determinant and the exact rational witness

All expressions in this paragraph are polynomials over $\mathbb Q[r,g,v]$, with $u=1-v$. Write $Q=raP$ and define

$$
\begin{gathered}
A=a[(1-g)(r+g)-2r\alpha\beta]+2\beta r^2v,\\
B_0=a[(1-g)(r-g)-2r\alpha\beta]+2\beta r^2v,\quad
C=2ra\alpha\beta,\quad E_0=2\beta r^2v,\quad J=AB_0-C^2,\\
L_w=E_0[B_0\alpha^2u^2+A\beta^2v^2-2C\alpha\beta uv]+Js/2,\\
L_R=E_0a^2[B_0\alpha^2+A\beta^2-2C\alpha\beta]+Jg^2s/2,\\
c_x=\beta(a-gv),\quad c_z=\alpha(gu-a),\quad c_y=a\alpha\beta(v-u),\\
L_\times=\tfrac s2[Ac_x^2+B_0c_z^2+2Cc_xc_z]+E_0c_y^2,\\
N=adE_0J+4radL_w-2ra^2L_R-8r^2a^2L_\times.
\end{gathered}
\tag{1132.10}
$$

The three-dimensional rank-two determinant identity is

$$
\det(P+tww^T+qR_sR_s^T)=\det P+t\,w^T\operatorname{adj}(P)w
+q\,R_s^T\operatorname{adj}(P)R_s+tq(w\times R_s)^TP(w\times R_s).
$$

It follows by multilinearity in columns, or by the determinant lemma followed by the two-dimensional Gram determinant identity. Substituting $t=4/a$, $q=-2/d$ gives $\det M_s=N/(r^3a^4d)$. Exact polynomial division gives

$$
N=rva^2H,\quad \deg_{r,g,v}H=(9,6,4),\qquad
\det M_s=\frac{vH}{r^2a^2d}.
\tag{1132.11}
$$

The portable replay below independently obtains $H$ from the direct determinant of the original four-coordinate matrix. It also checks (1132.8) and (1132.10), rather than assuming the rank-two formula to construct the determinant.

The physical logarithmic mean lies in the arithmetic box

$$
\sqrt{\alpha\beta}\le m\le\frac{1+4\sqrt{\alpha\beta}}6.
\tag{1132.12}
$$

For a proof, put $q=\Lambda/2$, $G_0=\sqrt{\alpha\beta}$. Then $m=G_0\sinh(q)/q$ and $1/2=G_0\cosh(q)$. The lower bound is $\sinh q\ge q$. The upper bound is equivalent to

$$
\cosh q+2-3\sinh(q)/q
=\sum_{n\ge2}\frac{(2n-2)q^{2n}}{(2n+1)!}\ge0.
$$

Set $z=r/(1+\sqrt{1-r^2})\in(0,1)$. The entire interval (1132.12) is parametrized by

$$
r=\frac{2z}{1+z^2},\quad
m=\frac{1-z^2+(2/3)tz^2}{2(1+z^2)},\quad
g=\frac{2z^2(1-t/3)}{1+z^2},\quad 0\le t\le1.
$$

Clearing denominators in $H$ gives the exact identity

$$
(1+z^2)^9H(r(z),g(z,t),v)=z^4\Pi(z,t,v),\qquad
\deg\Pi=(14,6,4).
\tag{1132.13}
$$

Let $B_i^n(t)=\binom ni t^i(1-t)^{n-i}$. The finite certificate is

$$
\Pi=\sum_{i=0}^{14}\sum_{j=0}^6\sum_{k=0}^4c_{ijk}B_i^{14}(z)B_j^6(t)B_k^4(v),
\qquad c_{ijk}\ge0,\quad\min_{j,k}c_{0jk}=\frac89.
\tag{1132.14}
$$

All 525 rational numbers are specified without external data by (1132.10)–(1132.13) and the coefficient formula

$$
c_{ijk}=\sum_{a_0\le i,b_0\le j,c_0\le k}
[z^{a_0}t^{b_0}v^{c_0}]\Pi\,
\frac{\binom i{a_0}}{\binom{14}{a_0}}
\frac{\binom j{b_0}}{\binom6{b_0}}
\frac{\binom k{c_0}}{\binom4{c_0}}.
$$

The replay checks every sign and reconstructs every monomial coefficient from the resulting Bernstein expansion. Its canonical rational table has SHA-256 `39df4c376c1869e0130aa777183e86f12957a56ecf3aafdfda4993241e9724c9`. The first row is also independently identified by

$$
\Pi(0,t,v)=1-t^2/9+v(5-2t/3+t^2/9).
$$

Nonnegativity and the Bernstein partition of unity imply

$$
\Pi(z,t,v)\ge\frac89(1-z)^{14}>0\quad(0<z<1,\ 0\le t,v\le1).
\tag{1132.15}
$$

Thus $H>0$. For $v>0$, (1132.11) and the rank-one necessity and sufficiency proved above give $M_s>0$. More explicitly, the right side of (1132.9) minus its left side equals

$$
\frac{d\det M_s}{\det B}=\frac{vH}{r^2a^2\det B}>0.
$$

Together with (1132.7), this proves positivity of the full complex gap at every nonforward orientation, including the reverse endpoint.

At $v=0$ the original matrix itself, without a singular coordinate rescaling, is exactly

$$
\mathcal M=\operatorname{diag}(b_++2\alpha,0,0,b_--2\beta).
\tag{1132.16}
$$

The first outside entry is positive. For the last, $b_--2\beta=4m(m-\beta)/r-2\beta$ is increasing on (1132.12) and at $m=G_0$ equals $2\beta(1-2G_0)/r>0$. Hence exactly two complex coordinate directions saturate. In original retained coordinates the balanced limit at $r=0$ is $\operatorname{diag}(2,0,0,0)$. Homogeneity restores arbitrary balanced $x=y>0$. Finally the exact tracial identity (1128.17) says $q_{1/2,1/2}(D)=q_p(D)$ for every Hermitian $D$; its balanced budget proves the scalar assertion, including the identity and imaginary off-diagonal directions.

### 1132.4. Uniform balanced margin and the adjacent strip

We give positive compact constants to justify the ratio extension at the degenerate forward point. Since $g\le r^2$ and $r^2s=a(1-a)-\alpha\beta$, we have $d\le a-\alpha\beta\le1$ and $a\le1$. Equations (1132.11), (1132.13) and (1132.15) imply

$$
\det M_s\ge\frac{v z^2(1-z)^{14}}{576}.
$$

Indeed $r^2=4z^2/(1+z^2)^2$ and $(1+z^2)^7\le128$. Also $P\preceq4I$: $b_\pm\le4m\le2$ and $\delta\le2$. The identity $\|w\|^2=a^2+r^2s/2\le a$ yields $0<M_s\preceq B\preceq8I$ for $v>0$. Therefore its least eigenvalue is at least $\det(M_s)/64$. The antisymmetric eigenvalue satisfies $\lambda_a\ge\delta\ge2\beta rv$.

For $I=[r_0,r_1]$, write $\beta_0=(1-r_1)/2$ and $z_i=z(r_i)$, and set

$$
c_{\rm bal}=\min\left\{2\beta_0r_0,\frac{z_0^2(1-z_1)^{14}}{36864}\right\}>0.
$$

Continuity at $v=0$ gives, at every orientation,

$$
\mathcal M(r,\omega,0)\succeq c_{\rm bal}v I_4\qquad(r\in I).
\tag{1132.17}
$$

Invoke precisely Theorem 1130.1: for some $e_F\in(0,1]$ and $c_F>0$, uniformly for $r\in I$ and every real ratio $\eta$,

$$
\mathcal M(r,\kappa,\eta)\succeq c_F[\kappa^2+\min\{\eta^2,1\}]I_4\quad(|\kappa|\le e_F).
$$

Here $\kappa=\tan(\omega/2)$. Put $v_F=e_F^2/(1+e_F^2)$. The entries of (1132.6) are analytic near $I\times[0,\pi]\times[-1,1]$: the logarithmic-mean coincidences are removable, $a\ge\beta_0$ and $d\ge a^2$. Thus the explicitly defined number

$$
L_I=1+\sup_{r\in I,\,0\le\omega\le\pi,\,|\eta|\le1}
\|\partial_\eta\mathcal M(r,\omega,\eta)\|
$$

is finite. Choose

$$
\varepsilon_I=\min\{1,c_{\rm bal}v_F/(2L_I)\},\qquad
c_I=\min\{c_F,c_{\rm bal}v_F/4\}.
\tag{1132.18}
$$

If $v\le v_F$, then $\kappa\le e_F$ and $\kappa^2\ge v$, so the forward theorem proves (1132.4). If $v\ge v_F$, (1132.17) and integration of the derivative give

$$
\mathcal M(r,\omega,\eta)\succeq(c_{\rm bal}v-L_I|\eta|)I_4
\succeq\tfrac12c_{\rm bal}v I_4
\succeq\tfrac12c_{\rm bal}v_F I_4.
$$

Since $v+\eta^2\le2$, this also gives (1132.4) with (1132.18). In particular, the forward degeneracy is handled by its proved joint angular-ratio estimate, not by a bare continuity assertion at a singular matrix.

For $0\le r\le R<1$, use the small-radius all-ratio result of Theorem 1131.1(ii). Choose its $r_*>0$. If $R>r_*$, combine it with (1132.18) on $[r_*/2,R]$. If $R\le r_*$, it already supplies the whole positive-radius interval. At $r=0$, in original retained coordinates the exact gap is $\operatorname{diag}(3-2h,1-2h,1-2h,1-2h)\succeq0$ for every ratio. This proves the assertion with $\varepsilon(R)>0$.

### 1132.5. Full physical assembly, original marginals and phase

For a fixed environmental eigenbasis and a single full Hermitian contraction $T$, Proposition 1128.2 gives exactly

$$
Q_{p,\tau}(T)=\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)
+\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk}),\qquad\bar T=\sum_j\tau_jT_{jj}.
$$

All pairs are balanced if $\tau=I_n/n$. If its spectral log-diameter is at most $\varepsilon_I$, every pair has $|\log(\tau_j/\tau_k)|\le\varepsilon_I$. In either case the proved scalar and pair budgets give

$$
Q_{p,\tau}(T)\le\sum_j\tau_j\operatorname{Tr}\mathcal A_p(T^2)_{jj}
=\operatorname{Tr}(\mathcal A_p\otimes\tau)T^2\le\operatorname{Tr}\mathcal A_p=K(r).
$$

Only the nonnegative centering term $q_p(\bar T)$ has been dropped. No separate optimization of different blocks of $T$ occurs. The corresponding Riesz assembly uses scalar vectors at $T_{jj}-\bar T$ and independent complex pair vectors at $T_{jk}$; it places $X,X^*$ in $H_{jk},H_{kj}$, $s_0,\bar s_0$ in $S_{jk},S_{kj}$, and $w,\overline{w'}$ in $W_{jk},W_{kj}$. Every source pair has retained trace zero and all scalar vectors have weighted mean zero. Consequently $\operatorname{Tr}_EH=\operatorname{Tr}_BH=0$ in the reduced gauge, $S$ is Hermitian traceless, and $W$ is arbitrary complex traceless. Trace duality proves (1132.5). For $n=1$ the reduced tangent space is zero and $Q=0$.

We spell out the physical interpretation to distinguish the two original marginals from marginals of the return. For general Hermitian traceless $S,D$, complex traceless $W$, and $H=H^*$ with $\operatorname{Tr}_EH=0$, $\operatorname{Tr}_BH=D$, let

$$
\begin{gathered}
C_\epsilon=\frac{\epsilon^2(S-D)}{1+\epsilon^2},\quad
\rho_{\epsilon,t}=p\otimes\tau+t(H+p\otimes C_\epsilon),\\
\sigma_{\epsilon,t}=\frac1{1+\epsilon^2}
\begin{pmatrix}\epsilon^2(\tau+tS)&\epsilon tW^*\\\epsilon tW&\tau+tD\end{pmatrix},\qquad
Q_\epsilon=\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2}.
\end{gathered}
\tag{1132.19}
$$

For small $|t|$ these are faithful density matrices, uniformly in $\epsilon>0$, by the positive Schur complement $\tau+tS-t^2W^*(\tau+tD)^{-1}W$ and a positive neighborhood of $p\otimes\tau$. Direct partial traces give

$$
\operatorname{Tr}_E\rho_{\epsilon,t}=p,\quad
\operatorname{Tr}_E\sigma_{\epsilon,t}=Q_\epsilon,\qquad
\operatorname{Tr}_B\rho_{\epsilon,t}=\operatorname{Tr}_B\sigma_{\epsilon,t}
=\tau+t(D+C_\epsilon).
\tag{1132.20}
$$

In particular the environmental identity holds entry by entry, including off-diagonal entries; it uses the full $C_\epsilon$. The retained identity uses $\operatorname{Tr}W=\operatorname{Tr}S=\operatorname{Tr}D=0$.

For completeness the physical cost and residual are exactly (1128.3). With $R_0=p\otimes\tau$, $B_{R_0}=\mathrm D\log_{R_0}$, $T_0=\sqrt\tau$, $U_0=\mathrm D\sqrt\tau(S)$, $V_0=\mathrm D\sqrt\tau(D)$, and $b=1-a$, they are

$$
\begin{aligned}
L_{\rm phys}={}&\tfrac12\operatorname{Tr}HB_{R_0}(H)-\operatorname{Tr}H_{00}B_\tau(S)
-\operatorname{Tr}H_{11}B_\tau(D)\\
&+\tfrac a2\operatorname{Tr}SB_\tau(S)+\tfrac b2\operatorname{Tr}DB_\tau(D)
+a\operatorname{Tr}W^*\tau^{-1}W,\\
F_{00}={}&aS,\quad F_{01}=c(U_0T_0+T_0V_0)+aT_0W^*T_0^{-1},\quad F_{10}=F_{01}^*,\\
F_{11}={}&bD+c(T_0^{-1}WT_0+T_0W^*T_0^{-1}),\qquad M_{\rm phys}=H-F.
\end{aligned}
\tag{1132.21}
$$

The gauge $(H,S,D,W)\mapsto(H-p\otimes D,S-D,0,W)$ preserves these quantities, by $B_{R_0}(p\otimes D)=I\otimes B_\tau(D)$ and the Sylvester identity for $\mathrm D\sqrt\tau$. Thus the reduced assembly restores all the original constraints.

Let $Y$ be the actual ordinary Petz return of (1128.1), and $\Delta=D(\rho\Vert\sigma)-D(p\Vert Q_\epsilon)$. Theorem 1128.1, for each fixed faithful datum and tangent, gives along $\epsilon=t^4$

$$
\Delta_{t^4,t}=t^2L_{\rm phys}+o(t^2),\qquad
\rho_{t^4,t}-Y_{t^4,t}=tM_{\rm phys}+o(t).
$$

When $L_{\rm phys}>0$, (1132.5) bounds the limiting actual finite ratio by $K(r)$. If $L_{\rm phys}=0$, the inherited exact characterization is $H=p\otimes D$, $S=D$, $W=0$, and the finite paths are products with identical environmental state, zero loss and zero residual.

Finally let $U_\phi=\operatorname{diag}(e^{i\phi},1)$. Set $p'=U_\phi pU_\phi^*$, $H'=(U_\phi\otimes I)H(U_\phi^*\otimes I)$, and $W'=e^{-i\phi}W$, leaving $S,D,\tau$ fixed. Then both $\rho$ and $\sigma$ in (1132.19) are conjugated by $U_\phi\otimes I$, since $U_\phi$ commutes with $Q_\epsilon$. Their ordinary Petz return is conjugated by the same unitary. Both original partial-trace identities, the loss, trace norm and tangent cost are preserved, and $\mathcal A_{p'}=U_\phi\mathcal A_pU_\phi^*$. This proves every phase assertion. $\square$

### 1132.6. Provenance, scope and portable exact replay

The antecedent is the immutable Theory commit `cbe2a04d7d6b62ec9aeb1501d934044c3a275fe6`, Continuation XX blob `e0a001b351bc58a67b96cf564adf519bef8639d2`, full SHA-256 `8f46946bd0079af337ba758dd2a133d2e2a02e348c7486490e6e61f40d584d22` (5,000 lines). In particular the use of §1131 is of the published Theorem 1131.1(ii), not an uncommitted sibling draft: this object equals exactly the 4,864-line volume at `241b107f1f10c0b9ba4e1b6acd32ff4478d7e0bb`, blob `b159c103d78808b779b90718e2f63a2a2afcf236`, followed by the 136-line §1131 append of SHA-256 `f17afb6a59fbc2d35b91dd6367e247d9f30ac488ef6c8bcec5375a665a3dac9e`. No bytes of that preceding volume are changed here.

The physical Hessian, complex dual, tracial identity and exact marginal transport are inherited from §1128. The adaptive weight and full gap are §§1129–1130; the scalar lemma and optimized coefficient have their antecedents in §1126 and XVIII Theorem 1079.2, with the row/column antecedents and correction specified in §1128. The forward joint estimate is Theorem 1130.1. The small-radius input used only to extend the ratio strip through $r=0$ is precisely Theorem 1131.1(ii). The tracial-environment Hessian consequence was already known as Theorem 1128.3; the present strengthening is validity of this particular adaptive weight everywhere on the balanced slice, its strict nonforward matrix gap, and the adjacent ratio neighborhood. These are `repo-derived` results; exhaustive literature novelty is not asserted.

The supplied initial Codex derivation, using a coordinator-supplied positive-base reduction, produced the determinant and Bernstein certificate. This serial independent Codex audit reconstructed the original matrix and a direct determinant without importing the author's implementation, regenerated the entire coefficient table, checked the sealed author sources and their unchanged replay, and checked the analytic and physical arguments above. The draft follows the repository's `theory-volume-template` skill at the stated immutable pin. There was no additional Pro/oracle review, parallel reviewer vote or Lean run. Publication and ingestion are separate operations owned by the existing Theory writer; preparation of this manuscript does not claim either occurred.

General larger-radius arbitrary-ratio orientations and validity of the adaptive ansatz on that entire domain remain open. There is no uniform strip width as $r\to1$, no claimed uniform finite-loss remainder over escaping spectra, dimension or tangent norms, and no inference about the nonlinear universal $C(2)$ or $C(2)=6$. Any later enlarged-ratio or nonlinear assertion needs its own proof.

The following source is self-contained, uses Python 3 and SymPy only for exact rational polynomial arithmetic, and performs no file writes. Save it as `replay.py` and run `PYTHONDONTWRITEBYTECODE=1 python3 replay.py` with assertions enabled. Its direct matrix calculation reduces the relation $\theta^2=uv$ exactly. It uses the unnormalized symmetric basis $(e_0,e_1+e_2,e_3)$, whose Gram determinant is $2$, avoiding a coordinate congruence that becomes singular at the endpoints. Its polynomial identities are finite exact verifications; the infinite-domain sign and ratio conclusions follow from the proofs above.

```python
"""Exact independent replay for Theory XXI section 1132 (Python 3 + SymPy).
Run with assertions enabled: PYTHONDONTWRITEBYTECODE=1 python3 replay.py
No input files, floating arithmetic, network access, or file writes are used.
"""
from itertools import product
from math import comb
from sympy.polys.rings import ring
from sympy.polys.domains import QQ


def main():
    K, r, g, v, theta = ring('r,g,v,theta', QQ)
    u, s = 1-v, v*(1-v)
    al, be = (1+r)/2, (1-r)/2
    a = al*u+be*v
    d = a*a+g*s
    den = r*a*a*d

    def red(poly):
        out = K.zero
        for (i,j,k,l), c in poly.items():
            out += c*r**i*g**j*v**k*theta**(l % 2)*s**(l//2)
        return out

    # Original (1129.7), at x=y=1/2, multiplied by den.
    # theta^2=uv is reduced exactly; no singular coordinate congruence.
    F = [al*u, al*theta, be*theta, be*v]
    G = [al*u, be*theta, al*theta, be*v]
    R = [a*al, g*theta/2, g*theta/2, a*be]
    bn = [(1-g)*(r+g), r*(1-g), r*(1-g), (1-g)*(r-g)]
    S2 = [[K.zero for j in range(4)] for i in range(4)]
    for i, val in enumerate([2*al*be,1-g,1-g,2*al*be]):
        S2[i][i] = val
    S2[0][3] = S2[3][0] = -2*al*be
    full = [[red((a*a*d*bn[i]+2*be*r*r*a*d*v if i==j else K.zero)
                 +2*r*a*d*(F[i]*F[j]+G[i]*G[j])
                 -r*a*a*d*S2[i][j]-2*r*a*a*R[i]*R[j])
             for j in range(4)] for i in range(4)]
    swap = [0,2,1,3]
    assert all(full[i][j]==full[swap[i]][swap[j]] for i,j in product(range(4), repeat=2))
    anti = [0,1,-1,0]
    la = 2*be*r*r*a*d*v+2*r**3*a*d*s
    assert all(sum(full[i][j]*anti[j] for j in range(4))==la*anti[i] for i in range(4))
    basis = [[1,0,0,0],[0,1,1,0],[0,0,0,1]]
    mat = [[sum(basis[i][k]*full[k][l]*basis[j][l]
                for k,l in product(range(4), repeat=2)) for j in range(3)] for i in range(3)]

    # Rank-one downdate form, in the same unnormalized symmetric basis.
    Pn = [[K.zero for j in range(3)] for i in range(3)]
    Pn[0][0] = a*(1-g)*(r+g)+2*be*r*r*v-2*r*a*al*be
    Pn[2][2] = a*(1-g)*(r-g)+2*be*r*r*v-2*r*a*al*be
    Pn[0][2] = Pn[2][0] = 2*r*a*al*be
    Pn[1][1] = 4*be*r*r*v
    w, rr = [al*u,theta,be*v], [a*al,g*theta,a*be]
    expected = [[red(a*d*Pn[i][j]+4*r*a*d*w[i]*w[j]-2*r*a*a*rr[i]*rr[j])
                 for j in range(3)] for i in range(3)]
    assert mat == expected

    def det3(M):
        return red(M[0][0]*red(M[1][1]*M[2][2]-M[1][2]*M[2][1])
                   -M[0][1]*red(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                   +M[0][2]*red(M[1][0]*M[2][1]-M[1][1]*M[2][0]))

    # det(mat)=2 den^3 det(M_s); the factor 2 is the basis Gram determinant.
    H, rem = divmod(det3(mat), 2*r*v*a**4*d*d)
    assert not rem and H.degrees() == (9,6,4,0)
    A, B, C, E = Pn[0][0], Pn[2][2], Pn[0][2], Pn[1][1]/2
    J = A*B-C*C
    Lw = E*(B*al*al*u*u+A*be*be*v*v-2*C*al*be*u*v)+J*s/2
    LR = E*a*a*(B*al*al+A*be*be-2*C*al*be)+J*g*g*s/2
    cx, cz, cy = be*(a-g*v), al*(g*u-a), a*al*be*(v-u)
    Lc = s*(A*cx*cx+B*cz*cz+2*C*cx*cz)/2+E*cy*cy
    N = a*d*E*J+4*r*a*d*Lw-2*r*a*a*LR-8*r*r*a*a*Lc
    assert N == r*v*a*a*H
    # Positive-base determinant identity, including its r^2 clearing factor.
    assert ((1-g)**2*(r*r-g*g)-4*al*be*r*r*(1-g)
            == (1-g)*(r*r*(r*r-g)-g*g*(1-g)))
    r2_at_G = g*(2-g)
    assert r2_at_G*r2_at_G-g*r2_at_G-g*g*(1-g) == g*g*(1-g)**2
    assert a*(1-a)-al*be == r*r*s
    assert al*al*u*u+be*be*v*v+s/2 == a*a+r*r*s/2
    # At v=0 the ORIGINAL matrix is diagonal with exactly two zero entries.
    forward = [[entry.evaluate(3,0).evaluate(2,0) for entry in row] for row in full]
    assert all(forward[i][j]==0 for i,j in product(range(4), repeat=2) if i!=j or i in (1,2))
    assert forward[0][0] == (a*a*d*(bn[0]+2*r*al)).evaluate(3,0).evaluate(2,0)
    assert forward[3][3] == (a*a*d*(bn[3]-2*r*be)).evaluate(3,0).evaluate(2,0)

    # Rational logarithmic-mean box and denominator clearing.
    Z, z, t, vv = ring('z,t,v', QQ)
    D = 1+z*z
    mnum, Gnum = (1-z*z+2*t*z*z/3)/2, (1-z*z)/2
    assert mnum-Gnum == t*z*z/3
    assert (3-z*z)/6-mnum == (1-t)*z*z/3
    assert D-2*mnum == 2*z*z*(1-t/3)
    assert 4*z*z-2*z*z*D == 2*z*z*(1-z*z)
    numerator = Z.zero
    assert max(i+j for i,j,k,l in H) == 9
    for (i,j,k,l), c in H.items():
        assert l==0
        numerator += c*(2*z)**i*(2*z*z*(1-t/3))**j*vv**k*D**(9-i-j)
    Pi, rem = divmod(numerator,z**4)
    assert not rem and Pi.degrees()==(14,6,4)
    # Direct multivariate monomial-to-Bernstein conversion, then inverse.
    coefficients = {}
    for i,j,k in product(range(15),range(7),range(5)):
        coefficients[i,j,k] = sum(c*QQ(comb(i,a0),comb(14,a0))
                                 *QQ(comb(j,b0),comb(6,b0))*QQ(comb(k,c0),comb(4,c0))
                                 for (a0,b0,c0),c in Pi.items() if a0<=i and b0<=j and c0<=k)
    assert len(coefficients)==525 and min(coefficients.values())==0
    assert min(c for (i,j,k),c in coefficients.items() if i==0)==QQ(8,9)
    reconstruction = sum(c*comb(14,i)*z**i*(1-z)**(14-i)
                          *comb(6,j)*t**j*(1-t)**(6-j)
                          *comb(4,k)*vv**k*(1-vv)**(4-k)
                          for (i,j,k),c in coefficients.items())
    assert reconstruction == Pi
    assert Pi.evaluate(z,0)==(1-t*t/9+vv*(5-2*t/3+t*t/9)).evaluate(z,0)
    rows = ['Each row: z-Bernstein index i, v-Bernstein index k, then t-Bernstein coefficients j=0,...,6.']
    for i,k in product(range(15),range(5)):
        rows.append(f'{i} {k}: '+' '.join(str(coefficients[i,j,k]) for j in range(7)))
    import hashlib
    table_hash = hashlib.sha256(('\n'.join(rows)+'\n').encode()).hexdigest()
    assert table_hash=='39df4c376c1869e0130aa777183e86f12957a56ecf3aafdfda4993241e9724c9'
    print('Original full complex split, direct determinant, rank-two factors: PASS')
    print('525 exact nonnegative Bernstein coefficients; first z row >= 8/9: PASS')
    print('Full coefficient reconstruction and sealed table SHA-256: PASS')
    print('Logarithmic-mean box parametrization and forward endpoint: PASS')
    print('ALL_FINITE_CHECKS_PASSED')


if __name__ == '__main__':
    main()
```

## 追加锚（本行以下为增补区）

## 1133. A logarithmic ratio threshold for the faithful-boundary Petz Hessian

**Theorem 1133.1 (Every orientation at large environmental ratio).** Use the physical Hessian, adaptive weight and full complex gap of §1132. For $0<r<1$, set $\Lambda=\log(\alpha/\beta)$ and normalize $x+y=1$. Set
$$
 B=\operatorname{diag}(b_+,xb_++yb_-,xb_-+yb_+,b_-).
$$
For every retained orientation and coherence phase,
$$
 |\log(x/y)|\ge16(1+\Lambda)
 \quad\Longrightarrow\quad
 \mathcal M(r,\omega,\log(x/y))\succeq\frac{13}{96}B .
\tag{1133.1}
$$
This certifies the pair inequality $q_{xy}(Z)\le
x\operatorname{Tr}\mathcal A_pZZ^*+y\operatorname{Tr}\mathcal A_pZ^*Z$ for
arbitrary complex $Z$ and arbitrary common normalization of $x,y>0$.
At $r=0$ the same threshold and comparison hold with $B=I_4$.

**Proof.** First take $\eta=\log(x/y)\ge16(1+\Lambda)$ and set $q=e^{-\eta}$. In (1132.6), $h=(1-q)/[(1+q)\eta]\le1/\eta$, and direct substitution into the logarithmic means gives
$$
 n_+=\frac{(\alpha-\beta q)\eta}{(1-q)(\eta+\Lambda)},\qquad
 n_-=\frac{(\beta-\alpha q)\eta}{(1-q)(\eta-\Lambda)},\qquad
 \gamma=\frac{\Lambda(\eta r\coth(\eta/2)-\Lambda)}{\eta^2-\Lambda^2}.
\tag{1133.2}
$$
The ratios $n_\pm$ are averages of $\alpha^t\beta^{1-t}$ and
$\beta^t\alpha^{1-t}$, respectively, against the probability density
$x^ty^{1-t}/h$ on $[0,1]$. Together with (1133.2) this yields
$$
 0\le\alpha-n_+\le\frac{\alpha\Lambda}{\eta+\Lambda},\qquad
 0\le n_--\beta\le\frac{\beta\Lambda}{\eta-\Lambda},\qquad n_-\le\frac43\beta .
\tag{1133.3}
$$
Also $\Lambda/r=\Lambda+2\Lambda/(e^\Lambda-1)\le\Lambda+2$. Hence $\eta\ge2\Lambda/r$ and (1133.2) gives $\gamma\ge\Lambda r/(2\eta)>0$.

The difference of $f_+$ from $\alpha$ and that of $f_-$ from $\beta$ have absolute value $r\sqrt q/(1+\sqrt q)$. Since $r/\beta=e^\Lambda-1\le\Lambda e^\Lambda$ and $\eta\ge4(1+\Lambda)$, we have
$$
 \eta e^{\Lambda-\eta/2}\le \eta e^{-1-\eta/4}\le4/e^2<1,\qquad
 |f_+-n_+|\le 2\alpha\Lambda/\eta,\qquad
 |f_--n_-|\le 3\beta\Lambda/\eta .
\tag{1133.4}
$$
For the last two inequalities use (1133.3), $\eta-\Lambda\ge3\eta/4$ and $\beta\le\alpha$.

The integral formulas $b_+=4\int_0^1t\alpha^t\beta^{1-t}\,dt$ and
$b_-=4\int_0^1(1-t)\alpha^t\beta^{1-t}\,dt$ give $b_\pm\ge2\beta$.
Using $1-e^{-t\Lambda}\ge t\Lambda/(1+t\Lambda)$ in
$\alpha-m=\alpha\int_0^1(1-e^{-t\Lambda})\,dt$ also gives
$b_+\ge 2\alpha/(1+\Lambda)$. As $x\ge1/2$,
$$
 B_{22}\ge\alpha/(1+\Lambda),\qquad B_{33}\ge\beta
\tag{1133.5}
$$
in one-based indices. In the two outside coordinates $S$ is the rank-one form
$\alpha\beta|z_{++}-z_{--}|^2$, with norm relative to their diagonal
budget at most $\alpha\beta(1/b_++1/b_-)\le\alpha$. The two other
relative diagonal entries are at most $1+\Lambda$ and $4/3$ by
(1133.3) and (1133.5). Thus $S\preceq\frac43(1+\Lambda)B$.

The relative norm of $RR^*/d$ is $R^*B^{-1}R/d$. Since
$d=a^2+\gamma\theta^2$, the outside contributions are bounded by
$\alpha^2/b_++\beta^2/b_-\le(1+\Lambda)/2$. The other two
contributions sum to at most
$$
\begin{aligned}
 \frac{1}{\gamma}
 \left[\frac{4\alpha(1+\Lambda)\Lambda^2}{\eta^2}
       +\frac{9\beta\Lambda^2}{\eta^2}\right]
 &\le [8\alpha(1+\Lambda)+18\beta]\frac{\Lambda}{\eta r}\\
 &\le\frac{26(1+\Lambda)^2}{\eta}
 \le\frac{13}{8}(1+\Lambda).
\end{aligned}
\tag{1133.6}
$$
Here $8\alpha+18\beta\le13$ and $\Lambda/r\le2(1+\Lambda)$.
Inserting the two relative norms in (1132.6) gives
$$
 4h(S+RR^*/d)\preceq
 \frac{4(1+\Lambda)}{\eta}
 \left(\frac43+\frac12+\frac{13}{8}\right)B
 \preceq\frac{83}{96}B.
$$
The remaining slack terms in (1132.6) are positive semidefinite. Exchanging
$x,y$ exchanges the cross coordinates and $F,G$, and carries $B$ and
$\mathcal M$ by the same permutation. At the tracial radius use the
original-basis gap $\operatorname{diag}(3-2h,1-2h,1-2h,1-2h)$
from §1132.4 and $h\le1/16$. Conjugation by the retained phase unitary
of §1132.5 gives the same comparison in the conjugated basis. Homogeneity
restores the common environmental scale. $\square$

**Corollary 1133.2 (Separated clusters of environmental eigenvalues).**
Fix $0\le R<1$, put $\Lambda_R=\log((1+R)/(1-R))$, and use the
adjacent-strip constant $\varepsilon(R)$ of Theorem 1132.1. Suppose a finite faithful environment state has its
logarithms of eigenvalues partitioned into sets of diameter at most
$\varepsilon(R)$, with every two logarithms in different sets at
distance at least $16(1+\Lambda_R)$. For every retained radius
$r\le R$ and every orientation and phase, the physical Hessian and its
pointwise limiting actual ratio along $\epsilon=t^4$ obey the bounds of
(1132.5), with the same
$K(r)=4(\alpha+m)$. The number and sizes of the sets are arbitrary.

**Proof.** Apply Theorem 1132.1 to the scalar term and to every pair in
one set. Apply Theorem 1133.1 between different sets. These local
inequalities bound the exact dual assembled on the same Hermitian
contraction of Proposition 1128.2 as in §1132.5. The nonnegative term
$q_p(\bar T)$ enters with a minus sign. The retained trace constraint
in each pair and the weighted mean constraint on the diagonal are
those of §1132.5. Thus both original partial traces hold for the
physical assembly and along the finite paths of (1132.19). Its
positive-cost ratio limit follows from (1132.20)–(1132.21). The
zero-cost case remains the product case identified there. $\square$

The relative bound uses the same adaptive budget and both marginal
constraints as §1132. Its tail starts at a multiple of the logarithm
of the retained eigenvalue ratio even as the smaller eigenvalue
approaches zero. Finer intermediate-ratio bounds and the nonlinear
uniform constant remain open. The direct compact-radius tail and
physical antecedents are in §§1130.4–1130.5 and 1132. This is a
repository-derived ordinary proof.

## 追加锚（本行以下为增补区）
