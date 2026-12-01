# Dimension-free occupation transfer for Wu's signed cubic inequality

This continuation of §39 treats Wu v1 (3.54) at $s=3$. [§40 entry](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#40-dimension-free-occupation-transfer-for-wus-cubic-inequality) · [Pinned §39][wu40-39] · [Wu v1 (3.54)–(3.55)][wu40-wu]

## 40.1. Statement

Let $R$ be the cube root of the maximum allowed Gibbs odds. Let
$1\le t\le R<\infty$ be the cube-root odds of a selected spin. Write

$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
\gamma_t=\frac{9}{4(1+t^3)},\qquad
\alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\quad \alpha(1)=\frac12.
$$

Use $\alpha=\alpha(R)$, exactly Wu's $\alpha_3^\ast(3\log R)$. Put the
selected spin first with the untwisted jump $e\otimes I$,
$e=|0\rangle\langle1|$. Let $B$ be its finite environment and write the
complex trace-one PSD state as

$$
\rho=\begin{pmatrix}A_0&C\\ C^\ast&A_1\end{pmatrix},\quad
P=\operatorname{diag}(A_0,A_1),\quad
q=\operatorname{Tr}A_0,\quad m=(q,1-q),\quad \sigma_i=A_i/m_i\quad(m_i>0).
$$

To interpret a full deficit equip the state with a compatible signed-spin
environment generator and a faithful product reference $D_B$. Genuine inert
matrix factors may be included with any faithful reference and zero generator.
Each signed jump is then tensored with the identity on the inert factor.
Let $E_B^{\rm phys}$ be the sum of the actual signed environment energies on
the joint system, and $E_B$ their restricted counterpart on $B$. Define
$$
\begin{aligned}
\delta_B(\sigma)&=E_B(\sigma)-\alpha D_{\rm rel}(\sigma\Vert D_B),\\
C_B(P)&=\sum_{i:m_i>0}m_i\delta_B(\sigma_i),\\
J_B(\rho)&=E_B^{\rm phys}(\rho)-E_B^{\rm phys}(P).
\end{aligned}
$$

The states $\sigma_i$ are the actual normalized diagonal blocks. For an
inert-only environment of reference $\tau$,
$$
C_B(P)=-\alpha\sum_{i:m_i>0}m_iD_{\rm rel}(\sigma_i\Vert\tau),
\qquad J_B(\rho)=0.
$$
Fixing the ordinary inert marginal to $\tau$ still gives
$C_B(P)=-\alpha I(\mathrm{occupation},\mathrm{inert})_P$, which can be
negative. This mutual information is the Holevo information of the inert
ensemble conditioned on the classical occupation register.

**Theorem 40.1 (Dimension-free occupation transfer).** For any finite
auxiliary dimension and $R\ge t\ge16$, the active remainder
$E_t(\rho)-\alpha[k_t(q)+H]$ strictly exceeds $L_t(q)$ on the occupation
sectors below, with $H=D_{\rm rel}(\rho\Vert P)$ and
$k_t(q)=D_{\rm KL}((q,1-q)\Vert\operatorname{diag}d_t)$. For a full
physical deficit as specified above this gives
$$
\Delta(\rho)>C_B(P)+J_B(\rho)+L_t(q). \qquad (A)
$$

- $L_t(q)=\gamma_t/2$ for $7/20\le q\le1$.
- $L_t(q)=\gamma_t/300$ for $0\le q\le9/(50t^3)$.
- $L_t(q)=\gamma_t/40$ for $0\le q\le1/(6t^3)$.
- $L_{16}(q)=1/100000$ for $0\le q\le1/23000$.

Take the maximum of the applicable bounds when they overlap.
The Jensen gain J_B(rho) is nonnegative. Thus certified nonnegative
conditional deficits at the common cap imply the strict physical (3.54)
on any of these sectors with any number of active auxiliaries, any rank
and all complex joint coherences allowed by PSD. In two active modes the
conditional deficits are nonnegative by Wu's one-qubit theorem. Then the
upper cut in §39.2 improves from $7/15$ at $R=t=16$ and from $47/100$ in
the uniform $R=t\ge16$ case to $7/20$, with floor $\gamma_t/2$. Both
previous low cuts retain their floors and the $9/(50t^3)$ cut extends the
low sector at floor $\gamma_t/300$. [Pinned §39][wu40-39]

**Theorem 40.2 (Matched bases and weighted overlaps).** For $1\le t\le R$
and arbitrary finite $B$, suppose $A_0,A_1$ have orthonormal eigenbases
$(a_j),(b_j)$ and $C=\sum_j c_j|a_j\rangle\langle b_j|$. Let $S_j$ be the
logical two-by-two block of $\rho$ on the span of $|0,a_j\rangle$ and
$|1,b_j\rangle$. If the $S_j$ can be ordered in Loewner order in their logical coordinates,
or if the exact weighted overlap test $G\ge0$ of §40.5 holds, the active
remainder is at least $\sum_{j:M_j>0}M_j\delta_t(S_j/M_j)+\alpha I_{\rm cl}$.
For a full physical deficit this gives
$$
\Delta(\rho)\ge C_B(P)+J_B(\rho)
+\sum_{j:M_j>0}M_j\delta_t(S_j/M_j)+\alpha I_{\rm cl}. \qquad (B)
$$

Here $M_j=\operatorname{Tr} S_j$, $\delta_t$ is the one-qubit deficit at
$\alpha$, and $I_{\rm cl}$ is the classical mutual information for the mass
table whose $j$-th column contains the two diagonal entries of $S_j$.
If both diagonal blocks have rank at most one, the Loewner test always
holds by the support argument in §40.5. The auxiliary Jensen gain, the
one-qubit deficits and $I_{\rm cl}$ are nonnegative. The sign of
$C_B(P)$ depends on the actual conditional states $\sigma_i$.

The occupation and matched-bases estimates for the active remainder can
be tested separately on any finite input, pre-trace dilation or output.
For (A) or (B) as a full physical deficit, that state must have its own
compatible generator and faithful product reference as above. The
conditional sum and Jensen gain refer to that state. Channel admissibility
alone supplies (10) and (11). An arbitrary Stinespring isometry can give
a singular image reference on its full codomain. An output passing a test
certifies its own remainder. §40.6 gives an exact comparison of the active
terms and an obstruction to exact bounded-dimensional compression.

## 40.2. Physical normalization and conditional identity

In Wu's signed recursion (3.20)-(3.27), the selected spin is the
last-added one. Its jump is e tensor I. For each other spin j the
full jump is diag(V_j,epsilon_j V_j). The restricted jump V_j is the
signed jump on the other spins, and epsilon_j is the exchange sign with
the selected spin. This follows by conjugating the restricted generator
by diag(I,u) from (3.24), since u conjugates V_j to epsilon_j V_j.
One can choose the selected spin by ordering it last in the recursion.
An adjacent interchange of occupations is the usual swap with factor
-1 on |11> for a negative pair. It transports the jumps by common
conjugation and transports the product Gibbs reference.

For each jump J at odds v, the positive generator term is
2a_v K_J+2b_v K_(J*), with a_v=(1+v^3)^(-1), b_v=v^3 a_v and
K_J(X)={J*J,X}/2-J*XJ. With $G_{\rm Gibbs}=(d_t\otimes D_B)^{1/6}$, here abbreviated $G$, and $Y=GXG$,
G J G^(-1)=v^(-1/2) J. The cubic energy factor in v1 is 9/8.
For S in trace-one density coordinates the resulting energy is

$$
\begin{aligned}
E_v(S;J)=\gamma_v\big[&\operatorname{Tr}S(v^3JJ^\ast+J^\ast J)
-v^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^\ast)\\
&-v\operatorname{Tr}(S^{1/3}JS^{2/3}J^\ast)\big].
\end{aligned}\qquad (1)
$$

