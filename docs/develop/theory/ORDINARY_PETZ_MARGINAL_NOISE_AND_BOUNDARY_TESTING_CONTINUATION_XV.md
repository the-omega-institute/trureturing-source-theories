# Ordinary Petz Marginal Noise and Boundary Testing — Continuation XV

> Machine contract: `generic-v1`; locators derive from these manuscript bytes.
> Preserve published bytes and numbering. Subsequent additions begin with a
> new heading after the terminal append anchor.

## Physical chart, conventions and attribution

This volume continues [XIV §§952–975](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIV.md).
The analytic worker read Theory revision
`03a180946e56065fd99164c6b631ee71c1e634be`; its XIV source snapshot has
SHA-256 `57e5c52134fd6a06cdc516d47977809543c88dc041272279bcd727e97d5620e8`.
XIV has 4,992 lines and is preserved byte for byte. The present §§976–977
are a new continuation, rather than an alteration of §975.

Use natural logarithms, ordinary traces and the full trace norm
$\|C\|_1=\operatorname{Tr}|C|$. Every entropy loss below is the actual
finite loss of a physical joint density. The retained space has dimension
two; the environment is any finite-dimensional space. Its dimension and
spectrum may vary. A retained density $P$ may be mixed, singular, complex
Hermitian and noncommuting with $Q$.

The environmental-column theorem, its general retained-spectrum version,
the physical example and the exact interval certificate are due to the
analytic Codex worker in attempt `6b18124f7bc9a46d2a278aba/attempt-1`.
Its complete proof `bound-proof.txt` has SHA-256
`e1817e5b69569c29127fbd943bc4b39ca8d0923c787bfefa94a167b220bc9d80`;
the original certificate replay `certify_bad_sector.py` has SHA-256
`03177d09c804d172453fa2fc829bc47161c3fa17c497c75bdc8b955fc8df7943`.
The Theory owner supplied the all-faithful-qubit medium-loss extension
and the tensor consequence in Corollaries 976.3–976.4. The manuscript
editor transcribes and checks these arguments and reformats the worker's
certificate into the self-contained executable appendix in §977.
This is a serial handoff, not a claim of independent multi-seat approval.
The applicable writing and intake skills are `theory-volume-template`
and `codex-theory-ingest`. The results are ordinary mathematical proofs
with exact finite arithmetic; no Lean verification or frozen declaration
is asserted.

## 976. Finite physical environmental-column control and purification transfer

**Theorem 976.1 (Finite physical tail budget, T1–T4).** Let
$H=\mathbb C^2$, let $Q>0$ and $\tau>0$ be density matrices on $H$ and
a finite-dimensional environment $E$, and let $P\succeq0$ be any density
matrix on $H$. Let $B\succeq0$ be a joint density with both actual marginals

$$
\operatorname{Tr}_E B=Q,\qquad \operatorname{Tr}_H B=\tau.
\tag{976.1}
$$

Define

$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\\
\mathfrak a^2=\|M_1-M_0\|_2^2
=\|(\sqrt B-\sqrt D)D^{-1/2}\sqrt A\|_2^2,\qquad
\mathfrak e=\|A-R\|_1.
\end{gathered}
\tag{976.2}
$$

Here $D(\rho\Vert\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)$
with the usual support convention. In particular $\Delta\ge0$ by
relative-entropy data processing under $\operatorname{Tr}_E$.
Write $0<q_1\le q_2$ for the eigenvalues of $Q$ and put

$$
\gamma_Q=\frac{\sqrt{q_1q_2}\log(q_2/q_1)}{q_2-q_1},\qquad
\gamma_Q=1\ \text{if }q_1=q_2,\qquad K=\frac2{1+\gamma_Q}.
\tag{976.3}
$$

Assume for T1–T4 that $\operatorname{spec}(Q)\subset[1/4,3/4]$.
With the strict spectral cutoff

$$
\begin{gathered}
b=\mathbf1_{\{\tau<\lambda_{\max}(\tau)/1300\}},\qquad
m=\operatorname{Tr}(\tau b),\\
r=\operatorname{Tr}\bigl[B(Q^{-1/2}PQ^{-1/2}\otimes b)\bigr],\qquad
0\le r\le\min(1,m/q_1),\\
c_g=(\sqrt{1-m}+\sqrt{1-r})^2,\qquad
c_b=(\sqrt m+\sqrt r)^2,
\end{gathered}
\tag{976.4}
$$

one has all four finite estimates

$$
\begin{aligned}
\mathfrak e^2&\le(4+m/4)\Delta, &&\text{(T1)}\\
\mathfrak a^2&\le\Delta+\frac7{32}m, &&\text{(T2)}\\
m\le\frac87\Delta^2\quad&\Longrightarrow\quad
\mathfrak e^2\le4\Delta, &&\text{(T3)}\\
\mathfrak e^2&\le(c_g+Kc_b)\Delta. &&\text{(T4)}
\end{aligned}
\tag{976.5}
$$

Independently of the tail condition, $\Delta\ge1$ implies
$\mathfrak e^2\le4\Delta$. There is no upper bound on the environmental
condition number, relative-radius restriction on $B-D$, or lower floor
on positive eigenvalues of $B$. The conclusions include finite-loss
singular $B$ and arbitrary complex $P$; no conditional normalization of
the good or bad part is assumed.

*Proof.* Begin with $B>0$. Set $X=B-D$ and $G_Y(s)=(s+Y)^{-1}$.
Product logarithms give $\Delta=\operatorname{Tr}A(\log D-\log B)$.
The exact resolvent identity gives

$$
\Delta=\int_0^\infty
\operatorname{Tr}A G_D(s)XG_B(s)XG_D(s)\,ds.
\tag{976.6}
$$

To justify the missing linear term, diagonalize $\tau$. On its label $l$
substitute $s=\tau_l u$ in
$\int\operatorname{Tr}A G_D(s)XG_D(s)\,ds$.
The source factor, Jacobian and two inverse scales cancel, leaving

$$
\int_0^\infty\operatorname{Tr}P(u+Q)^{-1}
\Bigl(\sum_lX_{ll}\Bigr)(u+Q)^{-1}\,du=0,
$$

because $\sum_lX_{ll}=\operatorname{Tr}_E X=0$.
This cancellation is integrated; it is not imposed pointwise in $s$ or
separately on the good and bad columns.

Resolve $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle
\langle\psi_\alpha|$ and choose product eigenbases of $Q,\tau$.
For each input $(\alpha,l)$ and each unit $B$ eigenvector $v_y$ of
eigenvalue $y^2>0$, let

$$
\begin{gathered}
a=\sqrt{q_1\tau_l},\quad d=\sqrt{q_2\tau_l},\quad
z_i=X((\Pi_i\psi_\alpha)\otimes e_l),\\
u=\frac{\langle v_y,z_1\rangle}{a(y+a)},\qquad
v=\frac{\langle v_y,z_2\rangle}{d(y+d)},\qquad
\rho=a/y,\quad\sigma=d/y,\\
h_t(w)=\frac{t}{w+t},\qquad
\mathcal H=L^2((0,\infty),dw/(1+w)).
\end{gathered}
$$

The exact finite reading and energy from XIV (952.7)–(952.8) are

$$
\begin{aligned}
L&=|u+v|^2,\\
\mathcal E&=|u|^2+|v|^2+2\gamma_Q\operatorname{Re}(\bar u v)
       +2\|u h_\rho+v h_\sigma\|_{\mathcal H}^2.
\end{aligned}
\tag{976.7}
$$

Each row has the same single weight $p_\alpha\tau_l$ in the reading
and energy. Their sums are precisely $\mathfrak a^2$ and $\Delta$.
For completeness, the reading follows from the mixed Sylvester identity
$\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=X$.
For the energy, scaling the scalar integral in (976.6) by $s=y^2w$
and using $p=\rho^2,q=\sigma^2$ reduces it to

$$
\begin{aligned}
&(1+\sqrt p)(1+\sqrt q)
\int_0^\infty\frac{dw}{(1+w)(w+p)(w+q)}\\
&\qquad=\int_0^\infty\frac{dw}{(w+p)(w+q)}
+2\int_0^\infty\frac{dw}{(1+w)(w+\sqrt p)(w+\sqrt q)}.
\end{aligned}
$$

Partial fractions prove this identity, with continuous values at
coincident poles. Multiplication by $\sqrt{pq}$ yields (976.7).
Thus no tangent energy or fixed output basis is being substituted.
When $q_1=q_2$, combine the identical input poles. In all cases the
nonnegative last Gram in (976.7) gives the bare bound

$$
\mathcal E\ge\frac{1+\gamma_Q}{2}|u+v|^2=L/K.
\tag{976.8}
$$

The other actual marginal supplies the output ceiling

$$
B\preceq2\operatorname{pin}_H(B)\preceq2(I_H\otimes\tau),
\qquad y^2\le2\lambda_{\max}(\tau).
\tag{976.9}
$$

Indeed the two positive retained diagonal blocks sum to $\tau$, so
each is bounded by $\tau$; the first inequality is two-block pinching.
If the input label is good, $\tau_l\ge\lambda_{\max}(\tau)/1300$,
then

$$
(\rho,\sigma)=c(\sqrt{q_1/2600},\sqrt{q_2/2600}),\qquad c\ge1.
$$

The debt Gram increases as a Hermitian form under simultaneous pole
scaling: substitute $w=cz$ to get the increasing measure
$c\,dz/(1+cz)$. XIV Theorem 975.1's explicit rational verification at
these two poles therefore gives $L\le\mathcal E$ for every good row.
Its output label still ranges over every eigenvector of the full $B$;
we have not restricted $B$ to a good conditional model.

Here is the numerical-free content of that retained-interval verification.
For $I(t)=\|h_t\|_{\mathcal H}^2$ and
$J(s,t)=\langle h_s,h_t\rangle_{\mathcal H}$, the matrix of
$\mathcal E-L$ has diagonal $2I(\rho),2I(\sigma)$ and off-diagonal
$2J(\rho,\sigma)-(1-\gamma_Q)$. Its PSD test reduces to
$2J+2\sqrt{I(\rho)I(\sigma)}\ge1-\gamma_Q$.
Write $\rho_* =\sqrt{q_1/2600}$ and $\sigma_* =\sqrt{q_2/2600}$.
At these reference poles, $J$ is minimized on the retained interval at
$(q_1,q_2)=(1/4,3/4)$, and these poles exceed $1/102,1/59$.
The rational bounds in §975 give

$$
\begin{aligned}
1-\gamma_Q&<\frac{243}{5000}\\
&<\frac4{43}\left(
\frac{102}{101}\frac{462497}{100000}
-\frac{59}{58}\frac{203877}{50000}\right)\\
&<4J(\rho_*,\sigma_*)
\le2J(\rho_*,\sigma_*)+2\sqrt{I(\rho_*)I(\sigma_*)}.
\end{aligned}
\tag{976.10}
$$

This establishes the required PSD condition at the reference poles
before scaling.
The required logarithm bounds are
$\log3>109861/100000$, $\log102>462497/100000$ and
$\log59<203877/50000$, together with $\sqrt3>34641/20000$.
They follow by powers-of-two reduction and the positive atanh series
with its geometric tail, the same exact logarithm principle used in §977.
This also records the strict estimate $\delta:=1-\gamma_Q<243/5000$.

Let $E_g,E_b$ be the positive exact energy sums over good and bad input
labels, and let $\mathfrak a_g^2,\mathfrak a_b^2$ be their reading sums.
Then

$$
E_g+E_b=\Delta,\quad
\mathfrak a_g^2+\mathfrak a_b^2=\mathfrak a^2,\quad
\mathfrak a_g^2\le E_g,\quad\mathfrak a_b^2\le K E_b.
\tag{976.11}
$$

Set $\Pi_b=I_H\otimes b$ and $\Pi_g=I-\Pi_b$. They are right column
projections and commute with $\sqrt A$. Expanding
$\sqrt A=\sqrt P\otimes\sqrt\tau$ identifies the reading sums with
$\|(M_1-M_0)\Pi_j\|_2^2$ for arbitrary mixed $P$.
Also $M_0M_0^*=A$, $M_1M_1^*=R$, and
$\|M_0\|_2=\|M_1\|_2=1$. The last equality follows from
$\operatorname{Tr}_E B=Q$. The actual column masses are

$$
\begin{array}{ll}
\|M_0\Pi_b\|_2^2=m,&\|M_1\Pi_b\|_2^2=r,\\
\|M_0\Pi_g\|_2^2=1-m,&\|M_1\Pi_g\|_2^2=1-r.
\end{array}
\tag{976.12}
$$

Since $0\preceq P\preceq I$, one has
$Q^{-1/2}PQ^{-1/2}\preceq I/q_1$. Hence

$$
r\le\frac1{q_1}\operatorname{Tr}[B(I_H\otimes b)]
=m/q_1,
\tag{976.13}
$$

using $\operatorname{Tr}_H B=\tau$. This is the small physical budget
from the second actual marginal; a separately normalized bad channel
would lose it.

For rectangular matrices $U,V$, Schatten Hölder gives

$$
\|UU^*-VV^*\|_1\le(\|U\|_2+\|V\|_2)\|U-V\|_2.
\tag{976.14}
$$

For example, expand
$UU^*-VV^*=(U-V)U^*+V(U-V)^*$ and apply Hölder to both terms.
Apply this to $M_0\Pi_j,M_1\Pi_j$. Orthogonal right column projections
give $A=A_g+A_b$, $R=R_g+R_b$ with
$A_j=M_0\Pi_jM_0^*$, $R_j=M_1\Pi_jM_1^*$; there are no omitted cross
terms. Thus Cauchy–Schwarz in the two positive energies yields

$$
\begin{aligned}
\mathfrak e&\le\sqrt{c_g}\,\mathfrak a_g+\sqrt{c_b}\,\mathfrak a_b
\le\sqrt{c_g E_g}+\sqrt{Kc_b E_b},\\
\mathfrak e^2&\le(c_g+Kc_b)(E_g+E_b)=(c_g+Kc_b)\Delta.
\end{aligned}
\tag{976.15}
$$

This proves T4. The physical trace masses, rather than unit traces of
two artificial states, are essential in this trace-dual estimate.
For $0\le m,r\le1$, Cauchy–Schwarz gives

$$
c_g+c_b\le4,\qquad c_b\le2(m+r).
$$

Since $r\le4m$, $K-1=\delta/(2-\delta)$ and
$\delta<243/5000$, it follows that

$$
c_g+Kc_b\le4+10\frac{\delta}{2-\delta}m
\le4+\frac{2430}{9757}m\le4+\frac m4,
\tag{976.16}
$$

where $4\cdot2430=9720<9757$. This proves T1, including $m=0$.
From (976.11) one also obtains

$$
\begin{aligned}
\mathfrak a^2-\Delta&\le(1-1/K)\mathfrak a_b^2
=(\delta/2)\mathfrak a_b^2,\\
\mathfrak a_b^2&\le c_b\le(1+1/\sqrt{q_1})^2m\le9m,\\
\mathfrak a^2&\le\Delta+\frac{2187}{10000}m
\le\Delta+\frac7{32}m.
\end{aligned}
\tag{976.17}
$$

Here $2187\cdot32=69984<70000$. This proves T2.

Vectorize $M_0,M_1$ into normalized vectors $\xi_0,\xi_1$ whose reduced
states are $A,R$. Their real overlap is
$\operatorname{Re}\langle\xi_0,\xi_1\rangle=1-\mathfrak a^2/2$.
The pure-state trace formula followed by partial-trace contraction gives

$$
\mathfrak a^2\le2\quad\Longrightarrow\quad
\mathfrak e^2\le4\bigl(1-|\langle\xi_0,\xi_1\rangle|^2\bigr)
\le4\mathfrak a^2-(\mathfrak a^2)^2.
\tag{976.18}
$$

If $\Delta\ge1$, use $\mathfrak e\le2$. If $\Delta<1$ and
$m\le8\Delta^2/7$, T2 gives
$\mathfrak a^2\le u=\Delta+\Delta^2/4<5/4<2$.
Because $4x-x^2$ increases on $[0,2]$,

$$
\mathfrak e^2\le4u-u^2
=4\Delta-\frac12\Delta^3-\frac1{16}\Delta^4\le4\Delta.
\tag{976.19}
$$

This proves T3; T1 also settles zero loss directly.

For singular $B$ with finite loss, use
$B_\epsilon=(1-\epsilon)B+\epsilon D$, $0<\epsilon<1$.
Both actual marginals and the cutoff $b$ stay fixed. The returned masses,
square roots, amplitudes and returns converge by finite-dimensional
continuity. The actual entropies converge: lower semicontinuity gives
one direction, and logarithmic monotonicity, first with $uI$
regularization, gives

$$
D(A\Vert B_\epsilon)\le D(A\Vert B)-\log(1-\epsilon).
\tag{976.20}
$$

The finite support assumption makes this estimate meaningful. Taking
$\epsilon\downarrow0$ proves convergence of $\Delta_\epsilon$ to
$\Delta$ and passes T1, T2 and T4 to the limit. Equations (976.18)–(976.19)
then prove T3 at the limit, including its boundary condition.
No artificial spectral floor or changed physical marginal remains.
$\square$

**Theorem 976.2 (All faithful retained spectra, G1–G2).** Retain
(976.1)–(976.3), with any faithful qubit $Q$, without the retained-interval
restriction. Fix any $k_c\ge1$ and now define
$b=\mathbf1_{\{\tau<\lambda_{\max}(\tau)/k_c\}}$ and $m,r,c_g,c_b$
as in (976.4). Set

$$
\begin{gathered}
\rho_0=\sqrt{q_1/(2k_c)},\qquad \sigma_0=\sqrt{q_2/(2k_c)},\\
I(t)=\int_0^\infty\frac{t^2\,dw}{(w+t)^2(1+w)}
=\frac{t}{1-t}+\frac{t^2\log t}{(1-t)^2},\qquad I(1)=\tfrac12,\\
F(t)=\frac{\log t}{t-1},\quad F(1)=1,\qquad
J(s,t)=\frac{st(F(s)-F(t))}{t-s},\quad J(s,s)=I(s),\\
G=\begin{pmatrix}
1+2I(\rho_0)&\gamma_Q+2J(\rho_0,\sigma_0)\\
\gamma_Q+2J(\rho_0,\sigma_0)&1+2I(\sigma_0)
\end{pmatrix}.
\end{gathered}
\tag{976.21}
$$

For $q_1<q_2$ put $K_g=(1,1)G^{-1}(1,1)^{\mathsf T}$.
For $q_1=q_2$, combine the poles and put
$K_g=1/(1+2I(\rho_0))$. Then $0<K_g<K$ and

$$
\begin{aligned}
\mathfrak e^2&\le(K_gc_g+Kc_b)\Delta, &&\text{(G1)}\\
\mathfrak e^2&\le\min\left(4K,\,
4K_g+2(K-K_g)(1+1/q_1)m\right)\Delta. &&\text{(G2)}
\end{aligned}
\tag{976.22}
$$

For every fixed finite faithful environment the coefficient in G1 is
strictly less than $4K$. No uniform positive gap from $4K$ over varying
spectra or dimensions is claimed. The conclusions include singular
finite-loss $B$.

*Proof.* For distinct retained eigenvalues, $0<\gamma_Q<1$.
The bare matrix $G_0=\left(\begin{smallmatrix}1&\gamma_Q\\
\gamma_Q&1\end{smallmatrix}\right)$ is positive definite.
The two distinct functions $h_{\rho_0},h_{\sigma_0}$ are linearly
independent, so their debt Gram is positive definite. Thus
$G\succ G_0\succ0$ and

$$
0<(1,1)G^{-1}(1,1)^{\mathsf T}
<(1,1)G_0^{-1}(1,1)^{\mathsf T}=K.
$$

Cauchy–Schwarz in the $G$ inner product gives $L\le K_g\mathcal E$
at the reference poles. Simultaneous scaling and (976.9) extend it
to every good finite row. The equal-pole formula follows directly
from $\mathcal E=(1+2I(\rho_0))L$ before scaling.
Consequently $\mathfrak a_g^2\le K_gE_g$ and
$\mathfrak a_b^2\le KE_b$. The physical column argument (976.12)–(976.15)
gives G1. Since $c_g+c_b\le4$, $c_b\le2(m+r)$ and $r\le m/q_1$,

$$
K_gc_g+Kc_b
\le4K_g+2(K-K_g)(1+1/q_1)m,\qquad
K_gc_g+Kc_b\le4K.
$$

This proves G2. At least one maximal environmental eigenvalue is good,
so $m<1$, hence $c_g>0$ and
$K_gc_g+Kc_b=K(c_g+c_b)-(K-K_g)c_g<4K$.
The same $B_\epsilon$ limit as in Theorem 976.1 proves the singular case.
In the retained interval with $k_c=1300$, (976.10) implies $K_g\le1$,
recovering T4. $\square$

**Corollary 976.3 (Bare Gram and the all-faithful-qubit medium-loss sector).**
For every faithful retained qubit $Q$ and all the physical data
(976.1)–(976.3), including finite-loss singular $B$,

$$
\mathfrak a^2\le K\Delta,\qquad
\mathfrak a^2\le2\ \Longrightarrow\
\mathfrak e^2\le4\mathfrak a^2-(\mathfrak a^2)^2.
\tag{976.23}
$$

In particular

$$
\Delta\ge1-\gamma_Q^2\quad\Longrightarrow\quad
\mathfrak e^2\le4\Delta.
\tag{976.24}
$$

When $Q=I_H/2$, this covers every finite loss, including zero.

*Proof.* Sum the bare Gram bound (976.8) with its exact weights to get
$\mathfrak a^2\le K\Delta$ for $B>0$; (976.20) passes it to singular
finite-loss $B$. The normalized vectors that vectorize $M_0,M_1$ purify
$A,R$, so (976.18) proves the second assertion. If $\Delta\ge1$ use
$\mathfrak e\le2$. If $1-\gamma_Q^2\le\Delta<1$, faithfulness gives
$0<\gamma_Q\le1$, hence $K\Delta<2$ and

$$
\mathfrak e^2\le4K\Delta-K^2\Delta^2\le4\Delta,
\qquad \frac{4(K-1)}{K^2}=1-\gamma_Q^2.
\tag{976.25}
$$

The last inequality follows by factoring
$4K\Delta-K^2\Delta^2-4\Delta
=K^2\Delta(1-\gamma_Q^2-\Delta)\le0$.
It also holds at $\Delta=0$ when $K=1$. $\square$

**Corollary 976.4 (Tensor transfer with vanishing physical tail cost).**
In the retained interval of Theorem 976.1 define

$$
U=\min\left(K\Delta,\,\Delta+\frac7{32}m\right),\qquad
\mathfrak e_N=\|A^{\otimes N}-R^{\otimes N}\|_1.
$$

For every integer $N\ge1$,

$$
\boxed{\quad
\mathfrak e_N\le2\sqrt{1-\max(0,1-U/2)^{2N}}.
\quad}
\tag{976.26}
$$

For any sequence of these physical tuples with $N\to\infty$, if
$L:=\limsup NU<\infty$ and $Nm\to0$, then

$$
\limsup N\Delta=L,\qquad
\limsup\mathfrak e_N\le2\sqrt{1-e^{-L}}<2.
\tag{976.27}
$$

In particular $N\Delta\to\lambda<\infty$ and $Nm\to0$ imply the
upper bound $2\sqrt{1-e^{-\lambda}}$ on the limiting upper trace
distance; $N\Delta\to0$ and $Nm\to0$ imply $\mathfrak e_N\to0$.
These are upper bounds on the actual collective experiment, not
assertions of equality or optimal testing constants.

*Proof.* T2 and (976.23) give $\mathfrak a^2\le U$.
For $U\le2$ the real purification overlap is at least $1-U/2\ge0$.
Tensoring the same purifications gives modulus of overlap at least
$(1-U/2)^N$. The pure-state trace formula and contraction under the
partial trace prove (976.26). For $U>2$, its right side is $2$ and the
trace-distance bound for densities suffices.
As $K\ge1$,

$$
0\le U-\Delta\le\frac7{32}m.
$$

Thus $N(U-\Delta)\to0$ under the tail hypothesis. If $NU$ is bounded,
then $U\to0$, $NU^2\to0$, and
$2N\log(1-U/2)=-NU+o(1)$. Therefore the limiting upper value of the
right side of (976.26) is $2\sqrt{1-e^{-\limsup NU}}$.
This proves (976.27) and its stated consequences. $\square$

## 977. Positive physical witness, exact certificate replay and remaining trace question

**Proposition 977.1 (A faithful physical missing-column deficit beyond the old ceiling).**
There is a finite physical tuple satisfying Theorem 976.1 with
$\operatorname{cond}(\tau)=10^8$, positive definite complex mixed $P$,
nonzero coherences between environmental labels, and an aggregate bad
input-column amplitude deficit

$$
\frac{52}{10^{15}}<\mathfrak a_b^2-E_b<\frac{53}{10^{15}}.
\tag{977.1}
$$

It nevertheless lies in T3's exact coefficient-four sector.
The deficit is a statement about the omitted input columns; it is
not a global amplitude or trace counterexample.

*Proof and physical construction.* In environmental block order set

$$
\begin{gathered}
n=10000,\quad Z=2n^2+1,\quad t=1/100,\quad
Q=\begin{pmatrix}1/4&0\\0&3/4\end{pmatrix},\\
C_\pm=Q\pm\frac15\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
W=\begin{pmatrix}1&1/3\\-1/5&-1\end{pmatrix},\quad
P=\begin{pmatrix}2/5&3/20+i/10\\3/20-i/10&3/5\end{pmatrix},\\
\tau=\frac1Z\operatorname{diag}(n^2,n^2,1),\qquad
B=\frac1Z\begin{pmatrix}
n^2C_+&0&ntW\\0&n^2C_-&0\\ntW^*&0&Q
\end{pmatrix}.
\end{gathered}
\tag{977.2}
$$

Since $\operatorname{Tr}W=0$ and $C_++C_-=2Q$, the actual marginals
are exactly $\operatorname{Tr}_H B=\tau$ and
$\operatorname{Tr}_E B=Q$. The eigenvalues of either $C_\pm$ are
$(10\pm\sqrt{41})/20$, so $C_+\succ17I/100$ and $C_-\succ0$.
Also $\|W\|_{\mathrm{op}}^2\le\|W\|_2^2=484/225<3$.
The Schur complement of $n^2C_+$ in the first and third flags obeys

$$
Q-t^2W^*C_+^{-1}W\succ
\left(\frac14-\frac3{1700}\right)I\succ0.
\tag{977.3}
$$

The second flag is an independent positive block. Hence $B$ is faithful.
Moreover $\det P=83/400>0$,
$\det(P-I/4)=1/50>0$ with positive diagonal entries, so $P\succeq I/4$.
It is complex Hermitian, genuinely mixed and noncommuting with $Q$.
Here $m=1/Z$ and $r=m$, since the rare diagonal block of $B$ is $Q/Z$.

To prove T3's condition without numerical matrix logarithms, pinch the
environment. This channel fixes $A$, and relative-entropy data processing
gives $\Delta\ge\Delta_{\rm pin}$. On the two large flags the
perturbations are $X_\pm=\pm\sigma_x/5$ and their integrated linear
terms cancel. Each conditional positive quadratic energy is at least

$$
\frac14\frac1{25}\int_0^\infty\frac{2\,ds}{(s+1)^3}
=\frac1{100}.
\tag{977.4}
$$

Indeed $P\succeq I/4$, $Q,C_\pm\preceq I$, and
$X_\pm^2=I/25$; insert these bounds into
$\int\operatorname{Tr}P G_Q X_\pm G_{C_\pm}X_\pm G_Q$.
The rare pinched flag equals its reference. Consequently

$$
\Delta\ge\frac{2n^2}{100Z}>\frac9{1000},\qquad
m=\frac1{200000001}<\frac87\left(\frac9{1000}\right)^2
\le\frac87\Delta^2.
\tag{977.5}
$$

Thus $\mathfrak e^2\le4\Delta$ despite the environmental condition
number $10^8$. The model has no purity or reality restriction on $P$.

