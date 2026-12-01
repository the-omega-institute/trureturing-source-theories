# Sharp causal heat horizons at the tips of positive-length leads

## The physical model

Fix $p,q\ge2$, positive design masses $(m_v)$ on $p$ core ports and $q$
hidden core vertices, and a nonzero balanced physical current $j$ on the
ports. Write $M=\operatorname{diag}(m_v)$, let $M_B$ be its port block, and
let $J$ be the coordinate inclusion of the port space. Define
$$
w=\frac{M^{1/2}\mathbf1}{\|M^{1/2}\mathbf1\|},\qquad
v=\frac{M^{-1/2}Jj}{\|M^{-1/2}Jj\|},\qquad
e=J^\top v,\qquad
\gamma=\|M^{-1/2}Jj\|^2 .
$$
The space $W$ spanned by $v$ and the hidden-supported vectors orthogonal
to $w$ has dimension $q$ and lies in $w^\perp$. In a fixed orthonormal
basis of $W$ starting at $v$, reflect across the hyperplane normal to
$(\sqrt{\alpha_a})_{a=1}^q-e_1$. Use the columns of this reflection as
eigenvectors on $W$, with eigenvalues $\lambda_a$. Thus the spectral law
at $v$ is the probability measure
$\mu=\sum_a\alpha_a\delta_{\lambda_a}$ with all $\alpha_a>0$.
On $W^\perp$ use $\lambda_0(I-ww^\top)$ for some
$0<\lambda_0<\Lambda$. The resulting symmetric operator $S$ kills $w$.
Take the ordered distinct $\lambda_a$ in an open interval $I$ about
$\lambda_0$, with closure in $(0,\Lambda)$ and radius smaller than
$\lambda_0\min_{u\ne v'}w_u w_{v'}$, where the minimum runs over all
distinct core vertices. The bound on the norm of
$S-\lambda_0(I-ww^\top)$ makes every off-diagonal of $S$ negative. Hence
$L=M^{1/2}SM^{1/2}$ is the Laplacian of a positive complete core.

Fix $\tau,\kappa,\ell>0$ and $D_0$ so that
$D=D_0-2\kappa\ell\sum_{i\in B}m_i/\sum_v m_v>4\Lambda$, where $B$
is the set of core ports. Put conductivity $-L_{uv}$ on each unit core
edge and $(D m_v-L_{vv})/2$ on the unit loop at $v$. At old port $i$
attach a lead of length $\ell$ and conductivity $\kappa m_i$. Every
interval has capacity density $\tau$ times its conductivity. All these
coefficients are positive. The leads' tips are the degree-one ports.
The total capacity is the common constant $C_*=\tau D_0\sum_v m_v/2$.
We impose continuity and Kirchhoff flux balance using the energy form
$\sum_{\rm edges}\int c\,|u'|^2$ in the capacity-weighted $L^2$ space.

Write the law transform as
$$
m_\theta(u)=\sum_{a=1}^q\frac{\alpha_a}{u+\lambda_a}
           =\frac{P_\theta(u)}{Q_\theta(u)} .
$$
The numerator and denominator are monic of degrees $q-1$ and $q$.
Their non-leading coefficients form a chart $\theta$ on an open
set $\Omega\subset\mathbb R^d$, $d=2q-1$. In fact the poles are simple
and negative, the residues are positive and the ordered poles and
residues give a local analytic inverse. The ordinary DC dissipation
for the fixed current is
$$
\mathcal D(\theta)=\ell\sum_{i\in B}\frac{j_i^2}{\kappa m_i}
                      +\gamma m_\theta(0).
\tag{1}
$$
Each lead carries $j_i$ at steady state, each loop has zero steady
current, and the core contribution is the inverse of $S$ on $w^\perp$
paired against $M^{-1/2}Jj$. Equilibrium-normalized dissipation is
$C_*\mathcal D$.

