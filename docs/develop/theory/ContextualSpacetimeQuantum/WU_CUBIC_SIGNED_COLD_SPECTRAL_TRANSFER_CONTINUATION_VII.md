# Wu cubic signed cold spectral transfer, continuation VII: the exact crossover reset

This volume continues §443 from Theory revision
`eecae9634c24a5fd1d73a3746456a90361f780d8`. It uses generic-v1 with
append-only numbering and the terminal append anchor.
[Continuation VI §443](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VI.md#443-local-entropy-compensation-below-critical-separation-and-the-true-signed-prefix-reset)

The finite-dimensional energy and sharp one-site coefficient use Jinsong Wu’s
Remark 3.15 and equations (3.54)–(3.55).
[arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1)

The crossover proof and deductions are repo-derived from §§441–443.
An independent Codex CLI audit checked the compression, Gibbs normalization and
reduced marginal estimates. GPT Pro reviewed the support and entropy arguments.

## 444. Exact crossover coercivity and the true signed prefix reset

Theorem 443.1 assumed $b=o(\beta a)$. We replace it by
$b=O(\beta a)$, including $b\asymp\beta a$, while retaining the
independent condition $T=o(\beta)$ on the prefix. The two terms that
must now be preserved are the actual low-block pinching entropy and the
physical high-mass normalization. A retained compression-Jensen defect
controls the former without any uniform lower bound on the prefix Gibbs
spectrum.

**Theorem 444.1 (true prefix reset at the exact crossover).** Fix finite
qubit dimensions, ordinary matrix trace and natural logarithms. Let
$S=\{1,\ldots,k\}$ be an initial physical prefix and $F$ its nonempty
suffix. The empty prefix is allowed. For arbitrary fixed exchange signs
$\varepsilon_{li}\in\{-1,1\}$ use the literal forward strings

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_i=\left(\prod_{l<i:\,\varepsilon_{li}=-1}Z_l\right)e_i,
\qquad Q_i=J_iJ_i^*.
\tag{444.1}
$$

Let $K\Subset(1,\infty)$ and take any sequential family with

$$
\begin{gathered}
p\in K,\qquad \theta=1/p,\qquad \mu=\min(\theta,1-\theta),
\qquad c_p=[2\theta(1-\theta)]^{-1},\\
0\le t_i\le T=o(\beta)\quad(i\in S),\qquad
0\le t_j\le\beta\quad(j\in F),\qquad
\beta=\max_{j\in F}t_j\longrightarrow\infty,\\
q_i=e^{-t_i},\qquad d_t=\frac{\operatorname{diag}(e^{-t},1)}{1+e^{-t}},
\qquad D=\bigotimes_{i\in S}d_{t_i},\qquad D_F=\bigotimes_{j\in F}d_{t_j},\\
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\qquad
b=\max\{a,\max_{j\in F}q_j\},\qquad R=b/a,\qquad
1\le R\le C_0\beta,\\
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\qquad \alpha=\frac{c_pg}{\beta}.
\end{gathered}
\tag{444.2}
$$

Here $C_0>0$ is any fixed finite constant, and $D=1$ for the empty prefix.
In particular, $b=O(\beta a)$ and $T=o(\beta)$ are separate hypotheses.
For each density $\rho$, of any rank, put

$$
\begin{aligned}
w_i&=\operatorname{Tr}\rho Q_i,\\
M_i&=\operatorname{Tr}(\rho^{1-\theta}J_i\rho^\theta J_i^*),\qquad
M'_i=\operatorname{Tr}(\rho^\theta J_i\rho^{1-\theta}J_i^*),\\
E_i(\rho)&=\frac{c_p}{1+q_i}
 [w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M'_i],\\
E_S&=\sum_{i\in S}E_i(\rho),\qquad
\Delta=\sum_iE_i(\rho)-\alpha D(\rho\Vert D\otimes D_F).
\end{aligned}
\tag{444.3}
$$

Write $S(A)=-\operatorname{Tr}A\log A$ for a density and
$D(A\Vert B)=\operatorname{Tr}A(\log A-\log B)$ when its support
is contained in that of $B$. For $j\in F$, factor the literal string as
$J_j=P_j^S\otimes J_j^F$, where $P_j^S$ is its prefix sign product.
Let $E_j^F$ be (444.3) on $F$ with $J_j^F$ and define

$$
\Delta_F(\sigma)=\sum_{j\in F}E_j^F(\sigma)
                  -\alpha D(\sigma\Vert D_F).
$$

Powers and $0\log0$ take their continuous values at zero. Suppose
$\Delta\le\eta_\beta a$ with $\eta_\beta\to0$; this includes
$\Delta\le0$. For the actual marginal $\sigma=\rho_F$, and the genuine
thermal reset $T_S\rho=D\otimes\sigma$, one then has

$$
\begin{gathered}
E_S=o(a),\qquad D_s:=D(\rho_S\Vert D)=o(\beta a),\qquad
I:=I(S:F)_\rho=o(\beta a),\\
H_F:=\sum_{j\in F}[E_j(\rho)-E_j(T_S\rho)]=o(a),\\
\Delta_F(\sigma)=o(a),\qquad
\mathfrak R_S:=\Delta-\Delta_F(\sigma)=o(a),\\
\sigma\longrightarrow |1\cdots1\rangle\langle1\cdots1|
\quad\text{in trace norm}.
\end{gathered}
\tag{444.4}
$$

The reduced deficit uses the literal reduced strings $J_j^F$, exactly
$D_F$, and the same actual $\beta,g,\alpha$. The estimates are
sequentially uniform for fixed dimensions, $K$ and $C_0$, all signs,
every rank and compact interior exponents including $p=2$.

**Proof.** All constants below depend only on these fixed data. Choose
$\epsilon>0$ with $\theta,1-\theta,\mu\ge\epsilon$ throughout $K$.
With $L=\|\log D\|$ and $\kappa=ae^{\mu\beta}\in[1,2]$, we have

$$
\begin{gathered}
L\le k(T+\log2)=o(\beta),\qquad
b\le 2C_0\beta e^{-\epsilon\beta},\\
\log(1/b)=\mu\beta-\log\kappa-\log R\asymp\beta,
\qquad be^L\to0,\qquad
b^2+ab=o(a).
\end{gathered}
\tag{444.5}
$$

We first record precisely the predecessor inputs used in the proof. They
are the auxiliary-uniform signed projection and entropy estimates of
VI §§441–443, specifically (441.4)–(441.6) and (443.6). Define

$$
\begin{gathered}
X=\sqrt\rho,\quad G=\sqrt D,\quad
V=\operatorname{Tr}_S[(G\otimes I)X]\ge0,\quad Y=G\otimes V,\\
h=\|X-Y\|_2^2,\quad b_0=\operatorname{Tr}V^2=1-h,\quad
\tau=V^2/b_0,\\
H(A)=\operatorname{Tr}A[\log A-\log(D\otimes I)]
\quad(A\ge0).
\end{gathered}
$$

The products involving $\tau$ are set to zero if $b_0=0$. These estimates
are

$$
\begin{aligned}
h&\le E_S,\\
H(\rho)&\le b_0\log b_0-b_0S(\tau)+(3+L)h,\\
D_s&\le C(1+T)E_S,\\
I&\le h_2(h)+h\log(d_S^2-1)
 \le E_S[\log(1/E_S)+C]\quad(E_S\to0),\qquad d_S=2^k.
\end{aligned}
\tag{444.6}
$$

For the empty prefix, $h=D_s=I=0$, $V=X$ and $\tau=\rho$.
The projection in (444.6) is the Hermitian Hilbert–Schmidt projection
onto $G\otimes\operatorname{Herm}(F)$. Its constant-one bound follows
by decomposing matrix units into their XOR blocks: the literal signed
one-site kernel projections commute, and their common prefix range is
this subspace. The eigenbasis inequality
$(x^\theta-y^\theta)(x^{1-\theta}-y^{1-\theta})
\ge4\theta(1-\theta)(\sqrt x-\sqrt y)^2$
compares each energy to its quadratic projection cost. The entropy
estimate is the trace Taylor bound for $x^2\log x^2$ with the $\log D$
field subtracted. The marginal bound follows from the corresponding
scalar relative-entropy/Hellinger comparison on
$[0,e^L]$. The information bound follows by projecting the canonical
purification $\operatorname{vec}\sqrt\rho$ onto
$\operatorname{vec}G$ on $SS'$ and applying entropy increase under
pinching and data processing. Thus these imported estimates concern the
actual state, include an arbitrary auxiliary factor, and retain all
signs. No assertion of the present theorem is used in them.

*Bootstrap and actual spectral split.* Write $v_j=\beta-t_j$ and
$d_j=v_j/\beta$. Exact expansion of the physical reference gives

$$
\begin{aligned}
\Delta&=E_S-\alpha H(\rho)+\sum_{j\in F}R_j,\\
R_j/c_p&=\left[gd_j+1-g-\frac{2q_j}{1+q_j}\right]w_j
 +\frac{q_j}{1+q_j}-\frac g\beta\log(1+q_j)
 -\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\\
1-g&=\frac{a-2e^{-\beta}}{1-e^{-\beta}}=O(a).
\end{aligned}
\tag{444.7}
$$

In particular the partition logarithm has not been discarded. Compression
concavity and trace Hölder give
$M_j\le w_j^{1-\theta}(1-w_j)^\theta$ and
$M'_j\le w_j^\theta(1-w_j)^{1-\theta}$.
Retain a fixed fraction of $gd_jw_j$ and apply scalar Young to the
remaining mixed terms. For $d_j>0$ this gives

$$
R_j\ge cd_jw_j-Cq_j(1+d_j^{-N}),
\tag{444.8}
$$

where $N$ is fixed on $K$; the relevant absorption powers are
$(1-\theta)/\theta$ and $\theta/(1-\theta)$.
For $d_j\ge1/4$ the error is $O(b)$. If $v_j\ge1$ and $d_j<1/4$,
it is at most $Ce^{-3\beta/4}(1+\beta^N)=o(a)$.
For $v_j\le1$, use (444.7) directly to get
$R_j=c_pgd_jw_j+O(a)$, since both mixed coefficients are $O(a)$.
Consequently $\sum_FR_j\ge c\sum_Fd_jw_j-Cb$.
Combining this with (444.6), $\alpha(3+L)=o(1)$ and the assumed
upper deficit yields

$$
E_S=O(b),\quad h=O(b),\quad S(\tau)=O(\beta b),
\quad \sum_{j\in F}d_jw_j=O(b).
\tag{444.9}
$$

Entropy inversion gives $1-\lambda_{\max}(\tau)=O(b)$: first
$S(\tau)\ge-\log\lambda_{\max}(\tau)$ gives convergence to zero,
then $S(\tau)\ge z_\tau\log(1/z_\tau)$ and (444.5) give the rate.
Let $P=|\xi\rangle\langle\xi|$ be the eventually simple top line of
$\tau$ and let $v$ be the top eigenvalue of $V$. Then

$$
v\to1,\qquad \|V-vP\|_2^2=O(b),\qquad
\|X-G\otimes P\|_2=O(\sqrt b).
\tag{444.10}
$$

Split the actual spectrum of $\rho$ after its largest $d_S$
eigenvalues, writing $\rho=\rho_H+\rho_L$ with orthogonal spectral
supports, $X_H=\sqrt{\rho_H}$ and $\ell=\operatorname{Tr}\rho_L$.
Best rank-$d_S$ approximation for $X$ and Weyl's inequality give

$$
\ell\le Cb,\qquad \|\rho_L\|\le Cb,\qquad
\lambda_{d_S}(\rho)\ge\tfrac19e^{-L}.
\tag{444.11}
$$

This is a genuine spectral gap even when the prefix spectrum collapses.
All zero eigenvalues are in the low part.

*Physical high normalization.* Set $Y_H=G\otimes vP$. The high
eigenvalues of $Y$ are at least $e^{-L/2}/2$, and its low eigenvalues
are $O(\sqrt b)$. The same separation, with lower high bound
$e^{-L/2}/3$, holds for $X$, since $\|X-Y\|\le\sqrt h$.
For $u=e^{-L/2}/6$, the scalar truncation
$f_u(x)=x\mathbf1_{x\ge u}$ therefore has divided differences of
absolute value at most $2$ on the union of these two spectra: every
low value is less than half every high value. Expanding in their two
eigenbases gives

$$
\|X_H-Y_H\|_2^2
 =\sum_{m,n}|f_u(x_m)-f_u(y_n)|^2|\langle u_m,v_n\rangle|^2
 \le4\|X-Y\|_2^2=4h.
\tag{444.12}
$$

Use $Y_H/\sqrt{1-\ell}$ as a competitor for projecting the normalized
high square root, and apply (444.6) to its density. Scaling back gives

$$
H(\rho_H)\le4(3+L)h+(1-\ell)\log(1-\ell).
\tag{444.13}
$$

The first term costs at most $4\alpha(3+L)E_S=o(E_S)$.
The second term must be kept: for $\ell=O(b)$,

$$
-\frac g\beta(1-\ell)\log(1-\ell)
 \ge\frac g\beta\ell-C\frac{\ell^2}{\beta}.
\tag{444.14}
$$

The remainder here is $o(a)$. Estimating the whole expression by
$O(b/\beta)$ would lose the crossover result.

*Actual low blocks and the two distinct operator defects.* Define the
moving active set

$$
\mathcal C=\{j\in F:t_j\le\mu\beta+\log\beta\}.
\quad j\in\mathcal C\Longrightarrow
 d_j\ge1/3,\quad w_j\le Cb,\quad \frac a{2\beta}\le q_j\le b.
\tag{444.15}
$$

Indeed $a\le2e^{-\mu\beta}$ and $\mu\le1/2$. Every nonactive site
has $q_j\le a/\beta=o(a)$. Equation (444.10) implies
$\langle\xi,Q_j^F\xi\rangle=O(b)$ on the active set.
Project $\xi$ onto its simultaneously occupied active bits and normalize:

$$
\widetilde\xi=
 \frac{\prod_{j\in\mathcal C}(I-Q_j^F)\xi}
 {\|\prod_{j\in\mathcal C}(I-Q_j^F)\xi\|},\qquad
\|\widetilde\xi-\xi\|\le C\sqrt b.
$$

For an empty active set use $\widetilde\xi=\xi$. Put

$$
\begin{gathered}
\zeta_j=J_j^F\widetilde\xi,\qquad
W_ju=u\otimes\zeta_j,\qquad \Pi_j=W_jW_j^*,\\
\Pi_0=I-\sum_{j\in\mathcal C}\Pi_j,\qquad
\ell_j=\operatorname{Tr}\rho_L\Pi_j,\qquad
\ell_0=\ell-\sum_{j\in\mathcal C}\ell_j,\\
\mathcal P A=\sum_{j\in\mathcal C\cup\{0\}}\Pi_jA\Pi_j,
\qquad L_{\rm pin}=D(\rho_L\Vert\mathcal P\rho_L).
\end{gathered}
\tag{444.16}
$$

The $\zeta_j$ are exactly orthonormal. Each has its own active bit
empty and the other active bits occupied, and all strings are diagonal
away from their flipped bit. Thus $0\le\ell_j\le w_j$ and
$\ell_0\ge0$. Each $W_j$ is an isometry from the prefix space.
Identify operators on $\operatorname{ran}\Pi_j$ with prefix operators
by $W_j$. Write $H_j=W_j^*\rho_LW_j$ and
$A_j=H_j/\ell_j$ for $\ell_j>0$; use $A_j=D$ at $\ell_j=0$.
For $r+s=1$, $r,s\in\{\theta,1-\theta\}$ define

$$
\begin{aligned}
K_j&=D(A_j\Vert D),\qquad
\mathcal A_{j,r}=\operatorname{Tr}A_j^rD^s,\\
B_j&=q_j^\theta\ell_j^{1-\theta}(1-\mathcal A_{j,1-\theta})
 +q_j^{1-\theta}\ell_j^\theta(1-\mathcal A_{j,\theta}),\\
C_{j,r}&=q_j^s\operatorname{Tr}
 [H_j^r-W_j^*\rho_L^rW_j]D^s,\qquad
C_j=C_{j,\theta}+C_{j,1-\theta},\\
\Phi_\theta(x,y)&=(x^\theta-y^\theta)
                    (x^{1-\theta}-y^{1-\theta}).
\end{aligned}
\tag{444.17}
$$

Trace Hölder makes $B_j\ge0$, and operator concavity of $x^r$ under
isometric compression makes each $C_{j,r}\ge0$. At $\theta=1/2$ the
two equal terms in $C_j$ represent the two original mixed traces and
are both retained. These defects have different roles: $B_j$ compares
normalized compressed densities, while $C_j$ detects their offblocks
in the unpinched matrix.

Since $\mathcal P$ commutes with $\log(D\otimes I)$, the equal-trace
subnormalized entropy identity is exact:

$$
H(\rho_L)=H(\mathcal P\rho_L)+L_{\rm pin},\qquad
0\le L_{\rm pin}\le\ell\log m,\qquad m=|\mathcal C|+1.
\tag{444.18}
$$

For the upper bound, $\rho_L\le m\mathcal P\rho_L$, and operator
monotonicity of the logarithm on its support gives the result.
The active block entropy is exactly
$\ell_j\log\ell_j+\ell_jK_j$. The remainder is at most
$\ell_0\log\ell_0+L\ell_0$, by nonnegativity of its normalized
intrinsic entropy. Therefore

$$
-\frac g\beta H(\rho_L)\ge
 \frac g\beta\sum_{j\in\mathcal C}
 [\ell_j\log(1/\ell_j)-\ell_jK_j]
 +\frac g\beta\ell_0[\log(1/\ell_0)-L]
 -\frac g\beta L_{\rm pin}.
\tag{444.19}
$$

The remainder payment is at least $c\ell_0$, since
$\ell_0\le Cb$, $\log(1/b)\asymp\beta$ and $L=o(\beta)$.
We leave $L_{\rm pin}$ exact rather than replace it by $\ell\log m$.

The mixed-trace estimate of (443.18) has the following strengthened
form, obtained by retaining its compression defect:

$$
\begin{aligned}
q_j^s\operatorname{Tr}(\rho^rJ_j\rho^sJ_j^*)
 &\le q_j^s\ell_j^r\mathcal A_{j,r}-C_{j,r}
       +C[e^{sL}b^{1+s}+b^{1+s/2}],\\
\mathcal E_{\rm mix}
 &:=C[e^{(1-\epsilon)L}b^{1+\epsilon}+b^{1+\epsilon/2}]=o(a).
\end{aligned}
\tag{444.20}
$$

Here are the estimates behind it. Split both spectral powers into high
and low parts. The terms with high spectrum on the empty side are at
most $Ce^{sL}w_j$ before the weight $q_j^s$, using
$\rho_H^r\le9^se^{sL}\rho_H$ and $\rho^s\le I$; the low-low term
is at most $\ell$. For the remaining low-high term, (444.10)–(444.11)
and the active-bit projection give
$\|\rho_H-D\otimes|\widetilde\xi\rangle\langle\widetilde\xi|\|
\le C\sqrt b$.
The operator Hölder estimate for powers implies

$$
\|J_j\rho_H^sJ_j^*-W_jD^sW_j^*\|\le Cb^{s/2}.
$$

The prefix sign factor commutes with $D$, so the reference here is
literally $D^s$. Since $\operatorname{Tr}\rho_L^r\le Cb^r$,
the replacement error after weighting is $O(b^{1+s/2})$.
The main term is exactly
$q_j^s\operatorname{Tr}(W_j^*\rho_L^rW_j)D^s
=q_j^s\ell_j^r\mathcal A_{j,r}-C_{j,r}$.
No inverse power or uniform lower bound of $D$ is used.
Finally
$\mathcal E_{\rm mix}/a\le C\beta
[e^{(1-\epsilon)L}b^\epsilon+b^{\epsilon/2}]\to0$
by (444.5).

Remove denominators only from the negative mixed terms in (444.7),
which weakens the lower bound, and discard $(1-g)w_j\ge0$.
The field and constant-denominator errors are $O(b^2)$. Thus on the
active set

$$
\begin{aligned}
R_j/c_p\ge{}&gd_jw_j+q_j
 -q_j^\theta\ell_j^{1-\theta}\mathcal A_{j,1-\theta}
 -q_j^{1-\theta}\ell_j^\theta\mathcal A_{j,\theta}
 +C_j-\frac g\beta\log(1+q_j)-\varepsilon_j,\\
\sum_{j\in\mathcal C}\varepsilon_j
 &\le Cb^2+\mathcal E_{\rm mix}=o(a).
\end{aligned}
\tag{444.21}
$$

This is the exact active coercivity input. In particular, $d_j$ has
not been replaced by $1-\mu$, and the partition logarithm is present.

*Scalar cancellation with the high mass.* Add the active entropy
payments from (444.19) to (444.21). Algebra, using
$\log q_j=-t_j$, gives before the high-mass payment

$$
\begin{aligned}
&gd_j(w_j-\ell_j)+\Phi_\theta(\ell_j,q_j)+B_j+C_j
 +(g-1)\ell_j\\
&\hspace{12mm}
 +\frac g\beta[\ell_j\log(q_j/\ell_j)-\ell_jK_j
                         -\log(1+q_j)].
\end{aligned}
\tag{444.22}
$$

The sum of $(g-1)\ell_j$ is $O(ab)=o(a)$. Allocate
$(g/\beta)\ell$ from (444.14) as
$(g/\beta)\sum_{\mathcal C}\ell_j+(g/\beta)\ell_0$.
Since $\log(1+q_j)\le q_j$, the three scalar normalization terms
on each active block satisfy, with $x_j=\ell_j/q_j$,

$$
\frac g\beta[\ell_j\log(q_j/\ell_j)+\ell_j-\log(1+q_j)]
 \ge-\frac g\beta q_j f(x_j),\qquad
f(x)=x\log x-x+1,\quad f(0)=1.
\tag{444.23}
$$

This uses the physical $x_j=\ell_j/q_j$, with no extra rescaling.
The unused high normalization $(g/\beta)\ell_0$ is nonnegative.
Its only discarded remainder is $O(\ell^2/\beta)=o(a)$.
Nonactive partition logarithms remain inside their own exact $R_j$.

Set $\log_+x=\max(0,\log x)$ for $x>0$ and $\log_+0=0$.
Uniformly for $\theta\in[\epsilon,1-\epsilon]$ and $x\ge0$,

$$
f(x)\le C_K(1+\log_+x)
 (x^\theta-1)(x^{1-\theta}-1).
\tag{444.24}
$$

For $0\le x\le1/2$, the product has a positive uniform minimum and
$f$ is bounded, including at zero. On $[1/2,2]$, Taylor's formula
for $f$ and
$\Phi_\theta(x,1)\ge\theta(1-\theta)(x-1)^2/\max(x,1)$
give the comparison. On $[2,\infty)$, the product divided by $x$
has a positive uniform lower bound, and $f(x)\le Cx\log x$.
These three intervals prove (444.24). On active blocks, (444.15) gives
$0\le x_j\le C\beta R=O(\beta^2)$.
Thus the negative term in (444.23) is at most
$O((1+\log\beta)/\beta)\Phi_\theta(\ell_j,q_j)=o(1)\Phi_\theta$.
This absorbs the full normalization loss, including $x_j$ near one,
without any $O(b/\beta)$ allowance.

The remaining $K_j$ term can also be absorbed. For densities $A,D$
with $D\ge e^{-L}I$ and $r\in[\epsilon,1-\epsilon]$,

$$
D(A\Vert D)\le C_K(1+L)[1-\operatorname{Tr}A^rD^{1-r}],
\qquad D(A\Vert D)\le L.
\tag{444.25}
$$

For completeness, diagonalize $A$ and $D$ separately and use weights
$d_v|\langle u,v\rangle|^2$ at $x=a_u/d_v\in[0,e^L]$.
The scalar inequalities
$f(x)\le4(1+L)(\sqrt x-1)^2$ and
$rx+1-r-x^r\ge r(1-r)(\sqrt x-1)^2$
give the first claim by summation; both the weighted mass and weighted
$x$ sum are one. The second follows from $\operatorname{Tr}A\log A\le0$
and $-\log D\le LI$. Singular $A$ causes no difficulty.
If $1/2\le x_j\le2$, either affinity coefficient in $B_j$ is at
least $\ell_j/2$, so $(g/\beta)\ell_jK_j=o(1)B_j$.
Outside this interval $\Phi_\theta(\ell_j,q_j)\ge c_K\ell_j$;
$K_j\le L$ then gives a cost $o(1)\Phi_\theta$.
Consequently the active sum, after including its share of the physical
high term, retains

$$
\sum_{j\in\mathcal C}
 [gd_j(w_j-\ell_j)+\tfrac12\Phi_\theta(\ell_j,q_j)
                         +\tfrac12B_j+C_j]-o(a).
\tag{444.26}
$$

The entire $C_j$ remains available. Every error used here is bounded
by $C(b^2+ab+b^2/\beta)+\mathcal E_{\rm mix}=o(a)$, or is absorbed
with a coefficient tending to zero in a displayed nonnegative debt.

*The actual cap and the nonactive sites.* Along any initial subsequence,
refine so that the finite active set is fixed and each nonactive true
offset $v_j=\beta-t_j$ either tends to zero or is at least a common
$\delta>0$. Call these sets $N_0$ and $N_+$. If $j\in N_+$ and
$d_j\ge1/4$, (444.8) has error $O(a/\beta)=o(a)$.
If $d_j<1/4$, its error is at most
$Ce^{-3\beta/4}[1+(\beta/\delta)^N]=o(a)$.
Thus $R_j\ge cd_jw_j-o(a)$ on $N_+$.
For $j\in N_0$, keep $c_pgd_jw_j$ exactly. Uniform continuity of
positive powers and (444.10) give
$M_j,M'_j=|\langle\xi,J_j^F\xi\rangle|^2+o(1)$.
The literal prefix factor equals
$\operatorname{Tr}D^{1-\theta}P_j^SD^\theta(P_j^S)^*=1$
at every finite parameter, since the prefix string commutes with $D$.
Moreover
$(1-g)/a\to1$, $q_j/a\to0$ and
$(q_j^\theta+q_j^{1-\theta})/a\to1$.
Writing $w_j^\xi=\langle\xi,Q_j^F\xi\rangle$, Cauchy–Schwarz
between the two bit sectors yields

$$
|\langle\xi,J_j^F\xi\rangle|^2\le w_j^\xi(1-w_j^\xi),
\qquad R_j\ge c_pgd_jw_j+c_pa(w_j^\xi)^2-o(a).
\tag{444.27}
$$

Only here are the mixed coefficients divided by $a$ merely bounded;
plain continuity is sufficient. This split uses the true offset itself,
not just $t_j/\beta\to1$, and includes every site at the actual cap.

Combining (444.13), (444.19), (444.26) and (444.27), using spectral
orthogonality to add $H(\rho_H)$ and $H(\rho_L)$, gives

$$
\begin{aligned}
\Delta\ge{}&[1-4\alpha(3+L)]E_S+c\ell_0\\
&+c_p\sum_{j\in\mathcal C}
 [gd_j(w_j-\ell_j)+\tfrac12\Phi_\theta(\ell_j,q_j)
                              +\tfrac12B_j+C_j]\\
&+c\sum_{j\in N_+}d_jw_j
 +c_p\sum_{j\in N_0}[gd_jw_j+a(w_j^\xi)^2]
 -\alpha L_{\rm pin}-o(a).
\end{aligned}
\tag{444.28}
$$

All displayed debts before $-\alpha L_{\rm pin}$ are nonnegative,
and the first coefficient tends to one. This is the retained coercive
bound at the crossover.

*Vanishing normalized offblocks, including a singular limiting prefix.*
Initially (444.18) gives $L_{\rm pin}=O(b)$, hence
$\alpha L_{\rm pin}=O(b/\beta)=O(a)$.
The upper deficit and (444.28) therefore make every nonnegative debt
$O(a)$. We claim that in fact

$$
\frac1\beta L_{\rm pin}=o(a).
\tag{444.29}
$$

On subsequences where $b/a$ is bounded, this follows immediately from
$L_{\rm pin}=O(b)$. On a subsequence with $b/a\to\infty$, set
$M=\rho_L/b$, so $\operatorname{Tr}M\le C$. Pass to a further
subsequence on which $M,D,\theta,q_j/b$ and the unit vectors
$\zeta_j$ converge, writing the limits as
$M_\infty,D_\infty,\theta_*,r_j,\zeta_{j,\infty}$.
The moving ranges are identified by $W_j$; their limiting isometries
and projections are denoted $W_{j,\infty}$ and $\Pi_{j,\infty}$.
Every listed object lies in a compact finite-dimensional set, and the
exponent limits remain strictly between zero and one. The $O(a)$
bounds give

$$
\ell_0/b\to0,\qquad
\Phi_\theta(\ell_j,q_j)/b\to0,\qquad B_j/b\to0,
\qquad C_{j,r}/b\to0.
\tag{444.30}
$$

If $r_j>0$, homogeneity and strict positivity of $\Phi$ off the
diagonal first imply $\ell_j/b\to r_j$. Thus $A_j$ converges to a
density $A_{j,\infty}$. The positive coefficients in $B_j/b$ then
force
$\operatorname{Tr}A_{j,\infty}^{r_*}D_\infty^{1-r_*}=1$
for $r_*\in\{\theta_*,1-\theta_*\}$.
Trace Hölder equality implies $A_{j,\infty}=D_\infty$, including
when $D_\infty$ is singular. One direct equality check uses the second
scalar inequality in the proof of (444.25), summed over eigenbasis
overlaps, to obtain

$$
1-\operatorname{Tr}A^rD^{1-r}
 \ge r(1-r)\|\sqrt A-\sqrt D\|_2^2.
$$

It extends to singular $D$ by continuity. Hence

$$
W_{j,\infty}^*M_\infty W_{j,\infty}=r_jD_\infty.
\tag{444.31}
$$

Homogeneity gives exactly

$$
\frac{C_{j,r}}b
 =(q_j/b)^s\operatorname{Tr}
 [(W_j^*MW_j)^r-W_j^*M^rW_j]D^s.
$$

Continuity of powers for bounded positive matrices and exponents in
a compact interior interval now gives, for $r_*+s_*=1$,

$$
\operatorname{Tr}
 [(r_jD_\infty)^{r_*}
       -W_{j,\infty}^*M_\infty^{r_*}W_{j,\infty}]
 D_\infty^{s_*}=0.
\tag{444.32}
$$

The bracket is positive by compression concavity. Let $u$ be a unit
eigenvector of $D_\infty$ with eigenvalue $d>0$, and put
$\widehat u=W_{j,\infty}u$. Every such vector has positive weight
$d^{s_*}$ in (444.32), so (444.31)–(444.32) give

$$
\langle\widehat u,M_\infty\widehat u\rangle=r_jd,\qquad
\langle\widehat u,M_\infty^{r_*}\widehat u\rangle=(r_jd)^{r_*}.
$$

Strict scalar Jensen for $t^{r_*}$ in the spectral probability law of
$M_\infty$ at $\widehat u$ implies that law is a point mass.
Consequently $M_\infty\widehat u=r_jd\widehat u$.
If $d=0$, positivity and (444.31) instead give
$\|M_\infty^{1/2}\widehat u\|^2=0$, so
$M_\infty\widehat u=0$. Thus every vector in
$\operatorname{ran}\Pi_{j,\infty}$ is mapped into that range;
self-adjointness makes it a reducing range.

If $r_j=0$, the scalar gap in (444.30) gives $\ell_j/b\to0$.
The trace of the corresponding positive compression of $M_\infty$
is zero, so positivity annihilates that whole range and its offblocks.
The same argument applies to $\Pi_{0,\infty}$, since $\ell_0/b\to0$.
We have therefore proved
$M_\infty=\mathcal P_\infty M_\infty$.
Notice that no positive minimum eigenvalue of $D_\infty$ was needed:
positive test weights were used only on its support, and positivity
handled its kernel.

Finally the pinching entropy is continuous after normalization. At each
parameter the matrices $M$ and $\mathcal PM$ have equal trace, and the
exact pinching trace identity gives

$$
\frac{L_{\rm pin}}b
 =\operatorname{Tr}M\log M-
   \operatorname{Tr}(\mathcal PM)\log(\mathcal PM)\longrightarrow0.
\tag{444.33}
$$

The scalar $\log b$ cancels because the traces agree. The function
$x\log x$ is continuous at zero, so (444.33) remains valid at singular
limits. Since $b/(\beta a)\le C_0$, it proves (444.29) on this
subsequence too. Every initial subsequence has a refinement with either
bounded $b/a$ or $b/a\to\infty$, proving (444.29) globally.

*Coercive conclusion and the physical reset.* Reinsert (444.29) into
(444.28). The upper deficit forces

$$
E_S=o(a),\qquad \ell_0=o(a),\qquad
\sum_{j\in\mathcal C}[\Phi_\theta(\ell_j,q_j)+B_j+C_j]=o(a),
\tag{444.34}
$$

and every other retained debt is $o(a)$; also $\Delta\ge-o(a)$.
In particular $w_j^\xi\to0$ on $N_0$. On active sites $w_j=O(b)$.
On $N_+$, the bootstrap gives
$w_j\le C\beta b/\delta\to0$. The trace-norm consequence of
(444.10) gives $w_j-w_j^\xi=o(1)$. A finite sum of the empty-bit
projections then proves $P\to|1\cdots1\rangle\langle1\cdots1|$,
and (444.10) and partial trace give the asserted limit of $\sigma$.
The subsequence argument removes all choices made in the nonactive split.

For the actual thermal reset, prefix Pauli twirling and concavity of
each mixed trace give $H_F\ge0$. Indeed a prefix Pauli changes each
literal prefix factor $P_j^S$ only by a scalar sign, and its mixed
factor on both $I/d_S$ and $D$ is one. The entropy chain rule is exact:

$$
\mathfrak R_S=E_S-\alpha(D_s+I)+H_F.
\tag{444.35}
$$

By (444.6), $E_S=o(a)$ and $T=o(\beta)$ give
$D_s,I=o(\beta a)$ and $\alpha(D_s+I)=o(a)$.
For the information estimate, write $E_S=au$, $u\to0$; after division
by $\beta a$ its upper bound is
$u\log(1/a)/\beta+u\log(1/u)/\beta+O(u/\beta)\to0$,
with the continuous convention at $u=0$.
Thus $\Delta_F\le\Delta+\alpha(D_s+I)=o(a)$.
Apply the already established lower-bound argument, through (444.34),
to this actual reduced family with empty prefix and that valid upper
bound. It gives $\Delta_F\ge-o(a)$, hence $\Delta_F=o(a)$.
Equation (444.35) now yields
$-o(a)\le\mathfrak R_S\le\Delta-\Delta_F=o(a)$ and then
$H_F=o(a)$. This proves (444.4). $\square$

**Corollary 444.2 (true reduced spectral weight and entropy).** Under
Theorem 444.1, the actual fast marginal $\sigma=\rho_F$ has an
eventually simple largest eigenvalue. With
$z=1-\lambda_{\max}(\sigma)$ and $Q=\sum_{j\in F}q_j$,

$$
z=Q+o(\sqrt{ab}),\qquad
S(\sigma)=\sum_{j\in F}t_jq_j+o(\beta\sqrt{ab}).
\tag{444.36}
$$

More precisely,

$$
S(\sigma)=z\log(1/b)+O(b),\qquad
S(\sigma)-\sum_{j\in F}t_jq_j
 =\log(1/b)(z-Q)+O(b).
\tag{444.37}
$$

**Proof.** Use the empty-prefix run on the actual $\sigma$, with
$\Delta_F=o(a)$ just proved. Its bootstrap gives the actual spectral
low mass $z=O(b)$ and an eventually simple top line $P$. Now
$\rho_H=(1-z)P$, $\ell=z$, $D=1$ and $h=L=0$.
Each active compressed block is one dimensional, so $K_j=B_j=0$;
the compression defects $C_j$ can still be nonzero and must be kept
until the pinching argument has been completed.
To display the physical normalization on this run explicitly,

$$
\begin{aligned}
D(\sigma\Vert D_F)
 &=-S(\sigma)+\sum_{j\in F}
 [t_j\operatorname{Tr}\sigma Q_j^F+\log(1+q_j)],\\
\Delta_F&=\alpha S(\sigma)+\sum_{j\in F}R_j^{\rm red},\\
\frac{\Delta_F}{c_p}
 &\ge-\frac g\beta(1-z)\log(1-z)
 +\frac g\beta\left[
 \sum_{j\in\mathcal C}\ell_j\log(1/\ell_j)
 +\ell_0\log(1/\ell_0)-L_{\rm pin}\right]
 +\sum_{j\in F}R_j^{\rm red}/c_p.
\end{aligned}
\tag{444.38}
$$

Here $R_j^{\rm red}$ is exactly (444.7) with $\sigma,J_j^F$.
The last inequality drops only the nonnegative conditional intrinsic
entropy of the remainder; its high term and pinching loss are exact.
The proof of (444.29) applies to this run as well. The scale-$a$
coercivity (444.34), rather than just its scale-$b$ compactness step,
therefore gives

$$
\ell_0=z-\sum_{j\in\mathcal C}\ell_j=o(a),\qquad
\sum_{j\in\mathcal C}\Phi_\theta(\ell_j,q_j)=o(a).
\tag{444.39}
$$

For $x,y\ge0$,

$$
\Phi_\theta(x,y)\ge
 \theta(1-\theta)\frac{(x-y)^2}{\max(x,y)},
\tag{444.40}
$$

where the zero-zero contribution is zero. If $x>y>0$, integrate each
power derivative on $[y,x]$ and bound it below by its value at $x$;
symmetry and continuity give the other cases. Hence Cauchy–Schwarz gives

$$
\left|\sum_{j\in\mathcal C}(\ell_j-q_j)\right|^2
 \le\frac{z+Q}{\theta(1-\theta)}
       \sum_{j\in\mathcal C}\Phi_\theta(\ell_j,q_j)
 \le Cb\sum_{j\in\mathcal C}\Phi_\theta(\ell_j,q_j)=o(ab).
\tag{444.41}
$$

There is no division by a vanishing block mass. Nonactive
$\sum q_j=O(a/\beta)=o(a)$ and $a\le\sqrt{ab}$.
Equations (444.39)–(444.41) prove the claimed estimate for the actual
spectral $z$, without substituting a bit-occupation surrogate.

Every low eigenvalue is at most $Cb$ in fixed dimension. Writing them
as $b$ times bounded nonnegative numbers shows
$S(\sigma)=z\log(1/b)+O(b)$; the top eigenvalue contributes $O(z)$.
Also

$$
\sum_{j\in F}[t_j-\log(1/b)]q_j
 =\sum_{j\in F}q_j\log(b/q_j)=O(b),
$$

since $x\log(1/x)$ is bounded on $[0,1]$. This proves (444.37).
Finally $\log(1/b)=O(\beta)$ and
$b/(\beta\sqrt{ab})=\sqrt R/\beta=O(\beta^{-1/2})\to0$,
which proves the entropy estimate in (444.36). $\square$

The exact Gibbs calibration remains physical: for
$\rho=D\otimes D_F$, every literal signed energy and the full deficit
are zero, while
$1-\lambda_{\max}(D_F)=Q+O(b^2)$ and
$S(D_F)=\sum_Ft_jq_j+O(b+\beta b^2)$.
In particular the fast entropy may be of order $\beta b$ at the
crossover; (444.36) specifies the error, not a vanishing claim at the
smaller entropy scale $\beta a$.

The quantitative regime with unbounded $b/(\beta a)$ remains open in this
argument. Inequality (444.28) identifies the estimate required there,
$L_{\rm pin}=o(\beta a)$ from the retained compression and affinity terms.
The full finite-temperature positivity and associated time condition remain open.

## 追加锚（本行以下为增补区）

## 445. Affinity, Holevo pinching, and a fixed linear extension below the critical slope

This append reads VI §443 and VII §444 at Theory revision
`401f768e02f0efc2d8e9cce8f4e2f06bde0dee94`. It preserves their physical
normalization, literal exchange signs, actual cap and independent slow-prefix
condition. The functional and sharp coefficient remain those attributed there
to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*, Remark 3.15, (3.54)–(3.55),
[arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1).
The extension proved here is repo-derived from those sections and the supplied
`wu-affinity-pinching.txt`; it does not assert a new literature search or Lean
verification. The additional ingredients are finite-dimensional Schatten
Hölder, operator monotonicity of powers in $[0,1]$, and data processing for
Holevo information. Their applications, including the normalization and
singular cases, are given below.

**Lemma 445.1 (floor-free logarithmic pinching from combined defects).**
Fix a finite-dimensional Hilbert space, an orthogonal resolution
$I=\sum_{j=0}^n\Pi_j$, and its pinching $\mathcal P$. Let $M\ge0$,
$A_j=\Pi_jM\Pi_j$, $m_j=\operatorname{Tr}A_j$, and let $D_j$ be any
density on $\operatorname{ran}\Pi_j$ for $j\ge1$, with no lower spectral
bound. Zero projection ranges may be omitted. Choose
$r+s=1$, $1/2\le r\le1-\epsilon$, $s\ge\epsilon>0$, and $u_j\ge0$.
On each nonresidual range define

$$
\begin{aligned}
W_j&=\Pi_jM^r\Pi_j,\\
\mathcal B_{j,r}&=u_j^s[m_j^r-\operatorname{Tr}D_j^s A_j^r],\\
\mathcal C_{j,r}&=u_j^s\operatorname{Tr}D_j^s(A_j^r-W_j),\\
\Phi_r(x,y)&=(x^r-y^r)(x^s-y^s),\\
t&=m_0+\sum_{j=1}^n
 [\Phi_r(m_j,u_j)+\mathcal B_{j,r}+\mathcal C_{j,r}].
\end{aligned}
\tag{445.1}
$$

All these debts are nonnegative. Powers and products at zero have their
continuous values. For fixed dimension and $\epsilon$, there is a constant
$C$ such that

$$
\begin{aligned}
\operatorname{Tr}M-\operatorname{Tr}M^r(\mathcal PM)^s&\le Ct,\\
\operatorname{Tr}M-\operatorname{Tr}\sqrt M\sqrt{\mathcal PM}&\le Ct.
\end{aligned}
\tag{445.2}
$$

If $\operatorname{Tr}M\le C_0 b$ for $b>0$, then, with constants also
depending on $C_0$,

$$
0\le D(M\Vert\mathcal PM)
\le C F_b(t),\qquad
F_b(t)=t[1+\log_+(b/t)],\quad F_b(0)=0.
\tag{445.3}
$$

Here the relative entropy is for equal-trace, possibly subnormalized
matrices and $\log_+x=\max(0,\log x)$. The case of one nonzero pinching
range is trivial. The conclusion also holds if $t$ is enlarged by other
nonnegative debts, in particular by the second original mixed-power debts.

**Proof.** Compression concavity gives $0\le W_j\le A_j^r$.
Schatten Hölder gives $\operatorname{Tr}D_j^s A_j^r\le m_j^r$;
thus both $\mathcal B$ and $\mathcal C$ are nonnegative. Write
$N_j=W_j^{1/r}$. Since $s/r\in[0,1]$, operator monotonicity gives

$$
A_j^s=(A_j^r)^{s/r}\ge W_j^{s/r},\qquad
\operatorname{Tr}N_j\le\operatorname{Tr}A_j^sW_j\le m_j.
\tag{445.4}
$$

The first trace inequality follows by multiplying the operator inequality
by $W_j\ge0$ and taking trace. It does not assume that $A_j$ and $W_j$
commute, and does not claim the generally unavailable inequality $N_j\le A_j$.
Set $d_j=m_j-\operatorname{Tr}A_j^sW_j\in[0,m_j]$. Hölder and the tangent
inequality for the concave function $x^r$, with $m_j>0$, imply

$$
\begin{aligned}
\mathcal B_{j,r}+\mathcal C_{j,r}
 &=u_j^s[m_j^r-\operatorname{Tr}D_j^sW_j]\\
 &\ge u_j^s[m_j^r-(\operatorname{Tr}N_j)^r]\\
 &\ge r(u_j/m_j)^s[m_j-\operatorname{Tr}N_j]
 \ge r(u_j/m_j)^s d_j.
\end{aligned}
\tag{445.5}
$$

If $u_j\ge m_j/2$, the final coefficient is bounded below uniformly.
If $u_j<m_j/2$, then

$$
\Phi_r(m_j,u_j)
=m_j[1-(u_j/m_j)^r][1-(u_j/m_j)^s]
\ge (1-2^{-\epsilon})^2m_j\ge(1-2^{-\epsilon})^2d_j.
$$

If $m_j=0$, positivity annihilates the range $\Pi_j$ and its offblocks,
so $d_j=0$ without division. The residual $d_0$ is between zero and $m_0$.
The block trace identity now proves the first line of (445.2):

$$
\operatorname{Tr}M-\operatorname{Tr}M^r(\mathcal PM)^s=\sum_{j=0}^n d_j.
\tag{445.6}
$$

For positive scalars, continuity at zero and weighted AM–GM show

$$
rx+sy-x^ry^s\ge rs(\sqrt x-\sqrt y)^2.
\tag{445.7}
$$

For example after setting $y=1$, the difference between the two sides
is $(r\sqrt x+s)^2-x^r\ge0$. Expand $M$ and $\mathcal PM$ in their
separate eigenbases and sum with squared overlap weights. Their traces
are equal, so (445.7) gives

$$
\operatorname{Tr}M-\operatorname{Tr}M^r(\mathcal PM)^s
\ge 2rs[\operatorname{Tr}M-\operatorname{Tr}\sqrt M\sqrt{\mathcal PM}].
\tag{445.8}
$$

This proves the second line, with no reference density in the constant.

Here is the entropy step, independently of (445.4)–(445.8). Suppose first
that $\rho$ is a density and $\sigma=\mathcal P\rho$, with $m\ge2$
nonzero pinching ranges. Let $\omega=e^{2\pi i/m}$ and
$U_z=\sum_{j=0}^{m-1}\omega^{zj}\Pi_j$. Then
$\sigma=m^{-1}\sum_z U_z\rho U_z^*$ exactly. Purify
$\rho_z=U_z\rho U_z^*$ by the unit vectors
$\psi_z=\operatorname{vec}\sqrt{\rho_z}$ and put
$\phi=\operatorname{vec}\sqrt\sigma$. Since every $U_z$ commutes with
$\sigma$, every overlap is the same real number

$$
\langle\phi,\psi_z\rangle
=q:=\operatorname{Tr}\sqrt\rho\sqrt\sigma\in[0,1].
$$

The average $\Omega=m^{-1}\sum_z|\psi_z\rangle\langle\psi_z|$ has rank
at most $m$ and largest eigenvalue at least
$\langle\phi,\Omega\phi\rangle=q^2$. Partial trace and Holevo data
processing give

$$
D(\rho\Vert\sigma)=S(\sigma)-S(\rho)
\le S(\Omega).
\tag{445.9}
$$

Indeed the input pure-state ensemble has Holevo information $S(\Omega)$;
the output ensemble consists of the $\rho_z$, all with entropy $S(\rho)$
and average $\sigma$. If $\delta=1-q^2\le1-1/m$, the maximal entropy
with this largest-eigenvalue bound and rank at most $m$ is at most
$h_2(\delta)+\delta\log(m-1)$. For larger $\delta$ use $\log m$.
Both branches imply

$$
D(\rho\Vert\mathcal P\rho)
\le C_m(1-q)[1+\log_+(1/(1-q))].
\tag{445.10}
$$

For subnormalized $M$ let $v=\operatorname{Tr}M$. If $v=0$ then $M=0$.
Otherwise set $\rho=M/v$ and $\sigma=\mathcal PM/v$. Equal traces cancel
the scalar logarithm exactly:

$$
D(M\Vert\mathcal PM)
=vD(\rho\Vert\sigma),\qquad
v(1-q)=\operatorname{Tr}M-\operatorname{Tr}\sqrt M\sqrt{\mathcal PM}.
\tag{445.11}
$$

Thus (445.10) is at most
$C d[1+\log_+(v/d)]$, where $d=v(1-q)$. Using $v\le C_0b$ and
$d\le Ct$ proves (445.3): the function $x[1+\log_+(b/x)]$ is
nondecreasing on $[0,\infty)$, and constant factors in its arguments
are absorbed into $C$. It is continuous at zero. $\square$

**Theorem 445.2 (true signed prefix reset in a fixed linear subcritical band).**
Fix finite qubit dimensions and $K\Subset(1,\infty)$. There exists
$\kappa_*>0$, depending only on these data, with the following property.
Choose any fixed $0<\kappa\le\kappa_*$ and any fixed finite $C_b\ge1$.
Use ordinary trace, natural logarithms, an initial physical prefix
$S=\{1,\ldots,k\}$ and a nonempty suffix $F$. Write
$d_S=2^k$ and $d_F=2^{|F|}$ for their Hilbert-space dimensions, and use
all literal signed jumps

$$
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_i=\left(\prod_{l<i:\,\varepsilon_{li}=-1}Z_l\right)e_i,\quad
Q_i=J_iJ_i^*,\quad \varepsilon_{li}\in\{-1,1\}.
\tag{445.12}
$$

Let $p\in K$, $\theta=1/p$, $\mu=\min(\theta,1-\theta)$ and
$c_p=[2\theta(1-\theta)]^{-1}$. Suppose

$$
\begin{gathered}
0\le t_i\le T=o(\beta)\quad(i\in S),\qquad
0\le t_j\le\beta\quad(j\in F),\qquad
\beta=\max_{j\in F}t_j\longrightarrow\infty,\\
q_i=e^{-t_i},\quad d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t}),\quad
D=\bigotimes_{i\in S}d_{t_i},\quad D_F=\bigotimes_{j\in F}d_{t_j},\\
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\qquad
b=\max\{a,\max_{j\in F}q_j\},\qquad R=b/a\le C_be^{\kappa\beta},\\
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\qquad \alpha=\frac{c_pg}{\beta}.
\end{gathered}
\tag{445.13}
$$

