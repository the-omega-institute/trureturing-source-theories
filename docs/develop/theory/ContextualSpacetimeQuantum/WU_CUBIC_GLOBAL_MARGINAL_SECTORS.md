# Global marginal sectors for Wu's signed two-mode cubic inequality

This continuation of §39 follows the uniform cold-marginal neighborhood in Theory #191. [Previous volume, §39](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#39-global-marginal-sectors-for-wus-cubic-inequality) · [Pinned §38](https://github.com/the-omega-institute/trureturing-source-theories/blob/439b38583a540f690ac510cea24b8fce1aa74f45/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#38-uniform-cold-marginal-neighborhood-for-wus-cubic-car-inequality)

## 39.1. Physical normalization and conditional deficits

Use occupation order $00,01,10,11$, with the warm mode first. Set $e=|0\rangle\langle 1|$, $Z=\operatorname{diag}(1,-1)$, and let $1\le r\le R<\infty$ be the cube roots of the two Gibbs odds. Put $d_t=\operatorname{diag}(1,t^3)/(1+t^3)$, $D=d_r\otimes d_R$, and $G=D^{1/6}$. The warm jump is $J_r=e\otimes I$. The cold jump is $J_R=Z\otimes e$ for CAR and $J_R=I\otimes e$ for the commuting sign. These are $E_{02}+E_{13}$ and $E_{01}\mp E_{23}$, respectively for the two signs of the cold jump, in zero-based matrix units, with the minus for CAR. Define

$$
\alpha=\alpha_3^\ast(3\log R)
=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\qquad
\alpha(1)=\frac12,\qquad \gamma_t=\frac9{4(1+t^3)}.
$$

For a complex density $\rho$ write $\Delta(\rho)=E_r(\rho)+E_R(\rho)-\alpha D_{\rm rel}(\rho\Vert D)$. For eigenpairs $(x_i,v_i)$ of $S^{1/3}$ the mode energy is

$$
E_t(S)=\gamma_t\sum_{i,j}(t x_i-x_j)^2(t x_i+x_j)
 |\langle v_i,J_t v_j\rangle|^2. \qquad (1)
$$

Wu v1 (3.20)–(3.27) fixes the signed convention. Differentiating (3.26) with the positive-generator sign gives diagonal occupation actions $2b_t(X_{00}-X_{11})$ and $2a_t(X_{11}-X_{00})$ and off-diagonal rate one, where $a_t=1/(1+t^3)$ and $b_t=1-a_t$. With warm last-added, (3.24) conjugates the spectator channel by $\operatorname{diag}(I,-Z)$ for CAR, giving opposite spectator jump signs on the two warm occupations. A global phase on either jump cancels. The generator is $L_t=2a_t K_{J_t}+2b_t K_{J_t^\ast}$ for $K_J(X)=\{J^\ast J,X\}/2-J^\ast XJ$. Occupation projections commute with $G$, and $GJ_tG^{-1}=t^{-1/2}J_t$. For $Y=GXG$ the two sandwiched gains are $-2a_t t J_t^\ast Y J_t$ and $-2b_t t^{-1}J_t Y J_t^\ast$. Tracing against $(9/8)Y^2$ gives the two mixed coefficients below. The affine terms contribute $t^3$ on the target occupation and $1$ on the source. Expanding (1) thus gives the physical trace formula.

$$
\begin{aligned}
E_t(S)=\gamma_t\big[&
 \operatorname{Tr}S(t^3J_tJ_t^\ast+J_t^\ast J_t)\\
 &-t^2\operatorname{Tr}(S^{2/3}J_t S^{1/3}J_t^\ast)
 -t\operatorname{Tr}(S^{1/3}J_t S^{2/3}J_t^\ast)\big]. \qquad (2)
\end{aligned}
$$

Wu's entropy in (2.1), (2.4), and (3.54)–(3.55) at $s=3$ equals $\operatorname{Tr}(Y^3)D_{\rm rel}(\rho\Vert D)$ for $\rho=Y^3/\operatorname{Tr}(Y^3)$. The physical deficit at nonzero $X\ge0$ is $\operatorname{Tr}(Y^3)\Delta(\rho)$, and every density is realized by $X=G^{-1}\rho^{1/3}G^{-1}$. We use ordinary traces, natural logs, and continuous values at zero eigenvalues. At $X=0$ the deficit is zero. At the benchmark $(r,R)=(2,16)$, $\alpha=255/(1456\log2)$. [Wu v1, (3.54)–(3.55)][wu39-wu]

For either pinch put the chosen mode first with jump $e\otimes I$. To choose the cold mode, use the ordinary swap for the commuting model and $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ for CAR. The fermionic swap interchanges the physical jumps under common conjugation and transports the product Gibbs density and the occupation projections. Its transported occupation weights, block traces and spectra, pinching entropy, and Frobenius norm of the coherence are preserved. The cold-occupation argument uses the diagonal weight of the ordinary cold marginal. The spectator jump is $Z\otimes e$ or $I\otimes e$.

