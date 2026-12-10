# Ordinary Petz marginal noise and boundary testing, continuation XX

This volume continues [Continuation XIX](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIX.md), through §1108, at Theory source `254d08ed01e0c8b08a34ce1c3d6fef6c53d07dba`. It gives faithful quantitative collective-testing bounds for the same controlled-phase partial-trace experiment. Logarithms are natural, trace norms are unhalved, and testing priors are equal. The statements are ordinary finite-dimensional mathematics with exact arithmetic certificates; no Lean verification or formal acceptance is asserted. The volume follows the append-only Theory source convention and ends with its terminal append anchor.

## 1109. Explicit faithful full-Bloch separation on common original flags

Section 1108 already proves qualitative separation of matched one-copy ordinary Petz risks, a rank-one pair with different risks at every larger copy number, and faithful continuation for any prescribed finite set of copy numbers. The contribution here is a different, explicitly specified faithful rank-three pair, directed rational risk gaps, a finite common-loss witness, and a certified uniform range of local parameters. This does not replace or strengthen §1108's assertion of inequality at every integer $N\ge2$ for its rank-one pair.

**Theorem 1109.1 (Faithful quantitative collective separation).** There are two assignments of phases, denoted $L$ and $H$, to sixteen common fixed positive classical flags, and a faithful qubit source $A_h=B+hD$, for which the following hold for every $0<h\le1/100$.

The channel is the same original partial trace. The two experiments have identical retained source/reference pair, original source/reference environmental marginals, and full original source/reference spectra. Their true relative-entropy losses agree exactly, and their actual one-copy residuals are

$$
e_L(h)=e_H(h)=\frac{13}{100}h.
\tag{1109.1}
$$

All these equalities compare the two experiments at the same $h$. The returned environmental and retained marginals are their actual Petz marginals; equality of those returned marginals is not asserted. The full affine Bloch residual has rank three for every $h>0$.

Let $R_{k,N}(h)$ be the optimal risk for testing the actual original source of experiment $k$ against its own ordinary Petz return at $N$ iid copies. For every integer $N\ge1$,

$$
\begin{gathered}
0<h\le\frac1{2000},\qquad
\frac{127}{4}\le Nh^2\le\frac{129}{4}
\quad\Longrightarrow\quad
R_{H,N}(h)<\frac1{25}<\frac7{100}<R_{L,N}(h),\\
0<h\le\frac1{2000}
\quad\Longrightarrow\quad
\frac{R_{H,N}(h)}{R_{L,N}(h)}
\le2\exp\!\left(-\frac{Nh^2}{25}\right).
\end{gathered}
\tag{1109.2}
$$

The lower bound applies to every collective POVM in experiment $L$. The upper bound is attained or improved by the actual Helstrom effect in experiment $H$.

In particular, the entirely finite choice

$$
h=\frac1{2000},\qquad N=128000000,
\qquad e_L=e_H=\frac{13}{200000}
\tag{1109.3}
$$

obeys (1109.2), with the same strictly positive true total loss in both experiments and

$$
11.947882744024045115
<N\Delta(h)<
11.947882744024045116.
\tag{1109.4}
$$

*Proof.* The explicit laws and physical states are constructed below. Lemma 1110.1 proves the all-POVM inequalities. Proposition 1111.1 gives uniform overlap estimates on the entire interval $[0,1/2000]$ and proves (1109.2). Section 1112 evaluates the true finite loss independently of those overlap estimates. None of these steps requires forming a matrix of size exponential in $N$.

Put

$$
\begin{gathered}
b=(14/15,0,-14/75),\qquad d=(9/10,-3/10,3/10),\\
B=\frac{I+b\cdot\boldsymbol\sigma}{2},\qquad
D=\frac{d\cdot\boldsymbol\sigma}{2},\qquad A_h=B+hD,\\
m=\frac{38161}{38365},\quad M=\operatorname{diag}(m,m,1),\quad
q=Mb,\quad Q=\frac{I+q\cdot\boldsymbol\sigma}{2},\\
\gamma=\frac{23}{75},\qquad \eta=\frac{36989}{115095}.
\end{gathered}
\tag{1109.5}
$$

The Pauli convention is $Y_{01}=-i$. Exact substitution gives $|b|^2+\gamma^2=|q|^2+\eta^2=1$. The matrices $B,Q,A_{1/100}$ have positive upper-left entry and determinant. The affine segment from $B$ to $A_{1/100}$ is therefore faithful. In particular $A_h$ and $P_h=\Phi_m(A_h)$ are faithful throughout this segment.

