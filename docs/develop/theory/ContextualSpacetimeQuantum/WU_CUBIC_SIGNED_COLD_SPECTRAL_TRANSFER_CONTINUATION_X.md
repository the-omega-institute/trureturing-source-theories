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

## 490. A direct certificate on a closed moving-field rectangle, quantitative orbit stability and a uniform spectral tube

This append follows §§488–489, published in [Theory PR #1164](https://github.com/the-omega-institute/trureturing-source-theories/pull/1164). It gives an independent short proof and extends its parameter scope to an explicit closed rectangle. All preceding manuscript bytes, claim identities and attributions are retained. Throughout this section traces are ordinary, logarithms are natural, and norms labelled HS are Hilbert–Schmidt norms.

### 490.1. The original physical functional and the common-frame polar lemma

In physical tensor order (warm, cold), put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, $J_w=e\otimes I$ and $J_c=Z\otimes e$. Display matrices and spectra in the reference order $(e_0,e_1,e_2,e_3)=(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$, so

$$
\begin{gathered}
J_w=E_{10}+E_{32},\qquad J_c=-E_{20}+E_{31},\\
(r,R)\in\mathcal K=[19/10,21/10]\times[15,17],\qquad
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\qquad D=D_{r,R}=d_r\otimes d_R,\\
x=(r,1,r/R,1/R),\quad m_i=x_i^3,\quad
T=\sum_i m_i=(1+r^3)(1+R^{-3}),\qquad D=\operatorname{diag}(m_i)/T.
\end{gathered}
\tag{490.1}
$$

The actual fields are $3\log r$ and $3\log R$; the common cap is the actual $\beta=3\log R$. Wu v1 (3.55), with exponent $s=3$ and conjugate exponent $s'=3/2$, gives

$$
\alpha=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\qquad
f_c=\alpha(3\log R)=\frac{9(R^2-1)}{4(R^2+R+1)},\quad
f_w=f_c\frac{\log r}{\log R},\quad \gamma_t=\frac9{4(1+t^3)}.
\tag{490.2}
$$

For a positive observable $X$, write $G=D^{1/6}$, $Y=GXG$ and $S=\operatorname{Tr}Y^3$. Retain the original positive generator, in its physical bare representation,

$$
\begin{gathered}
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\qquad
L_t=\frac{2K_J+2t^3K_{J^*}}{1+t^3},\qquad L=L_r+L_R,\\
\mathcal H_D(Y^3)=\operatorname{Tr}(Y^3\log Y^3)-S\log S-\operatorname{Tr}(Y^3\log D),\\
\Delta_{\rm hom}(X)=\frac98\operatorname{Tr}(Y^2GL(X)G)-\alpha\mathcal H_D(Y^3),\qquad
\Delta_{r,R}(\rho)=\Delta_{\rm hom}(D^{-1/6}\rho^{1/3}D^{-1/6}).
\end{gathered}
\tag{490.3}
$$

The last expression uses a trace-one density. In general $\rho=Y^3/S$ gives $\Delta_{\rm hom}(X)=S\Delta_{r,R}(\rho)$. The diagonal signed-Wick conjugation in the all-real volume's (15.2) commutes with $D$, so it transports this literal signed realization to Wu's original degree generator, preserving the deficit and scalar equality. No unsigned cold jump is substituted.

For an arbitrary complex orthonormal frame $\Psi=(\psi_0,\ldots,\psi_3)$ define

$$
\rho_\Psi=T^{-1}\sum_i m_i|\psi_i\rangle\langle\psi_i|,\quad
W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2,\quad
C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2,\quad
\Phi=T\Delta_{r,R}(\rho_\Psi).
\tag{490.4}
$$

**Lemma 490.1 (directed capacities and the complex polar comparison).** Every such common frame satisfies nonnegativity, the eight balances $\sum_j(W_{ij}+W_{ji})=\sum_j(C_{ij}+C_{ji})=1$, the directed capacities $W_{ij}+C_{ij}\le1$, and

$$
|\sqrt{C_{21}}-\sqrt{C_{30}}|\le\sqrt{32(1-W_{10})},\qquad
64W_{10}+C_{21}-2C_{30}\le64.
\tag{490.5}
$$

**Proof.** For each literal jump $J$, $J^*J+JJ^*=I$; completeness of the frame proves the balances, including the diagonal's multiplicity two. The signed cross-CAR relations imply $AA^*+A^*A=I$ for $A=uJ_w+vJ_c$ whenever $|u|^2+|v|^2=1$. Thus $\|A\|_{\rm op}\le1$. Maximizing the squared matrix element over complex $(u,v)$ proves the directed capacity.

Here is the polar argument from the supplied Pro direct certificate, including singular cases. Put $a=1-W_{10}$, and let $H=\operatorname{span}(e_0,e_2)$ be the warm-full plane. For $s=\|\Pi_H\psi_0\|>0$, choose $\theta_0=\Pi_H\psi_0/s$ and $\theta_1=J_w\theta_0$. Then $\theta_0=|1\rangle\otimes\varphi$, $\theta_1=|0\rangle\otimes\varphi$, and $W_{10}=s^2|\langle\psi_1,\theta_1\rangle|^2$. Each factor is at least $1-a$. Choose column phases so the overlaps are nonnegative. Since $2-2\sqrt{1-a}\le2a$,

$$
\|\psi_0-\theta_0\|^2+\|\psi_1-\theta_1\|^2\le4a.
\tag{490.6}
$$

If $s=0$, then $a=1$; choose any unit $\theta_0\in H$, set $\theta_1=J_w\theta_0$, and phase-align the second column if its overlap is nonzero. The first column is orthogonal to $H$, so (490.6) still holds. Let $P_\varphi$ project onto $\operatorname{span}(\theta_0,\theta_1)=\mathbb C_w^2\otimes\varphi$. Completeness and rank two give

$$
\sum_{j=2,3}\|P_\varphi\psi_j\|^2
=\sum_{i=0,1}\|(I-P_\varphi)\psi_i\|^2\le2a.
\tag{490.7}
$$

Set $\Psi_c=[\psi_2\ \psi_3]$ and $B=(I-P_\varphi)\Psi_c$. Choose an isometry $F:\mathbb C^2\to\operatorname{ran}(I-P_\varphi)$ with $B=F|B|$. Even if $B$ is singular, an SVD extends the polar partial isometry between the equally dimensional unused kernel and cokernel. Put $[\theta_2\ \theta_3]=F$. Since $F^*\Psi_c=|B|$ and $0\le|B|\le I$,

$$
\begin{aligned}
\|\Psi_c-F\|_{\rm HS}^2
&=4-2\operatorname{Tr}|B|
\le2\operatorname{Tr}(I-|B|^2)
=2\operatorname{Tr}(\Psi_c^*P_\varphi\Psi_c)\le4a,\\
\|\Psi-\Theta\|_{\rm HS}^2&\le8a.
\end{aligned}
\tag{490.8}
$$

Choose a unit $\xi\perp\varphi$. In the natural warm-ordered bases of $\mathbb C_w^2\otimes\varphi$ and $\mathbb C_w^2\otimes\xi$, the map $(I-P_\varphi)J_cP_\varphi$ is $b\operatorname{diag}(-1,1)$, where $b=\langle\xi,e\varphi\rangle$. Its matrix in the basis $(\theta_2,\theta_3)$ is $bQ^*\operatorname{diag}(-1,1)$ for a complex two-by-two unitary $Q$. The offdiagonal moduli of a two-by-two unitary coincide. Consequently $|\langle\theta_2,J_c\theta_1\rangle|=|\langle\theta_3,J_c\theta_0\rangle|$.

Writing $d_i=\|\psi_i-\theta_i\|$, contraction of $J_c$ bounds each amplitude-modulus change at $(i,j)$ by $d_i+d_j$. Thus the difference in (490.5) is at most $\sum_i d_i\le2\sqrt{8a}$. Squaring $\sqrt{C_{21}}\le\sqrt{C_{30}}+\sqrt{32a}$ and using $(u+v)^2\le2u^2+2v^2$ proves the second assertion. This is valid at $a=0$ as well. $\square$

### 490.2. The moving-field sign theorem and its exact finite certificate

**Theorem 490.2 (the entire complex moving Gibbs orbit on the closed rectangle).** For every $(r,R)\in\mathcal K$ and every complex orthonormal frame in (490.4), the original deficit with its actual cap satisfies

$$
T\Delta_{r,R}(\rho_\Psi)\ge
\frac45(1-W_{10})+\frac1{5000}(1-W_{32})
+\frac1{1500}C_{30}+\frac45C_{02}\ge0.
\tag{490.9}
$$

Equality $\Delta_{r,R}(\rho_\Psi)=0$ holds exactly at $\rho_\Psi=D_{r,R}$. For any positive overall scale in (490.3), equality is exactly $X=cI$, $c>0$.

**Proof.** The modular identity $GJG^{-1}=t^{-1/2}J$ gives the directed energy cell

$$
\gamma_t(t^3x^3+y^3-t^2x^2y-txy^2)=\gamma_t(tx-y)^2(tx+y).
\tag{490.10}
$$

Indeed $GL_t(G^{-1}YG^{-1})G=\{J^*J,Y\}/(1+t^3)+t^3\{JJ^*,Y\}/(1+t^3)-2tJ^*YJ/(1+t^3)-2t^2JYJ^*/(1+t^3)$; contracting with $(9/8)Y^2$ yields (490.10). This retains the rates and prefactor of the original physical functional.

On the orbit, $\operatorname{Tr}\rho_\Psi\log\rho_\Psi=\operatorname{Tr}D\log D$, and $\log D=cI-3\log r\,J_wJ_w^*-3\log R\,J_cJ_c^*$. The reference empty occupations are $(0,1,0,1)$ and $(0,0,1,1)$. Hence, for $(t_w,f_w)=(r,f_w)$ and $(t_c,f_c)=(R,f_c)$, the exact Gibbs-centered functional is

$$
\begin{gathered}
G^a_{ij}=\gamma_{t_a}(t_ax_i-x_j)^2(t_ax_i+x_j)-f_ax_i^3,\\
K=f_w(1+R^{-3})+f_c(r^3+1)R^{-3},\qquad
\Phi=K+\sum_{ij}G^w_{ij}W_{ij}+\sum_{ij}G^c_{ij}C_{ij}.
\end{gathered}
\tag{490.11}
$$

The entropy is exactly affine in these occupations on this spectral family. No entropy approximation is used. Half-diagonal centering sets $y_i^a=G^a_{ii}/2$ and $R^a_{ij}=G^a_{ij}-(G^a_{ii}+G^a_{jj})/2$. The balances give $\sum_{ij}(y_i+y_j)V_{ij}=\sum_i y_i$. For generic $(t,f)$, direct expansion yields

$$
R_{t,f}(x,y)=\frac{x-y}{2}\bigl[(\gamma_t(t^3+t^2+t-1)-f)x^2
+(\gamma_t(t^3-t^2+t-1)-f)xy
+(\gamma_t(t^3-t^2-t-1)-f)y^2\bigr].
\tag{490.12}
$$

At the actual cold coefficient (490.2) this factors exactly as

$$
R^c(x,y)=(x-y)(Rx-y)(dx+ey),\quad
d=\frac{9R^2(R+2)}{4(R+1)(R^4+R^2+1)},\quad
e=\frac{9R(2R+1)}{4(R+1)(R^4+R^2+1)}.
\tag{490.13}
$$

Both $d,e$ are positive. The ordered roots in (490.1) therefore give precisely three negative cold costs, $R^c_{10}=-p$, $R^c_{21}=-h$, $R^c_{32}=-q$, with

$$
\begin{gathered}
p=(r-1)(R-r)(d+er),\quad
h=(1-r/R)(r-1)(dr/R+e),\quad q=pR^{-3},\\
\eta=(R+2)/(2R+1),\quad
u=R^c_{30}=(r-1)(r-1/R)e(\eta+r),\\
\nu-2h=(r-1)eB_c,\qquad
B_c=r^2-\eta r-2+(2\eta r^2+r-\eta)/R.
\end{gathered}
\tag{490.14}
$$

All diagonal costs and $R^c_{20},R^c_{31}$ vanish; the six entries $i<j$ and the entry $30$ are positive. For example, $19/35\le\eta\le17/31$ gives $r^2-\eta r-2\ge1421/3100>0$ and $2\eta r^2+r-\eta\ge142977/27125>0$, already proving $B_c>0$ on the whole box.

For the warm costs put $m=f_w/\gamma_r$ and

$$
\begin{gathered}
c_0=(r^3+r^2+r-1-m)/2,\quad c_1=(r^3-r^2+r-1-m)/2,\\
c_2=(r^3-r^2-r-1-m)/2,\quad Q(z)=c_0z^2+c_1z+c_2,\quad\tau=r/R,\\
A=\frac98(r-1)^2(r+1)-\frac{f_w}2(r^3-1),\quad B=AR^{-3}.
\end{gathered}
\tag{490.15}
$$

The finite certificate below proves $c_0,c_1,Q(1),-Q(\tau)>0$. Thus $Q$ increases on $z\ge0$. Since $R^w(x,y)=\gamma_r(x-y)y^2Q(x/y)$, all six forward warm costs are positive. The four small reversed ratios at $20,30,21,31$ are respectively $1/R,1/(rR),r/R,1/R$, all at most $\tau$; their costs are positive too. The only negative warm entries are $R^w_{10}=-A$ and $R^w_{32}=-B$.

At the Gibbs frame $W_{10}=W_{32}=C_{20}=C_{31}=1$ and all other transitions vanish, so the exact centered constant is $K+\sum_{a,i}y_i^a=A+B$. Algebraically, if $s_t=\gamma_t(1+t^3-t^2-t)-f_t$, the identities $f_w+s_r(1+r^3)/2=A$ and $s_R/2+f_c/(1+R^3)=0$ prove this, including the cold thermal identity $f_c(R^3-1)=(9/4)(1+R^3-R^2-R)$.

Charge only five upper rows: the two capacities $W_{10}+C_{10}\le1$, $W_{32}+C_{32}\le1$, the polar row in (490.5), and the redundant bounds $W_{10},W_{32}\le1$. Their nonnegative slack multipliers are

$$
(p,q,h,d_4,d_5),\qquad d_4=A-p-64h,\qquad d_5=(A-p)R^{-3}.
\tag{490.16}
$$

Starting from the centered matrices, the residual $S$ has $S^w_{10}=S^w_{32}=0$, $S^c_{10}=S^c_{21}=S^c_{32}=0$, $S^c_{30}=\nu-2h$, and every other entry equals $R^a_{ij}$. Since $p+q+64h+d_4+d_5=A+B$, the full primal-dual identity, with zero constant remainder, is

$$
\begin{aligned}
\Phi={}&\sum_{ij}S^w_{ij}W_{ij}+\sum_{ij}S^c_{ij}C_{ij}
+p(1-W_{10}-C_{10})+q(1-W_{32}-C_{32})\\
&+h(64-64W_{10}-C_{21}+2C_{30})
+d_4(1-W_{10})+d_5(1-W_{32}).
\end{aligned}
\tag{490.17}
$$

Here are the certified lower bounds, rounded down to multiples of $10^{-6}$ from the exact interval minima. Every entry is strictly positive.

| Expression | Uniform rational lower bound |
| --- | ---: |
| $c_0$ | $1195863/250000$ |
| $c_1$ | $1167509/1000000$ |
| $Q(1)$ | $5216909/1000000$ |
| $-Q(r/R)$ | $3869/1000000$ |
| $A-p$ | $120593/125000$ |
| $d_4$ | $165261/200000$ |
| $d_5$ | $21/100000$ |
| $B_c$ | $108599/125000$ |
| $\nu-2h$ | $673/1000000$ |
| $R^c_{02}$ | $849923/1000000$ |
| $p$ | $126719/1000000$ |
| $h$ | $1387/1000000$ |

For completeness, the finite continuum certificate is fully specified. Use all $512$ closed cells

$$
[19/10+i/320,19/10+(i+1)/320]\times[15+j/4,15+(j+1)/4],
\quad0\le i<64,\quad0\le j<8.
\tag{490.18}
$$

They cover every boundary as well as the interior. The [standard-library checker](../../../../replay/wu-moving-field-490/check_exact.py) evaluates (490.13)–(490.16) with closed rational intervals: four endpoint products for multiplication, exact reciprocal when zero is excluded, and exact interval powers. All denominators here are positive. At each rational log endpoint $t>0$, write $z=(t-1)/(t+1)$ and use

$$
S_{12}(t)=2\sum_{k=0}^{11}\frac{z^{2k+1}}{2k+1},\qquad
|\log t-S_{12}(t)|\le\frac{2|z|^{25}}{25(1-z^2)}.
\tag{490.19}
$$

The tail has the sign of $z$, by the convergent atanh series. Endpoint monotonicity encloses the interval log. For the cold field use $\log R=4\log2+\log(R/16)$. The relevant bounds are $|z|\le11/31$ for warm endpoints, $z=1/3$ for $\log2$, and $|z|\le1/31$ for $R/16$. The checker verifies endpoint error below $10^{-11}$ while retaining the full rational enclosures. Every cell passes all twelve strict inequalities in the table. These are interval bounds on continuum cells, rather than point samples. Sparse rational polynomial coefficient comparisons additionally prove the factorizations and constant identities after clearing positive denominators; literal four-by-four arithmetic checks the signed CAR relations.

In particular $d_4>4/5$, $d_5>1/5000$, $\nu-2h>1/1500$, $R^c_{02}>4/5$. All 32 residuals in (490.17) are nonnegative, so retaining those four terms proves (490.9). At $(r,R)=(2,16)$ the checker reconstructs exactly

$$
\begin{gathered}
T=36873/4096,\quad K=3161745/5963776,\quad A=639/416,\quad p=8496/53261,\\
h=207/106522,\quad\nu=279/53261,\quad d_4=2134143/1704352,\\
d_5=2346111/6981025792,\quad\nu-2h=72/53261,\quad R^c_{02}=34425/30848.
\end{gathered}
\tag{490.20}
$$

These match the original short Pro certificate. In particular the original point also has $\Phi\ge(5/4)(1-W_{10})+(1-W_{32})/3000+C_{30}/750+C_{02}$.

If $\Phi=0$, (490.9) forces $W_{10}=W_{32}=1$ and $C_{02}=0$. Equality in contraction and Cauchy–Schwarz gives, up to column phases,

$$
\psi_0=|1\rangle\otimes\varphi,\quad\psi_1=|0\rangle\otimes\varphi,\quad
\psi_2=|1\rangle\otimes\xi,\quad\psi_3=|0\rangle\otimes\xi,
\qquad \varphi\perp\xi.
\tag{490.21}
$$

Writing $\varphi=\alpha_0|1\rangle+\beta_0|0\rangle$, two-dimensional unitarity and the literal signed cold jump give $C_{02}=|\langle\varphi,e\xi\rangle|^2=|\beta_0|^4$. Thus $\varphi$ is cold-full and $\xi$ cold-empty up to phases, and $\rho_\Psi=D$. Conversely, the four Gibbs eigenvalues are distinct on $\mathcal K$; a frame representing $D$ has only these individual phases, and (490.11) vanishes. Finally $Y^3/S=D$ is equivalent to $X=S^{1/3}I$, proving the homogeneous equality assertion. $\square$

### 490.3. Warm coherence and the sharp order of Gibbs-distance stability

Let $P_w$ be the physical warm-full projector and let $\pi_w(\rho)=P_w\rho P_w+(I-P_w)\rho(I-P_w)$ be its pinching.

**Corollary 490.3 (uniform quadratic coherence and quartic Gibbs distance).** On every orbit in Theorem 490.2,

$$
\Delta_{r,R}(\rho)\ge\frac{\|\rho-\pi_w(\rho)\|_{\rm HS}^2}{120000},\qquad
\Delta_{r,R}(\rho)\ge\frac{\|\rho-D_{r,R}\|_{\rm HS}^4}{7\cdot10^{10}}.
\tag{490.22}
$$

At the original odds $(2,16)$ the first denominator improves to $60000$. The quadratic coherence order and quartic Gibbs-distance order are sharp as local orders along the respective transverse and cold product rotations; no optimality of the displayed numerical constants is asserted.

**Proof.** Put $a=1-W_{10}$, $b=1-W_{32}$ and $\varepsilon=a+b\in[0,2]$. The warm contractions imply $\|(I-P_w)\psi_0\|^2\le a$ and $\|(I-P_w)\psi_2\|^2\le b$. The spectral projector $Q=|\psi_0\rangle\langle\psi_0|+|\psi_2\rangle\langle\psi_2|$ commutes with $\rho$ and has rank two. Hence

$$
\|P_w-Q\|_{\rm HS}^2\le2\varepsilon,\qquad
\|\rho-\pi_w(\rho)\|_{\rm HS}=\|[P_w,\rho]\|_{\rm HS}
=\|[P_w-Q,\rho]\|_{\rm HS}\le\sqrt{2\varepsilon}.
\tag{490.23}
$$

The last inequality follows entrywise in a $\rho$ eigenframe from the spectral diameter bound $\operatorname{diam}(\operatorname{spec}\rho)\le1$. Equation (490.9) gives $T\Delta\ge\varepsilon/5000$. Exactly, $T\le4330142/421875<12$, proving the first bound. At $(2,16)$, (490.20) gives $T\Delta\ge\varepsilon/3000$ and $T<10$.

Use the full ideal frame $\Theta$ of Lemma 490.1, for which $\|\Psi-\Theta\|_{\rm HS}\le\sqrt{8a}$. Its last two columns lie in $\mathbb C_w^2\otimes\xi$. The warm-empty component of $\theta_2$ has norm at most $\sqrt b+2\sqrt a$, since the corresponding component of $\psi_2$ is at most $\sqrt b$ and (490.8) bounds the column error. The warm-full component of $\theta_3$ has the same norm by orthonormality in that two-plane. Phase-align these two columns with $|1\rangle\otimes\xi$ and $|0\rangle\otimes\xi$. The combined distance is at most $2(\sqrt b+2\sqrt a)$, using $2-2\sqrt{1-z^2}\le2z^2$. The resulting product frame $\Theta_*$ therefore satisfies

$$
\|\Psi-\Theta_*\|_{\rm HS}
\le(\sqrt8+4)\sqrt a+2\sqrt b\le8\sqrt\varepsilon.
\tag{490.24}
$$

Let $\rho_*$ be its state with the assigned Gibbs eigenvalues. It is $d_r$ tensored with the cold Gibbs density whose full line is $\varphi$. Write $p_0=|\langle0,\varphi\rangle|^2$. The ideal reverse cold amplitude at $02$ has modulus $p_0$; the actual modulus differs by at most the two column errors, bounded by $\sqrt2\|\Psi-\Theta_*\|_{\rm HS}\le12\sqrt\varepsilon$. Thus

$$
p_0^2\le2C_{02}+288\varepsilon,\quad
\|\rho-\rho_*\|_{\rm HS}\le16\sqrt\varepsilon,\quad
\|\rho_*-D\|_{\rm HS}\le\sqrt{2p_0}.
\tag{490.25}
$$

The middle estimate follows by subtracting the two unitary conjugations of the diagonal density, whose operator norm is at most one. The last uses the two-level cold eigenvalue gap and $\|d_r\|_{\rm HS}\le1$. Since $(u+v)^4\le8(u^4+v^4)$ and $\varepsilon^2\le2\varepsilon$,

$$
\|\rho-D\|_{\rm HS}^4
\le8(16^4\varepsilon^2+4p_0^2)
\le1057792\varepsilon+64C_{02}
\le1100000\varepsilon+64C_{02}.
\tag{490.26}
$$

Now use $T\Delta\ge\varepsilon/5000+(4/5)C_{02}$, $T<12$, and the exact inequalities $1100000\cdot60000<7\cdot10^{10}$ and $64\cdot15<7\cdot10^{10}$. This proves the second bound in (490.22).

The original cold product calculation is retained explicitly. Let $\varphi_\theta=\cos\theta|1\rangle+\sin\theta|0\rangle$, $\xi_\theta=-\sin\theta|1\rangle+\cos\theta|0\rangle$, and form (490.21) from this cold basis. With $z=\sin^2\theta$, the literal signed cold probabilities are $C_{ii}=z(1-z)$ for all four $i$, $C_{20}=C_{31}=(1-z)^2$, $C_{02}=C_{13}=z^2$, and all others zero. Both minus signs in the warm-full block are retained before taking moduli; $W_{10}=W_{32}=1$.

After cancellation of the warm factor, the unnormalized cold energy is
$\gamma_R[(1+R^3)(R-1)^2(R+1)z(1-z)+(R^2-1)^2(R^2+1)z^2]$ and its entropy charge is $f_c(R^3-1)z$. Dividing their difference by $1+R^3$ gives exactly

$$
\begin{aligned}
\Delta_{r,R}(\rho_\theta)
&=\frac{9R(R^2-1)^2}{4(1+R^3)^2}\sin^4\theta,\\
\|\rho_\theta-D\|_{\rm HS}^2
&=2\operatorname{Tr}(d_r^2)\left(\frac{R^3-1}{R^3+1}\right)^2\sin^2\theta.
\end{aligned}
\tag{490.27}
$$

The coefficients are positive on $\mathcal K$, proving the sharp quartic local order. Rotating two distinct Gibbs eigenvectors of opposite warm occupations gives nonzero first-order warm coherence. The deficit is analytic and stationary at Gibbs; its upper order is quadratic, and the first bound in (490.22) supplies the matching positive quadratic lower order. This proves the other order assertion. The [corollary checker](../../../../replay/wu-moving-field-490/check_bounds.py) independently verifies the constants and the cold polynomial identities; the norm arguments above supply their geometric justification. $\square$

### 490.4. A spectral tube uniform over the compact field rectangle

**Corollary 490.4 (uniform all-eigenframe spectral tube).** There exists $\delta_{\mathcal K}>0$ such that, for every $(r,R)\in\mathcal K$ and every trace-one density $\rho$ whose descending eigenvalues are $\lambda_i$, the condition

$$
\max_{0\le i\le3}\left|\lambda_i^{1/3}-\frac{x_i(r,R)}{T(r,R)^{1/3}}\right|<\delta_{\mathcal K}
\tag{490.28}
$$

implies $\Delta_{r,R}(\rho)\ge0$, with equality exactly at $\rho=D_{r,R}$. The radius is independent of the complex eigenframe. It may be chosen so all such densities are faithful. This corollary asserts existence of a positive uniform radius, without a numerical value.

**Proof.** The inherited [all-real Theorem 15.1](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#15-a-common-local-wu-neighborhood-through-saturation-changes), due to the uniform-saturation-crossing author and physical-source recheck credited there, gives a common local observable radius at $n=2$, exponent $3$, and cap bounded by $3\log17$. It applies to

$$
X=D^{-1/6}\rho^{1/3}D^{-1/6},\qquad
\widehat X=X/\operatorname{Tr}(DX),
\tag{490.29}
$$

with strict positivity off the scalar ray when $\|\widehat X-I\|_{\rm op}$ is sufficiently small. The signed-Wick conjugation noted after (490.3) preserves this hypothesis and conclusion.

If no radius in (490.28) existed, choose a sequence $(r_n,R_n)\in\mathcal K$ and non-Gibbs densities $\rho_n$ with $\Delta_{r_n,R_n}(\rho_n)\le0$, whose cube-root spectral distances tend to zero. Compactness of $\mathcal K$ and $U(4)$ gives a subsequence with limiting parameters and eigenframe. The Gibbs roots have a uniform positive minimum, so this sequence and its limit are faithful after discarding finitely many terms. The limiting state is on the limiting moving Gibbs orbit. Continuity of the original functional and Theorem 490.2 force that limit to be the physical Gibbs density. Consequently the continuous normalization (490.29) tends to $I$. The inherited uniform local theorem now gives strict positivity for every sufficiently late non-Gibbs member, a contradiction. A radius below half the minimum Gibbs cube root ensures the asserted faithfulness. $\square$

The inherited Theorem 15.1 concerns a neighborhood of the Gibbs state/ray in state or observable space. Corollary 490.4 covers every orientation of every spectrum in a uniform tube around the moving Gibbs spectra, including orientations far from the Gibbs density. X.Corollary 489.1, published in #1164, already gives an explicit radius $10^{-15}$ in its unnormalized root coordinates at the single fixed odds $(2,16)$. The present tube has a uniform existential radius over $\mathcal K$; the fixed-parameter explicit radius is not asserted throughout the rectangle. Neither transfer assumes a warm-classical comparison at cold odds below $16$.

### 490.5. Sources, proof credit, exact replay and remaining scope

The literature model, entropy, coefficient, signed-spin formulation, one-mode result and conjecture belong to Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), especially (2.2), (2.4), (3.20)–(3.27), (3.54)–(3.55). Wu's crossing-range theorem and tracial case, and the repository's equal-actual-odds Theorem 33.1, retain their stated scope and priority. The symbol $r$ here denotes warm cubic root odds, rather than Wu's target exponent. The original Wu HTML consulted by the author has SHA-256 `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.

The direct five-upper-row identity, directed capacities and original polar comparison with constant $64$ are from the supplied Pro direct answer, preserved [verbatim](../../../../replay/wu-moving-field-490/oracle/direct-answer.txt). Its preserved streaming evidence records task `4c468656-6687-4e34-8996-8a610d48d1a1`, model label `chatgpt-6-pro`, observed switcher `gpt_6_pro` and effort `pro`. This is a direct proof contribution at $(2,16)$, rather than a purported Pro review of the later moving rectangle. The local Codex rectangle author supplied the exact moving-field proof, cold factorization, sign analysis, closed interval certificate and Gibbs-only equality. The complete [author manuscript](../../../../replay/wu-moving-field-490/author/manuscript.txt), original checker and passing output are preserved without editing their bytes. The publication writer replayed the checker, integrated the author proof into §490, and rederived the quantitative corollary and compactness transfer from the supplied [stability note](../../../../replay/wu-moving-field-490/author/stability-transfer.txt), checking their constants and the literal cold rotation separately.

The new parameter-box certificate is independent of the localization/Hessian route in §§488–489. The earlier local Gibbs theorems and cold quartic flat directions, including VI.403.1, VI.404.1/408.1, VI.406.1, all-real Theorem 15.1 and VII.454.2, retain their original credit. Theorem 490.2 adds a direct proof over an explicit moving-field rectangle; Corollary 490.3 supplies uniform quantitative bounds on those entire orbits, and Corollary 490.4 transfers to a uniform spectral tube using the already published local theorem. None is presented as the first local Gibbs neighborhood or the first cold quartic law. Source precedence is scoped to the supplied Wu v1 and targeted Theory sources, rather than an exhaustive literature novelty claim.

From the repository root, with assertions enabled, run:

```sh
python3 -B replay/wu-moving-field-490/check_exact.py
python3 -B replay/wu-moving-field-490/check_bounds.py
```

Both need only Python's standard library. The first reports PASS for all 512 closed rational cells and reconstructs the original point exactly; the second reports PASS for the corollary constants and cold polynomial identities. The [provenance manifest](../../../../replay/wu-moving-field-490/provenance.json) records original artifact hashes, publication roles, model evidence and exact replay outputs. These finite checks support the displayed analytic proofs; they do not by themselves certify the universal polar or compactness arguments. No Lean/kernel verification or official formalization acceptance is claimed.

Outside the spectral tube, arbitrary four-root spectra still introduce an additional spectral entropy term; the thermal zeros, exact dual constant and charge scalings used here need not persist. The field pairs outside $\mathcal K$, other exponents, more modes and Wu's unrestricted Conjecture 3.14 remain outstanding. Existing historical claims and ledger dispositions are preserved.

## 追加锚（本行以下为增补区）

## 491. Original signed Wu at fixed physical fields on a closed real exponent band

This append follows §490 at the unchanged audit pin `63a3e9fc7fc0e0445a585a5aa36f9329e873ff51`. It extends the fixed point $(r,R)=(2,16)$ of that cubic theorem to a closed interval of real exponents, keeping the actual fields $(b,B)=(3\log2,12\log2)$ and the same Gibbs spectrum. It changes no earlier statement or ledger disposition. The complete supplied [author proof](../../../../replay/wu-real-exponent-491/proof.txt), [independent audit](../../../../replay/wu-real-exponent-491/independent-review.txt), and [artifact manifest](../../../../replay/wu-real-exponent-491/provenance.json) specify the contributions and evidence. Existing request [#1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) remains the registration thread; this is an additional real exponent sector, not completion of that request's other sectors.

### 491.1. Physical normalization and the real power sign argument

Use the warm-first occupation basis and the reference order $(e_0,e_1,e_2,e_3)=(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$ of §490.1. The literal signed jumps, actual odds, and density are

$$
\begin{gathered}
J_w=E_{10}+E_{32},\qquad J_c=-E_{20}+E_{31},\\
m=(8,1,1/512,1/4096),\qquad T=36873/4096,\\
D=\operatorname{diag}(m)/T=\operatorname{diag}(32768,4096,8,1)/36873,\\
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\qquad
L_M=\frac{2K_J+2M K_{J^*}}{1+M},\qquad L=L_8+L_{4096}.
\tag{491.1}
\end{gathered}
$$

For $s>1$, put $s'=s/(s-1)$, $g=ss'/2$, $G=D^{1/(2s)}$, $Y=GXG$, and $S=\operatorname{Tr}Y^s$. The homogeneous original deficit is

$$
\begin{aligned}
\Delta_{\mathrm{hom},s}(X)
&=\frac{ss'}4\operatorname{Tr}(Y^{s-1}GL(X)G)
-\alpha_s\{\operatorname{Tr}(Y^s\log Y^s)-S\log S-\operatorname{Tr}(Y^s\log D)\},\\
\alpha_s&=\frac{ss'\sinh(B/(2s))\sinh(B/(2s'))}{B\sinh(B/2)},\qquad B=12\log2.
\end{aligned}
\tag{491.2}
$$

For $\rho=Y^s/S$, define $\Delta_s$ by $\Delta_{\mathrm{hom},s}(X)=S\Delta_s(\rho)$. Thus both the Gibbs subtraction and the mass subtraction are retained. These are Wu v1 (2.2), (2.4), (3.54) and (3.55), with the original factor-two rates. In the standard tensor order $00,01,10,11$, the diagonal unitary $C_{\mathrm{Wick}}=\operatorname{diag}(1,1,1,-1)$ commutes with $D$. The all-real volume's (15.2) identifies Wu's signed-Wick degree generator as $\operatorname{Ad}_{C_{\mathrm{Wick}}}L\operatorname{Ad}_{C_{\mathrm{Wick}}}$. This conjugation preserves the whole complex spectral class, (491.2), and the scalar equality ray. Below $C_{ij}$ denotes a transition probability, not this unitary.

Set

$$
a=2^{3/s},\qquad t=a^4,\qquad v=a+8/a,\qquad
x=(a,1,a^{-3},a^{-4}).
\tag{491.3}
$$

Here $x_i^s=m_i$, $a^s=8$, $t^s=4096$: these are unnormalized roots of a fixed spectrum, rather than moving physical fields. For either $(u,M)=(a,8)$ or $(t,4096)$ the modular identity $GJG^{-1}=u^{-1/2}J$ gives the directed energy cell divided by $g$,

$$
E_{s,u}(x,y)=\frac{Mx^s+y^s-u^{s-1}x^{s-1}y-u x y^{s-1}}{1+M}
=\frac{(ux-y)((ux)^{s-1}-y^{s-1})}{1+M}.
\tag{491.4}
$$

Indeed the conjugated generator is $\{J^*J,Y\}/(1+M)+M\{JJ^*,Y\}/(1+M)-2uJ^*YJ/(1+M)-2(M/u)JYJ^*/(1+M)$; contraction with $(ss'/4)Y^{s-1}$ yields (491.4). The hyperbolic coefficient, without rounding logarithms, gives

$$
f_c=\alpha_s B/g=\frac{(t-1)(4096-t)}{4095t},\qquad f_w=\alpha_s b/g=f_c/4.
\tag{491.5}
$$

For any complex orthonormal frame $\Psi$, put $\rho_\Psi=T^{-1}\sum_i m_i|\psi_i\rangle\langle\psi_i|$, $W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2$ and $C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2$. Since this spectrum equals that of $D$, the two spectral logarithm traces agree. Also $\log D=cI-bJ_wJ_w^*-BJ_cJ_c^*$, with reference empty occupations $(0,1,0,1)$ and $(0,0,1,1)$. Consequently the exact functional, including the entropy, is

$$
\begin{gathered}
\Phi:=T\Delta_s(\rho_\Psi)/g=K+\sum_{ij}G^w_{ij}W_{ij}+\sum_{ij}G^c_{ij}C_{ij},\\
G^w_{ij}=E_{s,a}(x_i,x_j)-f_wm_i,\qquad
G^c_{ij}=E_{s,t}(x_i,x_j)-f_cm_i,\\
K=f_w(1+1/4096)+9f_c/4096.
\tag{491.6}
\end{gathered}
$$

For one mode write $k=(1+M-u^{s-1}-u)/(1+M)-f$, $y_i=km_i/2=G_{ii}/2$, and $R_{ij}=G_{ij}-y_i-y_j$. All diagonal $R_{ii}$ vanish. The CAR balances give $\sum_{ij}(y_i+y_j)V_{ij}=\sum_i y_i$, including twice the diagonal. Thus this centering subtracts exactly a constant.

**Lemma 491.1 (centered real power signs).** For $s>1$, $u>1$, and $f=\phi_s(u):=(u-1)(u^{s-1}-1)/(u^s-1)$, the homogeneous centered cost has the sign of $(x-y)(ux-y)$ for positive $x,y$. For the warm coefficient $f_w$ in (491.5), its only negative entries on (491.3) are $10,32$; every other off-diagonal entry is strictly positive. For the cold coefficient $f_c$, the negative entries are exactly $10,21,32$, the off-diagonal zeros are $20,31$, and all remaining off-diagonal entries are positive.

**Proof.** Write $x=zy$, $\gamma=(1+u^s)^{-1}$, and express the centered cost as $y^sF(z)$, where

$$
\begin{gathered}
F(z)=A_0z^s-\gamma u^{s-1}z^{s-1}-\gamma uz+B_0,\\
A_0=\tfrac12\{\gamma(u^s-1+u^{s-1}+u)-f\},\quad
B_0=\tfrac12\{\gamma(1-u^s+u^{s-1}+u)+f\}.
\tag{491.7}
\end{gathered}
$$

At $f=\phi_s(u)$ one has $F(1)=F(1/u)=0$. With $q=u^{s-1}>1$,

$$
A_0=\frac{\gamma uq(u+q-2)}{uq-1}>0,\qquad
B_0=\frac{\gamma(2uq-u-q)}{uq-1}>0.
\tag{491.8}
$$

For $1<s<2$, $F''=(s-1)z^{s-3}[sA_0z+(2-s)\gamma u^{s-1}]>0$, and $F'$ has negative and positive limiting signs. For $s\ge2$, $F'(z)/z^{s-2}=sA_0z-(s-1)\gamma u^{s-1}-\gamma uz^{2-s}$ is strictly increasing, with derivative $sA_0+(s-2)\gamma uz^{1-s}>0$, and again opposite limiting signs. This includes $s=2$. Therefore $F$ has one critical point, a strict minimum; the two displayed roots are its only roots. This proves the thermal sign assertion and, with $u=t$, the cold pattern.

The same one-minimum argument works whenever $A_0>0$, without requiring $B_0>0$. If $f<\phi_s(u)$, then $A_0$ exceeds its thermal value. If additionally $F(1/u)<0$ and $F(\tau)>0$ for $0<\tau<1/u$, the unique-minimum structure and $F(1)=0$ imply positivity on $0<z\le\tau$ and $z>1$.

For the warm mode direct Laurent identities give

$$
\begin{gathered}
\phi_s(a)-f_w=\frac{(9-v)^2(v^2+18v+211)}{16380},\qquad
A:=-R^w_{10}=\frac{(9-v)^2(v^2+18v+211)}{4680},\\
R^w_{21}=\frac{(9-v)P(v)}{2396160},\qquad
P(v)=73v^3+657v^2+7737v-63747.
\tag{491.9}
\end{gathered}
$$

For every finite $s>1$, $1<a<8$ and $4\sqrt2\le v<9$. The polynomial $P$ is increasing on $v>0$, and $P(28/5)=1625461/125>0$, with $28/5<4\sqrt2$. Thus the gap and $R^w_{21}$ are positive, while $R^w_{10}=-A<0$. Apply the preceding argument with $\tau=a^{-3}<1/a$. All forward ratios exceed one, and the other reversed ratios at $20,30,21,31$ are $1/t,1/(at),a/t,1/t$, all at most $\tau$. Finally homogeneity gives $R^w_{32}=-A/4096$. This proves the complete warm pattern for all finite real $s>1$. $\square$

### 491.2. The algebraic endpoint certificate and Gibbs-only equality

Define

$$
\begin{gathered}
U(v)=1314-49v-9v^2-v^3,\qquad
D_0(v)=7927659-117809v-46089v^2-9281v^3,\\
U(v_*)=0,\quad v_*>0,\qquad
a_-=(v_*-\sqrt{v_*^2-32})/2,\quad a_+=8/a_-,\\
s_+=3\log2/\log a_-,\qquad s_-=s_+/(s_+-1).
\tag{491.10}
\end{gathered}
$$

Since $U$ strictly decreases on $v>0$, $U(15/2)=147/8>0$ and $U(38/5)=-2152/125<0$, this defines a unique root with $15/2<v_*<38/5$. In particular $1<a_-<\sqrt8<a_+<8$, so $1<s_-<2<s_+<\infty$.

**Theorem 491.2 (full complex physical Gibbs orbit for real exponents).** For every real $s\in[s_-,s_+]$, and every complex frame in (491.6),

$$
T\Delta_s(\rho_\Psi)\ge
g\left[\frac{1-W_{10}}{50}+\frac{1-W_{32}}{204800}+\frac{C_{02}}7\right]\ge0.
\tag{491.11}
$$

Equality holds exactly at $\rho_\Psi=D$. For every positive invertible $X$ whose normalized powered Gibbs sandwich has this spectrum, the original signed Wu (3.54) follows, with equality exactly at $X=cI$, $c>0$. The exact exponent interval contains $[8/7,8]$.

**Proof.** Lemma 490.1 supplies the universal complex-frame balances, capacities $W_{ij}+C_{ij}\le1$, and $64W_{10}+C_{21}-2C_{30}\le64$. It applies to these literal signed jumps for every exponent; its polar proof includes a vanishing warm projection and singular polar factors. Its source is the supplied Pro direct proof credited in §490, not a new Pro review of this extension.

Write $R^c_{10}=-p$, $R^c_{21}=-h$, $R^c_{30}=u_0$ and $q=p/4096$. The signs give $p,h>0$, $R^c_{32}=-q$ and $R^c_{20}=R^c_{31}=0$. Exact Laurent identities in $a$ yield

$$
\begin{gathered}
p=\frac{8(9-v)(73v^3+72v^2-1688v-1152)}{2396745},\quad
h=\frac{(9-v)(v^3+9v^2+49v-144)}{2396745},\\
u_0-2h=\frac{(9-v)U(v)}{2396745},\qquad
d_4:=A-p-64h=\frac{(9-v)D_0(v)}{19173960},\quad
d_5=(A-p)/4096,\\
R^c_{02}=\frac{Z_0(4097-Z_0)}{2097664},\qquad
Z_0=t+4096/t=v^4-32v^2+128.
\tag{491.12}
\end{gathered}
$$

For $4\sqrt2\le v\le v_*$, $U\ge0$ and $v<38/5$. The decreasing polynomial $D_0$ has $D_0(38/5)=37009213/125>0$, whence

$$
d_4>\frac{259064491}{11983725000}>\frac1{50},\qquad
d_5=\frac{d_4+64h}{4096}>\frac1{204800}.
\tag{491.13}
$$

Also $Z_0\ge128$ and $Z_0(v)$ increases on $v\ge4\sqrt2$. Since $Z_0(38/5)=1009936/625$,

$$
R^c_{02}>\frac{128(4097-1009936/625)}{2097664}
=\frac{91217}{602500}>\frac17.
\tag{491.14}
$$

Use the same five upper rows as §490: the capacities at $10,32$, the polar row, and $W_{10}\le1,W_{32}\le1$, with multipliers $(p,q,h,d_4,d_5)$. The residual matrices have $S^w_{10}=S^w_{32}=0$, $S^c_{10}=S^c_{21}=S^c_{32}=0$, $S^c_{30}=u_0-2h$; every other residual equals its centered cost. Every residual is nonnegative by Lemma 491.1 and (491.12). The exact constant is

$$
K+\sum_i(y_i^w+y_i^c)=A(1+1/4096)=p+q+64h+d_4+d_5.
\tag{491.15}
$$

One can derive this by evaluating the original functional at the Gibbs frame $W_{10}=W_{32}=C_{20}=C_{31}=1$, where both original energy and entropy vanish; the checker also verifies it as a Laurent identity. Thus the full dual identity, with no leftover constant, is

$$
\begin{aligned}
\Phi={}&\sum_{ij}S^w_{ij}W_{ij}+\sum_{ij}S^c_{ij}C_{ij}
+p(1-W_{10}-C_{10})+q(1-W_{32}-C_{32})\\
&+h(64-64W_{10}-C_{21}+2C_{30})
+d_4(1-W_{10})+d_5(1-W_{32}).
\end{aligned}
\tag{491.16}
$$

Retaining the last two terms and $S^c_{02}C_{02}$ proves (491.11). At $v=v_*$ only $S^c_{30}$ is allowed to become zero; (491.13)–(491.14) remain strict.

Zero deficit forces $W_{10}=W_{32}=1$ and $C_{02}=0$. Equality in the contractions gives, up to column phases, $\psi_0=|1\rangle\otimes\phi$, $\psi_1=|0\rangle\otimes\phi$, $\psi_2=|1\rangle\otimes\chi$, $\psi_3=|0\rangle\otimes\chi$ with $(\phi,\chi)$ a complex orthonormal cold basis. If $\phi=\alpha_0|1\rangle+\beta_0|0\rangle$, two-dimensional unitarity and the signed $J_c$ give $C_{02}=|\beta_0|^4$. Hence $\rho=D$. Conversely the Gibbs state is a zero. The equation $Y^s/S=D$ is equivalent to $X=S^{1/s}I$, giving precisely the positive scalar ray.

As $s$ increases from one to infinity, $a$ strictly decreases from eight to one. Solving $a+8/a\le v_*$ gives $a_-\le a\le a_+$ and hence exactly $s_-\le s\le s_+$. Conjugacy sends $a$ to $8/a$. To include $[8/7,8]$ exactly, use $a_l=22/17$, $a_u=68/11$: $a_la_u=8$, $a_l^8<8$, and $a_l+8/a_l=a_u+8/a_u=1398/187<15/2<v_*$. The $a$ interval for $s\in[8/7,8]$ lies inside $[a_l,a_u]$; convexity bounds $a+8/a$ there by the common endpoint value. All endpoints, including $s=2$, are included. Decimal values $s_-\approx1.131999482679$ and $s_+\approx8.575787266011$ are orientation only. $\square$

### 491.3. Uniform all-frame spectral tube and exact certificate boundary

**Corollary 491.3 (uniform spectral tube on the closed exponent band).** There exists $\delta>0$ such that, for every $s\in[s_-,s_+]$ and every trace-one density with descending eigenvalues $\lambda_i$ satisfying $\max_i|\lambda_i-m_i/T|<\delta$, one has $\Delta_s(\rho)\ge0$, with equality exactly at $\rho=D$. The radius can be chosen so that every such density is faithful.

**Proof.** The inherited all-real Theorem 15.1, at $n=2$, cap $B=12\log2$, actual biases $b,B$, and this compact real exponent band, gives a common local neighborhood of the normalized Gibbs observable, strictly positive off the scalar ray. Its signed-Wick transport (15.2) preserves the conclusion here. If no uniform spectral radius existed, choose non-Gibbs states $\rho_n$ and $s_n$ in the band with $\Delta_{s_n}(\rho_n)\le0$ and spectra approaching $m/T$. Compactness of the band and $U(4)$ gives converging subsequences of exponents and ordered complex eigenframes. No globally continuous eigenvector selection is required. The limiting spectrum is faithful. Continuity of powers and logarithms on a common compact positive spectral interval makes the limiting original deficit nonpositive. Theorem 491.2 forces the limiting state to be $D$.

Consequently $X_n=D^{-1/(2s_n)}\rho_n^{1/s_n}D^{-1/(2s_n)}\to I$, and $\widehat X_n=X_n/\operatorname{Tr}(DX_n)\to I$. These powers are jointly continuous in the positive matrix and the compact real exponent parameter. Non-Gibbs $\rho_n$ give nonscalar $X_n$. Positive homogeneity and the inherited common local theorem therefore give strictly positive deficit for all late members, a contradiction. Finally choose $\delta<\tfrac12\min_i m_i/T$ to ensure faithfulness. This is an existential eigenvalue-radius result over all frames, not a numerical improvement of §489 or a radius in its different root coordinates. $\square$

**Proposition 491.4 (sharp physical coefficient and first failure of this dual).** The coefficient $\alpha_s$ is sharp on the orbit for every exponent in Theorem 491.2. For the displayed five-row certificate, $v\le v_*$ is exactly its connected nonnegative residual range in the physical domain $4\sqrt2\le v<9$. Failure beyond this range is not a negative physical deficit.

**Proof.** Keep the warm Gibbs basis and rotate the cold basis by $\phi_\theta=\cos\theta|1\rangle+\sin\theta|0\rangle$, $\chi_\theta=-\sin\theta|1\rangle+\cos\theta|0\rangle$, with $z=\sin^2\theta$. Then $W_{10}=W_{32}=1$, $C_{ii}=z(1-z)$, $C_{20}=C_{31}=(1-z)^2$, $C_{02}=C_{13}=z^2$, and direct substitution gives

$$
\Delta_s(\rho_\theta)=g\frac{Z_0(4097-Z_0)}{4097^2}z^2,\qquad
D(\rho_\theta\|D)=B\frac{4095}{4097}z.
\tag{491.17}
$$

For finite $s>1$, $1<t<4096$, so $128\le Z_0<4097$ and the quartic coefficient is positive. The energy divided by relative entropy tends to $\alpha_s$ as $z\downarrow0$. Any larger coefficient fails on this same orbit. This is the inherited cold quartic sharpness mechanism, evaluated on the present exponent family.

The first residual to fail leaving $v\le v_*$ is exactly $S^c_{30}=(9-v)U(v)/2396745$, negative for every $v>v_*$. All other signs remain positive near the boundary; in particular $d_4>0$ through $v=38/5$. At $a=5/4$, $s=3\log2/\log(5/4)$ with the same actual fields, one has $v=153/20$, $U(v)=-281997/8000$, and $S^c_{30}=-845991/42608800000<0$. All other scalar sign tests still pass there. The physical cold-flip state instead has $\Delta_s/g=103953410791301439/429706470400000000>0$. This invalidates this nonnegative decomposition outside its range; it does not refute Wu's inequality or identify a boundary of physical truth. $\square$

### 491.4. Antecedents, original quantifiers, exact artifacts and actual scope

The external source is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1. The supplied primary HTML and excerpts are retained with their exact source hashes in the [source evidence](../../../../replay/wu-real-exponent-491/source-evidence.json). Wu's Remark 3.15 requires (3.54) for every finite signed-spin system, every sign choice, every real $1<s<\infty$, every positive invertible observable, and actual odds $1\le\mu_j^4\le e^\beta$. Here the two actual odds are $8,4096$, with the actual cap $\beta=\log4096$; there is no relaxation of the original entropy or coefficient. Wu already proves the crossing norm range $p\le2\le r$, sharp $s=2$ and the tracial case. Those inherited results are not new conclusions here.

The inputs are §490's universal signed complex polar row, capacities and five-row architecture; all-real (15.2) and Theorem 15.1 for the physical degree-generator transport and the uniform local theorem; and the original coefficient and physical normalization. The Pro direct proof contribution belongs to §490 at its original cubic point. No Pro/sshx review of the present real exponent extension occurred. The author supplied the analytic centered real power lemma, fixed-field Laurent reduction, invariant $v$, root interval and residual obstruction. The publication auditor independently checked the entire analytic proof, exact original source normalization, endpoints, complex equality and spectral compactness transfer, reproduced the author replay byte for byte, and rederived the uncentered functional using exact complex matrix arithmetic.

This is classified as `repo-derived`. Theorem 491.2 overlaps §490's cubic slice, the inherited conjugate slice $s=3/2$, Wu's $s=2$ theorem, and existing local exponent sectors. VIII.459.6 and main `WuConjugateExponentEnergy` already supply fixed-density conjugate transport; the replay's $a\mapsto8/a$ identity is a check, not a new conjugacy theorem. The all-real repeated-middle/two-level results do not have these four distinct eigenvalues, and `WuAlignedRealPowerOrbit` has restricted frame data. The author recorded targeted Theory, main-library and Mathlib overlap searches at their explicit pins; these are not an exhaustive literature or library priority claim. Main repository modules were read only, and no Lean was invoked.

From the repository root, with assertions enabled, run:

```sh
python3 -B replay/wu-real-exponent-491/check_exact.py
python3 -B replay/wu-real-exponent-491/independent_check.py
```

The first uses only Python's standard library and checks Laurent identities, all 32 residual formulas, signed CAR, rational strict margins, the algebraic root bracket, interval inclusion, conjugate symmetry, the cubic anchor and the exact negative residual. Its stdout reproduces the supplied `exact-output.json` byte for byte. The second requires SymPy and imports no author checker; it checks 156 exact matrix cases on 26 complex frames at six rational root anchors, including all permutation frames, a dense complex Householder frame and a complex cold rotation. It separately computes the original signed Lindblad contraction, original entropy, directed costs, dual and sharpness expressions; exact Sturm counting confirms the unique positive root. These finite cases support the universal written sign and geometry proofs; they do not replace them. Exact versions, hashes, commands, passing outputs and audit attribution are in the manifest. Natural generated CAS paragraph separators are part of their hashed source bytes and are preserved.

The new scope is the entire complex orbit of the fixed physical four-eigenvalue Gibbs spectrum on the stated real exponent band, plus an existential all-frame spectral tube by an explicitly inherited local theorem. General spectra outside the tube, all fields, all real exponents, all mode counts and signs, and Conjecture 3.14's unrestricted norm/time equivalence remain outstanding. The spectral family need not be invariant under the semigroup, so the result does not establish its global $p$-to-$r$ operator norm. No Lean/kernel verification, frozen acceptance, new Pro consensus or physical counterexample is asserted.

## 追加锚（本行以下为增补区）

## 492. Sharper common-frame polar transport and an extended fixed-field Wu orbit interval

This append uses the fixed read-only Theory pin [`354387b7e9f2f994d6df26a5a2bc07b94e7ed625`](https://github.com/the-omega-institute/trureturing-source-theories/commit/354387b7e9f2f994d6df26a5a2bc07b94e7ed625), including the published §491 from [Theory PR #1181](https://github.com/the-omega-institute/trureturing-source-theories/pull/1181). It enlarges that theorem's sufficient exponent interval on the same physical Gibbs orbit. Earlier text, atom identities and dispositions remain unchanged; in particular Proposition 491.4 describes the boundary of its own older five-row decomposition. The [extension proof](../../../../replay/wu-polar-492/proof.txt), [existing independent audit](../../../../replay/wu-polar-492/audit.txt), [exact evidence](../../../../replay/wu-polar-492/audit_replay.json) and [provenance](../../../../replay/wu-polar-492/provenance.json) retain their roles. The existing §491 registration is request [#1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256), as extracted from its delivered receipt.

### 492.1. Two-plane polar alignment for the actual signed jumps

Use the reference basis $(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$, target index first, and the same actual signed jumps

$$
J_w=E_{10}+E_{32},\qquad J_c=-E_{20}+E_{31},\qquad
W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2,\quad
C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2.
\tag{492.1}
$$

The frame $\Psi=(\psi_0,\psi_1,\psi_2,\psi_3)$ is an arbitrary complex orthonormal basis. All capacities and balances from Lemma 490.1 apply unchanged.

**Lemma 492.1 (sharper universal common-frame polar row).** Every such complex frame satisfies

$$
\left|\sqrt{C_{21}}-\sqrt{C_{30}}\right|^2\le9(1-W_{10}),\qquad
19W_{10}+C_{21}-\frac{19}{10}C_{30}\le19.
\tag{492.2}
$$

**Proof.** Put $w=W_{10}$ and let $H$ be the warm-full two-plane. If $w=0$, both cold amplitudes lie in $[0,1]$, so the first inequality follows. Suppose $w>0$, set $a_0=\|P_H\psi_0\|^2>0$, and form $\theta_0=P_H\psi_0/\sqrt{a_0}$, $\theta_1=J_w\theta_0$. They are orthonormal. Their overlaps with $\psi_0,\psi_1$ have absolute values $\sqrt{a_0}$ and $\sqrt{w/a_0}$. A column phase makes the latter overlap nonnegative without changing transition probabilities or any subspace.

Let $P=\operatorname{span}(\psi_0,\psi_1)$ and $P_0=\operatorname{span}(\theta_0,\theta_1)$. If $s_1,s_2$ are the singular values of their basis-overlap matrix, its nuclear norm dominates its absolute trace. Hence

$$
s_1+s_2\ge\sqrt{a_0}+\sqrt{w/a_0}\ge2w^{1/4}.
\tag{492.3}
$$

The complementary two-planes $Q=P^\perp$, $Q_0=P_0^\perp$ have the same overlap singular values. Indeed, in the $2\times2$ block decomposition of the $4\times4$ unitary basis change, if $B$ is the upper-right block, the two diagonal block singular-value squares are the spectra of $I-BB^*$ and $I-B^*B$. These spectra coincide.

Choose polar alignments independently within $P_0$ and $Q_0$, including unitary extensions when a singular value vanishes. This produces an ideal orthonormal frame $\Theta'$ satisfying

$$
\sum_{i=0}^3\|\psi_i-\theta_i'\|^2
=4(2-s_1-s_2)\le8(1-w^{1/4}).
\tag{492.4}
$$

Before these rotations, $P_0=\mathbb C_w^2\otimes\varphi$ and $Q_0=\mathbb C_w^2\otimes\xi$ for an orthonormal cold pair $(\varphi,\xi)$. The actual signed compression $Q_0J_cP_0$ has matrix $b\operatorname{diag}(-1,1)$, where $b=\langle\xi,e\varphi\rangle$. Independent basis rotations on its two sides preserve the property of being a scalar multiple of a $2\times2$ unitary. The two opposite off-diagonal magnitudes of any such matrix agree. Therefore the ideal amplitudes corresponding to $21$ and $30$ have the same modulus. Since $\|J_c\|=1$, subtracting each actual amplitude from its ideal counterpart yields

$$
\left|\sqrt{C_{21}}-\sqrt{C_{30}}\right|
\le\sum_i\|\psi_i-\theta_i'\|.
\tag{492.5}
$$

Its square is at most $32(1-w^{1/4})$ by Cauchy--Schwarz, and also at most one by contraction. For $w\le8/9$ the latter bound implies (492.2). For $8/9<w<1$, every one of $w^{1/4},w^{1/2},w^{3/4}$ is at least $w>8/9$, so

$$
\frac{1-w^{1/4}}{1-w}
=\frac1{1+w^{1/4}+w^{1/2}+w^{3/4}}\le\frac3{11},\qquad
\frac{96}{11}<9.
\tag{492.6}
$$

For $w=1$, (492.4) makes all column errors zero, giving the same conclusion directly. Finally write $\sqrt{C_{21}}\le\sqrt{C_{30}}+3\sqrt{1-w}$ and use $2xy\le(9/10)x^2+(10/9)y^2$ with $x=\sqrt{C_{30}}$, $y=3\sqrt{1-w}$. This gives $C_{21}\le(19/10)C_{30}+19(1-w)$, the second inequality. All steps allow arbitrary complex phases. $\square$

### 492.2. Exact closed exponent interval and positive residual margins

Keep the actual fields $(b,B)=(3\log2,12\log2)$, actual odds $(8,4096)$, cap $B$, density $D=\operatorname{diag}(32768,4096,8,1)/36873$, and $T=36873/4096$. For $s>1$ put $s'=s/(s-1)$, $g=ss'/2$, $a=2^{3/s}$, $v=a+8/a$, $x=(a,1,a^{-3},a^{-4})$. The masses $x_i^s=(8,1,1/512,1/4096)$ are fixed. Define

$$
\begin{gathered}
\widehat a_-=(79-\sqrt{3041})/20,\qquad
\widehat a_+=(79+\sqrt{3041})/20,\\
\widehat s_-=\frac{\log8}{\log\widehat a_+},\qquad
\widehat s_+=\frac{\log8}{\log\widehat a_-},\\
\mu=\frac{10049677}{14749200000},\qquad
\eta=\frac\mu{4096}=\frac{10049677}{60412723200000},\\
\nu=\frac{1837}{2048500000},\qquad
\gamma=\frac{3969}{16388}.
\tag{492.7}
\end{gathered}
$$

Here $1<\widehat a_-<\sqrt8<\widehat a_+<8$ and $\widehat a_-\widehat a_+=8$. Consequently $v\le79/10$ is exactly $\widehat s_-\le s\le\widehat s_+$ in the physical domain. The exact exponent endpoints are those in (492.7); their decimal values, approximately $1.092607916550824$ and $11.79821290927319$, are orientation only.

**Theorem 492.2 (extended physical Gibbs orbit with Gibbs-only equality).** For every real $s\in[\widehat s_-,\widehat s_+]$ and every complex frame, let $\rho_\Psi=T^{-1}\sum_i m_i|\psi_i\rangle\langle\psi_i|$. With the original density-normalized Wu deficit $\Delta_s$ of (491.2),

$$
T\Delta_s(\rho_\Psi)\ge
g\{\mu(1-W_{10})+\eta(1-W_{32})+\nu C_{30}+\gamma C_{02}\}\ge0.
\tag{492.8}
$$

Zero deficit holds precisely at $\rho_\Psi=D$. Thus the original signed Wu (3.54) holds for every positive invertible physical observable $X$ whose normalized powered Gibbs sandwich has this fixed spectrum, with equality precisely at $X=cI$, $c>0$. The actual fields, jumps, factor-two rates, coefficient and both entropy subtractions are those of §491; none depends on a change of physical fields with $s$.

**Proof.** Use the exact centered objective $\Phi=T\Delta_s/g$, matrices $R^w,R^c$, and coefficients $A,p,h,u_0$ from (491.6), (491.9) and (491.12). Lemma 491.1 proves their full sign pattern for every finite $s>1$. Replace only the older polar row in (491.16) by Lemma 492.1, retaining its multiplier $h>0$. The new reserves and cold residual are

$$
\begin{gathered}
d_4'=A-p-19h,\qquad d_5=(A-p)/4096,\qquad
S^c_{30}=u_0-\frac{19}{10}h,\\
H(v)=v^3+9v^2+49v-144,\qquad
J(v)=73v^3+72v^2-1688v-1152,\\
B_4(v)=\frac{4097}{8}(1755-H(v))-8J(v)-19H(v),\qquad
B_{30}(v)=1170-\frac9{10}H(v),\\
d_4'=\frac{9-v}{2396745}B_4(v),\qquad
u_0-\frac{19}{10}h=\frac{9-v}{2396745}B_{30}(v).
\tag{492.9}
\end{gathered}
$$

These are Laurent identities inherited from the exact physical coefficients, not rounded fits. On $[4\sqrt2,79/10]$, both $H,J$ increase: $H'>0$, and $J'(28/5)>0$, $J''>0$ with $28/5<4\sqrt2$. Thus $B_4,B_{30}$ decrease. Explicitly

$$
\begin{gathered}
8B_4(v)=7875819-100169v-42849v^2-8921v^3,\\
B_4(79/10)=\frac{11876891}{8000}>0,\qquad
B_{30}(79/10)=\frac{19539}{10000}>0.
\tag{492.10}
\end{gathered}
$$

The positive factor $9-v$ also decreases, so evaluation at this endpoint gives $d_4'\ge\mu$ and $u_0-(19/10)h\ge\nu$. Moreover $d_5=(d_4'+19h)/4096\ge\eta>0$. For the retained reverse cold residual, (491.12) gives $R^c_{02}=Z_0(4097-Z_0)/2097664$ with $Z_0=v^4-32v^2+128$. It increases from $128$ to $20258881/10000<3969$ on this interval. The identity

$$
Z_0(4097-Z_0)-128\cdot3969=(Z_0-128)(3969-Z_0)\ge0
\tag{492.11}
$$

therefore proves $R^c_{02}\ge\gamma>0$.

The full new dual identity is

$$
\begin{aligned}
\Phi={}&\sum_{ij}S^w_{ij}W_{ij}+\sum_{ij}S^c_{ij}C_{ij}
+p(1-W_{10}-C_{10})+\frac p{4096}(1-W_{32}-C_{32})\\
&+h\left(19-19W_{10}-C_{21}+\frac{19}{10}C_{30}\right)
+d_4'(1-W_{10})+d_5(1-W_{32}).
\tag{492.12}
\end{aligned}
$$

Here $S^w_{10}=S^w_{32}=0$, $S^c_{10}=S^c_{21}=S^c_{32}=0$, $S^c_{30}=u_0-(19/10)h$, and every other entry equals its corresponding $R$ entry. Every residual is nonnegative by the inherited sign lemma and (492.9). The constant cancels exactly because $p+19h+d_4'=A$ and $p/4096+d_5=A/4096$. Every displayed slack is nonnegative by the same physical capacities and Lemma 492.1. Retaining four strictly weighted terms proves (492.8), including both closed exponent endpoints.

If the original deficit vanishes, (492.8) forces $W_{10}=W_{32}=1$, $C_{02}=0$. Contraction equality supplies, up to column phases, $\psi_0=|1\rangle\otimes\varphi$, $\psi_1=|0\rangle\otimes\varphi$, $\psi_2=|1\rangle\otimes\xi$, $\psi_3=|0\rangle\otimes\xi$, with $(\varphi,\xi)$ a complex orthonormal cold basis. For $\varphi=\alpha_0|1\rangle+\beta_0|0\rangle$, the actual signed cold jump gives $C_{02}=|\beta_0|^4$. Hence $\varphi$ is cold-full and $\xi$ cold-empty; the assigned distinct masses give exactly $D$. The Gibbs state has zero original deficit. Finally $Y^s/S=D$ with $Y=D^{1/(2s)}XD^{1/(2s)}$ is equivalent to $X=S^{1/s}I$. This proves the positive scalar equality ray. $\square$

### 492.3. Updated quantitative stability on the larger interval

Let $P_w$ be the physical warm-full projector and $\pi_w(\rho)=P_w\rho P_w+(I-P_w)\rho(I-P_w)$. The following constants are conservative and justified uniformly on the new interval.

**Corollary 492.3 (coherence and Gibbs-distance margins).** Under Theorem 492.2's hypotheses,

$$
\Delta_s(\rho)\ge\frac{g\eta}{2T}\|\rho-\pi_w(\rho)\|_{\rm HS}^2,\qquad
\Delta_s(\rho)\ge\frac{g\eta}{1100000T}\|\rho-D\|_{\rm HS}^4.
\tag{492.13}
$$

**Proof.** Set $\varepsilon=(1-W_{10})+(1-W_{32})$. Since $\mu\ge\eta$, (492.8) gives $T\Delta_s/g\ge\eta\varepsilon+\gamma C_{02}$. The geometry of §490.3 uses only a common frame, the physical jumps, and trace-one Gibbs masses; it is independent of the exponent. Its warm spectral-projector argument gives $\|\rho-\pi_w(\rho)\|_{\rm HS}^2\le2\varepsilon$, proving the first bound.

For clarity, the same product-frame construction (490.24) gives an ideal frame within $8\sqrt\varepsilon$ of $\Psi$. Let $\rho_*$ be its assigned-mass state, and let $p_0$ be its cold-full line's cold-empty probability. The cold amplitude comparison and unitary conjugation estimates (490.25) give $p_0^2\le2C_{02}+288\varepsilon$, $\|\rho-\rho_*\|_{\rm HS}\le16\sqrt\varepsilon$, and $\|\rho_*-D\|_{\rm HS}\le\sqrt{2p_0}$. Using $\varepsilon\le2$ yields

$$
\|\rho-D\|_{\rm HS}^4\le1057792\varepsilon+64C_{02}
\le1100000\varepsilon+64C_{02}.
\tag{492.14}
$$

The exact constants satisfy $\eta/1100000<\gamma/64$. Multiplying (492.14) by $\eta/1100000$ and applying the retained dual terms proves the second bound. This uses revised margins; the larger interval is not assigned the stronger earlier transition coefficients in (491.11). $\square$

### 492.4. Antecedents, exact checks and scope

The original signed-spin model, physical entropy, optimal coefficient, one-mode result, sharp $s=2$ and tracial cases, and Conjecture 3.14 are Jinsong Wu's, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), especially (2.2), (2.4), (3.54), (3.55) and Remark 3.15. Their original primary-source evidence remains linked in §491.4. The actual two-mode signed generator and its signed-Wick transport are unchanged; all-real (15.2) retains credit for that identification.

The Pro direct answer preserved in §490.5 supplied the original cubic-point polar comparison, directed capacities and five-row architecture. The §490 Codex author supplied its moving-field proof and Gibbs equality; its publication writer supplied the quantitative geometric transfer in §490.3. The §491 author supplied the centered real-power sign lemma, fixed-field Laurent reduction, $v$ invariant and earlier interval, with its independent physical-normalization audit. The earlier local and quartic antecedents listed there, including VI.403.1, VI.404.1/408.1, VI.406.1, all-real Theorem 15.1, VII.454.2 and VIII.459.6, retain credit. Conjugacy and cold-quartic sharpness are inherited mechanisms, not new results of this append.

The supplied extension author sharpened the common-frame alignment estimate and row and obtained $v\le79/10$. A separate existing reviewer checked the complex two-plane argument, physical signed jumps, exact dual and equality, and supplied the independent [audit replay](../../../../replay/wu-polar-492/audit_replay.py) and its original JSON. The present publication owner audited these arguments against the fixed pin, reproduced all 87 exact checks with byte-identical JSON, and independently checked the new rational margins and stability transfer. No new Pro/sshx review occurred. This work is classified as `repo-derived`, with no exhaustive external-priority claim.

With Python 3, SymPy and mpmath installed, assertions enabled, run from the repository root:

```sh
python3 -B replay/wu-polar-492/audit_replay.py
python3 -B replay/wu-polar-492/margin_check.py
```

The first imports no author proof code. It verifies 87 exact identities, all residual entries, signed CAR and Wick transport, the exact endpoints, and the original uncentered matrix deficit on a dense genuinely complex Householder frame at $a=6/5$ and its conjugate $20/3$. Here $v=118/15>v_*$, the old cold residual is negative, and the actual original hyperbolic deficit is approximately $0.64297523629668>0$. This is evidence inside the extended theorem, not a physical counterexample. The second uses only the standard library and verifies the revised exact positive margins, endpoint polynomial data and stability constants. Finite checks support the universal written proof; they do not replace the complex geometry or continuum sign argument. Exact inputs, versions and hashes are in the manifest; earlier replay bundles and primary-source downloads are referenced rather than duplicated.

The sufficient endpoint $79/10$ is conservative. The audit also brackets a later failure of this new warm reserve between $79/10$ and $1581/200$; this append claims neither a maximal dual interval nor a physical truth boundary. It proves the original inequality only on the fixed faithful four-eigenvalue Gibbs orbit, for all complex frames and the stated exact exponent interval. Arbitrary input spectra, other physical fields, modes, signs, the unrestricted conjecture and global norm/time equivalence remain outside this result. No new spectral-tube radius, Lean/kernel verification, frozen status or completion of the formalization request is asserted.

## 追加锚（本行以下为增补区）

## 493. A noncompact physical-field sector for every finite Wu exponent

This append audits the supplied [complete proof](../../../../replay/wu-noncompact-field-493/proof.txt) at the fixed read-only Theory pin `334b046c5e1e16858903e8624921d4f1c949d094`. It uses the complex-frame geometry of §492 and the physical real-power reduction of §491, but changes the allowed physical fields. Earlier manuscript bytes, claim identities and dispositions are preserved. The [independent audit](../../../../replay/wu-noncompact-field-493/independent-audit.txt) and [source attribution](../../../../replay/wu-noncompact-field-493/provenance.json) specify the evidence and inherited contributions. Registration remains on the actual existing request [#1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256).

### 493.1. Actual fields, signed generator and exact entropy

For a finite real $s>1$, put $s'=s/(s-1)$ and $q=\max(s,s')\ge2$. Choose finite physical fields satisfying

$$
0<b\le\log4,\qquad r=e^{b/q},\qquad R=e^{B/q},\qquad
R\ge\frac{256q}{r-1}.
\tag{493.1}
$$

The actual odds are $M=e^b=r^q$ and $N=e^B=R^q$; the actual common cap is $B$. In particular $B>b>0$. Set $\delta=r-1$, $x=(r,1,r/R,1/R)$, $m_i=x_i^q$, and

$$
\begin{gathered}
T=(M+1)(1+1/N),\qquad D=\operatorname{diag}(M,1,M/N,1/N)/T,\\
J_w=E_{10}+E_{32},\qquad J_c=-E_{20}+E_{31},\qquad
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\\
L=\frac{2K_{J_w}+2M K_{J_w^*}}{1+M}
  +\frac{2K_{J_c}+2N K_{J_c^*}}{1+N}.
\tag{493.2}
\end{gathered}
$$

The warm-first reference order is $(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$ and transition indices are target first. For any complex orthonormal frame with columns $\psi_i$, write

$$
\rho=\frac1T\sum_i m_i|\psi_i\rangle\langle\psi_i|,\qquad
W_{ij}=|\langle\psi_i,J_w\psi_j\rangle|^2,\qquad
C_{ij}=|\langle\psi_i,J_c\psi_j\rangle|^2.
\tag{493.3}
$$

For any actual exponent $p>1$, let $p'=p/(p-1)$, $g_p=pp'/2$, $G_p=D^{1/(2p)}$, $Y=G_pXG_p$ and $S=\operatorname{Tr}Y^p$. Use the original homogeneous functional

$$
\begin{aligned}
\Delta_{\mathrm{hom},p}(X)
={}&\frac{pp'}4\operatorname{Tr}(Y^{p-1}G_pL(X)G_p)\\
&-\alpha_p(B)\{\operatorname{Tr}(Y^p\log Y^p)-S\log S-\operatorname{Tr}(Y^p\log D)\},\\
\alpha_p(B)={}&\frac{pp'\sinh(B/(2p))\sinh(B/(2p'))}{B\sinh(B/2)}.
\tag{493.4}
\end{aligned}
$$

Define $\Delta_p(\rho)$ by taking $X=G_p^{-1}\rho^{1/p}G_p^{-1}$, so $S=1$. Positive homogeneity gives $\Delta_{\mathrm{hom},p}(X)=S\Delta_p(Y^p/S)$. This is exactly Wu v1 (2.1), (2.2), (2.4), (3.54) and (3.55), with both entropy subtractions and the factor-two rates. In standard order $00,01,10,11$, $C_{\mathrm{Wick}}=\operatorname{diag}(1,1,1,-1)$ commutes with $D$ and transports (493.2) to Wu's signed-Wick degree generator by all-real (15.2). In the reference order it is $\operatorname{diag}(-1,1,1,1)$. This transports the entire complex orbit, the deficit and the scalar equality ray. The independent replay verifies the degree action on all sixteen ordered signed-Wick basis words at symbolic actual odds $M,N$, in addition to checking the literal matrix functional below.

At exponent $q$, define the directed energy cell, entropy coefficients, and centered costs by

$$
\begin{gathered}
E_u(a,d)=\frac{(ua-d)((ua)^{q-1}-d^{q-1})}{1+u^q},\qquad
\phi_q(u)=\frac{(u-1)(u^{q-1}-1)}{u^q-1},\\
f_c=\alpha_q(B)B/g_q=\phi_q(R),\qquad
f_w=f_c\frac{\log r}{\log R},\\
G^w_{ij}=E_r(x_i,x_j)-f_wm_i,\quad
G^c_{ij}=E_R(x_i,x_j)-f_cm_i,\quad
y_i^a=G^a_{ii}/2,\quad
R^a_{ij}=G^a_{ij}-y_i^a-y_j^a\quad(a=w,c).
\tag{493.5}
\end{gathered}
$$

The letter $d$ in $E_u(a,d)$ is a scalar root, unrelated to the density $D$. The modular relation $G_qJG_q^{-1}=u^{-1/2}J$ gives the expansion

$$
E_u(a,d)=\frac{u^qa^q+d^q-u^{q-1}a^{q-1}d-uad^{q-1}}{1+u^q},
\tag{493.6}
$$

including the factor $pp'/4$ in (493.4). There is no entropy approximation: $\rho$ and $D$ have identical spectra, so their spectral logarithm traces agree, while $\log D=(b-\log T)I-bJ_wJ_w^*-BJ_cJ_c^*$. Thus the actual relative entropy is

$$
D(\rho\|D)=b\operatorname{Tr}[(\rho-D)J_wJ_w^*]
             +B\operatorname{Tr}[(\rho-D)J_cJ_c^*].
\tag{493.7}
$$

The reference empty occupations are $(0,1,0,1)$ and $(0,0,1,1)$. Consequently

$$
\Phi:=T\Delta_q(\rho)/g_q
=K+\sum_{ij}G^w_{ij}W_{ij}+\sum_{ij}G^c_{ij}C_{ij},\qquad
K=f_w(1+1/N)+f_c(M+1)/N.
\tag{493.8}
$$

The CAR balances $\sum_j(V_{ij}+V_{ji})=1$ for $V=W,C$, counting a loop twice, make the centering contribution exactly $\sum_i y_i^a$. In particular every diagonal centered cost vanishes.

### 493.2. Continuum signs, adaptive matching and strict reserves

**Lemma 493.1 (noncompact real-power signs and reserves).** Under (493.1), the only negative warm centered costs are $R^w_{10},R^w_{32}$. The cold negative costs are exactly $R^c_{10},R^c_{21},R^c_{32}$; its off-diagonal zeros are $R^c_{20},R^c_{31}$. Every remaining off-diagonal cost is strictly positive. Set

$$
\begin{gathered}
A=-R^w_{10},\quad p=-R^c_{10},\quad h=-R^c_{21},\quad \nu=R^c_{30},\quad
\kappa=9r/\delta,\\
d_4=A-p-\kappa h,\qquad d_5=(A-p)/N.
\end{gathered}
$$

Then $R^w_{32}=-A/N$, $R^c_{32}=-p/N$, and

$$
\begin{gathered}
A>\delta^2/6,\qquad 0<p\le5\delta^2/64,\qquad
0<h\le5q\delta/R^q,\qquad \kappa h\le45\delta^2/65536,\\
d_4>\frac{17273}{196608}\delta^2>\frac{\delta^2}{16},\qquad
d_5>\frac{17\delta^2}{192N}>\frac{\delta^2}{16N},\qquad
\nu-rh>0.
\tag{493.9}
\end{gathered}
$$

**Proof.** For one mode let $\gamma=(1+u^q)^{-1}$ and $f$ be its entropy coefficient. Its homogeneous centered cost at roots $(a,d)$ is $d^q F(a/d)$, where

$$
\begin{gathered}
F(z)=A_0z^q-\gamma u^{q-1}z^{q-1}-\gamma uz+B_0,\\
A_0=\{\gamma(u^q-1+u^{q-1}+u)-f\}/2,\qquad
B_0=\{\gamma(1-u^q+u^{q-1}+u)+f\}/2.
\tag{493.10}
\end{gathered}
$$

At $f=\phi_q(u)$, write $Q=u^{q-1}$. Direct algebra gives

$$
A_0=\frac{\gamma uQ(u+Q-2)}{uQ-1}>0,\qquad
B_0=\frac{\gamma(2uQ-u-Q)}{uQ-1}>0,\qquad
F(1)=F(1/u)=0.
\tag{493.11}
$$

For any $A_0>0$ and $q\ge2$, $F'(z)/z^{q-2}$ is strictly increasing with derivative $qA_0+(q-2)\gamma uz^{1-q}>0$ and negative and positive limiting signs. Thus $F$ has exactly one critical point, a strict minimum. At the thermal coefficient its signs are precisely those of $(z-1)(uz-1)$. This is the inherited generic argument of Lemma 491.1, now applied at different fields. Since $R>r>1$, the spectral ratios in (493.5) give exactly the stated cold signs and homogeneity gives $R^c_{32}=-p/N$.

For cold $u=R$, let $k=A_0/N$ and $\gamma=1/(1+N)$. The root $F(1/R)=0$ implies $B_0=2\gamma-k$. Substitution at the actual ratios yields

$$
\begin{aligned}
h&=\gamma(r+r^{q-1}-2)-k(r^q-1),\\
\nu&=k+(2\gamma-k)r^q-\gamma(r+r^{q-1}),\\
\nu-rh&=(r-1)\{\gamma(r^{q-1}-r)+k(r^q-1)\}>0.
\tag{493.12}
\end{aligned}
$$

The first summand in braces is nonnegative because $q\ge2$, and the second is strictly positive, including $q=2$. The exact matching coefficient is $r$, not the older fixed coefficient $2$ or $19/10$.

From (493.1), $1<r\le2$, $0<\delta\le1$, $M\le4$, $R\ge512>r^2$, and $\log R>6$. For the last assertion, $\log512=9\log2>6$, as follows from the positive atanh series. Since $0<f_c<1$ and $\log r\le\delta$, one has $0<f_w<\delta/6$. The function $\delta(Q-1)/(rQ-1)$ increases in $Q=r^{q-1}\ge r$, with derivative $\delta^2/(rQ-1)^2$. Therefore $\phi_q(r)\ge\delta/(r+1)\ge\delta/3$, and

$$
A=\frac{M-1}{2}(\phi_q(r)-f_w)>\delta^2/6,
\tag{493.13}
$$

using $M\ge r^2$ and $M-1\ge2\delta$. Warm $A_0$ is positive because $f_w<\phi_q(r)$. Also

$$
B_0\ge\frac{1+r-M+M/r}{2(1+M)}\ge\frac1{10}.
$$

Indeed $1+r-M+M/r\ge r+4/r-3\ge1$, since $(r-2)^2\ge0$. Put $\tau=r/R\le1/256$. Since $\gamma_wr^{q-1}<1$, $\gamma_wr\le1$, and $\tau^{q-1}\le\tau$,

$$
F_w(\tau)\ge1/10-2\tau\ge59/640>0.
$$

Here $F_w(1)=0$ and $F_w(1/r)=-A/M<0$. The unique-minimum argument proves $F_w>0$ for $0<z\le\tau$ and $z>1$. The other reversed ratios are $1/R,1/(rR),r/R,1/R$, all at most $\tau$. Thus only $10,32$ are negative for warm; every other off-diagonal warm cost is strictly positive, for real noninteger $q$ as well. Homogeneity gives $R^w_{32}=-A/N$.

It remains to bound the negative cold costs on whole intervals. For the thermal coefficients (493.11), $N\ge2$ and $q\ge2$ give

$$
A_0\le4/R,\qquad \gamma R^{q-1}\le1/R,\qquad
\gamma R\le R^{1-q}.
$$

For example $A_0\le2R^{q-1}/(N-1)\le4/R$. On $[1/r,1]$ these imply $|F'_c(z)|\le5q/R$. Since $F_c(1)=0$,

$$
p=-r^qF_c(1/r)\le5q r^{q-1}\delta/R
\le20q\delta/R\le5\delta^2/64.
\tag{493.14}
$$

On $[1/R,r/R]$, use $r^{q-1},r^{q-2}\le M\le4$ and $R\ge16$ to obtain

$$
|F'_c(z)|\le\frac{16q/R+4(q-1)+1}{R^{q-1}}
\le\frac{5q}{R^{q-1}}.
$$

Since $F_c(1/R)=0$, it follows that $h=-F_c(r/R)\le5q\delta/R^q$. Then $\kappa\le18/\delta$ and (493.1) give

$$
\kappa h\le90q/R^q\le90q/R^2
\le45\delta^2/65536.
\tag{493.15}
$$

Combining (493.13)–(493.15) yields

$$
d_4>\left(\frac16-\frac5{64}-\frac{45}{65536}\right)\delta^2
=\frac{17273}{196608}\delta^2>\frac{\delta^2}{16},\qquad
d_5>\frac{17\delta^2}{192N}>\frac{\delta^2}{16N}.
$$

Every estimate holds on the stated continuum with no upper bound on $q$ or $B$. $\square$

### 493.3. Complete complex Gibbs orbit and the actual exponent

**Theorem 493.2 (noncompact field sector, every finite exponent, Gibbs-only equality).** Let $s>1$ be finite, $q=\max(s,s/(s-1))$, and let the actual fields satisfy (493.1). For every $U\in U(4)$ and $\rho=U\operatorname{diag}(M,1,M/N,1/N)U^*/T$ as in (493.2)–(493.3), the original signed Wu functional satisfies

$$
\frac{T\Delta_s(\rho)}{g_s}
\ge\frac{\delta^2}{16}\left[(1-W_{10})+\frac{1-W_{32}}{N}\right]
 +(\nu-rh)C_{30}+R^c_{02}C_{02}\ge0,
\tag{493.16}
$$

where $h,\nu,R^c_{02}$ are the exact $q$-exponent centered cold costs in (493.5) and Lemma 493.1. Their displayed coefficients are strictly positive. Equality holds exactly when $\rho=D$. Consequently Wu v1 (3.54), with its actual coefficient $\alpha_s(B)$, holds for every positive invertible $X$ whose normalized powered Gibbs sandwich $(G_sXG_s)^s/\operatorname{Tr}(G_sXG_s)^s$ lies on this orbit. The equality ray is exactly $X=cI$, $c>0$. Signed-Wick transport preserves this assertion for the original signed system.

**Proof.** First take the actual exponent $q\ge2$. Lemma 492.1, for these literal signed jumps and every complex frame, gives

$$
|\sqrt{C_{21}}-\sqrt{C_{30}}|^2\le9(1-W_{10}).
$$

Weighted Young with parameter $\delta>0$ therefore gives the adaptive physical row

$$
C_{21}\le(1+\delta)C_{30}+9(1+1/\delta)(1-W_{10})
=rC_{30}+\kappa(1-W_{10}).
\tag{493.17}
$$

This uses the published complex geometry, including its singular polar cases; no real-frame restriction is introduced. The CAR also gives all balances and directed capacities $W_{ij}+C_{ij}\le1$: if $|z|^2+|w|^2=1$ then $A=zJ_w+wJ_c$ satisfies $A^*A+AA^*=I$, hence $\|A\|\le1$. Maximizing a scalar matrix coefficient proves the capacity, including loops.

Define residual matrices by setting $S^w_{10}=S^w_{32}=0$, $S^c_{10}=S^c_{21}=S^c_{32}=0$, $S^c_{30}=\nu-rh$, and retaining all other centered entries. Lemma 493.1 makes every residual entry nonnegative. The exact dual identity is

$$
\begin{aligned}
\Phi={}&\sum_{ij}S^w_{ij}W_{ij}+\sum_{ij}S^c_{ij}C_{ij}\\
&+p(1-W_{10}-C_{10})+(p/N)(1-W_{32}-C_{32})\\
&+h\{\kappa-\kappa W_{10}-C_{21}+rC_{30}\}
 +d_4(1-W_{10})+d_5(1-W_{32}).
\tag{493.18}
\end{aligned}
$$

All variable coefficients follow from the definitions. The constant is exact as well. At the physical Gibbs frame $W_{10}=W_{32}=C_{20}=C_{31}=1$ and other transitions vanish. Its original energy and entropy are zero and $R^c_{20}=R^c_{31}=0$, so (493.8) gives

$$
K+\sum_i(y_i^w+y_i^c)=A(1+1/N)
=p+p/N+\kappa h+d_4+d_5.
$$

Thus neither an entropy error nor a leftover constant is discarded. Every slack in (493.18) is nonnegative. Keeping $d_4,d_5$, $S^c_{30}$ and $S^c_{02}$ and using (493.9) proves (493.16) at $q$.

If the deficit is zero, the strict positive coefficients force $W_{10}=W_{32}=1$ and $C_{02}=0$. Equality in the warm contractions gives, up to column phases,

$$
\psi_0=|1\rangle\otimes\varphi,\quad
\psi_1=|0\rangle\otimes\varphi,\quad
\psi_2=|1\rangle\otimes\xi,\quad
\psi_3=|0\rangle\otimes\xi,\qquad \varphi\perp\xi.
$$

Write $\varphi=\alpha_0|1\rangle+\beta_0|0\rangle$. Two-dimensional unitarity and the actual signed cold jump give $C_{02}=|\beta_0|^4$. Thus $\varphi$ is cold-full, $\xi$ cold-empty, and $\rho=D$. Conversely $D$ gives zero. The powered sandwich equation $Y^s/S=D$ is equivalent to $X=S^{1/s}I$, yielding exactly the positive scalar ray.

Finally keep the SAME density, physical fields and generator while changing the actual exponent $p$ to $p'$. In (493.6) the two cross terms, written using density masses, are

$$
H^{1-1/p}m_i^{1-1/p}m_j^{1/p},\qquad
H^{1/p}m_i^{1/p}m_j^{1-1/p},\qquad H=e^{\text{actual mode field}}.
$$

They exchange under $p\leftrightarrow p'$. The remaining terms, $g_p$, $\alpha_p(B)$, and the true relative entropy are unchanged. Hence $\Delta_p(\rho)=\Delta_{p'}(\rho)$ at fixed $D,\rho,L$. Applying the $q$ proof proves (493.16) for the actual exponent $s$, with its stated equality. This is the inherited conjugate transport of VIII.459.6/§491, checked here at the new fields. $\square$

### 493.4. New sector, evidence, attribution and remaining scope

A concrete four-distinct-level instance is $q=3$, $r=3/2$, $R=(3/2)^{20}$. Here $M=27/8<4$ and $R=3486784401/1048576>1536=256q/(r-1)$. The actual fields are $b=3\log(3/2)$ and $B=60\log(3/2)$, with actual odds $(3/2)^3,(3/2)^{60}$. The theorem covers every complex frame at the actual exponents $s=3$ and $s=3/2$. The $q=2$ boundary instance $r=2,R=512$ is included as a normalization check; Wu's original $s=2$ result already covers that exponent.

The field condition equivalently requires $B\ge q\log[256q/(e^{b/q}-1)]$. For each finite $s>1$ and each fixed $b\in(0,\log4]$ this is a finite, nonempty cold-field ray with no upper cutoff. As $q$ grows, the sufficient lower threshold for $B$ grows. The theorem therefore does not assert that one fixed pair $(b,B)$ works for all exponents by this certificate. In particular it does not close the endpoint-exponent sectors at the earlier fixed fields $(3\log2,12\log2)$, whose warm field exceeds $\log4$. Unlike §§491–492, this is a noncompact field/exponent sector rather than a nearby improvement of their fixed-field scalar cutoff.

Wu retains credit for the signed-spin model, the entropy (including its mass subtraction), original rates, hyperbolic coefficient, established one-mode/$s=2$/tracial cases, and Conjecture 3.14: Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), especially (2.1), (2.2), (2.4), (3.20)–(3.27), (3.54)–(3.55) and Remark 3.15. A fresh read of official v1 HTML matched the already preserved §491 primary-source bytes exactly; the bundle links that evidence rather than duplicating the download.

The Pro direct answer preserved in §490 supplied the original polar comparison, directed capacities and five-row architecture. The §490 author and publication writer supplied its moving-field theorem, equality and geometric stability. The §491 author and auditor supplied the generic real-power signs and exact physical normalization; §492's extension author supplied the sharper complex polar estimate used in (493.17), with its existing independent audit. All-real (15.2), Theorem 15.1, the earlier cold-quartic/local results and VIII.459.6 retain their inherited signed-Wick, local and conjugacy contributions. None is relabeled as a new result here.

The supplied present author derived the adaptive coefficient $r$, exact matching identity (493.12), and uniform estimates on the noncompact field sector. The publication auditor independently checked the continuum inequalities, signs, equality and quantifiers, reproduced the author's 105 exact checks byte for byte, and supplied a separate exact matrix replay importing no author code. That replay checks the original signed-Wick degree generator on all sixteen basis words at symbolic physical odds and the literal signed matrix energy, exact matrix-log entropy, full dual, strict deficits and conjugacy at $s=2,3,3/2,5/2,5/3$ on Gibbs, permuted and genuinely complex frames. The author replay also includes $q=4$. These finite identities support the universal written proof; they are not a continuum sampling proof. No new Pro/sshx review was commissioned or claimed. Classification is `repo-derived`, without an exhaustive external-priority claim.

The fixed-pin overlap audit compared §§490–492, all-real Theorems 4.4, 6.1, 7.1 and 15.1, equal-field and tracial-spectator sectors, and the relevant prior compact faithful-density cold-field statements. Repeated-middle and equal-field hypotheses fail for this four-distinct-level orbit. The tracial spectator is excluded by $b>0$. A local Gibbs neighborhood does not cover every $U$, and a cold-limit result uniform only on a fixed compact faithful-density set does not cover masses $M/N,1/N$ tending to zero. These comparisons delimit the new sector; they do not imply disjointness from every older sufficient subset.

From the repository root, with Python 3, SymPy and assertions enabled, run:

```sh
python3 -B replay/wu-noncompact-field-493/replay.py
python3 -B replay/wu-noncompact-field-493/independent_check.py
```

The [manifest](../../../../replay/wu-noncompact-field-493/provenance.json) records exact bytes, commands and source pins. Arbitrary input spectra outside inherited local tubes, the old fixed-field endpoint sectors, other mode counts and signs, and unrestricted Conjecture 3.14 remain outstanding. An isospectral subset need not be semigroup invariant; no global norm/time theorem follows from this result alone. No original physical counterexample, Lean/kernel verification, frozen status or completion of the formalization request is asserted.

## 追加锚（本行以下为增补区）

## 494. An explicit nonreference input-spectral layer on the noncompact field sector

This append extends §493 beyond the physical reference spectrum, with the physical fields, reference and generator fixed while the input odds vary. The author's [complete proof](../../../../replay/wu-input-spectral-494/proof.txt), [exact replay](../../../../replay/wu-input-spectral-494/replay.py), [original output](../../../../replay/wu-input-spectral-494/replay-output.json) and [primary-source check](../../../../replay/wu-input-spectral-494/primary-source-check.json) are preserved byte for byte. Their immutable Theory input is `013239407c694e15684b9d12a7ef6c59b9e9e998`. Historical statements about read-only work and absent worktrees in that proof describe its authorship stage; this append is its subsequent independent audit and publication. Earlier manuscript and ledger bytes are unchanged.

### 494.1. Original functional and the new input interval

All traces are ordinary, all logarithms natural. Fix a finite real $s>1$, and put $q=\max(s,s/(s-1))\ge2$, $q'=q/(q-1)$ and $g=ss'/2=qq'/2$. Choose finite actual fields satisfying

$$
0<b\le\log4,\qquad r=e^{b/q},\quad\delta=r-1,\qquad
R=e^{B/q}\ge\frac{256q}{\delta},\qquad M=r^q=e^b,\quad N=R^q=e^B.
\tag{494.1}
$$

In the ordered physical basis $(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$ use exactly the signed jumps, factor-two generator and fixed reference of (493.2):

$$
\begin{gathered}
J_w=E_{10}+E_{32},\qquad J_c=-E_{20}+E_{31},\qquad
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\\
L=\frac{2K_{J_w}+2M K_{J_w^*}}{1+M}
 +\frac{2K_{J_c}+2N K_{J_c^*}}{1+N},\qquad
T_D=(M+1)(1+1/N),\quad D=\operatorname{diag}(M,1,M/N,1/N)/T_D.
\end{gathered}
\tag{494.2}
$$

Indices are target first. For every real input parameter and every complex eigenframe set

$$
\begin{gathered}
r-\frac{\delta^2}{256q}\le k\le r,\qquad P=k^q,\qquad
x=(k,1,k/R,1/R),\quad m_i=x_i^q,\quad T=(P+1)(1+1/N),\\
U\in U(4),\qquad \rho=U\operatorname{diag}(m_i)U^*/T,\qquad
W_{ij}=|(U^*J_wU)_{ij}|^2,\quad C_{ij}=|(U^*J_cU)_{ij}|^2,\\
H(k)=\frac{P}{P+1}\log(P/M)+\log\frac{M+1}{P+1}.
\end{gathered}
\tag{494.3}
$$

The last expression is binary relative entropy, strictly positive for $k<r$ and zero exactly at $k=r$. For any actual exponent $p>1$, retain the original functional (493.4), including both entropy subtractions:

$$
\begin{aligned}
G_p&=D^{1/(2p)},\quad Y=G_pXG_p,\quad S=\operatorname{Tr}Y^p,\\
\Delta_{\mathrm{hom},p}(X)
&=\frac{pp'}4\operatorname{Tr}(Y^{p-1}G_pL(X)G_p)
-\alpha_p(B)\{\operatorname{Tr}(Y^p\log Y^p)-S\log S-\operatorname{Tr}(Y^p\log D)\},\\
\alpha_p(B)&=\frac{pp'\sinh(B/(2p))\sinh(B/(2p'))}{B\sinh(B/2)}.
\end{aligned}
\tag{494.4}
$$

Define $\Delta_p(\rho)$ at $X=G_p^{-1}\rho^{1/p}G_p^{-1}$, so $S=1$. For general positive invertible $X$, $\Delta_{\mathrm{hom},p}(X)=S\Delta_p(Y^p/S)$.

Define exact centered costs at exponent $q$ by

$$
\begin{gathered}
\gamma_u=(1+u^q)^{-1},\quad
E_u(a,d)=\frac{(ua-d)((ua)^{q-1}-d^{q-1})}{1+u^q},\quad
\phi_q(u)=\frac{(u-1)(u^{q-1}-1)}{u^q-1},\\
f_c=\phi_q(R),\quad f_w=f_c\frac{\log r}{\log R},\quad a_B=\alpha_q(B)/g=f_c/B,\\
G^w_{ij}=E_r(x_i,x_j)-f_wm_i,\qquad
G^c_{ij}=E_R(x_i,x_j)-f_cm_i,\\
y_i^a=G^a_{ii}/2,\quad R^a_{ij}=G^a_{ij}-y_i^a-y_j^a,\qquad
h=-R^c_{21},\quad\nu=R^c_{30}.
\end{gathered}
\tag{494.5}
$$

**Theorem 494.1 (all-complex nonreference spectral layer, strict scalar payment and sharp original coefficient).** For every finite $s>1$, every actual field pair (494.1), every real $k$ in (494.3), and every $U\in U(4)$, the literal original signed Wu deficit satisfies

$$
\frac{T\Delta_s(\rho)}g
\ge\frac{T H(k)}{3q}
+\frac{\delta^2}{32}\left[(1-W_{10})+\frac{1-W_{32}}N\right]
+(\nu-kh)C_{30}+R^c_{02}C_{02}\ge0.
\tag{494.6}
$$

Here $h$, $\nu-kh$ and $R^c_{02}$ are strictly positive. The deficit is strictly positive whenever $k<r$; equality occurs exactly when $k=r$ and $\rho=D$. In observable coordinates it is exactly $X=cI$, $c>0$. The coefficient $\alpha_s(B)$ in (494.4) is sharp even on this enlarged family. The same assertion holds for Wu's actual signed-Wick degree generator under all-real (15.2), with unchanged norms, coefficient and physical time.

**Proof.** First take exponent $q\ge2$. The modular identity $G_qJG_q^{-1}=u^{-1/2}J$ for the actual mode field gives the conjugated mode operator on $Y_0=T^{1/q}\rho^{1/q}$:

$$
\frac{\{J^*J,Y_0\}+u^q\{JJ^*,Y_0\}
-2uJ^*Y_0J-2u^{q-1}JY_0J^*}{1+u^q}.
$$

Contracting with $Y_0^{q-1}/2$ gives the directed energy cell $E_u(a,d)$ of (494.5), including the original $qq'/4$ factor. The intrinsic spectral logarithm is independent of $U$, whereas

$$
\log D=(b-\log T_D)I-bJ_wJ_w^*-BJ_cJ_c^*.
$$

At $U=I$, the input is the product of $\operatorname{diag}(P,1)/(P+1)$ with the unchanged cold density, so its relative entropy is $H(k)$. With $q_i^a=\sum_j V^a_{ij}$, $V^w=W,V^c=C$, and reference empty occupations $q^{w,0}=(0,1,0,1)$, $q^{c,0}=(0,0,1,1)$, the exact entropy is therefore

$$
D(\rho\|D)=H(k)+\frac bT\sum_i m_i(q_i^w-q_i^{w,0})
+\frac BT\sum_i m_i(q_i^c-q_i^{c,0}).
\tag{494.7}
$$

This keeps the changing mass $T$ and its logarithm. It never replaces $D$ by the input diagonal. Consequently the full affine expression is

$$
\Phi:=T\Delta_q(\rho)/g
=K+\sum_{ij}(G^w_{ij}W_{ij}+G^c_{ij}C_{ij}),\qquad
K=f_w(1+1/N)+f_c(P+1)/N-T a_BH(k).
\tag{494.8}
$$

The signed CAR imply $\sum_j(V^a_{ij}+V^a_{ji})=1$, counting loops twice, so centering adds exactly $\sum_{a,i}y_i^a$ to the constant and makes each centered diagonal zero.

For fixed physical $u,f$, a centered cell at $(a,d)$ equals $d^qF(a/d)$, where

$$
\begin{gathered}
F(z)=A_0z^q-\gamma_u u^{q-1}z^{q-1}-\gamma_u uz+B_0,\\
A_0=\{\gamma_u(u^q-1+u^{q-1}+u)-f\}/2,\quad
B_0=\{\gamma_u(1-u^q+u^{q-1}+u)+f\}/2.
\end{gathered}
\tag{494.9}
$$

At $f=\phi_q(u)$, writing $Q=u^{q-1}$ gives $A_0=\gamma_u uQ(u+Q-2)/(uQ-1)>0$, $B_0=\gamma_u(2uQ-u-Q)/(uQ-1)>0$, and roots $1,1/u$. Whenever $A_0>0$, the derivative of $F'(z)/z^{q-2}$ is $qA_0+(q-2)\gamma_u uz^{1-q}>0$ with negative and positive limiting signs. Thus $F$ has one strict minimum, and at the thermal coefficient its sign is that of $(z-1)(uz-1)$.

The field hypotheses give $1<r\le2$, $0<\delta\le1$, $M\le4$, $R\ge512>r^2$ and $\log R>6$. Hence $0<f_c<1$, $0<f_w<\delta/6$ and $\phi_q(r)\ge\delta/(r+1)\ge\delta/3$. The last inequality follows by monotonicity in $Q=r^{q-1}\ge r$ of $\delta(Q-1)/(rQ-1)$, whose derivative is $\delta^2/(rQ-1)^2$.

For warm coefficients $f=f_w<\phi_q(r)$, one has $A_0>0$ and $B_0\ge1/10$: indeed $1-M+M/r+r\ge r+4/r-3\ge1$ and $2(1+M)\le10$. Also $B_0<2$. With $\tau=r/R\le1/256$, the bounds $\gamma_rr^{q-1}<1$, $\gamma_rr\le1$ imply $F_w(\tau)\ge1/10-2\tau\ge59/640>0$.

Put $A(k)=-R^w_{10}$. At the reference endpoint,

$$
A(r)=\tfrac12(M-1)(\phi_q(r)-f_w)>\delta^2/6.
$$

The physical $A_0,B_0$ stay fixed as the input changes. Explicitly $A(k)=\gamma_rr^{q-1}k+\gamma_rr k^{q-1}-A_0-B_0k^q$, so on $[1,r]$, $|A'(k)|\le1+4(q-1)+8q<12q$. The interval (494.3) therefore gives

$$
A(k)>23\delta^2/192,\qquad k>1,\qquad F_w(1/k)=-A(k)/k^q<0.
\tag{494.10}
$$

The unique-minimum argument, $F_w(1)=0$ and $F_w(\tau)>0$ now show that only warm entries $10,32$ are negative, with $R^w_{32}=-A(k)/N$. Every other off-diagonal warm entry is strictly positive: its ratio is either above $1$ or at most $\tau$. The thermal cold sign rule gives exactly negative entries $10,21,32$, off-diagonal zeros $20,31$, and strict positivity elsewhere.

Let $p=-R^c_{10}$, $\gamma=(1+N)^{-1}$ and $\ell=A_0^c/N>0$. The thermal zero at $1/R$ gives $B_0^c=2\gamma-\ell$, whence

$$
\begin{aligned}
h&=\gamma(k+k^{q-1}-2)-\ell(k^q-1),\\
\nu&=\ell+(2\gamma-\ell)k^q-\gamma(k+k^{q-1}),\\
\nu-kh&=(k-1)\{\gamma(k^{q-1}-k)+\ell(k^q-1)\}>0.
\end{aligned}
\tag{494.11}
$$

This is strict also at $q=2$. Matching uses the input ratio $k$, while the coefficients retain physical $R$. The thermal formulas give $A_0^c\le4/R$, $\gamma R^{q-1}\le1/R$, $\gamma R\le R^{1-q}$. On $[1/k,1]$, $|F_c'|\le5q/R$; on $[1/R,k/R]$, using $k^{q-1},k^{q-2}\le4$ and $R\ge16$, $|F_c'|\le[16q/R+4(q-1)+1]/R^{q-1}\le5q/R^{q-1}$. The two thermal zeros yield

$$
\begin{gathered}
0<p\le5qk^{q-1}(k-1)/R\le20q\delta/R\le5\delta^2/64,\\
0<h\le5q(k-1)/N,\quad R^c_{32}=-p/N,\quad
\kappa=9k/(k-1),\quad \kappa h\le45kq/N\le90q/R^2\le45\delta^2/65536,\\
A(k)-p>\delta^2/24,\quad
d_4:=A(k)-p-\kappa h>\delta^2/32,\quad
d_5:=(A(k)-p)/N>\delta^2/(32N).
\end{gathered}
\tag{494.12}
$$

These estimates have no upper cutoff on $q$ or $B$.

Lemma 492.1 applies to every complex common frame for these exact signed jumps, including singular polar factors. For completeness, if $w=W_{10}>0$ and $a=\|P_H\psi_0\|^2$, the ideal orthonormal pair $\theta_0=P_H\psi_0/\sqrt a$, $\theta_1=J_w\theta_0$ has diagonal overlap moduli $\sqrt a,\sqrt{w/a}$. The overlap singular values satisfy $s_1+s_2\ge2w^{1/4}$. Complementary two-planes have the same overlap singular values, from the equal spectra of $I-BB^*$ and $I-B^*B$ for the square offblock of a unitary. Polar alignment on both planes, extended unitarily in singular cases, gives total squared frame error at most $8(1-w^{1/4})$.

The signed cold compression between the two ideal product planes is a scalar times $\operatorname{diag}(-1,1)$. Independent complex basis rotations make it a scalar times a two-by-two unitary, whose opposite off-diagonal moduli agree. Contraction and Cauchy–Schwarz bound the squared actual modulus difference by $32(1-w^{1/4})$, and separately by $1$. For $w\le8/9$ the latter suffices; otherwise $(1-w^{1/4})/(1-w)\le3/11$ and $96/11<9$. At $w=1$ the error is zero; at $w=0$ contraction suffices. Weighted Young with parameter $k-1>0$ gives

$$
|\sqrt{C_{21}}-\sqrt{C_{30}}|^2\le9(1-W_{10}),\qquad
C_{21}\le k C_{30}+\kappa(1-W_{10}).
\tag{494.13}
$$

For $|z|^2+|v|^2=1$, the signed CAR give $A^*A+AA^*=I$ for $A=zJ_w+vJ_c$. Thus $\|A\|\le1$ and maximization of a scalar matrix element gives $W_{ij}+C_{ij}\le1$, including loops. All balances, capacities and polar rows hold in the same physical frame.

It remains to pay the new scalar entropy. At $U=I$, cold energy vanishes and

$$
\Phi_0/T=E_r(1,k)/(1+P)-a_B H(k).
\tag{494.14}
$$

For $\eta=r-k>0$, the mean-value inequality for $t^{q-1}$ and direct differentiation of the true binary entropy give

$$
\begin{gathered}
\frac{E_r(1,k)}{1+P}\ge\frac{(q-1)k^{q-2}\eta^2}{(1+M)(1+P)},\\
H'(t)=\frac{q^2t^{q-1}\log(t/r)}{(1+t^q)^2},\qquad
0<H(k)\le\frac{q^2r^{q-1}\eta^2}{2k(1+P)^2}.
\end{gathered}
\tag{494.15}
$$

For the entropy bound integrate from $k$ to $r$ and use $\log(r/t)\le(r-t)/k$. Since $q\eta/r\le1/256$, real Bernoulli gives $(k/r)^{q-1}\ge255/256$, $P/M\ge255/256$ and $(1+P)/(1+M)\ge P/M$. The ratio of the two bounds in (494.15) is at least

$$
\frac{2(q-1)}{q^2}(k/r)^{q-1}\frac{1+P}{1+M}
\ge\frac1q(255/256)^2>\frac1{2q}.
$$

As $a_B=f_c/(q\log R)<1/(6q)$, (494.14) proves $\Phi_0\ge T H(k)/(3q)$, strictly for $k<r$. At $k=r$ both sides vanish.

Define $S^w,S^c$ from the centered costs by zeroing $S^w_{10},S^w_{32},S^c_{10},S^c_{21},S^c_{32}$, setting $S^c_{30}=\nu-kh$, and retaining all other entries. Every entry is nonnegative and $S^c_{02}=R^c_{02}>0$. The complete exact dual is

$$
\begin{aligned}
\Phi={}&\Phi_0+\sum_{ij}(S^w_{ij}W_{ij}+S^c_{ij}C_{ij})\\
&+p(1-W_{10}-C_{10})+(p/N)(1-W_{32}-C_{32})\\
&+h\{\kappa(1-W_{10})-C_{21}+kC_{30}\}
+d_4(1-W_{10})+d_5(1-W_{32}).
\end{aligned}
\tag{494.16}
$$

The variable coefficients follow from their definitions. For the constant evaluate (494.8) at $U=I$, where $W_{10}=W_{32}=C_{20}=C_{31}=1$, all other entries vanish and the two forward cold costs are zero. Thus $K+\sum_{a,i}y_i^a=\Phi_0+A(k)(1+1/N)=\Phi_0+p+p/N+\kappa h+d_4+d_5$. In particular no scalar entropy or mass constant is omitted. Keeping the displayed reserves proves (494.6) at $q$.

Zero deficit forces $H(k)=0$, $W_{10}=W_{32}=1$ and $C_{02}=0$. The first gives $k=r$. Equality in the warm contractions yields, up to phases, $\psi_0=|1\rangle\otimes\varphi$, $\psi_1=|0\rangle\otimes\varphi$, $\psi_2=|1\rangle\otimes\xi$, $\psi_3=|0\rangle\otimes\xi$, with $\varphi\perp\xi$. Writing $\varphi=\alpha|1\rangle+\beta|0\rangle$, the literal signed cold jump gives $C_{02}=|\beta|^4$. Hence $\rho=D$. Conversely $D$ gives zero, and $Y^s/S=D$ is equivalent to $X=S^{1/s}I$.

For conjugate exponents keep the same $D,\rho,L$ and actual fields. At arbitrary input masses the mixed directed energy terms are $H_a^{1-1/p}m_i^{1-1/p}m_j^{1/p}$ and $H_a^{1/p}m_i^{1/p}m_j^{1-1/p}$, where $H_a$ is the actual mode odds. They exchange under $p\leftrightarrow p'$. The other terms, $g_p$, $\alpha_p(B)$ and the relative entropy are unchanged, so $\Delta_p(\rho)=\Delta_{p'}(\rho)$. This proves the assertion at the actual $s$, followed by homogeneous transport to $X$.

Finally, at $k=r$, keep the warm Gibbs basis and rotate the cold basis by $\theta$. With $z=\sin^2\theta$ and $Q=R^{q-1}$, direct two-by-two calculation gives

$$
D(\rho_\theta\|D)=\frac{B(N-1)}{N+1}z,\qquad
\Delta_s(\rho_\theta)=g\frac{(R-1)(Q-1)(R+Q)}{(N+1)^2}z^2.
\tag{494.17}
$$

Its positive quartic coefficient proves that energy/entropy tends to $\alpha_s(B)$ as nonzero $z\downarrow0$, so any larger coefficient fails within this same family. In the present reference order $C_{\rm Wick}=\operatorname{diag}(-1,1,1,1)$ commutes with $D$. The identification all-real (15.2) transports $L$ to Wu's signed-Wick degree generator, preserving (494.4), the original sandwiched norms and all complex frames. The replay checks all sixteen signed-Wick words at symbolic actual $M,N$. $\square$

### 494.2. Scope, precedence, independent evidence and remaining questions

For example $q=s=3$ (also actual $s=3/2$), $r=3/2$, $R=(3/2)^{20}$ and $k=4607/3072$ give a nonreference four-distinct-positive-level spectrum. The actual fields stay $b=3\log(3/2)$, $B=60\log(3/2)$ as $k$ varies. For each finite $s>1$ and fixed $b\in(0,\log4]$, the theorem covers the entire finite ray $B\ge q\log[256q/(e^{b/q}-1)]$. It does not assert that one fixed finite pair of fields meets this sufficient bound for every $s$.

The pin-scoped audit compared X.487–493, IX.479–481, VIII.459.6 and all-real §§15–16. X.487 is a loop sector at fixed cubic reference spectrum; X.488 is its fixed full orbit; X.489 is a fixed-field $10^{-15}$ root thickening. X.490 gives a compact moving cubic rectangle and existential spectral tube; X.491–492 give compact exponent bands and inherited compact tubes at fixed actual fields $(3\log2,12\log2)$. X.493 covers the present noncompact fields only at $k=r$. The present explicit interval, entropy identity (494.7), scalar payment (494.15) and full scalar-remainder dual (494.16) are additional input-spectral scope uniform as $B$ grows without bound. All-real Theorem 15.1 has an upper cap and is local in the observable. IX.479–481 allow independent roots but constrain their frames to the two-corner geometry and their cubic field/root boxes. Older fixed compact faithful-density cold-limit statements do not cover low masses tending to zero with $B$. No exhaustive literature-priority or disjointness claim is made; classification is `repo-derived`.

Wu supplies the original signed model, rates, norm, entropy, hyperbolic coefficient and Conjecture 3.14, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), especially (2.1), (2.4), (3.53)–(3.55). Fresh independent official abstract and v1 HTML reads match the supplied primary-source hashes exactly; only v1, submitted 24 October 2026, is listed. The Pro direct answer preserved in §490 supplies the capacity/polar/five-row architecture, its local author the moving-field certificate, §491 real-power centering and normalization, §492 the sharper complex polar row, §493 noncompact estimates and adaptive matching, and VIII.459.6/all-real (15.2) conjugacy and signed-Wick transport. Cold-quartic sharpness is inherited. The supplied author contributes the explicit nonreference interval, derivative reserves, strict scalar entropy payment and full new dual. The publication owner independently audited those arguments and the original source, reproduced all 179 author checks byte for byte, and added [20 independent symbolic checks](../../../../replay/wu-input-spectral-494/independent_check.py), including the sharp coefficient identity, entropy derivative, scalar ratio and arbitrary-mass conjugacy. No new Pro/sshx or additional-agent review occurred. The [audit](../../../../replay/wu-input-spectral-494/independent-audit.txt) records the reasoning and source scope.

With Python 3, SymPy and assertions enabled, run from the repository root:

```sh
python3 -B replay/wu-input-spectral-494/replay.py
python3 -B replay/wu-input-spectral-494/independent_check.py
```

The author replay has 21 fixtures, 12 off-reference, 36 literal exponent/frame cases, rigorous rational log enclosures and symbolic signed-Wick action on all sixteen basis words. These finite identities support the written continuum proof and do not substitute for it. The [manifest](../../../../replay/wu-input-spectral-494/provenance.json) records exact bytes, independent primary-source reads and attribution.

Wu's original norm is $\|X\|_{p,D}=(\operatorname{Tr}|D^{1/(2p)}XD^{1/(2p)}|^p)^{1/p}$ and the original conjectured time condition is $e^{-2t}\le B_p(B)/B_v(B)$, $1<p\le v<\infty$, with $B_p(B)=\sinh((1-1/p)B/2)/\sinh(B/(2p))$. There is no norm, rate or time rescaling. This result proves a sector of sufficient inequality (3.54). Its spectral family is not asserted semigroup invariant, and it does not establish unrestricted Conjecture 3.14 or its global norm/time equivalence. Input spectra outside the stated interval, the equal-maximum transition, other modes/signs and old fixed-field endpoint sectors remain outside this result. No Lean/kernel proof, frozen status, official acceptance or completion of the existing formalization request [#1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) is claimed.

## 追加锚（本行以下为增补区）

## 495. Two independent input factors for the original signed Wu inequality

This append extends §§493–494 at the immutable Theory pin [`2d094fc83ee81b573a4d462a0dea28b780aa6316`](https://github.com/the-omega-institute/trureturing-source-theories/commit/2d094fc83ee81b573a4d462a0dea28b780aa6316). It replaces §494's one-sided warm-only input interval by two independent two-sided input intervals on an explicitly farther cold-field ray. Earlier manuscript bytes, numbering, authorship and atom dispositions remain unchanged. The supplied author's [proof](../../../../replay/wu-two-factor-495/author/proof.txt), [replay](../../../../replay/wu-two-factor-495/author/replay.py), [original output](../../../../replay/wu-two-factor-495/author/replay-output.json) and [provenance](../../../../replay/wu-two-factor-495/author/provenance.json) are preserved byte for byte. The [independent research audit](../../../../replay/wu-two-factor-495/independent-audit.txt), [appendix](../../../../replay/wu-two-factor-495/independent-appendix.txt) and [publication manifest](../../../../replay/wu-two-factor-495/provenance.json) retain their distinct roles. Historical statements about research-only work in those preserved inputs describe their authorship and audit stages; this append is their subsequent publication. Formalization remains within existing request [#1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256).

### 495.1. Fixed physical model and the two-sided spectral rectangle

All traces are ordinary and logarithms natural. Fix a finite real $s>1$, set $s'=s/(s-1)$, $q=\max(s,s')\ge2$, $q'=q/(q-1)$ and $g=ss'/2=qq'/2$. Choose finite actual fields satisfying

$$
0<b\le\log4,\qquad r=e^{b/q},\quad\delta=r-1,\qquad
R=e^{B/q}\ge\frac{2^{20}q}{\delta},\qquad M=r^q=e^b,\quad N=R^q=e^B.
\tag{495.1}
$$

In the reference order $(|11\rangle,|01\rangle,|10\rangle,|00\rangle)$, retain the literal signed jumps and their actual adjoints, target index first:

$$
\begin{gathered}
J_w=E_{10}+E_{32},\qquad J_c=-E_{20}+E_{31},\qquad
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\\
L=\frac{2K_{J_w}+2M K_{J_w^*}}{1+M}
 +\frac{2K_{J_c}+2N K_{J_c^*}}{1+N},\\
T_D=(M+1)(1+1/N),\qquad D=\operatorname{diag}(M,1,M/N,1/N)/T_D.
\end{gathered}
\tag{495.2}
$$

The physical fields, reference, cap $B$ and generator remain fixed while the two real input parameters vary independently in the closed rectangle

$$
\begin{gathered}
|k-r|\le\frac{\delta^2}{1024q},\qquad
|S/R-1|\le\frac1{1024q},\qquad
P=k^q,\quad V=S^q,\quad\epsilon=S/R-1,\\
x=(k,1,k/S,1/S),\quad m_i=x_i^q,\quad T=(P+1)(1+1/V),\\
U\in U(4),\qquad\rho=U\operatorname{diag}(m_i)U^*/T,\\
W_{ij}=|(U^*J_wU)_{ij}|^2,\qquad C_{ij}=|(U^*J_cU)_{ij}|^2,\qquad Z=C_{02}+C_{03},\\
H_u(v)=\frac{v^q}{1+v^q}\log\frac{v^q}{u^q}
 +\log\frac{1+u^q}{1+v^q}.
\end{gathered}
\tag{495.3}
$$

There is no relation between $k$ and $S$. For each actual exponent $p>1$, retain precisely Wu's original homogeneous deficit, with $p'=p/(p-1)$:

$$
\begin{aligned}
G_p&=D^{1/(2p)},\qquad Y=G_pXG_p,\qquad A=\operatorname{Tr}Y^p,\\
\Delta_{\mathrm{hom},p}(X)
&=\frac{pp'}4\operatorname{Tr}(Y^{p-1}G_pL(X)G_p)\\
&\quad-\alpha_p(B)\{\operatorname{Tr}(Y^p\log Y^p)-A\log A-\operatorname{Tr}(Y^p\log D)\},\\
\alpha_p(B)&=\frac{pp'\sinh(B/(2p))\sinh(B/(2p'))}{B\sinh(B/2)},\\
\Delta_p(\rho)&=\Delta_{\mathrm{hom},p}(G_p^{-1}\rho^{1/p}G_p^{-1}).
\end{aligned}
\tag{495.4}
$$

