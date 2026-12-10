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
