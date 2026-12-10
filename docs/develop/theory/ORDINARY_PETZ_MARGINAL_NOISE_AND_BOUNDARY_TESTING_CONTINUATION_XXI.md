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

## 1134. The logarithmic strip at the faithful boundary

**Theorem 1134.1 (A logarithmic threshold in the retained log ratio).**
There is a universal $\Lambda_0>1$ such that the exact complex gap
(1132.6) of the adaptive weight (1132.1) satisfies
$$
 \mathcal M(r,\omega,\eta)\succeq
 \frac1{132}\min\{|\eta|/\Lambda,1\}B
 \quad\text{if}\quad
 \Lambda\ge\Lambda_0,\quad |\eta|\ge16\log\Lambda ,
\tag{1134.1}
$$
where $\Lambda=\log(\alpha/\beta)$, $\eta=\log(x/y)$ and $B$ is the
diagonal budget in (1133.1). This includes every retained orientation
and coherence phase. The bound applies to the same arbitrary complex
test matrices and exact retained trace constraint as Theorem 1133.1.

**Proof.** By the pair exchange in Theorem 1133.1 take $\eta>0$. Theorem
1133.1 covers $|\eta|\ge 16(1+\Lambda)$, so it suffices for $\Lambda\ge1$
to treat $16\log\Lambda\le\eta\le32\Lambda$. Put
$$
 \kappa=\eta/\Lambda,\qquad n=\frac{\kappa}{1+\kappa},\qquad g=1-n.
$$
In this region $g\ge1/33$. Write $q=e^{-\eta}$. Both
$q\le\Lambda^{-16}$ and $\beta=(1+e^\Lambda)^{-1}=O(\Lambda^{-16})$
as $\Lambda\to\infty$. All estimates below are uniform in the stated
region and within each specified orientation range. We have
$$
 n_+=n+O(\beta+q),\qquad
 0\le n_-\le C\Lambda(\beta+q),\qquad
 \gamma=g+O(\Lambda^{-15}).
\tag{1134.2}
$$
The formula for $n_+$ is (1133.2). Since $1/h=O(\eta)=O(\Lambda)$,
the arithmetic-mean upper bound on $m(\beta x,\alpha y)$ gives the
bound for $n_-$, including the coincidence $\eta=\Lambda$. Also
$$
 |f_+-1|+|f_-|\le 2(\beta+\sqrt q)=O(\Lambda^{-8}).
\tag{1134.3}
$$
Use the exact primary scale and its ratio to the source term,
$$
 b_+=\frac4\Lambda(\alpha-r/\Lambda),\qquad
 A_0=\frac{4h}{b_+}
 =\frac{1-q}{1+q}\frac{\Lambda}{\eta(\alpha-r/\Lambda)} .
\tag{1134.4}
$$
Then $B_{11}=b_+$, $B_{22}/b_+=1+O(q)$, and
$B_{33},B_{44}\asymp\Lambda^{-2}$. Here $b_-=4(r/\Lambda-\beta)/\Lambda$
and $yb_+=O(q/\Lambda)$. The same estimates give $\gamma\ge1/66$
for large $\Lambda$.

First suppose $u\le\beta$. Then $a\le u+\beta\le2\beta$ and
$\delta=2\beta r(1-u)/a\ge r(1-\beta)$. The source norm
$\|S+RR^*/d\|$ stays bounded using $d\ge a^2$,
$d\ge\theta^2/66$, and $0\le n_\pm,f_\pm\le1$.
Thus $4h(S+RR^*/d)$ has norm $O(1/\eta)=o(1)$, and (1132.6)
gives $\mathcal M\succeq B$ on this orientation range.

For $u\ge\beta$ put $d_0=u^2+g\theta^2$, where $\theta^2=u(1-u)$.
We have $d_0\ge gu$ and $|a-u|\le\beta$. In particular
$$
 \frac{|a^2-u^2|}{d_0}\le\frac{3\beta}{g},\qquad
 \frac{\theta^2}{d_0}\le\frac1g,\qquad
 \frac{|a-u|}{\sqrt{d_0}}\le\sqrt{\frac{\beta}{g}} .
\tag{1134.5}
$$
With (1134.2) these give $d/d_0=1+O(\Lambda^{-15})$.
Let $L$ be the two-coordinate matrix on the first two coordinates,
$$
 L=\begin{pmatrix}0&0\\0&n\end{pmatrix}
 +\frac1{d_0}
   \begin{pmatrix}u\\g\theta\end{pmatrix}
   \begin{pmatrix}u&g\theta\end{pmatrix}.
\tag{1134.6}
$$
Extend $L$ by zero on the other two coordinates. Uniformly for $u\ge\beta$,
$$
 4h B^{-1/2}(S+RR^*/d)B^{-1/2}=A_0 L+O(\Lambda^{-2})
\tag{1134.7}
$$
in operator norm. Indeed for $E_B=\sqrt{b_+}B^{-1/2}$ the first two
diagonal entries are $1+O(q)$ and the last two are $O(\sqrt\Lambda)$.
In $E_B S E_B$ all terms other than the primary cross entry are
$O(\Lambda\beta+\Lambda n_-)$, and that entry is $n+O(\beta+q)$.
For $E_B R/\sqrt d$, the first two entries approximate
$(u,g\theta)/\sqrt{d_0}$ within $O(\Lambda^{-8})$ using
(1134.2), (1134.3) and (1134.5). The third has size at most
$C\sqrt\Lambda(|f_-|+n_-)$ and the fourth has size at most
$C\sqrt\Lambda\beta$. These errors are $O(\Lambda^{-7})$.
The vectors have bounded norm. Multiplication by $A_0=O(\Lambda)$
leaves an error $O(\Lambda^{-2})$ in the normalized form.

In the first two coordinates put
$$
 e=(\sqrt u,\sqrt{1-u}),\qquad
 v=(-\sqrt{1-u},\sqrt u).
$$
Extend these by zero on the last two coordinates. The positive term
from $F$ in (1132.6), normalized by $B$, is $A\,ww^*$, where
$w=B^{-1/2}F/\|B^{-1/2}F\|$ and $A=4x\|B^{-1/2}F\|^2/a$.
The primary two coordinates of $F$ are
$\alpha\sqrt u\,e$ and have size at least a constant times
$\sqrt{\Lambda u}$ after normalization by $B$. The last two
coordinates have norm at most $C\Lambda\beta$, whose ratio
to $\sqrt{\Lambda u}$ is at most $C\sqrt{\Lambda\beta}$.
Also $B_{11}/B_{22}=1+O(q)$, so
$\|w-e\|=O(q+\sqrt{\Lambda\beta})$.
The bound $\alpha u\le a\le2u$ gives constants
$c'>0$ and $C'$ with $c'\Lambda\le A\le C'\Lambda$.
Consequently the normalized $F$ term equals $Aee^*$ up to
$O(\Lambda^{-2})$ in operator norm.

The vectors $e,v$ diagonalize (1134.6). In fact
$e^T(u,g\theta)=\sqrt u(g+nu)$ and
$v^T(u,g\theta)=-nu\sqrt{1-u}$. The contribution to $e^*Lv$ from
the rank-one term is $-n\sqrt{u(1-u)}$, which cancels the diagonal
term. The diagonal values are
$$
 e^*Le=1,\qquad v^*Lv=\frac{un}{g+nu}\le n .
\tag{1134.8}
$$
Thus $I-A_0L+Aee^*$ has eigenvalue at least $1-A_0+A$ on $e$,
at least $1-A_0n$ on $v$, and exactly one on the remaining
two coordinates. The first bound tends to infinity uniformly,
since $A\ge c'\Lambda$ and $A_0=O(\Lambda/\eta)=o(\Lambda)$.
By (1134.4),
$$
 A_0n=\frac{1-q}{1+q}\frac1{(1+\eta/\Lambda)(\alpha-r/\Lambda)} .
$$
For large $\Lambda$, $\alpha-r/\Lambda\ge1-2/\Lambda$. The denominator
is at most $33$ and exceeds one by at least
$(\eta-66)/\Lambda\ge\eta/(2\Lambda)$, since $\eta\ge16\log\Lambda$.
Therefore $1-A_0n\ge\eta/(66\Lambda)$. The $O(\Lambda^{-2})$ errors
in (1134.7) and in the $F$ term are absorbed by half this bound
for large $\Lambda$. The other slack terms of (1132.6) are positive.
This gives (1134.1) on the intermediate region. The small-$u$ estimate
and Theorem 1133.1 cover the other regions. The same phase conjugation
and homogeneity as in that theorem apply. $\square$

For $\Lambda\ge\Lambda_0$, an arbitrary finite faithful environment
whose distinct eigenvalues have log separations at least
$16\log\Lambda$ satisfies the physical Hessian and pointwise ratio
bounds (1132.5). Apply Theorem 1134.1 on the unbalanced pairs
and Theorem 1132.1 on the balanced pairs and scalar terms. This
uses the same assembly with both marginal constraints as
Corollary 1133.2. The remaining regime near the faithful boundary,
including fixed unbalanced ratios, and the nonlinear uniform
constants require further estimates.

## 追加锚（本行以下为增补区）

## 1135. All environmental ratios near the rank-one retained boundary

**Theorem 1135.1 (A uniform faithful-boundary region for the full complex pair).**
There is a universal $\Lambda_*<\infty$ such that (1132.6) is positive
semidefinite for every $\Lambda=\log(\alpha/\beta)\ge\Lambda_*$,
every environmental ratio $x/y>0$, every retained orientation and
every coherence phase. The adaptive weight remains (1132.1). For
every such retained state and every finite faithful environment,
the Hessian and the pointwise limiting actual ratio satisfy
(1132.5) with both original marginal constraints.

**Proof.** By Theorem 1134.1 and pair exchange, it remains to consider
$0\le\eta=\log(x/y)\le16\log\Lambda$ with $x+y=1$. All estimates
below are uniform on that interval as $\Lambda\to\infty$. Work in
the coordinates of (1132.6). Put $q=e^{-\eta}$ and
$$
 a_s=\frac1{1+\sqrt q},\qquad b_s=\frac{\sqrt q}{1+\sqrt q},
 \qquad V=(f_+-n_+,f_--n_-)^T,\qquad D_{xy}=\operatorname{diag}(x,y).
$$
The symbol $V$ in this proof refers only to the two cross coordinates.
The denominator estimates from the exact logarithmic means give
$$
 0\le n_+\le C\frac{1+\eta}{\Lambda},\qquad
 0\le n_-\le Cq\frac{1+\eta}{\Lambda},\qquad \gamma=1-o(1).
\tag{1135.1}
$$
Indeed $n_+=(\alpha-\beta q)\eta/[(1-q)(\Lambda+\eta)]$ and
$n_-=(\alpha q-\beta)\eta/[(1-q)(\Lambda-\eta)]$ on the interval.
Use $\eta/(1-e^{-\eta})\le1+\eta$, with its continuous value at
zero. Also $q\ge\Lambda^{-16}$ and $\beta=O(e^{-\Lambda})$.
Since $f_+\ge\alpha a_s$ and $f_-\ge\alpha b_s$, (1135.1) makes
both entries of $V$ nonnegative for large $\Lambda$. Their sum is
$\gamma$. Write $F,G$ for the exact vectors in (1132.6).

The leading coefficient norm for the cross-coordinate comparison is
$$
 t_s=\frac{a_s^2}{x}+\frac{b_s^2}{y}
     =\frac{2}{1+2\sqrt{xy}},\qquad
 h t_s=\frac{\tanh(\eta/4)}{\eta/2}\le\frac12 .
\tag{1135.2}
$$
The expression at zero is its limit. The weighted norm of
$V-(a_s,b_s)$ in $D_{xy}^{-1}$ tends to zero. To see it, replacing
$f_\pm$ by $a_s,b_s$ costs at most $2\beta/\sqrt y=o(1)$ in norm,
and subtracting $n_\pm$ costs $O((1+\eta)/\Lambda)$ by (1135.1),
since $x\ge1/2$ and $q/\sqrt y\le\sqrt{2q}$. Since
$a_s^2+b_s^2=t_s/2$ and $h\le1/2$, this gives
$$
 Y=\frac{4h}{\gamma}VV^*
 \preceq (2+o(1))D_{xy},\qquad
 Y\preceq (1+o(1))I_2 .
\tag{1135.3}
$$
The first bound uses weighted Cauchy–Schwarz and the second uses
the Euclidean norm.

We also need the part of the diagonal budget reserved after paying
$4hS$. In the cross coordinates it is nonnegative. In fact the
weighted arithmetic-geometric mean inequality integrated in $t$ gives
$$
 4h n_+=4m(\alpha x,\beta y)
 \le xb_++yb_- ,
$$
and the other cross coordinate follows with the eigenvalues exchanged.
On the two outside coordinates, $S$ is the rank-one form
$\alpha\beta|z_{++}-z_{--}|^2$, while $b_+\asymp\Lambda^{-1}$ and
$b_-\asymp\Lambda^{-2}$. Consequently the outside part of $B-4hS$
dominates half its outside diagonal budget for all large $\Lambda$.
These statements hold uniformly in the orientation.

Suppose first $u\ge3\beta$. Let $a',b'$ be the unique coefficients
satisfying
$$
 \begin{pmatrix}\alpha&\beta\\\beta&\alpha\end{pmatrix}
 \begin{pmatrix}a'\\b'\end{pmatrix}=V.
$$
The determinant of this matrix is $r$, and
$(a',b')^T=(a_s,b_s)^T-
\left(\begin{smallmatrix}\alpha&\beta\\\beta&\alpha\end{smallmatrix}\right)^{-1}
(n_+,n_-)^T$. Hence
$a'+b'=\gamma$. The correction in the $D_{xy}^{-1}$ norm is $o(1)$
by (1135.1) and $\beta/\sqrt y=o(1)$, so
$h(|a'|^2/x+|b'|^2/y)\le1/2+o(1)$.
The residual has the exact splitting
$$
 R=a'F+b'G+J,\qquad
 J=(\alpha(a-\gamma u),0,0,\beta(a-\gamma v))^T .
\tag{1135.4}
$$
Also $a\ge\alpha u$ and
$$
 d/a=a+\gamma u(1-u)/a
 \ge\alpha u+(3\gamma/4)(1-u)\ge3/4-o(1),
$$
using $a\le u+\beta$. Weighted Cauchy–Schwarz consequently bounds
$$
 \frac{4h}{d}(a'F+b'G)(a'F+b'G)^*
 \preceq (2/3+o(1))\,\frac4a(xFF^*+yGG^*) .
\tag{1135.5}
$$
The vector $J$ contributes only outside. Its first coordinate
has size at most $u(n_++n_-)+\beta$ because $a-u=\beta(1-2u)$.
The last has size at most $2\beta$. By $d\ge c u$, $u\ge3\beta$,
and the two scales of $b_\pm$,
$$
 \frac{4h}{d} J^*B^{-1}J
 \le C\left[\frac{(1+\eta)^2}{\Lambda}+\Lambda^2\beta\right]=o(1).
\tag{1135.6}
$$
For any complex test vector, Young's inequality bounds the squared
pairing against (1135.4) by $5/4$ times that against $a'F+b'G$ plus
$5$ times that against $J$. The first contribution is covered by
(1135.5). The second is covered by the reserved half of the outside
diagonal budget by (1135.6). The nonnegative cross budget and $\delta I$
then give the claim on this orientation region.

Next let $\beta^{3/2}\le u\le3\beta$. Here $a\asymp u+\beta$,
$d\ge c u$, and $a/\sqrt d=O(\beta^{1/4})$. In block embeddings
below, identify a two-by-two cross-coordinate matrix with its
extension by zero on the outside coordinates. In operator norm
the source rank term obeys
$$
 \frac{4h}{d}RR^*\preceq Y+o(1)I_4.
$$
Indeed $R=a(\alpha,0,0,\beta)^T+\theta(0,V_1,V_2,0)^T$.
The first vector divided by $\sqrt d$ is $O(\beta^{1/4})$,
and $\theta^2/d\le1/\gamma$ controls the other vector. The
positive term and the diagonal correction satisfy
$$
 \frac4a(xFF^*+yGG^*)=\frac{4u}{a}D_{xy}+o(1),\qquad
 \delta I_4=\frac{2\beta}{a}I_4+o(1)
\tag{1135.7}
$$
in the same norms and embeddings. For the first identity,
the outside entries of $F,G$ divided by $\sqrt a$ are
$O(\sqrt\beta)$, and their cross entries divided by $\sqrt a$
differ by $o(1)$ from $\sqrt{u/a}(1,0)$ and $\sqrt{u/a}(0,1)$.
For the second identity use $r(1-u)=1+o(1)$ and $\beta/a=O(1)$.

Set $l=u/a$, $b=\beta/a$ on this range. Both coefficients are
bounded, $l+b\ge1$, and $b\ge1/4$. Since $Y\succeq0$,
(1135.3) implies
$$
 4l D_{xy}+2b I_4-Y
 \succeq l(4D_{xy}-Y)+b(2I_4-Y)
 \succeq b(1-o(1))I_4 .
$$
This absorbs the errors in (1135.7) and the source rank estimate.
The nonnegative $B-4hS$ finishes the intermediate orientation range.

Finally suppose $0\le u\le\beta^{3/2}$. Here
$\delta\ge2-O(\sqrt\beta)$. To bound the full source norm, use
the exact vector splitting $R=a(\alpha,0,0,\beta)^T+
\theta(0,V_1,V_2,0)^T$ and weighted Cauchy–Schwarz with
$d=a^2+\gamma\theta^2$. It bounds $RR^*/d$ by the sum of the
outside square of $(\alpha,\beta)^T$ and the cross square
$VV^*/\gamma$. The former plus the outside part of $S$ equals
$\operatorname{diag}(\alpha,\beta)$. For the latter,
$V_1,V_2\ge0$ and $V_1+V_2=\gamma$ imply
$VV^*/\gamma\preceq\gamma I_2$. The cross part of $S$ is bounded
above by $(n_++n_-)I_2=(1-\gamma)I_2$. Therefore
$S+RR^*/d\preceq I_4$. Now $4h\le2$, so the remaining diagonal
deficit is at most $O(\sqrt\beta)I_4$, which $B$ dominates
for large $\Lambda$ because its smallest entry is at least a
constant times $\Lambda^{-2}$. This covers all orientations.

The argument uses (1132.6) for the entire complex test space. The
pair exchange and phase conjugation are as in Theorem 1133.1.
For every finite faithful environment, combine the proved pair
bounds with the scalar budget of Theorem 1132.1 and its exact
assembly (§1132.5). This gives (1132.5), including original
marginals and the positive-cost pointwise limiting ratio. $\square$

The proof closes the adaptive pair gap uniformly at sufficiently
large retained $\Lambda$. The compact faithful radii outside the
proved orientation and ratio regions and the nonlinear $C(2)$ and
$C(3)$ questions stay open.

## 追加锚（本行以下为增补区）

## 1136. Dimension-independent relative errors in the matched Petz collapse

Use the actual reference and source of (1128.1) in the $D=0$ chart,
and absorb the displacement $t$ into $H,S,W$. Thus $`H=H^*`$ and
$`S=S^*`$, while $W$ is arbitrary complex. Let $R=p\otimes\tau$,
$a=p_{00}>0$, $b=1-a$, and $T=\sqrt\tau$. Keep $\operatorname{Tr}_E H=0$,
$\operatorname{Tr}_B H=0$ and the original trace conditions on $S,W$.
Set

$$
 \chi=\max\{\|R^{-1/2}HR^{-1/2}\|,
             \|\tau^{-1/2}S\tau^{-1/2}\|,
             \|\tau^{-1/2}W\tau^{-1/2}\|\},\qquad
 Q=W^*\tau^{-1}W,\qquad A=\tau+S-Q .
$$

In particular $S,W$ are traceless. With
$C_\epsilon=\epsilon^2S/(1+\epsilon^2)$, the actual paths are

$$
\begin{gathered}
\rho_\epsilon=R+H+p\otimes C_\epsilon,\qquad
\sigma_\epsilon=\frac1{1+\epsilon^2}
\begin{pmatrix}\epsilon^2(\tau+S)&\epsilon W^*\\\epsilon W&\tau\end{pmatrix},\\
\operatorname{Tr}_E\rho_\epsilon=p,\qquad
\operatorname{Tr}_E\sigma_\epsilon=Q_\epsilon,\qquad
\operatorname{Tr}_B\rho_\epsilon=\operatorname{Tr}_B\sigma_\epsilon
=\tau+C_\epsilon,
\end{gathered}
$$


Here $Q_\epsilon$ is the retained reference of (1128.1), distinct
from the Schur correction $Q$. The environmental identity holds
entry by entry, including off-diagonal entries.

Use the Hermitian $p$ in the real gauge of §1128. The phase
unitaries of §1132 give the complex gauge as well.

**Theorem 1136.1 (Relative error controlled by the genuine Hessian).**
There is a universal $C$ such that, for $\chi\le1/8$, the exact
ordinary Petz return and entropy loss from (1128.1) have limits
$Y_0,\Delta_0$ as the reference parameter tends to zero through
positive values. Write $L,M$ for (1128.3) in this chart. Then

$$
 |\Delta_0-L|\le C\frac{\chi}{a}L,\qquad
 \|(R+H)-Y_0-M\|_1\le C\frac{\chi}{\sqrt a}\sqrt L .
\tag{1136.1}
$$

The constants are independent of environment dimension, spectral
floor and coherence, and of the retained spectrum. The two original
marginals hold on the actual finite-reference paths.

Suppose the adaptive Hessian bound of (1132.5) holds at the stated
data, in particular throughout the faithful-boundary region of
Theorem 1135.1. Then whenever $L>0$ and $C\chi/a<1$,

$$
 \frac{\|(R+H)-Y_0\|_1^2}{\Delta_0}
 \le \frac{(\sqrt{K(r)}+C\chi/\sqrt a)^2}{1-C\chi/a}.
\tag{1136.2}
$$

For a sequence of such data with $\chi/a\to0$, $L>0$, one can choose
positive reference parameters tending to zero so that the actual
finite ratios satisfy (1136.2) up to $o(1)$. In particular along
such a sequence approaching the near-pure retained boundary, the
limsup is at most four even when the environmental dimensions and
spectral ratios diverge.

### 1136.1. Relative entropy and the exact nonnegative quadratic terms

*Proof.* The reference Schur complement satisfies
$0\preceq Q\preceq\chi^2\tau$ and $A\succeq(1-\chi-\chi^2)\tau$.
For each datum the source is positive for sufficiently small
reference parameter and (1128.2) applies exactly. The limits
(1128.6)–(1128.7) give

$$
 Y_0=
 \begin{pmatrix}\sqrt A&0\\T^{-1}W&T\end{pmatrix}
 (p\otimes I)
 \begin{pmatrix}\sqrt A&0\\T^{-1}W&T\end{pmatrix}^*,\qquad
 \Delta_0=D(R+H\Vert R)-\operatorname{Tr}(a\tau+X)(\log A-\log\tau),
\tag{1136.3}
$$

where $X=H_{00}=-H_{11}$. The loss formula uses the exact cancellation
of the retained reference logarithm and $\log R=\log p\otimes I+I\otimes\log\tau$.

For positive matrices of arbitrary trace set
$D^+(B\Vert C)=\operatorname{Tr}B(\log B-\log C)-\operatorname{Tr}B+\operatorname{Tr}C$.
Put $P=\tau+X/a$, and write $\|Z\|_U^2=\operatorname{Tr}Z B_U(Z)$ for
Hermitian $Z$, where $B_U=\mathrm D\log_U$. The entropy in (1136.3)
has the exact decomposition

$$
 \Delta_0=D(R+H\Vert R)-aD(P\Vert\tau)+aD^+(P\Vert A)+a\operatorname{Tr}Q .
\tag{1136.4}
$$

Indeed $\operatorname{Tr}P=1$ and $\operatorname{Tr}A=1-\operatorname{Tr}Q$.
The corresponding quadratic form is exactly

$$
 L=G+\tfrac a2\|Z\|_\tau^2+a\operatorname{Tr}Q,\qquad
 G=\tfrac12\|H\|_R^2-\tfrac1{2a}\|X\|_\tau^2,\qquad
 Z=X/a-S .
\tag{1136.5}
$$

The retained pinching contraction for the BKM metric gives
$\|H\|_R^2\ge(a^{-1}+b^{-1})\|X\|_\tau^2$. Thus $G\ge
a\|H\|_R^2/2$ and $G\ge\|X\|_\tau^2/(2b)$. All three summands in
(1136.5) are nonnegative.

If the endpoints of $D^+(B\Vert C)$ lie between
$(1-e)U$ and $(1+e)U$, then its ratio to
$\tfrac12\|B-C\|_U^2$ lies in $[(1+e)^{-1},(1-e)^{-1}]$
whenever the quadratic term is positive. To see this, interpolate
$C+t(B-C)$ and integrate its BKM metric with weight $1-t$.
For each resolvent parameter, the quadratic form of
$X\mapsto (C+t(B-C)+sI)^{-1}X(C+t(B-C)+sI)^{-1}$ is ordered by
the tensor products of the corresponding lower and upper resolvents.
Multiplying each of two positive tensor factors preserves order in
each factor. Integrate and use $B_{cU}=c^{-1}B_U$ to give the stated
bounds. Zero increment gives equality.

Apply this to the first two terms in (1136.4), with $e=\chi$.
The $P$ bound follows by compressing $-\chi R\preceq H\preceq\chi R$.
Their combined error relative to $G$ is bounded in absolute value by
$C\chi(\|H\|_R^2+\|X\|_\tau^2/a)\le C'\chi L/a$.
For the third term apply the same comparison with $e=2\chi$
and $P-A=Z+Q$. Since $B_\tau$ is positive and $B_\tau(\tau)=I$,
$0\preceq B_\tau(Q)\preceq\chi^2 I$. In particular
$\|Q\|_\tau\le\chi\sqrt{\operatorname{Tr}Q}$.
By Cauchy–Schwarz and (1136.5), replacing $Z+Q$ by $Z$ in
$\tfrac a2\|Z+Q\|_\tau^2$ costs at most
$(\sqrt2\chi+\chi^2/2)L$. The resolvent comparison costs $O(\chi L)$.
This proves the first bound.

### 1136.2. Square-root errors of general positive matrices

For any Hermitian $V$ with $-e\tau\preceq V\preceq e\tau$, $e<1$,
write $K=\sqrt{\tau+V}-T$, $J_\tau=\mathrm D\sqrt\tau$ and
$J=J_\tau(V)-K$. Let $R_s=(\tau+sI)^{-1}$ and
$R'_s=(\tau+V+sI)^{-1}$. The square-root integral and the resolvent
identity give

$$
 J=\frac1\pi\int_0^\infty\sqrt s\,R_s V R'_s V R_s\,ds\succeq0 .
\tag{1136.6}
$$

Since $R'_s\preceq(1-e)^{-1}R_s$ and $V R_s V\preceq
V\tau^{-1}V\preceq e^2\tau$, this proves
$J\preceq e^2T/[2(1-e)]$, using $J_\tau(\tau)=T/2$.
The exact square-root equation gives
$TJ+JT=K^2$, so $\operatorname{Tr}TJ=\|K\|_2^2/2$.
For an eigenvalue $t_i$ of $T$,
$t_i\sqrt s/(t_i^2+s)\le1/2$. Apply this in the trace of the
resolvent upper bound in (1136.6), in the eigenbasis of $\tau$.
It gives

$$
 \|K\|_2^2=2\operatorname{Tr}TJ
 \le\frac{\|V\|_\tau^2}{\pi(1-e)} .
$$

Moreover $\operatorname{Tr}J^2\le e^2\operatorname{Tr}TJ/[2(1-e)]$
by the preceding Loewner bound and positivity of $J$. Thus

$$
 \|J\|_2\le \frac{e}{2\sqrt{1-e}}\|K\|_2 .
\tag{1136.7}
$$

All these bounds use the ordinary Hilbert–Schmidt norm.

