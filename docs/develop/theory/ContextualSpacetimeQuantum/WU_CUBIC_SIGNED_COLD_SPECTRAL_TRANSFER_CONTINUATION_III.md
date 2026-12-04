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
