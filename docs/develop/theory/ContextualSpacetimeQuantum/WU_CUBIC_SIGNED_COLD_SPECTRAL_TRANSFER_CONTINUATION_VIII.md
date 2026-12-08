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
