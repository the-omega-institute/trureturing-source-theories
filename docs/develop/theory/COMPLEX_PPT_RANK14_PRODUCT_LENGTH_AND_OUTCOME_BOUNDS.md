# Exact pure-product length and outcome bounds for a complex $3\times 5$ PPT witness

## 1. Witness and outcome counts

Let $\Gamma$ denote partial transpose on the three-dimensional input in the basis $(0,1,2)$. The ordered output basis is $(f_{-2},f_{-1},f_0,f_1,f_2)$. Write $I_d$ for the identity, $\dagger$ for adjoint, and an overline for entrywise conjugation. The pure-product length of a positive operator is the least number of nonzero rank-one positive terms of the form $(aa^\dagger)\otimes(bb^\dagger)$ that sum to it, with weights absorbed in the vectors.

Set $T=\operatorname{diag}(-2,-1,0,1,2)$, $e=(1,1,1,1,1)^{\mathsf T}$, and

$$
A=\operatorname{diag}(0,1,4),\qquad
B=\begin{pmatrix}
0&1/10&1/5\\
1/10&0&i/50\\
1/5&-i/50&0
\end{pmatrix}.
$$

For $t=-2,-1,0,1,2$ define

$$
\begin{aligned}
F(t)&=\begin{pmatrix}1&(it-t^2)/100\\(-it-t^2)/100&1/4\end{pmatrix},
&\Delta(t)&=\det F(t)=\frac14-\frac{t^4+t^2}{10000},\\
M&=\sum_t F(t)^{-1}
  =\frac1{77438}\begin{pmatrix}388563&31180\\31180&1554252\end{pmatrix},
&q&=\lambda_{\max}(M)^{-1},\qquad r=\frac{M_{12}}{1/q-M_{11}},\\
z&=\operatorname{diag}(\Delta(t))\,(-1,\,3-i,\,-3+3i,\,1-3i,\,i)^{\mathsf T},
&C_\varepsilon&=T^2/100-qee^\dagger+\varepsilon zz^\dagger,\\
H_\varepsilon&=I_3\otimes I_5+A\otimes C_\varepsilon+B\otimes T.
\end{aligned}
$$

When $N=\operatorname{Tr}_{\rm out}H_\varepsilon$ is positive definite, put

$$
J_\varepsilon=\tfrac13(N^{-1/2}\otimes I_5)H_\varepsilon(N^{-1/2}\otimes I_5).
$$

The outcome convention is $J_\varepsilon=\tfrac13\sum_{j=1}^m E_j^{\mathsf T}\otimes\sigma_j$, where the nonzero effects $E_j\succeq0$ sum to $I_3$ and the preparations $\sigma_j$ are pure states on $\mathbb C^5$.

**Theorem 1.1 (Pure-product length and preparation outcomes).** For every real $0\le\varepsilon\le10^{-8}$, both $H_\varepsilon$ and $H_\varepsilon^\Gamma$ are positive semidefinite of rank $14$, and $H_\varepsilon$ has complex operator Schmidt rank $3$ and pure-product length $14$. The marginal $N$ is positive definite, and the least number of outcomes for $J_\varepsilon$ with rank-one effects is $14$. In the displayed physical bases the triangle products satisfy

$$
 B_{01}B_{12}B_{20}=\frac{i}{2500},\qquad
 \operatorname{Im}\bigl((C_\varepsilon)_{-2,0}(C_\varepsilon)_{0,2}(C_\varepsilon)_{2,-2}\bigr)
 =\frac{31\varepsilon q(156500q-23343\varepsilon)}{15625000}.
$$

For every real $0\le\varepsilon\le10^{-8}$, the least number $m$ of outcomes allowing effects of arbitrary rank with pure preparations satisfies $10\le m\le14$. The output triangle has strictly positive imaginary part for $0<\varepsilon\le10^{-8}$ and is real at $\varepsilon=0$.

**Proof.** Fix $\varepsilon$ in the closed interval. The Rayleigh quotient at the second coordinate and the maximum absolute row sum of $M$ give $20<\lambda_{\max}(M)<25$, so $1/25<q<1/20$. Since $M_{22}-M_{11}>M_{12}>0$ with indices $1,2$, the formula for $r$ gives $0<r<1$. The squared moduli of the five coefficients of $z_t/\Delta(t)$ sum to $40$, and $0<\Delta(t)\le1/4$ with strict inequality for $t\ne0$. Hence $\|z\|^2<5/2$. Since $\varepsilon\|z\|^2\le1/40000000<q$, every off-diagonal entry of $C_\varepsilon$ is nonzero. The triples $(I_3,A,B)$ and $(I_5,T,C_\varepsilon)$ are independent over $\mathbb C$, so the complex operator Schmidt rank, or realignment rank, is three. Multiplication gives the input triangle. Expanding the three factors $-q+\varepsilon z_t\overline z_u$ along the output triangle gives the displayed imaginary part. The cubic coefficient is real. The bounds on $q$ and $\varepsilon$ give the strict sign for positive $\varepsilon$.

The simple spectra of $A$ and $T$ turn the triangle products into obstructions to realifying the corresponding triples. If a unitary took a triple to real matrices, one could diagonalize the image of $A$ or $T$ by a real orthogonal change of basis. Eigenbasis rephasings leave each triangle product unchanged, and a permutation only relabels the triangle. A triple of real matrices has real triangle products. An invertible congruence taking the triple to real matrices would take the identity to a real positive definite matrix. Whitening that image by its real inverse square root would give a unitary realification. These arguments apply to the input throughout the interval and to the output for strictly positive $\varepsilon$.

### 1.1. Two Schur eliminations in the physical bases

The $A=0$ input pivot is $I_5$ with column couplings $T/10$ and $T/5$. Subtract the five rank-one outer products of $(1,t/10,t/5)^{\mathsf T}\otimes f_t$ and rescale the remaining two input lines by $D=\operatorname{diag}(1,1/2)$. In output grouping the remainder has input blocks

$$
K_{tu}=\mathbf 1_{t=u}F(t)+(-q+\varepsilon z_t\overline z_u)I_2.
$$

Indeed the unscaled diagonal input blocks are $I_5+C_\varepsilon-T^2/100$ and $I_5+4C_\varepsilon-T^2/25$. The unscaled upper off-diagonal input block is $iT/50-T^2/50$. Input transpose replaces $F(t)$ by $\overline{F(t)}$ and keeps the same output update. The real pivot inputs and the real scaling give this same Schur reduction on both sides.

Each $F(t)\succ I_2/5$ by its two leading minors after subtracting $I_2/5$. At $\varepsilon=0$, whiten the block diagonal $\bigoplus_t F(t)$. The two nonzero eigenvalues of the subtracted operator are the eigenvalues of $qM$, since the block column of the whitened update has blocks $F(t)^{-1/2}$ and Gram matrix $M$. Its largest eigenvalue is one and simple, and the other is strictly smaller. The same reasoning holds with $\overline{F(t)}$, since $\sum_t\overline{F(t)}^{-1}=M$. Both remainders are positive semidefinite of rank nine. The vector with slices $F(t)^{-1}(r,1)^{\mathsf T}$ generates the first kernel, and its conjugate generates the second. Write its components as

$$
k_1(t)=\frac{r/4+(t^2-it)/100}{\Delta(t)},\qquad
k_2(t)=\frac{1+r(t^2+it)/100}{\Delta(t)}.
$$

The real and imaginary coefficient lists of $z_t/\Delta(t)$ each annihilate the monomials $1,t,t^2$ under summation over $t$. Thus $z^\dagger k_h=z^\dagger\overline{k_h}=0$ for both $h$. The positive update $I_2\otimes\varepsilon zz^\dagger$ kills both kernels and leaves the two ranks unchanged. The first pivot adds five to each rank. In physical coordinates the kernel of $H_\varepsilon$ has slices

$$
g(t)=\bigl(-t(k_1(t)+k_2(t))/10,\ k_1(t),\ k_2(t)/2\bigr)^{\mathsf T}.
$$

