
## 500. Bell state descent, stronger intrinsic cuts, and exact limits of spectral optimization

This addition continues published §499 at immutable Theory revision
`307658b0a57b45aeb397a3619837766bea533645`. It renders the completed
`wu-faithful-cut-optimization/proof.txt`, Theorems A–D, with the independent
approval in `wu-faithful-cut-optimization-audit/audit.txt`. The new results
are explicit state exclusions and attained separations between necessary
tests. The full gradient, full Hessian, spectral formula, faithful floor,
and sharp four-mass factor retain their §498–499 attribution. In particular,
Theorem 499.3 and its physical fixture remain valid on all of $[3,6]$;
the new $[3,4]$ results do not shorten that earlier interval.

### 500.A. Literal physical data and all complex tangent directions

Use precisely Wu's original (3.54)–(3.55), in the normalization (499.1)–(499.3).
Occupation order is $00,01,10,11$, trace is ordinary, logarithms are natural,
and Hilbert–Schmidt norms are unnormalized. The absolute fields and common
cap, rather than only their ratio, are

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad N=e^*e,\quad Z=I-2N,\qquad
J_w=e\otimes I=E_{02}+E_{13},\quad J_c=Z\otimes e=E_{01}-E_{23},\\
(\beta_w,\beta_c)=(3\log2,12\log2),\quad\beta=12\log2,\quad
(z_w,z_c)=(8,4096),\quad D=\operatorname{diag}(1,4096,8,32768)/36873,\\
\mathcal K_V(X)=\tfrac12\{V^*V,X\}-V^*XV,\qquad
L=\sum_{j=w,c}\frac{2(\mathcal K_{J_j}+z_j\mathcal K_{J_j^*})}{1+z_j}.
\end{gathered}
\tag{500.1}
$$

The cold CAR minus sign is essential. Passage to Wu's backward Wick gauge
conjugates both jumps and input by $C=\operatorname{diag}(1,1,1,-1)$,
which commutes with $D$. For real $s>1$, $s'=s/(s-1)$, retain exactly

