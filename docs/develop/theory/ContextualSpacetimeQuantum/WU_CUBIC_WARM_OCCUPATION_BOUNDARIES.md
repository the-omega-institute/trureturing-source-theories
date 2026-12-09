# Warm-occupation boundaries for Wu's physical cubic CAR inequality

Theory · 9 December 2026

This volume continues the cold and warm occupation estimates in §§44 and 64. It uses the physical normalization in Wu's Conjecture 3.14 and Remark 3.15, especially (3.54)–(3.55). [Previous volume](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md) · [Wu, arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1)

## 65. Exact entropy curvature and stronger warm-occupation boundaries

The new ingredient is a uniform cold-remainder bound greater than $-29/10000$, obtained by retaining the elementary logarithmic integrals of the measured-entropy curvature. It enlarges the uniform warm-occupation sectors while retaining the actual signed warm gain. The proof consists of analytic reductions and an exact rational certificate for whole closed parameter rectangles.

### 65.1. Physical normalization, hypotheses, and statement

Use the cold-first occupation basis $00,01,10,11$, ordinary matrix trace, and natural logarithms. Let
$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},
$$
$$
D=d_R\otimes d_r,\qquad G=D^{1/6},\qquad
J_R=e\otimes I,\qquad J_r=Z\otimes e,
$$
$$
\gamma_t=\frac9{4(1+t^3)},\qquad
\alpha(t)=\frac{3(t^2-1)}{4(t^2+t+1)\log t},\qquad
\alpha(1)=\frac12.
\tag{65.1}
$$
Here $r$ and $R$ are the warm and cold **cube-root Gibbs odds**. Throughout the new sector theorem,
$$
2\le r\le4,\qquad 16\le R<\infty.
\tag{65.2}
$$
The physical inverse-temperature parameters are $3\log r$ and $3\log R$, and the cubic coefficient is exactly $\alpha(R)=\alpha_3^\ast(3\log R)$.

The jumps satisfy $\{J_i,J_j\}=0$ and $\{J_i,J_j^\ast\}=\delta_{ij}I$. In particular the relative minus sign in $J_r$ is part of the problem. For
$$
K_J(X)=\frac12\{J^\ast J,X\}-J^\ast XJ,
$$
the positive mode generator, using its own physical jump $J_t$, is
$$
L_t(X)=\frac2{1+t^3}K_{J_t}(X)
       +\frac{2t^3}{1+t^3}K_{J_t^\ast}(X),\qquad L=L_R+L_r.
\tag{65.3}
$$

For any complex Hermitian positive semidefinite matrix $S$, define
$$
\begin{aligned}
E_t(S;J)=\gamma_t\bigl\{&\operatorname{Tr}S(t^3JJ^\ast+J^\ast J)\\
&-t^2\operatorname{Tr}(S^{2/3}JS^{1/3}J^\ast)
-t\operatorname{Tr}(S^{1/3}JS^{2/3}J^\ast)\bigr\}.
\end{aligned}
\tag{65.4}
$$
Write $E_R(S)=E_R(S;J_R)$ and $E_r(S)=E_r(S;J_r)$. In an eigenbasis of $S^{1/3}$ with eigenvalues $x_i\ge0$,
$$
E_t(S;J)=\gamma_t\sum_{i,k}(t x_i-x_k)^2(t x_i+x_k)|J_{ik}|^2,
\tag{65.5}
$$
where the first index is the target and the second the source. This identity also shows nonnegativity. The trace expression (65.4) is convex in $S$ by joint trace concavity of the two mixed powers and is homogeneous of degree one.

For a trace-one PSD density $\rho$ let
$$
D_{\rm rel}(\rho\Vert D)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log D,
\qquad
\Delta(\rho)=E_R(\rho)+E_r(\rho)-\alpha(R)D_{\rm rel}(\rho\Vert D),
\tag{65.6}
$$
with $0\log0=0$. Define the actual empty occupations
$$
q=\rho_{00,00}+\rho_{01,01},\qquad
w=\rho_{00,00}+\rho_{10,10}.
\tag{65.7}
$$
Let $P$ denote the cold occupation pinch of $\rho$ and define its signed warm energy gain by
$$
J_r^{\rm gain}(\rho)=E_r(\rho;Z\otimes e)-E_r(P;Z\otimes e).
\tag{65.8}
$$
The superscript distinguishes this scalar gain from the jump $J_r$. Both energies in (65.8) use the physical signed jump.

**Theorem 65.1 (Stronger uniform warm boundaries).** For every finite pair (65.2) and every complex trace-one PSD two-mode CAR density $\rho$, of any rank, if
$$
0\le w\le\frac1{300}\qquad\text{or}\qquad\frac3{20}\le w\le1,
\tag{65.9}
$$
then
$$
\boxed{\displaystyle
\Delta(\rho)>\frac{\alpha(R)}{\alpha(r)}J_r^{\rm gain}(\rho)+\frac1{10000}.}
\tag{65.10}
$$
At $r=2$ the lower sector extends to $0\le w\le1/13$ for every finite $R\ge16$, with the same conclusion. There is no additional hypothesis on $q$, either marginal spectrum, the joint spectrum, coherence amplitude, the complex eigenframe, or rank. Thus ranks one through four, including four distinct positive weighted roots, are included. The gain is nonnegative as proved below.

For clarity about the connection to Wu's observable, take any nonzero complex Hermitian PSD $X$ and put
$$
Y=GXG,\qquad T=\operatorname{Tr}Y^3>0,\qquad\rho=Y^3/T.
\tag{65.11}
$$
Since $GJ_tG^{-1}=t^{-1/2}J_t$, contraction of the transported generator with $(9/8)Y^2$ gives precisely the two coefficients $t^2,t$ in (65.4). Wu's original homogeneous cubic deficit is
$$
\begin{aligned}
\mathcal D(X)={}&\frac98\operatorname{Tr}\bigl[Y^2GL(X)G\bigr]\\
&-\alpha(R)\bigl\{\operatorname{Tr}(Y^3\log Y^3)-T\log T
-\operatorname{Tr}(Y^3\log D)\bigr\}
=T\Delta(\rho).
\end{aligned}
\tag{65.12}
$$
Every density in Theorem 65.1 is realized by $X=G^{-1}\rho^{1/3}G^{-1}$, with $T=1$ and the same rank. No restriction to real matrices is involved.