Write $R_\theta(s)$ and $H_\theta(t)$ for the physical tip
Neumann-to-Dirichlet response and impulse heat matrices. Use hats for
the fixed congruence by $M_B^{1/2}$ and let
$g_\theta(t)=e^\top\widehat H_\theta(t)e$. The variable scalar in a
positive-frequency query can be taken to be a prefix of the derivatives
of $m_\theta$ at
$$
h(s)=D(\cosh\sqrt{\tau s}-1).
\tag{2}
$$
A prefix of length $b$ includes orders $0,\ldots,b-1$. Count only the
longest prefix at each distinct shift. Response and admittance prefixes
at the same shift supply the same orders. Heat costs one exact
informative row for each distinct positive age.

## Theorems

**Theorem 1 (Causal minimax heat horizon).** Fix a closed Euclidean
ball $\mathcal B\subset\Omega$ of positive radius and fix frequency
query locations and prefix lengths of total order $0\le r\le d-1$.
Each model supplies its exact prefix values. Put
$$
k=d-r,\qquad A=\frac{\tau}{4}(2\ell+k)^2 .
$$
At each heat acquisition at age $t\in(0,T]$ the scalar observation is
$g_\theta(t)+\eta(t)+\sigma Z$, with fresh independent standard normal
$Z$. One fixed Borel curve $\eta$ satisfies $\|\eta\|_\infty\le\delta$.
A policy may choose ages causally, repeat an age, stop, and use a
private seed independent of the model, nuisance and Gaussian draws.
Its actions and output are jointly Borel. It makes at most $N$ heat
acquisitions. Let $\mathcal R(T,N,\delta,\sigma)$ be the infimum over
such policies of the supremum over $\theta\in\mathcal B$ and all
admissible $\eta$ of expected absolute loss for $\mathcal D(\theta)$.

There are $T_0,c,C>0$ such that for all $0<T\le T_0$, integers
$N\ge k$, and $\delta,\sigma\ge0$,
$$
c\min\!\left\{1,(\delta+\sigma/\sqrt N)\sqrt T\,e^{A/T}\right\}
\ \le\ \mathcal R(T,N,\delta,\sigma)\
\le C\min\!\left\{1,(\delta+\sigma/\sqrt N)\sqrt T\,e^{A/T}\right\}.
\tag{3}
$$
The constants can be taken uniformly over fixed schedules of order
$r$ whose transformed shifts are in a fixed compact subset of
$(0,\infty)$. An attaining design up to constants uses
$t_i=(T^{-1}+\zeta_i)^{-1}$ for fixed
$0=\zeta_1<\cdots<\zeta_k$ and balanced repetition counts.
The same bounds hold for full heat matrices with bounded error curves
in a fixed norm, and with independent Gaussian errors whose common
known per-acquisition covariance is uniformly comparable to
$\sigma^2$ times the identity in the normalized matrix space.
A known covariance may depend on the queried age.

If the numerical frequency data are prescribed in advance, the bounds
hold on their section of $\mathcal B$ whenever it meets
$\operatorname{int}\mathcal B$. The constants can be made uniform
over sections meeting a fixed smaller concentric ball. A section
touching only the boundary can be a singleton.

**Theorem 2 (Exact early measurements).** Fix any compact range of
transformed shifts in $(0,\infty)$. There is $T_1>0$ such that every
frozen schedule of $r$ frequency orders from that range and $h$
distinct heat ages in $(0,T_1]$, with $r+h\le d-1$, has differential
rank $r+h$ at every $\theta\in\Omega$. Augmenting by $\mathcal D$
raises the rank by one. In the noiseless experiment every Borel
causal policy of total informative order at most $d-1$ has zero
exact-success probability for $\mathcal D$ under every absolutely
continuous probability law on $\Omega$ and an independent seed.
Frequency orders and heat ages may be interleaved. The conclusion
includes a fixed frequency schedule followed by at most $k-1$ distinct
heat ages. Upon prescribing the numerical values of a fixed prefix,
the zero-success assertion holds for a prior with intrinsic density
on its smooth level in $\Omega$. For each frozen seed and each physical
baseline, arbitrarily close physical models give the same entire
transcript and different dissipation.

For a prescribed frequency schedule of order $r\le d-1$, any
$k=d-r$ distinct ages in $(0,T_1]$ together with that schedule
determine the entire law by a Borel decoder. Both exact statements
allow arbitrarily small spacings. For any individual fixed positive
frequency schedule a compact range can be chosen to contain its
transformed shifts.