It remains to establish the exact finite deficit (977.1).
Only the coupled first and third flags are needed for the rare-column
matrix functions; write $B_c$ for that rational $4\times4$ block and
$S_b=(\sqrt{B_c})_{\rm rare,rare}$,
$L_b=(\log B_c)_{\rm rare,rare}$.
The rare diagonal block of $X=B-D$ is exactly zero. Its linear resolvent
term vanishes, so its positive exact row energy is

$$
\begin{aligned}
E_b&=m\operatorname{Tr}P\bigl(\log(mQ)-L_b\bigr),\\
\mathfrak a_b^2&=2m-\sqrt m\operatorname{Tr}P
\bigl(S_bQ^{-1/2}+Q^{-1/2}S_b\bigr).
\end{aligned}
\tag{977.6}
$$

The second identity uses the two column masses $m=r$ and the cross
term in the squared Hilbert–Schmidt norm. The matrices paired with $P$
in these traces are real symmetric, so its imaginary skew-symmetric
part cancels exactly. All expressions are the finite physical ones.

The integer multiple of the monic characteristic polynomial of $B_c$
has coefficients, in descending powers,

$$
\begin{aligned}
(&230400004608000034560000115200000144,\\
&-115200002880000025920000100800000144,\\
&8496000660836103051160985196902427,\\
&-42442368751907202698476800,\quad39717492544000000).
\end{aligned}
\tag{977.7}
$$

Each interval $(L_i/10^{30},(L_i+1)/10^{30})$ contains exactly one
root, and these are all four roots, where

$$
\begin{aligned}
L_1&=1247151325513839846942,\\
L_2&=3748419270885778627929,\\
L_3&=89921893618563032065881624070,\\
L_4&=410078103885866359034499963557.
\end{aligned}
\tag{977.8}
$$

The replay below verifies these rational root counts exactly, isolates
the roots further to width at most $10^{-100}$, and reconstructs each
spectral projector as
$\prod_{j\ne i}(B_c-\lambda_jI)/(\lambda_i-\lambda_j)$.
It encloses $\sqrt{B_c}$ and $\log B_c$ at 400 binary fractional bits
using outward integer interval arithmetic. Square roots use integer
`isqrt`. For logarithms, powers-of-two reduction gives $1\le z\le2$,
and for $u=(z-1)/(z+1)\le1/3$ it uses

$$
\log z=2\sum_{j=0}^{149}\frac{u^{2j+1}}{2j+1}+\mathcal R,
\qquad 0\le\mathcal R\le
\frac{2(1/3)^{301}}{301(1-1/9)}.
\tag{977.9}
$$

Exact evaluation of (977.6) then proves simultaneously

$$
\frac{7029}{10^{15}}<\mathfrak a_b^2<\frac{7030}{10^{15}},\qquad
\frac{6976}{10^{15}}<E_b<\frac{6978}{10^{15}},\qquad
\frac{52}{10^{15}}<\mathfrak a_b^2-E_b<\frac{53}{10^{15}}.
\tag{977.10}
$$

The last enclosure is evaluated directly by interval subtraction;
it is sharper than subtracting the two displayed coarse intervals.
This proves (977.1). The omitted columns can have a positive amplitude
deficit in aggregate, and Theorem 976.1 pays it using physical masses.
$\square$

*Executable exact replay for Proposition 977.1.* Save the following
single code block as a Python file and run it with Python 3 and SymPy.
It uses no floating-point input or numerical eigensolver, writes no
files, and prints its rational root evidence and full final enclosures.
The original worker certificate used the same 400-bit arithmetic and
150-term logarithm series; this presentation adds the readable coarse
root brackets and characteristic-polynomial assertions.

```python
"""XV §977: exact finite physical environmental-column certificate.

Dependency: SymPy for rational matrices and exact real-root isolation.
All matrix-function enclosures use outward integer fixed-point intervals.
"""
from fractions import Fraction as F
from math import isqrt
import json
import sympy as sp

BITS = 400
SCALE = 1 << BITS


def ceildiv(a, b):
    return -((-a) // b)


class IV:
    """The closed interval [lo / SCALE, hi / SCALE]."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = int(lo)
        self.hi = int(lo if hi is None else hi)
        assert self.lo <= self.hi

    @classmethod
    def rational(cls, q):
        q = F(q)
        return cls(q.numerator * SCALE // q.denominator,
                   ceildiv(q.numerator * SCALE, q.denominator))

    @classmethod
    def enclose(cls, a, b):
        a, b = F(a), F(b)
        assert a <= b
        return cls(a.numerator * SCALE // a.denominator,
                   ceildiv(b.numerator * SCALE, b.denominator))

    def __add__(self, other):
        other = cv(other)
        return IV(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return IV(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-cv(other))

    def __rsub__(self, other):
        return cv(other) + (-self)

    def __mul__(self, other):
        other = cv(other)
        products = [a * b for a in (self.lo, self.hi)
                    for b in (other.lo, other.hi)]
        return IV(min(products) // SCALE, ceildiv(max(products), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = cv(other)
        assert not other.lo <= 0 <= other.hi
        quotients = [F(a * SCALE, b) for a in (self.lo, self.hi)
                     for b in (other.lo, other.hi)]
        low, high = min(quotients), max(quotients)
        return IV(low.numerator // low.denominator,
                  ceildiv(high.numerator, high.denominator))

    def __rtruediv__(self, other):
        return cv(other) / self

    def sqrt(self):
        assert self.lo >= 0
        low = isqrt(self.lo * SCALE)
        high = isqrt(self.hi * SCALE)
        if high * high != self.hi * SCALE:
            high += 1
        return IV(low, high)

    def lower(self):
        return F(self.lo, SCALE)

    def upper(self):
        return F(self.hi, SCALE)

    def record(self):
        return {"lower_numerator": str(self.lo),
                "upper_numerator": str(self.hi),
                "common_denominator": str(SCALE)}


def cv(value):
    return value if isinstance(value, IV) else IV.rational(value)


def atanh_log(q):
    assert F(1) <= q <= F(2)
    u = cv((q - 1) / (q + 1))
    u2 = u * u
    power, total = u, cv(0)
    terms = 150
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= u2
    tail = (2 * F(1, 3) ** (2 * terms + 1)
            / ((2 * terms + 1) * (1 - F(1, 9))))
    return 2 * total + IV.enclose(0, tail)


LOG2 = atanh_log(F(2))


def log_point(q):
    q = F(q)
    assert q > 0
    k = q.numerator.bit_length() - q.denominator.bit_length()
    power = F(2) ** k
    if q < power:
        k -= 1
        power /= 2
    if q >= 2 * power:
        k += 1
        power *= 2
    z = q / power
    assert 1 <= z < 2
    return atanh_log(z) + k * LOG2


def log_iv(interval):
    low = log_point(interval.lower())
    high = log_point(interval.upper())
    return IV(low.lo, high.hi)


def eye(n):
    return [[cv(int(i == j)) for j in range(n)] for i in range(n)]


def zero(n):
    return [[cv(0) for _ in range(n)] for _ in range(n)]


def mm(left, right):
    return [[sum((left[i][k] * right[k][j] for k in range(len(right))),
                 cv(0))
             for j in range(len(right[0]))] for i in range(len(left))]


def scale(matrix, scalar):
    return [[entry * scalar for entry in row] for row in matrix]


def add(left, right):
    return [[a + b for a, b in zip(row, other)]
            for row, other in zip(left, right)]


def subtract_root(matrix, root):
    return [[entry - root if i == j else entry
             for j, entry in enumerate(row)] for i, row in enumerate(matrix)]


def trace_prod(left, right):
    return sum((left[i][j] * right[j][i]
                for i in range(len(left)) for j in range(len(left))), cv(0))


n = 10000
Z = 2 * n * n + 1
Q = sp.diag(sp.Rational(1, 4), sp.Rational(3, 4))
Cplus = Q + sp.Matrix([[0, sp.Rational(1, 5)], [sp.Rational(1, 5), 0]])
W = sp.Matrix([[1, sp.Rational(1, 3)], [-sp.Rational(1, 5), -1]])
Bc = sp.BlockMatrix([
    [n * n * Cplus, n * sp.Rational(1, 100) * W],
    [n * sp.Rational(1, 100) * W.T, Q],
]).as_explicit() / Z

integer_poly = Bc.charpoly().as_poly().clear_denoms()[1]
expected_coefficients = [
    230400004608000034560000115200000144,
    -115200002880000025920000100800000144,
    8496000660836103051160985196902427,
    -42442368751907202698476800,
    39717492544000000,
]
assert [int(c) for c in integer_poly.all_coeffs()] == expected_coefficients
bracket_lowers = [
    1247151325513839846942,
    3748419270885778627929,
    89921893618563032065881624070,
    410078103885866359034499963557,
]
for lower in bracket_lowers:
    left = sp.Rational(lower, 10**30)
    right = sp.Rational(lower + 1, 10**30)
    assert integer_poly.eval(left) != 0 and integer_poly.eval(right) != 0
    assert integer_poly.count_roots(left, right) == 1

isolated = integer_poly.intervals(eps=sp.Rational(1, 10**100))
assert len(isolated) == 4 and all(mult == 1 for _, mult in isolated)
roots, root_evidence = [], []
for index, ((lo, hi), multiplicity) in enumerate(isolated):
    lo, hi = F(lo), F(hi)
    assert 0 < lo <= hi and hi - lo <= F(1, 10**100)
    assert F(bracket_lowers[index], 10**30) < lo
    assert hi < F(bracket_lowers[index] + 1, 10**30)
    roots.append(IV.enclose(lo, hi))
    root_evidence.append({"lower": str(lo), "upper": str(hi),
                          "multiplicity": multiplicity})
assert all(roots[i].hi < roots[i + 1].lo for i in range(3))

BB = [[cv(F(entry)) for entry in row] for row in Bc.tolist()]
sqrtB, logB = zero(4), zero(4)
for i, root in enumerate(roots):
    projector, denominator = eye(4), cv(1)
    for j, other in enumerate(roots):
        if i != j:
            projector = mm(projector, subtract_root(BB, other))
            denominator *= root - other
    projector = scale(projector, 1 / denominator)
    sqrtB = add(sqrtB, scale(projector, root.sqrt()))
    logB = add(logB, scale(projector, log_iv(root)))

# Imaginary entries of the physical P cancel against real symmetric traces.
Preal = [[cv(F(2, 5)), cv(F(3, 20))],
         [cv(F(3, 20)), cv(F(3, 5))]]
Sr = [[sqrtB[i + 2][j + 2] for j in range(2)] for i in range(2)]
Lr = [[logB[i + 2][j + 2] for j in range(2)] for i in range(2)]
Qih = [[cv(4).sqrt(), cv(0)], [cv(0), cv(F(4, 3)).sqrt()]]
m = cv(F(1, Z))
anticommutator = add(mm(Sr, Qih), mm(Qih, Sr))
amplitude_bad = 2 * m - m.sqrt() * trace_prod(Preal, anticommutator)
logD = [[log_point(F(1, 4 * Z)), cv(0)],
        [cv(0), log_point(F(3, 4 * Z))]]
energy_bad = m * trace_prod(Preal, add(logD, scale(Lr, -1)))
deficit = amplitude_bad - energy_bad

assert F(7029, 10**15) < amplitude_bad.lower()
assert amplitude_bad.upper() < F(7030, 10**15)
assert F(6976, 10**15) < energy_bad.lower()
assert energy_bad.upper() < F(6978, 10**15)
assert F(52, 10**15) < deficit.lower()
assert deficit.upper() < F(53, 10**15)

record = {
    "status": "certified",
    "arithmetic": "exact root isolation and outward integer intervals",
    "bits": BITS,
    "integer_characteristic_coefficients": expected_coefficients,
    "isolated_eigenvalues": root_evidence,
    "amplitude_bad_squared": amplitude_bad.record(),
    "exact_quadratic_energy_bad": energy_bad.record(),
    "bad_sector_amplitude_minus_energy": deficit.record(),
    "scope": "finite physical column deficit; no global trace violation",
}
print(json.dumps(record, indent=2))
print("ALL_FINITE_COLUMN_CERTIFICATE_CHECKS_PASSED")
```

**Question 977.2 (Outstanding small-loss finite trace coefficient).**
For all physical tuples (976.1)–(976.3), is the unconditional finite
inequality $\mathfrak e^2\le4\Delta$ valid? This continuation proves it
for $\Delta\ge1-\gamma_Q^2$ for every faithful retained qubit, and
additionally for $m\le8\Delta^2/7$ in the retained interval. The case
$\gamma_Q=1$ is fully covered by Corollary 976.3. The genuinely
unresolved part here can therefore be confined to
$0<\Delta<1-\gamma_Q^2$; in the retained interval it can be further
confined to $m>8\Delta^2/7$ at the stated cutoff. These complements
describe the part not settled by the sufficient conditions; they are
not necessary conditions for a violation. The certificate in
Proposition 977.1 invalidates a blanket nonnegative-deficit assertion
for the omitted columns, but neither disproves the full amplitude
inequality $\mathfrak a^2\le\Delta$ at that tuple nor supplies a global
trace counterexample. This question remains outstanding, separately
from the proved theorems and exact finite certificate.

*Connections, source scope and verification.* The finite environmental
column argument extends §975 by localizing its exact Gram debt in input
labels, rather than replacing it with §954's paired directional entries.
XIV §§952 and 975 provide the exact finite loss and row identities;
§954's sharper paired amplitude statement and §967's finite trace
remainder have relative-perturbation hypotheses. §974 proves the
all-source directional trace coefficient four and its relative-band
finite transfer. None of those tangent or relative-band facts is used
as an unrestricted finite theorem here.