Write $t$ for the chosen odds and $u$ for the spectator odds. Write $\rho=\begin{pmatrix}A&C\\C^\ast&B\end{pmatrix}$, $P=\operatorname{diag}(A,B)$, $m_0=q=\operatorname{Tr}A$ and $m_1=1-q$. Let $\sigma_i$ denote the normalized blocks for $m_i>0$. With $\phi(S)=\operatorname{Tr}S\log S$ let

$$
\begin{aligned}
H&=\phi(\rho)-\phi(P)=D_{\rm rel}(\rho\Vert P),&
k_t(q)&=D_{\rm KL}((q,1-q)\Vert\operatorname{diag}d_t),\\
d_u^\alpha(\sigma)&=E_u(\sigma;e)-\alpha D_{\rm rel}(\sigma\Vert d_u),&
C_u(P)&=\sum_{i:m_i>0}m_i d_u^\alpha(\sigma_i).
\end{aligned}
$$

The logs of $P$ and $D$ and the support inclusion $\rho\le2P$ give the entropy chain identity including the PSD boundary. At $P$ the spectator energies split into the two blocks and their relative jump sign cancels. Lieb concavity makes (2) convex in $S$. The average over conjugation by $Z\otimes I$ pinches $\rho$. Each jump is invariant up to sign, hence $E_v(\rho)\ge E_v(P)$ for both modes. The exact decomposition is

$$
\Delta(\rho)=E_t(\rho)-\alpha[k_t(q)+H]
                  +[E_u(\rho)-E_u(P)]+C_u(P). \qquad (4)
$$

Wu's single-qubit theorem and continuity give $d_v^\alpha\ge0$. Indeed $\alpha\le\alpha_v=\alpha_3^\ast(3\log v)$ for either mode. The reciprocal of the coefficient at $\beta=3\log v$ is $(2\beta/9)[\coth(\beta/6)+\coth(\beta/3)]$ and increases strictly since $x\coth x$ increases for $x>0$. Lemma 35.3 and (35.8)–(35.9) give equality only at $d_v$. The radial derivative changes strictly from negative to positive across root ratio $v$, and the angular square forces the Gibbs orientation there for $v>1$. At $v=1$ the radial equality forces equal eigenvalues. The increasing greater-root-ratio branch excludes pure equality at finite odds. Reducing the coefficient adds a nonnegative relative entropy term. Thus the conditional sum is nonnegative and vanishes exactly when every occupied conditional block is Gibbs. [Wu v1, Theorem 3.1][wu39-wu] · [Pinned §35 and Lemma 35.3][wu39-prior]

For a nonzero coherence ray let $\rho_s=P+sK$, where the upper-right block of $K$ is $A^{1/2}T_0 B^{1/2}$ with $\|T_0\|_{\rm op}=1$ and $0\le s\le1$. The factorization of a positive block matrix gives this representation for the coherence with its suitable amplitude $s$. Set $g=[s^2](E_t(\rho_s)+E_u(\rho_s))$ and $W=E_t(P)-\alpha k_t(q)$, and write $H(s)=D_{\rm rel}(\rho_s\Vert P)$. With $a_i,b_j$ the block eigenvalues the bounds are

$$
\begin{aligned}
E_t(\rho_s)+E_u(\rho_s)-E_t(P)-E_u(P)&\ge s^2 g,\\
H(s)&\le s^2H(1)\le s^2\sum_{i,j}|(T_0)_{ij}|^2 S(a_i,b_j),\\
S(a,b)&=(a+b)\log(a+b)-a\log a-b\log b. \qquad (5)
\end{aligned}
$$

The determinant entropy bound comes from pinned §37.1. The Schur complement determinant ratio is $\det(I-s^2 M_z)$ with $M_z\ge0$. Integrating the positive power series for $-\log\det(I-s^2 M_z)$ gives the first entropy inequality. Unitary dilation of the contraction and trace Araki–Lieb–Thirring at integer powers give the diagonal bound. The quadratic growth estimate is pinned §37.2. Each negative mixed trace has an inverse-resolvent loss of the form $s^2\langle b,(I-s^2 V^2)^{-1}b\rangle$ under the integral after averaging the two signs of $s$, with $-I\le V\le I$. It dominates its quadratic coefficient, obtained by dominated convergence on any compact subinterval of $|s|<1$ using the loss at a larger amplitude there. Continuity includes $s=1$. Pinned §37.3 gives the explicit signed Hessian. These arguments use parity covariance and positivity at both ray endpoints and extend to variable marginals. The positive matrix margin of Theorem 37.1 uses the exact ordinary cold Gibbs marginal at $(2,16)$ for CAR. At a singular $P$ one compresses the jumps in mixed traces to $\operatorname{supp}P$ and leaves the affine terms as affine forms. The support is parity invariant and contains both signs of the ray, so the same bounds apply. [Pinned §37][wu39-fixed]

Weighted Young in the two block eigenbases bounds the mixed traces at $P$ by $q^p(1-q)^{1-p}$ using the doubly stochastic squared overlaps and normalizing the blocks. Hence $E_t(P)\ge e_t(q)$, the diagonal single-qubit energy given in (8), and $W\ge0$. Equation (4) on the ray now gives