Apply (1136.6)–(1136.7) with $V=S-Q$ and $e=2\chi$.
By (1136.5),
$\|S\|_\tau\le\|X\|_\tau/a+\|Z\|_\tau\le C\sqrt L/a$
and $\|Q\|_\tau\le\chi\sqrt{L/a}$.
Also $\|J_\tau(Q)\|_2\le\|Q\|_\tau/\sqrt 2$ because the squared
Sylvester divided difference $1/(\sqrt u+\sqrt v)^2$ is at most
$1/[2m(u,v)]$. Hence for $K=\sqrt A-T$,

$$
 \|K\|_2\le C\sqrt L/a,\qquad
 \|K-J_\tau(S)\|_2\le C\chi\sqrt L/a .
\tag{1136.8}
$$

Expand the block product for $Y_0$ in (1136.3). The difference
$Y_0-R-F$, with $F$ from (1128.3), has diagonal blocks $-aQ$ and
$`aT^{-1}WW^*T^{-1}`$. Its upper off-diagonal block is

$$
 c\bigl(K-J_\tau(S)\bigr)T+aK W^*T^{-1}.
$$

Here $|c|\le\sqrt a$, $\|T\|_2=1$ and
$`\|W^*T^{-1}\|_2=\sqrt{\operatorname{Tr}Q}\le\chi`$.
The sum of trace norms of the diagonal blocks is
$2a\operatorname{Tr}Q\le2\chi\sqrt{aL}$ because
$\operatorname{Tr}Q\le L/a$ as well. Hilbert–Schmidt
Cauchy–Schwarz on the two products gives a trace norm at most
$C\chi\sqrt L/\sqrt a$ for the upper off-diagonal block. Its
adjoint gives the other block. This proves the second estimate
in (1136.1).

Now apply the adaptive Hessian bound $\|M\|_1\le\sqrt{K(r)L}$
and the lower bound on $\Delta_0$ in (1136.1). This gives (1136.2).
For each datum with $L>0$, (1136.3) and (1128.2) allow a positive
reference parameter small enough that

$$
|\Delta_\epsilon-\Delta_0|\le\xi L,\qquad
\|(\rho_\epsilon-Y_\epsilon)-((R+H)-Y_0)\|_1\le\xi\sqrt L
$$


for any prescribed $\xi>0$. Along a sequence choose $\xi_n\downarrow0$
and then choose each reference parameter separately, with
$0<\epsilon_n<1/n$, to satisfy these two inequalities. Since
$\chi_n/a_n\to0$, the loss denominator is positive for all sufficiently
large $n$, and these normalized errors change the bound (1136.2)
by $o(1)$. No dimension-uniform rate of collapse in $\epsilon$ is used.
If also $r\to1$,
$K(r)=4(\alpha+r/\Lambda)\to4$. This yields the asserted actual
finite ratios with the stated reference choice. The comparison
depends on this choice in joint limits and concerns the matched
$D=0$ chart. $\square$

### 1136.3. Provenance and scope of the relative estimate

This is a `repo-derived` extension of the physical collapse in §1128,
the adaptive Hessian bound (1132.5), and its all-ratio near-boundary
region in Theorem 1135.1. The continuation author supplied the ordinary
proof; the sole Theory writer independently checked the entropy
decomposition, metric comparisons, square-root remainder and physical
paths, and clarified the separately chosen reference parameters. The
writing and intake use the repository's `theory-volume-template` and
`codex-theory-ingest` skills. This is ordinary mathematics without
Lean verification. The result retains the matched $D=0$ scope and
does not assert a uniform collapse rate for arbitrary simultaneous
reference-parameter choices or a global nonlinear Petz bound.

## 追加锚（本行以下为增补区）

## 1137. Relative collapse estimates uniform in retained population

Keep the actual physical chart and all the definitions of Theorem
1136.1. Set $E=a\|Z\|_\tau^2/2$ and $N=a\operatorname{Tr}Q$, so
$L=G+E+N$ by (1136.5). The symbol $N$ in this section is a quadratic
term, with no copy-number meaning.

**Theorem 1137.1 (Population-independent collapse errors).** For every
$\chi\le1/8$, the exact finite-data collapse limits of (1136.3) satisfy
$$
 |\Delta_0-L|\le2\chi L,\qquad
 \|(R+H)-Y_0-M\|_1\le8\chi\sqrt L .
\tag{1137.1}
$$
All constants are independent of the retained population, dimension,
and environmental spectrum. At any data where the adaptive Hessian
bound holds, the ratio in (1136.2) is bounded by
$(\sqrt{K(r)}+8\chi)^2/(1-2\chi)$. Along a sequence with $r\to1$,
$\chi\to0$ and $L>0$, one can choose small positive reference parameters
for which the limsup of the actual ratios is at most four.
Both original marginals hold for each finite physical pair.

### 1137.1. Preserve the entropy difference in the resolvent

*Proof.* For $U>0$ and $-U<V$, put
$D_s=(U+sI)^{-1/2}V(U+sI)^{-1/2}$ and $\psi(x)=x-\log(1+x)$.
Integrating the BKM Hessian along $U+tV$ gives
$$
 D^+(U+V\Vert U)=\int_0^\infty\operatorname{Tr}\psi(D_s)\,ds.
\tag{1137.2}
$$
The identity reduces inside the functional calculus to
$\int_0^1(1-t)x^2/(1+tx)^2\,dt=\psi(x)$.
Let $\iota$ embed the environment in retained block $00$ and apply
this to $U=R,V=H$. The normalized perturbation of the compressed pair
$(a\tau+X,a\tau)$ is $V_s^*D_sV_s$, with the isometry
$V_s=(R+sI)^{1/2}\iota(a\tau+sI)^{-1/2}$.
Both spectra are in $[-\chi,\chi]$. The two scalar functions
$$
 \psi(x)-\frac{x^2}{2(1+\chi)},\qquad
 \frac{x^2}{2(1-\chi)}-\psi(x)
$$
vanish at zero and increase as $|x|$ increases on either half of
that interval, by differentiation. For either function the trace
can only decrease under the isometric compression. Indeed positive
eigenvalues of the compression are bounded by the corresponding
largest eigenvalues of the full matrix, and negative ones are
bounded in absolute value by the corresponding smallest eigenvalues.
Unpaired terms of the full trace are nonnegative. Apply this
interlacing argument separately to each function and integrate
(1137.2). The quadratic resolvent difference integrates to $G$,
because $B_{a\tau}=a^{-1}B_\tau$. Thus
$$
 G/(1+\chi)\le D(R+H\Vert R)-aD(P\Vert\tau)\le G/(1-\chi).
\tag{1137.3}
$$

Put $e=\chi+\chi^2$ and $E'=a\|Z+Q\|_\tau^2/2$.
The same resolvent estimate for $D^+(P\Vert A)$ as in §1136 gives
$$
 |aD^+(P\Vert A)-E|
 \le\frac{e E+|E'-E|}{1-e}.
$$
Since $\|Q\|_\tau^2\le\chi^2\operatorname{Tr}Q$, the difference
$|E'-E|$ is bounded by $\sqrt2\chi\sqrt{EN}+\chi^2N/2$.
Using $\sqrt{2EN}\le E/2+N$ and $\chi\le1/8$ now bounds the
displayed error by $2\chi(E+N)$. Equation (1137.3) gives
an error at most $2\chi G$. Insert these into (1136.4) to
obtain the first bound of (1137.1).

### 1137.2. Control the coherent residual by the same quadratic terms

The needed square-root estimate at the $X$ coordinate is
$$
 \frac{|c|}{a}\|J_\tau(X)\|_2\le\sqrt{3G}.
\tag{1137.4}
$$
To prove it, put $Y=|0\rangle\langle0|\otimes B_\tau(X)/a$ in the
quadratic dual inequality
$\|H\|_R^2\ge2\operatorname{Tr}HY-\operatorname{Tr}Y\Omega_R(Y)$.
For eigenvalues $u_i,u_j$ of $\tau$, insert the integral
formula for $\Omega_R$ from §1128. The retained factors obey
$(p^s)_{00}(p^{1-s})_{00}=a-(p^s)_{01}(p^{1-s})_{10}$
and $(p^s)_{01}\ge sc$ in real gauge. The latter inequality uses
the divided difference of $x^s$ on $(0,1]$, whose derivative
is at least $s$. Therefore
$$
 2G\ge\frac{c^2}{a^2}
 \sum_{ij}\frac{|X_{ij}|^2}{m(u_i,u_j)^2}
 \int_0^1 s(1-s)u_i^su_j^{1-s}\,ds .
$$
For $u,v>0$ the scalar factor satisfies
$$
 \frac{\int_0^1s(1-s)u^sv^{1-s}\,ds}{m(u,v)^2}
 =\frac{u+v-2m(u,v)}{(u-v)^2}
 \ge\frac{2}{3(\sqrt u+\sqrt v)^2}.
$$
Twice integrating by parts gives the equality away from $u=v$,
with continuous extension there. The inequality is equivalent to
$m(u,v)\le(u+v+4\sqrt{uv})/6$. Write
$z=\tfrac12\log(u/v)$ and divide by $\sqrt{uv}$. The resulting
inequality $\sinh z/z\le(\cosh z+2)/3$ follows by comparison of
power series coefficients. Equality at $z=0$ uses the continuous
value. The Sylvester divided differences now give (1137.4).

Since $S=X/a-Z$, (1137.4), $|c|\le\sqrt a$ and the square-root
linear bound in §1136 yield
$|c|\|J_\tau(S)\|_2\le\sqrt{3G}+\sqrt E\le2\sqrt{G+E}$.
Also $a\|S-Q\|_\tau\le\sqrt{2+a\chi^2}\sqrt L$ by
$G\ge\|X\|_\tau^2/(2b)$ and weighted Cauchy–Schwarz on the
three terms in $X-aZ-aQ$. Equation (1136.7) and its preceding
bound, with $V=S-Q$ and $e=\chi+\chi^2$, give $a\|K\|_2\le\sqrt L$.
Indeed $(2+\chi^2)/[\pi(1-e)]<1$ for $\chi\le1/8$.

Write $d=e/(2\sqrt{1-e})\le2\chi/3$. Since
$K-J_\tau(S)=-J-J_\tau(Q)$, (1136.7) gives
$$
 (1-d)|c|\|K-J_\tau(S)\|_2
 \le2d\sqrt{G+E}+\chi\sqrt{N/2}.
$$
Cauchy–Schwarz and $d\le2\chi/3\le1/12$ bound the left-hand
quantity before its factor $1-d$ by $2\chi\sqrt L$.
The diagonal blocks in the residual formula of §1136 together
cost at most $2\chi\sqrt L$. Each off-diagonal block costs at
most $3\chi\sqrt L$ by the just-proved estimate, $a\|K\|_2\le\sqrt L$,
$\|W^*T^{-1}\|_2\le\chi$, and $\|T\|_2=1$.
This proves the second inequality of (1137.1).

The quotient and joint path follow by the per-datum approximation
of §1136 with tolerance $\xi_i L_i$ for the loss and
$\xi_i\sqrt{L_i}$ for the residual, where $\xi_i\to0$. The
resulting actual ratios have upper bound
$(\sqrt{K(r_i)}+8\chi_i+\xi_i)^2/(1-2\chi_i-\xi_i)$.
Use Theorem 1135.1 and $K(r_i)\to4$ as $r_i\to1$. $\square$

The compression comparison and the estimate (1137.4) originated
in the independent GPT Pro audit of Theorem 1136.1. The proof
above checks the constants and provides the scalar comparison by
its power series.

## 追加锚（本行以下为增补区）
## 1138. A matched physical two-pole crossover and its collective binary experiment

Use natural logarithms, ordinary traces and the full trace norm
$\|X\|_1=\operatorname{Tr}|X|$. Write
$T(\alpha,\beta)=\|\alpha-\beta\|_1/2$ for trace distance. In this
section $N$ denotes the number of copies. The reference parameter
$\epsilon$ is the actual positive parameter in (1128.1); the variable
$t$ below is an environmental population.

Fix retained and environmental bases $(|0\rangle,|1\rangle)$ and
$(|H\rangle,|L\rangle)$. Set
$$
 p=\operatorname{diag}(a,b)>0,\quad a+b=1,\quad a\ge a_0>0,
 \qquad \tau=\operatorname{diag}(1-t,t),\quad 0<t<1,
$$
$$
 W=\chi\sqrt{t(1-t)}\,|L\rangle\langle H|,
 \qquad 0<\chi\le\tfrac18,
 \qquad H=S=D=0.
$$
The actual source, reference and retained reference marginal are
$$
 \rho=p\otimes\tau,\qquad
 \sigma=\frac1{1+\epsilon^2}
 \begin{pmatrix}\epsilon^2\tau&\epsilon W^*\\
                 \epsilon W&\tau\end{pmatrix},\qquad
 Q_\epsilon=\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2}.
\tag{1138.1}
$$
For every $\epsilon>0$ these are faithful density matrices. They obey
the original marginal conditions exactly:
$$
 \operatorname{Tr}_E\rho=p,\qquad
 \operatorname{Tr}_E\sigma=Q_\epsilon,\qquad
 \operatorname{Tr}_B\rho=\operatorname{Tr}_B\sigma=\tau.
\tag{1138.2}
$$
Indeed $\operatorname{Tr}W=0$, and
$W^*\tau^{-1}W=\chi^2(1-t)|H\rangle\langle H|\prec\tau$.
Moreover $\|\tau^{-1/2}W\tau^{-1/2}\|=\chi$; equivalently the
reference's relative perturbation from $Q_\epsilon\otimes\tau$ has
operator norm $\chi$.

Let
$$
 Y=\sqrt\sigma\,(Q_\epsilon^{-1/2}pQ_\epsilon^{-1/2}\otimes I)
       \sqrt\sigma,\qquad
 \Delta=D(\rho\Vert\sigma)-D(p\Vert Q_\epsilon).
\tag{1138.3}
$$
This is the ordinary Petz return. Its defining map on retained inputs
is completely positive and trace preserving: cyclicity of trace and
$\operatorname{Tr}_E\sigma=Q_\epsilon$ give trace preservation.

### 1138.1. Exact formulas and a uniform relative remainder

Put, locally in this section,
$$
 u=\epsilon^2(1-t),\quad v=t,\quad k=\sqrt{v/u},\quad s=k^2,
 \quad A=a(1-t),\quad B=bt,\quad d=\frac{b\epsilon^2}{a},
 \quad c=\sqrt{1-\chi^2}.
\tag{1138.4}
$$
Thus $B/A=ds$. The symbols $A,B$ in (1138.4) are scalar weights.

**Theorem 1138.1 (Uniform physical crossover).** The difference
$Y-\rho$ is supported on
$\mathcal A=\operatorname{span}\{|0,H\rangle,|1,L\rangle\}$ and there
equals
$$
 \begin{pmatrix}-z&y\\y&z\end{pmatrix},\qquad
 y=\frac{A\chi k[1+ck+d(k^2+ck)]}{1+k^2+2ck},\qquad
 z=\frac{A\chi^2 k^2(1-d)}{1+k^2+2ck}.
\tag{1138.5}
$$
In particular $\|\rho-Y\|_1^2=4(y^2+z^2)$. Define
$$
 h_1(s)=\frac{s(s-1-\log s)}{(s-1)^2},\quad h_1(1)=\tfrac12,
 \qquad h_2(s)=1-h_1(s),
$$
$$
 F(s)=\frac{(\sqrt s-1)^2}{s-1-\log s},\quad F(1)=\tfrac12.
\tag{1138.6}
$$
Then the loss is strictly positive and satisfies the exact inequalities
$$
 A\chi^2\bigl(h_1(s)+ds\,h_2(s)\bigr)
 \le\Delta\le
 \frac{A\chi^2}{1-\chi^2}\bigl(h_1(s)+ds\,h_2(s)\bigr).
\tag{1138.7}
$$
For $d\le1$ and $dk\le1/8$ there is the explicit uniform estimate
$$
 \frac{\|\rho-Y\|_1^2}{\Delta}=4A F(s)(1+\vartheta),\qquad
 |\vartheta|\le16\eta,\qquad
 \eta=\chi^2+dk+d+B/A.
\tag{1138.8}
$$
Consequently (1138.8) has a relative error tending to zero along
every joint path $t,\epsilon,\chi\to0$ with $a\ge a_0$, uniformly in
$s\in(0,\infty)$. This includes paths with $s\to0$ or $s\to\infty$.

*Proof.* On $\mathcal A$ the unnormalized reference is
$$
 C=\begin{pmatrix}u&\chi\sqrt{uv}\\\chi\sqrt{uv}&v\end{pmatrix},
 \qquad
 Y|_{\mathcal A}=\sqrt C\,
          \operatorname{diag}(a/\epsilon^2,b)\sqrt C.
$$
The other physical rows $|0,L\rangle,|1,H\rangle$ return their
source weights $at,b(1-t)$ exactly. Cayley--Hamilton gives
$$
 \sqrt C=\frac{C+c\sqrt{uv}\,I}{\sqrt{u+v+2c\sqrt{uv}}}.
$$
Multiplication gives (1138.5). The trace of the active return is
$A+B$, since $\operatorname{Tr}(C\operatorname{diag}(a/\epsilon^2,b))
=A+B$. Its determinant is $AB(1-\chi^2)$.
The returned marginals generally differ from the original ones:
$$
 \operatorname{Tr}_E Y=\operatorname{diag}(a-z,b+z),\qquad
 \operatorname{Tr}_B Y=\operatorname{diag}(1-t-z,t+z).
$$
No marginal constraint on $Y$ is asserted or used.

All retained and environmental product logarithms cancel in the
loss, leaving exactly
$$
 \Delta=A\bigl(\log u-(\log C)_{11}\bigr)
       +B\bigl(\log v-(\log C)_{22}\bigr).
\tag{1138.9}
$$
The first logarithmic difference is
$$
 \chi^2uv\int_0^\infty
 \frac{dx}{(u+x)^2(v+x)}
 \left(1-\frac{\chi^2uv}{(u+x)(v+x)}\right)^{-1}.
\tag{1138.10}
$$
The second interchanges $u,v$. The parenthetical factor lies between
$1$ and $(1-\chi^2)^{-1}$. Without this factor the two integrals,
including $uv$, are $h_1(v/u)$ and $h_2(v/u)$. For example
$$
 h_1(s)=\int_0^\infty\frac{s\,dx}{(1+x)^2(s+x)}.
$$
Their sum is one by integration of
$-uv\,d[(u+x)^{-1}(v+x)^{-1}]/dx$. This proves (1138.7).
Also $h_1(s)\ge1/2$ for $s\ge1$ by the integral, while
$h_1(s)\ge s/2$ for $s\le1$ because
$s-1-\log s\ge(s-1)^2/2$. Hence
$$
 0\le\frac{ds\,h_2(s)}{h_1(s)}
 \le\begin{cases}2d,&s\le1,\\2B/A,&s\ge1.\end{cases}
\tag{1138.11}
$$

Here are explicit bounds that also justify division at either
spectral endpoint. Set $q=1-c\le\chi^2$,
$m=1-2qk/(1+k)^2\ge127/128$, and
$y_*=A\chi k/(1+k)$. Directly from (1138.5),
$$
 \frac{y}{y_*}-1
 =\frac{qk(1-k)}{m(1+k)^2}
   +\frac{dk(k+c)}{m(1+k)},\qquad
 \left|\frac{z}{y_*}\right|
 =\frac{\chi k|1-d|}{m(1+k)}.
$$
Writing $h=\chi^2+dk\le9/64$, these imply
$|y/y_*-1|\le2h$,
$|(y/y_*)^2-1|\le5h$ and $(z/y_*)^2\le2\chi^2$.
Thus
$$
 \left|\frac{\|\rho-Y\|_1^2}{4y_*^2}-1\right|\le7h.
$$
By (1138.7)--(1138.11),
$$
 1\le\frac{\Delta}{A\chi^2h_1(s)},\qquad
 \frac{\Delta}{A\chi^2h_1(s)}-1
 \le2\chi^2+4(d+B/A).
$$
Since $F(s)=k^2/[(1+k)^2h_1(s)]$, these estimates imply (1138.8).
Finally
$d\le\epsilon^2/a_0$,
$B/A\le t/[a_0(1-t)]$ and $dk=\sqrt{dB/A}$ tend to zero.
The relative estimate therefore remains valid even when its leading
coefficient $F(s)$ tends to zero. $\square$

The continuous endpoint values are $F(0)=0$ and $F(\infty)=1$.
Moreover $F$ is strictly increasing on $(0,\infty)$ and crosses
$1/2$ at $s=1$. Indeed, with $k=\sqrt s$,
$$
 F(k^2)=\left(1+2\int_0^1
              \frac{1-x}{(1+(k-1)x)^2}\,dx\right)^{-1}.
$$
The integral decreases strictly with $k$. At $k=1$ it equals $1/2$;
the endpoint values also follow directly from (1138.6). All endpoints
are limiting values through faithful finite data. For a prescribed
positive sequence $s$, choose $\epsilon\to0$ with
$\epsilon^2s\to0$ and set $t=\epsilon^2s/(1+\epsilon^2s)$.
Together with $\chi\to0$, this realizes every spectral regime.
At pole coalescence $s=1$ there is additionally the exact identity
$\Delta=-(A+B)\log(1-\chi^2)/2$.

### 1138.2. Comparison with the separately collapsed chart and the earlier kernel

For the same data the quadratic quantities of (1128.3) are
$L=A\chi^2$ and $\|M\|_1=2A\chi$. Taking the reference-collapse limit
first, its exact active return and loss are
$$
 Y_0|_{\mathcal A}=
 \begin{pmatrix}A(1-\chi^2)&A\chi c\\
                 A\chi c&B+A\chi^2\end{pmatrix},\qquad
 \Delta_0=-A\log(1-\chi^2).
$$
Thus
$$
 \frac{\|\rho-Y_0\|_1^2}{\Delta_0}
 =\frac{4A\chi^2}{-\log(1-\chi^2)}=4A(1+o(1)).
\tag{1138.12}
$$
For a fixed $a$, the actual simultaneous quotient at $s\to1$ is
$2a$, whereas (1138.12) tends to $4a$. More generally the actual
quotient agrees asymptotically with the separately collapsed one
if and only if $s\to\infty$. This is a statement about this family;
it makes precise why the reference choice in §§1136--1137 cannot be
replaced by an arbitrary simultaneous reference path. Equation
(1138.8) gives a limsup at most four in this family and gives four
when also $a\to1$ and $s\to\infty$.

There is also an exact explanation for the surviving scale. In the
general $D=0$ chart let
$$
 L_0=\begin{pmatrix}\sqrt{A_{\rm eff}}&0\\
                     \tau^{-1/2}W&\sqrt\tau\end{pmatrix},
 \qquad E_\epsilon=\operatorname{diag}(\epsilon,1)\otimes I.
$$
The polar decomposition
$L_0E_\epsilon=U_\epsilon\sqrt{(1+\epsilon^2)\sigma}$ has unitary
$U_\epsilon$, since the matrices are invertible. Its Gram matrix is
$E_\epsilon L_0^*L_0E_\epsilon=(1+\epsilon^2)\sigma$. Therefore
$$
 Y_\epsilon=U_\epsilon^*Y_0U_\epsilon,\qquad
 Y_0=L_0(p\otimes I)L_0^*.
$$
Equal return spectra do not identify residuals relative to the fixed
physical source. In the general chart the source still includes its
finite marginal repair from (1128.1); in (1138.1) that repair is zero.

The scalar $F$ is already present in Theory XIV Corollary 958.2,
at shared revision
`b60c382267a0c59f46b34fef0d3574097a77049d`, in
`ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIV.md`.
That corollary gives the exact directional rectangle optimum for an
eigenvector source, including $k_B=fF(gq_2/(fq_1))$.
Here $f=1-t$, $g=t$, $q_1=\epsilon^2/(1+\epsilon^2)$ and
$q_2=1/(1+\epsilon^2)$ give precisely $gq_2/(fq_1)=s$.
The assertion here is the uniform finite-pair formula (1138.8) for a
faithful product source with the actual two original marginals,
together with the collective and channel conclusions below. The
earlier scalar kernel itself is not a new claim.

### 1138.3. True collective risk on the actual physical pair

**Theorem 1138.2 (Collective Helstrom limit).** Along any joint path
of Theorem 1138.1, let the positive integers $N$ satisfy $NB\to0$ and
$$
 N\Delta F(s)\longrightarrow\ell\in[0,\infty].
\tag{1138.13}
$$
Then the optimal equal-prior error for the actual hypotheses
$\rho^{\otimes N}$ and $Y^{\otimes N}$ satisfies
$$
 R_N\longrightarrow
 R(\ell)=\frac{1-\sqrt{1-e^{-\ell}}}{2},
 \qquad R(0)=\tfrac12,\quad R(\infty)=0.
\tag{1138.14}
$$

*Proof.* Let $w=A+B$, $e=|0,H\rangle$, and let $\psi$ be a unit
upper eigenvector of $Y|_{\mathcal A}$, with nonnegative overlap
with $e$. Replace just the active blocks by
$w|e\rangle\langle e|$ and $w|\psi\rangle\langle\psi|$; call the
resulting full states $\widetilde\rho,\widetilde Y$.
For all sufficiently small data $A\ge B$. The first replacement
has trace-distance error $B$. The second has error equal to the
smaller active eigenvalue $\mu$, and $\mu\le B$, since its trace is
$A+B$ and its determinant is $AB(1-\chi^2)\le AB$. Consequently
$$
 T(\rho^{\otimes N},\widetilde\rho^{\otimes N})\le NB,\qquad
 T(Y^{\otimes N},\widetilde Y^{\otimes N})\le NB.
\tag{1138.15}
$$
The distinguishabilities differ by at most $2NB$, and the risks
differ by at most $NB$.

Put $\delta_\psi=1-|\langle e,\psi\rangle|^2$. With
$g=A-B-2z>0$ eventually, the exact formula is
$$
 \delta_\psi=\frac12\left(1-\frac{g}{\sqrt{g^2+4y^2}}\right)
 =\frac{2y^2}{\sqrt{g^2+4y^2}(\sqrt{g^2+4y^2}+g)}.
$$
Here $g/A\to1$, $y/A=O(\chi)$ and $z/A=O(\chi^2)$ uniformly in
$k$. The rationalized formula, including arbitrarily small $y$,
gives $\delta_\psi=(y/A)^2(1+o(1))$. Equations
(1138.7)--(1138.11) imply the uniform relative relation
$$
 w\delta_\psi=\frac{A\chi^2k^2}{(1+k)^2}(1+o(1))
             =\Delta F(s)(1+o(1)).
\tag{1138.16}
$$

Measure the orthogonal single-copy sectors $\mathcal A$,
$\mathbb C|0,L\rangle$, $\mathbb C|1,H\rangle$.
The full tensor sector pattern has the same distribution under
both replacement hypotheses. Its number $K$ of active factors is
$\operatorname{Bin}(N,w)$. Within a pattern the states are pure,
with squared overlap $(1-\delta_\psi)^K$. Orthogonality of all
pattern sectors gives the exact identity
$$
 T(\widetilde\rho^{\otimes N},\widetilde Y^{\otimes N})
   =\mathbb E\sqrt{1-(1-\delta_\psi)^K}.
\tag{1138.17}
$$
This is the actual optimal collective distinguishability of the
replacement pair; a Helstrom test is chosen in each pattern sector.

For $\ell>0$, including infinity, $N\to\infty$ and
$K/(Nw)\to1$ in probability, since $w\ge a_0/2$ eventually.
Also $\delta_\psi\to0$ and
$Nw\delta_\psi\to\ell$. Hence
$(1-\delta_\psi)^K\to e^{-\ell}$ in probability. Boundedness
passes the limit through (1138.17). For $\ell=0$, without any
need to assume $N\to\infty$,
$$
 \mathbb E[1-(1-\delta_\psi)^K]\le Nw\delta_\psi\to0;
$$
Cauchy--Schwarz gives the zero limit in (1138.17). Finally use
(1138.15) and $R_N=(1-T(\rho^{\otimes N},Y^{\otimes N}))/2$.
$\square$

For every fixed $s>0$ and $\lambda>0$, take $t=o(\chi^2)$,
$\epsilon^2=t/[(1-t)s]$ and $N=\lfloor\lambda/\Delta\rfloor$.
Then $NB\to0$, $N\Delta\to\lambda$, and the limiting risk is
$R(\lambda F(s))$. Thus the one-copy entropy-loss scale alone
does not fix collective risk when the reference spectral ratio varies.

