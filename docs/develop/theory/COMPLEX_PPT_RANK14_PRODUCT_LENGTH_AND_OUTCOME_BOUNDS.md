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
## Appendix B. Arbitrary-rank effects and the retained-tail endpoint

Use the physical bases, witness $H_\varepsilon$, and normalized Choi state $J_\varepsilon$ of Theorem 1.1. A physical summand is $X\otimes bb^\dagger$ with $X\succeq0$ and $b\ne0$. One outcome pairs a nonzero POVM effect of arbitrary rank with a pure preparation. Effects on the same preparation line may be added when minimizing the number of outcomes. Section B.6 gives the physical normalization.

### B.1. Paired kernels and ten-outcome decompositions

Set $G(t)=F(t)^{-1}$ and define

$$
\begin{aligned}
h&=\operatorname{diag}(\Delta(t))(1,-4,6,-4,1)^{\mathsf T},&
w&=\operatorname{diag}(\Delta(t))(-1,2,0,-2,1)^{\mathsf T},\\
z&=c_hh+c_ww,& c_h&=(-1+i)/2,\qquad c_w=(1+i)/2,\\
k(t)&=G(t)(r,1)^{\mathsf T},&
g(t)&=\bigl(-t(k_1(t)+k_2(t))/10,\ k_1(t),\ k_2(t)/2\bigr)^{\mathsf T}.
\end{aligned}
$$

By the Schur reduction in Section 1.1, the kernels of $H_\varepsilon$ and $H_\varepsilon^\Gamma$ have respective generators with slices $g(t)$ and $\overline{g(t)}$. Let $G_{\rm full}$ have columns $g(t)$. Each positive product summand kills the corresponding kernel on both sides. The $H_\varepsilon$ side gives $XG_{\rm full}\overline b=0$. Conjugating the condition after input transpose gives $XG_{\rm full}b=0$. Thus

$$
XG_{\rm full}b=XG_{\rm full}\overline b=0. \tag{B.1}
$$

For real $b$, let $p_j(b)=\sum_t t^j b_t/\Delta(t)$. The last two coordinates of $G_{\rm full}b$ are

$$
r p_0/4+(p_2-i p_1)/100,\qquad
\bigl(p_0+r(p_2+i p_1)/100\bigr)/2.
$$

Their imaginary and real parts force $p_0=p_1=p_2=0$ when both coordinates vanish, since $0<r<1$. The first coordinate then equals $-(1+r)p_3/1000$. The Vandermonde equations through degree three leave the real line $\mathbb Rh$. Applying (B.1) to the real and imaginary parts shows that a rank-three effect must prepare $\mathbb Ch$. For an effect whose range is the whole last two physical input lines, the lower coordinates must vanish on both parts. The moment equations through degree two give $b\in\operatorname{span}_{\mathbb C}\{h,w\}$.

**Proposition B.1 (Ten-outcome structure).** For $0\le\varepsilon\le10^{-8}$, suppose $H_\varepsilon=\sum_{j=1}^{10}X_j\otimes b_j b_j^\dagger$ is a realization by ten nonzero terms. Put $L_{\rm in}=\operatorname{span}_{\mathbb R}\{I_3,A,B\}$, $Y=\operatorname{Tr}_{\rm in}H_\varepsilon$ and $a_j=\sqrt{\operatorname{tr}X_j}\,Y^{-1/2}b_j$. The real relation space of the projectors $a_ja_j^\dagger$ is one-dimensional. Its generator has full support, with five positive and five negative coefficients. The classes of $X_j/\operatorname{tr}X_j$ in $\operatorname{Herm}(3)/L_{\rm in}$ are the corresponding coefficients times a single nonzero class.

**Proof.** By Theorem 1.1 the ten preparation lines are distinct, since merging coincident ones would give fewer than ten outcomes. As in Section 1.5, $Y=3I_5+5C_\varepsilon\succ0$ and the $a_j$ form a Parseval frame. The matrices $C'=Y^{-1/2}C_\varepsilon Y^{-1/2}$ and $T'=Y^{-1/2}TY^{-1/2}$ belong to the real span of the frame projectors and have no common proper reducing subspace. Such a subspace would reduce $Y$ by $C'=(I_5-3Y^{-1})/5$. It would then reduce $C_\varepsilon$ and $T=Y^{1/2}T'Y^{1/2}$. The simple spectrum of $T$ forces a coordinate subspace, and every off-diagonal entry of $C_\varepsilon$ is nonzero.

Let $S$ be the union of the supports of all real relations among the frame projectors. For any real functional on $\operatorname{Herm}(3)$ annihilating $L_{\rm in}$, applying it to the input and whitening the output produces a relation with coefficients $f(X_j)/\operatorname{tr}X_j$. Thus $X_j\in L_{\rm in}$ outside $S$. Section 1.5 shows that any such effect with $b_j\notin\mathbb Ch$ lies on one of the rays generated by

$$
A,\qquad I_3+y_*A\pm\sqrt{100y_*}\,B,\qquad
y_*=(\sqrt{10001}-1)/200.
$$

Extend the values $(-y_*,1,0)$ on $(I_3,A,B)$ to a real linear functional $\psi$ on $\operatorname{Herm}(3)$. It is nonnegative on those rays, and $(\psi\otimes\mathrm{id})(H_\varepsilon)=C_\varepsilon-y_*I_5\prec0$.

If $S=\varnothing$, every effect lies in $L_{\rm in}$. Take any $0\ne\xi\in h^\perp$. Terms with preparation on $\mathbb Ch$ vanish on $\xi$ and all other terms have nonnegative $\psi$ value. This gives the direct contradiction

$$
0>\xi^\dagger(C_\varepsilon-y_*I_5)\xi
=\sum_{j=1}^{10}\psi(X_j)|b_j^\dagger\xi|^2\ge0.
$$

For nonempty $S$, one relation has support $S$ by avoidance of finitely many proper real hyperplanes. Let $k=|S|$, $K=\operatorname{span}_{\mathbb C}\{b_j:j\in S\}$ and $d=\dim K$. The two sign groups of the relation both span the whitened image of $K$, so $k\ge2d$. If $d\le3$, the same $\psi$ contradiction follows by choosing $0\ne\xi\in(K+\mathbb Ch)^\perp$. Hence $d\ge4$. The frame span gives $5\le d+10-k$. If equality holds with an outside column, factor the frame sum on $S$ into $d$ columns and adjoin the outside columns. The resulting square Parseval factor is unitary, so every outside column gives a common eigenline for $C',T'$. In particular $d=4,k=9$ is impossible.

If $d=4,k=8$, take $0\ne\xi\in K^\perp$. The $\psi$ inequality forces one of the two outside lines to be $\mathbb Ch$. Since $I_5,T,C_\varepsilon$ are linear combinations of the original output projectors, $\xi,T\xi,C_\varepsilon\xi$ all lie in the span of the two outside lines. In fact $\dim\operatorname{span}\{h,\xi,T\xi,C_\varepsilon\xi\}\ge3$ for every nonzero complex $\xi$, as follows.

Write $h=(h_2,h_1,h_0,h_1,h_2)^{\mathsf T}$ in increasing coordinate order and put

$$
\begin{aligned}
p&=(h_1-h_0,\ h_0-h_2,\ 2(h_2-h_1),\ h_0-h_2,\ h_1-h_0)^{\mathsf T},\\
o&=(h_1,-2h_2,0,2h_2,-h_1)^{\mathsf T}.
\end{aligned}
$$

The vector $p$ is orthogonal to $e,h,Th$, and $p^\dagger T^2h=-1165689/156250$. If $\xi$ is proportional to $h$, the modulus of the perturbation in $p^\dagger C_\varepsilon h$ is below $10^{-6}$, so $h,Th,C_\varepsilon h$ are independent. If $h,\xi$ are independent, it remains to consider $T\xi=\lambda\xi+\gamma_0h$. When $\gamma_0=0$, $\xi$ is a coordinate vector. The strictly negative real parts of the off-diagonal entries of $C_\varepsilon$ and the two signs of $h$ away from any one coordinate exclude $C_\varepsilon\xi\in\operatorname{span}\{h,\xi\}$. When $\gamma_0\ne0$, rescale to $\xi=(T-\lambda I_5)^{-1}h$, which is defined since every $h_t$ is nonzero. If $C_\varepsilon\xi\in\operatorname{span}\{h,\xi\}$, apply $T-\lambda I_5$ and test against $p,o$ to obtain

$$
\begin{aligned}
p^\dagger T^2h/100+\varepsilon(z^\dagger\xi)p^\dagger(T-\lambda I_5)z&=0,\\
-q(e^\dagger\xi)o^\dagger Te+\varepsilon(z^\dagger\xi)o^\dagger(T-\lambda I_5)z&=0.
\end{aligned}
$$

Here $o^\dagger Th=0$, $o^\dagger Te=3118/625$, $\|p\|<6$, $\|o\|<2$, $\|h\|<3$, $\|z\|<8/5$ and $\sum_t|h_t|<4$. Let $d_\lambda=\min_t|t-\lambda|$. For $d_\lambda\ge1/100$ and $|\lambda|\le10$, the perturbation in the first equality has modulus below $6\cdot10^{-4}$. For $|\lambda|>10$, the bound $(2+|\lambda|)/d_\lambda\le3/2$ gives modulus below $10^{-6}$. Both contradict $|p^\dagger T^2h|/100>7/100$. In the remaining case, the nearest coordinate of $\xi$ has modulus $\beta\ge124/5$, and the sum of the other moduli is below $400/99$. Thus $|e^\dagger\xi|>(4/5)\beta$ and $|z^\dagger\xi|<2\beta$. The two terms in the second equality have moduli above $16\beta/125$ and below $3\cdot10^{-7}\beta$, respectively. This proves the required dimension bound.

We must therefore have $d=5,k=10$. Each sign group of a full-support relation uses five columns. Whitening their common positive sum and incorporating the absolute coefficients gives two orthonormal bases. Every relation between the projectors of these bases corresponds to an operator diagonal in both bases. Its eigenvalues agree across each nonzero overlap of the bases. If the overlap graph were disconnected, the span of the whitened projectors would be block diagonal on its component subspaces. It contains the congruence images of $I_5,C',T'$. The image of $I_5$ is the inverse of the common positive sum used for whitening, so undoing the congruence would leave $C',T'$ block diagonal on those subspaces. The preceding irreducibility forces the graph to be connected. This proves uniqueness of the relation up to scale. Applying the functionals annihilating $L_{\rm in}$ now gives the asserted proportionality in the quotient. If the common class were zero, the same contraction on $h^\perp$ used for $S=\varnothing$ would contradict positivity of the contributions there. $\square$

### B.2. Maximal subtractions and rank-three effects

For a positive semidefinite matrix $P$ of rank $R$ and an injection $J$ from a $k$-dimensional domain into its support, let $D_J=J^\dagger P^+J\succ0$, with $P^+$ the Moore–Penrose inverse. For $X\succ0$ on the domain,

$$
P-JXJ^\dagger\succeq0 \quad\Longleftrightarrow\quad X^{-1}-D_J\succeq0,\qquad
\operatorname{rank}(P-JXJ^\dagger)=R-k+\operatorname{rank}(X^{-1}-D_J). \tag{B.2}
$$

Whitening the support gives $I-VXV^\dagger$ with $V=(P^+)^{1/2}J$ and $V^\dagger V=D_J$. On $\operatorname{ran}V$ the compressed operator is unitarily equivalent to $I-D_J^{1/2}XD_J^{1/2}$, whose inertia equals that of $X^{-1}-D_J$ by polar decomposition and congruence. Off $\operatorname{ran}V$ it is the identity. At the maximal choice $X=D_J^{-1}$, a supported vector $a$ belongs to the residual range exactly when $J^\dagger P^+a=0$. If the total input rank of a decomposition of $H_\varepsilon$ is fourteen, removing any rank-$k$ term leaves rank at most $14-k$ on both PPT sides, so (B.2) makes the term maximal on each side.

Let $L=\operatorname{diag}(1,2)$ and let $E$ embed $\mathbb C^2$ into the last two physical input lines by $Eu=(0,(Lu)_1,(Lu)_2)^{\mathsf T}$. Put

$$
F_{\rm full}(t)=I_3+(t^2/100)A+tB,\quad P_{\rm full}=\bigoplus_t F_{\rm full}(t),\qquad
J_b a=a\otimes b,\quad Z_b u=(Eu)\otimes b.
$$

Here $J_b,Z_b$ are embeddings on the physical input and its last two lines, respectively. The first Schur complement in $F_{\rm full}(t)$ is $LF(t)L$, so $P_{\rm full}\succ0$ and $E^\dagger F_{\rm full}(t)^{-1}E=G(t)$. The lower rows of $\operatorname{adj}F_{\rm full}(t)$ have degree at most three and $\det F_{\rm full}(t)=4\Delta(t)$. The moments of $h$ give $A\sum_t h_tF_{\rm full}(t)^{-1}=0$. For $b=z,\overline z$ we have $\sum_t b_tG(t)=0$ because $\Delta(t)G(t)$ has degree at most two. Thus $P_{\rm full}^{-1}J_h$ and $P_{\rm full}^{-1}Z_b$ for $b=z,\overline z$ solve the corresponding $H_0$ inverse equations from $H_0=P_{\rm full}-qA\otimes ee^\dagger$. The embeddings lie in the support, and contracting these solutions against supported columns gives the same pairings as $H_0^+$.

**Theorem B.2 (Restrictions on rank-three effects).** At $\varepsilon=0$ the maximal term on $\mathbb Ch$ is $X_h\otimes hh^\dagger$ with $X_h=(J_h^\dagger H_0^+J_h)^{-1}$. Its subtraction leaves a PPT operator of rank eleven on each side. Every term of any positive product decomposition of that residual has input rank one, so a realization containing the maximal term requires at least twelve outcomes. For every $0<\varepsilon\le10^{-8}$, a realization with any rank-three effect has total effect rank at least sixteen.

**Proof at zero.** The residual $R_0=H_0-X_h\otimes hh^\dagger$ has rank eleven by (B.2). Since $H_0^\Gamma=\overline{H_0}$ and $h$ is real, $R_0^\Gamma=\overline{R_0}$. For a real output vector $b$, the additional condition for a product input to survive the subtraction is annihilation by

