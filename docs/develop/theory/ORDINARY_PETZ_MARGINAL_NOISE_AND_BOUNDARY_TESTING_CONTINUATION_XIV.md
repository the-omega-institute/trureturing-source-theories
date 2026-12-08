# Ordinary Petz Marginal Noise and Boundary Testing — Continuation XIV

> Machine contract: `generic-v1`; locators derive from these manuscript bytes.
> After publication, preserve existing bytes and numbering. Put corrections and
> additions after the terminal append anchor, beginning with a new heading.

## Physical chart and provenance

This volume continues [XIII §§949–951](https://github.com/the-omega-institute/trureturing-source-theories/blob/759004930894358f7b799a8da32bb5acc0196d0c/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#951-exact-paired-rows-and-the-sharp-directional-coefficient-six-for-retained-qubits).
The exact read-only Theory source pin is
`759004930894358f7b799a8da32bb5acc0196d0c`. The retained space stays
two dimensional. The environmental dimension, both faithful spectra,
the source, and all joint coherences may vary with the relative perturbation.
No lower spectral floor, common Taylor neighborhood, or fixed environmental
dimension is assumed. Real symmetric data are included; the upper proof also
works for complex Hermitian data.

The proofs use the exact physical loss of §949 and the sharp paired
row bound of §951. Independent Codex CLI review checked the physical
weights, the loss-weighted spectral estimate, and the scope of the
sharpness construction. A separate GPT Pro review checked the actual
output row identity and the bound through pole coalescence.

Use natural logarithms, ordinary traces and the full trace norm
$\|C\|_1=\operatorname{Tr}|C|$. The coefficient six concerns the
square of this norm. Both marginal constraints are permitted for the
upper bound. The lower family prescribes the retained marginal.

## 952. Uniform finite-relative-perturbation coefficient six at retained dimension two

**Theorem 952.1 (Uniform finite upper bound).** Let $P$ be any density on
$H=\mathbb C^2$, let $Q>0$ be a density on $H$, and let $\tau>0$ be a
density on any finite-dimensional environment $E$. Put
$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad H_0=B-D,\\
\operatorname{Tr}_E B=Q,\qquad
(1-\eta)D\preceq B\preceq(1+\eta)D,
\qquad 0<\eta\le\tfrac12,\\
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
M_B=\sqrt B D^{-1/2}\sqrt A,\qquad M_0=\sqrt A,\\
\mathfrak a^2=\|M_B-M_0\|_2^2,\qquad
\mathfrak e=\|A-R\|_1,\qquad
\Delta=D(A\Vert B)-D(P\Vert Q).
\end{gathered}
\tag{952.1}
$$
Thus $B$ is a faithful density with its actual retained marginal $Q$.
Let $q_1\le q_2$ be the eigenvalues of $Q$, counted with multiplicity, and set
$$
\gamma_Q=\frac{\sqrt{q_2/q_1}\log(q_2/q_1)}{q_2/q_1-1},
\quad\gamma_Q=1\text{ if }q_1=q_2,\qquad
\beta_Q=\frac3{2+\gamma_Q}.
\tag{952.2}
$$
There are absolute finite constants $C_0,C$, independent of all the data
above, such that
$$
\mathfrak a^2\le
\begin{cases}
(\beta_Q+C_0\eta)(1+\eta)\Delta,&\gamma_Q<1/3,\\
\displaystyle\frac2{1+\gamma_Q}\Delta,&\gamma_Q\ge1/3,
\end{cases}
\qquad \mathfrak e^2\le4\mathfrak a^2.
\tag{952.3}
$$
In particular,
$$
\boxed{\quad
\mathfrak a^2\le(3/2+C\eta)\Delta,\qquad
\mathfrak e^2\le(6+4C\eta)\Delta.
\quad}
\tag{952.4}
$$
These inequalities include zero loss, allow singular $P$ and noncommuting
$P,Q$, and remain valid with the additional constraint
$\operatorname{Tr}_H B=\tau$. Their quantifiers are uniform over varying
tuples: for every $\varepsilon>0$ a single sufficiently small relative
radius gives the trace coefficient $6+\varepsilon$ for every such tuple.
The proof follows the lemmas below.

**Lemma 952.2 (Exact loss, source weights and Gram debt).** Write
$G_X(s)=(s+X)^{-1}$ and define the quadratic comparison energy
$$
\mathcal E_D=\int_0^\infty
\operatorname{Tr}A G_D(s)H_0G_D(s)H_0G_D(s)\,ds.
$$
Then
$$
\Delta=\int_0^\infty
\operatorname{Tr}A G_D(s)H_0G_B(s)H_0G_D(s)\,ds,
\qquad
\frac{\mathcal E_D}{1+\eta}\le\Delta
\le\frac{\mathcal E_D}{1-\eta}.
\tag{952.5}
$$
Choose product eigenbases of $Q,\tau$, keeping all environmental labels,
and write $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle
\langle\psi_\alpha|$. For each source vector
$v=\psi_\alpha\otimes e_l$, let
$$
\begin{gathered}
a=\sqrt{q_1\tau_l},\qquad b=\sqrt{q_2\tau_l},\qquad
z_a=H_0((\Pi_1\psi_\alpha)\otimes e_l),\quad
z_b=H_0((\Pi_2\psi_\alpha)\otimes e_l),\\
c_t^X=\frac1t(\sqrt X+t)^{-1}z_t\quad(t=a,b),\\
\mathcal E_X(v)=\int_0^\infty
\left\|(s+X)^{-1/2}
\left(\frac{z_a}{s+a^2}+\frac{z_b}{s+b^2}\right)\right\|^2ds.
\end{gathered}
\tag{952.6}
$$
Here $\Pi_1,\Pi_2$ are the retained eigenprojections, tensored with the
identity when acting on a joint vector. The exact sums are
$$
\begin{aligned}
\Delta&=\sum_{\alpha,l}p_\alpha\tau_l\mathcal E_B(v),&
\mathcal E_D&=\sum_{\alpha,l}p_\alpha\tau_l\mathcal E_D(v),\\
\mathfrak a^2&=\sum_{\alpha,l}p_\alpha\tau_l
                         \|c_a^B+c_b^B\|^2,&
\mathcal B_D&:=\sum_{\alpha,l}p_\alpha\tau_l
                         \|c_a^D+c_b^D\|^2.
\end{aligned}
\tag{952.7}
$$
For a scalar output coordinate of $X$ with eigenvalue $y^2>0$, put
$u_t=\langle e_y,c_t^X\rangle$ and
$h_r(s)=r/(s+r)$ in $\mathcal H=L^2(ds/(1+s))$. Its contribution to
$\mathcal E_X(v)$ is exactly
$$
|u_a|^2+|u_b|^2+2\gamma_Q\operatorname{Re}(\overline{u_a}u_b)
 +2\|u_a h_{a/y}+u_b h_{b/y}\|_{\mathcal H}^2.
\tag{952.8}
$$
The last summand is the nonnegative Gram debt. If the two retained poles
coincide, combine their coefficients into a single pole.

*Proof.* Product logarithms give $\Delta=\operatorname{Tr}A(\log D-\log B)$.
In the integrated first resolvent term, substituting $s=\tau_l u$ in
each environmental diagonal block gives
$$
\int_0^\infty\operatorname{Tr}A G_D(s)H_0G_D(s)\,ds
=\int_0^\infty\operatorname{Tr}P(u+Q)^{-1}
                 (\operatorname{Tr}_E H_0)(u+Q)^{-1}\,du=0.
$$
The source factor and Jacobian cancel the two inverse scale factors.
This gives the cancellation after integration.
The exact second resolvent identity gives (952.5). The relative sandwich
gives $(1+\eta)^{-1}G_D(s)\preceq G_B(s)
\preceq(1-\eta)^{-1}G_D(s)$, proving its comparison bounds.

The exact mixed Sylvester identity is
$$
\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=H_0.
$$
Applying it on each input pole gives the $B$ amplitude in (952.7).
Replacing the left square root by $\sqrt D$ gives the derivative
$S_D$ solving $\sqrt D S_D+S_D\sqrt D=H_0$. Hence
$\mathcal B_D=\|S_DD^{-1/2}\sqrt A\|_2^2$. The positive loss
identity gives the other two sums. In particular $p_\alpha\tau_l$
occurs exactly once, outside the vectors $z_a,z_b$.

For an output eigenvalue $y^2$, put $s=y^2 t$ in its scalar integral.
The resulting reading coordinates are
$$
\frac{\langle e_y,z_a\rangle}{y^2(a/y)(1+a/y)}
=\frac{\langle e_y,z_a\rangle}{a(y+a)},
$$
and the analogous expression for $b$. The normalized input poles are
$p=a^2/y^2,q=b^2/y^2$. Both original quadratic expressions carry
the same factor $y^{-4}$. The identity verified in Lemma 951.1 is
$$
(1+\sqrt p)(1+\sqrt q)
 \int_0^\infty\frac{dt}{(1+t)(t+p)(t+q)}
=\int_0^\infty\frac{dt}{(t+p)(t+q)}
 +2\int_0^\infty\frac{dt}{(1+t)(t+\sqrt p)(t+\sqrt q)}.
$$
For example it follows by partial fractions with
$F(u)=\log u/(u-1)$ and continuous values at coincidences.
Multiplication by $\sqrt{pq}$ gives (952.8), since the first
integral has diagonal one and off-diagonal
$\sqrt{pq}\log(q/p)/(q-p)=\gamma_Q$. This also verifies the
square-root arguments and the coefficient two of the debt. $\square$

**Lemma 952.3 (The exact logarithmic debt weight).** Suppose
$\gamma_Q<1/3$, fix a source vector in (952.6), and put
$E_v=\mathcal E_D(v)$. For
$$
L_b(y)=1+\log_+\frac b{\max(a,y)},\qquad
\log_+r=\max(0,\log r),
$$
one has
$$
\|c_a^D\|^2+\|c_b^D\|^2\le\tfrac32 E_v,
\qquad
\|L_b(\sqrt D)^{1/2}c_b^D\|^2\le10E_v.
\tag{952.9}
$$

*Proof.* The bare Gram in (952.8) is at least
$(1-\gamma_Q)(|u_a|^2+|u_b|^2)\ge
2(|u_a|^2+|u_b|^2)/3$. Let $E_y$ be this row's energy and
$\ell=\log_+(b/\max(a,y))$. If $\ell>0$, set
$r=\max(1,a/y)$ and $R=b/y>r$. On $[r,R]$, $h_{b/y}\ge1/2$, while
$$
\int_r^\infty h_{a/y}(s)^2\frac{ds}{1+s}
\le\frac{(a/y)^2}{2r^2}\le\tfrac12,
\qquad
\int_r^R\frac{ds}{1+s}\ge\ell-\log2.
$$
Using $|x+y|^2\ge|y|^2/2-|x|^2$, the debt is at least
$|u_b|^2(\ell-\log2)/4-|u_a|^2$. Since it is at most $E_y$,
$$
(1+\ell)|u_b|^2
\le4E_y+4|u_a|^2+(1+\log2)|u_b|^2
\le10E_y.
$$
For $\ell=0$ the bare Gram already suffices. Sum these estimates in
the $D$ output basis. The weight is constant on $y<a$.
$\square$

**Lemma 952.4 (Uniform diagonal comparison).** For any $t>0$,
$f_t(\lambda)=(\sqrt\lambda+t)^{-2}$ is operator monotone decreasing,
and
$$
\frac1{1+\eta}\|c_t^D\|^2\le\|c_t^B\|^2
\le\frac1{1-\eta}\|c_t^D\|^2.
\tag{952.10}
$$
In the regime of Lemma 952.3,
$$
\sum_{t=a,b}\left|\|c_t^B\|^2-\|c_t^D\|^2\right|
\le3\eta E_v,\qquad \|c_a^B\|^2\le3E_v.
\tag{952.11}
$$

*Proof.* The positive Stieltjes representation is
$$
f_t(\lambda)=\int_0^\infty
 \frac{2t\sqrt s}{\pi(s+t^2)^2}\frac{ds}{s+\lambda}.
$$
It follows either by an elementary integral or by its negative imaginary
boundary value on the cut. Thus $f_t((1+\eta)D)\preceq f_t(B)
\preceq f_t((1-\eta)D)$. For each scalar $\lambda>0$ the two
scaled functions are respectively at least $(1+\eta)^{-1}f_t(\lambda)$
and at most $(1-\eta)^{-1}f_t(\lambda)$. Apply these inequalities
to $z_t/t$. Their absolute error is at most
$\eta\|c_t^D\|^2/(1-\eta)$. Equations (952.9) and
$\eta\le1/2$ give (952.11). No comparison of the full cancelling
two-pole Gram form follows from this diagonal argument alone. $\square$

**Lemma 952.5 (A logarithmic-band Schur bound).** Let $E_x,F_y$ be
arbitrary finite orthogonal spectral decompositions on two possibly
different Hilbert spaces, with $x,y>0$. For a scalar symbol $m$, write
$$
\mathscr S_m(T)=\sum_{x,y}m(x,y)E_xTF_y.
$$
The norm here is the operator norm of this map on the operator norm of
$T$, not its Hilbert–Schmidt norm. If all column parameters obey
$\log y\in[u,v]$, $L=v-u\ge0$, then
$$
\|\mathscr S_{x/(x+y)}\|\le C_1(1+\log(L+2))
\tag{952.12}
$$
for an absolute $C_1$, without a restriction on the row parameters.

*Proof.* Split the rows into $\log x<u-1$, $\log x\in[u-1,v+1]$
and $\log x>v+1$. On the first band use
$x/(x+y)=\sum_{n\ge1}(-1)^{n-1}(x/y)^n$. Each summand is a
product of a row function and a column function with norm at most
$e^{-n}$. On the last band use
$x/(x+y)=\sum_{n\ge0}(-1)^n(y/x)^n$. Its norm is at most
$1+\sum_{n\ge1}e^{-n}$. These series converge in Schur operator
norm on the respective rectangular bands.

For the middle band put $\sigma(t)=(1+e^{-t})^{-1}$ and choose once
and for all a smooth compactly supported $\chi$ that is one on
$[-1,1]$. With $R=L+2$, $f_R(t)=\chi(t/R)\sigma(t)$ agrees with
$\sigma$ on every required difference $t=\log x-\log y$. The product
rule and integrability of $\sigma',\sigma''$ give
$$
\|f_R\|_{L^1}\le C R,\qquad
\|f_R'\|_{L^1}+\|f_R''\|_{L^1}\le C.
$$
With $\widehat f(\xi)=\int f(t)e^{-i\xi t}dt$, integration by parts gives
$$
|\widehat f_R(\xi)|\le C\min(R,|\xi|^{-1},|\xi|^{-2}),\qquad
\|\widehat f_R\|_{L^1}\le C(1+\log R).
$$
Split the last integral at $1/R$ and one. Fourier inversion represents
the Schur map as the integral, divided by $2\pi$, of
$$
T\longmapsto
 \left(\sum_x x^{i\xi}E_x\right)T
 \left(\sum_y y^{-i\xi}F_y\right).
$$
Both factors have norm one. Adding the three row restrictions proves
(952.12). The argument uses separate left and right unitaries and
therefore does not require a common output eigenbasis. $\square$

**Lemma 952.6 (The uniformly weighted cross symbol).** For $0<a\le b$,
let $L_b$ be as in Lemma 952.3, $W(y)=L_b(y)^{-1/2}$, and set
$$
M(x,y)=\frac{x}{x+b}\frac{y}{y+a}
             \left(1+\frac{a+b}{x+y}\right).
$$
There is an absolute $C_S<\infty$ such that
$$
\|\mathscr S_{M(x,y)W(y)}\|\le C_S
\tag{952.13}
$$
for every finite pair of spectral decompositions and every $a,b$.

*Proof.* The summand from the one in parentheses factors into a row
function and a column function, each of norm at most one. On columns
$y\ge b$, $W=1$. The other summand has the integral factorization
$$
\frac{x}{x+b}\frac{y}{y+a}\frac{a+b}{x+y}
=\int_0^\infty
 \left((a+b)\frac{x}{x+b}e^{-tx}\right)
 \left(\frac{y}{y+a}e^{-ty}\right)dt.
$$
The product of the two supremum norms is at most $2b e^{-tb}$, so
this column restriction has Schur norm at most two.

For $y<b$, put $j=\log(b/y)>0$ and $M_0=\log(b/a)$. Factor the
remaining symbol as
$$
\frac{a+b}{b}\frac{b}{x+b}\frac{x}{x+y}v(y),\qquad
v(y)=\frac{y}{y+a}W(y).
$$
The first two factors have norm at most two and one. If $y\ge a$,
$|v(y)|\le(1+j)^{-1/2}$. If $y<a$, writing $r=j-M_0>0$ gives
$$
|v(y)|\le\frac{e^{-r}}{\sqrt{1+M_0}}
\le\frac1{\sqrt{1+j}},
$$
because $e^{-r}\sqrt{1+r/(1+M_0)}\le1$.

Partition these columns into $0<j<1$ and
$2^k\le j<2^{k+1}$ for $k\ge0$. The first band has log-length at
most one and bounded norm by Lemma 952.5. On band $k$ the log-length
is at most $2^k$ and $\sup|v|\le2^{-k/2}$. Its Schur norm is at most
$C(k+1)2^{-k/2}$. Each column restriction is an orthogonal spectral
projection, so the triangle inequality and
$\sum_{k\ge0}(k+1)2^{-k/2}<\infty$ prove (952.13). Empty bands
contribute zero. No count of eigenvalues, dimension factor or lower
bound on $a,y$ occurs. $\square$

**Lemma 952.7 (Exact noncommuting cross comparison).** Suppose
$\gamma_Q<1/3$. For every source vector in (952.6),
$$
\left|\|c_a^B+c_b^B\|^2-\|c_a^D+c_b^D\|^2\right|
\le C_0\eta E_v
\tag{952.14}
$$
with the same absolute $C_0$ as in Theorem 952.1.

*Proof.* Put $g(\lambda)=((\sqrt\lambda+a)(\sqrt\lambda+b))^{-1}$.
For $x,y>0$ its divided difference, continuously extended when $x=y$, is
$$
\frac{g(x^2)-g(y^2)}{x^2-y^2}
=-\frac{x+y+a+b}{(x+y)(x+a)(x+b)(y+a)(y+b)}.
\tag{952.15}
$$
Let $E_x^B,F_y^D$ denote the spectral projections of $\sqrt B,\sqrt D$.
The finite spectral identity is
$$
g(B)-g(D)=\sum_{x,y}
 \frac{g(x^2)-g(y^2)}{x^2-y^2}E_x^BH_0F_y^D.
$$
Indeed $E_x^BH_0F_y^D=(x^2-y^2)E_x^BF_y^D$. Coincident terms
vanish, including with distinct eigenbases. There is no derivative-pole
contribution.

Define $T=B^{-1/2}H_0D^{-1/2}$. The relative sandwich gives
$\|T\|\le\eta/\sqrt{1-\eta}$. Since
$E_x^BH_0F_y^D=xyE_x^BTF_y^D$, removing the factors
$(x+a)^{-1}/a$ and $(y+b)^{-1}/b$ into the two endpoint vectors gives
the exact identity, with its minus sign,
$$
\begin{aligned}
\delta&:=\langle c_a^B,c_b^B\rangle-
             \langle c_a^D,c_b^D\rangle\\
&=\frac1{ab}\langle z_a,(g(B)-g(D))z_b\rangle\\
&=-\langle c_a^B,\mathscr S_M(T)c_b^D\rangle\\
&=-\langle c_a^B,
 \mathscr S_{MW}(T)L_b(\sqrt D)^{1/2}c_b^D\rangle.
\end{aligned}
\tag{952.16}
$$
Lemma 952.6 concerns exactly these two different output eigenbases.
By (952.9), (952.11), and $\eta\le1/2$,
$$
|\delta|\le C_S\frac\eta{\sqrt{1-\eta}}
                 \sqrt{3E_v}\sqrt{10E_v}
\le\sqrt{60}C_S\eta E_v.
$$
The diagonal error in (952.11), and the factor two multiplying the real
part of the cross term, prove (952.14), for example with
$C_0=3+2\sqrt{60}C_S$. This is an additive error controlled by the
positive loss energy, not a multiplicative comparison with a possibly
vanishing amplitude. $\square$

*Completion of the proof of Theorem 952.1.* If $\gamma_Q\ge1/3$, apply
(952.8) to the actual $B$ output rows. Dropping the debt gives
$$
\mathcal E_{B,y}(v)\ge
\frac{1+\gamma_Q}{2}|u_a+u_b|^2
 +\frac{1-\gamma_Q}{2}|u_a-u_b|^2.
$$
Summation proves the second case of (952.3). This estimate needs no
relative-order assumption. For scalar $Q$ it gives
$\mathfrak a^2\le\Delta$ by the combined single-pole interpretation.

If $\gamma_Q<1/3$, multiply (952.14) by the exact nonnegative source
weight $p_\alpha\tau_l$ and sum:
$$
|\mathfrak a^2-\mathcal B_D|\le C_0\eta\mathcal E_D.
\tag{952.17}
$$
Theorem 951.2 applies to the Hermitian direction $H_0$, since
$\operatorname{Tr}_E H_0=0$, and gives
$\mathcal B_D\le\beta_Q\mathcal E_D$. Its physical pairing can also
be checked directly here. For output $(j,r)$ and source $(\alpha,l)$,
the weighted same-retained-level reading is
$$
\frac{\sqrt{p_\alpha\tau_l}\,
       (H_0)_{jr;jl}\psi_{\alpha j}}
 {\sqrt{q_j\tau_l}(\sqrt{q_j\tau_r}+\sqrt{q_j\tau_l})}
=\frac{\sqrt{p_\alpha}\,(H_0)_{jr;jl}\psi_{\alpha j}}
 {q_j(\sqrt{\tau_r}+\sqrt{\tau_l})}.
\tag{952.18}
$$
The row with $l,r$ exchanged has exactly the same magnitude by
Hermiticity. Their normalized same-level poles are $\tau_l/\tau_r$
and its reciprocal, with the same other-to-same retained ratio
$q_{j'}/q_j$. These are precisely the two rows of Lemma 951.1.
The equality is of the weighted readings, not merely the raw entries of
$H_0$. The involution retains $\alpha,j$ and includes all repeated
environmental labels and all fixed points $l=r$. Summing both paired
inequalities and dividing by two counts every row correctly.

Equations (952.5) and (952.17) now give
$\mathfrak a^2\le(\beta_Q+C_0\eta)(1+\eta)\Delta$.
In this regime $\beta_Q\le3/2$. In the other regime
$2/(1+\gamma_Q)\le3/2$. Enlarging an absolute constant proves the
amplitude part of (952.4).

Finally, the actual retained marginal and the displayed factor order give
$$
M_BM_B^*=R,\quad M_0M_0^*=A,\quad
\|M_B\|_2^2=\operatorname{Tr}
 B(Q^{-1/2}PQ^{-1/2}\otimes I_E)=1=\|M_0\|_2^2.
$$
Schatten Hölder applied to
$(M_B-M_0)M_B^*+M_0(M_B^*-M_0^*)$ yields
$\mathfrak e\le2\mathfrak a$, with no commutation of $P,Q$.
If $\Delta=0$, the same inequalities imply $\mathfrak a=\mathfrak e=0$.
The same upper estimates hold with the environmental marginal also prescribed.
$\square$

**Proposition 952.8 (Sharp uniform small-relative-radius limit).** Let
$C_a(\varepsilon)$ and $C_e(\varepsilon)$ be the suprema of
$\mathfrak a^2/\Delta$ and $\mathfrak e^2/\Delta$ over the class
(952.1) with $\Delta>0$ and
$$
0<\|D^{-1/2}(B-D)D^{-1/2}\|_{\mathrm{op}}\le\varepsilon.
$$
Then
$$
\boxed{\quad
\lim_{\varepsilon\downarrow0}C_a(\varepsilon)=3/2,\qquad
\lim_{\varepsilon\downarrow0}C_e(\varepsilon)=6.
\quad}
\tag{952.19}
$$
Both statements hold already for real symmetric data, and persist if $P$
is required to be faithful. The suprema prescribe the retained marginal.

*Proof.* Theorem 952.1 gives the uniform upper limits. For the lower
limits use the actual two-qubit family of Proposition 951.3:
$$
\begin{gathered}
Q_\delta=\operatorname{diag}(\delta,1)/(1+\delta),\quad
\psi=(1,1)^T/\sqrt2,\quad P=|\psi\rangle\langle\psi|,
\quad\tau=I_2/2,\\
W_0=\begin{pmatrix}0&1\\1&1\end{pmatrix},\quad X=\sigma_x,\quad
B_{t,\delta}=D_\delta+
\tfrac t2(Q_\delta^{1/2}W_0Q_\delta^{1/2})\otimes X,
\quad D_\delta=Q_\delta\otimes I_2/2.
\end{gathered}
$$
These are faithful for $0<\delta<1$, $0<t<1/4$, have actual retained
marginal $Q_\delta$, and have relative norm $t(1+\sqrt5)/2$. At each
fixed $\delta>0$ the actual amplitudes and loss are analytic near $t=0$.
The explicit coefficients checked in (944.25)–(944.27) and (951.8) are
$$
b_\delta=\left\|\frac1{\sqrt2}
 \begin{pmatrix}\sqrt\delta/(1+\sqrt\delta)\\
       1/(1+\sqrt\delta)+1/2\end{pmatrix}\right\|^2\to9/8,
\qquad \mathcal E_\delta\to3/4,
\qquad \|L_\delta\|_1^2=4b_\delta.
$$
Thus the successive fixed-$\delta$ directional limits of the two
quotients approach $3/2$ and six. Choose $\delta_n\downarrow0$ and
then at each fixed $\delta_n$ choose sufficiently small
$0<t_n<\min(1/4,1/n)$ to approximate both directional quotients within
$1/n$, with positive actual loss. This produces actual finite tuples of
vanishing relative norm and the required quotients. For every fixed
$\varepsilon>0$ their tail belongs to its supremum, proving the lower
limits in (952.19). Faithful sources follow by the continuous replacement
$P\mapsto(1-\rho)P+\rho I_2/2$ at each fixed tuple before choosing
$t_n$, with $\rho>0$ sufficiently small. All this uses real data.

The marginal distinction is concrete:
$$
\operatorname{Tr}_H B_{t,\delta}
=I_2/2+\frac{t}{2(1+\delta)}X\ne\tau\quad(t\ne0).
$$
Consequently the witness supplies sharpness in precisely the stated
retained-marginal class. $\square$

**Corollary 952.9 (Uniform spectral refinement through pole coalescence).**
Under (952.1), there is an absolute constant $C$ such that
$$
\mathfrak a^2\le\left(\frac3{2+\gamma_Q}+C\eta\right)\Delta,
\qquad
\mathfrak e^2\le\left(\frac{12}{2+\gamma_Q}+4C\eta\right)\Delta.
\tag{952.20}
$$
For any faithful $B$ with the retained marginal $Q$, the actual-row
identity also gives the bound $\mathfrak e^2\le 8\Delta/(1+\gamma_Q)$
without the relative-order hypothesis. In particular the coefficient
six holds at arbitrary loss whenever $\gamma_Q\ge1/3$.

*Proof.* Theorem 952.1 proves (952.20) for $\gamma_Q<1/3$. Write
$\gamma=\gamma_Q$ and consider $1/3\le\gamma<1$. Fix a source vector
from (952.6) and let $E$ denote its contribution before multiplication
by the source weight to the energy $\mathcal E_D$. For its ordered
positive input square roots $a<b$, let $c_i^X=(\sqrt X+i)^{-1}z_i/i$,
$i\in\{a,b\}$, and $C_i=(\sqrt B+i)^{-1}(\sqrt D+i)$. Formula (952.8)
with $X=D$ gives
$$
\|c_a^D+c_b^D\|^2\le\frac{2E}{1+\gamma},
\qquad (1-\gamma)\|c_b^D\|^2\le E.
$$
Since $\gamma=\log(b/a)/\sinh(\log(b/a))\ge1/3$, the ratio $b/a$ stays
in an absolute bounded interval. On that interval
$(b-a)/a\le C\sqrt{1-\gamma}$, by continuity and
$1-u/\sinh u=u^2/6+O(u^4)$ at $u=0$. By the Stieltjes
representation in Lemma 952.4, congruence by $\sqrt D+i$ gives
$\|C_i\|^2\le(1-\eta)^{-1}$.

Put $K=\sqrt B-\sqrt D$ and $T=B^{-1/2}(B-D)D^{-1/2}$.
Relative order yields $\|T\|\le\eta/\sqrt{1-\eta}$. The exact
mixed Sylvester equation gives $K_{xy}=xyT_{xy}/(x+y)$ in the
rectangular eigenbases of $\sqrt B$ and $\sqrt D$ at $x,y>0$.
Since $C_i=I-(\sqrt B+i)^{-1}K$, the matrix of $C_b-C_a$ is the
entrywise product of $T$ with
$$
(b-a)\frac{x}{(x+a)(x+b)}\frac{y}{x+y}.
$$
Decompose $y/(x+y)=1-x/(x+y)$. The part independent of $y$ has
operator Schur norm at most $(b-a)/a$. In the other part, use
$(x+y)^{-1}=\int_0^\infty e^{-tx}e^{-ty}\,dt$. The resulting bound
on the operator Schur norm is
$$
(b-a)\int_0^\infty\min\left(1,\frac{1}{e^2a^2t^2}\right)dt
\le C\frac{b-a}{a},
$$
by $x^2/((x+a)(x+b))\le\min(1,x^2/a^2)$ and
$\sup_{x>0} x e^{-tx}=1/(et)$. Hence
$\|(C_b-C_a)c_b^D\|\le C\eta\sqrt E$ with an absolute constant.
Using $c_i^B=C_i c_i^D$ and the bounds above gives
$$
\|c_a^B+c_b^B\|^2
\le\left((1-\eta)^{-1/2}\|c_a^D+c_b^D\|
            +C\eta\sqrt E\right)^2
\le\|c_a^D+c_b^D\|^2+C'\eta E.
$$
Summing the source weights and applying §951.2 and (952.5) proves
(952.20). At $\gamma=1$ the poles coincide. Combine them before the
same single-pole comparison or use the stronger direct bound from one
actual row. The last assertion follows from (952.8) evaluated in the
actual $B$-eigenbasis and the exact loss (949.5), which hold for every
faithful $B$ with the retained marginal specified above. $\square$

## 追加锚（本行以下为增补区）

## 953. Sharp collective testing at a finite accumulated Petz loss

Use the finite product-source setting of Theorem 952.1 and write
$T(U,V)=\|U-V\|_1/2$. The sample size is $N$, and all one-copy states
and spectra may depend on $N$. The relative radius is
$\eta=\|D^{-1/2}(B-D)D^{-1/2}\|_{\mathrm{op}}$.

**Theorem 953.1 (Exact collective critical curve).** For every sequence
with $\eta\to0$ and $N\Delta\to\lambda\in(0,\infty)$,

$$
\limsup_{N\to\infty} T(A^{\otimes N},R^{\otimes N})
\le \sqrt{1-e^{-3\lambda/2}}.
\tag{953.1}
$$

For each $\lambda>0$ there is a sequence of real two-qubit tuples
attaining equality in (953.1) as a limit. Its source has a pure retained
factor and the fixed tracial environmental factor. The reference has the
exact retained marginal $Q$ throughout. The resulting joint Helstrom
measurement has limiting equal-prior success
$(1+\sqrt{1-e^{-3\lambda/2}})/2$.

*Proof of the upper bound.* Vectorize the normalized amplitudes $M_0,M_B$
of (952.1) to purify $A,R$. The real part of their inner product is
$1-\mathfrak a^2/2$. Tensoring the purifications and applying trace-distance
contraction yields

$$
T(A^{\otimes N},R^{\otimes N})
\le\sqrt{1-\max(0,1-\mathfrak a^2/2)^{2N}}.
$$

Theorem 952.1 gives $\mathfrak a^2\le(3/2+O(\eta))\Delta$ with an absolute
constant. Taking the limit gives (953.1).

*Physical family.* Fix $p,\delta\in(0,1)$ and put

$$
\begin{gathered}
\psi=(\sqrt{1-p},\sqrt p)^{\mathsf T},\quad P=\psi\psi^{\mathsf T},
\quad Q=\operatorname{diag}(\delta,1)/(1+\delta),\quad \tau=I_2/2,\\
w=(1-p)^{-1/2},\quad w_2=p^{-1/2},\quad
W=\begin{pmatrix}0&w\\w&w_2\end{pmatrix},\quad X=\sigma_x,\\
B=Q\otimes I_2/2+(t/2)(Q^{1/2}WQ^{1/2})\otimes X.
\end{gathered}
$$

The radius is $|t|\|W\|_{\mathrm{op}}$. The reference is faithful when
this is below one, and $\operatorname{Tr}_E B=Q$ by $\operatorname{Tr}X=0$.
In the environmental $X$-basis let $s\in\{-1,1\}$ be the block sign. Set

$$
u(r)=\sqrt{Q+rQ^{1/2}WQ^{1/2}}\,Q^{-1/2}\psi,
\qquad
m=\langle\psi,W\psi\rangle=3\sqrt p,
\qquad
\phi(r)=u(r)/\sqrt{1+rm}.
$$

The two blocks of $A$ have weight $1/2$ and retained vector $\psi$. The
corresponding blocks of $R$ are $u(st)u(st)^{\mathsf T}/2$. In particular
$\|u(r)\|^2=1+rm$ and their conditional retained vectors are $\phi(st)$.
The mixed Sylvester equation gives

$$
u'(0)=\left(\frac{\sqrt\delta\,w\sqrt p}{1+\sqrt\delta},
              \frac{w\sqrt{1-p}}{1+\sqrt\delta}+\frac{w_2\sqrt p}{2}
        \right)^{\mathsf T}.
$$

Let $b_{\delta,p}=\|u'(0)\|^2$ and
$h_{\delta,p}=\|(I-P)u'(0)\|^2$. The exact normalization gives
$\langle\psi,u'(0)\rangle=m/2$, so at fixed $p$ as $\delta\downarrow0$,

$$
b_{\delta,p}\longrightarrow\frac94,
\qquad h_{\delta,p}=b_{\delta,p}-\frac{m^2}{4}
       \longrightarrow\frac94(1-p).
\tag{953.2}
$$

For the true loss let $E_{\delta,p}$ be the $D$-output quadratic form
of (952.5) on the direction $(B-D)/t$. In the $X$-basis the two signs
have the same energy. Each block is obtained from
$\operatorname{diag}(\delta,1)$ by multiplying both the reference and
direction by $1/[2(1+\delta)]$. Scaling the integration variable by
that factor cancels all powers of it. Explicitly,

$$
\begin{aligned}
 E_{\delta,p}=\int_0^\infty\Bigg[
 &\frac{\delta w^2p}{(x+\delta)(x+1)^2}
 +\frac{\delta w^2(1-p)}{(x+1)(x+\delta)^2}\\
 &+\frac{2\sqrt\delta\,w w_2\sqrt{p(1-p)}}{(x+\delta)(x+1)^2}
 +\frac{w_2^2p}{(x+1)^3}\Bigg]dx.
\end{aligned}
\tag{953.3}
$$

The first and third terms integrate to zero in the limit at fixed $p$
since the common reciprocal denominator has integral
$O(1+\log(1/\delta))$. For the second term put $x=\delta y$ and apply
dominated convergence with the integrable majorant $(1+y)^{-2}$ after
extracting $w^2(1-p)$. The last term integrates to $w_2^2p/2$. Thus
$E_{\delta,p}\to3/2$. By (952.5),
$\Delta/(t^2E_{\delta,p})\to1$ as the radius vanishes.

*Exact collective test and attaining sequence.* Under $A$ let
$s_1,\ldots,s_N$ be independent fair signs. Define

$$
L_N=\prod_{i=1}^N(1+s_i t m),\qquad
G_N=\prod_{i=1}^N |\langle\psi,\phi(s_i t)\rangle|^2.
$$

In each sign block the two conditional states are pure with a weight
ratio $L_N$ and squared overlap $G_N$. The trace norm of a weighted
rank-one difference $|a\rangle\langle a|-l|b\rangle\langle b|$ for unit
vectors is $\sqrt{(1+l)^2-4l|\langle a,b\rangle|^2}$, by its two
eigenvalues on their span and continuity in the collinear case. Hence

$$
T(A^{\otimes N},R^{\otimes N})
=\tfrac12\,\mathbb E\sqrt{(1+L_N)^2-4L_NG_N}.
\tag{953.4}
$$

The optimum test measures the environmental signs and then the positive
spectral projection of the weighted conditional difference.

At each fixed $(\delta,p)$ set $t=\sqrt{\lambda/(NE_{\delta,p})}$.
The loss sandwich gives $N\Delta\to\lambda$. The normalized conditional
vector has orthogonal derivative $(I-P)u'(0)$, so
$|\langle\psi,\phi(st)\rangle|^2=1-t^2h_{\delta,p}+O_{\delta,p}(|t|^3)$
for both signs. Therefore $G_N\to e^{-\lambda h_{\delta,p}/E_{\delta,p}}$
uniformly over sign strings. Expanding the log likelihood and applying
the sign central limit theorem gives

$$
\log L_N\ \xrightarrow{\mathrm{law}}\ \sqrt v Z-v/2,
\qquad v=\lambda m^2/E_{\delta,p},\qquad Z\sim\mathcal N(0,1).
$$

The integrand in (953.4) is bounded by $1+L_N$, and
$\mathbb E L_N^2=(1+t^2m^2)^N$ stays bounded. This justifies convergence
of the expectations. Taking $\delta\downarrow0$ at fixed $p$ gives
$v\to6p\lambda$ and $\lambda h_{\delta,p}/E_{\delta,p}\to
\frac32(1-p)\lambda$. Then $p\downarrow0$ makes the limiting lognormal
likelihood converge to one in $L^2$ and the squared overlap converge to
$e^{-3\lambda/2}$. Equation (953.4) gives equality in (953.1).

To obtain a single attaining sequence, select $p_j\downarrow0$ and for
each $j$ select $\delta_j>0$ small enough that the fixed-parameter
limiting distance is within $1/j$ of the upper curve. Choose increasing
thresholds $N_j$ such that for every $N\ge N_j$ at these fixed parameters,
the distance is within $1/j$ of its limit, the relative radius is below
$1/j$, and $|N\Delta-\lambda|<1/j$. Use the $j$-th pair when
$N_j\le N<N_{j+1}$. This retains the exact physical marginal and permits
the unbounded $w_2$ along the sequence. $\square$

**Corollary 953.2 (Loss of testing power under either register trace).**
The attaining sequence can be chosen so that the environmental-only
half-trace distance tends to zero and the retained-only half-trace
distance tends to $1-e^{-3\lambda/2}$. Both are strictly smaller than
the joint distance for every $\lambda>0$.

*Proof.* The environmental distance is $\frac12\mathbb E|1-L_N|$.
In the same ordered limits the lognormal likelihood converges to one in
$L^2$. The retained-only one-copy comparison is $P$ versus
$S_t=(u(t)u(t)^{\mathsf T}+u(-t)u(-t)^{\mathsf T})/2$. At fixed parameters,
$S_t=P+O(t^2)$, the orthogonal diagonal is $h_{\delta,p}t^2+O(|t|^3)$,
and the off-diagonal is $O(t^2)$ by cancellation of the linear term.
The smaller eigenvalue is $h_{\delta,p}t^2+O(|t|^3)$ and a diagonalization
in the $P$ basis uses a unitary $U_t=I+O(t^2)$ by the unit spectral gap.
For the diagonal state $D_t$ in that basis, the vectorized square root
of $D_t$ and its rotation by $U_t$ have overlap with real part
$1-\frac12\operatorname{Tr}D_t(U_t-I)^*(U_t-I)\ge1-O(t^4)$.
Thus the $N$-copy half-trace distance between $S_t$ and $D_t$ tends to zero
at fixed $\delta,p$ since $Nt^4\to0$. Comparing $P^{\otimes N}$ to
$D_t^{\otimes N}$ exactly gives $1-(1-\lambda_{\min}(S_t))^N$, which tends
to $1-e^{-\lambda h_{\delta,p}/E_{\delta,p}}$. Take the limits in (953.2)
and (953.3). The threshold choices can include the two reduced distances
alongside the joint distance. $\square$

## 追加锚（本行以下为增补区）

## 954. Ordinary Petz with both marginals prescribed at retained dimension two

Use the product-source setting of §952. Assume in addition that
$\operatorname{Tr}_H B=\tau$, so that $B$ and $D=Q\otimes\tau$ have
both marginals in common. Write $q_L\le q_H$ for the retained eigenvalues
and $\delta=q_L/q_H$. The uppercase labels $L,H$ on retained indices
refer to these eigenvalues. Environment indices below range over an
arbitrary eigenbasis of the faithful state $\tau$.

**Theorem 954.1 (Uniform gap and sharp collapsing-spectrum coefficient).**
In the directional setting of (950.1)–(950.2), require both
$\operatorname{Tr}_E V=0$ and $\operatorname{Tr}_H V=0$. There is an
absolute $c<3/2$ such that $b\le c\mathcal E$ for every tuple. With an
absolute $C$, for all sufficiently small $\delta>0$,

$$
b\le (1+C\rho(\delta))\mathcal E,
\qquad
\rho(\delta)=\sqrt\delta+(1+\log(1/\delta))^{-1/2}.
\tag{954.1}
$$

In the finite setting (952.1), with $0<\eta\le1/2$, the corresponding
bounds are

$$
\mathfrak a^2\le(c+C\eta)\Delta,
\qquad
\mathfrak a^2\le(1+C\rho(\delta)+C\eta)\Delta
\quad\text{for sufficiently small }\delta.
\tag{954.2}
$$

The full trace norm squared is at most $4\mathfrak a^2$. The limiting
coefficients one for $\mathfrak a^2/\Delta$ and four for
$\mathfrak e^2/\Delta$ in the joint regime $\eta,\delta\to0$ are sharp.
All upper bounds allow arbitrary complex joint coherences, arbitrary
source rank and arbitrary environmental dimension and spectrum.

*Proof of the upper bounds.* Resolve $P$ into orthonormal eigenvectors
$\psi_\alpha$ with probabilities $p_\alpha$. Fix $\alpha$ for a row
calculation. For output $(i,r)$ and input $(j,l)$, formula (951.7) and
the mixed Sylvester equation give the weighted reading coordinate

$$
c_{i,r;j,l}=
\frac{\sqrt{p_\alpha}\,\psi_{\alpha j}V_{ir;jl}}
 {\sqrt{q_j}(\sqrt{q_i\tau_r}+\sqrt{q_j\tau_l})}.
\tag{954.3}
$$

For each row $(i,r,l)$ let $a=c_{i,r;i,l}$ and
$z=c_{i,r;j,l}$ for $j\ne i$. Put $v=\sqrt{\tau_l/\tau_r}$,
$w=\sqrt{q_j/q_i}v$, and $h_x(s)=x/(s+x)$. The exact reading
contribution is $|a+z|^2$ and the loss contribution is

$$
E_i(r,l)=|a|^2+|z|^2+2\gamma_Q\operatorname{Re}(\bar a z)
          +2\|a h_v+z h_w\|^2_{L^2(ds/(1+s))}.
\tag{954.4}
$$

This is (951.2) at the actual output eigenvalue, with weight absorbed
by (954.3). Sum over all indices and both retained outputs to recover
$b$ and $\mathcal E$. With $S=\sum (|a|^2+|z|^2)$, the bare Gram term
in (954.4) gives $(1-\gamma_Q)S\le\mathcal E$. Take $\delta$ small enough
that $\gamma_Q\le1/2$. We then have

$$
b\le\mathcal E+2(1-\gamma_Q)\sum |az|.
\tag{954.5}
$$

The large-eigenvalue row has the exact reverse relation

$$
 |a_H(r,l)z_H(r,l)|=\sqrt\delta\,|a_L(l,r)z_L(l,r)|.
\tag{954.6}
$$

Indeed the two same-retained matrix entries have equal magnitude as
$V_{Hr;Hl}=-V_{Lr;Ll}$ and $V$ is Hermitian. Their normalized denominator
ratio contributes $\delta$ to (954.6). The cross-retained entry in the
reverse row is the conjugate of the original one. Its square-root sum
in (954.3) is identical and its input factor contributes
$\delta^{-1/2}$. Multiplying leaves identical source factors and
$\sqrt\delta$. This argument also covers zero source coordinates and
$r=l$ by direct multiplication. Summing gives
$\sum_{i=H}|az|\le\sqrt\delta\,S/2$.

For the small-eigenvalue rows write $R=\delta^{-1/2}$ and $J=\log R$,
so $w=Rv$. Take $J\ge4$. For rows with $v\ge e^{-J/2}$,
$w/\max(1,v)\ge e^{J/2}$. On $[\max(1,v),w]$ we have $h_w\ge1/2$.
Also, on the entire half-line above $\max(1,v)$,

$$
\int h_v(s)^2\frac{ds}{1+s}
\le\frac{v^2}{2\max(1,v)^2}\le\frac12.
$$

The inequality $|x+y|^2\ge |y|^2/2-|x|^2$ bounds the last term of (954.4) using the length in measure
$ds/(1+s)$ of the interval.

$$
 2\|a h_v+z h_w\|^2
 \ge \frac{|z|^2}{4}(J/2-\log2)-|a|^2.
$$

The bare Gram controls $|a|^2+|z|^2$ with factor at least $1/2$, so
$(1+J)|z|^2\le C E_L(r,l)$ in this first set of rows. In the other set,
$v<e^{-J/2}$, the reverse small-eigenvalue row has $v'=1/v>e^{J/2}$
and obeys that bound for its coordinate $z'$. On $[1,e^{J/2}]$ we have
$h_{v'}\ge1/2$ and $h_{Rv'}\le1$. Denoting this interval's measure by
$M\ge J/2-\log2$, the reverse row debt is at least
$M|a'|^2/4-2M|z'|^2$. Since $M\le J/2+1$ and $|a'|=|a|$, this yields
$(1+J)|a|^2\le C E_L(l,r)$. Reversal is injective. Cauchy–Schwarz in the
two sets gives $\sum_{i=L}|az|\le C\mathcal E/\sqrt{1+J}$. Together
(954.5)–(954.6) prove (954.1).

Choose $\delta_*>0$ so the coefficient in (954.1) is at most $5/4$
for $\delta\le\delta_*$. On $[\delta_*,1]$, Theorem 951.2 gives
$b\le 3\mathcal E/(2+\gamma(\delta_*))$, since $\gamma$ is increasing.
The maximum of these two bounds is an absolute $c<3/2$. For the finite
statements take $V=B-D$ in the same energy. The additive amplitude
estimates in §952 give $\mathfrak a^2\le b+C\eta\mathcal E$. Use
$\mathcal E\le(1+\eta)\Delta$ from (952.5) to obtain (954.2). Finally
$\mathfrak e\le2\mathfrak a$ by (952.3).

*Sharpness.* Take

$$
P=|L\rangle\langle L|,\quad \tau=I_2/2,\quad
Q=\operatorname{diag}(\delta,1)/(1+\delta),\quad
V=\tfrac12(Q^{1/2}\sigma_x Q^{1/2})\otimes\sigma_x.
\tag{954.7}
$$

Both partial traces of $V$ vanish and $B=D+tV$ has radius $|t|$.
In the environmental $\sigma_x$ basis, $A$ and $R$ have fair signs.
The conditional vector for $R$ is
$u(st)=\sqrt{Q+stQ^{1/2}\sigma_xQ^{1/2}}Q^{-1/2}|L\rangle$.
It is real and has norm one because $\langle L|\sigma_x|L\rangle=0$.
The mixed Sylvester derivative is
$u'(0)=(0,(1+\sqrt\delta)^{-1})^{\mathsf T}$. Thus
$b_\delta=(1+\sqrt\delta)^{-2}$ and the full trace derivative has norm
$2\sqrt{b_\delta}$. By the same positive loss identity as (953.3),

$$
\mathcal E_\delta=\delta\int_0^\infty
  \frac{ds}{(s+1)(s+\delta)^2}\longrightarrow1.
\tag{954.8}
$$

Use $s=\delta x$ and the majorant $(1+x)^{-2}$. At each fixed $\delta$
take $t$ sufficiently small that the actual quotients approach their
directional values. A diagonal sequence has $\eta,\delta\to0$ and
attains one and four, respectively. $\square$

**Corollary 954.2 (Collective testing with both marginals fixed).**
In the setting of Theorem 954.1, if $\eta\to0$ and $N\Delta\to\lambda>0$,

$$
\limsup T(A^{\otimes N},R^{\otimes N})\le\sqrt{1-e^{-c\lambda}}.
\tag{954.9}
$$

If also $\delta\to0$, the sharp upper curve is
$\sqrt{1-e^{-\lambda}}$. The two-qubit family (954.7) attains it with
both exact marginals.

*Proof.* Tensor the two purifications as in Theorem 953.1 and use
(954.2). For (954.7) at fixed $\delta$, choose
$t_N=\sqrt{\lambda/(N\mathcal E_\delta)}$. The exact loss comparison
gives $N\Delta\to\lambda$. Each sign likelihood equals one. The squared
conditional overlap in each sign is
$1-b_\delta t_N^2+O_\delta(|t_N|^3)$. Thus the product overlap tends
uniformly over all sign strings to
$e^{-\lambda b_\delta/\mathcal E_\delta}$. The block formula (953.4)
gives $\sqrt{1-e^{-\lambda b_\delta/\mathcal E_\delta}}$, attained by
the conditional rank-one Helstrom test. For $\delta_j\downarrow0$,
choose increasing $N_j$ so on each interval $N_j\le N<N_{j+1}$ all
three of the loss scaling, the trace distance and $|t_N|$ approach
their fixed-$\delta_j$ limits within $1/j$. Equations (954.7)–(954.8)
then give the joint sharp limit. $\square$

**Proposition 954.3 (A strict amplitude excess at finite spectra).**
There are real two-qubit directions with both exact marginals and
$b/\mathcal E>11/10$. In (954.1), the limit of the coefficient as
$\delta\to0$ gives no global upper constant one for the amplitude.

*Proof.* Normalize the weights $(10^{-4},1)$ and $(1,40000^2)$ to
obtain $Q$ and $\tau$. Let $P$ project onto the normalization of
$(1/2500,1)^{\mathsf T}$. In the environmental eigenbasis take
$V_{00}=V_{11}=0$ and take the two off-diagonal environmental blocks
$V_{01}=W$, $V_{10}=W^{\mathsf T}$, where

$$
W=\begin{pmatrix}-1&10/3\\-3/10&1\end{pmatrix}.
$$

The environmental placement gives $\operatorname{Tr}_E V=0$ and
$\operatorname{Tr}W=0$ gives $\operatorname{Tr}_H V=0$.
A positive joint reference results at sufficiently small $|t|$.
For the computation use the unnormalized weights and vector in (954.3).
Restoring their normalizations multiplies all coordinates by the same
positive factor and leaves the quotient unchanged. With the raw
coordinates, (954.4) gives

$$
\frac{7204}{10^{10}}<b_{\rm raw}<\frac{7205}{10^{10}},\qquad
\frac{6443}{10^{10}}<\mathcal E_{\rm raw}<\frac{6444}{10^{10}}.
\tag{954.10}
$$

These rational bounds can be computed as follows. In each of the four
rows, write $v_i$ for the square root of its $i$-th input pole divided
by the square root of its output eigenvalue. The Gram entry for
$v_i=x$, $v_j=y$ is

$$
\begin{cases}
2 & x=y=1,\\
1-2x/(x-1)+2x^2\log(x)/(x-1)^2 & x=y\ne1,\\
\displaystyle\frac{xy\log((y/x)^2)}{y^2-x^2}
    +2xy\frac{F(x)-F(y)}{y-x} & x\ne y,
\end{cases}
\qquad F(x)=\frac{\log x}{x-1},\quad F(1)=1.
$$

Multiply by the two rational reading coordinates and sum.
For (954.10), range-reduce each positive rational log argument by a
power of two to $1\le x\le2$ and set $u=(x-1)/(x+1)$. Use the first
32 terms of $2\sum_{j\ge0}u^{2j+1}/(2j+1)$ and bound the tail above by
$2u^{65}/(65(1-u^2))$. Apply the same bound at $x=2$ to restore the
removed powers of two. Interval addition with the signs of the rational
coefficients gives the second interval in (954.10). The first interval
uses the sum of squares of the rational row readings. The displayed
intervals give the claimed strict inequality. $\square$

## 追加锚（本行以下为增补区）

## 955. Exact coefficient four for perturbations preserving the environmental eigenspaces

**Theorem 955.1 (Sharp bound under environmental commutation).** Use
(950.1)–(950.2) and require both partial traces of $V$ to vanish. Suppose
$[V,I_H\otimes\tau]=0$. Then

$$
b\le\mathcal E,
\qquad \|L\|_1^2\le4\mathcal E.
\tag{955.1}
$$

Both coefficients are sharp over this class, already with a tracial
qubit environment. In particular (955.1) covers any faithful tracial
$\tau$ with arbitrary joint directions preserving both marginals.

*Proof.* If the retained spectrum is scalar, combine the coincident
poles in every row. The single-pole estimate gives $b\le\mathcal E$.
Otherwise write $R=\delta^{-1/2}>1$ and $\gamma=\gamma_Q$. Adopt the
coordinates of (954.3)–(954.4). Commutation with $I_H\otimes\tau$
forces every nonzero row to have $\tau_r=\tau_l$, so the same-retained
argument of $h$ is one. The cross-retained argument is $R$ in the
small-eigenvalue row and $R^{-1}$ in the large-eigenvalue row.

In the real part of the cross product, (954.6) strengthens to the
signed pairing

$$
\operatorname{Re}(\overline{a_H(r,l)}z_H(r,l))
=-R^{-1}\operatorname{Re}(\overline{a_L(l,r)}z_L(l,r)).
\tag{955.2}
$$

For a fixed source vector, put $d=V_{Hr;Hl}$, $f=V_{Hr;Ll}$ and
$$
D_0=\bigl(\sqrt{\tau_r}+\sqrt{\tau_l}\bigr)
    \bigl(\sqrt{q_H\tau_r}+\sqrt{q_L\tau_l}\bigr).
$$
The forward complex product from (954.3) is
$p_\alpha\bar\psi_{\alpha H}\psi_{\alpha L}\bar d f/(q_H\sqrt{q_L}D_0)$.
In the reverse low row the diagonal matrix entry is $-\bar d$ and the
cross entry is $\bar f$. Its complex product is
$-p_\alpha\bar\psi_{\alpha L}\psi_{\alpha H}d\bar f/(q_L\sqrt{q_H}D_0)$.
The first is $-R^{-1}$ times the conjugate of the second, which proves
(955.2) also when either source coordinate vanishes.

In $L^2(ds/(1+s))$ put $J(w)=\langle h_1,h_w\rangle$. For $w>0$,
$w\ne1$, direct partial fractions give

$$
J(w)=\frac{w}{w-1}\left(1-\frac{\log w}{w-1}\right),
\qquad J(w)+J(w^{-1})=1.
\tag{955.3}
$$

At $w=1$ use the continuous value $1/2$. Define $u=2J(R)$, so
$1\le u\le2$ by $h_1\le h_R\le1$ and
$\int h_1(s)\,ds/(1+s)=1$. The loss minus squared reading in a row is

$$
 |a|^2+2\|h_w\|^2|z|^2+2(\gamma-1+2J(w))\operatorname{Re}(\bar a z),
$$

using $2\|h_1\|^2=1$. Pair the high row $(r,l)$ with the low row $(l,r)$
using (955.2). After summing, the only cross terms are in the low rows,
with coefficient $2K$, where

$$
K=(1+R^{-1})(u-1)+(1-R^{-1})\gamma.
$$

Since $0\le\gamma\le1$ and $u\ge1$, we have $K\ge0$. Also $K\le u$ because
$K-u\le-(1-R^{-1})(1-\gamma)$ by $u\le2$. Cauchy–Schwarz gives
$u^2\le2\|h_R\|^2$. Thus the low-row form
$|a|^2+2\|h_R\|^2|z|^2+2K\operatorname{Re}(\bar a z)$ is positive
semidefinite. The high-row diagonal terms are nonnegative. Summing
proves $b\le\mathcal E$. The trace inequality follows from
$\|L\|_1\le2\sqrt b$, and the attaining family (954.7) commutes with
$I_H\otimes\tau$ and gives the two limits in (954.8). $\square$

**Corollary 955.2 (Finite relative radius and collective sharpness).**
In (952.1), require both marginals and $[B,I_H\otimes\tau]=0$. For an
absolute constant $C$,

$$
\mathfrak a^2\le(1+C\eta)\Delta,
\qquad \mathfrak e^2\le4(1+C\eta)\Delta.
\tag{955.4}
$$

The uniform coefficient in the limit $\eta\to0$ is sharp. For $N\Delta$
converging to any $\lambda>0$ and $\eta\to0$, the sharp upper collective
half-trace curve is $\sqrt{1-e^{-\lambda}}$ over this class, with arbitrary
retained spectra in the upper bound.

*Proof.* Apply (955.1) to $V=B-D$ and the additive amplitude comparison
from §952. The normalized vectorizations of the amplitudes have
purification overlap with real part $1-\mathfrak a^2/2$. By taking their
$N$-fold products and tracing out the purifying register,

$$
T(A^{\otimes N},R^{\otimes N})^2
\le1-\max\{0,1-\mathfrak a^2/2\}^{2N}.
$$

Together with (955.4), this gives the claimed curve. Equations
(954.7)–(954.8) and Corollary 954.2 supply the physical attaining
sequences. $\square$

## 追加锚（本行以下为增补区）

## 956. The exact effect of equal environmental multiplicities on the trace quotient

In the directional product-source setting of §954, let the environmental
space be $F\oplus G$ with $\dim F=\dim G=k$, where $k\ge1$. Fix positive
weights $f,g$ with $f+g=1$, and set
$\tau=\operatorname{diag}(fI_F,gI_G)/k$. The directions in this section
have a single off-diagonal environmental rectangle $W$ and its adjoint.
Precisely, $V_{FF}=V_{GG}=0$, $V_{FG}=W$, and $V_{GF}=W^*$, with
$\operatorname{Tr}_H W=0$. These conditions give both vanishing partial
traces of $V$.

**Theorem 956.1 (Equal multiplicities preserve the scalar trace optimum).**
Fix $f,g,Q$ and a pure retained source $P$. The exact supremum of
$\|L\|_1^2/\mathcal E$ over nonzero complex rectangles $W$ as above is
independent of $k$. Its value is the supremum for $k=1$. The same equality
holds when one takes the supremum over all retained densities $P$.

*Proof.* The tangent and the energy in (950.2) are linear in $P$.
Indeed
$L=S(Q^{-1/2}P\otimes\sqrt{\tau})+(P Q^{-1/2}\otimes\sqrt{\tau})S$.
For a pure-state decomposition $P=\sum_i p_iP_i$, triangle inequality
and weighted Cauchy–Schwarz give

$$
\frac{\|L(P)\|_1^2}{\mathcal E(P)}
\le\sum_i p_i\frac{\|L(P_i)\|_1^2}{\mathcal E(P_i)}
\le\max_i\frac{\|L(P_i)\|_1^2}{\mathcal E(P_i)}.
$$

For a nonzero rectangle the energy denominators are positive by the
both-marginal zero-loss assertion in §950. It suffices to prove the claim
at fixed pure $P=|\psi\rangle\langle\psi|$. Diagonalize $Q$. By choosing
phases in its eigenbasis, take $\psi$ real. Use the real orthonormal basis
$(\psi,\psi^\perp)$ for the two retained output coordinates of each block.

Choose a real basis $W_j$ of traceless $2\times2$ matrices for
$j=1,2,3$ and write $W=\sum_j W_j\otimes X_j$. For $k=1$, write
$\mathbf E$ for the positive definite real symmetric energy matrix on
the three coefficients. It is real by the real entrywise Sylvester
formula and the actual resolvent integral (950.2). For a scalar
rectangle $W$ the solution in its $FG$ block is

$$
S(W)_{ij}=\frac{W_{ij}}{\sqrt{fq_i}+\sqrt{gq_j}},\qquad
C(W)=\sqrt g\,S(W)Q^{-1/2}P+\sqrt f\,P Q^{-1/2}S(W),
\tag{956.1}
$$

where the indices of $S(W)$ refer to the $Q$ eigenbasis. Denote by $C_j$
the matrix $C(W_j)$ expressed in the output basis. There the bottom
right entry of every $C_j$ vanishes. Let $R$ be the real $3\times3$
matrix whose $j$-th column gives the other three entries of $C_j$ in
order $(11,12,21)$.

At multiplicity $k$, both spectral weights of $\tau$ are divided by $k$.
The Sylvester block scales by $\sqrt k$ and the source square-root
factors by $1/\sqrt k$. In the energy, scale the integration variable
by $1/k$. The source scales by $1/k$, the three resolvents scale by $k$
and the integration measure scales by $1/k$. Thus

$$
 L_{FG}=\mathcal C(X)=\sum_j C_j\otimes X_j,
 \qquad\|L\|_1=2\|\mathcal C(X)\|_1,
 \qquad\mathcal E=k\sum_{i,j}\mathbf E_{ij}
                       \operatorname{Tr}(X_i^*X_j).
\tag{956.2}
$$

Put $K=R\mathbf E^{-1}R^{\mathsf T}$. Trace duality for the square
matrix $\mathcal C(X)$ uses a unitary $U$ on a $2k$-dimensional space
by the polar decomposition. Write $U_a$ for its blocks in positions
$(11,12,21)$. Optimize first over $X$ in the positive energy ellipsoid
in (956.2), by Hilbert–Schmidt duality. The squared support function
is computed by applying $\mathbf E^{-1/2}$ to the three dual blocks
$\sum_a R_{aj}U_a$. Consequently the exact quotient supremum is

$$
 \frac4k\sup_{U\ \mathrm{unitary}}
              \sum_{a,b}K_{ab}\operatorname{Tr}(U_a^*U_b).
\tag{956.3}
$$

The normalized Gram matrix $G_{ab}=\operatorname{Tr}(U_a^*U_b)/k$
is positive semidefinite. Unitarity gives its diagonal as
$(1-s,s,s)$ with $s\in[0,1]$, since the squared Hilbert–Schmidt norms
in each block row and each block column sum to $k$.

For any fixed such diagonal, every linear functional of $G$ attains
its maximum on a Gram matrix of rank one. To see this, factor an extreme
Gram matrix as $Y^*Y$ with $Y$ of full row rank $r$. If $r\ge2$, the
real vector space of Hermitian $r\times r$ matrices has dimension
$r^2>3$. There is a nonzero Hermitian matrix $H_0$ for which the three
columns $y_a$ of $Y$ satisfy $y_a^*H_0y_a=0$. Then
$Y^*(I\pm\epsilon H_0)Y$ give distinct positive semidefinite Gram
matrices with the same diagonal for small $\epsilon>0$. Full row rank
ensures that the two matrices differ. This contradicts extremality,
and the constraint set is compact.

Every resulting rank-one Gram is realized by the first three entries
$a,b,c$ of a scalar $2\times2$ unitary. In fact
$|a|^2=1-s$ and $|b|^2=|c|^2=s$. For $s>0$, complete the unitary by
$d=-\bar a c/\bar b$. For $s=0$, choose $|d|=1$. The maximum normalized
objective in (956.3) is therefore bounded by the scalar unitary
maximum. Conversely, repeating a scalar rectangle as $W\otimes I_k$
multiplies its trace norm by $k$ and its energy by $k^2$ in (956.2).
The quotient is unchanged. $\square$

**Corollary 956.2 (A pair of exact real matrix tests).** Use (956.1)
and let $w\in\mathbb R^3$ be the coefficients of a real scalar
rectangle. Define real symmetric matrices $M_+$ and $M_-$ by

$$
 w^{\mathsf T}M_\pm w
 =\|C(W)\|_2^2\pm2\det C(W)
 =(C_{11}\pm C_{22})^2+(C_{12}\mp C_{21})^2.
$$

At fixed pure $P$ the exact supremum in Theorem 956.1 is

$$
4\max\{\lambda_{\max}(M_+,\mathbf E),\lambda_{\max}(M_-,\mathbf E)\},
\tag{956.4}
$$

where the eigenvalues are those of the real generalized symmetric
eigenproblem. For these data the coefficient is at most four exactly
when both $\mathbf E-M_+$ and $\mathbf E-M_-$ are positive semidefinite.

*Proof.* For every complex $2\times2$ matrix the trace norm squared is
its Hilbert–Schmidt norm squared plus twice the modulus of its determinant.
Rotate the scalar rectangle by an overall phase making the determinant
of $C(W)$ real and nonnegative. Write the resulting coefficient vector
as $x+iy$ with real $x,y$. Since the coefficient map is real,

$$
 \|C(W)\|_1^2=x^{\mathsf T}M_+x+y^{\mathsf T}M_-y,
 \qquad
 \mathcal E=x^{\mathsf T}\mathbf E x+y^{\mathsf T}\mathbf E y.
$$

This gives the upper bound in (956.4). A real generalized eigenvector
for a largest eigenvalue of either sign attains it, since the absolute
determinant gives at least the signed determinant for that sign. Apply
Theorem 956.1 to pass to every balanced multiplicity. $\square$

## 追加锚（本行以下为增补区）

## 957. An explicit spectral bound with both marginals prescribed

**Theorem 957.1 (Uniform quantitative gap from six).** In the
both-marginal directional setting of Theorem 954.1, put
$\rho_Q=483/(323+160\gamma_Q)$. Then

$$
b\le\rho_Q\mathcal E,
\qquad \|L\|_1^2\le \frac{1932}{323+160\gamma_Q}\mathcal E.
\tag{957.1}
$$

The latter coefficient is at most $1932/323<6$, uniformly over the
retained spectrum, the environmental spectrum and dimension, and the
complex source and direction. The finite analogues from §952 are
$\mathfrak a^2\le(\rho_Q+C\eta)\Delta$ and
$\mathfrak e^2\le4(\rho_Q+C\eta)\Delta$ with an absolute constant $C$.

*Proof.* Use the physical rows (954.3)–(954.4). For a small-retained-
eigenvalue row and its reversal, the same-retained coefficients have
equal modulus. After choosing row phases, divide by this common modulus
to write the two reading pairs as $(1,b_0)$ and $(1,c_0)$. If the common
modulus vanishes the energy already controls the squared reading.
After exchanging the two rows if necessary, their first square-root
pole arguments are $u\ge1$ and $1/u$. The first row's second argument
$v$ satisfies $v\ge u$, since the retained output is the smaller one.

Write $N_0=|1+b_0|^2+|1+c_0|^2$, and let $T_\theta$ be the sum of the
two exact row energies with the bare Gram correlation replaced by
$\theta$ and the debt functions held fixed. We show

$$
3T_0-2N_0\ge N_0/161.
\tag{957.2}
$$

Imaginary parts contribute nonnegative terms to the difference of the
two sides of (957.2). In each row they add a multiple of the squared
imaginary part with coefficient $3-2-1/161$ plus its nonnegative debt.
It suffices to take $b_0,c_0$ real. Use the measure $ds/(1+s)$ for all
function norms below.

If $b_0\ge0$, then $h_u+b_0h_v\ge(1+b_0)h_1$ pointwise, and
$\|h_1\|^2=1/2$. Keeping this part of the first row's debt gives
$T_0\ge3+2b_0+2b_0^2+c_0^2$. Therefore

$$
3T_0-2N_0\ge1+2b_0+4b_0^2+(c_0-2)^2\ge N_0/12.
$$

For the last inequality, use
$N_0\le2(1+b_0^2)+10((c_0-2)^2+1)$ by completing squares.

If $b_0=-d<0$, then $h_u-dh_v\ge h_1-d$ wherever $h_1>d$. The lower
bound on its squared norm is

$$
J(d)=\int_d^1 (x-d)^2\,\frac{dx}{x}
 =\frac12-2d+\frac32d^2-d^2\log d
 \quad(0<d\le1),
$$

by substituting $x=h_1(s)$ in the positive part integral. For $d\ge1$
set $J(d)=0$ and use the continuous value at zero. Thus
$3T_0-2N_0\ge(c_0-2)^2+H(d)$, where
$H(d)=d^2+4d-2+6J(d)$. For $d\ge1/2$, the bound
$H(d)\ge d^2+4d-2\ge(1+d^2)/5$ follows from the endpoint and monotonicity.
For $0<d\le1/2$, use $-\log d\ge2(1-d)/(1+d)$. Direct substitution gives

$$
16(1+d)\left(H(d)-\tfrac{1+d^2}{16}\right)
 \ge 15-113d+223d^2-33d^3
 \ge \tfrac{11}{64}-\tfrac{123}{16}x+190x^2>0,
 \qquad x=d-\tfrac14.
$$

The second inequality follows by expanding in $x$ and using
$|x|\le1/4$. The final quadratic has discriminant $-18311/256$.
Including the continuous endpoint gives $H(d)\ge(1+d^2)/16$ for all
$d\ge0$. Put $z=c_0-2$ and $A_0=1+d^2\ge1$. Completing squares gives
$N_0\le A_0+(z+3)^2\le161(z^2+A_0/16)$, proving (957.2).

At auxiliary correlation one the bare Gram is the squared reading, so
$T_1\ge N_0$. Interpolation with (957.2) gives
$T_{\gamma_Q}\ge (323+160\gamma_Q)N_0/483$. Sum over the actual
small-retained-eigenvalue pairs, counting each row and each fixed point
with its proper weight as in (951.7). If $b_L,\mathcal E_L$ denote the
two sums, this gives $b_L\le\rho_Q\mathcal E_L$.

Let $C_L$ and $C_H$ be the totals of $2\operatorname{Re}(\bar a z)$ on
the two retained output levels. The signed relation (955.2) follows
by the explicit denominator computation after that equation, which
uses the identical forward and reverse square-root sums and remains
valid for unequal environmental eigenvalues. Thus
$C_H=-\sqrt\delta C_L$. The exact energy minus squared amplitude on
each output level is the nonnegative debt sum minus
$(1-\gamma_Q)C_L$ or $(1-\gamma_Q)C_H$. If $C_L\le0$, their sum is
nonnegative and $b\le\mathcal E$. If $C_L>0$, then $C_H<0$ and
$b_H\le\mathcal E_H$. Since $0\le\gamma_Q\le1$ gives $\rho_Q\ge1$, both cases yield
$b_L+b_H\le\rho_Q(\mathcal E_L+\mathcal E_H)$.
For a scalar retained spectrum, the single-pole bound gives the
same result with $\rho_Q=1$. The trace conversion follows from
$\|L\|_1\le2\sqrt b$. Apply the uniform additive comparison in §952
with $V=B-D$ for the finite bounds. $\square$

## 追加锚（本行以下为增补区）

## 958. A finite semidefinite problem for rectangular environmental multiplicities

Keep the retained qubit and the two scalar weights $f,g$ from §956. For
this section the respective environmental multiplicities are $m,n$ with
$1\le m\le n$. Use the normalized state
$\tau=\operatorname{diag}(fI_m,gI_n)/Z$, where $Z=mf+ng$. The direction
has only an off-diagonal block $W$ from $H\otimes G$ to $H\otimes F$ and
its adjoint, with $\operatorname{Tr}_H W=0$ as in §956. Fix pure $P$ and
use the real symmetric matrix $K=R\mathbf E^{-1}R^{\mathsf T}$ computed
from the scalar data $f,g,P,Q$ in that section.

**Theorem 958.1 (Exact reduction when $n\ge2m$).** Define $S(K)$ as the
maximum of $\sum_{i,j}K_{ij}G_{ij}$ over Hermitian matrices with

$$
G\succeq0,\qquad G_{11}+G_{22}=1,\qquad
H(G)=\begin{pmatrix}G_{22}&-G_{13}\\-G_{31}&1-G_{33}\end{pmatrix}\succeq0.
\tag{958.1}
$$

Then for all $m\le n$,

$$
\sup_{W\ne0}\frac{\|L\|_1^2}{\mathcal E}\le\frac{4m}{mf+ng}S(K).
\tag{958.2}
$$

Equality holds for every $n\ge2m$. At fixed $f,g,P,Q$, the largest
optimum among these more unequal multiplicities is attained at
$(m,n)=(1,2)$. The same reduction of the multiplicities holds after
optimizing over all source densities.

*Proof.* In the three coefficient matrices $X_j$ of $W$, the squared
energy becomes $Z\sum_{i,j}\mathbf E_{ij}\operatorname{Tr}(X_i^*X_j)$
and $L_{FG}=\sum_j C_j\otimes X_j$. This is the same normalization
calculation as (956.2), with $Z$ in place of $k$. By rectangular polar
factorization the trace pairing of the latter matrix may be maximized
against $U$ with $UU^*=I_{2m}$. Indeed the singular vectors of a matrix
of size $2m$ by $2n$ can be extended to orthonormal families of length
$2m$ on both sides. Cauchy–Schwarz in the positive energy ellipsoid as
in (956.3) therefore gives the quotient supremum as

$$
\frac4Z\sup_{UU^*=I_{2m}}\sum_{a,b}K_{ab}\operatorname{Tr}(U_a^*U_b),
\tag{958.3}
$$

where $U_a$ runs over the $(11,12,21)$ blocks. Write
$U=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ with
blocks of size $m$ by $n$. Its normalized row Gram on $(A,B,C)$ has
entries $G_{ab}=\operatorname{Tr}(U_aU_b^*)/m$. It is positive
semidefinite and $G_{11}+G_{22}=1$ by the first block-row normalization.
The second block-row normalization gives
$\operatorname{Tr}(DD^*)/m=1-G_{33}$. Orthogonality of the block rows
is $AC^*+BD^*=0$, so $H(G)$ in (958.1) is exactly the normalized row
Gram on $(B,D)$. Since $K$ is real symmetric, its objective also equals
the normalized pairing in (958.3), proving (958.2).

The set in (958.1) is compact. Its diagonal entries are in $[0,1]$ and
its off-diagonal entries are bounded by the Gram Cauchy–Schwarz
inequality. Choose an extreme maximizer. It has rank at most two. If
it had rank three, one could perturb the $(1,2)$ and $(2,1)$ entries
by small opposite pairs of real increments, preserving the diagonal
and $H(G)$ and keeping positive definiteness. This would contradict
extremality.

Realize such an optimal $G$ as the row Gram of $a,b,c\in\mathbb C^2$.
Realize $H(G)$ as the row Gram of $b',d'\in\mathbb C^2$. The norms of
$b,b'$ are equal. A common right unitary on the latter two vectors
maps $b'$ to $b$, with the zero case included. Denote the transformed
second vector by $d$. The resulting two rows $[a\ b]$ and $[c\ d]$
are orthonormal by (958.1). This gives a $2$ by $4$ matrix with
orthonormal rows, which realizes the optimal $G$ in (958.3) for
$(m,n)=(1,2)$. Tensor its blocks by $I_m$ and pad each block with zero
columns when $n\ge2m$. The resulting matrix has the required orthonormal
rows and the same normalized Gram. An attaining direction can be obtained by taking
$X_j=\sum_a(\mathbf E^{-1}R^{\mathsf T})_{ja}U_a$. The bare energy
and the trace pairing against $U$ both equal
$\sum_{a,b} K_{ab}\operatorname{Tr}(U_a^*U_b)=mS(K)$. If this value is
zero, the upper bound gives zero for every nonzero direction. Otherwise
the displayed direction attains (958.2). Its retained trace vanishes
by the choice of coefficient matrices $W_j$.

For $n\ge2m$ the formula depends on $n/m$ only through
$4S(K)/(f+(n/m)g)$, which is nonincreasing in $n/m$. For a mixed source,
the squared-trace-over-energy inequality for a pure-state decomposition
from Theorem 956.1 again reduces the joint source optimum to pure
sources. This proves both claims about the multiplicities. Interchanging
the two environmental spaces gives the corresponding statement for
$m\ge2n$, with their associated weights interchanged. $\square$

**Corollary 958.2 (Exact multiplicity formula for an eigenvector source).**
Let $P$ project onto the first retained eigenvector of $Q$, with its
positive eigenvalue denoted by $q_1$ and the other by $q_2$. Define

$$
\begin{gathered}
F(t)=\frac{(\sqrt t-1)^2}{t-1-\log t},\qquad F(1)=\tfrac12,\\
k_A=\frac{g-f}{\log(g/f)},\qquad
k_B=fF\!\left(\frac{gq_2}{fq_1}\right),\qquad
k_C=gF\!\left(\frac{fq_2}{gq_1}\right),
\end{gathered}
$$

with $k_A=1/2$ at $f=g$. The exact quotient supremum is $4\nu_{m,n}/Z$,
where

$$
\nu_{m,n}=\begin{cases}
\max\{m(k_B+k_C),\ (n-m)k_A+(2m-n)k_B+mk_C,\
                 mk_A+(n-m)k_C\},&m\le n\le2m,\\
m\bigl(\max\{k_A,k_B\}+k_C\bigr),&n\ge2m.
\end{cases}
\tag{958.4}
$$

In particular the full-trace coefficient is at most four for every
multiplicity in this rectangle class and every source commuting with
$Q$. The coefficient four is sharp over the class, by the tracial
qubit environment in (954.7).

*Proof.* Take the output basis of (956.1) to be the retained
eigenbasis. Its first source coordinate is one and the second is zero.
The $11,12,21$ entries of $C$ then involve the diagonal, upper
off-diagonal and lower off-diagonal coefficients of $W$ separately.
The energy also has no cross terms because only one input pole
contributes in each row. For $a,c>0$, the integral

$$
\int_0^\infty\frac{ds}{(s+a)^2(s+c)}
=\frac{(c-a)/a-\log(c/a)}{(c-a)^2}
$$

follows by differentiating the two-resolvent integral in $a$.
Use its continuous value at $c=a$. For the diagonal coefficient of
$W$, the tangent entry in (956.1) is $W_{11}/q_1$. The corresponding
energy coefficient is $q_1^{-2}\log(g/f)/(g-f)$ after summing the two
environmental directions. For $C_{12}$ the reading is
$\sqrt f W_{12}/[\sqrt{q_1}(\sqrt{fq_1}+\sqrt{gq_2})]$. Its energy
coefficient is $f$ times the displayed integral at
$(a,c)=(fq_1,gq_2)$. The $21$ entry gives the same calculation with
$f,g$ interchanged. Thus $K=\operatorname{diag}(k_A,k_B,k_C)$.

For the coisometry in (958.3) put $a_0=\|A\|_2^2$ and $c_0=\|C\|_2^2$.
The objective is $k_Aa_0+k_B(m-a_0)+k_Cc_0$. Both norms squared are
between zero and $m$, and $a_0+c_0\le n$ because the first block
column is a contraction. At each $a_0$, maximize over $c_0$ by
choosing $c_0=\min(m,n-a_0)$. For $n\le2m$ the piecewise linear upper
bound is maximized at $a_0\in\{0,n-m,m\}$. For $n\ge2m$ the two
endpoints suffice. All these corner pairs are attained by a partial
permutation coisometry. Assign $a_0$ of the first $m$ rows and $c_0$
of the last $m$ rows to distinct columns in the first block column,
and assign the remaining rows to distinct columns in the other block
column. The number assigned to either block column is at most $n$
for these corners. This proves (958.4).

The scalar inequality $\sqrt t-1\ge\log\sqrt t$ gives $F(t)\le1$,
and the logarithmic mean $k_A=\int_0^1 f^u g^{1-u}\,du$ is at most
$(f+g)/2$. Hence the dual objective is at most
$a_0+f(m-a_0)+gc_0\le fm+gn$. Decompose a commuting density $P$ into
retained eigenvector sources and apply the convexity bound of Theorem
956.1. The case $m>n$ follows by swapping the two spaces. $\square$

## 追加锚（本行以下为增补区）

## 959. Qubit channel Grams and a quantitative obstruction at intermediate multiplicity

Let $U$ be a $2m$ by $2n$ coisometry, $1\le m\le n$. Write its
four $m$ by $n$ blocks as $A,B,C,D$ in row order, and let $\Gamma$ be
their normalized row Gram,
$\Gamma_{ij}=\operatorname{Tr}(U_i U_j^*)/m$ for $(U_i)=(A,B,C,D)$.
For a two-qubit matrix indexed by $(a,b),(a',b')$, use
$(\operatorname{Tr}_2\Gamma)_{a,a'}=\sum_b\Gamma_{(a,b),(a',b)}$ and
$(\operatorname{Tr}_1\Gamma)_{b,b'}=\sum_a\Gamma_{(a,b),(a,b')}$. The
constraints $UU^*=I_{2m}$ and $U^*U\preceq I_{2n}$ give