The physical column estimate connects Schatten norm duality with the
actual returned trace masses; the second marginal makes $r\le m/q_1$.
The purification step connects that additive finite-column control to
multiplicative overlaps in product experiments. The underlying
trace-distance/fidelity comparison is a standard external connection:
[Fuchs and van de Graaf, *Cryptographic distinguishability measures for
quantum-mechanical states*](https://arxiv.org/abs/quant-ph/9712042).
Here only its elementary pure-state formula and partial-trace contraction
are needed, and both are exhibited in (976.18) and (976.26). Pinching
and relative-entropy data processing connect the physical example's
loss lower bound to its simpler classical record. These standard
connections are `literature-attested`; they do not attribute T1–T4,
G1–G2, the owner extensions or the particular certificate to that paper.
Those new statements are `repo-derived`, with the worker and owner
attribution above. No literature-priority or optimal-constant claim is
made, and no external oracle review is asserted for this continuation.

The worker's numerical checks of the actual finite row sums, masses and
loss on this model and nine further complex mixed-source physical points
were consistency checks, not universal proofs. The mathematical arguments
above prove the quantified inequalities; the exact replay proves only
the stated rational witness enclosures. Its complete executable evidence
is included in this manuscript so no separate research artifact is needed
in the repository. Standard Theory intake registers these source bytes
and their principal claims; it does not constitute Lean or official
formal acceptance of the mathematical statements.

## 追加锚（本行以下为增补区）

## 978. A coupled row and column trace budget below four

After §976's physical column localization and §977's counterexample to
separate tail-amplitude domination, we retain one common trace-dual
contraction across all rows and columns. The exact finite energy comes from
[XIV §952](https://github.com/the-omega-institute/trureturing-source-theories/blob/d1a5eba8fcfa9f681e050707ad937a81e7546e21/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIV.md#952-uniform-finite-relative-perturbation-coefficient-six-at-retained-dimension-two)
and the scalar calculation from
[XIV §975](https://github.com/the-omega-institute/trureturing-source-theories/blob/d1a5eba8fcfa9f681e050707ad937a81e7546e21/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIV.md#975-finite-ordinary-petz-recovery-from-both-actual-marginals-and-a-spectral-ceiling),
both at immutable Theory revision `d1a5eba8fcfa9f681e050707ad937a81e7546e21`.
Use natural logarithms, ordinary traces and the full trace norm.

**Theorem 978.1 (A uniform finite trace bound on a retained spectral interval).**
Let $H=\mathbb C^2$, let $Q>0$ and $\tau\succeq0$ be densities on $H$ and a
finite-dimensional environment $E$, and let $P$ be any density on $H$.
Suppose $\operatorname{spec}(Q)\subset[1/4,3/4]$ and let $B\succeq0$
be a joint density with actual retained marginal $\operatorname{Tr}_E B=Q$.
Put

$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1,\\
\gamma=\frac{\sqrt{q_1q_2}\log(q_2/q_1)}{q_2-q_1},\qquad
K=\frac2{1+\gamma},\qquad
c(Q)=\left(\sqrt K+\sqrt{\frac{K+3/4}{2}}\right)^2,
\end{gathered}
\tag{978.1}
$$

where $q_1\le q_2$ are the eigenvalues of $Q$ and $\gamma=1$ at equality.
Then

$$
\mathfrak e^2\le c(Q)\Delta
\le(3K+3/4)\Delta
\le\frac{153}{40}\Delta.
\tag{978.2}
$$

Thus $\mathfrak e^2<4\Delta$ for $\Delta>0$, and $\mathfrak e=0$ at
zero loss. There is no relative-radius assumption, bound on
$\operatorname{cond}(\tau)$, tail-mass condition, environmental dimension
bound, or positive joint spectral floor. Mixed, singular, complex and
noncommuting sources $P$ are allowed. In particular the result applies
when both actual marginals are prescribed, $\operatorname{Tr}_H B=\tau$.
Singular $\tau$ is allowed. The displayed coefficients are upper bounds.

*Proof.* First take $B>0$, $\tau>0$ and $q_1<q_2$. Resolve
$P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$,
$\tau=\sum_l\tau_l|l\rangle\langle l|$ and
$B=\sum_y\lambda_y|v_y\rangle\langle v_y|$, retaining every orthonormal
label at repeated eigenvalues. Set $X=B-D$, $a_l=\sqrt{q_1\tau_l}$,
$b_l=\sqrt{q_2\tau_l}$, $y=\sqrt{\lambda_y}$, and
$z_i=X((\Pi_i\psi_\alpha)\otimes|l\rangle)$, where $\Pi_i$ are the
retained eigenprojections. In each row $(y,\alpha,l)$ write

$$
u=\frac{\langle v_y,z_1\rangle}{a_l(y+a_l)},\qquad
v=\frac{\langle v_y,z_2\rangle}{b_l(y+b_l)},\qquad
r=a_l/y,\quad t=b_l/y.
$$

With $h_s(w)=s/(w+s)$ and
$\mathcal H=L^2((0,\infty),dw/(1+w))$, the exact row energy is

$$
E_{y,\alpha,l}=|u|^2+|v|^2+2\gamma\operatorname{Re}(\bar u v)
                 +2\|u h_r+v h_t\|_{\mathcal H}^2.
\tag{978.3}
$$

Define rectangular amplitudes with the same source-column labels:

$$
\begin{gathered}
U_{\alpha,l}=\sqrt{p_\alpha\tau_l}\,\psi_\alpha\otimes|l\rangle,
\qquad
V_{\alpha,l}=\sqrt{p_\alpha}\sqrt B
                    (Q^{-1/2}\psi_\alpha\otimes|l\rangle),\\
C=V-U,\qquad W=U+V.
\end{gathered}
$$

Equations (952.7)–(952.8) and (975.6)–(975.7) give exactly

$$
\begin{gathered}
\Delta=\sum_{y,\alpha,l}p_\alpha\tau_l E_{y,\alpha,l},\qquad
C_{y,\alpha,l}=\sqrt{p_\alpha\tau_l}(u+v),\\
UU^\dagger=A,\quad VV^\dagger=R,\qquad
\|U\|_2^2=\|V\|_2^2=1.
\end{gathered}
\tag{978.4}
$$

The last equality uses the actual retained marginal. In particular the
weight $p_\alpha\tau_l$ occurs once. The energy identity is

$$
\Delta=\int_0^\infty\operatorname{Tr}
A(s+D)^{-1}X(s+B)^{-1}X(s+D)^{-1}\,ds.
$$

Its integrated linear term vanishes by $\operatorname{Tr}_E X=0$ after
the substitution $s=\tau_l w$; no pointwise cancellation is assumed.
The mixed Sylvester identity
$\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=X$
gives the reading in (978.4), with the indicated factor order.

Let $I(s)=\|h_s\|_{\mathcal H}^2$ and
$J(r,t)=\langle h_r,h_t\rangle_{\mathcal H}$. The positive definite
row Gram and its reading coefficient are

$$
G_{y,l}=\begin{pmatrix}
1+2I(r)&\gamma+2J(r,t)\\
\gamma+2J(r,t)&1+2I(t)
\end{pmatrix},\qquad
k_{y,l}=(1,1)G_{y,l}^{-1}(1,1)^{\mathsf T}.
\tag{978.5}
$$

Thus $|u+v|^2\le k_{y,l}E_{y,\alpha,l}$. The bare Gram is
$\frac{1+\gamma}{2}|u+v|^2+\frac{1-\gamma}{2}|u-v|^2$, so

$$
k_{y,l}\le K,\qquad
\lambda_y\le2\tau_l\ \Longrightarrow\ k_{y,l}\le\frac34.
\tag{978.6}
$$

For the second implication, put
$r_0=\sqrt{q_1/2}$, $t_0=\sqrt{q_2/2}$. Then
$(r,t)=c(r_0,t_0)$ with $c=\sqrt{2\tau_l/\lambda_y}\ge1$.
Substitution $w=cz$ in the debt gives the increasing measure
$c\,dz/(1+cz)$. The explicit scalar calculation proving (975.5), at
$(r_0,t_0)$, gives $E\ge4|u+v|^2/3$ for every complex $u,v$.
This is an individual row test: it requires only
$\lambda_y\le2\tau_l$ for that pair $(y,l)$, and assumes neither a
tracial environment nor commutation of $B$ with $I_H\otimes\tau$.

Fix one Hermitian contraction $T$. The exact full trace pairing and
energy-dual Cauchy–Schwarz give

$$
\begin{aligned}
\operatorname{Tr}T(R-A)&=\operatorname{Re}\operatorname{Tr}C^\dagger TW,\\
|\operatorname{Tr}T(R-A)|^2&\le\Delta D_T,\qquad
D_T=\sum_{y,\alpha,l}k_{y,l}|(TW)_{y,\alpha,l}|^2.
\end{aligned}
\tag{978.7}
$$

The same $T$ acts on every row and every source column. Weighted
Minkowski gives $\sqrt{D_T}\le\sqrt{S_U}+\sqrt{S_V}$, where
$S_Z=\sum_{y,\alpha,l}k_{y,l}|(TZ)_{y,\alpha,l}|^2$ for $Z=U,V$.
For the returned amplitude,

$$
S_V\le K\|TV\|_2^2\le K.
\tag{978.8}
$$

For the source amplitude, put $a_0=3/4$ and $\beta=(K-a_0)/2$.
The two bounds in (978.6) imply the affine majorant

$$
k_{y,l}\le a_0+\beta\frac{\lambda_y}{\tau_l}.
\tag{978.9}
$$

Indeed its right side is at least $a_0$ below the threshold $2$ and
at least $K$ above it. Substituting into the exact source sum yields

$$
\begin{aligned}
S_U&\le a_0\sum_{\alpha,l}p_\alpha\tau_l
             \|T(\psi_\alpha\otimes|l\rangle)\|^2\\
&\quad+\beta\sum_y\lambda_y\sum_{\alpha,l}p_\alpha
       |\langle v_y,T(\psi_\alpha\otimes|l\rangle)\rangle|^2\\
&=a_0\operatorname{Tr}(AT^2)
  +\beta\operatorname{Tr}\bigl(BT(P\otimes I_E)T\bigr)\\
&\le a_0+\beta=\frac{K+3/4}{2}.
\end{aligned}
\tag{978.10}
$$

Here $T^2\preceq I$, $P\preceq I$, and
$T(P\otimes I_E)T\preceq T^2\preceq I$, while
$\operatorname{Tr}A=\operatorname{Tr}B=1$. The source factor $\tau_l$
cancels the denominator in (978.9); the common contraction spends a
total $B$-row budget of one. No inverse environmental eigenvalue,
dimension factor, discarded row, or sign assumption on a column deficit
remains. Optimizing this same Hermitian contraction in (978.7) proves
the first inequality of (978.2). The inequality
$(\sqrt a+\sqrt b)^2\le2(a+b)$ proves the second. The exact bound
$1-\gamma<243/5000$ from the pinned §975 gives
$K<10000/9757<41/40$, proving the rational bound. At $\Delta=0$,
(978.7) makes every trace pairing zero.

If $q_1=q_2$, combine the coincident poles: (978.3) becomes
$E=(1+2I(r))|u+v|^2$, and set
$k_{y,l}=(1+2I(r))^{-1}$ and $K=1$. The same scalar calculation and
budgets apply. Zero eigenvalues of $P$ contribute zero source weight.
All repeated spectral labels remain in the sums.

For general $B,\tau$ of finite loss, let $\sigma=\operatorname{Tr}_H B$.
Positivity places $B$ in $H\otimes\operatorname{supp}\sigma$, and finite
loss places $P\otimes\tau$ in the support of $B$. Since $P$ has trace one,
$\operatorname{supp}\tau\subseteq\operatorname{supp}\sigma$.
On this environmental support set

$$
\tau_\varepsilon=(1-\varepsilon)\tau+\varepsilon\sigma,
\qquad
B_\varepsilon=(1-\varepsilon)B+\varepsilon(Q\otimes\sigma).
$$

Both $\tau_\varepsilon$ and $B_\varepsilon$ are faithful, and the actual
marginals of $B_\varepsilon$ are still $Q,\sigma$. In the case
$\sigma=\tau$, the environmental source stays fixed as well.
Joint convexity of Umegaki relative entropy and
$D(P\otimes\sigma\Vert Q\otimes\sigma)=D(P\Vert Q)$ give
$0\le\Delta_\varepsilon\le(1-\varepsilon)\Delta$. Joint lower
semicontinuity gives the converse bound on the limit inferior.
Square-root continuity gives $R_\varepsilon\to R$, so (978.2) passes to
the limit. $\square$

**Corollary 978.2 (Optimizing the two column masses).** In the setting of
Theorem 976.1, the coefficient of (T4) obeys

$$
c_g+Kc_b\le4+\frac{2(1-\gamma)}{\gamma}\min(m,r)
\le4+\frac{m}{9}.
$$

Proof. Arithmetic and geometric mean comparison on the good masses
gives $c_g+Kc_b\le4+(K-2)(m+r)+2K\sqrt{mr}$. For
$z=\sqrt r$, complete the square in the last two terms:

$$
(K-2)(m+z^2)+2K\sqrt m\,z
=\frac{4(K-1)}{2-K}m
 -(2-K)\left(z-\frac{K\sqrt m}{2-K}\right)^2.
$$

Symmetry allows the smaller mass. The exact bound
$1-\gamma<243/5000$ implies $2(1-\gamma)/\gamma<486/4757<1/9$.
$\square$

Theorem 978.1 covers the small-loss sector described at the end of §977.
Its exact finite trace-dual proof is due to the independent Codex CLI
research flight `6b1816c51895e85dc8cc8ed6`. The audit confirmed the
energy weights, common contraction, affine coefficient and exact
environmental cancellation. The simultaneous support regularization
and Corollary 978.2 are subsequent calculations by the Theory owner.
The unrestricted ordinary CPTP coefficient and sharpness remain open.

## 追加锚（本行以下为增补区）

## 979. All retained spectra through concave reciprocal interpolation

This append extends §978 at Theory revision `e3feb77e5f65f068eb29814ec1868886c777dcd0`
to every faithful retained-qubit spectrum. Use ordinary traces, natural logarithms
and the full trace norm. The source retains the physical product restriction
$A=P\otimes\tau$; this restriction matters for the scope of the result.

**Theorem 979.1 (A uniform all-spectrum finite product-source bound).**
Let $H=\mathbb C^2$, let $Q>0$ be a density on $H$, let $\tau\succeq0$
be a density on any finite-dimensional environment $E$, and let $P$ be any
density on $H$. Let $B\succeq0$ be a joint density with actual marginal
$\operatorname{Tr}_E B=Q$. Define

$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1,\\
0<q_1\le q_2,\quad q_1+q_2=1,\quad
x=\tfrac12\log(q_2/q_1),\quad
\gamma=\frac{x}{\sinh x},\quad K=\frac2{1+\gamma},
\end{gathered}
\tag{979.1}
$$

where $\gamma=1$ at $x=0$ and relative entropy has its usual support convention.
Then

$$
\mathfrak e^2\le\left(\frac72+2\sqrt3\right)\Delta,
\qquad \frac72+2\sqrt3<\frac{697}{100}.
\tag{979.2}
$$

More precisely, $\gamma\ge1/3$ gives $\mathfrak e^2\le4K\Delta\le6\Delta$.
For $0<\gamma<1/3$, put $s_\gamma=3/2-13\gamma/36$. Then

$$
\mathfrak e^2\le(\sqrt K+\sqrt{s_\gamma})^2\Delta.
\tag{979.3}
$$

These statements include singular $B,\tau$, arbitrary mixed or singular complex
$P$, every finite loss and zero loss. The source environment may differ from
$\sigma=\operatorname{Tr}_H B$; the specialization $\sigma=\tau$ prescribes both
actual marginals. There is no environmental spectral, dimension or tail condition.

*Proof.* First take $B,\tau>0$. Use exactly the source columns and row variables
of (978.3)–(978.5): $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle
\langle\psi_\alpha|$, environmental eigenvalues $\tau_l$, joint eigenvalues
$\lambda_y$, amplitudes $U,V$, and $C=V-U$. In particular

$$
\begin{gathered}
UU^\dagger=A,\quad VV^\dagger=R,\quad \|U\|_2=\|V\|_2=1,\\
\Delta=\sum_{y,\alpha,l}p_\alpha\tau_l E_{y,\alpha,l},\qquad
|C_{y,\alpha,l}|^2\le p_\alpha\tau_l k_{y,l}E_{y,\alpha,l},\qquad
k_{y,l}\le K.
\end{gathered}
\tag{979.4}
$$

These exact identities and the bare Gram bound require only the actual retained
marginal, not the spectral interval of Theorem 978.1. Thus
$\|C\|_2^2\le K\Delta$ and Schatten Hölder gives
$\mathfrak e^2\le4K\Delta$. This proves the $\gamma\ge1/3$ case, including
coincident retained eigenvalues by combining their poles as in §978.

Suppose $\gamma<1/3$. The function $x/\sinh x$ decreases for $x>0$, and

$$
\frac{\log16}{\sinh(\log16)}
=\frac{128\log2}{255}>\frac{256}{765}>\frac13.
$$

Here $\log2>2/3$ follows from the positive atanh series. Consequently
$x>\log16$ and $\eta:=\sqrt{q_1/q_2}=e^{-x}<1/16$.
For each row put $z=\lambda_y/(q_2\tau_l)$, $t=z^{-1/2}$ and $r=\eta t$.
With $h_t(w)=t/(w+t)$ and $\mathcal H=L^2((0,\infty),dw/(1+w))$, write

$$
\begin{gathered}
I(t)=\|h_t\|_{\mathcal H}^2
=\frac{t}{1-t}+\frac{t^2\log t}{(1-t)^2},\quad I(1)=\tfrac12,\\
F(t)=\frac{\log t}{t-1},\quad F(1)=1,\qquad
J(r,t)=\langle h_r,h_t\rangle_{\mathcal H}
=\frac{rt[F(r)-F(t)]}{t-r},\\
G=\begin{pmatrix}a&c\\c&b\end{pmatrix},\quad
a=1+2I(r),\quad b=1+2I(t),\quad c=\gamma+2J(r,t),\quad
k=(1,1)G^{-1}(1,1)^{\mathsf T}.
\end{gathered}
\tag{979.5}
$$

This is the positive definite exact energy Gram, with the single weights in
(979.4). If $z\ge1/9$, then $t\le3$ and $r<3/16$. Since $h_t$ increases in $t$,

$$
J(r,t)\le J(3/16,3)
=\frac15\left[\frac{16}{13}\log(16/3)-\frac12\log3\right]
<\frac{207}{650}<\frac13.
\tag{979.6}
$$

All logarithm comparisons here are exact: $\log3>1$ follows from the positive
atanh series, while $\log(16/3)<17/10$ and $\log3<10/9$ follow respectively from

$$
\sum_{j=0}^6\frac{(17/10)^j}{j!}
=\frac{3933851989}{720000000}>\frac{16}{3},\qquad
\sum_{j=0}^4\frac{(10/9)^j}{j!}
=\frac{59453}{19683}>3.
$$

Thus $\gamma\le c<1$, $a,b\ge1$, and
$b\le1+2I(3)<3$, because $I(3)=-3/2+(9/4)\log3<1$.
For $k(a,b,c)=(a+b-2c)/(ab-c^2)$,

$$
\partial_a k=-\frac{(b-c)^2}{(ab-c^2)^2},\qquad
\partial_c k=-\frac{2(a-c)(b-c)}{(ab-c^2)^2}.
$$

Lowering $a$ to $1$ and then $c$ to $\gamma$ therefore increases $k$;
all intervening matrices are positive definite. Moreover

$$
1+\frac1b-k(1,b,\gamma)
=\frac{2\gamma-(1+1/b)\gamma^2}{b-\gamma^2}
\ge\frac{4\gamma}{3b}\ge\frac{4\gamma}{9}.
\tag{979.7}
$$

Retain the full ratio dependence by defining
$f(z)=[1+2I(z^{-1/2})]^{-1}$. This function is concave on $(0,\infty)$.
Indeed, its reciprocal $g=1/f$ is an integral of positive functions:

$$
g(z)=1+2\int_0^\infty\frac{g_w(z)}{1+w}\,dw,
\qquad g_w(z)=(1+w\sqrt z)^{-2}.
\tag{979.8}
$$

View $1$ as one additional atom in this integral. Each reciprocal
$1/g_w=1+2w\sqrt z+w^2z$ is concave, so
$g_w''\ge2(g_w')^2/g_w$. Integrating and applying weighted Cauchy–Schwarz gives
$g''\ge2(g')^2/g$, hence $f''\le0$. On each compact positive $z$ interval,
the integrands and their first two derivatives are $O((1+w)^{-2})$ before
the factor $(1+w)^{-1}$, justifying differentiation under the integral.
Also $I'(1)=2\int_0^\infty w(1+w)^{-4}\,dw=1/3$, whence

$$
f(1)=\tfrac12,\quad f'(1)=\tfrac1{12},\qquad
f(z)\le\frac5{12}+\frac z{12}.
\tag{979.9}
$$

Equations (979.7)–(979.9) give $k\le17/12-4\gamma/9+z/12$ for $z\ge1/9$.
For $z\le1/9$, simultaneous pole scaling increases the debt Gram: substituting
$w=dv$ at scale $d\ge1$ gives the increasing measure $d\,dv/(1+dv)$.
Thus $k(z)\le k(1/9)$. Since $I(3)>3/4$ by $\log3>1$, (979.7) at the cutoff
gives $k(1/9)<7/5-4\gamma/9<17/12-4\gamma/9$. Therefore every row satisfies

$$
k_{y,l}\le\frac{17}{12}-\frac{4\gamma}{9}
                 +\frac{\lambda_y}{12q_2\tau_l}.
\tag{979.10}
$$

Fix one Hermitian contraction $T$ and set
$S_Z=\sum_{y,\alpha,l}k_{y,l}|(TZ)_{y,\alpha,l}|^2$ for $Z=U,V$.
Exactly as in (978.7)–(978.10), energy-dual Cauchy–Schwarz and weighted Minkowski
give $|\operatorname{Tr}T(R-A)|\le\sqrt\Delta(\sqrt{S_U}+\sqrt{S_V})$.
The same $T$ acts on all rows and columns. The affine slope is paid by the
actual joint trace moment:

$$
\begin{aligned}
S_V&\le K,\\
S_U&\le\left(\frac{17}{12}-\frac{4\gamma}{9}\right)\operatorname{Tr}(AT^2)
 +\frac{\operatorname{Tr}[BT(P\otimes I_E)T]}{12q_2}\\
&\le\frac{17}{12}-\frac{4\gamma}{9}+\frac1{12q_2}
=\frac32-\frac{4\gamma}{9}+\frac{q_1/q_2}{12}
\le\frac32-\frac{13\gamma}{36}=s_\gamma.
\end{aligned}
\tag{979.11}
$$

Here $P\preceq I$, $T^2\preceq I$ and $T(P\otimes I_E)T\preceq I$.
The single source weight $\tau_l$ cancels the denominator in (979.10).
For the last inequality, $q_1/q_2=e^{-2x}\le e^{-x}\le x/\sinh x=\gamma$;
the latter comparison is $1-e^{-2x}\le2x$.
Optimizing the common $T$ proves (979.3), and
$(\sqrt2+\sqrt{3/2})^2=7/2+2\sqrt3$ proves (979.2).
The rational ceiling is strict since $3<(347/200)^2$, or $120000<120409$.

For general finite-loss $B,\tau$, apply exactly the simultaneous support
regularization in the final proof paragraph of Theorem 978.1: on
$H\otimes\operatorname{supp}\sigma$, with $\sigma=\operatorname{Tr}_H B$, use
$\tau_\varepsilon=(1-\varepsilon)\tau+\varepsilon\sigma$ and
$B_\varepsilon=(1-\varepsilon)B+\varepsilon(Q\otimes\sigma)$.
That argument uses no retained spectral interval: $\Delta_\varepsilon\to\Delta$
by joint convexity and lower semicontinuity, and $R_\varepsilon\to R$ by
square-root continuity. Both actual marginals $Q,\sigma$ stay fixed; when
$\sigma=\tau$ the source environment stays fixed too. It passes all displayed
bounds to the limit, including zero loss. $\square$

**Corollary 979.2 (Uniform asymptotic six and exact finite coefficient-six regions).**
For all data of Theorem 979.1,

$$
\mathfrak e^2\le(\sqrt6+2\sqrt\Delta)^2\Delta.
\tag{979.12}
$$

Consequently every sequence with $0<\Delta_n\to0$ satisfies
$\limsup_n\mathfrak e_n^2/\Delta_n\le6$, even when the dimensions, all spectra
and all sources vary. Moreover $\mathfrak e^2\le6\Delta$ in each exact region

$$
\gamma\ge\frac14,\qquad \Delta\ge\frac12,\qquad
0\le\Delta\le\frac{169}{7776}\gamma^2.
\tag{979.13}
$$

*Proof.* For $\gamma<1/3$, keep the same amplitudes and the same contraction:

$$
\operatorname{Tr}T(R-A)
=2\operatorname{Re}\operatorname{Tr}C^\dagger TU+\operatorname{Tr}C^\dagger TC.
$$

The weighted row estimate (979.4) bounds the first term in absolute value by
$2\sqrt{S_U\Delta}$; the second is at most $\|C\|_2^2\le K\Delta$.
Using (979.11) and optimizing $T$ gives the stronger estimate

$$
\mathfrak e\le[2\sqrt{s_\gamma}+K\sqrt\Delta]\sqrt\Delta.
\tag{979.14}
$$

Since $s_\gamma\le3/2$ and $K\le2$, this proves (979.12) on this sector;
the bare bound $4K\le6$ covers the other sector. For the small-loss region,
concavity of the square root gives
$2\sqrt{s_\gamma}\le\sqrt6-13\gamma/(18\sqrt6)$.
The condition $\Delta\le169\gamma^2/7776$ implies
$K\sqrt\Delta\le2\sqrt\Delta\le13\gamma/(18\sqrt6)$, proving six exactly.

For $1/4\le\gamma<1/3$, use the stronger budget before the last
comparison in (979.11). The bound $q_1/q_2<1/256$ gives
$S_U\le3/2+1/3072-1/9<7/5$, while $S_V\le K\le8/5$.
Thus $(\sqrt{S_U}+\sqrt{S_V})^2\le2(S_U+S_V)\le6$, and
$\gamma\ge1/3$ follows from the bare Gram.

For $\Delta\ge2/3$, use $\mathfrak e\le2$. For $1/2\le\Delta<2/3$, put
$a^2=\|C\|_2^2\le K\Delta\le2\Delta<2$. Vectorizing the normalized $U,V$
gives purifications of $A,R$ with real overlap $1-a^2/2$. The pure-state
trace formula and partial-trace contraction, as in (976.18), give
$\mathfrak e^2\le4a^2-a^4$. Since $4u-u^2$ increases on $[0,2]$,

$$
\mathfrak e^2\le8\Delta-4\Delta^2\le6\Delta.
$$

Theorem 978.1's exact simultaneous regularization passes (979.14) to singular
data; the purification estimate then applies directly at the limit. All
boundary equalities in (979.13) and $\Delta=0$ are included. $\square$

The continuous reciprocal interpolation, the $\gamma$ improvement and the
$C=V-U$ remainder argument are reconstructed from the supplied
`petz-all-spectrum-owner-proof.txt`. The exact finite rows, mixed-source weights
and common-contraction trace budget are inherited from §978, whose research
flight is `6b1816c51895e85dc8cc8ed6`; its simultaneous support regularization is
due to the Theory owner. GPT Pro separately checked the concavity, common dilation in Loewner order, and the off-diagonal Gram improvement. An independent Codex CLI calculation gave a separate finite coefficient-six sector. The present deductions are repo-derived ordinary proofs.

The coefficients above are upper bounds; neither attainment nor optimality is
asserted. The three finite-six regions leave this argument's remaining range
$0<\gamma<1/4$, $169\gamma^2/7776<\Delta<1/2$. The product-source condition is a
restriction on physical inputs, so these results do not settle the original
[Question 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources)
asserting $C(2)=6$ for general supported inputs and all finite CPTP maps with
output reference rank two. That general question remains open here; the
asymptotic bound does not claim a sequence attaining six. No Lean/kernel or
frozen-status claim is made.

## 追加锚（本行以下为增补区）

## 980. Finite six for every retained-qubit product source

This append extends §§978–979 at immutable Theory revision
`ae912559a7a808f56e0dc03987463bad9c9728a0`.
Use ordinary traces, natural logarithms and the full trace norm.
The argument retains the exact finite energy and one common Hermitian
contraction. A reciprocal transform of the row coefficient supplies the
new source budget.

**Theorem 980.1 (Finite product-source coefficient six).**
Let $H=\mathbb C^2$, let $Q>0$ be a density on $H$, and let
$\tau\succeq0$ be a density on any finite-dimensional environment $E$.
Let $P\succeq0$ be any density on $H$. Let $B\succeq0$ be a joint
density with actual retained marginal $\operatorname{Tr}_E B=Q$.
Define

$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1,\\
0<q_1\le q_2,\quad q_1+q_2=1,\quad
x=\tfrac12\log(q_2/q_1),\quad
\gamma=\frac{x}{\sinh x},\quad K=\frac2{1+\gamma},
\end{gathered}
\tag{980.1}
$$

where $\gamma=1$ at $q_1=q_2$. Relative entropy uses its usual support
convention. Then $\mathfrak e^2\le6\Delta$. More precisely,

$$
\begin{aligned}
0<\gamma<\tfrac13&\quad\Longrightarrow\quad
\mathfrak e^2\le
\left(6-\frac{4\gamma}{9}+\frac{q_1}{3q_2}\right)\Delta
\le\left(6-\frac\gamma9\right)\Delta,\\
\gamma\ge\tfrac13&\quad\Longrightarrow\quad
\mathfrak e^2\le\frac8{1+\gamma}\Delta\le6\Delta.
\end{aligned}
\tag{980.2}
$$

These bounds include singular $B,\tau$, mixed or singular complex $P$,
and zero loss. Every finite environmental dimension and spectrum is
allowed. The source environment may differ from
$\sigma=\operatorname{Tr}_H B$. Taking $\sigma=\tau$ prescribes both
actual marginals. The assertion holds at every finite displacement.

*Proof.* First assume $B,\tau>0$ and $q_1<q_2$.
Resolve $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$,
$\tau=\sum_l\tau_l|l\rangle\langle l|$ and
$B=\sum_y\lambda_y|v_y\rangle\langle v_y|$.
Retain every orthonormal label at repeated eigenvalues. Define the
rectangular source and returned amplitudes columnwise.

$$
\begin{gathered}
U_{\alpha,l}=\sqrt{p_\alpha\tau_l}\,\psi_\alpha\otimes|l\rangle,
\qquad
V_{\alpha,l}=\sqrt{p_\alpha}\sqrt B
 (Q^{-1/2}\psi_\alpha\otimes|l\rangle),\\
C=V-U,\qquad W=U+V,\qquad
UU^\dagger=A,\quad VV^\dagger=R,\quad
\|U\|_2^2=\|V\|_2^2=1.
\end{gathered}
\tag{980.3}
$$

The actual marginal gives the returned normalization
$\|V\|_2^2=\operatorname{Tr}[B(Q^{-1/2}PQ^{-1/2}\otimes I_E)]
=\operatorname{Tr}P=1$.

Set $X=B-D$. Product logarithms and the second-order resolvent identity
give the exact finite energy

$$
\Delta=\int_0^\infty\operatorname{Tr}
A(s+D)^{-1}X(s+B)^{-1}X(s+D)^{-1}\,ds.
\tag{980.4}
$$

Indeed, the logarithm expansion has this quadratic term and the linear
term $-\int_0^\infty\operatorname{Tr}A(s+D)^{-1}X(s+D)^{-1}\,ds$.
On environment label $l$, substitute $s=\tau_l u$ in the latter integral.
The remaining retained expression contains
$\sum_lX_{ll}=\operatorname{Tr}_E X=0$, so its integral vanishes.
This uses the integrated marginal identity.

For each row $(y,\alpha,l)$, put

$$
\begin{gathered}
a_l=\sqrt{q_1\tau_l},\qquad b_l=\sqrt{q_2\tau_l},\qquad
Y_y=\sqrt{\lambda_y},\qquad
z_i=X((\Pi_i\psi_\alpha)\otimes|l\rangle),\\
u=\frac{\langle v_y,z_1\rangle}{a_l(Y_y+a_l)},\qquad
v=\frac{\langle v_y,z_2\rangle}{b_l(Y_y+b_l)},\qquad
r=a_l/Y_y,\quad t=b_l/Y_y,\\
h_s(w)=\frac{s}{w+s},\qquad
\mathcal H=L^2((0,\infty),dw/(1+w)),\\
E_{y,\alpha,l}=|u|^2+|v|^2+2\gamma\operatorname{Re}(\bar u v)
                  +2\|u h_r+v h_t\|_{\mathcal H}^2.
\end{gathered}
\tag{980.5}
$$

Here $\Pi_i$ are the retained eigenprojections. The mixed Sylvester
identity $\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=X$
gives the amplitude reading in (980.6). To verify the energy in (980.5),
use the physical eigenbasis of $B$ for the middle resolvent in (980.4).
Writing $X_i=\langle v_y,z_i\rangle$ and suppressing $y,l$, one obtains the
row contribution before its weight $p_\alpha\tau_l$ as

$$
\int_0^\infty\frac{1}{s+Y^2}
 \left|\frac{X_1}{s+a^2}+\frac{X_2}{s+b^2}\right|^2 ds.
$$

Substitute $s=Y^2 w$ and the definitions of $u,v$. With
$L(x)=\log(x)/(x-1)$, continuously extended at $1$, put

$$
F(x,y)=\int_0^\infty \frac{dw}{(1+w)(w+x)(w+y)}
      =\frac{L(x)-L(y)}{y-x}.
$$

The coefficient of $2\operatorname{Re}(\bar u v)$ is
$rt(1+r)(1+t)F(r^2,t^2)$. Since $L(x^2)=2L(x)/(1+x)$, subtraction gives

$$
(1+r)(1+t)F(r^2,t^2)-2F(r,t)
=\frac{2[(1-r)L(r)+(t-1)L(t)]}{t^2-r^2}
=\frac{2\log(t/r)}{t^2-r^2}.
$$

Multiplying by $rt$ gives $\gamma+2J(r,t)$ because
$J(r,t)=rt F(r,t)$. The coincident-pole limit yields the two diagonal
entries $1+2I(r)$ and $1+2I(t)$. This proves the energy identity for
arbitrary positive $B$ and gives the two readings from (978.3)–(978.4).

$$
C_{y,\alpha,l}=\sqrt{p_\alpha\tau_l}(u+v),\qquad
\Delta=\sum_{y,\alpha,l}p_\alpha\tau_l E_{y,\alpha,l}.
\tag{980.6}
$$

Both expressions use the single weight $p_\alpha\tau_l$.
They hold for complex $u,v$ at the actual finite $B$.
Define

$$
\begin{gathered}
I(t)=\|h_t\|_{\mathcal H}^2
=\frac{t}{1-t}+\frac{t^2\log t}{(1-t)^2},\qquad I(1)=\tfrac12,\\
J(r,t)=\langle h_r,h_t\rangle_{\mathcal H},\qquad
G_{y,l}=\begin{pmatrix}
1+2I(r)&\gamma+2J(r,t)\\
\gamma+2J(r,t)&1+2I(t)
\end{pmatrix},\\
k_{y,l}=(1,1)G_{y,l}^{-1}(1,1)^{\mathsf T},\qquad
|u+v|^2\le k_{y,l}E_{y,\alpha,l},\qquad
0<k_{y,l}\le K\le2.
\end{gathered}
\tag{980.7}
$$

The bare Gram has eigenvalues $1+\gamma$ and $1-\gamma$, so $G_{y,l}>0$
and its inverse gives this Cauchy–Schwarz bound.

Fix one Hermitian contraction $T$ on $H\otimes E$. Hermiticity cancels
the real cross terms in $C^\dagger TW$. Weighted Cauchy–Schwarz and
(980.6)–(980.7) give

$$
\begin{aligned}
\operatorname{Tr}T(R-A)&=\operatorname{Re}\operatorname{Tr}C^\dagger TW,\\
|\operatorname{Tr}T(R-A)|^2&\le\Delta D_T,\qquad
D_T=\sum_{y,\alpha,l}k_{y,l}|(TW)_{y,\alpha,l}|^2.
\end{aligned}
\tag{980.8}
$$

The same $T$ acts on every row and source column. For $\gamma\ge1/3$,
(980.7) gives $\|C\|_2^2\le K\Delta$. Schatten Hölder and (980.3) give
$\mathfrak e\le(\|U\|_2+\|V\|_2)\|C\|_2=2\|C\|_2$.
This proves the second line of (980.2).

Assume henceforth $0<\gamma<1/3$. Put
$\eta=\sqrt{q_1/q_2}$ and $z=\lambda_y/(q_2\tau_l)$, so
$t=z^{-1/2}$ and $r=\eta t$. We reuse the exact cutoff facts from
(979.5)–(979.7) and the small-$z$ argument preceding (979.10):

$$
\begin{aligned}
z\ge\tfrac19&\quad\Longrightarrow\quad
k\le1+f(z)-\frac{4\gamma}{9},\\
z\le\tfrac19&\quad\Longrightarrow\quad
k<\frac75-\frac{4\gamma}{9},\qquad
f(z)=\frac1{1+2I(z^{-1/2})}.
\end{aligned}
\tag{980.9}
$$

Here is their precise input. Monotonicity of $x/\sinh x$ and
$128\log2/255>256/765>1/3$ give $\eta<1/16$.
For $z\ge1/9$, $t\le3$, $r<3/16$ and

$$
J(r,t)\le J(3/16,3)
=\frac15\left[\frac{16}{13}\log(16/3)-\frac12\log3\right]
<\frac{207}{650}<\frac13.
$$

The exact logarithm certificates in §979 give $3/4<I(3)<1$.
Thus $G=\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ has
$a,b\ge1$, $\gamma\le c<1$ and $b<3$.
Lowering $a$ to $1$ and then $c$ to $\gamma$ increases
$k=(a+b-2c)/(ab-c^2)$, by the derivatives displayed in §979.
Equation (979.7) then gives $k\le1+1/b-4\gamma/9$, the first line
of (980.9). For $z\le1/9$, simultaneous pole scaling increases the
debt Gram, using the measure $d\,dw/(1+dw)$ at scale $d\ge1$.
Hence $k(z)\le k(1/9)$. At the cutoff, $I(3)>3/4$ gives
$f(1/9)<2/5$, proving the second line.

For $0\le a<3$, define $j(a)=a/(3-a)$. The needed transform is

$$
\Phi(z)=j(1+f(z))
=\frac12+\frac{3/2}{1+4I(z^{-1/2})}.
\tag{980.10}
$$

We prove its concavity. Write

$$
g(z)=1+4I(z^{-1/2})
=1+4\int_0^\infty\frac{H_w(z)}{1+w}\,dw,
\qquad H_w(z)=(1+w\sqrt z)^{-2}.
$$

Each reciprocal $1/H_w=1+2w\sqrt z+w^2z$ is concave. Therefore
$H_w''\ge2(H_w')^2/H_w$. View the constant $1$ in $g$ as an extra
atom, with value $1$ and zero derivatives. Let $\mu$ assign mass $1$
to that atom and density $4/(1+w)$ to $w>0$. Integration and weighted
Cauchy–Schwarz give

$$
g''\ge2\int\frac{(H')^2}{H}\,d\mu
\ge\frac{2(g')^2}{g},\qquad
(1/g)''=\frac{2(g')^2-gg''}{g^3}\le0.
\tag{980.11}
$$

On compact positive $z$ intervals, $H_w$ and its first two derivatives
are $O(w^{-2})$ at infinity and bounded near $w=0$. These bounds
justify both differentiations under the integral with weight $(1+w)^{-1}$.
Thus $\Phi$ is concave. The values $I(1)=1/2$ and
$I'(1)=2\int_0^\infty w(1+w)^{-4}\,dw=1/3$ give

$$
\Phi(1)=1,\qquad \Phi'(1)=\tfrac19,\qquad
\Phi(z)\le\frac89+\frac z9\quad(z>0).
\tag{980.12}
$$

Since $j'(a)=3/(3-a)^2\ge1/3$ for $0\le a<3$, the first line
of (980.9) yields $j(k)\le\Phi(z)-4\gamma/27$ when $z\ge1/9$.
For $z\le1/9$, its second line yields
$j(k)<j(7/5)-4\gamma/27=7/8-4\gamma/27$.
As $7/8<8/9$, every row therefore satisfies

$$
\frac{k_{y,l}}{3-k_{y,l}}
\le\frac89-\frac{4\gamma}{27}
       +\frac{\lambda_y}{9q_2\tau_l}.
\tag{980.13}
$$

For complex scalars $\xi,\zeta$ and $0\le k<3$, the exact square identity is

$$
\frac{3k}{3-k}|\xi|^2+3|\zeta|^2-k|\xi+\zeta|^2
=\left|\frac{k\xi-(3-k)\zeta}{\sqrt{3-k}}\right|^2\ge0.
\tag{980.14}
$$

Apply it row by row to $\xi=(TU)_{y,\alpha,l}$ and
$\zeta=(TV)_{y,\alpha,l}$. Keep the same contraction $T$. Equations
(980.3) and (980.8) give

$$
D_T\le3J_U+3\|TV\|_2^2\le3J_U+3,\qquad
J_U=\sum_{y,\alpha,l}\frac{k_{y,l}}{3-k_{y,l}}
                   |(TU)_{y,\alpha,l}|^2.
\tag{980.15}
$$

Set $c_0=8/9-4\gamma/27>0$. Summing (980.13) with the source
columns gives

$$
\begin{aligned}
J_U&\le c_0\operatorname{Tr}(AT^2)
 +\frac1{9q_2}\sum_{y,\alpha,l}\lambda_y p_\alpha
   |\langle v_y,T(\psi_\alpha\otimes|l\rangle)\rangle|^2\\
&=c_0\operatorname{Tr}(AT^2)
 +\frac{\operatorname{Tr}[BT(P\otimes I_E)T]}{9q_2}\\
&\le\frac89-\frac{4\gamma}{27}+\frac1{9q_2}
=1-\frac{4\gamma}{27}+\frac{q_1}{9q_2}.
\end{aligned}
\tag{980.16}
$$

The source weight $\tau_l$ cancels the denominator $\tau_l$ in
(980.13). The resulting trace uses every environmental label.
The last bound uses $P\preceq I$, $T(P\otimes I_E)T\preceq T^2\preceq I$
and $\operatorname{Tr}A=\operatorname{Tr}B=1$.
Equations (980.15)–(980.16) imply

$$
D_T\le6-\frac{4\gamma}{9}+\frac{q_1}{3q_2}
\le6-\frac\gamma9.
\tag{980.17}
$$

Indeed $q_1/q_2=e^{-2x}\le e^{-x}\le x/\sinh x=\gamma$,
where the last comparison is $1-e^{-2x}\le2x$.
Trace-norm duality over Hermitian contractions in (980.8) now proves
the first line of (980.2), including zero loss.

At $q_1=q_2$, combine the identical input poles as in §978.
Then $E=(1+2I(r))|u+v|^2$ and $K=1$.
The bare bound above gives $\mathfrak e^2\le4\Delta$.
Zero eigenvalues of $P$ carry zero source weight throughout.
Every complex phase remains in the Hermitian forms and square identity.

For general finite-loss $B,\tau$, use the support regularization from
Theorem 978.1, also used in §979. Let $\sigma=\operatorname{Tr}_H B$.
Positivity supports $B$ on $H\otimes\operatorname{supp}\sigma$.
Finite loss gives $\operatorname{supp}(P\otimes\tau)\subseteq
\operatorname{supp}B$, hence $\operatorname{supp}\tau\subseteq
\operatorname{supp}\sigma$. On this environmental support put

$$
\tau_\varepsilon=(1-\varepsilon)\tau+\varepsilon\sigma,\qquad
B_\varepsilon=(1-\varepsilon)B+\varepsilon(Q\otimes\sigma),\qquad
A_\varepsilon=P\otimes\tau_\varepsilon.
\tag{980.18}
$$

For $0<\varepsilon<1$, both $\tau_\varepsilon$ and $B_\varepsilon$
are faithful there. The actual marginals of $B_\varepsilon$ stay
$Q,\sigma$. If $\sigma=\tau$, the source environment stays fixed too.
Joint convexity and
$D(P\otimes\sigma\Vert Q\otimes\sigma)=D(P\Vert Q)$ give
$0\le\Delta_\varepsilon\le(1-\varepsilon)\Delta$.
Joint lower semicontinuity gives
$\Delta\le\liminf_{\varepsilon\downarrow0}\Delta_\varepsilon$.
Thus $\Delta_\varepsilon\to\Delta$. Square-root continuity gives
$R_\varepsilon\to R$, and $A_\varepsilon\to A$.
The coefficients depend only on the fixed $Q$. Passing to the limit
proves (980.2) for all the stated supports. $\square$

**Corollary 980.2 (Source-eigenvalue refinement).**
Under Theorem 980.1, set $p_{\max}=\lambda_{\max}(P)$. If $0<\gamma<1/3$,
then

$$
\mathfrak e^2\le
\left[6-\frac{4\gamma}{9}
       +\frac{p_{\max}/q_2-1}{3}\right]\Delta.
\tag{980.19}
$$

For full-rank $P$, this lowers the first coefficient in (980.2) by
$(1-p_{\max})/(3q_2)>0$.

*Proof.* The same Hermitian contraction satisfies
$T(P\otimes I_E)T\preceq p_{\max}T^2\preceq p_{\max}I$.
Hence $\operatorname{Tr}[BT(P\otimes I_E)T]\le p_{\max}$.
Keeping this value in (980.16) gives
$J_U\le8/9-4\gamma/27+p_{\max}/(9q_2)$.
Equation (980.15) yields
$D_T\le17/3-4\gamma/9+p_{\max}/(3q_2)$, which equals the coefficient
in (980.19). Apply (980.8) and trace-norm duality.
Regularization (980.18) fixes $P,Q$ and passes this bound to singular
data. Subtracting this coefficient from the first one in (980.2) gives
$(1-p_{\max})/(3q_2)$. $\square$

This proves the finite coefficient-six upper bound for the product-source
part of [Question 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources).
It covers the remaining range identified after §979,
$0<\gamma<1/4$ and $169\gamma^2/7776<\Delta<1/2$.
**Corollary 980.3 (Sharp finite product-source constant).**
The supremum of $\mathfrak e^2/\Delta$ over the product sources of
Theorem 980.1 with $\Delta>0$ is exactly $6$. This is already the
supremum for faithful $P,B$ and $E=\mathbb C^2$.

*Proof.* Theorem 980.1 gives the upper bound. Proposition 944.6 of
[Continuation XIII §944](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#944-a-sharp-two-pole-row-theorem-and-finite-loss-ordinary-petz-recovery)
provides a sequence with $A=P\otimes I_2/2$, faithful physical $B$,
and exactly $\operatorname{Tr}_E B=Q$. Its retained spectrum collapses
along strictly positive references, with positive finite loss at every
point. Equation (944.23) gives $\mathfrak e^2/\Delta\to6$. The
faithful-source approximation at the end of Proposition 944.6 keeps
the product structure and the same reference marginal and ratio limit.
Thus the same lower bound applies to both classes. $\square$

These statements give the lower bound $C(2)\ge6$ for the
[general Question 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources).
The bound $C(2)\le6$ for arbitrary supported joint sources and all
finite CPTP maps with output reference rank two remains open. The
source factor $\tau_l$ in (980.16) is specific to product sources.

The independent Codex CLI worker in research attempt
`6b18297cc4a5d40eded14cc6/attempt-1` derived the complete argument in
`finite-six-proof.txt`. Its SHA-256 is
`1e4adada156addb5d98080e306f9c719fd5e7f7830d290aff95b6b7694238570`.
The exact replay `verify_finite_six.py` has SHA-256
`1a70ff5c9dc6e5801f9c0cf5abf4326c9c86c59ad89a7305f2b48dbaaa196f31`.
The finite energy, source columns and common-contraction identity come
from §978. The cutoff estimates come from §979 as identified above.
The support regularization is the Theory owner's argument in §978.
The worker derived the transformed reciprocal budget (980.10)–(980.17).
The manuscript editor checked and transcribed that deduction,
verified Corollary 980.2 by the same trace bound, and paired the bound
with Proposition 944.6 for Corollary 980.3.

These are repo-derived ordinary proofs. Running the supplied replay
with SymPy 1.14.0 passed all 28 exact symbolic and rational checks.
They cover the inverse Gram algebra, reciprocal differential identities,
tangent values, complex square identity and rational cutoff constants.
An additional exact symbolic check verified the refined coefficient and
its improvement. The integral, trace and support arguments appear above.

## 追加锚（本行以下为增补区）

## 981. Sharp four in the two-marginal collapse window and collective decoder separation

This append uses Theory revision
`4b076e62638806427e76296759b81d5bb6be1a1b`.
Use natural logarithms, ordinary traces and the full trace norm.
Both actual marginals are prescribed throughout. The finite estimate
below uses the row energy of §980 and requires no relative-order band.

**Theorem 981.1 (Finite two-marginal collapse bound).**
Let $H=\mathbb C^2$, let $E$ be any finite-dimensional environment,
and let $Q>0$, $P\succeq0$ and $\tau\succeq0$ be densities on their
respective spaces. Let $B\succeq0$ be a joint density satisfying

$$
\begin{gathered}
\operatorname{Tr}_E B=Q,\qquad \operatorname{Tr}_H B=\tau,\\
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1,\\
0<q_L<q_H,\quad q_L+q_H=1,\qquad
x=\tfrac12\log(q_H/q_L),\quad \gamma=x/\sinh x,\quad
p_H=\operatorname{Tr}(P\Pi_H).
\end{gathered}
\tag{981.1}
$$

Here $q_L,q_H$ are the eigenvalues of $Q$, with eigenprojections
$\Pi_L,\Pi_H$. Set

$$
\Lambda=\left[
 \sqrt{\frac{\Delta}{1-\gamma^2}}
 +\sqrt{\frac{3p_Hq_L}{q_H}}\right]^2.
\tag{981.2}
$$

Then $\mathfrak e^2\le\min\{6\Delta,4\Lambda\}$. In particular,
for $\Delta>0$,

$$
\frac{\mathfrak e^2}{\Delta}
\le\min\left\{6,
4\left[(1-\gamma^2)^{-1/2}
 +\sqrt{\frac{3p_Hq_L}{q_H\Delta}}\right]^2\right\}.
\tag{981.3}
$$

Thus every sequence with $q_L\to0$, $\Delta>0$ and
$q_L/\Delta\to0$ satisfies
$\limsup\mathfrak e^2/\Delta\le4$.
The bound is uniform in environmental dimension and spectrum and in
source rank. It allows singular $B,\tau$ and arbitrary mixed, complex
Hermitian, noncommuting $P$. At $\Delta=0$, Theorem 980.1 gives $R=A$.

*Proof.* First restrict to $\operatorname{supp}\tau$ and assume $B>0$
there. Write $Y=\sqrt B$ in retained low/high blocks and put
$b=\|Y_{LH}\|_2^2$. Since $B=Y^2$ and both marginals are actual,

$$
\begin{gathered}
0\le b\le\operatorname{Tr}B_{LL}=q_L,\qquad
Y_{HH}^2=B_{HH}-Y_{HL}Y_{LH}\preceq B_{HH}
=\tau-B_{LL}\preceq\tau,\\
0\preceq Y_{HH}\preceq\sqrt\tau,\qquad
\operatorname{Tr}(Y_{HH}\sqrt\tau)
\ge\operatorname{Tr}Y_{HH}^2=q_H-b.
\end{gathered}
\tag{981.4}
$$

The square-root order follows from operator monotonicity. The trace
comparison uses positivity of both factors in
$\operatorname{Tr}[Y_{HH}(\sqrt\tau-Y_{HH})]$ and needs no commutativity.
With projections tensored by $I_E$, define
$K=(Y-\sqrt D)\Pi_H$. Its exact norm expansion gives

$$
\begin{aligned}
\|K\|_2^2
 &=2q_H-2\sqrt{q_H}\operatorname{Tr}(Y_{HH}\sqrt\tau)\\
 &\le2q_H(1-\sqrt{q_H})+2\sqrt{q_H}\,b
 \le3q_L.
\end{aligned}
\tag{981.5}
$$

Indeed $2q_H/(1+\sqrt{q_H})\le1$ and $\sqrt{q_H}\le1$.

Resolve $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle
\langle\psi_\alpha|$ and
$\tau=\sum_l\tau_l|l\rangle\langle l|$ on its support.
Use the actual amplitudes from (980.3):

$$
\begin{gathered}
U_{\alpha,l}=\sqrt{p_\alpha\tau_l}\,\psi_\alpha\otimes|l\rangle,
\qquad
V_{\alpha,l}=\sqrt{p_\alpha}\sqrt B
 (Q^{-1/2}\psi_\alpha\otimes|l\rangle),\\
UU^\dagger=A,\quad VV^\dagger=R,\qquad
\|U\|_2^2=\|V\|_2^2=1,\\
\|V\|_2^2
=\operatorname{Tr}[B(Q^{-1/2}PQ^{-1/2}\otimes I_E)]
=\operatorname{Tr}P=1.
\end{gathered}
\tag{981.6}
$$

Split $C=V-U=C_L+C_H$ by inserting $\Pi_L,\Pi_H$ before the
square-root displacement. Explicitly,

$$
(C_i)_{\alpha,l}
=\sqrt{p_\alpha}(\sqrt B-\sqrt D)
 (q_i^{-1/2}\Pi_i\psi_\alpha\otimes|l\rangle).
\tag{981.7}
$$

Since $\Pi_H$ has rank one, summing over the complete environmental
basis and all source columns yields

$$
\|C_H\|_2^2=\frac{p_H}{q_H}\|K\|_2^2
\le\frac{3p_Hq_L}{q_H}.
\tag{981.8}
$$

For each physical row of (980.5)–(980.6), the low-column reading is
$\sqrt{p_\alpha\tau_l}\,u$ and its exact energy satisfies

$$
E_{y,\alpha,l}
\ge |u|^2+|v|^2+2\gamma\operatorname{Re}(\bar u v)
=|v+\gamma u|^2+(1-\gamma^2)|u|^2.
\tag{981.9}
$$

Summing with the same weights $p_\alpha\tau_l$ gives
$\|C_L\|_2^2\le\Delta/(1-\gamma^2)$. Hence
$\|C\|_2^2\le\Lambda$. Schatten Hölder and (981.6) give
$\mathfrak e\le(\|U\|_2+\|V\|_2)\|C\|_2=2\|C\|_2$.
Combine this with Theorem 980.1 to obtain (981.3).
No phase or source-purity restriction entered these inequalities.

For singular data, positivity and the second marginal support $B$ on
$H\otimes\operatorname{supp}\tau$. There replace
$B$ by $B_\varepsilon=(1-\varepsilon)B+\varepsilon D$.
Both actual marginals stay $Q,\tau$, and $A$ stays fixed.
The argument of (980.18) gives
$0\le\Delta_\varepsilon\le(1-\varepsilon)\Delta$ and
$\Delta_\varepsilon\to\Delta$. Choose the same environmental and
source column bases throughout. Square-root continuity then gives
$V_\varepsilon\to V$ and $(C_i)_\varepsilon\to C_i$, so the
amplitude and trace bounds pass to the limit. Zero source eigenvalues
carry zero weight. Finally $q_L\to0$ implies $\gamma\to0$ and
$q_H\to1$, proving the asserted upper limit. $\square$

**Proposition 981.2 (A normalized two-flag family attains four).**
Take $E=\mathbb C^2$, $0<t\le1/2$, and initially $0<\delta\le1/2$.
In an orthonormal environmental flag basis put

$$
\begin{gathered}
Q=\frac{\operatorname{diag}(\delta,1)}{1+\delta},\qquad
\tau=I_2/2,\qquad P=|L\rangle\langle L|,\\
M_\pm=\begin{pmatrix}\delta&\pm t\sqrt\delta\\
                         \pm t\sqrt\delta&1\end{pmatrix},\qquad
B=\frac{M_+\oplus M_-}{2(1+\delta)},\qquad
A=\tfrac12(P\oplus P),\\
d_{t,\delta}=1+\delta+2\sqrt{\delta(1-t^2)},\qquad
\kappa_{t,\delta}=t^2/d_{t,\delta}.
\end{gathered}
\tag{981.10}
$$

These are physical states with both actual marginals in (981.1).
The ordinary return and its full trace error are exactly

$$
\begin{gathered}
R=\tfrac12\bigl(|v_+\rangle\langle v_+|
                    \oplus|v_-\rangle\langle v_-|\bigr),\qquad
v_\pm=\frac{\sqrt{M_\pm}|L\rangle}{\sqrt\delta}
=\frac{(\sqrt\delta+\sqrt{1-t^2},\ \pm t)^{\mathsf T}}
       {\sqrt{d_{t,\delta}}},\\
\|v_\pm\|=1,\qquad
\mathfrak e=2\sqrt{\kappa_{t,\delta}},\qquad
\Delta=\log\delta-\langle L,\log M_+\,L\rangle.
\end{gathered}
\tag{981.11}
$$

Along $\delta=t^4$ and $t\downarrow0$,

$$
\Delta/t^2\to1,\qquad q_L/\Delta\to0,\qquad
\mathfrak e^2/\Delta\to4.
\tag{981.12}
$$

*Proof.* The determinants $\delta(1-t^2)>0$ make both blocks faithful.
Their sum is $2\operatorname{diag}(\delta,1)$ and their traces are
both $1+\delta$. Thus $\operatorname{Tr}_E B=Q$,
$\operatorname{Tr}_H B=I_2/2$ and $\operatorname{Tr}B=1$ exactly.
The Petz factors cancel to give the vectors in (981.11);
the low diagonal entry of $M_\pm$ gives their unit norms.
Cayley–Hamilton gives

$$
\sqrt{M_\pm}
=\frac{M_\pm+\sqrt{\delta(1-t^2)}I_2}{\sqrt{d_{t,\delta}}}.
\tag{981.13}
$$

In each flag, $|\langle L,v_\pm\rangle|^2=1-\kappa_{t,\delta}$.
The pure-state trace formula and direct-sum norm addition give the
stated $\mathfrak e$. For the entropy, the factors $2(1+\delta)$
in $B$ cancel against the source and retained normalizations.
The two signs are unitarily equivalent by a unitary fixing $|L\rangle$,
which proves the exact loss formula in (981.11).

Let $\lambda_+$ be the larger eigenvalue of $M_+$, let $\lambda_-$
be the smaller one, and let $w$ be the squared low-coordinate weight
of its larger-eigenvalue eigenvector. The characteristic equation gives

$$
\begin{gathered}
1\le\lambda_+\le1+\delta,\qquad
\lambda_+-1=\frac{\delta t^2}{\lambda_+-\delta},\qquad
\lambda_-=\frac{\delta(1-t^2)}{\lambda_+},\\
w=\frac{\delta t^2}{\delta t^2+(\lambda_+-\delta)^2}
\le4\delta t^2,\\
\Delta=-\log(1-t^2)+\log\lambda_+
             -w\log(\lambda_+/\lambda_-)\\
\hphantom{\Delta}
=-\log(1-t^2)+O\bigl(\delta t^2(1+|\log\delta|)\bigr).
\end{gathered}
\tag{981.14}
$$

The error constant is absolute on the stated parameter range:
$\lambda_+-\delta\ge1/2$ gives
$0\le\log\lambda_+\le2\delta t^2$, while
$\log(\lambda_+/\lambda_-)
=2\log\lambda_+-\log\delta-\log(1-t^2)
\le C+|\log\delta|$ for an absolute $C$.
Putting $\delta=t^4$ proves $\Delta/t^2\to1$, hence positive finite
loss for all sufficiently small $t$. Also $d_{t,t^4}\to1$ and
$q_L=t^4/(1+t^4)$, proving (981.12).
At each finite instance, continuity permits a faithful approximation
$P_\varepsilon=(1-\varepsilon)P+\varepsilon I_2/2$;
choosing $\varepsilon$ sufficiently small along the sequence preserves
all three limits and both actual marginals. $\square$

**Theorem 981.3 (Sharp tensor modulus for ordinary return).**
Under Theorem 981.1, every positive integer $N$ satisfies

$$
\|A^{\otimes N}-R^{\otimes N}\|_1
\le2\sqrt{1-(1-\Lambda/2)_+^{\,2N}},
\qquad (s)_+=\max\{s,0\}.
\tag{981.15}
$$

If $0<\Delta\to0$, $q_L=o(\Delta)$ and $N\Delta\to\ell\in[0,\infty)$,
then

$$
\limsup\|A^{\otimes N}-R^{\otimes N}\|_1
\le2\sqrt{1-e^{-\ell}}.
\tag{981.16}
$$

The family (981.10) with $\delta=t^4$ attains this limit. In fact its
ordinary-return error is exactly

$$
\|A^{\otimes N}-R^{\otimes N}\|_1
=2\sqrt{1-(1-\kappa_{t,\delta})^N}.
\tag{981.17}
$$

*Proof.* Vectorize the normalized amplitudes $U,V$ of (981.6).
They purify $A,R$ and have overlap $z=\operatorname{Tr}(U^\dagger V)$.
The actual displacement satisfies

$$
\operatorname{Re}z=1-\tfrac12\|V-U\|_2^2
\ge1-\Lambda/2,\qquad |z|\ge(1-\Lambda/2)_+.
\tag{981.18}
$$

Tensor the purifications, apply the pure-state trace formula with
$|z|^{2N}$, and contract by partial trace. This proves (981.15),
including complex overlaps and singular physical states.
Moreover

$$
\Lambda/\Delta
=\left[(1-\gamma^2)^{-1/2}
 +\sqrt{3p_Hq_L/(q_H\Delta)}\right]^2\longrightarrow1.
\tag{981.19}
$$

This convergence is uniform over variable $P,\tau,E$ because $p_H\le1$.
Thus $(1-\Lambda/2)^{2N}\to e^{-\ell}$, proving (981.16).
For (981.10), each flag string has the same weight $2^{-N}$ in
$A^{\otimes N}$ and $R^{\otimes N}$. Its two unit vectors have squared
overlap $(1-\kappa_{t,\delta})^N$. Summing their pure-state trace norms
proves (981.17). With $\delta=t^4$, (981.12) gives
$\kappa_{t,t^4}/\Delta\to1$, so (981.17) attains (981.16).

For common $B,Q,\tau$ and any family of source densities $P_\theta$,
the physical channel
$\mathcal R(X)=\sqrt B(Q^{-1/2}XQ^{-1/2}\otimes I_E)\sqrt B$
is one CPTP decoder, independent of $\theta$.
Its tensor power sends $P_\theta^{\otimes N}$ to
$R_\theta^{\otimes N}$, while $\mathcal R^{\otimes N}(Q^{\otimes N})
=B^{\otimes N}$. Taking the supremum of (981.15) over source labels
bounds its uniform simulation error. Partial trace gives exact forward
simulation. $\square$

**Proposition 981.4 (Actual collective reverse decoder separation).**
On the family (981.10), compare the binary original and retained
experiments

$$
\mathsf E_N=(A^{\otimes N},B^{\otimes N}),\qquad
\mathsf F_N=(P^{\otimes N},Q^{\otimes N}).
\tag{981.20}
$$

Use half trace norm for state-simulation error and define

$$
\delta_{\rm rev}(\mathsf F_N,\mathsf E_N)
=\inf_{\mathcal D\ {\rm CPTP}}\max_{\theta\in\{0,1\}}
\tfrac12\|\mathcal D(\sigma_\theta)-\rho_\theta\|_1,
\tag{981.21}
$$

where $\rho_0=A^{\otimes N}$, $\rho_1=B^{\otimes N}$ and
$\sigma_0=P^{\otimes N}$, $\sigma_1=Q^{\otimes N}$.
Forward deficiency is zero. The optimized reverse deficiency obeys

$$
0\le\delta_{\rm rev}(\mathsf F_N,\mathsf E_N)\le q_L^N,
\tag{981.22}
$$

whereas the exact maximum error of the tensor ordinary Petz decoder is

$$
\varepsilon_{{\rm Petz},N}
=\sqrt{1-(1-\kappa_{t,\delta})^N}.
\tag{981.23}
$$

Hence along $\delta=t^4$, $t\downarrow0$ and
$N\Delta\to\ell\in(0,\infty)$, the optimized reverse deficiency tends
to zero, while the ordinary decoder error tends to
$\sqrt{1-e^{-\ell}}>0$.
For every prior $\pi$ and binary zero-one Bayes risks,

$$
0\le r^*_{\mathsf F_N}(\pi)-r^*_{\mathsf E_N}(\pi)\le q_L^N.
\tag{981.24}
$$

*Proof.* Partial trace sends the two original states exactly to their
retained states. On the retained tensor space let $F=P^{\otimes N}$,
a projector, and use the single physical measure-and-prepare decoder

$$
\mathcal D_N(X)=\operatorname{Tr}(FX)A^{\otimes N}
 +\operatorname{Tr}((I-F)X)B^{\otimes N}.
\tag{981.25}
$$

It sends $P^{\otimes N}$ exactly to $A^{\otimes N}$. Since
$\operatorname{Tr}(FQ^{\otimes N})=q_L^N$, its other output is
$q_L^NA^{\otimes N}+(1-q_L^N)B^{\otimes N}$. Its maximum error is
exactly $q_L^N\|A^{\otimes N}-B^{\otimes N}\|_1/2\le q_L^N$.
Taking an infimum proves (981.22). By contrast the ordinary tensor
channel fixes the reference label exactly, and (981.17) gives its
source-label error, proving the equality (981.23).
Thus (981.22) is an upper bound on the optimized deficiency;
(981.23) is the exact error of a specified decoder.

Every collective binary POVM on the original tensor space pulls back
through $\mathcal D_N$ to an actual retained collective POVM.
Trace-distance contraction bounds the change in each label's outcome
probabilities by its simulation error, hence the change in prior-weighted
risk by $q_L^N$, uniformly over priors. Optimizing the POVM and using
exact forward simulation proves (981.24). Since $q_L^N\le q_L\to0$,
the experiments are asymptotically equivalent despite the positive
ordinary-decoder limit. $\square$

**Theorem 981.5 (Sharp optimized reverse deficiency and Bayes gap).**
For the flagged family of Proposition 981.2 take $delta=t^4$,
$tdownarrow0$ and $NDelta	oellin(0,infty)$. Use half trace norm
as state-simulation error. Let $arepsilon_N$ be the optimal reverse
deficiency for the two experiments $(P^{otimes N},Q^{otimes N})$ and
$(A^{otimes N},B^{otimes N})$. Let $g_N$ be the supremum over priors
of the difference between their optimal binary testing errors, in the
same order. Then, with $lambda=q_L^N$,

$$
 arepsilon_Nsim lambda(1-e^{-ell}),qquad
 g_Nsim lambda(1-e^{-ell}).
$$

*Proof.* A controlled retained sign flip on the environment flags makes
both targets products with the same uniform flag. Let the remaining
target densities be $a=|L^{otimes N}
anglelangle L^{otimes N}|$
and $b=[M_+/(1+delta)]^{otimes N}$. Appending and discarding the
common flag preserve reverse deficiency and testing errors. The
retained inputs commute. Their probabilities on the all-low event
are $1$ and $lambda$. Any channel on these inputs has effective
outputs $sigma_0$ on the source label and
$lambdasigma_0+(1-lambda)sigma_1$ on the reference label.
Measuring the all-low event and preparing the densities realizes every
such pair.

Put $D=b-lambda a$ and $mu=operatorname{Tr}D_-$. A channel with
worst error $arepsilon$ has
$|D-(1-lambda)sigma_1|_1le2(1+lambda)arepsilon$.
Since $|D|_1=1-lambda+2mu$, it follows that
$arepsilongemu/(1+lambda)$. Choosing
$sigma_0=a$ and $sigma_1=D_+/(1-lambda+mu)$ gives reference error
exactly $mu$, by orthogonality of $D_+$ and $D_-$. This decoder also
bounds the testing gap by $mu$ for every prior. At prior
$lambda/(1+lambda)$ on the source, the retained and full
Helstrom formulas give the gap $mu/(1+lambda)$, since the
retained signed difference $Q^{otimes N}-lambda P^{otimes N}$
is positive and has trace $1-lambda$. Thus both $arepsilon_N$
and $g_N$ lie in $[mu/(1+lambda),mu]$.

For $t>0$, $D$ has a single negative eigenvalue $-mu$. Indeed
the one-copy inverse low diagonal entry is $[q_L(1-t^2)]^{-1}$.
Thus $lambdalangle L^{otimes N},b^{-1}L^{otimes N}
angle
=(1-t^2)^{-N}>1$. Conjugation by $b^{-1/2}$ gives a rank-one
negative perturbation of the identity with one negative eigenvalue,
so Sylvester inertia gives the asserted count for $D$.
Its eigenvector equation gives

$$
 1=lambdalangle L^{otimes N},(b+mu I)^{-1}L^{otimes N}
angle .
$$

Let $lambda_+$ be the high eigenvalue of $M_+$ and $w$ its weight
on $L$. The smallest eigenvalue of $b$, divided by $lambda$, is
$d_N=[(1-t^2)/lambda_+]^N$, with weight $m_N=(1-w)^N$ on $L^{otimes N}$.
Writing $x=mu/lambda$ in the last display gives
$m_N/(d_N+x)le1le1/(d_N+x)$. Hence
$m_N-d_Nle xle1-d_N$. Proposition 981.2 gives
$d_N	o e^{-ell}$ and $1-m_Nle Nwle4Ndelta t^2	o0$.
As $lambda	o0$, the bounds yield both claimed limits. $square$

*Connections, scope and provenance.* Theorem 981.1 adds a finite collapse
estimate to the directional coefficient four and relative-band transfer
of [XIV §974](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIV.md#974-the-all-source-weighted-certificate-at-arbitrary-mismatched-ratios).
The coefficient-six family in
[XIII Proposition 944.6](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#944-a-sharp-two-pole-row-theorem-and-finite-loss-ordinary-petz-recovery)
has a varying environmental marginal: its flag weights are
$(1+\delta\pm t)/(2(1+\delta))$. The family (981.10) keeps the
off-diagonal flag coupling, removes the diagonal flag defect and uses
the low eigenstate as source.
The new bound excludes approaching six with both actual marginals
when $q_L\to0$ and $q_L=o(\Delta)$. It leaves the region
$\Delta=O(q_L)$ and the unrestricted finite two-marginal optimum open.
All upper statements retain the physical product-source model;
tensor sharpness concerns the fixed ordinary decoder.

The supplied notes `petz-both-marginal-large-loss-collapse-proof.txt`
and `petz-both-marginal-collective-transfer-proof.txt` provide,
respectively, the finite collapse proof and flagged example, and the
tensor transfer and optimal-deficiency asymptotics. Their SHA-256 hashes
are `c89e65354231bd524e3113960f32ca5f7af3833531d628828d0678c0796eecc2`
and `47bb445dd576677cc3922d8919b5fdad2482dca0f958c2cf4451f1938ab4b7e5`.
This section checks and transcribes those proofs using the exact
amplitudes, row energy and support regularization of §980.
The arguments use the exact amplitudes and the finite physical states. The collective spectral calculation was checked independently.

## 追加锚（本行以下为增补区）

## 982. A uniform paired-marginal gap below six at every finite displacement

This append follows §981 at Theory revision
`cb1a1dbbe5ab3fe3a1e04e74035e975b396826fe`.
Use ordinary traces, natural logarithms and the full trace norm.
The second actual marginal supplies an exact constraint on the square-root
blocks. Combined with the equality defects in the finite row calculation
of §980, it excludes every sequence approaching six, even when dimensions,
source ranks and both spectral floors vary. The sharp lower sequence is
Proposition 981.2; the unrestricted coefficient four remains open.

**Theorem 982.1 (Strict uniform finite paired-marginal gap).**
Let $H=\mathbb C^2$ and let $E$ be any finite-dimensional environment.
Let $Q>0$, $P\succeq0$ and $\tau\succeq0$ be density matrices on their
respective spaces, and let $B\succeq0$ be a joint density with both
actual marginals

$$
\begin{gathered}
\operatorname{Tr}_E B=Q,\qquad \operatorname{Tr}_H B=\tau,\\
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1.
\end{gathered}
\tag{982.1}
$$

There is one absolute constant $\varepsilon_*>0$, independent of all
these data, such that

$$
\mathfrak e^2\le(6-\varepsilon_*)\Delta.
\tag{982.2}
$$

Equivalently, the supremum over all the finite instances (982.1) with
$\Delta>0$ satisfies

$$
C_{\rm pair}:=\sup\frac{\mathfrak e^2}{\Delta},\qquad
4\le C_{\rm pair}<6.
\tag{982.3}
$$

The result includes singular $B,\tau$, singular or mixed complex
Hermitian $P$, noncommuting sources, and zero loss. It imposes no
relative-order band, lower bound on $\Delta$, spectral floor or bound
on $\dim E$. It asserts existence of a uniform gap and supplies no
numerical value of $\varepsilon_*$. It does not decide whether
$C_{\rm pair}=4$. The free-environment class of Corollary 980.3 still
has supremum six.

*Proof.* Initially restrict to $\operatorname{supp}\tau$ and assume
$B,\tau>0$ there. Write the retained eigenvalues as $0<q_L\le q_H$,
$q_L+q_H=1$, and let $\Pi_L,\Pi_H$ be their projections, tensored
with $I_E$ when acting on the joint space. The case $q_L=q_H$ has
$\mathfrak e^2\le4\Delta$ by the coincident-pole argument of §980.
In the row calculation below take $q_L<q_H$ and set

$$
x=\tfrac12\log(q_H/q_L),\qquad
\eta=\sqrt{q_L/q_H}=e^{-x},\qquad
\rho=q_L/q_H,\qquad \gamma=x/\sinh x.
\tag{982.4}
$$

*An exact inverse Sylvester estimate.* Write the positive square root
of $B$ in the physical retained basis and put

$$
\begin{gathered}
\sqrt B=\begin{pmatrix}S&K\\K^\dagger&L\end{pmatrix},\qquad
Z=\sqrt\tau,\quad S_0=\sqrt{q_L}Z,\quad L_0=\sqrt{q_H}Z,\\
E_0=S-S_0,\qquad F_0=L-L_0,\qquad k_0=\|K\|_2,\\
S^2+KK^\dagger+K^\dagger K+L^2=Z^2.
\end{gathered}
\tag{982.5}
$$

The last operator identity is exactly $\operatorname{Tr}_H B=\tau$.
All block norms are Hilbert--Schmidt norms on the same environment.
Let

$$
H_0=(L^2+KK^\dagger+K^\dagger K+E_0^2)^{1/2},\qquad
G_0=H_0-L_0.
$$

Expansion, using $S_0=\eta L_0$, gives
$H_0^2-L_0^2=-(S_0E_0+E_0S_0)$. For the Sylvester map
$\mathcal S(X)=L_0X+XL_0$, its inverse is positivity preserving:

$$
\mathcal S^{-1}(X)=\int_0^\infty e^{-tL_0}Xe^{-tL_0}\,dt,
\qquad
-\eta E_0=G_0+\mathcal S^{-1}(G_0^2).
\tag{982.6}
$$

This inverse exists since $L_0>0$ on the chosen support. Put
$X_0=\mathcal S^{-1}(G_0^2)\succeq0$. Since $G_0\succeq-L_0$,
positivity and the trace of $\mathcal S(X_0)=G_0^2$ give

$$
\operatorname{Tr}(G_0X_0)\ge-\operatorname{Tr}(L_0X_0)
=-\tfrac12\|G_0\|_2^2.
$$

Taking the Hilbert--Schmidt inner product of (982.6) with $G_0$ yields
$\|G_0\|_2^2/2\le-\eta\operatorname{Tr}(G_0E_0)
\le\eta\|G_0\|_2\|E_0\|_2$, hence
$\|G_0\|_2\le2\eta\|E_0\|_2$, also when $G_0=0$.
Moreover $H_0^2\succeq L^2$, so square-root monotonicity gives
$H_0\succeq L$. Thus

$$
\begin{aligned}
\|H_0-L\|_2^2
&\le\operatorname{Tr}(H_0^2-L^2)
=2k_0^2+\|E_0\|_2^2,\\
\|F_0\|_2
&\le(1+2\eta)\|E_0\|_2+\sqrt2\,k_0.
\end{aligned}
\tag{982.7}
$$

The first inequality follows by subtracting its left side from its
right side: the difference is $2\operatorname{Tr}[L(H_0-L)]\ge0$.
No operators in these trace comparisons need commute. In particular,
(982.7) does not use a norm bound on $\mathcal S^{-1}$ or a spectral
floor for $\tau$, and $1+2\eta\le3$ under our retained labeling.

The separate complement identity in the research proof can also be
checked directly. With $s=\sqrt{q_L}$, $c=\sqrt{q_H}$ and
$N=Z-sS-cL$, one has

$$
\begin{gathered}
(sS+cL)^2+(cS-sL)^2=S^2+L^2\preceq Z^2,\qquad N\succeq0,\\
\|E_0\|_2^2+2c^2k_0^2-\|N\|_2^2
=2c\operatorname{Tr}(LN)\ge0,\qquad N=-sE_0-cF_0.
\end{gathered}
\tag{982.8}
$$

Here $sS+cL\succeq0$, so the first line implies $sS+cL\preceq Z$.
The second line follows by expanding the traces and using (982.5).
It gives the alternative bound
$\|F_0\|_2\le((1+s)/c)\|E_0\|_2+\sqrt2k_0
\le(1+\sqrt2)\|E_0\|_2+\sqrt2k_0$.
Either estimate will obstruct the same limiting block pattern below;
we use (982.7).

*The original finite rows and one physical trace sign.* Resolve
$P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$,
$\tau=\sum_l\tau_l|l\rangle\langle l|$ and
$B=\sum_y\lambda_y|v_y\rangle\langle v_y|$.
Keep all source columns and environmental labels, including bases of
repeated eigenspaces. Use the normalized amplitudes of (980.3) and
(981.6), and the retained input splits of (981.7):

$$
\begin{gathered}
U_{\alpha,l}=\sqrt{p_\alpha\tau_l}\,\psi_\alpha\otimes|l\rangle,
\qquad
V_{\alpha,l}=\sqrt{p_\alpha}\sqrt B
 (Q^{-1/2}\psi_\alpha\otimes|l\rangle),\\
C=V-U=C_L+C_H,\qquad W=U+V,\qquad
UU^\dagger=A,\quad VV^\dagger=R,\quad
\|U\|_2=\|V\|_2=1,\\
(C_j)_{\alpha,l}=\sqrt{p_\alpha}(\sqrt B-\sqrt D)
 (q_j^{-1/2}\Pi_j\psi_\alpha\otimes|l\rangle),\quad j=L,H.
\end{gathered}
\tag{982.9}
$$

These input splits are not asserted to be orthogonal. For row
$i=(y,\alpha,l)$ put $a_l=\sqrt{q_L\tau_l}$,
$b_l=\sqrt{q_H\tau_l}$, $Y_y=\sqrt{\lambda_y}$ and $X=B-D$, and define

$$
\begin{gathered}
u_i=\frac{\langle v_y,X(\Pi_L\psi_\alpha\otimes|l\rangle)\rangle}
 {a_l(Y_y+a_l)},\qquad
v_i=\frac{\langle v_y,X(\Pi_H\psi_\alpha\otimes|l\rangle)\rangle}
 {b_l(Y_y+b_l)},\\
\xi_i=\frac{\lambda_y}{q_H\tau_l},\quad
r_i=\eta\xi_i^{-1/2},\quad t_i=\xi_i^{-1/2},\quad
h_t(w)=\frac{t}{w+t},\\
I(t)=\int_0^\infty\frac{h_t(w)^2}{1+w}\,dw
=\frac{t}{1-t}+\frac{t^2\log t}{(1-t)^2},\quad I(1)=\tfrac12,\\
J(r,t)=\int_0^\infty\frac{h_r(w)h_t(w)}{1+w}\,dw,\qquad
G_i=\begin{pmatrix}1+2I(r_i)&\gamma+2J(r_i,t_i)\\
\gamma+2J(r_i,t_i)&1+2I(t_i)\end{pmatrix},\\
\boldsymbol 1=(1,1)^{\mathsf T},\quad
k_i=\boldsymbol 1^{\mathsf T}G_i^{-1}\boldsymbol 1,\quad
G_i\succeq\begin{pmatrix}1&\gamma\\\gamma&1\end{pmatrix},\quad
0<k_i\le\frac2{1+\gamma}\le2.
\end{gathered}
\tag{982.10}
$$

The exact finite identities (980.4)--(980.7) say

$$
\begin{gathered}
\Delta=\sum_i p_\alpha\tau_l
 (\overline{u_i},\overline{v_i})G_i(u_i,v_i)^{\mathsf T},\\
(C_L)_i=\sqrt{p_\alpha\tau_l}\,u_i,\qquad
(C_H)_i=\sqrt{p_\alpha\tau_l}\,v_i.
\end{gathered}
\tag{982.11}
$$

In particular these are the finite displacement coordinates, with the
same single source weight, rather than directional replacements.
The integrated linear resolvent term vanishes by
$\operatorname{Tr}_E(B-D)=0$ as in (980.4); no rowwise sign assumption
is being made.

Choose a Hermitian unitary trace sign $T$ for $R-A$, assigning $+1$ or
$-1$ on its zero eigenspace. Then $T^2=I$ and the same $T$ acts on
every row, source column and physical output. Equation (980.8) gives

$$
\mathfrak e=\operatorname{Re}\operatorname{Tr}(C^\dagger TW),\qquad
\mathfrak e^2\le\Delta D_T,\qquad
D_T=\sum_i k_i|(TW)_i|^2
\le\frac8{1+\gamma}.
\tag{982.12}
$$

The last bound uses $\|TW\|_2\le2$ and $\|TU\|_2=\|TV\|_2=1$.

*A cutoff strictly beyond $\gamma=1/3$.* The estimate (980.2) alone
leaves a possible junction at $\gamma=1/3$. We therefore extend the
small-$\gamma$ row estimate to $\gamma_0=17/50>1/3$.
For $0<\gamma\le\gamma_0$, monotonicity of $x/\sinh x$ and

$$
\frac{\log16}{\sinh(\log16)}
=\frac{128\log2}{255}
>\frac{128}{255}\frac{56}{81}>\frac{17}{50}
$$

imply $\eta<1/16$. The bound $\log2>56/81$ uses the first two
positive terms of the series for $2\operatorname{atanh}(1/3)$.
When $\xi\ge1/9$, $t\le3$, $r<3/16$, and the exact scalar integral gives

$$
J(r,t)\le J(3/16,3)
=\frac15\left[\frac{16}{13}\log(16/3)-\frac12\log3\right]
<\frac{207}{650},\qquad \frac34<I(3)<1.
$$

For these inequalities use $\log(16/3)<17/10$ and
$1<\log3<10/9$. The upper logarithm bounds follow, respectively,
by summing the exponential series through degrees five and four;
the lower one follows from $e<3$.
Write $G=\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$.
Then $a\ge1$, $1<b<3$, and
$\gamma\le c<17/50+2(207/650)=1-3/130<1$.
For $k=(a+b-2c)/(ab-c^2)$, lowering $a$ to $1$ increases $k$:
$\partial_a k=-(b-c)^2/(ab-c^2)^2\le0$.
Along this change positive definiteness persists, since $b-c^2>0$.
At $a=1$, lowering $c$ to $\gamma$ also increases $k$, since
$\partial_c k=-2(1-c)(b-c)/(b-c^2)^2\le0$. Moreover

$$
1+\frac1b-k(1,b,\gamma)
=\frac{2\gamma-(1+1/b)\gamma^2}{b-\gamma^2}
\ge\frac{5\gamma}{4b}\ge\frac{5\gamma}{12},
$$

because $2-2\gamma\ge5/4$ on this interval. Consequently

$$
\begin{aligned}
\xi\ge\tfrac19&\quad\Longrightarrow\quad
k\le1+f(\xi)-\frac{5\gamma}{12},
\qquad f(\xi)=\frac1{1+2I(\xi^{-1/2})},\\
0<\xi<\tfrac19&\quad\Longrightarrow\quad
k<\frac75-\frac{5\gamma}{12}.
\end{aligned}
\tag{982.13}
$$

For the second line, $I(3)>3/4$ gives $f(1/9)<2/5$.
Decreasing $\xi$ from $1/9$ scales both poles up by the same $d\ge1$.
In the debt Gram substitute $w=du$; the measure becomes
$d\,du/(1+du)$, increasing in $d$. Thus the Gram increases in
operator order and $k(\xi)\le k(1/9)$, proving the claim.

*Strict tangent defect and exact source moment.* Set

$$
\begin{gathered}
j(k)=\frac{k}{3-k},\qquad
\Phi(\xi)=j(1+f(\xi))
=\frac12+\frac{3/2}{1+4I(\xi^{-1/2})},\\
d(\xi)=\begin{cases}
\frac89+\frac\xi9-\Phi(\xi),&\xi\ge1/9,\\
\frac1{72}+\frac\xi9,&0<\xi<1/9.
\end{cases}
\end{gathered}
\tag{982.14}
$$

The concavity in (980.11) is strict. Indeed, for
$H_w(\xi)=(1+w\sqrt\xi)^{-2}$ and $w>0$,

$$
H_w H_w''-2(H_w')^2
=\frac{wH_w^3}{2\xi^{3/2}}>0.
$$

For $g=1+4\int H_w\,dw/(1+w)$, include the constant as an extra
positive atom. Integrating this strict inequality and applying
Cauchy--Schwarz gives $g''>2(g')^2/g$, hence $(1/g)''<0$.
On compact positive $\xi$ intervals the integrands and their first
two derivatives have integrable tails, justifying differentiation.
The values $I(1)=1/2$ and $I'(1)=1/3$ therefore give
$\Phi(1)=1$, $\Phi'(1)=1/9$, and
$\Phi(\xi)<8/9+\xi/9$ for $\xi\ne1$.
It follows that $d\ge0$, its only zero is $1$, and

$$
\inf_{|\xi-1|\ge\epsilon}d(\xi)>0\quad(\epsilon>0),\qquad
\frac{d(\xi)}\xi\longrightarrow\frac19\quad(\xi\to\infty).
$$

The infimum is over positive $\xi$; the explicit low-$\xi$ definition
controls the endpoint at zero, and $1/2\le\Phi\le2$ controls infinity.
Since $j'(k)\ge1/3$ on $[0,2]$ and $j(7/5)=7/8$, (982.13) implies
for every physical row

$$
j(k_i)\le A_0+\frac{\xi_i}{9}-d(\xi_i),\qquad
A_0=\frac89-\frac{5\gamma}{36}.
\tag{982.15}
$$

Let $w_i=|(TU)_i|^2$. The full source columns give the probability
mass and its exact first moment:

$$
\sum_iw_i=1,\qquad
\sum_i\xi_iw_i=\frac{M}{q_H},\qquad
M=\operatorname{Tr}[BT(P\otimes I_E)T]\le1.
\tag{982.16}
$$

Here the single factor $\tau_l$ in $U$ cancels the denominator
$\tau_l$ in $\xi_i$; summing all $\alpha,l$ leaves $P\otimes I_E$.
The bound uses $P\preceq I$ and the same unitary $T$. No source
weight, environmental tail mass or trace normalization is discarded.

For arbitrary complex $a,b$, the exact Young identity is

$$
3j(k)|a|^2+3|b|^2-k|a+b|^2
=(3-k)|b-j(k)a|^2.
$$

Apply it with $a=(TU)_i$, $b=(TV)_i$, and denote the sum of the
right sides by $S_Y\ge0$. Equations (982.15)--(982.16) yield

$$
\begin{gathered}
L_\gamma-D_T\ge
\frac{1-M}{3q_H}+3\sum_i d(\xi_i)w_i+S_Y\ge0,\\
L_\gamma=6-\frac{5\gamma}{12}+\frac\rho3,\qquad
S_Y=\sum_i(3-k_i)|(TV)_i-j(k_i)(TU)_i|^2.
\end{gathered}
\tag{982.17}
$$

Indeed $D_T=3\sum_i j(k_i)w_i+3-S_Y$ and
$3A_0+3+1/(3q_H)=L_\gamma$. Since
$\rho=e^{-2x}\le e^{-x}\le x/\sinh x=\gamma$, we have

$$
\begin{aligned}
0<\gamma\le17/50&\quad\Longrightarrow\quad
D_T\le6-\gamma/12,\\
\gamma\ge17/50&\quad\Longrightarrow\quad
\mathfrak e^2/\Delta\le\frac8{1+\gamma}
\le\frac{400}{67}=6-\frac2{67}\quad(\Delta>0).
\end{aligned}
\tag{982.18}
$$

Thus a faithful sequence with $\mathfrak e^2/\Delta\to6$ must have
$\gamma\to0$, $\eta,\rho\to0$, $q_H\to1$, $D_T\to6$ and
$L_\gamma\to6$. In what follows all matrices, dimensions, bases and
trace signs may vary along this hypothetical sequence. Each norm and
row sum is taken in its own finite instance.

*Concentration and Young equality in the same rows.* Equation (982.17)
forces

$$
\sum_i d(\xi_i)w_i\longrightarrow0,\qquad S_Y\longrightarrow0.
\tag{982.19}
$$

By the positive infima in (982.14), the probability weights $w_i$
concentrate at $\xi=1$. On every fixed compact neighborhood of one,
$G_i$ converges uniformly, as $\eta,\gamma\to0$, to
$\operatorname{diag}(1,1+2I(\xi_i^{-1/2}))$.
For the off-diagonal term use
$|J(r,t)|\le\sqrt{I(r)I(t)}$ and $I(r)\to0$ uniformly there.
Consequently $k_i\to1+f(\xi_i)$ uniformly on that neighborhood.
First using (982.19) outside it and then shrinking it, with
$0\le j(k_i)\le2$, gives

$$
\sum_i|j(k_i)-1|^2w_i\longrightarrow0,\qquad
\|TV-TU\|_2\longrightarrow0,
\qquad TW=2TU+o_{\|\cdot\|_2}(1).
\tag{982.20}
$$

For the middle limit use $3-k_i\ge1$ in $S_Y$. As $T$ is unitary,
$\|V-U\|_2\to0$ as well, so $\mathfrak e\to0$ and $\Delta\to0$.
This does not assume the collapse-window hypothesis of Theorem 981.1.

*Individual finite input coordinates.* Put $h=\sqrt\Delta>0$ and
$\boldsymbol c_i=((C_L)_i,(C_H)_i)^{\mathsf T}$.
The energy vector $(G_i^{1/2}\boldsymbol c_i)_i$ has norm $h$.
Its dual vector $(G_i^{-1/2}\boldsymbol1(TW)_i)_i$ has norm
$\sqrt{D_T}$ and real scalar product $\mathfrak e$ with it.
Since $\mathfrak e/(h\sqrt{D_T})\to1$, their normalized difference
has squared norm $2-2\mathfrak e/(h\sqrt{D_T})\to0$.
Multiplication rowwise by $G_i^{-1/2}$ preserves this convergence:
$G_i\succeq(1-\gamma)I$, so the operator norms are uniformly bounded
along the sequence. Hence

$$
\sum_i\left\|\frac{\boldsymbol c_i}{h}
 -\frac{G_i^{-1}\boldsymbol1(TW)_i}{\sqrt{D_T}}\right\|^2
\longrightarrow0.
\tag{982.21}
$$

Also $\|G_i^{-1}\boldsymbol1\|\le\sqrt2/(1-\gamma)$ globally.
The same concentration and local Gram convergence show

$$
\sum_i\left\|
 \left[G_i^{-1}\boldsymbol1-(1,1/2)^{\mathsf T}\right](TU)_i
 \right\|^2\longrightarrow0.
$$

Here one first fixes a neighborhood of one, uses the uniform limit
there, controls its complement by the global inverse bound and its
vanishing $w_i$ mass, and then shrinks the neighborhood.
Combining with (982.20)--(982.21) and $D_T\to6$ proves in the
original physical source matrices

$$
\left\|\frac{C_L}{h}-\frac2{\sqrt6}TU\right\|_2\longrightarrow0,
\qquad
\left\|\frac{C_H}{h}-\frac1{\sqrt6}TU\right\|_2\longrightarrow0.
\tag{982.22}
$$

These are the individual finite row ratios, with all complex phases
and mixed-source columns intact.

*Physical output localization with the same trace sign.* Let
$F$ have columns $F_{\alpha,l}=\sqrt{p_\alpha}\psi_\alpha\otimes|l\rangle$,
so $FF^\dagger=P\otimes I_E\preceq I$ and
$U_{\alpha,l}=\sqrt{\tau_l}F_{\alpha,l}$.
In the physical $B$ eigenbasis the following row identity is exact:

$$
\left(\frac{\sqrt B\,TF}{\sqrt{q_H}}\right)_i
=\sqrt{\xi_i}(TU)_i.
\tag{982.23}
$$

Concentration at one gives lower limits at least one for both
$\sum_i\xi_iw_i$ and $\sum_i\sqrt{\xi_i}w_i$.
By (982.16) the first is at most $1/q_H\to1$, while
Cauchy--Schwarz bounds the second by the square root of the first.
Both moments therefore tend to one, and

$$
\sum_i(1-\sqrt{\xi_i})^2w_i
=1+\sum_i\xi_iw_i-2\sum_i\sqrt{\xi_i}w_i\longrightarrow0.
\tag{982.24}
$$

This controls the complete environmental tail without changing the
source rows. On the other hand, $TFF^\dagger T\preceq I$ and the
actual retained marginal give

$$
\left\|\Pi_L\frac{\sqrt B\,TF}{\sqrt{q_H}}\right\|_2^2
\le\frac{\operatorname{Tr}(\Pi_L B)}{q_H}
=\frac{q_L}{q_H}\longrightarrow0.
\tag{982.25}
$$

Equations (982.23)--(982.25), by unitary invariance of the
Hilbert--Schmidt norm, imply $\|\Pi_L TU\|_2\to0$ in the original
retained output basis. Since $\|TU\|_2=1$, (982.22) now gives

$$
\begin{gathered}
\frac{\|\Pi_L C_L\|_2}{h}\longrightarrow0,\qquad
\frac{\|\Pi_L C_H\|_2}{h}\longrightarrow0,\\
\frac{\|\Pi_H C_L\|_2}{h}\longrightarrow\frac2{\sqrt6},\qquad
\frac{\|\Pi_H C_H\|_2}{h}\longrightarrow\frac1{\sqrt6}.
\end{gathered}
\tag{982.26}
$$

The same $T$ supplies the energy dual, the moment identity and this
physical localization. No independent row signs, compressed source
states or dimension-dependent compactness are used.

*The paired-marginal obstruction.* Put
$a_P=\sqrt{\operatorname{Tr}(P\Pi_L)/q_L}$ and
$b_P=\sqrt{\operatorname{Tr}(P\Pi_H)/q_H}$.
The actual columns (982.9), summed over the complete environmental
basis, give the exact four norms

$$
\begin{gathered}
x_0=\|\Pi_L C_L\|_2=a_P\|E_0\|_2,\qquad
y_0=\|\Pi_H C_L\|_2=a_Pk_0,\\
z_0=\|\Pi_L C_H\|_2=b_Pk_0,\qquad
w_0=\|\Pi_H C_H\|_2=b_P\|F_0\|_2.
\end{gathered}
\tag{982.27}
$$

For example, the two blocks of a $C_L$ column are
$\sqrt{p_\alpha}\psi_{\alpha,L}(E_0,K^\dagger)^{\mathsf T}|l\rangle/
\sqrt{q_L}$. Summing their squared norms gives (982.27), including
mixed and complex $P$. Multiply (982.7) by $a_Pb_Pk_0$ to obtain
without division, even if some factor is zero,

$$
y_0w_0\le(1+2\eta)x_0z_0+\sqrt2\,y_0z_0.
\tag{982.28}
$$

After division by $h^2$, (982.26) makes the left side tend to $1/3$
and the right side to zero, since $1+2\eta\le3$.
This is impossible. The alternative estimate (982.8) yields the same
contradiction with coefficient $1+\sqrt2$ in place of $1+2\eta$.
Thus both exact block estimates exclude the same putative near-six
pattern. No orthogonality between $C_L$ and $C_H$ was required.

*Uniformity, finite supports and the lower bound.* Theorem 980.1
bounds the supremum over faithful instances by six. If that supremum
were six, its definition would furnish one finite instance for each
$n$ with $\mathfrak e^2/\Delta>6-1/n$. The preceding contradiction
rules this out with no common dimension or spectral floor. Therefore
there is one $C_*<6$ for every faithful instance. This supremum
argument establishes a uniform gap, rather than merely strictness for
each fixed tuple.

For singular $\tau$, positivity and $\operatorname{Tr}_H B=\tau$
support $B$ on $H\otimes\operatorname{supp}\tau$; restrict there.
For finite-loss singular $B$ put

$$
B_\epsilon=(1-\epsilon)B+\epsilon(Q\otimes\tau),\qquad
A_\epsilon=A,\qquad
0\le\Delta_\epsilon\le(1-\epsilon)\Delta,\qquad
\Delta_\epsilon\longrightarrow\Delta.
\tag{982.29}
$$

Both actual marginals and the complete source state remain fixed.
Faithfulness holds on this support. Joint convexity gives the displayed
upper bound, data processing gives nonnegativity, and lower
semicontinuity gives convergence, as in (980.18).
Square-root continuity gives $R_\epsilon\to R$ and
$\mathfrak e_\epsilon\to\mathfrak e$.
The bound with the same $C_*$ passes to every such instance.
Zero loss gives zero error already by Theorem 980.1.
Zero source eigenvalues have simply carried zero column weight;
$P$ never needed regularization. In particular the full supremum equals
the faithful supremum and remains strictly below six.

If a singular retained density $Q$ is included using the inverse on
its support, impose $\operatorname{supp}P\subseteq\operatorname{supp}Q$
and require the relative entropies defining the loss to be finite.
For a qubit its only additional case is rank one. Then $P=Q$ and
positivity with the two actual marginals forces
$B=Q\otimes\tau=A=R$, so the assertion is trivial with $\Delta=0$.
There is no subtraction of two infinite relative entropies.

Finally Proposition 981.2 supplies the normalized two-flag family
$Q=\operatorname{diag}(\delta,1)/(1+\delta)$, $\tau=I_2/2$,
$P=|L\rangle\langle L|$ and
$B=(M_+\oplus M_-)/(2(1+\delta))$, with
$M_\pm=\left(\begin{smallmatrix}\delta&\pm t\sqrt\delta\\
\pm t\sqrt\delta&1\end{smallmatrix}\right)$.
Both marginals are actual. Along $\delta=t^4$ and $t\downarrow0$,
(981.11)--(981.14) give

$$
\Delta/t^2\longrightarrow1,\qquad
\mathfrak e^2=\frac{4t^2}{1+\delta+2\sqrt{\delta(1-t^2)}},\qquad
\mathfrak e^2/\Delta\longrightarrow4.
$$

Thus $C_{\rm pair}\ge4$, proving (982.3). Set
$\varepsilon_*=6-C_{\rm pair}>0$ in (982.2). $\square$

*Scope and provenance.* This resolves the uniform gap question left
open after §981, including its residual region $\Delta=O(q_L)$.
The sharp value in $[4,6)$, and in particular the proposed global four,
remain unresolved here. The statement concerns the ordinary Petz return
of physical product sources with a retained qubit and both actual
marginals; it does not extend the gap to general joint sources,
arbitrary channels or the varying-environment family attaining six.

The complete near-six argument and the complement identity (982.8)
come from research attempt `12a504b76387cd8c023d29cd/attempt-1`,
`petz/runner/12a504b76387cd8c023d29cd/attempt-1/proof.txt`
(SHA-256 `096d6dae1f57f3dce0ec167dbd3e9cc7be6cafef524df69a753c711e5ec61380`).
That attempt rederives the cutoff, concentration, individual finite
coordinates and physical localization from §§978--980 and the supplied
near-six checkpoint. The independently derived inverse Sylvester
estimate (982.5)--(982.7) is the Theory owner's argument in
`petz-both-marginal-uniform-gap-owner-proof.txt`
(SHA-256 `65aa67fd5c806b97414fe5d2692310fe556085d684c01d5e78465f434dc99782`).
This append checks both estimates and supplies the full common-sign,
source-weight and varying-dimension argument in one place. The lower
bound four is reused from Proposition 981.2.

The supplied independent ChatGPT Pro review `petz-gap-pro-review.txt`
(SHA-256 `159ca35642b66b2328f10924f971d8d4500259d7ff7f7951f725c43067692327`)
audited the noncommutative Sylvester block step and its contradiction
conditional on the stipulated finite row limits. It did not independently
establish the cutoff extension or those limits. Its stated sufficient
uniform-bound qualification is automatic here because
$0<q_L/q_H\le1$; the support passage is proved above. It is not an
independent review of the entire theorem.

The research attempt's 24 exact symbolic checks were rerun successfully;
they check algebra, not the analytic concentration and support arguments.
This delivery is a mathematical manuscript append. No Lean/kernel
verification, freezing, ingestion or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 983. Source-sensitive finite recovery and a flagged obstruction beyond the collapse window

This append uses the shared Theory pin
`07e2d05c0af925630170bef88a56b0ec126a1d9a`, XV §§980–982.
It first records the independently derived finite source-sensitive
estimate of research seat `9953e8fac619305df032ad8f/attempt-1` and its
complementary source/loss boundary. It then proves the obstruction in
the separately supplied `petz-two-flag-fidelity-obstruction.txt`,
including the full Poisson experiment and its sharp large-window
error exponent. The obstruction concerns ordinary Petz root fidelity
and an extension of Theorem 981.3; it does not contradict that theorem
on its stated window. No existing manuscript bytes or claims are changed.

Use natural logarithms, ordinary traces and the full trace norm for
single-copy error. Write half trace norm explicitly for collective
state-simulation and binary discrimination. Throughout the finite
upper estimates, the retained space is $H=\mathbb C^2$, the environment
$E$ is any finite-dimensional space, and

$$
\begin{gathered}
Q>0,\quad P\succeq0,\quad\tau\succeq0,\qquad
\operatorname{Tr}_E B=Q,\quad\operatorname{Tr}_H B=\tau,\\
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1.
\end{gathered}
\tag{983.1}
$$

All four inputs are densities. Both displayed marginals are actual
marginals of $B$. There is no bound on $\dim E$, environmental
condition number, source rank or positive loss, and no relative-order
band. Complex source coherences are retained.

**Theorem 983.1 (Exact finite source-sensitive upper estimate).**
For eigenvalues $0<q_L\le q_H$ of $Q$, with $q_L+q_H=1$, set

$$
\begin{gathered}
\eta=\sqrt{q_L/q_H},\qquad
\gamma=\frac{2\eta\log(1/\eta)}{1-\eta^2},\qquad
\gamma=1\ \text{at }\eta=1,\\
p_j=\operatorname{Tr}(P\Pi_j),\qquad
m=\frac{|P_{LH}|}{\sqrt{p_Lp_H}}\in[0,1]
\quad(p_Lp_H>0),\\
a_\eta=1+2\eta,\qquad
K_\eta^2=
\frac{a_\eta^2+3+\sqrt{(a_\eta^2-3)^2+8a_\eta^2}}2,\\
\theta=\eta\sqrt{p_H/p_L},\qquad
\beta=\min\{1,K_\eta\theta\}.
\end{gathered}
\tag{983.2}
$$

For $p_Lp_H>0$, every finite instance (983.1) obeys

$$
\boxed{\quad
\mathfrak e^2\le
4\frac{1+\beta^2+2m\beta}
       {1+\beta^2+2\gamma m\beta}\,\Delta.
\quad}
\tag{983.3}
$$

If $p_Lp_H=0$, if $[P,Q]=0$, or if $Q=I_H/2$, then
$\mathfrak e^2\le4\Delta$. The formula is invariant under phases of
the retained eigenbasis and includes mixed, singular and complex $P$,
singular $\tau$, and finite-loss singular $B$.

*Proof.* First restrict to $\operatorname{supp}\tau$ and assume $B>0$
there. Resolve $P=\sum_\alpha s_\alpha|\psi_\alpha\rangle
\langle\psi_\alpha|$ and use an eigenbasis $|l\rangle$ of $\tau$.
Keep all the columns from (982.9):

$$
\begin{gathered}
U_{\alpha,l}=\sqrt{s_\alpha\tau_l}\,
\psi_\alpha\otimes|l\rangle,\qquad
V_{\alpha,l}=\sqrt{s_\alpha}\sqrt B
(Q^{-1/2}\psi_\alpha\otimes|l\rangle),\\
C=V-U=C_L+C_H,\qquad
(C_j)_{\alpha,l}=\sqrt{s_\alpha}(\sqrt B-\sqrt D)
(q_j^{-1/2}\Pi_j\psi_\alpha\otimes|l\rangle),\\
UU^\dagger=A,\quad VV^\dagger=R,\qquad
\|U\|_2^2=\|V\|_2^2=1.
\end{gathered}
\tag{983.4}
$$

The last equality uses $\operatorname{Tr}_E B=Q$. These input splits
need not be orthogonal. Write

$$
\begin{gathered}
\sqrt B=\begin{pmatrix}S&K\\K^\dagger&L\end{pmatrix},\qquad
Z=\sqrt\tau,\qquad E_0=S-\sqrt{q_L}Z,\quad
F_0=L-\sqrt{q_H}Z,\\
e_0=\|E_0\|_2,\qquad k=\|K\|_2,\qquad
S^2+KK^\dagger+K^\dagger K+L^2=Z^2.
\end{gathered}
\tag{983.5}
$$

The last identity is the second actual marginal. We recall the
noncommutative inverse Sylvester argument (982.5)–(982.7), since its
uniformity is essential. Put $L_0=\sqrt{q_H}Z$,
$H_0=(L^2+KK^\dagger+K^\dagger K+E_0^2)^{1/2}$ and $G_0=H_0-L_0$.
For $\mathcal S(X)=L_0X+XL_0$ one has

$$
\begin{gathered}
H_0^2-L_0^2=-\eta(L_0E_0+E_0L_0),\qquad
-\eta E_0=G_0+X_0,\\
X_0=\mathcal S^{-1}(G_0^2)
=\int_0^\infty e^{-tL_0}G_0^2e^{-tL_0}\,dt\succeq0,\\
\operatorname{Tr}(G_0X_0)\ge-\operatorname{Tr}(L_0X_0)
=-\tfrac12\|G_0\|_2^2.
\end{gathered}
\tag{983.6}
$$

Here $G_0\succeq-L_0$; the trace comparison uses positivity, not
commutativity. Pairing the second identity with $G_0$ gives
$\|G_0\|_2\le2\eta e_0$. Also $H_0\succeq L$, so
$\|H_0-L\|_2^2\le\operatorname{Tr}(H_0^2-L^2)=e_0^2+2k^2$.
Consequently

$$
\|F_0\|_2\le a_\eta e_0+\sqrt2\,k.
\tag{983.7}
$$

There is no bound on $\|\mathcal S^{-1}\|$ in this argument and no
environmental spectral floor in its conclusion.

Set $u=\|C_L\|_2$, $v=\|C_H\|_2$ and
$h=\operatorname{Re}\operatorname{Tr}(C_L^\dagger C_H)$.
Summing the complete physical columns yields

$$
\begin{gathered}
u^2=\frac{p_L}{q_L}(e_0^2+k^2),\qquad
v^2=\frac{p_H}{q_H}(\|F_0\|_2^2+k^2),\\
\operatorname{Tr}(C_L^\dagger C_H)
=\frac{P_{HL}}{\sqrt{q_Lq_H}}
  \operatorname{Tr}(E_0K+KF_0),\qquad |h|\le m u v.
\end{gathered}
\tag{983.8}
$$

The cross identity follows directly from the two block columns
$(E_0,K^\dagger)^{\mathsf T}$ and $(K,F_0)^{\mathsf T}$.
Hilbert–Schmidt Cauchy–Schwarz proves its bound, with the actual
coherence $P_{HL}$ still present. The largest eigenvalue of

$$
\begin{pmatrix}a_\eta^2&a_\eta\sqrt2\\
                a_\eta\sqrt2&3\end{pmatrix}
$$

is $K_\eta^2$. Thus (983.7)–(983.8) give

$$
v\le K_\eta\theta u.
\tag{983.9}
$$

No division by $e_0$ or $k$ is used; if $u=0$ and $p_L>0$,
(983.7) forces $v=0$ as well.

Apply the exact finite two-pole loss identity (982.10)–(982.11).
In its physical $B$ eigenbasis, with row $i=(y,\alpha,l)$, its input
coordinates satisfy
$(C_L)_i=\sqrt{s_\alpha\tau_l}\,u_i$ and
$(C_H)_i=\sqrt{s_\alpha\tau_l}\,v_i$. Its energy is

$$
\Delta=\sum_i s_\alpha\tau_l\left[
|u_i|^2+|v_i|^2+2\gamma\operatorname{Re}(\overline{u_i}v_i)
+2\|u_i h_{r_i}+v_i h_{t_i}\|_{L^2(dw/(1+w))}^2\right].
\tag{983.10}
$$

Here $h_t(w)=t/(w+t)$, $r_i=\sqrt{q_L\tau_l/\lambda_y}$ and
$t_i=\sqrt{q_H\tau_l/\lambda_y}$, with $\lambda_y$ the output
eigenvalue of $B$. This is the original finite displacement identity,
with its single source weight on each row. Dropping only its
nonnegative last term gives

$$
\Delta\ge u^2+v^2+2\gamma h,\qquad
\|C\|_2^2=u^2+v^2+2h.
\tag{983.11}
$$

If $h\le0$, then $\|C\|_2^2\le\Delta$. If $h>0$, the ratio of
the two right sides increases with $h/(u^2+v^2)$. Since
$r/(1+r^2)$ increases up to $r=1$ and has global maximum $1/2$,
(983.8)–(983.9) imply

$$
\frac{h}{u^2+v^2}\le\frac{m\beta}{1+\beta^2},\qquad
\|C\|_2^2\le
\frac{1+\beta^2+2m\beta}{1+\beta^2+2\gamma m\beta}\,\Delta.
\tag{983.12}
$$

Finally Schatten Hölder on the same normalized $U,V$ gives

$$
\mathfrak e
\le\|CU^\dagger\|_1+\|VC^\dagger\|_1
\le2\|C\|_2,
\tag{983.13}
$$

proving (983.3). This does not replace the source columns by
independently optimized weights or signs.

If $P$ commutes with a nondegenerate $Q$, its spectral source columns
can be chosen along $L,H$. Each row then has only one input coordinate,
so its exact energy dominates its displacement squared. This proves
the asserted four, including $p_Lp_H=0$. If $Q=I_H/2$, the poles
coincide, and the bare energy is $|u_i+v_i|^2$, again giving four.

For singular $\tau$, positivity and $\operatorname{Tr}_H B=\tau$
support $B$ on $H\otimes\operatorname{supp}\tau$: its zero diagonal
mass on the orthogonal complement forces the corresponding rows and
columns to vanish. Restrict to that support. For finite-loss singular
$B$, put $B_\varepsilon=(1-\varepsilon)B+\varepsilon D$.
Both actual marginals and $P$ remain fixed. Joint convexity and data
processing, followed by lower semicontinuity, give

$$
0\le\Delta_\varepsilon\le(1-\varepsilon)\Delta,\qquad
\Delta_\varepsilon\longrightarrow\Delta.
\tag{983.14}
$$

Square-root continuity gives convergence of $V,C_L,C_H,R$ on this
fixed support. The constants in (983.3) depend only on $P,Q$, so all
the upper conclusions pass to the limit. Zero source eigenvalues
simply have zero column weight. Zero loss gives $R=A$.
If a singular retained $Q$ is included with a supported inverse and
finite defining entropies, impose $\operatorname{supp}P\subseteq
\operatorname{supp}Q$. Its additional qubit case has rank one:
$P=Q$ and both marginals force $B=Q\otimes\tau=A=R$, with zero
loss. No difference of infinite entropies is used. $\square$

**Corollary 983.2 (Complementary source and loss boundaries).**
For sequences of (983.1) with $\Delta>0$, if

$$
\frac{q_L}{q_H}\longrightarrow0,\qquad
\frac{q_Lp_H}{q_Hp_L}\longrightarrow0,
\tag{983.15}
$$

then $\limsup\mathfrak e^2/\Delta\le4$. No comparison of
$\Delta$ with $q_L$ is needed. More quantitatively, any instance
with $\mathfrak e^2/\Delta\ge4+\epsilon$, $\epsilon>0$, must have
$p_Lp_H>0$, $[P,Q]\ne0$ and

$$
p_L\le\frac{64K_\eta^2}{\epsilon^2}
             \frac{q_L}{q_H}p_H,\qquad
K_\eta^2\le6+3\sqrt3.
\tag{983.16}
$$

Independently, whenever
$\Gamma_\epsilon(\gamma):=\sqrt{1+\epsilon/4}
-(1-\gamma^2)^{-1/2}>0$, it must also have

$$
\Delta\le
\frac{3p_H(q_L/q_H)}{\Gamma_\epsilon(\gamma)^2}.
\tag{983.17}
$$

Thus a persistent excess above four along $q_L\to0$ requires
simultaneously $p_L=O(q_L)$ and $\Delta=O(q_L)$, with a
noncommuting source. A search for such an excess can be reduced to
pure coherent sources approaching the high retained eigenstate.
These necessary conditions do not decide the simultaneous boundary
or exclude a finite witness away from spectral collapse.

*Proof.* The explicit formula for $K_\eta$ is bounded on $0<\eta\le1$;
its maximum is at $a_\eta=3$ and equals $6+3\sqrt3$ after squaring.
Under (983.15), $\beta\to0$, so (983.3) proves the first conclusion,
uniformly over $m\in[0,1]$. Also its multiplier divided by four is
at most $1+2\beta$. Hence an excess $\epsilon$ requires
$\epsilon\le8\beta\le8K_\eta\eta\sqrt{p_H/p_L}$, proving
(983.16). Theorem 981.1, specifically (981.3), gives

$$
\sqrt{1+\epsilon/4}\le(1-\gamma^2)^{-1/2}
  +\sqrt{\frac{3p_Hq_L}{q_H\Delta}}.
$$

When the stated difference is positive this proves (983.17).
For fixed $\epsilon>0$, it is positive for all sufficiently
collapsing spectra, since $\gamma\to0$ and $q_H\to1$.

For the pure-source reduction first take $B,\tau>0$. For fixed
$Q,\tau,B$, the loss is linear in $P$:

$$
\begin{gathered}
H_{\rm loss}=\log Q+
\operatorname{Tr}(\tau\log\tau)I_H
-\operatorname{Tr}_E[(I_H\otimes\tau)\log B],\qquad
\Delta(P)=\operatorname{Tr}(PH_{\rm loss}),\\
P=\sum_j t_jP_j\quad(P_j\text{ pure})
\ \Longrightarrow\quad
\mathfrak e(P)^2\le\sum_jt_j\mathfrak e(P_j)^2,\qquad
\Delta(P)=\sum_jt_j\Delta(P_j).
\end{gathered}
\tag{983.18}
$$

Linearity of the return and convexity of the squared trace norm
prove the inequality. Every loss is nonnegative, and zero-loss
components have zero error. Consequently an excess of a fixed size
for a mixed source furnishes at least that excess for a pure
component. For singular finite-loss $B$, every spectral component
$P_j\otimes\tau$ is supported in $\operatorname{supp}A\subseteq
\operatorname{supp}B$; the same linear loss and convexity argument
therefore applies. The upper bounds just proved apply to those pure
instances with the same $Q,\tau,B$. By (983.16) their low source
mass is $O(q_L)$, so their projectors approach $\Pi_H$ in trace norm.
This reduction neither bounds the environment nor replaces its
spectrum by a tracial one. $\square$

**Proposition 983.3 (Four is attained on and below the critical loss scale).**
The exact normalized family (981.10) also attains four with
$\Delta\asymp q_L$ and with $\Delta=o(q_L)$. Specifically, take

$$
\begin{gathered}
Q=\frac{\operatorname{diag}(\delta,1)}{1+\delta},\quad
\tau=I_2/2,\quad P=|L\rangle\langle L|,\qquad
M_\pm=\begin{pmatrix}\delta&\pm t\sqrt\delta\\
                         \pm t\sqrt\delta&1\end{pmatrix},\\
B=\frac{M_+\oplus M_-}{2(1+\delta)},\qquad
0<\delta,t\le\tfrac12.
\end{gathered}
\tag{983.19}
$$

For every fixed $r>0$, setting $t^2=\delta^r$ and taking
$\delta\downarrow0$ gives

$$
\Delta\sim\delta^r,\qquad q_L\sim\delta,\qquad
\frac{\mathfrak e^2}{\Delta}\longrightarrow4.
\tag{983.20}
$$

In particular $r=1$ gives $\Delta/q_L\to1$, and $r>1$ gives
$\Delta=o(q_L)$. Faithful sources can retain the same limits.

*Proof.* Each $M_\pm$ has positive determinant $\delta(1-t^2)$,
trace $1+\delta$, and their sum is $2\operatorname{diag}(\delta,1)$.
Thus normalization and both actual marginals are exact. Equations
(981.11)–(981.14) give, uniformly on the stated parameter range,

$$
\begin{gathered}
\mathfrak e^2=
\frac{4t^2}{1+\delta+2\sqrt{\delta(1-t^2)}},\qquad
\Delta=\log\delta-\langle L,\log M_+\,L\rangle,\\
\Delta=t^2\left[1+O\bigl(t^2+
                   \delta(1+|\log\delta|)\bigr)\right].
\end{gathered}
\tag{983.21}
$$

For clarity the spectral identity behind the last estimate is
$\Delta=-\log(1-t^2)+\log\lambda_+
-w\log(\lambda_+/\lambda_-)$, where
$\lambda_- =\delta(1-t^2)/\lambda_+$,
$\lambda_+-1=\delta t^2/(\lambda_+-\delta)$ and
$w=\delta t^2/[\delta t^2+(\lambda_+-\delta)^2]\le4\delta t^2$.
Also $\lambda_+-\delta\ge1/2$, proving the stated uniform error.
Substitution gives (983.20).

For an explicit faithful source take
$P_\varepsilon=(1-\varepsilon)P+\varepsilon I_H/2$ with
$\varepsilon=t^4\delta^2$. The source embedding and the Petz map
are channels, so $|\mathfrak e(P_\varepsilon)-\mathfrak e(P)|
\le2\varepsilon$. The high-source loss is
$\Delta_H=-\log\lambda_++w\log(\lambda_+/\lambda_-)
=O(\delta t^2(1+|\log\delta|))$ and is nonnegative by data
processing. Loss linearity then gives
$\Delta(P_\varepsilon)/\Delta(P)\to1$; also
$\varepsilon/t\to0$. Both actual marginals stay fixed. These
are lower sequences attaining four, without a strict excess. $\square$

**Theorem 983.4 (Two actual flags obstruct root-fidelity coefficient one).**
There are faithful $Q,\tau,B$ with both actual marginals, and pure
coherent $P$, for which

$$
2\bigl(1-F(A,R)\bigr)>\Delta,
\qquad F(A,R)=\|\sqrt A\sqrt R\|_1.
\tag{983.22}
$$

The violation persists as $\Delta\downarrow0$. It concerns even the
minimum distance between normalized purifications, since that squared
distance is $2(1-F(A,R))$. For this same family,
$\mathfrak e^2/\Delta\to0$.

*Proof.* Take $q\downarrow0$, $v=q^3$, and in the environment flag
basis set

$$
\begin{gathered}
Q=\operatorname{diag}(q,1-q),\qquad
X=\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix},\qquad
Y=\frac{Q-vX}{1-v},\qquad \tau=\operatorname{diag}(v,1-v),\\
B=vX\oplus(1-v)Y,\qquad
\psi=\frac{(2\sqrt q,1)^{\mathsf T}}{\sqrt{1+4q}},\qquad
P=|\psi\rangle\langle\psi|,\qquad A=P\otimes\tau.
\end{gathered}
\tag{983.23}
$$

For $0<q<1/2$, $Q\succeq qI_H$ and $\|X\|=3/4$.
For all sufficiently small $q$, $Q-vX\succeq(q-v\|X\|)I_H
\succeq(q/2)I_H$. Thus $Y$, $Q$, $B$ and $\tau$ are faithful;
$\operatorname{Tr}Y=1$. Direct calculation gives

$$
\operatorname{Tr}_E B=vX+(1-v)Y=Q,\qquad
\operatorname{Tr}_H B=\operatorname{diag}(v,1-v)=\tau.
\tag{983.24}
$$

For $M=X,Y$ define $\phi_M=\sqrt M Q^{-1/2}\psi$.
The actual ordinary return, including its flag weights, is

$$
R=v|\phi_X\rangle\langle\phi_X|
 \oplus(1-v)|\phi_Y\rangle\langle\phi_Y|,\qquad
v\|\phi_X\|^2+(1-v)\|\phi_Y\|^2=1.
\tag{983.25}
$$

The trace identity follows from (983.24). Put
$c_M(q)=\langle\psi,\phi_M\rangle$.
The matrix $\sqrt X$ has positive real entries and both source
coordinates are positive, so $c_X(q)>0$.
We next prove $\phi_Y-\psi=O(v/q)$, which also implies $c_Y(q)>0$
for small $q$. Direct-sum fidelity is therefore exactly

$$
\begin{gathered}
F(A,R)=v c_X(q)+(1-v)c_Y(q),\\
2(1-F(A,R))=
v\|\phi_X-\psi\|^2+(1-v)\|\phi_Y-\psi\|^2.
\end{gathered}
\tag{983.26}
$$

The equality uses both unit traces in (983.25), not a normalization
of each returned block.

Here are bounds on the common flag at the actual small eigenvalue.
Write $H_q=Y-Q=v(Q-X)/(1-v)$, so $\|H_q\|=O(v)$.
For $Q_s=(Q+sI_H)^{-1}$ and $Y_s=(Y+sI_H)^{-1}$, the exact
logarithmic Bregman remainder is

$$
\begin{gathered}
G_Q(M)=\log Q-\log M+D\log_Q(M-Q),\qquad
D\log_Q(H)=\int_0^\infty Q_s H Q_s\,ds,\\
G_Q(Y)=\int_0^\infty Q_s H_q Y_s H_q Q_s\,ds\succeq0,\qquad
\|G_Q(Y)\|=O(v^2/q^2).
\end{gathered}
\tag{983.27}
$$

Indeed $Q\succeq qI_H$, $Y\succeq(q/2)I_H$, and the integral of
$(q+s)^{-2}(q/2+s)^{-1}$ is $O(q^{-2})$. In Hilbert–Schmidt norm,
the mixed Sylvester identity

$$
\sqrt Y(\sqrt Y-\sqrt Q)+(\sqrt Y-\sqrt Q)\sqrt Q=H_q
$$

has inverse norm at most $(\sqrt{q/2}+\sqrt q)^{-1}$.
For example, pair it with $\sqrt Y-\sqrt Q$ and use the positive
eigenvalue floors of the two roots. It gives
$\|\sqrt Y-\sqrt Q\|_2=O(v/\sqrt q)$ and consequently
$\|\phi_Y-\psi\|=O(v/q)$. Thus the common flag contributes
$O(v^2/q^2)=o(v)$ both to (983.26) and to the loss below.

For the loss, cancellation of the flag logarithms first gives
$\Delta=\langle\psi,[\log Q-v\log X-(1-v)\log Y]\psi\rangle$.
The exact affine identity $v(X-Q)+(1-v)(Y-Q)=0$ then gives

$$
\Delta=v\langle\psi,G_Q(X)\psi\rangle
       +(1-v)\langle\psi,G_Q(Y)\psi\rangle.
\tag{983.28}
$$

This cancellation is at the true retained marginal, with the source
coherences unchanged.

Since $Q^{-1/2}\psi\to(2,1)^{\mathsf T}$ and $\psi\to|H\rangle$,
the rare-flag constants follow from

$$
\begin{gathered}
\sqrt X=\frac14
\begin{pmatrix}\sqrt3+1&\sqrt3-1\\
                \sqrt3-1&\sqrt3+1\end{pmatrix},\qquad
\sqrt X\binom21=\frac14\binom{3\sqrt3+1}{3\sqrt3-1},\\
M:=\lim\|\phi_X\|^2=\tfrac72,\qquad
c:=\lim c_X(q)=\frac{3\sqrt3-1}{4},\qquad
u_*:=\lim\|\phi_X-\psi\|^2
=M+1-2c=5-\frac{3\sqrt3}{2}.
\end{gathered}
\tag{983.29}
$$

For completeness, the diagonal terms of
$\langle\psi,D\log_Q(X-Q)\psi\rangle$ tend respectively to
$2$ and $-1/2$. Its off-diagonal term equals

$$
\frac{\sqrt q}{1+4q}
\frac{\log(1-q)-\log q}{1-2q}
=O(\sqrt q\,|\log q|),
$$

so it tends to zero. Also $\langle\psi,\log Q\,\psi\rangle\to0$
and $\langle H,\log X\,H\rangle=\tfrac12\log(3/16)$.
Therefore

$$
\frac{\Delta}{v}\longrightarrow
d:=\frac32+\frac12\log\frac{16}{3}>0,\qquad
\frac{2(1-F(A,R))}{\Delta}\longrightarrow\frac{u_*}{d}>1.
\tag{983.30}
$$

The strict comparison has an exact rational certificate. Since
$3<49/16$, one has $\sqrt3<7/4$. The positive exponential series
gives

$$
e^{17/10}>
\sum_{j=0}^{6}\frac{(17/10)^j}{j!}
=\frac{3933851989}{720000000}
=\frac{16}{3}+\frac{93851989}{720000000}
>\frac{16}{3}.
\tag{983.31}
$$

Thus $\log(16/3)<17/10$, and
$7-3\sqrt3>7/4>17/10>\log(16/3)$.
This proves $u_*-d=(7-3\sqrt3-\log(16/3))/2>0$ and hence
(983.22) for every sufficiently small positive $q$.
For normalized purifications, Uhlmann's variational identity gives
minimum squared distance $2-2F$; (983.22) therefore cannot be repaired
by choosing better purifications of these same states.

The trace error behaves differently. For any vector $\phi$,

$$
\bigl\||\phi\rangle\langle\phi|-P\bigr\|_1
\le(\|\phi\|+1)\|\phi-\psi\|.
$$

The rare vectors in (983.29) stay bounded. Applying this inequality
to the two actual blocks in (983.25) gives
$\mathfrak e=O(v)+O(v/q)=O(v/q)$ and hence

$$
\frac{\mathfrak e^2}{\Delta}
=O(v/q^2)=O(q)\longrightarrow0.
\tag{983.32}
$$

Here $p_L=4q/(1+4q)=O(q)$ and $\Delta\sim dq^3=o(q)$.
The family lies on the complementary source boundary of Corollary
983.2 but supplies no single-copy trace coefficient-four
counterexample. It rules out a proof through the global intermediate
estimate $F(A,R)\ge1-\Delta/2$. $\square$

**Theorem 983.5 (Marked Poisson limit and failure of a global tensor modulus).**
For the exact family (983.23), let $N=N(q)$ be positive integers
with $Nv\to a\in(0,\infty)$, equivalently $N\Delta\to\ell=ad$.
Define

$$
\begin{gathered}
\chi=\frac{c^2}{M}\in(0,1),\qquad
a_k=e^{-a}\frac{a^k}{k!},\qquad
b_k=e^{-Ma}\frac{(Ma)^k}{k!},\\
\mathcal D(a)=\frac12\sum_{k=0}^\infty
\sqrt{(a_k+b_k)^2-4a_kb_k\chi^k}.
\end{gathered}
\tag{983.33}
$$

Then the actual ordinary-decoder source error has the full limit

$$
\frac12\|A^{\otimes N}-R^{\otimes N}\|_1
\longrightarrow\mathcal D(a).
\tag{983.34}
$$

Writing

$$
w_*:=M-c^2=\frac{28+6\sqrt3}{16},\qquad
\kappa_0=\frac{w_*}{d}>1,
\tag{983.35}
$$

one has $\mathcal D(a)\ge1-e^{-aw_*}=1-e^{-\kappa_0\ell}$.
Consequently for every
$\ell>\log2/(\kappa_0-1)$,

$$
\mathcal D(\ell/d)>\sqrt{1-e^{-\ell}}.
\tag{983.36}
$$

Thus the modulus of Theorem 981.3 in its window $q_L=o(\Delta)$
cannot be extended to all both-marginal finite sequences merely from
$N\Delta\to\ell$. The assertion concerns the specified ordinary
decoder, rather than a lower bound on optimized reverse deficiency.

*Proof.* Put
$M_q=\|\phi_X\|^2$, $T_q=\|\phi_Y\|^2$,
$\chi_q=|c_X(q)|^2/M_q$ and
$\zeta_q=|c_Y(q)|^2/T_q$.
The rare return probability is $vM_q$, not $v$. From (983.25),
the bulk return probability is $(1-v)T_q=1-vM_q$.
Also $M_q\to M$, $\chi_q\to\chi$, $T_q\to1$, and

$$
1-\zeta_q
=\frac{\|(I_H-P)\phi_Y\|^2}{T_q}
=O(v^2/q^2),\qquad
N(1-\zeta_q)=O(v/q^2)\longrightarrow0.
\tag{983.37}
$$

For a fixed flag string with $k$ rare flags, both conditional states
are pure and their squared overlap is
$\chi_q^k\zeta_q^{N-k}$. The total weights for its count are

$$
\alpha_{N,k}=\binom Nk v^k(1-v)^{N-k},\qquad
\beta_{N,k}=\binom Nk(vM_q)^k(1-vM_q)^{N-k}.
\tag{983.38}
$$

For unit vectors $x,y$ and weights $A_0,B_0\ge0$, the exact
two-dimensional trace formula is

$$
\bigl\|A_0|x\rangle\langle x|
       -B_0|y\rangle\langle y|\bigr\|_1
=\sqrt{(A_0+B_0)^2-4A_0B_0|\langle x,y\rangle|^2}.
\tag{983.39}
$$

Its compression has trace $A_0-B_0$ and determinant
$-A_0B_0(1-|\langle x,y\rangle|^2)$, giving the formula,
including coincident vectors and zero weights by continuity.
Add the orthogonal flag blocks and group strings by $k$.
Homogeneity of (983.39) gives the exact finite expression

$$
\frac12\|A^{\otimes N}-R^{\otimes N}\|_1
=\frac12\sum_{k=0}^N
\sqrt{(\alpha_{N,k}+\beta_{N,k})^2
 -4\alpha_{N,k}\beta_{N,k}\chi_q^k\zeta_q^{N-k}}.
\tag{983.40}
$$

The two binomial count laws converge in total variation to the
Poisson laws $(a_k)$ and $(b_k)$. This follows, for example, from
the elementary binomial-to-Poisson bound of order $Np^2$, here
with $p=v$ and $p=vM_q$, together with convergence of their means.
For each fixed $k$, (983.37) makes
$\chi_q^k\zeta_q^{N-k}\to\chi^k$. The sum over $k>K$ in
(983.40) is bounded by half the combined binomial tail; the same
bound holds with the two Poisson tails in (983.33).
First pass to the limit on $0\le k\le K$, then let $K\to\infty$.
This proves (983.34), with no lost bulk-overlap or tail term.

The limit can also be realized as an explicit countably flagged
experiment: on each two-dimensional block choose unit vectors
$x_k,y_k$ with squared overlap $\chi^k$, and take states
$\bigoplus_k a_k|x_k\rangle\langle x_k|$ and
$\bigoplus_k b_k|y_k\rangle\langle y_k|$.
Their half trace distance is exactly $\mathcal D(a)$.

To obtain the lower bound, measure the support projection
$\Pi=P\otimes I_E$ of $A$. Its one-copy rejection probability on
$R$ is exactly

$$
\begin{aligned}
s_q&=\operatorname{Tr}((I-\Pi)R)\\
&=v\bigl(M_q-|c_X(q)|^2\bigr)
 +(1-v)\bigl(T_q-|c_Y(q)|^2\bigr)
=v(w_*+o(1)).
\end{aligned}
\tag{983.41}
$$

The last equality uses the common-flag estimate $O(v^2/q^2)=o(v)$.
The tensor support test accepts $A^{\otimes N}$ with certainty and
$R^{\otimes N}$ with probability $(1-s_q)^N\to e^{-aw_*}$.
Its classical separation gives
$\mathcal D(a)\ge1-e^{-aw_*}$.

The exponent is strictly larger than one by rational inequalities:
$3>25/9$ implies $\sqrt3>5/3$, so

$$
w_*>\frac{19}{8}>\frac{47}{20}>d,
\qquad \kappa_0>\frac{95}{94}>1.
\tag{983.42}
$$

The last bound on $d$ uses (983.31); the middle rational gap is
$1/40$. For $x=e^{-\ell}\in(0,1)$,
$1-\sqrt{1-x}=x/(1+\sqrt{1-x})\ge x/2$.
If $(\kappa_0-1)\ell>\log2$, then
$e^{-\kappa_0\ell}<e^{-\ell}/2
\le1-\sqrt{1-e^{-\ell}}$, proving (983.36).
In particular $\ell>94\log2$ is a sufficient explicit window.

The ordinary Petz channel maps $P$ to $R$ and $Q$ exactly to $B$;
its tensor power therefore has source-label error (983.34) and
zero reference-label error on the binary experiments of §981.
This is a physical decoder statement with true marginals. Here
$q_L=q$ and $\Delta\sim dq^3$, so $q_L=o(\Delta)$ fails.
The counterexample is to removing that hypothesis, not to (981.16)
as stated. $\square$

**Theorem 983.6 (Sharp large-window exponent and prefactor).**
For the limiting experiment (983.33),

$$
1-\mathcal D(a)\sim e^{-aw_*}\qquad(a\to\infty).
\tag{983.43}
$$

Its optimal equal-prior discrimination error, in loss units
$\ell=ad$, consequently satisfies

$$
p_{\rm err}^*(\ell)
=\frac{1-\mathcal D(\ell/d)}2
\sim\frac12e^{-\kappa_0\ell},\qquad
\lim_{\ell\to\infty}-\frac1\ell\log p_{\rm err}^*(\ell)
=\kappa_0>1.
\tag{983.44}
$$

The prefactor of the trace-distance complement is one. These are
large-window asymptotics of the Poisson limit: first take
$q\downarrow0$, $Nv\to a$ for fixed $a$, then $a\to\infty$.
No unproved uniform interchange of these two limits is asserted.

*Proof.* Since $\sum_k(a_k+b_k)=2$, rationalizing every summand gives

$$
\begin{gathered}
1-\mathcal D(a)=\sum_{k=0}^\infty b_k\chi^k L_k(a),\\
L_k(a)=\frac{2a_k}{a_k+b_k+
 \sqrt{(a_k+b_k)^2-4a_kb_k\chi^k}},\qquad 0\le L_k(a)\le1.
\end{gathered}
\tag{983.45}
$$

The upper bound follows from the square root being at least
$|a_k-b_k|$. The weights before $L_k$ sum exactly to

$$
\sum_k b_k\chi^k=e^{-a(M-c^2)}=e^{-aw_*}.
\tag{983.46}
$$

After division by this sum they are the probabilities of a Poisson
variable $K_a$ with mean $ac^2$. Chebyshev's inequality gives
$K_a/a\to c^2$ in probability. At that count the likelihood ratio is

$$
\log\frac{a_{K_a}}{b_{K_a}}
=(M-1)a-K_a\log M.
\tag{983.47}
$$

Its limiting drift per unit $a$ is strictly positive, with exact
certificates. The same bound $\sqrt3>5/3$ gives
$c^2=(28-6\sqrt3)/16<9/8$, and

$$
e^{3/2}>\sum_{j=0}^4\frac{(3/2)^j}{j!}
=\frac{563}{128}=\frac72+\frac{115}{128}>\frac72=M.
\tag{983.48}
$$

Thus $\log M<3/2$ and
$(M-1)-c^2\log M>5/2-(9/8)(3/2)=13/16$.
It follows that $b_{K_a}/a_{K_a}\to0$ in probability.
Dividing the expression for $L_{K_a}$ by $a_{K_a}$, and using
$0\le\chi^{K_a}\le1$, now gives $L_{K_a}(a)\to1$ in probability.
Its boundedness in (983.45) implies convergence of its expectation
to one. Equations (983.45)–(983.46) prove (983.43).
The equal-prior Helstrom identity proves (983.44). $\square$

*Sources, attribution and scope.* Theorem 983.1, the complementary
source/loss boundary and pure-source reduction in Corollary 983.2,
and the critical-scale extension in Proposition 983.3 come from the
independent research seat's supplied proof
`petz/runner/9953e8fac619305df032ad8f/attempt-1/proof.txt`
(SHA-256 `31715e8aad67a690ae33b499195b4d3541e8915b2703f766913f163b9922f2d4`).
That proof uses the exact finite row identity and inverse Sylvester
estimate already in §§980–982; the inverse Sylvester ingredient
retains the attribution recorded in §982. This append reproduces
the source-sensitive inference without assigning that earlier
ingredient to the new research seat.

The flagged construction, root-fidelity obstruction, marked Poisson
limit, support test and large-window exponent are supplied in
`petz-two-flag-fidelity-obstruction.txt`
(SHA-256 `49c6d79da7226c43d1bb69ad68a00033e8a0a7c0faf4854414ad623bccc44d2f`).
The manuscript editor checks and expands those proofs here, including
the exact finite count formula, both rational exponential sums and
the order of limits. This is a proof-source handoff, not a claim of
independent multi-seat agreement or a literature priority claim.

The shared pinned XV file is
`ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XV.md`
(SHA-256 `487eefb072745cca7c3143e2a48350e764362dc341fecc81fcf9c3cccddcd284`).
Its bytes were checked against the shared pin. The research seat's
main-library read pin is
`6456d7c2a7eb1008949bae0dcdd1f8a0fb06f696`; its reported library
search and numerical replays are not substituted for the mathematical
proofs above. In particular an unsquared trace-norm bound with
constant four is not a squared-loss coefficient-four theorem.

Independent Pro review verified the flag weights, Poisson convergence and
large-window exponent. Its question about source and reference marginals
is resolved by the hypotheses of (981.1). They prescribe both reference
marginals and use the product source $P\otimes\tau$ for arbitrary $P$.

The established single-copy baseline remains $4\le C_{\rm pair}<6$
from Theorem 982.1. Neither an unrestricted finite upper coefficient
four nor a strict single-copy physical quotient above four is proved
here. The flagged family instead has (983.32), despite its strict
root-fidelity obstruction and collective modulus violation. The
results concern product sources, both actual marginals and the
ordinary Petz return; no optimized reverse-deficiency lower bound or
general-channel conclusion is inferred. This is a mathematical
manuscript append prepared under `theory-volume-template`; no
repository edits, builds, worktrees, ingestion, Lean/kernel
verification, freezing or official acceptance are claimed.

## 追加锚（本行以下为增补区）

## 984. Exact physical Schur duality and the critical classical-flag boundary

This section extends XV §§980–983 at Theory pin
`4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd`, without changing earlier claims.
Theorem 982.1 gives $4\le C_{\rm pair}<6$. Corollary 983.2 confines
a persistent excess above four in retained spectral collapse to coherent
sources with $p_L=O(q_L)$ and loss $\Delta=O(q_L)$; it does not decide
that boundary. We give an exact finite certificate equivalence, an
obstruction to its symmetric specialization, and a coefficient-four
theorem on a specified classical-flag part of the boundary.

Use natural logarithms, ordinary traces and the full trace norm. Set
$H=\mathbb C^2$, $q=q_L\in(0,1/2)$, $h=1-q$ and $Q=\operatorname{diag}(q,h)$.
For a finite-dimensional environment $E$, initially take $B,\tau>0$ with

$$
\begin{gathered}
\operatorname{Tr}_E B=Q,\qquad \operatorname{Tr}_H B=\tau,\qquad
A=P\otimes\tau,\quad Y=\sqrt B,\\
R=Y(Q^{-1/2}PQ^{-1/2}\otimes I_E)Y,\qquad
\Delta(P)=D(A\Vert B)-D(P\Vert Q),\quad
\mathfrak e(P)=\|R-A\|_1.
\end{gathered}
\tag{984.1}
$$

Here $P$ is any retained density and $p_j=\langle j|P|j\rangle$ for $j=L,H$.
Both marginals are actual; in particular
$\operatorname{Tr}R=\operatorname{Tr}A=1$.

**Proposition 984.1 (Same-source finite trace and logarithmic moments).**
Choose an orthonormal eigenbasis $(|l\rangle)$ of $\tau$, with weights
$\tau_l>0$, retaining separate labels for repeated eigenvalues. Let $V_a$
be the spectral projections of $B$ at its distinct eigenvalues $\lambda_a>0$,
let $J_lx=x\otimes|l\rangle$, and set $`C_{a,l}=J_l^*V_aJ_l`$. Then

$$
\begin{gathered}
C_{a,l}\succeq0,\quad \sum_a C_{a,l}=I_H,\qquad
\sum_{a,l}\lambda_a C_{a,l}=Q,\qquad
\sum_a\lambda_a\operatorname{Tr}_H V_a=\tau,\\
s_\tau=\sum_l\tau_l\log\tau_l,\qquad
H_{\rm loss}=\log Q+s_\tau I_H
 -\sum_{a,l}\tau_l\log\lambda_a\,C_{a,l}\succeq0,\qquad
\Delta(P)=\operatorname{Tr}(PH_{\rm loss}).
\end{gathered}
\tag{984.2}
$$

For one physical Hermitian contraction $T$ on $H\otimes E$, put

$$
\begin{gathered}
\mathcal E_\tau(T)=\sum_l\tau_lJ_l^*TJ_l,\qquad
F_T=Q^{-1/2}\operatorname{Tr}_E(YTY)Q^{-1/2}-\mathcal E_\tau(T),\\
Z=Q^{-1/2}PQ^{-1/2},\quad L=\sqrt Q H_{\rm loss}\sqrt Q,\quad
K_T=\operatorname{Tr}_E(YTY)-\sqrt Q\mathcal E_\tau(T)\sqrt Q.
\end{gathered}
\tag{984.3}
$$

The exact tested trace and loss identities are

$$
\begin{gathered}
\operatorname{Tr}_E(YTY)=\sum_{a,b}\sqrt{\lambda_a\lambda_b}
                       \operatorname{Tr}_E(V_aTV_b),\\
\operatorname{Tr}T(R-A)=\operatorname{Tr}(PF_T)=\operatorname{Tr}(ZK_T),
\qquad \Delta(P)=\operatorname{Tr}(ZL),\qquad
Z\succeq0,\quad\operatorname{Tr}(ZQ)=1.
\end{gathered}
\tag{984.4}
$$

*Proof.* The resolutions of the identity and both partial traces of
$B=\sum_a\lambda_aV_a$ give the first line of (984.2). Expansion of the
product logarithms cancels $\operatorname{Tr}(P\log P)$ and gives its
second line. Data processing under $\operatorname{Tr}_E$ makes this loss
nonnegative for every pure $P$, proving $H_{\rm loss}\succeq0$.
Expanding both copies of $Y$ and cycling the trace proves (984.4).
This is the linear loss (983.18) in exact spectral cohorts.
The unweighted finite trace moment and the $\tau_l$-weighted log
moment use the same spectral projections. For $P=|\psi\rangle\langle\psi|$,
both use the same $z=Q^{-1/2}\psi$, with $`z^*Qz=1`$; if $p_L\le Cq$,
then $|z_L|^2\le C$. Neither source phases nor output trace signs may
be optimized separately on individual spectral or environmental labels.
No environmental inverse occurs. $\square$

**Theorem 984.2 (Coefficient four and exact block moment duality).**
For a fixed faithful reference in (984.1), the following are equivalent:

1. $\mathfrak e(P)^2\le4\Delta(P)$ for every retained density $P$.
2. For every physical Hermitian contraction $T$ and every $t\in\mathbb R$,
   $M_T(t):=L-tK_T+t^2Q\succeq0$.
3. For every such $T$ there is a complex matrix $\Gamma_T$ such that

$$
\Gamma_T+\Gamma_T^*=K_T,\qquad
\begin{pmatrix}L&\Gamma_T\\\Gamma_T^*&Q\end{pmatrix}\succeq0.
\tag{984.5}
$$

The certificate is allowed a skew-Hermitian part. In particular,
$\Gamma_T=K_T/2$ is an additional requirement, not a consequence.

*Proof.* For nonzero $z$, the corresponding physical pure source is

$$
P_z=\frac{\sqrt Q\,zz^*\sqrt Q}{z^*Qz},\qquad
\operatorname{Tr}T(R_z-A_z)=\frac{z^*K_Tz}{z^*Qz},\qquad
\Delta(P_z)=\frac{z^*Lz}{z^*Qz}.
\tag{984.6}
$$

Nonnegativity of $`z^*M_T(t)z`$ for every real $t$ is equivalent to
$`(z^*K_Tz)^2\le4(z^*Lz)(z^*Qz)`$. Trace-norm duality over the single
physical contraction $T$ proves equivalence of 1 and 2 for pure sources.
For $P=\sum_jr_jP_j$, linearity and convexity give
$\mathfrak e(P)^2\le\sum_jr_j\mathfrak e(P_j)^2$ and
$\Delta(P)=\sum_jr_j\Delta(P_j)$, proving the mixed-source statement.

We prove the block equivalence in every finite matrix size, allowing
singular endpoint coefficients. Let $\mathcal C$ be the cone of Hermitian
triples $(L,K,Q)$ admitting a positive block as in (984.5).
It is convex and closed: for a convergent sequence of triples, block
positivity gives
$`|u^*\Gamma v|^2\le(u^*Lu)(v^*Qv)`$ for all unit $u,v$.
The certificates are therefore bounded, and a convergent subsequence
has a feasible limit. Under the real trace pairing its dual cone is exactly

$$
\mathcal C^*=\left\{(X,Y_0,Z_0):
X,Y_0,Z_0\text{ Hermitian},\quad
\begin{pmatrix}X&Y_0\\Y_0&Z_0\end{pmatrix}\succeq0\right\}.
\tag{984.7}
$$

Indeed the pairing is the trace pairing of this block with
$`\bigl(\begin{smallmatrix}L&\Gamma\\\Gamma^*&Q\end{smallmatrix}\bigr)`$;
self-duality of the positive cone proves the assertion.
Suppose $L-tK+t^2Q\succeq0$ for all real $t$; in particular $Q\succeq0$.
For a dual triple with $X>0$, spectrally decompose
$X^{-1/2}Y_0X^{-1/2}=\sum_j a_jE_j$ and put
$W_j=X^{1/2}E_jX^{1/2}\succeq0$. The exact moment identities are

$$
X=\sum_jW_j,\qquad Y_0=\sum_ja_jW_j,\qquad
Y_0X^{-1}Y_0=\sum_ja_j^2W_j,\qquad
Z_0\succeq Y_0X^{-1}Y_0.
\tag{984.8}
$$

Consequently the dual pairing equals

$$
\sum_j\operatorname{Tr}\!\left[W_j(L+a_jK+a_j^2Q)\right]
+\operatorname{Tr}\!\left[Q(Z_0-Y_0X^{-1}Y_0)\right]\ge0.
\tag{984.9}
$$

For singular $X$, replace it by $X+\epsilon I$, keeping $Y_0,Z_0$ fixed.
The dual block stays positive; the pairing converges as $\epsilon\downarrow0$.
Finite-dimensional separation of the closed cone $\mathcal C$ now gives
the certificate. Conversely test its positive block on $(z,-tz)$.
This proves 2 equivalent to 3. Since the physical $Q>0$, equivalently

$$
\begin{aligned}
M_T(t)&=L-\Gamma_TQ^{-1}\Gamma_T^*
 +(\Gamma_T-tQ)Q^{-1}(\Gamma_T^*-tQ),\\
L-\Gamma_TQ^{-1}\Gamma_T^*&\succeq0.
\end{aligned}
\tag{984.10}
$$

A certified infeasibility for one physical $T$ thus yields a negative
form $`z^*M_T(t)z<0`$ and the actual source (984.6) with trace quotient
above four. Explicitly, a strictly separating dual triple remains negative
after sufficiently small positive regularization of $X$; (984.9) then
has a negative atomic term, furnishing such a direction at $t=-a_j$.
This inference uses the full certificate problem, not one chosen
$\Gamma_T$. $\square$

At a normalized source and the actual trace sign, choose
$t=\mathfrak e/2=\sqrt q\,s$. Then exactly

$$
z^*\left[L/q-sK_T/\sqrt q+s^2Q\right]z
=\frac{\Delta-\mathfrak e^2/4}{q}.
\tag{984.11}
$$

By the pinned bound $\mathfrak e^2\le6\Delta$, $s$ stays bounded when
$\Delta=O(q)$. An additive $o(1)$ lower bound in (984.11) does not
settle $\Delta=o(q)$: that requires error $o(\Delta/q)$ or suitable
multiplicative control. The exact equivalence has not proved feasibility
for every physical reference.

**Proposition 984.3 (A rational obstruction to the symmetric choice).**
In retained-first order take

$$
q=1/100,\quad \tau=I_E/2,\quad E=\mathbb C^2,\qquad
B=\operatorname{diag}(3,1,197,199)/400,\qquad
T=\sigma_x\otimes\operatorname{diag}(1,-1).
\tag{984.12}
$$

These are faithful physical reference data with both actual marginals
in (984.1), and $`T=T^*`$, $T^2=I$. Direct calculation gives

$$
\begin{gathered}
H_{\rm loss}=\operatorname{diag}(d_L,d_H),\quad
F_T=\begin{pmatrix}0&f\\f&0\end{pmatrix},\\
d_L=\tfrac12\log(4/3),\quad
d_H=\tfrac12\log(39204/39203),\quad
f=\frac{\sqrt{591}-\sqrt{199}}{12\sqrt{11}}.
\end{gathered}
\tag{984.13}
$$

The symmetric specialization of (984.5) is equivalent to
$H_{\rm loss}\succeq F_T^2/4$ and fails here. Nevertheless coefficient
four holds for every source in this same reference, and an admissible
nonsymmetric certificate exists for the displayed $T$.

*Proof.* The actual marginal sums in (984.12) are immediate. The
conditional environmental densities are
$C_L=\operatorname{diag}(3,1)/4$ and
$C_H=\operatorname{diag}(197,199)/396$; these give (984.13).
The sign failure has the rational certificates

$$
\sqrt{591}>24,\quad\sqrt{199}<15,\quad\sqrt{11}<10/3,
\quad f>9/40>1/5,\qquad
d_H<\frac1{2\cdot39203}<\frac1{10000}<\frac{f^2}{4}.
\tag{984.14}
$$

Here $\log(1+x)<x$ proves the logarithmic bound. In contrast, take
$\Gamma_T=\bigl(\begin{smallmatrix}0&\sqrt{qh}f\\0&0\end{smallmatrix}\bigr)$.
Its Schur complement is $\operatorname{diag}(q(d_L-f^2),h d_H)>0$:
$\log(1+x)>x/(1+x)$ gives $d_L>1/8$, while
$\sqrt{591}<25$, $\sqrt{199}>14$ give $f^2<121/1584<1/8$.

To certify coefficient four for all sources here, it suffices to prove
the following retained-block diagonal fact. If $[B,Q\otimes I_E]=0$,
write $B=\operatorname{diag}(qC_L,hC_H)$, where both $C_j$ are densities
and $\tau=qC_L+hC_H$. For arbitrary, possibly coherent mixed $P$, put
$U=\sqrt P\otimes\sqrt\tau$ and
$V=\sqrt B(Q^{-1/2}\sqrt P\otimes I_E)$. Then $`UU^*=A`$, $`VV^*=R`$,
both Hilbert–Schmidt norms are one, and direct multiplication yields

$$
\Delta=\sum_{j=L,H}p_jD(\tau\Vert C_j),\qquad
\|V-U\|_2^2=\sum_{j=L,H}p_j\|\sqrt{C_j}-\sqrt\tau\|_2^2,
\qquad \mathfrak e^2\le4\|V-U\|_2^2\le4\Delta.
\tag{984.15}
$$

For the last inequality, spectral probabilities
$r_a|\langle u_a,v_b\rangle|^2$ and Jensen's inequality give
$D(\rho\Vert\sigma)\ge-2\log\operatorname{Tr}(\sqrt\rho\sqrt\sigma)
\ge\|\sqrt\rho-\sqrt\sigma\|_2^2$.
Schatten Hölder gives $\mathfrak e\le2\|V-U\|_2$.
Restriction and limits cover supported singular data of finite loss.
This subclass proof permits coherent $P$ and certifies the obstruction
in its own family. The unrestricted upper endpoint in Theorem 982.1
remains open; no reduction of a general off-diagonal $B$ is supplied.
$\square$

The obstruction also persists in the critical coherent window. Indeed,
for $q\downarrow0$ take

$$
B_q=\operatorname{diag}(3q/4,q/4,1/2-3q/4,1/2-q/4),\quad
p=\frac{4q}{1+4q},\quad\psi=(\sqrt p,\sqrt{1-p})^{\mathsf T}.
\tag{984.16}
$$

The marginals are $Q,I_E/2$. With $d_L$ as above,
$d_H(q)=-\tfrac12\log(1-q^2/(4h^2))\sim q^2/8$ and
$\Delta=p d_L+(1-p)d_H(q)\sim4qd_L$.
For the same $T$, the off-diagonal entry of $F_T$ tends to
$f_0=(\sqrt6-\sqrt2)/4>0$, so the symmetric requirement still fails.
In each environmental flag the
trace residual has off-diagonal entry
$\sqrt{p(1-p)}(\sqrt{(C_L)_l(C_H)_l}-1/2)$ and diagonal entries $O(q)$.
The two limiting off-diagonal coefficients have absolute sum $f_0$;
hence $\mathfrak e\sim2\sqrt p f_0$ and
$\mathfrak e^2/\Delta\to(2-\sqrt3)/d_L<4$.
The strict inequality also follows from $2-\sqrt3<1/2<4d_L$.
Tensoring all environmental data with any finite density preserves
loss and trace error, allowing arbitrarily small positive spectator
eigenvalues. This is a failure of a stronger certificate choice, not
a physical trace witness above four. Unlike Proposition 983.3,
whose source is $\Pi_L$, (984.16) has $p_L\sim4q$ and a coherent source.

**Theorem 984.4 (Common classical flags and rare faithful flags at loss scale $q$).**
Let $q\downarrow0$, let
$\psi_q=(a_q\sqrt q,1)^{\mathsf T}/\sqrt{1+q|a_q|^2}$ with bounded complex
$a_q$, and let $P_q=|\psi_q\rangle\langle\psi_q|$.
Take finitely many common weights $w_j>0$, $\sum_jw_j=1$, and finitely
many rare weights $b_i>0$, $b=\sum_i b_i$, all fixed. Rare states $X_i$
are fixed faithful qubit densities. Common states are

$$
M_j=\begin{pmatrix}qu_j&\sqrt q\,z_j\\
             \sqrt q\,\overline z_j&1-qu_j\end{pmatrix},\qquad
0<c\le v_j:=u_j-|z_j|^2\le u_j\le C,
\quad
(1-qb)\sum_jw_jM_j+q\sum_i b_iX_i=Q.
\tag{984.17}
$$

Parameters $u_j,z_j$ may depend on $q$. Let $B$ be the direct sum of
$(1-qb)w_jM_j$ and $qb_iX_i$, and let $\tau$ be this actual flag law.
Use $A=P_q\otimes\tau$ and the ordinary return (984.1). If
$0<\liminf\Delta/q\le\limsup\Delta/q<\infty$, then
$\limsup\mathfrak e^2/\Delta\le4$. In particular this holds when
$\Delta\sim dq$ for $0<d<\infty$.
The rescaled common conditional Schur complements are uniformly
bounded above and away from zero: $u_j-|z_j|^2/(1-qu_j)=v_j+O(q)$.

*Proof.* Write $g=\sum_i b_i(X_i)_{LL}$. The exact marginal equations give

$$
\sum_jw_ju_j=\frac{1-g}{1-qb},\qquad
\sum_jw_jz_j=-\frac{\sqrt q}{1-qb}\sum_i b_i(X_i)_{LH},
\qquad 0\le g<1.
\tag{984.18}
$$

The last inequality follows from $u_j\ge c$ as $q\to0$.
Uniformly in the finitely many common flags,
$\lambda_-=qv_j+O(q^2)$, $\lambda_+=1-qv_j+O(q^2)$.
The low eigenvector is proportional to
$(1,-\sqrt q\,\overline z_j/(1-qu_j-\lambda_-))^{\mathsf T}$.
Its squared overlap with $\psi_q$ is $q|a_q-z_j|^2+O(q^2)$, giving

$$
\langle\psi_q,\log M_j\,\psi_q\rangle
=q|a_q-z_j|^2(\log q+\log v_j)-qv_j
 +O(q^2(1+|\log q|)).
\tag{984.19}
$$

The matching flag weights cancel from the entropy loss exactly.
Also $\langle\psi_q,\log Q\,\psi_q\rangle
=q|a_q|^2\log q-q+O(q^2(1+|\log q|))$ and, by faithfulness,
$\langle\psi_q,\log X_i\,\psi_q\rangle\to(\log X_i)_{HH}$.
Using (984.18) to control the cross term gives the uniform expansion

$$
\frac\Delta q=|\log q|\sum_jw_j|z_j|^2+\sum_jw_jv_j-1
 -\sum_jw_j|a_q-z_j|^2\log v_j
 -\sum_i b_i(\log X_i)_{HH}+o(1).
\tag{984.20}
$$

In particular the cross term is $O(\sqrt q|\log q|)=o(1)$.
All terms except the first are bounded, so $\Delta/q=O(1)$ forces
$\sum_jw_j|z_j|^2=O(1/|\log q|)$ and every $z_j\to0$.
Along any subsequence, extract further so that $a_q\to a$,
$`u_j\to u_j^*>0`$, and $|\log q|\sum_jw_j|z_j|^2\to k\ge0$.
Then the exact limiting loss is

$$
\begin{gathered}
\Delta/q\longrightarrow
d=k+|a|^2\sum_jw_j(-\log u_j^*)+L_{\rm rare},\qquad
\sum_jw_ju_j^*=1-g,\\
L_{\rm rare}=\sum_i b_i[-(X_i)_{LL}-(\log X_i)_{HH}]\ge0.
\end{gathered}
\tag{984.21}
$$

Indeed spectral Jensen gives $(\log X_i)_{HH}\le\log(1-(X_i)_{LL})$,
and $-\log(1-x)\ge x$. The scalar inequality
$u-1-\log u\ge(1-\sqrt u)^2$ follows from
$\sqrt u-1\ge\log\sqrt u$ for $u>0$. Thus (984.21) implies

$$
d\ge |a|^2\sum_jw_j(1-\sqrt{u_j^*})^2
       +|a|^2g+k+L_{\rm rare}.
\tag{984.22}
$$

For the actual return amplitude in each flag set
$\phi_M=\sqrt M Q^{-1/2}\psi_q$. The trace-one qubit identity
$\sqrt M=(M+\sqrt{\det M}\,I)/\sqrt{1+2\sqrt{\det M}}$ gives, uniformly,

$$
\frac{\phi_{M_j}-\psi_q}{\sqrt q}
=\bigl(a_q(\sqrt{v_j}-1)+z_j,\ a_q\overline z_j\bigr)^{\mathsf T}+o(1).
\tag{984.23}
$$

Expanding $|\phi\rangle\langle\phi|-P_q$ leaves a quadratic remainder
$O(q)$. Since $z_j\to0$, its common-flag residual divided by $\sqrt q$
converges to the Hermitian off-diagonal matrix with upper entry
$`a(\sqrt{u_j^*}-1)`$ and trace norm $`2|a||1-\sqrt{u_j^*}|`$.
For rare flags, $Q^{-1/2}\psi_q$ is bounded, so their total trace-error
contribution is $O(q)$. Additivity over orthogonal flags therefore gives

$$
\frac{\mathfrak e}{\sqrt q}\longrightarrow
2|a|\sum_jw_j|1-\sqrt{u_j^*}|,\qquad
\lim\frac{\mathfrak e^2}{\Delta}
=\frac{4|a|^2(\sum_jw_j|1-\sqrt{u_j^*}|)^2}{d}\le4.
\tag{984.24}
$$

The last step is weighted Cauchy–Schwarz and (984.22), with $d>0$.
Every subsequence admits such an extraction, proving the limsup claim.
The source satisfies $p_L/q=|a_q|^2/(1+q|a_q|^2)$, allowing a nonzero
finite limit in the coherent boundary. $\square$

*Scope, support and attribution.* Theorem 984.4 permits retained
off-diagonal common states but assumes a fixed finite classical flag
algebra, fixed faithful rare states and the bounds (984.17). It does
not cover arbitrary noncommuting environments, collapsing common
Schur complements or growing flag support. Arbitrary environments
and the finer coherent regime $\Delta=o(q)$ remain open. In particular,
the pin's root-fidelity obstruction (Theorem 983.4), whose single-copy
trace quotient tends to zero, and the symmetric-certificate obstruction
above are distinct from a physical trace quotient above four.
No such single-copy physical witness is established here.

For singular $\tau$, positivity restricts $B$ to $H\otimes\operatorname{supp}\tau$.
For finite-loss singular $B$, the regularization
$B_\epsilon=(1-\epsilon)B+\epsilon(Q\otimes\tau)$ preserves both marginals;
the pinned support argument (983.14) gives convergence of loss and return.
Thus any uniform physical upper theorem passes to those supports; assigning
$\log0=0$ on an unsupported source is not a permissible replacement.

Proposition 984.1, the physical polynomial reduction and rational obstruction
come from `petz/runner/ed32890f2435f8403e01deae/attempt-1/proof.txt`
(SHA-256 `252c71b6ef36921e0cf5e2407e4179a013fc881e1970c0ec4685cdf17be6e884`).
The exact necessity proof in Theorem 984.2 is the owner's supplied
`petz-schur-exact-owner-proof.txt`
(SHA-256 `492e29c885aa811d7197b8ae123fd137ec7e09853578566f4cc7477ec00a0794`);
Theorem 984.4 is the owner's `petz-critical-classical-flags-owner-proof.txt`
(SHA-256 `2267f9b232eb55165407fe3dee6c9b21d485fe27b72e42c3abfce58c8d2e9c2e`).
The editor checks and presents these proofs as a serial source handoff,
without a new literature-priority or independent-review claim.
The pinned XV bytes have SHA-256
`9a0920ad72646d7940e01e4c6eff48c04f6eeb59c451fa2b9ae82e5829865ad9`.
This is a manuscript append under `theory-volume-template`; no ingestion,
build, Lean/kernel verification, freezing or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 985. Uniform sharp four at retained spectral collapse for quantum environments

This append uses Theory pin `a7b3339f93a21346679b419a6676164d15fba675`,
XV §§980–984. It resolves the simultaneous source/loss boundary left by
Corollary 983.2 and the scope paragraph of §984 for arbitrary finite
quantum environments, and then extends the result to normal type-I states.
Use natural logarithms, ordinary traces and the full trace norm.

**Theorem 985.1 (Uniform finite quantum-environment collapse theorem).**
There are absolute constants $C<\infty$ and $q_0\in(0,1/2)$ with the
following property. Let $\mathsf H=\mathbb C^2$, let $E$ be any finite
environment, and let $P,\tau,B$ be densities on $\mathsf H,E,\mathsf H\otimes E$.
For $0<q<q_0$, put $h=1-q$ and require both actual marginals:

$$
\begin{gathered}
Q=\operatorname{diag}(q,h),\qquad
\operatorname{Tr}_E B=Q,\quad \operatorname{Tr}_{\mathsf H}B=\tau,\\
A=P\otimes\tau,\quad D=Q\otimes\tau,\quad
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad
\mathfrak e=\|R-A\|_1,\qquad L=\log(1/q).
\end{gathered}
\tag{985.1}
$$

Then, uniformly in all these data,

$$
\mathfrak e\le2(1+C L^{-1/2})\sqrt\Delta.
\tag{985.2}
$$

This includes mixed, singular and complex noncommuting $P$, singular
$\tau$, and finite-loss singular $B$. There is no environmental or joint
spectral floor, no dimension bound and no positive-loss floor. In particular,
$\Delta\asymp q$, $\Delta=o(q)$ and all smaller positive scales are included.
If $\mathcal C_{\rm fin}(q)$ is the supremum of $\mathfrak e^2/\Delta$
over the finite instances (985.1) with $\Delta>0$, then

$$
\lim_{q\downarrow0}\mathcal C_{\rm fin}(q)=4.
\tag{985.3}
$$

*Proof: amplitudes and the exact weighted row convention.* First take
$\tau,B>0$ and $P=|\psi\rangle\langle\psi|$. Write
$p=|\psi_L|^2$, $a=\psi_L/\sqrt q$, $b=\psi_H/\sqrt h$, and set

$$
\begin{gathered}
Z=\sqrt\tau,\quad Y=\sqrt B=\begin{pmatrix}S&K\\K^\dagger&H\end{pmatrix},
\quad E_0=S-\sqrt q Z,\quad F_0=H-\sqrt h Z,\\
U\xi=\psi\otimes Z\xi,\qquad
V\xi=Y(Q^{-1/2}\psi\otimes\xi),\\
C_L=a\binom{E_0}{K^\dagger},\quad
C_H=b\binom K{F_0},\quad C=C_L+C_H=V-U,\\
UU^\dagger=A,\quad VV^\dagger=R,\quad
\|U\|_2=\|V\|_2=1,\quad U_2=\|C_L\|_2,\quad V_2=\|C_H\|_2.
\end{gathered}
\tag{985.4}
$$

Here $\|\cdot\|_2$ is the ordinary Hilbert–Schmidt norm of operators
$E\to\mathsf H\otimes E$. The returned normalization uses
$\operatorname{Tr}_E B=Q$. The splits $C_L,C_H$ refer to retained input
columns, not orthogonal retained output blocks. Let $U_L,U_H$ denote
the output components of $U$, with norms $\sqrt p,\sqrt{1-p}$.

Choose complete orthonormal eigenbases $Bv_y=\lambda_yv_y$ and
$\tau|l\rangle=\tau_l|l\rangle$, retaining multiplicities. In the following
row formulas, $u=(C_L)_{yl}$ and $v=(C_H)_{yl}$ are the actual matrix
entries of these amplitude operators. They equal $\sqrt{\tau_l}$ times
the raw coordinates $\widetilde u,\widetilde v$ of (980.5). Thus
(980.5)–(980.6), or (983.10), gives exactly

$$
\begin{gathered}
x=\tfrac12\log(h/q),\quad \gamma=x/\sinh x,\quad
r=\sqrt{q\tau_l/\lambda_y},\quad t=\sqrt{h\tau_l/\lambda_y},\\
h_c(z)=\frac c{z+c},\qquad
\|f\|_{\mathcal K}^2=\int_0^\infty|f(z)|^2\frac{dz}{1+z},\\
E_{yl}=|u|^2+|v|^2+2\gamma\operatorname{Re}(\bar u v)
       +2\|u h_r+v h_t\|_{\mathcal K}^2,\qquad
\Delta=\sum_{y,l}E_{yl}.
\end{gathered}
\tag{985.5}
$$

There is no further $\tau_l$ outside this energy or inside its norm.
Equivalently, in raw coordinates the single factor $\tau_l$ multiplies
every quadratic term, including the integral. In particular the row norm
is $L^2(dz/(1+z))$, not unweighted Lebesgue norm. The block operators
in (985.4) receive no extra multiplication by $Z$. Since $0<\gamma<1$,

$$
E_{yl}\ge(1-\gamma)(|u|^2+|v|^2),\quad
U_2^2+V_2^2\le\frac\Delta{1-\gamma},\quad
\|C\|_2^2\le\frac{2\Delta}{1-\gamma}.
\tag{985.6}
$$

*Relative spectral screening and the first-marginal trace moment.* Put
$J=\{(y,l):\lambda_y\le\sqrt q\,\tau_l\}$ and $s=\max(1,r)$.
On $J$, $t/s\ge c q^{-1/4}$ for an absolute $c>0$: if $r\ge1$,
use $t/r=\sqrt{h/q}$; otherwise use $t\ge\sqrt h\,q^{-1/4}$.
For small $q$ the interval $[s,t]$ is nonempty, $h_t\ge1/2$ there, and

$$
\int_s^\infty h_r(z)^2\frac{dz}{1+z}\le\frac{r^2}{2s^2}\le\frac12,
\qquad \log\frac{1+t}{1+s}\ge L/8.
$$

The inequality $|v|h_t\le|u h_r+v h_t|+|u|h_r$ consequently implies

$$
\frac{|v|^2}{4}\log\frac{1+t}{1+s}
\le2\|u h_r+v h_t\|_{\mathcal K}^2+|u|^2
\le\left(1+\frac1{1-\gamma}\right)E_{yl},\qquad
\sum_J|(C_H)_{yl}|^2\le C_1\Delta/L.
\tag{985.7}
$$

This remains uniform when $\lambda_y/\tau_l$ vanishes arbitrarily fast.
For one contraction $T:E\to E$, use $W=(TZ,0)^{\mathsf T}$. The same
$T$ acts on every row, and the factor order is

$$
\operatorname{Tr}(W^\dagger C_H)
=\operatorname{Tr}(ZT^\dagger bK)=\operatorname{Tr}(T^\dagger bKZ),
\qquad W_{yl}=\sqrt{\tau_l}\langle v_y,e_L\otimes T|l\rangle\rangle.
$$

One has $\sum_J|W_{yl}|^2\le1$. On the complementary relative spectral
set, $\tau_l<\lambda_y/\sqrt q$, so the trace moment is

$$
\begin{aligned}
\sum_{J^c}|W_{yl}|^2
&\le q^{-1/2}\sum_y\lambda_y\sum_l
 |\langle v_y,e_L\otimes T|l\rangle\rangle|^2\\
&\le q^{-1/2}\sum_y\lambda_y\|\Pi_Lv_y\|^2
=q^{-1/2}\operatorname{Tr}(\Pi_LB)=\sqrt q.
\end{aligned}
\tag{985.8}
$$

The middle step uses contraction of $T^\dagger$; the last equality is
exactly $\operatorname{Tr}_E B=Q$. Here $\Pi_L$ includes $I_E$.
Cauchy–Schwarz on $J,J^c$, followed by trace-norm duality, proves

$$
\|bKZ\|_1\le C_2(L^{-1/2}+q^{1/4})\sqrt\Delta.
\tag{985.9}
$$

This uses a relative spectral trace moment, not an absolute eigenvalue
cutoff or a physical truncation. For $D_H=(bK,0)^{\mathsf T}$, pairing
first with $U_H$ and then with $U_L$ gives

$$
\begin{aligned}
\|D_HU^\dagger+UD_H^\dagger\|_1
&\le2|\psi_H|\|bKZ\|_1+2\sqrt p\,\|D_H\|_2\\
&\le C_3(L^{-1/2}+q^{1/4}+\sqrt p)\sqrt\Delta.
\end{aligned}
\tag{985.10}
$$

*Near-high source and small loss: both amplitude regimes.* Suppose
$p\le qL$ and $\Delta\le\sqrt q$. For small $q$, $|b|\ge1/2$.
The first marginal also gives
$\operatorname{Tr}(S^2+KK^\dagger)=q$, hence
$\|S\|_2,\|K\|_2\le\sqrt q$. The second actual marginal has a different,
operator-valued use:

$$
\begin{gathered}
Z^2=S^2+KK^\dagger+K^\dagger K+H^2,\qquad
N=S^2+KK^\dagger+K^\dagger K,\\
\sqrt h(F_0Z+ZF_0)=qZ^2-N-F_0^2,\qquad
\|N-qZ^2\|_1\le2\sqrt q(\|E_0\|_2+\|K\|_2).
\end{gathered}
\tag{985.11}
$$

For the last estimate factor $S^2-qZ^2=E_0S+\sqrt q ZE_0$;
Schatten Hölder bounds it by $2\sqrt q\|E_0\|_2$, while the two
$K$ squares contribute $2\|K\|_2^2\le2\sqrt q\|K\|_2$.
No commutation between $Z$ and the root blocks is assumed.

If $|a|>q^{1/4}$, use
$\|E_0\|_2+\|K\|_2\le\sqrt2 U_2/|a|$ and
$\|F_0\|_2\le V_2/|b|$ in (985.11). It follows that

$$
\|F_0Z+ZF_0\|_1\le C_4(q^{1/4}\sqrt\Delta+\Delta).
\tag{985.12}
$$

The high diagonal of $C_HU_H^\dagger+U_HC_H^\dagger$ is precisely
$(|\psi_H|^2/\sqrt h)(F_0Z+ZF_0)$: its coefficient is real even for
complex sources. Control the low output by (985.10), the pairing with
$U_L$ by $2\sqrt p V_2$, and $C_L$ against $U$ by $2U_2$. Keeping
the whole quadratic remainder in
$R-A=CU^\dagger+UC^\dagger+CC^\dagger$ yields

$$
\mathfrak e\le2U_2+
C_5(L^{-1/2}+q^{1/4}+\sqrt p+\sqrt\Delta)\sqrt\Delta.
\tag{985.13}
$$

If $|a|\le q^{1/4}$, instead retain $G_H=(0,bF_0)^{\mathsf T}$
and set $C'=C_L+G_H$. Delete only $D_H$ from the linear residual.
Its remaining cross term lies in the lower output coordinate and
contains $aK^\dagger$, not $aE_0$. Thus

$$
\begin{aligned}
\|C'\|_2^2
&\le U_2^2+V_2^2+2|ab|\|K\|_2\|F_0\|_2\\
&\le U_2^2+V_2^2+2(|a|/|b|)V_2^2
\le\frac{1+O(q^{1/4})}{1-\gamma}\Delta,\\
\mathfrak e&\le2\|C'\|_2+
\|D_HU^\dagger+UD_H^\dagger\|_1+\|C\|_2^2.
\end{aligned}
\tag{985.14}
$$

The remainder remains $CC^\dagger$, not $C'C'^\dagger$, and its norm
is at most $2\Delta/(1-\gamma)$. In both regimes
$\gamma=O(L\sqrt q)$, $\sqrt p\le\sqrt{qL}$ and
$\sqrt\Delta\le q^{1/4}$. Equations (985.6), (985.10), (985.13)–(985.14)
therefore give (985.2) with absolute constants, including $a=0$.
The $\Delta$ terms were retained throughout; no division by the loss
occurs, so this also covers $\Delta=o(q)$ without a new cutoff.

*Complementary finite estimates.* If $qL<p<1$, (983.2)–(983.3), with
pure-source coherence $m=1$, gives

$$
\mathfrak e^2\le4(1+2\beta)\Delta,\qquad
\beta\le K_\eta\sqrt{q/h}\sqrt{(1-p)/p}
\le\frac{\sqrt{6+3\sqrt3}}{\sqrt{hL}},\quad \eta=\sqrt{q/h}.
\tag{985.15}
$$

At $p=1$ the commuting-source endpoint of Theorem 983.1 gives
$\mathfrak e^2\le4\Delta$. Independently, for $\Delta>\sqrt q$,
the exact finite two-marginal estimate (981.3) gives

$$
\mathfrak e^2\le
4\left[(1-\gamma^2)^{-1/2}
 +\sqrt{\frac{3(1-p)q}{h\Delta}}\right]^2\Delta.
\tag{985.16}
$$

Its relative error for $\mathfrak e/(2\sqrt\Delta)$ is
$O(\gamma^2+\sqrt{q/(h\Delta)})=O(L^{-1/2})$ on this branch.
These estimates, together with the near-high small-loss argument,
cover every pure source and every positive finite loss. At zero loss,
Theorem 980.1 gives exact recovery.

*Mixtures: linear true loss and convex squared trace norm.* For fixed
faithful $B,\tau,Q$, cancellation of the two source entropy terms gives

$$
\begin{aligned}
H_{\rm loss}&=\log Q+\operatorname{Tr}(\tau\log\tau)I_{\mathsf H}
 -\operatorname{Tr}_E[(I_{\mathsf H}\otimes\tau)\log B],\\
\Delta(P)&=\operatorname{Tr}(PH_{\rm loss}).
\end{aligned}
\tag{985.17}
$$

For $P=\sum_jw_jP_j$ with pure $P_j$, let $X_j=R(P_j)-P_j\otimes\tau$.
The return and residual are linear, while triangle inequality and scalar
convexity give explicitly

$$
\begin{gathered}
\Delta(P)=\sum_jw_j\Delta(P_j),\qquad
\mathfrak e(P)^2=\Big\|\sum_jw_jX_j\Big\|_1^2
\le\Big(\sum_jw_j\|X_j\|_1\Big)^2
\le\sum_jw_j\|X_j\|_1^2,\\
\mathfrak e(P)^2\le4(1+C L^{-1/2})^2\sum_jw_j\Delta(P_j)
=4(1+C L^{-1/2})^2\Delta(P).
\end{gathered}
\tag{985.18}
$$

All component losses are nonnegative by data processing, with zero error
at zero loss. This is the explicit reduction of (983.18), not an assertion
that a general difference of relative entropies is convex.

*Supported limits and sharpness.* If $\tau$ is singular, positivity and
the second marginal support $B$ on $\mathsf H\otimes\operatorname{supp}\tau$;
restrict there first. For finite-loss singular $B$, use
$B_\epsilon=(1-\epsilon)B+\epsilon D$. It preserves both actual marginals.
The supported limit (983.14) gives
$0\le\Delta_\epsilon\le(1-\epsilon)\Delta$ and
$\Delta_\epsilon\to\Delta$; square-root continuity gives $R_\epsilon\to R$.
Thus the bound passes with unchanged constants. Every positively weighted
pure component of a finite-loss source is supported in $\operatorname{supp}B$.
No unsupported logarithm or difference of infinite entropies is used.

For the lower bound reproduce the physical two-flag family (983.19):

$$
\begin{gathered}
Q=\frac{\operatorname{diag}(\delta,1)}{1+\delta},\quad
\tau=I_2/2,\quad P=|L\rangle\langle L|,\quad
M_\pm=\begin{pmatrix}\delta&\pm t\sqrt\delta\\\pm t\sqrt\delta&1\end{pmatrix},
\quad B=\frac{M_+\oplus M_-}{2(1+\delta)},\\
\mathfrak e^2=\frac{4t^2}{1+\delta+2\sqrt{\delta(1-t^2)}},\qquad
\Delta=t^2[1+O(t^2+\delta(1+|\log\delta|))].
\end{gathered}
\tag{985.19}
$$

Each block has determinant $\delta(1-t^2)>0$ and trace $1+\delta$;
their off-diagonals cancel, so both actual marginals hold exactly.
The error/loss formulas are (983.21). For any fixed $r>0$, take
$t^2=\delta^r$ and $\delta\downarrow0$. Then $q\sim\delta$,
$\Delta\sim\delta^r$ and $\mathfrak e^2/\Delta\to4$, proving (985.3).
In particular $r=1$ and $r>1$ retain sharpness at and below the scale $q$.
Only the lower example uses flags. $\square$

**Corollary 985.2 (Normal type-I extension with the same constants).**
Theorem 985.1 also holds when $E$ is any Hilbert space and $B,\tau$ are
normal density operators, with the same finite true loss (985.1).
The limiting optimal coefficient remains four.

*Proof.* Positivity reduces to the separable support $E_0=\operatorname{supp}\tau$.
Choose increasing finite-rank spectral projections $P_n\uparrow I_{E_0}$
strongly and embed into $\widehat E=E_0\oplus\mathbb C*$, where $*$ is a new
unit vector. The environmental compression with erasure flag is the
trace-preserving completely positive map

$$
\Phi_n(X)=P_nXP_n+\operatorname{Tr}[(I-P_n)X]|*\rangle\langle*|.
\tag{985.20}
$$

Its adjoint is normal and unital. Its output is supported on the finite
space $P_nE_0\oplus\mathbb C*$. Set $B_n=(\mathrm{id}\otimes\Phi_n)(B)$,
$\tau_n=\Phi_n(\tau)$ and $A_n=P\otimes\tau_n$. Trace preservation and
locality give exactly $\operatorname{Tr}_{\widehat E}B_n=Q$ and
$\operatorname{Tr}_{\mathsf H}B_n=\tau_n$. Data processing yields

$$
0\le\Delta_n=D(A_n\Vert B_n)-D(P\Vert Q)\le\Delta.
\tag{985.21}
$$

On the common space, extend the originals by zero on $*$. For every
trace-class density $S$, strong finite-rank cutoffs satisfy
$\|S-P_nSP_n\|_1\to0$. In the joint case use $I_{\mathsf H}\otimes P_n$;
the erased tail block is positive with trace exactly the missing mass.
Consequently $A_n\to A$ and $B_n\to B$ in trace norm. Powers–Størmer and
Schatten Hölder, with $M=Q^{-1/2}PQ^{-1/2}\otimes I_{\widehat E}$, give

$$
\|\sqrt{B_n}-\sqrt B\|_2^2\le\|B_n-B\|_1,\qquad
\|R_n-R\|_1\le2\|M\|\,\|\sqrt{B_n}-\sqrt B\|_2\longrightarrow0.
\tag{985.22}
$$

Here both roots have Hilbert–Schmidt norm one and $\|M\|\le1/q<\infty$
at each fixed $q$. Apply the finite bound to $B_n,A_n$, use
$\Delta_n\le\Delta$, and pass to the limit. Neither entropy convergence
nor a simultaneous $n,q$ limit is required. The constants stay absolute
for every $q\in(0,q_0)$, and (985.19) still proves sharpness. $\square$

*Scope and provenance.* The first marginal supplies the relative trace
moment (985.8) and normalization; the second supplies the operator
cancellation (985.11). This closes the arbitrary quantum-environment
retained-collapse boundary, including $p_L=O(q)$ and $\Delta=o(q)$.
The exact finite coefficient four away from retained spectral collapse,
correlated sources $A\ne P\otimes\tau$, and general channels remain open.
The normal density-operator extension concerns $\mathcal B(E)$ only;
an arbitrary semifinite extension is a separate following step, not a
claim of this append.

The finite argument is the owner's `petz-uniform-quantum-collapse-owner-proof.txt`
(SHA-256 `eef43da5ed6ada39d2bb1799eacfab695c12a8cd8fb06d8847cc17699cc4ce83`).
The supplied Pro audit `oracle/quantum-audit.txt`
(SHA-256 `46697514738f9f759bf3a57cb35ed2a48f43f4a04ffc69ef4fd27da995af0459`)
checked its new finite mechanism, conditional on the cited XV inputs;
the editor checked those inputs at the displayed Theory pin and
independently checked the type-I compression above. This is a manuscript
proof with explicit inherited inputs, not a Lean or official acceptance claim.

## 追加锚（本行以下为增补区）