$$
M(b)=4\sum_t h_t b_t F_{\rm full}(t)^{-1}.
$$

Indeed take the adjoint of the inverse solution for $J_h$ and contract against the supported product. For a complex output $b$, the two PPT sides give the annihilation conditions for $M(b)$ and $M(\overline b)$ by the same calculation and conjugation on the second side. If an input range has dimension at least two, choose a nonzero real part or imaginary part of its preparation and call it $b$. Its input range is annihilated by the Hermitian $M(b)$ and orthogonal to $G_{\rm full}b$ by (B.1). Thus $M(b)$ has rank at most one, and when its rank is one, $G_{\rm full}b$ must lie in its range.

Set $m_j=\sum_t h_tb_tt^j/\Delta(t)$ for $0\le j\le4$. Direct expansion gives

$$
M(b)=
\begin{pmatrix}
m_0+31m_2/625+m_4/2500 & -m_3/250-im_2/250-m_1/10 & -m_3/500+im_2/500-m_1/5\\
-m_3/250+im_2/250-m_1/10 & m_0 & (m_2-im_1)/50\\
-m_3/500-im_2/500-m_1/5 & (m_2+im_1)/50 & m_0
\end{pmatrix}.
$$

If $m_0=0$, the lower rows and columns vanish since a rank-one Hermitian matrix is a real multiple of a projector. Thus $m_1=m_2=m_3=0$, and the four Vandermonde moments give $b\propto e$. For $b\ne0$, $M(b)$ is then a nonzero multiple of the first-coordinate projector. But the last coordinate of $G_{\rm full}e$ is $\sum_t(1+rt^2/100)/(2\Delta(t))>0$.

For $m_0\ne0$, scale to $m_0=1$ and put $(y,v,s)=(m_1,m_2,m_3)$. The lower $2\times2$ minor and the equation $M_{20}-M_{21}M_{10}=0$ in zero-based input indices give

$$
y^2+v^2-2500=0,\qquad
2sv-50s+52yv-5000y=0,\qquad
2sy+50y^2-2v^2-50v=0.
$$

Their rational lexicographic Gröbner basis in $(s,y,v)$ is $(s-yv,\ y^2-v,\ v^2+v-2500)$. The top-left minor then gives $m_4=2500-v$. In particular $0<v<50$ and $y\ne0$. Column one generates the rank-one range and its last two entries are $(1,(v+iy)/50)$. Write the lower coordinates of $G_{\rm full}b$ as $(L_1,L_2/2)$ with $L_1=rp_0/4+(p_2-ip_1)/100$ and $L_2=p_0+r(p_2+ip_1)/100$. For the Vandermonde matrix $V_t=(t^j)_{j,t}$ with $0\le j\le4$, the moment vector $(p_j)_j$ is $V_t\operatorname{diag}(1/h_t)V_t^{-1}(m_j)_j$. Reducing the imaginary part of $L_2/2-(v+iy)L_1/50$ by the basis gives

$$
\frac{129521r y(3v-1252)}{15487600},
$$

which is nonzero. Both cases contradict the range condition. The rank-eleven residual therefore needs at least eleven rank-one outcomes in any realization.

**Proof for positive $\varepsilon$.** Put

$$
\Lambda=\sum_t |z_t|^2G(t)=
\begin{pmatrix}1249/500&349/5000\\349/5000&1249/125\end{pmatrix},\qquad
U_\varepsilon=(I_2+\varepsilon\Lambda)^{-1}.
$$

On the conjugated $\Gamma$ side the physical matrix is $H_0+\varepsilon Z_{\overline z}Z_{\overline z}^\dagger$. Since $h$ is real, the subtracted input effect there is the same $X$ as on the original side. Both update compressions equal $\Lambda$. With $V=Z_z^\dagger H_0^+J_h$ and $V_-=Z_{\overline z}^\dagger H_0^+J_h$, Woodbury on the common support gives the difference of inverse compressions to $J_h$ as

$$
D_+-D_-=-\varepsilon P_\varepsilon,\qquad
P_\varepsilon=V^\dagger U_\varepsilon V-V_-^{\dagger} U_\varepsilon V_-.
$$

The exact arithmetic gives $\|\Lambda\|<11$, $\|V\|,\|V_-\|<8$, $\|P_0\|<6$, $\det P_0<-1$, $(P_0)_{00}>0$ and $(P_0)_{11}<0$. Thus $P_0$ has two positive eigenvalues and one negative eigenvalue, all with modulus exceeding $1/36$. The uniform bound $\|P_\varepsilon-P_0\|\le128\cdot11\,\varepsilon<1/36$ preserves the inertia.

By (B.1) any rank-three term has preparation $\mathbb Ch$, with its scale absorbed in $X\succ0$. For $A_\pm=X^{-1}-D_\pm$, both are positive semidefinite and $A_+-A_-=\varepsilon P_\varepsilon$. The form of $A_+$ is strictly positive on the positive eigenspace of $P_\varepsilon$, giving $\operatorname{rank}A_+\ge2$. On the negative eigenspace the same argument gives $\operatorname{rank}A_-\ge1$. The original-side residual thus has rank at least thirteen by (B.2). Its effect ranks sum to at least thirteen and the removed effect contributes three. $\square$

### B.3. The last two physical input lines

**Theorem B.3 (The maximal effect at $z$).** For $0<\varepsilon\le10^{-8}$, a realization of total effect rank fourteen can have at most one rank-two effect with range equal to the last two physical input lines. If present, its preparation is $\mathbb Cz$ and the physical term is

$$
Q_z(\varepsilon)=Z_z(\Lambda^{-1}+\varepsilon I_2)Z_z^\dagger. \tag{B.3}
$$

For every $0\le\varepsilon\le10^{-8}$, subtracting (B.3) gives the same PPT residual, of rank twelve on both sides. On the closed interval, a ten-outcome realization containing (B.3) has total effect rank at least sixteen.

**Proof.** By (B.1), write the preparation of a rank-two effect on the last two physical input lines as $b=uh+vw$. For $a,b$ in that same output plane define $S(a,b)=\sum_t\overline a_t b_t G(t)$. Since $\sum_t b_tG(t)=0$, the inverse compression $Z_a^\dagger H_0^+Z_b$ equals $S(a,b)$. The matrices $H=S(h,h)$ and $W=S(w,w)$ are real symmetric, and

$$
S(h,w)=S(w,h)=i\gamma J_2,\qquad
\gamma=1559/31250,\qquad J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

Each of $H,W,\Lambda$ has lower diagonal entry four times the upper one. The determinant $H_{22}W_{12}-W_{22}H_{12}=3497067/7812500$ in one-based indices gives linear independence of $H,W$. Parity gives $S(z,h)=\overline{c_h}(H-\gamma J_2)$ and $S(z,w)=\overline{c_w}(W+\gamma J_2)$. Replacing $z$ by $\overline z$ conjugates the scalar factors and reverses the signs of the skew parts.

Set $a=u\overline{c_h}$, $d=v\overline{c_w}$ and $\mathcal L_b=S(z,b)=aH+dW+\gamma(d-a)J_2$. Then $S(\overline z,\overline b)=\mathcal L_b^\dagger$, and $S(b,b)=S(\overline b,\overline b)$ because the mixed coefficient is $2\operatorname{Re}(\overline u v)$. At total rank fourteen, (B.2) forces the original and conjugated partial-transpose inverse compressions to agree. For positive $\varepsilon$, Woodbury reduces this equality to

$$
\mathcal L_b^\dagger U_\varepsilon\mathcal L_b
=\mathcal L_b U_\varepsilon\mathcal L_b^\dagger.
$$

Thus $U_\varepsilon^{1/2}\mathcal L_b U_\varepsilon^{1/2}$ is normal. The traceless parts of $U_\varepsilon^{1/2}H U_\varepsilon^{1/2}$ and $U_\varepsilon^{1/2}W U_\varepsilon^{1/2}$ are real-linearly independent. A dependence would make a real linear combination of $H,W$ proportional to $I_2+\varepsilon\Lambda$, whose diagonal entries violate the four-to-one relation for any nonzero multiple.

The traceless part of a normal $2\times2$ matrix is a complex scalar times a Hermitian matrix by unitary diagonalization. In this case its symmetric traceless part is a combination of the two independent real symmetric matrices with coefficients $a,d$. These coefficients have a common phase because after division by the scalar the symmetric part of a Hermitian matrix is real. After the same division, the skew part is real skew symmetric, which can be Hermitian only if it vanishes. It follows that $a=d$. Conversely $a=d$ makes the matrix a scalar times a real symmetric matrix. Because $|c_h|=|c_w|\ne0$, this condition is equivalent to $b\propto z$.

At $z$, the paired kernels constrain every effect to the last two physical input lines. The lower coordinates of both kernel contractions vanish, and at least one contraction is nonzero since $z\notin\mathbb Ch$. Woodbury gives the compression $\Lambda(I_2+\varepsilon\Lambda)^{-1}$ on both sides, so (B.2) gives the unique maximal term (B.3). A further rank-two term there would contradict maximality. Since the update of $H_\varepsilon$ is $\varepsilon Z_z Z_z^\dagger$, the residual is independent of $\varepsilon$, including zero. Its rank on each side follows from (B.2). A realization of total effect rank fourteen including (B.3) is therefore equivalent to a total-rank-twelve realization of that residual together with (B.3).

If a ten-outcome realization contains (B.3), Proposition B.1 puts every input factor in $L_{\rm in}+\mathbb R X_z$, where $X_z=E(\Lambda^{-1}+\varepsilon I_2)E^\dagger$. This matrix is real with zero first row and nonzero lower off-diagonal entry. Its class modulo $L_{\rm in}$ is nonzero because the only lower off-diagonal contribution in $L_{\rm in}$ is purely imaginary. An effect in this span with $X_{00}=x>0$ has first row $(x,s/10,s/5)$ for real $s$. If it had rank one, its lower off-diagonal entry would be real, forcing $s=0$ since the $sB$ term alone supplies its imaginary part. Rank one would then require $X=xe_0e_0^\dagger$. Its zero lower off-diagonal entry would force the coefficient of $X_z$ to vanish, and $xI_3+yA$ cannot have both lower diagonal entries zero when $x>0$. At least five terms have $X_{00}>0$ because their weighted output projectors sum to $I_5$. They each have rank at least two, and (B.3) is an additional rank-two effect. Ten outcomes then have rank sum at least $10+6=16$. $\square$

### B.4. Exact endpoint length with the four weighted tail summands

Define the prescribed products using the endpoint $\varepsilon=0$. Let $K_0$ be the scaled rank-nine Schur remainder of Section 1.1. Let $\jmath_b u=u\otimes b$ into its two-input space, $v_0=(1,-r/4)^{\mathsf T}$, $a_0=v_0\otimes f_0$ and $d_0=a_0^\dagger K_0^+a_0$. The inverse compression on $\jmath_w$ is $W$ from Section B.3. To see this, the weighted moments give $\sum_t w_tG(t)=0$ and hence the slices $w_tG(t)u$ solve $K_0x=\jmath_w u$. Their $t=0$ slice is zero, yielding $a_0^\dagger K_0^+\jmath_w=0$. Subtracting

$$
d_0^{-1}a_0a_0^\dagger+\jmath_w W^{-1}\jmath_w^\dagger
$$

removes orthogonal inverse-support projections of ranks one and two. The remaining positive operator has rank six and the same positive $t=0$ pivot as Appendix A at zero, since $w_0=0$. Its couplings from $t=0$ to each other coordinate are $-qI_2$. Eliminating the pivot with two product columns leaves a rank-four positive tail on $E_{\rm out}=(-2,-1,1,2)$.

Let $e_E$ be the all-ones vector on these four coordinates, extended by zero at $t=0$ when used on the full output. After returning to physical input coordinates with $L$, put $\widehat F(t)=LF(t)L$ and

$$
M_E=\sum_{t\in E_{\rm out}}\widehat F(t)^{-1},\qquad
W_E=\sum_{t\in E_{\rm out}}w_t^2\widehat F(t)^{-1}.
$$

The tail differs from $\bigoplus_{t\in E_{\rm out}}\widehat F(t)$ by a term supported on the two coefficient directions $e_E,w|_{E_{\rm out}}$ for each input coordinate. The mixed Gram block is zero by the moments of $w$. Whitening gives the identity on the four-dimensional orthogonal complement of the whitened coefficient directions. The tail is positive of rank four, so whitening gives exactly the projection onto that complement. On undoing the whitening its physical blocks are

$$
\widehat R(t,u)=\mathbf1_{t=u}\widehat F(t)-M_E^{-1}-w_tw_uW_E^{-1}.
$$

In input-block order write $\widehat R=\begin{pmatrix}P_R&Q_R\\Q_R^\dagger&P_R\end{pmatrix}$. The diagonal blocks agree by parity in $M_E,W_E$ and the equal diagonals of $\widehat F(t)$. If $P_Rx=0$, then $(x,0)$ is in the kernel of $\widehat R$. Multiplying by the reference $\bigoplus_t\widehat F(t)$ puts both $x$ and $D_-x$ in $\operatorname{span}\{e_E,w|_{E_{\rm out}}\}$, where $D_-(t)=2(-it-t^2)/100$. The determinant of $[e_E,w,D_-e_E,D_-w]$ restricted to $E_{\rm out}$ is $-7365061/1953125000$, and $D_-$ is invertible there. Thus $x=0$ and $P_R\succ0$. Rank four makes $P_R^{-1/2}Q_RP_R^{-1/2}$ unitary. Take an orthonormal eigenbasis $(x_j)_{j=1}^4$ with eigenvalues $\eta_j$. Let $b_j=P_R^{1/2}x_j$ extended by zero at $t=0$, and let $\iota(u)=(0,u_1,u_2)^{\mathsf T}$ embed the physical last two input coordinates. Define the four weighted PSD products by

$$
u_j=\iota\bigl((1,\overline{\eta_j})^{\mathsf T}\bigr),\qquad
\Pi_j=(u_ju_j^\dagger)\otimes(b_jb_j^\dagger),\qquad 1\le j\le4. \tag{B.4}
$$