Thus $\Delta_{\mathrm{hom},p}(X)=A\Delta_p(Y^p/A)$, including both entropy subtractions. Define the exact real-power costs

$$
\begin{gathered}
E_u(a,d)=\frac{(ua-d)((ua)^{q-1}-d^{q-1})}{1+u^q},\qquad
\phi_q(u)=\frac{(u-1)(u^{q-1}-1)}{u^q-1},\\
f_c=\phi_q(R),\qquad f_w=f_c\frac{\log r}{\log R},\qquad
a_B=f_c/B=\alpha_q(B)/g,\\
G^w_{ij}=E_r(x_i,x_j)-f_wm_i,\qquad
G^c_{ij}=E_R(x_i,x_j)-f_cm_i,\\
y_i^a=G^a_{ii}/2,\qquad R^a_{ij}=G^a_{ij}-y_i^a-y_j^a\quad(a=w,c),\\
\lambda=R/S,\qquad \gamma=(1+N)^{-1},\qquad
A_c=\frac{\gamma N(R+R^{q-1}-2)}{N-1},\\
\mu=(k-1)\left\{\frac{A_c}{V}(P-1)+\gamma\lambda(k^{q-1}-k)\right\}>0.
\end{gathered}
\tag{495.5}
$$

**Theorem 495.1 (independent two-sided input factors, every complex frame and sharp original coefficient).** For every finite $s>1$, every actual field pair (495.1), every independent real pair $(k,S)$ in (495.3), and every $U\in U(4)$, the literal signed Wu deficit satisfies

