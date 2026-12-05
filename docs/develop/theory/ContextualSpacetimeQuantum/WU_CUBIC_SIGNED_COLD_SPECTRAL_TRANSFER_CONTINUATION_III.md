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
