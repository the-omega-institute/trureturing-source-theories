# Wu cubic signed cold spectral transfer, continuation X — an exact sign sector and shared-edge CAR feasibility

This volume continues [Continuation IX, §§483–486](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IX.md) at immutable Theory commit [`cbe2a04d7d6b62ec9aeb1501d934044c3a275fe6`](https://github.com/the-omega-institute/trureturing-source-theories/commit/cbe2a04d7d6b62ec9aeb1501d934044c3a275fe6). Continuation IX and its existing sections remain byte-for-byte unchanged. This new volume uses `generic-v1` and preserves its published text; subsequent additions belong after its terminal append anchor.

The original model, one-mode theorem, coefficient and Conjecture 3.14 are due to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1). The results here are ordinary mathematical proofs with finite exact arithmetic. Formalization and any frozen proof status belong to the main repository's separate verification process.

## 487. Exact sector sign and equality at the Gibbs spectrum, with shared CAR disk and annulus criteria

### 487.1. The fixed original functional and the exact scope of the relaxations

Use ordinary trace, natural logarithms, occupation coordinates $00,01,10,11$ with the warm coordinate first, target index first, and the literal signed jumps

$$
 e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
 J_w=e\otimes I,\qquad J_c=Z\otimes e.
 \tag{487.1}
$$

Fix exponent $3$, actual root odds $(t_w,t_c)=(2,16)$, actual fields $(3\log2,12\log2)$, and common cap $12\log2$. The ordered cubic roots, masses and total mass are

$$
 x=(2,1,1/8,1/16),\qquad m_i=x_i^3,\qquad
 T=\sum_i m_i=\frac{36873}{4096}.
 \tag{487.2}
$$

For a common complex eigenframe set $A^a_{ij}=\langle\psi_i,J_a\psi_j\rangle$, $V^a_{ij}=|A^a_{ij}|^2$, $V^w=W$, $V^c=C$, and $q_i^a=\sum_jV^a_{ij}$. These $q_i^a$ are empty occupations, while $V^a_{ii}$ are loop squares. In this labeling the Gibbs occupations are $q^{w,0}=(0,1,0,1)$ and $q^{c,0}=(0,0,1,1)$.

Throughout this section the objective is exactly IX.(483.4):

$$
 \begin{aligned}
 \Phi=T\Delta_{\rm rel}
 &=\sum_{a,i,j}\frac9{4(1+t_a^3)}(t_ax_i-x_j)^2(t_ax_i+x_j)V^a_{ij}
   -\sum_{a,i}f_am_i(q_i^a-q_i^{a,0})\\
 &=c\cdot V+\frac{3161745}{5963776},\qquad
 (f_w,f_c)=\left(\frac{765}{1456},\frac{765}{364}\right).
 \end{aligned}
 \tag{487.3}
$$

In particular, this is the original positive-generator deficit. The two actual rates are $2/(1+t^3)$ and $2t^3/(1+t^3)$, the prefactor from Wu (2.4) is $9/8$, and the directed energy cell is

$$
 \frac9{4(1+t^3)}
 (t^3m_i+m_j-t^2x_i^2x_j-tx_ix_j^2).
 \tag{487.4}
$$

It equals the factored cell in (487.3). Wu's (3.55) gives $\alpha_3^*(12\log2)=255/(1456\log2)$. IV.255's entropy numerator is $(12399/4096)\log2$, giving exactly the rational constant in (487.3). No field, mixed power, logarithm or coefficient is approximated.

Let $\mathcal R_{\rm join}$ have precisely the definition of Proposition 486.1. Thus it retains nonnegativity, eight balances, ten shared budgets, twelve IV.268 projection rows, twenty-eight IV.271 occupation rows, the continuous IV.275.1 spectator family and its affine consequences, all six sharp upper and lower charge profiles and their refined mixed directions, individual loop bounds, trace-zero polygons, and all relabelled IV.277 bounds with constant $288$. It also retains **both** real loop Grams of (484.1)–(484.3), PSD with rank at most two and with the full two-directed-root capacities, and the **entire** nonnegative-weight family (483.9) on all six cuts, with Lemma 485.1's closed endpoint conventions. Using a subset of these conditions in a lower proof leaves the definition intact.

Define $\mathcal R_{\rm diag}$ as a projection of a further lifted system. In addition to $\mathcal R_{\rm join}$, require a single pair of complex matrices $A^w,A^c$ with $|A^a_{ij}|^2=V^a_{ij}$. Their diagonals $z_i^a=A^a_{ii}$ must sum to zero and must themselves supply the two loop Grams and every full capacity. For every vertex $i$, require

$$
 \begin{aligned}
 (z_i^a)^2+\sum_{j\ne i}A^a_{ij}A^a_{ji}&=0 &&(a=w,c),\\
 2z_i^wz_i^c+\sum_{j\ne i}(A^w_{ij}A^c_{ji}+A^c_{ij}A^w_{ji})&=0,\\
 2z_i^w\overline{z_i^c}+\sum_{j\ne i}
 (A^w_{ij}\overline{A^c_{ij}}+A^w_{ji}\overline{A^c_{ji}})&=0.
 \end{aligned}
 \tag{487.5}
$$

The same amplitudes occur in all equations and at both endpoints of every edge. These are the diagonal parts of same-mode nilpotency, direct cross-CAR, and adjoint cross-CAR. No offdiagonal CAR or physical unitary realization is assumed in this relaxation. Every physical common frame supplies such a lift, so

$$
 \{\text{physical transition tables at (487.2)}\}
 \subseteq\mathcal R_{\rm diag}\subsetneq\mathcal R_{\rm join}.
 \tag{487.6}
$$

The strict inclusion follows from IX.486's table: at vertex zero its reverse same-mode products all vanish while both loops are positive, and its adjoint edge products all vanish while $2\sqrt{W_{00}C_{00}}=1/2048000000$. Its exclusion was already proved in Proposition 486.2; it is not a new negative physical example.

### 487.2. An exact positive dual certificate and complete sector equality

**Theorem 487.1 (sign and equality on an explicit loop sector).** For every $V\in\mathcal R_{\rm join}$, put $L_0=195468722176$ and

$$
 \begin{aligned}
 L_0H(V)={}&274174633620W_{00}+146206194204W_{11}\\
 &-15284565564C_{00}-13148063700C_{11}
   +632978376C_{22}-68740824C_{33}.
 \end{aligned}
 \tag{487.7}
$$

Then $\Phi\ge H(V)$. In the sector

$$
 C_{00}+C_{11}+C_{33}\le9(W_{00}+W_{11}),
 \tag{487.8}
$$

one has the explicit bound

$$
 \Delta_{\rm rel}\ge
 \frac{8645104128(W_{00}+W_{11})+632978376C_{22}}{L_0T}\ge0.
 \tag{487.9}
$$

In particular, the entire cold-zero-loop slice is included, with offdiagonal transitions subject to the unchanged joined constraints. Equality in (487.8) is possible exactly at the transition table

$$
 W_{10}=W_{32}=C_{20}=C_{31}=1,
 \qquad\text{all other entries zero}.
 \tag{487.10}
$$

The same conclusions hold on $\mathcal R_{\rm diag}$. For physical densities, the zero density-normalized deficit in this sector occurs exactly at

$$
 D=\frac{\operatorname{diag}(1,8)}9\otimes
       \frac{\operatorname{diag}(1,4096)}{4097}.
 \tag{487.11}
$$

Proof. For a two-element cut $A$ write $D_a$ for its total unoriented crossing mass, $h_a=\sum_{i\in A}q_i^a-1$, $H_a=h_a+1$ and $q=|h_w|+|h_c|\le1$. The inherited profiles give, for each $\varepsilon\in\{-1,1\}^2$, the valid linear rows

$$
 \begin{aligned}
 U(A;\varepsilon):\quad D_w+D_c+2\varepsilon_wH_w+2\varepsilon_cH_c
 &\le4+2(\varepsilon_w+\varepsilon_c),\\
 L(A;\varepsilon):\quad-D_w-D_c+2\varepsilon_wH_w+2\varepsilon_cH_c
 &\le2(\varepsilon_w+\varepsilon_c).
 \end{aligned}
 \tag{487.12}
$$

Indeed, $D_w+D_c\ge1+q^2\ge2q$. For the upper row use $D_w+D_c\le F(q)\le4-2q$ from (482.2). On the high branch the last comparison is $3-q^2\le4-2q$. On the low branch its difference is $2q(q+1-\sqrt3)\le0$, since $q\le1/\sqrt3\le\sqrt3-1$. Finally $\varepsilon_wh_w+\varepsilon_ch_c\le q$.

One further row is the inherited spectator tangent

$$
 P:\quad C_{01}+C_{10}-2(q_0^w-q_1^w)\le2.
 \tag{487.13}
$$

For example it follows from the full warm-loop capacity of pair $01$ by discarding its nonnegative loop-sum square and directed-root cross term, then using $y^2\ge-2y-1$. It is also IV.(271.2) with $a=c$, $b=w$, $t=-1$. This use of a weaker tangent does not weaken the imposed full capacities.

Take seven upper rows $B_j\cdot V\le b_j$ in the following order, and the positive multipliers $Z_j$ shown:

| Row | $b_j$ | $Z_j$ |
| --- | ---: | ---: |
| $P$ | $2$ | $44635062768$ |
| $U(01;+,-)$ | $4$ | $2987516103$ |
| $L(01;+,-)$ | $0$ | $3493910373$ |
| $U(03;-,-)$ | $0$ | $358695666$ |
| $U(13;+,-)$ | $4$ | $14493528$ |
| $U(13;+,+)$ | $8$ | $22158234$ |
| $U(23;+,+)$ | $8$ | $316685028$ |