The spectral resolution gives $\sum_j\Pi_j=\widehat R$ embedded in the physical space. The four $b_j$ are independent. The weights in (B.4) are fixed by the orthonormal eigenvectors and $P_R^{1/2}$, or equivalently by the exactly specified matrices in the tail. Section B.7 verifies the eigenvalues are simple.

**Theorem B.4 (Twelve outcomes with the four weighted tail subterms retained).** Among realizations of $H_0$ in which each of the four prescribed weighted PSD products $\Pi_j$ in (B.4) occurs as a positive subterm, the minimum number of outcomes is twelve. For each $j$, the term on $\mathbb C b_j$, after grouping any outcomes on that line, must dominate the entire specified $\Pi_j$ in positive semidefinite order, with its original weight. In the representation $X_j\otimes b_jb_j^\dagger$ using the fixed vector $b_j$ of (B.4), this is the condition $X_j-u_ju_j^\dagger\succeq0$. The first Schur pivot and the ranks of the remaining effects are unrestricted. The same minimum holds for the normalized channel with the four corresponding weighted subterms retained.

**Proof.** Put $H_{\rm rem}=H_0-\sum_{j=1}^4\Pi_j$ and $U'=\operatorname{span}_{\mathbb C}\{f_0,e_E,w\}$. In first-input block order $H_{\rm rem}$ still has pivot $I_5$ and couplings $d_1T,d_2T$ for $(d_1,d_2)=(1/10,1/5)$. Its Schur complement $K_{\rm rem}$ has rank five and output support in $U'$. Indeed the scaled Schur remainder after deleting the rank-four tail is the sum of the rank-two term at $w$, the canonical subtraction at $f_0$, and the two products from the positive $t=0$ pivot. The output couplings of those pivot products are constant on $E_{\rm out}$. The four remaining summands have ranks at most two, one, one and one, respectively. Since deleting a rank-four operator from the rank-nine remainder leaves rank at least five, the Schur complement has rank five. Undoing the Schur congruence and the input scaling gives $\operatorname{rank}H_{\rm rem}=10$.

For any supported product $a\otimes b$, the first Schur congruence gives

$$
(a_1b-a_0d_1Tb,\ a_2b-a_0d_2Tb)\in\operatorname{ran}K_{\rm rem}, \tag{B.5}
$$

where $a_0,a_1,a_2$ now denote physical input coordinates. Suppose $b$ is on one of the four retained lines. The independence checks below give $b\notin U'$, so $a_0\ne0$. Reducing the two components of (B.5) modulo $U'$ yields $a_1/(a_0d_1)=a_2/(a_0d_2)=\lambda$ and $(T-\lambda I_5)b=\mu e_E+\nu w$, since $b$ is supported on $E_{\rm out}$. Scale the last input by $\operatorname{diag}(1,1/2)$ and pair (B.5) with the inherited kernel of $K_0$, whose slices are $k(t)$. The scaled direction $(d_1,d_2/2)^{\mathsf T}=(1,1)^{\mathsf T}/10$ has zero contraction at $w$ by the moments. At $e_E$ its contraction is strictly positive because both real parts of $k(t)$ are positive and the imaginary parts cancel in pairs. Hence $\mu=0$. A retained line could recur only if $\operatorname{rank}[w,b,Tb]\le2$.

The $b_j$ are eigenvectors of $Q_RP_R^{-1}$, which is similar to the unitary used in (B.4). Its characteristic polynomial is

$$
f(\eta)=\eta^4+\frac{3183409}{36825305}(\eta^3+\eta)+\frac{510072654}{4603163125}\eta^2+1.
$$

Let $b(\eta)$ be the first column of $\operatorname{adj}(\eta I_4-Q_RP_R^{-1})$. The minors of $[e_E,w,b(\eta)]$ and $[w,b(\eta),Tb(\eta)]$ on the three rows $(-2,-1,1)$ each have gcd one with $f$ over $\mathbb Q(i)$, and $f$ is squarefree. Section B.7 reproduces the polynomial and the gcd checks from the physical blocks. At each root, $b(\eta)$ is a nonzero eigenvector and both minors are nonzero. Thus each $b_j$ is outside $U'$ and $\operatorname{rank}[w,b_j,Tb_j]=3$. No retained line can occur in a positive decomposition of $H_{\rm rem}$. In particular after grouping coincident preparations, any additional positive part of an effect retaining $\Pi_j$ would give a residual term on that same line. Its full effect must equal the prescribed one.

It remains to bound the ranks in $H_{\rm rem}$. If an input range of dimension at least two contains a direction with nonzero first coordinate, it also contains a nonzero direction with first coordinate zero. Applying (B.5) to both gives $b,Tb\in U'$. The determinant of $[e_E,w,Te_E,Tw]$ on $E_{\rm out}$ is $3880351/781250$, so $b\propto f_0$. On that line the inherited two-input scaled kernel slice is $(r,4)^{\mathsf T}$. The directions with zero first coordinate have dimension at most one, so the effect has rank at most two.

If the input range is the last two physical lines and has rank two, (B.5) again gives $b\in U'$. Contracting the inherited scaled kernel with $f_0$ and $e_E$ gives the real vectors $(r,4)^{\mathsf T}$ and $(r,1)^{\mathsf T}/q-(r,4)^{\mathsf T}$. They are independent since $r>0$. The contraction at $w$ is zero, so the only preparation line in this case is $\mathbb C w$. The effects on the other lines have rank one, and grouping at either exceptional line gives rank at most two there. If the residual uses $m_{\rm rem}$ distinct lines, its total rank contribution is therefore at most $m_{\rm rem}+2$. Its rank ten forces $m_{\rm rem}\ge8$, in addition to the four prescribed preparations.

For attainment, reassemble the four tail products, the grouped rank-two term at $w$, the two positive $t=0$ pivot products and the five original first-pivot products. Join the positive canonical subtraction $d_0^{-1}a_0a_0^\dagger$, lifted back to physical input coordinates, to the original product at $f_0$. This gives at most twelve outcomes and includes the four specified weighted summands. The lower bound gives exactly twelve. The normalized channel has the same count by the invertible correspondence in Section B.6. $\square$

### B.5. Thirteen preparations fixed over the closed interval

**Proposition B.5 (A common set of thirteen pure preparations).** For every $0\le\varepsilon\le10^{-8}$, the physical witness has an exact realization using thirteen distinct fixed preparation lines, twelve rank-one effects and the rank-two term (B.3). Its five original first-pivot product columns and seven additional product columns are fixed. All parameter dependence of the physical input factors is in (B.3). After normalization the same thirteen pure preparations work on the whole interval.

**Proof.** Extract the five original products $(1,t/10,t/5)^{\mathsf T}\otimes f_t$. The remainder is on the last two physical input lines. In scaled coordinates the inverse compression of the rank-nine Schur remainder on $\jmath_z$ is $\Lambda(I_2+\varepsilon\Lambda)^{-1}$. Indeed the slices $z_tG(t)u$ solve $K_0x=\jmath_z u$ by the moments of $z$, and Woodbury gives the stated compression. Thus (B.3) removes two inverse-support directions, leaving a rank-seven remainder independent of $\varepsilon$. In physical coordinates let $j_b u=u\otimes b$, $\widehat F=\bigoplus_t LF(t)L$, $M_e=L^{-1}ML^{-1}$ and $M_z=L^{-1}\Lambda L^{-1}$. The rank-seven residual is

$$
\begin{aligned}
R&=\widehat F-qj_e L^2j_e^\dagger-j_z L\Lambda^{-1}L j_z^\dagger
  =W_0+j_e(M_e^{-1}-q L^2)j_e^\dagger,\\
W_0&=\widehat F-j_eM_e^{-1}j_e^\dagger-j_zM_z^{-1}j_z^\dagger.
\end{aligned}
$$

The mixed Gram $j_e^\dagger\widehat F^{-1}j_z$ vanishes by the moments. Whitening by $\widehat F^{-1/2}$ makes $W_0$ the projection off the four independent columns of the two embeddings. Thus $W_0$ is positive of rank six. The other term, in the complementary four-dimensional space after whitening, is positive of rank one because $R$ is positive of rank seven. This gives one fixed product with preparation $e$.

In input-block order $W_0=\begin{pmatrix}P&Q\\Q^\dagger&P\end{pmatrix}$ since $LF(t)L$ and both Gram blocks and their inverses have equal diagonals. The projection formula gives $\ker W_0=\widehat F^{-1}\operatorname{ran}[j_e,j_z]$. If $P$ had a nonzero null vector $x$, positivity would put $(x,0)$ in that kernel. Applying $\widehat F$ gives $x,D_-x\in\operatorname{span}\{e,z\}$. The minor of $[e,z,D_-e,D_-z]$ on rows $(-2,-1,1,2)$ is $-3417397i/781250000$, so $D_-x=0$. Thus $x$ is proportional to $f_0$, which is outside $\operatorname{span}\{e,z\}$ because the entries of $z$ away from zero are distinct. It follows that $P\succ0$.

The Schur identity for rank six makes $I_5-C^\dagger C$ positive of rank one for $C=P^{-1/2}QP^{-1/2}$. Take a singular value decomposition $C=U\operatorname{diag}(1,1,1,1,\sigma)V^\dagger$ with $0\le\sigma<1$. In six dimensions, extend the diagonal by the unitary block $\begin{pmatrix}\sigma&\sqrt{1-\sigma^2}\\\sqrt{1-\sigma^2}&-\sigma\end{pmatrix}$ in slots five and six, then multiply by $U\oplus1$ and $V^\dagger\oplus1$. Let $x_j$ be orthonormal eigenvectors of the resulting unitary with eigenvalues $\eta_j$, and let $\pi$ delete the sixth coordinate. Its spectral resolution, compressed by $\pi$, gives the six product columns

$$
(1,\overline{\eta_j})^{\mathsf T}\otimes P^{1/2}\pi x_j,\qquad 1\le j\le6,
$$

whose projectors sum to $W_0$. They are nonzero and independent because $\operatorname{rank}W_0=6$. The bases and square roots can be chosen over algebraic numbers, as the matrices have algebraic entries.

For distinctness, a product in $\operatorname{ran}W_0$ cannot have its output in $\operatorname{span}\{e,z\}$. It would belong to $\operatorname{ran}[j_e,j_z]$ and be orthogonal to its image under $\widehat F^{-1}$, contradicting positive definiteness of $\widehat F^{-1}$. A product on a coordinate line $f_t$ would be orthogonal to $\widehat F^{-1}j_e u$ for every $u$, which is impossible because $\widehat F(t)$ is invertible. Finally, if two of the six independent columns had the same line $b$, their input directions would span the last two physical input lines at $b$. By (B.1) applied to the resulting grouped effect in a decomposition of $H_0$, $b=uh+vw$. Its full two-input fiber in $\operatorname{ran}W_0$ is orthogonal to $\widehat F^{-1}\operatorname{ran}j_z$, giving $\sum_t\overline z_t b_t\widehat F(t)^{-1}=L^{-1}S(z,b)L^{-1}=0$. The symmetric part of $S(z,b)$ has coefficients $u\overline{c_h},v\overline{c_w}$ on the independent matrices $H,W$. Both coefficients would vanish. Thus the six lines are distinct, and with $e,z$ and the five coordinate lines the total is thirteen. $\square$

### B.6. Physical normalization and outcome bounds

The physical marginal is

$$
N_\varepsilon=\operatorname{Tr}_{\rm out}H_\varepsilon=5I_3+\operatorname{tr}(C_\varepsilon)A\succ0,
\qquad \operatorname{tr}(C_\varepsilon)\ge1/10-5q>-3/20.
$$

For each physical summand $X\otimes bb^\dagger$, the effect and preparation of $J_\varepsilon$ are

$$
E_b=\|b\|^2\bigl(N_\varepsilon^{-1/2}XN_\varepsilon^{-1/2}\bigr)^{\mathsf T},
\qquad \sigma_b=\frac{bb^\dagger}{\|b\|^2},
\qquad J_\varepsilon=\frac13\sum_b E_b^{\mathsf T}\otimes\sigma_b.
$$

The effects sum to $I_3$. The invertible congruence, positive scalar, and transpose preserve ranks and order on each preparation line, including the domination of the four weighted tail summands at zero. Proposition B.5 fixes the preparations throughout the interval. Its statement about the variation of the input factors is before normalization, since $N_\varepsilon$ varies.

By Theorem 1.1 and Theorem B.4, the unrestricted minimum satisfies $10\le m(0)\le12$. By Theorem 1.1 and Proposition B.5, it satisfies $10\le m(\varepsilon)\le13$ for $0<\varepsilon\le10^{-8}$. The rank-one outcome minimum remains fourteen on the closed interval.

### B.7. Sources and exact replay

This appendix continues Theorem 1.1 and Proposition A.1 from Theory #152. The published volume at merge `7b858aead0f832cb8ddef847304d99b3230597fd` is 53,182 bytes with SHA-256 `5a457068c86f4feac630cd17ca2cddd70de13f97e87c383a8169a38475f23ca6`. [Published source](https://github.com/the-omega-institute/trureturing-source-theories/blob/7b858aead0f832cb8ddef847304d99b3230597fd/docs/develop/theory/COMPLEX_PPT_RANK14_PRODUCT_LENGTH_AND_OUTCOME_BOUNDS.md)

The 1 December 2026 research dossier `ppt-arbitrary-outcome-length-endpoint-20261201` provides `proof.txt` (SHA-256 `61e7e2a27e94d0680be9a2dc0d31faf3b1a6b2db7e7a7d1b787109347edb77d7`) and the independent `audit-result.txt` (SHA-256 `fcd14019a3980d5b6134b3db5ce391f407cdbf940d2566821e72d880c7f4f9b5`). The audit also derived the endpoint pivot, the squarefree tail quartic and the two exclusion gcds from the physical blocks. The exact tail construction in Section B.4 comes from Section 5 of `../ppt-combined-preparation-upper-20261201/canonical-grouping-obstruction.txt` (SHA-256 `461a42be19bed21329fa88e3317a1c1ff29c524eb1d308e94a8e91b5904d386f`). In the fixed-first-pivot scheme with nine rank-one residual product columns, that companion proof obtains the sharp minima twelve at zero and thirteen at positive parameter.