$$
\frac{T\Delta_s(\rho)}g
\ge\frac{T H_r(k)}{3q}+\frac{q\epsilon^2}{32N}
 +\frac{\delta^2}{16}(1-W_{10})
 +\frac{\delta^2}{8V}(1-W_{32})
 +\frac{C_{02}+C_{03}}{8R}+\mu C_{30}\ge0.
\tag{495.6}
$$

Equality holds exactly when $k=r$, $S=R$ and $\rho=D$, equivalently $X=cI$, $c>0$, in homogeneous observable coordinates. The coefficient $\alpha_s(B)$ is sharp even on this family. Under all-real (15.2), the assertion holds for Wu's original signed-Wick degree generator with unchanged fields, norm, coefficient and physical time.

**Proof.** First work at $q\ge2$. The modular relation $G_qJG_q^{-1}=u^{-1/2}J$ conjugates one actual mode to

$$
\frac{\{J^*J,Y_0\}+u^q\{JJ^*,Y_0\}-2uJ^*Y_0J-2u^{q-1}JY_0J^*}{1+u^q}.
$$

Contracting with $Y_0^{q-1}/2$ gives exactly $E_u$, accounting for Wu's $qq'/4$ and the two factor-two rates. Let $\rho_0=\operatorname{diag}(m_i)/T$ and $e_u(v)=E_u(1,v)/(1+v^q)$. The exact product-state entropy and diagonal deficit are