## Scalar reduction and exact Gaussian asymptotics

Put $z=\sqrt{\tau s}$ and $f=z/\sinh z$ for $s>0$. On an interval
of length $a$ and conductivity $c$ the Laplace-domain endpoint flux
matrix has diagonal $c z\coth(az)$ and off-diagonal
$-c z\,\operatorname{csch}(az)$. This follows by solving $u''=z^2u$
with the two endpoint values. Summing on the core edges and loops
gives $f(L+h(s)M)$. In mass-normalized coordinates the old-port
response is therefore $N=f^{-1}J^\top(S+hI)^{-1}J$. The projection of
$Jx$ onto $W$ is $(e^\top x)v$. Thus $N$ reduces the line spanned by
$e$ and its orthogonal complement, with variable scalar
$n=f^{-1}m_\theta(h)$ on that line and common complementary block.

The normalized lead coefficients are
$$
a_\ell=\operatorname{sech}(\ell z),\qquad
b_\ell=\frac{\tanh(\ell z)}{\kappa z},\qquad
d_\ell=\kappa z\tanh(\ell z).
$$
If the normalized tip current is $I_{\rm tip}$ and the old-port
temperature is $X$, elimination on the lead gives tip temperature
$b_\ell I_{\rm tip}+a_\ell X$ and current
$a_\ell I_{\rm tip}-d_\ell X$ into the core. Consequently
$\widehat R_\theta=b_\ell I_p+a_\ell^2 N(I_p+d_\ell N)^{-1}$. Its
scalar on $e$ is $b_\ell+a_\ell^2 n/(1+d_\ell n)$, with positive
derivative in $m_\theta(h)$. Since $h'(s)>0$, taking derivatives
at a positive shift gives an invertible triangular change between
the two scalar prefixes. Full matrix prefixes give and are
reconstructed from these scalars and the known complementary block.
The response is positive definite at $s>0$ by the shifted energy form
and independence of the tip traces. Matrix Taylor inversion exchanges
response and admittance prefixes. All these conversions are Borel.

For the nonnegative form operator $\mathsf A$ and mass-normalized
tip trace $\mathsf C$, set $U=\mathsf C(\mathsf A+1)^{-1/2}$. The
edge trace inequality makes $U$ bounded. The response and heat are
the trace spectral multipliers $U(\mathsf A+1)(\mathsf A+s)^{-1}U^*$
and $U(\mathsf A+1)e^{-t\mathsf A}U^*$. The positive-time heat is
continuous, its scalar diagonal entries are nonnegative, and its
Laplace transform is the response by integration of the spectral
multipliers. The normalized heat difference of any two laws therefore
lies in the span of $ee^\top$, by Laplace uniqueness and continuity.
In physical coordinates the corresponding fixed direction is
$M_B^{-1/2}ee^\top M_B^{-1/2}$.

For a fixed schedule with distinct transformed shifts $u_l=h(s_l)$
and lengths $b_l$, set $\Pi_r(u)=\prod_l (u-u_l)^{b_l}$, with $\Pi_0=1$
when the prefix is empty.
For two laws sharing the exact prefixes,
$$
H=P_1 Q_0-P_0 Q_1
   =\Pi_r\sum_{j=0}^{k-1}\beta_j u^j.
\tag{4}
$$
Indeed, $Q_i(u_l)>0$, so contact of the law transforms to order $b_l$
is equivalent to divisibility of $H$ by $(u-u_l)^{b_l}$, and the
leading coefficients cancel to give $\deg H\le d-1$.
Equation (1) gives the exact difference
$$
\mathcal D_1-\mathcal D_0
    =\frac{\gamma \Pi_r(0)}{Q_0(0)Q_1(0)}\beta_0 .
\tag{5}
$$
The absolute multiplier is bounded above and away from zero on
$\mathcal B^2$ uniformly over the stated compact range of shifts.