$$
\Gamma\succeq0,\qquad \operatorname{Tr}_2\Gamma=I_2,
\qquad \operatorname{Tr}_1\Gamma\preceq(n/m)I_2.
\tag{959.1}
$$

For the second relation on the marginals, the normalized block trace
of $U^*U$ is the transpose of $\operatorname{Tr}_1\Gamma$, which
preserves the positive semidefinite order. These conditions retain all
four blocks of the trace-dual problem of §958.

**Theorem 959.1 (Equal multiplicities at each fixed source).** In the
physical setting of Theorem 956.1, the supremum of
$\|L\|_1^2/\mathcal E$ at multiplicities $(k,k)$ equals that at $(1,1)$
for every fixed retained density $P$, including mixed densities. For
$n\ge2m$ the quotient at fixed $P$ is exactly
$4m/(mf+ng)$ times the maximum of $\sum_{a,b}K_{ab}\Gamma_{ab}$
over $\Gamma\succeq0$ with $\operatorname{Tr}_2\Gamma=I_2$.
Here $K=R\mathbf E^{-1}R^{\mathsf T}$ uses all four entries of the
scalar tangent, with $R$ defined in the proof.

*Proof.* The energy and Sylvester scaling in (956.2) applies to any
fixed $P$. Keep all four entries of each scalar tangent $C_j$ as the
columns of a $4$ by $3$ matrix $R$. In the $Q$ eigenbasis a diagonal
phase choice makes $P$ real, so $R$ and the positive definite energy
matrix $\mathbf E$ are real. Set $K=R\mathbf E^{-1}R^{\mathsf T}$.
The trace-duality argument of (956.3), now with all four blocks,
gives the quotient supremum as
$4\sup_{U\ \mathrm{unitary}}\sum_{a,b}K_{ab}\Gamma_{ab}$, with
$m=n=k$. Since $\operatorname{Tr}\Gamma=2$, both marginals in (959.1)
are the identity. Hence $\Gamma$ is the Choi matrix, in the output
then input ordering, of a bistochastic qubit channel. Explicitly, a
Gram factorization gives matrices $S_i\in M_2$ such that
$\Gamma=\sum_i\operatorname{vec}(S_i)\operatorname{vec}(S_i)^*$,
with $\sum_i S_i S_i^*=\sum_i S_i^*S_i=I_2$.