The empty prefix is allowed, with $D=1$. The condition on $b$ is,
up to a bounded additive shift, exactly
$t_{\min}:=\min_Ft_j\ge(\mu-\kappa)\beta-O(1)$, and imposes no further
relation on $T=o(\beta)$. At every finite parameter retain exactly

$$
\begin{aligned}
w_i&=\operatorname{Tr}\rho Q_i,\\
M_i&=\operatorname{Tr}(\rho^{1-\theta}J_i\rho^\theta J_i^*),\quad
M'_i=\operatorname{Tr}(\rho^\theta J_i\rho^{1-\theta}J_i^*),\\
E_i(\rho)&=\frac{c_p}{1+q_i}
 [w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M'_i],\\
E_S&=\sum_{i\in S}E_i(\rho),\qquad
\Delta=\sum_iE_i(\rho)-\alpha D(\rho\Vert D\otimes D_F).
\end{aligned}
\tag{445.14}
$$

For the literal factorization $J_j=P_j^S\otimes J_j^F$, define
$\Delta_F(\sigma)=\sum_{j\in F}E_j^F(\sigma)-\alpha D(\sigma\Vert D_F)$
using $J_j^F$ and precisely the same $\beta,g,\alpha$. If a sequential
family of densities, of any rank, satisfies $\Delta\le\eta_\beta a$ with
$\eta_\beta\to0$, then its actual marginal $\sigma=\rho_F$ and actual
thermal reset $T_S\rho=D\otimes\sigma$ obey

$$
\begin{gathered}
E_S=o(a),\qquad D_s:=D(\rho_S\Vert D)=o(\beta a),\qquad
I:=I(S:F)_\rho=o(\beta a),\\
H_F:=\sum_{j\in F}[E_j(\rho)-E_j(T_S\rho)]=o(a),\\
\Delta=o(a),\qquad \Delta_F(\sigma)=o(a),\qquad
\mathfrak R_S:=\Delta-\Delta_F(\sigma)=o(a),\\
\sigma\longrightarrow|1\cdots1\rangle\langle1\cdots1|
\quad\text{in trace norm}.
\end{gathered}
\tag{445.15}
$$

The conclusions are sequentially uniform for the fixed dimensions, $K$,
$C_b$, and $\kappa\le\kappa_*$, all exchange signs and all ranks.

**Proof.** Choose $0<\epsilon\le1/2$ such that
$\theta,1-\theta,\mu\ge\epsilon$ on $K$. Write
$A_\beta=ae^{\mu\beta}\in[1,2]$ and
$L=\|\log D\|\le k(T+\log2)=o(\beta)$. Initially require
$\kappa_*\le\epsilon^2/16$; we will decrease it twice, using only
fixed-dimensional constants. The bounded-shift assertion follows directly
from

$$
q_{\max}\le C_b A_\beta e^{-(\mu-\kappa)\beta},\qquad
b\le2C_b e^{-(\mu-\kappa)\beta}.
\tag{445.16}
$$

Conversely $t_{\min}\ge(\mu-\kappa)\beta-B$ implies
$b/a\le\max(1,e^B)e^{\kappa\beta}$. In particular

$$
\log(1/b)\ge(\mu-\kappa)\beta-\log(2C_b),\quad
\log(1/b)\le\mu\beta,\quad be^L\to0,\quad \beta b\to0.
\tag{445.17}
$$

We explicitly audit the exponentially amplified errors. For any fixed
$\nu>0$,

$$
\frac{b^{1+\nu}}a
\le C_\nu\exp\{[\kappa(1+\nu)-\nu\mu]\beta\}.
\tag{445.18}
$$

For $\nu=\epsilon/2,\epsilon,1$ the bracket is strictly negative,
uniformly: $\kappa_*\le\epsilon^2/16$ gives respectively at most
$-\epsilon^2/4$, $-\epsilon^2/2$, and $-\epsilon/2$.
These conservative margins suffice; no value is claimed optimal.
Consequently

$$
\begin{gathered}
b^2+ab+b^2/\beta=o(a),\\
\mathcal E_{\rm mix}:=
C[e^{(1-\epsilon)L}b^{1+\epsilon}+b^{1+\epsilon/2}]=o(a),\\
(1+\beta)b^2=o(\beta a),\qquad
b^2=o(\sqrt{ab}).
\end{gathered}
\tag{445.19}
$$

For the last claim, $b^4/(ab)=b^3/a\le
C\exp\{(3\kappa-2\mu)\beta\}\to0$. The $L$ factor in the mixed
error contributes only $o(\beta)$ to its logarithm, and therefore cannot
cancel the strict margins in (445.18). We will never regard $b/\beta$
as $o(a)$.

Use the auxiliary-uniform signed prefix estimates (444.6), originally
proved in VI §§441–443. For clarity the exact objects and estimates are

$$
\begin{gathered}
X=\sqrt\rho,\quad G=\sqrt D,\quad
V=\operatorname{Tr}_S[(G\otimes I)X]\ge0,\quad Y=G\otimes V,\\
h=\|X-Y\|_2^2,\quad b_0=\operatorname{Tr}V^2=1-h,\quad
\tau=V^2/b_0,\quad
H(A)=\operatorname{Tr}A[\log A-\log(D\otimes I)],\\
h\le E_S,\qquad
H(\rho)\le b_0\log b_0-b_0S(\tau)+(3+L)h,\\
D_s\le C(1+T)E_S,\qquad
I\le h_2(h)+h\log(d_S^2-1)
 \le E_S[\log(1/E_S)+C]\quad(E_S\to0).
\end{gathered}
\tag{445.20}
$$

The products with $\tau$ vanish if $b_0=0$; when the prefix is empty
$h=D_s=I=0$ and $\tau=\rho$. These inputs include every sign and an
arbitrary auxiliary suffix and make no assumption on $R$.

Put $v_j=\beta-t_j$, $d_j=v_j/\beta$. Direct expansion of (445.14) gives
the exact signed physical identity

$$
\begin{aligned}
\Delta&=E_S-\alpha H(\rho)+\sum_{j\in F}R_j,\\
R_j/c_p&=\left[gd_j+1-g-\frac{2q_j}{1+q_j}\right]w_j
 +\frac{q_j}{1+q_j}-\frac g\beta\log(1+q_j)
 -\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\\
1-g&=\frac{a-2e^{-\beta}}{1-e^{-\beta}}\ge0.
\end{aligned}
\tag{445.21}
$$

Both directed mixed powers, their original coefficients, the partition
logarithm and the actual cap are retained. The scalar Young estimate
(444.8) reads $R_j\ge cd_jw_j-Cq_j(1+d_j^{-N})$ for $d_j>0$,
with $N$ uniform on $K$. For $d_j\ge1/4$ its error is $O(b)$.
For $v_j\ge1$ and $d_j<1/4$, it is at most
$Ce^{-3\beta/4}(1+\beta^N)=o(a)$, because $\mu\le1/2$.
For $v_j\le1$, (445.21) instead gives
$R_j=c_pgd_jw_j+O(a)$. Combining these with (445.20),
$\alpha(3+L)=o(1)$ and the upper deficit gives exactly the old bootstrap

$$
E_S+h=O(b),\quad S(\tau)=O(\beta b),\quad
\sum_{j\in F}d_jw_j=O(b).
\tag{445.22}
$$

Here $S(\tau)\ge-\log\lambda_{\max}(\tau)$ first gives convergence
to zero. Then $z_\tau\le C\beta b$ and
$S(\tau)\ge z_\tau\log(1/z_\tau)$, together with (445.17), give
$z_\tau=O(b)$. If $P=|\xi\rangle\langle\xi|$ is the simple top line
of $\tau$, and $v$ the top eigenvalue of $V$, then

$$
v\to1,\quad \|V-vP\|_2^2=O(b),\quad
\|X-G\otimes P\|_2=O(\sqrt b).
\tag{445.23}
$$

Split the actual spectrum after its largest $d_S$ eigenvalues, writing
$\rho=\rho_H+\rho_L$, $X_H=\sqrt{\rho_H}$ and
$\ell=\operatorname{Tr}\rho_L$. Rank approximation and Weyl give $\ell\le Cb$, $\|\rho_L\|\le Cb$ and
$\lambda_{d_S}(\rho)\ge e^{-L}/9$. In view of $be^L\to0$ the
common root cutoff $e^{-L/2}/6$ separates the high and low spectra of
both $X$ and $Y$. Their cutoff divided differences are at most $2$.
Thus (444.12)–(444.14) still give

$$
\begin{aligned}
\|X_H-G\otimes vP\|_2^2&\le4h,\\
H(\rho_H)&\le4(3+L)h+(1-\ell)\log(1-\ell),\\
-\frac g\beta(1-\ell)\log(1-\ell)
&\ge\frac g\beta\ell-C\frac{\ell^2}\beta.
\end{aligned}
\tag{445.24}
$$

The high estimate applies (445.20) to the normalized high density and
then scales back. Its last remainder is $o(a)$ by (445.19); the
linear $g\ell/\beta$ is not discarded.

Choose exactly the active set of §444,
$\mathcal C=\{j\in F:t_j\le\mu\beta+\log\beta\}$.
It obeys $d_j\ge1/3$, $w_j=O(b)$ and
$a/(2\beta)\le q_j\le b$ eventually. Nonactive sites have
$q_j\le a/\beta$. Project $\xi$ onto its occupied active bits and
normalize to obtain $\widetilde\xi$, with
$\|\widetilde\xi-\xi\|=O(\sqrt b)$. Let

$$
\begin{gathered}
\zeta_j=J_j^F\widetilde\xi,\quad W_ju=u\otimes\zeta_j,\quad
\Pi_j=W_jW_j^*,\quad \Pi_0=I-\sum_{j\in\mathcal C}\Pi_j,\\
H_j=W_j^*\rho_LW_j,\quad \ell_j=\operatorname{Tr}H_j,\quad
\ell_0=\ell-\sum_{j\in\mathcal C}\ell_j,\quad
A_j=H_j/\ell_j\ (\ell_j>0),\quad K_j=D(A_j\Vert D),\\
\mathcal A_{j,r}=\operatorname{Tr}A_j^rD^{1-r},\quad
B_j=q_j^\theta\ell_j^{1-\theta}(1-\mathcal A_{j,1-\theta})
 +q_j^{1-\theta}\ell_j^\theta(1-\mathcal A_{j,\theta}),\\
C_{j,r}=q_j^s\operatorname{Tr}
 [H_j^r-W_j^*\rho_L^rW_j]D^s\quad(r+s=1),\quad
C_j=C_{j,\theta}+C_{j,1-\theta},\\
\mathcal P A=\sum_{j\in\mathcal C\cup\{0\}}\Pi_jA\Pi_j,\quad
L_{\rm pin}=D(\rho_L\Vert\mathcal P\rho_L),\quad
\mathcal T=\ell_0+\sum_{j\in\mathcal C}
 [\Phi_\theta(\ell_j,q_j)+B_j+C_j].
\end{gathered}
\tag{445.25}
$$

Take $A_j=D$ at $\ell_j=0$. The $\zeta_j$ are exactly orthonormal,
since each has just its own active bit empty. Literal sign strings are
diagonal on all other bits. Thus $0\le\ell_j\le w_j$, $\ell_0\ge0$,
and every debt in $\mathcal T$ is nonnegative. At $\theta=1/2$ the two
identical terms represent the two physical mixed traces and are both
retained. The pinching commutes with $\log(D\otimes I)$, giving the
exact identity $H(\rho_L)=H(\mathcal P\rho_L)+L_{\rm pin}$.

We check the only replacements in the active mixed traces. Splitting
both powers into high and low terms, the high-empty contribution before
the coefficient $q_j^s$ is at most $Ce^{sL}w_j$, using
$\rho_H^r\le9^se^{sL}\rho_H$ and $\rho^s\le I$; the low-low term
is at most $\ell$. The remaining low-high reference satisfies

$$
\|J_j\rho_H^sJ_j^*-W_jD^sW_j^*\|\le Cb^{s/2}.
$$

This uses operator Hölder continuity and
$\|\rho_H-D\otimes|\widetilde\xi\rangle\langle\widetilde\xi|\|
\le C\sqrt b$. The prefix sign commutes with $D$, so its reference
factor is exactly $D^s$. Since $\operatorname{Tr}\rho_L^r\le Cb^r$,
we obtain with the correct original coefficient

$$
q_j^s\operatorname{Tr}(\rho^rJ_j\rho^sJ_j^*)
\le q_j^s\ell_j^r\mathcal A_{j,r}-C_{j,r}
 +C[e^{sL}b^{1+s}+b^{1+s/2}].
\tag{445.26}
$$

Both errors are bounded by $\mathcal E_{\rm mix}=o(a)$ in (445.19).
This argument uses no inverse power of $D$.

The rest of the scalar cancellation can be recorded exactly. Remove
denominators only from negative mixed terms in (445.21), discard
$(1-g)w_j\ge0$, and bound the remaining denominator errors by $Cb^2$.
The active block entropy is $\ell_j\log\ell_j+\ell_jK_j$.
After adding it to the field and adding the share $g\ell_j/\beta$
of the high-mass normalization (445.24), the lower bound for that active
block, divided by $c_p$, is

$$
\begin{aligned}
&gd_j(w_j-\ell_j)+\Phi_\theta(\ell_j,q_j)+B_j+C_j+(g-1)\ell_j\\
&\quad+\frac g\beta
 [\ell_j\log(q_j/\ell_j)+\ell_j-\log(1+q_j)-\ell_jK_j]\\
&\ge gd_j(w_j-\ell_j)+\Phi_\theta(\ell_j,q_j)+B_j+C_j
 -\frac g\beta q_jf(\ell_j/q_j)
 -\frac g\beta\ell_jK_j-O(ab),
\end{aligned}
\tag{445.27}
$$

where $f(x)=x\log x-x+1$, $f(0)=1$. The displayed inequality uses
$\log(1+q_j)\le q_j$, with no $O(b/\beta)$ loss.
Uniformly on the compact exponents, (444.24) gives

$$
q_j f(\ell_j/q_j)
\le C_K[1+\log_+(\ell_j/q_j)]\Phi_\theta(\ell_j,q_j).
\tag{445.28}
$$

Because $\ell_j\le Cb$ and $q_j\ge a/(2\beta)$,
$\log_+(\ell_j/q_j)\le\kappa\beta+O(\log\beta+1)$.
Hence this loss costs at most
$[C_K\kappa+o(1)]\Phi_\theta$. Decrease $\kappa_*$ so it is at most
one quarter of that scalar debt. For the remaining $K_j$ term use the
exact estimate (444.25),
$K_j\le C_K(1+L)(1-\mathcal A_{j,r})$ and $K_j\le L$.
When $\ell_j/q_j\in[1/2,2]$, the coefficient of either affinity loss
is at least $\ell_j/2$, so its cost is $o(1)B_j$.
Outside this interval $\Phi_\theta(\ell_j,q_j)\ge c_K\ell_j$, so its
cost is $o(1)\Phi_\theta$. Thus eventually at least one half of both
$\Phi_\theta$ and $B_j$, and all of $C_j$, remain.

The residual low block pays at least $c\ell_0$ because
$\log(1/\ell_0)-L\ge(\mu-\kappa)\beta-o(\beta)-O(1)$.
Its share $g\ell_0/\beta$ of the high normalization is nonnegative.
The constant $c>0$ can be fixed uniformly for
$\kappa\le\epsilon^2/16$. The only negative pinching contribution
is the exact $-\alpha L_{\rm pin}$.

For completeness, the nonactive and actual-cap arguments have not lost
uniformity. Along a refinement of any subsequence, every true offset
$v_j=\beta-t_j$ on the nonactive set either tends to zero ($N_0$) or
stays above a common $\delta>0$ ($N_+$). On $N_+$ the Young errors are
$O(a/\beta)$ if $d_j\ge1/4$, and otherwise at most
$Ce^{-3\beta/4}[1+(\beta/\delta)^N]=o(a)$. Thus
$R_j\ge cd_jw_j-o(a)$. On $N_0$ keep $gd_jw_j$ exactly.
Equation (445.23) and uniform power continuity give
$M_j,M'_j=|\langle\xi,J_j^F\xi\rangle|^2+o(1)$. The prefix factor
at every finite parameter is literally
$\operatorname{Tr}D^{1-\theta}P_j^SD^\theta(P_j^S)^*=1$.
Moreover $(1-g)/a\to1$, $q_j/a\to0$, and
$(q_j^\theta+q_j^{1-\theta})/a\to1$ since $v_j\to0$.
Cauchy–Schwarz in the two bit sectors yields

$$
R_j\ge c_pgd_jw_j+c_pa(w_j^\xi)^2-o(a),\qquad
w_j^\xi=\langle\xi,Q_j^F\xi\rangle.
\tag{445.29}
$$

All mixed coefficients divided by $a$ in this branch are bounded, so
plain power continuity suffices. This is an argument about the true
offset, and includes every site with $t_j=\beta$.

Spectral orthogonality adds the high and low $H$ exactly. The preceding
estimates, with (445.19), give constants $c_*,C_*>0$, depending only on
the fixed dimensions and $K$, such that

$$
\begin{aligned}
\Delta\ge{}&c_*[E_S+\mathcal T]
 +c_*\sum_{j\in\mathcal C}d_j(w_j-\ell_j)
 +c_*\sum_{j\in N_+}d_jw_j\\
&+c_*\sum_{j\in N_0}[d_jw_j+a(w_j^\xi)^2]
 -\frac{C_*}{\beta}L_{\rm pin}-o(a).
\end{aligned}
\tag{445.30}
$$

The coefficient of $E_S$ before taking this uniform constant is
$1-4\alpha(3+L)\to1$. All errors not absorbed into debts are bounded
by $C(b^2+ab+b^2/\beta)+\mathcal E_{\rm mix}$ or the just verified
nonactive $o(a)$ errors. In particular, no assumption
$b=O(\beta a)$ entered (445.30).

Apply Lemma 445.1 to $M=\rho_L$, $u_j=q_j$, $D_j=D$, choosing
$r=\max(\theta,1-\theta)\ge1/2$. The actual $B_j$ and $C_j$ contain
the selected power with precisely its coefficient $q_j^{1-r}$; their
other terms are nonnegative. Since $\Phi_r=\Phi_\theta$,
$\operatorname{Tr}M\le Cb$ and (445.25) is the enlarged combined debt,

$$
L_{\rm pin}\le C F_b(\mathcal T).
\tag{445.31}
$$

There is a direct absorption that also covers arbitrarily small debts.
For every $t\ge0$, since $R=b/a\ge1$,

$$
\begin{aligned}
\log_+(b/t)&\le\log R+\log_+(a/t),\\
\frac{F_b(t)}\beta
&\le\left(\kappa+\frac{1+\log C_b}\beta\right)t
 +\frac{a}{e\beta}.
\end{aligned}
\tag{445.32}
$$

The last line uses $t\log_+(a/t)\le a/e$, including $t=0$ by
continuity. Decrease $\kappa_*$ once more so that the constant multiplying
$\kappa\mathcal T$ after (445.31) is at most $c_*/4$.
For all sufficiently large $\beta$ the $O(1/\beta)\mathcal T$ part
costs at most another $c_*/4$. Equations (445.30)–(445.32) and the
upper deficit therefore force

$$
E_S=o(a),\quad \mathcal T=o(a),\quad
L_{\rm pin}=o(\beta a),\quad \Delta=o(a),
\tag{445.33}
$$

and every other displayed nonnegative debt in (445.30) is $o(a)$.
This choice of $\kappa_*>0$ depends only on fixed constants, not on
$T$, $\beta$, signs, ranks or the bounded shift $C_b$.

On active sites $w_j=O(b)\to0$. On $N_+$ the bootstrap gives
$w_j\le C\beta b/\delta\to0$; on $N_0$, (445.33) forces
$w_j^\xi\to0$. Also $w_j-w_j^\xi=o(1)$ by (445.23). The sum of the
empty-bit projections proves $P\to|1\cdots1\rangle\langle1\cdots1|$,
and (445.23) and partial trace give the limit of the actual $\sigma$.
Every initial subsequence has the refinement used above, so these
conclusions are global.

It remains to identify the true reset, rather than a surrogate product.
Prefix Pauli twirling and concavity of each directed mixed trace give
$H_F\ge0$. Each prefix Pauli conjugates $P_j^S$ only by a scalar sign;
its mixed factor on both $I/d_S$ and $D$ is one, so the twirled fast
energy equals the fast energy of $D\otimes\sigma$ with the literal
reduced jumps. The exact entropy chain rule is

$$
\mathfrak R_S=E_S-\alpha(D_s+I)+H_F.
\tag{445.34}
$$

By (445.20), $E_S=o(a)$ and the independent $T=o(\beta)$ give
$D_s=o(\beta a)$. For information, writing $E_S=au$, $u\to0$, gives
$I/(\beta a)\le u\log(1/a)/\beta+u\log(1/u)/\beta+O(u/\beta)\to0$.
Consequently $\Delta_F\le\Delta+\alpha(D_s+I)=o(a)$.
Rerun the already established lower-bound argument through (445.33) on
this actual $\sigma$ with empty prefix and the same physical
$\beta,g,\alpha,D_F$. It gives $\Delta_F\ge-o(a)$ and thus
$\Delta_F=o(a)$. Equation (445.34) now gives
$\mathfrak R_S=o(a)$ and $H_F=o(a)$. This proves (445.15). $\square$

**Corollary 445.3 (actual reduced low weight and entropy relative to the true Gibbs entropy).**
Under Theorem 445.2, the actual $\sigma=\rho_F$ has an eventually simple
top eigenvalue. Put $z=1-\lambda_{\max}(\sigma)$,
$Q=\sum_{j\in F}q_j$, and
$z_F=1-\lambda_{\max}(D_F)=1-\prod_{j\in F}(1+q_j)^{-1}$. Then

$$
z=Q+o(\sqrt{ab})=z_F+o(\sqrt{ab}),\qquad
S(\sigma)=S(D_F)+o(\beta\sqrt{ab}).
\tag{445.35}
$$

The reference entropy in this statement is the exact value

$$
S(D_F)=\sum_{j\in F}
 \left[\frac{t_jq_j}{1+q_j}+\log(1+q_j)\right].
\tag{445.36}
$$

**Proof.** Use the empty-prefix rerun on $\sigma$ from the theorem.
Its actual spectral split is $\sigma_H=(1-z)P$, $\sigma_L=M$,
with $z=O(b)$, $D=1$ and $h=L=0$. The active pinching ranges are now
one dimensional; their masses are the actual compressions $\ell_j$.
Equation (445.33) gives

$$
\ell_0=z-\sum_{j\in\mathcal C}\ell_j=o(a),\quad
\sum_{j\in\mathcal C}\Phi_\theta(\ell_j,q_j)=o(a),\quad
L_{\rm pin}=o(\beta a).
\tag{445.37}
$$

The density-affinity terms vanish on these one-dimensional ranges, but
the compression defects must still be retained in deriving (445.37).
The elementary derivative bound, including its continuous zero cases, is

$$
\Phi_\theta(x,y)\ge\theta(1-\theta)
 \frac{(x-y)^2}{\max(x,y)}.
$$

Cauchy–Schwarz therefore gives both the unweighted and temperature-weighted
estimates without dividing by any block mass:

$$
\begin{aligned}
\sum_{j\in\mathcal C}|\ell_j-q_j|
 &\le\left[C(z+Q)\sum_{j\in\mathcal C}
                \Phi_\theta(\ell_j,q_j)\right]^{1/2}
 =o(\sqrt{ab}),\\
\left|\sum_{j\in\mathcal C}t_j(\ell_j-q_j)\right|
 &\le\beta\sum_{j\in\mathcal C}|\ell_j-q_j|
 =o(\beta\sqrt{ab}).
\end{aligned}
\tag{445.38}
$$

Since $\sum_{F\setminus\mathcal C}q_j=O(a/\beta)=o(a)$ and
$a\le\sqrt{ab}$, (445.37)–(445.38) prove $z=Q+o(\sqrt{ab})$.
Also $z_F=Q+O(b^2)$, and (445.19) proves the comparison to $z_F$.

For entropy one must preserve more than the rough $O(b)$ error from
(444.37). Let $M_0=\Pi_0M\Pi_0$, of trace $\ell_0$, and use
$S(M_0)=-\operatorname{Tr}M_0\log M_0$ without normalization.
The exact pinching identity, spectral orthogonality and the scalar
identity defining $f$ give

$$
\begin{aligned}
S(\sigma)
&=-(1-z)\log(1-z)
 +\sum_{j\in\mathcal C}\ell_j\log(1/\ell_j)
 +S(M_0)-L_{\rm pin}\\
&=\sum_{j\in\mathcal C}
 [t_j\ell_j+q_j-q_jf(\ell_j/q_j)]
 +\ell_0+S(M_0)-L_{\rm pin}+O(b^2).
\end{aligned}
\tag{445.39}
$$

Indeed $-(1-z)\log(1-z)=z+O(z^2)$ and
$q_j-q_jf(\ell_j/q_j)=\ell_j-\ell_j\log(\ell_j/q_j)$.
This is the same high-mass normalization retained in (445.27).
By (445.28), $\ell_j\le Cb$, $q_j\ge a/(2\beta)$ and (445.37),

$$
\sum_{j\in\mathcal C}q_jf(\ell_j/q_j)
 \le C[1+\log(C\beta R)]\sum_{j\in\mathcal C}
                   \Phi_\theta(\ell_j,q_j)
 =o(\beta a).
\tag{445.40}
$$

In fixed dimension $d_F$, for sufficiently large $\beta$,
$0\le S(M_0)\le\ell_0\log(d_F/\ell_0)$.
Writing $\ell_0=au$, $u\to0$, and using $\log(1/a)=O(\beta)$ gives
$\ell_0+S(M_0)=o(\beta a)$, including $\ell_0=0$ by continuity.
The pinching loss is $o(\beta a)$ by (445.37).
The exact Gibbs formula (445.36) satisfies

$$
S(D_F)=\sum_{j\in F}(t_jq_j+q_j)+O((1+\beta)b^2).
\tag{445.41}
$$

This remainder is $o(\beta a)$ by (445.19), and nonactive Gibbs terms
sum to $O(a)=o(\beta a)$. Subtract (445.41) from (445.39) and use
(445.38)–(445.40), together with $\beta a\le\beta\sqrt{ab}$.
This proves the true entropy comparison in (445.35). $\square$

The rough identity $S(\sigma)-\sum_Ft_jq_j
=\log(1/b)(z-Q)+O(b)$ remains valid in finite dimension, but in the
present band $b/(\beta\sqrt{ab})=\sqrt R/\beta$ need not tend to zero.
Thus replacing $S(D_F)$ by $\sum_Ft_jq_j$ in (445.35) is not justified.
For the exact Gibbs family itself the omitted positive term
$\sum_Fq_j$ can already exceed the claimed error scale. At Gibbs every
literal signed energy and $\Delta$ are exactly zero, which also checks
(445.14), (445.21) and the reset normalization directly.

The logarithm in Lemma 445.1 is necessary in order, even with a fixed
reference of rank one on each block. For computational dephasing of
$M=|\psi\rangle\langle\psi|$,
$\psi=\sqrt{1-v}|0\rangle+\sqrt v|1\rangle$, take $\Pi_0=0$,
$D_j=1$ and $u_j=m_j$. Scalar and density-affinity debts vanish, and
for the selected exponent

$$
\sum_j\mathcal C_{j,r}
=1-(1-v)^{1+s}-v^{1+s}\sim(1+s)v,
\qquad D(M\Vert\mathcal PM)=h_2(v)\sim v\log(1/v).
$$

Retaining both original powers instead gives total compression debt
asymptotic to $3v$, with the same logarithmic necessity. This is an
abstract modulus witness; it does not claim optimality of the physical
band constant $\kappa_*$. The full finite-temperature signed Wu positivity
problem and associated time condition remain open.

## 追加锚（本行以下为增补区）