Here $D$ restores the last two coordinates, and the pivot equation gives the first. The kernel of $H_\varepsilon^\Gamma$ has slices $\overline{g(t)}$.

In the second elimination take the $t=0$ output pivot of $K$. Use $E=(-2,-1,1,2)$ for the remaining output labels, $d_1=1$, $d_2=1/4$, and put

$$
p_h^0=d_h-q,\qquad p_h=p_h^0+\varepsilon |z_0|^2,\qquad n_t=z_t\overline{z_0},\qquad s_t=-q+\varepsilon n_t.
$$

The pivot is $\operatorname{diag}(p_1,p_2)\succ0$, and the coupling from zero to $t\in E$ is $s_t I_2$. For each two-dimensional input basis vector $e_h$ the corresponding graph column is

$$
e_h\otimes\left(\sqrt{p_h} f_0+\sum_{t\in E}\frac{s_t}{\sqrt{p_h}}f_t\right).
$$

Subtracting the two rank-one outer products gives the Schur tail $R$. In the $h$-th diagonal input block it subtracts $ss^\dagger/p_h$. The upper off-diagonal input block stays $\operatorname{diag}_{t\in E}((it-t^2)/100)$. The graph inputs are real, so the transposed remainder is exactly $R^\Gamma$. Both tails have rank seven. Their kernel generators are the restrictions of $k$ and $\overline k$ to $E$, since the invertible pivot determines the omitted component of each kernel vector from the rest.

Writing $e_E=(1,1,1,1)^{\mathsf T}$, the two diagonal input blocks of $R$ are

$$
\begin{aligned}
R_{hh}&=d_h I_4-(q+q^2/p_h^0)e_E e_E^\dagger+\varepsilon U_h,\\
(U_h)_{tu}
 &=z_t\overline z_u+\frac{q^2|z_0|^2}{p_h p_h^0}
   +\frac{q(n_t+\overline{n_u})}{p_h}-\frac{\varepsilon n_t\overline{n_u}}{p_h}.
\end{aligned}
$$

This follows by expanding $ss^\dagger/p_h$, with the identity $1/p_h^0-1/p_h=\varepsilon |z_0|^2/(p_h p_h^0)$. It supplies the target for the scaled equations at both endpoints.

### 1.2. Product charts and the linear constraints on the tail

In the remainder, $k$ means the restricted kernel with input components $k_h=k_h^{\rm R}+i k_h^{\rm I}$. The paired kernel equations for $a\otimes b$ are $k^\dagger(a\otimes b)=0$ and $(\overline k)^\dagger(\overline a\otimes b)=0$. Their rows on $b$ are $x-iy$ and $x+iy$, where

$$
x=\sum_h\bigl(\operatorname{Re}(a_h)k_h^{\rm R}+\operatorname{Im}(a_h)k_h^{\rm I}\bigr),
\qquad
y=\sum_h\bigl(\operatorname{Re}(a_h)k_h^{\rm I}-\operatorname{Im}(a_h)k_h^{\rm R}\bigr).
$$

Thus both equations amount to $xb=yb=0$. Each of the seven charts in Section 3 uses zero-based positions in the respective input and output lists. It anchors one input component to $1$ and uses the first two parameters for the real and imaginary parts of the other component. Write $b=v+i\varepsilon w$ with $v,w$ real. For the ordered free pair, use the next two parameters for $v$, and $(0,\text{fifth parameter})$ for $w$. Complete both vectors by solving the two homogeneous row equations at the pivot pair. Specifically, for a pivot pair $(j,k)$ and free values $d_\ell$, put $X=-\sum_{\ell}x_\ell d_\ell$, $Y=-\sum_{\ell}y_\ell d_\ell$ over the free pair and $D_{jk}=x_jy_k-x_ky_j$. The remaining entries are $(Xy_k-Yx_k)/D_{jk}$ and $(x_jY-y_jX)/D_{jk}$. The certificate bounds all seven minors away from zero and proves positivity of the first free $v$ coordinate of every atom throughout the box. Hence each atom is nonzero.

Use the ordered real input Hermitian basis $E_{11},E_{22},E_{12}+E_{21},i(E_{12}-E_{21})$ with matrix units numbered $1,2$. For each input basis member, use ten coordinates of a real symmetric output matrix (four diagonals then six lexicographic strict upper entries) and six coordinates of an imaginary skew output matrix (the same strict upper order, as real coefficients of $i$). Stack all 40 symmetric coordinates before all 24 skew coordinates, preserving input basis order within each part. These two parts correspond to the even and odd parts under output transpose. Divide the odd coordinates by $\varepsilon$ at positive $\varepsilon$. For a charted atom the input coefficients are the two squared moduli followed by the real and imaginary parts of the upper off-diagonal entry of $aa^\dagger$. Its even output factor and its scaled odd real skew factor are

$$
 vv^{\mathsf T}+\varepsilon^2ww^{\mathsf T},\qquad
 wv^{\mathsf T}-vw^{\mathsf T}.
$$

For the target the even part uses the real entries of the diagonal input blocks $R_{hh}$ and the two real coordinate components of the upper off-diagonal input block. Its scaled odd part consists of the strict upper imaginary entries of $U_h$ and zeros in the other input components. These formulae define the scaled maps continuously at $\varepsilon=0$.

Let $S$ be Hermitian with $Sk=0$ and $S^\Gamma\overline k=0$. Conjugating the second equation gives $S^{\mathsf T_{\rm out}}k=0$, so each parity annihilates $k$. For the odd part there is a second linear constraint. Let $\mathcal W$ be the three-dimensional real span of $(t^j/\Delta(t))_{t\in E}$ for $j=0,1,2$. Both rows $x,y$ lie in $\mathcal W$ and are independent in every chart on the box. Thus the projections of $v$ and $w$ onto $\mathcal W$ lie on a common real line and the compression of $wv^{\mathsf T}-vw^{\mathsf T}$ to $\mathcal W$ vanishes. For the target only the diagonal input blocks can contribute to the odd part, as the upper off-diagonal block is output-diagonal. In each of the two diagonal blocks the real skew matrix annihilates both $k_h^{\rm R}$ and $k_h^{\rm I}$ by the odd kernel equation. These nonzero even and odd vectors in $\mathcal W$ are independent. Its compression to $\mathcal W$ is therefore a real skew form of order three with a kernel of dimension at least two, which forces the form to vanish.

The two real constraint matrices use the real and imaginary entries of $Sk$. For the odd part they also use the evaluations of the four output skew forms on the three pairs of spanning moment vectors of $\mathcal W$, in increasing degree order within each pair. The interval elimination in Section 3 certifies ranks at least $15$ and $16$ for the even and odd constraint matrices, respectively. The common real linear space $\mathcal S$ for the even and scaled odd coordinates thus has dimension at most $(40-15)+(24-16)=33$. The constraints hold for the target and the charted atoms at positive $\varepsilon$ and extend to zero by continuity. They also hold on an open neighborhood of the parameter center where all seven minors are nonzero.

### 1.3. Uniform interval inversion and reconstruction

Let $P$ be the coordinate projection in Section 3. Use the rational center $c$ there, fixing positions $14,23$ of the flattened 35-parameter vector to their center values. For the resulting 33 unknowns $u$ write $F_\varepsilon(u)$ for the seven-atom sum in the 64 coordinates above, $\tau_\varepsilon$ for the target, and $g_\varepsilon(u)=P(F_\varepsilon(u)-\tau_\varepsilon)$. With $\rho=10^{-7}$ take the closed supremum-norm ball of radius $\rho$ about the free part of $c$. Form the outward interval Jacobian of $g$ at $c$ and $\varepsilon=10^{-8}$, take its matrix of exact rational midpoints, and invert that matrix over the rationals to obtain $L$.

For every $\varepsilon\in[0,10^{-8}]$, the interval replay proves

$$
\frac{\|L g_\varepsilon(c)\|_\infty}{\rho}\le\frac{67341151}{10^8},
\qquad
\sup_{\|u-c\|_\infty\le\rho}\|I-LDg_\varepsilon(u)\|_\infty
 \le\frac{20415161}{10^8}.
$$