Every such qubit channel is a convex combination of unitary channels.
To recall the argument, its action on the traceless Hermitian matrices
is a real $3$ by $3$ matrix in the Pauli basis. A real singular value
decomposition, with determinant signs absorbed into the diagonal,
reduces this action to a real diagonal by pre- and post-rotations in
$\mathrm{SO}(3)$. Both rotations are implemented by conjugation by
qubit unitaries. In the diagonal case the channel is a signed sum of
conjugations by the four Pauli matrices, including the identity. Its
coefficients are the inverse transform of the diagonal eigenvalues
under the four Pauli sign patterns. In the Choi matrix these are
coefficients of the orthogonal rank-one projections onto the four
normalized Pauli vectorizations, with a common factor two. Choi
positivity makes the coefficients nonnegative, and preservation of
the identity makes their sum one. Undo the two rotations to obtain
the unitary mixture for the original channel.

In particular $\Gamma$ is a convex combination of the row Grams of
scalar unitaries. The maximum of its linear objective is bounded by
the scalar unitary maximum. Conversely, repeat any scalar direction
as $W\otimes I_k$, which multiplies the trace norm by $k$ and the
energy by $k^2$. This gives equality for equal multiplicities.

For $n\ge2m$ the column inequality in (959.1) follows from positivity
and $\operatorname{Tr}\Gamma=2$. The same trace-dual calculation,
using coisometries and energy normalization $Z=mf+ng$ as in (958.3),
gives the claimed expression as an upper bound. Choose an extreme
maximizing Gram over $\operatorname{Tr}_2\Gamma=I_2$. It has rank at
most two. If its rank were $r\ge3$, the real dimension $r^2$ of
Hermitian perturbations on its support would exceed the four real
row-marginal constraints. A nonzero perturbation in their kernel
could be added and subtracted in small multiples, keeping positivity.
Factor an optimal Gram of rank at most two as the row Gram of four
vectors in $\mathbb C^2$. Arranged in two block rows they make a
$2$ by $4$ coisometry because the row marginal is the identity.
Tensor the blocks by $I_m$ and pad the columns to $n$. Its Gram is the
optimal one, which gives an attaining direction by the ellipsoid
calculation of §958. $\square$

**Proposition 959.2 (A rank constraint beyond the row and column marginals).**
Suppose $m\le n<2m$, and write the block rows of a coisometry as
$(X,V)$ and $(Y,W)$. For $0<s<1$ set $p=1-s^2$ and let

$$
v_0=\frac{\|V\|_2^2}{m},\qquad
w_0=\frac{\|W-sX\|_2^2}{m},\qquad
\alpha=1+\sqrt{2/p}+s^2/p,\qquad \beta=(1+s)/p.
$$

Then every such coisometry satisfies

$$
 \alpha\sqrt{v_0}+\beta\sqrt{w_0}\ge\sqrt{2-n/m}.
\tag{959.2}
$$

In particular $2(\alpha^2 v_0+\beta^2 w_0)\ge2-n/m$ is a necessary
linear inequality in the normalized block Gram. It also applies after
any common unitary rotation of the two retained block rows.

*Proof.* The $2m$ by $n$ matrix $T$ with row blocks $X,Y/\sqrt p$ has
rank at most $n$. Consequently
$\|I-TT^*\|_2\ge\sqrt{2m-n}$. The coisometry identities give
$XX^*=I-VV^*$, $XY^*=-VW^*$ and $YY^*=I-WW^*$. Every block is a
contraction. The top diagonal defect of $TT^*$ has Hilbert–Schmidt
norm at most $\|V\|_2$ and the two off-diagonal defects together have
norm at most $\sqrt{2/p}\|V\|_2$. For the last diagonal block write

$$
 WW^*-s^2I=(WW^*-s^2XX^*)-s^2 VV^*.
$$

The norm of the first term is at most $(1+s)\|W-sX\|_2$. Combine the
block estimates by the triangle inequality and divide by $\sqrt m$
to obtain (959.2). The linear inequality follows from Cauchy–Schwarz.
A unitary on the retained output preserves coisometry. $\square$

**Corollary 959.3 (A strict gap for a positive three-block objective).**
For $23/16\le n/m<2$, there is a positive definite real $3$ by $3$
matrix $K_0$ for which maximization over (959.1) strictly exceeds
maximization over physical coisometries. Its physical objective gap
is at least $(2m-n)/(49m)$. Here the objective is the real pairing
of $K_0$ with the first three blocks of $\Gamma$ in row order.

*Proof.* Set $s=3/4$, $p=7/16$, $\rho=2/s=8/3$ and

$$
 K_0=\begin{pmatrix}19&-8/3&1\\-8/3&98/9&-8/3\\1&-8/3&1\end{pmatrix}.
$$

Its Schur complement at the last diagonal entry is
$\operatorname{diag}(18,34/9)$. Define the nonnegative Gram quantities
$P_1=\|A+C+\rho B\|_2^2/m$ and $P_2=\|B+D\|_2^2/m$ using any
Gram realization of (959.1). The row marginal gives
$\Gamma_{11}+\Gamma_{22}=1$, $\Gamma_{33}+\Gamma_{44}=1$ and
$\Gamma_{13}+\Gamma_{24}=0$. Direct expansion shows that the
objective equals $22-P_1-2P_2$.

For orthonormal scalar row vectors $x,y\in\mathbb C^2$, take the Gram
of the four rows

$$
 a=(x-\sqrt p\,y)/\sqrt2,\quad b=-sx/\sqrt2,\quad
 c=(x+\sqrt p\,y)/\sqrt2,\quad d=sx/\sqrt2.
$$

Its row marginal is $I_2$. Rotating the retained rows gives blocks
$(x,0)$ and $(\sqrt p\,y,sx)$, from which its column marginal is
$\operatorname{diag}(1+p,1-p)$. Thus it satisfies (959.1). It has
$P_1=P_2=0$ and attains the relaxed maximum $22$.

For a physical coisometry use the same rotation, writing
$X=(A+C)/\sqrt2$, $V=(B+D)/\sqrt2$, $Y=(C-A)/\sqrt2$ and
$W=(D-B)/\sqrt2$. Then
$\|V\|_2=\sqrt{mP_2/2}$ and
$\|W-sX\|_2\le\|V\|_2+(\sqrt2/\rho)\sqrt{mP_1}$.
For these parameters $\beta=4$, $\sqrt{2/p}<9/4$ and $s^2/p<4/3$.
As $\beta\sqrt2/\rho<9/4$, substituting in (959.2) gives
$\sqrt{2m-n}\le7\sqrt{m(P_1+2P_2)}$. Therefore the physical
objective is at most $22-(2m-n)/(49m)$. $\square$

The matrix $K_0$ in Corollary 959.3 is an abstract positive objective
on the same block Gram space as (958.3). Its construction leaves open
the exact intermediate-multiplicity optimum for the specific physical
Petz matrices $R\mathbf E^{-1}R^{\mathsf T}$.

## 追加锚（本行以下为增补区）

## 960. From a two-eigenvalue trace certificate to the full environment

Use the both-marginal directional setting of Theorem 954.1. Fix a pure
retained source $P$ and a faithful retained qubit $Q$. Write
$\theta=q_H/(q_H+q_L)$ and $\sigma=\theta P+(1-\theta)(I-P)$.
For each pair of positive bare environmental weights $f+g=1$, let
$K(f,g)=R\mathbf E^{-1}R^{\mathsf T}$ from §956 in its retained output
basis $(\psi,\psi^\perp)$. Its coordinates are ordered $(11,12,21)$.

**Theorem 960.1 (A sufficient certificate at arbitrary environment dimension).**
Suppose the physical scalar matrices for these $P,Q$ satisfy

$$
K(f,g)\preceq
\operatorname{diag}\bigl(\theta,
\theta f+(1-\theta)g,\theta g+(1-\theta)f\bigr)
\tag{960.1}
$$

for every $f,g>0$ with $f+g=1$. Then $\|L\|_1^2\le4\mathcal E$ for
all faithful environmental densities and every Hermitian direction
with both partial traces zero. If (960.1) holds for every pure $P$ at
that $Q$, the same conclusion holds for every retained density $P$.

*Proof.* Diagonalize the environmental state $\tau$ and keep the basis
labels $r,l$, also at degeneracy. The energy from (950.2) is a sum of
nonnegative energies over unordered pairs of distinct labels and
singletons. This follows by inserting the environmental basis into the
three resolvents and using the product form of the source. The block
$V_{rl}$ is retained-traceless for every pair and every singleton.
Let $T=T^*$ be a trace-dual contraction. Write its $rl$ block as
$\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ in the
retained output basis above.

For an unordered pair with $r<l$, set $F=\tau_r+\tau_l$ and
$(f,g)=(\tau_r,\tau_l)/F$. The tangent block is $C(V_{rl})$ from
(956.1), since the Sylvester factor and the source square-root factor
cancel under multiplication of the two weights by $F$. The pair
energy scales by $1/F$, using the three resolvents, the source and
the integration variable as in (956.2). The trace pairing from the
two off-diagonal blocks is $2\operatorname{Re}\operatorname{Tr}
(T_{rl}^*C(V_{rl}))$. Its squared dual norm in the pair energy is
therefore $4F$ times the quadratic form of $K(f,g)$ on $(A,B,C)$.
Under (960.1), this is at most four times

$$
\theta(\tau_r+\tau_l)|A|^2
 +(\theta\tau_r+(1-\theta)\tau_l)|B|^2
 +(\theta\tau_l+(1-\theta)\tau_r)|C|^2.
\tag{960.2}
$$

For a singleton, use the Hermitian $V_{rr}$ as the off-diagonal
rectangle between two auxiliary labels with bare weights $f=g=1/2$.
Write $a=\tau_r$ and $W=V_{rr}$. For an environmental weight $b$ let
$S_b$ solve $\sqrt{bQ}S_b+S_b\sqrt{bQ}=W$. Then
$S_{1/2}=\sqrt{2a}\,S_a$, and multiplication by the source factor
$1/\sqrt2$ exactly gives the singleton tangent with factor $\sqrt a$.
Its one-direction energy at weight $b$ is

$$
 b\int_0^\infty\operatorname{Tr}P(bQ+sI)^{-1}W
 (bQ+sI)^{-1}W(bQ+sI)^{-1}\,ds.
$$

With $s=bz$ it is $1/b$ times the same expression at weight one.
Each auxiliary direction at weight $1/2$ therefore has $2a$ times
the singleton energy. The auxiliary pair has twice that energy,
as both directions use the same Hermitian $W$. The actual singleton
pairing has no factor two.
Thus its squared energy-dual norm is bounded by
$4\tau_r[\theta|A|^2+(|B|^2+|C|^2)/2]$. The block $T_{rr}$ is Hermitian,
so $|B|=|C|$.

Summing all these upper bounds gives at most
$4\operatorname{Tr}((\sigma\otimes\tau)T^2)\le4$. Indeed the two
retained source rows for $r<l$ contribute
$\theta\tau_r(|A|^2+|B|^2)+\theta\tau_l(|A|^2+|C|^2)$ after using
$T_{lr}=T_{rl}^*$. The complementary rows contribute
$(1-\theta)\tau_r(|C|^2+|D|^2)+(1-\theta)\tau_l(|B|^2+|D|^2)$.
This gives (960.2) together with an extra nonnegative $D$ term.
The singleton contributions satisfy the same comparison. Now
Cauchy–Schwarz over the energy decomposition gives
$|\operatorname{Tr}(TL)|^2\le4\mathcal E$. Optimize the trace-dual
contraction and use the pure-source decomposition from Theorem 956.1
for the last assertion. $\square$

**Proposition 960.2 (Verification on retained eigenvector sources).**
The matrix inequality (960.1) holds whenever a pure $P$ commutes
with $Q$.

*Proof.* Use the diagonal matrix $K=\operatorname{diag}(k_A,k_B,k_C)$
from Corollary 958.2. Its first entry satisfies $k_A\le1/2\le\theta$.
For the scalar function $F_0$ denoted $F$ in that corollary, with
$u=\sqrt t$, the elementary estimates

$$
 F_0(t)\le\tfrac12\quad(0<t\le1),\qquad
 F_0(t)\le\frac{\sqrt t}{1+\sqrt t}\quad(t\ge1)
$$

follow from $-u^2+4u-3-2\log u\ge0$ below one and
$u^2-1-2u\log u\ge0$ above one. Both expressions vanish at one.
The first has derivative $-2(u-1)^2/u$ and the second has derivative
$2(u-1-\log u)$. If $f\le g$, then
$k_B=fF_0(gq_2/(fq_1))\le f\le\theta f+(1-\theta)g$.
If $f>g$, its argument is at most $q_H/q_L$, so
$F_0(gq_2/(fq_1))\le\sqrt{q_H/q_L}/(1+\sqrt{q_H/q_L})\le\theta$.
This gives the same bound for $k_B$. Interchange $f,g$ for $k_C$.
This calculation covers either retained eigenvector. $\square$

The inequality (960.1) for pure sources that fail to commute with $Q$
remains a scalar matrix question. The implication in Theorem 960.1
concerns the directional full trace. Its transfer to finite relative
perturbations would also require control of the trace tangent through
that limit.