The physical roots, inherited from §1107.1, are

$$
\sqrt B=\frac{(1+\gamma)I+b\cdot\boldsymbol\sigma}{2\sqrt{1+\gamma}},
\qquad
Q^{-1/2}=\frac{(1+\eta)I-q\cdot\boldsymbol\sigma}{\eta\sqrt{1+\eta}}.
$$

For $V_z=\operatorname{diag}(1,z)$, define

$$
\begin{gathered}
L_D=Q^{-1/2}\Phi_m(D)Q^{-1/2},\quad
W_z=\sqrt B\,V_z^*L_DV_z\sqrt B,\quad R_z=D-W_z,\\
T_z(h)=\sqrt B\,V_z^*Q^{-1/2}P_hQ^{-1/2}V_z\sqrt B
       =B+hW_z,\qquad A_h-T_z(h)=hR_z.
\end{gathered}
\tag{1109.6}
$$

For the rational phases below, $W_z$ and $R_z$ have rational real and imaginary entries: the root scalars cancel in their congruences. Every $T_z(h)$ is faithful, since $P_h$ is faithful and the congruence is invertible. The exact replay additionally checks the selected returned endpoints at $h=1/100$.

For real rational $u$, write $z(u)=(1+iu)/(1-iu)$. In the indicated order, take

$$
\begin{aligned}
u_L&=(0,1/12,1/8,-1/4),&
z_L&=(1,(143+24i)/145,(63+16i)/65,(15-8i)/17),\\
u_H&=(0,1/25,8,-1/25),&
z_H&=(1,(312+25i)/313,(-63+16i)/65,(312-25i)/313).
\end{aligned}
\tag{1109.7}
$$

For each selected phase, $\det R_z<0$. Hence, writing
$R_z=(\alpha_zI+v_z\cdot\boldsymbol\sigma)/2$, its actual norm is
$\ell_z=\|R_z\|_1=|v_z|$, the positive square root of a positive rational. Define the exact four weights of each law by

$$
\begin{pmatrix}
1&1&1&1\\
\Re z_1&\Re z_2&\Re z_3&\Re z_4\\
\Im z_1&\Im z_2&\Im z_3&\Im z_4\\
\ell_{z_1}&\ell_{z_2}&\ell_{z_3}&\ell_{z_4}
\end{pmatrix}
\begin{pmatrix}w_1\\w_2\\w_3\\w_4\end{pmatrix}
=\begin{pmatrix}1\\m\\0\\13/100\end{pmatrix}.
\tag{1109.8}
$$

This is an exact algebraic specification, rather than a definition by rounded numerical weights. To see explicitly what its certificate proves, let $C$ be the first three rows of the displayed matrix, put

$$
p=C_{1:3}^{-1}(1,m,0)^{\mathsf T},\qquad
n=-C_{1:3}^{-1}C_4,
$$

where $C_{1:3}$ comprises the first three columns. Then

$$
t=\frac{13/100-\sum_{i=1}^3p_i\ell_{z_i}}
        {\ell_{z_4}+\sum_{i=1}^3n_i\ell_{z_i}},\qquad
w=(p_1+n_1t,p_2+n_2t,p_3+n_3t,t).
\tag{1109.9}
$$

All coefficients $p_i,n_i$ are rational. Integer-square-root brackets prove that the denominator is separated from zero and every weight is positive. An independent audit uses the last three columns as its pivot instead. For orientation, the weights are

$$
\begin{aligned}
w_L&\simeq(0.909895385535154275,0.005365898451490577,
0.054397383842506513,0.030341332170848634),\\
w_H&\simeq(0.739324602452318122,0.125682363669250489,
0.002280994887670580,0.132712038990760807).
\end{aligned}
$$

Their defining identities give exactly $\sum_iw_{k,i}=1$, $\sum_iw_{k,i}z_{k,i}=m$ and $\sum_iw_{k,i}\ell_{z_{k,i}}=13/100$. Equation (1109.6) proves (1109.1) for all the indicated $h$.

To obtain the same original flags in the same order, use labels $(i,j)$ with common positive weights

$$
\pi_{ij}=w_{L,i}w_{H,j},\qquad 1\le i,j\le4.
\tag{1109.10}
$$

Experiment $L$ assigns $z_{L,i}$ to label $(i,j)$ and experiment $H$ assigns $z_{H,j}$. Write this assigned phase as $z_{k,ij}$. On the common system/environment space define