$$
\Delta(\rho_s)\ge (1-s^2)[W+C_u(P)]+s^2[W+C_u(P)+g-\alpha H(1)] .\qquad (6)
$$

At $C=0$ the decomposition gives $W+C_u(P)$. In the warm notation $\Delta=F+C_R(P)$, with $F=E_r(\rho)-\alpha[k_r(q)+H]+E_R(\rho)-E_R(P)$. The witness below tests the quadratic estimate for this $F$.

## 39.2. Cold occupation sectors

**Theorem 39.1 (All ranks on the cold occupation cuts).** For either exchange sign use the physical conventions in §39.1 and let $q=\langle0|\operatorname{Tr}_{\rm warm}\rho|0\rangle$. At $R=16$, for every $1\le r\le16$, every complex density with $0\le q\le1/23000$ or $7/15\le q\le1$ satisfies $\Delta(\rho)>1/100000$. This covers the entire joint fiber over each such physical marginal, including arbitrary marginal off-diagonal entries and all ranks. More generally at $1\le r\le R$ with $R\ge16$, every density with $q\ge47/100$ satisfies $\Delta(\rho)>\gamma_R/10$, and every density with $q\le 1/(6R^3)$ satisfies $\Delta(\rho)>\gamma_R/40$.

**Proof.** Choose the cold pinch so $t=R$, and write $U=\|C\|_F^2$. For the compression estimate at a general $t$ let $S=\rho^{2/3}$. For a member $v$ of a compression eigenbasis of $S_{ii}$, the convexity of $x^{3/2}-(3/8)x^2$ on $[0,1]$ gives

$$
\langle v,S^{3/2}v\rangle-\langle v,Sv\rangle^{3/2}
  \ge \frac38\big(\langle v,S^2v\rangle-\langle v,Sv\rangle^2\big).
$$

The difference on the right is the squared norm of the component of $Sv$ outside the plane. For the occupation projection, the squared Hilbert–Schmidt commutator norm is twice the squared norm of the off-diagonal block. The divided difference of $x^{3/2}$ in the eigenbasis of $S$ is bounded by $3/2$, giving $\|C\|_F\le(3/2)\|S_{01}\|_F$. Summing the spectral measure bound gives

$$
\operatorname{Tr}(S_{ii}^{3/2})\le m_i-U/6. \qquad (7)
$$

For $Y=\rho^{1/3}$, the spectral measure at an eigenvector of $Y_{ii}$ has a variable $X\in[0,1]$ of mean $y$. Then $\mathbb E[X^3]-y^3=\mathbb E[(X-y)^2(X+2y)]$. The variance of $X^3$ is at most $\mathbb E[(X^3-y^3)^2]\le3\mathbb E[(X-y)^2(X+2y)]$ since $(X^2+Xy+y^2)^2\le3(X+2y)$. This variance bounds the squared norm of the component of $\rho v$ outside the plane. Summing over the compression eigenbasis gives $\operatorname{Tr}(Y_{ii}^3)\le m_i-U/3$.

The mixed traces of (2) are $\operatorname{Tr}(S_{00}Y_{11})$ and $\operatorname{Tr}(Y_{00}S_{11})$. Schatten Hölder bounds them by $(q-U/6)^{2/3}(1-q-U/3)^{1/3}$ and $(q-U/3)^{1/3}(1-q-U/6)^{2/3}$ respectively. Taking tangents of the concave weighted geometric means at the undiminished masses gives, for $0<q<1$,

$$
\begin{aligned}
E_t(\rho)&\ge e_t(q)+K_t(q)U,\\
e_t(q)&=\gamma_t(tq^{1/3}-(1-q)^{1/3})^2(tq^{1/3}+(1-q)^{1/3}),\\
K_t(q)&=\frac{\gamma_t}{9}\big[t^2(\omega+\omega^{-2})+
                         t(\omega^{-1}+\omega^2)\big],\quad
\omega=((1-q)/q)^{1/3}. \qquad (8)
\end{aligned}
$$

At $q=0,1$ the coherence vanishes and $E_t\ge e_t$ suffices. There are two entropy caps. Recording occupation in an orthogonal register by an isometry gives marginals $P$ and $\operatorname{diag}(q,1-q)$ with joint entropy that of $\rho$. Araki–Lieb gives $H\le h(q)$, where $h(q)=-q\log q-(1-q)\log(1-q)$. Also $\rho\le Q=P+\operatorname{diag}((CC^\ast)^{1/2},(C^\ast C)^{1/2})$. Indeed $Q-\rho$ has off-diagonal $-C$ and is positive by splitting into scalar two-by-two matrices in singular-vector bases. For a normalized block diagonal reference $Q/\operatorname{Tr}Q$, the relative entropy splits as $H$ plus the relative entropy from $P$ to that reference. Operator log monotonicity gives $D_{\rm rel}(\rho\Vert Q/\operatorname{Tr}Q)\le\log\operatorname{Tr}Q$, with continuity on the support at singularity. As $\|C\|_1\le\sqrt2\|C\|_F$,

$$
H\le \min\{h(q),\log(1+2\sqrt{2U})\}. \qquad (9)
$$