Indeed, the anticommutators give the affine trace, and the two
sandwiches carry the squared Gibbs-conjugation ratios v and 1/v.
In the eigenbasis of S^(1/3) the cost per squared jump entry with
roots x,y at target and source is gamma_v(vx-y)^2(vx+y). For the
physical observable X>=0, X!=0, S=Y^3/Tr Y^3. Its exact physical
deficit is Tr Y^3 times Delta(S), with

    Delta(S)=E_t(S;e tensor I)+E_B^phys(S)
                       -alpha D_rel(S||d_t tensor D_B).

Conversely X=G^(-1) S^(1/3) G^(-1) realizes every density S. All traces
are ordinary, logs natural, and zero eigenvalues use the continuous
entropy convention. X=0 satisfies (3.54) by homogeneity.

Let H=D_rel(rho||P)=Tr rho log rho-Tr P log P and
k_t(q)=D_KL(m||diag d_t). The support inclusion rho<=2P follows
from rho+Z rho Z=2P with Z=diag(I,-I). Expanding the product reference
and the block logarithms proves the entropy chain rule, including at
zero masses. Both signs of each other jump yield the same energy on
its own block. Hence $E_B^{\rm phys}(P)=\sum_i m_i E_B(\sigma_i)$.

**Lemma 40.3 (Actual signed conditional identity).** For every finite
physical state in §40.1, $J_B(\rho)\ge0$ and
$$
\Delta(\rho)=C_B(P)+J_B(\rho)+E_t(\rho)-\alpha[k_t(q)+H]. \qquad (2)
$$