$$
\begin{aligned}
\rho_{k,h}&=\bigoplus_{i,j}\pi_{ij}V_{z_{k,ij}}A_hV_{z_{k,ij}}^*,\\
\sigma_k&=\bigoplus_{i,j}\pi_{ij}V_{z_{k,ij}}BV_{z_{k,ij}}^*,\\
Y_{k,h}&=\bigoplus_{i,j}\pi_{ij}V_{z_{k,ij}}T_{z_{k,ij}}(h)V_{z_{k,ij}}^*.
\end{aligned}
\tag{1109.11}
$$

The first moments give $\operatorname{Tr}_E\rho_{k,h}=P_h$ and $\operatorname{Tr}_E\sigma_k=Q$. Direct substitution in the ordinary Petz map for $\sigma_k$ and $\operatorname{Tr}_E$ proves that its return of $P_h$ is exactly $Y_{k,h}$. Its trace is one, since

$$
\sum_{i,j}\pi_{ij}\operatorname{Tr}T_{z_{k,ij}}(h)
=\operatorname{Tr}(Q^{-1/2}P_hQ^{-1/2}Q)=1.
\tag{1109.12}
$$

The original environmental marginals are both $\operatorname{diag}(\pi_{ij})$. The returned mass at label $(i,j)$ is

$$
\pi_{ij}\bigl(1+h\operatorname{Tr}W_{z_{k,ij}}\bigr),
\tag{1109.13}
$$

and all selected trace slopes are nonzero. Their law averages vanish exactly. For example the slope at $z=1$ in both lists is $6500983011574716/162561889082940625$. Thus even at finite positive $h$ the returned masses are not reset to the original masses. Its retained marginal is precisely $\sum_{i,j}\pi_{ij}V_zT_z(h)V_z^*$.

Each block's original eigenvalues are $\pi_{ij}$ times the eigenvalues of $A_h$ or of $B$. The two full original spectra therefore agree. The unused index in each experiment is an independent classical split: appending it conditionally according to the other law, and discarding it, are reciprocal state-preserving channels on both hypotheses. These channels tensorize. Consequently the four-phase calculations give exactly the sixteen-flag testing risks at every copy number.

Finally write $v_z=v_0+(\Re z)v_c+(\Im z)v_s$. The formulas of §1107.1 apply with source displacement $hd$. Already for the unscaled tangent $d$, the exact determinant is

$$
\det[v_0\ v_c\ v_s]
=-\frac{9959420017467403861251684156093806301219806622}
        {23228096289585093425038032116480820855712890625}\ne0.
\tag{1109.14}
$$

At displacement $hd$ it is multiplied by $h^3$. In particular $d_y=-3/10$ and $b_zd_x-b_xd_z=-56/125$ are both nonzero. The example is faithful and genuinely has all three Bloch directions. $\square$

## 1110. Bounds for the actual collective effects

**Lemma 1110.1 (Full-state operational sandwich).** For arbitrary finite-dimensional density matrices $\rho,Y$, define their affinity and root fidelity by

$$
a=\operatorname{Tr}\sqrt\rho\sqrt Y,\qquad
f=\|\sqrt\rho\sqrt Y\|_1.
$$

Their optimal equal-prior risk at $N$ iid copies obeys

$$
\frac{1-\sqrt{1-f^{2N}}}{2}
\le R_N
=\inf_{0\le E\le I}
\frac{\operatorname{Tr}\rho^{\otimes N}(I-E)+\operatorname{Tr}Y^{\otimes N}E}{2}
\le\frac{a^N}{2}.
\tag{1110.1}
$$

*Proof.* Maximizing $\operatorname{Tr}E(\rho-Y)$ over $0\le E\le I$ gives the positive spectral projection, hence $R_1=1/2-\|\rho-Y\|_1/4$.

For completeness the affinity estimate has an elementary proof. Put $S=\sqrt\rho$, $T=\sqrt Y$, $D_0=S-T$, and $U=\operatorname{sign}D_0$. Trace-norm duality gives

$$
\|\rho-Y\|_1\ge\operatorname{Tr}U(SD_0+D_0T)
=\operatorname{Tr}|D_0|(S+T)
\ge\operatorname{Tr}D_0^2=2-2a.
$$

