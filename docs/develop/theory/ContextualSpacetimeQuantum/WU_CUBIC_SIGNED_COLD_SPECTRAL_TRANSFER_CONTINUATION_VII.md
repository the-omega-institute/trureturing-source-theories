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
