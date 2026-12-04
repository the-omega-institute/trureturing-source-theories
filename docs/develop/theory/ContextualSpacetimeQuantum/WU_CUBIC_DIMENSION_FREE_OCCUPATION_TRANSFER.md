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

## 41. Interior occupation sector for Wu's two-mode cubic CAR inequality

**Theorem 41.1 (Strict deficit on the warm occupation sector).** Let $1\le r\le R<\infty$ be the cube roots of the warm and cold Gibbs odds. In warm-first order $00,01,10,11$, let $\rho$ be any complex trace-one positive semidefinite $4\times4$ matrix. Let $w=\rho_{00,00}+\rho_{01,01}$ and $q=\rho_{00,00}+\rho_{10,10}$ be the warm and cold empty occupations. With the physical CAR jumps and Wu's exact coefficient $\alpha=\alpha_3^\ast(3\log R)$, if $2\le r\le4$, $R\ge16$, and $w\ge1/5$, then for every $q\in[0,1]$ the normalized physical deficit at $s=3$ satisfies

$$
\Delta(\rho)>\frac{1}{5000}. \qquad\text{(A)}
$$

The same lower bound holds at every finite allowed cap $\beta\ge3\log R$. In observable coordinates the deficit is strictly greater than $\operatorname{Tr}(Y^3)/5000$ for nonzero positive $X$ in this sector, with $Y=D^{1/6}XD^{1/6}$ and $\rho=Y^3/\operatorname{Tr}(Y^3)$. At all finite $1\le r\le R$ the state-dependent bound (7) below retains the actual conditional deficits and the signed warm energy gain.

**Proof.** Put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, and
$d_t=\operatorname{diag}(1,t^3)/(1+t^3)$, and set $D=d_r\otimes d_R$, $G=D^{1/6}$. The physical jumps in warm-first order are $J_r=e\otimes I$ and $J_R=Z\otimes e$. Write

$$
\gamma_t=\frac{9}{4(1+t^3)},\qquad
\alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\qquad
\alpha(1)=\frac12,\qquad \alpha=\alpha(R).
$$

For a positive matrix $S$ and the jump $J$ at odds $t^3$, the mode energy is

$$
\begin{aligned}
E_t(S;J)=\gamma_t\big[&
\operatorname{Tr}\big(S(t^3JJ^\ast+J^\ast J)\big)
-t^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^\ast)\\
&-t\operatorname{Tr}(S^{1/3}JS^{2/3}J^\ast)\big].
\end{aligned}\qquad (1)
$$

In an orthonormal eigenframe with roots $x_i$ of $S^{1/3}$, this is the sum of $\gamma_t(t x_i-x_j)^2(t x_i+x_j)|J_{ij}|^2$, with $i$ the target. We write $E_t(S)$ for the energy of the corresponding physical jump.

In Wu's signed recursion the positive generator for $J$ is $2K_J/(1+t^3)+2t^3K_{J^\ast}/(1+t^3)$, where $K_J(X)=\{J^\ast J,X\}/2-J^\ast XJ$. The occupation projections commute with $G$ and $GJG^{-1}=t^{-1/2}J$. Transporting into the cubic sandwich of (3.54), the anticommutators contribute $t^3$ on the target projection and $1$ on the source projection in (1). The mixed gains have coefficients $t^2$ and $t$ after conjugation and tracing against $(9/8)Y^2$. Wu's entropy is $\operatorname{Tr}(Y^3)D_{\rm rel}(\rho\Vert  D)$. Consequently the observable deficit is $\operatorname{Tr}(Y^3)\Delta(\rho)$ for
$\Delta(\rho)=E_r(\rho)+E_R(\rho)-\alpha D_{\rm rel}(\rho\Vert  D)$.
Every trace-one density is realized by $X=G^{-1}\rho^{1/3}G^{-1}$ and the deficit at $X=0$ is zero. Traces are ordinary, logarithms natural, and $x\log x$ is extended continuously at zero. [Wu v1, (3.54)–(3.55)][wu41-wu] · [Pinned §39.1][wu41-39]

The fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ transports the cold jump to $e\otimes I$ and the warm jump to $Z\otimes e$, preserving the occupations. In cold-first order write $\rho=\left(\begin{smallmatrix}A&C\\ C^\ast&B\end{smallmatrix}\right)$ and $P=\operatorname{diag}(A,B)$. With $m=(q,1-q)$ set $\sigma_i=P_{ii}/m_i$ on the nonzero blocks. Define

$$
\begin{aligned}
H&=D_{\rm rel}(\rho\Vert  P)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P\log P,\\
k_t(u)&=D_{\rm KL}((u,1-u)\Vert \operatorname{diag}d_t),\\
C_r(P)&=\sum_{i:m_i>0}m_i\big[E_r(\sigma_i;e)-\alpha D_{\rm rel}(\sigma_i\Vert  d_r)\big],\\
J_r^{\rm gain}&=E_r(\rho)-E_r(P).
\end{aligned}
$$

The support inclusion $\rho\le2P=\rho+U_c\rho U_c$, with $U_c=Z\otimes I$ in cold-first order, justifies the entropy chain rule using the product and block logarithms. The warm jump sign cancels within each block at $P$. Thus

$$
\Delta(\rho)=E_R(\rho)-\alpha[k_R(q)+H]+C_r(P)+J_r^{\rm gain}. \qquad (2)
$$

Each energy is convex by Lieb joint trace concavity of the mixed traces in (1). Conjugation by $U_c$ sends each jump to itself up to a sign, so pinching gives $J_r^{\rm gain}\ge0$. These identities apply at zero block mass and singular states. [Lieb, joint trace concavity][wu41-lieb] · [Pinned §39.1][wu41-39] · [Pinned Lemma 40.3][wu41-40]

Wu's sharp cubic qubit inequality is $E_t(\sigma;e)\ge\alpha(t)D_{\rm rel}(\sigma\Vert  d_t)$. The reciprocal of $\alpha(t)$ is $(2\beta/9)[\coth(\beta/6)+\coth(\beta/3)]$ at $\beta=3\log t$. Since $x\coth x$ is increasing on $x>0$, $\alpha$ is decreasing with the stated continuous value at $1$. Set $\theta=1-\alpha(R)/\alpha(r)\in[0,1)$. Applying the qubit bound at $\alpha(r)$ to each actual $\sigma_i$ gives

$$
C_r(P)\ge\theta E_r(P),\qquad
C_r(P)+J_r^{\rm gain}\ge\theta E_r(\rho)+(1-\theta)J_r^{\rm gain}. \qquad (3)
$$

For a selected mode of odds $t^3$, put it first with jump $e\otimes I$ and let $u$ be its empty occupation. Let $v$ be the squared Hilbert–Schmidt norm of the off-diagonal block of $\sqrt{\rho}$ for that occupation. For interior $u$ write

$$
\begin{aligned}
\omega&=((1-u)/u)^{1/3},\\
e_t(u)&=\gamma_t(tu^{1/3}-(1-u)^{1/3})^2(tu^{1/3}+(1-u)^{1/3}),\\
L_t(u)&=(\gamma_t/3)\big[t^2(\omega+\omega^{-2})+t(\omega^{-1}+\omega^2)\big].
\end{aligned}
$$

Then the compression estimate of §40.3 gives

$$
E_t(\rho)\ge e_t(u)+L_t(u)v. \qquad (4)
$$

Indeed, in a compression eigenbasis of $\rho^{2/3}$ on either block of trace $m_i$, use the spectral measure of $\rho$ at each basis vector. With $x=\langle\rho\rangle$ and $y=\langle\sqrt\rho\rangle$, Hölder gives $\langle\rho^{2/3}\rangle^{3/2}\le y\sqrt{x}$. The deficit from $x$ is at least $(x-y^2)/2$ because $x-y\sqrt{x}-(x-y^2)/2=(\sqrt x-y)^2/2$. In the compression eigenbasis of $\rho^{1/3}$, the power mean bound is $\langle\rho^{1/3}\rangle^3\le y^2$. In either basis the variance $x-y^2$ of $\sqrt\rho$ dominates the squared norm of its component outside the block, which sums to $v$. The two compression trace powers are therefore bounded by $m_i-v/2$ and $m_i-v$. Schatten Hölder bounds the mixed traces by $(u-v/2)^{2/3}(1-u-v)^{1/3}$ and $(u-v)^{1/3}(1-u-v/2)^{2/3}$. Their concave weighted geometric means are bounded above by their tangents at the uncompressed masses. The linear losses with the coefficients in (1) sum to $L_t(u)v$. For $u=0$ or $1$, positivity forces zero coherence and $E_t(\rho)=e_t(u)$ by the continuous extension. [Pinned §40.3][wu41-40]

Write $h(u)=-u\log u-(1-u)\log(1-u)$. For the pinch of the selected occupation,

$$
H\le\min\{h(u),h(2v)\},\qquad 0\le v\le 1/4. \qquad (5)
$$

Copying the occupation to an orthogonal two-state register gives an isometric image of $\rho$ with marginal entropies $S(P)$ and $h(u)$. Araki–Lieb gives $H=S(P)-S(\rho)\le h(u)$. For the second bound let $U$ be the parity of this occupation. The equal ensemble of $\rho$ and $U\rho U$ has Holevo information $H$. Purify them by vectorizing $\sqrt\rho$ and $U\sqrt\rho U$. The normalized vectors have overlap $\operatorname{Tr}(\sqrt\rho\,U\sqrt\rho\,U)=1-4v$ because the two off-diagonal blocks change sign. This trace of a product of PSD matrices is nonnegative. The equal mixture of the pure states has eigenvalues $(1\pm(1-4v))/2$ and zeros, so its Holevo information is $h(2v)$. Data processing under tracing out the purification proves (5), including singular states.

Now use $v$ for the cold pinch and $v_w$ for the warm pinch. Since $k_R(q)+h(q)=\log(1+R^{-3})+3q\log R$, set

$$
\begin{aligned}
f_R(q)&=e_R(q)-\alpha(R)[\log(1+R^{-3})+3q\log R],\\
E_R(\rho)-\alpha[k_R(q)+H]
&\ge f_R(q)+L_R(q)v+\alpha\max\{0,h(q)-h(2v)\}=:B_R(q,v).
\end{aligned}\qquad (6)
$$

At $q=0,1$ put $B_R(q,0)=f_R(q)$. Combining (2)–(6) yields the tests valid for all finite $1\le r\le R$,

$$
\begin{aligned}
\Delta(\rho)&\ge B_R(q,v)+C_r(P)+J_r^{\rm gain}\\
&\ge B_R(q,v)+\theta[e_r(w)+L_r(w)v_w]+(1-\theta)J_r^{\rm gain}.
\end{aligned}\qquad (7)
$$

The term $L_r(w)v_w$ is zero at the warm endpoints.

For $R\ge16$ the following explicit estimates give $B_R(q,v)>-33/2500$ on $q\in[0,7/20]$. On $q\in[7/20,1]$, including the common endpoint, Theorem 40.1 and §40.4 give the stronger bound $E_R(\rho)-\alpha[k_R(q)+H]>\gamma_R/2$ for the actual active remainder. The selected mode there has $t=R$, the environment is the warm spin with the compatible CAR jump, and the coefficient is exact in both theorems. [Pinned Theorem 40.1 and §40.4][wu41-40]

With $\gamma=\gamma_R$ and $\omega=((1-q)/q)^{1/3}$, expansion gives

$$
\begin{aligned}
f_R(q)/\gamma&=c+R^2q(1-\omega)+Rq(1-\omega^2)-dq,\\
c&=1-(\alpha/\gamma)\log(1+R^{-3}),\qquad
d=R(4R+2)/(R^2+R+1)<4.
\end{aligned}\qquad (8)
$$

Here $c>22/25$ by $\log(1+x)\le x$ and $\alpha\le\alpha(16)<13/50$. Also $\alpha/\gamma>(18/11)R^2$ since $(R^2-1)/(R^2+R+1)>9/10$ and $\log R\le (11/60)R$. The ratio increases for $R\ge16$ and the log inequality follows at $16$ and by differentiation.

For $0\le q\le1/65$, the continuous products satisfy $q\omega\le q^{2/3}<1/16$ and $q\omega^2\le q^{1/3}<1/4$. Since $c-dq>0$, dropping the favorable terms in (8) gives
$f_R(q)>-(9/4)[1/(16R)+1/(4R^2)]>-33/2500$. The two added terms in $B_R$ are nonnegative, which proves the first occupation estimate.

For $1/65\le q\le7/20$ one has $1\le\omega\le4$. Then

$$
\frac{L_R(q)}{2\alpha}\le\frac{11}{108}(5+17/16)
=\frac{1067}{1728}<\frac{309}{500}<\log(13/7)\le h'(q).
$$

The first two terms of the log series at $z=((13/7)-1)/((13/7)+1)=3/10$ sum to $2z+2z^3/3=309/500$ and later terms are positive. If $v\le q/2$, concavity gives $h(q)-h(2v)\ge h'(q)(q-2v)$. If $v\ge q/2$, then $L_R(q)v\ge L_R(q)q/2$. Dropping positive inverse powers of $\omega$ therefore gives

$$
\begin{aligned}
B_R(q,v)&\ge f_R(q)+L_R(q)q/2\\
&\ge\gamma[c-dq+R^2(q-(5/6)q\omega)+R(q-(5/6)q\omega^2)].
\end{aligned}\qquad (9)
$$

For $k=1,2$ set $b_1=3/40$, $b_2=21/80$, and let $a=(3-k)/3$, $b=k/3$. Weighted AM–GM on $((1+b_k)/a)q$ and $(b_k/b)(1-q)$ proves $(5/6)q\omega^k\le q+b_k$, since $[((1+b_k)/a)^a(b_k/b)^b]^3>(5/6)^3$ in both cases. With $c-dq>-13/25$, the loss in (9) is bounded above by

$$
\frac94\left[\frac{3/40}{16}+\frac{21/80}{16^2}+\frac{13/25}{16^3}\right]
=\frac{2691}{204800}<\frac{33}{2500}.
$$

Thus (6) bounds the actual cold remainder strictly above $-33/2500$ on $[0,7/20]$. The bound from Theorem 40.1 on that same remainder completes the estimate on $[7/20,1]$.

For $w\ge1/5,\ t\ge2$, the scalar $e_t(w)$ is nondecreasing in $w$ and $t$. In $w$ it is convex by the affine expansion minus two concave weighted geometric means, and its minimum is zero at $(1+t^3)^{-1}\le1/9$. For fixed $w$ write it as

$$
e_t(w)=\frac94 w\,\frac{(1-\omega/t)^2(1+\omega/t)}{1+t^{-3}},
\qquad\omega=((1-w)/w)^{1/3}\le 4^{1/3}<2 .
$$

The derivative of $(1-z)^2(1+z)$ on $[0,1]$ is $-1-2z+3z^2\le0$, so the numerator increases and the denominator decreases as $t$ increases. This includes $w=1$.

For $2\le r\le9/4$, monotonicity gives $\theta\ge1-\alpha(16)/\alpha(9/4)>11/25$. For $9/4\le r\le4$ it gives $\theta\ge1-\alpha(16)/\alpha(4)=9/26$, using $\alpha(16)=255/(1456\log2)$ and $\alpha(4)=15/(56\log2)$. The rational replay verifies

$$
(11/25)e_2(1/5)>67/5000,\qquad (9/26)e_{9/4}(1/5)>67/5000 .
$$

By (3) and (4), $C_r(P)+J_r^{\rm gain}\ge\theta E_r(\rho)>67/5000$. Equation (2) and the cold bound give $\Delta(\rho)>67/5000-33/2500=1/5000$. Increasing the allowed cap can only decrease the coefficient of the nonnegative relative entropy, so the lower bound persists. [Exact replay](../../wu-global-signed-cut-20261202/replay.py)

### 41.1. Exact complex fixtures at $(r,R)=(2,16)$

In zero-based warm-first coordinates let $V_{ij}(c,s,\xi)$ act by $\left(\begin{smallmatrix}c&-\bar\xi s\\\xi s&c\end{smallmatrix}\right)$ on the ordered plane $(i,j)$ and by the identity on its complement. Use

$$
U_n=V_{02}(9999/10001,200/10001,1)
 V_{03}((n^2-1)/(n^2+1),2n/(n^2+1),i)
 V_{23}(24/25,-7/25,1)V_{01}(24/25,7/25,1)
$$

and $\rho=U_n\operatorname{diag}(x_i^3)U_n^\ast/\sum_i x_i^3$. The pairs $(n,x)$ are $(20,(1/4,2/3,1/3,1))$ and $(40,(1/6,1/2,1/3,1))$. Both densities are faithful with rational real and imaginary parts. The replay verifies $\operatorname{Im}(\rho_{01}\rho_{12}\rho_{20})\ne0$ in matrix indices, which is invariant under diagonal rephasing. Both have $1/10<q<3/25$ and $1/32<w<3/7$. For $n=20$ one has $1/5<w<1/4$. For $n=40$ one has $w<1/5$.

In each occupation pinch both diagonal blocks are bounded below by $I/1000$ and $[A,CC^\ast]\ne0$. A matched basis would force this commutator to vanish. For the cold pinch the fermionic swap preserves $A$ and right-multiplies $C$ by $Z$ relative to the ordinary swap, so the obstruction persists. For both states the §40.3 lower bound with $\log(1+2\sqrt{2v(1-2v)})$ in place of $h(2v)$ and the §39.2 Frobenius-norm lower bound fall below $-1/100$. The scalar warm remainder used for the benchmark tails is negative. [Pinned §39][wu41-39] · [Pinned §40][wu41-40]

For the cold marginal $\tau$ one has $\|\tau-d_{16}\|_{\rm op}\ge |q-1/4097|>99/1000>2^{-13}$ by $q>1/10$ and $1/4097<1/1000$. This excludes the exact cold Gibbs marginal and the uniform moving neighborhood. In the pointwise test (38.17), $s=2^{13}\|\tau-d_{16}\|_{\rm op}>1$, outside its admitted $s\le1$. The occupations miss §40.4 and the benchmark warm tails. Four distinct roots and the block tests exclude the rank, repeated-middle, matched-bases, and block-diagonal cuts of §§35 and 39 and the classical-occupation argument.

The middle cube gap exceeds $1/12$ and the upper middle root is below $3/4$. The §36 cone and the §34.4 upper-root box miss these spectra. In (36.2) even arbitrary $B\ge16$ gives $K_B\le3/(2\cdot16^7)$ and $\mu<54/16^7$, while the gap cost exceeds $3/8$. The one- and two-small-root hypotheses of Theorems 11.1 and 4.1 fail already at $1/6>(1/(2\cdot4097))^{1/3}$ since the first band uses $\mu(16)/36$ with $\mu(16)<1/32$. The sufficient marginal test quoted in §34.4 requires $2\alpha c(1/m)\le1$. Here $m=(1/9)\lambda_{\min}(\tau)\le1/18$, $c$ is increasing with $c(18)>2$, and $\alpha(16)>1/4$. In unnormalized root units take $M=U_n\operatorname{diag}(x_i)U_n^\ast$ and $X=G^{-1}MG^{-1}$. Then $X_{00,00}\ge(9\cdot4097)^{1/3}/6>5$, whereas $\operatorname{Tr}(DX)=\operatorname{Tr}(D^{2/3}M)\le\operatorname{Tr}(D^{2/3})\le4^{1/3}<2$. Thus $X/\operatorname{Tr}(DX)$ is at operator-norm distance greater than one from the identity, outside §32.8. [Pinned §§34–38][wu41-prior]

For $n=40$, the replay gives rational enclosures

| Term | Interval |
| --- | --- |
| $B_{16}(q,v)$ | $[-0.0036,-0.0034]$ |
| $C_2(P)$ | $[0.0006,0.0008]$ |
| $J_2^{\rm gain}$ | $[0.075,0.076]$ |

The first two terms sum to a strictly negative value. With the CAR gain, the first lower-bound expression in (7) exceeds $7/100$. Replacing the warm jump by $I\otimes e$ in cold-first coordinates, equivalently $e\otimes Z$ in warm-first coordinates, preserves its energy at $P$. Keeping the same state, reference, and cold term, this substitution makes the lower-bound expression fall below $-7/10000$. These signs describe the certificates. The actual normalized CAR deficit exceeds $17/100$ for $n=20$ and $1/10$ for $n=40$. The independent audit also encloses the actual deficit of the substituted-jump $n=40$ example in $[318140579,318140580]/10^{10}$. [Independent audit, §7](../../wu-global-signed-cut-audit-20261202/audit.txt) · [Exact replay](../../wu-global-signed-cut-20261202/replay.py)

Run `python3 -B docs/develop/wu-global-signed-cut-20261202/replay.py` from the repository root. The replay uses integer and rational arithmetic, rational square- and cube-root bisection, and a logarithm series with an explicit rational tail after binary rescaling. The full-state energies use the exact complex eigenframe and directed costs in (1). Each cold block uses eigenvalues $(a+b\pm\ell)/2$ with $\ell=\sqrt{(a-b)^2+4|c|^2}$ and high-eigenvector empty probability $(1+(a-b)/\ell)/2$. The conditional entropy is $\operatorname{Tr}P\log P+h(q)+\log(1+2^{-3})+3w\log2$ by the entropy chain rule. The coherence $v$ uses exact matrix weights and rational square-root enclosures of the eigenvalues. The check that the direct and split deficit intervals intersect checks interval consistency. Exact equality follows from (2).

### 41.2. Sources and open domain

The versioned primary source is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1. The normalization uses (2.1), (2.4), Theorem 3.1, (3.20)–(3.27), and (3.54)–(3.55). The source archive SHA-256 is `c21f5c50a7f197d48a582e16707e83f89af9116d67a988d405962592fff4ffb0` and its member `Arakiv2_copy.tex` has SHA-256 `c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c`. Theory #194 supplies the signed conditional identity and prior marginal cuts. Theory #202 supplies the compression estimate and upper occupation bound for the actual active remainder. The purification estimate (5) and coefficient comparison (3) give the interior result. [Wu v1][wu41-wu] · [Pinned §39][wu41-39] · [Pinned §40][wu41-40]

The 2 December 2026 independent audit records the source fingerprints, checks the strict constants and fixtures by an independent exact computation, and gives the clarifications incorporated here and in the corrected proof and replay. [Corrected author proof](../../wu-global-signed-cut-20261202/proof.txt) · [Exact replay](../../wu-global-signed-cut-20261202/replay.py) · [Independent audit](../../wu-global-signed-cut-audit-20261202/audit.txt)

The unrestricted unequal-odds two-mode inequality and Wu's full conjecture remain open. Within $2\le r\le4,\ R\ge16$, any violation must have $w<1/5$, a negative first right side in (7), and $9/(50R^3)<q<7/20$ by Theorem 40.1. At $(2,16)$ it must also have $q>1/23000$ and $w>1/32$ and survive the applicable prior spectral and marginal tests. [Pinned §40][wu41-40] · [Pinned benchmark and cold neighborhood][wu41-prior]

[wu41-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu41-39]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2b45645e96503a2d410bb344a002299d3464c7c3/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_GLOBAL_MARGINAL_SECTORS.md
[wu41-40]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2f04aebdd633f4f84484057b2577535e31a973ad/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md
[wu41-prior]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2f04aebdd633f4f84484057b2577535e31a973ad/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
[wu41-lieb]: https://doi.org/10.1016/0001-8708(73)90011-X

## 追加锚（本行以下为增补区）

## 42. Wu cubic CAR inequality on the closed cold occupation interval

The signed estimate below strengthens the first right side of §41 (7) from Theory #206. The strict occupation bound extends the fibers covered by §40.4 and Theorem 41.1. [Theory #206 and §41][wu42-41] · [Theory #202 and §40][wu42-40]

### 42.1. Measured signed bound

**Theorem 42.1 (Measured occupation bound for the signed deficit).** Let $1\le r\le R<\infty$ be the cube-root warm and cold Gibbs odds. Use cold-first order $00,01,10,11$, with physical jumps $J_R=e\otimes I$ and $J_r=Z\otimes e$, $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$. Let $\rho$ be any complex trace-one PSD two-mode density, $P$ its cold occupation pinch, and $0<q=\operatorname{Tr}P_{00}<1$ its cold empty occupation. Write $b=1-q$, $v=\|(\sqrt{\rho})_{01}\|_{\rm HS}^2$ for the off-diagonal cold block, and $I_q(v)$ for the mutual information of the binary table $\left(\begin{smallmatrix}q-v&v\\v&b-v\end{smallmatrix}\right)$. Use the normalized physical deficit of §41 at Wu's exact coefficient $\alpha=\alpha(R)=\alpha_3^\ast(3\log R)$, where $\alpha(t)=3(t^2-1)/(4(t^2+t+1)\log t)$ for $t>1$ and $\alpha(1)=1/2$. Put $\gamma_t=9/[4(1+t^3)]$, $F_R(q)=\log(1+R^{-3})+3q\log R$, and

$$
M_1=[q(q-v)(b-v)]^{1/3},\qquad M_2=[b(q-v)(b-v)]^{1/3}.
$$

With the actual conditional deficit $C_r(P)$ and signed warm gain $J_r^{\rm gain}$ of §41 (2), one has

$$
\Delta(\rho)\ge
\gamma_R[R^3q+b-R^2 M_1-R M_2]-\alpha F_R(q)+\alpha I_q(v)
+C_r(P)+J_r^{\rm gain}. \qquad (42.1)
$$

The right side dominates the first signed right side of §41 (7). Replacing $I_q(v)$ by $2(v-qb)^2/(qb)$ also gives a lower bound in (42.1).

### Proof of Theorem 42.1

The fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ takes the warm-first jumps of §41 to the cold-first jumps above. With $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$ and $D=d_R\otimes d_r$, the observable deficit in Wu v1 (3.54) at $s=3$ and cap $3\log R$ is $\operatorname{Tr}Y^3$ times $\Delta(\rho)=E_R(\rho)+E_r(\rho)-\alpha D_{\rm rel}(\rho\Vert D)$, where $Y=D^{1/6}XD^{1/6}$, $\rho=Y^3/\operatorname{Tr}Y^3$, and $E_t$ is (1) of §41 for the physical jump. This normalization and the signed split of §41 (2) use $H=S(P)-S(\rho)$ and $k_R(q)=D_{\rm KL}((q,b)\Vert\operatorname{diag}d_R)$. In particular, with $m=(q,b)$ and $\sigma_i=P_{ii}/m_i$,

$$
\begin{aligned}
\Delta(\rho)&=E_R(\rho)-\alpha[k_R(q)+H]+C_r(P)+J_r^{\rm gain},\\
C_r(P)&=\sum_i m_i[E_r(\sigma_i;e)-\alpha D_{\rm rel}(\sigma_i\Vert d_r)],\\
J_r^{\rm gain}&=E_r(\rho)-E_r(P).
\end{aligned}
$$

The warm signs cancel within each block at $P$. The conditional term is nonnegative by Wu's sharp one-qubit bound at $\alpha(r)\ge\alpha(R)$. Cold parity $U_c=Z\otimes I$ preserves the warm jump and averaging $\rho$ with $U_c\rho U_c$ yields $P$. Convexity of the warm energy by Lieb trace concavity gives $J_r^{\rm gain}\ge0$. The support inclusion $\rho\le 2P$ and continuous definitions of the powers and $x\log x$ allow singular states. [Wu v1][wu42-wu] · [Signed split and normalization][wu42-41]

Let $V=\sqrt{\rho}$ and purify $\rho$ by the vector $\sum_{ij}V_{ij}|i\rangle|j\rangle$ on system $S$ and environment $E$. Measure the system cold occupation $X_c$. Each conditional joint state is pure with system marginal $\sigma_i$, and the unconditioned environment is $\rho^{\mathsf T}$. Thus $I(X_c:E)=S(\rho)-\sum_i m_i S(\sigma_i)$ and $H=h(q)-I(X_c:E)$, where $h$ is the binary entropy. Measuring the environment cold occupation $Y_c$ gives the joint table in the statement, by the squared norms of the four blocks of $V$. In particular $v\le\min(q,b)$, and $1-4v=\operatorname{Tr}(V U_c V U_c)\ge0$. Data processing gives

$$
H\le H(X_c\mid Y_c)=q h(v/q)+b h(v/b)=h(q)-I_q(v).
$$

The conditional entropy is at most $h(q)$ by dropping conditioning. It is at most $h(2v)$ by using the mismatch bit $X_c\mathbin{\oplus}Y_c$ conditional on $Y_c$. In each conditional row, the binary relative entropy to the column marginal is at least twice the squared difference of the mismatch probabilities. The second derivative with respect to the first probability is at least $4$, and the value and first derivative at equality vanish. Averaging the two row bounds gives $I_q(v)\ge2(v-qb)^2/(qb)$, including zero entries by continuity.

For a block of mass $m$, put $x_j=\langle u_j,\rho u_j\rangle$ and $y_j=\langle u_j,V u_j\rangle$ in any block basis $\{u_j\}$. The variance $x_j-y_j^2$ dominates the squared norm of the part of $V u_j$ outside the block, hence $\sum_j y_j^2\le m-v$. In a compression eigenbasis for $\rho^{2/3}$, scalar Hölder gives $\langle u_j,\rho^{2/3}u_j\rangle^{3/2}\le \sqrt{x_j}y_j$. Cauchy–Schwarz bounds the trace of the compression to the $3/2$ power by $\sqrt{m(m-v)}$. In a compression eigenbasis for $\rho^{1/3}$, Jensen applied to the spectral measure of $V$ gives $\langle u_j,\rho^{1/3}u_j\rangle^3\le y_j^2$. The trace of that compression cubed is at most $m-v$. Schatten Hölder with exponents $3/2,3$ applied to the target and source compressions for $e\otimes I$ bounds the two mixed traces in §41 (1) by $M_1,M_2$ in order. The measurement and compression estimates use only the selected occupation and an arbitrary finite spectator.

Use $k_R(q)+h(q)=F_R(q)$ in the signed split to obtain (42.1). Since $\sqrt{m(m-v)}\le m-v/2$, the two mixed trace upper bounds improve the products used before the scalar tangents in §41 (4). The measured entropy cap improves both caps in §41 (5). Together these comparisons prove the pointwise dominance, with the same $C_r(P)$ and $J_r^{\rm gain}$. [Corrected proof, §§2–4](../../wu-interior-low-warm-occupation-20261202/proof.txt) · [Independent audit, §§1–2](../../wu-interior-low-warm-occupation-20261202/audit.txt)

### 42.2. Strict cold interval bound

**Theorem 42.2 (Strict deficit on the closed cold occupation interval).** In the physical CAR conventions of Theorem 42.1 at $s=3$, let $1\le r\le R<\infty$, $R\ge16$, and $1/5\le q\le7/20$. Every complex trace-one PSD state on the two modes satisfies

$$
\Delta(\rho)>C_r(P)+J_r^{\rm gain}+\frac{q\gamma_R R^2}{1000},\qquad \alpha=\alpha_3^\ast(3\log R).
\tag{42.2}
$$

In particular this holds for $2\le r\le4$, including every warm empty occupation $w=\rho_{00,00}+\rho_{10,10}\in[0,1]$, every rank, and arbitrary marginal and joint coherences. In observable coordinates the normalized bound is multiplied by $\operatorname{Tr}Y^3$ for each nonzero PSD $X$, with $Y=D^{1/6}XD^{1/6}$. At $X=0$ the deficit is zero.

### Proof of Theorem 42.2

Put $c_R=1-(\alpha/\gamma_R)\log(1+R^{-3})$ and $\lambda_R=R(4R+2)/(R^2+R+1)$. By $3\alpha\log R/\gamma_R=(1+R^3)(R^2-1)/(R^2+R+1)$, the bound (42.1) with its conditional and gain terms removed, divided by $\gamma_R$, is

$$
c_R-\lambda_R q+R^2(q-M_1)+R(q-M_2)+(\alpha/\gamma_R)I_q(v).
$$

Here $c_R>22/25$, $\lambda_R<4$, and $\alpha/(\gamma_R R^2)>7/4$. Indeed, the first two terms and geometric tail of $2\operatorname{arctanh}(1/3)$ give $56/81<\log2<56/81+1/540<7/10$. Thus $\alpha\le\alpha(16)=255/(1456\log2)<13/50$, and $1-c_R<(4/9)(13/50)(1+1/4096)<3/25$. The ratio $(R^2-1)/(R^2+R+1)$ is increasing and is $85/91$ at $16$. The ratio $R/(3\log R)$ is increasing for $R\ge16$ and is greater than $40/21$. Their product, multiplied by $1+R^{-3}$, is $\alpha/(\gamma_R R^2)$ and exceeds $7/4$.

With the quadratic replacement for $I_q(v)$, reducing any $v>qb$ to $qb$ lowers the bound since both $M_i$ increase and the entropy term drops to zero. For the resulting $v\le qb$, set $\delta=b-v/q\in[0,4/5]$ and write

$$
A_q(\delta)=[(1+\delta/q)(b^2+q\delta)]^{1/3}=M_1/q,\qquad
T_q(\delta)=(b/q)^{1/3}A_q(\delta)=M_2/q .
$$

For fixed $\delta$, both decrease weakly with $q$ on the interval since the factors do, with $(b^2+q\delta)'=\delta-2b<0$. After division by $qR^2$, the entropy contribution exceeds or equals $7\delta^2/(2b)$. For either left endpoint $q_\ast=1/5,21/100$, one has $T_{q_\ast}(\delta)\ge T_{q_\ast}(0)>1$ since $(1-q_\ast)^3>q_\ast$. Therefore $(1-T_q(\delta))/R\ge(1-T_{q_\ast}(\delta))/16$ when $q\ge q_\ast$. Use $q_\ast=1/5$ on $[1/5,21/100]$ and $q_\ast=21/100$ on $[21/100,7/20]$. The lower bound after division is at least

$$
\frac{c_R/q-\lambda_R}{R^2}+\frac{17}{16}-K A_{q_\ast}(\delta)+B\delta^2,
\qquad
K=1+\frac{((1-q_\ast)/q_\ast)^{1/3}}{16},\qquad B=\frac{7}{2(1-q_\ast)} .
$$

The field term is positive on the first interval since $c_R/q-\lambda_R>4/21$. On the second it exceeds $-13/2240>-3/500$ by $q\le7/20$ and $R^2\ge256$.

Concavity of the weighted geometric mean bounds $K A_{q_\ast}$ above by its tangent at $d=7/50$. With $a=(1+d/q_\ast)((1-q_\ast)^2+q_\ast d)$ and $a'=(1-q_\ast)^2/q_\ast+q_\ast+2d$, set $M=K a^{1/3}$ and $L=K a'/(3a^{2/3})$. Completing the square bounds the terms after the field from below by $17/16-M+dL-L^2/(4B)$. For $q_\ast=1/5$ the completed-square expression is in $[1431386,1433240]/10^9$, and for $q_\ast=21/100$ it is in $[20331589,20333410]/10^9$. These rational enclosures follow by cubing the two pairs of root brackets in the proof and using the larger root for the subtracted value and the denominator of the lower slope bound. The resulting strict floors $7/5000$ and $1/50$ give more than $1/1000$ after including the respective field bounds. Multiplication by $q\gamma_R R^2>0$ proves (42.2). [Corrected proof, §5](../../wu-interior-low-warm-occupation-20261202/proof.txt) · [Independent audit, §3](../../wu-interior-low-warm-occupation-20261202/audit.txt) · [Exact replay](../../wu-interior-low-warm-occupation-20261202/replay.py)

### 42.3. Faithful CAR fixture at $(r,R)=(2,16)$

The corrected proof gives the Gaussian rational eigenframe explicitly. Its four spectral roots have ratios $(1/8,1/4,1/2,1)$, with $0.265<q<0.266$ and $0.111<w<0.112$. The state has nonzero imaginary rephasing invariant $\operatorname{Im}(\rho_{01}\rho_{12}\rho_{20})$. Both occupation pinches have diagonal blocks greater than $I/1000$ and nonzero commutator $[A,CC^\ast]$, excluding the matched and near rank-one block hypotheses. The cold marginal distance from $d_{16}$ exceeds $1/4$, and the middle cube gap $7/64$ and upper middle root $1/2$ miss the narrow spectral cone and upper-root box. The proof and audit give the additional spectral comparisons. [Corrected proof, §6](../../wu-interior-low-warm-occupation-20261202/proof.txt) · [Independent audit, §4](../../wu-interior-low-warm-occupation-20261202/audit.txt)

The replay checks the following enclosures with integer and rational arithmetic. Each interval is in units of $10^{-12}$.

| Quantity | Enclosure |
| --- | --- |
| Actual conditional deficit $C_2(P)$ | $[157920246,157920247]$ |
| Actual signed warm gain $J_2^{\rm gain}$ | $[245754089,245754090]$ |
| First signed right side of §41 (7) | $[-2951913685,-2951913684]$ |
| Right side of (42.1) with the quadratic information bound | $[5842569492,5842569493]$ |
| Right side of (42.1) with $I_q(v)$ | $[7211579826,7211579827]$ |
| Direct normalized physical deficit | $[23201028390,23201028391]$ |