For the last inequality diagonalize $D_0$. On an eigenvector with eigenvalue $d_i$, positivity gives $\langle S+T\rangle\ge|\langle S-T\rangle|=|d_i|$; multiply by $|d_i|$ and sum. This is the required Powers–Størmer estimate.

Polar decomposition of $\sqrt\rho\sqrt Y$ supplies vectorized square-root purifications with overlap $f$. Their pure-state half trace distance is $\sqrt{1-f^2}$. Partial trace is trace-norm contractive, by duality with $K\mapsto K\otimes I$, so $\|\rho-Y\|_1/2\le\sqrt{1-f^2}$. This proves the needed upper Fuchs–van de Graaf distance estimate. Both $a$ and $f$ tensorize, yielding (1110.1). The bound on the infimum bounds every effect, including effects that mix flags. $\square$

For (1109.11), undoing the same controlled rotations on both hypotheses gives the actual overlaps

$$
a_k(h)=\sum_iw_{k,i}\operatorname{Tr}\sqrt{A_h}\sqrt{T_{z_{k,i}}(h)},\qquad
f_k(h)=\sum_iw_{k,i}\|\sqrt{A_h}\sqrt{T_{z_{k,i}}(h)}\|_1.
\tag{1110.2}
$$

Here $T_z(h)$ is subnormalized in each block. For a trace-one qubit $A$ and any positive qubit $T$, put $s_A=\sqrt{\det A}$, $s_T=\sqrt{\det T}$ and $t=\operatorname{Tr}T$. The exact formulas are

$$
\begin{aligned}
\|\sqrt A\sqrt T\|_1^2
&=\operatorname{Tr}AT+2s_As_T,\\
\operatorname{Tr}\sqrt A\sqrt T
&=\frac{\operatorname{Tr}AT+s_T+s_At+2s_As_T}
{\sqrt{(1+2s_A)(t+2s_T)}}.
\end{aligned}
\tag{1110.3}
$$

The second follows by multiplying $\sqrt A=(A+s_AI)/\sqrt{1+2s_A}$ and $\sqrt T=(T+s_TI)/\sqrt{t+2s_T}$. These formulas retain every branch trace correction.

The actual optimal collective measurement can also be specified without forming it numerically. Pinch an effect to the original flag tuples; both hypotheses are block diagonal, so this preserves its two expectations and $0\le E\le I$. At tuple $(z_1,\ldots,z_N)$, choose source on the positive spectral subspace of

$$
A_h^{\otimes N}-\bigotimes_{r=1}^N T_{z_r}(h),
\tag{1110.4}
$$

and restore the controlled rotations. The original tuple weight is the product of its original $\pi_{ij}$, whereas the returned tuple trace also contains $\prod_r\operatorname{Tr}T_{z_r}(h)$. This is an optimal full mixed-state test. A rank-one formula or a normalized conditional-branch risk is unnecessary.

## 1111. Exact uniform overlap and testing constants

**Proposition 1111.1 (Certified uniform local bounds).** For the fixed faithful data and laws of §1109, the full-state overlaps satisfy, for every $0<h\le1/2000$,

$$
a_H(h)\le1-\frac2{25}h^2,\qquad
f_L(h)\ge1-\frac{199}{10000}h^2,\qquad
-2\log f_L(h)<\frac1{25}h^2.
\tag{1111.1}
$$

*Proof.* Let $\lambda_1,\lambda_2$ be the eigenvalues of $B$, and express $R_z$ in a $B$ eigenbasis. Its local coefficients are

$$
c_z=\frac12\sum_{i,j}\frac{|(R_z)_{ij}|^2}
{(\sqrt{\lambda_i}+\sqrt{\lambda_j})^2},\qquad
b_z=\frac14\sum_{i,j}\frac{|(R_z)_{ij}|^2}{\lambda_i+\lambda_j}.
\tag{1111.2}
$$

The square-root derivative, obtained by solving the Sylvester equation, gives the first coefficient; expansion of (1110.3) gives the second. Each branch overlap has constant term one and linear coefficient $\operatorname{Tr}W_z/2$. That coefficient cancels exactly after averaging with the original law. Thus

$$
a_k(h)=1-c_kh^2+h^3r_{a,k}(h),\qquad
f_k(h)=1-b_kh^2+h^3r_{f,k}(h),
\quad c_k=\sum_iw_{k,i}c_{z_i},\quad b_k=\sum_iw_{k,i}b_{z_i}.
\tag{1111.3}
$$