The first Python block reproduces `replay.py` byte for byte (SHA-256 `7066f948b5a137778c660dd6ea108ac6544928fb6b73027e3780f9c5c0742dba`). It checks the physical inverses and ten-outcome support estimates, the endpoint rank-one obstruction, the positive-interval inertia, the last-plane saturation identities and tail minor, the rank-six common tail, and the endpoint quartic and residual line exclusions. The dossier command is `python3 -B replay.py`.

The second Python block reproduces `../ppt-grouping-endpoint-audit-20261201/check_exact.py` byte for byte (SHA-256 `3672b9979b87d3552c5d33001b76ac2acf44e3048438e0661b0b2431d6da69a2`). Its four groups check the inverse-support moments and grouping bounds, the uniform positive pivots and rank-two tail compression, the endpoint four-product tail, and the input-span polynomial identities. The dossier command is `python3 -B ../ppt-grouping-endpoint-audit-20261201/check_exact.py`.

Each block runs independently with Python 3 and SymPy, with assertions enabled. Both passed locally with Python 3.9.6 and SymPy 1.14.0.

~~~python
"""Exact identities for the physical 3 x 5 arbitrary-rank restrictions.

Run with python3 -B replay.py. The proof supplies the support and rank arguments.
"""

import sympy as sp


R = sp.Rational
i = sp.I
labels = (-2, -1, 0, 1, 2)
epsilon_max = R(1, 10**8)
A = sp.diag(0, 1, 4)
B = sp.Matrix([[0, R(1, 10), R(1, 5)],
               [R(1, 10), 0, i/50], [R(1, 5), -i/50, 0]])
scale = sp.diag(1, 2)
embedding = sp.zeros(1, 2).col_join(scale)
e = sp.ones(5, 1)
delta = [R(1, 4) - R(t**4+t*t, 10000) for t in labels]
h = sp.diag(*delta) * sp.Matrix([1, -4, 6, -4, 1])
w = sp.diag(*delta) * sp.Matrix([-1, 2, 0, -2, 1])
z = sp.diag(*delta) * sp.Matrix([-1, 3-i, -3+3*i, 1-3*i, i])
ch, cw = (-1+i)/2, (1+i)/2


def expand(matrix):
    return matrix.applyfunc(sp.expand)


def gram(a, b, inverse_blocks):
    return expand(sum((sp.conjugate(a[j])*b[j]*block
                       for j, block in enumerate(inverse_blocks)),
                      sp.zeros(*inverse_blocks[0].shape)))


# Witness blocks and the inverse seen by the physical last two input lines.
t = sp.symbols('t', real=True)
diagonal_block = sp.eye(3) + A*t*t/100 + B*t
adj = expand(diagonal_block.adjugate())
assert diagonal_block.det().expand() == 1-(t**4+t**2)/2500
inverse = [adj.subs(t, s)/(4*d) for s, d in zip(labels, delta)]
G = [expand(embedding.H*block*embedding) for block in inverse]
assert gram(e, e, G) == sp.Matrix([[388563, 31180], [31180, 1554252]])/77438
assert expand(z-ch*h-cw*w) == sp.zeros(5, 1)
for b in (h, w, z, z.conjugate()):
    assert gram(e, b, G) == sp.zeros(2)
    assert all(sp.expand(sum(s**j*b[k]/delta[k] for k, s in enumerate(labels))) == 0
               for j in range(3))
assert embedding.H*gram(e, h, inverse) == sp.zeros(2, 3)

# Numerical inequalities in the ten-outcome support proof in exact arithmetic.
T = sp.diag(*labels)
hi, h1, h0 = h[0], h[1], h[2]
p = sp.Matrix([h1-h0, h0-hi, 2*(hi-h1), h0-hi, h1-h0])
o = sp.Matrix([h1, -2*hi, 0, 2*hi, -h1])
assert (e.T*p)[0] == (h.T*p)[0] == (o.T*T*h)[0] == 0
assert (p.T*T*T*h)[0] == -R(1165689, 156250)
assert (o.T*T*e)[0] == R(3118, 625)
assert (p.T*p)[0] < 36 and (o.T*o)[0] < 4 and (h.T*h)[0] < 9
assert sum(map(abs, h)) < 4 and min(map(abs, h)) == R(31, 125)
assert sp.expand((z.H*z)[0]) < R(5, 2) < R(8, 5)**2
assert epsilon_max*6*R(64, 25)*3 < R(1, 10**6)
assert epsilon_max*6*R(64, 25)*3*12*100 < R(6, 10**4)
assert epsilon_max*6*R(64, 25)*3*R(3, 2) < R(1, 10**6)
assert R(400, 99) < R(124, 5)/5
assert R(8, 5)*(1+R(400, 99)/R(124, 5)) < 2
assert 2*epsilon_max*2*R(401, 100)*R(8, 5) < R(3, 10**7)
print('Physical inverses and ten-outcome support bounds pass.')

# At epsilon zero, eliminate rank-one inverse pairings with a real b.
m0, y, v, s, m4 = sp.symbols('m0 y v s m4', real=True)
moments = sp.Matrix([m0, y, v, s, m4])
pairing = sum((adj.diff(t, j).subs(t, 0)*moments[j]/sp.factorial(j)
               for j in range(5)), sp.zeros(3))
assert pairing == sp.Matrix([
    [m0+R(31, 625)*v+m4/2500, -s/250-i*v/250-y/10, -s/500+i*v/500-y/5],
    [-s/250+i*v/250-y/10, m0, (v-i*y)/50],
    [-s/500-i*v/500-y/5, (v+i*y)/50, m0],
])
pairing = pairing.subs(m0, 1)
cross_minor = sp.expand(pairing[2, 0]-pairing[2, 1]*pairing[1, 0])
basis = sp.groebner([y*y+v*v-2500, sp.re(cross_minor), sp.im(cross_minor)],
                    s, y, v, domain=sp.QQ)
assert list(basis) == [s-y*v, y*y-v, v*v+v-2500]
rank_one_equation = 2500*(pairing[0, 0]-pairing[0, 1]*pairing[1, 0])
top_basis = sp.groebner(list(basis), s, y, v, domain=sp.QQ.poly_ring(m4))
assert top_basis.reduce(sp.expand(rank_one_equation))[1] == m4+v-2500

vandermonde = sp.Matrix([[s0**j for s0 in labels] for j in range(5)])
ordinary_moments = (vandermonde*sp.diag(*(1/a for a in h))*vandermonde.inv()
                    * sp.Matrix([1, y, v, y*v, 2500-v]))
r = sp.symbols('r', real=True)
p0, p1, p2 = ordinary_moments[:3]
last1 = r*p0/4+(p2-i*p1)/100
last2 = p0+r*(p2+i*p1)/100
test = sp.im(sp.expand(last2/2-(v+i*y)*last1/50))
moment_basis = sp.groebner([y*y-v, v*v+v-2500], y, v, domain=sp.QQ.poly_ring(r))
assert moment_basis.reduce(test)[1] == sp.expand(129521*r*y*(3*v-1252)/15487600)
assert 3*50 < 1252
print('Endpoint obstruction to a second higher-rank effect passes.')

# Inverse-support comparison for the two PPT sides at h.
lambda_z = gram(z, z, G)
lambda_bar_z = gram(z.conjugate(), z.conjugate(), G)
assert lambda_z == lambda_bar_z == sp.Matrix([[R(1249, 500), R(349, 5000)],
                                             [R(349, 5000), R(1249, 125)]])
assert max(sum(map(abs, lambda_z.row(j))) for j in range(2)) < 11
V = embedding.H*gram(z, h, inverse)
Vbar = embedding.H*gram(z.conjugate(), h, inverse)
assert sum(sp.expand(a*sp.conjugate(a)) for a in V) < 64
assert sum(sp.expand(a*sp.conjugate(a)) for a in Vbar) < 64
P = expand(V.H*V-Vbar.H*Vbar)
assert P.det() == -R(24381322716429436579478485347, 14901161193847656250000000000)
assert P.det() < -1 and P[0, 0] > 0 and P[1, 1] < 0
assert max(sum(map(abs, P.row(j))) for j in range(3)) < 6
assert 128*11*epsilon_max < R(1, 36)
print('Uniform rank-three restriction on the positive interval passes.')

# Normality criterion on the last two physical input lines.
H = gram(h, h, G)
W = gram(w, w, G)
gamma = R(1559, 31250)
J = sp.Matrix([[0, -1], [1, 0]])
assert gram(h, w, G) == gram(w, h, G) == i*gamma*J
assert H[1, 1]*W[0, 1]-W[1, 1]*H[0, 1] == R(3497067, 7812500)
assert expand(gram(z, h, G)-sp.conjugate(ch)*(H-gamma*J)) == sp.zeros(2)
assert expand(gram(z, w, G)-sp.conjugate(cw)*(W+gamma*J)) == sp.zeros(2)
assert expand(gram(z.conjugate(), h, G)-ch*(H+gamma*J)) == sp.zeros(2)
assert expand(gram(z.conjugate(), w, G)-cw*(W-gamma*J)) == sp.zeros(2)
for block in (H, W, lambda_z, gram(e, e, G)):
    assert block[1, 1] == 4*block[0, 0] and block == block.T
assert sp.expand(cw*sp.conjugate(cw)-ch*sp.conjugate(ch)) == 0

# The common rank-six part of the thirteen-outcome construction has an
# invertible first input compression by this four-row minor.
minor = sp.Matrix([[1, z[j], 2*(-i*s0-s0*s0)/100, 2*(-i*s0-s0*s0)*z[j]/100]
                   for j, s0 in enumerate(labels) if s0])
assert sp.expand(minor.det()) == -3417397*i/781250000
print('Unique last-plane saturation line and common tail minor pass.')

scale_inverse = scale.inv()
inverse_e = (scale_inverse*gram(e, e, G)*scale_inverse).inv()
inverse_z = (scale_inverse*lambda_z*scale_inverse).inv()
physical_blocks = [expand(scale*g.inv()*scale) for g in G]
zero = sp.zeros(2)
tail_blocks = [[expand((physical_blocks[j] if j == k else zero)
                       - inverse_e - z[j]*sp.conjugate(z[k])*inverse_z)
                for k in range(5)] for j in range(5)]
diagonal_tail = sp.Matrix([[block[0, 0] for block in row] for row in tail_blocks])
assert diagonal_tail == sp.Matrix([[block[1, 1] for block in row] for row in tail_blocks])
assert all(diagonal_tail[:j, :j].det() > 0 for j in range(1, 6))
off_diagonal_tail = sp.Matrix([[block[0, 1] for block in row] for row in tail_blocks])
schur = expand(diagonal_tail-off_diagonal_tail.H*diagonal_tail.inv()*off_diagonal_tail)
assert schur[0, 0] > 0
assert expand(schur-schur[:, 0]*schur[0, :]/schur[0, 0]) == sp.zeros(5)
print('Common six-product tail has positive compression and rank-one Schur defect.')

# The four original endpoint tail preparations cannot reappear after
# removing their projectors, even with the term at w in the residual.
nonzero_indices = [j for j, s0 in enumerate(labels) if s0]
tail_t = T.extract(nonzero_indices, nonzero_indices)
tail_e = sp.ones(4, 1)
tail_w = w.extract(nonzero_indices, [0])
child_inverse = [scale_inverse*G[j]*scale_inverse for j in nonzero_indices]
e_coefficient = gram(tail_e, tail_e, child_inverse).inv()
w_coefficient = gram(tail_w, tail_w, child_inverse).inv()
child_blocks = [[expand((child_inverse[j].inv() if j == k else zero)
                        - e_coefficient - tail_w[j]*tail_w[k]*w_coefficient)
                 for k in range(4)] for j in range(4)]
child_diagonal = sp.Matrix([[block[0, 0] for block in row] for row in child_blocks])
child_cross = sp.Matrix([[block[0, 1] for block in row] for row in child_blocks])
child_phase = expand(child_cross*child_diagonal.inv())
eta = sp.symbols('eta')
characteristic = sp.Poly(child_phase.charpoly(eta).as_expr(), eta, extension=i)
assert characteristic.as_expr() == (eta**4 + R(3183409, 36825305)*(eta**3+eta)
                                    + R(510072654, 4603163125)*eta**2 + 1)
assert sp.gcd(characteristic, characteristic.diff()).degree() == 0
eigenvector = expand((eta*sp.eye(4)-child_phase).adjugate()[:, 0])
span_minor = tail_e.row_join(tail_w).row_join(eigenvector)[:3, :].det()
graph_minor = tail_w.row_join(eigenvector).row_join(tail_t*eigenvector)[:3, :].det()
for row_minor in (span_minor, graph_minor):
    minor_polynomial = sp.Poly(sp.expand(row_minor), eta, extension=i)
    assert sp.gcd(characteristic, minor_polynomial).degree() == 0
coordinates = tail_e.row_join(tail_w).row_join(tail_t*tail_e).row_join(tail_t*tail_w)
assert coordinates.det() == R(3880351, 781250)
print('Original four endpoint tail preparations are excluded from the residual range.')
~~~

~~~python
"""Independent exact arithmetic for the fixed-pivot grouping audit.

Run with python3 -B check_exact.py and SymPy. The proofs in audit.txt
turn these identities and rational bounds into statements over the
full real parameter interval.
"""

from math import isqrt

import sympy as sp


R, i = sp.Rational, sp.I
eye = sp.eye(2)
labels = (-2, -1, 0, 1, 2)
tail = (-2, -1, 1, 2)
epsilon_max = R(1, 10**8)
D = sp.diag(1, R(1, 2))
L = D.inv()
F = {t: sp.Matrix([[1, (i*t-t*t)/100],
                    [(-i*t-t*t)/100, R(1, 4)]]) for t in labels}
delta = {t: sp.expand(F[t].det()) for t in labels}
G = {t: F[t].inv().applyfunc(sp.expand_complex) for t in labels}
Ghat = {t: D * G[t] * D for t in labels}


def weighted(coefficients):
    return dict(zip(labels, (delta[t]*v for t, v in zip(labels, coefficients))))