The entropy and energy splits just proved give (2). Each energy (1) is
convex in S by Lieb joint trace concavity of the
mixed terms. Pinching is the average under conjugation by Z, and every
jump is invariant up to a global sign under that conjugation. Thus
each physical energy is nondecreasing from P to rho, proving J_B>=0.
This is the conditional identity of Theory #194 §39.1. [Pinned §39][wu40-39]

## 40.3. Coherence estimate independent of environment dimension

Write sqrt(rho)=[[L_0,B_01],[B_01*,L_1]], and put v=||B_01||_2^2,
where ||.||_2 denotes the Hilbert-Schmidt norm. Set m_0=q, m_1=1-q.
For each occupation block we have

    Tr[((rho^(2/3))_ii)^(3/2)] <= m_i-v/2,
    Tr[((rho^(1/3))_ii)^3]     <= m_i-v.                     (3)

For the first inequality, let w run through a compression eigenbasis
of (rho^(2/3))_ii. In the spectral measure of rho at w set
x=<w,rho w>, y=<w,sqrt(rho) w>. Scalar Holder gives
<w,rho^(2/3)w> <= y^(2/3) x^(1/3). After raising to 3/2, the defect
is at least x-y sqrt(x) >= (x-y^2)/2 since the difference of these
bounds is (sqrt(x)-y)^2/2. For the second inequality use a compression
eigenbasis of (rho^(1/3))_ii. Monotonicity of scalar power means gives
<w,rho^(1/3)w>^3 <= y^2. In either basis x-y^2 is the variance of
sqrt(rho) at w. It contains the squared norm of the out-of-block
component because w lies in the occupation plane. Its sum in either
basis is at least ||B_01||_2^2. This proves (3), with no inverse or
spectral floor. In particular m_i>=v.

For t fixed define, for 0<q<1,

    omega=((1-q)/q)^(1/3),
    e_t(q)=gamma_t (t q^(1/3)-(1-q)^(1/3))^2
                      (t q^(1/3)+(1-q)^(1/3)),
    K_t(q)=(gamma_t/9)[t^2(omega+omega^(-2))
                                +t(omega^(-1)+omega^2)].

The jump e tensor I makes the mixed traces Tr[(rho^p)_00
(rho^(1-p))_11]. By Schatten Holder and (3), the p=2/3 trace is
bounded above by (q-v/2)^(2/3)(1-q-v)^(1/3), and the p=1/3 trace
by (q-v)^(1/3)(1-q-v/2)^(2/3). Concavity of the weighted geometric
means bounds each by its tangent at (q,1-q). Inserting these tangents
into (1) gives

    E_t(rho) >= e_t(q)+3 K_t(q) v.                          (4)

At q=0,1 use E_t>=e_t and v=0. The coefficient 3 K_t comes from
(2/3)(v/2)=(1/3)v for the first tangent and the analogous second
one. This replaces the dimension-dependent Frobenius comparison of
rho's coherence with a bound on the coherence of sqrt(rho).

Let c=||C||_1. Since C=L_0 B_01+B_01 L_1, the Schatten product
inequality and Tr rho=1 give

    c <= (||L_0||_2+||L_1||_2) sqrt(v) <= sqrt(2 v(1-2v)).   (5)

The two entropy caps are

    H <= h(q),  H <= log(1+2c) <= b(v),
    h(q)=-q log q-(1-q) log(1-q),
    b(v)=log(1+2 sqrt(2v(1-2v))).                           (6)

For the first, the isometry recording the occupation to a two-state
register has joint entropy S(rho) and marginal entropies S(P), h(q).
Araki-Lieb gives S(P)-S(rho)<=h(q). For the second, let
Q=P+diag((CC*)^(1/2),(C*C)^(1/2)). In singular-vector bases of C,
Q-rho is a direct sum of positive scalar two-by-two blocks, so
rho<=Q. On the support, log monotonicity gives
D_rel(rho||Q/Tr Q)<=log Tr Q. The exact entropy split for this
block diagonal reference is D_rel(rho||Q/Tr Q)=H+D_rel(P||Q/Tr Q).
This proves (6) with singular states obtained by restriction or
continuity. No bound on a rank or least eigenvalue was used.