These formulas include trace-changing tangents. For rational evaluation write $R_z=(\alpha I+v\cdot\boldsymbol\sigma)/2$, $r^2=b\cdot b$ and $\beta=b\cdot v$. Then

$$
\begin{gathered}
o_z=\frac{v\cdot v-\beta^2/r^2}{4},\qquad
d_z^{\rm met}=\frac{\alpha^2+\beta^2/r^2-2\alpha\beta}{8\gamma^2},\\
c_z=d_z^{\rm met}+\frac{o_z}{1+\gamma},\qquad
b_z=d_z^{\rm met}+\frac{o_z}{2}.
\end{gathered}
\tag{1111.4}
$$

All these branch coefficients are rational. Positive-root intervals for the weights certify

$$
\begin{aligned}
0.082511183856573260&<c_H<0.082511183856573261,\\
0.019359084250314525&<b_L<0.019359084250314526,\\
c_H-2b_L&>1/25.
\end{aligned}
\tag{1111.5}
$$

Here are explicit uniform remainder certificates, rather than merely pointwise Taylor expansions:

$$
-\frac32\le r_{a,H}(h)\le\frac1{10},\qquad
-\frac{11}{50}\le r_{f,L}(h)\le-\frac7{100},
\qquad 0\le h\le\frac1{2000}.
\tag{1111.6}
$$

They are obtained entirely with rational interval arithmetic as follows. Represent every scalar expression by

$$
x(h)=x_0+x_1h+x_2h^2+h^3r_x(h),\qquad r_x(h)\in I_x,
\tag{1111.7}
$$

with exact rational coefficients and a rational interval $I_x$. The determinant and trace polynomials in (1110.3) have degree at most two, so their initial remainder is zero. Addition is componentwise. Multiplication uses full polynomial convolution, folding terms of degree at least three into the remainder interval with $h\in[0,1/2000]$.

For inversion set $p_x(h)=x_0^{-1}-x_1x_0^{-2}h+(x_1^2x_0^{-3}-x_2x_0^{-2})h^2$. If $x(h)p_x(h)=1+h^3u(h)$, the reciprocal remainder is $-u(h)/x(h)$. Every needed denominator is bounded strictly away from zero.

For square roots, the constant $x_0$ is a positive rational square. Set

$$
y_0=\sqrt{x_0},\quad y_1=\frac{x_1}{2y_0},\quad
y_2=\frac{x_2-y_1^2}{2y_0},\quad p_y(h)=y_0+y_1h+y_2h^2.
$$

The exact residual identity is

$$
\sqrt{x(h)}-p_y(h)
=h^3\frac{r_x(h)-2y_1y_2-hy_2^2}{\sqrt{x(h)}+p_y(h)}.
\tag{1111.8}
$$

Integer-square-root brackets enclose the remaining positive square root in the denominator. Applying these rules to each branch's two expressions (1110.3), then taking the positive-weight average, proves (1111.6). The aggregate constant and linear coefficients are imposed by their exact identities before enclosing the remainder. Independent interval errors in the weights are never treated as a nonzero linear term.

For clarity, the sharper rational interval computations give

$$
\begin{aligned}
-1.454152855213&<r_{a,H}(h)<0.087796078050,\\
-0.211984263051&<r_{f,L}(h)<-0.071820263178.
\end{aligned}
$$

Equations (1111.3), (1111.5) and (1111.6) give

$$
\begin{aligned}
\frac{1-a_H(h)}{h^2}
&\ge c_H-\frac{h}{10}>\frac2{25},\\
\frac{1-f_L(h)}{h^2}
&\le b_L+\frac{11h}{50}<\frac{199}{10000}.
\end{aligned}
$$

Finally $-\log(1-u)\le u/(1-u)$ for $0\le u<1$, and

$$
\frac{2(199/10000)}{1-(199/10000)(1/2000)^2}<\frac1{25}.
$$

This proves all of (1111.1). $\square$

To prove the uniform risk gap (1109.2), write $t=Nh^2$. When $127/4\le t\le129/4$, Lemma 1110.1 gives

$$
R_{H,N}\le\tfrac12e^{-2t/25}
\le\tfrac12e^{-127/50}<\frac{200}{5041}<\frac1{25}.
$$

Indeed $e^{127/100}>71/20$. Also $f_L(h)^{2N}>e^{-t/25}\ge e^{-129/100}>4/15$, since $e^{129/100}<15/4$. Consequently

$$
R_{L,N}>\frac{1-\sqrt{11/15}}2>\frac7{100};
$$