### 1138.4. Simulation in both directions by actual channels

**Theorem 1138.3 (Asymptotic equivalence of binary experiments).**
Under the hypotheses of Theorem 1138.2, the experiment
$(\rho^{\otimes N},Y^{\otimes N})$ is asymptotically equivalent,
by CPTP maps in both directions with maximum label-wise trace-distance
error tending to zero, to the pure qubit experiment
$$
 \mathcal E_\ell=(|0\rangle\langle0|,
       |q(c_*)\rangle\langle q(c_*)|),\qquad
 |q(c)\rangle=c|0\rangle+\sqrt{1-c^2}|1\rangle,
 \qquad c_*=e^{-\ell/2}.
\tag{1138.18}
$$
In particular $c_*=1$ for $\ell=0$ and $c_*=0$ for $\ell=\infty$.

*Proof.* First use the replacement pair from (1138.15). Write
$\omega$ for the full three-sector pattern, $\pi_\omega$ for its
shared probability, and $v_{0,\omega},v_{1,\omega}$ for the two
conditional pure vectors, with phases chosen so that their overlap is
$$
 c_K=(1-\delta_\psi)^{K/2}.
$$
On the span $S_\omega$ of these vectors there is an isometry
$V_\omega:S_\omega\to\mathbb C^2$ sending them to
$|0\rangle,|q(c_K)\rangle$. If the span is one-dimensional it maps
the common vector to $|0\rangle$.
Project onto the pattern sectors, apply this isometry on $S_\omega$,
and send the trace of its orthogonal complement to
$|0\rangle\langle0|$. This defines a CPTP map on the entire tensor
input space. Discarding the pattern flag, its two replacement outputs
are $|0\rangle\langle0|$ and
$\sum_\omega\pi_\omega|q(c_K)\rangle\langle q(c_K)|$.

For the reverse channel draw $\omega$ with probability $\pi_\omega$,
independently of the input label. If $\dim S_\omega=2$, apply
$V_\omega^*$ to the input qubit, inserting its image in that tensor
sector. If $\dim S_\omega=1$, prepare the common vector by a constant
channel. Their mixture is CPTP. Its first replacement label is exact;
its second error is bounded by
$$
 e_N=\mathbb E\,T\bigl(|q(c_K)\rangle\langle q(c_K)|,
                         |q(c_*)\rangle\langle q(c_*)|\bigr).
\tag{1138.19}
$$
The same bound applies to the forward second label. One-dimensional
sectors contribute zero reverse error, so they cause no exception.

For $\ell>0$ the proof of Theorem 1138.2 gives $c_K\to c_*$ in
probability, including $c_*=0$. Bounded continuity implies $e_N\to0$.
For $\ell=0$, (1138.17) bounds $e_N$ by
$\sqrt{Nw\delta_\psi}\to0$. Contractivity and (1138.15) therefore
bound each label error for the actual pair, in either direction,
by $NB+e_N\to0$. The maps depend on the known pair and its parameters,
and never on its unknown hypothesis label. $\square$

The limiting experiments have an exact order. If
$\ell_1\ge\ell_2$ and $\ell_2<\infty$, put
$c_j=e^{-\ell_j/2}$. Choose auxiliary unit vectors with overlap
$c_1/c_2$. Mapping the two input vectors at overlap $c_1$ to the
two output vectors at overlap $c_2$ tensored with these auxiliary
vectors preserves their Gram matrix. It extends to an isometry on
their span; tracing out the auxiliary system gives a CPTP map
$\mathcal E_{\ell_1}\to\mathcal E_{\ell_2}$. If
$\ell_2=\infty$ both experiments are the same orthogonal pair.
For $\ell_1>\ell_2$, every reverse simulation has maximum label-wise
trace-distance error at least
$$
 R(\ell_2)-R(\ell_1)>0,
$$
by trace-distance contraction and the triangle inequality. Thus the
order is strict, including both limiting endpoints.

Finally, even the actual sources and losses can be identical between
two sequences. Fix $a\in(0,1)$, $t_N=N^{-2}$, $\lambda>0$ and distinct
finite $s_1,s_2>0$. Set
$\epsilon_{j,N}^2=t_N/[(1-t_N)s_j]$. Choose $\chi_{j,N}>0$ to solve
$\Delta_{j,N}=\lambda/N$ exactly. In (1138.10) each integrand is a
strictly increasing continuous function of $\chi^2$ on $[0,1/64]$;
the loss starts at zero and its quadratic coefficient tends to
$a h_1(s_j)>0$. Existence and uniqueness follow for all sufficiently
large $N$, and $\chi_{j,N}\to0$.
Both sequences then have the same $\rho_N=p\otimes\tau_N$, the same
one-copy loss, and the same environmental marginal. Each reference
has its own actual marginal $Q_{\epsilon_{j,N}}$ as required by
(1138.2). Since $NB_N\to0$, their limiting experiments are
$\mathcal E_{\lambda F(s_j)}$, which have distinct risks and are
strictly ordered. This conclusion concerns the actual ordinary
Petz returns, rather than only a Hessian norm comparison.

## 追加锚（本行以下为增补区）

### 1138.5. Provenance and verification of the crossover

In the general polar identity of §1138.2, the notation is
$A_{\rm eff}=\tau+S-W^*\tau^{-1}W$, the Schur complement called
$A$ in §1136; it is distinct from the scalar $A=a(1-t)$ in (1138.4).

This is a `repo-derived` continuation of the matched physical chart
in §1128 and the scalar rectangle kernel of Theory XIV Corollary 958.2.
The continuation author supplied the physical crossover, collective
experiment and channel arguments; a separate reviewer independently
checked the finite identities, uniform remainders, endpoints and CPTP
constructions and prepared the appendix above. Its terminal audit
also independently checked the GPT Pro-originated strengthening in
§1137. The audit corrected an intermediate inequality in the research
proof by using the exact normalized numerator identity in §1138.1.

As diagnostic evidence, that reviewer ran 42 direct four-state
spectral calculations at 85 decimal digits, covering $s$ from
$10^{-20}$ through $1$ to $10^{20}$, and 96 complex noncommuting
collapse samples in environmental dimensions $2,3,5$. The largest
relative exact-identity error was $2.511\times10^{-63}$; the largest
observed quotient relative error divided by $\eta$ was $0.501209$,
below the proved bound $16$. These finite diagnostics supplement the
analytic proofs and do not certify additional parameter regions.
The source comparison is exactly the pinned comparison described in
§1138.2, without a broader priority claim. Writing and scoped intake
use the repository's `theory-volume-template` and `codex-theory-ingest`
skills. These are ordinary mathematical results; no Lean acceptance
is asserted. The sufficient collective condition $NB\to0$, the
matched chart, and the separately chosen reference parameters in
§§1136–1137 retain their stated quantifiers.

## 追加锚（本行以下为增补区）
## 1139. An exact compact certificate for every retained orientation

This ordinary mathematical append uses Theory revision
`b60c382267a0c59f46b34fef0d3574097a77049d`, specifically the original
physical tangent of §1128, the adaptive weight of §1129, and the exact
four-coordinate gap (1132.6). The proof and replay below are independent
of the three intervening non-certificate Petz appends. No assertion from
those sections is used. All traces are ordinary, logarithms natural,
and trace norms unhalved.

**Theorem 1139.1 (A compact radius–ratio region, all orientations).**
Let $p$ be any faithful qubit of radius $r$, with arbitrary orientation
and coherence phase. Use precisely the adaptive weight $\mathcal A_p$
of (1132.1). For arbitrary positive environmental eigenvalues $x,y$,
$$
 \frac{11}{20}\le r\le\frac{13}{20},\qquad
 2\le|\log(x/y)|\le8
 \quad\Longrightarrow\quad
 q_{xy}(Z)\le x\operatorname{Tr}\mathcal A_pZZ^*
                 +y\operatorname{Tr}\mathcal A_pZ^*Z
 \quad(Z\in M_2(\mathbb C)).
 \tag{1139.1}
$$
For $x+y=1$, every orientation $0\le u\le1$ satisfies the stronger
strict full-matrix assertion
$$
 \mathcal M>0,\qquad
 d\det(a\mathcal M)\ge
 \frac{445130551164504513614723081194980882175287}
 {1461501637330902918203684832716283019655932542976}
 >\frac1{4000000}.
 \tag{1139.2}
$$
Here $a=p_{00}$ and $d$ is defined below. The proof verifies 1,075
closed continuous parameter boxes covering the entire stated region;
they are not samples of radii, ratios or orientations.

For the full physical consequence, suppose a fixed finite faithful
environmental density $\tau$ has eigenvalues $\tau_j$ such that every
pair satisfies either $\tau_j=\tau_k$ or
$2\le|\log(\tau_j/\tau_k)|\le8$. Then every admissible physical
tangent of Theorem 1128.1, with both original marginal constraints,
obeys
$$
 \max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(r),\qquad
 \|M_{\rm phys}\|_1^2\le K(r)L_{\rm phys},\qquad
 K(r)=4\left(\frac{1+r}{2}+\frac r{\log((1+r)/(1-r))}\right).
 \tag{1139.3}
$$
This includes a two-level environment with log-ratio in the certified
interval and arbitrary eigenvalue multiplicities. It does not assert
(1139.3) for an arbitrary environmental spectrum merely because its
largest ratio is in that interval: every pair must have a proved budget.
The balanced pairs use Theorem 1132.1. Other previously proved pair
regions may likewise be combined when they cover every pair.

### 1139.1. Exact physical gap, scaling and positive base

First use real retained gauge and normalize $x+y=1$. Put
$$
\begin{gathered}
 \alpha=(1+r)/2,\quad\beta=(1-r)/2,\quad
 \Lambda=\log(\alpha/\beta),\quad m=r/\Lambda,\\
 u=\cos^2(\omega/2),\quad v=1-u,\quad
 \theta=\sqrt{uv},\quad a=\alpha u+\beta v,\quad
 b_+=4(\alpha-m)/\Lambda,\quad b_-=4(m-\beta)/\Lambda,\\
 \delta=2\beta rv/a,\qquad
 \mathcal A_p=4pEp/a+b_+P_++b_-P_-+\delta I,
 \quad E=|0\rangle\langle0|,\quad
 \operatorname{Tr}\mathcal A_p=4(\alpha+m).
\end{gathered}
\tag{1139.4}
$$
Here $P_\pm$ are the spectral projections of $p$. For
$m(s,t)=\int_0^1s^q t^{1-q}\,dq$, define
$$
\begin{gathered}
 h=m(x,y),\quad n_+=m(\alpha x,\beta y)/h,\quad
 n_-=m(\beta x,\alpha y)/h,\quad\gamma=1-n_+-n_-,\\
 f_+=(\alpha\sqrt x+\beta\sqrt y)/(\sqrt x+\sqrt y),\quad
 f_-=(\beta\sqrt x+\alpha\sqrt y)/(\sqrt x+\sqrt y),\\
 F=(\alpha u,\alpha\theta,\beta\theta,\beta v)^T,\quad
 G=(\alpha u,\beta\theta,\alpha\theta,\beta v)^T,\\
 R=(a\alpha,\theta(f_+-n_+),\theta(f_--n_-),a\beta)^T,
 \qquad d=a^2+\gamma uv,\\
 S=\begin{pmatrix}\alpha\beta&0&0&-\alpha\beta\\
 0&n_+&0&0\\0&0&n_-&0\\-\alpha\beta&0&0&\alpha\beta\end{pmatrix}.
\end{gathered}
$$
Joint concavity and homogeneity of the logarithmic mean give
$0\le\gamma\le1$, and hence $d\ge a^2>0$. With
$B=\operatorname{diag}(b_+,xb_++yb_-,xb_-+yb_+,b_-)$, the matrix is
exactly the original gap
$$
 \mathcal M=B+\delta I+\frac4a(xFF^T+yGG^T)
                  -4h(S+RR^T/d).
 \tag{1139.5}
$$
The coordinates are $(Z_{++},Z_{+-},Z_{-+},Z_{--})$, all complex and
independent. No Hermitian-test restriction, deleted cross coordinate,
or source relaxation has been made.

For clarity, the underlying pair dual has the original retained trace
constraint $\operatorname{Tr}X=0$, with arbitrary complex $X$ and
independent complex $s_0,w,w'$. In the original retained basis, if $c=p_{01}$ and
$\mathcal B_{xy}(X)=\sum_{i,l}P_iXP_l/m(p_ix,p_ly)$, its cost is
$$
 L_{xy}=\operatorname{Tr}X^*\mathcal B_{xy}(X)
 -2\operatorname{Re}(\overline{X_{00}}s_0)/h
 +a|s_0|^2/h+a|w|^2/x+a|w'|^2/y.
$$
Its residual is
$$
 X-\begin{pmatrix}
 as_0&c\dfrac{\sqrt y}{\sqrt x+\sqrt y}s_0+a\sqrt{x/y}\,w'\\
 c\dfrac{\sqrt x}{\sqrt x+\sqrt y}s_0+a\sqrt{y/x}\,w&
 c(\sqrt{y/x}\,w+\sqrt{x/y}\,w')
 \end{pmatrix}.
$$
The squared dual uses pairing $2\operatorname{Re}\operatorname{Tr}Z^*$
against this residual, divided by $L_{xy}$. Completing these independent
squares gives (1139.5), as in (1132.2)–(1132.6).

We give the positive-base argument explicitly, so that a determinant
certificate has its necessary inertia justification. The two cross
diagonals of $B-4hS$ are strictly positive when $x\ne y$. Indeed,
$$
 b_+=4\int_0^1t\alpha^t\beta^{1-t}\,dt,\qquad
 b_-=4\int_0^1(1-t)\alpha^t\beta^{1-t}\,dt,
$$
and strict weighted arithmetic–geometric mean gives
$$
 xb_++yb_->4m(\alpha x,\beta y)=4hn_+,
 \qquad xb_-+yb_+>4m(\beta x,\alpha y)=4hn_-.
$$
For the outside coordinates use $h\le1/2$, so their block is bounded
below by
$$
 D_0=\operatorname{diag}(b_+,b_-)
       -2\alpha\beta\begin{pmatrix}1&-1\\-1&1\end{pmatrix}>0.
 \tag{1139.6}
$$
Here is a proof of the last strict inequality at every $0<r<1$.
Set $g=1-2m$ and $G_0=1-\sqrt{1-r^2}$. The integral formula implies
$\sqrt{\alpha\beta}\le m\le1/2$, so $0\le g\le G_0<r^2$.
Also $b_\pm=(1-g)(r\pm g)/r>0$ and
$$
 \det D_0=(1-g)f(g),\qquad
 f(g)=r^2-g-g^2(1-g)/r^2.
$$
On $[0,G_0]$, $f'(g)=-1+(3g^2-2g)/r^2<0$, because
$3g^2-2g\le g<r^2$. Using $r^2=G_0(2-G_0)$ gives
$f(G_0)=G_0(1-G_0)^2/(2-G_0)>0$. Thus $\det D_0>0$.
Conjugating its rank-one subtraction by the inverse square root of
$\operatorname{diag}(b_+,b_-)$ leaves $I-tt^T$, whose only nonunit eigenvalue is positive by this
determinant calculation. This proves (1139.6).

Consequently $B+\delta I-4hS>0$ at all orientations whenever
$x\ne y$, including $u=0,1$. Put
$$
 T=a(B+\delta I-4hS),\qquad C=T+4xFF^T+4yGG^T>0.
$$
Then
$$
 a\mathcal M=C-\frac{4ah}{d}RR^T.
 \tag{1139.7}
$$
Congruence by $C^{-1/2}$ gives an identity matrix minus one positive
rank-one form. It has three eigenvalues equal to one, and the sign
of its fourth eigenvalue is the sign of its determinant. Thus
$\det(a\mathcal M)>0$ is sufficient for $\mathcal M>0$ here.
We do not use determinant positivity as a general matrix criterion.

### 1139.2. Exact rank expansion and continuous certificate

For vectors $V_1,\ldots,V_k$ define
$\Phi_T(V_1\wedge\cdots\wedge V_k)$ as the coefficient of
$z_1\cdots z_k$ in
$\det(T+\sum_jz_jV_jV_j^T)$, and put $\Phi_T(1)=\det T$.
Multilinearity gives
$$
\begin{aligned}
 P_+={}&\det T+4x\Phi_T(F)+4y\Phi_T(G)
                      +16xy\Phi_T(F\wedge G),\\
 P_-={}&\Phi_T(R)+4x\Phi_T(F\wedge R)+4y\Phi_T(G\wedge R)
                      +16xy\Phi_T(F\wedge G\wedge R),\\
 d\det(a\mathcal M)={}&dP_+-4ahP_-.
\end{aligned}
\tag{1139.8}
$$
The source rank-one update occurs at most once. The matrix $T$ has only
one off-diagonal pair, in the two outside coordinates. Every occurrence
of a cross coordinate in a minor contributes a factor $\theta$; paired
minors replace these by powers of $uv$. Therefore (1139.8) is a
polynomial in $u$ of degree at most eight, with scalar coefficients
depending on $r,\eta$. The replay independently proves the displayed
special wedge minors and the general three-update determinant identity
by exact integer polynomial expansion, not by evaluation at sample
points. Its Kronecker encoding is injective because every individual
variable degree is less than eight.

For scalar enclosures the replay uses intervals whose endpoints are
integers divided by $2^{160}$. Addition, multiplication, reciprocals
and division round outwards by integer floor and ceiling division.
Logarithms use binary range reduction and
$\log t=2\operatorname{atanh}((t-1)/(t+1))$ on $1\le t\le2$.
The 70-term positive series has tail at most
$z^{141}/(141(1-z^2))$. Exponentials use the degree-40 Taylor polynomial
at $\eta/128$ with tail at most
$(\eta/128)^{41}/(41!(1-(\eta/128)/42))$, followed by seven squarings.
Coincident logarithmic-mean arguments use their exact equality value.
Separate monotonicity of the mean encloses variable arguments.

Two further enclosure steps deserve explicit justification. Writing
$n_\pm$ as averages of $\alpha^t\beta^{1-t}$ and
$\beta^t\alpha^{1-t}$ against the probability density proportional
to $e^{\eta t}$ shows that $n_+$ increases and $n_-$ decreases with
$\eta$. For example its derivative is the covariance with $t$;
the covariance of two increasing functions is nonnegative, by the
double-integral identity. Also
$h=\tanh(\eta/2)/\eta$ decreases for $\eta>0$, and $x$ increases.
Thus endpoint enclosures in $\eta$ remain valid for every radius in
the interval. For $b_\pm$, the replay intersects the direct formula
with its interval first-order Taylor enclosure in $r$ about the box
center. It uses the exact derivatives
$$
 \Lambda'=2/(1-r^2),\quad
 m'=(\Lambda-r\Lambda')/\Lambda^2,
$$
and differentiates $b_\pm$ directly. Finally the intersection
$\gamma\in[0,1]$ uses its proved bound, not a numerical truncation.

Each partition leaf is a closed box in $(r,\eta,u)$. On a leaf,
substitute $u=u_0+(u_1-u_0)t$, $0\le t\le1$. For power coefficients
$p_j$, the degree-$n$ Bernstein coefficients are enclosed by
$$
 b_k=\sum_{j=0}^kp_j\binom kj/\binom nj.
$$
The Bernstein basis is nonnegative and sums to one. Thus a strictly
positive lower endpoint for every $b_k$ proves the lower bound on the
entire leaf, with $r,\eta$ enclosed throughout. All 1,075 leaves pass
without any additional Bernstein subdivision. The stored binary tree
has 2,149 nodes: `0` means certify the current box; `1,2,3` bisect,
respectively, $r,\eta,u$ at the exact midpoint and visit left before
right. Verification requires that the traversal exhaust the whole
initial box and consumes every tree entry. The minimum coefficient
lower bound is exactly the rational number in (1139.2).

This proves the normalized positive-ratio assertion. Exchanging $x,y$
and replacing $Z$ by $Z^*$ exchanges the two cross coordinates and
$F,G$, giving negative ratios. Homogeneity restores arbitrary common
scale of $x,y$. A retained diagonal unitary restores the coherence
phase and conjugates the gap unitarily. Real positive definiteness
controls arbitrary complex $z$, since
$z^*\mathcal Mz=(\operatorname{Re}z)^T\mathcal M\operatorname{Re}z
+(\operatorname{Im}z)^T\mathcal M\operatorname{Im}z$.

### 1139.3. Full physical assembly and the original marginals

The balanced scalar budget is already Theorem 1132.1. For one full
Hermitian contraction $T$, not independently chosen block tests,
Proposition 1128.2 gives
$$
 Q_{p,\tau}(T)=\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)
               +\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk}),\qquad
 \bar T=\sum_j\tau_jT_{jj}.
$$
When every pair is covered, the scalar and pair budgets imply
$$
 Q_{p,\tau}(T)\le\operatorname{Tr}(\mathcal A_p\otimes\tau)T^2
 \le\operatorname{Tr}\mathcal A_p=K(r).
$$
Only the nonnegative centering term has been dropped. The trace-zero
source constraint and the independent complex $w,w'$ remain those of
the original pair dual. The reduced assembly has both partial traces
of $H$ zero and weighted scalar mean zero. Undo the gauge
$(H,S,D,W)\mapsto(H-p\otimes D,S-D,0,W)$ to recover general
$H=H^*$ with $\operatorname{Tr}_EH=0$ and $\operatorname{Tr}_BH=D$,
Hermitian traceless $S,D$, and arbitrary complex traceless $W$.
Here $L_{\rm phys},M_{\rm phys}$ mean exactly (1128.3), equivalently
(1132.21); the gauge preserves both. Trace duality proves (1139.3).

For explicit physical hypotheses, the finite paths are precisely
$$
\begin{gathered}
 C_\epsilon=\epsilon^2(S-D)/(1+\epsilon^2),\qquad
 \rho_{\epsilon,t}=p\otimes\tau+t(H+p\otimes C_\epsilon),\\
 \sigma_{\epsilon,t}=\frac1{1+\epsilon^2}
 \begin{pmatrix}\epsilon^2(\tau+tS)&\epsilon tW^*\\
                 \epsilon tW&\tau+tD\end{pmatrix},\qquad
 Q_\epsilon=\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2}.
\end{gathered}
$$
They are faithful densities for a sufficiently small fixed interval
of $t$, uniformly in $\epsilon>0$, as in Theorem 1128.1. Their exact
original marginal identities are
$$
 \operatorname{Tr}_E\rho_{\epsilon,t}=p,\qquad
 \operatorname{Tr}_E\sigma_{\epsilon,t}=Q_\epsilon,\qquad
 \operatorname{Tr}_B\rho_{\epsilon,t}
 =\operatorname{Tr}_B\sigma_{\epsilon,t}=\tau+t(D+C_\epsilon).
$$
The environmental identity includes off-diagonal entries. No marginal
condition is imposed on the Petz return. For the actual ordinary return
$$
 Y_{\epsilon,t}=\sqrt{\sigma_{\epsilon,t}}
 (Q_\epsilon^{-1/2}pQ_\epsilon^{-1/2}\otimes I)
 \sqrt{\sigma_{\epsilon,t}},\qquad
 \Delta=D(\rho_{\epsilon,t}\Vert\sigma_{\epsilon,t})-D(p\Vert Q_\epsilon),
$$
Theorem 1128.1 gives, along $\epsilon=t^4$,
$\Delta=t^2L_{\rm phys}+o(t^2)$ and
$\rho-Y=tM_{\rm phys}+o(t)$. If $L_{\rm phys}>0$, the limiting actual
ratio $\|\rho-Y\|_1^2/\Delta$ is bounded by $K(r)$. If
$L_{\rm phys}=0$, the inherited exact characterization is
$H=p\otimes D$, $S=D$, $W=0$: these are product paths with zero loss
and residual. The result is a fixed-instance boundary Hessian bound,
not a nonlinear universal bound or a solution of the full Petz problem.

### 1139.4. Embedded exact replay, pin and independent audit

Save the next two blocks verbatim as `replay.py` and `certificate.json`
in the same directory. Run `python3 -B replay.py --verify` with
assertions enabled. The standard-library replay checks universal
polynomial identities, recomputes every interval coefficient, verifies
coverage of the full initial box and reproduces the exact lower bound.
No repository, numerical package, network access, external lemma file,
or missing partition data is needed. Running without arguments instead
regenerates the bounded partition and certificate.

The replay is the supplied exact implementation, embedded verbatim.
Its interval primitives derive from §1129.3; its low-rank determinant
expansion and compact certificate concern the full matrix (1132.6).
The source hashes in the JSON identify antecedent blobs; the audit
checked these against exact `git show` reads at the stated pin, rather
than treating the strings as proof of source identity. The replay
itself needs no source checkout to perform the mathematical verification.