For this pair of laws keep the denominators fixed. With $K=d_\ell/f$,
the scalar response difference is
$$
\frac{a_\ell^2}{f}\,
\frac{H(h)}{(Q_0(h)+KP_0(h))(Q_1(h)+KP_1(h))}.
\tag{6}
$$
The column for $\Pi_r(u)u^j$ can be inverted directly. Put
$$
x=e^{-z},\quad y=e^{-2\ell z},\quad c_0=D/2,\quad
X=c_0(1-x)^2,\quad Y=\frac{\kappa}{2}(1-x^2)\frac{1-y}{1+y}.
$$
Then $h=X/x$, $K=Y/x$ and
$a_\ell^2/f=2yx^{-1}(1-x^2)/(z(1+y)^2)$. Define
$$
F_i(x,y)=x^q\bigl(Q_i(X/x)+(Y/x)P_i(X/x)\bigr),\qquad
F_*=c_0^q+(\kappa/2)c_0^{q-1}.
$$
Both $F_i$ are analytic at the origin with common value $F_*>0$.
Since the physical polynomial coefficients are bounded, a common
closed bidisk of radius $R>0$ has $|F_i-F_*|\le F_*/2$
for all models. Thus the column in (6) is
$C_jz^{-1}y x^{d-r-j}W_j(x,y)$, where
$$
C_j=\frac{2c_0^{r+j}}{F_*^2},\qquad
W_j=\frac{1-x^2}{(1+y)^2}
 \frac{X^j\prod_l(X-u_l x)^{b_l}}{c_0^{r+j}}
 \frac{F_*^2}{F_0F_1}.
$$
Its Taylor coefficients $w_{j,mn}$ satisfy $w_{j,00}=1$ and
$|w_{j,mn}|\le C R^{-(m+n)}$ by Cauchy's estimate, uniformly in the
model pair and bounded shift lists of total order $r$. The estimate
allows roots to approach each other and also allows repeated roots.
At a repeated shift the informative order is the length of the
actual prefix supplied there.