Since the reciprocal alpha(t)^(-1) is (2 beta/9)[coth(beta/6)+
coth(beta/3)] for beta=3 log t, the monotonicity of x coth(x) gives
alpha(R)<=alpha(t) for R>=t. Both k_t and H are nonnegative. Thus (2),
(4), and (6) give the scalar lower bound

    Delta(rho)-C_B(P)-J_B(rho)
       >= f_t(q)+3K_t(q)v+alpha(t) max(0,h(q)-b(v)),        (7)
    f_t(q)=e_t(q)-alpha(t)[log(1+t^(-3))+3q log t].

At the occupation endpoints the RHS is interpreted as f_t(q).
The identity used is k_t(q)+h(q)=log(1+t^(-3))+3q log t. Equations
(2)-(7) hold on the whole parameter domain regardless of whether
any numerical occupation cut is used.

## 40.4. Uniform rational occupation cuts

The expansion used in Theory #194 §39.2 is

    f_t(q)/gamma_t = c_t + t^2 q(1-omega)+t q(1-omega^2)-d_t' q,
    c_t=1-(alpha(t)/gamma_t)log(1+t^(-3)),
    d_t'=t(4t+2)/(t^2+t+1)<4.                              (8)

The coefficient d_t' in (8) is a scalar. With
alpha(t)<=alpha(16)<253/1000<13/50 and log(1+x)<=x,
c_t>22/25 for t>=16. The log2 bounds and all strict rational tests
below are replayed in §40.8.

Upper occupation. Put q_0=7/20, q_1=13/25, v_0=29/200 and
ell_t=(5/8) gamma_t(t^2+t). Both omega+omega^(-2) and
omega^(-1)+omega^2 are at least 3/(2^(2/3))>15/8, by AM-GM.
It follows that 3K_t(q)>=ell_t. Also ell_t<=alpha(t)/2.
Indeed log t<=(11/60)t for t>=16 by differentiation and the value
at 16, and (t^2-1)/(t^2+t+1)>9/10 there. Together these imply
alpha(t)/gamma_t>=(18/11)t^2. Now
(5/8)(1+1/16)<9/11, which proves the desired comparison.

For q_0<=q<=q_1, binary entropy satisfies h(q)>=h(q_0)>
log(191/100)>b(v_0). The first strict comparison follows by taking
logs in (20/7)^7(20/13)^13>(191/100)^20. For the second use
2v_0(1-2v_0)<(91/200)^2. On 0<v<=v_0,

    b'(v)=2(1-4v)/[sqrt(2v(1-2v))(1+2 sqrt(2v(1-2v)))]
           >= 2(1-4v_0) > 1/2.

The denominator is at most one. By integration and continuity at
zero, h(q)-b(v)>(v_0-v)/2 for v<=v_0. Therefore the two terms after
f_t in (7) total at least ell_t v_0, also when v>=v_0 by (4).

The function f_t is increasing on [q_0,1]. On the open interval
omega<123/100, since (123/100)^3>13/7. The derivatives of
q(1-omega) and q(1-omega^2) are
1-(2/3)omega+(1/3)omega^(-2) and
1-(1/3)omega^2+(2/3)omega^(-1). They are respectively at least
9/50 and positive on the interval. With t>=16 and d_t'<4 this
proves the monotonicity. At q_0, (8) gives

    [f_t(q_0)+ell_t v_0]/gamma_t
       > (81/8000)t^2-(8889/100000)t-13/25.

The polynomial is increasing for t>=16 and equals 4061/6250>1/2
at 16. For q>=q_1 use omega<=39/40 and (8) to get
f_t(q)/gamma_t>22/25+q(t^2/40-4)>1/2. This includes q=1 by
continuity and proves the upper occupation bound.

Lower occupation. The function e_t is convex, since it is affine
minus two positive multiples of concave weighted geometric means.
It is nonnegative with zero at q=(1+t^3)^(-1). The linear term
subtracted in f_t has positive slope. Hence f_t decreases up to
q_* = 9/(50 t^3), which is below that zero of e_t. At this cut

    5646/10000 < t q_*^(1/3) < 5647/10000,
    (1-q_*)^(1/3) > 9999/10000.

The entropy field in f_t, divided by gamma_t, is at most
[(4/9)(253/1000)+9/50](1+16^(-3)). For the q-linear term use
3 alpha(t) log t <= 9/4. Lower-bounding the square and the positive
sum in e_t gives

    f_t(q_*)/gamma_t
       > ((9999-5647)/10000)^2 ((9999+5646)/10000)
           - [(4/9)(253/1000)+9/50](1+16^(-3))
       = 6838120919/1800000000000 > 1/300.

Applying the same test at 1/(6t^3) with the cube-root bracket
(550/1000,551/1000) and alpha<=13/50 gives a lower bound
540559804447/18000000000000>1/40, as in #194. The exact #194
replay gives f_16(1/23000)>1/100000. This uses only f_16 and the
same decreasing scalar function, so it passes unchanged to every
finite B. §40.8 certifies this scalar inequality independently.