Substituting (8)–(9) into (4), with the spectator Jensen gain and conditional deficits nonnegative, gives

$$
\begin{aligned}
\Delta &\ge f_R(q)+K_R(q)U+
                \alpha\max\{0,h(q)-\log(1+2\sqrt{2U})\},\\
f_R(q)&=e_R(q)-\alpha[\log(1+R^{-3})+3q\log R]. \qquad (10)
\end{aligned}
$$

Here $U$ is the joint coherence of the cold pinch. At the two pure occupation endpoints (10) means $\Delta\ge f_R(q)$. The parity argument for the spectator Jensen gain applies to either sign.

For $R\ge16$ and $7/15\le q\le13/25$, put $U_0=123/1000$. The replay gives $h(q)\ge h(7/15)>\log(1+2\sqrt{2U_0})$. The derivative of $b(U)=\log(1+2\sqrt{2U})$ is at least $2$ when $0<U\le1/8$. Thus $h(q)-b(U)\ge2(U_0-U)$ when $0\le U\le U_0$. Here $19/20\le\omega\le21/20$, so $K_R/\gamma_R\le(R^2+R)/3$. Differentiation and the value at 16 give $\log R\le(11/60)R$ for $R\ge16$, and $(R^2-1)/(R^2+R+1)>9/10$. The coefficient formula gives $\alpha/\gamma_R\ge(18/11)R^2$ and therefore $2\alpha\ge K_R$. For $U\le U_0$ the two nonnegative terms after $f_R$ in (10) cost at least $K_R U_0$ in total, and for $U\ge U_0$ the energy term alone gives this lower bound.

At $R=16$, $e_R$ is affine minus positive multiples of the two concave weighted geometric means, hence convex. It has its zero minimum at $1/4097$ and the subtracted field has positive slope. Thus $f_R$ is decreasing through the first cut and the replay gives $f_R(1/23000)>0.000011$. On the upper side $f_R(7/15)>f_R(2/5)$, so convexity gives monotonic increase from $7/15$. For $q\ge51/100$ use $f_R(51/100)>0.00047$. For $7/15\le q\le51/100$ the replay gives $f_R>-0.00388$ and $K_R>0.03256$. For the second bound, $\omega+\omega^{-2}$ decreases and $\omega^{-1}+\omega^2$ increases with $\omega$ on the relevant interval, so endpoints suffice. Thus $f_R+K_R U_0>1/100000$ there. All these scalar comparisons are rational interval bounds.

For arbitrary $R\ge16$, expansion of (10) gives

$$
\begin{aligned}
f_R(q)/\gamma_R&=c_R+R^2q(1-\omega)+Rq(1-\omega^2)
                     -qR(4R+2)/(R^2+R+1),\\
c_R&=1-(\alpha/\gamma_R)\log(1+R^{-3})>22/25. \qquad (10a)
\end{aligned}
$$

The constant bound uses $\alpha\le\alpha(16)<13/50$ and $\log(1+R^{-3})\le R^{-3}$. Also $R(4R+2)/(R^2+R+1)<4$. For $q\ge13/25$, use $\omega\le39/40$ and $(4R+2)/R^3\le33/2048$. Since $1/40-33/2048>1/125$, (10a) gives $f_R(q)>\gamma_R R^2 q/125>\gamma_R/10$, including $q=1$.

On $47/100\le q\le1/2$, $1\le\omega\le25/24$. The bound $K_R/\gamma_R\ge[R^2(25/24+(24/25)^2)+2R]/9$ follows from (8). Subtract the upper cost $28/25+R^2/48+R[(25/24)^2-1]/2$ from this lower bound times $U_0$. The resulting quadratic has positive leading coefficient and derivative $1767339/10000000$ at $R=16$, where its value is $968963/5625000>1/10$. On $1/2\le q\le13/25$, use $f_R/\gamma_R\ge-4/3$ and $K_R U_0/\gamma_R\ge (19/20)R^2 U_0/9$. Their sum is at least $1244/625$ and increases in $R$. These comparisons prove the high occupation cut.

For the remaining lower cut set $q_0=1/(6R^3)$. Convex $e_R$ attains its minimum at $1/(1+R^3)>q_0$, so $f_R$ decreases on $[0,q_0]$. At $q_0$ one has $0.550<Rq_0^{1/3}<0.551$ and $(1-q_0)^{1/3}>0.9999$. For the two subtracted fields use $\alpha\le13/50$, $\log(1+R^{-3})\le R^{-3}$ and $3\alpha\log R\le9/4$. Their sum divided by $\gamma_R$ is at most $(26/225+1/6)(1+R^{-3})$. Consequently

$$
f_R(q_0)/\gamma_R\ge
 (0.9999-0.551)^2(0.9999+0.550)-(26/225+1/6)(1+16^{-3})
 =\frac{540559804447}{18000000000000}>\frac1{40}.
$$

This proves all the claimed bounds. [Rational replay][wu39-replay]

At $q=1/2$ every cold marginal with diagonal $(1/2,1/2)$ and off-diagonal $z$ with $|z|\le1/2$ is allowed. For a faithful CAR example at $(2,16)$ conjugate $\operatorname{diag}(1,9,40,50)/100$ by $V\otimes U$, where