$$
\begin{aligned}
\theta&=1/s,\quad a=1-\theta,\quad K=s^2/(s-1),\quad G=D^{1/(2s)},\\
M&=GXG,\quad T=\operatorname{Tr}M^s,\quad\rho=M^s/T,\\
\alpha_s&=\frac{K\sinh(\beta/(2s))\sinh(\beta/(2s'))}{\beta\sinh(\beta/2)},\\
E_s(X)&=\frac K4\operatorname{Tr}[M^{s-1}GL(X)G],\\
H_D(X)&=\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D),\\
\Phi_s(\rho)&=[E_s(X)-\alpha_sH_D(X)]/T.
\end{aligned}
\tag{500.2}
$$

Thus (3.54) is the original sign obligation $E_s\ge\alpha_sH_D$.
Both entropy subtractions and the physical factor $K/4$ are retained.
Every faithful complex density and every faithful path below are realized
by $X(t)=G^{-1}\rho(t)^{1/s}G^{-1}$, with $T=1$, at these same data.

In a complex frame $\rho=U\operatorname{diag}(p)U^*$, put
$w^j_{il}=|(U^*J_jU)_{il}|^2$ (target index first),
$\gamma_j=K/[2(1+z_j)]$, $U_j=\gamma_jz_j^a$,
$V_j=\gamma_jz_j^\theta$, and
$q_j=\gamma_j(z_j-1)-\alpha_s\beta_j\ge0$.
The accepted reward is $\Phi_s=c+\alpha_sS-R$, where
$c=\sum_j\gamma_jz_j-\alpha_s\sum_j\log(1+z_j)$ and $R$ is (499.3).
For $\mathcal P_{r,\rho}=D(\rho^r)$ the Schur multiplier is
$d_r(u,v)=(u^r-v^r)/(u-v)$, with $d_r(u,u)=ru^{r-1}$.
The full gradient (499.9), modulo a scalar matrix, is

$$
\begin{aligned}
\mathcal G_s={}&cI-\sum_jq_jN_j-\alpha_s(\log\rho+I)\\
&-\sum_jU_j[\mathcal P_{a,\rho}(J_j\rho^\theta J_j^*)
+\mathcal P_{\theta,\rho}(J_j^*\rho^aJ_j)]\\
&-\sum_jV_j[\mathcal P_{\theta,\rho}(J_j\rho^aJ_j^*)
+\mathcal P_{a,\rho}(J_j^*\rho^\theta J_j)].
\end{aligned}
\tag{500.3}
$$

The exact full Hessian is $D^2\Phi_s(\rho)[H,H]
=\operatorname{Tr}(H\,D\mathcal G_s(\rho)[H])$ for every Hermitian
trace-zero $H$, including imaginary and noncommuting directions.
Theorem 499.2 retains BOTH conditions $\mathcal G_s\in\mathbb RI$ and
$D^2\Phi_s[H,H]\ge0$ for every such $H$; no spectral restriction replaces
them. On commuting paths $H=U\operatorname{diag}(p_if_i)U^*$, $\sum p_if_i=0$,
Theorem 499.1 gives exactly

$$
\begin{aligned}
D^2\Phi_s[H,H]&=\mathcal E_{p,s}(f)-\alpha_s\operatorname{Var}_p(f),\\
\mathcal E_{p,s}(f)&=\sum_{j,i,l}
\frac{z_j^ap_i^ap_l^\theta+z_j^\theta p_i^\theta p_l^a}{2(1+z_j)}
w^j_{il}(f_i-f_l)^2,\\
\operatorname{Var}_p(f)&=\sum p_if_i^2-(\sum p_if_i)^2.
\end{aligned}
\tag{500.4}
$$

At ties every fixed frame and splitting direction is admissible. All
weights throughout come from actual common physical frames, not freely
specified transition tables.

### 500.B. A noncommuting Bell descent certificate

Let $U_B$ have columns $\Phi_+,\Phi_-,\Psi_+,\Psi_-$, with
$\Phi_\pm=(00\pm11)/\sqrt2$ and $\Psi_\pm=(01\pm10)/\sqrt2$.
Set $\rho_B=U_B\operatorname{diag}(p)U_B^*$ and
$H_B=U_B(E_{01}+E_{10})U_B^*$.

**theorem 500.1 (Bell-sector descent, with ties and a complex collar).**
For every positive probability vector $p$ with $\min p/\max p\ge1/3$,
and every real $s\in[3,4]$,

$$
(U_B^*\mathcal G_sU_B)_{01}>\frac{226929}{13110400}>\frac1{100},
\qquad D\Phi_s(\rho_B)[-H_B]<-\frac1{50}.
\tag{500.5}
$$

The same holds for $V\rho_BV^*$ in direction $-VH_BV^*$, where
$V=\operatorname{diag}(1,e^{i\phi_w})\otimes
\operatorname{diag}(1,e^{i\phi_c})$.
The entire compact phase sector has one uniform relatively open
neighborhood among complex trace-one densities containing no local minima,
simultaneously for $s\in[3,4]$. No numerical radius is asserted.

Proof. Direct transformation of the literal jumps gives

$$
U_B^*J_wU_B=\tfrac12
\begin{pmatrix}0&0&1&-1\\0&0&1&-1\\1&-1&0&0\\1&-1&0&0\end{pmatrix},\quad
U_B^*J_cU_B=\tfrac12
\begin{pmatrix}0&0&1&1\\0&0&1&1\\-1&1&0&0\\1&-1&0&0\end{pmatrix}.
\tag{500.6}
$$

Write $S_r(I)=\sum_{k\in I}p_k^r$,
$B_{il}=d_a(p_i,p_l)S_\theta(O)-d_\theta(p_i,p_l)S_a(O)$,
where $O$ is the opposite Bell pair. With $\Delta_j=U_j-V_j$,
$\Sigma=\sum_j(U_j+V_j)$, the FULL Bell gradient is

$$
\begin{aligned}
g_{01}&=(q_w+q_c)/2-(\Delta_w+\Delta_c)B_{01}/4,\\
g_{23}&=(q_w-q_c)/2-(\Delta_w-\Delta_c)B_{23}/4,\\
g_{ii}&=c-(q_w+q_c)/2-\alpha_s(\log p_i+1)\\
&\quad-\tfrac\Sigma4[a p_i^{-\theta}S_\theta(O_i)
+\theta p_i^{-a}S_a(O_i)].
\end{aligned}
\tag{500.7}
$$

All cross-block entries vanish. Hence its differential on an arbitrary
Hermitian trace-zero tangent in this frame is
$\sum_i g_{ii}H_{ii}+2g_{01}\Re H_{01}+2g_{23}\Re H_{23}$.
Imaginary directions have not been omitted; ties use the stated limits.
Putting $m=\min p$, $M=\max p$, the mean-value formula yields
$B_{01}\le2a(M/m)^\theta\le(3/2)3^{1/3}<87/40$.
The native coefficient ordering and elementary power bounds give

$$
\frac{q_w}{K}>\frac{19}{72},\quad q_c\ge0,\quad
0\le\frac{\Delta_w}{K}<\frac{47}{270},\quad
0\le\frac{\Delta_c}{K}\le\frac{252}{4097},\quad K\ge\frac92.
\tag{500.8}
$$

Indeed $\alpha_s/K<1/(2\beta)$ follows from
$\sinh(b\theta)\sinh(b(1-\theta))
=[\cosh b-\cosh(b(1-2\theta))]/2<\sinh b/2$, $b=\beta/2$.
Use $\beta_w=\beta/4$, $2^{1/4}<6/5$,
$8^{1/4}>5/3$, and $3^{1/3}<29/20$ for the other bounds.
Consequently

$$
g_{01}>\frac94\left[\frac{19}{72}
-\frac{87}{80}\left(\frac{47}{270}+\frac{252}{4097}\right)\right]
=\frac{226929}{13110400}.
$$

Trace pairing with $-H_B$ proves (500.5). Here $H_B$ has operator norm
one and Hilbert–Schmidt norm $\sqrt2$. Since $m\ge1/12$, the path stays
faithful for $|t|<1/12$. Physical phases preserve $D,L,\Phi_s$.
Compactness of the probability sector, phase torus and exponent band,
and continuity of the full derivative, give some $\eta\in(0,1/24)$
such that every density within HS distance $\eta$ has a derivative
less than $-1/100$ in a direction attached to a nearby sector point.
This is a full complex collar, including all hypothesis boundaries. $\square$

“Projection-free” in the source proposal describes the descent certificate:
it imposes no additional chosen spectral-cut hypothesis and uses a direction
that need not commute with the state. Bell diagonality itself prescribes
eigenvectors and commuting projections. Theorem 500.1 is a Bell/phase-sector
theorem with a collar, not an arbitrary-frame first-order exclusion.

### 500.C. Compression replaces rounding and enlarges the intrinsic cut region

**theorem 500.2 (intrinsic rank-two warm-cut exclusion).**
At (500.1), for every real $s\in[3,4]$ and every faithful complex density
of ratio at least $1/2$, define

$$
W_2(\rho)=\min\{\|[P,J_w]\|_{\mathrm{HS}}^2:
P=P^*=P^2,\ \operatorname{Tr}P=2,\ [P,\rho]=0\}.
\tag{500.9}
$$

If $W_2(\rho)\le1/16$, a minimizing $P$, $A=\operatorname{Tr}(\rho P)$,
and $H=\rho(P-AI)$ satisfy

$$
D^2\Phi_s(\rho)[H,H]<-\frac{2527}{16592850}<-\frac1{7000}.
\tag{500.10}
$$

This excludes local and global minima, including ties, all complex cold
orientations and all hypothesis boundaries. More generally, with ratio
$r=\min p/\max p$, any actual commuting rank-two cut with warm norm $w$
is excluded whenever
$C(r)[(136/375)w^2+520/4097]\le1/4$,
where $C(r)=(1+3r)/[2r(1+r)]$ is precisely Lemma 499.5.

Proof. Expanding the commutator and using $JJ^*+J^*J=I$ gives

$$
\|[P,J]\|_{\mathrm{HS}}^2=\operatorname{Tr}P-2\|PJP\|_{\mathrm{HS}}^2.
\tag{500.11}
$$

For rank two the cold bound is therefore $2$, sharply attained by
$P=I\otimes|0\rangle\langle0|$, independently of the warm norm.
Writing $M=\lambda_{\max}(\rho)$ and
$h_j(s)=(z_j^\theta+z_j^a)/[2(1+z_j)]$, (500.4) implies
$\Phi_s''\le M[h_ww^2+2h_c]-\alpha_s A(1-A)$.
On the entire real band, convexity and symmetry in $\theta$ give
$h_w<136/375$, $h_c\le260/4097$, while coefficient monotonicity gives
$\alpha_s\ge\alpha_3=255/(1456\log2)>1/4$.
Lemma 499.5 and $A(1-A)\ge2/9$ yield the exact reserve

$$
\frac14-\frac53\left[\frac{136}{375\cdot16}+\frac{520}{4097}\right]
=\frac{2527}{3687300},\qquad
\frac29\frac{2527}{3687300}=\frac{2527}{16592850}.
\tag{500.12}
$$

The minimizing set in (500.9) is nonempty and compact, also at ties.
Simultaneous diagonalization of the ACTUAL $P,\rho$ makes
$\rho+tH$ faithful and trace one for $|t|<1$. No rounded projection
enters this variation. At $w=0$ the same criterion admits $r\ge2/5$,
since $C(2/5)=55/28$ and $1/4-(55/28)(520/4097)=79/114716>0$. $\square$

The threshold has grown from $1/25$ in Corollary 499.6 to $1/4$ in the
warm NORM; $W_2$ is its square. Strict attained coverage is witnessed by

$$
\begin{gathered}
c_0=143/145,\quad z_0=24/145,\quad Y=i(e^*-e),\quad
q_\pm=(I+c_0Y\pm z_0Z)/2,\\
\rho_{\rm new}=\operatorname{diag}(8q_++6(I-q_+),
7q_-+5(I-q_-))/26.
\end{gathered}
\tag{500.13}
$$

This nonreal density has four distinct eigenvalues $8,7,6,5$ over $26$,
ratio $5/8$, and squared warm norms of its six rank-two spectral cuts,
paired with complements, equal to $1152/21025$, $2$, $40898/21025$.
Their minimum lies strictly between $1/625$ and $1/16$, so EVERY old
existential warm-cut test fails. The minimum squared HS distance from
any such cut to a phase-equatorial product cut is $4/145>1/10000$;
the other types give $2$. Thus the old equatorial tube does not rescue
this fixture. This is a statement about actual densities and all their
spectral cuts, rather than a comparison of two chosen projections.

### 500.D. One common mass comparison and a nonbinary physical certificate

**lemma 500.3 (uniform-to-distinct mass comparison).**
Fix an actual complex frame and the jumps (500.1). Let
$\epsilon=10^{-6}$, $x_i=1+i\epsilon$ for $i=0,1,2,3$,
$T_* =\sum_i x_i^3$, $p_i=x_i^3/T_*$, and
$\lambda=(1+3\epsilon)^3$. For every real $s>1$ and every nonconstant
real vector $f$, the actual quotient
$\mathcal R_{p,s}(f)=\mathcal E_{p,s}(f)/\operatorname{Var}_p(f)$ obeys

$$
\lambda^{-2}\mathcal R_{\mathrm{unif},s}(f)
\le\mathcal R_{p,s}(f)\le\lambda^2\mathcal R_{\mathrm{unif},s}(f),
\qquad \lambda^2<(50001/50000).
\tag{500.14}
$$

Proof. Each $p_i$ and each $p_i^ap_l^\theta$ lie between
$1/(4\lambda)$ and $\lambda/4$. Apply these bounds to the positive
energy cells and to
$\operatorname{Var}_p(f)=\min_b\sum p_i(f_i-b)^2$.
Both energies and variances are within factors $\lambda^{-1},\lambda$
of uniform values. The displayed power bound is rational arithmetic.
This compares masses at each real exponent; it makes no lossless
cubic-to-real transfer assertion. $\square$

Set $u=43/50$ and take the real orthogonal frame with rows

$$
U_R=\begin{pmatrix}
1/\sqrt{u+2}&1/\sqrt{u+2}&\sqrt{u}/\sqrt{u+2}&0\\
\sqrt{u}/\sqrt{2(u+2)}&\sqrt{u}/\sqrt{2(u+2)}&-2/\sqrt{2(u+2)}&0\\
1/\sqrt2&-1/\sqrt2&0&0\\0&0&0&1
\end{pmatrix}.
\tag{500.15}
$$

If $a_0,b_0,c_0,d_0$ are respectively its first, third, second and fourth
row-transposes, direct multiplication gives
$U_R^*J_wU_R=a_0b_0^\top+c_0d_0^\top$ and
$U_R^*J_cU_R=a_0c_0^\top-b_0d_0^\top$.
The directed squared entries are rational; the cold sign is retained.
Let $V=I\otimes\operatorname{diag}(1,i)$, $U=VU_R$, and

$$
\rho_*=U\operatorname{diag}(p)U^*,\quad
f=(1,1,-26/25,-24/25),\quad
f_c=f-(\sum p_if_i)\mathbf1,\quad
H_*=U\operatorname{diag}(p_i(f_c)_i)U^*.
\tag{500.16}
$$

The $p_i$ of Lemma 500.3 are positive, distinct, and of ratio $>1/3$.
This is a genuinely nonreal density: its physical $01$ entry before $V$
is a nonzero real multiple of $p_0+p_1-2p_2$ and becomes imaginary.
It does not commute with $D$. The nonzero Hermitian trace-zero $H_*$ is
an actual commuting tangent and defines a two-sided faithful path.

**theorem 500.4 (multilevel descent while every binary cut passes).**
For the fixture (500.16), throughout the explicit real interval
$s\in[3,3000001/1000000]$,

$$
D^2\Phi_s(\rho_*)[H_*,H_*]<-1/20000,
\qquad \mathcal R_{p,s}(\mathbf1_A)>\alpha_s+1/5000
\quad(\varnothing\ne A\subsetneq\{0,1,2,3\}).
\tag{500.17}
$$

Consequently it is no local or global minimum, though none of its binary
spectral cuts detects that failure, including ranks one, two and three.

Proof. At uniform masses the quotient is the ordinary graph Rayleigh
quotient with unordered edge weights
$b_{il}=h_w(w^w_{il}+w^w_{li})+h_c(w^c_{il}+w^c_{li})$.
At $s=3$, $h_w=1/3$, $h_c=136/4097$, and the six ACTUAL weights are

$$
b_{01}=\frac{1774750}{14784627},\quad
b_{02}=b_{12}=\frac{1766285}{29569254},\quad
b_{03}=b_{13}=\frac{13795}{206778},\quad b_{23}=\frac{100}{429}.
\tag{500.18}
$$

They give $R_f=4672154585/18495568377$. The seven binary quotients,
using masks $1,\ldots,7$ on labels $0,1,2$ and complementing to omit
label $3$, are exactly

$$
\frac{1619660}{4928209},\ \frac{1619660}{4928209},\
\frac{3738970}{14784627},\ \frac{20850340}{44353881},\
\frac{7090535}{14784627},\ \frac{7090535}{14784627},\
\frac{1060}{2169}.
\tag{500.19}
$$

Their minimum $R_{\rm cut}=3738970/14784627$ is attained at
$\{0,1\}|\{2,3\}$. Rational logarithm bounds give
$252669/10^6<\alpha_3<252670/10^6$.
On $[3,4]$, $0\le h_j'(s)\le\beta_jh_j(s)/s^2<1$.
For Hermitian $F$, the CAR identity implies
$\|[F,J]\|_{\mathrm{HS}}^2\le2\operatorname{Tr}F^2$;
therefore every uniform quotient has derivative between $0$ and $4$.
Also $0\le\alpha_s'<1$: the increasing function
$g(t)=(\beta/2)\coth(\beta t/2)-1/t$ lies in $(0,\beta/2)$ and
$\alpha_s'/\alpha_s=[g(1-\theta)-g(\theta)]/s^2$;
use $\alpha_s\le1/2$ and $\beta<42/5$.
With $\delta=10^{-6}$, exact fractions give

$$
\frac{252669}{10^6}-\lambda^2(R_f+4\delta)>\frac1{20000},\qquad
\frac{R_{\rm cut}}{\lambda^2}
-\left(\frac{252670}{10^6}+\delta\right)>\frac1{5000}.
\tag{500.20}
$$

Lemma 500.3 proves both quotient assertions on the entire real interval.
Finally $\operatorname{Var}_{\rm unif}(f)=1251/1250$, so
$\operatorname{Var}_p(f)\ge(1251/1250)/\lambda>1$, proving the Hessian
magnitude. Distinct eigenvalues make the seven tests exhaustive. $\square$

### 500.E. Positive entire spectral Hessian with full first-order descent

**theorem 500.5 (an exact limit of spectral-only exclusion).**
Use the SAME distinct masses from Lemma 500.3, but set
$U=VU_B$ and $\rho_{B*}=U\operatorname{diag}(p)U^*$.
For every real $s\in[3,4]$ and every nonconstant real $f$, centered for
$H=U\operatorname{diag}(p_if_i)U^*$,

$$
D^2\Phi_s(\rho_{B*})[H,H]>
\frac3{100}\operatorname{Var}_p(f)>0.
\tag{500.21}
$$

These are all nonzero commuting Hermitian trace-zero directions, yet
Theorem 500.1 gives a full first-order descent direction throughout $[3,4]$.

Proof. The two literal Bell squared-weight tables coincide. The uniform
Rayleigh graph is $K_{2,2}$ with edge weight $(h_w+h_c)/2$ and positive
Laplacian eigenvalues $h_w+h_c,h_w+h_c,2(h_w+h_c)$.
Lemma 500.3 bounds the actual minimum quotient below by
$(h_w+h_c)/\lambda^2$. Coefficient monotonicity and $\log2>2/3$ give
$\alpha_s\le\alpha_4=1022/(5265\log2)<511/1755<3/10$.
Since $h_w\ge1/3$,

$$
\frac{D^2\Phi_s[H,H]}{\operatorname{Var}_p(f)}
\ge\frac{h_w+h_c}{\lambda^2}-\alpha_s
>\frac1{3\lambda^2}-\frac3{10}>\frac3{100}.
\tag{500.22}
$$

The state is nonreal: its physical $03$ entry before $V$ is
$(p_0-p_1)/2\ne0$ and becomes imaginary. Its rank-two spectral cuts have
squared warm norms $2,1,1$ modulo complements, so none meets the old or
new cut bound. At $s=3$ the exact Bell gradient and descending derivative are

$$
g_{01}=\frac{174632082195128225}{300768300768100256},\qquad
D\Phi_3[-VH_BV^*]=
-\frac{174632082195128225}{150384150384050128}.
\tag{500.23}
$$

Theorem 500.1 proves descent on the entire band. Distinct masses are
essential: a single Bell frame at $I/4$ would not test all commuting
directions, because every frame there is allowed. $\square$

This limits spectral-cut and even entire spectral-Hessian exclusion of
nonminima. It does not limit the full stationary/full-Hessian program:
the failed full first-order condition is precisely what removes this state.

### 500.F. Native values, exact minimum, and unchanged clock

Both near-uniform fixtures have POSITIVE original deficit at $s=3$.
Independent physical contraction $(9/8)\operatorname{Tr}[M^2\mathcal B(M)]/T$
agrees with the directed-cell energy. Since $p_i=x_i^3/T_*$, the mixed
monomials are rational, and actual occupations
$n_l^j=\sum_i w^j_{il}$ give

$$
D(\rho\Vert D)=\sum p_i\log p_i+\log36873
-\log2\,[3\sum p_i n_i^w+12\sum p_i n_i^c].
\tag{500.24}
$$

Binary-scaled atanh sums with positive rational geometric tails enclose

$$
\begin{aligned}
\Phi_3(\rho_*)&\in(432233296033,432233296034)/10^{12},\\
\Phi_3(\rho_{B*})&\in(432233812782,432233812783)/10^{12},\\
\frac{43}{100}&<\Phi_3(\rho_*),\Phi_3(\rho_{B*})<\frac9{20}.
\end{aligned}
\tag{500.25}
$$

Thus descent and negative curvature are not negative deficits or
counterexamples to (3.54). If a point with negative second variation is
not stationary, two-sided Taylor averaging still gives a smaller endpoint.
No uniform step size or preservation of the sufficient test region is needed.

**corollary 500.6 (exact minimum survives these explicit exclusions).**
At the fixed data (500.1), let $\mathcal C_q$ be the inherited faithful
floor domain of Theorem 499.2 on $[3,4]$. For each exponent let
$\mathcal O_s$ be the union of the regions certified to contain no local
minima above, using Theorem 500.4 only on its stated smaller interval.
Then $\mathcal C_q\setminus\mathcal O_s$ contains an attaining global
minimizer, and its minimum equals the original all-density minimum.

Proof. Theorem 499.2 places every global minimum in $\mathcal C_q$ and
imposes the full conditions (499.7). Every newly excluded point has an
actual faithful descent or negative-curvature path and hence is not a
local minimum. No global minimizer was removed. $\square$

The original clock, including its factor $1/2$, remains

$$
\begin{aligned}
N_s(X)&=\|D^{1/(2s)}XD^{1/(2s)}\|_s,\quad
B_s(\beta)=\frac{\sinh((1-1/s)\beta/2)}{\sinh(\beta/(2s))},\\
\tau(s,r,\beta)&=\tfrac12\log[B_r(\beta)/B_s(\beta)],\\
\left.\frac d{d\eta}\log N_{s+\eta}
(e^{-\tau(s,s+\eta,\beta)L}X)\right|_0
&=-\frac{\Phi_s(\rho)}{s^2\alpha_s}.
\end{aligned}
\tag{500.26}
$$

The VALUE determines clock sign; a Hessian or gradient cannot replace it.
Global sign and equality on the remaining faithful full-matrix stationary,
nonnegative-full-Hessian candidates remain outstanding, even at these
two-CAR fields. Nothing here resolves arbitrary modes, signs, fields,
all real exponents, or Wu's Conjecture 3.14.

### 500.G. Byte provenance, editorial resolution, replay and formalization boundary

The proposal's header and receipt name historical pin
`a50b6437e6fb48e4fd22225e85ed7179a0bf349a`; the independent audit requested
`1cfb207a24cbc172890aef5009f46c164ccecaff` and observed final shared HEAD
`307658b0a57b45aeb397a3619837766bea533645`.
This append binds to the LAST immutable pin. Its continuation X has SHA-256
`5838118e419fd5f3adc8336a6561496c1b0468896eb27e5b87099fc0ff7bf0c5`.
The reviewed continuation, all-real and rank-two manuscript hashes match
the proposal receipt, audit receipt and this pin; the preserved original
Wu v1 HTML hash is
`c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.
Historical labels are reconciled by this byte bridge, not overwritten.

The reviewed proposal SHA-256 is
`a79c52a756799f3985c7bafa2d4c7acaafa43f54dfbcaeddaa07d42ce9803e89`;
the independent audit SHA-256 is
`fba68100e839de7316c0d57667fa4a64c5ae31e65eefa11997191f0e64230829`.
Its verdict approves A–D with two editorial comments. The pin bridge above
and the Bell-sector/operator-norm clarification after Theorem 500.1 resolve
them without changing any original proof, audit, replay or receipt bytes.
The proposal author and independent auditor retain their respective credit.
This rendering is implementation under owner acceptance, without a further
independent audit, Lean/kernel proof, frozen coverage or official acceptance.

Closest antecedents are (499.4), (499.9), Theorem 499.2,
Theorem 499.4, Lemma 499.5 and Corollary 499.6; earlier cubic
Proposition 16.1 and Proposition 34.4/Corollary 34.5 retain their credit.
Continuation IX §473 varies fields at fixed density and does not establish
the present fixed-field state descent. No disjointness from all earlier
positive-deficit sectors or exhaustive external novelty claim is asserted.
The bounded Library search and generic Mathlib Rayleigh/Hermitian/PSD
antecedents recorded in the proposal are not a native Wu sign theorem.

The compact retained packet is `replay/wu-faithful-cut-optimization-500/`:
original proof/replay/results/source receipt, independent audit/replay/results/
pin receipt, the prepared append, and publication metadata. The unchanged
standard-library replays have respectively 57 and 74 exact checks; analytic
bounds above, not finite exponent samples, certify the real intervals.
Requests #1256 targets are precisely Theorems 500.1, 500.2, 500.4, 500.5,
Lemma 500.3 and Corollary 500.6 with their displayed hypotheses and margins;
they depend on the native normalization and full conditions in §499.
No new formalized declaration or generated atom ID is asserted here.
The source remains `wu-cubic-signed-cold-spectral-transfer-continuation-x`
with native atomizer `generic-v1`; sole-writer ingestion and owner acceptance
are separate from preparation. Existing source authorship and license remain.

## 追加锚（本行以下为增补区）