e = dict.fromkeys(labels, 1)
h = weighted((1, -4, 6, -4, 1))
w = weighted((-1, 2, 0, -2, 1))
z = weighted((-1, 3-i, -3+3*i, 1-3*i, i))
ch, cw = (-1+i)/2, (1+i)/2


def gram(a, b, indices=labels, inverse=G):
    total = sum((sp.conjugate(a[t])*b[t]*inverse[t] for t in indices), sp.zeros(2))
    return total.applyfunc(sp.expand)


def squared_abs(value):
    return sp.expand(sp.conjugate(value)*value)


def row_norm(matrix):
    return max(sum(abs(x) for x in matrix.row(j)) for j in range(matrix.rows))


def radical_reduce(matrix):
    return matrix.applyfunc(lambda x: sp.expand(sp.radsimp(sp.cancel(x))))


def tail_minor(b):
    def lower_entry(t):
        return 2*(-i*t-t*t)/100

    matrix = sp.Matrix([[1, b[t], lower_entry(t), b[t]*lower_entry(t)] for t in tail])
    return sp.expand(matrix.det())


for t in labels:
    assert delta[t] == R(1, 4) - R(t**4+t*t, 10000) > 0
    assert F[t][0, 0] - R(1, 5) > 0
    assert sp.expand((F[t]-eye/5).det()) > 0
    assert sp.expand(z[t] - ch*h[t] - cw*w[t]) == 0
    assert G[-t] == G[t].conjugate()
    assert squared_abs(z[t]) == squared_abs(z[-t]) > 0
for b in (h, w, z):
    assert all(sp.expand(sum(t**j*b[t]/delta[t] for t in labels)) == 0
               for j in range(3))
    assert gram(e, b) == sp.zeros(2)
assert len(set(z.values())) == len(labels)
z_norm_sq = sum(squared_abs(value) for value in z.values())
weight = squared_abs(z[0])
assert z_norm_sq == R(3120011, 1250000) < R(5, 2)
assert weight == R(9, 8) == max(map(squared_abs, z.values()))

# Recover the scaled residual directly from the physical witness.
entry = sp.symbols("c")
physical_A = sp.diag(0, 1, 4)
physical_B = sp.Matrix([[0, R(1, 10), R(1, 5)],
                        [R(1, 10), 0, i/50], [R(1, 5), -i/50, 0]])
graph = {t: sp.Matrix([1, R(t, 10), R(t, 5)]) for t in labels}
for t in labels:
    diagonal = sp.eye(3) + (R(t*t, 100)+entry)*physical_A + t*physical_B
    residual = diagonal-graph[t]*graph[t].T
    assert residual[0, :] == sp.zeros(1, 3)
    assert residual[:, 0] == sp.zeros(3, 1)
    assert D*residual[1:, 1:]*D == F[t]+entry*eye
assert D*physical_A[1:, 1:]*D == eye

M = gram(e, e)
H, W, cross, lam = gram(h, h), gram(w, w), gram(h, w), gram(z, z)
gamma = R(1559, 31250)
J = sp.Matrix([[0, -1], [1, 0]])
Hp, Wp = H-gamma*J, W+gamma*J
assert M == sp.Matrix([[388563, 31180], [31180, 1554252]])/77438
assert H == sp.Matrix([[R(10931, 2500), R(1559, 15625)],
                       [R(1559, 15625), R(10931, 625)]])
assert W == sp.Matrix([[R(1559, 2500), R(2489, 62500)],
                       [R(2489, 62500), R(1559, 625)]])
assert cross == gram(w, h) == i*gamma*J
assert lam == sp.Matrix([[R(1249, 500), R(349, 5000)],
                         [R(349, 5000), R(1249, 125)]])
assert gram(z, h) == sp.conjugate(ch)*Hp
assert gram(z, w) == sp.conjugate(cw)*Wp
assert sp.re(ch*sp.conjugate(cw)) == 0
assert H[0, 0] > 0 and H.det() > 0
assert W[0, 0] > 0 and W.det() > 0
assert lam[0, 0] > 0 and lam.det() > 0
assert row_norm(H) < 18 and row_norm(W) < 3 and row_norm(lam) < 11
assert row_norm(Hp)*row_norm(Hp.T) < 19**2
assert row_norm(Wp)*row_norm(Wp.T) < 4**2
assert 0 < gamma < R(1, 20)

minor = H[1, 1]*W[0, 1] - W[1, 1]*H[0, 1]
assert minor == R(3497067, 7812500) > R(2, 5)
assert (W[0, 1]+W[1, 1])/minor < 7
assert (H[0, 1]+H[1, 1])/minor < 46
assert 1/gamma < 21
assert ((19+4)**2)/R(2) < 22**2
assert 46*22**2*epsilon_max < R(1, 1000)
assert W[0, 0] == W[1, 1]/4
gap = gamma-W[0, 1]
assert gap == R(629, 62500)
assert gap-88*epsilon_max > R(1, 100)
h_min = min(map(abs, h.values()))
assert h_min == R(31, 125)
assert h_min**2/(2*100**2) > R(1, 600)**2
assert weight < R(11, 10)**2
assert 76*epsilon_max*R(11, 10) < R(13, 10**7)
assert epsilon_max*z_norm_sq < R(1, 25)
print("Moments, inverse-support matrices and grouping bounds pass.")

# Rational enclosures from an integer bracket for the sole square root.
den = 77438
diag_diff, off = den*(M[1, 1]-M[0, 0]), den*M[0, 1]
disc = diag_diff**2 + 4*off**2
lo = isqrt(int(disc))
hi = lo+1
assert disc == 1362719614321 and lo**2 < disc < hi**2


def eigen_parameters(root):
    return (2*den/(den*sp.trace(M)+root), 2*off/(diag_diff+root), den/root)


q_lo, r_lo, alpha_lo = eigen_parameters(sp.Integer(hi))
q_hi, r_hi, alpha_hi = eigen_parameters(sp.Integer(lo))
assert R(1, 25) < q_lo < q_hi < R(1, 20)
assert 0 < r_lo < r_hi < 1
assert alpha_lo > R(1, 25)
assert sum(R(t*t, 100) for t in labels) - 5*q_hi > -R(3, 20)

# Use 0 < (I + epsilon*Lambda)^(-1) <= I in the support quadratic.
d_lo = 1 + r_lo**2/4 + alpha_lo*(1+r_lo**2) - epsilon_max*weight*(1+r_hi**2)
d_hi = 1 + r_hi**2/4 + alpha_hi*(1+r_hi**2)
assert d_lo > 1
tau_lo, tau_hi = 1/d_hi, 1/d_lo
p11_lo = 1 - q_hi - tau_hi
p22_lo = R(1, 4) - q_hi - tau_hi*r_hi**2/16
p22_hi = R(1, 4) - q_lo + epsilon_max*weight - tau_lo*r_lo**2/16
p12_lo, p12_hi = tau_lo*r_lo/4, tau_hi*r_hi/4
det_lo = p11_lo*p22_lo - p12_hi**2
assert p11_lo > R(1, 100) and p22_lo > 0 and p12_lo > 0
assert det_lo > R(1, 500)
p_inverse_11_hi = p22_hi/det_lo

ME = gram(e, e, tail, Ghat)
ZE = gram(z, z, tail, Ghat)
WE = gram(w, w, tail, Ghat)
assert ME == sp.Matrix([[R(311125, 77438), R(7795, 38719)],
                        [R(7795, 38719), R(311125, 77438)]])
assert ZE == sp.Matrix([[R(1373, 1000), R(349, 10000)],
                        [R(349, 10000), R(1373, 1000)]])
assert WE == D*W*D == sp.Matrix([[R(1559, 2500), R(2489, 125000)],
                                 [R(2489, 125000), R(1559, 2500)]])
assert gram(e, z, tail, Ghat) == -z[0]*eye
assert gram(e, w, tail, Ghat) == sp.zeros(2)
assert tail_minor(z) == -3417397*i/781250000
assert tail_minor(w) == -R(7365061, 1953125000)

gram_inverse = sp.zeros(2)
for sign in (1, -1):
    m = ME[0, 0] + sign*ME[0, 1]
    ell = ZE[0, 0] + sign*ZE[0, 1]
    gram_det = m*ell-weight
    assert m > 0 and ell > 0 and gram_det > 0
    gram_inverse += sp.Matrix([[ell, 1], [1, m]])/(2*gram_det)
a_lo = gram_inverse[0, 0] - q_hi - q_hi**2*p_inverse_11_hi
b_lo = gram_inverse[1, 1] - epsilon_max**2*weight*p_inverse_11_hi
c_hi = gram_inverse[0, 1] + q_hi*epsilon_max*p_inverse_11_hi
assert a_lo > R(3, 50) and b_lo > 0
assert a_lo*b_lo-weight*c_hi**2 > R(1, 10000)
print("Uniform positive pivot and rank-two tail compression bounds pass.")

# Check the endpoint Schur coefficients directly in Q(sqrt(disc)).
q, r, alpha = map(sp.radsimp, eigen_parameters(sp.sqrt(disc)))
g, perp = sp.Matrix([r, 1]), sp.Matrix([1, -r])
assert radical_reduce((M-eye/q)*g) == sp.zeros(2, 1)
assert radical_reduce((M-eye*(sp.trace(M)-1/q))*perp) == sp.zeros(2, 1)
v0 = sp.Matrix([1, -r/4])
d0 = 1+r*r/4+alpha*(1+r*r)
P0 = radical_reduce(F[0]-q*eye-v0*v0.T/d0)
assert radical_reduce(L*(q*eye+q*q*P0.inv())*L) == ME.inv()
assert L*W.inv()*L == WE.inv()

# In the projected physical tail, verify the rank-four Schur equality exactly.
def tail_block(t, u):
    return (L*F[t]*L if t == u else sp.zeros(2)) - ME.inv() - w[t]*w[u]*WE.inv()


AR = sp.Matrix([[tail_block(t, u)[0, 0] for u in tail] for t in tail])
BR = sp.Matrix([[tail_block(t, u)[0, 1] for u in tail] for t in tail])
assert AR == sp.Matrix([[tail_block(t, u)[1, 1] for u in tail] for t in tail])
assert all(AR[:j, :j].det() > 0 for j in range(1, 5))
assert (BR.H*AR.inv()*BR-AR).applyfunc(sp.expand) == sp.zeros(4)
phase = sp.symbols("eta")
phase_polynomial = (BR*AR.inv()).applyfunc(sp.expand).charpoly(phase).as_expr()
assert phase_polynomial == (phase**4 + R(3183409, 36825305)*(phase**3+phase)
                            + R(510072654, 4603163125)*phase**2 + 1)
print("Endpoint coefficients, positive compression and exact four-product tail pass.")

# Necessary input-span identities for the unrestricted endpoint lower bound.
x, y, s, rr = sp.symbols("x y s r", real=True)
alpha_full = 1+rr**2/4
beta = (1-rr**2/4)/(100*alpha_full)
kappa = (1-rr)/(1000*beta)
p0, p1, p2, p3 = sp.symbols("p0:4", real=True)
g1 = rr*p0/4 + (p2-i*p1)/100
g2 = p0 + rr*(p2+i*p1)/100
g0 = -((1+rr/4)*p1+(1+rr)*p3/100+i*(rr-1)*p2/100)/10
moment_u = rr*g1+g2
moment_n = g1-rr*moment_u/(4*alpha_full)
moment_ell = g0-i*kappa*moment_n
assert sp.simplify(moment_u-(alpha_full*p0+rr*p2/50)) == 0
assert sp.simplify(moment_n-(beta*p2-i*p1/100)) == 0
assert sp.simplify(moment_ell+((1+rr/4)/10+kappa/100)*p1+(1+rr)*p3/1000) == 0
X = sp.Matrix([[x, s/10, s/5], [s/10, x+y, i*s/50],
               [s/5, -i*s/50, x+4*y]])
assert sp.expand(X.det()-x*(x+y)*(x+4*y)+(63*x+100*y)*s*s/1250) == 0
adj = X.adjugate()[:, 0]
u = rr*adj[1]+2*adj[2]
ell = adj[0]-i*kappa*(adj[1]-rr*u/(4*alpha_full))
assert sp.simplify(sp.im(u)-(rr-1)*s*s/250) == 0
expected = 3*rr*(rr-1)*s*s*(2500*x*x-10000*y*y-s*s)/(625000*(rr**2-4))
assert sp.simplify(sp.im(ell*sp.conjugate(u))-expected) == 0
assert sp.expand(X.det().subs(s**2, 2500*(1-4*y*y)).subs(x, 1)
                 -(8*y+5)*(100*y*y+y-25)) == 0
print("Input-span polynomial identities for the unrestricted lower bound pass.")
~~~

## 追加锚（本行以下为增补区）

## 4. Appendix C. Maximal terms and preparation bounds

Appendix C uses the same physical operator $H_\varepsilon$ and normalized CPTP Choi state $J_\varepsilon$ as Theorem 1.1. Write $z$ for the perturbation vector of §B.3, $f_c$ for the output coordinate at $c\in\{-2,-1,0,1,2\}$ and $h_t=\Delta(t)(1,-4,6,-4,1)_t$, with entries ordered by increasing $t$. Put $w=Th/2$ and $L_{\mathrm{in}}=\operatorname{span}_{\mathbb R}\{I_3,A,B\}$ in physical input coordinates. Count distinct pure preparation lines, adding the effects on any common line. The total effect rank is the sum of the ranks of those nonzero effects. The normalization of §B.6 takes $X\otimes bb^\dagger$ to the effect $\|b\|^2(N^{-1/2}XN^{-1/2})^{\mathsf T}$ and preparation $bb^\dagger/\|b\|^2$, with $N=\operatorname{Tr}_{\mathrm{out}}H_\varepsilon$. It preserves effect ranks, the preparation lines and domination of the specified product.

**Theorem 4.1 (thirteen outcomes conditional on a specified maximal term).** For $0<\varepsilon\le 10^{-8}$, any realization containing the specified maximal rank-two term at $z$ or at any one of the five $f_c$ has at least thirteen outcomes, for arbitrary total effect rank. Each of the six subtractions leaves a rank-twelve positive operator on both PPT sides. Any nonzero positive product supported in both residuals, with conjugate preparations on the second side, has input effect rank one. The conditional bound is attained at $z$ and at $f_0$.