Here $q/2<v<1/4$ gives $h(q)<h(2v)$. The §40.3 and §41 (7) cold certificates coincide at the fixture because both entropy improvements vanish. The §39.2 cold scalar plus the same actual conditional and gain terms is below $-0.012$. The separate statewise warm-ray sufficient test of §39.1 already certifies this fixture, with a verified lower bound exceeding $0.01$. Run `python3 -B docs/develop/wu-interior-low-warm-occupation-20261202/replay.py` from the repository root. [Theory #194 and §39][wu42-39] · [Exact replay](../../wu-interior-low-warm-occupation-20261202/replay.py)

### 42.4. Source and remaining occupation window

The primary normalization and coefficient are from Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1, (2.1), (2.4), Theorem 3.1, (3.20)–(3.27), and (3.54)–(3.55). The audited v1 source archive SHA-256 is `c21f5c50a7f197d48a582e16707e83f89af9116d67a988d405962592fff4ffb0`. The author proof was independently audited on 2 December 2026. The corrected companion incorporates the audit's exact comparisons and leaves the audit itself byte-identical. [Wu v1][wu42-wu] · [Corrected proof](../../wu-interior-low-warm-occupation-20261202/proof.txt) · [Independent audit](../../wu-interior-low-warm-occupation-20261202/audit.txt)

In the bracket $2\le r\le4$, $R\ge16$, the newly covered full occupation fibers relative to Theorems 40.1 and 41.1 are $1/5\le q<7/20$ and $0\le w<1/5$. Combining the uniform occupation cuts leaves the necessary window $9/(50R^3)<q<1/5$ and $0\le w<1/5$ for a possible violation. At $(r,R)=(2,16)$ the window is $9/204800<q<1/5$ and $1/32<w<1/5$. The §40.4 lower threshold here exceeds $1/23000$ from §39 by $11/23552000$. Any negative state must have negative right side in (42.1) and survive the applicable prior statewise signed, ray, matched, rank-one, marginal and spectral tests. The unrestricted two-mode inequality remains open. [Theory #194 and §39][wu42-39] · [Theory #202 and §40][wu42-40] · [Theory #206 and §41][wu42-41]

[wu42-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu42-39]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2b45645e96503a2d410bb344a002299d3464c7c3/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_GLOBAL_MARGINAL_SECTORS.md
[wu42-40]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2f04aebdd633f4f84484057b2577535e31a973ad/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md
[wu42-41]: https://github.com/the-omega-institute/trureturing-source-theories/blob/16ce4982cb046a7366732a51a814ba6409bfecea/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#41-interior-occupation-sector-for-wus-two-mode-cubic-car-inequality

## 追加锚（本行以下为增补区）

## 43. Uniform high-purity bound for Wu's two-mode cubic CAR deficit

**Theorem 43.1 (Uniform high-purity deficit).** Let $2\le r\le4$ and $16\le R<\infty$ be the cube-root warm and cold Gibbs odds. On the two active CAR modes use cold-first order $00,01,10,11$, with $J_R=e\otimes I$ and $J_r=Z\otimes e$, where $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. For $t\in\{r,R\}$ put $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$, $P_t=J_tJ_t^\ast$, $Q_t=J_t^\ast J_t$, and $\gamma_t=9/[4(1+t^3)]$. Write $D=d_R\otimes d_r$ and use Wu's exact coefficient $\alpha(R)=\alpha_3^\ast(3\log R)$, where $\alpha(t)=3(t^2-1)/[4(t^2+t+1)\log t]$ for $t>1$. The normalized physical deficit is
$$
\begin{aligned}
E_t(\rho)&=\gamma_t\left[\operatorname{Tr}\rho(t^3P_t+Q_t)
-t^2\operatorname{Tr}(\rho^{2/3}J_t\rho^{1/3}J_t^\ast)
-t\operatorname{Tr}(\rho^{1/3}J_t\rho^{2/3}J_t^\ast)\right],\\
\Delta(\rho)&=E_R(\rho)+E_r(\rho)-\alpha(R)D_{\rm rel}(\rho\Vert D),\\
D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}(\rho\log\rho)-\operatorname{Tr}(\rho\log D).
\end{aligned}
$$
Every complex trace-one PSD density $\rho$ on the two modes with $\varepsilon=1-\lambda_{\max}(\rho)\le10^{-6}$ satisfies
$$
\Delta(\rho)>\frac{3}{1000}.
$$
The bound includes all ranks, marginal occupations and coherences, with natural logarithms and $0\log0=0$.

### Proof of Theorem 43.1

The cold-first normalization is the one in §42.1. For a nonzero PSD observable $X$, set $Y=D^{1/6}XD^{1/6}$ and $\rho=Y^3/\operatorname{Tr}Y^3$. Wu's observable deficit at $s=3$ is then $(\operatorname{Tr}Y^3)\Delta(\rho)$. The coefficient above is (3.55) with $s=3$ and cap $3\log R$. The reference is faithful at every finite pair of odds, so every density in the statement is obtained by taking $X=D^{-1/6}\rho^{1/3}D^{-1/6}$. [Wu v1, (2.4) and (3.54)–(3.55)][wu43-wu] · [Normalization audit, §1](../../wu-uniform-pure-neighborhood-20261202/audit.txt)

For a rank-one projection $\pi=|\psi\rangle\langle\psi|$ and one mode $t$, suppress the subscript on $J,P,Q$. We have $P+Q=I$, $J=PJQ$, and $J$ is isometric on $\operatorname{ran} Q$. With $u=\operatorname{Tr}(\pi P)$ both mixed traces equal $|\langle\psi,J\psi\rangle|^2\le u(1-u)$ by Cauchy–Schwarz on $P\psi$ and $JQ\psi$. The single-qubit pure state $\sqrt u|0\rangle+\sqrt{1-u}|1\rangle$ attains this overlap bound. The pure relative entropy is the sum over the two modes of $d_t^{\rm pure}(u)=\log(1+t^{-3})+3u\log t$, by the product reference and the zero entropy of $\pi$. Wu's one-qubit bound gives $E_t(\pi)\ge\alpha(t)d_t^{\rm pure}(u)$ by comparison with that qubit. In particular the cold contribution at $\alpha(R)$ is nonnegative. [Wu v1, Theorem 3.1][wu43-qubit] · [Theory #171][wu43-171]

For the warm mode $t=r$, insert the overlap bound into $E_r$ and keep the exact coefficient in the entropy. Using $3\alpha(r)\log r/\gamma_r=(1+r^3)(r^2-1)/(r^2+r+1)$, we get
$$
\frac{E_r(\pi)-\alpha(R)d_r^{\rm pure}(u)}{\gamma_r}
\ \ge\ 1-\frac{\alpha(R)}{\gamma_r}\log(1+r^{-3})
-\frac{r(4r+2)}{r^2+r+1}u+r(r+1)u^2
+\frac{3(\alpha(r)-\alpha(R))}{\gamma_r}u\log r.
$$
The final term is nonnegative because $\alpha$ decreases. Indeed, its reciprocal is $(2\beta/9)[\coth(\beta/6)+\coth(\beta/3)]$ for $\beta=3\log t$, and $x\coth x$ is increasing for positive $x$ since $\sinh(2x)>2x$. Also $\log 2=\int_0^{1/3}2/(1-x^2)\,dx>2/3$, so $\alpha(R)<3/(4\log R)<9/32$. Since $\log(1+r^{-3})<r^{-3}$ and $r\ge2$, the constant term is greater than $55/64$, using
$$
\frac49\frac9{32}(1+r^{-3})\le\frac9{64}.
$$
The positive linear coefficient magnitude $r(4r+2)/(r^2+r+1)$ is at most $24/7$, since $(24/7)(r^2+r+1)-r(4r+2)=(4-r)(4r+6)/7$. Completing the square, the quadratic and linear terms cost at most $(24/7)^2/24=24/49<1/2$ on $[2,3]$, and at most $(24/7)^2/48=12/49<1/4$ on $[3,4]$. On these two intervals respectively $\gamma_r\ge9/112$ and $\gamma_r\ge9/260$. The two resulting warm floors are
$$
\frac{9}{112}\left(\frac{55}{64}-\frac12\right)=\frac{207}{7168}>\frac1{50},
\qquad
\frac{9}{260}\left(\frac{55}{64}-\frac14\right)=\frac{27}{1280}>\frac1{50}.
$$
Together with the cold bound this gives $\Delta(\pi)>1/50$.

For $\varepsilon>0$ put $a=1-\varepsilon$ and split $\rho=a\pi+\varepsilon\eta$ at a normalized eigenvector for the top eigenvalue. The density $\eta$ is supported orthogonally to $\pi$, so $\rho^p=a^p\pi+\varepsilon^p\eta^p$ for $p>0$. For a physical jump $J$ write $M_p(S)=\operatorname{Tr}(S^pJS^{1-p}J^\ast)$. For $p=1/3,2/3$ the split gives
$$
\begin{aligned}
M_p(\rho)-aM_p(\pi)-\varepsilon M_p(\eta)
={}&a^p\varepsilon^{1-p}\langle J^\ast\psi,\eta^{1-p}J^\ast\psi\rangle\\
&+a^{1-p}\varepsilon^p\langle J\psi,\eta^pJ\psi\rangle.
\end{aligned}
$$
Since $0\le\eta^s\le I$ for $s>0$, the expectations are bounded by $u$ and $1-u$, the squared norms of $J^\ast\psi$ and $J\psi$. Both scalar coefficients are at most $\varepsilon^{1/3}$. Thus the excess in each mixed trace is at most $\varepsilon^{1/3}$, independent of occupations or phases. The diagonal energy terms are affine. As $t/(t^2-t+1)$ decreases for $t\ge1$, the energy loss relative to the affine combination is at most
$$
\left[\gamma_r(r^2+r)+\gamma_R(R^2+R)\right]\varepsilon^{1/3}
\ \le\ \left(\frac32+\frac{36}{241}\right)\varepsilon^{1/3}
\ <\ \frac53\varepsilon^{1/3}.
$$

For the tail, each $E_t(\eta)\ge0$. In an orthonormal eigenbasis of $\eta^{1/3}$ with eigenvalues $x_i$, expand the energy as $\gamma_t\sum_{i,j}(t x_i-x_j)^2(t x_i+x_j)|J_{ij}|^2$, with $i$ the target. The entropy split is exact,
$$
D_{\rm rel}(\rho\Vert D)=aD_{\rm rel}(\pi\Vert D)
+\varepsilon D_{\rm rel}(\eta\Vert D)-h(\varepsilon),\qquad
h(\varepsilon)=-\varepsilon\log\varepsilon-a\log a.
$$
Indeed the $\log D$ term is affine, and the supports are orthogonal for the $\operatorname{Tr}\rho\log\rho$ term. The binary entropy contributes positively to the deficit. Also $D_{\rm rel}(\eta\Vert D)\le\log\|D^{-1}\|$, since $\operatorname{Tr}\eta\log\eta\le0$. Using $\|D^{-1}\|=(1+r^3)(1+R^3)\le(1+R^3)^2$ and $\log(1+R^3)<3\log R+\log 2$ gives
$$
\alpha(R)D_{\rm rel}(\eta\Vert D)
<\frac92+\frac32\frac{\log 2}{\log R}\le\frac{39}{8}<6.
$$
Adding these estimates and using monotonicity in $\varepsilon$ of the resulting lower bound,
$$
\Delta(\rho)>\frac{1-\varepsilon}{50}-6\varepsilon-\frac53\varepsilon^{1/3}
\ \ge\ \frac{499097}{150000000}>\frac{3}{1000}.
$$
The middle value is attained by the lower-bound expression at $\varepsilon=10^{-6}=(1/100)^3$. For $\varepsilon=0$ the pure floor applies directly. [Exact arithmetic replay](../../wu-uniform-pure-neighborhood-20261202/replay.py)

### 43.2. Antecedents and scope

Theory #171, §§35.1–35.3 and Theorem 35.4, covers the complex two-mode rank-one endpoint, including equal odds. The pure comparison above uses the same overlap, also observed by GPT Pro in the original proof development. Theory #194, Theorem 39.2 and (16), supplies the rank-at-most-one occupation-block result and pure conditional quadratic. Its Corollary 39.3 also covers a quantitative mixed neighborhood at $(2,16)$ via an occupation-block tail. The rank-one specialization and conditional iteration of Theory #202, Theorem 40.2 and §§40.5, 40.7, reduced the finite-mode pure endpoint to a strict pure qubit. The independent audit §3 gives the corresponding direct pure calculation, including equal odds. [Theory #171][wu43-171] · [Theory #194][wu43-194] · [Theory #202][wu43-202] · [Independent audit](../../wu-uniform-pure-neighborhood-20261202/audit.txt)

The repeated-middle anchor and cube-gap estimates (35.10) and (36.4) in Theory #180 already imply $\Delta>1/1000$ for $\varepsilon\le1/1000001$ in the same odds bracket. In audit §6 the largest root is scaled to one, the upper middle root satisfies $x^3\le B=10^{-6}$, and the warm anchor entropy, middle-gap cost and root-scaled mass give the lower estimate
$$
\frac{(17/224)(1/65-19B)-15B}{1+3B}
=\frac{3352121}{2912008736}>\frac1{1000}.
$$
Here $x^3\le \varepsilon/(1-\varepsilon)$. This exceeds the radius and margin in the original direct proof. The improvement in Theorem 43.1 is the stronger uniform mixed-state certificate from the audit's weighted cross-trace bound and warm pure floor. [Theory #180][wu43-180] · [Original proof](../../wu-uniform-pure-neighborhood-20261202/proof.txt) · [Independent audit, §§5–6](../../wu-uniform-pure-neighborhood-20261202/audit.txt)

The radius is sufficient for the stated two-mode margin. Combining it with the occupation cuts through Theory #221, a negative deficit in the stated odds bracket must have $\varepsilon>10^{-6}$, $9/(50R^3)<q<1/5$ and $0\le w<1/5$, with $q,w$ the cold and warm empty occupations. The unrestricted two-mode problem and Wu's full conjecture remain open. [Theory #221 and §42][wu43-221]

[wu43-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu43-qubit]: https://arxiv.org/html/2610.33686v1#S3.Thmtheorem1
[wu43-171]: https://github.com/the-omega-institute/trureturing-source-theories/pull/171
[wu43-180]: https://github.com/the-omega-institute/trureturing-source-theories/pull/180
[wu43-194]: https://github.com/the-omega-institute/trureturing-source-theories/pull/194
[wu43-202]: https://github.com/the-omega-institute/trureturing-source-theories/pull/202
[wu43-221]: https://github.com/the-omega-institute/trureturing-source-theories/pull/221

## 追加锚（本行以下为增补区）

## 44. Cold and warm occupation cuts for Wu's cubic CAR deficit

Use the physical normalization of §§42–43. The cube-root Gibbs odds are $1\le r\le R<\infty$, with $r$ warm and $R$ cold. In cold-first order $00,01,10,11$ the jumps are $J_R=e\otimes I$ and $J_r=Z\otimes e$, where $e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$. Write $\Delta=E_R+E_r-\alpha(R)D_{\rm rel}(\rho\Vert D)$ for the normalized physical deficit of a complex trace-one PSD density $\rho$, with $D=d_R\otimes d_r$, $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$ and $E_t$ as in §43. At $s=3$ the exact coefficient and rates are
$$
\alpha(R)=\alpha_3^\ast(3\log R),\qquad
\alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\quad
\alpha(1)=\frac12,\qquad
\gamma_t=\frac9{4(1+t^3)}.
$$
Let $q=\rho_{00,00}+\rho_{01,01}$ and $w=\rho_{00,00}+\rho_{10,10}$ be the actual cold and warm empty occupations. Let $P$ be the cold occupation pinch of $\rho$, and use the conditional warm deficit $C_r(P)$ and signed gain $J_r^{\rm gain}=E_r(\rho)-E_r(P)$ of §42. Both terms are nonnegative. Blocks of mass zero contribute zero to $C_r(P)$. The signed split is $\Delta=F+C_r(P)+J_r^{\rm gain}$, where $F=E_R(\rho)-\alpha(R)\bigl[D_{\rm KL}((q,1-q)\Vert\operatorname{diag}d_R)+D_{\rm rel}(\rho\Vert P)\bigr]$. [Theory #194, §39.1][wu44-194]

### 44.1. Cold bounds

**Theorem 44.1 (Strict cold cuts and uniform bulk bound).** In the physical conventions above, take any finite $1\le r\le R$ with $R\ge16$. For every complex trace-one PSD state on the two modes, at every warm occupation and including all ranks, the cold remainder $F=\Delta-C_r(P)-J_r^{\rm gain}$ satisfies
$$
\begin{aligned}
F &> \frac7{1000}\gamma_R
&&\text{if }0\le q\le \frac2{5R^3},\\
F &> \frac{q\gamma_R R^2}{1000}
&&\text{if }\frac{91}{500}\le q\le\frac15,\\
F &> -\frac{27}{1000}\gamma_R R^2
&&\text{if }0\le q\le\frac15.
\end{aligned}
$$
At $(r,R)=(2,16)$ the first two comparison margins exceed $38/10^7$ and $25/10^6$, respectively.

### Proof of Theorem 44.1

Set $b=1-q$, $v=\|(\sqrt{\rho})_{01}\|_{\rm HS}^2$ for the off-diagonal cold block, and let $I_q(v)$ be the mutual information of the measured table with rows $(q-v,v)$ and $(v,b-v)$. Theorem 42.1 supplies this table, the compressed powers, and the signed lower bound (42.1). In the cold remainder notation it gives
$$
\begin{aligned}
F/\gamma_R &\ge c_R-\lambda_R q+R^2(q-M_1)+R(q-M_2)
                  +(\alpha(R)/\gamma_R)I_q(v),\\
c_R &= 1-(\alpha(R)/\gamma_R)\log(1+R^{-3}),\qquad
\lambda_R=\frac{R(4R+2)}{R^2+R+1},\\
M_1&=[q(q-v)(b-v)]^{1/3},\qquad M_2=[b(q-v)(b-v)]^{1/3}.
\end{aligned}
$$
The estimate extends to $q=0$ and singular states by the continuous physical formulas. For $R\ge16$, $\lambda_R<4$, $c_R>887/1000$ and $\alpha(R)/(\gamma_R R^2)>179/100$. With $\mu=\alpha(R)/(\gamma_R R^3)$ one has $\mu<113/1000$, $c_R\ge1-\mu$, and $3\mu\log R\ge85/91$. These bounds follow from the monotonic coefficient and its formula at $R=16$, as detailed in proof §2. [Theory #221, §§42.1–42.4][wu44-221] · [Proof](../../wu-cold-small-occupation-20261202/proof.txt)

For $0<q\le2/(5R^3)$ put $a=R^3q$ and $y=R^3(q-v)$. The first measured row alone gives $I_q(v)\ge(q-v)\log(1/q)-q h(y/a)$, where $h$ is the binary entropy. Using $R^2M_1\le(ay)^{1/3}$ and $R M_2\le y^{1/3}$ gives
$$
F/\gamma_R\ge 1-(1+a^{1/3})y^{1/3}+(85/91)y+\mu[-1-y\log a-a h(y/a)].
$$
The bracket is negative since $-y\log a\le-a\log a\le 1/e$. For fixed $y$, $-y\log a-a h(y/a)$ is decreasing for $y\le a\le2/5$, by its derivative and continuity. Replacing $a$ by $2/5$ and $\mu$ by $113/1000$ yields a convex function of $y$ on $[0,2/5]$. The tangent at $33/100$ has both endpoint values strictly above $7/1000$ by rational enclosures. This uniform lower bound extends to $q=0$. [Proof, §3](../../wu-cold-small-occupation-20261202/proof.txt) · [Replay](../../wu-cold-small-occupation-20261202/replay.py)

For $0<q\le1/5$, the lower bound can replace $v>qb$ by $qb$ since the $M_i$ decrease and $I_q(qb)=0$. For the resulting $v\le qb$ set $d=b-v/q\in[0,b]$, and write $U_q(d)=I_q(v)/q$. Then $U_q(0)=U_q'(0)=0$ and
$$
U_q''(s)=\frac1{q+s}+\frac2{b-s}+\frac{q}{b^2+qs}.
$$
On $q\in[l,u]\subset(0,1/5]$ put $b_l=1-l$. Each term has the respective lower bound $1/(u+s)$, $2/(b_l-s)$, $l/(b_l^2+us)$. Twice integrating and applying Jensen to each reciprocal under weight $(d-s)\,ds$ gives
$$
U_q(d)\ge\frac{d^2}{2}\left(\frac1{u+d/3}+\frac2{b_l-d/3}+\frac{l}{b_l^2+ud/3}\right).
$$
Continuity gives the bound also at $d=b$. The two mixed traces divided by $q$ are bounded by $A_l(d)=[(1+d/l)(b_l^2+ld)]^{1/3}$ and $(b_l/l)^{1/3}A_l(d)$, using monotonicity in $q$ at fixed $d$. The latter bound exceeds one even at $d=0$, so the cold remainder divided by $q\gamma_R R^2$ is bounded below by the convex function
$$
V_{l,u}(d)=\frac{17}{16}-\left(1+\frac{(b_l/l)^{1/3}}{16}\right)A_l(d)
 +\frac{179}{200}d^2\left(\frac1{u+d/3}+\frac2{b_l-d/3}+\frac{l}{b_l^2+ud/3}\right)
$$
on the depth interval $[0,b_l]$. Here $A_l$ is concave by the weighted geometric mean, and $d^2/(c+ed)$ is convex for the indicated affine denominators. The endpoint values of a tangent bound $V_{l,u}$ from below on the whole interval. The exact replay checks the margin $1/1000$ on $[91/500,37/200]$ and $[37/200,1/5]$ using tangents at $223/2000$ and $227/2000$. For the bulk it checks a tangent on each of the 198 closed cells $[k/1000,(k+1)/1000]$, $2\le k\le199$, whose endpoint minimum, truncated above at zero, times $u$ is strictly above $-27/1000$. The smaller interval $0<q\le1/500$ uses $F/(\gamma_R R^2)\ge -q^{2/3}-q^{1/3}/16>-27/1000$ from the measured bound. The case $q=0$ follows from the first cut. All margins are strict at the stated closed endpoints. [Proof, §4](../../wu-cold-small-occupation-20261202/proof.txt) · [Replay](../../wu-cold-small-occupation-20261202/replay.py) · [Independent audit, §§2–3](../../wu-cold-small-occupation-20261202/audit.txt)

### 44.2. Warm bounds and the remaining window

**Theorem 44.2 (Warm cuts with the physical CAR gain).** Suppose $2\le r\le4$, $16\le R<\infty$, and $0\le q\le1/5$. For every complex trace-one PSD state on the two modes, of any rank, either condition $0\le w\le1/500$ or $4/25\le w\le1$ implies
$$
\Delta(\rho)>\frac{\alpha(R)}{\alpha(r)}J_r^{\rm gain}+\frac1{2000}.
$$
At $r=2$, the same bound holds throughout $0\le w\le1/14$ for every finite $R\ge16$.

### Proof of Theorem 44.2

Set $\theta=1-\alpha(R)/\alpha(r)$. The conditional one-qubit bound in §41 gives $C_r(P)+J_r^{\rm gain}\ge\theta E_r(\rho)+(1-\theta)J_r^{\rm gain}$. After the fermionic swap that puts the warm mode first, the mixed-trace comparison gives $E_r(\rho)\ge e_r(w)$, where
$$
e_t(w)=\gamma_t\bigl(t w^{1/3}-(1-w)^{1/3}\bigr)^2
                    \bigl(t w^{1/3}+(1-w)^{1/3}\bigr).
$$
For fixed $t$, this convex function decreases up to the Gibbs occupation $(1+t^3)^{-1}$ and increases thereafter. For fixed $w$ it decreases in $t$ on the side $t w^{1/3}\le(1-w)^{1/3}$ and increases in $t$ on the other side, by the factored formula. Continuity includes $w=0,1$. Theorem 44.1 and $\gamma_R R^2\le9/64$ give $\Delta>(1-\theta)J_r^{\rm gain}+\theta e_r(w)-243/64000$. On $[2,9/4]$ one has $\theta>11/25$, on $[9/4,4]$ one has $\theta\ge9/26$, and at $r=2$ one has $\theta\ge71/156$. For the upper cut the endpoint comparisons use $(11/25)e_2(4/25)$ and $(9/26)e_{9/4}(4/25)$. For the lower cuts use $(9/26)e_4(1/500)$ and $(71/156)e_2(1/14)$. All four exceed $243/64000+1/2000$ by rational enclosures. [Theory #206, §41][wu44-206] · [Proof, §5](../../wu-cold-small-occupation-20261202/proof.txt) · [Replay](../../wu-cold-small-occupation-20261202/replay.py)

**Corollary 44.3 (Necessary conditions for a negative state).** In the odds bracket $2\le r\le4$, $16\le R<\infty$, a complex trace-one PSD state with $\Delta<0$ must satisfy
$$
\begin{gathered}
\frac2{5R^3}<q<\frac{91}{500},\qquad \frac1{500}<w<\frac4{25},\\
C_r(P)+J_r^{\rm gain}<\frac{27}{1000}\gamma_R R^2,\qquad
1-\lambda_{\max}(\rho)>10^{-6}.
\end{gathered}
$$
At $r=2$ the warm lower endpoint is $1/14$ for every finite $R\ge16$. At $(2,16)$ the cold lower endpoint is $1/10240$.

### Proof of Corollary 44.3

The cold cuts close the stated low interval and $[91/500,1/5]$. Theorem 42.2 already covers $[1/5,7/20]$ with the same margin and the full signed split, and Theorem 40.1 covers $[7/20,1]$. The bulk inequality bounds the signed sum and Theorem 44.2 excludes the warm edges. Theorem 43.1 gives $\Delta>3/1000$ for $1-\lambda_{\max}(\rho)\le10^{-6}$ at every occupation and rank in this odds bracket. The preceding marginal and matched-basis exclusions apply on their respective domains. [Theory #221][wu44-221] · [Theory #202][wu44-202] · [Theory #223][wu44-223]

### 44.3. Obstruction to omitting the warm gain

**Proposition 44.4 (Negative cold remainder on the Gibbs pinch).** At $(r,R)=(2,16)$, in the above cold-first CAR order, the faithful state
$$
\rho=\frac1{9\cdot4097}
\begin{pmatrix}
1&0&0&64\\
0&8&0&0\\
0&0&4096&0\\
64&0&0&32768
\end{pmatrix}
$$
has $P=D$, $C_2(P)=0$, $-14/10^7<F<-13/10^7$, $75/10^7<J_2^{\rm gain}<77/10^7$, and $\Delta>6/10^6$. Its occupations lie strictly inside the window in Corollary 44.3 and its signed sum is below that corollary's cap. At every finite pair $2\le r\le4$, $R\ge16$, sufficiently small nonzero real $\varepsilon$ gives the same sign comparison $F<0<\Delta$ and $C_r(P)=0$ for the faithful state $\rho_\varepsilon=D+\varepsilon K$, where $K=|00\rangle\langle11|+|11\rangle\langle00|$.

### Proof of Proposition 44.4

For the displayed state, $32768>64^2$ guarantees faithfulness and its diagonal is $D$. Its only coherence is between $00$ and $11$, so the mixed traces for both physical jumps use diagonal entries of the powers. The exact replay encloses the two corner eigenvalues, computes the diagonals by affine interpolation of $x^{1/3}$ and $x^{2/3}$ on these eigenvalues, and encloses the logarithmic entropy term. Here $E_r(P)=0$ and the calculated warm energy is exactly the gain. Its upper bound $77/10^7$ is below $(27/1000)\gamma_{16}16^2=1944/512125$. The cold Gibbs marginal slice for this benchmark was already certified in Theory #187. [Theory #187][wu44-187] · [Proof, §6](../../wu-cold-small-occupation-20261202/proof.txt) · [Replay](../../wu-cold-small-occupation-20261202/replay.py)

For the perturbation, let $u>0$ and $v=(rR)^3u$ be the corner entries of $D$. Then $H=D_{\rm rel}(\rho_\varepsilon\Vert D)=\varepsilon^2\log[u,v]+O(\varepsilon^3)$, where $f[u,v]$ denotes the divided difference. The two physical mode generators each fix $K$. The quadratic term in either energy is $(9/4)\varepsilon^2 x^{1/3}[u,v]x^{2/3}[u,v]$. Thus $E_t/H\to\alpha(rR)$ for $t=r,R$. The cold remainder ratio tends to $\alpha(rR)-\alpha(R)<0$. The full ratio tends to $2\alpha(rR)-\alpha(R)>\alpha(R)/3$, by $\log(rR)\le(3/2)\log R$ and strict increase of $(t^2-1)/(t^2+t+1)$. The warm term is again exactly the gain. This is the divided-difference argument used for the local fixed-marginal inert-ancilla obstruction, here with both actual CAR mode energies. [Proof, §6](../../wu-cold-small-occupation-20261202/proof.txt) · [Independent audit, §5](../../wu-cold-small-occupation-20261202/audit.txt)

### 44.4. Sources and verification

Wu v1 supplies the cubic coefficient, physical normalization and sharp one-qubit bound. This appendix continues Theorem 42.1 in Theory #221 (merge 92f31b66f66141a5270ad09ee79ee00036f11835) and the high-purity exclusion of Theory #223 (merge 9309155a3be46973bb0d06b6e1dd4d12055738a9). The new cold upper interval is $[91/500,1/5)$, adjoining the closed interval of Theorem 42.2. The low cold extension, full-row Jensen bulk bound, tightened warm cuts, and explicit sign comparison are relative to these preceding results. The complete proof and dependency-free exact replay accompany the independent audit, which also checked the 198 closed bulk cells by a separate rational computation. The sign of the deficit on the full residual sector remains open. [Wu v1, (3.54)–(3.55)][wu44-wu] · [Proof](../../wu-cold-small-occupation-20261202/proof.txt) · [Replay](../../wu-cold-small-occupation-20261202/replay.py) · [Independent audit](../../wu-cold-small-occupation-20261202/audit.txt)

[wu44-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu44-187]: https://github.com/the-omega-institute/trureturing-source-theories/pull/187
[wu44-194]: https://github.com/the-omega-institute/trureturing-source-theories/pull/194
[wu44-202]: https://github.com/the-omega-institute/trureturing-source-theories/pull/202
[wu44-206]: https://github.com/the-omega-institute/trureturing-source-theories/pull/206
[wu44-221]: https://github.com/the-omega-institute/trureturing-source-theories/pull/221
[wu44-223]: https://github.com/the-omega-institute/trureturing-source-theories/pull/223

## 追加锚（本行以下为增补区）

## 45. Cold marginal spectral sectors for Wu's cubic CAR deficit

Work in warm-first CAR order $00,01,10,11$ with $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_r=e\otimes I$ and $J_R=Z\otimes e$. The fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ transports these jumps to the cold-first conventions of §44. Let $D=d_r\otimes d_R$, with $d_t,\gamma_t,\alpha(t)$ as in §40.1, and put $\alpha=\alpha(R)=\alpha_3^\ast(3\log R)$ and $\theta=1-\alpha(R)/\alpha(r)$. For a complex trace-one PSD two-mode state $\rho$, use the ordinary tensor partial trace in this warm-first representation and define

$$
\sigma=\operatorname{Tr}_{\rm warm}\rho,\qquad s=\lambda_{\min}(\sigma),\qquad q=\sigma_{00},\qquad
\Delta=E_R(\rho)+E_r(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
$$

In cold-first coordinates the physical cold reduction has off-diagonal entry $\rho_{00,10}-\rho_{01,11}$. In warm-first coordinates the cold occupation pinch $P_c$ acts on the second bit. Use the physical gain $J_r^{\rm gain}=E_r(\rho)-E_r(P_c)\ge0$, with $P_c$ also denoting the pinched state. The positive mode energies have the normalization

$$
E_t(S)=\gamma_t\bigl[\operatorname{Tr}S(t^3 J_tJ_t^\ast+J_t^\ast J_t)
-t^2\operatorname{Tr}(S^{2/3}J_t S^{1/3}J_t^\ast)
-t\operatorname{Tr}(S^{1/3}J_t S^{2/3}J_t^\ast)\bigr],\qquad t\in\{r,R\}.
$$

For a nonzero PSD observable $X$, the substitution $G=D^{1/6}$, $Y=GXG$ and $\rho=Y^3/\operatorname{Tr}Y^3$ gives the original Wu deficit $(\operatorname{Tr}Y^3)\Delta$. Every such density arises from this substitution. The zero observable has zero deficit. Theorem 40.1 gives dimension-free occupation transfer for the active remainder, with the full physical deficit also carrying the environment terms. Here the spectral hypotheses concern two active modes and cover each entire fiber, including coherent marginals and all ranks. [Wu v1, (3.54)–(3.55)][wu45-wu] · [Proof, §§1–2](../../wu-interior-remaining-20261202/proof.txt)

### 45.1. Small least eigenvalue

**Theorem 45.1 (Analytic small cold marginal bound).** Suppose $2\le r\le4$, $16\le R<\infty$ and $0\le q\le1/5$. For every complex trace-one PSD two-mode CAR state with $s\le\max\{1/(8R^3),(3q/4)^3\}$,

$$
\Delta>\theta J_r^{\rm gain}+\gamma_R/100 .
$$

If $s\le1/(8R^3)$ the same estimate holds with $\gamma_R/10$.

### Proof of Theorem 45.1

Write $G_R=E_R(\rho)-E_R(\sigma;e)$, where $E_R(\cdot;e)$ is the one-qubit energy with jump $e$. Lieb concavity of the mixed traces gives convexity of the energies. Pinching the warm occupation averages parity conjugations that preserve $E_R$. The two signed cold jumps on the resulting warm blocks have the same one-qubit energy, and convexity and homogeneity bound their sum below by $E_R(\sigma;e)$. Thus $G_R\ge0$. The entropy chain is

$$
\Delta=\delta_R(\sigma)+G_R+E_r(\rho)-\alpha D_{\rm rel}(\rho\Vert d_r\otimes\sigma),
\qquad
\delta_R(\sigma)=E_R(\sigma;e)-\alpha D_{\rm rel}(\sigma\Vert d_R).
$$

For singular $\sigma$, PSD gives $\operatorname{supp}\rho\subseteq\mathbb C^2\otimes\operatorname{supp}\sigma$. Pinch in a cold eigenbasis of $\sigma$ to obtain $P_\sigma$. The jump $J_r$ commutes with the cold basis conjugations, so $J_\sigma=E_r(\rho)-E_r(P_\sigma)\ge0$. The entropy chain for $P_\sigma$ splits the conditional entropy into the weighted relative entropies of the actual warm conditionals and the cost $K=S(P_\sigma)-S(\rho)$. An isometry copying the cold basis index gives marginal entropies $S(P_\sigma),h(s)$ and joint entropy $S(\rho)$. Araki–Lieb yields $K\le h(s)$. Applying Wu's one-qubit bound at $\alpha(r)$ to the two warm conditionals gives

$$
E_r(\rho)-\alpha D_{\rm rel}(\rho\Vert d_r\otimes\sigma)
\ge \theta E_r(\rho)+(1-\theta)J_\sigma-\alpha h(s).
$$

This cancels the $+\alpha h(s)$ in $\delta_R(\sigma)$. Set $x=s^{1/3}$ and let $\xi=(q-s)/(1-2s)$ be the empty weight of the larger eigenvector of $\sigma$. Then $0\le\xi\le q$. The mixed traces $M_1=(\sigma^{2/3})_{00}(\sigma^{1/3})_{11}$ and $M_2=(\sigma^{1/3})_{00}(\sigma^{2/3})_{11}$ satisfy $M_1\le q-(1-x)q^2+x^2$ and $M_2\le q-(1-x^2)q^2+x$. These follow by bounding $(1-s)^{1/3}\le1$ in each product, expanding in $\xi$, and using monotonicity up to $q\le1/5$. The resulting lower bound for $\Delta-G_R-\theta E_r(\rho)-(1-\theta)J_\sigma$, divided by $\gamma_R$, is

$$
c_R-\lambda_R q+[R^2(1-x)+R(1-x^2)]q^2-R^2x^2-Rx ,
$$

where §44 gives $c_R>887/1000$ and $\lambda_R<4$. If $x\le 1/(2R)$, the subtracted constant is at most $3/4$ and the quadratic coefficient is at least $248$. Completing the square gives a floor strictly above $887/1000-3/4-1/62>1/10$. If $x\le3q/4$, after accounting for $R^2x^2$ and $Rx$ the quadratic coefficient is at least $(23/80)R^2$ and the magnitude of the negative linear coefficient is at most $R$. The floor is strictly above $887/1000-20/23>1/100$. Finally $E_r(\rho)\ge J_r^{\rm gain}$ since the pinched energy is nonnegative. [Theory #225][wu45-225] · [Proof, §§2–3](../../wu-interior-remaining-20261202/proof.txt)

### 45.2. Joint bound with the physical warm gain

**Theorem 45.2 (Uniform signed bound above a cold marginal floor).** Suppose $2\le r\le4$, $16\le R<\infty$ and $0\le q\le1/5$. For every complex trace-one PSD two-mode CAR state with $s\ge23/1000$,

$$
\Delta>(1-\theta)J_r^{\rm gain}+\gamma_R R^2/1000.
$$

### Proof of Theorem 45.2

In the warm-first blocks of $V=\sqrt{\rho}=\left(\begin{smallmatrix}A&C\\ C^\ast&B\end{smallmatrix}\right)$ write $a=1/(1+r^3)$, $b=1-a$, $T=\sqrt a\,A+\sqrt b\,B$, $W=\sqrt b\,A-\sqrt a\,B$, $v=\|C\|_{\rm HS}^2$, $z=\|W\|_{\rm HS}^2$, and $p=z+2v$. Then

$$
\sigma=T^2+W^2+CC^\ast+C^\ast C,\qquad \operatorname{Tr}T^2=1-p,\qquad E_r(\rho)\ge2(v+z)\ge p.
$$

For the energy comparison, Cauchy–Schwarz gives $(u^{3/2}-t^{3/2})^2\le(9/8)(u-t)^2(u+t)$ for $u,t\ge0$. Apply it to the directed cubic spectral cells of $E_r$ to lower-bound $E_r(\rho)$ by $(8/9)\gamma_r\|r^{3/2}VJ_r-J_rV\|_{\rm HS}^2=2(v+z)$. The physical cold off-block norm $v_c$ of $V$ is invariant under the fermionic swap. Orthogonality of the real coefficient transformation $(A,B)\mapsto(T,W)$ gives

$$
v_c=|T_{01}|^2+|W_{01}|^2+|C_{01}|^2+|C_{10}|^2\le |T_{01}|^2+p/2 .
$$

The conditional warm lower bound in §44 gives $\Delta-(1-\theta)J_r^{\rm gain}\ge F+\theta E_r(\rho)$, where $F=\Delta-C_r(P_c)-J_r^{\rm gain}$. Since $\theta/(\gamma_R R^2)\ge32/13$, the uniform loss in Theorem 44.1 gives the desired bound for $p\ge23/2000$.

For $p\le23/2000$, set $S=23/1000-p$. Then $\lambda_{\min}(T^2)\ge S>0$, $(T^2)_{00}\le q$ and $\operatorname{Tr}T^2=1-p$. For a PSD two-by-two matrix of trace $m_T$, upper left entry $d_T$ and least eigenvalue $s_T$, its square root has off-diagonal squared modulus $(d_T-s_T)(m_T-d_T-s_T)/(m_T+2\sqrt{s_T(m_T-s_T)})$. Apply this with the matrix $T^2$. The fraction increases in $d_T$ up to $m_T/2$, decreases in $s_T$ on $[0,d_T]$ for $d_T\le m_T/2$, and increases in $m_T$ for fixed $d_T,s_T$. Replacing these variables by $q,S,1$ yields

$$
v_c\le \frac{(q-S)(1-q-S)}{1+2\sqrt{S(1-S)}}+\frac p2.
$$

On a closed occupation cell $[l,u]$ the proof of Theorem 44.1 gives $F/(\gamma_R R^2)\ge qV_{l,u}(d)$ with the same convex $V_{l,u}$ and $d=\max(0,1-q-v_c/q)$. For a cell $[p_-,p_+]$, put $S_-=23/1000-p_+$. The coherence estimate gives the closed range $d_-\le d\le1-l$, where

$$
d_-=\max\left(0,\,1-u-\frac{(1-S_-/u)(1-l-S_-)}{1+2\sqrt{S_-(1-S_-)}}-\frac{p_+}{2l}\right).
$$

A tangent to $V_{l,u}$ gives a floor $Y$ from its two endpoint values on this range. Hence $\min(lY,uY)+(32/13)p_-$ bounds $(\Delta-(1-\theta)J_r^{\rm gain})/(\gamma_R R^2)$ below. Exact rational enclosures give a floor of at least $2017/10^6$ on the $177\cdot23=4071$ closed cells of widths $1/1000$ and $1/2000$ covering $[23/1000,1/5]\times[0,23/2000]$. [Theory #225][wu45-225] · [Proof, §§4 and 6](../../wu-interior-remaining-20261202/proof.txt) · [Replay](../../wu-interior-remaining-20261202/replay.py)

### 45.3. Lower marginal floors at larger cold odds

**Theorem 45.3 (Cold marginal floors at larger odds).** For every complex trace-one PSD two-mode CAR state with $2\le r\le4$, $0\le q\le1/5$, and finite $R$, the deficit is strictly positive whenever $(R,s)$ meets one of the following closed bounds.

| Minimum $R$ | Minimum $s$ |
| ---: | ---: |
| 96 | $7/500$ |
| 128 | $9/1000$ |
| 256 | $1/250$ |
| 512 | $1/800$ |
| 1024 | $1/1800$ |
| 2048 | $1/4000$ |

Strict positivity also holds when $R\ge256$ and $s\ge3/(32R)+9/R^{4/3}$.

### Proof of Theorem 45.3

Use the square-root blocks of Theorem 45.2. Theorem 44.1 and the conditional warm bound give strict positivity if $\theta E_r(\rho)\ge(27/1000)\gamma_R R^2$. In the other branch $p\le E_r(\rho)<(27/1000)\gamma_R R^2/\theta$. The identity for $\sigma$ gives $T^2\ge\sigma-pI$ and $T^2\le\sigma$.

When $T>0$, let $m=\lambda_{\min}(T^2)$, $L=\lambda_{\max}(\rho)$ and $c(k)=(k\log k-k+1)/(\sqrt{k}-1)^2$ with the continuous values at $0,1$. The function $c$ is increasing by the integral Taylor formula for $u^2\log u^2-u^2+1$ at $u=1$. For $\eta=\tfrac{\alpha}2[c(L/(am))+c(L/(bm))]$,

$$
\Delta\ge \delta_R(\sigma)+G_R+\alpha D^+(\sigma\Vert T^2)+(1-\eta)E_r(\rho),
$$

where $D^+(S\Vert Q)=\operatorname{Tr}S(\log S-\log Q)-\operatorname{Tr}S+\operatorname{Tr}Q\ge0$. In the eigenbases of $\rho$ and $Q=d_r\otimes T^2$, compare the scalar summands of $D^+(\rho\Vert Q)$ to squared differences of roots using $c(L/(am))$ and $c(L/(bm))$ on the two reference columns. The column norms squared of $\sqrt{\rho}-\sqrt Q$ are $v+bz$ and $v+az$, so the resulting entropy cost is at most $\eta E_r(\rho)/\alpha$. The exact entropy difference $D^+(\rho\Vert Q)-D^+(\sigma\Vert T^2)=D_{\rm rel}(\rho\Vert d_r\otimes\sigma)$ gives the displayed inequality. All sums admit zero state eigenvalues.

For a table row $(R_0,s_0)$ split $r$ into 128 closed cells $[l,u]$ of width $1/64$. Monotonicity of $\alpha(R)$ and $\gamma_R R^2$ gives the upper bound $\epsilon=(27/1000)\gamma_{R_0}R_0^2/(1-\alpha(R_0)/\alpha(u))$ for $p$ and $E_r(\rho)$ in this branch. The replay encloses $\epsilon<s_0$, so $m\ge s_0-\epsilon>0$. Using $\|T\|_{\rm op}\le\sqrt{1-s_0}$ and $\|W\|_{\rm op},\|C\|_{\rm op}\le\sqrt{\epsilon/2}$, bound $\|A\|_{\rm op}$ and $\|B\|_{\rm op}$ by the inverse relations for $T,W$. These bounds and the off-block bound form a scalar two-by-two matrix giving an upper bound for $\|V\|_{\rm op}$. Its square, capped at one, gives the upper bound for $L$. Monotonicity of $c$ then yields $\eta<999/1000$ in all 768 closed cells and for the full half-lines $R\ge R_0$.

For the analytic floor, $R\ge256$ implies $\alpha(R)/\alpha(r)<7/20$ and $p<243/(2600R)<3/(32R)$ in the second branch. Thus $m\ge9/R^{4/3}$. Use $L\le1$ and the resulting upper bounds $(1+r^3)R^{4/3}/9$ and $(1+r^{-3})R^{4/3}/9$ for the two ratios. Both upper bounds exceed $64$. The estimate $c(k)\le\log k$ for $k\ge64$ follows from $u^2-1\ge2(2u-1)\log u$ for $u=\sqrt k\ge8$ by two differentiations. With $r^{3/2}+r^{-3/2}\le65/8$ this gives $\eta\le 1-(3/(4\log R))\log(72/65)<1$. Each table or analytic floor exceeds the least eigenvalue of $d_R$, so $\delta_R(\sigma)>0$ by the strict cubic qubit Lemma 35.3. [Proof, §§4–5](../../wu-interior-remaining-20261202/proof.txt) · [Replay](../../wu-interior-remaining-20261202/replay.py) · [Strict cubic qubit bound](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md)

**Corollary 45.4 (Unrestricted cold occupation ranges at large odds).** For every complex trace-one PSD two-mode CAR state with $2\le r\le4$ and finite $R$, the deficit is strictly positive at every warm occupation if any of the following holds.

- $R\ge512$ and $q\ge3/20$.
- $R\ge1024$ and $q\ge11/100$.
- $R\ge2048$ and $q\ge17/200$.
- $R\ge4096$ and $q\ge7/(6R^{1/3})$.

### Proof of Corollary 45.4

For $q\le1/5$, a floor $s_0$ of Theorem 45.3 gives full coverage once $(3q/4)^3\ge s_0$. The exact sufficient endpoint from a table floor is $q=(4/3)s_0^{1/3}$. The three listed tabular thresholds satisfy this comparison by rational arithmetic. For $R\ge4096$ the analytic floor is at most $21/(32R)$, and the fourth occupation bound gives $(3q/4)^3\ge(7/8)^3/R>21/(32R)$. Theorem 42.2 covers $q\in[1/5,7/20]$ and Theorem 40.1 covers $q\in[7/20,1]$ with nonnegative actual warm conditional deficits. [Theory #221][wu45-221] · [Theory #202][wu45-202] · [Proof, §5](../../wu-interior-remaining-20261202/proof.txt)

### 45.4. Faithful state within the previously open occupation window

**Proposition 45.5 (Positive deficit with a negative measured certificate).** At $(r,R)=(2,16)$ in warm-first order, set $M=\operatorname{diag}(1/25,1,2/25,2)$ and $O=\frac1{37}\left(\begin{smallmatrix}35&-12\\12&35\end{smallmatrix}\right)$. Let $U=W_0(I\otimes O)$, where $W_0$ fixes $01,10$ and rotates the ordered $00,11$ plane by $\left(\begin{smallmatrix}c&-h\\h&c\end{smallmatrix}\right)$, where $c=(1-t^2)/(1+t^2)$ and $h=2t/(1+t^2)$ for $t=1/2000$. The faithful state $\rho=UM^3U^\ast/\operatorname{Tr}M^3$ satisfies

$$
1/10<q<11/100,\qquad 1/14<w<4/25,\qquad
0<s<(3q/4)^3,\qquad 1-\lambda_{\max}(\rho)>10^{-6},
$$

$$
76/10^8<J_2^{\rm gain}<77/10^8,\qquad
157/10^5<\Delta<158/10^5 .
$$

It satisfies the signed-sum cap of Corollary 44.3. Its full measured lower bound (42.1), including the actual conditional warm deficit and the physical warm gain, is below $-17/10^5$.

### Proof of Proposition 45.5

The rational orthogonal frame and the eigenvalues give the occupations and the physical reduced spectrum. The replay computes the mixed traces using the fermionic swap and both signed jumps, the pinched warm energy by two-by-two spectral interpolation, and the entropy from the eigenvalues and occupations. It bounds $C_2(P_c)+J_2^{\rm gain}\le E_2(\rho)<10^{-5}$. Even adding $E_2(\rho)$ to the measured cold bound of Theorem 42.1 leaves a value below $-17/10^5$. [Theory #221][wu45-221] · [Proof, §7](../../wu-interior-remaining-20261202/proof.txt) · [Replay](../../wu-interior-remaining-20261202/replay.py)

### 45.5. Remaining sector and verification

Corollary 45.4 extends the strict occupation range below the $91/500$ edge of Theorem 44.1 at the stated larger odds. Within the occupation window of Corollary 44.3, a negative state must also satisfy $\max\{1/(8R^3),(3q/4)^3\}<s<23/1000$ and lie strictly below each applicable floor of Theorem 45.3. The sign on the resulting intermediate sector remains open. The companion replay uses outward rational intervals for the joint cells, the warm-odds cells and the faithful state. [Proof](../../wu-interior-remaining-20261202/proof.txt) · [Replay](../../wu-interior-remaining-20261202/replay.py) · [Independent audit](../../wu-interior-remaining-20261202/audit.txt)

[wu45-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu45-202]: https://github.com/the-omega-institute/trureturing-source-theories/pull/202
[wu45-221]: https://github.com/the-omega-institute/trureturing-source-theories/pull/221
[wu45-225]: https://github.com/the-omega-institute/trureturing-source-theories/pull/225

## 追加锚（本行以下为增补区）

## 46. Warm energy and cold eigenbasis coherence

Use the warm-first CAR order and physical signed normalization of §45. The warm and cold jumps are $e\otimes I$ and $Z\otimes e$. Write $\sigma=\operatorname{Tr}_{\rm warm}\rho$, $q=\sigma_{00}$ and $s=\lambda_{\min}(\sigma)$. Let $P_\sigma$ pinch $\rho$ in a cold eigenbasis of $\sigma$, let $K=S(P_\sigma)-S(\rho)$, and let $u$ be the squared Hilbert–Schmidt norm of the cold off-diagonal block of $\sqrt{\rho}$ in this basis. Use $\theta=1-\alpha(R)/\alpha(r)$. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

**Theorem 46.1 (Cold coherence bound from the warm energy).** For every complex two-mode CAR density and finite cube-root odds $1\le r\le R$, set $E=E_r(\rho)$ and use the warm square-root variables $T,W,C,v,z,p$ of §45.2. If $p\le1/3$, then $u\le p/2$. This coefficient is sharp in terms of $p$ at any faithful cold marginal with distinct eigenvalues. If $E\le1/3$ then $u\le E/2$. At $s>0$, the entropy obeys
$$
K\le H_s(u)=s\,h(u/s)+(1-s)h(u/(1-s))
$$
with binary entropy $h$. The deficit has the identity
$$
\Delta=\delta_R(\sigma)+G_R+\theta E
 +(1-\theta)J_\sigma+(1-\theta)R_\sigma-\alpha(R)K,
$$
where $G_R=E_R(\rho)-E_R(\sigma;e)$, $J_\sigma=E_r(\rho)-E_r(P_\sigma)$, and $R_\sigma$ is the mass-weighted warm conditional deficit for $P_\sigma$ at $\alpha(r)$. These three terms are nonnegative.

For the energy bound use $\sigma=T^2+N$, $N=W^2+CC^\ast+C^\ast C$. Section 45.2 gives $p=\operatorname{Tr}N\le E$. In the cold eigenbasis put $L=|W_{01}|^2+|C_{01}|^2+|C_{10}|^2$ and $D_0=p-2L$. The entries of $N$ satisfy $|N_{01}|\le\sqrt{2 D_0L}$. Indeed the $W^2$ term is bounded by $\sqrt{2(|W_{00}|^2+|W_{11}|^2)}|W_{01}|$, and the other terms by $(|C_{00}|+|C_{11}|)(|C_{01}|+|C_{10}|)$. Apply Cauchy–Schwarz to these two bounds. Since $(T^2)_{01}=(\operatorname{Tr}T)T_{01}=-N_{01}$ and $(\operatorname{Tr}T)^2\ge1-p$, one gets $u=L+|T_{01}|^2\le L+2D_0 L/(1-p)$. For $p\le1/3$, the last term is at most $D_0/2$. To attain $u=p/2$, take diagonal faithful $\sigma$, $C=0$, $W$ purely off-diagonal with real entries $w>0$, and $T=\sqrt{\sigma-w^2I}$. The inverse warm block transformation gives positive diagonal blocks of $\sqrt\rho$ for sufficiently small $w$. Squaring yields cold marginal $\sigma$, $u=w^2$, and $p=2w^2$.

Vectorize $\sqrt{\rho}$ to purify $\rho$, and measure the cold basis on the first system and the conjugate cold basis on its purifying copy. Their probability table has diagonal $(s-u,1-s-u)$ and off-diagonal entries $u$. After the first measurement the conditional purification is pure. Its two reduced entropies coincide, so the Holevo information with the full purifying system is $S(\rho)-\sum_i s_i S(\tau_i)$. The conditional entropy before the second measurement is then $K$. Measuring the purifying cold basis decreases mutual information and increases this conditional entropy. The conditional entropy of the table is $H_s(u)$, hence $K\le H_s(u)$. For the deficit identity, combine the marginal chain of §45.1 with $D(\rho\Vert d_r\otimes\sigma)=K+\sum_i s_iD(\tau_i\Vert d_r)$, where $\tau_i$ are the actual normalized warm blocks of $P_\sigma$. Warm pinching, Lieb concavity and the signed cold jump give $G_R\ge0$. Cold basis pinching leaves the warm jump invariant and gives $J_\sigma\ge0$. The sharp one-mode inequality gives $R_\sigma\ge0$.

**Corollary 46.2 (Strict deficit on an intermediate CAR region).** At $(r,R)=(2,16)$ every complex trace-one PSD density with $q\in[1/10,11/100]$, $s\in[1/600,1/500]$ and $E_2(\rho)\le1/1150$ has $\Delta>1/4000$. This conclusion transfers to all nonzero PSD observables in the region by the normalization of §45.

For the cold marginal floor, set $x=s^{1/3}$, $y=(1-s)^{1/3}$ and $\xi=(q-s)/(1-2s)$ in the physical cold basis. The two mixed traces in the one-mode energy are
$$
M_1=(x^2+(y^2-x^2)\xi)(y-(y-x)\xi),\qquad
M_2=(x+(y-x)\xi)(y^2-(y^2-x^2)\xi).
$$
For $x\le127/1000$ and $0\le\xi\le q\le11/100$, bounding $y$ by one gives $M_1\le q-(1-x)q^2+x^2$ and $M_2\le q-(1-x^2)q^2+x$. The bounds follow by expanding the products and using the monotonicity of the respective quadratics through $q=11/100$. With $\gamma=9/(4\cdot4097)$, $c=1-(\alpha/\gamma)\log(4097/4096)$ and $\lambda=16\cdot66/273$, the cold deficit is at least
$$
\gamma\big[c-\lambda q+(256(1-x)+16(1-x^2))q^2-256x^2-16x\big]+\alpha h(s).
$$
The field identity uses $(16^3-1)-3\alpha\log(16)/\gamma=256+16-\lambda$. From $842/1215<\log 2<7/10$ one gets $1/4<\alpha<253/1000$, $c>887/1000$ and $\lambda<4$. The logarithm bounds follow from the first three terms and the geometric remainder of the series for $2\operatorname{arctanh}(1/3)$. Substituting $x=127/1000$, $c=887/1000$ and $\lambda=4$ lowers the bracket. The resulting quadratic increases on $[1/10,11/100]$ by its derivative at $1/10$, giving the lower bound $-20510779/6250000$. Also $h(s)\ge h(1/600)>(6+599/600)/600$ by $\log 600>6$ and $-\log(1-1/600)>1/600$. The positive cold marginal floor is therefore strictly greater than $4106571979/3687300000000$.

For the entropy, $h(a)\le a\log(1/a)+a$ and $u\le E/2$ give
$$
K\le (E/2)\,[2+\log(4/(500E^2))]
$$
with the continuous value at zero. Here $v[2+\log(s(1-s)/v^2)]$ increases through $E/2$ and $s\le1/500$. Use $\theta=71/156$ and $\alpha(16)<51/200$. The contribution $\theta E-(51/200)(E/2)[2+\log(4/(500E^2))]$ decreases through $1/1150$, since the logarithm is at least $\log(10580)>4$. The sum of terms 0 through 16 of the exponential series gives $\exp(93/10)>10580$. Thus the cold floor $4106571979/3687300000000$ yields
$$
\Delta>
\frac{4106571979}{3687300000000}
+\frac{71}{156\cdot1150}
-\frac{51}{200}\frac{113}{23000}
>\frac1{4000}.
$$


In this region the measured envelope of (42.1) can be negative even with its true conditional warm contribution. Set $M=\operatorname{diag}(1/16,1/2,1/8,1)$ and $O=\frac1{37}\left(\begin{smallmatrix}35&-12\\12&35\end{smallmatrix}\right)$. Use $t=1/2000$, $c_t=(1-t^2)/(1+t^2)$ and $h_t=2t/(1+t^2)$. Let $V_{ij}(\zeta)$ act on the ordered plane $(i,j)$ by the unitary matrix $\left(\begin{smallmatrix}c_t&-\bar\zeta h_t\\\zeta h_t&c_t\end{smallmatrix}\right)$ and fix its complement. In zero-based occupation coordinates take $U=V_{02}(1)V_{03}(i)(I\otimes O)$ and $\rho=UM^3U^\ast/\operatorname{Tr}M^3$. Direct rational enclosures give $q\in(1067,1068)/10000$, $s\in(195,196)/100000$ and $E_2(\rho)\in(17,18)/10^7$. The full lower envelope in (42.1) is below $-2/1000$ while the actual deficit lies in $(288,289)/100000$. Indeed the conditional warm sum in (42.1) is at most $E_2(\rho)$, so its lower envelope is bounded above by the sum of the measured cold term and the exact warm energy. These strict comparisons hold on an open neighborhood of this faithful complex density. The older warm-ray criterion of §39.1 also certifies this fixture. In its warm block form the Schur inequality $(1/250)A-CB^{-1}C^\ast>0$ makes the squared ray amplitude less than $1/250$. Both normalized cold blocks satisfy the cold marginal rectangle above. The corresponding ray lower bound exceeds $138632675089/335544300000000$, using nonnegativity of its energy gain and $H(1)\le\log 2$. The unrestricted intermediate sector and Wu's Conjecture 3.14 remain open.
 The replay evaluates the actual signed energies in the rational complex eigenframe and uses outward rational enclosures for the logarithms and positive roots. [Exact replay](../../wu-warm-energy-20261203/replay.py)

## 追加锚（本行以下为增补区）

## 47. Spectral control of cold pinching entropy

Use the signed CAR conventions of §§45–46. Let $u$ be the squared Hilbert–Schmidt norm of the cold off-block of $\sqrt\rho$ in a cold marginal eigenbasis, and let $K=S(P_\sigma\rho)-S(\rho)$ for the corresponding pinch.

**Theorem 47.1 (Sharp condition-number bound for a binary pinch).** For any faithful density $\rho$ and any binary orthogonal pinch, with $u$ defined in the same way and $\kappa=\lambda_{\max}(\rho)/\lambda_{\min}(\rho)$, one has
$$
K\le c(\kappa)u,
\qquad
c(k)=\frac{\sqrt k+1}{\sqrt k-1}\log k,
\qquad
c(1)=4.
$$
For each $\kappa>1$ the coefficient is optimal across binary pinches, including pinches in a cold marginal eigenbasis of two-mode densities.

Write the pinch as $P=(\rho+U\rho U)/2$ for a Hermitian reflection $U$ and put $H=\rho-P$. The even-power entropy integral in §13 of [the rank-two and unequal-temperature volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md) gives $K\le D(\rho\Vert U\rho U)/4$. In detail, writing $P=\operatorname{diag}(A,B)$ and $C$ for the off-block of $H$, put $M_x=(A+xI)^{-1/2}C(B+xI)^{-1}C^*(A+xI)^{-1/2}$. The entropy increment at $P+tH$ is $\int_0^\infty-\log\det(I-t^2M_x)\,dx$. The scalar inequality $-\log(1-y)\le y/(1-y)$ on $[0,1)$ bounds this increment at $t=1$ by half its derivative. That derivative is $\operatorname{Tr}H\log\rho=D(\rho\Vert U\rho U)/2$.

In an eigenbasis of $\rho$ with eigenvalues $\lambda_i$, Hermiticity of $U$ gives
$$
\begin{aligned}
\tfrac14D(\rho\Vert U\rho U)&=\tfrac18\sum_{i,j}(\lambda_i-\lambda_j)(\log\lambda_i-\log\lambda_j)|U_{ij}|^2,\\
u&=\tfrac18\sum_{i,j}(\sqrt{\lambda_i}-\sqrt{\lambda_j})^2|U_{ij}|^2 .
\end{aligned}
$$
For unequal positive eigenvalues the ratio of the scalar factors is $c(k)$ for their larger-to-smaller ratio $k$. It increases since $c(e^{4x})=4x\coth x$. To attain the constant in the limit, rotate a diagonal qubit density with eigenvalues $a,b$ and $a/b=\kappa$ by angle $\epsilon$. Pinching back to the original basis gives leading terms $\epsilon^2(a-b)\log(a/b)$ and $\epsilon^2(\sqrt a-\sqrt b)^2$ for $K$ and $u$. Placing half of the resulting states with angles $\epsilon$ and $-\epsilon$ on the two warm blocks cancels the marginal off-diagonals and preserves the ratio.

**Corollary 47.2 (Faithful intermediate CAR sector).** At $(r,R)=(2,16)$ and cubic exponent, assume $1/10\le q\le11/100$, $1/600\le s\le1/500$, $\kappa\le4096$ and $E_2\le1/3$. The full physical deficit of §46 satisfies
$$
\Delta>\frac{4106571979}{3687300000000}-\frac{9617}{15288}E_2+G_{16}
       +\frac{85}{156}(J_\sigma+R_\sigma).
$$
For $E_2\le1/750$ the lower bound after the displayed remainders exceeds $1/4000$. For $E_2\le1/600$ it exceeds $1/16000$.

Keep the exact deficit decomposition in §46. Use the better of $K\le H_s(u)$ and Theorem 47.1. The bound $u\le E_2/2$ applies on the stated energy range. With $\theta=71/156$ and $\alpha=255/(1456\log2)$, one has $\alpha c(4096)=425/196$ and $\alpha c(4096)/2-\theta=9617/15288$. Subtracting this loss from the inherited cold floor proves the bound, and rational substitution proves the two endpoint floors. The accompanying rational-interval replay includes a faithful complex fixture with $E_2\in(161,162)/100000$ and the full older measured bound below zero. It uses the physical cold jump $Z\otimes e$ in its original occupation order. [Exact replay](../../wu-intermediate-spectral-entropy-20261203/replay.py)

**Proposition 47.3 (Fixed-marginal logarithmic behavior beyond the old energy cutoff).** At the same physical $(r,R)=(2,16)$, there is a faithful two-mode family with fixed cold marginal, $q,s$ strictly inside the rectangle above, and $1/650<E_2<1/600$, for which $K/(u\log(1/u))\to1$ as $u\downarrow0$.

In the cold eigenbasis set $s=1/513$, $A=(1-s)9261/73261$, $B=(1-s)64000/73261$. In warm-first order take the diagonal $(\epsilon,A,s-\epsilon,B)$ and corner entry $\rho_{03}=i\sqrt{\epsilon B}$ with its conjugate at $(3,0)$. The corner block is rank one and the cold marginal is $\operatorname{diag}(s,1-s)$. Mix with weight $\epsilon^2$ of $d_2\otimes\operatorname{diag}(s,1-s)$ to make the state faithful with the same marginal. Before the mix,
$$
u=\frac{\epsilon B}{B+\epsilon},
\qquad K=(B+\epsilon)\log(B+\epsilon)-B\log B-\epsilon\log\epsilon.
$$
The mix changes the entropy terms by $O(\epsilon^2|\log\epsilon|)$. For the corner block $Q$, $|(\sqrt Q)_{01}|^2=|Q_{01}|^2/(\operatorname{Tr}Q+2\sqrt{\det Q})$, so the mixed $u$ remains asymptotic to $\epsilon$. Conjugate the state by the cold unitary with rows $(35,-12)/37,(12,35)/37$. Its physical empty occupation is now $(35^2s+12^2(1-s))/37^2$ in the required interval. The warm jump commutes with that unitary. At $\epsilon=0$ the rare cold conditional contributes $s/4$ to the warm energy, and the other conditional, with warm root odds $21/40$, contributes $(1-s)82/73261$. Their sum is $80399/50110524$ in the stated interval. Continuity gives the same strict bounds for small positive $\epsilon$.

The proof reuses the binary-pinch derivative bound and the signed marginal decomposition. The new condition-number estimate and the logarithmic family concern the actual cold-eigenbasis entropy, with the physical cold jump held fixed in the energy comparison. The latter family rules out a uniform bound $K\le C u$ from faithfulness and a fixed cold marginal alone in this sector. Wu's unrestricted signed two-mode inequality and Conjecture 3.14 remain open. [Wu, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）

## 48. The full warm-energy range on an intermediate rectangle

**定理 48.1 (Uniform signed deficit throughout the intermediate rectangle).** At cubic $(r,R)=(2,16)$ use the warm-first signed two-mode CAR convention of §§45–46, with the literal cold jump $Z\otimes e$. For every complex trace-one PSD density $\rho$ whose cold marginal has physical empty occupation $q\in[1/10,1/5]$ and least eigenvalue $s\in[1/600,1/500]$, the complete deficit satisfies $\Delta>1/15000$.

*Proof.* Keep the exact decomposition of Theorem 46.1,
$$
\Delta=\delta_{16}(\sigma)+G_{16}+\theta E_2(\rho)
       +(1-\theta)(J_\sigma+R_\sigma)-\alpha K,\qquad
\theta=\frac{71}{156},\quad \alpha=\frac{255}{1456\log2}.
$$
The three remainder terms are nonnegative. We first bound the actual cold deficit. Write $x=s^{1/3}$, $y=(1-s)^{1/3}$ and $\xi=(q-s)/(1-2s)$. Use two closed cells $[s_-,s_+]$ and the following rational upper bounds $X$ on $x$.

| $s_-$ | $s_+$ | $X$ |
| --- | --- | --- |
| $1/600$ | $11/6000$ | $153/1250$ |
| $11/6000$ | $1/500$ | $63/500$ |

The weight $\xi$ is the physical empty-basis diagonal entry of the spectral projection of $\sigma$ for $1-s$. Indeed $\sigma=s I+(1-2s)\Pi_{1-s}$, so that entry is determined by $q$. The mixed traces for the one-mode jump $e$ are $(\sigma^{2/3})_{00}(\sigma^{1/3})_{11}$ and $(\sigma^{1/3})_{00}(\sigma^{2/3})_{11}$. Evaluating these entries by the two spectral projections gives the factors in §46. On either cell $0\le\xi=q-s(1-2q)/(1-2s)\le q-3s_-/5$ and $y\le1$. Bounding each factor gives
$$
M_1\le F_1(\xi)=(X^2+(1-X^2)\xi)(1-(1-X)\xi),\qquad
M_2\le F_2(\xi)=(X+(1-X)\xi)(1-(1-X^2)\xi).
$$
Both $F_i$ increase on $[0,1/5]$ because their derivatives are decreasing and positive at $1/5$ in each cell. Use $\xi\le q-3s_-/5$ in both. For the exact cold field expression,
$$
\delta_{16}(\sigma)=\gamma[c-\lambda q+256(q-M_1)+16(q-M_2)]+\alpha h(s),
$$
use $\gamma=9/(4\cdot4097)$, $c>887/1000$, $\lambda<4$, and $\alpha>1/4$, as in §46. The resulting bracket lower bound increases with $q$, since its derivative is at least $-4+256(1-F_1'(0))+16(1-F_2'(0))>0$ in both cells. Also $h(s)\ge s_-(31/5+1-s_-)$, using monotonicity on this interval, $-\log(1-s_-)\ge s_-$, and $\log500>31/5$. The latter follows from the exponential series through degree 28 with its geometric upper tail. At $q=1/10$ the respective cold lower bounds are
$$
\frac{75719356956391333}{36008789062500000000},\qquad
\frac{262652735562353999}{115228125000000000000}.
$$
Both exceed $21/10000$ by exact rational comparison.

Now put $E=E_2(\rho)$. For $E\le1/3$, Theorem 46.1 gives $E\ge2u$ and $K\le H_s(u)=s h(u/s)+(1-s)h(u/(1-s))$ for $0\le u\le s$. For binary entropy, $h(p)-kp\le\log(1+e^{-k})$ for any real $k$, by maximizing the concave function on $[0,1]$. Set $k_1=-4\log2$ and $k_2=2\theta/\alpha+4\log2$. Since $2\theta/\alpha=(3976/765)\log2>5\log2$, one obtains
$$
\alpha K-\theta E
\le\alpha H_s(u)-2\theta u
\le\alpha[s\log17+(1-s)\log(1+1/512)]
<\frac{51}{200}\left(\frac3{500}+\frac1{512}\right)
=\frac{25959}{12800000}.
$$
Here $\log17<3$ follows from the positive exponential sum through degree seven and $\log(1+1/512)<1/512$ from concavity. Thus the complete deficit is greater than $21/10000-25959/12800000=921/12800000>1/15000$.

For $E>1/3$, the pinching bound of §45.1 gives $K\le h(s)\le(1+\log500)/500<8/500$. The warm gain $\theta E>\theta/3$ then gives the same margin. For a singular $\rho$, use $\rho_\epsilon=(1-\epsilon)\rho+\epsilon(I_{\rm warm}/2)\otimes\sigma$ with $\epsilon>0$. The state is faithful since $s>0$ and its cold marginal is exactly $\sigma$. The signed energies are continuous on PSD matrices by continuity of the positive powers $1/3$ and $2/3$. The entropy is continuous with $0\log0=0$, and the Gibbs reference is faithful and fixed. Thus $\Delta(\rho_\epsilon)\to\Delta(\rho)$. The lower bound $921/12800000$ in both regimes is strictly greater than $1/15000$, so the strict conclusion follows also at the limit. The [rational replay](../../wu-all-energy-rectangle-20261203/replay.py) checks the two cold enclosures and both energy regimes.

## 追加锚（本行以下为增补区）

## 49. All cold spectra on the intermediate occupation interval

**定理 49.1 (Full cold-spectrum slice at $(2,16)$).** At cubic $(r,R)=(2,16)$, every complex trace-one PSD state on the signed two-mode CAR system of §45 with physical cold empty occupation $q\in[1/10,1/5]$ satisfies $\Delta>1/8000$. The cold marginal spectrum and warm energy may vary throughout their physical ranges.

*Proof.* If $s=\lambda_{\min}(\sigma)\ge23/1000$, Theorem 45.2 gives the lower bound $\gamma_{16}16^2/1000>1/8000$, after dropping its nonnegative gain. It remains to treat $0<s\le23/1000$. Use the exact energy and entropy decomposition of Theorem 46.1 with $G_{16},J_\sigma,R_\sigma\ge0$ for all complex densities, and use the parameters $\theta,\alpha,\gamma,c,\lambda$ as in Theorem 48.1.

Partition $[0,23/1000]$ into 92 closed cells $[a,b]=[i/4000,(i+1)/4000]$. On a cell take $X$ to be the least multiple of $1/10000$ whose cube is at least $b$. As in §48, define $F_1,F_2$ from this $X$ and use the exact cold marginal coordinate $\xi=(q-s)/(1-2s)$. Since $0\le\xi\le q-3a/5\le1/5$, the mixed traces are bounded above by $F_1(q-3a/5),F_2(q-3a/5)$. The replay verifies both endpoint derivatives $F_i'(1/5)>0$, which suffice since the derivatives decrease. For the cold bracket $B(q)$ with $c$ replaced by $887/1000$ and $\lambda$ by $4$, one has $B''=-256F_1''-16F_2''\ge0$ at the shared shifted argument. Its derivative is therefore at least its left endpoint value
$$
-4+256(1-F_1'(1/10-3a/5))+16(1-F_2'(1/10-3a/5)).
$$
The replay checks that this is positive in every cell and verifies $1/4<\alpha<51/200$ from the logarithm enclosure. Thus we may evaluate the bracket at $q_*=1/10$. A strict lower bound for the cold marginal deficit in this cell is
$$
C_{a,b}=\gamma\left[\frac{887}{1000}-4q_*
 +256\bigl(q_*-F_1(q_*-3a/5)\bigr)
 +16\bigl(q_*-F_2(q_*-3a/5)\bigr)\right]+\frac14 H_a ,
$$
where $H_0=0$ and, for $a>0$, $H_a=a[\operatorname{lowerlog}(1/a)+1-a]$. This uses monotonicity of binary entropy and $-\log(1-a)\ge a$.

For $E_2\le1/3$ use $E_2\ge2u$ and $K\le H_s(u)$ from §46. In the binary entropy split of §48 take $k_1=-j\log 2$, $k_2=2\theta/\alpha+j\log 2$ for an integer $0\le j\le12$. Since $2\theta/\alpha>5\log2$, the resulting penalty is at most
$$
P_{b,j}=\frac{51}{200}\left[b\,\operatorname{upperlog}(1+2^j)+2^{-5-j}\right].
$$
For each cell the [rational replay](../../wu-all-cold-spectra-20261203/replay.py) chooses the minimum among these 13 bounds and verifies $C_{a,b}-\min_jP_{b,j}>1/6000$. The logarithm bounds there first reduce a positive rational argument to $[1,2)$ by powers of two. For the reduced argument $x$ use ten terms of the positive series $2\sum_{n\ge0}((x-1)/(x+1))^{2n+1}/(2n+1)$ and its geometric upper tail. The same series at $x=2$ encloses $\log2$. Thus each endpoint, root bound, derivative and comparison uses rational arithmetic. The least certified margin occurs at cell $i=5$ with $j=4$.

For $E_2>1/3$ use $K\le h(s)$ and $h(s)\le (23/1000)(1+\log(1000/23))<3/20$. Each cell passes the rational comparison $C_{a,b}+\theta/3-(51/200)(3/20)>1/6000$. These bounds apply to a singular joint density with faithful cold marginal by the marginal-preserving regularization of §48. If $s=0$, mix instead with $(I_{\rm warm}/2)\otimes\operatorname{diag}(q,1-q)$ in the physical cold basis. This produces faithful states with the same occupation and with smaller cold eigenvalue tending to zero. For sufficiently small mixture weights they lie in the certified interval, and continuity preserves a margin at least $1/6000>1/8000$. This covers every feasible cold eigenvalue. The normalization of §45 gives the corresponding bound for positive observables in Wu’s original formulation. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）

## 50. Cold measurement sufficiency and the sharp warm cost

Keep the two-mode CAR system and variables of §46. The eigenprojection for the smaller cold eigenvalue $s$ gives a projection $P_0$ on the joint system, acting as the identity on the warm mode. Write $P_1=I-P_0$ and $\Pi=\operatorname{supp}\rho$. The logarithmic Sobolev normalization and the cubic physical energies are those of §45. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

**定理 50.1 (Equality in the entropy bound and its warm cost).** For every complex two-mode density with $0<s<1/2$, the equality $K=H_s(u)$ in Theorem 46.1 holds exactly when $u=0$ or $\Pi P_0\Pi=s\Pi$. In the latter case $u=s(1-s)$, $K=h(s)$ and $\operatorname{rank}\rho\le2$. Over states of the latter type at fixed $s$, the infimum of the physical warm energy satisfies
$$
\inf_{\rho:\,\lambda_{\min}(\sigma)=s,\ \Pi P_0\Pi=s\Pi} E_r(\rho)
=\frac94 s+o(s),\qquad s\downarrow0,
$$
uniformly over warm odds $r$ in each compact interval $[1,r_0]$. A rank-two family attains the leading coefficient.

*Proof.* Vectorize $\sqrt{\rho}$ as in Theorem 46.1. Suppressing the basis transpose on the purifying system, its conditional states after the first cold eigenbasis measurement are $\omega_i=\sqrt{\rho}P_i\sqrt{\rho}/s_i$, where $(s_0,s_1)=(s,1-s)$. Their average is $\rho$. Their Holevo information minus the classical mutual information after the second cold measurement is $H_s(u)-K$. Each conditional relative entropy loses a nonnegative amount under this second measurement. Equality of the sum gives equality for both conditional states. The Petz channel for the measurement and reference $\rho$ sends outcome $j$ to $\omega_j$, including for singular $\rho$ by using its support. Thus, if $u>0$, exact recovery of $\omega_i$ from the row with off-diagonal probability $u/s_i$ is equivalent to $\omega_0=\omega_1=\rho$. This is equivalent to $\Pi P_0\Pi=s\Pi$. The latter gives independent measured outcomes and hence $u=s(1-s)$ and $K=h(s)$. Both coordinate projections restrict to injective maps on the support when the compression condition holds. Each sector has dimension two, so $\operatorname{rank}\rho\le2$. At $u=0$ the cold block off-diagonals of $\sqrt{\rho}$ vanish, giving $K=H_s(0)=0$. [Support-aware Petz equality in trureturing](https://github.com/the-omega-institute/trureturing/blob/48408f54fb6b01bbefa40233067ce49996163c95/D5/S3/Quantum/Recovery/CanonicalPetzEquality.lean)

Group the two cold eigenspaces as a direct sum, keeping the physical warm coordinates in each. On the compression locus one can write $\rho=VTV^\ast$ with a two-by-two density $T$, a warm unitary $W$, and
$$
V=\binom{\sqrt{s}\,W}{\sqrt{1-s}\,I}.
$$
Indeed after rescaling, the coordinate projections of the support are isometries into the two copies of the warm qubit. In rank one the isometry relating the two unit vectors extends to a warm unitary. In this basis the cold off-diagonal is zero exactly when $\operatorname{Tr}(TW)=0$. The physical warm jump acts as $e$ on both summands. With $A=ee^\ast$, $A_s=(1-s)A+sW^\ast AW$ and $e_s=(1-s)e+sW^\ast eW$, its energy is
$$
\begin{aligned}
E_r(VTV^\ast)/\gamma_r
={}&\operatorname{Tr}T[I+(r^3-1)A_s]\\
 &-r^2\operatorname{Tr}(T^{2/3}e_sT^{1/3}e_s^\ast)
  -r\operatorname{Tr}(T^{1/3}e_sT^{2/3}e_s^\ast).
\end{aligned}
$$
Here $V^\ast J_rJ_r^\ast V=A_s$ and $V^\ast J_rV=e_s$. The polynomial in $s$ has constant term $E_r(T;e)/\gamma_r$ and a uniformly bounded quadratic coefficient on each compact odds interval.

For a sequence testing the lower bound with $E_r/s$ bounded, pass to a subsequence on which $r\to r_*$ and $W\to W_*$. By continuity and the one-mode sharp inequality, the constant term tends to zero only if $T\to d_{r_*}=\operatorname{diag}(a,b)$, where $a=(1+r_*^3)^{-1}$ and $b=r_*^3a$. Consequently $\operatorname{Tr}(d_{r_*}W_*)=0$. When $r_*>1$ the diagonal entries of a two-by-two unitary have equal modulus and $a\ne b$. Both diagonal entries of $W_*$ must vanish. Its conjugates of $A,e$ are then $I-A$ and a phase times $e^\ast$. The mixed-trace cross terms at $T=d_{r_*}$ vanish. The linear coefficient divided by $\gamma_{r_*}$ is
$$
(r_*^3-1)(b-a)+2\bigl(r_*^2a^{2/3}b^{1/3}+r_*a^{1/3}b^{2/3}\bigr)
=(r_*^3-1)(b-a)+4b=1+r_*^3 .
$$
The energy coefficient is therefore $9/4$. At $r_*=1$ the limit $W_*$ is a phase times a traceless Hermitian unitary $H$. The linear field is constant in $s$ and the two mixed traces sum to $\operatorname{Tr}(e_se_s^\ast)$ at $T=I/2$. Since $\operatorname{Re}\operatorname{Tr}(e^\ast H e H)=-|H_{00}|^2$, the energy coefficient is $(9/4)(1+|H_{00}|^2)$. Dropping the nonnegative constant term and dividing the bounded quadratic remainder by $s$ proves the uniform lower asymptotic. Taking $T=d_r$ and $W=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ gives constant term zero, coefficient $9/4$ and uniformly bounded remainder $O(s^2)$. This proves attainment.

**推论 50.2 (Exact recovery cost of forgetting the measurement outcome).** On any rank-two support of the second type in Theorem 50.1, the cold eigenbasis measurement with its outcome retained is exactly reversible on the support. If the outcome and cold mode are discarded, the minimax recovery error in half trace norm is $s$. The same error holds when allowing arbitrary reference systems. The rank-two states attaining the leading warm cost in Theorem 50.1 have this exact recovery gap.

*Proof.* Use the isometry $V$ from Theorem 50.1. For any logical input $X$ the flagged measurement output has blocks $sWXW^\ast$ and $(1-s)X$. Conditional application of $W^\ast$ or $I$ followed by re-encoding recovers the input, also with a reference. The reduced warm output is $(1-s)X+sWXW^\ast$. Since $T$ is faithful and $\operatorname{Tr}(TW)=0$, the two eigenvalues of $W$ admit zero as a positive convex combination. They are antipodal. The two orthogonal equatorial logical states in that eigenbasis have output half trace distance $1-2s$. Contractivity and the triangle inequality force every recovery map to incur error at least $s$ on one of this pair. The identity on the logical qubit followed by $V$ attains $s$ since the channel is a mixture of the identity and a unitary conjugation with weights $1-s,s$. The same upper bound holds after tensoring with a reference.

## 追加锚（本行以下为增补区）

## 51. The signed cold energy on the entropy equality support

**定理 51.1 (Strict cubic deficit on the warm-diagonal equality family).** In §45's physical two-mode CAR normalization take warm odds $r=2$ and any finite cold odds $R\ge16$. Suppose $0<s<1/2$ and $\Pi P_0\Pi=s\Pi$ as in Theorem 50.1. Let the normalized warm state conditioned on the dominant cold eigenvector be diagonal in the warm Gibbs basis. Then $\Delta>\gamma_R/20$ at every physical cold occupation. If that conditional state is $d_2$, the stronger bound $\Delta>\gamma_R(887/1000-1/68)$ holds. In particular the rank-two family attaining the sharp warm cost has this stronger bound over the full cold occupation interval. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

*Proof.* Group the two cold eigenspaces as in Theorem 50.1, with $T=\operatorname{diag}(a,b)$, $a+b=1$. For the first claim, the previously certified occupation sectors handle $q\ge1/5$ by Theorems 42.2 and 40.1, and $w\ge4/25$ with $q\le1/5$ by Theorem 44.2. Their bounds exceed $\gamma_R/20$ since $R\ge16$. In the remaining range $w<4/25$, the condition $\operatorname{Tr}(TW)=0$ implies $a\ne b$ and both diagonal entries of $W$ vanish. If $a=b$, the warm marginal would be $I/2$. If $a\ne b$, the diagonal entries of a two-by-two unitary have equal modulus, so their weighted sum vanishes only when both vanish. A phase of $W$ can be absorbed into the cold eigenbasis. A diagonal warm rotation then makes $W=X$, the Pauli flip, without changing either physical energy or the Gibbs cross entropy. This gives $w=a+(1-2a)s$, so $a<4/25$. For the stronger claim put $T=d_2$ from the start. The same argument gives $W=X$ after phases and $a=1/9$, regardless of $w$.

Let $\xi$ be the weight of the larger-eigenvalue cold eigenvector at the physical empty basis state, so $q=\xi+s(1-2\xi)$. Write $e_{ij}$ for the entries of the physical cold jump $e$ in the cold eigenbasis. Then $e_{11}=-e_{00}$, $|e_{00}|^2=\xi(1-\xi)$ and $|e_{01}|+|e_{10}|=1$ by evaluating the two rotated occupation vectors. In this direct sum the actual signed cold jump compresses as
$$
V^\ast J_R V=-e_{00}Z+\sqrt{s(1-s)}(e_{10}-e_{01})ZX .
$$
The diagonal and off-diagonal summands are orthogonal in each of the two mixed traces because $T$ is diagonal. The spectral powers of $\rho=VTV^\ast$ equal $VT^\beta V^\ast$ for $\beta>0$, so either cold mixed trace is at most $\xi(1-\xi)+m\,s(1-s)$, where $m=a^{2/3}b^{1/3}+a^{1/3}b^{2/3}$. Thus
$$
q-M_i\ge(\xi-s)^2+(1-m)s(1-s),\qquad i=1,2 .
$$
The scalar $m$ is concave and symmetric in $a,1-a$, by concavity of the weighted geometric means. It increases for $0\le a\le1/2$. At $a=4/25$ the respective cube-root upper bounds $11/20$ and $19/20$ give $m<4/5$. The same conclusion holds at $a=1/9$.

The cold Gibbs cross entropy is $\log(1+R^{-3})+3q\log R$. Subtracting this with coefficient $\alpha(R)$ from the cold energy gives exactly the field in §44.1,
$$
\gamma_R[c_R-\lambda_R q+R^2(q-M_1)+R(q-M_2)] .
$$
Use $q\le\xi+s$, $\lambda_R<4$, and $(R^2+R)(1-m)(1-s)>272/10>2\lambda_R$. The lower bound is at least $\gamma_R[c_R-\lambda_R(\xi-s)+(R^2+R)(\xi-s)^2]$, which is strictly greater than $\gamma_R(887/1000-1/68)$ by completing the square.

It remains to subtract the warm Gibbs cross entropy minus the full state entropy. The latter equals $S(T)$, so this difference is $D(T\Vert d_2)+3\log2\,(b-a)s$. Put
$$
N_0=4a^{2/3}b^{1/3}+2a^{1/3}b^{2/3},\qquad
N_1=4a^{1/3}b^{2/3}+2a^{2/3}b^{1/3}.
$$
The warm polynomial in Theorem 50.1 gives
$$
E_2(\rho)-E_2(T;e)=\frac{s}{4}[7(b-a)+2N_0-s(N_0+N_1)]
\ge\frac74(b-a)s,
$$
since $3N_0\ge N_1$ and $s\le1/2$. The one-mode inequality gives $E_2(T;e)\ge\alpha(2)D(T\Vert d_2)$, while $\alpha(R)\le\alpha(16)<\alpha(2)$ and $3\log2\,\alpha(16)=765/1456<7/4$. Since $a<b$, the signed warm remainder is nonnegative. This proves the stronger margin in the two ranges handled by the direct calculation, and the first claim follows by combining the occupation sectors. All expressions use positive powers and continuous entropies on PSD matrices, including the rank-one case $a=0$.

## 追加锚（本行以下为增补区）

## 52. Recoverability near cold entropy saturation

Keep the notation of §§46 and 50, with $0<s<1/2$ and the normalized purifying conditional states $\omega_0,\omega_1$. Write $v=u/[s(1-s)]$. The following inequality controls the actual conditional states when the cold measurement nearly preserves their Holevo information.

**定理 52.1 (Quantitative conditional-state separation).** For every complex two-mode density, $0\le v\le1$ and
$$
H_s(u)-K\ge \frac{s(1-s)v^2}{4}\,\|\omega_0-\omega_1\|_1^2
\ge s(1-s)v^2(1-v)^2 .
$$
This includes singular joint states.

*Proof.* The identity $s(1-s)-u=\|\rho^{1/4}(P_0-sI)\rho^{1/4}\|_2^2$ follows by expanding the square and using $\operatorname{Tr}(\rho P_0)=s$ and $\operatorname{Tr}(\sqrt{\rho}P_0\sqrt{\rho}P_0)=s-u$. For the second cold measurement apply the universal rotated Petz inequality to both conditional states with reference $\rho=(s\omega_0+(1-s)\omega_1)$. Each conditional state is supported on the reference. The classical reference commutes with all measurement outputs. Therefore the common universal recovery acts on outcome $j$ as $\omega_j\mapsto\mathcal U(\omega_j)$, where $\mathcal U$ averages unitary conjugations by powers of $\rho$ on its support. This map is trace-norm contractive and fixes $\rho$. [Junge–Renner–Sutter–Wilde–Winter v3, Theorem 2.1 and Remark 2.2](https://arxiv.org/abs/1509.07127v3)

Put $D=\omega_0-\omega_1$. The recovered average is $\rho$. The two conditional measurement laws have difference $(1-v)(1,-1)$, so the recovered conditional states have difference $(1-v)\mathcal U(D)$. Their errors are thus $(1-s)(D-(1-v)\mathcal U(D))$ and $-s(D-(1-v)\mathcal U(D))$. The trace norm of the common factor is at least $v\|D\|_1$. The relative entropy loss of each conditional is at least one quarter of its squared trace-norm error by the universal fidelity bound and the Fuchs–van de Graaf inequality. Weighting by $s,1-s$ proves the first estimate. The output measurements have trace-norm difference $2(1-v)$ and contractivity gives the second estimate.

**定理 52.2 (Sharp warm energy per unit coherence on a collapsing cold marginal).** Let $s\to0$ through a sequence of complex two-mode cubic CAR densities with $u>0$ and warm odds in a compact interval $[1,r_0]$. Then $\liminf E_r(\rho)/u\ge9/4$, with sharpness from the family in Theorem 50.1. Every relative rate of $u$ and $s$ is allowed.

*Proof.* Take a subsequence with bounded $E_r/u$ when testing a finite lower limit, and pass to $r\to r_\ast$. Write the positive square root in cold eigenspace blocks as
$$
S=\sqrt{\rho}=\begin{pmatrix}A&C\\ C^\ast&B\end{pmatrix}.
$$
Then $\operatorname{Tr}A^2=s-u\le s$ and $\|C\|_2^2=u$. Since $E_r\to0$, the square-root bound $E_r\ge2(v_{\rm w}+z_{\rm w})$ of §45.2 makes the warm off-block and thermal difference block tend to zero. In the limit the positive square root is the product of $\sqrt{d_{r_\ast}}$ and a cold PSD matrix. The cold marginal in these coordinates tends to the dominant projection, so $B\to\sqrt{d_{r_\ast}}$.

The spectral subspace for the two eigenvalues of $S$ bounded away from zero is the graph of a matrix $L_s$ from the dominant cold sector to the rare sector. For an eigenvector $(x,y)$ in this subspace, $x=(\lambda I-A)^{-1}Cy=O(\sqrt{u})\|y\|$. An orthonormal basis of the two eigenvectors therefore has an invertible matrix of dominant components with uniformly bounded inverse, so $\|L_s\|=O(\sqrt{u})$. The equation $AL_s+C=L_s(B+C^\ast L_s)$ gives, along a further subsequence, $L_s/\sqrt{u}\to L$ and $C/\sqrt{u}\to L\sqrt{d_{r_\ast}}$. Thus $\operatorname{Tr}(d_{r_\ast}L^\ast L)=1$ by the definition of $u$. From $\operatorname{Tr}(AC+CB)=0$ for the cold marginal one gets $\operatorname{Tr}(d_{r_\ast}L)=0$.

The low eigenvalues of $S$ are at most $\|A\|=O(\sqrt{s})$ by the min-max principle with the rare cold sector as test subspace. Split $\rho$ into its high and low spectral parts. The energy's linear term splits exactly. The physical warm jump has the same matrix $e$ on both cold sectors. The high-low blocks of the jump are $O(\sqrt{u})$ since the graph differs by $O(\sqrt{u})$ from the dominant cold sector. In either cubic mixed trace each cross term has a squared jump matrix element of order $u$ and a factor from the low spectrum of order at most $s^{1/3}$. Summing gives $o(u)$. The low spectral part's own warm energy is nonnegative by homogeneity. Hence $E_r(\rho)\ge E_r(\rho_{\rm high})-o(u)$.

Write the unnormalized high part as $V_sT_s V_s^\ast$, where $T_s\to d_{r_\ast}$ and $V_s=\binom{L_s}{I}(I+L_s^\ast L_s)^{-1/2}$. For any fixed warm matrix $F$,
$$
V_s^\ast(F\oplus F)V_s=F+u[L^\ast FL-(L^\ast LF+FL^\ast L)/2]+o(u).
$$
Apply this to $e$ and $ee^\ast$. Let $a=(1+r_\ast^3)^{-1}$, $b=r_\ast^3a$, and write $L=\left(\begin{smallmatrix}x&y\\ z&w\end{smallmatrix}\right)$. At the limiting $T_s=d_{r_\ast}$ the linear field derivative excluding $\gamma_{r_\ast}$ is $(r_\ast^3-1)(b|y|^2-a|z|^2)$. In each of the two weighted mixed traces the base contribution is $b$ and its derivative is $2b\operatorname{Re}(\bar xw-\|L\|_2^2/2)$, using the $(0,1)$ entry of the first-order warm jump. Thus the energy has nonnegative base term $E_r(T_s;e)$ and first-order coefficient tending to
$$
\gamma_{r_\ast}[2b|x-w|^2+r_\ast^3|y|^2+|z|^2]
=\frac94(1+a|x|^2+b|w|^2)\ge\frac94.
$$
The equality formula uses $ax+bw=0$ and $\operatorname{Tr}(d_{r_\ast}L^\ast L)=1$. Keeping the base term at $T_s$ makes the expansion valid at arbitrary rates of its convergence to $d_{r_\ast}$. This proves the lower limit, including $r_\ast=1$. The Gibbs flip family has $u=s(1-s)$ and $E_r=(9/4)s+O(s^2)$, so it attains the limit.

**推论 52.3 (Rare-mode near saturation).** If in addition $H_s(u)-K=o(s)$ and $\liminf u/s>0$, then $\liminf E_r/s\ge9/4$. The same is true under the single hypothesis $h(s)-K=o(s)$, with the same matching family.

*Proof.* In the first case Theorem 52.1 gives $\|\omega_0-\omega_1\|_1\to0$ and hence $v\to1$, so $u/s\to1$. In the second case $H_s(u)\le h(s)$ by the measured mutual information identity. Uniformly in $0\le u\le s$, $H_s(u)=u\log(1/s)+O(s)$ by expanding binary entropy and bounding $u\log(s/u)$ by $s/e$. Comparing with $h(s)=s\log(1/s)+O(s)$ gives $u/s\to1$ again. Apply Theorem 52.2.

## 追加锚（本行以下为增补区）

## 53. Real exponents and arbitrary auxiliary dimension

**定理 53.1 (Sharp dimension-free collapsing-marginal coefficient).** Put a warm qubit first with the physical jump $J=e\otimes I$ and any finite auxiliary space. Let $p>1$ be the real exponent and $r=\exp(\beta_{\rm w}/p)\ge1$ the warm root odds. Let the largest eigenvalue of the auxiliary marginal be $1-s>1/2$. Decompose $\sqrt{\rho}$ into blocks on the rare auxiliary subspace and its one-dimensional dominant complement, with the warm qubit present on both sectors. Let $u>0$ be the squared Hilbert–Schmidt norm of the off-diagonal block. Along every sequence with $s\to0$, $p$ in a compact interval in $(1,\infty)$, and $r$ in a compact interval $[1,r_0]$, one has $\liminf [E_{p,r}(\rho)/u-p^2/(2(p-1))]\ge0$. The auxiliary dimensions may diverge. For every fixed $p,r$ this constant is attained in the limit by the Gibbs flip construction of Theorem 50.1 with the Gibbs odds $r^p$. For CAR systems the ordering placing the active mode first is obtained by the fermionic mode permutation.

*Proof.* For eigenvalues $\lambda_i$ of $\rho$, the paired real-exponent mode formula of §28.1 in the related volume gives
$$
E_{p,r}(\rho)=\gamma_{p,r}\sum_{i,j}|J_{ij}|^2
  (r\lambda_i^{1/p}-\lambda_j^{1/p})
  (r^{p-1}\lambda_i^{1-1/p}-\lambda_j^{1-1/p}),\qquad
\gamma_{p,r}=\frac{p^2}{2(p-1)(1+r^p)}.
$$
This uses powered-state mass one. The positive-power formula extends continuously to singular states. By integral Cauchy–Schwarz, for $x,y\ge0$ one has
$$
(x^{p/2}-y^{p/2})^2
 \le \frac{p^2}{4(p-1)}(x-y)(x^{p-1}-y^{p-1}).
$$
Hence $E_{p,r}\ge 2(v_{\rm w}+z_{\rm w})$, since $\|r^{p/2}\sqrt{\rho}J-J\sqrt{\rho}\|_2^2=(1+r^p)(v_{\rm w}+z_{\rm w})$ by the warm block calculation of §45.2 using the Gibbs weights $a=(1+r^p)^{-1}$ and $b=r^pa$. [Paired real-exponent formula, §28.1](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#28-conjugate-exponent-gibbs-neighborhoods-and-cubic-high-charge-obstructions) · [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

Let $d_r=\operatorname{diag}(a,b)$ at the current exponent. Write $\sqrt{\rho}=\left(\begin{smallmatrix}A&C\\ C^\ast&B\end{smallmatrix}\right)$ in the rare and dominant sectors, so $B$ acts on the warm qubit. Then $\operatorname{Tr}A^2=s-u$, $\operatorname{Tr}B^2=1-s-u$ and $\|C\|_2^2=u$. Restrict to a subsequence with $E_{p,r}/u$ bounded when testing a finite lower limit. The squared Hilbert–Schmidt distance from $\sqrt{\rho}$ to $\sqrt{d_r}\otimes T$ with $T$ the positive auxiliary block in that transform is $z_{\rm w}+2v_{\rm w}\le E_{p,r}$. Restricting to the dominant sector gives $B=t\sqrt{d_r}+O(\sqrt{E_{p,r}})$ in Hilbert–Schmidt norm for a scalar $t\ge0$. Since $\operatorname{Tr}B^2\to1$, it follows that $B-\sqrt{d_r}\to0$ independent of the auxiliary dimension.

As in Theorem 52.2, the two high eigenvectors of $\sqrt\rho$ form a graph with matrix $L_s$ from the dominant sector to the rare sector. The spectral gap follows by comparison with $0\oplus B$, since $\|A\|\le\sqrt{s}$ and $\|C\|\le\sqrt u$. The high eigenvector equation gives $\|L_s\|=O(\sqrt{u})$. Its domain has dimension two, so $\|L_s\|_2=O(\sqrt{u})$ with a uniform constant. Set $G=L_s/\sqrt{u}$ and write $G_j$ for its two-by-two warm blocks in any rare auxiliary orthonormal basis. The graph equation $AL_s+C=L_s(B+C^\ast L_s)$ gives $\|C/\sqrt{u}-G\sqrt{d_r}\|_2=o(1)$, so $\operatorname{Tr}(d_rG^\ast G)\to1$. The column of warm traces of $AC+CB$ vanishes because the auxiliary marginal preserves the dominant eigenspace. The map taking the warm trace of each two-by-two block has norm $\sqrt2$ from the Hilbert–Schmidt norm to the Euclidean norm of that column. Divide by $\sqrt u$ and use the graph estimate and $B-\sqrt{d_r}\to0$. This gives $\sum_j|\operatorname{Tr}(d_rG_j)|^2\to0$, again with no dependence on the rare dimension.

The eigenvalues of $\sqrt\rho$ on the low subspace are at most $\|A\|\le\sqrt{s}$ by min-max, so the corresponding eigenvalues of $\rho$ are at most $s$. The mixed jump blocks between the spectral subspaces have operator norm $O(\sqrt u)$ and rank at most two. Their squared Hilbert–Schmidt norms are therefore $O(u)$ even as the rare dimension grows. The high-low sums in the weighted mixed traces are $O(us^\kappa)$ with $\kappa>0$ the minimum of $1/p$ and $1-1/p$ over the chosen compact interval, and the low part's separate warm energy is nonnegative. We can work with the unnormalized high part.

In graph coordinates the high part is $V_sT_s V_s^\ast$ with $T_s-d_r\to0$ and $V_s=\binom{L_s}{I}(I+L_s^\ast L_s)^{-1/2}$. The first-order coefficient of the compression of any fixed warm matrix $F$ is $\sum_j G_j^\ast F G_j-(G^\ast GF+FG^\ast G)/2$ on scale $u$, with an $O(u^2)$ remainder since $\|G\|_2$ is bounded. The base warm energy is $E_{p,r}(T_s;e)\ge0$. The two mixed-trace weights at $d_r$ are both $b$, since $r^{p-1}a^{1-1/p}b^{1/p}=r a^{1/p}b^{1-1/p}=b$. The linear field weight is $r^p-1$. The coefficient calculation of Theorem 52.2 therefore applies with $r^p$ in place of $r^3$, summed over the blocks $G_j$. All powers vary continuously and uniformly on the positive two-by-two blocks near $d_r$. With $d_r=\operatorname{diag}(a,b)$ and $G_j=\left(\begin{smallmatrix}x_j&y_j\\ z_j&w_j\end{smallmatrix}\right)$, the coefficient is
$$
\begin{aligned}
&\gamma_{p,r}\sum_j[2b|x_j-w_j|^2+r^p|y_j|^2+|z_j|^2]\\
&\qquad=\frac{p^2}{2(p-1)}\left[\operatorname{Tr}(d_rG^\ast G)
        +\sum_j(a|x_j|^2+b|w_j|^2)-2\sum_j|a x_j+b w_j|^2\right].
\end{aligned}
$$
The identity follows from $a|x|^2+b|w|^2=ab|x-w|^2+|ax+bw|^2$. The trace normalization and vanishing trace-column norm prove the stated lower limit. In the rank-two Gibbs flip family, $T_s=d_r$ and $L_s=\sqrt{s/(1-s)}X$, where $X$ is the Pauli flip. The base energy is zero and $u=s(1-s)$. The coefficient therefore tends to $p^2/(2(p-1))$. The same family embeds into any larger auxiliary space, preserving the warm energy and $u$.

## 追加锚（本行以下为增补区）

## 54. Joint endpoint limits of the warm coherence coefficient

**定理 54.1 (Sharp exponent-endpoint crossover).** Use the arbitrary auxiliary setting and real-exponent energy of Theorem 53.1. Put $R=e^{\beta_{\rm w}}$, $r=R^{1/p}$, $\Gamma_p=p^2/[2(p-1)]$ and $\kappa=\min(1/p,1-1/p)$. Suppose $p\to1$ or $p\to\infty$, with $\beta_{\rm w}$ in a fixed compact nonnegative interval, $u>0$, $s\to0$, and $\kappa\log(1/s)\to\tau\in[0,\infty]$. Then
$$
\liminf\frac{E_{p,r}(\rho)}{\Gamma_p u}\ge 1-e^{-\tau}.
$$
For every fixed finite warm log odds and each $\tau$ there is a two-mode physical family attaining this limit. The lower bound allows diverging auxiliary dimensions and arbitrary relative rates of $u$ and $s$.

*Proof.* Conjugating the exponent as in §28.1 leaves $\rho,\beta_{\rm w},\Gamma_p,\kappa$ fixed and exchanges the two weighted mixed traces. It suffices to take $p\to1$, where $\kappa=(p-1)/p$. For $\tau=0$ the lower estimate is positivity. If $\tau>0$, then $\kappa\log(1/s)$ is eventually bounded below and $\Gamma_p=O(\log(1/s))$. Take a subsequence testing a finite lower limit with $E_{p,r}/(\Gamma_p u)$ bounded. Since $u\le s$, the energy tends to zero. The coercive bound $E_{p,r}\ge2(v_{\rm w}+z_{\rm w})$ of Theorem 53.1 remains uniform in $p$. Therefore the same rank-two high graph, with matrix $L_s=\sqrt u\,G$, gives $T_s-d_r\to0$, $\|G\|_2=O(1)$, $\operatorname{Tr}(d_rG^\ast G)\to1$, and $\sum_j|\operatorname{Tr}(d_rG_j)|^2\to0$.

Write $d_r=\operatorname{diag}(a,b)$, with $a=(1+R)^{-1}$ and $b=Ra$. In the energy divided by $\Gamma_p$, the high part has nonnegative base term and first-order contribution $u\,D/(1+R)+o(u)$, where
$$
D=\sum_j[2b|x_j-w_j|^2+R|y_j|^2+|z_j|^2],\qquad
G_j=\begin{pmatrix}x_j&y_j\\z_j&w_j\end{pmatrix}.
$$
This is the coefficient from Theorem 53.1. Its calculation stays uniform as $p\to1$ since the high warm block has a common strictly positive spectral floor and its two powers have exponents in $[0,1]$. Moreover $D/(1+R)$ is bounded with lower limit at least one by the normalization and trace-column identity of that theorem.

The linear field splits exactly as the sum of the high and low fields. Thus splitting the state spectrally subtracts only the high-low mixed terms from the sum of the separate energies. The low eigenvalues of the powered state $\rho$ are at most $s$, because the corresponding eigenvalues of $\sqrt\rho$ are at most $\sqrt{s}$ by min-max. Use the high and low graph isometries
$$
V=\binom{L_s}{I}(I+L_s^\ast L_s)^{-1/2},\qquad
W=\binom{I}{-L_s^\ast}(I+L_sL_s^\ast)^{-1/2}.
$$
Direct multiplication gives $W^\ast JV$ as $\sqrt u$ times the column of $[e,G_j]$, with an $O(u^{3/2})$ Hilbert–Schmidt error, and $V^\ast JW$ as $\sqrt u$ times the row of $[G_j^\ast,e]$, with the same error. All constants are dimension-independent because the graph has domain dimension two.

The mixed terms with low exponent $1/p$ are $o(u)$ in the normalized energy, since the low factor is at most $s^{1/p}$ and the total squared mixed jump weights are $O(u)$. For the terms with low exponent $\kappa$, bound the low power by $s^\kappa I$, replace the high factor $T_s^{1/p}$ by $d_r+o(1)$, and use $r^{p-1}\to1$, $r-R\to0$. The remaining contribution to be subtracted is at most
$$
\frac{u s^\kappa}{1+R}\sum_j
 \left(\operatorname{Tr}d_r[e,G_j]^\ast[e,G_j]
 +R\operatorname{Tr}d_r[G_j^\ast,e][G_j^\ast,e]^\ast\right)+o(u).
$$
The two weighted squares in the sum are $|z_j|^2+b|x_j-w_j|^2$ and $|y_j|^2+a|x_j-w_j|^2$, so the sum is exactly $D$. Dropping the low state's nonnegative energy now gives
$$
\frac{E_{p,r}}{\Gamma_p u}\ge (1-s^\kappa)\frac{D}{1+R}+o(1).
$$
Since $s^\kappa\to e^{-\tau}$, this proves the lower bound also at $\tau=\infty$.

For attainment, take $t\downarrow0$, $h=t^2$, and conjugate $t d_r\oplus(1-t)d_r$ by the real orthogonal matrix with blocks $\bigl(\begin{smallmatrix}\sqrt{1-h}\,I&\sqrt h\,X\\-\sqrt h\,X&\sqrt{1-h}\,I\end{smallmatrix}\bigr)$, where $X$ is the Pauli flip. The cold marginal stays diagonal and its small eigenvalue is $s=t(1-h)+(1-t)h\sim t$. The square-root calculation gives $u=h(1-h)(1-4\sqrt{ab t(1-t)})\sim h$. In the eigenbasis of the state the physical warm jump has diagonal blocks $(1-h)e+h e^\ast$ and off-diagonal blocks $\pm\sqrt{h(1-h)}\,Z$. Put
$$
\begin{aligned}
B_p(t)&=(r^{p-1}+r)[t^\kappa(1-t)^{1-\kappa}+t^{1-\kappa}(1-t)^\kappa],\\
N_1&=r^{p-1}b^{1-1/p}a^{1/p}+r b^{1/p}a^{1-1/p}.
\end{aligned}
$$
The linear field is $2b+h(R-1)(b-a)$. The mixed sum is $2b(1-h)^2+h^2N_1+h(1-h)B_p(t)$. Hence the exact energy divided by $\gamma_{p,r}$ of Theorem 53.1 is
$$
h(1+R-B_p(t))+h^2(B_p(t)-2b-N_1).
$$
For every prescribed $\tau$ choose $t,p$ with $\kappa\log(1/t)\to\tau$. Then $B_p(t)/(1+R)\to e^{-\tau}$ and the coefficient multiplying $h^2$ is bounded. This gives the matching limit. Conjugacy gives the $p\to\infty$ family at the same log odds. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）

## 55. Sharp real-frustration phase criterion and an unequal-temperature complex neighborhood

This section continues the cubic $s=3$ study of Wu, arXiv:2610.33686v1, Conjecture 3.14 and equation (3.54), in the physical normalization of §39.1 and §40. It is based on Theory dev `b7d39f3adf7949fab33110b1557d74a6731d73c1`. The phase criterion below concerns the genuine signed four-edge family, with four independently prescribed moduli; the absolute lower bounds in Theorem 55.2 concern its equal-pair-modulus subfamily and a full matrix neighborhood. [Wu v1, Conjecture 3.14](https://arxiv.org/html/2610.33686v1#S3) · [Wu v1, (3.54)](https://arxiv.org/html/2610.33686v1#S3.E54) · [Sharp four-edge phase proof](../../wu-sharp-four-edge-phase-20261204/proof.txt).

**Physical normalization and exact profile.** Let $1\le r\le R<\infty$, with physical inverse-temperature parameters $\beta_r=3\log r$ and $\beta_R=3\log R$. Throughout,
$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_r=e\otimes I,\qquad J_R=Z\otimes e,
$$
$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad D=d_r\otimes d_R,\qquad
\gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\alpha(R)=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\qquad \alpha(1)=\frac12.
\tag{55.1}
$$
For a trace-one PSD state $\rho$, use the literal signed cubic energies
$$
E_t(\rho;J)=\gamma_t\left[
\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\right],
$$
$$
\Delta(\rho)=E_r(\rho;J_r)+E_R(\rho;J_R)
-\alpha D_{\rm rel}(\rho\Vert D).
\tag{55.2}
$$
All traces are ordinary, logarithms natural, and $0\log0=0$. No unsigned replacement of $J_R$ is made. The Gibbs transform $G=D^{1/6}$ identifies every nonzero PSD $Y$ with the physical observable $X=G^{-1}YG^{-1}\ge0$ and the state $\rho=Y^3/T$, $T=\operatorname{Tr}Y^3$. The original homogeneous physical deficit is $T\Delta(\rho)$, so this normalization preserves its sign and exact profile.

**Theorem 55.1 (Exact real-frustration criterion, four independent moduli).** Consider all physical PSD matrices
$$
Y=\begin{pmatrix}
1&z_1&w_1&0\\
\bar z_1&1&0&w_2\\
\bar w_1&0&1&z_2\\
0&\bar w_2&\bar z_2&1
\end{pmatrix}.
\tag{55.3}
$$
Fix the four moduli independently and define the real frustrated representative $Y_{\rm f}$ by
$$
z_1=|z_1|,\quad z_2=|z_2|,\quad w_1=|w_1|,\quad w_2=-|w_2|.
$$
Whenever these moduli admit a PSD matrix (55.3), $Y_{\rm f}$ is PSD. For each fixed pair $1\le r\le R$, the comparison
$$
\Delta(Y^3/T)\ge\Delta(Y_{\rm f}^3/T)
\quad\text{for every admissible choice of four moduli and phases}
\tag{55.4}
$$
holds if and only if
$$
\boxed{\ k_R\ge9\alpha(R),\qquad k_t=\frac{9t}{t^2-t+1}.\ }
\tag{55.5}
$$
There is a unique threshold $R_{\rm ph}>1$, defined exactly by equality in (55.5); the criterion is $1\le R\le R_{\rm ph}$, including the endpoint, independently of $r\in[1,R]$. Numerically $R_{\rm ph}\approx3.06978222844$; this decimal is not used in the proof.

More precisely, put
$$
a=|z_1z_2|,\quad b=|w_1w_2|,\quad P=ab,\quad
S=|z_1|^2+|z_2|^2+|w_1|^2+|w_2|^2,\quad T=4+6S,
$$
$$
\theta=\arg z_1-\arg z_2,\quad
\psi=\arg w_1-\arg w_2,\quad \xi=\cos(\theta-\psi),\quad
A=k_ra,\quad B=k_Rb,\quad L(\xi)=\sqrt{A^2+B^2-2AB\xi}.
$$
When $P>0$ and (55.5) holds,
$$
\Delta(Y^3/T)-\Delta(Y_{\rm f}^3/T)
\ge \frac{L(\xi)-A\cos\theta+B\cos\psi}{T}
+\frac{(k_R-9\alpha)P(1+\xi)}{T}.
\tag{55.6}
$$
The first numerator is nonnegative. Zero moduli are covered by continuity, with the phase-independent factors omitted.

*Proof: signed identities and spectrum.* Write $u_i=|z_i|^2$ and $v_i=|w_i|^2$. The diagonal entries of $Y^3$ are
$$
1+3(u_1+v_1),\quad 1+3(u_1+v_2),\quad
1+3(u_2+v_1),\quad 1+3(u_2+v_2).
\tag{55.7}
$$
Thus $T=4+6S$ and the Gibbs cross-entropy $\operatorname{Tr}(Y^3\log D)/T$ are independent of phases even without equal moduli. Direct multiplication gives the four signed mixed traces
$$
\begin{aligned}
\operatorname{Tr}(Y^2J_rYJ_r^*)&=2+S+u_1-u_2+4a\cos\theta,\\
\operatorname{Tr}(YJ_rY^2J_r^*)&=2+S-u_1+u_2+4a\cos\theta,\\
\operatorname{Tr}(Y^2J_RYJ_R^*)&=2+S+v_1-v_2-4b\cos\psi,\\
\operatorname{Tr}(YJ_RY^2J_R^*)&=2+S-v_1+v_2-4b\cos\psi.
\end{aligned}
\tag{55.8}
$$
The affine energy terms also depend only on (55.7). Since $4\gamma_t(t^2+t)=k_t$, the entire phase-dependent energy numerator is exactly
$$
-A\cos\theta+B\cos\psi.
\tag{55.9}
$$
In particular, the plus sign on the cold cosine is the physical CAR sign.

Reorder the basis as $(00,11\mid01,10)$. Then
$$
Y\simeq\begin{pmatrix}I&C\\C^*&I\end{pmatrix},\qquad
C=\begin{pmatrix}z_1&w_1\\\bar w_2&\bar z_2\end{pmatrix}.
$$
If $s_1,s_2$ are the singular values of $C$, the eigenvalues of $Y$ are $1\pm s_1,1\pm s_2$, and
$$
s_1^2+s_2^2=S,\qquad s_1^2s_2^2=a^2+b^2-2ab\xi,
$$
$$
\det(Y+tI)=(1+t)^4-S(1+t)^2+a^2+b^2-2ab\xi.
\tag{55.10}
$$
True PSD is precisely $s_1,s_2\le1$. It implies $S\le2$ and
$$
a+b\le S/2\le1.
\tag{55.11}
$$
For fixed moduli, moving $\xi$ down to $-1$ increases the product of the two singular squares at fixed sum, hence decreases the larger singular square. Thus the feasible loop coordinates form a closed interval containing $-1$, and $Y_{\rm f}$ is feasible. This is an actual PSD argument, not merely a nonnegative determinant test.

At fixed $\xi$, minimizing (55.9) over the common angular coordinate gives exactly $-L(\xi)$. Indeed, if $v=e^{i\delta}$ with $\cos\delta=\xi$, the objective is $\operatorname{Re}[e^{i\psi}(B-Av)]$. For $L>0$ equality is attained at
$$
e^{i\psi}=\frac{A\bar v-B}{L},\qquad
e^{i\theta}=\frac{A-Bv}{L}.
\tag{55.12}
$$
The zero-$L$ case follows directly. These are actual phases in (55.3); varying them retains (55.10). At $\xi=-1$ the minimum is $-A-B$, attained by $Y_{\rm f}$.

*Proof: entropy derivative and sufficiency.* Let $F(Y)=\operatorname{Tr}(Y^3\log Y)$ and let $g(\xi)$ be the normalized deficit after this constrained common-phase minimization. The first three characteristic coefficients of $Y$ are fixed, while the constant coefficient has derivative $-2P$. For $f(x)=x^3\log x$ the root differentiation formula gives
$$
\frac{\partial\operatorname{Tr}f(Y)}{\partial\det Y}
=-f'[\lambda_1,\lambda_2,\lambda_3,\lambda_4]
=-3\int_0^\infty\frac{t^2}{\det(Y+tI)}\,dt.
$$
Here brackets denote the third divided difference. To verify the last equality, use the integral representation of $\log x$ in $f'(x)=3x^2\log x+x^2$: polynomial terms have zero third divided difference, and $x^2/(x+t)=x-t+t^2/(x+t)$ leaves exactly the displayed resolvent integral. Repeated positive roots follow by continuous divided differences. Consequently, with
$$
I(\xi)=\int_0^\infty\frac{t^2}{\det(Y+tI)}\,dt,
$$
one has
$$
F'(\xi)=6PI(\xi),\qquad
D_{\rm rel}(Y^3/T\Vert D)=\frac{3F(Y)}T-\log T-\frac{\operatorname{Tr}(Y^3\log D)}T,
$$
$$
\frac{Tg'(\xi)}P=\frac{k_rk_R}{L(\xi)}-18\alpha I(\xi).
\tag{55.13}
$$
On the physical domain,
$$
\det(Y+tI)=\prod_{j=1}^2((1+t)^2-s_j^2)\ge t^2(t+2)^2,
\qquad I(\xi)\le\frac12.
\tag{55.14}
$$
Also $k_t$ is nonincreasing for $t\ge1$, since $k_t'=9(1-t^2)/(t^2-t+1)^2$. By (55.11),
$$
\frac{k_rk_R}{L(\xi)}\ge\frac{k_rk_R}{A+B}
=\frac1{a/k_R+b/k_r}\ge k_R.
\tag{55.15}
$$
Integrate $Tg'\ge(k_R-9\alpha)P$ from $-1$, and add the excess of the actual phases over their constrained optimum, to obtain (55.6). The derivative calculation can first be made in the positive definite interior with $L>0$. Continuity of $x^3\log x$ and the bound (55.14) extend the integrated result to singular endpoints and degeneracies. If $P=0$, the spectral entropy is phase independent and each surviving cosine is independently minimized at the real frustrated signs. This proves sufficiency for four arbitrary moduli.

*Proof: necessity.* Suppose $k_R<9\alpha(R)$, with $r$ fixed anywhere in $[1,R]$. It suffices to use the equal-pair subfamily
$$
|z_1|=|z_2|=p,\quad |w_1|=|w_2|=q,\qquad
p^2=1-2\varepsilon,\quad q^2=\varepsilon,\quad 0<\varepsilon<1/2.
$$
Here $z=p^2+q^2=1-\varepsilon$. At $\xi=-1$, the eigenvalues are $1\pm\sqrt z$, each twice, so $Y$ is strictly positive. A right neighborhood remains strictly positive: the singular squares are $z\pm\sqrt{2P(1+\xi)}$, and it is enough that $2P(1+\xi)<\varepsilon^2$. At the left endpoint,
$$
\frac{k_rk_R}{A+B}=\frac1{p^2/k_R+q^2/k_r}\longrightarrow k_R,
$$
$$
I(-1)=\int_0^\infty\frac{t^2}{(t^2+2t+\varepsilon)^2}\,dt\longrightarrow\frac12.
$$
The last assertion is monotone convergence to $(t+2)^{-2}$. Thus $g'(-1)<0$ for sufficiently small $\varepsilon$, and some feasible $\xi>-1$, realized by (55.12), strictly improves on $Y_{\rm f}$. Necessity already occurs inside this special case and therefore also holds for four independent moduli.

*Proof: unique temperature threshold.* For $u=\log R>0$, (55.5) is equivalent to
$$
\frac{2\cosh u+1}{2\cosh u-1}\ge\frac32\frac{\sinh u}{u}.
\tag{55.16}
$$
The left side decreases strictly from $3$ to $1$. The right side increases strictly from $3/2$ to infinity, as follows, for example, from the positive power series of $\sinh u/u$. Hence there is exactly one positive equality point; continuity includes $R=1$ and the threshold itself. $\square$

**Exact algebraic smaller-than-real phase fixture at $(r,R)=(2,16)$.** Set
$$
p^2=\frac{49}{50},\quad q^2=\frac1{100},\quad
z=\frac{99}{100},\quad P=\frac{49}{5000},\quad
T=\frac{397}{25},\quad \xi_0=-\frac{999}{1000}.
\tag{55.17}
$$
Take $A=6p^2$, $B=(144/241)q^2$, $v=\xi_0+i\sqrt{1-\xi_0^2}$ and $L=\sqrt{A^2+B^2-2AB\xi_0}$. Define the four actual entries by
$$
z_1=p\frac{A-Bv}{L},\quad z_2=p,\quad
w_1=q,\quad w_2=q\frac{Av-B}{L}.
\tag{55.18}
$$
Every entry is algebraic. Its phase differences satisfy (55.12), so (55.18) realizes the constrained optimum, not a relaxed phase score. Along $-1\le\xi\le\xi_0$, true positive definiteness follows from the exact slack
$$
(1-z)^2-2P(1+\xi)\ge
\frac1{10000}-\frac{49}{2500000}
=\frac{201}{2500000}>0.
\tag{55.19}
$$
Indeed this implies $z+\sqrt{2P(1+\xi)}<1$, the requisite upper singular-square bound.

For $t\ge1/10$, $t^2+2t+1/100\le2t(t+1)$; (55.10) therefore gives
$$
I(\xi)\ge I(-1)\ge\frac14\int_{1/10}^\infty\frac{dt}{(t+1)^2}=\frac5{22}.
$$
As $2AB/(A+B)^2\le1/2$ and $1+\xi\le1/1000$, one has $L/(A+B)>99/100$. Consequently
$$
\frac{k_rk_R}{L}
\le\frac{100}{99}\frac{k_R}{p^2}
=\frac{80000}{129899}<\frac58.
$$
The exponential series gives $e^3>1+3+9/2+27/6+81/24>16$, so $\log16<3$ and
$$
\alpha(16)=\frac{765}{1092\log16}>\frac{765}{3276},\qquad
18\alpha(16)I(\xi)>18\frac{765}{3276}\frac5{22}
=\frac{3825}{4004}>\frac78.
$$
Thus $Tg'(\xi)/P<-1/4$ on this entire interval. For the matrix $Y_0$ in (55.18), integration yields the rational certified margin
$$
\boxed{\ \Delta(Y_{\rm f}^3/T)-\Delta(Y_0^3/T)
>\frac{P}{4000T}=\frac{49}{317600000}>0.\ }
\tag{55.20}
$$
This is an algebraic-entry matrix with rational certified PSD slack and deficit-decrease margin; it is not asserted to have rational entries. It obstructs the universal real-phase minimizing comparison. It does **not** obstruct the sign of Wu's original deficit: both states here have cold occupation $1/2$, so the prior cold occupation bound of §39.2 (also §40.1) already proves their strict absolute positivity at $R=16$. In particular, a smaller-than-real phase value must not be reported as a counterexample to Conjecture 3.14 or (3.54). Absolute nonnegativity for arbitrary independent moduli outside known sectors requires a separate argument.

**Theorem 55.2 (Unequal warm temperatures and full matrix enlargement).** In the physical profile (55.1)–(55.2), suppose $1\le r\le R\le2$. Let $Y\ge0$ have the form (55.3) with
$$
|z_1|=|z_2|=p,\qquad |w_1|=|w_2|=q,\qquad
z=p^2+q^2,\quad P=p^2q^2,\quad T=4(1+3z),
$$
and define
$$
Y_* =\begin{pmatrix}
1&p&q&0\\p&1&0&-q\\q&0&1&p\\0&-q&p&1
\end{pmatrix},\qquad \rho_*=Y_*^3/T.
\tag{55.21}
$$
Then $z\le1$ and
$$
\Delta(Y^3/T)\ge\Delta(\rho_*)\ge0.
\tag{55.22}
$$
For $pq>0$, with $A=k_rp^2$, $B=k_Rq^2$ and the phase variables of Theorem 55.1, the stronger estimate is
$$
\Delta(Y^3/T)-\Delta(\rho_*)\ge
\frac{\sqrt{A^2+B^2-2AB\xi}-A\cos\theta+B\cos\psi}{T}
+\frac{3P(1+\xi)}{2T}.
\tag{55.23}
$$
At the fixed unequal temperatures $(r,R)=(3/2,2)$, every such PSD matrix, including singular endpoints, satisfies
$$
\boxed{\ \Delta(Y^3/T)>\frac{17}{280}.\ }
\tag{55.24}
$$
Furthermore, if $Y_b$ is any PSD matrix in this equal-pair family and $Y\ge0$ is any complex Hermitian matrix with
$$
\|Y-Y_b\|_{\rm op}\le10^{-4},
$$
then at the same exact temperatures and profile,
$$
\boxed{\ \Delta\!\left(Y^3/\operatorname{Tr}Y^3\right)>\frac1{400}.\ }
\tag{55.25}
$$
The perturbation can change every entry, including the diagonal and the two initially absent couplings; no equal-modulus, paired-spectrum or reality condition is imposed on the perturbed matrix. Positivity of $Y$ is retained as a hypothesis. In particular the result contains a nonempty open region in the full space of physical positive definite complex matrices, with four distinct eigenvalues allowed.

*Proof: equal-pair phase comparison.* Here $S=2z$, and (55.10) becomes
$$
\det(Y+tI)=((1+t)^2-z)^2-2P(1+\xi).
\tag{55.26}
$$
All diagonal entries of $Y^3$ equal $1+3z$. Put $h_t=\gamma_t(t^2+t)=k_t/4$. The exact energy identity is
$$
E_r(Y^3/T)+E_R(Y^3/T)
=\frac94-\frac{2(h_r+h_R)(1+z)}T
+\frac{-A\cos\theta+B\cos\psi}{T}.
\tag{55.27}
$$
Since $k_r,k_R\ge6$ on $[1,2]$, (55.13)–(55.15) give
$$
Tg'(\xi)\ge(6-9\alpha)P\ge\frac32P,
$$
using the exact profile bound $\alpha(R)\le1/2$. For example, writing $u=\log R$, this bound is $3\sinh u\le u(2\cosh u+1)$: the difference vanishes at zero and has derivative $1-\cosh u+2u\sinh u\ge0$. Integration and the common-phase excess give (55.23). Continuity covers zero amplitudes and singular states.

*Proof: absolute real-anchor bound.* Put $c=\sqrt z$ and
$$
\tau_c=\frac{(I+cX)^3}{2(1+3c^2)},\qquad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
The eigenvalues of $Y_*$ are $1\pm c$, each twice. The diagonal of $\rho_*$ is uniform, and its entropy equals that of $(I/2)\otimes\tau_c$. Hence its relative entropy splits into the two corresponding one-mode relative entropies. Substitution into (55.27) yields the exact identity
$$
\begin{aligned}
\Delta(\rho_*)={}&
\underbrace{E_r(I/2;e)-\alpha D_{\rm rel}(I/2\Vert d_r)}_{\delta_r}
+\underbrace{E_R(\tau_c;e)-\alpha D_{\rm rel}(\tau_c\Vert d_R)}_{\delta_R^\alpha(\tau_c)}\\
&+\frac{(h_r-h_R)q^2}{1+3z}.
\end{aligned}
\tag{55.28}
$$
The one-mode terms are nonnegative by Wu's one-mode theorem at its sharp profile and the inherited monotonicity $\alpha(R)\le\alpha(r)$. Also $h_t=k_t/4$ decreases for $t\ge1$. This proves (55.22). At $r=3/2$,
$$
E_{3/2}(I/2;e)=\frac9{56},\qquad
D_{\rm rel}(I/2\Vert d_{3/2})=\log\frac{35}{12\sqrt6}<\frac15.
$$
Indeed $35/(12\sqrt6)<6/5$ by squaring, and $\log(6/5)<1/5$. Since $\alpha(2)\le1/2$, (55.28) gives $\Delta(\rho_*)\ge\delta_{3/2}>9/56-1/10=17/280$, proving (55.24).

*Proof: unrestricted complex operator-norm neighborhood.* Work homogeneously, at precisely $(r,R)=(3/2,2)$, with
$$
\Phi(Y)=\operatorname{Tr}(Y^3)\Delta\!\left(Y^3/\operatorname{Tr}Y^3\right),\qquad
\varepsilon=\|Y-Y_b\|_{\rm op}\le10^{-4}.
$$
The base PSD matrix has $\|Y_b\|\le2$ and $T_b=\operatorname{Tr}Y_b^3\ge4$. Thus $\|Y\|\le2+\varepsilon<3$ and
$$
\|Y^2-Y_b^2\|\le5\varepsilon,\qquad
\|Y^3-Y_b^3\|\le27\varepsilon,\qquad |T-T_b|\le108\varepsilon.
\tag{55.29}
$$
For the affine energy, each field coefficient has norm $\gamma_t t^3<9/4$. The dimension-four trace estimate therefore bounds the sum of the two affine changes by $486\varepsilon$. For either mixed cubic trace, telescoping gives a change at most
$$
4\left(\|Y^2-Y_b^2\|\,\|Y\|+\|Y_b\|^2\|Y-Y_b\|\right)\le76\varepsilon,
$$
with the analogous bound for the other ordering. The sum of their four weights is $h_{3/2}+h_2=24/7<4$, so their total change is below $304\varepsilon$.

The homogeneous relative entropy is exactly
$$
H(Y)=3\operatorname{Tr}(Y^3\log Y)-T\log T-\operatorname{Tr}(Y^3\log D).
$$
On $[0,3]$, $|(x^3\log x)'|\le41$, including the continuous derivative at zero. Eigenvalue perturbation bounds its first term's change by $3\cdot4\cdot41\varepsilon=492\varepsilon$. From (55.29), $1<T,T_b\le108$, and $(T\log T)'<6$ on this range, giving $648\varepsilon$ for the second term. At the exact profile $D=d_{3/2}\otimes d_2$, its smallest eigenvalue is $8/315$, hence $\|\log D\|=\log(315/8)<4$. The last term changes by at most $4\cdot27\cdot4\varepsilon=432\varepsilon$. Altogether
$$
|H(Y)-H(Y_b)|\le1572\varepsilon,\qquad
|\Phi(Y)-\Phi(Y_b)|<1600\varepsilon,
\tag{55.30}
$$
since $\alpha\le1/2$ and $486+304+1572/2<1600$. This argument requires neither a positive spectral floor nor a paired spectrum.

By (55.24),
$$
\Phi(Y)>\frac{17}{70}-\frac4{25}=\frac{29}{350}.
$$
Finally $0<T\le4(2+10^{-4})^3<33$, so
$$
\Delta(Y^3/T)>\frac{29}{11550}>\frac1{400}.
$$
This proves (55.25), retaining true physical PSD, the signed CAR generator and the exact cubic Gibbs profile throughout. $\square$

The sharp temperature threshold classifies a universal phase-minimizing comparison, rather than the full two-mode inequality. The unequal-temperature neighborhood gives absolute positivity on the stated physical region. Neither statement resolves Wu's unrestricted signed two-mode inequality or Conjecture 3.14 outside the certified regions.

## 追加锚（本行以下为增补区）

## 56. Uniform absolute positivity for four independent moduli at unequal warm temperatures

This section continues §55 at Theory pin `fbe8e3180398abad66dc8991b2a445a6445327d5`. The four edge moduli are independent throughout. The absolute positivity result extends (55.24), while the exact obstruction below shows that comparison with the paired RMS representative cannot justify that extension. See also the [independent four-modulus gap proof](../../wu-independent-four-modulus-gap-20261204/proof.txt).

Retain precisely the physical normalization (55.1)–(55.2), at
$$
(r,R)=(3/2,2),\qquad e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),
\qquad J_r=e\otimes I,\qquad J_R=Z\otimes e,
$$
$$
\gamma_t=\frac9{4(1+t^3)},\qquad
D=d_{3/2}\otimes d_2=\frac1{315}\operatorname{diag}(8,64,27,216),
\qquad \alpha=\frac9{28\log2}.
\tag{56.1}
$$
Explicitly, with ordinary traces and natural logarithms,
$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\left[
\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\right],\\
D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}(\rho\log\rho)-\operatorname{Tr}(\rho\log D),\\
\Delta(\rho)&=E_{3/2}(\rho;J_r)+E_2(\rho;J_R)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
\tag{56.2}
$$
The convention at zero is $0\log0=0$. In particular, the cold jump is the signed CAR jump $Z\otimes e$.

**Theorem 56.1 (Uniform absolute positivity, four independent moduli).** For every complex Hermitian PSD matrix
$$
Y=\begin{pmatrix}
1&z_1&w_1&0\\
\bar z_1&1&0&w_2\\
\bar w_1&0&1&z_2\\
0&\bar w_2&\bar z_2&1
\end{pmatrix}\ge0,
\qquad T=\operatorname{Tr}Y^3,
\tag{56.3}
$$
with no equality imposed between any of the four moduli, one has
$$
\boxed{\quad
\Delta(Y^3/T)\ge B>\frac18>\frac{17}{280},\qquad
B=\frac9{28\log2}
\left[1+\log\!\left(\frac{256\sqrt3\log2}{315}\right)\right]-\frac9{28}.
\quad}
\tag{56.4}
$$
Numerically $B=0.13088632497343877109\ldots$; the strict inequality in (56.4) is proved below by rational estimates. This is a certified uniform lower bound, with no assertion that $B$ is the optimal infimum. It includes singular PSD endpoints. Equivalently, the original homogeneous physical deficit is at least $TB$, under the Gibbs identification $X=D^{-1/6}YD^{-1/6}\ge0$.

*Proof: phase reduction and actual PSD constraints.* Theorem 55.1 applies because $k_2=6>9\alpha$. For example, $\log2>69/100$ implies this strict inequality. Thus, writing
$$
x=|z_1|,\qquad y=|z_2|,\qquad v=|w_1|,\qquad w=|w_2|,
$$
the real frustrated representative
$$
Y_{\rm f}=\begin{pmatrix}
1&x&v&0\\
x&1&0&-w\\
v&0&1&y\\
0&-w&y&1
\end{pmatrix}
\tag{56.5}
$$
is PSD and satisfies $\Delta(Y^3/T)\ge\Delta(Y_{\rm f}^3/T)$, with the same $T$. Put
$$
S=x^2+y^2+v^2+w^2,\qquad d_u=x^2-y^2,\qquad d_v=v^2-w^2,
\qquad T=4+6S.
\tag{56.6}
$$
The complete nonconstant principal-minor constraints on (56.5) are
$$
1-x^2,\ 1-y^2,\ 1-v^2,\ 1-w^2\ge0,
$$
$$
1-x^2-v^2,\quad1-x^2-w^2,\quad
1-y^2-v^2,\quad1-y^2-w^2\ge0,
$$
$$
\det Y_{\rm f}=1-S+(xy+vw)^2\ge0.
\tag{56.7}
$$
Together with the unit diagonal and the two constant two-by-two principal minors, these are all principal minors. No determinant-only substitute for PSD is used. In parity order $(00,11\mid01,10)$,
$$
Y_{\rm f}\simeq\begin{pmatrix}I&C\\C^*&I\end{pmatrix},\qquad
C=\begin{pmatrix}x&v\\-w&y\end{pmatrix}.
\tag{56.8}
$$
Hence the actual eigenvalues are $1\pm s_1,1\pm s_2$, where the singular values of $C$ satisfy
$$
0\le s_1,s_2\le1,\qquad s_1^2+s_2^2=S\le2,\qquad4\le T\le16.
\tag{56.9}
$$
For the original complex matrix the same parity representation has $C=\left(\begin{smallmatrix}z_1&w_1\\\bar w_2&\bar z_2\end{smallmatrix}\right)$. The phase reduction preserves the sum of its singular squares and increases their product to $(xy+vw)^2$, thereby decreasing the larger singular square. This explains why it preserves actual PSD, as required by Theorem 55.1.

*Proof: exact signed deficit.* Define
$$
F=\operatorname{Tr}(Y_{\rm f}^3\log Y_{\rm f}),\qquad
\ell=\frac14\operatorname{Tr}\log D
=\log\frac{8\,3^{3/2}}{315}.
$$
Direct multiplication gives
$$
\operatorname{diag}Y_{\rm f}^3=
\bigl(1+3(x^2+v^2),\ 1+3(x^2+w^2),\
1+3(y^2+v^2),\ 1+3(y^2+w^2)\bigr),
$$
so that
$$
\operatorname{Tr}(Y_{\rm f}^3\log D)
=T\ell-9\log(3/2)d_u-9\log2\,d_v,
$$
$$
T D_{\rm rel}(Y_{\rm f}^3/T\Vert D)
=3F-T\log T-T\ell+9\log(3/2)d_u+9\log2\,d_v.
\tag{56.10}
$$
For completeness, the four mixed traces in their literal CAR order are
$$
\begin{aligned}
\operatorname{Tr}(Y_{\rm f}^2J_rY_{\rm f}J_r^*)&=2+S+d_u+4xy,\\
\operatorname{Tr}(Y_{\rm f}J_rY_{\rm f}^2J_r^*)&=2+S-d_u+4xy,\\
\operatorname{Tr}(Y_{\rm f}^2J_RY_{\rm f}J_R^*)&=2+S+d_v+4vw,\\
\operatorname{Tr}(Y_{\rm f}J_RY_{\rm f}^2J_R^*)&=2+S-d_v+4vw.
\end{aligned}
$$
Substitution, including the affine terms determined by the displayed diagonal, gives
$$
T(E_r+E_R)=\frac{15}{7}+\frac{141}{14}S
-\frac{54}{7}xy-6vw+\frac{459}{140}d_u+\frac{19}{4}d_v.
$$
Consequently the exact homogeneous deficit is
$$
\begin{aligned}
T\Delta(Y_{\rm f}^3/T)
={}&\frac{15}{7}+\frac{141}{14}S-\frac{54}{7}xy-6vw+c_r d_u+c_Rd_v\\
&-3\alpha F+\alpha T\log T+\alpha T\ell,
\end{aligned}
\tag{56.11}
$$
where
$$
c_r=\frac{459}{140}-\frac{81}{28}\frac{\log(3/2)}{\log2},
\qquad c_R=\frac{13}{7}.
\tag{56.12}
$$
In particular, the $-6vw$ term has been obtained using the signed cold jump, not an unsigned replacement.

Since $(3/2)^2>2$ and $(3/2)^3<4$,
$$
\frac12<\frac{\log(3/2)}{\log2}<\frac23,
\qquad \frac{27}{20}<c_r<\frac{513}{280}.
$$
The exact quadratic comparisons are justified by
$$
\left(\frac{30}{7}\right)^2-\left(\frac{513}{280}\right)^2-\left(\frac{27}{7}\right)^2
=\frac{10431}{78400}>0,
\qquad c_R^2+3^2=\frac{610}{49}<\frac{900}{49}.
$$
Indeed the least eigenvalues of the two coefficient matrices are respectively $-\sqrt{c_r^2+(27/7)^2}$ and $-\sqrt{c_R^2+9}$. Therefore
$$
c_r(x^2-y^2)-\frac{54}{7}xy\ge-\frac{30}{7}(x^2+y^2),
\qquad
c_R(v^2-w^2)-6vw\ge-\frac{30}{7}(v^2+w^2).
\tag{56.13}
$$

*Proof: logarithmic spectral bound, including endpoints.* Let
$$
q(s)=(1+s)^3\log(1+s)+(1-s)^3\log(1-s).
$$
For $|s|<1$, differentiation gives $q^{(4)}(s)=12/(1-s^2)$. Integrating its geometric series four times, with
$$
q(0)=q'(0)=q'''(0)=0,\qquad q''(0)=10,
$$
yields the exact expansion
$$
q(s)=5s^2+\sum_{n=2}^{\infty}
\frac{12s^{2n}}{(2n)(2n-1)(2n-2)(2n-3)}.
\tag{56.14}
$$
All coefficients are positive. Monotone convergence as $s\uparrow1$, and continuity with $0\log0=0$, show that their sum is $q(1)=8\log2$. For $0\le s\le1$, every $s^{2n}\le s^2$; thus
$$
q(s)\le8\log2\,s^2,\qquad
F=q(s_1)+q(s_2)\le8\log2\,S.
\tag{56.15}
$$
This proves the logarithmic bound on the actual PSD spectral domain, without a positive spectral floor.

Combining (56.11), (56.13), and (56.15), using $24\alpha\log2=54/7$, gives
$$
T\Delta(Y_{\rm f}^3/T)
\ge\frac{15}{7}-\frac{27}{14}S+\alpha T(\log T+\ell).
$$
Substitute $S=(T-4)/6$ and divide by $T$:
$$
\Delta(Y_{\rm f}^3/T)
\ge\frac{24}{7T}-\frac9{28}+\alpha(\log T+\ell),\qquad4\le T\le16.
\tag{56.16}
$$
The derivative of the right side is $(\alpha T-24/7)/T^2$, so its global minimum on $T>0$ occurs at
$$
T_0=\frac{24}{7\alpha}=\frac{32}{3}\log2\in(4,16).
$$
Since $T_0e^\ell=256\sqrt3\log2/315$, its value there is exactly $B$ in (56.4).

Here is a rational certification of $B>1/8$. The identity
$$
\log2=2\operatorname{arctanh}(1/3)
=2\sum_{n=0}^{\infty}\frac{(1/3)^{2n+1}}{2n+1}
$$
gives a lower bound $56/81>69/100$ from its first two terms. For the remaining tail, use $2n+1\ge5$ for $n\ge2$ to obtain
$$
\frac{69}{100}<\log2<\frac{56}{81}
+\frac25\sum_{n=2}^{\infty}3^{-(2n+1)}
=\frac{56}{81}+\frac1{540}
=\frac{1123}{1620}<\frac{347}{500}.
\tag{56.17}
$$
Also $\sqrt3>173/100$ by squaring. Hence
$$
u:=\frac{256\sqrt3\log2}{315}
>\frac{256\cdot173\cdot69}{315\cdot10000}>\frac{97}{100}.
$$
For every $u>0$, $\log u\ge1-1/u$: the difference $\log u-1+1/u$ has its minimum zero at $u=1$. Therefore
$$
1+\log u\ge2-\frac1u>\frac{94}{97}
>\frac{347}{360}>\frac{25}{18}\log2.
\tag{56.18}
$$
The middle rational inequality follows from $94\cdot360-347\cdot97=181>0$; the last uses (56.17). Multiplying (56.18) by $9/(28\log2)$ and subtracting $9/28$ proves
$$
B>\frac{25}{56}-\frac9{28}=\frac18.
$$
Finally, the phase comparison transfers (56.16) to every complex PSD matrix (56.3). All formulas extend to singular endpoints by continuity. This proves Theorem 56.1. $\square$

**Exact obstruction to comparison with paired RMS moduli.** Consider the strictly positive rational matrix (56.5) with four distinct moduli
$$
x=\frac3{10},\qquad y=\frac25,\qquad v=\frac1{10},\qquad w=\frac15.
\tag{56.19}
$$
Its edge minors, in the order $x,y,v,w$, are $91/100,21/25,99/100,24/25$. Its four nonconstant three-by-three minors, in the order of (56.7), are
$$
\frac9{10},\qquad\frac{87}{100},\qquad\frac{83}{100},\qquad\frac45,
$$
and
$$
\det Y_{\rm f}=\frac{1799}{2500}>0.
$$
Thus all literal PSD constraints hold strictly. The singular squares and normalization are exactly
$$
s_\pm^2=\frac{15\pm\sqrt{29}}{100}<1,\qquad
S=\frac3{10},\qquad T=\frac{29}{5}.
\tag{56.20}
$$
Form the paired frustrated matrix
$$
Y_0=\begin{pmatrix}
1&p&q&0\\p&1&0&-q\\q&0&1&p\\0&-q&p&1
\end{pmatrix},\qquad
p^2=\frac{x^2+y^2}{2}=\frac18,\qquad
q^2=\frac{v^2+w^2}{2}=\frac1{40}.
\tag{56.21}
$$
It has the same $S,T$ and both singular squares equal to $p^2+q^2=3/20<1$, so it too is strictly positive.

Write $F(Y)=\operatorname{Tr}(Y^3\log Y)$. Expansion (56.14) shows that $u\mapsto q(\sqrt u)$ is strictly convex on $[0,1]$: its $u^2$ coefficient is $1/2>0$, and all higher coefficients are positive. Since the two values in (56.20) are distinct with mean $3/20$, strict convexity gives the exact positive difference
$$
\begin{aligned}
F(Y_{\rm f})-F(Y_0)
={}&q\!\left(\sqrt{\frac{15+\sqrt{29}}{100}}\right)
+q\!\left(\sqrt{\frac{15-\sqrt{29}}{100}}\right)
-2q\!\left(\sqrt{\frac3{20}}\right)>0.
\end{aligned}
\tag{56.22}
$$
For the quadratic terms, $xy=3/25$, $vw=1/50$, $d_u=-7/100$, and $d_v=-3/100$, whereas the paired values are $xy=p^2=1/8$, $vw=q^2=1/40$, $d_u=d_v=0$. Subtraction in (56.11) therefore gives exactly
$$
\begin{aligned}
T\bigl[\Delta(Y_{\rm f}^3/T)-\Delta(Y_0^3/T)\bigr]
&=\frac{27}{700}+\frac3{100}-\frac{39}{700}
-\frac7{100}c_r-3\alpha\bigl[F(Y_{\rm f})-F(Y_0)\bigr]\\
&=\frac9{700}-\frac7{100}c_r
-3\alpha\bigl[F(Y_{\rm f})-F(Y_0)\bigr]\\
&<\frac9{700}-\frac7{100}\frac{27}{20}
=-\frac{1143}{14000}.
\end{aligned}
\tag{56.23}
$$
Dividing by $T=29/5$ proves the strictly reversed comparison
$$
\boxed{\quad
\Delta(Y_0^3/T)-\Delta(Y_{\rm f}^3/T)>\frac{1143}{81200}>0.
\quad}
\tag{56.24}
$$
For orientation, direct matrix-trace values are respectively
$$
\Delta(Y_{\rm f}^3/T)=0.19141231837198344\ldots,\qquad
\Delta(Y_0^3/T)=0.20905923095464963\ldots.
$$
The proof is the exact calculation (56.19)–(56.24), not these decimals. Thus the paired RMS comparison fails within the strictly positive physical family, while uniform absolute positivity holds on the entire complex four-modulus family by Theorem 56.1. Neither optimality of $B$ nor an unrestricted two-mode conclusion outside (56.3) is claimed.

## 追加锚（本行以下为增补区）

## 57. All spectra on a lower cold-occupation interval at unequal odds $(2,16)$

This section continues §56 and studies the actual cubic physical inequality of Wu, arXiv:2610.33686v1, Conjecture 3.14 and equations (3.54)–(3.55). The normalization is that of §2 of `WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES` and §§40.2 and 45 of this volume. The inherited results used below are exactly Theorem 46.1 (signed marginal decomposition and coherence–energy/entropy bounds), §45.1 (the pinching entropy bound and the nonnegative one-qubit deficit), and Theorem 45.2 (the large cold-eigenvalue bound). The source for these inherited sections and the comparison through §56 is Theory dev `1139f7cf89`. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

### 57.1. Normalization and full-fiber statement

Use warm-first occupation order $00,01,10,11$, and put
$$
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_r=e\otimes I,\quad J_R=Z\otimes e,\quad (r,R)=(2,16),
$$
$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
D=d_2\otimes d_{16},\qquad \gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\alpha_3^*(3\log16)=\frac{255}{1456\log2}.
$$
All logarithms are natural. For a complex trace-one PSD matrix $\rho$, define
$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\big[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\big],\\
\Delta(\rho)&=E_2(\rho;J_r)+E_{16}(\rho;J_R)
-\alpha D_{\rm rel}(\rho\Vert D),\\
D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}(\rho\log\rho)-\operatorname{Tr}(\rho\log D),
\qquad \sigma=\operatorname{Tr}_{\rm warm}\rho,\quad q=\sigma_{00}.
\end{aligned}                                                    \tag{57.1}
$$
Fractional powers are the positive spectral powers, and $0\log0=0$.

**Theorem 57.1 (Closed lower occupation slice, all spectra and ranks).** Every complex trace-one PSD two-mode CAR density satisfying
$$
\frac3{40}\le q\le\frac1{10}
$$
satisfies the strict normalized actual physical signed bound
$$
                         \Delta(\rho)>\frac1{10000}.             \tag{57.2}
$$
There is no restriction on the four-level spectrum, eigenvalue multiplicities, complex eigenframe, warm energy, warm occupation, or feasible cold marginal spectrum. Ranks $1,2,3,4$ are all included. The literal cold jump is $Z\otimes e$ throughout.

For any nonzero physical observable $X\ge0$, set $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3$ and $\rho=Y^3/T$. The original homogeneous deficit in Wu v1 (3.54) is $T\Delta(\rho)$ and hence exceeds $T/10000$ whenever the induced $q$ lies in the stated closed interval. Conversely every density in the theorem arises by $X=D^{-1/6}\rho^{1/3}D^{-1/6}$. At $X=0$ the homogeneous deficit is zero.

Theorem 49.1 already covers all cold spectra for $q\in[1/10,1/5]$ with its own margin. The new full-fiber coverage here is $[3/40,1/10)$. The rectangle of Theorem 48.1 has an additional cold spectral restriction. Sections 50–54 concern entropy equality, recovery and collapsing-marginal asymptotics, and §§55–56 concern four-edge root-matrix families and neighborhoods; these restrictions are not imposed here. In particular the real-phase comparison of §55 fails at $R=16$ and is not used.

### 57.2. Exact algebraic reduction

Put $s=\lambda_{\min}(\sigma)$, $E=E_2(\rho;J_r)$, $\theta=71/156$ and $\gamma=\gamma_{16}=9/(4\cdot4097)$. Let $\mathcal P_\sigma$ denote cold eigenbasis pinching, let $K=S(\mathcal P_\sigma\rho)-S(\rho)$, and let $u$ be the squared Hilbert–Schmidt norm of one cold off-diagonal block of $\sqrt\rho$ in that basis. Theorem 46.1 gives the exact identity
$$
\Delta=\delta_{16}(\sigma)+G_{16}+\theta E
 +(1-\theta)(J_\sigma+R_\sigma)-\alpha K,                        \tag{57.3}
$$
where $\delta_{16}(\sigma)=E_{16}(\sigma;e)-\alpha D_{\rm rel}(\sigma\Vert d_{16})$, $G_{16}=E_{16}(\rho;J_R)-E_{16}(\sigma;e)$ and $J_\sigma=E-E_2(\mathcal P_\sigma\rho;J_r)$. If $s_i$ and $\tau_i$ are the eigenvalues of $\sigma$ and the corresponding normalized warm conditional states, then
$$
R_\sigma=\sum_i s_i\big[E_2(\tau_i;e)-\alpha(2)D_{\rm rel}(\tau_i\Vert d_2)\big],
\qquad \alpha(2)=\frac9{28\log2}.
$$
All three remainders in (57.3) are nonnegative by that theorem. These are the signed physical remainders, including the actual cold sign. If $E\le1/3$, the same theorem gives
$$
E\ge2u,\qquad K\le H_s(u):=s h(u/s)+(1-s)h(u/(1-s)),\qquad 0\le u\le s, \tag{57.4}
$$
where $h(p)=-p\log p-(1-p)\log(1-p)$. Thus for $0<s<1/2$,
$$
\Delta\ge\delta_{16}(\sigma)-L(s),\qquad
L(s)=\max_{0\le u\le s}\{\alpha H_s(u)-2\theta u\}.              \tag{57.5}
$$
This scalar maximum is explicit. Set $k=2\theta/\alpha$ and $c_*=e^{-k}=2^{-3976/765}$. Since
$$
H_s'(u)=\log\frac{(s-u)(1-s-u)}{u^2},
$$
strict concavity gives the unique maximizer
$$
u_* =\frac{2s(1-s)}{1+\sqrt{1+4(e^k-1)s(1-s)}}.                \tag{57.6}
$$
Equivalently, for the unique positive root $z_*$ of
$$
sz_*^2+c_*(2s-1)z_*-c_*(1-s)=0,
$$
$$
L(s)=\alpha\big[s\log(1+z_*)+(1-s)\log(1+c_*/z_*)\big].         \tag{57.7}
$$
Indeed $h(p)-ap\le\log(1+e^{-a})$. Apply this at $a_1=-\log z$, $a_2=k+\log z$ to the two terms of $H_s$, so $a_1+a_2=k$. Equality in both terms gives the displayed quadratic. Every chosen $z>0$ yields an upper bound in (57.7), even without solving the quadratic. This is an exact reduction of the entropy-versus-warm-energy loss; it is not a claim that (57.5) is the exact physical infimum.

The cold marginal deficit is exactly determined by $(s,q)$, without choosing real marginal phases. Write
$$
x=s^{1/3},\qquad y=(1-s)^{1/3},\qquad \xi=\frac{q-s}{1-2s}.
$$
The spectral projection for eigenvalue $1-s$ has physical empty-basis diagonal entry $\xi$. Consequently the literal mixed traces are
$$
\begin{aligned}
M_1&=(\sigma^{2/3})_{00}(\sigma^{1/3})_{11}
=(x^2+(y^2-x^2)\xi)(y-(y-x)\xi),\\
M_2&=(\sigma^{1/3})_{00}(\sigma^{2/3})_{11}
=(x+(y-x)\xi)(y^2-(y^2-x^2)\xi).
\end{aligned}
$$
With $c=1-(\alpha/\gamma)\log(4097/4096)$ and $\lambda=1056/273$, direct substitution in (57.1) gives
$$
\begin{aligned}
\delta_{16}(\sigma)
&=\gamma[1+4095q-256M_1-16M_2]
-\alpha[\log(4097/4096)+12q\log2-h(s)]\\
&=\gamma[c-\lambda q+256(q-M_1)+16(q-M_2)]+\alpha h(s).          \tag{57.8}
\end{aligned}
$$
The field identity is $4095-12\alpha\log2/\gamma=272-\lambda$. This also fixes the directed order of the two mixed traces.

### 57.3. Rational interval certificate on the entire small-$s$ range

Partition $[0,23/1000]$ into 4600 **closed** cells
$$
[a,b]=[i/200000,(i+1)/200000],\qquad 0\le i<4600.
$$
In a cell let $X$ be the least multiple of $10^{-7}$ with $X^3\ge b$, and define
$$
F_1(v)=(X^2+(1-X^2)v)(1-(1-X)v),\quad
F_2(v)=(X+(1-X)v)(1-(1-X^2)v).
$$
Since $q\le1/10$,
$$
0\le\xi=q-\frac{s(1-2q)}{1-2s}\le q-\frac45a.
$$
Each factor defining $M_i$ is increasing in $x,y$ on $0\le\xi\le1$, so $x\le X$, $y\le1$ give $M_i\le F_i(\xi)$. Each $F_i'$ decreases linearly. Exact checks of $F_i'(1/10)>0$ in every cell therefore prove
$$
M_i\le F_i(q-4a/5).                                           \tag{57.9}
$$
Let $\ell(v),U(v)$ be the rational logarithm enclosures specified below. Set
$$
\alpha_-=\frac{255/1456}{U(2)},\quad
\alpha_+=\frac{255/1456}{\ell(2)},\quad
c_-=1-\frac{\alpha_+}{\gamma}U(4097/4096),
$$
$$
H_a=\begin{cases}0&a=0,\\a[\ell(1/a)+1-a]&a>0.\end{cases}
$$
Monotonicity of $h$ on $[0,1/2]$ and $-\log(1-a)\ge a$ give $h(s)\ge H_a$. The rational bracket
$$
B(q)=c_--\lambda q+256[q-F_1(q-4a/5)]+16[q-F_2(q-4a/5)]
$$
is convex. Its derivative at $q_0=3/40$ is
$$
-\lambda+256[1-F_1'(q_0-4a/5)]+16[1-F_2'(q_0-4a/5)]>0,        \tag{57.10}
$$
as checked exactly in every cell. Thus throughout the whole physical $q$ interval,
$$
\delta_{16}(\sigma)\ge C_{a,b}:=\gamma B(q_0)+\alpha_-H_a.       \tag{57.11}
$$

For the loss, the integer inequality $7^{765}>2^{2144}$ proves $c_*<c_0:=7/256$. The variational inequality used in (57.7) implies, for every $z>0$,
$$
L(s)\le\alpha[s\log(1+z)+(1-s)\log(1+c_0/z)].                 \tag{57.12}
$$
Choose $z=j/16$, with $j$ the least positive integer for which
$$
b(j/16)^2+c_0(2b-1)(j/16)-(1-b)c_0\ge0.
$$
The quadratic has one positive root. Integer bisection selects its upper grid point. Put $U_1=U(1+z)$, $U_2=U(1+c_0/z)$. The replay checks $U_1\ge U_2$, so the rational affine upper bound in $s$ is increasing and
$$
L(s)\le P_{a,b}:=\alpha_+[bU_1+(1-b)U_2].                     \tag{57.13}
$$
All logarithm upper bounds here are positive. Thus replacing $\alpha$ by $\alpha_+$ preserves the direction. There is no numerical optimization assumption in the choice of $z$.

The exact finite replay below proves
$$
C_{a,b}-P_{a,b}>\frac1{9800}>\frac1{10000}
\quad\hbox{in all 4600 cells}.                                \tag{57.14}
$$
Its minimum occurs at $i=253$, $z=359/16$ and is approximately $0.00010284467462470463$. The minimum bracket derivative is approximately $36.91801425265842$. These decimals are orientation only; the certificate uses rational comparisons. Closed shared endpoints leave no gaps.

For completeness the logarithm enclosure is elementary. After reducing a positive rational $v$ by a power of two to $w\in[1,2)$, put $t=(w-1)/(w+1)$ and use
$$
\ell_0(w)=2\sum_{j=0}^{15}\frac{t^{2j+1}}{2j+1},\qquad
U_0(w)=\ell_0(w)+\frac{2t^{33}}{33(1-t^2)}.
$$
The positive arctanh series and its geometric tail give $\ell_0(w)\le\log w\le U_0(w)$. Apply the same formula at $2$ to bound $\log2$, and restore the power of two with the correct interval sign. All root bounds, parameter selections, derivative checks and admission comparisons then use fractions of integers only.

### 57.4. The remaining regimes and all singular states

For $0<s\le23/1000$ and $E>1/3$, (57.3), $\delta_{16}(\sigma)\ge0$ from the one-qubit theorem, and $K\le h(s)$ from §45.1 give
$$
\Delta>\frac\theta3-\alpha_+\frac{23}{1000}
 [1+U(1000/23)]>\frac1{10000}.                                 \tag{57.15}
$$
Here $h(s)\le s[1+\log(1/s)]$, whose right side increases on the range. The exact replay verifies the final rational inequality; its lower bound is approximately $0.12397585749780657$. For $s\ge23/1000$, Theorem 45.2 applies because $q\le1/10<1/5$ and yields
$$
\Delta>\gamma\frac{16^2}{1000}=\frac{72}{512125}>\frac1{10000}.  \tag{57.16}
$$
Feasibility gives $s\le q\le1/10$, so these cases and (57.14) exhaust $s>0$ and every warm energy.

The inherited PSD statements already include a singular joint state with faithful cold marginal. Alternatively regularize by $(1-\varepsilon)\rho+\varepsilon(I/2)\otimes\sigma$, preserving that marginal. Fractional powers and entropy are continuous, including at zero eigenvalues. For the small-$s$, small-energy branch one may apply (57.5) directly to PSD states; if using regularization at $E=1/3$, either nearby energy branch has a uniform margin exceeding $1/10000$.

If $s=0$, use instead
$$
\rho_\varepsilon=(1-\varepsilon)\rho+
\varepsilon(I/2)\otimes\operatorname{diag}(q,1-q).
$$
This is faithful, preserves the physical $q$ exactly and has least cold eigenvalue tending to zero. For small $\varepsilon$, it lies in the small-$s$ range. Both energy branches have a bound exceeding $1/9800$ (the rational bound in (57.15) also exceeds $1/9800$). Continuity therefore gives $\Delta(\rho)\ge1/9800>1/10000$. No rank padding or realification is an assumption on the input. This proves Theorem 57.1 for all spectra and ranks.

### 57.5. Self-contained exact replay and scope

The following standard-library Python 3 script is a complete exact replay of the rational certificate. Every assertion uses integers or `Fraction`; the concluding display has no role in admission. The observed replay of the supplied `replay.py` returned `PASS` and reproduced the fields of `exact-test.json`: 4600 cells, minimum cell 253, minimum $z=359/16$, all cell bounds above $1/9800$, and inherited large-$s$ bound $72/512125$. The embedded replay strengthens the per-cell assertion to $1/9800$ and checks that margin also for the large-energy branch. No external file is needed to reimplement or run the certificate.

```python
from fractions import Fraction as Q
from functools import lru_cache


@lru_cache(None)
def log_bounds(x):
    assert x > 0
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1

    def series(v):
        z = (v - 1) / (v + 1)
        n = 16
        lo = 2 * sum((z ** (2*j+1) / (2*j+1) for j in range(n)), Q(0))
        hi = lo + 2*z**(2*n+1)/((2*n+1)*(1-z*z))
        return lo, hi

    lo, hi = series(x)
    l2, u2 = series(Q(2))
    return (lo+k*l2, hi+k*u2) if k >= 0 else (lo+k*u2, hi+k*l2)


def root_upper(x):
    scale = 10**7
    lo, hi = 0, scale
    while lo < hi:
        m = (lo+hi)//2
        if Q(m**3, scale**3) >= x:
            hi = m
        else:
            lo = m+1
    ans = Q(lo, scale)
    assert ans**3 >= x
    assert lo == 0 or Q(lo-1, scale)**3 < x
    return ans


def main():
    l2, u2 = log_bounds(Q(2))
    alo, ahi = Q(255, 1456)/u2, Q(255, 1456)/l2
    theta, gamma = Q(71,156), Q(9,4*4097)
    c = 1-ahi/gamma*log_bounds(Q(4097,4096))[1]
    lam, q0 = Q(1056,273), Q(3,40)
    # exp(-2 theta/alpha)=2^(-3976/765) < 7/256, exactly.
    assert 7**765 > 2**2144
    assert 2*theta/Q(255,1456) == Q(3976,765)
    cexp = Q(7,256)
    target = Q(1,10000)
    minimum = None
    derivative_min = None
    for i in range(4600):
        a, b = Q(i,200000), Q(i+1,200000)
        X = root_upper(b)
        A1, B1 = 1-X*X, 1-X
        A2, B2 = 1-X, 1-X*X

        def F1(v): return (X*X+A1*v)*(1-B1*v)
        def F2(v): return (X+A2*v)*(1-B2*v)
        def dF1(v): return A1-B1*X*X-2*A1*B1*v
        def dF2(v): return A2-B2*X-2*A2*B2*v

        assert dF1(Q(1,10)) > 0 and dF2(Q(1,10)) > 0
        v0 = q0-Q(4,5)*a
        derivative = -lam+256*(1-dF1(v0))+16*(1-dF2(v0))
        assert derivative > 0
        derivative_min = derivative if derivative_min is None else min(derivative_min, derivative)
        ha = Q(0) if a == 0 else a*(log_bounds(1/a)[0]+1-a)
        cold = gamma*(c-lam*q0+256*(q0-F1(v0))+16*(q0-F2(v0)))+alo*ha
        # Choose a rational z near the entropy-dual optimum. The polynomial
        # has exactly one positive root; choose its upper 1/16 grid point.
        def dual_derivative_polynomial(j):
            zz = Q(j,16)
            return b*zz*zz+cexp*(2*b-1)*zz-(1-b)*cexp
        left, right = 1, 1048576
        assert dual_derivative_polynomial(right) > 0
        while left < right:
            mid = (left+right)//2
            if dual_derivative_polynomial(mid) >= 0:
                right = mid
            else:
                left = mid+1
        z = Q(left,16)
        L1 = log_bounds(1+z)[1]
        L2 = log_bounds(1+cexp/z)[1]
        assert L1 >= L2
        penalty = ahi*(b*L1+(1-b)*L2)
        bound = cold-penalty
        assert bound > Q(1,9800), i
        if minimum is None or bound < minimum[0]:
            minimum = (bound, i, z)
    # E>1/3: delta_16(sigma)>=0, K<=h(s).
    hcap = Q(23,1000)*(1+log_bounds(Q(1000,23))[1])
    large_energy = theta/3-ahi*hcap
    assert large_energy > Q(1,9800)
    # s>=23/1000: inherited Theorem 45.2, all q<=1/5.
    large_s = gamma*256/1000
    assert large_s > target
    bound, i, z = minimum
    # A compact exact lower floor for the entire finite replay.
    assert bound > Q(1,9800)
    assert i == 253 and z == Q(359,16)
    assert large_s == Q(72,512125)
    print('PASS', 4600, i, z, bound)


if __name__ == '__main__':
    main()
```

Combining Theorem 57.1 with Theorem 49.1, Theorem 42.2 and Theorem 40.1 gives strict positivity for every $q\ge3/40$ at $(2,16)$, using the respective inherited margins outside this section. The uniform margin $1/10000$ proved here is asserted on $[3/40,1/10]$. The unrestricted region $q<3/40$, arbitrary unequal odds, and Wu's full Conjecture 3.14 remain unresolved by this argument.

## 追加锚（本行以下为增补区）

## 58. A complete lower cold-occupation interval at unequal odds $(2,16)$

This section extends the complete occupation fibers of §57 by an analytic cancellation of the marginal entropy before rational interval evaluation. It uses the exact signed marginal identity and coherence bounds of Theorem 46.1, the one-qubit and pinching entropy bounds of §45.1, and the large cold-eigenvalue bound of Theorem 45.2. The physical normalization remains that of §57.1 and §2 of `WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES`. The result concerns Wu's cubic exponent at the actual cap and coefficient of v1 (3.54)–(3.55). [Wu v1](https://arxiv.org/html/2610.33686v1#S3.E54)

### 58.1. Physical signature and full-fiber statement

Use warm-first occupation order $00,01,10,11$, ordinary unnormalized traces and partial traces, and
$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_r=e\otimes I,\qquad J_R=Z\otimes e,\qquad (r,R)=(2,16).
$$
The cube-root Gibbs odds are $(2,16)$, the Gibbs ratios are $(8,4096)$, and the actual cap is $\beta=3\log16=12\log2$. Put
$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad
D=d_2\otimes d_{16},\qquad
\gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\alpha_3^*(3\log16)=\frac{255}{1456\log2}.
$$
For a complex trace-one positive semidefinite density $\rho\in M_4(\mathbb C)$, the normalized physical deficit is
$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\big[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\big],\\
D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}(\rho\log\rho)-\operatorname{Tr}(\rho\log D),\\
\Delta(\rho)&=E_2(\rho;J_r)+E_{16}(\rho;J_R)-\alpha D_{\rm rel}(\rho\Vert D),\\
\sigma&=\operatorname{Tr}_{\rm warm}\rho,\qquad q=\sigma_{00},\qquad
s=\lambda_{\min}(\sigma).
\end{aligned}                                                     \tag{58.1}
$$
All logarithms are natural, powers are positive spectral powers, and $0\log0=0$. In particular, $q$ is the physical cold empty occupation, while $s$ is a marginal eigenvalue. The literal cold jump is $Z\otimes e$, including in every joint-state remainder below.

**Theorem 58.1 (Closed lower occupation interval, all complex spectra and ranks).** Every density in (58.1) with
$$
\frac{69}{1000}\le q\le\frac3{40}
$$
satisfies
$$
\boxed{\qquad \Delta(\rho)>\frac1{200000}.\qquad}                    \tag{58.2}
$$
Each entire occupation fiber is covered: the warm energy and occupation, feasible cold marginal spectrum, four-level spectrum, multiplicities and complex eigenframe are unrestricted. Ranks $1,2,3,4$ are included. There is no assumption of real phases, faithfulness, matched bases, entropy equality or a four-edge root-matrix form.

For any nonzero physical observable $X\ge0$, let $G=D^{1/6}$, $Y=GXG$, $T=\operatorname{Tr}Y^3>0$ and $\rho=Y^3/T$. The original homogeneous deficit is
$$
\begin{aligned}
\mathfrak D(X)
&=\frac98\operatorname{Tr}\big(Y^2G\mathcal L(X)G\big)-\alpha H_D(Y)
=T\Delta(\rho),\\
H_D(Y)&=\operatorname{Tr}(Y^3\log Y^3)-T\log T-\operatorname{Tr}(Y^3\log D),
\end{aligned}                                                     \tag{58.3}
$$
with Wu's positive physical generator $\mathcal L$ in the cited normalization. Thus $\mathfrak D(X)>T/200000$ whenever the induced $q$ lies in $[69/1000,3/40]$. Conversely every density arises from $X=D^{-1/6}\rho^{1/3}D^{-1/6}$, for which $T=1$. At $X=0$ the homogeneous deficit is zero. The new complete-fiber coverage relative to §57 is $[69/1000,3/40)$; the endpoint $3/40$ retains the stronger inherited margin.

### 58.2. Signed decomposition and analytic entropy cancellation

Write $E=E_2(\rho;J_r)$, $\gamma=9/(4\cdot4097)$ and
$$
\alpha(2)=\frac9{28\log2},\qquad
\theta=1-\frac\alpha{\alpha(2)}=\frac{71}{156}.
$$
Let $\mathcal P_\sigma$ pinch in a cold eigenbasis, set $K=S(\mathcal P_\sigma\rho)-S(\rho)$, and let $u$ be the squared Hilbert–Schmidt norm of one cold off-diagonal block of $\sqrt\rho$ in that basis. Theorem 46.1 gives
$$
\Delta=\delta_{16}(\sigma)+G_{16}+\theta E
+(1-\theta)(J_\sigma+R_\sigma)-\alpha K,                         \tag{58.4}
$$
where
$$
\begin{aligned}
\delta_{16}(\sigma)&=E_{16}(\sigma;e)-\alpha D_{\rm rel}(\sigma\Vert d_{16}),\\
G_{16}&=E_{16}(\rho;Z\otimes e)-E_{16}(\sigma;e),\\
J_\sigma&=E_2(\rho;e\otimes I)-E_2(\mathcal P_\sigma\rho;e\otimes I),\\
R_\sigma&=\sum_i s_i\big[E_2(\tau_i;e)-\alpha(2)D_{\rm rel}(\tau_i\Vert d_2)\big].
\end{aligned}
$$
Here $s_i$ and $\tau_i$ are the actual cold eigenvalues and corresponding normalized warm conditionals; zero-mass summands contribute zero. The three remainders $G_{16},J_\sigma,R_\sigma$ are nonnegative for the signed physical jumps. For $E\le1/3$ and $0<s<1/2$, the same theorem supplies
$$
E\ge2u,\qquad 0\le u\le s,\qquad
K\le H_s(u):=s h(u/s)+(1-s)h(u/(1-s)),                          \tag{58.5}
$$
where $h(p)=-p\log p-(1-p)\log(1-p)$. Hence
$$
\Delta\ge\delta_{16}(\sigma)-L(s),\qquad
L(s)=\max_{0\le u\le s}\{\alpha H_s(u)-2\theta u\}.
$$
Put $k=2\theta/\alpha=(3976/765)\log2$ and $c_*=e^{-k}$. The exact integer inequality
$$
3^{765}2^{3976}>110^{765}
$$
proves $c_*<c_0:=3/110$. Applying $h(p)-ap\le\log(1+e^{-a})$ at $a_1=-\log z$ and $a_2=k+\log z$ gives, for every $z>0$,
$$
H_s(u)-ku
\le s\log(1+z)+(1-s)\log(1+c_*/z)
\le s\log(1+z)+(1-s)\log(1+c_0/z).
$$
Choose the single explicit parameter $z=c_0(1-s)/s$. With
$$
d(s)=c_0+(1-c_0)s=\frac{3+107s}{110},\qquad
t(s)=s\log\frac1{d(s)},\qquad t(0)=0,
$$
the final expression is exactly $h(s)+s\log d(s)$. Consequently
$$
\alpha h(s)-L(s)\ge\alpha t(s)
=\alpha s\log\frac{110}{3+107s}.                              \tag{58.6}
$$
This cancellation occurs before any interval enclosure. It requires no discretization or evaluation of the entropy-dual optimizer. It is a sufficient lower bound, with no assertion of joint sharpness of the marginal, energy and entropy estimates.

Set $s_c=23/1000$. The rational comparison $d(s_c)<1/16$ and $\log2>1/2$ imply, throughout $[0,s_c]$,
$$
t'(s)=\log\frac1{d(s)}-\frac{107s}{3+107s}
>4\log2-1>1.                                                  \tag{58.7}
$$
Thus the combined correction is increasing, including at its continuous value at zero.

### 58.3. Exact cold marginal and rational continuum bounds

For $s<1/2$, set
$$
x=s^{1/3},\qquad y=(1-s)^{1/3},\qquad
\xi=\frac{q-s}{1-2s}.
$$
The spectral projection of $\sigma$ for eigenvalue $1-s$ has empty-basis weight $\xi$. The directed mixed traces are therefore
$$
\begin{aligned}
M_1&=(\sigma^{2/3})_{00}(\sigma^{1/3})_{11}
=(x^2+(y^2-x^2)\xi)(y-(y-x)\xi),\\
M_2&=(\sigma^{1/3})_{00}(\sigma^{2/3})_{11}
=(x+(y-x)\xi)(y^2-(y^2-x^2)\xi).
\end{aligned}
$$
These formulas retain arbitrary complex marginal phases. With
$$
c=1-\frac\alpha\gamma\log\frac{4097}{4096},\qquad
\lambda=\frac{1056}{273},
$$
equation (57.8) reads
$$
\delta_{16}(\sigma)
=\gamma[c-\lambda q+256(q-M_1)+16(q-M_2)]+\alpha h(s).           \tag{58.8}
$$
Indeed the original energy bracket is $1+4095q-256M_1-16M_2$, and the reference relative entropy is $\log(4097/4096)+12q\log2-h(s)$. The rational identity
$$
4095-\frac{12(255/1456)}\gamma=272-\lambda
$$
fixes both the field and the directed order of the mixed traces. Combining (58.4)–(58.8) gives, when $E\le1/3$,
$$
\Delta\ge\gamma[c-\lambda q+256(q-M_1)+16(q-M_2)]+\alpha t(s).   \tag{58.9}
$$

We certify this lower bound on the entire closed rectangle
$$
0\le s\le s_c,\qquad q_0\le q\le q_1,\qquad
q_0=\frac{69}{1000},\quad q_1=\frac3{40}.
$$
Here $s_c<q_0$ and $q_1<1/2$, so the spectral feasibility conditions $s\le q\le1-s$ hold throughout.

On a closed $s$-cell $[a,b]$, let $X$ be the least multiple of $10^{-12}$ whose cube is at least $b$, and $Y$ the least such multiple whose cube is at least $1-a$. Thus $x\le X<Y\le1$ and $y\le Y$. Define
$$
\begin{gathered}
A=Y^2-X^2,\qquad B=Y-X,\qquad v_a(q)=\frac{q-a}{1-2a},\\
F_1(v)=(X^2+Av)(Y-Bv),\qquad
F_2(v)=(X+Bv)(Y^2-Av).
\end{gathered}
$$
At fixed $\xi\in[0,1]$, all the factors defining $M_i$ increase with $x,y$. Moreover $\partial_s\xi=(2q-1)/(1-2s)^2<0$, whence $\xi\le v_a(q)\le v_a(q_1)$. The derivatives
$$
F_1'(v)=AY-BX^2-2ABv,\qquad
F_2'(v)=BY^2-AX-2ABv
$$
decrease. Exact checks of $F_i'(v_a(q_1))>0$ therefore prove the continuum bounds
$$
M_i\le F_i(v_a(q))                                             \tag{58.10}
$$
on each whole cell and the whole $q$ interval.

Let $\ell(v),U(v)$ be the outward rational logarithm enclosures below, and put
$$
\alpha_- =\frac{255/1456}{U(2)},\qquad
\alpha_+ =\frac{255/1456}{\ell(2)},\qquad
c_-=1-\frac{\alpha_+}\gamma U(4097/4096).
$$
The rational bracket
$$
B_{a,b}(q)=c_--\lambda q
+256[q-F_1(v_a(q))]+16[q-F_2(v_a(q))]
$$
has $B_{a,b}''(q)=544AB/(1-2a)^2\ge0$. The replay checks
$$
B_{a,b}'(q_0)
=-\lambda+272-
\frac{256F_1'(v_a(q_0))+16F_2'(v_a(q_0))}{1-2a}>0              \tag{58.11}
$$
in every tested cell. Thus its minimum on the whole $q$ interval is at $q_0$. By (58.7) and the nonnegative correction coefficient, (58.9) gives the uniform rational bound
$$
\Delta\ge C_{a,b}:=\gamma B_{a,b}(q_0)
+\alpha_-a\,\ell\!\left(\frac{110}{3+107a}\right).              \tag{58.12}
$$
At $a=0$ the last summand is exactly zero.

The logarithm enclosure uses only rational arithmetic. Reduce $v>0$ as $v=2^k w$ with $1\le w<2$, set $z=(w-1)/(w+1)$, and take
$$
\ell_0(w)=2\sum_{j=0}^{15}\frac{z^{2j+1}}{2j+1},\qquad
U_0(w)=\ell_0(w)+\frac{2z^{33}}{33(1-z^2)}.
$$
The positive arctanh series and geometric tail give $\ell_0(w)\le\log w\le U_0(w)$. The same formula at $2$ encloses $\log2$. For $k\ge0$ restore $k\log2$ using the corresponding lower and upper endpoints; for $k<0$ reverse those endpoints. This defines $\ell,U$ for every positive rational input.

### 58.4. Reproducible rational bisection certificate

Start from $[0,23/1000]$. For each cell compute (58.12) with the cube-root grid and logarithm bounds just specified. Accept the cell only if $C_{a,b}>1/180000$; otherwise bisect at the exact rational midpoint. Visit the left half before the right half. A depth guard fails at an unresolved cell of depth $35$. Every accepted left endpoint must equal the previous accepted right endpoint, the final endpoint must be $23/1000$, and the sum of accepted widths must be exactly $23/1000$.

The exact replay gives 373 accepted closed cells, 745 tested cells and maximum accepted depth 15. The smallest accepted bound occurs on
$$
[a,b]=\left[\frac{19297}{16384000},\frac{483}{409600}\right]
$$
at depth 14. Its value is approximately $5.5611775507649846\times10^{-6}$. The minimum accepted bracket derivative is the exact rational number
$$
\frac{193420393779041069211846540962748751151}
{5554199218750000000000000000000000000}>0,
$$
approximately $34.82417287555834$. Accepted widths range from $23/32768000$ to $23/4000$. The admission statements are exact rational comparisons:
$$
C_{a,b}>\frac1{180000}>\frac1{200000}                            \tag{58.13}
$$
on every accepted closed cell. Shared endpoints are included. The decimal displays play no role in acceptance.

The following complete replay uses only the Python standard library. Run it with Python 3.12 or later and bytecode writes disabled, for example `python3.12 -B replay.py` after saving the code as that file. It performs no file writes, subprocesses or network operations. All acceptance tests, root bisections and partition checks use integers or `Fraction`.

```python
from fractions import Fraction as Q
from functools import lru_cache
import sys

assert sys.version_info >= (3, 12)
Q0, Q1, SC = Q(69, 1000), Q(3, 40), Q(23, 1000)
TARGET, FLOOR = Q(1, 200000), Q(1, 180000)
THETA, GAMMA = Q(71, 156), Q(9, 4 * 4097)
LAM, C0, SCALE = Q(1056, 273), Q(3, 110), 10**12


def series(v):
    assert 1 <= v <= 2
    z = (v - 1) / (v + 1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2 * power / (2*j + 1)
        power *= z2
    return lo, lo + 2*power / (33*(1-z2))


L2, U2 = series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = series(v)
    if k >= 0:
        return lo + k*L2, hi + k*U2
    return lo + k*U2, hi + k*L2


@lru_cache(maxsize=512)
def root(v):
    assert 0 <= v <= 1
    left, right = 0, SCALE
    while left < right:
        mid = (left + right)//2
        if mid**3 * v.denominator >= v.numerator * SCALE**3:
            right = mid
        else:
            left = mid + 1
    ans = Q(left, SCALE)
    assert ans**3 >= v
    assert left == 0 or Q(left-1, SCALE)**3 < v
    return ans


ALO, AHI = Q(255, 1456)/U2, Q(255, 1456)/L2
CLO = 1 - AHI/GAMMA * logs(Q(4097, 4096))[1]


def cell(a, b):
    assert 0 <= a < b <= SC < Q0 < Q1 < Q(1, 2)
    X, Y = root(b), root(1-a)
    assert 0 <= X < Y <= 1
    A, B = Y*Y-X*X, Y-X

    def f1(v): return (X*X+A*v)*(Y-B*v)
    def f2(v): return (X+B*v)*(Y*Y-A*v)
    def df1(v): return A*Y-B*X*X-2*A*B*v
    def df2(v): return B*Y*Y-A*X-2*A*B*v

    v0, v1 = (Q0-a)/(1-2*a), (Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 <= Q1
    assert df1(v1) > 0 and df2(v1) > 0
    derivative = -LAM+272-(256*df1(v0)+16*df2(v0))/(1-2*a)
    assert derivative > 0
    cold = GAMMA*(CLO-LAM*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    d = C0+(1-C0)*a
    loglo, _ = logs(1/d)
    assert loglo > 0
    return cold+ALO*a*loglo, derivative


def main():
    assert 2*THETA/Q(255, 1456) == Q(3976, 765)
    assert 4095-12*Q(255, 1456)/GAMMA == 272-LAM
    assert 3**765 * 2**3976 > 110**765
    assert L2 > Q(1, 2) and 0 < ALO <= AHI
    assert C0+(1-C0)*SC < Q(1, 16)
    stack = [(Q(0), SC, 0)]
    endpoint, width_sum = Q(0), Q(0)
    leaves, tested, max_depth = 0, 0, 0
    minimum, dmin, wmin, wmax = None, None, None, Q(0)
    while stack:
        a, b, depth = stack.pop()
        tested += 1
        bound, derivative = cell(a, b)
        if bound <= FLOOR:
            assert depth < 35, (a, b, bound)
            mid = (a+b)/2
            stack.append((mid, b, depth+1))
            stack.append((a, mid, depth+1))
            continue
        assert a == endpoint
        endpoint = b
        width_sum += b-a
        leaves += 1
        max_depth = max(max_depth, depth)
        wmin = b-a if wmin is None else min(wmin, b-a)
        wmax = max(wmax, b-a)
        dmin = derivative if dmin is None else min(dmin, derivative)
        if minimum is None or bound < minimum[0]:
            minimum = (bound, a, b, depth)
    assert endpoint == SC and width_sum == SC
    assert tested == 2*leaves-1
    high_energy = THETA/3-AHI*SC*(1+logs(1/SC)[1])
    high_s = GAMMA*256/1000
    assert high_s == Q(72, 512125)
    bound, a, b, depth = minimum
    assert high_energy > bound and high_s > bound > FLOOR > TARGET
    assert (leaves, tested, max_depth) == (373, 745, 15)
    assert (a, b, depth) == (Q(19297, 16384000), Q(483, 409600), 14)
    assert (wmin, wmax) == (Q(23, 32768000), Q(23, 4000))
    assert dmin == Q(193420393779041069211846540962748751151,
                    5554199218750000000000000000000000000)
    print('PASS', leaves, tested, max_depth)
    print('minimum cell:', a, b, depth)
    print('minimum bound, exact:', bound)
    print('minimum derivative, exact:', dmin)
    print('high-energy bound, exact:', high_energy)
    print('large-s bound, exact:', high_s)


if __name__ == '__main__':
    main()
```

### 58.5. Remaining energy regimes and singular states

If $0<s\le s_c$ and $E>1/3$, use (58.4), $\delta_{16}(\sigma)\ge0$, the nonnegative signed remainders, and $K\le h(s)$. Since $h(s)\le s[1+\log(1/s)]$ and the right side increases here,
$$
\Delta>\frac\theta3-\alpha_+\frac{23}{1000}
\left[1+U\!\left(\frac{1000}{23}\right)\right]
>\frac1{180000}>\frac1{200000}.                                \tag{58.14}
$$
The rational lower bound is approximately $0.12397585749780657$. For $s\ge23/1000$, Theorem 45.2 applies because $q\le3/40<1/5$, and gives
$$
\Delta>(1-\theta)J_r^{\rm gain}+\gamma\frac{256}{1000}
\ge\frac{72}{512125}>\frac1{180000}>\frac1{200000}.              \tag{58.15}
$$
Here $J_r^{\rm gain}$ is the nonnegative warm gain for cold occupation pinching from §45, distinct from the cold eigenbasis gain $J_\sigma$. Feasibility gives $0\le s\le q\le3/40$, so these branches exhaust every cold spectrum and every warm energy, including both thresholds $E=1/3$ and $s=23/1000$.

For $s>0$, the inherited signed decomposition and entropy bounds apply to singular joint PSD states as well. Positive spectral powers and entropy are continuous at zero joint eigenvalues. No lower bound on $\lambda_{\min}(\rho)$ is used.

If $s=0$, positivity and the pure cold marginal imply
$$
\operatorname{supp}\rho\subseteq\mathbb C^2\otimes\operatorname{supp}\sigma.
$$
Thus $\rho$ is supported on one cold eigenblock, $K=u=0$, and (58.4) gives $\Delta\ge\delta_{16}(\sigma)$. Formula (58.8) still holds with $x=0$, $y=1$, $\xi=q$, $h(0)=0$. Since $t(0)=0$, the first certified closed cell bounds this case directly. This completes Theorem 58.1 for all ranks, with no regularization hypothesis on the input.

### 58.6. Combined coverage and precise remaining boundaries

At these fixed odds and the cubic exponent, Theorem 44.1 covers the complete fibers $0\le q\le2/(5\cdot16^3)=1/10240$. Combining Theorem 58.1 with Theorems 57.1, 49.1, 42.2 and 40.1 gives complete-fiber strict positivity on
$$
\boxed{\quad
\left[0,\frac1{10240}\right]\ \cup
\left[\frac{69}{1000},1\right].
\quad}                                                        \tag{58.16}
$$
The margin $1/200000$ in (58.2) is asserted on $[69/1000,3/40]$. The inherited margin $1/10000$ on $[3/40,1/10]$ is preserved, and the other intervals retain their own inherited margins. This result does not assert a common margin for the whole union in (58.16).

The remaining occupation interval without a complete-fiber strict-positive theorem is exactly
$$
\frac1{10240}<q<\frac{69}{1000}.                               \tag{58.17}
$$
Further inherited exclusions still apply inside this interval. For a hypothetical negative state, or a non-Gibbs state with $\Delta\le0$, let $w=\rho_{00,00}+\rho_{01,01}$ be the warm empty occupation. Theorems 44.2, 45.1 and 45.2 require
$$
\begin{gathered}
\frac1{14}<w<\frac4{25},\\
\max\!\left\{\frac1{32768},\left(\frac{3q}{4}\right)^3\right\}
<s<\frac{23}{1000},\qquad s\le q,\\
E_2(\rho;J_r)\le\frac{\alpha h(s)}\theta<\frac13.
\end{gathered}                                                 \tag{58.18}
$$
The energy condition follows directly from (58.4), $\delta_{16}\ge0$ and $K\le h(s)$; the strict upper bound follows from the positive high-energy bound in (58.14). These are necessary conditions, to be combined with all applicable signed, spectral, matched-basis, high-purity and marginal tests. They do not classify every state in (58.17).

At $q=1/4097$ the Gibbs density $D$ has $\Delta(D)=0$, so a universal strict-positive assertion on an occupation interval containing that state would be false. No negative state is exhibited here. The unrestricted unequal-odds two-mode inequality and Wu's full Conjecture 3.14 remain unresolved by this result. The proof supplied here is analytic with an exact rational scalar replay; no new Lean verification is asserted.

## 追加锚（本行以下为增补区）

## 59. A recovery-controlled complete occupation window at unequal odds $(2,16)$

This section proves a complete cold-occupation window below the endpoint of §58. The additional estimate is the finite recovery penalty of Theorem 52.1, retained in the warm coherence/entropy tradeoff. It uses the literal signed CAR energies and the exact binary entropies. No limiting warm-energy coefficient is used as a finite estimate.

### 59.1. Physical normalization and full-fiber theorem

Use warm-first occupation order $00,01,10,11$, ordinary traces and partial traces, and
$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_r=e\otimes I,\qquad J_R=Z\otimes e,\qquad (r,R)=(2,16).
$$
Put
$$
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad D=d_2\otimes d_{16},\qquad
\gamma_t=\frac9{4(1+t^3)},\qquad
\alpha=\alpha_3^*(3\log16)=\frac{255}{1456\log2}.
$$
The actual Gibbs ratios are $(8,4096)$ and the cap is $\beta=3\log16=12\log2$. For a complex trace-one PSD density $\rho\in M_4(\mathbb C)$, define
$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\left[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\right],\\
D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}(\rho\log\rho)-\operatorname{Tr}(\rho\log D),\\
\Delta(\rho)&=E_2(\rho;J_r)+E_{16}(\rho;J_R)-\alpha D_{\rm rel}(\rho\Vert D),\\
\sigma&=\operatorname{Tr}_{\rm warm}\rho,\qquad q=\sigma_{00},\qquad s=\lambda_{\min}(\sigma).
\end{aligned}                                                        \tag{59.1}
$$
All logarithms are natural, powers are positive spectral powers, and $0\log0=0$.

**Theorem 59.1 (Recovery-controlled closed occupation window).** Every density in (59.1) with
$$
q_0:=\frac{1373}{20000}\le q\le q_1:=\frac{69}{1000}
$$
satisfies
$$
\boxed{\qquad \Delta(\rho)>\frac1{10000000}.\qquad}                  \tag{59.2}
$$
This covers each entire occupation fiber: warm occupation and energy, feasible cold marginal spectrum, joint spectrum, multiplicities, and complex eigenframe are unrestricted. All ranks $1,2,3,4$ are included. The newly covered complete fibers relative to §58 are $[1373/20000,69/1000)$.

For a nonzero physical observable $X\ge0$, set $G=D^{1/6}$, $Y=GXG$, $T=\operatorname{Tr}Y^3>0$ and $\rho=Y^3/T$. In the physical normalization of §§45 and 58,
$$
\begin{aligned}
\mathfrak D(X)&=\frac98\operatorname{Tr}\bigl(Y^2G\mathcal L(X)G\bigr)-\alpha H_D(Y)=T\Delta(\rho),\\
H_D(Y)&=\operatorname{Tr}(Y^3\log Y^3)-T\log T-\operatorname{Tr}(Y^3\log D).
\end{aligned}                                                        \tag{59.3}
$$
Consequently $\mathfrak D(X)>T/10000000$ under the induced occupation condition. Conversely $X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every density with $T=1$. At $X=0$ the homogeneous deficit is zero. This is Wu v1 (3.54) at the coefficient of (3.55). [Wu v1](https://arxiv.org/html/2610.33686v1#S3.E54)

### 59.2. Signed decomposition and the finite recovery penalty

Write
$$
E=E_2(\rho;J_r),\qquad \gamma=\frac9{4\cdot4097},\qquad
\alpha(2)=\frac9{28\log2},\qquad
\theta=1-\frac\alpha{\alpha(2)}=\frac{71}{156}.
$$
Let $\mathcal P_\sigma$ pinch in a cold eigenbasis, let $K=S(\mathcal P_\sigma\rho)-S(\rho)$, and let $u$ be the squared Hilbert--Schmidt norm of one cold off-diagonal block of $\sqrt\rho$ in that basis. Theorem 46.1 gives
$$
\Delta=\delta_{16}(\sigma)+G_{16}+\theta E
 +(1-\theta)(J_\sigma+R_\sigma)-\alpha K,                            \tag{59.4}
$$
where
$$
\begin{aligned}
\delta_{16}(\sigma)&=E_{16}(\sigma;e)-\alpha D_{\rm rel}(\sigma\Vert d_{16}),\\
G_{16}&=E_{16}(\rho;Z\otimes e)-E_{16}(\sigma;e),\\
J_\sigma&=E_2(\rho;e\otimes I)-E_2(\mathcal P_\sigma\rho;e\otimes I),\\
R_\sigma&=\sum_i s_i\left[E_2(\tau_i;e)-\alpha(2)D_{\rm rel}(\tau_i\Vert d_2)\right].
\end{aligned}
$$
Here $s_i$ are the actual cold eigenvalues and $\tau_i$ the normalized warm conditionals; zero-mass terms contribute zero. All three remainders are nonnegative. In particular, warm occupation pinching preserves the signed cold energy. Its resulting warm blocks have jumps $e,-e$, with identical one-qubit energies; convexity and homogeneity give $G_{16}\ge0$. This keeps the actual $Z\otimes e$ joint jump. Cold eigenbasis pinching preserves $e\otimes I$, giving $J_\sigma\ge0$, and the one-qubit inequality gives $R_\sigma\ge0$. The same one-qubit inequality gives $\delta_{16}\ge0$. Also $K\le h(s)$, where $h(p)=-p\log p-(1-p)\log(1-p)$.

For $0<s<1/2$, put $b_s=1-s$ and $v=u/(s b_s)$. Theorem 52.1 states
$$
0\le v\le1,\qquad
H_s(u)-K\ge\frac{s b_s v^2}{4}\|\omega_0-\omega_1\|_1^2
\ge s b_s v^2(1-v)^2,\qquad
H_s(u)=s h(u/s)+b_s h(u/b_s).                                      \tag{59.5}
$$
The normalized purifying conditional states are $\omega_i=\sqrt\rho P_i\sqrt\rho/s_i$, with their common basis transpose suppressed. Transposition preserves every entropy and norm used here. For completeness, the recovery factor follows as follows. The identity
$$
s b_s-u=\|\rho^{1/4}(P_0-sI)\rho^{1/4}\|_2^2
$$
gives $v\le1$. The two-measurement probability table has entries $s-u,u,u,b_s-u$. The Holevo-information loss under the second measurement is exactly $H_s(u)-K$.

The universal rotated Petz recovery theorem, with reference $\rho=s\omega_0+b_s\omega_1$, gives a common recovery map whose prepared states are $\mathcal U(\omega_i)$. Here $\mathcal U$ averages unitary conjugations by imaginary powers of $\rho$ on its support; it fixes $\rho$ and contracts trace norm. Writing $A=\omega_0-\omega_1$, the recovered conditional errors are $b_s[A-(1-v)\mathcal U(A)]$ and $-s[A-(1-v)\mathcal U(A)]$. Their common factor has norm at least $v\|A\|_1$. The fidelity recovery bound and the Fuchs--van de Graaf inequality bound each relative-entropy loss below by one quarter of the squared trace-norm error. Weighting by $s,b_s$ gives $s b_s v^2\|A\|_1^2/4$. The measured conditional laws differ in trace norm by $2(1-v)$, yielding (59.5). Both conditionals are supported on $\rho$, so no faithful joint state is required. [Junge--Renner--Sutter--Wilde--Winter v3, Theorem 2.1 and Remark 2.2](https://arxiv.org/abs/1509.07127v3)

For $E\le1/3$, Theorem 46.1 additionally gives $E\ge2u$. Therefore
$$
\theta E-\alpha K\ge2\theta s b_s v-\alpha H_s(s b_s v)
 +\alpha s b_s v^2(1-v)^2.                                       \tag{59.6}
$$
This is a finite estimate on the same actual state, with the same marginal eigenbasis. The asymptotic coefficient $9/4$ of Theorems 50.1 and 52.2 is not substituted for the coefficient $2$ in (59.6).

### 59.3. Exact entropy optimization and cold directed terms

Define
$$
\begin{aligned}
g(v)&=v^2(1-v)^2,\\
F_0(s,v)&=2\theta s(1-s)v+\alpha\left[h(s)-H_s(s(1-s)v)\right],\\
F_+(s,v)&=F_0(s,v)+\alpha s(1-s)g(v),\\
L_+(s)&=\max_{0\le v\le1}\left\{\alpha H_s(s(1-s)v)-2\theta s(1-s)v-\alpha s(1-s)g(v)\right\}.
\end{aligned}                                                        \tag{59.7}
$$
Thus $\min_v F_+(s,v)=\alpha h(s)-L_+(s)$ is the exact recovery-corrected scalar tradeoff. Its maximization includes the penalty inside the objective.

To distinguish the two optimizations, let $k=2\theta/\alpha=(3976/765)\log2$. Without the recovery penalty, $H_s'(u)=\log((s-u)(1-s-u)/u^2)$, and the unique minimizer of $F_0$ is
$$
v_*^{(0)}(s)=\frac{2}{1+\sqrt{1+4(e^k-1)s(1-s)}}.                  \tag{59.8}
$$
This lies in $(0,1)$, so maximizing the former entropy--energy expression over $0\le u\le s$ or over the smaller physical interval $0\le u\le s(1-s)$ gives the same value. After recovery is included, the unique minimizer instead satisfies
$$
\log\frac{(s-u)(1-s-u)}{u^2}=k+g'(v),\qquad
u=s(1-s)v,\qquad g'(v)=2v(1-v)(1-2v).                            \tag{59.9}
$$
Indeed, for $0<v<1$,
$$
\frac{\partial_v^2 F_+(s,v)}{\alpha s(1-s)}
=\frac{1-s}{1-(1-s)v}+\frac{s}{1-sv}+\frac2v+g''(v)>0,
$$
since $g''(v)=2-12v+12v^2\ge-1$. The first derivative tends to $-\infty$ at $v=0$ and equals $2\theta s(1-s)>0$ at $v=1$. Formula (59.9) determines the corrected optimizer, but no numerical optimizer is used for certification below. Evaluating the penalty only at (59.8), or at a tangent anchor, would not establish a lower bound for the corrected minimum.

For $s<1/2$, set
$$
x=s^{1/3},\quad y=(1-s)^{1/3},\quad \xi=\frac{q-s}{1-2s}.
$$
The spectral projection of $\sigma$ for eigenvalue $1-s$ has physical empty-basis weight $\xi$. Functional calculus gives the exact directed mixed traces
$$
\begin{aligned}
M_1&=(x^2+(y^2-x^2)\xi)(y-(y-x)\xi),\\
M_2&=(x+(y-x)\xi)(y^2-(y^2-x^2)\xi).
\end{aligned}
$$
These formulas hold for arbitrary complex marginal phases. Put
$$
c=1-\frac\alpha\gamma\log\frac{4097}{4096},\qquad
\lambda=\frac{1056}{273},\qquad
C(s,q)=\gamma\left[c-\lambda q+256(q-M_1)+16(q-M_2)\right].
$$
The original cold energy bracket is $1+4095q-256M_1-16M_2$, and
$$
D_{\rm rel}(\sigma\Vert d_{16})=\log(4097/4096)+12q\log2-h(s),\qquad
4095-\frac{12(255/1456)}\gamma=272-\lambda.
$$
Hence $\delta_{16}(\sigma)=C(s,q)+\alpha h(s)$. Combining (59.4) and (59.6) proves
$$
\boxed{\quad
\Delta\ge C(s,q)+F_+(s,v)\ge C(s,q)+\min_{0\le a\le1}F_+(s,a),
\qquad E\le1/3.
\quad}                                                            \tag{59.10}
$$
This is a sufficient physical lower bound; scalar minimizing parameters are not asserted to be jointly physically attainable.

**Strict obstruction to the former envelope.** At
$$
q=\frac{1373}{20000},\qquad s=\frac{123}{100000},\qquad v=\frac{24}{25},
$$
the outward rational evaluations below give
$$
C(s,q)+F_0(s,v)<-\frac1{5000000},\qquad
C(s,q)+F_+(s,v)>\frac1{4000000}.                                 \tag{59.11}
$$
In particular $C(s,q)+\min_vF_0(s,v)<0$: even the exactly maximized former entropy--energy relaxation fails. The upper enclosure in the first inequality is approximately $-2.0267984943\times10^{-7}$; the lower enclosure in the second is approximately $2.5502586096\times10^{-7}$. These witness comparisons concern a scalar relaxation and exhibit no negative physical density. The second inequality alone is not the uniform proof; (59.10) is certified for all $v$ below.

### 59.4. Rational continuum bounds

Set $s_c=23/1000$. It suffices for the low-energy small-$s$ branch to certify the whole rectangle
$$
0\le s\le s_c,\qquad q_0\le q\le q_1,\qquad 0\le v\le1.
$$
Since $s_c<q_0<q_1<1/2$, every $(s,q)$ in this rectangle satisfies $s\le q\le1-s$.

For a positive rational $V$, write $V=2^jW$ with $1\le W<2$. At $z=(W-1)/(W+1)$ use
$$
\ell_0(W)=2\sum_{i=0}^{15}\frac{z^{2i+1}}{2i+1},\qquad
U_0(W)=\ell_0(W)+\frac{2z^{33}}{33(1-z^2)}.
$$
The positive arctanh series and geometric tail give $\ell_0(W)\le\log W\le U_0(W)$. Enclose $\log2$ by the same formula at $2$, restore $j\log2$, and reverse its endpoints when $j<0$. Denote the resulting bounds by $\ell,U$. Define
$$
\alpha_- =\frac{255/1456}{U(2)},\qquad \alpha_+ =\frac{255/1456}{\ell(2)},\qquad
c_-=1-\frac{\alpha_+}{\gamma}U(4097/4096).
$$

On a closed $s$-cell $[a,b]$, let $X,Y$ be the least multiples of $10^{-12}$ with $X^3\ge b$ and $Y^3\ge1-a$. Integer bisection checks both inequalities and minimality. Put
$$
\begin{gathered}
A=Y^2-X^2,\quad B=Y-X,\quad z_a(q)=\frac{q-a}{1-2a},\\
f_1(z)=(X^2+Az)(Y-Bz),\qquad f_2(z)=(X+Bz)(Y^2-Az).
\end{gathered}
$$
At fixed $\xi\in[0,1]$ both mixed-trace products increase with $x,y$, since every factor is a convex combination of nonnegative powers. Also $\partial_s\xi=(2q-1)/(1-2s)^2<0$. The replay checks $0\le X<Y\le1$ and
$$
f_1'(z_a(q_1))>0,\qquad f_2'(z_a(q_1))>0.
$$
These derivatives decrease linearly, so $M_i\le f_i(z_a(q))$ throughout the cell and occupation interval. The bracket obtained by these substitutions has second $q$-derivative $544AB/(1-2a)^2\ge0$. Its left derivative is checked to be positive:
$$
-\lambda+272-\frac{256f_1'(z_a(q_0))+16f_2'(z_a(q_0))}{1-2a}>0.
$$
Thus the cold part is uniformly bounded below by
$$
C_{a,b}=\gamma\left[c_--\lambda q_0
 +256(q_0-f_1(z_a(q_0)))+16(q_0-f_2(z_a(q_0)))\right].              \tag{59.12}
$$

For a preliminary entropy bound, put
$$
c_0=\frac{3406756099}{125000000000},\qquad t=\frac{26}{25},\qquad
 d(s)=c_0t+(1-c_0t)s,\qquad e(s)=1-(1-1/t)s,
$$
$$
f(s)=-s\log d(s)-(1-s)\log e(s).
$$
The integer comparison
$$
3406756099^{765}\,2^{3976}>125000000000^{765}
$$
proves $c_0>e^{-k}$. Apply $h(p)\le\log(1+z)-p\log z$ to the two entropies using $z=c_0t(1-s)/s$ and $w=s/[t(1-s)]$. Their product is $c_0$. Cancelling $h(s)$ before interval evaluation gives
$$
F_0(s,v)\ge\alpha f(s)+(2\theta+\alpha\log c_0)u\ge\alpha f(s).      \tag{59.13}
$$
The continuous value is $f(0)=0$. Both summands of $f$ increase on $[0,s_c]$. For the first, $d(s_c)<1/16$ and $\log2>1/2$ give derivative greater than $4\log2-1>1$. For the second, writing $\eta=1-1/t>0$ and using $\log(1-\eta s)\ge-\eta s/(1-\eta s)$ gives derivative at least $\eta(1-2s)/(1-\eta s)>0$. Consequently $C_{a,b}+\alpha_- f_-(a)$ is a valid cell lower bound, where $f_-$ replaces both logarithms by $U$. This applies at $a=0$ by continuity.

When the preliminary bound does not suffice and $a>0$, partition the entire coherence interval at
$$
0,\quad \frac{47}{50},\quad \frac{19}{20},\quad \frac{191}{200},\quad
\frac{24}{25},\quad \frac{193}{200},\quad \frac{97}{100},\quad 1.      \tag{59.14}
$$
For a tile $[a,b]\times[l,r]$, put $m=(a+b)/2$, $v_0=\min(r,\max(l,24/25))$, and
$$
p_1=(1-m)v_0,\quad p_2=mv_0,\quad z=\frac{p_1}{1-p_1},\quad w=\frac{p_2}{1-p_2},\quad
A_0=2\theta+\alpha\log(zw).
$$
All anchors are strictly between zero and one. The entropy tangents give the global bound
$$
F_0(s,v)\ge Q_{z,w}(s,v):=
\alpha\left[h(s)-s\log(1+z)-(1-s)\log(1+w)\right]+A_0s(1-s)v,       \tag{59.15}
$$
with equality at $(m,v_0)$. The exact replay checks $A_0\ge-4$, $\alpha_->1/4$ and $s_c(1-s_c)<1/32$. Hence
$$
\partial_s^2 Q_{z,w}=-\frac\alpha{s(1-s)}-2vA_0<0.
$$
For fixed $s$, $Q_{z,w}$ is affine in $v$. Concavity in $s$ and affinity in $v$ therefore place its tile minimum at one of the four corners. This supplies a continuum bound, rather than an assumption that sampled corners suffice.

At a rational corner, let $u=s(1-s)v$ and compute
$$
\begin{aligned}
h_-(s)&=-sU(s)-(1-s)U(1-s),\\
B_-&=h_-(s)-sU(1+z)-(1-s)U(1+w)+u\ell(zw),\\
Q_-&=2\theta u+
\begin{cases}\alpha_-B_-,&B_-\ge0,\\\alpha_+B_-,&B_-<0.\end{cases}
\end{aligned}
$$
Use $h_-(0)=h_-(1)=0$. The sign choice ensures a lower bound after multiplication by the uncertain positive coefficient $\alpha$. The same sign rule certifies $A_0\ge-4$.

Since $g(v)=v^2(1-v)^2$ increases up to $1/2$ and then decreases, its tile minimum is $\min(g(l),g(r))$. Since $s(1-s)$ increases here, the recovery contribution on the whole tile is at least
$$
\alpha_-a(1-a)\min(g(l),g(r)).                                   \tag{59.16}
$$
Add this to the minimum of the four $Q_-$ values and to $C_{a,b}$. Taking the minimum of these bounds over all seven coherence tiles gives a lower bound for every $v\in[0,1]$. Its maximum with the preliminary bound (59.13) remains valid. Every estimate concerns the same state; separate minimizers need not be jointly attainable.

### 59.5. Complete rational replay and certificate

Starting with $[0,s_c]$, bisect an unresolved cell at its exact midpoint and visit its left half first. Accept only a certified lower bound strictly above $11/100000000$. An unresolved cell at depth $32$ fails. Require every accepted left endpoint to equal the preceding right endpoint, the final endpoint to be $s_c$, and the sum of widths to be exactly $s_c$. Thus the accepted closed cells have no gaps, including their shared endpoints.

The replay below returns 1836 accepted cells, 3671 tested cells and maximum accepted depth 20. Of the accepted cells, 1623 require recovery, giving 11361 accepted coherence tiles. The minimum accepted bound is approximately $1.1003123069071643\times10^{-7}$ on
$$
\left[\frac{160747}{131072000},\frac{643011}{524288000}\right]
$$
at depth 19. The minimum accepted cold-bracket derivative is exactly
$$
\frac{3848514538653272792320501529462026626867}
{111083984375000000000000000000000000000}>0.
$$
Recovery cells lie in the hull $[897/819200,1679/1024000]$. Every accepted cell satisfies the exact rational comparisons
$$
\text{cell bound}>\frac{11}{100000000}>\frac1{10000000}.            \tag{59.17}
$$
The code prints the full exact rational minimum and witness enclosures. Decimals are displays only. The witness upper bound in (59.11), not a negative lower enclosure, proves failure of the former envelope.

The following code is complete and uses only the Python standard library. Save the code block as `replay.py` and run `python3.12 -B replay.py` or a later Python version. It performs no file writes, subprocesses or network operations; integers and `Fraction` decide every admission. It uses one process, three caches bounded at 512 entries and a depth-first partition stack.

```python
"""Exact continuum certificate for the signed Wu cubic CAR deficit.

Python >=3.12; standard library only. No network, subprocess, or file writes.
All admission comparisons are rational. Floats occur only in JSON displays.
"""
from fractions import Fraction as Q
from functools import lru_cache
import json
import sys

assert sys.version_info >= (3, 12)
Q0, Q1 = Q(1373, 20000), Q(69, 1000)
SC = Q(23, 1000)
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS = [Q(0), Q(94,100), Q(95,100), Q(955,1000),
          Q(96,100), Q(965,1000), Q(97,100), Q(1)]


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def scalar_obstruction():
    """Exact scalar witness, not a claimed realizing physical density."""
    s,v=Q(123,100000),Q(24,25)
    u=s*(1-s)*v
    xi=(Q0-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3 <= s <= xu**3 and yl**3 <= 1-s <= yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*Q0+256*(Q0-m1u)+16*(Q0-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*Q0+256*(Q0-m1l)+16*(Q0-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    recovery_lo=AL*s*(1-s)*v*v*(1-v)*(1-v)
    assert bare_lo <= bare_hi < -Q(1,5_000_000)
    assert bare_lo+recovery_lo > Q(1,4_000_000)
    return s,v,bare_lo,bare_hi,bare_lo+recovery_lo


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(96,100)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*a*(1-a)*g
    return min(corners)+recovery,recovery


def main():
    assert CEXP.numerator**765 * 2**3976 > CEXP.denominator**765
    assert 2*THETA/Q(255,1456) == Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA == 272-LAMBDA
    assert 0<CEXP*TILT<1 and 1<TILT
    assert CEXP*TILT+(1-CEXP*TILT)*SC < Q(1,16)
    assert L2>Q(1,2)
    assert FLOOR>TARGET
    assert Q0< Q1 and SC<Q0
    stack=[(Q(0),SC,0)]
    endpoint,total=Q(0),Q(0)
    leaves,tested,recovery_leaves,v_cells,maxdepth=0,0,0,0,0
    minimum=None
    min_derivative=None
    minimum_raw=None
    recovery_s_left,recovery_s_right=None,None
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        mode='tilted_dual'
        bound=raw
        if bound<=FLOOR and a>0:
            improved=[]
            for l,r in zip(V_CUTS,V_CUTS[1:]):
                correction,_=recovery_correction_lower(a,b,l,r)
                improved.append(cold+correction)
            bound=max(raw,min(improved))
            mode='quantitative_recovery'
        if bound<=FLOOR:
            assert depth<32,(str(a),str(b),str(bound))
            m=(a+b)/2
            stack.append((m,b,depth+1))
            stack.append((a,m,depth+1))
            continue
        assert a==endpoint
        endpoint=b
        total+=b-a
        leaves+=1
        maxdepth=max(maxdepth,depth)
        min_derivative=derivative if min_derivative is None else min(min_derivative,derivative)
        if mode=='quantitative_recovery':
            recovery_leaves+=1
            v_cells+=len(V_CUTS)-1
            recovery_s_left=a if recovery_s_left is None else min(recovery_s_left,a)
            recovery_s_right=b if recovery_s_right is None else max(recovery_s_right,b)
            minimum_raw=raw if minimum_raw is None else min(minimum_raw,raw)
        if minimum is None or bound<minimum[0]:
            minimum=(bound,a,b,depth,mode)
    assert endpoint==SC and total==SC
    assert tested==2*leaves-1
    assert recovery_leaves>0 and minimum_raw<0
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert large_e>FLOOR and large_s>FLOOR
    ws,wv,wlo,whi,wplus=scalar_obstruction()
    bound,a,b,depth,mode=minimum
    assert bound>FLOOR>TARGET
    print(json.dumps({
        'status':'PASS',
        'native_read_pin':'f35644650a084ed01a13b35c26cb9f38f746c941',
        'theory_read_pin':'63d3912fdac06a5dee8b3cb725a20c0fa95349ff',
        'root_odds':[2,16],
        'closed_q_interval':[str(Q0),str(Q1)],
        'small_s_interval':['0',str(SC)],
        'strict_physical_margin':str(TARGET),
        'all_cell_bounds_exceed':str(FLOOR),
        'accepted_s_cells':leaves,'tested_s_cells':tested,
        'max_s_bisection_depth':maxdepth,
        'recovery_required_s_cells':recovery_leaves,
        'accepted_recovery_v_cells':v_cells,
        'v_partition':[str(v) for v in V_CUTS],
        'recovery_s_hull':[str(recovery_s_left),str(recovery_s_right)],
        'minimum_bound_exact':str(bound),
        'minimum_bound_decimal_display_only':float(bound),
        'minimum_s_cell':[str(a),str(b)],
        'minimum_cell_depth':depth,'minimum_cell_method':mode,
        'lowest_accepted_raw_dual_bound_exact':str(minimum_raw),
        'lowest_accepted_raw_dual_bound_display_only':float(minimum_raw),
        'minimum_cold_bracket_derivative_exact':str(min_derivative),
        'minimum_cold_bracket_derivative_display_only':float(min_derivative),
        'large_energy_lower_bound_exact':str(large_e),
        'inherited_large_s_lower_bound_exact':str(large_s),
        's_partition_total_width_exact':str(total),
        'exponential_upper_bound':str(CEXP),'dual_tilt':str(TILT),
        'scalar_obstruction_s':str(ws),'scalar_obstruction_v':str(wv),
        'scalar_obstruction_bare_lower_exact':str(wlo),
        'scalar_obstruction_bare_upper_exact':str(whi),
        'scalar_obstruction_bare_upper_display_only':float(whi),
        'scalar_obstruction_recovery_corrected_lower_exact':str(wplus),
        'scalar_obstruction_recovery_corrected_lower_display_only':float(wplus),
        'remaining_complete_fiber_gap':['1/10240',str(Q0)],
        'implementation':'one process; three bounded caches of 512; depth-first stack',
        'verification_kind':'analytic proof with exact rational scalar replay; no Lean',
    },indent=2))


if __name__=='__main__':
    main()
```

### 59.6. Remaining energy regimes, complex phases and ranks

For $0<s\le s_c$ and $E>1/3$, use (59.4), $\delta_{16}\ge0$, the nonnegative remainders and $K\le h(s)\le s[1+\log(1/s)]$. The last function increases on this interval, so
$$
\Delta>\frac\theta3-\alpha_+s_c\left[1+U(1/s_c)\right]
>\frac{11}{100000000}>\frac1{10000000}.                            \tag{59.18}
$$
The rational lower bound is approximately $0.12397585749780657$. For $s\ge s_c$, Theorem 45.2 applies because $q\le69/1000<1/5$, and gives
$$
\Delta>(1-\theta)J_r^{\rm gain}+\gamma\frac{256}{1000}
\ge\frac{72}{512125}>\frac{11}{100000000}>\frac1{10000000}.          \tag{59.19}
$$
Here $J_r^{\rm gain}\ge0$ is the physical warm gain for cold occupation pinching from §45, distinct from $J_\sigma$. The replay checks both rational margins. These branches, together with (59.10)--(59.17), cover every feasible $s>0$ and every warm energy. The low-energy branch includes $E=1/3$; both small- and large-$s$ estimates are valid at $s=s_c$.

If $s=0$, positivity implies $\operatorname{supp}\rho\subseteq\mathbb C^2\otimes\operatorname{supp}\sigma$. Thus $K=u=0$ and (59.4) gives $\Delta\ge\delta_{16}(\sigma)=C(0,q)$. The cold formula has $x=0,y=1,\xi=q$ and the first accepted closed cell includes this case because $f(0)=0$.

For $s>0$ the entropy, recovery and signed decomposition statements apply directly on the support of a singular joint density. The proof uses no lower joint spectral bound. Positive powers and $-x\log x$ extend continuously at zero joint eigenvalues. Every cold phase is retained by functional calculus, and the joint eigenframe is never reduced to real matrices or a four-edge form. This proves Theorem 59.1 for ranks $1,2,3,4$.

### 59.7. Combined coverage and remaining boundary

Combining Theorem 59.1 with the complete-fiber results summarized in §58.6 gives strict positivity at these fixed odds and cubic exponent on
$$
\boxed{\qquad
\left[0,\frac1{10240}\right]\ \cup\ \left[\frac{1373}{20000},1\right].
\qquad}                                                           \tag{59.20}
$$
The margin $1/10000000$ is asserted on $[1373/20000,69/1000]$. The stronger margins of §58 and the other inherited intervals retain their scopes; no common margin on the whole union is asserted. The remaining interval without a complete-fiber strict-positive theorem is
$$
\frac1{10240}<q<\frac{1373}{20000}.                               \tag{59.21}
$$
The applicable warm-occupation, cold-spectrum, energy, purity and matched-basis exclusions still constrain hypothetical failures inside this interval. At $q=1/4097$ the Gibbs state $D$ has $\Delta(D)=0$, so a universal strict-positive theorem across that state would be false. The scalar witness (59.11) supplies no physical counterexample. The unrestricted unequal-odds two-mode inequality and Wu's full Conjecture 3.14 remain unresolved. The result here is an analytic proof with an exact rational scalar replay; no new Lean verification is asserted.

## 追加锚（本行以下为增补区）

## 60. Measured relative entropy of the cold recovery experiment

**定理 60.1 (Binary relative-entropy loss under a projective measurement).** Let $\rho$ be any finite-dimensional density matrix, $P_0$ an orthogonal projection, $P_1=I-P_0$, $s=\operatorname{Tr}(\rho P_0)\in(0,1)$, and $b=1-s$. Set $S=\sqrt{\rho}$, $\omega_0=SP_0S/s$, $\omega_1=SP_1S/b$ and $M(X)=(\operatorname{Tr}(P_i X))_{i=0,1}$. With $w=1-\operatorname{Tr}(SP_0SP_1)/(sb)$, the weighted relative entropy lost by measuring the two conditionals is bounded by
$$
\begin{aligned}
&\sum_{i=0}^1 s_i\,[D(\omega_i\Vert\rho)-D(M\omega_i\Vert M\rho)]\\
&\qquad\ge s\,d(s+bw\Vert s+bw^2)+b\,d(s-sw\Vert s-sw^2),
\end{aligned}
$$
where $(s_0,s_1)=(s,b)$ and $d$ is the relative entropy of Bernoulli laws with the displayed probabilities. Each Bernoulli term also bounds the squared Hellinger distance of the same rows with convention $H^2(p,q)=(\sqrt p-\sqrt q)^2+(\sqrt{1-p}-\sqrt{1-q})^2$. For the cold eigenspace measurement in §46 the left-hand side is exactly $H_s(u)-K$. The bound therefore adds a finite, dimension-independent term to the entropy-energy estimate for the physical signed CAR jump.

*Proof.* Both conditionals are supported on $Q=\operatorname{supp}\rho$ and $M(\rho)$ is faithful. Write $A=P_0-sI$ and $D_0=\omega_0-\omega_1=SAS/(sb)$. Since $\operatorname{Tr}\rho P_0=s$, expanding the square gives $\operatorname{Tr}(SASA)/(sb)=w$. In particular $w\ge0$ because this trace is the squared Hilbert–Schmidt norm of $\rho^{1/4}A\rho^{1/4}$. Also $\operatorname{Tr}(SP_0SP_1)=\|P_0SP_1\|_2^2\ge0$, so $w\le1$. The outcome-zero probabilities of the two conditionals are $p_0=s+bw$ and $p_1=s-sw$.

Use Sutter–Berta–Tomamichel Corollary 4.2 and equations (60)–(61) with reference $\rho$ and channel $M$. The relative entropy loss is at least the measured relative entropy from each $\omega_i$ to $\mathcal R M(\omega_i)$, where $\mathcal R$ is the same averaged rotated Petz map for both inputs. On outcome $j$ it prepares $\mathcal U(\omega_j)$ for $\mathcal U(X)=\int\beta_0(t)\rho^{it/2}X\rho^{-it/2}\,dt$. Powers are taken on $Q$. The phases from the classical output cancel because the output probability matrices are diagonal. This calculation includes rank-deficient $\rho$ by restricting to $Q$ and using $QP_iQ$ as the measurement effects there. [Sutter–Berta–Tomamichel v3, Corollary 4.2](https://arxiv.org/html/1604.03023v3#S4.Thmtheorem2)

Set $m=\operatorname{Tr}(P_0\mathcal U(D_0))$. Since $D_0$ has trace zero, this is $\operatorname{Tr}(A\mathcal U(D_0))$. For a single rotation the trace on the support eigenbasis of $\rho$ is
$$
\frac{1}{sb}\sum_{j,k}\sqrt{\lambda_j\lambda_k}\,
 |A_{jk}|^2 e^{\,it(\log\lambda_j-\log\lambda_k)/2}.
$$
Its absolute value is at most the unrotated sum $w$. The average gives $|m|\le w$. Because $\mathcal U(\rho)=\rho$ and the two conditionals differ by $D_0$, the recovered measured rows have probabilities $q_0=s+bwm$ and $q_1=s-swm$. Hence
$$
q_0\le s+bw^2\le p_0,\qquad p_1\le s-sw^2\le q_1.
$$
For fixed $p$, the derivative of $d(p\Vert q)$ in the interior equals $(q-p)/(q(1-q))$. The two inequalities give the claimed bounds on the measured relative entropies by choosing $M$ in their optimization. For the endpoints, $w=0$ and $w=1$ give zero on the right and ordinary data processing proves the bound. Finally $d(p\Vert q)\ge -2\log(\sqrt{pq}+\sqrt{(1-p)(1-q)})\ge H^2(p,q)$ by Jensen's inequality and $-\log x\ge1-x$. The identification of the weighted loss with $H_s(u)-K$ uses the purification calculation in Theorem 46.1. [Wu v1 (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 61. Rare conditional discrimination and the reverse experiment

**定理 61.1 (Exact reverse deficiency on a signed CAR state family).** For each $0<s,w<1$, take warm-first occupation order and put
$$
b=1-s,\qquad t=s(1-w),\qquad
\ell=\frac{sw}{b+sw},\qquad
a=\ell/s,\qquad
|\psi\rangle=\sqrt t\,|00\rangle+\sqrt{1-t}\,|11\rangle.
$$
Let $\rho=(1-\ell)|\psi\rangle\langle\psi|+\ell |10\rangle\langle 10|$, and take $P_0=I\otimes|0\rangle\langle0|$. This is a trace-one PSD CAR state and its cold marginal is $\operatorname{diag}(s,1-s)$. It uses the physical occupation basis and belongs to the same normalized density domain as §59. Let $\omega_0,\omega_1$ be the two purification conditionals of §52. In the support basis $(\psi,10)$ they have probabilities $a$ and $0$ of the second vector. Their cold-measurement distributions have probabilities $p_0=s+bw$ and $p_1=t$ of outcome zero. The minimax reverse deficiency, in half trace norm, from these two cold-measurement distributions to the two conditional states equals
$$
\inf_{\mathcal D}\max_{i=0,1}\tfrac12\|\mathcal D(M\omega_i)-\omega_i\|_1
=\frac{a t}{p_0+t}.
$$
If $w\to0$, $s/w\to0$ and $Nw\to\tau<\infty$, the equal-prior error for distinguishing the two original conditionals and for distinguishing their cold measurement laws each tend to $e^{-\tau}/2$ on $N$ copies. The equal-prior error for the two canonically Petz-recovered conditionals tends to $1/2$. The unrestricted reverse deficiency on $N$ copies tends to zero. These statements use the same measurement and reference for both labels.

*Proof.* Since $1-t=b+sw$ and $(1-\ell)t+\ell=s$, the cold marginal has the stated diagonal. The off-diagonal entry vanishes under the warm trace. The compression of $P_0$ to the support is $\operatorname{diag}(t,1)$ because $\langle 10|P_0|\psi\rangle=0$. Thus $S P_i S/s_i$ has the stated diagonal laws and commutes with $\rho$. In particular $M\omega_0$ has zero-outcome probability $t+(1-t)a=t+w=p_0$. The variable $w$ equals the difference between the two measured rows, as in §52. All modular rotations act trivially on the conditionals.

Measurement onto the support flag $|10\rangle$ contracts trace distance to the two targets. Conversely, preparing the orthogonal states $\psi$ and $10$ realizes any decoded flag law with equality in this distance. Therefore a decoder reduces to two flag emission probabilities $x,y\in[0,1]$ from the rare and common outcomes. With error at most $e$, its flag probability under label 1 is $c_1=tx+(1-t)y\le e$. Under label 0 it is $c_0=p_0x+(1-p_0)y\le(p_0/t)c_1$, since $t<p_0$. The target probability $a$ requires $a-e\le c_0$, giving $e\ge at/(p_0+t)$. Prepare the flag with probability $x=a/(p_0+t)$ on a rare outcome and zero otherwise. The parameters are legal since $p_0\ge a$ by $p_0=t+(1-t)a$. The two errors then equal $at/(p_0+t)$.

The original conditional pair can be measured in the support basis. Its half trace distance on $N$ copies is exactly $1-(1-a)^N$, as the label-1 flag count is always zero and the diagonal laws commute. Here $a/w\to1$, so the distance tends to $1-e^{-\tau}$. On the measured experiment, $p_0/w\to1$, $Np_1\to0$. Its half trace distance differs from $1-(1-p_0)^N$ by at most $Np_1$ by the triangle inequality and coupling to the point mass with no rare outcomes. The same limit follows. The support-basis flag probabilities after canonical Petz are $a p_i$, since that decoder prepares $\omega_j$ from measuring $j$. Both $N a p_i\to0$. Their distance tends to zero by the same coupling with the no-flag point mass. Equal-prior risk is half of one minus the respective distances. Finally, using the minimizing one-copy decoder independently bounds each reconstructed $N$-copy error by $N at/(p_0+t)\le Nt\to0$.

The same physical family attains $m=w$ in the measured recovery calculation because its conditional states commute with the reference. For the rare row, as $w\to0$ with $s/w\to0$, $p_0/w\to1$ and $(s+bw^2)/w\to0$. Its squared Bernoulli Hellinger distance divided by $w$ tends to one. The contribution from the common coordinate is $O(w^2)$, by rationalizing the difference of square roots. Thus the rare conditional term alone has scale $sw$ along actual densities. The equality concerns the contraction of the measured row under universal recovery. The full quantum relative-entropy loss is bounded below by it.

**推论 61.2 (Matching logarithmic entropy loss).** On the physical family of Theorem 61.1, as $w\downarrow0$ and $s/w^2\to0$,
$$
\frac{H_s(u)-K}{sw\log(1/w)}\longrightarrow1 .
$$
The same limit holds for the lower bound of Theorem 60.1 divided by this scale.

*Proof.* In Theorem 60.1 the first Bernoulli row has $p_0\sim w$ and $s+bw^2\sim w^2$. Its complementary log term is $O(w)$, and so its relative entropy is $(1+o(1))w\log(1/w)$. The second row has relative entropy $O(sw^2)$ by $d(p\Vert q)\le (p-q)^2/[q(1-q)]$, obtained from $\log x\le x-1$. This proves the lower limit. In the eigenbasis $(\psi,10)$ the quantum information of the original conditional experiment is
$$
\chi=h(sa)-s h(a)=sa\log(1/s)+O(sa^2),
$$
using $h(x)=x\log(1/x)+x+O(x^2)$. The classical information after $M$ is $s\,d(p_0\Vert s)+b\,d(t\Vert s)=s p_0\log(p_0/s)+O(sw)$, by the complementary-log estimate and the same relative entropy upper bound. Subtract, using $0\le p_0-a=(1-a)t\le s$. The term of size at most $s^2\log(1/s)$ is $o(sw\log(1/w))$ because $s\le w^2$ eventually and $x\log(1/x)$ increases for $x<1/e$. The remaining term is $s p_0\log(1/p_0)\sim sw\log(1/w)$, which gives the upper limit.

## 62. A lower occupation window from measured relative entropy

**定理 62.1 (Full complex PSD occupation fibers at root odds $(2,16)$).** In the physical normalization of §59, every complex trace-one PSD density $\rho$ with
$$
683/10000\le q\le1373/20000
$$
has signed cubic deficit $\Delta(\rho)>10^{-7}$. This includes all feasible marginal spectra, all warm energies, all complex eigenframes and ranks 1 through 4. For every nonzero PSD observable $X$, put $Y=D^{1/6}XD^{1/6}$ and $T=\operatorname{Tr}Y^3$. If $Y^3/T$ is in the stated occupation range, the homogeneous deficit of Wu (3.54) at the coefficient (3.55) exceeds $T/10^7$. Conversely, every $\rho$ in the theorem is realized by $X=D^{-1/6}\rho^{1/3}D^{-1/6}$. [Wu v1 (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

*Proof.* Take $s=\lambda_{\min}(\operatorname{Tr}_{\rm warm}\rho)$, $E=E_2(\rho)$, $v=u/[s(1-s)]$ for $s>0$, and retain the physical jumps $e\otimes I$ and $Z\otimes e$ of §59. For $s\ge23/1000$ Theorem 45.2 gives $\Delta>\gamma\,256/1000$ with $\gamma=9/(4\cdot4097)$. For $s<23/1000$ and $E>1/3$, use the signed decomposition in §59.2, $\delta_{16}\ge0$ and $K\le h(s)$ as in §59.6. Its floor $\theta/3-\alpha h(23/1000)$ exceeds $10^{-7}$. The remaining regime has $E\le1/3$. Write $B_{\mathrm{KL}}(s,v)$ for the weighted binary relative entropy on the right of Theorem 60.1 with $w=1-v$ and $B_{\mathrm H}(s,v)$ for the weighted squared Hellinger distance. Then
$$
\Delta \ge C(s,q)+F_0(s,v)+\alpha
 \max\{s(1-s)v^2(1-v)^2,B_{\mathrm H}(s,v),B_{\mathrm{KL}}(s,v)\},
$$
where $C,F_0$ are the exact cold and warm scalar terms of §59.3 and $E\ge2u$ by Theorem 46.1. At $s=0$ the marginal support is one-dimensional, $u=K=0$, and the bound reduces to $C(0,q)$. The cold contribution has the same two directed mixed traces as in §59.3. The trace reductions apply on PSD matrices by continuity of positive powers.

The rational replay below uses the §59.4 bound for $C$ on each closed $s$-interval $[a,b]$. It verifies positivity of the two mixed-trace derivatives at the right occupation endpoint and of the cold bracket derivative at the left. These signs justify evaluating the cold floor at $q=683/10000$ throughout the interval. For $F_0$ the replay first tests the tilted entropy dual of §59.4. If that floor is insufficient, each $v$-tile $[l,r]$ uses the two entropy tangents of §59.4. The resulting function is affine in $v$ and concave in $s$ because the checked linear entropy coefficient is at least $-4$. Its four corners give the warm floor on the tile. The additional recovery terms are bounded on the entire tile.

In detail, put $p_0=1-(1-s)v$, $q_0=1-(1-s)v(2-v)$, $p_1=sv$ and $q_1=sv(2-v)$ for the probabilities in Theorem 60.1. For the KL term set
$$
p_{0,-}=1-(1-a)r,\quad q_{0,+}=1-(1-b)l(2-l),\qquad
p_{1,+}=br,\quad q_{1,-}=al(2-l).
$$
For $0<q_{0,+}<p_{0,-}<1$, $d(p_{0,-}\Vert q_{0,+})$ bounds the first row below. For $0<p_{1,+}<q_{1,-}<1$, $d(p_{1,+}\Vert q_{1,-})$ bounds the second row below. Indeed the $p$-derivative has sign $p-q$, while the $q$-derivative has sign $q-p$. The comparison points preserve the ordering along each coordinate. Use zero when either strict ordering fails. Multiply the first and second row floors by $a$ and $1-b$ respectively. The log bounds in the replay enclose $d$ from below with rational endpoints.

For the Hellinger term use $(\sqrt x-\sqrt y)^2=(x-y)^2/(x+y+2\sqrt{xy})$. The contributions of outcome zero from row 0 and outcome one from row 1 have numerators, with row probabilities included, of $s(1-s)^2g(v)$ and $s^2(1-s)g(v)$ where $g(v)=v^2(1-v)^2$. The denominators are bounded above at $(b,l)$ and $(a,l)$ respectively because both summand probabilities are monotone in each coordinate in the indicated directions. The other two contributions sum to
$$
\frac{2s(1-s)v(1-v)^2}{(1+\sqrt{2-v})^2}.
$$
The polynomials $g(v)$ and $v(1-v)^2$ attain their interval minima at an endpoint. The square roots in all denominators are rounded upward. In particular the recovery lower bound applies between tile endpoints as well as at them. Keeping the maximum with the bound from §52.1 preserves validity.

The replay checks that the accepted closed $s$-cells cover $[0,23/1000]$, and in each cell needing a coherence subdivision the accepted closed $v$-tiles cover $[0,1]$. Every accepted bound exceeds $11/10^8$. At the rational test point $q=683/10000$, $s=603/500000$, $v=979/1000$, the exact scalar relaxation using the better of the §52.1 penalty and the Hellinger penalty is below $-10^{-6}$. The relative entropy term raises its certified floor above $5\cdot 10^{-6}$. This test distinguishes the two scalar inequalities. The physical conclusion follows separately from the complete interval certificate and the large-$s$ and large-$E$ bounds.

### 62.1. Exact rational replay

All admissions use fractions. Floating point occurs only when displaying bounds after acceptance. Standard Python 3.12 suffices.

The replay accepted 493 spectrum cells and 6348 coherence cells in the spectra that required coherence subdivision.

```python
"""Exact continuum certificate for the signed Wu cubic CAR deficit.

Python >=3.12; standard library only. No network, subprocess, or file writes.
All admission comparisons are rational. Floats occur only in JSON displays.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys

assert sys.version_info >= (3, 12)
Q0, Q1 = Q(683, 10000), Q(1373, 20000)
SC = Q(23, 1000)
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS = [Q(0), Q(94,100), Q(97,100), Q(975,1000),
          Q(98,100), Q(985,1000), Q(99,100), Q(993,1000), Q(995,1000), Q(997,1000), Q(1)]


def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def scalar_obstruction():
    """Exact scalar witness, not a claimed realizing physical density."""
    s,v=Q(603,500000),Q(979,1000)
    u=s*(1-s)*v
    xi=(Q0-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3 <= s <= xu**3 and yl**3 <= 1-s <= yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*Q0+256*(Q0-m1u)+16*(Q0-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*Q0+256*(Q0-m1l)+16*(Q0-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    old=s*(1-s)*v*v*(1-v)*(1-v)
    old_lo,old_hi=bare_lo+AL*old,bare_hi+AU*old
    new_lo=bare_lo+AL*max(old,hellinger_tile(s,s,v,v),kl_tile(s,s,v,v))
    assert bare_lo <= bare_hi
    def h_upper(p,q):
        def term(x,y):
            root_floor = max(Q(0),sqrt_up(x*y)-Q(1,SCALE))
            return (x-y)**2/(x+y+2*root_floor)
        return term(p,q)+term(1-p,1-q)
    w=1-v
    hh=s*h_upper(s+(1-s)*w,s+(1-s)*w*w)+(1-s)*h_upper(s-s*w,s-s*w*w)
    without_kl_hi=bare_hi+AU*max(old,hh)
    assert old_lo <= old_hi < -Q(1,1_000_000)
    assert without_kl_hi < -Q(1,1_000_000)
    assert new_lo > Q(5,1_000_000)
    return s,v,old_lo,old_hi,new_lo,without_kl_hi


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    return min(corners)+recovery,recovery


def coherence_cover(a,b,cold):
    """Certify all v, bisecting only unresolved closed coherence tiles."""
    todo=[(l,r,0) for l,r in zip(V_CUTS,V_CUTS[1:])]
    # Visit the difficult region first, to reject overly wide s cells promptly.
    todo.sort(key=lambda x: -abs((x[0]+x[1])/2-Q(994,1000)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        tested+=1
        correction,_=recovery_correction_lower(a,b,l,r)
        value=cold+correction
        if value>FLOOR:
            accepted.append((l,r,value,depth))
        elif depth<4:
            m=(l+r)/2
            todo.extend([(m,r,depth+1),(l,m,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_ in accepted:
        assert l==end
        end=r
    assert end==1 and sum((r-l for l,r,_,_ in accepted),Q(0))==1
    return (min(x[2] for x in accepted),len(accepted),
            max(x[3] for x in accepted)),tested


def main():
    assert CEXP.numerator**765 * 2**3976 > CEXP.denominator**765
    assert 2*THETA/Q(255,1456) == Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA == 272-LAMBDA
    assert 0<CEXP*TILT<1 and 1<TILT
    assert CEXP*TILT+(1-CEXP*TILT)*SC < Q(1,16)
    assert L2>Q(1,2)
    assert FLOOR>TARGET
    assert Q0< Q1 and SC<Q0
    stack=[(Q(0),SC,0)]
    endpoint,total=Q(0),Q(0)
    leaves,tested,recovery_leaves,v_cells,maxdepth=0,0,0,0,0
    v_tested,v_maxdepth=0,0
    minimum=None
    min_derivative=None
    minimum_raw=None
    recovery_s_left,recovery_s_right=None,None
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        mode='tilted_dual'
        bound=raw
        count=0
        if bound<=FLOOR and a>0 and depth>=14:
            cover,nt=coherence_cover(a,b,cold)
            v_tested+=nt
            if cover is not None:
                value,count,vd=cover
                bound=max(raw,value)
                v_maxdepth=max(v_maxdepth,vd)
                mode='relative_entropy_and_hellinger'
        if bound<=FLOOR:
            assert depth<32,(str(a),str(b),str(bound))
            m=(a+b)/2
            stack.append((m,b,depth+1))
            stack.append((a,m,depth+1))
            continue
        assert a==endpoint
        endpoint=b
        total+=b-a
        leaves+=1
        maxdepth=max(maxdepth,depth)
        min_derivative=derivative if min_derivative is None else min(min_derivative,derivative)
        if mode=='relative_entropy_and_hellinger':
            recovery_leaves+=1
            v_cells+=count
            recovery_s_left=a if recovery_s_left is None else min(recovery_s_left,a)
            recovery_s_right=b if recovery_s_right is None else max(recovery_s_right,b)
            minimum_raw=raw if minimum_raw is None else min(minimum_raw,raw)
        if minimum is None or bound<minimum[0]:
            minimum=(bound,a,b,depth,mode)
    assert endpoint==SC and total==SC
    assert tested==2*leaves-1
    assert recovery_leaves>0 and minimum_raw<0
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert large_e>FLOOR and large_s>FLOOR
    ws,wv,wlo,whi,wplus,without_kl_hi=scalar_obstruction()
    bound,a,b,depth,mode=minimum
    assert bound>FLOOR>TARGET
    print(json.dumps({
        'status':'PASS',
        'native_read_pin':'c3419a1299466dec01f288d46496bb6b50bdb16b',
        'theory_read_pin':'58f6a7962b4e84691eb77a1a29e66e8ff68d09a9',
        'root_odds':[2,16],
        'closed_q_interval':[str(Q0),str(Q1)],
        'small_s_interval':['0',str(SC)],
        'strict_physical_margin':str(TARGET),
        'all_cell_bounds_exceed':str(FLOOR),
        'accepted_s_cells':leaves,'tested_s_cells':tested,
        'max_s_bisection_depth':maxdepth,
        'recovery_required_s_cells':recovery_leaves,
        'accepted_recovery_v_cells':v_cells,
        'tested_recovery_v_cells':v_tested,
        'max_v_bisection_depth':v_maxdepth,
        'v_partition':[str(v) for v in V_CUTS],
        'recovery_s_hull':[str(recovery_s_left),str(recovery_s_right)],
        'minimum_bound_exact':str(bound),
        'minimum_bound_decimal_display_only':float(bound),
        'minimum_s_cell':[str(a),str(b)],
        'minimum_cell_depth':depth,'minimum_cell_method':mode,
        'lowest_accepted_raw_dual_bound_exact':str(minimum_raw),
        'lowest_accepted_raw_dual_bound_display_only':float(minimum_raw),
        'minimum_cold_bracket_derivative_exact':str(min_derivative),
        'minimum_cold_bracket_derivative_display_only':float(min_derivative),
        'large_energy_lower_bound_exact':str(large_e),
        'inherited_large_s_lower_bound_exact':str(large_s),
        's_partition_total_width_exact':str(total),
        'exponential_upper_bound':str(CEXP),'dual_tilt':str(TILT),
        'scalar_obstruction_s':str(ws),'scalar_obstruction_v':str(wv),
        'scalar_obstruction_bare_lower_exact':str(wlo),
        'scalar_obstruction_bare_upper_exact':str(whi),
        'scalar_obstruction_bare_upper_display_only':float(whi),
        'scalar_obstruction_without_kl_upper_exact':str(without_kl_hi),
        'scalar_obstruction_without_kl_upper_display_only':float(without_kl_hi),
        'scalar_obstruction_recovery_corrected_lower_exact':str(wplus),
        'scalar_obstruction_recovery_corrected_lower_display_only':float(wplus),
        'remaining_complete_fiber_gap':['1/10240',str(Q0)],
        'implementation':'one process; three bounded caches of 512; depth-first stack',
        'verification_kind':'analytic proof with exact rational scalar replay; no Lean',
    },indent=2))


if __name__=='__main__':
    main()
```

### 62.2. Combined coverage

At cubic root odds $(2,16)$ the complete-fiber interval remaining after combining §62.1 with §59.7 is $1/10240<q<683/10000$. The broader exponent, temperature and multimode quantifiers of Wu’s conjecture remain open.

## 追加锚（本行以下为增补区）

## 63. Projective recovery kernels and the BKM metric

**定理 63.1 (BKM Gram of the measured recovery kernel).** Let $\rho$ be a finite-dimensional density and let $(P_i)$ be a projective measurement with masses $\pi_i=\operatorname{Tr}\rho P_i>0$. On the support of $\rho$, set $S=\sqrt{\rho}$, $X_i=SP_iS$, $\omega_i=X_i/\pi_i$ and $D=\operatorname{diag}(\pi)$. The universal rotated Petz channel for reference $\rho$ and measurement $M$ prepares $\mathcal U(\omega_i)$ on observing outcome $i$, with $\mathcal U$ as in Theorem 60.1. Define
$$
G_{ij}=\operatorname{Tr}(P_iX_j),\qquad H_{ij}=\operatorname{Tr}(P_i\mathcal U(X_j)).
$$
Then $H_{ij}=\operatorname{Tr}[X_i(D\log_\rho)(X_j)]$, and $0\preceq H\preceq G\preceq D$. With column probability vectors, the actual measurement of $\omega_j$ has law $K e_j$ for $K=GD^{-1}$. Measuring again after universal recovery has law $T e_j$ for $T=HD^{-1}GD^{-1}$. Put $A=D^{-1/2}GD^{-1/2}$, $B=D^{-1/2}HD^{-1/2}$ and $E=\sqrt{\pi}\sqrt{\pi}^{\,T}$. On the orthogonal complement of $\sqrt{\pi}$ the normalized recovered law contracts with coefficient
$$
\|D^{-1/2}TD^{1/2}-E\|=\|(B-E)(A-E)\|\le\beta\alpha\le\alpha^2,\qquad
\alpha=\|A-E\|,\quad\beta=\|B-E\|.
$$
The bound $\alpha^2$ is attained for each $0<\alpha<1$ with any number $m\ge2$ of positive-mass outcomes. For faithful $\rho$, $m\ge2$ and $\alpha<1$, the bound is strict.

*Proof.* The Fourier multiplier on a support eigenbasis with eigenvalues $\lambda_a>0$ is $f(z)=z/\sinh z$ at $z=(\log\lambda_a-\log\lambda_b)/2$, with $f(0)=1$. Indeed for real $z$ and $\beta_0(t)=\pi/[2(\cosh(\pi t)+1)]$, substituting $y=e^{\pi t}$ transforms $\int\beta_0(t)e^{izt}\,dt$ into $\int_0^\infty y^{iz/\pi}(1+y)^{-2}\,dy$. Euler's beta integral and the gamma reflection formula give $f(z)$. The entry weight in $H$ is therefore $\sqrt{\lambda_a\lambda_b}f(z)=\lambda_a\lambda_b(\log\lambda_a-\log\lambda_b)/(\lambda_a-\lambda_b)$. This is the weight from the derivative of the logarithm on $X_i,X_j$, with the continuous diagonal value. The expression is zero on entries involving a zero eigenvalue. [Sutter–Berta–Tomamichel v3, (60)–(61)](https://arxiv.org/html/1604.03023v3#S4.Thmtheorem2)

For real $c_i$, put $F=\sum_i c_iP_i$. The quadratic forms of $H$ and $G$ are sums with coefficients $\sqrt{\lambda_a\lambda_b}f(z)$ and $\sqrt{\lambda_a\lambda_b}$ respectively, both multiplying $|F_{ab}|^2$. This gives $0\preceq H\preceq G$. On the whole Hilbert space, $F^2=\sum_i c_i^2 P_i$ gives $c^T(D-G)c=\|SF-FS\|_2^2/2$. The matrices have nonnegative entries, are symmetric and have row sums $\pi_i$. The recovery channel prepares $\sum_k K_{kj}\mathcal U(\omega_k)$ on the first measurement law of label $j$, giving the stated ordered product. The corresponding normalized matrix is $BA$. The two symmetric factors fix $\sqrt{\pi}$ so, on its orthogonal complement, their product has norm at most $\beta\alpha$. The square of this norm contracts classical $\chi^2$ divergence from $\pi$ after the full measurement and recovery.

For attainment, let $c_i,f_i$ be orthogonal unit vectors on a $2m$-dimensional space. Measure the projections onto their pairwise spans. Set $\psi=\sum_i\sqrt{\pi_i}c_i$ and $\rho=(1-\alpha)|\psi\rangle\langle\psi|+\alpha\sum_i\pi_i|f_i\rangle\langle f_i|$. Then $\omega_i=(1-\alpha)|\psi\rangle\langle\psi|+\alpha|f_i\rangle\langle f_i|$, so the modular rotations fix each conditional and $A=B=E+\alpha(I-E)$. For faithful $\rho$, equality of the two centered top eigenvalues would give a centered unit vector with zero quadratic form for $A-B$. The strict inequality $f(z)<1$ for $z\ne0$ forces the corresponding $F$ to commute with $\rho$. Then $\operatorname{Tr}(P_i S F S)=\operatorname{Tr}(P_i\rho F)=\pi_i c_i$, making that vector a unit eigenvector of $A$ in the centered subspace. This contradicts $\alpha<1$.

**定理 63.2 (Exact sufficiency and decision transfer).** In Theorem 63.1 put $\delta_j=D(\omega_j\Vert\rho)-D(Ke_j\Vert\pi)$. Then
$$
\delta_j\ge D(Ke_j\Vert Te_j).
$$
The weighted loss $\sum_j\pi_j\delta_j$ vanishes exactly when $A^2=A$. In that case the outcome labels split into classes with identical conditional states inside each class and orthogonal states across classes. The measurement identifies the class. For any prior $\nu$ and a decision problem with loss in $[0,1]$, the optimal risk after observing $M$ exceeds the optimal quantum risk by at most $\sqrt{\sum_j\nu_j\delta_j/2}$.

*Proof.* Corollary 4.2 of Sutter–Berta–Tomamichel bounds each loss below by the measured relative entropy to the common recovery output. Choosing $M$ in the measurement supremum proves the displayed inequality. If the weighted loss vanishes, $K=T$, so $BA=A$. The range of $A$ lies in the unit eigenspace of $B$. As $0\preceq B\preceq A\preceq I$, this makes $A$ a projection. Conversely, separate outcomes by connected components of the undirected graph of positive entries of $G$. In a component the eigenspace of eigenvalue one of the stationary reversible kernel has dimension one, by the Dirichlet form. If $A^2=A$, each block thus has rank one. The normalized matrix $A$ is the Hilbert–Schmidt Gram of $\rho^{1/4}P_i\rho^{1/4}/\sqrt{\pi_i}$, so in a component these operators are proportional with the ratios forced by their Gram matrix $\sqrt{\pi_i\pi_j}/\sum_{k\ \text{in component}}\pi_k$. Multiplying on both sides by $\rho^{1/4}$ gives identical $\omega_i$ in the class. For distinct components $\operatorname{Tr}(P_iX_j)=0$ implies orthogonal supports, by positivity and the fact the $P_i$ sum to $I$. Preparing the class state after measurement therefore recovers all conditionals. The recovered reference is their mixture with weights $\pi_j$, and data processing in both directions gives zero loss.

For the risk estimate, let $e_j$ be half the trace distance of $\omega_j$ from its universal recovery output. Optimizing a binary test in the measured relative entropy and applying Pinsker gives $2e_j^2\le\delta_j$. Composing each quantum decision with the common recovery changes the conditional expected bounded loss by at most $e_j$. The prior average is bounded by Cauchy–Schwarz. Every measured decision is already an available quantum decision by composition with $M$. [Sutter–Berta–Tomamichel v3, Corollary 4.2](https://arxiv.org/html/1604.03023v3#S4.Thmtheorem2)

**命题 63.3 (Faithful qutrit with an asymmetric recovered kernel).** With the three coordinate projections, let $\rho=O\operatorname{diag}(1,4,16)O^T/21$ for
$$
O=\frac13
\begin{pmatrix}1&2&2\\2&1&-2\\-2&2&-1\end{pmatrix}.
$$
The state is faithful and $\pi=(3/7,8/21,4/21)$. The two normalized symmetric matrices $A,B$ of Theorem 63.1 have a nonzero commutator, so the recovered law $T$ is nonreversible. Its centered operator norm strictly exceeds its centered spectral radius.

*Proof.* Multiplying the rational matrices and using the logarithmic divided difference in Theorem 63.1 gives
$$
\begin{aligned}
G&=\frac1{1701}\begin{pmatrix}625&100&4\\100&484&64\\4&64&256\end{pmatrix},\\
H&=\frac1{567}\begin{pmatrix}107&92&44\\92&92&32\\44&32&32\end{pmatrix}
+\frac{\log2}{8505}\begin{pmatrix}1984&-1088&-896\\-1088&1216&-128\\-896&-128&1024\end{pmatrix}.
\end{aligned}
$$
The $(1,2)$ entry of $GD^{-1}H-HD^{-1}G$ is $16(105-148\log2)/688905>0$ since $\log2<7/10$. The normalized commutator is obtained by congruence with $D^{-1/2}$. The centered space has dimension two, and the product there is similar to a positive symmetric matrix because $A$ is positive definite. If its Euclidean norm equaled its spectral radius, a real eigenvector at the top eigenvalue would also be a maximizing right singular vector. It would then be an eigenvector of the transpose with the same eigenvalue. Its one-dimensional orthogonal complement would reduce the product, making the product symmetric. The nonzero commutator excludes this.

For a fixed $0<\alpha<1$, the attaining family of Theorem 63.1 also gives a limitation of entropy lower bounds based on contraction alone. Its centered spectra are fixed as $\pi$ tends to a point mass through positive vectors. Yet $D(\omega_j\Vert\rho)=\alpha\log(1/\pi_j)$, so $\sum_j\pi_j\delta_j\le\alpha H(\pi)\to0$. The outcome weights matter in addition to the spectra.

## 追加锚（本行以下为增补区）

## 64. Finite warm energy from separated spectral lines

**定理 64.1 (Finite coherence gain).** In the cubic two-mode normalization of §59 with warm root odds $2$, define $s,u$ as in Theorem 46.1 and $v=u/[s(1-s)]$. For every complex PSD density with $0<s\le1/500$ and $19/20\le v\le1$,
$$
E_2(\rho)\ge (101/50)u .
$$

*Proof.* Use the rare and dominant cold eigenspaces to write $\sqrt\rho=S=\left(\begin{smallmatrix}A&C\\C^\ast&B\end{smallmatrix}\right)$, so $\|C\|_2^2=u$, $\operatorname{Tr}A^2=s-u$ and $\operatorname{Tr}B^2=1-s-u$. Let $L=\sqrt{d_2}=\operatorname{diag}(1,\sqrt8)/3$, $J=e\oplus e$ on the cold blocks and $D_1=\sqrt8SJ-JS$. If $E_2>(21/10)u$ the result holds. Otherwise $E_2\le21/5000$. The square-root estimate of §45.2 gives $\|D_1\|_2^2\le (9/2)E_2$ and squared distance at most $E_2$ from the thermal warm product subspace. Thus $B=tL+F$ where $t=\operatorname{Tr}LB\in[0,1]$, $\operatorname{Tr}LF=0$ and $\|F\|_2<13/200$. Since $\operatorname{Tr}B^2\ge249/250$, $t^2\ge4959/5000$ and $t>199/200$. In particular $B\succeq(4/15)I$. Also $\|A\|_2^2=s-u\le13/125000$, giving $\|A\|<103/10000$ and $\|A\|_2+\|B-L\|_2<81/1000$.

Let $P$ be the projection onto the two largest eigenvalues of $S$, and $Q$ the dominant cold-coordinate projection. By min–max the high spectrum of $S$ is at least $4/15$, while the low spectrum is below $103/10000$. If $\binom{X}{Y}$ is an isometric high eigenframe with eigenvalue matrix $\Lambda$, then $X\Lambda-AX=CY$. The integral $\int_0^\infty e^{tA}CY e^{-t\Lambda}\,dt$ solves this equation and gives $\|X\|\le4\sqrt u$, because the spectral gap in the integral exceeds $1/4$. The principal-angle identity then gives $\|P-Q\|=\|X\|<9/50$.

The marginal is diagonal, so $\operatorname{Tr}((A+B)C)=0$. Hence $m=\operatorname{Tr}LC$ has $|m|\le(81/1000)\sqrt u$. For a projection $Q_0$, write $\operatorname{Off}_{Q_0}(D_1)=Q_0D_1(I-Q_0)+(I-Q_0)D_1Q_0$. Direct multiplication gives
$$
\|\operatorname{Off}_Q(D_1)\|_2^2
=9(|C_{01}|^2+|C_{10}|^2)+2|\sqrt8 C_{00}-C_{11}|^2
=9u+9(|C_{00}|^2+|C_{11}|^2)-18|m|^2 .
$$
Its norm exceeds $(29/10)\sqrt u$. Since the off-diagonal map equals $\bigl(D_1-(2Q_0-I)D_1(2Q_0-I)\bigr)/2$, changing the projection from $Q$ to $P$ changes the norm by at most $2\|P-Q\|\|D_1\|_2$. Here $\|D_1\|_2< (31/10)\sqrt u$ and so $\|\operatorname{Off}_P(D_1)\|_2>(7/4)\sqrt u$.

A directed pair with density eigenvalues $\lambda_i,\lambda_j$ contributes $\frac14|J_{ij}|^2 (x-y)^2(x+y)$ to $E_2$ for $x=2\lambda_i^{1/3}$, $y=\lambda_j^{1/3}$. Its contribution to $\|D_1\|_2^2$ is $|J_{ij}|^2(x^{3/2}-y^{3/2})^2$. For $a=\sqrt x,b=\sqrt y$, the ratio of the two scalar weights before the factor $1/4$, minus $8/9$, is
$$
\frac{(a-b)^2(a^2+4ab+b^2)}{9(a^2+ab+b^2)^2}\ge0.
$$
Across $P$ the ratio of the smaller to the larger eigenvalue of $S$ is below $1/25$. Thus $\min(x,y)/\max(x,y)<1/4$ even with the root odds factor. With $z=\min(a,b)/\max(a,b)<1/2$, $(1+4z+z^2)/(1+z+z^2)^2\ge1$ since the numerator difference is $z(2-2z-2z^2-z^3)\ge0$. The excess ratio on crossing pairs therefore exceeds $1/36$. Zero and resonant weights satisfy the non-strict weighted inequality by continuity. Summing yields
$$
E_2\ge \frac29\|D_1\|_2^2+\frac1{144}\|\operatorname{Off}_P(D_1)\|_2^2
\ge 2u+\frac{49}{2304}u .
$$
For the last inequality use the square-root variables in §§45.2 and 46 and $E_2<1/3$. The first term equals $2(v_{\rm w}+z_{\rm w})\ge2u$. The two-dimensional high subspace exists with the stated separation even for singular densities.

**定理 64.2 (Complete occupation fibers with the finite gain).** At cubic root odds $(2,16)$ each complex trace-one PSD physical CAR density with $271/4000\le q\le683/10000$ has normalized signed deficit greater than $10^{-7}$. All warm energies, all feasible marginal and joint spectra, and arbitrary complex phases are included. In the homogeneous original normalization of Wu (3.54), the same conclusion is a deficit greater than $T/10^7$ for each nonzero PSD observable whose powered density has the stated occupation, with $T$ as in Theorem 62.1. [Wu v1 (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

*Proof.* Use the signed decomposition of §59.2, including the physical cold jump $Z\otimes e$. In the small-$s$, small-energy regime of Theorem 62.1, add $\theta s(1-s)v/50$ to its lower bound whenever $0<s\le1/500$ and $v\ge19/20$, by Theorem 64.1. At $s=0$, $u=0$ and the original scalar bound applies by continuity. For the larger-$s$ or larger-energy regimes use the same bounds from Theorems 45.2 and 62.1, since the new cold occupation range is still in $[0,1/5]$.

The rational proof partitions the closed $s$ interval $[0,23/1000]$, splitting at $1/500$, and partitions the needed $v$ intervals with a cut at $19/20$. On $[a,b]\times[l,r]$ wholly in the gain regime the new term is at least $\theta a(1-a)l/50$. The complementary tiles use the original measured relative entropy, Hellinger, and entropy-dual or tangent floors of §§59 and 62. The cold floor on each tile uses the same exact derivative checks in $q$. The replay checks coverage and the strict margin from rational bounds on 873 closed spectrum cells and 14,456 coherence tiles. At $q=339/5000$, $s=233/200000$, $v=497/500$, the prior exact scalar relaxation is below $-1/125000$ and the new certified lower bound exceeds $1/500000$.

### 64.1. Exact rational replay

Standard-library Python 3.12 suffices. All admissions and coverage checks use rational arithmetic.

```python
"""Exact finite-warm continuum certificate for the signed Wu cubic CAR deficit.

Adapted from ../next-wu-measured-recovery-window-20261204/kl-replay.py;
its rational root/log/cold/dual/recovery primitives are reused.
No runtime dependency on that source; its bytes remain unmodified.

Python >=3.12; standard library only. No network, subprocess, or file writes.
All admission comparisons are rational. Floats occur only in JSON displays.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys
import hashlib
from pathlib import Path
import time
import resource

assert sys.version_info >= (3, 12)
Q0, Q1 = Q(271, 4000), Q(683, 10000)
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS = [Q(0), Q(94,100), V_GAIN, Q(97,100), Q(975,1000),
          Q(98,100), Q(985,1000), Q(99,100), Q(993,1000), Q(995,1000), Q(997,1000), Q(1)]


def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    # Uniform minimum of theta*u/50 on a tile wholly in the gain regime.
    gain = THETA*a*(1-a)*l/50 if b<=S_GAIN and l>=V_GAIN else Q(0)
    return min(corners)+recovery+gain,recovery


def coherence_cover(a,b,cold):
    """Certify all v, bisecting only unresolved closed coherence tiles."""
    todo=[(l,r,0) for l,r in zip(V_CUTS,V_CUTS[1:])]
    # Visit the difficult region first, to reject overly wide s cells promptly.
    todo.sort(key=lambda x: -abs((x[0]+x[1])/2-Q(994,1000)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        assert r<=V_GAIN or l>=V_GAIN
        tested+=1
        correction,_=recovery_correction_lower(a,b,l,r)
        value=cold+correction
        if value>FLOOR:
            accepted.append((l,r,value,depth))
        elif depth<6:
            m=(l+r)/2
            todo.extend([(m,r,depth+1),(l,m,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_ in accepted:
        assert l==end
        end=r
    assert end==1 and sum((r-l for l,r,_,_ in accepted),Q(0))==1
    return (min(x[2] for x in accepted),len(accepted),
            max(x[3] for x in accepted)),tested


def algebra_audit():
    """Exact arithmetic for every finite warm-gain constant and physical CAR."""
    emax=Q(21,10)*S_GAIN
    assert emax==Q(21,5000) < Q(1,3)
    assert emax < Q(13,200)**2
    b2min=1-2*S_GAIN
    t2min=b2min-emax
    assert b2min==Q(249,250) and t2min==Q(4959,5000)
    assert t2min>Q(199,200)**2
    assert Q(199,200)/3-Q(13,200)==Q(4,15)
    amin2=S_GAIN*(1-V_GAIN+S_GAIN*V_GAIN)
    assert amin2==Q(519,5000000) < Q(13,125000) < Q(103,10000)**2
    assert Q(103,10000)+Q(13,200)+Q(1,200) < Q(81,1000)
    gap=Q(4,15)-Q(103,10000)
    assert gap>Q(1,4)
    assert 16*S_GAIN < Q(9,50)**2
    assert 9-18*Q(81,1000)**2 > Q(29,10)**2
    assert Q(189,20)<Q(31,10)**2
    off_floor=Q(29,10)-2*Q(9,50)*Q(31,10)
    assert off_floor==Q(223,125)>Q(7,4)
    assert Q(103,10000)/Q(4,15)<Q(1,25)
    # Cubing 2*(1/25)^(2/3)<1/4 eliminates every irrational.
    assert Q(8,625)<Q(1,64)
    # For 0<=z<=1/2, 2-2z-2z^2-z^3 >=3/8.
    assert 2-2*Q(1,2)-2*Q(1,2)**2-Q(1,2)**3==Q(3,8)>0
    assert Q(1,4)/9==Q(1,36)
    assert Q(1,4)*Q(1,36)==Q(1,144)
    assert Q(1,144)*Q(7,4)**2==Q(49,2304)>Q(1,50)
    assert Q(2)+Q(49,2304)>Q(101,50)

    def poly_mul(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    # 9(1+z)^2(1+z^2)-8(1+z+z^2)^2
    #       = (1-z)^2(1+4z+z^2).
    lhs=[9*x-8*y for x,y in zip(poly_mul([1,2,1],[1,0,1]),
                                       poly_mul([1,1,1],[1,1,1]))]
    assert lhs==poly_mul([1,-2,1],[1,4,1])
    # Difference of numerator and denominator in the second ratio.
    assert [x-y for x,y in zip([1,4,1,0,0],
                               poly_mul([1,1,1],[1,1,1]))]==[0,2,-2,-2,-1]
    # ||Off_Q D||^2 identity: diag coefficients and Re(c00 conj(c11)).
    # m=(c00+sqrt(8)c11)/3; cross coefficients here divide out sqrt(8).
    assert [18-2,18-16,-4]==[16,2,-4]

    jw=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    jc=[[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]]
    ident=[[int(i==j) for j in range(4)] for i in range(4)]
    zero=[[0]*4 for _ in range(4)]
    def mm(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(a): return [list(row) for row in zip(*a)]
    def add(a,b): return [[a[i][j]+b[i][j] for j in range(4)]
                          for i in range(4)]
    for j in (jw,jc):
        assert mm(j,j)==zero
        assert add(mm(j,adj(j)),mm(adj(j),j))==ident
    assert add(mm(jw,jc),mm(jc,jw))==zero
    assert add(mm(jw,adj(jc)),mm(adj(jc),jw))==zero
    d=[Q(1,9*4097),Q(4096,9*4097),Q(8,9*4097),Q(8*4096,9*4097)]
    for jump,t in ((jw,2),(jc,16)):
        for i in range(4):
            for j in range(4):
                if jump[i][j]:
                    assert d[j]==t**3*d[i]
    assert 1-Q(255,1456)/Q(9,28)==THETA
    assert GAMMA==Q(9,4*(1+16**3))
    assert Q(9,4*(1+2**3))==Q(1,4)
    assert Q(8,9)*Q(1,4)==Q(2,9)
    return {'warm_small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(amin2),
            'spectral_gap_lower':str(gap),
            'crossing_off_norm_coefficient_lower':str(off_floor),
            'proved_energy_gain_coefficient':str(Q(49,2304)),
            'used_energy_gain_coefficient':'1/50',
            'signed_CAR_and_Gibbs_ratios':'PASS',
            'directed_scalar_ratio_identity':'PASS'}


def scalar_witness():
    """Enclose prior KL/Hellinger/old relaxation and new one at SAME point."""
    q,s,v=Q(339,5000),Q(233,200000),Q(497,500)
    assert 0<s<=S_GAIN and V_GAIN<=v<=1
    u=s*(1-s)*v
    xi=(q-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3<=s<=xu**3 and yl**3<=1-s<=yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*q+256*(q-m1u)+16*(q-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*q+256*(q-m1l)+16*(q-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    old=s*(1-s)*v*v*(1-v)**2
    def h_upper(p,q):
        def term(x,y):
            root_floor=max(Q(0),sqrt_up(x*y)-Q(1,SCALE))
            assert root_floor**2<=x*y
            return (x-y)**2/(x+y+2*root_floor)
        return term(p,q)+term(1-p,1-q)
    def kl_upper(p,q):
        assert 0<p<1 and 0<q<1
        return p*logs(p/q)[1]+(1-p)*logs((1-p)/(1-q))[1]
    p0,q0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,q1=s*v,s*v*(2-v)
    hhi=s*h_upper(p0,q0)+(1-s)*h_upper(p1,q1)
    khi=s*kl_upper(p0,q0)+(1-s)*kl_upper(p1,q1)
    rlo=max(old,hellinger_tile(s,s,v,v),kl_tile(s,s,v,v))
    rhi=max(old,hhi,khi)
    assert 0<=rlo<=rhi
    prior_lo,prior_hi=bare_lo+AL*rlo,bare_hi+AU*rhi
    gain=THETA*u/50
    new_lo,new_hi=prior_lo+gain,prior_hi+gain
    assert prior_lo<=prior_hi < -Q(8,1_000_000)
    assert Q(2,1_000_000)<new_lo<=new_hi
    return {'q':str(q),'s':str(s),'v':str(v),'u':str(u),
            'meaning':'scalar relaxations; no physical state asserted to realize all parameters',
            'prior_relaxation':'C+2*theta*u+alpha*(h-H+max(Rold,RH,RKL))',
            'prior_lower_exact':str(prior_lo),'prior_upper_exact':str(prior_hi),
            'prior_upper_display_only':float(prior_hi),
            'exact_added_gain':str(gain),
            'new_lower_exact':str(new_lo),'new_upper_exact':str(new_hi),
            'new_lower_display_only':float(new_lo),
            'prior_upper_less_than':'-1/125000','new_lower_greater_than':'1/500000'}


def main():
    started=time.monotonic()
    audit=algebra_audit()
    assert CEXP.numerator**765 * 2**3976 > CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert S_GAIN<SC<Q0<Q1<Q(1,5)
    assert V_GAIN in V_CUTS
    # Exact root cuts: no s leaf can straddle the finite-gain boundary.
    stack=[(S_GAIN,SC,0),(Q(0),S_GAIN,0)]
    endpoint,total=Q(0),Q(0)
    leaves,tested,recovery_leaves,v_cells,maxdepth=0,0,0,0,0
    v_tested,v_maxdepth=0,0
    minimum=min_derivative=minimum_raw=None
    recovery_s_left=recovery_s_right=None
    s_gain_cut_seen=False
    gain_tiles=0
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        assert b<=S_GAIN or a>=S_GAIN
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        mode='tilted_dual'
        bound=raw
        count=0
        if bound<=FLOOR and a>0 and b-a<=S_WIDTH:
            cover,nt=coherence_cover(a,b,cold)
            v_tested+=nt
            if cover is not None:
                value,count,vd=cover
                bound=max(raw,value)
                v_maxdepth=max(v_maxdepth,vd)
                mode='measured_recovery_and_finite_warm_gain'
        if bound<=FLOOR:
            assert depth<32,(str(a),str(b),str(bound))
            m=(a+b)/2
            stack.extend([(m,b,depth+1),(a,m,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        total+=b-a
        leaves+=1
        maxdepth=max(maxdepth,depth)
        s_gain_cut_seen=s_gain_cut_seen or b==S_GAIN
        min_derivative=derivative if min_derivative is None else min(min_derivative,derivative)
        if mode!='tilted_dual':
            recovery_leaves+=1
            v_cells+=count
            if b<=S_GAIN:
                gain_tiles+=1  # s strips whose accepted cover includes gain tiles.
            recovery_s_left=a if recovery_s_left is None else min(recovery_s_left,a)
            recovery_s_right=b if recovery_s_right is None else max(recovery_s_right,b)
            minimum_raw=raw if minimum_raw is None else min(minimum_raw,raw)
        if minimum is None or bound<minimum[0]:
            minimum=(bound,a,b,depth,mode)
    assert endpoint==SC and total==SC and s_gain_cut_seen
    assert tested==2*leaves-2
    assert recovery_leaves>0 and minimum_raw<0 and gain_tiles>0
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert large_e>FLOOR and large_s>FLOOR
    witness=scalar_witness()
    bound,a,b,depth,mode=minimum
    assert bound>FLOOR>TARGET
    result={
        'status':'PASS',
        'verification_kind':'analytic physical proof plus exact rational continuum replay; no Lean',
        'native_read_pin':'c3419a1299466dec01f288d46496bb6b50bdb16b',
        'theory_read_pin':'58f6a7962b4e84691eb77a1a29e66e8ff68d09a9',
        'reused_kl_replay_sha256':'a78bfd3ea07b2662a8f1f48da0d0e4e8046f49f43a52c0be41aaeca60a70e7e8',
        'reused_occupation_proof_sha256':'d1756e2dc0f09d11a0fc43fc940ab3f62cc7eaebaab2c994685227abf5bff81f',
        'warm_bound_source_sha256':'adb25c38ad480eacb046639cf7b47a245ab35db3eb24b68392a4bdb3539e06b1',
        'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'root_odds':[2,16],
        'closed_q_interval':[str(Q0),str(Q1)],
        'small_s_interval':['0',str(SC)],
        'gain_closed_s_interval':['0',str(S_GAIN)],
        'gain_closed_v_interval':[str(V_GAIN),'1'],
        'physical_gain_lemma_s_endpoint_zero':'u=0; lemma used for positive s only',
        'strict_physical_margin':str(TARGET),
        'all_cell_bounds_exceed':str(FLOOR),
        'accepted_s_cells':leaves,'tested_s_cells':tested,
        'initial_s_roots':[['0',str(S_GAIN)],[str(S_GAIN),str(SC)]],
        'max_s_bisection_depth_within_root':maxdepth,
        'recovery_required_s_cells':recovery_leaves,
        'gain_using_s_strips':gain_tiles,
        'accepted_recovery_v_cells':v_cells,'tested_recovery_v_cells':v_tested,
        'max_v_bisection_depth':v_maxdepth,
        'v_partition':[str(v) for v in V_CUTS],
        'dual_only_v_partition':['0',str(V_GAIN),'1'],
        'recovery_s_hull':[str(recovery_s_left),str(recovery_s_right)],
        'minimum_bound_exact':str(bound),'minimum_bound_display_only':float(bound),
        'minimum_s_cell':[str(a),str(b)],'minimum_cell_depth':depth,
        'minimum_cell_method':mode,
        'lowest_accepted_raw_dual_bound_exact':str(minimum_raw),
        'lowest_accepted_raw_dual_bound_display_only':float(minimum_raw),
        'minimum_cold_bracket_derivative_exact':str(min_derivative),
        'minimum_cold_bracket_derivative_display_only':float(min_derivative),
        'large_energy_lower_bound_exact':str(large_e),
        'inherited_large_s_lower_bound_exact':str(large_s),
        's_partition_total_width_exact':str(total),
        's_gain_cut_seen':s_gain_cut_seen,
        'finite_warm_constant_audit':audit,
        'scalar_witness':witness,
        'remaining_complete_fiber_gap':['1/10240',str(Q0)],
        'implementation':'one process; three bounded caches of 512; depth-first closed tiles',
        'python_version':sys.version.split()[0],
        'elapsed_seconds_display_only':time.monotonic()-started,
        'maximum_resident_set_size_platform_units':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'resource_platform':sys.platform,
    }
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

### 64.2. Combined coverage

Combining with the earlier complete fibers leaves $1/10240<q<271/4000$ for the unrestricted occupation-fiber analysis at these odds. The Gibbs state lies in this interval and has zero deficit.

## 追加锚（本行以下为增补区）