$$
 V=\frac15\begin{pmatrix}\sqrt{24}&-1\\1&\sqrt{24}\end{pmatrix},
 \qquad U=\frac1{\sqrt2}\begin{pmatrix}1&i\\ i&1\end{pmatrix}.
$$

Its cold off-diagonal is $9i/100$, its warm empty occupation is $33/250$, and both occupation coherences are present. The spectrum is simple, with normalized middle cube gap $31/50$. This exceeds the $1/500$ cone cutoff of Theorem 36.1. Its general bound (36.2) also fails to certify this example. At $(2,16)$ and $B\ge16$, the positive term is $\mu<54/16^7$, and the cost is at least $9/2$ times the normalized gap. The smaller middle root divided by the largest is $(9/50)^{1/3}<999/1000$, the lower edge in (34.16) of Theorem 34.3 in §34.4. [Pinned §§34–36][wu39-prior]

## 39.3. Matched bases and rank-one blocks

**Theorem 39.2 (Matched occupation blocks at finite odds).** At every $1\le r\le R<\infty$, for either exchange sign and either occupation pinch, suppose $A$ and $B$ are diagonal in orthonormal spectator bases $(a_0,a_1)$ and $(b_0,b_1)$ respectively, with $C=\sum_i c_i|a_i\rangle\langle b_i|$ for complex $c_i$. Let $S_i$ be the restriction of $\rho$ to the plane spanned by $|0,a_i\rangle,|1,b_i\rangle$, and set $u_i^{(p)}=(S_i^p)_{00}$, $v_i^{(p)}=(S_i^p)_{11}$ and $\lambda=|\langle a_0,b_0\rangle|^2$. The sufficient rearrangement condition is

$$
\begin{aligned}
G_t=\gamma_t\big[&
 t^2(u_0^{(2/3)}-u_1^{(2/3)})(v_0^{(1/3)}-v_1^{(1/3)})\\
 &+t(u_0^{(1/3)}-u_1^{(1/3)})(v_0^{(2/3)}-v_1^{(2/3)})\big],\qquad
 (1-\lambda)G_t\ge0. \qquad (12\text{–}13)
\end{aligned}
$$

On this sector $\Delta(\rho)\ge0$, with equality exactly at $\rho=D$, or $X=cI$ with $c\ge0$ in observable coordinates. In particular, if each diagonal block has rank at most one for either occupation pinch, the inequality is strict in trace-one normalization with any positivity-allowed coherence.

**Proof.** In the matched bases $\rho$ is the direct sum of the two positive logical qubits $S_i$. For the chosen jump $e\otimes I$,

$$
 \operatorname{Tr}(\rho^p J_t\rho^{1-p}J_t^\ast)
    =\sum_{i,j}u_i^{(p)}v_j^{(1-p)}|\langle a_i,b_j\rangle|^2. \qquad (11)
$$

The squared overlaps have diagonal $\lambda$ and off-diagonal $1-\lambda$. Thus (2) gives $E_t(\rho)=\sum_i E_t(S_i;e)+(1-\lambda)G_t$. Loewner ordering of $S_0,S_1$ in their logical coordinates suffices for (13) by operator monotonicity of the powers. Their complex off-diagonal phases are retained.

Let $M_i=\operatorname{Tr}S_i$ and let $I_{\rm cl}$ be the mutual information of the label $i$ and the occupation in the classical mass table with columns $((S_i)_{00},(S_i)_{11})$. Direct-sum entropy gives

$$
 \sum_{i:M_i>0}M_iD_{\rm rel}(S_i/M_i\Vert d_t)=H+k_t(q)+I_{\rm cl}. \qquad (14)
$$

Both sides contain $\phi(\rho)-\operatorname{Tr}\rho\log(d_t\otimes I)$. The conditional sum on the left differs from $H+k_t(q)$ by the classical entropy deficit of the joint table against the product of the row and column masses. Substitution into (4) gives

$$
\Delta=\sum_{i:M_i>0}M_i d_t^\alpha(S_i/M_i)
       +\alpha I_{\rm cl}+(1-\lambda)G_t+[E_u(\rho)-E_u(P)]+C_u(P).
       \qquad (15)
$$

The spectator energy is the signed physical one. Under (13) every term is nonnegative. Equality forces each occupied logical qubit to be $d_t$, hence $C=0$ and $q=(1+t^3)^{-1}$. The exact conditional deficits force both normalized diagonal blocks to equal $d_u$. This gives $\rho=D$, which realizes equality in simultaneously matched Gibbs eigenbases.

When $A,B$ both have rank at most one, positivity confines $C=A^{1/2}TB^{1/2}$ to the two chosen lines with $\|T\|_{\rm op}\le1$, including a zero diagonal block. One $S_i$ is then zero, and positivity of the powers of the other $S_i$ gives (13). Each occupied conditional spectator state is pure, so it has strictly positive deficit at every finite $u$, including $r=R=1$. The argument allows arbitrary orientations of the two lines and all allowed amplitudes. The spectator Jensen gain in (15) still applies when the CAR spectator jump couples the logical planes.