Here maximality specifies the full weighted term on its plane. In the notation of the proof, put $P_+=H_\varepsilon$ and $P_-=\overline{H_\varepsilon^{\Gamma_{\mathrm{in}}}}$. For $b=z$ take the last two physical input coordinates and for $b=f_c$ take $g(c)^\perp$, where $g(c)$ is the $c$-slice of the common kernel vector in §§1–2 of the proof. Let $J_+$ and $J_-$ embed a basis of this plane with preparation $b$ and $\bar b$, respectively. The inverse compressions $J_\pm^\dagger P_\pm^+ J_\pm$ coincide, where $P_\pm^+$ denotes the Moore–Penrose inverse. With their common value $D$, the specified terms are $J_\pm D^{-1}J_\pm^\dagger$. In the scaled plane coordinates of §2 the effect at $z$ is $\Lambda^{-1}+\varepsilon I_2$.

Whitening either support gives the rank drop of two and tests residual support by inverse orthogonality. At $z$ the perturbation cancels from both residuals. The weighted moment tests exclude every supported input plane for a nonzero complex preparation. At each coordinate the tests first force $b_c a_0=0$ for every physical input $a$ of a residual product with preparation $b$. The remaining tests exclude a plane both for $b_c\ne0$ and for $b_c=0$. In the latter case the replay verifies invertibility on the ten quadratic monomials of the four free coordinates for the real-preparation reduction, and separately verifies the complex determinant for the exceptional normal. Rank twelve then requires twelve residual terms of rank one. The attaining realizations are inherited from §B.5 at $z$ and Appendix A at $f_0$, where the rank-two effect is the specified maximal subtraction. [Full proof, §§1–4 and 7](../ppt-preparation-complex-lower-20261202/proof.txt) · [Independent audit, §§1–2 and 4](../ppt-preparation-complex-audit-20261202/audit.txt)

**Proposition 4.2 (the endpoint $\varepsilon=0$).** The conditional minimum with the maximal term at $z$ is still thirteen. At each $f_c$ the coordinate residuals admit rank-two products. Their paired rank-two support lines are precisely $\mathbb C(w-ch/2)$ and $\mathbb C(x_k-h/(k-c))$ for the two real values $k=\pm\sqrt{(\sqrt{10001}-1)/2}$, where $(x_k)_t=h_t/(k-t)$. The input planes are the last physical plane and $\operatorname{ran}X_k$, respectively, with $X_k=I_3+(k^2/100)A+kB$. The twelve-outcome realization of §B.4 contains the maximal $f_0$ term.

The maximal-$z$ residual is independent of $\varepsilon$. At a coordinate, the endpoint support equations force $b_c=0$ for any rank-two product. On this hyperplane the paired tests reduce to $R(b)$ and $R(\bar b)$ on the plane. The rank-one normal classification of proof §3 and $h_c\ne0$ give the three listed lines. A sufficiently small positive product on a paired supported plane is dominated by both residuals. The actual twelve-term endpoint realization comes from §B.4, whose exact minimum of twelve assumes retention of all four specified weighted tail subterms. The unrestricted endpoint bounds are $[10,12]$. [Full proof, §§3–4](../ppt-preparation-complex-lower-20261202/proof.txt) · [Endpoint calculation in the independent audit](../ppt-preparation-complex-audit-20261202/audit.txt)

**Proposition 4.3 (necessary conditions at total effect rank fourteen).** Let $0<\varepsilon\le10^{-8}$. At total effect rank fourteen and any outcome count, every term is maximal on its own effect range on both PPT sides, every effect lies outside $L_{\mathrm{in}}$ and no effect has rank three. At most twelve outcomes exclude rank-two effects at $z$ and all five $f_c$. For eleven outcomes the effects consist of eight rank-one and three rank-two terms. The real relation space of the preparation projectors has dimension two and contains a full-support relation. The real span of the rank-one effects equals the full effect span and has dimension five. For ten outcomes the effects consist of six rank-one and four rank-two terms. The projector relation is unique up to scale and has full support with five signs of each kind. The effect span has dimension at most four, with one nonzero real effect class modulo $L_{\mathrm{in}}$ up to scale. There are exactly three rank-one input rays, each confined to a single relation sign, and the four rank-two preparation vectors are linearly independent.

Removing an effect of rank $j$ at total rank fourteen leaves at most $14-j$ ranks on each side, which forces the maximal subtraction on its range. At positive $\varepsilon$, a rank-two term at $h$ forces total rank at least fifteen, and a rank-three term there forces at least sixteen. For an effect proportional to $A$, paired maximality on the last plane would force the effect at $z$ to equal the term of Theorem 4.1. Its physical lower off-diagonal entry is real and nonzero, so it lies off the ray of $A$ at every outcome count. On either $X_k$ ray away from $h$, equality of the two inverse compressions fixes the preparation at $z/(k-t)$ entrywise. The inverse compression in the factor columns of $X_k$ has unequal diagonal entries and hence excludes maximality on that ray. The input-span exclusion covers every admissible ray and every preparation. The preparation relation and span arguments use §B.1 and the facts that every nonzero real combination of $I_5,T,C$ has rank at least four on this interval and $L_{\mathrm{in}}$ cannot be made real by congruence. [Full proof, §§5–6](../ppt-preparation-complex-lower-20261202/proof.txt) · [Independent audit, §3](../ppt-preparation-complex-audit-20261202/audit.txt)

**Proposition 4.4 (eleven outcomes at arbitrary total effect rank).** Let $0<\varepsilon\le10^{-8}$. For an eleven-outcome realization, let $S$ be the union of supports of all real relations among the preparation projectors and $K$ the complex span of their preparation lines indexed by $S$. If $\dim K=5$, then $|S|$ is ten or eleven. Otherwise $\dim K=4$ and $|S|=8$. In that branch the three outside preparations consist of $h$ and one term on each of the input rays $A$ and $X_k$ for one sign of $k$. The normal line is $\mathbb C x_k$. The eight inside effects contribute at least ten to the total effect rank, and the three outside effects contribute at least six, giving total effect rank at least sixteen.

More precisely, put $\xi=x_k$, $\rho=h^\dagger\xi$, $\Pi=I-h\xi^\dagger/\rho$, and let $M$ range over $D=C-(k^2/100)I$ and $P_\pm=(I\pm T/k)/2$. These are the output coefficients in the input basis $(A,X_k,X_{-k})$. With $a_M$ the corresponding coefficient of the effect at $h$ in the representation with preparation vector $h$, define $v_M=\Pi M\xi/\rho$ and $\delta_M=\xi^\dagger M\xi/\rho^2-a_M$. The absent ray $X_{-k}$ has $v_{P_-}=0$ and $\delta_{P_-}=0$. For each present ray, its weighted outside preparation projector equals

$$
\frac{(v_M+\delta_M h)(v_M+\delta_M h)^\dagger}{\delta_M},
\qquad \delta_M>0.
$$

The outside pattern with both $X$ rays would require the normal $D_0^{-1}h$, where $D_0$ is $D$ at zero. The positive perturbation makes its $D$-image leave $\mathbb C h$, contradicting the absent $A$ term. In the surviving case, projection along $h$ reduces the inside operator to (11) of the full proof. The replay verifies invertibility of the cross Gram block and real independence of the four matrices used to bound the rank of this positive remainder by ten from below. The four-dimensional branch and the five-dimensional branch with ten relation-supported preparations are necessary-case descriptions with existence unresolved by these arguments. [Full proof, §6](../ppt-preparation-complex-lower-20261202/proof.txt) · [Independent audit, §3](../ppt-preparation-complex-audit-20261202/audit.txt)

### 4.5. Scope, attribution and replay

For $0<\varepsilon\le10^{-8}$ the unrestricted minimum established by the audited arguments remains unresolved in $[10,13]$. The lower bound of ten comes from Theorem 1.1 and §B.1, and the upper bound of thirteen from Appendix A and §B.5. At arbitrary total effect rank Theorem 4.1 requires the stated maximal term. The endpoint statements in Proposition 4.2 apply at zero, and the positive-interval results include $10^{-8}$. The exact interval replay encloses zero for the numerical inequalities, while the strict-positive coordinate and input-ray arguments divide by $\varepsilon$.

The support exclusions and the short-case conditions of this appendix are repository-derived results for the original witness, extending the merged results of Theory #148, #152 and #168. The archived full proof and exact replay are the revisions identified by SHA-256 in the independent audit. The endpoint support classification and the all-outcome-count scope of the input-span exclusion follow the independent audit’s refinements. Run the command below with Python 3.9.6 and SymPy 1.14.0 from the repository root. The replay uses the archived sibling dependency for the original witness and outward dyadic arithmetic. [Pinned predecessor](https://github.com/the-omega-institute/trureturing-source-theories/blob/43f6aabb333d6efb38c2e47013c46abf15275aaf/docs/develop/theory/COMPLEX_PPT_RANK14_PRODUCT_LENGTH_AND_OUTCOME_BOUNDS.md) · [Full proof](../ppt-preparation-complex-lower-20261202/proof.txt) · [Independent audit](../ppt-preparation-complex-audit-20261202/audit.txt) · [Exact replay](../ppt-preparation-complex-lower-20261202/replay.py) · [Original-witness replay dependency](../theory-ppt-rank14-length-20261201/replay.py)

~~~sh
python3 -B docs/develop/ppt-preparation-complex-lower-20261202/replay.py
~~~

## 追加锚（本行以下为增补区）

## 5. Appendix D. Exact eleven-outcome realization

Continue Appendix C for the original physical $3\times5$ operator $H_\varepsilon=I_3\otimes I_5+A\otimes C_\varepsilon+B\otimes T$, where $C_\varepsilon=T^2/100-qee^\dagger+\varepsilon zz^\dagger$. Use the same $h,w,z,\Delta,q,r$ and normalized Choi state $J_\varepsilon$ as in Theorem 1.1 and Appendix C. Both PPT sides retain rank fourteen, including at zero. Let $m(\varepsilon)$ count the least number of distinct pure preparation lines with nonzero PSD effects, allowing arbitrary effect ranks.

**Theorem 5.1 (eleven pure preparations on the closed interval).** For every $0\le\varepsilon\le10^{-8}$, the original physical witness and its normalized CPTP channel admit an exact realization on eleven distinct pure preparation lines. Ten effects have rank two and the effect at $h$ has rank three, for total effect rank twenty-three. The unrestricted minimum satisfies $10\le m(\varepsilon)\le11$ throughout the closed interval. For $\varepsilon>0$ this is the genuinely complex witness of §B.3.

Take $k=\sqrt{(\sqrt{10001}-1)/2}>2$, $y=k^2/100$, $x_t=h_t/(k-t)$, $\rho=x^\dagger h>0$, $K=x^\perp$ and $\Pi=I_5-hx^\dagger/\rho$. Put $X_\pm=I_3+yA\pm kB$, $D_\varepsilon=C_\varepsilon-yI_5$, and $P_\pm=(I_5\pm T/k)/2$. Then $H_\varepsilon=A\otimes D_\varepsilon+X_+\otimes P_++X_-\otimes P_-$. The three input generators are PSD of rank two by the Schur complement, since $k^4+k^2=2500$. Define the real $4\times5$ matrix $F_{\mathrm{out}}$ by the rows $f_t^\dagger-(h_t/h_0)f_0^\dagger$ for $t\ne0$ in increasing order. Its kernel is $\mathbb C h$. Let $J_{\mathrm{out}}$ insert zero at $t=0$ and $L_{\mathrm{out}}=\Pi J_{\mathrm{out}}$. Then $F_{\mathrm{out}}J_{\mathrm{out}}=I_4$, $F_{\mathrm{out}}\Pi=F_{\mathrm{out}}$ and $L_{\mathrm{out}}F_{\mathrm{out}}=\Pi$.

Use $\widetilde w=F_{\mathrm{out}}w$, $\widehat x=100F_{\mathrm{out}}x$ and $W=(I_3\otimes F_{\mathrm{out}})H_0(I_3\otimes F_{\mathrm{out}}^\dagger)$. The archived exact certificate, specified by the rational data in `counterexample.py`, gives positive real algebraic $a,\beta$, eight real columns $b_j\in\mathbb R^4$ and eight rank-two PSD effects $Y_j$ satisfying

$$
W-aA\otimes\widetilde w\widetilde w^\dagger-\beta X_+\otimes\widehat x\widehat x^\dagger
=\sum_{j=1}^8Y_j\otimes b_jb_j^\dagger .
$$

In the real input basis $(I_3,A,B,Q_{\mathrm{in}})$, each compact term has three free preparation coordinates with a chosen pivot fixed at one, and four effect coefficients. Together with $a,\beta$ and the fixed zero-based coordinate 14 this leaves 57 unknowns. The 40 selected real kernel equations and 17 selected reconstruction entries define a polynomial system $f$ over real algebraic numbers. Hermiticity gives $\operatorname{Im}(n^\dagger Y_j n)=0$ for $n=G_cb_j$, where $G_c$ has the four physical kernel slices $g(t)$ for $t\ne0$. Each omitted coefficient is bounded away from zero, recovering all 48 kernel equations. The compact kernel lifts to the physical kernel because $G_{\mathrm{full}}h=0$. Both correction terms annihilate it by the moments of $w$ and $x$. The real kernel map on the 40 tensor coordinates has rank 23, witnessed by a nonsingular complementary $23\times23$ minor, and the Hermitian identity bounds its rank above by 23. Thus the seventeen selected entries determine the supported tensor. On the closed radius-$10^{-10}$ box about the exact rational center $c$, the inverse $L_0$ of the rational midpoint Jacobian satisfies

$$
\frac{\|L_0f(c)\|_\infty}{10^{-10}}<\frac1{500},
\qquad
\sup_{p\text{ in box}}\|I_{57}-L_0Df(p)\|_\infty<\frac1{10000}.
$$

The contraction $p\mapsto p-L_0 f(p)$ maps the box into itself and has a unique fixed point, an exact algebraic root. Outward integer dyadic intervals of size $2^{-100}$ certify the inequalities and each strictly positive two-by-two principal block of $Y_j$. At the root the nonzero null vector $G_cb_j$ gives rank exactly two and PSD. The independent audit reconstructs the system and checks the complementary minor, contraction and positivity using a separate rational midpoint inverse and outward decimal grid.

