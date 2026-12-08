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