For a faithful example at $(2,16)$ use the warm pinch and set

$$
 S_0=\operatorname{diag}(1/100,1/20),\qquad
 S_1=\begin{pmatrix}3/20&i/40\\-i/40&79/100\end{pmatrix},
 \qquad a_1=(1,i\sqrt3)/2,\quad b_1=(1,\sqrt3)/2,
$$

with orthonormal completions $a_0,b_0$. The diagonals of $S_1-S_0$ are $14/100$ and $74/100$ with off-diagonal modulus $1/40$, so $S_1\ge S_0$. The overlap is $\lambda=5/8$ and the cold marginal has empty occupation $7/25$ and off-diagonal $\sqrt3(37-7i)/200$. The four eigenvalues are distinct and positive. The rational replay puts the normalized middle cube gap in $[0.124,0.126]$, above the $1/500$ cone cutoff of Theorem 36.1 in §36. The general bound (36.2) has $\mu<54/16^7$ at $(2,16)$ for $B\ge16$, with cost at least $9/2$ times the gap. The smaller middle root, normalized by the largest, is below $999/1000$, the lower edge in (34.16) of Theorem 34.3 in §34.4. This state lies between the cold cuts of Theorem 39.1 and satisfies the matched criterion. [Pinned §§34–36][wu39-prior] · [Rational replay][wu39-replay]

## 39.4. Explicit enlargement at the benchmark

**Corollary 39.3 (Near rank-one occupation blocks).** At $(r,R)=(2,16)$ with either exchange sign, let $A,B$ be the diagonal blocks of either occupation pinch. If $\eta=\lambda_{\min}(A)+\lambda_{\min}(B)\le 2^{-128}$, then $\Delta(\rho)>1/4000$ for any complex density with those blocks.

**Proof.** For a pure conditional spectator state of empty occupation $v$, the two mixed traces in (2) both equal $v(1-v)$. Thus its deficit at spectator odds $u$ is

$$
\begin{aligned}
d_u^\alpha(\mathrm{pure})={}&\gamma_u-\alpha\log(1+u^{-3})\\
 &+\big[\gamma_u(u^3-1-u^2-u)-3\alpha\log u\big]v
   +\gamma_u(u^2+u)v^2. \qquad (16)
\end{aligned}
$$

Completing the square on the whole real line and evaluating with rational intervals gives strict floors $1/2100$ at $u=16$ and $1/5$ at $u=2$. By (15) the rank-one block strata have the corresponding uniform positive deficit.

Project onto one top eigenvector per block with projection $Q$. The complement has mass $\eta$. By positive-block factorization and the trace bounds for the diagonal blocks, the norm of the off-diagonal part in $Q,I-Q$ is at most $\sqrt{\eta(1-\eta)}$. In $\rho' = Q\rho Q/(1-\eta)$ the renormalization changes the projection block by norm at most $\eta$, and the discarded diagonal block has norm at most $\eta$. Thus $h=\|\rho-\rho'\|_{\rm op}\le2\sqrt\eta$. The state $\rho'$ belongs to the chosen rank-one block stratum.