### 65.2. Inherited lemmas and the exact signed conditional split

We reuse the following established statements of the previous volume, in their stated physical normalization. They are the inherited mathematical inputs to the proof.

1. Wu's one-qubit cubic inequality is $E_t(\sigma;e)\ge\alpha(t)D_{\rm rel}(\sigma\Vert d_t)$ for every qubit density and $t\ge1$; $\alpha$ is nonincreasing. The conditional use is recorded in the previous volume's §41.
2. [Theorem 44.1](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#441-cold-bounds) gives
   $$F_R>-(27/1000)\gamma_RR^2\qquad(0\le q\le1/5,\ R\ge16).$$
   We use this bulk floor for $R\ge21$ only. Its cold cuts, used later to state the remaining scope, give $F_R>0$ on $q\le2/(5R^3)$ and $91/500\le q\le1/5$.
3. Theorems 42.2 and 40.1 of the previous volume give $F_R>0$ for $q\ge1/5$, $R\ge16$, at every warm occupation and rank.

Here $F_R$ is defined next, so these inherited premises have unambiguous content. The measured estimate of Theorem 42.1 is rederived in §65.3. The later complete-fiber results, especially §64, enter the comparison and exclusion windows only; they are not inputs to the finite-rectangle certificate.

Write the cold pinch as $P=\operatorname{diag}(A,B)$, put $b=1-q$, and let $m_0=q$, $m_1=b$. For $m_i>0$ set $\sigma_i=P_{ii}/m_i$. Define
$$
\begin{aligned}
H&=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P\log P
  =D_{\rm rel}(\rho\Vert P),\\
k_R(q)&=D_{\rm KL}((q,b)\Vert\operatorname{diag}d_R),\\
C_r(P)&=\sum_{m_i>0}m_i\bigl[E_r(\sigma_i;e)
                  -\alpha(R)D_{\rm rel}(\sigma_i\Vert d_r)\bigr],\\
F_R(\rho)&=E_R(\rho)-\alpha(R)[k_R(q)+H].
\end{aligned}
\tag{65.13}
$$
A block of mass zero contributes zero. The pinching inequality $\rho\preceq2P$ ensures the required support inclusion even for singular $\rho$.

The product/block entropy identity reads
$$
D_{\rm rel}(\rho\Vert D)=H+k_R(q)
   +\sum_{m_i>0}m_iD_{\rm rel}(\sigma_i\Vert d_r).
$$
At $P$, the sign of the warm jump cancels within each diagonal cold block, so $E_r(P)=\sum m_iE_r(\sigma_i;e)$. Consequently
$$
\boxed{\Delta=F_R+C_r(P)+J_r^{\rm gain}.}
\tag{65.14}
$$
Cold parity $Z\otimes I$ changes the cold jump by a sign and preserves the warm jump. Convexity of $E_r$ therefore gives $E_r(P)\le E_r(\rho)$, proving $J_r^{\rm gain}\ge0$.

Set
$$
\theta=1-\frac{\alpha(R)}{\alpha(r)}\in[0,1).
$$
The inherited one-qubit inequality yields
$$
\alpha(r)\sum m_iD_{\rm rel}(\sigma_i\Vert d_r)\le E_r(P),
\qquad C_r(P)\ge\theta E_r(P)\ge0.
$$
Using $E_r(P)=E_r(\rho)-J_r^{\rm gain}$ gives the sharper conditional bound
$$
C_r(P)+J_r^{\rm gain}
\ge\theta E_r(\rho)+(1-\theta)J_r^{\rm gain}.
\tag{65.15}
$$
Only the block-diagonal calculation cancels the sign; the full-state energy and gain retain $Z\otimes e$.

### 65.3. The cold measured-entropy estimate

Let $V=\sqrt\rho$ and $v=\|V_{01}\|_{\rm HS}^2$ in cold blocks. For $0<q<1$, vectorization of $V$ purifies $\rho$. Measuring the cold occupation on the system and the conjugate cold occupation on the purifying copy gives the joint probability table
$$
\begin{pmatrix}q-v&v\\v&b-v\end{pmatrix}.
\tag{65.16}
$$
Both margins are $(q,b)$. Write $I_q(v)$ for this table's classical mutual information and $h(q)=-q\log q-b\log b$. Before measuring the purifying system, the conditional entropy of the measured system occupation given that purifying system is $H$. Data processing then gives
$$
H\le h(q)-I_q(v).
\tag{65.17}
$$

The same actual $v$ controls the compressed powers:
$$
\operatorname{Tr}\bigl[((\rho^{2/3})_{ii})^{3/2}\bigr]
 \le\sqrt{m_i(m_i-v)},\qquad
\operatorname{Tr}\bigl[((\rho^{1/3})_{ii})^3\bigr]\le m_i-v.
\tag{65.18}
$$
To prove these estimates, in a block basis put $x_j=\langle u_j,\rho u_j\rangle$ and $y_j=\langle u_j,V u_j\rangle$. The variance $x_j-y_j^2$ dominates the squared norm of the component of $Vu_j$ outside that block, hence $\sum_j y_j^2\le m_i-v$. In a compression eigenbasis of $\rho^{2/3}$, scalar Hölder on its spectral measure gives
$$
\langle u_j,\rho^{2/3}u_j\rangle^{3/2}\le\sqrt{x_j}\,y_j.
$$
Summation and Cauchy–Schwarz prove the first estimate. In a compression eigenbasis of $\rho^{1/3}$, apply concavity of $x^{2/3}$ to the spectral measure of $V$ to obtain $\langle u_j,\rho^{1/3}u_j\rangle^3\le y_j^2$, proving the second.

Schatten Hölder applied to the two cold mixed traces in (65.4) now bounds them above by
$$
M_1=[q(q-v)(b-v)]^{1/3},\qquad
M_2=[b(q-v)(b-v)]^{1/3},
$$
respectively. Combining (65.17) with
$$
k_R(q)+h(q)=\log(1+R^{-3})+3q\log R
$$
therefore gives
$$
\begin{aligned}
F_R/\gamma_R\ge{}&c_R-\lambda_Rq+R^2(q-M_1)+R(q-M_2)
                +(\alpha(R)/\gamma_R)I_q(v),\\
c_R={}&1-(\alpha(R)/\gamma_R)\log(1+R^{-3}),\qquad
\lambda_R=\frac{R(4R+2)}{R^2+R+1}.
\end{aligned}
\tag{65.19}
$$
This is the preceding Theorem 42.1 in the cold-remainder notation. Expanding (65.5) gives the stated field, including the actual Gibbs logarithm.

For every finite $R\ge16$,
$$
c_R>\frac{887}{1000},\qquad\lambda_R<4,\qquad
\frac{\alpha(R)}{\gamma_RR^2}>\frac{179}{100}.
\tag{65.20}
$$
Indeed $\alpha(R)\le\alpha(16)<253/1000$ and $\log(1+x)<x$ imply
$$
1-c_R<\frac49\frac{253}{1000}\left(1+\frac1{4096}\right)<\frac{113}{1000}.
$$
The rational expression for $\lambda_R$ gives its bound directly. Finally,
$$
\frac{\alpha(R)}{\gamma_RR^2}
=(1+R^{-3})\frac{R^2-1}{R^2+R+1}\frac{R}{3\log R}
\ge\frac{85}{91}\frac{16}{12\log2}>\frac{179}{100}.
$$
The last two variable factors increase on $[16,\infty)$. The replay below supplies exact logarithm enclosures for all strict numerical comparisons.

### 65.4. Retaining the curvature integral

For $0<q\le1/5$, a value $v>qb$ in the right side of (65.19) may be replaced by $qb$: the $M_i$ decrease with $v$, while $I_q(v)\ge0=I_q(qb)$. For the resulting $v\le qb$, put
$$
v=q(b-d),\quad0\le d\le b,\qquad
A_q(d)=[(1+d/q)(b^2+qd)]^{1/3},\qquad U_q(d)=I_q(q(b-d))/q.
$$
Then $M_1=qA_q(d)$ and $M_2=q(b/q)^{1/3}A_q(d)$. Direct differentiation of (65.16) gives
$$
U_q(0)=U_q'(0)=0,\qquad
U_q''(d)=\frac1{q+d}+\frac2{b-d}+\frac{q}{b^2+qd}.
\tag{65.21}
$$

Fix a closed cell $[l,u]\subset[1/1000,1/5]$ and put $B=1-l$. On the actual range $0\le d\le1-q$, each summand in (65.21) has the corresponding lower bound
$$
U_q''(d)\ge\frac1{u+d}+\frac2{B-d}+\frac{l}{B^2+ud}.
$$
Define
$$
\begin{aligned}
\mathcal J_+(c,d)&=(c+d)\log(1+d/c)-d,\\
\mathcal J_-(c,d)&=(c-d)\log(1-d/c)+d,\\
\mathcal U_{l,u}(d)&=\mathcal J_+(u,d)+2\mathcal J_-(B,d)
                       +(l/u)\mathcal J_+(B^2/u,d).
\end{aligned}
\tag{65.22}
$$
Twice integrating from zero proves $U_q(d)\ge\mathcal U_{l,u}(d)\ge0$. The lower function is convex on $[0,B]$, with its continuous value at $B$ defined by $0\log0=0$, and
$$
\mathcal U_{l,u}'(d)=\log(1+d/u)-2\log(1-d/B)
                         +(l/u)\log(1+ud/B^2)
\tag{65.23}
$$
in the interior.

For fixed $d\le B$, both factors in $A_q(d)$ decrease with $q$ on the cell: the derivative of $(1-q)^2+qd$ is $d-2(1-q)<0$. Hence
$$
A_q(d)\le A_l(d),\qquad (b/q)^{1/3}\le(B/l)^{1/3}=\omega_l.
$$
The function
$$
A_l(d)=[(1+d/l)(B^2+ld)]^{1/3}
$$
is concave, as the three-factor geometric mean of two positive affine functions and the constant one. Its derivative is
$$
A_l'(d)=\frac{B^2/l+l+2d}{3A_l(d)^2}.
\tag{65.24}
$$
With $z=1/R$, (65.19)–(65.24) imply
$$
\begin{aligned}
F_R&\ge\frac94\frac{z}{1+z^3}\,\mathcal G(q,d,z),\\
\mathcal G(q,d,z)&=\left(\frac{887}{1000}-4q\right)z^2
+q\left[1+z-(1+\omega_lz)A_l(d)+\frac{179}{100}\mathcal U_{l,u}(d)\right].
\end{aligned}
\tag{65.25}
$$
Reducing the entropy coefficient is legitimate because $I_q\ge0$. Certification below uses the enlarged depth interval $[0,B]$; the physical depth belongs to its subset $[0,1-q]$. The improvement over §44.1 is (65.22): that section used a Jensen bound with $d/3$ after integrating the reciprocal curvature terms. Here their logarithmic integrals, the positive field in $z^2$, and the inverse cold odds are retained.

### 65.5. Uniform cold floor and its finite certificate

**Lemma 65.2 (Uniform cold remainder).** Under (65.2), every complex trace-one PSD density, at every cold occupation and rank, satisfies
$$
\boxed{F_R(\rho)>-\frac{29}{10000}.}
\tag{65.26}
$$

**Proof.** Three regions are covered analytically. First, for $q\ge1/5$ the inherited positive cold bounds of Theorems 42.2 and 40.1 give $F_R>0$. Second, for $0\le q\le1/1000$, (65.19) has $c_R-4q>0$, $M_1\le q^{2/3}$, $M_2\le q^{1/3}$, and $I_q\ge0$, so
$$
F_R\ge-\gamma_RR^2(q^{2/3}+q^{1/3}/R)
\ge-\frac9{64}\left(\frac1{100}+\frac1{160}\right)
=-\frac{117}{51200}>-\frac{29}{10000}.
\tag{65.27}
$$
The zero endpoint follows directly or by continuity. Third, for $R\ge21$ and $q\le1/5$, the inherited Theorem 44.1 gives
$$
F_R>-\frac{27}{1000}\gamma_RR^2
>-\frac{243}{4000R}\ge-\frac{81}{28000}>-\frac{29}{10000}.
\tag{65.28}
$$
Thus only the single closed rectangle
$$
\frac1{1000}\le q\le\frac15,\qquad
\frac1{21}\le z\le\frac1{16}
\tag{65.29}
$$
remains.

Put $K=29/10000$. For a subrectangle $[l,u]\times[z_-,z_+]$, choose any rational $d_0\in(0,B)$ and form the tangents
$$
a(d)=A_l(d_0)+A_l'(d_0)(d-d_0),\qquad
\tau(d)=\mathcal U_{l,u}(d_0)+\mathcal U_{l,u}'(d_0)(d-d_0).
$$
Concavity gives $A_l(d)\le a(d)$, and convexity gives $\mathcal U_{l,u}(d)\ge\tau(d)$. Moreover $a(d)\ge A_l(d)>0$, so enlarging $\omega_l$ to a rational upper enclosure is safe. Substitution in (65.25) gives a lower bound affine separately in $q$ and in $d$. For each fixed $z$, it suffices to check the four corners $q_e\in\{l,u\}$, $d_e\in\{0,B\}$.

The code obtains rational upper bounds $a_e\ge a(d_e)$, lower bounds $\tau_e\le\tau(d_e)$, and $\omega^+\ge\omega_l$. The signs of $d_e-d_0$ determine which derivative enclosure is used. At each corner put
$$
a_0=q_e[1-a_e+(179/100)\tau_e],\qquad
a_1=q_e[1-\omega^+a_e],\qquad
a_2=887/1000-4q_e>0.
$$
It suffices to prove strict positivity of the cubic
$$
p(z)=K+\frac94a_0z+\frac94a_1z^2+\left(K+\frac94a_2\right)z^3
\tag{65.30}
$$
on the entire closed $z$ interval. This polynomial is the lower numerator of $F_R+K$ after multiplication by $1+z^3>0$.

For $p(z)=\sum_{i=0}^3p_i z^i$ and $z=z_-+(z_+-z_-)t$, define
$$
c_j=\sum_{i=j}^3p_i\binom ijz_-^{i-j}(z_+-z_-)^j,\qquad
\beta_i=\sum_{j=0}^ic_j\frac{\binom ij}{\binom3j}.
$$
Then
$$
p(z)=\sum_{i=0}^3\beta_i\binom3i t^i(1-t)^{3-i}.
\tag{65.31}
$$
The basis functions are nonnegative and sum to one for $0\le t\le1$. Positivity of all four rational Bernstein coefficients therefore proves positivity on the whole closed interval.

The exact replay in §65.10 starts with (65.29). If a node is not admitted, it bisects one interval at its exact rational midpoint and retains both children. An accepted node certifies the full closed rectangle, including every physical depth. No branch is discarded. The replay terminates with an empty stack, proving coverage; it also checks
$$
\sum\text{accepted rectangle areas}
=\left(\frac15-\frac1{1000}\right)\left(\frac1{16}-\frac1{21}\right)
=\frac{199}{67200}.
\tag{65.32}
$$
Its confirmed result is 798 accepted closed rectangles, 1595 tested nodes, maximum depth 16, and every admitted coefficient strictly positive. The accepted rectangle stream has SHA-256
`4027512ede199b20997519abd5ff4dc3b1b2600c602d781e85b38495164c5daa`.

The least admitted coefficient is exactly
$$
\frac{113337562422265230770847728089422867744497209559632761924721352105697233}
{2613918212023898894825530099341265022046699520000000000000000000000000000000000}>0.
\tag{65.33}
$$
It occurs at the recorded cell and tangent
$$
(l,u,z_-,z_+,d_0)=
\left(\frac{1011}{16000},\frac{4243}{64000},\frac{79}{1344},
\frac{107}{1792},\frac{143396889}{10^9}\right).
$$

All root enclosures are checked by exact integer cubing on a $10^{15}$ grid. Each logarithm is reduced by powers of two to $x\in[1,2]$ and bounded using 24 terms of
$$
\log x=2\sum_{j\ge0}\frac{\zeta^{2j+1}}{2j+1},\qquad
\zeta=\frac{x-1}{x+1},
$$
whose remaining positive tail is at most $2\zeta^{49}/[49(1-\zeta^2)]$. Outward rational rounding on a $10^{20}$ grid bounds denominator growth. Floating point proposes only $d_0$; roots, logarithm enclosures, slopes, polynomial coefficients, signs, and admissions are rational. A poor proposal can cause further splitting or an assertion failure, not a false positive admission.

Equations (65.27)–(65.33), together with the inherited positive high-$q$ cuts, prove (65.26). The strict margins include all cell boundaries. The compression and entropy estimates apply to singular PSD densities directly; no positive spectral floor is assumed. $\square$

### 65.6. Warm energy on the new sectors and proof of Theorem 65.1

The fermionic swap $|ij\rangle\mapsto(-1)^{ij}|ji\rangle$ puts the warm mode first, transporting the jumps to $J_r=e\otimes I$, $J_R=Z\otimes e$, and transporting $D$ and the occupations by the same unitary. This is a change of CAR coordinates. Pinching warm occupation in that convention, convexity and Schatten Hölder give
$$
E_r(\rho)\ge e_r(w),\qquad
e_t(w)=\gamma_t\bigl[t w^{1/3}-(1-w)^{1/3}\bigr]^2
                      \bigl[t w^{1/3}+(1-w)^{1/3}\bigr].
\tag{65.34}
$$
Indeed the pinched diagonal blocks have masses $w$ and $1-w$. The mixed traces are bounded above by $w^{2/3}(1-w)^{1/3}$ and $w^{1/3}(1-w)^{2/3}$, respectively, and substituting these in (65.4) gives (65.34). Continuity includes $w=0,1$.

For fixed $t$, $e_t$ is convex in $w$, being affine minus positive weighted geometric means. Its zero minimum is at $w=(1+t^3)^{-1}$; it decreases below that occupation and increases above. For fixed interior $w$, put $\omega=((1-w)/w)^{1/3}$. Then
$$
e_t(w)=\frac94w\frac{(t-\omega)^2(t+\omega)}{1+t^3}.
$$
The numerator of the $t$ derivative, after removing positive factors, is
$$
(t-\omega)[\omega t^3+3\omega^2t^2+3t+\omega].
\tag{65.35}
$$
Thus $e_t(w)$ decreases for $t<\omega$ and increases for $t>\omega$.

For $w\ge3/20$ and $r\ge2$, we are above the Gibbs occupation. Partition $[2,4]$ into the 256 closed cells
$$
l_i=2+i/128\le r\le u_i=2+(i+1)/128,\qquad 0\le i\le255.
$$
Monotonicity of $\alpha$, (65.34), and (65.35) imply
$$
\theta e_r(w)\ge
\left[1-\frac{\alpha(16)}{\alpha(u_i)}\right]e_{l_i}(3/20).
\tag{65.36}
$$
The replay bounds $\alpha(16)$ above, $\alpha(u_i)$ below, and the roots in the positive energy factors in the correct directions. All 256 bounds are strictly greater than $3/1000$. The least, on $[2,257/128]$, is exactly
$$
\frac{50826813048334179458463636761208715743068248180047664929146864691}
{16707675091991366533763913200000000000000000000000000000000000000000}
>\frac3{1000}.
\tag{65.37}
$$
Its display decimal is $0.003042123620939782$; the comparison is rational.

For $w\le1/300$, we are below even the $r=4$ Gibbs occupation $1/65$. The lower-side monotonicities give
$$
\theta e_r(w)\ge\frac9{26}e_4(1/300)>\frac3{1000},
\qquad 1-\frac{\alpha(16)}{\alpha(4)}=\frac9{26}.
\tag{65.38}
$$
The certified lower bound for its right-hand energy expression is
$$
\frac{166648859194127383567646751916754258494925061}
{54080000000000000000000000000000000000000000000}>\frac3{1000}.
$$
At $r=2$, $1/13<1/9$ and
$$
\theta e_2(w)\ge\frac{71}{156}e_2(1/13)>\frac3{1000}
\quad(w\le1/13),\qquad
1-\frac{\alpha(16)}{\alpha(2)}=\frac{71}{156}.
\tag{65.39}
$$
The corresponding certified lower bound is
$$
\frac{98279378830667748625687210018998431665981}
{31250000000000000000000000000000000000000000}>\frac3{1000}.
$$
The replay verifies these endpoint bounds by rational root enclosures. They certify continuous sectors, not sampled parameter values.

Combining the signed split (65.14), conditional bound (65.15), Lemma 65.2, and (65.34) gives, for every $q$,
$$
\Delta(\rho)>\frac{\alpha(R)}{\alpha(r)}J_r^{\rm gain}
                   +\theta e_r(w)-\frac{29}{10000}.
\tag{65.40}
$$
Each of (65.36)–(65.39) makes the last two terms strictly greater than
$3/1000-29/10000=1/10000$. This proves Theorem 65.1, including its closed endpoints and singular states. $\square$

### 65.7. Homogeneous observables and allowed finite caps

For every nonzero PSD $X$ whose powered density (65.11) satisfies a sector of Theorem 65.1, the physical conclusion is
$$
\mathcal D(X)>T\frac{\alpha(R)}{\alpha(r)}J_r^{\rm gain}(\rho)
                       +\frac{T}{10000}.
\tag{65.41}
$$
Thus the normalization retains the mass $T$, the $9/8$ prefactor, the cubic embedding, the actual rates, and both physical CAR jumps. At $X=0$ the homogeneous deficit is zero; a strict positive margin is asserted only for nonzero $X$.

If a larger allowed finite cap $\beta\ge3\log R$ is prescribed, then $\alpha_3^\ast(\beta)\le\alpha(R)$ and $D_{\rm rel}(\rho\Vert D)\ge0$. Replacing the entropy coefficient in (65.12) by that prescribed coefficient therefore preserves (65.41), with its displayed gain coefficient still $\alpha(R)/\alpha(r)$. The theorem already holds at the original sharp candidate coefficient. No infinite-cap statement is inferred.

### 65.8. Comparison with §§44 and 64

[Theorem 44.2](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#442-warm-bounds-and-the-remaining-window), on $q\le1/5$, proved
$$
w\le1/500\ \text{or}\ w\ge4/25
\quad\Longrightarrow\quad
\Delta>\frac{\alpha(R)}{\alpha(r)}J_r^{\rm gain}+\frac1{2000},
$$
with the lower threshold $1/14$ at $r=2$. It had already superseded §41's upper threshold $1/5$. The present comparison is

| Uniform occupation boundary | Previous §44.2 | Theorem 65.1 |
| --- | --- | --- |
| Upper warm sector | $w\ge4/25$ | $w\ge3/20$ |
| Lower warm sector, $2\le r\le4$ | $w\le1/500$ | $w\le1/300$ |
| Lower warm sector, $r=2$ | $w\le1/14$ | $w\le1/13$ |
| Common certified normalized margin | $1/2000$ on its domain | $1/10000$ on the enlarged domain |

The newly included sectors relative to those explicit cuts are $[3/20,4/25)$, $(1/500,1/300]$, and, at $r=2$, $(1/14,1/13]$. The new theorem has no cold-occupation restriction. The larger old margin remains available on its own domain. Some individual states in the added sectors can also satisfy older state-dependent certificates; no claim that each such state was previously unproved is needed.

At exactly $(r,R)=(2,16)$, [Theorem 64.2 and its combined coverage](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#642-combined-coverage) already leave the complete cold-fiber window
$$
\frac1{10240}<q<\frac{271}{4000}.
\tag{65.42}
$$
The upper endpoint is $271/4000$, rather than the historical $1/5$ or $683/10000$. Theorem 65.1 does not move this complete-fiber endpoint. It cuts the warm range inside that remaining cold window and does so uniformly over the full odds bracket (65.2).

No equal-odds, repeated-middle-root, middle-root-gap, near-equal-cap, cold-Gibbs-marginal, real-frame, or local-Gibbs hypothesis enters the new theorem. Earlier results on those families retain their own scope and attribution.

### 65.9. Precise remaining scope

The unrestricted unequal-odds two-CAR cubic inequality remains open. This sector theorem does not resolve Wu's Conjecture 3.14 with its original full mode, sign, exponent, and time quantifiers. It gives neither a global non-cubic theorem nor a global time inequality by integration: an interpolation trajectory need not remain in the certified occupation sectors. Prior sharp local time results remain separate inherited results.

Within (65.2), the new theorem combined with the inherited cold cuts implies that any negative physical density must satisfy
$$
\frac2{5R^3}<q<\frac{91}{500},\qquad
\frac1{300}<w<\frac3{20},
\tag{65.43}
$$
with $1/13<w<3/20$ when $r=2$. Its actual signed quantities must also satisfy
$$
\begin{aligned}
C_r(P)+J_r^{\rm gain}&<\min\left\{\frac{29}{10000},\frac{27}{1000}\gamma_RR^2\right\},\\
\theta E_r(\rho)+(1-\theta)J_r^{\rm gain}
&<\min\left\{\frac{29}{10000},\frac{27}{1000}\gamma_RR^2\right\}.
\end{aligned}
\tag{65.44}
$$
Indeed $\Delta<0$ and (65.14) force $C_r(P)+J_r^{\rm gain}<-F_R$, and (65.15) bounds the second expression by the first. Lemma 65.2 and the inherited bulk floor yield (65.44). More precisely, (65.40) proves strict positivity whenever $\theta e_r(w)\ge29/10000$, even outside the simple rational sectors.

At exactly $(2,16)$, intersecting with (65.42) gives the necessary window
$$
\frac1{10240}<q<\frac{271}{4000},\qquad
\frac1{13}<w<\frac3{20}.
\tag{65.45}
$$
Every applicable prior local, marginal, matched, ray, spectral, and purity exclusion still applies. In particular, writing $s=\lambda_{\min}(\operatorname{Tr}_{\rm warm}\rho)$, the inherited §§45 and 58.6 exclusions additionally require
$$
\max\left\{\frac1{32768},\left(\frac{3q}{4}\right)^3\right\}<s<\frac{23}{1000},
\qquad s\le q,
$$
$$
E_2(\rho)\le\frac{\alpha(16)h(s)}{71/156}<\frac13,
\qquad 1-\lambda_{\max}(\rho)>10^{-6}.
\tag{65.46}
$$
The last purity restriction is inherited from §43. At larger $R$, the additional marginal floors and occupation cuts of §45.3 retain their stated half-line domains. Equations (65.43)–(65.46) are necessary exclusions, not assertions that all states in these windows remain unproved, or that arbitrary choices of their summaries are jointly realizable.

The earlier faithful-global-minimizer reduction is also distinct from this theorem: for a hypothetical unrestricted global negative minimizer, the inherited Corollary 34.5 gives faithfulness and, after largest-weighted-root normalization, smallest weighted root at least $(3/(224R^2))^7$. The sector theorem itself assumes no faithfulness, and a general possible failing state is not declared faithful by that minimizer result.

The physical Gibbs density $\rho=D$ lies in (65.45), with $q=1/4097$ and $w=1/9$, and has $\Delta=0$. Consequently strict positivity on every fiber of the residual window would be false. The outstanding target is nonnegativity with the correct Gibbs equality and coefficient. No negative physical density or obstruction to Wu's inequality is produced here.

### 65.10. Exact Python replay and confirmed arithmetic

The following Python block is byte-for-byte `certificate.py`, including its final newline. Run it as `python3 -B certificate.py`; it uses the standard library and writes JSON to stdout. Its source SHA-256 is `4cb402553e07631631aa4373486ec4206c93391e8dc8001f1c33b2b110f248c8`. The replay was executed successfully for this manuscript and its parsed result matched `certificate-confirmed.json` in every field except `elapsed_seconds_display_only`. The complete confirmed result is reproduced after the source, omitting only that elapsed-time field. The certificate supplies exact rational continuum verification for the stated analytic reduction; no Lean or kernel verification is claimed.

```python
"""Exact continuum certificate for a strengthened Wu warm-occupation sector.

Standard library only. No network, subprocesses, builds or repository writes.
Floating point chooses tangent locations only; every admission is rational.
Run with python3 -B certificate.py; JSON is written only to stdout.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, log1p
import hashlib
import json
from pathlib import Path
import time

ROOT_SCALE = 10**15
LOG_SCALE = 10**20
K = Q(29, 10000)
ENTROPY = Q(179, 100)


def icbrt(n):
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 2) // 3)
    while True:
        y = (2*x+n//(x*x))//3
        if y >= x:
            break
        x = y
    assert x**3 <= n < (x+1)**3
    return x


@lru_cache(maxsize=4096)
def roots(x):
    assert x >= 0
    n = icbrt(x.numerator*ROOT_SCALE**3//x.denominator)
    lo, hi = Q(n, ROOT_SCALE), Q(n+1, ROOT_SCALE)
    assert lo**3 <= x <= hi**3
    return lo, hi


def log_unit(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(24):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(49*(1-z2))


LN2 = log_unit(Q(2))


@lru_cache(maxsize=4096)
def logs(x):
    assert x > 0
    y, n = x, 0
    while y > 2:
        y /= 2
        n += 1
    while y < 1:
        y *= 2
        n -= 1
    lo, hi = log_unit(y)
    if n >= 0:
        lo, hi = lo+n*LN2[0], hi+n*LN2[1]
    else:
        lo, hi = lo+n*LN2[1], hi+n*LN2[0]
    # Outward rounding keeps subsequent rational denominators short.
    ilo = lo.numerator*LOG_SCALE//lo.denominator
    ihi = -((-hi.numerator*LOG_SCALE)//hi.denominator)
    ans = Q(ilo, LOG_SCALE), Q(ihi, LOG_SCALE)
    assert ans[0] <= lo <= hi <= ans[1]
    return ans


def alpha_bounds(t):
    coefficient = 3*(t*t-1)/(4*(t*t+t+1))
    lo, hi = logs(t)
    assert lo > 0
    return coefficient/hi, coefficient/lo


def bernstein_floor(coefficients, lo, hi):
    """Convex-hull bound for a cubic on an entire closed interval."""
    power = [sum(coefficients[i]*comb(i, j)*lo**(i-j)*(hi-lo)**j
                 for i in range(j, 4)) for j in range(4)]
    bernstein = [sum(power[j]*Q(comb(i, j), comb(3, j))
                     for j in range(i+1)) for i in range(4)]
    return min(bernstein)


def tangent_seed(l, u, zl, zu):
    # This is merely a proposal for the tangent. No float certifies a sign.
    lf, uf, z = float(l), float(u), float((zl+zu)/2)
    b = 1-lf
    omega = (b/lf)**(1/3)
    left, right = 0.0, b
    for _ in range(45):
        d = (left+right)/2
        aa = ((1+d/lf)*(b*b+lf*d))**(1/3)
        ap = (b*b/lf+lf+2*d)/(3*aa*aa)
        up = log1p(d/uf)-2*log1p(-d/b)+(lf/uf)*log1p(uf*d/(b*b))
        slope = -(1+z*omega)*ap+float(ENTROPY)*up
        if slope < 0:
            left = d
        else:
            right = d
    d = Q(round((left+right)*0.5*10**9), 10**9)
    assert 0 < d < 1-l
    return d


def tangent_data(l, u, d):
    b = 1-l
    al, au = roots((1+d/l)*(b*b+l*d))
    numerator = b*b/l+l+2*d
    apl, apu = numerator/(3*au*au), numerator/(3*al*al)
    p, m, t = logs(1+d/u), logs(1-d/b), logs(1+u*d/(b*b))
    ul = ((u+d)*p[0]-d + 2*((b-d)*m[0]+d)
          +(l/u)*((b*b/u+d)*t[0]-d))
    upl = p[0]-2*m[1]+(l/u)*t[0]
    upu = p[1]-2*m[0]+(l/u)*t[1]
    omega_upper = roots(b/l)[1]
    values = []
    for endpoint in (Q(0), b):
        shift = endpoint-d
        a_upper = au+(apl if shift < 0 else apu)*shift
        u_lower = ul+(upu if shift < 0 else upl)*shift
        assert a_upper > 0
        values.append((a_upper, u_lower, omega_upper))
    return values


def certify_cell(l, u, zl, zu):
    d = tangent_seed(l, u, zl, zu)
    values = tangent_data(l, u, d)
    floors = []
    for a_upper, u_lower, omega_upper in values:
        for qe in (l, u):
            aa = qe*(1-a_upper+ENTROPY*u_lower)
            bb = qe*(1-omega_upper*a_upper)
            cc = Q(887, 1000)-4*qe
            assert cc > 0
            coefficients = (K, Q(9, 4)*aa, Q(9, 4)*bb,
                            K+Q(9, 4)*cc)
            floors.append(bernstein_floor(coefficients, zl, zu))
    return min(floors), d


def cold_certificate():
    # Prior bulk floor handles R>=21. A direct small-q estimate handles q<=.001.
    assert Q(27, 1000)*Q(9, 4*21) < K
    assert Q(9, 64)*(Q(1, 100)+Q(1, 160)) < K
    # Every node represents its whole closed rectangle. Splits are exact unions.
    stack = [(Q(1, 1000), Q(1, 5), Q(1, 21), Q(1, 16), 0)]
    leaves = tested = maximum_depth = 0
    area = Q(0)
    minimum = None
    digest = hashlib.sha256()
    worst = None
    while stack:
        l, u, zl, zu, depth = stack.pop()
        tested += 1
        floor, d = certify_cell(l, u, zl, zu)
        if floor > 0:
            leaves += 1
            maximum_depth = max(maximum_depth, depth)
            area += (u-l)*(zu-zl)
            digest.update((str((l,u,zl,zu,d,floor))+'\n').encode())
            if minimum is None or floor < minimum:
                minimum, worst = floor, (l,u,zl,zu,d)
        else:
            assert depth < 26, (l,u,zl,zu,floor)
            assert tested < 200000
            if u-l > 4*(zu-zl):
                m = (l+u)/2
                stack.extend([(m,u,zl,zu,depth+1), (l,m,zl,zu,depth+1)])
            else:
                m = (zl+zu)/2
                stack.extend([(l,u,m,zu,depth+1), (l,u,zl,m,depth+1)])
    assert tested == 2*leaves-1
    assert area == (Q(1,5)-Q(1,1000))*(Q(1,16)-Q(1,21))
    assert minimum > 0
    return {'strict_cold_remainder_floor': '-29/10000',
            'q_rectangle': ['1/1000','1/5'],
            'inverse_R_rectangle': ['1/21','1/16'],
            'accepted_closed_rectangles':leaves, 'tested_rectangles':tested,
            'maximum_bisection_depth':maximum_depth,
            'total_area_exact':str(area),
            'minimum_positive_Bernstein_coefficient_exact':str(minimum),
            'worst_cell_and_tangent':list(map(str,worst)),
            'accepted_rectangles_sha256':digest.hexdigest(),
            'R_at_least_21': 'inherited -27*gamma_R*R^2/1000 > -29/10000',
            'q_at_most_1_over_1000': 'direct bound >= -117/51200 > -29/10000'}


def energy_lower(t, w, upper_side):
    xl, xu = roots(w)
    yl, yu = roots(1-w)
    if upper_side:
        gap = t*xl-yu
    else:
        gap = yl-t*xu
    assert gap > 0
    return Q(9,4*(1+t**3))*gap*gap*(t*xl+yl)


def warm_certificate():
    a16u = alpha_bounds(Q(16))[1]
    minimum = None
    worst = None
    for i in range(256):
        l, u = Q(2)+Q(i,128), Q(2)+Q(i+1,128)
        theta_lower = 1-a16u/alpha_bounds(u)[0]
        floor = theta_lower*energy_lower(l,Q(3,20),True)
        assert floor > Q(3,1000)
        if minimum is None or floor < minimum:
            minimum, worst = floor, (l,u)
    low = Q(9,26)*energy_lower(Q(4),Q(1,300),False)
    r2low = Q(71,156)*energy_lower(Q(2),Q(1,13),False)
    assert low > Q(3,1000)
    assert r2low > Q(3,1000)
    assert Q(3,1000)-K == Q(1,10000)
    return {'upper_w_cut':'3/20','uniform_lower_w_cut':'1/300',
            'r_equals_2_lower_w_cut':'1/13',
            'warm_odds_closed_cells':256,
            'minimum_upper_cut_energy_surplus_exact':str(minimum),
            'minimum_upper_cut_energy_surplus_display':float(minimum),
            'worst_warm_odds_cell':list(map(str,worst)),
            'lower_cut_energy_surplus_exact':str(low),
            'r2_lower_cut_energy_surplus_exact':str(r2low),
            'strict_warm_energy_surplus_floor':'3/1000',
            'strict_full_deficit_floor':'1/10000',
            'retained_signed_warm_gain_coefficient':'alpha(R)/alpha(r)'}


def primitives_audit():
    assert LN2[0] > Q(842,1215)
    assert LN2[1] < Q(7,10)
    assert alpha_bounds(Q(16))[1] < Q(253,1000)
    assert Q(1)-Q(4,9)*Q(253,1000)*(1+Q(1,4096)) > Q(887,1000)
    # alpha/(gamma R^2) >= (85/91) R/(3 log R), and R/log R increases.
    assert Q(85,91)*Q(16)/(12*LN2[1]) > ENTROPY
    assert 1-Q(255,1456)/Q(15,56) == Q(9,26)
    assert 1-Q(255,1456)/Q(9,28) == Q(71,156)
    # A_l(d) is concave: it is the geometric mean of two positive affine
    # functions and the constant one, with exponents 1/3,1/3,1/3.
    # U_lower is convex since its second derivative is a positive sum.
    return {'log_series_terms':24,'root_grid_scale':ROOT_SCALE,
            'outward_log_grid_scale':LOG_SCALE,
            'cold_c_lower':'887/1000','cold_lambda_upper':'4',
            'alpha_over_gamma_R_squared_lower':'179/100',
            'analytic_coefficients':'PASS'}


def main():
    start = time.monotonic()
    audit = primitives_audit()
    cold = cold_certificate()
    warm = warm_certificate()
    result = {'status':'PASS','theory_commit':'4ac9427cdbce5cee90e742e4b6963e0508081bf9',
              'verification':'exact rational continuum certificate; no builds or Lean',
              'cold':cold,'warm':warm,'primitives':audit,
              'certificate_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'elapsed_seconds_display_only':time.monotonic()-start}
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
```

```json
{
  "status": "PASS",
  "theory_commit": "4ac9427cdbce5cee90e742e4b6963e0508081bf9",
  "verification": "exact rational continuum certificate; no builds or Lean",
  "cold": {
    "strict_cold_remainder_floor": "-29/10000",
    "q_rectangle": [
      "1/1000",
      "1/5"
    ],
    "inverse_R_rectangle": [
      "1/21",
      "1/16"
    ],
    "accepted_closed_rectangles": 798,
    "tested_rectangles": 1595,
    "maximum_bisection_depth": 16,
    "total_area_exact": "199/67200",
    "minimum_positive_Bernstein_coefficient_exact": "113337562422265230770847728089422867744497209559632761924721352105697233/2613918212023898894825530099341265022046699520000000000000000000000000000000000",
    "worst_cell_and_tangent": [
      "1011/16000",
      "4243/64000",
      "79/1344",
      "107/1792",
      "143396889/1000000000"
    ],
    "accepted_rectangles_sha256": "4027512ede199b20997519abd5ff4dc3b1b2600c602d781e85b38495164c5daa",
    "R_at_least_21": "inherited -27*gamma_R*R^2/1000 > -29/10000",
    "q_at_most_1_over_1000": "direct bound >= -117/51200 > -29/10000"
  },
  "warm": {
    "upper_w_cut": "3/20",
    "uniform_lower_w_cut": "1/300",
    "r_equals_2_lower_w_cut": "1/13",
    "warm_odds_closed_cells": 256,
    "minimum_upper_cut_energy_surplus_exact": "50826813048334179458463636761208715743068248180047664929146864691/16707675091991366533763913200000000000000000000000000000000000000000",
    "minimum_upper_cut_energy_surplus_display": 0.003042123620939782,
    "worst_warm_odds_cell": [
      "2",
      "257/128"
    ],
    "lower_cut_energy_surplus_exact": "166648859194127383567646751916754258494925061/54080000000000000000000000000000000000000000000",
    "r2_lower_cut_energy_surplus_exact": "98279378830667748625687210018998431665981/31250000000000000000000000000000000000000000",
    "strict_warm_energy_surplus_floor": "3/1000",
    "strict_full_deficit_floor": "1/10000",
    "retained_signed_warm_gain_coefficient": "alpha(R)/alpha(r)"
  },
  "primitives": {
    "log_series_terms": 24,
    "root_grid_scale": 1000000000000000,
    "outward_log_grid_scale": 100000000000000000000,
    "cold_c_lower": "887/1000",
    "cold_lambda_upper": "4",
    "alpha_over_gamma_R_squared_lower": "179/100",
    "analytic_coefficients": "PASS"
  },
  "certificate_sha256": "4cb402553e07631631aa4373486ec4206c93391e8dc8001f1c33b2b110f248c8"
}

```

## 追加锚（本行以下为增补区）