## 40.5. Transfer of the matched-bases sector

In the bases of Theorem 40.2 put W_ij=|<a_i,b_j>|^2, which is doubly
stochastic. For p=1/3,2/3 put u_i^(p)=(S_i^p)_00 and
z_i^(p)=(S_i^p)_11 in logical coordinates. The sum of the true
active mixed traces in (1) is given termwise by

    Tr(rho^p (e tensor I) rho^(1-p) (e* tensor I))
       = sum_ij u_i^(p) z_j^(1-p) W_ij.                    (9)

Thus the exact energy difference from sum_i E_t(S_i;e) is

    G = gamma_t sum_{p in {1/3,2/3}} t^(3p)
         sum_ij u_i^(p) z_j^(1-p) (1_{i=j}-W_ij).

The exact criterion for the energy comparison is $G\ge0$. In environment
dimension two it reduces to $(1-\lambda)G_t\ge0$, as in (12)–(13) of Theory #194. Under the stated Loewner ordering,
operator monotonicity gives equally ordered sequences u_i^(p) and
z_i^(1-p). Rearrangement over each permutation and the Birkhoff
representation of W prove that each summand indexed by p is
nonnegative, including repeated and zero blocks.

Let x_ij be the diagonal mass in row i and column j of the logical
blocks. Direct-sum entropy gives

    sum_{j:M_j>0} M_j D_rel(S_j/M_j||d_t) = k_t(q)+H+I_cl,
    I_cl=sum_{ij:x_ij>0} x_ij log[x_ij/(m_i M_j)].

In fact both sides without the classical mutual information differ
by exactly the entropy of the two margins minus the entropy of the
joint table. Inserting the identities in (2) proves (B), with the
additional exact term G. Wu's Theorem 3.1 at the exact coefficient
alpha(t), followed by alpha(R)<=alpha(t), certifies each one-qubit
logical deficit. If A_0,A_1 have rank at most one, then PSD implies
C acts between their support lines. Choose these lines as the first
pair of eigenvectors, completing either zero block arbitrarily.
Only one logical block can be nonzero, so the Loewner test applies
at every environment dimension. The condition permits arbitrarily
many distinct nonzero coherent logical blocks as well.

The audit gives a matched example with $G<0$. Take
$A_0=A_1=\operatorname{diag}(a,b)$, $a=3/8$, $b=1/8$, and
$C=\sqrt{ab}|0\rangle\langle1|$. The nonzero $C$ forces the reversed
pairing. The two logical blocks are the rank-one matrix with diagonal
$(a,b)$ and coherence $\sqrt{ab}$, and $\operatorname{diag}(b,a)$.
The first block has eigenvalues $1/2,0$. For $p=1/3,2/3$, its $00$ entry
after taking the power is $2^{1-p}a>b^p$ and its $11$ entry is
$2^{1-p}b<a^p$. The overlap swaps the two labels, so the product of
opposed diagonal differences is strictly negative at both powers.

## 40.6. CPTP transfer and obstruction to exact bounded compression

Let Lambda be any finite-dimensional auxiliary CPTP map, and put
rho'=(id tensor Lambda)(rho), P'=(id tensor Lambda)(P). Trace
preservation fixes q and gives sigma'_i=Lambda(sigma_i) for all
positive masses. The active energy and occupation entropy obey