The matrix norm is maximum absolute row sum. The sum of the two bounds is $87756312/10^8<1$. For each fixed $\varepsilon$, the map $u\mapsto u-Lg_\varepsilon(u)$ maps the closed ball into itself by the mean-value inequality. It contracts there with factor at most $20415161/10^8$. Its unique fixed point in the ball solves $g_\varepsilon=0$ because $L$ is invertible. This constructs parameters for each real $\varepsilon$ in the interval, with all bounds taken on the whole interval at once.

Since $DF_\varepsilon(c)$ has image in $\mathcal S$ and $P DF_\varepsilon(c)=Dg_\varepsilon(c)$ is invertible by the same derivative bound, the restriction of $P$ to $\mathcal S$ is onto $\mathbb R^{33}$. The dimension bound makes it injective. The full residual lies in $\mathcal S$ and has zero projection, so it is zero. Multiplying the odd coordinates by $\varepsilon$ gives the equality of physical operators even at $\varepsilon=0$. At the fixed point the tail is therefore the exact sum of seven pure-product terms.

Apply $D^{-1}$ to the two-dimensional input factors in the tail and in the two second-pivot products, and embed them in the last two physical input lines. The five first-pivot products are already in the physical frame. These fourteen nonzero pure-product terms sum to $H_\varepsilon$. Rank subadditivity gives at least fourteen summands in every pure-product decomposition.

### 1.4. Choi normalization

Since $\operatorname{Tr}T=0$ and $\operatorname{Tr}C_\varepsilon=1/10-5q+\varepsilon\|z\|^2>-3/20$,

$$
N=5I_3+\operatorname{Tr}(C_\varepsilon)A
 =\operatorname{diag}\bigl(5,5+\operatorname{Tr}C_\varepsilon,5+4\operatorname{Tr}C_\varepsilon\bigr)\succ0.
$$

Thus $\operatorname{Tr}_{\rm out}J_\varepsilon=I_3/3$. The invertible input congruence preserves operator Schmidt rank and both PPT ranks, using its conjugate on the input-transposed operator. A physical term $X\otimes bb^\dagger$, with $X\succeq0$ and $b\ne0$, corresponds to

$$
E_b=\|b\|^2(N^{-1/2}XN^{-1/2})^{\mathsf T},\qquad
\sigma_b=bb^\dagger/\|b\|^2.
$$

The marginal condition gives $\sum_j E_{b_j}=I_3$. The correspondence is invertible term by term, with the rank of the effect unchanged. This gives the exact rank-one outcome count, and the upper bound $m\le14$ for arbitrary effects.

### 1.5. The arbitrary-effect lower bound

Suppose $H_\varepsilon=\sum_{j=1}^m X_j\otimes b_jb_j^\dagger$ with $m\le9$ and all terms nonzero, where $X_j\succeq0$. By Section 1.4 this is equivalent to a decomposition of $J_\varepsilon$ with the same number of outcomes. Let $\mathcal L=\operatorname{span}_{\mathbb R}\{I_3,A,B\}$ and set

$$
Y=\operatorname{Tr}_{\rm in}H_\varepsilon=3I_5+5C_\varepsilon,\qquad
a_j=\sqrt{\operatorname{Tr}X_j}\,Y^{-1/2}b_j.
$$

The bound $C_\varepsilon\succeq-5qI_5$ gives $Y\succeq(3-25q)I_5\succ0$. Taking the input trace and whitening gives $\sum_j a_ja_j^\dagger=I_5$, so the $a_j$ form a Parseval frame and $m\ge5$. Apply real linear functionals dual to $A,B$ in the basis $(I_3,A,B)$, extended to the input Hermitian matrices. After whitening, $C'=Y^{-1/2}C_\varepsilon Y^{-1/2}$ and $T'=Y^{-1/2}TY^{-1/2}$ are real linear combinations of $a_ja_j^\dagger$. The coefficients are the values of the respective functionals on $X_j$ divided by $\operatorname{Tr}X_j$.

The matrices $C'$ and $T'$ have no common eigenvector. Indeed, $C'=(I_5-3Y^{-1})/5$, so every eigenvector of $C'$ is an eigenvector of $Y$ and $C_\varepsilon$. If $Yv=\eta v$ and $T'v=\tau v$, then $Tv=\eta\tau v$. By the simple spectrum of $T$, $v$ must lie on a coordinate line. Each coordinate line is excluded by the nonzero off-diagonal entries of $C_\varepsilon$.

For a nonzero real relation $\sum_j d_j a_ja_j^\dagger=0$ with support $S$, let $k=|S|$ and $L=\operatorname{span}_{\mathbb C}\{a_j:j\in S\}$, with $d=\dim_{\mathbb C}L$. The positive and negative sides give equal positive operators whose ranges are the respective spans of their columns. Both spans therefore equal $L$, so each sign uses at least $d$ indices. Since the full frame spans $\mathbb C^5$, we obtain

$$
5\le d+(m-k)\le m-\lceil k/2\rceil .
$$

Thus $k\le8$. If $k=7$ or $8$, equality holds throughout and $m=9$. Factor $\sum_{j\in S}a_ja_j^\dagger=FF^\dagger$ with $F$ having $d$ columns and range $L$. Adjoin each outside column $a_j$, $j\notin S$, to $F$. The resulting matrix has $d+(m-k)=5$ columns and its product with its adjoint equals $I_5$ by the Parseval identity. It is therefore unitary. Every outside column is orthogonal to $L$ and to the other outside columns. There is at least one such column, and each is a common eigenvector of $C'$ and $T'$ because both matrices are real linear combinations of the frame projectors. The contradiction implies $k\le6$.

Let $S_{\max}$ be the union of the supports of all real relations. If the relation space is zero, set $S_{\max}=\emptyset$. Otherwise each coordinate in $S_{\max}$ vanishes on a proper hyperplane of the real relation space. The complement of their finite union contains a relation with support $S_{\max}$. The whitened columns indexed by $S_{\max}$ therefore span a space of dimension at most three. Undoing whitening and the individual rescalings gives the same bound for the physical subspace

$$
K=\operatorname{span}_{\mathbb C}\{b_j:j\in S_{\max}\}.
$$

For any real linear functional $f$ on the input Hermitian matrices that annihilates $\mathcal L$, applying $f$ to the decomposition and whitening yields a real relation with coefficients $f(X_j)/\operatorname{Tr}X_j$. These coefficients vanish for $j\notin S_{\max}$. Since this holds for every such $f$, one has $X_j\in\mathcal L$ for $j\notin S_{\max}$.

We now classify the effects in $\mathcal L$ that can occur away from a distinguished preparation line. Let $G$ be the $3\times5$ matrix with columns $g(t)$. Every positive summand must kill the kernel of $H_\varepsilon$, because a sum of nonnegative quadratic forms can vanish only if each vanishes. The same applies after input transpose since $X_j^{\mathsf T}\succeq0$. For a summand $X\otimes bb^\dagger$, the two conditions are $XG\overline b=0$ and $X^{\mathsf T}\overline G\,\overline b=0$. Conjugating the second yields $XGb=0$. Therefore the allowed range of $X$ under these kernel constraints is

$$
\mathcal R(b)=\operatorname{span}_{\mathbb C}\{Gb,G\overline b\}^\perp.
$$

Define $p_j(b)=\sum_t t^j b_t/\Delta(t)$ for $j=0,1,2,3$. For $v=(v_0,v_1,v_2)^{\mathsf T}$ put

$$
\begin{aligned}
\alpha&=1+r^2/4,& \beta&=(1-r^2/4)/(100\alpha),&\kappa&=(1-r)/(1000\beta),\\
u(v)&=rv_1+2v_2,& n(v)&=v_1-ru(v)/(4\alpha),& \ell(v)&=v_0-i\kappa n(v).
\end{aligned}
$$

These coordinates are complex-linearly invertible. For real $b$, substitution gives

$$
\begin{aligned}
u(Gb)&=\alpha p_0(b)+(r/50)p_2(b),\\
n(Gb)&=\beta p_2(b)-i p_1(b)/100,\\
\ell(Gb)&=-\bigl((1+r/4)/10+\kappa/100\bigr)p_1(b)-(1+r)p_3(b)/1000.
\end{aligned}
$$

