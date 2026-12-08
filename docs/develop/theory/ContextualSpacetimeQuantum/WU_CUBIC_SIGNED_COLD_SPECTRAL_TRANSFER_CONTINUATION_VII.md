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

## 446. A quadratic mixed remainder and every fixed fast slope above $\mu/2$

This append uses §445 of Theory VII at revision 84512e41320a005bab0ef86a57c2313c35bf60d3.
The mixed-trace estimate uses the actual high spectral root and the displaced occupation fields from the physical deficit. Independent Codex CLI review supplied the quadratic mixed estimate and the Gibbs endpoint example.
The physical functional and sharp coefficient retain §445's attribution to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, Remark 3.15, (3.54)–(3.55), [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1).
The extension below is repo-derived. All earlier manuscript bytes, numbering, authorship and source licenses are preserved.

**Lemma 446.1 (sharp leading logarithm for one faithful reference).**
Fix $0<\epsilon\le1/2$, let $\theta\in[\epsilon,1-\epsilon]$, and take $A\ge0$, $N>0$ on the same finite-dimensional space.
Use $0\log0=0$ and define the unnormalized quantities

$$
\begin{aligned}
\mathcal D(A\Vert N)&=\operatorname{Tr}A(\log A-\log N)-\operatorname{Tr}A+\operatorname{Tr}N,\\
\mathcal G_\theta(A,N)&=\operatorname{Tr}A+\operatorname{Tr}N-\operatorname{Tr}A^\theta N^{1-\theta}-\operatorname{Tr}A^{1-\theta}N^\theta.
\end{aligned}
\tag{446.1}
$$

Both are nonnegative. If $\|A\|/\lambda_{\min}(N)\le e^{H_\beta}$, $0\le H_\beta=O(\beta)$ and $\beta\to\infty$, then
$\mathcal D(A\Vert N)\le[H_\beta+O_\epsilon(1+\log\beta)]\mathcal G_\theta(A,N)$.
The error constant may also depend on the fixed bound for $H_\beta/\beta$; the leading coefficient of $H_\beta$ is one.

**Proof.** Put $f(x)=x\log x-x+1$, $f(0)=1$, and $\phi_\theta(x)=(x^\theta-1)(x^{1-\theta}-1)$.
The scalar bound underlying (445.28) gives $f(x)\le C_\epsilon[1+\log_+x]\phi_\theta(x)$.
Indeed the ratio is uniformly bounded on $[0,2]$, with limits $1$ at zero and $[2\theta(1-\theta)]^{-1}$ at one; for $x\ge2$, $\phi_\theta(x)\ge(1-2^{-\epsilon})^2x$.
On $0\le x\le B_\beta=\beta^{2/\epsilon}$ this costs $O_\epsilon(1+\log\beta)$.
For $B_\beta\le x\le e^{H_\beta}$, $\phi_\theta(x)=x(1-x^{-\theta})(1-x^{-(1-\theta)})\ge x(1-\beta^{-2})^2$ and $f(x)\le x\log x\le H_\beta x$.
Thus the ratio on the entire interval is at most $H_\beta+O_\epsilon(1+\log\beta)$.
Diagonalize $A$ and $N$ separately and sum this scalar inequality at $x=a_u/n_v$ with weights $n_v|\langle u,v\rangle|^2$.
The sums are exactly (446.1), proving the assertion also for singular $A$ and unequal traces.
For scalar $x\to\infty$, $f(x)/\phi_\theta(x)\sim\log x$ uniformly in the stated exponents, so the leading constant is sharp. $\square$

**Theorem 446.2 (true signed prefix reset with a quadratic scale condition).**
Fix finite qubit dimensions and $K\Subset(1,\infty)$. Use ordinary trace and natural logarithms.
Let $S=\{1,\ldots,k\}$ be an initial prefix, possibly empty, and $F$ its nonempty suffix.
Keep exactly the literal signs, Gibbs densities and physical normalization of (445.12)–(445.14):

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad Z_l=\operatorname{diag}(1,-1)_l,\quad
J_i=\left(\prod_{l<i:\,\varepsilon_{li}=-1}Z_l\right)e_i,\quad Q_i=J_iJ_i^*,\quad \varepsilon_{li}\in\{-1,1\},\\
p\in K,\quad\theta=1/p,\quad\mu=\min(\theta,1-\theta),\quad c_p=[2\theta(1-\theta)]^{-1},\\
0\le t_i\le T=o(\beta)\ (i\in S),\qquad 0\le t_j\le\beta\ (j\in F),\qquad\beta=\max_Ft_j\to\infty,\\
q_i=e^{-t_i},\quad d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t}),\quad
D=\bigotimes_Sd_{t_i},\quad D_F=\bigotimes_Fd_{t_j},\quad L=\|\log D\|,\\
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\quad b=\max\{a,\max_Fq_j\},\quad R=b/a,\quad
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},\quad\alpha=c_pg/\beta.
\end{gathered}
\tag{446.2}
$$

For empty $S$, set $D=1$ and $L=0$. Replace the narrow-band condition of §445 by

$$
\log(1/b)\ge\lambda_0\beta\quad\text{eventually for some fixed }\lambda_0>0,
\qquad e^{(1-2\mu)L}b^2=o(a).
\tag{446.3}
$$

The second condition already implies the first for compact $K$; the first is displayed to identify the bootstrap input.
For every density $\rho$, of any rank, retain both physical mixed terms:

$$
\begin{aligned}
w_i&=\operatorname{Tr}\rho Q_i,\quad
M_i=\operatorname{Tr}\rho^{1-\theta}J_i\rho^\theta J_i^*,\quad
M'_i=\operatorname{Tr}\rho^\theta J_i\rho^{1-\theta}J_i^*,\\
E_i(\rho)&=\frac{c_p}{1+q_i}[w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M'_i],\\
E_S&=\sum_SE_i(\rho),\qquad \Delta=\sum_iE_i(\rho)-\alpha D(\rho\Vert D\otimes D_F).
\end{aligned}
\tag{446.4}
$$

Factor the actual jumps as $J_j=P_j^S\otimes J_j^F$, and define $\Delta_F(\sigma)=\sum_FE_j^F(\sigma)-\alpha D(\sigma\Vert D_F)$ with these literal reduced jumps and the same actual $\beta,g,\alpha$.
If $\Delta\le\eta_\beta a$, $\eta_\beta\to0$, then the actual $\sigma=\rho_F$ and $T_S\rho=D\otimes\sigma$ satisfy

$$
\begin{gathered}
E_S=o(a),\quad D_s:=D(\rho_S\Vert D)=o(\beta a),\quad I:=I(S:F)_\rho=o(\beta a),\\
H_F:=\sum_F[E_j(\rho)-E_j(T_S\rho)]=o(a),\quad
\Delta=o(a),\quad\Delta_F(\sigma)=o(a),\quad\mathfrak R_S:=\Delta-\Delta_F(\sigma)=o(a),\\
\sigma\longrightarrow|1\cdots1\rangle\langle1\cdots1|\quad\text{in trace norm}.
\end{gathered}
\tag{446.5}
$$

In particular every fixed $\delta>0$ and finite $B$ admit $t_{\min}\ge(\mu/2+\delta)\beta-B$.
For $p=2$ the exponential factor in (446.3) is one. In this case $t_{\min}-\beta/4\to+\infty$ suffices for any independent $T=o(\beta)$.
The assertions are sequentially uniform for fixed dimensions, compact $K$ and the stated scale assumptions, all literal signs and all ranks.

**Proof.** Choose $\epsilon>0$ with $\theta,1-\theta,\mu\ge\epsilon$ on $K$.
Then $A_\beta=ae^{\mu\beta}\in[1,2]$, $L\le k(T+\log2)=o(\beta)$, and (446.3) implies
$b^2=o(a)$, $be^L\to0$ and $\beta b\to0$.
Conversely $e^{(1-2\mu)L}b^2=o(a)$ implies $b^2\le2e^{-\epsilon\beta}$ eventually, hence the first condition with, for example, $\lambda_0=\epsilon/3$.
For the stated fixed-slope consequence,

$$
\frac{e^{(1-2\mu)L}b^2}{a}\le e^{(1-2\mu)L}\bigl(a+e^{2B}e^{-2\delta\beta}\bigr)\longrightarrow0.
\tag{446.6}
$$

No additional relation to $T=o(\beta)$ is used. On the branch $b=e^{-t_{\min}}$, the quadratic condition is equivalently
$2t_{\min}-\mu\beta-(1-2\mu)L\to+\infty$, since $\log A_\beta$ is bounded.

Use the exact prefix estimates (445.20). Write $X=\sqrt\rho$, $G=\sqrt D$,
$V=\operatorname{Tr}_S[(G\otimes I)X]\ge0$, $h=\|X-G\otimes V\|_2^2\le E_S$, $b_0=\operatorname{Tr}V^2=1-h$, $\tau=V^2/b_0$,
and $H(A)=\operatorname{Tr}A[\log A-\log(D\otimes I)]$.
The exact expansion (445.21), with $v_j=\beta-t_j$ and $d_j=v_j/\beta$, is

$$
\begin{aligned}
\Delta&=E_S-\alpha H(\rho)+\sum_FR_j,\\
R_j/c_p&=\left[gd_j+1-g-\frac{2q_j}{1+q_j}\right]w_j
+\frac{q_j}{1+q_j}-\frac g\beta\log(1+q_j)
-\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\quad
1-g=\frac{a-2e^{-\beta}}{1-e^{-\beta}}\ge0.
\end{aligned}
\tag{446.7}
$$

Here $d_j$ denotes a scalar field, not $d_t$. The source Young bound is $R_j\ge cd_jw_j-Cq_j(1+d_j^{-N})$ for $d_j>0$.
For $d_j\ge1/4$ its error is $O(b)$; for $d_j<1/4$, $v_j\ge1$, it is $O(e^{-3\beta/4}(1+\beta^N))=o(a)$.
For $v_j\le1$, (446.7) instead gives $R_j=c_pgd_jw_j+O(a)$.
Together with $H(\rho)\le b_0\log b_0-b_0S(\tau)+(3+L)h$ and $\alpha(3+L)=o(1)$, this proves exactly the bootstrap (445.22).
Entropy inversion uses $\log(1/b)\ge\lambda_0\beta$: first $z_\tau=1-\lambda_{\max}(\tau)\le C\beta b$, then $S(\tau)\ge z_\tau\log(1/z_\tau)$ gives $z_\tau=O(b)$.
Thus (445.23)–(445.24), whose cutoff needs only $be^L\to0$, give, with $P=|\xi\rangle\langle\xi|$, $v=\lambda_{\max}(V)$ and $d_S=2^k$,

$$
\begin{gathered}
E_S+h+\sum_Fd_jw_j=O(b),\quad \|X-G\otimes P\|_2=O(\sqrt b),\\
\rho=\rho_H+M,\quad M=\rho_L,\quad \ell=\operatorname{Tr}M\le Cb,\quad \|M\|\le Cb,\quad
\lambda_{\min}^+(\rho_H)\ge e^{-L}/9,\\
\|\sqrt{\rho_H}-vG\otimes P\|_2^2\le4h,\qquad
H(\rho_H)\le4(3+L)h+(1-\ell)\log(1-\ell).
\end{gathered}
\tag{446.8}
$$

Here $\rho_H$ consists of the largest $d_S$ eigenvalues. The rank approximation and the common root cutoff in (445.24) establish these estimates without the old small-$\kappa$ restriction.
Keep its high-mass normalization: $-(g/\beta)(1-\ell)\log(1-\ell)\ge(g/\beta)\ell-O(b^2/\beta)$.

Take the unchanged active set $\mathcal C=\{j:t_j\le\mu\beta+\log\beta\}$.
On it $d_j\ge1/3$, $w_j=O(b)$, $a/(2\beta)\le q_j\le b$; off it $q_j\le a/\beta$.
Project $\xi$ onto its occupied active bits and normalize to $\widetilde\xi$; for empty $\mathcal C$ use $\widetilde\xi=\xi$.
As in (445.25), put

$$
\begin{gathered}
\zeta_j=J_j^F\widetilde\xi,\quad W_ju=u\otimes\zeta_j,\quad \Pi_j=W_jW_j^*,\quad
\Pi_A=\sum_{\mathcal C}\Pi_j,\quad\Pi_0=I-\Pi_A,\quad\Gamma=I_S\otimes|\widetilde\xi\rangle\langle\widetilde\xi|,\\
\ell_j=\operatorname{Tr}M\Pi_j,\quad \ell_0=\operatorname{Tr}M\Pi_0,\quad
f_j=w_j-\ell_j\ge\operatorname{Tr}\rho_HQ_j\ge0,\qquad Z=E_S+\sum_{\mathcal C}f_j=O(b).
\end{gathered}
\tag{446.9}
$$

The $\zeta_j$ are orthonormal, with just their own active bit empty, and $\Pi_j\le Q_j$.
The reverse triangle inequality in (446.8) gives $|v-\sqrt{1-\ell}|\le2\sqrt h$.
Consequently $\|\sqrt{\rho_H}-\sqrt{1-\ell}G\otimes P\|_2\le4\sqrt h$.
Applying $Q_j$ gives $(1-\ell)\langle\xi,Q_j^F\xi\rangle\le C(\operatorname{Tr}\rho_HQ_j+h)$.
Summing over the finite active set proves $\|\widetilde\xi-\xi\|^2\le CZ$.
With $B_H=(1-\ell)D\otimes|\widetilde\xi\rangle\langle\widetilde\xi|$ and $P_L=I-\operatorname{supp}\rho_H$, including zero low eigenvalues, it follows that

$$
\|\sqrt{\rho_H}-\sqrt{B_H}\|_2^2\le CZ,\quad
\|\rho_H-B_H\|_2\le C\sqrt Z,\quad
\operatorname{Tr}\Gamma P_L\le Ce^LZ.
\tag{446.10}
$$

For the last bound use $P_L\sqrt{\rho_H}=0$ and $B_H\ge(1-\ell)e^{-L}\Gamma$.

We now replace (445.26). For each active $j$ and each pair $(r,s)=(1-\theta,\theta),(\theta,1-\theta)$, with multiplicity, split the trace into high-left, low-high and low-low terms.
The combined high-left term is at most $Ce^{sL}\operatorname{Tr}\rho_HQ_j$, because $\rho_H^r\le9^se^{sL}\rho_H$ and $\rho^s\le I$.
After its coefficient $q_j^s$ it is at most $C(be^L)^sf_j=o(1)f_j$.
The spectra of $\sqrt{\rho_H}$ and $\sqrt{B_H}$ lie in
$\{0\}\cup[e^{-L/2}/3,1]$ eventually.
On this union the divided differences of $x^{2s}$, including a zero
endpoint, are at most $C e^{(1/2-s)_+L}$ uniformly in the two exponents.
This follows from the mean value theorem for positive inputs and the
quotient $x^{2s-1}$ when the other input is zero.
Expanding in the two root eigenbases and using (446.10) gives
$\|\rho_H^s-B_H^s\|_2\le C e^{(1/2-s)_+L}\sqrt Z$.
The literal prefix sign commutes with $D$, so
$J_jB_H^sJ_j^*=(1-\ell)^sW_jD^sW_j^*$.
Since $\operatorname{Tr}M^r\le Cb^r$, the weighted replacement error is at
most $Cb e^{(1/2-s)_+L}\sqrt Z$. Young's inequality bounds it by
$\nu Z+C_\nu e^{(1-2\mu)L}b^2$ for any fixed $\nu>0$ because $s\ge\mu$.
The model factor $(1-\ell)^s\le1$ may be dropped in this upper bound.

For the low-low term the exact signed geometry is $\Pi_AJ_j=\Pi_AJ_j\Gamma$, hence $J_j=\Pi_0J_j+\Pi_AJ_j\Gamma$.
Indeed $\Pi_iJ_j=0$ for $i\ne j$, and $(J_j^F)^*\zeta_j=\widetilde\xi$; prefix signs act unitarily within the prefix.
Split the squared norm $\|M^{r/2}J_jM^{s/2}\|_2^2$ using this identity.
Compression concavity gives $\operatorname{Tr}\Pi_0M^r\le C\ell_0^r$, while $M^s\le Cb^sP_L$.
Using also $\|M^r\|\le Cb^r$ and (446.10), the result, before and after weighting, is

$$
\begin{aligned}
\operatorname{Tr}M^rJ_jM^sJ_j^*&\le Cb^s\ell_0^r+Cb\operatorname{Tr}\Gamma P_L,\\
q_j^s\operatorname{Tr}M^rJ_jM^sJ_j^*&\le Cb^{2s}\ell_0^{1-s}+Ce^Lb^{1+s}Z
\le\nu\ell_0+C_\nu b^2+o(1)Z.
\end{aligned}
\tag{446.11}
$$

Young's inequality has free exponent exactly $2$, uniformly for $s\in[\epsilon,1-\epsilon]$.
Combining all three pieces proves the required stronger estimate

$$
q_j^s\operatorname{Tr}\rho^rJ_j\rho^sJ_j^*
\le q_j^s\operatorname{Tr}(W_j^*M^rW_j)D^s
+\nu(Z+\ell_0)+o(1)Z+C_\nu e^{(1-2\mu)L}b^2.
\tag{446.12}
$$

The finite sum over sites and both powers permits any desired small total $\nu$.
At $\theta=1/2$ the identical terms occur twice throughout; no sum over a set of distinct exponents is intended.

Introduce one faithful analytic reference, without changing any physical Gibbs factor:
$u_0=a/(2\beta)$, $t_0=\log(1/u_0)$, $\widehat D=D\otimes I_F$, and

$$
N=\sum_{\mathcal C}q_jW_jDW_j^*+N_0,\quad N_0=u_0\widehat D\Pi_0,\quad
n_0=\operatorname{Tr}N_0=u_0(d_F-|\mathcal C|)=O(a/\beta),\quad
\lambda_{\min}(N)\ge u_0e^{-L}.
\tag{446.13}
$$

All $\Pi_j$ commute with $\widehat D$. Set $A_j=W_j^*MW_j$ and define the actual combined low debt

$$
\begin{aligned}
G_j&=\ell_j+q_j-\sum_{(r,s)}q_j^s\operatorname{Tr}(W_j^*M^rW_j)D^s
=\Phi_\theta(\ell_j,q_j)+B_j+C_j\ge0,\\
\mathcal T&=\ell_0+\sum_{\mathcal C}G_j.
\end{aligned}
\tag{446.14}
$$

Here $\Phi_\theta(x,y)=(x^\theta-y^\theta)(x^{1-\theta}-y^{1-\theta})$ and $B_j,C_j$ are exactly the two affinity and compression debts of (445.25).
For clarity they are the sums of $q_j^s[\ell_j^r-\operatorname{Tr}A_j^rD^s]$ and $q_j^s\operatorname{Tr}[A_j^r-W_j^*M^rW_j]D^s$, respectively.
Hölder and compression concavity prove their nonnegativity, including zero masses.
Orthogonality of the reference blocks and nonnegativity of the residual mixed traces give $\mathcal G_\theta(M,N)\le\mathcal T+n_0$.
Lemma 446.1 applies with $H_\beta=\log(C\beta R)+L=O(\beta)$, taking $C\ge1$ large enough also for $M=0$.
As $L=o(\beta)$, $\kappa_\beta=\log R/\beta\le\mu\le1/2$, and $n_0=O(a/\beta)$, it yields

$$
\frac g\beta\mathcal D(M\Vert N)\le[\kappa_\beta+o(1)]\mathcal T+o(a),\qquad
t_0/\beta=\mu+o(1),\quad\mu-\kappa_\beta=\log(1/b)/\beta+O(1/\beta).
\tag{446.15}
$$

The exact block logarithm gives the affine identity
$H(M)=\mathcal D(M\Vert N)+\ell-\operatorname{Tr}N-\sum_{\mathcal C}t_j\ell_j-t_0\ell_0$.
Combine it with (446.7), (446.8) and (446.12), using spectral orthogonality to add $H(\rho_H)$ and $H(M)$.
Remove denominators only from negative mixed terms; the other denominator errors are $O(b^2)$.
Keep $(1-g)w_j$, and use $[gd_j+1-g]\ell_j+(gt_j/\beta)\ell_j=\ell_j$.
The linear high normalization $g\ell/\beta$ cancels the affine $-g\ell/\beta$ exactly up to $O(b^2/\beta)$.
With $\mathcal F=\sum_{\mathcal C}[gd_j+1-g]f_j$, this proves

$$
\begin{aligned}
\Delta/c_p\ge{}&[1-4\alpha(3+L)]E_S/c_p+\mathcal F+(\mathcal T-\ell_0)
+(gt_0/\beta)\ell_0-(g/\beta)\mathcal D(M\Vert N)\\
&+(g/\beta)[\operatorname{Tr}N-\sum_{\mathcal C}\log(1+q_j)]
+\sum_{F\setminus\mathcal C}R_j/c_p-\nu(Z+\ell_0)-o(1)Z-C_\nu e^{(1-2\mu)L}b^2.
\end{aligned}
\tag{446.16}
$$

The square bracket is nonnegative since $\log(1+q_j)\le q_j$.
There is no discarded $b/\beta$ term, separate pinching payment, or second relative-entropy payment.
By (446.15) the coefficients left on $\mathcal T-\ell_0$ and $\ell_0$ are at least $1-\kappa_\beta-o(1)$ and $\lambda_0-o(1)$.
Also $\mathcal F\ge c\sum_{\mathcal C}f_j$, so it absorbs the errors proportional to $Z$.

For the remaining sites refine any subsequence so the active set is fixed and each true offset $v_j$ either tends to zero ($N_0^{\rm cap}$) or stays above some fixed $\delta_v>0$ ($N_+$).
On $N_+$ the source Young errors are $O(a/\beta)$ for $d_j\ge1/4$ and otherwise $O(e^{-3\beta/4}[1+(\beta/\delta_v)^N])=o(a)$.
Hence $R_j\ge cd_jw_j-o(a)$.
On $N_0^{\rm cap}$ the root approximation and uniform power continuity give $M_j,M'_j=|\langle\xi,J_j^F\xi\rangle|^2+o(1)$.
The exact prefix factor is $\operatorname{Tr}D^{1-\theta}P_j^SD^\theta(P_j^S)^*=1$.
Here $(1-g)/a\to1$, $q_j/a\to0$, and $(q_j^\theta+q_j^{1-\theta})/a\to1$.
With $w_j^\xi=\langle\xi,Q_j^F\xi\rangle$, two-sector Cauchy–Schwarz gives $|\langle\xi,J_j^F\xi\rangle|^2\le w_j^\xi(1-w_j^\xi)$.
Thus exactly as in (445.29), including every actual cap site $t_j=\beta$, $R_j\ge c_pgd_jw_j+c_pa(w_j^\xi)^2-o(a)$.
Choosing $\nu$ small in (446.16) now gives

$$
\Delta\ge c\left[E_S+\sum_{\mathcal C}f_j+\mathcal T+
\sum_{N_+}d_jw_j+\sum_{N_0^{\rm cap}}\{d_jw_j+a(w_j^\xi)^2\}\right]
-Ce^{(1-2\mu)L}b^2-o(a).
\tag{446.17}
$$

The upper deficit and (446.3) force every displayed nonnegative debt to be $o(a)$ and $\Delta=o(a)$; (446.15) also gives $\mathcal D(M\Vert N)=o(\beta a)$.
Active $w_j=O(b)\to0$; on $N_+$ the bootstrap gives $w_j\le C\beta b/\delta_v\to0$; on $N_0^{\rm cap}$, (446.17) gives $w_j^\xi\to0$.
Since $w_j-w_j^\xi=o(1)$, summing the empty-bit projections proves $P\to|1\cdots1\rangle\langle1\cdots1|$.
The root approximation and partial trace give the asserted actual marginal limit. Every subsequence has the refinement used above, so the conclusions hold globally.

It remains to identify the actual reset. Prefix Pauli twirling and concavity of each directed mixed trace give $H_F\ge0$, as in (445.34).
Each Pauli conjugates the literal prefix sign only by a scalar sign; its mixed factor on both $I_S/d_S$ and $D$ is exactly one.
The exact identity (445.34) is $\mathfrak R_S=E_S-\alpha(D_s+I)+H_F$.
The bounds (445.20) give $D_s\le C(1+T)E_S=o(\beta a)$ and $I\le E_S[\log(1/E_S)+C]=o(\beta a)$.
For the latter write $E_S=au$, $u\to0$, and use $\log(1/a)=O(\beta)$ and $u\log(1/u)\to0$.
Consequently $\Delta_F(\sigma)\le\Delta+\alpha(D_s+I)=o(a)$.
Rerun the proved lower-bound argument on this actual $\sigma$ with empty prefix, $D=1$, $h=L=0$, retaining the same physical $\beta,g,\alpha,D_F$.
Its scale condition holds since $b^2=o(a)$; it gives $\Delta_F\ge-o(a)$ and hence $\Delta_F=o(a)$.
The exact reset identity then gives $\mathfrak R_S=o(a)$ and $H_F=o(a)$, completing (446.5). $\square$

**Corollary 446.3 (actual reduced weight and exact Gibbs entropy).**
Under Theorem 446.2 the actual $\sigma=\rho_F$ has eventually simple top eigenvalue.
With $z=1-\lambda_{\max}(\sigma)$, $Q=\sum_Fq_j$ and $z_F=1-\prod_F(1+q_j)^{-1}$,

$$
z=Q+o(\sqrt{ab})=z_F+o(\sqrt{ab}),\qquad S(\sigma)=S(D_F)+o(\beta\sqrt{ab}),\qquad
S(D_F)=\sum_F\left[\frac{t_jq_j}{1+q_j}+\log(1+q_j)\right].
\tag{446.18}
$$

**Proof.** Use the actual empty-prefix rerun. Then $M=\sigma_L$ has trace $z=O(b)$, and the active ranges are one dimensional.
Equation (446.17) gives $\ell_0=o(a)$ and $\sum_{\mathcal C}\Phi_\theta(\ell_j,q_j)=o(a)$.
The derivative bound and Cauchy–Schwarz in (445.38) give
$\sum_{\mathcal C}|\ell_j-q_j|\le[C(z+Q)\sum_{\mathcal C}\Phi_\theta(\ell_j,q_j)]^{1/2}=o(\sqrt{ab})$;
multiplication by $t_j\le\beta$ gives the corresponding $o(\beta\sqrt{ab})$ bound.
The omitted Gibbs masses sum to $O(a/\beta)$, while $z_F=Q+O(b^2)$ and $b^2=o(a)\le o(\sqrt{ab})$, proving the weight assertion.

For entropy let $\mathcal P$ pinch onto the active ranges and their complement, and set $M_0=\Pi_0M\Pi_0$, $L_{\rm pin}=D(M\Vert\mathcal PM)$.
Since $N$ is block diagonal and now $D=1$, its exact relative-entropy chain identity is

$$
\mathcal D(M\Vert N)=L_{\rm pin}+\sum_{\mathcal C}q_jf(\ell_j/q_j)+\mathcal D(M_0\Vert u_0\Pi_0)=o(\beta a).
\tag{446.19}
$$

Every summand is nonnegative; the last is taken on the residual range.
Thus both the pinching and scalar corrections are $o(\beta a)$, with all compression debts retained in deriving coercivity.
Use exactly the normalization in (445.39), rather than an $O(b)$ approximation:

$$
S(\sigma)=\sum_{\mathcal C}[t_j\ell_j+q_j-q_jf(\ell_j/q_j)]
+\ell_0+S(M_0)-L_{\rm pin}+O(b^2).
\tag{446.20}
$$

Here $S(M_0)=-\operatorname{Tr}M_0\log M_0\le\ell_0\log(d_F/\ell_0)$, so $\ell_0+S(M_0)=o(\beta a)$, also at zero mass.
The exact physical Gibbs formula in (446.18), namely (445.36), has expansion (445.41):
$S(D_F)=\sum_F(t_jq_j+q_j)+O((1+\beta)b^2)$.
Its remainder is $o(\beta a)$ and the nonactive summands total $O(a)$.
Subtracting from (446.20) and using the weighted mass bound proves the entropy assertion.
In particular the physical $\sum_Fq_j$ normalization is retained, and no auxiliary $u_0$ replaces it. $\square$

**Endpoint example and scope.**
Take empty prefix, three suffix sites, fixed $p$, arbitrary literal signs, and $t_1=t_2=\mu\beta/2$, $t_3=\beta$.
Put $q=e^{-\mu\beta/2}$, $Q_\beta=e^{-\beta}$, $\mathcal Z=(1+q)^2(1+Q_\beta)$, and use the exact physical Gibbs density $\rho=d_{t_1}\otimes d_{t_2}\otimes d_\beta$.
Every $E_i$ and $\Delta$ is exactly zero. Its high line is $|111\rangle$ and its active single-flip lines are $|011\rangle,|101\rangle$, up to signs.
The residual low block contains $|001\rangle$ with mass $q^2/\mathcal Z$, so $\ell_0/a\ge1/(A_\beta\mathcal Z)$ stays bounded away from zero.
In fact here $\ell_0/a\to1/2$ for $p=2$ and $\ell_0/a\to1$ for fixed $p\ne2$; the other residual masses are $o(a)$.
For either physical pair $(r,s)$ the low-low transition $|011\rangle\to|001\rangle$ contributes exactly
$q^s(q^2/\mathcal Z)^r(q/\mathcal Z)^s=q^2/\mathcal Z$.
Thus an $o(a)$ free remainder with a positive residual-debt coefficient fails at this endpoint already at Gibbs.
This limits the single-flip truncation: physical double flips and their normalization cancellations must be retained to proceed farther.
It is not a counterexample to the reset, which is exact at Gibbs; no optimal physical threshold, including the one-active-site case, is claimed.

The new proof replaces (445.26) and the separate entropy payments (445.27)–(445.32), while preserving the exact functional (445.14), expansion (445.21), true-cap argument (445.29), reset identity (445.34) and actual comparisons (445.35)–(445.41).
The proof has been checked against those pinned identities, including singular states, empty active set, empty prefix, repeated powers at $\theta=1/2$ and subexponentially collapsing $D$.
This supplement records the analytic proof and the exact Gibbs example.
The full finite-temperature signed Wu positivity problem and its associated time condition remain outstanding.

## 追加锚（本行以下为增补区）

## 447. A localized quadratic charge removes every fast lower-slope condition

This section continues §§443–446 at Theory revision
`01fd7e78072581217084fc8e8f194e0451bec7eb`. The physical energy and sharp
cap coefficient retain their attribution to Jinsong Wu, *Sharp Logarithmic
Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
Remark 3.15, (3.54)–(3.55),
[arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1).
The localization and reset proof below are repo-derived. They retain the
original functional and the actual reduced marginal. In particular, no
high/low spectral truncation of the physical density is used.

The earlier restrictions on the smallest suffix temperature came from
estimating active flips outside the thermal prefix. We instead include
every active suffix site in a larger prefix. A localized entropy estimate
allows that larger prefix to have temperatures of order $\mu\beta$.
Its Gibbs product retains all simultaneous flips and their exact
normalization.

**Lemma 447.1 (signed root gap and localized quadratic-charge entropy).**
Consider any finite signed-spin system in a chosen order, with an initial
prefix $U$ and a complementary auxiliary factor $W$. For finite $t_i\ge0$
put

$$
\begin{gathered}
e=|0\rangle\langle1|,\qquad Z_i=\operatorname{diag}(1,-1)_i,\qquad
J_i=\left(\prod_{l<i:\,\varepsilon_{li}=-1}Z_l\right)e_i,
\qquad Q_i=J_iJ_i^*,\qquad \varepsilon_{li}\in\{-1,1\},\\
q_i=e^{-t_i},\qquad d_t=\frac{\operatorname{diag}(e^{-t},1)}{1+e^{-t}},
\qquad D_U=\bigotimes_{i\in U}d_{t_i},\qquad G=\sqrt{D_U}.
\end{gathered}
\tag{447.1}
$$

For $0<\theta<1$ let $c_p=[2\theta(1-\theta)]^{-1}$ and use exactly

$$
\begin{aligned}
w_i&=\operatorname{Tr}\rho Q_i,\\
M_i&=\operatorname{Tr}(\rho^{1-\theta}J_i\rho^\theta J_i^*),\qquad
M'_i=\operatorname{Tr}(\rho^\theta J_i\rho^{1-\theta}J_i^*),\\
E_i(\rho)&=\frac{c_p}{1+q_i}
 [w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M'_i],\qquad
E_U=\sum_{i\in U}E_i(\rho).
\end{aligned}
\tag{447.2}
$$

For any density $\rho$, including singular densities, define

$$
\begin{gathered}
X=\sqrt\rho,\qquad V=\operatorname{Tr}_U[(G\otimes I)X]\ge0,
\qquad Y=G\otimes V,\qquad Z=X-Y,\\
h=\|Z\|_2^2,\qquad b_0=\operatorname{Tr}V^2=1-h,\qquad
\tau=V^2/b_0,\\
H_U(\rho)=\operatorname{Tr}\rho[\log\rho-\log(D_U\otimes I)],
\qquad m_U=\max_{i\in U}t_i.
\end{gathered}
\tag{447.3}
$$

Products involving $\tau$ are zero if $b_0=0$. For the empty prefix set
$m_U=h=E_U=0$, $D_U=1$, $V=X$, and $\tau=\rho$. Then

$$
E_i(\rho)\ge\frac{2}{1+q_i}
 \|XJ_i-\sqrt{q_i}J_iX\|_2^2,\qquad h\le E_U,
\tag{447.4}
$$

and the entropy estimate before bounding the potential is

$$
H_U(\rho)\le b_0\log b_0-b_0S(\tau)+3h
                +\operatorname{Tr}Z^2[-\log(D_U\otimes I)].
\tag{447.5}
$$

Here $S(A)=-\operatorname{Tr}A\log A$ for a density. The charge in
(447.5) gives the bound
$$
H_U(\rho)\le b_0\log b_0-b_0 S(\tau)+\frac12\sum_{i\in U} t_i E_i(\rho)+C_{|U|}h ,
\tag{447.6}
$$
where
$$
C_k=3+k(\log 2+2/e)
\tag{447.7}
$$
suffices. These statements require no lower bound on the Gibbs spectrum
and no sublinear-temperature hypothesis on $U$.

**Proof.** Write
$\Phi_\theta(x,y)=(x^\theta-y^\theta)(x^{1-\theta}-y^{1-\theta})$.
For $x,y>0$, writing $x=re^z$, $y=re^{-z}$ gives

$$
\Phi_\theta(x,y)=2r[\cosh z-\cosh((2\theta-1)z)]
 \ge4\theta(1-\theta)(\sqrt x-\sqrt y)^2.
\tag{447.8}
$$

Indeed, for $0\le c\le1$, the power series gives
$\cosh(cz)-1\le c^2(\cosh z-1)$. Continuity includes zero inputs.
In an eigenbasis of $\rho$, (447.2) is the sum of
$c_p\Phi_\theta(\lambda_a,q_i\lambda_b)|(J_i)_{ab}|^2/(1+q_i)$.
This proves the first inequality in (447.4), including $\theta=1/2$,
where it is an equality.

For completeness, the signed projection argument of (441.4)–(441.5)
does not use any temperature separation. On Hermitian matrices let
$P_i$ project onto the kernel of $A\mapsto AJ_i-\sqrt{q_i}J_iA$.
In the bit-$i$ block representation, with preceding sign string $B_i$,
one has

$$
\begin{aligned}
\|(1-P_i)A\|_2^2
 &=\frac{\|A_{00}-\sqrt{q_i}B_iA_{11}B_i\|_2^2}{1+q_i}
       +2\|A_{01}\|_2^2\\
 &\le\frac{2}{1+q_i}\|AJ_i-\sqrt{q_i}J_iA\|_2^2.
\end{aligned}
\tag{447.9}
$$

These Hermitian orthogonal projections commute. To see this, complexify
their ranges and group matrix units by their XOR $\delta=x\oplus y$.
If $\delta_i=1$, $P_i$ vanishes on that block. Otherwise it projects
the common bit onto
$(\sqrt{q_i}\chi_i(\delta),1)/\sqrt{1+q_i}$, where
$\chi_i(\delta)=(-1)^{\sum_{l<i:\varepsilon_{li}=-1}\delta_l}$.
The surviving projections act on distinct common bits and preserve
$\delta$. They preserve adjoints, so this computation restricts to the
stated real Hermitian projections. Because $U$ is initial, their joint
range is precisely $G\otimes\operatorname{Herm}(W)$. Its projection of
$X$ is $Y$ from (447.3). The weighted partial trace $V$ is positive,
and $1-\prod_U P_i\le\sum_U(1-P_i)$. Equations (447.8)–(447.9)
give $h\le E_U$. Orthogonality gives $\operatorname{Tr}V^2=1-h$.
In particular

$$
YJ_i=\sqrt{q_i}J_iY\quad(i\in U).
\tag{447.10}
$$

The root entropy calculation is also valid without a spectrum floor.
Let $f(x)=x^2\log x^2$ with $f(0)=f'(0)=0$. On $[0,1]$,
$f''(x)=2\log x^2+6\le6$. Both $X$ and $Y$ are positive contractions:
$\|X\|_2=1$ and $\|Y\|_2^2=b_0\le1$. Summing the scalar upper
Taylor inequality in their two spectral bases yields

$$
\operatorname{Tr}f(X)\le\operatorname{Tr}f(Y)
                         +\operatorname{Tr}f'(Y)Z+3h.
\tag{447.11}
$$

In $f'(Y)$ the term $2G\otimes V(\log V^2+1)$ is orthogonal to
$Z$. Its continuous value is used on the kernel of $V$. The other
linear term is $2Y\log(D_U\otimes I)$. Since $Y$ commutes with
$D_U\otimes I$, this term cancels the cross terms in
$\operatorname{Tr}(Y+Z)^2\log(D_U\otimes I)$ exactly. Finally,

$$
\operatorname{Tr}f(Y)-\operatorname{Tr}Y^2\log(D_U\otimes I)
 =\operatorname{Tr}V^2\log V^2=b_0\log b_0-b_0S(\tau).
$$

This proves (447.5). To localize its quadratic potential, use the exact
physical identity

$$
-\log D_U=\sum_{i\in U}t_iQ_i+
                         \sum_{i\in U}\log(1+q_i)I.
\tag{447.12}
$$

Here and below a prefix operator is extended by the identity on $W$.
Write $J_i=\left(\begin{smallmatrix}0&P_i\\0&0\end{smallmatrix}\right)$
in the empty and occupied sectors and
$Z=\left(\begin{smallmatrix}A&B\\ B^*&D'\end{smallmatrix}\right)$.
The sign $P_i$ is unitary. Put $D''=P_iD'P_i^*$ and let $r_i$ be the
quadratic form on the right of (447.4). By (447.10) calculate it on $Z$.
Block multiplication gives
$$
\frac{r_i}{2}=\|B\|_2^2+\frac{1}{1+q_i}\|A-\sqrt{q_i}D''\|_2^2,
\qquad
\operatorname{Tr}Z^2Q_i=\|A\|_2^2+\|B\|_2^2 .
$$
Their difference is the quadratic form on $(A,D'')$ with matrix
$\left(\begin{smallmatrix}q_i&\sqrt{q_i}\\ \sqrt{q_i}&-q_i
\end{smallmatrix}\right)/(1+q_i)$.
Its operator norm is $\sqrt{q_i/(1+q_i)}$ and
$\|A\|_2^2+\|D''\|_2^2\le h$. Thus
$$
\operatorname{Tr}Z^2Q_i\le \frac12 E_i(\rho)
                    +\sqrt{\frac{q_i}{1+q_i}}h .
\tag{447.13}
$$
Since $t_ie^{-t_i/2}\le2/e$ and $\log(1+q_i)\le\log2$,
summing in (447.12) proves (447.6)–(447.7). $\square$

**Lemma 447.2 (adjacent signed permutation inside the suffix).**
An arbitrary subset of a suffix $F$ can be moved to its beginning by
adjacent permutations, together with diagonal unitaries on $F$, so that
all literal signed jumps are transported to those for the new order,
with their original labelled pair signs. The Gibbs product is
transported exactly. Every jump and temperature in the original initial
prefix $S$ is preserved. The original total deficit, actual reduced
deficit, mutual information, thermal reset and fast energy gap are
invariant under this simultaneous transport.

**Proof.** Suppose adjacent labelled sites $i,j$ are in that order.
For $\varepsilon_{ij}=+1$ no phase is needed. For
$\varepsilon_{ij}=-1$, let $n_i=|1\rangle\langle1|_i$ and put
$C_{ij}=(-1)^{n_in_j}$. Directly on the two-bit basis,

$$
C_{ij}e_iC_{ij}^*=e_iZ_j,\qquad
C_{ij}e_jC_{ij}^*=Z_ie_j.
\tag{447.14}
$$

The old jumps have the form $A_ie_i$ and $A_jZ_ie_j$, with the
earlier sign factors $A_i,A_j$. Their conjugates are $A_iZ_je_i$
and $A_je_j$, precisely the literal jumps with $j$ preceding $i$.
All other jumps are unchanged: the phase is diagonal, and their flipped
bits are elsewhere. The coordinate permutation then presents the tensor
factors in the new order. Each phase commutes with every diagonal Gibbs
factor. Restricting all swaps to $F$ gives a unitary $I_S\otimes W_F$
and leaves the original $S$ initial. In particular,

$$
(I_S\otimes W_F)(D_S\otimes\rho_F)(I_S\otimes W_F)^*
 =D_S\otimes W_F\rho_FW_F^*.
\tag{447.15}
$$

Unitary invariance of powers, trace and entropy proves every claimed
invariance, with coordinates and reference transported together.
Iterating adjacent swaps proves the lemma. $\square$

**Theorem 447.3 (actual cap-scale prefix reset without a fast lower slope).**
Fix finite qubit dimensions and $K\Subset(1,\infty)$. Use ordinary
matrix trace, natural logarithms, arbitrary literal pair signs as in
(447.1), and their exact physical energy (447.2). Let
$S=\{1,\ldots,k\}$ be the original initial prefix, possibly empty,
and let $F$ be its nonempty suffix. Along a sequential family suppose
only

$$
\begin{gathered}
p\in K,\qquad\theta=1/p,\qquad\mu=\min(\theta,1-\theta),\qquad
c_p=[2\theta(1-\theta)]^{-1},\\
0\le t_i\le T=o(\beta)\quad(i\in S),\qquad
0\le t_j\le\beta\quad(j\in F),\qquad
\beta=\max_{j\in F}t_j\longrightarrow\infty,\\
D_S=\bigotimes_{i\in S}d_{t_i},\qquad
D_F=\bigotimes_{j\in F}d_{t_j},\qquad
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\\
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\qquad\alpha=\frac{c_pg}{\beta},\\
\Delta(\rho)=\sum_iE_i(\rho)-\alpha D(\rho\Vert D_S\otimes D_F)
                \le\eta_\beta a,\qquad\eta_\beta\to0.
\end{gathered}
\tag{447.16}
$$

Here $D_S=1$ if $S$ is empty, and the densities $\rho$ may have any
rank. There is no condition on $t_{\min}=\min_Ft_j$, and no relation
between $T=o(\beta)$ and the individual suffix temperatures.

For the actual marginal $\sigma=\rho_F$, factor the original jumps as
$J_j=P_j^S\otimes J_j^F$ and define

$$
\begin{gathered}
\Delta_F(\sigma)=\sum_{j\in F}E_j^F(\sigma)
                          -\alpha D(\sigma\Vert D_F),\qquad
T_S\rho=D_S\otimes\sigma,\\
D_s=D(\rho_S\Vert D_S),\qquad I=I(S:F)_\rho,\qquad
H_F=\sum_{j\in F}[E_j(\rho)-E_j(T_S\rho)].
\end{gathered}
\tag{447.17}
$$

The reduced energies use exactly $J_j^F$ and the same actual
$\beta,g,\alpha,D_F$. Then

$$
\begin{gathered}
E_S=o(a),\qquad D_s=o(\beta a),\qquad I=o(\beta a),\qquad H_F=o(a),\\
\Delta=o(a),\qquad\Delta_F(\sigma)=o(a),\qquad
\mathfrak R_S:=\Delta-\Delta_F(\sigma)=o(a),\\
\|\rho-D_S\otimes D_F\|_1\longrightarrow0,\qquad
\|\sigma-D_F\|_1\longrightarrow0.
\end{gathered}
\tag{447.18}
$$

If $t_{\min}\to\infty$, the actual $\sigma$ consequently converges
to the fully occupied line. All conclusions are sequentially uniform
for the fixed dimensions and $K$, all literal signs and all ranks,
including $p=2$.

**Proof.** Choose $\epsilon>0$ with
$\theta,1-\theta,\mu\ge\epsilon$ on $K$. Thus
$a=A_\beta e^{-\mu\beta}$ with $1\le A_\beta\le2$,
$g\to1$ uniformly, and
$\epsilon\beta-\log2\le\log(1/a)\le\beta/2$.

*Absorb every active site into a thermal prefix.* Define the moving sets

$$
\mathcal C=\{j\in F:t_j\le\mu\beta+\log\beta\},\qquad
U=S\cup\mathcal C,\qquad W=F\setminus\mathcal C.
\tag{447.19}
$$

The actual cap site belongs to $W$ eventually, since $\mu\le1/2$;
hence $W\ne\varnothing$. By Lemma 447.2 we may order the factors as
$S,\mathcal C,W$, preserving the original $S$ and every quantity in
(447.17). In this order $U$ is initial, and

$$
m_U\le\mu\beta+\log\beta\quad\hbox{eventually},\qquad
q_j<e^{-\mu\beta}/\beta\le a/\beta\quad(j\in W).
\tag{447.20}
$$

The first bound also includes the original $S$, because $T=o(\beta)$.
Using $h\le E_U$, set $A_U=m_U/2+C_{|U|}$. As the number of sites is fixed,

$$
c_p\mu=\frac1{2(1-\mu)}\le1,\qquad
\limsup\alpha A_U\le\frac12,
\qquad 1-\alpha A_U\ge\frac14\quad\hbox{eventually}.
\tag{447.21}
$$

This positive margin is independent of the possibly exponentially
small least eigenvalue of $D_U$.

*Exact residual fields and the first cap-scale bootstrap.* Put
$v_j=\beta-t_j$, $d_j=v_j/\beta$ on $W$. Expanding the physical
relative entropy, just as in (445.21), gives exactly

$$
\begin{aligned}
\Delta&=E_U-\alpha H_U(\rho)+\sum_{j\in W}R_j,\\
R_j/c_p&=\left[gd_j+1-g-\frac{2q_j}{1+q_j}\right]w_j
 +\frac{q_j}{1+q_j}-\frac g\beta\log(1+q_j)
 -\frac{q_j^\theta M_j+q_j^{1-\theta}M'_j}{1+q_j},\\
1-g&=\frac{a-2e^{-\beta}}{1-e^{-\beta}}\ge0.
\end{aligned}
\tag{447.22}
$$

All powers here are those of the actual full density; no compression
or substitute density appears. Apply Lemma 447.1 for $U$ and use
$b_0\log b_0\le0$ to obtain

$$
\Delta\ge\frac14E_U+\alpha b_0S(\tau)+\sum_{j\in W}R_j.
\tag{447.23}
$$

Compression concavity and trace Hölder give
$M_j\le w_j^{1-\theta}(1-w_j)^\theta$ and
$M'_j\le w_j^\theta(1-w_j)^{1-\theta}$.
For $d_j>0$, retain a fixed fraction of $gd_jw_j$ in (447.22)
and apply scalar Young to the two mixed terms. The two error powers
are $(1-\theta)/\theta$ and $\theta/(1-\theta)$, giving, for a fixed
$N$ uniform on $K$,

$$
R_j\ge c d_jw_j-Cq_j(1+d_j^{-N}).
\tag{447.24}
$$

The omitted negative denominator field is at most $2q_j$, and the
partition-logarithm loss is $O(q_j/\beta)$, so both are included in
this bound. If $d_j\ge1/4$ its error is $O(a/\beta)$. If
$d_j<1/4$ and $v_j\ge1$, it is at most
$Ce^{-3\beta/4}(1+\beta^N)=o(a)$. If $v_j\le1$, use (447.22)
directly: $q_j\le e e^{-\beta}=o(a)$, the mixed coefficients are
$O(a)$, and $R_j=c_pgd_jw_j+O(a)$. Consequently

$$
\sum_{j\in W}R_j\ge c\sum_{j\in W}d_jw_j-Ca.
\tag{447.25}
$$

Equations (447.16), (447.23)–(447.25) imply

$$
E_U+h=O(a),\qquad \sum_{j\in W}d_jw_j=O(a),\qquad
S(\tau)=O(\beta a).
\tag{447.26}
$$

Indeed $h\le E_U$ makes $b_0\to1$, justifying the last bound.
Entropy inversion gives $z_\tau=1-\lambda_{\max}(\tau)=O(a)$:
first $S(\tau)\ge-\log\lambda_{\max}(\tau)$ implies
$z_\tau\to0$ and $z_\tau=O(\beta a)$; then
$S(\tau)\ge z_\tau\log(1/z_\tau)$ and
$\log(1/a)\ge\epsilon\beta-\log2$ give the stated rate.
The top eigenline $P=|\xi\rangle\langle\xi|$ of $\tau$ is therefore
eventually simple. Since $V\ge0$ and $\operatorname{Tr}V^2=1-h$,
its largest eigenvalue is $1-O(a)$ and

$$
\|X-G\otimes P\|_2=O(\sqrt a),\qquad
\|\rho-D_U\otimes P\|_1=O(\sqrt a).
\tag{447.27}
$$

The trace-norm bound follows from
$\|A^2-B^2\|_1\le(\|A\|_2+\|B\|_2)\|A-B\|_2$.
No eigenvalue of the physical $\rho$ has been split or truncated.

*Refine at the true cap.* Refine any subsequence so that $\mathcal C$
is fixed and, for every $j\in W$, either $v_j\to0$ (the set $N_0$)
or $v_j\ge\delta_0>0$ (the set $N_+$). Finiteness permits a common
$\delta_0$. On $N_+$, (447.24) now has error $o(a)$: it is
$O(a/\beta)$ for $d_j\ge1/4$, and otherwise at most
$Ce^{-3\beta/4}[1+(\beta/\delta_0)^N]$. Thus

$$
R_j\ge c d_jw_j-o(a)\qquad(j\in N_+).
\tag{447.28}
$$

On $N_0$, factor the reordered literal jump as
$J_j=P_j^U\otimes J_j^W$. At the reference $D_U\otimes P$ both
directed mixed traces are exactly
$|\langle\xi,J_j^W\xi\rangle|^2$, since

$$
\operatorname{Tr}D_U^{1-\theta}P_j^UD_U^\theta(P_j^U)^*
 =\operatorname{Tr}D_U=1.
\tag{447.29}
$$

The other ordering of the exponents has the same value. Positive
matrix powers are uniformly continuous on fixed-dimensional positive
contractions for exponents in $[\epsilon,1-\epsilon]$.
Thus (447.27) replaces each actual mixed trace by this value with an
$o(1)$ error, without a lower spectral bound for $D_U$. On $N_0$,
the coefficients $q_j^\theta/a$ and $q_j^{1-\theta}/a$ are bounded,
and, uniformly also for exponents crossing $1/2$,

$$
\frac{1-g}{a}\to1,\qquad \frac{q_j}{a}\to0,\qquad
\frac{q_j^\theta+q_j^{1-\theta}}{a}\to1.
\tag{447.30}
$$

Write $w_j^\xi=\langle\xi,Q_j^W\xi\rangle$. Equation (447.27)
gives $w_j-w_j^\xi=o(1)$, and the two bit sectors give
$|\langle\xi,J_j^W\xi\rangle|^2\le w_j^\xi(1-w_j^\xi)$.
The exact field (447.22) therefore yields

$$
R_j\ge c_pgd_jw_j+c_pa(w_j^\xi)^2-o(a)
\qquad(j\in N_0).
\tag{447.31}
$$

This includes every exact cap site $t_j=\beta$. In particular no
artificial cap or offset bounded away from zero has been substituted.
Combining (447.23), (447.28) and (447.31) gives

$$
\begin{aligned}
\Delta\ge{}&\tfrac14E_U+\alpha b_0S(\tau)
  +c\sum_{j\in N_+}d_jw_j\\
 &+\sum_{j\in N_0}[c_pgd_jw_j+c_pa(w_j^\xi)^2]-o(a).
\end{aligned}
\tag{447.32}
$$

Every displayed term is nonnegative. The upper bound in (447.16)
forces $E_U=o(a)$, $S(\tau)=o(\beta a)$, $\Delta=o(a)$ and $w_j^\xi\to0$ on $N_0$.
On $N_+$, the bootstrap gives
$w_j\le C\beta a/\delta_0\to0$, and (447.27) gives
$w_j^\xi\to0$ there as well. Since the empty-bit projections commute,

$$
1-|\langle1_W,\xi\rangle|^2\le\sum_{j\in W}w_j^\xi\to0.
\tag{447.33}
$$

Thus $P\to|1_W\rangle\langle1_W|$. The Gibbs product $D_W$ has
total empty-bit mass at most $\sum_Wq_j=O(a/\beta)$, so (447.27)
gives $\|\rho-D_U\otimes D_W\|_1\to0$. Undo Lemma 447.2 to
obtain both trace-norm assertions in (447.18). Each initial subsequence
has the refinement used here, so the conclusions hold along the full
family, including moving active sets and signs.

*Return to the original slow prefix and rerun on the actual marginal.*
Since every $E_i\ge0$ and the transport left $S$ untouched,
$E_S\le E_U=o(a)$. Apply the original-prefix estimates (445.20),
with the original independent $T=o(\beta)$, to get

$$
D_s\le C(1+T)E_S=o(\beta a),\qquad
I\le E_S[\log(1/E_S)+C]=o(\beta a).
\tag{447.34}
$$

These bounds concern the original density and its actual marginals.
Their ingredients are the signed root projection on $S$, the scalar
relative-entropy/Hellinger comparison, and the canonical purification
$\operatorname{vec}\sqrt\rho$. Projection of its $SS'$ factor onto
$\operatorname{vec}\sqrt{D_S}$ has failure probability $h_S\le E_S$;
pinching bounds its $SS'$ entropy by
$h_2(h_S)+h_S\log(d_S^2-1)$. In this purification the $S$ and $S'$
marginal spectra coincide, giving $I(S:FF')=S(SS')$; data processing
bounds the actual $I(S:F)$. For its asserted scale, write $E_S=au$,
$u\to0$, and use $\log(1/a)=O(\beta)$ and $u\log(1/u)\to0$.
The empty-prefix quantities are zero.

For clarity the required fast energy comparison holds at the exact
original signs. Twirl $S$ over its Pauli group. Each Pauli conjugates
$P_j^S$ by a scalar sign, so joint concavity of each directed mixed
trace shows that this twirl cannot increase $E_j$. The twirled density
is $I_S/d_S\otimes\sigma$. The prefix mixed factor equals one for
both $I_S/d_S$ and $D_S$, since each commutes with $P_j^S$.
Their linear terms also agree. Hence

$$
E_j(\rho)\ge E_j(D_S\otimes\sigma)=E_j^F(\sigma),
\qquad H_F\ge0.
\tag{447.35}
$$

The exact entropy chain rule, with the physical reference unchanged,
gives the original reset identity

$$
\Delta-\Delta_F(\sigma)=E_S-\alpha(D_s+I)+H_F.
\tag{447.36}
$$

Consequently $\Delta_F(\sigma)\le\Delta+\alpha(D_s+I)=o(a)$.
Apply the proof through (447.32) to this actual $\sigma$ with empty
original prefix, the same suffix temperatures and actual cap, and the
same $\beta,g,\alpha,D_F$. Its active sites are again moved first by
suffix-only adjacent gauges. Every hypothesis of (447.19)–(447.32)
still holds, with $D_S=1$ and no slow-prefix condition to check.
That argument precedes and uses none of the reset conclusions; it gives
$\Delta_F\ge-o(a)$. Thus $\Delta_F=o(a)$. Now (447.36) gives
$\mathfrak R_S=o(a)$ and $H_F=o(a)$, proving (447.18). $\square$

**Endpoint and scope.** The Gibbs example at the end of §446, with
$t_1=t_2=\mu\beta/2$ and $t_3=\beta$, is included for every literal
sign and every compact interior exponent, including $p=2$. Here the
first two sites belong to $U$, and their exact two-bit Gibbs product
retains the double-flip mass $q_1q_2/[(1+q_1)(1+q_2)]$ and its
normalization. Nothing labels that mass an $o(a)$ residual debt.
The same proof covers bounded suffix temperatures, zero parameters,
arbitrarily small positive slopes and moving nonuniform scales.

When suffix temperatures remain bounded, $D_F$ need not approach a pure
state. Accordingly the unconditional conclusion is trace convergence to
the actual $D_F$, with full occupation added only if $t_{\min}\to\infty$.
The exact reduced spectral comparison below gives the applicable entropy
and low-weight expansions. The general interior-exponent finite-temperature
inequality (3.54) and its exact time condition remain open.

The predecessor statements (443.2), (444.2), (445.13) and (446.3) all
retain fast-temperature restrictions absent from (447.16). The signed
root gap itself is inherited from (441.4)–(441.5); the new step is
(447.5)–(447.13) and its use on the enlarged thermal prefix. Wu v1
Remark 3.15 supplies the original problem and coefficient, rather than
this asymptotic reset theorem. A targeted search of these theory
predecessors and the local Wu library found no identical theorem;
Independent Codex CLI and GPT Pro checked the signed permutation, actual
cap estimate and reduced rerun. The local charge estimate (447.13) uses
the two-sector calculation supplied in the independent audit.

**Corollary 447.4 (Physical rare events and copies of the actual reset).**
In the reordered coordinates let $U$ comprise the original prefix and the
fast sites absorbed into the prefix in the preceding proof. Put
$h=\|\sqrt\rho-\sqrt{D_U}\otimes V\|_2^2=o(a)$.
For a projection $Q$ on $U$, lifted by the identity on the remaining
sites, let $w=\operatorname{Tr}\rho Q$ and $d=\operatorname{Tr}D_U Q$.
Then
$$
|w-d|\le 2\sqrt{dh}+h+hd .
$$
For a physical diagonal event, this statement holds in the original
coordinates as well. In particular, two fast sites with
$t_i=\mu\beta/2+O(1)$ have simultaneous empty-bit probability
$q_1q_2/[(1+q_1)(1+q_2)]+o(a)$ in the actual fast marginal.

For the original initial prefix $S$, put $h_S$ equal to its own squared
root projection error. Then $h_S=o(a)$ and for every integer $N\ge1$
and common channel $\Lambda_N$,
$$
\left\|\Lambda_N\bigl(\rho^{\otimes N}\bigr)-
       \Lambda_N\bigl((D_S\otimes\rho_F)^{\otimes N}\bigr)\right\|_1
\le \min\{2,4\sqrt{Nh_S}\}.
$$
Thus the error tends to zero uniformly over bounded $Na$.

**Proof.** The square-root masses $\sqrt w$ and $\sqrt{(1-h)d}$
are the Hilbert–Schmidt norms of $Q\sqrt\rho$ and
$Q(\sqrt{D_U}\otimes V)$. Their difference is at most $\sqrt h$.
Squaring and using $b_0=1-h$ gives the probability bound. The
controlled-phase conjugations preserve diagonal occupation events. At the
stated temperature the two physical empty-bit Gibbs probability is of
order $a$, which makes every error term $o(a)$.

For the original prefix let $Y_S=\sqrt{D_S}\otimes V_S$ and
$\tau_S=V_S^2/(1-h_S)$. The normalized vectorizations of
$\sqrt\rho$ and $Y_S/\sqrt{1-h_S}$ purify $\rho$ and
$D_S\otimes\tau_S$, with inner product $\sqrt{1-h_S}$ by orthogonal
projection. Their tensor powers give trace distance at most
$2\sqrt{1-(1-h_S)^N}$. The same bound holds after the product of the
channels that trace out $S$ and prepare $D_S$, which maps $\rho$ to
$D_S\otimes\rho_F$ and fixes $D_S\otimes\tau_S$. Contractivity and the
triangle inequality give the stated estimate. $\square$

**Corollary 447.5 (Actual reduced spectrum and exact Gibbs entropy).**
Let $b=\max\{a,\max_{j\in F}q_j\}$ and write the eigenvalues in
decreasing order. Then
$$
\begin{gathered}
\|\sqrt{\lambda(\sigma)}-\sqrt{\lambda(D_F)}\|_{\ell^2}=o(\sqrt a),\\
1-\lambda_{\max}(\sigma)
 =1-\lambda_{\max}(D_F)+o(\sqrt{ab}),\qquad
S(\sigma)=S(D_F)+o(\beta\sqrt{ab}).
\end{gathered}
$$
At the precision in the second line, the exact Gibbs tail can be
replaced by $\sum_F q_j$ precisely when $b^3=o(a)$.

**Proof.** In the actual empty-prefix rerun retain the positive
$\alpha b_0 S(\tau)$ term through the refined cap estimate.
It gives $S(\tau)=o(\beta a)$ and
$1-\lambda_{\max}(\tau)=o(a)$ by the same entropy inversion.
In these coordinates the remaining sites have total Gibbs tail
$O(a/\beta)=o(a)$. The squared distance between the square-root
spectra of $\tau$ and this remaining Gibbs density is $o(a)$,
since both tails have that weight and their leading coordinates
tend to one. Tensoring with the same active Gibbs factor preserves
the square-root spectral distance before sorting. Sorting can only
decrease it by the rearrangement inequality.
The actual normalized product root $Y/\sqrt{b_0}$ differs from
$\sqrt\sigma$ in Hilbert–Schmidt norm by $o(\sqrt a)$.
Hoffman–Wielandt therefore proves the first line, also after undoing
the physical permutation.

Write $z,z_F$ for the two eigenvalue tails. The norm of their
square-root tail vectors differs by $o(\sqrt a)$. As $z_F=O(b)$,
both are $O(\sqrt b)$. Cauchy–Schwarz now bounds the sum of absolute
differences of the tail eigenvalues by $o(\sqrt{ab})$. The top
eigenvalue difference is bounded by this same sum. The classical
finite-dimensional entropy continuity bound applied to the two
spectra gives an error $o(\beta\sqrt{ab})$ because
$\log(1/\sqrt{ab})=O(\beta)$.

Finally, with $q_*=\max_Fq_j$, the exact Gibbs tail is
$z_F=1-\prod_F(1+q_j)^{-1}$. The bounds
$z_F\le\sum_Fq_j/(1+q_j)$ and the elementary finite-product expansion
give
$$
\frac{q_*^2}{1+q_*}\le\sum_Fq_j-z_F\le C_F q_*^2.
$$
For $b=q_*$ their ratio to $\sqrt{ab}$ is comparable to
$\sqrt{b^3/a}$. On the branch $b=a$ both ratios tend to zero.
This proves the stated criterion. The exact Gibbs state with a fast
site at $t=0$ can have a multiple top eigenvalue, which explains the
use of eigenvalue tails at arbitrary temperatures. $\square$

## 追加锚（本行以下为增补区）

## 448. Exact signed quadratic reduction and quantitative prefix stability at p=2

This section uses Lemma 447.1 at Theory commit `3e53f0a94dd830a106acfc90709a9c409b6616fa`. The finite signed-spin
positivity theorem is due to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), Proposition 3.3 and
the proof of Corollary 3.11. The result established here is an explicit state-dependent stability estimate for
a separated prefix.

**Theorem 448.1 (positive quadratic split and prefix coercivity).**
Use ordinary trace and natural logarithms on $m$ qubits, arbitrary literal pair signs, and the physical order
and jumps of (447.1). Set

$$
q_i=e^{-t_i},\quad r_i=\sqrt{q_i},\quad D=\bigotimes_i d_{t_i},\quad
\beta=\max_i t_i>0,\quad g=\tanh(\beta/4),\quad\alpha=2g/\beta.
\tag{448.1}
$$

All temperatures are finite and nonnegative. For Hermitian $A$ put

$$
L_i(A)=AJ_i-r_iJ_iA,\qquad F_i(A)=\frac{2\|L_i(A)\|_2^2}{1+q_i}.
\tag{448.2}
$$

For every density $\rho$, of any rank, $X=\sqrt\rho$ satisfies exactly $E_i(\rho)=F_i(X)$ for the physical
energy (447.2) at $p=2$. Write $E_U=\sum_{i\in U}E_i(\rho)$ and $\Delta=\sum_iE_i(\rho)-\alpha D(\rho\Vert
D)$. Let $U$ be an initial prefix, $W$ its complement, and assume

$$
C_m=3+m(\log2+2/e),\qquad B>2C_m,\qquad
t_i\le\beta-B\ (i\in U),\qquad \max_{j\in W}t_j=\beta.
\tag{448.3}
$$

An empty $U$ is allowed. In particular, taking all sites below the cutoff leaves every actual cap site in $W$;
§447.2 permits this physical ordering. Use precisely the root compression of §447.1:

$$
G=\sqrt{D_U},\quad V=\operatorname{Tr}_U[(G\otimes I)X],\quad
Y=G\otimes V,\quad Z=X-Y,\quad h=\|Z\|_2^2,\quad
b_0=\operatorname{Tr}V^2=1-h>0,\quad\tau=V^2/b_0.
\tag{448.4}
$$

Here $V\ge0$, and $b_0>0$ follows from $G>0$ and $X\ne0$. Define $\Delta_W(\tau)=\sum_{j\in W}E_j^W(\tau)
-\alpha D(\tau\Vert D_W)$ with the restricted literal signs and the same $\beta,g,\alpha$. Then

$$
\Delta\ge b_0\Delta_W(\tau)+\frac{B-2C_m}{\beta}E_U,
\qquad 0\le h\le E_U\le\frac{\beta\Delta}{B-2C_m},
\qquad\Delta_W(\tau)\ge0.
\tag{448.5}
$$

The state $\tau$ is a root compression; it is generally different from the actual marginal $\rho_W$. No
replacement of that marginal is implicit.

**Proof.** Root orthogonality means $R(Z):=\operatorname{Tr}_U[(G\otimes I)Z]=0$. For $i\in U$, $L_i(Y)=0$, so
$E_i(\rho)=F_i(Z)$. For $j\in W$ write $J_j=P_j^U\otimes J_j^W$. Since $[P_j^U,G]=0$,

$$
L_j(Y)=GP_j^U\otimes(VJ_j^W-r_jJ_j^WV),\qquad
E_j(\rho)=b_0E_j^W(\tau)+F_j(Z).
\qquad \sum_iE_i(\rho)=b_0\sum_{j\in W}E_j^W(\tau)+\sum_iF_i(Z).
\tag{448.6}
$$

Indeed the two Hilbert–Schmidt cross pairings contract on $U$ to $\operatorname{Tr}_U[GP_j^UZP_j^U]=R(Z)$ and
$\operatorname{Tr}_U[GP_j^UP_j^UZ]=R(Z)$. Both vanish as complex pairings. Thus (448.6) is an exact sum of
nonnegative quadratic energies, with every sign retained. Likewise, for every Hermitian $A$ on $W$,

$$
\operatorname{Tr}\rho(I\otimes A)
=b_0\operatorname{Tr}\tau A+\operatorname{Tr}Z^2(I\otimes A).
\tag{448.7}
$$

The signed kernel projections from §447.1 commute: in each matrix-unit XOR block they either vanish or project
distinct common bits onto their thermal vectors with the prescribed parity signs. Their joint prefix range is
$G\otimes\operatorname{Herm}(W)$. Their individual complementary projection costs are bounded by $F_i$, and
their product projects $X$ to $Y$. Hence $h\le\sum_{i\in U}F_i(X)=E_U$, without a temperature restriction.

The sharper charge is valid for **every Hermitian remainder**, with no positivity assumption on $Z$. In the
bit-$i$ sectors write $Z=\left(\begin{smallmatrix}A&H\\H^*&K\end{smallmatrix}\right)$ and
$J_i=\left(\begin{smallmatrix}0&P_i\\0&0\end{smallmatrix}\right)$, and put $K'=P_iKP_i^*$. Block
multiplication gives

$$
\tfrac12F_i(Z)=\|H\|_2^2+\frac{\|A-r_iK'\|_2^2}{1+q_i},\qquad
\operatorname{Tr}Z^2Q_i=\|A\|_2^2+\|H\|_2^2.
\tag{448.8}
$$

The charge minus $F_i(Z)/2$ has matrix $\left(\begin{smallmatrix}q_i&r_i\\r_i&-q_i
\end{smallmatrix}\right)/(1+q_i)$ on $(A,K')$, with largest eigenvalue $\eta_i=\sqrt{q_i/(1+q_i)}$. Since
$\|A\|_2^2+\|K'\|_2^2\le h$,

$$
\operatorname{Tr}Z^2Q_i\le\tfrac12F_i(Z)+\eta_i h,
\qquad 3h+\operatorname{Tr}Z^2(-\log D)
\le\tfrac12\sum_i t_iF_i(Z)+C_mh.
\tag{448.9}
$$

Here $-\log D=\sum_i[t_iQ_i+\log(1+q_i)I]$, $t_i\eta_i\le t_ie^{-t_i/2}\le2/e$, and $\log(1+q_i)\le\log2$.
This uses the two-sector charge, without a Young-inequality enlargement of the coefficient of $t_iF_i(Z)$.

For $f(x)=x^2\log x^2$, $f(0)=f'(0)=0$ and $f''\le6$ on $(0,1]$. The scalar Taylor bound summed in the two
spectral bases of the positive contractions $X,Y$ gives $\operatorname{Tr}f(X)\le
\operatorname{Tr}f(Y)+\operatorname{Tr}f'(Y)Z+3h$. Root orthogonality cancels the $W$ linear term, while the
$\log D_U$ linear term cancels the cross potential exactly. Using (448.7) yields

$$
D(\rho\Vert D)\le b_0D(\tau\Vert D_W)+b_0\log b_0
                         +3h+\operatorname{Tr}Z^2(-\log D).
\tag{448.10}
$$

The conventions $x\log x=0$ at zero include singular states. Combining (448.6), (448.9) and (448.10), paid
once for all modes, gives

$$
\Delta\ge b_0\Delta_W(\tau)-\alpha b_0\log b_0
 +\sum_i\left(1-\frac{gt_i}{\beta}\right)F_i(Z)-\alpha C_mh.
\tag{448.11}
$$

Every quadratic coefficient is at least $1-g>0$ at finite $\beta$. On $U$ it is at least $B/\beta$. Discard
the nonnegative $W$ terms and $-b_0\log b_0$, and use $g\le1$, $h\le E_U$ to obtain the first inequality in
(448.5). No large-$\beta$ hypothesis is needed.

To justify reduced positivity, identify the generator, including its signs. For $Q=JJ^*$ the positive
Heisenberg generator is

$$
\mathcal L_{J,q}(A)=\frac{\{Q+q(I-Q),A\}-2JAJ^*-2qJ^*AJ}{1+q}.
\tag{448.12}
$$

Wu's recursion (3.24)–(3.27) gives suffix jumps $K_i=e_i\prod_{l>i:\varepsilon_{il}=-1}Z_l$ for this
generator: the recursion's $\operatorname{diag}(I,u_n)$ adds $Z_n$ to exactly the older jumps with a negative
edge, and its new last jump is local. With $n_i=|1\rangle\langle1|_i$, set
$C=\prod_{i<j:\varepsilon_{ij}=-1}(-1)^{n_in_j}$. Then $CD=DC$, $C^2=I$, and $CJ_iC=K_i$. This transports the
prefix convention to Wu's signed convention, preserving $D$ and entropy. Moreover, for $A=D^{-1/4}XD^{-1/4}$
direct expansion gives

$$
\operatorname{Tr}X D^{1/4}\mathcal L_{J_i,q_i}(A)D^{1/4}=F_i(X).
\tag{448.13}
$$

Thus Wu's energy has precisely our normalization: $pp'/4=1$ at $p=2$. His parameters are $\mu_i^4=e^{t_i}$, so
his reference is exactly $D$. Proposition 3.3 asserts, for every finite sign system,
$\|\Phi_{s(r)}(A)\|_{r,D}\le\|A\|_{2,D}$ for $r\ge2$, where $s(r)=\tfrac12\log\mathcal B_r(\beta)$ and
$\mathcal B_r(\beta)=\sinh(\beta/(2r'))/\sinh(\beta/(2r))$. The proof of Corollary 3.11 explicitly
differentiates this finite-spin estimate to obtain $\alpha_2(\mathcal L_m^\varepsilon)\ge2g/\beta$. Indeed the
right derivative at $r=2$ gives

$$
\frac{\operatorname{Ent}_{2,D}(A)}4
 \le s'(2)\mathcal E_{2,D}(A),\qquad 4s'(2)=\frac{\beta}{2g}.
\tag{448.14}
$$

Our $A$ has weighted squared norm one, entropy $D(\rho\Vert D)$, and energy $\sum_iF_i(X)$ by (448.13).
Approximation by $A+\epsilon I$ and finite-dimensional continuity include every positive semidefinite $A$. The
same argument on $W$ gives $\Delta_W(\tau)\ge0$, with its actual cap still $\beta$. Consequently (448.5)
follows in full. $\square$

**Corollary 448.2 (trace control of the actual prefix reset).**
For the actual $\sigma=\rho_W$ and $T_U\rho=D_U\otimes\sigma$,

$$
\|\rho-T_U\rho\|_1\le\min\left\{2,4\sqrt h\right\}
 \le\min\left\{2,4\sqrt{\frac{\beta\Delta}{B-2C_m}}\right\}.
\tag{448.15}
$$

To prove it, normalized vectorizations of $X$ and $Y/\sqrt{b_0}$ have overlap $\sqrt{1-h}$ and purify $\rho$
and $D_U\otimes\tau$. Their trace distance is at most $2\sqrt h$. Partial trace and the triangle inequality
then give (448.15) for the true marginal $\sigma$. If $U$ enlarges an original initial prefix $S$, use only
swaps in $S^c$. The nested root projections give $h_S\le h$, so the same bound holds for the original reset
$T_S\rho=D_S\otimes\rho_{S^c}$ after undoing the swaps. For $N$ copies and any common channel, the
corresponding bound is $\min\{2,4\sqrt{N\beta\Delta/(B-2C_m)}\}$: use purification overlap $(1-h_S)^{N/2}$,
reset contractivity, and $1-(1-h_S)^N\le Nh_S$.

Full finite-system $p=2$ positivity, including repeated cap sites, is already Wu's theorem and requires no
$B$-gap; at $\beta=0$ its coefficient is $\alpha=1/2$ by continuity. The additional result here is (448.5) and
its quantitative control of an actual prefix reset. It neither establishes nor claims the sharp
all-real-exponent inequality.

## 追加锚（本行以下为增补区）

## 449. The signed quadratic prefix split fails at every other real exponent

Use the physical energy (447.2) with ordinary trace and
$\theta=1/p$ for $p>1$. The two-mode example below tests the
quadratic split (448.6) at a faithful state and positive temperatures.
The original sharp hypercontractivity question is Conjecture 3.14
of Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for
q-Araki-Woods Ornstein-Uhlenbeck Semigroups*. [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1)

**Proposition 449.1 (Strict failure of the quadratic Taylor lower bound).**
For every real $p>1$ with $p\ne2$, the two-mode signed model with
both temperatures $\log4$ has faithful densities arbitrarily close
to a product prefix reset for which the actual prefix remainder
is strictly less than its quadratic Taylor term. In the same
family at $p=2$ the exact split (448.6) holds.

*Proof.* In the ordered two-mode basis $00,01,10,11$ set
$J_1=e\otimes I$ and $J_2=\operatorname{diag}(1,-1)\otimes e$,
as in (447.1) with negative commutation sign. For $-1/2<s<2$ let

$$
N_s=10+5s^2,\qquad
X_s=\operatorname{diag}(1+2s,1,2-s,2)/\sqrt{N_s},
\qquad \rho_s=X_s^2 .
$$

The first-mode root projection in (448.4) sends $X_s$ to
$Y_s=\operatorname{diag}(1,1,2,2)/\sqrt{N_s}$. Indeed the
first-mode Gibbs square root is $\operatorname{diag}(1,2)/\sqrt5$,
and the two prefix blocks of $X_s$ contract against it to
$\sqrt5 I/\sqrt{N_s}$. Hence $Z_s=X_s-Y_s=
s\operatorname{diag}(2,0,-1,0)/\sqrt{N_s}$, the projected weight
is $b_s=10/N_s$, and the reduced source is $\tau=I/2$.

Put $a=2/p$, $c_p=2/[a(2-a)]$, and
$f_a(u,v)=u^2+v^2-u^av^{2-a}-u^{2-a}v^a$.
At these temperatures each edge from a zero bit to a one bit
contributes $4c_pf_a(u,v)/[5N_s]$, with $u$ the zero-bit entry
of $\sqrt{N_s}X_s$ and $v$ half the one-bit entry. This follows
from (447.2) since $q_i=1/4$ and the real powers of the root
give $u^av^{2-a}$ and $u^{2-a}v^a$. The signed jump and its
adjoint occur together in each mixed trace, so the sign squares
to one on these diagonal states. The stationary first-mode
edge contributes zero. The other first-mode edge and the two
second-mode edges give

$$
\begin{aligned}
\mathcal R_p(s)
&:=N_s[ E_{1,p}(\rho_s)+E_{2,p}(\rho_s)-b_sE_p^W(\tau)]\\
&=\frac{4c_p}{5}\left[
 f_a(1+2s,1-s/2)+f_a(1+2s,1/2)+f_a(2-s,1)
              -5f_a(1,1/2)\right].
\end{aligned}
\tag{449.1}
$$

The last term is the exact second-mode energy of the projection,
as its two pairs give $f_a(1,1/2)+f_a(2,1)=5f_a(1,1/2)$.
The Taylor coefficients of (449.1) at zero are

$$
\begin{aligned}
\mathcal R_p(s)&=A_p s^2+B_p s^3+O(s^4),\\
A_p&=10+2c_p[2-a(a-1)2^{a-2}-(2-a)(1-a)2^{-a}],\\
B_p&=2(1-a)(2^{-a}-2^{a-2}).
\end{aligned}
$$

For the first term of (449.1), the coefficients of $s^2,s^3$
in $f_a(1+2s,1-s/2)$ are $25a(2-a)/4$ and zero.
For the other varying terms these coefficients follow by
expanding the powers at $1$ and $2$. The linear terms cancel.
The coefficient $B_p$ is positive whenever $a\ne1$ since
$2^{-a}/2^{a-2}=2^{2(1-a)}$. Thus sufficiently small negative
$s$ give $\mathcal R_p(s)<A_ps^2$. At $a=1$, $f_a(u,v)=(u-v)^2$
and (449.1) gives $18s^2$ exactly. Any quadratic form of $Z_s$,
multiplied by $N_s$, would be proportional to $s^2$.
Moreover $B_p=(\log2)(p-2)^2/2+O((p-2)^3)$ at $p=2$. This
identifies the obstruction at exponents arbitrarily close to
two and the vanishing of its first exponent derivative.

For an explicit witness use $p=4$ and $s=-1/10$. Then
$A_4=(62-5\sqrt2)/3$ and

$$
\mathcal R_4(-1/10)-A_4/100
=\frac{27130-5920\sqrt{21}+60125\sqrt2
             -4160\sqrt{10}-4960\sqrt{210}}{7500}
< -\frac{156140379317}{750000000000000}<0.
$$

The rational upper bound follows by enclosing each square root
between consecutive multiples of $10^{-12}$ and choosing the
endpoint according to the sign of its coefficient. $\square$

A general real-exponent proof of the finite signed-spin inequality
(3.54) still requires a bound on the physical mixed-power remainder.
The example identifies the cubic contribution that any such bound
must accommodate near this prefix reset.

## 追加锚（本行以下为增补区）

## 450. The nonquadratic signed prefix remainder on faithful root bands

Use the jumps and physical energies (447.1)–(447.2), with arbitrary
finite nonnegative temperatures and pair signs. Fix an initial prefix
$U$ and its complement $W$. Write $G=sqrt{D_U}$ and fix a faithful
suffix density $\tau$. Let $Y=G\otimes\sqrt\tau$. For Hermitian $H$
satisfying $\operatorname{Tr}_U[(G\otimes I)H]=0$, put
$u=\|H\|_2$, $b=(1+u^2)^{-1}$ and $\rho=b(Y+H)^2$. For sufficiently
small $u$, the actual prefix root compression of $\rho$ has weight
$b$ and reduced state $\tau$.

**Theorem 450.1 (Even exponent dependence of the signed higher remainder).**
Fix $0<a_0<1$ and a positive lower bound $\lambda$ for the minimum
eigenvalue of $Y$. At fixed matrix dimension, let $a=2/p-1$,
$|a|\le a_0$, and $u\le\lambda/4$. With $A_p(H)$ the quadratic
Taylor term of the unnormalized physical energy at $Y$, one has

$$
\left|(1+u^2)\left[\sum_i E_{i,p}(\rho)
                   -b\sum_{j\in W}E^W_{j,p}(\tau)\right]-A_p(H)\right|
   \le C a^2 u^3 .
\tag{450.1}
$$

The constant depends only on the dimension, $\lambda$ and $a_0$.
The entropy $D(\rho\Vert D)$ has the following compatible estimate.
Set $\alpha_p=c_p g_p(\beta)/\beta$ at $\beta=\max_i t_i$, with its
continuous value at zero. Let $B(H)$ be the quadratic Taylor term
of the mass-corrected entropy at $Y$. Then

$$
(1+u^2)\left[\sum_i E_{i,p}(\rho)-\alpha_p D(\rho\Vert D)\right]
\ge \delta_p + A_p(H)-\alpha_p B(H)
         -C' (a^2+\alpha_p)u^3 ,
\tag{450.2}
$$

where $\delta_p=\sum_{j\in W}E^W_{j,p}(\tau)-
\alpha_p D(\tau\Vert D_W)$. Here $C'$ may also depend on
$\|\log D_W\|$. The exponent order in (450.1) and the
order in $u$ are achieved jointly along the path of Proposition 449.1.

*Proof.* Define the homogeneous energy $\mathcal E_p(X)$ by (447.2)
with $\rho=X^2$ and with the complement term
$\operatorname{Tr}X^2(I-Q_i)$, so it is quadratic under scalar
multiplication of $X$. Define the mass-corrected entropy by

$$
\mathcal U(X)=\operatorname{Tr}X^2(2\log X-\log D)
            -\operatorname{Tr}X^2\log\operatorname{Tr}X^2.
$$

At $Y$ the prefix energies vanish because each prefix mode is in
its Gibbs density. Each suffix jump is a product of a prefix
diagonal sign and the suffix jump. Since the sign commutes with $G$
and squares to one, every mixed trace of the suffix energy contracts
on the prefix to $\operatorname{Tr}G^2=1$. Thus $\mathcal E_p(Y)$ is
the suffix energy and $\mathcal U(Y)=D(\tau\Vert D_W)$.

The first derivative of each prefix energy vanishes, because it is
nonnegative on positive roots and achieves zero at $Y$. To see
nonnegativity, expand in an eigenbasis of $X$ and apply weighted
arithmetic–geometric mean to the two mixed powers on each matrix
element of the jump. Their sum is at most $x_i^2+q x_j^2$ for
root eigenvalues $x_i,x_j$ and thermal weight $q$. Summing the
occupation contributions gives the claim. For each
suffix term, use the diagonal basis of $G$ with eigenvalues $g_i$.
Only diagonal prefix blocks $H_{ii}$ contribute to a linear trace,
because $Y$ and the suffix jump are block diagonal in that basis.
The diagonal blocks of the differential of $X^r$ are
$g_i^{r-1}d(X^r)_{\sqrt\tau}[H_{ii}]$. In the first mixed trace,
the other power has exponent $2-r$ and contributes $g_i^{2-r}$.
Both sign factors multiply to one, so the net scalar coefficient
of the linear functional on $H_{ii}$ is $g_i$. The second mixed
trace and the occupation terms have the same contraction. Their
derivatives vanish because $\sum_i g_i H_{ii}=0$. Likewise,
$2\log Y-\log D=I\otimes(\log\tau-\log D_W)$ and
$\operatorname{Tr}Y^2=1$. Differentiating the two log trace terms
and the linear potential gives zero, again by the same contraction.
This proves the two first derivative assertions.

For a Hilbert–Schmidt unit Hermitian transverse direction $K$,
complexify
$F(a,z)=\mathcal E_{2/(1+a)}(Y+zK)$ using principal powers.
Choose $a_0<r<1$ and $R=\lambda/2$. On $|z|\le R$ the Hermitian
part of $Y+zK$ is at least $\lambda I/2$, so its principal logarithm
exists and is uniformly bounded. Indeed the log resolvent formula
gives $\|\log(Y+zK)-\log Y\|\le\log2$ by integrating
$|z|/[(s+\lambda-R)(s+\lambda)]$. The remaining powers in the
energy have exponents $1\pm a$, thermal weights $q_i^{(1\pm a)/2}$,
and prefactor $2/(1-a^2)$. The two thermal weights have modulus
at most one for $|a|\le r$, and the jumps have operator norm at
most one. The resulting holomorphic function has an absolute
bound $M$ on the indicated polydisk in terms of dimension,
$\lambda$ and $r$.

The symmetry exchanging the two mixed traces makes $F$ even in
$a$. At $a=0$ the signed energy is exactly quadratic in the root
by Theorem 448.1. For $F(a,z)=\sum_{j,k} c_{jk}a^jz^k$, Cauchy's
estimate gives $|c_{jk}|\le M r^{-j}R^{-k}$. For all $k\ge3$ the only
possibly nonzero $j$ are even and at least two. Therefore, for
$z=u\le R/2$, the sum of those terms is at most

$$
M\frac{a^2}{r^2-a^2}\frac{(u/R)^3}{1-u/R}.
$$

This proves (450.1) with the exact quadratic term. The entropy
is holomorphic on the same $z$ disk because
$\operatorname{Tr}(Y+zK)^2=1+z^2$. Its principal scalar logarithm
is regular on that disk. For the prefix,
each factor's smallest Gibbs mass is at least $\lambda^2$ since
$\lambda_{\min}(Y)^2=\lambda_{\min}(D_U)\lambda_{\min}(\tau)$.
The suffix potential contributes $\|\log D_W\|$ to the uniform
entropy bound on the disk. Cauchy's estimate bounds the higher entropy terms
by $C'u^3$. Homogeneity of the physical energy and of the
mass-corrected entropy gives (450.2) after multiplying by $1+u^2$.

The cubic coefficient in §449 is $2(1-a_1)(2^{-a_1}-2^{a_1-2})$
with $a_1=1+a$. Its leading term at $a=0$ is $2(\log2)a^2$.
The transverse direction of that path has $u=\sqrt{5/10}|s|$ in
the unnormalized state, and the energies in (449.1) differ from
the present unnormalized energies by the constant factor ten.
Thus this coefficient yields a nonzero limit of the suitably
normalized cubic coefficient. The same two-variable Cauchy
estimate bounds the degree at least four terms by $O(a^2u^4)$,
which gives sharp orders in the simultaneous limit. $\square$

**Proposition 450.2 (Explicit signed positive-deficit neighborhood).**
For the two-mode model of Proposition 449.1, let
$Y=\operatorname{diag}(1,1,2,2)/\sqrt{10}$ and $p=4$. For every
Hermitian prefix-transverse $H$ with $\|H\|_2\le1/16000$, the
actual signed deficit in (450.2) is strictly greater than $1/20$.

*Proof.* In the proof of Theorem 450.1 use $R=1/(2\sqrt{10})$
and $r=3/4$. Then $\|\log(Y+zK)\|\le L=\log(2\sqrt{10})$.
On the complex disks $\|Y+zK\|\le3/2$, so the physical two-mode
energy has modulus at most

$$
M=\frac{16}{1-r^2}\left(\frac94+2e^{4L}\right)=\frac{819776}{7}.
$$

Indeed each trace is bounded by four times the operator norm of
its integrand. The occupation weight matrix $Q_i+q_i(I-Q_i)$ is
a contraction, and each mixed trace product has norm at most
$e^{4L}$. There are two modes and $c_p$ has modulus at most
$2/(1-r^2)$. The entropy has modulus at most
$N=9(2L+\log25)+1=27\log10+1<64$ on the same $z$ disk.
Here $|1+z^2|\le41/40$ and
$|\log(1+z^2)|\le1/39$ bound the mass correction by one.

At the reset the entropy is $\log(5/4)$ and the energy is at least
its value $1/5$ at exponent two by the scalar power comparison
in §447. The sharp coefficient satisfies $\alpha_4\le1/2$,
as follows from $\coth x\ge1/x$ in its hyperbolic-sine formula.
The reset deficit is therefore greater than $7/80$ by
$\log(1+x)<x-x^2/2+x^3/3$ at $x=1/4$.
The first variation is zero. Summing Cauchy's bound for all
terms of degree at least two at $p=4$ gives a deficit loss at most
$2(M+N/2)\|H\|_2^2/R^2$. Here $M+N/2<118000$, so for the
stated radius the loss is less than $59/1600$ and the
unnormalized deficit is greater than $81/1600$. Since
$1+\|H\|_2^2<81/80$, the normalized deficit is greater than $1/20$.

These directions include
$H=s\sigma_x\otimes(I+\sigma_x)/(2\sqrt2)$, where $\sigma_x$
is the qubit bit-flip matrix. It is transverse and has
$\|H\|_2=|s|$. For this direction, the quadratic formula (448.2)
gives a difference of $4s^2/[5(1+s^2)]$ between signed and unsigned
second-mode energies at $p=2$. Indeed the signed jump replaces
the difference $(I+\sigma_x)e-r_2 e(I+\sigma_x)$ by the corresponding
sum after factoring the first-mode matrices, and the cross term
of their squared norms gives this difference at $r_2=1/2$.
$\square$

## 追加锚（本行以下为增补区）

## 451. Exact complex transverse curvature at a collapsing suffix

This section continues §§448–450 as read at Theory commit `91019819c726450b327e3b2ab47ac3b5f93abf07`.
The physical functional and prescribed sharp coefficient are due to Jinsong Wu, *Sharp Logarithmic Sobolev
Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, Remark 3.15, (3.54)–(3.55),
[arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1).
The complex Hessian, spectral obstruction and local deficit proofs below reconstruct the supplied
8 December 2026 `wu-next.txt` research proof; its numerical checks are not premises here.

Use ordinary trace and natural logarithms. For $1<p<\infty$ put

$$
L=\log2,\quad q=\tfrac14,\quad \beta=\log4=2L,\quad p'=\frac p{p-1},\quad
a=\frac2p-1,\quad r=1+a,\quad s=1-a,\quad c=\frac2{1-a^2}.
$$

On the ordered basis $00,01,10,11$ take the literal jumps and reference density

$$
e=|0\rangle\langle1|,\quad P_\varepsilon=\operatorname{diag}(1,\varepsilon),\quad
J_1=e\otimes I,\quad J_2=P_\varepsilon\otimes e,\quad
\varepsilon\in\{-1,1\},\quad D=\operatorname{diag}(1,4,4,16)/25.
\tag{451.1}
$$

Both actual temperatures equal $\beta$. Direct multiplication gives $J_i^2=0$,
$`J_iJ_i^*+J_i^*J_i=I`$, $J_1J_2=\varepsilon J_2J_1$ and $`J_1^*J_2=\varepsilon J_2J_1^*`$.
Thus $\varepsilon=-1$ is the genuine CAR sign. For a positive root $X$ define

$$
\begin{aligned}
\mathcal E_p(X)&=\sum_{i=1}^2\frac c{1+q}\left[
 \operatorname{Tr}X^2(Q_i+q(I-Q_i))
 -q^{r/2}\operatorname{Tr}X^sJ_iX^rJ_i^*
 -q^{s/2}\operatorname{Tr}X^rJ_iX^sJ_i^*\right],\quad Q_i=J_iJ_i^*,\\
\mathcal U(X)&=\operatorname{Tr}X^2(\log X^2-\log D)-n_X\log n_X,
\qquad n_X=\operatorname{Tr}X^2.
\end{aligned}
\tag{451.2}
$$

These are homogeneous of degree two, with $E_p(\rho)=\mathcal E_p(\sqrt\rho)$ exactly (447.2),
since $\theta=1/p=r/2$, and $\mathcal U(X)=n_XD(X^2/n_X\Vert D)$.
For $0<\delta\le1$ and **independent** $w_0,w_1\in\mathbb C$ set

$$
\begin{gathered}
B_\delta=\operatorname{diag}(\delta,1,2\delta,2),\qquad
H(w)=\begin{pmatrix}0&0&w_0&0\\0&0&0&w_1\\\overline w_0&0&0&0\\0&\overline w_1&0&0\end{pmatrix},\\
R=|w_0|^2+|w_1|^2,\quad N=5(1+\delta^2),\quad N_w=N+2R,\quad
\rho_{\delta,w}=(B_\delta+H(w))^2/N_w.
\end{gathered}
\tag{451.3}
$$

If $\sqrt R<\delta$, the two suffix blocks have lower bounds $\delta-|w_0|$ and $1-|w_1|$;
hence the root and density are faithful. With the first qubit as prefix, its actual root compression is

$$
\begin{gathered}
G=\operatorname{diag}(1,2)/\sqrt5,\quad
V=\operatorname{Tr}_{U}[(G\otimes I)\sqrt{\rho_{\delta,w}}]
  =\sqrt5\operatorname{diag}(\delta,1)/\sqrt{N_w},\\
Y=G\otimes V=B_\delta/\sqrt{N_w},\quad Z=H(w)/\sqrt{N_w},\quad
b=\operatorname{Tr}V^2=N/N_w,\quad h=2R/N_w,\quad
V^2/b=\tau_\delta=\operatorname{diag}(\delta^2,1)/(1+\delta^2).
\end{gathered}
\tag{451.4}
$$

Indeed the weighted prefix trace kills $H(w)$, proving exact transversality. The actual suffix marginal is
$\operatorname{diag}(5\delta^2+2|w_0|^2,5+2|w_1|^2)/N_w$, generally different from $\tau_\delta$.

**Theorem 451.1 (exact energy and sharp deficit Hessians).** Put

$$
\begin{gathered}
k=4(\cosh(aL)-1),\quad P=c(1-k),\quad x=\log(2\delta),\\
A_0=P+\frac{4c}5\left[2-\delta^{-1}(k\cosh(ax)+a\sinh(ax))\right],\\
A_1=P+\frac{4c}5\left[\tfrac12-\delta(k\cosh(ax)-a\sinh(ax))\right],\quad
C_\varepsilon=-\frac{4\varepsilon P}5\cosh(ax),\\
A_{p,\delta}(w)=A_0|w_0|^2+A_1|w_1|^2+2C_\varepsilon\operatorname{Re}(w_0\overline w_1),\\
B_0=4\log\delta+6L+2\log5-2\log(1+\delta^2),\quad
B_1=2L+2\log5-2\log(1+\delta^2).
\end{gathered}
\tag{451.5}
$$

Then, uniformly over the complex unit sphere at each fixed $p,\delta$,

$$
\begin{aligned}
\mathcal E_p(B_\delta+H)-\mathcal E_p(B_\delta)&=A_{p,\delta}(w)+O_{p,\delta}(R^2),\\
\mathcal U(B_\delta+H)-\mathcal U(B_\delta)&=B_0|w_0|^2+B_1|w_1|^2+O_\delta(R^2).
\end{aligned}
\tag{451.6}
$$

The coefficient in Wu's (3.55), evaluated at this actual cap, is exactly

$$
\alpha=\alpha_p^*(\beta)
=\frac{pp'}\beta\frac{\sinh(\beta/(2p))\sinh(\beta/(2p'))}{\sinh(\beta/2)}
=\frac{c[\cosh L-\cosh(aL)]}{2L\sinh L}=\frac P{6L}.
\tag{451.7}
$$

Thus for $\Delta_p(\rho)=E_p(\rho)-\alpha D(\rho\Vert D)$ the homogeneous deficit quadratic term is
$Q_{p,\delta}(w)=A_{p,\delta}(w)-\alpha(B_0|w_0|^2+B_1|w_1|^2)$.
Write $\mathbf Q$ for its Hermitian matrix: $Q_{00}=A_0-\alpha B_0$, $Q_{11}=A_1-\alpha B_1$,
$Q_{01}=Q_{10}=C_\varepsilon$. These quadratic terms are one half of the corresponding real Hessians.

*Proof.* Group by the suffix bit. Write $T=\operatorname{diag}(1,2)$ and
$K(z)=\left(\begin{smallmatrix}0&z\\\overline z&0\end{smallmatrix}\right)$, so the blocks are
$A=\delta T+K(w_0)$ and $B=T+K(w_1)$. The second-mode energy is exactly

$$
\frac{4c}5\left[\operatorname{Tr}A^2+\tfrac14\operatorname{Tr}B^2
-2^{-r}\operatorname{Tr}A^sP_\varepsilon B^rP_\varepsilon
-2^{-s}\operatorname{Tr}A^rP_\varepsilon B^sP_\varepsilon\right].
\tag{451.8}
$$

For any real $t$ put $U_t=2^t-1-t$, $V_t=1-2^t+t2^{t-1}$ and $L_t=2^t-1$.
The eigenvalues of $dT+K(z)$ are $d-|z|^2/d+O(|z|^4)$ and $2d+|z|^2/d+O(|z|^4)$.
Their spectral projections give diagonal quadratic coefficients
$d^{t-2}|z|^2\operatorname{diag}(U_t,V_t)$ and off-diagonal linear term $d^{t-1}L_tK(z)$
in $(dT+K(z))^t$. This retains the complex entries $z,\overline z$.
The first-mode occupation coefficient on each block is $5/4$, while

$$
\begin{gathered}
U_r+U_s+2^{-r}V_r+2^{-s}V_s=\tfrac54 k,\qquad L_rL_s=1-k,\\
U_r+2^sV_r=k+a,\qquad U_s+2^rV_s=k-a.
\end{gathered}
$$

Thus each first-mode block contributes $P|z|^2$. In (451.8) the occupation coefficients are $2$ and $1/2$;
the mixed diagonal combinations simplify to

$$
\begin{aligned}
2^{-r}\delta^{-r}(k-a)+2^{-s}\delta^{-s}(k+a)&=\delta^{-1}[k\cosh(ax)+a\sinh(ax)],\\
2^{-r}\delta^s(k+a)+2^{-s}\delta^r(k-a)&=\delta[k\cosh(ax)-a\sinh(ax)].
\end{aligned}
$$

The cross term is $-(8\varepsilon c/5)L_rL_s[2^{-r}\delta^{-a}+2^{-s}\delta^a]
\operatorname{Re}(w_0\overline w_1)$; the bracket is $\cosh(ax)$. This proves the energy coefficients.
For $f(u)=u^2\log u^2$, the coefficient in $\operatorname{Tr}f(dT+K(z))$ is
$[f'(2d)-f'(d)]/d=4\log d+8L+2$.
The potential coefficients in $\operatorname{Tr}H^2\log D$ are $2L-2\log25$ and $6L-2\log25$;
the mass correction contributes $2(\log N+1)$ to each. Subtraction gives $B_0,B_1$.
All functions are real analytic for positive roots. Conjugation by $\operatorname{diag}(1,1,-1,-1)$
sends $H$ to $-H$ and $J_1$ to $-J_1$, fixing $J_2,D$; both functionals are invariant.
There are no odd total degrees, giving the quartic remainders. Finally $pp'=2c$,
$\cosh L=5/4$, $\sinh L=3/4$ give (451.7). $\square$

At $p=2$ the energy form is independent of $\delta$:

$$
A_2(w)=\tfrac{26}5|w_0|^2+\tfrac{14}5|w_1|^2
-\tfrac{16\varepsilon}5\operatorname{Re}(w_0\overline w_1).
$$

Its Hermitian matrix has eigenvalues $2,6$. The sign remains visible for arbitrary relative complex phases.

**Proposition 451.2 (singular obstruction to a uniform relative energy approximation).**
In every neighborhood of $p=2$, no finite $M$ bounds $A_{p,\delta}\le M A_2$ uniformly over
$0<\delta\le1$ and $w\in\mathbb C^2$, even for the CAR sign. In particular the estimate
$|A_{p,\delta}(w)-A_2(w)|\le M|2/p-1|^2A_2(w)$ is impossible, and convergence to $A_2$ is not uniform.

*Proof.* Let $a\to0$ through nonzero values of either sign, $p=2/(1+a)$, $\delta=a^2$,
$\ell=\log(1/|a|)$ and $\kappa=2L^2$. The direction $w=(1,0)$ is differentiated along $H(tw)$
with $|t|<\delta$, so every state used is faithful. Since $x=L-2\ell$ and $ax\to0$,

$$
\begin{gathered}
k\cosh(ax)+a\sinh(ax)=a^2(\kappa+x)+O(a^4(1+|x|^3)),\\
A_{p,a^2}(1,0)=\tfrac{16}5\ell+\tfrac{26}5-\tfrac85(\kappa+L)+o(1),\qquad
\frac{A_{p,a^2}(1,0)}{A_2(1,0)}\sim\tfrac8{13}\ell\longrightarrow\infty.
\end{gathered}
\tag{451.9}
$$

Here division of the Taylor error by $\delta=a^2$ still gives $o(1)$, and $P,c=2+O(a^2)$.
The smallest suffix eigenvalue is $a^4/(1+a^4)$, with both physical temperatures unchanged.
Passing to the normalized root $B_\delta/\sqrt N$ and direction $H(w)/\sqrt N$ divides both
quadratic forms by $N$, preserving the ratio and placing the obstruction precisely in §450's class.
At each fixed $\delta$, the first nonzero exponent coefficients are explicitly

$$
\begin{aligned}
A_0&=\tfrac{26}5+a^2[\tfrac{26}5-2\kappa-\tfrac8{5\delta}(\kappa+x)]+O_\delta(a^4),\\
A_1&=\tfrac{14}5+a^2[\tfrac{14}5-2\kappa-\tfrac{8\delta}5(\kappa-x)]+O_\delta(a^4),\\
C_\varepsilon&=-\tfrac{8\varepsilon}5[1+a^2(1-\kappa+x^2/2)]+O_\delta(a^4).
\end{aligned}
\tag{451.10}
$$

The $a^2$ coefficient in $A_0$ grows as $(8/(5\delta))\log(1/\delta)$; there is no linear exponent term.
This is compatible with §450's even dependence on faithful root bands. It disproves neither a general
one-sided lower energy comparison nor Wu's deficit inequality. $\square$

**Theorem 451.3 (fixed-exponent positive sharp deficit near a collapsing suffix).**
For every fixed $1<p<\infty$ there is $\delta_p>0$ such that for $0<\delta<\delta_p$,
$\mathbf Q_{p,\delta}$ is positive definite on all of $\mathbb C^2$, for either sign.
Writing $\lambda_{p,\delta}>0$ for its least eigenvalue, there is $0<\eta_{p,\delta}<\delta/2$ such that

$$
\Delta_p(\rho_{\delta,w})\ge b\Delta_p^W(\tau_\delta)
 +\frac{\lambda_{p,\delta}}{2N_w}R>0\qquad(R<\eta_{p,\delta}^2),
\tag{451.11}
$$

where $\Delta_p^W(\tau)=E_p^W(\tau)-\alpha D(\tau\Vert d_{\log4})$ uses the single physical suffix jump
and exactly the same coefficient (451.7). The base deficit is itself strictly positive in this range.

*Proof.* For $0<h_0=|a|<1$, strict convexity between $k(0)=0,k(1)=1$ gives $0<k<h_0$.
The nonnegative cosh series also gives $k\le a^2<1$, hence $0<P\le c$. As $\delta\downarrow0$,

$$
\begin{gathered}
Q_{00}\sim\tfrac{2c}5(h_0-k)2^{-h_0}\delta^{-1-h_0},\quad
Q_{11}\longrightarrow b_p:=P[1-\log10/(3L)]+\tfrac{2c}5,\quad Q_{01}=O_p(\delta^{-h_0}),\\
b_p>\tfrac{2c}5-\tfrac P6\ge\tfrac{7c}{30}>0,\qquad
|Q_{01}|^2/Q_{00}=O_p(\delta^{1-h_0})\longrightarrow0.
\end{gathered}
\tag{451.12}
$$

Indeed $k\cosh(ax)+a\sinh(ax)=[(k-h_0)(2\delta)^{-h_0}+(k+h_0)(2\delta)^{h_0}]/2$;
the entropy contribution to $Q_{00}$ is only logarithmic, and the suffix correction to $A_1$ vanishes.
The bound for $b_p$ uses $\log10<(7/2)L$, equivalently $100<128$.
At $a=0$, separately, $Q_{00}=(4/(3L))\log(1/\delta)+O(1)$, $Q_{01}=-8\varepsilon/5$ and
$Q_{11}\to b_2>7/15$. In both cases Young's inequality gives, for sufficiently small $\delta$,

$$
Q_{p,\delta}(w)\ge\tfrac12Q_{00}|w_0|^2+\tfrac12b_p|w_1|^2.
$$

This bound holds for all complex phases, since the cross loss is at most
$(Q_{00}/2)|w_0|^2+(2|Q_{01}|^2/Q_{00})|w_1|^2$.
The base is controlled directly, without an external one-qubit positivity assertion:

$$
\begin{aligned}
E_p^W(\tau_\delta)&=\frac{4c}{5(1+\delta^2)}
 [\delta^2+\tfrac14-2^{-r}\delta^s-2^{-s}\delta^r],\\
D(\tau_\delta\Vert d_{\log4})&=\log(5/4)-\log(1+\delta^2)
 +\frac{2\delta^2}{1+\delta^2}\log(2\delta),\\
\lim_{\delta\downarrow0}\Delta_p^W(\tau_\delta)
 &=c/5-P\log(5/4)/(6L)>c/30.
\end{aligned}
\tag{451.13}
$$

The last inequality uses $P\le c$ and $\log(5/4)<L$; reduce $\delta_p$ to ensure base positivity.
At $B_\delta/\sqrt N=G\otimes\sqrt{\tau_\delta}$ the prefix energy vanishes and the suffix signs
contract to one, so $\mathcal E_p(B_\delta)=NE_p^W(\tau_\delta)$ and
$\mathcal U(B_\delta)=ND(\tau_\delta\Vert d_{\log4})$. Homogeneity and (451.4) therefore give exactly

$$
N_w[\Delta_p(\rho_{\delta,w})-b\Delta_p^W(\tau_\delta)]
=(\mathcal E_p-\alpha\mathcal U)(B_\delta+H)-(\mathcal E_p-\alpha\mathcal U)(B_\delta)
=Q_{p,\delta}(w)+O_{p,\delta}(R^2).
\tag{451.14}
$$

Choose $\eta_{p,\delta}$ small enough that the absolute remainder is at most
$\lambda_{p,\delta}R/2$. Equation (451.11) follows. All expansions are at $\delta>0$;
no differentiability at a singular state or uniform root radius is used. $\square$

**Corollary 451.4 (joint near-quadratic positive deficit).**
On the same path $\delta=a^2$, $p=2/(1+a)$, $a\to0\ne0$, put
$\gamma=16/5+8/(3L)$ and $b_2=14/5-2\log10/(3L)>7/15$. Then

$$
\begin{gathered}
Q_{00}=\gamma\ell+O(1),\quad Q_{11}=b_2+o(1),\quad Q_{01}=-8\varepsilon/5+o(1),\\
Q_{p,a^2}(w)\ge\tfrac\gamma2\ell|w_0|^2+\tfrac{b_2}2|w_1|^2
\quad\text{for all sufficiently small nonzero }|a|.
\end{gathered}
\tag{451.15}
$$

*Proof.* Use (451.9), $B_0=-8\ell+6L+2\log5+o(1)$, $B_1=2\log10+o(1)$ and
$\alpha=1/(3L)+O(a^2)$. For the displayed lower bound, take $Q_{00}\ge3\gamma\ell/4$,
$Q_{11}\ge3b_2/4$ and absorb the mixed term with losses $\gamma\ell/4$ and
$4|Q_{01}|^2/(\gamma\ell)\le b_2/4$ in the two diagonal coefficients.
Formula (451.13) gives $\Delta_p^W(\tau_{a^2})\to2/5-\log(5/4)/(3L)>0$.
Hence (451.14) yields (451.11) along this joint family with a positive, possibly $a$-dependent radius.
The local sharp deficit is positive even where the relative energy ratio diverges. $\square$

The proved class consists of two qubits, both temperatures $\log4$, either literal sign, a diagonal suffix base
of arbitrarily small positive spectrum, and the four real dimensions of independent complex prefix coherences
that preserve the suffix bit. It covers neither suffix-bit-changing coherences nor arbitrary Hermitian transverse
matrices, arbitrary temperatures or dimensions. No spectrum-independent root neighborhood is asserted.
The earlier diagonal cubic obstruction of §449 and the faithful-band bounds of §450 retain their scopes.

The remaining quantifiers in Wu v1 Remark 3.15 are outstanding here: (3.54) with the exact coefficient (3.55)
requires $E_p(\rho)\ge\alpha_p^*(\beta)D(\rho\Vert\bigotimes_i d_{t_i})$ for **every** finite signed-spin
system, every sign pattern, every admissible finite collection $t_i\ge0$ with $\beta=\max_i t_i$,
every positive invertible density and every $1<p<\infty$ (with the continuous coefficient at $\beta=0$).
This section proves that inequality only in the specified local families and neither proves nor refutes its
remaining universal validity with that sharp coefficient, or Conjecture 3.14's exact-time criterion.
Wu's established crossing-$p=2$ and tracial cases, and §448's full finite-system $p=2$ positivity, remain intact;
a local two-qubit calculation does not supply the missing arbitrary-sign, all-input proof.

## 追加锚（本行以下为增补区）

## 452. A uniform one-sided energy Hessian bound and the joint spectral crossover

This section continues §451 as read at Theory commit
`423fdf154f2c6de222acb1a40502c745fe5f18d6`. Its source is the supplied
8 December 2026 `wu-one-sided-crossover.txt` argument, independently
checked and expanded below. The finite signed-spin functional and sharp
coefficient retain their attribution to Jinsong Wu, *Sharp Logarithmic
Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
Remark 3.15, (3.54)–(3.55), [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1).
The estimates below are derived within the physical class of §451.

Use ordinary trace and natural logarithms. Keep exactly the two jumps,
temperatures and Gibbs reference of (451.1):

$$
J_1=|0\rangle\langle1|\otimes I,\qquad
J_2=\operatorname{diag}(1,\varepsilon)\otimes|0\rangle\langle1|,
\quad\varepsilon\in\{-1,1\},\qquad
\beta_1=\beta_2=\beta=\log4,\quad
D=\operatorname{diag}(1,4,4,16)/25.
$$

In particular $\varepsilon=-1$ is the literal CAR sign. Let
$a=2/p-1$, $h=|a|$, $L=\log2$, $c=2/(1-a^2)$,
$k=4(\cosh(aL)-1)$ and $P=c(1-k)$. For $0<\delta\le1$ use
$B_\delta=\operatorname{diag}(\delta,1,2\delta,2)$ and the full complex
class $H(w)$ in (451.3): its only independent entries are
$H_{02}=w_0$ and $H_{13}=w_1$, where $w_0,w_1\in\mathbb C$ are arbitrary.

Write $\mathbf A_{a,\delta}^{\varepsilon}$ for the Hermitian matrix of
(451.5), and $\mathbf A_2^{\varepsilon}$ for its value at $a=0$:

$$
\begin{gathered}
\mathbf A_{a,\delta}^{\varepsilon}
 =\begin{pmatrix}A_0&C_\varepsilon\\C_\varepsilon&A_1\end{pmatrix},
\qquad
\mathbf A_2^{\varepsilon}
 =\frac15\begin{pmatrix}26&-8\varepsilon\\-8\varepsilon&14\end{pmatrix},
\qquad \operatorname{spec}(\mathbf A_2^{\varepsilon})=\{2,6\},\\
\mathcal E_p(B_\delta+tH(w))-\mathcal E_p(B_\delta)
 =t^2w^*\mathbf A_{a,\delta}^{\varepsilon}w+O_{p,\delta,w}(t^4).
\tag{452.1}
\end{gathered}
$$

These matrices represent half the real energy Hessian: on real and
imaginary amplitudes the real Hessian is two copies of
$2\mathbf A_{a,\delta}^{\varepsilon}$. The mixed term is exactly
$2C_\varepsilon\operatorname{Re}(w_0\overline w_1)$.

**Theorem 452.1 (uniform one-sided relative comparison).** There exist
absolute constants $0<C<\infty$ and $0<h_0\le1/4$, with $Ch_0^2\le1/2$,
such that, for every real $a$ with $|a|\le h_0$, every
$0<\delta\le1$, both $\varepsilon\in\{-1,1\}$ and every
$w\in\mathbb C^2$, with $p=2/(1+a)$,

$$
w^*\mathbf A_{a,\delta}^{\varepsilon}w
 \ge (1-Ca^2)w^*\mathbf A_2^{\varepsilon}w.
\tag{452.2}
$$

Thus the constants are independent of the suffix spectral floor,
the sign, the complex phases and the side from which $p$ approaches two.

*Proof.* Every coefficient is even in $a$. From the nonnegative cosh
series and $4(\cosh L-1)=1$, for $0\le h\le1$ one has

$$
0\le k=4\sum_{m\ge1}\frac{L^{2m}h^{2m}}{(2m)!}\le h^2.
$$

Consequently, for $h\le1/4$,
$2\le P\le c\le32/15$, and $|P-2|+|c-2|\le C_0h^2$ with an
absolute constant. Constants in this proof may be enlarged finitely many times.

Put $x=\log(2\delta)$. On the compact rectangle
$|a|\le1/4$, $-4\le x\le L$, the exact formulas are even analytic
in $a$ and have uniformly bounded second $a$ derivatives. Taylor's
formula therefore gives

$$
\|\mathbf A_{a,\delta}^{\varepsilon}-\mathbf A_2^{\varepsilon}\|
 \le C_Bh^2\qquad(-4\le x\le L).
\tag{452.3}
$$

The remaining region is $x=-y$, $y\ge4$, so
$\delta=e^{-y}/2$. Since $a\sinh(ax)=-h\sinh(hy)$, the exact
formulas become

$$
\begin{aligned}
A_0&=P+\frac{8c}{5}
       +\frac{4c}{5\delta}[h\sinh(hy)-k\cosh(hy)],\\
A_1&=P+\frac{2c}{5}
       -\frac{4c\delta}{5}[k\cosh(hy)+h\sinh(hy)],\\
C_\varepsilon&=-\frac{4\varepsilon P}{5}\cosh(hy).
\tag{452.4}
\end{aligned}
$$

The elementary bound $\tanh u\ge\min(u,1)/2$ for $u\ge0$ gives
$h\tanh(hy)\ge2h^2\ge2k$: for $hy\le1$ use $y\ge4$, and for
$hy\ge1$ use $h\le1/4$. Thus

$$
h\sinh(hy)-k\cosh(hy)\ge\tfrac12h\sinh(hy).
$$

For $h>0$ put $T=\delta^{-1}h\sinh(hy)>0$ and
$\mathbf D=\mathbf A_{a,\delta}^{\varepsilon}-\mathbf A_2^{\varepsilon}$.
Because $P,c\ge2$, (452.4) implies

$$
D_{00}\ge\frac45T.
\tag{452.5}
$$

Using $\sinh u\le ue^u$ and $\cosh u-1\le u^2e^u/2$, one also obtains

$$
\begin{gathered}
|D_{11}|\le C_1h^2,\qquad
|D_{01}|\le C_2h^2(1+y^2)e^{hy},\\
\frac{|D_{01}|^2}{D_{00}}
 \le C_3h^2\frac{\delta(1+y^2)^2e^{2hy}}{y}
 \le C_4h^2.
\tag{452.6}
\end{gathered}
$$

For the first bound, the only spectral factor needed is
$\delta(1+y)e^{hy}\le(1+y)e^{-3y/4}/2$, which is bounded.
For the ratio use $h\sinh(hy)\ge h^2y$ and
$\delta e^{2hy}\le e^{-y/2}/2$; hence the last constant is finite
on $y\ge4$. These estimates cover both bounded and unbounded $hy$.

Choose $M\ge C_1+C_4$. The lower right Schur complement of
$\mathbf D+Mh^2 I$ is nonnegative, since its first diagonal
entry is at least $D_{00}>0$ and its second is at least $C_4h^2$.
Thus $\mathbf D+Mh^2I\succeq0$ on this region. Enlarge $M$ to
cover (452.3). At $h=0$ the matrices are equal. Finally
$\mathbf A_2^{\varepsilon}\succeq2I$ gives

$$
\mathbf A_{a,\delta}^{\varepsilon}
 \succeq\mathbf A_2^{\varepsilon}-Mh^2I
 \succeq(1-Mh^2/2)\mathbf A_2^{\varepsilon}.
$$

Set $C=M/2$ and shrink $h_0$ if necessary to ensure $Ch_0^2\le1/2$.
The Schur argument uses the modulus of the mixed coefficient and
therefore proves the assertion on all of $\mathbb C^2$. $\square$

**Theorem 452.2 (precise joint crossover).** Consider any sequence
$a_n\to0$, $\delta_n\to0$ with $0<\delta_n\le1$, and put
$h_n=|a_n|$, $p_n=2/(1+a_n)$. Eventually $\delta_n<1/2$; there define

$$
y_n=-\log(2\delta_n),\qquad
\mathfrak r_n=\frac{h_n^2y_n}{\delta_n},\qquad
E_{00}=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

For each fixed sign, the following statements hold. They are also uniform
over the two signs.

If $\mathfrak r_n$ is bounded, then

$$
\mathbf A_{a_n,\delta_n}^{\varepsilon}
 =\mathbf A_2^{\varepsilon}+\frac85\mathfrak r_n E_{00}+o(1)
\quad\text{in operator norm}.
\tag{452.7}
$$

The boundedness hypothesis here means: for every fixed $0\le M<\infty$ the
error tends uniformly to zero over $0\le h\le\eta$,
$0<\delta\le\eta$, $\mathfrak r\le M$ as $\eta\downarrow0$.
In particular, if $\mathfrak r_n\to r\in[0,\infty)$, the limiting
matrix is

$$
\begin{pmatrix}(26+8r)/5&-8\varepsilon/5\\
                 -8\varepsilon/5&14/5\end{pmatrix},
\quad
\lambda_\pm(r)=4+\frac45r
 \mathbin{\pm}\frac25\sqrt{(3+2r)^2+16}.
\tag{452.8}
$$

If $\mathfrak r_n\to\infty$, then

$$
A_0\to\infty,\qquad A_1\to\frac{14}{5},\qquad
\frac{|C_\varepsilon|^2}{A_0}\to0,\qquad
\lambda_{\min}(\mathbf A_{a_n,\delta_n}^{\varepsilon})\to\frac{14}{5},
\quad\lambda_{\max}(\mathbf A_{a_n,\delta_n}^{\varepsilon})\to\infty.
\tag{452.9}
$$

There is no condition on the behavior of $h_ny_n$ in (452.9).
For arbitrary joint sequences, even when $\mathfrak r_n$ oscillates,
$\lambda_{\min}(\mathbf A_{a_n,\delta_n}^{\varepsilon})
-\lambda_-(\mathfrak r_n)\to0$, where $\lambda_-(\infty)=14/5$.

*Proof.* If $\mathfrak r\le M$, then
$h^2y^2=\mathfrak r\delta y\to0$, since
$\delta y=ye^{-y}/2\to0$. Thus $hy\to0$. In (452.4),

$$
\begin{aligned}
\delta^{-1}h\sinh(hy)
 &=\mathfrak r\bigl(1+O(h^2y^2)\bigr),\\
\delta^{-1}k\cosh(hy)&=O(\mathfrak r/y)=o(1).
\end{aligned}
$$

Together with $P,c\to2$, the first line proves
$A_0=26/5+(8/5)\mathfrak r+o(1)$, uniformly for bounded
$\mathfrak r$. The uniform estimate on $A_1$ in (452.6) gives
$A_1=14/5+O(h^2)$, and $P\cosh(hy)\to2$ gives
$C_\varepsilon=-8\varepsilon/5+o(1)$. This proves (452.7);
direct diagonalization gives (452.8).

If $\mathfrak r\to\infty$, (452.5) and $T\ge\mathfrak r$ imply
$A_0\to\infty$, while $A_1=14/5+O(h^2)$ still applies.
When $hy\le1$, $|C_\varepsilon|$ is bounded, so
$|C_\varepsilon|^2/A_0\to0$. When $hy>1$, (452.4)–(452.5) give

$$
\frac{|C_\varepsilon|^2}{A_0}
 \le C\frac{\delta\cosh^2(hy)}{h\sinh(hy)}
 \le C\frac{\delta e^{hy}}h
 \le C y e^{-3y/4}\longrightarrow0.
\tag{452.10}
$$

Here $1/h<y$ and $h\le1/4$ eventually. For $A_0>A_1$,

$$
0\le A_1-\lambda_{\min}(\mathbf A)
 =\frac{2|C_\varepsilon|^2}
 {A_0-A_1+\sqrt{(A_0-A_1)^2+4|C_\varepsilon|^2}}
 \le\frac{|C_\varepsilon|^2}{A_0-A_1}\to0.
$$

This proves (452.9). Finally every sequence of nonnegative
$\mathfrak r_n$ has a subsequence converging in $[0,\infty]$;
applying the two already proved regimes to each such subsequence
proves the assertion for oscillating $\mathfrak r_n$. $\square$

**Corollary 452.3 (critical scale and the nonuniform upper reference).**
For $h\to0^+$ and $\delta\to0^+$ set $\ell=\log(1/h)$.
If $\delta/(h^2\ell)\to d\in(0,\infty)$, then
$\mathfrak r\to2/d$, so (452.8) holds with $r=2/d$ and the exact
excess in the first diagonal entry is $16/(5d)$.
If $\delta/(h^2\ell)\to\infty$, then $\mathfrak r\to0$ and
$\mathbf A\to\mathbf A_2$. If $\delta/(h^2\ell)\to0$, then
$\mathfrak r\to\infty$ and (452.9) holds.

In particular the path $\delta=a^2=h^2$ has
$y=2\ell-L$, $\mathfrak r=2\ell-L\to\infty$ and

$$
\begin{gathered}
A_0=\frac{16}{5}\ell+\frac{26}{5}
       -\frac85(2L^2+L)+o(1),\qquad
A_1\to\frac{14}{5},\qquad C_\varepsilon\to-\frac{8\varepsilon}{5},\\
\frac{w^*\mathbf A_{a,h^2}^{\varepsilon}w}
 {w^*\mathbf A_2^{\varepsilon}w}
 \sim\frac8{13}\ell\longrightarrow\infty
 \quad\text{for }w=(1,0).
\tag{452.11}
\end{gathered}
$$

The uniform lower comparison (452.2) and this failure of every uniform
finite upper comparison therefore coexist.

*Proof.* If $\delta/(h^2\ell)\to d\in(0,\infty)$, then
$y=2\ell-\log\ell-\log(2d)+o(1)$ and
$\mathfrak r=h^2y/\delta\to2/d$.
If the ratio tends to infinity, then eventually $\delta\ge h^2\ell$,
so $0<y\le2\ell$ and $\mathfrak r\le2h^2\ell/\delta\to0$.
If the ratio tends to zero, then eventually $\delta\le h^2\ell$,
so $y\ge2\ell-\log(2\ell)$ and
$\mathfrak r\ge(2-o(1))h^2\ell/\delta\to\infty$.
Equation (452.11) is (451.9), or follows directly by expanding (452.4)
with $h^2y^3\to0$ and $k=2L^2h^2+O(h^4)$. $\square$

The physical compression and normalization can be recorded without a
change of class. Put $R_w=|w_0|^2+|w_1|^2$, $N=5(1+\delta^2)$,
$N_t=N+2t^2R_w$ and
$\rho_t=(B_\delta+tH(w))^2/N_t$. For every fixed $\delta>0$ and $w$,
all $|t|\sqrt{R_w}<\delta$ give faithful roots. The weighted prefix
trace kills $H(w)$ exactly, so the genuine compression has
$\tau_\delta=\operatorname{diag}(\delta^2,1)/(1+\delta^2)$ and weight
$b_t=N/N_t$. As in (451.14), homogeneity gives

$$
N_t[ E_p(\rho_t)-b_tE_p^W(\tau_\delta)]
 =\mathcal E_p(B_\delta+tH(w))-\mathcal E_p(B_\delta).
\tag{452.12}
$$

Thus the half-Hessian of this actual energy remainder is
$\mathbf A_{a,\delta}^{\varepsilon}/N$ for both exponents, and the
same relative comparison holds. At the common normalized base and
direction $B_\delta/\sqrt N$, $H(w)/\sqrt N$, the homogeneous half-Hessian
is also $\mathbf A/N$. All spectral constants (452.8)–(452.11) refer to
$\mathbf A$ itself; in particular the joint limit $14/5$ becomes
$14/25$ after this common division by $N\to5$.
For completeness, the coefficient of $t^2$ in the standalone
density-normalized energy $E_p(\rho_t)$ is instead

$$
\frac1Nw^*\bigl(\mathbf A_{a,\delta}^{\varepsilon}
              -2E_p^W(\tau_\delta)I\bigr)w.
\tag{452.13}
$$

This formula accounts explicitly for the moving mass factor in that
different curvature convention. No spectrum-independent radius for
the finite-$t$ Taylor remainder is needed or asserted.

The exact sharp coefficient at the actual cap is still

$$
\alpha_p^*(\log4)
 =\frac{pp'\sinh((\log4)/(2p))\sinh((\log4)/(2p'))}
 {\log4\,\sinh((\log4)/2)}
 =\frac{P}{6\log2}.
$$

The energy Hessian comparison is not a proof of the full sharp deficit
inequality. The local positive-deficit statements proved in §451 retain
their stated radii and scopes.

The relationship to Wu v1 is the following precise implication. Remark
3.15 asks for (3.54), with (3.55), for **every** finite signed-spin
system, **every** choice of its commutation signs, every collection
$1\le\mu_j^4\le e^\beta$ with finite $\beta$, every $1<s<\infty$
and every positive invertible observable $x$ in its signed-spin algebra:

$$
\mathcal E_{s,\tau_n^\varepsilon}(x)
 \ge\alpha_s^*(\beta)\operatorname{Ent}_{s,\tau_n^\varepsilon}(x),
\qquad
\alpha_s^*(\beta)
 =\frac{ss'\sinh(\beta/(2s))\sinh(\beta/(2s'))}
 {\beta\sinh(\beta/2)},\quad \alpha_s^*(0)=\tfrac12.
$$

In the physical density convention this is
$E_s(\rho)\ge\alpha_s^*(\beta)D(\rho\Vert\bigotimes_jd_{t_j})$
for every positive invertible density, with
$t_j=\log\mu_j^4\in[0,\beta]$. Wu states that the universal
finite-system assertion implies Conjecture 3.14, namely, for every
$q$-Araki-Woods Ornstein-Uhlenbeck semigroup with
$\beta=\log\|A\|<\infty$, every $1<u\le v<\infty$ and time $t\ge0$,

$$
\|\Phi_t\|_{u\to v}\le1
 \quad\Longleftrightarrow\quad
e^{-2t}\le\frac{B_u(\beta)}{B_v(\beta)},\qquad
B_u(\beta)=\frac{\sinh(\beta/(2u'))}{\sinh(\beta/(2u))},
\quad B_u(0)=u-1.
$$

Wu already proves the crossing range $u\le2\le v$ and the tracial
case. The argument here addresses the four real dimensions of independent
complex suffix-bit-preserving prefix coherences in a two-qubit system
at the fixed temperatures $\log4$, for either literal sign. It supplies
neither arbitrary transverse Hermitian directions nor arbitrary inputs,
dimensions, sign patterns or temperatures. Consequently it neither
proves nor refutes the remaining universal (3.54)–(3.55) assertion or
the exact-time conjecture. The failed upper reference is an energy
Hessian obstruction and is not a counterexample to either external claim.

## 追加锚（本行以下为增补区）

## 453. Global transverse curvature from a coupled ODE at bounded suffix temperature

This append continues §451 at Theory commit `423fdf154f2c6de222acb1a40502c745fe5f18d6`.
It replaces separate spectral-sector estimates for this transverse class by one proof for every
faithful diagonal suffix. The physical energy, entropy and prescribed coefficient remain those of
Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54).

Use ordinary trace, natural logarithms, $1<p<\infty$, $p'=p/(p-1)$, and

$$
\begin{gathered}
L,M>0,\quad \cosh M\le2,\quad t=e^L,\quad v=e^M,\quad
\beta=2\max(L,M),\quad h=|2/p-1|,\quad r=1+h,\quad s=1-h,\quad c=\frac2{1-h^2},\\
d_b=\frac{\operatorname{diag}(1,e^b)}{1+e^b},\quad D=d_{2L}\otimes d_{2M},\quad
e=|0\rangle\langle1|,\quad P_\varepsilon=\operatorname{diag}(1,\varepsilon),\quad
J_1=e\otimes I,\quad J_2=P_\varepsilon\otimes e,\quad \varepsilon\in\{-1,1\}.
\end{gathered}
\tag{453.1}
$$

The actual inverse temperatures are $2L,2M$; in particular $L,M$ are half of them.
The sign $\varepsilon=-1$ is literal CAR. Put $q_1=t^{-2}$, $q_2=v^{-2}$, $Q_i=J_iJ_i^*$ and retain exactly

$$
\begin{aligned}
\mathcal E_p(X)&=\sum_{i=1}^2\frac c{1+q_i}
 \left[\operatorname{Tr}X^2(Q_i+q_i(I-Q_i))
 -q_i^{r/2}\operatorname{Tr}X^sJ_iX^rJ_i^*
 -q_i^{s/2}\operatorname{Tr}X^rJ_iX^sJ_i^*\right],\\
\mathcal U(X)&=\operatorname{Tr}X^2(\log X^2-\log D)-n_X\log n_X,
 \qquad n_X=\operatorname{Tr}X^2,\\
\alpha&=\alpha_p^*(\beta)=\frac{pp'}\beta
 \frac{\sinh(\beta/(2p))\sinh(\beta/(2p'))}{\sinh(\beta/2)},\qquad
\Phi=\mathcal E_p-\alpha\mathcal U.
\end{aligned}
\tag{453.2}
$$

Replacing $2/p-1$ by its absolute value only exchanges the two mixed trace terms.
For arbitrary $\delta>0$ and independent $w_0,w_1\in\mathbb C$, use the basis $00,01,10,11$ and set

$$
\begin{gathered}
B_\delta=\operatorname{diag}(\delta,1,t\delta,t),\qquad
H(w)=\begin{pmatrix}0&0&w_0&0\\0&0&0&w_1\\\overline w_0&0&0&0\\0&\overline w_1&0&0\end{pmatrix},\\
R_w=|w_0|^2+|w_1|^2,\quad N=(1+t^2)(1+\delta^2),\quad N_w=N+2R_w,\quad
\rho_{\delta,w}=(B_\delta+H(w))^2/N_w.
\end{gathered}
\tag{453.3}
$$

For $\sqrt{R_w}<\min(\delta,1)$ the root is positive. The physical weighted compression is exactly

$$
\begin{gathered}
G=\frac{\operatorname{diag}(1,t)}{\sqrt{1+t^2}},\quad
V=\operatorname{Tr}_{U}[(G\otimes I)\sqrt{\rho_{\delta,w}}]
 =\frac{\sqrt{1+t^2}\operatorname{diag}(\delta,1)}{\sqrt{N_w}},\\
G\otimes V=B_\delta/\sqrt{N_w},\quad
m_w=\operatorname{Tr}V^2=N/N_w,\quad
\tau_\delta=V^2/m_w=\operatorname{diag}(\delta^2,1)/(1+\delta^2).
\end{gathered}
\tag{453.4}
$$

Indeed the weighted trace kills $H(w)$ exactly. The suffix here is this compressed root suffix,
whereas the actual marginal has diagonal entries $((1+t^2)\delta^2+2|w_0|^2)/N_w$ and
$((1+t^2)+2|w_1|^2)/N_w$.

**Theorem 453.1 (all suffix spectra and all real exponents in the exact transverse class).**
Define

$$
\begin{gathered}
k=\frac{\cosh(hL)-1}{\cosh L-1},\quad S=1-k,\quad P=cS,\quad
\Gamma=2L\coth(L/2),\quad W_0=\frac2{1+v^{-2}},\quad W_1=\frac{2v^{-2}}{1+v^{-2}},\\
x=\log(v\delta),\quad z=\frac{\delta^2}{1+\delta^2},\quad z_0=\frac1{1+v^2},\quad
F(x)=\frac{1-e^{-x}[k\cosh(hx)+h\sinh(hx)]}{S}.
\end{gathered}
\tag{453.5}
$$

At each fixed $p,L,M,\delta$, the quadratic coefficient of $\Phi(B_\delta+H)-\Phi(B_\delta)$ is
$w^*\mathbf Qw$, where $\mathbf Q=\mathbf A-\alpha\operatorname{diag}(B_0,B_1)$ and

$$
\begin{gathered}
A_{00}=P+PW_0F(x),\quad A_{11}=P+PW_1F(-x),\quad
A_{01}=A_{10}=-\varepsilon P\sqrt{W_0W_1}\cosh(hx),\\
B_0=\Gamma+2\log(z/z_0),\qquad B_1=\Gamma+2\log((1-z)/(1-z_0)),\\
\Phi(B_\delta+H)-\Phi(B_\delta)=w^*\mathbf Qw+O_{p,L,M,\delta}(R_w^2).
\end{gathered}
\tag{453.6}
$$

The real transverse Hessian is twice this quadratic form. It is positive semidefinite for every
$\delta>0$. It is positive definite unless both $\delta=v^{-1}$ and $L\ge M$.
In that exceptional case its kernel is exactly the complex line $w_1=\varepsilon v w_0$;
the coefficient matrix has complex rank one. If $M>L$ it is positive definite also at Gibbs.

*Proof.* First verify the physical expansion. For $T=\operatorname{diag}(1,t)$ and
$K(w)=\left(\begin{smallmatrix}0&w\\\overline w&0\end{smallmatrix}\right)$, the diagonal quadratic
and off-diagonal linear coefficients in $(dT+K(w))^a$ are respectively
$d^{a-2}|w|^2\operatorname{diag}(U_a,V_a)$ and $d^{a-1}L_aK(w)$, where

$$
U_a=\frac{t^a-1-a(t-1)}{(t-1)^2},\quad
V_a=\frac{1-t^a+a t^{a-1}(t-1)}{(t-1)^2},\quad L_a=\frac{t^a-1}{t-1}.
$$

These follow by expanding the eigenvalues $d-|w|^2/[d(t-1)]+O(|w|^4)$ and
$td+|w|^2/[d(t-1)]+O(|w|^4)$ and their spectral projections. Direct algebra gives

$$
L_rL_s=S,\qquad U_r+t^sV_r=k+h,\qquad U_s+t^rV_s=k-h,\qquad
U_r+U_s+t^{-r}V_r+t^{-s}V_s=(1+t^{-2})k.
\tag{453.7}
$$

Consequently the first-mode quadratic coefficient is $P$ on each suffix block.
Writing $A=\delta T+K(w_0)$ and $B=T+K(w_1)$, the second-mode energy is exactly

$$
\frac c{1+v^{-2}}\left[\operatorname{Tr}A^2+v^{-2}\operatorname{Tr}B^2
 -v^{-r}\operatorname{Tr}A^sP_\varepsilon B^rP_\varepsilon
 -v^{-s}\operatorname{Tr}A^rP_\varepsilon B^sP_\varepsilon\right].
$$

Substitution of (453.7) gives its diagonal coefficients $PW_0F(x),PW_1F(-x)$.
Its mixed coefficient, multiplying $2\operatorname{Re}(w_0\overline w_1)$, is
$-2\varepsilon cS\cosh(hx)/[v(1+v^{-2})]$, exactly $A_{01}$ in (453.6).
For $f(u)=u^2\log u^2$, the coefficient of $|w|^2$ in $\operatorname{Tr}f(dT+K(w))$ is

$$
\frac{f'(td)-f'(d)}{d(t-1)}=4\log d+\frac{4tL}{t-1}+2.
$$

If $Z_D=(1+t^2)(1+v^2)$, the coefficients in $\operatorname{Tr}H^2\log D$ are
$2L-2\log Z_D$ and $2L+4M-2\log Z_D$. The mass correction subtracts $2(\log N+1)$
from each. This proves $B_0,B_1$. Analyticity at the faithful root and conjugation by
$\operatorname{diag}(1,1,-1,-1)$, which sends $H$ to $-H$ and preserves both functionals,
give the quartic remainder, uniformly over the complex unit sphere.

The exact prefix coefficient and its cap comparison are

$$
\alpha_p^*(2L)=\frac{c[\cosh L-\cosh(hL)]}{2L\sinh L}
=\frac P\Gamma,\qquad \alpha\le\frac P\Gamma.
\tag{453.8}
$$

Indeed $pp'=2c$ gives the identity, and

$$
\frac1{\alpha_p^*(b)}=\frac b{pp'}
 \left[\coth\!\left(\frac b{2p}\right)+\coth\!\left(\frac b{2p'}\right)\right]
$$

is strictly increasing for $b>0$, since $u\coth u$ is strictly increasing there.
Thus $\kappa=1-\alpha\Gamma/P\ge0$, with $\kappa=0$ exactly when $L\ge M$.
Divide $\mathbf Q$ by $P$ and apply congruence with
$\operatorname{diag}(W_0^{-1/2},W_1^{-1/2})$. The result is

$$
\begin{pmatrix}U&-\varepsilon R\\-\varepsilon R&V\end{pmatrix}
+\kappa\operatorname{diag}(W_0^{-1},W_1^{-1}),\quad
\begin{cases}
U=F(x)-\dfrac{2\alpha}{PW_0}\log(z/z_0),\\
V=F(-x)-\dfrac{2\alpha}{PW_1}\log((1-z)/(1-z_0)),\\
R=\cosh(hx).
\end{cases}
\tag{453.9}
$$

Here $U(0)=V(0)=R(0)=1$. Put

$$
\ell=\frac{h^2-k}{S},\quad \sigma=h\sinh(hx),\quad
g(x)=\frac{4\alpha}{PW_0}\frac{e^x}{1+e^{2x}/v^2},\quad
\mathfrak b(x)=\ell R(x)+g(x).
$$

Differentiating $F$ gives $F'=e^{-x}(\sigma-\ell R)$.
Since $z/(1-z)=e^{2x}/v^2$ and $W_1/W_0=v^{-2}$, the two entropy derivatives pair exactly:

$$
U'=e^{-x}(\sigma-\mathfrak b),\qquad
V'=e^x(\sigma+\mathfrak b),\qquad R'=\sigma.
\tag{453.10}
$$

We need $0<\mathfrak b<R$. As a function of $\xi=h^2\in[0,1]$,
$k(\xi)=\sum_{n\ge1}L^{2n}\xi^n/[(2n)!(\cosh L-1)]$ is strictly convex,
with $k(0)=0$, $k(1)=1$ and $k'(1)=B_*:=\Gamma/4>1$.
The chord and strict tangent bounds give

$$
0\le\ell=1-\frac{1-\xi}{1-k(\xi)}<1-\frac1{B_*}\qquad(0\le\xi<1).
$$

Also $e^x/(1+e^{2x}/v^2)\le v/2$, so (453.8) and the actual suffix bound imply

$$
0<g(x)\le\frac{\alpha(v+v^{-1})}{P}
\le\frac{\cosh M}{2B_*}\le\frac1{B_*}.
$$

Because $R\ge1$, these inequalities prove $0<\mathfrak b<R$ for every real $x$,
including $h=0$ and the boundary $\cosh M=2$.

Now set $\mathscr T=e^xU+e^{-x}V-2R$ and $\mathscr D=e^xU-e^{-x}V$.
Equation (453.10) yields

$$
\mathscr T'=\mathscr D,\quad \mathscr D'=\mathscr T+2(R-\mathfrak b),\quad
\mathscr T(0)=\mathscr D(0)=0.
$$

The exact solutions are

$$
\mathscr T(x)=2\int_0^x\sinh(x-u)[R(u)-\mathfrak b(u)]\,du,\qquad
\mathscr D(x)=2\int_0^x\cosh(x-u)[R(u)-\mathfrak b(u)]\,du.
\tag{453.11}
$$

For $x\ne0$, oriented integration gives $\mathscr T(x)>0$ and
$\operatorname{sgn}\mathscr D(x)=\operatorname{sgn}x$; this includes negative $x$.
The determinant $J=UV-R^2$ satisfies

$$
J'=\sigma\mathscr T+\mathfrak b\mathscr D,\qquad J(0)=0.
\tag{453.12}
$$

Since $\sigma$ has the sign of $x$ or vanishes, $J'$ has strictly the sign of $x$.
Integrating from zero in either direction gives $UV>R^2$ for every $x\ne0$.
Continuity from $U(0)=V(0)=1$ now gives $U,V>0$ on the whole line.
Thus the first matrix in (453.9) is positive definite off zero and positive semidefinite at zero.
At zero the additional diagonal is positive definite if $\kappa>0$.
If $\kappa=0$, undoing the congruence gives the kernel
$\sqrt{W_0}w_0=\varepsilon\sqrt{W_1}w_1$, equivalently $w_1=\varepsilon v w_0$.
This proves every asserted strictness statement. $\square$

At any base where $\lambda_{\min}(\mathbf Q)=\lambda>0$, (453.4), homogeneity and the
quartic remainder give a genuine strict local excess over the physical compressed suffix:
for some $0<\eta<\min(\delta,1)/2$ and $0<R_w<\eta^2$,

$$
\Delta_p(\rho_{\delta,w})\ge m_w\Delta_p^W(\tau_\delta)+\frac{\lambda R_w}{2N_w}
>m_w\Delta_p^W(\tau_\delta).
\tag{453.13}
$$

Here $\Delta_p(\rho)=\mathcal E_p(\sqrt\rho)-\alpha D(\rho\Vert D)$ and the one-mode
$\Delta_p^W$ uses $d_{2M}$, the actual suffix jump and the same cap coefficient $\alpha$.
Indeed $\Phi(B_\delta)=N\Delta_p^W(\tau_\delta)$: the Gibbs prefix has zero energy and
the signed suffix factor contracts to $\operatorname{Tr}G^2=1$.
Consequently the exact identity underlying (453.13) is
$N_w[\Delta_p(\rho_{\delta,w})-m_w\Delta_p^W(\tau_\delta)]
=\Phi(B_\delta+H)-\Phi(B_\delta)$.
No uniform perturbation radius is claimed.

**Corollary 453.2 (uniform all-exponent Gibbs eigenvalue opening at equal $\log4$).**
Let $L=M=\log2$, so $k=4(\cosh(hL)-1)$, $\alpha=P/(6L)$ and $x=\log(2\delta)$.
With

$$
b_* =\frac{h^2-k}{1-k}+\frac1{3L},\qquad
\frac1{3L}\le b_*\le1-\frac1{3L},
$$

the least eigenvalue of the coefficient matrix satisfies

$$
\lambda_{\min}(\mathbf Q/P)=\frac8{25}b_*(1-b_*)x^2+O(|x|^3),
\tag{453.14}
$$

uniformly over $1<p<\infty$. At $x=0$ its eigenvalues are $0,2$, with unit kernel vector
$(1,2\varepsilon)/\sqrt5$. Thus the opening coefficient is uniformly positive.

*Proof.* At zero (453.9) gives
$\mathbf Q/P=\left(\begin{smallmatrix}8/5&-4\varepsilon/5\\-4\varepsilon/5&2/5\end{smallmatrix}\right)$.
Here $\mathfrak b(0)=b_*$ and $B_*=3L/2$; the bounds on $\ell$ above give the displayed
interval, whose endpoints lie strictly between zero and one.
From (453.11)–(453.12), $\mathscr D=2(1-b_*)x+O(x^2)$,
$\mathscr T=O(x^2)$ and $J=b_*(1-b_*)x^2+O(|x|^3)$.
Since $\det(\mathbf Q/P)=W_0W_1J=(16/25)J$ and the other eigenvalue is $2+O(x)$,
(453.14) follows with exactly the stated factor.
For uniformity, use $\xi=h^2\in[0,1]$. All numerators in (453.9) are jointly analytic
in $(\xi,x)$, using the even power series in $h$. At $\xi=1$ the numerator of $F$ vanishes
identically in $x$, since $e^{-x}(\cosh x+\sinh x)=1$; $1-k$ has a simple zero there.
Thus the quotient has an analytic extension. The same holds for $F(-x)$ and $\ell$.
Compactness of $[0,1]$, and the eigenvalue separation $2$ at zero, give one common
neighborhood and a uniform cubic remainder. The endpoints $\xi=1$ are used only to bound
the remainder, not to assert an inequality at $p=1$ or $p=\infty$. $\square$

**Corollary 453.3 (finite local positivity along the faithful product bases).**
Under (453.1), for each fixed $p,L,M,\delta$ there is $\eta>0$ such that
$\Delta_p(\rho_{\delta,w})\ge0$ whenever $R_w<\eta^2$. Equality holds
exactly at $\delta=v^{-1}$ and $w=0$.

*Proof.* The one-mode sharp inequality of Wu v1 Theorem 3.1 and the
coefficient ordering (453.8) give $\Delta_p^W(\tau_\delta)\ge0$.
The strict one-mode equality criterion gives a positive suffix deficit
when $\delta\ne v^{-1}$. For this criterion use (153.3) of the signed
cold spectral transfer [Continuation III](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#153-the-physical-real-power-energy-and-signed-marginals).
Thus (453.13) covers every base with a positive definite Hessian.
The remaining base is exactly $B_\delta^2/N=D$. Given a faithful density
$\rho$ near $D$, define
$X_\rho=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)}$. This tends to $I$ at $D$.
After dividing by $\operatorname{Tr}(D X_\rho)$, it satisfies the
Gibbs-centered section of the previously established [Theorem 15.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes).
The diagonal sign conjugation in (15.2) commutes with $D$ and
preserves this section and the operator norm, so the same theorem
applies to (453.2). Homogeneity and the normalization
$(D^{1/(2p)}X_\rho D^{1/(2p)})^p=\rho$ give a strictly positive
deficit for $\rho\ne D$. In (453.3), a nonzero $w$ gives a nondiagonal
positive root and hence cannot give $D$. The Gibbs state has zero
energy and entropy. $\square$

**Zero-temperature continuation.** The positive-temperature theorem implies positive semidefiniteness
also for $L=0$ or $M=0$ with $L,M\ge0$ and $\cosh M\le2$, at each fixed $p,\delta$.
To verify this, approximate those parameters by positive ones within the same suffix bound.
The roots $B_\delta$ remain faithful, so the original matrix-power functionals and their root
Hessians are continuous in the parameters. The coefficient has the continuous value
$\alpha_p^*(0)=1/2$; equivalently $k\to h^2$, $P\to2$, $\Gamma\to4$ as $L\to0$.
The closed cone of positive semidefinite matrices gives the stated continuation.
This paragraph asserts no additional endpoint strictness.

**Sources and remaining scope.** The ODE construction and unequal-temperature expansion come from
the supplied `wu-global-suffix-ode.txt`; `wu-global-direct-replay.txt` supplies the owner's independent
physical matrix-power checks. The equal-temperature opening was proposed in
`wu-uniform-suffix-sectors.txt`, §1. This append reconstructs their complete ordinary proofs and
checks the physical coefficients independently; the separate spectral-sector arguments are not
premises. Wu retains credit for the signed-spin model, functionals, sharp coefficient, one-mode
theorem and original conjecture. These new deductions are repo-derived, with no exhaustive
literature-priority assertion and no Lean/kernel or frozen-status claim.

The theorem covers exactly the two independent complex coherences in (453.3), every faithful
diagonal suffix ratio, arbitrary positive prefix temperature and the stated suffix bound, for either
literal sign. The finite local coverage includes the Gibbs base by Corollary 453.3.
The universal premise (3.54) in Wu v1 Remark 3.15 still requires every finite signed-spin system,
every sign pattern, every admissible collection $1\le\mu_j^4\le e^\beta$, every real exponent
$1<p<\infty$ and every positive invertible observable, with exactly (3.55).
The remark explicitly says that a one-qubit proof is insufficient for arbitrary signs.
Other transverse directions, unrestricted suffix temperatures and arbitrary dimensions remain
outside this proof; that universal inequality and Conjecture 3.14's general exact-time criterion
remain outstanding here. The crossing-two and tracial cases already proved in v1 retain their scope.

## 追加锚（本行以下为增补区）

## 454. All-temperature transverse curvature from a positive weighted primitive

This append extends §453 at Theory commit `e3feb77e5f65f068eb29814ec1868886c777dcd0`, removing $\cosh M\le2$
while preserving all earlier bytes and their original scope. The original full conjecture,
signed-spin model, physical functionals and sharp coefficient belong to Jinsong Wu,
*Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Conjecture 3.14 and Remark 3.15, (3.54)–(3.55)](https://arxiv.org/abs/2610.33686v1).

Use ordinary trace, natural logarithms, real exponents and the exact mass-corrected deficit
$\mathcal E_p,\mathcal U,\Phi=\mathcal E_p-\alpha\mathcal U$ in (453.2). Throughout,

$$
\begin{gathered}
1<p<\infty,\quad p'=p/(p-1),\quad L,M>0,\quad t=e^L,\quad v=e^M,\quad
h=|2/p-1|<1,\quad a=1-h,\quad d=1+h,\quad A=ad,\quad c=2/A,\\
\beta=2\max(L,M),\qquad
\alpha=\alpha_p^*(\beta)=\frac{pp'}{\beta}
\frac{\sinh(\beta/(2p))\sinh(\beta/(2p'))}{\sinh(\beta/2)},\\
d_b=\frac{\operatorname{diag}(1,e^b)}{1+e^b},\quad D=d_{2L}\otimes d_{2M},\quad
e=|0\rangle\langle1|,\quad J_1=e\otimes I,\quad
J_2=\operatorname{diag}(1,\varepsilon)\otimes e,\quad \varepsilon\in\{-1,1\}.
\end{gathered}\tag{454.1}
$$

Thus the powers $r,s$ in (453.2) are $d,a$; the actual inverse temperatures are $2L,2M$.
The sign $\varepsilon=-1$ remains literal CAR. For every $\delta>0$ and independent $w_0,w_1\in\mathbb C$, retain (453.3)–(453.4):

$$
\begin{gathered}
B_\delta=\operatorname{diag}(\delta,1,t\delta,t),\qquad
H(w)=\begin{pmatrix}0&0&w_0&0\\0&0&0&w_1\\\overline w_0&0&0&0\\0&\overline w_1&0&0\end{pmatrix},\\
R_w=|w_0|^2+|w_1|^2,\quad N=(1+t^2)(1+\delta^2),\quad N_w=N+2R_w,\quad
\rho_{\delta,w}=(B_\delta+H(w))^2/N_w,\\
m_w=N/N_w,\qquad \tau_\delta=\operatorname{diag}(\delta^2,1)/(1+\delta^2).
\end{gathered}\tag{454.2}
$$

For $\sqrt{R_w}<\min(\delta,1)$ the root is positive. Here $\tau_\delta$ is the suffix obtained
by the physical weighted root compression (453.4), with mass $m_w$, not an assumed marginal.

**Theorem 454.1 (all real exponents, positive temperatures, suffix ratios and both complex coherences).**
For every parameter choice in (454.1)–(454.2), the exact quadratic coefficient satisfies

$$
\Phi(B_\delta+H(w))-\Phi(B_\delta)=w^*\mathbf Qw+O_{p,L,M,\delta}(R_w^2).
\tag{454.3}
$$

The matrix $\mathbf Q$ is positive semidefinite, and is positive definite unless
$\delta=v^{-1}$ and $L\ge M$. In that exceptional case it has complex rank one and kernel
$w_1=\varepsilon v w_0$. The real transverse Hessian is twice this quadratic form, so both
real quadratures of each independent complex coherence are included, with the same strictness.

*Proof.* Write $\mathcal F$ for the function denoted $F$ in (453.5), and set

$$
\begin{gathered}
k=\frac{\cosh(hL)-1}{\cosh L-1},\quad S=1-k,\quad P=2S/A,\quad
\Gamma=2L\coth(L/2),\quad W_0=\frac2{1+v^{-2}},\quad W_1=\frac{2v^{-2}}{1+v^{-2}},\\
x=\log(v\delta),\quad z=\frac{e^{2x}}{v^2+e^{2x}},\quad z_0=\frac1{1+v^2},\quad
\mathcal F(x)=\frac{1-e^{-x}[k\cosh(hx)+h\sinh(hx)]}{S},\\
U=\mathcal F(x)-\frac{2\alpha}{PW_0}\log(z/z_0),\quad
V=\mathcal F(-x)-\frac{2\alpha}{PW_1}\log((1-z)/(1-z_0)),\quad R=\cosh(hx).
\end{gathered}\tag{454.4}
$$

The physical expansion (453.6)–(453.10) uses no bound on $M$. In particular, with
$D_W=\operatorname{diag}(\sqrt{W_0},\sqrt{W_1})$, it gives exactly

$$
\mathbf Q=P D_W\left[
\begin{pmatrix}U&-\varepsilon R\\-\varepsilon R&V\end{pmatrix}
+\kappa\operatorname{diag}(W_0^{-1},W_1^{-1})\right]D_W,\qquad
\kappa=1-\frac{\alpha\Gamma}{P}\ge0.
\tag{454.5}
$$

Indeed $\alpha_p^*(2L)=P/\Gamma$, and $\alpha_p^*(b)$ is strictly decreasing for $b>0$
by the reciprocal coth formula in (453.8). Thus $\kappa=0$ exactly when $L\ge M$.
The quartic remainder in (454.3) follows from analyticity at the faithful root and the
conjugation sending $H$ to $-H$, uniformly in the complex unit direction, as in §453.

Put $\sigma=h\sinh(hx)$ and

$$
\ell=\frac{h^2-k}{S},\quad
g=\frac{4\alpha}{PW_0}\frac{e^x}{1+e^{2x}/v^2},\quad
b=\ell R+g,\quad f=R-b.
\qquad
U'=e^{-x}(\sigma-b),\quad V'=e^x(\sigma+b),\quad R'=\sigma.
\tag{454.6}
$$

Here $U(0)=V(0)=R(0)=1$, $b>0$, and (453.10)'s convexity estimate gives
$0\le\ell<1-4/\Gamma$. For $x\le0$, the factor in $g$ increases up to $x=M$, so
$g(x)\le g(0)=2\alpha/P\le2/\Gamma$. Hence
$f(x)\ge(4R(x)-2)/\Gamma>0$ on this half-line.
With $\mathscr T=e^xU+e^{-x}V-2R$, $\mathscr D=e^xU-e^{-x}V$ and $J=UV-R^2$,
(453.11)–(453.12) give

$$
\mathscr T=2\int_0^x\sinh(x-u)f(u)\,du,\quad
\mathscr D=2\int_0^x\cosh(x-u)f(u)\,du,\quad
J'=\sigma\mathscr T+b\mathscr D,\quad J(0)=0.
\tag{454.7}
$$

Oriented integration gives $\mathscr T>0$, $\mathscr D<0$, $J'<0$ and therefore $J>0$
for $x<0$. Continuity gives $U,V>0$ there. If $0<M<\log2$, §453 already covers all $x$,
since $\cosh M<2$. It remains to prove positivity for $x>0$ and $M\ge\log2$.

Define the weighted primitives

$$
F(x)=\int_0^x e^{-u}f(u)\,du,\qquad G(x)=\int_0^x e^u f(u)\,du.
$$

We first prove $F(x)>0$ for every $x>0$, without requiring pointwise positivity of $f$.
Since $S(1-\ell)=A$, exact integration gives

$$
\begin{aligned}
Sf&=AR-\frac{2\alpha A}{W_0}\frac{e^x}{1+e^{2x}/v^2},\qquad SF=F_R-F_g,\\
F_R(x)&=1-e^{-x}(R+\sigma)
=\frac d2(1-e^{-ax})+\frac a2(1-e^{-dx}),\qquad
F_g(x)=\frac{\alpha A}{W_0}\log(z/z_0).
\end{aligned}\tag{454.8}
$$

Let $\xi=e^{-aM}$, $\eta=e^{-dM}$, $q=\xi\eta=e^{-2M}$ and
$E=(1-\xi)(1-\eta)/(1-q)>0$. The actual rate satisfies

$$
\alpha A\le\alpha_p^*(2M)A=E/M,
\qquad \coth(aM/2)+\coth(dM/2)=\frac{2(1-q)}{(1-\xi)(1-\eta)}.
\tag{454.9}
$$

For $x\ge0$, $(\log z)'=2(1-z)\le2(1-z_0)=W_0$, so $F_g(x)\le Ex/M$.
The function $y/(1-e^{-My})=y/2+(y/2)\coth(My/2)$ is convex on $y>0$:
$(u\coth u)''=2\operatorname{csch}^2u\,(u\coth u-1)\ge0$. Since $(a+d)/2=1$,

$$
\frac{F_R(M)}E=\frac{1-q}{2}
\left[\frac d{1-\eta}+\frac a{1-\xi}\right]
\ge\frac{1-q}{1-e^{-M}}=1+e^{-M}>1.
\tag{454.10}
$$

The increasing function $F_R$ is concave and $F_R(0)=0$. Thus for $0<x\le M$,
$F_R(x)\ge xF_R(M)/M>Ex/M\ge F_g(x)$.
For $x\ge M$, put $w=e^{-M}\le1/2$. Using $z\le1$, (454.9),
$\log(1+w^2)\le w^2$ and $\log2>2/3$ gives

$$
\begin{aligned}
\frac{F_g(x)}E&\le\frac{\log(1+e^{2M})}{MW_0}
=1+w^2+\frac{(1+w^2)\log(1+w^2)}{2M}\\
&\le1+w^2\left[1+\frac{1+w^2}{2M}\right]
\le1+\frac{31}{32}w<1+w\le\frac{F_R(M)}E\le\frac{F_R(x)}E.
\end{aligned}\tag{454.11}
$$

The rational bound uses
$w[1+(1+w^2)/(2M)]\le\tfrac12[1+\tfrac54\tfrac34]=31/32$.
Together these estimates prove the exact positive weighted primitive $F>0$ on $(0,\infty)$.

Integrating (454.6) and then integrating by parts, using $G'=e^{2x}F'$, gives

$$
\begin{gathered}
U=Re^{-x}+F,\qquad V=Re^x-G,\\
\mathscr T=e^xF-e^{-x}G
=2e^{-x}\int_0^x e^{2u}F(u)\,du>0,\qquad
\mathscr D=e^xF+e^{-x}G,\\
J=R\mathscr T-FG,\qquad J'=\sigma\mathscr T+b\mathscr D.
\end{gathered}\tag{454.12}
$$

If $G(x)\le0$, the determinant decomposition gives $J(x)>0$ directly.
On each open component of $\{x>0:G(x)>0\}$, one has $\mathscr D>0$, $b>0$ and
$\sigma\ge0$, so $J'>0$. Its left endpoint is either zero, where $J=0$, or a positive
point where $G=0$ and $J>0$. Hence $J>0$ everywhere on $(0,\infty)$.
Since $U=Re^{-x}+F>0$, also $V>0$. This proves positive definiteness off zero.
At zero the unshifted matrix in (454.5) has eigenvalues $0,2$; the added diagonal is
positive definite if $\kappa>0$. If $\kappa=0$, undoing the congruence gives precisely
$\sqrt{W_0}w_0=\varepsilon\sqrt{W_1}w_1$, or $w_1=\varepsilon v w_0$. $\square$

**Corollary 454.2 (finite local excess and the Gibbs neighborhood at every finite temperature).**
For each fixed $p,L,M,\delta$ in (454.1)–(454.2), there exists
$0<\epsilon<\min(\delta,1)/2$ such that $\Delta_p(\rho_{\delta,w})\ge0$ for
$R_w<\epsilon^2$, with equality exactly when $\delta=v^{-1}$ and $w=0$.
Here $\Delta_p(\rho)=\mathcal E_p(\sqrt\rho)-\alpha D_{\rm rel}(\rho\Vert D)$.
If $\lambda=\lambda_{\min}(\mathbf Q)>0$, the sharper physical compression comparison is

$$
\Delta_p(\rho_{\delta,w})\ge m_w\Delta_p^W(\tau_\delta)
+\frac{\lambda R_w}{2N_w}>m_w\Delta_p^W(\tau_\delta)\qquad(0<R_w<\epsilon^2),
\tag{454.13}
$$

where $\Delta_p^W$ uses the literal one-mode jump $e$, actual bias $2M$ and the same
coefficient $\alpha$. At each fixed $p,L,M$, a full neighborhood of faithful densities
around $D$ also has nonnegative deficit, strictly positive away from $D$.

*Proof.* The weighted compression (453.4) and homogeneity give the exact identity

$$
N_w[\Delta_p(\rho_{\delta,w})-m_w\Delta_p^W(\tau_\delta)]
=\Phi(B_\delta+H(w))-\Phi(B_\delta),\qquad
\Phi(B_\delta)=N\Delta_p^W(\tau_\delta).
\tag{454.14}
$$

The quartic remainder proves (454.13). Wu v1 Theorem 3.1, coefficient ordering and the
strict one-mode equality criterion in [Continuation III, (153.3)](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#153-true-cold-marginals-after-the-parity-interpolation)
give $\Delta_p^W(\tau_\delta)\ge0$, with equality exactly at $\delta=v^{-1}$.
This proves the assertion at every positive definite base, including $w=0$.

For the remaining Gibbs base, check all hypotheses of the existing
[Theorem 15.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes).
Take $n=2$, its finite cap bound $B=\beta=2\max(L,M)$, exponent interval $s_-=s_+=p$,
and actual biases $\beta_1=2L,\beta_2=2M\in[0,\beta]$. For any faithful density near $D$, set

$$
X_\rho=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)},\quad c_\rho=\operatorname{Tr}(DX_\rho)>0,
\quad C=\operatorname{diag}(1,1,1,\varepsilon),\quad Y_\rho=CX_\rho C/c_\rho.
\tag{454.15}
$$

Then $Y_\rho>0$, $\operatorname{Tr}(DY_\rho)=1$, and $\|Y_\rho-I\|_{\rm op}\to0$ as $\rho\to D$.
The conjugation (15.2) transports the literal signed jumps to that theorem's original Wick
frame; $C$ commutes with $D$. Its coefficient is $A_p(\beta)=\alpha$, and its exact deficit
(15.3) at $Y_\rho$ is $c_\rho^{-p}\Delta_p(\rho)$, because the sandwiched $p$th power is
$c_\rho^{-p}C\rho C$. Thus Theorem 15.1 supplies a finite neighborhood and strictness
unless $Y_\rho=I$, equivalently $\rho=D$ after trace normalization. At $\delta=v^{-1}$,
$\rho_{\delta,w}\to D$; a nonzero $w$ gives a nondiagonal positive root and cannot give $D$.
The Gibbs deficit itself is zero. This also proves the stated full Gibbs neighborhood. $\square$

The positive-primitive extension and determinant argument are repo-derived from the owner proof
`wu-global-cold-integrated-proof.txt`; §453 supplies the physical expansion and Theorem 15.1 the finite Gibbs input.
GPT Pro independently checked the primitive comparison and the determinant identities. Wu retains authorship of the original full conjecture.
The transverse result covers all $p>1$, $L,M>0$, either physical sign, both complex coherences and every faithful diagonal suffix ratio,
with the exact rate above. Global finite amplitudes, curvature in other directions and the universal all-mode, all-sign,
all-observable inequality (3.54) with $1\le\mu_j^4\le e^\beta$ and coefficient (3.55), hence the unrestricted exact-time
Conjecture 3.14, remain outstanding here. No radius uniform at unbounded temperatures is claimed.

## 追加锚（本行以下为增补区）

## 455. Product-occupation hypercube factorization of the full prefix-coherence Hessian

This append extends §§453–454 at immutable Theory commit
`1fcdce64a45bbd7fcdadad24ef7a5bb61f440e1a` to any finite number of modes and a common cap.
Jinsong Wu's original question is Conjecture 3.14 of *Sharp Logarithmic Sobolev Inequalities
for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, (3.53) and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E53):
for the original semigroup with $\beta=\log\|A\|<\infty$ and $1<u\le r<\infty$,
$\|\Phi_\theta\|_{u\to r}\le1$ if and only if $e^{-2\theta}\le B_u(\beta)/B_r(\beta)$,
where $B_s(b)=\sinh(b/(2s'))/\sinh(b/(2s))$ and $B_s(0)=s-1$.
The sufficient premise (3.54) asks for the sharp inequality for every finite signed-spin
system, every commutation-sign pattern, every $1\le\mu_i^4\le e^\beta$, every real
$1<p<\infty$ and every positive invertible observable, with exactly (3.55).
Wu explicitly notes that a one-qubit proof is insufficient. The crossing-two and tracial
cases already proved in v1 retain their scope; the unrestricted question remains open here.

Use ordinary trace and natural logarithms. Fix $n=m+1\ge1$, arbitrary symmetric signs
$\varepsilon_{ik}\in\{-1,1\}$ for $i\ne k$, $L,M_1,\ldots,M_m>0$, and a finite cap
$\beta\ge2\max(L,M_1,\ldots,M_m)$ (for $m=0$, just $\beta\ge2L$). Put

$$
\begin{gathered}
1<p<\infty,\quad p'=p/(p-1),\quad h=|2/p-1|,\quad r=1+h,\quad s=1-h,\quad c=2/(1-h^2),\\
t=e^L,\quad v_j=e^{M_j},\quad T=\operatorname{diag}(1,t),\quad
d_b=\operatorname{diag}(1,e^b)/(1+e^b),\quad D=d_{2L}\otimes\bigotimes_{j=1}^m d_{2M_j},\\
\alpha=\alpha_p^*(\beta)=\frac{pp'}\beta
\frac{\sinh(\beta/(2p))\sinh(\beta/(2p'))}{\sinh(\beta/2)}.
\end{gathered}\tag{455.1}
$$

In the literal bare Jordan–Wigner frame let $e=|0\rangle\langle1|$,
$Z_i=\operatorname{diag}(1,-1)$ on site $i$ and
$J_i=(\prod_{k<i:\,\varepsilon_{ki}=-1}Z_k)e_i$; in particular $J_1=e\otimes I$.
Set $q_1=t^{-2}$, $q_{j+1}=v_j^{-2}$, $Q_i=J_iJ_i^*$ and use exactly the
homogeneous positive-root functionals of (453.2), now summed over all $n$ modes:

$$
\begin{aligned}
\mathcal E_p(X)&=\sum_{i=1}^n\frac c{1+q_i}\left[
\operatorname{Tr}X^2(Q_i+q_i(I-Q_i))
-q_i^{r/2}\operatorname{Tr}X^sJ_iX^rJ_i^*
-q_i^{s/2}\operatorname{Tr}X^rJ_iX^sJ_i^*\right],\\
\mathcal U(X)&=\operatorname{Tr}X^2(\log X^2-\log D)-n_X\log n_X,
\quad n_X=\operatorname{Tr}X^2,\qquad \Phi=\mathcal E_p-\alpha\mathcal U.
\end{aligned}\tag{455.2}
$$

Both functionals are homogeneous of degree two; the mass term in $\mathcal U$ is essential.
Fix $\delta_j>0$ and all independent $w_z\in\mathbb C$, $z\in\{0,1\}^m$. In suffix-block order set

$$
\begin{gathered}
d_z=\prod_{j:z_j=0}\delta_j,\quad K(w)=\begin{pmatrix}0&w\\\overline w&0\end{pmatrix},\quad
B=\bigoplus_z d_zT,\quad H(w)=\bigoplus_zK(w_z),\quad R_w=\sum_z|w_z|^2,\\
S_d=\sum_zd_z^2=\prod_j(1+\delta_j^2),\quad N=(1+t^2)S_d,\quad N_w=N+2R_w,\quad
\rho_w=(B+H(w))^2/N_w.
\end{gathered}\tag{455.3}
$$

For $\max_z|w_z|<\min_zd_z$ the root is positive. The actual weighted root compression is

$$
\begin{gathered}
G=T/\sqrt{1+t^2},\quad V=\operatorname{Tr}_1[(G\otimes I)\sqrt{\rho_w}]
=\frac{\sqrt{1+t^2}}{\sqrt{N_w}}\operatorname{diag}(d_z),\quad G\otimes V=B/\sqrt{N_w},\\
m_w=\operatorname{Tr}V^2=N/N_w,\qquad
\tau=V^2/m_w=\bigotimes_j\frac{\operatorname{diag}(\delta_j^2,1)}{1+\delta_j^2}.
\end{gathered}\tag{455.4}
$$

Indeed the weighted trace kills every $K(w_z)$. Thus $\tau$ is the physical compressed
suffix; the true marginal instead has masses $[(1+t^2)d_z^2+2|w_z|^2]/N_w$.

**Theorem 455.1 (all complex prefix coherences over a product occupation suffix).** Define

$$
\begin{gathered}
k=\frac{\cosh(hL)-1}{\cosh L-1},\quad S=1-k,\quad P=cS,\quad \Gamma=2L\coth(L/2),\quad
F(x)=\frac{1-e^{-x}[k\cosh(hx)+h\sinh(hx)]}{S},\\
p_j(0)=\frac{\delta_j^2}{1+\delta_j^2},\quad q_j(0)=\frac1{1+v_j^2},\quad
p_j(1)=1-p_j(0),\quad q_j(1)=1-q_j(0),\\
W_{0j}=\frac2{1+v_j^{-2}},\quad W_{1j}=\frac{2v_j^{-2}}{1+v_j^{-2}},\quad
x_j=\log(v_j\delta_j),\quad R_j=\cosh(hx_j),\\
U_j=F(x_j)-\frac{2\alpha}{PW_{0j}}\log\frac{p_j(0)}{q_j(0)},\quad
V_j=F(-x_j)-\frac{2\alpha}{PW_{1j}}\log\frac{p_j(1)}{q_j(1)},\\
H_j=P\operatorname{diag}(\sqrt{W_{0j}},\sqrt{W_{1j}})
\begin{pmatrix}U_j&-\varepsilon_{1,j+1}R_j\\-\varepsilon_{1,j+1}R_j&V_j\end{pmatrix}
\operatorname{diag}(\sqrt{W_{0j}},\sqrt{W_{1j}}).
\end{gathered}\tag{455.5}
$$

For $u\in\{0,1\}^{m-1}$ let $w_{u,j}=(w_{(u,j=0)},w_{(u,j=1)})^\mathsf T$, inserting the
$j$th bit in its original position. At fixed data the exact expansion is

$$
\Phi(B+H(w))-\Phi(B)=\mathcal Q(w)+O(R_w^2),\qquad
\mathcal Q(w)=(P-\alpha\Gamma)\sum_z|w_z|^2
+\sum_{j=1}^m\sum_u w_{u,j}^*H_jw_{u,j}.
\tag{455.6}
$$

Every edge matrix $H_j$ is unshifted: the common prefix slack occurs exactly once.
The form is positive definite unless every $\delta_j=v_j^{-1}$ and $\beta=2L$.
In that exceptional case its kernel is exactly the one-complex-dimensional line

$$
w_z=w_{\mathbf0}\prod_{j=1}^m(\varepsilon_{1,j+1}v_j)^{z_j}.
\tag{455.7}
$$

Its complex rank is then $2^m-1$. The real Hessian is twice $\mathcal Q$ and has real
nullity two in this case. Empty products and edge sums include $n=1$.

*Proof.* We first justify the powers and every physical coefficient. For any real $a$ and $b>0$,
the off-diagonal linear and diagonal quadratic terms of $(bT+K(w))^a$ are
$b^{a-1}\ell_aK(w)$ and $b^{a-2}|w|^2\operatorname{diag}(A_a,B_a)$, where

$$
\ell_a=\frac{t^a-1}{t-1},\quad
A_a=\frac{t^a-1-a(t-1)}{(t-1)^2},\quad
B_a=\frac{1-t^a+at^{a-1}(t-1)}{(t-1)^2}.
\tag{455.8}
$$

Indeed the eigenvalues are $b-|w|^2/[b(t-1)]+O(|w|^4)$ and
$tb+|w|^2/[b(t-1)]+O(|w|^4)$; substituting these in
$f(X)=f(\lambda_-)I+\frac{f(\lambda_+)-f(\lambda_-)}{\lambda_+-\lambda_-}(X-\lambda_-I)$
with $f(y)=y^a$ proves (455.8). In particular direct substitution gives

$$
\ell_r\ell_s=S,\quad A_r+t^sB_r=k+h,\quad A_s+t^rB_s=k-h,\quad
A_r+A_s+t^{-r}B_r+t^{-s}B_s=(1+t^{-2})k.
\tag{455.9}
$$

The prefix jump acts separately in each suffix block. Its quadratic coefficient is
$c[(1+t^{-2})-(1+t^{-2})k]/(1+t^{-2})=P$, independently of $d_z$.
For a suffix jump $j+1$, fix the other bits $u$. Its earlier suffix signs are a scalar
$\pm1$ common to that edge's jump and adjoint, so cancel in each trace. The remaining
prefix unitary is $E_j=\operatorname{diag}(1,\varepsilon_{1,j+1})$.
Write $d_u=\prod_{k\ne j:u_k=0}\delta_k$,
$X_0=d_u\delta_jT+K(w_0)$ and $X_1=d_uT+K(w_1)$. This edge's exact energy is

$$
\frac c{1+v_j^{-2}}\left[\operatorname{Tr}X_0^2+v_j^{-2}\operatorname{Tr}X_1^2
-v_j^{-r}\operatorname{Tr}X_0^sE_jX_1^rE_j
-v_j^{-s}\operatorname{Tr}X_0^rE_jX_1^sE_j\right].
\tag{455.10}
$$

Since $r+s=2$, every quadratic term in the absolute variables $w_0,w_1$ has total
$d_u$-power zero. Substitution of (455.8)–(455.9) gives the two diagonal coefficients

$$
\begin{aligned}
\frac c{1+v_j^{-2}}[2-(k-h)e^{-rx_j}-(k+h)e^{-sx_j}]&=PW_{0j}F(x_j),\\
\frac {cv_j^{-2}}{1+v_j^{-2}}[2-(k+h)e^{sx_j}-(k-h)e^{rx_j}]&=PW_{1j}F(-x_j).
\end{aligned}\tag{455.11}
$$

The coefficient multiplying $2\operatorname{Re}(\overline w_0w_1)$ is
$-\varepsilon_{1,j+1}cS(v_j^{-r}\delta_j^{-h}+v_j^{-s}\delta_j^h)/(1+v_j^{-2})
=-\varepsilon_{1,j+1}P\sqrt{W_{0j}W_{1j}}R_j$.
All other edges are direct summands. No relation between complex phases was imposed.

For entropy put $p(z)=d_z^2/S_d=\prod_jp_j(z_j)$ and $q(z)=\prod_jq_j(z_j)$.
For $f(y)=y^2\log y^2$ the trace coefficient on block $z$ is
$[f'(td_z)-f'(d_z)]/[d_z(t-1)]=4\log d_z+4tL/(t-1)+2$.
The reference-field coefficient is the sum of its two diagonal entries,
$2L-2\log(1+t^2)+2\log q(z)$; the mass correction subtracts $2(\log N+1)$.
Thus the coefficient in $\mathcal U$ is exactly

$$
4\log d_z+\frac{4tL}{t-1}+2
-[2L-2\log(1+t^2)+2\log q(z)]-2(\log N+1)
=\Gamma+2\log\frac{p(z)}{q(z)}
=\Gamma+2\sum_j\log\frac{p_j(z_j)}{q_j(z_j)}.
\tag{455.12}
$$

This proves (455.6), including its single prefix entropy term. Analyticity at $B>0$ and
conjugation by $\operatorname{diag}(1,-1)\otimes I$, which preserves both functionals and
sends $H$ to $-H$, give the quartic remainder, uniformly over complex unit directions.

By (453.8), $\alpha\le\alpha_p^*(2L)=P/\Gamma$ and
$\alpha\le\alpha_p^*(2M_j)$. The unshifted-matrix proof (454.6)–(454.12) uses exactly
these two bounds: the first controls $g$ on $x\le0$ and the small-$M$ estimate from §453;
the second is (454.9) in the positive-primitive comparison. It therefore applies verbatim
with this common cap, without using the added $\kappa$-diagonal of (454.5).
It gives $U_j,V_j>0$, $U_jV_j>R_j^2$ for $x_j\ne0$, and $U_j=V_j=R_j=1$ at zero.
Consequently $H_j$ is positive definite off Gibbs and otherwise has rank one with kernel
$w_1=\varepsilon_{1,j+1}v_jw_0$. Also $P-\alpha\Gamma\ge0$, with equality exactly at
$\beta=2L$, by strict decrease of $\alpha_p^*(b)$ on $b>0$.
If one $\delta_j$ is non-Gibbs, its disjoint edges cover every vertex and already give
positive definiteness; positive prefix slack does likewise. Otherwise a zero must obey
every edge transport. The hypercube is connected and these scalar transports commute
around each square, giving exactly (455.7). For $m=0$ only the prefix slack remains. $\square$

**Corollary 455.2 (physical finite local transfer).** For every fixed parameter tuple above there
is $\eta>0$ such that $\Delta_p(\rho_w)\ge0$ for $R_w<\eta^2$, with equality exactly when
all $\delta_j=v_j^{-1}$ and $w=0$, where
$\Delta_p(\rho)=\mathcal E_p(\sqrt\rho)-\alpha D_{\rm rel}(\rho\Vert D)$.
If $\lambda=\lambda_{\min}(\mathcal Q)>0$, one moreover has

$$
\Delta_p(\rho_w)\ge m_w\Delta_p^{\rm suf}(\tau)+\frac{\lambda R_w}{2N_w}
>m_w\Delta_p^{\rm suf}(\tau)\qquad(0<R_w<\eta^2).
\tag{455.13}
$$

Here the suffix deficit uses its actual restricted signed jumps, product Gibbs density and
the same $\alpha$. At each fixed $n,p$, signs, temperatures and cap, a full neighborhood
of faithful densities around $D$ also has nonnegative deficit, strictly positive off $D$.

*Proof.* The Gibbs prefix contributes zero. On the diagonal product suffix, powers commute
with all sign factors; the spectator trace factors are one. Entropy is additive, so
$\Delta_p^{\rm suf}(\tau)=\sum_j\Delta_p^{(j)}(\tau_j)\ge0$, with equality exactly at all
$\delta_j=v_j^{-1}$, by Wu v1 Theorem 3.1, coefficient ordering and the strict one-mode
criterion [Continuation III, (153.3)](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md).
Compression (455.4) and degree-two homogeneity give exactly

$$
\Phi(B)=N\Delta_p^{\rm suf}(\tau),\qquad
N_w[\Delta_p(\rho_w)-m_w\Delta_p^{\rm suf}(\tau)]
=\Phi(B+H(w))-\Phi(B).
\tag{455.14}
$$

The quartic remainder proves (455.13) after shrinking $\eta$ to preserve positivity.
It remains to handle the Gibbs base, including the complex kernel, without inferring a
finite inequality from a semidefinite Hessian. Apply the existing
[Theorem 15.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes)
at this finite $n$, bound $B_{\rm cap}=\beta$, exponent interval $[p,p]$, and actual biases
$2L,2M_j\in[0,\beta]$. For any faithful density near $D$, set

$$
X_\rho=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)},\quad c_\rho=\operatorname{Tr}(DX_\rho)>0,\quad
C|b\rangle=(-1)^{\sum_{i<k:\,\varepsilon_{ik}=-1}b_ib_k}|b\rangle,\quad
Y_\rho=CX_\rho C/c_\rho.
\tag{455.15}
$$

Then $Y_\rho>0$, $\operatorname{Tr}(DY_\rho)=1$, and $\|Y_\rho-I\|_{\rm op}\to0$.
Since $CD=DC$, (15.2) conjugates the bare jumps to the original Wick frame, and
$(D^{1/(2p)}Y_\rho D^{1/(2p)})^p=c_\rho^{-p}C\rho C$.
Its exact deficit (15.3) is therefore $c_\rho^{-p}\Delta_p(\rho)$ with $A_p(\beta)=\alpha$.
Theorem 15.1 supplies positivity and equality only at $Y_\rho=I$, equivalent to $\rho=D$
after trace normalization. At the Gibbs product base $\rho_w\to D$, while nonzero $w$
has a nondiagonal positive root and cannot give $D$. This completes the local transfer. $\square$

**Corollary 455.3 (Arbitrary faithful diagonal suffixes at the quadratic exponent).**
Let (p=2), and in (455.3) allow any positive (d_z). Write
(pi_z=d_z^2/S_d) for the resulting suffix probability and (q_z) for
the suffix Gibbs product probability. For (R_w>0), put
(
u_z=|w_z|^2/R_w). Then the exact coefficient of (w) obeys
$$
mathcal Q(w)ge (2-alphaGamma)R_w+
 2alpha R_w D_{
m rel}(
uVertpi).
	ag{455.16}
$$
It is positive definite unless (pi=q) and (eta=2L), when its
kernel is (455.7). At each fixed positive definite base the finite
local excess (455.13) holds with (	au=operatorname{diag}(pi_z)).

Proof. The entropy calculation in (455.6) gives the coefficient
(Gamma+2log(pi_z/q_z)) with arbitrary positive (d_z).
At (p=2) one has (h=k=0), (P=2) and (F(x)=1).
On each edge, the suffix energy coefficient is therefore
(2W_{0j}|w_0-arepsilon_{1,j+1}v_j^{-1}w_1|^2), independently of
the ratio of the two unperturbed blocks. Set
(chi_z=prod_jarepsilon_{1,j+1}^{z_j}) and
(w_z=chi_zsqrt{q_z},f_z). The edge sum is
$$
4sum_{j,u}q(u)q_j(0)q_j(1)|f_{(u,0)}-f_{(u,1)}|^2 .
$$
The reverse triangle inequality bounds this below by the same sum
with (|f_z|). The latter is twice the physical suffix energy (448.2)
at the diagonal root with entries (|w_z|). The diagonal product
logarithmic Sobolev inequality gives an energy of at least
(alpha R_w D_{
m rel}(
uVert q)) before that factor of two.
For this inequality, apply the one-mode Wu bound to each conditional
binary row and average with the actual row masses. Their conditional
relative entropies sum to at least (D_{
m rel}(
uVert q)) by
(H(
u)gesum_j H(Z_jmid Z_{-j})).
Now subtract the exact potential
(2alphasum_z |w_z|^2log(pi_z/q_z)) and use
$$
sum_z
u_zlog(pi_z/q_z)
 = D_{
m rel}(
uVert q)-D_{
m rel}(
uVertpi).
$$
This proves (455.16).

If (pi
e q) and (
u=pi), at least one conditional row differs
from its Gibbs row. Indeed, if every row agreed, all ratios
(pi_z/q_z) would coincide along the connected cube. That differing
row has positive mass and contributes a strict one-mode gap. If
(
u
epi), the relative entropy in (455.16) is positive. The
Gibbs case is already Theorem 455.1 and yields exactly the stated
kernel. The compression calculation (455.4) and identity (455.14)
hold with this diagonal (	au), since
(B/sqrt N=Gotimessqrt	au). The quartic remainder therefore gives
(455.13) at every positive definite base. (square)

The hypercube lift is repo-derived from the supplied `wu-product-hypercube-proof.txt`;
§§453–454 supply the two-mode power and unshifted positivity inputs, and Theorem 15.1 the
finite Gibbs input. GPT Pro checked the edge transport and entropy allocation. Independent Codex CLI supplied an all-temperature two-site proof and an exact 320-coefficient replay. The direct physical three-mode replay also checks both complex coordinates across all eight sign matrices at two parameter tuples. The quadratic correlated extension follows from the actual classical entropy potential. Wu retains authorship of the model, functionals, coefficient and original question.
The surviving transverse scope is one active first mode's entire complex coherence array over any
faithful product occupation suffix, at arbitrary finite $n$, signs, positive finite temperatures and
common finite cap, for every real $p>1$. Signs between suffix modes cancel in this curvature.
Correlated suffix bases at general real exponents, other directions away from the Gibbs neighborhood and arbitrary
finite amplitudes require further control. The universal all-observable (3.54), hence the unrestricted
exact-time Conjecture 3.14, is not established. No dimension- or temperature-uniform radius,
exhaustive literature priority, Lean/kernel verification or frozen status is asserted.

## 追加锚（本行以下为增补区）