**Corollary 960.3 (A sharper quantitative separation for the abstract objective).**
For $K_0$ in Corollary 959.3, the physical objective in the
intermediate regime is at most $22-(2m-n)/(16m)$. In its stated
range of multiplicities this improves the gap to the relaxed optimum.

*Proof.* In the proof of Proposition 959.2 group the three defects
controlled by $V$ before adding the term involving $W-sX$. These
are in orthogonal Hilbert–Schmidt blocks. The coefficient $\alpha$
in (959.2) can therefore be replaced by

$$
\alpha_*=\sqrt{1+2/p+s^4/p^2}.
$$

At the specific $s=3/4$, $p=7/16$ of Corollary 959.3, this is
$\sqrt{354}/7$. With the same notation $P_1,P_2$ and $\beta=4$, the
bound becomes

$$
\sqrt{2m-n}\le\sqrt m\left[
\tfrac{3\sqrt2}{2}\sqrt{P_1}
+\bigl(2+\tfrac{\sqrt{354}}{14}\bigr)\sqrt{2P_2}\right].
$$

The sum of the squared coefficients is
$(505+14\sqrt{354})/49<16$. Cauchy–Schwarz combined with the objective
identity $22-P_1-2P_2$ proves the stated improvement. $\square$

**Corollary 960.4 (A physical Petz objective exceeds the endpoint chord in the marginal relaxation).**
There are fixed genuine Petz data for which the full-Gram SDP value at
$n/m=3/2$ exceeds the arithmetic mean of the two physical endpoint
values at ratios one and two, in the normalization of (958.3) before
multiplication by $4m/(mf+ng)$.

*Proof.* Take $f=g=1/2$, $Q=\operatorname{diag}(1/5,4/5)$ and
$P=|\psi\rangle\langle\psi|$ for $\psi=(1,1)^{\mathsf T}/\sqrt2$.
In the coordinate basis $\operatorname{diag}(1,-1),E_{12},E_{21}$,
(956.1) and the resolvent energy give

$$
R=\begin{pmatrix}15/8&5/4&5/4\\-25/16&5/6&-5/12\\-25/16&-5/12&5/6\end{pmatrix},\quad
\mathbf E=\begin{pmatrix}425/16&h&h\\h&25/4&0\\h&0&25/4\end{pmatrix},\quad
h=125/12-(50/9)\log4.
$$

Let $x,y$ be orthonormal row vectors in $\mathbb R^2$. The four rows
$(x/\sqrt2,y/\sqrt2,y,0)$ give a Gram with row marginal $I_2$ and
column marginal $\operatorname{diag}(3/2,1/2)$. Rotate its retained
rows by $\left(\begin{smallmatrix}4/5&3/5\\-3/5&4/5\end{smallmatrix}\right)$.
The full Gram remains feasible in (959.1) at ratio $3/2$. Its first
three rows and columns give

$$
G=\begin{pmatrix}17/25&6\sqrt2/25&6/25\\6\sqrt2/25&8/25&8\sqrt2/25\\6/25&8\sqrt2/25&41/50\end{pmatrix}.
$$

For $K=R\mathbf E^{-1}R^{\mathsf T}$ the pairing $\langle K,G\rangle$
exceeds $702/1000$. Denote the normalized physical endpoint objectives
by $S_1,S_2$. At ratio one the two scalar unitary pencils for $K$ have
entries $(K_{11},K_{12}\pm K_{13},K_{22}+K_{33}\pm2K_{23})$ in upper
triangular order. Both largest eigenvalues are below $598/1000$.
For ratio two, use the relaxation with row marginal $I_2$ and the dual
matrix $Y=\left(\begin{smallmatrix}529&28\\28&266\end{smallmatrix}\right)/1000$.
The strict inequality $Y\otimes I_2-\operatorname{diag}(K,0)\succ0$
gives $S_2\le795/1000$.

For exact interval checks, enclose $\log4$ in
$(1.38629436111989,1.38629436111990)$ by the first 42 terms of the
$\operatorname{atanh}(3/5)$ series multiplied by two, with tail bounded
by $2(3/5)^{85}/[85(1-(3/5)^2)]$. Enclose $\sqrt2$ in
$(1.41421356237309,1.41421356237310)$ by squaring the endpoints.
Schur inversion of $\mathbf E$ gives the strict lower pairing and the
two $2$ by $2$ endpoint bounds by rational interval substitution.
Rounding $K$ to six decimals gives the integer numerator matrix
$\left(\begin{smallmatrix}525719&26499&26499\\26499&264481&14481\\26499&14481&264481\end{smallmatrix}\right)$
over $10^6$, with operator error below $3\cdot10^{-6}$. For the rounded
matrix all leading principal minors of
$Y\otimes I_2-\operatorname{diag}(\widehat K,0)-I_4/2000$
are positive by rational arithmetic, giving the dual bound above.
Thus the relaxed value exceeds $0.702>(S_1+S_2)/2$ since the latter
is below $0.6965$. The physical objective at the intermediate ratio
requires the coisometry constraint. $\square$

## 追加锚（本行以下为增补区）

## 961. Exact weighted certificates at equal weights and at a nontracial pair

Retain the weighted matrix test (960.1), with
$\theta=q_H/(q_L+q_H)$. This section treats arbitrary pure retained
sources, including coherent superpositions in the $Q$ eigenbasis.

**Theorem 961.1 (All source angles at equal environmental weights).**
For $f=g=1/2$ and every faithful retained qubit $Q$, the physical
matrix $K$ satisfies (960.1) for every pure $P$. If the retained
eigenvalues differ, the inequality is strict for every pure $P$.

*Proof.* Scale $Q$ to $\operatorname{diag}(x^2,1)$, with
$x=\sqrt{q_L/q_H}$. Scaling $Q$ multiplies the readout $R$ and energy
$\mathbf E$ by reciprocal first and second powers of the scale,
respectively, so $K$ is unchanged. Rephase its eigenbasis to write
$\psi=(\sqrt p,\sqrt{1-p})^{\mathsf T}$. Set $k=\sqrt{p(1-p)}$ and
write the traceless block as $W=\left(\begin{smallmatrix}d&y\\z&-d\end{smallmatrix}\right)$.
Use input coordinates $r=(y+z)/\sqrt2$, $s=(y-z)/\sqrt2$. On output,
keep $C_{11}$ and use $B_\pm=(C_{12}\pm C_{21})/\sqrt2$ in the
$(\psi,\psi^\perp)$ basis with $\psi^\perp=(-\sqrt{1-p},\sqrt p)^{\mathsf T}$.

Write

$$
A=p/x^2-(1-p),\quad B=\frac{p/x-(1-p)}{1+x},\quad
B_s=\frac{p/x+(1-p)}{1+x},\quad M_0=1+1/x^2.
$$

The three readings from (956.1) are
$Ad+\sqrt2kr/x$, $-kM_0d/\sqrt2+Br$, and $B_s s$, respectively.
For $0<x<1$ let $\ell=-\log x$ and put

$$
J_L=\frac{x^{-2}-1-2\ell}{(1-x^2)^2},\qquad
J_H=\frac{x^2-1+2\ell}{(1-x^2)^2}.
$$

These are the resolvent integrals with poles $(x^2,x^2,1)$ and
$(x^2,1,1)$, respectively. The actual two-direction energy, in the
$(d,r,s)$ coordinates, has entries

$$
\mathbf E_{dd}=2(p/x^4+1-p),\quad
\mathbf E_{rr}=\mathbf E_{ss}=2(pJ_L+(1-p)J_H),\quad
\mathbf E_{dr}=2\sqrt2k(J_L-J_H),\quad \mathbf E_{ds}=\mathbf E_{rs}=0.
$$

These entries follow by using the two block directions $W,W^*$ in
(950.2). Each equal environmental weight contributes a factor two
after rescaling its resolvent variable to remove $1/2$.

Set $D_\theta=\operatorname{diag}(\theta,1/2,1/2)$ and
$K=R\mathbf E^{-1}R^{\mathsf T}$. The Schur complement equates
$K\preceq D_\theta$ with
$\mathbf E-R^{\mathsf T}D_\theta^{-1}R\succeq0$. Its antisymmetric entry
is nonnegative by convexity of the square and the one-pole estimates
$J_L\ge1/[x^2(1+x)^2]$ and $J_H\ge1/(1+x)^2$. These follow from
$(\sqrt t-1)^2\le t-1-\log t$ at $t=1/x^2$ and $t=x^2$, and are strict
when $x<1$.

The symmetric block has entries

$$
\begin{aligned}
a_{11}&=(1-x^2)A^2+k^2M_0^2,\\
a_{22}&=2\left[p\left(J_L-\frac{1}{x^2(1+x)^2}\right)
 +(1-p)\left(J_H-\frac{1}{(1+x)^2}\right)-k^2\right],\\
a_{12}&=\sqrt2 k\left[2(J_L-J_H)-(1+x^2)A/x+M_0 B\right].
\end{aligned}
\tag{961.1}
$$

In particular $a_{11}>0$ for $x<1$. The block is affine in $\ell$.
The elementary log bounds
$2(1-x)/(1+x)\le\ell\le(1-x^2)/(2x)$ follow by differentiation.
It suffices to check the determinant at these two rational endpoints.
For the lower endpoint the integral values are
$((3x+1)/(x^2(1+x)^3),(x+3)/(1+x)^3)$, and for the upper endpoint
they are $(1/(x^2(1+x)),1/(x(1+x)))$.

Put $x=1/(1+u)$ and $p=v/(1+v)$. Multiply $\det(a_{ij})$ by
$x^5(1+x)^6(1+u)^{11}(1+v)^3$ at the lower endpoint and by
$x^5(1+x)^2(1+u)^7(1+v)^3$ at the upper endpoint. Substitution in
(961.1) gives the following coefficient rows in ascending powers of
$v$, indexed by the power of $u$. The respective multipliers simplify to
$(u+2)^6(1+v)^3$ and $(u+2)^2(1+v)^3$. Omitted rows are zero.

| Power of $u$ | Lower endpoint coefficients | Upper endpoint coefficients |
| ---: | --- | --- |
| 1 | 64, 128, 256, 64 | 4, 20, 4, 4 |
| 2 | 192, 576, 1472, 512 | 6, 50, 26, 22 |
| 3 | 224, 1136, 3728, 1824 | 2, 66, 66, 50 |
| 4 | 128, 1128, 5592, 3808 | 0, 58, 86, 60 |
| 5 | 36, 476, 5724, 5156 | 0, 34, 62, 40 |
| 6 | 4, −40, 4388, 4728 | 0, 12, 24, 14 |
| 7 | 0, −84, 2608, 2972 | 0, 2, 4, 2 |
| 8 | 0, 0, 1148, 1264 | |
| 9 | 0, 12, 336, 348 | |
| 10 | 0, 2, 56, 56 | |
| 11 | 0, 0, 4, 4 | |

At the lower endpoint split $4u^6$ into two copies of $2u^6$.
The first gives a nonnegative quadratic together with
$-40u^6v+4388u^6v^2$, since $40^2\le4\cdot2\cdot4388$.
The other gives a nonnegative quadratic with
$-84u^7v+1148u^8v^2$, since $84^2\le4\cdot2\cdot1148$.
Every remaining term is nonnegative. For $u>0$, both determinant
polynomials are strictly positive at each finite $v\ge0$.
The terms in $v^3$ also give strict positivity at $p=1$ after taking
the limit. Convex interpolation proves the symmetric block positive
definite at the actual logarithm whenever $x<1$. Continuity gives
positive semidefiniteness at $x=1$. $\square$

**Proposition 961.2 (An exact nontracial test and a failed unweighted choice).**
For the fixed spectra
$Q=\operatorname{diag}(1,256)/257$ and
$(f,g)=(1,262144)/262145$, (960.1) is strict for every pure retained
source. For these spectra the replacement of $\theta$ by one fails
at a pure source with coordinates $(1,128)/\sqrt{16385}$.

*Proof.* Work with raw weights $(1,256)$ and $(1,262144)$.
Restoring the normalizations multiplies $R$ by $257$ and
$\mathbf E$ by $257^2\cdot262145$. Use the raw budget
$\operatorname{diag}(\theta(f+g),\theta f+(1-\theta)g,\theta g+(1-\theta)f)$
with $\theta=256/257$. Write $\psi=(1,w)/\sqrt{1+w^2}$, with endpoint
$\psi=(0,1)$ by continuity. Use the real coordinate basis
$(\operatorname{diag}(1,-1),E_{12},E_{21})$ for $W$.

The quadratic energy matrix is obtained by polarization from

$$
\mathcal E_{\rm raw}(W)=\sum_{(a,b,T)\in\{(f,g,W),(g,f,W^*)\}}
 b\sum_{i,j,k} T_{ij}\overline{T_{ik}}P_{jk}\,I(aq_i,bq_j,bq_k),
\qquad I(u,v,z)=\int_0^\infty\frac{ds}{(s+u)(s+v)(s+z)}.
$$

For distinct poles, $I$ is the sum of $-\log u/[(u-v)(u-z)]$ and
its two cyclic counterparts. For repeated
poles, use the formula in §958.2. The readout is (956.1). Since the
poles are dyadic and their square roots are rational, the matrix
$(1+w^2)^2(\mathbf E-R^{\mathsf T}D^{-1}R)$, with $D$ the raw budget,
has polynomial entries in $w$ and is affine in $\log2$.

Place $\log2$ between $0.6931471805$ and $0.6931471806$ by summing
10 terms of the $\operatorname{atanh}(1/3)$ series multiplied by two,
with remainder at most $2(1/3)^{21}/[21(1-(1/3)^2)]$. At either rational
endpoint the leading principal minors of orders one to three are
polynomials in $w^2$. Substitution in the energy and readout formulas
gives the following strict rational lower bounds for their coefficients,
in ascending order.

| Order | Coefficient lower bounds |
| ---: | --- |
| 1 | $4\cdot10^{-5},4\cdot10^{-5},6\cdot10^{-10}$ |
| 2 | $6\cdot10^{-13},1.3\cdot10^{-12},6\cdot10^{-13},1.1\cdot10^{-14},6\cdot10^{-19}$ |
| 3 | $1.2\cdot10^{-17},3.7\cdot10^{-17},3.8\cdot10^{-17},1.3\cdot10^{-17},2.3\cdot10^{-19},1.8\cdot10^{-22},9\cdot10^{-27}$ |

Sylvester's criterion at both log endpoints and matrix affinity give
strict positivity. The leading coefficients give the same statement
at the omitted source endpoint $w=\infty$ after dividing each minor
by $(1+w^2)^{2j}$, where $j$ is its order.

For the failed choice $\theta=1$ use $w=128$ and
$W=\left(\begin{smallmatrix}-2/3&1\\-1/2&2/3\end{smallmatrix}\right)$.
It is traceless, so both physical marginal requirements hold for
the off-diagonal environmental perturbation. The upper-right raw
reading and its energy evaluate to

$$
b_0=\frac{52558276}{757529327115},\qquad
\mathcal E_0=\frac{462429177}{127985098617840640}
+\frac{35259215086817658565823}{24278485610278087707032665252200}\log2.
$$

The same log enclosure and rational arithmetic give
$b_0^2>(26/25)\mathcal E_0$. Normalization yields
$K_{22}\ge |C_{12}|^2/\mathcal E>(26/25)f$, violating the budget with
$\theta=1$. This comparison is a failure of that scalar certificate
for a genuine physical direction. $\square$

**Corollary 961.3 (Directional trace bound in full nontracial environments).**
For every fixed retained eigenvalue ratio strictly between zero and one,
there is a neighborhood of equal environmental eigenvalues in which the
coefficient-four directional bound holds at arbitrary environmental
dimension for every retained source. It also holds at the retained
ratio $1/256$ for environments with two distinct eigenvalues in ratio
$1/262144$, with arbitrary multiplicities. Both conclusions persist
under sufficiently small changes of the indicated spectral parameters.

*Proof.* The strictness in Theorem 961.1 is uniform over the compact
space of pure retained sources at each fixed unequal retained spectrum.
The entries of the physical matrix $K$ and the budget are continuous
in the faithful spectra, since the resolvent integrals and the positive
definite energy matrix are continuous. Thus the scalar condition
holds whenever each pair of environmental eigenvalues has normalized
weights sufficiently close to $(1/2,1/2)$. Apply Theorem 960.1.

In a two-eigenvalue environment at the second stated ratio, pairs within
one eigenspace use Theorem 961.1. Pairs crossing the eigenspaces use
Proposition 961.2. Exchanging the environmental labels takes $W$ to
$W^*$ and interchanges the $12$ and $21$ budget coordinates, so each
ordering has the same certificate. Compactness of the source space
and strictness give the open neighborhood of these spectra. Once
again Theorem 960.1 includes arbitrary directions and mixed retained
sources. $\square$

## 追加锚（本行以下为增补区）

## 962. A full environmental spectrum theorem near a tracial retained qubit

Use the both-marginal setting of §960. The retained qubit $Q$ may be
scaled to trace two because this leaves $K$ and the budget in (960.1)
invariant.

*Clarification to Corollary 961.3.* For a fixed environment the proof
of Theorem 960.1 uses (960.1) at the normalized weights of the actual
unordered label pairs and also at $(1/2,1/2)$ for the auxiliary pair
of each singleton. Theorem 961.1 supplies every singleton and every
equal-weight pair. The strictness and compactness in §961 give the
needed bounds for the occurring unequal-weight pairs, including the
reversed order by the adjoint transformation. With these inputs the
pair-and-singleton summation in the proof of Theorem 960.1 applies
to each stated environment.

**Proposition 962.1 (Uniform decay at extreme environmental weights).**
On each compact set of faithful retained qubit matrices, the physical
scalar matrix in (960.1) satisfies
$\|K(f,1-f)\|_{\mathrm{op}}=O(1/\log(1/f))$ as $f\downarrow0$,
uniformly over pure retained sources. The symmetric assertion holds
when $g\downarrow0$. The logarithmic order is sharp at each fixed
faithful retained spectrum.

*Proof.* Lifting $W$ and its adjoint to their two physical off-diagonal
blocks and taking the source $P=|\psi\rangle\langle\psi|$, the two
terms of (950.2) are

$$
\begin{aligned}
\mathcal E(W)
={}&g\int_0^\infty
  \|(fQ+sI)^{-1/2}W(gQ+sI)^{-1}\psi\|^2\,ds\\
 &+f\int_0^\infty
  \|(gQ+sI)^{-1/2}W^*(fQ+sI)^{-1}\psi\|^2\,ds.
\end{aligned}
\tag{962.1}
$$

Restrict both integrals to $f\le s\le2f$ and substitute $s=ft$.
The first squared norm contributes a factor $f^{-1}$, cancelled
by the Jacobian. The second squared norm contributes $f^{-2}$,
cancelled by its source weight $f$ and the Jacobian.
As $f\downarrow0$, their sum converges uniformly on the compact
set of retained matrices, unit source vectors and traceless
Hilbert–Schmidt unit matrices $W$ to

$$
\int_1^2\left(
  \|(Q+tI)^{-1/2}WQ^{-1}\psi\|^2+
  \|Q^{-1/2}W^*(Q+tI)^{-1}\psi\|^2
\right)\,dt.
$$

If this sum vanishes, then $WQ^{-1}\psi=0$ and
$W^*(Q+tI)^{-1}\psi=0$ throughout $[1,2]$. When $Q$ has two distinct
eigenvalues and $\psi$ overlaps both eigenvectors, taking two distinct
values of $t$ gives two independent resolvent vectors. Hence $W^*=0$.
When $\psi$ is an eigenvector of $Q$, which includes scalar $Q$,
both $W$ and its adjoint annihilate $\psi$. Tracelessness then forces
$W=0$. Consequently the limiting sum has a positive minimum on the
compact unit set, and $\mathcal E(W)\ge c\|W\|_2^2$ holds uniformly
for sufficiently small $f$.

In the first term of (962.1), on $f\le s\le1$ the inverse satisfies
$(fQ+sI)^{-1}\succeq c's^{-1}I$. Also
$(gQ+sI)^{-1}\psi=Q^{-1}\psi+O(s)$ uniformly there. Using
$\|u+v\|^2\ge \|u\|^2/2-\|v\|^2$ gives

$$
\mathcal E(W)\ge c''\log(1/f)\|WQ^{-1}\psi\|^2-C\|W\|_2^2.
$$

The energy floor absorbs the last term, so
$\|WQ^{-1}\psi\|^2\le C'\mathcal E(W)/\log(1/f)$.
In (956.1) the coefficients of $\sqrt g\,S(W)$ differ from those
of $WQ^{-1/2}$ by $O(\sqrt f)$ and those of $\sqrt f\,S(W)$
are $O(\sqrt f)$, entrywise in the retained eigenbasis. Therefore

$$
\|C(W)-WQ^{-1}P\|_2\le C''\sqrt f\,\|W\|_2.
$$

The squared norm of $WQ^{-1}P$ is $\|WQ^{-1}\psi\|^2$, and the
three readout coordinates have squared norm at most $\|C(W)\|_2^2$.
The variational identity
$\|K\|_{\mathrm{op}}=\sup_{W\ne0}\|R(W)\|^2/\mathcal E(W)$
now gives the asserted rate. Under label exchange, the Sylvester
solution satisfies $S_{g,f}(W^*)=S_{f,g}(W)^*$, and (956.1) gives
$C_{g,f}(W^*)=C_{f,g}(W)^*$. The energy terms exchange places and
the readout norm stays fixed. This gives the other endpoint. For sharpness take
$P$ to be a retained eigenvector source. Corollary 958.2 gives
$K_{33}=gF(fq_2/(gq_1))$. As $z\downarrow0$ we have
$F(z)\log(1/z)\to1$, so this entry has the asserted logarithmic order.
$\square$

**Theorem 962.2 (A neighborhood of the tracial retained qubit with no environmental spectral restriction).**
There is $\varepsilon>0$ such that if a retained faithful qubit $Q$
has trace two and $\|Q-I\|_{\mathrm{op}}\le\varepsilon$, then (960.1)
holds for every pure retained source and every $f,g>0$ with $f+g=1$.
In particular $\|L\|_1^2\le4\mathcal E$ in the both-marginal product
directional setting for every retained density $P$ and every
finite-dimensional faithful environment.

*Proof.* Near $Q=I$, every diagonal entry of the budget $D$ in
(960.1) is bounded below by a fixed positive constant. Proposition
962.1 proves the inequality for $\min(f,g)<\delta$ for some
$\delta>0$ independent of $Q$ near $I$ and of $P$.

Now restrict to $f\in[\delta,1-\delta]$. At $Q=I$ choose the
retained eigenbasis with first vector $\psi$. By Corollary 958.2 the
matrix $K$ is diagonal, with $K_{11}=a_0=(g-f)/\log(g/f)\le1/2$
and with the other two entries strictly less than $1/2$.
In fact $k_B=fF(g/f)<1/2$ because $F\le1$ when $f<g$ and
$F\le1/2$ when $f\ge g$. The same argument with $f,g$ interchanged
bounds $k_C$. The lower $2\times2$ block of $D-K$ thus has a
uniform positive lower bound at $I$, by compactness of the weight
interval. It retains a uniform positive lower bound near $I$.

The physical read and energy vary smoothly in $Q$ near $I$,
uniformly over the compact weight interval and pure source vectors.
For the read this follows by inverting the positive Sylvester map.
For the energy it follows by differentiating the resolvents in
(962.1), whose integrands and derivatives have uniform integrable
bounds. Positive definiteness and compactness give a uniform
bound on the inverse energy. Use the fixed output basis
$(\psi,\psi^\perp)$ for each source throughout.

The scalar $K_{11}$ is invariant under conjugating $Q$ by a vector
space unitary preserving $P$. Indeed the same conjugation on $W$
preserves its constraint, the physical energy and the $11$ reading.
Its differential at $Q=I$ vanishes on Hermitian directions with
zero diagonal in the source basis. Conjugation by
$\operatorname{diag}(1,-1)$ reverses the sign of the entire complex
off-diagonal part. The differential also vanishes
on the diagonal directions because Corollary 958.2 gives $K_{11}=a_0$
for all such commuting $Q$. Consequently, for $d=\|Q-I\|_{\mathrm{op}}$,
the first diagonal entry is $a_0+O(d^2)$ and the first two off-diagonal
entries are $O(d)$. These bounds are uniform in $f,\psi$.

The trace normalization gives $\theta=1/2+d/2$. Taking the Schur
complement of the bottom two budget coordinates in $D-K$ therefore
gives the lower bound $1/2-a_0+d/2-O(d^2)$. It is nonnegative for
all sufficiently small $d$. This proves (960.1) on the compact
weight interval, and the tail argument covers the remaining weights.
Theorem 960.1 gives the asserted physical trace conclusion. $\square$

## 追加锚（本行以下为增补区）

## 963. Finite trace transfer for the ordinary Petz return

Use the physical product-source setting of (952.1). Write $H=B-D$,
$\Delta=D(A\Vert B)-D(P\Vert Q)$, and let $S$ solve
$\sqrt D S+S\sqrt D=H$. The first derivative of the return is

$$
L_D(H)=S D^{-1/2}A+A D^{-1/2}S.
$$

Here $A=P\otimes\tau$, $D=Q\otimes\tau$, and $Q$ is a faithful
qubit density. Write $\|\cdot\|_p$ for the Schatten $p$-norm.

**Theorem 963.1 (Uniform trace remainder on compact retained spectra).**
Fix $\mu>0$. If $Q\succeq\mu I$, the actual retained marginal of
$B$ is $Q$, and $(1-\eta)D\preceq B\preceq(1+\eta)D$ with
$0<\eta\le1/2$, then

$$
\|R-A-L_D(H)\|_1\le C_\mu\eta\sqrt\Delta .
\tag{963.1}
$$

The constant is uniform in the dimension and spectrum of the
faithful environment and in the retained source $P$, including
singular sources.

*Proof.* Write $G_X(s)=(sI+X)^{-1}$ and put $Z=\sqrt B-\sqrt D$.
The Stieltjes representation
$\sqrt X=\pi^{-1}\int_0^\infty s^{-1/2}XG_X(s)\,ds$
and the second resolvent
identity give the positive remainder

$$
\begin{aligned}
F&=S-Z
 =\frac1\pi\int_0^\infty\sqrt{s}\,G_D(s)H G_B(s)H G_D(s)\,ds,\\
0&\preceq F\preceq \frac{\eta^2}{2(1-\eta)}\sqrt D .
\end{aligned}
\tag{963.2}
$$

Indeed $G_B(s)\preceq (1-\eta)^{-1}D^{-1}$ and
$HD^{-1}H\preceq\eta^2D$. Integration of
$\pi^{-1}\sqrt{s}G_D(s)DG_D(s)$ gives $\sqrt D/2$ by the scalar
square-root derivative. In the $D$ eigenbasis with eigenvalues
$d_i$, the linear Stieltjes integral multiplies $H_{ij}$ by
$(\sqrt{d_i}+\sqrt{d_j})^{-1}$. This follows by partial fractions in
$\pi^{-1}\int_0^\infty\sqrt{s}/[(s+d_i)(s+d_j)]\,ds$ and by
continuity at equal values. These are the Sylvester coefficients of $S$.

Set $J=D^{-1/4}F D^{-1/4}$. Factoring the relevant linear term as

$$
FD^{-1/2}A=(D^{1/4}J^{1/2})
        (J^{1/2}D^{-1/4}A^{3/4})A^{1/4}
$$

and using Schatten Hölder with exponents $(4,2,4)$ gives

$$
\|FD^{-1/2}A\|_1
 \le \sqrt{\|J\|_{\mathrm{op}}}
   \left[\operatorname{Tr}(A^{3/2}D^{-1/2}FD^{-1/2})\right]^{1/2}.
\tag{963.3}
$$

Here $\|D^{1/4}J^{1/2}\|_4\le\|D^{1/4}\|_4\|J^{1/2}\|_{\mathrm{op}}$
and $\|D^{1/4}\|_4=\|A^{1/4}\|_4=1$ since $D$ and $A$ are densities.
We bound the trace inside
the square root by $C_\mu\Delta$.

Use the positive weights in $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$,
an eigenbasis $e_l$ of $\tau$ with eigenvalues $b_l$, and retained
spectral projections $\Pi_i$ for the two eigenvalues $q_i$ of $Q$.
Combine a repeated retained eigenvalue into a single summand.
For $v=\psi_\alpha\otimes e_l$, put $z_i=H(\Pi_i\otimes I)v$.
The contribution to the trace in (963.3) from this source vector is

$$
\frac{p_\alpha^{3/2}b_l^{1/2}}\pi
 \int_0^\infty \sqrt{s}\,
 \left\|G_B(s)^{1/2}\sum_i\frac{q_i^{-1/2}z_i}{s+b_lq_i}\right\|^2ds .
\tag{963.4}
$$

The contribution to the exact loss in (952.5) is

$$
p_\alpha b_l \int_0^\infty
 \left\|G_B(s)^{1/2}\sum_i\frac{z_i}{s+b_lq_i}\right\|^2ds .
\tag{963.5}
$$

After substituting $s=b_l u$, the output resolvent contributes $b_l^{-1}$
to both squared integrands and the squared input denominators contribute
$b_l^{-2}$. Together with $ds=b_l\,du$, the respective prefactors
$b_l^{1/2}\sqrt{s}=b_l\sqrt u$ and $b_l$ leave a common $b_l^{-1}$.
Since
$p_\alpha^{3/2}\le p_\alpha$, it suffices to compare the two
scalar integrals after diagonalizing the exact $B$. For each
output eigenvalue $b_l y$ of $B$, write $z_i$ also for its scalar
coordinates in one orthonormal output vector and put
$a=z_1+z_2$, $c=q_2z_1+q_1z_2$. The unweighted-source numerator is
$a u+c$ over the denominator $(u+q_1)(u+q_2)$.

Let $\alpha_0+\beta_0 t$ be the affine interpolant taking the
values $q_1^{-1/2}$ at $t=q_2$ and $q_2^{-1/2}$ at $t=q_1$.
Its coefficients are bounded by a constant depending only on
$\mu$ because the derivative of $t^{-1/2}$ is bounded on
$[\mu,1]$. The modified numerator is $a'u+c'$, where

$$
 a'=\alpha_0 a+\beta_0 c,\qquad
 c'=-\beta_0 q_1q_2 a+
       (\alpha_0+\beta_0(q_1+q_2))c .
$$

At a repeated pole choose $\beta_0=0$ and $\alpha_0=q_1^{-1/2}$
and use the same formula with the cancelled common factor. Thus the
new coefficients are bounded by $C_\mu(|a|+|c|)$ even when the
poles coalesce.

On $u\in[1,2]$ we have

$$
\int_0^\infty
 \frac{|a u+c|^2}{(u+y)(u+q_1)^2(u+q_2)^2}\,du
 \ge \frac{c_0}{1+y}(|a|^2+|c|^2)
$$

by the positive definite Gram matrix of $u,1$ on that interval.
On $(0,\infty)$, the inequality
$(u+y)^{-1}\le (1+y)^{-1}\max(1,u^{-1})$ gives

$$
\int_0^\infty
 \frac{\sqrt u\,|a'u+c'|^2}{(u+y)(u+q_1)^2(u+q_2)^2}\,du
 \le \frac{C_\mu}{1+y}(|a|^2+|c|^2).
$$

The integrability follows from $u^{-1/2}$ at zero and $u^{-3/2}$
at infinity. These estimates compare (963.4) and (963.5) in each
output vector uniformly in $y$, hence after summation. Equations
(963.2) and (963.3) now bound $\|FD^{-1/2}A\|_1$ by
$C_\mu\eta\sqrt\Delta$.

Finally let $X=Z D^{-1/2}\sqrt A$. The exact return has
$R-A=Z D^{-1/2}A+A D^{-1/2}Z+XX^*$. Theorem 952.1 bounds
$\|XX^*\|_1\le C\Delta$. By (952.5) and $H G_D(s)H\preceq\eta^2D$,
we have $\Delta\le\eta^2/(1-\eta)$ since
$\int_0^\infty G_D(s)D G_D(s)\,ds=I$. Consequently
$C\Delta\le C'\eta\sqrt\Delta$. This and the two adjoint linear
remainder terms prove (963.1). $\square$