The four real moment functionals are independent by the Vandermonde matrix. Hence $G(\mathbb R^5)$ is exactly $\{v:u(v),\ell(v)\in\mathbb R\}$, and its real kernel is the line generated by $h=\operatorname{diag}(\Delta(t))(1,-4,6,-4,1)^{\mathsf T}$. For $b=b_{\rm R}+i b_{\rm I}$ the normal space of $\mathcal R(b)$ is spanned over $\mathbb C$ by $Gb_{\rm R}$ and $Gb_{\rm I}$. It is zero precisely on $\mathbb C h$. Thus every full-rank effect has preparation in $\mathbb C h$. For a rank-two effect with kernel line $L=\mathbb C v$, all preparations belong to $\mathcal D_L+i\mathcal D_L$ where $\mathcal D_L=\{d\in\mathbb R^5:Gd\in L\}$. When $(u(v),\ell(v))\ne(0,0)$, the line $L$ meets $G(\mathbb R^5)$ nontrivially precisely when $\operatorname{Im}(\ell(v)\overline{u(v)})=0$. Indeed one can simultaneously make both coordinates real by a single nonzero complex scalar exactly in that case, and then the intersection has real dimension one. The preimage $\mathcal D_L$ has real dimension two and contains $h$ in this case. If the intersection is zero the preimage is $\mathbb Rh$. These criteria will apply to every candidate kernel below.

Write $X=xI_3+yA+wB$ with real $x,y,w$. A nonzero positive matrix in this span has rank at least two. For $w\ne0$, the triangle is $i w^3/2500$ whereas the triangle of any positive rank-one matrix is real. For $w=0$, any two zeros among $x,x+y,x+4y$ force $x=y=0$. The positive rank-two rays at $w=0$ are exactly $A$ and $4I_3-A$. The kernel of $A$ is generated by $(1,0,0)^{\mathsf T}$, with $(u,\ell)=(0,1)$ and hence a two-dimensional preparation subspace. The kernel of $4I_3-A$ is generated by $(0,0,1)^{\mathsf T}$, with $(u,\ell)=(2,i\kappa r/(2\alpha))$, so it allows only $\mathbb C h$.

For $w\ne0$, positivity gives $x>0$ by the minor on input coordinates $0,1$. A generator of the kernel of a rank-two $X$ is its first adjugate column,

$$
v=\bigl((x+y)(x+4y)-w^2/2500,\ -w(x+4y)/10+i w^2/250,\
              -w(x+y)/5-i w^2/500\bigr)^{\mathsf T}.
$$

In fact $\operatorname{Im}u(v)=(r-1)w^2/250\ne0$. Substitution in the coordinate formulas and expansion of the determinant give

$$
\begin{aligned}
\operatorname{Im}(\ell(v)\overline{u(v)})
 &=\frac{3r(r-1)w^2(2500x^2-10000y^2-w^2)}{625000(r^2-4)},\\
\det X &= x(x+y)(x+4y)-(63x+100y)w^2/1250.
\end{aligned}
$$

For a preparation outside $\mathbb C h$, the first expression is zero. Rescale the ray to $x=1$. Then $w^2=2500(1-4y^2)$, so $|y|<1/2$. Under this substitution $\det X=(8y+5)(100y^2+y-25)$. The only root in the open interval is $y_*=(\sqrt{10001}-1)/200$, giving $w=\pm\sqrt{100y_*}$. Both choices are positive semidefinite of rank two. The Schur complement at $x=1$ has diagonal entries $1,1$ and upper entry $(-w^2+iw)/50$, whose squared modulus is $(10000y_*^2+100y_*)/2500=1$. Their kernel normals satisfy the reality condition and have $u\ne0$.

Thus, for $X\in\mathcal L$ and a preparation outside $\mathbb C h$, $X$ must be on one of the three rays generated by $A$ and $X_\pm=I_3+y_*A\pm\sqrt{100y_*}\,B$.

Choose a real linear functional $\psi$ on the input Hermitian matrices with $\psi(I_3)=-y_*$, $\psi(A)=1$ and $\psi(B)=0$. It gives $\psi(X_\pm)=0$ and $(\psi\otimes{\rm id})(H_\varepsilon)=C_\varepsilon-y_*I_5$. In the positive semidefinite order,

$$
C_\varepsilon\preceq (1/25+\varepsilon\|z\|^2)I_5
 \preceq\frac{1600001}{40000000}I_5
 \prec\frac{49}{100}I_5
 \prec y_*I_5.
$$

Here $T^2/100\preceq I_5/25$, the term $-qee^\dagger$ is negative semidefinite, and $\sqrt{10001}>99$. Since $\dim_{\mathbb C}(K+\mathbb C h)\le4$, choose $0\ne\xi\in(K+\mathbb C h)^\perp$. Each term indexed by $S_{\max}$ or with $b_j\in\mathbb C h$ vanishes on this vector. All other effects lie in $\mathcal L$ on one of the three classified rays and have nonnegative $\psi$ value. This yields the contradiction

$$
0>\xi^\dagger(C_\varepsilon-y_*I_5)\xi
  =\sum_j\psi(X_j)|b_j^\dagger\xi|^2\ge0.
$$

At $\varepsilon=0$, the physical kernels in Section 1.1 come directly from the unperturbed Schur remainder. The output marginal is positive definite since $Y\succeq(3-25q)I_5$. The off-diagonal entries of $C_0$ are all $-q$, so $C'$ and $T'$ again have no common eigenvector. The same frame and kernel arguments apply directly, with $C_0\preceq I_5/25\prec y_* I_5$ for the final inequality. The length construction in Section 1.3 includes $\varepsilon=0$. This proves $10\le m\le14$ throughout the closed interval. $\square$

## 2. Source scope