the last inequality is equivalent to $4/15>4(7/100)(93/100)$. The exponential brackets follow from the positive series for $e^x$ through degree $28$, with tail at most $x^{29}/[29!(1-x/30)]$.

Moreover $R_{L,N}\ge f_L^{2N}/4$, since $1-\sqrt{1-u}\ge u/2$. Thus for every $N\ge1$ in the stated $h$ interval,

$$
\frac{R_{H,N}}{R_{L,N}}
\le2\left(\frac{a_H}{f_L^2}\right)^N
\le2e^{-Nh^2/25}.
$$

In particular this ratio tends to zero whenever $h_N\to0$ and $Nh_N^2\to\infty$.

## 1112. Independent finite loss and exactly prescribed total loss

The direct-sum identity and the common retained pair give the same true loss in both experiments:

$$
\begin{aligned}
\Delta(h)
&=D(\rho_{k,h}\Vert\sigma_k)-D(P_h\Vert Q)\\
&=D(A_h\Vert B)-D(P_h\Vert Q)\\
&=F_m(b+hd)-F_m(b)-h\nabla F_m(b)\cdot d,\\
F_m(a)&=f_0(|a|)-f_0(|Ma|),\\
f_0(r)&=\tfrac12\bigl[(1+r)\log((1+r)/2)+(1-r)\log((1-r)/2)\bigr].
\end{aligned}
\tag{1112.1}
$$

This is the actual entropy Bregman identity of XVIII Theorem 1078.1 and XIX §1107. It is not the scalar radial support surrogate ruled out in §1107. Relative entropy is additive and the ordinary Petz map tensorizes, so the actual $N$-copy loss is $N\Delta(h)$ and the actual returned state is $Y_{k,h}^{\otimes N}$.

**Proposition 1112.1 (Independent finite constants).** At (1109.3), direct spectral-log evaluation of the two relative entropies, independently of the supplied replay's entropy-power series, gives (1109.4). Independent overlap enclosures also give

$$
\begin{aligned}
2.651319330197743866
&<-N\log a_H(1/2000)<2.651319330197743867,\\
1.243540717565564817
&<-2N\log f_L(1/2000)<1.243540717565564818.
\end{aligned}
\tag{1112.2}
$$

*Proof.* For $C=(I+c\cdot\boldsymbol\sigma)/2$, let $r_c=|c|<1$ and $\lambda_\pm=(1\pm r_c)/2$. The exact spectral formulas are

$$
\begin{aligned}
\operatorname{Tr}C\log C&=\lambda_+\log\lambda_++\lambda_-\log\lambda_-,\\
\operatorname{Tr}A\log C
&=\frac{\log\lambda_++\log\lambda_-}{2}
+\frac{a\cdot c}{2r_c}(\log\lambda_+-\log\lambda_-),
\end{aligned}
\tag{1112.3}
$$

where $a$ is the Bloch vector of $A$. Evaluate $D(A_h\Vert B)$ and $D(P_h\Vert Q)$ separately from these formulas and subtract. Every radius is enclosed with integer square roots. For a positive rational argument, reduce its logarithm using powers of two to an argument $y\in[1,2]$, and use

$$
\log y=2\sum_{j=0}^{n-1}\frac{z^{2j+1}}{2j+1}+\varepsilon_n,
\quad z=\frac{y-1}{y+1},\quad
0\le\varepsilon_n\le\frac{2z^{2n+1}}{(2n+1)(1-z^2)}.
\tag{1112.4}
$$

Negative logarithms are obtained by reciprocal arguments. Monotonicity extends the bounds to rational intervals. Applying this also to the overlaps in (1110.3) gives (1112.2). Their first lower endpoint exceeds $64/25$ and their second upper endpoint is below $32/25$. These constants and the uniform proof independently imply the finite risk gap. No large tensor powers or floating-point exponentiation enter the certificates. $\square$

**Theorem 1112.2 (An exactly loss-matched critical sequence).** There is a single positive constant $\mathcal L$, with

$$
11.884321034732448406<\mathcal L<11.884321034732448407,
$$

such that for every sufficiently large integer $N$ there is a unique sufficiently small $h_N>0$ satisfying $N\Delta(h_N)=\mathcal L$ exactly. The same two fixed laws (1109.8) and common weights (1109.10) then satisfy

$$
Nh_N^2\longrightarrow32,\quad
e_L(h_N)=e_H(h_N)=13h_N/100,\quad
\limsup_N R_{H,N}(h_N)<1/25<7/100<\liminf_N R_{L,N}(h_N).
\tag{1112.5}
$$

