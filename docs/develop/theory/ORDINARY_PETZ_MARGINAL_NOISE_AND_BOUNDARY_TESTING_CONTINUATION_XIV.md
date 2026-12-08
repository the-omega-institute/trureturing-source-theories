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