Perrine Vantalon and Nicolas Macris, *Separable decompositions of $2\times n$ states with operator Schmidt rank three*, Theorems 3.1 and 3.2 give, respectively, pure-product length equal to matrix rank and mixed-product length at most $n+1$ for $2\times n$ states of operator Schmidt rank three. Corollary 3.3 gives an upper bound of $2(n+1)$ mixed-product terms on $3\times n$ under the hypothesis $\rho^{T_A}=\rho$. The live submission history checked on 1 December 2026 lists v1 alone, submitted 30 September 2026. The theorem above concerns a family whose input coefficient triple obstructs that transpose invariance under invertible local filtering. The general separability question for complex $3\times5$ PPT operators of operator Schmidt rank at most three and the exact arbitrary-effect minimum on this family remain outstanding here. [arXiv:2609.39669v1](https://arxiv.org/abs/2609.39669v1)

The 1 December 2026 rank-fourteen research dossier provides the witness and the length construction. Its independent length audit reconstructed the two physical Schur eliminations and checked the uniform certificate. The arbitrary-effect bound uses the paired physical kernels and the maximum-support relation argument from the ten-outcome proof of the same date. The earlier rank-strata neighborhoods concern different reference parents. The construction here applies directly to the displayed physical matrices.

## 3. Standalone exact interval replay

The single Python block below contains the full standard-library checker. Save the block as `replay.py` and run `python3 -B replay.py` with assertions enabled. It contains the seven chart records, all 35 rational center entries, the two fixed positions, the 33 selected rows, and the bounds used in Section 1. The checker parses the terminating decimals as exact rationals. Its interval endpoints are integer multiples of $2^{-100}$. It uses floors and ceilings for arithmetic, integer square roots for radical enclosures, and the product and quotient rules for first derivatives. It uses complete pivoting to certify the two constraint ranks. Exact rational inversion of the midpoint Jacobian constructs $L$, so its entries need no external data. The checker applies its inequalities to enclosing boxes for the full parameter and $\varepsilon$ domains. For the phase assertion it encloses the triangle imaginary part divided by $\varepsilon$, using the polynomial obtained after cancellation. The fixed-point argument gives the pure-product length on the full closed interval.

~~~python
"""Exact replay of the rank-14 product length on the audited 3 x 5 branch."""
from fractions import Fraction
from math import isqrt
from itertools import combinations

# All intervals use integer endpoints in units 2^-100.
S = 1 << 100
class I:
    def __init__(self, x=0):
        p=Fraction(x)
        self.l=p.numerator*S//p.denominator
        self.u=-((-p.numerator*S)//p.denominator)
    @classmethod
    def box(cls,l,u):
        v=object.__new__(cls)
        v.l,v.u=l,u
        return v
    @staticmethod
    def coerce(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        y=I.coerce(y)
        return I.box(self.l+y.l,self.u+y.u)
    __radd__=__add__
    def __neg__(self):return I.box(-self.u,-self.l)
    def __sub__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        return self+-I.coerce(y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        y=I.coerce(y)
        p=(self.l*y.l,self.l*y.u,self.u*y.l,self.u*y.u)
        return I.box(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def __truediv__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        y=I.coerce(y)
        assert y.l*y.u>0
        return self*I.box(S*S//y.u,-(-S*S//y.l))
    def __rtruediv__(self,y):return I.coerce(y)/self
    def sqrt(self):
        assert self.l>=0
        return I.box(isqrt(self.l*S),1+isqrt(self.u*S))
    def mid(self):return Fraction(self.l+self.u,2*S)
    def abs_units(self):return max(self.u,-self.l)

class Z:
    def __init__(self,r=0,i=0):self.r,self.i=I.coerce(r),I.coerce(i)
    @staticmethod
    def coerce(y):return y if isinstance(y,Z) else Z(y)
    def __add__(self,y):
        y=Z.coerce(y);return Z(self.r+y.r,self.i+y.i)
    __radd__=__add__
    def __neg__(self):return Z(-self.r,-self.i)
    def __sub__(self,y):return self+-Z.coerce(y)
    def __rsub__(self,y):return Z.coerce(y)+-self
    def __mul__(self,y):
        if isinstance(y,Z):
            return Z(self.r*y.r-self.i*y.i,self.r*y.i+self.i*y.r)
        return Z(self.r*y,self.i*y)
    __rmul__=__mul__
    def __truediv__(self,y):return Z(self.r/y,self.i/y)
    def conj(self):return Z(self.r,-self.i)
    def norm(self):return self.r*self.r+self.i*self.i

# Directional first derivative. Each evaluation takes one coordinate
# direction, or the straight-line direction from the proposed center.
class D:
    def __init__(self,x,d=0):self.x,self.d=I.coerce(x),I.coerce(d)
    @staticmethod
    def coerce(y):return y if isinstance(y,D) else D(y)
    def __add__(self,y):
        y=D.coerce(y);return D(self.x+y.x,self.d+y.d)
    __radd__=__add__
    def __neg__(self):return D(-self.x,-self.d)
    def __sub__(self,y):return self+-D.coerce(y)
    def __rsub__(self,y):return D.coerce(y)+-self
    def __mul__(self,y):
        y=D.coerce(y);return D(self.x*y.x,self.x*y.d+self.d*y.x)
    __rmul__=__mul__
    def __truediv__(self,y):
        y=D.coerce(y)
        z=self.x/y.x
        return D(z,(self.d-z*y.d)/y.x)


F = Fraction
EPS_MAX = F(1, 10**8)
TS = (-2, -1, 1, 2)
DELTA = {t: F(1, 4) - F(t**4 + t*t, 10000) for t in (-2, -1, 0, 1, 2)}
Z_RE = (-1, 3, -3, 1, 0)
Z_IM = (0, -1, 3, -3, 1)
Z_FULL = {t: Z(RE*DELTA[t], IM*DELTA[t])
          for t, RE, IM in zip(DELTA, Z_RE, Z_IM)}
PAIRS = list(combinations(range(4), 2))

# Fixed rational centers and the square Jacobian minor.
CHARTS = (
    (1, (1, 3), (0, 2)),
    (0, (1, 3), (0, 2)),
    (1, (0, 2), (1, 3)),
    (0, (0, 3), (1, 2)),
    (1, (0, 3), (2, 1)),
    (0, (0, 3), (2, 1)),
    (0, (0, 1), (3, 2)),
)
CENTER = tuple(map(F, """
0.044297578451904969 0.021815202536025858 0.42836796648649372 -0.11748030144596763 0.035352944485394416
-0.050845688084789412 0.025358592944007347 0.97311928833904537 -0.048277556798099648 0.072346525313184348
0.016369745046628203 0.014842189511514963 0.38429067491286373 -0.29491170316299514 0.0055858253338708676
-0.01457752802540916 0.013537349205404467 0.97081085367290165 -0.037638661410383162 -0.20150219808338285
0.022194069611853218 0.00014407541267616515 0.4003099924930798 -0.095368880436603215 0.75522406758666893
-0.015088834391448498 -0.010121313774743998 0.97130698719857544 -0.019384172409846089 0.26341058126500289
-0.046702994186023278 -0.019640819203917755 0.96813006309811556 -0.017027007394760773 0.07430802614698849
""".split()))
ROWS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 17, 21, 22,
        23, 27, 30, 31, 32, 33, 34, 40, 43, 45, 47, 50, 55, 61, 62)
COLS = tuple(j for j in range(35) if j not in (14, 23))


def witness_data():
    a = sum(F(1, 4)/d for d in DELTA.values())
    b = sum(F(t*t, 100)/d for t, d in DELTA.items())
    c = sum(1/d for d in DELTA.values())
    assert (a, b, c) == tuple(F(x, 77438) for x in (388563, 31180, 1554252))
    a, b, c = I(a), I(b), I(c)
    top = (a+c+((a-c)*(a-c)+4*b*b).sqrt())/2
    q = 1/top
    r = b/(top-a)
    assert I(F(1, 25)).u < q.l <= q.u < I(F(1, 20)).l
    assert I(0).u < r.l <= r.u < I(1).l
    # The smaller eigenvalue of qM is < 1/2.
    assert (q*(a+c-top)).u < I(F(1, 2)).l
    for coeff in (Z_RE, Z_IM):
        assert all(sum(v*t**k for t, v in zip(DELTA, coeff)) == 0 for k in range(3))
    for t, d in DELTA.items():
        assert d > 0 and F(4, 5)*F(1, 20) > F(t**4+t*t, 10000)
    wr = [[(r/4+F(t*t, 100))/DELTA[t] for t in TS],
          [(1+r*F(t*t, 100))/DELTA[t] for t in TS]]
    wi = [[-I(F(t, 100))/DELTA[t] for t in TS],
          [r*F(t, 100)/DELTA[t] for t in TS]]
    return q, wr, wi


def certify_output_phase(q):
    eps = I.box(0, I(EPS_MAX).u)
    z_sq = sum(z.norm() for z in Z_FULL.values())
    assert z_sq.u < I(F(5, 2)).l
    assert (F(1, 10)-5*q+eps*z_sq).u < 0  # Tr(C_epsilon)
    assert (eps*z_sq-q).u < 0

    # The cubic coefficient of the triangle is real. Certify that the
    # imaginary part divided by epsilon is strictly positive.
    edges = [Z_FULL[j]*Z_FULL[k].conj() for j, k in ((-2, 0), (0, 2), (2, -2))]
    linear = sum(edge.i for edge in edges)
    quadratic = sum((a*b).i for a, b in combinations(edges, 2))
    assert (q*q*linear-eps*q*quadratic).l > 0

    print("Positive output triangle phase certified.")


def atom(chart, params, eps, wr, wi):
    anchor, (j, k), free = chart
    ar, ai = [D(1), D(1)], [D(0), D(0)]
    ar[1-anchor], ai[1-anchor] = params[:2]
    x = [sum(ar[h]*wr[h][l]+ai[h]*wi[h][l] for h in range(2)) for l in range(4)]
    y = [sum(ar[h]*wi[h][l]-ai[h]*wr[h][l] for h in range(2)) for l in range(4)]
    det = x[j]*y[k]-x[k]*y[j]
    assert det.x.l*det.x.u > 0

    def complete(free_values):
        result = [None]*4
        for l, value in zip(free, free_values):
            result[l] = value
        vx = -sum(x[l]*result[l] for l in free)
        vy = -sum(y[l]*result[l] for l in free)
        result[j] = (vx*y[k]-vy*x[k])/det
        result[k] = (x[j]*vy-y[j]*vx)/det
        return result

    v = complete(params[2:4])
    w = complete((D(0), params[4]))
    coeff = [ar[0]*ar[0]+ai[0]*ai[0], ar[1]*ar[1]+ai[1]*ai[1],
             ar[0]*ar[1]+ai[0]*ai[1], ai[0]*ar[1]-ar[0]*ai[1]]
    eps2 = eps*eps
    even = [vj*vj+(wj*wj)*eps2 for vj, wj in zip(v, w)]
    even += [v[j]*v[k]+(w[j]*w[k])*eps2 for j, k in PAIRS]
    odd = [w[j]*v[k]-v[j]*w[k] for j, k in PAIRS]
    return [c*p for p_set in (even, odd) for c in coeff for p in p_set]


def target(q, eps):
    # If s=-q e + eps*n, where n_t=z_t conjugate(z_0), the two
    # Schur terms are ss*/p_h. Cancel epsilon analytically before
    # computing the odd coordinates divided by epsilon.
    z = [Z_FULL[t] for t in TS]
    z0 = Z_FULL[0]
    n = [v*z0.conj() for v in z]
    even, odd = [], []
    for d in (1, F(1, 4)):
        p0 = d-q
        p = p0+eps*z0.norm()
        assert p.l > 0
        zero_update = q+q*q/p0

        def delta(j, k):
            return ((z[j]*z[k].conj()) + q*q*z0.norm()/(p*p0)
                    + (n[j]+n[k].conj())*(q/p)
                    - (n[j]*n[k].conj())*(eps/p))

        even.extend([d-zero_update+eps*delta(j, j).r for j in range(4)])
        even.extend([-zero_update+eps*delta(j, k).r for j, k in PAIRS])
        odd.extend([delta(j, k).i for j, k in PAIRS])

    even += [I(F(-t*t, 100)) for t in TS] + [I()]*6
    even += [I(F(t, 100)) for t in TS] + [I()]*6
    return even + odd + [I()]*12


def support_constraint(parity, wr, wi):
    # Four input Hermitian basis matrices, in coordinate order.
    inputs = (
        ((0, 0, Z(1)),),
        ((1, 1, Z(1)),),
        ((0, 1, Z(1)), (1, 0, Z(1))),
        ((0, 1, Z(0, 1)), (1, 0, Z(0, -1))),
    )
    if parity == "even":
        outputs = [((j, j, Z(1)),) for j in range(4)]
        outputs += [((j, k, Z(1)), (k, j, Z(1))) for j, k in PAIRS]
    else:
        outputs = [((j, k, Z(0, 1)), (k, j, Z(0, -1))) for j, k in PAIRS]

    columns = []
    for P in inputs:
        for H in outputs:
            dest = [Z() for _ in range(8)]
            for h, i, v in P:
                for j, k, w in H:
                    dest[4*h+j] += v*w*Z(wr[i][k], wi[i][k])
            columns.append([z.r for z in dest]+[z.i for z in dest])

    constraints = list(map(list, zip(*columns)))
    if parity == "odd":
        moments = [[F(t**degree)/DELTA[t] for t in TS] for degree in range(3)]
        for i in range(4):
            for l, h in combinations(range(3), 2):
                cross = [I(moments[l][j]*moments[h][k]-moments[l][k]*moments[h][j])
                         for j, k in PAIRS]
                constraints.append([I()]*(6*i)+cross+[I()]*(6*(3-i)))
    return constraints


def certify_rank(matrix, rank):
    # Complete pivoting. Each nonzero interval pivot certifies one rank.
    for k in range(rank):
        _, a, b = max((max(v.l, -v.u), i, j)
                      for i, row in enumerate(matrix[k:], k)
                      for j, v in enumerate(row[k:], k))
        matrix[k], matrix[a] = matrix[a], matrix[k]
        for row in matrix:
            row[k], row[b] = row[b], row[k]
        pivot = matrix[k][k]
        assert pivot.l*pivot.u > 0
        for row in matrix[k+1:]:
            ratio = row[k]/pivot
            for j in range(k+1, len(row)):
                row[j] -= ratio*matrix[k][j]


def evaluate(values, eps, wr, wi):
    atoms = [atom(chart, [D(x) for x in values[5*j:5*j+5]], eps, wr, wi)
             for j, chart in enumerate(CHARTS)]
    return [sum(term[i].x for term in atoms) for i in ROWS]


def jacobian(values, eps, wr, wi):
    columns = []
    for i in COLS:
        j, h = divmod(i, 5)
        values_j = [D(x, int(k == h)) for k, x in enumerate(values[5*j:5*j+5])]
        column = atom(CHARTS[j], values_j, eps, wr, wi)
        columns.append([column[r].d for r in ROWS])
    return list(map(list, zip(*columns)))


def inverse_rational(matrix):
    # Invert rational midpoints. The resulting preconditioner is exact.
    n = len(matrix)
    A = [[v.mid() for v in row]+[F(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for k in range(n):
        pivot = max(range(k, n), key=lambda t: abs(A[t][k]))
        A[k], A[pivot] = A[pivot], A[k]
        d = A[k][k]
        assert d != 0
        A[k] = [v/d for v in A[k]]
        for i in range(n):
            if i != k:
                factor = A[i][k]
                A[i] = [a-factor*b for a, b in zip(A[i], A[k])]
    return [row[n:] for row in A]


def certify():
    q, wr, wi = witness_data()
    certify_output_phase(q)
    certify_rank(support_constraint("even", wr, wi), 15)
    certify_rank(support_constraint("odd", wr, wi), 16)
    print("Support dimension upper bounds = 25 even + 8 scaled odd.")

    eps = I.box(0, I(EPS_MAX).u)
    center = list(map(I, CENTER))
    midpoint_jac = jacobian(center, I(EPS_MAX), wr, wi)
    L = [[I(x) for x in row] for row in inverse_rational(midpoint_jac)]
    radius = F(1, 10**7)
    directed_radius = I(radius).u
    box = [x+I.box(-directed_radius, directed_radius) if i in COLS else x
           for i, x in enumerate(center)]
    assert all(box[5*j+2].l > 0 for j in range(7))
    J = jacobian(box, eps, wr, wi)
    center_value = evaluate(center, eps, wr, wi)
    rhs = target(q, eps)
    residual = [x-rhs[r] for x, r in zip(center_value, ROWS)]
    center_bound = F(max(sum(l*v for l, v in zip(row, residual)).abs_units()
                         for row in L), S)/radius
    derivative_bound = max(F(sum((sum(l*x for l, x in zip(row, col))-int(i == j)).abs_units()
                                 for j, col in enumerate(zip(*J))), S)
                           for i, row in enumerate(L))
    center_limit = F(67341151, 100000000)
    derivative_limit = F(20415161, 100000000)
    assert center_bound <= center_limit
    assert derivative_bound <= derivative_limit
    assert center_limit + derivative_limit < 1
    print("Center and derivative bounds =", center_limit, derivative_limit)
    print("A seven-product Schur remainder is certified for every 0 <= epsilon <= 1e-8.")


if __name__ == "__main__":
    certify()

~~~

## 追加锚（本行以下为增补区）

## Appendix A. Thirteen pure preparations

**Proposition A.1 (A rank-two effect and twelve rank-one effects).** For every real $0\le\varepsilon\le10^{-8}$, $J_\varepsilon$ from Theorem 1.1 has a POVM realization with thirteen distinct pure preparations, one rank-two effect, and twelve rank-one effects. Its least number $m$ of outcomes with arbitrary-rank effects satisfies $10\le m\le13$ on this closed interval. Its pure-product length and its rank-one outcome minimum are both exactly fourteen.

### A.1. Equal inverse quadratics and the output pivot

Use the notation of Section 1 and first eliminate the $A=0$ input pivot. In output grouping the scaled core is

$$
 K_\varepsilon=\bigoplus_t F(t)-q\mathcal E\mathcal E^\dagger+\varepsilon Z Z^\dagger,\qquad
 (\mathcal E a)_t=a,\qquad (Za)_t=z_t a .
$$

On the input-transposed side replace $F(t)$ by $\overline{F(t)}$ and keep both updates. Write $G(t)=F(t)^{-1}$, $g=(r,1)^{\mathsf T}$, and $v=(1,-r/4)^{\mathsf T}$. The kernels on the two sides are spanned by $k_t=G(t)g$ and its conjugate, as in Section 1.1. In scaled coordinates $w=v\otimes f_0$ belongs to both supports because $k_0=(r,4)^{\mathsf T}$. The moments of $z_t/\Delta(t)$ in Section 1.1 give

$$
 \sum_t z_t G(t)=\sum_t\overline{z_t}G(t)=0
$$

and the two identities also hold for $\overline{G(t)}$. In particular $\operatorname{ran} Z$ lies in both supports.

Let $\mu=\lambda_{\min}(M)$, $\alpha=(1/q-\mu)^{-1}$, and $h_*=G(0)v=(1,-r)^{\mathsf T}$. Since $h_*$ is perpendicular to $g$, $Mh_*=\mu h_*$. Then

$$
 y_t=G(t)(\mathbf 1_{t=0}v+\alpha h_*),\qquad Y_t=z_t G(t)
$$

solve $K_0 y=w$ and $K_0Y=Z$. Indeed $\sum_t y_t=\alpha h_*/q$ and $\sum_tY_t=0$. Replacing $G$ by $\overline G$ gives solutions for $K_0^\Gamma$. Subtracting kernel components to obtain the pseudoinverse solutions preserves contractions against $w$ and $Z$. On either side these contractions are

$$
 \begin{aligned}
 w^\dagger K_0^+w &=1+r^2/4+\alpha(1+r^2),\\
 Z^\dagger K_0^+w &=\overline{z_0}h_*,\\
 Z^\dagger K_0^+ Z &=\Lambda
 =\begin{pmatrix}1249/500&349/5000\\349/5000&1249/125\end{pmatrix}.
 \end{aligned}
$$

Here $\Lambda=\sum_t|z_t|^2G(t)$ is real by $G(-t)=\overline{G(t)}$ and $|z_{-t}|=|z_t|$. Inversion on the supports with the update $\varepsilon ZZ^\dagger$ gives

$$
 d_\varepsilon=w^\dagger K_\varepsilon^+w
 = w^\dagger(K_\varepsilon^\Gamma)^+w
 =1+r^2/4+\alpha(1+r^2)
  -\varepsilon |z_0|^2 h_*^{\mathsf T}(I_2+\varepsilon\Lambda)^{-1}h_*.
$$

On each support, congruence by the inverse positive square root sends the subtraction of $\tau w w^\dagger$ to subtraction of a positive rank-one matrix with sole nonzero eigenvalue $\tau d_\varepsilon$ from the identity. Thus $\tau=1/d_\varepsilon$ is the maximal coefficient on each side, with both ranks dropping from nine to eight. The product $ww^\dagger$ is fixed by input transpose.

The $t=0$ block after subtraction and the blocks coupling from $0$ to $t\in E=(-2,-1,1,2)$ are

$$
 P=F(0)+(-q+\varepsilon|z_0|^2)I_2-\tau vv^{\mathsf T},\qquad
 s_t I_2=(-q+\varepsilon z_t\overline{z_0})I_2 .
$$

Section A.4 gives $P_{11}>1/100$, $\det P>1/500$, and $P_{12}>0$, using indices $1,2$ in the scaled core. Hence $P$ is real positive definite with distinct eigenvalues. For an orthonormal real eigensystem $Pu_j=p_j u_j$ the two graph columns are

$$
 u_j\otimes\left(\sqrt{p_j} f_0+\sum_{t\in E}\frac{s_t}{\sqrt{p_j}}f_t\right),
 \qquad j=1,2.
$$

They realize the pivot $P$, the stated couplings, and the Schur correction $s_t\overline{s_u}P^{-1}$ for $t,u\in E$. Their real input factors make the correction compatible with input transpose. The tail

$$
 R_{tu}=\mathbf 1_{t=u}F(t)+(-q+\varepsilon z_t\overline{z_u})I_2
                -s_t\overline{s_u}P^{-1},\qquad t,u\in E,
$$

and $R^\Gamma$ are positive semidefinite of rank six by the two Schur congruences.

### A.2. Positive splitting and six product columns

Undo the input scaling with $L=D^{-1}=\operatorname{diag}(1,2)$. Write $\widehat R$ for the physical tail and $\widehat F=\bigoplus_{t\in E} LF(t)L$. Set $U=[e_E,z_E]$ and define $\mathcal U(a,b)_t=a+z_t b$ for $a,b\in\mathbb C^2$. This map is injective because the entries of $z_E$ are distinct. In output coefficient order $(e_E,z_E)$ followed by input order, put

$$
 d=(-q,\varepsilon\overline{z_0})^{\mathsf T},\qquad
 S=\operatorname{diag}(-q,\varepsilon)\otimes L^2
       -dd^\dagger\otimes LP^{-1}L,\qquad
 G_U=\mathcal U^\dagger\widehat F^{-1}\mathcal U .
$$

The identities $Ud=(s_t)_{t\in E}$ and $\widehat R=\widehat F+\mathcal U S\mathcal U^\dagger$ give the splitting

$$
 W=\widehat F-\mathcal U G_U^{-1}\mathcal U^\dagger,\qquad
 Q=G_U^{-1}+S,\qquad
 \widehat R=W+\mathcal U Q\mathcal U^\dagger.
$$

Under congruence by $\widehat F^{-1/2}$, $W$ becomes the orthogonal projection onto the complement of the range of $V=\widehat F^{-1/2}\mathcal U$. The other term becomes $VQV^\dagger$, supported on $\operatorname{ran}V$. The rank-six positive tail therefore gives $W\succeq0$ of rank four and $Q\succeq0$ of rank two.

Let $X=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. The input blocks of $G_U$ in output coefficient order are

$$
 G_U=\begin{pmatrix}M_E&-z_0 I_2\\-\overline{z_0}I_2&\Lambda_E\end{pmatrix},
 \quad
 M_E=\frac{311125}{77438}I_2+\frac{7795}{38719}X,\qquad
 \Lambda_E=\frac{1373}{1000}I_2+\frac{349}{10000}X .
$$

The diagonal blocks follow by summing $(LF(t)L)^{-1}$ and its $|z_t|^2$ multiples on $E$. The mixed block follows by the moment identity and $LF(0)L=I_2$. Diagonalizing $X$ shows that each input block of $G_U^{-1}$ belongs to $\operatorname{span}_{\mathbb C}\{I_2,X\}$. Thus $Q^\Gamma=Q$ because the input blocks of $S$ are symmetric as well. The Gram matrix built from $\widehat F^\Gamma$ is $G_U^\Gamma=G_U$, since $\mathcal U$ acts on output coefficients alone. The same projection argument therefore makes $W^\Gamma$ positive of rank four, and the lifted second piece is fixed by $\Gamma$.

In input order write $W=\begin{pmatrix}A_W&B_W\\B_W^\dagger&A_W\end{pmatrix}$. Its equal diagonal blocks follow from the equal diagonals of $LF(t)L$ and the input blocks of $G_U^{-1}$. The projection formula gives $\ker W=\widehat F^{-1}\operatorname{ran}\mathcal U$. If $A_W x=0$, positivity gives $(x,0)\in\ker W$, with the two entries understood as output vectors. Consequently $x$ and $D_-x$ lie in $\operatorname{ran}U$, where $D_-=\operatorname{diag}_{t\in E}((-t^2-it)/50)$. Direct expansion of the four-column determinant in row order $E$ gives

$$
 \det[e_E,z_E,D_-e_E,D_-z_E]=-\frac{3417397}{781250000}i .
$$

The two spans $\operatorname{ran}U$ and $\operatorname{ran}(D_-U)$ have trivial intersection. Hence $D_-x=0$ and $x=0$ because every entry of $D_-$ is nonzero. Thus $A_W\succ0$. The rank-four Schur identity gives $B_W^\dagger A_W^{-1}B_W=A_W$, so $A_W^{-1/2}B_W A_W^{-1/2}$ is unitary. For orthonormal eigenvectors $x_j$ with eigenvalues $\eta_j$, four columns whose projectors sum to $W$ are

$$
 (1,\overline{\eta_j})^{\mathsf T}\otimes A_W^{1/2}x_j,\qquad 1\le j\le4 .
$$


In input order write $Q=\begin{pmatrix}A_Q&B_Q\\B_Q^\dagger&D_Q\end{pmatrix}$. The invariance under $\Gamma$ gives $B_Q=B_Q^\dagger$. For $m_\pm,\ell_\pm$ the eigenvalues of $M_E,\Lambda_E$ on the two eigenspaces of $X$, put $\delta_\pm=m_\pm\ell_\pm-|z_0|^2$ and $p=(P^{-1})_{11}$. Inverting the two Gram blocks on those eigenspaces and compressing to the first input line gives

$$
 A_Q=\begin{pmatrix}a&z_0 c\\\overline{z_0}c&b\end{pmatrix},\qquad
 \begin{aligned}
 a&=\tfrac12\sum_{\pm}\ell_\pm/\delta_\pm-q-q^2 p,\\
 b&=\tfrac12\sum_{\pm}m_\pm/\delta_\pm+\varepsilon-\varepsilon^2|z_0|^2p,\\
 c&=\tfrac12\sum_{\pm}1/\delta_\pm+q\varepsilon p.
 \end{aligned}
$$

Section A.4 gives $a>3/50$ and $\det A_Q>1/10000$. Then $D_Q=B_Q A_Q^{-1}B_Q$ by the rank-two Schur identity. For orthonormal eigenvectors $y_j$ of the Hermitian matrix $A_Q^{-1/2}B_Q A_Q^{-1/2}$ with real eigenvalues $\lambda_j$, the two lifted columns are

$$
 (1,\lambda_j)^{\mathsf T}\otimes U A_Q^{1/2}y_j,\qquad 1\le j\le2 .
$$

Their projectors sum to $\mathcal U Q\mathcal U^\dagger$. These six products give the exact pure-product length of the rank-six physical tail.

### A.3. Physical preparations and effects

Embed the six physical tail inputs in the last two input lines and extend their outputs by zero at $t=0$. Apply $L$ to each graph input and to $\sqrt{\tau}v$ from the removed product and embed them there as well. The five first-pivot products from Section 1.1 complete the resulting fourteen rank-one terms. The first-pivot term at $t=0$ has input $e_0$ and the removed product has input $\sqrt{\tau}(0,Lv)^{\mathsf T}$. Their independent inputs and shared output $f_0$ give the single product

$$
 \bigl(e_0e_0^\dagger+\tau\,\iota(Lv)\iota(Lv)^\dagger\bigr)\otimes f_0 f_0^\dagger ,
 \qquad \iota(a)=(0,a_1,a_2)^{\mathsf T}.
$$


The four $W$ output vectors are independent by $A_W\succ0$, and the two lifted $Q$ vectors are independent by $A_Q\succ0$ and injectivity of $U$. Every nonzero product in $\operatorname{ran}W$ has output outside $\operatorname{ran}U$. Otherwise that product vector $\xi$ would lie in $\operatorname{ran}\mathcal U$ and be orthogonal to $\widehat F^{-1}\operatorname{ran}\mathcal U$, contradicting $\xi^\dagger\widehat F^{-1}\xi>0$. A product $a\otimes f_t$ for $t\in E$ in $\operatorname{ran}W$ would be orthogonal to $\widehat F^{-1}\mathcal U(b,0)$ for every $b\in\mathbb C^2$, forcing $a^\dagger(LF(t)L)^{-1}=0$. The lifted $Q$ output vectors belong to $\operatorname{ran}U$, which has no coordinate line because a linear combination of $e_E,z_E$ vanishing at three coordinates is zero. Both graph outputs have nonzero entries on $E$ and at $0$ since $\varepsilon\|z\|^2<q$. At any fixed position $t\in E$ the ratio of the $t$ entry to the $0$ entry is $s_t/p_j$, which distinguishes the two graph outputs. It follows that the shared $f_0$ line is the only coincidence among the fourteen products.

For each of the thirteen physical terms $Y_b\otimes bb^\dagger$ use $\sigma_b=bb^\dagger/\|b\|^2$ and $E_b=\|b\|^2(N^{-1/2}Y_bN^{-1/2})^{\mathsf T}$ as in Section 1.4. The effects sum to $I_3$ and have the same ranks as their physical input factors. Theorem 1.1 supplies $m\ge10$ on the closed interval. The fourteen products before combining and rank $14$ give exact pure-product length and rank-one outcome minimum $14$. $\square$

### A.4. Rational bounds on the closed interval

The check below uses exact rational endpoints. The characteristic polynomial of $M$ brackets its larger root between the two displayed rational values $x_0,x_1$, both above $M_{22}$. Since $\Lambda\succeq0$ and $\varepsilon\ge0$, the correction subtracted in $d_\varepsilon$ lies between zero and $\varepsilon |z_0|^2(1+r^2)$. The remaining bounds use the stated formulas for $P$ and $A_Q$ with positive denominators. The pivot inverse entry is $P_{22}/\det P$. Run the block with Python 3 and assertions enabled.

~~~python
from fractions import Fraction as F

assert __debug__
epsilon_max, weight = F(1, 10**8), F(9, 8)
m11, m12, m22 = (F(n, 77438) for n in (388563, 31180, 1554252))
x0, x1 = F("20.08168355"), F("20.08168356")

def characteristic(x):
    return (x - m11) * (x - m22) - m12**2

assert m22 < x0 < x1
assert characteristic(x0) < 0 < characteristic(x1)
q_lo, q_hi = 1 / x1, 1 / x0
r_lo, r_hi = m12 / (x1 - m11), m12 / (x0 - m11)
alpha_lo = 1 / (2*x1 - m11 - m22)
alpha_hi = 1 / (2*x0 - m11 - m22)
assert 0 < r_lo <= r_hi and 0 < alpha_lo <= alpha_hi
d_lo = 1 + r_lo**2/4 + alpha_lo*(1 + r_lo**2) - epsilon_max*weight*(1 + r_hi**2)
d_hi = 1 + r_hi**2/4 + alpha_hi*(1 + r_hi**2)
assert d_lo > 1
tau_lo, tau_hi = 1 / d_hi, 1 / d_lo

p11_lo = 1 - q_hi - tau_hi
p12_lo, p12_hi = tau_lo*r_lo/4, tau_hi*r_hi/4
p22_lo = F(1, 4) - q_hi - tau_hi*r_hi**2/16
p22_hi = F(1, 4) - q_lo + epsilon_max*weight - tau_lo*r_lo**2/16
det_lo = p11_lo*p22_lo - p12_hi**2
assert p11_lo > F(1, 100) and p12_lo > 0 and p22_lo > 0
assert det_lo > F(1, 500)
p_hi = p22_hi / det_lo

m = [F(311125, 77438) + sign*F(7795, 38719) for sign in (1, -1)]
ell = [F(1373, 1000) + sign*F(349, 10000) for sign in (1, -1)]
gram_dets = [u*v - weight for u, v in zip(m, ell)]
assert all(det > 0 for det in gram_dets)
a_lo = sum(v/det for v, det in zip(ell, gram_dets))/2 - q_hi - q_hi**2*p_hi
b_lo = sum(u/det for u, det in zip(m, gram_dets))/2 - epsilon_max**2*weight*p_hi
c_hi = sum(1/det for det in gram_dets)/2 + q_hi*epsilon_max*p_hi
assert a_lo > F(3, 50) and b_lo > 0
assert a_lo*b_lo - weight*c_hi**2 > F(1, 10000)
print("The t=0 pivot and first input block of Q are positive on [0, 1e-8].")
~~~
