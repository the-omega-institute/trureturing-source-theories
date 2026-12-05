# Wu cubic signed cold spectral transfer — continuation III

This volume continues [§76 of continuation II](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md#76-closed-occupation-1092000-by-same-state-physical-residual-confinement), whose 4,976 lines remain unchanged. It gives the actual cold-orbit minimum, an obstruction to occupation convexity, and three analytic continuations at root odds $(2,16)$. The exact inherited Theory revision is `d5927505341dd344fcdfaa698926507354e2c67b`. Earlier manuscript bytes, numbering, atom IDs, authorship and licenses are preserved.

The machine format is `generic-v1`. Published bytes are append-only; corrections and additions follow the final append anchor. These are ordinary mathematical proofs relative to the explicit inherited inputs, with finite exact checks. Lean/kernel verification remains outstanding.

## 77. Exact physical cold-orbit minimization

### 77.1. Source, normalization and inherited hypotheses

The source problem is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1, Conjecture 3.14 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54). Conjecture 3.14 concerns a $q$-Araki–Woods OU semigroup with bounded $A$, every $1<p\le r<\infty$, and the equivalence $\|\Phi_t\|_{p\to r}\le1$ iff $e^{-2t}\le B_p(\beta)/B_r(\beta)$. Its finite-spin sufficient route (3.54) quantifies over **every** finite signed-spin system, **every** commutation-sign choice, $1\le\mu_j^4\le e^\beta$, every exponent $1<\ell<\infty$, and every positive invertible $x\in\Gamma_{\langle1,\ldots,n\rangle}$. Equation (3.55) gives

$$
\alpha_\ell^*(\beta)=\frac{\ell\ell'\sinh(\beta/(2\ell))\sinh(\beta/(2\ell'))}{\beta\sinh(\beta/2)},\qquad \ell'=\frac\ell{\ell-1}.
$$

Wu explicitly says a one-qubit proof does not suffice for arbitrary signs. Here only the actual signed **two-mode cubic** system at root odds $(2,16)$ and $\beta=12\log2$ is considered. Our $q$ is an occupation and our $s$ a marginal eigenvalue; neither denotes Wu's deformation or exponent.

Use ordinary trace and warm-first order $00,01,10,11$. Set

$$
\begin{aligned}
e&=|0\rangle\langle1|,& Z&=\operatorname{diag}(1,-1),&J_w&=e\otimes I,&J_c&=Z\otimes e,\\
d_t&=\frac{\operatorname{diag}(1,t^3)}{1+t^3},&D&=d_2\otimes d_{16},&\gamma_t&=\frac9{4(1+t^3)},&\gamma&=\gamma_{16}=\frac9{16388},\\
\alpha&=\frac{255}{1456\log2},\qquad
E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
\Delta(\rho)&=E_2(\rho;J_w)+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D),&
\sigma&=\operatorname{Tr}_w\rho,&q&=\sigma_{00},&s&=\lambda_{\min}(\sigma).
\end{aligned}
$$

Here $\rho\in M_4(\mathbb C)$ is any trace-one PSD matrix, $D_{\rm rel}=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log D$, and $0\log0=0$. In particular $J_c[0,1]=1$ and $J_c[2,3]=-1$.

Two inherited inputs are used at the exact revision above:

- [Theorem 76.1 and its stored-floor statement](https://github.com/the-omega-institute/trureturing-source-theories/blob/d5927505341dd344fcdfaa698926507354e2c67b/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md#761-original-signed-problem-and-the-strictly-positive-slice): every such complex state with $q\in[q_0,11/200]$, $q_0=109/2000$, has $\Delta>10^{-8}$. Every admitted nonempty branch has sufficient floor at least $m_*=10000059728699063/10^{24}$. This inherits the physical residual, orthogonal-crossing, recovery, signed cold and large-marginal inputs of §§45–46, 59–65, 69–74, the same-block refinement of §75.4 and the accepted historical prefix of §76.6. The stored floor is a sufficient bound, not an attained physical minimum.
- [Theorem 45.2 and the definitions at the start of §45](https://github.com/the-omega-institute/trureturing-source-theories/blob/d5927505341dd344fcdfaa698926507354e2c67b/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#452-joint-bound-with-the-physical-warm-gain): for root odds $2\le r\le4$, $16\le R<\infty$, $0\le q\le1/5$ and every complex trace-one PSD two-mode CAR state with $s\ge23/1000$, $\Delta>(1-\vartheta)J_r^{\rm gain}+\gamma_RR^2/1000$. Its $D=d_r\otimes d_R$, jumps $e\otimes I,Z\otimes e$, $\sigma=\operatorname{Tr}_w\rho$, $q=\sigma_{00}$ and $s=\lambda_{\min}(\sigma)$ are exactly ours. Here $\vartheta=1-\alpha(R)/\alpha(r)$, $\alpha(t)=\alpha_3^*(3\log t)$ and $J_r^{\rm gain}=E_r(\rho)-E_r(P_c\rho)\ge0$, where $P_c$ pinches the second occupation bit. At $(r,R)=(2,16)$, $\vartheta=71/156$ and therefore $\Delta>72/512125$.

Both inputs include all warm energies, complex eigenframes, spectral multiplicities and joint ranks $1$–$4$. Their historical certificates are inherited, not recomputed here.

### 77.2. Exhaustive chart and the signed Gram identity

**Lemma 77.1 (Actual-state orbit and Gram quadratic).** Fix a density $R$ with $\operatorname{Tr}_wR=\operatorname{diag}(s,1-s)$, $0\le s\le1/2$, and $|\zeta|=1$. For real $\theta$, let

$$
V(\theta)=\begin{pmatrix}\cos\theta&\zeta\sin\theta\\-\bar\zeta\sin\theta&\cos\theta\end{pmatrix},\quad
U=I\otimes V,\quad \rho(\theta)=URU^*.
$$

This preserves positivity, trace, joint spectrum, warm marginal and warm energy, and gives $q=s+(1-2s)\sin^2\theta$. Every actual state with $s<q<1-s$ is obtained on the principal chart $\theta=\arcsin\sqrt{(q-s)/(1-2s)}$, $\zeta=\sigma_{01}/|\sigma_{01}|$, $R=U^*\rho U$. On its whole real orbit the actual deficit is

$$
F(\theta)=\Delta(\rho(\theta))=\kappa+B^Tv-v^TMv,\qquad v=(\cos2\theta,\sin2\theta)^T,\quad \|v\|=1. \tag{77.1}
$$

Proof. The marginal off-diagonal is $\zeta(1-2s)\cos\theta\sin\theta$ and $|\sigma_{01}|^2=(q-s)(1-s-q)$, proving the chart without any reality assumption on joint entries. The warm jump commutes with $U$. Positive powers satisfy $\rho(\theta)^c=UR^cU^*$, including at zero eigenvalues. Direct multiplication of the original jump gives, for $x=\cos2\theta$, $y=\sin2\theta$,

$$
\begin{aligned}
U^*J_cU&=L_0+xL_1+yL_2,\\
L_0&=\tfrac12 Z\otimes(e-\bar\zeta^2e^*),&L_1&=\tfrac12 Z\otimes(e+\bar\zeta^2e^*),&L_2&=-\tfrac12\bar\zeta Z\otimes Z.
\end{aligned} \tag{77.2}
$$

Define the positive sesquilinear form, linear in its first argument,

$$
H(X,Y)=\gamma\bigl[256\operatorname{Tr}(R^{2/3}XR^{1/3}Y^*)+16\operatorname{Tr}(R^{1/3}XR^{2/3}Y^*)\bigr],\quad G_{ij}=\Re H(L_i,L_j).
$$

Each diagonal term is a squared Hilbert–Schmidt norm and $H(Y,X)=\overline{H(X,Y)}$. Thus $G$ is a real symmetric PSD Gram matrix, also for singular $R$; its off-diagonal entries may be negative. The exact nonlinear cold loss is

$$
N=G_{00}+2G_{01}x+2G_{02}y+G_{11}x^2+2G_{12}xy+G_{22}y^2. \tag{77.3}
$$

Write $w=(\operatorname{Tr}_cR)_{00}$ and

$$
\begin{aligned}
H_0&=\operatorname{Tr}R\log R+\log9+\log4097-3\log2(1-w)-12\log2,\\
C_0&=E_2(R;J_w)+\gamma-\alpha H_0,&A_0&=4095\gamma-12\alpha\log2=\frac{54900}{372827}.
\end{aligned}
$$

The exact entropy is $D_{\rm rel}(\rho(\theta)\Vert D)=H_0+12\log2\,q$, hence $F=C_0+A_0q-N$. Since $q=(1-(1-2s)x)/2$, (77.1) follows with

$$
M=\begin{pmatrix}G_{11}&G_{12}\\G_{12}&G_{22}\end{pmatrix},\quad
B=\begin{pmatrix}-A_0(1-2s)/2-2G_{01}\\-2G_{02}\end{pmatrix},\quad
\kappa=C_0+A_0/2-G_{00}.
$$

Every circle point is reached by a real $\theta$. All formulas are jointly continuous through joint-rank and multiplicity changes: only explicit unitaries are differentiated, and positive powers and $\operatorname{Tr}R\log R$ are continuous. Boundary occupations and $s=1/2$ use the original angle orbit; the interior occupation chart is not required there.

### 77.3. Regular and singular secular minima; the physical collar quartic

**Theorem 77.2 (Complete minimum of the actual orbit).** For the physical $M,B,\kappa$ of Lemma 77.1, put $\mu=\lambda_{\max}(M)$ and $h(\tau)=\tfrac14 B^T(\tau I-M)^{-2}B$ for $\tau>\mu$. If $B$ has a nonzero top-eigenspace component, or is orthogonal to that space and $\|\tfrac12(\mu I-M)^\dagger B\|>1$, there is a unique $\tau>\mu$ with $h(\tau)=1$, and

$$
\min_\theta F=\kappa-\tau-\tfrac14B^T(\tau I-M)^{-1}B,\qquad v_{\min}=-\tfrac12(\tau I-M)^{-1}B. \tag{77.4}
$$

Otherwise $B$ is orthogonal to the top eigenspace and $v_0=-\tfrac12(\mu I-M)^\dagger B$ has norm at most one. Then

$$
\min_\theta F=\kappa-\mu-\tfrac14B^T(\mu I-M)^\dagger B,\quad
v_{\min}=v_0+z,\quad z\in\ker(\mu I-M),\quad\|z\|^2=1-\|v_0\|^2. \tag{77.5}
$$

The dagger is the Moore–Penrose inverse. This includes $B=0$, scalar $M$ and repeated eigenvalues. An attaining angle is $\theta=\tfrac12\operatorname{atan2}((v_{\min})_2,(v_{\min})_1)$ modulo $\pi$.

Proof. For $Q=\tau I-M\succeq0$ and $B\in\operatorname{ran}Q$, completion of the square on the unit circle gives

$$
B^Tv-v^TMv=-\tau-\tfrac14B^TQ^\dagger B+(v+\tfrac12Q^\dagger B)^TQ(v+\tfrac12Q^\dagger B).
$$

For $\tau>\mu$, equality is attained precisely by (77.4) when $h(\tau)=1$. For nonzero $B$, $h$ strictly decreases to zero; its limit at $\mu$ is infinite if the top component is nonzero and otherwise is $\|v_0\|^2$. This proves the regular classification. In the remaining case set $\tau=\mu$; $v_0$ is perpendicular to the nontrivial kernel, which supplies exactly the remaining norm in (77.5). In an orthogonal eigenbasis with eigenvalues $\mu_1,\mu_2$ and coordinates $h_1,h_2$ of $B$, the regular secular polynomial is

$$
h_1^2(\tau-\mu_2)^2+h_2^2(\tau-\mu_1)^2=4(\tau-\mu_1)^2(\tau-\mu_2)^2.
$$

The exterior condition $\tau>\mu$ and the inverse-norm equation select its root; cleared-denominator endpoint roots are inadmissible.

**Proposition 77.3 (Exact minimum on a prescribed physical collar).** For fixed physical $R,\zeta$ and $s<a_1\le b_1<1-s$ on the principal chart, put

$$
I_t=\left[\sqrt{\frac{a_1-s}{1-s-a_1}},\sqrt{\frac{b_1-s}{1-s-b_1}}\right],\qquad t=\tan\theta.
$$

Evaluate (77.1) at both endpoints and at every real root in $I_t$ of

$$
P(t)=-2B_1t(1+t^2)+B_2(1-t^2)(1+t^2)+4(M_{11}-M_{22})t(1-t^2)-2M_{12}(1-6t^2+t^4). \tag{77.6}
$$

Their least value is the exact collar minimum. If $P\equiv0$, either endpoint suffices. Repeated roots and degree drops are included.

Proof. With $\phi=2\theta$, the angular derivative is $-B_1\sin\phi+B_2\cos\phi+(M_{11}-M_{22})\sin2\phi-2M_{12}\cos2\phi$. Substitute $\cos\phi=(1-t^2)/(1+t^2)$ and $\sin\phi=2t/(1+t^2)$: the $t$ derivative is $2P(t)/(1+t^2)^3$. Compactness and Fermat's theorem prove the prescription. The remaining optimization over physical $R,\zeta$ is not performed by this per-orbit formula.

### 77.4. Exact occupation curvature and its rank-stable obstruction

**Proposition 77.4 (Negative curvature in the physical small-$s$ collar).** On $s<q<1-s$ set $d=1-2s$, $x=(1-2q)/d$, $y=2\sqrt{(q-s)(1-s-q)}/d>0$, $k=G_{11}-G_{22}$, $f=G_{02}$ and $h=G_{12}$. Then the actual occupation curvature is

$$
F''(q)=\frac8{d^2}\left[-k+\frac{f+hx(3-2x^2)}{y^3}\right]. \tag{77.7}
$$

There is a rank-one density at $s=1/50$, $q=q_0$ with $F''(q_0)<-98761/192800<-1/2$, and faithful nearby densities retain negative curvature.

Proof. Using $x^2+y^2=1$, $F(q)$ is a constant plus $A_0q-2G_{01}x-kx^2-2(f+hx)y$. Now $x'=-2/d$, $y'=2x/(dy)$, $y''=-4/(d^2y^3)$ and $(xy)''=-4x(3-2x^2)/(d^2y^3)$, proving (77.7). Take $R=vv^T/250$, $v=(1,-14,2,7)^T$, and $\zeta=1$. Then $R^2=R$, $\operatorname{Tr}R=1$, and $\operatorname{Tr}_wR=\operatorname{diag}(1/50,49/50)$. The off-diagonal vanishes since $-14+14=0$. With $\beta_0=272\gamma=612/4097$, direct original-jump expectations $\langle L_0\rangle=0$, $\langle L_1\rangle=-14/125$, $\langle L_2\rangle=3/10$ give

$$
G_{00}=G_{01}=G_{02}=0,\quad G_{11}=\beta_0\frac{196}{15625},\quad
G_{22}=\beta_0\frac9{100},\quad G_{12}=-\beta_0\frac{21}{625},\quad k=-\beta_0\frac{4841}{62500}.
$$

Transport by $\cos^2\theta_0=617/640$, $\sin^2\theta_0=23/640$. The resulting actual density has $q_0=109/2000$ and $d=24/25$, $x=297/320>9/10$, $y=\sqrt{14191}/320<2/5$, $3-2x^2>1$. Consequently

$$
F''(q_0)<\frac{8\beta_0}{d^2}\left[\frac{4841}{62500}-\frac{21}{625}\frac{225}{16}\right]
=-\frac{98761}{192800}<-\frac12.
$$

For $R_\varepsilon=(1-\varepsilon)R+\varepsilon[d_2\otimes\operatorname{diag}(1/50,49/50)]$, the cold marginal is unchanged and the state is full rank for every $0<\varepsilon\le1$. Continuity of the Gram entries and (77.7) at this interior point preserves negative curvature for sufficiently small $\varepsilon>0$. Thus even a faithful-state restriction does not justify universal occupation convexity. This witness does not assert $\Delta<0$.

## 78. Occupation-sensitive derivative and three all-state continuations

### 78.1. Compression retains the actual occupation

**Lemma 78.1 (Signed mixed-trace occupation bound).** For every density $\rho$ and $0<c<1$,

$$
0\le T_c:=\operatorname{Tr}(\rho^cJ_c\rho^{1-c}J_c^*)\le q^c(1-q)^{1-c}. \tag{78.1}
$$

Proof. Order cold blocks first, so $J_c=\left(\begin{smallmatrix}0&Z\\0&0\end{smallmatrix}\right)$. The diagonal blocks $A,B$ of $\rho$ have traces $q,1-q$. Compression of a positive fractional power gives $(\rho^c)_{00}\preceq A^c$ and $(\rho^{1-c})_{11}\preceq B^{1-c}$. To see this also for singular matrices, use

$$
X^c=\frac{\sin\pi c}{\pi}\int_0^\infty t^{c-1}X(X+tI)^{-1}\,dt.
$$

For $t>0$, Schur complementation gives $P(X+tI)^{-1}P\succeq(PXP+tP)^{-1}$ on $\operatorname{ran}P$. Subtracting $t$ times this inequality from $P$ and integrating gives the claimed compression direction. Increase the two PSD trace factors in turn, then apply Schatten Hölder with exponents $1/c,1/(1-c)$:

$$
T_c=\operatorname{Tr}(\rho^c)_{00}Z(\rho^{1-c})_{11}Z
\le\operatorname{Tr}A^cZB^{1-c}Z\le(\operatorname{Tr}A)^c(\operatorname{Tr}B)^{1-c}.
$$

Nonnegativity is the squared-Hilbert–Schmidt-norm identity. The original parity $Z$ has been retained, and no eigenvalue lower bound is used.

### 78.2. A uniform derivative on the actual state path

**Lemma 78.2 (Rank-stable endpoint transport).** Let $S=23/1000$, $a=27/500$, $b=11/200$. For every actual density with $0\le s\le S$ and $q\in[a,q_0]$, there is a continuously differentiable isospectral path $u\mapsto\rho(u)$, $q\le u\le q_0$, starting at that density, with occupation $u$, fixed warm marginal and warm energy, and fixed cold marginal eigenvalues. Throughout the rectangle $0\le s\le S$, $a\le u\le b$, its actual deficit obeys

$$
2A_0-C<\frac{d}{du}\Delta(\rho(u))<C,\qquad C=\frac{4659966}{9320675}<\frac12. \tag{78.2}
$$

Proof. Use the state's own $R,\zeta$ from Lemma 77.1 and $\theta(u)=\arcsin\sqrt{(u-s)/(1-2s)}$. Since $a>S$ and $b<1-S$, this is an interior chart throughout; $\rho(u)=(I\otimes V(\theta(u)))R(I\otimes V(\theta(u)))^*$ is the required path, at every rank. The Gram coefficients are continuous in the state, so this construction and estimate also pass through rank changes in a family of inputs.

For fixed $R,\zeta$, put $J=U^*J_cU$ and $H_c(X,Y)=\operatorname{Tr}(R^cXR^{1-c}Y^*)$. With $K=\left(\begin{smallmatrix}0&\zeta\\-\bar\zeta&0\end{smallmatrix}\right)$,

$$
\dot J=Z\otimes V^*[e,K]V,\qquad [e,K]=\operatorname{diag}(-\bar\zeta,\bar\zeta).
$$

Thus $\|J\|_{\rm op}=\|\dot J\|_{\rm op}=1$ and $\dot J$ is unitary. Cauchy–Schwarz for the possibly degenerate positive form $H_c$, followed by Schatten Hölder, gives

$$
|\partial_\theta T_c|\le2\sqrt{H_c(\dot J,\dot J)}\sqrt{T_c}\le2\sqrt{T_c},\qquad
H_c(\dot J,\dot J)\le\|R^c\|_{1/c}\|\dot J R^{1-c}\dot J^*\|_{1/(1-c)}=1.
$$

On the rectangle,

$$
\theta_u=\frac1{2\sqrt{(u-s)(1-s-u)}}<3,\quad
4(a-S)(1-S-b)=\frac{14291}{125000}>\frac19,
$$

and $b^2(1-b)<(19/50)^6$, $b(1-b)^2<(61/100)^6$. Both $u^2(1-u)$ and $u(1-u)^2$ increase here. Lemma 78.1 therefore yields

$$
|\partial_uT_{2/3}|<6\frac{19}{50},\qquad |\partial_uT_{1/3}|<6\frac{61}{100}.
$$

Differentiate the exact energy and fixed-Gibbs entropy in Lemma 77.1:

$$
F'(u)=A_0-\gamma[256\partial_uT_{2/3}+16\partial_uT_{1/3}],\quad
C=A_0+6\gamma\left[256\frac{19}{50}+16\frac{61}{100}\right]=\frac{4659966}{9320675}.
$$

This proves (78.2). Every derivative differentiates explicit unitaries with fixed $R$ powers, so singular joint states cause no loss of differentiability.

### 78.3. The three exact rational floors

**Theorem 78.3 (All-state analytic continuation at odds $(2,16)$).** Relative to the two exact inherited inputs in §77.1, every complex trace-one PSD two-mode state, with arbitrary warm energy and joint rank $1$–$4$, satisfies all three implications:

$$
\begin{aligned}
q\in[5449999/100000000,11/200]&\ \Longrightarrow\ \Delta>1/200000000,\\
q\in[2724999/50000000,11/200]&\ \Longrightarrow\ \Delta>1/2000000000000,\\
q\in[544999999999/10000000000000,11/200]&\ \Longrightarrow\ \Delta>1/100000000.
\end{aligned} \tag{78.3}
$$

Proof. For $q\le q_0$ and $s\le S$, Lemma 78.2 transports the actual state to $q_0$, where Theorem 76.1 applies. Integrating the **upper** derivative bound, without a monotonicity assumption, gives

$$
\Delta(\rho)>10^{-8}-C(q_0-q),\qquad
\Delta(\rho)\ge m_*-C(q_0-q). \tag{78.4}
$$

The endpoint certificate is applied only to the transported state at $q_0$; no old sufficient expression is extrapolated. The three lower endpoints are respectively $q_0-10^{-8}$, $q_0-2\cdot10^{-8}$ and $q_0-10^{-13}$, all above $a$. The exact arithmetic is

$$
\begin{aligned}
10^{-8}-C10^{-8}&=\frac{4660709}{932067500000000}
=\frac1{200000000}+\frac{743}{1864135000000000},\\
10^{-8}-2C10^{-8}&=\frac{743}{932067500000000}
=\frac1{2000000000000}+\frac{221573}{745654000000000000},\\
m_*-C10^{-13}-10^{-8}&=\frac{3628607685561101}{372827000000000000000000000000}>0.
\end{aligned}
$$

For $s\ge S$, Theorem 45.2 instead supplies $\Delta>72/512125>m_*$ on all these intervals, since $q<1/5$. At $s=S$ either argument applies. For $q\ge q_0$, inherited Theorem 76.1 gives the asserted floors directly. These branches exhaust the state space, including $s=0$, singular states, repeated eigenvalues and every warm-energy sector, without forming a residual-energy quotient.

For an original nonzero PSD cubic variable $X$, put $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3>0$, and $\rho=Y^3/T$. The original homogeneous signed cubic deficit is $T\Delta(\rho)$ by the inherited physical normalization, so each margin in (78.3) is multiplied by this actual $T$. At $X=0$ the deficit is zero.

## 79. Provenance, exact evidence and remaining scope

The source classification is `literature-attested` for Wu v1's original problem, coefficient and quantifiers; `repo-derived` for the orbit identity, minimization, curvature obstruction, mixed-trace estimate and derivative-based continuations proved here. The inherited results retain their original attribution and dependencies. No literature priority claim is made for the elementary secular minimization in isolation.

The mathematical author input is the supplied [proof.txt](../../wu-cold-analytic-minimum-20261205/proof.txt), dated 5 December 2026, from the Codex research process. The supplied [Pro oracle audit](../../wu-cold-analytic-minimum-20261205/oracle-audit.txt) came through route `oracle/chrono-chatgpt-pro-pool`. It passes the core algebra and gives the all-state continuation a conditional pass using the inherited theorems. Its requested clarifications are supplied explicitly in §§77.1, 78.2 and the evidence distinction below. This publication editor applied `theory-volume-template` and `codex-theory-ingest` sequentially to those existing artifacts; it commissioned no additional agent or review seat and claims no blind multi-model consensus.

This repository-derived contribution is submitted under the repository's [Apache-2.0 license](../../../../LICENSE). The exact author proof, checker, result and audit below retain their bytes and attribution. Wu's article remains under its own [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/); it is cited, not relicensed here. The local extracted source text is not republished as an Apache contribution.

| Exact supplied evidence | SHA-256 |
| --- | --- |
| `proof.txt` | `7468fc159c2532e655cb4c21a3320439e70c6e8d1d109b53cc6633a71c0da994` |
| `oracle-audit.txt` | `9f47097aadca13ac93d0d5ceb7b7dac46e031848732674c2bd64c1f870b0fdd8` |
| `check.py` | `7a0d08ac121189973db9757570c38527ccc88ce10c0d04cc448089123c9943e5` |
| `check-results.json` | `171014a5cc06cafbd40951cfec48a527c8f534f894af2168e5c91322c27e8931` |

The already executed [checker](../../wu-cold-analytic-minimum-20261205/check.py) and [result](../../wu-cold-analytic-minimum-20261205/check-results.json) report `PASS_EXACT_ALGEBRA_AND_RATIONAL_CONTINUATIONS`. Exact checks cover the rational margins, symbolic curvature and stationary quartic, arbitrary-phase jump identity, rational curvature witness, and original rational complex matrix trace identities at ranks $1$–$4$ with three phases each. These cases are implementation evidence; the universal statements rest on the proofs above. Separate floating-point secular/quartic/original-matrix comparisons have maximum residual $1.0380585280245214\cdot10^{-14}$ and are explicitly non-certifying. Abstract singular and scalar-$M$ cases were also exercised.

The unmodified checker retains the original persistent-layout requirements: NumPy, SymPy, SciPy, the pinned local Git objects, the preceding `next-wu-post-0545-frontier-20261204/proof-cold-orbit-extension.txt` (SHA-256 `5038123a4bba99ed347f0ab197b07aa12dfc8a00075b17afd5fcaba54d3b46b2`), and the local `external-source-excerpt.txt` (SHA-256 `15e3e9916fa48de9b2dc3f22db1afd93e38fd0d7a1e7823416f4dff777d2099b`). From that original research directory its command is `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 check.py`. It reads main-repository objects at `898d7c35838866b83dbbcd50b52fae0b78ba35e8` without writing there. The source HTML readback was `https://arxiv.org/html/2610.33686v1`, SHA-256 `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`. The result binds continuation II's exact 281,300 bytes to SHA-256 `e779164a504342ba004c6c1fbbb21c6d109b1fed8d4fd3bd47601b5f29d971b1`, and the occupation-transfer volume to `63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6`. Historical accepted cells and their evaluator were not rerun.

The public formalization registration is [Requests #1256, existing comment](https://github.com/the-omega-institute/trureturing-requests/issues/1256#issuecomment-7422026777). The new statements remain in Theory's outstanding ledger. This is analytic publication and native ingestion, without a new Lean/kernel proof, frozen membership or official Wu-conjecture acceptance. Positivity below $2724999/50000000$ is not established by this continuation, nor is the arbitrary-system/all-exponent conjecture. A larger collar requires stronger derivative control or bounds on the **same physical** Gram coefficients at the quartic critical points; arbitrary independent PSD Gram data and an assumed endpoint minimum do not supply that inference.

## 追加锚（本行以下为增补区）

## 80. Signed Wick generator and the two occupation gauges

This batch extends the fixed-phase cold circles of §§77–79 to every one-site phase, any chosen site, all finite signed-spin systems and every real exponent $s>1$. It also gives an exact block-product parity correction and the sharp local constant within a fixed singleton product class. The baseline is Theory revision `ab6067ec2666ebc7bdac3eaa59abc7b9e71044b6`. Existing statements and their ledger statuses are unchanged. All references to Wu below mean [arXiv:2610.33686v1](https://arxiv.org/html/2610.33686v1), especially (3.20)–(3.27), (3.54)–(3.55), and Conjecture 3.14.

**Definition 80.1 (finite signed occupation data).** Let $n\ge1$, let $\varepsilon_{jk}=\varepsilon_{kj}\in\{-1,1\}$ for distinct sites, and let $0\le\beta_j=\log(\mu_j^4)\le\beta<\infty$. Tensor factors are in increasing site order. Set

$$
\begin{aligned}
e&=|0\rangle\langle1|,& Z&=\operatorname{diag}(1,-1),\\
a_j&=(1+e^{\beta_j})^{-1},&b_j&=1-a_j,\\
d_j&=\operatorname{diag}(a_j,b_j),&D&=\bigotimes_{j=1}^n d_j,\\
A_j&=e_j\prod_{k>j,\ \varepsilon_{jk}=-1}Z_k,
&J_j&=e_j\prod_{k<j,\ \varepsilon_{jk}=-1}Z_k,\\
K_C(X)&=\tfrac12(C^\ast CX+XC^\ast C)-C^\ast XC.
\end{aligned} \tag{80.1}
$$

Call $A_j$ the backward-string jumps and $J_j$ the forward-string jumps. These names refer to the opposite directions from which the strings enter a jump, as specified by the inequalities in (80.1).

**Theorem 80.2 (source recursion, Wick identification and diagonal gauge).** In the occupation realization obtained recursively from Wu (3.22), the positive generator $L=-\left.\frac{d}{dt}\Phi_t^{(n)}\right|_{t=0}$ is

$$
L_A=\sum_j\bigl(2a_jK_{A_j}+2b_jK_{A_j^\ast}\bigr). \tag{80.2}
$$

Up to a scalar sign on each normalized generator, Wu's $\gamma_j$ is
$\sqrt{\mu_j^2+\mu_j^{-2}}\,e_j^\ast\prod_{k<j,\ \varepsilon_{jk}=-1}Z_k$.
Let

$$
W|x_1,\ldots,x_n\rangle
=(-1)^{\sum_{j<k,\ \varepsilon_{jk}=-1}x_jx_k}|x_1,\ldots,x_n\rangle.
\tag{80.3}
$$

Then $W=W^\ast=W^{-1}$, $WD=DW$, $WA_jW=J_j$, and conjugation by $W$ transports (80.2) to the same formula with jumps $J_j$. It preserves the physical deficit in Wu (3.54) with its original Gibbs reference. The results below hold separately in either gauge, with that gauge's parity supports and actual normalized density.

Proof. For one site the negative derivative of Wu (3.26) is $2a_1K_e+2b_1K_{e^\ast}$. For the induction step, move Wu's last factor, written first in the source, to increasing order. The source's controlled unitary from (3.24) becomes

$$
W_n=I\otimes|0\rangle\langle0|+u_n\otimes|1\rangle\langle1|.
$$

In (3.22), $u_n$ is the product of $1-2(\mu_k^2+\mu_k^{-2})^{-1}\gamma_k^\ast\gamma_k$ over earlier negative neighbors. Here the normalized $\gamma_k^\ast\gamma_k$ is $Q_k=|0\rangle\langle0|_k$, so each factor is $1-2Q_k=-Z_k$. Thus $u_n$ is the product of the corresponding $Z_k$ times the scalar sign $(-1)^{\#\{k<n:\varepsilon_{kn}=-1\}}$. This scalar accounts for the harmless site sign in the displayed normalized $\gamma_n$; it cancels in conjugations and dissipators.

An earlier $A_j^{(n-1)}$ has its only off-diagonal factor at $j$ and otherwise has factors $Z$ or $I$. Consequently $u_nA_j^{(n-1)}u_n=\varepsilon_{jn}A_j^{(n-1)}$. Conjugating its extension by $W_n$ gives

$$
W_n(A_j^{(n-1)}\otimes I)W_n
=A_j^{(n-1)}\otimes\bigl(|0\rangle\langle0|+\varepsilon_{jn}|1\rangle\langle1|\bigr).
$$

Conjugation of a dissipator conjugates its jump. The negative derivative of $S_tT_t$ in (3.27) is the sum of the conjugated previous generator and the independent last-site generator from (3.26). This adds $Z_n$ to each earlier negative-neighbor jump and leaves the last jump $e_n$, proving (80.2) by induction.

One can independently verify the identification on Wu's ordered Wick basis. For $k\ne j$, both $A_j$ and $A_j^\ast$ commute with $\gamma_k$ and $\gamma_k^\ast$: for $k<j$ their supports are disjoint, while a negative pair with $k>j$ supplies two anticommutation signs, at $j$ and $k$, which cancel. The $j$-th dissipator has eigenvalues $0,1,1,2$ on $I,e_j,e_j^\ast,Q_j-a_jI$, respectively, by direct two-by-two multiplication. All other factors of an ordered Wick word factor out of this dissipator. Hence (80.2) multiplies the word by its degree, which is Wu's positive Wick generator.

Finally, changing $x_j$ from one to zero in (80.3) gives

$$
We_jW=e_j\prod_{k\ne j,\ \varepsilon_{jk}=-1}Z_k,
\qquad WA_jW=J_j.
$$

The diagonal $W$ commutes with $D$, every occupation projection, all powers of $D$, and the reference logarithm. Functional calculus and trace invariance therefore transport the entire weighted energy and entropy, not merely the jumps. Ordinary reduced density matrices need not be preserved by this change of gauge; they must be computed from the density in the gauge being used. $\square$

## 81. Exact all-phase physical one-site quadratic

**Definition 81.1 (normalized physical deficit).** For the data of §80 and real $s>1$, put

$$
\begin{aligned}
s'&=s/(s-1),&t_j&=e^{\beta_j/s},&c_j&=\frac{ss'}{2(1+t_j^s)},\\
\alpha=A_s(\beta)&=\frac{ss'\sinh(\beta/(2s))\sinh(\beta/(2s'))}
{\beta\sinh(\beta/2)},& A_s(0)&=\tfrac12.
\end{aligned} \tag{81.1}
$$

For nonzero physical $X\ge0$ set $G=D^{1/(2s)}$, $T=\operatorname{Tr}(GXG)^s$, and $R=(GXG)^s/T$. Write $C_j$ for the chosen jump, either $A_j$ for every site or $J_j$ for every site, and $Q_j=I-C_j^\ast C_j$. The normalized deficit and energy are

$$
\begin{aligned}
F(R)&=\sum_jE_j(R)-\alpha D_{\rm rel}(R\Vert D),\\
E_j(R)&=c_j[1+(t_j^s-1)\operatorname{Tr}(RQ_j)]\\
&\quad-c_jt_j^{s-1}\operatorname{Tr}(R^{1-1/s}C_jR^{1/s}C_j^\ast)
-c_jt_j\operatorname{Tr}(R^{1/s}C_jR^{1-1/s}C_j^\ast),\\
D_{\rm rel}(R\Vert D)&=\operatorname{Tr}R(\log R-\log D),
\end{aligned} \tag{81.2}
$$

with $0\log0=0$. The original homogeneous deficit is $TF(R)$. Every trace-one $R\ge0$ arises from $X=G^{-1}R^{1/s}G^{-1}$ at $T=1$. The entropy in (81.2) retains all Gibbs and normalization terms.

**Theorem 81.2 (complex Gram and spectator parity quadratic).** Fix any site $i$ and any complex density $R\ge0$ of any rank. For a unitary $V$ at site $i$ let $U=V_i$ and $R_V=URU^\ast$. Use Pauli matrices $\sigma_1,\sigma_2,\sigma_3=Z$, with $e=(\sigma_1+i\sigma_2)/2$, and define $m_k=\operatorname{Tr}(R\sigma_k^{(i)})$. If $V^\ast ZV=\nu\cdot\sigma$, then every $\nu\in S^2$ occurs and

$$
x_i(\nu)=\operatorname{Tr}(R_VQ_i)=\tfrac12(1+m\cdot\nu).
\tag{81.3}
$$

Define a positive sesquilinear form, linear in its first argument, by

$$
H_j(B,C)=c_jt_j^{s-1}\operatorname{Tr}(R^{1-1/s}BR^{1/s}C^\ast)
+c_jt_j\operatorname{Tr}(R^{1/s}BR^{1-1/s}C^\ast).
\tag{81.4}
$$

Write $C_i=e_iP_i$, where $P_i$ is its parity on other sites, and put

$$
\begin{aligned}
G_i^{(k)}&=\sigma_k^{(i)}P_i,&
(S_i)_{kl}&=\operatorname{Re}H_i(G_i^{(k)},G_i^{(l)}),\\
(I_i)_{kl}&=\operatorname{Im}H_i(G_i^{(k)},G_i^{(l)}),&
a_i^{\rm im}&=((I_i)_{23},(I_i)_{31},(I_i)_{12}).
\end{aligned}
$$

For each $j\ne i$ whose parity string contains $Z_i$, let $C_j^{(k)}$ replace that $Z_i$ by $\sigma_k^{(i)}$ and let $(S_{j|i})_{kl}=\operatorname{Re}H_j(C_j^{(k)},C_j^{(l)})$. These real Gram matrices are positive semidefinite. The exact deficit is the real three-dimensional quadratic

$$
\begin{aligned}
F(R_V)&=\kappa+h^\top\nu+\nu^\top B\nu,\\
h&=\tfrac12\bigl[(c_i(t_i^s-1)-\alpha\beta_i)m-a_i^{\rm im}\bigr],\\
B&=\tfrac14S_i-\sum_{j\ne i:\ Z_i\text{ in the parity of }C_j}S_{j|i}.
\end{aligned} \tag{81.5}
$$

The constant is fixed uniquely by evaluating (81.2) at the unrotated direction $\nu=e_3$. These formulas require no division by any joint or marginal eigenvalue. At mass $T$ the corresponding physical input is $G^{-1}(TR_V)^{1/s}G^{-1}$ and the entire deficit is multiplied by $T$.

Proof. Expanding the weighted energy in a spectral basis of $GXG$, the directed cell from root $v$ to root $u$ is

$$
c_j[(t_ju)^s+v^s-(t_ju)^{s-1}v-t_juv^{s-1}].
$$

This is the calculation of Lemma 3.2 in [the all-real repeated-middle volume](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#3-coefficient-order-and-directed-cell-formula). Its row and column sums use $C_jC_j^\ast=Q_j$ and $C_j^\ast C_j=I-Q_j$, giving (81.2); homogeneity gives the factor $T$. Both mixed traces in (81.4) at $B=C$ are squared Hilbert–Schmidt norms with positive coefficients. Thus $H_j$ is Hermitian positive and its real Gram matrix is real positive semidefinite, while its imaginary Gram matrix is skew-symmetric.

Let $p,q,\nu$ be the real orthonormal Pauli frame under $V^\ast(\cdot)V$, oriented by $p\times q=\nu$. Pullback gives $U^\ast C_iU=(p\cdot G_i+iq\cdot G_i)/2$, so the linear-first convention yields

$$
\begin{aligned}
H_i(U^\ast C_iU,U^\ast C_iU)
&=\tfrac14\bigl(p^\top S_ip+q^\top S_iq+2p^\top I_iq\bigr)\\
&=\tfrac14[\operatorname{tr}S_i-\nu^\top S_i\nu+2a_i^{\rm im}\cdot\nu].
\end{aligned} \tag{81.6}
$$

Here $pp^\top+qq^\top=I-\nu\nu^\top$ and $p^\top I_iq=a_i^{\rm im}\cdot(p\times q)$. Frames with the same $\nu$ differ by a rotation of $p,q$ and hence by a scalar phase on the pulled-back lowering jump. The form at equal arguments is invariant under this phase. Thus the entire physical energy depends only on $\nu$, although the density orbit itself may have additional invariances.

For a spectator jump containing $Z_i$, its pullback is $\sum_k\nu_kC_j^{(k)}$, and its nonlinear term is exactly $\nu^\top S_{j|i}\nu$. Every other spectator jump and every occupation term at $j\ne i$ is unchanged. The intrinsic entropy is unitary invariant. The $i$-th Gibbs contribution to $D_{\rm rel}$ is $\log(1+e^{\beta_i})-\beta_i(1-x_i)$; its varying part is $\beta_i m\cdot\nu/2$. Combining it with the linear energy and (81.6) proves (81.5). In the forward warm-first two-CAR gauge, a cold-site rotation leaves the warm jump unchanged; a warm-site rotation includes the cold spectator parity quadratic. Both cases are covered.

The calculation is direct for faithful $R$. For a singular density use $(R+\epsilon I)/(1+2^n\epsilon)$ and pass to the limit: all positive powers in the mixed traces are continuous, as is $\operatorname{Tr}R\log R$. Equivalently the finite spectral cell identity itself holds at zero roots. This preserves every rank, repeated spectrum and phase. $\square$

## 82. Complete sphere minimum and exact positivity certificate

**Theorem 82.1 (full sphere, regular and singular cases).** For any real symmetric $B\in\mathbb R^{d\times d}$, real $h\in\mathbb R^d$ and real $\kappa$, with $d\ge2$, let $f(\nu)=\kappa+h^\top\nu+\nu^\top B\nu$ on $\|\nu\|=1$. Write $\lambda_{\min}=\lambda_{\min}(B)$.
For $\mu\le\lambda_{\min}$ put $M=B-\mu I$. When $h\in\operatorname{ran}M$,

$$
f(\nu)=\kappa+\mu-\tfrac14h^\top M^\dagger h
+(\nu+\tfrac12M^\dagger h)^\top M(\nu+\tfrac12M^\dagger h).
\tag{82.1}
$$

If $h$ has a nonzero component in the lowest eigenspace, or if it is orthogonal to that eigenspace but $\|(B-\lambda_{\min}I)^\dagger h/2\|>1$, there is a unique $\mu<\lambda_{\min}$ with $\|(B-\mu I)^{-1}h/2\|=1$. The unique minimizer is $-(B-\mu I)^{-1}h/2$. Otherwise use $\mu=\lambda_{\min}$; all minimizers are

$$
-\tfrac12M^\dagger h+z,
\qquad z\in\ker M,
\qquad\|z\|^2=1-\|M^\dagger h/2\|^2.
\tag{82.2}
$$

In each case the minimum is $\kappa+\mu-h^\top M^\dagger h/4$. For the distinct eigenvalues $\lambda_\ell$ and spectral projections $P_\ell$, the regular multiplier is the unique root on $(-\infty,\lambda_{\min})$ of

$$
\sum_\ell\|P_\ell h\|^2\prod_{k\ne\ell}(\lambda_k-\mu)^2
=4\prod_k(\lambda_k-\mu)^2.
\tag{82.3}
$$

The polynomial has degree at most six when $d=3$, and at most four when $d=2$. Its cleared form is used only away from the poles. For every real $\eta$, the condition $f\ge\eta$ on the whole sphere is equivalent to existence of real $\mu$ such that

$$
\begin{pmatrix}
B-\mu I&h/2\\h^\top/2&\kappa+\mu-\eta
\end{pmatrix}\succeq0.
\tag{82.4}
$$

Consequently the physical quadratic (81.5) has an exact four-dimensional positivity certificate, independently of the number of signed modes.

Proof. Complete the square to obtain (82.1). On $(-\infty,\lambda_{\min})$, for $h\ne0$, the norm of $(B-\mu I)^{-1}h/2$ increases strictly from zero. At the upper endpoint it diverges if $h$ meets the lowest eigenspace, and otherwise tends to $\|(B-\lambda_{\min}I)^\dagger h/2\|$. This proves existence and uniqueness exactly in the stated regular cases. The resulting vector attains equality in (82.1). In the remaining cases $h$ is in the range at the endpoint and the orthogonal kernel component supplies exactly the missing norm; (82.2) exhausts equality. This includes $h=0$, scalar $B$, repeated eigenvalues and the equality threshold of norm one. Spectral resolution of the norm equation gives (82.3).

If (82.4) holds, testing its quadratic form on $(\nu,1)$ proves $f(\nu)\ge\eta$. Conversely use the optimizing $\mu$ just constructed. The range condition holds, and Schur completion makes (82.4) equivalent to $\kappa+\mu-\eta-h^\top M^\dagger h/4\ge0$, precisely the asserted minimum bound. Taking $\eta>0$ certifies strict positivity. $\square$

## 83. Closed occupation slabs and all stationary pole families

**Theorem 83.1 (exact constrained physical minimum).** For the quadratic and Bloch vector of Theorem 81.2, impose any closed occupation slab $a\le x_i\le b$, $a\le b$. If $m=0$, occupation is constantly $1/2$: reject the slab if it excludes $1/2$, and otherwise use Theorem 82.1. If $m\ne0$, first intersect $[a,b]$ with $[(1-\|m\|)/2,(1+\|m\|)/2]$ and reject an empty intersection.

For each endpoint $x$ of this intersection put $u=m/\|m\|$, $z=(2x-1)/\|m\|$, and choose an isometry $W_0:\mathbb R^2\to u^\perp$. If $|z|=1$ the slice is the single point $zu$. Otherwise its exact parameterization and quadratic are

$$
\begin{aligned}
\nu&=zu+\sqrt{1-z^2}\,W_0v,&\|v\|&=1,\\
B_z&=(1-z^2)W_0^\top BW_0,\\
h_z&=\sqrt{1-z^2}\,W_0^\top(h+2zBu),\\
\kappa_z&=\kappa+zh^\top u+z^2u^\top Bu.
\end{aligned} \tag{83.1}
$$

Use the dimension-two form of Theorem 82.1 to obtain the exact slice minimum, including its quartic and three-dimensional certificate. For a point slab this completes the computation. For an intersection of positive length also retain every admitted stationary value of the sphere quadratic, as follows.

Off the eigenvalue poles, enumerate every real root of (82.3), form its literal vector $\nu=-(B-\mu I)^{-1}h/2$, check its norm and occupation, and retain it if admitted. At a pole $\mu=\lambda_\ell$ a stationary family exists exactly when

$$
h\perp\ker(B-\mu I),\qquad
\nu_0=-\tfrac12(B-\mu I)^\dagger h,\qquad \|\nu_0\|\le1.
\tag{83.2}
$$

It consists of all $\nu_0+z_0$ with $z_0\in\ker(B-\mu I)$ and $\|z_0\|^2=1-\|\nu_0\|^2$. Every point has the same value
$\kappa+\mu-h^\top(B-\mu I)^\dagger h/4$.
Set $r=\sqrt{1-\|\nu_0\|^2}$ and $P=P_\ell$. If $r=0$ or $Pm=0$, occupation on this family is constant. If the kernel has dimension one, the possible $m\cdot\nu$ are exactly the two values $m\cdot\nu_0\pm r\|Pm\|$. If it has dimension at least two, every value in the closed interval between those endpoints occurs. Retain the common value exactly when the family meets the slab.

The smallest retained value, including the endpoint slices, is the exact constrained physical deficit minimum. This construction includes joint rank loss, repeated eigenvalues, both slab endpoints and every phase, without assuming an endpoint minimum.

Proof. Equation (81.3) gives the attainable interval and (83.1) parameterizes its full latitude circles. Substitution into (81.5) gives the displayed circle quadratic, to which Theorem 82.1 applies. At a stationary point in the strict interior of a slab, Lagrange multipliers for the sphere give $(B-\mu I)\nu=-h/2$. Invertibility gives the nonpole enumeration and (82.3). At a pole this linear equation is soluble precisely under the range condition in (83.2); orthogonality of range and kernel then gives the norm condition and full kernel sphere. Completing the square algebraically as in (82.1), even when $B-\mu I$ is indefinite, gives the common value.

Projecting $m$ onto the kernel proves the stated occupation test. A one-dimensional sphere of free directions has two points, while a sphere in a kernel of dimension at least two has all projected values between the extrema. Finally, a nonempty closed slab on the sphere is compact. Its minimum either lies on a boundary latitude, already solved, or is an interior stationary point, already enumerated. This proves completeness and covers clamping, point slabs and singular stationary families. $\square$

## 84. Physical Gibbs witness for the imaginary Gram term

**Proposition 84.1 (a real-only Gram reconstruction is incorrect).** In the forward warm-first two-CAR gauge take $s=3$, any finite warm temperature, cold root odds $t>1$, $R=D$, and $i=c$. Let $a=(1+t^3)^{-1}$ and $c_c=9/[4(1+t^3)]$. The actual unrotated physical deficit is zero, while deleting only the imaginary Gram term from (81.6), keeping the actual occupations, entropy and all other terms, gives the strictly negative value

$$
\tfrac12(I_c)_{12}=-\tfrac12c_ca\,t^2(t-1)^2<0.
\tag{84.1}
$$

Proof. The literal cold jump is $Z\otimes e$. Its warm parity commutes with the warm Gibbs factor and squares to identity. Direct two-by-two traces therefore give

$$
\begin{aligned}
H_c(Z\otimes e,Z\otimes e)&=2c_cat^3,\\
H_c(Z\otimes e^\ast,Z\otimes e^\ast)&=c_ca(t^4+t^2),
\end{aligned}
$$

and the mixed term vanishes. Since $\sigma_2=-i(e-e^\ast)$ and the form is linear first,

$$
(I_c)_{12}=c_ca(2t^3-t^4-t^2)=-c_cat^2(t-1)^2.
$$

At the physical Gibbs density every directed cell has its detailed-balance root ratio, so its energy is zero; its relative entropy is also zero. In the direction $\nu=e_3$, deleting the $2a_c^{\rm im}\cdot\nu$ contribution changes the reconstructed deficit by $(I_c)_{12}/2$, proving (84.1). This is a counterexample to that reconstruction, not a negative-deficit example for Wu's actual inequality. It applies to faithful equal-cap or unequal-cap data. $\square$

## 85. Exact block-product parity penalty and a many-mode class

**Theorem 85.1 (block-product identity and equality condition).** Keep the signed data, real exponent and chosen gauge of §§80–81. Partition the sites into tensor blocks $\Lambda$ and assume $R=\bigotimes_\Lambda R_\Lambda$ for arbitrary complex trace-one $R_\Lambda\ge0$, including singular factors. For the jump at $j\in\Lambda$, split $C_j$ into its internal jump $C_j^\Lambda$ and the Hermitian parity unitaries $W_{j,\Gamma}$ on other blocks. Put $\theta=1/s$ and

$$
f_\theta(A,W)=\operatorname{Tr}(A^\theta WA^{1-\theta}W),
\qquad P_j=\prod_{\Gamma\ne\Lambda}f_\theta(R_\Gamma,W_{j,\Gamma}).
\tag{85.1}
$$

For a density $A$ and Hermitian unitary $W$, $f_\theta=f_{1-\theta}$, $0\le f_\theta\le1$, and $f_\theta=1$ exactly when $[A,W]=0$. Let $B_j\ge0$ be the sum of the two nonlinear terms from (81.2) computed on $R_\Lambda$ with $C_j^\Lambda$, with their same positive coefficients $c_jt_j^{s-1}$ and $c_jt_j$. Then

$$
F(R)=\sum_\Lambda F_\Lambda(R_\Lambda;\alpha)+\sum_jB_j(1-P_j).
\tag{85.2}
$$

Each block uses its induced signs, actual temperatures and the common global coefficient $\alpha$. Equality on dropping the last nonnegative sum holds exactly when every external $W_{j,\Gamma}$ commutes with $R_\Gamma$ for each $j$ with $B_j>0$; a zero $B_j$ imposes no such condition. The identity at arbitrary original mass is multiplied by $T$.

Proof. In an eigenbasis of $A$, with eigenvalues $x_k\ge0$,

$$
f_\theta(A,W)=\sum_{k,l}x_k^\theta x_l^{1-\theta}|W_{kl}|^2.
$$

Hermiticity gives the symmetry under $\theta\leftrightarrow1-\theta$ and nonnegativity is immediate. The matrix $|W_{kl}|^2$ is bistochastic. Apply Young's scalar bound $x_k^\theta x_l^{1-\theta}\le\theta x_k+(1-\theta)x_l$ and sum to obtain $f_\theta\le1$. Scalar equality holds exactly when $x_k=x_l$ at every nonzero $W_{kl}$, including zero eigenvalues, which is precisely commutation.

Functional calculus on tensor products and trace factorization multiply each directed nonlinear term at $j$ by the same $P_j$, by the symmetry just proved. Its linear occupation term is the internal one, because every other factor has trace one. Relative entropy to the product reference adds, including at rank loss. Substitution in (81.2) proves (85.2). Since every factor is in $[0,1]$, $P_j=1$ exactly when each factor equals one. This proves the equality condition. The normalized physical input is itself the corresponding tensor product, up to the scalar $T^{1/s}$, because $D$ is a product. $\square$

**Corollary 85.2 (products of one-site and repeated-middle CAR blocks).** Suppose every block is either a singleton or a two-site negative-sign CAR pair whose $R_\Lambda^{1/s}$ has repeated middle roots, namely a positive scalar multiple of $U\operatorname{diag}(m,n,n,1)U^\ast$ with $0\le m\le n\le1$ and arbitrary complex $U\in U(4)$. Then Wu (3.54) holds for this product class, for any number of sites, all signs between distinct blocks, every finite unequal temperature and every real $s>1$.

Proof. Wu v1 Theorem 3.1 gives the singleton inequality at its actual cap, with the source basis interchange described in the proof of Lemma 4.3 of [the all-real repeated-middle volume](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#4-exact-repeated-middle-decomposition). For each pair use that volume's **Theorem 4.4**, which permits arbitrary complex eigenvectors, all endpoint ties and singular cases. If the colder site comes first in a pair, swap its factors and apply the pair controlled-phase gauge to reach the inherited warm-first convention. These operations transport the Gibbs reference and preserve the repeated-root property; Theorem 4.4 permits every complex eigenframe. The gauge change inside a block is a unitary commuting with its Gibbs density and does not change its roots. Lemma 3.1 there proves that $A_s$ decreases with the cap, so replacing each block's own cap coefficient by the common $\alpha=A_s(\beta)$ preserves its inequality, since relative entropy is nonnegative. Equation (85.2) then adds the nonnegative cross-block parity penalties. Continuity includes all singular factors. This statement concerns products in the declared gauge; changing gauge can change product membership. $\square$

## 86. Sharp local Gibbs constant within a fixed singleton product class

**Theorem 86.1 (all signs and temperatures, exact product tangent rate).** Use the forward-string gauge $J_j$ of §80, real $s>1$, and smooth product density curves $R(t)=\bigotimes_iR_i(t)$ through $D$ with nonzero first direction. Define

$$
\begin{aligned}
\mathcal L(a,b)&=\frac{\log a-\log b}{a-b},&\mathcal L(a,a)&=1/a,\\
M_\theta(a,b)&=\frac{(a^\theta-b^\theta)(a^{1-\theta}-b^{1-\theta})}{(a-b)^2},
&M_\theta(a,a)&=\theta(1-\theta)/a,
\end{aligned} \tag{86.1}
$$

where $\theta=1/s$. The infimum of the limiting ratio of the actual energy $\sum_jE_j(R(t))$ to $D_{\rm rel}(R(t)\Vert D)$ is exactly

$$
\min\left\{1,\ \min_i\left[
A_s(\beta_i)+\frac{4M_\theta(a_i,b_i)}{\mathcal L(a_i,b_i)}
\sum_{j>i,\ \varepsilon_{ij}=-1}2c_jb_j\right]\right\}.
\tag{86.2}
$$

Each candidate is attained by a diagonal or single-site off-diagonal faithful path. For the backward-string gauge replace $j>i$ by $j<i$. This is a local result within the specified product class, with arbitrary signs, site order and finite temperatures, including $\beta_i=0$.

Proof. Write the derivative at site $i$ as

$$
X_i=\begin{pmatrix}a_ix_i&z_i\\\overline z_i&b_iy_i\end{pmatrix},
\qquad a_ix_i+b_iy_i=0.
$$

The Fréchet log Hessian gives the local entropy coefficient

$$
D_i^{\rm diag}=\tfrac12(a_ix_i^2+b_iy_i^2),
\qquad D_i^{\rm off}=\mathcal L(a_i,b_i)|z_i|^2.
\tag{86.3}
$$

The diagonal and off-diagonal local energy-to-entropy ratios are $1$ and $A_s(\beta_i)$, respectively. To check the latter in the source normalization, let the weighted physical variable be $M(t)=d_i^{1/s}+tH$, with $d_i^{1/s}=\operatorname{diag}(u,v)$ and off-diagonal $H$. The generator sends the physical off-diagonal perturbation $d_i^{-1/(2s)}Hd_i^{-1/(2s)}$ to itself. The energy coefficient is therefore

$$
\frac{ss'}2|H_{01}|^2\frac{u^{s-1}-v^{s-1}}{u-v}.
$$

The derivative of the normalized density has entry $H_{01}(a_i-b_i)/(u-v)$ and zero mass derivative. Dividing by its entropy coefficient gives

$$
\frac{ss'}2\frac{(u-v)(u^{s-1}-v^{s-1})}
{(a_i-b_i)(\log a_i-\log b_i)}=A_s(\beta_i).
\tag{86.4}
$$

All divided differences extend at equality. For a diagonal physical perturbation $I+t\operatorname{diag}(w_i)$ with zero $d_i$-mean, the generator is twice the direction and the normalized density derivative is $sd_i\operatorname{diag}(w_i)$. Its entropy and energy coefficients both equal $s^2\operatorname{Tr}(d_i\operatorname{diag}(w_i)^2)/2$. Diagonal unitary symmetry makes diagonal and off-diagonal directions orthogonal to second order. Both energy and relative entropy to $D$ are stationary at Gibbs, so their Hessians depend only on the first direction, including after the mass-one rescaling. This proves the ratios for the original density paths.

For a spectator parity $Z$ the exact leading loss is

$$
1-f_\theta(R_i(t),Z)=4t^2|z_i|^2M_\theta(a_i,b_i)+o(t^2).
\tag{86.5}
$$

Indeed in an eigenbasis of $R_i(t)$, the difference from one is $|Z_{+-}|^2(\lambda_+^\theta-\lambda_-^\theta)(\lambda_+^{1-\theta}-\lambda_-^{1-\theta})$. The squared matrix entry is $4|(R_i(t))_{01}|^2/(\lambda_+-\lambda_-)^2$, by spectral projections or the Bloch formula. Their product has the continuous divided-difference limit (86.1), also through coincident eigenvalues.

At Gibbs the internal nonlinear term in Theorem 85.1 is $B_j^0=2c_jb_j$, because $t_j^sa_j=b_j$. Products of the factors in (85.1) and (86.5) show that the extra energy coefficient in (85.2) is exactly

$$
\sum_i4|z_i|^2M_\theta(a_i,b_i)
\sum_{j>i,\ \varepsilon_{ij}=-1}2c_jb_j.
\tag{86.6}
$$

Product entropy has coefficient $\sum_i(D_i^{\rm diag}+D_i^{\rm off})>0$ for every nonzero tangent. The ratio is a weighted average of the candidates in (86.2), proving its lower bound. A nonzero diagonal path or an off-diagonal path localized at a minimizing site attains the appropriate candidate. Since $D$ is faithful, sufficiently small such perturbations are actual faithful densities. This proves sharpness and the reversed support rule for $A_j$. $\square$

**Corollary 86.2 (a strict product restriction and a physical degree-one witness).** Let $\beta=\max_j\beta_j$. In the forward gauge (86.2) equals $A_s(\beta)$ if a coldest site has no outgoing negative edge to a later site. If every coldest site has such an edge, (86.2) is strictly larger than $A_s(\beta)$. Nevertheless an actual unrestricted, generally parity-dressed Gibbs tangent attains the energy-to-entropy ratio $A_s(\beta)$. At $s=3$, two CAR sites in the fixed order $\beta_1=3\log16$, $\beta_2=3\log2$ give a strict product gap.

Proof. Every added summand is nonnegative and is strictly positive when an outgoing negative edge exists; $M_\theta$ and $\mathcal L$ are positive for finite positive Gibbs eigenvalues. The cap monotonicity of inherited Lemma 3.1 is strict, and $A_s(\beta)\le1/2<1$. This proves both alternatives of (86.2).

The unrestricted tangent assertion is inherited from [§16 of the all-real repeated-middle volume](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#16-the-exact-sharp-local-time-for-positive-inputs) and [§24 of the rank-two and unequal-temperature volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#24-uniform-transverse-stability-below-two-in-the-finite-signed-spin-system). The following calculation specifies its witness in the present gauge. Choose a coldest site in Wu's original Wick realization and the physical observable perturbation $I+t(\gamma_i+\gamma_i^\ast)/\sqrt{\mu_i^2+\mu_i^{-2}}$. Transport it by $W$ for the forward gauge. Its generator eigenvalue is one, and its nonzero entries join only two occupations at site $i$, with a parity sign depending on spectator occupations. On each such two-dimensional pair the calculation (86.4) applies, with the spectator Gibbs mass multiplying numerator and denominator equally. Summing gives $A_s(\beta)$, and small perturbations remain positive. This exhibits an attained unrestricted tangent ratio without asserting an all-density inequality. Product membership can be lost under $W$; the explicit two-site order has its only coldest site in a later negative parity string, giving the stated gap. $\square$

## 87. Sources, independent evidence and remaining scope

The all-phase quadratic, full sphere and closed slab solvers, imaginary-Gram Gibbs witness, block-product identity and exact product tangent rate are repository-derived mathematical contributions. Wu's source supplies the finite signed-spin model, its recursive occupation identification, its semigroup and the one-qubit theorem; it does not assert these new optimization formulas. The inherited [all-real repeated-middle volume](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md), especially Lemmas 3.1–3.2 and Theorem 4.4, supplies the directed-cell and pair inequalities used above. This batch extends the physical fixed-phase orbit treatment in §§77–79 rather than replacing its accepted conclusions. No priority claim beyond these specified derivations is made.

The supplied mathematical author inputs are [proof.txt](../../wu-phase-complete-orbit-20261205/proof.txt) and [product-parity.txt](../../wu-phase-complete-orbit-20261205/product-parity.txt), dated 5 December 2026. The [Pro oracle audit](../../wu-phase-complete-orbit-20261205/oracle-audit.txt), through `oracle/chrono-chatgpt-pro-pool`, checked the physical and optimization formulas and requested explicit source recursion; Theorem 80.2 supplies that recursion, including the constant signs and positive-generator convention. The separate [Codex audit](../../wu-phase-complete-orbit-20261205/audit-report.txt) requests two literal/expository corrections to the unmodified author inputs: $I-2Q=-Z$ in the source recursion, and stationarity of relative rather than intrinsic entropy. Theorem 80.2 and the proof of Theorem 86.1 explicitly incorporate those corrections. Corollaries 85.2 and 86.2 also incorporate its pair-order clarification and inherited tangent citations. The audit finds the remaining declared physical and optimization quantifiers sound; it does not certify the unrestricted conjecture. Its [independent checker](../../wu-phase-complete-orbit-20261205/independent-check.py) and [result](../../wu-phase-complete-orbit-20261205/independent-check-results.json) add 64 exact product identities and a symbolic Gram check. Its 64 local-ratio numerical cases are diagnostic evidence, not rigorous universal bounds. The publication editor applied the checked-in `theory-volume-template` and `codex-theory-ingest` skills to these supplied proofs. The audit is independent evidence, not a replacement for the proofs.

The retained exact author scripts [replay.py](../../wu-phase-complete-orbit-20261205/replay.py) and [product-replay.py](../../wu-phase-complete-orbit-20261205/product-replay.py), with their [orbit output](../../wu-phase-complete-orbit-20261205/replay-output.txt) and [product output](../../wu-phase-complete-orbit-20261205/product-replay-output.txt), check rational complex matrices symbolically in SymPy. The first checks all eight three-mode sign patterns, all 64 ordered Wick words for each pattern, both gauges and all three choices of rotated site. The second checks both directed nonlinear gains in an interleaved complex mixed block for all eight sign patterns. These finite exact replays substantiate the formulas at the stated cases; the universal quantifiers and complete optimizer enumeration rest on the proofs above. The versioned Wu HTML reread has SHA-256 `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.

This contribution is under the repository's [Apache-2.0 license](../../../../LICENSE); supplied author artifacts retain their provenance. Wu's article retains its own [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). Its extracted text is not republished here. The existing formalization discussion is [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256). Precise future Lean candidates are the signed generator/gauge identities, the complex Gram quadratic, the sphere certificate and singular slab enumeration, the product parity identity and its repeated-middle application, and the product Gibbs Hessian formula. They require their stated hypotheses and actual signed jumps; no new Lean proof or frozen declaration is claimed.

For a supplied density these results compute the exact minimum on its declared one-site orbit and characterize whether that orbit has a specified deficit floor. They do not prove that every remaining orbit has nonnegative deficit. Wu's all-density finite signed-spin inequality (3.54) and time-contraction conjecture (3.53) remain open. The block class is a product class in a fixed gauge; neither its convex hull nor arbitrary entangled inputs are covered by the product argument. The sharp product tangent constant is local at Gibbs, rather than a global constant for all product densities. Existing outstanding atoms remain outstanding.

## 追加锚（本行以下为增补区）

## 88. Physical source eigenwords and exact product-tangent propagation

This addition follows §§80–87 and Theory revision `2e7b80a69c02fda6ab6e1e69238b9a70686ef997`. It proves the exact infimum of contraction times near the scalar identity for positive tensor products in a fixed occupation gauge, gives exact endpoint obstructions, extends the time formula to arbitrary physical block products, and identifies the slope with the Gibbs constant of Theorem 86.1. Existing manuscript statements retain their scope and numbering. Throughout, Wu means *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1, especially (3.20)–(3.27), (3.53)–(3.55) and Conjecture 3.14.

**Definition 88.1 (normalized product-observable problem).** Fix $n\ge1$, symmetric signs $\varepsilon_{ij}\in\{-1,1\}$ for $i\ne j$, and finite $\beta_i\ge0$. Put

$$
\begin{aligned}
e&=|0\rangle\langle1|,&Z&=\operatorname{diag}(1,-1),&Q_i&=(I+Z_i)/2,\\
a_i&=(1+e^{\beta_i})^{-1},&b_i&=1-a_i,&d_i&=\operatorname{diag}(a_i,b_i),\\
D&=\bigotimes_i d_i,&m_i&=a_i-b_i,&N_i^+&=\{j>i:\varepsilon_{ij}=-1\},\\
J_k&=e_k\prod_{\ell<k,\ \varepsilon_{k\ell}=-1}Z_\ell,
&K_C(X)&=\tfrac12(C^\ast CX+XC^\ast C)-C^\ast XC,\\
L_k&=2a_kK_{J_k}+2b_kK_{J_k^\ast},&L&=\sum_kL_k,&P_t&=e^{-tL}.
\end{aligned} \tag{88.1}
$$

These are the actual forward-gauge jumps of §80. In particular $\operatorname{Tr}D=1$ and $\beta_i=|\log(a_i/b_i)|$. For $u>1$ use ordinary trace and the source norm

$$
\|X\|_{u,D}=\left(\operatorname{Tr}\left|D^{1/(2u)}XD^{1/(2u)}\right|^u\right)^{1/u}.
\tag{88.2}
$$

The product domain consists of $X=\bigotimes_iX_i$ with every $X_i>0$ in this gauge. Homogeneity permits $\operatorname{Tr}(DX)=1$ and then $\operatorname{Tr}(d_iX_i)=1$ at every site by rescaling the factors. The output $P_tX$ is evaluated in the full matrix algebra.

**Lemma 88.2 (source identity, each physical jump, and propagated coherence).** For a local Hermitian coherence $C_i(z)=z e_i+\overline z e_i^\ast$ define

$$
U_i=\prod_{j\in N_i^+}Z_j,\qquad K_i=C_i(z)U_i,
\qquad O_S=K_i\prod_{j\in S}(Z_j-m_jI)\quad(S\subseteq N_i^+).
$$

Then, for every physical jump summand separately,

$$
L_kO_S=\bigl(\mathbf1_{\{k=i\}}+2\mathbf1_{\{k\in S\}}\bigr)O_S,
\qquad P_tO_S=e^{-(1+2|S|)t}O_S.
\tag{88.3}
$$

Consequently

$$
\begin{aligned}
P_tC_i(z)&=e^{-t}C_i(z)\prod_{j\in N_i^+}
\left[e^{-2t}I+(1-e^{-2t})m_jZ_j\right],\\
T_i(t)&=e^{-2t}\prod_{j\in N_i^+}
\left[m_j^2+(1-m_j^2)e^{-4t}\right].
\end{aligned} \tag{88.4}
$$

Here $T_i(t)$ is the Gibbs second moment of the full real conditional multiplier in the first line, including $e^{-t}$. A centered local diagonal observable has decay $e^{-2t}$.

Proof. First identify the generator and the degree-one word with the source. Set $\mu_i=e^{\beta_i/4}$, $r_i=\#\{k<i:\varepsilon_{ik}=-1\}$ and $\widehat\gamma_i=\gamma_i/\sqrt{\mu_i^2+\mu_i^{-2}}$. The recursive identification in Wu (3.22), with increasing tensor order, gives

$$
\widehat\gamma_i=(-1)^{r_i}e_i^\ast
\prod_{k<i,\ \varepsilon_{ik}=-1}Z_k.
\tag{88.5}
$$

Indeed $\widehat\gamma_k^\ast\widehat\gamma_k=Q_k$, so the source recursion factor is $I-2Q_k=-Z_k$. The one-site negative derivative of (3.26) is $2a_kK_e+2b_kK_{e^\ast}$, with eigenvalues $0,1,1,2$ on $I,e,e^\ast,Q-a_kI$. To see the many-site jump orientation, write the controlled unitary in (3.24) as $I\otimes Q_n+u_n\otimes(I-Q_n)$ after moving its last site to the end. For an earlier backward-string jump $A_j^{(n-1)}=e_j\prod_{j<k<n,\ \varepsilon_{jk}=-1}Z_k$, the identity $u_nA_j^{(n-1)}u_n=\varepsilon_{jn}A_j^{(n-1)}$ makes its conjugate

$$
A_j^{(n-1)}\otimes\bigl(Q_n+\varepsilon_{jn}(I-Q_n)\bigr).
$$

Differentiating the source product $S_tT_t$ in (3.27) therefore adds $Z_n$ to exactly the earlier negative-neighbor jumps and adds the last jump $e_n$. This is $L_A$ of (80.2). The diagonal unitary

$$
W|x\rangle=(-1)^{\sum_{i<j,\ \varepsilon_{ij}=-1}x_ix_j}|x\rangle
$$

commutes with $D$ and gives $WA_jW=J_j$ and

$$
W\widehat\gamma_iW=(-1)^{r_i}e_i^\ast U_i,
\qquad
K_i=(-1)^{r_i}\left(\overline z\,W\widehat\gamma_iW
+z\,W\widehat\gamma_i^\ast W\right).
\tag{88.6}
$$

Thus the degree-one coherence has a string over later negative neighbors, whereas the physical dissipative jump at $k$ has its string over earlier negative neighbors. Formula (88.6) retains the source scalar sign; it has no effect on a dissipator.

We now verify the stronger identity (88.3) directly, without assuming that arbitrary products of eigenvectors are eigenvectors. For $k<i$, $J_k,J_k^\ast$ have support disjoint from $K_i$. For $k>i$ with $\varepsilon_{ik}=-1$, its letter at $k$ anticommutes with the $Z_k$ in $K_i$, and its $Z_i$ anticommutes with the coherence at $i$. These two signs cancel. For a positive pair all overlaps are diagonal. Hence both $J_k$ and $J_k^\ast$ commute with $K_i$ whenever $k\ne i$. They also commute with every $Z_j$ for $j\ne k$.

A factor commuting with a jump and its adjoint can be pulled through its dissipator on its original side. At $k=i$, all spectator factors commute with both jumps, and the one-site off-diagonal action is the identity; the jump parity squares to $I$. At $k\in S$, pull out $K_i$ and all other spectators, and use

$$
Z_k-m_kI=2(Q_k-a_kI),\qquad L_k(Q_k-a_kI)=2(Q_k-a_kI).
$$

At every other $k$ the entire observable commutes with both jumps, so its summand vanishes. This proves each equality in (88.3) and then their sum and exponential. Expanding each $Z_j=m_jI+(Z_j-m_jI)$ in $C_i(z)=K_iU_i$ and applying (88.3) proves (88.4). Finally,

$$
\operatorname{Tr}d_j\left[e^{-2t}I+(1-e^{-2t})m_jZ_j\right]^2
=m_j^2+(1-m_j^2)e^{-4t}.
$$

Product trace factorization gives $T_i$. The diagonal decay follows from the same centered occupation calculation. $\square$

## 89. Exact local product contraction-time infimum at real exponents

For $u>1$ define

$$
B_\beta(u)=\frac{\sinh((1-1/u)\beta/2)}{\sinh(\beta/(2u))}\quad(\beta>0),
\qquad B_0(u)=u-1.
\tag{89.1}
$$

**Lemma 89.1 (real-exponent sandwiched Hessian, including ties).** Let $D$ be any faithful trace-one diagonal matrix with eigenvalues $\lambda_\alpha$. For centered Hermitian $H$, the expansion of $\log\|I+\eta H\|_{u,D}$ is $\eta^2Q_u(H)+o(\eta^2)$, where

$$
\begin{aligned}
Q_u(H)&=\frac{u-1}{2}\sum_\alpha\lambda_\alpha H_{\alpha\alpha}^2
+\sum_{\alpha<\delta}c_u(\lambda_\alpha,\lambda_\delta)|H_{\alpha\delta}|^2,\\
c_u(a,b)&=(ab)^{1/u}\frac{a^{1-1/u}-b^{1-1/u}}{a^{1/u}-b^{1/u}},
\qquad c_u(a,a)=(u-1)a.
\end{aligned} \tag{89.2}
$$

For binary Gibbs masses $a_i,b_i$ this coefficient is $\sqrt{a_ib_i}B_{\beta_i}(u)$. With a diagonal spectator multiplier $M$, its full coherence contribution is
$\sqrt{a_ib_i}B_{\beta_i}(u)|z|^2\operatorname{Tr}(D_{-i}M^2)$.

Proof. At $I$, the sandwiched matrix is $D^{1/u}$ and its linear increment is $D^{1/(2u)}HD^{1/(2u)}$. The trace second derivative of its $u$-th power is $u$ times the Fréchet derivative of the $(u-1)$-st power paired with that increment. Its diagonal entries give the first term of (89.2); one conjugate off-diagonal pair gives exactly $c_u(a,b)|H_{\alpha\delta}|^2$ after dividing the logarithm by $u$. The trace first derivative is $u\operatorname{Tr}(DH)=0$, so there is no additional logarithmic second-order term. The derivative on a repeated eigenvalue is the scalar derivative, giving the displayed continuous value. All matrix powers are smooth here for every fixed real $u>1$ because $D>0$.

Substituting $b_i/a_i=e^{\beta_i}$ gives the hyperbolic expression. At a fixed spectator eigenline of Gibbs mass $w$, the endpoint masses are $wa_i,wb_i$; homogeneity of $c_u$ multiplies the contribution by $w$. Summing the squared multiplier over those eigenlines proves the spectator formula. This also covers repeated global masses and $\beta_i=0$. $\square$

**Theorem 89.2 (sharp local infimum in the fixed product gauge).** Fix the data (88.1) and $1<p<r<\infty$. Let $t_{\rm prod}$ be the maximum of the unique scalar roots of

$$
e^{-4t}=\frac{p-1}{r-1},\qquad
T_i(t)=\frac{B_{\beta_i}(p)}{B_{\beta_i}(r)}\quad(1\le i\le n).
\tag{89.3}
$$

For every fixed $t>t_{\rm prod}$ there is $\rho_t>0$ such that every positive product observable with

$$
\left\|\frac{X}{\operatorname{Tr}(DX)}-I\right\|_{\rm op}<\rho_t
$$

satisfies $\|P_tX\|_{r,D}\le\|X\|_{p,D}$, strictly for nonscalar $X$. For every fixed $0\le t<t_{\rm prod}$, faithful positive product observables arbitrarily close to $I$ violate this inequality. Hence $t_{\rm prod}$ is the exact infimum of local product contraction times. At $t=t_{\rm prod}$ the quadratic conditions are necessary; an endpoint conclusion requires more than this Hessian.

Proof. The left sides of (89.3) decrease strictly from one to zero. Each right side lies strictly between zero and one, since $B_\beta(u)$ increases strictly with $u>1$. All roots exist, are positive and are unique.

Normalize each factor as in Definition 88.1. Its local coordinate is $X_i=I+A_i+C_i(z_i)$, with $A_i$ diagonal and $\operatorname{Tr}(d_iA_i)=0$. These coordinates describe a neighborhood of $I$ in the normalized positive product class. Conversely a normalized factor is recovered from $X$ by the weighted partial expectation over all other sites. That map is unital and contractive on Hermitian inputs, so $X\to I$ forces each $X_i\to I$.

The product tangent is $H=\sum_i(A_i+C_i(z_i))$. Off-diagonal entries flipping different sites join disjoint pairs of computational eigenlines, and are Hessian orthogonal. They are also orthogonal to diagonal entries. Distinct centered diagonal site changes are orthogonal under the product Gibbs state. Lemma 88.2 preserves all these support facts and gives, by Lemma 89.1,

$$
\begin{aligned}
Q_p(H)-Q_r(P_tH)
&=\sum_i\frac{(p-1)-(r-1)e^{-4t}}2\operatorname{Tr}(d_iA_i^2)\\
&\quad+\sum_i\sqrt{a_ib_i}|z_i|^2
\left[B_{\beta_i}(p)-B_{\beta_i}(r)T_i(t)\right].
\end{aligned} \tag{89.4}
$$

The semigroup is unital and Gibbs preserving: its one-site population rates preserve $d_i$, and all spectator jump parities commute with $D$ and square to $I$. Thus the full differential at $I$ of
$\log\|X\|_{p,D}-\log\|P_tX\|_{r,D}$ is zero, namely $\operatorname{Tr}(DH)-\operatorname{Tr}(DP_tH)=0$. Second-order terms of the product parametrization therefore do not change (89.4).

For $t>t_{\rm prod}$ this quadratic form is positive definite on the normalized product tangent. Taylor's theorem in its finite-dimensional coordinates proves strict positivity in a sufficiently small punctured neighborhood. For $t<t_{\rm prod}$ at least one coefficient is negative. A corresponding perturbation $I+\eta A_i$ or $I+\eta C_i(z_i)$, with identities at the other sites, is an actual faithful positive product for all sufficiently small real $\eta$. Its negative leading coefficient proves a strict violation. Homogeneity restores arbitrary mass and the scalar equality cases. $\square$

## 90. Separation from the unrestricted local threshold

**Proposition 90.1 (exact equality criterion and a dressed witness).** Put $\beta_* =\max_i\beta_i$ and

$$
T_{\rm full}=\frac12\log\frac{B_{\beta_*}(r)}{B_{\beta_*}(p)}.
\tag{90.1}
$$

Then $t_{\rm prod}=T_{\rm full}$ exactly when at least one coldest site $i$, meaning $\beta_i=\beta_*$, has $N_i^+=\varnothing$. Otherwise $t_{\rm prod}<T_{\rm full}$. When equality holds, the inherited [Theorem 16.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#16-the-exact-sharp-local-time-for-positive-inputs) supplies local contraction at the endpoint, strictly away from scalars. When the thresholds differ, every fixed $t$ between them admits a product contraction neighborhood and arbitrarily small unrestricted positive violations.

Proof. For $\beta>0$,

$$
\partial_\beta\log B_\beta(u)=\tfrac12\left[
(1-1/u)\coth((1-1/u)\beta/2)
-(1/u)\coth(\beta/(2u))\right].
$$

The function $x\mapsto x\coth(x\beta/2)$ is strictly increasing for $x>0$. Increasing $u$ increases the first argument and decreases the second, so $B_\beta(r)/B_\beta(p)$ increases strictly with $\beta>0$. At zero it equals $(r-1)/(p-1)$. The diagonal root in (89.3) is therefore strictly smaller than $T_{\rm full}$.

Without spectators, site $i$ has root $\frac12\log(B_{\beta_i}(r)/B_{\beta_i}(p))$. This is strictly below $T_{\rm full}$ unless the site is coldest. Each nonempty $N_i^+$ lowers its root strictly: at every finite positive time its factors $m_j^2+(1-m_j^2)e^{-4t}$ are strictly below one, since $|m_j|<1$. The equality criterion follows.

For a coldest site take $|z|=1$ in $K_i$ of Lemma 88.2. It is a Hermitian unitary, $LK_i=K_i$, and its spectator parity has squared Gibbs average one. Consequently the Hessian coefficient for $I+\eta K_i$ changes sign exactly at (90.1). Below that time it gives faithful positive violations for arbitrarily small $\eta\ne0$. This witness is generally parity dressed and need not be a tensor product. Theorem 89.2 gives product contraction above $t_{\rm prod}$. The inherited theorem applies to the full positive class at $T_{\rm full}$, proving the endpoint assertion when the times coincide. $\square$

For example two negative-sign modes ordered with $\beta_1>\beta_2$ give a strict separation in the forward gauge. In the backward gauge all the results use earlier negative neighbors instead. The diagonal unitary $W$ preserves the full problem and Gibbs norm, but can change tensor-product membership; this is an effective product-gauge restriction.

## 91. Exact fourth polynomial and minimization on a coherence ray

**Proposition 91.1 (complete $(2,4)$ ray criterion).** Fix site $i$ and a Hermitian off-diagonal Pauli direction $\sigma_i$, so $\sigma_i^2=I$. Let $V_i$ denote the real conditional multiplier in (88.4), including $e^{-t}$, and write

$$
M_2=\mathbb E V_i^2=T_i(t),\qquad M_4=\mathbb E V_i^4,
\qquad B=B_{\beta_i}(4),\qquad c=\sqrt{a_ib_i}.
$$

The expectation is over the actual product Gibbs state on the other sites. For $X=I+\delta\sigma_i$, $0<|\delta|\le1$, the exact polynomials are

$$
\begin{aligned}
\|X\|_{2,D}^4&=1+4c\delta^2+4c^2\delta^4,\\
\|P_tX\|_{4,D}^4&=1+4cBM_2\delta^2+2cM_4\delta^4,\\
\|P_tX\|_{4,D}^4-\|X\|_{2,D}^4
&=2c\delta^2\left[2(BM_2-1)+(M_4-2c)\delta^2\right].
\end{aligned} \tag{91.1}
$$

Thus the whole positive ray segment contracts exactly when

$$
2(BM_2-1)+\max\{M_4-2c,0\}\le0.
\tag{91.2}
$$

In particular at quadratic equality $BM_2=1$, every nonzero point contracts, is an equality, or violates according as $M_4<2c$, $M_4=2c$, or $M_4>2c$. The moments at any time are explicitly

$$
M_{2k}=e^{-2kt}\prod_{j\in N_i^+}
\left[a_j\bigl(z+(1-z)m_j\bigr)^{2k}
+b_j\bigl(z-(1-z)m_j\bigr)^{2k}\right],
\quad z=e^{-2t},\quad k=1,2.
\tag{91.3}
$$

Proof. On a spectator eigenline the local sandwiched output has diagonal $x=a_i^{1/4}$, $y=b_i^{1/4}$ and an off-diagonal entry of modulus $|\delta V_i|(a_ib_i)^{1/8}$. Direct multiplication gives

$$
\operatorname{Tr}\begin{pmatrix}x&h\\\overline h&y\end{pmatrix}^{\!4}
=x^4+y^4+4(x^2+xy+y^2)|h|^2+2|h|^4.
$$

Since $B=1+x/y+y/x$, Gibbs averaging gives the output polynomial. The input squared $2$-norm is $1+2c\delta^2$, which gives its fourth power. No higher terms remain. For $q=\delta^2\in(0,1]$, divide the last line of (91.1) by the positive factor $2cq$. Its sign is that of an affine function of $q$. Its supremum on $[0,1]$ is exactly the left side of (91.2), proving the complete ray test, including the rank-deficient endpoints by continuity. Equivalently the minimum divided input-minus-output deficit is $2(1-BM_2)+\min\{2c-M_4,0\}$. Independence of the spectator signs gives (91.3). $\square$

**Proposition 91.2 (one negative neighbor cannot give this ray obstruction).** If $|N_i^+|\le1$, then $M_4\le2M_2^2$. Whenever $BM_2\le1$, every nonzero point of the ray in Proposition 91.1 strictly contracts. Thus an endpoint violation on a single-site pure-coherence ray at $(p,r)=(2,4)$ requires at least two negative spectator neighbors, hence at least three sites.

Proof. With no neighbor the moment ratio is one. With one neighbor let $Y$ be the square of its bracket in (88.4). The difference between the squared values at $Z=+1$ and $Z=-1$ is $4z(1-z)m_j$. The larger value $y_{\max}$ therefore has Gibbs probability $\pi\ge1/2$; in a tie either sign may be selected. Thus

$$
\mathbb E Y^2\le y_{\max}\mathbb E Y,\qquad
\mathbb E Y\ge\pi y_{\max},\qquad
\frac{M_4}{M_2^2}=\frac{\mathbb E Y^2}{(\mathbb E Y)^2}\le\frac1\pi\le2.
$$

The outer exponential cancels in the ratio. Since $B=1+2\cosh(\beta_i/4)\ge3$,

$$
2c=\frac{2}{(B-1)^2-2}>\frac{2}{B^2}.
\tag{91.4}
$$

The assumed quadratic condition gives $M_4\le2/B^2<2c$. Both terms in the bracket in (91.1) are then nonpositive and its second term is strictly negative for $\delta\ne0$. This proves strict contraction, including temperature ties. The minimality assertion concerns this declared ray class. $\square$

## 92. A minimal three-mode ray witness for failure at the infimum

**Theorem 92.1 (exact faithful product endpoint counterexample).** In the forward gauge let $p=2$, $r=4$, $\varepsilon_{12}=\varepsilon_{13}=-1$, and $\varepsilon_{23}=+1$. Set

$$
\begin{gathered}
d_2=d_3=\operatorname{diag}(3/7,4/7),\qquad B=6272,\\
q=\frac{B-1+\sqrt{(B-1)^2-4}}2,\qquad
\beta_1=4\log q,\qquad d_1=\frac{\operatorname{diag}(1,q^4)}{1+q^4},\\
t_0=\tfrac12\log8.
\end{gathered} \tag{92.1}
$$

Then $t_{\rm prod}=t_0$, yet every $X=(I+\delta\sigma_1)\otimes I\otimes I$ with $0<|\delta|<1$ strictly violates contraction at $t_0$. These are faithful normalized positive product inputs arbitrarily close to $I$. The example has the smallest number of sites possible for the ray obstruction of Proposition 91.2.

Proof. Here $B_{\beta_1}(2)=1$ and $B_{\beta_1}(4)=1+q+q^{-1}=B$. Both spectator means equal $-1/7$. At $z=e^{-2t_0}=1/8$, each spectator bracket $z+(1-z)m_jZ_j$ is zero on $Z_j=+1$ and $1/4$ on $Z_j=-1$. Consequently $V_1$ is zero except on the joint configuration $(-1,-1)$, of Gibbs probability $16/49$, where it equals $\sqrt{1/8}(1/4)^2$. Thus

$$
M_2=\frac1{6272},\qquad
M_4=\frac{49}{16\cdot6272^2}=\frac1{12845056}.
\tag{92.2}
$$

The first coherence condition is equality. Sites two and three have no later negative neighbors and have $T_j(t_0)=1/8$. Their $B_{\log(4/3)}(4)=1+(4/3)^{1/4}+(4/3)^{-1/4}<10/3<8$, so their coherence conditions are strict. The diagonal condition is strict since $e^{-4t_0}=1/64<1/3$. Uniqueness of the roots in (89.3) proves $t_{\rm prod}=t_0$.

Writing $c=\sqrt{a_1b_1}$ gives the exact rational value

$$
2c=\frac2{(B-1)^2-2}=\frac2{39325439}.
$$

The two exact endpoint polynomials are therefore

$$
\begin{aligned}
\|X\|_{2,D}^4&=1+4c\delta^2+4c^2\delta^4,\\
\|P_{t_0}X\|_{4,D}^4&=1+4c\delta^2+\frac{2c}{12845056}\delta^4.
\end{aligned} \tag{92.3}
$$

Their quartic difference is positive because

$$
\begin{aligned}
M_4>2c
&\iff49\bigl[(B-1)^2-2\bigr]>32B^2\\
&\iff17B^2-98B-49>0,\\
17\cdot6272^2-98\cdot6272-49&=668131023>0.
\end{aligned} \tag{92.4}
$$

There are no omitted higher-order terms. Positivity of $I+\delta\sigma_1$ is strict for $|\delta|<1$, and its Gibbs mean is one. Proposition 91.2 excludes such a witness with fewer than two negative neighbors. Here $T_{\rm full}=\frac12\log6272>t_0$, so the inherited unrestricted local endpoint theorem is unaffected. This example proves failure for the stated model, rather than for every model with separated thresholds. $\square$

## 93. Limiting time slope and the sharp product Gibbs constant

**Theorem 93.1 (finite-time curve recovers the product energy–entropy rate).** For $p>1$ put

$$
\begin{aligned}
A_p(\beta)&=\frac{p^2\sinh(\beta/(2p))\sinh((1-1/p)\beta/2)}
{(p-1)\beta\sinh(\beta/2)},&A_p(0)&=\tfrac12,\\
C_p&=\min\left\{1,\ \min_i A_p(\beta_i)
\left[1+2\sum_{j\in N_i^+}(1-m_j^2)\right]\right\}.
\end{aligned} \tag{93.1}
$$

For the fixed physical data,

$$
\lim_{r\downarrow p}\frac{t_{\rm prod}(p,r)}{r-p}
=\frac1{4(p-1)C_p}.
\tag{93.2}
$$

The coefficient $C_p$ is precisely the infimum of the limiting ratio of the actual energy $\sum_jE_j(R)$ in (81.2), at exponent $s=p$, to $D_{\rm rel}(R\Vert D)$ over smooth normalized singleton product-density paths through $D$ with nonzero first direction, as in Theorem 86.1. All ties, including $\beta_i=0$ and ties between root slopes, are included.

Proof. Direct differentiation, using the sum of the two hyperbolic cotangents, gives

$$
\partial_p\log B_\beta(p)=\frac1{2(p-1)A_p(\beta)},\qquad
-\partial_t\log T_i(0)=2+4\sum_{j\in N_i^+}(1-m_j^2).
\tag{93.3}
$$

The first formula extends to $\beta=0$, where both sides equal $1/(p-1)$. Every root of (89.3) tends to zero as $r\downarrow p$. Its defining function is smooth near $(t,r)=(0,p)$ with nonzero time derivative. Implicit differentiation gives the diagonal root slope $1/[4(p-1)]$ and the site-$i$ slope

$$
\frac1{4(p-1)A_p(\beta_i)
\left[1+2\sum_{j\in N_i^+}(1-m_j^2)\right]}.
\tag{93.4}
$$

The maximum of finitely many roots, each zero at $r=p$, has right slope equal to the maximum of their right slopes, even when they tie. This proves (93.2).

To identify the energy constant without a normalization change, set $p'=p/(p-1)$ and $\theta=1/p$. With the divided differences of (86.1),

$$
\begin{aligned}
\frac{M_\theta(a_i,b_i)}{\mathcal L(a_i,b_i)}
&=\frac{2A_p(\beta_i)}{pp'},\\
2c_jb_j&=pp'a_jb_j,\qquad 1-m_j^2=4a_jb_j,\\
A_p(\beta_i)+\frac{4M_\theta(a_i,b_i)}{\mathcal L(a_i,b_i)}
\sum_{j\in N_i^+}2c_jb_j
&=A_p(\beta_i)\left[1+2\sum_{j\in N_i^+}(1-m_j^2)\right].
\end{aligned} \tag{93.5}
$$

Here $c_j=pp'a_j/2$ is exactly the energy coefficient of (81.1). At $a_i=b_i$, $M_\theta(a_i,a_i)=\theta(1-\theta)/a_i$ and $\mathcal L(a_i,a_i)=1/a_i$, so the first identity remains valid. Taking the minimum with the diagonal ratio one in (86.2) gives $C_p$. The map $X_i\mapsto(d_i^{1/(2p)}X_id_i^{1/(2p)})^p$, followed by mass normalization, is smooth and invertible near $I\mapsto d_i$ and preserves product form. Thus the density and observable product tangents refer to the same local class. $\square$

This is a slope identity between two independently computed local quantities. The proof does not integrate a product-only energy inequality along $P_tX$: the physical evolution can leave the product class. Backward-gauge versions again replace later negative neighbors by earlier ones.

## 94. Exact local time for arbitrary physical block products

The singleton restriction can be replaced by any partition $\mathcal P$ of the sites into nonempty blocks, including noncontiguous blocks. Tensor factors retain their original site labels and order. A block product means $X=\bigotimes_{\Lambda\in\mathcal P}X_\Lambda>0$ in the forward gauge (88.1), with arbitrary complex Hermitian positive block factors. The output is evaluated in the full algebra, without a block-product restriction. Normalize $\operatorname{Tr}(D_\Lambda X_\Lambda)=1$, where $D_\Lambda=\bigotimes_{i\in\Lambda}d_i$.

**Lemma 94.1 (physical block transport and parity cancellation).** For nonempty $S\subseteq\Lambda$ define

$$
E_\Lambda(S)=\left\{j\notin\Lambda:
\#\{i\in S:i<j,\ \varepsilon_{ij}=-1\}\text{ is odd}\right\}.
\tag{94.1}
$$

Choose an orientation $e_i$ or $e_i^\ast$ at each $i\in S$. Let $K_S$ be the increasing-order product of the corresponding full forward-gauge degree-one letters $e_i\prod_{j\in N_i^+}Z_j$ or their adjoints. Let $K_{S,\Lambda}$ restrict each letter and its string to $\Lambda$. For $U\subseteq\Lambda\setminus S$ put

$$
H_{S,U}=K_{S,\Lambda}\prod_{j\in U}(Z_j-m_jI).
$$

Then the exact complex-observable identity is

$$
P_tH_{S,U}=e^{-(|S|+2|U|)t}H_{S,U}
\prod_{j\in E_\Lambda(S)}
\left[e^{-2t}I+(1-e^{-2t})m_jZ_j\right].
\tag{94.2}
$$

Real and imaginary Hermitian parts satisfy the same identity.

Proof. For either $A=J_k$ or $A=J_k^\ast$, the dissipator has the bimodule identity

$$
K_A(CYE)=C K_A(Y)E
\quad\text{if }[C,A]=[C,A^\ast]=[E,A]=[E,A^\ast]=0.
\tag{94.3}
$$

Indeed $C,E$ commute with $A^\ast A$, so both anticommutator terms factor on their original sides; $A^\ast C=C A^\ast$ and $EA=AE$ factor the jump term. This proves the identity separately for both physical jump orientations. Each full degree-one letter commutes with both jumps at every other site, by the two-sign cancellation proved in Lemma 88.2. More explicitly, for a letter at $i\ne k$, supports are disjoint if $k<i$. If $i<k$ and $\varepsilon_{ik}=+1$, shared factors are diagonal. If $i<k$ and $\varepsilon_{ik}=-1$, the local matrix unit anticommutes with the jump's $Z_i$, and its $Z_k$ anticommutes with the jump's matrix unit at $k$. These two signs cancel for $J_k$ and $J_k^\ast$. At the active site, direct multiplication gives $K_e(e)=K_{e^\ast}(e)=e/2$, and likewise for $e^\ast$, while $K_e(Q)=-(I-Q)$ and $K_{e^\ast}(Q)=Q$. The earlier jump parity commutes with the bare active letter and squares to $I$. For $k\in S$, pull the letters before $k$ outside the $k$-th dissipator on the left and those after $k$ on the right. Their commutation with both jumps allows this operation even when they do not commute with the letter at $k$. The remaining degree-one local action has eigenvalue one. For $k\notin S$, the whole $K_S$ commutes with both jumps. Centered occupations at sites outside $S$ commute with all letters and with jumps at other sites. Thus, for every $V\subseteq S^c$, each summand separately gives

$$
L_k\left(K_S\prod_{j\in V}(Z_j-m_jI)\right)
=\left(\mathbf1_{\{k\in S\}}+2\mathbf1_{\{k\in V\}}\right)
K_S\prod_{j\in V}(Z_j-m_jI).
\tag{94.4}
$$

The external factors of $K_S$ are exactly $\prod_{j\in E_\Lambda(S)}Z_j$: pairs of strings at an external site square to $I$. Consequently the full realization of $H_{S,U}$ is $K_S\prod_{j\in U}(Z_j-m_jI)\prod_{j\in E_\Lambda(S)}Z_j$. Expand each last $Z_j$ around $m_jI$, use (94.4), and multiply the external parity factors back. This proves (94.2), for complex letters as well as their adjoints. Strings at flipped sites can multiply an oriented matrix unit on its left or right; this only contributes a fixed orientation sign, independent of unflipped occupations. The argument uses the labelled incidence $i<j$, so it also proves the formula for interleaved blocks. $\square$

**Theorem 94.2 (sharp positive block-product time infimum).** Fix (88.1), a partition $\mathcal P$, and $1<p<r<\infty$. Let $t_\mathcal P(p,r)$ be the maximum of the unique crossing times of

$$
\begin{aligned}
e^{-4t}&\le\frac{p-1}{r-1},\\
e^{-2|S|t}\prod_{j\in E_\Lambda(S)}
\left[m_j^2+(1-m_j^2)e^{-4t}\right]
&\le\frac{B_{\sum_{i\in S}\beta_i}(p)}
{B_{\sum_{i\in S}\beta_i}(r)}
\quad(\Lambda\in\mathcal P,\ \varnothing\ne S\subseteq\Lambda).
\end{aligned} \tag{94.5}
$$

For every fixed $t>t_\mathcal P$, the norm inequality $\|P_tX\|_{r,D}\le\|X\|_{p,D}$ holds on a neighborhood of the scalar identity among positive physical block products, strictly away from scalars. For every $0\le t<t_\mathcal P$, faithful physical block products arbitrarily close to $I$ violate it. Thus (94.5) gives the exact local time infimum. A general endpoint assertion at $t=t_\mathcal P$ is not part of this theorem.

Proof. A normalized block-product tangent is a sum of centered Hermitian observables supported within individual blocks. For a fixed nonempty flip set $S$, write $x\in\{0,1\}^S$ for target bits, $y=1-x$ for source bits, and $w\in\{0,1\}^{\Lambda\setminus S}$ for common unflipped bits. The oriented letter at $i\in S$ is $E_{x_i y_i}$. The sole entries of $K_{S,\Lambda}$ join $(y,w)$ to $(x,w)$ and equal

$$
(-1)^{\sum_{i\in S,\ i<j\in\Lambda,\ \varepsilon_{ij}=-1}v_j},
\qquad v_j=\begin{cases}x_j,&j\in S,\\w_j,&j\notin S.\end{cases}
\tag{94.6}
$$

Every earlier $Z_j$ multiplies the flipped matrix unit on its left in the increasing-order product, giving $(-1)^{x_j}$; at an unflipped site it evaluates on $w_j$. Choose one representative of each complementary pair $x,y$ and pair its actual matrix adjoint with it to obtain both real and imaginary Hermitian directions. Using the actual adjoint accounts for any fixed sign from reversing the ordered product. Distinct such pairs, or distinct flip sets, have disjoint unordered pairs of matrix entries. At a fixed unflipped occupation $x$, the two endpoint Gibbs masses are $A d(x)$ and $B d(x)$, where $A,B$ are products of the flipped-site masses and $d(x)$ is the product mass of the other sites. Lemma 89.1 and homogeneity of its divided difference give the entry coefficient

$$
d(x)\sqrt{AB}\,B_b(u),\qquad
b=|\log(A/B)|=\left|\sum_{i\in S}\pm\beta_i\right|.
\tag{94.7}
$$

This includes equal endpoint masses by the same continuous value. The internal parity on unflipped occupations has absolute value one. After removing this fixed parity, the centered occupation products indexed by $U\subseteq\Lambda\setminus S$ form an orthogonal basis of all entry amplitudes: two different products have a centered factor occurring exactly once under the product Gibbs expectation. Every off-diagonal Hermitian entry determines a unique nonempty flip set, an unordered complementary pair on that set, and the common unflipped bits. The occupation products span all complex amplitudes on those bits; real and imaginary Hermitian combinations give both real coordinates. Together with the centered diagonal occupation basis they therefore exhaust the full real centered Hermitian tangent of a block. Orthogonality follows from entry support and product Gibbs centering, so it persists for coincident Bohr frequencies and zero biases. By (94.2), the same basis is orthogonal at the output. For each orientation and $U$, the ratio of output to input quadratic weights is exactly

$$
\frac{B_b(r)}{B_b(p)}e^{-2(|S|+2|U|)t}
\prod_{j\in E_\Lambda(S)}
\left[m_j^2+(1-m_j^2)e^{-4t}\right].
\tag{94.8}
$$

It is largest over $U$ at $U=\varnothing$. The ratio $B_b(r)/B_b(p)$ increases with $b\ge0$; Proposition 90.1 gives this order, or differentiate $\log B_b(u)$ in $b$ and then $u$, using the positive derivative of $x\coth(bx/2)$. The all-aligned orientation attains $b=\sum_{i\in S}\beta_i$. Thus the entire off-diagonal Hessian is nonnegative exactly under the second line of (94.5). The diagonal sector consists of nonempty centered occupation products within a block. Their eigenvalues are $2|U|$, and the largest ratio occurs at $|U|=1$, giving the first line. Different blocks have disjoint nonempty flip sets; their centered diagonal tangents are orthogonal.

Every left side in (94.5) decreases strictly from one to zero, and its right side lies in $(0,1)$, so all crossings exist and are unique. Above their maximum the norm-difference Hessian is positive definite on normalized block coordinates. The full norm difference has zero gradient at $I$ by Gibbs stationarity, so curvature of the product parametrization adds no quadratic term. A normalized block is recovered from $X$ by the weighted conditional expectation over its complement, which is positive, unital and contractive on Hermitian inputs. Consequently $X\to I$ implies all normalized block factors tend to $I$, and Taylor's theorem supplies an actual product neighborhood. Below the maximum an attaining diagonal direction or the real or imaginary part of the all-aligned $H_{S,\varnothing}$ has negative norm-difference Hessian. Perturb just that block by $I+\eta H$; it is faithful for sufficiently small $\eta$ and gives strict violation. $\square$

## 95. Block comparison, a strict three-domain example and the Gibbs slope

**Proposition 95.1 (exact criterion for the unrestricted time).** Let $\beta_*=\max_i\beta_i$ and $T_{\rm full}=\tfrac12\log[B_{\beta_*}(r)/B_{\beta_*}(p)]$. Then $t_\mathcal P=T_{\rm full}$ exactly when some maximal-bias site has no later negative neighbor outside its own block. Otherwise $t_\mathcal P<T_{\rm full}$. In the equality case the inherited unrestricted Theorem 16.1 supplies contraction at the endpoint as well.

Proof. A singleton flip at a maximal-bias site reaches $T_{\rm full}$ without an external parity factor. Any external factor strictly lowers its crossing since $|m_j|<1$ and $T_{\rm full}>0$. A nonmaximal singleton crosses strictly earlier. For $k=|S|\ge2$ its no-spectator crossing also lies strictly below $T_{\rm full}$. Indeed

$$
\frac1k\log\frac{B_{\sum_{i\in S}\beta_i}(r)}
{B_{\sum_{i\in S}\beta_i}(p)}
<\log\frac{B_{\beta_*}(r)}{B_{\beta_*}(p)}.
\tag{95.1}
$$

To prove this, integrate $\partial_u\log B_b(u)=[2(u-1)A_u(b)]^{-1}$. The reciprocal identity in inherited Lemma 3.1 shows that $bA_u(b)=uu'/[\coth(b/(2u))+\coth(b/(2u'))]$ strictly increases for $b>0$, while $A_u$ decreases. Hence $kA_u(\sum_{i\in S}\beta_i)\ge kA_u(k\beta_*)>A_u(\beta_*)$ when $\beta_*>0$. At zero cap the same strict inequality follows from $A_u(0)=1/2$ and $k>1$. This proves (95.1). The diagonal crossing is also strictly earlier. There are finitely many sectors, proving the criterion. The attaining singleton direction is its block-internal dressed coherence. $\square$

**Proposition 95.2 (strict singleton, block and full ordering).** Take three modes, $p=2$, $r=4$, $\varepsilon_{13}=\varepsilon_{23}=-1$, $\beta_3=0$, and $\beta_1=\beta_2=\beta$ with $B_\beta(4)=8$. Either sign $\varepsilon_{12}$ is allowed. For the singleton partition and $\mathcal P=\{\{1,2\},\{3\}\}$ one has

$$
t_{\rm prod}=\frac{\log3}{2}
< t_\mathcal P=\frac{\log48}{4}
< T_{\rm full}=\frac{\log8}{2}.
\tag{95.2}
$$

Proof. Each cold singleton has an unbiased external spectator, so its crossing is at most $\log8/6$. If $\varepsilon_{12}=-1$, its additional factor can only lower that time. Site 3 crosses at $\log3/2$, and the diagonal time is $\log3/4$. Since $8<3^3$, this gives the first value. Inside the two-site block, either single flip has the one unbiased external spectator and crossing $\log8/6$. For $S=\{1,2\}$ the two external negative strings cancel, so $E_{\{1,2\}}(S)=\varnothing$ and the aligned joint coherence decays as $e^{-2t}$. The identity $B_{2\beta}(4)=1+[(8-1)^2-2]=48$ gives its crossing $\log48/4$. Now $3^2<48<8^2$ proves both strict inequalities and shows that this joint coherence attains the intermediate Hessian threshold. $\square$

**Theorem 95.3 (block time slope).** For fixed $p>1$,

$$
\begin{aligned}
\lim_{r\downarrow p}\frac{t_\mathcal P(p,r)}{r-p}
&=\frac1{4(p-1)C_{p,\mathcal P}},\\
C_{p,\mathcal P}
&=\min\left\{1,\ \min_{\Lambda\in\mathcal P,\ \varnothing\ne S\subseteq\Lambda}
A_p\!\left(\sum_{i\in S}\beta_i\right)
\left[|S|+2\sum_{j\in E_\Lambda(S)}(1-m_j^2)\right]\right\}.
\end{aligned} \tag{95.3}
$$

Proof. Differentiate the logarithm of each equation in (94.5) at $r=p$, $t=0$. Its time derivative in absolute value is $2|S|+4\sum_{j\in E_\Lambda(S)}(1-m_j^2)$, and its exponent derivative is $[2(p-1)A_p(\sum_{i\in S}\beta_i)]^{-1}$. The diagonal root has derivative $[4(p-1)]^{-1}$. Take the maximum of finitely many root derivatives, as in Theorem 93.1. Singletons recover (93.2); one full block gives $C_{p,\mathcal P}=A_p(\beta_*)$ by (95.1) and the attained maximal-bias singleton. It also identifies $C_{p,\mathcal P}$ as the sharp Gibbs tangent energy-to-relative-entropy ratio on normalized physical block-product densities. To see the normalization directly, fix $X$ and put $M=D^{1/(2p)}XD^{1/(2p)}$, $T=\operatorname{Tr}M^p$, $R=M^p/T$. Differentiating the sandwiched norm and including the anticommutator $\partial_pM=-\{\log D,M\}/(2p^2)$ gives

$$
\partial_p\log\|X\|_{p,D}=\frac{D_{\rm rel}(R\Vert D)}{p^2},\qquad
-\left.\partial_t\log\|P_tX\|_{p,D}\right|_{t=0}
=\frac{4E_p(R)}{pp'},\quad p'=p/(p-1),
\tag{95.4}
$$

where $E_p$ is the actual normalized Wu energy of (81.2) at $s=p$. For a centered tangent, (94.8) has decay exponent $\lambda=2|S|+4\sum_{j\in E_\Lambda(S)}(1-m_j^2)$ and coefficient $q_p$ with $\partial_pq_p=q_p/[2(p-1)A_p(\sum_{i\in S}\beta_i)]$ in the aligned orientation. Equations (95.4) give the energy-to-entropy quadratic ratio $\lambda q_p/[4(p-1)\partial_pq_p]=A_p(\sum_{i\in S}\beta_i)[|S|+2\sum_j(1-m_j^2)]$. Other orientations have no smaller ratio, and diagonal sectors give $|U|$, whose minimum is one. The common orthogonal basis makes the infimum the minimum in (95.3); its sector is attained by faithful single-block tangent paths. The smooth invertible map from block observables to normalized block densities used in Theorem 93.1 preserves block products. This proves the claimed Gibbs interpretation. This differentiation does not use nonlinear endpoint attainment. $\square$

## 96. A faithful two-mode endpoint witness with a diagonal correction

The pure-coherence-ray minimality in Proposition 91.2 does not impose a three-mode minimum on all product curves. A second-order diagonal correction changes the quartic comparison.

**Theorem 96.1 (two modes are necessary and sufficient for endpoint failure).** In the forward gauge take two modes, $\varepsilon_{12}=-1$, $p=2$, $r=4$, $d_2=\operatorname{diag}(3/7,4/7)$ and finite $\beta_1$ such that $B=B_{\beta_1}(4)=224$. Then $t_{\rm prod}=t_0=\log8/2$. Put

$$
a=a_1,\quad b=b_1,\quad c=\sqrt{ab},\quad h=(a/b)^{1/4},\quad
H=\operatorname{diag}(b,-a),\quad \sigma=e+e^\ast.
$$

For every $0<|\delta|\le1$, the actual normalized faithful product

$$
X(\delta)=(I+\delta\sigma+\delta^2H)\otimes I
\tag{96.1}
$$

strictly violates $\|P_{t_0}X\|_{4,D}\le\|X\|_{2,D}$. One mode cannot have such local endpoint failure, so two is the minimum number of modes.

Proof. Let $z=e^{-2t_0}=1/8$. The spectator bracket in (88.4) is zero on $Z_2=+1$ and $1/4$ on $Z_2=-1$, whose Gibbs probability is $4/7$. The complete coherence multiplier $V$ therefore has

$$
M_2=\mathbb EV^2=\frac1{224},\qquad M_4=\mathbb EV^4=\frac1{28672}.
\tag{96.2}
$$

Thus site 1's quadratic condition is equality; site 2's is strict because $B_{\beta_2}(4)<10/3<8$, and the diagonal condition is strict since $z^2<1/3$. This proves the claimed time. Also $h+h^{-1}=223$, $0<h<1/2$, $a=h^4/(1+h^4)<1/16$, and $a/h<1/8$. Both diagonal entries of the first factor of (96.1) are positive and its determinant is $1-2a\delta^2-ab\delta^4>0$ for $|\delta|\le1$. Its Gibbs mean is one since $\operatorname{Tr}(d_1H)=0$.

For the more general factor $I+\delta\sigma+xH$ the exact squared input norm is $1+c^2x^2+2c\delta^2$. The output fourth norm power is

$$
\begin{aligned}
a(1+bzx)^4+b(1-azx)^4
+4cM_2\delta^2\left[h(1+bzx)^2+(1+bzx)(1-azx)+h^{-1}(1-azx)^2\right]
+2cM_4\delta^4.
\end{aligned} \tag{96.3}
$$

This follows by taking the actual spectator Gibbs average of the two-by-two fourth-trace identity in Proposition 91.1; $H$ decays by $z$ and the coherence by $V$. Subtract the fourth power of the input norm and set $x=\delta^2$. The quadratic coefficient is $4c[M_2(1+h+h^{-1})-1]=0$. The only other nonzero coefficients are

$$
\begin{aligned}
q_4&=2c^2(3z^2-1)+4cM_2z(2bh+b-a-2a/h)+2cM_4-4c^2,\\
q_6&=4ab(b-a)z^3+4cM_2z^2(hb^2-ab+a^2/h)-4c^3,\\
q_8&=(ab^4+ba^4)z^4-c^4.
\end{aligned} \tag{96.4}
$$

The bounds on $h,a,a/h$ give $2bh+b-a-2a/h>1/2$, hence $q_4>c/896-6c^2$. The expression $hb^2-ab+a^2/h$ is nonnegative by $u^2-uv+v^2\ge0$, with $u=\sqrt h\,b$, $v=a/\sqrt h$; thus $q_6\ge-4c^3$ and $q_8\ge-c^4$. Finally

$$
c=\frac1{(B-1)^2-2}=\frac1{49727},\qquad
4c^3+c^4<c^2,\qquad \frac1{896}>7c.
$$

For $0<|\delta|\le1$ the full output-minus-input fourth-power difference is strictly greater than $(c/896-7c^2)\delta^4>0$. This is an exact finite polynomial proof. In one mode the product domain is the whole positive cone and its time equals $T_{\rm full}$; the inherited all-real repeated-middle Theorem 16.1 proves contraction in a neighborhood at that endpoint for all finite biases and $1<p<r<\infty$. This proves minimality. The path (96.1) has a pure coherence tangent but a nonzero second-order diagonal term, consistently with Proposition 91.2. $\square$

## 97. Endpoint failure for every fixed nonempty spectator tuple at sufficiently cold bias

**Theorem 97.1 (fixed-spectator cold persistence).** Fix any finite sign system and all biases except $\beta_i$, where site $i$ has at least one later negative neighbor. At $p=2$, $r=4$, every sufficiently large but finite $\beta_i$ gives failure of local product contraction at $t_{\rm prod}$. This includes arbitrary fixed finite biases at the other sites, including zero biases and ties among them.

Proof. Write $B=B_{\beta_i}(4)\to\infty$, and let $z=e^{-2t}$ at the unique crossing for site $i$. Its second moment satisfies

$$
M_2=z\prod_{j\in N_i^+}[m_j^2+(1-m_j^2)z^2]=\frac1B.
\tag{97.1}
$$

Therefore $z\to0$ and this site's crossing tends to infinity. Every other site's crossing is bounded above by its fixed no-spectator crossing, since each spectator factor is at most one, even when it involves the variable active bias. The diagonal crossing is fixed. Thus $t_{\rm prod}$ equals this site's crossing for large $B$.

Use the same normalized faithful path $I+\delta\sigma+\delta^2\operatorname{diag}(b,-a)$ at site $i$, with identities elsewhere. Formula (96.3) holds with its actual finite spectator moments. Its quadratic coefficient vanishes, and its quartic coefficient is $q_4$ in (96.4). Now $cB^2\to1$ and $g=2bh+b-a-2a/h\to1$. After multiplication by $B^4$, the first and last $c^2$ contributions in $q_4$ tend to $-2$ and $-4$. Jensen gives

$$
2cM_4B^4\ge2cM_2^2B^4=2cB^2\longrightarrow2.
$$

The mixed contribution becomes $4(cB^2)gBz$, while

$$
Bz=\left(\prod_{j\in N_i^+}[m_j^2+(1-m_j^2)z^2]\right)^{-1}.
\tag{97.2}
$$

If any spectator is unbiased, $Bz\to\infty$. Otherwise it tends to $(\prod_{j\in N_i^+}m_j^2)^{-1}>1$, since the set is nonempty and every fixed Gibbs state is faithful. Hence $\liminf B^4q_4>0$. For every sufficiently large finite bias, $q_4>0$ and the higher polynomial terms are dominated for sufficiently small nonzero $\delta$. The actual normalized product path then strictly violates at its exact infimum. This is a local endpoint counterexample, without an assertion about every intermediate-threshold model or the unrestricted endpoint. $\square$

## 98. Sources, exact replay evidence and remaining scope

The direct generator propagation, sharp singleton and arbitrary-block local time infima, exact endpoint witnesses, and Gibbs slope calculations are repository-derived mathematical contributions. Wu's [arXiv:2610.33686v1](https://arxiv.org/html/2610.33686v1), particularly (3.20)–(3.27), (3.53)–(3.55) and Conjecture 3.14, supplies the signed-spin model, normalized thermal reference and recursive semigroup. The actual generator and gauge identification are proved in §80 and Lemma 88.2. The unrestricted local endpoint for every real $1<p<r<\infty$ is a separate inherited repository result: [all-real repeated-middle volume §§15–16](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes). It is not attributed to Wu's published all-input theorem beyond that source's stated exponent range.

The retained author proofs are [product-time.txt](../../wu-phase-complete-orbit-20261205/product-time.txt), [block-product-time.txt](../../wu-phase-complete-orbit-20261205/block-product-time.txt), and [two-mode-endpoint.txt](../../wu-phase-complete-orbit-20261205/two-mode-endpoint.txt), dated 5 December 2026, with the preceding [source-generator proof](../../wu-phase-complete-orbit-20261205/proof.txt) and [product Gibbs calculation](../../wu-phase-complete-orbit-20261205/product-parity.txt). In the strict example, if $\varepsilon_{12}=-1$ the first cold singleton has an additional spectator and can cross earlier than $\log8/6$; Proposition 95.2 uses the valid upper bound and proves the exact overall singleton infimum from site 3. Existing statements, authorship and ledger dispositions are preserved.

Fresh Python 3/SymPy executions of [time-replay.py](../../wu-phase-complete-orbit-20261205/time-replay.py), [block-product-time-replay.py](../../wu-phase-complete-orbit-20261205/block-product-time-replay.py), and [two-mode-endpoint-replay.py](../../wu-phase-complete-orbit-20261205/two-mode-endpoint-replay.py) reproduce the retained [time output](../../wu-phase-complete-orbit-20261205/time-replay-output.txt), [block output](../../wu-phase-complete-orbit-20261205/block-product-time-replay-output.txt), and [two-mode output](../../wu-phase-complete-orbit-20261205/two-mode-endpoint-replay-output.txt) byte for byte. These check 228 exact physical local-generator identities across all eight three-mode sign patterns, the three-mode endpoint moments and quartic comparison, 288 exact block propagation identities including noncontiguous blocks and parity cancellation, the strict three-domain ordering, and the two-mode exact polynomial coefficients and rational sign bounds. They substantiate these finite cases; the universal quantifiers rest on the analytic proofs above. The versioned Wu HTML was reread with SHA-256 `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.

An independent Codex review checked the singleton argument and supplied 4,160 exact four-mode local-generator identities over all 64 sign patterns, 384 controlled-recursion identities, 512 gauge identities and 256 stationarity identities, plus an independently exponentiated endpoint sector. Its 12 high-precision real-exponent complex Hessian checks, including repeated masses, and 48 finite-step slope checks are diagnostic numerical evidence. The initial Pro audit verified the singleton algebra conditionally and requested the direct physical generator argument. A second Pro audit checked the new two-mode arithmetic, positivity and cold-bias asymptotics, and requested explicit bimodule transport and orientation-resolved exhaustion for blocks. It did not certify the source identification or the completed revised proof. Lemmas 88.2 and 94.1 and Theorem 94.2 supply the requested calculations, adjoint pairing, and completeness through coincident frequencies; the corrected proof was also directly checked by the research coordinator. These audit qualifications do not substitute for the displayed proofs or assert a later Pro certification.

This contribution is under the repository's [Apache-2.0 license](../../../../LICENSE); supplied author artifacts retain their provenance, and Wu's article retains its own [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). The existing formalization thread is [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256). Concrete dependencies are the general signed block physical parity transport and the exact finite two-mode polynomial witness, followed by the real-exponent sandwiched norm Hessian and spectral coefficient identities. No new Lean/kernel proof, frozen membership or official Wu-conjecture acceptance is claimed; the new claims remain in the ordinary outstanding ledger.

The conclusions are local at the scalar identity for fixed finite data and a declared physical occupation product gauge. The endpoint counterexamples and fixed-spectator cold persistence are at $2\to4$; pure-coherence-ray minimality and curved-product-path minimality are distinct. No assertion is made about every strict intermediate endpoint, arbitrary entangled inputs, convex hulls, dimension-uniform neighborhoods, or global contraction on products. The full all-exponent unrestricted Conjecture 3.14 remains open. The counterexamples occur below the unrestricted time and do not refute that conjecture. The singleton energy inequality is not integrated along an evolution that can leave its product domain.

## 追加锚（本行以下为增补区）

## 99. Operational statistics of the same faithful curved endpoint pair

This appendix follows [PR #442](https://github.com/the-omega-institute/trureturing-source-theories/pull/442), revision `288c3121c0ea4a4c61c849695feb10b90ce77d79`. It uses exactly Theorem 96.1's physical two-mode model and path, rather than replacing its output by an auxiliary experiment. Put $Z=\operatorname{diag}(1,-1)$, $e=|0\rangle\langle1|$, $\sigma=e+e^\ast$, $d_1=\operatorname{diag}(a,b)$, $c=\sqrt{ab}=1/49727$, $H=\operatorname{diag}(b,-a)$, $d_2=\operatorname{diag}(p_0,p_1)$ with $(p_0,p_1)=(3/7,4/7)$, and $D=d_1\otimes d_2$. The actual signed jumps are $J_1=e\otimes I$, $J_2=Z\otimes e$. With $t_0=\log8/2$ and $|\delta|\le1$, use the trace-one faithful input $\omega_\delta=D^{1/2}[(I+\delta\sigma+\delta^2H)\otimes I]D^{1/2}$ and its literal Schrödinger output $\rho_\delta=P_{t_0}^\ast\omega_\delta$. Write $\tau_\delta=\operatorname{Tr}_2\rho_\delta$ for erasing the spectator. These are the same matrices throughout the following two propositions.

**Proposition 99.1 (Fisher loss, one-copy equality and reverse deficiency).** The output and its marginal are

$$
\begin{gathered}
\widetilde d_\delta=\operatorname{diag}(a,b)+\delta^2zabZ,\qquad z=1/8,\qquad
V_0=0,\quad V_1=1/(8\sqrt2),\quad v=p_1V_1,\\
A_\pm(V)=\widetilde d_\delta\pm\delta cV\sigma,\qquad
\rho_{\pm\delta}=\sum_{w=0}^1p_wA_\pm(V_w)\otimes|w\rangle\langle w|,
\qquad\tau_{\pm\delta}=A_\pm(v).
\end{gathered}\tag{99.1}
$$

At $\delta=0$ their attainable scalar SLD Fisher informations are $4c^2\mathbb EV^2$ and $4c^2v^2$, with ratio $7/4$. The single-copy equal-prior optimal errors are equal for every $|\delta|\le1$. For each fixed $0<|\delta|\le1$, however, a prior chosen before measurement gives a strict error advantage to the spectator-resolved output, and the reverse channel deficiency

$$
\epsilon_\delta=\inf_{R\ {\rm CPTP}}\max_{s\in\{+,-\}}
\tfrac12\|R(\tau_{s\delta})-\rho_{s\delta}\|_1
\tag{99.2}
$$

is positive and of order $|\delta|$ as $\delta\to0$ at this fixed model.

Proof. For $\Gamma_D(X)=D^{1/2}XD^{1/2}$ the one weighted intertwining needed here is

$$
P_t^\ast\Gamma_D=\Gamma_DP_t.\tag{99.3}
$$

Indeed every jump projection commutes with $D$, while $D^{1/2}J_jD^{-1/2}=\sqrt{a_j/b_j}\,J_j$. Hence $\Gamma_D(J_j^\ast XJ_j)=(b_j/a_j)J_j^\ast\Gamma_D(X)J_j$, and the adjoint gain has the reciprocal factor. They exchange the actual gain coefficients $2a_j,2b_j$; the anticommutators keep their coefficients and projections, giving $L^\ast\Gamma_D=\Gamma_DL$ and then (99.3). The exact propagation in §96 gives (99.1). In particular these are actual faithful positive physical outputs, including at $|\delta|=1$.

At zero, the block SLD is $2cV_w\sigma$, since $d_1\sigma+\sigma d_1=\sigma$; the marginal SLD is $2cv\sigma$. Reading the spectator and measuring the $\sigma$ basis gives probabilities $p_w(1/2\pm\delta cV_w)$ and attains the first Fisher value at zero. Measuring $\sigma$ alone attains the second. The SLD Cauchy–Schwarz bound on each POVM effect bounds every measurement of $\tau_\delta$ by $4c^2v^2$ at zero. Since $\mathbb EV^2=1/224$ and $v^2=1/392$, the attainable information ratio is exactly $7/4$.

The differences in (99.1) have trace norms $4|\delta|cv$ both before and after erasure, because all $V_w\ge0$. Helstrom's equal-prior error $(1-\|\rho_+-\rho_-\|_1/2)/2$ is therefore preserved. For unequal priors fix $\delta\ne0$, put $u=\operatorname{Tr}(\widetilde d_\delta Z)$, $\widetilde c=\sqrt{\det\widetilde d_\delta}$ and

$$
r=\frac{|\delta|c}{\widetilde c}\frac{v+V_1}{2},\qquad
\pi=(1+r)/2,\qquad
f(V)=\max\{r,\sqrt{r^2u^2+4\delta^2c^2V^2}\}.
\tag{99.4}
$$

Here $\widetilde c\ge c$, since $a<1/16$ and $a+\delta^2zab<1/2$, so $0<r<1$. The trace and eigenvalue difference of the Hermitian matrix $\pi A_+(V)-(1-\pi)A_-(V)=r\widetilde d_\delta+\delta cV\sigma$ give its trace norm $f(V)$. Its threshold is $|\delta|cV=r\widetilde c$. Thus $f(v)=f(0)=r$, whereas $f(V_1)>r$. The fixed-prior error deficit of erasure is

$$
\Delta_\pi=\frac{p_1}{2}\left[\sqrt{r^2u^2+4\delta^2c^2V_1^2}-r\right]>0,
\qquad
\Delta_\pi\le\epsilon_\delta\le2p_0p_1|\delta|cV_1.
\tag{99.5}
$$

Reading $w$ and using the positive/negative spectral projections of that decision matrix attains the resolved optimum, with deterministic guessing on a positive block. The lower bound follows from trace-norm contractivity under $R$ and the triangle inequality for the prior-weighted combination. The upper bound is attained as an error bound by the explicit channel $R(\tau)=\tau\otimes d_2$: its half trace error is $|\delta|c\mathbb E|V-v|=2p_0p_1|\delta|cV_1$ for either label. For $k=(v+V_1)/(2V_1)\in(0,1)$, the difference of the squared root argument in (99.5) and $r^2$ is $4\delta^2c^2V_1^2(1-k^2)>0$. Rationalizing proves that $\Delta_\pi/|\delta|$ has a positive finite limit, since $\widetilde c\to c>0$. More explicitly, with $k=11/14$,

$$
\lim_{\delta\to0}\frac{\Delta_\pi}{|\delta|}
=\frac{p_1V_1}{2}\left[\sqrt{k^2+4c^2(1-k^2)}-k\right]>0.
$$

This proves the matching linear order, and excludes simultaneous exact CPTP recovery of this pair. $\square$

**Proposition 99.2 (first collective gap and fixed-pair Chernoff exponent).** Fix $0<|\delta|\le1$ and keep the states (99.1) and equal priors. The first strict collective testing advantage of retaining the spectator occurs at exactly two copies. If $e_k(V)$ is the optimal equal-prior error for $A_\pm(V)^{\otimes k}$, with $e_0(V)=1/2$, the exact $N$-copy errors are

$$
E_N^{\rm resolved}=\sum_{k=0}^N\binom Nk p_1^k p_0^{N-k}e_k(V_1),
\qquad E_N^{\rm erased}=e_N(v).
\tag{99.6}
$$

Their optimal iid collective error exponents are strictly ordered:

$$
\begin{gathered}
g(V)=\frac{4\delta^2c^2V^2}{1+2\sqrt{\widetilde c^2-\delta^2c^2V^2}},\\
\xi_{\rm resolved}=-\log[1-p_1g(V_1)]>
\xi_{\rm erased}=-\log[1-g(v)].
\end{gathered}\tag{99.7}
$$

Proof. Conditional on two spectator amplitudes $V,W$, the hypothesis difference is $2\delta c(V\sigma\otimes\widetilde d_\delta+W\widetilde d_\delta\otimes\sigma)$. In occupation order $00,11,01,10$ its parenthesis has off-diagonal block

$$
C=\begin{pmatrix}\widetilde aW&\widetilde aV\\\widetilde bV&\widetilde bW\end{pmatrix},\qquad
\widetilde d_\delta=\operatorname{diag}(\widetilde a,\widetilde b).
$$

The sum of its two singular values has square $\operatorname{Tr}(CC^\ast)+2|\det C|=\max(V^2,W^2)+u^2\min(V^2,W^2)$. Averaging the trace norms over both flags, and comparing with $V=W=v$, gives

$$
\|\rho_\delta^{\otimes2}-\rho_{-\delta}^{\otimes2}\|_1-
\|\tau_\delta^{\otimes2}-\tau_{-\delta}^{\otimes2}\|_1
=4|\delta|cV_1p_1p_0[2-\sqrt{1+u^2}]>0.
\tag{99.8}
$$

The equal-prior error advantage is one quarter of (99.8). An attaining collective POVM first reads both flags, then measures the positive/negative spectral projections of the displayed Hermitian difference; the erased experiment uses its spectral projections at $V=W=v$. Proposition 99.1 proves equality at one copy. For $N$ copies, reading the entire classical flag record leaves $K$ active factors $A_\pm(V_1)$, with $K\sim\operatorname{Binomial}(N,p_1)$. The other factors are the label-independent $\widetilde d_\delta$. Given the record, permutation and discarding of these factors are reversible for the experiment by appending the fixed states. Conditional Helstrom POVMs give (99.6) exactly.

For a trace-one qubit $A_\pm(V)$, Cayley–Hamilton gives $\sqrt{A_\pm}=(A_\pm+h_VI)/\sqrt{1+2h_V}$, where $h_V=\sqrt{\widetilde c^2-\delta^2c^2V^2}$. Therefore $\operatorname{Tr}(\sqrt{A_+}\sqrt{A_-})=1-g(V)$. Since $A_-=ZA_+Z$, the Chernoff overlap $\operatorname{Tr}(A_+^sA_-^{1-s})$ is symmetric under $s\leftrightarrow1-s$. Expansion in eigenbases expresses it as a nonnegative weighted sum of exponentials, proving convexity; its minimum is at $s=1/2$. The resolved direct sum has the same symmetry and midpoint overlap $1-p_1g(V_1)$. Now $g(V)/V^2$ increases for $V>0$, so $g(v)\le p_1^2g(V_1)<p_1g(V_1)$. The quantum Chernoff theorem of Audenaert et al., [arXiv:quant-ph/0610027v1, §II, equations (1)–(2)](https://arxiv.org/html/quant-ph/0610027v1#S2), identifies these overlaps with the optimal collective exponents and proves (99.7). These are fixed-pair iid exponents. Their small-$\delta$ leading coefficients are respectively $4c^2\mathbb EV^2/(1+2c)$ and $4c^2v^2/(1+2c)$, again with ratio $7/4$; the Fisher-attaining one-copy measurement above does not assert attainment of the collective exponent. $\square$

## 100. A sufficient condition for attainment at a smaller product time

**Proposition 100.1 (no external negative neighbor at critical sites).** Fix the finite physical data of §88 and $1<p<r<\infty$, and let $t_*=t_{\rm prod}$ be Theorem 89.2's singleton product time. Call a site critical when its coherence inequality (89.3) is equality at $t_*$. If every critical site has no later negative neighbor, then a neighborhood of the identity in normalized faithful positive singleton products satisfies $\|P_{t_*}X\|_{r,D}\le\|X\|_{p,D}$, strictly off the scalar identity. This sufficient condition allows $t_*<T_{\rm full}$.

Proof. The last site has no later negative neighbor and its coherence crossing is at least $\tfrac12\log[(r-1)/(p-1)]$, by $B_\beta(r)/B_\beta(p)\ge(r-1)/(p-1)$. The diagonal crossing is $\tfrac14\log[(r-1)/(p-1)]$. Thus the diagonal inequalities are strict at $t_*$ and the critical set $C$ is nonempty. Write $B$ for its complement and $X=\bigotimes_i(I+H_i)$ with $\operatorname{Tr}(d_iH_i)=0$. The function $F(H)=\log\|X\|_{p,D}-\log\|P_{t_*}X\|_{r,D}$ is real analytic near zero.

On the algebra arbitrary at $C$ and diagonal at $B$, no earlier jump string can contain a critical site: that would give it a later negative neighbor. Every remaining string commutes with this algebra and squares to $I$. Each actual dissipator consequently agrees there with its one-site dissipator; the algebra is invariant under their local sum. Norm multiplicativity gives $F$ as the sum of one-site log-norm differences on this algebra. For $i\in C$, its scalar crossing is exactly its one-qubit sharp time. The inherited [Theorem 16.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#16-the-exact-sharp-local-time-for-positive-inputs) applied to one site gives $F(H_C,0)\ge0$, strictly unless $H_C=0$, near zero.

Factorization also makes every diagonal $B$ derivative vanish at $(H_C,0)$, since each centered one-site first derivative at $I$ vanishes. For an off-diagonal direction at a site of $B$, local conjugation by $Z$ fixes $(H_C,0)$ and negates that direction. Each jump acquires at most a scalar sign, so both the semigroup and the weighted norms respect this conjugation and that derivative vanishes too. For the centered coordinates $H_i=x_i\operatorname{diag}(b_i,-a_i)+\zeta_i e_i+\overline\zeta_i e_i^\ast$, Lemma 89.1 and Theorem 89.2 give the $i\in B$ Hessian block in $(x_i,\Re\zeta_i,\Im\zeta_i)$ as

$$
\operatorname{diag}\!\left(a_ib_i\Delta_d,\;2\sqrt{a_ib_i}\Delta_i,\;2\sqrt{a_ib_i}\Delta_i\right),\quad
\Delta_d=(p-1)-(r-1)e^{-4t_*}>0,\quad
\Delta_i=B_{\beta_i}(p)-B_{\beta_i}(r)T_i(t_*)>0,
$$

with $T_i$ from (88.4). Thus the $B$ Hessian is positive definite. Continuity preserves a positive lower bound near zero. Taylor's formula in $H_B$ therefore gives $F(H_C,H_B)\ge F(H_C,0)+\kappa\|H_B\|^2$ for some $\kappa>0$ in a small neighborhood. This proves the result. If $B$ is empty, factorization suffices.

For an explicit strictly improved attained time use two modes with $\varepsilon_{12}=-1$, $p=2$, $r=4$, unbiased second site, and finite first bias satisfying $B_{\beta_1}(4)=8$. Site 1's crossing is $\log8/6$ and site 2's is $\log3/2$, so $t_*=\log3/2<T_{\rm full}=\log8/2$. Only site 2 is critical, and it has no later neighbor. Thus this model attains its smaller local product endpoint, whereas the different faithful pair of §96 violates at its own endpoint. This is a sufficient condition, not a classification of all product endpoints. $\square$

The calculations in §§99–100 are repository-derived consequences of the literal Wu model; no exhaustive literature novelty claim is made. Wu [arXiv:2610.33686v1, (3.20)–(3.27)](https://arxiv.org/html/2610.33686v1) supplies the model, and Audenaert et al. supply the cited collective Chernoff theorem. The inherited one-qubit endpoint is attributed separately above. Author proofs are [endpoint-decision-transfer.txt](../../wu-phase-complete-orbit-20261205/endpoint-decision-transfer.txt) and [attained-product-endpoint.txt](../../wu-phase-complete-orbit-20261205/attained-product-endpoint.txt); the fresh [exact replay](../../wu-phase-complete-orbit-20261205/endpoint-decision-replay.py) reproduces its [output](../../wu-phase-complete-orbit-20261205/endpoint-decision-replay-output.txt). Its 16 symbolic dual identities, curved output, Fisher threshold, two-copy block and Chernoff polynomial checks are finite exact evidence; the general attainment condition rests on the proof above. Independent sshx CLI review checked the literal recursive source and a separate exact $16\times16$ dual identity, both singular-value branches and a positive exact transverse Hessian; its high-precision physical-pair diagnostics are numerical evidence. The research coordinator authorized this scoped appendix after review. Authorship and Apache-2.0 provenance follow §98, with the cited articles retaining their source licenses.

These are ordinary mathematical claims about actual positive physical inputs. All-density Wu Conjecture 3.14 and (3.54) remain open. The existing [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) remains the formalization thread; no Lean/kernel verification or frozen status is asserted, and prior atom dispositions are preserved.

## 追加锚（本行以下为增补区）

## 101. Marginal-coupled scalar bounds for the physical cubic deficit

This appendix follows [Theory #443](https://github.com/the-omega-institute/trureturing-source-theories/pull/443), revision `dec8be9f58a8731f6506329d1f9d3af944efc3f1`, and preserves §§1–100. It returns to the original two-mode cubic inequality of [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). Use warm-first occupation order $00,01,10,11$, ordinary traces and tensor partial traces, and

$$
\begin{gathered}
a=1/9,\quad b=8/9,\quad d_w=\operatorname{diag}(a,b),\quad d_c=\operatorname{diag}(1,4096)/4097,\quad D=d_w\otimes d_c,\\
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad J_w=e\otimes I,\quad J_c=Z\otimes e,\\
\alpha=\frac{255}{1456\log2},\quad \theta=\frac{71}{156}=1-\frac{\alpha(16)}{\alpha(2)},\quad \gamma=\frac9{4\cdot4097}.
\end{gathered}\tag{101.1}
$$

For a complex trace-one PSD state $\rho$, let $E_w=E_2(\rho;J_w)$, $E_c=E_{16}(\rho;J_c)$ and

$$
\begin{aligned}
E_t(\rho;J)&=\frac9{4(1+t^3)}\left[\operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right],\\
\Delta&=E_w+E_c-\alpha D_{\rm rel}(\rho\Vert D),\qquad
\sigma=\operatorname{Tr}_{w}\rho,\quad s=\lambda_{\min}(\sigma),\quad q=\sigma_{00},\quad
\tau=\operatorname{Tr}_{c}\rho,\quad w=\tau_{00}.
\end{aligned}\tag{101.2}
$$

Here $q$ is the physical cold empty occupation; $s$ is a marginal eigenvalue and is not substituted for $q$. Logarithms are natural and spectral powers include zero eigenvalues. For a nonzero PSD observable $H$, $Y=D^{1/6}HD^{1/6}$ and $\rho=Y^3/T$, $T=\operatorname{Tr}Y^3$, identify the original homogeneous Wu deficit with $T\Delta$; conversely $H=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every state. At $H=0$ the homogeneous deficit is zero.

The inherited square-root identities are those of [occupation-transfer §45.2](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#452-joint-bound-with-the-physical-warm-gain). In warm blocks put

$$
X=\sqrt\rho=\begin{pmatrix}A&C\\C^\ast&B\end{pmatrix},\quad
T_0=\sqrt a A+\sqrt b B,\quad W=\sqrt b A-\sqrt a B,\quad
p=1-\operatorname{Tr}T_0^2.
$$

Then $T_0,W$ are Hermitian, $T_0\succeq0$, and

$$
\sigma=T_0^2+W^2+CC^\ast+C^\ast C,\qquad
p=\|W\|_{\rm HS}^2+2\|C\|_{\rm HS}^2,\qquad
E_w\ge2(\|C\|_{\rm HS}^2+\|W\|_{\rm HS}^2)\ge p.\tag{101.3}
$$

**Theorem 101.1 (all-rank marginal-coupled finite bound).** Let $x_1,\ldots,x_4\ge0$ be the eigenvalues of $X$, with $\sum_i x_i^2=1$. For each of the 24 permutations $\pi$ placing them in slots $(w,c)\in\{0,1\}^2$, put

$$
s_\pi=x_{\pi(0,0)}^2+x_{\pi(1,0)}^2,\qquad
u_{\pi,c}=\sqrt a\,x_{\pi(0,c)}+\sqrt b\,x_{\pi(1,c)}.
$$

In the convex hull of $(s_\pi,u_{\pi,0},u_{\pi,1})$, intersect the first coordinate with the actual $s$. Let $M(x;s)$ be the maximum of $u_0^2+u_1^2$ on this nonempty section and put $d=1-M(x;s)$. Then $0\le d\le1$ and every such state, including ranks 1–4, repeated eigenvalues and complex eigenframes, satisfies

$$
E_w\ge p\ge1+d-\sqrt{1+d^2}\ge d-d^2/2.\tag{101.4}
$$

The maximum is obtained among the input points with $s_\pi=s$ and all pair-segment intersections whose first coordinates bracket $s$. If the actual warm occupation is retained by adjoining $w_\pi=x_{\pi(0,0)}^2+x_{\pi(0,1)}^2$ and sectioning at $(s,w)$, the same bound holds with the resulting smaller maximum; at most three placements are needed for each candidate vertex.

Proof. Choose a cold eigenbasis of the same $\sigma$, with $s$ first, and keep the original warm occupation basis. If $v_i$ is an orthonormal eigenbasis of $X$, the squared overlaps $B_{(w,c),i}=|\langle w,c|v_i\rangle|^2$ are doubly stochastic. The diagonals of $X$ and $\rho=X^2$ are respectively $Bx$ and $Bx^2$ with the same $B$. Birkhoff's theorem expresses $B$ as a convex combination of permutation matrices. With the same weights the actual point $(s,(T_0)_{00},(T_0)_{11})$ belongs to the stated section. This also proves nonemptiness at spectral ties and $s=1/2$, for any chosen marginal eigenbasis. Weighted Cauchy–Schwarz gives $u_{\pi,0}^2+u_{\pi,1}^2\le\sum_i x_i^2=1$; convexity gives the same on their hull, so $d\in[0,1]$.

The simplex weights have constraints $\sum t_\pi=1$ and $\sum t_\pi s_\pi=s$. A vertex has support at most two: with three positive weights the corresponding two-row columns are linearly dependent, giving a nonzero feasible perturbation in both signs. The compact weight polytope is the convex hull of its vertices, and the objective is convex. Thus its maximum occurs at an image of a vertex. Equal first coordinates at $s$ need only their endpoints. With the extra warm constraint the same argument has three rows and support at most three.

In this cold eigenbasis let $u_c=(T_0)_{cc}$ and $R=\sigma-T_0^2\succeq0$, $\operatorname{Tr}R=p$. Since $\sigma$ is diagonal,

$$
(u_0+u_1)|(T_0)_{01}|=|(T_0^2)_{01}|=|R_{01}|\le p/2,
\qquad (u_0+u_1)^2\ge\operatorname{Tr}T_0^2=1-p.
$$

The second inequality follows from $u_0u_1\ge|(T_0)_{01}|^2$, by positivity of $T_0$. For $p<1$,

$$
1-p=u_0^2+u_1^2+2|(T_0)_{01}|^2\le1-d+\frac{p^2}{2(1-p)}.
$$

Hence $p^2-2(1+d)p+2d\le0$, yielding the lower root in (101.4). Finally $\sqrt{1+d^2}\le1+d^2/2$. The case $p=1$ is immediate. $\square$

Birkhoff is an inherited result, already provided by Mathlib's `doublyStochastic_eq_convexHull_permMatrix` in [Mathlib/Analysis/Convex/Birkhoff.lean](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/Convex/Birkhoff.lean). This appendix supplies the coupled use of the same overlap matrix and the subsequent bounds as analytic proofs; it supplies no new Lean declaration. The convex hull relaxes physical compatibility, so its exact scalar maximum is not an assertion that each maximizing point is physically realizable with the full marginal.

## 102. Exact scalar slice and a thermal rank-two spectral sector

**Proposition 102.1 (exact closed slice of the scalar optimization).** If $\operatorname{spec}\rho=(b,a,0,0)$ and $0\le s\le23/1000$, then for $k=(9-\sqrt8)/8$ the maximum in Theorem 101.1 is exactly

$$
M(x;s)=s^2+(1-ks)^2,\qquad d=2ks-(1+k^2)s^2,\qquad
E_w\ge\frac{77}{50}s-3s^2.\tag{102.1}
$$

Proof. The permutation first coordinates are $0,a,b,1$. At these four levels the coordinatewise maxima of the nonnegative pair $(u_0,u_1)$ are, respectively,

$$
(0,1),\quad(\sqrt8/9,8/9),\quad(8/9,\sqrt8/9),\quad(1,0).
$$

Each maximum pair is one allowed placement. Since $s<a$, a section vertex with two distinct first coordinates has level zero as its lower endpoint. Replacing endpoints by their coordinatewise maxima can only increase the objective. The three possible upper levels give the attainable intersection points

$$
(\sqrt8s,1-s),\qquad(s,1-ks),\qquad(s,1-s).
$$

The middle dominates the third because $k<1$. Its squared norm minus the first's is $2(1-k)s-(8-k^2)s^2\ge0$: $3/4<k<4/5$ and $8s\le184/1000<2/5$. At $s=0$ the result follows from the level-zero maximum. This proves the exact $M$. Now $77/100<k<4/5$, $d\le2ks$, and (101.4) gives

$$
E_w\ge d-d^2/2\ge2ks-(1+3k^2)s^2\ge(77/50)s-3s^2.
$$

This is an exact solution of the specified scalar slice, with a certified energy consequence. $\square$

A bound using only this thermal joint spectrum cannot force positive warm energy: $d_w\otimes|v\rangle\langle v|$ has the same spectrum and exactly $E_w=0$, for every pure cold vector $v$, while $E_w\ge0$ for all states. Its minimum warm energy over the isospectral orbit is therefore zero. No unpublished predecessor result is needed for this observation.

**Theorem 102.2 (all-frame thermal sector above a marginal floor).** Every complex trace-one PSD state with $\operatorname{spec}\rho=(8/9,1/9,0,0)$ and $s\ge11/2000$ has $\Delta>0$, at every physical cold occupation $q$ and every eigenframe.

Proof. The actual conditional warm estimate and bulk cold estimate of [occupation-transfer §44, Theorems 44.1–44.2](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#44-cold-and-warm-occupation-cuts-for-wus-cubic-car-deficit) give, for $q\le1/5$,

$$
\Delta>(1-\theta)J_w^{\rm gain}+\theta E_w-\frac{243}{64000}
\ge\theta E_w-\frac{243}{64000},\qquad
J_w^{\rm gain}=E_w(\rho)-E_w(P_c\rho)\ge0.\tag{102.2}
$$

Here $P_c$ is pinching in the physical cold occupation basis. Explicitly the source conditional term satisfies $C_w(P_c\rho)+J_w^{\rm gain}\ge\theta E_w+(1-\theta)J_w^{\rm gain}$, while its signed remainder exceeds $-(27/1000)\gamma16^2\ge-243/64000$. This is the source's $\theta$ and conditional entropy estimate, with its actual gain retained before being dropped as nonnegative.

On $11/2000\le s\le23/1000$ the polynomial $(77/50)s-3s^2$ is increasing and

$$
\theta\left[\frac{77}{50}\frac{11}{2000}-3\left(\frac{11}{2000}\right)^2\right]>\frac{243}{64000}.
$$

Thus (102.1)–(102.2) give positivity. For $s\ge23/1000$, use [Theorem 45.2](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#452-joint-bound-with-the-physical-warm-gain). For $q\ge1/5$, use the complete occupation sectors [Theorems 42.2 and 40.1, as combined in Corollary 44.3](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#442-warm-bounds-and-the-remaining-window). The sectors cover all ranks and phases on those domains, so they apply to the present spectrum without an eigenframe restriction. $\square$

## 103. Same-marginal entropy and the low thermal rank-two sector

**Theorem 103.1 (physical near-diagonal thermal sector).** For the same thermal joint spectrum, every state with $0\le s\le11/2000$ and $0\le q-s\le1/400$ has $\Delta>0$, including $q=s=0$. Together with Theorem 102.2 this certifies every such thermal rank-two state with $q-s\le1/400$, and every physical $q$ when $s\ge11/2000$.

Proof. Let $h(t)=-t\log t-(1-t)\log(1-t)$ and $x=\lambda_{\min}(\tau)$. In a cold eigenbasis the two warm diagonal blocks of $\rho$ are PSD matrices $A_0,A_1$ of traces $s,1-s$. Min–max for the two-dimensional compression gives $\lambda_{\min}(A_1)\le\lambda_2(\rho)=a$, hence

$$
x=\lambda_{\min}(A_1+A_0)\le\lambda_{\min}(A_1)+\|A_0\|\le a+s.
$$

Concavity and the tangent to $h$ at $a$ give the same-marginal entropy estimate

$$
S(\tau)-S(\rho)=h(x)-h(a)\le h'(a)(x-a)=\log8(x-a)\le s\log8.\tag{103.1}
$$

For $r=1/3,2/3$, Lieb's joint trace concavity makes $\operatorname{Tr}(U^rJ_wV^{1-r}J_w^\ast)$ concave in the positive pair $(U,V)$. Restricting to $U=V=\rho$ proves concavity of both actual mixed traces in (101.2). The linear term and their negative coefficients make the actual $E_w$ convex; continuity extends this to singular PSD matrices. Every cold conjugation commutes with $J_w$ and its two projections, so it preserves this functional. In particular, for the four Pauli unitaries $\mathcal P=\{I,\sigma_x,\sigma_y,Z\}$,

$$
\frac14\sum_{U\in\mathcal P}(I\otimes U)\rho(I\otimes U^\ast)=\tau\otimes I/2.
$$

On this tensor product the linear term factors by $\operatorname{Tr}(I/2)=1$. The cold factors in each mixed trace multiply to $(I/2)^r(I/2)^{1-r}=I/2$, again of trace one. Thus $E_w(\tau\otimes I/2)=E_w(\tau)$ with the same warm coefficient $9/[4(1+2^3)]$. Jensen gives $E_w(\rho)\ge E_w(\tau)$. Wu's one-mode inequality at the same actual $\tau$ and reference $d_w$ therefore yields

$$
\alpha D_{\rm rel}(\tau\Vert d_w)\le(1-\theta)E_w(\tau)\le(1-\theta)E_w(\rho).
$$

Since $D_{\rm rel}(\tau\Vert d_w)=(w-a)\log8-[S(\tau)-h(a)]$, (103.1) implies

$$
E_w-\alpha(w-a)\log8\ge\theta E_w-\alpha s\log8.\tag{103.2}
$$

The full entropy at this spectrum is exactly

$$
D_{\rm rel}(\rho\Vert D)=(w-a)\log8+\log(1+16^{-3})+3q\log16.\tag{103.3}
$$

No marginal has been replaced by a diagonal surrogate in (103.1)–(103.3).

For the literal signed cold jump put $P=J_cJ_c^\ast=I\otimes|0\rangle\langle0|$. In the actual two-dimensional support eigenbasis write $u_i=\langle\psi_i,P\psi_i\rangle$ with masses $\lambda_i\in\{a,b\}$. The squared $J_c$ row restricted to this support is at most $u_i$, because summing it over a full orthonormal basis gives $\langle\psi_i,J_cJ_c^\ast\psi_i\rangle=u_i$. Therefore

$$
\begin{aligned}
\operatorname{Tr}(\rho^{2/3}J_c\rho^{1/3}J_c^\ast)&\le b^{1/3}\sum_i\lambda_i^{2/3}u_i\le2\sum_i\lambda_i u_i=2q,\\
\operatorname{Tr}(\rho^{1/3}J_c\rho^{2/3}J_c^\ast)&\le b^{2/3}\sum_i\lambda_i^{1/3}u_i\le4\sum_i\lambda_i u_i=4q.
\end{aligned}
$$

Here $(b/a)^{1/3}=2$ and $(b/a)^{2/3}=4$; the row sums keep the physical parity sign inside $J_c$. Thus

$$
E_c\ge\gamma[1+4095q-256(2q)-16(4q)]=\gamma(1+3519q).
$$

Set $c_0=\gamma-\alpha\log(1+1/4096)$ and $\kappa=12\alpha\log2-3519\gamma$. Combining this with (103.2)–(103.3) and (102.1) gives

$$
\Delta\ge c_0-\kappa(q-s)+\left[\theta\frac{77}{50}-\alpha\log8-\kappa\right]s-3\theta s^2.\tag{103.4}
$$

All coefficients except $c_0$ reduce to rationals, since $\alpha\log2=255/1456$. Direct rational comparisons give

$$
0<\kappa<17/100,\qquad \theta(77/50)-3(255/1456)-\kappa>0.
$$

Also $\log2>2/3$ and $\log(1+t)<t$ give $c_0>\gamma-(3/2)(255/1456)/4096>48/100000$. Consequently throughout the asserted closed rectangle,

$$
\Delta>\frac{48}{100000}-\frac{17}{100}\frac1{400}-3\theta\left(\frac{11}{2000}\right)^2>0.
$$

This includes all complex phases and the singular marginal endpoint. $\square$

## 104. Exact signed fixture, sources and scope

**Proposition 104.1 (coherent fixture beyond the energy-only threshold).** Put $s=1/1000$ and

$$
|\psi\rangle=i\sqrt{s/b}|00\rangle+\sqrt{1-s/b}|11\rangle,\qquad
\rho=b|\psi\rangle\langle\psi|+a|01\rangle\langle01|.
$$

This is a physical complex rank-two state with joint spectrum $(b,a,0,0)$, cold marginal $\operatorname{diag}(s,1-s)$, and warm occupation $w=a+s$. It obeys $E_w=9s/4$, $E_c=\gamma(1+3963s)$ and $\theta E_w<243/64000$, but (103.4) certifies $\Delta>0$. It lies inside the previously incomplete full occupation-fiber range $1/10240<q<271/4000$ of occupation-transfer §64.

Proof. In support order $(|01\rangle,|\psi\rangle)$, the restricted physical jumps are

$$
J_w\big|_{\rm supp}=\begin{pmatrix}0&\sqrt{1-s/b}\\0&0\end{pmatrix},\qquad
J_c\big|_{\rm supp}=\begin{pmatrix}0&0\\-i\sqrt{s/b}&0\end{pmatrix}.
$$

The orthogonal support vectors have masses $a,b$, respectively. Substitution in (101.2), with cube-root mass ratio two, gives

$$
\begin{aligned}
E_w&=\tfrac14[1+7(a+s)-16a(1-s/b)]=9s/4,\\
E_c&=\gamma[1+4095s-256(4a)(s/b)-16(2a)(s/b)]=\gamma(1+3963s).
\end{aligned}
$$

The marginals follow directly from the displayed state, and the strict rational energy-threshold comparison is checked in the replay. Its $q=s$ meets Theorem 103.1, although (102.2) alone with the actual energy does not certify it. The spectrum-only zero bound follows from the direct thermal-product construction after Proposition 102.1; Theorem 101.1 instead gives a positive lower bound at this $s$. $\square$

Wu, [arXiv:2610.33686v1, Theorem 3.1 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54), supplies the original coefficient, normalization and one-mode inequality. The published repository inputs are [occupation-transfer §44](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#44-cold-and-warm-occupation-cuts-for-wus-cubic-car-deficit), including the actual $\theta$ and conditional warm entropy estimate; [§45.2](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#452-joint-bound-with-the-physical-warm-gain), including the square-root energy and marginal identities; and its §§40.1,42.2,44.3 occupation sectors. Birkhoff, min–max and entropy concavity are inherited mathematical inputs. The new coupled scalar bound, exact scalar slice, same-marginal thermal entropy certificate and fixture are repository-derived research contributions, with no exhaustive literature novelty assertion.

The retained [author proof](../../wu-phase-complete-orbit-20261205/marginal-transport/proof.txt) is self-contained for these new steps. Its publication version replaces an unpublished predecessor pointer by the explicit thermal-product zero argument and spells out the compression step. The author's [exact replay](../../wu-phase-complete-orbit-20261205/marginal-transport/replay.py) is retained byte for byte and a fresh Python 3/SymPy execution reproduces the [output](../../wu-phase-complete-orbit-20261205/marginal-transport/replay-output.txt). It verifies all 12 distinct permutation placements, the rational coefficient and strict-margin comparisons, the literal complex support jumps and both exact signed fixture energies. The general quantifiers rest on the analytic proofs above.

An [independent ChatGPT Pro audit](../../wu-phase-complete-orbit-20261205/marginal-transport/oracle-audit.txt) checked the initial proof's common-overlap hull, exact scalar slice, entropy compression, signed cold traces and rational margins. It left the near-diagonal theorem conditional on explicit convexity, cold twirling and tensor normalization for the actual warm functional, and requested the literal fixture-energy substitution. The revised author proof and the proof of Theorem 103.1 supply all three averaging steps directly by Lieb concavity, the four Pauli conjugations and trace-one cold factors; Proposition 104.1 displays the exact energy substitutions. The research coordinator supplied the averaging repair, which was checked in this publication pass. The retained audit predates that repair; no later Pro approval is asserted.

The existing formalization thread is [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256). A focused candidate starts with the same-overlap Birkhoff coupling and the two-/three-support section bound, reusing Mathlib's existing Birkhoff theorem, then formalizes (101.4), (102.1) and the same-marginal entropy/rank-two estimates (103.1)–(103.4). The author artifacts and new contributions are under the repository's [Apache-2.0 license](../../../../LICENSE); Wu's article retains its [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). No new Lean/kernel proof or frozen membership is asserted; native intake leaves the new claims outstanding for formalization.

This is an analytic physical slice of the original cubic problem. Other joint spectra and the remaining thermal sector with $s<11/2000$ and $q-s>1/400$ are not settled by these new estimates. Complete occupation fibers may remain incomplete even when this rank-two slice is certified. The unrestricted unequal-odds two-mode inequality (3.54) and full Conjecture 3.14 remain open. The independent reverse-deficiency problem and other searches are outside this appendix.

## 追加锚（本行以下为增补区）

## 105. Exact finite recovery after erasing the Wu spectator

This append follows [Theory #444](https://github.com/the-omega-institute/trureturing-source-theories/pull/444), revision `753c3a24943c8df6eacb7d277811482ed49fd5c2`, and preserves §§1–104. It quantitatively sharpens the reverse-deficiency bounds for the identical physical endpoint of §99: the answer below is the exact minimum over unrestricted common CPTP recovery maps. Its phase version uses the same generator, diagonal correction and contrast. The marginal spectral problem of §§101–104 is separate.

Write $X=E_{01}+E_{10}$ and $Z=\operatorname{diag}(1,-1)$. First take $d=\operatorname{diag}(a,b)$, $0<a\le b$, $a+b=1$, $0<p<1$, and $0\le H\le p\sqrt{ab}$. The erased input and resolved target are

$$
\tau_\pm=d\pm HX\in M_2,\qquad
\rho_\pm=[(1-p)d]\oplus[pd\pm HX]\in M_2\otimes M_2,
\qquad
\epsilon=\min_{R\ {\rm CPTP}}\max_{s=\pm}\tfrac12\|R(\tau_s)-\rho_s\|_1.
\tag{105.1}
$$

The direct sum orders inactive and active output flags. There is one normalized qubit input and no input flag. In particular $pd\pm HX$ is an output target block, never an input to the active branch. The bound on $H$ is exactly target positivity, and equality is allowed. Compactness of the finite-dimensional Choi set and continuity give the minimum. No output-marginal preservation is imposed.

**Theorem 105.1 (exact CP capacity and unrestricted binary minimum).** For $u,v\ge0$, $m=u+v\le1$, the largest possible real coefficient $(A(X))_{01}$ of a CP trace-nonincreasing map with $A(d)=\operatorname{diag}(u,v)$ is

$$
C(u,v)=\begin{cases}
\sqrt{uv/(ab)},&\min(u,v)\le a,\\
\sqrt{a(m-a)/(ab)},&\min(u,v)\ge a.
\end{cases}
\tag{105.2}
$$

These branches agree at their boundary; $C$ is concave and $0\le C\le1$. The exact arbitrary-CPTP answer is the attained convex minimum

$$
\epsilon=\min_{u,v\ge0,\ u+v\le1}\frac12\left\{|m-p|+
\max\left[|m-p|,\sqrt{(u-v-p(a-b))^2+4H^2(1-C(u,v))^2}\right]\right\}.
\tag{105.3}
$$

Proof. Pinch the output by its two flag projections. The targets are fixed, so contractivity cannot increase either error. Every resulting channel has CP block maps
$`A_j(T)=(I\otimes\langle j|)R(T)(I\otimes|j\rangle)`$ with $`A_0^*(I)+A_1^*(I)=I`$; conversely every such pair gives a CPTP flagged channel. Average with simultaneous input/output $Z$ conjugation, which exchanges the labels, and then with the map obtained by entrywise conjugating all Kraus matrices. Both averages remain CPTP and cannot increase the maximum error. Each branch is now real and parity covariant. The active branch has $A(d)=\operatorname{diag}(u,v)$ and $A(X)=qX$.

Parity splits its Choi matrix into diagonal and antidiagonal Kraus sectors. Let $U,W$ be the active output populations supplied by the input column of mass $a$, and $L=u-U$, $B=v-W$ those supplied by the column of mass $b$. With $n=U+W$, trace nonincrease requires

$$
\max(0,m-b)\le n\le\min(a,m),\qquad U,W,L,B\ge0.
\tag{105.4}
$$

Cauchy–Schwarz within the Choi sectors gives $q\le(\sqrt{UB}+\sqrt{WL})/\sqrt{ab}$. Equality is attained by

$$
K_d=\operatorname{diag}(\sqrt{U/a},\sqrt{B/b}),\qquad
K_a=\begin{pmatrix}0&\sqrt{L/b}\\\sqrt{W/a}&0\end{pmatrix},
\qquad K_d^*K_d+K_a^*K_a=\operatorname{diag}(n/a,(m-n)/b)\le I.
\tag{105.5}
$$

Row and column Cauchy bounds on the numerator are respectively $\sqrt{uv}$ and $\sqrt{n(m-n)}$. If $\min(u,v)\le a$, the intervals $[\min(u,v),\max(u,v)]$ and $[\max(0,m-b),\min(a,m)]$ intersect. Indeed $m\le a+b$ and $\min(u,v)\le a\le b$ give all cross-endpoint inequalities. Choose an intersection point $n=tu+(1-t)v$, $0\le t\le1$, and set $U=tu$, $W=(1-t)v$, $L=(1-t)u$, $B=tv$. This attains $\sqrt{uv}$. When $u=v$ one may take $t=1/2$; zero populations follow directly or by continuity. If $\min(u,v)>a$, then $a<m/2$ and the column bound increases up to $n=a$. Set

$$
U=\frac{a(v-a)}{m-2a},\qquad W=a-U,\qquad L=u-U,\qquad B=v-W.
$$

These are nonnegative and attain $\sqrt{a(m-a)}$. This proves (105.2), including both kink lines, their intersection and masses zero and one. The column bound and (105.4) imply $C\le1$. Mixing attaining branches proves concavity under affine mixing of $(u,v)$.

For any such active branch replace the inactive branch by

$$
B_0(T)=\operatorname{Tr}[(I-A^*(I))T]d.
\tag{105.6}
$$

It is CP and completes $A$ to a trace-preserving flagged map. Its effect is diagonal by parity, so its output on either $\tau_\pm$ is $(1-m)d$. Its error norm is $|m-p|$, the minimum permitted by its trace. Explicit inactive Kraus operators, for $I-A^*(I)=\operatorname{diag}(e_0,e_1)$, are $\sqrt{d_{ii}e_j}|i\rangle\langle j|$, embedded in flag zero. No cancellation of the entire active population-error vector is required.

For a Hermitian $2\times2$ matrix of trace $t$, diagonal difference $y$ and off-diagonal entry $z$, the trace norm is $\max(|t|,\sqrt{y^2+4|z|^2})$. Since $q\le C\le1$, the active coherence error is minimized by $q=C$. Equations (105.5)–(105.6) therefore attain precisely (105.3), while the preceding inequalities give its lower bound for every channel. Finally $1-C\ge0$ is convex. Its Euclidean norm with an affine first coordinate is convex, as are the displayed maximum and sum. This proves the convexity assertion. $\square$

## 106. The globally optimal scalar filter and its cubic improvement

**Theorem 106.1 (one-variable solution throughout the positivity domain).** Under (105.1), put

$$
U_{\max}=\min(a,p/2),\qquad
C_p(u)=\sqrt{\frac{u(p-u)}{ab}},\qquad
F(u)=(u-pa)^2+H^2(1-C_p(u))^2,\quad pa\le u\le U_{\max}.
\tag{106.1}
$$

There is a unique minimizer $u_*$. The exact value (105.3) and an attaining common CPTP map are

$$
\epsilon=\sqrt{F(u_*)},\qquad
K=\operatorname{diag}\left(\sqrt{u_*/a},\sqrt{(p-u_*)/b}\right),\qquad
R(T)=[\operatorname{Tr}((I-K^*K)T)d]\oplus[KTK^*].
\tag{106.2}
$$

At $H=0$, $u_*=pa$ and $\epsilon=0$. At $a=b$, $u_*=pa=p/2$ and $\epsilon=H(1-p)$. Otherwise $u_*>pa$, and with

$$
Q(u)=u-pa-H^2(1-C_p(u))C_p'(u),\qquad
C_p'(u)=\frac{p-2u}{2abC_p(u)},
\tag{106.3}
$$

$u_*$ is the unique interior zero of $Q$ if $Q(U_{\max})>0$, and is $U_{\max}=a$ if $Q(U_{\max})\le0$. The latter case requires $p>2a$; equality in the endpoint test is included. This theorem has no small-$H$ restriction beyond positivity and includes singular active targets $H=p\sqrt{ab}$.

Proof. First fix $m=p$ in (105.3). Values $u<pa$ are dominated by $pa$, since capacity increases and diagonal error decreases toward $pa$. If $p/2\le a$, every $u>p/2$ is dominated by $p/2$. If $a<p/2$, every $u>a$ is dominated by $a$: capacity is constant on $[a,p-a]$ and smaller beyond it, whereas diagonal error increases. The remaining problem is (106.1). Here $C_p$ is nondecreasing, concave and strictly below one. The first summand makes $F$ strictly convex, and

$$
Q(pa)=-H^2(1-p)\frac{b-a}{2ab}<0\quad(a<b,\ H>0).
\tag{106.4}
$$

If $U_{\max}=p/2$, its derivative test is $Q(U_{\max})=p(1/2-a)>0$ for $a<b$. Hence the only upper endpoint possible in the biased nonzero case is $a<p/2$. This proves the scalar rule and uniqueness on $m=p$.

To certify global optimality with free active mass, write $v=m-u$ and

$$
g(m,u)=\frac12\sqrt{(2u-m-p(a-b))^2+4H^2(1-C(u,m-u))^2}.
$$

This is convex by Theorem 105.1. For $H>0$, at $(p,u_*)$ put $x=u_*-pa$, $D=H(1-C_p(u_*))>0$, $r=x/D$. Positivity ensures $D>0$: if $U_{\max}=a<p/2$, then $C_p(a)=\sqrt{(p-a)/b}<\sqrt p<1$; if $U_{\max}=p/2\le a$, then $C_p(u)\le p/(2\sqrt{ab})\le\sqrt{a/b}\le1$, with strictness also when $a=b$ since $p<1$. Near this point the objective (105.3) is $|m-p|/2+g(m,u)$.

On the product-capacity side let

$$
C_m=\frac{u_*}{2abC_p(u_*)},\qquad
C_u^L=\frac{p-2u_*}{2abC_p(u_*)},\qquad h=HC_u^L,\quad k=2HC_m.
$$

Interior stationarity says $r=h$. At the saturation kink $u_*=a<p/2$, the plateau side has $C_u^R=0$, its $m$ derivative agrees with $C_m$, and the endpoint test gives $0\le r\le h$. Thus in either case a subgradient of $g$ has zero $u$ component and

$$
g_m=-\frac{r+k}{2\sqrt{1+r^2}}.
\tag{106.5}
$$

The balanced case has $x=r=h=0$ and the same formula. The exact identity

$$
(h+k)^2-(1+h^2)=\frac{H^2}{ab}-1\le p^2-1<0
\tag{106.6}
$$

gives $h+k<\sqrt{1+h^2}$. Since $0\le r\le h$ and $t\mapsto\sqrt{1+t^2}-t$ decreases, $r+k<\sqrt{1+r^2}$. Therefore $-1/2<g_m\le0$. Choose $-g_m$ in the $m$ subgradient $[-1/2,1/2]$ of $|m-p|/2$. The resulting full subgradient is zero, proving global optimality over the entire feasible triangle, including the capacity kink. In fact for $H>0$ the strict inequality $|g_m|<1/2$ and the supporting hyperplane show every $m\ne p$ has strictly larger objective; the scalar minimum then fixes the optimal populations.

Finally $u_*\le a$ and $p-u_*\le pb\le b$, so $K^*K\le I$. Direct multiplication on the actual normalized input gives

$$
K(d\pm HX)K^*=\operatorname{diag}(u_*,p-u_*)\pm HC_p(u_*)X.
\tag{106.7}
$$

Its trace is $p$, and the inactive output is exactly $(1-p)d$. Its active error is $\operatorname{diag}(x,-x)\pm H(C_p(u_*)-1)X$, whose half trace norm is (106.2). The $H=0$ case is direct. $\square$

For fixed faithful $d$, the implicit equation (106.3), whose $u$ derivative at $(H,u)=(0,pa)$ is one, gives

$$
\begin{aligned}
u_*-pa&=H^2(1-p)C_p'(pa)+O(H^4),\\
\epsilon&=H(1-p)-\tfrac12H^3(1-p)[C_p'(pa)]^2+O(H^5),\qquad
C_p'(pa)=\frac{b-a}{2ab}.
\end{aligned}\tag{106.8}
$$

When $a<b$, (106.4) proves strict improvement over $H(1-p)$ at every $H>0$, however small. If $d$ moves smoothly by $O(H^2)$, the cubic coefficient is evaluated at its limiting diagonal. Degenerate parameters excluded from (105.1) have direct zero-error answers: $p=0$ or $ab=0$ forces $H=0$, while $p=1$ uses the identity in the active flag.

## 107. Identical curved Wu endpoints and simultaneous phase recovery

**Corollary 107.1 (exact physical endpoint and three-phase optimum).** Retain §99's actual Gibbs data, jumps and curved path. To distinguish its initial diagonal from the diagonal in Theorem 106.1, write

$$
\begin{gathered}
c=1/49727,\quad a_0b_0=c^2,\quad a_0<b_0,\quad a_0+b_0=1,\quad p=4/7,\quad d_2=\operatorname{diag}(3/7,4/7),\\
D=\operatorname{diag}(a_0,b_0)\otimes d_2,\quad J_1=e\otimes I,\quad J_2=Z\otimes e,\quad t_0=\log8/2,\\
X_\phi=e^{i\phi}E_{01}+e^{-i\phi}E_{10},\qquad
\omega_{r,\phi}=D^{1/2}[(I+rX_\phi+r^2\operatorname{diag}(b_0,-a_0))\otimes I]D^{1/2},\quad 0\le r\le1.
\end{gathered}\tag{107.1}
$$

The literal outputs at $t_0$ have erased and resolved forms

$$
\tau_\phi=d_r+H_rX_\phi,\qquad
\rho_\phi=[(1-p)d_r]\oplus[pd_r+H_rX_\phi],\qquad
d_r=\operatorname{diag}(a_r,b_r),\quad
a_r=a_0+c^2r^2/8,\quad b_r=1-a_r,\quad H_r=\frac{cr}{14\sqrt2}.
\tag{107.2}
$$

For an antipodal pair, any cyclic $n$-phase set with $n\ge3$, and the whole phase circle, the exact minimum of the maximum half trace error over one common CPTP recovery is the same value (106.2), with $a=a_r$, $b=b_r$, $H=H_r$. The same map (106.2) attains it on every phase simultaneously. In particular this supplies an actual three-label physical experiment at every $r=|\delta|\le1$.

Proof. Conjugating by $U_\phi=\operatorname{diag}(e^{i\phi/2},e^{-i\phi/2})$ rotates $X$ to $X_\phi$. The jump $J_1$ gains a scalar phase and $J_2$ is fixed, so every dissipator, $D$ and the diagonal correction respect this conjugation. Thus the real-quadrature propagation of (99.1) gives (107.2) in both quadratures. These remain the faithful physical outputs of (107.1), including $r=1$. Also $a_r<2c^2$, $2a_r<p$ and $a_rb_r\ge c^2$, so $H_r\le p\sqrt{a_rb_r}$ for every stated contrast. The binary theorem therefore applies without an additional contrast cutoff.

The diagonal filter $K$ commutes with every $U_\phi$, and its inactive trace-and-prepare branch is phase covariant. Its error is independent of $\phi$, giving the common upper bound. For the lower bound on a cyclic set, first pinch output flags and twirl any recovery over that cyclic group; maximum error cannot increase over the phase orbit. In each flag, the characters on the diagonal subspace, $E_{01}$ and $E_{10}$ are $1,e^{2\pi i/n},e^{-2\pi i/n}$, distinct for $n\ge3$. A complex-linear equivariant branch therefore preserves these three subspaces and commutes with every continuous phase rotation. Its error is constant on the full circle and hence on an antipodal pair, where Theorem 106.1 supplies the lower bound. The full-circle problem contains the cyclic experiment and has the same attaining map. $\square$

For every $0<r\le1$, the exact physical value obeys

$$
0<\epsilon_r<H_r(1-p),\qquad
\lim_{r\downarrow0}\frac{\epsilon_r}{r}=\frac{3c}{98\sqrt2}.
\tag{107.3}
$$

Its cubic improvement is (106.8) with $C_p'(pa_0)=(b_0-a_0)/(2c^2)$. The common diagonal changes by $O(H_r^2)$, so the expansion applies to this same curved path. This exact optimization sharpens §99's linear-order bounds; it does not substitute a different pair of states.

At $r=1$ the optimal filter is saturated, $u_*=A=a_1$. For an algebraic endpoint check put $B=1-A$ and $C_A=\sqrt{(p-A)/B}<\sqrt p<4/5$. The inequalities $A<2c^2$ and $p-2A>p/2$ give $C_p'(A)>p/(4A)$, hence

$$
H_1^2(1-C_A)C_p'(A)>\frac{c^2p}{7840A}>\frac p{15680}>A(1-p).
$$

The final strict rational comparison follows from $c=1/49727$ and $A<2c^2$. This is precisely $Q(A)<0$. Consequently the exact optimizer and value are

$$
K=\operatorname{diag}(1,\sqrt{(p-A)/B}),\qquad
\epsilon_1=\sqrt{A^2(1-p)^2+H_1^2[1-\sqrt{(p-A)/B}]^2}.
\tag{107.4}
$$

Numerical diagnostics give $\epsilon_1\approx2.4790262093100427494\times10^{-7}$ versus $H_1(1-p)\approx4.3529925301526796989\times10^{-7}$, ratio approximately $0.5694993024081968198$. These decimal values illustrate the algebraic formula and do not certify the general minimum.

## 108. Flagged recovery locus, weak-amplitude limit and provenance

**Proposition 108.1 (finite reversibility and sharp weak-amplitude limit).** Let $p_w>0$ be a finite probability law, $d=\operatorname{diag}(a,b)>0$ of trace one, $V_w\in\mathbb R$, and $\ell>0$ with $\ell|V_w|\le\sqrt{ab}$. Set

$$
\rho_\pm=\bigoplus_w p_w(d\pm\ell V_wX),\quad
\tau_\pm=d\pm\ell m_VX,\quad m_V=\sum_wp_wV_w,\quad
S=\sum_wp_w(|V_w|-|m_V|)_+,\quad\eta=\min(a,b).
$$

For the common-channel minimax half trace error,

$$
\frac{\ell S}{1+\ell|m_V|/(2\eta)}\le\epsilon(\ell;d)\le\ell S.
\tag{108.1}
$$

Thus finite exact recovery at nonzero $\ell$ holds iff $V_w$ is constant on the flag support. If $d=d_\ell\to d_0>0$, then $\epsilon(\ell;d_\ell)/\ell\to S$, with deficit from $\ell S$ at most $\ell^2|m_V|S/(2\eta_\ell+\ell|m_V|)$. If every $|V_w|\ge|m_V|$, the exact finite value is $\ell(\mathbb E|V|-|m_V|)=\ell S$, including zero mean, arbitrary signs, ties and singular conditional targets.

Proof. Let $g_w=\operatorname{clip}(V_w/m_V,-1,1)$ when $m_V\ne0$, and $g_w=0$ otherwise. The common CPTP map

$$
R_*(T)=\bigoplus_wp_w[(1+g_w)T/2+(1-g_w)ZTZ/2]
\tag{108.2}
$$

attains error $\ell S$ on both labels. For the lower bound pinch the flags and parity-average, writing branches $A_w(d)=\operatorname{diag}(x_w,y_w)$. If their error is $e$, diagonal pinching and total trace preservation give exactly

$$
\Delta x_w=x_w-p_wa,\quad\Delta y_w=y_w-p_wb,\qquad
\sum_w(\Delta x_w+\Delta y_w)=0,\qquad
\sum_w(|\Delta x_w|+|\Delta y_w|)\le2e.
\tag{108.3}
$$

Kraus Cauchy–Schwarz gives $|(A_w(X))_{01}|\le\sqrt{x_wy_w/(ab)}\le p_w+\Delta x_w/(2a)+\Delta y_w/(2b)$. The norm is at least twice the modulus of an off-diagonal entry. Summing over $\mathcal H=\{w:|V_w|>|m_V|\}$ therefore yields

$$
e\ge\ell S-\frac{\ell|m_V|}{2}\sum_{w\in\mathcal H}(\Delta x_w/a+\Delta y_w/b).
$$

Regard all deviations in (108.3) as one zero-sum list. Its positive part sums to at most $e$; the coefficients in this subset sum lie in $[0,1/\eta]$. Thus that sum is at most $e/\eta$, proving (108.1) and its stated remainder. This uses total trace only, without separate population conservation. Also $S=0$ forces $|m_V|\le\mathbb E|V|\le|m_V|$ with equality, a common weak sign and constant absolute value; hence $V$ is constant. A constant family is recovered by appending its flag law. Finally contractivity and the triangle inequality imply $4e\ge4\ell(\mathbb E|V|-|m_V|)$, matching (108.2) when all $|V_w|\ge|m_V|$. $\square$

For the finite signed-spin dynamics and actual weighted inputs $\Gamma_D(I\pm\delta X_i)$, $0<|\delta|<1$, the inherited transport in §88 gives $\ell=|\delta|\sqrt{a_ib_i}$, the product Gibbs flag law, and

$$
V(w)=e^{-t}\prod_{j>i,\,\varepsilon_{ij}=-1}[z+(1-z)m_jZ_j(w)],\qquad z=e^{-2t},\quad m_j=a_j-b_j.
$$

At $0<t<\infty$, exact recovery holds precisely when every later negative neighbor is unbiased. Each bracket pair sums to $2z>0$; fix nonzero outcomes of the other brackets and vary any biased neighbor to prove nonconstancy. At $t=0$ the multiplier is constant. The weak-amplitude limit requires a faithful limiting $d_0$ and is not asserted uniformly in a singular cold limit.

There is also a signed finite-exact example with exactly (107.1)'s Gibbs data, jumps and curved path, changing only time to $\log64/2$. Its common diagonal is $\operatorname{diag}(a_0,b_0)+r^2c^2Z/64$ and $(V_0,V_1)=(-1/64,5/256)$, of mean $1/224$. Both absolute amplitudes exceed the absolute mean, so Proposition 108.1 gives $\epsilon_r=3cr/224$ for $0\le r\le1$. Appending the original flags and applying $Z$ on flag zero and identity on flag one attains it; the equal-prior trace-contractivity bound is exact.

The unpublished finite-threshold proposal in the earlier working draft is withdrawn. It incorrectly identified the inactive population-error vector with the negative of the whole active vector, imposing an extra output-marginal constraint. Trace preservation gives only the total-trace statement (108.3). The admissible branch (105.6) removes that constraint, and (106.4) disproves any nonzero interval of exact optimality for the linear-order channel in the biased experiment. The capacity saturation in (107.4) is an endpoint of the correct optimizer, not such a threshold.

Wu [arXiv:2610.33686v1, (3.20)–(3.27)](https://arxiv.org/html/2610.33686v1) supplies the signed-spin physical model. The fixed inherited source is [§§99–100 at Theory #443](https://github.com/the-omega-institute/trureturing-source-theories/blob/dec8be9f58a8731f6506329d1f9d3af944efc3f1/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#99-operational-statistics-of-the-same-faithful-curved-endpoint-pair); this append derives the CP capacity, global convex certificate, exact scalar/phase recovery and weak-amplitude estimates. These are repository-derived analytic contributions, without an exhaustive literature novelty assertion. Authorship and Apache-2.0 provenance follow §98; the cited article retains its arXiv license.

The retained author sources are [exact-finite-recovery.txt](../../wu-phase-complete-orbit-20261205/recovery-finite/exact-finite-recovery.txt), [phase-family-recovery.txt](../../wu-phase-complete-orbit-20261205/recovery-finite/phase-family-recovery.txt), [reverse-deficiency-slope.txt](../../wu-phase-complete-orbit-20261205/recovery-finite/reverse-deficiency-slope.txt), [spectator-recovery-criterion.txt](../../wu-phase-complete-orbit-20261205/recovery-finite/spectator-recovery-criterion.txt) and [finite-recovery-correction.txt](../../wu-phase-complete-orbit-20261205/recovery-finite/finite-recovery-correction.txt). A fresh run of the author's [exact replay](../../wu-phase-complete-orbit-20261205/recovery-finite/exact-finite-recovery-replay.py) reproduces its [output](../../wu-phase-complete-orbit-20261205/recovery-finite/exact-finite-recovery-replay-output.txt), including the symbolic capacity and active-mass identities.

The [independent CLI audit](../../wu-phase-complete-orbit-20261205/recovery-finite/independent-audit.txt) approved the replacement theorem and supplied the full-positivity certificate (106.6); its [corrected draft](../../wu-phase-complete-orbit-20261205/recovery-finite/corrected-append.txt), [replay code](../../wu-phase-complete-orbit-20261205/recovery-finite/independent-check.py), [source manifest](../../wu-phase-complete-orbit-20261205/recovery-finite/independent-source-manifest.json) and [results](../../wu-phase-complete-orbit-20261205/recovery-finite/independent-results.json) are retained. The independent run checks Kraus completeness and both capacity branches/kinks, singular targets, literal $16\times16$ physical evolution and contrasts down to $10^{-40}$. Its finite numerical searches and high-precision matrix values are diagnostics; unrestricted optimality rests on the proofs above. The phase extension is proved here by cyclic-character covariance. The publication [phase replay](../../wu-phase-complete-orbit-20261205/recovery-finite/phase-replay.py) and [output](../../wu-phase-complete-orbit-20261205/recovery-finite/phase-replay-output.txt) check normalized filter multiplication, all 16 literal generator covariance identities, exact trine characters and the rational saturation comparisons. The archived independent replay code and manifest preserve the reviewer's original research-directory execution layout; its recorded run is not a fresh run from this publication checkout. The [earlier Pro audit](../../wu-phase-complete-orbit-20261205/recovery-finite/exact-finite-recovery-oracle-audit.txt) accepted the capacity geometry and scalar optimization conditionally, but treated the active output block as an input in its alleged factor-$p$ mismatch. Equations (105.1), (105.6) and (106.7) explicitly settle the input/output normalization and block-channel question. That audit predates the strengthened certificate; no later Pro approval is asserted.

The existing formalization thread is [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256). A focused formalization candidate is (105.2)–(105.6), then the global subgradient certificate and phase-covariant attainment (106.2), (106.6), (107.2). No Lean/kernel verification or frozen membership is asserted; native intake retains new claims as outstanding. The unrestricted all-density Wu Conjecture 3.14 and cubic inequality (3.54) remain open.

## 追加锚（本行以下为增补区）

## 109. Exact directed warm minimum on an attained spectral region

This append follows [Theory #445](https://github.com/the-omega-institute/trureturing-source-theories/pull/445), revision `97140d59fa26fb84a52b568958f17d54b171c1e3`, and preserves §§1–108 and their ledger dispositions. It evaluates the original directed warm cubic energy on an explicit region of joint spectra, then couples its lower bound to the cold marginal of the same physical state. The exact triangle-region optimization is a separate remaining problem.

Use warm-first order $00,01,10,11$ and arbitrary complex trace-one positive semidefinite $4\times4$ states. Fix

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad J_w=e\otimes I,\quad J_c=Z\otimes e,\\
d_t=\operatorname{diag}(1,t^3)/(1+t^3),\quad D=d_2\otimes d_{16},\quad
\gamma_t=\frac9{4(1+t^3)},\quad \alpha=\frac{255}{1456\log2},\quad\theta=\frac{71}{156},\\
E_t(\rho;J)=\gamma_t\left[\operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right],\\
E_w=E_2(\rho;J_w),\quad\Delta=E_w+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D),\quad
\sigma=\operatorname{Tr}_w\rho,\quad q=\sigma_{00},\quad s=\lambda_{\min}(\sigma).
\end{gathered}\tag{109.1}
$$

Powers and $x\log x$ have their continuous values at zero; logarithms are natural and traces ordinary. Write the decreasing joint eigenvalues as $(a^3,b^3,c^3,d^3)/T$, where $a\ge b\ge c\ge d\ge0$ and $T=a^3+b^3+c^3+d^3>0$. Put $r=(a,b,c,d)$ and

$$
\begin{gathered}
k(u,v)=(2u-v)^2(2u+v),\quad A=k(b,a)+k(d,c),\quad B=k(c,a)+k(d,b),\\
H_i=\frac12\left(\sum_{\substack{j<\ell\\j,\ell\ne i}}k(r_\ell,r_j)+3r_i^3\right),\quad
L=\min(A,B,H_1,H_2,H_3,H_4).
\end{gathered}\tag{109.2}
$$

**Theorem 109.1 (six-cost bound and exact paired orbit minimum).** Every physical complex state with this joint spectrum satisfies $E_w\ge L/(4T)$. On the entire spectral region $\min(A,B)\le\min_i H_i$ the exact physical orbit minimum is

$$
\min_{U\in U(4)}E_2\left(U\operatorname{diag}(a^3,b^3,c^3,d^3)U^\ast/T;J_w\right)
=M:=\frac{\min(A,B)}{4T}.
\tag{109.3}
$$

For an $A$ minimum, $\operatorname{diag}(b^3,d^3,a^3,c^3)/T$ attains it; for a $B$ minimum, $\operatorname{diag}(c^3,d^3,a^3,b^3)/T$ attains it. Conjugation by any $I\otimes V$, $V\in U(2)$, preserves attainment. The actual cold marginal has the corresponding two pair sums as eigenvalues, with arbitrary unitary orientation. The statement includes zero eigenvalues, multiplicities and ties, and imposes no occupation restriction.

Proof. In an eigenframe set $K=U^\ast J_wU$ and $W_{ij}=|K_{ij}|^2$. The complementary initial and final projections of $J_w$ give

$$
\sum_j(W_{ij}+W_{ji})=1,\qquad
E_w=\frac1{4T}\sum_{i,j}k(r_i,r_j)W_{ij}.
\tag{109.4}
$$

The first index is the target, the second the source. Indeed the two mixed traces have summands $r_i^2r_jW_{ij}/T$ and $r_ir_j^2W_{ij}/T$, and the occupation term has $(8r_i^3+r_j^3)W_{ij}/T$. Their expansion is exactly $k(r_i,r_j)$.

Relax to all nonnegative $W$ obeying the degree equations in (109.4). For $0\le u\le v$,

$$
\begin{aligned}
k(v,u)-k(u,v)&=(v-u)(7v^2+5uv+7u^2)\ge0,\\
2k(u,v)-k(u,u)-k(v,v)&=(u-v)(13u^2+5uv+v^2)\le0.
\end{aligned}\tag{109.5}
$$

Thus orient every nonloop edge from the higher root to the lower. With $z_{ij}=W_{ij}+W_{ji}$ the equations are $\sum_{j\ne i}z_{ij}+2W_{ii}=1$. Its extreme supports consist of single edges of weight one, loops of weight one half, and odd cycles with edges of weight one half. To prove completeness, a leaf without a loop forces an isolated edge of weight one. After removing these components every graph degree is at least two, with loops counted twice. A component with more edges than vertices has dependent incidence columns, giving a small two-sided perturbation on its positive support. Extremality forbids this. The degree count therefore forces a cycle; an even cycle has an alternating perturbation, whereas an odd cycle has the unique weights one half. A loop is the one-cycle case.

On four vertices the possibilities are two edges, an edge and two loops, four loops, or a triangle and a loop. The second identity in (109.5) replaces two isolated loops by their joining edge without increasing cost. The remaining candidates are three pairings and the four $H_i$. The third pairing $C=k(d,a)+k(c,b)$ is redundant because

$$
C-B=(a-b)(c-d)[2(a+b)+4(c+d)]\ge0.
\tag{109.6}
$$

The relaxed minimum is exactly $L$. This proves the universal lower bound. When $A$ or $B$ is least, its two-edge weights are the literal warm jump weights of the displayed diagonal density. Cold conjugation commutes with $J_w$ and preserves every warm trace. Partial tracing gives precisely the claimed pair sums. This proves physical attainment, including at every stated rank and tie. $\square$

## 110. An explicit cone and strict improvement over the square-root residual

**Corollary 110.1 (nonempty paired cone).** On the ordered-root domain $T>0$, the relatively closed cone

$$
b>0,\qquad \frac74b\le a\le\frac94b,\qquad
\frac74d\le c\le\frac94d,\qquad c\le b/2
\tag{110.1}
$$

has $A<B,H_1,H_2,H_3,H_4$. Both inequalities involving $d$ are retained at $d=0$, forcing $c=0$. Adding the excluded origin gives the ambient closed cone. Its interior contains four distinct positive roots. With

$$
\beta=\min\left(\frac{B-A}{2},H_1-A,H_2-A,H_3-A,H_4-A\right)
\tag{110.2}
$$

one has $\beta\ge9675b^3/43904>0$ throughout (110.1).

Proof. Here $d\le2b/7$ and $|2b-a|\le b/4$, $2b+a\le17b/4$, with the corresponding inequalities for $d,c$. Hence

$$
A\le\frac{17}{64}(b^3+d^3)\le\frac{5967}{21952}b^3.
\tag{110.3}
$$

Also $a-2c\ge3b/4$, $a+2c\ge7b/4$ and $a-2d\ge33b/28$ give

$$
B\ge\frac{63}{64}b^3,\quad
(H_1,H_2,H_3,H_4)\ge
\left(\frac{1029}{128},\frac32,\frac{1089}{896},\frac{63}{128}\right)b^3.
\tag{110.4}
$$

For $H_1,H_2$ use their loop terms, for $H_3$ use $k(d,a)/2$, and for $H_4$ use $k(c,a)/2$. Every difference in (110.2) is at least $(63/128-5967/21952)b^3=9675b^3/43904$. $\square$

Define the inherited square-root pairing residual explicitly by

$$
R=\frac1{9T}\min\left\{
(a^{3/2}-\sqrt8b^{3/2})^2+(c^{3/2}-\sqrt8d^{3/2})^2,
(a^{3/2}-\sqrt8c^{3/2})^2+(b^{3/2}-\sqrt8d^{3/2})^2\right\}.
\tag{110.5}
$$

**Proposition 110.2 (strict residual comparison).** On the attained region (109.3), $M\ge2R$, strictly if $R>0$. If $R=0$, $M=0$.

Proof. Cauchy–Schwarz applied to $(3/2)\int_y^x\sqrt t\,dt$ gives

$$
(x^{3/2}-y^{3/2})^2\le\frac98(x-y)^2(x+y),
\tag{110.6}
$$

strict for distinct nonnegative $x,y$. Set $x=2u,y=v$. Each directed paired energy dominates twice its corresponding square-root residual, strictly unless $2u=v$. At the energy-minimizing pairing this dominates twice the minimum of the two residuals, regardless of which residual branch minimizes. If $R>0$ every pairing has a nonresonant term; if $R=0$ a thermal pairing has zero directed energy. $\square$

## 111. Linear correction using the same physical cold marginal

**Theorem 111.1 (same-state spectral leakage correction).** Suppose $A\le B,H_1,H_2,H_3,H_4$ and use (110.2). Put $\lambda_i=r_i^3/T$, $s_*=\lambda_3+\lambda_4$, $x=s-s_*$ and $\mathcal D=\lambda_1-\lambda_4$. For the same physical $\rho$ and its actual $\sigma=\operatorname{Tr}_w\rho$, $x\ge0$ and, if $\mathcal D>0$,

$$
E_w\ge\frac A{4T}+\frac{\beta x}{4T\mathcal D}
\ge\frac A{4T}+\frac{\beta x^2}{8T}.
\tag{111.1}
$$

If $\mathcal D=0$, the state is $I/4$, $x=\beta=0$, and the constant orbit bound applies. The constant term is attained at $s=s_*$ by Theorem 109.1. No optimal coefficient or attainment for every prescribed marginal is asserted.

Proof. Choose any spectral projection $Q$ onto two lowest joint eigenlines, also at a middle tie, and set $N=\|[Q,J_w]\|_{\rm HS}^2$. In the eigenframe this is exactly the total $W$ mass crossing $\{a,b\}\mid\{c,d\}$. Subtract $\beta$ from every crossing directed cost in (109.4). Orientation differences are unchanged; loop replacement remains valid because a crossing edge only becomes cheaper. The reduced costs are

$$
A,\quad B-2\beta,\quad H_i-\beta\quad(1\le i\le4).
$$

The discarded pairing also loses $2\beta$, preserving (109.6). Every displayed cost is at least $A$. The same finite degree-polytope argument, valid even for negative individual modified costs, proves

$$
E_w\ge\frac{A+\beta N}{4T}.
\tag{111.2}
$$

In physical warm blocks write $Q=\left(\begin{smallmatrix}F&C\\C^\ast&G\end{smallmatrix}\right)$ and $Y=(F+G)/2$. Since $Q$ is a rank-two projection, $0\le Y\le I$ and $\operatorname{Tr}Y=1$. Write its eigenvalues as $t,1-t$, $0\le t\le1/2$, and let $P_c$ be any top eigenline projection of $Y$, $P=I\otimes P_c$. Direct multiplication and projection algebra give

$$
\begin{gathered}
N=2\|C\|_{\rm HS}^2+\|F-G\|_{\rm HS}^2,\\
\|Q-I\otimes Y\|_{\rm HS}^2=2\|C\|_{\rm HS}^2+\tfrac12\|F-G\|_{\rm HS}^2=4t(1-t)\le N,\\
\|Q-P\|_{\rm HS}^2=4t,\qquad
\ell=\operatorname{Tr}((I-Q)P)=\operatorname{Tr}(Q(I-P))=2t\le N.
\end{gathered}\tag{111.3}
$$

The last inequality uses $2t\le4t(1-t)$. Ky Fan's rank-two principle gives $s\ge s_*$ and $s\le\operatorname{Tr}\rho P$. Crucially $Q$ commutes with this same $\rho$ and $\operatorname{Tr}\rho Q=s_*$. Relative to its high and low spectral subspaces, the two positive compressions $(I-Q)P(I-Q)$ and $Q(I-P)Q$ each have trace $\ell$. Therefore

$$
0\le x\le\operatorname{Tr}\rho(P-Q)
\le\lambda_1\ell-\lambda_4\ell=\mathcal D\ell\le\mathcal D N.
\tag{111.4}
$$

Substitute this in (111.2). Since $0\le x\le1/2$ and $0<\mathcal D\le1$, $x/\mathcal D\ge x^2/2$. The earlier quadratic estimate also follows directly from $\|P-Q\|_{\rm HS}^2\le2N$, Hilbert–Schmidt Cauchy–Schwarz and $\|\rho\|_{\rm HS}\le1$. No eigenvalue or internal spectral gap was divided out; all ranks and spectral ties are covered. $\square$

## 112. Strict all-frame deficit floor inside the unfinished occupation interval

Let $\delta_{16}(\sigma)$ be the original one-mode cold deficit with reference $d_{16}$ and jump $e$, and $h(s)=-s\log s-(1-s)\log(1-s)$. The fixed inherited Theory inputs, occupation-transfer §§44–45 at `dec8be9f58a8731f6506329d1f9d3af944efc3f1`, are

$$
q\le1/5\ \Longrightarrow\ \Delta>\theta E_w-243/64000,\qquad
\Delta\ge\delta_{16}(\sigma)+\theta E_w-\alpha h(s).
\tag{112.1}
$$

The second inequality holds at every occupation and rank with the actual marginal. It uses the entropy chain and cold eigenbasis pinch, whose entropy cost is at most $h(s)$, and the nonnegative signed cold gain. The literal $J_c=Z\otimes e$ is retained; there is no replacement of its action on the original state by an unsigned tensor jump. Singular marginals are handled on their supports.

**Corollary 112.1 (necessary conditions with the actual marginal).** On the attained region, (112.1) holds with $E_w$ replaced by $M$. In the $A$ region and $\mathcal D>0$ it holds with $E_w$ replaced by

$$
\mathcal E=\frac A{4T}+\frac{\beta(s-s_*)}{4T\mathcal D}.
\tag{112.2}
$$

Consequently a state with $\Delta\le0$, $1/10240<q<2724999/50000000$ and this $A$ spectrum must satisfy both

$$
\mathcal E<\frac{9477}{1136000},\qquad
\theta\mathcal E\le\alpha h(s)-\delta_{16}(\sigma).
\tag{112.3}
$$

At $\mathcal D=0$ use the constant term. For arbitrary spectra the always-valid six-cost bound can be used simultaneously with $R$ by replacing $E_w$ in (112.1) with $\max(R,L/(4T))$.

Proof. Substitute Theorems 109.1 and 111.1 into (112.1); $(243/64000)/\theta=9477/1136000$. The occupation band is contained in $q\le1/5$, and the first inherited inequality is strict. $\square$

**Proposition 112.2 (exact attained fixture and orbit-wide exclusion).** For $(a,b,c,d)=(14,8,2,1)$, $T=3265$, the cone (110.1) holds and

$$
\begin{gathered}
A=120,\quad B=2160,\quad (H_1,H_2,H_3,H_4)=(4392,2820,1404,2115/2),\\
\beta=1875/2,\quad M=6/653,\quad R=152/653-1792\sqrt{14}/29385,\\
0<R<9477/1136000<M,\qquad
\theta M-243/64000=209173/543296000>0.
\end{gathered}\tag{112.4}
$$

Every complex physical eigenframe with spectrum $(2744,512,8,1)/3265$ and $q\le1/5$ thus has $\Delta>209173/543296000$. An exact attaining state in the unfinished original occupation band is

$$
\begin{gathered}
V=\frac1{101}\begin{pmatrix}99&20i\\20i&99\end{pmatrix},\qquad
\rho_0=(I\otimes V)\operatorname{diag}(1,512,8,2744)(I\otimes V^\ast)/3265,\\
\sigma_0=V\operatorname{diag}(9,3256)V^\ast/3265,\qquad
s_0=9/3265,\quad q_0=1390609/33306265,\quad E_w(\rho_0)=6/653.
\end{gathered}\tag{112.5}
$$

It has nonzero imaginary cold coherence, $1/10240<q_0<2724999/50000000$, warm occupation $513/3265\in(1/14,4/25)$ and largest eigenvalue $2744/3265<19/20$. The older spectrum-only floor $\theta R-243/64000$ is negative. With the same actual $\sigma_0$, the bound $\delta_{16}(\sigma_0)+\theta R-\alpha h(s_0)$ is below $-6/10000$, while the bound using $M$ is above $14/10000$.

Proof. Direct substitution gives the rational costs and cone membership. Expanding (110.5) gives the radical formula; outward rational root and logarithm brackets in the exact replay prove the displayed strict comparisons and same-marginal signs. Since $V$ is unitary, (112.5) is physical, with precisely the stated spectrum and marginal. It is the $A$ attaining state of Theorem 109.1, so the constant warm energy follows without a numerical minimization. Its literal signed cold energy is $1393799222394/16376297486573$. The all-frame claim follows from (109.3) and (112.1), independently of this attaining fixture. $\square$

For a physical nonzero-correction example, let $W$ be identity outside the ordered plane $(01,10)$ and have matrix $\left(\begin{smallmatrix}9999&200i\\200i&9999\end{smallmatrix}\right)/10001$ there. Set $\rho_1=(I\otimes V)W\operatorname{diag}(1,512,8,2744)W^\ast(I\otimes V^\ast)/3265$. Direct exact evaluation gives

$$
\begin{gathered}
s_1=920340009/326565303265>s_*,\quad
q_1=139278237730609/3331292658606265,\\
E_w(\rho_1)=604200006/65313060653,\quad
N=80000/100020001,\quad\mathcal D=2743/3265,\\
\frac{\beta(s_1-s_*)}{4T\mathcal D}=945000000/179153725371179>0,\quad
E_w(\rho_1)\ge M+945000000/179153725371179.
\end{gathered}\tag{112.6}
$$

Its $q_1$ remains in the same open band. Both original physical jumps are evaluated exactly in the replays. In particular its signed cold energy differs from the unsigned-jump energy by $-15935135090688000000/16060042141173399884281973$, so the CAR sign is exercised. These finite fixtures substantiate the algebra and certificate comparisons; they do not prove universal quantifiers or assert failure of every earlier statewise certificate.

## 113. Triangle relaxation and the physical orbit are distinct

**Proposition 113.1 (an unattainable triangle floor).** At roots $(1,3/4,1/4,0)$, $T=23/16$, the degree relaxation has minimum $3/32$, but the physical orbit minimum obeys

$$
\frac3{32}<\min_{U\in U(4)}E_w(U\operatorname{diag}(1,(3/4)^3,(1/4)^3,0)U^\ast/T)\le\frac{41}{368}.
\tag{113.1}
$$

This appendix does not determine that physical minimum.

Proof. Here $A=41/64$, $B=51/64$ and $(H_1,H_2,H_3,H_4)=(225/128,85/64,67/64,69/128)$. The uniquely least vertex of the directed degree polytope has $W_{21}=W_{31}=W_{32}=W_{44}=1/2$, all other entries zero. The strict root ordering fixes each orientation; (109.5) makes every loop-replaced alternative strictly dearer, and the displayed pairing and triangle comparisons are strict. Its cost is $H_4/(4T)=3/32$. For any physical $K$, its complementary initial and final projections imply, with $p_i=(KK^\ast)_{ii}$,

$$
|K_{ii}|^2\le p_i(1-p_i)\le1/4.
\tag{113.2}
$$

Indeed $K=(KK^\ast)K(K^\ast K)$ is a norm-one partial isometry, so Cauchy–Schwarz bounds the diagonal by the product of the two projected vector norms. Thus $W_{44}=1/2$ is impossible. Compactness of the unitary orbit and continuity of the energy give the strict lower inequality; the paired physical frame gives the upper one. $\square$

The triangle comparison persists at fourth root $1/1000$, so the failure of this relaxation to be physically attained is not solely a rank-loss issue. Even adding only $W_{ii}\le1/4$ leaves a feasible relaxed point $W_{21}=3/4$, $W_{31}=W_{32}=1/4$, $W_{43}=1/2$, $W_{44}=1/4$, of cost $151/1472<41/368$. It is still unphysical: $p_4=3/4$ makes (113.2) require $W_{44}\le3/16$. Physical $K$ also has $\operatorname{Tr}K=0$ and $K^2=0$; this point has a single nonzero diagonal and a single nonzero summand in $(K^2)_{41}$, independently excluding it at every choice of phases. None of these relaxed points is a physical counterexample to Wu or a proof of a physical minimum below the paired value.

## 114. Directed-orbit sources, evidence and remaining scope

Wu [arXiv:2610.33686v1, Theorem 3.1 and (3.54)](https://arxiv.org/html/2610.33686v1#S3.E54) supplies the CAR model, normalization, coefficient and one-mode theorem. The fixed inherited Theory revision is `dec8be9f58a8731f6506329d1f9d3af944efc3f1`: [occupation-transfer §§44–45](https://github.com/the-omega-institute/trureturing-source-theories/blob/dec8be9f58a8731f6506329d1f9d3af944efc3f1/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#44-cold-and-warm-occupation-cuts-for-wus-cubic-car-deficit) give (112.1), and [all-real Lemma 3.2](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md) gives the directed-cell identity. The finite fractional matching geometry, Cauchy–Schwarz and Ky Fan principles are standard inputs. The six-cost reduction, attained region, explicit cone, same-state correction and deficit applications are repository-derived analytic contributions; no exhaustive literature-priority claim is made. The marginal-transport results of §§101–104 and the recovery results of §§105–108 are not premises of these proofs.

The retained Codex research inputs, dated 5 December 2026, are the byte-preserved [author proof](../../wu-phase-complete-orbit-20261205/directed-orbit/proof.txt), repaired [exact checker](../../wu-phase-complete-orbit-20261205/directed-orbit/check.py), [result](../../wu-phase-complete-orbit-20261205/directed-orbit/check-results.json), and coordinator's [linear correction proof](../../wu-phase-complete-orbit-20261205/directed-orbit/directed-marginal-linear.txt). A fresh execution of that checker reproduces its [native output](../../wu-phase-complete-orbit-20261205/directed-orbit/author-replay.stdout.txt). It exhausts all 57 directed degree-polytope vertices by exact rational basic solutions, checks the polynomial and cone identities, evaluates the two literal signed fixtures, and proves the witness comparisons with outward rational root/log enclosures. The source binding reads exact fixed Git objects; differences from subsequently appended working files are diagnostics. The strengthened interval assertion compares the lower actual deficit with the upper new-bound endpoint, and the actual linear penalty is checked before the fixtures are accepted.

The separate [independent audit](../../wu-phase-complete-orbit-20261205/directed-orbit/audit.txt), [amendments and strengthening](../../wu-phase-complete-orbit-20261205/directed-orbit/amendments-and-strengthening.txt), [replay code](../../wu-phase-complete-orbit-20261205/directed-orbit/audit-replay.py), [exact result](../../wu-phase-complete-orbit-20261205/directed-orbit/audit-replay.json) and [review receipt](../../wu-phase-complete-orbit-20261205/directed-orbit/review-result.json) are preserved. Its mathematical verdict approves the stated region, verifies independent graph enumeration against all 57 vertices, adds nine rank/tie cases and independent directed spectral-cell evaluations of both physical jumps, and proves the linear correction used in Theorem 111.1. Its overall COMMENT identified the mutable-file pin assertion, weak interval comparison and relative-cone wording; the repaired checker and this text address those findings. That audit predates the checker repairs. Its archived replay retains the original source hashes and research-directory execution layout; the recorded independent output is not claimed as a fresh run against the repaired checker. Universal validity rests on the analytic proofs, rather than finite unitary sampling. This publication pass commissioned no additional reviewer or model consensus.

The existing formalization thread is [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256). A focused candidate is the directed trace identity and degree-polytope reduction (109.4)–(109.6), physical paired attainment (109.3), then the same-projection leakage argument (111.2)–(111.4) and exact orbit-wide fixture (112.4). Authorship and Apache-2.0 provenance follow §98 and the repository [license](../../../../LICENSE); Wu's article retains its [arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/). Existing bytes, atom identities, metadata and statuses are preserved; new claims remain outstanding for formalization. No main trureturing mutation, Lean/kernel proof, frozen membership or official conjecture acceptance is asserted.

The full residual cold band is not eliminated. It is not proved that every state surviving earlier tests has a paired attained spectrum, nor that (112.2) makes the signed deficit nonnegative throughout its region. The exact physical triangle minimum and any further physical-gap refinement are left for separate work. The unrestricted all-density Wu inequality (3.54) and Conjecture 3.14 remain open.

## 追加锚（本行以下为增补区）

## 115. A physical nilpotence certificate beyond the triangular relaxation

This append continues §§109–114 at Theory [#446](https://github.com/the-omega-institute/trureturing-source-theories/pull/446), merge `f99c6e807b9ea9424183c49f5f1e4ac382ba1880`. Section 113 established only a strict lower bound and a paired upper bound at the first triangular spectrum. Sections 115–117 now determine its exact physical minimum, a full-rank example and a correction using the same cold marginal. Section 118 excludes the entire triangular branch from the inherited low-occupation signed-deficit reduction. These strengthen the earlier bounds by addition; prior statements retain their historical scope and bytes.

Keep the original warm-first physical basis $00,01,10,11$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_w=e\otimes I$ and $J_c=Z\otimes e$. For ordered nonnegative roots $r_1\ge r_2\ge r_3\ge r_4$, $T=\sum_i r_i^3>0$, the state has joint eigenvalues $\lambda_i=r_i^3/T$. For any complex eigenframe $U$, put $K=U^\ast J_wU$, $W_{ij}=|K_{ij}|^2$ and

$$
k_{ij}=k(r_i,r_j)=(2r_i-r_j)^2(2r_i+r_j),\qquad A=k_{21}+k_{43}.
$$

The directed identity (109.4) gives $4TE_w=\sum_{ij}k_{ij}W_{ij}$. Its direction is target $i$, source $j$. The physical identities $K^2=0$, $\operatorname{Tr}K=0$ and $KK^\ast+K^\ast K=I$ hold at every rank of the density. In particular $\sum_j(W_{ij}+W_{ji})=1$.

**Theorem 115.1 (nilpotence and complex-square certificate).** More generally, let $a_{ij}$ be real directed costs and choose real multipliers $\mu_i$ with $\mu_1+\mu_2=a_{21}$ and $\mu_3+\mu_4=a_{43}$. Set $A_a=a_{21}+a_{43}$, $S_{ij}=a_{ij}-\mu_i-\mu_j$. Suppose $S_{ij}\ge0$ off the diagonal, $d_i=S_{ii}>0$ for $1\le i\le3$, and $S_{44}=-c$, $c\ge0$. Define $g=(d_1^{-1}+d_2^{-1}+d_3^{-1})^{-1}$. Then $\sum a_{ij}W_{ij}\ge A_a$ for every physical complex $K$ if $c\le g$. If $c>g$, the same conclusion holds provided

$$
\begin{gathered}
d_3>c,\quad D_0=(c-g)/4,\quad
l=\min(S_{41},S_{42}),\quad m=S_{34},\quad n=\min(S_{14},S_{24}),\quad f=\min(S_{13},S_{23}),\\
l,m,n>0,\qquad \omega=\tfrac12-D_0(l^{-1}+m^{-1}+n^{-1})>0,\\
f\ge\frac{d_3c}{d_3-c}\frac{D_0}{l\omega}.
\end{gathered}\tag{115.1}
$$

The paired physical frame with $W_{21}=W_{43}=1$ attains $A_a$. The certificate therefore applies both to the original costs and to the modified costs in §117.

Proof. The degree identities imply $\sum a_{ij}W_{ij}-A_a=\sum S_{ij}W_{ij}$. From trace zero and weighted complex Cauchy–Schwarz,

$$
\sum_{i=1}^3 d_iW_{ii}\ge gW_{44}.
\tag{115.2}
$$

This proves the first branch. For the second, it suffices to consider a physical frame with cost at most $A_a$. The complementary initial and final projections of $K$ give $|\langle v,Kv\rangle|^2\le p(1-p)\le1/4$, hence $W_{44}\le1/4$. Thus the total off-diagonal slack cost is at most $(c-g)W_{44}\le D_0$. Consequently

$$
W_{41}+W_{42}\le D_0/l,\quad W_{34}\le D_0/m,\quad
W_{14}+W_{24}\le D_0/n,\quad W_{43}\ge\omega.
\tag{115.3}
$$

The last estimate is the fourth degree identity, including $2W_{44}\le1/2$. Set $z=K_{33}+K_{44}$. The literal entry $(K^2)_{43}=0$ gives

$$
zK_{43}=-K_{41}K_{13}-K_{42}K_{23},\qquad
|z|^2\le\frac{D_0}{l\omega}(W_{13}+W_{23}).
\tag{115.4}
$$

Finally the exact complex square is

$$
d_3|K_{33}|^2-c|K_{44}|^2
=(d_3-c)\left|K_{33}+\frac{cz}{d_3-c}\right|^2
-\frac{d_3c}{d_3-c}|z|^2.
\tag{115.5}
$$

The slack on entries $13,23$ absorbs the last term by (115.1). The first two diagonal costs and all remaining off-diagonal costs are nonnegative. Thus the slack sum is nonnegative. The physical pairing has just the two stated entries and gives equality. No phase restriction or independent Gram relaxation enters this argument. $\square$

## 116. Exact first triangular physical orbit and a faithful full-rank example

**Theorem 116.1 (exact triangular orbit and stable full-rank continuation).** For roots $(1,3/4,1/4,0)$, $T=23/16$, the original warm energy satisfies

$$
\min_{U\in U(4)}E_w\!\left(U\frac{\operatorname{diag}(1,(3/4)^3,(1/4)^3,0)}{T}U^\ast\right)
=\frac{41}{368}.
\tag{116.1}
$$

This pairing minimum persists in a relative neighborhood of those roots in the ordered nonnegative cone, while the degree-relaxation triangle remains strictly cheaper than both pairings. In particular, for the faithful roots $(1,3/4,1/4,1/20)$,

$$
T=\frac{11501}{8000},\qquad A=\frac{5063}{8000},\qquad
\min_UE_w=\frac{5063}{46004}.
\tag{116.2}
$$

Proof. Scale the costs by $64$ and take $\mu=(59,21,-11,13)/2$. The slack matrix is exactly

$$
S=\begin{pmatrix}
133&235&417&476\\
0&60&170&199\\
0&0&14&7\\
28&10&0&-13
\end{pmatrix}.
\tag{116.3}
$$

Here $64A=41$, $g>10$, $D_0<3/4$, $(l,m,n,f)=(10,7,199,170)$, $\omega>3/10$ and $D_0/(l\omega)<1/4$. Since $14\cdot13/(14-13)=182$ and $182/4<170$, Theorem 115.1 applies strictly. Dividing the scaled cost by $256T$ proves (116.1), attained for example by the warm-first density $\operatorname{diag}(0,27,1,64)/92$ and all its cold-unitary conjugates.

For nearby roots choose the unscaled multipliers continuously as

$$
\begin{aligned}
\mu_1&=(k_{21}+k_{31}-k_{32})/2,&
\mu_2&=(k_{21}-k_{31}+k_{32})/2,\\
\mu_3&=(k_{31}+k_{32}-k_{21})/2,&
\mu_4&=k_{43}-\mu_3.
\end{aligned}\tag{116.4}
$$

The slacks $21,31,32,43$ vanish identically. All other off-diagonal slacks and all required strict margins at the base point remain positive in a relative neighborhood. The strict triangle-versus-pairing comparison also persists. This is an all-complex-orbit local theorem and includes positive fourth roots.

For the explicit positive fourth root $1/20$, the stronger modified-cost certificate of §117 passes exactly. Its diagonal slacks are $(133,60,16,-1748/125)$; its $(l,m,n,f)$ are $(112/25,828/125,23758/125,170)$. The rational replay verifies (115.1). Here $B=5873/8000$ and $H_4=2157/4000<\min(A,B)$, so this is still a triangular degree-relaxation branch. The faithful attaining density is $\operatorname{diag}(1,3375,125,8000)/11501$ in warm-first order. Its spectrum is $(8000,3375,125,1)/11501$, and its minimum is exactly (116.2). $\square$

At the rank-three spectrum the older degree floor is $3/32$ and §113's loop-cap example gives a smaller relaxed value than the pairing. The stronger quadratic loop-cap relaxation cited by the research proof has raw value $3111/5120<41/64$. These are comparisons with relaxations; the exact physical value is proved by (115.4)–(115.5), independently of those relaxation optima.

## 117. The correction uses the same physical cold marginal

**Lemma 117.1 (explicit inherited projection comparison).** Let $Q$ be any rank-two projection on the physical warm/cold tensor product and $N=\|[Q,J_w]\|_{\rm HS}^2$. Write

$$
Q=\begin{pmatrix}F&C\\C^\ast&G\end{pmatrix},\quad
Y=(F+G)/2,\quad t=\lambda_{\min}(Y).
$$

Let $P_c$ be any top eigenline projection of $Y$ and $R=I\otimes P_c$. Then the equal-rank leakage obeys

$$
\ell=\operatorname{Tr}(Q^\perp R)=\operatorname{Tr}(Q(I-R))=2t\le N.
\tag{117.1}
$$

Proof. The projection identities give $0\le Y\le I$, $\operatorname{Tr}Y=1$, so $0\le t\le1/2$. Direct block multiplication of the commutator, followed by $Q^2=Q$, gives

$$
\begin{aligned}
N&=2\|C\|_{\rm HS}^2+\|F-G\|_{\rm HS}^2,\\
\|Q-I\otimes Y\|_{\rm HS}^2
&=2\|C\|_{\rm HS}^2+\tfrac12\|F-G\|_{\rm HS}^2
=2-2\operatorname{Tr}Y^2=4t(1-t)\le N.
\end{aligned}\tag{117.2}
$$

Also $\operatorname{Tr}QR=\operatorname{Tr}(F+G)P_c=2(1-t)$. Both projections have rank two, hence $\|Q-R\|_{\rm HS}^2=4-2\operatorname{Tr}QR=4t$ and $\ell=2t$. Since $2t\le4t(1-t)$, (117.1) follows. The case $t=1/2$ permits any top eigenline. This is the full short projection argument already published as (111.3), also underlying equation (14) of the retained [paired-orbit proof](../../wu-phase-complete-orbit-20261205/directed-orbit/proof.txt). $\square$

**Theorem 117.2 (triangular same-state linear correction).** At the first triangular spectrum, let $\sigma=\operatorname{Tr}_w\rho$ and $s=\lambda_{\min}(\sigma)$ for the same physical state. Then

$$
s\ge\frac1{92},\qquad
E_w(\rho)\ge\frac{41}{368}+\frac{s-1/92}{256}.
\tag{117.3}
$$

The positive linear correction and exact paired constant persist in a relative neighborhood, including the faithful example (116.2); no optimal slope or attainment at every prescribed marginal is asserted.

Proof. In scaled cost units subtract one from each directed edge crossing $\{1,2\}\mid\{3,4\}$ and change the base multipliers by $\mu_3\mapsto\mu_3-1$, $\mu_4\mapsto\mu_4+1$. The paired cost remains $41$, and the new slack matrix is

$$
S'=\begin{pmatrix}
133&235&417&474\\
0&60&170&197\\
0&0&16&7\\
26&8&0&-15
\end{pmatrix}.
\tag{117.4}
$$

Here $g>23/2$, $D_0<7/8$, $(l,m,n,f)=(8,7,197,170)$, $\omega>1/4$ and $D_0/(l\omega)<7/16$. The absorption coefficient is below $16\cdot15\cdot7/16=105<170$. Theorem 115.1 therefore yields $64\sum k_{ij}W_{ij}\ge41+N$, with $N$ the crossing mass. For the actual spectral projection $Q$ onto two lowest joint eigenlines this mass equals $\|[Q,J_w]\|_{\rm HS}^2$.

For completeness the spectral comparison also uses this same $Q$, which commutes with $\rho$. Let $s_*=\lambda_3+\lambda_4$ and $\mathcal D=\lambda_1-\lambda_4$. Ky Fan's rank-two principle and the marginal variational principle give $s\ge s_*$ and $s\le\operatorname{Tr}\rho R$. The positive compressions $Q^\perp RQ^\perp$ and $Q(I-R)Q$ each have trace $\ell$ from Lemma 117.1. Their spectral bounds give

$$
\begin{aligned}
0\le s-s_*&\le\operatorname{Tr}\rho(R-Q)\\
&=\operatorname{Tr}(\rho Q^\perp RQ^\perp)-\operatorname{Tr}(\rho Q(I-R)Q)\\
&\le(\lambda_1-\lambda_4)\ell\le\mathcal D N.
\end{aligned}\tag{117.5}
$$

At the first spectrum $s_*=1/92$, $\mathcal D=16/23$, and $1/(256T\mathcal D)=1/256$, proving (117.3). For nearby roots use $64$ times (116.4), shift the last two multipliers as above, and retain the subtraction of one on crossing costs. All strict margins persist, so $E_w\ge A/(4T)+(s-s_*)/(256T\mathcal D)$ there. The exact replay verifies this modified certificate also at fourth root $1/20$. This proof never replaces the actual cold marginal by an independent matrix. $\square$

## 118. Uniform triangular branch exclusion for the original signed deficit

Use $B=k_{31}+k_{42}$, $H_i$ from §109 and $M=\min(A,B)/(4T)$.

**Theorem 118.1 (uniform triangle floor).** At every ordered nonnegative joint spectrum, including ranks and ties,

$$
\frac{H_i}{4T}\ge\frac1{96}\quad(1\le i\le4),\qquad
E_w\ge\min(M,1/96).
\tag{118.1}
$$

If $M<1/96$, its value is the attained exact physical warm-orbit minimum.

Proof. Order the three triangle roots as $u\ge v\ge w\ge0$ and put $K_\triangle=k(v,u)+k(w,u)+k(w,v)$. We prove $K_\triangle\ge(u^3+v^3+w^3)/12$. The case $u=0$ is immediate. Since $\partial_xk(x,u)=2(2x-u)(6x+u)$, the function decreases on $[0,u/2]$ and increases on $[u/2,u]$.

If $w\le u/3$, then $K_\triangle\ge5u^3/27$, while the root sum is at most $55u^3/27$ and $5/27>55/324$. If $v\ge2u/3$, then $K_\triangle\ge7u^3/27$, while the root sum is at most $3u^3$ and $7/27>1/4$.

In the remaining case $u/3\le w\le v\le2u/3$, set $e_1=2v-u$, $e_2=2w-u$, $e_3=2w-v$. The identity $e_1-2e_2+2e_3=u$ and weighted Cauchy–Schwarz imply

$$
u^2\le\left(\frac1{2v+u}+\frac4{2w+u}+\frac4{2w+v}\right)K_\triangle
\le\frac7uK_\triangle.
\tag{118.2}
$$

The root sum is at most $43u^3/27$ and $1/7>43/324$. These cases cover the domain, with harmless overlaps. The isolated fourth root $z$ contributes $3z^3$ to $2H_i$, so $2H_i\ge(u^3+v^3+w^3)/12+3z^3\ge T/12$. This proves the triangle floor. The exact six-cost lower bound of Theorem 109.1 proves (118.1), and if $M<1/96$ its minimizing pairing is cheaper than every triangle and is physically attained. $\square$

**Corollary 118.2 (signed transfer and necessary paired spectrum).** Retain the literal original cold jump $Z\otimes e$, $\theta=71/156$ and the original signed deficit $\Delta$ of §112. Set $h_*=9477/1136000<1/96$. For every physical complex state with $q=\sigma_{00}\le1/5$,

$$
\begin{gathered}
M\ge h_*\ \Longrightarrow\ \Delta>0,\\
\Delta\le0\ \Longrightarrow\ M<h_*\ \text{and the exact physical warm-orbit minimum is }M.
\end{gathered}\tag{118.3}
$$

If any triangle cost is no greater than either paired cost, then every such state satisfies

$$
\Delta>\frac{\theta}{96}-\frac{243}{64000}
=\frac{7069}{7488000}>0.
\tag{118.4}
$$

At the first triangular spectrum the stronger exact physical result gives

$$
\Delta>\frac{2693029}{57408000}
+\frac{71}{156}\frac{s-1/92}{256}.
\tag{118.5}
$$

Proof. The inherited signed estimate (112.1), from occupation-transfer §44, is $\Delta>\theta E_w-243/64000$ whenever $q\le1/5$. Combine it with (118.1) and the exact identity $\theta h_*=243/64000$. If a triangle is no greater than both paired costs, then $M\ge1/96$, proving (118.4). Equation (117.3) gives (118.5), with its strictness preserved. The attaining rank-three density above has $q=1/92$ in the formerly unfinished interval $(1/10240,2724999/50000000)$. The triangular floor already proves positivity at this spectrum; its new exact physical minimum is a stronger orbit result. At all occupations the second inherited inequality (112.1) also gives $\Delta\ge\delta_{16}(\sigma)+\theta[41/368+(s-1/92)/256]-\alpha h(s)$ on this spectrum, with the actual $\sigma$ and the original $\alpha$. $\square$

Thus every hypothetical nonpositive state in that low-occupation interval must have the inexpensive attained paired spectrum in (118.3). Neither that remaining paired region nor the unrestricted Wu inequality is settled here.

## 119. Triangular sources, exact replay and audit boundary

The retained author inputs are the byte-preserved [physical-orbit proof](../../wu-phase-complete-orbit-20261205/triangle-exact/proof.txt), [uniform triangle exclusion](../../wu-phase-complete-orbit-20261205/triangle-exact/triangle-exclusion.txt), [rational replay](../../wu-phase-complete-orbit-20261205/triangle-exact/replay.py) and [fresh exact output](../../wu-phase-complete-orbit-20261205/triangle-exact/replay-output.txt). The [delivery replay](../../wu-phase-complete-orbit-20261205/triangle-exact/verify.py) additionally asserts the faithful value $5063/46004$, triangle dominance at both fixtures, modified slack matrices and the exact first-spectrum slope; its [output](../../wu-phase-complete-orbit-20261205/triangle-exact/verify-output.txt) is retained. These finite rational checks substantiate the constants and fixtures; the universal assertions are proved analytically above.

The [independent audit text](../../wu-phase-complete-orbit-20261205/triangle-exact/audit.txt), terminal [raw oracle stream](../../wu-phase-complete-orbit-20261205/triangle-exact/oracle.sse) and compact [audit receipt](../../wu-phase-complete-orbit-20261205/triangle-exact/audit-receipt.json) preserve task `ab66f285-704f-4890-88e3-0e0122644541`, observed model `gpt_6_pro`, effort `pro`, terminal stop and `[DONE]`. That audit independently approves the nilpotence certificate, exact first-spectrum minimum, strict local continuation, modified-cost algebra and all three uniform-triangle cases. It accepts the directed-cell identity, six-cost matching reduction and signed-deficit estimate as supplied inherited inputs. Its sole conditional proof dependency is the projection comparison, whose referenced file was unavailable to that auditor. Lemma 117.1 now gives the full inherited proof from published §111 and equation (14) of the retained paired-orbit proof; Theorem 117.2 then applies Ky Fan and the spectral spread explicitly. This publication does not represent that supplied proof as a fresh independent audit or claim that the audit independently re-proved its inherited inputs.

Wu [arXiv:2610.33686v1, (3.54)](https://arxiv.org/html/2610.33686v1#S3.E54) supplies the CAR model and original inequality. The specific inherited Theory inputs and licenses are those of §114; the projection argument is already published in §111. The new nilpotence certificate, physical triangular orbit, faithful example and uniform exclusion are repository-derived research contributions. Standard Cauchy–Schwarz, projection algebra and Ky Fan principles are used without a literature-priority claim. The newer `paired-candidates.txt` and `warm-occupation-stability.txt` are under separate mathematical review and supply no result or premise to this append.

The precise next formalization candidate for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) is Theorem 115.1 for $K=U^\ast(e\otimes I)U$, including its literal $(K^2)_{43}$ identity and complex square, then the exact rational matrices (116.3), (117.4), inherited Lemma 117.1, same-state (117.5), and the three-case polynomial bound (118.2) with signed transfer (118.3). Existing atoms and statuses are preserved; newly ingested claims remain outstanding. No main trureturing write, Lean proof, frozen membership or official conjecture acceptance is claimed. The exact physical minimum on most triangular spectra remains a separate orbit question, and the unrestricted Wu (3.54)/Conjecture 3.14 remains open.

## 追加锚（本行以下为增补区）

## 120. Exact minimum on a fixed physical cold-marginal fiber

This append follows [Theory #447](https://github.com/the-omega-institute/trureturing-source-theories/pull/447). It uses the actual cube-root odds $(r,R)=(2,16)$, ordinary trace, natural logarithms and the warm-first signed jumps $J_w=e\otimes I$, $J_c=Z\otimes e$, where $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. Put $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$, $D=d_2\otimes d_{16}$ and $\alpha(t)=3(t^2-1)/[4(t^2+t+1)\log t]$. The density-normalized energies are (38.2), (38.5) of [the rank-two and unequal-temperatures volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#381-physical-normalization):

$$
E_t(S;J)=\gamma_t\left\{\operatorname{Tr}S[t^3JJ^\ast+J^\ast J]
-t^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^\ast)
-t\operatorname{Tr}(S^{1/3}JS^{2/3}J^\ast)\right\},\qquad
\gamma_t=\frac9{4(1+t^3)}.
\tag{120.1}
$$

For a complex two-mode density $\rho$ and a qubit density $\sigma$, define

$$
\begin{aligned}
\Delta(\rho)&=E_2(\rho;J_w)+E_{16}(\rho;J_c)-\alpha(16)D_{\rm rel}(\rho\Vert D),\\
\delta_{16}(\sigma)&=E_{16}(\sigma;e)-\alpha(16)D_{\rm rel}(\sigma\Vert d_{16}).
\end{aligned}\tag{120.2}
$$

Powers and entropy at zero eigenvalues use their continuous values. All Hilbert–Schmidt norms below are unnormalized. This is the original signed physical model, with every complex frame and every admissible rank retained.

**Theorem 120.1 (exact fixed cold marginal and quantitative uniqueness).** For every qubit density $\sigma$ with $\|\sigma-d_{16}\|_{\rm op}\le2^{-720}$ and every two-mode density $\rho$ with $\operatorname{Tr}_w\rho=\sigma$,

$$
\Delta(\rho)\ge\delta_{16}(\sigma)+2^{-38}\|\rho-d_2\otimes\sigma\|_{\rm HS}^2.
\tag{120.3}
$$

Consequently the minimum on this entire physical marginal fiber is exactly $\delta_{16}(\sigma)$, attained uniquely by $\rho=d_2\otimes\sigma$.

Proof. Write $K=\rho-d_2\otimes\sigma$, and let $w_i$ and $\tau_i$ be the masses and normalized conditional cold densities of the positive-mass diagonal warm blocks. Theorem 38.1, (38.4), and the exact pinching identity (38.18) in [the source volume, §38](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#38-uniform-cold-marginal-neighborhood-for-wus-cubic-car-inequality) give

$$
\Delta(\rho)=F_{2,16}(\rho)+\sum_{i:w_i>0}w_i\delta_{16}(\tau_i),\qquad
F_{2,16}(\rho)\ge2^{-37}\|K\|_{\rm HS}^2,\qquad
\sum_iw_i\tau_i=\sigma.
\tag{120.4}
$$

These are inherited statements for all positivity-allowed coherences and ranks; the support convention and passage through singular states are included there. Lemma 35.3 of that volume gives $\delta_{16}(\tau_i)\ge0$.

Here are explicit local derivative estimates for the scalar qubit deficit. Complexify the trace-one affine qubit space in the closed operator-norm ball $\|S-d_{16}\|_{\rm op}\le2^{-16}$. Since $1/4097>2^{-13}$, its Hermitian real parts exceed $2^{-14}I$, and $\|S\|<2$. The accretive resolvent formulas in source §38.3 give holomorphic principal powers and logarithm, with $\|S^p\|<3$ for $p=1/3,2/3$ and $\|\log S\|<32$. For completeness, bound $\|S(S+uI)^{-1}\|$ by $2$ on $(0,1)$ and $2/u$ on $(1,\infty)$ in the power integral. For the logarithm integrate $1/(1+u)+1/(2^{-14}+u)$ below $1$, and bound $(S-I)(S+uI)^{-1}/(1+u)$ by $3/u^2$ above $1$.

Each coefficient $\gamma_{16}16^j$, $0\le j\le3$, is at most $9/4$. The two pure occupation traces in (120.1) have modulus at most $4$ each and the two mixed traces at most $18$ each. Also $\alpha(16)<1$, $\|\log d_{16}\|<32$, and the two entropy traces have total modulus at most $256$. Thus $|\delta_{16}(S)|<2^{12}$. This holomorphic extension uses the literal fixed $e,e^\ast$ in (120.1) and $\operatorname{Tr}S(\log S-\log d_{16})$; it takes no adjoint of the variable $S$.

At bases within $2^{-18}$ of $d_{16}$ use three complex directional variables of radius $2^{-18}$ and directions of operator norm at most one. Their polydisc fits in the preceding ball. Cauchy's formula, first in three variables and then in one, yields

$$
\begin{aligned}
|D^3\delta_{16}(S)[H_1,H_2,H_3]|&\le2^{66}\prod_j\|H_j\|_{\rm op},\\
|D\delta_{16}(S)[H]|&\le2^{30}\|H\|_{\rm op}.
\end{aligned}\tag{120.5}
$$

The faithful $d_{16}$ is a nonnegative minimum, so its real Hessian on trace-zero Hermitian directions is positive semidefinite. Integrating the third derivative along a real line from $d_{16}$ gives

$$
D^2\delta_{16}(S)[H,H]\ge-2^{-48}\|H\|_{\rm HS}^2
\quad\text{if }\|S-d_{16}\|_{\rm op}\le2^{-114},\qquad
0\le\delta_{16}(\sigma)\le2^{-690}.
\tag{120.6}
$$

If $\|K\|_{\rm HS}\ge2^{-121}$, the surplus between the coefficient $2^{-37}$ in (120.4) and $2^{-38}$ in (120.3) is at least $2^{-280}>2^{-690}$. Nonnegativity of the conditional deficits proves (120.3) in this case.

If $\|K\|_{\rm HS}<2^{-121}$, let $K_i$ be its diagonal warm blocks. Since $\min_i(d_2)_{ii}=1/9$ and $|\operatorname{Tr}K_i|\le\sqrt2\|K_i\|_{\rm HS}$, both $w_i\ge1/18$. Moreover

$$
\tau_i-\sigma=\frac{K_i-(\operatorname{Tr}K_i)\sigma}{w_i},\qquad
\|\tau_i-\sigma\|_{\rm HS}\le18(1+\sqrt2)\|K_i\|_{\rm HS}<2^{-115},
\qquad
\sum_iw_i\|\tau_i-\sigma\|_{\rm HS}^2\le108\|K\|_{\rm HS}^2.
\tag{120.7}
$$

The last inequality uses $w_i^{-1}\le18$, $\|\sigma\|_{\rm HS}\le1$, $(1+\sqrt2)^2<6$, and $\sum_i\|K_i\|_{\rm HS}^2\le\|K\|_{\rm HS}^2$. All segments from $\sigma$ to $\tau_i$ lie in the ball of (120.6). Taylor's formula and $\sum_iw_i(\tau_i-\sigma)=0$ therefore give

$$
\sum_iw_i\delta_{16}(\tau_i)\ge\delta_{16}(\sigma)-54\cdot2^{-48}\|K\|_{\rm HS}^2.
\tag{120.8}
$$

Since $54\cdot2^{-48}<2^{-38}$, (120.4) proves (120.3). At $d_2\otimes\sigma$ the warm energy vanishes. In the cold mixed traces $Z$ commutes with $d_2$, so the warm factors trace to one and the cold energy is exactly $E_{16}(\sigma;e)$. Entropy is additive, giving $\Delta(d_2\otimes\sigma)=\delta_{16}(\sigma)$. The strictly positive quadratic term proves uniqueness. $\square$

## 121. The physical cube-root normalization

**Lemma 121.1 (normalized physical scalar identity).** Use $c,e_0,d,A,N,Q,g_{16}$ from source Lemma 35.3, (35.7)–(35.9), at $t=16$. To distinguish the scalar square center from the matrix root, write

$$
\mathcal B(x)=\frac{N(x)}{2c(x^2-1)},\qquad
b(x)=\frac{A(x)}{2(1+x^3)},\qquad s(x)=\frac1{1+x^3},\qquad g(x)=1-2s(x).
\tag{121.1}
$$

For a nearby physical qubit $\sigma$, let $B=\sigma^{1/3}$ have roots $0<v<w$ and ratio $x=w/v$. Let $P$ be the upper eigenprojection, $P_0=|1\rangle\langle1|$, and $\nu=1-\operatorname{Tr}(PP_0)$ its empty occupation. Then

$$
\begin{gathered}
v^3+w^3=1,\qquad v=(1+x^3)^{-1/3},\qquad w=x(1+x^3)^{-1/3},\\
\sigma=s(x)I+g(x)P,\qquad z=2\nu-1,\\
\delta_{16}(\sigma)=g_{16}(x)+b(x)[z+\mathcal B(x)]^2,
\qquad \mathcal B(16)=1,\quad g_{16}(16)=0.
\end{gathered}\tag{121.2}
$$

In particular there is no additional $4097/4913$ multiplier in this physical identity.

Proof. The matrix $B$ in Lemma 35.3 is the weighted root matrix. Its entropy is defined on $B^3$. Substitution of $B=\sigma^{1/3}$ gives $\operatorname{Tr}B^3=\operatorname{Tr}\sigma=1$, and hence the first line of (121.2) directly by the spectral theorem. Formula (35.3) evaluated at $B$ is exactly (120.1) evaluated at $\sigma$, and $H_{16}(B)=D_{\rm rel}(\sigma\Vert d_{16})$, so $F_{16}(B)=\delta_{16}(\sigma)$. The denominator $v^3+w^3$ on the left of (35.8) is therefore exactly one. The source occupation is the occupied probability of the upper line, $1-\nu$, giving $z=1-2(1-\nu)$. The last two source identities are explicitly proved after (35.9).

If one instead imposed $\operatorname{Tr}B=v+w=1$, then $v^3+w^3=(1+x^3)/(1+x)^3$, which equals $4097/4913$ at $x=16$. That is a different normalization of the root matrix. It does not apply to the physical density normalization $\operatorname{Tr}B^3=1$ used here. $\square$

## 122. Sharp quartic minimum at a fixed physical cold radius

**Theorem 122.1 (optimized physical coefficient and realizing spectrum).** Define

$$
\begin{aligned}
a_\ast&=\tfrac12 g_{16}''(16)>0,& b_\ast&=b(16)>0,& L_\ast&=\mathcal B'(16),&g_\ast&=g(16)=\frac{4095}{4097},\\
y_\ast&=-\frac{2b_\ast L_\ast}{g_\ast^2(a_\ast+b_\ast L_\ast^2)},&&
\kappa_\ast&=\frac4{g_\ast^4}\frac{a_\ast b_\ast}{a_\ast+b_\ast L_\ast^2}.
\end{aligned}\tag{122.1}
$$

For sufficiently small $h>0$, within $h\le2^{-720}$, the full physical two-mode minimum obeys

$$
\begin{aligned}
\min_{\rho\ge0,\ \operatorname{Tr}\rho=1,\ \|\operatorname{Tr}_w\rho-d_{16}\|_{\rm op}=h}\Delta(\rho)
&=\min_{\sigma\ge0,\ \operatorname{Tr}\sigma=1,\ \|\sigma-d_{16}\|_{\rm op}=h}\delta_{16}(\sigma)\\
&=\kappa_\ast h^4+O(h^6),\\
\kappa_\ast&\approx0.136842952206,
\qquad \frac{4b_\ast}{g_\ast^4}\approx0.139733058529,\\
x(h)&=16+y_\ast h^2,\qquad y_\ast\approx30.026199152694.
\end{aligned}\tag{122.2}
$$

The last line gives an asymptotically optimal upper-to-lower cube-root spectral ratio, and the middle comparison is the larger unadjusted coefficient obtained by keeping $x=16$. Actual qubits with ratio $x(h)$ and arbitrary off-diagonal phase realize $\kappa_\ast h^4+O(h^6)$; their products with $d_2$ realize the same expansion in the original signed two-mode model. Every exact minimizer at radius $h$ is such a same-marginal product, with its cold qubit minimizing the qubit problem.

Proof. All scalar functions are smooth near $16$. By (35.9), $D_0(\log16)=9\alpha(16)\log16$, and

$$
\frac{d}{du}\frac{D_0(u)}u=\frac1{u^2}\int_0^u vD_0''(v)\,dv>0\quad(u>0).
\tag{122.3}
$$

Thus $D_0'(\log16)>9\alpha(16)$, and differentiating $g_{16}'$ at $16$ gives

$$
a_\ast=\frac{16}{2(1+16^3)^2}[D_0'(\log16)-9\alpha(16)]>0.
\tag{122.4}
$$

In particular $g_{16}(x)\ge(a_\ast/2)(x-16)^2$ locally. For the qubit of Lemma 121.1, the exact physical norm-sphere constraint is

$$
h^2=(s(x)-s(16))^2+g(x)g_\ast\nu.
\tag{122.5}
$$

Indeed, $\sigma-d_{16}$ is traceless Hermitian, so its operator-norm square is half its Hilbert–Schmidt square; use $\|P-P_0\|_{\rm HS}^2=2\nu$ and $g(x)-g_\ast=-2(s(x)-s(16))$. The cancellation gives exactly (122.5). Every feasible $0\le\nu\le1$ is realized by

$$
P=|\psi_\theta\rangle\langle\psi_\theta|,\qquad
|\psi_\theta\rangle=\sqrt{1-\nu}|1\rangle+e^{i\theta}\sqrt\nu|0\rangle,
\quad\theta\in\mathbb R.
\tag{122.6}
$$

This proves physical feasibility, including every phase, without relaxing to an independent occupation variable.

The compact qubit norm sphere has a minimizer. The comparison family $x=16$, $\nu=h^2/g_\ast^2$ has deficit $4b_\ast h^4/g_\ast^4$. Weyl's inequality forces spectra on the sphere toward the distinct spectrum of $d_{16}$. The nonnegative completed square and the local lower bound for $g_{16}$ therefore force $x-16=O(h^2)$ uniformly over minimizers. Equation (122.5) then gives $\nu=h^2/g_\ast^2+O(h^4)$. Set $y=(x-16)/h^2$; it stays bounded. Lemma 121.1 now gives uniformly

$$
\frac{\delta_{16}(\sigma)}{h^4}
=a_\ast y^2+b_\ast\left(\frac2{g_\ast^2}+L_\ast y\right)^2+O(h^2).
\tag{122.7}
$$

Minimizing this strictly convex quadratic gives exactly $y_\ast$ and $\kappa_\ast$ in (122.1). For the matching family take $x=16+y_\ast h^2$ and solve

$$
\nu=\frac{h^2-(s(x)-s(16))^2}{g(x)g_\ast}.
\tag{122.8}
$$

Its numerator is $h^2+O(h^4)>0$ and its denominator tends to $g_\ast^2>0$, so $0<\nu<1$ for small $h$. Equations (122.6)–(122.8) give actual PSD trace-one qubits attaining the leading coefficient with an $O(h^6)$ remainder. The bounded-$y$ expansion supplies the matching lower bound for all minimizers. Theorem 120.1 proves the exact reduction from all two-mode states at the given cold radius to this qubit minimum, as well as the product characterization. Since $b_\ast>0$, $a_\ast>0$, and the exact derivative in §123 has $L_\ast<0$, the adjustment is nonzero and $\kappa_\ast<4b_\ast/g_\ast^4$. $\square$

## 123. Fixed-cold sources, certified replay and the two audit verdicts

The byte-preserved author inputs are the [fixed-marginal proof](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/proof.txt), [rational replay and physical-cell diagnostic](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/replay.py), and [exact replay output](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/replay-output.txt). For an explicit reproducible coefficient, the source constants at $t=16$ give

$$
\begin{aligned}
D_0'(\log16)&=2p_0(16^2+16^{-2})+q_0(16+16^{-1})-\frac{32k_0}{17^2},\\
L_\ast&=-\frac{4(d+2e_0)16+(d-4e_0)(16^2+1)}{2c(16^2-1)^2}<0,\\
b_\ast&=\frac{c(16-1)^2(16+1)}{2(1+16^3)},\qquad
\alpha(16)\log2=\frac{255}{1456}.
\end{aligned}\tag{123.1}
$$

Here $p_0,q_0,k_0,c,d,e_0$ are exactly (35.7)–(35.9). The replay bounds $\log2=2\operatorname{atanh}(1/3)$ with 24 rational terms and a geometric tail, then propagates rational intervals monotonically through (122.1), (122.4). It proves positive $a_\ast,b_\ast$, negative $L_\ast$, strict improvement over the unadjusted coefficient, interval width less than $10^{-20}$ for $\kappa_\ast$, and less than $10^{-19}$ for $y_\ast$. It also checks the strict Taylor and large-$K$ slack inequalities used in Theorem 120.1. Its separate 75-digit decimal diagnostic evaluates the original directed physical cells at $h=10^{-5}$ with $v^3+w^3=1$, obtaining $\Delta/h^4\approx0.136842952208$ and excluding the extra $4097/4913$ multiplier. This finite-radius diagnostic corroborates the normalization; the analytic proof supplies the asymptotic and the all-state assertions.

The first [independent Pro audit](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/oracle-audit.txt), its [raw terminal stream](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/oracle.sse), and [supplied request](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/oracle.request.json) preserve task `f5bae7fe-60ee-4d00-8994-63102990d12f`. It approves the fiber proof, its constants, complex and rank treatment, physical norm-sphere geometry, uniform remainder and quadratic optimization, conditional on the cited upstream statements. It raises a normalization objection by imposing $v+w=1$, and under that alternative obtains the extra $4097/4913$ factor. That objection and its proposed alternative coefficient are retained accurately; this is not represented as an unqualified approval of the supplied physical coefficient. The extracted first audit ends in an incomplete displayed formula; the raw stream records terminal `stop` and `[DONE]`.

The separate [normalization follow-up verdict](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/oracle-normalization-audit.txt), [raw terminal stream](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/oracle-normalization.sse) and [supplied source excerpt](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/oracle-normalization.request.json) preserve task `e2f19aff-5048-4234-953d-43545cf8fdcf`. It explicitly confirms $B=\sigma^{1/3}$, $v^3+w^3=1$, and the correct normalized substitution in (35.7), rejecting $v+w=1$ for this application. It qualifies that this normalization check alone does not re-prove the strict equality and endpoint cases in Lemma 35.3. Both tasks report observed model `gpt_6_pro`, effort `pro`, terminal `stop` and `[DONE]`; their [compact audit receipt](../../wu-phase-complete-orbit-20261205/fixed-cold-marginal/audit-receipt.json) records their separate scopes. Lemma 121.1 resolves the objection directly from the published source definitions, and the physical-cell diagnostic independently corroborates that substitution. Neither verdict is presented as an independent re-proof of all upstream Theory results.

Wu [arXiv:2610.33686v1, (3.54) and Theorem 3.1](https://arxiv.org/html/2610.33686v1#S3.E54) supplies the physical model and basic qubit inequality. The inherited strict scalar calculation is Theory §§35.1–35.2, and the quantified all-rank comparison and pinching identity are Theory §§38.1–38.5. The fixed physical marginal minimum, quantitative uniqueness and optimized physical-radius coefficient here are repository-derived deductions from those inputs. The author proof and audit artifacts retain their original attribution and applicable source licenses; the append and native ledger readbacks preserve previous manuscript bytes, atom identities and statuses. The exact formalization candidate for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) is Theorem 120.1 with the literal signed jumps, followed by Lemma 121.1 and Theorem 122.1 with (122.1), (122.5), and the realizing family (122.6), (122.8).

The scope is fixed odds $(2,16)$ and the stated local cold-marginal domain. New claims remain outstanding in the Theory ledger; no Lean proof, frozen membership, main-repository write or official unrestricted Wu solution is claimed. `decision-transfer.txt` and paired-branch results provide no content or premise to this independent step. The unrestricted Wu (3.54)/Conjecture 3.14 remains open.

## 追加锚（本行以下为增补区）

## 124. All physical complex rank-two states at the original Wu odds

This append follows [Theory #448](https://github.com/the-omega-institute/trureturing-source-theories/pull/448). It proves strict Wu v1 (3.54) for every physical complex rank-two state at cube-root Gibbs odds $(2,16)$, with no restriction on its eigenframe or actual cold occupation. It also determines the exact fixed-occupation minimum on a closed interval of supported spectral ratios. Earlier statements about unfinished rank-two sectors describe their earlier scope; their bytes and ledger dispositions are preserved.

Use warm-first order $00,01,10,11$, ordinary trace, natural logarithms and the literal matrices

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad J_w=e\otimes I,\quad J_c=Z\otimes e,\\
d_t=\operatorname{diag}(1,t^3)/(1+t^3),\quad D=d_2\otimes d_{16},\quad
\alpha=\frac{255}{1456\log2},\quad\gamma=\frac9{16388},\\
E_t(\rho;J)=\frac9{4(1+t^3)}\left[\operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right],\\
E_w=E_2(\rho;J_w),\quad E_c=E_{16}(\rho;J_c),\quad
\Delta(\rho)=E_w+E_c-\alpha D_{\rm rel}(\rho\Vert D),\\
\sigma=\operatorname{Tr}_w\rho,\quad q=\sigma_{00},\quad
w=\operatorname{Tr}\rho(J_wJ_w^\ast),\quad
k(u,v)=(2u-v)^2(2u+v).
\end{gathered}\tag{124.1}
$$

Every state quantified below is a complex positive semidefinite $4\times4$ matrix of trace one. Fractional powers and $x\log x$ have their continuous values at zero. The ordinary partial trace and its occupation $q$ always belong to that same state. For rank two, write its two positive eigenvalues as $(r^3,1)/T$, $T=r^3+1$, $r\ge1$; the spectral ratio $r$ is distinct from the fixed warm Gibbs odds $2$.

The exact inherited inputs are pinned at [Theory #447, revision `421d8ffe00c880fb37aded0665bc8961088cc540`](https://github.com/the-omega-institute/trureturing-source-theories/tree/421d8ffe00c880fb37aded0665bc8961088cc540): [occupation-transfer Theorems 40.1 and 42.2](https://github.com/the-omega-institute/trureturing-source-theories/blob/421d8ffe00c880fb37aded0665bc8961088cc540/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md), its §44 signed estimate as explicitly recorded in [(112.1)](https://github.com/the-omega-institute/trureturing-source-theories/blob/421d8ffe00c880fb37aded0665bc8961088cc540/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#112-the-original-signed-deficit-and-a-physical-localization-example), Theorem 109.1 and its directed expansion (109.4), and Theorem 118.1 / Corollary 118.2. In the present conventions these give

$$
q\ge1/5\Longrightarrow\Delta>0,\qquad
q\le1/5\Longrightarrow\Delta>\frac{71}{156}E_w-\frac{243}{64000},\qquad
\frac{H_i}{4T}\ge\frac1{96}.
\tag{124.2}
$$

The first implication combines the closed interval $[1/5,7/20]$ of Theorem 42.2 with $[7/20,1]$ of Theorem 40.1, including endpoints and nonnegative conditional warm deficits and signed gains. Their cold-first convention transports by the physical fermionic swap; the cold occupation and energy remain those in (124.1). The ordinary cold marginal is not replaced by a signed marginal. The one-qubit bound used below is Wu's Theorem 3.1 at warm odds $2$, with $\alpha(2)=9/(28\log2)>\alpha$.

## 125. A literal complex CAR transition identity

**Lemma 125.1 (three complex squares).** For arbitrary vectors $u,v\in\mathbb C^4$, define

$$
\mathcal S(u,v)=|\langle u,J_wv\rangle|^2+|\langle v,J_wu\rangle|^2+|\langle u,J_cv\rangle|^2+|\langle v,J_cu\rangle|^2.
$$

Then $\mathcal S(u,v)\le\|u\|^2\|v\|^2$. In particular, for any two orthonormal supported eigenvectors this sum is at most one, retaining every complex phase and the parity sign of $J_c$.

Proof. Write $u=(a,b,c,d)$ and $v=(x,y,z,t)$. The four amplitudes in order are $\bar a z+\bar b t$, $\bar x c+\bar y d$, $\bar a y-\bar c t$, $\bar x b-\bar z d$. Direct complex expansion gives

$$
\|u\|^2\|v\|^2-\mathcal S(u,v)
=|at-dx-bz+cy|^2+|\bar a x+\bar d t|^2+|\bar b y+\bar c z|^2\ge0.
\tag{125.1}
$$

This identity is valid before orthogonality or normalization is imposed. The two minus signs in the cold amplitudes are exactly those of $Z\otimes e$. No unsigned replacement or independent Gram relaxation enters the proof. $\square$

## 126. Exact thermal rank-two minimum at every cold occupation

Put

$$
\begin{gathered}
c_0=\gamma-\alpha\log(4097/4096),\quad\lambda=\frac{352}{91},\quad
F(q)=c_0-\gamma\lambda q+272\gamma q^2,\quad B_0=\frac{62189}{1491308},\\
q_* =\frac{11}{1547},\qquad
m=c_0-\frac{\gamma\lambda^2}{1088}.
\end{gathered}\tag{126.1}
$$

**Theorem 126.1 (thermal supported spectrum).** For every physical complex density with spectrum $(8/9,1/9,0,0)$,

$$
\Delta(\rho)\ge F(q)+B_0E_w,\qquad
\Delta(\rho)\ge m+B_0E_w>\frac{19}{40000}+B_0E_w>0.
\tag{126.2}
$$

At each $q\in[0,1]$ the exact minimum is $F(q)$, attained precisely by $\rho=d_2\otimes|\xi\rangle\langle\xi|$ with $\|\xi\|=1$ and $|\xi_0|^2=q$. The global minimum on this spectrum is exactly $m$, attained by those products at $q=q_*$, with arbitrary cold phase.

Proof. Choose an orthonormal eigenframe $U$ with supported columns $u,v$ of masses $8/9,1/9$. Write $K=U^\ast J_wU$, $W_{ij}=|K_{ij}|^2$, $C_{ij}=\langle\psi_i,J_c\psi_j\rangle$, with indices target, source. From the actual CAR and directed expansion,

$$
\sum_j(W_{ij}+W_{ji})=1,\qquad
36E_w=\sum_{ij}k_{ij}W_{ij},\qquad
(k_{ij})=\begin{pmatrix}24&45&64&64\\0&3&8&8\\8&1&0&0\\8&1&0&0\end{pmatrix}.
\tag{126.3}
$$

Subtracting the degree equations with prices $(8,1,0,0)$ gives

$$
36E_w-9(1-W_{12}-W_{21})
=8W_{11}+45W_{12}+56(W_{13}+W_{14})+W_{22}+7(W_{23}+W_{24})\ge0.
\tag{126.4}
$$

Also $9w=8\sum_jW_{1j}+\sum_jW_{2j}$. The degree equation at vertex two gives the independent identity

$$
36E_w-27(w-1/9)
=24W_{12}+40(W_{13}+W_{14})+6W_{22}+8(W_{23}+W_{24})+8(W_{31}+W_{41})+4(W_{32}+W_{42})\ge0.
\tag{126.5}
$$

Lemma 125.1 and (126.4) therefore imply $|C_{12}|^2+|C_{21}|^2\le4E_w$.

Split the actual support vector into warm-coordinate columns $X_i,Y_i$ according to cold occupation. Then $C=X^\ast ZY$, $X^\ast X+Y^\ast Y=I_2$, $q_i=\|X_i\|^2$, $q=(8q_1+q_2)/9$ and $|C_{ii}|^2\le q_i(1-q_i)$. Inserting the supported roots in the two mixed traces gives, exactly,

$$
256\operatorname{Tr}(\rho^{2/3}J_c\rho^{1/3}J_c^\ast)+16\operatorname{Tr}(\rho^{1/3}J_c\rho^{2/3}J_c^\ast)
=\frac{2176|C_{11}|^2+1056|C_{12}|^2+576|C_{21}|^2+272|C_{22}|^2}{9}.
\tag{126.6}
$$

The diagonal part is at most $272q(1-q)$: the Jensen difference is $272\cdot8(q_1-q_2)^2/81$. The off-diagonal part is at most $(1408/3)E_w$. Thus

$$
E_c\ge\gamma[1+3823q+272q^2-(1408/3)E_w].
\tag{126.7}
$$

The exact spectral entropy yields

$$
D_{\rm rel}(\rho\Vert D)=(w-1/9)\log8+\log(4097/4096)+12q\log2.
\tag{126.8}
$$

Put $f=\alpha\log8=765/1456$. Equation (126.5) gives $E_w-f(w-1/9)\ge(109/364)E_w$. Since $12\alpha\log2/\gamma-3823=352/91$ and $109/364-(1408/3)\gamma=B_0>0$, (126.7) proves (126.2)'s first inequality. Completing the square gives $F(q)=m+272\gamma(q-q_*)^2$. The strict elementary inequalities $\log2>2/3$ and $\log(1+x)<x$ for $x>0$ give

$$
c_0>\frac{23702787}{48867180544},\qquad
m>\frac{36097261857}{75597528301568}>\frac{19}{40000}.
\tag{126.9}
$$

For each declared product, $E_w=0$, $w=1/9$ and $C$ is diagonal with opposite signed entries of common squared modulus $q(1-q)$. Hence $\Delta=F(q)$. Conversely, $\Delta=F(q)$ forces $E_w=0$ by $B_0>0$. The nonnegative cells in (126.3) vanish; (126.4) forces $W_{21}\ge1$, and $\|J_w\|=1$ forces equality. Therefore $|\langle v,J_wu\rangle|=1$. Equality in the norm and Cauchy–Schwarz bounds gives $u=|1\rangle\xi$, $v=e^{i\phi}|0\rangle\xi$ up to phases. Their weighted density is the asserted product. This proves both equality statements, including $q=0,1$. $\square$

## 127. Exact fixed-occupation minimum for a full interval of support ratios

**Theorem 127.1 (variable supported spectral ratio).** Let $7/4\le r\le7/3$, $T=r^3+1$ and $\operatorname{spec}(\rho)=(r^3,1,0,0)/T$. Define

$$
\omega_r=\frac{\operatorname{diag}(1,r^3)}T,\qquad
m_r=\frac{k(1,r)}{4T},\qquad
G_w(r)=m_r-\alpha D_{\rm rel}(\omega_r\Vert d_2).
$$

For every complex physical eigenframe and every actual $q\in[0,1]$,

$$
E_w\ge m_r,\qquad G_w(r)\ge0,\qquad
\Delta(\rho)\ge F(q)+G_w(r)+\frac{E_w-m_r}{20}>\frac{19}{40000}.
\tag{127.1}
$$

The exact minimum at each fixed $r,q$ is $F(q)+G_w(r)$, attained precisely by $\omega_r\otimes|\xi\rangle\langle\xi|$ with $|\xi_0|^2=q$, including both endpoints of the ratio interval and arbitrary cold phase.

Proof. Use the actual eigenframe and $W,C$ as above, now with roots $(r,1,0,0)$. Put $S=W_{12}+W_{21}$. Lemma 125.1 gives $|C_{12}|^2+|C_{21}|^2\le1-S$. The supported mixed-trace coefficient matrix is

$$
\frac1T\begin{pmatrix}272r^3&256r^2+16r\\256r+16r^2&272\end{pmatrix}.
\tag{127.2}
$$

Writing $q=(r^3q_1+q_2)/T$, the diagonal Jensen difference is $272r^3(q_1-q_2)^2/T^2\ge0$. Since $r\ge1$, the larger off-diagonal coefficient is $(256r^2+16r)/T$. Consequently the literal signed cold energy satisfies

$$
E_c\ge\gamma[1+3823q+272q^2]-\frac{\gamma(256r^2+16r)}T(1-S).
\tag{127.3}
$$

Set $v=19/20$, $a_f=4f=765/364$, $D_c=4\gamma(256r^2+16r)$ and define the adjusted directed costs and degree prices

$$
\ell_{ij}=v k(r_i,r_j)-a_fr_i^3+D_c\mathbf1_{\{(i,j)=(1,2),(2,1)\}},\qquad
\mu_1=v k(1,r)-a_f+D_c,\quad\mu_2=\mu_3=\mu_4=0.
\tag{127.4}
$$

For $s_{ij}=\ell_{ij}-\mu_i-\mu_j$, the complete list is

$$
\begin{gathered}
s_{11}=(3v-a_f)r^3-2\mu_1,\quad s_{22}=3v-a_f,\quad s_{21}=0,\\
s_{12}=(r-1)[v(7r^2+5r+7)-a_f(r^2+r+1)],\\
s_{1j}=(8v-a_f)r^3-\mu_1,\quad s_{2j}=8v-a_f\quad(j=3,4),\\
s_{i1}=vr^3-\mu_1,\quad s_{i2}=v\quad(i=3,4),\qquad
s_{ij}=0\quad(i,j\ge3).
\end{gathered}\tag{127.5}
$$

Every listed nonzero slack is strictly positive throughout the closed ratio interval. Indeed $k(1,r)=(2-r)^2(2+r)\le13/27$ and $D_c\le12880/4097$, whence

$$
\mu_1\le\frac{150946897}{100663290}<\frac74,\qquad
3v-a_f=\frac{681}{910}>\frac7{10},\qquad
r^3\ge\frac{343}{64}>5,\qquad 5v>a_f.
\tag{127.6}
$$

These inequalities prove $s_{11}>0$, $s_{22}>0$, $s_{12}>0$ and $s_{i1}>0$ directly. Also $8v-a_f>3v-a_f>0$; the remaining row-one cross slacks are greater than $(7/10)5-7/4>0$. Thus all cells in (127.5) are accounted for.

Taking the four degree sums gives $\sum_{ij}\ell_{ij}W_{ij}\ge\mu_1$. Expanding the actual warm occupation $Tw=r^3\sum_jW_{1j}+\sum_jW_{2j}$ and dividing by $4T$ yields

$$
v(E_w-m_r)\ge f(w-1/T)+\frac{\gamma(256r^2+16r)}T(1-S).
\tag{127.7}
$$

Equality forces every positive-slack cell to vanish. Vertex one's degree equation then forces $W_{21}=1$, hence the two supported vectors are $|1\rangle\xi$, $|0\rangle\xi$ up to phases, by the same physical partial-isometry equality used in Theorem 126.1.

For completeness, Theorem 109.1 gives $E_w\ge m_r$ on this whole interval. Its two paired raw costs are $A=k(1,r)$ and $B=T$, and its four triangle-plus-loop raw costs are exactly

$$
(H_1,H_2,H_3,H_4)=\left(\frac{3r^3+2}{2},\frac{2r^3+3}{2},\frac{k(1,r)+T}{2},\frac{k(1,r)+T}{2}\right).
\tag{127.8}
$$

Since $r^3>5$ and $A\le13/27<1/2$, all five other costs exceed $A$. The exact physical warm minimum is therefore $m_r$, attained by the product stated in the theorem. Applying Wu's one-mode bound to its actual warm factor gives $m_r\ge\alpha(2)D_{\rm rel}(\omega_r\Vert d_2)$, and hence $G_w(r)\ge0$. In fact $G_w(r)=0$ exactly at $r=2$, because $\alpha(2)-\alpha=213/(1456\log2)>0$.

Let $\rho_q=\omega_r\otimes|\xi\rangle\langle\xi|$ have the same cold occupation $q$ as $\rho$. The two states have exactly the same joint spectral entropy. Their logarithmic Gibbs fields therefore differ by $\alpha[D_{\rm rel}(\rho\Vert D)-D_{\rm rel}(\rho_q\Vert D)]=f(w-1/T)$. Direct product evaluation gives $\Delta(\rho_q)=F(q)+G_w(r)$ and $E_w(\rho_q)=m_r$. Subtracting that product value in (127.3), then using (127.7), gives $\Delta(\rho)-\Delta(\rho_q)\ge(1-v)(E_w-m_r)$. This proves (127.1). More precisely the difference after this final lower bound is at least $\sum s_{ij}W_{ij}/(4T)$, so equality at the minimum forces equality in (127.7) and the asserted support product. Those products attain equality directly. This proves the complete equality characterization. $\square$

## 128. Exhaustion of every physical rank-two ratio

**Theorem 128.1 (original signed Wu inequality for all rank-two states).** With exactly (124.1)'s cubic root odds $(2,16)$, every physical complex density of rank two satisfies $\Delta(\rho)>0$, at every physical cold occupation and with arbitrary complex eigenframe. Equivalently the continuous positive-semidefinite extension of Wu v1 (3.54), at $s=3$ and cap $\beta=3\log16$, is strict for every nonzero positive observable whose weighted density $\rho=Y^3/\operatorname{Tr}Y^3$, $Y=D^{1/6}XD^{1/6}$, has rank two. This equivalence preserves rank and multiplies the deficit by the positive scalar $\operatorname{Tr}Y^3$.

Proof. The inherited high-occupation results (124.2) cover $q\ge1/5$. Suppose $q\le1/5$ and $\Delta\le0$. The strict signed bound forces $E_w<h_*=9477/1136000$. The triangle costs obey $H_i/(4T)\ge1/96>h_*$ by Theorem 118.1. At any rank-two spectrum $(r,1,0,0)$ with $r\ge1$, the other paired cost is $B/(4T)=1/4>h_*$. The six-cost lower bound can therefore be below $h_*$ only if

$$
\frac{k(1,r)}{4(r^3+1)}<h_*.
\tag{128.1}
$$

Put $x=1/r\in(0,1]$. The left side is $f_A(x)$, where

$$
f_A(x)=\frac{(2x-1)^2(2x+1)}{4(1+x^3)},\qquad
f_A'(x)=\frac{(2x-1)(2x^3+3x^2+12x+2)}{4(1+x^3)^2}.
\tag{128.2}
$$

It decreases on $[0,1/2]$ and increases on $[1/2,1]$. Both exact endpoint comparisons are strict:

$$
f_A(3/7)=\frac{13}{1480}=h_*+\frac{18551}{42032000},\qquad
f_A(4/7)=\frac{15}{1628}=h_*+\frac{402861}{462352000}.
\tag{128.3}
$$

Thus (128.1) forces $3/7<x<4/7$, or $7/4<r<7/3$. Theorem 127.1 then gives $\Delta>19/40000$, a contradiction. The argument includes equal supported eigenvalues ($r=1$), singular marginals, complex entries, and the boundary occupation $q=1/5$; no marginal eigenvalue cut is needed. $\square$

Theorem 128.1 closes the entire rank-two portion of the original deficit at this odds pair. Wu’s printed Remark 3.15 quantifies over positive invertible observables, arbitrary finite signed-spin systems and $1<s<\infty$; a rank-two observable belongs to the continuous PSD boundary treated here. The formula, coefficient and physical CAR sign are unchanged. It asserts no common $19/40000$ floor outside the ratio interval: strict positivity there uses the inherited reductions. Ranks three and four, and the unrestricted unequal-odds/all-density Wu conclusion, are separate questions. The higher-rank proposal `thin-spectral-tail.txt` is under review and contributes no premise or conclusion here. The decision-transfer and filter-transfer lines likewise remain separate deliveries.

## 129. Rank-two sources, exact rational replay and audit boundary

The byte-preserved author sources are the [thermal rank-two proof](../../wu-phase-complete-orbit-20261205/all-rank-two/proof.txt), [all-ratio proof](../../wu-phase-complete-orbit-20261205/all-rank-two/all-rank-two.txt), [original thermal replay](../../wu-phase-complete-orbit-20261205/all-rank-two/thermal-replay-original.py) and its [recorded output](../../wu-phase-complete-orbit-20261205/all-rank-two/thermal-replay-original-output.txt). The original script's mutable-HEAD guard predates #448. The [pinned replay adapter](../../wu-phase-complete-orbit-20261205/all-rank-two/thermal-replay-pinned.py) reads the same three immutable blobs at `421d8ffe00c880fb37aded0665bc8961088cc540` while retaining every mathematical assertion; its [fresh output](../../wu-phase-complete-orbit-20261205/all-rank-two/thermal-replay-output.txt) passes. No repository reset is needed. The concise [all-ratio replay](../../wu-phase-complete-orbit-20261205/all-rank-two/replay.py) and [output](../../wu-phase-complete-orbit-20261205/all-rank-two/replay-output.txt) verify the degree residual identity, complete slack table, actual supported cold coefficients, Jensen square, six exact costs, rational floor and both endpoint computations. For each nonzero slack it computes positive exact Bernstein coefficients after substituting $r=7/4+(7/3-7/4)t$, $0le tle1$; this certifies the whole closed interval. These checks contain no floating-point acceptance criterion. The universal conclusions and equality cases are proved in §§125–128.

The completed [independent CLI audit](../../wu-phase-complete-orbit-20261205/all-rank-two/independent-audit.txt) approves the full complex rank-two theorem and exact minimum. Its [replay](../../wu-phase-complete-orbit-20261205/all-rank-two/independent-replay.py), [recorded exact output](../../wu-phase-complete-orbit-20261205/all-rank-two/independent-replay-output.txt), [pinned source excerpts](../../wu-phase-complete-orbit-20261205/all-rank-two/pinned-sections.txt) and [original-equation excerpts](../../wu-phase-complete-orbit-20261205/all-rank-two/wu-v1-equations.txt) retain its normalization, fermionic-swap, inherited-cut and ratio checks. The archived independent script retains its original research-directory execution layout; its recorded run is not represented as a new run from this publication checkout. The report names the earlier input hash `f6012ed266988b84c3cdd89ac2a34b12e391f6487012618d9038400eae61bffc`, while its final replay records the current corrected author input. The [audited variant](../../wu-phase-complete-orbit-20261205/all-rank-two/audited-ratio-input.txt) is reconstructed exactly by that hash: it differs only by the two smaller triangle entries. Those entries remain valid lower bounds but were not the exact costs. Equation (127.8) and the publication replay derive the exact values directly from (109.2). The full [integration amendments](../../wu-phase-complete-orbit-20261205/all-rank-two/amendments.txt) preserve this qualification without rewriting the audit verdict. Its optional stronger global margin is not needed for Theorem 128.1.

The supplied Pro broker completed task `3fb75504-40a3-42da-9b3f-8e1514bf521d`, observed model `gpt_6_pro`, effort `pro`, terminal `stop` and `[DONE]`. Its [scoped rank-two verdict](../../wu-phase-complete-orbit-20261205/all-rank-two/oracle-rank-two-audit.txt) accepts the central argument conditional on the inherited occupation, six-cost, triangle and one-mode inputs. It alleges that the author's auxiliary $L=bz-cy$ expansion is false, but substitutes $-ar d xar L$ for the author's literal $-dxar L$. Exact expansion in all sixteen real variables proves the original formula. At its example $u=(0,0,1,i)$, $v=(1,i,0,0)$ both the actual sum and the original expansion equal $4$; only the altered conjugation gives $0$. The replay checks both this distinction and the three-square identity (125.1), which alone supplies the manuscript proof. The allegation is retained and resolved, not silently treated as a confirmed source error. The [audit receipt](../../wu-phase-complete-orbit-20261205/all-rank-two/audit-receipt.json) pins the complete local stream and request hashes, terminal metadata and the precise excerpt boundaries. The shared request and stream also discuss the separately reserved thin-tail extension; that discussion is omitted from this public rank-two excerpt and supplies no premise here. No additional Pro verdict is asserted.

Wu's [arXiv abstract page](https://arxiv.org/abs/2610.33686), checked 5 December 2026, still advertises v1. The physical model, coefficient and one-mode inequality are from [Wu v1, (3.54)–(3.55), Theorem 3.1 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54). The inherited Theory results and source licenses are pinned in §124. The complex transition certificate, thermal fixed-$q$ minimum, variable-ratio degree certificate and all-rank-two exclusion are repository-derived deductions from those exact inputs; no exhaustive literature-priority claim is made. The worker proof, independent CLI review and supplied Pro review retain their distinct scopes and attribution. The new formalization candidates for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are Lemma 125.1, Theorem 126.1, the supported coefficients and complete adjusted slack certificate of Theorem 127.1, and Theorem 128.1's exact all-ratio exclusion. Native intake retains these as outstanding claims. No main trureturing mutation, Lean proof, frozen membership or official all-density Wu acceptance is asserted; the unrestricted original conclusion remains open.

## 追加锚（本行以下为增补区）

## 130. Every complex rank-three state at the original Wu odds

This append follows [Theory #449](https://github.com/the-omega-institute/trureturing-source-theories/pull/449). It proves strict positivity of the original Wu v1 (3.54) deficit for every physical complex rank-three two-mode density at exact cube-root Gibbs odds $(2,16)$ and every actual occupation. On an explicitly localized spectral region it proves the stronger uniform floor $1/100000$. The continuous rank-two boundary $c=0$ is included in that local theorem. All earlier manuscript bytes and ledger dispositions remain intact; earlier open-rank descriptions refer to their original scope.

Keep exactly (124.1): ordinary trace, natural logs, warm-first order $00,01,10,11$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, literal signed jumps $J_w=e\otimes I$, $J_c=Z\otimes e$, $D=d_2\otimes d_{16}$, and

$$
\Delta=E_2(\rho;J_w)+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D),\qquad
\alpha=\frac{255}{1456\log2},\quad\gamma=\frac9{16388}.
\tag{130.1}
$$

No jump, energy normalization, Gibbs field or marginal is replaced. Every state is a complex trace-one PSD $4\times4$ matrix. For a rank-three spectrum, divide all cube roots by the middle positive root, writing

$$
\begin{gathered}
(r_1,r_2,r_3,r_4)=(r,1,c,0),\quad r\ge1,\quad0<c\le1,\quad
T=1+r^3+c^3,\quad\lambda_i=r_i^3/T,\quad L=\lambda_3,\\
\omega_r=\operatorname{diag}(1,r^3)/(1+r^3),\quad
m_r=\frac{k(1,r)}{4(1+r^3)},\quad m_{\rm hi}=\frac{k(1,r)}{4T}=(1-L)m_r,\\
G_w(r)=m_r-\alpha D_{\rm rel}(\omega_r\Vert d_2),\quad
f=\alpha\log8=\frac{765}{1456},\quad a_f=4f=\frac{765}{364},\\
\theta=\frac{71}{156},\quad\lambda_{\rm field}=\frac{352}{91},\quad
F(q)=\gamma-\alpha\log(4097/4096)+\gamma(272q^2-\lambda_{\rm field}q).
\end{gathered}\tag{130.2}
$$

Here $k(u,v)=(2u-v)^2(2u+v)$, $q=\operatorname{Tr}\rho J_cJ_c^\ast$ is the actual cold empty occupation, and $w=\operatorname{Tr}\rho J_wJ_w^\ast$ is the actual warm empty occupation. The true spectral entropy, including its continuous value at $L=0$, is

$$
S_{\rm vN}(\rho)=h(L)+(1-L)S_{\rm vN}(\omega_r),\qquad
h(L)=-L\log L-(1-L)\log(1-L).
\tag{130.3}
$$

Wu's one-mode Theorem 3.1 gives $m_r\ge\alpha(2)D_{\rm rel}(\omega_r\Vert d_2)$, where $\alpha(2)=9/(28\log2)$ and $\alpha/\alpha(2)=1-\theta$. Consequently $G_w(r)\ge\theta m_r$.

The inherited inputs are [§§40,42 high occupations, §44 bulk bound and §45 marginal floor](https://github.com/the-omega-institute/trureturing-source-theories/blob/7e5c56ff2a8ccf2eeab6236a4d29ae1bf66364ab/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md), and [§109 six costs and §118 triangle floor](https://github.com/the-omega-institute/trureturing-source-theories/blob/7e5c56ff2a8ccf2eeab6236a4d29ae1bf66364ab/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md), pinned at `7e5c56ff2a8ccf2eeab6236a4d29ae1bf66364ab`. At these odds they imply

$$
\begin{gathered}
q\ge1/5\Longrightarrow\Delta>0,\qquad
q\le1/5\Longrightarrow\Delta>\theta E_w-\frac{243}{64000},\\
q\le1/5,\quad s=\lambda_{\min}(\operatorname{Tr}_w\rho)\ge\frac{23}{1000}
\Longrightarrow\Delta>\frac{72}{512125},\qquad
\frac{H_i}{4T}\ge\frac1{96}.
\end{gathered}\tag{130.4}
$$

These statements cover complex frames, all ranks and endpoints. As in §124, the cold-first occupation results transport by the physical fermionic swap; the ordinary cold marginal and the signed energies are preserved. The transition inequality used below is the literal all-complex identity (125.1), proved before orthogonality and normalization, and not a real-frame assumption.

## 131. Exact warm degree prices paying the high-high cold charge

**Lemma 131.1 (localized warm comparison).** Suppose

$$
\frac74\le r\le\frac73,\qquad0\le c\le\frac{31r}{100}.
\tag{131.1}
$$

Choose any complex orthonormal eigenframe of $\rho$, and put $W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2$, with indices target, source, and $S_w=W_{12}+W_{21}$. Set

$$
D_c=4\gamma(256r^2+16r),\quad\beta=\frac{3-a_f}{2}>0,\quad
\mu_1=k(1,r)-a_f+D_c,\quad\mu_2=\mu_4=0.
\tag{131.2}
$$

For $c\le7/20$ let $w_{\rm use}=w$ and $\mu_3=\beta c^3$. For $c\ge7/20$ let $w_{\rm use}=w_h=T^{-1}\sum_{i=1}^2r_i^3\sum_jW_{ij}$ and $\mu_3=0$. Each branch, including their shared boundary, gives

$$
E_w-m_{\rm hi}\ge
f(w_{\rm use}-1/T)+\frac{D_c(1-S_w)}{4T}+\frac{\mu_3}{4T}.
\tag{131.3}
$$

Proof. The actual directed CAR identities, including loops counted twice, give

$$
4TE_w=\sum_{ij}k(r_i,r_j)W_{ij},\qquad
\sum_j(W_{ij}+W_{ji})=1.
\tag{131.4}
$$

Form the raw costs by subtracting $a_fr_i^3$ on rows $1,2$, adding $D_c$ on cells $12,21$, and, only in the small branch, subtracting $a_fc^3$ on row $3$. Subtract the degree price $\mu_i+\mu_j$ on each cell. Every resulting slack is nonnegative, as the following checks show.

Cell $21$ has zero slack. On $12$ the slack is

$$
(r-1)\big[7r^2+5r+7-a_f(r^2+r+1)\big]>0.
\tag{131.5}
$$

On the whole interval, $k(1,r)\le13/27$, $D_c\le12880/4097$, and hence $\mu_1<7/4$. Since $r^3>5$ and $3-a_f>7/10$, the diagonal slacks $(3-a_f)r^3-2\mu_1$ and $3-a_f$ are positive. For cell $13$, (131.1) gives $k(r,c)\ge2(169/100)^2r^3$. The exact inequality

$$
2(169/100)^2\,5>5a_f+7/4+\beta(7/20)^3
\tag{131.6}
$$

pays its row subtraction and both prices. For cell $23$, use $c\le217/300$ and $k(1,c)\ge2(2-217/300)^2>a_f+\beta(7/20)^3$. These bounds also apply in the large branch, where $\mu_3=0$. High-to-null cells have coefficients $(8-a_f)r_i^3$ and null-to-high cells have coefficients $r_i^3$, which cover the respective prices by the same strict bounds.

In the small branch, $c/r\le1/5$ and $c\le7/20$. Since $k(x,1)$ decreases on $[0,1/2]$,

$$
\begin{aligned}
k(c,r)&\ge k(1/5,1)r^3,&
k(1/5,1)(7/4)^3&>7/4+(a_f+\beta)(7/20)^3,\\
k(c,1)&\ge k(7/20,1),&
k(7/20,1)&>(a_f+\beta)(7/20)^3.
\end{aligned}\tag{131.7}
$$

These pay cells $31,32$. Cell $33$ has zero slack because $2\beta=3-a_f$; cells $34,43$ have slacks $(8-a_f-\beta)c^3,(1-\beta)c^3\ge0$. Cell $44$ is zero.

In the large branch there is no row-$3$ field subtraction and no $\mu_3$. Its only nonzero price to cover is $\mu_1$ on cell $31$. The physical ratio restriction $c/r\le31/100$ gives $k(c,r)\ge\kappa r^3$, where $\kappa=k(31/100,1)=29241/125000$. If $r\le2$, then

$$
\mu_1\le13/27-a_f+9504/4097<\kappa(7/4)^3.
\tag{131.8}
$$

If $r\ge2$, then $\mu_1<7/4<8\kappa$. All other low-to-high and low-to-low slacks are nonnegative. This exhausts all sixteen directed cells in either branch, without requiring the prices themselves to be positive.

Summing the raw costs against the actual $W_{ij}$ and using (131.4) gives at least $\mu_1+\mu_3$. Rearranging and dividing by $4T$ proves (131.3). In the large branch, $0\le w-w_h\le L$ follows from the actual row sum $\sum_jW_{3j}\le1$. The warm proof applies on (131.1); it does not assert these slacks on every point of the larger scalar rectangles used later. $\square$

## 132. One physical cold row budget for diagonal and mixed off entries

**Lemma 132.1 (common cold budget).** Under (131.1), set $C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2$, $q_i=\sum_j C_{ij}$, $a=\sum_i\lambda_iC_{ii}$, $x=\lambda_1C_{13}+\lambda_2C_{23}$, and

$$
A=\frac{256c^2r+16cr^2}{T},\qquad b=256c+16c^2<272.
\tag{132.1}
$$

The actual cold mixed quantity satisfies

$$
\begin{aligned}
\mathcal M_c&=256\operatorname{Tr}(\rho^{2/3}J_c\rho^{1/3}J_c^\ast)
+16\operatorname{Tr}(\rho^{1/3}J_c\rho^{2/3}J_c^\ast)\\
&\le272q-(272-b)q^2+A+\frac{D_c(1-S_w)}{4T\gamma}.
\end{aligned}\tag{132.2}
$$

Proof. The physical partial isometry has $J_cJ_c^\ast=P_0$, $J_c^\ast J_c=I-P_0$. Cauchy–Schwarz between its actual empty and occupied components gives $C_{ii}\le q_i(1-q_i)$. Also $C_{ii}\le q_i-C_{i3}$ for $i=1,2$ by that same row sum. Since $q=\sum_i\lambda_iq_i$, weighted Jensen and the row sum imply simultaneously

$$
a\le q-q^2,\qquad a\le q-x,\qquad
a\le q-\max(q^2,x).
\tag{132.3}
$$

Thus the diagonal contribution to $\mathcal M_c$ is $272a$. By (125.1) on the two high eigenvectors, $C_{12}+C_{21}\le1-S_w$. The larger high-high coefficient is $(256r^2+16r)/T=D_c/(4T\gamma)$, giving the last term of (132.2). For target $3$ and source $1$ or $2$, the coefficients are $(256c^2r_j+16cr_j^2)/T$, increasing with $r_j$; the combined weights $C_{31}+C_{32}\le1$ give the bound $A$. In the reverse direction, dividing the target-$i$, source-$3$ coefficient by $\lambda_i$ gives

$$
256c/r_i+16c^2/r_i^2\le b,\qquad i=1,2.
\tag{132.4}
$$

Their contribution is at most $bx$. The zero fourth root makes every remaining mixed coefficient zero. Because $c\le217/300$, $b<272$, and for every $x\ge0$,

$$
bx-272\max(q^2,x)\le-(272-b)q^2.
\tag{132.5}
$$

For $x\le q^2$ use $bx\le bq^2$; for $x\ge q^2$ use $(b-272)x\le(b-272)q^2$. Combining these estimates proves (132.2). All bounds spend the same actual row masses; there is no independent maximization of the diagonal and off-diagonal cold data. $\square$

## 133. The actual Gibbs entropy and a strict exact scalar floor

**Theorem 133.1 (localized original rank-three floor).** Every physical complex density with spectrum $(r^3,1,c^3,0)/T$ in (131.1), including $c=0$, satisfies $\Delta>1/100000$ at every actual cold occupation.

Proof. The exact relative entropy in (130.1) is

$$
D_{\rm rel}(\rho\Vert D)=\log(9/8)+w\log8+\log(4097/4096)+q\log4096-S_{\rm vN}(\rho).
\tag{133.1}
$$

The cold linear term is $\gamma(1+4095q)$. Insert (132.2); its high-high loss is exactly paid by (131.3). In the small branch the row-$3$ field is charged through $w_{\rm use}=w$ and $\mu_3/(4T)=\beta L/4$; in the large branch, replacing $w$ by $w_h$ costs at most $fL$. Using (130.3) and $m_{\rm hi}=(1-L)m_r$ therefore gives

$$
\begin{aligned}
\Delta\ge{}&\gamma-\alpha\log(4097/4096)+(1-L)G_w(r)+\alpha h(L)+M(L)\\
&-\gamma A+\gamma[(272-b)q^2-\lambda_{\rm field}q],\\
M(L)={}&
\begin{cases}
[(3-a_f)/8-\alpha\log(9/8)]L,&0\le c\le7/20,\\
-\alpha L\log9,&7/20\le c.
\end{cases}
\end{aligned}\tag{133.2}
$$

For clarity, the constant warm field splits as
$\log(9/8)=(1-L)\log(9/8)+L\log(9/8)$; in the small branch the additional $L$ charge is $\beta L/4-\alpha L\log(9/8)$. In the large branch it is $-fL-\alpha L\log(9/8)=-\alpha L\log9$. This derives (133.2) from the true joint entropy rather than a comparison entropy.

Use $(1-L)G_w(r)\ge\theta k(1,r)/(4T)$, complete the $q$ square over all real numbers, and use

$$
h(L)\ge g(L):=L(1-L+\log(1/L)),\quad g(0)=0,
\qquad g'(L)=\log(1/L)-2L>0\quad(0<L\le1/10).
\tag{133.3}
$$

The entropy inequality follows from $-\log(1-L)\ge L$. It is enough to certify

$$
\gamma-\alpha\log(4097/4096)+\frac{\theta k(1,r)}{4T}
+\alpha g(L)+M(L)-\gamma A
-\frac{\gamma\lambda_{\rm field}^2}{4(272-b)}
>\frac1{100000}.
\tag{133.4}
$$

The byte-preserved [exact replay](../../wu-phase-complete-orbit-20261205/rank-three/rank-three-replay.py) proves this inequality on the two closed rectangles $[7/4,7/3]\times[0,7/20]$ and $[7/4,7/3]\times[7/20,217/300]$, using their respective expressions for $M$. These rectangles contain (131.1), since $31(7/3)/100=217/300$. Certifying the scalar expression on those rectangles does not extend the warm lemma beyond its physical ratio hypothesis.

Here is the exact arithmetic certificate underlying that replay. For each box $[r_-,r_+]\times[c_-,c_+]$, use

$$
\begin{gathered}
T_-=1+r_-^3+c_-^3,\quad T_+=1+r_+^3+c_+^3,\\
L_- =\frac{c_-^3}{1+r_+^3+c_-^3},\quad
L_+ =\frac{c_+^3}{1+r_-^3+c_+^3},\quad
A_+=\frac{256c_+^2r_++16c_+r_+^2}{T_-},\\
d_-=272-256c_+-16c_+^2>0,\quad
\delta=\max(0,r_--2,2-r_+),\quad k(1,r)\ge\delta^2(2+r_-).
\end{gathered}\tag{133.5}
$$

All boxes have $L_+<1/10$. Enclose $\log2$ outwards by a rational grid of denominator $10^{16}$, using 24 terms of the positive atanh series. Enclose $\log(9/8)$ and $\log(4097/4096)$ from above by 10 and 5 terms respectively, with the exact geometric tail

$$
\log x=2\sum_{j=0}^{n-1}\frac{z^{2j+1}}{2j+1}+R_n,\quad
z=\frac{x-1}{x+1},\quad
0\le R_n\le\frac{2z^{2n+1}}{(2n+1)(1-z^2)}.
\tag{133.6}
$$

This gives rational $\alpha_-\le\alpha\le\alpha_+$. For the variable logarithm $x=1/L_->10$, reduce exactly by $2^e$ to $[1,2)$ and use 18 positive atanh terms on the integer grid $2^{52}$, rounding each multiplication and division down. The exponent $e$ is nonnegative, so $e(\log2)_-$ remains a lower bound. Denote the resulting lower bound for $g(L_-)$ by $g_-$. When $L_-=0$, take $g_-=0$ without evaluating a logarithm. A box is accepted only if the following rational quantity is strictly greater than $1/100000$:

$$
\begin{gathered}
\gamma-\alpha_+\log(4097/4096)_+
+\frac{\theta\delta^2(2+r_-)}{4T_+}
+\alpha_-g_-+M_- -\gamma\left(A_++\frac{\lambda_{\rm field}^2}{4d_-}\right),\\
M_-=
\begin{cases}
[(3-a_f)/8-\alpha_+\log(9/8)_+]L_-,&\text{small branch},\\
-[f+\alpha_+\log(9/8)_+]L_+,&\text{large branch}.
\end{cases}
\end{gathered}\tag{133.7}
$$

The small-branch coefficient is positive, checked rationally. The endpoint choices in (133.5) and monotonicity in (133.3) make (133.7) a lower bound on (133.4). If a box is not accepted, the algorithm bisects its longer side at its rational midpoint and checks both closed children; their union is the parent, including the common edge. Starting from each full rectangle therefore proves coverage once all leaves pass. The [fresh output](../../wu-phase-complete-orbit-20261205/rank-three/rank-three-replay-output.txt) accepts exactly 723 closed boxes at maximum depth 16 in the small branch, and 1036 at depth 14 in the large branch. It also checks the rational warm slack and localization constants in §§131 and 134. Every decision uses integers and rational arithmetic, with no floating-point acceptance criterion. Both formulas apply at $c=7/20$, and the $c=0$ edge is directly included. This proves the theorem. $\square$

## 134. Exhaustion of every rank-three spectrum and occupation

**Theorem 134.1 (original Wu inequality for every complex rank-three state).** At exactly (130.1)'s root odds $(2,16)$, every complex trace-one PSD two-mode density of rank three satisfies $\Delta(\rho)>0$, at every physical occupation. Under $Y=D^{1/6}XD^{1/6}$, $\rho=Y^3/\operatorname{Tr}Y^3$, the observable deficit in the continuous PSD extension of Wu v1 (3.54) is $(\operatorname{Tr}Y^3)\Delta(\rho)$ and rank is preserved. Thus the same strict statement holds for each nonzero positive rank-three observable, with the original coefficient and signed physical jumps.

Proof. The high-occupation implication in (130.4) covers $q\ge1/5$. Suppose $q\le1/5$ and $\Delta\le0$. The bulk and marginal bounds give

$$
E_w<h_*:=\frac{9477}{1136000},\qquad
s<\frac{23}{1000}.
\tag{134.1}
$$

Ky Fan applied to the rank-two projection onto the least-eigenvalue cold line gives $\lambda_3+\lambda_4=L\le s$; it does not identify the cold eigenbasis with the joint eigenframe. The six-cost bound (109.2)–(109.4) and the triangle floor exclude all four triangular costs, since $1/96>h_*$. For roots $(r,1,c,0)$, the other paired cost is $B=k(c,r)+k(0,1)=k(c,r)+1$. For nonnegative $x=a^2,y=b^2$, the exact identity

$$
(x-y)^2(x+y)-\frac89(x^{3/2}-y^{3/2})^2
=\frac{(a-b)^4(a^2+4ab+b^2)}9\ge0
$$

gives $k(c,r)\ge(8/9)(\sqrt{8c^3}-\sqrt{r^3})^2$. Together with $1\ge8/9$ and the reverse Euclidean triangle inequality on $(\sqrt{r^3},1)$ and $(\sqrt{8c^3},0)$, this proves

$$
\begin{aligned}
\frac{B}{4T}
&\ge\frac2{9T}\big[(\sqrt{r^3}-\sqrt{8c^3})^2+1\big]\\
&\ge\frac29\big(\sqrt{1-L}-\sqrt{8L}\big)^2
>\frac{121}{1800}>h_*.
\end{aligned}\tag{134.2}
$$

Indeed $L<23/1000$ gives $\sqrt{1-L}>49/50$ and $\sqrt{8L}<43/100$, so their difference is greater than $11/20$, proving the strict rational comparison in (134.2).

Thus the A pairing is uniquely cheapest among the six candidates. Its cost $A_{\rm pair}=k(1,r)+k(0,c)$ contains the nonnegative extra $c^3$, so

$$
\frac{A_{\rm pair}}{4T}\ge(1-L)f_A(1/r),\qquad
f_A(x)=\frac{(2x-1)^2(2x+1)}{4(1+x^3)},\qquad
f_A'(x)=\frac{(2x-1)(2x^3+3x^2+12x+2)}{4(1+x^3)^2}.
\tag{134.3}
$$

This function decreases on $[0,1/2]$ and increases on $[1/2,1]$. The exact endpoint inequalities $(977/1000)f_A(3/7)>h_*$ and $(977/1000)f_A(4/7)>h_*$, checked by the replay, force $7/4<r<7/3$. Finally,

$$
\frac{1+r^{-3}}{1-L}<\frac{1+(4/7)^3}{977/1000}<\frac54,\qquad
\left(\frac cr\right)^3=L\frac{1+r^{-3}}{1-L}
<\frac{23}{1000}\frac54<\left(\frac{31}{100}\right)^3.
\tag{134.4}
$$

The hypothetical state lies in (131.1), where Theorem 133.1 gives $\Delta>1/100000$, a contradiction. Repeated positive eigenvalues, arbitrary complex phases, singular marginals and $q=1/5$ cause no loss in these inherited or local bounds. No common $1/100000$ floor outside the localized ratios is asserted. $\square$

## 135. Rank-three provenance, replay and independent review

The byte-preserved author input is [all-rank-three.txt](../../wu-phase-complete-orbit-20261205/rank-three/all-rank-three.txt), with its [original exact script](../../wu-phase-complete-orbit-20261205/rank-three/rank-three-replay.py), [supplied output](../../wu-phase-complete-orbit-20261205/rank-three/supplied-replay-output.txt), and a [fresh matching replay](../../wu-phase-complete-orbit-20261205/rank-three/rank-three-replay-output.txt). The source proof and its integration amendments retain distinct provenance. The certificate supports the scalar and elementary rational steps; the analytic physical reductions and global quantifiers are proved above using the explicitly inherited results.

The completed [Pro review](../../wu-phase-complete-orbit-20261205/rank-three/oracle-audit.txt), task `b56d3a5f-49b2-4efd-abf4-18496d002941`, reached terminal `stop` and `[DONE]`, observed model `gpt_6_pro`, effort `pro`. It validates the analytic route conditional on the inherited results and actual replay, and expressly does not claim to have executed the certificate. The [audit receipt](../../wu-phase-complete-orbit-20261205/rank-three/audit-receipt.json) pins the complete local stream and request hashes, input hashes, terminal metadata and evidence bytes. The actual replay closes that computational qualification. The [integration expansions](../../wu-phase-complete-orbit-20261205/rank-three/amendments.txt) spell out the physical wedge restriction, B-pairing coercivity, the nonnegative second A-pair term and the exact entropy field.

The separate [independent Codex review](../../wu-phase-complete-orbit-20261205/rank-three/independent-audit.txt) completed with exit $0$, verdict `approve`, no findings and no required repairs. Its terminal result and all recorded replay hashes were verified after exit. Its [independent implementation](../../wu-phase-complete-orbit-20261205/rank-three/independent-replay.py) imports no author checker; it expands the literal signed CAR identity in sixteen real variables, checks both raw warm duals and every slack family, and derives the cold exponents, Jensen credit, Gibbs field and exhaustion constants. Its different logarithm implementation, decimal rounding and ternary partition give 1075 and 1483 closed cells, at depths 10 and 9. The exact minimum accepted lower bounds are $1002396293803922099/10^{23}$ and $10231275718197170559/10^{24}$, each greater than $1/100000$. The [cells](../../wu-phase-complete-orbit-20261205/rank-three/independent-cells.json), [statistics](../../wu-phase-complete-orbit-20261205/rank-three/independent-statistics.json) and [output](../../wu-phase-complete-orbit-20261205/rank-three/independent-replay-output.txt) retain that independent certificate. A fresh publication replay reproduces these bytes. The [verification manifest](../../wu-phase-complete-orbit-20261205/rank-three/independent-verification.json) records the author's 723/1036 boxes and the inherited native replays: both occupation ranges, 198 bulk cells and 4071 marginal cells all pass. These exact scripts and outputs are retained alongside it; green replay output supports, rather than replaces, the inherited analytic proofs reread by the auditor.

The physical normalization, exact coefficient and one-mode inequality are from [Wu v1 (3.54)–(3.55), Theorem 3.1 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54). The printed universal problem quantifies over positive invertible observables; the present theorem addresses its continuous rank-three PSD boundary. The common cold row budget, warm degree-price construction, scalar rectangle certificate and all-rank-three exclusion are repository-derived deductions. No exhaustive literature-priority claim is made. These are outstanding formalization candidates for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256); native intake does not constitute Lean or kernel acceptance.

The sign for unrestricted full-rank two-mode densities remains open. General higher-rank, other odds, regrouped multimode and filter results are outside this append. No main trureturing mutation, Lean job, frozen membership or official all-density Wu acceptance is asserted.

## 追加锚（本行以下为增补区）

## 136. Full-rank physical exterior at the original Wu odds

This append follows the accepted rank-three [Theory #450](https://github.com/the-omega-institute/trureturing-source-theories/pull/450), merge `73722774e7aa582fce9d21b4cc21c357dccb5873`. It retains all previous manuscript bytes, atoms, dispositions and context history. Keep the ordinary physical coefficients and normalization (130.1)–(130.2), the literal complex jumps $J_w=e\otimes I$, $J_c=Z\otimes e$, the actual occupations $q,w$, and the actual cold marginal $\sigma=\operatorname{Tr}_w\rho$. In particular $s=\lambda_{\min}(\sigma)$ is not substituted for $q$. The source problem is [Wu, arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54), at exactly cube-root Gibbs odds $(2,16)$.

For ordered positive eigenvalues, divide their cube roots by the second root and write

$$
\begin{gathered}
(r_1,r_2,r_3,r_4)=(r,1,c,d),\quad r\ge1\ge c\ge d>0,\quad u=d/c,\\
T=1+r^3+c^3+d^3,\quad\lambda_i=r_i^3/T,\quad L=\lambda_3+\lambda_4,\\
\mathcal R=\{7/4\le r\le7/3,\ 0<d\le c\le31r/100\},\\
\mathcal B=\{49/25<r<51/25,\ 7/100<c<1/5,\ 4/25<u<41/50\}.
\end{gathered}\tag{136.1}
$$

The next three sections prove $\Delta>1/200000$ on $\mathcal R\setminus\mathcal B$, for every complex physical eigenframe and every actual $q$. The inherited all-rank cuts exclude every nonpositive state outside $\mathcal R$. Thus every physical full-rank state outside $\mathcal B$ has strict original signed positivity. The general sign inside $\mathcal B$ remains open. The low-root zero faces used in the certificates have their continuous values.

## 137. Both low target rows share the physical cold budget

**Lemma 137.1 (four-root cold allocation).** On $\mathcal R$, put $C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2$, $S_w=W_{12}+W_{21}$ as in §131, and

$$
b=256c+16c^2<272,\quad
A=\frac{256c^2r+16cr^2+256d^2+16d}{T},\quad
D_c=4\gamma(256r^2+16r).
\tag{137.1}
$$

Then the actual mixed cold quantity of (132.2) satisfies

$$
\mathcal M_c\le272q-(272-b)q^2+A+\frac{D_c(1-S_w)}{4T\gamma}.
\tag{137.2}
$$

Proof. Set $a=\sum_i\lambda_iC_{ii}$ and $x=\sum_{i=1}^2\lambda_i(C_{i3}+C_{i4})$. Exactly the same partial-isometry and weighted Jensen argument as (132.3) gives $a\le q-\max(q^2,x)$: on the two high rows the omitted diagonal row mass includes both low columns. The contribution with high target and low source is at most $bx$, since division by $\lambda_i$ gives $256r_j/r_i+16r_j^2/r_i^2\le b$ for $i\le2<j$. The high-high off contribution is at most $D_c(1-S_w)/(4T\gamma)$ by the literal complex CAR inequality (125.1).

For the remaining off cells, with target $3$ or $4$, enlarge the sum by adding their two nonnegative loops. The resulting rectangular matrix has each row sum and column sum at most one, and total mass at most two. If $x_3\ge x_4\ge0$ and $y_1\ge y_2\ge y_3\ge y_4\ge0$, its weighted sum is at most $x_3y_1+x_4y_2$. Indeed its total column-weighted sum is at most $y_1+y_2$ and its row-$3$ sum is at most $y_1$; split the target weights into $x_4$ and $x_3-x_4$. Apply this separately to target weights $(c^2,d^2)$ and source roots, and target weights $(c,d)$ and squared source roots. The resulting bound is exactly $A$. Adding loops here only enlarges an upper bound on the off contribution; the true diagonal is still bounded by $272a$. Finally use (132.5). This proves (137.2) without spending independent row budgets for diagonal and off-diagonal entries. $\square$

## 138. Warm prices with an arbitrary lower-root ratio

**Lemma 138.1 (four-root warm and entropy comparison).** Keep $k,f,a_f,\theta,\lambda_{\rm field}$ from (130.2), set $\beta=(3-a_f)/2$, and use the true joint entropy

$$
S_{\rm vN}(\rho)=h(L)+(1-L)S_{\rm vN}(\omega_r)+Lh\left(\frac{d^3}{c^3+d^3}\right).
\tag{138.1}
$$

On $\mathcal R$ the original signed deficit is bounded below by

$$
\begin{aligned}
\Delta\ge{}&\gamma-\alpha\log(4097/4096)+\frac{\theta k(1,r)}{4T}
-\gamma\left[A+\frac{\lambda_{\rm field}^2}{4(272-b)}\right]+B_l,\\
B_l={}&\begin{cases}
\alpha h(L)+\min\left\{\dfrac{\theta k(d,c)}{4T},\ [\beta/4-\alpha\log(9/8)]L\right\},&c\le7/20,\\
\alpha\left[h(L)+Lh\left(\dfrac{d^3}{c^3+d^3}\right)-L\log9\right],&c\ge7/20.
\end{cases}
\end{aligned}\tag{138.2}
$$

Proof. Use the high degree prices $\mu_1=k(1,r)-a_f+D_c$, $\mu_2=0$. In the small branch subtract the warm field $a_fr_i^3$ on all four rows and put

$$
S_l=c^3+d^3,\quad M_l=\min\{k(d,c)-a_fd^3,\ \beta S_l\},\quad
\mu_3=M_lc^3/S_l,\quad\mu_4=M_ld^3/S_l.
\tag{138.3}
$$

At $S_l=0$ use zero low prices. These prices may be negative; only their upper bounds $\mu_i\le\beta r_i^3$ are needed. Every high-low slack of §131 remains nonnegative with either low root in place of $c$, using $0\le d\le c\le7/20$. Both low loops have slack $(3-a_f)r_i^3-2\mu_i\ge0$. Cell $43$ has adjusted cost at least $M_l=\mu_3+\mu_4$. The directed difference identity

$$
k(c,d)-k(d,c)=(c-d)(7c^2+5cd+7d^2)
\ge a_f(c^3-d^3)
\tag{138.4}
$$

also pays cell $34$. Thus the same summation as (131.4) gives the warm comparison (131.3), replacing $\mu_3$ by $M_l$, $T$ by the four-root total, and keeping $w_{\rm use}=w$. In the large branch use zero low prices and omit both low row fields. The same large-branch high-low estimates use $d/r\le c/r\le31/100$, and every raw low-low cost is nonnegative. Here $w_{\rm use}=w_h$ and $0\le w-w_h\le L$.

Insert this comparison and (137.2) into the exact physical deficit and (133.1). The high-high loss cancels the price $D_c(1-S_w)/(4T)$. The upper qubit contributes $(1-L)G_w(r)\ge\theta k(1,r)/(4T)$. In the small branch the remaining low expression is

$$
\alpha Lh(d^3/S_l)-\alpha L\log(9/8)+\frac{M_l}{4T}.
\tag{138.5}
$$

If the first term of (138.3) is selected, (138.5) is $L G_w(c/d)$, because the lower thermal qubit has warm empty probability $d^3/S_l$. Wu's original one-mode inequality gives the lower bound $\theta k(d,c)/(4T)$, including $d=0$ by continuity. If the second is selected, dropping its nonnegative binary entropy gives $[\beta/4-\alpha\log(9/8)]L$. In the large branch the omitted field costs at most $fL$, giving exactly the second branch of $B_l$. Complete the actual cold quadratic $\gamma[(272-b)q^2-\lambda_{\rm field}q]$ over all real $q$. This proves (138.2) for every actual occupation, with no condition on the complex eigenframe. $\square$

## 139. Exact closed exterior cover and inherited exhaustion

**Theorem 139.1 (strict original physical full-rank exterior).** Every complex physical full-rank two-mode state at root odds $(2,16)$ with $(r,c,d/c)\notin\mathcal B$ has $\Delta>0$. On $\mathcal R\setminus\mathcal B$ one has the uniform stronger floor $\Delta>1/200000$, including all boundary faces of $\mathcal B$. For a nonzero positive observable $H$, $Y=D^{1/6}HD^{1/6}$ and $\rho=Y^3/\operatorname{Tr}Y^3$ give the original Wu deficit $(\operatorname{Tr}Y^3)\Delta$ with the same strict sign and physical coefficients.

Proof. For the localized floor use (138.2). In the small branch, bound $h(L)$ below by $g(L)=L(1-L+\log(1/L))$ as in (133.3). In the large branch use

$$
h(L)+Lh(d^3/S_l)\ge-\lambda_3\log\lambda_3-\lambda_4\log\lambda_4+L(1-L).
\tag{139.1}
$$

This follows by expanding the joint entropy and using $-(1-L)\log(1-L)\ge L(1-L)$. On the covering domain $0\le c\le217/300$, $0\le u\le1$, both $L$ and the lower masses are less than $1/8$. Thus $L(1-L)$, $g(L)$ and $-x\log x$ are increasing on the required ranges.

The archived [exact checker](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-localization-replay.py), with the byte-preserved §133 arithmetic dependency, certifies these seven closed rectangles. Write $R=[7/4,7/3]$, $C=[7/100,1/5]$, $U=[0,1]$ and $R_0=[49/25,51/25]$:

$$
\begin{gathered}
R\times[0,7/100]\times U,\quad
R\times[1/5,7/20]\times U,\quad R\times[7/20,217/300]\times U,\\
[7/4,49/25]\times C\times U,\quad[51/25,7/3]\times C\times U,\\
R_0\times C\times[0,4/25],\quad R_0\times C\times[41/50,1].
\end{gathered}\tag{139.2}
$$

Their union is the complement of the open box in the larger rectangular domain. For each box, put $d_-=c_-u_-$, $d_+=c_+u_+$. Use the endpoint bounds

$$
\begin{gathered}
T_-=1+r_-^3+c_-^3+d_-^3,\quad T_+=1+r_+^3+c_+^3+d_+^3,\\
L_-=\frac{c_-^3+d_-^3}{1+r_+^3+c_-^3+d_-^3},\quad
L_+=\frac{c_+^3+d_+^3}{1+r_-^3+c_+^3+d_+^3},\\
A_+=\frac{256c_+^2r_++16c_+r_+^2+256d_+^2+16d_+}{T_-},\quad
272-b\ge272-256c_+-16c_+^2>0.
\end{gathered}\tag{139.3}
$$

The high warm square is bounded with $\delta_r=\max(0,r_--2,2-r_+)$, giving $k(1,r)\ge\delta_r^2(2+r_-)$. The low square uses $\delta_u=\max(0,2u_--1,1-2u_+)$, giving $k(d,c)\ge c_-^3\delta_u^2(1+2u_-)$. In (139.1) use the lower mass endpoints $c_-^3/T_+$, $d_-^3/T_+$, with continuous zero convention. Constants, positive logarithm series and downward rounding are exactly those described in §133. A leaf is accepted only by the strict rational comparison with $1/200000$. Otherwise bisect its longest scaled side, with scales $(1,2,c_+)$, at its rational midpoint and check both closed children. The [fresh final-layout replay](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-localization-replay-output.txt) terminates with leaf counts $31,629,17629,2023,3022,9076,5970$, at maximum depths $11,15,21,19,21,21,19$. This is a finite exact coverage certificate, not a numerical search. The physical warm lemmas are used on $\mathcal R$; evaluating the scalar lower bound on larger rectangles does not extend those lemmas beyond $c/r\le31/100$.

For exhaustion, suppose $\Delta\le0$. The all-rank inputs (130.4) give $q<1/5$, $E_w<h_*=9477/1136000$, and $L\le s<23/1000$. The triangle costs are at least $1/96>h_*$. For the other pairing $B=k(c,r)+k(d,1)$, the exact identity used in (134.2), applied to both terms, and the reverse Euclidean triangle inequality give

$$
\frac B{4T}\ge\frac29\left(\sqrt{1-L}-\sqrt{8L}\right)^2>\frac{121}{1800}>h_*.
\tag{139.4}
$$

The remaining pairing is $k(1,r)+k(d,c)\ge k(1,r)$. Hence (134.3), its endpoint comparisons with $h_*$, and $1-L>977/1000$ force $7/4<r<7/3$. Since $c^3/T\le L$, (134.4) still implies $c/r<31/100$. These are all-rank reductions and retain both low masses. Thus the state lies in $\mathcal R$, where the exact exterior floor forces it into $\mathcal B$. All larger-region exterior points were excluded by these inherited physical cuts; the common localized floor is not asserted there. The homogeneous normalization is (101.2) and §121. $\square$

## 140. The same physical cold marginal is smaller still

**Corollary 140.1 (necessary marginal and joint conditioning).** Every physical full-rank state with $\Delta\le0$ at these exact odds must satisfy, in addition to $\mathcal B$,

$$
s-L<\frac3{400},\qquad s<\frac9{1000},\qquad\lambda_4>\frac1{7000000}.
\tag{140.1}
$$

Proof. The open root box implies, by monotonicity of the rational spectral fractions,

$$
\frac{22}{25}<\lambda_1<\frac{179}{200},\quad
\frac{21}{200}<\lambda_2<\frac{59}{500},\quad
L<\frac3{2000},\quad T<\frac{48}{5},\quad d>\frac7{625}.
\tag{140.2}
$$

The last two give $\lambda_4=d^3/T>1/7000000$. For the marginal use the exact sourced Theorem 101.1, with $x_i=\sqrt{\lambda_i}$ decreasing and square-root warm weights $a_0=1/3$, $b_0=\sqrt8/3$. Its placements use the same overlap matrix for $\sqrt\rho$ and $\rho$, in an eigenbasis of this same cold marginal. At the smallest first coordinate $L$, both ordinates attain simultaneously

$$
u_0^*=b_0x_3+a_0x_4,\quad u_1^*=b_0x_1+a_0x_2,\quad
(u_0^*)^2+(u_1^*)^2\le1,\quad
u_0^*<39/1000,\quad u_1^*>99/100.
\tag{140.3}
$$

Here $x_3<307/10000$, $x_4<252/10000$ prove the first ordinate bound with $b_0<943/1000$. For the second, write its square as
$(1-L)[1-(r^{3/2}-\sqrt8)^2/(9(1+r^3))]$; the root box gives $|r^{3/2}-\sqrt8|<86/1000$ and (140.2) proves (140.3). These and the following strict rational comparisons are independently checked in the [marginal replay](../../wu-phase-complete-orbit-20261205/rank-four-exterior/marginal-replay.py).

All other placement levels $v$ are at least $\lambda_2>s$, since $s<23/1000$ by the inherited marginal cut. Therefore the section vertices in Theorem 101.1 are the low-level points if $s=L$, or intersections of segments from level $L$ to a higher level. For $z=s-L$, every such segment obeys

$$
u_0\le u_0^*+\frac{16}{5}z,\qquad
u_1\le u_1^*-\frac{37}{50}z.
\tag{140.4}
$$

For the first slope, each higher ordinate is at most $\sqrt v$ by weighted Cauchy–Schwarz, and
$\sqrt v/(v-L)\le(1/\sqrt{21/200})/(1-1/70)<16/5$.
For the second, group the higher column's eigenvalues. If they are $\lambda_1,\lambda_2$, the other ordinate is at most $u_0^*$ and the level difference is at most one, giving a loss slope greater than $37/50$. If they are $\lambda_2$ and a low mass, the loss is at least $(x_2-39/1000)/3>95/1000$ and the level difference is at most $\lambda_2<118/1000$; their ratio exceeds $37/50$. Here each low square root is less than $39/1000$, as shown above. If they are $\lambda_1$ and a low mass, the loss is at least

$$
b_0\sqrt{\lambda_1}-(b_0-a_0)\sqrt{\lambda_2}-\frac{39}{3000}
>\frac{37}{50}\lambda_1.
\tag{140.5}
$$

Indeed $b_0>942/1000$, $b_0-a_0<610/1000$, and $\sqrt{\lambda_2}<344/1000$. The function $(942/1000)\sqrt v-(37/50)v$ decreases on $[22/25,179/200]$, and its endpoint is bounded below using $\sqrt{179/200}>946/1000$. The resulting rational strict inequality proves (140.5), and the level difference is at most $\lambda_1$. Replacing any level-$L$ base by its simultaneous coordinatewise maximum only enlarges these segment upper bounds. The section vertex description and convexity now prove (140.4) throughout the section. Both right sides are positive on $0\le z<23/1000$.

For $d_B=1-M(x;s)$ in Theorem 101.1, (140.3)–(140.4) yield

$$
\begin{aligned}
d_B&\ge\left[2\frac{37}{50}u_1^*-2\frac{16}{5}u_0^*\right]z
-\left[(16/5)^2+(37/50)^2\right]z^2\\
&\ge\frac65z-11z^2.
\end{aligned}\tag{140.6}
$$

This lower polynomial increases on $[0,23/1000]$. If $z\ge3/400$, then $d_B\ge1341/160000$. Since $d_B\in[0,1]$ and $t-t^2/2$ is increasing there, the exact Theorem 101.1 gives

$$
E_w\ge d_B-d_B^2/2\ge\frac{1341}{160000}-\frac12\left(\frac{1341}{160000}\right)^2
>\frac{9477}{1136000}=h_*.
\tag{140.7}
$$

This contradicts the strict physical energy cap used in Theorem 139.1. Therefore $z<3/400$ and $s<L+3/400<9/1000$. No pinching or replacement marginal enters the argument. $\square$

## 141. Exterior provenance, final-layout replay and remaining scope

The author inputs [localization proof](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-localization.txt), [exact exterior checker](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-localization-replay.py), [supporting ratio proof](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-ratio.txt), [ratio checker](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-ratio-replay.py), and [same-marginal argument](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-marginal-localization.txt) are preserved byte for byte. Their arithmetic dependency is the accepted #450 rank-three checker, duplicated without modification beside them solely to retain the scripts' original relative paths. The [ratio replay](../../wu-phase-complete-orbit-20261205/rank-four-exterior/rank-four-ratio-replay-output.txt) also checks the stronger $1/100000$ floor for $d\le c/7$ on $3633$ and $1400$ closed cells. These supporting calculations use the same physical warm and cold quantities; they do not settle the remaining interior box.

The terminal [independent CLI audit](../../wu-phase-complete-orbit-20261205/rank-four-exterior/independent-audit.txt) has verdict `approve`, carrier exit $0$, no defects and no required repairs. Its separate implementation imports no author checker and uses independent 40-term logarithm brackets, a $10^{20}$ constant grid and 60-bit variable rounding. It verifies all seven closed-region volumes and boundaries and the same $38380$ exterior leaves and $5033$ ratio leaves. The [portable publication replay](../../wu-phase-complete-orbit-20261205/rank-four-exterior/independent-cover.py) changes only source-location plumbing in the preserved original implementation; its fresh output and statistics reproduce the independent rational results.

The [Pro audit](../../wu-phase-complete-orbit-20261205/rank-four-exterior/oracle-audit.txt), task `87d9e691-0f93-47c3-960c-7d823420063f`, reached terminal `stop` and `[DONE]`, observed `gpt_6_pro`, effort `pro`. It supports the analytic route conditional on the inherited exact suppliers and common-section Theorem 101.1, and does not claim to have run the cover. The actual final-layout replays discharge that computational qualification. The source theorem was independently reread: its placements use the same Birkhoff matrix for both spectral powers, its section vertices have support at most two, and its conclusion is precisely $E_w\ge d_B-d_B^2/2$. The grouped slopes, simultaneous base bounds and strict threshold in §140 are independently derived above and rationally checked. One sentence in the Pro audit incorrectly asserts nonnegative low prices: at $d=c/2>0$, $k(d,c)-a_fd^3=-a_fd^3<0$. The valid argument uses only $\mu_i\le\beta r_i^3$, as §138 and the independent CLI audit explicitly establish. This correction leaves the original proof and checkers unchanged. The audit's final boxed conditioning uses a weaker inherited bound; (140.2) and the marginal replay independently prove the stronger $1/7000000$ bound stated here. The [audit receipt](../../wu-phase-complete-orbit-20261205/rank-four-exterior/audit-receipt.json) pins source bytes, terminal metadata and the final replay hashes.

The exact original coefficient, physical normalization and one-mode inequality are from [Wu v1, Theorem 3.1, (3.54)–(3.55), Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54). The inherited repository inputs are Theorem 101.1, §§109 and 118, (130.4), §§131–134 and their cited all-rank occupation and marginal results, pinned above at accepted #450. The two-low-row allocation, arbitrary-ratio degree prices, exterior certificate and new same-marginal thresholds are repository-derived deductions; no exhaustive novelty claim is made. The integration expands the four-root exhaustion, entropy fields and grouped slopes rather than treating a replay or an audit as a replacement for those analytic arguments.

The exact formalization candidates are Lemmas 137.1 and 138.1, Theorem 139.1 and Corollary 140.1, with the hypotheses, continuous boundary conventions and physical normalization displayed here. They remain outstanding in the native ledger. This delivery supplies no Lean or kernel acceptance, no unrestricted full-rank positivity, no cold-decision result, no Gibbs synchronization and no many-mode proof. The main rank-four sign inside $\mathcal B$ remains open even after (140.1). The Gibbs state $\rho=D$ lies inside it, with roots $(2,1,1/8,1/16)$ and $u=1/2$, and has $\Delta=0$; strict positivity throughout the interior is not asserted.

## 追加锚（本行以下为增补区）

## 142. Occupation differences and independent parity slices after the exterior

This batch follows Theory [#451](https://github.com/the-omega-institute/trureturing-source-theories/pull/451), §§136–141, whose full-rank exterior result at root odds $(2,16)$ precedes these independent symmetry slices. Every earlier byte, atom status and context-history entry remains historical and unchanged. The unrestricted two-mode faithful interior sign remains open. The present statements concern the actual finite signed-spin generator in [Wu, arXiv:2610.33686v1](https://arxiv.org/html/2610.33686v1), especially (3.54)–(3.55), with all occupation signs and Gibbs fields retained.

The normalization and inherited inputs are fixed at Theory revision `73722774e7aa582fce9d21b4cc21c357dccb5873`: Lemmas 3.1, 3.2 and 11.1 of [the all-real repeated-middle volume](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md), and §§80–81,85 here. Take $n\ge2$, real $p>1$, $p'=p/(p-1)$, $0\le\beta_j\le\beta<\infty$, $a_j=(1+e^{\beta_j})^{-1}$, $b_j=1-a_j$, $d_j=\operatorname{diag}(a_j,b_j)$, and $D=\bigotimes_jd_j$. Use either complete source occupation gauge of §80, with its actual lowering jumps $J_j$, so $J_j^*J_j=N_j$ and $J_jJ_j^*=I-N_j$. Different gauges transport the state together with the jumps. All traces below are ordinary, logarithms are natural, and zero eigenvalues have the continuous entropy convention.

For a density $\rho\ge0$, set $\theta=1/p$, $t_j=e^{\beta_j/p}$, $\gamma_j=pp'/[2(1+t_j^p)]$, and

$$
\begin{aligned}
C_j(u,w)&=\gamma_j(t_ju-w)((t_ju)^{p-1}-w^{p-1}),\\
E_j(\rho)&=\gamma_j\bigl[\operatorname{Tr}\rho(t_j^pJ_jJ_j^*+J_j^*J_j)
-t_j^{p-1}\operatorname{Tr}(\rho^{1-\theta}J_j\rho^\theta J_j^*)
-t_j\operatorname{Tr}(\rho^\theta J_j\rho^{1-\theta}J_j^*)\bigr],\\
\Delta(\rho)&=\sum_jE_j(\rho)-A_p(\beta)D_{\rm rel}(\rho\Vert D),\\
A_p(\beta)&=\frac{pp'\sinh(\beta/(2p))\sinh(\beta/(2p'))}{\beta\sinh(\beta/2)},\qquad A_p(0)=\tfrac12.
\end{aligned} \tag{142.1}
$$

In a complex spectral basis with density eigenvalues $\lambda_i$, the directed energy is $\sum_{i,k}C_j(\lambda_i^{1/p},\lambda_k^{1/p})|\langle\psi_i,J_j\psi_k\rangle|^2$, target first. This follows by the sandwich calculation of the pinned Lemma 3.2, equally for the monomial jumps of §80. Both negative mixed terms are essential. For physical $X\ge0$, put $G=D^{1/(2p)}$, $T=\operatorname{Tr}(GXG)^p$, $\rho=(GXG)^p/T$ when $T>0$. Wu's original homogeneous deficit is exactly $T\Delta(\rho)$; every density is realized at $T=1$ by $X=G^{-1}\rho^{1/p}G^{-1}$. Zero $X$ is equality.

The frozen main-repository prior is `D5/S3/Quantum/Semigroups/WuParityOrbit.lean`, declarations `cubicDeficit_parity_orbit` and `cubic_inequality_of_commute_parity`, at the clean review lookup `e015441d7304fe591360813953ce241eccc0a1c5`. They already supply the equal-cap two-CAR-mode cubic orbit identity and parity inequality. The extension below adds all real exponents, arbitrary finite unequal caps, arbitrary signed finite mode number and fixed differences, spectators, the exact diagonal optimum, and separate three-mode spinor and time results. It does not rebrand that frozen cubic theorem as new. The prior block-product identity §85 assumes a tensor product; the new difference class includes nonproduct states.

## 143. Exact diagonal coefficient and tracial value

**Lemma 143.1 (sharp binary tensorization).** Define

$$
\begin{aligned}
B_j(q)&=q\log(q/a_j)+(1-q)\log((1-q)/b_j),\\
e_j(q)&=C_j(q^{1/p},(1-q)^{1/p}),\\
r_j(q)&=e_j(q)/B_j(q)\quad(q\ne a_j),\qquad r_j(a_j)=1,\\
c_j(p)&=\min_{q\in[0,1]}r_j(q),\qquad c_*(p)=\min_jc_j(p).
\end{aligned} \tag{143.1}
$$

These are continuous compact minima, $c_*(p)>A_p(\beta)$, and $\sum_jE_j(P)\ge c_*(p)D(P\Vert D)$ for every diagonal law $P$. The common best diagonal coefficient is exactly $c_*(p)$. If every $\beta_j=0$, then $c_*(p)=1$ for every real $p>1$.

Proof. Put $a=a_j$, $b=b_j$, $z=(b/a)q$, $y=1-q$. Then

$$
e_j(q)=\frac{a}{2\theta(1-\theta)}(z^\theta-y^\theta)(z^{1-\theta}-y^{1-\theta}).
$$

At $q=a+h$, $z=y=b$ at $h=0$, and $z'-y'=1/a$. Consequently $e_j(a+h)=h^2/(2ab)+o(h^2)$, exactly the leading term of $B_j(a+h)$. This proves the removable value. Endpoint denominators are positive and finite. Pinned Lemma 11.1 gives $r_j(q)>A_p(\beta_j)$ away from Gibbs, including singular binary laws; at Gibbs, $1>A_p(\beta_j)$. Compactness and pinned Lemma 3.1 give $c_j(p)>A_p(\beta_j)\ge A_p(\beta)$.

For each mode, freeze all other bits. Homogeneity of the directed cell gives the mass of that fiber times its binary energy. Thus

$$
E_j(P)\ge c_*\sum_{x_{-j}}P(x_{-j})D(P(X_j\mid x_{-j})\Vert d_j).
$$

The Gibbs fields sum to the full field, and conditioning reduces Shannon entropy, so

$$
\sum_jH(X_j\mid X_{-j})\le\sum_jH(X_j\mid X_1,\ldots,X_{j-1})=H(X).
$$

Summing proves the bound. Zero-mass fibers are omitted. Products with every site Gibbs except one attain or approach the minimum ratio at the minimizing site. An endpoint minimizer or the removed Gibbs point is approached by non-Gibbs laws inside $(0,1)$, so faithful products suffice for sharpness.

For the tracial value, Cauchy–Schwarz on the integrals of the two power derivatives, for $x\ge y\ge0$, gives

$$
(x^\theta-y^\theta)(x^{1-\theta}-y^{1-\theta})
\ge4\theta(1-\theta)(\sqrt{x}-\sqrt{y})^2.
$$

At $a=b=1/2$ this implies $e_j(q)\ge(\sqrt q-\sqrt{1-q})^2$. With $q=(1+u)/2$ and $0\le u\le1$, the latter is $1-\sqrt{1-u^2}$. Its derivative is $u/\sqrt{1-u^2}\ge\operatorname{atanh}u=B_j'(u)$, since the difference starts at zero and has nonnegative derivative. Integration, symmetry and endpoint continuity prove $e_j(q)\ge B_j(q)$. The Gibbs expansion proves sharpness at $1$. $\square$

## 144. Exact active interpolation at one occupation difference

**Theorem 144.1 (complex pair interpolation).** Fix $v\in\{0,1\}^n$ of Hamming weight at least two and put $S=\operatorname{supp}v$. Suppose $\rho_{xy}=0$ unless $x\mathbin\oplus y\in\{0,v\}$. After freezing the outside bits $z$, let $\rho_z$ be a normalized nonzero active block. There is a finite distribution of diagonal states $Q_\omega$ with exactly the spectrum of $\rho_z$ such that, for every $j\in S$,

$$
E_j(\rho_z)=\mathbb E E_j(Q_\omega),\qquad
D_{\rm rel}(\rho_z\Vert D_S)=\mathbb E D_{\rm rel}(Q_\omega\Vert D_S).
\tag{144.1}
$$

Hence every active deficit with any common real entropy coefficient is exactly the corresponding average of diagonal deficits. All complex frames, ranks, ties and source signs are included.

Proof. Partition the active cube into pairs $P=\{x,x\oplus v\}$. Diagonalize each $2\times2$ block by $U_P$. The squared entries $|U_P(x,a)|^2$ form a bistochastic matrix, thus a mixture of identity and swap. Independently in each pair choose one of these two permutations and place the pair's two eigenvalues on its vertices. Every resulting state has exactly the block spectrum and its expected diagonal is the physical diagonal of $\rho_z$.

A nonzero restriction of $J_j$ from a source pair $P$ to a target pair $Q$, for $j\in S$, is a single monomial $s|x\rangle\langle y|$, $|s|=1$. Each pair has one vertex with bit $j$ equal to one. Moreover $P\ne Q$: otherwise $v=e_j$, excluded by the weight hypothesis. Its squared eigenbasis entry is exactly

$$
|\langle\psi_{Q,a},J_j\psi_{P,b}\rangle|^2
=|U_Q(x,a)|^2|U_P(y,b)|^2.
\tag{144.2}
$$

The actual phase cancels. The independent permutation choices in these distinct pairs put the two eigenvalues on this physical directed edge with exactly probability (144.2). Multiplication by each directed cell and summation proves the energy identities, without changing any original negative sign. Spectral entropy is unchanged in each realization and the Gibbs field agrees in expectation, proving the entropy identity. Arbitrary choices in tied and zero blocks cause no exception. $\square$

## 145. Spectators, exact optimum and the two-mode corollary

**Theorem 145.1 (sharp fixed-difference Wu inequality).** Under the data of §142 and the support condition of Theorem 144.1, every density satisfies

$$
\sum_jE_j(\rho)\ge c_*(p)D_{\rm rel}(\rho\Vert D),\qquad
\Delta(\rho)\ge(c_*(p)-A_p(\beta))D_{\rm rel}(\rho\Vert D).
\tag{145.1}
$$

For every fixed $v$ of weight at least two, $c_*(p)$ is the exact best coefficient on the entire class. Equality in the original Wu inequality is precisely $\rho=D$, or $X=\lambda I$ with $\lambda\ge0$ in physical coordinates. In two modes $v=11$ is exactly the full total-occupation-parity commuting class, including arbitrary complex faithful states, unequal finite caps, and the cubic root odds $(2,16)$.

Proof. Write $\rho=\bigoplus_zm_z\rho_z$ using the outside occupations. For active modes Theorem 144.1 and Lemma 143.1 on the active cube imply

$$
\sum_{j\in S}E_j(\rho)\ge c_*\sum_zm_zD(\rho_z\Vert D_S).
$$

Here the active optimum is at least the global minimum $c_*$. For a spectator mode $j\notin S$, freeze its other outside bits. Its jump transfers a whole active block $B$ to $A$ with a diagonal unitary $V$ of the actual signs. Put $x=\operatorname{Tr}A$, $y=\operatorname{Tr}B$. Schatten Hölder gives

$$
\operatorname{Tr}(A^\theta VB^{1-\theta}V^*)\le x^\theta y^{1-\theta},\qquad
\operatorname{Tr}(A^{1-\theta}VB^\theta V^*)\le x^{1-\theta}y^\theta.
$$

The pure term is $\gamma_j(t_j^px+y)$ and the mixed coefficients in (142.1) are negative. Therefore that fiber energy is at least $C_j(x^\theta,y^\theta)$. Diagonal tensorization on the outside block-mass law gives $\sum_{j\notin S}E_j(\rho)\ge c_*D(m\Vert D_{S^c})$. Finally,

$$
D(\rho\Vert D)=D(m\Vert D_{S^c})+\sum_zm_zD(\rho_z\Vert D_S).
$$

Zero masses drop out. This proves (145.1). The faithful diagonal product minimizing sequences from Lemma 143.1 lie in every fixed-difference class, including when the minimizing site is a spectator; hence the coefficient is sharp. The strict gap $c_*>A_p(\beta)$ forces $\rho=D$ at equality. Translating by §142 gives exactly scalar $X$, including zero. No real-frame, simple-spectrum, rank, integer-exponent or positive-temperature restriction entered the proof. $\square$

The two single-flip matching classes $v=01,10$ in two modes are occupation-block states covered by the prior block comparison in [the rank-two volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md), §§37–38, especially (38.7); its Hölder argument and the strict all-real one-qubit bound extend the original Wu inequality to real exponents. Swapping the physical sites transports the signs and reference. Their sharp coefficient is not identified here with $c_*$. Every matching of off-diagonal support on four occupation vertices has one common XOR difference, so these prior classes together with $v=11$ cover precisely the matching-support cases. They do not cover states joining multiple differences, and no general two-mode faithful interior conclusion follows.

## 146. A faithful commuting three-mode diagonal-reduction obstruction

**Proposition 146.1 (physical isospectral obstruction at positive cap).** For three commuting modes, $p=3$, all three exchange signs positive, and common root odds $t$, let $u_E,u_O$ be the uniform unit vectors in the two occupation-parity subspaces and $P=|u_E\rangle\langle u_E|+|u_O\rangle\langle u_O|$. The faithful parity-even state $\rho=(I+7P)/22$ has a strictly smaller original deficit than every diagonal state of the same spectrum, both at $t=1$ and at $t=101/100$. The exact best diagonal minus coherent deficits are respectively

$$
\frac{27}{176},\qquad \frac{1166951475}{8128788668}.
\tag{146.1}
$$

Proof. The projection $P$ has rank two, so the eigenvalues are $8/22$ twice and $1/22$ six times. For each physical commuting jump direct multiplication gives high-high squared weight $1/2$, total high-target weight $1$, total high-source weight $1$, and total edge weight $4$. For a diagonal placement of the two high roots at vertices $r,s$, the high-high weight in mode $j$ is $1$ precisely if $r\oplus s=e_j$, and high-target/source counts are their zero/one bit counts.

All placements have the same spectral entropy. Before division by $22$, the remaining energy plus original Gibbs-field score per mode for weights $(h,a,b)$ is exactly

$$
\begin{aligned}
F_t(h,a,b)&=hC_t(2,2)+(a-h)C_t(2,1)+(b-h)C_t(1,2)\\
&\quad +(4-a-b+h)C_t(1,1)+k_t(4+7b),\\
C_t(u,w)&=\frac9{4(1+t^3)}(tu-w)^2(tu+w),\qquad
k_t=\frac{9(t^2-1)}{4(t^2+t+1)}.
\end{aligned} \tag{146.2}
$$

Indeed $k_t=A_3(3\log t)(3\log t)$, with the continuous value zero at $t=1$, and the sign is positive because the deficit subtracts relative entropy. The coherent score is $3F_t(1/2,1,1)$. Enumerate the $\binom82=28$ high-vertex placements, using $h=\mathbf1_{r\oplus s=e_j}$, $a=\mathbf1_{r_j=0}+\mathbf1_{s_j=0}$ and $b=2-a$ per mode. This is the complete finite minimum, using rational arithmetic at the two stated odds. At $t=1$ adjacent pairs minimize: coherent total cross weight is $3$, diagonal minimum is $4$, and each cross cost is $27/8$, giving $27/176$. At $101/100$ the minimizing unordered vertex pairs, in ordinary binary numbering, are $\{3,7\},\{5,7\},\{6,7\}$; substitution in (146.2) gives the second fraction in (146.1). The exact 28-case enumeration is reproduced in the archived unchanged `three-mode-comparison.py` and independently by the matrix audit. $\square$

This disproves unrestricted isospectral diagonal minimization for the signed-spin three-mode parity class, at an actual strictly positive finite cap. It is not a negative Wu-deficit witness, and it uses commuting signs, not CAR. The state joins several occupation differences and lies outside Theorem 145.1. The later CAR theorem is consistent with this obstruction.

## 147. Three-CAR-mode complex spinor identity and exact tracial interpolation

**Theorem 147.1 (particle-hole transition identity and tracial parity optimum).** In three genuine CAR modes, all three exchange signs negative, let $\mathcal H_E,\mathcal H_O$ be the four-dimensional parity spaces. Put $g_{2j-1}=J_j+J_j^*$, $g_{2j}=i(J_j^*-J_j)$, and let $K$ be occupation conjugation. Then $C=g_1g_3g_5K$ is antiunitary, exchanges parity, satisfies $C^2=-I$, and commutes with each $g_a$. For unit complex $x\in\mathcal H_E$, $y\in\mathcal H_O$,

$$
\sum_{j=1}^3\bigl(|\langle y,J_jx\rangle|^2+|\langle y,J_j^*x\rangle|^2\bigr)
=1-|\langle y,Cx\rangle|^2.
\tag{147.1}
$$

At $\beta_j=\beta=0$, for every real $p>1$, every complex parity-commuting density has its deficit with any common entropy coefficient exactly a finite convex combination of diagonal deficits with the same two parity spectra. Its sharp energy-to-entropy coefficient is $1$, and

$$
\sum_jE_j(\rho)\ge D(\rho\Vert I/8),\qquad
\Delta(\rho)\ge\tfrac12D(\rho\Vert I/8).
\tag{147.2}
$$

Proof. The six Majoranas are Hermitian CAR involutions. The odd-indexed ones are real and even-indexed ones imaginary. Their real triple product commutes with the real ones and anticommutes with the imaginary ones; $K$ supplies the latter extra sign. Its square is $-I$. Thus $C$ has the stated properties and maps each occupation vertex to its bitwise complement up to sign. Anti-linearity in recovering $J_j$ also gives $CJ_jC^{-1}=J_j^*$.

Use inner products conjugate-linear in their first variable. The complex-bilinear form $b(u,v)=\langle Cu,v\rangle$ is skew because $C^2=-I$. Hermiticity and commutation give $b(x,g_ax)=b(g_ax,x)=-b(x,g_ax)$, so $g_ax$ is perpendicular to $Cx$. The CAR relations give $\operatorname{Re}\langle g_ax,g_bx\rangle=\delta_{ab}$ for unit $x$. These six real-orthonormal vectors form a real basis of the three-complex-dimensional hyperplane $(Cx)^\perp$. Real Parseval applied to $y$ and $iy$ yields $\sum_a|\langle y,g_ax\rangle|^2=2(1-|\langle y,Cx\rangle|^2)$. Expanding each Majorana pair proves (147.1), including genuinely complex spinors.

Choose parity eigenbases $x_i,y_k$ with eigenvalues $\lambda_i,\mu_k\ge0$, $i,k=1,\ldots,4$. The matrix $W_{ik}=|\langle y_k,Cx_i\rangle|^2$ is bistochastic. At zero cap, the directed cell $C_0$ is symmetric and independent of the mode. Equation (147.1), summing both jump orientations, therefore gives the exact physical formula

$$
\begin{aligned}
E(\rho)&=\sum_{i,k}C_0(\lambda_i^\theta,\mu_k^\theta)(1-W_{ik})\\
&=\frac{pp'}4\left[3-\sum_{i,k}H_{ik}+\sum_{i,k}H_{ik}W_{ik}\right],\\
H_{ik}&=\lambda_i^{1-\theta}\mu_k^\theta+\lambda_i^\theta\mu_k^{1-\theta}.
\end{aligned} \tag{147.3}
$$

To decompose $W$, its positive support has a perfect matching: for any set of rows the total row mass forces at least that many neighboring columns. Subtract the minimum positive entry on a matching, then renormalize the remaining equal row and column sums. At least one positive entry disappears at each nonterminal step. This finite procedure expresses $W$ as a convex combination of permutation matrices.

For a permutation $\pi$, put $\lambda_i$ at the four even vertices and $\mu_{\pi(i)}$ at their odd complements. In the three-cube an even and an odd vertex are adjacent exactly when not complementary. Thus this diagonal placement realizes $1-W$ for that permutation. Entropy relative to $I/8$ depends only on the spectrum. Equation (147.3) proves exact interpolation. In particular the fixed-parity-spectra minimum is

$$
\min E=\frac{pp'}4\left[3-\sum_{i,k}H_{ik}+\min_\pi\sum_iH_{i,\pi(i)}\right].
\tag{147.4}
$$

For decreasing $\lambda,\mu$, the minimum pairs opposite orders: each crossed difference of $H$ is a sum of two products of nonnegative power differences, so successive exchanges prove the rearrangement assertion, with zeros and ties allowed. Lemma 143.1 gives coefficient $1$. Diagonal products varying one site near uniform are parity-even and make it sharp. Original Wu equality is precisely uniform $\rho$, or scalar physical $X$. Gauge conjugation transports all identities. $\square$

## 148. Equal positive caps and the particle-hole average

**Proposition 148.1 (averaged and invariant positive-cap CAR slices).** In the same three-CAR model with common finite $\beta_j=b\ge0$, put $\rho^C=C\rho C^{-1}$ for any parity-even density. With $c(p,b)$ the common binary optimum (143.1),

$$
\frac{E(\rho)+E(\rho^C)}2\ge
c(p,b)\frac{D(\rho\Vert D)+D(\rho^C\Vert D)}2.
\tag{148.1}
$$

More precisely each averaged deficit, with any common real entropy coefficient, is exactly a convex combination of averaged diagonal/complement deficits with the same two parity spectra. If $\rho=\rho^C$, this is the stated lower bound for that individual physical state. Sharpness of $c(p,b)$ on this invariant slice is not asserted.

Proof. Antiunitary conjugation exchanges $J_j$ and $J_j^*$, preserves the spectrum and complements each occupation. It replaces the directed cell in the averaged energy by $[C_b(u,w)+C_b(w,u)]/2$. All modes have this same symmetric cost. The average occupation is $1/2$ at every site, so the averaged Gibbs field is constant and the averaged entropy is spectral plus a constant. Repeat (147.1) and the Birkhoff decomposition, now with the symmetrized cost. Every permutation is realized by a diagonal state and its complemented partner. Each diagonal state satisfies Lemma 143.1; averaging proves (148.1). If $\rho=\rho^C$, both spectra match and eigenbases can be chosen $y_i=Cx_i$, so $W=I$; complementary diagonal placements reproduce its individual deficit. This does not turn the average for a general state into an individual positive-cap bound. $\square$

## 149. Physical switching classes of three-mode parity algebras

**Theorem 149.1 (signed switching on the parity algebra).** For arbitrary finite caps and real exponent, toggling the signs across a site cut preserves the signed physical semigroup, reference and deficit on the full occupation-parity commuting algebra, up to a diagonal controlled-phase conjugation. In three sites the triangle product $\varepsilon_{12}\varepsilon_{13}\varepsilon_{23}$ completely determines this equivalence class. The four patterns with product $-1$ transport to CAR; the other four transport to commuting signs. Consequently the tracial theorem (147.2) applies to every product-$-1$ pattern, and Proposition 146.1 transports to every product-$+1$ pattern.

Proof. Let $P_{\rm occ}=\prod_jZ_j$. For $X$ commuting with $P_{\rm occ}$, replacing a jump by $P_{\rm occ}J_j$ leaves both mixed dissipator terms unchanged, since $P_{\rm occ}XP_{\rm occ}=X$. Its initial and final projections are also unchanged. Hence both orientations of that mode's dissipator agree on the parity algebra, including their unequal thermal coefficients. Toggle a set of jumps. A toggled and untoggled pair has its commutation sign reversed; two toggled jumps retain their mutual sign. This is exactly switching across the cut.

The new strings differ from a standard forward or backward gauge for the switched signs by symmetric $Z$ factors. Products of controlled phases $(-1)^{x_ix_j}$ implement those symmetric factors, by the same entry calculation as (80.3). This diagonal unitary commutes with $D$, preserves parity and transports the generator, weighted norms, energies and entropy. It also preserves diagonal competitors. For three sites choose switches to fix the two signs incident to site one; their triangle product fixes the remaining sign. The triangle product is unchanged by a cut switch, giving precisely the two claimed classes. All transported states and references use the same conjugation; this is not a sign change at a fixed untransported state. $\square$

## 150. Invariant-sector contraction time and exact local slope

**Theorem 150.1 (sharp tracial time and finite-cap infinitesimal time).** Let $\mathcal A_v$ be the algebra supported on differences $0,v$, $|v|\ge2$, for the actual signed finite system. For positive inputs define $T_{\mathcal A_v}(p,r)$ as the least $t\ge0$ for which $\|\Phi_tX\|_{r,D}\le\|X\|_{p,D}$ for every $X\ge0$ in this algebra, where

$$
\|X\|_{q,D}=\|D^{1/(2q)}XD^{1/(2q)}\|_q.
$$

For $1<p<r<\infty$, at arbitrary finite caps,

$$
T_{\mathcal A_v}(p,r)\le\int_p^r\frac{dq}{4(q-1)c_*(q)},\qquad
\lim_{r\downarrow p}\frac{T_{\mathcal A_v}(p,r)}{r-p}
=\frac1{4(p-1)c_*(p)}.
\tag{150.1}
$$

At zero caps its exact time is $\tfrac14\log((r-1)/(p-1))$. The same exact tracial time holds on the full three-mode parity algebra in each product-$-1$ sign class. These are statements for positive inputs; the finite-cap integral is an upper bound, not a claimed globally exact finite time. No finite-positive-cap full three-CAR parity slope is inferred from (148.1).

Proof. Anticommutators multiply entries by diagonal factors; a jump transfer shifts both indices by the same bit whenever nonzero. It preserves their XOR difference. Thus $\mathcal A_v$ is invariant under the generator and semigroup. It is a direct sum of pair matrix algebras, closed under functional calculus and diagonal sandwiching. The full parity algebra is likewise invariant because every jump changes both parities. Positivity is supplied by the source semigroup.

For strictly positive $Y=\Phi_tX$, a differentiable exponent $q=q(t)$, $M=D^{1/(2q)}YD^{1/(2q)}$, $B=\operatorname{Tr}M^q$, and $\sigma=M^q/B$, let $\mathcal H=BD(\sigma\Vert D)$ and $\mathcal E=B\sum_jE_{j,q}(\sigma)$. Direct differentiation gives

$$
\frac{d}{dt}\log\|Y\|_{q,D}
=\frac{\dot q\,\mathcal H-4(q-1)\mathcal E}{q^2B}.
\tag{150.2}
$$

Indeed cyclicity differentiates the matrix power to $q\operatorname{Tr}M^{q-1}\dot M$. For variation of $q$, the two $D^{1/(2q)}$ factors contribute $-\operatorname{Tr}(M^q\log D)/q$; differentiating the power and the factor $1/q$ in $\log B/q$ supplies the remaining spectral and mass terms. Hence $\partial_q\log\|Y\|_{q,D}=\mathcal H/(q^2B)$. For time variation $\dot Y=-LY$ and the energy prefactor $qq'/4=q^2/[4(q-1)]$ give the negative term in (150.2).

Theorem 145.1 gives $\mathcal E\ge c_*(q)\mathcal H$. Integrate with $\dot q=4(q-1)c_*(q)$. The binary ratios, including their removable Gibbs values, are jointly continuous in the exponent and binary mass: the scalar Taylor expansion in Lemma 143.1 is locally uniform in $q$. Compact minimization gives continuity of $c_*$. Thus the ODE and integral are valid. Add $\epsilon I$ to cover singular positive inputs and pass to the limit.

For necessity of the local slope, fix a faithful diagonal product with $\mathcal H>0$ and $\mathcal E/\mathcal H$ as close as desired to $c_*(p)$, provided by Lemma 143.1. Expand its log norm at $(p,0)$. Every admissible $t=O(r-p)$ satisfies

$$
(r-p)\mathcal H-4(p-1)t\mathcal E\le o(r-p).
$$

The upper bound is $O(r-p)$. Admissible times form a closed upper interval: at fixed exponent (150.2) and $\mathcal E\ge0$ prove same-norm contraction, and continuity proves closedness. Taking $r\downarrow p$, then the diagonal ratio to $c_*(p)$, proves the lower slope and (150.1).

At zero cap, Lemma 143.1 gives $c_*(q)=1$, so integration gives the asserted upper time. Necessity uses $I+\epsilon Z_j>0$: $\Phi_tZ_j=e^{-2t}Z_j$ and its tracial weighted norm expansion is $1+(q-1)\epsilon^2/2+o(\epsilon^2)$. Consequently $(r-1)e^{-4t}\le p-1$ is necessary. These diagonal inputs belong to every declared algebra. Theorem 147.1 supplies the identical coefficient at every exponent on the full CAR parity algebra, so the same argument proves its exact time; Theorem 149.1 transports it to all product-$-1$ patterns. Same-norm contraction handles $p=r$. $\square$

## 151. Exact four-point time and strict full-sector sign separation

**Proposition 151.1 (attainable commuting obstruction and sign-dependent time).** At zero caps in the three-mode commuting representative, the parity algebra contains an invariant abelian four-point algebra whose exact positive $2\to4$ contraction time is

$$
t_4=\frac14\log\frac{4\sqrt3+3}{3}>\frac14\log3.
\tag{151.1}
$$

Thus every product-$+1$ full parity sector has $2\to4$ time at least $t_4$, strictly above the exact product-$-1$ time. The exact time of the entire product-$+1$ parity sector is not determined here. At exponent $p=2$ its best energy-to-entropy coefficient is at most $1/\log3<1$, whereas the product-$-1$ coefficient is $1$.

Proof. Let $X_j$ be on-site Pauli $X$. The commuting semigroup damps $X_j$ by $e^{-t}$. The abelian algebra generated by $X_1X_2,X_1X_3$ lies in occupation parity and has four equiprobable characters. Its three nonconstant characters $X_1X_2,X_1X_3,X_2X_3$ are all damped by $s=e^{-2t}$.

A positive element has mean $\mu>0$ and centered part $h=xX_1X_2+yX_1X_3+zX_2X_3$, with real $x,y,z$. Set $B=x^2+y^2+z^2$. The four values of $h$ are $x+y+z,x-y-z,-x+y-z,-x-y+z$. Direct expansion and scalar power means give

$$
\mathbb Eh^3=6xyz\le\frac2{\sqrt3}B^{3/2},\qquad
\mathbb Eh^4=3B^2-2(x^4+y^4+z^4)\le\frac73B^2.
$$

Both bounds are attained by $x=y=z\ge0$. With $b=\sqrt B/\mu$, expansion yields

$$
\|\mu+sh\|_4^4-\|\mu+h\|_2^4
\le\mu^4b^2\left[6s^2-2+\frac8{\sqrt3}s^3b+\left(\frac73s^4-1\right)b^2\right].
\tag{151.2}
$$

If $s^2>1/3$, arbitrarily small $b>0$ gives a positive violating witness in the equal-coefficient direction. For $u=s^2\le1/3$, the bracket is a concave quadratic; its maximum for $b\ge0$ is

$$
6u-2+\frac{(16/3)u^3}{1-(7/3)u^2},\qquad
b_{\max}=\frac{4s^3}{\sqrt3(1-(7/3)s^4)}\le\frac35.
$$

The radius bound follows by monotonicity on $0\le u\le1/3$, with equality at $1/3$. The equal-coefficient witness has minimum value $\mu(1-b/\sqrt3)>0$ at this radius, so the maximum is physically attained among strictly positive inputs. Multiplying by the positive denominator gives

$$
\frac23(1-u)(13u^2+6u-3).
$$

It is nonpositive precisely for $u\le(4\sqrt3-3)/13$. This is equivalent to (151.1). It proves sufficiency for every positive four-point input and necessity with actual positive witnesses, including equality at the threshold. For a concrete strict witness already at the CAR time, take $\mu=1$, $x=y=z=\sqrt3/5$ and $s=1/\sqrt3$. The four input values are $1+3\sqrt3/5$ and $1-\sqrt3/5$ three times, all positive; the fourth powers of the output $4$-norm and input $2$-norm are $1216/625$ and $1156/625$, a strict gap $12/125$. The full sector contains this subalgebra, so its required time is at least $t_4$; Theorems 149.1 and 150.1 give the strict sign-class comparison.

For the coefficient comparison, let $P$ be the rank-two projection onto the joint positive character of $X_1X_2,X_1X_3$, equivalently the two uniform parity lines of §146, and set $\rho=(I+8P)/24$. At $p=2$, its high and low roots are $3,1$ before division by $\sqrt{24}$. Each mode has high-high weight $1/2$ and total high-low plus low-high weight $1$. At zero cap the directed cell is $(u-w)^2$, giving $E_2=3(3-1)^2/24=1/2$. Its eigenvalues $9/24$ twice and $1/24$ six times give $D(\rho\Vert I/8)=\tfrac12\log3$. Its ratio is $1/\log3$. The CAR value $1$ was proved in Theorem 147.1; switching transports both conclusions. $\square$

## 152. Occupation-parity provenance, independent audits and formalization dependencies

The complete author companions are preserved byte for byte in [proof.txt](../../wu-phase-complete-orbit-20261205/occupation-parity/proof.txt), [three-mode-car.txt](../../wu-phase-complete-orbit-20261205/occupation-parity/three-mode-car.txt), [time-transfer.txt](../../wu-phase-complete-orbit-20261205/occupation-parity/time-transfer.txt), and [three-mode-sign-switching.txt](../../wu-phase-complete-orbit-20261205/occupation-parity/three-mode-sign-switching.txt). These are provenance inputs; the numbered statements and proofs above supply the integrated readable formulation. The raw core companion's closing statement that the unrestricted three-mode CAR case remains separate predates its tracial supplement; the exact later scope is Theorem 147.1, not an unrestricted positive-cap theorem. No unsuccessful Oracle Gibbs-orbit query or separate conditional-ancillary draft is included.

The exact finite companions [three-mode-comparison.py](../../wu-phase-complete-orbit-20261205/occupation-parity/three-mode-comparison.py) and [three-mode-car-replay.py](../../wu-phase-complete-orbit-20261205/occupation-parity/three-mode-car-replay.py) run with Python 3 (the latter also needs SymPy). The former enumerates all 28 diagonal competitors at both rational odds. The latter verifies all eight sign gauges, parity-restricted dissipator switching, complex CAR amplitudes and the exact four-point moments and threshold polynomial. Their fresh final-layout outputs and hashes are in the [delivery evidence](../../wu-phase-complete-orbit-20261205/occupation-parity/acceptance.json). These finite checks support the displayed finite algebra; the real-exponent, compactness, Hölder, entropy and differentiation arguments are the proofs above, not an inference from numerical sampling.

The independent [core audit](../../wu-phase-complete-orbit-20261205/occupation-parity/core-audit.txt) approves the fixed-difference theorem and faithful commuting obstruction, independently derives the three-CAR tracial reduction and checks all 256 spinor tensor coefficients. The independent [time and switching audit](../../wu-phase-complete-orbit-20261205/occupation-parity/time-switching-audit.txt) supplies the terminal review of the actual generator, invariance, Gross derivative, switching, positive witnesses and exact time. Their terminal durable envelopes accompany the archive. Integration uses those terminal verdicts and corrects its own manuscript at source before ingestion. The archive records any bounded corrections without altering author companion bytes.

The repository comparison is bounded to the stated Theory pin and frozen main prior. Binary tensorization, Hölder, Birkhoff and tracial hypercontractivity are established methods, not external priority claims. The extension relative to those pinned Wu volumes is the fixed-difference global statement with sharp variational coefficient and the explicit three-mode complex particle-hole identity, its exact orbit interpolation and sign-sensitive time conclusions. The prior repeated-middle, rank-two/rank-three and exterior results intersect these classes without implying these quantifiers. The positive-cap CAR average is not a general CAR diagonal reduction. The commuting counterexample is not a Wu counterexample.

Actionable dependencies for the existing [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are: retain the frozen two-mode cubic orbit declarations; extend the directed real-power cell and binary removable-ratio analysis; formalize independent pair permutations and spectator Schatten Hölder with zero blocks; formalize finite complex spinors, antiunitary particle-hole conjugation, the six-Majorana Parseval identity and four-by-four bistochastic decomposition; certify the two rational 28-placement minima, eight signed switching gauges and four-point moment polynomial; then connect invariant algebras, sandwiched norm differentiation, diagonal sharp witnesses and the exact local rate. Formalize finite algebra and finite replay as lemmas feeding the continuum statements, with explicit dimensions, complex scalars, zero spectra, original coefficients and reference. Native atom IDs and this delivery revision identify the exact new targets. No new claim here has Lean/kernel acceptance or frozen membership; statuses remain outstanding until the main repository proves and freezes them. This delivery performs no main trureturing write and starts no Lean build.

## 追加锚（本行以下为增补区）

## 153. True cold marginals after the parity interpolation

This append follows [Theory #452](https://github.com/the-omega-institute/trureturing-source-theories/pull/452), accepted revision `99886e73f04d3a8632ef2b42f9ba67cc85b964a0`, without changing any earlier manuscript or atom bytes. The source problem remains [Jinsong Wu, arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The cubic marginal/conditional comparison is inherited from the proof of occupation-transfer Theorem 45.1; its all-real extension and the new displacement refinements are written explicitly below. Sections 154–159 concern every real $p>1$, arbitrary finite $\beta_w,\beta_c\ge0$, both two-site exchange signs, and arbitrary complex density matrices, including singular and repeated spectra. The letters $w,c$ name the two tensor factors; their temperatures need not be ordered in these general results. Sections 160–164 specialize to the physically colder named site $c$ at cube-root odds $(t_w,t_c)=(2,16)$.

Use the declared warm-first occupation gauge and ordinary tensor partial traces:

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_w=e\otimes I,\quad J_c=V\otimes e,\quad V\in\{I,Z\},\\
d_j=\operatorname{diag}(a_j,1-a_j),\quad a_j=(1+e^{\beta_j})^{-1},\quad D=d_w\otimes d_c,\\
\theta=1/p,\quad t_j=e^{\beta_j/p},\quad p'=p/(p-1),\quad
\gamma_j=\frac{pp'}{2(1+t_j^p)},\quad
\alpha=A_p(\max(\beta_w,\beta_c)),\\
\Delta(\rho)=E_w(\rho)+E_c(\rho)-\alpha D_{\rm rel}(\rho\Vert D),\quad
D_{\rm rel}(R\Vert S)=\operatorname{Tr}R(\log R-\log S).
\end{gathered}\tag{153.1}
$$

Here $V=Z$ is the CAR sign and $V=I$ the commuting sign. Zero eigenvalues have the continuous entropy convention. [All-real Lemma 3.2](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#3-coefficient-order-and-directed-real-power-energy) gives the original normalized energy, with the lowering target first:

$$
\begin{aligned}
E_j(R)={}&\gamma_j\operatorname{Tr}R(t_j^pJ_jJ_j^\ast+J_j^\ast J_j)\\
&-\gamma_j\left[t_j^{p-1}\operatorname{Tr}R^{1-\theta}J_jR^\theta J_j^\ast
+t_j\operatorname{Tr}R^\theta J_jR^{1-\theta}J_j^\ast\right].
\end{aligned}\tag{153.2}
$$

Write $E_j^{(1)}$ for this same one-qubit functional with jump $e$, and $\delta_j(R)=E_j^{(1)}(R)-\alpha D_{\rm rel}(R\Vert d_j)$ for normalized qubits. Wu's one-mode theorem, coefficient ordering in all-real Lemma 3.1 and strict equality in [all-real Lemma 11.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#11-sharp-exceptional-margin-and-repeated-middle-equalities) imply

$$
\delta_j(R)\ge[A_p(\beta_j)-\alpha]D_{\rm rel}(R\Vert d_j)\ge0,
\qquad \delta_j(R)=0\ \Longleftrightarrow\ R=d_j.
\tag{153.3}
$$

For a trace-one $\rho\ge0$, let $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$ be its joint eigenvalues. Put $\sigma=\operatorname{Tr}_w\rho$, $s=\lambda_{\min}(\sigma)$, $L=\lambda_3+\lambda_4$ and $z=s-L$. Choose any orthonormal eigenbasis $f_0,f_1$ of $\sigma$ with $f_0$ a low line, and define

$$
\begin{gathered}
Q=I\otimes|f_0\rangle\langle f_0|,\quad
P=Q\rho Q+(I-Q)\rho(I-Q),\\
P=\sum_{i=0}^1 m_i\tau_i\otimes|f_i\rangle\langle f_i|,
\qquad (m_0,m_1)=(s,1-s).
\end{gathered}\tag{153.4}
$$

A zero-mass conditional is omitted. Both actual physical marginals of $P$ equal those of $\rho$. At $s=1/2$ any such basis can be chosen. No cold occupation is identified with $s$ and no joint eigenframe is identified with a marginal eigenbasis. For a nonzero positive observable $X$, $G=D^{1/(2p)}$, $T_X=\operatorname{Tr}(GXG)^p$ and $\rho=(GXG)^p/T_X$ recover exactly the original homogeneous deficit $T_X\Delta(\rho)$ in (3.54); singular densities describe its continuous PSD extension.

## 154. Independent physical pinches and the entropy chain

**Theorem 154.1 (global true-marginal energy and deficit comparison).** Under (153.1)–(153.4), at every rank,

$$
\begin{gathered}
E_c(\rho)\ge E_c^{(1)}(\sigma),\qquad
E_w(\rho)\ge E_w(P)=\sum_i m_iE_w^{(1)}(\tau_i),\\
\Delta(\rho)\ge\delta_c(\sigma)+\sum_i m_i\delta_w(\tau_i)
-\alpha\,[S(P)-S(\rho)],\qquad S(R)=-\operatorname{Tr}R\log R.
\end{gathered}\tag{154.1}
$$

The first lower bound is attained at $d_w\otimes\sigma$ for every prescribed $\sigma$.

Proof. For $0<a<1$, Lieb's joint trace concavity makes $R\mapsto\operatorname{Tr}R^aJR^{1-a}J^\ast$ concave. Both mixed traces in (153.2) have negative coefficients and the remaining term is affine. Thus each energy is convex and homogeneous of degree one, continuously also on the PSD boundary.

Let $\mathcal P_w$ pinch in the physical warm occupation basis, that is, average conjugation by $Z\otimes I$. This conjugation commutes with $J_c=V\otimes e$, so it leaves the cold energy invariant. Convexity gives $E_c(\rho)\ge E_c(\mathcal P_w\rho)$. If the two warm blocks have masses $w_k$ and normalized cold states $S_k$, the sign $\pm e$ in each block cancels in both mixed traces. Hence

$$
E_c(\mathcal P_w\rho)=\sum_k w_kE_c^{(1)}(S_k)
\ge E_c^{(1)}\left(\sum_k w_kS_k\right)=E_c^{(1)}(\sigma).
\tag{154.2}
$$

This uses the unchanged true marginal, rather than an eigenvalue surrogate. At $d_w\otimes\sigma$, the identity $Vd_wV=d_w$ makes each warm affinity $\operatorname{Tr}d_w^aVd_w^{1-a}V$ equal one; equality follows directly in (153.2).

Separately, conjugation by $I\otimes(|f_0\rangle\langle f_0|-|f_1\rangle\langle f_1|)$ commutes with $J_w$. Convexity gives the warm comparison, and its block identity follows by homogeneity. This reflection need not preserve the cold energy, and no such assertion is used.

The Gibbs field $\operatorname{Tr}\rho\log D$ depends only on the two unchanged marginals. The direct-sum entropy formula for $P$ therefore gives the exact identity

$$
D_{\rm rel}(\rho\Vert D)=D_{\rm rel}(\sigma\Vert d_c)
+\sum_i m_iD_{\rm rel}(\tau_i\Vert d_w)+S(P)-S(\rho).
\tag{154.3}
$$

Also $S(P)-S(\rho)=D_{\rm rel}(\rho\Vert P)\ge0$. Indeed $\ker P\subseteq\ker\rho$: a vector in $\ker P$ has both projected components of zero $\rho$ quadratic form, hence both are annihilated by $\rho$. The block diagonal $\log P$ then has the same trace against $P$ and $\rho$ on its support. This proves the identity also at singularity. Subtract (154.3) from the two energy bounds to prove (154.1). $\square$

## 155. Exact arbitrary cold-eigenbasis block minimum

**Theorem 155.1 (strict classical-in-the-cold-basis inequality).** Every state $P$ of (153.4) obeys the exact decomposition

$$
\Delta(P)=\delta_c(\sigma)+\sum_i m_i\delta_w(\tau_i)+\mathcal G(P),
\qquad \mathcal G(P)=E_c(P)-E_c^{(1)}(\sigma)\ge0.
\tag{155.1}
$$

In this entire class, $\Delta(P)=0$ exactly at $P=D$. At each fixed actual cold marginal $\sigma$, its exact minimum is $\delta_c(\sigma)$, uniquely attained at $P=d_w\otimes\sigma$.

Proof. Put $\eta_{ij}=\langle f_i,ef_j\rangle$. For $a\in\{\theta,1-\theta\}$ the cold mixed trace is

$$
\operatorname{Tr}P^aJ_cP^{1-a}J_c^\ast
=\sum_{i,j}m_i^am_j^{1-a}|\eta_{ij}|^2
\operatorname{Tr}(\tau_i^aV\tau_j^{1-a}V).
\tag{155.2}
$$

The final factor is real, nonnegative and at most one by Schatten Hölder. The corresponding qubit mixed trace is precisely the same sum with that factor replaced by one. The affine cold trace agrees with the qubit trace because $V^2=I$. In particular, writing

$$
R_a=\sum_{i,j}m_i^am_j^{1-a}|\eta_{ij}|^2
\left[1-\operatorname{Tr}(\tau_i^aV\tau_j^{1-a}V)\right],
\qquad
\mathcal G(P)=\gamma_c(t_c^{p-1}R_{1-\theta}+t_cR_\theta)
\tag{155.3}
$$

makes every extra term explicit and nonnegative. For a term of nonzero weight, equality in its affinity holds exactly when $\tau_i=V\tau_jV$. To see this also for singular qubits, diagonalize the two density matrices. Scalar weighted Young bounds $x^ay^{1-a}$ by $ax+(1-a)y$, with equality exactly at $x=y$. The squared basis overlaps are doubly stochastic. Equality of the trace bound forces equal eigenvalues at every nonzero overlap, which is precisely equality of the two operators.

The warm identity and entropy chain from §154 at $\rho=P$ now prove (155.1). If its value is zero, (153.3) forces $\sigma=d_c$ and every positive-mass $\tau_i=d_w$, giving $P=D$, also at equal temperatures. At fixed $\sigma$, the same strict warm deficits force these conditionals whenever the lower value $\delta_c(\sigma)$ is attained. Conversely $Vd_wV=d_w$ makes all affinities one and gives that value. A zero-mass block contributes nothing and does not alter matrix uniqueness. $\square$

## 156. The actual Ky Fan equality face, including spectral ties

**Theorem 156.1 (sharp cold-marginal face).** One always has $s\ge L$. If $s=L$, then $[Q,\rho]=0$, so $\rho=P$ and the original Wu inequality holds, with equality exactly at $\rho=D$. This includes all ranks, repeated joint eigenvalues and arbitrary complex cold eigenbases, for both signs and every finite pair of temperatures in (153.1).

Proof. Ky Fan's rank-two minimum gives $\operatorname{Tr}Q\rho=s\ge\lambda_3+\lambda_4$. In a joint spectral eigenbasis $v_i$, let $b_i=\langle v_i,Qv_i\rangle\in[0,1]$. For any $\xi\in[\lambda_3,\lambda_2]$, $\sum_i b_i=2$ gives

$$
z=\sum_{i\le2}(\lambda_i-\xi)b_i
+\sum_{i>2}(\xi-\lambda_i)(1-b_i).
\tag{156.1}
$$

All summands are nonnegative. If $z=0$, every eigendirection strictly above $\xi$ has $b_i=0$, and every one strictly below $\xi$ has $b_i=1$. A projection annihilates a direction with diagonal entry zero and fixes one with diagonal entry one. Thus these eigenspaces reduce $Q$. The remaining eigenspace has constant eigenvalue $\xi$ and also reduces $Q$, since the other eigenspaces do. Hence $[Q,\rho]=0$ even when a tie crosses the middle cut. Apply Theorem 155.1. $\square$

## 157. Sharp transverse Frobenius displacement

**Theorem 157.1 (spectrum-dependent sharp coefficient).** With $d=\lambda_1-\lambda_4$,

$$
\|\rho-P\|_{\rm HS}^2\le2d(s-L).
\tag{157.1}
$$

For each strictly ordered spectrum, the coefficient $2d$ is attained asymptotically as $s-L\downarrow0$ by actual physical states with any prescribed cold eigenbasis.

Proof. In the joint eigenbasis,

$$
\|[\rho,Q]\|_{\rm HS}^2
=\sum_{i\ne j}(\lambda_i-\lambda_j)^2|Q_{ij}|^2,
\qquad \sum_{j\ne i}|Q_{ij}|^2=b_i(1-b_i).
$$

Since $|\lambda_i-\lambda_j|\le d$ and $|\lambda_i-\lambda_j|\le|\lambda_i-\xi|+|\lambda_j-\xi|$, the first sum is at most $2d\sum_i|\lambda_i-\xi|b_i(1-b_i)$. Above $\xi$ use $b_i(1-b_i)\le b_i$ and below it use $b_i(1-b_i)\le1-b_i$. Equation (156.1) gives (157.1), because relative to $Q$ the commutator and $\rho-P$ have the same two off-diagonal blocks up to sign and hence the same Hilbert–Schmidt norm.

For sharpness, start with bottom masses $\lambda_3,\lambda_4$ in the low cold block and top masses $\lambda_1,\lambda_2$ in the other. Put the $\lambda_1$ and $\lambda_4$ lines at opposite warm labels. Rotate just those lines with squared sine $u$. The off-diagonal coupling vanishes under the warm partial trace, and so, for $L+du\le1/2$, the actual least cold mass is $s=L+du$. Directly,

$$
z=du,\qquad \|\rho-P\|_{\rm HS}^2=2d^2u(1-u),
\qquad \frac{\|\rho-P\|_{\rm HS}^2}{z}=2d(1-u).
\tag{157.2}
$$

The construction is in the coordinates $|w\rangle\otimes f_i$ and therefore works in any chosen cold eigenbasis. The equal-spectrum case has $d=z=0$ and is immediate. $\square$

## 158. Sharp entropy slope and physical top-bottom attainment

**Theorem 158.1 (entropy cost of the true displacement).** Put $h(x)=-x\log x$, $h(0)=0$. If $\lambda_4>0$, then

$$
0\le S(P)-S(\rho)\le z\log(\lambda_1/\lambda_4).
\tag{158.1}
$$

At all ranks and $z>0$ one has the floor-free bound

$$
S(P)-S(\rho)\le z\,[1+\log(2\lambda_1/z)],
\tag{158.2}
$$

with value zero at $z=0$ by continuity. If

$$
0\le z\le\min(\lambda_3-\lambda_4,\lambda_1-\lambda_2),\qquad
L+z\le1/2,\qquad z\le\lambda_1-\lambda_4,
\tag{158.3}
$$

the exact maximum of $S(P)-S(\rho)$ over joint states with this spectrum and actual least cold mass $L+z$ is

$$
\Psi_\lambda(z)=h(\lambda_4+z)+h(\lambda_1-z)-h(\lambda_4)-h(\lambda_1).
\tag{158.4}
$$

In particular the slope in (158.1) is sharp at every strictly ordered faithful spectrum.

Proof. Let $l_1\ge l_2$ and $u_1\ge u_2$ be the eigenvalues of the low and high compressions, respectively. Cauchy interlacing gives

$$
l_1\ge\lambda_3,\quad l_2\ge\lambda_4,\quad
u_1\le\lambda_1,\quad u_2\le\lambda_2,\qquad
\sum_i(l_i-\lambda_{i+2})=\sum_i(\lambda_i-u_i)=z,
\tag{158.5}
$$

These are bounds for the two separately labeled blocks even if their eigenvalues interleave. Upper tangents to $h$ at the joint eigenvalues give

$$
\sum_i[h(l_i)-h(\lambda_{i+2})]\le(-1-\log\lambda_4)z,
\qquad
\sum_i[h(u_i)-h(\lambda_i)]\le(1+\log\lambda_1)z.
$$

Adding proves (158.1). For (158.2), write $l_i=\lambda_{i+2}+e_i$, $e_i\ge0$, $e_1+e_2=z$. The elementary subadditivity $h(x+y)\le h(x)+h(y)$ bounds the low increment by $h(e_1)+h(e_2)\le z\log(2/z)$. The high tangent estimate is unchanged, yielding the displayed $+1$ as well as the logarithm. If a high eigenvalue is zero its decrement is zero; positive high masses obey the same tangent bound. Thus the proof includes singularity.

Before the low entries meet, decreasing $h'$ makes it optimal to spend all low increment on $\lambda_4$. Before the high entries meet, the same derivative comparison makes it optimal to remove all high decrement from $\lambda_1$. More explicitly, for low increment $e$ on $\lambda_3$ the derivative of $h(\lambda_3+e)+h(\lambda_4+z-e)$ is nonpositive under (158.3), so its maximum is at $e=0$. For high decrement $v$ from $\lambda_2$, the derivative of $h(\lambda_1-z+v)+h(\lambda_2-v)$ is nonpositive, so its maximum is at $v=0$. This gives (158.4) as an upper bound using only (158.5).

It is physically attained by the top-bottom rotation in (157.2) with $u=z/(\lambda_1-\lambda_4)$. Its marginal is diagonal with masses $L+z,1-L-z$, while pinching gives exactly $\lambda_3,\lambda_4+z$ in the low block and $\lambda_1-z,\lambda_2$ in the high block. Continuity handles zero masses, and the zero-spread case has $z=0$. Differentiating (158.4) at zero when faithful gives $\log(\lambda_1/\lambda_4)$. After either pair meets, a concave allocation with the block sums and the interlacing constraints remains an upper bound, but (158.4) is asserted only before that water filling. $\square$

## 159. Necessary tests for nonpositive states

**Corollary 159.1 (coupled marginal and conditional test).** A faithful state with $\Delta(\rho)\le0$ must satisfy

$$
\delta_c(\sigma)+\sum_i m_i\delta_w(\tau_i)
\le\alpha z\log(\lambda_1/\lambda_4).
\tag{159.1}
$$

The right side can be replaced by $\alpha\Psi_\lambda(z)$ under (158.3), or by $\alpha z[1+\log(2\lambda_1/z)]$ at every rank. The conditional term can be retained exactly or bounded below by $[A_p(\beta_w)-\alpha]\sum_i m_iD_{\rm rel}(\tau_i\Vert d_w)$.

Proof. Combine (154.1), (153.3) and Theorem 158.1. All terms belong to the same actual state, actual cold marginal and its actual conditional warm blocks. $\square$

## 160. The exact cubic cold polynomial at the named colder site

For the rest of this append set $p=3$, $t_w=2$, $t_c=16$, so $\beta_w=\log8$, $\beta_c=\log4096$, and use the CAR sign $V=Z$ for the inherited residual problem. The scalar cold estimates themselves also hold for $V=I$. Put

$$
\gamma=\frac9{4\cdot4097},\quad \alpha=\frac{255}{1456\log2},\quad
g=\frac{765}{364},\quad a=\frac1{4097},\quad
q=\operatorname{Tr}\sigma|0\rangle\langle0|.
\tag{160.1}
$$

Thus $q$ is the empty occupation of the physically colder site, while $s$ is its least eigenvalue. They are different data.

**Lemma 160.1 (cold polynomial with arbitrary phase).** For $0\le s<1/2$, let $x=(s/(1-s))^{1/3}$ and $v=(q-s)/(1-2s)$. The physical range is $0\le v\le1$, and

$$
\begin{gathered}
\delta_c(\sigma)=A(x)+B(x)v+C(x)v^2,\\
e_0=\gamma\frac{(16x-1)^2(16x+1)}{1+x^3},\quad
A=e_0-\alpha\log(4097/4096)-gs+\alpha H_b(s),\\
B=2[g(s-a)-e_0],\quad
C=272\gamma\frac{(1-x)^2(1+x)}{1+x^3},\quad
H_b(s)=-s\log s-(1-s)\log(1-s).
\end{gathered}\tag{160.2}
$$

Proof. If $v$ is the squared physical-empty component of the high eigenline of $\sigma$, then $q=s+(1-2s)v$. The four squared jump entries in low-to-high eigenbasis order are $v(1-v),(1-v)^2,v^2,v(1-v)$, independently of the complex phase. Substitute roots $(x,1)/(1+x^3)^{1/3}$ in the target-first cubic cell (153.2). Its constant energy is $e_0$; collecting the other terms and the exact Gibbs field gives (160.2), using $\gamma\cdot3825=g(1-2a)$ and $\alpha\log4096=g$. This retains the true entropy and normalization. $\square$

## 161. A closed rational cold rectangle certificate

**Lemma 161.1 (strict cold rectangle floor).** Throughout the closed rectangle

$$
0\le x\le3/25,\qquad 1/25\le q\le11/200,
\tag{161.1}
$$

the polynomial (160.2) satisfies $\delta_c(\sigma)>1/5000$.

Proof. The byte-preserved [exact author replay](../../wu-phase-complete-orbit-20261205/ky-fan/author/transverse-strip-replay.py) is a terminating rational certificate for this assertion. Here are its enclosures and coverage rule. For rational $y\in[1,2]$, put $b=(y-1)/(y+1)$; then

$$
2\sum_{k=0}^{23}\frac{b^{2k+1}}{2k+1}\le\log y
\le2\sum_{k=0}^{23}\frac{b^{2k+1}}{2k+1}
+\frac{2b^{49}}{49(1-b^2)}.
\tag{161.2}
$$

This is the positive atanh series with its geometric tail. Reduce a positive rational argument exactly by powers of two to $[1,2]$; for an argument below one negate the reciprocal bounds. Denote these rational brackets by $\ell_-,\ell_+$. In particular $\alpha_-=255/(1456\ell_+(2))\le\alpha\le255/(1456\ell_-(2))=\alpha_+$ and $H_-(s)=-\sum_{m=s,1-s;,m>0}m\ell_+(m)\le H_b(s)$.

On a cell $[x_-,x_+]\times[q_-,q_+]$, let $n_\pm=1+x_\pm^3$, $s_\pm=x_\pm^3/n_\pm$, and

$$
\begin{gathered}
\varepsilon_- =\max(0,1-16x_+,16x_--1),\quad
\varepsilon_+=\max(|1-16x_-|,|1-16x_+|),\\
e_- =\gamma\varepsilon_-^2(1+16x_-)/n_+,\quad
e_+=\gamma\varepsilon_+^2(1+16x_+)/n_-,\\
A_-=e_--\alpha_+\ell_+(4097/4096)-gs_++\alpha_-H_-(s_-),\\
C_-=272\gamma(1-x_+)^2(1+x_-)/n_+,\\
v_-=(q_--s_+)/(1-2s_+),\quad v_+=(q_+-s_-)/(1-2s_-),\quad
B_-=2[g(s_--a)-e_+].
\end{gathered}\tag{161.3}
$$

Here $s\mapsto H_b(s)$ increases below $1/2$, and $v$ increases with $q$ and decreases with $s$ for these $q<1/2$. The replay checks $v_->0$. Every replacement therefore gives the lower bound

$$
\delta_c(\sigma)\ge A_-+\min(B_-v_-,B_-v_+)+C_-v_-^2.
\tag{161.4}
$$

Accept a cell only if this rational number is strictly greater than $1/5000$. Otherwise bisect at the midpoint in the coordinate with larger relative width, comparing $(x_+-x_-)/(3/25)$ and $(q_+-q_-)/(3/200)$, taking $x$ at a tie. Both closed children cover their parent. The fresh exact replay accepts all 719 leaves at maximum depth 15 and exits zero. Thus it checks the whole closed rectangle, including its boundary and $x=0$, using no floating-point acceptance test. The inequality (161.4), series remainder and finite exhaustive bisection prove the assertion. $\square$

## 162. Uniform cold occupation coercivity through Gibbs

**Theorem 162.1 (quadratic occupation floor).** For every actual qubit with $s\le9/1000$ and every physical $q$, including zero eigenvalues,

$$
\delta_c(\sigma)\ge\frac{(q-a)^2}{20},\qquad a=1/4097.
\tag{162.1}
$$

Proof. Put $\kappa=1/20$, $d_s=s-a$, $c_s=1-2s$. Subtracting $\kappa(q-a)^2=\kappa(d_s+c_sv)^2$ from (160.2) gives coefficients

$$
A'=A-\kappa d_s^2,\quad J=(g-\kappa c_s)d_s-e_0,\quad
C'=C-\kappa c_s^2,
\qquad A'+2Jv+C'v^2.
\tag{162.2}
$$

It suffices to prove $C'>0$ and $A'C'\ge J^2$, since completion of the square then proves the inequality even for every real $v$. The hypothesis implies $x<11/50$, checked by $9/1000<(11/50)^3/[1+(11/50)^3]$.

First handle the central chart $b_-=1/20\le x\le b_+=3/40$, containing $x_0=1/16$. The diagonal identity is $A=e_0-\alpha D_{\rm bin}(s\Vert a)$. Applying $\log y\le y-1$ to its two terms gives $D_{\rm bin}(s\Vert a)\le(s-a)^2/[a(1-a)]$. Also

$$
\frac{|s-a|}{|x-x_0|}=\frac{x^2+xx_0+x_0^2}{(1+x^3)(1+x_0^3)}\le M_s:=b_+^2+b_+x_0+x_0^2,
\qquad
\frac{e_0}{(x-x_0)^2}=\frac{256\gamma(1+16x)}{1+x^3}.
\tag{162.3}
$$

Set

$$
\begin{gathered}
E_-=256\gamma(1+16b_-)/(1+b_+^3),\quad E_+=256\gamma(1+16b_+),\quad
r_0=\max(x_0-b_-,b_+-x_0),\\
K_-=E_--[\alpha_+/(a(1-a))+\kappa]M_s^2,\quad
J_+=(g+\kappa)M_s+E_+r_0,\\
C_0=272\gamma(1-b_+)^2(1+b_-)/(1+b_+^3)-\kappa.
\end{gathered}\tag{162.4}
$$

Then $A'\ge K_-(x-x_0)^2$, $|J|\le J_+|x-x_0|$, and $C'\ge C_0$. With the rational $\alpha_+$ of (161.2), direct rational arithmetic, also executed in `verify_occupation_coercivity`, gives $K_->0$, $C_0>0$ and $K_-C_0>J_+^2$. At $x=x_0$, $d_s=e_0=A'=J=0$ exactly and the positive quadratic coefficient remains. This proves the central chart, including Gibbs itself, without an interval subdivision around a vanishing determinant.

On $[0,b_-]$ and $[b_+,11/50]$, use the one-dimensional enclosures $s_\pm,e_\pm,A_-,C_-$ in (161.3). Let $d_\pm=s_\pm-a$ and $f_\pm=g-\kappa(1-2s_\pm)$; let $M_-,M_+$ be the minimum and maximum of the four products $d_if_j$ with $i,j\in\{-,+\}$. Then

$$
\begin{gathered}
\widehat A=A_--\kappa\max(|d_-|,|d_+|)^2\le A',\quad
\widehat C=C_--\kappa\le C',\\
|J|\le\widehat J:=\max(|M_--e_+|,|M_+-e_-|).
\end{gathered}\tag{162.5}
$$

Accept an interval only when $\widehat C>0$ and $\widehat A\widehat C>\widehat J^2$, and otherwise bisect into both closed midpoint children. The same exact author replay terminates on all 43 complementary leaves at maximum depth eight. Its rational comparisons establish a positive determinant there. Together the three closed charts cover $[0,11/50]$, proving (162.1). $\square$

## 163. Newly positive physical interior strips in the residual box

**Theorem 163.1 (uniform and parabolic positive strips).** In the faithful CAR residual root box of [#451, §§136–140](#136-full-rank-physical-exterior-at-the-original-wu-odds), write the ordered roots and actual occupations as

$$
\begin{gathered}
(r_1,r_2,r_3,r_4)=(r,1,c,d),\quad T=1+r^3+c^3+d^3,\quad\lambda_i=r_i^3/T,\\
49/25<r<51/25,\quad7/100<c<1/5,\quad4/25<d/c<41/50,\\
1/10240<q<2724999/50000000,\quad z=s-L\ge0.
\end{gathered}\tag{163.1}
$$

Then the following strict normalized deficit bounds hold for arbitrary physical complex eigenframes:

$$
\begin{aligned}
q\ge1/25,\quad z\le1/15000&\quad\Longrightarrow\quad\Delta(\rho)>1/100000,\\
q\ge1/25,\quad z\le1/25000&\quad\Longrightarrow\quad\Delta(\rho)>1/25000.
\end{aligned}\tag{163.2}
$$

Also, throughout (163.1), if $q\ne a$ and

$$
z\le\frac{(q-a)^2}{100},
\tag{163.3}
$$

then $\Delta(\rho)>(q-a)^2/100>0$. In particular these statements include genuinely interior $s>L$ states, and use the physically colder site's named occupation $q$ rather than $s$.

Proof. The inherited actual spectral fractions in (140.2) give $L<3/2000$, $\lambda_1<179/200$ and $d>7/625$. Hence

$$
\alpha\log(\lambda_1/\lambda_4)
=\alpha\log((r/d)^3)<4,
\tag{163.4}
$$

as checked with (161.2) at the rational upper ratio $[(51/25)/(7/625)]^3$. For either uniform strip, $s=L+z<3/2000+1/15000<(3/25)^3/[1+(3/25)^3]$, and $q<11/200$. Lemma 161.1 applies. Theorem 154.1 permits discarding its nonnegative warm conditionals. Using (158.1) and (163.4) proves the narrower margin

$$
\Delta>1/5000-4/25000=1/25000.
$$

For the wider strip use (158.2). The function $z[1+\log(2b/z)]$ increases for $0<z<2b$, and the exact replay checks

$$
\alpha_+\frac1{15000}\left[1+\ell_+\left(2\frac{179}{200}\,15000\right)\right]
<\frac{19}{100000}.
\tag{163.5}
$$

Thus $\Delta>1/5000-19/100000=1/100000$. At $z=0$ the entropy cost is zero directly.

For the parabolic strip, the inherited occupation range $q<11/200$ gives $|q-a|<11/200$, hence $s<3/2000+(11/200)^2/100<9/1000$. Theorem 162.1 and (163.4) therefore give

$$
\Delta\ge\frac{(q-a)^2}{20}-\alpha z\log(\lambda_1/\lambda_4)
>\frac{(q-a)^2}{20}-4z\ge\frac{(q-a)^2}{100}
$$

when $z>0$. At $z=0$, (154.1) gives the stronger $\Delta\ge(q-a)^2/20>(q-a)^2/100$. This also shows the parabolic statement does not need to assume the nonpositive-state conditioning (140.1): its own hypotheses already imply the required actual marginal range.

The strips are physically nonempty away from the face. For example take roots $(2,1,1/8,3/40)$, normalize their cubes, put the top and bottom lines at opposite warm and cold coordinates, and perform the rotation of (157.2) with $z=1/30000$. Then conjugate the cold factor by $\left(\begin{smallmatrix}40&9\\-9&40\end{smallmatrix}\right)/41$. Its true marginal is this conjugation of $\operatorname{diag}(L+z,1-L-z)$ and its actual occupation is

$$
q=(L+z)+(1-2L-2z)\frac{81}{1681}
=\frac{175981396861}{3631918170000}.
$$

The independent literal-matrix checker verifies the strict root box, $s<1/2$, (158.3), the inherited occupation interval and $q\ge1/25$. Thus both uniform strips apply to an actual faithful state with $z>0$. The same family at sufficiently smaller positive $z$ also satisfies the parabolic criterion, since $q-a$ stays bounded away from zero. $\square$

## 164. Exact first variation and the limitation of direct pinch comparison

**Proposition 164.1 (faithful signed derivative obstruction).** The original CAR deficit need not satisfy $\Delta(\rho)\ge\Delta(P)-C(s-L)$ for a locally uniform finite $C$, even on a faithful physical neighborhood in (163.1). This is an obstruction to comparison with the state's own pinch, not a negative physical deficit.

Proof. For faithful cold blocks $A=s\tau_0$, $B=(1-s)\tau_1$ and an off-block direction $H=\left(\begin{smallmatrix}0&X\\X^\ast&0\end{smallmatrix}\right)$ with $\operatorname{Tr}X=0$, define

$$
T_a(X)=\sum_{i,j}f_a^{[1]}(\mu_i,\nu_j)\Pi_iX\Theta_j,\quad
f_a(t)=t^a,\quad
f_a^{[1]}(u,v)=\begin{cases}(u^a-v^a)/(u-v),&u\ne v,\\au^{a-1},&u=v,\end{cases}
\tag{164.1}
$$

where $\Pi_i,\Theta_j$ are the spectral projections of $A,B$. Differentiating both powers, with the two off-block orientations paired, gives

$$
\begin{aligned}
D\!\left[\operatorname{Tr}R^aJ_cR^{1-a}J_c^\ast\right]_{R=P}[H]
=2\operatorname{Re}\operatorname{Tr}\big[&T_a(X)^\ast(J_cP^{1-a}J_c^\ast)_{01}\\
&+T_{1-a}(X)^\ast(J_c^\ast P^aJ_c)_{01}\big].
\end{aligned}\tag{164.2}
$$

The affine energy derivative is zero when the cold partial trace vanishes. Both mixed traces in (153.2), with their original coefficients, must be retained.

For an exact fixture, use cold-low-first, warm-within-block coordinates, root list $(3/40,1/8,1,2)$, $T_0$ the sum of their cubes, and unnormalized $P_0$ the diagonal matrix of these cubes. Let $H_0$ have off-block $X=\operatorname{diag}(1,-1)$. Use the physical cold basis matrix

$$
F=\frac1{101}\begin{pmatrix}99&20\\-20&99\end{pmatrix}.
\tag{164.3}
$$

Permute back to warm-first order and conjugate the cold factor by $F$ to obtain the actual physical density from $(P_0+uH_0)/T_0$. For all sufficiently small real $u$ it is faithful. Both physical partial traces of $H_0$ vanish, so both actual marginals and Gibbs fields stay constant; its cold-eigenbasis pinch stays exactly $P_0/T_0$. Reflection in the cold split makes its warm energy even, while the entropy derivative at zero is zero by the off-block trace. Its four diagonal eigenvalues are simple, so their first derivatives vanish and $s-L=O(u^2)$.

The byte-preserved [rational signed derivative replay](../../wu-phase-complete-orbit-20261205/ky-fan/author/first-variation-replay.py) computes the exact nonzero $\Delta'(0)$ directly from the two mixed power derivatives. It also verifies normalization, the strict root ratios of (163.1), the inherited strict $q$ interval, and a positive $u^2$ coefficient for $s-L$. Its exact outputs are $\Delta'(0)=159557713920000/7583950664487623621$ and the $u^2$ coefficient $740556800/5923634769$. One sign of $u$ therefore lowers $\Delta$ linearly from its own pinch while $z$ is only quadratic. No fixed finite $C$ can give the proposed comparison. The energy/marginal comparison of §154 and entropy proof of §158 do not make that comparison and have no such derivative premise. No general statement about a first-order loss at Gibbs is inferred. $\square$

## 165. Ky Fan provenance, reviews and exact formalization scope

The byte-preserved author sources are [proof.txt](../../wu-phase-complete-orbit-20261205/ky-fan/author/proof.txt), using its §§1,2,4, and [entropy-transverse.txt](../../wu-phase-complete-orbit-20261205/ky-fan/author/entropy-transverse.txt), using its stronger marginal/entropy argument. The earlier Hessian route in author §3 remains archival context and is not a premise of this numbered append. The original [strip/coercivity replay](../../wu-phase-complete-orbit-20261205/ky-fan/author/transverse-strip-replay.py) and [first-variation replay](../../wu-phase-complete-orbit-20261205/ky-fan/author/first-variation-replay.py) are unchanged. Their final-layout outputs and exact input hashes are retained in the [acceptance manifest](../../wu-phase-complete-orbit-20261205/ky-fan/acceptance.json).

The [focused independent audit](../../wu-phase-complete-orbit-20261205/ky-fan/strip-review/audit.txt) approves the scoped author claims with no required mathematical repair. It reread the original normalization, checked the all-rank true-marginal proof, sharp physical attainment and strict domains, and executed both exact author scripts. Its [separate checker](../../wu-phase-complete-orbit-20261205/ky-fan/strip-review/independent-check.py) imports no author implementation: it derives the angular polynomial, transforms the derivative fixture into literal physical warm-first coordinates, verifies both fixed partial traces, and certifies coercivity on 2,048 fixed closed cells plus the analytic central chart. Its final-layout output matches its supplied terminal output exactly. The [reviewed-source hashes](../../wu-phase-complete-orbit-20261205/ky-fan/reviewed-source-hashes.json) match all four author files byte for byte against the complete successful reads captured during that review, without duplicating raw tool logs. The [terminal receipts](../../wu-phase-complete-orbit-20261205/ky-fan/review-terminals.json) and archived result bind the review to the exact source hashes. The supplementary Hessian estimate in author §3 was outside this focused certification.

The independent [face derivation and overlap audit](../../wu-phase-complete-orbit-20261205/ky-fan/face-review/audit.txt) and [earlier transverse approach](../../wu-phase-complete-orbit-20261205/ky-fan/prior-transverse/proof.txt) each completed with carrier exit zero and a `propose` result. They are independent prior approaches, not approvals of this final manuscript. The face derivation separately proves the cubic signed remainder, strictness, a quantitative mismatch penalty and the Ky Fan bridge, while identifying the §45.1 overlap. The transverse approach separately constructs smaller positive-width strips and a nonzero signed derivative; its additional thermal-Hessian discussion is not a premise of the numbered proofs here. Their exact proofs, scripts, results and source pins retain that attribution; review-only deductions are not promoted to numbered claims.

The [Pro method review](../../wu-phase-complete-orbit-20261205/ky-fan/pro-method-review.txt) reached terminal `stop` and `[DONE]` through the observed oracle Pro-pool route. It isolates a possible first-derivative obstacle to the proposed direct rotation/interference absorption; it does not execute or certify the new numerical strip, and its proposed continuation estimates are not used here. Proposition 164.1 supplies the separate verified nonzero derivative fixture. The complete raw stream stays in the author's durable directory; its hash and request/text hashes are preserved in the [compact method receipt](../../wu-phase-complete-orbit-20261205/ky-fan/pro-method-receipt.json). A [fresh unversioned arXiv abstract check](../../wu-phase-complete-orbit-20261205/ky-fan/arxiv-check.json) on 5 December 2026 still lists only v1; the mathematical source remains the original (3.54)–(3.55).

Wu retains credit for the original theorem, conjecture, normalization, coefficient and one-qubit theorem. The published inputs are all-real Lemmas 3.1,3.2,11.1, [global-marginal §39.1](WU_CUBIC_GLOBAL_MARGINAL_SECTORS.md) for Lieb-concavity pinching and [§45](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md) for prior marginal comparisons, #451's three-variable exterior box and actual faithful marginal conditioning, and #452's independent parity interpolation. Standard finite-dimensional spectral calculus, Schatten Hölder, Ky Fan, Cauchy interlacing and entropy concavity are used explicitly above. At cubic exponent the nonnegativity of the cold-classical class already follows from §45.1; this append gives its explicit signed remainder, fixed-marginal exact minimum and Ky Fan equality bridge, rather than claiming its first positivity proof. The all-real statements use the separately published all-real qubit equality input. The sharp displacement/entropy attainments and new coupled strips are repository-derived deductions; no exhaustive literature-priority claim is made. Author, independent review and editorial expansions have separate attribution in the archive.

The exact new formalization candidates for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are Theorems 154.1–158.1, Corollary 159.1, Lemmas 160.1–161.1, Theorems 162.1–163.1 and Proposition 164.1, with the literal jumps, physical marginals, all-real scope and explicit specializations stated here. Native ingestion preserves them as outstanding; it supplies no Lean/kernel proof, frozen membership or official all-density acceptance. The general faithful box, the full arbitrary-sign/multimode inequality (3.54) and Conjecture 3.14 remain open. At $q=a$ the parabolic strip does not assert strict positivity; the exact Gibbs state has deficit zero. GPU and Lean compilation are absent from this delivery.

## 追加锚（本行以下为增补区）

## 166. Fixed actual cold marginals and the scope of the two extremization problems

This append continues [the Ky Fan positivity-strip delivery #453](https://github.com/the-omega-institute/trureturing-source-theories/pull/453), following [#452](https://github.com/the-omega-institute/trureturing-source-theories/pull/452), and preserves every earlier byte. The precise preceding merge is recorded in the accompanying acceptance manifest. We use the actual cold-marginal decomposition (153.4), the support-aware entropy identity (154.3), and the original normalized thermal deficit (153.1)–(153.2). The entropy formula in §§167–168 concerns the specified two-warm-line faithful box. The trace, exterior-variance and phase-decision results in §§169–172 concern general finite complex warm spaces; they do not assert the same entropy formula in higher dimension.

For these general results let $\rho\ge0$, $\operatorname{Tr}\rho=1$, on $\mathbb C^m\otimes\mathbb C^2$, $m\ge2$. All traces are ordinary, unnormalized matrix traces. Fix the actual marginal $\sigma=\operatorname{Tr}_w\rho$ and a declared orthonormal eigenbasis $f_0,f_1$ with least eigenvalue $s\le1/2$ at $f_0$. At a tie choose either line. Write

$$
\begin{gathered}
Q=I_m\otimes|f_0\rangle\langle f_0|,\quad Q^\perp=I-Q,\quad
P=Q\rho Q+Q^\perp\rho Q^\perp,\quad X=Q\rho Q^\perp,\\
R=2Q-I,\quad \lambda_1\ge\cdots\ge\lambda_{2m}\ge0,\quad
L=\sum_{i=m+1}^{2m}\lambda_i,\quad z=s-L,\quad C=1-2L,\\
b=\|X\|_1=\tfrac12\|\rho-P\|_1,\qquad h(t)=-t\log t,\quad h(0)=0.
\end{gathered}\tag{166.1}
$$

The nonzero singular values of $\rho-P=\left(\begin{smallmatrix}0&X\\X^\ast&0\end{smallmatrix}\right)$ are those of $X$ twice, proving the identity for $b$, including kernels. Ky Fan gives $z\ge0$. The pinch has both original physical marginals. As in §154, $\operatorname{supp}\rho\subseteq\operatorname{supp}P$, and $S(P)-S(\rho)=D_{\rm rel}(\rho\Vert P)$ uses logarithms only on that support. The optimization fixes the entire joint spectrum and the full cold marginal matrix; different optimizing states can have different warm marginals. The exterior power below is a mathematical auxiliary space; the input state remains this physical bipartite density.

## 167. A coupled constraint on the two compression minima

**Lemma 167.1 (coupled compression minima).** Let a Hermitian operator on a four-dimensional complex Hilbert space have eigenvalues $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4$. For any orthogonal decomposition into two planes, let $l_1\ge l_2$ and $u_1\ge u_2$ be its two compression spectra. Then

$$
l_2+u_2\le\lambda_2+\lambda_3.
\tag{167.1}
$$

Proof. Choose a unit largest eigenvector $v_1$. Each plane intersects $v_1^\perp$ in dimension at least one. Choose unit vectors $q,r$ in these respective intersections; they are orthogonal. The compression minima give $l_2\le\langle q,\rho q\rangle$ and $u_2\le\langle r,\rho r\rangle$. In the three-dimensional space $v_1^\perp$, Ky Fan's maximum principle bounds the sum of these two Rayleigh quotients by $\lambda_2+\lambda_3$. The argument also covers repeated eigenvalues and needs no positivity. Equality requires both vectors to minimize their respective compressions and their span to maximize the rank-two trace in $v_1^\perp$; degeneracies allow the corresponding tied spectral subspaces. $\square$

## 168. Exact full-box pinching entropy, with physical attainment

**Theorem 168.1 (full faithful-box entropy envelope).** Take $m=2$, a prescribed strictly decreasing positive joint spectrum of sum one, and any prescribed actual cold marginal with least mass $s$. Assume

$$
\lambda_1>22/25,\quad 21/200<\lambda_2<59/500,\quad
L=\lambda_3+\lambda_4<3/2000,\quad L\le s\le9/1000.
\tag{168.1}
$$

These inequalities include the faithful residual box localized in #451. Put $k=\lambda_2+\lambda_3$ and define

$$
(x_*,y_*)=
\begin{cases}
(s-\lambda_3,\lambda_2),&s\le2\lambda_3,\\
(\max\{\lambda_3,sk\},\ k-\max\{\lambda_3,sk\}),&s>2\lambda_3.
\end{cases}
\tag{168.2}
$$

The exact largest entropy increase over states with that spectrum and that literal marginal is

$$
F_\lambda(s)=h(s-x_*)+h(x_*)+h(1-s-y_*)+h(y_*)
-\sum_{i=1}^4h(\lambda_i).
\tag{168.3}
$$

Every value is physically attained in the prescribed cold eigenbasis. The formula includes $s=L$, where it is zero, and is increasing as a function of $s$ on this interval.

Proof. Write $x=l_2$, $y=u_2$ for the smaller eigenvalues of the actual low and high compressions. Interlacing, their traces and Lemma 167.1 give

$$
\lambda_4\le x\le\min\{s/2,s-\lambda_3\},\qquad
y\le\min\{\lambda_2,k-x\}.
\tag{168.4}
$$

At a fixed positive trace $t$, $h(t-v)+h(v)$ increases with $v\le t/2$, since its derivative is $\log((t-v)/v)$. Here $\lambda_2<(1-s)/2$, by (168.1). We may therefore replace $y$ by its displayed upper bound when bounding the entropy above. If $s\le2\lambda_3$, every allowed $x$ is at most $s-\lambda_3\le\lambda_3$; hence that upper bound is $\lambda_2$, and the low entropy is maximized at $x=s-\lambda_3$.

If $s>2\lambda_3$, the part $x\le\lambda_3$ cannot improve on $x=\lambda_3$. On $\lambda_3\le x\le s/2$, set $y=k-x$. The derivative of the resulting entropy is

$$
\log\frac{s-x}{x}-\log\frac{1-s-y}{y}.
\tag{168.5}
$$

All denominators are positive and its sign is the sign of $sk-x$: cross multiplication subtracts $x$ from $sk$. Since $k<1/2$, the unconstrained maximum $sk$ is below $s/2$. This proves (168.2)–(168.3) as an upper bound. It uses a joint constraint on complementary compressions, rather than assuming that independent block entropy optima are jointly realizable.

Here is a physical realization. Choose warm basis $w_1,w_2$ and the given $f_0,f_1$. Initially assign $\lambda_1,\lambda_4$ to $w_1f_1,w_2f_0$, and $\lambda_2,\lambda_3$ to $w_2f_1,w_1f_0$, respectively. These are two orthogonal two-planes. Rotating a high/low pair with original masses $a>b$ by squared sine $t$ changes its low diagonal mass to $b+(a-b)t$ and its high mass to $a-(a-b)t$. Each cross entry has distinct warm labels, so its warm partial trace is zero. The state retains its exact joint spectrum and has marginal $s|f_0\rangle\langle f_0|+(1-s)|f_1\rangle\langle f_1|$ when the low masses sum to $s$.

In the first regime transfer $z=s-L$ only from $\lambda_1$ to $\lambda_4$. Its squared sine is $z/(\lambda_1-\lambda_4)$, and the compression spectra are $(\lambda_3,\lambda_4+z)$ and $(\lambda_1-z,\lambda_2)$. Their ordering follows from $s\le2\lambda_3$ and $\lambda_1-s>\lambda_2$.

In the second regime transfer $x_*-\lambda_3$ from $\lambda_2$ to $\lambda_3$ and $s-x_*-\lambda_4$ from $\lambda_1$ to $\lambda_4$. Both transfers are nonnegative: $x_*\ge\lambda_3$ and $s-x_*\ge s/2>\lambda_3$. They are at most $s\le9/1000$, whereas both original gaps exceed $9/1000$ by (168.1). Thus both rotation angles exist. The low masses are $s-x_*\ge x_*$; the high masses are $\lambda_1-s+x_*+\lambda_4$ and $\lambda_2+\lambda_3-x_*=y_*$, in that order since $\lambda_1-s>\lambda_2$. This proves exact attainment for every prescribed marginal, including its arbitrary complex eigenbasis.

Finally the derivative of the attained entropy is $\log((\lambda_1-z)/(\lambda_4+z))>0$ in the first regime, $\log((1-s-\lambda_2)/(s-\lambda_3))>0$ when $x_*=\lambda_3$, and $\log((1-s)/s)>0$ when $x_*=sk$. In the last case the entropy before subtracting $S(\rho)$ is $H_b(s)+H_b(k)$. The formulas agree at the regime boundaries. $\square$

## 169. Sharp trace maximum for every admitted actual marginal

**Theorem 169.1 (trace envelope and exact marginal feasibility).** For every $m\ge2$, every joint density spectrum, and every actual marginal in (166.1),

$$
b\le\sqrt{z(C-z)}=\sqrt{(s-L)(1-s-L)}.
\tag{169.1}
$$

For every prescribed qubit marginal of least mass $s\in[L,1/2]$, a physical state with that marginal and the prescribed joint spectrum attains equality. Consequently $s\ge L$ is the exact feasibility condition. Singular spectra and repeated masses are allowed.

Proof. An SVD extends the polar partial isometry of $X$ to a unitary identification $V:Q^\perp\mathcal H\to Q\mathcal H$, with $\operatorname{Re}\operatorname{Tr}(V^\ast X)=b$. For every real $\theta$, the following is a rank-$m$ orthogonal projection:

$$
Q_\theta=
\begin{pmatrix}
\cos^2\theta I&-\cos\theta\sin\theta V\\
-\cos\theta\sin\theta V^\ast&\sin^2\theta I
\end{pmatrix}.
\tag{169.2}
$$

It projects onto $x\mapsto(\cos\theta x,-\sin\theta V^\ast x)$. Ky Fan gives

$$
L\le\operatorname{Tr}(\rho Q_\theta)
=s\cos^2\theta+(1-s)\sin^2\theta-2b\cos\theta\sin\theta.
\tag{169.3}
$$

Thus the real matrix $\left(\begin{smallmatrix}z&-b\\-b&C-z\end{smallmatrix}\right)$ is positive semidefinite. Its determinant proves (169.1); no rank assumption on $X$ was used.

For attainment let $a_i=\lambda_i$, $d_i=\lambda_{m+i}$, $1\le i\le m$. If $L=1/2$, ordering and sum one force the uniform spectrum; $s=1/2$, $z=b=0$ and the assertion is immediate. Otherwise set $u=z/C\in[0,1/2]$. Choose a warm basis $w_i$ and any derangement $\pi$ of its $m$ labels. Put mass $a_i$ at $w_if_1$ and mass $d_i$ at $w_{\pi(i)}f_0$. Rotate all these mutually orthogonal pairs by the same squared sine $u$. The low mass becomes $L+u\sum_i(a_i-d_i)=L+uC=s$. All off-block warm matrix units have zero trace, so the actual marginal is exactly the specified $\sigma$. The cross singular values are

$$
(a_i-d_i)\sqrt{u(1-u)},\qquad
b=C\sqrt{u(1-u)}=\sqrt{z(C-z)}.
\tag{169.4}
$$

Zero gaps give zero singular values. The construction includes $s=1/2$ and a chosen tied marginal eigenbasis. Necessity of $s\ge L$ was already Ky Fan. $\square$

## 170. Sharp minimum from exterior-power Slater variance

**Theorem 170.1 (middle-gap minimum and equality).** Let $g=\lambda_m-\lambda_{m+1}>0$ and $0\le z\le g$, with $s=L+z\le1/2$. At the same prescribed joint spectrum and prescribed actual cold marginal,

$$
\min\|X\|_1=\min\|X\|_{\rm HS}=\sqrt{z(g-z)}.
\tag{170.1}
$$

The same physical state attains both minima. If $g=0$, the asserted interval is only $z=0$ and both minima are zero.

Proof. On the complex Hilbert exterior power $\bigwedge^m\mathcal H$, let $H=d\Gamma(\rho)$ be the additive lift: on a decomposable wedge it replaces each slot in turn by $\rho$ applied to that slot, and sums. This is the additive lift, not the multiplicative operator $\bigwedge^m\rho$. In the orthonormal wedge basis of joint eigenvectors its eigenvalues are the sums over $m$ distinct joint lines. The least sum is $L$. Every other $m$-set exchanges a bottom line for a top line and increases the sum by at least $g$; exchanging the two middle lines realizes $L+g$. The bottom spectral plane is unique when $g>0$, even if there are ties within either group. Functional calculus therefore gives

$$
(H-LI)^2\ge g(H-LI).
\tag{170.2}
$$

Choose an orthonormal basis $q_1,\ldots,q_m$ of $Q\mathcal H$ and its normalized determinant $\psi=q_1\wedge\cdots\wedge q_m$. In the expansion of $H\psi$, all off-diagonal replacements within $Q\mathcal H$ repeat an occupied basis vector and vanish; the diagonal replacements sum to $\operatorname{Tr}(Q\rho)\psi=s\psi$. Put $r_i=Q^\perp\rho q_i$. The remaining replacement wedges are orthogonal for distinct $i$: their sets of occupied $Q$ basis lines differ. Each has squared norm $\|r_i\|^2$, by the Gram determinant. Hence

$$
\langle\psi,H\psi\rangle=s,\qquad
\|(H-sI)\psi\|^2=\sum_i\|r_i\|^2=\|X\|_{\rm HS}^2.
\tag{170.3}
$$

Taking the expectation of (170.2) gives $\|X\|_{\rm HS}^2+z^2\ge gz$. Also $\|X\|_1\ge\|X\|_{\rm HS}$. Equality in the variance bound holds precisely when $\psi$ has spectral support only at $L$ and $L+g$ for $H$; equality of these two matrix norms holds precisely when $\operatorname{rank}X\le1$. These are necessary and sufficient equality conditions for the trace lower bound.

For physical attainment initially place all bottom joint masses in the low cold block and all top masses in the high block, with the middle top mass $\lambda_m$ at $w_1f_1$ and the middle bottom mass $\lambda_{m+1}$ at $w_2f_0$. Fill the other slots with the remaining joint lines. Rotate just this middle pair by squared sine $z/g$. Its cross warm matrix unit has zero trace. Thus the exact marginal has low mass $L+z$, the spectrum is unchanged, and $X$ has one singular value $g\sqrt{(z/g)(1-z/g)}$. This proves simultaneous attainment, including $z=0$ and $z=g$. At $g=0,z=0$, the bottom-block diagonal placement suffices. $\square$

For a concrete faithful equality point, put $T=36873$. In physical warm-first occupation order, the original Gibbs joint spectrum is $(32768,4096,8,1)/T$. The middle-pair state

$$
\rho_{\min}=\frac1T\begin{pmatrix}
1&0&0&0\\0&4095&\sqrt{4087}&0\\
0&\sqrt{4087}&9&0\\0&0&0&32768
\end{pmatrix},\qquad
\operatorname{Tr}_w\rho_{\min}=\frac1T\operatorname{diag}(10,36863)
\tag{170.4}
$$

has $L=9/T$, $g=4088/T$, $z=1/T$ and $b=\sqrt{4087}/T$. The middle block has trace $4104/T$ and determinant $32768/T^2$, so its eigenvalues are exactly $4096/T$ and $8/T$. At this same spectrum and actual marginal, the maximum is instead $\sqrt{36854}/T$. Conjugating both attaining states by the same physical cold unitary conjugates their common marginal and declared reflection together, preserving these norm values without equating its occupation with $s$.

## 171. Exact binary, cyclic and continuous phase decisions

**Theorem 171.1 (one physical phase family and its optimal measurements).** For the fixed state in (166.1), let $U_\phi=Q+e^{i\phi}Q^\perp$. Every phase state $U_\phi\rho U_\phi^\ast$ has the same joint spectrum and the same actual marginal $\sigma$. With equal priors on $\rho$ and $R\rho R$, the optimal success is $1/2+b$. For the $k\ge2$ equally spaced phases, the optimal success with one common POVM is

$$
p_{k,\rm opt}=\frac{1+2b}{k}.
\tag{171.1}
$$

For uniform continuous phase and loss $1-\cos(\widehat\phi-\phi)$, the optimal average loss is $1-b$. The state of Theorem 169.1 simultaneously attains the largest binary and every finite-cyclic success, and the least continuous loss, at the prescribed spectrum and marginal. Under Theorem 170.1 the middle-pair state attains the opposite endpoints.

Proof. The phases act on the actual cold eigenbasis, so commute with $\sigma$; partial trace proves the marginal assertion. The binary difference is $\rho-R\rho R=2(\rho-P)$, of trace norm $4b$. The Helstrom variational principle gives $1/2+\|\rho-R\rho R\|_1/4=1/2+b$. An optimal binary effect is the positive spectral projection of this difference, with any admissible completion on its kernel. The two-plane constructions make these the plus/minus lines of the nonzero cross entries.

For finite $k$, average any POVM over the cyclic group with simultaneous relabeling. This preserves success and yields effects $M_j=U_jM_0U_j^\ast$, where $U_j=U_{2\pi j/k}$. The twirl of the off-diagonal blocks is zero, including $k=2$. Completeness forces

$$
M_0=\frac1k\begin{pmatrix}I&B\\B^\ast&I\end{pmatrix},\qquad
\|B\|_{\rm op}\le1.
\tag{171.2}
$$

The norm condition is equivalent to positivity, for example by the Schur complement of $I$. The common success is

$$
\operatorname{Tr}(\rho M_0)=\frac{1+2\operatorname{Re}\operatorname{Tr}(B^\ast X)}k
\le\frac{1+2\|X\|_1}k.
\tag{171.3}
$$

Choose $B=V$ from the polar identification in §169 for equality. This is one normalized positive POVM for all labels of that experiment, including rank-deficient $X$. The exceptional case $k=1$ has success one and is excluded from (171.1).

For the circle, Haar averaging likewise yields a covariant POVM. Its scalar trace measure is invariant, with total mass $2m$, and thus equals $2m$ times normalized Haar measure. Positivity bounds every matrix entry by the diagonal trace measure, so the POVM is absolutely continuous. Conjugating its density by $U_\phi^\ast$ makes the resulting matrix function translation-invariant almost everywhere; hence it is a constant seed. Haar normalization sets its two diagonal blocks to $I$, and seed positivity is exactly $\|B\|_{\rm op}\le1$ for its cross block. At the reference phase the error density, up to the harmless sign of the error angle, is

$$
1+2\operatorname{Re}\big(e^{i\vartheta}\operatorname{Tr}(B^\ast X)\big).
\tag{171.4}
$$

Its average cosine is $\operatorname{Re}\operatorname{Tr}(B^\ast X)$, so the largest cosine is $b$, attained by $B=V$. This proves the loss formula. Substituting the attained maximum and minimum of $b$ gives all claimed endpoints; there is no restriction to real states or to a separate measurement for each label. $\square$

## 172. Exact operational inverses in the faithful box

**Corollary 172.1 (certified success and displacement).** If any uniform-prior binary measurement on the declared reflection experiment has success $1/2+b_0$, $b_0\ge0$, then, for $C>0$,

$$
z\ge B_C(b_0),\qquad B_d(t)=\frac{d-\sqrt{d^2-4t^2}}2.
\tag{172.1}
$$

If also $g>0$, $z<g/2$, and the *optimal* binary advantage is certified to be $b<g/2$, then

$$
B_C(b)\le z\le B_g(b).
\tag{172.2}
$$

Each bound is separately sharp, at the uniform-pair and middle-pair rotations respectively. A certified upper bound $b_+<g/2$ on the optimal advantage also gives $z\le B_g(b_+)$. A single suboptimal measurement success supplies no such upper bound. Optimal cyclic success yields $b=(kp_{k,\rm opt}-1)/2$, and optimal continuous loss yields $b=1-\ell_{\rm opt}$, so the same inverses apply.

Proof. Observed success cannot exceed the optimum, so $b_0\le b\le\sqrt{z(C-z)}$. The physical interval is $0\le z\le C/2$, on which this parabola increases, giving (172.1). Theorem 170.1 gives $z(g-z)\le b^2$; its increasing branch $z<g/2$ yields the upper inverse. The square roots are real under the stated certificates. Each physical attaining construction proves its claimed sharpness. Under (168.1), $g>207/2000$ and $z\le s\le9/1000<g/2$, so the required displacement branch already holds. The stronger necessary cutoff $z<3/400$ from #451 applies to its nonpositive candidates. The additional certificate $b<g/2$ is still required for the displayed upper inverse. If $C=0$ then $z=b=0$ directly. $\square$

## 173. Entropy maximizers and discrimination maximizers are incompatible

**Theorem 173.1 (strict small-displacement separation).** For $m=2$, any strictly decreasing joint spectrum and prescribed actual marginal satisfying

$$
0<z<\min\{\lambda_3-\lambda_4,\lambda_1-\lambda_2\},\qquad s=L+z\le1/2,
\tag{173.1}
$$

every maximizer of $S(P)-S(\rho)$ has

$$
b_{\rm ent}=\sqrt{z(\lambda_1-\lambda_4-z)}
<\sqrt{z(C-z)}=b_{\max}.
\tag{173.2}
$$

Thus no state simultaneously maximizes the entropy increase and any of the optimal binary/cyclic successes (or minimizes the continuous loss) at these data. The squared gap is

$$
b_{\max}^2-b_{\rm ent}^2=z(\lambda_2-\lambda_3)>0.
\tag{173.3}
$$

Proof. The small-displacement exact entropy theorem (158.4) applies. Strict monotonicity of the two entropy allocations before their entries meet forces the compression spectra $(\lambda_3,\lambda_4+z)$ and $(\lambda_1-z,\lambda_2)$. This conclusion uses the same interlacing argument as §158 and holds beyond the special numerical box.

The low plane intersects the span of the top three spectral vectors. Any unit vector there has Rayleigh quotient at least $\lambda_3$, while its low-compression Rayleigh quotient is at most $\lambda_3$. With strictly decreasing joint eigenvalues, equality in the first statement forces that vector to be the third eigenline. Thus $Q$ contains that joint eigenline. Similarly the high plane intersects the bottom three spectral vectors; its minimum quotient is $\lambda_2$, so it contains the second eigenline. The remaining two-dimensional space is the span of the first and fourth eigenlines, split into one line in each cold plane. Its low mass is $\lambda_4+z$, fixing the squared sine $z/(\lambda_1-\lambda_4)$. Hence $X$ has exactly one nonzero singular value as in (173.2).

The top-bottom rotation physically realizes this entropy maximum for every prescribed cold eigenbasis. Theorem 169.1 realizes the larger trace maximum at the same actual data. Subtraction uses $C=(\lambda_1-\lambda_4)+(\lambda_2-\lambda_3)$ and proves (173.3). Theorem 171.1 translates the gap into an exact finite-cyclic success gap $2(b_{\max}-b_{\rm ent})/k$ and continuous-loss gap $b_{\max}-b_{\rm ent}$. $\square$

## 174. Maximum entropy inside the trace-maximal family

**Theorem 174.1 (opposite pairing on the trace equality slice).** For $m=2$, a strictly decreasing joint density spectrum, and any prescribed actual marginal with $0<z\le1/2-L$, set $u=z/C$. Among the states attaining the trace maximum of Theorem 169.1, the exact largest entropy increase is

$$
\begin{aligned}
G_\lambda(u)={}&h((1-u)\lambda_3+u\lambda_2)
+h((1-u)\lambda_4+u\lambda_1)\\
&+h((1-u)\lambda_1+u\lambda_4)
+h((1-u)\lambda_2+u\lambda_3)
-\sum_i h(\lambda_i).
\end{aligned}\tag{174.1}
$$

Oppositely pairing $(\lambda_1,\lambda_4)$ and $(\lambda_2,\lambda_3)$ and using equal angles realizes it with the exact prescribed physical marginal. At $z=0$ the continuous extension is zero.

Proof. At trace equality the positive matrix in §169 has determinant zero. Choose $\cos\theta=\sqrt{1-u}$, $\sin\theta=\sqrt u$. Its null direction makes $\operatorname{Tr}(\rho Q_\theta)=L$. The strict middle gap $\lambda_2>\lambda_3$ makes $Q_\theta$ exactly the bottom joint spectral projection, by Ky Fan equality. Indeed in a joint eigenbasis, any weight moved across that gap strictly raises its trace. Thus $\rho$ is block diagonal with respect to the graph plane $Q_\theta$ and its orthogonal graph complement.

Use the common identification $V$ to identify the two original cold planes. Rotating the graph coordinates back gives two Hermitian operators $A,B$ on a common two-dimensional space, with spectra $(\lambda_1,\lambda_2)$ and $(\lambda_3,\lambda_4)$, such that the actual cold compressions, up to unitary identifications, are

$$
(1-u)B+uA,\qquad uB+(1-u)A.
\tag{174.2}
$$

This characterizes the compressions of every trace maximizer, even if its particular polar extension is not unique. In the original physical warm coordinates its cross block is $\sqrt{u(1-u)}(A-B)V$, so the fixed actual marginal additionally requires $\operatorname{Tr}((A-B)V)=0$. This is a genuine constraint on the physical equality family. For an upper bound we may allow every relative eigenbasis of $A,B$, without assuming all of them preserve a physical marginal; the opposite-pair construction below satisfies that trace constraint.

Write $A=a_0I+\mathbf a\cdot\boldsymbol\sigma$ and $B=b_0I+\mathbf d\cdot\boldsymbol\sigma$ in Pauli coordinates, with fixed lengths $|\mathbf a|=(\lambda_1-\lambda_2)/2$ and $|\mathbf d|=(\lambda_3-\lambda_4)/2$. The squared lengths of the traceless parts in (174.2) both have mixed term $2u(1-u)\mathbf a\cdot\mathbf d$; their other terms are fixed. At fixed trace $t$, the entropy of eigenvalues $t/2\pm r$ decreases with $r\ge0$, as its derivative is $\log((t/2-r)/(t/2+r))\le0$. Thus both compression entropies are simultaneously maximized by antiparallel Bloch vectors, where $\mathbf a\cdot\mathbf d=-|\mathbf a||\mathbf d|$. Their unordered eigenvalues are exactly the four arguments of $h$ in (174.1).

For physical attainment choose the opposite pair placement from §168, and rotate both pairs with squared sine $u$. As in §169 all cross entries have zero warm trace and the least cold mass is $L+uC=s$. Its trace norm is $C\sqrt{u(1-u)}$, and its compression eigenvalues give (174.1). This matches the upper bound taken over the larger relative-eigenbasis class. $\square$

## 175. The exact thermal use and the remaining sign problem

**Corollary 175.1 (exact-envelope substitution in the inherited Wu bound).** In the faithful cubic $(t_w,t_c)=(2,16)$ residual box, keep the literal jumps, normalization, conditionals $\tau_i$ and deficits of §§153–154. Then

$$
\Delta(\rho)\ge\delta_c(\sigma)+s\delta_w(\tau_0)+(1-s)\delta_w(\tau_1)
-\alpha F_\lambda(s).
\tag{175.1}
$$

In particular, a nonpositive deficit requires the sum of these three true-marginal/conditional deficits to be at most $\alpha F_\lambda(s)$; a strictly larger sum certifies a positive deficit. The exact trace and phase envelopes refer to these same actual spectral and marginal constraints, but optimizing them does not optimize the signed thermal deficit.

Proof. Substitute the exact entropy upper bound (168.3) into the already proved comparison (154.1), with $\alpha>0$. The entropy identity (154.3) and its support justification apply to this same $P$; the warm conditionals have not been replaced by joint eigenvalue surrogates. If a certified optimal-success upper bound gives $z\le\bar z$ by Corollary 172.1 and $L+\bar z\le9/1000$, monotonicity in Theorem 168.1 also permits the safe upper replacement $F_\lambda(s)\le F_\lambda(L+\bar z)$. This is a sufficient test using the retained actual conditional deficits. The opposite inverse from one observed suboptimal success gives a lower displacement bound and cannot justify that upper replacement. $\square$

The scalar entropy cost has now been optimized throughout this box; no proof that the right side of (175.1) is nonnegative throughout the box is supplied. Its three positive terms and its entropy cost remain coupled through the physical state. The full faithful-box sign, Wu's general (3.54), and Conjecture 3.14 remain open. No change of physical cold site, CAR convention, or actual marginal is implicit in the operational tests.

## 176. Sources, review scope and exact outstanding targets

The author bytes are preserved separately as [exact-entropy-envelope.txt](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/author/exact-entropy-envelope.txt), [trace-distance-transfer.txt](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/author/trace-distance-transfer.txt), and [trace-distance-minimum.txt](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/author/trace-distance-minimum.txt). The numbered manuscript supplies the explicit arguments, equality qualifications, physical attainment and operational normalization. Prior published inputs are cited by immutable public paths and hashes in the acceptance manifest, rather than copied again. In particular, the cold-marginal decomposition and entropy support argument belong to §§153–155, and the small-displacement entropy result belongs to §158.

The independent [envelope/trace audit](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/envelope-review/audit.txt) and [exterior-variance audit](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/variance-review/audit.txt) both reached terminal `COMPLETE`, carrier exit zero and `approve`. Their original terminal status/result bytes are retained beside the audits and bound to the supplied source hashes. The first audit checks the full-box entropy value, actual-marginal attainment, trace equality slice and all phase normalizations. Its required physical clarification, $\operatorname{Tr}((A-B)V)=0$, is explicitly retained in §174. Its additional whole-box incompatibility result stays attributed to that review; the numbered separation theorem here is the requested small-$z$ statement. The second audit checks the additive exterior operator, normalized Slater variance, exact physical minimum, singular/tied endpoints and the branch-aware inverse. Neither audit certifies a signed full-box Wu minimum. The [resolution record](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/review-resolution.json) identifies these qualifications precisely.

The [Pro response](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/pro-envelope-review.txt) terminates with `stop` and `[DONE]` through the observed oracle Pro-pool route. Its submitted scope is the two-warm-line entropy/trace maximum, small-$z$ separation and finite cyclic POVM; the exterior minimum, general-$m$ theorem, continuous phase and trace-slice entropy were outside that request. Although it approves the submitted arguments, its equations (5)–(6) drop $L$ in a subsequent rewrite: the correct trace square is $z(1-2L-z)$ and the correct squared separation is $z(\lambda_2-\lambda_3)$, as in the unchanged author text and independent audit. Its derived equations (8),(10) require the same correction. The [compact Pro receipt](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/pro-receipt.json) retains request/stream/response hashes and scope; the response itself is preserved unedited. It is not an unrestricted certification of this append.

Fresh exact replays include the first audit's rational logarithm enclosures on nine spectra and 225 physical slices (216 positive-displacement separations), the second audit's exact original-Gibbs-spectrum matrices, common complex marginal, binary effects and inverse branch counterexample, and a separate [general-space checker](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/general-space-replay.py). The latter checks 18 exact complex fixtures for $m=2,3,4$, including singular and tied spectra, by determinant coefficients in the joint eigenbasis, literal partial traces and positive polar seeds. These general-space fixtures test the norm/variance/phase statements, not an extension of (168.3) beyond $m=2$. Finite replays support the displayed continuum proofs. Their final-layout results and exact source hashes are bound in the [acceptance manifest](../../wu-phase-complete-orbit-20261205/ky-fan-transfer/acceptance.json).

Wu retains attribution for the original thermal problem, coefficient and one-mode inputs. Ky Fan's variational principles, Cauchy interlacing, the Helstrom decision formula, covariant phase twirling, SVD, Pauli coordinates and the Slater-determinant variance method are classical tools. The scalar residual inequality behind (170.2) is also the classical Kato–Temple variance principle; see [Cape–Tang–Priebe, Lemma 2.2 and Theorem 2.3](https://arxiv.org/html/1603.06100), identified in the exterior audit. The coupled compression argument and the explicit constrained formulas here are repository-derived deductions, without a claim of novelty against the entire literature. Independent reviews and the Pro response are checks with their declared scope, not original sources for Wu's theorem or replacements for the displayed proofs.

Direct source inspection found `Matrix.IsHermitian.eigenvalues₀_antitone`, `Matrix.IsHermitian.eigenvectorBasis`, `Matrix.IsHermitian.spectral_theorem` and `Matrix.IsHermitian.trace_eq_sum_eigenvalues` in `Mathlib.Analysis.Matrix.Spectrum`, with Hermitian/matrix-linear-map bridges in `Mathlib.Analysis.Matrix.Hermitian`. Exterior-power construction and basis inputs include `exteriorPower.ιMulti`, `exteriorPower.map`, `Module.Basis.exteriorPower` and `exteriorPower.basis_apply`. The Gram-determinant lemmas `exteriorPower.inner_ιMulti_ιMulti`, `exteriorPower.inner_ιMulti_self` and `OrthonormalBasis.exteriorPower` in `Mathlib.Analysis.InnerProductSpace.ExteriorPower` currently have real scalar hypotheses; that file explicitly lists extension to `RCLike` as future work. They do not directly certify the complex auxiliary Hilbert space in §170. For singular values, `LinearMap.singularValues`, `LinearMap.singularValues_nonneg` and `LinearMap.support_singularValues` are available in `Mathlib.Analysis.InnerProductSpace.SingularValues`. The repository extends those foundations with `D5.S3.Quantum.Information.PartialTraceMutualInformation.partialTraceLeft`, `partialTraceRight`, `trace_partialTraceLeft`, `partialTraceLeft_kronecker` and `partialTraceLeft_posSemidef`; here `partialTraceLeft` traces out the warm factor. Its `D5.S3.Quantum.Foundation.FiniteTraceDistance.exists_svd_sqrt_eigenvalues` and `traceNorm_eq_max_re_tr_U` provide the square complex SVD and unitary trace duality used by §169. These last two modules are repository suppliers, rather than Mathlib declarations. Their exact inspected hashes and the remaining interfaces are recorded with Requests #1256.

The outstanding formalization targets for [Requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) are Lemma 167.1, Theorems 168.1–171.1, Corollary 172.1, Theorems 173.1–174.1 and Corollary 175.1, including their literal hypotheses, attained extrema, and actual-marginal constraints. In particular the additive complex exterior lift, its Slater variance and equality condition require a proof; a multiplicative exterior map or real-only norm theorem does not cover that target. Native ingestion records these claims as outstanding. No Lean compilation, kernel acceptance, frozen membership or general thermal sign resolution is claimed.

## 追加锚（本行以下为增补区）

## 177. Correction of the Pro-response qualification

The qualification in §176 and the accompanying archived Pro/resolution receipts incorrectly includes response equation (8) among the formulas needing a dropped-$L$ correction. Response (8) already states the correct maximum success, $(1+2\sqrt{(s-L)(1-s-L)})/k$. The incorrect rewrites are response (5), (6) and (10): their correct trace square and squared separation are $z(1-2L-z)$ and $z(\lambda_2-\lambda_3)$, respectively. This corrects the editorial attribution, while preserving the original response and all earlier manuscript bytes.

There is a separate intermediate seed-scaling slip in the same response. If $B$ denotes the actual off-diagonal block of $M_0=\left(\begin{smallmatrix}I/k&B\\B^\ast&I/k\end{smallmatrix}\right)$, with $\|B\|_{\rm op}\le1/k$, then $\operatorname{Tr}(\rho M_0)=1/k+2\operatorname{Re}\operatorname{Tr}(B^\ast X)$. The response inserts an extra $1/k$ in this cross term. Equivalently, with an unscaled contraction $K$ and $M_0=k^{-1}\left(\begin{smallmatrix}I&K\\K^\ast&I\end{smallmatrix}\right)$, the cross term is $(2/k)\operatorname{Re}\operatorname{Tr}(K^\ast X)$. Equations (171.2)–(171.3) already use this latter convention correctly, and the response's final cyclic value (7) is also correct.

These two editorial corrections change none of Lemma 167.1, Theorems 168.1–171.1, Corollary 172.1, Theorems 173.1–174.1 or Corollary 175.1, their physical attaining states, source-author bytes or formalization targets. The two independent terminal approvals concern their declared source inputs; neither was a certification of every subsequent expression in the Pro response.

## 追加锚（本行以下为增补区）

## 178. Cold POVMs in the actual all-real Wu problem

This batch follows complete [Theory #455](https://github.com/the-omega-institute/trureturing-source-theories/pull/455), baseline `e8b6a13f30565ab3808f57664a5ca8c1f51775ab`, and appends without changing earlier bytes, claims or numbering. It extends the actual cold-eigenbasis cut of occupation-transfer §§45.1 and 46.1 and this volume §154 to cold measurements. Those earlier cubic contributions retain priority for the actual cold marginal, signed partial-trace comparison, conditional entropy chain and retained energy gains. The new optimization does not invalidate their stronger bounds.

**Convention 178.1 (physical field and separate symbols).** Fix a real $p>1$ and finite $0\le\beta_w\le\beta_c$. Put $p'=p/(p-1)$, $a=1/p$, $t_j=e^{\beta_j/p}$, $\gamma_j=pp'/[2(1+t_j^p)]$, $d_j=\operatorname{diag}(1,e^{\beta_j})/(1+e^{\beta_j})$ and $D=d_w\otimes d_c$. Use ordinary traces, natural logarithms, warm-first order $00,01,10,11$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, and literal jumps $J_w=e\otimes I$, $J_c=V\otimes e$, $V=Z$ for CAR and $V=I$ for the commuting case. Define

$$
\begin{gathered}
A_p(v)=\frac{pp'\sinh(v/(2p))\sinh(v/(2p'))}{v\sinh(v/2)}\ (v>0),\quad A_p(0)=\tfrac12,\\
\alpha=A_p(\beta_c),\quad A_w=A_p(\beta_w),\quad \vartheta=1-\alpha/A_w\in[0,1),\\
E_j(Y)=\gamma_j\left\{\operatorname{Tr}Y(t_j^pJ_jJ_j^\ast+J_j^\ast J_j)
-t_j^{p-1}\operatorname{Tr}(Y^{1-a}J_jY^aJ_j^\ast)
-t_j\operatorname{Tr}(Y^aJ_jY^{1-a}J_j^\ast)\right\}. \tag{178.1}
\end{gathered}
$$

Here $Y\ge0$; positive powers use continuous functional calculus at zero. For a density $\rho$, put $\sigma=\operatorname{Tr}_W\rho$, $\tau=\operatorname{Tr}_C\rho$, $\Delta=E_w(\rho)+E_c(\rho)-\alpha D_{\rm rel}(\rho\Vert D)$ and $\delta_c(\sigma)=E_c^{(1)}(\sigma)-\alpha D_{\rm rel}(\sigma\Vert d_c)$. The superscript $(1)$ means the same functional on one qubit with jump $e$. All-real Lemmas 3.1–3.2 and Wu v1 Theorem 3.1 give $E_j^{(1)}(R)\ge A_p(\beta_j)D_{\rm rel}(R\Vert d_j)$ and $\delta_c\ge0$. The letter $a$ here replaces §153's $\theta=1/p$; $\vartheta$ is the coefficient called $\theta$ in §§45–46 and 101. No parameter is silently identified with another.

For a nonzero positive observable $H$, put $G=D^{1/(2p)}$, $T=\operatorname{Tr}(GHG)^p$ and $\rho=(GHG)^p/T$. The original (3.54) homogeneous deficit is exactly $T\Delta$; every density is obtained by $H=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)}$. The zero observable has zero deficit. This is the normalization of §101 and all-real §2, including the mass and true Gibbs terms. Wu's two-site backward-string jumps $e\otimes Z,I\otimes e$ are transported to the declared forward-string jumps by $F=\operatorname{diag}(1,1,1,-1)$, as in Theorem 80.2. Since $F$ commutes with $D$, simultaneous conjugation of state and generator preserves the complete energy and Gibbs/mass entropy. All partial traces here are computed in the declared gauge; they are not claimed invariant under that nonlocal change of representation.

## 179. Spectator channels and the signed cold comparison

**Lemma 179.1 (power identities).** With a fixed active warm qubit and any finite spectator space, the energy (178.1) is convex, homogeneous of degree one and invariant under spectator unitaries and spectator isometries. For every spectator density $\omega$,

$$
E_w(Y\otimes\omega)=E_w(Y). \tag{179.1}
$$

Proof. Lieb joint concavity makes each mixed trace concave in $Y$, with the displayed negative coefficients; the other term is linear. Homogeneity follows because the two exponents add to one. Under an isometry $U$ on the spectator, $(UYU^\ast)^r=UY^rU^\ast$ for $r>0$, zero on the orthogonal complement; the jump and its adjoint intertwine, so every trace is preserved. Finally $(Y\otimes\omega)^r=Y^r\otimes\omega^r$, the active jump is $J\otimes I$, and $\operatorname{Tr}(\omega^a\omega^{1-a})=\operatorname{Tr}\omega=1$. The linear trace factors in the same way. Thus (179.1) is equality, including singular $\omega$, directly from the actual power formula. $\square$

**Theorem 179.2 (arbitrary spectator CPTP contraction).** For every finite-dimensional cold CPTP map $\Phi:C\to C'$ and density $\rho$,

$$
E_w((\operatorname{id}_W\otimes\Phi)(\rho))\le E_w(\rho). \tag{179.2}
$$

Proof. Implement $\Phi$ by a Stinespring isometry $U:C\to C'\otimes F$, followed by $\operatorname{Tr}_F$. Let $\widetilde\rho=(I\otimes U)\rho(I\otimes U^\ast)$. Lemma 179.1 preserves its energy. Haar twirling on $F$ produces $\eta\otimes I_F/\dim F$, where $\eta=(\operatorname{id}\otimes\Phi)(\rho)$. Every conjugate has energy $E_w(\widetilde\rho)$, so convexity bounds the twirled energy above by that number. Equation (179.1) identifies the twirled energy with $E_w(\eta)$, proving the direction claimed. The spectator formula is defined on every finite extension; no unitality or random-unitary representation of $\Phi$ is assumed. $\square$

**Proposition 179.3 (signed true cold partial trace).** For the physical jumps of Convention 178.1,

$$
E_c(\rho)\ge E_c^{(1)}(\sigma). \tag{179.3}
$$

Proof. Pinch in the physical warm occupation basis, by averaging conjugation with $Z\otimes I$. This commutes with $J_c=V\otimes e$ and preserves the cold energy. Convexity lowers it under the pinch. Its warm blocks have masses $r_k$ and normalized cold states $S_k$; their jumps are $e$ or $-e$, whose signs cancel in both mixed traces. Thus the pinched energy is $\sum_k r_kE_c^{(1)}(S_k)\ge E_c^{(1)}(\sum_k r_kS_k)=E_c^{(1)}(\sigma)$. Zero blocks are omitted. This is the all-real proof in §154.1 of the earlier cubic argument in the proof of occupation-transfer Theorem 45.1; it is a separate mechanism from spectator contraction. $\square$

## 180. The exact measurement cut with its warm drop

**Theorem 180.1 (POVM identity and cut).** Let $M=(M_i)$ be any finite cold POVM. Put $p_i=\operatorname{Tr}(\sigma M_i)$ and $p_i\tau_i=\operatorname{Tr}_C[(I\otimes M_i)\rho]$, omitting zero masses. Define

$$
\begin{gathered}
E_w^M=\sum_i p_iE_w^{(1)}(\tau_i),\quad
R_M=E_w^M-A_w\sum_i p_iD_{\rm rel}(\tau_i\Vert d_w)\ge0,\\
G_c=E_c(\rho)-E_c^{(1)}(\sigma)\ge0,\quad
L_M=\sum_i p_iS(\tau_i)-S(\rho)+S(\sigma)\ge0.
\end{gathered}
$$

Then $E_w^M\le E_w(\rho)$ and the following exact identity and lower bound hold:

$$
\begin{aligned}
\Delta={}&\delta_c+G_c+\vartheta E_w
 +(1-\vartheta)(E_w-E_w^M)+(1-\vartheta)R_M-\alpha L_M,\\
\Delta\ge{}&\delta_c+\vartheta E_w
 +(1-\vartheta)(E_w-E_w^M)-\alpha L_M. \tag{180.1}
\end{aligned}
$$

Proof. Each unnormalized conditional is positive: its partial trace also equals that of $(I\otimes\sqrt{M_i})\rho(I\otimes\sqrt{M_i})$. The measurement channel produces the flagged density $\sum_i p_i\tau_i\otimes|i\rangle\langle i|$; direct-sum powers give exactly $E_w^M$, and Theorem 179.2 proves its contraction. The one-mode theorem gives $R_M\ge0$.

The true warm field is retained in the linear chain. Positivity gives $\operatorname{supp}\rho\subseteq W\otimes\operatorname{supp}\sigma$, and $\sum_i p_i\tau_i=\tau$. Hence, on that support,

$$
\begin{aligned}
D_{\rm rel}(\rho\Vert d_w\otimes\sigma)
 &=-S(\rho)-\operatorname{Tr}(\tau\log d_w)+S(\sigma)\\
 &=\sum_i p_iD_{\rm rel}(\tau_i\Vert d_w)+L_M,\\
D_{\rm rel}(\rho\Vert D)
 &=D_{\rm rel}(\sigma\Vert d_c)+D_{\rm rel}(\rho\Vert d_w\otimes\sigma).
\end{aligned} \tag{180.2}
$$

Indeed a vector in $W\otimes\ker\sigma$ has zero quadratic form under the positive $\rho$ and is annihilated by it, proving the support assertion. With $I(W:C)=S(\tau)+S(\sigma)-S(\rho)$ and $I(W:M)=S(\tau)-\sum_i p_iS(\tau_i)$, one has $L_M=I(W:C)-I(W:M)\ge0$ by relative-entropy data processing. Substitution in the original deficit yields (180.1). At a cold eigenbasis measurement $L_M=S(P_\sigma)-S(\rho)$; the exact gains and conditional remainder of cubic §46.1 are recovered. $\square$

## 181. Koashi–Winter loss and four rank-one effects

**Theorem 181.1 (attained entropy optimum and dual).** Purify the same density on $WCR$, and let $\omega_{WR}=\operatorname{Tr}_C|\Psi\rangle\langle\Psi|$. The entanglement of formation is the convex roof of the warm reduced entropy of pure ensembles of $\omega_{WR}$. Then

$$
\begin{gathered}
L_*:=\min_M L_M=E_F(\omega_{WR})-S(\rho)+S(\sigma),\\
\Delta\ge\delta_c+\vartheta E_w-\alpha L_*. \tag{181.1}
\end{gathered}
$$

For a qubit $C$, the minimum is attained with at most four rank-one effects. In any cold Pauli coordinates define

$$
B(n)=\operatorname{Tr}_C[(I\otimes(I+n\cdot\boldsymbol\sigma))\rho],\quad
q(n)=\operatorname{Tr}B(n),\quad
f(n)=q(n)S(B(n)/q(n)),\quad |n|=1,
$$

with value zero when $q(n)=0$. If $\operatorname{conv}_{S^2}f(0)$ denotes the least average of $f(n_i)$ over convex combinations with $\sum_iw_in_i=0$, then

$$
E_F(\omega_{WR})=\operatorname{conv}_{S^2}f(0)
=\max_{b\in\mathbb R^3}\min_{|n|=1}\{f(n)-b\cdot n\}. \tag{181.2}
$$

The dual maximum is attained.

Proof. Refining an effect into rank-one effects cannot increase average conditional entropy, by concavity. A rank-one measurement on the purifying system $C$ gives a pure ensemble of $\omega_{WR}$; conversely HJW realizes every pure ensemble by such a POVM on $\operatorname{supp}\sigma$, extended arbitrarily on its kernel. This is Koashi–Winter Theorem 1, equation (2), with $A=W$, $B=R$ and $B'=C$, rescaled to natural-log entropy; $C$ is the measured purifying factor. Dropping only the nonnegative warm drop in (180.1), and minimizing its loss, proves (181.1).

Write each rank-one effect $w_i(I+n_i\cdot\boldsymbol\sigma)$, with $w_i\ge0$, $|n_i|=1$. Completeness is exactly $\sum_iw_i=1$, $\sum_iw_in_i=0$, and the cost is $\sum_iw_if(n_i)$. The perspective is continuous even when $q=0$, since $0\le f\le q\log2$. The convex hull of the compact graph $(n,f(n))$ is compact; its lower roof on the unit ball is finite and convex. At the interior point $0$ it has a finite subgradient $b$. A minimizing convex combination lies entirely on its supporting affine hyperplane: every graph point is above the plane, so an average on the plane uses contact points. Carathéodory on that hyperplane of dimension at most three gives at most four contact points. Their weights are the desired POVM. The supporting inequality also proves both equality in the dual formula and attainment at $b$. $\square$

## 182. Four general effects retaining the warm drop

**Theorem 182.1 (stronger optimized cut).** On the closed ball $|n|\le1$ use the same $B,q$ and put

$$
g(n)=q(n)\left[E_w^{(1)}(B(n)/q(n))/A_w+S(B(n)/q(n))\right],
\quad g(n)=0\text{ if }q(n)=0.
$$

The exact supremum of the right side of the lower inequality in (180.1), over all finite POVMs, is

$$
\begin{aligned}
\mathcal B_{\rm full}
 &=\delta_c+E_w+\alpha[S(\rho)-S(\sigma)]
 -\alpha\operatorname{conv}_{\overline B^3}g(0),\\
\operatorname{conv}_{\overline B^3}g(0)
 &=\max_{b\in\mathbb R^3}\min_{|n|\le1}[g(n)-b\cdot n]. \tag{182.1}
\end{aligned}
$$

Both extrema are attained, and at most four general qubit effects suffice. One has $\Delta\ge\mathcal B_{\rm full}\ge\delta_c+\vartheta E_w-\alpha L_*$.

Proof. Every nonzero positive qubit effect is uniquely $w(I+n\cdot\boldsymbol\sigma)$ with $w>0$, $|n|\le1$; completeness gives the same two moment constraints. Substituting $L_M$ and $E_w^M$ in (180.1) makes its right side $\delta_c+E_w+\alpha[S(\rho)-S(\sigma)]-\alpha\sum_iw_ig(n_i)$. The one-qubit energy and entropy are bounded and continuous on the compact state space, so $g$ is continuous, including $q=0$. The compact-graph supporting-plane argument of Theorem 181.1 applies verbatim to this ball domain and proves the four-point reduction and attained dual. Apply (180.1) at the entropy optimizer to obtain the last comparison. Rank-one refinement controls entropy, but has no asserted energy invariance; the ball domain here is essential to this proof. $\square$

## 183. Warm information from a real three-dimensional matrix

**Theorem 183.1 (projective information estimates).** In any cold Pauli coordinates put $b_j=\operatorname{Tr}(\sigma\sigma_j)$ and $K_j=\operatorname{Tr}_C[(I\otimes\sigma_j)\rho]-b_j\tau$. These are trace-zero Hermitian warm qubit matrices. Let $G_{jk}=\operatorname{Tr}(K_jK_k)$, a real symmetric positive semidefinite $3\times3$ matrix. If $\sigma$ is faithful, then

$$
\max_M I(W:M)\ge
\lambda_{\max}\bigl((I-bb^T)^{-1/2}G(I-bb^T)^{-1/2}\bigr). \tag{183.1}
$$

In the actual cold eigenbasis let $X$ be the warm $2\times2$ off-block of $\rho$ between its two cold lines. Then

$$
\max_\phi I(W:M_\phi)\ge2\|X\|_{\rm HS}^2+2|\operatorname{Tr}X^2|. \tag{183.2}
$$

For $m=2$, $L=\lambda_3+\lambda_4$, $z=s-L$, $s=\lambda_{\min}\sigma$, and $g=\lambda_2-\lambda_3>0$, Theorem 170.1 of [#454](https://github.com/the-omega-institute/trureturing-source-theories/pull/454) gives the exact compatible minimum $\|X\|_{\rm HS}^2\ge z(g-z)$ on $0\le z\le g$, $s\le1/2$. Thus (183.2) is at least $2z(g-z)+2|\operatorname{Tr}X^2|$ on that interval. The joint spectrum and actual cold marginal are the ones of this density.

Proof. Set $K(n)=\sum_jn_jK_j$ for a real unit vector $n$. Its projective measurement has masses $(1\pm b\cdot n)/2$ and conditional deviations from $\tau$ equal to $\pm K(n)/(1\pm b\cdot n)$. Quantum Pinsker with natural logs and unhalved trace norm, $D(R\Vert S)\ge\|R-S\|_1^2/2$, and the trace-zero qubit identity $\|K\|_1^2=2\|K\|_{\rm HS}^2$, give

$$
I(W:M_n)\ge\frac{\|K(n)\|_{\rm HS}^2}{1-(b\cdot n)^2}
=\frac{n^TGn}{n^T(I-bb^T)n}.
$$

Faithfulness makes the denominator positive definite. Its largest generalized Rayleigh quotient proves (183.1), the exact optimum of this quadratic lower certificate. In the cold eigenbasis $\operatorname{Tr}X=0$. Equatorial projectors have masses $1/2$ and warm states $\tau\pm H_\phi$, with $H_\phi=e^{i\phi}X+e^{-i\phi}X^\ast$ (up to phase relabeling). Pinsker yields $I(W:M_\phi)\ge\|H_\phi\|_{\rm HS}^2$. Expanding and maximizing the phase gives $2\|X\|_{\rm HS}^2+2|\operatorname{Tr}X^2|$. The cited exact displacement theorem supplies the final substitution; no entropy-envelope bound is used to prove it here. If $\sigma$ is pure, positivity forces a product density and all $K_j$ vanish. $\square$

**Theorem 183.2 (sharp universal coefficient).** For every two-qubit density,

$$
\max_M I(W:M)\ge\frac23\|\rho-\tau\otimes\sigma\|_{\rm HS}^2. \tag{183.3}
$$

The universal constant $2/3$ cannot be increased.

Proof. The denominator of the Rayleigh quotient in Theorem 183.1 is at most one on unit vectors, so its maximum is at least $\operatorname{Tr}G/3$. The Pauli expansion $\rho-\tau\otimes\sigma=\tfrac12\sum_jK_j\otimes\sigma_j$ gives $\operatorname{Tr}G=2\|\rho-\tau\otimes\sigma\|_{\rm HS}^2$. The pure-marginal case is zero. For sharpness take $\rho_\epsilon=(I+\epsilon\sum_j\sigma_j\otimes\sigma_j)/4$, $0<\epsilon<1/3$. Its eigenvalues are $(1-3\epsilon)/4$ and $(1+\epsilon)/4$ three times, and both marginals are $I/2$. Every rank-one cold effect produces a warm state with Bloch length $\epsilon$. Entropy concavity under refinement shows the global optimum is exactly $\log2-h((1+\epsilon)/2)=\epsilon^2/2+O(\epsilon^4)$. The squared correlation norm is $3\epsilon^2/4$. Their ratio tends to $2/3$, proving sharpness, without asserting equality for a nonzero finite correlation. $\square$

These gains can be inserted into $\Delta\ge\delta_c+\vartheta E_w-\alpha I(W:C)+\alpha I(W:M)$, or evaluated in the full cut with its own energy drop. The eigenbasis and equatorial experiments may be compared and the better certificate selected; their gains are not added as if obtained by one experiment.

## 184. An exact faithful separation of two simplified certificates

**Proposition 184.1 (the rational $(2,16)$ fixture).** Specialize to $p=3$, $\beta_w=3\log2$, $\beta_c=3\log16$, $V=Z$. Thus $d_w=\operatorname{diag}(1,8)/9$, $d_c=\operatorname{diag}(1,4096)/4097$, $\alpha=255/(1456\log2)$, $A_w=9/(28\log2)$ and $\vartheta=71/156$. Set $w=1/9$, $s=23/100000$, $c=3/2000$ and

$$
\rho=w|0\rangle\langle0|\otimes T_0+(1-w)|1\rangle\langle1|\otimes T_1,
\quad T_0=\begin{pmatrix}s&8c\\8c&1-s\end{pmatrix},
\quad T_1=\begin{pmatrix}s&-c\\-c&1-s\end{pmatrix}. \tag{184.1}
$$

This is faithful, with exact cold marginal $\sigma=\operatorname{diag}(s,1-s)$ and warm marginal $\tau=d_w$. Write $L_{\rm eig}=I(W:C)$ and $B_{\rm eig}=\delta_c+\vartheta E_w-\alpha L_{\rm eig}$. Then

$$
-2\cdot10^{-6}<B_{\rm eig}<-10^{-6},\qquad
B_X:=B_{\rm eig}+16\alpha c^2>7\cdot10^{-6},\qquad \Delta\ge B_X>0. \tag{184.2}
$$

Proof. Both determinants $s(1-s)-(8c)^2$ and $s(1-s)-c^2$ are strictly positive rational numbers. Off-diagonals cancel exactly in $wT_0+(1-w)T_1$, so the stated marginal is actual. The cold eigenbasis outcome is independent of the warm label and gives $I(W:M_{\rm eig})=0$. The cold $X$-basis outcomes are equiprobable on average, with conditional probabilities $1/2\pm8c$ for warm label zero and $1/2\mp c$ for label one. Classical binary Pinsker gives

$$
I(W:M_X)\ge2[w(8c)^2+(1-w)c^2]=16c^2.
$$

The [exact author replay](../../wu-phase-complete-orbit-20261205/discord/replay.py) bounds the two-by-two joint eigenvalues by rational bisection, their cubic powers by spectral interpolation, and logs by the positive $\operatorname{arctanh}$ series with rational remainder. It evaluates the actual signed energy (178.1), not a proxy, and certifies both strict intervals in (184.2). The replay also verifies the strict faithful root box of §163 (from #451, §§136–140) and $17\cdot10^{-6}<z=s-(\lambda_3+\lambda_4)<19\cdot10^{-6}$, beyond the earlier sufficient parabolic strip at $q=s$. All logarithm bounds and every comparison use exact rational endpoints. The mathematical mechanism is the strictly positive measurement gain in the same simplified lower certificate. Neither the exact eigenbasis identity of §46.1 nor any other stronger earlier certificate is asserted to be negative. $\square$

## 185. A complex same-marginal isospectral continuity class

**Proposition 185.1 (physical complex extension).** The strict signs and original positivity in (184.2) persist on a nontrivial isospectral family with exactly the same cold marginal, classical in neither subsystem for every sufficiently small nonzero parameter.

Proof. In cold-block order write the fixture as $\begin{pmatrix}A&X\\X^\ast&B\end{pmatrix}$, where $A=s\operatorname{diag}(w,1-w)$, $B=(1-s)\operatorname{diag}(w,1-w)$ and $X=\operatorname{diag}(8wc,-(1-w)c)$ is nonzero and trace zero. Conjugate by the physical block unitary $U_\eta=\operatorname{diag}(I,R_\eta)$, with

$$
R_\eta=\begin{pmatrix}\cos\eta&i\sin\eta\\i\sin\eta&\cos\eta\end{pmatrix}.
$$

The blocks become $A$, $XR_\eta^\ast$, $R_\eta X^\ast$, $R_\eta BR_\eta^\ast$. Their traces give the same diagonal cold masses; the off-block has trace $\cos\eta\operatorname{Tr}X=0$. The spectrum and faithfulness are preserved exactly by conjugation. The two eigenbasis conditional spectra, hence $L_{\rm eig}$, are unchanged. Define $B_X(\eta)$ using the actual fixed $X$-basis information, rather than keeping $16c^2$ as an unproved uniform bound. At zero it is at least the strict lower value in (184.2). Functional calculus, entropy, and the actual physical energies are continuous, so $B_{\rm eig}(\eta)<0$ and $B_X(\eta)>7\cdot10^{-6}$, and hence $\Delta(\rho_\eta)>0$, on some interval about zero. No numerical radius is asserted.

A cold classical basis must diagonalize the simple unchanged cold marginal, but its cross block is nonzero. A warm classical basis must simultaneously diagonalize $A$ and $R_\eta BR_\eta^\ast$. These have simple spectra and do not commute when $\sin\eta\cos\eta\ne0$. Thus neither subsystem is classical for sufficiently small nonzero $\eta$. This is a physical continuity class, not a replacement density with a surrogate marginal. $\square$

## 186. Sources, precise advisory corrections and remaining scope

The physical model, one-mode inequality, exponent and finite-temperature quantifiers are [Wu, arXiv:2610.33686v1, Theorem 3.1 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3). The exact normalizations are pinned Theory §101, §154 and all-real Lemma 3.2 at the baseline above. The original cubic actual-eigenbasis contribution is occupation-transfer Theorems 45.1 and 46.1, not a new result of this batch. The exact displacement premise is this volume Theorem 170.1 from #454, with its stated interval, actual marginal and joint spectrum. These are literature-attested or repository-derived inputs within those exact ranges.

The optimized conditional entropy identification is [Koashi–Winter, arXiv:quant-ph/0310037v1, Theorem 1](https://arxiv.org/abs/quant-ph/0310037v1), using the complementary purification and the HJW ensemble identity. Lieb concavity, Stinespring dilation, Haar twirling, Pinsker and convex-envelope duality are classical tools. The all-real physical POVM cuts, four-effect stronger objective, explicit information/displacement transfer and faithful certificate separation here are repository-derived deductions; no novelty claim against the whole literature is made.

The [author text](../../wu-phase-complete-orbit-20261205/discord/proof.txt) and replay are archived byte for byte. The [Pro response](../../wu-phase-complete-orbit-20261205/discord/oracle-discord.txt), its terminal stream and request are preserved separately. It approves the variational direction, equatorial factor and Stinespring route within its stated scope; it did not independently verify the imported Ky Fan premise. Two precise corrections to that advisory are used here once: its intermediate substitution $d_2=I/2$ is inapplicable to this fixture, whose actual $d_2=d_w=\operatorname{diag}(1,8)/9$, and (180.2) retains the linear true warm field; its one-way mixed-product inequality cannot by itself imply contraction after discarding the ancilla, whereas the exact tensor equality (179.1) supplies the required implication. The optional Bloch-curvature refinement is not needed by these claims.

The editorial implementation uses native `theory-volume-template` and `codex-theory-ingest`; supplied author, separate focused Codex review and Pro advisory have distinct roles. The [focused independent review](../../wu-phase-complete-orbit-20261205/discord/review/audit.txt) approved the submitted proof within this exact two-qubit certificate scope, with no required mathematical repair. Its source hashes, replay and terminal evidence are archived with this batch; the delivery checks independently rerun the supplied scripts. No new review seats or Lean jobs are used. The general faithful original-sign problem remains open: this manuscript proves lower certificates and an actual positive fixture, never a negative original deficit or global adviser consensus. The warm-classical fixture's positivity already follows from prior conditional one-mode and warm block mechanisms, including the pinned cubic Theory and main `WuCubicConditionalTensorization` context; no first positivity proof for that class is claimed. The review's extra rational evaluation also directly certifies $9\cdot10^{-5}<\Delta(\rho)<9.1\cdot10^{-5}$ for (184.1). The outstanding formalization targets are Lemma 179.1, Theorem 179.2, Proposition 179.3, Theorems 180.1, 181.1, 182.1 and 183.1–183.2 and Propositions 184.1–185.1, subject to these exact hypotheses. No Lean/kernel acceptance is claimed.

## 追加锚（本行以下为增补区）