```python
#!/usr/bin/env python3
"""Full four-coordinate compact Petz certificate; exact outward integers only.
Interval primitives adapted from pinned Theory section 1129.3.
See result.txt. Run python3 -B replay.py; --verify checks certificate.json.
"""
import json
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
import sys
from pathlib import Path
from functools import lru_cache

assert __debug__, 'Assertions must be enabled'

BITS = 160
SCALE = 1 << BITS


def ceildiv(a, b):
    return -((-a)//b)


class I:
    def __init__(self, x=0, hi=None, raw=False):
        if raw:
            self.lo, self.hi = x, hi
        elif isinstance(x, I):
            self.lo, self.hi = x.lo, x.hi
        else:
            assert not isinstance(x,float), 'Floating point is not accepted'
            q = F(x)
            self.lo = q.numerator*SCALE//q.denominator
            self.hi = ceildiv(q.numerator*SCALE, q.denominator)
        assert self.lo <= self.hi

    def __add__(self, other):
        y = I(other)
        return I(self.lo+y.lo, self.hi+y.hi, raw=True)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo, raw=True)

    def __sub__(self, other):
        return self + (-I(other))

    def __rsub__(self, other):
        return I(other) + (-self)

    def __mul__(self, other):
        y = I(other)
        vals = [self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi]
        return I(min(vals)//SCALE, ceildiv(max(vals), SCALE), raw=True)

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo*self.hi > 0
        return I(SCALE*SCALE//self.hi, ceildiv(SCALE*SCALE, self.lo), raw=True)

    def __truediv__(self, other):
        return self*I(other).reciprocal()

    def __rtruediv__(self, other):
        return I(other)*self.reciprocal()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = I(1); base = self
        while n:
            if n % 2: out = out*base
            base = base*base; n //= 2
        return out


def atanh_series(z, count=70):
    """0 <= z <= 1/3; sum through power 2*count-1, bound the tail."""
    assert 0 <= z.lo and 3*z.hi <= SCALE+3
    power = z; z2 = z*z; total = I(0)
    for k in range(count):
        total = total + power/F(2*k+1)
        power = power*z2
    tail = power/(F(2*count+1)*(1-z2))
    return I(total.lo, total.hi+tail.hi, raw=True)


LOG2 = 2*atanh_series(I(F(1,3)))


def log_endpoint(q):
    """An exact rational interval for log(q), for any positive Fraction."""
    q = F(q); assert q > 0
    k = q.numerator.bit_length()-q.denominator.bit_length()
    unit = F(2)**k
    while q < unit: k -= 1; unit /= 2
    while q >= 2*unit: k += 1; unit *= 2
    v = q/unit
    z = I((v-1)/(v+1))
    return k*LOG2+2*atanh_series(z)


def exp_interval(t):
    """0 <= t <= 64.  Taylor at t/128, then seven exact squarings."""
    assert t.lo >= 0 and t.hi <= 64*SCALE
    z = t/128; term = I(1); total = term
    for k in range(1, 41):
        term = term*z/k
        total = total+term
    nextterm = term*z/41
    tail = nextterm/(1-z/42)
    out = I(total.lo, total.hi+tail.hi, raw=True)
    for _ in range(7): out = out*out
    return out


def mean_endpoint(u, v):
    """m(u,v) at positive rational endpoints; the equality case is exact."""
    u, v = F(u), F(v)
    assert u > 0 and v > 0
    if u == v: return I(u)
    if u < v: u, v = v, u
    return I(u-v)/log_endpoint(u/v)


def mean_interval(u, v):
    """The logarithmic mean increases separately in both inputs."""
    low = mean_endpoint(F(u.lo, SCALE), F(v.lo, SCALE))
    high = mean_endpoint(F(u.hi, SCALE), F(v.hi, SCALE))
    return I(low.lo, high.hi, raw=True)


def log_interval(v):
    low=log_endpoint(F(v.lo,SCALE));high=log_endpoint(F(v.hi,SCALE))
    return I(low.lo,high.hi,raw=True)


def box(lo, hi):
    return I(I(lo).lo, I(hi).hi, raw=True)


class P:
    """Power polynomial in u with outward interval coefficients."""
    def __init__(self, value=0):
        self.c = value.c if isinstance(value, P) else (
            list(value) if isinstance(value, (list, tuple)) else [I(value)])

    def __add__(self, other):
        b=P(other).c
        return P([(self.c[k] if k<len(self.c) else I(0)) +
                  (b[k] if k<len(b) else I(0))
                  for k in range(max(len(self.c),len(b)))])
    __radd__=__add__

    def __neg__(self): return P([-x for x in self.c])
    def __sub__(self, other): return self+-P(other)
    def __rsub__(self, other): return P(other)+-self

    def __mul__(self, other):
        b=P(other).c
        out=[I(0) for _ in range(len(self.c)+len(b)-1)]
        for j,x in enumerate(self.c):
            for k,y in enumerate(b): out[j+k]=out[j+k]+x*y
        return P(out)
    __rmul__=__mul__

    def __pow__(self, n):
        out=P(1)
        for _ in range(n): out=out*self
        return out


ROWS=tuple(range(4))


def permutation_sign(p):
    return -1 if sum(p[i]>p[j] for i in range(len(p))
                    for j in range(i+1,len(p)))%2 else 1


def determinant(m):
    n=len(m)
    return sum((permutation_sign(p)*product(m[i][p[i]] for i in range(n))
                for p in permutations(range(n))), P(0))


def product(values):
    out=P(1)
    for value in values: out=out*value
    return out


def rank_fast(T,wedge,S,wrap=P):
    """Exact complementary-minor formula; cross theta factors give S**k."""
    t0,t1,t2,t3=[T[i][i] for i in ROWS]; c=T[0][3]
    J=t0*t3-c*c
    out=wrap(0); k=len(next(iter(wedge)))
    for size in range(3):
        for cross in combinations((1,2),size):
            l=k-size
            if not 0<=l<=2: continue
            crossfactor=wrap(1)
            for i in (1,2):
                if i not in cross: crossfactor=crossfactor*T[i][i]
            crossfactor=crossfactor*S**size
            if l==0:
                w=wedge.get(cross,wrap(0)); term=J*w*w
            elif l==1:
                w=wedge.get(tuple(sorted((0,)+cross)),wrap(0))
                z=wedge.get(tuple(sorted((3,)+cross)),wrap(0))
                term=t3*w*w+t0*z*z+c*w*z*(2*(-1)**(size+1))
            else:
                w=wedge.get(tuple(sorted((0,3)+cross)),wrap(0)); term=w*w
            out=out+crossfactor*term
    return out


def wedges(A,B,r,a,U,V,p,q,gamma,wrap=P):
    f={(0,):U*A,(1,):wrap(A),(2,):wrap(B),(3,):V*B}
    g={(0,):U*A,(1,):wrap(B),(2,):wrap(A),(3,):V*B}
    rr={(0,):a*A,(1,):wrap(p),(2,):wrap(q),(3,):a*B}
    fg={(0,1):-U*(A*r),(0,2):U*(A*r),(1,2):wrap(r),
        (1,3):V*(B*r),(2,3):-V*(B*r)}
    def with_r(c1,c2):
        return {(0,1):(U*p-a*c1)*A,(0,2):(U*q-a*c2)*A,
                (0,3):a*(2*U-1)*(A*B), (1,2):wrap(c1*q-c2*p),
                (1,3):(a*c1-V*p)*B,(2,3):(a*c2-V*q)*B}
    fgr={(0,1,2):(a-U*gamma)*(A*r),
         (0,1,3):-a*(2*U-1)*(A*B*r),
         (0,2,3):a*(2*U-1)*(A*B*r),
         (1,2,3):(a-V*gamma)*(B*r)}
    return f,g,rr,fg,with_r(A,B),with_r(B,A),fgr


@lru_cache(maxsize=256)
def scalars(rlo,rhi,elo,ehi):
    r=box(rlo,rhi); A=(1+r)/2; B=(1-r)/2
    lam=log_interval(A/B); m=r/lam
    bp=4*(A-m)/lam; bm=4*(m-B)/lam
    rc=(rlo+rhi)/2; half=(rhi-rlo)/2
    lc=log_endpoint((1+rc)/(1-rc)); mc=rc/lc
    lp=2/(1-r*r); mp=(lam-r*lp)/(lam*lam)
    dbp=4*((F(1,2)-mp)/lam-(A-m)*lp/(lam*lam))
    dbm=4*((mp+F(1,2))/lam-(m-B)*lp/(lam*lam))
    bpc=4*((1+rc)/2-mc)/lc; bmc=4*(mc-(1-rc)/2)/lc
    bp_taylor=bpc+dbp*box(-half,half); bm_taylor=bmc+dbm*box(-half,half)
    bp=I(max(bp.lo,bp_taylor.lo),min(bp.hi,bp_taylor.hi),raw=True)
    bm=I(max(bm.lo,bm_taylor.lo),min(bm.hi,bm_taylor.hi),raw=True)
    def at(e):
        ex=exp_interval(I(e))
        xx=box(F(ex.lo,SCALE+ex.lo),F(ex.hi,SCALE+ex.hi)); yy=1-xx
        hh=(2*xx-1)/e
        return xx,hh,mean_interval(A*xx,B*yy)/hh,mean_interval(B*xx,A*yy)/hh
    xl,hl,npl,nml=at(elo); xh,hh,nph,nmh=at(ehi)
    x=I(xl.lo,xh.hi,raw=True); y=1-x
    h=I(hh.lo,hl.hi,raw=True)
    # Exponential tilting makes n+ increasing and n- decreasing in eta.
    np=I(npl.lo,nph.hi,raw=True); nm=I(nmh.lo,nml.hi,raw=True)
    gamma=1-np-nm
    gamma=I(max(0,gamma.lo),min(SCALE,gamma.hi),raw=True)
    root=exp_interval(box(elo,ehi)/2)
    tanh=box(F(root.lo-SCALE,root.lo+SCALE),F(root.hi-SCALE,root.hi+SCALE))
    fp=(1+r*tanh)/2; fm=(1-r*tanh)/2
    return r,A,B,bp,bm,x,y,h,np,nm,gamma,fp-np,fm-nm


def coefficients(rlo,rhi,elo,ehi,ulo=F(0),uhi=F(1)):
    U=P([I(ulo),I(uhi-ulo)]); V=1-U; S=U*V
    r,A,B,bp,bm,x,y,h,np,nm,gamma,p,q=scalars(rlo,rhi,elo,ehi)
    a=P(B)+U*r
    reserve=V*(2*B*r)
    base=[bp-4*h*A*B, x*bp+y*bm-4*h*np,
          x*bm+y*bp-4*h*nm,bm-4*h*A*B]
    T=[[P(0) for _ in ROWS] for _ in ROWS]
    for i in ROWS: T[i][i]=a*base[i]+reserve
    T[0][3]=T[3][0]=a*(4*h*A*B)
    # Exact stripped minors of [F,G], [F,R], [G,R], [F,G,R].
    f,g,rr,fg,fr,gr,fgr=wedges(A,B,r,a,U,V,p,q,gamma)
    d=a*a+S*gamma
    pos=determinant(T)+rank_fast(T,f,S)*(4*x)+rank_fast(T,g,S)*(4*y)+rank_fast(T,fg,S)*(16*x*y)
    neg=rank_fast(T,rr,S)+rank_fast(T,fr,S)*(4*x)+rank_fast(T,gr,S)*(4*y)+rank_fast(T,fgr,S)*(16*x*y)
    cleared=d*pos-a*neg*(4*h)
    assert len(cleared.c)<=9, len(cleared.c)
    return cleared.c


def bernstein(c):
    n=len(c)-1
    return [sum((c[j]*F(comb(k,j),comb(n,j)) for j in range(k+1)),I(0))
            for k in range(n+1)]


def split_bernstein(b):
    left=[b[0]]; right=[b[-1]]
    while len(b)>1:
        b=[(b[j]+b[j+1])/2 for j in range(len(b)-1)]
        left.append(b[0]); right.append(b[-1])
    return left,list(reversed(right))


def orientation_bound(c,depth=12):
    stack=[(bernstein(c),0)]; margin=SCALE; used=0; maxdepth=0
    while stack:
        b,k=stack.pop()
        if min(v.lo for v in b)>0:
            margin=min(margin,min(v.lo for v in b)); used+=1; maxdepth=max(maxdepth,k)
        elif k==depth: return None
        else:
            l,r=split_bernstein(b); stack.extend([(r,k+1),(l,k+1)])
    return margin,used,maxdepth


class E:
    """Sparse exact integer polynomial used only for universal identities.

    Variables map to z**(8**j). Individual degrees below 8 make this
    Kronecker substitution injective; no point sampling is involved.
    """
    def __init__(self,v=0):
        self.c=v.c if isinstance(v,E) else (v if isinstance(v,dict) else ({0:v} if v else {}))
    def __add__(self,v):
        c=dict(self.c)
        for j,b in E(v).c.items(): c[j]=c.get(j,0)+b
        return E({j:b for j,b in c.items() if b})
    __radd__=__add__
    def __neg__(self): return E({j:-b for j,b in self.c.items()})
    def __sub__(self,v): return self+-E(v)
    def __rsub__(self,v): return E(v)+-self
    def __mul__(self,v):
        c={}
        for i,a in self.c.items():
            for j,b in E(v).c.items(): c[i+j]=c.get(i+j,0)+a*b
        return E({j:b for j,b in c.items() if b})
    __rmul__=__mul__
    def __pow__(self,n):
        out=E(1)
        for _ in range(n): out=out*self
        return out
    def __eq__(self,v): return self.c==E(v).c


def exact_det(M):
    out=E(0)
    for perm in permutations(range(len(M))):
        term=E(permutation_sign(perm))
        for i,j in enumerate(perm): term=term*M[i][j]
        out=out+term
    return out


def algebra_check():
    # The special F,G,R minors: individual degrees <= 6 < 8.
    A,a,u,p,q=[E({8**j:1}) for j in range(5)]
    B=1-A; r=A-B; v=1-u
    ws=wedges(A,B,r,a,u,v,p,q,p+q,E)
    raw=[[A*u,A*u,A*a],[A,B,p],[B,A,q],[B*v,B*v,B*a]]
    columns=[(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]
    for cols,w in zip(columns,ws):
        for rows in combinations(ROWS,len(cols)):
            assert exact_det([[raw[i][j] for j in cols] for i in rows])==w.get(rows,E(0))
    # An independent direct 4x4 determinant with arbitrary three rank
    # vectors and arbitrary update coefficients. Individual degrees:
    # t_i<=1,c<=2,theta<=4,z_i<=4,v_ij<=2, all below 8.
    var=[E({8**j:1}) for j in range(21)]
    t0,t1,t2,t3,c,theta=var[:6]
    z=var[6:9]; vv=[var[9+4*j:13+4*j] for j in range(3)]
    T=[[E(0) for _ in ROWS] for _ in ROWS]
    for i,t in enumerate((t0,t1,t2,t3)): T[i][i]=t
    T[0][3]=T[3][0]=c
    full=[[T[i][j]+sum((z[k]*vv[k][i]*vv[k][j]*
           theta**(int(i in (1,2))+int(j in (1,2))) for k in range(3)),E(0))
           for j in ROWS] for i in ROWS]
    rhs=exact_det(T)
    for size in (1,2,3):
        for cols in combinations(range(3),size):
            w={rows:exact_det([[vv[j][i] for j in cols] for i in rows])
               for rows in combinations(ROWS,size)}
            mult=E(1)
            for j in cols: mult=mult*z[j]
            rhs=rhs+mult*rank_fast(T,w,theta*theta,E)
    assert exact_det(full)==rhs
    print('PASS: universal exact wedge and three-update determinant identities',flush=True)


PIN='b60c382267a0c59f46b34fef0d3574097a77049d'
SOURCES={
    'ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XX.md':
        '8f46946bd0079af337ba758dd2a133d2e2a02e348c7486490e6e61f40d584d22',
    'ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXI.md':
        'c484b366c15bde3759dd9244eec8c4c8d7ce089cfc1f17d3e1d3a601c06b8545'}
DOMAIN=(F(11,20),F(13,20),F(2),F(8),F(0),F(1))
CERT=Path(__file__).with_name('certificate.json')


def children(bounds,axis):
    lo,hi=bounds[2*axis:2*axis+2]; mid=(lo+hi)/2
    left=list(bounds); right=list(bounds)
    left[2*axis+1]=mid; right[2*axis]=mid
    return tuple(left),tuple(right)


def choose_axis(b):
    r0,r1,e0,e1,u0,u1=b
    if u1-u0>F(1,8): return 2
    return 0 if (r1-r0)*10>e1-e0 else 1


def generate():
    stack=[DOMAIN]; tree=[]; margin=SCALE; leaves=0; tried=0; orient=0; depth=0
    while stack:
        b=stack.pop(); tried+=1
        c=coefficients(*b)
        positive=orientation_bound(c,3)
        if positive:
            tree.append('0'); leaves+=1
            margin=min(margin,positive[0]); orient+=positive[1]; depth=max(depth,positive[2])
        else:
            axis=choose_axis(b)
            assert b[2*axis+1]-b[2*axis]>F(1,1<<24),b
            tree.append(str(axis+1)); l,r=children(b,axis); stack.extend((r,l))
        if tried%2000==0:
            print('evaluations',tried,'certified boxes',leaves,'pending',len(stack),flush=True)
    cert=dict(theory_revision=PIN,source_sha256=SOURCES,bits=BITS,domain=list(map(str,DOMAIN)),
              polynomial='d det(a M)',degree_bound=8,
              tree=''.join(tree),boxes=leaves,orientation_bernstein_leaves=orient,
              orientation_max_depth=depth,
              determinant_lower_numerator=str(margin),denominator=str(SCALE))
    CERT.write_text(json.dumps(cert,indent=2)+'\n')
    print(json.dumps({k:v for k,v in cert.items() if k!='tree'},indent=2))


def verify():
    cert=json.loads(CERT.read_text())
    assert cert['theory_revision']==PIN and cert['bits']==BITS
    assert cert['source_sha256']==SOURCES and cert['polynomial']=='d det(a M)'
    assert cert['domain']==list(map(str,DOMAIN)) and cert['degree_bound']==8
    assert cert['denominator']==str(SCALE)
    stack=[DOMAIN]; leaves=0; margin=SCALE; orient=0; depth=0
    for code in cert['tree']:
        assert stack,'extra tree nodes'
        b=stack.pop()
        if code=='0':
            out=orientation_bound(coefficients(*b),3)
            assert out is not None,('not certified',b)
            leaves+=1; margin=min(margin,out[0]); orient+=out[1]; depth=max(depth,out[2])
        else:
            assert code in '123'
            axis=int(code)-1; l,r=children(b,axis); stack.extend((r,l))
    assert not stack,'incomplete cover'
    assert leaves==cert['boxes'] and orient==cert['orientation_bernstein_leaves']
    assert depth==cert['orientation_max_depth']
    assert margin==int(cert['determinant_lower_numerator']) and margin>0
    assert margin*4000000>SCALE
    # Theorem 1133.1's uniform analytic tail on this radius interval.
    assert log_endpoint(F(33,7)).hi<I(F(25,16)).lo
    print('PASS:',leaves,'closed boxes;',orient,'Bernstein leaves; degree <= 8')
    print('r in [11/20,13/20], 2 <= |eta| <= 8, 0 <= u <= 1; all phases')
    print('d det(a M) >=',str(F(margin,SCALE)),flush=True)
    print('In particular d det(a M) > 1/4000000.')
    print('Theorem 1133.1 also covers |eta| >= 41 on this radius interval.')


if __name__=='__main__':
    args=sys.argv[1:]
    algebra_check()
    if args and args[0]=='--probe':
        vals=list(map(F,args[1:]))
        c=coefficients(*vals)
        print('degree',len(c)-1,'orientation',orientation_bound(c))
        print('Bernstein lower:',[str(F(v.lo,SCALE)) for v in bernstein(c)])
    elif args==['--verify']: verify()
    elif not args: generate()
    else: raise SystemExit('usage: replay.py [--verify | --probe rlo rhi elo ehi [ulo uhi]]')



```

```json
{
  "theory_revision": "b60c382267a0c59f46b34fef0d3574097a77049d",
  "bits": 160,
  "domain": [
    "11/20",
    "13/20",
    "2",
    "8",
    "0",
    "1"
  ],
  "polynomial": "d det(a M)",
  "degree_bound": 8,
  "tree": "3332221212100100210010012100100210010021210010021001001210010021001001212100100210010012002002121001002100012002002121001002100100121001002100100221210010021001001210010021001002102001002221212120001002100100121001002100100212100100210010012100100210010012121001002100012002002121000210001200200212100100210010012100100210010022121001002100100121000210002100100322212121200200100212002001001210010021001002121200200100212002001001210010021001001212100100210010012002002121001002100100120020021210010021001001210010021001002212100100210010012100021000210010022212121200200120020021200200120020012100100210010021212002001200200212002001200200121001002100100121210010021001001200200212100100210010012002002121001002100100121001002100100221210010021001001200210002100100332221212121000210001200200212100021000120020012100100210010021212100021000120020021210002100012002001210010021001001212100100210010012002002121001002100100120020021210010021001001210010021001002212100100210010012002002100100222121212100100210010012100021000212100100210010012100021000121200200100212002001002121210010021001001210002100021210010021001001210002100012120020010021200200100121210010021001001210002100021210010021001001210002100021212002001002120020010012100100210010022121001002100100121000210002100100322212121212002001002120020010012100100210010021212002001002120020010012100100210010012121000210001200200212100021000120020021212120020010021200200100121001002100100212120020010021200200100121001002100100121210002100012002002121000210001200200121210010021001001210010021001002121001002100100121001002100100212120020010021200200100121001002100100221210010021001001210010021000210010022212121212002001200200212002001200200121200200100212002001002121200200120020021200200120020012120020010021200200100121210010021001001200200212100100210010012002002121212002001200200212002001200200121200200100212002001002121200200120020021200200120020012120020010021200200100121210010021001001200200212100100210010012002001212120020010021200200100121001002100100212120020010021200200100121001002100100212121000210001002120020010012100100210010022121001002100100121001002100100212000100",
  "boxes": 1075,
  "orientation_bernstein_leaves": 1075,
  "orientation_max_depth": 0,
  "determinant_lower_numerator": "445130551164504513614723081194980882175287",
  "denominator": "1461501637330902918203684832716283019655932542976",
  "source_sha256": {
    "ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XX.md": "8f46946bd0079af337ba758dd2a133d2e2a02e348c7486490e6e61f40d584d22",
    "ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXI.md": "c484b366c15bde3759dd9244eec8c4c8d7ce089cfc1f17d3e1d3a601c06b8545"
  }
}

```

An independent recheck on 11 December 2026 ran the bounded replay to
its successful terminal exit and reviewed the interval enclosures,
universal determinant identities, positive-base inertia argument,
full complex coordinates, homogeneity, phase, and both original
marginal constraints. The source `replay.py` SHA-256 is
`80c531a1d706d38efd60f7ea18ca025ab89255f710dcfe478b5a58698276cd6e`;
the supplied `certificate.json` SHA-256 is
`7b36863d92e015e42bdfa6378472aa981e229d0fa8b4410f259a83e01e19cd62`.
Exact blobs at the pin were independently hashed: Continuation XX is
`8f46946bd0079af337ba758dd2a133d2e2a02e348c7486490e6e61f40d584d22`;
Continuation XXI is
`c484b366c15bde3759dd9244eec8c4c8d7ce089cfc1f17d3e1d3a601c06b8545`.
All immutable source reads used
`/Users/macstudio/omega/trureturing-source-theories`; its checked-out
HEAD was not substituted for the requested revision.

The antecedent coherent box in §1129 fixes a narrow orientation range;
the present certificate includes every orientation over the entire
radius and ratio intervals in (1139.1). Theorem 1132.1 supplies balanced
pairs and a qualitative adjacent strip. Theorem 1133.1 supplies the
analytic tail $|\eta|\ge16(1+\Lambda)$, which is at most $41$ here:
the replay verifies $\log(33/7)<25/16$. Sections 1134–1135 concern
sufficiently large retained log ratio and do not by themselves certify
this explicit compact radius band. Thus (1139.1) adds a finite explicit
intermediate-ratio region relative to the pin. It does not fill all
ratios: after removing antecedent strips, unresolved compact ranges
may remain within $0<|\eta|<2$ and $8<|\eta|<16(1+\Lambda)$.
The coefficient lower bound applies to $d\det(a\mathcal M)$, not
directly to the least eigenvalue of $\mathcal M$.

This is an ordinary proof with exact integer/rational verification;
no Lean/kernel verification, sharpness claim, or exhaustive external
priority claim is made. No repository mutation, build, worktree,
remote write or use of the three non-certificate appends was required.

### 1139.5. Origin and exact delivery data

The continuation author supplied the compact-region determinant
certificate and replay. A separate reviewer independently checked the
pinned sources, full physical hypotheses and analytic proof, ran the
bounded 1,075-region replay to its terminal success, and prepared the
publication appendix above. The embedded Python block is byte-for-byte
the supplied replay (SHA-256 as stated in §1139.4), and its JSON data
exactly reproduce the complete supplied certificate. The Theory writer
verified both identities before publication. The exact interval and
Bernstein gates certify closed continuous regions, rather than a
numerical sampling of orientations or ratios.
Writing and scoped intake use the repository's `theory-volume-template`
and `codex-theory-ingest` skills. The pairwise environmental hypothesis,
Hessian scope, unresolved ratio ranges and absence of Lean/kernel
acceptance remain as stated above.

## 追加锚（本行以下为增补区）

## 1140. Joint Petz testing with diverging rare occupations

Use the same source, ordinary return, original marginals, and notation
as in Theorem 1138.1. Let $m$ be the actual copy number and let the
one-copy parameters tend to their limits along any joint path of
that theorem. Write $\xi=B/(A+B)$.

**Theorem 1140.1 (The full copy window for the matched two-pole pair).**
If $m\Delta F(s)\to\ell\in[0,\infty]$, the actual binary experiments
$(\rho^{\otimes m},Y^{\otimes m})$ converge, in both directions of
maximum label-wise trace-distance simulation by channels, to the
pure qubit pair with overlap $e^{-\ell/2}$. The optimal equal-prior
error converges to $(1-\sqrt{1-e^{-\ell}})/2$.
The theorem covers all rates of $mB$, including divergence.

*Proof.* First take $\ell<\infty$. The active sector has weight
$w=A+B$ under both actual hypotheses, and the two inactive levels
agree exactly. The active return determinant is $AB(1-\chi^2)$.
Its smaller eigenvalue $B'$ therefore satisfies
$$
 0\le B-B'\le \frac{AB\chi^2}{A-B}\le C B\chi^2
$$
for small $t$, since $a\ge a_0>0$. The first inequality and upper
bound follow by rationalizing the difference of discriminants.
Replace the active return eigenvalues by $A,B$ in their own
eigenbasis. This costs exactly $B-B'$ in trace distance per copy.
At the full copy level the cost is $O(mB\chi^2)=o(1)$.
Indeed, with $\nu=k/(1+k)$ and $d=b\epsilon^2/a$ from (1138.4),
its uniform two-pole estimates give
$$
 mB\chi^2=(mA\chi^2\nu^2)d(1+k)^2,\qquad
 A\chi^2\nu^2=\Delta F(s)(1+o(1)).
\tag{1140.1}
$$
The first factor stays bounded by the assumed window. The second
factor tends to zero since $d\to0$, $dk^2=B/A\to0$ and
$dk=\sqrt{d\cdot dk^2}$. This estimate covers both spectral-ratio
endpoints. The unmodified source remains the first hypothesis.

Read the orthogonal pattern of active sectors and the two inactive
levels. It has the same distribution under both hypotheses.
Given $K$ active positions, the normalized active pair consists
of $D_\xi^{\otimes K}$ and its conjugate by $V^{\otimes K}$,
where $D_\xi=\operatorname{diag}(1-\xi,\xi)$ and $V$ maps the source
eigenvectors to the return eigenvectors. Use the Schur decomposition
already used for the physical two-orbital models in
[Jacobi KMS Active Label Cutoff Continuation I](JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md),
(89.4) and §92.4, also used in its §§97 and 100.
For the sector with index $j$ the symmetric degree is $p_j=K-2j$
and the multiplicity is $\binom Kj-\binom K{j-1}$.
The diagonal level with index $i$ has physical eigenvalue
$$
 (1-\xi)^{K-j-i}\xi^{j+i},\qquad 0\le i\le p_j.
$$
The common multiplicity state is maximally mixed and the rotation
acts in the symmetric representation, since its determinant phase
on the remaining factor cancels in the conjugation. The Schur
sector label has the same distribution in both hypotheses.
Conditional on that label, the number law is proportional to
$(\xi/(1-\xi))^i$. Its mass outside $i=0$ is at most $\xi/(1-\xi)$,
uniformly in $K$ and $j$, by summing the truncated geometric series.
Replace the spin state and its conjugate by their respective
highest weight vectors. Each full experiment changes in trace
distance by at most $\xi/(1-\xi)=o(1)$ after averaging over the
common labels.

Let $\delta_\psi$ be the defect of the overlap squared between the
dominant source and return eigenvectors of the actual active block.
The pure conditional overlap in degree $p_j$ is
$(1-\delta_\psi)^{p_j/2}$. Also
$w\delta_\psi=\Delta F(s)(1+o(1))$ by the exact eigenspace calculation
in §1138. In the source product number basis the total excitation
count is binomial of mean $K\xi$. Every level in Schur sector $j$
has $j+i$ excitations. Consequently $\mathbb E[j\mid K]\le K\xi$.
For $\ell>0$ there are arbitrarily many copies, $K/(mw)\to1$ in
probability since $w\ge a_0/2$ eventually, and $j/K\to0$ in
probability by Markov's inequality. Hence $p_j/(mw)\to1$ and the
pure conditional overlap converges in probability to $e^{-\ell/2}$.
At $\ell=0$, $p_j\le K$ gives
$\mathbb E[p_j\delta_\psi]\le mw\delta_\psi\to0$, so the
overlap converges in probability to one.

The two-way pure-state channels of §1138 apply with the common
pattern and Schur labels. Compress the span of the two conditional
vectors to a qubit in each sector and discard the flags. For the
inverse draw the labels from their common distribution, insert
the known inactive factors and multiplicity state, and apply the
inverse isometry on the two-vector span. In a one-dimensional
span use the channel that prepares its common vector. In either
direction the error from replacing the conditional overlap by
$e^{-\ell/2}$ is at most the mean trace distance of their pure
qubit representatives, which tends to zero by bounded continuity.
The trace-distance costs of both earlier replacements also vanish,
so the channels compare the two actual unmodified hypotheses.

For $\ell=\infty$ take $m'\le m$ copies with
$m'\Delta F(s)\to L$ for any fixed $L>0$, by rounding down $L/[\Delta F(s)]$.
The error over $m$ copies is at most the error for this finite window.
Let $L$ tend to infinity to obtain zero limiting equal-prior error.
A Helstrom measurement gives the channel to orthogonal pure labels
with both label errors tending to zero, since their average does.
The inverse channel prepares the indexed actual states from the
orthogonal labels. This gives the equivalence at infinity. $\square$