Let $E\cdot V=\sum_j(W_{2j}+W_{j2})=1$ be one of the eight balances, and put $Y=359556036$. Expanding the literal coefficients $c$ of (487.3) gives

$$
 R=L_0c-YE+\sum_jZ_jB_j,
 \qquad
 L_0\frac{3161745}{5963776}+Y-\sum_jZ_jb_j=0.
 \tag{487.14}
$$

The row-major residual matrices are exactly

$$
 R^w=\begin{pmatrix}
274174633620&1300780772472&2127978169608&2179089998124\\
0&146206194204&364164237456&378124443828\\
336967627260&34279903740&0&1005443208\\
364883349528&42223872024&0&0
\end{pmatrix},
 \tag{487.15}
$$

$$
 R^c=\begin{pmatrix}
-15284565564&149224133016&203820811260&210409109340\\
0&-13148063700&12328415844&14387971524\\
0&0&632978376&1057495308\\
0&0&318822828&-68740824
\end{pmatrix}.
 \tag{487.16}
$$

Thus the exact identity on the balance is

$$
 L_0\Phi=R\cdot V+\sum_j Z_j(b_j-B_j\cdot V).
 \tag{487.17}
$$

Every offdiagonal residual and every slack term on the right is nonnegative. Its six nonzero diagonal terms are precisely $L_0H(V)$. This proves $\Phi\ge H(V)$ without residual repair or a numerical tolerance.

Write $s=W_{00}+W_{11}$ and $k=C_{00}+C_{11}+C_{33}$. Since all entries are nonnegative,

$$
 \begin{aligned}
 L_0H(V)&\ge146206194204s-15284565564k+632978376C_{22}\\
 &\ge8645104128s+632978376C_{22},
 \end{aligned}
 \tag{487.18}
$$

where the second step uses $k\le9s$ and the exact subtraction $146206194204-9\cdot15284565564=8645104128>0$. Division by $L_0T>0$ proves (487.9). The coefficient $9$ is a sufficient integer sector coefficient; no optimality of that coefficient is asserted. Equation (487.7) also proves sign on the larger halfspace $H(V)\ge0$, without the equality classification asserted here for (487.8).

For the equality statement, suppose $\Phi=0$ in (487.8). Equation (487.9) forces $W_{00}=W_{11}=C_{22}=0$, and the sector forces every cold loop to vanish. The remaining positive residuals in (487.17) force all warm entries except $W_{10},W_{22},W_{32},W_{33}$ to vanish, and all cold entries except $C_{10},C_{20},C_{21},C_{30},C_{31}$ to vanish. The eight balances then give

$$
 \begin{gathered}
 W_{10}=1,\quad W_{22}=W_{33}=b,\quad W_{32}=1-2b,\\
 C_{10}=0,\quad C_{20}=C_{31}=1-r,\quad C_{21}=C_{30}=r,
 \qquad 0\le b\le1/2,\quad0\le r\le1.
 \end{gathered}
 \tag{487.19}
$$

The $U(03;-,-)$ slack is $2r$, so its positive multiplier forces $r=0$. The $U(13;+,+)$ slack is $4b-2r$, and hence forces $b=0$. This is (487.10). Conversely that physical Gibbs table has zero score and satisfies all joined and lifted conditions.