For a length $v'>0$ the Gaussian Laplace identity is
$$
\mathcal L\!\left[(\pi\tau t)^{-1/2}
                  e^{-\tau(v')^2/(4t)}\right](s)
=z^{-1}e^{-v'z}.
$$
It follows from the Gaussian integral, or by differentiating with
respect to $v'$ and integrating by parts in $t$. Hence with
$$
L_j=2\ell+d-r-j,\qquad A_j=\frac{\tau L_j^2}{4},\qquad b=1/t,
$$
the exact heat column for (6) is
$$
\begin{aligned}
K_j(t)&=C_j(\pi\tau t)^{-1/2}e^{-A_j/t}(1+R_j(b)),\\
R_j(b)&=\sum_{m+n>0} w_{j,mn}
 \exp\!\left[-\frac{\tau}{4}
 ((L_j+m+2\ell n)^2-L_j^2)b\right].
\end{aligned}
\tag{7}
$$
In particular $A=A_0$ in (3). The Gaussian series converges normally
on compact positive-time intervals, since its lengths grow
at least linearly in $m+n$. At sufficiently large real $s$ the
absolute Laplace integrals sum by the double geometric series in
$e^{-z}/R$ and $e^{-2\ell z}/R$. The physical scalar heat has a finite
exponentially weighted absolute integral by its trace spectral
representation. Uniqueness of the Laplace transform identifies the
physical heat difference with $\sum_j\beta_j K_j(t)$ for all $t>0$.

For every fixed nonnegative integer $M$, there is $c_1>0$ such that
$$
\max_{0\le i\le M}|R_j^{(i)}(b)|=O(e^{-c_1 b})
\quad (b\longrightarrow\infty)
\tag{8}
$$
uniformly in the same parameters. Indeed, $L_j\ge2\ell+1$, so the
exponent gap for $m+n>0$ is at least
$\frac{\tau}{2}(2\ell+1)\min(1,2\ell)(m+n)$. Differentiation multiplies
by a fixed power of that gap, which is absorbed by half the
exponential decay for $b\ge1$. The remaining geometric series gives
(8). Normal convergence on a small complex coefficient neighborhood
of any model and on compact subsets of $\operatorname{Re}(1/t)>0$
also gives local joint analyticity of the scalar heat response in
the model and positive age, by using (6) with a fixed base law and
the empty prefix. The heat of that base law is analytic in positive
time by the trace spectral formula. For a coefficient tangent
$(U,V)$ along a frequency level with $UQ-PV=\Pi_r\sum_j\beta_j u^j$,
the difference numerator along
the affine line in that direction is exactly the displacement times
$UQ-PV$. Passing to the derivative gives (7) with the two denominators
equal. Thus (7)–(8) also hold for all the tangent columns.

## Proof of Theorem 1

At the stated ages the exact spacings are
$$
t_i-t_l=\frac{(\zeta_l-\zeta_i)T^2}
                  {(1+\zeta_i T)(1+\zeta_l T)}\quad(i<l).
$$
Let $\mathsf M_{ij}=K_j(t_i)$ and $\mathsf V_{ij}=e^{-A_j\zeta_i}$,
with $j=0,\ldots,k-1$. After dividing each row by
$(\pi\tau t_i)^{-1/2}$ and each column by $C_j e^{-A_j/T}$, the
matrix is $\mathsf V+O(e^{-c_1/T})$. Distinct real exponentials form a
Chebyshev system. One can factor the first exponential, differentiate,
and apply Rolle inductively to see that a nonzero combination of $k$
of them has at most $k-1$ distinct zeros. Thus $\mathsf V$ is
invertible. In particular, for $\zeta_i=(i-1)\zeta$ and $\zeta>0$ it
is the ordinary Vandermonde matrix on $e^{-\zeta A_j}$.
The exact leading determinant and row giving $\beta_0$ are
$$
\begin{aligned}
\det\mathsf M&\sim(\pi\tau T)^{-k/2}
 \Bigl(\prod_j C_j\Bigr)\det\mathsf V\,e^{-\sum_j A_j/T},\\
e_0^\top\mathsf M^{-1}
&=\frac{\sqrt{\pi\tau T}}{C_0}\,e^{A/T}
 \bigl[e_0^\top\mathsf V^{-1}+O(e^{-c_1/T})\bigr]\,
 \operatorname{diag}_{i}\bigl((1+\zeta_i T)^{-1/2}\bigr).
\end{aligned}
\tag{9}
$$
Here $e_0$ is the first coordinate vector in the column index.
The equivalents and errors are uniform in the model pair and in
the stated compact range. For $k=1$ the matrix $\mathsf V$ is $(1)$.
For arithmetic offsets, the entries of $e_0^\top\mathsf V^{-1}$
are the coefficients in ascending degree of the cardinal polynomial
$\prod_{j>0}(u-e^{-\zeta A_j})/(e^{-\zeta A_0}-e^{-\zeta A_j})$.
Equations (5) and (9) give the pairwise bound
$$
|\mathcal D_1-\mathcal D_0|
 \le C\sqrt T\,e^{A/T}
       \max_i |g_1(t_i)-g_0(t_i)|
\tag{10}
$$
on every common frequency level inside $\mathcal B$.

Use $N$ acquisitions and average the repetitions at each age, with
each count at least $\lfloor N/k\rfloor\ge N/(2k)$. The maximum
absolute discrepancy between the mean vector and the true vector is
at most $\delta+Z_{\max}$, where
$\mathbb E Z_{\max}\le C_k\sigma/\sqrt N$ by summing the mean absolute
values of the $k$ averaged Gaussian errors. At the observed frequency
values minimize the maximum heat residual over $\mathcal B$. The
model section is nonempty compact on valid data. Take the midpoint
of the maximum and minimum $\mathcal D$ among the residual minimizers.

To see that this decoder is Borel, call the frequency map $F$ and
the numerical data $(f_0,y_0)$. The minimum $m(f_0,y_0)$ is extended by
$+\infty$ on invalid inputs. Each finite sublevel of $m$ is the
projection, over the compact model space, of the closed set
where $F=f_0$ and the residual is at most the sublevel value. It is
therefore closed. With the model space restricted to the compact set
$\{\mathcal D\ge a\}$, the same argument shows that the restricted
minimum is Borel. On the valid set its equality to $m$ is exactly the
event that the largest target of a residual minimizer is at least $a$.
Using $\{\mathcal D\le a\}$ handles the smallest target. The midpoint
is Borel on the valid set, with any constant extension to its Borel
complement. Every minimizing heat vector is at distance at most
$2(\delta+Z_{\max})$ from the true heat vector in maximum norm.
Apply (10) and the fixed diameter of $\mathcal D(\mathcal B)$ to the
midpoint, then take expectations. This gives the upper bound in (3).

For the lower bounds, choose the center $(P_*,Q_*)$ of $\mathcal B$.
The linear map $(U,V)\mapsto UQ_*-P_*V$ from the coefficient tangents
$\deg U\le q-2$, $\deg V\le q-1$ to $\deg H\le d-1$ is an isomorphism.
Both spaces have dimension $d$. Coprimality forces $Q_*$ to divide
$V$ in the kernel, giving $V=0$ and then $U=0$. Solve for the target
polynomial $\Pi_r$. For a fixed interval of real $\lambda$ about zero the
line $(P_\lambda,Q_\lambda)=(P_*,Q_*)+\lambda(U,V)$ stays in
$\mathcal B$, has numerator difference $\lambda\Pi_r$ and matches
the given frequency schedule exactly. On a compact shift range the
coefficients of $\Pi_r$ and thus those of $(U,V)$ are bounded. The
physical DC gap is bounded above and below by positive constants
times $|\lambda|$ by (5). The whole heat difference is $\lambda K_0$.
Its maximum absolute value on $(0,T]$ is
$$
|\lambda| C_0(\pi\tau T)^{-1/2}e^{-A/T}
                [1+O(e^{-c_1/T})].
\tag{11}
$$
For small $T$ the column is positive and its logarithmic derivative
in $b$ equals $1/(2b)-A+R'_0(b)/(1+R_0(b))<0$ by (8). Thus its
maximum occurs at $t=T$, uniformly along the line.

For the deterministic lower bound use
$|\lambda|=a\min(1,\delta\sqrt T\,e^{A/T})$ with fixed sufficiently
small $a>0$. Assign to each hypothesis its signed half-difference
curve so that both observed means equal the midpoint at every age.
Equation (11) fits the error budget. Both hypotheses and curves are
fixed before the seed. With the same fresh Gaussian errors the
transcript distributions agree, including under adaptive queries
and stopping. The triangle inequality gives worst-case expected loss
at least half the DC gap.

For the Gaussian lower bound take zero bias and, if $\sigma>0$, use
$|\lambda|=a\min(1,\sigma\sqrt T\,e^{A/T}/\sqrt N)$. At a common history
and seed the policy makes the same next decision. A genuine Gaussian
acquisition contributes conditional relative entropy equal to its
squared mean gap divided by $2\sigma^2$. Pad stopped runs by a common
dummy output and use the relative entropy chain rule, including the
seed with its common law. By (11) the total relative entropy is at
most a constant times $a^2$. Take $a$ small enough that Pinsker's
inequality gives total variation at most $1/2$. The common part of
the two transcript distributions then has mass at least $1/2$.
Integrating the triangle inequality on this part bounds the maximum
expected loss below by one quarter of the target gap. The maximum of
the deterministic and Gaussian lower bounds gives (3), since
$\max(\min(1,x),\min(1,y))\ge\min(1,x+y)/2$ for $x,y\ge0$.

On a prescribed frequency section meeting the interior one starts
the same line at an interior point of that section. Taking these
points in a smaller concentric ball gives a uniform distance to the
boundary, and compactness bounds the inverse polynomial map
uniformly there. For the boundary example, a single value $m(u)=c$
cuts coefficient space by the affine hyperplane $P(u)-cQ(u)=0$.
A small closed ball inside the chart tangent to this hyperplane at a
physical model has a singleton section for that answer.

For full heat matrices the known scalar projection controls the
projected bias and variance by fixed constants. The signed midpoint
curves are realized in the fixed physical matrix direction
$M_B^{-1/2}ee^\top M_B^{-1/2}$. The Gaussian conditional relative
entropy is half the squared Mahalanobis norm of the mean gap, which
is bounded by its squared norm times $C/\sigma^2$ from the lower
covariance bound.
These changes only modify constants. The two-sided rate yields
consistency precisely when
$(\delta+\sigma/\sqrt N)\sqrt T\,e^{A/T}$ tends to zero along the
parameters of (3). At a fixed positive amplification level $u_*$,
write $\epsilon=\delta+\sigma/\sqrt N$ and $H_*=\log(1/\epsilon)$.
The early solution of $\epsilon\sqrt T e^{A/T}=u_*$ satisfies
$$
\frac{A}{T}
=H_*+\tfrac12\log H_*+\log(u_*/\sqrt A)
  +O\!\left(\frac{\log H_*}{H_*}\right)\qquad(\epsilon\downarrow0).
$$
Indeed the equation for $v_*=A/T$ is
$v_*=H_*+\tfrac12\log v_*+\log(u_*/\sqrt A)$, whose large solution
first gives $v_*/H_*\to1$ and then the displayed expansion.

## Proof of Theorem 2

At a fixed model the same coefficient isomorphism used above gives
the transform differential $(UQ-PV)/Q^2$. Multiplication by $Q^{-2}$
is an invertible triangular map of each positive-shift jet. Hermite
interpolation gives rank $r$ for the frequency rows, since their
prescribed jets can already be matched by polynomials of degree
less than $r$ (with the empty case understood). Their tangent kernel
corresponds to $\Pi_r$ times the polynomials of degree at most $d-1-r$.
On that kernel use the columns $\Pi_r(u)u^j$ for $1\le j\le h$, which
are available because $r+h\le d-1$. Their DC differentials vanish.

Remove the positive common heat scale $(\pi\tau t)^{-1/2}$ and use
reciprocal time $b=1/t$. Each selected column is
$u_j(b)=C_j e^{-A_jb}(1+R_j(b))$. For an initial subfamily of $m$
columns, the Wronskian in increasing column order has leading form
$$
\operatorname{Wr}(u_{j_1},\ldots,u_{j_m})(b)
=\left(\prod_{\nu=1}^m C_{j_\nu}\right)
 e^{-b\sum_\nu A_{j_\nu}}
 \left[\prod_{\nu<\mu}(A_{j_\nu}-A_{j_\mu})+O(e^{-c_1 b})\right].
\tag{12}
$$
To obtain (12), differentiate using (8), factor out the column
scales, and use the Vandermonde determinant of the powers of
$-A_{j_\nu}$. The $A_j$ are strictly decreasing, so all the leading
coefficients are positive. Uniformity in (8) and the finite possible
numbers of rows give one threshold for the entire compact shift
range and the entire physical chart. In particular all initial
Wronskians stay nonzero throughout the interval $[1/T_1,\infty)$.

For completeness, if the leading Wronskians of $u_1,\ldots,u_h$
are nonzero on an interval then $u_1$ is nowhere zero. The common
factor rule for a Wronskian, followed by expansion of its constant
column after division, gives
$$
\operatorname{Wr}(u_1,\ldots,u_m)
=u_1^m\operatorname{Wr}((u_2/u_1)',\ldots,(u_m/u_1)').
$$
The common factor rule follows by Leibniz's formula as a lower
triangular change of derivative rows. By induction, a nonzero
combination of the differentiated ratios has at most $m-2$ distinct
zeros. If a combination of the original functions uses any column
other than the first, divide by $u_1$ and apply Rolle to bound its
distinct zeros by $m-1$. A nonzero multiple of $u_1$ has none.
The distinct-node evaluation matrix is consequently invertible on
the entire early interval. This proves full heat rank on the chosen
columns, including when the nodes approach one another.

The column $\Pi_r(u)$ itself has nonzero DC differential by (5) on
the diagonal. Subtract a combination of the other $h$ columns with
the same heat differential. The resulting tangent preserves all
observations and varies DC. This proves the two rank statements,
with the empty heat block allowed. Apply (12) also to columns
$j=0,\ldots,k-1$ of the two-law kernel of (7). Their invertible
evaluation matrix shows that equality of the $k$ heat values and
the prescribed frequencies forces $H=0$ in (4). The ordered poles
and residues then agree. For each such fixed schedule the inverse
is Borel, since the continuous injective observation map has a
continuous inverse on each compact set of a countable compact
exhaustion of $\Omega$ and the compact images cover the valid data.

To treat measurable causal schedules, fix the seed. Replay a batch
of frequency orders one unseen scalar at a time in prefix order.
The pending orders are determined at the start of the batch and
the full matrix answer is reconstructed at its end. Exact repeats
can be replayed from the cache. Through any cache-only stretch, the
existence and first position of a new acquisition or a stop are
Borel by countable search. A measurable output on an infinite
cache-only tail is determined by the cache and the seed. During
replay choose a Borel default whenever a numerical history leads
to an action outside the specified schedule or budget. After
stopping or on such a tail, pad to $d-1$ scalar answers with unused
distinct ages from a fixed countable subset of $(0,T_1]$. For a
given early window the padding may be taken inside that window.
The original output is Borel in the padded answers. The frozen
schedule after each acquisition consists of distinct heat ages
and longest prefixes at distinct frequency shifts. For a fixed
initial numerical prefix one starts from its frozen level and
pads only the remaining rows.

For a fixed schedule $p'$ of $m$ scalar rows let $F_{p'}$ be its
observation map and let
$J_{p'}=(\det(D_\theta F_{p'}D_\theta F_{p'}^\top))^{1/2}$, with
$J_{p'}=1$ for no rows. Its coarea kernel on $F_{p'}=y$ integrates
with respect to $d\mathcal H^{d-m}/J_{p'}$. This integral is Borel
in $(p',y)$ for every nonnegative Borel integrand of the schedule,
values and model. To see this, split by the finite row patterns of
types, coincidences and prefix lengths. The remaining shift and
age coordinates are real parameters and the observations are
jointly smooth in these coordinates and the model. On a chart
with invertible pivot block $A'$ of $D_\theta F_{p'}$, use inverse
coordinates $(p',F_{p'}(\theta),\theta_{\rm free})$. With free block
$B'$, the graph derivative is $-(A')^{-1}B'$. Its area factor is
$(\det(I+((A')^{-1}B')^\top(A')^{-1}B'))^{1/2}$. The row Gram
Jacobian is this area factor times $|\det A'|$, by the rectangular
determinant identity. Therefore the integral in those coordinates
has weight $1/|\det A'|$ against ordinary free-coordinate volume.
A countable chart cover and a Borel partition give the kernel
by integration of Borel functions. Substituting a Borel causal
schedule in this kernel requires no differentiation of the rule
that chooses the schedule.

For a chart density $\pi(\theta)$, start with ordinary integration
in $\theta$. At a frozen numerical history $y$ with schedule $p'(y)$,
restrict the next row $f_y$ to the current frozen level.
The enlarged rank gives a nonzero tangential gradient there.
The row Gram identity multiplies $J_{p'(y)}$ by
$\|\nabla_{\rm level} f_y\|$ to give the enlarged factor. Scalar coarea
on the level therefore proves inductively that the joint integration
measure for answers and model is $dy$ times
$\pi(\theta)d\mathcal H^{d-m}/J_{p'(y)}$ on the frozen level. This
argument also starts with an intrinsic density on a prescribed
frequency level, using coarea within that level for all subsequent
rows. On every final frozen level the target is a submersion by
the augmented rank. Each level of the target is intrinsic-volume
null, including when the frozen level has dimension one. At fixed
history the Borel decoder chooses a single number, so the exact
success indicator has zero integral on each frozen level. Integrating
over the history and then the independent seed proves the claim.

Finally, at a deterministic baseline the implicit function theorem
and the augmented rank give a local curve along the final frozen
level with nonzero variation of the target. Equality of all frozen
answers replays the decisions of the policy at each step, including
repeats and stopping. Hence the points of this curve give physical
same-transcript siblings at arbitrarily small distance. Full exact
tip DC admittance would determine $\mathcal D$ by taking the
balanced inverse, so the exact obstruction also applies to that
matrix. All scalar conclusions also hold after multiplying by $C_*$.

## Source attribution

The metric realization and normalized lead response are those of
*Passive Metric-Graph Diffusion*, Theory #151, §§1, 6, 8 and 12.
The companion *Exact reconstruction by any split of frequency and
early heat* gives the earlier two-variable Gaussian column expansion.

The companion's exact recovery and matching rank for fixed early schedules
are published in §19 of *Passive Metric-Graph Diffusion*. Its deterministic
minimax result for a fixed schedule appears in §20.
[Theory #162](https://github.com/the-omega-institute/trureturing-source-theories/pull/162)

## 追加锚（本行以下为增补区）