For a concrete divergent rare-count path, fix $\ell>0$ and take
$t=m^{-1/3}$, $\epsilon^2=t/(1-t)$ and $\chi^2=4\ell/(am)$.
Then $s=1$ and (1140.1) gives $m\Delta F(1)\to\ell$. With fixed
$a<1$, $mB$ grows on the order of $m^{2/3}$. Taking
$b=m^{-1/6}$ also lets $p$ tend to purity and gives $mB$ of order
$m^{1/2}$. Both paths use the actual positive-reference Petz maps
and the same matched-marginal construction.

The two-pole calculation of §1138 and the Schur occupation
representation of the Jacobi sections cited above supply
the exact ingredients. The independent GPT Pro audit checked
the endpoint-uniform comparison (1140.1), the Schur argument
and both channels. The mathematical proof here retains the
one-copy hypotheses of Theorem 1138.1.

### 1140.1. Exact directed comparison of the limiting experiments

**Corollary 1140.2 (Attained directed deficiency).** For binary
experiments write the directed deficiency from $\mathcal E$ to
$\mathcal F$ as the infimum, over one channel, of the maximum
label-wise trace distance to the corresponding states of
$\mathcal F$. For two actual sequences of Theorem 1140.1 with
$\ell_1\le\ell_2$, the deficiency in the direction $1$ to $2$
converges to
$$
 \frac{\sqrt{1-e^{-\ell_2}}-\sqrt{1-e^{-\ell_1}}}{2}.
\tag{1140.2}
$$
The reverse deficiency converges to zero.

*Proof.* By the two-way comparisons, replacing a sequence by
its limiting pair changes either directed deficiency by $o(1)$.
This follows by composing the simulating channels and using
trace-distance contractivity and the triangle inequality in
both directions. Write $c_i=e^{-\ell_i/2}$ and $d_i=\sqrt{1-c_i^2}$.
In a suitable qubit basis the two pure states in experiment $i$
have Bloch vectors $(\pm d_i,0,c_i)$. Their trace distance is $d_i$.
Any channel from the first experiment with maximum label error
$e$ can supply states at most $2e+d_1$ apart, by the triangle
inequality and contractivity. Thus $e\ge(d_2-d_1)/2$.

If $c_1>0$, take the channel that sends $\rho$ to
$(1-p)\rho+p X\rho X$, with $X$ the Pauli operator and
$p=(1-c_2/c_1)/2$. Its output Bloch vectors are $(\pm d_1,0,c_2)$.
Their distances from their corresponding targets are each
$(d_2-d_1)/2$. If $c_1=0$, both pairs are orthogonal and identical
up to basis choice. In the reverse direction with $c_1>0$, map
the two normalized vectors of experiment $2$ isometrically to
the target vectors of experiment $1$ tensored with auxiliary
vectors of overlap $c_2/c_1$. Their inner products agree, so
an isometry on the span exists. Trace out the auxiliary system.
The orthogonal endpoint uses the same basis identification.
This gives the exact reverse simulation and proves (1140.2). $\square$

The comparison can retain the same source and the same exact
entropy loss for both experiments even when $mB\to\infty$.
Take fixed $a\in(0,1)$, $t=m^{-1/3}$, $\lambda>0$ and
$0<s_1<s_2<\infty$. Set
$\epsilon_i^2=t/[(1-t)s_i]$ and choose $\chi_i$ so that
$\Delta_i=\lambda/m$. The diagonal resolvent formula of §1138
is continuous and strictly increasing in $\chi_i^2$, with
positive limiting coefficient at each fixed $s_i$. Thus
this choice exists for large $m$ and $\chi_i\to0$.
The common source is $p\otimes\tau$ and the two paired experiments
have $\ell_i=\lambda F(s_i)$. The attained limit in (1140.2) is
strictly positive because $F$ is strictly increasing.

## 追加锚（本行以下为增补区）

### 1140.2. Physical chart, channel convention and provenance

The original chart is exactly (1138.1)--(1138.4):
$\rho=p\otimes\tau$, the faithful reference is $\sigma$, and $Y$ is
its ordinary Petz return in (1138.3). The marginal identities are
(1138.2), imposed on $\rho$ and $\sigma$. No new marginal identity
for $Y$ is required. The one-copy hypotheses are
$a+b=1$, $a,b>0$, $a\ge a_0>0$ and $t,\epsilon,\chi\to0$
through positive values with $\chi\le1/8$. Here $A=a(1-t)$,
$B=bt$, $k=\sqrt{t/[\epsilon^2(1-t)]}$, $s=k^2$, and
$d=b\epsilon^2/a$; in particular $dk^2=B/A$.
The new notation $\nu=k/(1+k)$ is local to §1140. Equation
(1140.1) uses (1138.7)--(1138.11), and the eigenvector estimate
used above is precisely (1138.16). The proof of that one-copy
estimate does not use the sufficient condition $NB\to0$ in the
earlier collective Theorems 1138.2--1138.3. Theorem 1140.1 replaces
that collective condition while retaining the physical chart.

Trace distance throughout §1140 means
$T(\alpha,\beta)=\|\alpha-\beta\|_1/2$. Its limiting ordered pair
is exactly $\mathcal E_\ell$ in (1138.18). Each comparison uses
one CPTP map for both hypothesis labels. The Schur index ranges
over $0\le j\le\lfloor K/2\rfloor$, with
$\binom K{-1}=0$. On a zero-active pattern $K=j=p_j=0$ and the
conditional spin vector is common. On the complement of a
two-vector span the forward compression is completed by a fixed
state-preparation channel, as in §1138.4. The reverse channel
prepares the multiplicity state $I_{M_j}/\dim M_j$, as well as the
inactive factors and common classical labels. Thus every stated
error controls the maximum of the two label-wise trace distances
on the original tensor carrier, including the one-dimensional spans.

The continuation author supplied the Schur extension. An independent
GPT Pro review accepted its spectral repair, uniform endpoint
estimates, conditional spin purification and forward and reverse
CPTP comparisons. The coordinating author independently verified
the physical sector weights and supplied the attained directed
deficiency proof in Corollary 1140.2, using random Pauli conjugation
and the reverse Gram-matrix isometry. The final publication audit
checked these arguments against the published physical chart and
the label-wise trace-distance convention. The Jacobi decomposition
is reused with its actual spin multiplicities and determinant
factor; no identification with a classical occupation-only
experiment is assumed. These are ordinary mathematical proofs,
without a claim of Lean kernel verification.

## 追加锚（本行以下为增补区）

## 1141. Closing the compact-radius Petz tail with the original source

This append uses the canonical Theory revision
`ed02d70776e2339770bc308f4013072d01cbc2f5`, specifically §§1132,
1133 and 1139. It extends the explicit region in Theorem 1139.1
without changing its adaptive weight, pair cost or physical tangent.
The earlier manuscript and atom bytes remain unchanged.

**Theorem 1141.1 (Every orientation on the entire remaining tail).**
Use exactly the full complex pair dual (1132.2), with
$\operatorname{Tr}X=0$ and independent $s_0,w,w'\in\mathbb C$,
the weight $\mathcal A_p$ of (1132.1), and the four-coordinate gap
$\mathcal M$ of (1139.5). For a faithful retained qubit of radius
$11/20\le r\le13/20$, every orientation $0\le u\le1$ and coherence
phase, and positive $x,y$ normalized by $x+y=1$,
$$
 |\eta|=|\log(x/y)|\ge8
 \quad\Longrightarrow\quad
 \mathcal M\succeq\frac{241}{1200}B\succ\frac15B,\qquad
 B=\operatorname{diag}(b_+,xb_++yb_-,xb_-+yb_+,b_-).
 \tag{1141.1}
$$
Consequently, combining this theorem with Theorem 1139.1 gives
$$
 |\log(x/y)|\ge2
 \quad\Longrightarrow\quad
 q_{xy}(Z)\le x\operatorname{Tr}\mathcal A_pZZ^*
                    +y\operatorname{Tr}\mathcal A_pZ^*Z
 \quad(Z\in M_2(\mathbb C)),
 \tag{1141.2}
$$
with arbitrary common normalization of $x,y>0$.

**Proof.** By pair exchange take $\eta\ge8$. Retain all notation
of (1139.4)–(1139.5), and put $q=e^{-\eta}$. Exact logarithm
enclosures and monotonicity give
$$
 \frac65<\log\frac{31}{9}\le\Lambda\le\log\frac{33}{7}<\frac{25}{16},
 \quad\frac\Lambda r<3,\quad
 \alpha\le\frac{33}{40},\quad\beta\le\frac9{40},\quad
 \alpha\beta\le\frac{279}{1600}.
$$
The interval first-order Taylor enclosure from §1139.2, on the two
closed intervals $[11/20,3/5]$ and $[3/5,13/20]$, proves $b_->3/5$.
Explicitly, with $m=r/\Lambda$, it uses
$$
 \Lambda'=\frac2{1-r^2},\quad
 m'=\frac{\Lambda-r\Lambda'}{\Lambda^2},\quad
 b_-'=4\left[\frac{m'+1/2}{\Lambda}
             -\frac{(m-\beta)\Lambda'}{\Lambda^2}\right],
$$
and encloses $b_-(c)+[-h,h]b_-'([c-h,c+h])$ on each interval.
The replay below recomputes both lower endpoints with exact outward
arithmetic of denominator $2^{160}$. This certifies whole intervals.
For $\ell=\Lambda/(2r)>1$,
$$
 b_+-1=\frac{(\ell-1)(1-r\ell)}{r\ell^2}>0,
 \qquad b_+-b_-=\frac{4(1-2m)}\Lambda\ge0,
$$
since $r\ell=\Lambda/2<1$ and $m\le1/2$.
The positive Taylor sum $\sum_{k=0}^7 4^k/k!=16319/315>50$ gives
$q<1/2500$ and $x>2500/2501>99/100$. Thus
$B_{22}\ge99/100$ and $B_{33}\ge3/5$.

The outside block of $S$ has relative norm
$\alpha\beta(1/b_++1/b_-)\le93/200$. The integral representation
gives $n_+\le\alpha$, and (1133.2) gives
$n_-\le\beta\eta/(\eta-\Lambda)$. Its other relative entries obey
$$
 \frac{n_+}{B_{22}}\le\frac56,\qquad
 \frac{n_-}{B_{33}}\le
 \frac{(9/40)/(1-25/128)}{3/5}=\frac{48}{103}.
$$
Therefore $S\preceq(5/6)B$ on the entire four-coordinate space.

Write $p_0=f_+-n_+$, $q_0=f_--n_-$ and
$$
 A_0=\frac{\alpha^2}{b_+}+\frac{\beta^2}{b_-},\qquad
 C_0=\frac{|p_0|^2}{B_{22}}+\frac{|q_0|^2}{B_{33}}.
$$
The first two mean inequalities in (1133.3) hold whenever
$\eta>\Lambda$. Moreover,
$|f_+-\alpha|=|f_--\beta|=r e^{-\eta/2}/(1+e^{-\eta/2})$ and
$\eta e^{-\eta/2}\le8e^{-4}<4/25$. Hence
$$
 \eta|p_0|\le\frac{22289}{16000}<\frac75,\qquad
 \eta|q_0|\le\frac{6964}{12875}<\frac{11}{20},\qquad
 C_0<\frac{19673}{7920\eta^2}<\frac5{2\eta^2}.
$$
The exact formula (1133.2) and $\coth(\eta/2)\ge1$ give
$$
 \gamma=\frac{\Lambda[\eta r\coth(\eta/2)-\Lambda]}
                  {\eta^2-\Lambda^2}
 \ge\frac{\Lambda r}{\eta}
          \left(1-\frac{\Lambda}{\eta r}\right)
 \ge\frac{33}{80\eta}>0.
$$
Crucially, keep the full denominator $d=a^2+\gamma u(1-u)$:
$$
 \frac{R^*B^{-1}R}{d}
 =\frac{a^2A_0+u(1-u)C_0}{a^2+\gamma u(1-u)}
 \le\max\{A_0,C_0/\gamma\}
 \le\max\left\{\frac{153}{200},\frac{25}{33}\right\}
 =\frac{153}{200}.
$$
Here $A_0\le(33/40)^2+(5/3)(9/40)^2=153/200$ and
$C_0/\gamma\le200/(33\eta)\le25/33$.
This weighted-average estimate includes $u=0,1$, since $a>0$.
Cauchy–Schwarz yields $RR^*/d\preceq(153/200)B$.
Finally $h=\tanh(\eta/2)/\eta\le1/\eta$ and both remaining
slack terms in (1139.5) are positive semidefinite, so
$$
 \mathcal M\succeq
 \left[1-\frac4\eta\left(\frac56+\frac{153}{200}\right)\right]B
 \succeq\left(1-\frac{959}{1200}\right)B
 =\frac{241}{1200}B\succ\frac15B.
$$
For arbitrary complex $z$, the same real symmetric gap acts on its
real and imaginary parts separately. Exchanging $x,y$ and $Z,Z^*$
permutes the two cross coordinates and $F,G$. The phase unitary of
§1132.5 conjugates the exact gap and budget together. Homogeneity
restores the common eigenvalue scale. This proves (1141.1) and,
using the closed interval $2\le|\eta|\le8$ of Theorem 1139.1,
(1141.2). $\square$

**Corollary 1141.2 (Physical budgets when every pair is covered).**
Fix a finite faithful environmental density $\tau$ such that every
pair of eigenvalues satisfies $\tau_j=\tau_k$ or
$|\log(\tau_j/\tau_k)|\ge2$. For the same retained radius band,
every admissible physical tangent of Theorem 1128.1 obeys
$$
 \max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(r),\qquad
 \|M_{\rm phys}\|_1^2\le K(r)L_{\rm phys},\qquad
 K(r)=4\left(\frac{1+r}{2}+\frac r{\log((1+r)/(1-r))}\right).
 \tag{1141.3}
$$
Here $H=H^*$, $\operatorname{Tr}_EH=0$,
$\operatorname{Tr}_BH=D$, $S,D$ are Hermitian traceless, and $W$
is arbitrary complex traceless, with the original costs of (1132.21).
Pairs in the adjacent strip of Theorem 1132.1 or other previously
proved regions can also be included, provided every pair is covered.
A largest-ratio condition alone is insufficient.

**Proof.** The scalar budgets remain Theorem 1132.1. For one full
Hermitian contraction $T$, the unchanged exact assembly is
$$
 \begin{aligned}
 Q_{p,\tau}(T)
 &=\sum_j\tau_j q_p(T_{jj})
   -q_p\left(\sum_j\tau_jT_{jj}\right)
   +\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk})\\
 &\le\operatorname{Tr}[(\mathcal A_p\otimes\tau)T^2]
 \le\operatorname{Tr}\mathcal A_p=K(r).
 \end{aligned}
$$
Only the nonnegative centering term is dropped. The independent
$W_{jk}$ and $\overline{W_{kj}}$, trace-zero sources, gauge,
$L_{\rm phys}$ and $M_{\rm phys}$ are exactly those of §1139.3.
Trace duality proves (1141.3). For its finite paths retain
$C_\epsilon=\epsilon^2(S-D)/(1+\epsilon^2)$ and both original
marginal identities, including all environmental off-diagonal entries:
$$
 \operatorname{Tr}_E\rho_{\epsilon,t}=p,\qquad
 \operatorname{Tr}_E\sigma_{\epsilon,t}=Q_\epsilon,\qquad
 \operatorname{Tr}_B\rho_{\epsilon,t}
 =\operatorname{Tr}_B\sigma_{\epsilon,t}=\tau+t(D+C_\epsilon).
$$
For the actual ordinary return and loss in §1139.3, along
$\epsilon=t^4$ one has $\Delta=t^2L_{\rm phys}+o(t^2)$ and
$\rho-Y=tM_{\rm phys}+o(t)$. If $L_{\rm phys}>0$, the limiting
ratio is at most $K(r)$; if $L_{\rm phys}=0$, the inherited exact
characterization $H=p\otimes D$, $S=D$, $W=0$ gives product paths
with zero loss and residual. $\square$

### 1141.1. Replay, authorship and scope

The continuation author supplied the recovered exact proof
[`proof.txt`](../../../replay/petz-1141/proof.txt), SHA-256
`d2b309042a85c13556863194ce8f45aaeb8f00ba3a9ecdfd236783897c94b0d8`,
matching the original result entry in the author's checkpoint.
The immutable canonical XXI manuscript at the stated pin has SHA-256
`e67edebdef43031b91d5a82962b2f1394b65678a40096c8e9be528109bbc7813`.
The new proof sharpens the relative estimates of §1133 on this radius
band and closes the interval left between §§1139 and 1133. The scalar
budget, actual complex dual and two-marginal physical transport retain
their original sources and attribution in §§1132–1133 and 1139.
This is a `repo-derived` extension; exhaustive external novelty is not
asserted.

The unchanged author verifier
[`analytic_verify.py`](../../../replay/petz-1141/analytic_verify.py)
has SHA-256
`35068a2b52378587809f8829764e0d5d0e5120a97d393a90c3e67161a61c7c14`.
Its unchanged dependency
[`published_replay.py`](../../../replay/petz-1141/published_replay.py)
is extracted exactly from the published Python block in §1139.4,
SHA-256 `0a48b201cf9fe9f69b58b00cb8eb81912a514935dcf21d36fbe9232d04c2a1ad`.
From their directory run `python3 -B analytic_verify.py` with assertions
enabled. It uses only the Python standard library, checks its dependency
hash, recomputes the two closed radial enclosures and every displayed
rational constant, and writes `exact-certificate.json`. No sampling is
used in the proof. A separate publication audit independently recomputed
the radial enclosures with direct rational atanh-series intervals,
checked all relative constants and reviewed the full complex and
physical assembly.

These are ordinary proofs of a tangent pair region and its fixed-instance
physical Hessian and pointwise boundary-ratio consequence. The remaining
interval $0<|\eta|<2$ outside previously proved strips is unclaimed.
The unrestricted nonlinear $C(2)$ problem remains open. No Lean/kernel
acceptance, universal finite-loss estimate or uniformity over escaping
spectra, dimensions and tangent norms is asserted.

## 追加锚（本行以下为增补区）

## 1142. The all-ratio ordinary Petz tangent theorem

This append closes the balanced-to-intermediate ratio interval for the
original adaptive weight of §1132, on the retained-radius band used in
§§1139 and 1141. The full source, complex coordinates and physical
antecedents remain those of §§1128, 1132 and 1139. Earlier text and atom
bytes are preserved. The immutable analytic source is Continuation XXI
at `ed02d70776e2339770bc308f4013072d01cbc2f5`.

**Theorem 1142.1 (Quantitative near-balanced gap, including the endpoint).**
Let $11/20\le r\le13/20$, $\alpha=(1+r)/2$, $\beta=(1-r)/2$,
$\Lambda=\log(\alpha/\beta)$ and $m=r/\Lambda$. Use the original
four-coordinate gap $\mathcal M$ in (1139.4)–(1139.5), the weight
$\mathcal A_p$ in (1132.1), and the independent complex pair source in
(1132.2). Normalize $x+y=1$, put $\eta=\log(x/y)$,
$u=\cos^2(\omega/2)$ and $v=1-u$. For every orientation and coherence
phase,
$$
 |\eta|\le2\quad\Longrightarrow\quad
 \mathcal M\succeq\frac{\mu}{135}(v+\eta^2)I_4
 \succeq\frac{\sin^2(\omega/2)+\eta^2}{135000000}I_4,
 \qquad
 \mu=\frac{2247870315826351973585008782004473178094011}
 {1461501637330902918203684832716283019655932542976}
 >10^{-6}.
 \tag{1142.1}
$$
At $u=1$, $\eta=0$, the gap is exactly
$\operatorname{diag}(b_++2\alpha,0,0,b_--2\beta)$, with both outside
entries positive. Thus the two cross modes are exact zeros. Everywhere
else in this closed domain the gap is positive definite.

**Proof.** All scalar quantities $h,n_\pm,f_\pm,\gamma,a,d,b_\pm$
are exactly those of (1139.4); in particular
$a=\alpha u+\beta v$ and $d=a^2+\gamma uv$. First put
$$
 g_+=xb_++yb_--4hn_+,\qquad
 g_-=xb_-+yb_+-4hn_-.
$$
Their integral formulas give, on the whole closed interval $|\eta|\le2$,
$$
 g_\pm\ge\frac7{4320}\eta^2.
 \tag{1142.2}
$$
Indeed, for $0<t<1$, $f_t(q)=q^t(1-q)^{1-t}$ has
$-f_t''(q)\ge t(1-t)$. The Taylor remainder at $q=1/2$ gives
$$
 tx+(1-t)y-x^ty^{1-t}\ge\frac{t(1-t)}8(x-y)^2.
$$
Multiplying by $4\alpha^t\beta^{1-t}$ and integrating proves
$g_+\ge(7/480)(x-y)^2$, since $\beta\ge7/40$; interchanging the
radial weights proves the same for $g_-$. Also
$|x-y|=\tanh(|\eta|/2)\ge |\eta|\tanh(1)/2>|\eta|/3$ for
$0<|\eta|\le2$. Here $e^2>\sum_{j=0}^3 2^j/j!=19/3>5$ proves
$\tanh(1)>2/3$. At zero both sides of (1142.2) vanish.

The following deflation is an identity of the original matrix. With
$L_v=\operatorname{diag}(1,\sqrt v,\sqrt v,1)$, define
$$
 \begin{gathered}
 F'=(\alpha u,\alpha\sqrt u,\beta\sqrt u,\beta v)^T,\qquad
 G'=(\alpha u,\beta\sqrt u,\alpha\sqrt u,\beta v)^T,\\
 R'=(a\alpha,\sqrt u(f_+-n_+),\sqrt u(f_--n_-),a\beta)^T,\qquad
 \zeta=2\beta rv,\\
 T'_{00}=a(b_+-4h\alpha\beta)+\zeta,\quad
 T'_{33}=a(b_--4h\alpha\beta)+\zeta,\\
 T'_{03}=T'_{30}=4ah\alpha\beta,\qquad
 T'_{11}=T'_{22}=2\beta r,
 \end{gathered}
$$
with all other entries of $T'$ zero. Then
$$
 \begin{aligned}
 N&=T'+4xF'F'^T+4yG'G'^T-\frac{4ah}{d}R'R'^T,\\
 a\mathcal M&=L_vNL_v+a\operatorname{diag}(0,g_+,g_-,0).
 \end{aligned}
 \tag{1142.3}
$$
For $v>0$ this follows by direct substitution in (1139.5), using
$a\delta=2\beta rv$. Every expression in the first line extends
continuously to $v=0$ and $\eta=0$; the latter endpoint has
$x=h=1/2$, $n_+=n_-=m$. The second line therefore holds at the
endpoints too. Its denominator remains $a^2+\gamma uv$ throughout.

Since $h\le1/2$, the outside block of $T'$ dominates $aD_0$, where
$$
 D_0=\operatorname{diag}(b_+,b_-)
       -2\alpha\beta(1,-1)(1,-1)^T\succ0
$$
by (1139.6). Explicitly, for $g=1-2m$ and
$G=1-\sqrt{1-r^2}$, §1132 gives $0\le g\le G<r^2$ and
$$
 \det D_0=(1-g)\left[r^2-g-\frac{g^2(1-g)}{r^2}\right].
$$
The bracket decreases on $[0,G]$ and at $G$ equals
$G(1-G)^2/(2-G)>0$; conjugating the rank-one subtraction by
$\operatorname{diag}(b_+,b_-)^{-1/2}$ proves $D_0\succ0$.
The two cross entries of $T'$ are $2\beta r>0$. Thus
$C'=T'+4xF'F'^T+4yG'G'^T\succ0$ on the full closed domain.
The matrix $N$ is one positive rank-one subtraction from $C'$.
Congruence by $C'^{-1/2}$ shows that $\det N>0$ implies $N\succ0$.

It remains to certify this determinant uniformly. The portable exact
replay in §1142.1 recomputes
$$
 d\det N\ge\mu
 \quad\text{on }[11/20,13/20]\times[0,2]\times[0,1]
 \text{ in }(r,\eta,u).
 \tag{1142.4}
$$
It uses the exact determinant and special wedge expansion of §1139.4,
with cross diagonals $2\beta r$ and cross square factor $u$. The
unchanged universal integer-polynomial check allows an arbitrary cross
factor, so verifies this substitution. The denominator still uses
$uv$. The polynomial $d\det N$ has degree at most eight in $u$.
Outward 160-bit integer intervals enclose the logarithmic and
exponential series and monotone logarithmic means. The radial bounds
intersect the direct and first-order Taylor enclosures of §1139.2.
The only balanced-endpoint branch is the exact value stated above.
Coincident mean arguments, including $\eta=\Lambda$, use the same
valid mean enclosure. The proved $0\le\gamma\le1$ is retained.

The stored binary partition has 8,533 nodes and 4,267 closed boxes,
maximum depth 15. On each box all lower endpoints of the Bernstein
coefficients on its full $u$ interval are positive. No additional
de Casteljau subdivision is needed for these leaves. The verifier
recomputes every leaf, consumes the entire partition with an empty
final stack, and obtains exactly the rational minimum $\mu$ in
(1142.1). Thus (1142.4) certifies the full continuous closed box.

As $d\le(33/40)^2+1/4=1489/1600<1$, this implies
$\det N\ge\mu$. Moreover
$$
 \begin{gathered}
 \operatorname{Tr}T'\le2a+4\beta r(v+1)\le141/50,\\
 \|F'\|^2=\|G'\|^2
 =\alpha^2u^2+\beta^2v^2+(\alpha^2+\beta^2)u
 \le2(\alpha^2+\beta^2)\le117/80,\\
 \operatorname{Tr}N\le141/50+117/20=867/100<9.
 \end{gathered}
$$
The product of any three positive eigenvalues is at most
$(\operatorname{Tr}N/3)^3<27$, so $N\succeq(\mu/27)I_4$.
In (1142.3) divide by $a\le1$ and use (1142.2). The outside
coordinates dominate $\mu/27$ and each cross coordinate dominates
$(\mu/27)v+(7/4320)\eta^2$. Since $v+\eta^2\le5$ and
$\mu/135<7/4320$, these prove (1142.1) for $\eta\ge0$.

For any complex $z$, $z^*\mathcal Mz$ is the sum of the same real
quadratic form on $\operatorname{Re}z$ and $\operatorname{Im}z$.
Exchanging $x,y$ and replacing $Z$ by $Z^*$ permutes the cross
coordinates and $F,G$, covering negative $\eta$. The diagonal unitary
of §1132.5, with $W'=e^{-i\phi}W$, conjugates the exact gap and
preserves both original marginals, costs, loss and adaptive weight.
At $u=1$, $\eta=0$, direct substitution gives the displayed diagonal;
its outside block is positive by (1142.3). $\square$

**Theorem 1142.2 (Every environmental ratio and the physical tangent limit).**
For $11/20\le r\le13/20$, every $x,y>0$, every orientation and phase,
and every independently complex $Z\in M_2(\mathbb C)$,
$$
 q_{xy}(Z)\le x\operatorname{Tr}\mathcal A_pZZ^*
                 +y\operatorname{Tr}\mathcal A_pZ^*Z.
 \tag{1142.5}
$$
Fix any finite faithful environmental density $\tau$. There is no
spectral-ratio restriction on $\tau$. Every admissible physical tangent
of Theorem 1128.1, with its original source and both original marginal
constraints, satisfies
$$
 \max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(r),\qquad
 \|M_{\rm phys}\|_1^2\le K(r)L_{\rm phys},\qquad
 K(r)=4\left(\frac{1+r}{2}+\frac r{\log((1+r)/(1-r))}\right).
 \tag{1142.6}
$$
For the actual ordinary Petz return on the physical finite paths of
§1139.3, the pointwise limiting ratio is at most $K(r)$ when
$L_{\rm phys}>0$. The zero-cost case is the inherited exact product
path with zero loss and residual.

**Proof.** Theorem 1142.1 covers $|\eta|\le2$, Theorem 1139.1 covers
$2\le|\eta|\le8$, and Theorem 1141.1 covers $|\eta|\ge8$.
All endpoints are included. Homogeneity restores the arbitrary common
normalization of $x,y$. These results use the same four-coordinate gap
and the same $\mathcal A_p$, so give (1142.5) for every pair.
The scalar budget is still Theorem 1132.1. For one full Hermitian
contraction $T$ the original assembly reads
$$
 \begin{aligned}
 Q_{p,\tau}(T)
 &=\sum_j\tau_jq_p(T_{jj})
   -q_p\left(\sum_j\tau_jT_{jj}\right)
   +\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk})\\
 &\le\operatorname{Tr}[(\mathcal A_p\otimes\tau)T^2]
 \le\operatorname{Tr}\mathcal A_p=K(r).
 \end{aligned}