*Proof.* Faithful analyticity gives $\Delta(h)=\kappa h^2+O(h^3)$. Put $r=|b|$, $q_0=|Mb|$ and $H_0(r)=\operatorname{atanh}(r)/r$. Its actual coefficient is

$$
\begin{aligned}
\kappa=\frac12\bigg\{
&H_0(r)|d|^2+[\gamma^{-2}-H_0(r)]\frac{(b\cdot d)^2}{r^2}\\
&-H_0(q_0)|Md|^2-[\eta^{-2}-H_0(q_0)]\frac{(Mb\cdot Md)^2}{q_0^2}
\bigg\}.
\end{aligned}
\tag{1112.6}
$$

The independent reduced-log certificate gives

$$
0.371385032335389012<\kappa<0.371385032335389013.
$$

Define the exact constant $\mathcal L=32\kappa$, using (1112.6), rather than a rounded decimal target. Since $\Delta'(h)=2\kappa h+O(h^2)>0$ on some positive neighborhood, the intermediate value theorem gives the stated unique small solution for every sufficiently large $N$. It tends to zero, and dividing $N\Delta(h_N)=32\kappa$ by $\kappa$ proves $Nh_N^2\to32$.

These solutions eventually lie in the explicit window (1109.2). For the strict limiting statements one can use the actual local coefficients:

$$
\begin{aligned}
\limsup_N R_{H,N}(h_N)&\le\tfrac12e^{-32c_H}<\tfrac12e^{-64/25}<1/25,\\
\liminf_N R_{L,N}(h_N)&\ge\tfrac12(1-\sqrt{1-e^{-64b_L}})
>\tfrac12(1-\sqrt{13/18})>7/100.
\end{aligned}
$$

Here $71/20<e^{32/25}<18/5$, certified with the same positive exponential series, suffices. Uniform faithful Taylor remainders give $NO(h_N^3)=o(1)$ directly. No assertion of a Gaussian limiting risk or exact optimal Chernoff exponent is needed. $\square$

Along this sequence the flags, weights and two phase assignments remain constant, as does the prescribed true total loss $\mathcal L$. The source $A_{h_N}$, retained source $P_{h_N}$, and common residual $13h_N/100$ vary with $N$ while agreeing between the two experiments at each $N$. The finite total loss (1109.4) is different from $\mathcal L$; it is evaluated at the fixed finite choice (1109.3). The exact-loss theorem gives an eventual sequence, not a numerical threshold for its first $N$.

## 1113. Collective bounds for the inherited faithful score above five

This section transfers an existing finite fixture to testing bounds. The strict score above five and its full-Bloch physical verification belong to XIX §1107 and the supplied antecedent `petz-full-bloch/proof.txt`; they are not new high-score discoveries of this volume.

Keep the two original fair phases $(3\pm4i)/5$, each of weight $1/2$, and

$$
\begin{gathered}
\beta=625/62499,\quad \varepsilon=10^{-8},\quad m=3/5,\\
A=\begin{pmatrix}9/10&-1/275+i10^{-8}\\-1/275-i10^{-8}&1/10\end{pmatrix},\qquad
B=\frac1{1+\beta^2+\varepsilon^2}
\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix}.
\end{gathered}
\tag{1113.1}
$$

The original source/return pair, with its actual unequal returned masses, has

$$
\begin{aligned}
0.999936129631458281&<a<0.999936129631458282,\\
0.999948903660346299&<f<0.999948903660346300.
\end{aligned}
\tag{1113.2}
$$

Thus Lemma 1110.1 proves its actual all-copy bounds

$$
\frac{1-\sqrt{1-f^{2N}}}{2}\le R_N\le\frac{a^N}{2}
\qquad\text{for every integer }N\ge1.
\tag{1113.3}
$$

For interval-only use, replace $f$ on the left by the lower rational endpoint in (1113.2) and $a$ on the right by the upper endpoint. Equation (1110.3) proves the enclosures with the subnormalized returned $T$ and the original fair weights. The antecedent replay is rerun read-only, retains its own source attribution, and certifies $e_{\rm fair}^2/\Delta>101/20$ at this faithful finite reference. Its actual returned masses are about $0.499999999952000768$ and $0.500000000047999232$.