For $h\le1$, operator monotonicity and scalar subadditivity give $\|\rho^p-(\rho')^p\|_{\rm op}\le h^p$ for $p=1/3,2/3$. A telescoping bound for each mixed trace gives a change of at most $8h^{1/3}$, using norm-one jumps and the trace bound by four times operator norm. Each of the four mixed coefficients is at most $9/4$ in absolute value. The two affine terms change by at most $18h$ in total. For the entropy $\|\log D\|_{\rm op}=\log(36873)<16$. The scalar estimate $|x\log x-y\log y|\le h(2-\log h)\le4h^{1/3}$ for $|x-y|\le h$ follows by integrating $1+|\log x|$ from zero to $h$. Weyl's bound then gives $|\phi(\rho)-\phi(\rho')|\le16h^{1/3}$. Combining with $\alpha\le1/2$ yields $|\Delta(\rho)-\Delta(\rho')|\le256h^{1/3}$ by continuity also at $h=0$. At $\eta\le2^{-128}$, $h\le2^{-63}$ and the cost is at most $2^{-13}$. The result follows from $1/2100-2^{-13}>1/4000$. [Rational replay][wu39-replay]

## 39.5. Faithful CAR witness for the signed quadratic test

**Proposition 39.4 (Negative quadratic lower test and positive physical deficit).** At $(r,R)=(2,16)$ with CAR, use the warm pinch and the common cold basis rotated from Gibbs by $U=\begin{pmatrix}45&-28\\28&45\end{pmatrix}/53$. In that basis let $P=\operatorname{diag}(a,b,c,d)$, where

$$
 a=\frac19(1/5)^3,\quad b=\frac19-a,\quad
 c=\frac89(2/15)^3,\quad d=\frac89-c.
$$

Let $K_{03}=i\sqrt{ad}$, $K_{30}=\overline{K_{03}}$ and all other entries vanish. At $s=999/1000$ the density $\rho_s=P+sK$ is faithful. With the signed quadratic coefficient $g$ and pinching notation of (5)–(6), the following intervals hold.

| Quantity | Certified interval |
| --- | --- |
| $W+g-\alpha H(1)$ | $[-0.0000200,-0.0000180]$ |
| $W+s^2(g-\alpha H(1))$ | $[-0.0000184,-0.0000182]$ |
| $W+s^2g-\alpha H(s)$ | $[-0.0000156,-0.0000154]$ |
| Exact $F(\rho_s)$ | $[0.00109,0.00110]$ |
| $C_R(P)$ | $[0.01311,0.01312]$ |
| Exact $\Delta(\rho_s)$ | $[0.01420,0.01422]$ |

**Proof.** The determinant on the moving plane is $ad(1-s^2)>0$ for $0<s<1$, and $b,c>0$. The least mass at the stated amplitude lies strictly between $0.00000177511$ and $0.00000177512$. The warm occupation is exactly $1/9$ so $k_2=0$ and $W=E_2(P)$. The cold marginal is independent of $s$ and has empty occupation in $(0.28,0.29)$ and off-diagonal magnitude above $0.44$. To recover physical coordinates conjugate by $I\otimes U$. In the common rotated basis the warm jump is $e\otimes I$ and the cold jump is $\operatorname{diag}(U^\ast e U,-U^\ast e U)$.

The two moving masses are $(a+d\pm L_s)/2$ with $L_s=\sqrt{(d-a)^2+4s^2ad}$. The imaginary rotation on the moving plane has squared amplitude $m_s=(1-(d-a)/L_s)/2$. Each jump entry with one index in the plane mixes a real entry with a purely imaginary multiple of a real entry. Its squared modulus interpolates the original and simultaneously swapped squared entries. The warm compression to that plane vanishes and the signed cold compression is the scalar $(45)(28)/53^2$ times the identity. This gives the same interpolation for entries with both indices in the plane. The speeds in $s^2$ at zero for the masses are $(-ad/(d-a),0,0,ad/(d-a))$ and for the mixing weight the speed is $ad/(d-a)^2$. Differentiating (1) gives $g$. The replay computes the energy separately at $s=999/1000$ using the exact rotated spectrum and weights. At the endpoint $H(1)=\phi(\operatorname{diag}(a+d,b,c,0))-\phi(P)$, which agrees with the diagonal contraction bound in (5) on this one edge.

The independent audit also computed the trace of the ambient physical generator at 125 decimal digits, without the interpolation. For $Y=\rho_s^{1/3}=Y_0+sY_1+s^2Y_2+\cdots$ in the pinched basis with $Y_0=\operatorname{diag}(x_i)$, let $D_{ij}=x_i^2+x_ix_j+x_j^2$. The cube identity gives $(Y_1)_{ij}=K_{ij}/D_{ij}$ and $(Y_2)_{ij}=-\sum_k(x_i+x_k+x_j)(Y_1)_{ik}(Y_1)_{kj}/D_{ij}$. The coefficient of $s^2$ in the physical trace after conjugation gives $g\approx0.001425833930677033$. It reproduces the six replay intervals. The audit's exact endpoint comparisons give $W+C_R(P)+g-\alpha H(1)>0.01309$. The nonlinear energy gain beyond $s^2g$ and the conditional cold deficits are both positive. With the commuting sign on the same coordinates, the audit obtains $g\approx0.001521230816337441$ and a positive exact-entropy quadratic test. [Rational replay][wu39-replay]

## 39.6. Prior exclusions, remaining cases and sources

Any negative benchmark density for either sign must have $1/23000<q<7/15$, must lack a matched representation satisfying (13) for either pinch, and must have $\lambda_{\min}(A)+\lambda_{\min}(B)>2^{-128}$ for each pinch. The earlier variable-marginal warm cuts from [4], §4 also give $1/32<w<3/7$, where $w$ is the warm empty occupation. Indeed (4), the occupation register cap and $E_2(P)\ge e_2(w)$ bound the warm remainder below by
$e_2(w)-\alpha\log(9/8)-(765/1456)w$ independently of the cold marginal and for either sign. The scalar function decreases below the Gibbs weight $1/9$. Its values at $1/32$ and $3/7$ have positive rational certificates (approximately $0.006148254$ and $0.013770625$). At $3/7$ the left secant of $e_2$ from $1/9$ has slope greater than $765/1456$, and convexity gives positivity thereafter. The estimates include singular states and the cut endpoints. Theorem 37.1 itself gives a certified matrix margin for the fixed cold Gibbs marginal and CAR.

The CAR minimizer floor in Corollary 34.5 of §34.5 gives faithfulness and least-to-largest weighted root ratio at least $(3/(224R^2))^7$ for an unrestricted negative minimizer. The same floor extends to the commuting sign. Its two jumps and adjoints generate the full matrix algebra, giving faithfulness by the whole-kernel opening argument. For the crossing-weight estimate, $K_e+K_{e^\ast}$ has eigenvalues $0,1,1,2$ on the identity and Pauli matrices. The two-mode tensor sum has traceless gap one. The remaining row-sum, column-sum and stationarity estimates of Corollary 34.5 then give the same bound. The local cold-Gibbs result of [3] and the spectral and local results of [2] give their separate CAR exclusions. On a negative state's ray the bracket with conditional deficits in (6) must be negative. Its unrestricted sign, the unrestricted benchmark, the full unequal-odds two-mode inequality and Wu's Conjecture 3.14 remain open here. [Pinned §34.5][wu39-prior] · [Pinned §38][wu39-local]

Run the byte-identical audited replay with assertions enabled using §39's linked Python file, via **python3 -B replay.py** in its directory. It checks the cold occupation inequalities, benchmark pure deficits, the matched example's spectral gap and the signed CAR witness. Its Fraction intervals use rational bisection and binary rescaling of the log to $[1,2]$. For $z=(x-1)/(x+1)$, the first 30 terms of the positive series have remainder at most $2z^{61}/[61(1-z^2)]$. The separate prior replay [4] certified the warm cut constants. The independent audit accepted the sector proof, matched equality, continuity enlargement and witness, and verified the six witness interval endpoints strictly. [Rational replay][wu39-replay]

- [1] Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, arXiv:2610.33686v1. See (2.1), (2.4), Theorem 3.1, (3.20)–(3.27), and Remark 3.15 (3.54)–(3.55). [Primary source][wu39-wu]
- [2] Theory #187 at merge ae742cda5fc3d4c39571766703dd4dc5c7c8255a, manuscript SHA-256 a53d53099ce5719d1aa8502cde9ba6ba6131a0997ea86633c2051fc56931769a. See §§24, 27 and 32.8 for signed local theory, §§34–36 for physical, spectral and one-mode results, and §§37.1–37.3 for the determinant entropy bound, quadratic growth, and signed Hessian respectively. [Pinned manuscript][wu39-prior] · [Pinned §37][wu39-fixed]
- [3] The separate CAR local cold-Gibbs comparison and neighborhood from Theory #191, §38. The earlier fixed-odds milestone was suggested by the critical-angle planning discussion. The coefficient here is fixed by Wu v1 (3.55), with the log argument $3\log R$ in cube-root odds. The occupation proofs use global bounds and the actual conditional deficits. [Pinned §38][wu39-local]
- [4] *Separated cubic at odds (2,16)*, 1 December 2026, §4. Proof SHA-256 9ffc96bbdffac89f55310846dc3c38455c8a9407958f3882466b2360a6c9fc73 and replay SHA-256 b8521e64f59986afd5c8daacb4ee9ce505ae2c1a686b078eb18a7359724833af. This is the source of the variable-marginal warm cuts and earlier entropy-Hessian witness on the fixed Gibbs-marginal slice. The current witness uses exact coherence entropy away from that slice. The rational interval primitives are adapted from its replay. [Prior result cited in §38][wu39-local]
- [5] Dong, Gao, Ou, Yao and Zhou, arXiv:2606.17729v3, give the integer $(q,2)$ bound for powers of generalized qudit depolarizing channels in Theorem 3.6, the tensorized Gross-curve bound for primitive reversible qubit PODS powers for real $q\ge2$ in Theorem 3.14, exact qubit 2-LSI tensorization, and sharp generalized qubit depolarizing $(q,2)$ estimates in §4. Beigi and Mehrabi, arXiv:2610.28902v1, Theorem 15 gives sharp bosonic 2-LSI tensorization with a bosonic hypercontractive consequence. Their exponents or channel families differ from the signed two-mode cubic Dirichlet inequality. [Dong–Gao–Ou–Yao–Zhou v3](https://arxiv.org/html/2606.17729v3) · [Beigi–Mehrabi v1](https://arxiv.org/html/2610.28902v1)
- [6] Elliott H. Lieb, *Convex Trace Functions and the Wigner–Yanase–Dyson Conjecture*, Adv. Math. 11 (1973), 267–288, for joint concavity in (2). [Paper](https://doi.org/10.1016/0001-8708(73)90011-X)

The accepted input proof SHA-256 is 6db0b6a173ae87f3200d3fd7a49cd6a0647f5cd42f1118ed7eb90ce265ee1104. The independent audit SHA-256 is 9d15bfbf7219dc47b2065bcb63f741fee97102a595c5606c1cd826db963a6793. The published replay SHA-256 is 6e1b79fb9132a98e60255c128a8d4ff341044be47bbf7793a3fcc97ba8b4d084.

[wu39-wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[wu39-prior]: https://github.com/the-omega-institute/trureturing-source-theories/blob/ae742cda5fc3d4c39571766703dd4dc5c7c8255a/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
[wu39-fixed]: https://github.com/the-omega-institute/trureturing-source-theories/blob/ae742cda5fc3d4c39571766703dd4dc5c7c8255a/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#37-wu-cubic-inequality-on-the-cold-gibbs-marginal-slice
[wu39-local]: https://github.com/the-omega-institute/trureturing-source-theories/blob/439b38583a540f690ac510cea24b8fce1aa74f45/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#38-uniform-cold-marginal-neighborhood-for-wus-cubic-car-inequality
[wu39-replay]: ../../wu-global-marginal-sectors-20261202/replay.py

## 追加锚（本行以下为增补区）
