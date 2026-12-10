# Wu cubic signed cold spectral transfer, continuation IX — exact field envelopes and a full complex matrix tube

Theory · 10 December 2026

This volume continues §§456–469 of [Continuation VIII](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VIII.md) at pinned Theory commit [`f916bcb64f0cd69e1b091f8dd2797ef0d8f1dfbb`](https://github.com/the-omega-institute/trureturing-source-theories/commit/f916bcb64f0cd69e1b091f8dd2797ef0d8f1dfbb). Section 470 gives an exact finite field envelope, a complex endpoint obstruction, and a quantified two-field region with a full Hermitian matrix neighborhood.

The original model, proposed coefficient and conjecture are due to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), especially Conjecture 3.14 and [Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The supplied primary-source check identifies v1, submitted 24 October 2026. No later-version or external priority claim is made.

The proof uses exact rational identities and certified interval arithmetic.

## 470. Exact physical field envelopes, an endpoint obstruction, and a two-parameter matrix tube

**Navigation and inherited coverage.** The equal-*actual*-odds four-spectrum problem is already covered by [Theorem 33.1 of the rank-two and unequal-temperature volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md): all finite temperatures, every complex positive semidefinite $4\times4$ input, the literal CAR jumps, and scalar-only equality. That result is not claimed anew here. A common cap permits unequal actual odds, which remain the relevant unrestricted target.

The same volume supplies Corollary 34.7’s existential full-matrix near-diagonal strip on each finite cap band, including the tracial endpoint; Theorem 34.3’s explicit neighborhoods of one-distinguished-root spectra; and Theorems 35.4 and 36.1’s repeated-middle-root region and quantified four-root thickenings. The subsequent occupation, marginal, rank, local Gibbs and common-frame sectors retain their stated hypotheses. In particular, [Continuation VIII, §461](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VIII.md#461-a-larger-complete-cold-fiber-and-eight-nested-warm-sectors-at-exact-odds-216) gives occupation exclusions and a conservative remaining outer box at warm and cold root odds $(2,16)$, together with the required faithful four-root localization. §§462–469 add orbit, crossed-amplitude, real-exponent cusp and field sectors. The neighborhood below has cold root odds near $4$; it does not close that fixed-$(2,16)$ window. No assertion is made that every point of the new neighborhood lies outside all earlier sufficient regions.

**Physical normalization.** All traces are ordinary matrix traces, all logarithms are natural, and $0\log0=0$. Use cold-first occupation order $00,01,10,11$, indexed $0,1,2,3$, and the fixed signed CAR jumps

$$
\begin{gathered}
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\\
J_c=E_{02}+E_{13}=e\otimes I,\qquad
J_w=E_{01}-E_{23}=Z\otimes e,\\
Q_j=J_jJ_j^\ast,\qquad N_j=J_j^\ast J_j,\qquad Q_j+N_j=I.
\end{gathered}
\tag{470.1}
$$

In particular, the minus sign in $J_w$ is retained. For root odds $u\ge1$, put

$$
d_u=\frac{\operatorname{diag}(1,u^3)}{1+u^3},
\qquad
\gamma_u=\frac9{4(1+u^3)}.
$$

For any finite common cap $R\ge1$ and actual root odds $u_c,u_w\in[1,R]$, define

$$
\begin{gathered}
D=d_{u_c}\otimes d_{u_w},\qquad G=D^{1/6},
\qquad \beta_{\mathrm{cap}}=3\log R,\\
a=\alpha(R)=
\frac{3(R^2-1)}{4(R^2+R+1)\log R},
\qquad \alpha(1)=\frac12.
\end{gathered}
\tag{470.2}
$$

Every cap used here is this original common cap. In Theorems 470.2 and 470.3 it is attained by the cold mode.

For a positive semidefinite observable $X$, set $M=GXG$ and $T=\operatorname{Tr}M^3$. With $\{A,B\}=AB+BA$, the positive generator and original homogeneous deficit are

$$
\begin{aligned}
K_J(X)&=\frac12\{J^\ast J,X\}-J^\ast XJ,\\
\mathcal L_j
&=\frac2{1+u_j^3}K_{J_j}
+\frac{2u_j^3}{1+u_j^3}K_{J_j^\ast},\\
H_D(M)
&=\operatorname{Tr}(M^3\log M^3)-T\log T
-\operatorname{Tr}(M^3\log D),\\
\Delta_{\mathrm{hom}}(X)
&=\frac98\operatorname{Tr}\!\left(
M^2G(\mathcal L_c+\mathcal L_w)(X)G
\right)-aH_D(M).
\end{aligned}
\tag{470.3}
$$

For $T>0$, write $\rho=M^3/T$. The normalized deficit is exactly

$$
\begin{aligned}
\delta(\rho;u_c,u_w,R)
&=\frac{\Delta_{\mathrm{hom}}(X)}T\\
&=E_{u_c}(\rho;J_c)+E_{u_w}(\rho;J_w)
-aD_{\mathrm{rel}}(\rho\Vert D),\\
D_{\mathrm{rel}}(\rho\Vert D)
&=\operatorname{Tr}(\rho\log\rho)-\operatorname{Tr}(\rho\log D),\\
E_u(\rho;J)
&=\gamma_u\left[
u^3\operatorname{Tr}(\rho Q)+\operatorname{Tr}(\rho N)
-u^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)
-u\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)
\right].
\end{aligned}
\tag{470.4}
$$

This is the directed physical energy of Proposition 2.2 and §460. To see the normalization directly, $GJG^{-1}=u^{-1/2}J$, so

$$
\begin{aligned}
G\mathcal L_j(G^{-1}MG^{-1})G
={}&\frac{\{N,M\}}{1+u^3}
+\frac{u^3\{Q,M\}}{1+u^3}\\
&-\frac{2u}{1+u^3}J^\ast MJ
-\frac{2u^2}{1+u^3}JMJ^\ast.
\end{aligned}
$$

Taking $\frac98\operatorname{Tr}$ against $M^2$ gives (470.4). Equivalently, in an eigenframe of $M$, each directed spectral coefficient is

$$
\gamma_u\left(u^3x^3+y^3-u^2x^2y-uxy^2\right)
=\gamma_u(ux-y)^2(ux+y).
$$

For every trace-one positive semidefinite $\rho$, the observable

$$
X=G^{-1}\rho^{1/3}G^{-1}
$$

realizes that density exactly. Thus varying fields at fixed $\rho$ is an admissible physical family with $X$ transported by the corresponding $G$. It does not hold the original observable $X$ fixed while changing $G$.

**Actual invariants and field separation.** Fix a trace-one positive semidefinite $\rho$. For each literal jump $J_j$, define its actual invariants

$$
q_j=\operatorname{Tr}(\rho Q_j),\qquad
A_j=\operatorname{Tr}(\rho^{2/3}J_j\rho^{1/3}J_j^\ast),\qquad
B_j=\operatorname{Tr}(\rho^{1/3}J_j\rho^{2/3}J_j^\ast).
\tag{470.5}
$$

They are real and satisfy $0\le q_j,A_j,B_j\le1$. The mixed traces are nonnegative because they pair positive semidefinite matrices; Schatten Hölder and $\|J_j\|_{\mathrm{op}}=1$ give their upper bounds. These numbers come from one physical matrix and its actual powers. They are not independently relaxed parameters.

Let $S(\rho)=-\operatorname{Tr}(\rho\log\rho)$. The contribution of one tensor factor to the Gibbs cross-entropy is

$$
-\operatorname{Tr}\!\left(\rho\log(d_u\otimes I)\right)
=3q\log u+\log(1+u^{-3}),
$$

with the tensor placement changed for the second mode. Hence

$$
\begin{aligned}
\delta(\rho;u_c,u_w,R)
&=aS(\rho)+f_c(u_c)+f_w(u_w),\\
f(u)
&=\frac94\frac{qu^3+1-q-Au^2-Bu}{1+u^3}
-a\left[3q\log u+\log(1+u^{-3})\right].
\end{aligned}
\tag{470.6}
$$

The coefficient $a=\alpha(R)$ remains fixed when the actual fields are optimized below that cap. It satisfies $0<a\le1/2$. Indeed, with $z=\log R>0$,

$$
\alpha(R)=\frac{3\sinh z}{2z(1+2\cosh z)},
$$

and comparison of the power-series coefficients gives
$3\sinh z\le z(1+2\cosh z)$. The value at $R=1$ follows by continuity.

**Theorem 470.1 (finite exact physical field envelope).** Fix any trace-one positive semidefinite $\rho$, the jumps (470.1), and a finite common cap $R\ge1$. For either mode, use its actual invariants $(q,A,B)$ from (470.5) and define

$$
\begin{aligned}
P(u)={}&-4aq\,u^6+3Au^5+6Bu^4\\
&+(9-4a)(2q-1)u^3-6Au^2-3Bu+4a(1-q).
\end{aligned}
\tag{470.7}
$$

Then

$$
f'(u)=\frac{3P(u)}{4u(1+u^3)^2}.
\tag{470.8}
$$

On the entire positive axis, $f$ has at most one interior local minimum. Consequently its minimum on $[1,R]$ occurs at $1$, at $R$, or at that unique local minimum if it lies in $(1,R)$. Endpoint ties are permitted.

The minimum of the original normalized deficit over $[1,R]^2$ is

$$
aS(\rho)+\min_{[1,R]}f_c+\min_{[1,R]}f_w,
$$

and is attained among at most nine candidate pairs. If at least one mode must attain the cap, at most five distinct pairs are required:

$$
(R,1),\qquad (R,R),\qquad (R,m_w),\qquad (1,R),\qquad (m_c,R),
\tag{470.9}
$$

where $m_j$ is included only when the corresponding interior local minimum exists in $(1,R)$.

*Proof.* Differentiation of (470.6) gives (470.7)–(470.8). The exact replay also checks this identity symbolically.

Suppose first $0<q<1$. In descending degree, the nonzero coefficient signs of $P$, with zeros omitted, have the pattern

$$
-,\ +,\ +,\ \operatorname{sgn}(2q-1),\ -,\ -,\ +.
$$

Because $A,B\ge0$ and $9-4a>0$, there are at most three sign changes. Descartes’ rule therefore bounds the number of positive roots, counted with multiplicity, by three. Moreover,

$$
P(0)=4a(1-q)>0,
\qquad
\text{the leading coefficient is }-4aq<0.
$$

The derivative starts positive near zero and is negative for sufficiently large $u$. Two distinct local minima would consequently require at least five sign-changing positive roots, in the order maximum, minimum, maximum, minimum, maximum. This contradicts the three-root bound. Roots of even multiplicity do not create a local minimum and still consume the multiplicity budget. The polynomial is not identically zero, so $f$ has no flat interval.

If $q=0$ or $q=1$, positivity of $\rho$ implies that it is supported on one occupation plane. The mixed invariants then vanish: $A=B=0$. For $q=0$,

$$
P(u)=4a-(9-4a)u^3,
$$

and for $q=1$,

$$
P(u)=u^3\bigl[(9-4a)-4au^3\bigr].
$$

Each has only a possible local maximum on $u>0$, so neither produces an additional minimum.

Compactness gives an interval minimizer, and every interior minimizer of this smooth nonconstant function is a local minimum. Separability in (470.6) proves the nine-candidate rectangle reduction. Restriction to the two edges $u_c=R$ and $u_w=R$, with their shared corner counted once, gives (470.9). The case $R=1$ is immediate after identifying duplicate candidates. $\square$

The theorem preserves the actual density and frame data in every rank; it requires neither faithfulness nor spectral simplicity. It does not characterize physical matrices by independently feasible triples $(q,A,B)$, nor does it supply an unqualified numerical decision procedure for arbitrary unrepresented real inputs.

At an attained cold cap, a possible negative state can be transported at fixed $\rho$ to a minimizing warm field. The equal-actual-odds endpoint is nonnegative by Theorem 33.1. Thus the remaining alternatives include the tracial warm endpoint and the unique interior warm minimum. The next theorem shows why the interior alternative cannot be discarded by an endpoint comparison.

**Exact complex center.** For $i<j$, let $V_{ij}(z)$ be the identity outside coordinates $i,j$, with the two-coordinate block

$$
\begin{pmatrix}
c&-\overline z\,s\\
zs&c
\end{pmatrix},
\qquad
c=\frac{399}{401},\qquad s=\frac{40}{401},\qquad |z|=1.
$$

Since $c^2+s^2=1$, these matrices are unitary. Put

$$
\begin{gathered}
U=V_{03}(i)V_{01}(1)V_{13}(1),\\
M_\ast=U\operatorname{diag}(1,2,4,9)U^\ast,\qquad
T_\ast=\operatorname{Tr}M_\ast^3=802,\qquad
\rho_\ast=\frac{M_\ast^3}{802}.
\end{gathered}
\tag{470.10}
$$

The density is faithful, with four distinct eigenvalues

$$
\frac1{802},\qquad \frac8{802},\qquad
\frac{64}{802},\qquad \frac{729}{802}.
$$

It mixes the two parity sectors: with
$\Pi=\operatorname{diag}(1,-1,-1,1)$, its exact parity commutator is nonzero. Its occupation-frame cycle satisfies

$$
\operatorname{Im}\!\left[
(\rho_\ast)_{01}(\rho_\ast)_{13}(\rho_\ast)_{30}
\right]
=
-\frac{744982813410308928000}
{107508728670745863687204001}
\ne0.
\tag{470.11}
$$

The product in (470.11) is invariant under occupation-line rephasing, so no such rephasing makes $\rho_\ast$ real. For a tensor-product density $\sigma\otimes\tau$, the same cycle equals
$\sigma_{00}\tau_{11}|\sigma_{01}|^2|\tau_{01}|^2$, which is real. Thus $\rho_\ast$ is also nonproduct.

The actual invariants are rational, because

$$
\rho_\ast^{\,k/3}=\frac{M_\ast^k}{802^{k/3}},
$$

and the two powers in each mixed trace have total degree three. Exact matrix operations give

$$
\begin{aligned}
q_c&=\frac{97064572493700009}{3334575876486725602},\\
A_c&=\frac{2642467329260179679495870420}
{43111000196969091338568804401},\\
B_c&=\frac{9730115731753545287895168889}
{43111000196969091338568804401},
\end{aligned}
\tag{470.12}
$$

and

$$
\begin{aligned}
q_w&=\frac{300660595429012065}{3334575876486725602},\\
A_w&=\frac{7814994529259653445232397673}
{43111000196969091338568804401},\\
B_w&=\frac{17359161335389099170805361764}
{43111000196969091338568804401}.
\end{aligned}
\tag{470.13}
$$

**Theorem 470.2 (genuinely complex four-spectrum endpoint obstruction).** Fix the density (470.10), cold root odds $u_c=R=4$, and the exact original coefficient

$$
a=\alpha(4)=\frac{15}{28\log4}.
$$

The unique minimizing warm field on $[1,4]$ satisfies

$$
\frac{228578}{100000}<u_\ast<\frac{228579}{100000}.
\tag{470.14}
$$

The same deficit formula obeys the uniform bound

$$
\delta(\rho_\ast;4,u,4)>\frac3{200}
\qquad
\left(1\le u\le\frac{40001}{10000}\right).
\tag{470.15}
$$

For $u>4$, (470.15) is an algebraic extension used for comparison; the physical field family under cap $4$ is $1\le u\le4$. Nevertheless,

$$
\begin{aligned}
\delta(\rho_\ast;4,23/10,4)&<\frac2{125},\\
\delta(\rho_\ast;4,1,4)&>\frac3{10},\\
\delta(\rho_\ast;4,4,4)&>\frac9{250}.
\end{aligned}
\tag{470.16}
$$

Writing $\delta(u)=\delta(\rho_\ast;4,u,4)$, this gives

$$
\min\{\delta(1),\delta(4)\}-\delta(23/10)>\frac1{50}.
\tag{470.17}
$$

At each physical warm field, the original observable is
$X_u=G_u^{-1}M_\ast G_u^{-1}$, and its original homogeneous deficit is $802\delta(u)$.

*Proof.* Substitute the exact warm invariants (470.13) and $a=15/(28\log4)$ into (470.7). Outward Arb evaluation at 192 bits gives the following enclosures. The first bracket endpoint in the receipt is reduced as
$114289/50000=228578/100000$.

| Argument $u$ | Certified enclosure of $P(u)$ |
| --- | --- |
| $0$ | $[1.40637328379913334885538390858158251495607816151696992662\ \pm\ 3.83\times10^{-57}]$ |
| $1$ | $[-4.1788763567523417239276609620121233676055441593810367781\ \pm\ 4.43\times10^{-56}]$ |
| $114289/50000$ | $[-0.000230420452255029008730047920375884036655496902970431\ \pm\ 5.19\times10^{-55}]$ |
| $228579/100000$ | $[0.000124693854656353491851716665768791648670920819465749\ \pm\ 7.18\times10^{-55}]$ |
| $40001/10000$ | $[192.64891162935594409630270835974348260487705727227052673\ \pm\ 7.53\times10^{-54}]$ |
| $16$ | $[-1635008.7163192432290173001383923271975309038419222731443\ \pm\ 3.97\times10^{-50}]$ |

There are three disjoint sign-crossing positive roots: one in $(0,1)$, one in the bracket (470.14), and one in $(40001/10000,16)$. The Descartes bound in Theorem 470.1 exhausts all positive roots and their multiplicities. Therefore no additional critical point is missed, and the middle root, where the derivative changes from negative to positive, is the unique local minimum.

Evaluation of (470.6) on the entire rational bracket (470.14), rather than at an approximate root, gives the receipt enclosure

$$
\delta(\rho_\ast;4,u_\ast,4)
\in[0.01581\ \pm\ 6.43\times10^{-6}].
\tag{470.18}
$$

Its lower endpoint exceeds $3/200$. The endpoint values at $1$ and $40001/10000$ also exceed $3/200$. The exact candidate envelope therefore proves (470.15).

For completeness, the executed replay records the following outward enclosures for the remaining comparisons.

| Warm field $u$ | Certified enclosure of $\delta(\rho_\ast;4,u,4)$ |
| --- | --- |
| $1$ | $[0.31280648035673805652995166900924690186576619574819203945\ \pm\ 5.48\times10^{-57}]$ |
| $4$ | $[0.036786497666192906421526863822739054689000923845975852476\ \pm\ 9.62\times10^{-58}]$ |
| $23/10$ | $[0.01582049381698649656949862667127596767230877937217610662\ \pm\ 2.42\times10^{-57}]$ |
| $40001/10000$ | $[0.03678735250875441298383083268550459841950585216388967736\ \pm\ 6.02\times10^{-57}]$ |

These establish the strict rational comparisons (470.16). Since both endpoint values exceed $9/250$, while the value at $23/10$ is below $2/125$,

$$
\min\{\delta(1),\delta(4)\}-\delta(23/10)
>
\frac9{250}-\frac2{125}
=\frac1{50}.
$$

The observable and homogeneous scaling follow from (470.3)–(470.4) with root $M_\ast$. $\square$

This disproves the specific endpoint-only comparison

$$
\delta(u)\ge\min\{\delta(1),\delta(R)\}
$$

at fixed physical density and attained cold cap. Its witness is faithful, four-spectrum, nonproduct, parity-mixing, and genuinely complex in the rephasing-invariant sense (470.11). The literal signed jumps and actual matrix powers are used throughout. The entire physical path has strictly positive original deficit by (470.15), so the example is not a counterexample to Wu’s inequality.

**Theorem 470.3 (two-field region with a full complex matrix tube).** Let

$$
\frac{39999}{10000}\le R\le\frac{40001}{10000},
\qquad 1\le u\le R.
\tag{470.19}
$$

Use actual root odds $(u_c,u_w)=(R,u)$, common cap $\beta_{\mathrm{cap}}=3\log R$, and the original coefficient $\alpha(R)$. For every Hermitian $M\in M_4(\mathbb C)$ satisfying

$$
\|M-M_\ast\|_{\mathrm{op}}\le\frac1{100000},
\tag{470.20}
$$

with no further restriction on its complex entries, put

$$
D=d_R\otimes d_u,\qquad
X=D^{-1/6}MD^{-1/6}.
$$

Then $M$ and $X$ are positive definite, $M$ has four distinct eigenvalues, and

$$
\Delta_{\mathrm{hom}}(X)>\frac{26919}{2500}>10,
\qquad
\operatorname{Tr}M^3\le\frac{200503}{250}<803,
\qquad
\frac{\Delta_{\mathrm{hom}}(X)}{\operatorname{Tr}M^3}>\frac1{100}.
\tag{470.21}
$$

The hypotheses describe a closed region in two independently variable physical fields together with a full $16$-real-dimensional Hermitian matrix ball. They allow simultaneous perturbations of the eigenvalues and the complex eigenframe.

*Proof.* First control the field variation while keeping $\rho_\ast$ fixed. We use the larger comparison domain

$$
3\le R\le5,\qquad 1\le u\le5.
$$

For the cold mode, direct differentiation of (470.4), with its actual invariants fixed, gives

$$
\frac{dE_R}{dR}
=
\frac94
\frac{
3R^2(2q-1)+A(R^4-2R)+B(2R^3-1)
}{
(1+R^3)^2
}.
\tag{470.22}
$$

Using $0\le q,A,B\le1$ and $R\ge3$,

$$
\left|\frac{dE_R}{dR}\right|
\le
\frac94\left[
\frac3{R^4}+\frac1{R^2}+\frac2{R^5}
+\frac2{R^3}+\frac1{R^6}
\right]
<1.
\tag{470.23}
$$

The last inequality follows by replacing $R$ by $3$ in the positive decreasing terms; that rational comparison is checked by the replay.

Set

$$
h(R)=\frac{R^2-1}{R^2+R+1}.
$$

Then

$$
h'(R)=\frac{R^2+4R+1}{(R^2+R+1)^2}\le\frac3{R^2}.
$$

Because $\log R>1$ for $R\ge3$ and $0<h(R)<1$,

$$
|\alpha'(R)|
\le
\frac34\left[
\frac3{R^2\log R}
+\frac1{R(\log R)^2}
\right]
\le\frac12.
\tag{470.24}
$$

On the comparison domain, the smallest eigenvalue of
$D=d_R\otimes d_u$ is at least $1/126^2$. Since $\rho_\ast$ is a density with nonnegative entropy,

$$
0\le D_{\mathrm{rel}}(\rho_\ast\Vert D)
<2\log126<10.
\tag{470.25}
$$

The derivative of its cold Gibbs cross-entropy satisfies

$$
\left|
\frac d{dR}
\left[3q_c\log R+\log(1+R^{-3})\right]
\right|
\le\frac3R\le1.
\tag{470.26}
$$

Combining (470.23)–(470.26), including the variation of the cap coefficient itself, gives

$$
\left|
\partial_R\delta(\rho_\ast;R,u,R)
\right|
<
1+\frac12\,10+\frac12\,1
<12.
\tag{470.27}
$$

For every allowed pair (470.19), Theorem 470.2 applies at cold comparison value $4$, because its enlarged warm interval reaches $40001/10000$. When $u>4$, the intermediate expression with coefficient $\alpha(4)$ is only an algebraic comparison, whose lower bound was proved directly in (470.15). It is not an invocation of Wu’s statement with an actual field above its cap. The final parameters always satisfy $u\le R$.

Since $|R-4|\le1/10000$, integration of (470.27) yields

$$
\delta(\rho_\ast;R,u,R)
>
\frac3{200}-\frac{12}{10000}.
$$

For the unnormalized root $M_\ast$, this becomes

$$
\Delta_{\mathrm{hom}}(M_\ast;R,u)
>
802\left(\frac3{200}-\frac{12}{10000}\right).
\tag{470.28}
$$

Here and below, writing the deficit in $M$-coordinates means evaluation at the original observable $D^{-1/6}MD^{-1/6}$.

Now fix the allowed fields and follow the straight Hermitian segment from $M_\ast$ to $M$. By Weyl’s inequality, every eigenvalue along this segment lies in $[1/2,10]$. Consequently,

$$
\frac12\le\operatorname{Tr}M^3\le4000,
\qquad
\|\log(M^3)\|_{\mathrm{op}}<7,
\qquad
|\log(\operatorname{Tr}M^3)|<9,
\qquad
\|\log D\|_{\mathrm{op}}<10.
\tag{470.29}
$$

The scalar comparisons used here include
$3\log10<7$, $\log4000<9$, and $2\log126<10$; the replay certifies them.

Let $H$ be an arbitrary Hermitian root direction. A trace of a product containing three root factors, with fixed contractions interspersed, has three product-rule terms. Each is bounded using $|\operatorname{Tr}A|\le4\|A\|_{\mathrm{op}}$. Therefore its derivative has absolute value at most

$$
12\cdot10^2\|H\|_{\mathrm{op}}.
\tag{470.30}
$$

In root coordinates the homogeneous energy for one mode is

$$
\begin{aligned}
\mathscr E_t(M;J)=\gamma_t\bigl[
&t^3\operatorname{Tr}(M^3Q)+\operatorname{Tr}(M^3N)\\
&-t^2\operatorname{Tr}(M^2JMJ^\ast)
-t\operatorname{Tr}(MJM^2J^\ast)
\bigr].
\end{aligned}
$$

Its coefficient sum obeys

$$
\gamma_t(t^3+1+t^2+t)\le\frac92
\qquad(t\ge1),
$$

because $t^2+t\le1+t^3$. Thus the derivatives of the two energies together are bounded by

$$
108\cdot10^2\|H\|_{\mathrm{op}}.
\tag{470.31}
$$

For the entropy’s first term, trace spectral differentiation gives

$$
d\,\operatorname{Tr}(M^3\log M^3)[H]
=
\operatorname{Tr}\!\left[
3M^2(\log M^3+I)H
\right].
$$

Its absolute value is at most
$12\cdot10^2(7+1)\|H\|_{\mathrm{op}}$. The derivative of the mass-normalizing term $T\log T$ is bounded by
$12\cdot10^2(9+1)\|H\|_{\mathrm{op}}$. Finally, the full noncommutative product rule for $\operatorname{Tr}(M^3\log D)$ gives the bound
$12\cdot10^2\cdot10\|H\|_{\mathrm{op}}$. No commutation of $H$, $M$, or $\log D$ is used.

Since $\alpha(R)\le1/2$,

$$
\begin{aligned}
|d\Delta_{\mathrm{hom}}(M)[H]|
&\le
\left[
108+\frac12\,12(8+10+10)
\right]10^2\|H\|_{\mathrm{op}}\\
&=27600\|H\|_{\mathrm{op}}.
\end{aligned}
\tag{470.32}
$$

We use the relaxed Lipschitz constant $30000$. Similarly,

$$
|d\,\operatorname{Tr}M^3[H]|
\le1200\|H\|_{\mathrm{op}}.
\tag{470.33}
$$

Integrating along the segment and using (470.20) and (470.28),

$$
\begin{aligned}
\Delta_{\mathrm{hom}}(M;R,u)
&>
802\left(\frac3{200}-\frac{12}{10000}\right)
-\frac{30000}{100000}\\
&=\frac{26919}{2500}>10,
\end{aligned}
$$

while

$$
\operatorname{Tr}M^3
\le802+\frac{1200}{100000}
=\frac{200503}{250}<803.
$$

Hence

$$
\frac{\Delta_{\mathrm{hom}}(X)}{\operatorname{Tr}M^3}
>\frac{10}{803}>\frac1{100}.
$$

Finally, Weyl’s inequality places the four eigenvalues of $M$ within $1/100000$ of $1,2,4,9$, respectively. These intervals are positive and pairwise disjoint. Thus $M$ is positive definite with four distinct eigenvalues, and congruence by $D^{-1/6}$ proves positivity of $X$. $\square$

**Replay and its mathematical role.** The portable implementation is [the §470 replay](../../wu-cubic-field-envelope-470/replay.py), at `docs/develop/wu-cubic-field-envelope-470/replay.py`. With SymPy and python-flint installed, run `python3 -B docs/develop/wu-cubic-field-envelope-470/replay.py` from the repository root. It writes `replay-result.json` beside the script.

The supplied research run executed the complete replay and reported exit status zero. Its arithmetic consists of exact rational SymPy identities and outward Arb evaluation at 192 bits. It constructs the literal signed jumps and rational unitary, checks the CAR identities, computes the actual invariants (470.12)–(470.13), verifies the nonzero complex cycle and parity commutator, and checks (470.8) symbolically. It also reads the energy back independently through the original observable generator, by exact identities, at warm root odds $1$, $23/10$, and $4$.

The replay certifies all polynomial signs and deficit enclosures displayed above, together with the scalar logarithmic comparisons and rational perturbation constants. Its tube receipt records the exact homogeneous lower bound $26919/2500$, mass upper bound $200503/250$, and normalized lower bound $1/100$. Floating-point exploratory values are not acceptance conditions.

The analytic Descartes argument, candidate-envelope reduction and noncommutative derivative estimates prove the continuum statements. The executed arithmetic supplies their finite symbolic and interval obligations; a finite receipt alone does not prove those analytic steps. The delivery checkout produced the same receipt.

**Proof review.** The algebraic and analytic argument received independent ChatGPT Pro review against the arithmetic receipt. The portable replay was separately executed from this delivery checkout.

The literature attribution is `literature-attested` for Wu’s original problem, physical normalization, proposed coefficient, one-mode result, crossing range and tracial case. Theorems 470.1–470.3 are `repo-derived` partial results. Descartes’ rule, Schatten Hölder, Weyl perturbation bounds and trace differentiation retain their classical attribution. No external novelty, Lean/kernel proof, official acceptance or resolution of the original conjecture is asserted.

**Original quantifiers still open.** Theorem 470.1 reduces field minimization for each actual physical density to a finite envelope. It does not prove nonnegativity at the possible interior critical field. Theorem 470.2 shows that endpoint-only comparison cannot supply that missing estimate, and Theorem 470.3 supplies an explicit positive region without relying on an unspecified near-diagonal width.

The unrestricted cubic sign remains open here for arbitrary separated finite actual fields and arbitrary four-spectrum complex physical frames. In particular, this continuation does not settle the remaining fixed warm/cold root-odds $(2,16)$ window.

Wu’s Remark 3.15 asks for (3.54) for **every finite signed-spin system, every exchange-sign choice, every actual odds tuple below the common finite cap, every exponent $1<s<\infty$, and every positive invertible input**. The present results concern only $s=3$ in two CAR modes and leave those unrestricted quantifiers unresolved.

The original Conjecture 3.14 retains the bounded-operator condition $\|A\|<\infty$, all $1<p\le v<\infty$, and the exact time equivalence

$$
\|\Phi_\tau\|_{p\to v}\le1
\quad\Longleftrightarrow\quad
e^{-2\tau}\le\frac{B_p(\beta)}{B_v(\beta)},
\qquad
\beta=\log\|A\|,
$$

where