This fixture is distinct from the matched-residual pair of §1109. Neither (1113.3) nor (1109.2) says that $e^2/\Delta$ determines a testing exponent. In particular no critical matched-residual score above five is asserted.

## 1114. Attribution, exact evidence and outstanding scope

The quantitative construction, exact radical phase laws, finite witness, critical exact-loss sequence, and transfer (1113.3) originate in the supplied `complex-phase-mps-20261210/petz-critical-collective-transfer/proof.txt`, dated 10 December 2026. That source was based on Theory `7d5db07d93915abc55faa0bcd920ad5dcbac8893`, before §1108 was merged. The present audit uses the later fixed pin `254d08ed01e0c8b08a34ce1c3d6fef6c53d07dba` and explicitly credits §1108 for the qualitative matched-risk result. The explicit full-interval remainder certificates (1111.6), uniform numerical window and rate in (1109.2), and the separate spectral-log finite-loss check are added in this audit.

The carrier, physical roots, affine rank-three criterion and mass identities retain attribution to XIX Theorems 1107.1–1107.2. The actual loss formula retains attribution to XVIII Theorem 1078.1. Sections 1098–1099 supply earlier source-versus-own-Petz-return collective and critical constructions; their compared laws do not already impose the matched one-copy residual of §1109. The sixteen-label product split is the exact classical refinement principle also represented by `BKMFlagRefinementPetz` in the main library. The original library search additionally consulted `PetzPhysicalQubitRoot`, `PetzRetainedQubitPairing`, and `PetzBinaryProjectiveOverFive`. No new Lean result is claimed for the calculations here.

Lemma 1110.1 uses the standard Helstrom identity, Powers–Størmer affinity bound, and upper Fuchs–van de Graaf trace-distance bound, with the needed finite-matrix proofs supplied here. The quantitative fixture, interval certificates and explicit windows are repository-derived results. No general priority claim for equal-one-copy testing is made; §1108 records related Yang and Wu constructions and their different physical comparisons. No external literature search was performed during this bounded local audit.

The supplied `proof.txt`, `exact_core.py`, `replay.py` and original `replay-output.txt` were preserved. Rerunning `python3 -B replay.py` produced `audit-original-replay-output.txt`, identical to the saved output, with exit status zero. Its original pin line is a historical dependency record, not the pin of this later audit. The original replay's explicit assertions of positivity and $c_H>2b_L$ are valid; its printed enclosures also imply the stronger $c_H-2b_L>1/25$, which the independent audit asserts directly.

The companion `audit.py` reconstructs the matrices independently, uses a different rational pivot for the radical weights, derives affinity coefficients from the subnormalized qubit formulas, and encloses the uniform third remainders. It does not import either supplied Python module. It separately evaluates the two finite relative entropies by spectral logarithms, and checks the rational window and exponential constants. Its `audit-output.txt` records the exact checks and source hashes. The analytic all-$N$ conclusions follow from the proofs above and the certified inequalities, rather than from sampling $h$ or copy numbers.

For source identification, the pinned XIX file has Git blob `2d0daa47cf585fb67b77e50f1be6a5ec14153ff6` and SHA256 `0976b1de4b6ccddc387443db963b7cd5ff22bab2fa42f8aec84b76f48637379c`. The supplied proof has SHA256 `c10f9d96df46a45d8a8ca4384c4278ee580112c265c805acb46e0027598d5154`; the supplied replay has SHA256 `b2467f0afffc432d950cde3548764527255baa43dc2e34cae085dd60ffa02ad9`. Its read-only high-score antecedent replay has SHA256 `5dd4cd06fdedfb880d3580b5be3cc4d14d1a61083f94ee556d2301e7b170ec30`.

The drafting agent performed the exact reruns and finite certificates; a separate agent from the same model family independently reviewed the mathematical inequalities, refinement, scope and quantifiers. This is a local implementation with a parallel read-only review, not an external consensus or oracle result. The repository's `theory-volume-template` skill supplied the source-volume layout. All source and audit writes were confined to the supplied persistent research directory. No worktree, build, ingestion, Git mutation, publication, remote action or oracle was used.

The exact critical limiting risks, an exact Gaussian limiting experiment, optimality over all phase laws at matched residual, and a directed gap at every $N\ge2$ for this faithful pair remain unproved here. The all-source ordinary Petz coefficient-six inequality and the separate arbitrary-channel $C(2)=6$ conjecture also remain open. This volume establishes the specified faithful quantitative separation and keeps those questions separate.

## 追加锚（本行以下为增补区）