A physical frame with these deterministic empty occupations must be $(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$ up to individual phases. The four distinct masses (487.2) then give exactly (487.11). For the original positive-invertible observable, with $M=D^{1/6}XD^{1/6}$ and $\rho=M^3/\operatorname{Tr}M^3$, equality means $X$ belongs to the positive scalar ray. Equality of projected tables does not claim uniqueness of artificial nonphysical amplitude lifts. $\square$

### 487.3. Shared-edge disks: complete complex duality and eleven real cuts

Use unordered edges in the order $01,02,03,12,13,23$, and let $B_{ie}=1$ if vertex $i$ is incident to edge $e$, zero otherwise. This is a nonoriented incidence matrix. For the adjoint relation in (487.5) put

$$
 u_{ij}=A^w_{ij}\overline{A^c_{ij}}+A^w_{ji}\overline{A^c_{ji}},
 \qquad d_i=-2z_i^w\overline{z_i^c}.
 \tag{487.20}
$$

The same $u_{ij}$ occurs at both vertices, so the relation is $Bu=d$. Given offdiagonal squared magnitudes, its exact independent edge range is

$$
 L_{ij}\le|u_{ij}|\le R_{ij},\quad
 L_{ij}=\left|\sqrt{W_{ij}C_{ij}}-\sqrt{W_{ji}C_{ji}}\right|,
 \quad R_{ij}=\sqrt{W_{ij}C_{ij}}+\sqrt{W_{ji}C_{ji}}.
 \tag{487.21}
$$

This follows by adding two complex numbers of those prescribed magnitudes; every intermediate modulus is attained, including zero-radius and tangent cases. The disk relaxation discards only the lower bounds.

**Proposition 487.2 (exact disk criteria).** For any $d\in\mathbb C^4$ and nonnegative $R$, the system $Bu=d$, $|u_{ij}|\le R_{ij}$ is feasible exactly when

$$
 \operatorname{Re}\sum_i\overline{y_i}d_i
 \le\sum_{i<j}R_{ij}|y_i+y_j|
 \qquad\text{for every }y\in\mathbb C^4.
 \tag{487.22}
$$

If $d=e^{i\theta}h$ for a real vector $h$, feasibility is equivalent to the following eleven absolute-value cuts:

$$
 \begin{aligned}
 |h_i|&\le\sum_{j\ne i}R_{ij} &&(4\text{ cuts}),\\
 \left|2h_i-\sum_jh_j\right|
 &\le2\sum_{\substack{j<k\\j,k\ne i}}R_{jk} &&(4\text{ cuts}),\\
 |h_i+h_j-h_k-h_l|&\le2(R_{ij}+R_{kl})
 &&(3\text{ complementary pair partitions}).
 \end{aligned}
 \tag{487.23}
$$

Proof. The image under $B$ of the product of closed disks is compact and convex in $\mathbb C^4\cong\mathbb R^8$. Its support function at $y$ is the right side of (487.22), since each edge can align independently with $y_i+y_j$. Real hyperplane separation proves the converse. The plus sign records the nonoriented incidence and cannot be replaced by a difference.

In the collinear case rotate by $e^{-i\theta}$ and take real parts of any feasible edge allocation. Conversely a real allocation gives a complex one. Thus the exact real image is the zonotope $B\prod_e[-R_e,R_e]$, with support function $\sum_eR_e|y_i+y_j|$ for real $y$.

For completeness, the hyperplanes $y_i+y_j=0$ split $\mathbb R^4$ into pointed polyhedral cones: their common kernel is zero because the full graph contains triangles. On each cone the support inequality is linear, so it suffices on that cone's extreme rays. Such a ray annihilates three independent edge columns. A three-edge graph on four vertices is either a spanning tree or a triangle and one isolated vertex. The triangle equations force its three coordinates to zero and yield one coordinate normal $e_i$. A tree forces equal absolute values and opposite signs across its bipartition. Up to overall sign the resulting normals are the four $e_i$ and the seven nonconstant sign vectors in $\{-1,1\}^4$ with first entry $+1$. Their supports are exactly (487.23). These directions suffice with arbitrary zero radii too, because the same linearity argument applies without a full-dimensional image. The finite replay enumerates all twenty three-edge graphs and recovers precisely these eleven directions. $\square$

For noncollinear complex charges (487.22) remains the exact dual test. Applying (487.23) separately to real projections is not used as a sufficient test: the complex edge allocation must be simultaneous.

### 487.4. Exact annular feasibility and the additional phase coupling

**Proposition 487.3 (two complex variables solve the one-relation edge problem).** For arbitrary $d\in\mathbb C^4$ put $p=(d_0+d_1+d_2-d_3)/2$. Every solution of $Bu=d$ is uniquely parametrized by its first two edge coordinates $a=u_{01}$, $b=u_{02}$ as

$$
 (u_{01},u_{02},u_{03},u_{12},u_{13},u_{23})
 =(a,b,d_0-a-b,p-a-b,d_1-p+b,d_2-p+a).
 \tag{487.24}
$$

Consequently the exact annulus problem is obtained by imposing all six lower and upper modulus bounds on these six expressions. Equivalently, writing $\mathcal A(z;L,R)=\{w:L\le|w-z|\le R\}$, let

$$
 \begin{aligned}
 A&=\mathcal A(0;L_{01},R_{01})\cap\mathcal A(p-d_2;L_{23},R_{23}),\\
 C&=\mathcal A(d_0;L_{03},R_{03})\cap\mathcal A(p;L_{12},R_{12}),\\
 E&=\mathcal A(0;L_{02},R_{02})\cap\mathcal A(p-d_1;L_{13},R_{13}).
 \end{aligned}
 \tag{487.25}
$$

Feasibility is exactly $(A+E)\cap C\ne\varnothing$. For disks set all lower radii to zero; for single products such as same-mode nilpotency set lower and upper radii equal.

Proof. Substituting (487.24) verifies the four equations. Conversely, after choosing $u_{01},u_{02}$, the vertex equations successively determine the displayed other coordinates. Both complex kernel directions are free, so no solution is lost. Formula (487.25) just groups opposite-edge constraints on $a$, $b$, and $a+b$. With only one adjoint relation imposed, phases on different unordered edges are independent, and the two prescribed summand lengths realize every point of (487.21). Thus this is exact feasibility for that one shared adjoint edge relation, including its per-edge amplitudes. It does not establish the simultaneous equations (487.5) or physical realizability. $\square$

Here are three precise separations of the different feasibility questions.

First, take abstract scalar charges $d=(1,1,-1,-1)$ and all six outer radii equal to $1/3$. Every vertex passes its own triangle test with equality. But $y=(1,1,-1,-1)$ in (487.22) has left side $4$ and right side $4/3$, a strict gap $8/3$. Thus independent vertex allocations need not have shared endpoints.

Second, let $d=0$, with $L=R=1$ on edges $01,02,12$ and all other radii zero. The disk system accepts zero. Each nonisolated vertex can separately cancel its two unit edge values. The shared nonoriented triangle matrix, however, has determinant $-2$, so its only homogeneous solution is zero, violating the three unit inner radii. This separates shared disks from shared annuli. Both examples are abstract edge-support data; no joined Wu transition table producing them is asserted.

Third, on a single edge write

$$
 a=A^w_{ij},\quad b=A^w_{ji},\quad c=A^c_{ij},\quad d=A^c_{ji},\quad
 p_w=ab,\quad p_c=cd,\quad v=ad+bc,\quad u=a\bar c+b\bar d.
$$

Expansion gives the exact identity

$$
 |v|^2-|u|^2=(|a|^2-|b|^2)(|d|^2-|c|^2).
 \tag{487.26}
$$

The interference terms coincide. With all four magnitudes one, independent direct and adjoint annuli are both $[0,2]$, but the proposal $u=0$, $v=2$ violates (487.26). Even that identity is insufficient for joint phases. At unit magnitudes, $p_w=p_c=1$ forces $b=\bar a$, $d=\bar c$, and hence $u=v$. The proposal $u=6/5$, $v=-6/5$ passes both annuli and (487.26), but cannot have common phases. Each prescribed sign separately is realized with $a=b=1$, $c=(\pm3+4i)/5$, $d=\bar c$, which gives $u=v=\pm6/5$. The analogous values $u=1$, $v=-1$ use $c=e^{i\pi/3}$ and $c=e^{2i\pi/3}$ separately. These unit-magnitude fixtures are solely edge algebra; their total pair mass is four, already exceeding the physical shared budget one. They are not transition witnesses for $\mathcal R_{\rm join}$.

The actual lifted diagonal problem couples four shared-incidence systems:

$$
 Bp_w=-(z^w)^2,\qquad Bp_c=-(z^c)^2,\qquad
 Bv=-2z^wz^c,\qquad Bu=-2z^w\overline{z^c}.
 \tag{487.27}
$$

Products on the right are componentwise. The nilpotency edge moduli are $\sqrt{V^a_{ij}V^a_{ji}}$. Direct-CAR annuli use the two lengths $\sqrt{W_{ij}C_{ji}}$, $\sqrt{W_{ji}C_{ij}}$; adjoint-CAR annuli use (487.21). A collection of independent disk or annulus solutions of these systems cannot replace the four shared edge phases. The one-edge examples establish exactly that algebraic scope boundary, without claiming a strict nesting example inside the joined transition set.

### 487.5. A genuine complex common frame with both loop Grams of rank two

**Proposition 487.4 (an open physical part of the sector).** Sector (487.8) contains a relatively open set in the full complex unitary frame manifold with all thirty-two transition entries positive and both loop Grams of rank exactly two.

Proof. Let

$$
 R=\begin{pmatrix}4/5&-3/5\\3/5&4/5\end{pmatrix},\qquad U_0=R\otimes I.
$$

Let $H_{ij}(\omega)$ be identity off coordinates $i,j$ and have the block

$$
 \begin{pmatrix}
 99/101&-(20/101)\bar\omega\\
 (20/101)\omega&99/101
 \end{pmatrix}
 \quad\text{on }i,j.
 \tag{487.28}
$$

Right-multiply $U_0$ by $H_{01}(i)$, $H_{12}(1)$, $H_{23}(i)$ in that order, then reorder the columns as $(3,1,2,0)$. Call the result $U$. Every factor is exactly unitary, with rational Gaussian entries. Set $A^a=U^{\ast}J_aU$ and $V^a_{ij}=|A^a_{ij}|^2$. This is one actual common frame, not separately chosen transition matrices or loop phases. In particular all full CAR identities hold.

Exact rational substitution gives

$$
 \begin{aligned}
 \min_{a,i,j}V^a_{ij}&=\frac{104132014720000}{110462212541120451001}>0,\\
 \max_{a,i,j}V^a_{ij}&=\frac{5758449452848800576}{6767854410175500625}<1,\\
 9(W_{00}+W_{11})-C_{00}-C_{11}-C_{33}
 &=\frac{2681297547663585239112030192}{704265643832481075413250625}>0.
 \end{aligned}
 \tag{487.29}
$$

For each mode take $w^a=(z_0^a+z_1^a,z_0^a+z_2^a,z_0^a+z_3^a)$ and its real Gram $G^a_{rs}=\operatorname{Re}(w_r^a\overline{w_s^a})$. Both determinants vanish. For the warm Gram its principal minor on coordinates $2,3$ is positive; for the cold Gram its principal minor on coordinates $1,3$ is positive, with exact values respectively

$$
 \frac{1476306425328854777856}{1126825030131969720661201},\qquad
 \frac{45304573474043909804506742784}{117257864492369852051862561201601}.
 \tag{487.30}
$$

Here Gram coordinates are numbered $1,2,3$ in partition order $01|23,02|13,03|12$. Construction as real Grams proves PSD and rank at most two; the positive minors prove rank exactly two. Their traces, all three required offdiagonals and the inverse loop reconstruction (484.4) agree exactly. For all twelve mode/pair capacities, the replay checks the sign-safe equivalent conditions

$$
 r=1-V^{1-a}_{ij}-V^{1-a}_{ji}-(q_i^a-q_j^a)^2-|z_i^a+z_j^a|^2\ge0,
 \qquad r^2\ge4V^{1-a}_{ij}V^{1-a}_{ji}.
 \tag{487.31}
$$

This retains both directed roots.

For the full weighted family, feasible interior perspective points $X_w$ for cuts $01,02,03,12,13,23$ are, respectively,

$$
 \frac{23}{1024},\quad\frac{75}{1024},\quad\frac{367}{512},\quad
 \frac{367}{512},\quad\frac{75}{1024},\quad\frac{23}{1024}.
 \tag{487.32}
$$

All three residuals $-P_w,-P_c,-P_d$ of (485.1) are strictly positive at each proposed point; their exact fractions are retained in the replay output. This proves every nonnegative weight on each cut by Lemma 485.1, rather than a finite sample of weights. The same frame satisfies every other retained condition by physical necessity. The independent replay additionally checks all eight balances, ten budgets, twelve projection rows, twenty-eight occupation rows, individual loop bounds, all six sharp profiles, the identities giving all twenty-four signed mixed directions, all $221$ selected affine rows raw and balance-shifted, and all $96$ relabelled stability inequalities with constant $288$. Trace-zero actual loops supply all separate polygons, and (487.31) supplies the continuous spectator inequalities and all their tangent consequences.

The exact scores are

$$
 \Phi=\frac{4475912410144994345626000287529092087}{2458248312007018057405899835842560000},\qquad
 \Delta_{\rm rel}=\frac{497323601127221593958444476392121343}{2458848470286316645798821198107170000}>0.
 \tag{487.33}
$$

The replay also verifies (487.17) on this point and all four incidence equations (487.27), both cross annuli and the phase identity (487.26) from its actual amplitudes.

Strict sector slack, positive entries and a positive two-minor in each real Gram persist under small complex unitary perturbations. Physical loop Grams always have rank at most two. Thus a neighborhood of this frame has both ranks two and remains in the sector. The four distinct positive masses are unchanged throughout this variation, so all these densities are faithful. This proves the proposition. $\square$

### 487.6. Source precedence, extension significance and replay evidence

The original norm/time threshold is Wu's (3.53):

$$
 \|\Phi_t\|_{p\to r}\le1
 \quad\Longleftrightarrow\quad
 e^{-2t}\le\frac{B_p(\beta)}{B_r(\beta)},\qquad
 B_s(\beta)=\frac{\sinh(\beta/(2s'))}{\sinh(\beta/(2s))},\quad
 B_s(0)=s-1.
 \tag{487.34}
$$

Conjecture 3.14 asks this for $1<p\le r<\infty$ and bounded $A$. Wu v1 already proves the crossing range $p\le2\le r$ in Theorem 3.12 and the tracial case in Remark 3.15. The sufficient signed-spin program (3.54) quantifies over every finite signed-spin system with $1\le\mu_j^4\le e^\beta$, every commutation-sign choice, every $1<s<\infty$ and every positive invertible input. The present result concerns exponent three, one pair of actual CAR fields and the precise four-root sector above. It does not prove that signed-spin program, a new norm/time threshold, or the unrestricted conjecture.

The pinned Theory supplies the following precedence and boundaries.

| Input | Exact role and retained attribution |
| --- | --- |
| IV.255,267–268,270–277 | Original transition costs and entropy, shared budgets, sharp projection coupling, spectator-Bloch family, occupation elimination, saturation identities and stability constant $288$. |
| Reference and Control §32B, Theorem 32.4, and the prior Spin(6) reduction cited by IX.482–485 | The full weighted fixed-charge lower minimum, including its equal-weight lower profile. These lower profiles are inherited. |
| IX.482 | The sharp upper profile and mixed-direction interpretation. |
| IX.484 | Exact loop-Gram equivalence with both directed-root capacities, and the existing rational lower floor. |
| IX.485 | The equivalence of all weights to one simultaneous closed perspective intersection per cut. |
| IX.486 | The joined negative table, its exact score, and its already established nilpotency and adjoint-CAR exclusion. |
| `wu-coupled-car-diagonal-closure/coordinator-real-disk-criterion.txt` and `coordinator-annuli-reduction.txt` | Supplied structural inputs for the eleven real disk directions and the two-complex-variable annulus reduction, independently rederived in Propositions 487.2–487.3. |
| `wu-coupled-car-diagonal-closure/proof.txt` and its two replay scripts | The sector dual certificate, equality reduction, rational Gaussian physical frame and phase-coupling fixtures audited here. |

The earlier all-exponent $2+2$ closure concerns spectra with only two distinct levels. Theorem 33.1 in the rank-two and unequal-temperature volume concerns equal actual odds. Reference and Control Theorem 32.6 is local in exponent near two. None of those hypotheses establishes the present cubic claim at unequal odds $(2,16)$ with four distinct roots. The all-complex upper and lower slabs IV.(256.1), (259.1) require $c\ge3/20$ and $c\ge73/500$, respectively; here $c=1/8<73/500$. The result therefore reaches below those slabs. Existing repeated-middle results, Gibbs neighborhoods and the other physical sectors retain their exact hypotheses and attribution. No disjointness from every previously proved physical sector is asserted.

The new sign information is an exact nonnegative sector and complete equality classification for the **whole joined outer relaxation**, with a relatively open physical subset having both loop Grams of rank two. The stronger lifted relaxation (487.5) is defined and its shared-edge feasibility boundaries are analyzed, but its unrestricted sign is not decided. The old exact negative value and floor remain

$$
 -\frac1{20000000000}
 <-\frac{7359289369922495097461687}{147609972588454871040000000000000000}
 \le\inf_{\mathcal R_{\rm join}}\Delta_{\rm rel}
 \le-\frac{76931065113793}{1830480810868736000000000000}
 <-\frac1{25000000000000}<0.
 \tag{487.35}
$$

This section neither rounds that value to zero nor improves the global floor. The old negative table is outside (487.8) and outside $\mathcal R_{\rm diag}$. No physical negative table is supplied.

There are three distinct convex-duality uses: IX.485 separates the closed upward perspective epigraph for one weighted cut; (487.22) separates the compact shared-incidence disk image; (487.17) is a positive combination of inherited supporting rows plus explicit transition residuals. The disk image is a different convex set from the weighted epigraph. Neither convexification removes annular holes or supplies common phases for (487.27).

The [independent portable finite replay](../../wu-shared-car-sector-487/audit_replay.py) uses only the Python standard library. Run `python3 -B docs/develop/wu-shared-car-sector-487/audit_replay.py` from the repository root. It reads the existing SHA-pinned cut rows at `docs/develop/theory/wu-warm-coherence-evidence/sharp/bloch-cuts.json`, imports no author checker, invokes no optimizer, Git, network or compiler, writes no files, and prints a deterministic exact JSON receipt. Its assertions reconstruct the original rates, all $32$ dual coefficients, the constant identity, sector subtraction, equality slacks, all twenty graph triples, the complex incidence right inverse, the scalar and phase obstructions, the actual unitary frame and all finite checks described above. The universal claims also use the analytic arguments in this section; finite point checks alone are not asserted to prove them. Both author replays were separately executed and reproduced their entire saved JSON byte for byte.

The immutable source objects at the stated Theory pin are:

| Object | Git blob ID or source | SHA-256 of complete bytes |
| --- | --- | --- |
| Continuation IV | `5fe61ee946c2a1628130a3eebd2b157733a1aaba` | `cb3eab03dd34f149a4b4061835dd0247e8a798f3e98c49bd1f3c6e608076eb76` |
| Continuation IX | `68d14fdc17df4c4a50412431c72406a238f78d8a` | `873ab9806d807ea3766b2bf2ea871bffd402485bb5ec140783e25fc96caf1dc7` |
| `wu-warm-coherence-evidence/sharp/bloch-cuts.json` | `07f5f9f6dfc681568001e69c725e85ec1bf8168a` ($51$ rows) | `3b6eb250d8972f6434221b9c7bf94b28658d1bc52a143ef339fb583e5eaf91f6` |
| Wu v1 official HTML | Cached version-specific primary source | `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892` |

The proof under audit has SHA-256 `14ee8e501e9d6ce449ab0ff6287523cc3473bbe69b1950221088de0b33f4efaf`; its author scripts have hashes `fee90abd54513d6733747a03f6b51362c9b48a5ec683b7a9300235d5d5b617f9` and `90e0ba39b9ae45efe005544bfb5a55a1d7e944efa381a80170a44637a6272193`. These complete source objects, the sealed proof and original author scripts and outputs remain in the durable private review archive, where their hashes and both author replays were verified. The public companion verifies the existing cut-row bytes and reconstructs the arithmetic independently; literal expected values replace only comparisons with the archived author outputs. Every mathematical output field matches the approved independent audit exactly; only the input-provenance map changes. The adjacent [exact output](../../wu-shared-car-sector-487/audit-output.json) records the rational results, and [publication evidence](../../wu-shared-car-sector-487/evidence.json) records the public replay, manuscript and original review hashes without a circular self-hash.

The provenance is serial: the supplied closure packet carries the mathematical construction; a separate Codex review rederived the certificate and incidence results, read the exact pinned Theory and cached Wu v1, executed the original replays, and implemented an independent rational replay. The review used the local `theory-volume-template` for the native volume layout. No additional Pro, sshx or multi-model approval is represented. The source search covered the pinned Wu volumes and Reference and Control for the cited precedence; it was not an exhaustive external literature search. Wu's original results are `literature-attested`; this sector certificate, its equality analysis and the edge-feasibility continuation are `repo-derived`, with the supplied coordinator reductions and earlier Theory results credited above. No literature-wide priority, newer arXiv version, kernel verification or official acceptance is asserted.

The full physical Gibbs-spectrum sign outside this sector, unrestricted physical three- and four-level positivity, the arbitrary-sign finite-system inequality (3.54), and the remaining norm/time quantifiers of Conjecture 3.14 remain outstanding.

## 追加锚（本行以下为增补区）

## 488. The entire complex physical Gibbs-spectrum orbit at cubic odds (2,16)

This append uses the immutable Theory baseline `d00cec0879dbe482e6c63557eb7d136fc5bd4f9a`. It continues X.487, with the literal signed CAR jumps, ordinary trace, actual fields and original positive-generator functional of (487.1)–(487.4). The lower certificate is IX.Proposition 484.3; the comparison theorem is IV.Theorem 247.1. No previously published bytes or numbering are changed. The localization and comparison are proved together below; a separate unfinished localization assertion is not an input.

**Theorem 488.1 (fixed-spectrum full-orbit sign and Gibbs-only equality).** Let

$$
 J_w=|0\rangle\langle1|\otimes I,\qquad
 J_c=\operatorname{diag}(1,-1)\otimes|0\rangle\langle1|,
 \qquad x=(2,1,1/8,1/16),\quad m_i=x_i^3,
 \quad T=36873/4096.
$$

For every complex orthonormal frame $(\psi_0,\psi_1,\psi_2,\psi_3)$, define

$$
 A^a_{ij}=\langle\psi_i,J_a\psi_j\rangle,\quad
 V^a_{ij}=|A^a_{ij}|^2,\quad W=V^w,\quad C=V^c,\quad
 q_i^a=\sum_jV^a_{ij},\quad
 \rho=T^{-1}\sum_i m_i|\psi_i\rangle\langle\psi_i|.
$$

At exponent three, actual root odds $(t_w,t_c)=(2,16)$, actual fields $(3\log2,12\log2)$ and common cap $12\log2$, the original deficit satisfies

$$
 \Phi(\rho)=T\Delta_{\rm rel}(\rho)
 =\sum_{a,i,j}c^a_{ij}V^a_{ij}+\frac{3161745}{5963776}\ge0,
 \qquad
 c^a_{ij}=\frac9{4(1+t_a^3)}(t_ax_i-x_j)^2(t_ax_i+x_j)-f_ax_i^3,
 \quad(f_w,f_c)=(765/1456,765/364).
 \tag{488.1}
$$

Equality holds if and only if

$$
 \rho=D=\frac{\operatorname{diag}(1,8)}9\otimes
             \frac{\operatorname{diag}(1,4096)}{4097}.
 \tag{488.2}
$$

This is the full actual physical unitary orbit with this fixed spectrum. All complex amplitudes and the cold CAR sign are retained. It makes no sign assertion for arbitrary points of the outer relaxations $\mathcal R_{\rm join}$ or $\mathcal R_{\rm diag}$, or for other spectra. Under $M=D^{1/6}XD^{1/6}$ and $\rho=M^3/\operatorname{Tr}M^3$, equality within this spectral scope is exactly $X=cI$, $c>0$.

Proof. Use the ordered reference frame

$$
 (e_0,e_1,e_2,e_3)=(|11\rangle,|01\rangle,|10\rangle,|00\rangle),
 \quad H=\operatorname{span}(e_0,e_2),\quad
 L=\operatorname{span}(e_1,e_3).
$$

We prove that any frame with $\Phi\le0$ is Gibbs. Throughout the proof put

$$
 \epsilon=10^{-9},\quad B_0=\frac9{20000000000},\quad
 \bar q=\frac1{14000},\quad \bar p=\frac{705}{10^8},\quad
 \bar\kappa=\frac1{365}.
$$

### 488.1. Exact localization from the published dual, keeping its slacks

Here are the precise finite-certificate data used in the proof. They also specify a direct independent reproduction of the localization arithmetic. Let

$$
 v=(W\text{ row-major},C\text{ row-major},d^w_1,d^w_2,d^w_3,d^c_1,d^c_2,d^c_3).
$$

For each mode set $\ell_i=V^a_{ii}$ and

$$
 G^a=\begin{pmatrix}
 d^a_1&(\ell_0-\ell_1-\ell_2+\ell_3)/2&(\ell_0-\ell_1+\ell_2-\ell_3)/2\\
 (\ell_0-\ell_1-\ell_2+\ell_3)/2&d^a_2&(\ell_0+\ell_1-\ell_2-\ell_3)/2\\
 (\ell_0-\ell_1+\ell_2-\ell_3)/2&(\ell_0+\ell_1-\ell_2-\ell_3)/2&d^a_3
 \end{pmatrix}.
$$

A physical frame supplies $d^a_p=|A^a_{00}+A^a_{jj}|^2$, $j=1,2,3$, respectively. Trace zero makes $G^a$ the real Gram of these three complex loop sums. In particular it is PSD, and its diagonal trace is $\sum_i\ell_i$. Let $Ev=b$ be the eight balances $\sum_j(V^a_{ij}+V^a_{ji})=1$ followed by these two trace identities, so $b=(1,1,1,1,1,1,1,1,0,0)$. Define

$$
 \begin{aligned}
 P_{ij}&=W_{ij}+W_{ji}+C_{ij}+C_{ji}\le1,\\
 Q_{b;ij}(t)&=d^b_{p(ij)}+V^a_{ij}+V^a_{ji}+2t(q_i^b-q_j^b)\le1+t^2\quad(a\ne b),\\
 L(s)&=C_{00}+(2s-1)q_0^c\le s^2,\qquad
 H_a(u)=-u^TG^au\le0.
 \end{aligned}
$$

Here $p(ij)$ is the partition $01|23,02|13,03|12$ containing $ij$. These are precisely the valid rows of IX.(484.9), including the loop bound $C_{00}\le q_0^c(1-q_0^c)$. Put

$$
 \begin{gathered}
 s_0=37/1048576,\quad u_w=(0,-475187/524288,-1),\\
 u_1=(1,-4865/1048576,-11325/1048576),\quad
 u_2=(1,-1309/262144,1629/1048576),\quad
 u_3=(1,-229/65536,113015/524288).
 \end{gathered}
$$

Let $B_jv\le b'_j$ be, in order,

$$
 (P_{01},P_{23},Q_{w;12}(1),H_w(u_w),L(s_0),
 Q_{c;01}(1/1048576),H_c(u_1),H_c(u_2),H_c(u_3)).
$$

Their right sides are $(1,1,2,0,s_0^2,1+1048576^{-2},0,0,0)$. Write $a_j=Z_j/10^{18}>0$, where

$$
 Z=(159523539505484480,32444341862046,653056896321955,
 3657872660622309,360199773539445212,364582434613959505,
 32813012946265437,226519634988985558,42627812522671),
$$

and write $y=Y/10^{18}$ with

$$
 Y=(0,0,-278489186849631,182659093186266,-3455428172957467,
 -1154824291036293,-649353763855720,641726548934644,
 -3004815764300355,-6354995546807).
$$

Extend the costs (488.1) by six zero coordinates, and set $s=c-E^Ty+\sum_j a_jB_j^T$. Direct rational arithmetic gives

$$
 \eta=\max(0,-\min_ns_n)=\frac{5570488584079}{39093744435200000000000000000},\qquad
 \beta=\frac{3161745}{5963776}+b\cdot y-\sum_j a_jb'_j
 =-\frac{1796260114171642670007}{4002222325104640000000000000000}.
$$

The physical shared loop bounds $W_{ii}+C_{ii}\le1/4$ and the balances give $\sum_nv_n\le5$. The exact dual identity therefore implies, if $\Phi\le0$,

$$
 \sum_n(s_n+\eta)v_n+\sum_j a_j(b'_j-B_jv)
 =\Phi-\beta+\eta\sum_nv_n\le5\eta-\beta<B_0.
 \tag{488.3}
$$

Every term on the left is nonnegative. Computing the indicated coordinate residuals yields the strict comparisons

$$
 \begin{gathered}
 s_n+\eta>17/10\quad\text{at }W_{00},W_{01},W_{02},W_{03},W_{20},W_{30},\\
 s_{W_{23}}+\eta>1/1900,\qquad a_2>1/31000,\qquad a_5>9/25.
 \end{gathered}
 \tag{488.4}
$$

The warm zero balance reads $1-W_{10}=2W_{00}+W_{01}+W_{02}+W_{03}+W_{20}+W_{30}$. Consequently

$$
 1-W_{10}<\frac{2B_0}{17/10}<\epsilon,\qquad q_0^w<\epsilon.
 \tag{488.5}
$$

The $L(s_0)$ slack is at least $(q_0^c-s_0)^2$. Since $s_0<\bar q$ and $(9/25)(\bar q-s_0)^2>B_0$, (488.3) also gives

$$
 q_0^c<\bar q.
 \tag{488.6}
$$

All comparisons (488.3)–(488.6) use the exact repaired residuals, not rounded zero residuals or an optimization tolerance.

### 488.2. A reducing warm plane and a two-step swap estimate

Choose the relative phase of $\psi_1$ so that $\langle\psi_1,J_w\psi_0\rangle$ is nonnegative real. Then

$$
 \|\psi_1-J_w\psi_0\|^2\le2(1-\sqrt{W_{10}})<2\epsilon.
 \tag{488.7}
$$

Write $\psi_0=|1\rangle\otimes b+|0\rangle\otimes a$, and put $\varphi=b/\|b\|$. Let $P=I_w\otimes|\varphi\rangle\langle\varphi|$. Both $J_w$ and $J_w^*$ leave $P$ and $P^\perp$ invariant. Since $J_w\psi_0$ belongs to $P$,

$$
 \|(I-P)\psi_0\|^2+\|(I-P)\psi_1\|^2<3\epsilon.
$$

Completeness gives $\|P\psi_2\|^2+\|P\psi_3\|^2<3\epsilon$. Regard $Q=((I-P)\psi_2,(I-P)\psi_3)$ as a map $\mathbb C^2\to P^\perp$ and let $(\chi_2,\chi_3)=Q(Q^*Q)^{-1/2}$. Its columns are an orthonormal basis of $P^\perp$, and

$$
 \|Q-(\chi_2,\chi_3)\|\le1-\sqrt{1-3\epsilon}<2\epsilon.
 \tag{488.8}
$$

In the basis $(|1\rangle\varphi_\perp,|0\rangle\varphi_\perp)$ write $\chi_2=(\alpha,\gamma)$ and $p=|\gamma|^2$. An arbitrary phase on $\chi_3$ does not affect the following probabilities. The ideal warm probabilities are

$$
 |\langle\chi_2,J_w\chi_3\rangle|^2=p^2,\qquad
 |\langle\chi_3,J_w\chi_2\rangle|^2=(1-p)^2.
$$

Because $P$ reduces $J_w$, the error of either warm amplitude is bounded by the $P$-component product plus the polar errors, hence by $3\epsilon/2+4\epsilon<7\epsilon$. Both amplitudes have modulus at most one. Thus

$$
 |W_{23}-p^2|<14\epsilon,\qquad
 |W_{32}-(1-p)^2|<14\epsilon.
 \tag{488.9}
$$

The $W_{23}$ residual in (488.4) first gives $p^2<1900B_0+14\epsilon<10^{-6}$, so $p<1/1000$.

On $P^\perp$, the compression of the signed cold jump is $\lambda Z_w$, with $Z_w=\operatorname{diag}(-1,1)$ in the ordered basis (warm full, warm empty) and $\lambda=\langle\varphi_\perp,|0\rangle\langle1|\varphi_\perp\rangle$. The normalized warm-full component obeys

$$
 |\lambda|^2\le|\langle0,\varphi\rangle|^2
 \le\frac{q_0^c}{1-q_0^w}<\frac{\bar q}{1-\epsilon}<\frac1{118^2}.
$$

Moreover $\|\psi_i-\chi_i\|<\sqrt{3\epsilon}+2\epsilon$ for $i=2,3$. Therefore the error of either cold amplitude is less than $2(\sqrt{3\epsilon}+2\epsilon)<1/9000$. The two ideal cold amplitudes have equal squared modulus $4|\lambda|^2p(1-p)$. Applying $(a+b)^2\le2a^2+2b^2$ separately gives

$$
 C_{23}+C_{32}<\frac{16p(1-p)}{118^2}+\frac4{9000^2}.
 \tag{488.10}
$$

The $P_{23}$ slack, priced by $a_2>1/31000$, is less than $31000B_0$. Equations (488.9)–(488.10) imply

$$
 (2-16/118^2)p(1-p)<31000B_0+28\epsilon+4/9000^2,
$$

and, using $1-p>999/1000$,

$$
 p<\frac{31000B_0+28\epsilon+4/9000^2}
              {(2-16/118^2)(999/1000)}<\bar p.
 \tag{488.11}
$$

Let $U$ be the frame matrix in the ordered reference basis, and let $B=U_{LH}$ be one warm offdiagonal block. Its two columns are the warm-empty components of $\psi_0,\psi_2$. Orthogonality of the cold directions $\varphi,\varphi_\perp$, rather than a triangle bound between them, gives

$$
 \|B\|^2\le\|B\|_{\rm HS}^2
 <\epsilon+3\epsilon+(\sqrt p+2\epsilon)^2<p+5\epsilon
 <\bar p+5\epsilon.
 \tag{488.12}
$$

Indeed $4\epsilon\sqrt p+4\epsilon^2<\epsilon$ already follows from $p<1/1000$. The other offdiagonal block has the same singular values by unitarity. Since

$$
 \bar p+5\epsilon<(\bar\kappa-\bar\kappa^3/6)^2
 \le\sin^2\bar\kappa,
$$

we have $\kappa:=\arcsin\|B\|<\bar\kappa$.

### 488.3. Exact normal coordinates and the correlated complex cold blocks

There is an exact factorization

$$
 U=V\exp K,\qquad V=V_H\oplus V_L,\qquad
 K^*=-K,\quad K_{HH}=K_{LL}=0,\quad \|K\|=\kappa.
 \tag{488.13}
$$

For clarity, take the right polar decompositions of the invertible diagonal blocks $U_{HH}=V_H A$, $U_{LL}=V_L D$ with $A,D$ positive. Put $N=V^*U=\begin{pmatrix}A&F\\G&D\end{pmatrix}$. Comparing row and column unitarity gives $FF^*=G^*G=I-A^2$ and $F^*F=GG^*=I-D^2$, hence $AF=FD$ and $GA=DG$ by positive square roots. The offdiagonal unitarity equation is $AG^*+FD=0$, so $G^*=-F$. If $F=R\Sigma S^*$ is an SVD, then $A=R\sqrt{I-\Sigma^2}R^*$ and $D=S\sqrt{I-\Sigma^2}S^*$. Taking the offblock of $K$ to be $R(\arcsin\Sigma)S^*$ proves (488.13), including zero singular values. It also proves

$$
 \|P_H\psi_0-V_He_0\|,\quad
 \|P_L\psi_1-V_Le_1\|\le1-\cos\kappa.
$$

Identify $H$ and $L$ with the same cold coordinate order (cold full, cold empty), using the isometry $J_w:H\to L$. Equations (488.7) and (488.13) show that the first columns of $V_H,V_L$, before their independent phase normalization, have distance less than

$$
 \delta:=\sqrt{2\epsilon}+2(1-\cos\kappa)
 <\frac1{22360}+\frac1{365^2}<\frac1{18000}.
 \tag{488.14}
$$

Their second-coordinate moduli are at most $\sqrt{\bar q}+\kappa^2/2$ and $\sqrt{\bar q}+\kappa^2/2+\delta$, respectively. These are less than $1/118+1/(2\cdot365^2)+1/22360+1/365^2<1/116$.

Independently multiply the first column of each block by the phase making its leading coordinate positive, and multiply the second column by the phase giving determinant one. Right diagonal phases do not change the density or $\Phi$; (488.13) persists after conjugating $K$ by that same diagonal. Thus we may write

$$
 V_i=\begin{pmatrix}c_i&-\overline{t_i}\\t_i&c_i\end{pmatrix},
 \qquad c_i=\sqrt{1-|t_i|^2}>9999/10000,\qquad |t_i|<1/116
 \quad(i=H,L).
$$

For complex nonzero $a,b$, $|a/|a|-b/|b||\le2|a-b|/\min(|a|,|b|)$. Applied only to the leading-entry phases, its contribution to the second coordinate is multiplied by $|t_i|$. Consequently

$$
 \begin{aligned}
 |t_H-t_L|&<\delta\left(1+\frac{2/116}{9999/10000}\right)<1/14000,\\
 |c_H-c_L|&=\frac{\big||t_H|^2-|t_L|^2\big|}{c_H+c_L}
 <\frac{2/(116\cdot14000)}{2\cdot9999/10000}<10^{-6}.
 \end{aligned}
 \tag{488.15}
$$

In particular $0\le d_i:=1-c_i=|t_i|^2/(1+c_i)<1/116^2$.

### 488.4. Exact complex Hessian bounds, and a uniform fourth-order remainder

Write the four independent complex entries of $K_{HL}$, in the order $01,03,21,23$, as $z=(z_0,z_1,z_2,z_3)$. Put $J_a'=V^*J_aV$ and

$$
 Q_V(K)=\sum_{a,i,j}c^a_{ij}
 \left(|[J_a',K]_{ij}|^2+
 \operatorname{Re}\big(\overline{J'_{a,ij}}[[J_a',K],K]_{ij}\big)\right).
 \tag{488.16}
$$

This is the coefficient of $s^2$ in $\Phi(Ve^{sK})$. Conjugation by $e^{i\theta}I_H\oplus I_L$ multiplies $K_{HL}$ by a common phase, multiplies the warm jump by a phase, and fixes the cold jump. It leaves the transition probabilities unchanged. Thus the real quadratic form (488.16) is invariant under $z\mapsto e^{i\theta}z$ and has a Hermitian matrix $M$, with $Q_V(K)=z^*Mz$. This retains imaginary directions and their mixed terms.

The exact cost matrices used in this computation are

$$
 c^w=\begin{pmatrix}
 327/182&2565/364&2102523/186368&17209755/1490944\\
 -765/1456&327/1456&250155/186368&2102523/1490944\\
 1283427/745472&130275/745472&327/745472&2565/1490944\\
 11137635/5963776&1283427/5963776&-765/5963776&327/5963776
 \end{pmatrix},
$$

$$
 c^c=\begin{pmatrix}
 -180/21931&899307/1491308&49938435/44914688&7007575347/6108397568\\
 -244773/1491308&-45/43862&99332019/763549696&49938435/359317504\\
 -765/186368&-1876221/763549696&-45/22457344&899307/6108397568\\
 6929667/6108397568&-765/1490944&-244773/6108397568&-45/179658752
 \end{pmatrix}.
$$

Here are rational coefficient bounds valid on the whole neighborhood (488.15):

| Entry | Strict bound |
| --- | ---: |
| $M_{00}$ | $>3$ |
| $M_{11}$ | $>13$ |
| $M_{22}$ | $>2$ |
| $M_{33}$ | $>1/250$ |
| $|M_{01}|$ | $<23/1000$ |
| $|M_{02}|$ | $<3/500$ |
| $|M_{03}|$ | $<17/5000$ |
| $|M_{12}|$ | $<1/4000$ |
| $|M_{13}|$ | $<3/10000$ |
| $|M_{23}|$ | $<13/50000$ |

To specify the exact finite arithmetic behind the table, set $t_i=x_i+iy_i$ temporarily, using these $x_i$ only for block coordinates. Substitute $c_i=1-d_i$ into (488.16). Evaluate $Q$ at the four real coordinate unit vectors to obtain the diagonal polynomials. For a pair $i<j$, evaluate at $e_i+e_j$ and $e_i+ie_j$, subtract the two diagonal polynomials and divide by two. These give the real and signed imaginary coefficient polynomials. Each polynomial has rational coefficients in $(x_H,y_H,x_L,y_L,d_H,d_L)$. Replace

$$
 x_L=x_H+\xi,\quad y_L=y_H+\upsilon,\quad d_L=d_H+\omega.
$$

For $P=\sum_\alpha p_\alpha X^\alpha$ in $X=(x_H,y_H,d_H,\xi,\upsilon,\omega)$, bound it by $\sum_\alpha|p_\alpha|r^\alpha$, with

$$
 r=(1/116,1/116,1/116^2,1/14000,1/14000,1/10^6).
 \tag{488.17}
$$

For a diagonal, apply this bound after subtracting its constant term. The four constant terms are, in order,

$$
 2620791/852176,\quad11778543/851968,\quad
 245241/106496,\quad14119551/3490512896.
$$

For an offdiagonal, add the bounds on its real and imaginary parts. Exact rational comparisons give the displayed table. This is a coefficient enclosure over a full six-dimensional box containing the physical parameters, not a sample of frames. The companion `replay/wu-orbit-488-489/fixed-orbit/check_exact.py` reconstructs these polynomials from the signed jumps and (488.1), verifies all eight real directions and all their mixed coefficients, and prints the unreduced rational enclosures.

With weights $w=(1/10,1/10,1/10,1)$, every diagonal lower bound minus $\sum_{j\ne i}|M_{ij}|w_j/w_i$ exceeds $3/1000$. The smallest of the four table-based margins is $901/250000>3/1000$. The elementary weighted inequality $2|z_i||z_j|\le(w_j/w_i)|z_i|^2+(w_i/w_j)|z_j|^2$ therefore gives

$$
 Q_V(K)>\frac3{1000}\sum_{j=0}^3|z_j|^2
 \ge\frac3{1000}\kappa^2\quad(K\ne0).
 \tag{488.18}
$$

Let $f(s)=\Phi(Ve^{sK})$. Warm parity $S=I_H\oplus(-I_L)$ commutes with $V$, anticommutes with $K$, sends $J_w$ to $-J_w$ and fixes $J_c$. Thus $f(s)=f(-s)$, including the entropy/occupation contribution already in the costs. In particular $f'(0)=f'''(0)=0$.

For $A_a(s)=e^{-sK}J_a'e^{sK}$ one has $\|A_a^{(n)}(s)\|_{\rm HS}\le(2\kappa)^n\sqrt2$ for real $s$. The binomial formula for the fourth derivative of $|A_{a,ij}|^2$ and Cauchy–Schwarz over $i,j$ imply

$$
 |f^{(4)}(s)|\le2\left(\max_{ij}|c^w_{ij}|+\max_{ij}|c^c_{ij}|\right)(4\kappa)^4.
$$

The two maxima are exactly $17209755/1490944$ and $7007575347/6108397568$; their sum is less than $13$. Taylor's theorem on $[0,1]$ now gives

$$
 |f(1)-f(0)-Q_V(K)|
 <\frac{26(4\kappa)^4}{24}
 <\frac{832}{3\cdot365^2}\kappa^2
 <\frac3{1000}\kappa^2\quad(K\ne0).
 \tag{488.19}
$$

The density associated with $V$ is block diagonal in the actual warm occupation basis, with arbitrary independent complex cold conditionals. IV.Theorem 247.1 applies to exactly this family and the same original functional: $f(0)\ge0$, with equality exactly at $D$. If $K\ne0$, (488.18)–(488.19) give $f(1)>f(0)\ge0$, contradicting the assumed $\Phi\le0$. If $K=0$, that same warm-classical theorem gives $\Phi\ge0$, and zero requires $\rho=D$. Conversely $D$ has $W_{10}=W_{32}=C_{20}=C_{31}=1$, every other transition zero, and (488.1) gives zero. This proves the theorem. $\square$

### 488.5. Scope, source precedence, and reproducibility

Jinsong Wu's *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1, supplies the model, coefficient, Conjecture 3.14 and the sufficient signed-spin program in Remark 3.15, (3.54)–(3.55). The pinned repository's cached version-specific official HTML is `docs/develop/wu-phase-complete-orbit-20261205/occupation-parity/wu-v1.html`; its title element has this title. Wu's Theorem 3.12 already proves the crossing range $p\le2\le r$, and Remark 3.15 includes the tracial case. Neither statement is claimed here as new.

The exact original functional is inherited from IV.255 and IX.483–484, as restated by X.487. IX.Proposition 484.3 has precedence for every dual row, multiplier, residual repair and the near-zero floor used here. IV.Theorem 247.1 has precedence for the full complex warm-classical comparison and its equality classification. X.Theorem 487.1 already proves the explicit loop sector, with equality; the present proof closes the physical complement by using a common unitary frame and reducing-plane geometry, rather than asserting positivity of its outer relaxation. The supplied localization draft provided the initial dual-slack localization idea, and `wu-localization/hessian-close.py` provided the Hessian coefficient construction; both are incorporated and completed here in a single argument.

Known comparisons have different exact hypotheses: Reference and Control §32B's all-exponent two-level result has only two spectral levels; its §32C comparison is local in exponent near two; the rank-two and unequal-temperature volume's Theorem 33.1 assumes equal actual odds. IV.256/259's cited all-complex slabs require $c\ge3/20$ and $c\ge73/500$, respectively, whereas the present $c$ is $1/8$. IV.285–288 prove the saturated warm sector and a neighborhood. The four roots here are distinct and the actual odds unequal. The terminal statement of X.487 at the specified pin explicitly leaves the full physical fixed Gibbs-spectrum sign outside its sector outstanding. The pinned source search did not find an already published identical closure. This is a pin-scoped precedence check, not an exhaustive external priority search or a check of newer arXiv versions; the result is repo-derived.

Run `python3 -B replay/wu-orbit-488-489/fixed-orbit/check_exact.py` from the repository root with Python 3 and SymPy (tested version recorded in its JSON output). It uses exact `Fraction` and rational polynomial arithmetic throughout, reconstructs all 38 dual residuals, checks the localization and normal-coordinate radii, checks the complex Hessian coefficient bounds and weighted dominance, and checks the Taylor constants. It imports no prior author replay, reads no input files, writes no files, and calls no optimizer, network, Git or compiler. The companion `exact-output.json` is the saved output of that actual run. The analytic reducing-plane, normal-coordinate, parity and derivative arguments above are essential to the theorem; finite arithmetic alone is not represented as a proof of the universal claim.

The fixed-orbit implementation used the pinned Theory, the two supplied drafts, and a local Codex mathematical reconstruction and exact replay. Subsequent independent and Pro reviews are attributed in §489 below. Other spectra are addressed only in the explicit slab of Corollary 489.1. Arbitrary spectra, arbitrary temperatures or exponents, the general finite signed-spin inequality (3.54), and the unrestricted norm/time quantifiers of Conjecture 3.14 remain outside this theorem.

## 追加锚（本行以下为增补区）

## 489. An explicit all-frame spectral thickening at the original unequal odds

Use the original ordinary-trace cubic deficit of IV.(246.1), with natural logarithms,

$$
J_w=e\otimes I,\qquad J_c=Z\otimes e,\qquad
D=\frac{\operatorname{diag}(1,8)}9\otimes
  \frac{\operatorname{diag}(1,4096)}{4097},\qquad
\alpha=\frac{255}{1456\log2}.
$$

The actual root odds remain $(2,16)$, the actual fields are $(3\log2,12\log2)$, and the common cap is $12\log2$. Write

$$
\rho_x(U)=\frac{U\operatorname{diag}(x_i^3)U^*}{T_x},\qquad
T_x=\sum_i x_i^3,\qquad
\Phi_x(U)=T_x\Delta_{16}(\rho_x(U)),\qquad
x^0=(2,1,1/8,1/16).
$$

The following corollary transfers the localization argument and transverse estimate proved in §488. The budget transfer is shown below on the entire dual-budget sublevel $\mathcal B(U)\le B_*=23/(50\cdot10^9)$, rather than only on $\Phi_{x^0}\le0$. Its geometric conclusions are those obtained from $1-W_{10}<\epsilon=10^{-9}$, $q_0^c<1/14000$, and the warm swap bound below: after harmless column phases,

$$
U=V e^K,\quad K^*=-K,\quad K\text{ is off-block for }H=(0,2),\ L=(1,3),
\quad \kappa=\|K\|_{\rm op}<1/365.
$$

Here $V$ maps $H,L$ into the two physical warm occupation planes. In the corresponding cold coordinates its normalized block parameters obey

$$
|t_H|,|t_L|<1/116,\qquad
|t_H-t_L|<1/14000,\qquad |c_H-c_L|<10^{-6}.
$$

The transverse estimate (488.18) is uniform on this whole parameter domain:

$$
Q_0(V,K):=\frac12\left.\frac{d^2}{ds^2}
\Phi_{x^0}(Ve^{sK})\right|_{s=0}\ge\frac3{1000}\kappa^2.
\tag{489.1}
$$

Section 488 proves this coefficient bound and the geometric implications from the warm and cold localization estimates. The larger budget needed here retains those same estimates, as verified below; no unproved localization or Hessian assumption remains.

**Corollary 489.1 (explicit all-eigenframe spectral slab and sharp coefficient).** If $x$ is positive and sorted with

$$
\|x-x^0\|_\infty\le10^{-15},
$$

then for every complex $U\in U(4)$ the original deficit satisfies $\Delta_{16}(\rho_x(U))\ge0$, with equality exactly when $\rho_x(U)=D$. The largest coefficient $a$ for which $E_2+E_{16}\ge aD_{\rm rel}(\rho\Vert D)$ throughout this family is exactly $\alpha$. The strict spectral box contains a full open neighborhood of the entire unitary orbit of $D$ in the trace-one positive cone. Under the original density-to-observable transformation, equality is precisely the positive scalar ray.

Proof. Throughout the straight root segment from $x^0$ to $x$, one has $1/32\le x_i\le3$. A cubic monomial in these coordinates has $\ell^1$ gradient at most $27$. The sum of the absolute coefficients of

$$
g_t(r,s)=\frac9{4(1+t^3)}
  (t^3r^3+s^3-t^2r^2s-trs^2)
$$

is less than $9/2$ for each $t=2,16$. Each transition matrix $V^a_{ij}=|(U^*J_aU)_{ij}|^2$ has total mass two. Thus the change of the unnormalized energy is less than $486\delta$, where $\delta=10^{-15}$.

Crucially, the entropy includes its changing mass:

$$
H_x=T_xD_{\rm rel}(\rho_x(U)\Vert D)
=\sum_i x_i^3\log(x_i^3/T_x)
-\sum_i x_i^3(U^*\log D\,U)_{ii},
$$

$$
\partial_{x_i}H_x
=3x_i^2\{\log(x_i^3/T_x)-(U^*\log D\,U)_{ii}\}.
$$

Indeed $x_i^3/T_x\ge(1/32)^3/108>2^{-22}$ and $\lambda_{\min}(D)=1/36873>2^{-16}$. Since $1/2<\log2<1$ and $\alpha<1$, the entropy contribution changes by at most $4\cdot27\cdot38\delta=4104\delta$. Consequently

$$
|\Phi_x(U)-\Phi_{x^0}(U)|<4590\delta<4600\delta.
\tag{489.2}
$$

Use the original certificate of IX.484.3. If $v$ is its 38-component physical lift, $s$ its residual vector, and $z_j\le0$ its upper-row multipliers, its nonnegative budget is

$$
\mathcal B(U)=\sum_n(s_n+\eta)v_n
 +\sum_j(-z_j)(b'_j-B_jv)
=\Phi_{x^0}(U)-\beta+\eta\sum_n v_n.
$$

Here $\sum_n v_n\le5$ and the exact $\eta,\beta$ are IX.(484.10). If $\Phi_x(U)\le0$, (489.2) gives

$$
\mathcal B(U)\le5\eta-\beta+4600\delta
=\frac{7434716052305882163829687}
 {16397104865953710080000000000000000}
<B_*.
\tag{489.3}
$$

All quantities in (489.3) are in $\Phi$, not in the normalized deficit; $T_{x^0}=36873/4096$ has not been dropped.

Here is the numerical transfer needed by the inherited localization. Its warm estimate remains $2B_* /(17/10)<\epsilon$. The cold tangent price exceeds $9/25$, and

$$
\frac9{25}\left(\frac1{14000}-\frac{37}{2^{20}}\right)^2>B_*,
$$

so $q_0^c<1/14000$ remains valid. The inherited $W_{23}$ residual exceeds $1/1900$; the polar warm pair has $W_{23}=p^2$ with error at most $14\epsilon$. Hence $p^2<1900B_*+14\epsilon<10^{-6}$.

For the same polar pair the two warm probabilities sum to $1-2p(1-p)$, with total error at most $28\epsilon$. The inherited cold estimate is

$$
C_{23}+C_{32}\le\frac{16p(1-p)}{118^2}+\frac4{9000^2}.
$$

Since the exact $P_{23}$ slack price $32444341862046/10^{18}$ exceeds $1/31000$, it follows that

$$
p<\frac{31000B_*+28\epsilon+4/9000^2}
 {(2-16/118^2)(999/1000)}
=\frac{36094489}{5027092875000}
<7.2\cdot10^{-6}.
\tag{489.4}
$$

The inherited off-block estimate is $\sin^2\kappa\le\epsilon+3\epsilon+(\sqrt p+2\epsilon)^2<p+5\epsilon$. Exact arithmetic gives

$$
p+5\epsilon<\left(\frac1{365}-\frac1{6\cdot365^3}\right)^2
\le\sin^2(1/365).
$$

Also $\sqrt{2\epsilon}+1/365^2<1/18000$, so the block-column comparison retains its original radius. Thus the reducing-plane and block-polar arguments of §488.2–488.3 give the same block parameter bounds, and (488.18) gives (489.1). This step uses those proved geometric implications, without requiring a global Hilbert--Schmidt closeness or a cold $C_{20}$ bound.

For every spectrum, the part of $\Phi_x$ depending on $U$ is

$$
\sum_{a,i,j}c^a_{x,ij}V^a_{ij},\qquad
c^a_{x,ij}=g_{t_a}(x_i,x_j)-f_ax_i^3,\qquad
(f_w,f_c)=(765/1456,765/364),
\tag{489.5}
$$

up to a constant depending only on $x$. In particular no fixed-spectrum entropy formula is being used for the varying spectral constant. The previous monomial bound and $f_a<3$ give $\|c_x^a-c_0^a\|_\infty<203\delta$. Since $\|V^*J_aV\|_{\rm HS}=\sqrt2$, the elementary commutator bounds give

$$
|Q_x(V,K)-Q_0(V,K)|
\le\sum_a\|c_x^a-c_0^a\|_\infty
 \bigl(\|[V^*J_aV,K]\|_{\rm HS}^2
 +\|V^*J_aV\|_{\rm HS}\|[[V^*J_aV,K],K]\|_{\rm HS}\bigr)
<6500\delta\kappa^2.
\tag{489.6}
$$

The two bracketed terms are bounded by $8\kappa^2$ each. Direct evaluation of the sixteen costs per mode at $x^0$ gives maxima $17209755/1490944$ and $7007575347/6108397568$, whose sum is $38757970791/3054198784$. Adding $406\delta$ still leaves the sum below $13$.

The function $s\mapsto\Phi_x(Ve^{sK})$ is even: physical warm parity fixes $D$, preserves the cold jump and changes only the warm jump's sign. In the block frame it changes $K$ to $-K$. Repeated commutators and Cauchy--Schwarz bound its fourth derivative by $2\cdot13(4\kappa)^4$. Taylor's theorem, (489.1), and (489.6) therefore give

$$
\Phi_x(U)\ge\Phi_x(V)+
\left(\frac3{1000}-6500\delta-\frac{832}{399675}\right)\kappa^2,
\qquad
\frac3{1000}-6500\delta-\frac{832}{399675}
=\frac{29361999792169}{31974000000000000}>0.
\tag{489.7}
$$

The state $\rho_x(V)$ is classical in the physical warm occupation basis at every positive spectrum. IV.Theorem 247.1 gives $\Phi_x(V)\ge0$, with equality exactly at $D$. Thus the initially nonpositive frame must have $K=0$ and $\rho_x(U)=D$. This proves sign and equality for every frame. For the neighborhood assertion choose the canonical roots $x_i=T_{x^0}^{1/3}\lambda_i(\rho)^{1/3}$: they vary continuously and equal $x_i^0$ on the entire Gibbs orbit. Their strict root box is a full open neighborhood of that orbit contained in the asserted family.

For sharpness take $\rho_\theta=d_w\otimes V_\theta d_RV_\theta^*$ with a real cold rotation, $R=16$, and $p=\sin^2\theta$. This retains exactly the Gibbs spectrum. The warm energy is zero, including the literal parity in the cold jump. With $h=(1+R^3)^{-1}$ and $\gamma_R=9/[4(1+R^3)]$, direct use of the two original mixed traces gives

$$
E_R=h\gamma_R\{(R-1)^2(R+1)(1+R^3)p(1-p)
 +(R^2-1)^2(R^2+1)p^2\},
$$

$$
D_{\rm rel}(\rho_\theta\Vert D)
=\frac{3\log R\,(R^3-1)}{1+R^3}p,\qquad
\Delta_R(\rho_\theta)
=\frac{9R(R^2-1)^2}{4(1+R^3)^2}p^2.
$$

At $R=16$ the last coefficient is $8100/58081$. Hence $(E_2+E_{16})/D_{\rm rel}\to\alpha$ as $\theta\to0$, while $\Delta_{16}\sim(8100/58081)\theta^4$. The corollary gives sufficiency and these physical rotations preclude every larger coefficient. This recovers, rather than originates, the cold-orbit law of VI.Proposition 404.1 and Theorem 408.1 and the one-qubit sharpness inherited from Wu v1 Theorem 3.1. $\square$

The new scope is the explicit all-eigenframe spectral box, using the fixed-orbit estimates proved in §488 and their budget transfer above. It is not the first full complex Gibbs neighborhood: VI.Theorem 403.1 already gives one at these same odds, VI.Theorem 406.1 supplies a tube along all cold rotations, the all-real volume's Theorem 15.1 supplies local neighborhoods at every finite fixed dimension and bounded parameter range, and VII.Corollary 454.2 explicitly applies that theorem to two modes. None of these statements quantifies over every complex frame throughout the present spectral box. X.Theorem 487.1 supplies a sector at the exact Gibbs spectrum, not all frames in this box. No identical all-frame near-Gibbs spectral-box theorem was found in the targeted current Wu manuscripts. Moreover, once a full fixed-orbit sign and Gibbs-only equality theorem is established, qualitative spectral thickening already follows from compactness together with the published local Gibbs neighborhood. The additional quantitative content here is the certified radius $10^{-15}$; the local sharp coefficient and the cold quartic law retain their earlier attribution. No conclusion outside this spectral neighborhood, at different actual odds, or for Wu's unrestricted signed-spin conjecture is asserted.

### 489.1. Exact replay, independent review and source attributions

The companion `replay/wu-orbit-488-489/spectral-slab/check_exact.py` uses only exact fractions and elementary polynomial identities. Its 36 checks verify the extension's constants and the original signed cold-rotation energy, including an independent four-by-four physical substitution. The fixed-orbit checker separately reconstructs the dual residuals and complex Hessian used in §488. Run both from the repository root with assertions enabled:

```sh
python3 -B replay/wu-orbit-488-489/fixed-orbit/check_exact.py
python3 -B replay/wu-orbit-488-489/spectral-slab/check_exact.py
```

The first requires SymPy; the second needs only Python's standard library. The original analytic append units and original checker bytes are archived in the same bundle. The portable spectral checker changes only the historical local-path provenance footer: all 36 arithmetic checks are byte-identical to its archived original. `provenance.json` records the input SHA-256 values, source pin, artifact roles and editorial integration. Saved exact outputs support replay; they do not replace the analytic arguments.

The §488 reconstruction and exact checker are due to the local Codex implementation worker, incorporating the earlier localization draft and Hessian construction credited in §488.5. A separate sshx adversarial audit, preserved as `audit/independent-audit.txt`, independently reconstructed the 38 residuals and the full eight-real-direction Hessian, verified the signed complex block geometry, parity and fourth-order bound, and found no error. Its independently written `audit/independent_replay.py` and `audit/independent-exact.json` also certify an exact nonnegative block-base factorization. Its numerical stress tests were exploratory and are not used as proof.

The later GPT Pro review returned PASS for the fixed-spectrum analytic route. Its preserved `audit/oracle-task.json` records model `chatgpt-6-pro`, observed switcher `gpt_6_pro`, Pro effort, required model match, completed task `afb063e3-0050-4edf-acf2-236ab0dc4486`, and the original response; `audit/oracle-answer.txt` preserves the answer. That reviewer treated the omitted IX.484.3 multiplier table as a premise; the published exact replay reconstructs that table's residuals directly. The review additionally proposed a shorter global certificate. That separate certificate is a companion follow-up and is not an input to either proof here.

The §489 continuation worker supplied the spectral-slab proof and its exact 36-check audit, conditional at drafting time on the §488 localization and transverse estimates. Those estimates are proved in the present delivery, and the enlarged-budget transfer is explicit above. The Theory publication writer integrated the two append units, numbered the corollary and its equations, replayed the checks, and preserved the original units in the replay bundle.

The literature model and one-mode sharp constant remain Jinsong Wu's arXiv:2610.33686v1; inherited full local Gibbs neighborhoods, the cold quartic law and all other repository inputs retain the precise attributions above. The precedence search is scoped to Theory revision `d00cec0879dbe482e6c63557eb7d136fc5bd4f9a` and the targeted manuscripts, not an exhaustive external novelty claim. These are ordinary analytic proofs with exact arithmetic; no Lean/kernel verification or official formalization acceptance is claimed.

## 追加锚（本行以下为增补区）