$$
\begin{gathered}
H_0=D(\rho_0\|D)=H_r(k)+H_R(S),\\
\Phi_0:=T\Delta_q(\rho_0)/g
=T\{e_r(k)+e_R(S)-a_B[H_r(k)+H_R(S)]\}.
\end{gathered}
\tag{495.7}
$$

Since $\log D=(b-\log T_D)I-bJ_wJ_w^*-BJ_cJ_c^*$ and $\operatorname{Tr}(\rho\log\rho)$ is frame invariant,

$$
D(\rho\|D)=H_0+b\operatorname{Tr}[(\rho-\rho_0)J_wJ_w^*]
 +B\operatorname{Tr}[(\rho-\rho_0)J_cJ_c^*].
\tag{495.8}
$$

Both the changing input mass and fixed reference mass logarithms are retained. Consequently

$$
\begin{gathered}
\Phi:=T\Delta_q(\rho)/g=K+\sum_{ij}(G^w_{ij}W_{ij}+G^c_{ij}C_{ij}),\\
K=f_w(1+1/V)+f_c(P+1)/V-Ta_BH_0.
\end{gathered}
\tag{495.9}
$$

The signed CAR give $\sum_j(V_{ij}+V_{ji})=1$ for each mode, loops counted twice, so centering changes the constant by exactly $\sum_{a,i}y_i^a$.