The physical lift uses $s_M=x^\dagger Mx/\rho^2$ and $v_M=\Pi Mx/\rho$ for $M=D_\varepsilon,P_+,P_-$. For the exact cancellation $e^\dagger x=0$, the identity $\Delta(k)=0$ gives

$$
\frac{\Delta(t)}{k-t}=\frac{t^3+kt^2+(k^2+1)t+k^3+k}{10000}.
$$

The weights $(1,-4,6,-4,1)$ annihilate polynomials of degree at most three. Using $(kI_5-T)x=h$ therefore gives $D_\varepsilon x=-(T+kI_5)h/100+\varepsilon z(z^\dagger x)$, $P_-x=h/(2k)$ and $P_+x=x-h/(2k)$. With $c_w=(1+i)/2$ so $z=c_hh+c_ww$, put

$$
\begin{aligned}
\gamma_\varepsilon&=(-1/50+\varepsilon c_w z^\dagger x)/\rho,&
v_D&=\gamma_\varepsilon\Pi w,& v_+&=\Pi x/\rho,& v_-&=0,\\
\delta_D&=|\gamma_\varepsilon|^2/(a+\varepsilon/2),&
\delta_+&=1/(10000\beta\rho^2).
\end{aligned}
$$

The three outside pairs (input effect, preparation vector) are $(Y_h,h)$, $(A,b_D)$ and $(X_+,b_+)$, with

$$
\begin{aligned}
Y_h&=(s_D-\delta_D)A+(s_+-\delta_+)X_++s_-X_-,\\
b_D&=(v_D+\delta_Dh)/\sqrt{\delta_D},&
b_+&=(v_++\delta_+h)/\sqrt{\delta_+},\\
s_-&=1/(2k\rho),&
s_+&=\|x\|^2/\rho^2-s_-,&
s_D&=\big[-\sum_t(t+k)h_tx_t/100+\varepsilon|z^\dagger x|^2\big]/\rho^2.
\end{aligned}
$$

The replay proves $\delta_D,\delta_+>0$ and positivity of all three leading minors of $Y_h$ uniformly on the closed interval, hence rank three. For $M=D_\varepsilon,P_+$, $b_Mb_M^\dagger x=\rho(v_M+\delta_Mh)$, so the output remainder $M-b_Mb_M^\dagger-(s_M-\delta_M)hh^\dagger$ annihilates $x$. For $P_-$ the remainder is $P_--s_-hh^\dagger$. All three Hermitian remainders are supported on $K$. Under compression, $F_{\mathrm{out}}b_D b_D^\dagger F_{\mathrm{out}}^\dagger=(a+\varepsilon/2)\widetilde w\widetilde w^\dagger$ and $F_{\mathrm{out}}b_+b_+^\dagger F_{\mathrm{out}}^\dagger=\beta\widehat x\widehat x^\dagger$. Since $F_{\mathrm{out}}z=c_w\widetilde w$, the perturbation of the compressed witness is exactly $(\varepsilon/2)A\otimes\widetilde w\widetilde w^\dagger$. The eight residual terms in physical coordinates are $Y_j\otimes(L_{\mathrm{out}}b_j)(L_{\mathrm{out}}b_j)^\dagger$. Applying $L_{\mathrm{out}}$ and its adjoint recovers the full remainder, proving

$$
H_\varepsilon=Y_h\otimes hh^\dagger+A\otimes b_Db_D^\dagger+X_+\otimes b_+b_+^\dagger
+\sum_{j=1}^8 Y_j\otimes(L_{\mathrm{out}}b_j)(L_{\mathrm{out}}b_j)^\dagger .
$$

The eight inside rays are pairwise distinct by nonzero two-coordinate wedges and injectivity of $L_{\mathrm{out}}$. All three outside vectors have nonzero contraction with $x$. The ratio $(F_{\mathrm{out}}x)_t/(F_{\mathrm{out}}w)_t=2/[k(k-t)]$ for $t\ne0$ proves independence of their two nonzero projections along $h$ on $K$. The three outside vectors are independent. Thus there are eleven distinct lines. The positivity and rank claims include both endpoints.

For physical normalization put $N=\operatorname{Tr}_{\mathrm{out}}H_\varepsilon=5I_3+(1/10-5q+\varepsilon\|z\|^2)A$. From $q<1/20$ we have $\lambda_{\min}(N)>22/5$. For each physical pair $(X,b)$ the POVM effect is $E_b=\|b\|^2(N^{-1/2}XN^{-1/2})^{\mathsf T}$ and the pure preparation is $\sigma_b=bb^\dagger/\|b\|^2$. The trace identity gives $\sum_bE_b=I_3$, with PSD and ranks preserved by congruence and transpose. Consequently $J_\varepsilon=(1/3)\sum_bE_b^{\mathsf T}\otimes\sigma_b$ represents the CPTP map $R\mapsto\sum_b\operatorname{tr}(E_bR)\sigma_b$. Theorem 1.1 and §B.1 give the lower bound of ten on the same closed interval. [Full proof, §§7–8](../ppt-eleven-preparation-20261202/proof.txt) · [Independent audit, §§1–4 and 6](../ppt-eleven-preparation-20261202/audit.txt)

**Proposition 5.2 (relation of the eleven preparation projectors).** In the realization of Theorem 5.1 the real relation space is one-dimensional and its unique relation up to scale has full support on exactly the eight inside projectors. Each sign class has four columns spanning $K$, and whitening by the common positive weighted projector sum on $K$ gives two orthonormal bases.

Applying a relation to $x$ forces all three outside coefficients to vanish since their vectors are independent and their contractions nonzero. The $Q_{\mathrm{in}}$ coefficient of the compact identity gives the relation with eight nonzero coefficients. The replay verifies independence of the first seven compact real symmetric projectors by a $7\times7$ minor. Seven independent such projectors force their real vectors to span $\mathbb R^4$, since the symmetric matrices on a real subspace of dimension at most three have dimension at most six. The injective lift then spans $K$ over $\mathbb C$. Each sign class has the same positive weighted projector sum, whose range is the span of that class. Their joint span is $K$, so each class spans $K$ and has at least four vectors, hence exactly four. Its weighted columns whiten to an orthonormal basis of $K$. [Full proof, §8](../ppt-eleven-preparation-20261202/proof.txt) · [Independent audit, §5](../ppt-eleven-preparation-20261202/audit.txt)

### 5.3. Scope, attribution and replay

This repository-derived construction realizes the four-dimensional branch of Proposition 4.4 and updates the unrestricted bounds of §4.5 on the entire closed interval to $[10,11]$. Exact ten-outcome existence remains unresolved. Theorem 4.1 still gives the conditional lower bound of thirteen for any realization containing one of the six specified maximal rank-two terms when $0<\varepsilon\le10^{-8}$, with arbitrary total effect rank. Proposition 4.2 gives the conditional endpoint statements. The construction has total effect rank 23, while Proposition 4.3 concerns total effect rank 14.

The archived full proof, replay and independent audit preserve the audited bytes. The two proof clarifications in this appendix give the polynomial cancellation for $e^\dagger x=0$ and the real dimension argument for the sign spans. The displayed lift uses corrected notation from the audit. The original rational center and all chart choices are retained in the exact replay. Its local `replay.py` is byte-identical to the one published in Theory #204, including its dependency on the original rank-fourteen witness replay. Run from the repository root with Python 3 and SymPy. [Pinned predecessor Appendix C](https://github.com/the-omega-institute/trureturing-source-theories/blob/3ff75f80c2565428b6323aa4a4639dc5d971e869/docs/develop/theory/COMPLEX_PPT_RANK14_PRODUCT_LENGTH_AND_OUTCOME_BOUNDS.md#L1577-L1614) · [Complete proof](../ppt-eleven-preparation-20261202/proof.txt) · [Independent audit](../ppt-eleven-preparation-20261202/audit.txt) · [Exact eleven-outcome replay](../ppt-eleven-preparation-20261202/counterexample.py) · [Local replay dependency](../ppt-eleven-preparation-20261202/replay.py) · [Original-witness replay dependency](../theory-ppt-rank14-length-20261201/replay.py)

~~~sh
python3 -B docs/develop/ppt-eleven-preparation-20261202/counterexample.py
~~~

## 追加锚（本行以下为增补区）

## 6. Appendix E. Exact minimum of ten preparations

The physical witness is the $3\times5$ operator $H_\varepsilon=I_3\otimes I_5+A\otimes C_\varepsilon+B\otimes T$ of Theorem 1.1, with $C_\varepsilon=T^2/100-qee^\dagger+\varepsilon zz^\dagger$. Both PPT sides have rank fourteen. Theory #204 established the lower bound of ten and the full-support geometry at equality. Theory #208 supplied the eleven-outcome realization of Theorem 5.1. The construction here settles the exact minimum left open in §5.3. [Theory #204](https://github.com/the-omega-institute/trureturing-source-theories/pull/204) · [Theory #208](https://github.com/the-omega-institute/trureturing-source-theories/pull/208)

**Theorem 6.1 (exact preparation length on the closed interval).** For every real $0\le\varepsilon\le10^{-8}$, the minimum number of distinct pure preparation lines with nonzero PSD effects for the original physical witness and its normalized CPTP channel is ten, allowing complex preparations and arbitrary effect ranks. An exact realization has ten rank-two effects and total effect rank twenty, including at both endpoints.

Theorem 1.1 gives the lower bound. Let $G=G_{\mathrm{full}}$ be the matrix of physical kernel slices. The two PPT sides require $XGb=XG\bar b=0$ on each physical pair $(X,b)$. For real $v$ write $p_j=\sum_t t^jv_t/\Delta(t)$. The lower two entries of $Gv$ are $rp_0/4+(p_2-ip_1)/100$ and $(p_0+r(p_2+ip_1)/100)/2$. Their vanishing gives $p_1=0$, and the remaining two-by-two real system in $p_0,p_2$ is invertible since $0<r<1$. The first entry then forces $p_3=0$. The rank-four Vandermonde moment matrix has real kernel $\mathbb R h$. The lower two entries vanish for $w$, so $AGw=0$, and $Gw\ne0$ since $w$ is independent of $h$.

Let $O$ have first four columns the last four columns of $I-vv^{\mathsf T}/(1+u_0)$, where $u=h/\|h\|$ and $v=u+f_{-2}$, and let its last column be $u$. It is real orthogonal and $G_c=GO$ has last column zero. On the input use the real Hilbert–Schmidt Gram–Schmidt basis from $I,A,B,Q_{\mathrm{in}}$, the first coordinate projector, and the real and imaginary Hermitian matrices at $01$ and $02$. The eleven-outcome data specify the rational $Q_{\mathrm{in}}$. Permute the final six by the permutation in the positive data, giving $D_0,\ldots,D_8$. Use $L_a=D_a$ for $a<3$ and $L_3=D_3+\sum_{k=4}^8 q_kD_k$. Its unit $D_3$ coefficient gives independence from $L_{\mathrm{in}}=\operatorname{span}_{\mathbb R}\{I,A,B\}$.

Use ten preparations $b_j=O(v_j+i\varepsilon\gamma_j e_4)$ with real $v_j$, each with one of its first four coordinates fixed at one, and effects $X_j=\sum_a c_{ja}L_a$. With four entries of $v_j$, four coefficients $c_{ja}$ and one $\gamma_j$ per block, followed by five $q_k$, there are 95 real coordinates. Fixing coordinates 11, 35, 50 and 53 gives a square system of 91 equations in 91 variables, with zero-based chart indices.

- Select five of the six real components of each $y_j=X_jG_cv_j$ to vanish. For $n_j=G_cv_j$, Hermiticity gives $\operatorname{Im}(n_j^\dagger y_j)=0$. The omitted coefficient of this identity stays nonzero, so all six components vanish and $n_j\ne0$.
- Select 31 of the 60 real upper-triangular output entries in the four input directions. Equate $\sum_j c_{ja}(v_{ji}v_{j\ell}+\mathbf1_{i=\ell=4}\varepsilon^2\gamma_j^2)$ to the corresponding entries of $(I_3\otimes O^{\mathsf T})H_\varepsilon(I_3\otimes O)$.
- Select ten of the sixteen scaled imaginary entries at $(i,4)$ with $i<4$. Put $Z_c=O^{\mathsf T}z$ and let $r_a$ be the coordinates of $A$. The equations are $\sum_j c_{ja}v_{ji}\gamma_j+r_a\operatorname{Im}((Z_c)_i\overline{(Z_c)_4})=0$. These auxiliary equations are imposed also at zero. Multiplication by $\varepsilon$ recovers the physical equality.

The sliced-kernel action of $\sum_a L_a\otimes R_a$ is $\sum_a L_aG_cR_a^{\mathsf T}$. Symmetry removes the transpose for real symmetric outputs, and skew symmetry gives one common minus sign. Both sides kill the kernel in the real and scaled imaginary parts separately, using $G_ce_4=0$ for the atom tensors and $AGh=AGw=0$ for the target perturbation. An invertible complementary $29\times29$ minor forces equality of the omitted real entries. For the skew entries only the last column of the action survives, and an invertible $6\times6$ minor of real and imaginary components of $L_aG_ce_i$ forces the six omitted coordinates. Both minors are certified uniformly on the box.

Write $s=(\varepsilon-1/(2\cdot10^8))/(1/10^8)$ and use the rational quadratic predictor $p(s)$ in the positive data, with closed sup-norm box of radius $R=10^{-11}$ on the stated slice. Invert exactly the rational midpoint of the outward enclosure of the Jacobian at $p(0)$, then round the inverse to the dyadic point matrix $L$. The residual along the predictor has degree at most eight, and its free-variable Jacobian degree at most six. Evaluate at nine and seven integer nodes and enclose coefficients using exact inverse Vandermonde matrices. The weighted absolute coefficient sums with weights $2^{-j}$ bound the polynomials on $|s|\le1/2$. For movement off the curve use the product change $x\,\delta y+\delta x\,y+\delta x\,\delta y$. Outward dyadic arithmetic on the grid $2^{-100}$ gives