$$
Only the nonnegative scalar centering term is dropped. Trace duality
gives the second inequality in (1142.6). Here $H=H^*$,
$\operatorname{Tr}_EH=0$, $\operatorname{Tr}_BH=D$, $S,D$ are
Hermitian traceless, and $W$ is arbitrary complex traceless, with the
original costs in (1132.21). In each pair $\operatorname{Tr}X=0$ and
$s_0,w,w'$ remain independent complex coordinates; the independent
$W_{jk}$ and $\overline{W_{kj}}$ are retained.

For the finite paths keep exactly
$C_\epsilon=\epsilon^2(S-D)/(1+\epsilon^2)$ and
$$
 \operatorname{Tr}_E\rho_{\epsilon,t}=p,\qquad
 \operatorname{Tr}_E\sigma_{\epsilon,t}=Q_\epsilon,\qquad
 \operatorname{Tr}_B\rho_{\epsilon,t}
 =\operatorname{Tr}_B\sigma_{\epsilon,t}
 =\tau+t(D+C_\epsilon).
$$
These equalities include environmental off-diagonal entries and are
constraints on the original source and reference. For their actual
ordinary return $Y$ and entropy loss $\Delta$, along $\epsilon=t^4$,
$$
 \Delta=t^2L_{\rm phys}+o(t^2),\qquad
 \rho-Y=tM_{\rm phys}+o(t),\qquad
 \lim_{t\to0}\frac{\|\rho-Y\|_1^2}{\Delta}
 =\frac{\|M_{\rm phys}\|_1^2}{L_{\rm phys}}\le K(r)
 \quad(L_{\rm phys}>0).
$$
If $L_{\rm phys}=0$, the exact characterization is
$H=p\otimes D$, $S=D$, $W=0$, yielding zero loss and residual.
This is the fixed-instance physical Hessian and its pointwise boundary
ratio. $\square$

### 1142.1. Exact replay, authorship and scope

The continuation author supplied the exact deflation proof
[`proof.txt`](../../../replay/petz-1142/proof.txt), SHA-256
`e2d6636533974b3b3f1a25b13aae60f8d6b61b997f744a8aab9d89232af653a7`.
Its unchanged portable checker
[`deflated_verify.py`](../../../replay/petz-1142/deflated_verify.py),
[`exact_scalars.py`](../../../replay/petz-1142/exact_scalars.py),
[`published_replay.py`](../../../replay/petz-1142/published_replay.py),
and [`deflated-certificate.json`](../../../replay/petz-1142/deflated-certificate.json)
are accompanied by exact hashes in
[`provenance.json`](../../../replay/petz-1142/provenance.json).
The published primitive is unchanged from §1139.4, SHA-256
`0a48b201cf9fe9f69b58b00cb8eb81912a514935dcf21d36fbe9232d04c2a1ad`.
The local [`pinned-source.txt`](../../../replay/petz-1142/pinned-source.txt)
is the exact canonical manuscript at the stated immutable revision,
SHA-256 `e67edebdef43031b91d5a82962b2f1394b65678a40096c8e9be528109bbc7813`.
From the replay directory, with assertions enabled, run
`python3 -B deflated_verify.py --verify`. It uses only the Python
standard library. Running without arguments deterministically regenerates
the supplied certificate. Floating pilot searches are not proof inputs.

The new deflation and determinant estimate are a `repo-derived` extension.
The scalar budget, physical complex dual, phase transport and both
marginal constraints retain their original attribution in §§1128,
1132–1133 and 1139. The all-ratio join uses the published tail of §1141.
The publication writer independently replayed the exact author artifacts
and checked the quantitative eigenvalue estimate and physical assembly.
The sibling audit independently checked the exact symbolic deflation,
endpoint and constants, and replayed the full partition. Its completed
final verdict and verification receipt hashes are recorded in the
provenance bundle. No exhaustive external novelty claim is made.

These are ordinary mathematical proofs on the stated retained-radius
band. The formerly unclaimed near-balanced interval is now covered;
the unrestricted nonlinear $C(2)$ problem remains open. No uniform
finite-loss bound, uniformity over escaping spectra, dimensions or tangent
norms, or Lean/kernel acceptance is asserted.

## 追加锚（本行以下为增补区）

## 1143. Failure of uniform replacement by the collapsed physical Hessian

This append makes the quantifiers in the crossover of §1138 explicit on
the exact schedule $\epsilon=t^4$ of Theorem 1142.2. It preserves that
theorem's fixed-datum conclusion. The construction and scalar kernel are
inherited, not new: this is a `repo-derived` obstruction to a proposed
uniform bridge, accompanied by a genuinely finite countercheck.
Logarithms are natural and trace norms are unhalved.

**Theorem 1143.1 (Uniform-collapse obstruction at a common source radius).**
Use the exact physical chart and original marginal constraints of
§1139.3, with source retained radius $r=3/5$. Restrict the admissible
data further by requiring each of
$$
 \|(p\otimes\tau)^{-1/2}H(p\otimes\tau)^{-1/2}\|,\quad
 \|\tau^{-1/2}S\tau^{-1/2}\|,\quad
 \|\tau^{-1/2}D\tau^{-1/2}\|,\quad
 \|\tau^{-1/2}W\tau^{-1/2}\|
$$
to be at most one. Write $L=L_{\rm phys}>0$, $M=M_{\rm phys}$,
$\Delta=D(\rho\Vert\sigma)-D(p\Vert Q_\epsilon)$, and let $Y$ be
the actual ordinary Petz return, always with $\epsilon=t^4$.
There is no nonnegative function $\omega(t)\to0$ and common $t_0>0$
making either of the following hold for every such datum and every
$0<t<t_0$ for which the states are faithful:
$$
 \left|\frac{\Delta}{t^2L}-1\right|\le\omega(t),\tag{O1}
$$
$$
 \|\rho-Y-tM\|_1\le\omega(t)t\sqrt L.\tag{O2}
$$
Nor are there constants $c_0,t_0>0$ such that, for all these data and
all such $t$,
$$
 \Delta\ge c_0t^2L.\tag{O3}
$$
These failures already occur with a two-dimensional environment,
$H=S=D=0$, the same $p=\operatorname{diag}(4/5,1/5)$, and reference
relative Loewner radius exactly $t$. The datum may vary with $t$;
no assertion for a fixed datum is negated.

**Proof.** Put $a=4/5$, $b=1/5$, choose any complex $q$ with $|q|=1$,
and, for $m=8$ or $16$ and $0<t<1/16$, set
$$
 \begin{gathered}
 \epsilon=t^4,\quad \mu=(1+t^m)^{-1},\quad
 \nu=t^m(1+t^m)^{-1},\quad \tau=\operatorname{diag}(\mu,\nu),\\
 W=q\sqrt{\mu\nu}|L\rangle\langle H|,\qquad
 \rho=p\otimes\tau,\qquad
 \sigma=\frac1{1+\epsilon^2}
 \begin{pmatrix}\epsilon^2\tau&\epsilon tW^*\\
                 \epsilon tW&\tau\end{pmatrix},\qquad
 Q_\epsilon=\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2}.
 \end{gathered}\tag{1143.1}
$$
The displacement in the original chart is $t$; it has not been
absorbed into the unscaled tangent $W$. Here $C_\epsilon=0$,
$\operatorname{Tr}W=0$ and $\|\tau^{-1/2}W\tau^{-1/2}\|=1$.
The exact full original marginals are
$$
 \operatorname{Tr}_E\rho=p,\qquad
 \operatorname{Tr}_E\sigma=Q_\epsilon,\qquad
 \operatorname{Tr}_B\rho=\operatorname{Tr}_B\sigma=\tau.
 \tag{1143.2}
$$
In particular the common fixed radius $3/5$ is that of the source
retained marginal in both regimes. The reference retained marginal
is $Q_\epsilon$, with radius $(1-t^8)/(1+t^8)$, not $p$.
All finite states are faithful: the reference Schur complement,
after removing its positive scalar factor, is
$\tau-t^2W^*\tau^{-1}W=\operatorname{diag}(\mu(1-t^2),\nu)>0$.
For $Z=Q_\epsilon\otimes\tau$, the whitened increment has only
the two active entries $t\bar q,tq$, hence eigenvalues $t,-t,0,0$:
$$
 (1-t)Z\preceq\sigma\preceq(1+t)Z.\tag{1143.3}
$$
The source increment is zero. Thus all scaled relative tangent norms
shrink to zero. The complex coordinates $W_{LH}$ and
$\overline{W_{HL}}$ remain independent; no Hermiticity of $W$ is
imposed. Simultaneous conjugation by $I\otimes U$ transports (1143.2)
including every offdiagonal environmental entry.

For clarity, the exact computations inherited from (1138.5)–(1138.10)
are given here with the present displacement. Define
$$
 \begin{gathered}
 u=\epsilon^2\mu,\quad v=\nu,\quad k=\sqrt{v/u},\quad s=k^2,
 \quad A=a\mu,\quad B=b\nu,\quad d=b\epsilon^2/a,\quad
 c=\sqrt{1-t^2},\\
 C=\begin{pmatrix}u&t\sqrt{uv}\bar q\\t\sqrt{uv}q&v\end{pmatrix},
 \qquad \sqrt C=\frac{C+c\sqrt{uv}I}{\sqrt{u+v+2c\sqrt{uv}}}.
 \end{gathered}
$$
The root identity follows by squaring; its positive numerator selects
the positive square root. On the active rows $(0H,1L)$,
$Y=\sqrt C\operatorname{diag}(a/\epsilon^2,b)\sqrt C$;
the other rows return exactly $a\nu,b\mu$. Direct multiplication gives
$$
 \begin{gathered}
 (Y-\rho)_{\rm active}=\begin{pmatrix}-z&y\bar q\\yq&z\end{pmatrix},\\
 y=\frac{At k[1+ck+d(k^2+ck)]}{1+k^2+2ck},\qquad
 z=\frac{At^2k^2(1-d)}{1+k^2+2ck},\qquad
 e^2:=\|\rho-Y\|_1^2=4(y^2+z^2).
 \end{gathered}\tag{1143.4}
$$
Thus $\operatorname{Tr}Y=1$ and the residual has trace zero. The
returned marginals are $\operatorname{diag}(a-z,b+z)$ and
$\operatorname{diag}(\mu-z,\nu+z)$; they do not replace (1143.2).
Product logarithms cancel from the actual entropy loss, giving
$$
 \Delta=A(\log u-(\log C)_{11})
             +B(\log v-(\log C)_{22}).\tag{1143.5}
$$
Set $h_1(s)=s(s-1-\log s)/(s-1)^2$, $h_1(1)=1/2$, and
$h_2=1-h_1$. Both are positive. The resolvent identity in (1138.10)
has multiplicative factor
$[1-t^2uv/((u+x)(v+x))]^{-1}\in[1,(1-t^2)^{-1}]$.
Since $h_1(s)=\int_0^\infty s/[(1+x)^2(s+x)]\,dx$, it yields
$$
 t^2(Ah_1(s)+Bh_2(s))\le\Delta
 \le\frac{t^2(Ah_1(s)+Bh_2(s))}{1-t^2}.\tag{1143.6}
$$
The original unscaled physical tangent quantities (1128.3) are
$L=A$ and $M_{\rm active}=\left(\begin{smallmatrix}0&-A\bar q\\-Aq&0\end{smallmatrix}\right)$.
Consequently $\|M\|_1=2A$ and
$\|\rho-Y-tM\|_1^2=4[(tA-y)^2+z^2]$.

For $m=8$, $k=s=1$, $B/A=d=t^8/4$, and exactly
$$
 y=(A+B)t/2,\quad z=(A-B)(1-c)/2,\quad
 \Delta=-(A+B)\log(1-t^2)/2.
$$
Since $A\to a$, $B\to0$, this proves
$$
 \frac{\Delta}{t^2L}\to\frac12,\qquad
 \frac{\|\rho-Y-tM\|_1}{t\sqrt L}\to\sqrt a,\qquad
 \frac{e^2}{\Delta}\to2a=\frac85.\tag{1143.7}
$$
These limits disprove (O1) and (O2), including any proposed normalized
remainder $Ct$. For $m=16$, $s=t^8$, $k=t^4$,
$B/A=t^{16}/4$. As $h_1(s)\sim s\log(1/s)$, (1143.6) gives
$$
 \frac{\Delta}{t^2L}\sim8t^8\log(1/t)\to0,\qquad
 \frac{\|\rho-Y-tM\|_1}{t\sqrt L}\to2\sqrt a,\qquad
 \frac{e^2}{\Delta}\sim\frac{a}{2\log(1/t)}\to0.
 \tag{1143.8}
$$
Indeed (1143.4) gives $y/(At)\sim t^4$, $z/(At)=O(t^9)$.
For every proposed $c_0,t_0>0$, choose $t<\min(t_0,1/16)$
sufficiently small in this second family. Then $\Delta<c_0t^2L$,
which negates (O3). Faithfulness and (1143.2)–(1143.3) hold throughout.
$\square$

**Proposition 1143.2 (Actual finite factor-four countercheck).**
Every finite pair (1143.1), with either exponent and any phase, satisfies
$$
 e^2\le4w^2(1-e^{-\Delta/w})\le4w\Delta\le4\Delta,
 \qquad w=A+B\le1.\tag{1143.9}
$$
This is a finite bound on the actual loss and return.

**Proof.** On the active block factor the source and return as $XX^*$
and $VV^*$, where
$X=\operatorname{diag}(\sqrt A,\sqrt B)$ and
$V=\sqrt C\operatorname{diag}(\sqrt{A/u},\sqrt{B/v})$.
Both squared Hilbert–Schmidt norms are $w$. Diagonalize $C$ with
eigenvalues $\lambda_j$ and normalized eigenvectors $v_j$.
Choose row $i$ with weights $A/w,B/w$, then $j$ with conditional
weights $|(v_j)_i|^2$, and put $T=\sqrt{\lambda_j/C_{ii}}>0$.
The row spectral identities and (1143.5) give
$$
 \mathbb ET^2=1,\qquad
 \mathbb E\log T=-\Delta/(2w),\qquad
 \mathbb ET=\operatorname{Tr}(X^*V)/w\ge e^{-\Delta/(2w)}.
$$
The last inequality is scalar Jensen. Vectorize $X,V$ and normalize
by $\sqrt w$. The pure-state trace norm formula and partial-trace
contraction give $e^2\le4w^2[1-(\mathbb ET)^2]$.
The inactive blocks are identical, so contribute nothing to this full
trace norm. Finally $1-e^{-x}\le x$ proves (1143.9). $\square$

### 1143.1. The boundary that fails and the estimate that survives

If $\epsilon,\tau,W$ are held fixed and displacement is denoted $x$,
the finite-reference quadratic is
$L_\epsilon=Ah_1(\nu/(\epsilon^2\mu))+Bh_2(\nu/(\epsilon^2\mu))$.
The same resolvent proof gives, for every $0<x<1$,
$$
 1\le\frac{\Delta_{\epsilon,x}}{x^2L_\epsilon}
       \le(1-x^2)^{-1}.\tag{1143.10}
$$
Thus the actual finite-reference BKM remainder remains uniform here.
For fixed $\tau$, $\epsilon\to0$ gives $L_\epsilon\to A=L$;
on the simultaneous paths its ratio to $L$ tends instead to $1/2$
or zero. The broken step is the uniform replacement of $L_\epsilon$
by the collapsed quadratic, not the BKM identity or relative Loewner
comparison. This family has $L>0$, so is never the zero-cost product
exception in Theorem 1142.2. Its finite score is at most four, whereas
$K(3/5)=4(4/5+(3/5)/\log4)>4$. The obstruction neither refutes an
actual finite $K(r)$ inequality by other methods nor decides the
unrestricted nonlinear ordinary-Petz coefficient $C(2)$ (including
the conjectural value six).

### 1143.2. Attribution, exact replay and limits of the claim

The two-pole family, return, loss integrals and scale variable are
Theorem 1138.1 and §1138.2, at Theory revision
`0fda9b61434d7c9fd95b88c2aa70e87eb6427fdf`. The earlier scalar kernel
$F(s)=(\sqrt s-1)^2/(s-1-\log s)$ is Corollary 958.2 in Continuation
XIV; its ownership is unchanged. Theorem 1142.2 at the same revision
explicitly gives a pointwise physical limit. The present append records
the two prescribed schedules, full marginal and phase counterchecks,
the quantified failures (O1)–(O3), and the finite check (1143.9) using
the known positive scalar law and purification argument. It does not
claim a new external discovery or a new general finite recovery theorem.

The supplied research author's unchanged
[`proof.txt`](../../../replay/petz-1143/proof.txt),
[`replay.py`](../../../replay/petz-1143/replay.py),
[`replay.log`](../../../replay/petz-1143/replay.log),
[`replay.json`](../../../replay/petz-1143/replay.json) and
[`sources.json`](../../../replay/petz-1143/sources.json)
preserve the full proof and antecedent audit. The publication writer
independently checked the algebra, limits, quantifiers and amplitude
proof, reran the author checker and reproduced its log and rational
certificate byte for byte. An independently written
[`independent_check.py`](../../../replay/petz-1143/independent_check.py)
evaluates the actual two-eigenvalue matrix logarithm with outward
640-bit integer intervals and a 220-term logarithm series with an
explicit tail. It checks all eight losses against the resolvent bounds,
and separately checks the root sandwich, trace-zero residual,
determinant, purification bound and finite score below four.
Hashes and commands are in
[`provenance.json`](../../../replay/petz-1143/provenance.json).

In that directory run `python3 -B replay.py`, then
`python3 -B independent_check.py`, with assertions enabled. Only the
Python standard library is needed; no repository, package, network,
eigensolver or floating-point assertion enters either replay.
The rational parametrization $h=2^{-n}$,
$t=2h/(1+h^2)$, $\sqrt{1-t^2}=(1-h^2)/(1+h^2)$, for
$n=6,10,16,24$, makes every root sandwich exact. The author replay
also checks $q=(3+4i)/5$ and
$U=\left(\begin{smallmatrix}3/5&4i/5\\4i/5&3/5\end{smallmatrix}\right)$,
including nonzero imaginary entries of $U\tau U^*$. These eight
instances reproduce the phenomenon; the analytic proof establishes
the limits and quantified negations.