For $|v/u-1|\le1/(1024q)$, put $l=\min(u,v)$, $h=\max(u,v)$, $d=|u-v|$. The mean value theorem and the genuine binary entropy derivative give

$$
\begin{gathered}
e_u(v)\ge\frac{(q-1)l^{q-2}d^2}{(1+l^q)(1+h^q)},\qquad
H'_u(v)=\frac{q^2v^{q-1}\log(v/u)}{(1+v^q)^2},\\
H_u(v)\le\frac{q^2h^{q-1}d^2}{2l(1+l^q)^2}.
\end{gathered}
\tag{495.10}
$$

The last bound follows by integrating on either side of $u$ and using $|\log(t/u)|\le|t-u|/l$. Off the zero $u=v$, the energy/entropy ratio is at least $[2(q-1)/q^2](l/h)^{2q-1}$. Real Bernoulli and $l/h\ge1-1/(1024q)$ imply $(l/h)^{2q-1}>1-1/512>1/2$. Thus $e_u\ge H_u/(2q)$. Since $0<f_c<1$, $\log R>6$ and $a_B<1/(6q)$,

$$
\psi_u(v):=e_u(v)-a_BH_u(v)\ge\frac{H_u(v)}{3q},\qquad
\psi_u(v)\ge\frac23e_u(v).
\tag{495.11}
$$

Both independent inputs meet this relative-displacement condition. Also $\min(R,S)^{q-2}\ge R^{q-2}/2$, $(1+N)(1+V)\le8N^2$, $T>2$ and $q-1\ge q/2$ give

$$
e_R(S)\ge\frac{(q-1)\epsilon^2}{16N},\qquad
T\psi_R(S)\ge\frac{q\epsilon^2}{24N}.
\tag{495.12}
$$

For completeness, a centered cost at roots $(a,d)$ has the form $d^qF(a/d)$, where $\gamma_u=(1+u^q)^{-1}$ and

$$
\begin{gathered}
F(z)=A_0z^q-\gamma_u u^{q-1}z^{q-1}-\gamma_u uz+B_0,\\
A_0=\{\gamma_u(u^q-1+u^{q-1}+u)-f\}/2,\quad
B_0=\{\gamma_u(1-u^q+u^{q-1}+u)+f\}/2.
\end{gathered}
\tag{495.13}
$$

At $f=\phi_q(u)$, with $Q=u^{q-1}$, these are $A_0=\gamma_u uQ(u+Q-2)/(uQ-1)>0$ and $B_0=\gamma_u(2uQ-u-Q)/(uQ-1)>0$, with roots $1,1/u$. The derivative of $F'(z)/z^{q-2}$ is $qA_0+(q-2)\gamma_u uz^{1-q}>0$ with opposite limiting signs. Hence $F$ has one strict minimum and its thermal sign is that of $(z-1)(uz-1)$, including real noninteger $q$ and $q=2$. This is the inherited argument of (493.10)–(493.11) and (494.9).

On the whole rectangle,

$$
\begin{gathered}
1<r\le2,\quad 1<k<3,\quad \delta/2<k-1<2\delta,\quad
P<5,\quad k^{q-1},k^{q-2}\le5,\\
N/2<V<2N,\qquad \lambda,\lambda^q,\lambda^{q-1}\le2.
\end{gathered}
$$

The lower powers follow from real Bernoulli, and upper powers from $\log(1+t)\le t$ and $\exp(1/512)<2$. Warm physical coefficients stay fixed: $A_0^w>0$, $1/10\le B_0^w<2$, $f_w<\delta/6$ and $\phi_q(r)\ge\delta/3$, as in §§493–494. For $A(k)=-R^w_{10}$,

$$
\begin{gathered}
A(r)>\delta^2/6,\qquad
A(k)=\gamma_r r^{q-1}k+\gamma_r rk^{q-1}-A_0^w-B_0^wk^q,\\
|A'(k)|<15q,\qquad A(k)>467\delta^2/3072.
\end{gathered}
\tag{495.14}
$$

Moreover $F_w(z)\ge1/10-2z>0$ for $0<z\le k/S\le6/R$, while $F_w(1/k)=-A(k)/P<0$ and $F_w(1)=0$. The unique-minimum argument makes $10,32$ the only negative warm cells, with $R^w_{32}=-A(k)/V$; all other off-diagonal warm cells are strictly positive.

For cold coefficients put $\ell=A_c/N$, so $B_0^c=2\gamma-\ell$ and $1/(2R)\le A_c\le4/R$. Set

$$
\begin{gathered}
p=-R^c_{10}>0,\qquad t=F_c(1/S),\qquad
\bar h=-R^c_{21}+t,\qquad\bar\nu=R^c_{30}-Pt,\qquad
\kappa=9k/(k-1),\\
Q_{\rm phys}=P(C_{20}+C_{30})+C_{21}+C_{31}.
\end{gathered}
$$

Direct real-power expansion gives the shifted matching identities

$$
\begin{gathered}
R^c_{20}=Pt,\quad R^c_{31}=t,\quad R^c_{32}=-p/V,\\
\bar h=\gamma\{\lambda^{q-1}(k^{q-1}-1)+\lambda(k-1)\}
 -\frac{A_c}{V}(P-1),\\
\bar\nu-k\bar h
=(k-1)\left\{\frac{A_c}{V}(P-1)+\gamma\lambda(k^{q-1}-k)\right\}=\mu>0.
\end{gathered}
\tag{495.15}
$$

The last inequality is strict even at $q=2$. The physical coefficients retain $R,N$ while the input odds are $P,V$. The shift is necessary to maintain a positive residual on both sides of $S=R$.

The following uniform estimates hold:

$$
\begin{gathered}
p\le50q\delta/R,\qquad 0<\bar h\le20q\delta/N,\qquad
\kappa\bar h\le1080q/N,\\
d_4:=A(k)-p-\kappa\bar h>\delta^2/8,\qquad
d_5:=(A(k)-p)/V>\delta^2/(8V),\\
R^c_{02},R^c_{03}\ge P/(4R),\qquad
|t|\le5q|\epsilon|/N,\qquad\operatorname{sign}t=\operatorname{sign}\epsilon.
\end{gathered}
\tag{495.16}
$$

Indeed $|F_c'|\le5q/R$ on $[1/k,1]$ gives the bound on $p$. For $\bar h$, use (495.15) and the power bounds. Its positive part is at least $(k-1)/(4N)$ and its subtracted part at most $40q(k-1)/(RN)$; $R>160q$ gives strict positivity. The reserves follow from (495.14) and $467/3072-50/2^{20}-540/2^{40}>1/8$. For $z\ge S$, $F_c(z)/z^q\ge1/(2R)-4/R^2\ge1/(4R)$, proving the two forward costs. Finally

$$
t=\ell(\lambda^q-1)-\gamma(\lambda^{q-1}+\lambda-2).
$$

The mean value bounds $|\lambda^q-1|\le4q|\epsilon|$ and $|\lambda^{q-1}-1|\le4(q-1)|\epsilon|$ give the stated magnitude since $16q/R+4(q-1)+2\le5q$. Its sign follows from the thermal sign rule. That same rule accounts for every remaining cold cell below.

The signed CAR imply the directed capacities $W_{ij}+C_{ij}\le1$: for complex $|a|^2+|v|^2=1$, the operator $aJ_w+vJ_c$ has $A^*A+AA^*=I$, and maximizing a scalar matrix element gives the claim. The common-frame complex polar row of Lemma 492.1 gives

$$
C_{21}\le kC_{30}+\kappa(1-W_{10}).
\tag{495.17}
$$

We also need the new physical loss estimate

$$
0\le P+1-Q_{\rm phys}
\le(P+1)\{2\sqrt Z+20\sqrt{1-W_{10}}\}.
\tag{495.18}
$$

Column contraction proves the lower bound. For $w=W_{10}>0$, project $\psi_0$ to the warm-full plane $H$ and normalize to $\eta_0=|1\rangle\otimes\varphi$, $\eta_1=J_w\eta_0$. If $a=\|P_H\psi_0\|^2$, the diagonal overlap moduli are $\sqrt a,\sqrt{w/a}$. After column phase choices, nuclear-norm domination of trace gives overlap singular values $s_1+s_2\ge2w^{1/4}$. Complementary two-planes have the same singular values, from the equal spectra of $I-BB^*$ and $I-B^*B$ for the square offblock of a unitary. Polar alignment in both planes, with unitary extensions for singular polar factors, produces an ideal frame $\Theta$ with

$$
e^2:=\sum_i\|\psi_i-\theta_i\|^2
=4(2-s_1-s_2)\le8(1-w^{1/4})\le8(1-w).
$$

Its planes are $\mathbb C_w^2\otimes\varphi$ and $\mathbb C_w^2\otimes\xi$, $\varphi\perp\xi$. For $\varphi=\alpha|1\rangle+\beta|0\rangle$, $z=|\beta|^2$, the literal signed cold compressions in the two directions are scalar multiples of two-by-two unitaries with scalar moduli $1-z$ and $z$, even after independent complex rotations within the planes. Hence $Q_{\rm phys}(\Theta)=(P+1)(1-z)^2$ and $Z(\Theta)=z^2$. An amplitude changes by at most $d_i+d_j$, where $d_i=\|\psi_i-\theta_i\|$. Each relevant two-amplitude vector changes by at most $\sqrt3e$, since $(d_2+d_0)^2+(d_3+d_0)^2\le3\sum_i d_i^2$, and likewise for the other row or column. Their norms are at most one. Thus

$$
|Q_{\rm phys}(\Psi)-Q_{\rm phys}(\Theta)|\le2\sqrt3(P+1)e,\qquad
|\sqrt{Z(\Psi)}-z|\le\sqrt3e.
$$

Using $1-(1-z)^2\le2z$ proves (495.18), because $4\sqrt3e\le8\sqrt6\sqrt{1-w}<20\sqrt{1-w}$ off $w=1$, with zero error at $w=1$. For $w=0$, contraction suffices. This covers arbitrary complex phases and all singular overlap cases.

Form $S^w$ by zeroing $R^w_{10},R^w_{32}$. Form $S^c$ by zeroing $R^c_{10},R^c_{20},R^c_{21},R^c_{31},R^c_{32}$ and replacing $R^c_{30}$ by $\mu$, retaining every other centered cost. All residual entries are nonnegative. The full exact dual is

$$
\begin{aligned}
\Phi={}&\Phi_0+\sum_{ij}(S^w_{ij}W_{ij}+S^c_{ij}C_{ij})\\
&+p(1-W_{10}-C_{10})+(p/V)(1-W_{32}-C_{32})\\
&+\bar h\{\kappa(1-W_{10})-C_{21}+kC_{30}\}\\
&+d_4(1-W_{10})+d_5(1-W_{32})
 +t\{Q_{\rm phys}-(P+1)\}.
\end{aligned}
\tag{495.19}
$$

Expansion verifies every variable coefficient. At $U=I$, $W_{10}=W_{32}=C_{20}=C_{31}=1$ and the other transitions vanish. Evaluation of (495.9) then verifies the exact centered constant $\Phi_0+A(k)(1+1/V)-t(P+1)$, including both spectral entropies.

If $t\le0$, the last term is nonnegative. If $t>0$, let $\tau=t(P+1)\le30q|\epsilon|/N$ and use (495.18). With $u=1-W_{10}$, completing two squares retains

$$
\begin{gathered}
d_4u-20\tau\sqrt u\ge\delta^2u/16-1600\tau^2/\delta^2,\\
Z/(4R)-2\tau\sqrt Z\ge Z/(8R)-8R\tau^2.
\end{gathered}
$$

The entire negative remainder obeys

$$
\begin{aligned}
(1600/\delta^2+8R)\tau^2
&\le\frac{\epsilon^2}{N}
 \left\{\frac{1440000q^2}{\delta^2N}+\frac{7200q^2R}{N}\right\}\\
&<\frac{q\epsilon^2}{128N}.
\end{aligned}
\tag{495.20}
$$

Indeed $N\ge R^2$, $R\ge2^{20}q/\delta$, $q\ge2$ and $\delta\le1$ reduce this to the exact positive margin

$$
\frac1{128}-\frac{720000}{2^{40}}-\frac{7200}{2^{20}}
=\frac{8120839}{8589934592}>0.
$$

The cold diagonal charge (495.12) leaves $q\epsilon^2/(32N)$, since $1/24-1/128>1/32$. The warm charge (495.11) leaves $T H_r(k)/(3q)$. Retaining $d_5$, the forward cold reserves and $\mu C_{30}$ proves (495.6) at $q$; for $t\le0$ the same retained bound follows without a loss.

Zero deficit forces $S=R$, $H_r(k)=0$, hence $k=r$, and $W_{10}=W_{32}=1$, $C_{02}=0$. Warm contraction equality gives, up to phases, $\psi_0=|1\rangle\otimes\varphi$, $\psi_1=|0\rangle\otimes\varphi$, $\psi_2=|1\rangle\otimes\xi$, $\psi_3=|0\rangle\otimes\xi$, with $\varphi\perp\xi$. For $\varphi=\alpha|1\rangle+\beta|0\rangle$, the signed cold jump gives $C_{02}=|\beta|^4$, so $\rho=D$. Conversely $D$ has zero deficit, and $(G_pXG_p)^p/A=D$ gives exactly $X=A^{1/p}I$.