$$
p'=\frac p{p-1},
\qquad
B_p(\beta)=
\frac{\sinh(\beta/(2p'))}{\sinh(\beta/(2p))},
\qquad
B_p(0)=p-1.
$$

Wu proves the crossing range $p\le2\le v$ and the tracial case. This cubic partial result neither establishes nor refutes the remaining original time equivalence. A further proof must control the actual matrix invariants and entropy at the possible interior field minimum; replacing them by independent transition weights does not supply that missing physical estimate.

## 追加锚（本行以下为增补区）

## 471. The exact field minimum for every real exponent and finite signed system

**Theorem 471.1 (An exact finite field envelope with the original signed jumps).** Fix $p>1$, its conjugate exponent $p'=p/(p-1)$, a finite common cap $\beta_*>0$, and any physical signed-spin system with $m$ modes. Let $R=\exp(\beta_*/p)$. For any fixed embedded density $\rho$, the minimum of the normalized original (3.54) deficit over actual root odds $u_j\in[1,R]$ is attained among at most $3^m$ field tuples. Each coordinate has two endpoints and at most one interior local minimum. If some actual bias must attain the cap, at most $3^m-2^m$ tuples suffice. The tuples retain the same $\rho$ and the original signed jumps. With zero cap the field domain is a singleton.

*Proof.* Write $J_j$ for the literal signed lowering jump, $N_j=J_j^\ast J_j$, $Q_j=J_jJ_j^\ast=I-N_j$, and $D=\bigotimes_j\operatorname{diag}(1,u_j^p)/(1+u_j^p)$. For $G=D^{1/(2p)}$, the signed strings commute with the diagonal $G$, and $GJ_jG^{-1}=u_j^{-1/2}J_j$. Set $M=\rho^{1/p}$ and $X=G^{-1}MG^{-1}$. Thus each $\rho$ at each field is realized by an original observable. The normalization $\operatorname{Tr}M^p=1$ is harmless by homogeneity.

Wu's recursion (3.22)–(3.27) and the forward gauge in Continuation III, Theorem 80.2, identify the positive Wick generator with the sum of $2a_j K_{J_j}+2b_j K_{J_j^\ast}$, where $a_j=1/(1+u_j^p)$, $b_j=u_j^p/(1+u_j^p)$ and $K_J(X)=\{J^\ast J,X\}/2-J^\ast XJ$. The diagonal gauge commutes with $D$. Thus the energy and entropy can both be calculated in that gauge.

The source defines the energy using $(pp'/4)\operatorname{Tr}(M^{p-1}G L(X)G)$. The normalized trace of $M^{p-1}G K_{J_j}(X)G$ is $1-q-uB$, because $GJ_j^\ast XJ_jG=uJ_j^\ast MJ_j$ and the anticommutator contributes $\operatorname{Tr}(M^pN_j)=1-q$. For $K_{J_j^\ast}$ the corresponding trace is $q-u^{-1}A$, using $GJ_j XJ_j^\ast G=u^{-1}J_j M J_j^\ast$. Therefore the two original rates and the prefactor give the exact contribution
$$
E_u=\frac C{1+u^p}(q u^p+1-q-Au^{p-1}-Bu),\qquad C=\frac{pp'}2,
$$
where $q=\operatorname{Tr}(\rho Q_j)$, $A=\operatorname{Tr}(M^{p-1}J_jM J_j^\ast)$, and $B=\operatorname{Tr}(M J_j M^{p-1}J_j^\ast)$. In particular $A,B\ge0$. These formulas extend to all positive semidefinite inputs by continuity of powers and entropy.

Let $a$ be the positive original common-cap coefficient (3.55). Since $\log D$ is the sum of the local Gibbs logarithms, the normalized deficit is $a S(\rho)+\sum_j f_j(u_j)$, where each one-field function is
$$
f(u)=E_u-a[pq\log u+\log(1+u^{-p})].
$$
Direct differentiation gives $u(1+u^p)^2f'(u)=F(u)$ with
$$
\begin{aligned}
F(u)={}&-apq u^{2p}+C A u^{2p-1}+C(p-1)B u^{p+1}
 +p(C-a)(2q-1)u^p\\
&-C(p-1)A u^{p-1}-CBu+ap(1-q).
\end{aligned}
$$
For $0<q<1$, its signs in decreasing exponent order have the pattern minus, a positive block, one arbitrary sign, a negative block, and plus. The two positive powers are strictly between $p$ and $2p$, and the two negative powers are between zero and $p$. At $p=2$, each coincident pair has the same sign and can be merged. Omitting zero coefficients, there are at most three sign variations.

The real-power version of Descartes' rule follows by induction. For a finite nonzero sum with strictly increasing real exponents and nonzero coefficients $c_1,\ldots,c_n$, divide by its lowest positive-axis power to obtain $g(u)$ with $g(0+)=c_1$. The derivative has coefficient signs $c_2,\ldots,c_n$. Between successive zeros of $g$ and at its multiple zeros, Rolle's theorem gives at least the zero count of $g$ minus one, counting multiplicities. If $c_1,c_2$ have the same sign, $g'$ starts with that sign. Provided $g$ has a positive zero, the mean value theorem before the first zero forces $g'$ to attain the opposite sign, supplying one additional preceding zero. This gives precisely the sign-variation bound at the induction step. An infinite number of zeros would force infinitely many derivative zeros, which the induction excludes.

Thus $F$ has at most three positive zeros counted with multiplicity. Its sign is positive near zero and negative near infinity. Two interior local minima of the nonconstant analytic $f$ would force five sign-changing zeros of $F$. If $q=0$ or $q=1$, support on one occupation plane gives $A=B=0$. The respective expressions are $ap-p(C-a)u^p$ and $p u^p[(C-a)-a u^p]$. Neither has a negative-to-positive crossing. This completes the one-variable assertion.

Compactness gives the field minimum and separability gives the product envelope. The attained-cap domain is a union of faces with one coordinate fixed at $R$. Its candidates lie in the subset of the tagged three-choice product having at least one $R$; this subset has cardinality $3^m-2^m$. For $m=2,p=3$, multiplying $F$ by $4/3$ gives Theorem 470.1's cubic critical equation. The remaining sign problem must control the actual $q,A,B$ and entropy of every fixed $\rho$ at the candidate fields. $\square$

## 追加锚（本行以下为增补区）

## 472. A conditional product decomposition for arbitrary signed systems

Use the forward signed jumps of §299 and (459.1). Write the last mode separately, so that the earlier jumps are $J_i^{<}\otimes I$ and the last jump is $V\otimes e$. The operator $V$ is the product of the earlier $Z$ factors prescribed by the negative exchange signs with the last mode, where $e=|0\rangle\langle1|$. In particular $V$ is unitary. The reference is $D=D_{<}\otimes d_n$ with $d_i=\operatorname{diag}(1,e^{\beta_i})/(1+e^{\beta_i})$. Let $1<p<\infty$, let $B\ge\max_i\beta_i$ be finite, and use the cap coefficient $\alpha_p^*(B)$ of (459.2). Here all fields satisfy $\beta_i\ge0$.

**Theorem 472.1 (Comparison across a last-mode classical decomposition).** Suppose the actual density has the form

$$
\rho=\sum_{b=0}^1 \pi_b \sigma_b\otimes |\xi_b\rangle\langle\xi_b|,
\qquad \tau=\sum_{b=0}^1\pi_b |\xi_b\rangle\langle\xi_b|,
$$

where $(\xi_0,\xi_1)$ is any orthonormal basis of the last qubit, $\pi_b$ are probabilities, and $\sigma_b$ are arbitrary conditional densities on the earlier spins. Then the physical normalized deficit satisfies

$$
\Delta_{n,p}^B(\rho)\ \ge\
\sum_{b=0}^1\pi_b\Delta_{n-1,p}^B(\sigma_b)
+\Delta_{1,p}^B(\tau).
\tag{472.1}
$$

The one-mode term uses the actual last field and the earlier terms use their actual earlier fields. All use the same cap $B$. The result allows complex matrices, arbitrary exchange signs, and singular conditionals.

*Proof.* In the density coordinates of (459.2) the energy of each jump is the affine trace involving $JJ^\ast$ and $J^\ast J$ minus positive multiples of the two mixed traces with exponents $(1-1/p,1/p)$ and $(1/p,1-1/p)$. Each earlier jump preserves the two $\xi_b$ blocks. Its affine trace and its mixed traces are exactly the $\pi_b$-weighted sum of their conditional values, using that the two exponents add to one.

For the last jump set $e_{bc}=\langle\xi_b,e\xi_c\rangle$. For $s=1-1/p$ or $1/p$, its mixed trace equals

$$
\operatorname{Tr}(\rho^s(V\otimes e)\rho^{1-s}(V\otimes e)^\ast)
=\sum_{b,c}|e_{bc}|^2\pi_b^s\pi_c^{1-s}
\operatorname{Tr}(\sigma_b^s V\sigma_c^{1-s}V^\ast).
$$

Schatten Hölder gives each conditional factor at most one, since the respective $(1/s)$ and $(1/(1-s))$ norms are one. Each factor is nonnegative by positivity of the two matrices in the trace. Thus both mixed traces are at most the corresponding one-mode traces of $\tau$ with jump $e$. The affine trace agrees exactly with its one-mode counterpart, since the last jump's source and target projections act only on that mode. The physical last energy is therefore at least the one-mode energy. Finally the direct sum entropy and the log of the product Gibbs state give

$$
D_{\rm rel}(\rho\Vert D)
=\sum_b\pi_bD_{\rm rel}(\sigma_b\Vert D_{<})
+D_{\rm rel}(\tau\Vert d_n).
$$

Zero-weight terms vanish, with the positive powers and entropy defined by continuity. Substituting proves (472.1). $\square$

**Corollary 472.2 (All real exponents on a recursively decomposed physical class).** Wu's (3.54) holds on two-mode densities classical in any basis of the last qubit in these forward coordinates, with arbitrary complex conditional matrices on the first qubit. More generally, it holds for any finite signed system on densities obtained by repeating the decomposition of Theorem 472.1 at the last mode of each conditional density down to one mode. The chosen orthonormal bases may depend on the outcomes already fixed by this decomposition. The inequalities use every finite common cap and every real $p>1$.

*Proof.* Wu v1 Theorem 3.1, equation (3.4), gives $\Delta_{1,p}^B(\tau)\ge0$ first at the actual cap and then at any larger cap by coefficient monotonicity and nonnegativity of relative entropy. For $B>0$ the coefficient can be written as

$$
\alpha_p^*(B)=\frac{pp'}{B\coth(B/(2p))+B\coth(B/(2p'))},
\qquad p'=\frac{p}{p-1}.
$$

Each denominator summand increases, by $\sinh y\cosh y>y$ for $y>0$. The continuous value at zero is $1/2$. Apply (472.1) inductively, using this one-mode theorem at every terminal density. The corresponding original observables are exactly $X=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)}$ and their positive scalings. This includes arbitrary ranks by continuity. $\square$

**Corollary 472.3 (Sharp constant when the last field attains the cap).** If $\beta_n=B=\max_i\beta_i$, the coefficient of (3.54) on the recursive class of Corollary 472.2 is sharp.

*Proof.* Take $\rho=D_{<}\otimes\tau$ with arbitrary last-mode $\tau$. It has the recursive decomposition, starting with an eigenbasis of $\tau$. The earlier energies equal zero since their physical densities are Gibbs. Every conditional factor in the last mixed trace equals one because $D_{<}$ commutes with the sign string. The entropy is the last-mode entropy. The deficit is therefore exactly the one-mode deficit at its actual cap, whose coefficient is sharp by Wu v1 Theorem 3.1. $\square$

The sign string in Theorem 472.1 lies on the earlier tensor factors. In the warm-first formulation of §246, an arbitrary rotation of the first qubit also rotates the earlier sign factors appearing in the cold jump. Formula (246.4) gives the corresponding cold-rotation remainder. The block comparison here uses the last-qubit basis in (459.1).

**Example 472.4 (The two physical orders give different classicality tests).** Use two CAR modes, and let $(\xi_0,\xi_1)$ be the columns of the real orthogonal matrix with first row $(3/5,-4/5)$ and second row $(4/5,3/5)$. Put $\pi_0=1/28$, $\pi_1=27/28$, $\sigma_0=\operatorname{diag}(1,8)/9$, and $\sigma_1=U\sigma_0U^\ast$, where $U=2^{-1/2}\left(\begin{smallmatrix}1&i\\ i&1\end{smallmatrix}\right)$. These conditionals are faithful, have a nonzero commutator, and give four distinct joint eigenvalues. Theorem 472.1 applies with the jumps of (459.1).

To compare with §246, use the same cold-first tensor coordinates for both jump pairs. The pair with the warm jump before its cold sign string is $(e\otimes Z,I\otimes e)$. The pair in (459.1) is $(e\otimes I,Z\otimes e)$. Conjugation by $\operatorname{diag}(1,1,1,-1)$ interchanges the two pairs and fixes the product Gibbs density. Write the example density as $A\otimes I+C\otimes(cZ+s\sigma_x)$, with $c=-7/25$, $s=24/25$ and $C=(\pi_0\sigma_0-\pi_1\sigma_1)/2$. Its two cold occupation diagonal blocks after conjugation have warm traceless parts $C_{00}(cZ+s\sigma_x)$ and $C_{11}(cZ-s\sigma_x)$. Both coefficients are nonzero. These two traceless parts do not commute because $cs\ne0$. Thus they have no common warm eigenbasis and the transported state does not have a warm-classical decomposition in the coordinates of §246.

## 追加锚（本行以下为增补区）

## 473. Exact exclusion of an interior warm-field minimum

Use the original two-mode CAR normalization of §470 at exponent three, with cold root odds $R\ge1$ attaining the common cap and warm root odds $1\le u\le R$. Fix an actual trace-one positive semidefinite density $\rho$. Write $a=\alpha(R)$, $q=q_w$, $A=A_w$ and $B=B_w$ for its actual warm invariants. In this section $B$ is the directed mixed trace of (470.5). As in (470.6), varying $u$ at fixed $\rho$ transports the observable by the actual Gibbs embedding. The derivative has the sign of $P(v)$ in (470.7) at $v=u$.

**Theorem 473.1 (Endpoint localization).** If $q\ge1/2$ and $B\ge A$, then the physical deficit at every interior $1<u<R$ is strictly greater than its smaller endpoint value at $u=1$ and $u=R$. The same conclusion holds at $R=1$ with the interval consisting of the single endpoint.

*Proof.* Set $d=q-1/2$ and $b=B-A$. The constant coefficient of $P(1+x)$ is $3b+(18-16a)d$. For degrees one through six, divide the coefficients by $12,30,40,30,12,2$ respectively. The resulting coefficients are

$$
\begin{aligned}
&-a+2A+7b/4+(9/2-4a)d,\\
&-a+2A+6b/5+(9/5-14a/5)d,\\
&-a+27A/20+3b/5+(9/20-11a/5)d,\\
&-a+7A/10+b/5-2ad,\\
&-a+A/4-2ad,\qquad -a-2ad .
\end{aligned}
$$

Each of the $A,b,d$ columns is nonincreasing from top to bottom because $0<a\le1/2$. Thus the constant coefficient is nonnegative and the higher coefficients have at most one change of sign, from positive to negative. The leading coefficient is strictly negative. Descartes' rule implies at most one positive zero. If it occurs after a positive sign, the derivative then turns negative. If the derivative is negative throughout, the deficit strictly decreases. The derivative is analytic and cannot vanish identically. The claimed endpoint comparison follows. $\square$

The equal-field endpoint is nonnegative by Theorem 33.1 of the rank-two and unequal-temperature volume. At the tracial-spectator endpoint use a proved tracial sector, for instance its Corollary 23.2 when $\log R\ge10^{21}$.

**Theorem 473.2 (A complex physical sector for separated fields).** For $12\le R\le20$, assume

$$
2/25\le q\le9/100,\qquad 0\le A,B\le1/20.
$$

Then at every $1\le u\le R$,

$$
\delta(\rho;R,u,R)\ \ge\
\delta(\rho;R,R,R)+\frac1{1500}\log\frac R{\max(u,2)}
\ >\ 0.
$$

In particular the deficit exceeds $1/1500$ on $1\le u\le4$ and exceeds $1/750$ at $(R,u)=(16,2)$. The condition is on the actual signed invariants, with arbitrary rank and arbitrary cold invariants.

*Proof.* The coefficient $a$ lies in $[9/40,1/2]$. Indeed $(R^2-1)/(R^2+R+1)\ge143/157>9/10$ and $\log R\le\log20<3$. At degrees zero through six the coefficients of $P(1+x)$ are

$$
\begin{aligned}
&3(B-A)+(9-8a)(2q-1),\\
&3A+21B+(54-48a)q+12a-27,\\
&24A+36B+(54-84a)q+12a-27,\\
&30A+24B+(18-88a)q+4a-9,\\
&15A+6B-60aq,\qquad 3A-24aq,\qquad -4aq.
\end{aligned}
$$

On the stated box their respective upper bounds are $-79/20,-171/10,-423/25,-693/125,-3/100,-141/500,-9/125$. Each follows by evaluating the multi-affine expression at the box vertices. Hence the polynomial is negative for all $v\ge1$. At $v\ge2$ the last term alone gives $P(v)\le-aqv^6/16$. Using $1+v^3\le(9/8)v^3$ in (470.7) gives $f_w'(v)\le-aq/(27v)\le-1/(1500v)$. Integrate between $u$ and $R$, using monotonicity below $2$. The equal-field endpoint is strictly positive by Theorem 33.1, since its Gibbs equality case has warm occupation $1/(1+R^3)<2/25$. For $u\le4$ use $\log3>1$, and at $(16,2)$ use $\log8>2$. $\square$

The same seven coefficients give a simple all-cap sufficient condition. When all are nonpositive and at least one is negative, the derivative is negative on $(1,R)$ and the known equal-field endpoint bounds the full physical interval. This includes the symmetric invariant sector $q=1/2$ and $A=B\le a/2$.

**Example 473.3 (Faithful four-spectrum density in the open sector).** For $i<j$ let $V_{ij}(c,s;z)$ be the identity outside the indicated coordinates and the block $\left(\begin{smallmatrix}c&-\bar z s\\zs&c\end{smallmatrix}\right)$ on them. Put

$$
\begin{aligned}
W&=\tfrac1{101}\begin{pmatrix}99&-20\\20&99\end{pmatrix},\\
U&=(I\otimes W)V_{03}(40/41,9/41;i)V_{01}(3/5,4/5;1)
V_{12}(5/13,12/13;1)V_{02}(15/17,8/17;i),\\
M&=U\operatorname{diag}(1,2,4,200)U^\ast,\qquad \rho=M^3/8000073.
\end{aligned}
$$

The actual warm invariants obey $0.08362<q<0.08363$, $0.03832<A<0.03834$ and $0.04737<B<0.04738$. The occupation cycle $\operatorname{Im}(\rho_{01}\rho_{12}\rho_{20})$ is nonzero. It is invariant under diagonal occupation rephasing and vanishes for a product density. The parity commutator is nonzero. Thus the theorem applies to this faithful nonproduct complex input and to an open neighborhood in the physical density space. [Exact coefficient and matrix replay](../../wu-warm-field-polynomial-473/replay.py)

## 追加锚（本行以下为增补区）

### Relation of §472 to the earlier block comparisons

The two-mode instance of Theorem 472.1 is the conditional comparison of [Continuation III, Theorem 155.1](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#155-exact-arbitrary-cold-eigenbasis-block-minimum), which also gives the exact fixed-last-marginal minimum. [Continuation VIII, Proposition 458.5](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VIII.md) gives a related comparison for an occupation-diagonal suffix. Section 472 extends the two-mode argument to an arbitrary signed prefix and allows the last-qubit basis to vary with the conditional state during iteration.

## 追加锚（本行以下为增补区）

## 474. Exact signed prefix energy and its equality algebra

Use the density coordinates and actual jumps of §471. Write the earlier modes as $A$ and the last as $B$, so the earlier jumps are $K_i\otimes I_B$ and the last jump is $V\otimes e$. Put $s=1/p$ for any $1<p<\infty$ and let $q_i=e^{-\beta_i}$ denote the finite field at earlier mode $i$. For a physical density $r$ write $\sigma=\operatorname{Tr}_B r$. With the original cap coefficient $\alpha$, let $\Delta_A(\sigma)$ denote the earlier-mode deficit at that same cap.

**Theorem 474.1 (Exact physical correlation payment).** For every density $r$, the full physical deficit is

$$
\Delta(r)=\Delta_A(\sigma)+E_{V\otimes e}(r)
-\alpha D(r\Vert\sigma\otimes d_B)+\mathcal R(r),
$$

where $\mathcal R$ is nonnegative and is exactly

$$
\mathcal R(r)=\sum_{i}
\frac{pp'}{2(1+q_i)}
\left[q_i^s G_{1-s}(r,K_i)+q_i^{1-s}G_s(r,K_i)\right],
\qquad
G_t(r,K)=
\operatorname{Tr}\sigma^t K\sigma^{1-t}K^\ast-
\operatorname{Tr}r^t(K\otimes I)r^{1-t}(K^\ast\otimes I).
\tag{474.1}
$$

The supported modular formula below expresses each $G_t$ as the sum of two positive resolvent integrals. When $r$ is faithful the first of these integrals is zero.

*Proof.* The affine energy terms of each earlier jump agree under partial trace. Subtracting the earlier mixed terms in the physical formula of §471 gives precisely (474.1). The relative entropy identity
$D(r\Vert D_A\otimes d_B)=D(\sigma\Vert D_A)+D(r\Vert\sigma\otimes d_B)$
gives the stated decomposition. It holds on the support of $\sigma\otimes I$.

For the modular formula restrict $A$ to this marginal support, where $\sigma$ is faithful, and set $K$ equal to its compression to that support. The two traces defining $G_t$ are unchanged. Let $P_r$ be the support of $r$ and use the right-supported Hilbert–Schmidt space of matrices $X$ with $XP_r=X$ on $AB$. Put

$$
S=L_\sigma R_{\sigma^{-1}},\qquad
T=L_rR_{r^+},\qquad
W(X)=(X\sigma^{-1/2}\otimes I)\,r^{1/2},\qquad
S_0=W^\ast T W ,
$$

where $r^+$ is the supported inverse and the earlier Hilbert–Schmidt space is all matrices on the marginal support. Direct partial traces give $W^\ast W=I$. In addition,

$$
\langle X,(S-S_0)X\rangle
=\|r^{1/2}(X\sigma^{-1/2}\otimes I)(I-P_r)\|_{\rm HS}^2.
\tag{474.2}
$$

In fact the trace defining $\langle X,S_0X\rangle$ is the trace defining $\langle X,SX\rangle$ with an extra right projection $P_r$. In particular $0\le S_0\le S$. For $v=K\sigma^{1/2}$ the two mixed traces equal $\langle v,S^t v\rangle$ and $\langle Wv,T^t Wv\rangle$. The Stieltjes representation of $x^t$ shows that the contribution of $S^t-S_0^t$ is

$$
\frac{\sin(\pi t)}{\pi}\int_0^\infty \lambda^t
\langle v,[(S_0+\lambda I)^{-1}-(S+\lambda I)^{-1}]v\rangle\,d\lambda .
$$

For the contribution of $S_0^t-W^\ast T^t W$, the same representation gives

$$
\frac{\sin(\pi t)}{\pi}\int_0^\infty \lambda^t
\|(T+\lambda I)^{-1/2}(TW-WS_0)(S_0+\lambda I)^{-1}v\|_{\rm HS}^2
\,d\lambda .
\tag{474.3}
$$

To verify the square, set $y=(S_0+\lambda I)^{-1}v$ and expand the squared norm of $(T+\lambda I)^{1/2}[(T+\lambda I)^{-1}Wv-Wy]$. The cross and constant terms combine to $-\langle v,y\rangle$ because $W^\ast(T+\lambda I)W=S_0+\lambda I$. This gives the resolvent difference used in the power representation. The integrals converge also for semidefinite operators, since their spectral representations have at most a simple pole in $\lambda$ at zero and the resolvent differences cancel their leading term at infinity. Both are nonnegative. If $r$ is faithful then $S=S_0$ by (474.2). $\square$

**Theorem 474.2 (All-rank equality on the supported earlier algebra).** Let $H=(\sigma^{-1}\otimes I)r$ on the supported earlier space. Let $\mathcal A$ be the star algebra generated by the modular conjugates $\sigma^j K_i \sigma^{-j}$ for integer $j$, using the earlier jumps compressed to the marginal support. Then $\mathcal R(r)=0$ if and only if $H$ commutes with $\mathcal A\otimes I$. A faithful earlier marginal forces product equality $r=\sigma\otimes r_B$ at every joint rank.

*Proof.* For one $K$ and $0<t<1$, if $G_t$ vanishes then both integrals vanish. Every integrand is continuous on the positive axis. Positivity of the first resolvent difference gives $(S_0+\lambda I)^{-1}v=(S+\lambda I)^{-1}v$ for every $\lambda>0$. Expand at large $\lambda$ to get $S_0^j v=S^j v$ for every $j\ge0$. The square in (474.3) gives $(TW-WS_0)S_0^jv=0$ by the same expansion. Thus $(S-S_0)S^jv=0$ and $TWS^jv=WS^{j+1}v$. With $K_j=\sigma^jK\sigma^{-j}$, $S^jv=K_j\sigma^{1/2}$. The two identities imply respectively
$r(K_j\otimes I)(I-P_r)=0$ by (474.2) and
$r(K_j\otimes I)P_r=(\sigma K_j\sigma^{-1}\otimes I)r$ by right multiplication by $r^{1/2}$. Adding gives $[H,K_j\otimes I]=0$.

Conversely these commutations give $TWS^jv=WS^{j+1}v$ directly. Therefore $T^jWv=WS^jv$ by induction. On the finite union of their spectra, $x^t$ agrees with a polynomial, so the mixed traces are equal. In the full sum both $G_s$ and $G_{1-s}$ have positive coefficients. Their cyclic identity $G_t(r,K^\ast)=G_{1-t}(r,K)$ brings in the adjoint generators. Invertible modular conjugation in finite dimension has inverse expressible as a polynomial in itself. This provides the negative powers and yields the stated star algebra condition. At a faithful earlier marginal the literal signed jumps and their adjoints generate the full earlier matrix algebra. Their range projections give the local $Z$ factors, whose products remove the signs from each lowering operator. Consequently $H=I\otimes\tau$ and the marginal forces $\tau=r_B$. Products give zero by direct evaluation in (474.1). $\square$

**Corollary 474.3 (Equality as product on the matrix factors detected by the jumps).** In the decomposition $\mathcal A=\bigoplus_a(M_{\ell_a}\otimes I_{m_a})$ of the supported earlier space, write $\sigma=\bigoplus_a w_a\sigma_{a,L}\otimes\sigma_{a,R}$. The zero set consists of exactly the densities

$$
r=\bigoplus_a w_a\sigma_{a,L}\otimes r_{a,RB},
\qquad \operatorname{Tr}_B r_{a,RB}=\sigma_{a,R}.
$$

*Proof.* Conjugation by $\sigma$ preserves $\mathcal A$ by construction. Its action on all matrices has positive spectrum, so polynomial interpolation of its eigenvalues shows that conjugation by $\sigma^{it}$ preserves $\mathcal A$ for real $t$. This continuous action fixes every minimal central projection, and its derivative $[\log\sigma,\cdot]$ preserves each matrix block of the algebra. On a block, expand $\log\sigma$ in a Hermitian basis on the right factor with every nonidentity basis matrix traceless. The left coefficients paired with traceless basis matrices commute with the full left matrix algebra and hence are scalar. Therefore $\log\sigma$ on each block is a left plus right sum and $\sigma$ factors there. By Theorem 474.2, $H$ lies in the direct sum of $I_{\ell_a}\otimes M(\mathbb C^{m_a}\otimes B)$. Multiplying by $\sigma$ gives the claimed structure, and its partial trace imposes the displayed marginals. Conversely this structure yields the required commutation. $\square$

For a correlated singular equality case, take two earlier modes with marginal support $\operatorname{span}\{|00\rangle,|11\rangle\}$. All compressed one-site jumps vanish. The state $\frac12(|00,0\rangle\langle00,0|+|11,1\rangle\langle11,1|)$ has $\mathcal R=0$ at any finite fields and real $p>1$. The sign strings in the physical energy remain those of §471. The full Wu inequality retains the conditional last-mode term.

**Theorem 474.4 (Dimension-independent recovery at a tracial prefix).** Suppose the actual earlier marginal is $\sigma=I_A/d_A$. Set $X=\sqrt r$, $Y=(I_A/d_A)\otimes\operatorname{Tr}_A X$, and let

$$
\kappa=\min_i\frac{2e^{-\beta_i\max(s,1-s)}}{1+e^{-\beta_i}}
$$

when there is at least one earlier mode. Then $\mathcal R(r)\ge\kappa\|X-Y\|_{\rm HS}^2$. In particular,

$$
\inf_{\tau_B}\|r-\sigma\otimes\tau_B\|_1^2\le4\mathcal R(r)/\kappa,
\qquad
\|r-\sigma\otimes r_B\|_1^2\le8\mathcal R(r)/\kappa.
$$

At $p=2$ the exact prefix term is $\sum_i\operatorname{sech}(\beta_i/2)\|[X,K_i\otimes I]\|_{\rm HS}^2$.

*Proof.* For any earlier literal jump the tracial mixed trace on $A$ is $1/2$, and $K_iK_i^\ast+K_i^\ast K_i=I$. On diagonalizing $r$ with eigenvalues $x_a$, the sum $G_s+G_{1-s}$ of the two gaps for that jump becomes

$$
\sum_{a,b}|(K_i\otimes I)_{ab}|^2
(x_a^s-x_b^s)(x_a^{1-s}-x_b^{1-s}).
$$

Integral Cauchy–Schwarz applied to the difference of the two powers gives their product at least $4s(1-s)(\sqrt{x_a}-\sqrt{x_b})^2$. The bound extends through zero by continuity. In (474.1) replace both weights by their minimum, using positivity of the separate gaps. This gives the asserted weighted commutator lower bound, with equality in the comparison at $s=1/2$.

The sum of the unweighted squared commutators bounds $\|X-Y\|_{\rm HS}^2$. To verify this use the original signed Pauli-string basis on $A$ with arbitrary spectator coefficients. For a Pauli string the sign from the earlier $Z$ factors of the $i$-th jump is $\chi_i\in\{-1,1\}$. The positive generator $K_{K_i}+K_{K_i^\ast}$ has eigenvalue $1$ when the $i$-th Pauli factor is $X$ or $Y$, $1-\chi_i$ when it is $I$, and $1+\chi_i$ when it is $Z$. This follows by substituting the actual lowering matrix into the two terms of the generator. If a string has an $X$ or $Y$ factor, the corresponding mode contributes one. Otherwise all $\chi_i=1$ and every $Z$ factor contributes two. Thus the gap away from the earlier identity is at least one. Its Dirichlet form on the Hermitian $X$ is the sum of the squared commutators, and its zero-space orthogonal projection is $Y$.

Write $b_0=\operatorname{Tr}Y^2=1-\|X-Y\|_{\rm HS}^2>0$. The normalized positive root $Y/\sqrt{b_0}$ is the root of a product with earlier marginal $\sigma$. Its overlap with $X$ is $\sqrt{b_0}$, so the root fidelity and trace-distance inequality give the first product bound. For the product of the actual marginals let $\mathbb E_A(T)=(I_A/d_A)\otimes\operatorname{Tr}_A T$. Concavity of the square root gives $\sqrt{\mathbb E_A(r)}\ge Y$. Its root fidelity with $r$ is therefore at least $\operatorname{Tr}(XY)=b_0$. The trace-distance bound yields the second bound. $\square$

## 追加锚（本行以下为增补区）

## 475. Failure of the conditional decomposition with the exact prefix payment

**Theorem 475.1 (Two-mode CAR obstruction after the full prefix payment).** Use the forward two-mode CAR jumps $J_1=e\otimes I$ and $J_2=Z\otimes e$ from (459.1), $e=|0\rangle\langle1|$. Let $p=3$, both finite fields $B=12\log 2$, and use the original cap $B$. Put

$$
\psi=(|00\rangle+|01\rangle+|10\rangle-|11\rangle)/2,
$$

$$
r_\varepsilon=(1-\varepsilon)|\psi\rangle\langle\psi|+\varepsilon I_4/4.
$$

Take $\varepsilon=0$ or $\varepsilon=2^{-12}$. Both partial traces are $I_2/2$. For $\varepsilon>0$ the state and the original weighted observable $D^{-1/(2p)}r_\varepsilon^{1/p}D^{-1/(2p)}$ are positive definite.

The exact §474 conditional term $E_2(r_\varepsilon)+\mathcal R(r_\varepsilon)-\alpha D(r_\varepsilon\Vert(I_2/2)\otimes d_B)$ is strictly negative. The full original (3.54) deficit for this example is strictly positive. The construction shows failure even after incorporating all the actual prefix correlation payment.

*Proof.* First take $r_0$. Write $C=pp'/2$, $q=e^{-B}$, $a=e^{-B/p}$, $b=e^{-B/p'}$, $A=(a+b)/(1+q)$, and $h=(1-a)(1-b)/(1-q)$. Then $\alpha=C h/B$ by the original coefficient. The occupations are both $1/2$. The pure state has $\langle J_1\rangle=0$ and $\langle J_2\rangle=1/2$ by direct matrix multiplication. Either mixed trace for $J_1$ on the marginal $I/2$ is $1/2$, and either mixed trace for $J_2$ on the joint state is $1/4$. At occupation $1/2$, the normalized energy in §471 is

$$
E_j/C=\frac12-
\frac{a\operatorname{Tr}(r^{1-1/p}J_jr^{1/p}J_j^\ast)
      +b\operatorname{Tr}(r^{1/p}J_jr^{1-1/p}J_j^\ast)}{1+q}.
$$

Section 474 uses the same weights for the marginal mixed traces minus the corresponding joint mixed traces. Each joint mixed trace is nonnegative. Substitution yields

$$
E_2(r_0)/C=1/2-A/4,
$$

$$
\mathcal R(r_0)/C=A/2.
$$

The conditional relative entropy is $B/2+\log 2+\log(1+q)$. At $p=3$ and $B=12\log 2$, $a=1/16$, $b=1/256$, $q=1/4096$, $h=85/91$, and $A=272/4097$. Consequently

$$
(\alpha/C)D(r_0\Vert\sigma\otimes d_B)-(E_2+\mathcal R)/C > (85/91)(7/12)-(1/2+68/4097) =7/156-68/4097 > 1/40.
$$

All constants in the strict lower witness are rational.

For $r_\varepsilon$ the prefix marginal and the occupation terms are unchanged. Its mixed traces remain nonnegative, so $R(r_\varepsilon)\le R(r_0)$. The highest eigenvalue is $1-3\varepsilon/4$ and its projection is $|\psi\rangle\langle\psi|$. Keeping only that pair of spectral projections in each last mixed trace gives a value at least $(1-3\varepsilon/4)/4$. Thus

$$
E_2(r_\varepsilon)/C\le E_2(r_0)/C + 3\varepsilon A/16.
$$

The conditional relative entropy falls by exactly $S(r_\varepsilon)$. The eigenvalues $(1-u,u/3,u/3,u/3)$, $u=3\varepsilon/4$, give

$$
S(r_\varepsilon)\le u(1+\log(4/\varepsilon)).
$$

At $\varepsilon=2^{-12}$, this is at most $45/(4\cdot 4096)$ since $\log 2<1$. Also $\alpha/C\le1/B\le1/8$ and $A<1$. Therefore the two errors sum to at most

$$
3/(16\cdot4096)+45/(32\cdot4096)<1/40.
$$

This proves the full-rank negative conditional deficit.

For the full inequality, at $\varepsilon=0$ the exact energy and an upper bound on the entropy term are

$$
(E_1+E_2)/C=1-68/4097,
$$

$$
(\alpha/C)D(r_0\Vertd_B\otimes d_B)=h[1+2\log(1+q)/B] \le (85/91)(1+1/16384).
$$

This gives a positive global margin larger than $1/25$. For $\varepsilon>0$, write $v=\varepsilon/4$, $u_0=1-3\varepsilon/4$. In the spectral expansion of each mixed trace with exponents $1/3,2/3$, the term with both highest projections is at most its value at $\varepsilon=0$. The remaining terms are bounded above by $2v^{1/3}$, since the sum of all block Hilbert–Schmidt squares for either jump is $\operatorname{Tr}(J_jJ_j^*)=2$, and each remaining coefficient is at most $v^{1/3}$. The sum of the energy decreases divided by $C$ is at most $4Av^{1/3}$, with $A=272/4097<1/14$ and $v^{1/3}=2^{-14/3}<1/16$. This is less than $1/56$. The full entropy cost decreases as well, by $S(r_\varepsilon)$, hence the positive global margin persists.

For any fixed real $p>1$ at equal fields $B\to\infty$, the same pure $r_0$ has $(E_2+\mathcal R)/C=1/2+A/4$ and $\alpha D/C=h[1/2+(\log2+\log(1+q))/B]$. Here $A$ and $1-h$ are exponentially small in $B$, so the conditional deficit equals $-C\log2/B+o(1/B)$. Thus the sign obstruction occurs for every real $p$ at sufficiently cold finite positive temperatures. $\square$

**Proposition 475.2 (Sharp conditional payment on a two-dimensional code support).** Use the signed prefix jumps $K_i$ and last jump $V\otimes e$ of §474. Let $a,b$ be orthonormal prefix vectors with $Va=a$, $Vb=-b$ and $P_CK_iP_C=0$ for every earlier jump, where $P_C$ projects onto their span. For any orthonormal basis $(\xi_0,\xi_1)$ of the last qubit let $r$ be the pure state of $(a\otimes\xi_0+b\otimes\xi_1)/\sqrt2$. For each actual last field $\beta\ge0$ and admissible common cap $B$, the exact minimum over these states of $E_{V\otimes e}(r)+\mathcal R(r)-\alpha_p^*(B)D(r\Vert\sigma\otimes d_\beta)$ is

$$
\frac{pp'}2\left(\frac12-
\frac{e^{-\beta/p}+e^{-\beta/p'}}{4(1+e^{-\beta})}\right)
-\alpha_p^*(B)\left(\log2+\frac{\beta}{2}+\log(1+e^{-\beta})\right).
$$

*Proof.* Both marginal and joint prefix mixed traces vanish since every earlier jump compresses to zero on $P_C$. Thus $\mathcal R=0$. The marginals are $P_C/2$ and $I_2/2$, giving the displayed conditional relative entropy. Both last mixed traces are $|\langle\xi_0,e\xi_0\rangle|^2$ because $\operatorname{Tr}e=0$ and the sign string has opposite eigenvalues on $a,b$. This square is at most $1/4$ and the basis $|+\rangle,|-\rangle$ attains it. The coefficient of each mixed trace in the physical energy is negative, so this basis attains the minimum.

For the literal four-mode CAR model, $a=|000\rangle$, $b=|111\rangle$ and $V=Z^{\otimes3}$ satisfy the hypotheses. At $p=3$ and all fields zero the conditional term is $9/16-\log2<0$. This example makes the exact prefix payment vanish, and the strictly positive two-mode example in Theorem 475.1 shows that a positive prefix payment also can be too small. $\square$

[Wu, arXiv:2610.33686v1, Remark 3.15 (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 追加锚（本行以下为增补区）

## 476. Exact matched payment frontier and faithful unequal-odds separation

This appendix follows §§474–475 of this continuation.  It also uses the
parity-commuting last-qubit orbit calculation in Continuation IV §§197–199.
Section 474 supplies the exact nonnegative signed-prefix payment
$\mathcal R$.  Section 475 shows that the conditional term can remain
negative even after that payment is included, while the full original
deficit in its example is positive.  Nothing below relabels that conditional
obstruction, or the one below, as a counterexample to Wu's full inequality.
The orbit reduction from IV.197–199 is used as an inherited solver; it is not
claimed again as a new orbit theorem.

The results here are repo-derived deductions for the literal two-mode CAR
generators, with ordinary traces, natural logarithms, finite actual fields,
and arbitrary real exponent $p>1$ in the coherent-code part.  The cubic
separation keeps the actual unequal root odds $(16,64)$, the signed second
generator, the real powers, and the actual marginal contribution in the full
deficit.  The unrestricted finite signed-system statement (Wu (3.54)) and
Conjecture 3.14 remain open.

### 476.1. Physical normalization and the exact signed-prefix identity

Let $p>1$, $p'=p/(p-1)$, $s=1/p$, and $C=pp'/2$.  On two qubits
in the order $00,01,10,11$, put

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_1=e\otimes I,\qquad J_2=Z\otimes e.
$$

The minus sign in the second CAR jump is retained throughout.  For finite
actual fields $\beta_i\ge0$, write

$$
q_i=e^{-\beta_i},\qquad d_i=\frac{\operatorname{diag}(q_i,1)}{1+q_i},
\qquad D=d_1\otimes d_2.
$$

For a finite cap $B\ge\max(\beta_1,\beta_2)$, use

$$
\alpha=
\frac{pp'\sinh(B/(2p))\sinh(B/(2p'))}{B\sinh(B/2)},
\qquad \alpha(0)=\frac12.
$$

For a trace-one positive semidefinite density $\rho$, define

$$
L_t(\rho,J)=\operatorname{Tr}(\rho^tJ\rho^{1-t}J^*),
\qquad v_J=\operatorname{Tr}(\rho JJ^*),
$$

$$
E_i(\rho)=\frac{C}{1+q_i}\left[v_{J_i}+q_i(1-v_{J_i})
 -q_i^sL_{1-s}(\rho,J_i)-q_i^{1-s}L_s(\rho,J_i)\right],
\qquad
\Delta(\rho)=E_1(\rho)+E_2(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
$$

These are the ordinary-trace density coordinates of Wu (3.54).  Indeed, with
$G=D^{1/(2p)}$, $X=G^{-1}\rho^{1/p}G^{-1}$, and
$K_J(X)=\{J^*J,X\}/2-J^*XJ$, sandwiching the positive generator
$2q_iK_{J_i}+2K_{J_i^*}$ by $G$ gives these expressions.  Positive
homogeneous rescaling of $X$ multiplies both original sides by the same
positive mass.

Let $\sigma=\operatorname{Tr}_2\rho$, and let
$\delta_A(\sigma)=E_1(\sigma)-\alpha D_{\rm rel}(\sigma\Vert d_1)$.  The
exact prefix excess from §474 is

$$
R(\rho)=\frac{C}{1+q_1}\left[q_1^s
 \bigl(L_{1-s}(\sigma,e)-L_{1-s}(\rho,J_1)\bigr)
 +q_1^{1-s}\bigl(L_s(\sigma,e)-L_s(\rho,J_1)\bigr)\right]\ge0.
$$

Put

$$
Q(\rho)=E_2(\rho)+R(\rho)
 -\alpha D_{\rm rel}(\rho\Vert\sigma\otimes d_2).
$$

The noncommutative relative-entropy chain rule gives the exact identity

$$
\Delta(\rho)=\delta_A(\sigma)+Q(\rho).
\tag{476.1}
$$

Thus every later conditional comparison is matched to the same marginal
$\sigma$; no independent marginal minimization is substituted for the
actual prefix term.

### 476.2. The coherent two-dimensional code and its attained frontier

Fix an orthonormal complex last-qubit basis $(\xi_0,\xi_1)$.  For
$0\le t\le1$ and $c\in\mathbb C$ with $|c|^2\le t(1-t)$, let

$$
H=\begin{pmatrix}t&c\\\bar c&1-t\end{pmatrix},\qquad
W|0\rangle=|0\rangle\otimes\xi_0,\qquad
W|1\rangle=|1\rangle\otimes\xi_1,
\qquad \rho=WHW^*.
$$

This is a physical density, of rank one or two, with prefix marginal
$\sigma_t=\operatorname{diag}(t,1-t)$.  When $0<t<1$ and $c\ne0$,
the state is entangled: partial transpose moves the off-diagonal entry to
the orthogonal complement of the support and has eigenvalues $+|c|,-|c|$.
No classical replacement is made.

Write

$$
h_2(t)=-t\log t-(1-t)\log(1-t),\qquad S(H)=-\operatorname{Tr}(H\log H),
$$

$$
z=\langle\xi_0,Z\xi_0\rangle\in[-1,1],\qquad m=2t-1,
$$

$$
k=\frac{q_2^s+q_2^{1-s}}{1+q_2},\qquad
\tau=\frac{1-q_2}{1+q_2},\qquad
\ell=\frac{\beta_2}{2}+\log(1+q_2),
$$

$$
K=\frac{Ck}{4},\qquad E_0=\frac C2-\frac{Ck}{4},\qquad
L=\frac{C\tau-\alpha\beta_2}{2}.
$$

**Theorem 476.1 (attained frontier and matched full deficit).**  On the
entire coherent code family,

$$
R(\rho)=R(t)=\frac{C}{1+q_1}\left[
q_1^s t^{1-s}(1-t)^s+q_1^{1-s}t^s(1-t)^{1-s}\right],
\tag{476.2}
$$

$$
E_1(\rho)=\frac{C\,[t+q_1(1-t)]}{1+q_1},
\qquad
E_2(\rho)=E_0+Kz^2+\frac{C\tau}{2}mz,
$$

$$
D_{\rm cond}:=D_{\rm rel}(\rho\Vert\sigma_t\otimes d_2)
 =h_2(t)-S(H)+\ell+\frac{\beta_2}{2}mz.
\tag{476.3}
$$

Set

$$
z_t=\operatorname{clip}_{[-1,1]}\left(-\frac{Lm}{2K}\right),
\qquad
f_t=Kz_t^2+Lmz_t,
$$

$$
d_*(t)=\alpha[h_2(t)+\ell]-E_0-f_t.
\tag{476.4}
$$

Then

$$
\alpha D_{\rm cond}-E_2
 =d_*(t)-\alpha S(H)-[Kz^2+Lmz-f_t]\le d_*(t),
$$

$$
Q(\rho)=R(t)-d_*(t)+\alpha S(H)+[Kz^2+Lmz-f_t].
\tag{476.5}
$$

The upper debt bound is attained by every pure $H$ with the given diagonal,
that is, $|c|=\sqrt{t(1-t)}$, together with any basis satisfying
$z=z_t$.  If $|z_t|<1$, the last bracket in (476.5) is
$K(z-z_t)^2$; at a clipped endpoint it remains the exact nonnegative
quadratic excess.

For $R_{\max}=\max_{0\le t\le1}R(t)$ and
$0<r<R_{\max}$, strict concavity gives exactly two points
$T_r=\{t:R(t)=r\}$, while $T_{R_{\max}}$ is a singleton.  The exact
fixed-payment minima are

$$
\inf_{R=r}Q= r-\max_{t\in T_r}d_*(t),
$$

$$
\inf_{R=r}\Delta
 =\min_{t\in T_r}\left[\delta_A(\sigma_t)+r-d_*(t)\right].
\tag{476.6}
$$

Both infima are attained.  In particular, the branch carrying the largest
conditional debt cannot be paired with the marginal surplus of the other
branch.

There is also an exact global minimum on this whole code family.  Put

$$
a_0=\frac{C}{1+q_1}-\alpha[\beta_1+\log(1+q_1)],
\qquad
a_1=\frac{Cq_1}{1+q_1}-\alpha\log(1+q_1),
$$

$$
b_{\rm pure}=E_0-\alpha\ell+
\min_{-1\le z\le1}(Kz^2+Lz).
$$

Then

$$
\inf_{\rho\ {
m in\ the\ code\ family}}\Delta(\rho)
 =\min(a_0,a_1)+b_{\rm pure},
\tag{476.7}
$$

and the minimum is attained at a prefix endpoint and its optimal pure last
qubit.  It is strictly positive at finite fields.

*Proof.*  On the code support,

$$
W^*(e\otimes I)W=0,
\qquad W^*(Z\otimes e)W=\langle\xi_0,e\xi_0\rangle I_2.
$$

The second identity uses both
$\langle\xi_1,e\xi_1\rangle=-\langle\xi_0,e\xi_0\rangle$ and the
opposite prefix eigenvalues supplied by the actual signed $Z$-string.  It
would be false after replacing the signed generator by an unsigned one.
Powers of $\rho$ remain on this support.  The two earlier joint mixed
traces vanish, and both last joint mixed traces equal
$|\langle\xi_0,e\xi_0\rangle|^2=(1-z^2)/4$, even for complex $c$ and
singular $H$.  The marginal mixed traces are the two terms in (476.2).
The partial trace gives last occupation $(1+mz)/2$, while the spectral
entropy is $S(H)$, not the entropy of that occupation diagonal.  This
proves (476.2)–(476.5).

Direct differentiation gives

$$
R''(t)=-\frac{s(1-s)R(t)}{t^2(1-t)^2}<0
\qquad(0<t<1).
\tag{476.8}
$$

Together with $R(0)=R(1)=0$ and $R>0$ in the interior, this proves the
two-branch assertion and (476.6), including attainment.  For a pure $H$,
the full expression is

$$
\Delta=t a_0+(1-t)a_1+E_0-\alpha\ell+Kz^2+L(2t-1)z.
\tag{476.9}
$$

It is affine in $t$, so minimizing first in $t$ and then in $z$
proves (476.7).  The one-mode Wu inequality at the actual field,
coefficient monotonicity, and nonnegativity of relative entropy give
$b_{\rm pure}\ge0$ and $a_0,a_1\ge0$.  Strictness follows from
$\alpha\le1/2$, $C\ge2$, $\log(1+q_1)<q_1$, and
$1+q_1\le2$, which give $a_1>q_1/2>0$.  Also $a_0\ge a_1$: if
$a=e^{-\beta_1/p}$, $b=e^{-\beta_1/p'}$, and $q_1=ab$, then the
actual one-mode coefficient satisfies

$$
\tau_1-h=\frac{(a+b)(1+q_1)-4q_1}{1-q_1^2}\ge0
$$

by $a+b\ge2\sqrt{q_1}$; increasing the cap only lowers $\alpha$.  At
$\beta_1=0$ the two endpoint terms agree.  This proves strict positivity
for all finite fields and real $p>1$.  $\square$

### 476.3. A globally sharp code factor at actual odds $(16,64)$

Now set

$$
p=3,\qquad \beta_1=12\log2,\qquad \beta_2=B=18\log2,
$$

so the actual cube-root Gibbs odds are

$$
q_1=2^{-12}=\frac1{4096},\qquad q_2=2^{-18}=\frac1{262144}.
$$

They are unequal, and the cap is attained by the second field.  Put

$$
h=\frac{(1-2^{-6})(1-2^{-12})}{1-2^{-18}},
\qquad
\alpha=\frac{9h}{4\cdot18\log2},
$$

$$
k=\frac{2^{-6}+2^{-12}}{1+2^{-18}},\qquad
\tau=\frac{1-2^{-18}}{1+2^{-18}},\qquad
\theta=\frac{\tau-h}{k},
$$

$$
A_2=\frac{C(\tau-h)^2}{4k},\qquad
A_0=\alpha\ell-\frac C2+\frac{Ck}{4},qquad
\varepsilon=-(A_0+A_2),\qquad b=\frac{4A_2}{\alpha}.
$$

Here $C=9/4$, $0<\theta<1$, and the outward rational replay certifies

$$
\frac15<b<\frac{201}{1000},\qquad \varepsilon>0.
$$

The unclipped optimum is therefore $z_t=-\theta(2t-1)$, and

$$
d_*(t)=\alpha h_2(t)+A_0+A_2(2t-1)^2
 =\alpha\bigl[h_2(t)-bt(1-t)\bigr]-\varepsilon.
\tag{476.10}
$$

**Theorem 476.2 (sharp whole-code linear payment).**  There is a unique
$t_*\in(1/32,1/2)$ solving

$$
F(t_*):=d_*'(t_*)R(t_*)-d_*(t_*)R'(t_*)=0.
\tag{476.11}
$$

The smallest real $\Gamma$ for which

$$
E_2(\rho)+\Gamma R(\rho)\ge
\alpha D_{\rm rel}(\rho\Vert\sigma_t\otimes d_2)
$$

holds on the entire coherent code family is

$$
\Gamma_{\rm code}=\frac{d_*(t_*)}{R(t_*)}.
\tag{476.12}
$$

The exact dyadic intervals certified by `rational-replay.json` are

$$
\frac{3652599225021436889417}{18889465931478580854784}<t_*<
\frac{7305198450042873778849}{37778931862957161709568},
$$

$$
\frac{1125774027591318586496414081913980173}
 {664613997892457936451903530140172288}
 <\Gamma_{\rm code}<
\frac{562887013795659293251016426826820817}
 {332306998946228968225951765070086144}.
$$

In particular,

$$
1.693876<\Gamma_{\rm code}<1.693877,qquad
t_*=0.19336699291929256550\ldots,qquad
\Gamma_{\rm code}=1.69387649246214275477\ldots.
$$

The exact full-code minimum from (476.7) is positive; the replay gives

$$
\frac1{2000}<\inf_{\rm code}\Delta<\frac{53}{100000},
$$

with the enclosed value $0.00051375630046176132255\ldots$.

*Proof of global optimality and uniqueness.*  Set $u=t(1-t)$.  The
outward rational checks give

$$
d_*(1/2)>0,\qquad F(1/32)>0,\qquad F(1/2)<0.
\tag{476.13}
$$

For $t\le1/32$, if $d_*(t)\le0$, then $d_*'>0$ and $R'>0$ give
$F>0$.  If $d_*(t)>0$, the two weighted monomials in (476.2) give
$R'/R\le(2/3-t)/u$, and hence

$$
\frac{uF}{R}\ge \alpha\left[-\frac t3\log t
 +\frac23(1-t)\log(1-t)+bu\left(t-\frac13\right)
 +\frac{\varepsilon}{\alpha}\left(\frac23-t\right)\right]
$$

$$
\ge \alpha t\left[\frac{\log(1/t)}3-\frac23-\frac b3\right]>0.
\tag{476.14}
$$

Here $\log(1-t)\ge-t/(1-t)$, $b<1$, and $\log32>10/3$.

On $[1/32,1/2]$, differentiation gives

$$
\frac{F'}{R}=d_*''+\frac{2}{9}\frac{d_*}{u^2},
$$

$$
\frac{uF'}{\alpha R}
 =\frac29\frac{h_2(t)}u-1-\frac29b+2bu
 -\frac29\frac{\varepsilon/\alpha}{u}.
\tag{476.15}
$$

The quotient $h_2(t)/[t(1-t)]$ decreases on $(0,1/2]$.  One direct
proof writes $x=1-2t$ and expands

$$
h_2(t)=\log2-
\sum_{n\ge1}\frac{x^{2n}}{2n(2n-1)}.
$$

After division by $t(1-t)$, the coefficients are positive tails, so the
quotient increases with $x$, equivalently decreases with $t$.  On the
three closed bands

$$
[1/32,1/20],\qquad [1/20,1/8],\qquad [1/8,1/2],
$$

monotonicity and the outward logarithm intervals bound the right side of
(476.15) above by, respectively,

$$
-\frac{4573}{10^6},\qquad -\frac{71749}{10^6},\qquad
-\frac{178443}{10^6},
$$

so $F'<0$ on the whole remaining interval.  Thus the signs in (476.13)
and the tail result (476.14) isolate exactly one zero.  The ratio
$d_*/R$ increases before it and decreases after it.

For $t>1/2$, $d_*$ is symmetric while
$R(t)>R(1-t)$, because $q_1^{1/3}>q_1^{2/3}$.  A positive numerator
therefore gives a smaller ratio than its reflection; a nonpositive numerator
cannot maximize the positive ratio.  The endpoints have
$R=0$ and $d_*=-\varepsilon<0$.  This proves global optimality.
Equation (476.5) gives the payment inequality and its attainment at the pure
state with $t=t_*$, $z=-\theta(2t_*-1)$.  The full minimum is the exact
matched value (476.7), not a conditional minimum.  $\square$

### 476.4. Faithful four-spectrum separation at the same unequal odds

The following orbit calculation is the specialization of IV.197–199.  It
keeps the actual odds $(16,64)$ and the signed jumps.  Let

$$
T=4132,
$$

and let the columns of the Gaussian-rational unitary $V$ be

$$
V_{:,0}=\left(\frac35,0,0,\frac{4i}{5}\right),\qquad
V_{:,1}=\left(\frac{4i}{5},0,0,\frac35\right),
$$

$$
V_{:,2}=\left(0,\frac5{13},\frac{12(3+4i)}{65},0\right),\qquad
V_{:,3}=\left(0,-\frac{12(3-4i)}{65},\frac5{13},0\right).
$$

Set

$$
M=V\operatorname{diag}(16,1,2,3)V^*,qquad
\rho_0=\frac{M^3}{T},qquad
\rho_U=(I\otimes U)\rho_0(I\otimes U)^*,\quad U\in U(2).
$$

Every $\rho_U$ is faithful with distinct positive spectrum

$$
\left(\frac{4096}{4132},\frac1{4132},\frac8{4132},\frac{27}{4132}\right).
$$

The original observable realizing it is

$$
X_U=D^{-1/6}\rho_U^{1/3}D^{-1/6}>0,
$$

so no singular-support convention is used in this separation.

For the inherited orbit formula, write $F_j=Z\otimes\sigma_j$ for the
three Pauli matrices and put

$$
H_{j\ell}=\operatorname{Tr}(\rho_0^{s}F_j\rho_0^{1-s}F_\ell),
\qquad A=\operatorname{Re}H,qquad b_z=\operatorname{Im}H_{xy}.
$$

Let $\lambda_-\le\lambda_+$ be the eigenvalues of the $xy$-block of
$A$, let $\lambda_z=A_{zz}$, and set

$$
m=2(\rho_0{}_B)_{00}-1,qquad
d=\frac{q_2^{1-s}-q_2^s}{1+q_2},qquad
K=\frac{Ck}{4},
$$

where $\rho_0{}_B=\operatorname{Tr}_1\rho_0$.  If
$n\in S^2$ is defined by $U^*ZU=n\cdot\sigma$, then the exact
conditional orbit is

$$
Q(\rho_U)=c_0+K,n^TAn+L_0n_z,
$$

$$
c_0=R+C/2-K\operatorname{Tr}A
 -\alpha[S(\sigma)-S(\rho_0)+\ell],
$$

$$
L_0=\frac{(C\tau-\alpha\beta_2)m-Cdb_z}{2}.
\tag{476.16}
$$

This is the IV.197–199 azimuth elimination written with the actual signed
last jump.  For fixed $z=n_z$, the transverse quadratic has extrema
$(1-z^2)\lambda_-$ and $(1-z^2)\lambda_+$.  Hence the attained extrema
over the entire physical orbit are

$$
Q_{\min}=c_0+K\lambda_-
 +\min_{-1\le z\le1}\left[K(\lambda_z-\lambda_-)z^2+L_0z\right],
$$

$$
Q_{\max}=c_0+K\lambda_+
 +\max_{-1\le z\le1}\left[K(\lambda_z-\lambda_+)z^2+L_0z\right].
\tag{476.17}
$$

The full orbit minimum is exactly

$$
\min_{U\in U(2)}\Delta(\rho_U)=\delta_A(\sigma)+Q_{\min}.
\tag{476.18}
$$

Both extrema are attained by actual qubit rotations.  The replay gives
$\lambda_z=1>\lambda_+>\lambda_->0$, so explicitly

$$
z_*=-\frac{L_0}{2K(1-\lambda_-)},qquad
Q_{\min}=c_0+K\lambda_--\frac{L_0^2}{4K(1-\lambda_-)},qquad
Q_{\max}=c_0+K+|L_0|.
$$

**Theorem 476.3 (faithful compensated orbit).**  At the same real exponent
and actual unequal root odds $(16,64)$, the outward rational replay proves

$$
\frac{55}{1000}<R<\frac{56}{1000},qquad
\frac{33}{100}<\delta_A(\sigma)<\frac{332}{1000},
$$

$$
-\frac{45}{1000}<Q_{\min}<-
\frac{44}{1000},qquad
-\frac{32}{1000}<Q_{\max}<-
\frac{31}{1000},
$$

$$
\min_U\Delta(\rho_U)>\frac7{25},qquad
\frac95<\Gamma_{\rm orbit}:=1-\frac{Q_{\min}}R<\frac{181}{100}.
\tag{476.19}
$$

The more precise certified enclosures are

$$
R=0.05536509687624874984076988\ldots,
$$

$$
\delta_A=0.3309649924734558055991878\ldots,qquad
Q_{\min}=-0.04459897131057307321688725\ldots,
$$

$$
Q_{\max}=-0.03165544221544922777522407\ldots,qquad
\min_U\Delta=0.2863660211628827323823006\ldots,
$$

$$
\Gamma_{\rm orbit}=1.805543091711011323131183\ldots.
$$

Consequently $Q(\rho_U)<0$ for every $U\in U(2)$, but the full
physical deficit $\Delta(\rho_U)=\delta_A+Q(\rho_U)$ is positive for every
$U$.  The orbit's optimal payment factor is strictly larger than the sharp
coherent-code factor in Theorem 476.2.

*Proof and exact checks.*  Direct Gaussian-rational multiplication gives

$$
(\rho_0)_{A,00}=\frac{316746}{872885},qquad
(\rho_0)_{B,00}=\frac{1255679}{3491540},
$$

$$
L_s(\rho_0,J_1)=\frac{210677}{1745770},qquad
L_{1-s}(\rho_0,J_1)=\frac{12121}{174577},
$$

$$
H=
\begin{pmatrix}
171207/872885 & 14256/872885+38297i/1745770 & 0\\
14256/872885-38297i/1745770 & 133191/872885 & 0\\
0&0&1
\end{pmatrix}.
$$

The first two quantities in (476.19) follow from the exact prefix formula
(476.2) and the actual marginal entropy.  The eigenvalues of the $xy$
block and (476.17) then give the two conditional extrema and (476.18); all
logarithms and the square root of the rational discriminant are enclosed by
outward dyadic rational intervals.  This is an optimization over the entire
orbit, not a finite sample of rotations.

For the literal original-observable readback, put

$$
\widetilde G=\operatorname{diag}(1,8,4,32),qquad
\widetilde M_U=(I\otimes U)M(I\otimes U)^*,qquad
\widetilde X_U=\widetilde G^{-1}\widetilde M_U\widetilde G^{-1}.
$$

The physical $G$ is the positive scalar
$[4097\cdot262145]^{-1/6}$ times $\widetilde G$.  For each literal signed
jump, the replay evaluates the original generator with rates
$2/(1+u_i^3)$ and $2u_i^3/(1+u_i^3)$, $u_1=16,u_2=64$, and obtains
the same rational energies as (476.16).  It then evaluates the entropy from
the four actual eigenvalues and $\operatorname{Tr}(\rho\log D)$ from the
actual occupation diagonal of $\log D$.  The density does not commute with
$D$, so this is quantum relative entropy, not diagonal Shannon entropy.

An explicit genuinely complex orbit member uses

$$
\zeta=\frac{3+4i}{5},\qquad
U=\begin{pmatrix}4/5&-3\overline\zeta/5\\3\zeta/5&4/5\end{pmatrix}.
$$

In the occupation frame,

$$
\operatorname{Im}(\rho_{01}\rho_{12}\rho_{20})
 =-\frac{4279657159008}{72769217325390625}\ne0.
\tag{476.20}
$$

The cycle is invariant under diagonal occupation rephasing.  The replay also
checks $[\rho,Z\otimes Z]\ne0$,
$[\rho,I\otimes\rho_B]\ne0$, and $[\rho,D]\ne0$.  Since $\rho_B$ is
nondegenerate, the second commutator excludes a last-mode classical
decomposition of the type used in IX.472.  The state is faithful, genuinely
complex, and outside the rank-two/repeated-middle/equal-actual-odds
hypotheses mentioned in the preceding continuation.  This does not exclude
other published sufficient regions.  $\square$

### 476.5. Replay, provenance, and physical scope

The portable checker is the local `replay.py`; it uses only Python's standard
library, Gaussian rational matrices, exact integer/Fraction comparisons,
outward dyadic intervals on a $2^{120}$ grid, 80-term positive atanh
logarithm series with a geometric tail, and exact integer square/cube-root
bounds.  Running

```text
python3 -B replay.py
```

returned `PASS: global sharp coherent-code constant, exact matched full
deficit, and full complex orbit.`  The run independently rechecked the
three-band strict curvature bounds and unique Wronskian zero, the code-support
power identities, the literal signed-generator readback, the actual
noncommutative marginal/full deficit, and the entire faithful orbit.

The replay read the fixed Theory checkout
`/Users/macstudio/omega/trureturing-source-theories` at
`c4643c87c452d22f73e199c5bd49ccd0b5d2461b`.  The inspected IX and IV source
files have replay hashes

$$
\operatorname{SHA256}(\mathrm{IX})=
\texttt{6f68a34aecc6c2adb9d1fe068bca56607887008e0a1c27ba815d36e2f3646ed7},
$$

$$
\operatorname{SHA256}(\mathrm{IV})=
\texttt{cb3eab03dd34f149a4b4061835dd0247e8a798f3e98c49bd1f3c6e608076eb76}.
$$

The local proof and replay hashes are

$$
\operatorname{SHA256}(\texttt{proof.txt})=
\texttt{653f9ef8f992a79f899154f1c481313ba07321806ada95f6a8ea1b2a19db4d9e4},
$$

$$
\operatorname{SHA256}(\texttt{replay.py})=
\texttt{1eb30a1047d57207a66238f11254d15fd79e9f766527c8e6f8233ec8a5710e95}.
$$

The source attribution remains Wu, arXiv:2610.33686v1, Conjecture 3.14 and
Remark 3.15, equations (3.54)–(3.55).  Theorem 476.1, Theorem 476.2 and
Theorem 476.3 are repo-derived and are not Lean/kernel proofs, official Wu
acceptance, or a resolution of the original conjecture.  In particular, the
negative conditional values in (476.19) are compensated by the actual
positive prefix deficit in the full quantity; they are not counterexamples to
Wu's full inequality.  The remaining arbitrary signed-system, arbitrary
actual-field and arbitrary complex-input quantifiers remain open.

## 追加锚（本行以下为增补区）


## 477. Exact complex two-block interpolation, matched physical surplus, and a faithful open ball for Wu's original (3.54)

This appendix continues §476. It uses the physical-field normalization of
IX.470–471, the last-classical comparison of IX.472.1–472.2, and the exact
signed-prefix identity of IX.474 and IX.476.1. The last-qubit orbit and
two-corner phase mechanism are inherited from IV.197–208; IV.249–250
already treat a coherent occupation block before the final rotation and
the obstruction to independent spectral permutations. The new deduction
here supplies the physical endpoint signs for two independently assigned
block spectra, matches the resulting full deficit to the same state's
actual marginal surplus, and proves a quantitative neighborhood in the
full complex matrix space. It also includes every faithful opening of
the coherent code of IX.476.2 by two independently chosen positive
complement weights. It is not another rank-two projection or two-level
spectrum reduction (compare §32B of the reference-and-control manuscript
and §§33–36 of the rank-two/unequal-temperature manuscript).

The append-only source anchor is
`d2fb59c00b4d7646e97beb096fe93e88f6392274`, manuscript
`docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IX.md`
in `/Users/macstudio/omega/trureturing-source-theories`. Existing sections,
equation conventions, authorship and source attribution are retained.

### 477.1. Original physical convention and the reused endpoint theorem

Use ordinary traces and natural logarithms, and retain the literal CAR
jumps

$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_1=e\otimes I,\qquad J_2=Z\otimes e.
$$

For any real $p>1$, set $s=1/p$, $p'=p/(p-1)$ and $C=pp'/2$.
For finite actual fields $\beta_i\ge0$ and a finite common cap
$B\ge\max(\beta_1,\beta_2)$, put

$$
\eta_i=e^{-\beta_i},\qquad
d_i=\frac{\operatorname{diag}(\eta_i,1)}{1+\eta_i},\qquad
D=d_1\otimes d_2,
$$

$$
\alpha=
\frac{pp'\sinh(B/(2p))\sinh(B/(2p'))}{B\sinh(B/2)},
\qquad \alpha(0)=\frac12.
$$

For a density $\rho$, define

$$
L_t(\rho,J)=\operatorname{Tr}(\rho^tJ\rho^{1-t}J^*),\qquad
v_i=\operatorname{Tr}(\rho J_iJ_i^*),
$$

$$
E_i(\rho)=\frac{C}{1+\eta_i}
\left[v_i+\eta_i(1-v_i)
-\eta_i^sL_{1-s}(\rho,J_i)-\eta_i^{1-s}L_s(\rho,J_i)\right],
$$

$$
\Delta(\rho)=E_1(\rho)+E_2(\rho)
-\alpha D_{\rm rel}(\rho\Vert D).
\tag{477.1}
$$

This is the normalized physical form of Wu's original (3.54), with the
coefficient (3.55), not an independently relaxed entropy/energy model.
The original positive observable is

$$
X=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)}.
$$

Homogeneous mass rescaling multiplies the original deficit by that same
positive mass. The actual jumps, fields, Gibbs reference and exponent
remain coupled throughout.

The precise endpoint input is IX.472.1–472.2: for any complex orthonormal
last-qubit basis $\xi_0,\xi_1$,

$$
\rho=\sum_b\pi_b\sigma_b\otimes|\xi_b\rangle\langle\xi_b|,
\qquad \tau=\sum_b\pi_b|\xi_b\rangle\langle\xi_b|,
$$

$$
\Delta(\rho)\ge
\sum_b\pi_b\delta_1(\sigma_b)+\delta_2(\tau)\ge0.
\tag{477.2}
$$

Each one-mode deficit uses its actual field and the same $\alpha$.
Earlier mixed traces split along the last labels. In the last mixed
trace the remaining factor is
$\operatorname{Tr}(\sigma_b^tZ\sigma_c^{1-t}Z)\in[0,1]$,
by positivity and Schatten Hölder. Thus its negative coefficient gives
the required comparison with the actual last marginal. Entropy splits
over the same orthogonal labels. Wu's one-mode Theorem 3.1 and the
cap comparison in IX.472 give the final sign. Zero weights follow by
continuity. This recalls the exact reused argument rather than assuming
that independently assigned spectra have a known endpoint sign.

### 477.2. Actual block trace identity and the favorable phase sector

Let $U=(\xi_0,\xi_1)\in U(2)$ and order the physical basis as

$$
u_0=|0,\xi_0\rangle,\quad u_1=|1,\xi_1\rangle,\quad
v_0=|0,\xi_1\rangle,\quad v_1=|1,\xi_0\rangle.
$$

In this order take $\rho=H\oplus K$, where

$$
H=\mu I+(\lambda-\mu)P,\qquad
K=\chi I+(\nu-\chi)T,
$$

$$
\lambda\ge\mu\ge0,\quad \nu\ge\chi\ge0,\quad
\lambda+\mu+\nu+\chi=1.
$$

Here $P,T$ are rank-one orthogonal projections, redundant and arbitrary
when the corresponding block is scalar. Write

$$
w=P_{00},\quad v=T_{00},\quad z=P_{01},\quad y=T_{01},\qquad
|z|^2=w(1-w),\quad |y|^2=v(1-v),
$$

$$
A_t=\lambda^t-\mu^t,\qquad B_t=\nu^t-\chi^t.
$$

For example,

$$
(H^t)_{00}=w\lambda^t+(1-w)\mu^t,\quad
(H^t)_{11}=(1-w)\lambda^t+w\mu^t,\quad
(H^t)_{01}=A_tz.
\tag{477.3}
$$

Write the actual conjugated lowering operator as

$$
U^*eU=\begin{pmatrix}a&d\\f&-a\end{pmatrix}.
$$

The two actual jumps in the ordered basis are

$$
J_1=E_{0,3}+E_{2,1},\qquad
J_2=\begin{pmatrix}
aI_2&\operatorname{diag}(d,-f)\\
\operatorname{diag}(f,-d)&-aI_2
\end{pmatrix}.
\tag{477.4}
$$

Both scalar diagonal blocks in $J_2$ require the negative CAR string
and $\operatorname{Tr}(U^*eU)=0$. In particular the relative minus signs
in (477.4) must not be dropped. Define

$$
F=\operatorname{Re}(d\overline f\,\overline z y),\qquad
G_t=A_tB_{1-t}+A_{1-t}B_t.
$$

The exact actual mixed traces, for $0<t<1$, are

$$
L_t(\rho,J_1)
=(H^t)_{00}(K^{1-t})_{11}+(K^t)_{00}(H^{1-t})_{11},
\tag{477.5}
$$

$$
\begin{aligned}
L_t(\rho,J_2)={}&|a|^2
+|d|^2\left[(H^t)_{00}(K^{1-t})_{00}
+(K^t)_{11}(H^{1-t})_{11}\right]\\
&+|f|^2\left[(H^t)_{11}(K^{1-t})_{11}
+(K^t)_{00}(H^{1-t})_{00}\right]-2G_tF.
\end{aligned}
\tag{477.6}
$$

For clarity, the unrestricted algebra behind the last term is the sum
of the two cross-block traces

$$
\operatorname{Tr}(H^tD_0K^{1-t}D_0^*)+
\operatorname{Tr}(K^tF_0H^{1-t}F_0^*),\qquad
D_0=\operatorname{diag}(d,-f),\quad F_0=\operatorname{diag}(f,-d).
$$

Their off-diagonal entries sum to $-2G_tF$. The self contribution is
$|a|^2\{\operatorname{Tr}(H^tH^{1-t})+
\operatorname{Tr}(K^tK^{1-t})\}=|a|^2$.
Consequently (477.6) is an actual block trace identity, not a bound
obtained by optimizing an independent phase variable.

Replace $P$ and $T$ independently by $\operatorname{diag}(1,0)$ or
$\operatorname{diag}(0,1)$, preserving $U$ and both assigned block
spectra. Call the four physical endpoints $\rho_{ij}$ and put

$$
p_0=w,\ p_1=1-w,\quad q_0=v,\ q_1=1-v,\qquad
\mathcal B(w,v)=\sum_{i,j=0}^1p_iq_j\Delta(\rho_{ij}),
$$

$$
\kappa=\frac{C(\eta_2^s+\eta_2^{1-s})}{1+\eta_2}>0.
$$

**Theorem 477.1 (exact interpolation and all-real physical sign sector).**
For every real $p>1$, all finite nonnegative actual fields and every
finite common cap as above,

$$
\boxed{\quad\Delta(\rho)=\mathcal B(w,v)+2\kappa G_sF.\quad}
\tag{477.7}
$$

All four endpoint deficits are nonnegative. Hence $F\ge0$ implies
$\Delta(\rho)\ge0$. If either corner is zero or either block has zero
spectral gap, the interference vanishes and every last rotation and
phase is covered. The four eigenvalues can be arbitrary and distinct.

*Proof.* Equations (477.3), (477.5) and the diagonal terms in (477.6)
are their independent endpoint averages. The affine occupations have
the same property. Every endpoint has the same full spectrum, so the
intrinsic spectral entropy is constant. The Gibbs logarithm depends
only on the actual occupations and therefore interpolates too. The
two negative mixed-trace coefficients in (477.1) turn the correction
$-2G_sF$ into the **positive** correction $+2\kappa G_sF$.

If an endpoint's block diagonals are $(h_0,h_1)$ and $(k_0,k_1)$,
that endpoint is exactly

$$
\operatorname{diag}(h_0,k_1)\otimes|\xi_0\rangle\langle\xi_0|
+\operatorname{diag}(k_0,h_1)\otimes|\xi_1\rangle\langle\xi_1|.
\tag{477.8}
$$

Use (477.2), with weights $h_0+k_1$, $k_0+h_1$ and the corresponding
normalized displayed prefix blocks. Thus each endpoint has the actual
last-classical sign. Finally $G_s\ge0$ by the ordered block spectra.
Continuity, with $0\log0=0$, includes singular and scalar blocks.
$\square$

When both gaps and $z,y,d,f$ are nonzero, variation of the relative
corner phase makes $F$ a nonzero cosine: the sufficient sector covers
exactly a closed half-circle. On the adverse half-circle the exact
remaining condition is

$$
2\kappa G_s(-F)\le\mathcal B(w,v).
\tag{477.9}
$$

The theorem does not assert that (477.9) always holds. The phase solver
itself was already present in IV.197–208; the endpoint signs used here
come from IX.472.1–472.2.

### 477.3. Matched surplus of the same physical marginal

The actual prefix marginal is

$$
\sigma=\operatorname{Tr}_2\rho
=\operatorname{diag}(H_{00}+K_{00},H_{11}+K_{11}).
$$

Retain exactly the signed-prefix payment of IX.474 and IX.476.1:

$$
\begin{aligned}
R(\rho)=\frac{C}{1+\eta_1}\big[&
\eta_1^s\{L_{1-s}(\sigma,e)-L_{1-s}(\rho,J_1)\}\\
&+\eta_1^{1-s}\{L_s(\sigma,e)-L_s(\rho,J_1)\}\big]\ge0.
\end{aligned}
$$

With $\delta_A(\sigma)=E_1(\sigma;e)-\alpha
D_{\rm rel}(\sigma\Vert d_1)$, put

$$
Q_{\rm cond}(\rho)=E_2(\rho)+R(\rho)
-\alpha D_{\rm rel}(\rho\Vert\sigma\otimes d_2).
$$

The exact entropy chain rule gives

$$
\Delta(\rho)=\delta_A(\sigma)+Q_{\rm cond}(\rho).
\tag{477.10}
$$

**Theorem 477.2 (matched physical recovery).** Under precisely the
fields and real exponents of Theorem 477.1,

$$
Q_{\rm cond}(\rho)=\mathcal B(w,v)+2\kappa G_sF-\delta_A(\sigma).
\tag{477.11}
$$

In the favorable sector,

$$
\max\{0,-Q_{\rm cond}(\rho)\}\le\delta_A(\sigma).
$$

When the conditional term is negative, the exact unpaid remainder
after this actual marginal surplus pays its debt is
$\mathcal B+2\kappa G_sF\ge0$. An explicit lower surplus is obtained
by substituting (477.2), with the conditionals in (477.8), into
$\mathcal B$.

*Proof.* Substitute (477.7) into (477.10) and use the one-mode sign for
$\delta_A$. No conditional minimum is paired with a different state's
marginal. In particular the actual marginal entropy is not replaced
by an independent endpoint average. $\square$

### 477.4. A two-coherent-corner fixture and a full faithful ball

Specialize only in this subsection to $p=3$ and actual root odds
$(u_1,u_2)=(16,64)$:

$$
\beta_1=12\log2,\qquad \beta_2=B=18\log2,\qquad
\eta_1=1/4096,\qquad\eta_2=1/262144.
$$

Take

$$
P=|v\rangle\langle v|,\quad v=(3/5,4i/5)^T,\qquad
T=|t\rangle\langle t|,\quad t=(5/13,12(3-4i)/65)^T,
$$

$$
U=\begin{pmatrix}3/5&-4/5\\4i/5&3i/5\end{pmatrix}.
$$

In the reordered code/complement basis form the positive root matrix
$(I+15P)\oplus(2I+T)$; convert to occupation coordinates, then
conjugate by $I\otimes U$ to obtain $M$. Set

$$
\rho_0=M^3/4132,\qquad
\operatorname{spec}(\rho_0)=(4096,1,27,8)/4132.
\tag{477.12}
$$

Both corners are nonzero. The exact actual phase and interference are

$$
F=\frac{82944}{2640625}>0,\qquad
G_{1/3}=\frac{(16-1)(3^2-2^2)+(16^2-1)(3-2)}{4132}
=\frac{330}{4132},
$$

$$
\kappa=\frac94\frac{1/64+1/4096}{1+1/262144},\qquad
\Delta(\rho_0)-\mathcal B=2\kappa\frac{330}{4132}
\frac{82944}{2640625}>0.
\tag{477.13}
$$

Exact outward rational evaluation gives

$$
\delta_A(\sigma_0)>\frac{327}{1000},\qquad
Q_{\rm cond}(\rho_0)<-\frac{42}{1000},\qquad
\Delta(\rho_0)>\frac{28}{100},\qquad
\min\operatorname{spec}(\sigma_0)>\frac13.
\tag{477.14}
$$

Indicative values, not used for certificate decisions, are
$R=0.05434813597299\ldots$,
$\delta_A=0.32839701568266\ldots$,
$Q_{\rm cond}=-0.04261556363265\ldots$ and
$\Delta=0.28578145205001\ldots$.

**Theorem 477.3 (faithful full-matrix neighborhood).** Every trace-one
complex Hermitian $\rho$ with

$$
h=\|\rho-\rho_0\|_{\rm op}\le\frac1{10000}
$$

is faithful, has four distinct eigenvalues, and satisfies

$$
\boxed{\quad\Delta(\rho)>\frac14,\qquad
Q_{\rm cond}(\rho)<-\frac1{100},\qquad
\delta_A(\operatorname{Tr}_2\rho)>\frac8{25}.\quad}
\tag{477.15}
$$

In particular the strict-radius ball is an open set in all 15 real
trace-one Hermitian directions. There is no block, parity, phase,
fixed-marginal or fixed-spectrum restriction on this ball.

*Proof.* Weyl's inequality and the rational comparisons

$$
\frac1{4132}-\frac1{10000}>\frac1{8192},\qquad
\frac7{4132}>\frac2{10000}
\tag{477.16}
$$

give positivity and distinctness on the whole closed ball and its
straight segments. Trace one bounds all eigenvalues above by one.
For $A,B\ge mI$ and $0<t<1$, the resolvent representation gives

$$
\|A^t-B^t\|_{\rm op}\le t m^{t-1}\|A-B\|_{\rm op}.
\tag{477.17}
$$

Indeed, in
$x^t=(\sin\pi t/\pi)\int_0^\infty
\lambda^{t-1}x(x+\lambda)^{-1}\,d\lambda$,
the resolvent identity bounds the difference integrand by
$\lambda^t(m+\lambda)^{-2}\|A-B\|$; its integral is the scalar
derivative $tm^{t-1}$. No commutativity assumption enters.

For $m=1/8192$, the sum of the two constants in (477.17) at
$t=1/3,2/3$ is less than $192$. One exact check is
$8192^{1/3}<21$, giving $(21^2+2\cdot21)/3=161<192$.
Telescoping the mixed traces, using dimension four and $\|J_i\|=1$,
therefore yields

$$
|L_t(\rho,J_i)-L_t(\rho_0,J_i)|<768h.
$$

The occupation projection has rank two, so its trace changes by at
most $2h$. The two mixed-trace coefficient sums satisfy

$$
\frac{1/16+1/256}{1+1/4096}<\frac1{15},\qquad
\frac{1/64+1/4096}{1+1/262144}<\frac1{60}.
$$

Consequently the total energy changes by at most

$$
\frac94\left[4+768\left(\frac1{15}+\frac1{60}\right)\right]h
=153h.
\tag{477.18}
$$

On $[1/8192,1]$, $|(x\log x)'|<10$, since $\log2<7/10$.
Weyl bounds the intrinsic entropy change by $40h$.
Also $\|\log D\|<23$: $\beta_1+\beta_2<21$ and the two
$\log(1+\eta_i)$ terms sum to less than two. The field trace changes
by less than $4\cdot23h=92h$. Using $0<\alpha\le1/2$ gives

$$
|\Delta(\rho)-\Delta(\rho_0)|<219h.
\tag{477.19}
$$

For $\sigma=\operatorname{Tr}_2\rho$,
$\|\sigma-\sigma_0\|\le2h$, and (477.14) implies $\sigma\ge I/4$.
The sum of the two power constants in (477.17), now at $m=1/4$,
is less than $8/3$. For example $4^{1/3}<8/5$ gives
$((8/5)^2+2(8/5))/3=48/25<8/3$.
Dimension-two telescoping bounds each marginal mixed-trace change
by $(32/3)h<11h$. The marginal energy therefore changes by less than

$$
\frac94\left(2+\frac{11}{15}\right)h=\frac{123}{20}h.
$$

On $[1/4,1]$, $|(x\log x)'|\le1$, so the intrinsic marginal entropy
changes by at most $4h$. Since $\|\log d_1\|<10$ and
$\|\sigma-\sigma_0\|_1\le4h$, its field trace changes by less than
$40h$. Thus

$$
|\delta_A(\sigma)-\delta_A(\sigma_0)|<29h,\qquad
|Q_{\rm cond}(\rho)-Q_{\rm cond}(\rho_0)|<248h,
\tag{477.20}
$$

the second bound following from the exact identity (477.10). Finally,

$$
\frac{28}{100}-\frac{219}{10000}>\frac14,\qquad
-\frac{42}{1000}+\frac{248}{10000}<-\frac1{100},\qquad
\frac{327}{1000}-\frac{29}{10000}>\frac8{25}.
$$

Together with (477.14), these prove (477.15). The ball's sign is for
the original full deficit even though its prefix-paid conditional
term is uniformly negative. $\square$

### 477.5. Reproducible exact certificate and remaining scope

The accompanying research artifacts are `proof.txt`, `replay.py` and
the owner's passed `replay-output.txt`. Reproduce the certificate with

```text
python3 -B replay.py
```

The dependency is SymPy. The universal symbolic check expands (477.4)
with unrestricted complex $a,d,f$ and corner variables, and verifies
the two literal-jump identities as polynomial identities. It also
checks the projector relation $|z|^2=w(1-w)$ that makes each self
trace spectral and hence constant. This proves continuum interpolation;
the 48 additional physical cases at $p=2,3,4,6$, including singular and
scalar blocks, are coordinate checks and not a replacement for the
all-real-$p$ proof.

For explicit reproduction of (477.14), use the root matrix in (477.12).
The permutation from the displayed code/complement order to occupation
indices is $(0,3,1,2)$. Gaussian-rational matrix multiplication gives
$M,M^2,M^3$ and $\rho_0=M^3/4132$ exactly. At $s=1/3$ compute

$$
L_s(\rho_0,J_i)=\frac{\operatorname{Tr}(MJ_iM^2J_i^*)}{4132},
\qquad
L_{1-s}(\rho_0,J_i)=\frac{\operatorname{Tr}(M^2J_iMJ_i^*)}{4132}.
$$

Take $v_i$ and $\sigma_0$ from that same rational matrix. Compute the
full entropy from the four eigenvalues in (477.12), not from the
occupation diagonal. The reference trace is exactly

$$
-\operatorname{Tr}(\rho_0\log D)
=\sum_i\left[3v_i\log u_i+\log(1+u_i^{-3})\right].
$$

For cap root odds $u=64$, the coefficient used by the replay is exactly

$$
\alpha=\frac94\frac{(1-u^{-1})(1-u^{-2})}{1-u^{-3}}
\frac1{3\log u}.
$$

These formulas produce the actual energies, relative entropy,
marginal surplus and $R=E_1(\rho_0)-E_1(\sigma_0;e)$, followed by
$Q_{\rm cond}=\Delta-\delta_A$ (also checked directly using the
conditional relative entropy). The four physical endpoints are
recomputed separately, and (477.13) is checked with its rational
positive correction.

All nonrational evaluations use outward dyadic intervals on a
$2^{150}$ grid. For a positive rational $x$, reduce
$x=2^kq$ with $1\le q\le2$, put $z=(q-1)/(q+1)$ and use

$$
\log q=2\sum_{j=0}^{95}\frac{z^{2j+1}}{2j+1}+\varepsilon,
\qquad
0\le\varepsilon\le\frac{2z^{193}}{193(1-z^2)}.
$$

Add $k\log2$ with interval arithmetic. Each root bracket is obtained
by binary search on the same dyadic grid and verified by exact integer
power comparisons. Interval operations round outward after every
operation; every acceptance comparison is rational. Thus (477.14),
the positive endpoint values and the prerequisites of (477.16)–(477.20)
are reproducible without floating-point acceptance tests. The analytic
resolvent proof supplies the noncommuting continuum estimates; the
finite replay alone is not claimed to prove an operator theorem.

The replay also checks a separate one-corner opening with root blocks
$I+15P$ and $\operatorname{diag}(2,3)$ and the same $U$. Its actual
prefix marginal is $\operatorname{diag}(1854,3311)/5165$. Its entire
last-qubit orbit, reduced to the exact quadratic in $v=|U_{01}|^2$,
has

$$
-\frac1{20}<\min_UQ_{\rm cond}\le\max_UQ_{\rm cond}<-
\frac3{100},\qquad \min_U\Delta>\frac{28}{100},
$$

with minimizing $v=274541941/751171460$. The partial-transpose
test is the exact inequality
$(4096-1)^2(9/25)(16/25)>8\cdot27$; both local Hermitian
commutator coefficient matrices have rank three. These are additional
physical checks, separate from the two-corner ball certificate.

The owner reports that the exact replay passed, ending with
`PASS: exact signed interpolation, favorable-phase closure, and actual matched marginal payment.`
The manuscript pin above identifies the publication base. The older
source-search revision mentioned in `proof.txt`, and the working-file
SHA-256 values emitted by `replay.py`, describe that research's actual
consulted bytes; they are not asserted to certify the pinned commit.

Wu retains attribution for arXiv:2610.33686v1, Conjecture 3.14 and
Remark 3.15, equations (3.54)–(3.55), the signed model and the one-mode
theorem. Theorems 477.1–477.3 are repo-derived analytic deductions with
exact replay, not Lean/kernel proofs or official acceptance. The
all-real-$p$ theorem also applies at benchmark root odds $(2,16)$;
the numerical ball is at $(16,64)$ and $p=3$. No assertion is made
that the ball avoids every previously sufficient region. A generic
$U(4)$ eigenframe need not have the two-block-plus-last-rotation form,
and the adverse-phase debt (477.9) is not universally bounded here.
The full-matrix conclusion removes those structural restrictions
only inside the stated ball. Negative $Q_{\rm cond}$ values are paid
by the same state's actual marginal surplus and are not counterexamples
to the full original inequality. The unrestricted signed-system,
actual-field, exponent and complex-input quantifiers of Wu's original
(3.54) remain open.

## 追加锚（本行以下为增补区）

## 478. Every-positive-temperature obstruction to the exact prefix-paid cubic Wu split, including a near-heat full-matrix ball

This appendix continues IX.477 at the read-only Theory source pin
`600e06b53817a4078631085485a272fb3a9f8c95`, manuscript
`docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IX.md`.
The source ends with §477 and its terminal append anchor. Append this
section after that anchor, retaining all existing bytes and attribution.
IX.474 supplies the exact signed prefix payment, IX.475–477 supply the
earlier cold conditional obstructions and matched-surplus interpretation,
and IX.477.17 supplies the noncommuting continuity argument reused below.

The equal-actual-odds cubic sign is already established for every complex
positive semidefinite input by Theorem 33.1 of
[the rank-two and unequal-temperature volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md).
No new sign theorem for that covered class is claimed. The additional
result is failure of the exact prefix-paid conditional inequality at
every finite strictly positive inverse temperature, with faithful
correlated separable states of four distinct nonpaired eigenvalues.
The near-heat scaling has an exact quartic coefficient and a quantitative
ball in all 15 real trace-one complex Hermitian directions. A common
upper cap permits unequal actual fields; §33 does not settle that wider
class. An obstruction in its equal-actual-field subcase already excludes
the proposed universal conditional proof route for that wider class.

### 478.1. The original signed functional and its actual marginal

Use occupation order $00,01,10,11$, ordinary traces, natural logarithms,
and exponent $p=3$. For finite real root odds $r>1$, set

$$
\begin{gathered}
\beta=3\log r,\qquad \eta=r^{-3},\qquad
d=\frac{\operatorname{diag}(\eta,1)}{1+\eta},\qquad D=d\otimes d,\\
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_1=e\otimes I,\qquad J_2=Z\otimes e,\qquad C=\frac94,\\
\alpha(r)=\frac{3(r^2-1)}{4(r^2+r+1)\log r},\qquad \alpha(1)=\frac12.
\end{gathered}
$$

For a density $\rho$ put

$$
\begin{aligned}
L_t(\rho,J)&=\operatorname{Tr}(\rho^tJ\rho^{1-t}J^*),
&v_i&=\operatorname{Tr}(\rho J_iJ_i^*),\\
E_i(\rho)&=\frac{C}{1+\eta}
\left[v_i+\eta(1-v_i)-r^{-1}L_{2/3}(\rho,J_i)
-r^{-2}L_{1/3}(\rho,J_i)\right],\\
\Delta(\rho)&=E_1(\rho)+E_2(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
\tag{478.1}
$$

These are IX.477.1 at equal attained actual fields and Wu's original
(3.54)–(3.55) at exponent three. Each density is realized by the original
positive observable $X=D^{-1/6}\rho^{1/3}D^{-1/6}$. A homogeneous mass
rescaling multiplies the original deficit by that positive mass.
In §33.1 the two displayed CAR jumps have the labels interchanged;
at equal actual fields their summed generator and full deficit are
exactly the same as (478.1).

Let $\sigma=\operatorname{Tr}_2\rho$, and let $E_A(\sigma)$ be the
one-mode energy with jump $e$, field $\beta$ and coefficient $\alpha$.
Retain the entire actual prefix payment:

$$
\begin{aligned}
R(\rho)&=E_1(\rho)-E_A(\sigma)\ge0,\\
\delta_A(\sigma)&=E_A(\sigma)-\alpha D_{\rm rel}(\sigma\Vert d),\\
Q(\rho)&=E_2(\rho)+R(\rho)
-\alpha D_{\rm rel}(\rho\Vert\sigma\otimes d),\\
\Delta(\rho)&=\delta_A(\sigma)+Q(\rho).
\end{aligned}
\tag{478.2}
$$

The nonnegative payment and entropy chain rule are the inherited
IX.474 and IX.477.10 identities. The obstruction below is $Q<0$.
The full original $\Delta$ remains strictly positive.

### 478.2. Exact complex family and an obstruction at every positive temperature

For any $|\omega|=1$, define

$$
X_\omega=\begin{pmatrix}0&\omega\\\overline\omega&0\end{pmatrix},
\qquad
M=(I+cX_\omega)\otimes|0\rangle\langle0|
+r(I-d_0X_\omega)\otimes|1\rangle\langle1|,
$$

$$
0<c,d_0<1,\qquad
N=1+3c^2+r^3(1+3d_0^2),\qquad T=2N,\qquad \rho=M^3/T.
\tag{478.3}
$$

Here $d_0$ is a scalar, distinct from the Gibbs matrix $d$.
The positive root eigenvalues are $1\pm c,r(1\pm d_0)$.
The density is faithful and separable. Its two normalized prefix blocks
have opposite nonzero $X_\omega$ components, so it is correlated.
Its actual marginal and occupations are

$$
\sigma=\frac{I+uX_\omega}{2},\qquad
u=\frac{3c+c^3-r^3(3d_0+d_0^3)}{N},\qquad
v_1=\frac12,\qquad v_2=\frac{1+3c^2}{N}.
\tag{478.4}
$$

Literal multiplication with the signed jumps gives

$$
\begin{aligned}
T L_{1/3}(\rho,J_1)=T L_{2/3}(\rho,J_1)
&=1+c^2+r^3(1+d_0^2),\\
T L_{1/3}(\rho,J_2)&=2r^2(1+d_0^2+2cd_0),\\
T L_{2/3}(\rho,J_2)&=2r(1+c^2+2cd_0).
\end{aligned}
\tag{478.5}
$$

All unit complex phases are included: conjugation by
$\operatorname{diag}(\omega,1)\otimes I$ transports $X_1$ to
$X_\omega$, commutes with $D$, multiplies $J_1$ by a unit scalar and
preserves $J_2$. Thus it preserves every energy, entropy and marginal
functional in (478.2). This proves the phase quantifier independently
of the replay's particular Gaussian-rational phase.

Put

$$
\begin{gathered}
A=\frac{r^{-1}+r^{-2}}{1+r^{-3}}=\frac{r}{r^2-r+1},\qquad
l=\frac{1+c^2+r^3(1+d_0^2)}{2N},\\
H(x)=(1+x)^3\log(1+x)+(1-x)^3\log(1-x),\\
g(x)=\frac{(1+x)\log(1+x)+(1-x)\log(1-x)}2,\\
f(x)=\frac{(1+x)^{1/3}(1-x)^{2/3}
+(1-x)^{1/3}(1+x)^{2/3}}2,\qquad m=\frac{1+f(u)}4.
\end{gathered}
$$

The exact formulas, including full spectral entropy and the actual
marginal entropy, are

$$
\begin{aligned}
E_1&=C(1/2-Al),
&E_2&=\frac{9(c-d_0)^2}{(1+r^{-3})T},
&R&=CA(m-l),\\
D_{\rm cond}&:=D_{\rm rel}(\rho\Vert\sigma\otimes d)
=\frac{3[H(c)+r^3H(d_0)]}{2N}
-\log\frac{N}{1+r^3}-g(u),\\
Q&=\frac{9(c-d_0)^2}{(1+r^{-3})T}+CA(m-l)-\alpha D_{\rm cond}.
\end{aligned}
\tag{478.6}
$$

In particular, the signed last energy is exactly zero when $d_0=c$.
Replacing $J_2$ by the unsigned $I\otimes e$ would destroy that
cancellation. The field terms cancel in the conditional entropy in
(478.6) because the same physical $r$ occurs in the second root block
and in $d$; no reference state has been varied independently.

**Theorem 478.1 (every finite positive temperature).** For every finite
real $r>1$ and every $|\omega|=1$, all sufficiently small $c>0$ in
(478.3) with $d_0=c+c^3$ give

$$
Q(\rho)<0<\Delta(\rho).
\tag{478.7}
$$

The densities are faithful, correlated and separable, with four distinct
eigenvalues that are not a product of two positive two-level spectra.

*Proof.* First set $d_0=c$ and write

$$
v=\frac{3c+c^3}{1+3c^2},\qquad
\tau=\frac{r^3-1}{r^3+1},\qquad \sigma_v=\frac{I+vX_\omega}{2}.
$$

Then $\rho=a\sigma_v\otimes|0\rangle\langle0|
+bZ\sigma_vZ\otimes|1\rangle\langle1|$, with
$a=(1+r^3)^{-1}$, $b=r^3a$. Its last marginal is exactly $d$,
$E_2=0$, $E_1=E_A(\sigma_v)$, and its full relative entropy is
$D_{\rm rel}(\sigma_v\Vert d)$. Its actual prefix marginal is
$\sigma_{-\tau v}$. Writing $\delta(v)=\delta_A(\sigma_v)$, an even
function, (478.2) therefore gives

$$
\begin{aligned}
Q&=\delta(v)-\delta(\tau v),\\
\delta(v)&=\delta(0)+\frac{A-2\alpha}{4}v^2
+\left(\frac{7A}{108}-\frac{\alpha}{12}\right)v^4+O(v^6).
\end{aligned}
\tag{478.8}
$$

For every $r>1$ one has $A<2\alpha$. Indeed, with $t=\log r>0$,
clearing positive denominators makes this exactly

$$
\begin{aligned}
F(t)&=3\sinh t(2\cosh t-1)-t(2\cosh t+1)\\
&=\sum_{n\ge1}\frac{6\cdot4^n-4n-5}{(2n+1)!}t^{2n+1}>0.
\end{aligned}
\tag{478.9}
$$

The first numerator is $15$ and successive increments are
$18\cdot4^n-4>0$. This is a convergent entire-series proof, not a
temperature grid check. Since $v=3c+O(c^3)$, at each fixed finite $r>1$,

$$
Q=\frac94(A-2\alpha)(1-\tau^2)c^2+O(c^4)<0
\tag{478.10}
$$

for sufficiently small positive $c$. All functions in (478.6) are
real analytic near $c=d_0=0$. Their first derivatives vanish there,
so replacing $d_0=c$ by $c+c^3$ changes $Q$ only by $O(c^4)$;
$E_2$ itself is $O(c^6)$. The negative quadratic coefficient persists.

For fixed $r>1$ and small $c$, the roots have order
$1-c<1+c<r(1-d_0)<r(1+d_0)$. Their extreme-minus-middle product is

$$
(1-c)r(1+d_0)-(1+c)r(1-d_0)=2rc^3>0.
\tag{478.11}
$$

Cubing and dividing by $T^2$ preserves this strict sign for the density
eigenvalue products. A sorted product of two positive two-level spectra
necessarily satisfies $\lambda_1\lambda_4=\lambda_2\lambda_3$,
so this spectrum is nonpaired. Finally, §33.1 gives strict full
positivity: $\rho\ne D$, since its first empty occupation is $1/2$
whereas that of $D$ is $a<1/2$. The original observable is consequently
off the scalar equality ray. $\square$

### 478.3. The near-heat quartic coefficient and its precise optimization domain

**Theorem 478.2 (near-heat scaling).** Fix real $k>0$, put $h=r-1>0$,
and in (478.3) choose

$$
c=kh,\qquad d_0=kh+h^3.
$$

For sufficiently small $h$ these are faithful correlated separable
densities with four distinct nonpaired eigenvalues, and

$$
\begin{aligned}
Q(\rho_h)&=\frac{15}{8}(k^4-k^2)h^4+O_k(h^5),\\
\Delta(\rho_h)&=\frac9{16}h^2+O_k(h^3),\qquad \rho_h\longrightarrow I_4/4.
\end{aligned}
\tag{478.12}
$$

The quartic coefficient has the exact minimum $-15/32$ within this
fixed-$k$ scaling family, attained at $k=1/\sqrt2$:

$$
\frac{15}{8}(k^4-k^2)
=-\frac{15}{32}+\frac{15}{8}(k^2-1/2)^2.
\tag{478.13}
$$

In particular $Q<0$ for every fixed $0<k<1$ and all sufficiently
small $h>0$. This is not a global optimization over all densities.

*Proof.* The logarithmic singularity in $\alpha(1+h)$ is removable
using $\log(1+h)/h$. The exact local expansions are

$$
\begin{gathered}
A(e^t)=1-t^2+O(t^4),\qquad
\alpha(e^t)=\frac12-\frac{t^2}{12}+O(t^4),\\
f(v)=1-\frac49v^2-\frac{28}{243}v^4+O(v^6),\qquad
g(v)=\frac{v^2}{2}+\frac{v^4}{12}+O(v^6),\\
H(c)=5c^2+\frac12c^4+O(c^6).
\end{gathered}
$$

At $d_0=c$, (478.8) gives $v=3kh+O(h^3)$ and $\tau=O(h)$.
The quadratic term contributes $-15k^2h^4/8$ and the quartic term
contributes $15k^4h^4/8$. The opening $d_0-c=h^3$ contributes
no term through degree four. This also follows directly by Taylor
expansion of (478.6), as checked symbolically for unrestricted real $k$.
At $r=1$, the quadratic part of $Q(c,d_0)$ is
$9(c-d_0)^2/8$; its derivative vanishes on $d_0=c$, which makes
the opening's effect $O_k(h^5)$ or smaller. The constant qubit deficit is

$$
\delta(0)=\frac98(1-A)-\alpha\log\cosh(3\log r/2)
=\frac9{16}h^2+O(h^3).
$$

Together with (478.8) and analyticity this gives the full-deficit
coefficient in (478.12). The extreme roots are $1-c,r(1+d_0)$ for
small $h$, and their product defect is $2rh^3>0$ before cubing.
The two middle roots differ by
$(1-2k)h-kh^2-h^3-h^4$, which is nonzero for all sufficiently
small $h$ for every fixed $k>0$, including $k=1/2$.
Equation (478.13) proves the asserted minimum. $\square$

For the separate exact specialization $k=1/2$, the replay also checks

$$
Q=-\frac{45}{128}h^4+\frac{15}{32}h^5
+\frac{2541}{1280}h^6+O(h^7).
\tag{478.14}
$$

Thus no positive-temperature interval accumulating at heat can make
$Q\ge0$ universal after the full actual prefix payment.

### 478.4. An exact finite witness and a ball with varying actual marginals

Choose in (478.3)

$$
r=\frac{101}{100},\quad c=\frac1{200},\quad
d_0=\frac{5001}{1000000},\quad \omega=\frac{3+4i}{5},
\qquad \rho_0=M^3/T.
\tag{478.15}
$$

The sorted root spectrum is exactly

$$
\left(\frac{199}{200},\frac{100494899}{100000000},
\frac{201}{200},\frac{101505101}{100000000}\right).
$$

The four density eigenvalues are the cubes of these rationals divided
by $T=\operatorname{Tr}M^3$. Outward rational arithmetic certifies

$$
\begin{gathered}
-\frac4{10^9}<Q(\rho_0)<-\frac3{10^9},\qquad
\frac1{20000}<\Delta(\rho_0)<\frac1{15000},\qquad
\delta_A(\sigma_0)>\frac1{20000},\\
R(\rho_0)>0,\qquad E_2(\rho_0)>0,\qquad D_{\rm cond}(\rho_0)>0,\\
\min\operatorname{spec}\rho_0>\frac15,\qquad
\min_i(\lambda_{i+1}-\lambda_i)>\frac1{100000},\\
\lambda_1\lambda_4-\lambda_2\lambda_3>\frac1{10000000},\qquad
\operatorname{Cov}_{\rho_0}(X_\omega\otimes I,I\otimes Z)>\frac1{100}.
\end{gathered}
\tag{478.16}
$$

The eigenvalues here are increasing. Both physical energies and the
actual prefix payment are retained; this point has strictly positive
last energy, unlike the paired baseline used to derive (478.8).

**Theorem 478.3 (full complex matrix ball).** Every trace-one complex
Hermitian matrix $\rho$ with

$$
z=\|\rho-\rho_0\|_{\rm op}\le10^{-12}
$$

is faithful, correlated, and has four distinct nonpaired eigenvalues.
Using its own actual marginal $\sigma=\operatorname{Tr}_2\rho$ in
(478.2), it satisfies

$$
Q(\rho)<-\frac2{10^9},\qquad
\Delta(\rho)>\frac1{21000}.
\tag{478.17}
$$

The strict-radius ball is open in all 15 real trace-one Hermitian
directions, without block, phase, parity, spectrum or marginal constraints.

*Proof.* The exact rational spectrum also gives
$\lambda_1-10^{-12}>1/5$. Weyl's inequality therefore supplies
$\rho>I/5$ on the ball and every straight segment to its center.
Partial trace gives $\sigma>2I/5$. All density and marginal eigenvalues
are at most one. For $A,B\ge mI$ and $0<t<1$, the resolvent argument
of IX.477.17 gives

$$
\|A^t-B^t\|_{\rm op}\le t m^{t-1}\|A-B\|_{\rm op}.
$$

At the safe common floor $m=1/5$, the sum of these constants for
$t=1/3,2/3$ is less than three: $5^{2/3}<3$ and $5^{1/3}<2$.
Dimension-four telescoping with $\|J_i\|=1$ bounds each joint
mixed-trace change by $12z$. Rank-two occupations change by at most
$2z$. Since $A\le1$, the two energies together change by less than
$63z$. On $[1/5,1]$, $|(x\log x)'|\le1$ because $\log5<2$,
so the intrinsic full entropy changes by at most $4z$.
The centered Gibbs field term changes by at most $4\beta z<z$,
as $\beta=3\log(101/100)<3/100$. With $\alpha\le1/2$ this gives

$$
|\Delta(\rho)-\Delta(\rho_0)|<100z.
\tag{478.18}
$$

For the actual varying marginal,
$\|\sigma-\sigma_0\|_{\rm op}\le2z$. Dimension-two telescoping
then bounds each marginal mixed-trace change by $12z$ and its
occupation change by $2z$. Its energy changes by less than
$(9/4)(2+12)z=31.5z$, its intrinsic entropy by at most $4z$,
and its centered field term by less than $z$. Consequently

$$
|\delta_A(\sigma)-\delta_A(\sigma_0)|<34z,\qquad
|Q(\rho)-Q(\rho_0)|<200z,
\tag{478.19}
$$

where the second bound uses the exact identity (478.2), with no
independently optimized or frozen marginal. Now

$$
-\frac3{10^9}+200\cdot10^{-12}<-\frac2{10^9},\qquad
\frac1{20000}-100\cdot10^{-12}>\frac1{21000}.
$$

Weyl also preserves the consecutive gaps. Each eigenvalue changes by
at most $z$ and remains in $[0,1]$, so the eigenvalue product defect
changes by at most $4z$ and stays nonzero. Norm-one observable
expectations change by at most $4z$; the covariance in (478.16)
therefore changes by at most $12z$ and stays nonzero. Product states
have zero covariance for these local observables, which proves
correlation on the whole ball. $\square$

### 478.5. Exact replay, independent audit, provenance and remaining scope

The supplied research artifacts are in the persistent directory
`/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/complex-phase-mps-20261210/wu-full-remaining`:
`proof.txt`, `replay.py`, `asymptotic.py` and `replay-output.json`.
The ordinary certificate command is `python3 -B replay.py`, requiring
SymPy. The independent audit ran the replay with its output writers
captured in memory and reproduced the supplied JSON exactly, including
the separately asserted sixth-order series. The audited input hashes are

```text
proof.txt          6e2ccf388d386fb7b9fb4af332ab7df49aa27109df1bca34909cf6638b8a14d3
replay.py          545497e0261c5535cd76674817dbef4c7420f9a5e8780b27fec731d3b73ad47f
asymptotic.py      9739f33749e6865a9bf9c7feef9fb682447d7b7fe852ed5a1bed43f1c42efeb0
replay-output.json da1910c45b595356c6ceb0dc940ed00dce913ec01f52cecc7d689c453f4f217c
```

The replay verifies the literal signed complex polynomial traces and
recomputes the finite witness energies directly from the same matrices.
An additional independent audit evaluated Wu's original generator
with $a=(1+r^3)^{-1}$, $b=r^3a$,
$K_J(X)=\{J^*J,X\}/2-J^*XJ$ and rates $2a,2b$.
The original $9/8$ symmetric-embedding expression divided by the root
mass gives exactly

$$
E_1=\frac{3055963450101201103}{18230763394243029547736},\qquad
E_2=\frac{515150500000}{458047930280356117386867},
$$

agreeing with (478.6). In contrast the unsigned last jump gives
$51525353525150500000/458047930280356117386867$ at the same input.
The signed original model is essential to the certificate.

All replay sign decisions use outward dyadic intervals on the
$2^{-200}$ grid. Cube roots are bracketed by exact integer comparisons.
For a positive rational $x=2^kq$, $1\le q\le2$, use
$z=(q-1)/(q+1)$ and

$$
\log q=2\sum_{j=0}^{179}\frac{z^{2j+1}}{2j+1}+\varepsilon,
\qquad
0\le\varepsilon\le\frac{2z^{361}}{361(1-z^2)}.
$$

Range reduction and all arithmetic round outward. The reported
energy/entropy intervals have width less than $2^{-170}$; finite
acceptance comparisons are rational. The unrestricted-$k$ quartic
check is symbolic. Analyticity proves its continuum interpretation,
and the resolvent proof supplies the full noncommuting ball;
neither conclusion rests on sampled perturbations.

The supplied replay records its research pin
`4b377cb8d7a324708a75c71b8180b118f9c814d3`. Read-only exact-pin comparison
verified that IX and the §33 manuscript have identical bytes at that
pin and the requested publication base
`600e06b53817a4078631085485a272fb3a9f8c95`.
Their respective SHA-256 values at both pins are
`5a39d3c8e869f0a0f98291b4559ff7ba1c18f7550c8f7723695692d50b5b29c3`
and `d2047bbd334c0595677f9f6f2077ecd32a7d8542b64fe18eb852a3dcb6a92511`.
The overlap audit read IX.474–477 and §33, searched the pinned Wu
volumes for the conditional and near-heat claims, and distinguished
VII.449's quadratic root-projection obstruction from the exact
actual-marginal subtraction (478.2). The inherited conditional sign
failure, matching identity and ball technique are credited above;
the new claims are the every-positive-temperature quantifier,
nonpaired openings and near-heat coefficient with its finite ball.
This is a scoped repository overlap check, not an exhaustive
outside-literature priority determination.

The independent source check on 10 December 2026 read the official
[arXiv abstract](https://arxiv.org/abs/2610.33686) and
[v1 HTML](https://arxiv.org/html/2610.33686v1).
The submission history lists only v1, submitted 24 October 2026.
Jinsong Wu retains attribution for *Sharp Logarithmic Sobolev
Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
the signed model, Theorem 3.1, (2.4), Conjecture 3.14, and
Remark 3.15 (3.54)–(3.55). The original exact time equation is unchanged:
for real $1<p\le q<\infty$, $e^{-2t}\le B_p(\beta)/B_q(\beta)$.
Here $r$ denotes thermal root odds, not an output norm exponent.

Theorems 478.1–478.3 are repo-derived ordinary mathematical deductions
from the supplied research artifacts, independently audited and
transcribed by Codex using the repository Theory volume template.
The phase family is locally rephasable; no claim of an intrinsic
complex phase invariant is made. The ball admits arbitrary complex
perturbations. No Lean/kernel run, freezing, official acceptance,
oracle consultation or publication is claimed. The negative $Q$
is compensated by the same state's actual positive marginal surplus;
the full original Wu deficit stays positive. The unrestricted
actual-field, exponent, mode-count and signed-system conjecture
retains its original scope.

## 追加锚（本行以下为增补区）

## 479. A sharp four-endpoint full-deficit criterion, an all-phase unequal-field root box, and a uniform complex matrix tube

This section continues IX.477–478 at the read-only Theory source pin
`45b1d91f8dd9cb2052605a3bb2564d8b20841425`. It is an append after the
existing terminal anchor; all preceding manuscript bytes and attribution
are retained. IX.472 supplies the physical last-classical endpoint sign,
IX.477 supplies the exact signed two-block interpolation, and IX.474 and
IX.478 distinguish the full deficit from its prefix-paid conditional
term. The new conclusions are a sharp coupled test for the entire
two-corner orbit, a quantitative continuum region paying both phase
half-circles at unequal actual fields, and a uniform tube in arbitrary
complex Hermitian directions.

The equal-actual-field all-input result of Theorem 33.1 and the
existential all-input near-diagonal continuation of Corollary 34.7 in
[the rank-two and unequal-temperature volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md)
are inherited. That volume's §§35–36 also already give repeated-root
and four-root regions with their own hypotheses. No claim that every
point below escapes every previous sufficient region, or of exhaustive
outside-literature priority, is made.

### 479.1. Root coordinates, actual fields and the original common cap

Use occupation order $00,01,10,11$, ordinary traces and natural
logarithms. The exponent in Wu's original (3.54) is $s=3$; this is
$p=3$ and fractional power $1/p=1/3$ in IX.477. For real finite
$1\le r\le R$, set

$$
\begin{gathered}
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_1=e\otimes I,\qquad J_2=Z\otimes e,\\
q_1=r,\quad q_2=R,\qquad
\beta_1=3\log r,\quad \beta_2=3\log R,\quad
\beta_{\rm cap}=3\log R,\\
d_q=\frac{\operatorname{diag}(1,q^3)}{1+q^3},\qquad
D=d_r\otimes d_R,\qquad G_0=D^{1/6},\\
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\qquad
L_j=\frac{2}{1+q_j^3}K_{J_j}
       +\frac{2q_j^3}{1+q_j^3}K_{J_j^*},\\
\alpha(R)=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\qquad
\alpha(1)=\frac12.
\end{gathered}
\tag{479.1}
$$

Thus the original parameters satisfy
$\mu_j^4=e^{\beta_j}=q_j^3\le e^{\beta_{\rm cap}}$.
The cold actual field attains the cap. Relative to (34.1), only the
mode labels are exchanged: its first jump is the present $J_2$ with
field $R$, and its second is the present $J_1$ with field $r$.
There is no change of signed generator or Gibbs tensor order.

For $X\succeq0$ put $M=G_0XG_0$, $T=\operatorname{Tr}M^3$ and

$$
\begin{aligned}
\mathcal E_j(M)&=\frac98\operatorname{Tr}
  \bigl(M^2G_0L_j(X)G_0\bigr),\\
H_D(M)&=\operatorname{Tr}(M^3\log M^3)-T\log T
             -\operatorname{Tr}(M^3\log D),\\
\Delta(M)&=\mathcal E_1(M)+\mathcal E_2(M)-\alpha(R)H_D(M).
\end{aligned}
\tag{479.2}
$$

This is the original unnormalized (3.54) deficit with coefficient
(3.55), including the $9/8$ symmetric-embedding factor. If $T>0$,
$\rho=M^3/T$ has $H_D(M)=T D_{\rm rel}(\rho\Vert D)$, and
$\Delta_{\rm dens}(\rho):=\Delta(M)/T$ is exactly IX.477.1. Every positive root matrix is
physical through $X=G_0^{-1}MG_0^{-1}$. Its density spectrum consists
of its actual root cubes divided by $T$. Scaling $M$ by $h>0$ scales
$\Delta$ by $h^3$, since the logarithmic scale terms cancel. The
convention $0\log0=0$ includes singular inputs and the zero deficit
at $M=0$.

For later estimates, (34.3)–(34.4) give, in any complex eigenframe $V$
with root eigenvalues $x_i$,

$$
\mathcal E_j(M)=\sum_{i,k}C_{q_j}(x_i,x_k)
                  |(V^*J_jV)_{ik}|^2,\qquad
C_q(x,y)=\gamma_q(qx-y)^2(qx+y),\qquad
\gamma_q=\frac9{4(1+q^3)}.
\tag{479.3}
$$

Equivalently, for any root matrix let
$v_j=\operatorname{Tr}(M^3J_jJ_j^*)$. Then

$$
\mathcal E_j(M)=\gamma_{q_j}\left[q_j^3v_j+T-v_j
 -q_j^2\operatorname{Tr}(M^2J_jMJ_j^*)
 -q_j\operatorname{Tr}(MJ_jM^2J_j^*)\right].
\tag{479.3a}
$$

The jump, Gibbs field, entropy and spectrum always belong to the same
physical input. In particular, none is optimized independently.

### 479.2. The exact coupled criterion for all corner angles and phases

Let $U=(\xi_0,\xi_1)$ be any complex two-by-two unitary. In the ordered
basis

$$
u_0=|0,\xi_0\rangle,\quad u_1=|1,\xi_1\rangle,\quad
v_0=|0,\xi_1\rangle,\quad v_1=|1,\xi_0\rangle,
$$

take the root matrix $M=H\oplus K$, with

$$
\begin{gathered}
H=bI+(a-b)P,\qquad K=dI+(c-d)Q,\qquad
a\ge b\ge0,\quad c\ge d\ge0,\\
w=P_{00},\quad v=Q_{00},\quad z=P_{01},\quad y=Q_{01},\qquad
|z|^2=w(1-w),\quad |y|^2=v(1-v),\\
U^*eU=\begin{pmatrix}a_0&d_0\\f_0&-a_0\end{pmatrix},\qquad
F=\operatorname{Re}(d_0\overline{f_0}\,\overline z y),\\
\mathcal G=(a-b)(c-d)(a+b+c+d),\qquad
\kappa(R)=\frac{9R}{4(R^2-R+1)}.
\end{gathered}
\tag{479.4}
$$

Here $P,Q$ are independent complex rank-one orthogonal projections.
The root spectrum is exactly $(a,b,c,d)$ and
$T=a^3+b^3+c^3+d^3$. Define $D_{ij}$ to be the four full, unnormalized
deficits (479.2) obtained by replacing $P,Q$, independently, by
$\operatorname{diag}(1,0)$ for label zero and
$\operatorname{diag}(0,1)$ for label one, keeping $U$, the assigned
roots, both actual fields and the cap fixed. These are the same physical
last-classical endpoints as IX.477.8; IX.472 and Wu's one-mode
Theorem 3.1 give $D_{ij}\ge0$.

Applying IX.477.3–477.7 to $\rho=M^3/T$ and multiplying by $T$ gives

$$
\begin{aligned}
\Delta(M)={}&D_{00}wv+D_{01}w(1-v)+D_{10}(1-w)v
                         +D_{11}(1-w)(1-v)\\
&+2\kappa\mathcal G F.
\end{aligned}
\tag{479.5}
$$

Indeed $TG_{1/3}$ in IX.477 is
$(a-b)(c^2-d^2)+(a^2-b^2)(c-d)=\mathcal G$.
All four endpoints and the interior have the same four density
eigenvalues. Both actual occupations interpolate with the displayed
weights, so the Gibbs contribution interpolates and the intrinsic
entropy is constant. The signed cross term comes from the negative
CAR string of $J_2$; an unsigned replacement is not admissible.

**Theorem 479.1 (sharp four-endpoint criterion).** Fix $U$, the assigned
roots and the fields in (479.1). Put

$$
A=D_{00},\quad B=D_{01},\quad C=D_{10},\quad D_*=D_{11},\qquad
k=\kappa\mathcal G|d_0f_0|.
$$

Then the full original deficit is nonnegative for every pair of corner
angles $w,v\in[0,1]$ and all complex corner phases if and only if

$$
\boxed{\quad k\le\sqrt{AD_*}+\sqrt{BC}.\quad}
\tag{479.6}
$$

A strict failure constructs a negative full original deficit. For
strictly positive endpoints, the minimum of
$\Delta(M)/\sqrt{w(1-w)v(1-v)}$ over interior angles and adverse phase is
$2(\sqrt{AD_*}+\sqrt{BC}-k)$, attained at

$$
\frac{w}{1-w}=\sqrt{\frac{D_*C}{AB}},\qquad
\frac{v}{1-v}=\sqrt{\frac{D_*B}{AC}},\qquad
F=-|d_0f_0|\sqrt{w(1-w)v(1-v)}.
\tag{479.7}
$$

*Proof.* Independent corner phases realize the stated adverse value
without changing $U$, any root or any actual field. For interior angles
let $s_0=\sqrt{w(1-w)v(1-v)}$ and

$$
x=\sqrt{\frac{wv}{(1-w)(1-v)}},\qquad
y_0=\sqrt{\frac{w(1-v)}{(1-w)v}}.
$$

These positive variables are independent, because
$w/(1-w)=xy_0$ and $v/(1-v)=x/y_0$. The worst phase in (479.5) gives

$$
\frac{\Delta(M)}{s_0}=Ax+\frac{D_*}{x}+By_0+\frac{C}{y_0}-2k.
\tag{479.8}
$$

Separate AM–GM proves (479.6) and (479.7). Boundary angles follow by
continuity. If an endpoint vanishes, the corresponding infimum is
approached as $x$ or $y_0$ tends to zero or infinity; a strict failure
still yields finite interior witnesses. If $k=0$, nonnegative endpoints
suffice directly, including scalar blocks and extreme last bases.
$\square$

For an exact test without square roots set $U_0=AD_*+BC$. If
$k^2\le U_0$, (479.6) holds automatically. Otherwise it is equivalent to
$4ABCD_*-(k^2-U_0)^2\ge0$. No failed instance of the full-deficit
criterion is claimed here. The criterion itself is valid at every
finite field pair (479.1); the quantitative certificate below has the
narrower domain explicitly stated there.

### 479.3. A quantified unequal-field continuum region with four independent roots

**Theorem 479.2 (all last bases, both corners and all phases).** Suppose

$$
\frac{21}{20}\le R\le\frac65,\qquad 1\le r\le R.
\tag{479.9}
$$

For every $U\in U(2)$ and all independent complex projections $P,Q$ in
(479.4), let the assigned root eigenvalues of $M/h$, where $h>0$ is
the largest root, be $(1,b,c,d)$ with

$$
\left|b-\frac34\right|\le10^{-6},\qquad
\left|c-\frac{24}{25}\right|\le10^{-6},\qquad
\left|d-\frac{33}{50}\right|\le10^{-6}.
\tag{479.10}
$$

Then the original unnormalized deficit satisfies

$$
\Delta(M)>\frac{19}{20000}h^3.
\tag{479.11}
$$

At the central roots $(1,3/4,24/25,33/50)$ the stronger bound is
$\Delta(M)\ge h^3/1000$. Every last-basis phase and both corner phases
are included, on both the favorable and adverse phase half-circles.
The three normalized nonmaximal roots vary independently; $h$ restores
the fourth homogeneous root parameter. The sorted physical density
spectrum is exactly

$$
\frac{(d^3,b^3,c^3,1)}{1+b^3+c^3+d^3}.
\tag{479.12}
$$

The density deficit is $\Delta_{\rm dens}(\rho)=\Delta(M)/T$ with
$T=h^3(1+b^3+c^3+d^3)$; the constants in (479.11) refer to the
unnormalized root functional, not to a different trace convention.

These four levels are positive and distinct. Their normalized root
gaps are at least $39999/10^6$, and $d-bc<-59/1000$ throughout
(479.10). A product of two positive two-level spectra necessarily has
equal extreme and middle products; cubing preserves the strict defect
here. Hence the spectra are nonpaired. The field domain includes
$r=1$, every intermediate warm field under each cap in (479.9), and
strictly unequal actual fields $r<R$. A generic $U(4)$ eigenframe need
not have the block form (479.4); that structural hypothesis remains
part of this theorem.

*Proof of the central-root bound.* By homogeneity take $h=1$, and set

$$
T=\frac{2594107}{1000000},\qquad
\mathcal G=\frac{1011}{4000},\qquad m=\frac1{1000},\qquad
t=|U_{00}|^2\in[0,1].
$$

Only $t$ enters the endpoint deficits, while the remaining phases of
$U$ stay in $F$. Unitarity gives $|d_0f_0|=t(1-t)$.
Here are the complete endpoint polynomials needed for the certificate.
For labels $(i,j)$ put $(h_0,h_1)=(a,b)$ or $(b,a)$ according as
$i=0$ or $1$, and $(k_0,k_1)=(c,d)$ or $(d,c)$ according as
$j=0$ or $1$. Define

$$
\begin{aligned}
v_1&=h_0^3+k_0^3,\\
v_2(t)&=h_1^3+k_0^3+t(h_0^3+k_1^3-h_1^3-k_0^3),\\
L_{11}&=h_0k_1^2+k_0h_1^2,&
L_{12}&=h_0^2k_1+k_0^2h_1,\\
X_1&=h_0k_0^2+k_1h_1^2,&Y_1&=h_1k_1^2+k_0h_0^2,\\
X_2&=h_0^2k_0+k_1^2h_1,&Y_2&=h_1^2k_1+k_0^2h_0,\\
L_{21}(t)&=Y_1+(T-2Y_1)t+(X_1+Y_1-T)t^2,\\
L_{22}(t)&=Y_2+(T-2Y_2)t+(X_2+Y_2-T)t^2.
\end{aligned}
\tag{479.13}
$$

The $v_j$ here are unnormalized empty-occupation masses, and the
$L_{jk}$ are the corresponding unnormalized mixed traces. Directly
from the original generator and full entropy,

$$
\begin{aligned}
E_1&=\gamma_r[r^3v_1+T-v_1-r^2L_{12}-rL_{11}],\\
E_2&=\gamma_R[R^3v_2+T-v_2-R^2L_{22}-RL_{21}],\\
H(t)&=\sum_{x\in\{a,b,c,d\}}x^3\log(x^3)-T\log T
       +T[\log(1+r^3)+\log(1+R^3)]\\
&\hspace{1em}-3\log r\,(T-v_1)-3\log R\,(T-v_2(t)),\\
D_{ij}(t)&=E_1+E_2-\alpha(R)H(t).
\end{aligned}
\tag{479.14}
$$

The finite exact certificate proves, for the central roots only and
throughout (479.9) and $0\le t\le1$,

$$
\begin{gathered}
D_{ij}(t)-m>0\quad(i,j\in\{0,1\}),\\
[D_{00}(t)-m][D_{11}(t)-m]
             -[\kappa(R)\mathcal Gt(1-t)]^2>0.
\end{gathered}
\tag{479.15}
$$

The second condition is a stronger sufficient condition than the sharp
four-endpoint test (479.6), not an equivalent replacement for it.
Its positive-definite matrix

$$
\begin{pmatrix}
D_{00}-m&-\kappa\mathcal Gt(1-t)\\
-\kappa\mathcal Gt(1-t)&D_{11}-m
\end{pmatrix}
$$

on $(\sqrt{wv},\sqrt{(1-w)(1-v)})$ pays the entire worst-phase
interference. The remaining two weights have positive coefficients
$D_{01}-m,D_{10}-m$. All four weights sum to one, so (479.5) gives
$\Delta(M)\ge m$ for every corner angle and phase.

The arithmetic is outward dyadic interval arithmetic with denominator
$2^{100}$; no floating-point sign decides acceptance. For a positive
rational logarithm, reduce by powers of two to $1\le q\le2$, put
$z=(q-1)/(q+1)$ and use

$$
\log q=2\sum_{j=0}^{79}\frac{z^{2j+1}}{2j+1}+\varepsilon,\qquad
0\le\varepsilon\le\frac{2z^{161}}{161(1-z^2)}.
\tag{479.16}
$$

Products use all four endpoint products, and reciprocals exclude zero.
The coefficient $\alpha$ decreases because its inverse is proportional
to $b[\coth(b/6)+\coth(b/3)]$, $b=3\log R$, and each $u\coth u$
increases by $\sinh(2u)>2u$. Also $\kappa'(R)$ has the sign of
$1-R^2$. These give the endpoint enclosures used for both coefficients.

For $p(t)=\sum_{i=0}^na_it^i$, its degree-$n$ Bernstein coefficient is
$B_k=\sum_{i\le k}a_i\binom{k}{i}/\binom{n}{i}$.
The minimum lower coefficient bounds $p$ from below. Exact de Casteljau
subdivision at $1/2$, to depth at most seven, is used when needed.
This proves the four quadratic and one quartic inequalities in
(479.15), with outward rounding in every coefficient operation.

Start from the closed rectangle
$[1,6/5]\times[21/20,6/5]$ in $(r,R)$ and bisect the larger side of
every uncertified cell. Discard only $r_{\rm lower}>R_{\rm upper}$,
which excludes no physical $r\le R$ point. Crossing cells are checked
on their entire rectangle. The terminal construction tested 59,535
physical-intersecting tree nodes and accepted 29,621 closed rectangles,
with an empty queue. Reconstruction discards exactly 294 strictly
nonphysical rectangles and proves coverage without holes. In endpoint
order $00,01,10,11$, followed by the quartic, the minimum positive
certified lower bounds are exactly

$$
\begin{gathered}
\frac{45095809600188115870578324581}{316912650057057350374175801344},\qquad
\frac{487384931768258652675183}{1267650600228229401496703205376},\\
\frac{545392106944279600864041}{1267650600228229401496703205376},\qquad
\frac{71688794676055337955796304281}{1267650600228229401496703205376},\\
\frac{68273464318866264843861}{1267650600228229401496703205376}.
\end{gathered}
\tag{479.17}
$$

Thus the certificate establishes an analytic continuum bound, rather
than a grid of sampled signs.

*Independent-root thickening.* Fix any complex eigenframe, and vary
its roots along a segment in $[3/5,1]$, with all displacements bounded
by $\epsilon>0$. Differentiating (479.3) gives

$$
\partial_xC_q=\gamma_q q(qx-y)(3qx+y),\qquad
\partial_yC_q=-\gamma_q(qx-y)(qx+3y).
$$

For $1\le q\le6/5$ and $3/5\le x,y\le1$,
$|qx-y|\le3/5$ and
$|\partial_xC_q|+|\partial_yC_q|\le6561/1000$.
Each literal jump has total spectral weight
$\operatorname{Tr}(J_jJ_j^*)=2$, so both energies together change by
at most $(6561/250)\epsilon$.
For fixed eigenvectors $\psi_i$, the exact full entropy derivative is

$$
\frac{\partial H_D}{\partial x_i}
=3x_i^2\left[\log\frac{x_i^3}{T}
              -\langle\psi_i,\log D\,\psi_i\rangle\right].
\tag{479.18}
$$

Here $x_i^3/T\ge27/500$ and
$\min\operatorname{spec}D\ge(125/341)^2$.
Both bracketed logarithmic terms lie strictly between $-3$ and zero;
use $e^3>1553/80>500/27$ and $e^{3/2}>29/8>341/125$.
The entropy change is therefore less than $36\epsilon$. Since
$\alpha\le1/2$,

$$
|\Delta(M')-\Delta(M)|
<\frac{11061}{250}\epsilon<45\epsilon.
\tag{479.19}
$$

The bound is uniform in every complex eigenframe. Every segment from
the central roots to (479.10) stays in $[3/5,1]$. Consequently

$$
\Delta(M)>\frac1{1000}-\frac{45}{10^6}
=\frac{191}{200000}>\frac{19}{20000}.
$$

Homogeneity restores $h^3$ and proves (479.11). At the same actual
fields, any larger finite common cap only decreases $\alpha$; since
$H_D\ge0$, all these sign bounds continue to hold. This cap extension
does not enlarge the certified actual-field band. $\square$

### 479.4. A uniform tube in every complex Hermitian direction

**Theorem 479.3 (full complex matrix tube).** Fix any fields (479.9)
and any anchor $M_0$ of Theorem 479.2, with largest root $h$. For any
Hermitian $N\in M_4(\mathbb C)$ satisfying

$$
\|N-M_0\|_{\rm op}\le10^{-7}h,
\tag{479.20}
$$

$N$ is positive definite and its full original physical deficit obeys

$$
\Delta(N)>\frac9{10000}h^3.
\tag{479.21}
$$

There is no block, parity, phase, fixed-spectrum or marginal restriction
on $N$. The strict-radius tube is open in all 16 real Hermitian root
directions. Its normalized densities $N^3/\operatorname{Tr}N^3$ give
open regions in all 15 trace-one directions. Their four eigenvalues
are always the actual eigenvalues of $N$ cubed and divided by
$\operatorname{Tr}N^3$, and remain distinct and nonpaired.

*Proof.* Scale $h=1$. Weyl's inequality and convexity place the whole
segment from $M_0$ to $N$ above $3I/5$ and below operator norm
$L=11/10$. For matrices on this segment with distance $z$, cubic
telescoping bounds an occupation trace against a rank-two projection
by $6L^2z$. Each mixed trace
$\operatorname{Tr}(M^2JMJ^*)$ or
$\operatorname{Tr}(MJM^2J^*)$ changes by at most $12L^2z$.
The general trace polynomial (479.3a) therefore changes across both
modes by at most

$$
2\frac98\left(\frac{11}{10}\right)^2
\left[6\left(\left(\frac65\right)^3+1\right)
       +12\left(\left(\frac65\right)^2+\frac65\right)\right]z
=130.81068z\le131z.
$$

The intrinsic entropy gradient is $3M^2\log(M^3/T)$, of norm less
than $3L^2\cdot4=14.52$, since
$T/(\min\operatorname{spec}M)^3\le4(11/10)^3/(3/5)^3<e^4$.
The Gibbs part has gradient
$-(M^2\log D+M\log D\,M+\log D\,M^2)$, of norm less than
$3L^2\cdot3=10.89$. Dimension-four trace pairing bounds the full
entropy change by at most $4(14.52+10.89)z\le102z$. Thus

$$
|\Delta(N)-\Delta(M_0)|\le182z\le200z,
\qquad
\Delta(N)>\frac{19}{20000}-\frac{200}{10^7}
=\frac{93}{100000}>\frac9{10000}.
$$

The root gaps and product defect stated after (479.12) remain strict
under these Weyl perturbations. Congruence by $G_0^{-1}$ realizes the
original positive observable. Cubing and normalization are open on the
positive cone, giving the asserted full density neighborhoods. Restore
the factor $h^3$ by homogeneity. $\square$

### 479.5. An exact complex adverse-phase replay through the original generator

The retained literal-matrix replay uses the central roots and

$$
r=\frac{441}{400},\quad R=\frac{11881}{10000},\quad
t=\frac9{25},\quad w=\frac9{25},\quad v=\frac{25}{169}.
$$

All entries are Gaussian rational. More explicitly, put

$$
\begin{gathered}
\xi=\frac{5+12i}{13},\qquad \omega=\frac{3+4i}{5},\qquad
\omega_2=\overline\xi^{\,2}\omega,\\
U=\begin{pmatrix}3/5&-4\overline\xi/5\\4\xi/5&3/5\end{pmatrix},\qquad
P=pp^*,\quad p=(3/5,4\omega/5)^{\mathsf T},\qquad
Q=qq^*,\quad q=(5/13,12\omega_2/13)^{\mathsf T}.
\end{gathered}
\tag{479.22}
$$

Then

$$
F=-\frac{20736}{528125}
=-|d_0f_0|\sqrt{w(1-w)v(1-v)},\qquad
\operatorname{spec}\rho=
\frac{(287496,421875,884736,1000000)}{2594107}.
\tag{479.23}
$$

The two exact unnormalized physical energies are

$$
\frac{805202498279871}{6327618612250000},\qquad
\frac{102855424014538241049}{1131074796830322500000}.
$$

The full original deficit lies in the outward rational interval

$$
\frac{43049901266267651385465703563}{633825300114114700748351602688}
\ \le\Delta(M)\le\
\frac{10762475316566912846366426055}{158456325028528675187087900672}.
\tag{479.24}
$$

The replay evaluates each energy both by literal signed mixed traces
and directly as $(9/8)\operatorname{Tr}(M^2G_0L_j(X)G_0)$.
Since $\sqrt r=21/20$ and $\sqrt R=109/100$, the scalar factor in
$G_0$ cancels from this expression. The diagonal representative
$\operatorname{diag}(1,109/100,21/20,2289/2000)$ makes the generator
comparison exact rational complex matrix arithmetic; no matrix-power
or eigensolver approximation enters. It also verifies both actual
occupation interpolations, the signed energy interpolation, the adverse
phase, and the entropy from the same four roots.

At this point $D_{01}<k/2$, so the crude condition
$\min D_{ij}\ge k/2$ fails, while the coupled criterion succeeds.
This is only a failure of that crude sufficient bound. It is not a
negative full deficit or a new obstruction to Wu's conjecture.
The separate exact replay `audit-coupling.py` checks the signed
interpolation at $(r,R)=(23/20,6/5)$ with
$U=\bigl(\begin{smallmatrix}3/5&-4\overline\omega/5\\
4\omega/5&3/5\end{smallmatrix}\bigr)$,
$p=(3/5,4i/5)^{\mathsf T}$ and
$q=(5/13,12\omega/13)^{\mathsf T}$, retaining the same central roots.

### 479.6. Exact replay evidence, attribution and the remaining original problem

The persistent research directory is
`/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/jacobi-entropy-q61-wu-20261210/wu`.
It retains `proof.txt`, `audit-coupled.txt`, `certificate.py`, the accepted
rectangles in `certificate.json`, `verify-coverage.py`, `replay.py`,
`audit-coupling.py` and their terminal outputs. In that directory the
original reproduction commands are

```text
python3 -B certificate.py
python3 -B verify-coverage.py
python3 -B replay.py
python3 -B audit-coupling.py
```

The continuum checker and coverage reconstruction use only Python's
standard library; the two literal-matrix replays additionally use
SymPy. The supplied construction and all three accompanying jobs ended
with exit status zero. The present manuscript review independently
recomputed every one of the 29,621 accepted cells using the retained
exact checker, reproduced all five lower bounds (479.17), and
reconstructed the full bisection coverage and its 294 nonphysical
discards. It also reran both literal-matrix scripts and reproduced the
saved JSON outputs exactly. The independent mathematical review traced
the sharp AM–GM criterion, the physical endpoint formulas, the interval
and Bernstein enclosures, the root perturbation estimate and the
noncommuting matrix tube. This is ordinary exact-arithmetic and
analytic evidence, not a Lean/kernel or official acceptance claim.

The audited research bytes have the following SHA-256 values:

```text
proof.txt          4d4bd3d9d079ee8ab92f68bf6c50000abf0d0e0bedfd8e315533eba0487e27ca
audit-coupled.txt  69346f28fbef6e0663363cb21e7b1163add07dda72ed0d7fa12e4cfc241d8463
certificate.py     af45061628c364ae4e1ac54f0b8a337c3a83ba0d91867210a92e4413f534762a
certificate.json   6ae07411a5a7c5db2517cc017aab2a3ef2a0ea2ec3b7bb19f277fa9fd1991459
replay.py          969b38a58d2edf8a1182c976a283c4ab6aa4032ab641676bb8ab234ec8a1d7cf
audit-coupling.py  6559cb8ad7f1207870e636534eaf05bd630f7af3f0535b38417fdb2432a0b450
```

All Theory reads used `GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`.
At the fixed pin, this IX manuscript has SHA-256
`c3c4d489ae0a355c9501b90c428dcd4f325b13e28a9f56628148ddce41883e1c`,
and the rank-two and unequal-temperature volume has SHA-256
`d2047bbd334c0595677f9f6f2077ecd32a7d8542b64fe18eb852a3dcb6a92511`.
Both agree with the supplied research source record. The recorded
original-source check on 10 December 2026 read the official
[arXiv abstract](https://arxiv.org/abs/2610.33686) and
[v1 HTML](https://arxiv.org/html/2610.33686v1); it found only v1,
submitted 24 October 2026, with unchanged fetched bytes. This manuscript
review does not claim an additional exhaustive literature search.

Jinsong Wu retains attribution for *Sharp Logarithmic Sobolev
Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, the
signed model, the symmetric embedding, Theorem 3.1, Conjecture 3.14,
and Remark 3.15, equations (3.54)–(3.55). Theorems 479.1–479.3 are
repo-derived deductions from the supplied proof and independent audit,
reviewed and transcribed by Codex using the Theory volume template.
The endpoint sign and signed interpolation are inherited, not claimed
as new. The finite certificate proves (479.15) only at its fixed
central roots; the independently varying root box and the full complex
tube follow from the analytic estimates (479.19)–(479.21).

For the normalized physical density and its own actual marginal
$\sigma=\operatorname{Tr}_2\rho$, IX.474 and IX.477.10 retain the
identity

$$
\Delta_{\rm dens}(\rho)=\delta_A(\sigma)+Q_{\rm cond}(\rho).
\tag{479.25}
$$

Theorems 479.2–479.3 prove positivity of the left side. They assert no
sign for $Q_{\rm cond}$ and do not freeze or independently optimize
the marginal surplus. IX.478's every-positive-temperature negative
prefix-paid conditional examples therefore remain intact, as do its
positive full deficits. A failed prefix inequality is not a failed
full original inequality.

The unrestricted two-CAR-mode cubic inequality for all complex inputs
at arbitrary separated actual odds remains unresolved here, including
the unrestricted benchmark $(r,R)=(2,16)$. So do the remaining original
quantifiers over finite signed-spin systems, exchange signs, mode
counts, all actual parameters below a finite common cap and exponents
$1<s<\infty$. The original norm-time statement is unchanged: for
$1<p\le q<\infty$,

$$
e^{-2\tau}\le\frac{B_p(\beta)}{B_q(\beta)},\qquad
B_u(\beta)=\frac{\sinh(\beta/(2u'))}{\sinh(\beta/(2u))},\qquad
u'=\frac{u}{u-1},\qquad B_u(0)=u-1.
\tag{479.26}
$$

Here $r,R$ are thermal root odds, not output norm exponents, and
$t=|U_{00}|^2$ is a basis parameter, not semigroup time $\tau$.
A scoped $s=3$ sign theorem does not prove the unrestricted sharp
norm contraction or resolve Conjecture 3.14. No Lean/kernel run,
freezing, official acceptance or publication is claimed by this draft.

## 追加锚（本行以下为增补区）

## 480. A separated-field rank-down tube for the signed two-CAR deficit

Use the full original deficit (479.2) for Wu v1, Conjecture 3.14 and Remark 3.15, equation (3.54) at exponent three. The real finite actual root odds satisfy $1\le r<R$, and the common cap is $3\log R$. Keep the same physical two-block root matrix, both signed jumps, and the four full endpoint deficits $D_{ij}$ in (479.4)–(479.5). The basis $U$, corner angles and both complex phases are unrestricted.

**Theorem 480.1 (A uniform phase bound from warm conditional entropy).** Write $a\ge b>0$ and $c\ge d\ge0$ for the two pairs of roots. Set
$$
 g=\alpha(r)-\alpha(R)>0,\qquad
 P_{\min}=\frac1{1+r^3},\qquad
 \mathcal G=(a-b)(c-d)(a+b+c+d).
$$
If $d^3/(b^3+d^3)\le P_{\min}/2$, then every endpoint satisfies
$$
 D_{ij}\ge \frac{g b^3 P_{\min}^2}{2}.
\tag{480.1}
$$
Consequently $\Delta(M)\ge0$ at every angle and phase whenever
$$
 \kappa(R)\mathcal G\le 4g b^3 P_{\min}^2 .
\tag{480.2}
$$
On the rank-down face $d=0$, (480.1) improves to $D_{ij}\ge g b^3\log(1+r^{-3})$, and the right side in (480.2) can be replaced by $8g b^3\log(1+r^{-3})$. The same conclusions hold with the two root pairs exchanged.

**Proof.** At a last-classical endpoint, each last-basis vector has one coordinate from each root block. In the last-basis branch containing $d$, its partner is $h\in\{a,b\}$. With $T=a^3+b^3+c^3+d^3$, that branch has mass $(h^3+d^3)/T$ and its diagonal warm conditional density has probability $d^3/(h^3+d^3)$ in the $d$ coordinate. The warm Gibbs probability of that coordinate is at least $P_{\min}$. Hence its relative entropy is at least $P_{\min}^2/2$ by Pinsker in the natural-log convention. For $d=0$ the conditional is pure and its entropy relative to the warm Gibbs state is at least $-\log(1-P_{\min})=\log(1+r^{-3})$.

The one-mode inequality at the warm actual cap bounds its energy below by $\alpha(r)$ times that entropy. Evaluating the conditional term at the common cap therefore retains at least $g$ times its relative entropy. By Theorem 472.1 the original last-classical deficit controls the sum of this conditional term, the other warm conditional and the last-mode term. The latter two are nonnegative by Corollary 472.2. Multiplication by $T$ gives (480.1) and its rank-down improvement.

For any complex $U$, the last-jump entries satisfy $|d_0f_0|=|U_{00}|^2(1-|U_{00}|^2)\le1/4$. Thus the adverse coupling $k$ in (479.6) is at most $\kappa(R)\mathcal G/4$. A common endpoint floor $m$ gives $\sqrt{D_{00}D_{11}}+\sqrt{D_{01}D_{10}}\ge2m$. Taking the floors just proved yields (480.2) and its rank-down version. The argument for the exchanged pairs uses the same warm conditional decomposition.

**Proposition 480.2 (A faithful four-root example at unequal fields).** At $(r,R)=(2,16)$, take $(a,b,c,d)=(1,99/100,1/4,1/100)$. Every angle and phase has strictly positive original deficit. The conclusion persists in an open neighborhood of these roots and fields inside $1<r<R$ and the physical two-block orbit.

**Proof.** Here $P_{\min}=1/9$ and $d^3/(b^3+d^3)=1/970300<1/18$. From (479.1) and (479.4),
$$
 g=\frac{213}{1456\log 2}>\frac17,\qquad \kappa(16)=\frac{36}{241}.
$$
The inequality uses $\log 2<1$ and $213/1456>1/7$. The exact rational comparison is
$$
 \frac{36}{241}\left(\frac1{100}\right)\left(\frac{24}{100}\right)
                 \left(\frac94\right)
 < \frac4{7\cdot81}\left(\frac{99}{100}\right)^3.
\tag{480.3}
$$
Thus the two tests of Theorem 480.1 hold strictly. The four endpoints are strictly positive, and Theorem 479.1's strict margin gives strict positivity in the interior angles. At an angle boundary the four positive endpoints are combined with nonnegative weights of sum one and the phase term vanishes. The strict inequalities persist by continuity. All four roots are positive and distinct, and the physical observable is obtained by the congruence in §479.1.

On the collapsed slice $a=b$, the vanishing phase term was already included in Theorem 479.1. Theorem 480.1 gives a quantitative extension to independent moving roots. The example in Proposition 480.2 has ordered middle cube gap $(99/100)^3-(1/4)^3>1/2$, outside the small middle-gap regime of Theorem 36.1, and the physical fields are outside the field box of Theorem 479.2. The full noncollapsed orbit, unrestricted inputs and the sharp time equivalence in Wu's Conjecture 3.14 remain open.

## 追加锚（本行以下为增补区）

## 481. An exact independent-root box at physical odds two and sixteen

Use the signed two-CAR model and unnormalized cubic deficit of §479. The previous tube in §480 pays the phase coupling with warm conditional entropy near a small-root face and a nearly scalar block. The following box allows root gaps of order one. The last basis, corner angles and both complex phases are arbitrary.

**Theorem 481.1 (A full original deficit bound on a rank-opening box).** At actual root odds $(r,R)=(2,16)$, normalize the roots so that
$$
 a=1,\qquad 0\le b\le1/4,\qquad 0\le d\le1/4,\qquad d\le c\le1 .
\tag{481.1}
$$
For all physical $U,P,Q$ of (479.4), put $w=P_{00}$ and $v=Q_{00}$. The original deficit satisfies
$$
 \Delta(M)\ge \frac{wv+(1-w)(1-v)}{32}.
\tag{481.2}
$$
For a common positive scaling of the four roots, multiply the right side by the cube of the scale. This gives one region containing two zero roots, independently opening roots, and four distinct positive roots.

**Proof.** On (481.1), the two opposite endpoint deficits satisfy
$$
 D_{00}(t)>1,\qquad D_{11}(t)>\frac1{16},\qquad 0\le t=|U_{00}|^2\le1 .
\tag{481.3}
$$
The exact certificate below proves these inequalities. The other two endpoints are nonnegative by the physical last-classical theorem in §472. For $0\le b,d\le1/4$ and $d\le c\le1$,
$$
 (1-b)(c-d)(1+b+c+d)\le c(1+c)\le2.
$$
Indeed decreasing $b$ to zero and then decreasing $d$ to zero can only increase that product. Thus $k$ from (479.6) is at most $18/241$, using $t(1-t)\le1/4$ and $\kappa(16)=36/241$. Subtract $1/32$ from the two opposite endpoints in (479.5). Their remaining diagonal factors exceed $31/32$ and $1/32$, and
$$
 \frac{31}{32^2}-\left(\frac{18}{241}\right)^2>0 .
$$
The associated two-by-two matrix with off-diagonal entry $-k$ is positive definite. Evaluate it at $(\sqrt{wv},\sqrt{(1-w)(1-v)})$. This pays the adverse phase term while leaving the subtracted amount and both nonnegative other endpoint terms, proving (481.2).

**Exact interval certificate for (481.3).** Use precisely the endpoint polynomials (479.13)–(479.14) for labels $(i,j)=(0,0)$ and $(1,1)$. Set $S=T\log T-\sum_x x^3\log(x^3)$, with zero terms defined by continuity. In the two polynomials the term $\alpha(R)S$ is constant in $t$. The function $S$ is nondecreasing in each root cube, since its partial derivative is $\log(T/x^3)\ge0$ on positive coordinates and it extends continuously to the faces. On a root box use its lower corner for this term. For the remaining coefficients use interval arithmetic on the root box.

For reproducibility, compute the power coefficients using the following grouping, with the symbols $v_1,v_2,L_{jk}$ from (479.13):
$$
\begin{aligned}
 C_T&=\gamma_r+\gamma_R-\alpha(R)\bigl[\log(1+r^{-3})+\log(1+R^{-3})\bigr],\\
 C_q&=\gamma_q(q^3-1)-3\alpha(R)\log q,\qquad q\in\{r,R\},\\
 P(t)&=\bigl[C_T T+C_r v_1-\gamma_r(r^2L_{12}+rL_{11})+\alpha(R)S\bigr]
       +C_Rv_2(t)-\gamma_R R^2L_{22}(t)-\gamma_R R L_{21}(t).
\end{aligned}
$$
Use the interval lower endpoint of the enclosed $\alpha(R)S$ from the lower corner as a constant. Subtract the specified floor from the constant coefficient of $P$ after its coefficients are formed.

The calculation uses outward dyadic intervals with denominator $2^{100}$. For every scalar interval operation round the lower endpoint down and the upper one up. To evaluate a positive rational logarithm write its argument as $2^j q$ with $1\le q\le2$. For $z=(q-1)/(q+1)$ use the first 80 terms of $2\sum_{k\ge0}z^{2k+1}/(2k+1)$ and an upper remainder $2z^{161}/[161(1-z^2)]$. Add $j\log2$, using the same series at $z=1/3$. This evaluates all logarithms in the fixed coefficients and at the lower corners.

Start with the rectangle $[0,1/4]\times[0,1]\times[0,1/4]$ in $(b,c,d)$, including the whole physical subset $d\le c$. For each box form the interval coefficients of the quadratic polynomials $D_{00}(t)-1$ and $D_{11}(t)-1/16$. For each quadratic with power coefficients $p_0,p_1,p_2$, use Bernstein coefficients $p_0,p_0+p_1/2,p_0+p_1+p_2$. The minimum of their lower endpoints bounds the polynomial below. Whenever the bound is nonpositive, bisect the Bernstein interval at its midpoint by de Casteljau averaging, with at most six bisections on each branch. Accept a root box when both polynomials thereby have positive lower bounds throughout $[0,1]$. Otherwise halve the root coordinate of largest width relative to its initial width, breaking ties in the order $b,c,d$, and apply the same test to both halves.

This exact recursion terminates with 2621 tested boxes and 1311 accepted leaves, with maximum root depth 17. The minimum certified excesses over the asserted endpoint floors, one for each polynomial, are
$$
 \frac{116909221765175874495089161685}{633825300114114700748351602688},
 \qquad
 \frac{13315590597880307893770915}{1267650600228229401496703205376}.
$$
Every split covers its parent, so these bounds prove (481.3) throughout the initial rectangle. The interval computation and independent replay certify the whole physical continuum in (481.1). The proof uses the literal signed deficit (479.2) of [Wu v1, Conjecture 3.14 and equation (3.54)](https://arxiv.org/abs/2610.33686v1). The remaining scope includes variable physical fields away from known regions, the rest of the noncollapsed orbit and the sharp norm/time statement.

## 追加锚（本行以下为增补区）

## 482. A sharp upper simultaneous-charge profile and mixed signed spectral cuts

This append continues §481 at immutable Theory pin
`01a30edfd447a84cc9c557d145f9e78c822be673`. Its new content is the
upper fixed-charge profile below and the simultaneous directed cuts
that exclude an exact nonphysical transition table. The parity-block
and determinant calculus is inherited from IV.267 and the rank-two
volume's §34. The fixed-charge lower minimum follows from [Theory Reference and Control §32B, Theorem 32.4](017_032_REFERENCE_AND_CONTROL.md) and the earlier research
`wu-cubic-unequal-near-diagonal/rank-two-spectral-reduction.txt`
already implies the sharp lower profile by its Spin(6) reduction:
at equal weights its fixed-charge minimum is
$1+\min_{X_w+X_c=1,\ X_j\ge0}\sum_j h_j^2/X_j
=1+(|h_w|+|h_c|)^2$,
with the usual zero conventions. Moreover,
`wu-unequal-2plus2-closure.txt` already proves the exact global
single-mode minimization and full-deficit nonnegativity throughout the
two-mode $2+2$ spectral sector, for every real exponent $s>1$ and
every finite pair of actual fields. Those are credited prior results;
no lower-profile or $2+2$ closure priority is claimed here.

Keep ordinary trace, natural logarithms, occupation order
$00,01,10,11$, and the literal anticommuting jumps
$J_w=e\otimes I$, $J_c=Z\otimes e$, where
$e=|0\rangle\langle1|$ and $Z=\operatorname{diag}(1,-1)$.
For any complex rank-two orthogonal projection $P$, define
$$
\begin{gathered}
 P_j=J_jJ_j^*,\qquad h_j=\operatorname{Tr}(PP_j)-1,
 \qquad q=|h_w|+|h_c|,\\
 D_j=\|[P,J_j]\|_{\rm HS}^2,\qquad D_{\rm cut}=D_w+D_c,\\
 S_j^+=\|PJ_j(I-P)\|_{\rm HS}^2,\qquad
 S_j^-=\|(I-P)J_jP\|_{\rm HS}^2.
 \tag{482.1}
\end{gathered}
$$
These charges are occupations of the spectral cut, not density
occupations or marginal eigenvalues. The CAR give exactly
$S_j^++S_j^-=D_j$ and $S_j^+-S_j^-=2h_j$.

**Theorem 482.1 (sharp upper profile at both prescribed charges).**
The charge domain is precisely $q\le1$, and
$$
 D_{\rm cut}\le F(q):=
 \begin{cases}
 4+2q^2-2\sqrt3\,q,&0\le q\le1/\sqrt3,\\
 3-q^2,&1/\sqrt3\le q\le1.
 \end{cases}
 \tag{482.2}
$$
For every prescribed real pair $(h_w,h_c)$ in that diamond there
is a physical rank-two projection attaining (482.2). There is no
reality, parity, temperature or two-block hypothesis.

**Proof.** In row order $(00,11)\mid(01,10)$ write
$$
 H=2P-I=
 \begin{pmatrix}uI+A&B\\ B^*&-uI+C\end{pmatrix},
 \qquad A=A^*,\ C=C^*,\quad \operatorname{Tr}A=\operatorname{Tr}C=0.
$$
The diagonal equations of $H^2=I$ give $A^2=C^2=v^2I$,
$v\ge0$, and compression gives $|u|+v\le1$. If
$a_z=A_{00}$ and $c_z=C_{00}$, then
$$
 h_w=(a_z+c_z)/2,\quad h_c=(a_z-c_z)/2,\quad
 q=\max(|a_z|,|c_z|)\le v\le1.
$$
The literal signed expansion in IV.267.3, equivalently direct
multiplication by $\sum_j(K_{J_j}+K_{J_j^*})$, gives
$$
 \begin{aligned}
 D_{\rm cut}&=2+2u^2-\operatorname{Re}\det B,\\
 BB^*&=(1-u^2-v^2)I-2uA,\\
 |\det B|&=\sqrt{(1-u^2-v^2)^2-4u^2v^2}.
 \end{aligned}
 \tag{482.3}
$$
Here $K_J(Y)=\{J^*J,Y\}/2-J^*YJ$. The determinant squared
decreases with $v^2$ on the admissible interval, since its derivative
is $-2(1+u^2-v^2)\le0$. Thus
$$
 D_{\rm cut}\le2+2u^2+
 \sqrt{(1-u^2-q^2)^2-4u^2q^2},\qquad
 0\le u^2\le(1-q)^2.
 \tag{482.4}
$$
With $z=1+q^2-u^2$ this is
$4+2q^2-2z+\sqrt{z^2-4q^2}$ on $2q\le z\le1+q^2$.
For $q>0$ its derivative in $z$ is
$-2+z/\sqrt{z^2-4q^2}$, so the maximum is at
$z=4q/\sqrt3$ when $q\le1/\sqrt3$, and at $z=1+q^2$
otherwise. At $q=0$ the bound is $3+u^2\le4$.
This proves (482.2).

For attainment choose $u\ge0$ with
$u^2=1+q^2-4q/\sqrt3$ on the first branch and $u=0$ on
the second. Put
$$
 E=uI+qZ,\qquad
 B=\operatorname{diag}\!\left(
 \sqrt{1-(u+q)^2},-\sqrt{1-(u-q)^2}\right),\qquad
 H=\begin{pmatrix}E&B\\B^*&-E\end{pmatrix}.
 \tag{482.5}
$$
One has $u+q\le1$, so the roots are real; $H^2=I$,
$\operatorname{Tr}H=0$ and $\det B\le0$ give equality.
Independently conjugate the even and odd row planes by
$U_e,U_o\in SU(2)$. The traceless diagonal blocks still have
radius $q$, while their $00$ entries can be chosen as
$h_w+h_c$ and $h_w-h_c$, respectively. Both lie in $[-q,q]$.
The cross block becomes $U_eBU_o^*$, preserving its determinant
and hence $D_{\rm cut}$. Therefore $P=(I+H)/2$ attains the bound
at every prescribed pair, including $q=0,1$. $\square$

**Corollary 482.2 (all mixed directions).** Independently for
$\varepsilon_w,\varepsilon_c\in\{+1,-1\}$,
$$
 S_w^{\varepsilon_w}+S_c^{\varepsilon_c}
 \le\frac{F(q)}2+\varepsilon_wh_w+\varepsilon_ch_c\le2.
 \tag{482.6}
$$
The same upper-profile attainer realizes the first bound in all four
directions at every charge pair. The difference $4-2q-F(q)$ is
$2q(\sqrt3-1-q)$ on the first branch and $(1-q)^2$ on the second;
it is positive for $0<q<1$. Combining this with
$\varepsilon_wh_w+\varepsilon_ch_c\le q$ proves all
four inequalities
$$
 S_w^++S_c^+\le2,\quad S_w^++S_c^-\le2,\quad
 S_w^-+S_c^+\le2,\quad S_w^-+S_c^-\le2
 \tag{482.7}
$$
hold, strictly in the interior $0<q<1$. The constant is sharp:
the parity projections attain it at $q=0$.

For any common complex eigenframe let
$W^j_{ik}=|\langle\psi_i,J_j\psi_k\rangle|^2$, target first.
For every two-element target set $A$, apply (482.7) to
$P_A=\sum_{i\in A}|\psi_i\rangle\langle\psi_i|$, using
$S_j^+(A)=\sum_{i\in A,k\notin A}W^j_{ik}$ and
$S_j^-(A)=\sum_{i\in A,k\notin A}W^j_{ki}$.
Thus all mixed directions hold on all six cuts; complementing
$A$ reverses both signs. This imposes no two-block restriction.
It also refines the older IV.267–268 bound to
$$
 2S_w^++D_c\le F(q)+2h_w\le4.
 \tag{482.8}
$$
On IV.268.3's sharp-slope family,
$h_w=1-2p$, $h_c=0$ and $D_{\rm cut}=3-h_w^2$ near $p=0$,
so its old left side is exactly $4-4p^2$. The new profile preserves
the old sharp linear slope and resolves its quadratic slack.

**Proposition 482.3 (an exact table removed by the mixed cut).**
The specified relaxation consisting of IV.255's balances and shared
pair/loop budgets, all twelve IV.268 rank-two inequalities, the
full continuous IV.270 spectator-Bloch constraints and IV.271's
projected common occupations admits the nonnegative table
$$
 W=C=\frac18
 \begin{pmatrix}
 0&1&1&4\\0&0&3&1\\2&1&0&1\\0&2&0&0
 \end{pmatrix}.
 \tag{482.9}
$$
Its row sums are $a=b=(3/4,1/2,1/2,1/4)$ and its column sums
are $1-a$. Every loop is zero and every shared unordered pair
mass is at most one. For target sets $01,02,03,12,13,23$,
the two old cut expressions both take the values
$4,3,2,2,2,3$, respectively.

Assign all complex loop amplitudes zero. For every $i<k$, writing
$x=W_{ik}$, $y=W_{ki}$ and
$r_{ik}=1-(a_i-a_k)^2-x-y$, direct rational arithmetic gives
$r_{ik}\ge0$ and $r_{ik}^2\ge4xy$. In pair order
$01,02,03,12,13,23$ the remainders are
$(13,9,4,8,9,13)/16$, and the squared margins
$r_{ik}^2-4xy$ are $(169,49,16,16,49,169)/256$.
This verifies the entire
continuous constraint
$(\sqrt{x}+\sqrt{y})^2+(a_i-a_k)^2\le1$ in both modes,
and hence every rational linear Bloch/spectator cut of IV.271.
A common occupation table, with occupation columns $00,01,10,11$,
is
$$
 \frac14\begin{pmatrix}
 2&1&1&0\\1&1&1&1\\1&1&1&1\\0&1&1&2
 \end{pmatrix}.
 \tag{482.10}
$$
It is doubly stochastic and has the required two empty-occupation
sums in each row, proving all projected common-occupation conditions.

Nevertheless, on $A=\{0,1\}$, this relaxed table has
$$
 \begin{gathered}
 S_w^+=S_c^+=9/8,\qquad S_w^-=S_c^-=5/8,\\
 h_w=h_c=1/4,\quad q=1/2,\quad D_{\rm cut}=7/2,\\
 S_w^++S_c^+-2=1/4,\qquad
 D_{\rm cut}-F(1/2)=\sqrt3-1>0.
 \tag{482.11}
 \end{gathered}
$$
Both old rank-two rows on this cut are saturated at four.
The new mixed row therefore removes this exact table, proving strict
strengthening even after all the stated continuous pairwise constraints
are imposed. No common physical eigenframe for (482.9) is possible.
Neither the doubly stochastic table alone nor the older projected
constraints asserted such a realization. This is a relaxation
obstruction, with no negative full-deficit conclusion for a state.

**Four-level consequence with the physical coefficients.** Keep
the full original functional (479.1)–(479.3): for
$1\le r\le R<\infty$, $t_w=r$, $t_c=R$,
$D=d_r\otimes d_R$, $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$,
$G_0=D^{1/6}$, $X\succeq0$, $M=G_0XG_0$ and
$T=\operatorname{Tr}M^3$, with $0\log0=0$,
$$
 \begin{aligned}
 L_j&=\frac2{1+t_j^3}K_{J_j}
       +\frac{2t_j^3}{1+t_j^3}K_{J_j^*},\\
 \mathcal E_j(M)&=\frac98\operatorname{Tr}
       (M^2G_0L_j(X)G_0)
       =\sum_{i,k}C_{t_j}(x_i,x_k)W^j_{ik},\\
 C_t(a,b)&=\gamma_t(ta-b)^2(ta+b),\qquad
 \gamma_t=\frac9{4(1+t^3)},\\
 \Delta(M)&=\sum_j\mathcal E_j(M)-\alpha(R)H_D(M),\qquad
 \alpha(R)=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\quad
 \alpha(1)=\frac12,\\
 H_D(M)&=\operatorname{Tr}(M^3\log M^3)-T\log T
          -\operatorname{Tr}(M^3\log D).
 \end{aligned}
 \tag{482.12}
$$
Both gains, the CAR sign and the common cap $3\log R$ remain physical.
For $T>0$ the density is exactly $\rho=M^3/T$, with spectrum
$x_i^3/T$, and its deficit is $\Delta(M)/T$.

The symmetric cubic-difference coefficient is
$c_t=\gamma_t t(t+1)/2=9t/[8(t^2-t+1)]$, so $c_r\ge c_R>0$.
Using the inherited lower profile and $D_w\ge2|h_w|$ gives
$$
 c_rD_w+c_RD_c\ge
 c_R(1+q^2)+2(c_r-c_R)|h_w|.
 \tag{482.13}
$$
For an arbitrary sorted four-root spectrum
$0\le x_0\le x_1\le x_2\le x_3$, take its upper rank-two
spectral projection $P$, and put $d=x_2-x_1$. The actual symmetric
component of the energy satisfies
$$
 \begin{aligned}
 \mathcal E_{\rm sym}(M)
 &:=\sum_{j,i,k}c_{t_j}(x_i-x_k)^2(x_i+x_k)W^j_{ik}\\
 &\ge d^2(x_2+x_1)
       \left[c_R(1+q^2)+2(c_r-c_R)|h_w|\right].
 \end{aligned}
 \tag{482.14}
$$
Indeed each crossing has high root at least $x_2$ and low root at
most $x_1$; $(a-b)^2(a+b)$ increases with $a$ and decreases with
$b$ for $a\ge b\ge0$. Sum both crossing directions; the within-cut
terms are nonnegative. Ties give $d=0$ for every chosen
cut. This deduction uses the older lower profile, rather than
asserting a new lower orientation minimum. At actual odds $(2,16)$,
$c_r=3/4$, $c_R=18/241$, while
$\gamma_r=1/4$, $\gamma_R=9/16388$ and
$\alpha=255/(1456\log2)$. Dividing (482.14) by $T>0$ gives
the corresponding density-normalized symmetric-energy bound.

For precision, the complete physical cell decomposes exactly as
$$
 \begin{aligned}
 C_t(a,b)={}&c_t(a-b)^2(a+b)+e_t(a-b)^3
              +a_t^0(a^3+b^3)+b_t^0(a^3-b^3),\\
 e_t={}&\gamma_t t(t-1)/6,\qquad
 a_t^0=\gamma_t(t^3+1)/2-c_t,\qquad
 b_t^0=\gamma_t(t^3-1)/2-e_t.
 \end{aligned}
 \tag{482.15}
$$
Thus (482.14) bounds a genuine component of the four-level energy.
The directed cubic term, occupation fields and full entropy in
(482.12) still require joint control; neither (482.14) nor exclusion
of (482.9) proves the unrestricted separated-odds deficit nonnegative.

**Corollary 482.4 (quadratic separation at the Gibbs spectrum).**
The negative relaxed Gibbs-spectrum witness of IV.275.1 is excluded
by the upper branch of (482.2) with exact gap $529/160000$.
More generally, keep the affine tables of (275.2), with
$t=1/8+z/2$, for $1/12\le z<1/4$. The same physical cut excludes
each such table.

*Proof.* For $A=\{0,2\}$ the row sums and crossed entries give
$$
\begin{gathered}
h_w=z-1,\qquad h_c=1/8-3z/2,\qquad
D_w=2-2z,\qquad D_c=z+1/4,\\
q=7/8+z/2,\qquad
D_w+D_c=9/4-z=4-2q.
\end{gathered}
\tag{482.16}
$$
Here $q>1/\sqrt3$. The difference between the displayed cut mass
and its physical upper bound is
$$
(D_w+D_c)-(3-q^2)=(1-q)^2=(1-4z)^2/64.
\tag{482.17}
$$
At the original $z=27/200$, this equals $529/160000$.
The true Gibbs-spectrum constants cancel against their diagonal Gibbs
values. With roots $(2,1,1/8,1/16)$, the Gibbs empty occupation vectors
in this order are $(0,1,0,1)$ and $(0,0,1,1)$. Subtract their row-field
changes from the directed energy and divide by cubic mass
$36873/4096$. The relaxed score in this family is
$(1014343z-188416)/3491365072$, giving the value in IV.275.3 at
$z=27/200$. The separation uses the quadratic term in the physical
cut. IV.276 supplies a separate saturation constraint on this witness.
$\square$

At fixed signs of $h_w,h_c$, the two physical points $(q,D_{\rm cut})$
equal to $(0,4)$ and $(1,2)$ have their full line segment in the convex
hull. Hence all globally valid affine inequalities in these two
coordinates hold on that segment. For an actual charge interval
in the upper branch of (482.2), the tangent with rational parameter
$q_0$ supplies the necessary affine row
$$
D_{\rm cut}\le3+q_0^2-2q_0q.
\tag{482.18}
$$
Its excess over the exact branch is $(q-q_0)^2$. At
$q_0=377/400$ it gives the exact gap in Corollary 482.4 while
retaining rational coefficients.

**Verification and attribution.** The supplied proof and exact replay
are `proof.txt` and `rank_two_profile.py` in
`petz-correlation-and-mps-band-dec10/wu` in the persistent
crossdomain research tree.
This publication review read the pinned Theory sections, checked the
continuum optimization and arbitrary-charge attainment, and freshly
ran the byte-identical replay with exit zero. Its JSON output exactly
reproduced the supplied record. A separate Fraction/SymPy check in
`wu-cut-publication/independent-check.py` verified the general attainer
algebra, all six target sets and four directions, the old continuous
constraints, the full physical cell decomposition and (482.14) on
the same four-level physical fixture.

The exact Gibbs-spectrum evaluation and the charge interval transfer have SHA-256 cda5b6292c88cd0cd2de28bcf459fce819e95c81b2d8b7531223247c66cdd8ef in the persistent research proof.

The original replay also evaluates a nonparity complex physical frame
with roots $(1/32,1/8,1/2,1)$, actual density spectrum
$(1,64,4096,32768)/36929$ and odds $(2,16)$. Its mode energies agree
exactly with the original $9/8$ generator formula, and its normalized
full deficit has a 192-bit Arb enclosure strictly inside
$(1.1604543814337897,1.1604543814337899)$. This is one physical
convention check, without a uniform positivity assertion.

Jinsong Wu retains attribution for the signed model, original
functional, sharp one-mode theorem and Conjecture 3.14 in
[Wu v1](https://arxiv.org/abs/2610.33686v1). The new deductions are
the explicit upper simultaneous-charge profile, its attained mixed
cuts and the exact relaxation obstruction. The physical parity
reduction of §34, IV.255's budgets, IV.267–271's constraints and the
prior Spin(6)/$2+2$ results retain their attribution and scope.
The unrestricted three- and four-level separated-odds problem and
the full sharp norm/time conjecture remain open. This is ordinary
mathematical proof with exact replay, with no Lean/kernel or official
acceptance claim.

## 追加锚（本行以下为增补区）

## 483. Exact relaxed Gibbs negativity after the scalar charged profiles, and a complementary-loop cut

This append continues §482 at immutable Theory pin
f488576b6892ac45b47d90e82a8ba20a05af94d5. Keep ordinary trace,
natural logarithms, occupation order $00,01,10,11$, target-first
transitions, and the literal jumps $J_w=e\otimes I,\ J_c=Z\otimes e$.
The exponent is $3$, actual root odds are $(2,16)$, actual fields
are $(3\log2,12\log2)$, and the common cap is $12\log2$.

**Proposition 483.1 (a precisely scoped surviving table).** Let
$\mathcal R$ impose nonnegativity, IV.255's eight balances and ten
shared budgets, all twelve IV.268 rows, IV.271's twenty-eight projected
common-occupation inequalities, and the entire IV.275.1 pairwise
phase-blind family. On every two-element target set also impose
$$
 1+q^2\le D_w+D_c\le F(q),\qquad q=|h_w|+|h_c|\le1,
 \tag{483.1}
$$
where $F$ is (482.2), together with all four refined mixed directions
(482.6). Finally impose every individual loop bound
$V^a_{ii}\le q_i^a(1-q_i^a)$, the separate trace-zero loop polygons,
and all relabelled IV.277 inequalities with their published constant
$288$. This specifies scalar lower profiles; it does not include the
full inherited weighted fixed-charge profiles discussed below.

Put $N=20000000000000$. The following integer tables, divided by $N$,
belong to $\mathcal R$:
$$
 NW=\begin{pmatrix}
224811&0&0&18\\
19999999029806&6844&0&738518\\
520552&217986&6581564695&1428756\\
2&2&19986834703316&6581564694
\end{pmatrix},\qquad
 NC=\begin{pmatrix}
4904732171&746086&136480&320862\\
0&4767805265&0&1144210\\
19990189331460&6597595508&1605570608&1795336\\
770&19983864903666&0&8065917578
\end{pmatrix}.
 \tag{483.2}
$$
At the exact Gibbs roots $x=(2,1,1/8,1/16)$, their formal
density-normalized original deficit is
$$
 \Delta_{\rm rel}
 =-\frac{2243020680190223}{104740952160000000000000}
 <-\frac1{50000000}.
 \tag{483.3}
$$

**Exact certificate.** Derive $q_i^a=\sum_jV^a_{ij}$. For each
two-element set $A$, compute crossing sums $S_a^+,S_a^-$,
$D_a=S_a^++S_a^-$, and $h_a=\sum_{i\in A}q_i^a-1$.
Balances give $S_a^+-S_a^-=2h_a$; hence (483.1) proves every
refined mixed direction. Four cuts use $F(q)=3-q^2$.
The other two have $q=1218343693/2500000000000$: for
$r=4+2q^2-D_w-D_c$, exact arithmetic gives $r\ge0$ and
$r^2-12q^2\ge0$, proving the other branch without rounding.

The following minima or lower bounds are exact:

| Checked class | Count | Certificate |
| --- | ---: | --- |
| IV.271 and IV.275 selected affine rows, raw and shifted | 221 each | minimum slack $10646479/16128000000000000$ |
| Entire IV.275.1 family, both ordered modes | 12 | each slack at least $1/10^{12}$ |
| Lower total-charge profiles | 6 | minimum slack $118862941324959/(4\cdot10^{26})$ |
| Individual loop/occupation bounds | 8 | minimum slack $78284130123951/10^{26}$ |
| Actual IV.277 inequalities with constant 288 | 96 | minimum slack $1386197295918278677839/10^{26}$ |

Here is a self-contained arithmetic procedure for the radical checks.
For nonnegative rational $u,v$, the predicate
$\sqrt u-\sqrt v\le r$ is decided as follows:
if $r\ge0$, put $d=u-v-r^2$ and accept exactly when
$d\le0$, or $r>0$ and $d^2\le4r^2v$.
If $r<0$, put $d=v-u-r^2$ and accept exactly when
$d\ge0$ and $d^2\ge4r^2u$.
For each IV.275.1 row take
$$
 u=4V^a_{ij}V^a_{ji},\quad v=4V^b_{ii}V^b_{jj},\quad
 r=1-10^{-12}-V^a_{ij}-V^a_{ji}
 -(q_i^b-q_j^b)^2-V^b_{ii}-V^b_{jj}.
$$
All twelve predicates accept. This retains both directed roots.
Every rational IV.271 tangent/scale row follows; IV.272 shifts add
only the exact mode totals two. The remaining polynomial conditions
are direct rational substitutions. For each separate polygon, enclose
$\sqrt y$ between $n/2^{128}$ and $(n+1)/2^{128}$, where
$n=\lfloor\sqrt{\lfloor2^{256}y\rfloor}\rfloor$; the sum of
the other three lower endpoints is at least the selected upper endpoint.
All eight polygons pass. Every transition is less than one, so
IV.276's saturation implications have false antecedents.

For completeness set $m_i=x_i^3,\ T=\sum_i m_i=36873/4096$,
$a_i=q_i^w,\ b_i=q_i^c$,
$a^0=(0,1,0,1)$, and $b^0=(0,0,1,1)$. The actual deficit is
evaluated formally on the table by
$$
 T\Delta_{\rm rel}=E_2(W)+E_{16}(C)
 -\frac{765}{1456}\sum_i m_i(a_i-a_i^0)
 -\frac{765}{364}\sum_i m_i(b_i-b_i^0),
 \quad
 E_t(V)=\sum_{ij}\frac9{4(1+t^3)}
       (tx_i-x_j)^2(tx_i+x_j)V_{ij}.
 \tag{483.4}
$$
These are exactly (482.12)'s positive-generator costs, with both
physical rates and mixed powers. IV.255's intrinsic entropy is
$(12399/4096)\log2$, so its contribution is exactly
$3161745/5963776$. Substitution gives
$T\Delta_{\rm rel}=-6729062040570669/34905128960000000000000$.
Division by $T>0$ proves (483.3). $\square$

**Proposition 483.2 (complementary-loop physical certificate).**
For every common complex physical frame and complementary pairs
$\{i,j\}\mid\{k,l\}$, the following necessary inequality holds:
$$
 (\sqrt{V^a_{ij}}+\sqrt{V^a_{ji}})^2+(q_i^b-q_j^b)^2+
 \max\!\left\{
  (\sqrt{V^b_{ii}}-\sqrt{V^b_{jj}})^2,
  (\sqrt{V^b_{kk}}-\sqrt{V^b_{ll}})^2
 \right\}\le1.
 \tag{483.5}
$$
Indeed, $z_r^b=\langle\psi_r,J_b\psi_r\rangle$ satisfy
$\sum_r z_r^b=\operatorname{Tr}J_b=0$, so the two complementary
loop sums have equal modulus. Both differences of magnitudes are
bounded by this modulus. Substitution in the physical IV.270.3
proves (483.5), with the cold parity sign intact and no real-frame
assumption.

For every real $t$ and $s>0$, tangent and Young inequalities give
$$
 V^a_{ij}+V^a_{ji}+2t(q_i^b-q_j^b)
 +(1-s)V^b_{kk}+(1-s^{-1})V^b_{ll}\le1+t^2.
 \tag{483.6}
$$
For $a=w,b=c,(i,j,k,l)=(0,1,2,3),t=0,s=2$, this reads
$$
 W_{01}+W_{10}-C_{22}+\tfrac12C_{33}\le1.
 \tag{483.7}
$$
Table (483.2) exceeds its physical bound by exactly
$$
 \frac{2426417987}{20000000000000}>\frac1{10000}.
 \tag{483.8}
$$
Thus (483.7) strictly strengthens $\mathcal R$. The nonlinear
(483.5) also has excess greater than $1/10000$. These are explicit
separation margins, without an assertion of a positive physical
full-deficit margin. $\square$

**Inherited weighted boundary and attribution.** The Spin(6)
fixed-charge reduction underlying Reference and Control §32B,
Theorem 32.4 already gives, for nonnegative weights $\eta_w,\eta_c$,
$$
 \eta_wD_w+\eta_cD_c\ge
 \min_{\substack{X_w+X_c=1,\ X_j\ge0\\
                  \sum_j h_j^2/X_j\le1}}
 \sum_j\eta_j(X_j+h_j^2/X_j).
 \tag{483.9}
$$
The zero conventions are inherited. At weights $(1/2,1)$, if
$h_c^2\ge1/2$, this implies $D_w/2+D_c\ge1+h_c^2$:
writing $X_w=u$, subtracting the bound from the minimized
expression gives
$$
 u\!\left(-\tfrac12+\frac{h_c^2}{1-u}\right)
       +\frac{h_w^2}{2u}\ge0.
$$
On $A=\{0,1\}$, table (483.2) violates this inherited consequence
by $3692635298776996369/10^{26}$. It therefore survives the
specified total-charge profiles, but not the full inherited weighted
family. No claim that (483.7) is its first available physical
separator is made.

IV.275 supplies the earlier negative Gibbs table; IV.276–277 and
IX.482 already exclude that older family. The present exact table
proves negativity persists for precisely $\mathcal R$; the elementary
complementary-loop deduction supplies another explicit coupling cut.
The prior lower profiles and all-exponent $2+2$ closure retain their
attribution. Jinsong Wu retains attribution for the original model,
functional, sharp one-mode theorem and Conjecture 3.14. This
nonphysical table decides neither the actual Gibbs-spectrum orbit
nor general four-level positivity nor the original conjecture.
The author exact replay and an independent rational replay both
completed successfully; the independent audit additionally used the
published constant 288 and exposed (483.9)'s scope boundary.
This is ordinary mathematical proof with exact arithmetic.

## 追加锚（本行以下为增补区）

## 484. Exact simultaneous loop Grams, a rational Gibbs floor, and a remaining CAR separator

Continue §483 with its ordinary trace, natural logarithms,
target-first transitions, literal jumps $J_w=e\otimes I$ and
$J_c=Z\otimes e$, and unchanged original cubic functional.
The earlier Theory baseline is immutable commit
`13e41d709adab6ecb323c571257cb22668f1ad3f`, IV.270–277 and
IX.482. Define $\mathcal R_G$ by adjoining the simultaneous
loop conditions below, in both modes, to precisely $\mathcal R$
of Proposition 483.1. Thus the published stability constant is
$288$. Write $\mathcal R_G^{\rm wt}$ when the full inherited
weighted family (483.9) is added on every cut. The earlier
negative table's weighted exclusion is already established in §483;
it is not a witness for either new system.

**Theorem 484.1 (exact loop-phase feasibility).** Fix one loop
mode $b$, let $a$ be the other mode, and set
$\ell_i=V^b_{ii}\ge0$, $S=\sum_i\ell_i$ and
$q_i^b=\sum_jV^b_{ij}$. Define the full capacities
$$
 \kappa_{ij}=1-(q_i^b-q_j^b)^2
 -\bigl(\sqrt{V^a_{ij}}+\sqrt{V^a_{ji}}\bigr)^2,
 \qquad
 k_p=\min(\kappa_{ij},\kappa_{kl}),
 \tag{484.1}
$$
where the three complementary partitions $p$ are
$01|23,02|13,03|12$, in that order. Put
$$
 \begin{gathered}
 A=(\ell_0-\ell_1-\ell_2+\ell_3)/2,\quad
 B=(\ell_0-\ell_1+\ell_2-\ell_3)/2,\\
 C=(\ell_0+\ell_1-\ell_2-\ell_3)/2,\qquad
 G(d)=\begin{pmatrix}d_1&A&B\\A&d_2&C\\B&C&d_3\end{pmatrix}.
 \end{gathered}
 \tag{484.2}
$$
There exist complex numbers $z_i$ with $|z_i|^2=\ell_i$,
$\sum_i z_i=0$, and $|z_i+z_j|^2\le\kappa_{ij}$ for all
six pairs if and only if
$$
 0\le d_p\le k_p,\qquad \sum_p d_p=S,\qquad
 G(d)\succeq0,\qquad \det G(d)=0.
 \tag{484.3}
$$
This is exact simultaneous feasibility of the loop part of IV.270.3.
It does not reconstruct offdiagonal amplitudes or one physical frame.

**Proof.** Let $u=z_0+z_1$, $v=z_0+z_2$, $w=z_0+z_3$.
Their real Gram, viewing $\mathbb C$ as $\mathbb R^2$, has
trace $S$ and offdiagonals (484.2). Complementary sums are negatives,
so each diagonal obeys both corresponding capacities. Conversely,
a PSD $3\times3$ Gram with zero determinant factors in real
dimension at most two. Identify its factors with $u,v,w\in\mathbb C$
and set
$$
 (z_0,z_1,z_2,z_3)=\tfrac12
 (u+v+w,\ u-v-w,\ -u+v-w,\ -u-v+w).
 \tag{484.4}
$$
Expansion using (484.2) and $\sum d_p=S$ gives every
$|z_i|^2=\ell_i$, and the sum vanishes. The diagonal bounds give
all six capacities. This includes ranks zero and one and zero loops.
In (484.1) the cross term $2\sqrt{V^a_{ij}V^a_{ji}}$ is essential:
omitting it gives only an outer relaxation unless its product is zero.
For rational data, use the specified nonnegative algebraic square
roots; no choice of root signs is allowed. $\square$

**Proposition 484.2 (the rank budget, including endpoints).** Let
$\mathcal F$ be (484.3) with only the determinant equation removed.
If $\mathcal F$ is empty there is no loop solution. Otherwise set
$$
 K=\begin{pmatrix}k_1&A&B\\A&k_2&C\\B&C&k_3\end{pmatrix},
 \quad \delta=k_1+k_2+k_3-S,\quad
 M=\max(k_2k_3-C^2,k_1k_3-B^2,k_1k_2-A^2).
 \tag{484.5}
$$
Then $K\succeq0$. If $K$ is singular, every member of
$\mathcal F$ has rank at most two. If $K\succ0$, a member
of rank at most two exists exactly when
$$
 \det K\le\delta M.
 \tag{484.6}
$$
Convex feasibility remains required; (484.6) alone is not sufficient.

**Proof.** For $G\in\mathcal F$, $K-G=\operatorname{diag}(k-d)
\succeq0$. Thus $0\preceq G\preceq K$, proving the assertion
for singular $K$, including $K=0$. For positive definite $K$ put
$$
 t_*={1\over\max_i(K^{-1})_{ii}}={\det K\over M}>0.
$$
If $r_i=k_i-d_i\ge0$, then $\sum_i r_i=\delta$.
The largest eigenvalue of
$K^{-1/2}\operatorname{diag}(r)K^{-1/2}$ is at most its trace,
which is at most $\delta/t_*$. Hence $\delta<t_*$ makes
every such $G$ positive definite.

Conversely choose $i$ maximizing $(K^{-1})_{ii}$. Whitening or
the rank-one determinant lemma shows $K-t_*E_{ii}\succeq0$
is singular, and in particular $t_*\le k_i$. Nonempty
$\mathcal F$ gives $0\le\delta\le\sum_i k_i$. If
$\delta\ge t_*$, start with $r=t_*e_i$ and distribute the
remaining mass within the available capacities $k-r$. Thus
$0\le r\le k$, $\sum r_i=\delta$, and $r_i\ge t_*$.
The matrix $H=K-\operatorname{diag}(r)$ has the required trace,
box and offdiagonals. A kernel vector of $K-t_*E_{ii}$ has
nonpositive quadratic form for $H$, so $H$ is not positive definite.
If a feasible $G$ is already singular we are done. Otherwise the
segment from $G$ to $H$ first meets the PSD boundary in a singular
member of $\mathcal F$. This also covers $\delta=t_*$.
Zero trace forces $G=0$; zero caps force their rows to vanish.
No inverse or division by a vanishing cap is used in these cases.
$\square$

The rank constraint can be strict even with feasible convex data:
$\ell_i=1/16$ and $k_1=k_2=k_3=3/32$ give $A=B=C=0$ and
the PSD filling $d_p=1/12$, but
$\det K-\delta M=9/16384>0$. Any diagonal rank-two Gram
has trace at most $3/16<1/4$. This is scalar Gram/capacity data;
no transition table producing those capacities is asserted.

**Proposition 484.3 (an exact rational floor, with four PSD rows).**
At the literal roots $x=(2,1,1/8,1/16)$ and actual root odds
$(2,16)$, let $\Delta_{\rm rel}=\Phi/T$ be exactly (483.4),
where $T=36873/4096$. On either $\mathcal S=\mathcal R_G$
or $\mathcal S=\mathcal R_G^{\rm wt}$,
$$
 -\frac1{20000000000}
 <-\frac{7359289369922495097461687}
          {147609972588454871040000000000000000}
 \le\inf_{\mathcal S}\Delta_{\rm rel}\le0.
 \tag{484.7}
$$
The assertion is a near-zero lower bound, not nonnegativity.

**Finite certificate and proof.** Use the 38 nonnegative variables
$v=(W\text{ row-major},C\text{ row-major},d^w_1,d^w_2,d^w_3,
d^c_1,d^c_2,d^c_3)$. Write
$\Phi=c\cdot v+3161745/5963776$, with zero Gram costs and
$$
 c^a_{ij}=\frac9{4(1+t_a^3)}(t_ax_i-x_j)^2(t_ax_i+x_j)-f_ax_i^3,
 \quad(t_w,t_c)=(2,16),\quad
 (f_w,f_c)=(765/1456,765/364).
 \tag{484.8}
$$
Let $Ev=b$ be the eight balances, ordered by mode then index,
followed by the two identities $\sum_p d^a_p-\sum_iV^a_{ii}=0$.
Thus $b=(1,1,1,1,1,1,1,1,0,0)$. Define these upper-row forms:
$$
 \begin{aligned}
 P_{ij}&=W_{ij}+W_{ji}+C_{ij}+C_{ji}\le1,\\
 Q_{b;ij}(t)&=d^b_{p(ij)}+V^a_{ij}+V^a_{ji}
                 +2t(q_i^b-q_j^b)\le1+t^2,\quad a\ne b,\\
 L(s)&=C_{00}+(2s-1)q_0^c\le s^2,\\
 H_a(v_*)&=-v_*^TG^av_*\le0.
 \end{aligned}
 \tag{484.9}
$$
Here $p(ij)$ denotes the complementary partition containing $ij$.
The $Q$ rows follow from (484.1) by dropping its nonnegative
oriented-root cross term and using $y^2\ge2ty-t^2$.
The $L$ row follows from $C_{00}\le q_0^c(1-q_0^c)$.
The $H$ rows are necessary PSD tests. Only these tangent rows use
dropped terms; exact phase feasibility is still (484.1)–(484.3).

Put
$$
 \begin{aligned}
 u_w&=(0,-475187/524288,-1),\\
 u_1&=(1,-4865/1048576,-11325/1048576),\\
 u_2&=(1,-1309/262144,1629/1048576),\\
 u_3&=(1,-229/65536,113015/524288).
 \end{aligned}
$$
For $Bv\le b'$ take the following nine rows, in this order.
The last column specifies $z_j=-Z_j/10^{18}\le0$.

| Upper row | $b'_j$ | $Z_j$ |
| --- | ---: | ---: |
| $P_{01}$ | $1$ | $159523539505484480$ |
| $P_{23}$ | $1$ | $32444341862046$ |
| $Q_{w;12}(1)$ | $2$ | $653056896321955$ |
| $H_w(u_w)$ | $0$ | $3657872660622309$ |
| $L(37/1048576)$ | $1369/1099511627776$ | $360199773539445212$ |
| $Q_{c;01}(1/1048576)$ | $1099511627777/1099511627776$ | $364582434613959505$ |
| $H_c(u_1)$ | $0$ | $32813012946265437$ |
| $H_c(u_2)$ | $0$ | $226519634988985558$ |
| $H_c(u_3)$ | $0$ | $42627812522671$ |

Use $y=Y/10^{18}$, with the equality multipliers
$$
 \begin{aligned}
 Y=(&0,0,-278489186849631,182659093186266,\\
    &-3455428172957467,-1154824291036293,\\
    &-649353763855720,641726548934644,\\
    &-3004815764300355,-6354995546807).
 \end{aligned}
$$
Expanding the rows in (484.9) gives the exact residual and constant
$$
 \begin{gathered}
 s=c-E^Ty-B^Tz,\qquad
 \eta=\max(0,\max_n(-s_n))
 =\frac{5570488584079}{39093744435200000000000000000},\\
 \beta=\frac{3161745}{5963776}+b\cdot y+b'\cdot z
 =-\frac{1796260114171642670007}{4002222325104640000000000000000}.
 \end{gathered}
 \tag{484.10}
$$
Balances imply total transition mass four. The two trace identities
and the four shared loop budgets $W_{ii}+C_{ii}\le1/4$ imply
total Gram-diagonal mass at most one. Therefore $\sum_n v_n\le5$,
and, since $z\le0$,
$$
 \Phi\ge\beta+s\cdot v\ge\beta-5\eta.
 \tag{484.11}
$$
Division by the exact $T$ gives the middle bound in (484.7).
Its gap above $-1/20000000000$ is exactly
$21209259500248454538313/
147609972588454871040000000000000000>0$.
The four loop budgets used for this mass estimate are additional to
the nine displayed upper rows. In particular this is four PSD tests,
not a certificate using only four inequalities. The residual repair
$5\eta$ is retained, and the lower proof needs no rank restriction.

The physical frame $(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$
has $W_{10}=W_{32}=C_{20}=C_{31}=1$, all other entries zero.
The cold amplitudes at $20,31$ are respectively $-1,+1$.
All loops and Grams vanish, its occupations are precisely those in
(483.4), and every occupied directed energy cell is zero.
It realizes Gibbs equality, including the weighted profiles, proving
the upper bound for both systems. $\square$

**Proposition 484.4 (a positive phase-feasible table separated by CAR).**
Both systems admit $W=C=V$, where
$$
 V=\frac1{16}\begin{pmatrix}
 1&0&0&7\\7&1&0&0\\0&7&1&0\\0&0&7&1
 \end{pmatrix},\qquad
 z^w=z^c=\tfrac14(1,i,-1,-i).
 \tag{484.12}
$$
Each occupation equals $1/2$. In each mode the complementary Gram
is $\operatorname{diag}(1/8,0,1/8)$ and the three full caps are
$(9/16,1,9/16)$. All phases in (484.12) therefore satisfy
(484.1)–(484.3), with trace zero and the correct loop squares.
Every reverse oriented offdiagonal product is zero.

For all six cuts, $h_w=h_c=0$, and each $D_j$ is $7/8$ or $7/4$.
Thus the upper, lower and refined signed profiles hold. The full
weighted family (483.9) holds by the feasible choice
$X_w=X_c=1/2$, since $X_j+h_j^2/X_j=1/2\le D_j$.
Direct rational substitution also checks all eight balances, ten
shared budgets, twelve old rank-two rows, twenty-eight projected
occupations, all $221$ selected affine rows and their balance shifts,
twelve continuous pairwise rows, eight individual loop bounds and
eight loop polygons. All $96$ published stability rows with constant
$288$ hold. No transition is saturated, so IV.276's saturation
implications are vacuous. Its exact score is positive:
$$
 \Delta_{\rm rel}=\frac{34115059}{51343604}>0.
 \tag{484.13}
$$

For a physical common frame write
$A^a_{ij}=\langle\psi_i,J_a\psi_j\rangle$ and
$z_i^a=A^a_{ii}$. The diagonal of the literal identity
$J_wJ_c+J_cJ_w=0$ is
$$
 2z_i^wz_i^c+
 \sum_{j\ne i}(A^w_{ij}A^c_{ji}+A^c_{ij}A^w_{ji})=0.
$$
Taking absolute values gives the necessary common-frame inequality
$$
 2\sqrt{W_{ii}C_{ii}}\le
 \sum_{j\ne i}\left(\sqrt{W_{ij}C_{ji}}+
                         \sqrt{C_{ij}W_{ji}}\right).
 \tag{484.14}
$$
On (484.12) the right side is zero and the left side is $1/8$
for every $i$. The table is therefore nonphysical despite full loop
feasibility and the inherited weighted profiles. Already
$(J_a)^2=0$ gives the same-mode necessary inequality
$$
 V^a_{ii}\le\sum_{j\ne i}\sqrt{V^a_{ij}V^a_{ji}},
 \tag{484.15}
$$
which fails by $1/16$. Thus this example also fails a single-mode
amplitude condition; it does not isolate a failure visible only by
coupling otherwise realizable modes. Young's inequality gives, for
positive $s_j$, the valid affine row
$V_{ii}\le\tfrac12\sum_{j\ne i}(s_jV_{ij}+s_j^{-1}V_{ji})$.
At $i=0$, $s_1=16,s_2=1,s_3=1/16$ yields
$$
 V_{00}\le8V_{01}+V_{10}/32+(V_{02}+V_{20})/2
                    +V_{03}/32+8V_{30},
 \tag{484.16}
$$
with exact excess $9/256$ on (484.12). These are structural
separators, without a negative physical deficit. $\square$

**Scope, replay and attribution.** The first unresolved sign claim is
$\Phi\ge0$ under precisely $\mathcal R_G$, or under its weighted
version. The positive separator and the negative rational floor do
not decide it. Adding (484.14) or (484.15) changes the relaxation;
a positivity proof for that smaller set would not imply positivity
for the present one. No physical four-level theorem or resolution of
Wu's Conjecture 3.14 is inferred.

For exact weighted feasibility one may use the three polynomials
in the author's proof, with the inherited charge domain
$|h_w|+|h_c|\le1$ retained. At $X_w=0$ or $1$ that domain and
the closed perspective convention are needed when interpreting
multiplication by $X_w(1-X_w)$; they are already present here.
The numerical proposals did not impose the full weighted family.
Only the floor, Gibbs equality and the displayed positive separator
have been established for both versions.

The supplied proof and finite certificate are `proof.txt`,
`rational-lower-certificate.json` and `exact_replay.py` in
`next-frontiers-dec10/wu-common-loop-gram`. Fresh bounded replay
reproduces `exact-output.json` exactly. The independent
`wu-common-loop-gram-review/independent_replay.py` separately
reconstructs all certificate coefficients, checks the repaired
normalized bound, the quadratic Gram identities, endpoint fixtures,
literal signed jumps, all inherited classes on (484.12), and its
CAR/nilpotency gaps. General Gram/rank existence is proved above;
finite fixtures do not replace that proof. The recorded exploratory
runs comprised $10+20+24+12$ starts and two outer runs of at most
$35$ and $140$ solves. They are bounded discovery work; proposals
with nonzero feasibility residuals prove neither sign nor feasibility.

The loop-Gram idea and inverse reconstruction are credited to the
prior `wu-gibbs-spectrum-all-cuts/loop-gram-owner-checkpoint.txt`.
The full directed-root correction, rank budget, rational floor and
explicit phase-feasible obstruction are this continuation's additions.
Gram factorization, the determinant lemma, CAR and triangle/Young
inequalities are standard. The inherited weighted Spin(6) profiles,
all-exponent $2+2$ theorem and IV.270–277 retain their prior attribution.
Jinsong Wu retains attribution for the model, original functional,
sharp one-mode theorem and Conjecture 3.14. This is ordinary
mathematical proof with exact arithmetic; no literature-wide priority,
Lean/kernel verification or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 485. Exact relaxed Gibbs negativity after all inherited weighted lower profiles

Continue §§482–483, keeping IV.255/267's ordinary trace, natural logs,
target-first transitions, occupation order $00,01,10,11$, and literal
CAR jumps $J_w=e\otimes I$, $J_c=Z\otimes e$. This result strengthens
§483's scalar relaxation; it imposes no simultaneous loop-phase Gram
condition from §484. The earlier Spin(6) fixed-charge minimum in
Reference and Control §32B, Theorem 32.4 and
`wu-cubic-unequal-near-diagonal/rank-two-spectral-reduction.txt`
is reused with its original normalization, not claimed as new.

**Lemma 485.1 (all weights as one interval intersection).** Put
$a=h_w^2$, $b=h_c^2$, $q=|h_w|+|h_c|\le1$, and $D_w,D_c\ge0$.
The entire nonnegative-weight family (483.9) holds if and only if
some $x\in[0,1]$ satisfies
$$
 \begin{aligned}
 P_w(x)&=x^2-D_wx+a\le0,\\
 P_c(x)&=(1-x)^2-D_c(1-x)+b\le0,\\
 P_d(x)&=x^2-(1+a-b)x+a\le0.
 \end{aligned} \tag{485.1}
$$
Here $D_j=2(1-S_j)$, where $S_j=\operatorname{Tr}(PJ_jPJ_j^*)$
for a physical rank-two projection; $h_j=\operatorname{Tr}(PJ_jJ_j^*)-1$.

*Proof.* Use $\psi_h(X)=h^2/X$ for $X>0$, $\psi_0(0)=0$, and
$\psi_h(0)=+\infty$ for $h\ne0$. The domain
$K_h=\{X\ge0:\sum X_j=1,\ \sum\psi_{h_j}(X_j)\le1\}$ is nonempty
exactly when $q\le1$, by Cauchy and $X_j=|h_j|/q$ when $q>0$.
It is compact. On it $f_j(X)=X_j+\psi_{h_j}(X_j)$ is finite and
continuous. Consequently $E_h=f(K_h)+\mathbb R_+^2$ is closed and
upward closed; convexity of the perspectives makes $E_h$ convex.
Separating a point outside $E_h$ requires a nonnegative normal,
because any negative component makes its infimum on $E_h$ equal
to $-\infty$. Thus all (483.9) are exactly $D\in E_h$.
For $X=(x,1-x)$ with $0<x<1$, clearing positive denominators gives
(485.1). At $x=0$ feasibility means $a=0$, $b\le1$,
$D_w\ge0$, $D_c\ge1+b$; at $x=1$ it means $b=0$, $a\le1$,
$D_c\ge0$, $D_w\ge1+a$. Under the stated charge and sign hypotheses
these are exactly (485.1)'s endpoint tests. $\square$

Each monic quadratic gives a closed interval with center and
discriminant respectively
$$
 (D_w/2,D_w^2-4a),\quad
 (1-D_c/2,D_c^2-4b),\quad
 ((1+a-b)/2,(1+a-b)^2-4a).
$$
Intersect these with $[0,1]$; a negative discriminant means empty.
All endpoint comparisons reduce to $\sqrt r+\sqrt s\ge t$:
accept if $t\le0$ or $t^2\le r+s$; otherwise accept exactly when
$4rs\ge(t^2-r-s)^2$. Both squarings then have nonnegative sides.
The charge-domain hypothesis must be retained at the endpoints.

**Proposition 485.2 (a survivor of every weighted lower profile).**
Let $\mathcal R_W$ be precisely $\mathcal R$ of Proposition 483.1
with (483.9) imposed for every nonnegative weight pair on every
two-element target set. Put $N=200000000000000$. The tables
$$
 NW=\begin{pmatrix}
11908&0&10&10\\
199999991971178&11741&6&8005080\\
8004882&166&69694271183&16299874\\
104&88&199860587152696&69694271074
\end{pmatrix},\qquad
 NC=\begin{pmatrix}
53425714888&45802&1730650&12505768\\
0&52128288497&0&13626560\\
199893134280338&69774687864&18537144348&11753336\\
7666&199825955062780&3259116&87001892387
\end{pmatrix} \tag{485.2}
$$
belong to $\mathcal R_W$, yet at roots $u=(2,1,1/8,1/16)$,
exponent $3$, and root odds $(2,16)$ their formal original deficit is
$$
 \Delta_{\rm rel}
 =-\frac{20776588461840173}{1047409521600000000000000}
 <-\frac1{51000000}. \tag{485.3}
$$

*Exact certificate.* Define $q_i^j=\sum_kV^j_{ik}$ and, for each cut
$A$, $S_j^+=\sum_{i\in A,k\notin A}V^j_{ik}$,
$S_j^-=\sum_{i\in A,k\notin A}V^j_{ki}$,
$D_j=S_j^++S_j^-$, $h_j=\sum_{i\in A}q_i^j-1$.
All eight balances hold, giving $S_j^+-S_j^-=2h_j$.
The following exact joint points have the indicated strict residual
lower bounds, componentwise:

| Cuts $A$ | Joint $x$ | $(-P_w,-P_c,-P_d)$ greater than |
| --- | --- | --- |
| $01,23$ | $7/100000000$ | $(7/10^{16},1/10^{11},7/10^{11})$ |
| $02,13$ | $5729/5730$ | $(1/10^7,5/10^{12},6/10^8)$ |
| $03,12$ | $1/2$ | $(7/10,7/10,6/25)$ |

Complementation preserves $D$ and negates $h$. Thus Lemma 485.1
certifies every weight on all six cuts. The joint points are auxiliary
per-cut certificates; their compatibility across cuts is not asserted.

Exact substitution also verifies 32 nonnegative entries, ten shared
budgets, twelve IV.268 rows, twenty-eight common-occupation rows,
all six sharp upper profiles (482.2), all twenty-four refined mixed
directions (482.6), eight individual loop bounds, eight separate loop
polygons, and all ninety-six relabelled IV.277 bounds with constant
$288$. Every entry is below one, so the exact-saturation implications
of IV.270.7 and IV.276 have false antecedents. All twelve IV.275.1
inequalities retain both directed square roots and have slack at least
$10^{-11}$. They imply every real-parameter spectator tangent and
positive-scale Bloch row (IV.271.1–2); the literal $170+51$ finite rows
also have minimum slack $511/50000000000000$, unchanged by IV.272
balance shifts. The constant-$288$ stability minimum is
$114397910300816706670199/10^{28}$.

For reproducibility, all quantities above are rational except the
explicitly bounded square roots. The pairwise radical predicate is
the sign-safe procedure in §483, now with margin $10^{-11}$; separate
loop polygons use its integer-square-root enclosures. Four upper
profiles use $3-q^2$. For the other two,
$r=4+2q^2-D_w-D_c\ge0$ and $r^2\ge12q^2$ exactly.
For every sign pair,
$S_w^{\varepsilon_w}+S_c^{\varepsilon_c}
=(D_w+D_c)/2+\varepsilon_wh_w+\varepsilon_ch_c$,
so the sharp upper test gives the refined mixed bound literally.

The actual fields are $(3\log2,12\log2)$, with cap $12\log2$ and
$\alpha=255/(1456\log2)$. Use exactly (483.4), with
$m_i=u_i^3$, $T=36873/4096$, Gibbs empty occupations
$(0,1,0,1)$ and $(0,0,1,1)$, and
$\gamma_t=9/[4(1+t^3)]$. The entropy numerator remains
$(12399/4096)\log2$; its product with $\alpha$ is exactly
$3161745/5963776$. Both original rates, the $9/8$ prefactor, and
both mixed powers are preserved. Expanding each directed cost as
$\gamma_t(t^3m_i+m_j-t^2u_i^2u_j-tu_iu_j^2)$ independently gives
$$
 T\Delta_{\rm rel}
 =-\frac{62329765385520519}{349051289600000000000000}.
 \tag{485.4}
$$
Division by $T>0$ proves (485.3), without rounded logarithms. $\square$

**Physical boundary and attribution.** Table (485.2) still violates
the already proved complementary-loop row (483.7):
$$
 W_{01}+W_{10}-C_{22}+\tfrac12C_{33}-1
 =\frac{49911546047}{400000000000000}>\frac1{10000}.
 \tag{485.5}
$$
The nonlinear complementary condition (483.5) is likewise violated
by more than $1/10000$. Thus the phase-eliminated spectator system
passes, while no physical common frame realizes this table. No common
loop-phase Gram feasibility is claimed. The original Gibbs orbit,
general four-level positivity and Wu's conjecture remain undecided.
The prior Spin(6) minimum and all-exponent, arbitrary-field $2+2$
closure retain their attribution; four distinct roots do not fall
within that two-level theorem. Jinsong Wu retains attribution for
the original functional, model, one-mode theorem and conjecture.

**Exact evidence.** The preserved author proof, interval replay and
direct-perspective replay, together with the independent review
`audit_replay.py`, all support this scoped result. The two author
replays reproduced their complete saved JSON; the review replay
uses sealed rational inputs and imports no author checker.
Evidence is retained in the persistent research directory
`next-frontiers-dec10/wu-full-weighted-profile-review`:
`sealed/witness.json` SHA-256
`3601607f329ebe53ac041b3958ffda911806f7349e7df1c1e346d8e6420a1570`;
`audit-output.json` SHA-256
`73d6969f1d74536b71a5e8daad1598d9e6d754d5c73aa0717adec6c50c4142cd`.
The exact scripts, source pins and provenance are sealed in
`evidence.json`. No floating search is used as proof, and no
Lean/kernel, official acceptance or physical counterexample is claimed.

## 追加锚（本行以下为增补区）

## 486. Exact negative sign of the joined loop-Gram and full weighted relaxation

Continue §§483–485 at Theory pin e77b3f7c6c94457c4fe55bd680b4f72e15970b98, preserving their conventions and attribution. This append decides the relaxation sign left open in §484; the physical sign remains open.

**Proposition 486.1 (a negative point in precisely the joined relaxation).** Let $\mathcal R_{\rm join}=\mathcal R_G^{\rm wt}$ mean exactly §484's system: §483.1's retained scalar conditions with constant $288$, both modes of (484.1)–(484.3), and the full weighted family (483.9) on all six cuts, equivalently Lemma 485.1. The amplitude conditions (484.14)–(484.15), and the diagonal adjoint CAR below, are outside this definition. At roots $x=(2,1,1/8,1/16)$, actual root odds $(2,16)$, exponent $3$, and common cap $12\log2$,

$$
 -\frac1{20000000000}<\inf_{\mathcal R_{\rm join}}\Delta_{\rm rel}
 \le-\frac{76931065113793}{1830480810868736000000000000}
 <-\frac1{25000000000000}<0.
 \tag{486.1}
$$

Both real loop Grams of the displayed witness have rank one. The displayed negative value is a feasible value, without an optimality claim.

*Proof.* Set $N=524288000000000000$ and divide these integer matrices by $N$:

$$
 NW=\begin{pmatrix}
 125000&0&0&1\\
 524287999999749999&125000&0&0\\
 0&1&512000000&0\\
 0&0&524287998975999999&512000000
 \end{pmatrix},\quad
 NC=\begin{pmatrix}
 131072000000&65536&0&0\\
 0&130816125000&131072&0\\
 524287737855934464&511243928&130432781250&65536\\
 0&524287737856309464&767062500&130688281250
 \end{pmatrix}. \tag{486.2}
$$

Write $V^w=W,V^c=C$, $q_i^a=\sum_jV^a_{ij}$ and $L=4096000$. Simultaneous real loops and Gram factors, in partition order $01|23,02|13,03|12$, are

$$
 z^w=L^{-1}(2,-2,128,-128),\quad z^c=L^{-1}(2048,-2046,2043,-2045),
 \qquad u^w=L^{-1}(0,130,-126),\quad u^c=L^{-1}(2,4091,3),\quad G^a=u^a(u^a)^T.
 \tag{486.3}
$$

Each loop vector sums to zero and has squares $V^a_{ii}$. The nonzero outer products are PSD of rank one, have trace $\sum_iV^a_{ii}$, and have exactly (484.2)'s offdiagonals; (484.4) reconstructs the four stated loops.
For each mode $b$ and each $i<j$, put $a\ne b$, $\delta=10^{-14}$ and

$$
 R_{b;ij}=1-V^a_{ij}-V^a_{ji}-(q_i^b-q_j^b)^2-(z_i^b+z_j^b)^2,\quad r_{b;ij}=R_{b;ij}-\delta.
$$

Direct rational substitution in all twelve cases gives $r_{b;ij}>1/(5\cdot10^{12})$ and $r_{b;ij}^2-4V^a_{ij}V^a_{ji}>1/(2\cdot10^{25})$. Since $r_{b;ij}\ge0$, these are sign-safe certificates that

$$
 (\sqrt{V^a_{ij}}+\sqrt{V^a_{ji}})^2+(q_i^b-q_j^b)^2+(z_i^b+z_j^b)^2\le1-10^{-14}.
 \tag{486.4}
$$

Thus both directed roots and both capacities of every complementary partition are retained. In particular the positive directed products on cold pairs $12,23$ have not been discarded. The reverse triangle inequality gives the entire phase-blind family IV.275.1; IV.271's tangent/Young argument then gives all its affine rows.

For a cut $A$, put $S_a^+=\sum_{i\in A,j\notin A}V^a_{ij}$, $S_a^-=\sum_{i\in A,j\notin A}V^a_{ji}$, $D_a=S_a^++S_a^-$, $h_a=\sum_{i\in A}q_i^a-1$ and $q=|h_w|+|h_c|$. All eight balances hold, hence $S_a^+-S_a^-=2h_a$. The following joint points give componentwise lower bounds on $(-P_w,-P_c,-P_d)$ in (485.1):

| Cuts $A$ | $X_w$ | Residuals at least |
| --- | --- | --- |
| $01,23$ | $0$ | $(0,1/(5\cdot10^{12}),0)$ |
| $02,13$ | $999999999/1000000000$ | $(7/10^{18},1/10^{18},8/10^{19})$ |
| $03,12$ | $1/2$ | $(7/10,7/10,6/25)$ |

The inherited charge bound $q\le1$ holds on every cut. At $X_w=0$, $h_w=0$ and $D_c-1-h_c^2=1075835319958511879599/4294967296000000000000000000000000>0$. Thus the closed perspective convention is satisfied, without dividing by zero. At each interior point, the three residuals are respectively $X_w(D_w-X_w-h_w^2/X_w)$, $X_c(D_c-X_c-h_c^2/X_c)$ and $X_wX_c(1-h_w^2/X_w-h_c^2/X_c)$. Lemma 485.1 therefore proves every nonnegative weight on all six cuts. Complementation preserves $D$ and negates $h$.

For completeness, the remaining scalar checks can all be reproduced by rational substitution in the cited formulas. Their minima or certified bounds are:

| Class | Count | Minimum or lower bound |
| --- | ---: | --- |
| IV.255 balances / shared budgets | $8/10$ | balances exact; budget slack $36893/104857600000000000$ |
| IV.268 rank-two rows | $12$ | slack $>10^{-9}$ |
| IV.271 common-occupation rows | $28$ | slack $>7\cdot10^{-10}$ |
| Equal-weight lower profiles | $6$ | slack $>1/(5\cdot10^{12})$ |
| Individual loop bounds | $8$ | slack $262143998975999999/274877906944000000000000000000000000$ |
| Literal finite rows, raw and IV.272-shifted | $221$ each | slack $36893/104857600000000000$ |
| Relabelled IV.277, constant $288$ | $96$ | slack $589826355212088220048919/4294967296000000000000000000000000$ |

Here the finite rows are IV.271's $170$ rows plus the $51$ pinned wu-warm-coherence-evidence/sharp/bloch-cuts.json rows, whose SHA-256 is 3b6eb250d8972f6434221b9c7bf94b28658d1bc52a143ef339fb583e5eaf91f6. Shifts preserve slack because each mode has total mass two. For stability, for each mode $a$, ordered $i\ne j$, and remaining $k<l$, subtract each square of

$$
 V^b_{kj}-V^b_{li},\quad V^b_{ki}-V^b_{lj},\quad V^b_{jk}-V^b_{il},\quad V^b_{ik}-V^b_{jl}
$$

from $288(1-V^a_{ji})$, where $b\ne a$. Exchanging $k,l$ only permutes or changes signs of these four differences, so this covers every relabelling.
The two cuts $03,12$ use the low upper branch: $r=4+2q^2-D_w-D_c\ge0$ and $r^2-12q^2>10^{-12}$. The other four use $3-q^2-D_w-D_c>10^{-12}$. This proves all six sharp upper profiles. The identity $S_w^{\varepsilon_w}+S_c^{\varepsilon_c}=(D_w+D_c)/2+\varepsilon_wh_w+\varepsilon_ch_c$ proves all twenty-four refined mixed directions. The explicit trace-zero loops prove all eight separate polygons. All entries lie in $[0,1)$, so the exact-saturation implications have false antecedents; their full stability versions were checked above.

To evaluate the literal objective, keep ordinary trace, $m_i=x_i^3$, $T=36873/4096$, $t_w=2,t_c=16$, $f_w=765/1456,f_c=765/364$ and Gibbs empty occupations $q^{w,0}=(0,1,0,1)$, $q^{c,0}=(0,0,1,1)$. Formula (483.4) gives

$$
 \Phi=T\Delta_{\rm rel}=\sum_{a,i,j}\frac9{4(1+t_a^3)}(t_ax_i-x_j)^2(t_ax_i+x_j)V^a_{ij}-\sum_{a,i}f_am_i(q_i^a-q_i^{a,0})
 =-\frac{692379586024137}{1830034025218048000000000000}. \tag{486.5}
$$

Indeed the original rates are $2/(1+t^3),2t^3/(1+t^3)$, the prefactor is $9/8$, and their directed cell is $9(t^3m_i+m_j-t^2x_i^2x_j-tx_ix_j^2)/(4(1+t^3))$. This expands to the stated factored cell. Wu's coefficient is $\alpha=255/(1456\log2)$; IV.255's entropy numerator is $(12399/4096)\log2$, whose contribution is exactly $3161745/5963776=\sum_{a,i}f_am_iq_i^{a,0}$. Thus no logarithm rounding or field replacement enters the score. Divide (486.5) by $T>0$; Proposition 484.3 supplies the inherited strict lower floor in (486.1). $\square$

**Proposition 486.2 (two additional physical separators).** No common physical eigenframe realizes (486.2). This follows separately from same-mode nilpotency in either mode, and from the cross-mode diagonal adjoint CAR.

*Proof.* Write $A^a_{ij}=\langle\psi_i,J_a\psi_j\rangle$. The diagonal of $(J_a)^2=0$ gives $V^a_{ii}\le\sum_{j\ne i}\sqrt{V^a_{ij}V^a_{ji}}$. At $i=0$ the right side vanishes in both modes, with positive excesses $W_{00}=1/4194304000000$ and $C_{00}=1/4000000$.
The literal jumps also satisfy $\{J_w,J_c^*\}=0$. Its diagonal in any common frame is

$$
 2z_i^w\overline{z_i^c}+\sum_{j\ne i}(A^w_{ij}\overline{A^c_{ij}}+\overline{A^c_{ji}}A^w_{ji})=0,
 \quad\text{hence}\quad
 2\sqrt{W_{ii}C_{ii}}\le\sum_{j\ne i}(\sqrt{W_{ij}C_{ij}}+\sqrt{W_{ji}C_{ji}}).
 \tag{486.6}
$$

At $i=0$ all products on the right are zero, while the left is $1/2048000000>0$. This exclusion is independent of any chosen phases. Adding either separator changes the joined relaxation and excludes this point; no sign for that smaller set is inferred. $\square$

**Attribution, source and scope.** Jinsong Wu retains credit for the model, functional, one-mode theorem and Conjecture 3.14, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1) (submitted 24 October 2026). The pinned primary-source receipt and pinned HTML (SHA-256 c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892) agree on (2.4), (3.54)–(3.55), the crossing/tracial results, and the unrestricted conjecture quantifiers. No later-version claim is made.
The table and real-loop construction are credited to wu-joined-phase-weighted-sign; §484's Gram equivalence and floor, §485's weighted equivalence, the prior Spin(6) fixed-charge minimum, and the all-exponent $2+2$ theorem retain their prior attribution. This result is repo-derived for precisely the joined relaxation. Reference and Control Theorem 32.6 is local in exponent near two; the all-real repeated-middle/Gibbs neighborhoods and IX's physical sectors retain their stated hypotheses. None supplies the unrestricted cubic physical sign here.
The [portable exact checker](../../wu-joined-phase-weighted-20261210/audit_check.py) preserves the independently reconstructed integer inputs and reads the existing hash-pinned finite rows; run `python3 -B docs/develop/wu-joined-phase-weighted-20261210/audit_check.py` from the repository root, or pass `--bloch-cuts PATH` with the same exact SHA-256. Its fresh checker imports no author code and derives both generator rates directly. Both author replays separately reproduced their saved output. The second replay's reported phase-blind margin $10^{-11}$ is unsupported and false on three rows; its actual assertions use $10^{-14}$, the valid margin used here. This reporting error changes no feasibility conclusion.
The sign on the full physical Gibbs-spectrum orbit, unrestricted physical three-/four-level sign, arbitrary finite signed-spin inequality (3.54), and full bounded-operator norm/time Conjecture 3.14 remain open. No physical counterexample, exhaustive priority, Lean/kernel or official acceptance is claimed.

## 追加锚（本行以下为增补区）