The source audit also distinguishes the earlier exact relative modulus
between two returns from a comparison against the true loss.
Carlen–Vershynina, *Recovery and the Data Processing Inequality for
quasi-entropies* (2018), [equation (1.6)](https://arxiv.org/html/1710.08080v3),
gives a quartic stability estimate with a modular-norm dependent
constant; their (2.4) is the logarithm resolvent formula. Frenkel,
*Integral formula for quantum relative entropy implies data processing
inequality*, Quantum 7, 1102 (2023),
[Theorem 6](https://arxiv.org/html/2208.12194v4), is an exact entropy
integral antecedent. Both public texts were checked again for this
append. No fresh full-text access to Petz's 1988 paper is claimed.
No exhaustive novelty claim, Lean/kernel acceptance or frozen coverage
is asserted; the mathematical claims remain available for formalization.

## 追加锚（本行以下为增补区）

## 1144. Uniform finite ordinary recovery on the entire retained off-diagonal slice

This append follows §1143 at Theory revision
`63a3e9fc7fc0e0445a585a5aa36f9329e873ff51`. It removes the
different-environment-label restriction of I Theorem 40.1 for a retained
qubit, keeping its explicit finite coefficient and fidelity estimate.
The environmental block may be any complex traceless matrix, including
nonnormal matrices with nonzero diagonal entries in a simple-spectrum
environmental eigenbasis. The added step is integrated cancellation from
the actual marginal, followed by a retained parity comparison. The
two-block root estimate and positive diagonal spectral law are inherited
from I §40; XIV Lemma 952.2 supplies the general product-source loss
cancellation antecedent. No existing manuscript bytes or claims change.

**Theorem 1144.1 (Exact finite bound for arbitrary traceless off-diagonal blocks).**
Let $E$ be any nonzero finite-dimensional complex Hilbert space,
$\tau>0$ an environmental density, $Q=\operatorname{diag}(q_0,q_1)>0$
a retained-qubit density, and $p\ge0$ any retained density, including
singular or coherent $p$. Let $V$ be any complex matrix on $E$ with
$\operatorname{Tr}V=0$ and
$\chi=\|\tau^{-1/2}V\tau^{-1/2}\|_{\rm op}<1$. In retained-first order set
$$
\begin{gathered}
\Sigma=Q\otimes\tau,\qquad
J=\begin{pmatrix}0&\sqrt{q_0q_1}V\\
                  \sqrt{q_0q_1}V^*&0\end{pmatrix},\qquad
\sigma=\Sigma+J,\qquad \rho=p\otimes\tau,\\
\mathcal R_\sigma(X)=\sqrt\sigma
 ((Q^{-1/2}XQ^{-1/2})\otimes I_E)\sqrt\sigma,\qquad
Y=\mathcal R_\sigma(p),\\
\Delta=D(\rho\Vert\sigma)-D(p\Vert Q),\qquad
e=\|\rho-Y\|_1,\qquad
\gamma=(1+\chi)\exp\!\left(-\frac{\Delta}{2(1-\chi)}\right)-\chi.
\end{gathered}\tag{1144.1}
$$
Here logarithms are natural, the trace norm is full and unhalved, and
$F(\rho,Y)=\|\sqrt\rho\sqrt Y\|_1$ is root fidelity. Both original
environmental marginals are exactly $\tau$, and the actual retained
marginals are $p,Q$. The reference is faithful, the displayed ordinary
Petz map is CPTP on the full retained algebra, and
$$
\begin{gathered}
F(\rho,Y)\ge\max(0,\gamma),\qquad
e^2\le4[1-\max(0,\gamma)^2],\\
e^2\le\frac{4(1+\chi)}{1-\chi}\Delta.
\end{gathered}\tag{1144.2}
$$
Thus $\chi\le1/5$ gives $e^2\le6\Delta$, strictly at positive loss;
zero loss gives exact recovery. All constants are uniform in dimension,
spectra and $p$, with no spectral floor. A certified upper bound for
$\chi$ below one may replace it throughout. The ordinary map tensorizes:
for every positive integer $n$,
$$
\frac12\|\rho^{\otimes n}-Y^{\otimes n}\|_1
\le\sqrt{1-\max(0,\gamma)^{2n}}.\tag{1144.3}
$$
No marginal of the returned state $Y$ is prescribed or replaced.

**Proof.** The whitened perturbation has norm $\chi$, so
$(1-\chi)\Sigma\preceq\sigma\preceq(1+\chi)\Sigma$.
The retained off-diagonal form and $\operatorname{Tr}V=0$ give both
marginal identities and trace one. For an environmental orthonormal
basis the Kraus operators are
$L_j=\sqrt\sigma(Q^{-1/2}\otimes|j\rangle)$, with
$\sum_jL_j^*L_j=Q^{-1/2}(\operatorname{Tr}_E\sigma)Q^{-1/2}=I$.
Thus the map is CPTP and $\mathcal R_\sigma(Q)=\sigma$.

Product logarithms, restricted to the support of $p$ if necessary, give
$\Delta=\operatorname{Tr}\rho(\log\Sigma-\log\sigma)$ exactly.
Let $\mathcal B_U$ be the Fréchet derivative of logarithm at $U>0$.
In an eigenbasis of $\tau$, the divided difference at
$q_a\tau_j,q_b\tau_j$ is $\tau_j^{-1}$ times that at $q_a,q_b$,
including coincident eigenvalues by continuity. Hence
$$
\mathcal B_\Sigma(\rho)=\mathcal B_Q(p)\otimes I_E,\qquad
\operatorname{Tr}\rho\mathcal B_\Sigma(J)
=\operatorname{Tr}(\mathcal B_Q(p)\otimes I_E)J=0.
\tag{1144.4}
$$
The second equality uses self-adjointness of the derivative in the
trace inner product and the actual identity $\operatorname{Tr}_EJ=0$.
Its resolvent integrand generally does not vanish pointwise.
For $G=(\Sigma+sI)^{-1}$ and $G_1=(\sigma+sI)^{-1}$,
$$
G_1-G=-GJG+GJG_1JG,\qquad
\Delta=\int_0^\infty\operatorname{Tr}\rho C(s)\,ds,
\quad C(s)=GJG_1JG\succeq0.\tag{1144.5}
$$
The two terms are integrable: they are $O(s^{-2})$ and $O(s^{-3})$
at infinity and finite near zero. Equation (1144.4) cancels the first
integral without taking a reference limit.

Put $Z=\operatorname{diag}(I_E,-I_E)$,
$X=G^{1/2}JG^{1/2}$, $U=G^{1/2}JG$ and $T=(I-X^2)^{-1}$.
The operator $G^{1/2}\Sigma^{1/2}$ is a contraction, so $\|X\|\le\chi$.
Since $G$ commutes with $Z$ and $J$ anticommutes with it,
$$
\begin{gathered}
C=U^*(I+X)^{-1}U=C_{\rm even}+C_{\rm odd},\\
C_{\rm even}=U^*TU,\qquad C_{\rm odd}=-U^*XTU,\qquad
-\chi C_{\rm even}\preceq C_{\rm odd}\preceq\chi C_{\rm even}.
\end{gathered}\tag{1144.6}
$$
Here $C_{\rm even}$ is retained-block diagonal and $C_{\rm odd}$ is
off-diagonal. Let $p_d=\operatorname{diag}(p_{00},p_{11})$,
$\rho_d=p_d\otimes\tau$ and
$\Delta_d=\operatorname{Tr}\rho_d(\log\Sigma-\log\sigma)$.
The same integrated cancellation applies to $p_d$. Parity and positivity
of $\rho$ therefore give
$$
\Delta_d=\int\operatorname{Tr}\rho_d C_{\rm even}
         =\int\operatorname{Tr}\rho C_{\rm even}\ge0,\qquad
(1-\chi)\Delta_d\le\Delta\le(1+\chi)\Delta_d.
\tag{1144.7}
$$
This traces a Loewner comparison against the full positive $\rho$;
it does not discard its coherence in the original loss.

For completeness retain the exact block-root argument of I §40. Write
$$
A=\sqrt\Sigma=\operatorname{diag}(A_0,A_1),\quad
A_i=\sqrt{q_i}\sqrt\tau,\quad
B=\sqrt\sigma=\begin{pmatrix}B_0&S\\S^*&B_1\end{pmatrix},\quad
E_i=A_i-B_i.
$$
From $B^2=\sigma$,
$B_0^2+SS^*=A_0^2$ and $B_1^2+S^*S=A_1^2$, hence
$0\preceq B_i\preceq A_i$. Put $c=\sqrt{1-\chi^2}$ and $\delta=1-c$.
The Schur complement with whitened off-diagonal block
$\tau^{-1/2}V\tau^{-1/2}$ proves
$\sigma\succeq c^2\operatorname{diag}(A_0^2,0)$ and its exchanged
version. Square-root monotonicity and compression give $B_i\succeq cA_i$.
With $s_0=\|S\|_2^2$, $e_i=\|E_i\|_2^2$ and $d_i=e_i+s_0$,
$$
0\preceq E_i\preceq\delta A_i,\qquad
d_i=2\operatorname{Tr}A_iE_i,\qquad e_i\le\delta d_i/2.
\tag{1144.8}
$$
The trace identity follows from the squared block identities. The last
inequality is $\operatorname{Tr}E_i^2\le\delta\operatorname{Tr}E_iA_i$;
no commutation of $E_i,A_i$ is assumed.

For $T_0=(B-A)^2$ the diagonal block traces are $d_i$ and
$(T_0)_{01}=-E_0S-SE_1$. Schatten Cauchy–Schwarz gives
$$
\|(T_0)_{01}\|_1\le\sqrt{s_0}(\sqrt{e_0}+\sqrt{e_1})
\le\chi\sqrt{d_0d_1}.\tag{1144.9}
$$
If $d_0d_1>0$, put $e_i/d_i=\sin^2\theta_i$ with
$0\le\theta_i\le\arcsin\sqrt{\delta/2}$. Dividing the first bound
by $\sqrt{d_0d_1}$ gives $\sin(\theta_0+\theta_1)$, at most
$\sqrt{\delta(2-\delta)}=\chi$ because the angle sum is at most
$\pi/2$. If a $d_i$ vanishes, then $S=0$ and the assertion follows.

Set $K=(Q^{-1/2}pQ^{-1/2})\otimes I_E$,
$k_i=p_{ii}/q_i$, and $K_d=\operatorname{diag}(k_0I_E,k_1I_E)$.
Positivity of $p$ bounds the scalar off-diagonal coefficient of $K$
by $\sqrt{k_0k_1}$. Equation (1144.9) and scalar AM–GM imply
$$
\begin{gathered}
h=\operatorname{Tr}KT_0=\|(B-A)\sqrt K\|_2^2,\qquad
h_d=\operatorname{Tr}K_dT_0=k_0d_0+k_1d_1,\\
|h-h_d|\le2\chi\sqrt{k_0d_0k_1d_1}\le\chi h_d.
\end{gathered}\tag{1144.10}
$$
This includes zero $k_i$ and singular $p$.

Choose product eigenvectors $u_i$ of $\Sigma$ with eigenvalues $a_i>0$
and eigenvectors $v_j$ of $\sigma$ with eigenvalues $\lambda_j>0$.
Write $r_i=(\rho_d)_{ii}$. The weights
$w_{ij}=r_i|\langle u_i,v_j\rangle|^2$ form a probability law and,
for $y_{ij}=\lambda_j/a_i$, satisfy
$$
\mathbb Ey=\operatorname{Tr}K_d\sigma=1,\qquad
\mathbb E\log y=-\Delta_d,\qquad
h_d=2(1-\mathbb E\sqrt y).
$$
Thus $-\log y\ge2(1-\sqrt y)$ and exponential Jensen yield
$$
h_d\le\Delta_d,\qquad
h_d\le2(1-e^{-\Delta_d/2}).\tag{1144.11}
$$
These are the actual joint spectral ratios, with no collapsed surrogate.

The amplitudes $F_0=A\sqrt K$, $F_1=B\sqrt K$ have squared
Hilbert–Schmidt norms one and row states $\rho,Y$. Their real overlap
is $\operatorname{Re}\operatorname{Tr}F_0^*F_1=1-h/2$.
Vectorization gives unit purifications; pure-state trace distance and
partial-trace contraction give $e^2\le4h$ and
$F(\rho,Y)\ge\max(0,1-h/2)$. Equations (1144.7), (1144.10) and
(1144.11) give
$$
h\le\frac{1+\chi}{1-\chi}\Delta,\qquad
h\le2(1+\chi)\left(1-e^{-\Delta/[2(1-\chi)]}\right).
\tag{1144.12}
$$
They prove (1144.2), including the nonlinear trace bound by the same
purification overlap. At positive loss, $1-e^{-x}<x$ makes the linear
comparison strict. At zero loss $h=e=0$. Tensor the purifications and
the explicit ordinary Petz map to obtain (1144.3). $\square$

**Corollary 1144.2 (Moving ratios in the physical chart).**
In the physical chart (1128.1), restrict to $H=S=D=0$ and write
$$
\sigma_{\epsilon,t}=\frac1{1+\epsilon^2}
\begin{pmatrix}\epsilon^2\tau&\epsilon tW^*\\
                \epsilon tW&\tau\end{pmatrix},\qquad
\rho=p\otimes\tau,\qquad
\chi=|t|\|\tau^{-1/2}W\tau^{-1/2}\|<1,
\tag{1144.13}
$$
where $\epsilon>0$, $t$ is real and $\operatorname{Tr}W=0$. For $\chi\le1/5$ the
actual finite error satisfies $e^2\le6\Delta$, strictly at positive
loss. For any sequence on this slice with $\chi\to0$ and positive loss,
even with changing dimensions, sources and spectra,
$\limsup e^2/\Delta\le4$.

**Proof.** Apply Theorem 1144.1 with
$Q=\operatorname{diag}(\epsilon^2,1)/(1+\epsilon^2)$ and $V=tW^*$.
All conclusions follow at each finite tuple. In particular,
no uniform replacement of the collapsed Hessian of §1143 is needed.
For the exact replay, take real $0<t\le2/5$, $0<v<1$, and
$$
\begin{gathered}
p=\begin{pmatrix}1/2&(9+12i)/50\\(9-12i)/50&1/2\end{pmatrix},\quad
\tau_v=\frac{\operatorname{diag}(1,v^2)}{1+v^2},\quad
W_v=\frac1{4(1+v^2)}\begin{pmatrix}v^2&v\\iv&-v^2\end{pmatrix},\\
\epsilon=t^4,\qquad v=t^2,\ t^4,\ \text{or }t^8.
\end{gathered}\tag{1144.14}
$$
The source has eigenvalues $4/5,1/5$ and retained radius $3/5$.
The whitened environmental block is
$\frac14\left(\begin{smallmatrix}v^2&1\\i&-1\end{smallmatrix}\right)$,
whose norm is at most $1/2$ by splitting diagonal and off-diagonal
parts. Thus $\chi\le t/2\le1/5$. The traceless $W_v$ is nonnormal,
does not commute with $\tau_v$, and has nonzero environmental diagonal
entries. Since $\tau_v$ has simple spectrum, an environmental eigenbasis
change cannot remove those entries. This family is outside I 40.1's
entry restriction and XIX 1100.1's environmental commutation hypothesis.
The actual ratio $(\tau_v)_{11}/[\epsilon^2(\tau_v)_{00}]$ is respectively
$t^{-4},1,t^8$. Both original environmental marginals remain exactly
$\tau_v$. Simultaneous conjugation by $I\otimes U$ for any environmental
unitary preserves the claims, including for nondiagonal representations
of that full marginal. $\square$

### 1144.1. Provenance, replay and remaining scope

The research author's unchanged [proof](../../../replay/petz-1144/proof.txt),
[exact/ball replay](../../../replay/petz-1144/replay.py) and
[output](../../../replay/petz-1144/replay-output.txt) preserve the original
derivation and scoped source audit at the stated pin. The author exited
before the single publication writer began. The writer independently
audited uniformity, integrated rather than pointwise cancellation, both
actual marginals, parity, noncommuting block-root inequalities, singular
sources and the purification argument. The supplied replay output was
reproduced byte for byte. The independently written
[fidelity audit](../../../replay/petz-1144/independent_check.py) uses
verified Rump left/right diagonalization at 1024 bits, rather than the
author's 768-bit polynomial spectral projectors. It encloses
$F(\rho,Y)=\operatorname{Tr}\sqrt{\sqrt\rho Y\sqrt\rho}$ for the actual
two states, checks $F>\gamma$ and the trace bound against that fidelity,
and checks the root estimates, entropy difference and exact rational
resolvent/parity identities. The 12 cases use
$t=2/5,1/8,1/32,1/128$ in all three ratio regimes. They are arithmetic
replays; the all-parameter proof is Theorem 1144.1.

In the [bundle](../../../replay/petz-1144/provenance.json), run
`python3 -B replay.py` and `python3 -B independent_check.py` with
assertions enabled. Dependencies are Python 3, SymPy 1.14.0 and
python-flint 0.6.0; only verified eigensolvers and outward Arb/Acb balls
enter numerical assertions. The replay covers faithful sample sources;
the analytic proof includes singular $p$.

This result is repo-derived from I §40 and XIV §952; the positive
spectral law and purification estimate retain their earlier attribution.
The author's fresh literature check distinguishes Carlen–Vershynina,
[*Recovery and the Data Processing Inequality for quasi-entropies*,
(1.6)](https://arxiv.org/html/1710.08080v3), a quartic estimate with a
modular-norm dependent constant, and Wilde,
[*Recoverability in quantum information theory*, Theorem 4,
(3.18)–(3.20)](https://arxiv.org/html/1505.04661v5), which takes an
infimum over rotated Petz maps. The present statement fixes rotation
zero and computes the ordinary square-root sandwich. The publication
writer checked the repository antecedents; no additional fresh
full-text literature access or external priority is claimed here.

Arbitrary correlated sources $H$, diagonal conditional shifts $S,D$,
the full finite adaptive $K(r)$ comparison and unrestricted $C(2)=6$
remain open in this discussion. A score above six within this
product-source off-diagonal slice must have relative radius greater
than $1/5$. No Lean/kernel acceptance or frozen coverage is asserted.

## 追加锚（本行以下为增补区）

## 1145. Finite six for every controlled retained-qubit reference

This append is compared with Theory revision
`63a3e9fc7fc0e0445a585a5aa36f9329e873ff51`. Throughout, logarithms
are natural and trace norms are full, without a factor of one half.
The reference is controlled in one fixed retained basis:
$\sigma=\operatorname{diag}(q_0\tau_0,q_1\tau_1)$, where the $\tau_a$
are environmental densities on an arbitrary finite-dimensional space.
They need not commute; the source need not have any classical flags.
For $q_0,q_1>0$, its actual ordinary Petz map for partial trace is
$\mathcal R_\tau(X)_{ab}=X_{ab}\sqrt{\tau_a}\sqrt{\tau_b}$.
Kraus operators $L_j|a\rangle=|a\rangle\sqrt{\tau_a}|j\rangle$
give this formula and $\sum_jL_j^*L_j=I$, so the map is CPTP.

III §227 already separates diagonal cost from coherence loss, and
XVII §1033 already gives the diagonal-flag Petz experiment and violations
of the ordinary exponential fidelity bound. XV §980 treats all product
sources against much broader references; XVII §1039 treats retained-classical
sources. XX §1125 instead requires a product after environment pinching.
The present result allows every complex coherent correlated source but
requires a controlled reference. In particular, when the retained
reference is scalar, commutation with $Q\otimes I$ does not imply this
controlled hypothesis. No unrestricted $C(2)$ or sharpness of six is claimed.

**Lemma 1145.1 (Global logarithmic-mean certificate).**
Put $f(u)=\sinh(u)/u$, continued at zero, and, for real $u,h$, put
$A=f(u)$, $B=f'(u)$, $C=\cosh u$, $S=\sinh u$, $t=u+h$,
$F=f(t)$, $T=A\cosh h+B\sinh h$ and
$J=C\cosh h+(2/3)S\sinh h$. Then
$$
T\ge F,\qquad J\ge F,\qquad (T-F)(J-F)\ge(F-A)^2. \tag{1145.1}
$$

**Proof.** The formula $f(u)=\frac12\int_{-1}^1e^{ux}\,dx$
and the endpoint chord
$e^{hx}\le\cosh h+x\sinh h$ give $T\ge F$, strictly if $h\ne0$.
Write $E=(T-F)(J-F)-(F-A)^2$, $D=tE$, and set
$$
\begin{gathered}
K_s=(2AS/3+BC)/2,\quad K_c=(AC+2BS/3)/2,\\
E_1(v)=v\sinh(2v)-\cosh(2v)+1,\quad
E_2(v)=\cosh v-1-(\cosh(2v)-1)/4,\\
O_1(v)=v\cosh(2v)-3\sinh(2v)/2+2v,\quad
O_2(v)=\sinh v-\sinh(2v)/8-3v/4.
\end{gathered}
$$
The exact identity is
$$
D=K_sE_1(h)+2AS E_2(h)+K_cO_1(h)+2AC O_2(h). \tag{1145.2}
$$
Indeed cancelling $F^2$ gives
$D=(u+h)TJ-\sinh(u+h)(T+J-2A)-(u+h)A^2$.
Substitute $C=A+uB$, $S=uA$ and the addition formulas; its
$h\cosh(2h)$ and $h\sinh(2h)$ coefficients are $K_c,K_s$.
The remaining coefficients give exactly (1145.2). Equivalently the
remaining linear, $\cosh(2h)$ and $\sinh(2h)$ coefficients are fixed
by contact through order three. With $k=f'(u)/u$ continued at zero,
$f-f''=2k$, $f+uf'=C$ and $S=3uk+u^2k'$ give
$T-F=kh^2+(k'/3)h^3+O(h^4)$ and
$J-F=uB+(2S/3-B)h+O(h^2)$; both the quadratic and cubic
coefficients of $E$ vanish. All formulas extend through $u=0$.

Simultaneous sign reversal permits $u\ge0$. First let $h\ge0$.
The inequality $B/A\ge\tanh(u)/3$ reduces to
$3\sinh(2u)\le2u(\cosh(2u)+2)$.
Its linear and cubic coefficients agree, and the coefficient of
$u^{2j+1}$ on the right minus left is
$2^{2j+1}(2j-2)/(2j+1)!\ge0$ for $j\ge1$.
Thus $K_s\ge AS/2$ and $K_c\ge AC/2$.
For even $m\ge4$ and odd $m\ge5$, respectively, the derivatives
of the right side of (1145.2) at zero are
$$
\begin{aligned}
&2^{m-1}(m-2)K_s-2(2^{m-2}-1)AS\ge0,\\
&2^{m-1}(m-3)K_c-2(2^{m-3}-1)AC\ge0.
\end{aligned}
$$
After inserting the half-product bounds the remaining factors are
$2^{m-2}(m-4)+2$ and $2^{m-2}(m-4)+2$, respectively.
Earlier derivatives vanish. The entire power series proves $D\ge0$.

Next let $h=-v$, $0<v\le u$, and keep $v$ fixed. For $u>0$ set
$R=\coth u-1/u$ and $\lambda=\tanh u$; both belong to $(0,1)$.
Dividing (1145.2) by $AC$ gives
$$
\frac{D}{AC}=\frac{2\lambda/3+R}{2}E_1(v)
-\frac{1+2R\lambda/3}{2}O_1(v)+2\lambda E_2(v)-2O_2(v). \tag{1145.3}
$$
This equals zero at $u=v$. The positive power series of $E_1$ gives,
with $X=O_1(v)/E_1(v)$ and $Z=(\cosh v-1)^2/E_1(v)$,
$$
0\le X\le\min(1,2v/5),\qquad 0\le Z\le3/8. \tag{1145.4}
$$
For $X\le2v/5$, the ratio of the $(2j+1)$-coefficient of $O_1$
to the $2j$-coefficient of $E_1$ is $2/(2j+1)\le2/5$, $j\ge2$.
For $X\le1$, $(E_1-O_1)''=e^{2v}-(1+4v)e^{-2v}\ge0$,
and its value and derivative vanish at zero. For $Z$, the relevant
coefficients are $(2^{2j-1}-2)/(2j)!$ and
$(j-1)2^{2j}/(2j)!$; their ratio is $3/8$ at $j=2$ and at most
$1/4$ thereafter. Also $E_2(v)=-(\cosh v-1)^2/2$.

An all-degree bound, with limiting values at zero, is
$$
\frac{R'}{\lambda'}=\cosh^2u\left(u^{-2}-\sinh^{-2}u\right)
\ge P(u):=\frac13+\frac{4u^2}{15}+\frac{u^4}{25}. \tag{1145.5}
$$
After multiplication by $u^2\sinh^2u$, the difference is
$$
\frac{\cosh(4u)-1}{8}-\frac23u^2\cosh(2u)-\frac{u^2}{3}
-\frac{2u^4}{15}(\cosh(2u)-1)-\frac{u^6}{50}(\cosh(2u)-1).
$$
Coefficients through degree six vanish. For even $m\ge8$ multiply
the coefficient by $m!/2^{m-6}$; it becomes
$2^{m+3}-(32/3)(m)_2-(8/15)(m)_4-(1/50)(m)_6$.
At $m=8,10,12$ this is $2272/15,1520,58592/5>0$.
For $m\ge12$ every falling factorial increases, on replacing $m$
by $m+2$, by a factor at most
$(m+2)(m+1)/[(m-4)(m-5)]\le13/4<4$;
the leading power increases by four. This proves (1145.5) by induction.

The derivative of (1145.3), divided by $\lambda'E_1(v)/2$, is
$$
\frac{R'}{\lambda'}(1-2\lambda X/3)+(2/3)(1-RX)-2Z.
$$
By (1145.4)--(1145.5) it is at least
$P(u)(1-2X/3)+(2/3)(1-X)-3/4$.
For $u\ge5/2$ this is at least $P(5/2)/3-3/4>0$,
since $P(5/2)=57/16$. On $[0,5/2]$ use $X\le2u/5$.
The resulting polynomial
$P(u)(1-4u/15)-1/12-4u/15$ has degree-five Bernstein
coefficients, on that interval,
$1/4,13/180,11/180,19/180,293/720,7/16$, all positive.
Here the Bernstein basis is
$\binom5j(2u/5)^j(1-2u/5)^{5-j}$; substitution verifies the
displayed coefficients. Thus $D\ge0$ for $u>v$ and $E\ge0$
for $t>0$, with $t=0$ by continuity.

Finally, as functions of $t$, the coefficients of $\sinh t$ in
$T,J$ are $AC(R-\tanh u)\le0$ and $-SC/3\le0$.
The first sign follows from $\sinh u\cosh u\ge u$.
Changing nonnegative $t$ to $-t$ therefore increases both $T,J$
and fixes $F$. For the proved nonnegative-$t$ case, $J-F\ge0$
follows from $E\ge0$ when $h\ne0$, since $T-F>0$.
At $h=0$, $J-F=C-A\ge0$ directly. Both nonnegative factors
can only increase on this flip. This proves all real branches and
all three assertions of (1145.1). $\square$

**Lemma 1145.2 (Exact entropy reduction at every power).**
Let $\rho=\left(\begin{smallmatrix}A&C\\C^*&D\end{smallmatrix}\right)$
be a state, initially with $A,D>0$, and let
$p=\operatorname{Tr}A>0$, $r=\operatorname{Tr}D>0$, $p+r=1$,
$c=\operatorname{Tr}C$, $P=\operatorname{Tr}_E\rho$.
Put $\ell=\operatorname{LM}(p,r)$, where
$\operatorname{LM}(x,y)=\int_0^1x^ty^{1-t}dt$, and define on
Hilbert--Schmidt space, with inner product conjugate-linear first,
$$
\begin{gathered}
\mathcal M(X)=\int_0^1 A^tXD^{1-t}dt,\qquad
Q_p(C)=\langle C,\mathcal M^{-1}C\rangle-|c|^2/\ell,\\
g=H(P)-H(\rho)+pH(A/p)+rH(D/r),\\
I_n(x,y)=\int_0^\infty(x+s)^{-n}(y+s)^{-n}ds.
\end{gathered}
$$
Then
$$
g\ge Q_p(C)+\sum_{n\ge2}\frac{I_n(p,r)}n
\left(\|C\|_1^{2n}-|c|^{2n}\right)\ge Q_p(C). \tag{1145.6}
$$

**Proof.** Write $\widehat\rho=A\oplus D$ and
$\widehat P=\operatorname{diag}(p,r)$. Determinant integration
at equal trace, followed by $-\log(1-x)=\sum_{n\ge1}x^n/n$, gives
$$
H(\widehat\rho)-H(\rho)=\sum_{n\ge1}\frac{F_n}{n},\quad
F_n=\int_0^\infty\operatorname{Tr}
\left[((A+s)^{-1}C(D+s)^{-1}C^*)^n\right]ds.
$$
For justification, $\int_0^\infty[\log\det(\widehat\rho+s)
-\log\det(\rho+s)]ds=\operatorname{Tr}\rho\log\rho
-\operatorname{Tr}\widehat\rho\log\widehat\rho$ by integrating
each scalar logarithm and using equality of traces and dimensions.
The block determinant ratio is $\det(I-K_sK_s^*)$, where
$K_s=(A+s)^{-1/2}C(D+s)^{-1/2}$; for $s>0$ its squared
singular values are less than one by block positivity. All expansion
terms are nonnegative, so monotone convergence applies. The same
calculation for $P$ gives coefficients $|c|^{2n}I_n(p,r)$.
These entropy series are finite even for a singular source.

We prove $F_n\ge\|C\|_1^{2n}I_n(p,r)$ without a commutation
assumption. A polar rotation of $A$ and the left carrier of $C$
preserves $F_n,p,r,\|C\|_1$; only in this estimate take $C=K>0$.
Set $X=K^{-1/2}(A+s)K^{-1/2}$ and
$Z=K^{-1/2}(D+s)K^{-1/2}$. The integrand is
$\operatorname{Tr}(X^{-1}Z^{-1})^n$. For arbitrary $X,Z>0$,
$$
\operatorname{Tr}(X^{-1}Z^{-1})^n\ge\sum_i(X_{ii}Z_{ii})^{-n}. \tag{1145.7}
$$
Here is a minmax proof of the indexed step. If
$W=\left(\begin{smallmatrix}E&B\\B^*&F\end{smallmatrix}\right)\succeq0$,
choose the paired left/right singular vectors of the largest $j$
singular values of $B$. On their equal-sum $j$-dimensional span,
write a unit vector as $(u,v)/\sqrt2$, with $u,v$ unit and
$\operatorname{Re}u^*Bv\ge s_j(B)$. Positivity at $(u,-v)$
gives $u^*Eu+v^*Fv\ge2\operatorname{Re}u^*Bv$.
Thus the Rayleigh quotient at $(u,v)/\sqrt2$ is at least $2s_j(B)$;
minmax gives $\lambda_j(W)\ge2s_j(B)$.
Now balance $X'=RXR$, $Z'=R^{-1}ZR^{-1}$ with positive
diagonal $R_{ii}^4=Z_{ii}/X_{ii}$. The product $X'Z'=RXZR^{-1}$
has unchanged eigenvalues. Apply the indexed step to
$W=\left(\begin{smallmatrix}\sqrt{X'}\\\sqrt{Z'}\end{smallmatrix}\right)
 (\sqrt{X'},\sqrt{Z'})$, whose nonzero eigenvalues are those
of $X'+Z'$ and whose off-diagonal block is $\sqrt{X'}\sqrt{Z'}$.
Its squared singular values are the eigenvalues of $X'Z'$.
Taking inverse powers and summing yields
$\operatorname{Tr}(X^{-1}Z^{-1})^n\ge2^{2n}\operatorname{Tr}(X'+Z')^{-2n}$.
Spectral Jensen for $x^{-2n}$ on each diagonal entry and
$(X'+Z')_{ii}=2\sqrt{X_{ii}Z_{ii}}$ prove (1145.7).

In an eigenbasis of $K$, with eigenvalues $k_i$, let $a_i,d_i$
be the diagonal entries of the rotated $A,D$. Integration gives
$F_n\ge\sum_i k_i^{2n}I_n(a_i,d_i)$.
The integrand defining $I_n$ is jointly convex: its Hessian has
positive diagonal entries and determinant equal to its positive
common factor times $n^2((n+1)^2-n^2)>0$.
Also $I_n$ is homogeneous of degree $1-2n$. Jensen with weights
$k_i/k$, $k=\sum_i k_i$, gives
$\sum_i k_iI_n(a_i/k_i,d_i/k_i)\ge kI_n(p/k,r/k)
=k^{2n}I_n(p,r)$. Singular $K$ follows by replacing it with
$K+\epsilon I$ at fixed faithful diagonals and passing by continuity
in this estimate, which needs no block positivity. The $n=1$ term
is exactly $\langle C,\mathcal M^{-1}C\rangle$ by the joint
left/right spectral basis, and $I_1(p,r)=1/\ell$.
Keep this term exactly, bound all higher terms, and subtract the two
finite entropy series. Since $|c|\le\|C\|_1$, (1145.6) follows. $\square$

**Lemma 1145.3 (Sharp finite matched coefficient two).**
For every block state above, including singular diagonal blocks, put
$\eta_0=A/p$, $\eta_1=D/r$ when $p,r>0$ and
$Y_\eta=\mathcal R_\eta(P)$. At a zero population choose its conditional
density arbitrarily and define its weighted entropy and relative-entropy
terms to be zero. Then
$$
\|\rho-Y_\eta\|_1^2\le2g. \tag{1145.8}
$$
The constant two is sharp uniformly over this matched class.

**Proof.** First take $A,D>0$. Let $\mathcal T$ be the linear tangent
of $\operatorname{LM}$ at $(p,r)$ applied to $L_A,R_D$, and set
$$
\begin{gathered}
\mathcal G(X)=\sqrt A X\sqrt D,\quad S=\sqrt{A/p}\sqrt{D/r},\\
\mathcal J=(1/3+1/(12p))L_A+(1/3+1/(12r))R_D,\\
\mathcal B=\mathcal T-\mathcal M,\qquad
\mathcal H=\mathcal M-(\ell/\sqrt{pr})\mathcal G.
\end{gathered}
$$
These superoperators commute in the joint spectral basis of $L_A,R_D$.
For an eigenvalue pair $x,y>0$, put
$u=\frac12\log(p/r)$ and $h=\frac12\log(x/y)-u$.
The entries of $\mathcal M,\mathcal T,\mathcal J,
(\ell/\sqrt{pr})\mathcal G$ are respectively
$\sqrt{xy}$ times $F,T,J,A$ of Lemma 1145.1.
For example $p=e^u/(2\cosh u)$ and
$\partial_p\ell=(f(u)+f'(u))e^{-u}/2$ verify the tangent;
the other entries follow by substitution. Therefore
$$
\mathcal H^2\preceq\mathcal B(\mathcal J-\mathcal M),\qquad
\mathcal B\succeq0,\quad\mathcal J-\mathcal M\succeq0. \tag{1145.9}
$$
For a unitary $U$ set
$\alpha=\langle U,S\rangle$, $s=\langle I,\mathcal MI\rangle$,
$\nu=\langle U,\mathcal MU\rangle$, $z=\langle I,\mathcal MU\rangle$.
Euler homogeneity gives $\langle I,\mathcal TI\rangle=\ell$;
unitarity gives $\langle U,\mathcal JU\rangle=1/2$ exactly.
Cauchy in the simultaneous eigenbasis in (1145.9) yields
$$
|z-\ell\bar\alpha|^2\le(\ell-s)(1/2-\nu). \tag{1145.10}
$$
Put $K=\mathcal M^{-1}-|I\rangle\langle I|/\ell\succeq0$;
positivity follows from $s\le\ell$ and weighted Cauchy.
For $s<\ell$, its inverse is
$K^{-1}=\mathcal M+|\mathcal MI\rangle\langle\mathcal MI|/(\ell-s)$.
With $b=U-\bar\alpha I$, direct expansion gives
$$
\langle b,K^{-1}b\rangle
=\nu-\ell|\alpha|^2+\frac{|z-\ell\bar\alpha|^2}{\ell-s}
\le\frac12-\ell|\alpha|^2\le\frac12. \tag{1145.11}
$$
Thus $|\langle U,C-cS\rangle|^2=|\langle b,C\rangle|^2
\le Q_p(C)/2$. If $s=\ell$, positivity of $\mathcal B$ gives
$\mathcal BI=0$, and (1145.9) gives $\mathcal HI=0$.
Consequently $\mathcal MI=\ell S$ and $\langle I,\mathcal Mb\rangle=0$.
It follows that $K(\mathcal Mb)=b$. Positive quadratic Cauchy gives
$$
|\langle b,C\rangle|^2\le Q_p(C)\langle b,\mathcal Mb\rangle,
\qquad \langle b,\mathcal Mb\rangle=\nu-\ell|\alpha|^2\le1/2.
$$
This treats the endpoint directly. Maximizing over unitary $U$, the
trace-norm duality gives $Q_p(C)\ge2\|C-cS\|_1^2$.
The matched residual has zero diagonal blocks and off-diagonal block
$C-cS$, so its trace norm is $2\|C-cS\|_1$.
Lemma 1145.2 proves (1145.8).

For semidefinite $A,D$ at fixed $p,r>0$, replace the source by
$(1-\epsilon)\rho+\epsilon\operatorname{diag}(pI/m,rI/m)$.
Finite-dimensional entropy and square roots are continuous, so both
sides of (1145.8) converge. If $p=0$ or $r=0$, positivity deletes
the off-diagonal block and matching recovers the source exactly.
Finally $A=D=I_2/4$, $C=t\operatorname{diag}(1,-1)$, $|t|<1/4$,
has $c=0$, squared error $16t^2$ and $g=8t^2+O(t^4)$ by the
scalar logarithm expansion. Its ratio tends to two. $\square$

**Theorem 1145.4 (All-population controlled-reference bound).**
Let $\sigma=\operatorname{diag}(q_0\tau_0,q_1\tau_1)$ be a controlled
reference, $q_0,q_1>0$, and let $\rho$ be any joint state with finite
$D(\rho\Vert\sigma)$. Set $P=\operatorname{Tr}_E\rho$,
$Q=\operatorname{diag}(q_0,q_1)$, $Y=\mathcal R_\tau(P)$ and
$\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$.
For $p,r>0$ use the preceding $g,\eta_a$ and put
$d=pD(\eta_0\Vert\tau_0)+rD(\eta_1\Vert\tau_1)$.
Then
$$
\Delta=g+d,\qquad
\|\rho-Y\|_1\le\sqrt{2g}+2\sqrt{1-e^{-d}},\qquad
\|\rho-Y\|_1^2\le6\Delta. \tag{1145.12}
$$
The last inequality includes zero populations, singular sources and
singular environmental reference blocks, every finite environment,
and every complex coherence and correlation. It also holds on the
supported retained algebra when a reference population is zero.

**Proof.** The block logarithm of the reference and the scalar diagonal
logarithm of $Q$ cancel their $q_a$ terms and give $\Delta=g+d$.
Also $g=D(\rho\Vert A\oplus D)-D(P\Vert\operatorname{diag}(p,r))\ge0$
by data processing, with the usual supported convention.
To change the conditional reference, use canonical purifications
$|\sqrt{\eta_a}\rangle_{EF}$ and $|\sqrt{\tau_a}\rangle_{EF}$.
The isometries $|a\rangle\mapsto|a\rangle|\sqrt{\eta_a}\rangle$
and the corresponding $\tau$ map applied to one purification of $P$
produce purifications of $Y_\eta,Y$ with overlap
$\mathcal A=\sum_a p_a\operatorname{Tr}\sqrt{\eta_a}\sqrt{\tau_a}$.
For densities $V,W$, spectral weights
$V_i|\langle v_i,w_j\rangle|^2$ sum to one; Jensen for the
exponential applied to $\log V_i-\log W_j$ gives
$\operatorname{Tr}\sqrt V\sqrt W\ge e^{-D(V\Vert W)/2}$.
Zero weights are omitted and finite support excludes an infinite
logarithm with positive weight. A second Jensen gives
$\mathcal A\ge e^{-d/2}$. The pure-state trace-distance formula
and partial-trace contraction imply
$\|Y_\eta-Y\|_1\le2\sqrt{1-e^{-d}}$.
Lemma 1145.3 and the triangle inequality prove the middle bound.
Cauchy gives its square at most $6(g+1-e^{-d})\le6(g+d)$.

For completeness, there is a joint supported limit, not an assumption
of general joint relative-entropy continuity. At fixed $p,r>0$ take
the source regularization in Lemma 1145.3 and simultaneously take
$\tau_{a,\epsilon}=(1-\epsilon)\tau_a+\epsilon I/m$.
Then $\eta_{a,\epsilon}=(1-\epsilon)\eta_a+\epsilon I/m$.
Finite source support implies $\operatorname{supp}\eta_a
\subseteq\operatorname{supp}\tau_a$. Entropies converge, the fixed
supported trace $\operatorname{Tr}\eta_a\log\tau_{a,\epsilon}$
converges spectrally, and the remaining trace perturbation is at most
$2\epsilon|\log(\epsilon/m)|\to0$.
Thus $d_\epsilon\to d$, $g_\epsilon\to g$ and the actual loss
converges. The actual return converges by square-root continuity.
If $p=0$ or $r=0$, positivity leaves a single environmental density
and the loss and error are respectively $D(\eta_a\Vert\tau_a)$
and $\|\eta_a-\tau_a\|_1$; natural-log Pinsker gives coefficient two.
If a $q_a$ is zero, finite support forces the same single-fiber case.
Infinite joint loss with finite retained loss makes the final bound
vacuous; no undefined difference of two infinite entropies is used.
$\square$

**Corollary 1145.5 (Exact sharp matched-flag constants and their collapse).**
Fix positive probability profiles $u,v$, $a=1-b$, $0<b<1$, and
$g_i=\sqrt{u_iv_i}$. The physical source and reference are
$$
\rho=\bigoplus_i\begin{pmatrix}au_i&x_i\\\bar x_i&bv_i\end{pmatrix},
\quad \sigma=\bigoplus_i\operatorname{diag}(au_i,bv_i),\quad
|x_i|^2\le ab u_iv_i.
$$
Their environmental marginals agree exactly. Put $x=\sum_i x_i$,
$h_i=1/\operatorname{LM}(au_i,bv_i)$, $h=1/\operatorname{LM}(a,b)$,
$E(x)=\sum_i h_i|x_i|^2-h|x|^2$. The least nonnegative valid
constant in $e^2\le K\Delta$ for this fixed datum is
$$
K=\sup_{E(x)>0}\frac{4(\sum_i|x_i-g_ix|)^2}{E(x)}\le2, \tag{1145.13}
$$
where an empty supremum means zero. If $u\ne v$, set
$\alpha_i=1/h_i$, $A_*=\sum_i\alpha_i$, $k=1/A_*-h>0$,
$\bar f=\sum_i\alpha_i f_i/A_*$. Then exactly
$$
K=4\max_{|f_i|\le1}\left[\sum_i\alpha_i|f_i-\bar f|^2
+\frac{|\bar f-\sum_i g_if_i|^2}{k}\right]. \tag{1145.14}
$$
For $u=v$, $K=(4/h)[1-(2\max_i u_i-1)_+^2]$.
For fixed $u\ne v$, with $d_0=D(u\Vert v)$ and
$A_0=\sum_i|u_i-g_i|$,
$$
K(1-b,b;u,v)=\frac{4A_0^2}{d_0}
+O_{u,v}(1/\log(1/b)),\qquad \frac{4A_0^2}{d_0}<2. \tag{1145.15}
$$
The supremum of these limits over distinct positive profiles is two.
For a fixed product profile $K\to0$. These exact constants control
all allowed complex coherences uniformly, including arbitrarily fast
amplitude shrinkage and singular source blocks.

**Proof.** The Petz residual has error $2\sum_i|x_i-g_ix|$.
The actual loss is the coherence gap of Lemma 1145.2. In the
scalar blocks its full determinant expansion has coefficients
$I_n(au_i,bv_i)|x_i|^{2n}/n$. The merging defect at every power
is nonnegative. One direct proof combines gamma integrals to obtain
$$
I_n(A,B)=\frac{(2n-2)!}{((n-1)!)^2}
\int_0^1\frac{[t(1-t)]^{n-1}}{[tA+(1-t)B]^{2n-1}}dt.
$$
The integrand times $|X|^{2n}$ is the convex homogeneous
perspective of $|X|^{2n}$ on the complex plane, hence subadditive.
Consequently $\Delta\ge E$. Its quadratic integrand is exactly
$\sum_i|x_i-d_i x/d|^2/d_i$, where
$d_i=t a u_i+(1-t)b v_i$, $d=t a+(1-t)b$.
Its nullspace is zero unless $u=v$, in which case it is
$x_i=u_ix$. Such null directions are recovered exactly.
Every other complex direction can be scaled to faithful physical
blocks; then $\Delta(\epsilon x)=\epsilon^2E(x)+O(\epsilon^4)$.
This proves equality in (1145.13), and Lemma 1145.3 gives $K\le2$.

At fixed $x$, minimize $E$ to get $x_i=\alpha_i x/A_*$ and
minimum $k|x|^2$; the nullspace statement proves $k>0$ when
$u\ne v$. Write $x_i=\alpha_i x/A_*+y_i$, $\sum_i y_i=0$.
Then $E=\sum_i|y_i|^2/\alpha_i+k|x|^2$.
Dualizing the residual sum with complex tests $|f_i|\le1$ and
these two orthogonal quadratic summands gives (1145.14).
For $u=v$, quotient by the null direction to get
$(4/h)\max_{|f_i|=1}(1-|\sum_i u_if_i|^2)$.
A positive quadratic form attains its maximum on this distinguished
boundary by maximizing each coordinate disk successively. The polygon
inequality, with its planar attainer, gives the displayed formula.

Let $L=\log(1/b)$, $l_i=\log(u_i/v_i)$. At fixed profiles,
$h_i=(L+l_i+O(bL))/u_i$, $h=L+O(bL)$, so
$$
\begin{gathered}
\alpha_i=u_i/L-u_il_i/L^2+O(L^{-3}+b/L),\\
A_*=L^{-1}-d_0L^{-2}+O(L^{-3}+b/L),\quad
k=d_0+O(L^{-1}+bL),\quad
\bar f=\sum_i u_if_i+O(L^{-1}).
\end{gathered}
$$
All errors are uniform on the test polydisk. In (1145.14) the
variance is $O(L^{-1})$, and the other term is
$|\sum_i(u_i-g_i)f_i|^2/d_0+O(L^{-1})$.
Its maximum is $A_0^2/d_0$, proving the exact uniform rate.

For strictness put $s_i=\sqrt{v_i/u_i}$ and
$\psi(s)=s^2-1-2\log s$. The derivative of
$\psi(s)-12(s-1)^2/(s^2+5)$ equals
$2(s-1)^3(s^3+3s^2+15s+25)/[s(s^2+5)^2]$.
The difference has strict minimum zero at one. Weighted Cauchy and
$\sum_i u_i s_i^2=1$ imply $A_0^2<d_0/2$ for distinct profiles.
For $u=(1/2,1/2)$, $v=((1+\delta)/2,(1-\delta)/2)$,
$A_0^2=(1-\sqrt{1-\delta^2})/2$ and
$d_0=-\log(1-\delta^2)/2$, so $4A_0^2/d_0\to2$.
For product profiles $h\sim L$ and the quotient formula tends to zero.
The exact variational identity, rather than an additive entropy
remainder, makes every assertion uniform in physical amplitude. $\square$

The matrix entropy reduction and quadratic dual were supplied in the
verified GPT Pro review [conversation](https://chatgpt.com/c/6b1b2c86-ca58-83ec-887a-06b9fe888eac).
The global scalar closure is the separate root derivation
`hyperbolic-proof.txt`; the proof above includes its full certificate.
The later exploratory Pro scalar reduction is not used. The sharp
flag constants retain the original `controlled/proof.txt` derivation
and independent `controlled-review` audit. This is `repo-derived` work,
prepared with the Theory writing/ingestion skills. The root implementation
and three independent Codex audits, in the same model family, checked
scalar, matrix and decision components in parallel; the root integrated
their proofs and checked the final statements. No sshx consensus is claimed.
Exact author replay and
independent symbolic audits accompany the portable evidence; they
supplement these analytic proofs and assert no Lean/kernel acceptance.
The fixed-profile rate is not a rate uniform over changing profiles,
supports or dimensions. Six is an upper bound for the controlled class;
the unrestricted coherent-reference problem remains separate.

## 追加锚（本行以下为增补区）

## 1146. Common physical maps for controlled flags and a cyclic decision transfer

This independent decision app uses the fixed Theory pin
`63a3e9fc7fc0e0445a585a5aa36f9329e873ff51`. Its inputs are
`controlled/collective.txt` IV and the independently audited
`controlled-review/decision-transfer-app.txt`. It does not depend on
the new scalar closure in §1145. Theory III §§245–250 already supply
unequal-rate Poisson-times-pure binary limits and their Helstrom sum;
III §§252–256 supply the common closed-disk Schur channel pair;
XI §§870,872–873 and XXI §1140 supply earlier physical decision
transfers. XIV Corollary 966.2 already proves the cyclic trace-radius
equation and clipped square-root optimizer reused below. The additions
are their explicit transfer to this actual flag-dependent ordinary
return, a uniform common-map bound for arbitrary label families, a
faithful cyclic source with one common reference, and the finite
active-prefix evaluation of the inherited optimizer. Use
$\mathsf T(X,Y)=\|X-Y\|_1/2$ and natural logarithms.

Fix positive probability profiles $u,v$ on $m$ flags, $0<b<1$,
$a=1-b$, $g_i=\sqrt{u_iv_i}$, $d_i=au_i+bv_i$, and
$|z_i|^2\le u_iv_i$. Put $z=\sum_i z_i$, $t=|z|^2$. On a retained
qubit and discarded flag, the actual source, reference and return are
$$
\begin{gathered}
\rho_b(z)=\bigoplus_i R_i,\quad
R_i=\begin{pmatrix}au_i&\sqrt{ab}z_i\\
 \sqrt{ab}\bar z_i&bv_i\end{pmatrix},\qquad
\sigma_b=\bigoplus_i\operatorname{diag}(au_i,bv_i),\\
Q=\operatorname{diag}(a,b),\quad P=\operatorname{Tr}_E\rho_b(z),\quad
Y_b(z)=\mathcal R_{\sigma_b}(P)=\bigoplus_i
\begin{pmatrix}au_i&\sqrt{ab}g_i z\\
 \sqrt{ab}g_i\bar z&bv_i\end{pmatrix}.
\tag{1146.1}
\end{gathered}
$$
Indeed $\sqrt{\sigma_b}(Q^{-1/2}PQ^{-1/2}\otimes I)
\sqrt{\sigma_b}$ gives the last blocks directly. Both hypotheses have
flag law $d$, equal to the reference environment marginal; their
retained coherences are respectively $\sqrt{ab}z$ and
$\sqrt{ab}(\sum_i g_i)z$, which generally differ. These are finite
physical identities, including singular source cells.

**Theorem 1146.1 (Uniform common maps on all physical coherence labels).**
Write $x=Nb$, $\lambda_i=xv_i$, and
$$
L_\eta(q)=\operatorname{Pois}(q(1-|\eta|^2))\otimes
 |\sqrt q\eta\rangle\langle\sqrt q\eta|,
\qquad |\eta|\le1.
\tag{1146.2}
$$
For fixed $u,v$ and $M<\infty$, one CPTP map in each direction
compares the actual $N$-copy family consisting of all
$\rho_b(z),Y_b(z)$ in (1146.1) with
$$
\mathcal E_{0,x}(z)=\bigotimes_i L_{\bar z_i/g_i}(\lambda_i),
\qquad
\mathcal E_{1,x}(z)=\bigotimes_i L_{\bar z}(\lambda_i),
\tag{1146.3}
$$
with maximum label-wise half-trace error at most
$C_{M,u,v}\sqrt b$, for all $N\ge0$, $Nb\le M$ and sufficiently
small $b>0$. The maps are independent of $z$. The same assertion
therefore holds for any finite or continuous subset of these labels,
with no source-rank restriction.

**Proof.** In the convention of III (252.1), the normalized flag-$i$
qubit is exactly $M_{\eta_i,\beta_i}$ with
$$
\beta_i=bv_i/d_i,\qquad
\eta_{0i}=\bar z_i/g_i,\quad\eta_{1i}=\bar z.
\tag{1146.4}
$$
The upper-right entry of $M_{\eta,\beta}$ is
$\bar\eta\sqrt{\beta(1-\beta)}$. This verifies the phase and
normalization in (1146.4). Positivity and
$|z|\le\sum_i g_i\le1$ place all parameters in the closed disk.
Read the common iid flag string, with counts $n_i$, reorder its
qubits, and apply the fixed $\mathcal F_{n_i}$ of Theorem 252.1.
Since $\beta_i=O_{u,v}(b)$ and
$n_i\beta_i\le C_{u,v}Nb$, the sum of its conditional simulation
errors is $O_{M,u,v}(b)$, uniformly in every $\eta_i$. Empty groups
use the vacuum channel. The inherited inverse is CPTP on its full
count/oscillator input, restores the exact maximally mixed Schur
multiplicity, and resets out-of-range counts and oscillator tails.

Let $X_i=n_i\beta_i$ under the common multinomial law. Exactly,
$$
\mathbb E X_i=\lambda_i,\qquad
\operatorname{Var}X_i=\beta_i^2Nd_i(1-d_i).
\tag{1146.5}
$$
Poisson addition and coherent overlap give, for all $q,q'\ge0$,
$$
\mathsf T(L_\eta(q),L_\eta(q'))
\le |q-q'|+|\sqrt q-\sqrt{q'}|.
\tag{1146.6}
$$
Here the first term couples the count by adding an independent Poisson
variable, and the second follows from
$\mathsf T(|\alpha\rangle,|\alpha'\rangle)
=\sqrt{1-e^{-|\alpha-\alpha'|^2}}\le|\alpha-\alpha'|$.
For $N>0$, Cauchy–Schwarz and (1146.5) give
$$
\begin{aligned}
\mathbb E|X_i-\lambda_i|&\le\beta_i\sqrt{Nd_i(1-d_i)}
=O_{M,u,v}(\sqrt b),\\
\mathbb E|\sqrt{X_i}-\sqrt{\lambda_i}|
&\le\frac{\mathbb E|X_i-\lambda_i|}{\sqrt{\lambda_i}}
\le\sqrt{\beta_i}=O_{u,v}(\sqrt b).
\end{aligned}
\tag{1146.7}
$$
The case $N=0$ is exact. Tensor-product triangle inequalities and
averaging compare the forward output with (1146.3); discard the
observed string afterwards. Conversely sample that string from
$d^{\otimes N}$ independently of the label, apply each
$\mathcal G_{n_i}$ to its fixed-intensity count/oscillator input,
and restore its original ordering and every flag. Apply (1146.6) on
the identical carriers, then contract through $\mathcal G_{n_i}$.
The same average bound proves the reverse claim. No conditional
division by a zero sector mass, eigenbasis operation depending on a
label, or postselection occurs. All estimates are uniform on the
entire product disk, which proves the asserted label scope. $\square$

**Corollary 1146.2 (Marked Poisson/pure limit and actual binary risk).**
Suppose $b\downarrow0$, $Nb\to\kappa\in[0,\infty)$ and the physical
$z_i$ converge. Put
$$
s_i=v_i-|z_i|^2/u_i,\quad y_i=(1-t)v_i,\quad
A=\sum_i|z_i-g_i z|^2/u_i,\quad c=e^{-\kappa A/2}.
\tag{1146.8}
$$
The actual source/return pair converges in both randomization
directions to independent product Poisson laws with means
$\kappa s_i$, respectively $\kappa y_i$, tensor a pure pair of
overlap modulus $c$. If $p_l,q_l$ are the two product Poisson masses
on $l\in\mathbb N_0^m$, its optimal equal-prior error is
$$
R_\kappa=\frac14\sum_l\left[p_l+q_l-
 \sqrt{(p_l+q_l)^2-4p_lq_lc^2}\right].
\tag{1146.9}
$$
Zero means, $c=1$, and bounded $N$ at $\kappa=0$ are included.
For fixed aligned $z_i=u_i z$ and
$0<t\le\min_i(v_i/u_i)<1$, set $w=(v-tu)/(1-t)$. The actual
data-processing loss obeys
$$
\Delta/b\longrightarrow tD(u\Vert v)+(1-t)D(w\Vert v).
\tag{1146.10}
$$

**Proof.** Continuity in (1146.2) and Theorem 1146.1 give the common
carrier limit. Its coherent amplitudes are
$\sqrt\kappa\bar z_i/\sqrt{u_i}$ and
$\sqrt\kappa\sqrt{v_i}\bar z$. Their squared separation is
$\kappa A$, so their product overlap modulus is $c$. A common
isometry on the two-vector span, with a compression/reset extension,
identifies this pair with $(1,0)$ and $(c,\sqrt{1-c^2})$.
At $c=1$ prepare their common line. On each marked-count block the
weighted pure-state difference has trace norm
$\sqrt{(p+q)^2-4pqc^2}$, by its two eigenvalues; the formula also
holds if either weight is zero. Helstrom's formula, summed over the
blocks, proves (1146.9). Composing a limiting test with the forward
map attains the limiting risk physically; the reverse map proves the
matching bound by contraction.

For completeness put $r_i=|z_i|^2/u_i$ and $S_i=v_i-r_i$.
The two block eigenvalues are $bS_i+O(b^2)$ and
$au_i+br_i+O(b^2)$; the retained ones are
$b(1-t)+O(b^2)$ and $a+bt+O(b^2)$. Expanding the large eigenvalue
entropy and using the modulus of continuity of $q\log q$ at zero
for the small one yields
$$
\begin{aligned}
\Delta/b={}&(\sum_i r_i-t)\log(1/b)
 +\sum_i[r_i(\log u_i+1)+S_i\log S_i-v_i\log v_i]\\
 &-t-(1-t)\log(1-t)+o(1).
\end{aligned}
\tag{1146.11}
$$
The remainder from $O(b^2)$ small-eigenvalue errors is
$O(b|\log b|)$ after division by $b$, including $S_i=0$.
For aligned data $r_i=tu_i$, $S_i=(1-t)w_i$, and
$v=tu+(1-t)w$; substitution proves (1146.10) with $0\log0=0$.
Their marked rates are $\kappa(1-t)w_i$ and
$\kappa(1-t)v_i$, while
$A=t\sum_i(\sqrt{u_i}-\sqrt{v_i})^2$.
Thus different marks and a nonzero pure rotation coexist when
$u\ne v$, $\kappa>0$. Measuring the original retained basis and
flag gives identical laws for the two actual hypotheses at every
finite $b$, directly from (1146.1). $\square$

**Theorem 1146.3 (One common reference and cyclic radius transfer).**
Fix $L\ge3$, $\omega=e^{2\pi i/L}$ and $0<\gamma<1$. In (1146.1)
use two flags $u=v=(1/2,1/2)$ and, for label $0\le j<L$, put
$z_+=\gamma\omega^j/2$, $z_-=-\gamma\omega^j/2$.
Every source $\rho_{j,b}$ is faithful, has actual retained state
$Q=\operatorname{diag}(a,b)$ and environment $I_2/2$, and has the
same actual return and reference $\sigma_b=Q\otimes I_2/2$.
Let $\delta_{N,b}$ be the infimum of
$\max_j\mathsf T(\Phi(Q^{\otimes N}),\rho_{j,b}^{\otimes N})$
over one CPTP map $\Phi$. For $0<b\le1/4$, $Nb\le M$,
$$
|\delta_{N,b}-R_L(Nb\gamma^2)|\le C_Mb.
\tag{1146.12}
$$
Here $R_L$ is the inherited cyclic radius of XIV Corollary 966.2.
It is zero at zero and positive otherwise; in particular
$Nb\to\kappa$ gives limit $R_L(\kappa\gamma^2)$. The forward
deficiency of the physical partial trace is exactly zero.

**Proof.** Each physical block is one half of a qubit with upper-right
entry $\pm\gamma\omega^j\sqrt{ab}$. This normalized qubit has determinant
$ab(1-\gamma^2)>0$. Reading the sign and applying
$Z=\operatorname{diag}(1,-1)$ on the minus branch gives exactly
$M_{\gamma\omega^{-j},b}$ after discarding the sign. Conversely
sample a fair sign and apply the same $Z$ on the minus branch.
These CPTP maps restore every finite sign string and are common to
all labels. The negative exponent preserves the specified physical
label in the convention of (252.1).

Theorem 252.1 now compares all $N$-copy labels, with error $C_Mb$
in each direction, to coherent amplitudes
$\sqrt\lambda\omega^{-j}$, $\lambda=Nb\gamma^2$, tensor the same
$\operatorname{Pois}(Nb(1-\gamma^2))$. That count is exactly
discardable and independently preparable. A channel from a constant
experiment prepares precisely one arbitrary density. Two-way CPTP
simulation with maximum label error $\epsilon$ changes the optimal
common-state half-trace radius by at most $\epsilon$, by applying
each channel to an arbitrary candidate center. This proves (1146.12).
The exact retained identities follow by summing the two opposite
coherences; the forward partial trace produces $Q$ at every label.

For explicit proof of the reused optimization, at $\lambda>0$ put
$p_r=e^{-\lambda}\sum_{n\equiv r\ (L)}\lambda^n/n!>0$.
Normalize the residue-$r$ projection of $|\sqrt\lambda\rangle$ as
$|r;\lambda\rangle$. The labeled orbit is
$|\psi_j\rangle=\sum_r\sqrt{p_r}\omega^{-jr}|r;\lambda\rangle$.
Projection/reset onto this span fixes every orbit state; twirling a
center by its cyclic diagonal unitary cannot increase its maximum
distance. A diagonal center has weights $q_r$. The trace-zero
difference $|\psi_0\rangle\langle\psi_0|-\operatorname{diag}(q)$
has at most one positive eigenvalue, so its half-trace norm is at
most $R>0$ exactly when
$\sum_r p_r/(q_r+R)\le1$, by congruence with
$(\operatorname{diag}(q)+RI)^{-1/2}$. Consequently
$$
\min_{q\ge0,\ \sum q=1}\sum_r\frac{p_r}{q_r+R_L}=1,
\qquad q_r=(C\sqrt{p_r}-R_L)_+,
\tag{1146.13}
$$
where normalization fixes $C$. Strict convexity gives this unique
diagonal minimizer by the active/inactive derivative conditions.
The minimized value decreases continuously and strictly from
$(\sum_r\sqrt{p_r})^2>1$ at $R\downarrow0$ to a value below one
at $R=1$, so its positive root is unique. At $\lambda=0$ the common
vacuum gives radius zero; coherent-state trace continuity handles
this endpoint and all finite $\lambda$ limits. Prepare the center,
independently sample the common Poisson count, and apply the common
inverse Schur and sign channels to obtain a finite physical
reconstruction with the upper bound in (1146.12). The forward map
on any center proves the reverse bound. $\square$

**Corollary 1146.4 (Finite prefix evaluation of the inherited radius).**
For $\lambda>0$, sort the $p_r$ decreasingly, retaining the original residue indices.
For a prefix $A$ with $k$ elements put
$S=\sum_{r\in A}\sqrt{p_r}$ and $V=\sum_{r\notin A}p_r$.
A compatible prefix has positive root $R$ and weights
$$
\begin{gathered}
kR^2+(1-S^2-kV)R-V=0,\\
q_r=(1+kR)\sqrt{p_r}/S-R\quad(r\in A),\qquad
q_r=0\quad(r\notin A),
\tag{1146.14}
\end{gathered}
$$
with $(1+kR)\sqrt{p_r}/S>R$ on $A$ and at most $R$ off $A$.
Checking the $L$ prefixes therefore evaluates $R_L$ and a center.
At a zero threshold weight use weak inclusion; adjacent compatible
prefixes describe the same center. If $V=0$, take
$R=(S^2-1)/L>0$, excluding the extraneous zero root.
Moreover $R_L(\lambda)\to1-1/L$ as $\lambda\to\infty$.

**Proof.** The active multiplier in (1146.13) normalizes to
$(1+kR)/S$. Its objective is $S^2/(1+kR)+V/R$;
setting it to one gives (1146.14). Monotonicity of $\sqrt{p_r}$
forces an active prefix. For all-active data the nonzero root is
the one stated. Reassign its weights to their original residues.
The Fourier filter gives
$p_r=L^{-1}\sum_{h=0}^{L-1}\omega^{-hr}
\exp(\lambda(\omega^h-1))\to1/L$.
At uniform weights symmetry gives $q_r=1/L$ and
$R=1-1/L$; continuity of the finite pure-state radius gives the
limit. $\square$

No new Schur LAN, general Helstrom formula or abstract cyclic
optimizer is claimed. XIV §§968–970 concern reconstruction through
a classical record, a different restriction from the unrestricted
common CPTP preparation above. Pairwise Gram identifications alone
would not prove a cyclic claim; the one closed-disk channel pair is
essential. The uniformity here fixes positive profiles and bounded
$Nb$, and asserts neither moving-profile/support uniformity nor an
unbounded-intensity rate. These decision statements imply no
unrestricted Petz $C(2)$ theorem. The accompanying exact replay
supplements the proofs; no Lean/kernel acceptance is asserted.
This `repo-derived` transfer was drafted and audited by a separate Codex
seat and integrated by the root using the Theory writing/ingestion skills;
both are in the same model family. The cited earlier source mechanisms
and their credit are retained, without an external novelty claim.

## 追加锚（本行以下为增补区）
