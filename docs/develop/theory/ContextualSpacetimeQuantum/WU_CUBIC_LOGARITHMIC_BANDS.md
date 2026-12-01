# The sharp square-root logarithmic-band weight for cubic Gibbs entropy

Small perturbations of a Gibbs base in a square-root weighted sum of logarithmic bands control the cubic entropy curvature in every Hermitian direction. At fixed nontracial odds, weakening the band exponent makes both the quadratic-form comparison and the actual mass-normalized entropy comparison fail. The band estimate also gives a transverse Bregman inequality for Wu’s signed-spin cubic deficit. This companion uses the radial entropy estimate, extreme-occupation construction and signed-spin estimates of the main Wu volume. [Wu companion volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md) · [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 1. Cubic entropy and the logarithmic bands

Use finite-dimensional complex Hilbert spaces, the ordinary trace, the operator norm $\|\cdot\|$ and the Hilbert–Schmidt norm $\|\cdot\|_2$. For each positive definite reference $B$ let $s_X=\operatorname{Tr}X^3$ and define, for $X>0$,

$$
\operatorname{Ent}_B(X)=
\operatorname{Tr}X^3\bigl(\log X^3-\log(B^3/s_B)\bigr)-s_X\log s_X.
$$

For a differentiable functional $F$ write its Bregman remainder as $R_F(N,M)=F(N)-F(M)-DF(M)[N-M]$. For eigenvalues $b_r$ of $B$ and a Hermitian matrix $V$ written in a $B$-eigenbasis, put

$$
\ell(x,z)=\int_0^\infty\frac{dt}{(x+t)(z+t)}=\log[x,z],
\qquad
P_B(V)=\sum_{r,j}(b_r^2+b_rb_j+b_j^2)\ell(b_r,b_j)|V_{rj}|^2.
$$

**Proposition 1.1 (exact Gibbs quadratic coefficient).** If $A>0$ and $\operatorname{Tr}A^3=1$, then for every Hermitian $V$,

$$
\frac12D^2\operatorname{Ent}_A(A)[V,V]
=\frac32P_A(V)-\frac92(\operatorname{Tr}A^2V)^2 .
$$

Proof. In the powered-density variable $U=X^3$, the differential of $\operatorname{Tr}U(\log U-\log A^3)-s\log s$, $s=\operatorname{Tr}U$, vanishes at $U=A^3$. Its Hessian on a variation $W$ is $\operatorname{Tr}(W D\log(A^3)[W])-(\operatorname{Tr}W)^2$. For $W=A^2V+AVA+VA^2$, its entry multiplier is $x^2+xz+z^2$ in the $A$ basis, its trace is $3\operatorname{Tr}A^2V$, and $\ell(x^3,z^3)=3\ell(x,z)/(x^2+xz+z^2)$. Substitution proves the formula. Under Gibbs centering $\operatorname{Tr}A^2V=0$, the coefficient is precisely $(3/2)P_A(V)$. $\square$

For the rest of the matrix comparison take $A>0$, $\operatorname{Tr}A^3=1$, and let $P_i$ be the spectral projection of $\log A$ on $[i,i+1)$ for $i\in\mathbb Z$. For a Hermitian base perturbation $H_0$ set

$$
h_d=\sup_i\|P_{i+d}H_0P_i\|,
\qquad U_d=(1+|d|)^{1/2},
\qquad m=\sum_d U_d h_d .
$$

**Theorem 1.2 (square-root logarithmic-band comparison).** Let $H_0,H$ be Hermitian, put $M=A^{1/2}(I+H_0)A^{1/2}$, $N=A^{1/2}(I+H)A^{1/2}$ and $Y=N-M$. Suppose $m\le1/4$ and $\tau=\max(\|H_0\|,\|H\|)\le1/8$. For an absolute constant $C$, independent of dimension and the spectrum of $A$,

$$
P_M(V)\le(1+Cm)P_A(V)\quad\text{for every Hermitian }V,
\qquad
R_{\operatorname{Ent}_A}(N,M)\le[1+C(m+\tau)]\frac32P_A(Y).
$$

The hypotheses on the direction in the second comparison are exactly those supplied by the two endpoints.

Proof. For $g(s)=s/(1-e^{-s})$ with $g(0)=1$, one has $x\ell(x,z)=g(\log(x/z))$ and $0<g(s)\le1+s_+$. For $s\ge0$, $g(s)\ge\max(1,s)$. Evaluating the spectral weight $w(x,z)=(x^2+xz+z^2)\ell(x,z)$ at the larger of its two arguments gives

$$
w(x,z)\ge\tfrac12\max(x,z)(1+|\log(x/z)|).
$$

Write $r_z(x)=1+|\log(x/z)|$ and $C_z=(A r_z(A))^{1/2}$. For an orthonormal eigenbasis $Ae_j=z_j e_j$,

$$
\sum_j\|C_{z_j}V e_j\|^2\le2P_A(V).
\tag{1}
$$

On any fixed block diagonal $i-j=d$, the nonzero input blocks and the corresponding output blocks are separately orthogonal. The operator norm of that block diagonal is the supremum of its block norms. In particular $\kappa=\|H_0\|\le\sum_d h_d\le m$. With $E=M-A$ the column operator factors as

$$
\ell(A,z)^{1/2}E C_z^{-1}=(A\ell(A,z))^{1/2}H_0r_z(A)^{-1/2}.
$$

For $x$ in bin $i$ and $y$ in bin $j$, the squared product of these diagonal factors is at most

$$
\frac{1+(\log(x/z))_+}{1+|\log(y/z)|}
\le 1+|\log(x/y)|\le 2(1+|i-j|).
$$

Since this holds for every pair in the two bins, one can bound the two diagonal multipliers separately in operator norm on their bins. Summing the diagonal norms gives $\|\ell(A,z)^{1/2}EC_z^{-1}\|\le\sqrt2\,m$, uniformly in $z$. Put $R_B(t)=(B+tI)^{-1}$. The spectral integral for $\ell$, applied column by column, gives

$$
\int_0^\infty\|R_A(t)^{1/2}EVR_A(t)^{1/2}\|_2^2\,dt
=\sum_j\|\ell(A,z_j)^{1/2}EVe_j\|^2\le 4m^2P_A(V).
\tag{2}
$$

Define $Q_B(V)=\int_0^\infty\|R_B(t)^{1/2}BV R_B(t)^{1/2}\|_2^2\,dt$ and $S_B(V)=\int_0^\infty\|f_t(B)^{1/2}V f_t(B)^{1/2}\|_2^2\,dt$ for $f_t(B)=BR_B(t)$. For Hermitian $V$ the two square terms in the spectral formula for $P_B$ agree, so $P_B=2Q_B+S_B$. For $0\le F\le cG$ and $G>0$, factoring $F^{1/2}ZF^{1/2}$ through $G^{1/2}ZG^{1/2}$ bounds its Hilbert–Schmidt norm by $c\|G^{1/2}ZG^{1/2}\|_2$ for any matrix $Z$. Each exterior factor has operator norm at most $\sqrt c$. Apply this first to $R_M(t)\le(1-\kappa)^{-1}R_A(t)$ with $Z=MV=(A+E)V$. The triangle inequality in the integrated norm and (2) give

$$
\sqrt{Q_M(V)}\le(1-\kappa)^{-1}
 \left(\sqrt{Q_A(V)}+2m\sqrt{P_A(V)}\right).
$$

Since $f_t(B)=I-tR_B(t)$ is operator monotone, $f_t(M)\le f_t((1+\kappa)A)\le(1+\kappa)f_t(A)$ by scalar comparison. The factorization then gives $S_M(V)\le(1+\kappa)^2 S_A(V)$. Expanding the square and using $2Q_A\le P_A$ gives

$$
P_M(V)\le\frac{1+4\sqrt2\,m+8m^2}{(1-\kappa)^2}P_A(V).
\tag{3}
$$

The coefficient in (3) is bounded by $1+Cm$ on $0\le\kappa\le m\le1/4$.

For the entropy comparison put $L=\log M-\log A$, $T_t=A^{1/2}R_A(t)^{1/2}$ and $B_t=A^{1/2}R_A(t)$. Expanding $(I+T_tH_0T_t)^{-1}$ in the resolvent integral gives $L=\sum_{k\ge1}(-1)^{k-1}L_k$, where

$$
L_k=\int_0^\infty B_tH_0(T_t^2H_0)^{k-1}B_t\,dt .
$$

For fixed $A$ termwise integration follows by the geometric bound $\|H_0\|<1$ and $\int_0^\infty\|B_t\|^2\,dt<\infty$. For $x=e^i$, $y=e^j$, expand the intermediate bins, on each of which $T_t^2$ is a contraction. The two endpoint factors have norms at most $\sqrt{ex}/(x+t)$ and $\sqrt{ey}/(y+t)$, respectively. Thus with $h^{*k}$ the $k$-fold discrete convolution of $h$,

$$
\|P_iL_kP_j\|\le e\sqrt{xy}\,\ell(x,y)(h^{*k})_{i-j}.
$$

The comparison factor $e$ occurs at the endpoints alone. On one bin the ratio between any two values of $r_z$ is at most $2$. Including the factors of $C_z^{-1}$ and $A C_z^{-1}$ gives

$$
\|P_i C_z^{-1}L_k A C_z^{-1}P_j\|
\le C\,\frac{y\ell(x,y)}{\sqrt{r_z(x)r_z(y)}}(h^{*k})_{i-j}
\le C U_{i-j}(h^{*k})_{i-j}.
$$

Indeed $y\ell(x,y)\le 1+|\log(x/y)|$ and $r_z(x)r_z(y)\ge1+|\log(x/y)|$. The weight satisfies $U_{d+e}\le U_dU_e$, hence $\sum_d U_d(h^{*k})_d\le m^k$. Summing the fixed-diagonal norm bounds and then the series gives $\|C_z^{-1}LAC_z^{-1}\|\le Cm/(1-m)$. Also $C_z A^{-1}EC_z^{-1}=r_z(A)^{1/2}H_0r_z(A)^{-1/2}$ has norm at most $\sqrt2\,m$ by the same pairwise bin estimate. Using $LE=(LA)(A^{-1}E)$ in these weighted norms gives $\|C_z^{-1}LMC_z^{-1}\|\le Cm$. The bound for $ML$ follows by adjunction.

The exact reference change is

$$
\operatorname{Ent}_A(X)-\operatorname{Ent}_M(X)=\operatorname{Tr}X^3K,
\qquad K=3L-(\log s_M)I .
$$

Operator monotonicity of $\log$ applied to $(1-\tau)A\le M\le(1+\tau)A$ gives $\|L\|\le-\log(1-\tau)$. Ordered eigenvalue comparison gives $(1-\tau)^3\le s_M\le(1+\tau)^3$. Thus $\|K\|\le12\tau$. Since $C_z^2\ge A$ and $M\le(1+\tau)A$, the scalar term in $C_z^{-1}KMC_z^{-1}$ is $O(\tau)$. Altogether the norms of $C_z^{-1}KMC_z^{-1}$ and its adjoint are bounded by $C(m+\tau)$, uniformly in $z$.

The polynomial $X\mapsto\operatorname{Tr}X^3K$ contributes exactly

$$
\operatorname{Tr}Y^2(KM+MK)+\operatorname{Tr}YMYK+\operatorname{Tr}Y^3K
\tag{4}
$$

after subtracting its value and derivative at $M$. Writing the first trace as the sum of the forms of $KM+MK$ on $Ye_j$ and applying (1) bounds it by $C(m+\tau)P_A(Y)$ in absolute value. The middle term is bounded by $\|K\|\operatorname{Tr}MY^2$, since $YMY\ge0$. The endpoints give $-\delta M\le Y\le\delta M$ for $\delta=2\tau/(1-\tau)\le2/7$. For an orthonormal eigenbasis $Yv_j=\lambda_jv_j$, this gives $|\lambda_j|\le\delta\langle v_j,Mv_j\rangle$. Multiplying by $\lambda_j^2$ and summing gives $\operatorname{Tr}|Y|^3\le\delta\operatorname{Tr}MY^2$. Therefore the last trace is bounded by $\|K\|\delta\operatorname{Tr}MY^2$. Since $\operatorname{Tr}MY^2\le(1+\tau)\operatorname{Tr}AY^2\le2(1+\tau)P_A(Y)$, (4) in total is bounded by $C(m+\tau)P_A(Y)$ in absolute value.

At $M$, the entropy $\operatorname{Ent}_M$ has zero value and first derivative in every direction. More explicitly,

$$
\operatorname{Ent}_M(N)=D_+(N^3\|M^3)-d_+(s_N\|s_M),
$$

where $D_+(U\|V)=\operatorname{Tr}U(\log U-\log V)-\operatorname{Tr}U+\operatorname{Tr}V$ and $d_+(u\|v)=u\log(u/v)-u+v\ge0$. Both divergences vanish to first order at coincident inputs. The relative radial estimate bounds $D_+(N^3\|M^3)$ by $(1+14\delta)(3/2)P_M(Y)$ under the relative order bounds just proved. Applying (3) and adding (4) proves the asserted entropy inequality. $\square$ [Lemma 29.1 in the Wu companion](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#29-radial-cubic-entropy-and-a-uniform-equal-odds-car-neighborhood)

## 2. Necessity of the exponent at fixed nontracial odds

**Theorem 2.1 (sharp exponent for the weighted band hypothesis).** For each real $a<1/2$ and fixed log odds $\beta>0$, there is a sequence of equal-odds finite CAR systems, normalized Gibbs roots $A_n$ and Hermitian base perturbations $H_{0,n}$ for which

$$
m_a=\sum_d(1+|d|)^a h_d\longrightarrow0,\qquad \|H_{0,n}\|\longrightarrow0.
$$

There are Gibbs-centered diagonal physical directions $Z_n$ of Wick degrees at least two, with $V_n=A_n^{1/2}Z_n A_n^{1/2}$, such that for $M_n=A_n^{1/2}(I+H_{0,n})A_n^{1/2}$ both $P_{M_n}(V_n)/P_{A_n}(V_n)$ and $D^2\operatorname{Ent}_{A_n}(M_n)[V_n,V_n]/(3P_{A_n}(V_n))$ tend to infinity. In particular, replacing $m$ in Theorem 1.2 by $m_a$ fails for both comparisons under the same endpoint smallness hypotheses, including on centered physical directions.

Proof. Fix $p>q>0$ with $p+q=1$ and $p/q=e^\beta$. In the two extreme occupation states the eigenvalues of $A_n$ are $x=p^{n/3}$ and $xt$ for $t=(q/p)^{n/3}$. Put $\Lambda=\log(1/t)=n\beta/3$. Take $H_{0,n}$ to be the Hermitian transition between the extremes with real amplitude $\varepsilon$, and $Z_n=P_{\rm lo}-t^3P_{\rm hi}$ for the corresponding occupation projections. The mean of $Z_n$ in the Gibbs state is zero since the low probability is $x^3t^3$. A diagonal observable expands in products of centered occupations of local Wick degree two, so centering leaves only degrees at least two. On the extreme block,

$$
M_n=x\begin{pmatrix}1&\varepsilon\sqrt t\\ \varepsilon\sqrt t&t\end{pmatrix},
\qquad V_n=x\begin{pmatrix}-t^3&0\\0&t\end{pmatrix}.
$$

The rest of $M_n$ agrees with $A_n$ and the rest of $V_n$ vanishes. Directly $P_{A_n}(V_n)=3x^3t^3(1+t^3)$. With $g_t=\sqrt{(1-t)^2+4\varepsilon^2t}$ the gap of the unscaled block, the magnitude of the rotated off-diagonal entry of $V_n$ is $x(t+t^3)\varepsilon\sqrt t/g_t$. The high eigenvalue of the unscaled block tends uniformly to $1$, and its low eigenvalue is comparable to $t$, for $0\le\varepsilon\le1/8$. The weight bound in §1 now gives $P_{M_n}(V_n)/P_{A_n}(V_n)\ge c\varepsilon^2\Lambda$ for an absolute $c>0$ and sufficiently small $t$.

For the true entropy Hessian, let $X(u)=M_n+uV_n$ and write its unscaled extreme block as $C(u)$ with diagonal $b=1-t^3u$, $tv=t(1+u)$ and the same off-diagonal entry. If $\lambda_\pm(u)$ are its eigenvalues, the trace term of the entropy divided by $3x^3$ is $\sum_\pm\lambda_\pm^3\log\lambda_\pm-(C(u)^3)_{{\rm lo},{\rm lo}}\log t$. The low diagonal of the cube is $\varepsilon^2t(b+2tv)+t^3v^3$, with second derivative $6t^3$ at zero. The separated high root has the uniform expansion

$$
\lambda_+= b+\frac{\varepsilon^2t}{b}
+t^2\left(\frac{\varepsilon^2v}{b^2}-\frac{\varepsilon^4}{b^3}\right)+O(t^3)
$$

in $C^2$ on a fixed small interval of $u$, by Taylor expansion of the quadratic formula. Since $b'= -t^3$ and $v$ is affine, its cubic logarithm contributes $O(t^3)$ to the second derivative. By the determinant, $\lambda_-/t=(bv-\varepsilon^2)/\lambda_+=1+u-\varepsilon^2+O(t)$ in $C^2$ and is uniformly bounded away from zero there. Thus the low root contributes $t^3[6(1-\varepsilon^2)\log t+O(1)]$ to the second derivative. The total mass $s_{X(u)}=1+x^3(\operatorname{Tr}C(u)^3-1-t^3)$ has value $1+O(x^3t)$, derivative $O(x^3t^2)$ and second derivative $O(x^3t^3)$ at zero. The second derivative of $s_{X(u)}\log s_{X(u)}$ is therefore $O(x^3t^3)$. The normalized result is

$$
D^2\operatorname{Ent}_{A_n}(M_n)[V_n,V_n]
=18x^3\varepsilon^2t^3\Lambda+O(x^3t^3),
$$

with a uniform error for $0\le\varepsilon\le1/8$. This is the extreme-occupation Hessian calculation from the earlier companion, with both divergent ratios now measured against the weaker band budget. [Proposition 28.4 in the Wu companion](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#28-conjugate-exponent-gibbs-neighborhoods-and-cubic-high-charge-obstructions)

The base occupies exactly two block diagonals for large $n$, at indices $\pm d_n$ where $d_n=\lfloor\log x\rfloor-\lfloor\log(xt)\rfloor=\Lambda+O(1)$. Thus $m_a=2(1+d_n)^a\varepsilon$. Choose $\max(0,a)<b_0<1/2$ and $\varepsilon_n=c_0n^{-b_0}$ with $0<c_0\le1/8$. Then $m_a$ and $\|H_{0,n}\|=\varepsilon_n$ tend to zero, and $\varepsilon_n^2\Lambda$ diverges. The entropy Hessian ratio is $2\varepsilon_n^2\Lambda+O(1)$ by the formula for $P_{A_n}(V_n)$. A uniform finite remainder bound with $m_a$ would give a uniform Hessian bound by taking $u\to0$ at each fixed $n$. In that limit the endpoints $M_n$ and $M_n+uV_n$ stay in the chart since the norm of the physical endpoint perturbation is at most $\varepsilon_n+|u|$. This proves sharpness for the two uniform comparisons. $\square$

## 3. The signed-spin transverse Bregman inequality

Use Wu’s finite physical signed-spin system with arbitrary exchange signs and log odds $\beta_j=\log\mu_j^4$ in $[0,\beta]$ for a finite cap $\beta$. Let $D$ be the trace-one product Gibbs density, $A=D^{1/3}$, $G=D^{1/6}$ and $\mathcal L$ the positive Wick degree generator. The actual cubic energy and deficit on positive observables are

$$
\begin{aligned}
E_3(X)&=\frac98\operatorname{Tr}\bigl((GXG)^2G\mathcal L(X)G\bigr),\\
\Delta_3(X)&=E_3(X)-\alpha_3(\beta)\operatorname{Ent}_A(GXG),\\
\alpha_3(\beta)&=\frac{9\sinh(\beta/6)\sinh(\beta/3)}
 {2\beta\sinh(\beta/2)},\qquad \alpha_3(0)=\tfrac12 .
\end{aligned}
$$

The factor $9/8$ comes from $ss'/4$ at $s=3$. The cubic sandwich is linear in the observable, so its derivative transmits Bregman remainders exactly. The corrected unit-norm lowering jump $J_j$ multiplies the normalized Wick lowering letter at site $j$ by the occupation parities of all sites with negative exchange sign with $j$. These are the jumps in the paired physical generator of the earlier volume. [Wu v1, (2.1), (2.4), (2.7), (3.20)–(3.27) and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54) · [Signed realization and paired generator](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#242-relative-comparison-of-the-physical-energy-and-entropy-curvature)

**Corollary 3.1 (physical cubic transverse remainder).** Let $X_0=I+H_0$ and $X=I+H$ be the two physical endpoints, and suppose $\tau=\max(\|H_0\|,\|H\|)\le1/8$ and $m\le1/4$ for the logarithmic bands of $A$ and base $H_0$ in §1. Suppose $Z=X-X_0$ is Hermitian with Wick degrees at least two. Set $\Gamma=\sum_j\|[J_j,H_0]\|^2$, $\eta=2/(1+e^{\beta/2})$, and let $E_3^{(2)}(Z)$ be the coefficient of $u^2$ in $E_3(I+uZ)$. Then for an absolute $C$,

$$
R_{\Delta_3}(X,X_0)\ge
\left[\frac{\eta}{2}-\tau-\sqrt{2\Gamma}-C(m+\tau)\right] E_3^{(2)}(Z).
\tag{5}
$$

In particular the remainder is strictly positive for $Z\ne0$ whenever the bracket is positive.

Proof. With $Y=GZG$, Wick centering gives $\operatorname{Tr}A^2Y=\operatorname{Tr}DZ=0$. The weighted Bohr gap bounds the quadratic deficit below by $\eta(\ell-1)/\ell$ times the Gibbs quadratic energy on degree $\ell$ and absolute charge $v\le\ell\beta$. Summing the orthogonal degree and charge components for $\ell\ge2$ yields $\alpha_3(\beta)(3/2)P_A(Y)\le (1-\eta/2)E_3^{(2)}(Z)$. This energy form is positive for a nonzero transverse $Z$. For these endpoints the physical cubic energy bound gives $R_{E_3}(X,X_0)\ge(1-\tau-\sqrt{2\Gamma})E_3^{(2)}(Z)$. Applying Theorem 1.2 in the cubic sandwich and subtracting yields (5). $\square$ [Theorem 24.1 in the Wu companion](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#241-occupation-convention-and-the-weighted-bohr-gap) · [Proposition 28.5 in the Wu companion](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#28-conjugate-exponent-gibbs-neighborhoods-and-cubic-high-charge-obstructions)

The example of §2 at $\varepsilon_n=c_0/\sqrt n$ has $m=O_\beta(c_0)$ and $\Gamma\le 4n\varepsilon_n^2=4c_0^2$ by $\|J_j\|=1$. On the extreme block every fixed real $r\ne0$ gives $\|A_n^r H_{0,n}A_n^{-r}\|=\varepsilon_n e^{|r|\Lambda}\to\infty$. For $|u|\le c_0$ along $X=X_0+uZ_n$ we have $\tau\le2c_0$. Choosing $c_0$ small at fixed $\beta$ makes (5) strict whenever $u\ne0$, even with divergent real modular similarity norms.

## 4. Proof provenance and remaining scope

The band proof is derived from `wu-cubic-logarithmic-band-remainder.txt` at SHA-256 `581c6933ecc758efa24ccaa119204f902ae304fa1cdf6aabb9f188cef0a06106`. The independent Codex derivation is recorded in `wu-logarithmic-band-audit-20261201/audit.txt`, and the independent GPT-6 Pro derivation in `wu-cubic-log-band-oracle-review.txt`. Both verified the band and reference-change estimates and the true entropy obstruction. The Codex audit also rederived the signed-spin energy and gap inputs, while the Pro audit gave the physical implication conditional on those inputs. Here the published energy and gap theorems supply them. Wu v1 is the source for the entropy, physical generator, sharp coefficient and original open statements. The square-root estimates and threshold are ordinary mathematical results of this companion. [Wu v1](https://arxiv.org/abs/2610.33686v1)

**Open problem 4.1 (unrestricted cubic neighborhood and Wu’s full conjecture).** The transverse estimate controls $\Delta_3(X)-\Delta_3(X_0)-D\Delta_3(X_0)[Z]$. The unrestricted local cubic argument for general multimode first chaos still needs a base with controlled $\Delta_3(X_0)+D\Delta_3(X_0)[Z]$ and uniform bounds on the band and commutator budgets. The unrestricted faithful cubic inequality, the conclusion of (3.54) with (3.55) for every finite signed-spin system and exchange-sign pattern, every finite common log-odds cap and admissible odds, every positive invertible input and every real $1<s<\infty$, and the exact-time conjecture remain open in their full scope.

Conjecture 3.14 asks, for the $q$-Araki–Woods Ornstein–Uhlenbeck semigroup with bounded generator parameter $A_{\rm AW}$ and $\beta=\log\|A_{\rm AW}\|$, for the exact symmetric $L_p\to L_r$ contraction time for $1<p\le r<\infty$. In terms of $B_s(\beta)=\sinh(\beta/(2s'))/\sinh(\beta/(2s))$ with $s'=s/(s-1)$ and $B_s(0)=s-1$, it is the equivalence $\|\Phi_t\|_{p\to r}\le1$ if and only if $e^{-2t}\le B_p(\beta)/B_r(\beta)$. The outstanding nontracial ranges in v1 are $1<p<r<2$ and $2<p<r<\infty$. [Wu v1, Conjecture 3.14 and Remark 3.15](https://arxiv.org/html/2610.33686v1#S3.E53)

## 追加锚（本行以下为增补区）