**Corollary 963.2 (Finite coefficient four near a tracial retained qubit).**
Choose the retained neighborhood in Theorem 962.2 and shrink it to
a compact faithful neighborhood if needed. In that neighborhood,
with both actual marginals prescribed as in §960, the return in
(952.1) obeys

$$
\|R-A\|_1^2\le (4+C\eta)\Delta
$$

uniformly over all finite-dimensional faithful environments and
retained sources. More generally every directional bound
$\|L_D(H)\|_1^2\le c\mathcal E_D(H)$ transfers on each compact
faithful retained set to a finite coefficient $c+O(\eta)$,
with a uniform constant when $c$ is uniformly bounded.

*Proof.* By Theorem 963.1 and (952.5),

$$
\|R-A\|_1\le(\sqrt{c(1+\eta)}+C_\mu\eta)\sqrt\Delta.
$$

For the displayed coefficient use $c=4$ from Theorem 962.2 and
the prescribed marginals. $\square$

**Theorem 963.3 (Collective comparison for the linearized physical return).**
Fix $Q\succeq\mu I$ as in Theorem 963.1 and prescribe both actual
marginals. Put $M_0=\sqrt A$ and $U=S D^{-1/2}\sqrt A$. Define the
density $\widehat R=\widehat M\widehat M^*$, where

$$
\widehat M=\frac{M_0+U}{\sqrt{1+\|U\|_2^2}} .
$$

For every positive integer $N$, with $T$ the half-trace distance,

$$
T(R^{\otimes N},\widehat R^{\otimes N})
   \le C_\mu\eta\sqrt{N\Delta}.
\tag{963.6}
$$

The estimate holds label by label for finite families on a common
output space. The identity comparison in both directions then bounds
the difference in optimized collective risk, uniformly in the prior
for losses in $[0,1]$, by the largest right-hand side in (963.6).

*Proof.* We first bound $\|S\|_2^2\le C_\mu\mathcal E_D(H)$.
In an environmental eigenbasis every retained block $W=H_{rl}$ is
traceless. The two-block energy for normalized weights $f+g=1$ is
(962.1). The rescaled-interval calculation of Proposition 962.1
bounds it below by $c_\mu\|W\|_2^2$ near the two endpoints, uniformly
in pure $P$. On the compact interior the same bound follows from the
positive definite scalar energy in §956 and compactness. Linearity
in $P$ extends the bound to mixed sources.

For distinct labels with weights $a=\tau_r,b=\tau_l$, the actual
pair energy is at least $c_\mu\|W\|_2^2/(a+b)$ by the scaling in
§960. The two Sylvester blocks together have squared norm at most
$2\|W\|_2^2/[\mu(a+b)]$ by their entrywise denominators. For a
singleton the equal-weight auxiliary pair has $4a$ times the
actual energy as in Theorem 960.1, while the actual Sylvester block
has squared norm at most $\|W\|_2^2/(4a\mu)$. Summing the disjoint
contributions proves the claim.

For $F$ in (963.2), positivity gives
$\operatorname{Tr}F^2\le\eta^2\operatorname{Tr}(F\sqrt D)/[2(1-\eta)]$.
Bound the middle resolvent in $F$ by $(1-\eta)^{-1}G_D(s)$.
Differentiating the two-pole Stieltjes identity in its first pole
gives

$$
\frac1\pi\int_0^\infty
   \frac{\sqrt{s}\sqrt a}{(s+a)^2(s+b)}\,ds
   =\frac1{2(\sqrt a+\sqrt b)^2}.
$$

Applying this to the $D$ eigenbasis shows
$\operatorname{Tr}(F\sqrt D)\le\|S\|_2^2/[2(1-\eta)]$.
It follows that $\|F\|_2\le\eta\|S\|_2/[2(1-\eta)]$.
Since $D^{-1/2}\sqrt A=(Q^{-1/2}\sqrt P)\otimes I$ has operator
norm at most $\mu^{-1/2}$, (952.5) and the bound on $S$ give
$\|FD^{-1/2}\sqrt A\|_2\le C_\mu\eta\sqrt\Delta$ and
$\|U\|_2^2\le C_\mu\Delta$.

The real inner product between $M_0$ and $U$ equals half of
$\operatorname{Tr}[(Q^{-1/2}P Q^{-1/2}\otimes I)H]$ by the
Sylvester equation. It vanishes by the actual retained marginal.
Thus $\widehat M$ has Hilbert–Schmidt norm one, and the change
from $M_0+U$ to $\widehat M$ has norm at most $\|U\|_2^2$.
The same marginal gives $\|M_B\|_2=1$ for
$M_B=\sqrt B D^{-1/2}\sqrt A$. Because $\Delta\le\eta^2/(1-\eta)$,
the normalization change and the estimate for $F$ give
$\|M_B-\widehat M\|_2\le C_\mu\eta\sqrt\Delta$.

Vectorize the two amplitudes in the same purification space.
The squared half-trace distance of the $N$-fold vector states is
$1-|\langle M_B,\widehat M\rangle|^{2N}\le
N\|M_B-\widehat M\|_2^2$. Partial trace gives (963.6). Applying any
fixed collective measurement to each density changes the probability
of a bounded loss by at most this half-trace distance. Taking the
prior average and the infimum over decision rules in each experiment
gives the claimed risk comparison. $\square$

## 追加锚（本行以下为增补区）

## 964. Collective Petz comparison across a collapsing retained spectrum

Use (952.1) with both actual marginals fixed. Let $m$ be the number
of occupied unit intervals $[k,k+1)$, $k\in\mathbb Z$, in the spectrum
of $\log\sqrt\tau$. One can instead use the number of distinct
eigenvalues of $\tau$. Multiplicities are arbitrary. Write
$\ell_m=1+\log(2m)$ and use the Sylvester matrices $S,L_D(H)$ and the
normalized density $\widehat R$ of §963.

**Lemma 964.1 (Rectangular Schur estimate from the column spectrum).**
Let $E_x,F_y$ be spectral decompositions with positive parameters
and suppose that each column parameter can be written
$y=y_0e^\epsilon$ with $0\le\epsilon\le1$ and with $y_0$ taking at most
$r$ values. The map

$$
T\longmapsto \sum_{x,y}\frac{y}{x+y} E_x T F_y
$$

has operator norm at most $C(1+\log r)$ with an absolute $C$.

*Proof.* For a real threshold $u$ order the columns as
$y_1<\cdots<y_r$. Assign a row $x$ to the cutoff
$k=\#\{j:\log y_j-\log x<u\}$. The symbol of the threshold
$\log y_j-\log x\ge u$ is then $1_{j>k}$. On the cyclic group
of length $n=2r+1$, let $a$ be the indicator of the residues
$1,\ldots,r$. As $1-r\le j-k\le r$, the symbol is exactly
$a(j-k)$. The normalized Fourier coefficients obey
$|\widehat a(0)|=r/n$ and

$$
 |\widehat a(h)|\le
     \min\left(\frac r n,\frac1{n|\sin(\pi h/n)|}\right),
 \qquad 1\le h\le n-1.
$$

The bound follows from the finite geometric sum. Summing these
bounds gives $C(1+\log r)$ because
$|\sin(\pi h/n)|\ge2\min(h,n-h)/n$. Each Fourier mode acts by
multiplication by unitaries on the left and right, using the row
classes and sorted column projections. The same bound holds for
every threshold. For $\sigma(v)=(1+e^{-v})^{-1}$, integrate these
threshold symbols against the probability density $\sigma'(u)$.
The integrated symbol is $\sigma(\log y-\log x)=y/(x+y)$.

This proves the bound for the representative parameters $y_0$.
To pass to the actual parameters, write the correction as

$$
\int_0^1 \mathbf 1_{\{t\le\epsilon\}}
                 \sigma'(\log y_0-\log x+t)\,dt.
$$

