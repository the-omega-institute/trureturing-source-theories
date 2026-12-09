# Wu cubic signed cold spectral transfer, continuation VIII — a uniform exponent interval over correlated suffixes

This continuation follows §§453–455 of
[Continuation VII](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VII.md)
at Theory revision `8776ef3814c8e4e5b57ff87e72a6e88e82af4915`.
It extends the product-suffix curvature result to correlated suffix laws
on a fixed interval of exponents about $p=2$.

The original motivation, physical functionals and proposed coefficient are
Jinsong Wu's *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/abs/2610.33686v1).
We prove a neighborhood of the quadratic exponent for one active first mode's
entire complex coherence array over an arbitrary faithful diagonal suffix,
including correlated suffixes approaching the boundary of their simplex.
The exponent interval depends on the fixed finite system. The finite
compression consequence is local at each faithful base.

## 456. A suffix-floor-free exponent interval for the exact correlated transverse Hessian

All traces are ordinary matrix traces, and all logarithms are natural.
Fix $n=m+1\ge2$, positive finite half-biases $L,M_1,\ldots,M_m$, and a
finite cap $\beta=2C\ge2\max(L,M_1,\ldots,M_m)$. Thus the actual physical
biases are $2L,2M_j$, while $\beta$ is retained as the cap, including when
it is strictly larger than all actual biases. Fix arbitrary symmetric
exchange signs $\varepsilon_{ik}\in\{-1,1\}$, and put

$$
\begin{gathered}
t=e^L,\quad v_j=e^{M_j},\quad T=\operatorname{diag}(1,t),\quad
d_b=\frac{\operatorname{diag}(1,e^b)}{1+e^b},\\
q_j(0)=\frac1{1+v_j^2},\quad q_j(1)=\frac{v_j^2}{1+v_j^2},\quad
q_z=\prod_{j=1}^m q_j(z_j),\quad
D=d_{2L}\otimes\operatorname{diag}(q_z).
\end{gathered}
\tag{456.1}
$$

In the literal forward Jordan–Wigner frame use
$e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$,
$J_i=(\prod_{k<i:\,\varepsilon_{ki}=-1}Z_k)e_i$ and
$Q_i=J_iJ_i^\ast$. Write $a_1=t^{-2}$ and $a_{j+1}=v_j^{-2}$ for the
thermal rate ratios; these scalars are distinct from the suffix law $q$.
For $1<p<\infty$ set