For fixed physical odds $H$, fixed $D,\rho,L$ and arbitrary positive input masses, the two mixed directed energy terms are $H^{1-1/p}m_i^{1-1/p}m_j^{1/p}$ and $H^{1/p}m_i^{1/p}m_j^{1-1/p}$. They exchange under $p\leftrightarrow p'$, while $pp'$, $\alpha_p(B)$ and the actual entropy agree. Thus $\Delta_p(\rho)=\Delta_{p'}(\rho)$ at exactly the same fields and input density. This proves the assertion at the actual $s$, and homogeneity proves its observable form. The unitary $C_{\rm Wick}=\operatorname{diag}(-1,1,1,1)$ commutes with $D$; all-real (15.2) transports $L$ to Wu's original signed-Wick degree generator and preserves the entire complex orbit.

Finally take $k=r,S=R$ and rotate only the cold Gibbs basis, $z=\sin^2\theta$, $Q=R^{q-1}$. The inherited identity (494.17), independently rederived by the literal two-dimensional trace, is

$$
D(\rho_\theta\|D)=\frac{B(N-1)}{N+1}z,\qquad
\Delta_s(\rho_\theta)=g\frac{(R-1)(Q-1)(R+Q)}{(N+1)^2}z^2.
\tag{495.21}
$$

The energy/entropy ratio tends to $\alpha_s(B)$ as positive $z$ decreases to zero. Every larger coefficient therefore fails within this same family, consistently with its Gibbs-only equality. $\square$

### 495.2. Degeneration, exact replay, attribution and remaining scope

At fixed finite $q,b$, both half-widths in (495.3) remain independent of $N^{-1}$ as the actual $B$ tends to infinity. The ratio $V/N=(S/R)^q$ stays in a fixed positive interval and the two lower input masses genuinely tend to zero. This is an explicit degeneration of faithful spectra, rather than a compact-density tube. The sufficient ray here is farther than §494's $R\ge256q/\delta$; the new theorem does not assert two-factor scope on that whole earlier ray. Its two product factors do not parametrize arbitrary four-level spectra. The result is classified as `repo-derived`, without an exhaustive external-priority claim.

Wu retains credit for the original signed model, norm, entropy, rates, hyperbolic coefficient, established cases and Conjecture 3.14: Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), especially [(2.1)–(2.2)](https://arxiv.org/html/2610.33686v1#S2.E1), [(2.4)](https://arxiv.org/html/2610.33686v1#S2.E4), [(3.20)–(3.21)](https://arxiv.org/html/2610.33686v1#S3.E20), the following signed-Wick degree action, [(3.26)](https://arxiv.org/html/2610.33686v1#S3.E26), [(3.53)](https://arxiv.org/html/2610.33686v1#S3.E53), [Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.Thmtheorem15), and [(3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The independent official v1 read has the same SHA-256 as the primary bytes already preserved with §491, `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.

The earlier Pro direct answer and authors/auditors retain the capacity/polar/five-row architecture, real-power centering and normalization, sharper Lemma 492.1, §493's adaptive matching and noncompact estimates, §494's one-input entropy payment, all-real (15.2)'s signed-Wick transport and the inherited conjugacy and cold quartic mechanism. The supplied present author contributes the exact two-input diagonal charge, cold subtraction $tQ_{\rm phys}$, shifted matching (495.15), complex loss estimate (495.18) and its payment by the cold diagonal charge. The independent auditor supplied the continuum audit, separate replay and compact appendix. The publication stage adapts the checker only to its portable relative author-proof path and prepares this source append and native ledger additions. No new Pro/sshx or additional-agent review occurred.

With Python 3, SymPy and assertions enabled, run from the repository root:

```sh
python3 -B replay/wu-two-factor-495/author/replay.py
python3 -B replay/wu-two-factor-495/independent_replay.py
python3 -B replay/wu-two-factor-495/geometry_replay.py
```

The author's 972 exact checks reproduce its output byte for byte. The independent checker verifies 715 exact checks on 15 spectra, 30 frame fixtures and 50 literal original exponent/frame traces at actual exponents $2,3,3/2,5/2,5/3$, with different field pairs and genuinely complex frames. It checks all sixteen signed-Wick degree words at symbolic physical $M,N$, full matrix-log entropy and mass subtraction, arbitrary-mass conjugacy, all shifted dual coefficients and constants, reserves and symbolic cold quartic sharpness. All inequalities are accepted by rational arithmetic and complete rational logarithm enclosures. The additional geometry replay checks four complex frames, including warm saturation and independent plane rotations, with three spectral weights each. These bounded fixtures support the full written continuum proof; they do not substitute for its universal complex geometry. Exact bytes and output hashes are in the publication manifest.

The original sandwiched norm remains $\|X\|_{p,D}=(\operatorname{Tr}|D^{1/(2p)}XD^{1/(2p)}|^p)^{1/p}$, and the original conjectured time condition remains $e^{-2t}\le B_p(B)/B_v(B)$, where $B_p(B)=\sinh((1-1/p)B/2)/\sinh(B/(2p))$, $1<p\le v<\infty$. There is no field, rate, norm or time rescaling. This input family need not be semigroup invariant; the theorem proves a sector of sufficient inequality (3.54) and does not establish the unrestricted norm/time conjecture. Arbitrary four spectra, the remainder of the earlier field ray, other sign systems and mode counts, and Conjecture 3.14 remain open here. No Lean/kernel verification, frozen status, official acceptance or completion of request [#1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256) is claimed.

## 追加锚（本行以下为增补区）

## 496. Two quantitative all-frame cubic boxes and instantaneous physical Rényi decay

This append specializes and sharpens [Theorem 34.3, §34.4, (34.15)][wu496-base] at Theory `f7793740bb84fe42c7b0242c5f57b55d00445f38`. Jinsong Wu's original signed model, one-qubit theorem, coefficient and norm are those of [arXiv:2610.33686v1][wu496-wu]. Ordinary trace and natural logarithms are used throughout.

**Theorem 496.1 (two alternative boxes and their physical decay).** In occupation order $00,01,10,11$, with zero-based matrix units, put

$$
\begin{aligned}
e&=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad J_1=Z\otimes e=E_{01}-E_{23},\quad J_2=e\otimes I=E_{02}+E_{13},\\
d_t&=\operatorname{diag}(1,t^3)/(1+t^3),\quad D=d_r\otimes d_R,\quad G=D^{1/6},\quad (t_1,t_2)=(R,r),\\
a_t&=(1+t^3)^{-1},\quad b_t=1-a_t,\quad K_J(X)=\tfrac12\{J^\ast J,X\}-J^\ast XJ,\quad L=\sum_{j=1}^2(2a_{t_j}K_{J_j}+2b_{t_j}K_{J_j^\ast}),\\
\alpha(R)&=\frac{3(R^2-1)}{4(R^2+R+1)\log R}\ (R>1),\qquad \alpha(1)=\tfrac12.
\end{aligned} \tag{496.1}
$$

For every nonzero complex Hermitian $X\succeq0$, set $M=GXG$, $T=\operatorname{Tr}M^3$ and

$$
H_D(M)=\operatorname{Tr}(M^3\log M^3)-T\log T-\operatorname{Tr}(M^3\log D),\quad
\mathcal E(M)=\tfrac98\operatorname{Tr}(M^2GL(X)G),\quad \Delta(X)=\mathcal E(M)-\alpha(R)H_D(M).
$$

Use $0\log0=0$ and write the ordered spectrum of $M$ as $h(u,y,x,1)$, $h>0$. Suppose either

$$
\begin{array}{ll}
\mathrm{(i)}&1\le r\le R\le21/5,\quad 0\le u\le1/2,\quad 997/1000\le y\le x\le1,\\
\mathrm{(ii)}&1\le r\le R\le7/5,\quad 0\le u\le1/2,\quad 199/200\le y\le x\le1.
\end{array} \tag{496.2}
$$

Then, in every complex eigenframe, including singular and repeated-root inputs,

$$
\Delta(X)>C_i h^3>h^3/80,\qquad \Delta(X)/T>1/250,\qquad
C_{\mathrm i}=\frac{2933608841549827}{234650000000000000},\quad
C_{\mathrm{ii}}=\frac{14170863553}{1040000000000}. \tag{496.3}
$$

The boxes are alternatives. No additional detuning or phase restriction is imposed. For the actual density $\sigma=D^{1/2}XD^{1/2}/\operatorname{Tr}(DX)$ and trace-dual Schrödinger flow $\sigma_\tau=e^{-\tau L_\ast}\sigma$, let

$$
F(\tau)=\widetilde D_3(\sigma_\tau\Vert D)
=\tfrac12\log\operatorname{Tr}\big[(D^{-1/3}\sigma_\tau D^{-1/3})^3\big].
$$

Its right derivative satisfies $F'(0)<-(4\alpha(R)/3)F(0)-2/375$. With $s'=s/(s-1)$, $\beta=3\log R$ and the original Gibbs norm and clock

$$
N_s(X)=\|D^{1/(2s)}XD^{1/(2s)}\|_s,\quad
B_s(\beta)=\frac{\sinh(\beta/(2s'))}{\sinh(\beta/(2s))},\quad B_s(0)=s-1,\quad
t(\eta)=\tfrac12\log\frac{B_{3+\eta}(\beta)}{B_3(\beta)},
$$

one also has

$$
\left.\frac{d}{d\eta}\log N_{3+\eta}(e^{-t(\eta)L}X)\right|_{0+}
<-\frac1{2250\alpha(R)}\le-\frac1{1125}. \tag{496.4}
$$

Proof. Scale to $h=1$ and put $p=u^3$, $d=2-y^3-x^3$ and $I(p)=p\log p+(3+p)\log(3+p)-2(1+p)\log(1+p)-4\log2$. The inherited mass-table anchor in Theorem 34.3 gives $\Delta(M_0)\ge\alpha(R)I(p)$ for $M_0=I+(u-1)vv^\ast$ in the original frame, where $v$ is its smallest-root eigenvector. Here and below $\Delta(M)$ denotes $\Delta(G^{-1}MG^{-1})$. That anchor uses Wu's one-qubit inequality on each mode separately, with the physical Gibbs field and controlled parity conjugation; the two auxiliary mode frames need not coincide.

For $w^{(j)}_{ik}=|\langle v_i,J_jv_k\rangle|^2$, target first, the physical directed energy is $\mathcal E_j=\gamma_t\sum_{ik}(t x_i-x_k)^2(t x_i+x_k)w^{(j)}_{ik}$, $\gamma_t=9/[4(1+t^3)]$. The column sums are $n_i=\langle v_i,J_j^\ast J_jv_i\rangle$ and the row sums are $1-n_i$. Thus the pure coefficient of each decreased cubed root is

$$
\gamma_t[t^3(1-n_i)+n_i]\le\tfrac94 b_t\le\tfrac94 b_R.
$$

The mixed monomials decrease when roots decrease, so their negative contributions improve. Lowering two unit roots of $M_0$ to $y,x$ therefore loses at most $(9/2)b_Rd$ in energy. Along that fixed-frame path, $\partial H_D/\partial(x_i^3)=\log(x_i^3/T)-\langle v_i,\log D\,v_i\rangle\ge-\log((3+p)/y^3)$, so the entropy increases by at most $d\log((3+p)/y^3)$. The fixed zero root, when present, is never differentiated. This sharpens (34.15) to

$$
\Delta(M)\ge\alpha(R)\left[I(p)-d\log\frac{3+p}{y^3}\right]-\tfrac92 b_Rd. \tag{496.5}
$$

Here $I'(p)=\log[p(3+p)/(1+p)^2]<0$ for $0<p<1$. Also $\alpha$ decreases from $1/2$: its reciprocal is $(2\beta/9)[\coth(\beta/6)+\coth(\beta/3)]$, and $z\coth z$ increases because $\sinh(2z)>2z$. Exact rational logarithm enclosures give

$$
\begin{gathered}
I(1/8)>329/1250,\quad \log[(25/8)/(997/1000)^3]<2297/2000,\quad
\log[(25/8)/(199/200)^3]<231/200,\\
\log(21/5)<1437/1000,\quad \alpha(21/5)>19/50,\qquad
\log(7/5)<337/1000,\quad \alpha(7/5)>49/100.
\end{gathered}
$$

These are reproduced by the [bounded rational replay][wu496-replay]: for $q\ge1$, put $z=(q-1)/(q+1)$ and $S_N=2\sum_{k=0}^{N-1}z^{2k+1}/(2k+1)$. Then $S_N\le\log q\le S_N+2z^{2N+1}/[(2N+1)(1-z^2)]$. Use $N=96$ and reverse endpoints under $\log q=-\log(1/q)$ or negative coefficients. For (i), use $d\le8973027/500000000$, $b_R\le9261/9386$ and $\alpha>19/50$ in (496.5). For (ii), use $d\le119401/4000000$, $(9/2)b_R\le343/104$ and $\alpha>49/100$. In each case the bracket after substitution is positive; exact substitution yields the stated $C_i$, with excesses over $1/80$ respectively $483841549827/234650000000000000$ and $1170863553/1040000000000$. Homogeneity restores $h^3$, and $T/h^3\le3+u^3\le25/8$ proves (496.3).

For the physical transfer, the literal trace dual is

$$
L_\ast(S)=\sum_j\big[a_{t_j}\{J_j^\ast J_j,S\}+b_{t_j}\{J_jJ_j^\ast,S\}-2a_{t_j}J_jSJ_j^\ast-2b_{t_j}J_j^\ast SJ_j\big].
$$

The relations $DJ_jD^{-1}=t_j^{-3}J_j$ and $b_t=t^3a_t$ give $L_\ast C_D=C_DL$, $C_D(X)=D^{1/2}XD^{1/2}$. The dual flow is CPTP and fixes $D$. Normalize $\operatorname{Tr}(DX)=1$, preserving all spectral ratios and $\Delta/T$. For $X_\tau=e^{-\tau L}X$, $M_\tau=GX_\tau G$ and $T_\tau=\operatorname{Tr}M_\tau^3$, one has $F=\tfrac12\log T_\tau$ and polynomial differentiation gives $F'=-(4/3)\mathcal E(M_\tau)/T_\tau$, also at singular inputs.

To compare entropy with the actual divergence, set $\rho=M_\tau^3/T_\tau$. Diagonalize $\rho,D$ with eigenvalues $p_i,d_k$ and squared overlaps $w_{ik}$. Jensen with probability weights $p_iw_{ik}$ on $p_i>0$ gives $\log\operatorname{Tr}(\rho^{1/3}D^{2/3})\ge-(2/3)D_{\rm rel}(\rho\Vert D)$. Since $\operatorname{Tr}(D^{2/3}M_\tau)=1$, the left side equals $-(1/3)\log T_\tau$. Hence $H_D(M_\tau)/T_\tau\ge F(\tau)$, and (496.3) proves the strict derivative bound at zero. The auxiliary $\rho$ is used only for this comparison; the evolving physical state remains $\sigma_\tau$.

Finally direct norm differentiation gives $\partial_s\log N_s(X)|_3=H_D(M)/(9T)$ and $\partial_\tau\log N_3(e^{-\tau L}X)|_0=-8\mathcal E(M)/(9T)$. The original clock satisfies $t'(0)=1/(8\alpha(R))$, including $\beta=0$ by continuity. Their sum is $-\Delta/(9\alpha(R)T)$, proving (496.4). $\square$

The December 11 original author (`wu/proof.txt`) supplies the quantitative specialization and physical transfer; the independent auditor (`wu-audit/theorem.txt`, `audit.txt`) supplies the sharper pure-energy estimate and the two widened boxes. Their exact SHA-256 versions are retained in the [replay result][wu496-result]. The mass-table mechanism is inherited from Theorem 34.3; this is a `repo-derived` quantitative specialization, without an external-priority claim. The replay checks rational constants, not a sampled replacement for the continuum proof.

Provenance of the inherited equal-odds result: [Theorem 33.1 at the same pin][wu496-equal] already covers every finite equal attained cap, every complex PSD input and exponent three. Its source programs and approvals are present in the durable research archive (SHA-256 `eddadf47e7a6e377c48b71f76c55c3947b00706615a970e0d8197f34aef5a960`). The moderator's [repinned four-slab receipt][wu496-receipt], preserved byte for byte from `wu/full-replay-receipt.json`, records 72,016 certified and 470 disjoint leaves, maximum depth 19, matching §33.2.2. These are the four matched upper-cone replays; the other sectors retain their separately reviewed inherited premises. This append does not claim a new equal-odds proof or a new all-sector rerun.

Neither box is asserted invariant under the flow. The decay improvement is instantaneous, and the norm conclusion is first order at exponent three. Unrestricted unequal-field cubic inputs and the remaining quantifiers over mode counts, signs, exponents and the exact-time equivalence in Wu's Conjecture 3.14 are not settled by this append. This is an ordinary mathematical proof; no Lean or frozen acceptance is claimed.

[wu496-base]: https://github.com/the-omega-institute/trureturing-source-theories/blob/f7793740bb84fe42c7b0242c5f57b55d00445f38/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#344-a-uniform-bound-on-an-independently-varying-spectral-box
[wu496-equal]: https://github.com/the-omega-institute/trureturing-source-theories/blob/f7793740bb84fe42c7b0242c5f57b55d00445f38/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#33-wus-equal-odds-cubic-inequality-for-two-car-modes-at-all-temperatures
[wu496-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu496-replay]: ../../../../replay/wu-quantitative-boxes-496/replay.py
[wu496-result]: ../../../../replay/wu-quantitative-boxes-496/replay-result.json
[wu496-receipt]: ../../../../replay/wu-quantitative-boxes-496/full-replay-receipt.json

## 追加锚（本行以下为增补区）

## 497. Real-exponent minimizer compactification and a strict physical obstruction to cubic transport

This append publishes the December 11 real-band author's ordinary proof and its completed independent approval at the read pin `9b09f74bd7483c8c139af469d28445f55bd98b6e`. The author supplies the real-mass weighted minimizer floor, cap-threshold comparison and dense complex witness. One independent reviewer approved the stated scope, reproduced all 76 author checks and checked the physical contraction through a separate exact code path. The preserved inputs and attribution are in the portable package. [Proof](../../../../replay/wu-real-band-497/proof.txt) · [Independent approval](../../../../replay/wu-real-band-497/audit.txt) · [Provenance](../../../../replay/wu-real-band-497/provenance.json)

Jinsong Wu's original target is (3.54) with coefficient (3.55) for every finite signed-spin system, exchange-sign choice, real exponent and positive invertible input within the physical cap. Theorem 3.12 already covers the crossing range $p\le2\le r$, and the tracial case is established. The directed real cells and coefficient order below are inherited from all-real Lemmas 3.1–3.2. Cubic Proposition 34.4 and Corollary 34.5 supply the kernel-opening and reward/stationarity/cut architecture. Theorem 4.4, Theorem 15.1, VIII.459.6 and §§491–496 retain their repeated-middle, local, conjugate and restricted-sector contributions. The present floor extends that architecture over closed real bands. The unrestricted compact interior and Conjecture 3.14 remain open. [Wu v1, Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E54) · [All-real antecedents](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md) · [Cubic antecedents](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md)

**Theorem 497.1 (Real-band whole-kernel descent and an explicit compact criterion).** Use occupation order $00,01,10,11$, ordinary trace and natural logarithms. For $0\le b_w\le b_c\le B<\infty$, put $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$ and

$$
\begin{gathered}
d_b=\frac{\operatorname{diag}(1,e^b)}{1+e^b},\qquad D=d_{b_w}\otimes d_{b_c},\qquad
J_w=e\otimes I=E_{02}+E_{13},\quad J_c=Z\otimes e=E_{01}-E_{23},\\
K_J(X)=\tfrac12\{J^*J,X\}-J^*XJ,\qquad
L=\sum_{j=w,c}\frac{2K_{J_j}+2e^{b_j}K_{J_j^*}}{1+e^{b_j}}.
\end{gathered}
$$

For $s>1$, set $s'=s/(s-1)$, $K=ss'$, $\theta=1/s$, $G=D^{1/(2s)}$, $M=GXG$, $T=\operatorname{Tr}M^s$ and $\rho=M^s/T$. Define

$$
\begin{gathered}
\alpha=\alpha_s=A_s(b_c)=\frac{K\sinh(b_c/(2s))\sinh(b_c/(2s'))}{b_c\sinh(b_c/2)},\qquad A_s(0)=\tfrac12,\\
\mathcal E_s(M)=\tfrac K4\operatorname{Tr}(M^{s-1}GL(X)G),\\
H_D(M)=\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D),\qquad
\Phi_s(\rho)=\frac{\Delta_s(X)}T=\frac{\mathcal E_s(M)-\alpha H_D(M)}T.
\tag{497.1}
\end{gathered}
$$

These expressions extend continuously to every nonzero PSD input. Every global minimizer over all complex density matrices is faithful. Faithful nonnegativity implies strict positivity for every nonzero singular input.

Fix $1<a\le s\le b<\infty$ and define

$$
\delta=\min\{1/b,1-1/a\},\quad K_*=\max\{a^2/(a-1),b^2/(b-1)\},\quad
C=2K_*+1+1/\delta,\quad c_*=\frac2{1+e^B},\quad
z=\frac{\delta c_*}{4C},\quad \eta=z^{2/\delta},\quad q_*=\eta^7.
$$

Every global minimizer satisfies $\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge q_*$ and $\lambda_{\min}(\rho)\ge q_*/4$. Thus all-state nonnegativity at each such parameter is equivalent to nonnegativity on

$$
\mathcal C=\{\rho\ge0:\operatorname{Tr}\rho=1,\ \lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge q_*\}.
\tag{497.2}
$$

Strictness off $D$ on $\mathcal C$ implies strictness off $D$ globally. All complex eigenframes, repeated roots and ranks are included.

Proof. Congruence realizes every density by $X=G^{-1}\rho^{1/s}G^{-1}$. Also $\Phi_s(D)=0$. In a fixed complex eigenframe $M=U\operatorname{diag}(x_i)U^*$, set $p_i=x_i^s$, $w^j_{ik}=|(U^*J_jU)_{ik}|^2$ with target $i$ first, $m_j=e^{b_j}$, $u_j=m_j^{1/s}$ and

$$
\gamma_j=\frac K{2(1+m_j)},\quad A_j=\gamma_ju_j^{s-1},\quad C_j=\gamma_ju_j,\quad
q_j=\gamma_j(m_j-1)-\alpha b_j.
$$

The actual signed generator gives the directed cell

$$
\gamma_j\big[m_jp_i+p_k-u_j^{s-1}p_i^{1-\theta}p_k^\theta-u_jp_i^\theta p_k^{1-\theta}\big]w^j_{ik}.
\tag{497.3}
$$

For $n_i^j=\langle v_i,J_j^*J_jv_i\rangle$, its column and row sums are $n_k^j$ and $1-n_i^j$. Substituting $\log D=\sum_j[b_jJ_j^*J_j-\log(1+m_j)I]$ gives the native equality

$$
\begin{aligned}
\Phi_s&=c+\alpha S-R/T,\qquad S=\sum_i(p_i/T)\log(T/p_i),\\
c&=\sum_j\gamma_jm_j-\alpha\sum_j\log(1+m_j),\\
R&=\sum_{j,i,k}\big[A_jp_i^{1-\theta}p_k^\theta+C_jp_i^\theta p_k^{1-\theta}+q_jp_k\big]w^j_{ik}.
\end{aligned}
\tag{497.4}
$$

All reward coefficients are nonnegative. Indeed $\alpha\le A_s(b_j)$ and, for $m>1$, $u=m^\theta$,

$$
A_s(b_j)b_j=\frac{K(u-1)(m/u-1)}{2(m-1)},\quad
(u-1)(m/u-1)\le(\sqrt m-1)^2,\quad
(m+1)(\sqrt m-1)^2\le(m-1)^2.
$$

Hence $0\le q_j\le\gamma_j(m_j-1)$, with the zero-field case by continuity. Weighted Young and the actual row and column sums bound each mode's reward per unit mass by

$$
\max\{(1-\theta)A_j+\theta C_j,\ \theta A_j+(1-\theta)C_j+q_j\}
\le A_j+C_j+q_j\le2\gamma_jm_j\le K.
\tag{497.5}
$$

The penultimate inequality uses $u+m/u\le m+1$. Therefore $0\le R/T\le2K$.

To open a nonempty subset $A$ of zero roots to $\varepsilon>0$, keep the positive roots $S_+$ and the frame fixed. The mixed reward coefficients are

$$
\begin{aligned}
c_1&=\sum_j\left[\sum_{i\in S_+,k\in A}A_jx_i^{s-1}w^j_{ik}+\sum_{i\in A,k\in S_+}C_jx_k^{s-1}w^j_{ik}\right],\\
c_{s-1}&=\sum_j\left[\sum_{i\in S_+,k\in A}C_jx_iw^j_{ik}+\sum_{i\in A,k\in S_+}A_jx_kw^j_{ik}\right].
\end{aligned}
$$

If a directed crossing exists, both coefficients are positive and

$$
\Phi_s(M_\varepsilon)-\Phi_s(M)
=-\frac{c_1\varepsilon+c_{s-1}\varepsilon^{s-1}}T+o(\varepsilon+\varepsilon^{s-1})<0.
\tag{497.6}
$$

Pure and normalization terms are $O(\varepsilon^s)$, and the entropy change is $-(\alpha|A|/T)\varepsilon^s\log(\varepsilon^s)+O(\varepsilon^s)$. Since $s>1$, its logarithmic term is $o(\varepsilon+\varepsilon^{s-1})$. At $s=2$ both displayed coefficients add. If crossings vanish, the positive logarithmic entropy term leads. A whole-kernel opening always has a crossing: otherwise the support projection would commute with both jumps and their adjoints. These generate $M_4(\mathbb C)$, since the warm pair supplies the left matrix factor and $Z\otimes I$, and multiplication by the cold jump supplies $I\otimes e$. Their commutant is scalar. Compactness and continuity now give a faithful global minimizer. If faithful nonnegativity holds, a singular zero would open to a faithful negative state, proving the asserted strictness.

At a minimizer fix one eigenframe and scale its positive masses as $0<p_0\le p_1\le p_2\le p_3=1$, so $T\le4$. Positive diagonal variations remain legitimate at repeated roots. Homogeneity makes all four partial derivatives stationary. Differentiating (497.4) yields

$$
R_i:=\partial_{p_i}R=R/T+\alpha[\log(T/p_i)-S],\qquad
p_i^\delta R_i\le C p_i^{\delta/2}.
\tag{497.7}
$$

For the bound use $S\ge0$, $\alpha\le1/2$, $R/T\le2K_*$, $(\log4)/2<1$ and $v^{\delta/2}\log(1/v)\le2/(e\delta)\le2/\delta$. All individual reward derivatives are nonnegative. A mixed monomial crossing from $i<k$ to $l\ge k$ contributes to $R_i$ its coefficient times $t(p_l/p_i)^{1-t}$, with $t\in\{\theta,1-\theta\}$. Both exponents are at least $\delta$ and $\min(A_j,C_j)\ge\gamma_j\ge c_*$. Thus its contribution to $p_i^\delta R_i$ is at least $\delta c_*p_l^\delta$ times the directed weight, for either orientation.

For a physical rank-$k$ spectral cut $P$, let $L_0=\sum_j(K_{J_j}+K_{J_j^*})$. Its four Hermitian Majoranas anticommute and square to $I$. Their sixteen words form an orthogonal trace basis. On a word of length $l$, $L_0$ has eigenvalue $l$ for even $l$ and $4-l$ for odd $l$. The empty word is its sole zero mode, so the traceless gap is one. The sum of both directed crossing weights is consequently

$$
\operatorname{Tr}(PL_0(P))\ge\operatorname{Tr}[(P-kI/4)^2]=\frac{k(4-k)}4.
\tag{497.8}
$$

Summing (497.7) over $i<k$ and keeping crossing terms gives $kCp_{k-1}^{\delta/2}\ge\delta c_*p_k^\delta k(4-k)/4\ge\delta c_*p_k^\delta k/4$. Hence $p_{k-1}\ge\eta p_k^2$. Iterating from $p_3=1$ gives $p_2\ge\eta$, $p_1\ge\eta^3$, $p_0\ge\eta^7$. Trace normalization proves the floor. Every negative global minimum, and every zero under nonnegativity, lies in (497.2), proving both equivalences.

For the actual pair $b_w=3\log2$, $b_c=B=12\log2$ and band $[8/7,8]$, these constants are $\delta=1/8$, $K_*=64/7$, $C=191/7$, $c_*=2/4097$, $z=7/12520432$, and the ratio floor is $(7/12520432)^{112}$. This is a reduction to a faithful compact interior. Its complete sign certificate remains open. $\square$

**Proposition 497.2 (Cap threshold and an exact dense complex cubic-comparison obstruction).** At fixed $D,L$ and fixed normalized $\rho$, the proposed comparison $\mathcal E_s(\rho^{1/s})/\alpha_s\ge\mathcal E_3(\rho^{1/3})/\alpha_3$ for $s\ge3$ fails on the actual CAR pair at $b_w=3\log2$, $b_c=12\log2$. This candidate is introduced for testing here. Its attribution belongs to this append. It is a zero-loss comparison obstruction.

Proof. Write $\beta=b_c>0$ and $z=b_j+\log(p_i/p_k)$ for a positive directed cell. Its energy divided by $\alpha_s$ is exactly

$$
\frac{2\beta\sinh(\beta/2)\sqrt{e^{b_j}p_ip_k}}{1+e^{b_j}}
\frac{\sinh(\theta z/2)\sinh((1-\theta)z/2)}{\sinh(\theta\beta/2)\sinh((1-\theta)\beta/2)}.
\tag{497.9}
$$

For $0<\theta<1/2$ its logarithmic $\theta$ derivative is $F_{|z|}-F_\beta$, with $F_x=(x/2)[\coth(\theta x/2)-\coth((1-\theta)x/2)]$. Setting $h(v)=v\coth v$ gives $F'_x=[h'(\theta x/2)-h'((1-\theta)x/2)]/2<0$, since $h''(v)=2\operatorname{csch}^2v(v\coth v-1)>0$. Consequently the normalized cell decreases as $s>2$ increases when $0<|z|<\beta$, increases when $|z|>\beta$, and is constant at $|z|=\beta$. The zero cell has zero energy. For $\rho=\operatorname{diag}(1,64,4096,262144)/266305$, the four nonzero physical cells have $|z|=9\log2$ or $6\log2$, both below $\beta=12\log2$.

A dense complex witness is obtained by

$$
v=(1,1,1,1)^T/2,\quad \zeta=(399-40i)/401,\quad U=I+(\zeta-1)vv^*,\quad
\rho=U\frac{\operatorname{diag}(1,64,4096,262144)}{266305}U^*.
\tag{497.10}
$$

Here $|\zeta|=1$, so $U$ is exactly unitary. Its diagonal entries are $(801-20i)/802$ and its off-diagonal entries are $(-1-20i)/802$. The density is faithful with four distinct eigenvalues, nonreal off-diagonal entries and $[\rho,D]\ne0$. For every $s$, $X_s=D^{-1/(2s)}\rho^{1/s}D^{-1/(2s)}$ is a complex positive invertible observable with this same auxiliary $\rho$ and the same physical $D,L$. Direct evaluation of (497.3), with $T=1$, gives

$$
\begin{aligned}
\frac{\mathcal E_3}{\alpha_3\beta}&=\frac{4687599456029}{40486658289135},\\
\frac{\mathcal E_6}{\alpha_6\beta}&=\frac{148314893798820}{920396698439669}-\frac{77321781005\sqrt2}{2021862408093},\\
\frac{\mathcal E_3/\alpha_3-\mathcal E_6/\alpha_6}{\beta}
&=-\frac{626251992476411}{13805950476595035}+\frac{77321781005\sqrt2}{2021862408093}\\
&>\frac{338755380013162}{41417851429785105}>\frac1{125}.
\end{aligned}
\tag{497.11}
$$

The strict bound uses $\sqrt2>7/5$. The common relative entropy, including the original mass and Gibbs subtractions, cancels exactly. Therefore $\Delta_6(X_6)/\alpha_6<\Delta_3(X_3)/\alpha_3-\beta/125$. The replay also proves both original deficits positive. In detail,

$$
D_{\rm rel}(\rho\Vert D)=\log(36873/266305)+\frac{663871281}{213576610}\log2\in(17/100,18/100),\qquad
\mathcal E_s/\alpha_s-D_{\rm rel}(\rho\Vert D)>\tfrac12\quad(s=3,6).
$$

These bounds use the rational logarithm series and remainder described in §496, with 128 terms and $\sqrt2<99/70$. The observable $X_s$ varies with $s$. Comparisons with a controlled loss remain available as a separate question. $\square$

**Corollary 497.3 (Conditional physical decay and an unconditional instantaneous witness).** For every faithful physical input and real $s>1$, normalize $\operatorname{Tr}(DX)=1$ and define

$$
\sigma=D^{1/2}XD^{1/2},\quad \sigma_t=e^{-tL_*}\sigma,\quad X_t=e^{-tL}X,\quad
M_t=GX_tG,\quad T_t=\operatorname{Tr}M_t^s,\quad
F_s(t)=\widetilde D_s(\sigma_t\Vert D)=\frac{\log T_t}{s-1}.
$$

The same-generator identities are

$$
F_s'(t)=-\frac4s\frac{\mathcal E_s(M_t)}{T_t},\qquad
F_s'(t)\le-\frac{4\alpha_s}sF_s(t)-\frac4s\frac{\Delta_s(X_t)}{T_t}.
\tag{497.12}
$$

If the sign on (497.2) is certified, then $F_s(t)\le e^{-4\alpha_st/s}F_s(0)$ for every input. This is conditional on the unsupplied compact sign certificate. For the witness (497.10) at $s=6$, the normalized actual physical state associated to $X_6$ unconditionally satisfies

$$
F_6'(0)<-\frac{2\alpha_6}3F_6(0)-\frac{\alpha_6}3.
\tag{497.13}
$$

With Wu's original norm $N_s(X)=\|D^{1/(2s)}XD^{1/(2s)}\|_s$, clock $B_s(\beta)=\sinh((1-1/s)\beta/2)/\sinh(\beta/(2s))$, and $t(\varepsilon)=\tfrac12\log[B_{s+\varepsilon}(\beta)/B_s(\beta)]$, one has

$$
t'(0)=\frac1{4(s-1)\alpha_s},\qquad
\left.\frac d{d\varepsilon}\log N_{s+\varepsilon}(e^{-t(\varepsilon)L}X)\right|_0
=-\frac{\Delta_s(X)}{s^2\alpha_sT}.
\tag{497.14}
$$

For that $s=6$ witness the last derivative is less than $-1/72$.

Proof. Write $a_j=1/(1+e^{b_j})$, $r_j=1-a_j$. The literal trace dual is

$$
L_*(S)=\sum_j\big[a_j\{J_j^*J_j,S\}+r_j\{J_jJ_j^*,S\}-2a_jJ_jSJ_j^*-2r_jJ_j^*SJ_j\big].
$$

The relations $DJ_jD^{-1}=e^{-b_j}J_j$ give $L_*C_D=C_DL$, where $C_D(X)=D^{1/2}XD^{1/2}$. The dual flow is CPTP and fixes $D$. Trace differentiation of $T_t$ gives the equality in (497.12). For $\rho_t=M_t^s/T_t$, Jensen with weights $p_i|\langle v_i,e_k\rangle|^2$ gives $\log\operatorname{Tr}(\rho_t^{1/s}D^{1/s'})\ge-D_{\rm rel}(\rho_t\Vert D)/s'$. The trace equals $T_t^{-1/s}$ because $\operatorname{Tr}(DX_t)=1$. Hence $H_D(M_t)/T_t=D_{\rm rel}(\rho_t\Vert D)\ge F_s(t)$, proving the inequality. Gronwall yields the conditional global conclusion. Continuity gives its extension to singular physical inputs. The strictly greater than $1/2$ margin in Proposition 497.2 gives (497.13). Scaling $X_6$ to physical normalization preserves $\rho$ and $\Delta/T$.

Finally direct differentiation gives $\partial_s\log N_s=H_D/(s^2T)$ and $\partial_t\log N_s(e^{-tL}X)=-4\mathcal E_s/(ss'T)$. Differentiating the displayed hyperbolic clock gives (497.14), including zero cap by $B_s(0)=s-1$. Substitution of the same witness margin proves $-1/72$. The physical time and signed rates are unchanged. The two observables $X_3,X_6$ determine their own physical initial states. The concrete improvement is instantaneous. $\square$

The diagonal signed-Wick unitary $C_W=\operatorname{diag}(1,1,1,-1)$ commutes with $D$ and transports both jumps and the witness by conjugation to Wu's canonical degree-generator frame, as in all-real (15.2). This preserves the directed signs, rates, norm and clock. The source model belongs to Jinsong Wu. The inherited cubic floor and physical transfer retain their original authorship. The present additions are classified as `repo-derived` ordinary mathematics. The source evidence records the official v1 HTML hash `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892` and its dated status check. The package retains the final author input bytes, manifest, source evidence, completed independent audit and exact output. [Source evidence](../../../../replay/wu-real-band-497/source-evidence.json) · [Input manifest](../../../../replay/wu-real-band-497/manifest.json)

Run `python3 -B replay/wu-real-band-497/replay.py` from the repository root using the pinned SymPy and python-flint versions in `requirements.txt`. It checks 76 exact identities and rigorous Acb enclosures, including directed transition sums, signed CAR and Wick transport, energies, rational entropy bounds, the Majorana gap, the floor constants and the literal Lindblad/trace-dual contractions. The universal conclusions use the proofs above. The full compact-set sign, unrestricted four-root positivity, arbitrary mode/sign systems and Wu's norm/time equivalence remain open. Formalization remains outstanding. [Replay](../../../../replay/wu-real-band-497/replay.py) · [Exact output](../../../../replay/wu-real-band-497/replay-result.json)

## 追加锚（本行以下为增补区）

## 498. A paired all-sign eigenlabel floor for Wu minimizers

This append follows §497. Its [Theory read anchor][wu498-pin] is revision
9b09f74bd7483c8c139af469d28445f55bd98b6e, where continuation X ends at §496.
A fresh read of publication 8b9e42838d2f5511ccfb5bfa266de8257502de63 confirms
§497 is the latest section. No preceding bytes or claims are rewritten.
Traces are ordinary and logarithms natural.

**Lemma 498.1 (native cells, reward and paired derivatives).** Let $m\ge1$,
$d=2^m$, $\varepsilon_{ij}=\varepsilon_{ji}\in\{-1,1\}$ for $i\ne j$, and
$0\le\beta_j\le\beta\le B<\infty$. With $e=|0\rangle\langle1|$,
$N=e^*e$, $Z=I-2N$, use the actual signed jumps and reference

$$
\begin{gathered}
J_j=\Bigl(\prod_{i<j:\,\varepsilon_{ij}=-1}Z_i\Bigr)e_j,\qquad
D=\bigotimes_j\frac{\operatorname{diag}(1,e^{\beta_j})}{1+e^{\beta_j}},\\
K_V(Y)=\tfrac12\{V^*V,Y\}-V^*YV,\qquad
L=\sum_j\frac{2K_{J_j}+2e^{\beta_j}K_{J_j^*}}{1+e^{\beta_j}}.
\end{gathered}
\tag{498.1}
$$

The original signed-Wick jumps are
$\widehat J_j=e_j\prod_{k>j:\,\varepsilon_{jk}=-1}Z_k$.
The diagonal unitary
$C|x\rangle=(-1)^{\sum_{i<j:\,\varepsilon_{ij}=-1}x_ix_j}|x\rangle$
satisfies $C\widehat J_jC=J_j$ and $CD=DC$. Thus conjugating both generator
and input identifies (498.1) with Wu's degree generator, with its literal
factor-two rates, and preserves every complex eigenframe and physical time.

For $s>1$, set $s'=s/(s-1)$, $K=ss'$, $\theta=1/s$,
$G=D^{1/(2s)}$, $M=GXG$, $T=\operatorname{Tr}M^s$ and $\rho=M^s/T$, where
$X\ne0$ is complex Hermitian PSD. Retain exactly

$$
\begin{gathered}
\alpha=A_s(\beta),\qquad
A_s(v)=\frac{K\sinh(v/(2s))\sinh(v/(2s'))}{v\sinh(v/2)},\quad A_s(0)=\tfrac12,\\
\mathcal E_s=\tfrac K4\operatorname{Tr}(M^{s-1}GL(X)G),\\
H_D=\operatorname{Tr}(M^s\log M^s)-T\log T-\operatorname{Tr}(M^s\log D),
\qquad \Phi_s(\rho)=\frac{\mathcal E_s-\alpha H_D}{T}.
\end{gathered}
\tag{498.2}
$$

Use $0\log0=0$. Every density is realized by
$X=G^{-1}\rho^{1/s}G^{-1}$, and $\Phi_s(D)=0$.

In any complex eigenframe $v_i$ of $M$, write $p_i=x_i^s$,
$w^j_{il}=|\langle v_i,J_jv_l\rangle|^2$ (target first), $z_j=e^{\beta_j}$,
$\gamma_j=K/[2(1+z_j)]$, $U_j=\gamma_jz_j^{1-\theta}$,
$V_j=\gamma_jz_j^\theta$, and $q_j=\gamma_j(z_j-1)-\alpha\beta_j$.
The directed energy cell and full normalized deficit are

$$
\begin{aligned}
&\gamma_j[z_jp_i+p_l-z_j^{1-\theta}p_i^{1-\theta}p_l^\theta
-z_j^\theta p_i^\theta p_l^{1-\theta}]w^j_{il},\\
&\Phi_s=c+\alpha S-R/T,\qquad S=\sum_i(p_i/T)\log(T/p_i),\\
&c=\sum_j\gamma_jz_j-\alpha\sum_j\log(1+z_j),\\
&R=\sum_{j,i,l}[U_jp_i^{1-\theta}p_l^\theta
+V_jp_i^\theta p_l^{1-\theta}+q_jp_l]w^j_{il}.
\end{aligned}
\tag{498.3}
$$

All reward coefficients are nonnegative. If $t_B=\tanh(B/2)$, then

$$
0\le R/T\le m[K(1+t_B)/4+t_B].
\tag{498.4}
$$

For every positive ratio $r$, each of the two mixed-cell derivatives

$$
(1-\theta)U_jr^\theta+\theta V_jr^{1-\theta},\qquad
\theta U_jr^{1-\theta}+(1-\theta)V_jr^\theta
$$

is at least $g_j\sqrt r$, where

$$
g_j=2\sqrt{\theta(1-\theta)U_jV_j}
=\frac{\sqrt K}{2\cosh(\beta_j/2)}
\ge g_*:=\frac1{\cosh(B/2)}.
\tag{498.5}
$$

Proof. The inherited native identification is III.Theorem 80.2 and all-real
(15.2); no unsigned jump is substituted at fixed input. Directly
$GJ_jG^{-1}=z_j^{-1/(2s)}J_j$ and the row/column sums of $w^j$ are
$1-n_i^j,n_l^j$, where $n_i^j=\langle v_i,N_jv_i\rangle$. Together with
$\log D=\sum_j[\beta_jN_j-\log(1+z_j)I]$, this proves (498.3), including
both entropy subtractions and the sign of $q_j$.
The inherited cap ordering is $0<\alpha\le A_s(\beta_j)\le1/2$.
For $z>1$,

$$
A_s(\log z)\log z
=\frac{K(z^\theta-1)(z^{1-\theta}-1)}{2(z-1)}
\le\frac{K(\sqrt z-1)^2}{2(z-1)}
\le\frac{K(z-1)}{2(z+1)}.
$$

Hence $0\le q_j\le\gamma_j(z_j-1)$, with zero fields by continuity.
Weighted Young and the row/column sums bound $R_j/T$ by
$\max\{(1-\theta)U_j+\theta V_j,\ \theta U_j+(1-\theta)V_j+q_j\}$.
Convexity of $z^\theta$ and $z^{1-\theta}$ in their exponents bounds
the first entry by $\gamma_jz_j$ and the second by
$\gamma_j[z_j+2\theta(1-\theta)(z_j-1)]
=K(1+\tanh(\beta_j/2))/4+\tanh(\beta_j/2)$, proving (498.4).
Finally $U_jV_j=\gamma_j^2z_j$ and $\theta(1-\theta)=1/K$ give (498.5)
by AM--GM for every $r>0$. For a loop $i=l$, the two argument derivatives
sum to $U_j+V_j\ge2g_j$, exactly matching the weight $2w^j_{ii}$.
Tied masses have $r=1$ and cause no exception. $\square$

**Theorem 498.2 (paired Markov floor without an inverse-power penalty).**
Fix $1<a\le s\le b<\infty$ and the parameters of Lemma 498.1. Put

$$
\begin{gathered}
K_*=\max\{a^2/(a-1),b^2/(b-1)\},\quad
\mathfrak M=m[K_*(1+t_B)/4+t_B]+\tfrac12\log d,\\
t=\lceil2m\log(2d)\rceil,\quad A=2t,\quad
B_0=1+\frac{\mathfrak M+1}{2mg_*},\quad E=2A\log(2eAB_0).
\end{gathered}
\tag{498.6}
$$

Every global minimizer of $\Phi_s$ over all complex densities is faithful and

$$
\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge e^{-E},
\qquad \lambda_{\min}(\rho)\ge e^{-E}/d.
\tag{498.7}
$$

The same bounds hold for every faithful density stationary under all
fixed-frame spectral variations. At fixed $a,b,B$, $E=O(m^2\log(m+1))$.
There is no factor $1/\delta$, $\delta=\min(1/b,1-1/a)$, in (498.6);
$K_*$ still depends on the exponent band. No endpoint or unbounded-field
uniformity is asserted.

Proof. We use the inherited native tracial gap one (IX.Theorem 474.4),
in its exact Hilbert--Schmidt form

$$
\operatorname{Tr}(F L_{\mathrm{tr}}(F))
\ge\|F-\operatorname{Tr}(F)I/d\|_{\mathrm{HS}}^2,\qquad
L_{\mathrm{tr}}=\sum_j(K_{J_j}+K_{J_j^*}).
\tag{498.8}
$$

It concerns these same signed jumps. It is not a nontracial mixing premise.
For completeness, the inherited Pauli calculation is diagonal: if the
$i$-th Pauli factor is $X$ or $Y$, the $i$-th summand contributes eigenvalue
$1$; if it is $I$ or $Z$, it contributes $1-\chi_i$ or $1+\chi_i$,
respectively, where $\chi_i\in\{-1,1\}$ is the parity sign from that jump's
string. A word containing $X$ or $Y$ has total eigenvalue at least $1$;
otherwise $\chi_i=1$ and each $Z$ contributes $2$. Only the identity has
eigenvalue zero. This proves (498.8) for every sign pattern.
In particular every proper nonzero support projection has a positive
crossing to its whole kernel. Opening all zero roots to $\epsilon>0$
in (498.3) therefore changes $\Phi_s$ by
$-c_1\epsilon-c_2\epsilon^{s-1}
+o(\epsilon+\epsilon^{s-1})$ with $c_1,c_2>0$.
Pure and normalization terms are $O(\epsilon^s)$, and the entropy term is
$O(\epsilon^s|\log\epsilon|)$. This descends for every $s>1$.
Continuity and compactness give a minimizer, and all minimizers are faithful.

At any faithful spectral stationary density, rescale $p_{\max}=1$, set
$\ell=\log(1/p_{\min})$, and keep a fixed complex eigenframe. Homogeneity
allows every positive diagonal mass to vary, also at repeated spectra.
Differentiating (498.3) gives exactly

$$
\partial_iR=R/T+\alpha[\log(T/p_i)-S]\le\mathfrak M+\ell/2.
\tag{498.9}
$$

Define $W_{il}=\sum_j(w^j_{il}+w^j_{li})$, whose row sum is exactly $m$,
including the loops twice. With $u_i=\sqrt{p_i}$, pair both derivatives
of each incident cell using (498.5), and discard only nonnegative $q_j$
derivatives. For every $i$ this gives

$$
g_*(Wu)_i\le u_i\partial_iR
\le(\mathfrak M+\ell/2)u_i.
\tag{498.10}
$$

All ratios, including those below one, and all loops are included here.
The choice of frame at a repeated eigenvalue requires no differentiation
of eigenvectors.

For real $f_i$ and $F=\sum_i f_i|v_i\rangle\langle v_i|$, the exact Dirichlet identity is

$$
f^\top(mI-W)f=\operatorname{Tr}(F L_{\mathrm{tr}}(F))
=\tfrac12\sum_{i,l}W_{il}(f_i-f_l)^2.
$$

Thus (498.8) makes $P=(I+W/m)/2$ a symmetric lazy stochastic matrix with
mean-zero spectrum in $[0,1-1/(2m)]$. For the $t$ in (498.6),
$\|P^t-\mathbf1\mathbf1^\top/d\|_2\le e^{-t/(2m)}\le1/(2d)$;
in particular every entry of $P^t$ is at least $1/(2d)$.
From (498.10),

$$
Pu\le C_\ell u,\qquad
C_\ell=\tfrac12+\frac{\mathfrak M+\ell/2}{2mg_*}
\le B_0(1+\ell).
$$

Positivity permits iteration. At an index minimizing $u$ one maximum
entry is $1$, so
$1/(2d)\le(P^tu)_i\le[B_0(1+\ell)]^t e^{-\ell/2}$.
Since $\log(2d)\le t$, this implies
$\ell\le A\log(eB_0(1+\ell))$.
For $y=\ell/A$, $A\ge1$, use $1+Ay\le A(1+y)$ and
$\log(1+y)\le\log2+y/2$ to obtain
$y\le2\log(2eAB_0)$. This proves (498.7), since
$\lambda_{\min}=p_{\min}/T$ and $T\le d$.
Finally $t=\lceil2m(m+1)\log2\rceil$, $\mathfrak M=O(m)$ and
$B_0=O(1)$ on fixed bands. The stated dimension order follows. $\square$

**Corollary 498.3 (exact compact criterion; unchanged physical clock).**
For $q=e^{-E}$, the original all-state inequality at each fixed parameter
tuple is equivalent to $\Phi_s\ge0$ on

$$
\mathcal C_q=\{\rho\succeq0:\operatorname{Tr}\rho=1,\
\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge q\}.
\tag{498.11}
$$

If this compact check has equality exactly at $D$, the only nonzero equality
inputs are $X=cI$, $c>0$, and every nonzero singular input is strictly
positive. Indeed every negative global minimum, and every zero under
nonnegativity, is a global minimizer and hence lies in $\mathcal C_q$;
whole-kernel descent excludes singular zeros. This supplies a reduction,
not the missing compact sign certificate.

The norm remains $N_p(X)=\|D^{1/(2p)}XD^{1/(2p)}\|_p$ and the clock remains

$$
B_p(\beta)=\frac{\sinh((1-1/p)\beta/2)}{\sinh(\beta/(2p))},\quad
B_p(0)=p-1,\qquad
\tau(p,r,\beta)=\tfrac12\log\frac{B_r(\beta)}{B_p(\beta)},\quad 1<p\le r.
\tag{498.12}
$$

In particular direct norm differentiation gives

$$
\left.\frac{d}{d\eta}\log N_{s+\eta}
(e^{-\tau(s,s+\eta,\beta)L}X)\right|_{\eta=0}
=-\frac{\Phi_s(\rho)}{s^2\alpha}.
$$

Certificates of (498.11) throughout an exponent interval would integrate to
the original positive-input contraction on that interval. This append
provides no new global sign or norm/time certificate.

Jinsong Wu retains the original model and conjecture credit:
[Wu v1, Remark 3.15 and (3.54)--(3.55)][wu498-wu]. The inherited
[III.Theorem 80.2][wu498-III], [all-real Lemmas 3.1--3.2 and (15.2)][wu498-real],
and [IX.Theorem 474.4][wu498-IX] supply native identification, cells, cap
ordering and the tracial gap. Cubic Proposition 34.4/Corollary 34.5, the
commuting counterpart in §39, and the separately prepared §497 retain their
support-opening and minimizer-floor priority. No new tracial gap is claimed.
The existing local theorem (all-real Theorem 15.1) and Wu's established
tracial and crossing-exponent cases retain their prior scope.

Production context: this preparation uses the theory-volume-template skill
inside the runner's consensus-rnd:sshx isolated Codex CLI implementation
envelope. The supplied December 11 author of the three
wu-expanding-cuts files contributes the cut extension and eigenlabel Markov
argument; the separate wu-many-mode-minimizer/proof.txt, §6, contributes
the paired AM--GM derivative and its sharpened reward bound. The recorded
independent auditor approved the basic Markov floor, not the subsequent
paired note. This isolated implementation separately rederived
(498.3)--(498.10) and checked loops and repeated spectra, then combined the
two proofs serially. Supplementary checks passed in 80 exact rational
coefficient cases and 300 native matrix cases across all 75 sign patterns
through four modes, with complex frames and tied masses. These finite
falsification checks support the analytic proof, not global sign or
stationarity certification. No new delegation or Pro consultation occurred; model
family independence of the supplied roles is not established. Exact input
hashes and audit scope are recorded in the accompanying implementation
result. These are ordinary analytic proofs, classified repo-derived, with
no exhaustive external-priority, Lean/kernel, frozen or official acceptance
claim.

The first remaining gap is to prove sign and equality on the nonlocal
portion of $\mathcal C_q$ for unrestricted complex densities and native
signs; already the general two-CAR four-root interior remains open here.
IX.§475 blocks the proposed unrestricted conditional induction and is not a
premise of this proof. The floor locates a possible negative minimum; it
does not determine its sign or resolve Wu's Conjecture 3.14.

[wu498-pin]: https://github.com/the-omega-institute/trureturing-source-theories/blob/9b09f74bd7483c8c139af469d28445f55bd98b6e/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
[wu498-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu498-III]: https://github.com/the-omega-institute/trureturing-source-theories/blob/9b09f74bd7483c8c139af469d28445f55bd98b6e/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#80-signed-wick-generator-and-the-two-occupation-gauges
[wu498-real]: https://github.com/the-omega-institute/trureturing-source-theories/blob/9b09f74bd7483c8c139af469d28445f55bd98b6e/docs/develop/theory/ContextualSpacetimeQuantum/WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md
[wu498-IX]: https://github.com/the-omega-institute/trureturing-source-theories/blob/9b09f74bd7483c8c139af469d28445f55bd98b6e/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IX.md

## 追加锚（本行以下为增补区）


## 499. Native minimizer stationarity and curvature, with a faithful two-CAR exclusion

This append continues §498 at Theory revision
[`88a0f6fefcc0336b510499074308610a5435762b`][wu499-pin]. It renders the
supplied December 11 `wu-minimal-sign/proof.txt`, Theorems 1–3, together
with the limited independent approval in `wu-curvature-audit/audit.txt`.
Theorem 499.1 is the native spectral second-variation formula; Theorem
499.2 transfers the exact global minimum to faithful full-matrix
stationary points with nonnegative constrained Hessian; Theorem 499.3
excludes a specified faithful two-CAR region by an explicit negative
second variation. Existing text and claims, including §498, are not
revised. Global sign and equality remain outstanding.

### 499.A. Original quantifiers, physical normalization and inherited credit

Jinsong Wu's [arXiv:2610.33686v1, Conjecture 3.14][wu499-wu] concerns a
$q$-Araki–Woods Ornstein–Uhlenbeck semigroup with $\|A\|<\infty$ and asserts,
for every $1<p\le r<\infty$, the sharp equivalence

$$
\|\Phi_t\|_{p\to r}\le1
\quad\Longleftrightarrow\quad
e^{-2t}\le\frac{B_p(\beta)}{B_r(\beta)}.
$$

Remark 3.15 proposes the sufficient inequality (3.54), with coefficient
(3.55), for every finite signed-spin system, every choice of commutation
signs, every real $s>1$, and every positive invertible input with
$1\le\mu_j^4\le e^\beta$. Wu already establishes the crossing range
$p\le2\le r$ and the tracial case. Those results and the original model
and conjecture retain Wu's credit. The statements below do not discharge
the remaining quantifiers of Remark 3.15 or Conjecture 3.14.

Use $m\ge1$, $d=2^m$, arbitrary
$\varepsilon_{ij}=\varepsilon_{ji}\in\{-1,1\}$ for $i\ne j$, and the full
finite-field range $0\le\beta_j\le\beta\le B<\infty$, with
$z_j=e^{\beta_j}=\mu_j^4$. Trace is ordinary trace and logarithms are
natural. On occupation coordinates put

$$
\begin{aligned}
e&=|0\rangle\langle1|,\qquad N=e^*e,\qquad Z=I-2N,\\
J_j&=\left(\prod_{i<j:\,\varepsilon_{ij}=-1}Z_i\right)e_j,
\qquad N_j=J_j^*J_j,\qquad Q_j=I-N_j,\\
D&=\bigotimes_{j=1}^m\frac{\operatorname{diag}(1,z_j)}{1+z_j},\\
\mathcal K_V(X)&=\tfrac12\{V^*V,X\}-V^*XV,\qquad
L=\sum_j\frac{2}{1+z_j}(\mathcal K_{J_j}+z_j\mathcal K_{J_j^*}).
\end{aligned}
\tag{499.1}
$$

This is the native degree generator in §498's forward gauge, with
rate-one coherence and rate-two population normalization. Wu's backward
Wick jumps $A_j=e_j\prod_{k>j:\,\varepsilon_{jk}=-1}Z_k$ are conjugate
to these jumps by

$$
C|x\rangle=(-1)^{\sum_{i<j:\,\varepsilon_{ij}=-1}x_ix_j}|x\rangle.
$$

Here $C=C^*=C^{-1}$ commutes with $D$. Simultaneously conjugating
$\rho$ and $X$ by $C$ transports every assertion to the original Wick
frame. No signed jump is replaced by an unsigned one at fixed input.

For every real $s>1$, write $s'=s/(s-1)$, $\theta=1/s$,
$K=s^2/(s-1)=ss'$, and set

$$
\begin{aligned}
G&=D^{1/(2s)},\quad M=GXG,\quad T=\operatorname{Tr}M^s,
\quad \rho=M^s/T,\\
\alpha=\alpha_s=A_s(\beta)
&=\frac{K\sinh(\beta/(2s))\sinh(\beta/(2s'))}
{\beta\sinh(\beta/2)},\qquad A_s(0)=\tfrac12,\\
E_s(X)&=\frac K4\operatorname{Tr}[M^{s-1}G L(X)G],\\
H_D(X)&=\operatorname{Tr}(M^s\log M^s)-T\log T
-\operatorname{Tr}(M^s\log D),\\
\Phi_s(\rho)&=\frac{E_s(X)-\alpha H_D(X)}{T}.
\end{aligned}
\tag{499.2}
$$

The two entropy subtractions and the factor $ss'/4$ are retained.
Every density is realized by $X=G^{-1}\rho^{1/s}G^{-1}$, with $T=1$;
faithful densities give actual positive invertible inputs. The functional
extends continuously to all densities, and $\Phi_s(D)=0$.

In any complex eigenframe $\rho=U\operatorname{diag}(p_i)U^*$, with
$\sum_i p_i=1$, use target index first and define

$$
\begin{aligned}
w^j_{il}&=|(U^*J_jU)_{il}|^2,\qquad
\gamma_j=\frac{K}{2(1+z_j)},\\
U_j&=\gamma_jz_j^{1-\theta},\quad V_j=\gamma_jz_j^\theta,
\quad q_j=\gamma_j(z_j-1)-\alpha\beta_j,\\
c&=\sum_j\gamma_jz_j-\alpha\sum_j\log(1+z_j),
\qquad S=-\sum_i p_i\log p_i,\\
R&=\sum_{j,i,l}
\left[U_jp_i^{1-\theta}p_l^\theta
+V_jp_i^\theta p_l^{1-\theta}+q_jp_l\right]w^j_{il},\\
\Phi_s&=c+\alpha S-R.
\end{aligned}
\tag{499.3}
$$

$U_j$ is a scalar; $U$ is the eigenframe. The exact reward identity and
nonnegativity of its coefficients are inherited from Lemma 498.1,
using the coefficient ordering of all-real Lemmas 3.1–3.2. In particular
the weights come from one common complex frame and the literal jumps;
they are never treated as independently attainable transition tables.
For clarity, the actual transformed generator for mode $j$ is

$$
\begin{aligned}
\mathcal B_j(M)
&=a_j\{N_j,M\}+b_j\{Q_j,M\}
-2a_jt_jJ_j^*MJ_j-2a_jt_j^{s-1}J_jMJ_j^*,\\
a_j&=(1+z_j)^{-1},\quad b_j=z_j/(1+z_j),\quad t_j=z_j^\theta.
\end{aligned}
$$

Indeed $GJ_jG^{-1}=t_j^{-1/2}J_j$. Contracting
$(K/4)\operatorname{Tr}M^{s-1}\mathcal B_j(M)$ gives the directed cell
$\gamma_j[z_jp_i+p_l-z_j^{1-\theta}p_i^{1-\theta}p_l^\theta
-z_j^\theta p_i^\theta p_l^{1-\theta}]w^j_{il}$.
The row and column sums of $w^j$ are respectively the empty occupation
of label $i$ and occupied occupation of label $l$. Combining them with
$\log D=\sum_j[\beta_jN_j-\log(1+z_j)I]$ proves (499.3).

Theorem 498.2 supplies existence, faithfulness and the quantitative
spectral floor for every global minimizer, without assuming its sign.
Its paired derivative/Markov argument and whole-kernel descent are prior
results, not contributions of this append. All-real (15.2) and
III.Theorem 80.2 supply native signed-Wick identification; IX.Theorem
474.4 supplies the same-jump tracial gap. The local Gibbs theorem
(all-real Theorem 15.1) is not used as a global theorem. Equal-actual-odds
two-CAR cubic Theorem 33.1 retains its existing positivity scope, which
does not include the unequal fields and entire real interval below.
The §497 obstruction to lossless cubic transport and the IX.§475
obstruction to unrestricted conditional induction remain in force.

### 499.B. All eigenlabel variations and the exact global-minimum reduction

**Theorem 499.1 (native entropy–spectral-cut curvature filter).**
For every system in (499.1), every real $s>1$, every faithful complex
density, every complex eigenframe, and every real vector $f$ satisfying
$\sum_i p_if_i=0$, the trace-one affine density path

$$
\rho(t)=U\operatorname{diag}(p_i(1+tf_i))U^*
$$

is positive for sufficiently small $|t|$, and

$$
\begin{aligned}
\left.\frac{d^2}{dt^2}\Phi_s(\rho(t))\right|_{t=0}
&=\sum_{j,i,l}c^j_{il}(f_i-f_l)^2-\alpha\sum_i p_if_i^2,\\
c^j_{il}
&=\frac{z_j^{1-\theta}p_i^{1-\theta}p_l^\theta
+z_j^\theta p_i^\theta p_l^{1-\theta}}{2(1+z_j)}w^j_{il}.
\end{aligned}
\tag{499.4}
$$

Every faithful local minimum must have this form nonnegative for all
such $f$ and all eigenframes. Equivalently, for each frame,

$$
\begin{aligned}
C_{il}&=\sum_j(c^j_{il}+c^j_{li})\ (i\ne l),\quad C_{ii}=0,\\
\mathsf H&=\operatorname{diag}(C\mathbf1)-C
-\alpha[\operatorname{diag}(p)-pp^\top]\succeq0,
\qquad \mathsf H\mathbf1=0.
\end{aligned}
$$

For every spectral subset $A$, writing $a=\sum_{i\in A}p_i$, a local
minimum therefore satisfies the cut inequality

$$
\sum_{j,\,i\in A,\,l\notin A}(c^j_{il}+c^j_{li})
\ge\alpha a(1-a).
\tag{499.5}
$$

Loops, all eigenlabel directions, either orientation, and repeated
eigenvalues are included; within any repeated eigenspace the frame can
be chosen arbitrarily.

Proof. For positive $u,v$ and $0<\tau<1$, direct differentiation gives

$$
\left.\frac{d^2}{dt^2}
[(u(1+tf))^{1-\tau}(v(1+tg))^\tau]\right|_{t=0}
=-\tau(1-\tau)u^{1-\tau}v^\tau(f-g)^2.
$$

The constant and $q_jp_l$ terms have zero second derivative. The entropy
term contributes $-\alpha\sum_i p_if_i^2$. Since
$K\theta(1-\theta)=1$, (499.3) gives (499.4), with no extra factor of
two or change of clock. No eigenvector differentiation is involved.
Subtracting the $p$-mean from any $f$ leaves the energy form invariant
and makes its entropy part
$f^\top[\operatorname{diag}(p)-pp^\top]f$. Symmetrizing the directed
coefficients gives $\mathsf H$, and $f=\mathbf1_A-a\mathbf1$ gives
(499.5). A local minimum on a two-sided admissible affine path has
nonnegative second derivative. At a tie, a fixed frame still defines
such a path. Loops contribute zero because $f_i-f_i=0$. $\square$

Cut tests are necessary subtests of spectral Hessian positivity.
Spectral positivity is itself a necessary subtest of the full matrix
Hessian condition; neither implication is reversed here.

**Theorem 499.2 (stationarity/curvature reduction of the exact global minimum).**
Fix any original finite system and any closed exponent band
$1<a\le s\le b<\infty$, with $0\le\beta_j\le\beta\le B<\infty$.
Use exactly the floor of Theorem 498.2:

$$
\begin{aligned}
K_*&=\max\{a^2/(a-1),b^2/(b-1)\},\qquad g_*=(\cosh(B/2))^{-1},\\
M_*&=m[K_*(1+\tanh(B/2))/4+\tanh(B/2)]+\tfrac12\log d,\\
t_*&=\lceil2m\log(2d)\rceil,\qquad A_*=2t_*,\\
B_0&=1+\frac{M_*+1}{2mg_*},\qquad
E=2A_*\log(2eA_*B_0),\qquad q=e^{-E}.
\end{aligned}
\tag{499.6}
$$

Here $e$ inside the logarithm is Euler's number. Put

$$
\mathcal C_q=\{\rho\succeq0:\operatorname{Tr}\rho=1,\
\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge q\}.
$$

Define $\mathcal K_q\subseteq\mathcal C_q$ by the two full constrained
conditions

$$
\begin{gathered}
D\Phi_s(\rho)[H]=0
\quad\text{for every }H=H^*,\ \operatorname{Tr}H=0,\\
D^2\Phi_s(\rho)[H,H]\ge0
\quad\text{for every }H=H^*,\ \operatorname{Tr}H=0.
\end{gathered}
\tag{499.7}
$$

Then $\mathcal K_q$ is nonempty and compact, and exactly

$$
\min_{\rho\succeq0,\,\operatorname{Tr}\rho=1}\Phi_s(\rho)
=\min_{\rho\in\mathcal K_q}\Phi_s(\rho).
\tag{499.8}
$$

Every member satisfies (499.4)–(499.5) in every eigenframe. Global
nonnegativity is equivalent to nonnegativity on $\mathcal K_q$.
If the latter has equality only at $D$, the same holds globally;
the only nonzero equality inputs are $X=cI$, $c>0$, and all nonzero
singular inputs have strictly positive deficit. These sign and equality
premises are conditional and are not established here.

Proof. By Theorem 498.2, every global minimum exists, is faithful, and
has the floor (499.6). It is an interior constrained critical point
with nonnegative full constrained Hessian. Thus every global minimizer
belongs to $\mathcal K_q$, proving nonemptiness and one inequality of
(499.8); the inclusion $\mathcal K_q\subseteq\{\text{all densities}\}$
proves the other. This does not assert that every member is a minimum.

On $\mathcal C_q$, $\rho\succeq(q/d)I$, so full first and second
derivatives are continuous. The scalar-gradient condition and full
Hessian positive semidefiniteness are closed conditions in a fixed real
basis of Hermitian trace-zero matrices. Hence $\mathcal K_q$ is compact,
including ties, without continuously choosing eigenframes. Restriction
to commuting variations gives Theorem 499.1 in every frame. Under
nonnegativity, any zero is a global minimum and hence belongs to
$\mathcal K_q$; inherited whole-kernel descent excludes singular zeros.
$\rho=D$ corresponds to $X=I$ at $T=1$ and to its positive scalar ray
under homogeneous rescaling. The zero input is a separate trivial
homogeneous equality. $\square$

The first condition in (499.7) keeps all off-diagonal, including
imaginary, matrix variations. Explicitly, let
$\mathcal P_{r,\rho}(A)=D(\rho^r)[A]$ for $0<r<1$.
In a $\rho$-eigenframe it is the Schur multiplier

$$
\frac{p_i^r-p_l^r}{p_i-p_l},\qquad
\text{with tie limit }rp_i^{r-1}.
$$

It is self-adjoint for the real trace pairing. Put
$C_0=\sum_j\gamma_j(z_jQ_j+N_j)+\alpha\log D$. A representative
matrix gradient on the trace-one affine space is

$$
\begin{aligned}
\nabla\Phi_s={}&C_0-\alpha(\log\rho+I)\\
&-\sum_jU_j\bigl\{
\mathcal P_{1-\theta,\rho}(J_j\rho^\theta J_j^*)
+\mathcal P_{\theta,\rho}(J_j^*\rho^{1-\theta}J_j)\bigr\}\\
&-\sum_jV_j\bigl\{
\mathcal P_{\theta,\rho}(J_j\rho^{1-\theta}J_j^*)
+\mathcal P_{1-\theta,\rho}(J_j^*\rho^\theta J_j)\bigr\}.
\end{aligned}
\tag{499.9}
$$

The chain rule, cyclic trace and self-adjointness of $\mathcal P$ give
this formula directly; changing an ambient extension can add a scalar
multiple of $I$, immaterial to the condition
$\nabla\Phi_s=\lambda I$. The diagonal equation is §498's spectral
stationarity equation, while off-diagonal entries impose eigenframe
stationarity. Differentiating (499.9) computes the full Hessian.
Neither condition in (499.7) is replaced by a fixed-frame test.

### 499.C. A negative second variation at the actual unequal two-CAR fields

Use exactly two CAR modes in order $00,01,10,11$, warm coordinate first:

$$
\begin{gathered}
J_w=e\otimes I,\qquad J_c=Z\otimes e,\qquad
(\beta_w,\beta_c)=(3\log2,12\log2),\qquad\beta=12\log2,\\
(z_w,z_c)=(8,4096),\qquad
D=\operatorname{diag}(1,4096,8,32768)/36873,\\
P_0=I\otimes\frac{I+e+e^*}{2}.
\end{gathered}
\tag{499.10}
$$

The cold jump retains its minus sign on the warm-occupied block.
The backward Wick jumps $e\otimes Z,I\otimes e$ are transported to
(499.10) by $C=\operatorname{diag}(1,1,1,-1)$, which commutes with $D$.
These are physical fields, not auxiliary temperatures or root odds.

**Theorem 499.3 (faithful complex cold-coherence-cut exclusion).**
For every real $s\in[3,6]$, every faithful complex density $\rho$ with
$\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge1/2$, and every rank-two
spectral projection $P$ of $\rho$ such that

$$
\|P-P_0\|_{\mathrm{HS}}\le\frac1{100},
\tag{499.11}
$$

put $a=\operatorname{Tr}(\rho P)$ and $H_\rho=\rho(P-aI)$. Then
$H_\rho=H_\rho^*$, $\operatorname{Tr}H_\rho=0$,
$[\rho,H_\rho]=0$, and the full native deficit has the strict second
variation

$$
\left.\frac{d^2}{dt^2}\Phi_s(\rho+tH_\rho)\right|_{t=0}
<-\frac1{400}.
\tag{499.12}
$$

Consequently no such density is a local or global minimum. No
stationarity assumption is needed. Repeated spectra are allowed: at
a tie, $P$ means any commuting rank-two projection satisfying (499.11),
including a subprojection within a repeated eigenspace. The endpoints
$s=3,6$, ratio $1/2$, and distance $1/100$ are included.

Proof. Choose any common complex eigenframe for $\rho$ and $P$ and
take $f=\mathbf1_A-a\mathbf1$ in (499.4). Put
$h_j(s)=(z_j^\theta+z_j^{1-\theta})/[2(1+z_j)]$. Both weighted
geometric means in $c^j_{il}$ are at most $p_{\max}$, so

$$
\sum_{j,i,l}c^j_{il}(f_i-f_l)^2
\le p_{\max}\sum_jh_j(s)\|[P,J_j]\|_{\mathrm{HS}}^2.
\tag{499.13}
$$

The identity
$\sum_{i,l}|(U^*JU)_{il}|^2(\mathbf1_A(i)-\mathbf1_A(l))^2
=\|[P,J]\|_{\mathrm{HS}}^2$ is exact in every complex frame.
Thus the bound uses physically attained weights.

There are four positive masses, each at least $p_{\max}/2$. Hence
$p_{\max}\le2/5$. Each side of a rank-two cut has mass at least $1/3$:
if $p_{\max}\ge1/3$, each side contains two masses at least
$p_{\max}/2$; if $p_{\max}\le1/3$, its complement has mass at most
$2p_{\max}\le2/3$. Therefore $a(1-a)\ge2/9$.

For $\theta\in[1/6,1/3]$, convexity and symmetry of
$z^\theta+z^{1-\theta}$ put its maximum at $\theta=1/6$ for $z>1$.
Consequently

$$
h_c(s)\le\frac{4+1024}{2\cdot4097}=\frac{514}{4097},
\qquad h_w(s)\le\frac12.
$$

Direct multiplication of the signed matrices gives
$[P_0,J_w]=0$ and $\|[P_0,J_c]\|_{\mathrm{HS}}=1$.
For $F=P-P_0$, $\|[F,J_j]\|_{\mathrm{HS}}\le2\|F\|_{\mathrm{HS}}$
because $\|J_j\|_{\mathrm{op}}=1$. Thus

$$
\|[P,J_w]\|_{\mathrm{HS}}\le\frac1{50},\qquad
\|[P,J_c]\|_{\mathrm{HS}}\le\frac{51}{50}.
$$

To bound $\alpha_s$ on the entire real interval, put $b_0=\beta/2$.
Then

$$
\alpha(\theta)=
\frac{[\sinh(b_0\theta)/\theta]
[\sinh(b_0(1-\theta))/(1-\theta)]}{\beta\sinh b_0}.
$$

For $g(u)=b_0\coth(b_0u)-1/u$,
$g'(u)=1/u^2-b_0^2/\sinh^2(b_0u)>0$. Hence
$\partial_\theta\log\alpha=g(\theta)-g(1-\theta)<0$ below $1/2$,
so $\alpha_s\ge\alpha_3$. At the exact cap in (499.10),

$$
\alpha_3=\frac{255}{1456\log2}>rac{1275}{5096}>\frac14,
$$

using $\log2<7/10$. Combining these estimates with (499.4) and
(499.13) gives

$$
\begin{aligned}
\Phi_s''
&\le\frac25\left[\frac{514}{4097}
\left(\frac{51}{50}\right)^2+\frac1{5000}\right]
-\alpha_s\frac29\\
&<-\frac{3541}{1084500}<-\frac1{400},\\
\frac1{18}-\frac25\left[\frac{514}{4097}
\left(\frac{51}{50}\right)^2+\frac1{5000}\right]
&=\frac{3541}{1084500},\qquad
\frac{3541}{1084500}-\frac1{400}=\frac{3319}{4338000}>0.
\end{aligned}
\tag{499.14}
$$

This proves the strict bound and excludes minima on the full stated
continuum, including all weak hypothesis boundaries. $\square$

No unaccounted equality can occur in (499.12). The mass-bound extremizers
are permutations of $(2/5,1/5,1/5,1/5)$ and, for cut variance, of
$(1/3,1/3,1/6,1/6)$ with the low or high pair in the cut; these do not
coincide. The cold coefficient maximum is at $s=6$, while the lower
bound for $\alpha_s$ occurs at $s=3$. The conservative strict margin
already suffices without simultaneous saturation. General nonconstant
zero directions of (499.4) are not classified: constant $f$ is the
unavoidable null direction, and an empty or full cut gives $0=0$.

### 499.D. Exact fixtures, replay and descent at the unchanged clock

The first-order fixed-frame equation used for §498's floor alone does
not imply the new cut condition. Let
$H_2=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and
$U_0=H_2\otimes H_2$. At $\rho=I/4$ in this frame, every jump has
row and column squared norms $1/2$ and every diagonal occupation is
$1/2$. All mixed-reward partial derivatives and occupation contributions
are therefore constant across labels, giving the exact first-order
spectral equation for every $s>1$. The cold Hadamard-zero columns
give $P_0$, and Theorem 499.3 gives a negative Hessian direction on
$[3,6]$. This point fails full matrix stationarity (499.9); no
strictness relative to that full condition alone is claimed.

For completeness, its cold occupation coefficient at every $s>1$ is
strictly negative. With $z=4096$, $x=z^\theta$, $y=z^{1-\theta}$,
$A_\theta=1+\theta(z-1)$, $B_\theta=z-\theta(z-1)$, and
$\gamma=K/[2(1+z)]$, that coefficient is

$$
-\gamma(z-1)+(1-2\theta)\gamma(y-x)+\alpha\beta
=\gamma\frac{2z}{z-1}
\left(2-\frac{A_\theta}{x}-\frac{B_\theta}{y}\right)<0.
$$

Indeed $xy=z$ and
$A_\theta B_\theta=z+\theta(1-\theta)(z-1)^2>z$; AM–GM proves the
strict sign. Thus spectral stationarity has not been promoted to
matrix stationarity.

A genuinely complex, noncommuting, four-distinct-root fixture is

$$
\begin{aligned}
v&=\tfrac12(1,1,1,i)^\top,\qquad
\zeta=\frac{999999-2000i}{1000001},\\
V&=I+(\zeta-1)vv^*,\qquad U=VU_0,\\
T_0&=40^6+39^6+38^6+37^6=13191406554,\\
p&=(40^6,39^6,38^6,37^6)/T_0,\\
\rho&=U\operatorname{diag}(p)U^*,\qquad
P=U\operatorname{diag}(1,0,1,0)U^*.
\end{aligned}
\tag{499.15}
$$

$U_0$ has rational entries $\pm1/2$, and $|\zeta|=1$ makes $V,U$
exactly unitary. The masses are positive and distinct, with ratio
$(37/40)^6>1/2$. Since
$U_0\operatorname{diag}(1,0,1,0)U_0^*=P_0$,

$$
\|P-P_0\|_{\mathrm{HS}}^2
\le8|\zeta-1|^2=\frac{32}{1000001}<\frac1{10000}.
$$

Exact matrix calculation gives the sharper value $3/2000002$, a nonzero
imaginary entry of $\rho$, and $[\rho,D]\ne0$. Positivity and physical
attainability follow from the displayed diagonalization and Gibbs
congruence. For the band $[3,6]$, the inherited constants give
$E>\log2$, so $q<1/2$. Thus this fixture belongs to $\mathcal C_q$,
and an actual neighborhood, continuing the separated spectral cut,
has distinct complex roots and satisfies the strict hypotheses. The
excluded region is far from the Gibbs ratio $1/32768$. Some points may
already lie in earlier positivity sectors; no disjointness or new
all-state positivity assertion is made.

The unchanged author `replay.py` has 35 exact checks; the supplied
independent `independent_replay.py` has 57. The audit reran the author
code from a byte-identical copy and obtained exactly the saved JSON.
The independent calculation uses the literal signed generator and
Gibbs sandwich at $s=3$, where $G$ up to its cancelling scalar is
$\operatorname{diag}(1,4,\sqrt2,4\sqrt2)$, and compares (499.9)'s energy
gradient in all 15 trace-zero Hermitian directions, including all six
imaginary off-diagonal directions. Both calculations give the exact
fixture energy curvature and cut variance

$$
\frac{1770083648601058235871971}{216181202968709394674606952},
\qquad
\frac{10810485607133916320}{43503301718228538729},
$$

and, using $\alpha_3>1/4$, the strict upper bound for $\Phi_3''$

$$
-\frac{76906349705539904883756909393177113}
{1425867068846518682915991421993381704}<-\frac1{400}.
$$

The replay arithmetic is rational, Gaussian-rational and exact radical
algebra, with rational logarithm enclosures; no floating-point assertion
certifies these signs. For $y=(u-1)/(u+1)$, $u\ge1$, the enclosure used is

$$
L_n=2\sum_{k=0}^{n-1}\frac{y^{2k+1}}{2k+1}
\le\log u\le
L_n+\frac{2y^{2n+1}}{(2n+1)(1-y^2)}.
$$

At $u=2$, the author's $n=16$ enclosure is exactly

$$
\frac{10222343103897452720952704}{14747723702258348925112275}
\le\log2\le
\frac{122668117246769434822000523}{176972684427100187101347300}
<\frac7{10}.
$$

The finite checks support the analytic continuum proof; replay at
$s=3$ is not a replacement for that proof. To reproduce without changing
the preserved evidence, run byte-identical copies of `replay.py` and
`independent_replay.py` using `python3 -B` in a writable replay directory.
The independent script expects the preserved `wu-minimal-sign/proof.txt`
and `replay.py` in its sibling directory; retain that layout or provide
those exact bytes when replaying. The publication envelope records the
original paths, hashes, and the layout to preserve, including both
saved outputs. This rendering stage does not rerun or modify them.

Negative curvature does not assert a negative value of the deficit.
At the same fields, $s=3$, $\rho=I/4$, $P=P_0$, direct evaluation gives

$$
\begin{aligned}
E_3/T&=\frac38+\frac98\frac{3825}{4097},\\
H_D/T&=2\log3+\frac52\log2+\log(4097/4096),\\
\Phi_3''&=\frac{34}{4097}-\frac{\alpha_3}{4}<-\frac1{20},
\qquad \Phi_3>\frac{43}{100}>0.
\end{aligned}
$$

The independent replay certifies both strict inequalities by rational
logarithm enclosures. This is an actual positive native deficit with a
negative second variation, not a counterexample to (3.54).

There is nevertheless an exact descent transfer. For every state of
Theorem 499.3, $\rho(t)=\rho+t\rho(P-aI)$ has trace one and remains
positive for $|t|<1$, since its mass factors are $1+t(1-a)$ on $P$
and $1-ta$ on $I-P$. By (499.12) and Taylor's theorem, for sufficiently
small positive $t$,

$$
\frac{\Phi_s(\rho(t))+\Phi_s(\rho(-t))}{2}<\Phi_s(\rho).
$$

At least one endpoint descends; if the central value is negative, that
endpoint is also negative. Both endpoints are physically realized by
$X(t)=G^{-1}\rho(t)^{1/s}G^{-1}$ with the same fields, signs, exponent
and generator. This is an affine density path and generally a nonlinear
observable path. No uniform step size or invariance of the cut tube is
asserted, and the existence of a negative central value is not proved.

The original norm and clock remain exactly

$$
\begin{aligned}
N_s(X)&=\|D^{1/(2s)}XD^{1/(2s)}\|_s,\\
B_s(\beta)&=\frac{\sinh((1-1/s)\beta/2)}{\sinh(\beta/(2s))},
\quad B_s(0)=s-1,\\
\tau(s,r,\beta)&=\tfrac12\log[B_r(\beta)/B_s(\beta)],\\
\left.\frac{d}{d\eta}\log
N_{s+\eta}(e^{-\tau(s,s+\eta,\beta)L}X)\right|_{\eta=0}
&=-\frac{\Phi_s(\rho)}{s^2\alpha_s}.
\end{aligned}
\tag{499.16}
$$

The differential identity concerns the value of the deficit, not its
curvature. Nonnegativity on $\mathcal K_q$ for every intervening exponent
would, by (499.8), recover the all-state inequalities and the original
positive-input norm integration at this unchanged clock.

### 499.E. Reviewed bytes, attribution and the remaining global inequality

The supplied proof and independent audit used Theory revision
`18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5`. At the present source pin
`88a0f6fefcc0336b510499074308610a5435762b`, the four manuscripts used
there—continuation X, the all-real volume, the rank-two/unequal-temperature
volume, and continuation IX—are byte-identical to their reviewed source
receipts. In particular continuation X has SHA-256
`1c07e0794c2b0385c9d74ae01c97468ee5ca031c0017040df73d397408ba2ceb`.
The current source ID is
`wu-cubic-signed-cold-spectral-transfer-continuation-x`; its atomizer is
`generic-v1`. These facts identify this append's source, not an ingestion
or freezing receipt.

The exact reviewed proof SHA-256 is
`6a6f6257ee8e2d0ad68205248c77f44cb1e11cbc4c941adf9e6852ff189f8374`;
the audit's `candidate-proof.txt` has those same bytes. The reviewed
author replay SHA-256 is
`5059b1301ff77e2d7d166b9030f1e308188fbab91bd75784556bcab23502aa0b`,
also matching the audit copy. The independent audit SHA-256 is
`5954fa25938927ff4e564e06e262083268b77f25e0594b8531faf85efbedde02`.
Its verdict is “APPROVE within the explicitly limited scope of Theorems
1–3”; those are rendered here as Theorems 499.1–499.3. It is ordinary
independent analytic review, with no formal/kernel or official acceptance
claim. The new rendered bytes have not themselves received a further
independent review. The publication envelope retains the full evidence
manifest and original source receipts, without replacing their recorded
pin by the present one.

The author and auditor independently recorded the original
[Wu v1 HTML][wu499-wu] as 1000582 bytes, SHA-256
`c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.
Their December 11 source check recorded only v1, submitted October 24,
2026; that is a dated source receipt, not a fresh literature check by
this rendering stage. No exhaustive literature-priority conclusion is
drawn from their local searches.

The supplied `wu-minimal-sign` author contributes the native curvature
formula, full-Hessian minimum reduction and quantified exclusion; the
separate `wu-curvature-audit` auditor supplies the analytic review and
independent exact replay. This Codex implementation renders those
approved statements using `theory-volume-template` and
`codex-theory-ingest`, preserving their scope and evidence, without
delegation or Pro consultation. The contribution is repo-derived;
second-order necessary conditions are standard optimization. The native
formula, explicit physical exclusion and its constants are the derived
content, with §498 retaining its prior faithful-floor/reward/clock
credit. Existing authorship, numbering, source license and receipts are
preserved; this append makes no new license grant for Wu's source.

The precise remaining obligation is

$$
\Phi_s(\rho)\ge0\qquad(\rho\in\mathcal K_q)
$$

for the unrestricted original finite systems, signs, real exponents
$s>1$, physical fields $0\le\beta_j\le\beta$ below each finite cap,
and complex densities outside already established positive sectors,
together with the scalar-only equality classification if sought.
At (499.10) and $s\in[3,6]$, Theorem 499.3 removes precisely the
ratio-$\ge1/2$ cold-coherence-cut tube (499.11) from possible minima.
States with smaller ratio, different cut orientation, or no such cut
remain. Even for two CAR modes this gives no complete global sign or
equality certificate. It proves neither a negative global minimum nor
unrestricted four-root positivity, nor Wu's global iff. Negative second
variation is the exclusion mechanism, not a determination of the sign
of the original deficit.

[wu499-pin]: https://github.com/the-omega-institute/trureturing-source-theories/blob/88a0f6fefcc0336b510499074308610a5435762b/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
[wu499-wu]: https://arxiv.org/html/2610.33686v1

### 499.F. All cold directions and the sharp four-mass refinement

The following separately reviewed refinements use the same native deficit,
ordinary trace and Hilbert–Schmidt norm, and the literal fields and signed
jumps (499.10). They add cold orientations on $[3,4]$ to the preceding
$[3,6]$ neighborhood result. They do not change any original quantifier in
499.A, or extend the all-Bloch assertion to $(4,6]$.

**Theorem 499.4 (near-warm-commuting cut exclusion in every cold direction).**
For every real $s\in[3,4]$, every faithful complex four-dimensional density
$\rho$ with $\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge1/2$, and every
orthogonal rank-two spectral projection $P$ of $\rho$, including choices
inside tied eigenspaces, suppose
$w=\|[P,J_w]\|_{\mathrm{HS}}\le1/100$. With
$a_0=\operatorname{Tr}(\rho P)$ and $H=\rho(P-a_0I)$, one has

$$
\left.\frac{d^2}{dt^2}\Phi_s(\rho+tH)\right|_{t=0}
<-\frac{294511}{108450000}<-\frac1{400}.
\tag{499.17}
$$

Thus such a density is neither a local nor a global minimum. All hypothesis
boundaries are included, with no stationarity assumption or restriction to
real frames, cold phases or equatorial directions.

Proof. Write $P=\begin{pmatrix}A&B\\B^*&F\end{pmatrix}$ in warm blocks,
$N=(A+F)/2$, and $E(P)=I\otimes N$. Direct multiplication gives

$$
\begin{aligned}
w^2&=\|A-F\|_{\mathrm{HS}}^2+2\|B\|_{\mathrm{HS}}^2,\\
\delta^2:=\|P-E(P)\|_{\mathrm{HS}}^2
&=\tfrac12\|A-F\|_{\mathrm{HS}}^2+2\|B\|_{\mathrm{HS}}^2\le w^2.
\end{aligned}
$$

$E$ is the Hilbert–Schmidt orthogonal projection onto $I\otimes M_2$,
the joint adjoint commutant; no assertion about the full complex commutant
of the nonnormal $e\otimes I$ alone is needed. Since $P$ is a rank-two
projection, $0\le N\le I$, $\operatorname{Tr}N=1$, and its eigenvalues are
$\eta,1-\eta$ with $\eta\ge1/2$. For any largest-eigenvalue rank-one
projection $q$, orthogonality and $P^2=P$ give

$$
\begin{aligned}
\delta^2&=2-2\operatorname{Tr}N^2=4\eta(1-\eta),\\
\|P-I\otimes q\|_{\mathrm{HS}}^2
&=\delta^2+4(1-\eta)^2=4(1-\eta)\le2\delta^2\le2w^2.
\end{aligned}
$$

This also holds at the auxiliary tie $\eta=1/2$ for every rank-one $q$.
For every complex cold projection
$q=(I+xX+yY+zZ)/2$, $x^2+y^2+z^2=1$, direct calculation gives

$$
\|[q,e]\|_{\mathrm{HS}}^2=(1+z^2)/2\le1,
\qquad
\|[I\otimes q,Z\otimes e]\|_{\mathrm{HS}}\le\sqrt2.
$$

Here $X=e+e^*$ and $Y=i(e^*-e)$ are Pauli matrices. The genuine cold
CAR sign and $\|J_c\|_{\mathrm{op}}=1$ therefore imply

$$
\|[P,J_c]\|_{\mathrm{HS}}\le\sqrt2+2\|P-I\otimes q\|_{\mathrm{HS}}
\le\sqrt2(1+2w).
\tag{499.18}
$$

The comparison $q$ need not commute with $\rho$: it is used only in this
norm estimate, while the actual variation always uses the original $P$.
On $[3,4]$, $\theta\in[1/4,1/3]$ and convexity and symmetry give
$h_c\le(8+512)/(2\cdot4097)=260/4097$. As before,
$h_w\le1/2$, $p_{\max}\le2/5$, $a_0(1-a_0)\ge2/9$ and
$\alpha_s\ge\alpha_3>1/4$. Applying (499.4), (499.13) and (499.18),

$$
\Phi_s''(0)<\frac25\left[\frac{260}{4097}\,2\left(\frac{51}{50}\right)^2
+\frac1{20000}\right]-\frac1{18}
=-\frac{294511}{108450000}<-\frac1{400}.
$$

The excess below $-1/400$ is $11693/54225000>0$. The path is trace one
and faithful for $|t|<1$, including ties; it realizes the original physical
positive inputs $X(t)=G^{-1}(\rho+tH)^{1/s}G^{-1}$. Thus its negative
curvature excludes an unconstrained local minimum. $\square$

**Lemma 499.5 (optimal four-mass factor, for every spectral ratio).**
Let $p_1,\ldots,p_4>0$, $\sum_i p_i=1$,
$M=\max_i p_i$ and $\min_i p_i\ge rM$, for every $0<r\le1$.
For every split into two pairs, let $a$ be the smaller pair mass. Then

$$
\frac{M}{a(1-a)}\le C(r):=\frac{1+3r}{2r(1+r)}.
\tag{499.19}
$$

The constant is sharp for every stated $r$: equality is attained by
$(M,rM,rM,rM)$, $M=1/(1+3r)$, with two small masses on one side.
For $r<1$ this is the only equality pattern up to permutation and choice
of the pair; for $r=1$ every pair split of the uniform masses attains it.

Proof. One has $M\le1/(1+3r)$, $a\le1/2$ and
$a\ge\max\{2rM,1-2M\}$. The function $x(1-x)$ increases on $[0,1/2]$.
If $M\le1/[2(1+r)]$, substituting $a\ge1-2M$ gives

$$
\frac{M}{a(1-a)}\le\frac1{2(1-2M)}\le\frac{1+r}{2r}.
$$

If $M\ge1/[2(1+r)]$, substituting $a\ge2rM$ gives

$$
\frac{M}{a(1-a)}\le\frac1{2r(1-2rM)}\le C(r).
$$

Both substituted lower bounds lie in $[0,1/2]$ on their respective
branches. The last rational expressions increase with $M$, and
$C(r)-(1+r)/(2r)=(1-r)/[2(1+r)]\ge0$. At the displayed extremizer
$a=2r/(1+3r)$, giving equality. For $r<1$, equality forces the upper
branch and maximal $M$, hence the stated pattern. $\square$

**Corollary 499.6 (expanded physical exclusion at $w\le1/25$).**
In the literal two-CAR system (499.10), for every real $s\in[3,4]$,
every faithful complex density of ratio at least $1/2$, and every
orthogonal rank-two spectral projection $P$, including choices within
tied eigenspaces, the hypothesis $w=\|[P,J_w]\|_{\mathrm{HS}}\le1/25$
implies, for $H=\rho(P-\operatorname{Tr}(\rho P)I)$,

$$
\left.\frac{d^2}{dt^2}\Phi_s(\rho+tH)\right|_{t=0}
<-\frac{11861}{27654750}<-\frac1{2500}.
\tag{499.20}
$$

Consequently all these states are excluded from local and global minima.
The exponent endpoints, ratio equality and commutator equality are included.

Proof. Complementing $P$ reverses $H$ and preserves curvature, so use
$a=\min\{\operatorname{Tr}(\rho P),1-\operatorname{Tr}(\rho P)\}$.
Lemma 499.5 gives $M/[a(1-a)]\le C(1/2)=5/3$. The rounding proof of
(499.18) has no dependence on the old $1/100$ threshold. The energy
part $E_{\mathrm{cut}}$ of (499.4) thus satisfies

$$
\frac{E_{\mathrm{cut}}}{a(1-a)}
\le\frac53\left[\frac{260}{4097}\,2(1+2w)^2+\frac{w^2}{2}\right]
\le U:=\frac{762257}{3072750}<\frac14.
$$

The bracket increases for $w\ge0$, so the last bound is its exact value
at $w=1/25$. Since $1/4-U=11861/6145500$,
$a(1-a)\ge2/9$ and $\alpha_s>1/4$,

$$
\Phi_s''(0)<-a(1-a)(1/4-U)
\le-\frac{11861}{27654750}
=-\frac1{2500}-\frac{7991}{276547500}<-\frac1{2500}.
$$

This uses the actual spectral direction, not the comparison product cut.
Sharpness of the mass factor asserts no simultaneous attainment of the
energy bounds. $\square$

Theorem 499.4 and Corollary 499.6 cover every cold Bloch direction because
$P=I\otimes q$ has $w=0$ for every complex rank-one cold $q$, whenever
that actual cut is spectral for $\rho$. Theorem 499.3 remains available on
its full $[3,6]$ interval. No all-Bloch extension to $(4,6]$ is proved.
Even the stronger exclusions concern curvature and do not establish a
positive or negative value of $\Phi_s$, the remaining global sign/equality
on $\mathcal K_q$, Wu (3.54), or Conjecture 3.14.

Provenance of these separate refinements is the supplied
`wu-warm-commutant-cut.txt` and `wu-sharp-mass-factor.txt`, approved in
`wu-warm-commutant-audit/audit.txt` and `wu-sharp-mass-audit/audit.txt`.
The warm audit used immutable pin
`88a0f6fefcc0336b510499074308610a5435762b`; the sharp-mass audit used
`1105aa3e4ac98693e9ed570ce4c927d17914d563`. Their manuscript bytes agree
with the source receipts above and with publication base
`d35d051981b80385436547aebbb13f3040d42715`. Original proof/audit/replay
bytes and pins are retained in `replay/wu-minimizer-curvature-499/`,
including the prepared append and its envelope. Fresh author and curvature
replays passed 35 and 57 checks. The warm replay passed 69 checks in an
execution copy changing only its checkout ROOT and HEAD-binding PIN to
this byte-identical publication base; its historical original is unchanged.
A separate publication replay recomputes the sharp-factor identities and
rational margin. These are supporting exact calculations and ordinary
analytic reviews, with no additional independent review of this rendering,
Lean/kernel verification, frozen coverage or official mathematical acceptance.
The refinement authors and their auditors retain their respective credit;
Wu and the inherited §498 and other antecedents retain the credit above.


## 追加锚（本行以下为增补区）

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