The indicator is a column projection. The other factor has Schur
norm bounded by $(2\pi)^{-1}\|\widehat{\sigma'}\|_1$ by Fourier
inversion, since each exponential in the difference is a product
of a left and a right unitary. This integral of the Fourier transform
is finite because $\sigma'$ and its second derivative are integrable.
Integration over $t$ costs an absolute constant. Repeated
representatives are grouped as spectral projections when applying
the threshold estimate.
$\square$

**Theorem 964.2 (Trace and collective transfer with spectral cardinality).**
Let $Q$ be any faithful retained qubit density, $P$ any retained source
density, and let $(1-\eta)D\preceq B\preceq(1+\eta)D$ with
$0<\eta\le1/2$. With $H=B-D$ and the two actual partial traces of $H$
zero, an absolute constant $C$ gives

$$
\begin{aligned}
\|R-A-L_D(H)\|_1&\le C\eta\ell_m\sqrt\Delta,\\
\|M_B-\widehat M\|_2&\le C\eta\ell_m\sqrt\Delta,\\
T(R^{\otimes N},\widehat R^{\otimes N})&\le
   C\eta\ell_m\sqrt{N\Delta}.
\end{aligned}
\tag{964.1}
$$

Here $M_B=\sqrt B D^{-1/2}\sqrt A$ and $\widehat M$ is defined in
Theorem 963.3. The constants admit collapsing retained and
environmental spectra, arbitrary environmental multiplicities,
and source rank loss.

*Proof.* First suppose $\gamma_Q<1/3$. Let $x$ and $y$ run over
the eigenvalues of $\sqrt B$ and $\sqrt D$, respectively, with
spectral projections $E_x,F_y$. Set $Z=\sqrt B-\sqrt D$ and
$T_0=B^{-1/2}HD^{-1/2}$, so $\|T_0\|\le\eta/\sqrt{1-\eta}$ by
the relative sandwich. The mixed Sylvester identity in §952 gives

$$
 E_x ZF_y=\frac{xy}{x+y} E_xT_0F_y.
$$

For either input pole $t$ of a source column in (952.6), the
first inverse identity gives

$$
 c_t^B-c_t^D=-(\sqrt B+t)^{-1}Zc_t^D.
$$

The operator on the right has symbol
$[x/(x+t)][y/(x+y)]$ on $T_0$. The first factor is a row contraction.
The second is controlled by Lemma 964.1 with at most $2m$ column
representatives. Indeed $y=\sqrt{q_i}\sqrt{\tau_l}$ has representative
$\sqrt{q_i}e^k$ when $\log\sqrt{\tau_l}\in[k,k+1)$.
Thus the error for each input pole is
at most $C\eta\ell_m\|c_t^D\|$ in vector norm. The energy estimate
(952.9) bounds the sum of squared input-pole norms by
$3\mathcal E_D(v)/2$. Apply the triangle inequality in each column
and sum squared errors with the exact weights $p_\alpha\tau_l$
in (952.7). This yields

$$
\|(Z-S)D^{-1/2}\sqrt A\|_2\le
 C\eta\ell_m\sqrt{\mathcal E_D(H)}.
\tag{964.2}
$$

When $\gamma_Q\ge1/3$, the retained eigenvalues have an absolute
positive lower bound since the function in (952.2) tends to zero
as their ratio tends to infinity. The amplitude estimate in the
proof of Theorem 963.3 applies on this compact retained spectrum
with the same two marginals. Combining the two ranges and using
(952.5) gives the bound in (964.2) with $\sqrt\Delta$ on the right.

Equations (952.7)–(952.9) and Theorem 952.1 bound
$\|SD^{-1/2}\sqrt A\|_2^2$ and $\|ZD^{-1/2}\sqrt A\|_2^2$ by
$C\Delta$. For the first bound at $\gamma_Q\ge1/3$ use the
positive Gram in (952.8), combining repeated poles as prescribed
there. The norm-one correction for the Sylvester amplitude uses
the real first variation and estimate in Theorem 963.3.
It costs at most $C\Delta\le C'\eta\sqrt\Delta$ by (952.5) and
$\Delta\le\eta^2/(1-\eta)$. The two linear terms in the trace
remainder each have norm at most the left side of (964.2), by
Schatten Hölder and $\|\sqrt A\|_2=1$. Its quadratic term has
norm $\|ZD^{-1/2}\sqrt A\|_2^2$. This proves the first two bounds
in (964.1). Vectorization and partial trace of the $N$-fold
purifications, as in Theorem 963.3, give the third. $\square$

**Corollary 964.3 (Directional trace and critical-copy consequences).**
On any class of these tuples with a uniform directional bound
$\|L_D(H)\|_1^2\le c\mathcal E_D(H)$, the finite coefficient is
$c+O(\eta\ell_m)$ when $\eta\ell_m\le1$. Its error constant depends
only on an upper bound on $c$. For finite families on a common
output space, the decision risk of every bounded-loss collective
experiment is approximated by the normalized Sylvester experiment
whenever $\max(\eta\ell_m\sqrt{N\Delta})$ over the labels tends to zero.
This includes bounded $N\Delta$ with $\eta\log(2m)\to0$, while the
minimum retained and environmental eigenvalues may both tend to zero.
In terms of the environmental condition number $\kappa_\tau$, the
same estimate holds with $\ell_m$ replaced by a constant times
$1+\log(1+\log\kappa_\tau)$.

*Proof.* The trace triangle inequality and (952.5) give the
coefficient bound by squaring
$\sqrt{c(1+\eta)}+C\eta\ell_m$. The common identity map compares the
reduced states in both directions using the last line of (964.1).
Taking a prior average and optimizing the decision rule gives the
risk estimate, as in Theorem 963.3. $\square$

## 追加锚（本行以下为增补区）

## 965. Sharp failure of the normalized Sylvester experiment under spectral collapse

Use the actual both-marginal model (952.1), and the normalized
Sylvester return $\widehat R$ of Theorem 963.3. Write $T$ for
half-trace distance.

**Theorem 965.1 (Sharp collective separation at collapsing retained spectra).**
If $q_{\min}(Q)\to0$, $\eta\to0$ and $N\Delta\to\lambda\in(0,\infty)$
in the physical both-marginal setting, then

$$
\limsup T(R^{\otimes N},\widehat R^{\otimes N})
\le \sqrt{1-e^{-4\lambda}}.
$$

For every such $\lambda$ there is a faithful finite-dimensional
family satisfying both actual marginals for which the limit equals
this upper bound. The example uses a pure retained source.
In particular, an error modulus for comparison to $\widehat R$
that tends to zero with $\eta$ uniformly over the spectra fails
at bounded nonzero $N\Delta$.

*Proof of the upper bound.* Theorem 954.1 bounds the squared norms of
both $M_B-M_0$ and $U=SD^{-1/2}\sqrt A$ by $(1+o(1))\Delta$ in
this regime. For $U$ use the directional part of that theorem and
$\mathcal E_D\le(1+\eta)\Delta$. The marginal cancellation in Theorem
963.3 gives $\|M_0+U\|_2^2=1+\|U\|_2^2$, so normalizing it costs
$O(\Delta)$ in Hilbert–Schmidt norm. Hence
$\|M_B-\widehat M\|_2\le(2+o(1))\sqrt\Delta$. For unit amplitudes
$1-|\langle M_B,\widehat M\rangle|^2\le
\|M_B-\widehat M\|_2^2$. The absolute overlaps multiply under
tensor powers. The pure-state half-trace formula and partial trace
give the claimed upper limit.

*Construction of the environment.* Let $\epsilon\downarrow0$ with
$\epsilon\le10^{-3}$, and set
$s=e^{-\pi/\epsilon}$, $r=1-s$ and $n=\lceil s^{-2}\rceil$.
Let $J$ be the upper shift in dimension $n$ and use the coefficients
$c_k$ of $(1-z)^{i\epsilon}$. Define

$$
Y=\frac{\operatorname{diag}(16^{j-n})_{j=1}^n}
        {\left(\sum_{j=1}^n16^{2(j-n)}\right)^{1/2}},
\qquad
T_0=\sum_{k=0}^{n-1}c_k J^k,
\qquad
\widetilde T=T_0+\sum_{k=1}^{n-1}16^{-k}\overline{c_k}(J^*)^k .
$$

The matrix $\widetilde X=Y\widetilde T$ is Hermitian by the geometric
choice of $Y$. The binomial product gives $|c_k|\le2\epsilon/k$
for $k\ge1$. Relative to $Y$, conjugating by $Y^{-1/2}$ on both
sides of $\widetilde X$ inserts $16^{-k/2}$ into each forward and
backward coefficient. Thus
$\|Y^{-1/2}\widetilde X Y^{-1/2}-I\|\le4\epsilon\log(4/3)$,
and $\widetilde X>0$. Put $X=\widetilde X/\sqrt{\operatorname{Tr}\widetilde X^2}$.

The analytic functions $(1-z)^{\pm i\epsilon}$ have sup norms
at most $e^{\pi\epsilon/2}$ on the disk. The polynomial functional
calculus for the nilpotent shift has the same bound for their
truncated expansions, by the contraction inequality applied first
to radial dilates and then by continuity. The two truncated
expansions are inverses because $J^n=0$. Adding the backward
coefficients costs at most $2\epsilon\log(16/15)$. It follows that
$\widetilde T\widetilde T^*=I+O(\epsilon)$ in norm with absolute
constant. Since $\operatorname{Tr}Y^2=1$, the normalization of
$\widetilde X$ is also $1+O(\epsilon)$. Consequently,

$$
\operatorname{Tr}X^2=\operatorname{Tr}Y^2=1,
\qquad Y^{-1}X^2Y^{-1}=I+O(\epsilon).
\tag{965.1}
$$

For the normalized geometric vector $u$ proportional to
$(1,r,\ldots,r^{n-1})^{\mathsf T}$, one has
$\|J^ku-r^ku\|\le\sqrt{k}\,r^n$ because the discrepancy is
supported on the last $k$ entries. The resulting norm error
in evaluating $T_0u$ is bounded by
$4\epsilon\sqrt n\,r^n+2\epsilon r^n/[n(1-r)]$, including the
tail of the scalar series. This is $O(\epsilon)$ as $ns\ge s^{-1}$.
Since $(1-r)^{i\epsilon}=-1$, the same estimate holds for
$(Y^{-1}X)u+u$. The inverse of $Y^{-1}X$ has bounded norm by
(965.1). Therefore

$$
C u=-u+O(\epsilon),\qquad C=X^{-1}Y .
\tag{965.2}
$$

*Physical marginals and loss.* Let $m=\lambda_{\min}(Y)$ and take
any $0<q\le(m\epsilon^2/100)^4$. Set $b=q^{3/2}$ and $q_H=1-q$.
Take $Q=\operatorname{diag}(q,q_H)$, $P=|H\rangle\langle H|$, and
$\tau=b|0\rangle\langle0|\oplus(1-b)Y^2$. Set $K=X^2-Y^2$ and define
the physical joint state through the retained blocks

$$
\begin{aligned}
B_{LL}&=qb|0\rangle\langle0|\oplus q(1-b)X^2,\\
B_{HH}&=q_Hb|0\rangle\langle0|\oplus(1-b)(q_HY^2-qK),\\
B_{LH}&=|w\rangle\langle0|,\qquad B_{HL}=B_{LH}^*,\\
w&=\epsilon\sqrt{qq_Hb(1-b)}\,Yu.
\end{aligned}
$$

The trace of $K$ and the environmental trace of the off-diagonal
block are zero. Summing the diagonal blocks gives exactly $\tau$,
and the retained marginal is exactly $Q$. Relative to $D=Q\otimes\tau$,
the normalized diagonal displacement has norm $O(\epsilon)$ by
(965.1). The normalized off-diagonal block has norm $\epsilon$.
Thus $B$ is faithful for sufficiently small $\epsilon$ and its
relative radius is $O(\epsilon)$.

The subspace $\mathcal V=(|L\rangle\otimes\mathbb C^n)
\oplus\mathbb C|H,0\rangle$ reduces $B$. Its physical block is

$$
G=\begin{pmatrix} Z^2&tZg\\ tg^* Z&t^2\end{pmatrix},
\qquad
Z=\sqrt{q(1-b)}X,\quad t=\sqrt{q_H b},\quad g=\epsilon C u.
$$

The range of $q$ gives $t/\lambda_{\min}(Z)=O(\epsilon^2)$.
The actual return on $\mathcal V$ is $b|v\rangle\langle v|$,
with $v=\sqrt G e_0/t$ and $e_0$ the last coordinate in this block.
Writing the square root with blocks $K_1,k,k^*,d$ gives
$K_1^2=Z^2-kk^*$, $(K_1+dI)k=tZg$ and $\|k\|^2+d^2=t^2$.
The first and last equations give $K_1\succeq
\sqrt{1-(t/\lambda_{\min}(Z))^2}\,Z$ by operator monotonicity.
They also give $\|K_1-Z\|=O(t^2/\lambda_{\min}(Z))$, by the
integral solution of the Sylvester equation for $K_1-Z$.
The middle equation now yields $k/t=g+O(\epsilon^3)$ and
$d/t=\sqrt{1-\|k/t\|^2}$. The conditional normalized Sylvester
vector on $\mathcal V$ is

$$
\widehat v=
\frac{(\epsilon J_1u,1)^{\mathsf T}}
 {\sqrt{1+\epsilon^2\|J_1u\|^2}},
\qquad
J_1=(\sqrt{q(1-b)}Y+tI)^{-1}\sqrt{q(1-b)}Y .
$$

This is the exact entrywise Sylvester formula. We have
$J_1=I+O(\epsilon^2)$, so (965.2) gives

$$
1-|\langle v,\widehat v\rangle|^2
=(4+O(\epsilon))\epsilon^2 .
\tag{965.3}
$$

Indeed the first components are $-\epsilon u+O(\epsilon^2)$ and
$\epsilon u+O(\epsilon^3)$, and both final coordinates are positive
and equal to $1-\epsilon^2/2+O(\epsilon^3)$.

To compute the loss use the one-pole energy identity (952.8).
The input column $|H,0\rangle$ is the only source column of the
cross displacement. Its Sylvester reading squared is
$b\epsilon^2\|J_1u\|^2$. All ratios of its input pole to its
output poles in $D$ are $O(\epsilon^2)$. For the debt function
$h_x(z)=x/(x+z)$ one has
$\|h_x\|_{L^2(dz/(1+z))}^2\le x$. The column energy is therefore
$b\epsilon^2(1+O(\epsilon^2))$. The other source columns lie in
the $H$ environmental background. Their displacement is
$-(1-b)qK$ with relative norm $O(\epsilon q)$ by (965.1).
For a displacement of relative norm $e$ the quadratic loss
is at most $e^2$ times the source mass, by the resolvent estimate
following (963.5). The background energy is thus
$O(\epsilon^2 q^2)=o(\epsilon^2b)$. These source terms are
disjoint. Equation (952.5) proves
$\Delta=(1+O(\epsilon))b\epsilon^2$.

*Collective lower bound.* The original return assigns probability
$b$ to $\mathcal V$. The normalized Sylvester return assigns
probability $b(1+O(\epsilon^2))$ there, since its heralded
amplitude before global normalization has squared norm
$b(1+\epsilon^2\|J_1u\|^2)$ and the normalization cost is
$O(\Delta)$. Apply the channel preserving $\mathcal V$ and
sending its complement to a fixed flag. The two resulting
experiments have conditional states $v,\widehat v$ on
$\mathcal V$. Replacing the second flag probability by the first
costs $O(\sqrt{Nb\epsilon^4})=o(1)$ in $N$ copies. Indeed the
squared Hellinger error of the Bernoulli laws is $O(b\epsilon^4)$,
and comparison of their unit square-root vectors under tensor
products gives this estimate for the classical total variation.

With equal probabilities the flagged half-trace distance is exactly
$\mathbb E\sqrt{1-|\langle v,\widehat v\rangle|^{2J_N}}$ for
$J_N\sim\operatorname{Bin}(N,b)$. Take $N$ with $N\Delta\to\lambda$.
Then $\epsilon^2J_N\to\lambda$ in probability by its mean and
variance. Equation (965.3) and bounded convergence in probability
give the lower limit $\sqrt{1-e^{-4\lambda}}$. The upper limit proved
above applies to the full unflagged states. $\square$

## 追加锚（本行以下为增补区）

## 966. Finite phase experiments and common Petz recovery at collapsing spectra

Use half-trace distance $T$. For experiments $\mathcal E=(\rho_k)$
and $\mathcal F=(\sigma_k)$ with the same labels, write
$d(\mathcal E,\mathcal F)=\inf_\Lambda\max_k T(\Lambda(\rho_k),\sigma_k)$,
where the infimum is over channels independent of the label.
The two experiments below use the actual Petz returns and the
normalized Sylvester returns from §§963–965.

**Theorem 966.1 (A finite cyclic experiment with common physical marginals).**
Fix $m\ge3$ and $\lambda>0$. For every small $\epsilon>0$ there are
$m$ faithful joint references $B_k$, $0\le k<m$, with common faithful
marginals $Q,\tau$, common source $A=P\otimes\tau$ and common
partial trace. The retained dimension is two and $P$ is pure.
As $\epsilon\downarrow0$, the relative radii tend to zero, the
minimum retained eigenvalue tends to zero, and there is a common
integer sequence $N$ with $N\Delta_k\to\lambda$ for all $k$.

Let $\omega=e^{2\pi i/m}$ and
$p_r=\mathbb P\{\operatorname{Pois}(\lambda)\equiv r\pmod m\}$.
Then the actual $N$-copy Petz experiment converges in both channel
deficiencies to the pure-state experiment with vectors

$$
\psi_k=\sum_{r=0}^{m-1}\sqrt{p_r}\,\omega^{kr}|r\rangle.
\tag{966.1}
$$

The normalized Sylvester experiment converges in both deficiencies
to a constant experiment.

*Proof.* Use the construction of §965 with the following common data.
Take $s=e^{-2\pi/(m\epsilon)}$, $r_0=1-s$ and $n=\lceil s^{-2}\rceil$.
Keep the common $Y$ and geometric unit vector $u$ made with $r_0$.
For label $k$ use the Toeplitz power $(1-z)^{ik\epsilon}$ and the
same $16^{-j}$ correction for the backward coefficient of degree $j$.
The proofs of positivity, normalization and relative order in (965.1)
give matrices $X_k$ with trace of $X_k^2$ one and
$Y^{-1}X_k^2Y^{-1}=I+O_m(\epsilon)$. In the approximate eigenvector
argument, $(1-r_0)^{ik\epsilon}=\omega^{-k}$. Inversion thus gives
$X_k^{-1}Y u=\omega^k u+O_m(\epsilon)$. The scalar zero power
gives $X_0=Y$. All error constants are uniform over this finite label set.

Choose a common $0<q\le(\lambda_{\min}(Y)\epsilon^2/100)^4$ and
$b=q^{3/2}$. The $Q,P,\tau$ and the cross block $w$ in §965 are
common. Put $K_k=X_k^2-Y^2$ in the two opposite diagonal
displacements of $B_k$. The trace and relative-order checks in §965
apply to each label. In particular both marginals are exact, and
the loss calculation there gives $\Delta_k=(1+O_m(\epsilon))b\epsilon^2$.
One can take $N=\lfloor\lambda/(b\epsilon^2)\rfloor$.

For the reducing subspace $\mathcal V$ from §965, each actual returned
state has weight $b$ and a pure conditional vector whose upper
block is $\epsilon\omega^k u+O_m(\epsilon^2)$ and whose last entry
is $1-\epsilon^2/2+O_m(\epsilon^3)$. Thus its conditional vector
differs by $O_m(\epsilon^2)$ in norm from the common-coordinate
vector $v_k=(\epsilon\omega^k u,\sqrt{1-\epsilon^2})^{\mathsf T}$.
The complementary block of the returned state is on the $H$
environmental background, and its normalized density is exactly
$Y^2-(q/q_H)K_k$. This has relative radius $O_m(\epsilon q)$
about $Y^2$. Its square-root amplitude differs from $Y$ by
$O_m(\epsilon q)$ in Hilbert–Schmidt norm. Indeed operator
monotonicity of the square root bounds the difference between
$\pm C_m\epsilon qY$, and factoring through $Y^{1/2}$ on both
sides bounds the Hilbert–Schmidt norm by Schatten Hölder and
$\|Y\|_2=1$.

Using the two orthogonal blocks as flags, a purification of the
actual return therefore differs from the purification with conditional
vector $v_k$ and common background $Y^2$ by at most
$C_m\sqrt{b\epsilon^4+\epsilon^2q^2}$ in norm. By the pure overlap
bound of Theorem 963.3, the $N$-copy trace error tends to zero.
Indeed $Nb\epsilon^4\to0$ and $N\epsilon^2q^2=O(q^2/b)\to0$.

The unnormalized Sylvester rare column is identical for every
label because its cross block and reference $D$ are common.
Its background columns differ from those at $k=0$ by
$O_m(\epsilon q)$ in Hilbert–Schmidt norm. The one-pole energy
bound in §952 gives this directly from the relative background
displacement, whose energy is $O_m(\epsilon^2 q^2)$ as in §965.
The norm of each unnormalized amplitude is at least one by the
exact marginal cancellation in Theorem 963.3. Normalizing these
vectors increases their comparison norm by at most a factor two.
Another application of the pure overlap bound makes the whole
$N$-copy Sylvester experiment uniformly $o(1)$ from its state
at $k=0$. Channels to and from a constant experiment use the
trace channel and preparation of this representative state.

For the idealized actual experiment, orthogonal flag patterns
are independent of the label. Conditionally on $j$ rare flags,
the label vectors are $v_k^{\otimes j}$, with common background
states on the other slots. Their Gram matrices have entries

$$
G^{(j)}_{kl}=
\left(1+\epsilon^2(\omega^{l-k}-1)\right)^j .
$$

For $J\sim\operatorname{Bin}(N,b)$, $\epsilon^2J\to\lambda$ in
probability. Thus $G^{(J)}$ converges in probability to the matrix
with entries $e^{\lambda(\omega^{l-k}-1)}$, which is the Gram matrix
of (966.1) by the Poisson characteristic function. Each $p_r>0$.
By continuity of the positive matrix square root in fixed
dimension, the canonical Gram columns converge in probability
to the corresponding columns of the limiting square root.

The two channels can be chosen jointly for all labels. On
each flag pattern, discard the common background and map the
span of $v_k^{\otimes j}$ isometrically to the columns of
$(G^{(j)})^{1/2}$ in $\mathbb C^m$. The Gram matrix identity
ensures the isometry even when this span has smaller dimension.
Its channel extension sends the orthogonal complement to a
fixed state. In the reverse direction, sample the same flag
pattern independently, use the inverse isometry on the span of
the canonical columns, and prepare the common background on the
other slots. Extend the inverse by a fixed state on its orthogonal
complement. Identify the limiting canonical columns with (966.1)
by a fixed unitary. The conditional error of both channels is
bounded by the distance between canonical columns, by
contractivity for the reverse channel. This error is bounded and
tends to zero in probability uniformly over the finite labels,
so the mean error tends to zero. This proves both comparison
directions. $\square$

**Corollary 966.2 (Exact collective success and common reverse deficiency).**
For the family in Theorem 966.1, the uniform-prior success
probability for identifying the label from the true output
converges to $(\sum_r\sqrt{p_r})^2/m$. From the Sylvester output it
converges to $1/m$. The deficiency from the true experiment to
the Sylvester experiment tends to zero. The reverse deficiency
converges to the strictly positive $d_\lambda$ characterized by

$$
\min_{q_r\ge0,\,\sum_r q_r=1}\sum_{r=0}^{m-1}
                  \frac{p_r}{d_\lambda+q_r}=1 .
\tag{966.2}
$$

At a trial radius $d>0$ the minimizing weights are
$q_r=(c\sqrt{p_r}-d)_+$ with $c$ determined by their sum.
In particular the solution requires only a scalar root and a
probability normalization.

*Proof.* Channel comparison in both directions transfers optimized
bounded-loss risk, and deficiency satisfies the triangle inequality
under channel composition. It therefore suffices to work with (966.1)
and the constant experiment. Covariance under the diagonal unitary
$V|r\rangle=\omega^r|r\rangle$ allows a covariant optimal POVM, by
averaging any POVM over the cyclic group together with its labels.
Its reference effect has diagonal $1/m$, and each entry has modulus
at most $1/m$ by positivity. This gives the claimed success upper
bound on $\psi_0$. The rank-one effect with all entries $1/m$
and its translates form the Fourier basis measurement and attain
the bound. A constant experiment has success $1/m$ and can
be recovered by state preparation from any experiment.

A channel from a constant experiment prepares one density for
all labels. Symmetrizing that density under $V$ preserves or
improves its worst radius by convexity and covariance. Its
symmetrization is diagonal, with weights $q_r$. For a pure
vector, the difference from a density has at most one positive
eigenvalue, so its half-trace distance is the positive eigenvalue
or zero. For $d>0$, the upper bound by $d$ is therefore equivalent to
$|\psi_0\rangle\langle\psi_0|\preceq dI+\operatorname{diag}(q)$.
Congruence by the inverse square root gives
$\sum_r p_r/(d+q_r)\le1$. For a fixed $d$, differentiating the
strictly convex objective over the simplex gives equal
derivatives on occupied coordinates and the one-sided inequality
on the others. These conditions are exactly
$q_r=(c\sqrt{p_r}-d)_+$, and the normalization has a unique solution.
The minimized value is continuous and strictly decreasing in $d$.
Its limit at zero is $(\sum_r\sqrt{p_r})^2>1$ by
Cauchy–Schwarz with equality at proportional square-root weights.
At $d=1$ the minimized value is strictly below one, by using
strictly positive weights. Thus (966.2) has a unique solution.
This center realizes the reverse deficiency. $\square$

## 追加锚（本行以下为增补区）

## 967. Uniform single-copy Petz trace transfer with both actual marginals

Use (952.1), write $H=B-D$, and keep both actual marginals fixed.
Let $L_D(H)$ be the Sylvester tangent of §963.

**Theorem 967.1 (Trace remainder without a spectral floor).**
For any faithful retained qubit $Q$, any retained source $P$, and
any finite-dimensional faithful environment $\tau$, if
$(1-\eta)D\preceq B\preceq(1+\eta)D$ with $0<\eta\le1/2$, then

$$
\|R-A-L_D(H)\|_1\le C\eta\sqrt\Delta
\tag{967.1}
$$

with an absolute constant. In the range $\gamma_Q\le1/3$ of (952.2),
one can take $C=15$.

*Proof.* Diagonalize $Q=\operatorname{diag}(a^2,b^2)$, $0<a\le b$,
and put $T=\sqrt\tau$. Let $\Pi_i$ be the two retained coordinate
projections tensored with the environmental identity. Set
$Z=\sqrt B-\sqrt D$, $F=S-Z$ and
$\kappa=\eta/(2\sqrt{1-\eta})$. Equation (963.2) gives
$0\preceq F\preceq 2\kappa^2\sqrt D$. In addition, expanding
$(\sqrt D+Z)^2$ in the two Sylvester identities gives

$$
\sqrt D F+F\sqrt D=Z^2 .
\tag{967.2}
$$

For $z_i=\|Z\Pi_i\|_2$, the diagonal block traces in (967.2) give
$2a\operatorname{Tr}(T F_{11})=z_1^2$ and
$2b\operatorname{Tr}(T F_{22})=z_2^2$. Combining these with the
upper order bound for $F$, first on the blocks and then on the
whole matrix, gives

$$
\|F_{ii}\|_2\le\kappa z_i,qquad
\|F\|_2\le\kappa\|Z\|_2 .
\tag{967.3}
$$

For instance $\operatorname{Tr}F^2\le2\kappa^2
\operatorname{Tr}(F\sqrt D)=\kappa^2\operatorname{Tr}Z^2$.
The environmental marginal gives $H_{22}=-H_{11}$. Both diagonal
Sylvester equations have the same environmental square root,
so $S_{22}=-(a/b)S_{11}$. Write the blocks of $Z$ as
$\left(\begin{smallmatrix}U&V\\V^*&W\end{smallmatrix}\right)$.
Using (967.3) and $z_2\le\|W\|_2+z_1$ gives

$$
\|W\|_2\le(a/b)(\|U\|_2+\kappa z_1)+\kappa z_2
            \le(1+2\kappa)z_1+\kappa\|W\|_2 .
$$

Since $\kappa\le1/(2\sqrt2)<3/8$, this gives
$\|W\|_2\le(14/5)z_1$. Thus $\|Z\|_2\le4z_1$, using also
$\|V\|_2\le z_1$.

For $C_i=\Pi_i(I\otimes T)$ we have $\|C_i\|_2=1$. Hölder
and the preceding estimate give $\|F C_1\|_1\le4\kappa z_1
\le3\eta z_1$. For the other column use the inequality for positive
matrices $F,C$,

$$
\|FC\|_1^2
\le \operatorname{Tr}(FC)\sup_{U_0\ {
m unitary}}
            \operatorname{Tr}(F U_0^*C U_0).
$$

Indeed, write the polar dual trace as the trace of
$F^{1/2}C^{1/2}$ times $C^{1/2}U_0F^{1/2}$ and use Hilbert–Schmidt
Cauchy–Schwarz. The upper order bound on $F$ bounds the supremum
at $C=C_2$ by $2\kappa^2$ because $\|\sqrt D\|_2=\|C_2\|_2=1$.
The diagonal trace identity in (967.2) gives
$\|F C_2\|_1\le\kappa b^{-1/2}z_2\le\eta z_2$ since $b^2\ge1/2$.
Thus both columns satisfy $\|F C_i\|_1\le3\eta z_i$.

Put $p_i=\langle i,P i\rangle$. From $P^2\preceq P$ we have
$\||i\rangle\langle i|P\|_{\mathrm{op}}\le\sqrt{p_i}$.
Using $D^{-1/2}A=(Q^{-1/2}P)\otimes T$ gives

$$
\|F D^{-1/2}A\|_1\le3\eta\left(
         \frac{\sqrt{p_1}z_1}{a}+\frac{\sqrt{p_2}z_2}{b}\right).
\tag{967.4}
$$

The exact source sum in (952.7) with its Gram lower bound (952.8)
gives, for distinct retained poles,

$$
\Delta\ge(1-\gamma_Q)
             \left(\frac{p_1z_1^2}{a^2}+\frac{p_2z_2^2}{b^2}\right).
$$

Indeed the mixed Sylvester formula in §952 identifies each
single-pole reading with $Z$ applied to the source component
and divided by that pole. On environmental label $l$ the
source probability $\tau_l$ cancels the $\tau_l$ in the
squared input pole. Summing the squared source coordinates
in a decomposition of $P$ gives the diagonal probabilities $p_i$.
When $\gamma_Q\le1/3$, (967.4) is thus at most
$3\sqrt3\eta\sqrt\Delta$.

The exact return expansion of §963 has two adjoint linear
remainders and the quadratic term of squared amplitude
$\|ZD^{-1/2}\sqrt A\|_2^2$. The same two-pole Gram bound gives
this squared amplitude at most $3\Delta$ in this range.
By (952.5) we have $\Delta\le\eta^2/(1-\eta)\le2\eta^2$.
Adding the three terms proves (967.1) with constant less
than $15$. For $\gamma_Q\ge1/3$, the retained spectrum is
in an absolute compact faithful set and Theorem 963.1 covers
that range. $\square$

**Corollary 967.2 (Finite transfer for every directional trace coefficient).**
On a class of the tuples in Theorem 967.1 with
$\|L_D(H)\|_1^2\le c\mathcal E_D(H)$, the finite coefficient is
$c+O(\eta)$, with an absolute error constant whenever $c$ is
bounded. This holds through simultaneous retained and environmental
spectral collapse with arbitrary spectral multiplicities.

*Proof.* Combine (967.1) and (952.5) to get
$\|R-A\|_1\le(\sqrt{c(1+\eta)}+C\eta)\sqrt\Delta$, then square.
$\square$

## 追加锚（本行以下为增补区）

## 968. Trace reconstruction from a classical record of the cyclic Petz experiment

Use the ensemble (966.1) for fixed $m\ge3$ and $\lambda>0$. Write
$\rho_k=|\psi_k\rangle\langle\psi_k|$. A reconstruction through a
classical record is any channel of the form
$\Phi(\rho)=\sum_x\operatorname{Tr}(M_x\rho)\sigma_x$, with a POVM
$(M_x)$ and output densities $(\sigma_x)$. The measurement may be
collective. Integrals give the same model for general outcome spaces.
Write $\delta_{\rm cl}=\inf_\Phi\max_k T(\Phi(\rho_k),\rho_k)$.
We use the pure-state posterior operator from accessible fidelity
with a worst-case half-trace loss. [Fuchs and Sasaki, §3](https://arxiv.org/abs/quant-ph/0302092v3)

**Theorem 968.1 (Sharp limiting cost of classical reconstruction).**
Set $t=1-p_0$, $s=\exp[-\lambda(1-\cos(2\pi/m))]$ and
$e=1-(\sum_r\sqrt{p_r})^2/m$. Then

$$
 (1-s)e\le\delta_{\rm cl}\le\min\{\sqrt t,e\},
 \qquad
 \delta_{\rm cl}\ge\sqrt{t(1-t)}-2\sqrt{t(t+\delta_{\rm cl})}-t/2.
\tag{968.1}
$$

In particular, for every finite positive $\lambda$ the error is positive.
For fixed $m$ its two limiting equivalents are

$$
\delta_{\rm cl}\sim\sqrt\lambda\quad(\lambda\downarrow0),
\qquad
\delta_{\rm cl}\sim\tfrac12\exp[-2\lambda(1-\cos(2\pi/m))]
                                      \quad(\lambda\to\infty).
\tag{968.2}
$$

The optimum worst-case half-trace error after an arbitrary classical
record and common preparation for the physical $N$-copy Petz
experiment of Theorem 966.1 tends to $\delta_{\rm cl}$ for fixed $\lambda$.

*Proof.* The constant vacuum preparation has error $\sqrt t$.
Use the covariant optimal classification POVM of Corollary 966.2
and prepare its selected label state to achieve error at most $e$.
The probability of misclassification is $e$ for every label by
covariance and each erroneous preparation costs at most one.

For a general measurement and the uniform prior, condition on a
classical outcome with posterior probabilities $w_k$. The
conditional expected overlap with the true pure state is at most
the largest eigenvalue of $M(w)=\sum_k w_k\rho_k$. Its nonzero
spectrum is the spectrum off zero of the Gram matrix with entries
$\sqrt{w_kw_l}\langle\psi_k,\psi_l\rangle$. Every off-diagonal
overlap has modulus at most $s$ by the Gram formula of Theorem
966.1. For a unit vector $v$ its weighted Gram form is at most

$$
(1-s)\sum_k w_k |v_k|^2+s\left(\sum_k\sqrt{w_k}|v_k|\right)^2
\le (1-s)\max_k w_k+s.
$$

Testing the target projector bounds the half-trace error
below by one minus the returned overlap. Average over outcomes
and labels. The mean of $1-\max_k w_k$ is the classification
error when this measurement is followed by the maximum-posterior
decision. It is at least $e$. This proves the first lower bound.

For the second lower bound average a channel over the cyclic
unitary group from Corollary 966.2. This preserves the
measurement and preparation form and can only reduce its worst
error. Let $d$ be that error and put
$\beta=\operatorname{Tr}[(I-|0\rangle\langle0|)
                         \Phi(|0\rangle\langle0|)]$.
The averaged input is the diagonal density with weights $p_r$.
Its true mass outside coordinate zero is $t$. Testing that
complement and using positivity on all the other input terms
gives $(1-t)\beta\le t+d$. Covariance makes
$\Phi(|0\rangle\langle0|)$ diagonal. Write
$\psi_0=\sqrt{1-t}|0\rangle+\sqrt t|h\rangle$, with $h$ a
unit vector orthogonal to $|0\rangle$. For each outcome set
$a_x=\langle0|M_x|0\rangle$ and $b_x=\langle h|M_x|h\rangle$.
Positivity of the POVM effect gives
$|\langle0|M_x|h\rangle|\le\sqrt{a_xb_x}$.
For a prepared density, positivity and trace one give

$$
|\langle h|\sigma_x|0\rangle|\le
\min\{1/2,\sqrt{1-\langle0|\sigma_x|0\rangle}\}.
$$

The baseline contributes zero to this coherence. The input cross
terms contribute at most
$2\sqrt{t(1-t)}\sqrt\beta$ by Cauchy–Schwarz using
$\sum_xa_x(1-\langle0|\sigma_x|0\rangle)=\beta$ and $\sum_xb_x=1$.
The remaining input term contributes at most $t/2$. Testing the
difference against the norm-one Hermitian operator supported
on the two off-diagonal entries $0,h$ bounds its half-trace norm
below by the modulus of that coherence difference. Thus
$d\ge\sqrt{t(1-t)}-2\sqrt{t(t+d)}-t/2$. Taking the infimum
proves the second bound in (968.1). The proof with general
outcome spaces uses an outcome measure dominating the finite
matrix-entry measures of the POVM and the corresponding
integral Cauchy–Schwarz inequality.

As $\lambda\downarrow0$, $t\sim\lambda$ by the Poisson formula.
Use $\delta_{\rm cl}\le\sqrt t$ in the second lower bound to get
the first equivalent in (968.2). At large $\lambda$, $s\to0$, so
the first two bounds give $\delta_{\rm cl}\sim e$. Put
$x_r=mp_r-1$. Fourier inversion of the Poisson characteristic
function gives $\max_r|x_r|\le(m-1)s$ and

$$
\frac1m\sum_r x_r^2
=\sum_{j=1}^{m-1}\exp[-2\lambda(1-\cos(2\pi j/m))].
$$

The Taylor expansion of the square root in the success formula
gives $e=(4m)^{-1}\sum_r x_r^2+O_m(s^3)$. The two extremal
frequencies $j=1,m-1$ give the large-$\lambda$ equivalent.
For finite positive $\lambda$ the limiting pure states are
nonorthogonal and the classification error is positive.

Finally the common channels in Theorem 966.1 compare the
actual $N$-copy states and the pure-state experiment in both
directions. Composing a classical reconstruction with the two
comparison channels on its input and output preserves its
measurement and preparation form. By contractivity and the
triangle inequality the respective optimal errors differ by at
most the sum of the two comparison errors. This proves the
physical transfer. $\square$

## 追加锚（本行以下为增补区）

## 969. A uniform trace gap near retained eigenvector sources

Use the both-marginal directional model of §954. Let
$r=q_L/q_H\in(0,1)$, $\theta=1/(1+r)$ and $\lambda=r/(1+r)$.
The budget in (960.1) is
$D_{f,g}=\operatorname{diag}(\theta,\theta f+\lambda g,
\theta g+\lambda f)$ for $f+g=1$. Define

$$
\begin{gathered}
m=\min\{\theta-1/2,\lambda/3\},\qquad c_0=r^2/108,\
H_0=5200/r^6,\qquad \delta=e^{-2H_0/\lambda},\qquad
M=(2\delta^2r^2)^{-1},\
J=8/(r^2c_0)+2M/(r^2c_0^2),\qquad a=m/(4J).
\end{gathered}
$$

**Theorem 969.1 (All environmental weights near the commuting-source locus).**
For every pure retained source $P=|\psi\rangle\langle\psi|$
with $\min\{|\langle e_L,\psi\rangle|,|\langle e_H,\psi\rangle|\}\le a$,
where $e_L,e_H$ are the eigenvectors of $Q$, the physical scalar
matrix of §960 satisfies

$$
D_{f,g}-K(f,g)\succeq (m/2)I
\qquad(f,g>0,\ f+g=1).
\tag{969.1}
$$

Consequently, for every retained source density satisfying
$|P_{LH}|\le a\sqrt{1-a^2}$, all faithful environments and both-marginal
directions obey

$$
\|L\|_1^2\le \bigl(4-\min\{1-r,2r/3\}\bigr)\mathcal E .
\tag{969.2}
$$

In the finite setting of Theorem 967.1 the same coefficient acquires
an additive $O(\eta)$ in $\|R-A\|_1^2/\Delta$, with an absolute
error constant.

*Proof.* Scale the retained reference to $Q=\operatorname{diag}(r,1)$,
which leaves $K$ unchanged. For either retained eigenvector source,
Corollary 958.2 and Proposition 960.2 make the three entries of
$K$ real and diagonal and give
$k_A\le1/2$,
$k_B\le\max\{f/2, f\sqrt g/(\sqrt{rf}+\sqrt g)\}$, and the
interchanged bound for $k_C$. The budget gap for $f/2$ is at least
$\min\{\theta-1/2,\lambda\}$. To control the other term put
$b=\sqrt r$ and $s=\sqrt{g/f}$. The budget gap to that term is

$$
\frac{b(1-bs+b^2s^2+bs^3)}
 {(1+b^2)(1+s^2)(b+s)}
\ge\frac{b^2}{3(1+b^2)}.
$$

Indeed $1-bs+b^2s^2\ge(1+b^2s^2)/2$ and
$b^2+bs+b^2s^2\le3(1+b^2s^2)/2$. Combining the three coordinates
gives a gap of at least $mI$ at either pure eigenvector.

We next give an energy floor uniform at the environmental endpoints.
For a traceless complex matrix $W$, use the sum of the physical
two-block integrals in (962.1). If $f\le g$, restrict both integrals
to the interval $s=ft$ with $1\le t\le2$. Put
$u=(gQ+ftI)^{-1}\psi$ and $v=(Q+tI)^{-1}\psi$. After the change
of variable, the sum of the integrands is at least
$\|Wu\|^2/6+2\|W^*v\|^2/3$. Here $\|u\|\ge2/3$ and
$\|v\|\ge1/3$. The positive diagonal resolvents give

$$
\frac{|\langle u,v\rangle|}{\|u\|\|v\|}
\ge\frac{(gr+ft)(r+t)}{(g+ft)(1+t)}
\ge r/2 .
$$

For unit vectors $u_0,v_0$ of overlap modulus $c$ one has
$\|Wu_0\|^2+\|W^*v_0\|^2\ge(c^2/2)\|W\|_2^2$ on traceless
matrices. In the basis $u_0=e_1$, $v_0=ce_1+\sqrt{1-c^2}e_2$,
the quadratic form on coordinates $(\sqrt2 W_{11},W_{12},W_{21})$
has trace three and eigenvalues $1,1\pm\sqrt{1-c^2}$, by expanding
the two squared norms. The smallest eigenvalue is at least $c^2/2$.
Thus $\mathcal E_\psi(W)\ge c_0\|W\|_2^2$. Exchange the two labels
and take the adjoint of $W$ to cover $g<f$.

For $f\le1/2$, write $T=\log(1/f)$. On $s\in[f,1]$ the first
integral in (962.1) has inverse output bound $(4s)^{-1}I$ after
including $g$. Also
$\|(gQ+sI)^{-1}\psi-Q^{-1}\psi\|\le4s/r^2$, by the resolvent
identity and $g\ge1/2$. Keeping this interval gives

$$
\mathcal E_\psi(W)\ge
(T/8)\|WQ^{-1}\psi\|^2-(2/r^4)\|W\|_2^2.
$$

The physical readout in (956.1) satisfies
$\|C(W)-WQ^{-1}P\|_2\le 2\sqrt{2f}\|W\|_2/r^{3/2}$.
Indeed in the retained eigenbasis the first Sylvester term differs
from its value at $f=0$ by at most
$\sqrt{f/g}/r^{3/2}$ per unit input entry after the inverse retained
square root. The second term is at most $\sqrt{f/g}/r$ per unit
entry. Multiplying each by the source projection is contractive
in Hilbert–Schmidt norm. Combining the readout and energy bounds,
and using $fT\le1$, gives

$$
\|K(f,1-f)\|_{\rm op}\le
\frac{16+3456/r^6}{T}+\frac{1728f}{r^5}
\le\frac{H_0}{T}.
$$

The same bound holds at the other endpoint with $g$ in place
of $f$. Thus $D_{f,g}-K\succeq(\lambda/2)I$ for every pure
source when $\min(f,g)\le\delta$.

On the remaining interval, take an orthonormal input basis for
traceless matrices. The energy lies between $c_0I$ and $MI$,
the upper bound following from integrating $(s+\delta r)^{-3}$.
Rephase the retained eigenbasis so that $\psi$ is real, and use
the oriented real source basis for both $\psi$ and an eigenvector
source $\phi$. With $h=\|\psi-\phi\|$, the energy quadratic form
satisfies $\|\mathbf E_\psi-\mathbf E_\phi\|\le2Mh$, since it is
itself a positive source quadratic form uniformly bounded by $M$.
The Sylvester denominator in (956.1) is at least
$\sqrt r(\sqrt f+\sqrt g)$. Therefore $\|R_\psi\|\le1/r$.
Changing the source projection and then the output basis gives
$\|R_\psi-R_\phi\|\le4h/r$. Using the inverse identity in
$K=R\mathbf E^{-1}R^{\mathsf T}$ gives
$\|K_\psi-K_\phi\|\le Jh$. For the closer eigenvector source,
$h\le2a$ under the stated condition. The gap of $mI$ at that
source gives (969.1) on the interior. The endpoint bound and
$m\le\lambda$ give (969.1) on both tails.

Since $D_{f,g}\preceq\theta I$, (969.1) improves the budget by
the factor $1-m/(2\theta)$. The pair and singleton proof of
Theorem 960.1 gives (969.2) for the pure sources. For the stated
mixed sources put $z=|P_{LH}|$ and take $w\in[0,a^2]$ with
$w(1-w)=z^2$. The matrices with the same off-diagonal entry as
$P$ and diagonals $(w,1-w)$ and $(1-w,w)$ are pure sources in the
given neighborhood. Positivity puts $P$ on the segment joining
them. The convexity bound of Theorem 956.1 then gives (969.2)
for $P$. Corollary 967.2 gives the finite transfer. $\square$

## 追加锚（本行以下为增补区）

## 970. Exact qubit reconstruction and the next small-signal term

Use the common measure-and-prepare half-trace loss of §968. Fix
$m\ge3$, put $\omega=e^{2\pi i/m}$, and first consider the qubit
vectors
$\phi_k(t)=\sqrt{1-t}|0\rangle+\sqrt t\,\omega^k|1\rangle$.
Here $0<t<1$ and $0\le k<m$.

**Theorem 970.1 (Exact radius for the qubit phase orbit).**
The minimum worst-case half-trace error after arbitrary common
measurement and preparation is

$$
r_2(t)=\min_{0\le e\le1}
 \sqrt{(e-t)^2+t(1-t)(1-\sqrt{e(1-e)})^2}.
\tag{970.1}
$$

The minimizer is unique. A phase POVM and preparation of a pure
phase vector with excited-state probability $e$ realize the
corresponding objective in (970.1) for every $e$.

*Proof.* The phase unitary is $U=\operatorname{diag}(1,\omega)$.
Averaging a measure-and-prepare channel over the cyclic group
preserves its form and can only improve its worst error. The
covariant channel sends the two diagonal qubit matrix units to
diagonal densities. Define their transition probabilities by
$u=\langle1|\Phi(|0\rangle\langle0|)|1\rangle$ and
$v=\langle0|\Phi(|1\rangle\langle1|)|0\rangle$. The character
of $|0\rangle\langle1|$ is different from the diagonal character
and from that of $|1\rangle\langle0|$ for $m\ge3$. Thus its
image is $z|0\rangle\langle1|$ for a complex scalar $z$.

Write the channel as measurement of effects $M_x$ followed by
preparation of densities $\sigma_x$. The off-diagonal coefficient
has absolute value at most
$\sum_x\sqrt{(M_x)_{00}(M_x)_{11}(\sigma_x)_{00}(\sigma_x)_{11}}$
by positivity of both factors. Cauchy–Schwarz applied with the
two possible groupings of the factors gives

$$
|z|^2\le uv,qquad |z|^2\le(1-u)(1-v).
$$

The same inequalities apply to general outcomes by integration.
The excited population of each returned state is
$e=(1-t)u+t(1-v)$. For fixed $e$, the feasible $u$ increases
with $v$. The product $uv$ increases and $(1-u)(1-v)$ decreases
along this line. They cross at $(u,v)=(e,1-e)$, which is feasible
for every $e\in[0,1]$. Hence $|z|\le\sqrt{e(1-e)}$.

The trace norm of the two-by-two traceless error matrix gives the
half-trace error $\sqrt{(e-t)^2+t(1-t)|1-z|^2}$. The bound on $z$
gives the lower bound in (970.1). For equality at given $e$ use
effects $(2/m)|\chi_k\rangle\langle\chi_k|$, where
$\chi_k=(|0\rangle+\omega^k|1\rangle)/\sqrt2$, and prepare
$\phi_k(e)$ on outcome $k$. The effects sum to identity.
Summing the phases gives output excited probability $e$
and coherence multiplier $\sqrt{e(1-e)}$, using that neither
$\omega$ nor $\omega^2$ is one. This realizes the objective.
The squared objective is strictly convex. The first squared term
is strictly convex, and $1-\sqrt{e(1-e)}$ is nonnegative and
convex, so its square is convex. Thus its minimizer is unique.
$\square$

**Theorem 970.2 (Sharp correction to the cyclic Petz reconstruction radius).**
For fixed $m\ge3$ the radius $\delta_{\rm cl}(\lambda)$ of §968 satisfies

$$
\delta_{\rm cl}(\lambda)
=\sqrt\lambda-3\,2^{-7/3}\lambda^{5/6}+O_m(\lambda)
\qquad(\lambda\downarrow0).
\tag{970.2}
$$

A phase POVM and preparation with excited population
$e=(\lambda/2)^{2/3}$, transferred through the first-two-residue
subspace, attain this expansion. Thus the first correction is
independent of the fixed label count.

*Proof.* In (970.1), constant vacuum preparation has error $\sqrt t$.
A minimizer therefore obeys $|e-t|\le\sqrt t$. Uniformly for
$0\le e\le t+\sqrt t$, the squared objective is

$$
t+e^2-2t\sqrt e+O(t^{3/2}).
$$

Indeed $te=O(t^{3/2})$ there, and replacing $\sqrt{e(1-e)}$ by
$\sqrt e$ in the linear term costs $O(te^{3/2})$.
Put $w=e/t^{2/3}$. The main correction is
$t^{4/3}(w^2-2\sqrt w)$, with unique minimum $-3\,2^{-4/3}t^{4/3}$
at $w=2^{-2/3}$. Evaluating there gives an upper bound and the
uniform expansion gives the matching lower bound. This proves
$r_2(t)^2=t-3\,2^{-4/3}t^{4/3}+O(t^{3/2})$. Taking square roots
gives $r_2(t)=\sqrt t-3\,2^{-7/3}t^{5/6}+O(t)$, achieved to this
order by $e=(t/2)^{2/3}$. The same squared expansion shows that
the unique exact minimizer has ratio tending to one with this
choice of $e$.

For the states in (966.1), project onto residues zero and one
and normalize each vector to obtain $\phi_k(t)$ with
$t=p_1/(p_0+p_1)$. The common half-trace distance to this embedded
qubit ensemble is $\sqrt{1-p_0-p_1}$. The Poisson tail bound
gives $1-p_0-p_1=O(\lambda^2)$ and $t=\lambda+O_m(\lambda^2)$.
The optimum measure-and-prepare radius changes by at most twice
the maximum pairwise error when the ensembles are compared on
the same space, by contractivity on the input and triangle
inequality on the target. For an ensemble supported on a
subspace, its optimum on the larger space agrees with the
subspace optimum. For one direction, any larger-space channel
can be restricted to the subspace inputs and followed by a
compression channel fixing states on the subspace. For the
other, precompose the qubit channel with that compression and
embed its outputs. Both compositions preserve the
measure-and-prepare form. This also shows that unrestricted
preparations on all the Poisson residues are included in the
lower bound.

Thus the replacement of $r_2(t)$ by $\delta_{\rm cl}(\lambda)$
costs $O_m(\lambda)$. The same comparison certifies the displayed
POVM and preparation to this accuracy. The common physical
channels from Theorem 966.1 transfer this error and the attaining
strategy to the actual Petz returns in the iterated limit with
$\lambda$ fixed in the copy limit and then tending to zero.
$\square$

## 追加锚（本行以下为增补区）

## 971. The all-source certificate at matched spectral ratios

Use the physical scalar matrix $K(f,g)$ and the weighted budget
$D_{f,g}$ of §960.

**Theorem 971.1 (Strict certificate for matched retained and environmental ratios).**
For every $t>1$, let the retained eigenvalue ratio be $q_H/q_L=t^2$.
For the environmental weight pair $(f,g)=(1,t^2)/(1+t^2)$,
one has $K(f,g)\prec D_{f,g}$ for every pure retained source.
The same holds for the reversed pair.

For each fixed such retained ratio there are positive constants
$\varepsilon_t,c_t$ such that the full directional coefficient is
at most $4-c_t$ whenever every environmental eigenvalue lies,
up to one common scaling, in either of the two intervals
$(e^{-\varepsilon_t},e^{\varepsilon_t})$ or
$t^2(e^{-\varepsilon_t},e^{\varepsilon_t})$. The bound allows
arbitrary retained densities and faithful finite environments.
It transfers to a finite relative perturbation with additive
$O(\eta)$ by Corollary 967.2.

*Proof.* Scale the retained reference to $\operatorname{diag}(1,t^2)$
and use raw environmental weights $(1,t^2)$. Rephase the retained
eigenbasis to use the real source vector $(1,w)^{\mathsf T}/\sqrt{1+w^2}$
and complementary vector $(-w,1)^{\mathsf T}/\sqrt{1+w^2}$.
The omitted source coordinate is the limit $w=\infty$.
Write $W=\left(\begin{smallmatrix}d&y\\z&-d\end{smallmatrix}\right)$
and use its three complex coordinates $(d,y,z)$. Put $\ell=\log t$.
The raw energy matrix and the raw readout in §956 take the form
$E/(1+w^2)$ and $R/(1+w^2)$, respectively, with

$$
\begin{gathered}
 E_{11}=\frac{2\ell}{t^2-1}(1+w^2/t^4),\
 E_{12}=\frac{2\ell w}{t^2(t^2+1)},\
 E_{13}=\frac{2w[(t^2+1)\ell-(t^2-1)]}{t^2(t^2-1)^2},\
 E_{22}=\frac1{t^4-1}-\frac{4\ell}{(t^4-1)^2}
       +w^2\left(-\frac1{t^2(t^4-1)}
                +\frac{4t^2\ell}{(t^4-1)^2}\right),\
 E_{23}=0,\
 E_{33}=\frac1{2t^2}+\frac{w^2}{2t^4}.
\end{gathered}
$$

The remaining entries of $E$ are fixed by symmetry. In the
output coordinates $(11,12,21)$ the readout numerator is

$$
R=\begin{pmatrix}
1-w^2/t^2 &2w/(1+t^2)&w(t^2+1)/(2t^2)\\
-w(1+1/t^2)/(1+t)&1/(1+t^2)&-w^2/(2t^2)\\
-w(t^2+1)/(t(1+t))&-w^2/(1+t^2)&1/2
\end{pmatrix}.
$$

These expressions follow from (956.1) and (962.1). For example, the
energy is the sum over the two directions $(W,W^*)$ obtained by
multiplying each entry by the corresponding three-pole integral.
For poles $a,a,b$ the integral is
$((b-a)/a-\log(b/a))/(b-a)^2$, and for three distinct poles it is
$-\sum_{\rm cyc}\log(a)/((a-b)(a-c))$. The coincident value is
$1/(2a^2)$. The raw budget equals
$D=\operatorname{diag}(t^2,2t^2/(1+t^2),(t^4+1)/(1+t^2))$.
Normalizing the environmental weights preserves the readout and
multiplies both the energy and the inverse budget by $1+t^2$.
The retained scaling multiplies the readout and the square root
of the energy by the same positive scalar. Hence the Schur
complement reduces the strict certificate to positivity of

$$
F(t,w,\ell)=(1+w^2)E-R^{\mathsf T}D^{-1}R.
$$

This matrix is affine in $\ell$. By differentiation on $t\ge1$,
$2(t-1)/(t+1)\le\log t\le(t^2-1)/(2t)$.
At the lower bound multiply $F$ by
$8t^6(t+1)^3(t^2+1)^2(t^4+1)$, and at the upper bound use the
same factor with power two on $t+1$. Denote these polynomial
matrices by $B_-$ and $B_+$. In each leading principal minor,
substitute $t=1+u$. Every nonzero coefficient is a positive
integer. The complete counts and two endpoint coefficients of
these finite expansions are as follows.

| Endpoint and minor order | Nonzero coefficients | Coefficient of $u$ | Coefficient of $uw^{4j}$ |
| --- | ---: | ---: | ---: |
| Lower, $j=1$ | 42 | 512 | 512 |
| Lower, $j=2$ | 135 | 65,536 | 65,536 |
| Lower, $j=3$ | 287 | 8,388,608 | 8,388,608 |
| Upper, $j=1$ | 42 | 256 | 256 |
| Upper, $j=2$ | 132 | 16,384 | 16,384 |
| Upper, $j=3$ | 276 | 1,048,576 | 1,048,576 |

Equivalently, the expansions can be generated by the following
exact arithmetic, using the displayed matrices as SymPy expressions
with $L$ for $\ell$ and the polynomial variables $t,w,u$.

```python
for ell, power, expected in [
    (2*(t-1)/(t+1), 3, [42, 135, 287]),
    ((t**2-1)/(2*t), 2, [42, 132, 276]),
]:
    scale = 8*t**6*(t+1)**power*(t**2+1)**2*(t**4+1)
    matrix = F.subs(L, ell).applyfunc(lambda x: sympy.cancel(scale*x))
    for j, count in enumerate(expected, start=1):
        minor = matrix[:j, :j].det()
        polynomial = sympy.Poly(minor.subs(t, 1+u).expand(), u, w)
        assert len(polynomial.terms()) == count
        assert all(c.is_Integer and c > 0 for c in polynomial.coeffs())
        assert polynomial.coeff_monomial(u) > 0
        assert polynomial.coeff_monomial(u*w**(4*j)) > 0
```

The minors have degree at most $4j$ in $w$ and only even powers.
The term proportional to $u$ gives strict positivity for every
finite $w$ and $u>0$. The term proportional to $uw^{4j}$ proves
strict positivity after dividing by $(1+w^2)^{2j}$ at the omitted
source coordinate. Sylvester's criterion gives two positive
definite matrices, so affine interpolation gives the same
property at $\ell=\log t$. Reversing the environmental labels
takes $W$ to $W^*$ and interchanges the second and third budget
coordinates.

For each fixed $t>1$, the certificate at equal environmental
weights is also strict by Theorem 961.1, at every pure source.
Compactness of the pure sources and continuity give a uniform
positive gap from the budget on sufficiently small neighborhoods
of each of these three ordered pairs. By shrinking the
neighborhoods, the certificate improves by a common multiplicative
factor below one. If the two spectral intervals in the statement
are sufficiently narrow, every normalized pair falls in one
of the three neighborhoods. Singletons use equal weights, as
in §962. Applying the pair-and-singleton sum of Theorem 960.1
gives the uniform strict full-trace coefficient. Its extension to
mixed sources uses the convexity inequality of §956. The finite
bound follows from Corollary 967.2. $\square$

## 追加锚（本行以下为增补区）

## 972. The first three-label correction to cyclic reconstruction

Fix $m\ge3$, use the Poisson residue probabilities $p_r$ of (966.1),
and write $\delta_m(\lambda)$ for the common measure-and-prepare
half-trace reconstruction radius of §968. The labels and the common
preparation channel have the same meanings as there. All asymptotic
statements below are for fixed $m$ as $\lambda\downarrow0$.

**Theorem 972.1 (Sharp small-signal radius and the first label dependence).**
For each fixed $m\ge3$,

$$
\delta_m(\lambda)=\sqrt\lambda
 -3\,2^{-7/3}\lambda^{5/6}-25\,2^{-17/3}\lambda^{7/6}
 -\mathbf{1}_{\{m=3\}}\,2^{-5/6}\lambda^{4/3}
 +O_m(\lambda^{3/2}).
\tag{972.1}
$$

A Fourier basis measurement of the full residue space and a qubit
preparation after each outcome attain this expansion. The physical
Petz experiments of Theorem 966.1 have this limiting radius, with
$\lambda$ fixed in their copy limit and then tending to zero as in §968.
The infimum defining the radius allows preparations on the entire
residue space.

*Proof.* Let $t=p_1/(p_0+p_1)$ and $s(e)=\sqrt{e(1-e)}$.
Write
$F_t(e)=(e-t)^2+t(1-t)(1-s(e))^2$
for the squared qubit objective in (970.1). Put $w_0=2^{-2/3}$ and
$f(w)=w^2-2\sqrt w$. For a qubit optimizer, the vacuum upper bound
gives $e\le t+\sqrt t$. Uniformly on this interval,
$F_t(e)=t+e^2-2t\sqrt e+O(t^{3/2})$.
Comparing with $e=t^{2/3}w_0$ and dividing by $t^{4/3}$ bounds
$f(e/t^{2/3})$ above. Since $f(w)\to\infty$ as $w\to\infty$,
the optimizer has bounded $w=e/t^{2/3}$. On bounded $w\ge0$ the
exact formula gives

$$
F_t(t^{2/3}w)=t+t^{4/3}f(w)-t^{5/3}w+O(t^2).
\tag{972.2}
$$

Indeed $(e-t)^2$ contributes $-2te$ and the term
$t(1-t)s(e)^2$ contributes $te$ at order $t^{5/3}$.
Replacing $\sqrt{1-e}$ by one in the remaining square-root term
costs $O(te^{3/2})=O(t^2)$; its other normalization errors are
also $O(t^2)$ on this scale. The function $f$ has its unique
minimum $f(w_0)=-3\,2^{-4/3}$ and satisfies
$f(w)-f(w_0)\ge(w-w_0)^2$ by $f''\ge2$ on $(0,\infty)$
and continuity at zero. Thus, with $x=w-w_0$,

$$
F_t(t^{2/3}w)
\ge t+t^{4/3}f(w_0)-t^{5/3}w_0
   +t^{4/3}(x^2-t^{1/3}x)-O(t^2).
$$

Completing the square gives $x^2-t^{1/3}x\ge-t^{2/3}/4$.
The choice $e_0=t^{2/3}w_0$ therefore achieves the optimal
squared radius to within $O(t^2)$, and

$$
r_2(t)=\sqrt t
 -3\,2^{-7/3}t^{5/6}-25\,2^{-17/3}t^{7/6}
 +O(t^{3/2}).
\tag{972.3}
$$

Here the coefficient at order $t^{7/6}$ is
$-w_0/2-f(w_0)^2/8=-2^{-5/3}-9\,2^{-17/3}
=-25\,2^{-17/3}$. Also
$\sqrt{F_t(e_0)}=r_2(t)+O(t^{3/2})$.

Write $a=\sqrt{p_0p_1}$, $\varepsilon=1-p_0-p_1$ and
$b_m=\sqrt{p_{m-1}p_0}$. The Poisson series gives
$\varepsilon=O_m(\lambda^2)$,
$t=\lambda+O_m(\lambda^2)$,
$a=(1-\varepsilon)\sqrt{t(1-t)}$,
$b_3=\lambda/\sqrt2+O(\lambda^2)$ and
$b_m=O_m(\lambda^{3/2})$ for $m\ge4$. All the adjacent pairs
$\sqrt{p_i p_{i+1}}$ with $1\le i\le m-2$ are
$O_m(\lambda^{3/2})$. Throughout the proof adjacency is
directed cyclically, with the pair $(m-1,0)$ included once.

For the upper bound let $\omega=e^{2\pi i/m}$ and measure in
the Fourier basis
$f_k=m^{-1/2}\sum_{j=0}^{m-1}\omega^{kj}|j\rangle$.
Prepare
$\phi_k(e_0)=\sqrt{1-e_0}|0\rangle+\sqrt{e_0}\,\omega^k|1\rangle$
on outcome $k$. Covariance gives the same error for every label.
At label zero the returned state $\sigma$ is supported on the
qubit, its excited probability is $e_0$, and its real off-diagonal
entry is

$$
s(e_0)\left(a+b_m+\sum_{i=1}^{m-2}\sqrt{p_i p_{i+1}}\right).
\tag{972.4}
$$

Indeed the outcome probability is
$m^{-1}\sum_{i,j}\sqrt{p_i p_j}\,\omega^{k(j-i)}$,
whereas the prepared $01$ entry is $s(e_0)\omega^{-k}$.
Summing over $k$ selects exactly $j-i=1\pmod m$, including
$(i,j)=(m-1,0)$.

Compare $\sigma$ first to the normalized qubit target at label zero.
Let $c=\sqrt{t(1-t)}$ and $d=c(1-s(e_0))$.
Their squared distance is $(e_0-t)^2+(d-h)^2$, where

$$
h=s(e_0)\left(b_m+\sum_{i=1}^{m-2}\sqrt{p_i p_{i+1}}
                        -\varepsilon c\right)
  =s(e_0)\bigl(b_m+O_m(\lambda^{3/2})\bigr).
$$

Here $d\asymp\sqrt\lambda$, $e_0-t=O_m(\lambda^{2/3})$ and
$h=O_m(\lambda^{4/3})$. The derivative of
$y\mapsto\sqrt{(e_0-t)^2+y^2}$ is
$1+O_m(\lambda^{1/3})$ on the segment between $d-h$ and $d$.
Consequently this qubit distance is
$r_2(t)-s(e_0)b_m+O_m(\lambda^{3/2})$.
The derivative error is $O_m(\lambda^{5/3})$ and the omitted
adjacent pairs cost $O_m(\lambda^{11/6})$, both within the stated
remainder.

To compare to the full pure target $\rho_0$, decompose
$\rho_0-\sigma$ into its qubit block $A$, tail block $D$ and
cross block $B$. The block $A$ differs by operator norm
$\varepsilon$ from the normalized qubit difference, so
$\alpha=\lambda_{\max}(A)\asymp\sqrt\lambda$.
Moreover $\|D\|=\varepsilon$ and
$\|B\|^2=(1-\varepsilon)\varepsilon$, using operator norms.
The full difference is a rank-one positive operator minus a
positive matrix, hence has at most one positive eigenvalue.
Its trace is zero, so its half-trace norm is its largest
eigenvalue $\mu$. Compression gives $\mu\ge\alpha$.
For small $\lambda$ this is larger than $\varepsilon$, and the
Schur complement gives

$$
\mu\le\alpha+\frac{\|B\|^2}{\mu-\varepsilon}
       =\alpha+O_m(\lambda^{3/2}).
$$

The change from the normalized qubit difference to $A$ costs
only $O_m(\varepsilon)$. We have therefore proved

$$
\delta_m(\lambda)
 \le r_2(t)-s(e_0)b_m+O_m(\lambda^{3/2}).
\tag{972.5}
$$

For the lower bound choose a channel within $\lambda^2$ of the
infimum and twirl it over the cyclic group. Let $L$ be the
worst-case error after twirling; then
$\delta_m(\lambda)\le L\le\delta_m(\lambda)+\lambda^2$.
Preparations of this channel may occupy the entire residue space.
Set $P=|0\rangle\langle0|+|1\rangle\langle1|$ and follow the
channel by
$R(X)=PXP+\operatorname{Tr}((I-P)X)|0\rangle\langle0|$,
identifying its output with a qubit. This channel is covariant
and fixes all qubit states. Applied to the target, it gives
excited probability $p_1$ and real coherence $a$ at label zero.
By contractivity the distance between this target and the
composed output is at most $L$. Call the composed channel
$\Psi$. It is covariant and measure-and-prepare.

On a normalized qubit phase input let $e$ denote the returned
excited probability, and set
$u=\langle1|\Psi(|0\rangle\langle0|)|1\rangle$.
Nonnegative populations give $(1-t)u\le e$. Covariance implies
that only diagonal input matrix units contribute to output
populations, so the composed output on the full orbit has
excited probability $(1-\varepsilon)e+\eta$, where
$0\le\eta\le\varepsilon$. Testing the excited-state projector
and using $p_1=(1-\varepsilon)t$ gives
$(1-\varepsilon)|e-t|\le L+\varepsilon$.
The vacuum strategy gives
$L\le\sqrt{1-p_0}+\lambda^2=O_m(\sqrt\lambda)$,
so $e=O_m(\sqrt\lambda)$ and $u=O_m(\sqrt\lambda)$.

For each input pair $(i,j)$, a measure-and-prepare decomposition
$\Psi(X)=\sum_x\operatorname{Tr}(M_xX)\sigma_x$ gives

$$
\big|\langle0|\Psi(|i\rangle\langle j|)|1\rangle\big|
 \le
 \left(\sum_x(M_x)_{jj}(\sigma_x)_{11}\right)^{1/2}
 \left(\sum_x(M_x)_{ii}(\sigma_x)_{00}\right)^{1/2}.
\tag{972.6}
$$

Indeed positivity bounds each summand in modulus by
$\sqrt{(M_x)_{jj}(M_x)_{ii}(\sigma_x)_{11}(\sigma_x)_{00}}$,
and Cauchy–Schwarz gives (972.6). The sums can also be
integrals. Under covariance an input matrix unit $|i\rangle\langle j|$
has character $\omega^{i-j}$, whereas the output $01$ entry has
character $\omega^{-1}$. Thus only $j-i=1\pmod m$ contributes
to that entry. For the wraparound pair $(m-1,0)$ the first
factor in (972.6) is $\sqrt u$ and the second is at most one.
Every other omitted multiplier is bounded by one.

Compare the compressed full input and target with the normalized
qubit input and target. Their excited probabilities change by
$O_m(\varepsilon)$. The main $01$ pair changes only by its
normalization factor $1-\varepsilon$; the target coherence has
the same factor. The remaining output coherences have total
modulus at most
$b_m\sqrt u+\sum_{i=1}^{m-2}\sqrt{p_i p_{i+1}}$.
The qubit trace norm and the triangle inequality therefore cost
at most $b_m\sqrt u+O_m(\lambda^{3/2})$ in this comparison.
The restriction of $\Psi$ to normalized qubit inputs is itself
a covariant measure-and-prepare qubit channel. The fixed-$e$
lower bound proved in Theorem 970.1 now yields

$$
L\ge\sqrt{F_t(e)}-b_m\sqrt u-O_m(\lambda^{3/2}).
\tag{972.7}
$$

The preliminary estimate $u=O_m(\sqrt\lambda)$ gives
$b_m\sqrt u=O_m(\lambda^{5/4})$. Combining (972.7), (972.5)
and $L\le\delta_m(\lambda)+\lambda^2$ gives
$\sqrt{F_t(e)}\le r_2(t)+O_m(\lambda^{5/4})$, and hence
$F_t(e)\le r_2(t)^2+O_m(\lambda^{7/4})$.
The earlier uniform expansion remains valid for
$e\le C_m\sqrt t$. Together with (972.3), it bounds
$f(w)$ above for $w=e/t^{2/3}$, so $w$ is bounded.
Using (972.2) once more and the squared form of (972.3) gives

$$
f(w)-f(w_0)
 \le t^{1/3}(w-w_0)+O_m(t^{5/12}+t^{2/3})
 =O_m(t^{1/3}).
$$

Here $t\asymp\lambda$, $7/4-4/3=5/12>1/3$, and boundedness
of $w$ justifies the last estimate. Strong convexity thus gives
$w=w_0+O_m(t^{1/6})$. Since $w_0>0$, it follows that

$$
\sqrt u\le\sqrt{e/(1-t)}
     \le t^{1/3}\sqrt{w_0}+O_m(t^{1/2}).
$$

Use $\sqrt{F_t(e)}\ge r_2(t)$ in (972.7), and then use
$L\le\delta_m(\lambda)+\lambda^2$. Since $b_m=O_m(\lambda)$,
the error in the last bound for $\sqrt u$ contributes only
$O_m(\lambda^{3/2})$. We obtain

$$
\delta_m(\lambda)
 \ge r_2(t)-b_m t^{1/3}\sqrt{w_0}-O_m(\lambda^{3/2}).
$$

In (972.5),
$s(e_0)=t^{1/3}\sqrt{w_0}+O(t)$ gives the matching upper bound.
This lower bound includes arbitrary tail preparations because
$R$ was applied only after the unrestricted channel, and its
comparison was in the contractive direction. Such preparations
cannot improve any coefficient displayed in (972.1).

Replacing $t$ by $\lambda$ in (972.3) costs
$O_m(\lambda^{3/2})$. For $m=3$,

$$
b_3 t^{1/3}\sqrt{w_0}
 =2^{-5/6}\lambda^{4/3}+O(\lambda^{7/3}),
$$

whereas for $m\ge4$ the corresponding product is
$O_m(\lambda^{11/6})$, hence within the remainder in (972.1).
This proves that expansion and the asserted attaining strategy.

Finally, suppose two experiments admit channels in both
directions with worst half-trace errors at most $d_1,d_2$.
Transporting a measure-and-prepare reconstruction by these two
channels preserves its form and changes its error by at most
$d_1+d_2$, by the triangle inequality and contractivity.
Applying the same argument in the opposite direction bounds
the absolute difference of the optimal radii by $d_1+d_2$.
Theorem 966.1 sends these comparison errors to zero at each
fixed $\lambda$ with the same label set. Sending $\lambda$ to
zero afterwards proves the physical assertion. $\square$

## 追加锚（本行以下为增补区）

## 973. A common correction from the omitted residue

**Theorem 973.1 (The coefficient of order three halves).**
Under Theorem 972.1, for each fixed $m\ge3$ as $\lambda\downarrow0$,

$$
\delta_m(\lambda)=\sqrt\lambda
 -3\,2^{-7/3}\lambda^{5/6}-25\,2^{-17/3}\lambda^{7/6}
 -\mathbf{1}_{\{m=3\}}\,2^{-5/6}\lambda^{4/3}
 -\frac{289}{768}\lambda^{3/2}+o_m(\lambda^{3/2}).
\tag{973.1}
$$

A full residue Fourier measurement followed by qubit preparation
with the exact minimizer of (970.1) attains the expansion. The
infimum allows preparations on the entire residue space. The physical
Petz limit is taken first at fixed $\lambda$ in the copy limit of
Theorem 966.1, and then $\lambda\downarrow0$, as in §972.

*Proof.* Retain the notation of §972 and let $e_*$ minimize $F_t$,
with $w_*=e_*/t^{2/3}$. On a compact positive neighborhood of
$w_0$, expand one order beyond (972.2) to obtain

$$
F_t(t^{2/3}w)
=t+t^{4/3}\big(f(w)-t^{1/3}w+t^{2/3}w^{3/2}+O(t)\big).
\tag{973.2}
$$

The remainder and its first $w$ derivative are uniform there, by
expanding $\sqrt{1-t^{2/3}w}$. Since $f''(w_0)=3$ and $w_*\to w_0$,
the stationarity equation gives
$w_*=w_0+t^{1/3}/3+O(t^{2/3})$. The minimized coefficient at order
$t^2$ is $w_0^{3/2}-1/6=1/3$. In the square-root expansion the
coefficient at $t^{3/2}$ is
$1/6-3/16-27/256=-97/768$. The Poisson series gives
$t=\lambda-\lambda^2+O_m(\lambda^3)$, which contributes a further
$-\lambda^{3/2}/2$ through $\sqrt t$.

We first improve the compressed lower estimate (972.7). As there,
take, for each $\lambda$, a channel within $\lambda^2$ of the
infimum, twirl it to obtain $\Phi$, and compress its output to
obtain $\Psi$. The tolerance satisfies
$\lambda^2=o(\lambda^{3/2})$; the twirled worst-case error $L$
obeys $\delta_m(\lambda)\le L\le\delta_m(\lambda)+\lambda^2$.
Denote the distance after compression by $r_C$, and put
$z=\langle0|\Psi(|0\rangle\langle1|)|1\rangle$.
Use exactly the transition convention of §970:

$$
u=\langle1|\Psi(|0\rangle\langle0|)|1\rangle,\qquad
v=\langle0|\Psi(|1\rangle\langle1|)|0\rangle,\qquad
e=(1-t)u+t(1-v).
$$

Thus $v$ is the vacuum population on input $1$, and $1-v$ is
its excited population. The localization in §972 gives
$w=e/t^{2/3}\to w_0$. The coherence estimate leading to (972.7)
also gives

$$
\sqrt{(e-t)^2+t(1-t)(1-|z|)^2}
 \le r_C+b_m\sqrt u+O_m(\lambda^{3/2}).
\tag{973.3}
$$

The right side is $r_2(t)+O_m(\lambda^{4/3})$ by (972.5) and
$u\le e/(1-t)$. After squaring, the excess above $r_2(t)^2$
is $O_m(\lambda^{11/6})$. Since $|z|\le s(e)$ and
$F_t(e)\ge r_2(t)^2$, the left square exceeds $r_2(t)^2$ by at
least $t(1-t)(s(e)-|z|)(2-s(e)-|z|)$. It follows that
$|z|/s(e)\to1$. In the notation of §970, $|z|^2\le uv$ and
$u\le e/(1-t)$ imply $v\to1$.

For the input pair $(1,2)$, write the measure-and-prepare
representation as
$\Psi(X)=\sum_x\operatorname{Tr}(M_xX)\sigma_x$.
For $i,j$ indexing input residues and $0,1$ indexing output
coordinates, positivity and the opposite Cauchy–Schwarz grouping
to (972.6) give

$$
\begin{aligned}
\big|\langle0|\Psi(|i\rangle\langle j|)|1\rangle\big|
&\le\sum_x
 \sqrt{(M_x)_{ii}(M_x)_{jj}(\sigma_x)_{00}(\sigma_x)_{11}}\\
&\le
 \left(\sum_x(M_x)_{ii}(\sigma_x)_{11}\right)^{1/2}
 \left(\sum_x(M_x)_{jj}(\sigma_x)_{00}\right)^{1/2}.
\end{aligned}
$$

These sums may also be integrals. For $(i,j)=(1,2)$, the first
squared factor is the excited population on input $1$, namely
$1-v$, and the second is the vacuum population on input $2$,
which is at most one. Explicitly,

$$
\big|\langle0|\Psi(|1\rangle\langle2|)|1\rangle\big|
\le\sqrt{1-v}\,
 \sqrt{\langle0|\Psi(|2\rangle\langle2|)|0\rangle}
\le\sqrt{1-v}=o(1).
$$

Its Poisson amplitude is $\sqrt{p_1p_2}=O_m(\lambda^{3/2})$,
so this pair contributes $o_m(\lambda^{3/2})$.
The directed pairs are precisely $j-i=1\pmod m$, as in §972;
in particular $(1,2)$ and the wrap pair $(m-1,0)$ are distinct
for every $m\ge3$, and the wrap pair is counted once.
All other nonwrap omitted pairs have total amplitude
$O_m(\lambda^2)$. The normalization and diagonal errors still
cost $O_m(\lambda^2)$. Thus

$$
 r_C\ge \sqrt{F_t(e)}-\frac{b_m}{\sqrt{1-t}}\,t^{1/3}\sqrt w
         -o_m(\lambda^{3/2}).
\tag{973.4}
$$

On the compact positive range for $w,w_*$, the strong convexity
of $F_t$ from (970.1) gives
$F_t(e)-F_t(e_*)\ge(e-e_*)^2$. As both square roots are
$O_m(\sqrt t)$, their difference is at least
$c\,t^{5/6}(w-w_*)^2$ for a positive constant $c$.
The linear bound for $\sqrt w-\sqrt{w_*}$ on this compact
interval lets us minimize the quadratic loss minus
$O(b_m t^{1/3})|w-w_*|$. The total cost is
$O(b_m^2t^{-1/6})=O_m(t^{11/6})$. Replacing $w_*$ by $w_0$
and $(1-t)^{-1/2}$ by one costs $O_m(t^{5/3})$. Consequently

$$
 r_C\ge r_2(t)-b_m t^{1/3}\sqrt{w_0}-o_m(\lambda^{3/2}).
\tag{973.5}
$$

For the upper bound the Fourier strategy with $e_*$ has
qubit error $r_2(t)-b_m t^{1/3}\sqrt{w_0}+o_m(\lambda^{3/2})$
by the calculation of (972.4). The derivative differs from
one by $O_m(t^{1/3})$, so its effect on the $O_m(t^{4/3})$
wrap contribution is $o_m(\lambda^{3/2})$.

To track the full output in the lower bound write
$\sigma=\Phi(\rho_0)$, and let $h$ be its mass on the tail.
In the block decomposition of $\rho_0-\sigma$ write $A$ for the
qubit block on $\operatorname{span}\{|0\rangle,|1\rangle\}$,
$D$ for the tail block on residues $2,\ldots,m-1$, and $B$ for
the block mapping the tail into the qubit. The trace-zero
compressed difference $C=R(\rho_0)-R(\sigma)$ obeys
$A=C+(h-\varepsilon)|0\rangle\langle0|$.
One has $C/\sqrt\lambda\to
\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$
because its diagonal is $O_m(\lambda^{2/3})$ and the output
$01$ coherence is $O_m(\lambda^{5/6})$. The latter follows from
$|z|\le s(e)$ and the omitted-input bounds. In particular a
normalized top eigenvector of $C$ has vacuum probability
$1/2+o(1)$. Its Rayleigh quotient in $A$ implies
$\lambda_{\max}(A)\ge r_C+(h-\varepsilon)(1/2+o(1))$.
But the full error is at least $\lambda_{\max}(A)$ and, by
(972.5) and the near-optimality, at most
$r_2(t)-b_m t^{1/3}\sqrt{w_0}+O_m(\lambda^{3/2})$.
Together with (973.5) this implies $h=O_m(\lambda^{3/2})$.

For any output tail index $j$, its population on vacuum input
is at most $h/p_0$ by covariance and nonnegative diagonal
populations. An output cross entry of a nontrivial character
receives no diagonal input contribution. For any off-diagonal
input pair involving the vacuum, group the measure-and-prepare
Cauchy–Schwarz bound so the vacuum input is coupled with the
output tail index. This bounds the multiplier by
$\sqrt{h/p_0}$. Its Poisson amplitude is $O_m(\sqrt\lambda)$.
Off-diagonal pairs with both input indices nonzero have
amplitude $O_m(\lambda^{3/2})$ and multiplier at most one.
Thus the output cross block is $o_m(\lambda)$ in operator norm.
The target cross block is
$(\lambda/\sqrt2)|0\rangle\langle2|+o_m(\lambda)$, so $B$
has this same leading term, and
$\|D\|\le\varepsilon+h=O_m(\lambda^{3/2})$.

Let $\mu$ be the top eigenvalue of the full difference.
It is its half-trace loss as in §972 and
$\mu/\sqrt\lambda\to1$ from (972.1) or the compression bound.
The matrix $A+B(\mu I-D)^{-1}B^*$ has top eigenvalue $\mu$
by the Schur complement for the positive semidefinite singular
matrix $\mu I-(\rho_0-\sigma)$. Here

$$
 B(\mu I-D)^{-1}B^*
 =\tfrac12\lambda^{3/2}|0\rangle\langle0|+o_m(\lambda^{3/2}).
\tag{973.6}
$$

A top eigenvector of $A$ also has vacuum probability
$1/2+o(1)$ since $A-C=O_m(\lambda^{3/2})$. Its Rayleigh
quotient yields
$\mu\ge\lambda_{\max}(A)+\lambda^{3/2}/4+o_m(\lambda^{3/2})$.
Using $\lambda_{\max}(A)\ge r_C-\varepsilon$ proves the lower
bound with this added coefficient. Since
$L-\delta_m(\lambda)\le\lambda^2=o(\lambda^{3/2})$, the same
lower bound holds for the infimum.

For the Fourier strategy $h=0$, so the same Schur expansion
holds with the target cross block exactly. The top eigenvector
of the Schur matrix has vacuum probability $1/2+o(1)$ since
the same normalized qubit limit holds. Its Rayleigh quotient
bounds $\mu$ from above by
$\lambda_{\max}(A)+\lambda^{3/2}/4+o_m(\lambda^{3/2})$.
The latter qubit eigenvalue differs by at most $\varepsilon$
from the normalized qubit estimate already proved for the
Fourier strategy. Hence the coefficient $1/4$ is attained.
For $m=3$, the expansions $t=\lambda+O(\lambda^2)$ and
$b_3=\lambda/\sqrt2+O(\lambda^2)$ give
$t^{1/3}=\lambda^{1/3}+O(\lambda^{4/3})$. Hence

$$
\begin{aligned}
b_3t^{1/3}\sqrt{w_0}
&=\left(\frac{\lambda}{\sqrt2}+O(\lambda^2)\right)
  \left(\lambda^{1/3}+O(\lambda^{4/3})\right)2^{-1/3}\\
&=2^{-5/6}\lambda^{4/3}+O(\lambda^{7/3}).
\end{aligned}
$$

For $m\ge4$, the corresponding product is
$O_m(\lambda^{11/6})=o_m(\lambda^{3/2})$.
Combining the Schur coefficient $1/4$ with $-97/768-1/2$
gives $-289/768$, proving (973.1). Both channel comparisons
in §972 apply with the same order of limits. $\square$

## 追加锚（本行以下为增补区）

## 974. The all-source weighted certificate at arbitrary mismatched ratios

This section extends §971 from matched ratios to both open pole-ordering
regions, without restricting the retained source angle. The two boundary
inputs are Theorem 961.1 (equal environmental weights) and Theorem 971.1
(matched ratios). All statements use the physical matrices and the full
trace norm of §§956 and 960. The proof is an exact rational and integer
polynomial certificate, with its complete replay below.

**Theorem 974.1 (Universal weighted scalar certificate).**
Let $Q$ be any faithful retained qubit, let $P$ be any pure retained
source, and let $f,g>0$ with $f+g=1$. Set
$\theta=q_H/(q_L+q_H)$ and $\lambda=1-\theta$. Then the physical
scalar matrix of §956 satisfies

$$
K(f,g)\preceq D_{f,g}
=\operatorname{diag}(\theta,\theta f+\lambda g,
                                  \theta g+\lambda f).
\tag{974.1}
$$

The inequality is strict whenever $q_L<q_H$. In particular the new
mismatched region consists of every pair

$$
(x,y)\in(1,\infty)^2,\qquad x\ne y,\qquad
q_H/q_L=x^2,\quad \max(f,g)/\min(f,g)=y^2,
\tag{974.2}
$$

and every pure source, including central coherent sources.

*Proof.* Interchanging the environmental labels exchanges the second
and third readout coordinates and takes $W$ to $W^*$, so it suffices
to use raw environmental weights $(1,y^2)$ with $y\ge1$. Scale the
retained reference to $Q_0=\operatorname{diag}(1,x^2)$. Rephase its
eigenbasis so that

$$
\psi=\frac{(1,w)^{\mathsf T}}{\sqrt n},\qquad
\psi^\perp=\frac{(-w,1)^{\mathsf T}}{\sqrt n},\qquad
n=1+w^2,\quad 0\le w<\infty.
$$

The other source endpoint is $w=\infty$. Write
$W=\left(\begin{smallmatrix}d&z\\h&-d\end{smallmatrix}\right)$,
with three arbitrary complex coordinates, and put $X=\log x$, $Y=\log y$.
For positive poles define

$$
I(a,b,c)=\int_0^\infty\frac{ds}{(s+a)(s+b)(s+c)}.
$$

For distinct poles this is
$-\sum_{\mathrm{cyc}}\log a/((a-b)(a-c))$. The repeated-pole formula is
$I(a,a,b)=((b-a)/a-\log(b/a))/(b-a)^2$, and
$I(a,a,a)=1/(2a^2)$. These formulas follow by partial fractions and
continuous extension.

In the coordinate order $(d,z,h)$, the raw energy matrix is $E/n$,
where $E$ is real symmetric and

$$
\begin{aligned}
E_{11}&=\frac{2Y}{y^2-1}\left(1+\frac{w^2}{x^4}\right),\\
E_{12}&=w\left[y^2 I(1,y^2,x^2y^2)-I(x^2y^2,1,x^2)\right],\\
E_{13}&=w\left[-y^2I(x^2,y^2,x^2y^2)+I(y^2,1,x^2)\right],\\
E_{22}&=y^2w^2I(1,x^2y^2,x^2y^2)+I(x^2y^2,1,1),\\
E_{23}&=0,\\
E_{33}&=y^2 I(x^2,y^2,y^2)+w^2I(y^2,x^2,x^2).
\end{aligned}
\tag{974.3}
$$

Indeed these are obtained by expanding both actual terms of (962.1),
with weights $(1,y^2)$ and source $(1,w)^{\mathsf T}/\sqrt n$.
The raw readout matrix in coordinates $(11,12,21)$ of the source
output basis is $R/n$, where the Sylvester formula (956.1) gives

$$
R=\begin{pmatrix}
1-w^2/x^2&\dfrac{w(y+x)}{x(xy+1)}&\dfrac{w(xy+1)}{x(y+x)}\\
-\dfrac{w(x^2+1)}{x^2(y+1)}&\dfrac1{xy+1}&-\dfrac{w^2}{x(y+x)}\\
-\dfrac{yw(x^2+1)}{x^2(y+1)}&-\dfrac{yw^2}{x(xy+1)}&\dfrac y{y+x}
\end{pmatrix}.
\tag{974.4}
$$

Set

$$
D_0=\operatorname{diag}\left(
\frac{x^2(1+y^2)}{1+x^2},\frac{x^2+y^2}{1+x^2},
\frac{1+x^2y^2}{1+x^2}\right),\qquad
F=nE-R^{\mathsf T}D_0^{-1}R.
\tag{974.5}
$$

Here is the normalization explicitly. For
$Q=Q_0/(1+x^2)$ and $(f,g)=(1,y^2)/(1+y^2)$, the physical energy,
readout and budget matrices are respectively

$$
\mathbf E=\frac{(1+x^2)^2(1+y^2)}n E,\qquad
R_{\mathrm{phys}}=\frac{1+x^2}{n}R,\qquad
D_{f,g}=\frac{D_0}{1+y^2}.
$$

Their Schur difference is

$$
\mathbf E-R_{\mathrm{phys}}^{\mathsf T}D_{f,g}^{-1}R_{\mathrm{phys}}
=\frac{(1+x^2)^2(1+y^2)}{n^2}F.
\tag{974.6}
$$

Thus it suffices to prove $F\succ0$. This also proves positivity of
$\mathbf E$; equivalently one may use its physical positivity from §956.
The argument applies to complex directions because all the displayed
real symmetric positive matrices define positive Hermitian forms.

Assume now $x,y>1$ and $x\ne y$. Use the two pole-ordering charts

$$
\begin{array}{c|cccc}
&x&y&X&Y\\ \hline
A&t&tr&L&L+N\\
B&tr&t&L+N&L
\end{array}
\qquad t>1,\quad r>1.
\tag{974.7}
$$

Here $L=\log t$ and $N=\log r$. For example chart $A$ orders the
four distinct product poles as $1<t^2<t^2r^2<t^4r^2$; chart $B$
orders them as $1<t^2<t^2r^2<t^4r^2$ with the retained and
environmental labels exchanged. The repeated input poles in
(974.3) retain their exact repeated-pole formulas.

For $a\ge1$, differentiation gives

$$
\ell_-(a)=\frac{2(a-1)}{a+1}\le\log a
\le\frac{a^2-1}{2a}=\ell_+(a).
\tag{974.8}
$$

In either chart $F$ is affine in the two variables $L,N$.
Crucially the intervals are coupled through (974.7): for example
$\log y=L+N$ in chart $A$, rather than an independently enclosed
third logarithm. The divided differences in (974.3) therefore reduce
(974.6) to four rational corner matrices per ordering. If each corner
is positive definite, convex interpolation of matrices proves the
claim at the actual logarithms.

The following common positive factors clear all four corner
matrices in the respective charts:

$$
\begin{aligned}
H={}&(r+1)^3(r^2+1)(t+1)^2(rt-1)(rt+1)
       (rt^2-1)^2(rt^2+1)^2(r^2t^4+1),\\
C_A={}&rt^6(rt+1)(r^2t^2+1)H,\\
C_B={}&r^6t^6(t^2+1)H.
\end{aligned}
\tag{974.9}
$$

For chart $J\in\{A,B\}$ and signs $\epsilon,\delta\in\{-,+\}$,
put
$B_{J,\epsilon\delta}=C_JF_J(t,r,w,\ell_\epsilon(t),\ell_\delta(r))$.
Its entries are integer polynomials. For each of its three leading
principal minors $p_j$, substitute $t=1+u$, $r=1+v$.
Every nonzero coefficient is a positive integer. Each minor has only
even powers of $w$, has degree at most $4j$ in $w$, and has the
following two coefficients, independent of the corner signs:

$$
\begin{array}{c|cc}
&[u^{3j+1}v^0w^0]p_j&[u^{3j+1}v^0w^{4j}]p_j\\ \hline
A&2^{12j+2}&2^{12j+2}\\
B&2^{11j+2}&2^{11j+2}
\end{array}
\tag{974.10}
$$

The exact nonzero coefficient counts are:

| Chart | $L$ endpoint | $N$ endpoint | Order 1 | Order 2 | Order 3 |
| --- | --- | --- | ---: | ---: | ---: |
| A | lower | lower | 1060 | 6606 | 20860 |
| A | lower | upper | 1128 | 6940 | 21782 |
| A | upper | lower | 1108 | 6823 | 21320 |
| A | upper | upper | 1176 | 7159 | 22252 |
| B | lower | lower | 1198 | 7191 | 22276 |
| B | lower | upper | 1198 | 7269 | 22575 |
| B | upper | lower | 1254 | 7433 | 22782 |
| B | upper | upper | 1254 | 7513 | 23088 |

The complete exact-arithmetic replay below derives (974.3) and
(974.4) independently from the physical formulas before verifying
all these polynomial statements. No floating-point estimate enters
the sign proof.

Since $u>0$ and $v>0$, the first coefficient in (974.10) makes every
leading principal minor strictly positive at every finite $w$.
For real source coordinates $[a:b]$ with $a>0$, the normalized
matrix $F/(1+w^2)^2$ equals
$a^4F(b/a)/(a^2+b^2)^2$. The numerator homogenizes entrywise
to degree four since $E$ and $R$ each have degree at most two in
$w$. The two unit output vectors and the physical Schur difference
in (974.6) are continuous as $[a:b]\to[0:1]$. Thus the $j$-th
minor at this endpoint is the limit after division by
$(1+w^2)^{2j}$, up to the strictly positive scale in (974.6)
and the corner factor. The last coefficient in (974.10) makes
this limit strictly positive. Sylvester's criterion and
convex interpolation give $F\succ0$ for every source in both open
regions (974.2).

The omitted cases $y=1$ and $y=x$ are exactly Theorems 961.1 and
971.1, which are strict when $x>1$. If $x=1$, every pure $P$ commutes
with $Q$, and Proposition 960.2 gives the non-strict certificate.
Environmental label reversal completes all positive weight pairs.
$\square$

**Theorem 974.2 (Full trace coefficient four with both actual marginals).**
For every faithful retained qubit $Q$, every retained source density
$P$, every finite-dimensional faithful environmental state $\tau$,
and every Hermitian direction $V$ satisfying

$$
\operatorname{Tr}_E V=0,\qquad \operatorname{Tr}_H V=0,
\tag{974.11}
$$

the actual Petz tangent and actual directional loss satisfy

$$
\|L\|_1^2\le4\mathcal E.
\tag{974.12}
$$

The constant four over all reference spectra is sharp by the tracial
qubit environment in (954.7). For each fixed nontracial $Q$ there is $c_Q<4$, independent of
$P,\tau$, the environmental dimension and $V$, for which the
right side can be replaced by $c_Q\mathcal E$.

*Proof.* For pure $P$, Theorem 974.1 supplies every pair in Theorem
960.1, including the equal-weight auxiliary pairs used for singletons.
For completeness, in an eigenbasis of $\tau$, (974.11) says
$\operatorname{Tr}V_{rl}=0$ for every environmental block and
$\sum_r V_{rr}=0$. Each unordered pair has $W=V_{rl}$ and its
adjoint. Its energy scales by $1/(\tau_r+\tau_l)$ from the normalized
pair, while its readout is unchanged. For a Hermitian trace-dual
contraction $T$, the squared energy-dual norm of its pair reading
is bounded by four times

$$
\theta(\tau_r+\tau_l)|T_{rl,11}|^2
 +(\theta\tau_r+\lambda\tau_l)|T_{rl,12}|^2
 +(\theta\tau_l+\lambda\tau_r)|T_{rl,21}|^2.
$$

The equal-weight auxiliary pair gives the corresponding singleton
bound, exactly as in Theorem 960.1. Summing these terms and adding
the nonnegative unused $22$ budget terms bounds the squared dual
norm by
$4\operatorname{Tr}((\sigma\otimes\tau)T^2)\le4$, with
$\sigma=\theta P+\lambda(I-P)$. Cauchy--Schwarz over the physical
energy decomposition, followed by trace duality, proves (974.12).
For mixed $P$, the tangent and energy are linear in $P$, so triangle
inequality and weighted Cauchy--Schwarz extend the same coefficient,
as in Theorem 956.1.

For the strict assertion, fix nontracial $Q$. Proposition 962.1
extends $K(f,1-f)$ continuously by zero at $f=0,1$, uniformly over
pure sources. At those endpoints $D$ has smallest entry $\lambda>0$.
Theorem 974.1 is strict at every interior pair and pure source.
Compactness therefore gives

$$
\delta_Q:=\min_{f\in[0,1],\ P\ \mathrm{pure}}
\lambda_{\min}(D_{f,1-f}-K(f,1-f))>0,
$$

using the just-described extension at the endpoints. Because
$D_{f,g}\preceq\theta I$, this implies
$K\preceq(1-\delta_Q/\theta)D$ uniformly. The same pair-and-singleton
argument and mixed-source convexity give
$c_Q=4(1-\delta_Q/\theta)<4$.
$\square$

**Corollary 974.3 (Uniform finite-relative-perturbation transfer).**
In the finite model of §967 with both actual marginals prescribed,
let $0<\eta\le1/2$ and $(1-\eta)D\preceq B\preceq(1+\eta)D$.
With the absolute constant $C$ of Theorem 967.1,

$$
\|R-A\|_1^2
\le\left(2\sqrt{1+\eta}+C\eta\right)^2\Delta
=(4+O(\eta))\Delta.
\tag{974.13}
$$

The error constant is independent of both spectra and the
environmental dimension, including simultaneous spectral collapse.
For fixed nontracial $Q$, replace $2$ by $\sqrt{c_Q}$.

*Proof.* Theorem 974.2 bounds the tangent by $2\sqrt{\mathcal E_D(H)}$.
Use $\mathcal E_D(H)\le(1+\eta)\Delta$ from (952.5) and add the
trace remainder $C\eta\sqrt\Delta$ of Theorem 967.1. Then square.
$\square$

*Physical realization and the two marginal conditions.* The scalar
calculation above is on an actual direction, rather than an abstract
Gram relaxation. On two environmental labels take any traceless
complex $W$ and

$$
V=W\otimes|1\rangle\langle2|+W^*\otimes|2\rangle\langle1|.
$$

Then $V=V^*$ and explicitly

$$
\operatorname{Tr}_E V=0,\qquad
\operatorname{Tr}_H V=(\operatorname{Tr}W)|1\rangle\langle2|
 +\overline{\operatorname{Tr}W}|2\rangle\langle1|=0.
$$

For normalized faithful $Q,\tau$, let $D=Q\otimes\tau$ and
$B_\varepsilon=D+\varepsilon V$. For real $\varepsilon$ with
$|\varepsilon|\|D^{-1/2}VD^{-1/2}\|_{\mathrm{op}}<1$, this is
faithful and has exactly
$\operatorname{Tr}_E B_\varepsilon=Q$ and
$\operatorname{Tr}_H B_\varepsilon=\tau$. Its relative perturbation
parameter is
$\eta=|\varepsilon|\|D^{-1/2}VD^{-1/2}\|_{\mathrm{op}}$.
Thus both marginal constraints and the finite physical path hold
without approximating the central source angle.

The two-ratio calculation retains the scope of the product-source
model of §§956 and 967. It generalizes the matched spectrum from
§971 and gives the finite estimate within the stated relative
order band.

*Complete exact replay.* The following standalone code produced the
counts and all assertions above. Its only dependencies are SymPy
and python-flint. The executed versions were SymPy 1.14.0 and
python-flint 0.6.0.

```python
"""Exact two-ordering replay for XIV §974. Python 3, SymPy, python-flint.

No floating-point arithmetic is used. Run from any working directory:
    python3 certificate-replay.py --output /absolute/path/certificate.json
"""
import argparse
import json
import time
from itertools import product
from pathlib import Path
import sympy as S
import flint

x,y,w,X,Y=S.symbols('x y w X Y')
t,r,L,N=S.symbols('t r L N')
q=[S.Integer(1),x*x]
basis=[S.diag(1,-1),S.Matrix([[0,1],[0,0]]),S.Matrix([[0,0],[1,0]])]
a=S.Matrix([1,w]);b=S.Matrix([-w,1]);projector=a*a.T

def logpole(p):
    return {S.Integer(1):S.Integer(0),x*x:2*X,y*y:2*Y,x*x*y*y:2*(X+Y)}[S.sympify(p)]

def integral(a,b,c):
    if a==b==c:
        return 1/(2*a*a)
    if a==b:
        return ((c-a)/a-logpole(c)+logpole(a))/(c-a)**2
    if a==c:
        return integral(a,a,b)
    if b==c:
        return integral(b,b,a)
    return -sum(logpole(p)/((p-q)*(p-z))
                for p,q,z in [(a,b,c),(b,a,c),(c,a,b)])

# Numerators: physical raw source energy/readout are E/(1+w²), R/(1+w²).
E=S.zeros(3)
E[0,0]=2*Y/(y*y-1)*(1+w*w/x**4)
E[1,1]=y*y*w*w*integral(1,x*x*y*y,x*x*y*y)+integral(x*x*y*y,1,1)
E[2,2]=y*y*integral(x*x,y*y,y*y)+w*w*integral(y*y,x*x,x*x)
E[0,1]=E[1,0]=w*(y*y*integral(1,y*y,x*x*y*y)-integral(x*x*y*y,1,x*x))
E[0,2]=E[2,0]=w*(-y*y*integral(x*x,y*y,x*x*y*y)+integral(y*y,1,x*x))
E=E.applyfunc(S.factor)
R=S.Matrix([
 [(x*x-w*w)/x**2,w*(y+x)/(x*(y*x+1)),w*(y*x+1)/(x*(y+x))],
 [-w*(x*x+1)/(x**2*(y+1)),1/(y*x+1),-w*w/(x*(y+x))],
 [-y*w*(x*x+1)/(x**2*(y+1)),-y*w*w/(x*(y*x+1)),y/(y+x)]
])
D=S.diag(x*x*(1+y*y)/(1+x*x),(x*x+y*y)/(1+x*x),(x*x*y*y+1)/(1+x*x))
F=(1+w*w)*E-R.T*D.inv()*R

# Independent entrywise derivation from BOTH physical integrals in (962.1).
physical_energy=S.zeros(3)
for output_weight,input_weight,blocks in [(S.Integer(1),y*y,basis),(y*y,S.Integer(1),[W.T for W in basis])]:
    for j,k,i,h,z in product(range(3),range(3),range(2),range(2),range(2)):
        physical_energy[j,k]+=(input_weight*blocks[j][i,h]*blocks[k][i,z]*a[h]*a[z]
            *integral(output_weight*q[i],input_weight*q[h],input_weight*q[z]))
assert (physical_energy-E).applyfunc(S.cancel)==S.zeros(3)

# Independent entrywise Sylvester readout in (956.1), including output basis.
physical_readout=S.zeros(3)
for j,W in enumerate(basis):
    sylvester=S.Matrix(2,2,lambda i,k:W[i,k]/(x**i+y*x**k))
    returned=y*sylvester*S.diag(1,1/x)*projector+projector*S.diag(1,1/x)*sylvester
    physical_readout[:,j]=S.Matrix([(a.T*returned*a)[0],(a.T*returned*b)[0],(b.T*returned*a)[0]])/(1+w*w)
assert (physical_readout-R).applyfunc(S.cancel)==S.zeros(3)
assert F.diff(X,2)==S.zeros(3) and F.diff(Y,2)==S.zeros(3) and F.diff(X,Y)==S.zeros(3)
print('PASS: independent physical energy, readout and logarithm affinity.',flush=True)

# FLINT is used only for exact integer polynomial arithmetic after clearing
# denominators; SymPy derives every rational matrix before that step.
try:
    context=flint.fmpz_mpoly_ctx.get(['u','v','w'],ordering='lex')
    fu,fv,fw=context.gens()
    def const(n):return context.constant(n)
except AttributeError:
    fu,fv,fw=flint.fmpz_mpoly.gens(3)
    def const(n):return flint.fmpz_mpoly(n,3)

def shifted_polynomial(expr):
    numerator,denominator=S.fraction(S.cancel(expr))
    assert denominator==1
    pol=S.Poly(numerator,t,r,w,domain=S.ZZ)
    powers=[[const(1)] for _ in range(3)]
    for j,(gen,degree) in enumerate(zip([fu+1,fv+1,fw],pol.degree_list())):
        for k in range(int(degree)):
            powers[j].append(powers[j][-1]*gen)
    result=const(0)
    for (a,b,c),coef in pol.terms():
        result+=powers[0][a]*powers[1][b]*powers[2][c]*int(coef)
    return result

common=(r+1)**3*(r*r+1)*(t+1)**2*(r*t-1)*(r*t+1)*(r*t*t-1)**2*(r*t*t+1)**2*(r*r*t**4+1)
scales={
 'A':r*t**6*(r*t+1)*(r*r*t*t+1)*common,
 'B':r**6*t**6*(t*t+1)*common,
}
charts={
 'A':F.subs({x:t,y:t*r,X:L,Y:L+N},simultaneous=True),
 'B':F.subs({x:t*r,y:t,X:L+N,Y:L},simultaneous=True),
}
endpoints_t=[2*(t-1)/(t+1),(t*t-1)/(2*t)]
endpoints_r=[2*(r-1)/(r+1),(r*r-1)/(2*r)]
records=[]
for chart in ['A','B']:
    for i,j in product(range(2),repeat=2):
        started=time.monotonic()
        matrix=charts[chart].subs({L:endpoints_t[i],N:endpoints_r[j]})
        matrix=matrix.applyfunc(lambda e:S.cancel(scales[chart]*e))
        aa,bb,cc,dd,ee,hh=[shifted_polynomial(matrix[h,k]) for h,k in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]]
        minors=[aa,aa*dd-bb*bb,aa*dd*hh+bb*cc*ee*2-aa*ee*ee-dd*cc*cc-hh*bb*bb]
        rows=[]
        for order,polynomial in enumerate(minors,1):
            coefficients={tuple(int(e) for e in polynomial.exponent_tuple(k)):int(polynomial.coefficient(k)) for k in range(len(polynomial))}
            assert all(c>0 for c in coefficients.values())
            assert all(m[2]%2==0 and m[2]<=4*order for m in coefficients)
            exponent=3*order+1
            expected=2**((12 if chart=='A' else 11)*order+2)
            assert coefficients[(exponent,0,0)]==expected
            assert coefficients[(exponent,0,4*order)]==expected
            rows.append({'order':order,'terms':len(coefficients),'minimum_coefficient':min(coefficients.values()),'w0_witness':[exponent,0,0,expected],'winfinity_witness':[exponent,0,4*order,expected]})
        record={'chart':chart,'endpoints':['lower' if i==0 else 'upper','lower' if j==0 else 'upper'],'minors':rows}
        records.append(record)
        print('PASS:',chart,i,j,'counts',[row['terms'] for row in rows], 'seconds',round(time.monotonic()-started,3),flush=True)

parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path)
args=parser.parse_args()
result={'arithmetic':'exact integers and rational functions','physical_derivation':'passed','logarithm_affinity':'passed','corners':records,'all_24_leading_minors':'passed','all_source_angles_including_endpoints':'passed','scale_A':str(S.factor(scales['A'])),'scale_B':str(S.factor(scales['B']))}
if args.output:
    args.output.write_text(json.dumps(result,indent=2)+'\n')
print('PASS: all 8 coupled-log corners and all 24 strict leading minors.',flush=True)
```

## 追加锚（本行以下为增补区）

## 975. Finite ordinary Petz recovery from both actual marginals and a spectral ceiling

This section extends the exact finite rows (952.7)–(952.8), at Theory
revision `af95dc92348afb8c70e6ce55fbb279529a04cea3`.
Use natural logarithms, ordinary traces, and the full trace norm.

**Theorem 975.1 (A finite spectral sector and a strict tracial bound).**
Let $H=\mathbb C^2$, let $Q>0,\tau>0$ be densities on $H,E$, with
$E$ finite dimensional, and let $P$ be any density on $H$.
Let $B\succeq0$ be a joint density with both actual marginals
$\operatorname{Tr}_E B=Q$ and $\operatorname{Tr}_H B=\tau$. Put

$$
\begin{gathered}
A=P\otimes\tau,\quad D=Q\otimes\tau,\quad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\quad
\mathfrak a^2=\|(\sqrt B-\sqrt D)D^{-1/2}\sqrt A\|_2^2,\quad
\mathfrak e=\|A-R\|_1.
\end{gathered}
\tag{975.1}
$$

Write $q_1\le q_2$ for the eigenvalues of $Q$,
$\kappa=\lambda_{\max}(\tau)/\lambda_{\min}(\tau)$, and define

$$
\begin{gathered}
\gamma=\frac{\sqrt{q_1q_2}\log(q_2/q_1)}{q_2-q_1},\quad
\delta=1-\gamma,\quad r_0=\sqrt{q_1/(2\kappa)},\quad t_0=\sqrt{q_2/(2\kappa)},\\
I(s)=\int_0^\infty\frac{s^2\,dw}{(w+s)^2(1+w)}
=\frac{s}{1-s}+\frac{s^2\log s}{(1-s)^2},\quad I(1)=\tfrac12,\\
F(s)=\frac{\log s}{s-1},\quad F(1)=1,\qquad
J(r,t)=\frac{rt(F(r)-F(t))}{t-r},\quad J(r,r)=I(r).
\end{gathered}
\tag{975.2}
$$

Use $\gamma=1$ at $q_1=q_2$. If

$$
2J(r_0,t_0)+2\sqrt{I(r_0)I(t_0)}\ge\delta,
\tag{975.3}
$$

then $\mathfrak a^2\le\Delta$ and $\mathfrak e^2\le4\Delta$.
A clear explicit range satisfying (975.3) is

$$
\operatorname{spec}(Q)\subset[1/4,3/4],\qquad \kappa\le1300.
\tag{975.4}
$$

For the same retained interval, a tracial environment gives the stronger
finite bounds, uniformly in $d=\dim E$,

$$
\tau=I_E/d\quad\Longrightarrow\quad
\mathfrak a^2\le\tfrac34\Delta,\qquad \mathfrak e^2\le3\Delta.
\tag{975.5}
$$

There is no relative-radius assumption on $B-D$, no floor on positive
joint eigenvalues, and no purity, reality or commutation restriction on $P$.
The constants are upper bounds; no optimality is asserted.

*Proof.* First suppose $B>0$. Set $X=B-D$ and $G_Y(s)=(s+Y)^{-1}$.
Product logarithms and the integrated retained-marginal cancellation give

$$
\Delta=\operatorname{Tr}A(\log D-\log B)
=\int_0^\infty\operatorname{Tr}A G_D(s)XG_B(s)XG_D(s)\,ds.
\tag{975.6}
$$

Indeed, in the linear resolvent term, substituting $s=\tau_l u$ on
environmental label $l$ cancels the source factor, Jacobian and two inverse
scales; the remaining trace contains $\sum_lX_{ll}=\operatorname{Tr}_E X=0$.
This cancellation is after integration, not necessarily pointwise.

Resolve $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$.
For each $\alpha,l$ set $a=\sqrt{q_1\tau_l}$, $b=\sqrt{q_2\tau_l}$ and
$z_i=X((\Pi_i\psi_\alpha)\otimes e_l)$. For each unit $B$ eigenvector
$v_y$ of eigenvalue $y^2>0$, put

$$
u=\frac{\langle v_y,z_1\rangle}{a(y+a)},\quad
v=\frac{\langle v_y,z_2\rangle}{b(y+b)},\quad r=a/y,\quad t=b/y.
$$

The exact reading and energy in this row are

$$
\begin{aligned}
L&=|u+v|^2,\\
E&=|u|^2+|v|^2+2\gamma\operatorname{Re}(\bar u v)
+2\|u h_r+v h_t\|_{\mathcal H}^2,\\
h_s(w)&=s/(w+s),\qquad \mathcal H=L^2((0,\infty),dw/(1+w)).
\end{aligned}
\tag{975.7}
$$

Both rows carry exactly one common weight $p_\alpha\tau_l$; their sums
are $\mathfrak a^2$ and the actual $\Delta$. To check every factor, use
$\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=X$ for the reading.
For the energy put $p=r^2,q=t^2$ in the scalar identity behind (952.8):

$$
(1+\sqrt p)(1+\sqrt q)\int_0^\infty\frac{dw}{(1+w)(w+p)(w+q)}
=\int_0^\infty\frac{dw}{(w+p)(w+q)}
+2\int_0^\infty\frac{dw}{(1+w)(w+\sqrt p)(w+\sqrt q)}.
$$

Multiply by $\sqrt{pq}$. The first Gram has diagonal one and off-diagonal
$\gamma$; the second is precisely the debt in (975.7). Partial fractions
prove the identity and (975.2), continuously through repeated poles.
Thus these are finite $B$ rows, retaining every source coherence.

Pinching into the two retained diagonal blocks gives
$B\preceq2\operatorname{pin}(B)\preceq2(I_H\otimes\tau)$: each positive
diagonal block is bounded by their sum $\tau$. Hence
$y^2\le2\lambda_{\max}(\tau)$ and $(r,t)=c(r_0,t_0)$ for some $c\ge1$.
The debt increases as a Hermitian form under simultaneous scaling:
substitute $w=c z$ to obtain the increasing measure $c\,dz/(1+cz)$.

At any two poles the matrix of $E-L$ is

$$
\begin{pmatrix}2I(r)&2J(r,t)-\delta\\2J(r,t)-\delta&2I(t)\end{pmatrix}.
\tag{975.8}
$$

Its necessary-and-sufficient PSD condition is
$2J+2\sqrt{I(r)I(t)}\ge\delta$:
Cauchy–Schwarz already gives $2J\le2\sqrt{I(r)I(t)}$, so the other
side of the absolute-value determinant test is automatic.
Apply this at $(r_0,t_0)$ and use scaling to prove (975.3).

Here is an explicit verification of (975.4). For fixed $r_0^2+t_0^2=C$,
write $p=r_0t_0$. The integrand of $J$ apart from $1/(1+w)$ is
$p/(w^2+w\sqrt{C+2p}+p)$, increasing in $p$. Thus its smallest value
on the retained interval is at $(q_1,q_2)=(1/4,3/4)$; increasing $\kappa$
only decreases it. At $\kappa=1300$ these poles exceed $1/102,1/59$.
The elementary bounds
$\sqrt3>34641/20000$, $\log3>109861/100000$,
$\log102>462497/100000$, $\log59<203877/50000$ give

$$
\delta<\frac{243}{5000}
<\frac4{43}\left(\frac{102}{101}\frac{462497}{100000}
-\frac{59}{58}\frac{203877}{50000}\right)
<4J(r_0,t_0)\le2J(r_0,t_0)+2\sqrt{I(r_0)I(t_0)}.
$$

These logarithm bounds follow by the positive series for
$\log z=2\sum_{n\ge0}((z-1)/(z+1))^{2n+1}/(2n+1)$, with its geometric
tail bound, after powers-of-two reduction for $59,102$.

For (975.5), scaling reduces to $r_0=\sqrt{q_1/2},t_0=\sqrt{q_2/2}<1$.
Put $x=\log(t_0/r_0)\le\log3/2<11/20$; then $\gamma=x/\sinh x$ and
$x^2/(6+x^2)\le\delta\le x^2/6$. The lower bound uses the cubic term
of $\sinh$; the upper uses $(2n+1)!\ge6^n$ and $x^2<6$.
Write $h_\pm=(h_{r_0}\pm h_{t_0})/2$, $S=u+v$, $T=u-v$. Then

$$
E=(1-\delta/2)|S|^2+(\delta/2)|T|^2+2\|S h_++T h_-\|^2.
$$

The harmonic mean $m=2r_0t_0/(r_0+t_0)$ is minimized at the interval
endpoint and exceeds $4/9$; pointwise $h_+\ge h_m$. Consequently
$\|h_+\|^2\ge I(4/9)>7/25$, using $\log(9/4)<13/16$.
For $0<s\le1$, substitution $w=sz$ shows
$\|\partial_{\log s}h_s\|^2\le\int_0^\infty z^2(1+z)^{-5}dz=1/12$.
Integrating this derivative gives
$\|h_-\|^2\le x^2/48\le(2521/19200)\delta$.
Young's inequality with $\varepsilon=7/20$ now gives

$$
\begin{aligned}
E&\ge\left(1-\frac{121}{4800}+\frac{13}{10}\frac7{25}\right)|S|^2
+\left(\frac12-\frac{26}{7}\frac{2521}{19200}\right)\delta|T|^2\\
&=\frac{32131}{24000}|S|^2+\frac{827}{67200}\delta|T|^2
\ge\frac43|S|^2.
\end{aligned}
$$

The two exponential bounds used here follow already from the Taylor
partial sums of degrees five at $11/10$ and four at $13/16$.
Sum the physical rows, including every component of mixed $P$.

Finally $M_0=\sqrt A$ and $M_1=\sqrt B D^{-1/2}\sqrt A$ satisfy
$M_0M_0^*=A$, $M_1M_1^*=R$, and
$\|M_0\|_2=\|M_1\|_2=1$ because $\operatorname{Tr}_E B=Q$.
Schatten Hölder gives $\mathfrak e\le2\|M_1-M_0\|_2=2\mathfrak a$.
For singular finite-loss $B$, use $B_\epsilon=(1-\epsilon)B+\epsilon D$.
Both actual marginals stay fixed, and lower semicontinuity together with
$D(A\Vert B_\epsilon)\le D(A\Vert B)-\log(1-\epsilon)$ gives convergence
of the actual losses. The latter bound follows by logarithmic monotonicity
with $uI$ regularization. Square-root continuity passes the returns and
amplitudes to the limit, including zero loss. $\square$

**Example 975.2 (A faithful physical point with a negative spectral weight).**
Take $\tau=I_3/3$, $Q=\operatorname{diag}(1/4,3/4)$,
$P=\left(\begin{smallmatrix}1/100&1/20\\1/20&99/100\end{smallmatrix}\right)$,
and $B=\bigoplus_{z=1/5,1/10,-3/10}C_z/3$ in environmental order, where
$C_z=\left(\begin{smallmatrix}1/4&z\\z&3/4\end{smallmatrix}\right)$.
Each block is positive, the coherences sum to zero, and both actual
marginals are $Q,\tau$. Also $\det P=37/5000>0$ and $[P,Q]\ne0$.
For the simple eigenvalue $\lambda=(10-\sqrt{41})/60$ of the first flag,
its projection has entries $(\Pi_\lambda)_{00}=(\sqrt{41}+5)/(2\sqrt{41})$
and $(\Pi_\lambda)_{10}=-2/\sqrt{41}$. At $D$ eigenvalue $a=1/12$,
the full spectral weight of I §38 is exactly
$\operatorname{Re}\operatorname{Tr}(A\Pi_\lambda E_a)
=(\sqrt{41}-15)/(600\sqrt{41})<0$.
Thus neither that nonnegative-weight criterion nor base §37's diagonal
fixed-environment spectral compression applies. The actual loss is finite
and strictly positive by (975.6), since $A>0$ and $X\ne0$.

**Corollary 975.3 (Collective trace bound).** In the respective sectors
of (975.4) and (975.5), set $K=1$ and $K=3/4$. For every $N\ge1$,
$$
\|A^{\otimes N}-R^{\otimes N}\|_1\le
2\sqrt{1-\max(0,1-K\Delta/2)^{2N}}.
$$
Proof. Vectorizations of $M_0,M_1$ purify $A,R$ and the real part of
their overlap is $1-\mathfrak a^2/2$. Tensor these purifications
and use the pure-state trace formula and partial-trace contraction.
$\square$

## 追加锚（本行以下为增补区）