$$
E_t(\rho')\le E_t(\rho),\qquad H'=D_{\rm rel}(\rho'\Vert P')\le H. \qquad (10)
$$

For the energy proof use any Stinespring isometry V for Lambda.
With W=I tensor V, all positive powers of W rho W* are W rho^p W*
on its range and vanish on the complementary space. The active
jump intertwines W. Hence the isometry preserves the active
energy. Twirl the dilation factor that is traced out in Lambda
by its unitaries. The jump is fixed and (1) is convex, so twirling
can only lower active energy. The twirled state is rho' tensor I/d
with d the dimension traced out. The powers in each mixed term
multiply to I/d on that factor, and tracing it leaves exactly
E_t(rho'). The second inequality in (10) is relative entropy DPI
for this same channel and the same input pinch.

In particular, an exact identity for the active remainder of (2) is

$$
E_t(\rho)-\alpha[k_t(q)+H]
=E_t(\rho')-\alpha[k_t(q)+H']
+[E_t(\rho)-E_t(\rho')]-\alpha[H-H']. \qquad (11)
$$

The two losses in (11) have opposing signs in the deficit. The
certificates in §§40.3–40.4 hold for the original state using its
own sqrt(rho), and for each compressed state using its own sqrt(rho').
No compatibility between Lambda and the signed auxiliary generator
is needed. The conditional sum and the auxiliary Jensen gain in
(2) stay evaluated on the physical state on which the deficit is
claimed. In particular (11) does not assign a physical Gibbs
reference to a general channel output or substitute a channel
output for a conditional state in the input deficit.

**Proposition 40.4 (Exact CPTP compression obstruction).** For every
$m\ge2$, the following faithful likelihood family has strictly smaller
active remainder under every auxiliary CPTP map to dimension $k<m$.
The occupation and its entropy terms are preserved. For each fixed
$(m,k)$ the active energy loss has a positive infimum over these maps.

For the explicit family put

    p_i=2i/[m(m+1)],    u_i=1/m  (1<=i<=m),
    sigma_0=diag(p_i), sigma_1=diag(u_i),
    rho=P=diag(q sigma_0,(1-q) sigma_1), q=7/20.

This is faithful and is a physical normalized cubic density when
m=2^N for an arbitrary signed N-spin environment at any allowed
odds. Its normalized conditional states are precisely sigma_0 and
sigma_1 and its exact deficit is C_B(P)+E_t(P)-alpha k_t(q), since
both H and J_B vanish. For every channel with output dimension
k<m, E_t((id tensor Lambda)(P)) is strictly smaller than E_t(P).
The occupation entropy k_t is unchanged and H'=0. Thus keeping
the true conditional contribution and computing the active part
on a bounded-dimensional CPTP image cannot in general be exact.

Proof of strictness. The two mixed traces in (1) are the positive
mass factors q^p(1-q)^(1-p) times the Petz overlaps
Q_p(sigma_0,sigma_1)=Tr sigma_0^p sigma_1^(1-p), p=1/3,2/3.
For each p the overlap increases under Lambda by (10)'s twirling
argument applied separately to the two input blocks. Equality for
either overlap implies CPTP recovery of both states, by the finite
Petz equality theorem for the standard f-divergence with f=-x^p
(Theorem 3.18, (iv) implies (iii)). Here -x^p is operator convex,
its representing measure has infinite support by the scalar power
resolvent representation, and both inputs are faithful. The two
outputs have the same support by comparison with positive multiples
of the identity at input. Apply the theorem on that common support
and extend the recovering map on its complement by state replacement.
[Hiai–Mosonyi, Theorem 3.18](https://arxiv.org/html/1604.03089#S3.Thmthm18)

To see why recovery requires k>=m, write S_i=Lambda(|i><i|) and
measure the recovering channel's output in the original diagonal
basis. The resulting POVM (M_j) on the channel output defines the
column-stochastic matrix K_ji=Tr(M_j S_i). Recovery implies Kp=p
and Ku=u. For each row with positive output probability, the
output likelihood ratio is the u_i K_ji-weighted average of the
input ratios p_i/u_i. For the strictly concave function x^p,
classical Jensen and fixed output distributions give equality in
every row. The ratios are all distinct, so each row can have only
one contributing column. Every row and column contributes, hence K
is a permutation. Kp=p with distinct p_i forces K=I. Consequently
M_i has expectation one on S_i and zero on every S_j with j!=i.
The support of S_i is in the 1-eigenspace of M_i and all other
supports are in its kernel. These m nonzero supports are pairwise
orthogonal in the output, a contradiction for k<m. Both overlap
inequalities are therefore strict. They enter with negative weights
in (1), yielding the claimed strict energy loss. For each fixed
m,k there is even a positive infimum of this loss over the channels,
by compactness of the k-dimensional output state tuples (S_i) and
continuity of the overlaps. Every such tuple is realized by measuring
the input basis and preparing S_i on outcome i. This obstruction concerns exact CPTP
preservation of the same experiment. The lower-bound transfer in (A) uses
the input's own square-root coherence.

The two terms in (11) can give either direction of change. In the other
direction, the audit uses a single physical spin at $t=16$ and inert
$\tau=\operatorname{diag}(1,8)/9$. Let $D=d_{16}\otimes\tau$ and perturb it
by $\varepsilon\sqrt{D_{00}D_{33}}(E_{03}+E_{30})$ in joint occupation
order, for $0<\varepsilon<1$. Both marginals stay fixed and the pinch
equals $D$, so $C_B=J_B=0$. The local energy-to-entropy ratio tends to
$\alpha(32)<\alpha(16)$ by the amplified local coefficient with inert
log-width $\log 8$. The independent replay at $\varepsilon=1/100$ gives
active remainder approximately $-1.218809012522\times10^{-9}$, while
tracing out the inert factor gives $d_{16}$ with remainder zero. This
perturbation has Gibbs occupation outside the cuts of (A). [Fixture and inert comparison replay](../../wu-auxiliary-cubic-bound-20261202/fixture.py)

## 40.7. A three-mode application using the published two-mode sectors

**Proposition 40.5 (Faithful three-mode fixture for all signs).** In
(selected, warm, cold) order the cube-root Gibbs odds are $(16,2,16)$,
so the Gibbs odds are $(4096,8,4096)$. Take $t=R=16$ and $q=7/20$.
The state below has $\rho\ge(3/50)I$ and
$$
\Delta(\rho)>\frac{9}{8\cdot4097}+\frac{1}{100000}
$$
for all eight exchange-sign triples at $\alpha=255/(1456\log2)$.

In zero-based occupation order $00,01,10,11$ on the auxiliary system, use
$E_{ij}=|i\rangle\langle j|$ and put

$$
\begin{aligned}
\sigma_0&=I_4/4+(E_{03}+E_{30})/40,\\
\sigma_1&=I_4/4+\mathrm i(E_{12}-E_{21})/40+(E_{01}+E_{10})/40,\\
A_0&=q\sigma_0,\qquad A_1=(1-q)\sigma_1,\qquad
C=(\mathrm i E_{03}+E_{10}+E_{32}/2)/100.
\end{aligned}
$$

Both conditional states are at least $I_4/5$ by the triangle inequality. Hence P>=(7/100)I_8. The columns of C
have disjoint supports, so ||rho-P||=||C||=1/100. The trace-one
rho is faithful with genuinely complex
coherence. The terms in C and the diagonal blocks include several
distinct bitwise differences, including 111, 101, 011 and 001. There
is no unused occupation bit and no single common nonzero difference. In
particular $\rho\ge(3/50)I_8$.

Each actual conditional state has cold empty weight 1/2. By the
published #194 cold theorem at auxiliary cube-root odds $(2,16)$, each carries
conditional deficit >1/100000 for either auxiliary exchange sign.
Theorem 40.1 gives Delta(rho)>9/(8*4097)+1/100000 for every choice of
the three signs, at the exact v1 coefficient 255/(1456 log 2). The
chosen occupation is strictly below the old upper cutoff 7/15 and
is far from the cold Gibbs occupation. The example also has C outside
the matched-bases hypothesis: A_0 C C* and C C* A_0 differ because
C C*=diag(1,1,0,1/4)/10000 and sigma_0 couples indices 0 and 3.

In this order the three signed lowering jumps are $e\otimes I\otimes I$,
$Z_{aw}\otimes e\otimes I$ and $Z_{ac}\otimes Z_{wc}\otimes e$, with
$Z_{ij}=\operatorname{diag}(1,\epsilon_{ij})$. The audit evaluates the
original dissipators at 55 decimal digits. For either $wc$ sign the two
conditional deficits are approximately $0.43252030234139454$ and
$0.43280964818797928$, giving $C_B(P)\approx0.43270837714167462$.
The active remainder is approximately $0.15018435479983553$. The values
below numerically reproduce the fixture with the analytic lower bound
proved above. [All-sign replay](../../wu-auxiliary-cubic-bound-20261202/fixture.py)

    (aw, ac, wc)             J_B(rho)                Delta(rho)
    (+, +, +)          0.000409432867371003     0.58330216480888116
    (+, +, -)          0.000409432867176113     0.58330216480868627
    (+, -, +)          0.000409432867176113     0.58330216480868627
    (+, -, -)          0.000409432867371003     0.58330216480888116
    (-, +, +)          0.000958803470326550     0.58385153541183670
    (-, +, -)          0.000958803470131660     0.58385153541164181
    (-, -, +)          0.000958803470131660     0.58385153541164181
    (-, -, -)          0.000958803470326550     0.58385153541183670

The same argument iterates. At a branch select a spin for which the
occupation test or (B) succeeds. Continue with its two normalized
occupation blocks on the actual restricted signed system, retaining
the common cap. A one- or two-mode leaf can use its corresponding proved sector when
that sector's hypotheses hold. If a leaf's own cap is smaller, the same
inequality holds at the common cap by monotonicity of alpha and
D_rel>=0. Iterating (2) averages the certified leaf deficits with
their actual branch probabilities and adds the nonnegative losses
proved at each split. A strict branch contribution with positive
branch mass gives strictness. The occupation tests constrain only
the selected occupations along the chosen branches and make no
assumption about ancilla size, rank, or a fixed joint marginal.

## 40.8. Rational replay

Run both replays from the repository root. The fixture uses Python 3
with mpmath. The rational replay uses the Python standard library.

~~~sh
python3 -B docs/develop/wu-auxiliary-cubic-bound-20261202/replay.py
python3 -B docs/develop/wu-auxiliary-cubic-bound-20261202/fixture.py
~~~

[Rational replay](../../wu-auxiliary-cubic-bound-20261202/replay.py) · [All-sign fixture and inert comparison](../../wu-auxiliary-cubic-bound-20261202/fixture.py)

## 40.9. Provenance and remaining domain

Jinsong Wu, arXiv:2610.33686v1, Eqs. (2.1), (2.4),
(3.20)-(3.27), Remark 3.15 (3.54)-(3.55), and Theorem 3.1.
[https://arxiv.org/html/2610.33686v1#S3.E54](https://arxiv.org/html/2610.33686v1#S3.E54)
The original source archive read for this proof has SHA-256
c21f5c50a7f197d48a582e16707e83f89af9116d67a988d405962592fff4ffb0.
Its source member Arakiv2_copy.tex has SHA-256
c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c.

Published Theory #194, commit `2b45645e96503a2d410bb344a002299d3464c7c3`,
§39.1–§39.6 and the accompanying rational replay. Also read the author
proof and independent audit directories wu-full-marginal-sector-20261202
and wu-full-marginal-sector-audit-20261202. The new input in (3)-(5)
replaces the dimension-two use of ||C||_1<=sqrt(2)||C||_2 in §39.2.
[https://github.com/the-omega-institute/trureturing-source-theories/pull/194](https://github.com/the-omega-institute/trureturing-source-theories/pull/194)

Published Theory #187, commit ae742cda5fc3d4c39571766703dd4dc5c7c8255a,
§37, and the source proof and audit of the signed matrix certificate.
Read also the moving cold neighborhood, Theory #191 §38, with its
proof and audit in wu-cold-marginal-stability-20261202 and
wu-cold-marginal-stability-audit-20261202. The matrix certificate and
local Hessian there serve distinct marginal domains from (A)-(B).
[https://github.com/the-omega-institute/trureturing-source-theories/pull/187](https://github.com/the-omega-institute/trureturing-source-theories/pull/187)
[https://github.com/the-omega-institute/trureturing-source-theories/pull/191](https://github.com/the-omega-institute/trureturing-source-theories/pull/191)

Local Wu transfer proof and audit material includes
wu-classical-spectator-lifting/{proof,pinching-obstruction}.txt,
wu-cubic-conditional-tensorization/proof.txt, the signed recursion
audit in wu-ranktwo-full-euler-20261123/sharp-signed-entropy-production,
and the complete-interior-power, conditioned-complete-interior-power,
signed-spin-complete-entropy-production and modular correction files
in wu-parity-orbit. The classical spectator proof assumes diagonal
spectator occupation. Its pinching obstruction and the conditional
expectation induction obstruction retain different remainders.
The fixed-marginal inert-ancilla counterexamples do not contradict
(A), which retains the exact conditional deficits. §40.6 adds a
separate dimension obstruction for CPTP equality of the physical active
remainder with the same binary conditional experiment.

F. Hiai and M. Mosonyi, Different quantum f-divergences and the
reversibility of quantum operations, Theorem 3.18.
[https://arxiv.org/html/1604.03089#S3.Thmthm18](https://arxiv.org/html/1604.03089#S3.Thmthm18)

E. H. Lieb, Convex Trace Functions and the Wigner-Yanase-Dyson
Inequality, Adv. Math. 11 (1973), 267-288, joint trace concavity.
[https://doi.org/10.1016/0001-8708(73)90011-X](https://doi.org/10.1016/0001-8708(73)90011-X)

The full unrestricted (3.54) remains open. When no admissible selected
occupation or matched test succeeds and there is no independent leaf
sector, the sign of the actual remainder in (2) plus its actual
conditional deficits remains to be controlled. Exact probabilities,
signed jump entries, auxiliary dissipations and entropy references
are retained in all claims above.

The independently audited original proof has SHA-256
`b9e85d05298ee7f6c2cf5a92f9401c1fa6bf9040193f72ea21c48174fb772f67`.
The audit has SHA-256
`c6dcdf7ff939adc2eabf73638a70cee4c25ca9218778b7495baa40f33ca616e0`.
The present continuation incorporates the audited physical reference scope
and inert penalty, and specifies both the cube-root and Gibbs odds of the
fixture. Both replay files are extracted verbatim from their respective
sources.

[wu40-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu40-39]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2b45645e96503a2d410bb344a002299d3464c7c3/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_GLOBAL_MARGINAL_SECTORS.md

## 追加锚（本行以下为增补区）