$$
\begin{gathered}
p'=\frac p{p-1},\quad h=|2/p-1|,\quad r=1+h,\quad s=1-h,\quad
c=\frac2{1-h^2},\\
\alpha_h=\alpha_p^*(2C)
=\frac{pp'}{2C}
  \frac{\sinh(C/p)\sinh(C/p')}{\sinh C},\\
\mathcal E_p(X)=\sum_{i=1}^n\frac c{1+a_i}
\left[\operatorname{Tr}X^2\{Q_i+a_i(I-Q_i)\}
-a_i^{r/2}\operatorname{Tr}X^sJ_iX^rJ_i^\ast
-a_i^{s/2}\operatorname{Tr}X^rJ_iX^sJ_i^\ast\right],\\
\mathcal U(X)=\operatorname{Tr}X^2(\log X^2-\log D)
-n_X\log n_X,\qquad n_X=\operatorname{Tr}X^2,\qquad
\Phi_h(X)=\mathcal E_p(X)-\alpha_h\mathcal U(X).
\end{gathered}
\tag{456.2}
$$

The replacement of $2/p-1$ by its absolute value only exchanges the two
mixed traces. Both functionals in (456.2) are homogeneous of degree two.
In particular the mass-normalization term in $\mathcal U$ is part of the
functional throughout.

Let $\pi=(\pi_z)_{z\in\{0,1\}^m}$ be any faithful probability, with no
product assumption. In suffix-block order define

$$
\begin{gathered}
B_\pi=\bigoplus_z\sqrt{\pi_z}\,T,\quad
K(w)=\begin{pmatrix}0&w\\\overline w&0\end{pmatrix},\quad
H(w)=\bigoplus_z K(w_z),\quad R_w=\sum_z|w_z|^2,\\
N=1+t^2,\qquad N_w=N+2R_w,\qquad
\rho_{\pi,w}=\frac{(B_\pi+H(w))^2}{N_w}.
\end{gathered}
\tag{456.3}
$$

The complex numbers $w_z$ are independent. For example,
$\max_z|w_z|<\min_z\sqrt{\pi_z}$ ensures a positive root. This sufficient
amplitude condition is imposed only at a fixed faithful base, and is not
a lower-bound hypothesis on the suffix laws in the curvature assertion.

For $K>0$ introduce

$$
\Gamma_K=2K\coth(K/2),\quad
k_K(h)=\frac{\cosh(hK)-1}{\cosh K-1},\quad
S_K(h)=1-k_K(h),\quad
P_L(h)=\frac{2S_L(h)}{1-h^2},\quad
u_h=\frac{\alpha_h}{P_L(h)}
=\frac{S_C(h)}{S_L(h)\Gamma_C}.
\tag{456.4}
$$

For an edge in direction $j$, fix all other bits $u$ and denote its
endpoints by $z_0=(u,j=0)$ and $z_1=(u,j=1)$. Its parameters are

$$
\begin{gathered}
x_{j,u}=M_j+\frac12\log\frac{\pi_{z_0}}{\pi_{z_1}},\qquad
W_{0j}=\frac2{1+v_j^{-2}}=2q_j(1),\quad
W_{1j}=\frac{2v_j^{-2}}{1+v_j^{-2}}=2q_j(0),\\
F_h(x)=\frac{1-e^{-x}[k_L(h)\cosh(hx)+h\sinh(hx)]}{S_L(h)},\\
G_{h,j}(x)=
\begin{pmatrix}
F_h(x)&-\varepsilon_{1,j+1}\cosh(hx)\\
-\varepsilon_{1,j+1}\cosh(hx)&F_h(-x)
\end{pmatrix},\qquad
D_j^{\rm edge}=\operatorname{diag}(\sqrt{W_{0j}},\sqrt{W_{1j}}).
\end{gathered}
\tag{456.5}
$$

The row index $u$ in $x_{j,u}$ is essential for a correlated $\pi$.
The weights $W_{0j},W_{1j}$ are the actual physical weights, and will not
be replaced by a scalar multiple of the identity in the exact matrix.

**Theorem 456.1 (uniform exponent interval over arbitrary correlated suffix laws).**
For every $1<p<\infty$ and every faithful $\pi$, the exact quadratic
coefficient in the transverse expansion is $\mathcal Q_h^\pi(w)
=P_L(h)w^\ast A_h(\pi)w$, where the Hermitian matrix $A_h(\pi)$ is given by

$$
\begin{aligned}
w^\ast A_h(\pi)w
={}&\sum_z\left[1-u_h\left(\Gamma_L+2\log\frac{\pi_z}{q_z}\right)\right]|w_z|^2\\
&+\sum_{j=1}^m\sum_u
w_{u,j}^\ast D_j^{\rm edge}G_{h,j}(x_{j,u})D_j^{\rm edge}w_{u,j},
\qquad w_{u,j}=\begin{pmatrix}w_{z_0}\\w_{z_1}\end{pmatrix},\\
\Phi_h(B_\pi+H(w))-\Phi_h(B_\pi)
={}&\mathcal Q_h^\pi(w)+O_{p,\pi}(R_w^2).
\end{aligned}
\tag{456.6}
$$

The other fixed data in the remainder constant are suppressed. The real
Hessian is twice this quadratic form. There exist $\eta\in(0,1/4)$ and
$c_*>0$, depending only on $m,L,M_1,\ldots,M_m,C$, such that for
$|2/p-1|<\eta$ and every faithful $\pi$,

$$
\mathcal Q_h^\pi(w)\ge c_*\|\pi-q\|_1^2R_w.
\tag{456.7}
$$

In this same interval the form is positive definite unless
$\pi=q$ and $C=L$. In that exceptional case it is positive semidefinite
and its kernel is exactly the complex line

$$
w_z=\zeta\,\chi_z\sqrt{q_z},\qquad
\chi_z=\prod_{j=1}^m\varepsilon_{1,j+1}^{z_j},\qquad \zeta\in\mathbb C.
\tag{456.8}
$$

Equivalently this is (455.7), with complex rank $2^m-1$ and real nullity
two. If $C>L$, there is also a positive lower bound for
$\mathcal Q_h^\pi(w)/R_w$ independent of the faithful law $\pi$.
All the assertions hold without any positive lower bound on $\min_z\pi_z$.

*Proof.* We derive the physical matrix before estimating it.
For $b>0$ and real $a$, the off-diagonal linear and diagonal quadratic
coefficients of $(bT+K(w))^a$ are, respectively,
$b^{a-1}\ell_aK(w)$ and
$b^{a-2}|w|^2\operatorname{diag}(U_a,V_a)$, where

$$
\ell_a=\frac{t^a-1}{t-1},\qquad
U_a=\frac{t^a-1-a(t-1)}{(t-1)^2},\qquad
V_a=\frac{1-t^a+at^{a-1}(t-1)}{(t-1)^2}.
\tag{456.9}
$$

Indeed the two eigenvalues are
$b-|w|^2/[b(t-1)]+O(|w|^4)$ and
$tb+|w|^2/[b(t-1)]+O(|w|^4)$; substituting them in the two-point
spectral interpolation formula proves (456.9), including the diagonal
entries. Direct substitution using $r+s=2$ gives

$$
\begin{gathered}
\ell_r\ell_s=S_L,\quad
U_r+t^sV_r=k_L+h,\quad U_s+t^rV_s=k_L-h,\\
U_r+U_s+t^{-r}V_r+t^{-s}V_s=(1+t^{-2})k_L.
\end{gathered}
\tag{456.10}
$$

The first-mode jump acts within each prefix block. The last identity
therefore makes its quadratic coefficient exactly $cS_L=P_L$ on every
$|w_z|^2$, independently of $\pi_z$.

For a suffix edge put $b_a=\sqrt{\pi_{z_a}}$,
$X_a=b_aT+K(w_{z_a})$ and
$E_j=\operatorname{diag}(1,\varepsilon_{1,j+1})$. All earlier suffix
sign factors are scalars on this edge. Each occurs together with its
adjoint and cancels. The edge energy is precisely

$$
\frac c{1+v_j^{-2}}\left[
\operatorname{Tr}X_0^2+v_j^{-2}\operatorname{Tr}X_1^2
-v_j^{-r}\operatorname{Tr}X_0^sE_jX_1^rE_j
-v_j^{-s}\operatorname{Tr}X_0^rE_jX_1^sE_j\right].
\tag{456.11}
$$

Apply (456.9) to the two factors with their separate scales $b_0,b_1$.
Writing $x=M_j+\log(b_0/b_1)$, the coefficients on
$|w_{z_0}|^2,|w_{z_1}|^2$ are

$$
\begin{aligned}
\frac c{1+v_j^{-2}}[2-(k_L-h)e^{-rx}-(k_L+h)e^{-sx}]
&=P_LW_{0j}F_h(x),\\
\frac {cv_j^{-2}}{1+v_j^{-2}}[2-(k_L+h)e^{sx}-(k_L-h)e^{rx}]
&=P_LW_{1j}F_h(-x).
\end{aligned}
\tag{456.12}
$$

The coefficient multiplying $2\operatorname{Re}(\overline w_{z_0}w_{z_1})$ is

$$
-\frac{\varepsilon_{1,j+1}cS_L}{1+v_j^{-2}}
\left[v_j^{-r}(b_0/b_1)^{-h}+v_j^{-s}(b_0/b_1)^h\right]
=-\varepsilon_{1,j+1}P_L\sqrt{W_{0j}W_{1j}}\cosh(hx).
\tag{456.13}
$$

These formulas use only the actual ratio of the two roots. A common
scale cancels because the coefficient has total scale degree zero.
They require neither a product representation of $\pi$ nor a relation
between the phases of the $w_z$.

For the entropy, put $f(y)=y^2\log y^2$. On block $z$, the trace
coefficient is

$$
\frac{f'(t\sqrt{\pi_z})-f'(\sqrt{\pi_z})}
 {\sqrt{\pi_z}(t-1)}
=2\log\pi_z+\frac{4tL}{t-1}+2.
$$

The coefficient of $\operatorname{Tr}X^2\log D$ is
$2L-2\log(1+t^2)+2\log q_z$. Since $n_{B_\pi+H}=N+2R_w$,
the mass term subtracts $2(\log N+1)$ on each $|w_z|^2$. Their
difference is exactly

$$
2\log\pi_z+\frac{4tL}{t-1}+2
-[2L-2\log(1+t^2)+2\log q_z]-2(\log N+1)
=\Gamma_L+2\log\frac{\pi_z}{q_z}.
\tag{456.14}
$$

This is a global correlated entropy field, allocated once at each
vertex. Summing independent conditional logarithms instead would not
give this field. Equations (456.12)–(456.14) prove the matrix in
(456.6). Analyticity at $B_\pi>0$ gives a power series in the real and
imaginary parts of $w$. Conjugation by $Z_1\otimes I$ preserves both
functionals and sends $H(w)$ to $-H(w)$. Hence odd total degrees vanish,
and the remainder after the quadratic term is $O(R_w^2)$, uniformly
over complex unit directions at this fixed faithful base.

We next prove a comparison valid for every edge ratio, including
unbounded ratios. Suppress the index $j$ and write $G_0$ for
$\left(\begin{smallmatrix}1&-\varepsilon\\-\varepsilon&1\end{smallmatrix}\right)$.
For $0\le h\le1/4$ and all $x\in\mathbb R$ we claim

$$
G_h(x)\succeq G_0-24h^2I_2.
\tag{456.15}
$$

Here $\succeq$ is Loewner order. At $h=0$ the assertion is equality.
For $h>0$, a diagonal sign conjugation removes $\varepsilon$, and
interchanging the coordinates replaces $x$ by $-x$. It suffices to
consider $x\ge0$ and $\varepsilon=1$. Convexity of $\sinh$ gives

$$
0\le k_L=\frac{\sinh^2(hL/2)}{\sinh^2(L/2)}\le h^2,
\qquad S_L\ge1-h^2\ge15/16.
\tag{456.16}
$$

Using $\cosh y\le e^y$ and $\sinh y\le ye^y$ for $y\ge0$,

$$
F_h(x)-1
=\frac{k_L-e^{-x}[k_L\cosh(hx)+h\sinh(hx)]}{S_L}
\ge-\frac{16}{15}h^2(1+x)e^{-3x/4}\ge-2h^2.
\tag{456.17}
$$

For the last bound, $(1+x)e^{-3x/4}$ has maximum at $x=1/3$,
with value less than $4/3$. If $0\le x\le2$, then

$$
\begin{gathered}
F_h(-x)-1
=\frac{k_L+e^x[h\sinh(hx)-k_L\cosh(hx)]}{S_L}
\ge-\frac{16}{15}h^2e^2\cosh(1/2)>-18h^2,\\
0\le\cosh(hx)-1\le\tfrac12(hx)^2e^{hx}<4h^2.
\end{gathered}
\tag{456.18}
$$

The numerical inequalities follow, for example, from $e^2<8$,
$\cosh(1/2)<2$ and $e^{1/2}<2$. The two diagonal lower bounds
and the off-diagonal bound give
$G_h(x)-G_0\succeq-22h^2I_2$ by the row-sum bound for a Hermitian matrix.

For $x\ge2$ the function $y\coth y$ is increasing, since its
derivative has the sign of $\sinh(2y)-2y$. Consequently

$$
h\coth(hx)\le h\coth(2h)
\le\tfrac14\coth(1/2)<\tfrac35.
$$

The last inequality is equivalent to $e>17/7$, which follows from
$e>5/2$. Since $k_L\le h^2$, the second diagonal difference
$d=F_h(-x)-1$ satisfies

$$
d\ge\frac{2e^x h\sinh(hx)}{5S_L}>0.
$$

With $b=\cosh(hx)-1$, the same elementary exponential bounds give

$$
\frac{b^2}{d}
\le\frac58h^2x^3e^{-(1-2h)x}
\le\frac58h^2(6/e)^3<10h^2.
\tag{456.19}
$$

Indeed $\sinh(hx)\ge hx$, $S_L\le1$, and the maximum of
$x^3e^{-x/2}$ is $(6/e)^3$. Completing the square in the second
coordinate shows that
$\left(\begin{smallmatrix}a&-b\\-b&d\end{smallmatrix}\right)
\succeq\operatorname{diag}(a-b^2/d,0)$.
Together with (456.17), this gives the stronger bound
$G_h(x)-G_0\succeq-12h^2I_2$ in this region. Thus (456.15) holds
on the entire real line.

We now incorporate the true weights and the entropy coefficient.
For $0<h<1$, the function $K\mapsto k_K(h)$ is decreasing: the
logarithmic derivative of $\sinh(hK/2)/\sinh(K/2)$ is nonpositive
by the increase of $y\coth y$. Since $C\ge L$,
$S_C\ge S_L$, whereas $S_C\le1$ and $S_L\ge1-h^2$. Thus

$$
u_0=\frac1{\Gamma_C},\qquad
0\le u_h-u_0\le\frac{16h^2}{15\Gamma_C}
\quad(0\le h\le1/4).
\tag{456.20}
$$

In a fixed direction the edges form a perfect matching. Congruence
of (456.15) by $D_j^{\rm edge}$ loses at most $48h^2I_2$, because
$0<W_{aj}<2$. This bound is applied only for comparison; the exact
weights in (456.6) are retained. Finally, with
$q_{\min}=\min_zq_z>0$, the entropy field obeys the one-sided bound

$$
\Gamma_L+2\log(\pi_z/q_z)
\le B_*:=\Gamma_L+2\log(1/q_{\min}).
$$

There is no lower bound on this field as $\pi_z\downarrow0$.
Such a negative divergence improves the comparison because
$u_h-u_0\ge0$. Equations (456.15) and (456.20) therefore yield

$$
\begin{gathered}
A_h(\pi)\succeq A_0(\pi)-K_*h^2I,\\
K_*=48m+\frac{16}{15\Gamma_C}
 \left[\Gamma_L+2\log(1/q_{\min})\right].
\end{gathered}
\tag{456.21}
$$

This is uniform over all faithful correlated $\pi$. The only minimum
probability entering $K_*$ belongs to the fixed Gibbs reference $q$.

The next step is a quantitative margin at $p=2$. We use the sharp
Bernoulli logarithmic Sobolev inequality of Diaconis–Saloff-Coste,
*Logarithmic Sobolev inequalities for finite Markov chains*,
Ann. Appl. Probab. **6** (1996), 695–750, Appendix A, Theorem A.2,
p. 743, with the entropy and Dirichlet-form conventions on p. 696,
[DOI: 10.1214/aoap/1034968224](https://doi.org/10.1214/aoap/1034968224).
The source is also available in
[Saloff-Coste's Cornell copy](https://pi.math.cornell.edu/~lsc/papers/log-aoap.pdf).
In probability weights $a,b>0$, $a+b=1$, its normalization is

$$
\operatorname{Ent}_{(a,b)}(f^2)
\le \frac{ab}{\mathfrak L(a,b)}(f_0-f_1)^2,\qquad
\mathfrak L(a,b)=\frac{b-a}{\log b-\log a},\quad
\mathfrak L(a,a)=a.
\tag{456.22}
$$

Here entropy means
$\sum_a q_a f_a^2\log f_a^2-(\sum_aq_af_a^2)\log(\sum_aq_af_a^2)$.
In the source's two-state chain the off-diagonal transition
probabilities are $b,a$, so its Dirichlet form is
$ab(f_0-f_1)^2$ and its sharp constant is $\mathfrak L(a,b)$.
Our physical diagonal energy has rate two, and hence coefficient
$2\mathfrak L(a,b)$. In particular the required coefficients are

$$
b_j=2\mathfrak L(q_j(0),q_j(1))=\frac{\tanh M_j}{M_j},\qquad
b_*:=\min_jb_j\ge\frac{\tanh C}{C},\qquad
\alpha_0=\frac2{\Gamma_C}=\frac{\tanh(C/2)}C<b_*.
\tag{456.23}
$$

The inequality for $b_*$ follows because $x\mapsto\tanh x/x$
decreases on $x>0$; its derivative has the sign of $2x-\sinh(2x)$.
This strict separation is the reason for using the sharp classical
constant rather than only the one-mode noncommutative coefficient.

Normalize $R_w=1$ and put $\nu_z=|w_z|^2$. The diagonal sign gauge
$w_z=\chi_z\sqrt{q_z}\,f_z$ removes every edge sign. At $h=0$,
the edge part of $w^\ast A_0(\pi)w$ is exactly

$$
\sum_{j,u}2q(u)q_j(0)q_j(1)
 |f_{(u,0)}-f_{(u,1)}|^2,
\qquad q(u)=\prod_{k\ne j}q_k(u_k).
\tag{456.24}
$$

Taking absolute values of the $f_z$ can only decrease this energy.
For a row of positive $\nu$-mass $\nu(u)$, write its conditional
law as $\nu_j(\cdot\mid u)$. The row in (456.24), after taking
magnitudes, is

$$
2\nu(u)q_j(0)q_j(1)
\left(\sqrt{\frac{\nu_j(0\mid u)}{q_j(0)}}
-\sqrt{\frac{\nu_j(1\mid u)}{q_j(1)}}\right)^2
\ge b_j\nu(u)D_{\rm rel}(\nu_j(\cdot\mid u)\Vert q_j).
$$

This follows directly from (456.22); zero-mass rows contribute zero.
To tensorize, use the entropy chain rule and conditioning:

$$
\begin{aligned}
\sum_{j,u}\nu(u)D_{\rm rel}(\nu_j(\cdot\mid u)\Vert q_j)
&=-\sum_j H_\nu(Z_j\mid Z_{-j})-\sum_z\nu_z\log q_z\\
&\ge-H(\nu)-\sum_z\nu_z\log q_z
=D_{\rm rel}(\nu\Vert q).
\end{aligned}
\tag{456.25}
$$

The inequality holds because
$H(\nu)=\sum_jH_\nu(Z_j\mid Z_1,\ldots,Z_{j-1})
\ge\sum_jH_\nu(Z_j\mid Z_{-j})$. It includes laws $\nu$ on the
boundary by continuity. Thus (456.24) is at least
$b_*D_{\rm rel}(\nu\Vert q)$.

Since $2u_0=\alpha_0$ and
$\sum_z\nu_z\log(\pi_z/q_z)
=D_{\rm rel}(\nu\Vert q)-D_{\rm rel}(\nu\Vert\pi)$, the exact
potential gives

$$
\begin{aligned}
w^\ast A_0(\pi)w
&\ge\delta_0+\alpha_0D_{\rm rel}(\nu\Vert\pi)
 +(b_*-\alpha_0)D_{\rm rel}(\nu\Vert q)\\
&\ge\delta_0+c_0\|\pi-q\|_1^2,\\
\delta_0&=1-\frac{\Gamma_L}{\Gamma_C},\qquad
c_0=\frac14\min\{\alpha_0,b_*-\alpha_0\}>0.
\end{aligned}
\tag{456.26}
$$

For the second line, Pinsker's inequality gives
$D_{\rm rel}(\nu\Vert\pi)\ge\|\nu-\pi\|_1^2/2$ and its
$q$ analogue; then use the triangle inequality and
$a^2+b^2\ge(a+b)^2/2$. This proves the margin even when some
$w_z$ vanish.

The function $K\mapsto\Gamma_K$ is strictly increasing for $K>0$,
as follows from $\sinh K>K$. If $C>L$, then $\delta_0>0$.
Choose $\eta<1/4$ so that $K_*\eta^2\le\delta_0/2$.
Equations (456.21) and (456.26) give, for every faithful $\pi$,

$$
A_h(\pi)\succeq
\left[\delta_0/2+c_0\|\pi-q\|_1^2\right]I
\quad(0\le h<\eta).
\tag{456.27}
$$

Moreover $P_L\ge2$ by (456.16). This proves the theorem in the
unsaturated-prefix case, with a positive uniform spectral lower bound.

It remains to treat $C=L$, where an additive $O(h^2)$ comparison
alone cannot resolve an arbitrarily small neighborhood of $q$.
At $\pi=q$ every $x_{j,u}=0$, $F_h(0)=1$ and $\cosh(hx_{j,u})=1$.
Also $u_h=1/\Gamma_L$ for every $h$. Thus $A_h(q)$ is independent
of $h$ and is the connected signed weighted cube Laplacian whose
quadratic form is

$$
\sum_{j,u}W_{0j}
 |w_{z_0}-\varepsilon_{1,j+1}v_j^{-1}w_{z_1}|^2.
\tag{456.28}
$$

Its zero vectors obey the edge transport
$w_{z_1}=\varepsilon_{1,j+1}v_jw_{z_0}$. The transports commute
around every square. Connectivity gives precisely (456.8), and all
remaining eigenvalues are strictly positive.

Extend $h$ to a signed real variable near zero. All the entries of
$A_h(\pi)$ are even real-analytic functions of $h$ and are real
analytic in $\pi$ on the positive simplex. Near $(0,q)$ the simple
lowest eigenvalue therefore has a real-analytic branch
$\lambda_h(\pi)$, still separated from the other eigenvalues on
a smaller parameter neighborhood. For every such $h$,
$\lambda_h(q)=0$ and a normalized eigenvector is
$w^G_z=\chi_z\sqrt{q_z}$.

We verify the derivative cancellation for every $h$, not just at
$h=0$. Differentiation with respect to the edge variable gives

$$
\left.\frac{d}{dx}\cosh(hx)\right|_{x=0}=0,\qquad
F_h'(0)=\frac{k_L-h^2}{S_L}.
\tag{456.29}
$$

Let $\dot\pi$ be any probability tangent vector, so
$\sum_z\dot\pi_z=0$. On an edge its contribution to
$(w^G)^\ast\dot A_h w^G$ is

$$
F_h'(0)\dot x_{j,u}
 [W_{0j}q_{z_0}-W_{1j}q_{z_1}]=0,
\qquad
W_{0j}q_{z_0}=W_{1j}q_{z_1}
=2q(u)q_j(0)q_j(1).
\tag{456.30}
$$

The off-diagonal derivative is zero by (456.29). The global
entropy-field contribution is
$-2u_h\sum_zq_z\dot\pi_z/q_z=-2u_h\sum_z\dot\pi_z=0$.
The derivative formula for a simple eigenvalue consequently yields

$$
D_\pi\lambda_h(q)[\dot\pi]=0
\quad\hbox{for every probability tangent }\dot\pi
\hbox{ and every sufficiently small }h.
\tag{456.31}
$$

Let $d=2^m$. At $h=0$, (456.26) implies
$\lambda_0(\pi)\ge c_0\|\pi-q\|_1^2
\ge c_0\|\pi-q\|_2^2$. Together with its zero value and first
derivative at $q$, this gives
$D_\pi^2\lambda_0(q)\succeq2c_0I$ on the affine probability
tangent space, in its Euclidean metric. By continuity, choose
$r_0>0$ and $\eta_0>0$ so that the closed affine ball
$\|\pi-q\|_2\le r_0$ is contained in the positive simplex,
the branch remains the lowest eigenvalue there, and

$$
D_\pi^2\lambda_h(\pi)\succeq c_0I
\quad\hbox{when }|h|\le\eta_0,\quad\|\pi-q\|_2\le r_0.
$$

Taylor's integral formula about $q$, using (456.31), now gives

$$
\lambda_h(\pi)\ge\frac{c_0}{2}\|\pi-q\|_2^2
\ge\frac{c_0}{2d}\|\pi-q\|_1^2
\quad(\|\pi-q\|_2\le r_0).
\tag{456.32}
$$

For the complementary region, choose
$0<\eta<\min(1/4,\eta_0)$ with
$K_*\eta^2\le c_0r_0^2/2$. Here (456.21) and (456.26), with
$\delta_0=0$, imply

$$
\lambda_{\min}(A_h(\pi))
\ge c_0\|\pi-q\|_1^2-K_*h^2
\ge\frac{c_0}{2}\|\pi-q\|_1^2
\quad(\|\pi-q\|_2\ge r_0).
\tag{456.33}
$$

The local region and its complement exhaust every faithful suffix
law, including laws arbitrarily close to any boundary face. Combining
(456.32)–(456.33) and $P_L\ge2$ proves (456.7), for example with
$c_*=c_0/d$ in this case. It proves positive definiteness for
$\pi\ne q$; (456.28) proves the exact exceptional kernel at $q$.
All sign choices are removed by the fixed diagonal gauge $\chi$,
so the interval and constants can be chosen independently of those
choices. Their dependence is only on the stated fixed data. $\square$

**Corollary 456.2 (physical finite local compression over a correlated suffix).**
Fix the data of Theorem 456.1 and an exponent satisfying
$|2/p-1|<\eta$. Define

$$
\Delta_p(\rho)=\mathcal E_p(\sqrt\rho)-\alpha_hD_{\rm rel}(\rho\Vert D),
\qquad \tau_\pi=\operatorname{diag}(\pi_z).
$$

Let $\Delta_p^{\rm suf}$ use the actual restricted suffix strings,
Gibbs density $\operatorname{diag}(q_z)$ and the same cap coefficient
$\alpha_h$. At every fixed faithful $\pi$ there is $\epsilon>0$
such that $\Delta_p(\rho_{\pi,w})\ge0$ for $R_w<\epsilon^2$.
Within this neighborhood equality holds exactly when $\pi=q$ and
$w=0$. Whenever the coefficient matrix of $\mathcal Q_h^\pi$ is
positive definite, with least eigenvalue $\lambda>0$, the radius
can be chosen so that

$$
\Delta_p(\rho_{\pi,w})
\ge m_w\Delta_p^{\rm suf}(\tau_\pi)
+\frac{\lambda R_w}{2N_w}
>m_w\Delta_p^{\rm suf}(\tau_\pi)
\quad(0<R_w<\epsilon^2),\qquad m_w=\frac N{N_w}.
\tag{456.34}
$$

*Proof.* The weighted root compression keeps the physical mass exactly.
With $G=T/\sqrt{1+t^2}$,

$$
\begin{gathered}
V=\operatorname{Tr}_1[(G\otimes I)\sqrt{\rho_{\pi,w}}]
=\frac{\sqrt{1+t^2}}{\sqrt{N_w}}\operatorname{diag}(\sqrt{\pi_z}),\\
G\otimes V=B_\pi/\sqrt{N_w},\qquad
\operatorname{Tr}V^2=m_w=N/N_w,\qquad V^2/m_w=\tau_\pi.
\end{gathered}
\tag{456.35}
$$

The trace kills every off-diagonal prefix block. The resulting suffix
is the compressed-root suffix $\tau_\pi$; the true marginal has
entries $[N\pi_z+2|w_z|^2]/N_w$. These generally differ.

At $B_\pi/\sqrt N=G\otimes\sqrt{\tau_\pi}$ the prefix energy
vanishes, each spectator prefix trace is one, and the suffix sign
factors cancel against the diagonal matrices. Relative entropy is
additive against the product reference even though $\pi$ itself is
correlated. Consequently homogeneity gives the exact identities

$$
\begin{gathered}
\Phi_h(B_\pi)=N\Delta_p^{\rm suf}(\tau_\pi),\\
N_w\left[\Delta_p(\rho_{\pi,w})
-m_w\Delta_p^{\rm suf}(\tau_\pi)\right]
=\Phi_h(B_\pi+H(w))-\Phi_h(B_\pi).
\end{gathered}
\tag{456.36}
$$

For completeness, the diagonal correlated suffix deficit is
nonnegative by the actual conditional-row argument. In direction
$j$ its energy is the sum of the one-site physical energies of
$\pi_j(\cdot\mid u)$ with their actual row masses $\pi(u)$.
There is no replacement by a product surrogate. Wu v1 Theorem 3.1
and the one-site coefficient ordering
$\alpha_p^*(2M_j)\ge\alpha_p^*(2C)=\alpha_h$ give a lower bound
$\alpha_h\sum_{j,u}\pi(u)D_{\rm rel}(\pi_j(\cdot\mid u)\Vert q_j)$.
Equation (456.25) applied to $\pi$ bounds this below by
$\alpha_hD_{\rm rel}(\pi\Vert q)$. The strict one-site diagonal
equality criterion used in Corollary 455.2 shows that a non-Gibbs
conditional row contributes a strict gap. If every conditional
row equals $q_j$, then $\pi_z/q_z$ is constant along every cube
edge, hence $\pi=q$ by connectivity and normalization. Thus
$\Delta_p^{\rm suf}(\tau_\pi)>0$ unless $\pi=q$.

At a positive definite base, (456.6) and (456.36) imply (456.34)
after shrinking $\epsilon$ so that the quartic error is at most
$\lambda R_w/2$ and the root remains positive. This proves the
corollary at all such bases.

At the remaining base $\pi=q$, $C=L$, the Hessian has the genuine
kernel (456.8); its semidefiniteness alone would not imply a finite
inequality. We use the established full local Gibbs theorem,
[Theorem 15.1 and the physical-frame identity (15.2)](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes),
at this fixed finite $n$, cap bound $\beta$ and exponent $p$.
To specify the transport, for a faithful density near $D$ put

$$
\begin{gathered}
X_\rho=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)},\qquad
\gamma_\rho=\operatorname{Tr}(DX_\rho)>0,\\
\mathscr C|b\rangle
=(-1)^{\sum_{i<k:\,\varepsilon_{ik}=-1}b_ib_k}|b\rangle,
\qquad Y_\rho=\mathscr C X_\rho\mathscr C/\gamma_\rho.
\end{gathered}
\tag{456.37}
$$

Then $\operatorname{Tr}(DY_\rho)=1$ and
$\|Y_\rho-I\|_{\rm op}\to0$ as $\rho\to D$.
The unitary $\mathscr C$ commutes with $D$ and conjugates the literal
forward-string generator to Wu's signed-Wick generator as in (15.2).
Moreover

$$
(D^{1/(2p)}Y_\rho D^{1/(2p)})^p
=\gamma_\rho^{-p}\mathscr C\rho\mathscr C.
$$

Thus the exact operator deficit of (15.3), including its mass
entropy, is $\gamma_\rho^{-p}\Delta_p(\rho)$. Theorem 15.1 gives
nonnegativity, with equality only at $Y_\rho=I$, equivalently
$\rho=D$ after trace normalization. At this base
$\rho_{q,w}\to D$ as $w\to0$; nonzero $w$ makes its positive
root nondiagonal, so it cannot equal $D$. This handles the entire
kernel as well as its transverse complement, and proves the stated
finite local conclusion. $\square$

The proof supplies an interval
$2/(1+\eta)<p<2/(1-\eta)$ for the fixed mode count, biases and cap.
It does not assert an unrestricted exponent result. The curvature
estimate is uniform as a faithful correlated suffix collapses, while
the finite amplitude radius in Corollary 456.2 may shrink with that
suffix. Other transverse directions away from the Gibbs neighborhood,
arbitrary amplitudes, and Wu's universal all-observable assertion
(3.54)–(3.55), hence the unrestricted exact-time Conjecture 3.14,
remain outside the conclusion.

The Bernoulli input (456.22) is literature-attested in the cited
Diaconis–Saloff-Coste source, with its two-state rate normalization
translated explicitly in (456.23). Wu retains credit for the model,
functionals, coefficient, original question and one-mode inequality.
The exact correlated matrix, all-ratio comparison, quantitative margin,
saturation cancellation and local–global argument here are repo-derived
from `wu-correlated-suffix-uniform-exponent-proof.txt` and the pinned
predecessors. This ordinary mathematical exposition was prepared by
Codex using the Theory writing and ingest conventions. It introduces
no claim of independent review, exhaustive literature priority,
Lean/kernel verification, frozen membership or official acceptance.

## 追加锚（本行以下为增补区）

## 457. Faithful correlated transverse obstructions at every nonquadratic exponent

This append complements §456, using §§453–455 of
[Continuation VII](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VII.md)
at immutable Theory revision
<code>8776ef3814c8e4e5b57ff87e72a6e88e82af4915</code>.
The uniform Loewner comparison in §456 gives, for each fixed finite
system, an exponent interval about $p=2$ valid for every faithful
correlated diagonal suffix, without a suffix spectral floor.
The interval may depend on the dimension, actual temperatures and cap.
Here every fixed $p\ne2$ admits a negative transverse coefficient in
sufficiently many modes at suitably chosen positive temperatures and finite inverse-temperature cap.

Jinsong Wu's *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54),
supplies the signed-spin model, original functionals, prescribed
coefficient and author-open question. Our obstruction concerns monotonicity
under the weighted root compression used in the transverse proof route.
The finite witness below has a strictly positive original global deficit,
so it supplies no counterexample to (3.54).

Use ordinary trace and natural logarithms. Fix $n=m+1$, positive finite
half-temperatures $L,M_1,\ldots,M_m$, arbitrary exchange signs
$\varepsilon_{ik}\in\{-1,1\}$, and exactly the physical common cap

$$
\begin{gathered}
t=e^L,\qquad v_j=e^{M_j},\qquad
\beta=2\max(L,M_1,\ldots,M_m),\\
1<p<\infty,\quad p'=\frac p{p-1},\quad h=|2/p-1|,\quad
r=1+h,\quad s=1-h,\quad c=\frac2{1-h^2},\\
\alpha=\alpha_p^*(\beta)
=\frac{pp'}{\beta}
 \frac{\sinh(\beta/(2p))\sinh(\beta/(2p'))}{\sinh(\beta/2)},\\
T=\operatorname{diag}(1,t),\qquad
q_z=\prod_{j=1}^m\frac{v_j^{2z_j}}{1+v_j^2},\qquad
D=\frac{T^2}{1+t^2}\otimes\operatorname{diag}(q_z).
\end{gathered}
\tag{457.1}
$$

Thus the actual biases are $2L,2M_j$ and the model parameters obey
$\mu_1^4=e^{2L}$, $\mu_{j+1}^4=e^{2M_j}$, all in $[1,e^\beta]$.
In the literal forward Jordan–Wigner frame set
$e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$,
$J_i=(\prod_{k<i:\,\varepsilon_{ki}=-1}Z_k)e_i$,
$Q_i=J_iJ_i^\ast$, $a_1=t^{-2}$ and $a_{j+1}=v_j^{-2}$.
The scalar rate ratios $a_i$ are distinct from the Gibbs law $q$.
Retain the original positive-root functionals, including the mass term:

$$
\begin{aligned}
\mathcal E_p(X)
 &=\sum_{i=1}^n\frac c{1+a_i}
 \left[\operatorname{Tr}X^2\{Q_i+a_i(I-Q_i)\}
 -a_i^{r/2}\operatorname{Tr}X^sJ_iX^rJ_i^\ast
 -a_i^{s/2}\operatorname{Tr}X^rJ_iX^sJ_i^\ast\right],\\
\mathcal U(X)
 &=\operatorname{Tr}X^2(\log X^2-\log D)-n_X\log n_X,
 \qquad n_X=\operatorname{Tr}X^2,\\
\Phi(X)&=\mathcal E_p(X)-\alpha\mathcal U(X),\qquad
\Delta_p(\rho)=\mathcal E_p(\sqrt\rho)
                  -\alpha D_{\rm rel}(\rho\Vert D)
 =\frac{\Phi(X)}{n_X}\quad
 \left(\rho=\frac{X^2}{n_X}\right).
\end{aligned}
\tag{457.2}
$$

Replacing $2/p-1$ by its absolute value exchanges the two mixed traces.
Every power and logarithm in (457.2) is the exact spectral function;
neither the finite functional nor its normalization is replaced by a
Taylor polynomial.
For the corresponding original positive observable, write

$$
C_\varepsilon|b\rangle
=(-1)^{\sum_{i<k:\,\varepsilon_{ik}=-1}b_ib_k}|b\rangle,
\qquad
x_\rho=C_\varepsilon D^{-1/(2p)}\rho^{1/p}
                    D^{-1/(2p)}C_\varepsilon>0.
$$

The diagonal Wick-frame conjugation commutes with $D$.
The physical change of variables in (455.15), with an optional positive
scalar normalization, identifies the sign of $\Delta_p(\rho)$ with
Wu's original deficit in (3.54). In particular a faithful density in
this section gives a positive invertible observable of the original
signed-spin model.

Allow arbitrary $d_z>0$, without a product assumption, and write

$$
\begin{gathered}
S_d=\sum_zd_z^2,\quad \pi_z=\frac{d_z^2}{S_d},\quad
B=\bigoplus_zd_zT,\quad
K(w)=\begin{pmatrix}0&w\\\overline w&0\end{pmatrix},\quad
H(w)=\bigoplus_zK(w_z),\\
R_w=\sum_z|w_z|^2,\qquad N=(1+t^2)S_d,\qquad N_w=N+2R_w.
\end{gathered}
\tag{457.3}
$$

The entries $w_z$ are independent complex variables.
The exact root-positivity condition is
$|w_z|^2<t d_z^2$ for every $z$.

**Lemma 457.1 (the actual correlated coefficient and its global entropy field).**
Put

$$
\begin{gathered}
k=\frac{\cosh(hL)-1}{\cosh L-1},\quad S=1-k,\quad P=cS,\quad
\Gamma=2L\coth(L/2),\\
W_{0j}=\frac2{1+v_j^{-2}},\quad
W_{1j}=\frac{2v_j^{-2}}{1+v_j^{-2}},\quad
F(x)=\frac{1-e^{-x}\{k\cosh(hx)+h\sinh(hx)\}}{S}.
\end{gathered}
\tag{457.4}
$$

On a suffix edge in direction $j$, with other bits $u$, let
$z_0=(u,j=0)$ and $z_1=(u,j=1)$, and define

$$
\begin{gathered}
\delta_j(u)=\frac{d_{z_0}}{d_{z_1}}
          =\sqrt{\frac{\pi_{z_0}}{\pi_{z_1}}},
\qquad x_j(u)=\log(v_j\delta_j(u)),\qquad
w_{u,j}=(w_{z_0},w_{z_1})^{\mathsf T},\\
A_j(u)=P
\begin{pmatrix}
W_{0j}F(x_j(u))&
-\varepsilon_{1,j+1}\sqrt{W_{0j}W_{1j}}\cosh(hx_j(u))\\
-\varepsilon_{1,j+1}\sqrt{W_{0j}W_{1j}}\cosh(hx_j(u))&
W_{1j}F(-x_j(u))
\end{pmatrix}.
\end{gathered}
\tag{457.5}
$$

At every fixed faithful base,

$$
\begin{aligned}
\Phi(B+H(w))-\Phi(B)
 &=\mathcal Q_\pi(w)+O(R_w^2),\\
\mathcal Q_\pi(w)
 &=(P-\alpha\Gamma)R_w
 +\sum_{j,u}w_{u,j}^\ast A_j(u)w_{u,j}
 -2\alpha\sum_z|w_z|^2\log\frac{\pi_z}{q_z}.
\end{aligned}
\tag{457.6}
$$

The real Hessian is twice this Hermitian coefficient, with identical
real and imaginary quadratic forms. In particular the last potential
in (457.6) is the global $\log(\pi_z/q_z)$, even when each edge through
a given vertex has its Gibbs conditional odds.

*Proof.* For $a\in\mathbb R$, the off-diagonal linear and diagonal
quadratic terms of $(dT+K(w))^a$ are respectively
$d^{a-1}\ell_aK(w)$ and
$d^{a-2}|w|^2\operatorname{diag}(U_a,V_a)$, where

$$
\begin{gathered}
\ell_a=\frac{t^a-1}{t-1},\qquad
U_a=\frac{t^a-1-a(t-1)}{(t-1)^2},\qquad
V_a=\frac{1-t^a+at^{a-1}(t-1)}{(t-1)^2},\\
\ell_r\ell_s=S,\qquad U_r+t^sV_r=k+h,\qquad
U_s+t^rV_s=k-h,\\
U_r+U_s+t^{-r}V_r+t^{-s}V_s=(1+t^{-2})k.
\end{gathered}
\tag{457.7}
$$

The formulas follow by expanding the two exact eigenvalues
$d-|w|^2/[d(t-1)]+O(|w|^4)$ and
$td+|w|^2/[d(t-1)]+O(|w|^4)$ and their spectral projections.
Substitution in the prefix jump gives coefficient $P$ on every block.

For a suffix edge take $X_0=d_{z_0}T+K(w_{z_0})$,
$X_1=d_{z_1}T+K(w_{z_1})$ and
$E_j=\operatorname{diag}(1,\varepsilon_{1,j+1})$.
Earlier suffix parity strings are scalar on this edge and cancel
between its jump and adjoint. Its exact energy is

$$
\frac c{1+v_j^{-2}}
\left[\operatorname{Tr}X_0^2+v_j^{-2}\operatorname{Tr}X_1^2
-v_j^{-r}\operatorname{Tr}X_0^sE_jX_1^rE_j
-v_j^{-s}\operatorname{Tr}X_0^rE_jX_1^sE_j\right].
\tag{457.8}
$$

Common scaling of $d_{z_0},d_{z_1}$ cancels from every quadratic
coefficient, since $r+s=2$. The identities (457.7) then give
(457.5), using the actual ratio $\delta_j(u)$ separately on each
edge. The mixed term is proportional to
$\operatorname{Re}(\overline w_{z_0}w_{z_1})$, with the displayed
sign; no complex quadrature or spectator factor has been discarded.

For $f(y)=y^2\log y^2$, the trace coefficient in block $z$ is

$$
\frac{f'(td_z)-f'(d_z)}{d_z(t-1)}
=4\log d_z+\frac{4tL}{t-1}+2.
$$

The reference-field coefficient is
$2\log q_z+2L-2\log(1+t^2)$, and the mass term subtracts
$2(\log N+1)$. Hence the entropy coefficient is exactly

$$
4\log d_z+\frac{4tL}{t-1}+2
-\{2\log q_z+2L-2\log(1+t^2)\}
-2(\log N+1)
=\Gamma+2\log\frac{\pi_z}{q_z}.
\tag{457.9}
$$

This proves (457.6). Analyticity at $B>0$ and conjugation by the prefix
$Z$, which preserves (457.2) and sends $H$ to $-H$, remove odd degrees
and give the stated quartic remainder. $\square$

**Theorem 457.2 (an analytic obstruction for every $p\ne2$).**
For every fixed real $p>1$, $p\ne2$, there are finite
$n\ge3$, strictly positive finite temperatures, the exact cap (457.1),
and a faithful nonproduct diagonal suffix for which the transverse
Hessian has at least two negative real directions, for every choice of
exchange signs. More quantitatively, at any fixed $n=m+1\ge3$ the
sufficient open sector

$$
|2/p-1|^2>\frac3{2n-1}
\tag{457.10}
$$

contains such examples. In particular, for three modes it suffices that
$p>5+\sqrt{15}$ or $1<p<5-\sqrt{15}$.

*Proof.* Fix $h>0$. Choose an integer $m\ge2$ with
$(2m+1)h^2>3$. Since $k\to h^2$ as $L\downarrow0$, one can fix a
strictly positive $L$ with $k>3/(2m+1)$. Give every suffix mode the
same half-temperature $M>L$, write $v=e^M$, and retain $\beta=2M$.
Choose the star-of-origin root weights

$$
d_{\mathbf0}=1,\qquad
d_z=v\quad(|z|=1),\qquad
d_z=1\quad(|z|\ge2),\qquad
S_d=mv^2+2^m-m.
\tag{457.11}
$$

They are faithful at every finite $M$. A square through the origin
and two weight-one vertices has opposite-corner products $1$ and
$v^2$, so the suffix is nonproduct.

Take only $w_{\mathbf0}$ nonzero. Every edge incident to $\mathbf0$
has $\delta=1/v$, $x=0$ and $F(0)=1$. Also

$$
\frac{\pi_{\mathbf0}}{q_{\mathbf0}}
=\frac{(1+v^2)^m}{mv^2+2^m-m}.
$$

Consequently, independently of all signs, its exact coefficient is

$$
\mathcal Q_\pi(w)=Q_{\mathbf0\mathbf0}(M)|w_{\mathbf0}|^2,
\qquad
Q_{\mathbf0\mathbf0}(M)
=P\left(1+\frac{2mv^2}{1+v^2}\right)
-\alpha_p^*(2M)
 \left[\Gamma+
 2\log\frac{(1+v^2)^m}{mv^2+2^m-m}\right].
\tag{457.12}
$$

The exact cap coefficient satisfies

$$
\alpha_p^*(2M)
=\frac c{2M}
 \frac{\cosh M-\cosh(hM)}{\sinh M}
\sim\frac c{2M},
\qquad
\log\frac{\pi_{\mathbf0}}{q_{\mathbf0}}
=2(m-1)M-\log m+o(1).
\tag{457.13}
$$

At fixed $p,L,m$, therefore,

$$
\lim_{M\to\infty}Q_{\mathbf0\mathbf0}(M)
=c\{(2m+1)S-2(m-1)\}
=c\{3-(2m+1)k\}<0.
\tag{457.14}
$$

The coefficient is strictly negative at all sufficiently large finite
$M$. Thus both $\operatorname{Re}w_{\mathbf0}$ and
$\operatorname{Im}w_{\mathbf0}$ have Hessian value
$2Q_{\mathbf0\mathbf0}(M)<0$. The strict inequality persists under
small perturbations of the physical temperatures, $p$ and positive
root weights, always recomputing the exact cap as in (457.1).
Continuity of the maximum suffices when several modes tie for the largest inverse temperature.
This gives an open analytic negative sector. For each fixed $p\ne2$,
any integer $n>(1+3/h^2)/2$ permits this construction. Solving (457.10)
at $n=3$ gives the displayed intervals. $\square$

**Proposition 457.3 (the cold sufficient boundary, including equality).**
Fix $m\ge2$ and $h^2=3/(2m+1)$. Use (457.11), but let
$L=M^{-1}$ and take $M>1$, so that the exact cap is still $\beta=2M$.
Then

$$
\lim_{M\to\infty}\frac{M Q_{\mathbf0\mathbf0}(M)}c=\log m-2.
\tag{457.15}
$$

For $2\le m\le7$, equivalently $3\le n\le8$, this coefficient is
negative at all sufficiently large finite $M$, so the equality
$|2/p-1|^2=3/(2n-1)$ also yields obstructions. For $m\ge8$ this
particular equality scaling is eventually positive.

*Proof.* Along this path,

$$
\begin{gathered}
k=h^2+O(M^{-2}),\qquad \Gamma=4+O(M^{-2}),\\
\alpha_p^*(2M)=\frac c{2M}
 \{1+O(e^{-(1-h)M})\},\qquad
1+\frac{2mv^2}{1+v^2}=2m+1+O(e^{-2M}),\\
\log\frac{\pi_{\mathbf0}}{q_{\mathbf0}}
=2(m-1)M-\log m+O(e^{-2M}).
\end{gathered}
$$

In (457.12) the constant
$c\{3-(2m+1)h^2\}$ vanishes. The surviving order $M^{-1}$ term is
$c(\log m-2)/M$, and all remaining terms are $o(M^{-1})$.
This proves (457.15). The elementary bounds $8/3<e<11/4$ imply
$7<e^2<8$. For completeness, the exponential series gives
$e>1+1+1/2+1/6=8/3$ and
$e<8/3+(1/24)/(1-1/5)=87/32<11/4$.
Thus $\log m-2$ has exactly the stated signs for integer $m\ge2$.
The positive case classifies this scaling only; it is no necessity
statement about other families on the equality boundary. $\square$

**Proposition 457.4 (an exact rational three-mode witness).**
Take

$$
\begin{gathered}
u=\frac65,\quad p=12,\quad p'=\frac{12}{11},\quad
h=\frac56,\quad r=\frac{11}6,\quad s=\frac16,\quad c=\frac{72}{11},\\
t=u^6,\quad v_1=v_2=v=u^{60},\quad
L=6\log u,\quad M_1=M_2=M=60\log u,\quad
\beta=120\log u,\\
(d_{00},d_{10},d_{01},d_{11})=(1,v,v,1),\\
\pi=\frac{(1,v^2,v^2,1)}{2(1+v^2)},\qquad
q=\frac{(1,v^2,v^2,v^4)}{(1+v^2)^2}.
\end{gathered}
\tag{457.16}
$$

The actual $\mu_i^4$ are $u^{12},u^{120},u^{120}$; the latter two
equal $e^\beta$. The data are strictly positive-temperature, faithful
and nonproduct. For every one of the eight three-mode sign patterns,
the coefficient of $|w_{00}|^2$ satisfies

$$
Q_{00}
=P\left(1+\frac{4v^2}{1+v^2}\right)
-\alpha\left[\Gamma+2\log\frac{1+v^2}{2}\right]
<-\frac{276}{275}<-1.
\tag{457.17}
$$

The same example works at the conjugate exponent $p=12/11$.
The real Hessian is less than $-2$ on each of the two coordinate
directions $\operatorname{Re}w_{00}$ and $\operatorname{Im}w_{00}$.

*Proof.* The two edges through $00$ have $x=0$. Their actual
conditional probabilities at $00$ agree with their Gibbs conditional
probabilities, so both conditional log-ratios there are zero.
Nevertheless $\pi_{00}/q_{00}=(1+v^2)/2>1$. This is a concrete
correlation potential missed by replacing the global log-ratio with
a sum of conditional log-ratios.

All quantities in the following display are rational:

$$
\begin{gathered}
k=\frac{u(u^5-1)^2}{(u^6-1)^2}
 =\frac{648954030}{962922961},\qquad
S=\frac{313968931}{962922961},\\
R_\beta=\frac{v+v^{-1}-u^{50}-u^{-50}}{v-v^{-1}},\qquad
C=\frac{t+1}{10(t-1)}=\frac{62281}{310310},\\
\alpha=\frac{cR_\beta}{120\log u},\qquad
\Gamma=12\log u\,\frac{t+1}{t-1}.
\end{gathered}
\tag{457.18}
$$

Here $C$ is only the displayed rational scalar, not the cap
half-temperature used in §456. Since $u^4>2$,

$$
\log\frac{1+v^2}{2}
>120\log u-\log2>116\log u.
$$

Using also $1+4v^2/(1+v^2)<5$ in (457.17) gives

$$
Q_{00}<c\left[5S-R_\beta\left(C+\frac{29}{15}\right)\right].
\tag{457.19}
$$

Integer cross multiplication verifies

$$
S<\frac{49}{150},\qquad R_\beta>\frac{67}{80},\qquad C>\frac15.
$$

It follows, entirely with rational arithmetic, that

$$
Q_{00}
<c\left[\frac{49}{30}
 -\frac{67}{80}\left(\frac15+\frac{29}{15}\right)\right]
=\frac{72}{11}\left(-\frac{23}{150}\right)
=-\frac{276}{275}.
\tag{457.20}
$$

No floating-point eigenvalue or transcendental numerical bound enters
this sign proof. The more precise rational upper bound (457.19) is
approximately $-1.041308719838038$; evaluation of the actual coefficient
gives $Q_{00}=-1.0594399584941745209563764236024467\ldots$.
The two mixed energy traces exchange under $p\leftrightarrow p'$,
and each sign-dependent edge off-diagonal term vanishes when only
$w_{00}$ is nonzero. This proves all the assertions. $\square$


**Theorem 457.5 (finite compression decrease with an operative positive global deficit).**
Use the physical data (457.16). For
$w_{00}=\eta e^{i\theta}$, all other $w_z=0$, set

$$
X_\eta=B+H(w),\qquad
N_\eta=N+2\eta^2,\qquad
\rho_\eta=\frac{X_\eta^2}{N_\eta},\qquad
N=2(1+t^2)(1+v^2).
\tag{457.21}
$$

At the finite admissible amplitude $\eta=1/2$, for every real $\theta$
and every exchange-sign pattern,

$$
-\frac14
<-0.245060168532852233
<\Phi(X_{1/2})-\Phi(B)
<-0.245060168532852232<0.
\tag{457.22}
$$

Let $G=T/\sqrt{1+t^2}$ and use the actual weighted root compression

$$
\begin{gathered}
V_\eta=\operatorname{Tr}_1[(G\otimes I)\sqrt{\rho_\eta}]
=\frac{\sqrt{1+t^2}}{\sqrt{N_\eta}}\operatorname{diag}(d_z),\\
G\otimes V_\eta=\frac B{\sqrt{N_\eta}},\qquad
m_\eta=\operatorname{Tr}V_\eta^2=\frac N{N_\eta},\qquad
\tau=\frac{V_\eta^2}{m_\eta}=\operatorname{diag}(\pi).
\end{gathered}
\tag{457.23}
$$

Writing $\Delta_p^{\rm suf}$ for the suffix functional with its
actual restricted jumps, Gibbs reference and the same $\alpha$,
one has simultaneously

$$
\Delta_p(\rho_{1/2})
-m_{1/2}\Delta_p^{\rm suf}(\tau)<0,\qquad
\Delta_p(\rho_{1/2})>1.
\tag{457.24}
$$

Thus finite compression monotonicity fails at an original-functional,
faithful physical witness whose global sign is strictly positive.

*Proof.* Root positivity is exact: the perturbed $00$ block has
determinant $t-\eta^2>0$ at $\eta=1/2$, and the other blocks are positive
diagonal. The weighted trace kills $H(w)$, proving (457.23).
In particular $\tau$ is the compressed root suffix. The actual suffix
marginal instead has probabilities
$[(1+t^2)d_z^2+2|w_z|^2]/N_\eta$.

The Gibbs prefix contributes zero to energy. On a diagonal suffix all
parity factors commute and cancel in the energy traces, and the prefix
trace factors out. Relative entropy is additive at this tensor base.
Degree-two homogeneity therefore gives the exact identities

$$
\begin{aligned}
\Phi(B)&=N\Delta_p^{\rm suf}(\tau),\\
N_\eta\{\Delta_p(\rho_\eta)
       -m_\eta\Delta_p^{\rm suf}(\tau)\}
 &=\Phi(X_\eta)-\Phi(B),\\
N_\eta\Delta_p(\rho_\eta)
 &=\Phi(B)+\{\Phi(X_\eta)-\Phi(B)\}.
\end{aligned}
\tag{457.25}
$$

They do not require a product suffix or any conjectural suffix
inequality.

The baseline suffix deficit can be evaluated directly from its
commuting diagonal powers:

$$
\begin{gathered}
\mathcal E_p^{\rm suf}(\sqrt\tau)=cT_{\rm suf},\qquad
T_{\rm suf}=\frac{v^4+1-u^{220}-u^{20}}{(1+v^2)^2},\\
D_{\rm rel}(\tau\Vert\operatorname{diag}q)
=\log\frac{1+v^2}{2}-\frac{2M}{1+v^2},\\
\Delta_p^{\rm suf}(\tau)
=cT_{\rm suf}
-\alpha\left[\log\frac{1+v^2}{2}-\frac{2M}{1+v^2}\right].
\end{gathered}
\tag{457.26}
$$

Indeed, the two edges through $00$ are Gibbs rows and contribute zero.
The other two edges have roots $(v,1)$, giving the displayed
$u^{220}$ and $u^{20}$ mixed powers after including their physical
rates and normalization.

There is an elementary rational certificate of a substantial positive
baseline. First $u^7<4$ implies $\log2>(7/2)\log u$.
Also $\log u>(u-1)/u=1/6$, by integrating $1/x$ on $(1,u)$, and
$v^2>12$ implies
$\log(1+v^{-2})<1/12<(1/2)\log u$.
Thus the relative entropy in (457.26) is strictly less than
$117\log u$. With (457.18),

$$
\Delta_p^{\rm suf}(\tau)
>c\left[T_{\rm suf}-\frac{39}{40}R_\beta\right].
\tag{457.27}
$$

The exact rational inequalities
$T_{\rm suf}>73/75$ and $R_\beta<21/25$ yield

$$
\Delta_p^{\rm suf}(\tau)
>\frac{72}{11}
 \left[\frac{73}{75}-\frac{39}{40}\frac{21}{25}\right]
=\frac{1389}{1375}>1.
\tag{457.28}
$$

This baseline bound is independent of the interval computation.
Numerically it is
$1.0602740912411864617344152716075732\ldots$.

For the finite decrease, evaluate (457.2) itself by the exact
two-by-two spectral formula in the replay below. If
$A=dT+K(w)$, its two eigenvalues are

$$
\lambda_\pm
=\frac{d(1+t)\pm\sqrt{d^2(t-1)^2+4|w|^2}}2,\qquad
f(A)=f(\lambda_-)I+
 \frac{f(\lambda_+)-f(\lambda_-)}
      {\lambda_+-\lambda_-}(A-\lambda_-I).
\tag{457.29}
$$

Use $f(y)=y^r,y^s$ for energy and
$\sum_\pm\lambda_\pm^2\log(\lambda_\pm^2)$ for the block entropy.
The reference trace and the mass term are those of (457.2).
Outward interval operations at 100 decimal digits give (457.22).

This computation can use real $w_{00}=\eta$ and all positive signs
without losing any of the stated quantifiers. In a power $f(A)$ its
diagonal depends only on $|w|$, while its off-diagonal is a scalar
multiple of $w$. The prefix mixed traces in (457.2) use only diagonal
entries of the two powers. On every suffix edge at least one of the
two blocks is diagonal, so its mixed trace in (457.8) also uses only
diagonal entries, independent of $E_j$ and of the phase of $w$.
The earlier suffix signs already cancel in (457.8). The squared-root
diagonal, entropy and reference trace have the same phase independence.
Consequently $\Phi(X_\eta)$ is exactly independent of all signs and
of $\theta$ on this one-support family. This proves that (457.22)
holds in particular for both real and imaginary coherences.

Finally $N>100$ by rational arithmetic. Combining (457.22), (457.25)
and (457.28), at the same finite witness,

$$
\Delta_p(\rho_{1/2})
>\frac{N(1389/1375)-1/4}{N+1/2}>1.
\tag{457.30}
$$

For the last inequality it suffices that
$N(14/1375)>3/4$, which already follows from $N>100$.
An outward interval evaluation also gives the sharper enclosure

$$
1.060274091228875506
<\Delta_p(\rho_{1/2})
<1.060274091228875507.
\tag{457.31}
$$

The negative difference in (457.25) proves the first assertion in
(457.24), and (457.30) proves the second. $\square$

**Replay 457.6 (self-contained rational sign and finite spectral intervals).**
The following Python 3 block uses <code>fractions.Fraction</code>
and the interval arithmetic in mpmath 1.3.0. It creates no files.
The first block verifies the integer cross-multiplication
certificates in (457.19)–(457.20) and (457.27)–(457.28).
The logarithmic implications of its rational premises were proved
above. The second block evaluates the exact physical trace expressions
using (457.29), with outward interval arithmetic, rather than
extrapolating a Taylor coefficient to $\eta=1/2$.
The suffix integer order is $00,10,01,11$, with each prefix pair
stored consecutively.

~~~python
from fractions import Fraction as F
import mpmath as mp

# Pure rational sign and baseline certificates.
u = F(6, 5)
t, v = u**6, u**60
c = F(72, 11)
k = u * (u**5 - 1)**2 / (u**6 - 1)**2
S = 1 - k
R = (v + 1/v - u**50 - u**-50) / (v - 1/v)
C = (t + 1) / (10 * (t - 1))
T = (v**4 + 1 - u**220 - u**20) / (1 + v*v)**2
N = 2 * (1 + t*t) * (1 + v*v)

assert k == F(648954030, 962922961)
assert S == F(313968931, 962922961)
assert C == F(62281, 310310)
assert u**4 > 2
assert S < F(49, 150) and R > F(67, 80) and C > F(1, 5)
q_upper = c * (5*S - R*(C + F(29, 15)))
assert q_upper < -1
assert c * (F(49, 30) - F(67, 80)*F(32, 15)) == F(-276, 275)

assert u**7 < 4 and (u - 1)/u == F(1, 6) and v*v > 12
assert T > F(73, 75) and R < F(21, 25)
gap_lower = c * (T - F(39, 40)*R)
assert gap_lower > F(51, 50)
simple_gap = c * (F(73, 75) - F(39, 40)*F(21, 25))
assert simple_gap == F(1389, 1375)
assert N > 100
assert (N*simple_gap - F(1, 4))/(N + F(1, 2)) > 1
print("rational certificates passed")

# Exact spectral formulas evaluated with outward intervals.
# Every input below is an integer or an enclosed exact rational.
iv = mp.iv
iv.dps = 100
u = iv.mpf(6)/5
t, v = u**6, u**60
c = iv.mpf(72)/11
r, s = iv.mpf(11)/6, iv.mpf(1)/6
M = 60*iv.log(u)
alpha = c * (v + 1/v - u**50 - u**-50) / (v - 1/v) / (2*M)
ds = [iv.mpf(1), v, v, iv.mpf(1)]
N = 2*(1 + t*t)*(1 + v*v)

# Row-major two-by-two matrices.
def tr(A):
    return A[0] + A[3]

def mul(A, B):
    return [A[0]*B[0] + A[1]*B[2],
            A[0]*B[1] + A[1]*B[3],
            A[2]*B[0] + A[3]*B[2],
            A[2]*B[1] + A[3]*B[3]]

def block(d, w):
    disc = iv.sqrt(d*d*(t - 1)**2 + 4*w*w)
    lo = (d*(1 + t) - disc)/2
    hi = (d*(1 + t) + disc)/2
    assert lo.a > 0

    def power(a):
        flo, fhi = lo**a, hi**a
        b = (fhi - flo)/disc
        return [flo + b*(d - lo), b*w,
                b*w, flo + b*(t*d - lo)]

    X = [d, w, w, t*d]
    ent = lo*lo*iv.log(lo*lo) + hi*hi*iv.log(hi*hi)
    return mul(X, X), power(r), power(s), ent

def phi(eta):
    blocks = [block(d, eta if z == 0 else iv.mpf(0))
              for z, d in enumerate(ds)]
    E, U, mass = iv.mpf(0), iv.mpf(0), iv.mpf(0)

    # Prefix jump J_1 and exact global Gibbs reference.
    for z, (X2, Xr, Xs, ent) in enumerate(blocks):
        E += c/(1 + t**-2) * (
            X2[0] + t**-2*X2[3]
            - u**-11*Xs[0]*Xr[3]
            - u**-1*Xr[0]*Xs[3])
        weight = (z & 1) + ((z >> 1) & 1)
        qz = v**(2*weight)/(1 + v*v)**2
        D0 = qz/(1 + t*t)
        D1 = t*t*D0
        U += ent - X2[0]*iv.log(D0) - X2[3]*iv.log(D1)
        mass += tr(X2)

    # All four physical suffix edges, including spectator traces.
    # On this one-support family the signs and phase cancel exactly.
    for j in (0, 1):
        for z in range(4):
            if (z >> j) & 1:
                continue
            X02, X0r, X0s, _ = blocks[z]
            X12, X1r, X1s, _ = blocks[z | (1 << j)]
            E += c/(1 + v**-2) * (
                tr(X02) + v**-2*tr(X12)
                - u**-110*tr(mul(X0s, X1r))
                - u**-10*tr(mul(X0r, X1s)))

    U -= mass*iv.log(mass)
    return E - alpha*U

base = phi(iv.mpf(0))
for denominator in (2, 4, 16):
    eta = iv.mpf(1)/denominator
    value = phi(eta)
    change = value - base
    global_gap = value/(N + 2*eta*eta)
    assert change.b < 0
    assert global_gap.a > 1
    if denominator == 2:
        assert change.a > iv.mpf("-0.245060168532852233")
        assert change.b < iv.mpf("-0.245060168532852232")
        assert change.a > -iv.mpf(1)/4
        assert global_gap.a > iv.mpf("1.060274091228875506")
        assert global_gap.b < iv.mpf("1.060274091228875507")
    print("eta = 1/" + str(denominator))
    print("Phi(X_eta) - Phi(B):", change)
    print("global Wu deficit:", global_gap)
~~~

At $\eta=1/4$ and $1/16$ the same replay encloses the compression
changes respectively in

$$
\begin{gathered}
(-0.065030729958912968,\,-0.065030729958912967),\\
(-0.004133872388717827,\,-0.004133872388717826),
\end{gathered}
$$

with global deficits above $1$ at both amplitudes. These are finite
original-functional checks. Separately, the shipped eight-by-eight
matrix certificate was replayed at 100 decimal digits for every
three-mode sign pattern, both real and imaginary coherences, and
$\eta=2^{-4},2^{-8},2^{-12}$; its difference quotients converge to
$Q_{00}$. Those convergence checks support the derived Hessian formula;
the rational argument (457.20) proves its negative sign.

**Scope and provenance of §457.**
The exact correlated coefficient, obstruction family, rational witness,
compression identity and finite certificate are derived from the
supplied <code>wu-correlated-obstruction-proof.txt</code> and
<code>wu-correlated-obstruction-replay.py</code>, using the pinned
Theory §§453–455. Proposition 457.3 incorporates the owner's
<code>wu-cold-threshold-boundary.txt</code> sharpening at equality.
The replay is included here so the finite assertion needs no additional
repository script. Wu retains credit for the model, functionals,
coefficient and original question; this appendix concerns a proof-route
obstruction and does not assert exhaustive literature priority.

For clarity, at any fixed faithful base the local global expansion is

$$
N_\eta\Delta_p(\rho_\eta)
=\Phi(B)+Q_{00}\eta^2+O(\eta^4).
\tag{457.32}
$$

If $\Phi(B)=0$, negative $Q_{00}$ would imply a negative global
deficit for sufficiently small nonzero $\eta$. A positive baseline
instead persists for sufficiently small $\eta$. A finite global
counterexample would require an admissible amplitude and control of
the full remainder strong enough to overcome that baseline.
For example, with $|\operatorname{Rem}(\eta)|\le C_4\eta^4$, the
inequality
$(-Q_{00})\eta^2>\Phi(B)+C_4\eta^4$ would suffice.
The present witness goes in the other direction: (457.30) proves
global positivity at exactly the finite amplitude where compression
monotonicity fails. Normalizing also changes the quadratic coefficient:
in $\Delta_p(\rho_\eta)$ it is
$(Q_{00}-2\Delta_p^{\rm suf}(\tau))/N$, rather than $Q_{00}/N$.

The product-suffix all-exponent theorem of §455 and its correlated
$p=2$ result remain intact. So does §456's uniform-over-suffix-laws
exponent interval for each fixed finite set of physical data: the
family (457.14) changes dimension or temperature as needed, while
(457.15) varies both temperatures and approaches a fixed-dimension
sufficient boundary. These sufficient sectors do not classify every
fixed $(n,p)$ outside them, and they do not assert negative curvature
at every nonproduct suffix. The universal all-observable inequality
(3.54), hence the unrestricted Conjecture 3.14, is not settled here.
The evidence reported is exact rational arithmetic and outward
interval replay together with the analytic derivations above; it
does not claim Lean/kernel verification, freezing or official
acceptance.

## 追加锚（本行以下为增补区）

## 458. Exact global decomposition on one-active-prefix occupation block algebras

This append is based on Theory revision
<code>4b076e62638806427e76296759b81d5bb6be1a1b</code>, including
§§456–457 above. It proves the original global inequality on the entire
one-active-prefix occupation block algebra, for arbitrary amplitudes and
complex blocks. It also places the negative compression differences of
§457 inside an exact nonnegative global decomposition.

The model, original question and coefficient belong to Jinsong Wu,
*Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Theorem 3.1 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.Thmtheorem1).
The proof mechanism has existing Theory predecessors: the two-block
Hölder comparison in
[the rank-two volume, §37.1 and (38.7)](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#371-warm-comparison-and-entropy-integral),
the physical conditional entropy identity of
[Continuation IV, Lemma 246.1](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md#246-the-physical-warm-classical-family-and-its-common-rotation),
and especially the spectator-block Hölder and entropy-chain argument of
[Continuation III, Theorem 145.1](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#145-the-sharp-fixed-difference-coefficient).
Equation (456.25) is the immediate conditional-entropy predecessor.
Here we retain every nonnegative remainder of that argument and use the
true marginal of the perturbed state. No external priority claim is made.

Use ordinary trace and natural logarithms. Fix $n=m+1$, $m\ge1$,
finite half-biases $L,M_j\ge0$, any finite cap
$\beta\ge2\max(L,M_1,\ldots,M_m)$, and arbitrary exchange signs.
Thus the saturated cap of §457 and larger caps are both included.
Retain the literal forward strings $J_i$, projections $Q_i$ and physical
rates of (457.1)–(457.2), and set

$$
\begin{gathered}
p\in(1,\infty),\quad p'=p/(p-1),\quad h=|2/p-1|,\quad
r=1+h,\quad s=1-h,\quad c=pp'/2=2/(1-h^2),\\
t=e^L,\quad v_j=e^{M_j},\quad
d_{2K}=\frac{\operatorname{diag}(1,e^{2K})}{1+e^{2K}},\quad
q_j(a)=\frac{v_j^{2a}}{1+v_j^2},\quad q_z=\prod_jq_j(z_j),\\
D=d_{2L}\otimes\operatorname{diag}(q_z),\qquad
\alpha=\alpha_p^*(\beta)
=\frac{pp'\sinh(\beta/(2p))\sinh(\beta/(2p'))}
       {\beta\sinh(\beta/2)},\qquad \alpha_p^*(0)=\tfrac12.
\end{gathered}
\tag{458.1}
$$

In particular $r,s>0$ and $r+s=2$. For a positive root $X$ use exactly

$$
\begin{aligned}
\mathcal E_p(X)&=\sum_i\frac c{1+a_i}
\left[\operatorname{Tr}X^2\{Q_i+a_i(I-Q_i)\}
-a_i^{r/2}\operatorname{Tr}X^sJ_iX^rJ_i^\ast
-a_i^{s/2}\operatorname{Tr}X^rJ_iX^sJ_i^\ast\right],\\
\mathcal U(X)&=\operatorname{Tr}X^2(\log X^2-\log D)-N_X\log N_X,
\qquad N_X=\operatorname{Tr}X^2,\\
\Phi(X)&=\mathcal E_p(X)-\alpha\mathcal U(X),\qquad
\Delta_p(X^2/N_X)=\Phi(X)/N_X.
\end{aligned}
\tag{458.2}
$$

Here $a_1=t^{-2}$, $a_{j+1}=v_j^{-2}$, and $x\log x=0$ at $x=0$.
Write $\mathcal E_K(A)$ for the single-mode energy in (458.2) at
half-bias $K$, jump $e=|0\rangle\langle1|$, and rate $e^{-2K}$, and put

$$
\mathcal U_K(A)=\operatorname{Tr}A^2(\log A^2-\log d_{2K})
-(\operatorname{Tr}A^2)\log\operatorname{Tr}A^2,
\qquad \alpha_K=\alpha_p^*(2K).
\tag{458.3}
$$

**Theorem 458.1 (global decomposition with the true suffix marginal).**
Let $X=\bigoplus_{z\in\{0,1\}^m}A_z\ne0$ with arbitrary complex
Hermitian $2\times2$ blocks $A_z\succeq0$. Equivalently,
$X\in M_2\otimes\operatorname{Diag}(\{0,1\}^m)$ in suffix-block order.
Define

$$
n_z=\operatorname{Tr}A_z^2,\quad b_z=\sqrt{n_z},\quad
N_X=\sum_zn_z,\quad \mu_z=n_z/N_X,\quad
\sigma_z=A_z^2/n_z\quad(n_z>0).
\tag{458.4}
$$

The actual marginal of $\rho=X^2/N_X$ is
$\operatorname{Tr}_1\rho=\operatorname{diag}(\mu)$.
For an edge $(j,u)$, with endpoints $z_0=(u,j=0)$ and $z_1=(u,j=1)$,
write $A_a=A_{z_a}$, $n_a=n_{z_a}$, $a=v_j^{-2}$, and
$V_j=\operatorname{diag}(1,\varepsilon_{1,j+1})$. Define its actual
energy, scalar comparison and Hölder excess by

$$
\begin{aligned}
\mathscr E_{j,u}&=\frac c{1+a}\left[n_0+an_1
-a^{r/2}\operatorname{Tr}A_0^sV_jA_1^rV_j^\ast
-a^{s/2}\operatorname{Tr}A_0^rV_jA_1^sV_j^\ast\right],\\
\mathscr C_{j,u}&=\frac c{1+a}\left[n_0+an_1
-a^{r/2}n_0^{s/2}n_1^{r/2}
-a^{s/2}n_0^{r/2}n_1^{s/2}\right],\\
\mathscr H_{j,u}&=\mathscr E_{j,u}-\mathscr C_{j,u},\\
\mathscr U_{j,u}&=\sum_{a=0}^1 n_a
 \log\frac{n_a}{(n_0+n_1)q_j(a)}.
\end{aligned}
\tag{458.5}
$$

A zero-mass row contributes zero. Let $H_\mu$ be Shannon entropy and
retain the dual total correlation

$$
\mathfrak B(\mu)=H_\mu(Z_1,\ldots,Z_m)
-\sum_jH_\mu(Z_j\mid Z_{-j})
=\sum_jH_\mu(Z_{-j})-(m-1)H_\mu(Z_1,\ldots,Z_m)\ge0.
\tag{458.6}
$$

Set $g_z=\mathcal E_L(A_z)-\alpha_L\mathcal U_L(A_z)$ and
$g_{j,u}=\mathscr C_{j,u}-\alpha_{M_j}\mathscr U_{j,u}$.
Then the following is an exact identity, with every summand nonnegative:

$$
\boxed{\begin{aligned}
\Phi(X)={}&\sum_zg_z+\sum_{j,u}g_{j,u}+\sum_{j,u}\mathscr H_{j,u}\\
&+(\alpha_L-\alpha)\sum_z\mathcal U_L(A_z)
+\sum_{j,u}(\alpha_{M_j}-\alpha)\mathscr U_{j,u}
+\alpha N_X\mathfrak B(\mu).
\end{aligned}}
\tag{458.7}
$$

Consequently, for all the data in (458.1), including all semidefinite
block endpoints,

$$
\begin{aligned}
\Delta_p(\rho)\ge{}&\alpha\mathfrak B(\mu)
+\frac1{N_X}\sum_{j,u}\mathscr H_{j,u}
+(\alpha_L-\alpha)\sum_z\mu_zD_{\rm rel}(\sigma_z\Vert d_{2L})\\
&+\sum_{j,u}(\alpha_{M_j}-\alpha)\mu(u)
 D_{\rm rel}(\mu_j(\cdot\mid u)\Vert q_j)\ge0.
\end{aligned}
\tag{458.8}
$$

Zero-mass conditional terms are understood as zero. The zero root has
$\Phi(0)=0$, without defining a normalized state.

*Proof.* Wu's proved one-qubit Theorem 3.1, after reversing the two
occupation labels, gives
$\mathcal E_K(A)\ge\alpha_K\mathcal U_K(A)$.
The positive-root change of variables is
$x=d_{2K}^{-1/(2p)}A^{2/p}d_{2K}^{-1/(2p)}$; a scalar normalization
cancels by degree-two homogeneity. The two mixed powers are exchanged
when $2/p-1$ changes sign. Continuity of positive powers and
$x^2\log x^2$ extends the assertion from $A>0$ to $A\succeq0$.
The reference remains faithful. No signed many-mode inequality is used.

For $K>0$ the exact coefficient is

$$
\alpha_K=\frac{pp'}{2K\{\coth(K/p)+\coth(K/p')\}}.
\tag{458.9}
$$

For each $b>0$, the derivative of $K\coth(bK)$ is positive, since
$\sinh(2bK)>2bK$. Thus $\alpha_K$ decreases with $K$, and
$\alpha_L,\alpha_{M_j}\ge\alpha_p^*(\beta)=\alpha$.
The continuous value at $K=0$ is $1/2$. This also proves the required
ordering when some or all actual biases or the cap vanish.

The prefix jump is $e\otimes I$, so its energy is
$\sum_z\mathcal E_L(A_z)$. On a suffix edge, all earlier suffix
occupation signs are scalars and cancel with their adjoints. The
remaining prefix string is exactly $V_j$. Functional calculus on the
blocks therefore gives the first line of (458.5), with the actual
rates and no spectator multiplicity omitted.

For any positive matrices $A,B$, any unitary $V$, and $r+s=2$ with
$r,s>0$, Hölder gives

$$
0\le\operatorname{Tr}A^sVB^rV^\ast
\le(\operatorname{Tr}A^2)^{s/2}(\operatorname{Tr}B^2)^{r/2}.
\tag{458.10}
$$

For completeness, diagonalize $A$ and $VBV^\ast$, with eigenvalues
$\lambda_i,\eta_k$. The squared overlaps $P_{ik}$ have every row and
column sum one. Scalar Hölder on the finite measure $P_{ik}$ bounds
$\sum_{ik}P_{ik}\lambda_i^s\eta_k^r$ by
$(\sum_{ik}P_{ik}\lambda_i^2)^{s/2}
 (\sum_{ik}P_{ik}\eta_k^2)^{r/2}$, proving (458.10).
For nonzero matrices, equality holds exactly when
$A/\sqrt{\operatorname{Tr}A^2}
=VBV^\ast/\sqrt{\operatorname{Tr}B^2}$:
the scalar equality condition identifies the normalized squared
eigenvalues on every nonzero overlap, hence their eigenspaces and
the normalized positive roots. This includes zero eigenvalues.

Applying (458.10) to both mixed terms proves $\mathscr H_{j,u}\ge0$.
Moreover $\mathscr C_{j,u}$ is exactly
$\mathcal E_{M_j}(\operatorname{diag}(b_{z_0},b_{z_1}))$, and its
one-qubit entropy is exactly $\mathscr U_{j,u}$. The same proved
one-qubit theorem gives $g_{j,u}\ge0$, as well as $g_z\ge0$.

Direct-sum relative entropy, including the global mass subtraction,
gives the exact identity

$$
\mathcal U(X)=\sum_z\mathcal U_L(A_z)
+N_XD_{\rm rel}(\mu\Vert q),\qquad
\mathcal U_L(A_z)=n_zD_{\rm rel}(\sigma_z\Vert d_{2L}).
\tag{458.11}
$$

Since $q$ is a product, summing the actual conditional rows yields

$$
\begin{aligned}
\frac1{N_X}\sum_{j,u}\mathscr U_{j,u}
&=-\sum_jH_\mu(Z_j\mid Z_{-j})-\sum_z\mu_z\log q_z\\
&=D_{\rm rel}(\mu\Vert q)+\mathfrak B(\mu).
\end{aligned}
\tag{458.12}
$$

The entropy chain rule and reduction of entropy under conditioning give
$H_\mu(Z)\ge\sum_jH_\mu(Z_j\mid Z_{-j})$, so
$\mathfrak B(\mu)\ge0$. This is an entropy identity for the true law
$\mu$; it does not replace a correlated vertexwise log-ratio field by
conditional log-ratios. Substitute (458.11)–(458.12) and
$\mathcal E_p(X)=\sum_z\mathcal E_L(A_z)+\sum_{j,u}\mathscr E_{j,u}$
into (458.2), then add and subtract the one-site coefficients. This
gives (458.7) exactly. Relative entropy nonnegativity, coefficient
ordering and the preceding inequalities prove every claimed sign.
Division by $N_X$ gives (458.8). All expressions extend continuously
to zero blocks and singular blocks; alternatively regularize each
$A_z$ by $A_z+\epsilon I$ and take $\epsilon\downarrow0$. $\square$

The physical Wick-frame unitary $C_\varepsilon$ in §457 commutes with
$D$ and preserves this block algebra. Thus, for a faithful density in
Theorem 458.1,
$x_\rho=C_\varepsilon D^{-1/(2p)}\rho^{1/p}
D^{-1/(2p)}C_\varepsilon$ is an original positive invertible observable,
and (455.15) identifies the deficit with Wu's (3.54). Singular roots
give its continuous positive-semidefinite extension. The statement
concerns this occupation block algebra, without a product law, a
spectral floor, or a restriction of $p$ to a neighborhood of $2$.

**Corollary 458.2 (strict global positivity throughout the physical star).**
For the roots of (457.3), allow every complex $w_z$ satisfying the
closed positivity conditions $|w_z|^2\le t d_z^2$. Then (458.7) holds
with the true suffix law

$$
\mu_z=\frac{(1+t^2)d_z^2+2|w_z|^2}{N_w},\qquad
N_w=(1+t^2)\sum_zd_z^2+2\sum_z|w_z|^2.
\tag{458.13}
$$

In particular take the star (457.11), $m\ge2$, $L,M>0$, $v=e^M$,
and only $w_{\mathbf0}=w$ nonzero. For every $p\in(1,\infty)$,
every cap $\beta\ge2\max(L,M)$, every sign pattern, every phase, and
$0\le|w|^2\le t$, the global deficit is strictly positive.
More explicitly, put $A=T+K(w)$, $T=\operatorname{diag}(1,t)$,
$B_0=1+t^2$ and $b=\sqrt{B_0+2|w|^2}$. Then

$$
\begin{aligned}
\mathscr H_{\rm star}=
\frac{mc}{1+v^{-2}}\big[&b^sB_0^{r/2}-\operatorname{Tr}A^sT^r
+b^rB_0^{s/2}-\operatorname{Tr}A^rT^s\big],\\
\Delta_p(\rho_w)&\ge\alpha\mathfrak B(\mu_w)
+\mathscr H_{\rm star}/N_w>0.
\end{aligned}
\tag{458.14}
$$

*Proof.* Squaring each root block gives (458.13). More generally,
if exactly one $w_z$ is nonzero and $m\ge1$, an incident suffix edge
joins a nondiagonal positive root to a positive diagonal root.
They cannot be proportional after the diagonal sign conjugation.
The equality criterion in (458.10) therefore makes that edge excess
strictly positive, including when the excited root is rank one.

For the star the neighbors of $\mathbf0$ have roots $vT$.
Their factors $v^r,v^s$ cancel the physical rates in (458.5), giving
exactly the first line of (458.14). All other edge excesses vanish,
as their blocks are proportional to $T$ and commute with $V_j$.
The displayed excess is positive for $w\ne0$. The diagonal entries
of every power of $A$ depend only on $|w|$, while its off-diagonal
entries are scalar multiples of $w$. Hence the prefix energy and
every incident mixed trace, as well as the entropy, are independent
of the phase and all signs on this one-support family.

At $w=0$, $\mu=\pi$ is the star law. Put $R=(Z_3,\ldots,Z_m)$,
empty for $m=2$. Conditional on $R=\mathbf0$, the two selected bits
have weights $(1,v^2,v^2,1)$, whose opposite-corner products differ
when $v>1$. This event has positive mass, so
$I_\pi(Z_1;Z_2\mid R)>0$. Applying the chain rule with $R$ first and
the selected bits last gives
$\mathfrak B(\pi)\ge I_\pi(Z_1;Z_2\mid R)>0$; the preceding chain
terms are nonnegative by conditioning. Since $\alpha>0$ for every
finite cap, (458.14) is strict also at zero amplitude. $\square$

**Proposition 458.3 (exact global versus root-compression difference).**
For the family $X_w=B+H(w)$ of (457.3), set
$S_d=\sum_zd_z^2$, $N=B_0S_d$, $\pi_z=d_z^2/S_d$ and
$\tau=\operatorname{diag}(\pi)$. The physical weighted root compression
with $G=T/\sqrt{B_0}$ is exactly

$$
\begin{gathered}
V=\operatorname{Tr}_1[(G\otimes I)\sqrt{\rho_w}]
=\frac{\sqrt{B_0}}{\sqrt{N_w}}\operatorname{diag}(d_z),\qquad
G\otimes V=B/\sqrt{N_w},\\
m_w=\operatorname{Tr}V^2=N/N_w,\qquad V^2/m_w=\tau,\\
\Phi(B)=N\Delta_p^{\rm suf}(\tau),\\
N_w\{\Delta_p(\rho_w)-m_w\Delta_p^{\rm suf}(\tau)\}
=\Phi(X_w)-\Phi(B).
\end{gathered}
\tag{458.15}
$$

The suffix functional uses its actual restricted signed strings and
the same cap coefficient. In general $\pi$ differs from the true
marginal $\mu$ in (458.13). In the star, for example, (458.14) gives

$$
\Phi(X_w)-\Phi(B)\ge
-\Phi(B)+\alpha N_w\mathfrak B(\mu_w)+\mathscr H_{\rm star}.
\tag{458.16}
$$

*Proof.* The prefix trace of $GK(w_z)$ is zero, which proves the
first two lines of (458.15). At $B/\sqrt N=G\otimes\sqrt\tau$ the
prefix energy is zero. The prefix spectator trace in each suffix
term is one; diagonal signs commute with $G$ and $\sqrt\tau$.
Product-reference entropy additivity gives
$\mathcal U(B)=ND_{\rm rel}(\tau\Vert\operatorname{diag}q)$.
These facts and degree-two homogeneity prove the last two lines.
Multiplying (458.14) by $N_w$ and subtracting $\Phi(B)$ gives
(458.16). $\square$

Thus the negative curvature (457.14), the strict finite decrease
(457.22), and failure of compression monotonicity (457.24) remain
valid. They concern the last difference in (458.15), whereas the
global deficit includes the actual baseline. At the rational physical
witness of §457, $p=12$, $t=(6/5)^6$, $v=(6/5)^{60}$, $m=2$ and
$|w|=1/2$, that difference is negative and the global deficit exceeds
$1$, as certified there. Corollary 458.2 proves positivity at every
other admissible amplitude of that same physical star as well.

**Proposition 458.4 (uniform cold limit along the exact star family).**
Fix $m\ge2$, $p\in(1,\infty)$ and $L>0$. In (457.11) let
$M\to\infty$ with $v=e^M$ and the exact cap $\beta=2M$ for $M>L$.
Keep the entire closed interval $\zeta=|w|^2\in[0,t]$.
With $A=T+K(w)$, $S_d=mv^2+2^m-m$, $N=B_0S_d$, one has

$$
\begin{aligned}
\Delta_p^{\rm suf}(\tau)
&=\frac{c\log m}{2M}+O(e^{-sM}),\\
\Phi(B)&\sim\frac{B_0mc\log m}{2M}e^{2M},\\
\Phi(X_w)-\Phi(B)&\longrightarrow F_{m,p,L}(w)\\
&:=\mathcal E_L(A)
+mc\left[\operatorname{Tr}A^2+B_0
-\operatorname{Tr}A^sT^r-\operatorname{Tr}A^rT^s\right]
-2c(m-1)|w|^2.
\end{aligned}
\tag{458.17}
$$

The last convergence is uniform over amplitudes, phases and exchange
signs, including the rank-one endpoint. In particular,

$$
\sup_{|w|^2\le t}
\frac{|\Phi(X_w)-\Phi(B)|}{\Phi(B)}
=O(Me^{-2M})\longrightarrow0.
\tag{458.18}
$$

*Proof.* Count the actual suffix edges. The $m$ origin-to-weight-one
edges are Gibbs and have zero energy. The $m(m-1)$ weight-one to
weight-two edges have reversed roots $(v,1)$, and the remaining
$m(2^{m-1}-m)$ edges have equal roots $(1,1)$. Thus exactly

$$
\begin{aligned}
\mathcal E_p^{\rm suf}(\sqrt\tau)
=\frac c{(1+v^{-2})S_d}\big\{&m(m-1)
 [v^2+v^{-2}-v^{2h}-v^{-2h}]\\
&+m(2^{m-1}-m)[1+v^{-2}-v^{-r}-v^{-s}]\big\},\\
D_{\rm rel}(\pi\Vert q)
=m\log(1+v^2)-\log S_d
&-\frac{2Mm(2^{m-1}-1)}{S_d}.
\end{aligned}
\tag{458.19}
$$

The second line uses the actual expected Hamming weight, rather than
a product surrogate for $\pi$. Consequently the energy is
$c(m-1)+O(e^{-2sM}+e^{-2M})$, the entropy is
$2(m-1)M-\log m+O(Me^{-2M})$, and
$\alpha_p^*(2M)=c[1+O(e^{-sM})]/(2M)$.
Their difference proves the first two lines of (458.17).

Only the prefix block at the origin and its $m$ incident suffix
edges change when $w$ is introduced. Since $\mathcal E_L(T)=0$,
the exact energy difference is

$$
\mathcal E_p(X_w)-\mathcal E_p(B)
=\mathcal E_L(A)+\frac{mc}{1+v^{-2}}
 [\operatorname{Tr}A^2+B_0
-\operatorname{Tr}A^sT^r-\operatorname{Tr}A^rT^s].
\tag{458.20}
$$

For $\Psi(A)=\operatorname{Tr}A^2\log A^2$, exact subtraction of
the global entropy gives

$$
\begin{aligned}
\mathcal U(X_w)-\mathcal U(B)
={}&\Psi(A)-\Psi(T)-\operatorname{Tr}(A^2-T^2)\log d_{2L}
-2\zeta\log q_{\mathbf0}\\
&-[(N+2\zeta)\log(N+2\zeta)-N\log N],\qquad
q_{\mathbf0}=(1+v^2)^{-m}.
\end{aligned}
\tag{458.21}
$$

Here $\operatorname{Tr}(A^2-T^2)\log d_{2L}
=\zeta\operatorname{Tr}\log d_{2L}$, and uniformly for $0\le\zeta\le t$,

$$
(N+2\zeta)\log(N+2\zeta)-N\log N
=2\zeta(\log N+1)+O(N^{-1}).
\tag{458.22}
$$

The matrix $A$ ranges over a compact positive-semidefinite set.
Positive powers and $x^2\log x^2$ remain continuous at its zero
eigenvalue. Therefore all the fixed-$L$ terms in (458.20)–(458.21)
are uniformly bounded, including at $\zeta=t$. Since
$\log N=2M+\log(B_0m)+O(e^{-2M})$, (458.21) is
$4(m-1)M\zeta+O(1)$ uniformly. Multiplication by the exact $\alpha$
shows that its contribution tends uniformly to $2c(m-1)\zeta$.
Together with (458.20), this proves the last line of (458.17).
Uniform boundedness of the difference and the positive baseline
asymptotic prove (458.18). Phase and sign independence were established
in Corollary 458.2. $\square$

As a check on its relation to §457, the coefficient of $|w|^2$ in
$F_{m,p,L}$ at $w=0$ is
$c\{3-(2m+1)k_L(h)\}$, exactly (457.14). The limit retains that
possibly negative compression coefficient. Equation (458.18) excludes
compensation of the growing baseline by any amplitude path, even one
approaching positivity at an arbitrary rate, in this fixed-$m,p,L$
cold family. It makes no uniform assertion as $m,p,L$ themselves vary.
The pointwise global theorem (458.7) already covers such varying finite
data without a cold approximation.

**Proposition 458.5 (conditional reduction for more active prefix modes).**
For $k\ge1$ replace the active space by $(\mathbb C^2)^{\otimes k}$,
put $X=\bigoplus_zA_z\succeq0$ with $2^k\times2^k$ blocks, and let
$D_A$ be its physical product Gibbs reference. Write
$\mathcal E_A$ for the true restricted signed prefix energy, with

$$
J_i^A=\left(\prod_{\ell<i:\,\varepsilon_{\ell i}=-1}Z_\ell\right)e_i,
\quad 1\le i\le k,\qquad
W_j=\prod_{i\le k:\,\varepsilon_{i,k+j}=-1}Z_i.
\tag{458.23}
$$

Define $\mathcal U_A$ against $D_A$ with its block mass subtraction.
Use (458.4)–(458.6) for the suffix masses and replace $V_j$ in the
edge energy by $W_j$. Then, without any assumption on the prefix
inequality, one has the exact identity

$$
\begin{aligned}
\Phi(X)={}&\sum_z[\mathcal E_A(A_z)-\alpha\mathcal U_A(A_z)]
+\sum_{j,u}[\mathscr C_{j,u}-\alpha_{M_j}\mathscr U_{j,u}]\\
&+\sum_{j,u}\mathscr H_{j,u}
+\sum_{j,u}(\alpha_{M_j}-\alpha)\mathscr U_{j,u}
+\alpha N_X\mathfrak B(\mu).
\end{aligned}
\tag{458.24}
$$

All terms except the first sum are nonnegative. Hence the $k$-mode
inequality $\mathcal E_A(A)\ge\alpha\mathcal U_A(A)$ for this actual
restricted signed generator would imply the global inequality on
the corresponding occupation block algebra.

*Proof.* Prefix strings contain no suffix occupations, so their energy
is exactly $\sum_z\mathcal E_A(A_z)$. Earlier suffix string factors
cancel on each edge, leaving exactly $W_j$. The dimension-independent
Hölder inequality (458.10), the scalar one-qubit inequality, and the
direct-sum entropy calculation (458.11)–(458.12) give (458.24).
No tensorization of the noncommuting prefix generator is assumed.
For $k=1$ its first sum is nonnegative by Wu's proved theorem;
for larger $k$ the required prefix inequality remains an explicit
hypothesis unless independently established. $\square$

The original external scope is important. Wu's Remark 3.15 asks for
(3.54) on every positive invertible observable of every finite signed
system, at every exponent, with $1\le\mu_i^4\le e^\beta$ and every
sign choice. It states that this universal assertion would imply
Conjecture 3.14, the exact hypercontractive-time criterion
$e^{-2t}\le B_p(\beta)/B_r(\beta)$ for $1<p\le r<\infty$, where
$B_a(\beta)=\sinh(\beta/(2a'))/\sinh(\beta/(2a))$ and
$B_a(0)=a-1$. The original paper already proves the range
$p\le2\le r$ and the tracial case. Its explicit caution that a
one-qubit proof is insufficient for arbitrary signs is respected:
Theorem 458.1 uses the additional occupation block structure, and
Proposition 458.5 does not presume the missing $k$-mode input.
The unrestricted same-side nontracial conjecture and all-observable
inequality remain unsettled by this append.

This section transcribes and checks the completed
<code>../wu/runner/bf2b61290ffe1778827d351f/attempt-1/proof.txt</code>,
against the pinned predecessors and the saved original Wu v1 excerpts.
Those captures identify only v1 in the submission history as checked
on 8 December 2026 UTC; no exhaustive literature search is asserted.
The decomposition, strict star application and exact-family cold
calculation are ordinary mathematical proofs derived from those inputs.
Finite spectral replay in this publication attempt supplements the
proofs; it is not a proof of their universal quantifiers. Codex prepared
the append using the Theory volume template conventions. There is no
claim of independent review, Lean/kernel verification, freezing or
official acceptance.

## 追加锚（本行以下为增补区）

## 459. Exact optimized Gibbs-preserving unitary obstruction and a complex two-active-prefix occupation sector

This append is based on Theory revision
<code>07e2d05c0af925630170bef88a56b0ec126a1d9a</code>, including §458.5
above. It strengthens the two-real-gauge obstruction of
[the rank-two and unequal-temperature volume, Proposition 35.6](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md)
to an attained optimization over every Gibbs-preserving unitary on the
two-mode space. A faithful, intrinsically complex, four-simple-root
witness has strictly positive original Wu deficit. An explicit complex
neighborhood of that witness supplies the missing prefix sign on a
specified sector, and hence an unconditional occupation extension of
that sector by (458.24). The general two-active-prefix inequality in
Proposition 458.5 remains conditional outside independently proved sectors.

The physical model, rates, original inequality and proposed coefficient
are Jinsong Wu's, *Sharp Logarithmic Sobolev Inequalities for
q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1).
The diagonal all-real-exponent theorem of
[Continuation III, Lemma 143.1](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md),
the fixed occupation-difference results of its Theorems 144.1–145.1
(including the two-mode total-parity-commuting sector), its block-product
result III 85.1, the all-real repeated-middle and four-root thickening
results, the marginal and parity-rotation sectors, and the compression
results VII–VIII are retained as predecessors. Neither diagonal
tensorization nor a one-qubit theorem proves the full noncommutative
positive-exchange-sign model at arbitrary real exponent. Wu's proved
quadratic and tracial results are also retained, rather than counted as
new two-mode results here.

Use ordinary trace, natural logarithms, occupation order $00,01,10,11$,
$e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$ and matrix units
$E_{ab}$ indexed from $0$. For finite actual biases $\beta_j\ge0$, set

$$
\begin{gathered}
p\in(1,\infty),\quad p'=p/(p-1),\quad t_j=e^{\beta_j/p},\quad
d_j=\frac{\operatorname{diag}(1,e^{\beta_j})}{1+e^{\beta_j}},\quad
D=d_1\otimes d_2,\quad \gamma_j=\frac{pp'}{2(1+t_j^p)},\\
J_1=e\otimes I=E_{02}+E_{13},\qquad
J_2^-=Z\otimes e=E_{01}-E_{23},\qquad
J_2^+=I\otimes e=E_{01}+E_{23},\\
K_J(x)=\tfrac12\{J^\ast J,x\}-J^\ast xJ,\qquad
L_\pm=\sum_{j=1}^2\left[
\frac2{1+e^{\beta_j}}K_{J_j^\pm}
+\frac{2e^{\beta_j}}{1+e^{\beta_j}}K_{(J_j^\pm)^\ast}\right],
\qquad J_1^\pm=J_1.
\end{gathered}
\tag{459.1}
$$

These are the literal forward-string coordinates of III 80.2. A change
to Wu's recursive frame conjugates the input, reference and jumps
together; it does not change the generator while keeping its input fixed.
In two modes the corresponding frame change can use
$W=\operatorname{diag}(1,1,1,-1)$.

For the embedded $p$-root $M=D^{1/(2p)}xD^{1/(2p)}\succeq0$, put
$T_M=\operatorname{Tr}M^p$ and $N_j=(J_j^\pm)^\ast J_j^\pm$.
The $N_j$ are independent of the sign. The original homogeneous
functionals are

$$
\begin{aligned}
E_{\pm,j}(M)=\gamma_j\big[&\operatorname{Tr}M^p\{t_j^p(I-N_j)+N_j\}
-t_j^{p-1}\operatorname{Tr}M^{p-1}J_j^\pm M(J_j^\pm)^\ast\\
&-t_j\operatorname{Tr}M J_j^\pm M^{p-1}(J_j^\pm)^\ast\big],\\
E_\pm(M)&=E_{\pm,1}(M)+E_{\pm,2}(M),\\
H_D(M)&=\operatorname{Tr}M^p\log M^p-T_M\log T_M
-\operatorname{Tr}M^p\log D,\\
\Phi_\pm^B(M)&=E_\pm(M)-\alpha_p^*(B)H_D(M),\\
\alpha_p^*(B)&=\frac{pp'\sinh(B/(2p))\sinh(B/(2p'))}
{B\sinh(B/2)},\quad \alpha_p^*(0)=\tfrac12,
\qquad B\ge\max_j\beta_j.
\end{aligned}
\tag{459.2}
$$

The cap $B$ is finite throughout. For $T_M>0$ and $\rho=M^p/T_M$,
$H_D(M)=T_MD_{\rm rel}(\rho\Vert D)$ and
$\Phi_\pm^B(M)=T_M\Delta_{\pm,p}^B(\rho)$, where $\Delta$ is the
original normalized deficit. Thus the joint entropy, true Gibbs field
and mass subtraction are all retained. The factor $\gamma_j$ includes
Wu's $pp'/4$ and both physical rate factors in (459.1). Zero eigenvalues
use continuous positive powers and $0\log0=0$. The inverse sandwich
$x=D^{-1/(2p)}MD^{-1/(2p)}$ gives the original observable in this frame;
apply the simultaneous physical frame change when required.

**Proposition 459.1 (attained all-Gibbs-unitary comparison at every real exponent).**
Assume that $D$ has four distinct eigenvalues. For the nonnegative
finite biases above, this means $\beta_1,\beta_2>0$ and
$\beta_1\ne\beta_2$. Write $A=M^{p-1}$ and define

$$
\begin{aligned}
z_1(M)&=\gamma_1\big[t_1^{p-1}A_{10}M_{23}+t_1M_{10}A_{23}\big],\\
z_2(M)&=\gamma_2\big[t_2^{p-1}A_{20}M_{13}+t_2M_{20}A_{13}\big].
\end{aligned}
\tag{459.3}
$$

For every real $p>1$ and every $M\succeq0$,

$$
\boxed{\inf_{U:\,UD=DU}
\{\Phi_+^B(UMU^\ast)-\Phi_-^B(M)\}
=g_p(M):=2\{\operatorname{Re}(z_1-z_2)-|z_1+z_2|\}.}
\tag{459.4}
$$

The infimum is attained. In particular a Gibbs-preserving unitary
satisfying $\Phi_-^B(M)\ge\Phi_+^B(UMU^\ast)$ exists exactly when
$g_p(M)\le0$.

*Proof.* Simplicity of $D$ makes every such unitary diagonal:
$U=\operatorname{diag}(e^{i\phi_0},\ldots,e^{i\phi_3})$. For Hermitian
$A,B$ the matrix-unit identity is
$\operatorname{Tr}AE_{ab}BE_{dc}=A_{ca}B_{bd}$. The two cross terms
of each two-transition jump are conjugates. Their products are
$A_{10}B_{23}$ for the first jump and $A_{20}B_{13}$ for the second.
Under simultaneous conjugation of $A,B$ both products acquire the same
phase $\lambda=e^{i(\phi_1+\phi_2-\phi_0-\phi_3)}$. The negative
exchange sign reverses just the second jump's cross term. The affine
terms and the self terms of each transition are invariant. Consequently
there is a common real gauge-invariant $C(M)$ such that

$$
E_-(M)=C(M)-2\operatorname{Re}(z_1-z_2),\qquad
E_+(UMU^\ast)=C(M)-2\operatorname{Re}\{\lambda(z_1+z_2)\}.
\tag{459.5}
$$

The entropy, Gibbs field and mass are invariant because $UD=DU$.
Every unit-circle $\lambda$ is realized, so maximizing its real pairing
with $z_1+z_2$ proves (459.4). If $z_1+z_2\ne0$ an optimizer is
$U=\operatorname{diag}((z_1+z_2)/|z_1+z_2|,1,1,1)$; if the sum is
zero every phase optimizes. No integrality of $p$ was used. $\square$

This also locates the signed parity split. If
$[M,Z\otimes Z]=0$, all four cross-parity entries occurring in (459.3)
vanish, and $z_1=z_2=0$. General full inputs have cross-parity terms
with no common favorable sign. Discarding those terms does not follow
from the established parity-commuting theorem. The simplicity assumption
on $D$ is essential to the stated optimization domain: no formula for
the enlarged commutant at a degenerate Gibbs spectrum is asserted here.

**Proposition 459.2 (a physical complex witness with positive original deficit).**
Fix

$$
\begin{gathered}
p=3,\quad t_1=2,\quad t_2=4,\quad
\beta_1=3\log2,\quad \beta_2=B_0=6\log2,\\
D=\frac{\operatorname{diag}(1,64,8,512)}{585},\qquad
\alpha_0=\alpha_3^*(B_0)=\frac{15}{56\log2},\\
L_-=\tfrac29K_{e\otimes I}+\tfrac{16}9K_{e^\ast\otimes I}
+\tfrac2{65}K_{Z\otimes e}+\tfrac{128}{65}K_{Z\otimes e^\ast},
\qquad \gamma_1=\tfrac14,\quad\gamma_2=\tfrac9{260},\\
M_0=\frac1{12}
\begin{pmatrix}
6&-1&-1&i\\
-1&7&-3&2\\
-1&-3&7&-2\\
-i&2&-2&8
\end{pmatrix}.
\end{gathered}
\tag{459.6}
$$

The matrix $M_0$ is positive definite with four distinct eigenvalues
and cannot be made real by any Gibbs-preserving unitary. Neither local
tensor factor has a nonscalar Hermitian commutant. Its mass, optimized
gap, and original deficit satisfy

$$
\begin{gathered}
T_0=\operatorname{Tr}M_0^3=\frac{1163}{864},\qquad
g_3(M_0)=\frac{7028-\sqrt{8927785}}{112320}>\frac1{28},\\
\inf_{U:\,UD=DU}
\{\Delta_{+,3}^B(U\rho_0U^\ast)-\Delta_{-,3}^B(\rho_0)\}
=\frac{7028-\sqrt{8927785}}{151190}>0,
\qquad \rho_0=M_0^3/T_0,\\
\Phi_-^B(M_0)>\frac{74677}{4193280}>0
\qquad\text{for every finite }B\ge B_0.
\end{gathered}
\tag{459.7}
$$

*Proof.* Hermitian diagonal dominance gives
$I/12\preceq M_0\preceq13I/12$. Its characteristic polynomial is

$$
\frac{2592u^4-6048u^3+4914u^2-1653u+193}{2592}.
\tag{459.8}
$$

Exact Sturm counts are one in each of
$(1/4,3/10)$, $(9/20,1/2)$, $(11/20,13/20)$ and $(1,11/10)$.
These four disjoint intervals certify simplicity. Also
$\operatorname{Im}((M_0)_{01}(M_0)_{13}(M_0)_{30})=1/864$.
The loop product is invariant under diagonal rephasing, whereas a real
matrix has a real loop product. For an explicit local-commutant check,
write a traceless Hermitian local matrix $H$ in the Pauli basis
$\sigma_x,\sigma_y,Z$. The real parts of entries $01,02,03$ of
$[M_0,H\otimes I]$ and $[M_0,I\otimes H]$ have coefficient matrices

$$
\begin{pmatrix}1/4&-1/12&0\\-1/12&0&1/6\\1/12&0&0\end{pmatrix},
\qquad
\begin{pmatrix}-1/12&0&1/6\\1/4&-1/12&0\\-1/4&0&0\end{pmatrix}
\tag{459.9}
$$

for the first and second sites, respectively. Their determinants are
$-1/864$ and $-1/288$. Thus both commutator maps are injective on
traceless Hermitian local matrices. In particular the witness cannot
be reduced by a local basis change to a one-active occupation algebra.

Exact multiplication in (459.3) gives

$$
z_1=\frac{19}{864}+\frac{i}{384},\qquad
z_2=-\frac{29}{3120}+\frac{17i}{12480},\qquad
z_1+z_2=\frac{713}{56160}+\frac{33i}{8320}.
\tag{459.10}
$$

Substitution into (459.4) proves the radical in (459.7). Its strict
bound follows from $8927785<3000^2$ and
$(7028-3000)/112320=1007/28080>1/28$. Division by $T_0$ gives the
normalized formula. The optimizing phase is genuinely nonreal, so the
optimization includes more than the two real gauges of Proposition 35.6.

To prove positivity of the original deficit, direct multiplication gives

$$
\begin{gathered}
\operatorname{diag}M_0^3=(134,329,329,371)/864,\qquad
E_{-,1}(M_0)=67/128,\quad E_{-,2}(M_0)=10937/12480,\\
E_-(M_0)=34939/24960,\qquad
\operatorname{Tr}M_0^3N_1=\operatorname{Tr}M_0^3N_2=175/216.
\end{gathered}
\tag{459.11}
$$

For any nonzero $M\succeq0$, $\rho=M^3/T_M$ has
$\operatorname{Tr}\rho\log\rho\le0$. Therefore
$H_D(M)\le-\operatorname{Tr}M^3\log D$; the mass subtraction is
included in this step. The integer inequality $585^4<2^{37}$ gives
$\log585<(37/4)\log2$. With the positive diagonal matrix
$F=(37/4)I-3N_1-6N_2$, $\operatorname{Tr}F=19$, it follows that

$$
\Phi_-^{B_0}(M)>R(M):=E_-(M)-\frac{15}{56}\operatorname{Tr}M^3F,
\qquad R(M_0)=\frac{74677}{4193280}.
\tag{459.12}
$$

This proves the required strictly positive original deficit, using
the joint entropy rather than a marginal entropy substitute.
By (458.9), $\alpha_3^*(B)\le\alpha_0$ for $B\ge B_0$;
$H_D\ge0$ then gives $\Phi_-^B\ge\Phi_-^{B_0}$. The comparison
gap is independent of the common cap coefficient. This proves all
of (459.7). $\square$

In particular the proposed sufficient transfer
“for every input there is a Gibbs-preserving $U$ with
$\Phi_-^B(M)\ge\Phi_+^B(UMU^\ast)$” is strictly false, even when
$U$ is chosen separately for each input. It also fails for every convex
mixture of the corresponding unitarily transported commuting generators:
their energies are linear in the generator and their entropy terms
coincide. This statement concerns generator mixtures, and asserts no
comparison for mixtures of states or for general nonunitary channels.
The positive sign in (459.12) distinguishes this obstruction from a
counterexample to Wu's inequality.

**Theorem 459.3 (a uniform full-dimensional complex prefix sector).**
For every Hermitian $M$ in the closed ball

$$
\mathcal B=\{M=M^\ast:\ \|M-M_0\|_F\le10^{-4}\},
\tag{459.13}
$$

the matrix is positive definite, has four simple eigenvalues, and is
intrinsically complex under Gibbs-preserving gauges. At $p=3$, the
fixed physical biases in (459.6), and every finite $B\ge B_0$,

$$
\begin{gathered}
\Phi_-^B(M)>\frac1{200},\qquad
g_3(M)>\frac1{35},\\
\Delta_{-,3}^B(M^3/T_M)>\frac1{2700},\qquad
\inf_{U:\,UD=DU}
\{\Delta_{+,3}^B(UM^3U^\ast/T_M)-\Delta_{-,3}^B(M^3/T_M)\}
>\frac2{945}.
\end{gathered}
\tag{459.14}
$$

Thus the sector contains an open set in the real $16$-dimensional space
of complex Hermitian matrices, including full cross-parity coherence.

*Proof.* Put $R_*=3/2$. For positive $M,N$ of operator norm at most
$R_*$ and $\eta=\|M-N\|_{\rm op}$, telescoping products gives

$$
\|M^2-N^2\|_{\rm op}\le2R_*\eta,\qquad
\|M^3-N^3\|_{\rm op}\le3R_*^2\eta,
\qquad
|(M^2)_{ab}M_{cd}-(N^2)_{ab}N_{cd}|\le3R_*^2\eta.
\tag{459.15}
$$

For a rank-two norm-one jump $J$, split the difference of
$\operatorname{Tr}M^2JMJ^\ast$ into the change in the squared factor
and the change in the linear factor. The trace bounds are
$4R_*^2\eta$ and $2R_*^2\eta$, respectively. The exchanged-power
trace has the same bound. Each affine projection trace changes by at
most $6R_*^2\eta$. Retaining the physical coefficients in (459.6)
and (459.3) therefore gives

$$
\begin{aligned}
|E_-(M)-E_-(N)|&\le\frac{2349}{26}\eta,\\
\frac{15}{56}|\operatorname{Tr}(M^3-N^3)F|
&\le\frac{7695}{224}\eta,\\
|g_3(M)-g_3(N)|&\le4(|z_1(M)-z_1(N)|+|z_2(M)-z_2(N)|)
\le\frac{1539}{26}\eta.
\end{aligned}
\tag{459.16}
$$

For example the first constant is
$\frac{27}{2}[\frac14(8+1+4+2)+\frac9{260}(64+1+16+4)]$;
the second is $\frac{15}{56}\frac{27}{4}\,19$; the last is
$4\frac{27}{4}[\frac14(4+2)+\frac9{260}(16+4)]$.
These are uniform product and trace bounds, rather than sampled estimates.

For $M\in\mathcal B$, diagonal dominance of $M_0$ and
$\|\cdot\|_{\rm op}\le\|\cdot\|_F$ give $M>0$ and
$\|M\|_{\rm op}<3/2$. Equations (459.12) and (459.16) imply

$$
\begin{aligned}
\Phi_-^{B_0}(M)&>
\frac{74677}{4193280}-\frac{363123}{2912}\frac1{10000}
=\frac{399773}{74880000}>\frac1{200},\\
g_3(M)&>\frac1{28}-\frac{1539}{260000}>\frac1{35}.
\end{aligned}
\tag{459.17}
$$

Weyl's inequality and the separated intervals following (459.8) keep
the roots simple throughout this ball. Telescoping the loop product
changes it by at most $3R_*^2/10000=27/40000<1/864$, so its imaginary
part stays nonzero. Cap monotonicity extends the deficit bound to all
finite $B\ge B_0$. Finally $T_M\le4R_*^3=27/2$ gives the normalized
bounds in (459.14). $\square$

**Theorem 459.4 (physical occupation extensions of the fixed coherent prefix sector).**
Fix any finite number $m\ge0$ of suffix modes, any finite cap
$B\ge6\log2$, and any suffix biases
$0\le\beta_{2+j}\le B$. The first two biases remain exactly
$3\log2$ and $6\log2$, with internal prefix sign
$\varepsilon_{12}=-1$. All prefix-suffix and suffix-suffix signs are
arbitrary. Every mode has the literal forward jump and physical rates

$$
J_i=\left(\prod_{\ell<i:\,\varepsilon_{\ell i}=-1}Z_\ell\right)e_i,
\qquad
\frac2{1+e^{\beta_i}},\quad\frac{2e^{\beta_i}}{1+e^{\beta_i}}.
\tag{459.18}
$$

Choose independently $M_z\in\mathcal B$ for
$z\in\{0,1\}^m$ and any $\lambda_z\ge0$ with
$\sum_z\lambda_z=1$. At exponent $p=3$ define, in suffix-block
coordinates with the prefix tensor factor first,

$$
\begin{gathered}
Y=\bigoplus_z\lambda_z^{1/3}M_z,\qquad
D_{\rm tot}=D\otimes D_S,\qquad
x=D_{\rm tot}^{-1/6}YD_{\rm tot}^{-1/6},\\
T_z=\operatorname{Tr}M_z^3,\qquad
N=\operatorname{Tr}Y^3=\sum_z\lambda_zT_z,\qquad
\rho=Y^3/N,\qquad
\mu_z=\lambda_zT_z/N.
\end{gathered}
\tag{459.19}
$$

Here $D_S$ is the product physical suffix Gibbs reference. Then

$$
\Phi_{-,\mathrm{tot},3}^B(Y)>\frac1{200},\qquad
\Delta_{-,\mathrm{tot},3}^B(\rho)>\frac1{2700}.
\tag{459.20}
$$

The law $\mu$, rather than $\lambda$, is the actual suffix marginal.
Neither law is required to be a product, and the prefix blocks need
not be equal. Positive $\lambda_z$ give an original positive invertible
observable; zero weights give its continuous semidefinite extension.
For $m=0$ the statement reduces to Theorem 459.3.

*Proof.* Apply Proposition 458.5 at $k=2$ to its square-root coordinate

$$
X_{458}=Y^{3/2}=\bigoplus_z A_z,\qquad
A_z=\lambda_z^{1/2}M_z^{3/2},\qquad
\operatorname{Tr}A_z^2=\lambda_zT_z.
\tag{459.21}
$$

The powers in (458.2) are $r=4/3$, $s=2/3$, so the prefix term in
(458.24) is exactly

$$
\sum_z[\mathcal E_A(A_z)-\alpha_3^*(B)\mathcal U_A(A_z)]
=\sum_z\lambda_z\Phi_-^B(M_z)>\frac1{200}.
\tag{459.22}
$$

For clarity, every term remaining in that exact identity is

$$
\sum_{j,u}[\mathscr C_{j,u}-\alpha_{\beta_{2+j}/2}\mathscr U_{j,u}]
+\sum_{j,u}\mathscr H_{j,u}
+\sum_{j,u}(\alpha_{\beta_{2+j}/2}-\alpha_3^*(B))\mathscr U_{j,u}
+\alpha_3^*(B)N\mathfrak B(\mu)\ge0.
\tag{459.23}
$$

Here $\alpha_K=\alpha_3^*(2K)$ as in §458, and the suffix edge
conjugations are the actual
$W_j=\prod_{i\le2:\,\varepsilon_{i,2+j}=-1}Z_i$.
The signs, physical rates and true marginal in (459.19) are exactly
those in Proposition 458.5. Nonnegativity follows from its scalar
one-qubit theorem, dimension-independent Hölder inequality, coefficient
ordering and true-marginal entropy identity. No unrestricted two-mode
prefix theorem is invoked. Since $N\le27/2$, (459.22) proves both
bounds in (459.20). A common scale $Y\mapsto aY$, $a>0$, multiplies
the homogeneous deficit by $a^3$ and gives arbitrary original mass;
the zero input has deficit zero. $\square$

**Proposition 459.5 (exact obstruction lift with the unchanged physical suffix).**
For the data of Theorem 459.4 change only the internal prefix sign to
$\varepsilon_{12}=+1$. Keep all temperatures, rates, prefix-suffix
signs and suffix-suffix signs fixed. For any common prefix unitary
$U$ with $UD=DU$, set
$Y_U=\bigoplus_z\lambda_z^{1/3}UM_zU^\ast$. Then

$$
\begin{aligned}
\Phi_{+,\mathrm{tot},3}^B(Y_U)-\Phi_{-,\mathrm{tot},3}^B(Y)
&=\sum_z\lambda_z[\Phi_+^B(UM_zU^\ast)-\Phi_-^B(M_z)]
>\frac1{35},\\
\Delta_{+,\mathrm{tot},3}^B(Y_U^3/N)-\Delta_{-,\mathrm{tot},3}^B(\rho)
&>\frac2{945}.
\end{aligned}
\tag{459.24}
$$

*Proof.* Prefix energies add blockwise. Simplicity of $D$ makes $U$
diagonal, hence $[U,W_j]=0$ for every physical prefix factor of a suffix
jump. Both directed edge traces
$\operatorname{Tr}A_0^sW_jA_1^rW_j^\ast$ and
$\operatorname{Tr}A_0^rW_jA_1^sW_j^\ast$ are therefore invariant under
simultaneous conjugation of all blocks by $U$. Changing
$\varepsilon_{12}$ does not change any $W_j$ or any suffix string.
The suffix affine terms, block masses, total Gibbs field and spectral
entropy are invariant as well. Thus the suffix energies and all
entropy terms cancel exactly, proving the equality in (459.24).
Each prefix difference is at least $g_3(M_z)>1/35$ by (459.4) and
(459.14); the weights sum to one. Division by $N\le27/2$ proves the
second line. $\square$

The lifted comparison concerns a common prefix transport $U\otimes I$.
It does not claim minimization over every unitary commuting with the
larger $D_{\rm tot}$, whose spectrum may have additional degeneracies,
or over unrelated unitaries chosen separately in different suffix blocks.
The exact cancellation, rather than an assumption of tensor independence,
is what permits different complex blocks and correlated occupation masses.

**Corollary 459.6 (the physical conjugate exponent).**
The witness, prefix-sector positivity, normalized optimized obstruction
and occupation-extension bounds above also hold at $p=3/2$ on the same
densities. Replace the embedded root $M$ by $M^2$ and the total root
$Y$ by $Y^2$; keep all physical biases, rates and the cap unchanged.

*Proof.* More generally the conjugate exponent $p'=p/(p-1)$ has
embedded root $M^{p-1}$, with $(M^{p-1})^{p'}=M^p$ and the same
density and mass. Its thermal parameter is $t_j^{p-1}$; the two mixed traces
and their coefficients in (459.2) exchange. The product $pp'$,
the affine term and $\alpha_p^*(B)=\alpha_{p'}^*(B)$ are unchanged.
Thus energies, joint entropies and deficits coincide exactly, for both
sign choices and all the original physical rates. In the occupation
extension the square-root coordinate $X_{458}=Y^{3/2}$ is also unchanged.
At $p=3/2$ the original observable is
$D_{\rm tot}^{-1/3}Y^2D_{\rm tot}^{-1/3}$ in the stated frame.
Consequently (459.7), (459.14), (459.20) and (459.24) transfer exactly.
The fixed-root rational bounds use $M$ or $Y$ as the cubic parameter;
no ball about $M_0^2$ with an independently asserted radius is needed.
$\square$

The distinction in quantifiers is part of the result. Proposition 459.1
is an exact comparison identity at every real $1<p<\infty$ with simple
two-mode Gibbs spectrum. The positive full mixed/complex sector proved
here has the fixed two actual biases in (459.6), the explicit ball
(459.13), and only the exponents $3$ and $3/2$. Its occupation extensions
allow every finite suffix, every suffix bias in $[0,B]$, every cross and
suffix sign, and every finite cap $B\ge6\log2$. This is an unconditional
sector application of §458.5. The sign of the first sum of (458.24) for
arbitrary two-mode blocks, other prefix temperatures or all other real
exponents is not established by this certificate. The obstruction
refutes the stated unitary-energy transfer, while the original Wu
deficit is strictly positive on the displayed sector.

Wu's Remark 3.15 still asks for (3.54) for every finite signed-spin
system, every sign choice, every finite cap $B$ and
$1\le\mu_i^4\le e^B$, every real $1<p<\infty$, and every positive
invertible observable. Conjecture 3.14 retains $\|A\|<\infty$,
$\beta=\log\|A\|$, all $1<p\le r<\infty$ and the exact criterion
$e^{-2t}\le B_p(\beta)/B_r(\beta)$, where
$B_a(\beta)=\sinh(\beta/(2a'))/\sinh(\beta/(2a))$ and
$B_a(0)=a-1$. The paper already proves $p\le2\le r$ and the tracial
case. Neither unrestricted assertion is proved by the present sector
or by the failure of the transfer.

This section transcribes and verifies
<code>../wu/runner/8e369b2bcf40a1ef9a2a5e84/attempt-1/proof.txt</code>
(SHA-256 <code>0240ead74ccf82ae70d7f9d5edeafe97bd80d74c440eee03c8b7bfb859981a4d</code>)
and its exact companion <code>replay.py</code>
(SHA-256 <code>ee5f390869c4c911e00b5465d9f6e67131e12b51c4368f150605e1b9f4f0f6c7</code>).
The saved source check records the current arXiv abstract, HTML and source
archive at 8 December 2026, 17:27 UTC; their submission history identifies
only v1. The archive member name <code>Arakiv2_copy.tex</code> is not an
arXiv version claim. The exact replay checks rational products, the
radical margin, characteristic polynomial and separated Sturm counts,
the full Laurent phase identity, the general Hermitian power-pair cross
identity, the local commutator ranks, and all displayed continuity and
deficit constants. Its literal-generator suffix fixtures cover all four
cross-sign choices for one suffix and all thirty-two cross/suffix-sign
choices for two suffixes. Those finite checks supplement the analytic
proof of the arbitrary-suffix statement; they do not replace its
quantifiers. The inherited Proposition 35.6 fixture is explicitly
acknowledged in the replay. Codex prepared this append using the
generic-v1 Theory volume template conventions. These are ordinary
mathematical proofs with exact symbolic verification, without a claim
of independent review, exhaustive external novelty, Lean/kernel
verification, freezing or official acceptance.

## 追加锚（本行以下为增补区）

## 460. Two exact physical obstructions to cubic coupled-window proof routes

This section extends the present volume at shared Theory revision
<code>b4af1eba906373a6141c6fbb729091044919488b</code>. It disproves two
proposed sufficient proof routes on explicit faithful complex physical
densities. Both densities have **strictly positive original Wu deficit**;
neither is a counterexample to Wu, and the coupled window remains open.
The model, proposed coefficient and original problem are Jinsong Wu's,
*Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Conjecture 3.14 and Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1).

**Normalization and surviving scope.** Use ordinary trace, natural
logarithms and cold-first order $00,01,10,11$, with indices $0,1,2,3$.
Write $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$ and

$$
\begin{gathered}
J_c=e\otimes I=E_{02}+E_{13},\qquad
J_w=Z\otimes e=E_{01}-E_{23},\\
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
D=d_{16}\otimes d_2=\frac{\operatorname{diag}(1,8,4096,32768)}{36873},\\
\gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\frac{255}{1456\log2}=\alpha_3^*(12\log2),\qquad
\theta=\frac{71}{156},\quad
\frac{\alpha}{\alpha_3^*(3\log2)}=1-\theta=\frac{85}{156},\\
E_t(\rho;J)=\gamma_t\left\{
\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\right\},\\
E_c=E_{16}(\rho;J_c),\qquad E_w=E_2(\rho;J_w),\qquad
\Delta(\rho)=E_c+E_w-\alpha D_{\rm rel}(\rho\Vert D).
\end{gathered}
\tag{460.1}
$$

Here $D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}\rho\log\rho-
\operatorname{Tr}\rho\log D$. The target includes every complex trace-one
PSD density of every rank, using continuous powers and $0\log0=0$.
For the original observable $X$, put $Y=D^{1/6}XD^{1/6}$,
$T=\operatorname{Tr}Y^3$ and $\rho=Y^3/T$; the original homogeneous
deficit is $T\Delta(\rho)$, as in warm-boundary (65.11)–(65.12) and
signed-transfer III §§80–81, 142. Thus no sign or physical rate is changed.

The actual empty occupations are $q=\rho_{00}+\rho_{11}$ and
$w=\rho_{00}+\rho_{22}$, not freely chosen marginal eigenvalues.
Warm-boundary (65.45) leaves $1/10240<q<271/4000$ and
$1/13<w<3/20$. Continuation III, Theorem 78.3, with its inherited
hypotheses and earlier adjoining fibers, already reduces the conservative
outer box for a possible negative state to

$$
\frac1{10240}<q<\frac{2724999}{50000000},\qquad
\frac1{13}<w<\frac3{20}.
\tag{460.2}
$$

Every other applicable published exclusion must still be removed from
this box. In particular (65.46) requires

$$
\max\left\{\frac1{32768},\left(\frac{3q}{4}\right)^3\right\}<s<\frac{23}{1000},
\quad s\le q,\quad
E_w\le\frac{\alpha h(s)}\theta<\frac13,\quad
1-\lambda_{\max}(\rho)>10^{-6},
\tag{460.3}
$$

where $h(s)=-s\log s-(1-s)\log(1-s)$ and $s$ is the least eigenvalue
of the physical cold marginal. In these coordinates its coherence is
$\rho_{02}-\rho_{13}$. Continuation IV §§270–278 retains the
common-frame compatibility constraints; its negative relaxed transition
table is not a physical counterexample. Continuation VI §§402–406 and
the transverse, block and coherent-prefix sectors of §§456–459 retain
their stated domains. These inherited certificates are not replayed here.
Equation (460.2) is only a bounding box, not an assertion that every state
in it is unresolved. It contains $D$, with $q=1/4097$, $w=1/9$ and
$\Delta(D)=0$; uniform strict positivity there would be false.

**The sufficient bound under test.** Let $P_c$ delete entries between
different first bits, let $g=E_w(\rho)-E_w(P_c\rho)\ge0$, and put
$V=\sqrt\rho$, $v=\|V_{01}\|_{\rm HS}^2$ in cold blocks and $b=1-q$.
For $p=(q-v,v,v,b-v)$ and $r=(q^2,qb,bq,b^2)$ define
$I_q(v)=\sum_{a=1}^4p_a\log(p_a/r_a)$, with continuous boundary values.
Set

$$
\begin{gathered}
M_1=[q(q-v)(b-v)]^{1/3},\qquad
M_2=[b(q-v)(b-v)]^{1/3},\\
\gamma=\frac9{16388},\quad
c=1-\frac\alpha\gamma\log\frac{4097}{4096},\quad
\lambda=\frac{1056}{273},\\
F_m(q,v)=\gamma\{c-\lambda q+256(q-M_1)+16(q-M_2)\}
+\alpha I_q(v),\\
e_2(w)=\frac14[2w^{1/3}-(1-w)^{1/3}]^2
[2w^{1/3}+(1-w)^{1/3}],\\
\Delta(\rho)\ge B_E(\rho):=F_m(q,v)+\theta E_w(\rho)+(1-\theta)g
\ge B_w(\rho):=F_m(q,v)+\theta e_2(w)+(1-\theta)g.
\end{gathered}
\tag{460.4}
$$

These remain valid inherited lower bounds. Indeed, with
$H=D_{\rm rel}(\rho\Vert P_c\rho)$,
$k_{16}(q)=D_{\rm KL}((q,b)\Vert\operatorname{diag}d_{16})$ and
$F=E_c-\alpha[k_{16}(q)+H]$, the exact conditional entropy split
(65.14) gives $\Delta=F+C(P_c\rho)+g$. The conditional one-qubit
inequality (65.15) bounds $C+g$ below by
$\theta E_w+(1-\theta)g$. Measuring the vectorization of $\sqrt\rho$
on the system and purifying copy gives the same table $p$ and
$H\le h(q)-I_q(v)$. Compression of positive powers and Schatten Hölder
bound the two directed cold mixed traces by $M_1,M_2$. Substitution of
$k_{16}(q)+h(q)=\log(4097/4096)+3q\log16$ gives $F\ge F_m$
by (65.19). Finally $E_w\ge e_2(w)$. All quantities refer to the same
physical state, and both full warm energies retain $J_w=Z\otimes e$.

**Proposition 460.1 (strict failure of the full-warm sufficient certificate).**
Let

$$
Y=\begin{pmatrix}
184801&0&239400i&48000\\
0&369602&24000i&-478800i\\
-239400i&-24000i&2548816&0\\
48000&478800i&0&5097632
\end{pmatrix},\qquad
\rho_Y=\frac{Y^3}{153353046841223732073}.
\tag{460.5}
$$

This is a faithful, rank-four physical density in (460.2), satisfying
all the cuts (460.3), yet $B_E(\rho_Y)<-1/1000$ and
$B_w(\rho_Y)<-1/1000$, while
$18/100000<\Delta(\rho_Y)<19/100000$.

*Proof.* Deleting the disjoint Hermitian pairs $(03)$ and $(12)$ leaves
warm-occupation blocks $S$ and $2ZSZ$, where
$S=\left(\begin{smallmatrix}184801&239400i\\-239400i&2548816\end{smallmatrix}\right)$.
Its trace and determinant are $17\cdot160801$ and $16\cdot160801^2$,
so its eigenvalues are $160801,16\cdot160801$. The deleted pairs have
operator norm $48000$, whence $Y\succeq112801I>0$ by Weyl's inequality.
Exact cubing gives the denominator in (460.5) and

$$
q_Y=\frac{175182682876154401}{17039227426802636897},\qquad
w_Y=\frac{17050355815922636897}{153353046841223732073}.
\tag{460.6}
$$

Moreover $\operatorname{Im}(Y_{02}Y_{21}Y_{13}Y_{30})
=-132047677440000000000\ne0$, so diagonal occupation rephasing cannot
make $Y$ real. The exact rational enclosure procedure below gives:

| Quantity at $\rho_Y$ | Lower endpoint | Upper endpoint |
|---|---:|---:|
| $s$ | 0.000336643783 | 0.000336643784 |
| $v$ | 0.009632459509 | 0.009632459510 |
| $E_w$ | 0.000203233017 | 0.000203233018 |
| $g$ | 0.000113194808 | 0.000113194809 |
| $F_m$ | −0.001212522916 | −0.001212522915 |
| $B_E$ | −0.001058349180 | −0.001058349179 |
| $B_w$ | −0.001150834128 | −0.001150834127 |
| $\Delta$ | 0.000184190729 | 0.000184190730 |

Every decimal endpoint here and below is an exact rational with denominator
$10^{12}$. The checker verifies (460.2)–(460.3), including the actual
cold marginal, energy and purity cuts. For the ascending joint eigenvalues
$\ell_0<\ell_1<\ell_2<\ell_3$ it also verifies
$\ell_0+\ell_1<\min(q,w)$, $\max(q,w)<\ell_2+\ell_3$,
$1-\ell_3+\ell_0<q+w$ and $|q-w|<\ell_3-\ell_0$.
These are necessary Ky Fan/rearrangement checks; construction from one
PSD matrix already enforces all common-frame constraints. $\square$

Thus the failed sufficient claim is **$B_E\ge0$ throughout the coupled
window**, even with the full measured-entropy term, actual warm energy
and actual signed gain. Its weaker occupation version $B_w\ge0$ also
fails. The inequalities $\Delta\ge B_E\ge B_w$ are not refuted.
Improving only the scalar floor $e_2(w)$ up to the actual $E_w$ cannot
repair this certificate on (460.5).

**Proposition 460.2 (strict failure of warm-pinch deficit monotonicity).**
Let $P_w$ delete entries between different second bits and put

$$
\begin{gathered}
A=\operatorname{diag}(17,20,17,20)
\begin{pmatrix}
40&0&0&0\\
i&1&0&0\\
-50+60i&-180-320i&80&0\\
-880-90i&-110+160i&-140+100i&100
\end{pmatrix},\qquad
\rho_A=\frac{AA^*}{386952900},\\
q_A=\frac{1544}{1289843},\qquad
w_A=\frac{430321}{3869529}.
\end{gathered}
\tag{460.7}
$$

Then $\rho_A$ is faithful, physical and inside (460.2), but
$\Delta(\rho_A)<\Delta(P_w\rho_A)$, with both deficits positive.

*Proof.* The triangular $A$ has nonzero diagonal,
$\det A=36992000000$, and $\operatorname{Tr}AA^*=386952900$.
The exact enclosures are

| Quantity | Lower endpoint | Upper endpoint |
|---|---:|---:|
| $\Delta(\rho_A)$ | 0.002701564717 | 0.002701564718 |
| $\Delta(P_w\rho_A)$ | 0.003624585638 | 0.003624585639 |
| $\Delta(\rho_A)-\Delta(P_w\rho_A)$ | −0.000923020922 | −0.000923020921 |

For $G_c^w=E_c(\rho)-E_c(P_w\rho)$,
$G_w^w=E_w(\rho)-E_w(P_w\rho)$ and
$H_w=S(P_w\rho)-S(\rho)$, with $S(\rho)=-\operatorname{Tr}\rho\log\rho$,
the unchanged diagonal Gibbs field gives the exact identity

$$
\Delta(\rho)-\Delta(P_w\rho)=G_c^w+G_w^w-\alpha H_w.
\tag{460.8}
$$

Convexity and warm parity give both energy gains nonnegative. The
certificate independently evaluates both sides of (460.8) below
$-9/10000$, with each gain strictly positive. Thus the proposed
monotonicity **$\Delta(\rho)\ge\Delta(P_w\rho)$ is false**: these gains
alone cannot always pay the entire warm-coherence entropy. The positive
pinched deficit supplies enough additional slack for this witness.
$\square$

**Exact replay and algorithm parameters.** The accompanying artifact bundle
contains the unchanged standard-library programs and saved receipts under
<code>evidence/</code>. With Python 3.9 or later, from that directory run

```sh
python3 -B exact_pinching_obstruction.py > exact-receipt.replay.json
python3 -B exact_coupled_bound_obstruction.py > coupled-receipt.replay.json
```

The second imports the first without executing its main routine. Source
SHA-256 values are respectively
<code>77a147ca34ec7a792254c4a6b8381fad43a9c1f3f5b7b000f5aa65a928a64886</code>
and
<code>6a33b3303e2d10d23ca3654529d9eeb31ff146c9d6c1f193abbcf0883533613b</code>.
The receipts record the exact characteristic polynomials and rational
root intervals; their source hashes bind the arithmetic used here.

1. Construct all matrices over $\mathbb Q+i\mathbb Q$. For each matrix
   $R$ to be analyzed, compute $\operatorname{Tr}R^j$, $1\le j\le4$,
   and use Newton identities
   $e_0=1$, $e_k=k^{-1}\sum_{j=1}^k(-1)^{j-1}e_{k-j}\operatorname{Tr}R^j$.
   The characteristic polynomial is
   $p_R(x)=x^4-e_1x^3+e_2x^2-e_3x+e_4$; receipts list coefficients
   in ascending order. Analyze $\rho_A,P_w\rho_A,P_c\rho_A$ for the
   first program and $\rho_Y,P_c\rho_Y$ for the second.

2. Form the rational Sturm sequence $p_R,p_R'$ and successive negative
   Euclidean remainders. Clear denominators and divide by the positive
   coefficient gcd, preserving signs; ignore zeros when counting sign
   variations. Verify $p_R(0),p_R(1)>0$ and exactly four simple roots in
   $(0,1)$. Bisect this interval, retaining exact Sturm counts, until
   each nonempty interval contains one root; then perform **195 further
   rational bisections per isolated root**. Assert no tested midpoint is
   a root, fewer than **2000 subdivision nodes** per matrix, four sorted
   disjoint intervals, count one in each, and width at most $2^{-195}$.

3. For each actual root $\ell_i$ use the exact spectral projector
   $\Pi_i=\prod_{j\ne i}(R-\ell_jI)/(\ell_i-\ell_j)$.
   Interval substitution in $\sum_i\ell_i^{1/3}\Pi_i$ and, when needed,
   $\sum_i\sqrt{\ell_i}\Pi_i$ encloses the powers of that same matrix;
   square the cubic root for $R^{2/3}$. All denominators must exclude zero.
   Use complex rectangular intervals on the grid $S^{-1}\mathbb Z$,
   **$S=10^{70}$**, rounding outward after every real operation.
   For scaled integer endpoints $[L,U]/S$, multiplication uses
   $[\lfloor\min(L_aL_b,L_aU_b,U_aL_b,U_aU_b)/S\rfloor,
   \lceil\max(L_aL_b,L_aU_b,U_aL_b,U_aU_b)/S\rceil]/S$;
   inversion uses $[\lfloor S^2/U\rfloor,\lceil S^2/L\rceil]/S$.
   Addition and negation are exact on the grid. Square-root endpoints
   use integer square roots of $LS,US$; cube-root endpoints use integer
   cube roots of $LS^2,US^2$, adding one to an upper endpoint unless the
   integer power is exact. Evaluate the two directed mixed traces with
   their separate coefficients $t^2,t$ in (460.1).

4. For a positive rational $x$, scale $x=2^ky$ with $1\le y<2$,
   put $z=(y-1)/(y+1)$, and retain exactly **90 terms**:

   $$
   L(y)=2\sum_{j=0}^{89}\frac{z^{2j+1}}{2j+1},\qquad
   L(y)\le\log y\le L(y)+\frac{2z^{181}}{181(1-z^2)}.
   \tag{460.9}
   $$

   Obtain $\log2$ by the same formula at $y=2$. Add $k[\log2]$,
   reversing endpoints when $k<0$, and use monotonicity at interval
   endpoints. This bounds $\alpha$, all entropy, Gibbs logarithm and
   mutual-information terms with explicit analytic remainders. Evaluate
   $D_{\rm rel}$ as
   $\sum_i\ell_i\log\ell_i-\sum_aR_{aa}\log D_{aa}$.

5. Admit every sign by rational endpoint comparison, and round displayed
   enclosures outward to denominator $10^{12}$. The second program also
   checks its two primary energies against exact cubic polynomial
   evaluation at the integer $Y$, divided by $T$; these are
   $E_c=86704665651942570000/4106453809859435492177$ and
   $E_w=3462933600000000/17039227426802636897$.
   Assert $B_E,B_w<-1/1000$ and
   $18/100000<\Delta(\rho_Y)<19/100000$; the first program asserts both
   evaluations of (460.8) below $-9/10000$ and positive original deficits.

These finite checks require no floating-point sign admission, matrix
Taylor truncation or assumed spectral floor for the unresolved target.
The explicit witnesses alone use their proved faithfulness and simple
spectra. Exploratory numerical searches supply no part of either proof.

This section transcribes <code>../wu/independent-proof.txt</code>
(SHA-256 <code>f477919b65f28050a5163790e78d5f075737386cca58c60252246314d1685aee</code>)
and the two exact certificates. The saved 9 December 2026 source check
identifies only arXiv v1; <code>Arakiv2_copy.tex</code> is an archive
member name, not a v2 claim. Wu's full Remark 3.15 still quantifies over
all finite signed-spin systems, signs, physical temperatures under every
finite cap, real $p>1$ and positive invertible observables. The proved
crossing range $p\le2\le r$ and tracial case remain attributed to Wu.
Neither full assertion nor unrestricted cubic nonnegativity in (460.2)
is settled here. No new complete occupation fiber, negative physical
original deficit, independent review, Lean/kernel verification or official
acceptance is claimed. The surviving route needs a stronger bound than
(460.4), or control of its actual entropy/compression losses, rather than
the false warm-pinch monotonicity.

## 追加锚（本行以下为增补区）

## 461. A larger complete cold fiber and eight nested warm sectors at exact odds $(2,16)$

Theory · 9 December 2026

This append continues [warm-boundary §65][wb] and [signed-transfer VIII §460][viii] at Theory revision `a4e737ee70cc697a5e20bc185ddd421b4e92675c`. It retains the exact fixed-odds field in the measured cold estimate, rather than replacing it by a uniform cap bound. The resulting finite certificate enlarges the complete cold cut and gives eight nested warm-occupation sectors. Existing statements and their stronger margins on their own domains remain available.

The original model, coefficient, conjecture and one-qubit input are due to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), submitted 24 October 2026; see Conjecture 3.14 and Remark 3.15, especially [(3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The supplied public-source check of 9 December 2026 lists only v1. No later-version or external priority claim is used.

### 461.1. Physical normalization and the new closed sectors

Use ordinary trace, natural logarithms and the cold-first basis $00,01,10,11$, indexed $0,1,2,3$. Put

$$
\begin{gathered}
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\\
D=d_{16}\otimes d_2=\frac{\operatorname{diag}(1,8,4096,32768)}{36873},\qquad G=D^{1/6},\\
J_c=e\otimes I=E_{02}+E_{13},\qquad
J_w=Z\otimes e=E_{01}-E_{23},\\
\gamma_t=\frac9{4(1+t^3)},\qquad
\alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\\
\alpha=\alpha(16)=\frac{255}{1456\log2}=\alpha_3^*(12\log2),\qquad
\theta=\frac{71}{156},\qquad 1-\theta=\frac{\alpha(16)}{\alpha(2)}=\frac{85}{156}.
\end{gathered}
\tag{461.1}
$$

Thus $(2,16)$ denotes the **warm and cold cube-root Gibbs odds**, at exponent $3$; the physical fields are $3\log2$ and $12\log2$. The jumps satisfy the CAR, including the relative minus sign of the warm jump. For every complex Hermitian PSD matrix $S$, define

$$
\begin{aligned}
E_t(S;J)=\gamma_t\{&\operatorname{Tr}S(t^3JJ^*+J^*J)\\
&-t^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^*)
-t\operatorname{Tr}(S^{1/3}JS^{2/3}J^*)\}.
\end{aligned}
\tag{461.2}
$$

Write $E_c=E_{16}(\,\cdot\,;J_c)$ and $E_w=E_2(\,\cdot\,;J_w)$. For a trace-one PSD density $\rho\in M_4(\mathbb C)$, set

$$
\begin{gathered}
\Delta(\rho)=E_c(\rho)+E_w(\rho)-\alpha D_{\rm rel}(\rho\Vert D),\qquad
D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log D,\\
q=\rho_{00}+\rho_{11},\qquad w=\rho_{00}+\rho_{22},\qquad
P=P_c\rho,\qquad g(\rho)=E_w(\rho;Z\otimes e)-E_w(P;Z\otimes e).
\end{gathered}
\tag{461.3}
$$

Here diagonal subscripts are matrix indices, $P_c$ deletes entries between different cold bits, and $q,w$ are actual empty occupations. Every power uses positive spectral calculus, and $0\log0=0$. Both energies defining $g$ retain the same physical signed jump.

**Theorem 461.1 (complete cold cut and nested signed warm sectors).** Every complex trace-one PSD two-mode CAR density, of every rank $1,2,3,4$, satisfies

$$
q\le\frac3{25000}
\quad\Longrightarrow\quad
\Delta(\rho)>\frac{71}{156}E_w(\rho)+\frac{85}{156}g(\rho)\ge0.
\tag{461.4}
$$

On the entire closed slice $1/10240\le q\le3/25000$ the cold remainder $F$ defined below obeys $F>10^{-9}$. In each row of the following table, the cold floor holds for **every** $q\le Q$, with no warm hypothesis. If also $w\le W_-$ or $w\ge W_+$, then

$$
\Delta(\rho)>\frac{85}{156}g(\rho)+\frac1{100000}.
\tag{461.5}
$$

| $Q$ | Strict cold floor $F>-K$ | $W_-$ | $W_+$ | Leaves on the new $q$ interval |
| --- | ---: | ---: | ---: | ---: |
| $1/2000$ | $-3/10000$ | $99/1000$ | $31/250$ | 16 |
| $1/1000$ | $-13/25000$ | $12/125$ | $127/1000$ | 12 |
| $1/500$ | $-81/100000$ | $929/10000$ | $131/1000$ | 12 |
| $1/200$ | $-33/25000$ | $11/125$ | $137/1000$ | 16 |
| $1/100$ | $-181/100000$ | $21/250$ | $141/1000$ | 17 |
| $1/50$ | $-117/50000$ | $81/1000$ | $1451/10000$ | 25 |
| $1/25$ | $-139/50000$ | $157/2000$ | $149/1000$ | 43 |
| $1$ | $-57/20000$ | $39/500$ | $149/1000$ | 204 |

All displayed cut endpoints are included. There is no marginal-eigenbasis, coherence, real-matrix, simple-spectrum or faithfulness hypothesis. In particular the last row has no cold-occupation restriction. The gain $g$ and full warm energy always belong to the same physical density; they are nonnegative as shown next.

For completeness, the connection to Wu's original observable is exact. With $K_J(X)=\{J^*J,X\}/2-J^*XJ$, use the positive generator

$$
L=L_c+L_w,\qquad
L_t=\frac2{1+t^3}K_{J_t}+\frac{2t^3}{1+t^3}K_{J_t^*}.
$$

For every nonzero complex Hermitian PSD observable $X$, put $Y=GXG$, $T=\operatorname{Tr}Y^3>0$ and $\rho=Y^3/T$. Equations (65.11)–(65.12) give

$$
\frac98\operatorname{Tr}[Y^2GL(X)G]
-\alpha\{\operatorname{Tr}(Y^3\log Y^3)-T\log T-\operatorname{Tr}(Y^3\log D)\}
=T\Delta(\rho).
\tag{461.6}
$$

Conversely $X=G^{-1}\rho^{1/3}G^{-1}$ realizes every such density with $T=1$ and the same rank. The conclusions therefore apply to the original homogeneous quantity, with each margin multiplied by $T$; at $X=0$ that quantity is zero.

### 461.2. Signed conditional split and the warm occupation bound

Write $P=\operatorname{diag}(A,B)$ in cold blocks, $b=1-q$, $m_0=q$, $m_1=b$, and $\sigma_i=P_{ii}/m_i$ when $m_i>0$. Define

$$
\begin{aligned}
H&=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P\log P,\qquad
k(q)=D_{\rm KL}((q,b)\Vert(1,4096)/4097),\\
F&=E_c(\rho)-\alpha[k(q)+H],\\
C(P)&=\sum_{m_i>0}m_i[E_2(\sigma_i;e)-\alpha D_{\rm rel}(\sigma_i\Vert d_2)].
\end{aligned}
\tag{461.7}
$$

Zero-mass blocks contribute zero. The entropy chain rule and the energy identity inside each diagonal block give $\Delta=F+C(P)+g$. Joint trace concavity of the mixed powers makes every $E_t$ convex. Cold parity $Z\otimes I$ preserves $J_w$, so averaging this parity gives $E_w(P)\le E_w(\rho)$ and $g\ge0$. Wu's one-qubit inequality, in the normalization inherited in §65.2, gives $C(P)\ge\theta E_w(P)$. Hence

$$
\boxed{\Delta\ge F+\theta E_w(\rho)+(1-\theta)g.}
\tag{461.8}
$$

The support inclusion $\rho\preceq2P$ and continuous powers justify these formulas at singular ranks. Energy nonnegativity also follows from the eigenbasis identity $E_t(S;J)=\gamma_t\sum_{i,k}(tx_i-x_k)^2(tx_i+x_k)|J_{ik}|^2$, where $x_i$ are the eigenvalues of $S^{1/3}$.

Warm occupation pinching lowers $E_w$ by convexity and parity invariance. Schatten Hölder bounds the resulting mixed traces by $w^{2/3}(1-w)^{1/3}$ and $w^{1/3}(1-w)^{2/3}$. The cold $Z$ is unitary and does not change those bounds. Therefore

$$
E_w(\rho)\ge e(w):=\frac14[2w^{1/3}-(1-w)^{1/3}]^2[2w^{1/3}+(1-w)^{1/3}].
\tag{461.9}
$$

Expanding this expression gives an affine function minus positive multiples of weighted geometric means. Thus $e$ is convex; its minimum is $e(1/9)=0$, so it decreases below $1/9$ and increases above it. This concerns energy alone. It does not assume the warm-pinch monotonicity of $\Delta$ refuted in §460.

### 461.3. The exact fixed-odds field and four-corner certificate

Let $V=\sqrt\rho$ and $v=\|V_{01}\|_{\rm HS}^2$ in cold blocks. Measuring the cold occupation on the system and conjugate occupation on the vectorized purifying copy of $V$ gives the table $(q-v,v;v,b-v)$ with margins $(q,b)$. Write its mutual information as

$$
I_q(v)=(q-v)\log\frac{q-v}{q^2}
+2v\log\frac{v}{qb}+(b-v)\log\frac{b-v}{b^2}.
$$

Before the second measurement the conditional entropy is $H$, so data processing gives $H\le h(q)-I_q(v)$. As rederived in §65.3, the same $v$ gives

$$
\operatorname{Tr}[((\rho^{2/3})_{ii})^{3/2}]\le\sqrt{m_i(m_i-v)},\qquad
\operatorname{Tr}[((\rho^{1/3})_{ii})^3]\le m_i-v.
\tag{461.10}
$$

Indeed, in a block basis set $x_j=\langle u_j,\rho u_j\rangle$ and $y_j=\langle u_j,Vu_j\rangle$. The out-of-block variance gives $\sum_j y_j^2\le m_i-v$. In a compression eigenbasis, scalar Hölder gives $\langle\rho^{2/3}\rangle^{3/2}\le\sqrt{x_j}y_j$, and concavity applied to the spectral measure of $V$ gives $\langle\rho^{1/3}\rangle^3\le y_j^2$. Summation and Cauchy–Schwarz prove (461.10), without inverses. Schatten Hölder then bounds the two directed cold traces by $M_1=[q(q-v)(b-v)]^{1/3}$ and $M_2=[b(q-v)(b-v)]^{1/3}$.

Retain the exact identity $k(q)+h(q)=\log(4097/4096)+12q\log2$. It yields

$$
\begin{gathered}
F\ge C_0+pq-\gamma(256M_1+16M_2)+\alpha I_q(v),\\
\gamma=\frac9{16388},\qquad C_0=\gamma-\alpha\log\frac{4097}{4096},\qquad
p=4095\gamma-12\alpha\log2=\frac{54900}{372827}.
\end{gathered}
\tag{461.11}
$$

The field $p$ is an exact rational. If $v>qb$, replacing it by $qb$ lowers the right side: both $M_i$ decrease with $v$, and $I_q(v)\ge0=I_q(qb)$. For the remaining range put

$$
v=q(b-d),\quad 0\le d\le b,\qquad
A_q(d)=[(1+d/q)(b^2+qd)]^{1/3},\quad\omega_q=(b/q)^{1/3},\quad U_q(d)=I_q(v)/q.
$$

Then $M_1=qA_q$, $M_2=q\omega_qA_q$, and

$$
U_q(0)=U_q'(0)=0,\qquad
U_q''(d)=\frac1{q+d}+\frac2{b-d}+\frac{q}{b^2+qd}.
\tag{461.12}
$$

Fix any closed cell $[l,u]\subset[1/10240,1/5]$ and set $B_0=1-l$. On its physical depth range,

$$
U_q''(d)\ge\frac1{u+d}+\frac2{B_0-d}+\frac{l}{B_0^2+ud}.
$$

Twice integration from zero proves $U_q(d)\ge\mathcal U_{l,u}(d)\ge0$, where

$$
\begin{aligned}
\mathcal J_+(c,d)&=(c+d)\log(1+d/c)-d,\\
\mathcal J_-(c,d)&=(c-d)\log(1-d/c)+d,\\
\mathcal U_{l,u}(d)&=\mathcal J_+(u,d)+2\mathcal J_-(B_0,d)
+(l/u)\mathcal J_+(B_0^2/u,d),\\
\mathcal U_{l,u}'(d)&=\log(1+d/u)-2\log(1-d/B_0)
+(l/u)\log(1+ud/B_0^2).
\end{aligned}
\tag{461.13}
$$

The lower function extends convexly and continuously to $[0,B_0]$. These inequalities require only $l>0$ and $u\le1/5$, so the §65 curvature argument applies also below its earlier certificate's starting point $1/1000$.

For fixed physical $d$, both factors in $A_q(d)$ decrease with $q$ along $[l,q]$, so $A_q(d)\le A_l(d)$ and $\omega_q\le\omega_l$. The function $A_l$ is concave, being the geometric mean of two positive affine functions and $1$, and

$$
A_l'(d)=\frac{B_0^2/l+l+2d}{3A_l(d)^2}.
$$

For any rational $d_0\in(0,B_0)$, let $a(d)$ be the tangent to $A_l$ at $d_0$ and $\tau(d)$ the tangent to $\mathcal U_{l,u}$ there. Then $a\ge A_l>0$ and $\tau\le\mathcal U_{l,u}$. Choose rational enclosures $C_-\le C_0$, $0<\alpha_-\le\alpha$, and $\omega_+\ge\omega_l$. **First** reduce $\alpha\mathcal U_{l,u}$ to $\alpha_-\mathcal U_{l,u}$ using its nonnegativity; **then** take its possibly negative tangent. Equations (461.11)–(461.13) give

$$
F+K\ge C_-+q\{p-\gamma(256+16\omega_+)a(d)+\alpha_-\tau(d)\}+K.
\tag{461.14}
$$

This is affine separately in $q,d$. Its strict positivity on the full closed rectangle follows by checking the four corners $q\in\{l,u\}$, $d\in\{0,B_0\}$. The explicit convex extension supplies the tangent inequality even outside the physical depth subinterval; no fictitious physical table is asserted there. With interval enclosures for derivatives, the sign of $d-d_0$ determines the correct endpoint. These are continuum lower bounds, not sampled physical states.

### 461.4. Exact cover, replay and completion of the proof

The [generator](../../wu-cubic-occupation-461/occupation_certificate.py) certifies the closed slice $[1/10240,3/25000]$ with $K=-10^{-9}$. Separately it starts eight consecutive closed intervals with endpoints

$$
\frac1{10240},\ \frac1{2000},\ \frac1{1000},\ \frac1{500},\ \frac1{200},\
\frac1{100},\ \frac1{50},\ \frac1{25},\ \frac15,
$$

using the corresponding table allowances $K$. A cell is accepted only when all four rational corner lower bounds are strictly positive; otherwise it is bisected at its exact rational midpoint and both children are retained. The [leaf artifact](../../wu-cubic-occupation-461/certificate-leaves.json) records rational $l,u,d_0$ and a positive admitted floor for every leaf.

The new cold slice has **36 leaves**, 71 tested nodes, maximum depth 14, and exact length $143/6400000$. The eight table covers have **345 leaves** with the counts displayed above; their exact lengths sum to $1/5-1/10240$. In total there are **381 closed leaves**. The [receipt](../../wu-cubic-occupation-461/certificate-output.json) records all group minima, node counts and stream digests. Sorted adjacency, endpoint equality and positive lengths establish coverage with no gaps or interior overlaps; summing lengths is an additional check.

Logarithms are reduced by powers of two to $x\in[1,2]$. With $z=(x-1)/(x+1)$, the generator uses

$$
2\sum_{j=0}^{27}\frac{z^{2j+1}}{2j+1}\le\log x\le
2\sum_{j=0}^{27}\frac{z^{2j+1}}{2j+1}+\frac{2z^{57}}{57(1-z^2)}.
\tag{461.15}
$$

Endpoints are rounded outward on a $10^{-24}$ grid. Cube roots on a $10^{-18}$ grid are checked by integer cubing. All admissions use exact rational comparisons. Floating point proposes only $d_0$; an unsuitable proposal can prevent admission but cannot establish a false sign.

The separate [verifier](../../wu-cubic-occupation-461/verify_certificate.py) imports neither the generator nor its arithmetic helpers. It uses rational interval algebra, binary-search integer cube roots on a $10^{-22}$ grid and 35 logarithm terms, with tail $2z^{71}/[71(1-z^2)]$ and $10^{-30}$ outward rounding. It independently checks every four-corner sign and exact interval adjacency, and all sixteen warm endpoints; it uses no floating point or tangent search. Its [confirmed receipt](../../wu-cubic-occupation-461/independent-verification.json) reports `PASS` and 381 checked closed leaves. A fresh publication replay regenerated the leaves and both receipts byte for byte.

To finish the cold conclusion, the new slice gives $F>10^{-9}$; the inherited complete cut $q\le1/10240$ gives $F>0$ by §65.2 and occupation-transfer §§40, 42, 44. Thus (461.8) proves (461.4). Those inherited analytic cuts are inputs, not newly replayed finite certificates.

The allowances increase down the table. Consequently each row's cover combined with all preceding covers gives $F>-K$ from $1/10240$ to its endpoint. The inherited lower cold cut fills $[0,1/10240]$; for the last row the inherited $q\ge1/5$ cold cut fills the upper tail. This proves every stated universal cold floor, including $F>-57/20000$ for all $q$.

For a warm endpoint $W$, enclose $x=W^{1/3}$ and $y=(1-W)^{1/3}$ rationally. Below $1/9$ use the positive lower gap $y_--2x_+$; above it use $2x_--y_+$. With the lower factor $2x_-+y_-$, the checker proves in all sixteen cases

$$
\theta e(W)-K>\frac1{100000}.
\tag{461.16}
$$

Monotonicity of $e$ extends these strict bounds to the corresponding closed warm intervals. Combining them with (461.8) and the strict cold floors proves (461.5), completing Theorem 461.1. A further state-dependent consequence is

$$
q\le Q,\quad \theta E_w(\rho)+(1-\theta)g(\rho)\ge K
\quad\Longrightarrow\quad\Delta(\rho)>0.
\tag{461.17}
$$

A nonpositive state with $q\le Q$ must therefore satisfy the strict opposite signed budget; that necessary condition does not construct a failing state.

### 461.5. Comparison and the actual remaining outer box

The old and new complete lower cold regions are respectively $[0,1/10240]$ and $[0,3/25000]$, with no warm restriction. The new proof covers the **closed** comparison slice

$$
\left[\frac1{10240},\frac3{25000}\right],\qquad
\frac{3/25000}{1/10240}=\frac{768}{625}=1.2288,\qquad
\frac3{25000}-\frac1{10240}=\frac{143}{6400000}.
\tag{461.18}
$$

The strictly added points are $(1/10240,3/25000]$. The uniform warm cuts at exactly $(2,16)$ extend the old $w\le1/13$ or $w\ge3/20$ to $w\le39/500$ or $w\ge149/1000$, with the present smaller margin $1/100000$. The old $1/10000$ margin is retained on its original sectors. The earlier seven rows improve the occupation cuts further at their stated $q$ thresholds.

Combining these results with the **already stronger** complete upper-fiber exclusion in [continuation III, Theorem 78.3][iii], and its inherited adjoining fibers, puts every still possible **negative physical** state in the conservative outer box

$$
\boxed{\frac3{25000}<q<\frac{2724999}{50000000},\qquad
\frac{39}{500}<w<\frac{149}{1000}.}
\tag{461.19}
$$

The first seven table exclusions must also be removed from this box. The historical $271/4000$ upper endpoint in (65.45) is not the current frontier. Every applicable inherited spectral, purity, marginal, matched, local and occupation-sector restriction remains in force. In particular §§124–141 of continuation III retain their rank-at-most-three exclusions and faithful four-root exterior localization; §163's interior strips require their stated root and true-marginal hypotheses. The later common-frame constraints and §§402–406, 456–459 retain their actual domains.

Explicitly, the inherited rank-four exterior localization requires the descending cube roots of the joint eigenvalues, divided by their second root, to have the form $(r,1,c,d)$ with

$$
\frac{49}{25}<r<\frac{51}{25},\qquad
\frac7{100}<c<\frac15,\qquad \frac4{25}<\frac dc<\frac{41}{50}.
$$

These are restrictions on the same physical state's joint spectrum, not independently chosen optimization data.

For clarity, the inherited necessary cuts recorded in (460.3) remain

$$
\max\left\{\frac1{32768},\left(\frac{3q}{4}\right)^3\right\}<s<\frac{23}{1000},\qquad
s\le q,\qquad E_w\le\frac{\alpha h(s)}\theta<\frac13,\qquad
1-\lambda_{\max}(\rho)>10^{-6}.
\tag{461.20}
$$

Here $s$ is the least eigenvalue of the inherited **physical cold marginal**, whose coherence in this signed gauge is $\rho_{02}-\rho_{13}$; it is not substituted for the named occupation $q$. Box (461.19) is only an outer bound, not a declaration that all its points remain unproved or that arbitrary spectral and marginal summaries are jointly realizable.

The physical Gibbs density remains inside the box: $q(D)=1/4097$, $w(D)=1/9$ and $\Delta(D)=0$. The faithful genuinely complex witness (460.5), with $q\simeq0.01028$, $w\simeq0.11119$ and positive original $\Delta$, also lies outside the new sufficient sectors. Its negative measured-cold/full-warm/signed-gain lower bound and the failure of warm-pinch deficit monotonicity are compatible with this improvement. Neither is a negative physical Wu deficit.

The outstanding target is the sign in the remaining central fixed-$(2,16)$ complex full-rank region, with Gibbs equality. This append does not settle the original all-mode, all-sign, all-exponent or semigroup-time conjecture. Wu's proved crossing range and tracial case retain their original attribution.

### 461.6. Sources, portable replay and verification scope

This is a serial publication transcription of the supplied Codex research proof dated 9 December 2026, `proof.txt`, SHA-256 `9d3a7dac82c1fd90abef1036600470d951f2c004261fa696ef4c82c92b485e0a`. The fixed-odds reduction, improved complete cold cut and eight-sector certificate are `repo-derived`; the underlying problem, coefficient and one-qubit input are `literature-attested` to Wu v1. The entropy, compression and signed conditional reductions are inherited from §65 and restated above. The generator adapts the elementary arithmetic primitives of §65.10, whose source hash is `4cb402553e07631631aa4373486ec4206c93391e8dc8001f1c33b2b110f248c8`. No new external-literature novelty claim is made.

The editor used the repository's `theory-volume-template` writing instructions and the already supplied independent arithmetic verifier. It commissioned no new reviewer or oracle seat; independent implementation means the two arithmetic programs, not a claimed blind review consensus. Both programs were actually run for this delivery. Their unchanged source hashes are

| Program | SHA-256 |
| --- | --- |
| `occupation_certificate.py` | `910f992493f44f3f303c7929372b24b9fb16f93e0d11af4633063581b082656a` |
| `verify_certificate.py` | `0cda4649e1218fb4520a9602362859a38c7af2c25ec9adcc1b1378b4771a74f0` |

The leaf artifact SHA-256 is `d5794e7dc2a8011e48c758dbac83e4571c2def231ebda28d8b43216cc745ba47`. The two scripts, rational leaves, and receipts are in the [replay directory](../../wu-cubic-occupation-461). From that directory, with Python 3.9 or later, run

```sh
python3 -B occupation_certificate.py > certificate-output.replay.json
python3 -B verify_certificate.py > independent-verification.replay.json
cmp certificate-output.json certificate-output.replay.json
cmp independent-verification.json independent-verification.replay.json
```

The generator regenerates `certificate-leaves.json`; the verifier reads that file and the saved `certificate-output.json` beside its own source. Paths are resolved relative to the script, with no repository checkout, local absolute path, network, third-party package or build dependency. The saved manifest pins the manuscript, instructions and five certificate files. The analytic argument plus exact four-corner checks proves continuum sectors; neither finite sampling nor the receipts alone replace the analytic reductions. Historical certificates used for the outer exclusions were not rerun, and no Lean/kernel verification, frozen membership, official acceptance, repository ingestion or repository mutation is asserted.

[wb]: https://github.com/the-omega-institute/trureturing-source-theories/blob/a4e737ee70cc697a5e20bc185ddd421b4e92675c/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_WARM_OCCUPATION_BOUNDARIES.md
[iii]: https://github.com/the-omega-institute/trureturing-source-theories/blob/a4e737ee70cc697a5e20bc185ddd421b4e92675c/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md
[viii]: https://github.com/the-omega-institute/trureturing-source-theories/blob/a4e737ee70cc697a5e20bc185ddd421b4e92675c/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VIII.md

## 追加锚（本行以下为增补区）

## 462. Exact complex cold-block unitary orbit and a full matrix tube at cubic odds $(2,16)$

Theory · 9 December 2026

This section continues §§460–461 of [signed-transfer VIII][462-viii] at
Theory revision `22967a32c7237606910e58d86f7d4eba12d104c0`. It proves an
exact joint optimization of the **two directed cold traces**, and uses the
true cold pinching entropy to exclude the entire complex cold-block unitary
orbit of (460.5), together with a full matrix tube of explicit radius.
The densities in this application have **rank four**. The auxiliary
rotation cost has rank at most two; this does not restrict density rank.
The rank-at-most-three exclusions of [continuation III, §§124–135][462-iii]
are already available and are not new conclusions here.

The original model, conjecture, coefficient and one-qubit inequality are
Jinsong Wu's, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods
Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1][462-wu], Theorem 3.1,
Conjecture 3.14 and Remark 3.15, especially (3.54)–(3.55). The supplied
9 December 2026 original-source comparison identifies v1; no later version
or exhaustive external priority claim is used. The new statements concern
this fixed two-mode cubic system and do not settle the remaining central
window or Wu's general conjecture.

### 462.1. Physical normalization and the strict orbit and tube statements

Use ordinary trace, natural logarithms, and the cold-first occupation
basis $00,01,10,11$, indexed $0,1,2,3$. Put

$$
\begin{gathered}
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_c=e\otimes I=E_{02}+E_{13},\qquad J_w=Z\otimes e=E_{01}-E_{23},\\
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
D=d_{16}\otimes d_2=\frac{\operatorname{diag}(1,8,4096,32768)}{36873},\\
\gamma_t=\frac9{4(1+t^3)},\qquad \gamma=\gamma_{16}=\frac9{16388},\\
\alpha=\frac{255}{1456\log2}=\alpha_3^*(12\log2),\qquad
\alpha_w=\frac9{28\log2}=\alpha_3^*(3\log2),\qquad
\theta=\frac{71}{156},\quad 1-\theta=\frac{\alpha}{\alpha_w}=\frac{85}{156}.
\end{gathered}
\tag{462.1}
$$

Thus $(2,16)$ means the warm and cold **cube-root Gibbs odds**, with
physical fields $3\log2$ and $12\log2$. Both literal jumps, their CAR
signs, and their physical rates remain fixed throughout. For $S\succeq0$,

$$
E_t(S;J)=\gamma_t\left\{\operatorname{Tr}S(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^*)
-t\operatorname{Tr}(S^{1/3}JS^{2/3}J^*)\right\}.
\tag{462.2}
$$

Write $E_c=E_{16}(\,\cdot\,;J_c)$, $E_w=E_2(\,\cdot\,;J_w)$ and, for
a complex trace-one PSD density, define

$$
\begin{gathered}
\Delta(\rho)=E_c(\rho)+E_w(\rho)-\alpha D_{\rm rel}(\rho\Vert D),\qquad
D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log D,\\
q=\rho_{00}+\rho_{11},\qquad b=1-q,\qquad w=\rho_{00}+\rho_{22},\qquad
P=P_c\rho,\\
g(\rho)=E_w(\rho;Z\otimes e)-E_w(P;Z\otimes e).
\end{gathered}
\tag{462.3}
$$

Here $P_c$ deletes entries between different cold bits. The two energies
in $g$ use the same signed warm jump. Positive spectral powers and
$0\log0=0$ apply at singular ranks. The occupations $q,w$ are actual
diagonal masses in the named physical basis.

Take the integer root from (460.5), with the explicit raw-root scale

$$
Y_0=\begin{pmatrix}
184801&0&239400i&48000\\
0&369602&24000i&-478800i\\
-239400i&-24000i&2548816&0\\
48000&478800i&0&5097632
\end{pmatrix},\qquad R_0=\frac{Y_0}{160801},\qquad T_0=\operatorname{Tr}R_0^3.
\tag{462.4}
$$

**Theorem 462.1 (entire complex cold-block orbit).** For every
$U=\operatorname{diag}(U_0,U_1)$, where $U_0,U_1$ range independently over
all of $U(2)$ with arbitrary complex entries, the density
$\rho_U=UR_0^3U^*/T_0$ is faithful of rank four and satisfies

$$
\boxed{\Delta(\rho_U)>\frac1{40000}
+\frac{71}{156}E_w(\rho_U)+\frac{85}{156}g(\rho_U).}
\tag{462.5}
$$

**Theorem 462.2 (full matrix tube, including its boundary).** If
$R=R^*\in M_4(\mathbb C)$ and, for some such $U$,

$$
\|R-UR_0U^*\|_{\rm op}\le\frac1{1000000},
\tag{462.6}
$$

then $R$ is positive definite, $\rho=R^3/\operatorname{Tr}R^3$ is faithful
of rank four, and

$$
\boxed{\Delta(\rho)>\frac1{50000}
+\frac{71}{156}E_w(\rho)+\frac{85}{156}g(\rho).}
\tag{462.7}
$$

There is no warm occupation hypothesis in either theorem. The unitaries
act on states; they do not conjugate the generator or replace the signed
warm jump. The tube admits every Hermitian perturbation in the stated
operator-norm ball, including perturbations outside the block algebra.
Its radius is on the raw scale $R_0=Y_0/160801$, not a distance between
trace-one densities or between original source observables. Compactness
of $U(2)\times U(2)$ makes (462.6) equivalent to distance at most this
radius from the orbit. The closed tube has nonempty interior.

For the original nonzero PSD observable $X$, put $G=D^{1/6}$, $R=GXG$,
$T=\operatorname{Tr}R^3>0$ and $\rho=R^3/T$. In the notation of (461.6),
$K_J(X)=\{J^*J,X\}/2-J^*XJ$ and
$L=L_c+L_w$, with
$L_t=2K_{J_t}/(1+t^3)+2t^3K_{J_t^*}/(1+t^3)$. The exact transfer is

$$
\frac98\operatorname{Tr}[R^2GL(X)G]
-\alpha\{\operatorname{Tr}(R^3\log R^3)-T\log T-\operatorname{Tr}(R^3\log D)\}
=T\Delta(\rho).
\tag{462.8}
$$

Conversely $X=G^{-1}RG^{-1}$ realizes each root above and preserves rank.
Consequently the whole right sides of (462.5) and (462.7), including
their warm and signed-gain terms, are multiplied by $T$ for the original
homogeneous deficit. At $X=0$ that deficit is zero.

### 462.2. The true cold remainder and the inherited signed split

Define the true pinching entropy and binary cold Gibbs entropy by

$$
\begin{gathered}
H=S(P_c\rho)-S(\rho)
=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}(P_c\rho)\log(P_c\rho),\\
k(q)=q\log(4097q)+b\log\left(\frac{4097}{4096}b\right),\qquad
F(\rho)=E_c(\rho)-\alpha[k(q)+H].
\end{gathered}
\tag{462.9}
$$

The exact inherited conditional split (461.8) is

$$
\Delta(\rho)\ge F(\rho)+\theta E_w(\rho)+(1-\theta)g(\rho),
\qquad E_w(\rho)\ge0,\quad g(\rho)\ge0.
\tag{462.10}
$$

For completeness, write $P_c\rho=\operatorname{diag}(m_0\sigma_0,
m_1\sigma_1)$, where $m_0=q,m_1=b$, and omit zero-mass blocks.
The entropy chain rule gives $\Delta=F+C(P)+g$, with

$$
C(P)=\sum_{m_i>0}m_i
\{E_2(\sigma_i;e)-\alpha D_{\rm rel}(\sigma_i\Vert d_2)\}.
$$

Wu's one-qubit inequality gives $C(P)\ge\theta E_w(P)$. Joint trace
concavity of the mixed positive powers [Lieb][462-lieb] makes $E_t$
convex. Cold parity $Z\otimes I$ preserves $J_w$; averaging this parity
therefore gives $E_w(P)\le E_w(\rho)$ and $g\ge0$. Thus
$C(P)+g\ge\theta E_w(\rho)+(1-\theta)g$. Energy nonnegativity also follows
directly from

$$
E_t(S;J)=\gamma_t\sum_{i,k}(t x_i-x_k)^2(t x_i+x_k)|J_{ik}|^2,
$$

in an eigenbasis of $S^{1/3}$ with eigenvalues $x_i$. Support inclusion
$\rho\preceq2P_c\rho$ and continuity justify singular boundary cases.
This is the true entropy split, not the measured entropy relaxation in
§460. No monotonicity of the full deficit under warm pinching is assumed.

### 462.3. Exact simultaneous optimization of the two directed cold traces

Let $0\ne R\succeq0$, $T=\operatorname{Tr}R^3$, and, for $j=1,2$, set
$A_j=(R^j)_{00}$ and $B_j=(R^j)_{11}$ in $2\times2$ cold blocks. Write

$$
A_j=\frac{\operatorname{Tr}A_j}{2}I+a_j\cdot\sigma,\qquad
B_j=\frac{\operatorname{Tr}B_j}{2}I+b_j\cdot\sigma.
\tag{462.11}
$$

All Bloch vectors are real because the blocks are Hermitian. Explicitly,
$a=(\operatorname{Re}A_{01},-\operatorname{Im}A_{01},(A_{00}-A_{11})/2)$
in the usual Pauli convention. This parametrizes general complex Hermitian
blocks and places no real-matrix restriction on physical states.

Define the Gram determinants and joint cost invariants

$$
\begin{aligned}
c_a&=\|a_1\|^2\|a_2\|^2-(a_1\cdot a_2)^2\ge0,\\
c_b&=\|b_1\|^2\|b_2\|^2-(b_1\cdot b_2)^2\ge0,\\
N&=256^2\|a_2\|^2\|b_1\|^2+16^2\|a_1\|^2\|b_2\|^2
+8192(a_1\cdot a_2)(b_1\cdot b_2),\\
C_0&=128\operatorname{Tr}(A_2)\operatorname{Tr}(B_1)
+8\operatorname{Tr}(A_1)\operatorname{Tr}(B_2),\\
\mathcal U_*(R)&=\frac{C_0+2\sqrt{N+8192\sqrt{c_ac_b}}}{T}.
\end{aligned}
\tag{462.12}
$$

Here $N\ge0$ is a squared Frobenius norm. Every square root has its
nonnegative meaning, including degenerate cases.

**Lemma 462.3 (attained joint two-directed-trace formula).** Over all
$U=\operatorname{diag}(U_0,U_1)$, with arbitrary $U_0,U_1\in U(2)$,

$$
\max_U\frac{
256\operatorname{Tr}[(UR^2U^*)_{00}(URU^*)_{11}]
+16\operatorname{Tr}[(URU^*)_{00}(UR^2U^*)_{11}]}{T}
=\mathcal U_*(R).
\tag{462.13}
$$

This is the maximum of the sum with its two distinct coefficients, rather
than the sum of separately optimized traces.

*Proof.* The two $A$ Bloch vectors rotate by the same rotation under
$U_0$, and the two $B$ vectors by the same rotation under $U_1$. The
$SU(2)$ adjoint representation realizes every relative rotation in
$SO(3)$. Using $\operatorname{Tr}(AB)=\operatorname{Tr}A\operatorname{Tr}B/2
+2a\cdot b$, the numerator is $C_0+2\operatorname{Tr}(MO)$, up to
transposing the relative rotation, where

$$
M=256a_2b_1^{\mathsf T}+16a_1b_2^{\mathsf T},\qquad
\operatorname{rank}M\le2.
$$

Let $s_1,s_2$ be its two possibly nonzero singular values. The
singular-vector trace bound gives
$\operatorname{Tr}(MO)\le s_1+s_2$. To attain the bound, use the singular
vectors to align the two nonzero directions; choose the sign on the null
direction to make the attaining orthogonal matrix have determinant $+1$.
This costs nothing in the trace. Hence the maximum over $SO(3)$ is exactly
$s_1+s_2$, and it is physically attained by qubit unitaries.

Direct expansion gives $s_1^2+s_2^2=\|M\|_F^2=N$. For independent vector
pairs, the two-column factorization of $M$ and the two-by-two
Cauchy–Binet formula give
$s_1s_2=256\cdot16\sqrt{c_ac_b}$. If a pair is dependent, both sides
vanish, or equivalently the identity follows by continuity. Therefore

$$
s_1+s_2=\sqrt{N+8192\sqrt{c_ac_b}}.
$$

This proves (462.12)–(462.13), including degeneracies and every density
rank. The null singular direction ensures that no nonphysical reflection
has been substituted for a qubit unitary. $\square$

**Lemma 462.4 (exact cold-orbit minimum).** For $\rho=R^3/T$, put

$$
F_*(R)=\gamma[1+4095q-\mathcal U_*(R)]
-\alpha[k(q)+S(P_c\rho)-S(\rho)].
\tag{462.14}
$$

Then $F_*(R)=\min_U F(U\rho U^*)$, with the minimum attained. Every
member of this orbit satisfies

$$
\Delta(U\rho U^*)\ge F_*(R)+\frac{71}{156}E_w(U\rho U^*)
+\frac{85}{156}g(U\rho U^*).
\tag{462.15}
$$

*Proof.* Expansion of the literal $J_c=e\otimes I$ gives

$$
E_c(\rho)=\gamma\left[4096q+b
-\frac{256\operatorname{Tr}(A_2B_1)+16\operatorname{Tr}(A_1B_2)}{T}\right].
$$

The occupation $q$, the joint spectrum, and the spectra of the two actual
diagonal blocks of $\rho$ are invariant under cold-block conjugation.
Thus $k(q)$ and the true entropy $H$ are invariant. Lemma 462.3 minimizes
the energy exactly, and (462.10) supplies the rest. $\square$

All four compression matrices in these formulas come from **one** root
$R$. The exact attainment statement does not optimize independently
chosen, possibly incompatible spectral or marginal data. It uses the
actual common physical eigenframe and the whole complex unitary group.

### 462.4. Exact seed constants and proof of the entire-orbit bound

Deleting just the disjoint Hermitian pairs $(03)$ and $(12)$ from $Y_0$
leaves two warm-labeled blocks $S$ and $2ZSZ$, where
$S=\left(\begin{smallmatrix}184801&239400i\\-239400i&2548816\end{smallmatrix}\right)$.
Its trace and determinant are $17\cdot160801$ and $16\cdot160801^2$.
The resulting four eigenvalues are $160801(1,2,16,32)$. The deleted
matrix has operator norm $48000$, so Weyl's inequality gives

$$
\frac{112801}{160801}I\preceq R_0
\preceq\left(32+\frac{48000}{160801}\right)I.
\tag{462.16}
$$

In particular every orbit member is faithful of density rank four.
Also $\operatorname{Im}(Y_{02}Y_{21}Y_{13}Y_{30})
=-132047677440000000000\ne0$, so diagonal occupation rephasing cannot
make this seed real. Arbitrary complex block unitaries are allowed
regardless of this additional property.

Exact cubing and rational polynomial energy evaluation give

$$
\begin{gathered}
T_0=\frac{153353046841223732073}{4157825282402401},\qquad
q_0=\frac{175182682876154401}{17039227426802636897},\qquad
w_0=\frac{17050355815922636897}{153353046841223732073},\\
E_c(\rho_0)=\frac{86704665651942570000}{4106453809859435492177},\qquad
E_w(\rho_0)=\frac{3462933600000000}{17039227426802636897},\qquad
\rho_0=R_0^3/T_0.
\end{gathered}
\tag{462.17}
$$

For the invariants of (462.12), the exact replay records

$$
\begin{gathered}
c_a=\frac{4791465214058802545280000000000}{17287511078984605626766090564801},\qquad
c_b=\frac{428921425484987604664320000000000}{17287511078984605626766090564801},\\
N=\frac{3542267929096154468096452484178968641536}{17287511078984605626766090564801},\qquad
C_0=\frac{595767562121739517440}{4157825282402401}.
\end{gathered}
\tag{462.18}
$$

Both Gram determinants are positive, so the auxiliary rotation cost in
this fixture has rank exactly two. The density still has rank four.

The following endpoints are exact rationals displayed as decimals with
denominator $10^{12}$; they are outward enclosures, not floating-point
sign tests. Here $F_{\rm sep}$ replaces the joint maximum by
$[C_0+512\|a_2\|\|b_1\|+32\|a_1\|\|b_2\|]/T_0$.

| Quantity at the seed | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| Exact orbit minimum $F_*(R_0)$ | 0.000026200415 | 0.000026200416 |
| Separate-rearrangement bound $F_{\rm sep}$ | 0.000025058431 | 0.000025058432 |
| Actual cold remainder $F(\rho_0)$ | 0.000029832258 | 0.000029832259 |
| Joint directed-trace maximum $\mathcal U_*(R_0)$ | 4.661190152059 | 4.661190152060 |
| Separate directed-trace upper bound | 4.663269578228 | 4.663269578229 |
| True cold pinching entropy $H$ | 0.054975723199 | 0.054975723200 |
| Binary cold Gibbs entropy $k(q_0)$ | 0.028470778355 | 0.028470778356 |
| Actual signed warm gain $g(\rho_0)$ | 0.000113194808 | 0.000113194809 |
| Right side of (462.15) at $\rho_0$ | 0.000180374152 | 0.000180374153 |
| Actual original deficit $\Delta(\rho_0)$ | 0.000184190729 | 0.000184190730 |
| §460 measured/full-warm/signed-gain bound $B_E$ | −0.001058349180 | −0.001058349179 |
| Measured entropy excess $h(q_0)-I_{q_0}(v)-H$ | 0.001650139462 | 0.001650139463 |
| Physical cold marginal least eigenvalue $s$ | 0.000336643783 | 0.000336643784 |
| True-marginal displacement $s-(\lambda_3+\lambda_4)$ | 0.000093097339 | 0.000093097340 |
| Descending joint-root ratio $r$ | 1.999993915213 | 1.999993915214 |
| Descending joint-root ratio $c$ | 0.124959234492 | 0.124959234493 |
| Descending low-root ratio $d/c$ | 0.498160249409 | 0.498160249410 |

In the displacement row $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4$
are the descending joint density eigenvalues. The quantity $I_q(v)$ and
$v=\|(\sqrt\rho)_{01}\|_{\rm HS}^2$ are exactly those of §460.

In particular $F_*(R_0)>1/40000$ and
$F_*(R_0)-F_{\rm sep}>1/1000000$. Lemma 462.4 now proves Theorem 462.1
for **every** $U_0,U_1\in U(2)$, retaining the physical $E_w$ and signed
$g$ of each orbit member. No sampling is used to exhaust the unitary
group. The measured certificate remains below $-1/1000$ at this same
positive-deficit seed; its negative value is not a negative Wu deficit.
Keeping the actual pinching entropy makes a material difference here.

### 462.5. Uniform full matrix thickening and proof of Theorem 462.2

Set

$$
f(R)=\operatorname{Tr}(R^3)F\left(\frac{R^3}{\operatorname{Tr}R^3}\right),
\qquad \varepsilon=\frac1{1000000},\qquad m=\frac7{10},\quad M=33.
$$

Fix any $S_0=UR_0U^*$ and write $R(u)=S_0+uW$, $0\le u\le1$,
with $W=W^*$ and $\|W\|_{\rm op}\le\varepsilon$. Equation (462.16) and
the exact comparisons

$$
\frac{112801}{160801}-\varepsilon>\frac7{10},\qquad
32+\frac{48000}{160801}+\varepsilon<33
$$

put every $R(u)$ in $[mI,MI]$. Thus the entire segment is faithful.
The case $W=0$ follows already from Theorem 462.1; assume $W\ne0$ in
the strict differential estimates below.
Let $A=R(u)^3$, $P=P_cA$, $T=\operatorname{Tr}A$,
$Q=\operatorname{Tr}(\Pi_0A)$, where $\Pi_0=\operatorname{diag}(1,1,0,0)$,
and let $dA$ denote differentiation in direction $W$.
The cube product rule and the unhalved trace norm give

$$
\|dA\|_1\le3M^2\|W\|_1\le12M^2\|W\|_{\rm op}
=13068\|W\|_{\rm op},\qquad
|dQ|\le6M^2\|W\|_{\rm op}=6534\|W\|_{\rm op}.
\tag{462.19}
$$

The second estimate uses $\|dA\|_{\rm op}\le3M^2\|W\|_{\rm op}$ and
$\operatorname{rank}\Pi_0=2$; it applies also to the high block mass.
Both $T_0$ and $Q_0=T_0q_0$ are invariant under the whole orbit.
Exact rational comparisons give

$$
36000<T_0<37000,\qquad
\frac{Q_0-6534\varepsilon}{T_0+13068\varepsilon}>\frac1{100},\qquad
\frac{Q_0+6534\varepsilon}{T_0-13068\varepsilon}<\frac{11}{1000}.
\tag{462.20}
$$

Consequently $1/100<q=Q/T<11/1000$ along every such segment.
The homogeneous entropy part of $f$ is

$$
K(A)=Tk(q)+\operatorname{Tr}(A\log A)-\operatorname{Tr}(P\log P).
$$

Trace differentiation of $x\log x$, and self-adjointness of the
pinching map, give

$$
d[\operatorname{Tr}(A\log A)-\operatorname{Tr}(P\log P)]
=\operatorname{Tr}[(\log A-\log P)dA].
$$

The identity terms cancel. Since $m^3I\preceq A,P\preceq M^3I$, both
logarithms lie in the same operator interval
$[3\log m\,I,3\log M\,I]$, whence

$$
\|\log A-\log P\|_{\rm op}\le3\log(M/m)<12.
\tag{462.21}
$$

This bound requires no commutativity of $A$ and $P$. The other
differential is exactly

$$
d[Tk(q)]=\operatorname{Tr}\left[
\left\{\log(4097q)\Pi_0+
\log\left(\frac{4097}{4096}(1-q)\right)\Pi_1\right\}dA\right],
\qquad \Pi_1=I-\Pi_0.
$$

On the interval in (462.20), the operator in braces has norm less than
$4$. Explicit endpoint comparisons used by the replay are
$\log(4097\cdot11/1000)<4$ and
$\log(4097\cdot989/(4096\cdot1000))>-4$; the first coefficient is
positive and the second negative throughout this interval. Together
with (462.19)–(462.21), this proves

$$
|dK|<16\cdot13068\|W\|_{\rm op}.
\tag{462.22}
$$

The raw cold energy is

$$
\mathcal E_c^{\rm raw}(R)=\gamma\{
\operatorname{Tr}[R^3(4096\Pi_0+\Pi_1)]
-256\operatorname{Tr}(R^2J_cRJ_c^*)
-16\operatorname{Tr}(RJ_cR^2J_c^*)\}.
$$

The affine cubic differential is bounded by
$4096\cdot13068\|W\|_{\rm op}$. Each mixed cubic trace has three
product-rule terms. Cyclically moving $W$ to the front and using
$\|J_c\|_{\rm op}=1$, $\|R\|_{\rm op}\le M$ and
$|\operatorname{Tr}(WB)|\le\|W\|_1\|B\|_{\rm op}$ bounds its differential
by $3M^2\|W\|_1\le13068\|W\|_{\rm op}$, before its respective
coefficient $256$ or $16$. Thus, since $\alpha<253/1000$,

$$
\begin{aligned}
|df|&<\left[\gamma(4096+256+16)+\frac{253}{1000}\,16\right]
13068\|W\|_{\rm op}\\
&=\frac{43145073576}{512125}\|W\|_{\rm op}
<85000\|W\|_{\rm op}.
\end{aligned}
\tag{462.23}
$$

The orbit proof gives $f(S_0)>T_0/40000$ uniformly in $U$. Integrating
(462.23) and using $|T-T_0|\le13068\varepsilon$ leaves the explicit
strict raw margin

$$
\begin{aligned}
\frac{T_0}{40000}-85000\varepsilon
-\frac{T_0+13068\varepsilon}{50000}
&=\frac{5166862481408734583418433}{51972816030030012500000000}>0.
\end{aligned}
\tag{462.24}
$$

It follows that $f(R)>T/50000$, hence $F(R^3/T)>1/50000$.
Applying (462.10) to this same physical density proves (462.7).
Positivity and rank four were established on the whole segment, including
the closed tube boundary. This proves Theorem 462.2. $\square$

### 462.6. Relation to the actual central window

The outer box inherited from (461.19) is

$$
\frac3{25000}<q<\frac{2724999}{50000000},\qquad
\frac{39}{500}<w<\frac{149}{1000},
\tag{462.25}
$$

after removing the eight nested warm sectors of Theorem 461.1 and every
other applicable published exclusion. It is only an outer bound. The
physical Gibbs state lies inside it, with $q(D)=1/4097$, $w(D)=1/9$ and
$\Delta(D)=0$, so uniform strict positivity on the entire box would be
false. The inherited descending joint cube roots, divided by the second
root, have the necessary form $(r,1,c,d)$ with

$$
\frac{49}{25}<r<\frac{51}{25},\qquad
\frac7{100}<c<\frac15,\qquad \frac4{25}<\frac dc<\frac{41}{50}.
$$

The replay checks (462.25), the applicable nested warm intervals from
§461, these full-rank root constraints, the true physical cold-marginal
cuts, and the signed energy cut at the same seed. In particular its
physical marginal eigenvalue satisfies
$\max\{1/32768,(3q_0/4)^3\}<s<\min\{23/1000,q_0\}$ and
$E_w(\rho_0)<\alpha h(s)/\theta$, and its largest joint eigenvalue is
less than $1-10^{-6}$. The actual marginal coherence is
$\rho_{02}-\rho_{13}$ in this signed gauge, not an independently chosen
parameter. The seed is outside the uniform $q\ge1/25$ and parabolic
$z\le(q-1/4097)^2/100$ strips of [§163][462-iii]: it has $q_0<1/25$
and $z=s-(\lambda_3+\lambda_4)>0.000093097339$.

The strict central occupation and root conditions persist in a
neighborhood of the identity on the orbit, and in a neighborhood of the
seed in the full tube. Thus the new excluded set has a nonempty continuous
intersection with the central range. No assertion is made that every
individual orbit member escaped all historical sufficient conditions.
The seed's positive sign was already proved in §460; the new results are
the exact **whole orbit** minimum and its **uniform full matrix tube**.
The sharp compression and true-marginal results of §§153–175, conditional
measurement results of §§178–186, and local full-complex Gibbs/root-orbit
results of [§§402–406][462-vi] retain their stated hypotheses.

### 462.7. Exact replay, helper reuse, citations and verification scope

This manuscript transcribes the supplied 9 December 2026 research proof
`../wu/proof.txt`, SHA-256
`ba53e806ee688050516b17bc715cb8a996f5009b1002790a26a663e9adc609ba`,
and its exact certificate. The supplied original replay has SHA-256
`072fcfa22c150536ee55da3356dfd47cb8b226ffda860ec0249f4e10e0a05aee`;
the supplied original receipt has SHA-256
`a3222ed7c4e023d1dc4c4632de400fdd5a206ddca3b133bb9c5e9ef7ddaecc63`.
The simultaneous rotation formula and its quantitative orbit and tube
applications are deductions in this research line. Pauli parametrization,
singular-value optimization, Weyl bounds and trace differentiation are
classical tools, without an external priority claim for those methods.

The [replay directory](../../wu-cubic-orbit-462) contains the new
certificate and the arithmetic helper used in §460. The helper has
SHA-256 `77a147ca34ec7a792254c4a6b8381fad43a9c1f3f5b7b000f5aa65a928a64886`.
Run the following commands from that directory.

```sh
python3 -B compression_orbit_replay.py --arithmetic-module exact_pinching_obstruction.py > compression-orbit-receipt.replay.json
cmp compression-orbit-receipt.json compression-orbit-receipt.replay.json
```

The finite certificate uses Gaussian-rational matrices and exact Newton
characteristic polynomials. Rational Sturm isolation proves four simple
roots in $(0,1)$ for each analyzed matrix, one per disjoint interval,
with fewer than 2000 subdivision nodes and 195 further bisections per
isolated root. Spectral projectors enclose positive powers using outward
rectangular complex intervals on the integer grid $10^{-70}$, with all
divisors certified nonzero. Integer square and cube roots enclose scalar
powers. For logarithms, power-of-two reduction precedes a 90-term positive
atanh series with remainder bounded above by
$2z^{181}/[181(1-z^2)]$. All displayed signs and tube constants use rational
endpoint comparisons; floating point is not used for sign admission.

The two literal signed energies are also computed independently by exact
cubic polynomials in $Y_0$ and checked against spectral-power evaluation.
The entropies use the joint spectrum and spectra of the **actual** cold
blocks. The old measured bound is only a negative regression check, never
a purported negative original deficit. The analytic proofs above establish
the continuum orbit maximum and tube; a finite receipt alone does not.

Wu supplies the original model, normalization, proposed coefficient and
one-mode input. The conditional split comes from §461.

[462-wu]: https://arxiv.org/html/2610.33686v1
[462-lieb]: https://doi.org/10.1016/0001-8708(73)90011-9
[462-viii]: https://github.com/the-omega-institute/trureturing-source-theories/blob/22967a32c7237606910e58d86f7d4eba12d104c0/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VIII.md
[462-iii]: https://github.com/the-omega-institute/trureturing-source-theories/blob/22967a32c7237606910e58d86f7d4eba12d104c0/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md
[462-vi]: https://github.com/the-omega-institute/trureturing-source-theories/blob/22967a32c7237606910e58d86f7d4eba12d104c0/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VI.md

## 追加锚（本行以下为增补区）

## 463. Two independent compression parameters at cubic odds $(2,16)$

Use the cold-first occupation basis, physical CAR jumps, normalized
deficit $\Delta$, and signed warm gain $g$ from (462.1)–(462.3).
The exponent and generator are those of the cubic instance of Wu's
Conjecture 3.14 and (3.54)–(3.55). [Original source](https://arxiv.org/html/2610.33686v1#S3.E54)

**Theorem 463.1 (A complex orbit rectangle and its full Hermitian tube).**
Set $(a,b,d)=(184801,2548816,239400)/160801$ and

$$
 R(t,l)=
 \begin{pmatrix}
 a&0&id&t\\
 0&la&it/2&-ild\\
 -id&-it/2&b&0\\
 t&ild&0&lb
 \end{pmatrix},\qquad
 (t,l)\in[1/5,3/5]\times[99/50,101/50].
$$

Take any complex $U_0,U_1\in U(2)$ and put
$U=\operatorname{diag}(U_0,U_1)$. For every Hermitian $R$ with
$\|R-UR(t,l)U^*\|_{\mathrm{op}}\le10^{-6}$, $R$ is positive definite,
$\rho=R^3/\operatorname{Tr}R^3$ is faithful, and

$$
 \Delta(\rho)>
 \frac1{100000}
 +\frac{71}{156}E_w(\rho)+\frac{85}{156}g(\rho).
$$

Equation (462.8) transfers this bound to the original observable
$X=D^{-1/6}RD^{-1/6}$ with multiplier $\operatorname{Tr}R^3$.

*Proof.* The spectrum at $t=0$ is $1,16,l,16l$, since
$a+b=17$ and $ab-d^2=16$. The coupling has norm $t$.
Weyl's inequality places the whole tube in the operator interval
$[I/3,33I]$. For a raw root $S$ on this domain put $A=S^3$,
$T=\operatorname{Tr}A$, $Q=\operatorname{Tr}(\Pi_0 A)$ and $q=Q/T$.
Define the homogeneous remainder

$$
 K(A)=T k(q)+\operatorname{Tr}(A\log A)-
       \operatorname{Tr}[(P_c A)\log(P_c A)],\qquad
 f(S)=T E_c(A/T)-\alpha K(A).
$$

The signed split (462.10) gives the desired bound from $f(S)>T/100000$.
The expanded cube gives the orbit masses, independent of $U$,

$$
 \begin{aligned}
 Q&=(1+l^3)[a^3+(2a+b)d^2]+t^2[(2a+lb)+(2la+b)/4],\\
 T&=4097(1+l^3)+3t^2[(a+lb)+(la+b)/4].
 \end{aligned}
$$

All terms increase in both parameters, so the two coordinate corners
enclose each mass. In particular $T>35000$ and
$9/1000<q<3/250$. The replay checks these comparisons by exact rational
arithmetic.

At each grid vertex, $K(A)$ is independent of $U$. Lemmas 462.3
and 462.4 minimize $f(UR(t,l)U^*)$ by subtracting the attained
maximum of the two weighted cold traces for the **same** relative
$SO(3)$ rotation. In the notation of (462.12)–(462.15), the
contribution beyond the scalar block-trace terms is
$2\sqrt{N+8192\sqrt{C_a C_b}}$, with $C_a,C_b$ the two Bloch Gram
determinants. The rank at most two of the cross matrix allows a
determinant-one optimizer, and the $SU(2)$ adjoint action realizes it.
The replay computes these invariants by cubing and squaring the one
Gaussian rational root. It uses Sturm isolation of the four root
eigenvalues $r_i$ and the exact quadratic spectra $p_j$ of
the two blocks of $P_c A$. The true entropy contribution from
pinching has raw value $3\sum_i r_i^3\log r_i-\sum_j p_j\log p_j$.
Integer interval arithmetic rounds outwards when enclosing radicals
and logarithms. On all 861 grid vertices the certified lower bound
for $\min_U(f(UR(t,l)U^*)-T/100000)$ exceeds $171/500$.
The meshes are $1/100$ and $1/500$ in $t$ and $l$.

For the interpolation, fix $U$ and let $W$ be one coordinate
derivative of the affine root $S=UR(t,l)U^*$. The function $K(A)$
is convex. The term $T k(q)$ is a binary relative entropy
perspective, and the remaining term is the joint convex relative
entropy $D_{\mathrm{rel}}(A\Vert P_c A)$ of equal-trace matrices.
The gradient is

$$
 \nabla K=\log(4097q)\Pi_0+
     \log\!\left(\frac{4097}{4096}(1-q)\right)\Pi_1+\log A-\log(P_c A).
$$

The population part has operator norm less than $4$. The logarithms
lie in the same operator interval of width $3\log99<14$, giving
$\|\nabla K\|_{\mathrm{op}}<18$. By the product rule,
$\|(S^3)''\|_1\le6\cdot33\|W\|_{\mathrm{HS}}^2$ and
$T''=6\operatorname{Tr}(SW^2)\ge0$. The nonnegative Hessian of
$K$ in $A$ and the gradient bound give an upper curvature of
$18\cdot6\cdot33\|W\|_{\mathrm{HS}}^2$ for $-K(S^3)$.
The field term and each of the two mixed cold cubics obey the
same product-rule bound on the second derivative before their
respective coefficients. The two mixed cubics use jumps of norm one.
With $\alpha<253/1000$, the upper curvature of $f(S)-T/100000$
is at most

$$
 6\cdot33[\gamma(4096+256+16)+18(253/1000)]\|W\|_{\mathrm{HS}}^2.
$$

Since the two squared Hilbert–Schmidt norms are $5/2$ and $257$,
we may use upper curvatures $3500$ and $360000$. For second
derivative bounded above by $C$, the linear interpolation lower
bound on an interval of length $\delta$ loses at most $C\delta^2/8$,
by concavity after subtracting a quadratic. Apply it in each
coordinate for the same fixed $U$. All four vertex bounds hold
uniformly over $U$, so the raw surplus in the whole rectangle is
greater than

$$
 \frac{171}{500}-\frac{3500}{8\cdot100^2}-\frac{360000}{8\cdot500^2}
 =\frac{473}{4000}>\frac{11}{100}.
$$

For the tube take an additive Hermitian direction $W$ with
$\|W\|_{\mathrm{op}}\le10^{-6}$. The estimates in (462.19) give
$|T'|\le13068\|W\|_{\mathrm{op}}$ and
$|Q'|\le6534\|W\|_{\mathrm{op}}$ along the segment.
Since $T>35000$ at the center, $q$ changes by less than $1/1000$.
The resulting interval $1/125<q<13/1000$ still bounds the
population gradient by $4$. For the upper endpoint use
$\sum_{j=0}^{10}4^j/j!>4097\cdot13/1000$. The product rule
and the entropy-gradient bound imply

$$
 \left|(f-T/100000)'\right|\le
 13068[\gamma(4096+256+16)+18(253/1000)+1/100000]\|W\|_{\mathrm{op}}
 \le92000\|W\|_{\mathrm{op}} .
$$

The full closed tube loses at most $92/1000$, which is smaller
than the established raw surplus. This gives the claimed deficit
via (462.10). $\square$

**Proposition 463.2 (Two invariant parameters and a new central point).**
The two-parameter family of densities in Theorem 463.1 has two
locally independent invariants under cold-block conjugation.
At $t=1/2,\ l=101/50$ and $U=I$, the density lies in the full-rank
central box of §461, beyond the closed tube of Theorem 462.2.

*Proof.* Its population $q$ and normalized root invariant
$\phi=\operatorname{Tr}R^2/(\operatorname{Tr}R)^2$ are invariant
under both cold-block unitaries and scalar rescaling of the root.
Here $\phi=[257(1+l^2)+(5/2)t^2]/[289(1+l)^2]$. The replay checks
that the exact rational Jacobian of $(q,\phi)$ is nonzero at the
stated point and hence also at neighboring interior points.

The physical cold mass is $474835533562/45473597224889$ at the
fixture. It strictly exceeds
$(T_0 q_0+6534\cdot10^{-6})/(T_0-13068\cdot10^{-6})$, the upper
enclosure for all of the old tube from (462.19).
The replay checks the true physical marginal eigenvalues, both
occupations, and the three joint root ratios in the applicable
central window. It uses the actual cold coherence $\rho_{02}-\rho_{13}$.
The original signed warm jump and true entropy give
$0.000312000489<g<0.000312000490$ and
$0.000515486967<\Delta<0.000515486968$.
The product of root entries around $0,2,1,3,0$ has nonzero imaginary
part, invariant under diagonal rephasing. $\square$

### Exact replay for §463

The replay implements Gaussian rational invariants, Newton identities
and rational Sturm sequences. It encloses scalar logs with sixty terms
of the atanh series after reduction to $[1,2]$, with a geometric tail
bound. It needs only the Python standard library and can be run with
<code>python3 -B replay.py</code>. [Exact replay](../../wu-cubic-orbit-463/replay.py)

The continuum estimate and tube use the original entropy, the fixed
signed CAR generators and the joint directed-trace formula of §462.
The new region concerns these fixed odds and the cubic exponent.

## 追加锚（本行以下为增补区）

## 464. Independent crossed amplitudes and all relative phases at cubic odds $(2,16)$

Use the original normalized deficit, literal CAR jumps and actual signed
warm gain of §462, at the physical parameters of Theorem 463.1.
[Wu, arXiv:2610.33686v1, Conjecture 3.14 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

**Theorem 464.1 (Uniform phase comparison for independent crossed amplitudes).**
Set $(a,b,d)=(184801,2548816,239400)/160801$ and take

$$
 R=R(x,y,\phi)=
 \begin{pmatrix}
 a&0&id&x\\
 0&2a&ye^{i\phi}&-2id\\
 -id&ye^{-i\phi}&b&0\\
 x&2id&0&2b
 \end{pmatrix},
 \qquad (x,y)\in[2/5,3/5]^2,\quad \phi\in\mathbb R .
$$

For arbitrary complex $U_0,U_1\in U(2)$ put
$U=\operatorname{diag}(U_0,U_1)$ and $T=\operatorname{Tr}R^3$.
Then $R$ is positive definite, and the physical density
$\rho=UR^3U^*/T$ satisfies

$$
 \Delta(\rho)>
 \frac1{100000}+\frac{5xy}{2T}(1+\cos\phi)
      +\frac{71}{156} E_w(\rho)+\frac{85}{156}g(\rho).
$$

Equation (462.8) gives the homogeneous statement for the actual
positive observable $D^{-1/6}URU^*D^{-1/6}$.

*Proof.* The unperturbed eigenvalues at $x=y=0$ are $1,2,16,32$.
The crossed perturbation has norm $\max(x,y)\le3/5$.
Thus $I/3\prec R\prec33I$ and its two largest eigenvalues exceed
$15,31$, respectively. Put $Q=\operatorname{Tr}\Pi_0 R^3$ and
$c=\cos\phi$. The exact mass formulas

$$
 Q=9[a^3+(2a+b)d^2]+34x^2+(4a+b)y^2,\qquad
 T=9\cdot4097+3[(a+2b)x^2+(2a+b)y^2]
$$

are independent of $c$. Write $K(A)$ for the homogeneous entropy
from the proof of Theorem 463.1, with $A=R^3$. The joint directed
trace maximum $J_*$ from (462.12)–(462.15) gives the lowest cold
remainder over the complete orbit,

$$
 f_*(R)=\gamma(4096Q+T-Q-J_*)-\alpha K(R^3).
$$

The signed conditional split (462.10) transfers a bound on
$f_*/T$ to the actual normalized deficit.

We first prove $\partial_c f_*>(5/2)xy$ on $-1\le c\le1$.
Let $r_i$ be the four root eigenvalues. The first three traces
$\operatorname{Tr}R^j$ for $1\le j\le3$ are constant in $c$, and

$$
 \det R=1024-2ab(x^2+y^2)+x^2y^2-4d^2xyc .
$$

With $U_{\mathrm{ent}}=\operatorname{Tr}(R^3\log R^3)$,
differentiating the characteristic roots gives
$\partial_c U_{\mathrm{ent}}=4d^2xy\,h'[r_1,r_2,r_3,r_4]$
for $h(r)=3r^3\log r$. Repeated nodes use the continuous divided
difference. The integral of $r^2\log r$ for this divided
difference gives

$$
 \partial_c U_{\mathrm{ent}}
 =36d^2xy\int_0^\infty\frac{t^2}{\prod_i(t+r_i)}\,dt
 <\frac{243}{64}xy .
$$

Indeed the third divided difference of $r^2/(r+t)$ comes from
$t^2/(r+t)$ after subtracting a linear polynomial. Applying the
integral formula for $\log r$ gives the displayed identity.
The integrand is bounded by $1/[(t+15)(t+31)]$, whose integral
is $\log(31/15)/16<3/64$. Use $d<3/2$.

For $V_{\mathrm{ent}}=\operatorname{Tr}[(P_c R^3)\log(P_cR^3)]$,
the off-diagonal entry of the low cold block of $R^3$ is
$id[(17+2a)y e^{-i\phi}+2(a+34)x]$. Both diagonal entries are
constant in $c$. The derivative of its squared modulus is
$2d^2(17+2a)2(a+34)xy$. Its contribution to
$\partial_cV_{\mathrm{ent}}$ is that derivative multiplied by
$(\log p_+-\log p_-)/(p_+-p_-)\ge2/Q$, for the two block
eigenvalues $p_\pm$. The other cold block has nonnegative
contribution, from off-diagonal entry
$-id[(17+2b)x+2(b+34)y e^{-i\phi}]$. Using $Q<400$,
$a>1$, and $d>7/5$ gives
$\partial_c V_{\mathrm{ent}}>(6517/250)xy$.

For the derivative of the cold trace maximum, put
$A_c=y^2+4x^2+4xyc$, $B_c=x^2+4y^2+4xyc$, and

$$
 u_A=\tfrac32(a^2+d^2)-(x^2-y^2)/2,\qquad
 u_B=\tfrac32(b^2+d^2)+(x^2-y^2)/2.
$$

The $z$ components of the Bloch vectors of the two blocks of
$R^2$ are $-u_A,-u_B$ and their squared transverse lengths are
$d^2 A_c,d^2 B_c$. The $R$ block Bloch components are
$a_z=-a/2,b_z=-b/2$ on the $z$ axis. In the notation of §462,
$J_*=\mathrm{const}+2\sqrt{N+8192\sqrt{C_aC_b}}$, with
$C_a=a_z^2d^2 A_c$ and $C_b=b_z^2d^2 B_c$. The square root is
at least $256u_A|b_z|+16|a_z|u_B>10000$. The two squared
transverse lengths are positive, and $1/16\le A_c/B_c\le16$.
For the upper ratio, $16B_c-A_c$ is minimized at $c=-1$,
where dividing by $y^2$ gives $3(2x/y-3)(2x/y-7)\ge0$.
Exchanging the amplitudes gives the lower ratio. Thus

$$
 \begin{aligned}
 N'&=4d^2xy(256^2 b_z^2+16^2 a_z^2)
          <9xy[256^2\cdot64+16^2(9/25)],\\
 (\sqrt{C_aC_b})'&=
    2|a_zb_z|d^2xy\,\frac{A_c+B_c}{\sqrt{A_cB_c}}
    \le 2(3/5)8(9/4)(17/4)xy .
 \end{aligned}
$$

Dividing the combined derivative by the square-root lower
bound gives $0\le\partial_cJ_*<(60158736/15625)xy$.
Since $\alpha>1/4$ and
$\partial_c(V_{\mathrm{ent}}-U_{\mathrm{ent}})>0$,
the three estimates imply

$$
 \partial_cf_*>
 \left[\frac{6517/250-243/64}{4}
          -\frac9{16388}\frac{60158736}{15625}\right]xy
 >\frac52 xy .
$$

All phase-dependent terms in this calculation depend only on
$c$. Integrating gives
$f_*(x,y,\phi)\ge f_*(x,y,\pi)+(5/2)xy(1+c)$.

At the worst phase $\phi=\pi$, the exact replay verifies
$f_*-T/100000>1/3$ at each of the 441 vertices of the square
grid of step $1/100$. The replay evaluates the actual block
entropies, four root eigenvalues via rational Sturm isolation,
and the same joint rotation maximum at each vertex. To pass to
the closed cells, fix any $U$ and use the curvature argument of
§463 for the affine amplitude directions. The exact mass
formulas give $36000<T<38000$, $9/1000<q<3/250$ for $q=Q/T$,
and $\|\nabla K\|_{\mathrm{op}}<18$ as in §463. Each squared
Hilbert–Schmidt direction norm is $2$. The same coefficient
$6\cdot33[\gamma(4096+256+16)+18(253/1000)]$ per squared norm
therefore gives upper curvature less than $2800$ in each
direction for the difference with $T/100000$. Two successive
chord comparisons cost at most
$2\cdot2800/(8\cdot100^2)=7/100$. Each fixed $U$ obeys the
vertex lower bound, so the bound transfers to the orbit
minimum, giving $f_*(x,y,\pi)-T/100000>79/300$.
The phase comparison and (462.10) now give the assertion.
$\square$

**Proposition 464.2 (Independent invariants beyond the previous tube).**
The two squared compression gaps of $R^2$ and the root determinant
give three locally independent density invariants of the family.
Its trace-51 roots have operator-norm distance greater than
$1/200$ from the trace-51 rescalings of the complete §463 orbit.

*Proof.* The gaps are $4(u_A^2+d^2 A_c)$ and
$4(u_B^2+d^2 B_c)$. Together with the determinant above,
their rational Jacobian is nonzero at
$(x,y,c)=(1/2,11/20,3/5)$, as evaluated by the replay.
Here $c$ has nonzero derivative in the phase variable.
The root has trace $51$, so it is recovered from the
density as $51\rho^{1/3}/\operatorname{Tr}\rho^{1/3}$ in the
chosen block coordinates.

The two crossed off-diagonal amplitudes are the norms of the
two compressions of the cold off-diagonal block to opposite
low and high eigenprojections of the diagonal blocks.
In the older trace-51 roots the amplitudes have ratio two,
and their cold off-diagonal block norm is below four.
In this family $2y-x\ge1/5$. If the root distance were at
most $\delta\le1/200$, the norm differences of corresponding
low or high projections would be less than $2\delta$ on the
first block and $\delta/7$ on the second, by the gaps $a,b$.
For instance projection of the perturbed low eigenvector
onto the original high eigenspace bounds its magnitude by
$\delta/(\mathrm{gap}-\delta)$. The difference of the crossed
amplitudes is then at most
$[1+4(2+1/7)]\delta<10\delta$ in each compression. This would
imply $|x-2y|\le30\delta\le3/20$, a contradiction.
Rescaling the full root tube of §463 to trace $51$ moves each root
by less than $4\cdot10^{-6}$ from its trace-normalized center,
using the trace and operator norm bounds of §463. Thus the two
density families are disjoint from that closed tube.

The replay checks that the point
$(x,y,e^{i\phi})=(1/2,11/20,(3+4i)/5)$ lies in the original
full-rank central window, with its actual cold marginal and
literal signed warm jump. It certifies
$0.000471204747<g<0.000471204748$ and
$0.000800133613<\Delta<0.000800133614$. $\square$

The replay uses the Gaussian-rational and interval arithmetic
of §463 for the vertices, exact phase constants, and physical
fixture. [Exact replay](../../wu-cubic-phase-box-464/replay.py)

## 追加锚（本行以下为增补区）

## 465. A two-temperature continuum for independent crossed amplitudes

Keep the physical signed jumps of §462 and the root $R(x,y,\phi)$ of
Theorem 464.1. With $(a,b,d)$ as there, take $2/5\le x,y\le3/5$
and every real $\phi$. Use natural logarithms. Set

$$
 \alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\qquad
 \gamma(t)=\frac9{4(1+t^3)},\qquad
 d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3}
$$

with the continuous value $\alpha(1)=1/2$. The physical fields are
$3\log t_c,3\log t_w$. [Wu, arXiv:2610.33686v1, §3](https://arxiv.org/html/2610.33686v1#S3.E54)

**Theorem 465.1 (A finite temperature interval with all warm subcap fields).**
For $12\le t_c\le24$, $1\le t_w\le t_c$, put
$D=d_{t_c}\otimes d_{t_w}$, $\alpha_c=\alpha(t_c)$,
$\alpha_w=\alpha(t_w)$ and $\theta=1-\alpha_c/\alpha_w$.
Let $U=\operatorname{diag}(U_0,U_1)$ with arbitrary
$U_0,U_1\in U(2)$, set $T=\operatorname{Tr}R^3$, and define
the faithful density $\rho=UR^3U^*/T$. Use $E_c,E_w$ for the
physical energies (462.2) at the listed odds and actual CAR jumps,
and $g=E_w(\rho)-E_w(P_c\rho)$ for their signed warm gain.
Then the actual normalized deficit satisfies

$$
 E_c(\rho)+E_w(\rho)-\alpha_c D_{\rm rel}(\rho\Vert D)
 >
 \frac1{100000}+\frac{383}{2400T}+\frac{2xy}{T}(1+\cos\phi)
 +\theta E_w(\rho)+(1-\theta)g .
$$

The homogeneous original inequality follows for the positive observable
$D^{-1/6}URU^*D^{-1/6}$ by multiplying by $T$.

*Proof.* For $L=\log t$ the ratio before the factor $3/4$ in
$\alpha$ is $F(L)/L$ where $F(L)=2\sinh L/(1+2\cosh L)$.
The derivative of $F$ is $(2\cosh L+4)/(1+2\cosh L)^2$,
strictly decreasing for $L>0$. Thus $F(L)/L$ is decreasing
and $\theta\ge0$. The same conditional warm entropy identity
as (462.10) yields
$\Delta\ge E_c-\alpha_c[k_{t_c}(q)+H]+\theta E_w+(1-\theta)g$,
where $q=\operatorname{Tr}\Pi_0\rho$,
$k_t(q)=D_{\rm rel}((q,1-q)\Vert(1,t^3)/(1+t^3))$ and
$H=S(P_c\rho)-S(\rho)$. Indeed the warm conditional states
use the one-mode bound with coefficient $\alpha_w$. Cold parity
twirling preserves the signed warm jump and contracts its
energy, so $g\ge0$. The modular transport of (462.8) applies
at these fields with the same rates.

Write $t=t_c$, $Q=\operatorname{Tr}\Pi_0R^3$ and $B=T-Q$.
The homogeneous entropy is
$K_t=T k_t(Q/T)+\operatorname{Tr}(R^3\log R^3)
-\operatorname{Tr}[(P_c R^3)\log(P_cR^3)]$.
Joint orbit optimization as in §462 gives the minimum
raw cold remainder $f_*=\gamma(t)(t^3Q+B-J_t)-\alpha(t)K_t$,
where $J_t$ is the joint maximum of the two cold traces
with weights $t^2,t$. This formula keeps the same rotation
in both terms.

To compare phases put $c=\cos\phi$. The mass polynomials of §464
are phase independent. Its spectral and pinched entropy derivatives
therefore still satisfy
$\partial_c\operatorname{Tr}(R^3\log R^3)<(243/64)xy$
and
$\partial_c\operatorname{Tr}[(P_cR^3)\log(P_cR^3)]>(6517/250)xy$.
In the joint maximum use the two squared transverse lengths
$d^2 A_c,d^2 B_c$ and the longitudinal coordinates
$-u_A,-u_B,a_z,b_z$ of §464. The square root in $J_t$
is bounded below by $t^2 u_A |b_z|>39t^2$, since $u_A>26/5$.
The derivative of its argument is

$$
 4d^2xy(t^4b_z^2+t^2a_z^2)
       +2t^3\,\partial_c\sqrt{C_a C_b},
$$

with $\partial_c\sqrt{C_a C_b}\le2(3/5)8(9/4)(17/4)xy$.
Consequently

$$
 \gamma(t)\,\partial_c J_t\le xy\left[
 \frac{1296}{39t}+\frac{729}{3900 t^3}+\frac{8262}{780 t^2}\right]
 <\frac{57}{20}xy .
$$

Since $\alpha(t)\ge\alpha(24)>2/9$, these estimates imply
$\partial_c f_* > 2xy$ on the full phase interval. Integration
reduces the amplitude and temperature comparison to $\phi=\pi$
and gives the additional raw margin $2xy(1+c)$.

At that phase the exact rational replay verifies
$f_*-T/100000>1/3$ at the $21^2\cdot49$ grid vertices,
with amplitude steps $1/100$ and temperature step $1/4$.
The four root eigenvalues, the two pinched blocks and the
Bloch coefficients are computed once at each amplitude pair.
At each temperature the replay combines them with the actual
thermal coefficients and relative entropy. The recorded
least lower endpoint is greater than $0.4258$.

To interpolate, fix a common $U$. In each amplitude direction
the raw comparison function $f_U-T/100000$ has upper curvature
less than $3200$. The product-rule and entropy Hessian bounds
are those of §463. The gradient bound here is $\|\nabla K_t\|<20$
from $9/1000<Q/T<3/250$, the binary Gibbs log terms of norm less
than six, and $\|\log R^3-\log(P_cR^3)\|<14$. Each amplitude
direction has squared Hilbert–Schmidt norm two, while
$\alpha(t)<7/25$ and
$\gamma(t)(t^3+t^2+t+1)<157/64$. These give the claimed
curvature bound through
$6\cdot33[157/64+(7/25)20]\cdot2<3200$.

For the temperature direction, write
$K_t=K_{\rm base}+3Q\log t+T\log(1+t^{-3})$, so that
$0<K_t'\le3Q/t$ and $K_t''\ge-3Q/t^2$.
Also $\alpha''(t)>0$ on $[12,24]$ and
$|\alpha'(t)|\le1/64$. For a direct check write
$s(t)=(t^2-1)/(t^2+t+1)$ and $L=\log t$. On this interval
$s>9/10$, $0<s'<(27/20)t^{-2}$ and
$s''>-(31/10)t^{-3}$ by differentiating the rational function.
After multiplication by $t^2L^3$, the second derivative of
$s/L$ is $t^2 L^2 s''-2t Ls'+s(L+2)$.
It is positive since $2<L<16/5$ and $t\ge12$.
The first derivative estimate follows from $\alpha'\le0$ and
$|\alpha'|\le3/(4t L^2)$.

For fixed $U$ the two unweighted mixed energy traces are
nonnegative and independent of $t$. The denominators give
positive second derivatives of $t^2/(1+t^3)$ and $t/(1+t^3)$
for $t\ge12$, so the mixed terms contribute nonpositively to
the upper curvature. The field part is
$(9/4)[Q+(B-Q)/(1+t^3)]$, with upper curvature
$27T/t^5$. Since $K_t\ge0$, the upper curvature of
$-\alpha(t)K_t$ is at most
$2|\alpha'(t)|3Q/t+\alpha(t)3Q/t^2$. Use $Q<400,T<38000$,
and $\alpha(t)\le3/8$ to bound the total by

$$
 \frac{27\cdot38000}{12^5}
 +\frac2{64}\frac{3\cdot400}{12}
 +\frac38\frac{3\cdot400}{12^2}<12 .
$$

Successive chord bounds in the three coordinates therefore cost at
most $2/25+3/32$. Because all vertex bounds hold at the same fixed
$U$, the cold minimum between the vertices has raw surplus greater
than $1/3-2/25-3/32=383/2400$. The signed conditional split and
the phase bound prove the theorem. $\square$

The exact replay checks the spectral and thermal inequalities with
rational outward bounds. It evaluates 441 sets of spectral data
and 21,609 vertices before the analytic comparison on 19,200
closed cells. [Exact replay](../../wu-cubic-temperature-465/replay.py)

## 追加锚（本行以下为增补区）

## 466. A phase cusp at every real exponent between three and four

Use the literal signed CAR jumps and physical coefficients of
(459.1)–(459.2). Fix the root $R(x,y,\phi)$ from §464 with
$y=2/5$ and $4/5\le x\le21/25$. For $3\le p\le4$, let
$T=\operatorname{Tr}R^p$ and $\rho=UR^pU^*/T$ where
$U=\operatorname{diag}(U_0,U_1)$ with both $U_j\in U(2)$.
The conditional cold remainder is
$$
 F_p(\rho)=E_{p,t_c}(\rho;J_c)-\alpha_p(\beta_c)
    \bigl[k_{\beta_c}(\operatorname{Tr}\Pi_0\rho)+S(P_c\rho)-S(\rho)\bigr].
$$

Here $t_c=\exp(\beta_c/p)$, $k_{\beta_c}$ is binary relative entropy
to $\operatorname{diag}(1,e^{\beta_c})/(1+e^{\beta_c})$, and $P_c$
pinches the two cold blocks. This is the remainder in the physical
conditional bound of §462. [Wu, arXiv:2610.33686v1, §3](https://arxiv.org/html/2610.33686v1#S3.E54)

**Theorem 466.1 (Failure of a monotone phase reduction outside the central square).**
For every real $p\in[3,4]$ there exists $x_p\in[4/5,21/25]$ such that
at every finite $0\le\beta_w\le\beta_c$, the exact cold-orbit minimum
$F_p^*(\phi)=\min_U F_p(UR(x_p,2/5,\phi)^pU^*/T)$ satisfies
$$
 F_p^*(\pi+\delta)=F_p^*(\pi)-C(p,\beta_c)|\delta|+O(\delta^2),
 \qquad C(p,\beta_c)>0.
$$

In particular $\phi=\pi$ is a strict local maximum of this envelope.
Any extension of the phase comparison in §465 to this amplitude
region must account for the change of sign near $\phi=\pi$.

**Proof.** At $x=y=0$ the root has eigenvalues $1,2,16,32$.
The crossed entries are a perturbation of norm at most $21/25$,
so the root eigenvalues $r_1\le\cdots\le r_4$ in this proof lie in
$[4/25,33]$ and $r_1+r_2+r_3=51-r_4<20$. Let $s=p-1$.
Interpolate $z^s$ at these four eigenvalues with Hermite divided
differences at repeated nodes. Write
$$
 R^s=c_0I+c_1 R+c_2 R^2+c_3 R^3,\qquad
 c_3=z^s[r_1,r_2,r_3,r_4],\qquad
 c_2=D_2-(r_1+r_2+r_3)c_3
$$

where $D_2=z^s[r_1,r_2,r_3]$. The integral formulas for divided
differences give $c_3\ge0$ and $D_2\ge4/25$ from the third and second
derivatives on the positive spectral interval. The coefficients
depend smoothly on the characteristic coefficients even at
multiple roots, by taking the holomorphic remainder of $z^s$
modulo the characteristic polynomial on a contour around the
positive spectrum.

With $a,b,d$ from §464 put
$$
 \begin{aligned}
 H_K&=c_2+(17+2b)c_3,& H_G&=H_K+ac_3,\\
 H_U&=c_2+(a+34)c_3,& H_L&=H_U-bc_3 .
 \end{aligned}
$$

Direct multiplication of $R^2,R^3$ gives high cold block
off-diagonal entry $-id(xH_K+2yH_G e^{-i\phi})$ in $R^s$.
Also $H_K\ge D_2+27c_3>0$ and $H_U\ge D_2>0$.
At $\phi=\pi$ the bracket at $x=2y$ is $-2ayc_3\le0$, and at
$x=(21/10)y$ it is $y(H_K/10-2ac_3)>0$, since $a<6/5$.
Thus there is an $x_p$ with $x_p H_K=2yH_G$. The endpoint
choices are $x_3=4/5$ and $x_4=6412840/7831249$.

At this root the high transverse Bloch length vanishes at $\pi$.
The low block off-diagonal entry there is $im$ with
$m=d(2H_Ux_p-H_Ly)\ge3dyH_U>0$. When $\phi=\pi+\delta$,
the two transverse lengths are $m+O(\delta^2)$ and
$\kappa|\delta|+O(|\delta|^3)$, where $\kappa=2dyH_G>0$
uses the coefficients at $\pi$. To see the even dependence of the
coefficients and of all orbit-invariant terms in the remainder,
conjugate the entrywise conjugate of $R(\pi+\delta)$ by
$\operatorname{diag}(1,-1,-1,1)$ to get $R(\pi-\delta)$.
The positive spectral floor makes traces of the required powers
and logarithms smooth.

Let $u,v$ denote the Bloch vectors in the low and high cold blocks
of $R^s$. The root block vectors are $a_z e_z,b_z e_z$ with
$a_z=-a/2$ and $b_z=-b/2$. The joint cold trace maximization
pairs a single rotation in $SO(3)$ with the rank-two matrix
$t_c^{p-1} b_z u e_z^{\mathsf T}+t_c a_z e_z v^{\mathsf T}$.
Its maximum is the sum of its singular values, attained by an
oriented singular frame because the third value vanishes.
The total mixed trace is consequently a smooth even scalar part
plus
$$
 2\sqrt{N+2t_c^p|a_zb_z|\,|u_\perp|\,|v_\perp|},\qquad
 N=\|t_c^{p-1} b_z u e_z^{\mathsf T}
       +t_c a_z e_z v^{\mathsf T}\|_{\rm HS}^2 .
$$

Here $N$ is smooth and even, and $N_0=N|_{\delta=0}>0$ because the
first term has a nonzero transverse component. The maximal mixed
trace therefore grows by
$2t_c^p |a_zb_z|m\kappa |\delta|/\sqrt{N_0}+O(\delta^2)$.
The orbit minimum subtracts this trace with coefficient
$\gamma_{p,t_c}/T$. The remaining mass and entropy terms are smooth
and even, so the displayed expansion holds with
$C(p,\beta_c)=2\gamma_{p,t_c}t_c^p|a_zb_z|m\kappa/(T_0\sqrt{N_0})$.
The cusp concerns the exact cold remainder in the conditional
bound. The full signed deficit also contains the warm terms.
$\square$

## 追加锚（本行以下为增补区）

## 467. Strict signed deficit on root neighborhoods containing the cusp

Keep the literal cold and warm CAR jumps, the physical normalized
energies and the coefficients of (459.1)–(459.2). Thus for a faithful
root $S$ and $T=\operatorname{Tr}S^p$ put $\rho=S^p/T$,
$D=d_{\beta_c}\otimes d_{\beta_w}$ and
$\Delta_p=E_c+E_w-\alpha_p(\beta_c)D_{\rm rel}(\rho\Vert D)$.
Write $q=\operatorname{Tr}\Pi_0\rho$, $H=S_{\rm vN}(P_c\rho)-S_{\rm vN}(\rho)$,
$g=E_w(\rho)-E_w(P_c\rho)$ and
$\theta=1-\alpha_p(\beta_c)/\alpha_p(\beta_w)$. The single-mode inequality
and exact entropy decomposition of §462 give
$$
 \Delta_p\ge F_p+\theta E_w+(1-\theta)g,\qquad
 F_p=E_c-\alpha_p(\beta_c)(k_{\beta_c}(q)+H).
$$

Here $P_c$ pinches the two cold sectors and $k_{\beta_c}$ is their
binary relative entropy. The monotonicity of $\alpha_p$ gives
$\theta\ge0$ at warm subcap fields. The terms $E_c,E_w,g$ are nonnegative
by the signed energy and parity estimates of §462. [Wu, arXiv:2610.33686v1, Conjecture 3.14](https://arxiv.org/html/2610.33686v1#S3.E54)

**Theorem 467.1 (A full real-exponent root neighborhood at small positive warm fields).**
For all $3\le p\le4$, $\beta_c\ge12\log 2$, and
$0\le\beta_w\le10^{-3}$, take $4/5\le x\le21/25$ and every phase $\phi$.
If $S$ is Hermitian and $\|S-UR(x,2/5,\phi)U^*\|_{\rm op}\le10^{-3}$
for any complex cold-block unitary $U$, then $S$ is faithful and
$\Delta_p>1/500+(1-\theta)g$. In particular the full neighborhood
contains the moving cusp of Theorem 466.1 for each real $p\in[3,4]$.

**Proof.** Write the root eigenvalues in increasing order as $r_i$.
At the uncrossed center the spectrum is $1,2,16,32$.
The maximum norm of the crossed perturbation together with the
allowed root perturbation is $841/1000$. Weyl's bound gives
$1/8<r_1<2$, $r_2<3$, $r_3<17$ and $31<r_4<33$.
The exact cubic cold mass at the center is
$$
 Q_3=9[a^3+(2a+b)d^2]+34x^2+(4a+b)(2/5)^2
     \le40499357819/100500625<403 .
$$

The rank-two trace derivative of the cube adds at most
$6\cdot33^2/1000$, so $\operatorname{Tr}\Pi_0S^3<410$.
Functional calculus for $3\le p\le4$ gives
$q<410\cdot33/31^4<3/200$.

At zero warm field, in the actual eigenframe, with $s=p-1$ and
$\gamma_0=pp'/4$ where $p'=p/(p-1)$, the energy is
$$
 E_0=\frac{\gamma_0}{T}\sum_{i,j}
   (r_i^s-r_j^s)(r_i-r_j)|(J_w)_{ij}|^2 .
$$

The signed warm jump has square zero and complementary initial and
final projections. Its numerical radius is at most $1/2$ by
Cauchy–Schwarz between those subspaces. Hence the sum of squared
entries in its fourth row and fourth column, excluding the diagonal,
is at least $1/2$. Each corresponding root factor is at least
$14(31^s-17^s)$. Using $9/8\le\gamma_0\le4/3$ and the spectral upper
bounds for $T$ yields
$$
 E_0\ \ge\ \frac9{16}\cdot\frac{14}{33}
  \frac{(31/33)^3(1-(17/31)^2)}
       {1+(17/33)^3+(3/33)^3+(2/33)^3}
   =54684/449735>3/25 .
$$

At the actual warm field the affine energy term is at least its zero
field value before multiplication by $\gamma_{\beta_w}$. Both mixed
traces are nonnegative, their sum is at most $T$, and their coefficients
are bounded by $\exp(\beta_w)\le1000/999$. Thus
$$
 E_w\ge\frac{2}{1+\exp(\beta_w)}
        [E_0-\gamma_0(\exp(\beta_w)-1)]
     >\frac{1998}{1999}\left(\frac3{25}-\frac4{2997}\right)
     =:E_{\min}.
$$

The isometry that attaches the cold sector label, together with
Araki–Lieb, gives $H\le -q\log q-(1-q)\log(1-q)$. It follows that
$k_{\beta_c}(q)+H\le\beta_c q+\log(1+e^{-\beta_c})$.
The formula for $\alpha_p$ gives
$\alpha_p(\beta_c)\beta_c<pp'/2\le8/3$ and
$\alpha_p(\beta_c)<200/621$ using $\log2>69/100$.
Also $\alpha_p(\beta_w)\ge e^{-\beta_w/2}/2>999/2000$ by
$\sinh z\ge z$ in its numerator and $\sinh z\le ze^z$ in its
denominator. Therefore
$$
 \Delta_p-(1-\theta)g>
 \frac{220379}{620379}E_{\min}-\frac1{25}
       -\frac{200}{621\cdot4096}
 =\frac{19563855761}{9524256929280}>\frac1{500}.
$$

This bound uses the actual signed energy and entropy. $\square$

**Theorem 467.2 (The physical cold-field cusp at every warm subcap field).**
Set $\beta_c=12\log2$ and $0\le\beta_w\le\beta_c$.
For $3\le p\le3+10^{-12}$ and every Hermitian $S$ within
operator distance $10^{-6}$ of the complex cold-block orbit of
$R_* = R(4/5,2/5,\pi)$, one has
$\Delta_p>1/50000+\theta E_w+(1-\theta)g$.
The tube contains the moving cusp roots with phases
$|\phi-\pi|\le10^{-6}$ for this full exponent interval.

**Proof.** At $p=3$ the attained joint-trace formula of §464 applies
to $R_*$. Its high transverse Gram determinant is zero and its
value uses the same rotation in both directed traces. The exact
Sturm and logarithm replay gives the homogeneous cold minimum
$f_3>9/10$, $T_*<37000$, and root spectrum in $(9/10,33)$,
where $f_p=T F_p$.
On any segment from a physical center to $S$, the spectrum lies in
$[1/3,33]$ and $1/125<q<13/1000$ at exponent three. The cubic
trace derivatives are bounded by $13068\|dS\|_{\rm op}$, and the
rank-two cold trace derivative by half this bound. For
$K=T(k_{\beta_c}(q)+H)$, its input-density gradient is the sum
of the binary population logarithms and
$\log(S^3)-\log(P_cS^3)$, of norm less than $18$.
Consequently $|df_3|<92000\|dS\|_{\rm op}$ by the energy product
rule and $\alpha_3<253/1000$.

For $3\le p\le4$ put $n=33^4$. The density trace is at most $4n$
and the trace norm of its exponent derivative at most $16n$.
The two mixed-trace coefficients are bounded by $512$ and $16$,
and their absolute derivatives obey the same respective bounds. The energy prefactor and its derivative
are bounded by $1/1000$ and $1/8000$. Their product rule bounds
the energy derivative by $93000000$. For $K$ at these exponents,
both occupations are at least $1/(162n)$, so the gradient norm
is below $60$ using the interval $[1/3,33]$. Also $K<40n$ by the
pinching entropy estimate, $\alpha_p\le1/2$ and
$|\partial_p\alpha_p|<3/2$ from its hyperbolic expression at the
fixed field. Thus the entropy product derivative is at most
$(3/2)40n+(1/2)60\cdot16n$. In total $|\partial_pf_p|<10^9$.
The root and exponent perturbations therefore give
$f_p>807/1000$, while $T<40000$. The signed split gives the margin.

At $\phi=\pi$ the imaginary part of the high crossed entry of
$R^{p-1}$ at $x=4/5$ is nonnegative by the divided-difference
formula of §466. At $p=3$ the same entry's imaginary part is
$-d(x-4/5)$. The exponent derivative of the power has norm
less than $4\cdot33^3$, so at $x=4/5+200000(p-3)$ this
imaginary part is strictly negative for $p>3$. The intermediate
value theorem finds the cusp amplitude within $2\cdot10^{-7}$
of $4/5$. The two perturbed entries of $R$ lie in disjoint
Hermitian pairs, so a phase displacement of at most $10^{-6}$
keeps the new root within $4\cdot10^{-7}$ of $R_*$. This proves
the claimed neighborhood inclusion. $\square$

For both theorems the homogeneous deficit for Wu's physical
observable $D^{-1/(2p)}SD^{-1/(2p)}$ is exactly $T\Delta_p$.
[Exact cusp and constants replay](../../wu-cubic-cusp-467/replay.py)

## 追加锚（本行以下为增补区）

## 468. Positivity across the full real-exponent cusp strip

Keep the literal signed CAR jumps, root $R(x,y,\phi)$, normalized
deficit $\Delta_p$, conditional cold remainder $F_p$ and actual
warm quantities $\theta,E_w,g$ of §§466–467.

**Theorem 468.1 (The complete cusp strip at all warm subcap fields).**
Set the physical cold field to $12\log2$. For every $p\in[3,4]$,
$x\in[4/5,21/25]$, $y=2/5$, real $\phi$ and complex cold-block unitary
$U\in U(2)\oplus U(2)$, take
$\rho=UR(x,y,\phi)^pU^*/\operatorname{Tr}R^p$.
Then $F_p(\rho)>1/100000$. Therefore at every physical warm field
$0\le\beta_w\le12\log2$,
$$
 \Delta_p(\rho)>1/100000+\theta E_w(\rho)+(1-\theta)g(\rho).
$$

In particular this includes $\beta_w=3\log2$ and the whole moving cusp
of Theorem 466.1. [Wu, arXiv:2610.33686v1, Conjecture 3.14](https://arxiv.org/html/2610.33686v1#S3.E54)

**Proof.** Set $M=R/32$, $A=M^{p-1}$, $Z=M^p$,
$T=\operatorname{Tr}Z$, $Q=\operatorname{Tr}Z_{00}$ and $B=T-Q$.
This scalar scaling preserves $\rho$. Put
$l=e^{\beta_c(p-1)/p}$, $k=e^{\beta_c/p}$, and
$\gamma_c=pp'/[2(1+e^{\beta_c})]$.
Let $u,v$ be the Bloch vectors of the cold blocks of $A$ and
$a_z=-a/64,b_z=-b/64$ the longitudinal coordinates of the blocks
of $M$. The attained maximum of the two directed mixed traces is
$$
 \begin{aligned}
 W&=lb_z u_z+ka_z v_z,\\
 V&=l|b_z||u_\perp|+k|a_z||v_\perp|,\\
 J_*&=\tfrac l2\operatorname{Tr}(A_{00})\operatorname{Tr}(M_{11})
      +\tfrac k2\operatorname{Tr}(M_{00})\operatorname{Tr}(A_{11})
      +2\sqrt{W^2+V^2}.
 \end{aligned}
$$

Indeed the vector pairing with a single $SO(3)$ rotation has coefficient
matrix $lb_z u e_z^{\mathsf T}+ka_z e_z v^{\mathsf T}$ of rank at most two.
The squared sum of its singular values is $W^2+V^2$.
An oriented maximizing singular frame exists because the third
singular value is zero. This also applies at transverse cancellation.

Let $z_i$ be the four eigenvalues of $M$ and let $\lambda_j$ be the
eigenvalues of the two actual blocks of $P_cZ$. The exact cold-orbit
minimum is
$$
 \begin{aligned}
 K&=\beta_c Q+T\log(4097/4096)+Q\log(Q/T)+B\log(B/T)
       +\sum_i z_i^p\log(z_i^p)-\sum_j\lambda_j\log\lambda_j,\\
 F_*&=\bigl[\gamma_c(4096Q+B-J_*)-\alpha_p(\beta_c)K\bigr]/T .
 \end{aligned}
$$

The characteristic coefficients of $R$ are $e_1=51$,
$e_2=658-x^2-y^2$, $e_3=1632-(2a+b)x^2-(a+2b)y^2$, and
$e_4=1024-2ab(x^2+y^2)+x^2y^2-4d^2xy\cos\phi$.
The replay checks opposite endpoint signs on four separated root
intervals. Their total degree gives one simple positive root in each.
Interval Newton localizes them on each parameter box. Newton divided
differences interpolate each real power of $M$ at its four eigenvalues.
The block entries therefore follow by substituting the polynomial into
$I,M,M^2,M^3$. For the actual pinched blocks, half trace plus or minus
Bloch length gives their two eigenvalues.

All scalar expressions depend on phase through $\cos\phi$, so the
domain $[3,4]\times[4/5,21/25]\times[0,1]$ in $(p,x,\phi/\pi)$ covers
all phases. The outward Arb replay evaluates this whole closed box.
It obtains interval derivatives using the implicit root formula
$dr_i/dv=-(\partial_vP)(r_i)/P'(r_i)$ and interval chain rules.
For a transverse norm $\nu=\|(a,b)\|_2$, the derivative is bounded
in absolute value by $\|(\partial_v a,\partial_v b)\|_2$.
The replay uses the exact norm derivative where the interval is away
from zero and the symmetric bound at all possible zeros.
Thus the bounds apply along each coordinate, including across
the cusp by absolute continuity.

For every admitted subbox with exact rational center $m$, half widths
$h_i$ and outward derivative bounds $L_i$, the comparison is
$F_*(v)\ge F_*(m)-\sum_i L_i h_i>1/100000$.
Inconclusive boxes are bisected at rational points. The complete run
admitted 62,271 boxes without a residual region and the least admitted
bound exceeds $1.0000211480\cdot 10^{-5}$.
The signed conditional split of §467 gives the theorem with the
actual warm gain. $\square$

The accompanying replay requires Python with python-flint. Its interval
comparisons use 128-bit Arb arithmetic. Refinement decisions affect
the subdivision and the strict outward comparisons determine admission.
[Continuum replay](../../wu-cubic-cusp-468/replay.py)

## 追加锚（本行以下为增补区）

## 469. The entire physical field crossing on the certified moving cusp

Use the states, exponent interval, and actual signed jumps of §468. Keep the field on the first mode equal to $\beta_c=12\log 2$. Let the second field range over all finite $\beta_w\ge0$ and let $B\ge\max(\beta_c,\beta_w)$ be any finite cap in the sense of Wu (3.54)–(3.55). Write $P_c$ for pinching in the first occupation bit and $D=d_{\beta_c}\otimes d_{\beta_w}$ for the Gibbs density.

**Theorem 469.1 (Unbounded field crossing with exact physical cap).**
Put $\alpha_j=\alpha_p(\beta_j)$ and $a=\alpha_p(B)$, using (462.1), and set $g=E_w(\rho)-E_w(P_c\rho)$. Define the cold entropy $C_c$ of §468 as the sum of the binary Gibbs entropy of the cold masses and the entropy gained by pinching. The actual deficit satisfies
$$
 E_c(\rho)+E_w(\rho)-a D(\rho\Vert D)
 >10^{-5}+(\alpha_c-a)C_c+(1-a/\alpha_w)E_w(\rho)+(a/\alpha_w)g .
$$
All the surplus terms are nonnegative. For fixed $\rho$ and $p$, at the minimal cap $B=\beta_w$ along $\beta_w\to\infty$ the deficit converges exactly to $E_c(\rho)$.

**Proof.**
Writing $p'=p/(p-1)$, the identity
$$
 \alpha_p(\beta)=\frac{pp'}{\beta(\coth(\beta/(2p))+\coth(\beta/(2p')))}
$$
shows monotonic decrease. For each $c>0$, $\beta\coth(c\beta)$ is increasing since the numerator of its derivative is $\sinh(c\beta)\cosh(c\beta)-c\beta>0$. The continuous value at zero is $1/2$. Thus $a\le\min(\alpha_c,\alpha_w)$.

If $P_c\rho=\bigoplus_i m_i\sigma_i$, the entropy chain rule gives $D(\rho\Vert D)=C_c+D_w^{\rm cond}$ with $D_w^{\rm cond}=\sum_i m_iD(\sigma_i\Vert d_{\beta_w})$. The signed warm jump restricts to $e$ and $-e$ on the two blocks. The signs cancel in the quadratic trace pairings. Hence the sharp one-mode inequality of Wu, Theorem 3.1, gives
$$
 E_w(P_c\rho)=\sum_i m_i E_{\beta_w}(\sigma_i;e)\ge\alpha_w D_w^{\rm cond}.
$$
The energy is convex by Lieb concavity of its mixed trace terms. Cold parity commutes with the signed warm jump and preserves the energy. Averaging over parity gives $g\ge0$. The resulting bound is
$$
\begin{aligned}
 E_c(\rho)+E_w(\rho)-a D(\rho\Vert D)
 &\ge E_c(\rho)-\alpha_c C_c+(\alpha_c-a)C_c\\
 &\qquad +(1-a/\alpha_w)E_w(\rho)+(a/\alpha_w)g .
\end{aligned}
$$
The cold strip certificate of §468 gives the required strict margin independently of the warm field. The one-mode energies are nonnegative by the same increasing-power spectral pairing as in §462.

With $B=\beta_w=\beta$ tending to infinity, $\beta\alpha_p(\beta)\to pp'/2$ by the exponential form of the displayed identity. In the exact energy formula (459.1), the first diagonal rate tends to $pp'/2$, the other diagonal rate tends to zero, and both mixed rates tend to zero. Write $m=\operatorname{Tr}(\rho(I\otimes|0\rangle\langle 0|))$. Then $E_w(\rho)\to pp'm/2$. Also $D(\rho\Vert D)=\beta m+O(1)$ at fixed $\rho$. The warm limits cancel in the deficit as stated. For finite fields, taking $G=D^{1/(2p)}$ and the original observable $G^{-1}S G^{-1}$ transfers the inequality to (3.54) by (459.2), with the factor $\operatorname{Tr}S^p$. $\square$

The signed field and coefficient are from [Wu, arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1). The interval certificate is inherited from §468 and was independently replayed with the same 62,271 accepted boxes.

## 追加锚（本行以下为增补区）