$$
\sup_{|s|\le1/2}\frac{\|Lf(p(s),\varepsilon(s))\|_\infty}{R}<\frac1{10},
\qquad
\sup_{\substack{|s|\le1/2\\\|p-p(s)\|_\infty\le R}}
\|I-LD_pf(p,\varepsilon(s))\|_\infty<\frac25 .
$$

The second bound makes $L$ invertible. The map $p\mapsto p-Lf(p,\varepsilon(s))$ is a contraction into the interior of the box. For each real parameter the root is unique in the prescribed slice and box. The interval replay proves positive definite principal two-by-two blocks and nonzero pairwise wedges. At the root the nonzero normals give ten PSD effects of rank exactly two by interlacing. The fourth coefficients give the full projector relation with five of each sign. All preparation pivots lie off the last axis, so the construction omits $\mathbb C h$ even at zero. [Complete proof, §§1–2](../ppt-ten-exact-preparations-20261202/proof.txt) · [Positive audit, §§1–3](../ppt-ten-exact-preparations-20261202/positive-audit.txt)

For the physical normalization put $N=\operatorname{Tr}_{\mathrm{out}}H_\varepsilon=5I_3+(1/10-5q+\varepsilon\|z\|^2)A\succ(22/5)I_3$. In the trace-one Choi convention,

$$
\begin{aligned}
E_j&=\|b_j\|^2(N^{-1/2}X_jN^{-1/2})^{\mathsf T},&
\sigma_j&=\frac{b_jb_j^\dagger}{\|b_j\|^2},\\
J_\varepsilon&=\frac{(N^{-1/2}\otimes I_5)H_\varepsilon(N^{-1/2}\otimes I_5)}3
=\frac13\sum_j E_j^{\mathsf T}\otimes\sigma_j,&
\sum_jE_j&=I_3 .
\end{aligned}
$$

The channel is $R\mapsto\sum_j\operatorname{tr}(E_jR)\sigma_j$. The normalization is reversible and preserves ranks and preparation lines, so the physical lower bound transfers to the channel. The construction attains total effect rank twenty. The minimum total effect rank is a separate quantity.

**Proposition 6.2 (rank-three endpoint realization and local obstruction).** At $\varepsilon=0$ there is also a ten-outcome realization with a rank-three effect on $\mathbb C h$ and nine rank-two effects, of total rank twenty-one. An open neighborhood of this realization excludes ten-outcome solutions at positive $\varepsilon$ in the stated interval.

Use the same $O$ and the unpermuted input basis. There are 81 coordinates with five fixed, 45 selected kernel equations and 31 selected real equations. The first preparation is $e_4$ and the other nine are real with fixed pivots. At radius $10^{-11}$ the exact rational midpoint inverse gives displacement divided by radius and derivative defect each below $1/2$. The omitted real minor gives the full equality. Leading minors certify the first effect and two-by-two blocks with nonzero normals certify the other nine. The lines are distinct. Nearby, positive definiteness keeps the first preparation on $\mathbb C h$. For the other nine, the nonzero real functional $r(G_cv_j)_1+2(G_cv_j)_2$ forces the paired normals to be real proportional. In the pivot chart the preparations become $v_j+i t_je_4$ with $t_j$ real. The nine columns $(c_{ja}v_{ji})_{a,i}$ must match the target $-\varepsilon(r_a\operatorname{Im}((Z_c)_i\overline{(Z_c)_4}))_{a,i}$. The doubled-box augmented $10\times10$ minor on rows $0,1,2,3,5,6,7,9,10,11$ is nonsingular while all 81 real coordinates vary. The target is outside the span for every positive $\varepsilon$, regardless of the real shifts. This is the local companion to Theorem 6.3. [Complete proof, §§4–5](../ppt-ten-exact-preparations-20261202/proof.txt) · [Endpoint audit](../ppt-ten-exact-preparations-20261202/endpoint-audit.txt)

**Theorem 6.3 (global exclusion of the kernel line at ten).** For $0<\varepsilon\le10^{-8}$, every ten-outcome realization omits $\mathbb C h$. Consequently all effects in such a realization have rank at most two.

Use the full-support relation and four-dimensional input span of Proposition B.1 and the #204 proof. The real image of $G$ meets an ordinary rank-two normal line nontrivially in real dimension one, making the projected preparation real up to phase. The exceptional normal is spanned by $(i\kappa,1,-r/2)^{\mathsf T}$. The map from $L_{\mathrm{in}}$ sending an effect to its action on this exceptional normal is injective. The rank-one rays in the four-dimensional input span are independent, because four independent rank-one effects would whiten to a four-column frame in dimension three and make $I,A,B$ simultaneously real after congruence. This contradicts the triangle product $B_{01}B_{12}B_{20}=i/2500$. When the rank-one input vectors span only a plane, effects supported there have dimension at most two by the absence of a common eigenline of $A,B$. The exceptional rank-two ray, when present, is independent of the rank-one rays by the one-dimensional bound on effects supported on the exceptional plane. [Complete proof, §5](../ppt-ten-exact-preparations-20261202/proof.txt) · [Positive audit, §§2 and 4](../ppt-ten-exact-preparations-20261202/positive-audit.txt)

Under orthogonal projection $P$ onto $h^\perp$, the target output factors are real since $Pz=(1+i)w/2$. Entrywise imaginary part on the Hermitian output factor is real-linear. Independence of the rank-one and exceptional rays forces each ray's imaginary covariance separately to vanish. For relation coefficients $d_j$, replace $b_j$ by $\sqrt{|d_j|}b_j$ and $X_j$ by $X_j/|d_j|$. Effects on the same ray then coincide and have the same sign by their nonzero quotient classes. Mix only the columns whose projected projectors have nonzero imaginary part. The real covariance admits a real factor related by unitary column mixing, and the same mixing of the full columns preserves the tensor and each sign basis. An $h$ column projects to zero and remains intact even when its effect lies on a mixed ray.

If an $h$ column were present, form its weighted sign basis $U$ with $h$ last and real. The other sign is $UW$ for a unitary $W$ whose first four rows are real, because the projected columns of both signs are real up to phase. The last row of $W$ is real up to one phase. The first four entries in the last column of $U^{-1}MU^{-\dagger}$ have a common phase for all $M=I,T,C_\varepsilon$. For $\xi=U^{-\dagger}e_4$, one rotation makes $P\xi,PT\xi,PC_\varepsilon\xi$ real. Then $\operatorname{Im}\xi\in\mathbb Rh$, and $PTh=Th\ne0$ forces $\xi$ real. Yet $\operatorname{Im}(PC_\varepsilon\xi)=-\varepsilon(h^{\mathsf T}\xi)w/2\ne0$, since $\xi$ pairs nontrivially with the $h$ column. [Complete proof, §5](../ppt-ten-exact-preparations-20261202/proof.txt)

**Proposition 6.4 (input-span and projection restrictions).** On the whole interval every realization has at least eight effects outside $L_{\mathrm{in}}$ and at least eight distinct nonzero preparation lines after projection onto $h^\perp$ and aggregation. At exactly eight projected lines there is one real projector relation up to scale, with four columns of each sign spanning $h^\perp$. All eight aggregated effects have nonzero class modulo $L_{\mathrm{in}}$. At ten outcomes at most two preparation lines lie in $V=\operatorname{span}_{\mathbb C}\{h,w\}$.

Contracting in the input quotient places each effect outside $L_{\mathrm{in}}$ on the support of a single real projector relation on those terms. With seven or fewer such terms its two signs would span a common space $K$ of dimension at most three. Take $\xi\ne0$ perpendicular to $K+\mathbb C h$ and use $\psi(I)=-y_*$, $\psi(A)=1$, $\psi(B)=0$ for $y_*=(\sqrt{10001}-1)/200$. The allowed input-span rays off $h$ are $A$ and $X_\pm=I+y_*A\pm10\sqrt{y_*}B$. Contributions on $\xi$ are nonnegative but $C_\varepsilon-y_*I$ is negative definite. In particular the three outside effects of Theorem 5.1 cannot all occur with only seven additional outcomes.

Orthogonal projection preserves the paired constraints, and the same negative contraction forces the relation-support span to be all of $h^\perp$. At exactly eight projected lines each sign is a basis. The compression of $T$ has four simple eigenvalues, one between each pair of poles of $\sum_t h_t^2/(t-\lambda)=0$. In the eigenvectors $x_\lambda=(T-\lambda I)^{-1}h$, distinct eigenvalues give

$$
x_\lambda^{\mathsf T}C_\varepsilon x_\mu
=\frac{\|h\|^2}{100}-q(e^{\mathsf T}x_\lambda)(e^{\mathsf T}x_\mu)+\frac{\varepsilon\|h\|^4}{8}.
$$

Since $e^{\mathsf T}x_{-\lambda}=-e^{\mathsf T}x_\lambda$, the mirror-pair edges and some edge between pairs are positive. Thus there is no proper common reducing space of the compressed $T,C_\varepsilon$. After whitening the common signed sum, a second relation would give a nonscalar operator diagonal in both sign bases, splitting every compressed output matrix and the whitened identity. Reversing whitening would give the forbidden common reduction. Quotient contractions and negativity give the eight nonzero classes.

If three ten-outcome lines lay in $V$, one sign would contain two and the other at least one. Take nonzero $\xi$ orthogonal to the at most four outside columns of the latter sign. The relation projected on $V^\perp$ forces $\xi$ orthogonal to the three outside columns of the first sign. Every line in $V$ other than $\mathbb Ch$ gives the first input line as paired normal, even when the preparation is real. Choose any corresponding effect as the fourth direction $Q$ using its nonzero quotient class. The $I$ and $B$ coefficients in $I,A,B,Q$ are the $00$ entry and ten times the real $01$ entry, both zero on every such effect. Then $I\xi,T\xi$ lie in $\mathbb Ch$ if $h$ occurs and vanish otherwise. Both contradict $\xi\ne0$ and $Th\in h^\perp\setminus\{0\}$. [Complete proof, §§3 and 6](../ppt-ten-exact-preparations-20261202/proof.txt) · [Positive audit, §5](../ppt-ten-exact-preparations-20261202/positive-audit.txt)

**Corollary 6.5 (nonreal preparations at ten).** At positive $\varepsilon$, a ten-outcome realization has at least two nonreal preparation projectors. If their input effects span two real dimensions, all those effects are supported on the last two physical input coordinates. If the effects of the nonreal outcomes are independent, every nonreal preparation lies in $V$. Exactly two nonreal preparations exhaust its two possible lines, and exactly three nonreal outcomes with independent effects are impossible.

The imaginary tensor is nonzero and the imaginary part of the full relation excludes a single nonreal projector. Contraction gives $A$ in the real span of the corresponding effects, so the span has dimension at least two by the nonzero quotient classes. In dimension two if $Y_{00}>0$ for one effect $Y$, the others are $\alpha A+\beta Y$ with $\beta>0$ by positivity and the quotient classes. Testing a vector in $\ker Y$ rules out $\alpha<0$, and complementary kernels give positive definiteness for $\alpha>0$. This forces $\alpha=0$, contradicting dimension two. When the effects are independent, dual contraction isolates each imaginary projector as a nonzero multiple of $wh^{\mathsf T}-hw^{\mathsf T}$. Its range is the real span of the real and imaginary parts of the preparation, giving the claim by Proposition 6.4. [Complete proof, §6](../ppt-ten-exact-preparations-20261202/proof.txt) · [Positive audit, §5](../ppt-ten-exact-preparations-20261202/positive-audit.txt)

### 6.6. Source and replay

This repository-derived synthesis retains the conditional scope of Theorem 4.1. The alternative endpoint audit predates the rank-twenty synthesis. Its contraction and local obstruction concern the rank-twenty-one model. The rank-twenty-three eleven-outcome model remains valid throughout the same interval. [Pinned #204 manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/3ff75f80c2565428b6323aa4a4639dc5d971e869/docs/develop/theory/COMPLEX_PPT_RANK14_PRODUCT_LENGTH_AND_OUTCOME_BOUNDS.md) · [Pinned #208 manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/0d7f66a2a40002a83b7eb86ad35a2cb8144e3a43/docs/develop/theory/COMPLEX_PPT_RANK14_PRODUCT_LENGTH_AND_OUTCOME_BOUNDS.md)

Run from the repository root with Python 3 and SymPy 1.14.0. Both ten-outcome replays use the published eleven-outcome input basis and the original witness's outward dyadic arithmetic. The independent interval implementation in the positive audit uses python-flint 0.6.0. [Corrected complete proof](../ppt-ten-exact-preparations-20261202/proof.txt) · [Closed-interval data](../ppt-ten-exact-preparations-20261202/positive_data.py) · [Closed-interval replay](../ppt-ten-exact-preparations-20261202/positive_replay.py) · [Endpoint data](../ppt-ten-exact-preparations-20261202/endpoint_data.py) · [Endpoint replay](../ppt-ten-exact-preparations-20261202/exact_replay.py) · [Positive audit](../ppt-ten-exact-preparations-20261202/positive-audit.txt) · [Endpoint audit](../ppt-ten-exact-preparations-20261202/endpoint-audit.txt) · [Pinned eleven-outcome basis](https://github.com/the-omega-institute/trureturing-source-theories/blob/0d7f66a2a40002a83b7eb86ad35a2cb8144e3a43/docs/develop/ppt-eleven-preparation-20261202/counterexample.py) · [Pinned interval dependency](https://github.com/the-omega-institute/trureturing-source-theories/blob/3ff75f80c2565428b6323aa4a4639dc5d971e869/docs/develop/ppt-preparation-complex-lower-20261202/replay.py) · [Pinned original witness arithmetic](https://github.com/the-omega-institute/trureturing-source-theories/blob/3ff75f80c2565428b6323aa4a4639dc5d971e869/docs/develop/theory-ppt-rank14-length-20261201/replay.py)

~~~sh
python3 -B docs/develop/ppt-ten-exact-preparations-20261202/positive_replay.py
python3 -B docs/develop/ppt-ten-exact-preparations-20261202/exact_replay.py
python3 -B docs/develop/ppt-eleven-preparation-20261202/counterexample.py
~~~

## 追加锚（本行以下为增补区）
