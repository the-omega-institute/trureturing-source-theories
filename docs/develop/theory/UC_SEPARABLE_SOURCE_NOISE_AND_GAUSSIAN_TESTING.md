# UC separable source noise and Gaussian testing

This volume develops the source-noise extension of the original qutrit, three-label classical-left-source construction for the binary observational UC network. Its source is Sihag–Patra–Pan, [arXiv:2612.00261v1](https://arxiv.org/html/2612.00261v1), Eq. (4), Theorem 1/Eq. (7), Appendix B and §IX, together with the [exact project fixture in Requests #1303, comment 7362467335](https://github.com/the-omega-institute/trureturing-requests/issues/1303#issuecomment-7362467335) and its [direct exclusion certificate, comment 7362484347](https://github.com/the-omega-institute/trureturing-requests/issues/1303#issuecomment-7362484347). The physical preparation, observed probabilities, complete classicality boundary, statistical experiment and Gaussian optimization are specified below.

The manuscript uses the repository's generic-v1 intake. Once published, its bytes and numbering are preserved; corrections and extensions belong after the final append anchor. These are ordinary mathematical proofs, without a Lean/kernel verification or coverage claim. Original proof and independent Codex CLI review texts are retained byte for byte in the companion directory [uc-separable-source-noise-evidence](uc-separable-source-noise-evidence/). The present writer assembled those approved results without additional delegation. The separately pending Pro check is not represented as a completed approval.

## 1. Physical scope and the full classical null

Write $\mathcal U$ for all binary distributions with two independent sources and responses

$$
q(a,b,c)=\int A(a\mid b,\alpha)B(b\mid\alpha,\beta)
C(c\mid b,\beta)\,d\lambda(\alpha)\,d\gamma(\beta).
$$

The latent alphabets and stochastic responses are unrestricted. Only $(a,b,c)\in\{0,1\}^3$ is observed. In particular, Bob's first internal result is not an observed input or an additional output. All testing nulls below are the entire iid class $\{Q^{\otimes n}:Q\in\mathcal U\}$.

This volume concerns precisely the original three-label qutrit left source and a depolarized Bell right source. The distinct unflagged $2\times2$ construction is outside this volume and belongs to another pipeline. No conclusion here transfers its boundary, dimension, resource count or statistical constants to that construction.

**Proposition 1.1 (The literal independent-source experiment).** For $0<u<1/2$ and $0\le v\le1$, set $s=7v/10$. Let $X_{\rm P},Z_{\rm P}$ be the Pauli matrices, $P_X=(I+X_{\rm P})/2$, $P_Z=(I+Z_{\rm P})/2$, and $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$. Use the physical state

$$
\left(\sum_{x=0}^2 w_x|xx\rangle\langle xx|_{AB_1}\right)
\otimes\left(v|\Phi^+\rangle\langle\Phi^+|_{B_2C}
+(1-v)I_4/4\right),\qquad (w_0,w_1,w_2)=(u,u,1-2u).
$$

Alice's effects are $A_{0|0}=\operatorname{diag}(1,0,1)$ and $A_{0|1}=\operatorname{diag}(1,1,0)$, with complementary effects for outcome one. Thus her $(a_0,a_1)$ tables at $x=0,1,2$ are $(0,0),(1,0),(0,1)$. Bob's effects are the complementary separable projections

$$
\begin{aligned}
E_0&=|0\rangle\langle0|\otimes P_X+|1\rangle\langle1|\otimes P_Z,\\
E_1&=|0\rangle\langle0|\otimes(I-P_X)
+|1\rangle\langle1|\otimes(I-P_Z)+|2\rangle\langle2|\otimes I.
\end{aligned}
$$

Charlie keeps the fixed observables $O_0=(7/10)(X_{\rm P}-Z_{\rm P})$, $O_1=-(7/10)(X_{\rm P}+Z_{\rm P})$ and effects $C_{c|b}=(I+(-1)^cO_b)/2$. With rows $a$ and columns $c$, the resulting observed distribution is

$$
P_{u,s}(a,0,c)=\begin{pmatrix}k&l\\l&k\end{pmatrix},
\qquad P_{u,s}(a,1,c)=\begin{pmatrix}2k&2l\\d_c&d_c\end{pmatrix},
\quad k=\frac{u(1+s)}4,\quad l=\frac{u(1-s)}4,\quad d_c=\frac12-u.
$$

Proof. The state is a tensor product of two normalized positive states; the right eigenvalues are $(1+3v)/4$ and three copies of $(1-v)/4$. The Bob terms are positive products across $B_1|B_2$ and orthogonal projection blocks, so $E_0,E_1$ are separable projections of ranks two and four. They can be implemented by reading $x$ and then using $H_{0|x}=P_X,P_Z,0$, respectively, with $H_{1|x}=I-H_{0|x}$. Only the final binary $b$ is broadcast. Also $O_b^2=49I/50$, so Charlie's effects are positive.

For a right effect $H$ and $C=(I+\epsilon O)/2$, the Bell trace identity and $\operatorname{Tr}O=0$ give

$$
\operatorname{Tr}[(H\otimes C)\rho_v]
=\frac v2\operatorname{Tr}(H^TC)+\frac{1-v}{4}\operatorname{Tr}H
=\frac12\operatorname{Tr}\left[H^T\frac{I+\epsilon vO}{2}\right].
$$

This is an identity for the noisy source with the actual fixed Charlie measurements. The internal $(b,c)$ tables are

$$
q_0=\frac14\begin{pmatrix}1+s&1-s\\1+s&1-s\end{pmatrix},
\quad q_1=\frac14\begin{pmatrix}1-s&1+s\\1+s&1-s\end{pmatrix},
\quad q_2=\frac12\begin{pmatrix}0&0\\1&1\end{pmatrix}.
$$

Summing $w_x1_{\{a=a_b(x)\}}q_x(b,c)$ proves the formula. The law $w_x$ is a source law, not a posterior given $b$. At $u=5/66,v=1$, the eight lexicographic probabilities are $(17,3,34,6,3,17,224,224)/528$, exactly the original project fixture.

## 2. A direct witness necessity over the entire null

For a normalized $q$, put $t=q_{010}$, $r=q_{111}$, $h=q_{110}$, $M=\max(q_{000},q_{101})$, $m=\min(q_{000},q_{101})$, $G=q_{001}+q_{100}+q_{011}$ and $R=1-t-r$. Where the discriminant is nonnegative define

$$
D=\sqrt{R^2-4tr},\qquad
X=\frac{R-D}{2},\quad Y=\frac{R+D}{2},\qquad
W=(2M+G)^2-4MX.
$$

Normalization gives $R=M+m+G+h$, so this is precisely the source witness $2M(R+D-2h-2m)+G^2$.

**Theorem 2.1 (Direct rectangle necessity).** Every $q\in\mathcal U$ has real $D$ and $W(q)\ge0$, including arbitrary latent alphabets and stochastic responses.

Proof. Presample the endpoint response pairs $(A_0,A_1)$ and $(C_0,C_1)$ with independent local random seeds. Their laws remain independent, while Bob can retain any stochastic response. Let $\xi,\zeta$ be the masses of rectangles $(A_1,C_1)=01,10$. The same-bit rectangles have masses at least $t,r$. Independence of the setting-one bits gives $\xi\zeta\ge tr$, and normalization gives $\xi+\zeta\le R$. Hence $\xi(R-\xi)\ge tr$, which proves that $D$ is real and $X\le\xi$.

Let $e_0,e_1$ be the contributions of rectangle 01 to $q_{000},q_{101}$. The product capacities and the two-term Cauchy–Schwarz inequality give $\sqrt{e_0}+\sqrt{e_1}\le\sqrt{\xi}$. The remainder $V_0=\xi-e_0-e_1$ therefore satisfies $V_0\ge2\sqrt{e_0e_1}$. Its only possible observed cells are $001,100,011$, so $G\ge V_0$. Also $M\ge e_0,e_1$. Consequently

$$
\begin{aligned}
W&\ge(2M+V_0)^2-4M\xi\\
&=4M^2-4M(e_0+e_1)+V_0^2\\
&\ge4(M-e_0)(M-e_1)\ge0.
\end{aligned}
$$

This proves necessity directly from source independence. The explicit argument is retained in [full-transfer-audit/review.txt](uc-separable-source-noise-evidence/full-transfer-audit/review.txt). That audit identifies an overlapping-partial-sum counting slip in Appendix B, Eqs. (55)–(57), of the external source (for example $s_{33}$ is counted twice). The proof here uses actual disjoint rectangle remainders and does not import that inference.

## 3. Exact depolarization boundary at all weights

For the physical family define

$$
\begin{aligned}
B_s&=\frac{4-3s+s^2}{1+s},& L_s&=\frac{s+3}{2},\\
C_s&=\frac{1+3s}{2}-B_s=\frac{s^2+10s-7}{2(1+s)},&
J_s&=L_s^2-B_s^2,\qquad s_*=4\sqrt2-5.
\end{aligned}
$$

**Theorem 3.1 (Complete physical classicality and exact thresholds).** Throughout $0<u<1/2$, $0\le s\le7/10$, $P_{u,s}$ is classical if and only if $W(P_{u,s})\ge0$. Its nonclassical region is exactly

$$
s>s_*,\qquad 0<u<\min\left(\frac12,u_*(s)\right),
\qquad u_*(s)=\frac{C_s}{J_s}\quad(s>s_*).
$$

Thus the optimized source visibility is the strict condition $v>(10/7)(4\sqrt2-5)$. The critical value is an infimum over positive weights; at equality every weight is classical. At $s=7/10$, $u_*(s)=16660/167157$. At the original fixed weight $u=5/66$, classicality holds at and below $v_{\rm fixed}=(10/7)s_{\rm fixed}$, where $s_{\rm fixed}$ is the unique zero in $(1/2,7/10)$ of

$$
15s^4-28s^3+1682s^2-204s-649.
$$

Proof of the exact negative region. Substitution gives

$$
W=2k(D-\tfrac12+B_su),\qquad
D^2=\frac14-\frac{1+3s}{2}u+\frac{(s+3)^2}{4}u^2,
\qquad(\tfrac12-B_su)^2-D^2=u(C_s-J_su).
$$

The quadratic defining $D^2$ has positive leading coefficient and discriminant $2(s^2-1)<0$, so $D>0$. Since $B_s>0$, negativity requires both $u<1/(2B_s)$ and $C_s-J_su>0$. At the upper guard endpoint the latter affine expression is

$$
\frac{1+3s}{2}-\frac{B_s^2+L_s^2}{2B_s}
\le\frac{1+3s}{2}-L_s=s-1<0.
$$

If $C_s\le0$, it cannot be positive between zero and that endpoint. If $C_s>0$, its slope is negative and it crosses zero at $u_*(s)<1/(2B_s)$. Finally $C_s>0$ precisely when $s>s_*$ in the physical range. Theorem 2.1 excludes exactly those negative-witness points. The following constructions prove attainment of all remaining points, including equality.

Proof of classical attainment for $s\le1/2$. In the effective pure-Bell representation from Proposition 1.1 use the joint POVM

$$
G_{c_0,c_1}=\frac{I+(-1)^{c_0}s(X_{\rm P}-Z_{\rm P})
-(-1)^{c_1}s(X_{\rm P}+Z_{\rm P})}{4}.
$$

Its eigenvalues are $(1\pm2s)/4$, and its marginals are the two effective Charlie POVMs. Sample $\beta=(c_0,c_1)$ with Bell probability $\pi(\beta)=\operatorname{Tr}[(I\otimes G_\beta)|\Phi^+\rangle\langle\Phi^+|]=1/4$, independently of $x$. Bob's conditional probability is $\operatorname{Tr}[(H_{b|x}\otimes G_\beta)|\Phi^+\rangle\langle\Phi^+|]/\pi(\beta)$. Alice returns $a_b(x)$ and Charlie returns $c_b$. Summing the unused bit reproduces $P_{u,s}$ with one genuine product-source law.

Proof of classical attainment for $1/2\le s\le7/10$, $u\le1/5$, $W\ge0$. Here $X+Y=R$, $XY=2kd_c$. For $Q(z)=z(R-z)-2kd_c$,

$$
Q(2k)=2ku(1-s)>0,\quad Q(d_c)=d_cu(1-s)>0,\quad
Q(k)=k(1-3k-3d_c)<0,
$$

because $1-3k-3d_c=-1/2+3u(3-s)/4\le-1/8$. Hence $k<X<\min(2k,d_c)$, $Y>\max(2k,d_c)$, and $X>k\ge2l$. Moreover

$$
Y-4k>R-6k=\frac12-u(1+2s)\ge\frac1{50}.
$$

Choose independent setting-one bits with $\Pr(A_1=0)=2k+X$, $\Pr(C_1=1)=d_c+X$. The identity $(2k+X)(d_c+X)=X$ gives their rectangle masses $(2k,X,Y,d_c)$.

Conditional on $A_1=0$ and on $C_1=1$, independently choose the respective setting-zero bit to be zero with probability $z=\sqrt{k/X}$. For the other value of each setting-one bit use a fair conditional bit. These specify the entire two endpoint-pair laws, drawn independently. Rectangle 01 has product capacity

$$
U=\begin{pmatrix}
k&\sqrt{kX}-k\\
\sqrt{kX}-k&(\sqrt X-\sqrt k)^2
\end{pmatrix},
$$

and rectangle 10 has capacity $Y/4$ in each entry. The witness identity $W=4[(k+2l)^2-kX]$ shows that the off-diagonal entries of $U$ are at most $2l$; its diagonals are at most $k$. Put $p_0=\left(\begin{smallmatrix}k&l\\l&k\end{smallmatrix}\right)$ and $Z_0=\sum\min(U,p_0)$. The only excesses are off-diagonal, each at most $l$, so $Z_0\ge X-2l>0$. Set

$$
F_{01}=\frac{X-2l}{Z_0}\min(U,p_0),\qquad F_{10}=p_0-F_{01}.
$$

These are nonnegative subtables within their capacities; $F_{10}\le k<Y/4$ entrywise. Their total masses are $X-2l$ and $Y-d_c$, respectively. In each cross rectangle Bob chooses zero with probability equal to its $F$ entry divided by its capacity, and in both same-bit rectangles always chooses one. A zero capacity can be assigned any response. The $b=0$ table is $p_0$, and the $b=1$ rectangle masses are $(2k,2l,d_c,d_c)$, as required. At $W=0$, this construction still works: $F_{01}=\left(\begin{smallmatrix}k&l\\l&4l^2/k\end{smallmatrix}\right)$ and $F_{10}=\left(\begin{smallmatrix}0&0\\0&k-4l^2/k\end{smallmatrix}\right)$. Equality is attained directly.

Proof of attainment at complementary weights. For any binary distribution with $0<p_C(0)<1$, write $q_c(b,a)=p(a,b,c)/p_C(c)$. If

$$
q_0(b,a)+q_1(b,1-a)\le1\quad\text{for every }b,a,
$$

couple potentials $(b_0,a_0),(b_1,a_1)$ with these marginals, forbidding the four pairs with equal $b$ and different $a$. The allowed graph is $K_{4,4}$ minus a perfect matching. Its singleton weighted Hall inequalities are exactly the displayed inequalities, and every set of at least two rows has every column as a neighbor. Finite transport therefore supplies the coupling. Let the left source sample these coupled potentials, the independent right source sample $c$ with law $p_C$, Bob return $b_c$, and Charlie return $c$ regardless of $b$. The forbidden matching ensures that the potentials define a consistent Alice response table. This reproduces $p$.

In our family $p_C(0)=(1+su)/2$. The largest $b=0$ constraint is $u(1+s)/(1-s^2u^2)\le1$, since $u(1+s)+s^2u^2\le389/400$. After multiplying the two $b=1$ constraints by $1-s^2u^2$ and subtracting that denominator, their residuals are $u(2s-1-3su)$ and $u(-1-2s+3su)$. They are nonpositive when $u\ge(2s-1)/(3s)$. This threshold is at most $4/21<1/5$ for $1/2\le s\le7/10$. Thus the two constructions overlap and leave no uncovered weight interval.

For the fixed original weight, the sign guard is positive because $B_s\le4$ and $1/2-4(5/66)>0$. Multiplying $C_s-J_s(5/66)$ by $264(1+s)^2$ gives the stated polynomial. Its derivative $4(15s^3-21s^2+841s-51)$ is positive on $[1/2,7/10]$, and its endpoint values are $-5329/16$ and $10551/400$. Its root is between $687495/10^6$ and $687496/10^6$. These facts prove the fixed-weight statement, separately from optimization over $u$.

## 4. The complete local observed simplex

Write $I_{\rm rare}=(000,001,010,011,100,101)$. Both common probabilities $110,111$ tend to $1/2$ as $u\downarrow0$. A neighborhood below permits all eight observed probabilities to vary under positivity and normalization; there is no restriction to the two-parameter physical family.

**Theorem 4.1 (Local full-null sufficiency, including equality).** There are $\epsilon,u_0>0$ such that for $0<u<u_0$, every normalized $q$ with $|q_i-P_{u,s_*}(i)|\le\epsilon u$ on $I_{\rm rare}$ and $|q_i-P_{u,s_*}(i)|\le\epsilon$ on the two common cells has real positive $D$, and $q\in\mathcal U$ if and only if $W(q)\ge0$.

Proof. Let $p_0$ be the $b=0$ table, with diagonal maximum/minimum $M,m$ and off-diagonals $e,f$. Write $w=q_{011}$, in addition to $t,r,h$ from §2. In a sufficiently small fixed neighborhood the following inequalities hold:

$$
X>w,\quad Y>h,\quad X>M,\quad
(\sqrt X-\sqrt M)^2<m,\quad
\sqrt{MX}-M>\max(e,f),\quad
Y/4>\max p_0.
$$

Here is a uniform justification, including the subtle $Y>h$ inequality. At the physical centers, $k_*=u(1+s_*)/4$, $l_*=u(1-s_*)/4$, and

$$
\frac{t}{k_*}\to2,\quad \frac{w}{k_*}\to\frac{2l_*}{k_*},
\quad \frac{X}{k_*}\to2,\quad
\frac{M}{k_*}=\frac{m}{k_*}=1,\quad
\frac e{k_*}=\frac f{k_*}=\frac{\sqrt2-1}{2}.
$$

The stable formula $X/u=2(t/u)r/(R+D)$ extends continuously to $u=0$ in the six scaled rare coordinates and the free common coordinate $r$. All strict inequalities follow by this continuity, with $r,Y\to1/2$. For $Y-h$, use normalization rather than just these identical limits:

$$
Y-h=M+m+e+f+w-X,\qquad
\frac{Y-h}{k_*}\longrightarrow\frac{4l_*}{k_*}>0.
$$

The discriminant tends to $1/4$ and stays bounded away from zero. Maximum and minimum remain continuous at the tied diagonals.

Let $z=\sqrt{M/X}$ and let $v_a$ assign probability $z$ to the endpoint value at the dominant diagonal corner, and $1-z$ to the other. Specify the complete endpoint-pair laws by

$$
\begin{aligned}
\Pr(A_0=a,A_1=0)&=(t+X)v_a,&
\Pr(A_0=a,A_1=1)&=(r+Y)/2,\\
\Pr(C_0=c,C_1=1)&=(r+X)v_c,&
\Pr(C_0=c,C_1=0)&=(t+Y)/2.
\end{aligned}
$$

Draw them independently. The identities $XY=tr$ and $t+r+X+Y=1$ give rectangle masses $(t,X,Y,r)$. Rectangle 01 has product table $U$ with dominant diagonal $M$, opposite diagonal $(\sqrt X-\sqrt M)^2$ and off-diagonals $d_*=\sqrt{MX}-M$. Rectangle 10 is uniform with entries $Y/4$. Hence

$$
Z_0=\sum\min(U,p_0)=X-2d_*+e+f,\qquad
W\ge0\ \Longleftrightarrow\ 2d_*\le e+f+w
\ \Longleftrightarrow\ Z_0\ge X-w.
$$

Set $F_{01}=(X-w)\min(U,p_0)/Z_0$, $F_{10}=p_0-F_{01}$. They lie within their product capacities and have totals $X-w,Y-h$. Bob's same response rule as in §3 reproduces all eight cells, with $b=1$ masses $(t,w,h,r)$. At equality the scale factor is exactly one. This is a single product-source model, not independently chosen incompatible rectangle laws. Necessity follows from Theorem 2.1.

## 5. Exact boundary gap and observational sample cost

For sufficiently small $u\ge0$ let $s_b(u)$ solve $C_{s_b(u)}-uJ_{s_b(u)}=0$. Since $C'_{s_*}=2+\sqrt2>0$ and $J_{s_*}=80\sqrt2-112>0$, the implicit function theorem gives an analytic boundary with

$$
s_b(0)=s_*,\quad s_b'(0)=1/K_b,\qquad
K_b=\frac{C'_{s_*}}{J_{s_*}}=\frac{24+17\sqrt2}{16}.
$$

For a nonclassical physical point near $s_*$ put $\delta=s-s_*>0$ and $g=s-s_b(u)>0$. All such weights satisfy $u=O(\delta)$. The exact identity

$$
C_s-uJ_s
=g\int_0^1\left[C'(s_b(u)+\theta g)-uJ'(s_b(u)+\theta g)\right]\,d\theta
$$

gives relative control even when $g$ is arbitrarily smaller than $\delta$. In particular, with constants independent of $u,s$,

$$
0<c_W\le\frac{-W(P_{u,s})}{u^2g}\le C_W<\infty,\qquad
-W(P_{u,s})=[A+o(1)]u^2g,\quad A=2\sqrt2,
$$

using $W=-2ku(C_s-uJ_s)/(D+1/2-B_su)$ in this neighborhood. This is the explicit uniform formulation requested by the local review.

**Proposition 5.1 (Family sufficiency and exact same-weight KL).** Within the physical family the three categories $\{110,111\}$, $\{000,101,010\}$ and $\{001,100,011\}$ have probabilities $1-2u,u(1+s),u(1-s)$. Their conditional cell laws are parameter independent: fair on the first category and $(1/4,1/4,1/2)$ on each other category. Consequently their counts are exactly sufficient in this family,

$$
I_{uu}=\frac{2}{u(1-2u)},\quad I_{ss}=\frac{2u}{1-s^2},\quad I_{us}=0,
\qquad
D(P_{u,s}\Vert P_{u,s'})
=2uD_{\rm Bern}\left(\frac{1+s}{2}\middle\Vert\frac{1+s'}2\right).
$$

Proof. Sum the entries in Proposition 1.1 and divide each cell by its category total. Exact reconstruction uses these parameter-independent conditional laws. Differentiating the three categorical log probabilities gives the information matrix. The common category contributes zero to same-weight KL; the other two give the stated Bernoulli divergence. All logarithms in this volume are natural. This sufficiency statement is only about the physical family, not the whole classical null.

**Theorem 5.2 (Uniform full-null sample order).** Fix $\varepsilon_I,\varepsilon_{II}\in(0,1)$ with $\varepsilon_I+\varepsilon_{II}<1$. The number of iid observed triples needed to test each nearby nonclassical $P_{u,s}$ against all of $\mathcal U$ is $\Theta(1/(ug^2))$, with constants uniform over the stated points. Optimizing the physical weight at $s=s_*+\delta$ gives sample order $\Theta(\delta^{-3})$. No positive lower bounds on $u/\delta$ or $g/\delta$ are required for the first statement.

Proof of the lower bound. The boundary point $P_{u,s_b(u)}$ is genuinely classical by Theorem 3.1, and Proposition 5.1 bounds its comparison divergence by $Cug^2$. KL additivity and Pinsker bound the difference between rejection probabilities under $n$ samples by $\sqrt{nCug^2/2}$. The required difference is at least $1-\varepsilon_I-\varepsilon_{II}$, so $n\ge c/(ug^2)$ for any possibly randomized observational test.

Proof of an actual uniform test. Choose $\lambda_e^2\ge8/\min(\varepsilon_I,\varepsilon_{II})$. For the empirical eight-cell frequencies $\widehat p$ use the compact confidence set

$$
\mathcal C_n=\left\{q\in\Delta_7:
|\widehat p_i-q_i|\le\lambda_e\sqrt{q_i/n}\ \text{for all eight cells}\right\}.
$$

For every distribution $p$, including zero cells, binomial variance and a union bound give $\Pr_p(p\notin\mathcal C_n)\le8/\lambda_e^2$. On coverage, every candidate obeys

$$
|q_i-p_i|\le2\lambda_e\sqrt{p_i/n}+\lambda_e^2/n.
$$

Indeed $d_i=|q_i-p_i|$ is at most $(\lambda_e/\sqrt n)(\sqrt{q_i}+\sqrt{p_i})$; division by this sum first bounds the difference of the square roots, and substitution gives the inequality. Reject only when $\mathcal C_n$ is nonempty and every candidate has real discriminant and strictly negative $W$. Theorem 2.1 and coverage prove type-I error at most $\varepsilon_I$ uniformly on the entire classical null.

For power, use the six rare coordinates and $r=q_{111}$, eliminating $q_{110}$ by normalization. Differentiating $X(R-X)=tr$ gives

$$
X_t=(X+r)/D=O(1),\qquad X_r=(X+t)/D=O(u).
$$

Thus the rare-coordinate witness sensitivities are $O(u)$, and the free common-coordinate sensitivity is $O(u^2)$, uniformly in the neighborhood of Theorem 4.1. The tied maximum is Lipschitz. At $n\ge H_e/(ug^2)$ the rare errors on coverage are $O(ug/\sqrt{H_e}+ug^2/H_e)$ and the common error is $O(\sqrt u\,g/\sqrt{H_e}+ug^2/H_e)$. They stay in that neighborhood and give

$$
\sup_{q\in\mathcal C_n}|W(q)-W(P_{u,s})|
\le C H_e^{-1/2}u^2g.
$$

One sufficiently large constant $H_e$, independent of $u,s$, makes this smaller than the exact witness gap. The type-II bound follows from coverage. Finally $u\le C\delta$, $g\le\delta$ imply the optimized lower order, and $u=\eta\delta$, $0<\eta<K_b$, has $g=(1-\eta/K_b)\delta+O(\delta^2)$ and attains the upper order. Uniform cubic power over every nonclassical weight is not asserted: either vanishing weight or approach to the opposing boundary can increase the cost.

## 6. Sharp KL distance to the entire classical set

Set $a_*=\sqrt2-1$, $b_*=3/2-\sqrt2$ and

$$
\rho=(a_*,b_*,2a_*,2b_*,b_*,a_*),\qquad
L_0=(16b_*,4a_*+8b_*,-4a_*,4a_*+8b_*,4a_*+8b_*,0),
$$

and let $L_1$ swap the first and last entries of $L_0$. Define

$$
V=\sum_i\rho_iL_{0i}^2=1248\sqrt2-1760>0,\qquad
c_{\rm KL}=\frac{A^2}{2V}=\frac{55+39\sqrt2}{136}.
$$

**Theorem 6.1 (Uniform exact leading KL constant).** Along every nonclassical sequence $s\downarrow s_*$, with $g=s-s_b(u)>0$,

$$
\inf_{Q\in\mathcal U}D(P_{u,s}\Vert Q)
=[c_{\rm KL}+o(1)]ug^2.
$$

The relative remainder allows arbitrarily small $u/\delta$ or $g/\delta$. The optimized divergence at $\delta=s-s_*$ is

$$
\sup_{\text{nonclassical }u}\inf_{Q\in\mathcal U}D(P_{u,s}\Vert Q)
=\frac{2646+1871\sqrt2}{14688}\delta^3+o(\delta^3),
$$

with uniquely optimal asymptotic weight scale $u/\delta\to K_b/3$ for this divergence.

Proof of the local gradients. Define $W_0,W_1$ by replacing $M$ in §2 by $q_{000},q_{101}$ respectively. Near the physical point the derivative of $(2z+G)^2-4zX$ in $z$ is positive: divided by $u$, it tends to $16b_*>0$. Hence $W=\max(W_0,W_1)$, and the local null is the union of their nonnegative regions. The physical branch values coincide. The exact gap formula of §5 gives $-W_j(P)/(u^2g)\to A$. Differentiation in normalized coordinates gives $\nabla_{\rm rare}W_j/u\to L_j$, while $\partial_rW_j=O(u^2)$. Also $p_i/u\to\rho_i$. These limits are uniform on shrinking proportional neighborhoods.

Proof of the upper bound. For one branch and fixed $\eta>0$, change the rare probabilities by

$$
d_i=(1+\eta)(A/V)ug\,\rho_iL_{ji},
$$

fix $r$, and adjust the other common cell by the negative sum. Relative rare changes are $O(g)$, so positivity persists. The selected branch increment is $[(1+\eta)A+o(1)]u^2g$, exceeding its initial deficit. Theorem 4.1 makes this an actual classical point. Normalization cancels the linear terms in KL, and $\max_i|d_i|/p_i\to0$ gives

$$
D(P\Vert P+d)=\frac12\sum_i\frac{d_i^2}{p_i}(1+o(1)).
$$

The common contribution is $O(u^2g^2)$ (indeed $\sum_i\rho_iL_{ji}=0$). The resulting upper coefficient is $(1+\eta)^2A^2/(2V)$; let $\eta\downarrow0$.

Proof of the unrestricted lower bound. Competitors with divergence above a fixed $Cug^2$, $C>c_{\rm KL}$, need no further analysis. For all others put $d=Q-P$ and use the nonnegative-term identity

$$
D(P\Vert Q)=\sum_i p_i f(q_i/p_i),\qquad f(x)=x-1-\log x.
$$

The unique zero and quadratic expansion of $f$ at one force $d_i=O(ug)$ on rare cells and $O(\sqrt u\,g)$ on common cells. Thus every such classical competitor is in the complete local neighborhood. Select a branch nonnegative at $Q$ and integrate its gradient on the joining segment. The common derivative contributes only $O(u^{5/2}g)$, giving

$$
\sum_{i\in I_{\rm rare}}L_{ji}d_i\ge[A+o(1)]ug.
$$

Weighted Cauchy–Schwarz bounds the square of the left side by $V\sum_i d_i^2/\rho_i$. The same KL expansion, retaining the rare terms, proves the lower coefficient $A^2/(2V)$. The proof localizes every competitive full-null distribution, without assuming that a minimizer exists or constraining hidden responses.

For optimization, uniformly over nonclassical weights,

$$
u\le(K_b+o(1))\delta,\qquad
\frac g\delta=1-\frac{u}{K_b\delta}+O(\delta).
$$

The continuous function $x(1-x/K_b)^2$ on $[0,K_b]$ has its unique maximum $4K_b/27$ at $x=K_b/3$. Multiplication by $c_{\rm KL}$ gives the displayed optimized coefficient. This is a KL result; exact finite-level testing power is established separately below.

## 7. Triangular multinomial approximation in total variation

**Theorem 7.1 (Actual local experiment and exact tangent null).** Let $s\downarrow s_*$ through nonclassical physical points and suppose $nug^2\to\kappa\in(0,\infty)$. For $h\in\mathbb R^7$, change the six rare cells of $p=P_{u,s}$ by $ugh_i$, cell 111 by $\sqrt u\,gh_7$, and cell 110 by the negative sum. Call the normalized result $Q_h$. On every fixed bounded $h$ set it is positive eventually, and

$$
\frac{W_j(Q_h)}{u^2g}=-A+L_jh_{\rm rare}+o(1)
$$

uniformly there. The exact limiting null is the union $\{L_0h_{\rm rare}\ge A\}\cup\{L_1h_{\rm rare}\ge A\}$. After independent centered unit-width uniform jitter of the seven selected counts and scaling empirical deviations by $ug$ in rare coordinates and $\sqrt u\,g$ in coordinate 111, the law converges in total variation, uniformly on compact $h$ sets, to

$$
N\left(h,\frac1\kappa\operatorname{diag}(\rho_1,\ldots,\rho_6,1/4)\right).
$$

Rounding recovers the original selected count vector exactly from its jittered version, so the approximation transfers randomized tests in both directions.

Proof of the tangent statement. Integrate the gradients from §6. The common-coordinate contribution after normalization is $O(\sqrt u)$; the exact physical deficit has relative limit $A$ even if $g\ll\delta$. By Theorem 4.1 every bounded classical $h$ is at uniformly vanishing distance from the displayed union (correct the selected nonzero linear functional by $o(1)$). Conversely every fixed strict-null $h$ is eventually genuinely classical. Boundary points are limits of strict-null points.

Proof of total variation. All eight expected counts diverge uniformly on compact $h$ sets: in particular $nu\sim\kappa/g^2\to\infty$. Center at $nQ_h$ and scale the six rare count deviations by $\sqrt{nu}$ and the selected common deviation by $\sqrt n$. On every fixed box, normalization also bounds the eighth deviation in its $\sqrt n$ scale. Uniform Stirling expansion gives the multinomial mass

$$
(2\pi n)^{-7/2}\left(\prod_iQ_h(i)\right)^{-1/2}
\exp\left[-\frac1{2n}\sum_i\frac{(N_i-nQ_h(i))^2}{Q_h(i)}\right](1+o(1)).
$$

The factorial remainder is $O(1/\min_i nQ_h(i))$ and the cubic Taylor remainder is $O((\min_i nQ_h(i))^{-1/2})$ on the box, uniformly in bounded $h$. The rare quadratic terms converge to independent variances $\rho_i$. The two common deviations are opposite up to $O(\sqrt u)$ from the rare coordinates, so their combined quadratic term is $4x_7^2$, giving variance $1/4$, not $1/2$.

Divide the masses by the scaled lattice-cell volumes. Jitter makes piecewise constant densities on shrinking rectangles; their diameters tend to zero and the densities converge in $L^1$ on the box with the stated Gaussian normalization. Seven coordinatewise Chebyshev bounds make the omitted tails uniformly small as the box grows. Transform to empirical scales using $\sqrt{nu}\,g\to\sqrt\kappa$, and translate by $h$. This proves uniform total variation for arbitrary relative rates of $u$ and $g$. Rounding uses a fixed harmless count vector whenever a Gaussian value would round to an invalid vector.

## 8. Full-null operational power and the bivariate Gaussian limit

For fixed $\alpha\in(0,1)$ define the actual finite-experiment value

$$
\beta_n(\alpha;P)=\sup_{0\le\phi\le1}
\left\{E_{P^{\otimes n}}\phi:
\sup_{Q\in\mathcal U}E_{Q^{\otimes n}}\phi\le\alpha\right\}.
$$

**Theorem 8.1 (Operational Gaussian power limit).** Under Theorem 7.1,

$$
\beta_n(\alpha;P_{u,s})\longrightarrow\beta_G(\alpha,d;r_G),
\qquad
d=A\sqrt{\kappa/V},\quad
r_G=1-\frac{a_*(16b_*)^2}{V}\in(0,1),
$$

where $\beta_G$ is the maximum centered-alternative power for $Y\sim N(\mu,\Sigma)$, $\Sigma=\left(\begin{smallmatrix}1&r_G\\r_G&1\end{smallmatrix}\right)$, under the union null

$$
\Theta_d=\{\mu:\mu_0\ge d\}\ \cup\ \{\mu:\mu_1\ge d\}.
$$

The nuisance mean on either half-plane is unrestricted. Numerically $r_G\approx0.841982853$.

Proof of the upper power transfer. Take a subsequence realizing the limsup of nearly optimal count tests, compose with rounding, and regard the resulting Gaussian-coordinate tests as the unit ball of $L^\infty$ of the centered seven-dimensional Gaussian. Its $L^1$ predual is separable, so a weak-star convergent subsequence exists. Every shifted Gaussian has an $L^1$ density relative to this reference. For each strict-null $h$, $Q_h$ is eventually classical, and Theorem 7.1 transfers the finite size bound to the shifted Gaussian. Mean continuity extends it to the boundary. At $h=0$ the limiting power is the subsequential limsup, bounded by the Gaussian value.

Proof of attainable power with global finite-null size. Choose a nearly optimal Gaussian test with size $\alpha-\epsilon$, obtainable by scaling a size-$\alpha$ test. Truncate it to a fixed box $|Z|_\infty\le R_0$ and implement it on jittered counts. On any larger fixed local box $|h|_\infty\le T$, exact classical parameters are uniformly $o(1)$ from the tangent null. Uniform total variation and continuity in the Gaussian mean give size at most $\alpha-\epsilon+o(1)$ there.

To control every remaining distribution, choose a coordinate with $|h_i|>T>2R_0$. For a rare cell its probability of entering the rejection box is at most

$$
\frac{C(1+g|h_i|)}
{(|h_i|-R_0-o(1))^2}
\le C'/T^2+C'g/T.
$$

This is Chebyshev with $Q_i\le Cu+ug|h_i|$ and $nug^2$ bounded below. For the selected common coordinate, variance at most $1/(4n)$ gives $C'/T^2$. Jitter contributes the uniformly vanishing displacement shown in the denominator. Choose $T$ so these far-null bounds are below $\alpha$. The compact-local bound is also at most $\alpha$ eventually, giving actual global size, not merely asymptotic pointwise size. Let $R_0$ grow and $\epsilon\downarrow0$; a diagonal choice proves the lower power transfer.

Proof of two-dimensional reduction. In the seven-dimensional limit project onto $(L_0Z_{\rm rare},L_1Z_{\rm rare})$. Their covariance is

$$
\frac V\kappa\begin{pmatrix}1&r_G\\r_G&1\end{pmatrix},
\qquad
\operatorname{Cov}(L_0Z_{\rm rare},L_1Z_{\rm rare})
=\frac{V-a_*(16b_*)^2}{\kappa}.
$$

The remaining five-dimensional Gaussian regression residual is independent, and its mean is unrestricted for every projected mean. A projected test works for the whole null. Conversely restrict the residual mean to zero and average any full test over its alternative residual law; this preserves alternative power and all projected-null size bounds. Rescaling the projected variables by $\sqrt{\kappa/V}$ gives exactly $\Theta_d$ and the stated covariance. No sufficiency assertion about the finite full-null model is used.

## 9. Strict separating bounds in the Gaussian problem

**Theorem 9.1 (Both elementary lower bounds and the scalar upper bound are strict).** For $0<\alpha<1$, $d>0$, $0<r_G<1$, put $z_\alpha=\Phi^{-1}(\alpha)$. Then

$$
\max\{\alpha,\Phi_2(z_\alpha+d,z_\alpha+d;r_G)\}
<\beta_G(\alpha,d;r_G)
<\Phi(z_\alpha+d)<1.
$$

Proof of the rectangular lower bound and its strict improvement. The rule $R_0=\{Y_0<c,Y_1<c\}$, $c=d+z_\alpha$, has size at most $\alpha$ on either half-plane and the displayed bivariate power. Choose a bounded open rectangle $B$, symmetric under exchange, near $(c+\eta,c+\eta)$, disjoint from $R_0$, where both linear forms $\ell_i=y_{1-i}-r_Gy_i$ exceed $c(1-r_G)+3\tau$ for some $\tau>0$. For branch $i$, choose a small comparison rectangle $S_i$ near the corner with $y_i<c,y_{1-i}>c$ and $\ell_i<c(1-r_G)+\tau$. Since $R_0,S_i$ are disjoint within $\{Y_i<c\}$, its null size slack is at least $\Pr_\mu(S_i)>0$.

The ratio $\Pr_\mu(B)/(\alpha-\Pr_\mu(R_0))$ is uniformly bounded on both null half-planes. On branch zero, if $\mu_0\ge d+1$ the first marginal gives fixed positive slack. For $\mu_0\in[d,d+1]$, $\mu_1\to+\infty$ makes $\Pr(R_0)\to0$ uniformly. As $\mu_1\to-\infty$, the Gaussian density tilt on the two bounded rectangles is

$$
\exp\left(\frac{\mu_0(y_0-r_Gy_1)+\mu_1(y_1-r_Gy_0)}{1-r_G^2}\right);
$$

comparison with $S_0$ bounds the ratio by a constant times $\exp(2\tau\mu_1/(1-r_G^2))\to0$. On the remaining compact set slack has a positive minimum. Swap coordinates for the other branch. Hence $1_{R_0}+\epsilon1_B$ is feasible for some $0<\epsilon\le1$ and has strictly larger centered power.

Proof of strict separation from randomization. The centered Gaussian density is outside the closed convex hull in $L^1$ of null Gaussian densities. Otherwise mixing laws $\pi_n$ supported on the closed $\Theta_d$ would have $G_0*\pi_n\to G_0$ in $L^1$. Nonvanishing Gaussian characteristic functions then imply $\widehat\pi_n\to1$, so Lévy's continuity theorem gives $\pi_n\Rightarrow\delta_0$, impossible because the closed support set excludes zero. Hahn–Banach separation gives a bounded score whose alternative expectation strictly exceeds its worst-null expectation. Affinely normalize into $[0,1]$. Its worst size is in $(0,1)$ by full support and strict separation. Mixing with zero or one to reach any prescribed $\alpha$ retains positive score weight and strictly beats constant randomization.

Proof of the strict upper bound. Against the single null $(d,r_Gd)$, Neyman–Pearson gives upper power $\Phi(z_\alpha+d)$ and a unique maximizing rule $1_{\{Y_0<c\}}$. That rule has size $\Phi(z_\alpha+d)>\alpha$ at the other null $(0,d)$, so it is infeasible. The Gaussian feasible test set is weak-star compact and its power functional continuous, giving attainment and therefore a strict gap. These arguments separate actual testing values without replacing the finite classical UC set by its convex hull.

## 10. The unique deterministic optimum and its two active means

For this section write $r=r_G$ and keep $d>0$, $\alpha\in(0,1)$ fixed. For a candidate nuisance coordinate $\nu$ and threshold $H>0$ define

$$
a=\frac{d-r\nu}{1-r^2},\qquad b=\frac{\nu-rd}{1-r^2},\qquad
C_{\nu,H}=\{y:e^{ay_0+by_1}+e^{by_0+ay_1}<H\},
\quad F_{\nu,H}(m)=\Pr_{N(m,\Sigma)}(C_{\nu,H}).
$$

**Theorem 10.1 (Exact two-mean minimax calibration).** There is a unique pair $(\nu,H)$ with $-d<\nu<rd$, $H>0$, $F_{\nu,H}(0)>\alpha$, satisfying

$$
F_{\nu,H}(d,\nu)=\alpha,\qquad
\left.\frac{\partial}{\partial m_1}F_{\nu,H}(d,m_1)\right|_{m_1=\nu}=0.
$$

The derivative varies only the Gaussian mean; the rejection set $C_{\nu,H}$, and thus $a,b,H$, is held fixed. The unique optimal Gaussian test, up to Lebesgue-null sets, is the deterministic indicator of $C_{\nu,H}$. Its two active null means are $(d,\nu)$ and $(\nu,d)$, and the equal mixture of these means is least favorable. The optimal power is $F_{\nu,H}(0)$.

Proof of primal and dual attainment. Let $p_m$ denote the Gaussian density. Tests $0\le\phi\le1$ form a weak-star compact convex set in $L^\infty(p_0)$, and each null constraint is continuous because $p_m/p_0\in L^1(p_0)$. For finite nonnegative measures $\lambda$ on $\Theta_d$ consider

$$
\mathcal L(\phi,\lambda)
=\int\phi p_0+\int_{\Theta_d}\left(\alpha-\int\phi p_m\right)d\lambda(m).
$$

It is affine and separately continuous in the weak-star test topology and total-variation measure norm; the mixed density is integrable relative to $p_0$. Sion's minimax theorem gives the exact dual value

$$
\inf_{\lambda\ge0}\left[
\alpha\lambda(\Theta_d)+
\int\left(p_0(y)-\int_{\Theta_d}p_m(y)d\lambda(m)\right)_+dy\right].
$$

The objective at zero is one and bounds $\alpha\lambda(\Theta_d)$, so restrict to uniformly bounded masses. On the locally compact second-countable closed set $\Theta_d$, a minimizing sequence has a vaguely convergent subsequence. For fixed $y$, $m\mapsto p_m(y)$ belongs to $C_0(\Theta_d)$, so mixtures converge pointwise. Positive parts are dominated by $p_0$, and total mass is lower semicontinuous under vague convergence. Thus the dual infimum is attained, including possible escaping mass. It is nonzero by the scalar upper bound in Theorem 9.1.

Complementary slackness and pointwise maximization imply rejection where

$$
\int_{\Theta_d}
\exp(m^T\Sigma^{-1}y-m^T\Sigma^{-1}m/2)\,d\lambda(m)<1.
$$

The integral extends locally holomorphically in $y$: Gaussian damping in real $m$ dominates uniformly on compact complex $y$ sets. It is not identically one, since characteristic functions would then force $\lambda=\delta_0$, incompatible with its support. Hence its tie set has Lebesgue measure zero. Every primal optimum is its deterministic sublevel indicator; this proves uniqueness. Its set $C$ is nonempty, open and convex. Symmetry and uniqueness make it exchange invariant; symmetrizing a dual optimizer preserves optimality.

Proof that exactly two means carry the dual measure. Put $F(m)=\Pr_m(C)$. Gaussian convolution makes $F$ real analytic; Prékopa's theorem makes it positive and log-concave. By Theorem 9.1, $F(0)>\alpha$. An active null mean with $\max(m_0,m_1)>d$ could be radially contracted to maximum $d$; log-concavity would give power strictly above $\alpha$ there. Thus active means lie on the two facets with maximum exactly $d$, and complementary slackness supports the dual measure on them.

Two distinct active points on one facet would force $F=\alpha$ on the interval between them by log-concavity and feasibility, and then on the entire line by analyticity. Suppose, for example, $F(d,v)=\alpha$ for every real $v$. Choose a radius whose Gaussian tail is smaller than $\alpha$. Then $C$ meets balls of this radius about $(d,v)$ for $v\to\pm\infty$, giving remote points with bounded first coordinate. For any interior ball of $C$, convex combinations with those remote points, with coefficients tending to zero, retain a positive radius and place their centers at any prescribed vertical displacement, while their first coordinates approach the original one. Every vertical translate of the ball's center therefore belongs to $C$. Thus $C$ is vertically invariant, making $F(0,d)=F(0,0)>\alpha$, a contradiction. At most one active point lies on each facet.

A nonzero symmetric dual measure is consequently either a corner atom $(d,d)$ or two exchanged equal atoms. The corner gives a threshold rule on $Y_0+Y_1$, whose size tends to one as the unrestricted nuisance mean tends to $-\infty$ on one branch. Hence the pair is $(d,\nu),(\nu,d)$ with $\nu<d$, and each attains size $\alpha$. Their equal exponential constants and weights combine into the threshold $H$ above.

Proof of the strict range. Since $\nu<d$, $a>0$. If $\nu>rd$, also $b>0$, and on one null branch sending its nuisance mean to $-\infty$ makes rejection tend to one. If $\nu=rd$, $b=0$ and that tail size equals $\Phi(\log H/a-d)$, strictly exceeding $F(d,rd)=\alpha$: the other positive exponential cuts away positive probability from the one-coordinate event. Thus $\nu<rd$. If $\nu<-d$, $a+b<0$, and sending both means to $+\infty$ again makes rejection tend to one. If $\nu=-d$, the rule depends only on $Y_0-Y_1$, preserving its power $>\alpha$ along null means $(M,M)$. Hence $-d<\nu$.

Proof of calibration, sufficiency and uniqueness. Nuisance stationarity at $(d,\nu)$ follows because it is an interior maximum along the full line $m_0=d$. Conversely, if the two displayed equations hold with $F(0)>\alpha$, positive log-concavity makes that stationary point a global maximum along its line, and symmetry handles the exchanged line. If a point in either half-plane had power $>\alpha$, its segment toward zero would cross one of these lines with power $>\alpha$, a contradiction. The rule is therefore feasible. It is Neyman–Pearson for the equal pair mixture with size exactly $\alpha$, hence optimal. Primal uniqueness fixes its rejection set. In the coordinates below its asymptotic boundary slope determines $\nu$ strictly monotonically, and its intercept determines $H$. This proves unique calibration. For fixed $\nu$, size increases continuously and strictly from zero to one as $H$ increases, so its size calibration also is unique.

## 11. Scalar probability integral and fixed-set differentiation

The calibration in Theorem 10.1 is operationally specified by ordinary one-dimensional Gaussian integrals. Define independent unit-variance coordinates

$$
S=\frac{Y_0+Y_1}{\sqrt{2(1+r)}},\quad
T=\frac{Y_0-Y_1}{\sqrt{2(1-r)}},\quad
a_S=\frac{d+\nu}{\sqrt{2(1+r)}}>0,\quad
a_T=\frac{d-\nu}{\sqrt{2(1-r)}}>0,
$$

and $h_{\nu,H}(t)=[\log H-\log(2\cosh(a_Tt))]/a_S$. Then $C_{\nu,H}=\{S<h_{\nu,H}(T)\}$. For a Gaussian mean $m=(m_0,m_1)$ put $m_S=(m_0+m_1)/\sqrt{2(1+r)}$, $m_T=(m_0-m_1)/\sqrt{2(1-r)}$. With $\varphi$ the standard normal density,

$$
F_{\nu,H}(m)
=\int_{\mathbb R}\varphi(t-m_T)
\Phi(h_{\nu,H}(t)-m_S)\,dt.
$$

For calibration, differentiate only $m$, holding the entire function $h_{\nu,H}$ fixed:

$$
\partial_{m_1}F_{\nu,H}(m)
=\int\varphi(t-m_T)\left[
-\frac{\varphi(h_{\nu,H}(t)-m_S)}{\sqrt{2(1+r)}}
-\frac{(t-m_T)\Phi(h_{\nu,H}(t)-m_S)}{\sqrt{2(1-r)}}\right]dt.
$$

Equivalently this derivative is

$$
E_m\left[1_{C_{\nu,H}}(Y)
\frac{Y_1-m_1-r(Y_0-m_0)}{1-r^2}\right].
$$

Evaluate it at $m=(d,\nu)$ for the second calibration equation. Differentiating the candidate mean $\nu$ inside the rejection boundary as well would be a different equation and is not the nuisance stationarity condition. Finally $h_{\nu,H}(t)/t\to-a_T/a_S$ as $t\to+\infty$; this slope is strictly monotone in $\nu\in(-d,rd)$, justifying the uniqueness step in §10.

## 12. Strict operational design at finite positive scaled sample size

**Theorem 12.1 (Strict Gaussian monotonicity and necessary optimal weight scale).** For fixed $\alpha\in(0,1)$ and $r\in(0,1)$, $\beta_G(\alpha,d;r)$ is strictly increasing in $d>0$. In the physical family, if $n\delta^3\to c\in(0,\infty)$, then every asymptotically optimal sequence of nonclassical weights satisfies

$$
\frac u\delta\longrightarrow\frac{K_b}{3}.
$$

This scale attains the limiting optimal power with

$$
\kappa_{\rm opt}=\frac{4cK_b}{27},\qquad
d_{\rm opt}=A\sqrt{\frac{4cK_b}{27V}}.
$$

Proof of strict monotonicity. For $d_2>d_1>0$, put $\rho_c=d_1/d_2$. Scale a Gaussian observation by $\rho_c$ and add independent noise with covariance $(1-\rho_c^2)\Sigma$. The centered alternative is unchanged; every null for $d_2$ maps into the null for $d_1$. Applying the optimal $d_1$ rule yields a feasible $d_2$ rule attaining its value. As a randomized function of the original observation it takes values strictly between zero and one everywhere: full-support Gaussian smoothing preserves positive probabilities of both acceptance and rejection. It cannot be optimal at $d_2$, whose optimum is uniquely deterministic by Theorem 10.1. Thus the increase is strict.

Proof of the operational design conclusion. Along any subsequence $u/\delta\to\eta\in[0,K_b]$, the exact boundary expansion yields

$$
nug^2\longrightarrow c\eta(1-\eta/K_b)^2.
$$

For interior $\eta$, Theorem 8.1 identifies actual attainable power with $\beta_G$ at the corresponding $d$. At either endpoint the exact classical-boundary KL comparison and Pinsker give limiting power at most $\alpha$; constant randomization attains it. The cubic expression has a unique maximum at $\eta=K_b/3$, and strict Gaussian monotonicity makes every other interior limit strictly worse. Compactness of weight proportions handles arbitrary varying sequences, proving necessity as well as attainment. This necessity uses $n\delta^3\to c\in(0,\infty)$; it is not asserted in degenerate sample regimes.

## 13. Attribution, independent reviews and remaining boundaries

The source model and separable-measurement question are literature-attested in Sihag–Patra–Pan arXiv:2612.00261v1 §IX, with the classical response form in Eq. (4) and witness in Eq. (7). The exact qutrit positive fixture, Alice tables, both separable Bob projectors, fixed Charlie effects, rational observed behavior and original noiseless rational endpoint are project-derived antecedents in Requests #1303 comments 7362467335 and 7362484347. Their exact fetched snapshots and primary-text excerpts accompany this volume in the evidence directory's audit subdirectory. The latter comment explicitly attributes its exclusion technique to the source rectangle/Cauchy–Schwarz method.

The noisy-family classification, complete local observed-simplex decoder, uniform sample law, full-null KL constant, triangular total-variation and operational Gaussian transfers, strict Gaussian bounds, two-mean deterministic optimum and finite-positive-window design necessity are repo-derived here from the following exact working texts. No literature-priority claim is made for these extensions or for the standard methods used in their proofs.

The [original depolarization proof](uc-separable-source-noise-evidence/proof.txt) is paired with [audit/review.txt](uc-separable-source-noise-evidence/audit/review.txt). The [full-weight classification](uc-separable-source-noise-evidence/full-weight-classicality.txt) and [optimized sample theorem](uc-separable-source-noise-evidence/observational-sample-threshold.txt) are paired with [full-transfer-audit/review.txt](uc-separable-source-noise-evidence/full-transfer-audit/review.txt), including its direct necessity repair. The [local simplex and uniform samples](uc-separable-source-noise-evidence/local-classical-boundary-and-uniform-samples.txt) are paired with [local-transfer-audit/review.txt](uc-separable-source-noise-evidence/local-transfer-audit/review.txt); its uniform-gap wording clarification is explicit in §5.

The [sharp KL proof](uc-separable-source-noise-evidence/local-kullback-leibler-distance.txt) is paired with [kl-audit/review.txt](uc-separable-source-noise-evidence/kl-audit/review.txt). The [critical-window experiment](uc-separable-source-noise-evidence/critical-window-gaussian-testing.txt) is paired with [gaussian-window-audit/review.txt](uc-separable-source-noise-evidence/gaussian-window-audit/review.txt). The [strict bounds](uc-separable-source-noise-evidence/strict-gaussian-power-bounds.txt) and [least-favorable-pair proof](uc-separable-source-noise-evidence/gaussian-least-favorable-pair.txt) are paired with [gaussian-pair-audit/review.txt](uc-separable-source-noise-evidence/gaussian-pair-audit/review.txt). The earlier critical-window note only proves nondecreasing Gaussian power and leaves its optimization unevaluated; §§10–12 supply the later approved deterministic solution and strict monotonicity needed for design necessity.

These supplied independent Codex CLI reviews approve the respective ordinary proofs; they do not constitute kernel verification, official remote acceptance, or a new independent review by this manuscript's assembler. The additional Pro check remains caller-owned. The manuscript makes no claim about the distinct unflagged $2\times2$ construction, global completeness of this single witness on every observed distribution, non-iid source drift, or a finite-$n$ exact sampling constant. Its full-simplex completeness is local as quantified in Theorem 4.1, its all-weight completeness is for the exact physical family, and its exact testing power is an asymptotic operational result at the specified scales.

## 追加锚（本行以下为增补区）
