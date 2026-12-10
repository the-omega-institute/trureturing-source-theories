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

## 1115. Exact simultaneous matching of finitely many ordinary Petz collective risks

This section extends [XIX, §1108](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIX.md), using the physical carrier and scalar risk formula of its original §1098. The source pin is `254d08ed01e0c8b08a34ce1c3d6fef6c53d07dba`. No result from another section of continuation XX is assumed. Logarithms are natural, trace norms are unhalved, priors are equal, and copies are iid within each fixed experiment.

Keep the finite faithful reference data of (1098.15):

$$
B=\frac1{115}\begin{pmatrix}81&45\\45&34\end{pmatrix},\qquad
Q=\frac1{115}\begin{pmatrix}81&27\\27&34\end{pmatrix},\qquad m=\frac35.
$$

For $A_\delta=\operatorname{diag}(1-\delta,\delta)$, $V_z=\operatorname{diag}(1,z)$ and $K_z=B^{1/2}V_z^*Q^{-1/2}$, put $T_{\delta,z}=K_zA_\delta K_z^*$. Given $d$ original labelled phases of mean $m$, each with weight $1/d$, the actual source, reference and ordinary Petz return for the channel $\operatorname{Tr}_E$ are

$$
\rho_\delta=\bigoplus_{j=1}^d\frac1d V_{z_j}A_\delta V_{z_j}^*,\qquad
\sigma=\bigoplus_{j=1}^d\frac1d V_{z_j}BV_{z_j}^*,\qquad
Y_\delta=\bigoplus_{j=1}^d\frac1d V_{z_j}T_{\delta,z_j}V_{z_j}^*.
\tag{1115.1}
$$

The blocks retain their actual traces. In particular no conditional return is normalized separately.

**Theorem 1115.1 (Prescribed finite risk equalities and inequalities).** Let $S,T$ be finite disjoint subsets of the positive integers, with $1\in S$; $T$ may be empty. There are a finite even $d$ and two phase assignments to the same $d$ original labels, all of weight exactly $1/d$, such that their rank-one experiments (1115.1) satisfy

$$
\begin{aligned}
R_{N,0}&=\widetilde R_{N,0} &&(N\in S),\\
R_{N,0}&\ne\widetilde R_{N,0} &&(N\in T),\\
\xi_0&\ne\widetilde\xi_0,\qquad
\xi_\delta=\lim_{N\to\infty}-\frac1N\log R_{N,\delta}.
\end{aligned}
\tag{1115.2}
$$

For every sufficiently small $\delta>0$ there are faithful phase experiments converging to these two assignments for which

$$
R_{N,\delta}=\widetilde R_{N,\delta}=R_{N,0}\quad(N\in S),\qquad
R_{N,\delta}\ne\widetilde R_{N,\delta}\quad(N\in T),\qquad
\xi_\delta\ne\widetilde\xi_\delta.
\tag{1115.3}
$$

At each $\delta$, including zero, the two experiments have the same source $I_d/d\otimes A_\delta$, retained pair $A_\delta,Q$, strictly positive true relative-entropy loss, original source and reference environmental marginals $I_d/d$, and full reference spectrum. The loss is equal between the experiments at each $\delta$; its value need not be constant in $\delta$. No common direction of the strict risk inequalities is asserted, and $d$ may depend on $S,T$.

*Proof.* Write the exact affine data from (1098.17), also used in (1108.3), as

$$
\begin{gathered}
R=\frac{108}{169},\qquad b=\frac{209853}{866125},\qquad
q=R+b=\frac{763353}{866125},\qquad o(a)=Ra+b,\\
L=\frac{4177}{5125}<1<U=\frac{8917}{5125},\qquad
x(a)=\frac{1106443-866125a}{400530}.
\end{gathered}
$$

For any $n$ coordinates $a_i\in(L,U)$, use the $d=2n$ separately labelled phases

$$
z_{i,\pm}=x(a_i)\pm i\sqrt{1-x(a_i)^2},\qquad
\pi_{i,\pm}=\frac1{2n}.
$$

Here $a_i$ is the actual conditional return trace at $\delta=0$, and $o(a_i)$ its unnormalized overlap with $A_0$. Since $x$ is affine and $x(1)=m$, the complete phase mean is $m$ exactly when $\mu(\mathbf a)=n^{-1}\sum_i a_i=1$. Choose an open interval $I$ about one with closure inside $(L,U)$ and $0<o(a)<a$ on its closure; this is possible because $0<o(1)=q<1$.

For $N\ge1$ define

$$
\begin{aligned}
G_N(a_1,\ldots,a_N)
 &=\sqrt{\left(1+\prod_{j=1}^N a_j\right)^2-4\prod_{j=1}^N o(a_j)},\\
J_N(\mathbf a)
 &=n^{-N}\sum_{i_1,\ldots,i_N=1}^nG_N(a_{i_1},\ldots,a_{i_N}),\\
f_s(a)&=o(a)a^{-s},\qquad
M(s,\mathbf a)=\frac1n\sum_i f_s(a_i),\qquad
C(\mathbf a)=\min_{0\le s\le1}M(s,\mathbf a).
\end{aligned}
\tag{1115.4}
$$

Indeed, if $t=\prod a_j$ and $j=\prod o(a_j)$, then $0<j<t$ and the radicand is $(1-t)^2+4(t-j)>0$. Thus every fixed $J_N$ is real analytic on $I^n$, including $N=1$. On the mean-one slice, Theorem 1098.2 gives the actual optimal collective risk $R_{N,0}=1/2-J_N/4$ and exponent $\xi_0=-\log C$. Its attaining effects read the original flag tuple and use the positive spectral projection in each source-minus-return block. We use these published formulas without repeating their derivation.

*Independent derivative coordinates.* Put $c_N=q^{N-1}$ and

$$
P_N(x)=(1+x)^2-4c_N(Rx+b),\qquad
H_N(x)=G_N(x,1,\ldots,1)=\sqrt{P_N(x)},\qquad
s_0=\frac{R-b}{2q}=\frac{38183}{169634}\in(0,1).
$$

On $I$, the $k=2+|S\cup T|$ functions

$$
1,\qquad H_N'\quad(N\in S\cup T),\qquad f_{s_0}'
\tag{1115.5}
$$

are linearly independent. To check the actual derivatives and their branch points, differentiate:

$$
\begin{aligned}
H_N'(x)&=\frac{1+x-2c_NR}{\sqrt{P_N(x)}},\\
H_N''(x)P_N(x)^{3/2}&=4c_N(R-b-c_NR^2),\\
\operatorname{disc}(P_N)&=16c_N(c_NR^2-R+b),\\
b-R(1-R)&=\frac{1701657}{146375125}>0,\qquad
R-b-qR^2=\frac{36446103}{989495845}>0.
\end{aligned}
\tag{1115.6}
$$

For $N=1$ the discriminant is positive; for $N\ge2$, $0<c_N\le q$ makes it negative. Every $P_N$ therefore has two simple roots. Distinct $N$ have disjoint root sets: subtracting their polynomials forces any common root to be $-b/R$, where $P_N=(1-b/R)^2\ne0$. Also $P_N(0)=1-4c_Nb\ge1-4b=26713/866125>0$.

Continue a putative linear relation among (1115.5) from $I$ along complex paths avoiding zero and the finitely many roots. Near a root $z$ of $P_N$, its derivative $H_N'$ has a nonzero inverse-square-root term, since $P_N'(z)\ne0$. All other terms have analytic local branches there. Its coefficient must vanish. Doing this for every $N$, including $N=1$, leaves only the constant and $f_{s_0}'$. But

$$
f_s'(x)=R(1-s)x^{-s}-sb x^{-s-1}
$$

is nonconstant for $s=s_0>0$, as its behavior at zero shows. The last two coefficients vanish too. Only local analytic continuations are used; no common global branch cut is required. Consequently there are $k$ distinct nodes $x_1,\ldots,x_k\in I$ whose evaluation matrix for (1115.5) is invertible: otherwise all evaluation vectors would lie in a proper subspace and give an identically zero nontrivial relation.

*A nontrivial empirical carrier and its minimizer.* Use these nodes as variable controls. At the base point add $M$ copies of each $1-\epsilon+d_M$ and $1+\epsilon+d_M$, where

$$
d_M=-\frac{\sum_{i=1}^k(x_i-1)}{2M},\qquad n=k+2M.
$$

The complete empirical mean is exactly one. For fixed small $\epsilon>0$ and large $M$, all coordinates lie in $I$, and their uniform law converges to $\nu_\epsilon=(\delta_{1-\epsilon}+\delta_{1+\epsilon})/2$. This two-point law has objective

$$
M_\epsilon(s)=\frac{f_s(1-\epsilon)+f_s(1+\epsilon)}2
=q+\frac{\epsilon^2}{2}\{qs^2+(b-R)s\}+O(\epsilon^4).
\tag{1115.7}
$$

The remainder is uniform together with two derivatives in $s\in[0,1]$, by Taylor expansion on a compact positive $a$-interval. The limiting quadratic has its unique minimizer at $s_0$. Thus the two-point minimizing power tends to $s_0$ and is interior for small positive $\epsilon$. It is unique because

$$
\partial_s^2 M_\epsilon(s)
=\mathbb E_{\nu_\epsilon}[o(a)a^{-s}(\log a)^2]>0.
$$

For fixed such $\epsilon$, the finite empirical objectives converge in $C^2([0,1])$ to $M_\epsilon$. Their minimizers therefore converge to its unique interior minimizer. The finite objectives are strictly convex as well: the two filler values differ, so at least one is different from one. For all sufficiently large finite $M$, the actual minimizing power $s_*$ is consequently unique and interior. The analytic implicit function theorem makes $s_*$ and $C$ analytic near this finite base point. No optimizer at the collapsed law $\delta_1$ is selected.

Freeze the $2M$ fillers and vary only the $k$ controls. If $\nu$ is the complete finite empirical law, exact differentiation and the envelope identity give

$$
\begin{aligned}
\partial_{x_i}\mu&=1/n,\\
\partial_{x_i}J_N&=\frac Nn\,
\mathbb E_{\nu^{\otimes(N-1)}}[\partial_1G_N(x_i,A_2,\ldots,A_N)],\\
\partial_{x_i}C&=\frac1n f_{s_*}'(x_i).
\end{aligned}
\tag{1115.8}
$$

The second formula counts all occurrences of the control in a tuple, including repeated labels; for $N=1$ the expectation is simply $H_1'(x_i)$. Multiply the rows by $n$, $n/N$ and $n$, respectively. First $M\to\infty$ at fixed $\epsilon$ replaces the expectations by those for $\nu_\epsilon$ and the minimizer by its two-point minimizer. Then $\epsilon\downarrow0$ gives exactly the invertible evaluation matrix (1115.5). Choose $\epsilon$ sufficiently small first and $M$ sufficiently large next. The actual finite Jacobian of

$$
\Phi:\mathbf x\longmapsto
\bigl(\mu,(J_N)_{N\in S\cup T},C\bigr)
$$

is invertible. These are analytic auxiliary coordinates off $\mu=1$; the physical experiments are their mean-one slice.

The inverse function theorem supplies an open output neighborhood. In it fix $\mu=1$ and all $J_N$ for $N\in S$, and change $C$ and every $J_N$ for $N\in T$ by sufficiently small nonzero amounts. Its inverse gives two interior phase assignments proving (1115.2), on the same $d=2(k+2M)$ equally weighted original labels.

*Exact faithful continuation.* Reorder the local output coordinates as $y=(\mu,(J_N)_{N\in S})$ and $v=((J_N)_{N\in T},C)$. The two assignments have common $y_0$ and distinct fixed values $v_1,v_2$. Write $\mathbf a_h(y)$ for the complete coordinates obtained by the local inverse at $(y,v_h)$, including the frozen fillers. Choose a common small closed ball $B_r(y_0)$ on which both inverses are defined with images compactly contained in $I^n$.

For every coordinate vector in these images define

$$
J_{N,\delta}(\mathbf a)=\frac1{d^N}
\sum_{j_1,\ldots,j_N=1}^d
\left\|A_\delta^{\otimes N}
-T_{\delta,z_{j_1}}\otimes\cdots\otimes T_{\delta,z_{j_N}}\right\|_1.
\tag{1115.9}
$$

Here $a_i$ continues to label the phases; at positive $\delta$ it is not the actual branch trace. To define (1115.9) off $\mu=1$, keep the displayed $Q$ fixed in $K_z$. This is a continuous auxiliary matrix extension, not a claim that $Q$ is the retained reference there. On $\mu=1$ it is exactly the physical full tensor trace norm, with all original flags, and $J_{N,0}=J_N$ throughout the auxiliary domain.

Define on the ball

$$
F_{\delta,h}(y)=
\bigl(\mu(\mathbf a_h(y)),(J_{N,\delta}(\mathbf a_h(y)))_{N\in S}\bigr).
$$

Finite matrix and trace-norm continuity on this compact domain gives

$$
F_{0,h}(y)=y,\qquad
e_{\delta,h}:=\sup_{y\in B_r(y_0)}\|F_{\delta,h}(y)-y\|\longrightarrow0.
$$

For sufficiently small $\delta>0$, the continuous map $y\mapsto y+y_0-F_{\delta,h}(y)$ sends $B_r(y_0)$ into itself, since its distance from $y_0$ is at most $e_{\delta,h}<r$. Brouwer's fixed-point theorem gives a point $y_{\delta,h}$ with

$$
F_{\delta,h}(y_{\delta,h})=y_0,\qquad
\|y_{\delta,h}-y_0\|\le e_{\delta,h}\longrightarrow0.
\tag{1115.10}
$$

The first coordinate enforces mean one exactly, restoring the actual Petz interpretation and trace-one normalization. The other coordinates give $J_{N,\delta}=J_{N,0}$ for every $N\in S$ in both experiments, proving the equalities in (1115.3). This argument works for every sufficiently small $\delta$ and requires neither differentiability of the tensor trace norm at zero eigenvalues nor a continuous choice of fixed points. Finite trace-norm continuity preserves all the strict inequalities in $T$.

*Chernoff continuity at the support boundary.* For either converging assignment the faithful physical objective is

$$
D_\delta(s)=\frac1d\sum_{j=1}^d
\operatorname{Tr}\bigl(A_\delta^sT_{\delta,z_j(\delta)}^{1-s}\bigr),\qquad 0\le s\le1.
$$

At rank one it is $M(s,\mathbf a_h(y_0))$, with a strictly interior minimizing power $s_h$. Use the support convention $X^0=\mathbf1_{\operatorname{supp}X}$. For $0<\delta<1/2$, retain in each nonnegative double spectral expansion the term

$$
(1-\delta)^s\lambda_{\delta,j}^{1-s}
\langle0,\Pi_{\delta,j}0\rangle,
$$

where $\lambda_{\delta,j}$ and $\Pi_{\delta,j}$ are the top return eigenvalue and projection. For an original label $j$, write $a_j^0=\operatorname{Tr}T_{0,z_j}$; each coordinate $a_i$ occurs on two such labels. The eigenvalue and projection converge to $a_j^0>0$ and $T_{0,z_j}/a_j^0$. Thus the average $L_\delta(s)$ of these retained terms satisfies

$$
D_\delta(s)\ge L_\delta(s),\qquad
\sup_{0\le s\le1}|L_\delta(s)-M(s,\mathbf a_h(y_0))|\longrightarrow0.
$$

Uniformity follows from the positive limiting bases, the spectral gap $a_j^0>0$, and the finite number of flags. Therefore $\liminf\min_sD_\delta(s)\ge C(\mathbf a_h(y_0))$. At the fixed interior power $s_h$, positive fractional matrix powers are continuous even as an eigenvalue tends to zero, so

$$
\limsup_{\delta\downarrow0}\min_sD_\delta(s)
\le\lim_{\delta\downarrow0}D_\delta(s_h)
=C(\mathbf a_h(y_0)).
$$

The minima converge and are positive; hence their negative logarithms converge. By the finite-dimensional quantum Chernoff theorem cited in §1098, these are the operational collective exponents. Their rank-one strict gap survives. This does not assert uniform convergence of the full $D_\delta$: its faithful endpoint values are one, while its supported rank-one endpoint values are smaller.

Finally $K_z$ is invertible, so all source and return blocks are faithful for $0<\delta<1$. At mean one the retained pair is $A_\delta,Q$, both original environmental marginals are $I_d/d$, and the reference eigenvalues are those of $B/d$, each repeated $d$ times. The common exact loss is

$$
\Delta_\delta=D(A_\delta\Vert B)-D(A_\delta\Vert Q)
=\operatorname{Tr}A_\delta(\log Q-\log B).
$$

Its positive rank-one value is certified by (1098.18), and continuity makes it positive for all sufficiently small $\delta$. This establishes every physical constraint and completes (1115.3). $\square$

### Attribution and scope for §1115

The simultaneous finite-set control construction and Brouwer continuation originate in the supplied `complex-phase-mps-20261210/petz-matched-helstrom/matched-finite-risk-profile.txt`, dated 10 December 2026. Its inherited `proof.txt` supplies the faithful leading-eigencomponent argument, already published in XIX §1108. The supplied earlier Pro `oracle-review.txt` is an audit of this finite-set proposal, not an additional mathematical hypothesis. The independent audit corrects its two-point Taylor coefficient to (1115.7) and supplies the explicit off-mean extension and compact-domain continuation above. No additional oracle was consulted.

The physical lifting, exact coefficients and positive-loss certificate retain attribution to §§1098.1 and 1098.5; the rank-one collective risk, exponent and attaining effects to §1098.2; and the faithful quantum Chernoff input to §1098.6 and its cited literature. Section 1108 already matches one-copy risk with a fixed six-flag rank-one pair separating every larger finite risk, and transfers any finite collection of those strict gaps to faithful sources. The addition here is exact simultaneous matching at an arbitrary prescribed finite set of copy counts, while independently separating another finite set and the exponent in the same physical family. No general novelty claim for matched-risk statistical experiments is made.

This is an ordinary mathematical proof. Exact rational arithmetic and symbolic differentiation checked (1115.6) and the Taylor coefficient in (1115.7); the existence and continuation quantifiers follow from the proof, not numerical tests. No uniform flag bound, prescribed direction of the strict gaps, matching of the return environmental marginals, or faithful infinite-set assertion is claimed. No Lean validation, ingestion or publication is claimed.

## 追加锚（本行以下为增补区）

## 1116. Threshold identities for the full ordinary return, with the existing coefficient-four boundary

Continuation V, Theorem 462.1, gives
$$
e^2\le4(1-e^{-a})\le4a
\tag{1116.1}
$$
for commuting input densities and any CPTP channel. Proposition 463.1 shows that four is sharp even with a retained qubit. This section controls the same full ordinary return by integrating the actual transition weights across likelihood thresholds. The integrated certificate improves (1116.1) on the rational measurement in Proposition 1116.2.

Let $\rho,\sigma$ be densities on finite-dimensional carriers, $[\rho,\sigma]=0$, and $\operatorname{supp}\rho\subseteq p=\operatorname{supp}\sigma$. Let $\Phi$ be any CPTP map with finite-dimensional output, and set

$$
\begin{gathered}
S=\Phi(\sigma),\quad X=\Phi(\rho),\quad
\mathcal R(Z)=\sqrt\sigma\,\Phi^*(S^{-1/2}ZS^{-1/2})\sqrt\sigma,\\
Y=\mathcal R(X),\quad a=D(\rho\Vert\sigma)-D(X\Vert S),\quad
e=\|\rho-Y\|_1,\quad A=\sigma^{-1}\rho=\sum_i\lambda_iP_i.
\end{gathered}
\tag{1116.2}
$$

All powers use the entire positive supports; logarithms are natural and trace norms are unhalved. The supported map $\mathcal R:\mathcal B(\operatorname{supp}S)\to\mathcal B(p)$ is CPTP. On ambient carriers use $\mathcal R(qZq)+\operatorname{Tr}((I-q)Z)\omega$, where $q=\operatorname{supp}S$ and $\omega$ is a fixed density on $p$. The supported and completed maps agree on $X$ and $S$. Write

$$
\begin{aligned}
K(F)&=p\Phi^*\!\left(S^{-1/2}\Phi(\sqrt\sigma F\sqrt\sigma)S^{-1/2}\right)p,\\
s_i&=\operatorname{Tr}\sigma P_i,\quad T_i=\Phi(\sigma P_i),\quad
J_{ij}=\operatorname{Tr}T_iS^{-1/2}T_jS^{-1/2}.
\end{aligned}
\tag{1116.3}
$$

Here $K(I)=I$, $\operatorname{Tr}\sigma K(F)=\operatorname{Tr}\sigma F$, $J_{ij}=J_{ji}\ge0$, and $\sum_jJ_{ij}=s_i$, as in §§424 and 431. In particular $Y=\sqrt\sigma K(A)\sqrt\sigma$ is the actual normalized return, and $m\sigma\le Y\le M\sigma$ for $m=\min\lambda_i$, $M=\max\lambda_i$. For $\Phi=\operatorname{Tr}_E$ this is exactly

$$
Y=\sqrt\sigma[I_E\otimes Q_R^{-1/2}P_RQ_R^{-1/2}]\sqrt\sigma,
\quad P_R=\operatorname{Tr}_E\rho,\quad Q_R=\operatorname{Tr}_E\sigma,
$$

and $a$ is the actual discarded entropy $\Delta$. The conclusions allow arbitrary finite source and retained dimensions, positive-support spectra and likelihood counts.

**Theorem 1116.1 (integrated likelihood-threshold certificate).** For the commuting inputs and supported return in (1116.2)–(1116.3), define

$$
\begin{gathered}
P_t=\mathbf1_{(t,\infty)}(A),\quad s_t=\operatorname{Tr}\sigma P_t,
\quad B_t=K(P_t),\quad \Gamma_t=\sqrt\sigma B_t\sqrt\sigma,\\
J_t=\operatorname{Tr}\sigma P_t(I-B_t)
=\operatorname{Tr}(I-P_t)\Gamma_t
=\sum_{\lambda_i>t\ge\lambda_j}J_{ij},\qquad h_t=\min(s_t,1-s_t).
\end{gathered}
\tag{1116.4}
$$

For $Q=\int_0^\infty J_t\,dt$ and $\eta=\int_0^\infty h_t\,dt$, the full residual satisfies $e\le Q+\sqrt{Q(4\eta-3Q)}$. In particular (1116.7) and (1116.9) give two computable trace certificates.

**Proof.** For each threshold, $0\le\Gamma_t\le\sigma$, $\operatorname{Tr}\Gamma_t=s_t$, and $P_t\Gamma_tP_t\le\sigma P_t$. The leakage equality follows by subtracting $\operatorname{Tr}P_t\Gamma_t$ from the common trace $s_t$; the crossing formula follows from $K(I-P_t)=\sum_{\lambda_j\le t}K(P_j)$. The complementary projection has the same leakage $J_t$ and the negative residual, since $\mathcal R\Phi(\sigma)=\sigma$.

For completeness, normalize $\omega=\sigma P_t/s_t$ and $\tau=\Gamma_t/s_t$ when $s_t>0$. With $r=J_t/s_t$, domination gives $\|\omega-P_t\tau P_t\|_1=r$. A pure density has
$\|\tau-P_t\tau P_t\|_1=\sqrt{4r-3r^2}$, by the two eigenvalues of its full residual block. Convexity of trace norm and concavity of $r\mapsto\sqrt{4r-3r^2}$ prove the same upper bound for a mixed density. This estimate explicitly includes its off-diagonal blocks. Using whichever of $P_t,I-P_t$ has smaller mass gives

$$
\|\sigma P_t-\Gamma_t\|_1
\le J_t+\sqrt{4h_tJ_t-3J_t^2},\qquad 0\le J_t\le h_t.
\tag{1116.5}
$$

If $h_t=0$, both leakage and residual vanish. Define the finite scalar quantities

$$
\begin{aligned}
Q&=\int_0^\infty J_t\,dt
=\sum_{\lambda_i>\lambda_j}J_{ij}(\lambda_i-\lambda_j),\\
\eta&=\int_0^\infty h_t\,dt
=\min_{b\in\mathbb R}\operatorname{Tr}\sigma|A-bI|
\le\min\{1-m,M-1\}\le1,\\
E_2&=\sum_{\lambda_i>\lambda_j}J_{ij}(\lambda_i-\lambda_j)^2.
\end{aligned}
\tag{1116.6}
$$

The median identity for $\eta$ follows by splitting the absolute-deviation integral at a reference-weighted median; $b=m,M$ give its two displayed upper bounds. Layer cake is a finite matrix identity,
$\rho-Y=\int_0^\infty(\sigma P_t-\Gamma_t)dt$. Integrating (1116.5) and applying Cauchy–Schwarz to $\sqrt{J_t}$ and $\sqrt{4h_t-3J_t}$ proves

$$
\boxed{\quad e\le Q+\sqrt{Q(4\eta-3Q)},\qquad
e^2\le\min\left\{E_2,\frac{16}{3}\eta Q\right\},\quad 0\le Q\le\eta.\quad}
\tag{1116.7}
$$

Here $e^2\le E_2$ is exactly Lemma 431.1. For the other squared bound use
$(\sqrt r+\sqrt{4-3r})^2\le16/3$ at $r=Q/\eta$; Cauchy–Schwarz proves this inequality, with equality at $r=1/3$. The zero-$\eta$ case is exact recovery.

Retaining the scalar integral before the last relaxation in §424 gives

$$
\begin{gathered}
a\ge B_m:=\sum_{\lambda_i>\lambda_j}J_{ij}(\lambda_i-\lambda_j)^2
\int_0^\infty\frac{1+mu}{(1+\lambda_i u)^2(1+\lambda_j u)^2}\,du
\ge Q\overline W,\\
\overline W=Q^{-1}\sum_{\lambda_i>\lambda_j}
J_{ij}(\lambda_i-\lambda_j)W(\lambda_j/\lambda_i),\\
W(r)=(1-r)\int_0^\infty\frac{du}{(1+u)^2(1+ru)^2}
=\frac{1-r^2+2r\log r}{(1-r)^2}\quad(0<r<1),\\
W(0)=1,\qquad W(1)=0.
\end{gathered}
\tag{1116.8}
$$

The $m$ refinement is the unrelaxed comparison already in §431.2. For the displayed scalar evaluation, putting $v=u/(1+u)$ and then $w=1-(1-r)v$ reduces the integral to
$(1-r)^{-3}\int_r^1(1-r/w)^2dw$; its primitive is $w-2r\log w-r^2/w$. Dominated convergence proves both endpoints from the integral, avoiding cancellation in the quotient formula. Positivity and the strict decrease of the factor $1-r$ show that $W$ decreases strictly on $[0,1]$.

For a zero source eigenvalue use $\rho_\varepsilon=(1-\varepsilon)\rho+\varepsilon\sigma$: all $P_i,T_i,J_{ij},K$ and the reference supports stay fixed, while $\lambda_{i,\varepsilon}=(1-\varepsilon)\lambda_i+\varepsilon$. Actual entropies and full returns are continuous on these fixed finite supports. For each distinct pair the high likelihood has a positive limit; since $m_\varepsilon\le\lambda_{j,\varepsilon}$, the kernel in $B_m$ is bounded by $(1+\lambda_{i,\varepsilon}u)^{-2}$, a common integrable majorant near the limit. Thus $B_m$ also converges. In particular a positive-to-zero pair contributes $J_{ij}\lambda_i$ to $Q\overline W$, and no coincident-zero integral is assigned. Singular references are handled by the initial support restriction. Threshold endpoints are harmless in the finite integrals; their strict/open convention in (1116.4) is fixed throughout.

When $Q>0$, $B_m\ge Q\overline W>0$, and the resulting range of certified actual scores includes

$$
\frac{e^2}{a}\le\min\left\{
\frac{4(1-e^{-a})}{a},\ \frac{E_2}{B_m},\
\frac{[Q+\sqrt{Q(4\eta-3Q)}]^2}{B_m}\right\}
\le\frac{16\eta}{3\overline W}.
\tag{1116.9}
$$

If $Q=0$, Lemma 431.1 gives $Y=\rho$, and data processing in both directions gives $a=0$.

The example below uses the rational logarithm comparison

$$
2\sum_{k=0}^{n-1}\frac{z^{2k+1}}{2k+1}
\le\log\frac{1+z}{1-z}
\le2\sum_{k=0}^{n-1}\frac{z^{2k+1}}{2k+1}
+\frac{2z^{2n+1}}{(2n+1)(1-z^2)}
\tag{1116.10}
$$

for $0\le z<1$. This follows by summing the odd terms of the logarithm series and bounding the positive remainder by a geometric series. The cubic Taylor bound gives $e^{7/10}>2$ and hence $\log 64<21/5$. Substitution in (1116.8) gives $W(1/64)>121/135$.

**Proposition 1116.2 (strict refinement on a rational CPTP measurement).** There is a three-level commuting pair with connected Petz transition graph for which the integrated certificate in (1116.9) is strictly smaller than the coefficient in (1116.1).

**Proof.** Take

$$
\sigma=\frac1{4161}\operatorname{diag}(4096,64,1),\quad
\rho=I_3/3,\quad
(\lambda_1,\lambda_2,\lambda_3)=(1387/4096,1387/64,1387).
\tag{1116.11}
$$

These are three strictly positive levels separated by 64; the old cap coefficient is $11362304/2731>6$, and $f(\rho,\sigma)^2=73/171<1/2$. For a direct small-loss example use the orthogonal matrix

$$
H=\frac1{500001}
\begin{pmatrix}-499999&-1000&-1000\\-1000&500000&-1\\-1000&-1&500000\end{pmatrix},
\qquad\Phi_H(Z)=\operatorname{diag}(HZH^*).
\tag{1116.12}
$$

Its Kraus operators $|k\rangle\langle h_k|$ make it CPTP. If $S_k=\sum_iH_{ki}^2s_i$, then $X=I_3/3$ and its entire return and transitions are

$$
Y_{ij}=\sqrt{s_is_j}\sum_k\frac{H_{ki}H_{kj}}{3S_k},\qquad
J_{ij}=s_is_j\sum_k\frac{H_{ki}^2H_{kj}^2}{S_k}.
\tag{1116.13}
$$

All off-diagonal $J_{ij}$ are positive and all three off-diagonal entries of $Y$ are nonzero. Exact rational arithmetic gives $\eta=2709/4096$ and

$$
\begin{gathered}
a=\frac13\log R,\quad
R=\frac{S_1S_2S_3}{s_1s_2s_3}
=\frac{1394568165323039989739655420210241}{1371758573470507764060685871319616},
\quad 1<R<103/100,\\
0<a<1/100,\qquad
\frac{e^2}{a}<\frac{16}{3}\frac{2709/4096}{121/135}
=\frac{121905}{30976}<\frac{199}{50}
<\frac{4(1-e^{-a})}{a}.
\end{gathered}
\tag{1116.14}
$$

The last comparison follows from $1-e^{-a}\ge a-a^2/2$. The upper bound $121905/30976$ comes from the integrated term in (1116.9). The connected transition graph and the three nonzero off-diagonal return entries follow directly from (1116.13).

Section 424 supplies the Petz transition matrix and the BKM comparison. Lemma 431.1 supplies the squared-difference estimate in (1116.7), and §431.2 retains the numerator $1+mu$ of the loss kernel. Section 433 uses the single-projection trace-norm estimate in its two-likelihood analysis. The integrated estimate uses both complementary thresholds and yields the median-deviation factor in (1116.7). For every fixed separation of likelihood ratios, the coefficient-four limit in §463 remains attainable by its three-likelihood family $x/(1-x),1,(1-x)/x$ as $x\downarrow 0$.

## 追加锚（本行以下为增补区）

## 1117. A sharp product-source bound for retained-qubit collapse

The fixed-reference Schur coordinate and weighted square-root limit of §§655 and 660 lead to a finite, nonlinear bound for product sources. The small conditional reference may be arbitrary. The large conditional reference enters through its forward relative entropy and its square-root affinity. Logs are natural and trace norms are unhalved.

**Lemma 1117.1 (Physical collapse and true entropy loss).** Take positive definite environmental matrices $S,D$ of the same finite size, and any complex environmental matrix $W$, with
$$
 \operatorname{Tr}D=1,\qquad
 \operatorname{Tr}S+\operatorname{Tr}W^*W=1,\qquad
 \operatorname{Tr}\sqrt D W=0.
$$
For $\epsilon>0$ define
$$
 Z_\epsilon=\frac1{1+\epsilon^2}
 \begin{pmatrix}
 \epsilon^2(S+W^*W)&\epsilon W^*\sqrt D\\
 \epsilon\sqrt D W&D
 \end{pmatrix},\qquad
 Q_\epsilon=\operatorname{Tr}_E Z_\epsilon
   =\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2}.
\tag{1117.1}
$$
The Schur complement is positive, so $Z_\epsilon$ is a faithful density. For any actual source $\rho$ let $p=\operatorname{Tr}_E\rho$ and
$$
 K_\epsilon=\sqrt{Z_\epsilon}(Q_\epsilon^{-1/2}\otimes I),
 \qquad K_0=\begin{pmatrix}\sqrt S&0\\W&\sqrt D\end{pmatrix}.
$$
As $\epsilon\downarrow0$, the complete ordinary return $Y_\epsilon=K_\epsilon(p\otimes I)K_\epsilon^*$ tends to $Y_0=K_0(p\otimes I)K_0^*$. The genuine discarded entropy tends to
$$
 \Delta_0=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}p\log p
         -\operatorname{Tr}\rho_{00}\log S-\operatorname{Tr}\rho_{11}\log D.
\tag{1117.2}
$$
At fixed data the return error is $O(\epsilon)$ and the loss error is $O(\epsilon|\log\epsilon|)$, uniformly in $\rho$.

**Proof.** Write the blocks of $\sqrt{(1+\epsilon^2)Z_\epsilon}$ as $X,U,U^*,V$. By continuity $X,U\to0$ and $V\to\sqrt D$. The identity $XU+UV=\epsilon W^*\sqrt D$ gives $U=O(\epsilon)$ by the bounded Sylvester inverse. Then $V^2=D-U^*U$ gives $V=\sqrt D+O(\epsilon^2)$. From $X^2+UU^*=\epsilon^2(S+W^*W)$ one has $X=O(\epsilon)$, followed by $U/\epsilon=W^*+O(\epsilon)$ from the same Sylvester identity. Positivity and the floor of $S$ give $X/\epsilon=\sqrt S+O(\epsilon)$. Right multiplication by the retained inverse root proves the claim about $K_\epsilon$.

For the log, put $A=S+W^*W$ and $C=W^*\sqrt D$. The low spectral subspace is a graph with coordinate $X_\epsilon=O(\epsilon)$ over the first block, since the spectral projection has a fixed gap at $\epsilon=0$. Its invariant graph equation is
$$
 \epsilon C^*+DX_\epsilon
   =X_\epsilon(\epsilon^2 A+\epsilon C X_\epsilon).
$$
Thus $X_\epsilon=-\epsilon D^{-1}C^*+O(\epsilon^3)$. Compressing to its orthonormal graph columns gives the low block $\epsilon^2(S+O(\epsilon^2))$. Its orthogonal complement has high block $D+O(\epsilon^2)$. The orthonormal graph change is $I+O(\epsilon)$, so the log of the matrix in (1117.1) before scalar normalization is
$$
 \operatorname{diag}(2\log\epsilon\, I+\log S,\log D)
             +O(\epsilon|\log\epsilon|).
$$
The scalar normalization cancels against $\log Q_\epsilon$, and $2\log\epsilon$ cancels using $\operatorname{Tr}\rho_{00}=p_{00}$. This yields (1117.2). The constants are uniform when the data range over a compact set with positive floors for $S,D$. Finally $\operatorname{Tr}_E(K_0^*K_0)=I_2$, so $x\mapsto K_0(x\otimes I)K_0^*$ is CPTP on the full retained matrix algebra.

**Theorem 1117.2 (Sharp six with arbitrary small conditional reference).** Let $\rho=p\otimes\tau$ with $\tau$ a faithful environmental density and $p$ any retained density. With $a=p_{00}$, $q=p_{11}$, put
$$
 \ell=\operatorname{Tr}W^*W,\quad L=-\log(1-\ell),\quad T=S/(1-\ell),\quad
 E_T=D(\tau\Vert T),\quad E=D(\tau\Vert D),\quad b=\operatorname{Tr}\sqrt{\tau}\sqrt D.
$$
Then $\Delta_0=aL+aE_T+qE$. If $E\ge4(1-b)$, the full return satisfies, for $M=6\Delta_0-2aE_T$,
$$
 \|\rho-Y_0\|_1^2\le4\left[1-(1-M/8)_+^2\right]\le M.
\tag{1117.3}
$$
For each fixed instance in this range with $\Delta_0>0$, the right side of the first inequality is strictly below $6\Delta_0$. Consequently the actual faithful reference in (1117.1), at every sufficiently small positive $\epsilon$, gives true score strictly below six.

**Proof.** The formula for $\Delta_0$ follows by product entropy in (1117.2). The unit Hilbert–Schmidt amplitudes $F=\sqrt p\otimes\sqrt\tau$ and $G=K_0(\sqrt p\otimes I)$ have row states $\rho,Y_0$. Their overlap is
$$
 g=a\sqrt{1-\ell}\operatorname{Tr}\sqrt\tau\sqrt T
    +qb+p_{01}\operatorname{Tr}\sqrt\tau W .
$$
The orthogonality to $\sqrt D$ gives $|\operatorname{Tr}\sqrt\tau W|\le\sqrt{\ell(1-b^2)}$. Spectral Jensen for relative entropy gives $E_T\ge -2\log\operatorname{Tr}\sqrt\tau\sqrt T\ge2(1-\operatorname{Tr}\sqrt\tau\sqrt T)$. Together with $|p_{01}|\le\sqrt{aq}$, $\ell\le L$ and $1-\sqrt{1-\ell}\le L/2$, this gives
$$
 1-\Re g\le aE_T/2+
   \left(\sqrt{aL/2}+\sqrt{qE/4}\right)^2
 \le aE_T/2+3(aL+qE)/4=M/8 .
$$
Here the cross term uses $1-b^2\le2(1-b)\le E/2$. Purification and contraction give $\|\rho-Y_0\|_1^2\le4(1-|g|^2)$, which proves (1117.3). For $0<M<8$ the bound is $M-M^2/16$. For $M\ge8$ the bound is four, and for $M=0$ it is zero. Continuity from Lemma 1117.1 transfers the strict comparison at each fixed positive loss.

The same proof with $k=E/(1-b)\ge2$ gives (1117.3) with $M=(4+8/k)(aL+qE)+4aE_T$. Use $k=\infty$ when $\tau=D$. A sufficient condition for the coefficient-six hypothesis is $D(\tau\Vert D)\ge D(D\Vert\tau)$. Indeed, expanding both relative entropies in joint spectral weights gives
$$
 D(\tau\Vert D)+D(D\Vert\tau)\ge8(1-b)
$$
from $(x-y)\log(x/y)\ge4(\sqrt x-\sqrt y)^2$. The scalar inequality follows from $\log r\ge2(r-1)/(r+1)$ for $r=\sqrt{x/y}\ge1$ and symmetry. This also covers every pair interchanged by a unitary involution. For $\tau=I_2/2$ and any faithful qubit $D$, putting $\gamma=2\sqrt{\det D}$ gives $E=-\log\gamma$ and $b=\sqrt{(1+\gamma)/2}\ge\gamma^{1/4}$, which gives $E\ge4(1-b)$.

**Proposition 1117.3 (Faithful rational family approaching six).** For rational $u>0$ sufficiently small put $t=2u/(1+u^2)$, $\gamma=(1-u^2)/(1+u^2)$, $\epsilon=t^8$ and $\alpha=t^4$. Take $\tau=I_2/2$ and
$$
 p=\begin{pmatrix}1/2&1/2-\alpha\\1/2-\alpha&1/2\end{pmatrix},\qquad
 Z_\epsilon=\frac1{2(1+\epsilon^2)}
 \begin{pmatrix}
 \epsilon^2(1-t^3)&0&\epsilon t\gamma&0\\
 0&\epsilon^2(1+t^3)&0&-\epsilon t\gamma\\
 \epsilon t\gamma&0&1+t&0\\
 0&-\epsilon t\gamma&0&1-t
 \end{pmatrix}.
\tag{1117.4}
$$
Both source and reference are faithful and rational. The genuine score tends to six through these physical pairs.

**Proof.** Equation (1117.1) uses $D=\operatorname{diag}(1+t,1-t)/2$, $S=(1-t^2)I_2/2$ and $W=t\operatorname{diag}(\sqrt{(1-t)/2},-\sqrt{(1+t)/2})$. The retained marginals are $p$ and $Q_\epsilon$. Then $\ell=t^2$, $T=\tau$, and $\Delta_0=-(3/4)\log(1-t^2)=(3/4)t^2+O(t^4)$. First put $\alpha=0$. At each environmental coordinate $j=\pm1$, the source amplitude is $(1,1)^{\mathsf T}/2$ and the returned amplitude is
$$
 \frac12\begin{pmatrix}\gamma\\ jt\sqrt{1-jt}+\sqrt{1+jt}\end{pmatrix}.
$$
The difference of their outer products is $-(3jt/8)\begin{pmatrix}0&1\\1&2\end{pmatrix}+O(t^2)$, with trace norm $3\sqrt2\,t/4+O(t^2)$. Summing the two actual blocks gives $3t/\sqrt2+O(t^2)$. Restoring $\alpha=t^4$ perturbs the residual by at most $4t^4$ by trace-norm contraction. The environmental floors stay positive uniformly in $t$. With $\epsilon=t^8$, Lemma 1117.1 thus gives $\|\rho-Y_\epsilon\|_1^2=(9/2)t^2+O(t^3)$ and true loss $(3/4)t^2+o(t^2)$, giving the claimed limit. At $u=1/10000$ an exact rational interval replay of the positive roots and log series certifies $5.9999997<\|\rho-Y_\epsilon\|_1^2/\Delta_\epsilon<6$.

The lower bound six and the Schur coordinates have prior proofs in this programme. Theorem 1117.2 applies at finite environmental displacement in the collapsed chart and gives explicit slack for the arbitrary small conditional reference. The transfer to finite $\epsilon$ is pointwise. Joint sources outside the product class, the unrestricted coefficient and dimension-uniform compression under simultaneous spectral escape remain open.

## 追加锚（本行以下为增补区）

## 1118. A strict quartic Petz deficit when the affinity condition fails

Keep the retained-qubit Schur chart and the true loss of §1117. Write $j=\pm1$ for two classical environmental flags. The probabilities below specify the two diagonal entries in that order. Fix $k>0$, $b,J,z,\phi\in\mathbb R$ and $\eta\ge0$. For $t>0$ small set
$$
 \begin{gathered}
 a=\frac{k^2}{1+k^2},\qquad q=\frac1{1+k^2},\qquad
 c=\sqrt{aq}(1-\eta t^2),\qquad p=\begin{pmatrix}a&c\\c&q\end{pmatrix},\\
 \tau_j=\frac12+jbt,\qquad
 d_j=\frac12+j\big[(b+k/2)t+Jt^2\big],\qquad v_j=\tau_j+jzt^2,\\
 d=\operatorname{diag}(d_j),\qquad S=\operatorname{diag}(s_j),\qquad
 s_j=(1-t^2)v_j,\qquad
 W=\operatorname{diag}\big(jt\sqrt{1-d_j}\,e^{\mathrm i\phi t}\big).
 \end{gathered}
\tag{1118.1}
$$
The physical source is $\rho=p\otimes\operatorname{diag}(\tau_j)$. The two positive conditional references have the same full supports for small $t$. The conditions of Lemma 1117.1 hold with $D=d$, because $\operatorname{Tr}\sqrt d W=0$ and $\operatorname{Tr}W^*W=t^2$.

**Theorem 1118.1 (Sharp minimum of the quartic gap in this family).** Let $Y_0$ and $\Delta_0$ be the actual collapsed return and entropy loss of Lemma 1117.1. Set $u=1+k^2$ and
$$
 b_*=-\frac{k(17k^2+44)}{72u},\qquad
 F_*=\frac{k^2(35k^4+944k^2+288)}{144u^2}.
$$
Then
$$
 \begin{aligned}
 6\Delta_0-\|\rho-Y_0\|_1^2
 &=t^4\left[
 F_*+\frac{36k^2}{u}(b-b_*)^2+\frac8u J^2+
 \frac{8k^2}{u}z^2+\frac{2k^2(k^2+3)}{u^2}\phi^2+
 \frac{6k^2(k^2+2)}{u^2}\eta
 \right]+O(t^5).
 \end{aligned}
\tag{1118.2}
$$
The remainder is uniform on compact sets of the parameters with $k>0$. The minimum $F_*>0$ is attained at $b=b_*$, $J=z=\phi=\eta=0$. The true finite score for the faithful reference in (1117.1) with $\epsilon=t^8$ has the same expansion for its signed gap. In particular its ratio tends to six from below. At $b=b_*$ and $0<k^2<95/13$, the large conditional pair has $D(\tau\Vert d)<4(1-\operatorname{Tr}\sqrt{\tau}\sqrt d)$ for sufficiently small $t$. One may take any fixed $\eta>0$ to make the source faithful as well.

*Proof.* Define $w_j=jt\sqrt{1-d_j}\,e^{\mathrm i\phi t}$. The actual source-minus-return block has diagonal entries and upper off-diagonal entry
$$
 \begin{aligned}
 x_j&=a(\tau_j-s_j),\\
 y_j&=q(\tau_j-d_j)-a|w_j|^2-2c\sqrt{d_j}\,\Re w_j,\\
 z_j^{\rm off}&=c(\tau_j-\sqrt{s_jd_j})-a\sqrt{s_j}\,\overline{w_j}.
 \end{aligned}
\tag{1118.3}
$$
The return has trace one by the physical decoder. The leading diagonal entry $x_j$ has order $t^2$, while the off-diagonal entry has leading term $-3ja t/4$. Thus the determinant in both blocks is strictly negative for small $t$. Put $f_j=(x_j-y_j)^2+4|z_j^{\rm off}|^2$. The full unhalved norm is $\sqrt{f_+}+\sqrt{f_-}$, with both flags kept at their actual masses.

Write $f_j=Ct^2+B_jt^3+L_jt^4+O(t^5)$. Substituting (1118.1) in (1118.3) gives
$$
 C=\frac{9k^2}{4u},\qquad
 B_\pm=\frac{3kJ}{u}\mp\frac{3k(5k^4-4k^2)}{8u^2}.
$$
The square of the total norm has expansion
$$
 4Ct^2+2(B_++B_-)t^3+
 \left[2(L_++L_-)-\frac{(B_+-B_-)^2}{4C}\right]t^4+O(t^5).
\tag{1118.4}
$$
For a direct coefficient check, let $s=k/2$ and expand the binary probabilities and roots with the two signs $j$. The true loss is
$$
 \begin{aligned}
 \Delta_0={}& a[-\log(1-t^2)+D(\tau\Vert v)]+qD(\tau\Vert d)\\
 ={}&\tfrac32 a t^2+2qkJ t^3+
 \left[\tfrac a2+2az^2+q(2J^2+2b^2 k^2+\tfrac43 b k^3+\tfrac14k^4)\right]t^4+O(t^5).
 \end{aligned}
$$
In (1118.3), use the degree-three Taylor polynomials for $\sqrt{s_jd_j}$, $\sqrt{s_j}$, $\sqrt{1-d_j}$, $\cos(\phi t)$ and $\sin(\phi t)$. With $d_j=1/2+j[(b+s)t+Jt^2]$, the quadratic expression in (1118.4) gives the following quartic coefficient of $6\Delta_0-\|\rho-Y_0\|_1^2$ before completing the square:
$$
 \frac{k^2(36k^6+275k^4+352k^2+32)}{16u^3}
 +\frac{36k^2}{u}b^2+\frac{k^3(17k^2+44)}{u^2}b
 +\frac8u J^2+\frac{8k^2}{u}z^2+
 \frac{2k^2(k^2+3)}{u^2}\phi^2+\frac{6k^2(k^2+2)}{u^2}\eta.
$$
The $t^2$ and $t^3$ coefficients cancel. Completing the square in $b$ gives (1118.2). The Taylor functions, including $\sqrt{f_j/t^2}$, are analytic near $t=0$ on the stated compact parameter ranges. The positive environmental floors allow uniform use of Lemma 1117.1. Its $O(\epsilon|\log\epsilon|)$ entropy and $O(\epsilon)$ trace errors for $\epsilon=t^8$ preserve the quartic gap and both true marginals.

Finally,
$$
 D(\tau\Vert d)-4(1-\operatorname{Tr}\sqrt{\tau}\sqrt d)
 =\left(\frac{bk^3}{3}+\frac{3k^4}{32}\right)t^4+O(t^5).
$$
At $b=b_*$ the coefficient is $k^4(13k^2-95)/(864u)$. For example at $k=1$ it is $-41/864$ and $F_*=1267/576$. This gives a sharp-six approaching family outside the affinity hypothesis of §1117. The general product-source bound outside this near-tracial family remains open.

## 追加锚（本行以下为增补区）

## 1119. A uniform finite-reference Petz bound for two classical flags

Use the two-flag Schur chart of §§1117–1118 with source $\rho=p\otimes\operatorname{diag}(r,1-r)$, retained diagonal $(a,1-a)$, and environmental diagonal laws $\tau=(r,1-r)$, $d=(d,1-d)$ and $v=(v,1-v)$. For $j=\pm1$, label the entries of these laws by $j$ and set
$$
 s_j=(1-t^2)v_j,\qquad W_j=jt\sqrt{1-d_j}\,e^{\mathrm i\phi},\qquad
 Z_{\epsilon,j}=\frac1{1+\epsilon^2}
 \begin{pmatrix}
 \epsilon^2(s_j+|W_j|^2)&\epsilon\overline W_j\sqrt{d_j}\\
 \epsilon W_j\sqrt{d_j}&d_j
 \end{pmatrix}.
\tag{1119.1}
$$
The reference $Z_\epsilon$ consists of these two flagged blocks. Its actual retained marginal is $Q=\operatorname{diag}(\epsilon^2,1)/(1+\epsilon^2)$. Put $u=v-r$, $f=d-r$ and $R^2=t^2+u^2+f^2$.

**Theorem 1119.1 (A uniform neighborhood of all compact two-flag product sources).** For any $0<\eta,\xi<1/2$ there are $\delta,\epsilon_0,c_{\eta,\xi}>0$ such that whenever $\eta\le a\le1-\eta$, $\xi\le r\le1-\xi$, $0\le t$, $R<\delta$ and $0<\epsilon\le\epsilon_0$, the full ordinary return satisfies
$$
 6\Delta_\epsilon-\|\rho-Y_\epsilon\|_1^2
 \ge c_{\eta,\xi}R^2\left(R^2+(r-1/2)^2+\epsilon|\log\epsilon|\right).
\tag{1119.2}
$$
The bound holds for every relative phase, every retained state with the given diagonal, and arbitrarily small genuine loss. The quantity $\Delta_\epsilon$ is the actual entropy loss for the physical partial trace. The same estimate at $\epsilon=0$ holds with the collapsed return and loss of Lemma 1117.1 and with the log term omitted. The coefficient six is sharp in these neighborhoods by the faithful sequences of Theorem 1118.1.

*Proof.* At fixed reference and retained diagonal, both the residual and the true loss are affine in $p$. For the loss this follows by cancelling the $\operatorname{Tr}p\log p$ terms, which gives
$$
 \Delta_\epsilon=\sum_j\tau_j\log\tau_j+
 \operatorname{Tr}p\log Q-\sum_j\tau_j\operatorname{Tr}p\log Z_{\epsilon,j}.
\tag{1119.3}
$$
The squared norm of the residual is convex in $p$. The extreme points at fixed diagonal are pure. A retained diagonal rotation puts their vectors in the form $\psi=(\sqrt a,\sqrt{1-a})$ and moves the relative phase to $W$. It is enough to prove the uniform bound there. Write $q=1-a$ and $c=\sqrt{aq}$.

For the collapsed model let $m=\sqrt{r(1-r)}$ and introduce $U=u/m$, $V=f/m$. The quadratic loss is
$$
 Q_2=at^2+\tfrac12(aU^2+qV^2).
$$
The quadratic squared return error is $4m^2 B_2$ with
$$
 B_2=aU^2+(\sqrt q V+2\sqrt a\,t\cos\phi)^2+4a^2t^2\sin^2\phi.
$$
Indeed, the two first residuals have opposite signs, with entries up to a common sign given by $m[aU,\ c(U+V)/2+at e^{-\mathrm i\phi},\ qV+2ct\cos\phi]$. For pure $p$ both source and return in each flag are positive matrices of rank one, so the full trace norm is the square root of the discriminant $(x-y)^2+4|z|^2$ in each flag. Rotate its real two coordinates by the orthogonal vectors $(\sqrt a,-\sqrt q)$ and $(\sqrt q,\sqrt a)$. This gives the displayed formula for $B_2$, with the imaginary coordinate contributing its squared norm. Directly,
$$
 6Q_2-B_2=2aU^2+
 2(\sqrt q V-\sqrt a\,t\cos\phi)^2+
 2a(3-2a)t^2\sin^2\phi.
\tag{1119.4}
$$
The full quadratic gap is $6(1-4m^2)Q_2+4m^2(6Q_2-B_2)$. On the compact unit sphere of directions in $(t,u,f)$, with $t\ge0$, its zeros require $r=1/2$, $u=0$, $f=\pm kt/2$, and $\phi=0$ or $\pi$ respectively, where $k=\sqrt{a/q}$. There is no zero with $t=0$. Away from small neighborhoods of these directions and $r=1/2$, the normalized quadratic gap has a uniform positive lower bound. The collapsed loss and discriminants admit uniform expansions there even if one discriminant vanishes, by continuity of the normalized first residuals and the norm.

### 1119.1. The signed correction for finite retention

For small $\epsilon$ write the eigenvalues of $Z_{\epsilon,j}$ as $\epsilon^2 L_j,H_j$, with $L_j,H_j$ positive analytic functions of $\epsilon^2$ and the other coordinates. The larger eigenvalue $H_j$ remains simple near $\epsilon=0$, and the determinant gives $L_j=s_jd_j/[(1+\epsilon^2)^2H_j]$. With $P_j$ the low spectral projector, analytic in $\epsilon$, the log decomposes as
$$
 \log Z_{\epsilon,j}=2\log\epsilon\,P_j+(\log L_j)P_j+(\log H_j)(I-P_j).
$$
Thus (1119.3) is $\mathcal D+2\log\epsilon\,\mathcal C$, with $\mathcal D$ and $\mathcal C=a-\sum_j\tau_j\operatorname{Tr}pP_j$ analytic and $\mathcal C(0)=0$. At $\epsilon=0$ the analytic term is the collapsed loss.

The two analytic terms vanish at $R=0$ along with their first perturbation derivatives. To check this for $\mathcal C$, at $R=0$ the flag reference is $\tau_j Q$. At fixed $\epsilon>0$ the derivative of its low projector is $1/\tau_j$ times the projector derivative at $Q$ applied to the same matrix increment. Its average with weights $\tau_j$ vanishes because the sum of the increments of $Z_{\epsilon,j}$ is zero. The same homogeneity of the log derivative proves vanishing of the first derivative of (1119.3). Subtraction gives the result for $\mathcal D$, including $\epsilon=0$ by analyticity. After scaling each direction by $R$, both $\mathcal D/R^2$ and $\mathcal C/(\epsilon R^2)$ extend analytically in the radial and local direction coordinates. To see the simultaneous division, remove the two radial Taylor terms first and then use vanishing of the entire $\mathcal C$ at $\epsilon=0$. Compactness gives bounded coefficients. In particular the normalized true loss is continuous across $\epsilon=0$.

For the return, the right-normalized square root is analytic at collapse. The two-by-two root formula gives
$$
 K_j=\frac{\sqrt{1+\epsilon^2}}{\sqrt{\operatorname{Tr} Z_{\epsilon,j}
       +2\epsilon\sqrt{s_jd_j}/(1+\epsilon^2)}}
 \left(Z_{\epsilon,j}+\frac{\epsilon\sqrt{s_jd_j}}{1+\epsilon^2}I\right)
 \operatorname{diag}(1/\epsilon,1).
\tag{1119.5}
$$
The first column of the middle factor is divisible by $\epsilon$. The value at $\epsilon=0$ is the triangular $K_0$ in Lemma 1117.1. At $R=0$, $K_j=\sqrt{\tau_j}I$, so the residual divided by $R$ extends continuously in the radial and direction coordinates. These extensions transfer the uniform strictly positive quadratic margin away from the two directions in (1119.4) to all small $\epsilon$ and $R$.

### 1119.2. The two equality directions

Near the first direction put $x=r-1/2$, $y=u/t$, $w=f/t-k/2$, with $t>0$ and $\phi$ close to zero. The two squared discriminants divided by $t^2$ are analytic, and their center values for $\epsilon=0$ are $9a/4>0$. The square of the full norm divided by $t^2$ is consequently analytic in this cone. At $\epsilon=0$, let $G_0$ be the gap divided by $t^2$. Its quadratic Taylor polynomial in $(t,x,y,w,\phi)$ is
$$
 \frac{36k^2}{1+k^2}(x-b_*t)^2+F_*t^2+
 \frac{8k^2}{1+k^2}y^2+\frac8{1+k^2}w^2+
 \frac{2k^2(k^2+3)}{(1+k^2)^2}\phi^2 .
\tag{1119.6}
$$
Here $b_*,F_*$ are as in Theorem 1118.1. To identify the polynomial, apply (1118.2) with pure $p$ and $(x,y,w,\phi)=(bt,zt,Jt,\phi_1t)$ in every direction $(b,z,J,\phi_1)$. This determines the degree-at-most-two Taylor polynomial on an open set of directions, hence determines it everywhere. It is uniformly positive definite on the compact interval for $a$.

The finite normalized gap has the exact expression
$$
 G_\epsilon=G_0+\epsilon E(\epsilon,t,x,y,w,\phi)
       +12\epsilon\log\epsilon\,\mathcal C_*,
 \qquad \mathcal C_*=\mathcal C/(\epsilon t^2),
\tag{1119.7}
$$
with $E$ and $\mathcal C_*$ analytic and bounded. This follows from the normalization just proved and analytic subtraction at $\epsilon=0$. The derivative of the low projector at collapse has zero diagonal and upper off-diagonal entry $-\overline W_j/\sqrt{d_j}$. Hence the signed coefficient is
$$
 \left.\frac{\mathcal C}{\epsilon}\right|_{\epsilon=0}
 =2ct\cos\phi\left[r\sqrt{\frac{1-d}{d}}-(1-r)\sqrt{\frac d{1-d}}\right]
 =-\frac{2ct f\cos\phi}{\sqrt{d(1-d)}}.
\tag{1119.8}
$$
At the cone center the analytically extended $\mathcal C_*$ equals $-2a$. Uniformly in the compact interval for $a$, it stays below $-\eta$ after shrinking the cone and the $\epsilon$ interval. The positive term in (1119.7) then absorbs the bounded $\epsilon E$ and leaves a positive multiple of $\epsilon|\log\epsilon|$. Together with the quadratic lower bound from (1119.6) and $t$ comparable to $R$ in the cone, this gives (1119.2). Swapping the two flags shifts the relative phase by $\pi$ and takes the second direction to the first. Outside both cones the uniform strictly positive normalized margin already implies (1119.2) after shrinking the neighborhood. At $R=0$ the true loss and residual vanish. Convexity at fixed diagonal now proves the assertion for all retained coherences.

## 追加锚（本行以下为增补区）

## 1120. The finite-reference two-flag tangent bound at every retained spectrum

Use (1119.1) and (1119.3) with a fixed actual retained ratio $0<e\le1$ in place of $\epsilon$. Fix $0<r<1$, and use a displacement $h\to0^+$ with $t_{\rm actual}=ht$, $v-r=h m U$ and $d-r=h m V$, where $m=\sqrt{r(1-r)}$. The phase is $\phi$, and the retained state has diagonal $(a,q)$ with $q=1-a$.

**Theorem 1120.1 (Sharp bound across finite retained spectra).** If the genuine quadratic entropy loss has positive coefficient, the full squared trace error divided by that loss has tangent limit at most $24r(1-r)$. For pure retained states the bound is strict at each fixed $0<e<1$, and the tangent limit is $8r(1-r)$ at $e=1$. The bound holds for mixed retained states and arbitrary phase. Over all $e>0$ the constant $24r(1-r)$ is sharp at every fixed pure retained diagonal with $0<a<1$. The full finite-score neighborhood over all $0<e\le1$ is given in Corollary 1120.2.

*Proof.* For pure retained states rotate the phase so that $\psi=(\sqrt a,\sqrt q)$. Define $Q_0=\operatorname{diag}(e^2,1)$, $\ell=(1+e)^{-1}$, $X=\sqrt a U$, $Y=\sqrt q V$, $z=t\cos\phi$ and $w=t\sin\phi$. The two derivatives of $(1+e^2)Z_{e,j}$ at baseline $\tau_j Q_0$ are opposite and equal up to sign to $mA$, with
$$
 A=\begin{pmatrix}e^2U&e t e^{-\mathrm i\phi}\\ e t e^{\mathrm i\phi}&V\end{pmatrix}.
$$
The first derivative of the loss vanishes since the sum of the flag references is fixed. Its second-order coefficient is
$$
 F=\int_0^\infty\langle\psi,R_s A R_s A R_s\psi\rangle\,ds,\qquad R_s=(Q_0+sI)^{-1}.
$$
Indeed the log resolvent expansion gives this integral at each flag. Its argument scales by $\tau_j$ at baseline, and $m^2\sum_j 1/\tau_j=1$. Terms linear in the second reference coefficient cancel by the sum of the reference blocks. Put
$$
 \alpha=\frac{1-e^2+2e^2\log e}{(1-e^2)^2},\qquad
 \beta=\frac{e^2(-2\log e-1+e^2)}{(1-e^2)^2},\qquad \alpha+\beta=1 .
$$
At $e=1$ both equal $1/2$. Integrating the two mixed resolvent terms gives
$$
 F=\tfrac12(X^2+Y^2)+(a\alpha+q\beta)t^2+
     2\sqrt{aq}\,z\big(e\alpha U+\beta V/e\big).
\tag{1120.1}
$$
For example, with $x=e^2$ the integrals of $(x+s)^{-2}(1+s)^{-1}$ and $(x+s)^{-1}(1+s)^{-2}$ are $\alpha/x$ and $\beta/x$. Their sum is $1/x$ by differentiation in $s$. The first follows by differentiation in $x$ of the integral of $(x+s)^{-1}(1+s)^{-1}$.

The first derivative of the right-normalized square root in the two flags is $\pm m C/\sqrt{\tau_j}$, with $C_{00}=U/2$, $C_{11}=V/2$, $C_{01}=e\ell t e^{-\mathrm i\phi}$ and $C_{10}=\ell t e^{\mathrm i\phi}$. These entries follow from the Sylvester equation for the derivative of the square root. The return derivatives are therefore $\pm m(Cp+p C^*)$. With one basis vector $\psi$, the second diagonal entry of this Hermitian derivative is zero. Its full norm squared is its discriminant. The two flags together have squared error coefficient $4m^2 B$, where rotating the two real coordinates as in §1119 gives
$$
 B=(X+2\sqrt q\,e\ell z)^2+(Y+2\sqrt a\,\ell z)^2
       +4(a+e q)^2\ell^2 w^2.
\tag{1120.2}
$$

Define $K_a=6\alpha-4\ell^2-2(3\beta/e-\ell)^2$ and $K_q=6\beta-4e^2\ell^2-2e^2(3\alpha-\ell)^2$. Completing squares gives
$$
 \begin{aligned}
 6F-B={}&2[X+\sqrt q\,e(3\alpha-\ell)z]^2
       +2[Y+\sqrt a(3\beta/e-\ell)z]^2\\
 &+(aK_a+qK_q)(z^2+w^2)\\
 &+\bigl[2q e^2(3\alpha-\ell)^2+2a(3\beta/e-\ell)^2
                   +4aq(1-e)^2\ell^2\bigr]w^2 .
 \end{aligned}
\tag{1120.3}
$$
For $0<e<1$ the two scalar remainders obey
$$
 K_a\ge \frac{10e(1-e)^2}{(1+e)^4},\qquad
 K_q\ge \frac{10e^2(1-e)^2}{(1+e)^4}.
\tag{1120.4}
$$
Here is a power-series proof for the full interval. Write $L=-\log e$ and $y=1-e$. Then $K_a=6e P_a/(1-e^2)^4$ and $K_q=6e^2 P_q/(1-e^2)^4$, with
$$
 \begin{aligned}
 P_a={}&-12eL^2+2L(e^3+3e+2)(1-e^2)-3e(1-e^2)^2,\\
 P_q={}&-12e^4L^2+2L(2e^3+3e^2+1)(1-e^2)-3(1-e^2)^2 .
 \end{aligned}
$$
Use $L=\sum_{n\ge1}y^n/n$ and $[y^n]L^2=2H_{n-1}/n$, where $H_s$ denotes the harmonic sum. Coefficients through degree five vanish, and in degree six both equal $5/3$. For $n\ge6$, the two coefficients are
$$
 \begin{aligned}
 [y^n]P_a &=
 \frac{24(H_{n-2}-1)}{n(n-1)}+
 \frac{2(2j^4+15j^3+46j^2+57j+48)}{(n-1)(n-2)(n-3)(n-4)(n-5)},\qquad j=n-6,\\
 [y^n]P_q &=
 \frac{2[n^5-15n^4+89n^3-285n^2+1098n-3000-288(n-5)H_{n-5}]}
 {n(n-1)(n-2)(n-3)(n-4)(n-5)} .
 \end{aligned}
$$
The first is positive. In the second use $H_{n-5}\le n-5$. The resulting polynomial inside the brackets is $600$ at $n=6$, and at $n=j+7$ equals $j^5+20j^4+159j^3+316j^2+464j+888$. This proves that both series are at least $5y^6/3$, giving (1120.4).

For $0<e<1$, if the right side of (1120.3) vanishes then $t=0$, $X=Y=0$ and $F=0$. At $e=1$, (1120.1)–(1120.2) give $B=2F$. For sharpness at $e\downarrow0$ take $U=0$, $t=1$, $\phi=0$ and $V=\sqrt{a/q}$. Then $B/F\to6$. The true tangent limit is $4m^2B/F$ when $F>0$. At fixed diagonal the pure-state upper bound extends by convexity in the squared error and affinity in the actual loss.

On compact interior $a,r$ intervals and any $0<e_1\le e\le1-\kappa$, the quadratic gap is uniformly positive definite in the real perturbations. It dominates the cubic remainder for the true finite-reference score. This follows from the compact positive spectral floors for the log and square-root derivatives and norm continuity for the leading residual. Theorem 1119.1 covers the interval below $e_1$ for suitably small $e_1$. Combining these neighborhoods gives uniform control up to any fixed margin from $e=1$.

### 1120.1. Uniform control through balanced retention

**Corollary 1120.2 (One physical neighborhood for every retained spectrum).** Fix compact intervals of $a$ and $r$ in $(0,1)$. There is $\delta>0$ such that for all $0<e\le1$, $t_{\rm actual}^2+(v-r)^2+(d-r)^2<\delta^2$ and any retained coherence and phase, the true ordinary Petz squared trace error is at most $6\Delta$. The comparison is strict if $\Delta>0$.

*Proof.* It remains to handle $e$ near one, where the quadratic loss can be degenerate. In the real part of (1120.1) use variables
$X'=X+2\sqrt q\,e\alpha z$ and $Y'=Y+2\sqrt a\,(\beta/e)z$. There the loss is $(X'^2+Y'^2)/2+H_0 z^2$, with
$$
 H_0=a\alpha+q\beta-2(q e^2\alpha^2+a\beta^2/e^2).
$$
The numerator $B$ on these coordinates is the square norm of $(X',Y')$ shifted by $2(\sqrt q\,e(\ell-\alpha),\sqrt a(\ell-\beta/e))z$. For $e<1$ the maximum of the real quadratic ratio is
$$
 2+\frac{4q e^2(\ell-\alpha)^2+4a(\ell-\beta/e)^2}{H_0}.
\tag{1120.5}
$$
This follows by dividing the three input coordinates by their loss weights and taking the largest eigenvalue of the resulting two-output matrix times its transpose. The imaginary direction has ratio $4(a+e q)^2\ell^2/(a\alpha+q\beta)$. For $b=1-e$, expansion of the logarithm gives
$$
 \alpha=\tfrac12+\tfrac b3+\tfrac{b^2}6+O(b^3),\qquad
 H_0=b^2/9+O(b^3),\qquad
 4q e^2(\ell-\alpha)^2+4a(\ell-\beta/e)^2=b^2/36+O(b^3).
$$
Thus (1120.5) tends uniformly to $9/4$ and the imaginary ratio to two. Including $B=2F$ at $e=1$, we have $B\le3F$ throughout a fixed neighborhood of balance.

To pass to actual finite states, write $(1+e^2)Z_{e,j}=\tau_j(Q_0+A_j)$ with $A_+=(m/r)A$ and $A_-=-(m/(1-r))A$ for the single actual Hermitian increment $A$. Here $A$ specifies the four coordinates in (1120.1)–(1120.2) without a separate displacement parameter. Its norm is bounded by a constant times the reference displacement on the stated compact intervals. Use $F$ as the log-resolvent integral for this increment. The exact second-order resolvent remainder, after the linear cancellation in (1119.3), gives
$$
 \Delta=\sum_j\tau_j\int_0^\infty
   \langle \psi,R_s A_j(Q_0+A_j+sI)^{-1}A_j R_s\psi\rangle\,ds
 \ \ge\ (1-O(\|A\|))F .
\tag{1120.6}
$$
The inequality is multiplicative. Indeed $Q_0$ is uniformly positive near balance, so the middle resolvent dominates $(1-O(\|A\|))R_s$ uniformly in $s$ and the outer factors remain unchanged.

A multiplicative estimate for the root remainder holds on the same directions. Write $x=e^2$, $r_0=(x+s)^{-1}$, $r_1=(1+s)^{-1}$ and $P_0=\operatorname{diag}(1,0)$. Put $D_1=A\psi$, $D_2=(1-x)A P_0\psi$, so
$$
 A R_s\psi=r_1(D_1+r_0D_2).
$$
On $s\in[0,1]$ the two functions $1,r_0$ have a uniformly positive scalar Gram matrix as $x$ stays in a compact positive neighborhood of one. Using the uniform resolvent floor on this interval gives $F\ge c(\|D_1\|^2+\|D_2\|^2)$. Also
$$
 A R_s Q_0^{-1/2}\psi
   =r_1D_1+\frac{x^{-1/2}r_0-r_1}{1-x}D_2 .
$$
The difference quotient extends at $x=1$ and is bounded by $C/(1+s)$ by the mean-value theorem. Thus the last vector is bounded by $C\sqrt F/(1+s)$ uniformly in $s$.

The root integral for $\sqrt{Q_0+A_j}-\sqrt{Q_0}$ has linear term $\pi^{-1}\int_0^\infty s^{1/2}R_s A_j R_s\,ds$. Its remainder has integrand $-\pi^{-1}s^{1/2}(Q_0+A_j+sI)^{-1}A_j R_s A_j R_s$. Acting on $Q_0^{-1/2}\psi$, the linear term is $O(\sqrt F)$ and the remainder is $O(\|A\|\sqrt F)$ by the preceding bounds. When forming the two returned outer products their additional quadratic terms have norm $O(F)$, which is $O(\|A\|\sqrt F)$ since $F\le C\|A\|^2$. These estimates retain both flag weights. The actual unhalved error is therefore at most $2m\sqrt B+C\|A\|\sqrt F$, where $2m\sqrt B$ is the norm of the full linear residual from (1120.2). In particular,
$$
 \|\rho-Y\|_1^2\le \bigl(\sqrt{3}+C\|A\|\bigr)^2 F ,
$$
since $2m\le1$ and $B\le3F$. Together with (1120.6), this gives a strict coefficient less than six for all small enough $\|A\|$ when $F>0$. The same estimates give zero residual when $F=0$. The convexity argument from §1119 extends the inequality and strictness at positive loss to every retained state. Combining this neighborhood with Theorem 1119.1 and the compact interior comparison in Theorem 1120.1 proves the corollary.

## 追加锚（本行以下为增补区）

## 1121. Controlled Petz neighborhoods at both retained-population endpoints

This section extends the two-flag product-source estimates of §§1118–1119 to two controlled neighborhoods in which the retained population approaches either endpoint. Use the faithful reference (1119.1), with $e$ in place of $\epsilon$. Thus $j=\pm1$, $\tau=(r,1-r)$, $v=(v,1-v)$, $d=(d,1-d)$ and

$$
\begin{gathered}
 s_j=(1-t^2)v_j,\qquad W_j=jt\sqrt{1-d_j}\,e^{\mathrm i\phi},\\
 M_j=(1+e^2)Z_{e,j}=
 \begin{pmatrix}
 e^2(s_j+|W_j|^2)&e\overline W_j\sqrt{d_j}\\
 eW_j\sqrt{d_j}&d_j
 \end{pmatrix},\qquad
 Q=\frac{\operatorname{diag}(e^2,1)}{1+e^2},\\
 \rho=\bigoplus_j\tau_jp,\qquad
 K_j=\sqrt{Z_{e,j}}Q^{-1/2},\qquad
 Y_e=\bigoplus_jK_jpK_j^*,\\
 \Delta_e=D(\rho\Vert Z_e)-D(p\Vert Q),\qquad
 N_e=\|\rho-Y_e\|_1^2.
\end{gathered}
\tag{1121.1}
$$

The channel is the partial trace of the classical flag. Both flags retain their actual masses in the ordinary Petz return. Logarithms are natural and the trace norm is unhalved. Put $u=v-r$ and $f=d-r$.

**Theorem 1121.1 (Controlled neighborhoods of both retained-population endpoints).** Fix $0<\xi<1/2$ and $0\le M<\infty$. There exist positive constants $h_0,s_0,e_0,c$, depending only on $\xi,M$, such that the following holds. Let $r\in[\xi,1-\xi]$, $|\nu|,|\lambda|\le M$, and let $\phi$ be arbitrary modulo $2\pi$. Independently choose $0<h<h_0$, $0<s<s_0$, $0<e<e_0$, and use either chart

$$
\begin{aligned}
 \text{low chart: }&k=h,\quad t=s,\quad u=\nu s,\quad f=\lambda hs,\\
 \text{high chart: }&k=h^{-1},\quad t=hs,\quad u=\nu hs,\quad f=\lambda s.
\end{aligned}
\tag{1121.2}
$$

Let $p$ be any retained density matrix with diagonal $(a,q)=(k^2,1)/(1+k^2)$ and any coherence allowed by positivity. With $L=|\log e|$, the actual finite reference and source in (1121.1) satisfy

$$
\begin{aligned}
 \text{low chart: }&6\Delta_e-N_e
 \ge c s^2\big[h^2(s^2+eL)+e^2L\big],\\
 \text{high chart: }&6\Delta_e-N_e
 \ge c h^2s^2(s^2+eL).
\end{aligned}
\tag{1121.3}
$$

The upper bounds on the three small parameters are independent. These charts include every bounded choice of $u/t$ and $f/(kt)$. In particular $\Delta_e>0$ throughout the stated positive parameter ranges.

*Proof.* The fixed-diagonal argument from (1119.3) applies to the actual finite reference. The loss is affine in $p$, the residual is linear in $p$, and its squared norm is convex. It suffices to prove a uniform lower bound for the pure states at that diagonal. A retained diagonal rotation makes their vector $\psi=(\sqrt a,\sqrt q)$ and moves their relative phase to $W$. Write

$$
 c_0=\sqrt{aq},\qquad m=\sqrt{r(1-r)},\qquad
 \ell=t/s=\begin{cases}1&\text{in the low chart},\\ h&\text{in the high chart}.
 \end{cases}
$$

For each flag write $R_j=\tau_jp-K_jpK_j^*$ and define its real discriminant vector

$$
 X_j=\big((R_j)_{00}-(R_j)_{11},\ 2\Re(R_j)_{01},\ 2\Im(R_j)_{01}\big).
$$

Each $R_j$ is a difference of positive matrices of rank one. Its determinant is nonpositive, so $\|R_j\|_1=|X_j|$. This also holds for the collapsed return at $e=0$.

First consider collapse. The vectors $X_j$ at $e=0$ are real analytic in $h,s$ and the local parameters on neighborhoods of the compact parameter sets in either chart. The source vector is $(h,1)/\sqrt{1+h^2}$ in the low chart and $(1,h)/\sqrt{1+h^2}$ in the high chart. At collapse $X_j$ vanishes when $s=0$ for every $h$. It also vanishes when $h=0$ for every $s$. In the low chart the latter identity follows from $d=r$ and the lower source endpoint. In the high chart it follows from $v=r$, $t=0$ and the upper source endpoint. Therefore $X_j/(hs)$ has an analytic extension. The collapsed loss is

$$
 \Delta_0=a[-\log(1-t^2)+D(\tau\Vert v)]+qD(\tau\Vert d).
$$

The binary divergences vanish quadratically in $u$ and $f$, respectively. Substitution of (1121.2) proves that $\Delta_0/(h^2s^2)$ extends analytically too. Consequently

$$
 G_0=\frac{6\Delta_0-N_0}{h^2s^2}
$$

extends continuously, including points where a normalized discriminant vector is zero.

At $s=0$ use the quadratic identity (1119.4). Its variables satisfy

$$
 \frac{at^2}{h^2s^2}=\frac1{1+h^2},\qquad
 \frac Ut=\frac\nu m,\qquad
 \frac{\sqrt q\,V}{\sqrt a\,t}=\frac\lambda m,
 \qquad U=u/m,\quad V=f/m.
$$

In units of $at^2$, the quadratic gap is

$$
\begin{aligned}
 &6(1-4m^2)\left[1+\frac{\nu^2+\lambda^2}{2m^2}\right]\\
 &\quad+8m^2\left[\left(\frac\nu m\right)^2+
       \left(\frac\lambda m-\cos\phi\right)^2+
       (3-2a)\sin^2\phi\right].
\end{aligned}
$$

It has a uniform strictly positive margin away from fixed small neighborhoods of
$r=1/2$, $\nu=0$, $(\lambda,\phi)=(1/2,0)$ or $(-1/2,\pi)$. This remains true at $h=0$, since $3-2a\ge1$. Compactness and the preceding continuity give $G_0\ge c_*>0$ outside those neighborhoods for all small enough $s$.

In the positive-phase neighborhood use

$$
 x=r-1/2,\qquad z=(s,x,\nu,\lambda-1/2,\phi),
$$

with the small representative of $\phi$. At $z=0$, each squared collapsed discriminant divided by $h^2s^2$ has the value $9/[4(1+h^2)]$. This follows either from the first residuals used in (1119.4) or from the center values preceding (1119.6). Thus $G_0$ is analytic in $z$ in this neighborhood, uniformly down to $h=0$. Substitute $t=\ell s$, $y=\nu$, $w=k(\lambda-1/2)$ in (1119.6) and multiply by $t^2/(h^2s^2)$. Its quadratic Taylor polynomial becomes

$$
 \frac{36(x-b_*\ell s)^2+(F_*/a)\ell^2s^2+
        8\nu^2+8(\lambda-1/2)^2+2(3-2a)\phi^2}{1+h^2},
\tag{1121.4}
$$

where Theorem 1118.1 gives

$$
 b_*=-\frac{k(17k^2+44)}{72(1+k^2)},\qquad
 F_*=\frac{k^2(35k^4+944k^2+288)}{144(1+k^2)^2}.
$$

The coefficient $b_*\ell$ stays bounded in both charts. The coefficient $(F_*/a)\ell^2$ extends to $h=0$ with values $2$ and $35/144$ in the low and high charts, respectively. It has a uniform positive lower bound. For each $h>0$, (1119.6) identifies the Taylor coefficients of the analytic normalized function. Those coefficients extend analytically to $h=0$, so the same polynomial holds there. Uniform Taylor remainder bounds now give

$$
 G_0\ge c_*|z|^2
\tag{1121.5}
$$

on a sufficiently small fixed cone. Exchange of the two flags takes $(x,\nu,\lambda,\phi)$ to $(-x,-\nu,-\lambda,\phi+\pi)$ and proves the corresponding bound in the other cone.

We next retain the genuine loss. The unnormalized matrix $M_j$ has a high eigenvalue $H_j$ and low eigenvalue $e^2L_j$. The functions $H_j,L_j$ are positive analytic functions near the chart closures and are bounded away from zero. Let $P_j$ be the low spectral projector, analytic in $e$. The scalar normalization of $Z_{e,j}$ cancels against $\log Q$. Define

$$
\begin{aligned}
 C&=a-\sum_j\tau_j\langle\psi,P_j\psi\rangle,\\
 D_{\rm reg}&=\sum_j\tau_j\log\tau_j
 -\sum_j\tau_j\left\langle\psi,
   [ (\log L_j)P_j+(\log H_j)(I-P_j)]\psi\right\rangle.
\end{aligned}
$$

The exact loss is $\Delta_e=D_{\rm reg}-2LC$. At $e=0$ one has $C=0$ and $D_{\rm reg}=\Delta_0$.

Both $C$ and $D_{\rm reg}$ are divisible analytically by $s^2$. Indeed at $s=0$ the reference is $Z_{e,j}=\tau_jQ$, so both functions vanish. For $e>0$, the first projector derivative at $\tau_jQ$ has the common homogeneity factor $1/\tau_j$. Its sum with weights $\tau_j$ vanishes because the reference increments sum to zero. The same homogeneity of the log derivative proves vanishing of the first derivative of the true loss. Subtracting its logarithmic term gives the corresponding vanishing for $D_{\rm reg}$. These identities extend to $e=0$ by analyticity. The exact derivative (1119.8) gives, in either chart,

$$
 C_e(0)=-\frac{2c_0tf\cos\phi}{\sqrt{d(1-d)}}=-h^2s^2A,
 \qquad
 A=\frac{2\lambda\cos\phi}{(1+h^2)\sqrt{d(1-d)}}.
\tag{1121.6}
$$

Here $A$ is bounded throughout the parameter sets and has a uniform positive lower bound in both equality cones, including their endpoint closures.

For the return, the two-by-two square root in (1119.5) can be written explicitly as

$$
\begin{gathered}
 \alpha_j=s_j+|W_j|^2,\qquad g_j=\sqrt{s_jd_j},\\
 K_j=\frac1{\sqrt{d_j+2eg_j+e^2\alpha_j}}
 \begin{pmatrix}
 g_j+e\alpha_j&e\overline W_j\sqrt{d_j}\\
 W_j\sqrt{d_j}&d_j+eg_j
 \end{pmatrix},\qquad
 K_j(0)=\begin{pmatrix}\sqrt{s_j}&0\\W_j&\sqrt{d_j}\end{pmatrix}.
\end{gathered}
\tag{1121.7}
$$

This is analytic up to $e=0$. For every $e$, the residual vanishes at $s=0$, so $B_j=X_j/s$ extends analytically. With $B=(B_+,B_-)$, put

$$
 F(B)=(|B_+|+|B_-|)^2,\qquad N_e=s^2F(B).
$$

On bounded sets,

$$
 |F(B)-F(B')|\le C_1(|B|+|B'|)|B-B'|,
\tag{1121.8}
$$

where $|B|$ is the Euclidean norm of the pair of vectors.

Consider the high chart. At $h=0$, $M_j$ is diagonal with upper entry $e^2\tau_j$ and lower entry $d_j$, and the source is the upper endpoint. Its loss and residual vanish identically. Thus $B_j$ has a factor $h$ for every $e$. The first derivatives in $h$ of $C$ and $D_{\rm reg}$ also vanish there. The source derivative is off-diagonal, while the projector and regular logarithm at $h=0$ are diagonal. The diagonal derivative of the spectral projector is zero. For small $e$ the two eigenspaces are distinct, and the upper diagonal derivative of the regular logarithm is $(\partial_hv_j)/\tau_j$. Its weighted sum is zero since $\sum_jv_j=1$. The diagonal derivative of $p$ vanishes as well. Hence both analytic functions have factors $h^2s^2$.

Analytic division and (1121.6) give the uniform estimates

$$
 \frac C{h^2s^2}=-eA+O(e^2),\qquad
 \frac{D_{\rm reg}-\Delta_0}{h^2s^2}=O(e).
$$

The bounded analytic vectors $B_j/h$ change by $O(e)$. Applying (1121.8) to those vectors gives $(N_e-N_0)/(h^2s^2)=O(e)$, including points where one vector vanishes. Consequently

$$
 \frac{6\Delta_e-N_e}{h^2s^2}
 =G_0+12eLA+O(e+e^2L).
$$

In the equality cones the positive $eL$ term absorbs the error for small $e$ and preserves (1121.5). Outside those cones $G_0$ has a fixed positive lower bound, which absorbs the entire $O(eL)$ change. Since $s^2+eL$ is bounded above, these two estimates give the high-chart assertion in (1121.3).

In the low chart $B_j(h,0)=hV_j$ with $V_j$ analytic, and $B_j(h,e)-B_j(h,0)=O(e)$. At $h=0$ one has $d=r$ and the source is the lower endpoint. The lower diagonal entry of the low projector is

$$
 (P_j)_{11}=e^2\frac{|W_j|^2}{d_j}+O(e^4),\qquad
 \sum_j\tau_j\frac{|W_j|^2}{d_j}=s^2.
$$

Thus the $e^2$ coefficient of $C$ at $h=0$ is exactly $-s^2$, for every $s$ and every other allowed local parameter. Divide analytically by $s^2$ before Taylor expansion in $e$. This gives

$$
 \frac C{s^2}=-eh^2A+e^2[-1+O(h+e)].
$$

The first $e$ derivative of $D_{\rm reg}/s^2$ has a factor $h$. At $h=0$ it is zero because the projector derivative is off-diagonal, the eigenvalues' regular terms are even in $e$, and the source is the lower endpoint. Hence

$$
 \frac{D_{\rm reg}-\Delta_0}{s^2}=O(he+e^2),\qquad
 \frac{N_e-N_0}{s^2}=O(he+e^2),
$$

where the second estimate follows from (1121.8) and $B(h,0)=O(h)$. Outside the equality cones the gap divided by $s^2$ is therefore at least

$$
 c_*h^2-C_2eLh^2+12[1-O(h+e)]e^2L-C_2(he+e^2).
$$

Choose $e$ small so that the $eLh^2$ cost is absorbed. Young's inequality absorbs $C_2he$ into half the collapsed $h^2$ margin and a bounded multiple of $e^2$. The remaining $e^2$ costs are absorbed by $e^2L$ as $L\to\infty$.

Inside the positive-phase cone we require the sharper estimate

$$
 \frac{|D_{\rm reg}-\Delta_0|+|N_e-N_0|}{s^2}
 \le C_3\big[e h(h+|z|)+e^2\big].
\tag{1121.9}
$$

For the regular term, direct differentiation of the low projector at $e=0$ gives

$$
 \left.\partial_eD_{\rm reg}\right|_{e=0}
 =2c_0\sum_j\tau_j\frac{\Re W_j}{\sqrt{d_j}}
                    \log\frac{s_j}{d_j}.
$$

After differentiation in $h$ at $h=0$, set $\nu=0$. Then $v=r$, $d=r$ at $h=0$, and $s_j/d_j=1-s^2$. The logarithm is independent of $j$ and

$$
 \sum_j\tau_j\frac{W_j}{\sqrt{d_j}}
 =s e^{\mathrm i\phi}\big[\sqrt{r(1-r)}-\sqrt{r(1-r)}\big]=0.
$$

This cancellation holds for every small $s$ before division by $s^2$. The analytic coefficient of $h$ in $\partial_e(D_{\rm reg}/s^2)$ therefore vanishes at the cone center. It is bounded by $C_3(h+|z|)$, giving the regular part of (1121.9) with a uniform $O(e^2)$ remainder.

The necessary central derivative for the norm can also be computed directly. From (1121.7), the collapsed low-chart residual entries for $\nu=0$ are

$$
\begin{aligned}
 (R_j)_{00}&=\frac{h^2(\tau_j-s_j)}{1+h^2},\\
 (R_j)_{11}&=\frac{\tau_j-d_j-h^2|W_j|^2
                             -2h\sqrt{d_j}\Re W_j}{1+h^2},\\
 (R_j)_{01}&=\frac{h(\tau_j-\sqrt{s_jd_j})
                             -h^2\sqrt{s_j}\overline W_j}{1+h^2}.
\end{aligned}
$$

Here $d_j=\tau_j+j\lambda hs$ and $s_j=(1-s^2)\tau_j$. Differentiating these entries in $h$ at zero and dividing their discriminant vector by $s$ gives

$$
 \left.V_j\right|_{h=0,\nu=0}
 =\left(j(\lambda+2m\cos\phi),\
        \frac{2\tau_j(1-\sqrt{1-s^2})}{s},\ 0\right),
\tag{1121.10}
$$

where the second coordinate has its analytic value zero at $s=0$. For the finite derivative at $h=0$, the second column of (1121.7) has value $(0,\sqrt{d_j})^{\mathsf T}$ and $e$ derivative $(\overline W_j,0)^{\mathsf T}$ at $e=0$. Its residual derivative therefore has zero diagonal entries and upper off-diagonal entry $-\overline W_j\sqrt{d_j}$. Since $d_j=\tau_j$ at $h=0$,

$$
 \left.\partial_eB_j\right|_{h=e=0,\nu=0}
 =(0,-2jm\cos\phi,2jm\sin\phi).
$$

At $z=0$ these two computations read

$$
 V_j=(3j/2,0,0),\qquad \partial_eB_j=(0,-j,0).
$$

In particular $|V_j|=3/2$, and $DF(V)[\partial_eB]=0$. Both $V_j$ stay bounded away from zero in a fixed small cone. For $0<e\le c_1h$ with a fixed sufficiently small $c_1$, the vectors along the Taylor segment remain nonzero after division by $h$. The Hessian of $F$ is homogeneous of degree zero and bounded on this set. Taylor's theorem gives an $O(e^2)$ remainder, including the bounded second derivative of $B$ paired with $DF(B)$. The first derivative is

$$
 \left.\partial_eF(B)\right|_{e=0}
 =h\,DF(V)\left[\left.\partial_eB\right|_{e=0}\right].
$$

Its analytic coefficient after the factor $h$ vanishes at $h=0,z=0$ by the calculation above, and is bounded by $C_3(h+|z|)$. For $e\ge c_1h$ the global estimate $O(he+e^2)$ is already $O(e^2)$. This proves the norm part of (1121.9) for every relative rate of $e$ and $h$.

Using (1121.9), the low-chart gap divided by $s^2$ inside the cone is at least

$$
 c_*h^2|z|^2+12eLh^2A+12[1-O(h+e)]e^2L
       -C_4(eh^2+eh|z|+e^2).
\tag{1121.11}
$$

The term $eh^2$ is absorbed by $eLh^2$. Young's inequality absorbs $eh|z|$ into half the quadratic margin and a bounded multiple of $e^2$. The $e^2L$ term absorbs every bounded $e^2$ cost. Since $|z|\ge s$, this gives the required low-chart lower bound inside the cone. The other cone follows by flag exchange. The outside-cone estimate gives the same bound there because $s^2+eL$ is uniformly bounded above. Finally convexity at fixed diagonal transfers the uniform lower bounds from pure $p$ to all allowed retained coherences. Their right sides are positive, proving $\Delta_e>0$. $\square$

**Proposition 1121.2 (Quantitative tuned paths with independent rates).** In either chart take the pure retained state $p=\psi\psi^*$ with $\psi=(\sqrt a,\sqrt q)$ and the actual product source and reference (1121.1). Set

$$
 \nu=0,\qquad\lambda=1/2,\qquad\phi=0,\qquad
 r=1/2+b_*t,
$$

where $b_*$ is the function of $k$ in Theorem 1118.1. As $h,s,e\downarrow0$ with arbitrary relative rates, the full finite-reference gap satisfies

$$
\begin{aligned}
 \text{low chart: }\quad
 6\Delta_e-N_e
 &=2h^2s^4+24eLh^2s^2+12e^2Ls^2
       +o\big(h^2s^4+eLh^2s^2+e^2Ls^2\big),\\
 \text{high chart: }\quad
 6\Delta_e-N_e
 &=\frac{35}{144}h^2s^4+24eLh^2s^2
       +o\big(h^2s^4+eLh^2s^2\big).
\end{aligned}
\tag{1121.12}
$$

The remainders are joint remainders, uniform over the relative rates. Each displayed leading sum is positive and its ratio to the corresponding actual gap tends to one.

*Proof.* The scaled coefficient $b_*\ell$ is bounded, so $r$ remains in any prescribed compact interval containing $1/2$ for all small $s$. Also $v=r$ and $d=r+kt/2$ remain strictly between zero and one. These are the pure equality directions used in (1119.6), with the quartic tuning of Theorem 1118.1.

The analytically normalized collapsed gap along these paths is even in $s$. Indeed replacing $s$ by $-s$ exchanges the two flags, including their probabilities and the signs of $W_j$. Its $s^2$ coefficient is determined by (1121.4). Uniform analyticity therefore gives

$$
 6\Delta_0-N_0=h^2s^4[\gamma(h)+O(s^2)],
$$

where the exact coefficient functions are

$$
 \gamma_{\rm low}(h)=\frac{35h^4+944h^2+288}{144(1+h^2)^2},\qquad
 \gamma_{\rm high}(h)=\frac{35+944h^2+288h^4}{144(1+h^2)^2}.
$$

Thus $\gamma_{\rm low}(h)=2+O(h^2)$ and $\gamma_{\rm high}(h)=35/144+O(h^2)$. Along the paths $A=2+o(1)$ and $|z|=O(s)$, uniformly as $h,s\to0$.

In the high chart the finite-reference expansion in the proof of Theorem 1121.1 has error $O(h^2s^2[e+e^2L])$. This is $o(h^2s^2[s^2+eL])$ for arbitrary relative rates, because $e/(eL)=1/L\to0$ and $e^2L/(eL)=e\to0$. This proves its formula in (1121.12).

In the low chart (1121.9) bounds the regular loss and norm errors by

$$
 O\big(s^2[eh^2+ehs+e^2]\big).
$$

Here $eh^2$ and $e^2$ are smaller by a factor $1/L$ than their corresponding logarithmic terms, and

$$
 ehs\le\frac{h^2s^2+e^2L}{2\sqrt L}.
$$

Hence that entire error is $o(s^2[h^2s^2+eLh^2+e^2L])$ uniformly in the relative rates. The exact expansion of $C/s^2$ contributes $12eLh^2A+12e^2L[1+O(h+e)]$ to the gap divided by $s^2$. Combining it with the collapsed coefficient gives the low-chart formula in (1121.12). $\square$

The claims cover bounded shifts in these endpoint coordinates and compact environmental populations. Unbounded shifts, environmental flag-population escape, correlated sources and the general coefficient $C(2)$ remain open. The diagonal-population endpoint bound is already established in continuation I, Theorem 38.1.

The physical Schur reference, ordinary Petz normalization and collapsed product loss retain their attribution to §§1117–1119. The endpoint estimates and joint tuned asymptotics here are repository-derived results. The source is the supplied `petz-endpoint-uniform-cones/proof.txt`, dated 10 December 2026, with SHA-256 `31a0de80f61a323f68b998c0b957390a1feca61420fa53de99fd4fb47b0db408`. The manuscript baseline is continuation XX at commit `feb393929d7ea4fc9ac041e751b5d92e5aac7c71`. The authoring agent expanded that supplied proof into the present ordinary proof and derived (1121.10) and the central finite derivative directly from (1121.7). No independent literature search or Lean formalization was performed for this append.

The supplementary calculation `endpoint_uniform_replay.py` imports the existing `endpoint_check.physical` from `petz-endpoint-population-next/endpoint_check.py`, whose SHA-256 is `5235754c6e356ca8b0615ac61c2aef6fd4b5e01cea69afb60c012ff585d7a7b9`. It computes the actual finite loss and complete squared trace norm at 220 decimal digits for both charts, with $h=\delta^\alpha$, $s=\delta^\beta$, $e=\delta^\chi$, $\delta=10^{-n}$, $n\in\{1,3,6,12\}$ and $(\alpha,\beta,\chi)\in\{(1,1,8),(1,2,3),(3,1,1),(2,3,1),(3,1,3)\}$. The gap divided by its leading sum in (1121.12) approaches one in these samples. The low-chart $e^2L$ cases exhibit the expected slow logarithmic convergence. The saved output `endpoint_uniform_replay.out` records all 40 finite calculations, their leading-term shares, positive losses and gaps, and returned-trace checks. The command was `PYTHONDONTWRITEBYTECODE=1 python3 endpoint_uniform_replay.py`. These finite calculations supply supplementary evidence for the asymptotics. The uniform estimates are proved above.

## 追加锚（本行以下为增补区）

## 1122. Two collective testing profiles at the sharp ordinary Petz endpoints

Use natural logarithms, unhalved trace norms and equal testing priors. We use the physical reference (1119.1) and the tuned endpoint paths of Proposition 1121.2. All states below are the original product source and its own ordinary Petz return for the partial trace of the two classical flags. The parameter $e$ is positive at every finite stage.

Put

$$
U=1+k^2,\qquad b_*(k)=-\frac{k(17k^2+44)}{72U},\qquad
\psi=\frac{(k,1)^{\mathsf T}}{\sqrt U},\qquad p=|\psi\rangle\langle\psi|,
\qquad r=\frac12+b_*(k)t,\quad v=r,\quad d=r+\frac{kt}{2}.
\tag{1122.1}
$$

For $j=\pm1$, define the two probabilities $\tau_j=1/2+jb_*(k)t$ and $d_j=\tau_j+jkt/2$, and set

$$
\begin{gathered}
S_j=(1-t^2)\tau_j,\qquad w_j=jt\sqrt{1-d_j},\qquad A_j=S_j+w_j^2,\\
Z_{e,j}=\frac1{1+e^2}
\begin{pmatrix}e^2 A_j&e w_j\sqrt{d_j}\\e w_j\sqrt{d_j}&d_j\end{pmatrix},
\qquad \rho=\bigoplus_j\tau_jp,\qquad Z_e=\bigoplus_j Z_{e,j}.
\end{gathered}
\tag{1122.2}
$$

These are (1119.1) at phase zero with $v=r$. In particular, $\sum_jS_j=1-t^2$, $\sum_jw_j^2=t^2$ and $\sum_jw_j\sqrt{d_j}=0$. Thus $Z_e$ is a faithful density for all sufficiently small positive parameters and its actual retained marginal is $Q_e=\operatorname{diag}(e^2,1)/(1+e^2)$. Let

$$
\begin{gathered}
K_j=Z_{e,j}^{1/2}Q_e^{-1/2},\qquad
Y_e=\bigoplus_j K_jpK_j^*,\\
\Delta=D(\rho\Vert Z_e)-D(p\Vert Q_e),\qquad
\mathcal N=\|\rho-Y_e\|_1^2,\\
R_n=\inf_{0\le E\le I}\frac{\operatorname{Tr}\rho^{\otimes n}(I-E)
                   +\operatorname{Tr}Y_e^{\otimes n}E}{2}.
\end{gathered}
\tag{1122.3}
$$

**Theorem 1122.1 (Exact endpoint collective profiles).** Let $h,s,e>0$ tend to zero. On the low chart take $k=h,t=s$ and assume $e^2|\log e|=o(h^2)$. On the high chart take $k=1/h,t=hs$, with arbitrary independent $e\to0$. In both charts,

$$
\frac{\Delta}{h^2s^2}\longrightarrow\frac32,\qquad
\frac{\mathcal N}{h^2s^2}\longrightarrow9,\qquad
\frac{\mathcal N}{\Delta}\longrightarrow6.
\tag{1122.4}
$$

For every sequence of positive integers $n$ with $n\Delta\to\Lambda\in(0,\infty)$, the exact optimal errors satisfy

$$
\begin{aligned}
R_n^{\mathrm{low}}&\longrightarrow
  G(\Lambda):=\Phi\!\left(-\sqrt{\frac{3\Lambda}{2}}\right),\\
R_n^{\mathrm{high}}&\longrightarrow
  H(\Lambda):=\frac{1-\sqrt{1-\exp(-3\Lambda/2)}}2,
\end{aligned}
\qquad H(\Lambda)<G(\Lambda)\quad(\Lambda>0).
\tag{1122.5}
$$

Here $\Phi$ is the standard normal distribution function. Each limit has an explicit sequence of finite attaining measurements and a matching lower bound for every collective POVM.

*Proof.* We first derive the actual returned masses and conditional vectors. Write $g_j=\sqrt{S_jd_j}$ and $D_j=\sqrt{d_j+2eg_j+e^2A_j}$. The positive two-by-two square root in (1122.2) gives

$$
K_j=\frac1{D_j}
\begin{pmatrix}g_j+eA_j&e w_j\sqrt{d_j}\\
                 w_j\sqrt{d_j}&d_j+eg_j\end{pmatrix},\qquad
K_j^*K_j=\begin{pmatrix}A_j&w_j\sqrt{d_j}\\w_j\sqrt{d_j}&d_j\end{pmatrix}.
\tag{1122.6}
$$

Set $y_j=K_j\psi$, $q_j=\|y_j\|^2$ and $\delta_j=q_j-\tau_j$. The second identity in (1122.6) proves exactly

$$
\begin{aligned}
q_j&=\frac{k^2A_j+d_j+2kw_j\sqrt{d_j}}{U},\\
\delta_j&=j\frac{kt}{U}\left(\frac12+2\sqrt{d_j(1-d_j)}\right)
        +\frac{k^2t^2}{U}(1-d_j-\tau_j).
\end{aligned}
\tag{1122.7}
$$

Thus $q_++q_-=1$ and the actual flag law is independent of $e$. For the two charts respectively,

$$
\begin{aligned}
r_{\mathrm{low}}&=\frac12-\frac{hs(17h^2+44)}{72(1+h^2)},
&d_{\mathrm{low}}&=r_{\mathrm{low}}+\frac{hs}{2},\\
r_{\mathrm{high}}&=\frac12-\frac{s(17+44h^2)}{72(1+h^2)},
&d_{\mathrm{high}}&=r_{\mathrm{high}}+\frac{s}{2}.
\end{aligned}
\tag{1122.8}
$$

In particular $r,d\to1/2$. Substitution into (1122.7) gives $q_+-r\sim3hs/2$ in the low chart and $q_+-r=O(h^2s)=o(hs)$ in the high chart.

Take $\eta=(1,-k)^{\mathsf T}/\sqrt U$ and decompose $y_j=\alpha_j\psi+\beta_j\eta$. The two independent inner products with the first formula in (1122.6) give

$$
\begin{aligned}
\alpha_j&=\frac{k^2(g_j+eA_j)+k(1+e)w_j\sqrt{d_j}+d_j+eg_j}{UD_j},\\
\beta_j&=\frac{k[(1-e)g_j+eA_j-d_j]+(e-k^2)w_j\sqrt{d_j}}{UD_j}.
\end{aligned}
\tag{1122.9}
$$

Let $\chi_j=y_j/\sqrt{q_j}$. Its perpendicular amplitude and squared source overlap are exactly $\beta_j/\sqrt{q_j}$ and

$$
F_j=|\langle\psi,\chi_j\rangle|^2=1-\frac{\beta_j^2}{q_j}.
\tag{1122.10}
$$

In the low chart, at $e=0$ the second formula in (1122.9) reduces to

$$
\beta_j(h,s,0)=\frac{h}{1+h^2}
\left(\sqrt{(1-s^2)\tau_j}-\sqrt{d_j}-hw_j\right)
=O(h^2s+hs^2).
$$

The root is analytic with denominators bounded away from zero. Its difference from this value is $O(es)$, because it vanishes identically at $s=0$ for all $h,e$. Hence, uniformly in the joint rates,

$$
\frac{|\beta_j|}{hs}\le C(h+s+e/h)=o(1).
\tag{1122.11}
$$

The last equality uses $e^2|\log e|=o(h^2)$.

In high coordinates use $\psi=(1,h)^{\mathsf T}/\sqrt{1+h^2}$ and $\eta=(h,-1)^{\mathsf T}/\sqrt{1+h^2}$. The quotient $\beta_j/(hs)$ extends analytically to $h=s=e=0$. To calculate its value directly, at $s=0$ subtract the common baseline $\sqrt{\tau_j}I$ from $K_j$. At fixed $k$ its first variations are zero in entry $00$, $jkt/(4\sqrt{\tau_j})$ in entry $11$, $jt\sqrt{1-\tau_j}/(1+e)$ in entry $10$ and $e$ times the last expression in entry $01$. The baseline variation has zero perpendicular matrix element. With $\tau_j=1/2$ the resulting first term of $\beta_j$ is

$$
\frac{jt[2e-(3+e)k^2]}{2\sqrt2(1+k^2)(1+e)}.
$$

The high-chart value of $\beta_j/(hs)$ at $s=0$ is therefore $j[2eh^2-(3+e)]/[2\sqrt2(1+h^2)(1+e)]$. Analyticity, and evenness of this quotient in $h$, prove

$$
\begin{gathered}
\frac{\beta_j}{hs}=-j\frac3{2\sqrt2}+O(h^2+s+e),\qquad
\frac{\beta_j}{\sqrt{q_j}}=-j\frac32hs+o(hs),\\
F_j=1-\frac94h^2s^2+o(h^2s^2),\qquad j=\pm1.
\end{gathered}
\tag{1122.12}
$$

We next verify the true-loss normalization. This retains the logarithmic finite-reference term. Let $M_j=(1+e^2)Z_{e,j}$, with eigenvalues $H_j,e^2L_j$, where

$$
\begin{gathered}
H_j=\frac{d_j+e^2A_j+\sqrt{(d_j+e^2A_j)^2-4e^2S_jd_j}}2,
\qquad L_j=\frac{S_jd_j}{H_j},\\
P_j=\frac{H_jI-M_j}{H_j-e^2L_j},\qquad
\mathcal C=a-\sum_j\tau_j\langle\psi,P_j\psi\rangle,\qquad a=\frac{k^2}{U},\\
\mathcal D=\sum_j\tau_j\log\tau_j
-\sum_j\tau_j\langle\psi,[(\log L_j)P_j+(\log H_j)(I-P_j)]\psi\rangle.
\end{gathered}
$$

The cancellation of the source entropy and the common factor $1+e^2$ in the actual relative entropies yields

$$
\Delta=\mathcal D-2|\log e|\mathcal C,\qquad
\mathcal C|_{e=0}=0,\qquad
\mathcal D|_{e=0}=\Delta_0=-a\log(1-t^2)+\frac1U D(\operatorname{Ber}(r)\Vert\operatorname{Ber}(d)).
\tag{1122.13}
$$

Here $\Delta_0$ is used only as the boundary value of the analytic term. Both $\mathcal C$ and $\mathcal D$ have a factor $s^2$. To see the first-order cancellation, at $s=0$ the reference block is $\tau_j\operatorname{diag}(e^2,1)$. The projector derivative and the log derivative after scalar normalization have a common factor $1/\tau_j$. Their weighted first derivatives cancel because $\sum_jM_j=\operatorname{diag}(e^2,1)$, and the derivatives of the flag weights cancel because $\sum_j\tau_j=1$. Analytic continuation gives the same division at $e=0$.

At $e=0$ the projector derivative has off-diagonal entries $-w_j/\sqrt{d_j}$ and zero diagonal. Therefore, with $\ell=|\log e|$,

$$
\mathcal C_e(0)=-\frac{2(k/U)t(d-r)}{\sqrt{d(1-d)}}=-h^2s^2 A,
\qquad A=\frac1{(1+h^2)\sqrt{d(1-d)}}\longrightarrow2.
$$

At $h=0$ in the low chart, the source is $|1\rangle$ and the low projector has $11$ entry $e^2w_j^2/d_j+O(e^4)$. The coefficient of $e^2$ in $\mathcal C/s^2$ is consequently $-1$. At the same point the first $e$ derivative of $\mathcal D/s^2$ is zero, since the projector derivative is off diagonal and the regular eigenvalue terms are even in $e$. Uniform Taylor expansion gives

$$
\begin{array}{ll}
\text{low:}&
\mathcal C/s^2=-eh^2A+e^2[-1+O(h+e)],\qquad
(\mathcal D-\Delta_0)/s^2=O(he+e^2),\\[2pt]
\text{high:}&
\mathcal C/(h^2s^2)=-eA+O(e^2),\qquad
(\mathcal D-\Delta_0)/(h^2s^2)=O(e).
\end{array}
\tag{1122.14}
$$

For the high line, $r,d,S_j$ are even in $h$, $w_j$ is odd, and conjugation by $\operatorname{diag}(1,-1)$ takes both the reference and source at $h$ to those at $-h$. Thus $\mathcal C,\mathcal D$ are even in $h$. Both vanish at $h=0$, where the source occupies the common upper endpoint. This proves the additional $h^2$ factor before Taylor expansion in $e$. These are also the endpoint spectral estimates in [R1, S3].

Writing $f=d-r=kt/2$, the binary expansion $D(\operatorname{Ber}(r)\Vert\operatorname{Ber}(r+f))=f^2/[2r(1-r)]+O(|f|^3)$ and the identities $f^2/U=at^2/4$ and $at^2=h^2s^2/(1+h^2)$ give $\Delta_0/(h^2s^2)\to3/2$. Equations (1122.13)–(1122.14) bound the true correction divided by $h^2s^2$ by

$$
\begin{cases}
O(e\ell+e^2\ell/h^2+e/h+e^2/h^2),&\text{low},\\
O(e+e\ell+e^2\ell),&\text{high}.
\end{cases}
$$

It tends to zero under exactly the stated hypotheses. This proves the first limit in (1122.4) for the physical true loss. For the trace score, each actual block is a difference of two positive rank-one matrices, so

$$
\|\tau_jp-|y_j\rangle\langle y_j|\|_1
=\sqrt{(\tau_j-q_j)^2+4\tau_j\beta_j^2}.
\tag{1122.15}
$$

Equations (1122.7), (1122.11) and (1122.12) make each block norm $3hs/2+o(hs)$ in both charts. This proves the other two limits in (1122.4). In particular $n\Delta\to\Lambda$ implies $nh^2s^2\to2\Lambda/3$.

We record the exact finite optimum to justify both attaining effects and the lower bounds. For $x=(j_1,\ldots,j_n)$ set

$$
P_x=\prod_i\tau_{j_i},\qquad Q_x=\prod_iq_{j_i},\qquad
\Psi=\psi^{\otimes n},\quad \Chi_x=\bigotimes_i\chi_{j_i},\quad C_x=\prod_iF_{j_i}.
$$

The source-minus-return block is $B_x=P_x|\Psi\rangle\langle\Psi|-Q_x|\Chi_x\rangle\langle\Chi_x|$. Its at most two nonzero eigenvalues are $[P_x-Q_x\pm\sqrt{(P_x+Q_x)^2-4P_xQ_xC_x}]/2$. Their signs are opposite, allowing zero. Consequently

$$
R_n=\frac12-\frac14\sum_x\sqrt{(P_x+Q_x)^2-4P_xQ_xC_x}.
\tag{1122.16}
$$

This is the elementary subnormalized rank-one formula already present in [R1, S4]. Reading the finite flag string and taking the positive spectral projection of $B_x$, with decision source on that subspace, attains it. Pinching any effect to flag strings preserves its two expectations and its bounds $0\le E\le I$. The positive spectral projection maximizes the difference of expectations within each block. Thus (1122.16) is the optimal risk against every collective POVM, including those that initially couple different strings. The ordinary Petz return tensorizes for product references and sources, so these are also the returns of the actual $n$-copy experiment.

For two full densities write $T(A,B)=\|A-B\|_1/2$. The triangle inequality gives the transfer estimate

$$
|R(A,B)-R(A,B')|\le\tfrac12T(B,B').
\tag{1122.17}
$$

Every fixed binary effect has the same error-change bound.

In the low chart, let $\overline Y=\bigoplus_jq_jp$. The states $Y_e^{\otimes n}$ and $\overline Y^{\otimes n}$ have the same mass $Q_x$ in string $x$, and their conditional pure-state distance is $\sqrt{1-C_x}$. Since $1-\prod_i(1-u_i)\le\sum_i u_i$ and square root is concave,

$$
T(Y_e^{\otimes n},\overline Y^{\otimes n})
=\sum_xQ_x\sqrt{1-C_x}
\le\sqrt{n\sum_jq_j(1-F_j)}
=\sqrt{n\sum_j\beta_j^2}=o(1).
\tag{1122.18}
$$

This replaces only the conditional returned vectors in a comparison pair. Its product error is controlled at the actual copy scale.

The comparison pair is exactly $\operatorname{Ber}(r)^{\otimes n}$ against $\operatorname{Ber}(q_+)^{\otimes n}$. Put $\delta=q_+-r$. For the plus count $K$, the optimal log likelihood of return to source is

$$
L_n=K\log\frac{r+\delta}{r}+(n-K)\log\frac{1-r-\delta}{1-r},
\qquad \frac{n\delta^2}{r(1-r)}\longrightarrow6\Lambda=:V.
\tag{1122.19}
$$

The one-copy means are $-\delta^2/[2r(1-r)]+O(|\delta|^3)$ under source and $+\delta^2/[2r(1-r)]+O(|\delta|^3)$ under return. Both variances are $\delta^2/[r(1-r)]+O(|\delta|^3)$. The centered increments are uniformly $O(|\delta|)\to0$ and $n|\delta|^3\to0$. The triangular-array central limit theorem gives $\mathcal N(-V/2,V)$ and $\mathcal N(V/2,V)$ limits for $L_n$. Threshold zero therefore has both conditional errors tending to $\Phi(-\sqrt V/2)=G(\Lambda)$. The tie probability vanishes by continuity of the limiting laws. This is the exact optimal flag likelihood test. Applied to the actual pair it has exactly the same error, since its decision uses only the actual flag laws. Conversely (1122.17)–(1122.18) give the all-POVM lower bound of this flag risk minus $o(1)$. This proves the low line of (1122.5).

In the high chart, let $\widetilde Y=\bigoplus_j\tau_j|\chi_j\rangle\langle\chi_j|$. Now only the returned flag weights are changed. Since its conditional vectors agree with those of $Y_e$, the product trace distance equals the total variation between their product flag laws. Their one-copy Hellinger affinity is

$$
\mathfrak h=\sqrt{rq_+}+\sqrt{(1-r)(1-q_+)},\qquad
1-\mathfrak h=O((q_+-r)^2).
$$

Cauchy–Schwarz applied to $|\sqrt P-\sqrt Q|(\sqrt P+\sqrt Q)$ gives $\operatorname{TV}(P,Q)\le\sqrt{1-(\sum\sqrt{PQ})^2}$. Affinity tensorizes. Since $q_+-r=O(h^2s)$,

$$
T(Y_e^{\otimes n},\widetilde Y^{\otimes n})
\le\sqrt{1-\mathfrak h^{2n}}
\le\sqrt{2n(1-\mathfrak h)}=o(1).
\tag{1122.20}
$$

For $\rho^{\otimes n},\widetilde Y^{\otimes n}$ the two masses in each string equal $P_x$. Thus (1122.16) becomes exactly

$$
\widetilde R_n=\frac12\left(1-\sum_xP_x\sqrt{1-\prod_iF_{j_i}}\right).
\tag{1122.21}
$$

The two estimates (1122.12) have a common leading coefficient, so uniformly over all strings

$$
\log\prod_iF_{j_i}=-\frac94nh^2s^2+o(nh^2s^2)
\longrightarrow-\frac{3\Lambda}{2}.
$$

Equation (1122.21) tends to $H(\Lambda)$. Equations (1122.17) and (1122.20) transfer this exact optimum to the actual pair. The equal-mass stringwise pure-state Helstrom projections have error $\widetilde R_n+o(1)$ on the actual pair, while every POVM has error at least $\widetilde R_n-o(1)$. One can instead use the actual finite projections from (1122.16) to attain $R_n$ exactly. This proves the high line and both matched optimality assertions.

For strictness, put $x=\sqrt{3\Lambda/2}>0$ and let $f,g$ be the densities of $\mathcal N(-x,1),\mathcal N(x,1)$. Their total variation is $T_G=2\Phi(x)-1$ and their root fidelity is $\mathfrak h_G=\int\sqrt{fg}=e^{-x^2/2}$. The preceding Cauchy–Schwarz bound is strict:

$$
T_G<\sqrt{1-\mathfrak h_G^2}=\sqrt{1-e^{-x^2}}.
\tag{1122.22}
$$

Equality would require $|\sqrt f-\sqrt g|/(\sqrt f+\sqrt g)$ to be constant almost everywhere. This ratio is $|\tanh(xz/2)|$, which is nonconstant for $x>0$, and the densities are positive everywhere. Taking $(1-T)/2$ proves $H(\Lambda)<G(\Lambda)$ for every positive $\Lambda$. $\square$

**Corollary 1122.2 (Critical spectral scaling in the low chart).** On the tuned low chart let $\theta=e^2|\log e|/h^2\to\Theta\in[0,\infty]$ and $n\Delta\to\Lambda\in(0,\infty)$. Then
$$
R_n\longrightarrow\Phi\!\left(-\frac32\sqrt{\frac{\Lambda}{3/2+2\Theta}}\right),
$$
with value $1/2$ at $\Theta=\infty$.

*Proof.* The low-chart regular loss estimate and projector coefficients in §1121 give
$$
\Delta=s^2\left[(3/2+o(1))h^2+(2+o(1))e^2|\log e|\right].
$$
Here the linear signed logarithmic term is $O(e|\log e|h^2s^2)$, and the regular errors are $O(s^2(eh+e^2))$. The latter are $o(s^2[h^2+e^2|\log e|])$ by the arithmetic-geometric mean inequality. The collapsed coefficient follows by the binary loss expansion in §1121.

If $\Theta$ is finite then $e/h\to0$, so the same low-chart flag shift and negligible perpendicular component in Theorem 1122.1 hold. The product-state reduction and binary likelihood limit now use $nh^2s^2\to\Lambda/(3/2+2\Theta)$ and give the claimed Gaussian risk. If $\Theta=\infty$, then $n(h^2+e^2)s^2\to0$. Purify the actual source and return using their flag-amplitude stacks $(\sqrt{\tau_j}\psi)_j$ and $(K_j\psi)_j$ with an additional copy of the flag. Their Euclidean distance is $O(s(h+e))$ by analyticity and vanishing at $s=0$ and at $h=e=0$. The product purifications have trace norm distance at most $2\sqrt n$ times this one-copy bound, by the pure-state overlap formula. Contracting to the actual states gives $R_n\to1/2$. $\square$

### Attribution and scope for §1122

The exact Schur reference and tuned coefficient come from Theorem 1118.1 and Proposition 1121.2. Continuation XVIII Corollary 1056.3 attains the same Gaussian value on a different physical family. Continuation XIX Theorem 1098.2 gives the rank-one block risk and the constant-overlap formula. Continuation XIX §1108 and the present volume §1115 compare matched one-copy risks with different collective risks. The new results identify both profiles on the sharp tuned endpoint families and track the change caused by the low-chart spectral escape. Matching of the loss and single-copy score between endpoints is asymptotic. The proof uses the original ordinary Petz return and finite attaining effects.

The research artifact `proof.txt` has SHA-256 `9cfb8f6fe8965cf20a7e95bd80c6cf5e6b6f2fa27d6ae1ce0d032b7a3b751d59`. The research artifact `critical-low-spectrum-testing-extension.txt` has SHA-256 `f8bdbc39a92c843c48fb5c700724acc4e1fe9b561180aee872635962346e1a66`. The research artifact `check.py` has SHA-256 `ff4c76b58c70e4d9ac9429cb6bf26d7c19c9b52af2ac29800d30a6bd733a4716`. The research artifact `check-output.txt` has SHA-256 `a15a6049bcb9b93d0d45e40c55e22b131c129729639cd9cd646309fddbfddbd3`. The research artifact `source-excerpts.txt` has SHA-256 `1592f9df19c66ccd7e6ff13d5a28ff7a0675d40a60a612e6e568c2ee5adbbfb3`. The replay evaluates the physical roots, spectral logarithms and grouped finite Helstrom formula. It supplements the ordinary mathematics proof.

## 追加锚（本行以下为增补区）

## 1123. One finite two-flag Petz neighborhood for all retained populations and spectra

**Theorem 1123.1 (The weighted finite gap without relative shift restrictions).** Fix $0<\xi<1/2$. Use the faithful two-flag Schur reference (1119.1), with $e$ in place of $\epsilon$, and the actual product source $\rho=\bigoplus_j\tau_jp$. Write
$$
 q=1-a,\qquad u=v-r,\qquad f=d-r,\qquad
 R^2=t^2+u^2+f^2,\qquad
 S^2=a(t^2+u^2)+qf^2.
$$
Here $p$ has diagonal $(a,q)$, $\tau=(r,1-r)$, and $t\ge0$. Let $\Delta_e$ be the true entropy loss for tracing out the classical flag and let $N_e=\|\rho-Y_e\|_1^2$ for the entire ordinary Petz return. Logarithms are natural. There are $\delta,e_0,c>0$, depending only on $\xi$, such that
$$
 6\Delta_e-N_e\ge cS^2R^2
 \quad\text{if}\quad
 a\in[0,1],\quad r\in[\xi,1-\xi],\quad
 R<\delta,\quad 0<e\le e_0.
\tag{1123.1}
$$
The assertion holds for every retained coherence and reference phase, without bounds on $u/t$ or $f/(\sqrt{a/q}\,t)$. The gap is strictly positive whenever the true loss is positive, including the cases $S=0$. The coefficient six is optimal over these neighborhoods.

*Proof.* We extend the compact-population argument of Theorem 1119.1 using the endpoint estimate of Theorem 1121.1. Throughout, constants are uniform for $r\in[\xi,1-\xi]$. Choose the reference neighborhood small enough that all $v_j,d_j,s_j$ have positive uniform floors. By (1119.3), the loss is affine in $p$ at fixed reference, and the squared residual norm is convex. A fixed-diagonal decomposition into pure states therefore reduces the proof to $\psi=(\sqrt a,\sqrt q)$, with the phase transferred to $W_j$. Put $c_0=\sqrt{aq}$ and $m=\sqrt{r(1-r)}$.

First consider the analytic collapsed extension at $e=0$. Its exact loss is
$$
 \Delta_0=a[-\log(1-t^2)+D(\tau\Vert v)]+qD(\tau\Vert d).
$$
The binary-divergence Taylor expansion, retaining its population weights, gives
$$
 \Delta_0=Q_2+O(RS^2),\qquad
 Q_2=at^2+\frac{au^2+qf^2}{2m^2}.
\tag{1123.2}
$$
There is an equally weighted expansion for the return. Write $x_j,y_j,z_j$ for the $00,11,01$ entries of the collapsed residual. Exactly,
$$
 \begin{aligned}
 x_j&=a(\tau_j-s_j),\\
 y_j&=q(\tau_j-d_j)-a|W_j|^2-2c_0\sqrt{d_j}\,\operatorname{Re}W_j,\\
 z_j&=c_0(\tau_j-\sqrt{s_jd_j})-a\sqrt{s_j}\,\overline W_j.
 \end{aligned}
$$
Their remainders after their joint first Taylor terms in $(t,u,f)$ are bounded, respectively, by constants times
$$
 at^2,\qquad at^2+c_0t|f|,\qquad
 c_0(t^2+u^2+f^2)+atR.
$$
Each is $O(RS)$: the four quantities $at,c_0t,c_0|u|,c_0|f|$ are at most $S$. The leading residuals are $O(S)$. The trace norm is Lipschitz in their entries, so squaring the sum of the two block norms yields
$$
 N_0=4m^2B_2+O(RS^2),\qquad
 B_2=\frac{au^2}{m^2}
       +\left(\frac{\sqrt q f}{m}+2\sqrt a\,t\cos\phi\right)^2
       +4a^2t^2\sin^2\phi.
\tag{1123.3}
$$
This argument also covers a vanishing leading block residual.

For $S>0$ introduce the population-weighted direction coordinates
$$
 T=\frac{\sqrt a\,t}{S},\qquad
 U=\frac{\sqrt a\,u}{S},\qquad
 V=\frac{\sqrt q f}{S}.
$$
Then $T^2+U^2+V^2=1$ and $T\ge0$. Equation (1119.4) gives
$$
 \begin{aligned}
 \frac{6Q_2-4m^2B_2}{S^2}
 ={}&6(1-4m^2)\left(T^2+\frac{U^2+V^2}{2m^2}\right)\\
 &+8m^2\left[\frac{U^2}{m^2}
       +\left(\frac Vm-T\cos\phi\right)^2
       +(3-2a)T^2\sin^2\phi\right].
 \end{aligned}
\tag{1123.4}
$$
All terms are nonnegative, and their simultaneous zeros on this sphere are exactly
$r=1/2$, $U=0$, $\sin\phi=0$, $V=mT\cos\phi$. In particular $T$ cannot vanish there. On the compact complement of fixed small neighborhoods of these two directions, the right side has a positive lower bound, uniformly for the entire closed interval $0\le a\le1$. Equations (1123.2)–(1123.3) consequently give
$6\Delta_0-N_0\ge\gamma S^2$ off these two cones, for some $\gamma>0$ and all sufficiently small $R$.

We next compare the actual finite reference with the collapsed extension, retaining the useful sign at small $a$. Set $L=|\log e|$ and $M_j=(1+e^2)Z_{e,j}$. Write its eigenvalues as $H_j,e^2L_j$, its low projector as $P_j$, and $g_j=H_j-e^2L_j$. For small $e,R$ the gap $g_j$ has a uniform positive floor; $H_j,L_j$ are positive analytic functions of $(e^2,t^2,u,f,r)$. The scalar normalization of $Z$ cancels that of $Q$ in the loss. Thus, with the following unnormalized convention,
$$
 \begin{aligned}
 C&=a-\sum_j\tau_j\langle\psi,P_j\psi\rangle,\\
 D_{\rm reg}&=\sum_j\tau_j\log\tau_j
 -\sum_j\tau_j\langle\psi,
       [ (\log L_j)P_j+(\log H_j)(I-P_j)]\psi\rangle,\\
 \Delta_e&=D_{\rm reg}-2LC,\qquad D_{\rm reg}|_{e=0}=\Delta_0.
 \end{aligned}
\tag{1123.5}
$$
The projector entries satisfy
$$
 (P_j)_{01}=-\frac{e\overline W_j\sqrt{d_j}}{g_j},\qquad
 (P_j)_{11}=e^2t^2\Lambda_j,
$$
where $\Lambda_j$ is positive analytic and bounded above and below uniformly. Indeed $(P_j)_{11}=(H_j-d_j)/g_j$, and the characteristic equation gives
$$
 (H_j-e^2(s_j+|W_j|^2))(H_j-d_j)=e^2|W_j|^2d_j.
$$
The nonvanishing denominators have uniform floors; at $e=0$ the divided value $\Lambda_j$ is $(1-d_j)/d_j$. Also $L_j=s_jd_j/H_j$. Consequently all diagonal regular-log corrections are $O(e^2t^2)$.

The off-diagonal regular-log contribution has the exact factor $ec_0t$. Its remaining coefficient is smooth in $(e^2,t^2,u,f,r,\phi)$ and vanishes at $t=u=f=0$: there $H_j=L_j=\tau_j$, so the regular log factor $\log L_j-\log H_j$ vanishes in each flag separately. Hence
$$
 |D_{\rm reg}-\Delta_0|
 \le C_1[e^2t^2+ec_0t(|u|+|f|+t^2)]
 \le C_2(e^2t^2+etS).
\tag{1123.6}
$$
The cancellation for $C$ is different. Its diagonal part is
$(a-q)\sum_j\tau_j(P_j)_{11}$. Its off-diagonal term to first order in $e$ is exactly (1119.8). To estimate the remaining term, divide $1/g_j(e)-1/g_j(0)$ by $e^2$ and factor out $t$. At $t=u=f=0$ the weighted signed flag slopes sum to zero, since $g_j=(1-e^2)\tau_j$ and the $t$ slope of $W_j\sqrt{d_j}$ is $jm e^{\mathrm i\phi}$. This is a cancellation after summing the two flags. Smooth Taylor expansion therefore gives
$$
 C=(a-q)e^2t^2\Lambda
       -\frac{2ec_0tf\cos\phi}{\sqrt{d(1-d)}}
       +O(e^3c_0t(|u|+|f|+t^2)),
\tag{1123.7}
$$
where $\Lambda=\sum_j\tau_j\Lambda_j$ has positive uniform upper and lower bounds. In particular the absolute value of the displayed linear term is $O(eS^2)$, and the remainder is $O(e^3tS)$.

For the return, (1119.5) is analytic at $e=0$, and at $t=0$ it equals $\operatorname{diag}(\sqrt{v_j},\sqrt{d_j})$ independently of $e$. Analytic division gives $K_j(e)-K_j(0)=O(et)$. Since the collapsed residual norm is $O(S)$, the norm inequality gives
$$
 |N_e-N_0|\le C_3(etS+e^2t^2).
\tag{1123.8}
$$
For $a\ge1/4$ we have $t\le2S$, so (1123.5)–(1123.8) bound the change in the gap by $O(e(1+L)S^2)$. The collapsed margin thus persists off the cones.

For $a\le1/4$, the diagonal term of $C$ is negative with magnitude at least a positive multiple of $e^2t^2$. Combining (1123.5)–(1123.8) with the collapsed margin gives off the cones
$$
 6\Delta_e-N_e\ge
 \gamma S^2+c_1e^2Lt^2
 -C_4[eLS^2+(e+e^3L)tS+e^2t^2].
\tag{1123.9}
$$
Young's inequality bounds the mixed term by $\gamma S^2/4$ plus a constant times $(e+e^3L)^2t^2$. Since $eL\to0$ and
$$
 \frac{(e+e^3L)^2+e^2}{e^2L}\longrightarrow0,
$$
a sufficiently small $e_0$ leaves a positive multiple of $S^2+e^2Lt^2$ in (1123.9). Thus off the cones we have the required bound, since $R<\delta\le1$.

Inside either cone $T$ is bounded below and $|V/T|$ is bounded above and below by positive constants. For $0<a<1$, put $k=\sqrt{a/q}$. The identities
$$
 \frac ut=\frac UT,\qquad \frac f{kt}=\frac VT
$$
show that the cone imposes bounded chart shifts, although no such restriction was imposed on the full neighborhood. At small populations take $h=k$, $s=t$; then $u=\nu s$, $f=\lambda hs$ with bounded $\nu,\lambda$. Here $s\le R\le C_5s$ and $S^2\le C_6h^2s^2$. At large populations take $h=1/k$, $s=t/h$; then $u=\nu hs$, $f=\lambda s$. The lower bound on $|\lambda|$ gives $s\le C_7R$, while $R\le C_8s$ and $S^2\le C_9h^2s^2$. Thus small $R$ ensures the small $s$ required by Theorem 1121.1 in both charts. Its lower bounds, respectively
$$
 c_{10}s^2[h^2(s^2+eL)+e^2L],\qquad
 c_{10}h^2s^2(s^2+eL),
$$
both dominate a positive multiple of $S^2R^2$. Choose fixed small population cutoffs so that these endpoint charts apply. On the remaining compact population interval, Theorem 1119.1 gives the same conclusion because $S^2\le R^2$. Taking the minimum of the finitely many positive thresholds and constants proves (1123.1) whenever $S>0$. Neither endpoint $a=0,1$ has a nonzero-$S$ direction inside these cones: at $a=0$ one has $T=0$, and at $a=1$ one has $V=0$.

For completeness, if $S=0$ and $a=0$, then $f=0$. The same estimates before direction normalization give $6\Delta_e-N_e\ge c_{11}e^2Lt^2$ after reducing $e_0$. This is positive for $t>0$. If $t=0$ the state recovers exactly, even when $u\ne0$. If $S=0$ and $a=1$, then $t=u=0$ and recovery is exact. For $0<a<1$, $S=0$ forces $R=0$, also giving exact recovery. These cases prove strictness at positive loss. The fixed-diagonal pure-state decomposition preserves the lower bound in (1123.1), which depends only on the diagonal, and preserves the asserted strictness.

To check optimality directly, take $a=q=r=1/2$, $u=0$, $f=t/2$, $\phi=0$ and $e=t\downarrow0$. Equations (1123.2)–(1123.3) give $\Delta_0\sim3t^2/4$ and $N_0\sim9t^2/2$. Equations (1123.5)–(1123.8), with $t=O(S)$, change these by $o(t^2)$. These faithful physical states therefore have $N_e/\Delta_e\to6$.

**Corollary 1123.2 (A single true neighborhood for every retained population, coherence and reference ratio).** Fix $0<\xi<1/2$. There is one $\delta_\xi>0$ such that, in the physical experiment of Theorem 1123.1,
$$
 N_e\le6\Delta_e
 \quad\text{for every}\quad
 a\in[0,1],\quad r\in[\xi,1-\xi],\quad
 0<e\le1,\quad R<\delta_\xi,
\tag{1123.10}
$$
with every allowed retained coherence and every reference phase. The inequality is strict if $\Delta_e>0$, and six is optimal. More precisely, for each fixed $e_1>0$ there are $\delta_{\xi,e_1},\kappa_{\xi,e_1}>0$ such that throughout $e\in[e_1,1]$ and $R<\delta_{\xi,e_1}$ one has
$N_e\le(6-\kappa_{\xi,e_1})\Delta_e$, uniformly up to both retained-population endpoints. For small $e$, the stronger weighted conclusion (1123.1) holds.

*Proof.* Theorem 1123.1 supplies the interval near $e=0$. We prove the stated uniform strict coefficient on an arbitrary compact reference-ratio interval $[e_1,1]$, using the relative remainder of §1120.1. It is enough initially to treat pure retained states, and all constants below are independent of their unit vector $\psi=(\sqrt a,\sqrt q)$, including $a=0,1$.

Use $Q_0=\operatorname{diag}(e^2,1)$. The actual reference, without an auxiliary displacement parameter, has the exact representation
$$
 M_+=rQ_0+mA,\qquad M_-=(1-r)Q_0-mA,
$$
where
$$
 A=\frac1m
 \begin{pmatrix}
 e^2[u+t^2(1-2r-u-f)]&et\sqrt{d(1-d)}\,e^{-\mathrm i\phi}\\
 et\sqrt{d(1-d)}\,e^{\mathrm i\phi}&f
 \end{pmatrix},\qquad \|A\|\le C_{\xi}R.
\tag{1123.11}
$$
Write $A_{00}=e^2\widetilde U$, $A_{11}=\widetilde V$ and $A_{10}=e(z+\mathrm iw)$. Set $X=\sqrt a\,\widetilde U$, $Y=\sqrt q\,\widetilde V$. For this actual increment define $F$ by the log-resolvent integral in §1120 and $B$ by (1120.2). Thus (1120.1)–(1120.4) are identities and inequalities for the quadratic forms of this very increment; its first return error is $2m\sqrt B$.

We first show that $B\le(6-\eta)F$ uniformly on $[e_1,1]$ for some $\eta>0$. On any compact subinterval below one, (1120.3)–(1120.4) give
$$
 6F-B\ge c_{12}(X^2+Y^2+z^2+w^2).
$$
Indeed $aK_a+qK_q\ge\min(K_a,K_q)>0$, and the two completed-square shifts have bounded coefficients. Equation (1120.1) also bounds $F$ above by a constant times this displayed squared norm. Both constants are uniform for $a\in[0,1]$.

Near $e=1$, use the shifted coordinates and $H_0$ from §1120.1. The real quadratic ratio has the upper bound (1120.5). Put $b=1-e$. Its denominator and numerator have the expansions
$$
 \begin{aligned}
 H_0&=b^2/9+O(b^3),\\
 4q e^2(\ell-\alpha)^2+4a(\ell-\beta/e)^2
       &=b^2/36+O(b^3).
 \end{aligned}
$$
The remainders are uniform for the closed population interval: both expressions are affine in $a$, and the endpoint expansions have the displayed same leading coefficients. Consequently the real ratio tends uniformly to $9/4$, while the imaginary ratio tends uniformly to two. We obtain $B\le3F$ in a fixed neighborhood of balance for every $a\in[0,1]$. At $e=1$ the identity $B=2F$ includes the degenerate directions. Combining the two spectral ranges proves the required fixed margin $\eta>0$.

We give the uniformity details for passing to the true finite loss and return, since an absolute cubic error would not suffice when their quadratic form degenerates. Put $A_+=(m/r)A$, $A_-=-(m/(1-r))A$ and $R_s=(Q_0+sI)^{-1}$. The exact log-resolvent identity and the cancellation $\sum_j\tau_jA_j=0$ give
$$
 \begin{aligned}
 \Delta_e&=\sum_j\tau_j\int_0^\infty
 \langle\psi,R_sA_j(Q_0+A_j+sI)^{-1}A_jR_s\psi\rangle\,ds,\\
 \Delta_e&\ge(1-C_{13}\|A\|)F.
 \end{aligned}
\tag{1123.12}
$$
Here the middle resolvent dominates $(1-C_{13}\|A\|)R_s$ uniformly in $s$, because $Q_0\ge e_1^2I$ and the flag probabilities have fixed floors. The outer factors remain unchanged. No population floor enters this multiplicative estimate.

The root estimate of §1120.1 has the same uniformity. To see all relevant constants, put $x=e^2$, $r_0=(x+s)^{-1}$, $r_1=(1+s)^{-1}$, $P_0=\operatorname{diag}(1,0)$, and
$$
 D_1=A\psi,\qquad D_2=(1-x)AP_0\psi.
$$
Then $AR_s\psi=r_1(D_1+r_0D_2)$. On $s\in[0,1]$, the scalar Gram matrix of the functions $1,(x+s)^{-1}$ is positive definite for every $x\in[e_1^2,1]$ and has a uniform positive smallest eigenvalue by compactness. The resolvent integral consequently gives
$$
 F\ge c_{14}(\|D_1\|^2+\|D_2\|^2).
$$
Also
$$
 AR_sQ_0^{-1/2}\psi
 =r_1D_1+\frac{x^{-1/2}r_0-r_1}{1-x}D_2.
$$
The divided difference extends at $x=1$ and is bounded by $C_{15}/(1+s)$ on the whole compact $x$ interval, by the mean-value theorem. Thus the last vector is bounded by $C_{16}\sqrt F/(1+s)$. The linear root integral has integrand $\pi^{-1}s^{1/2}R_sA_jR_s$, and its exact remainder has integrand
$$
 -\pi^{-1}s^{1/2}(Q_0+A_j+sI)^{-1}A_jR_sA_jR_s.
$$
Acting on $Q_0^{-1/2}\psi$, these integrals are respectively $O(\sqrt F)$ and $O(\|A\|\sqrt F)$, uniformly in $\psi$. In the returned outer products the additional quadratic terms are $O(F)$, hence $O(\|A\|\sqrt F)$ because $F\le C_{17}\|A\|^2$. Keeping the two flag weights yields
$$
 \|\rho-Y_e\|_1\le2m\sqrt B+C_{18}\|A\|\sqrt F.
\tag{1123.13}
$$
This argument remains valid at $a=0,1$ and when $F=0$.

Since $2m\le1$, (1123.12)–(1123.13) imply, for sufficiently small $\|A\|$,
$$
 N_e\le(\sqrt{6-\eta}+C_{18}\|A\|)^2F
       \le(6-\kappa_{\xi,e_1})\Delta_e
$$
with some fixed $\kappa_{\xi,e_1}>0$. If $F=0$, (1123.13) gives zero residual directly. Equation (1123.11) turns the smallness condition into one bound on $R$, independent of $a,e,\phi$ on the stated ranges. At fixed diagonal, affinity of the loss and convexity of the squared residual extend the same strict coefficient to mixed retained states.

Choose $e_1$ below the threshold of Theorem 1123.1 and take the minimum of its radius and the compact-spectrum radius just proved. This is the single $\delta_\xi$ in (1123.10). Strictness follows from Theorem 1123.1 on the small-spectrum range and from the fixed coefficient gap on the compact range. The faithful sequence at the end of its proof proves optimality of six here as well.

This section extends the population range of Theorem 1119.1 and Corollary 1120.2. The proof is derived from those results and the endpoint chart theorem supplied as §1121. It concerns true finite entropy losses and entire ordinary Petz returns for product sources with two classical flags. It retains a fixed environmental floor and a small reference-displacement radius. Large displacements, environmental population escape, correlated sources and the general unrestricted $C(2)$ problem are not covered. No external literature-priority claim or formal verification is asserted.

The ordinary research proof `unrestricted-local-shifts.txt` has SHA-256 `91298d73bf24c2069fac38950a9f26436cb92964c0ef3ccd384f7221af2f07e6`. The supplementary direct evaluation of the genuine finite loss and trace norm covers 30 disparate-ratio and balanced-reference samples. Its output `unrestricted-finite-samples.txt` has SHA-256 `093c59e679b0e239e1909afd56ece12a03647a9909a1f095394753d6d5a548c6`.

## 追加锚（本行以下为增补区）

## 1124. Quantitative stability and the sharp loss power at the ordinary Petz coefficient six

This append uses Theory XV §§980 and 982 and Theory XX Theorem 1118.1 at shared source revision `a231c6f0ff7f54363a0f94f5fc653dd47f669be3`. Theorem 980.1 already proves the global finite product-source coefficient six, including finite-loss supported singular data. Equations (982.14)–(982.26) already prove qualitative spectral matching, amplitude matching and vanishing loss along a near-six sequence. Those rows precede the paired-marginal obstruction and use only the actual retained marginal. Here we quantify their matching estimates, obtain a nonlinear finite-loss deficit, and prove optimality of its loss power. No prior theorem is rederived or reclassified.

Use ordinary traces, natural logarithms and the unhalved trace norm. Let $H=\mathbb C^2$, let $E$ be any finite-dimensional environment, and let $Q>0$ be a retained density. Let $Z\succeq0$ be a joint density with $\operatorname{Tr}_E Z=Q$, and let $p,\tau$ be retained and environmental densities. Put

$$
\begin{gathered}
\rho=p\otimes\tau,\qquad
Y=\sqrt Z\,(Q^{-1/2}pQ^{-1/2}\otimes I_E)\sqrt Z,\\
\Delta=D(\rho\Vert Z)-D(p\Vert Q)<\infty,\qquad
A=\|\rho-Y\|_1,\qquad
\delta=6-\frac{A^2}{\Delta}\quad(\Delta>0),\\
q_L=\lambda_{\min}(Q),\qquad q_H=\lambda_{\max}(Q),\qquad
 e=\sqrt{q_L/q_H},\\
\gamma(Q)=\frac{2e\log(1/e)}{1-e^2},\qquad \gamma(Q)=1\text{ if }e=1.
\end{gathered}
\tag{1124.1}
$$

In particular $\delta\ge0$ by Theorem 980.1. The source environment $\tau$ is free; it need not equal $\operatorname{Tr}_H Z$.

**Theorem 1124.1 (Dimension-independent quantitative near-six stability).** There are absolute constants $C>0$ and $\delta_0>0$ such that every instance in (1124.1) with $\Delta>0$ and $\delta\le\delta_0$ satisfies

$$
\Delta\le C\delta,\qquad
\gamma(Q)\le12\delta,\qquad
1-\lambda_{\max}(p)\le3\delta.
\tag{1124.2}
$$

These three scalar estimates include singular $Z$ and $\tau$ under the stated finite-loss support convention. Initially suppose $Z>0$ and $\tau>0$, allowing singular $p$. Define unit Hilbert–Schmidt amplitudes

$$
B=Q\otimes\tau,\qquad X=\sqrt\rho,\qquad
U=X,\qquad V=\sqrt Z\,B^{-1/2}X,
\qquad UU^\dagger=\rho,\quad VV^\dagger=Y.
\tag{1124.3}
$$

Let $E_\lambda$ and $F_t$ be the spectral projections of the actual $Z$ and $\tau$, respectively, indexed by distinct eigenvalues. The physical spectral entropy debit is

$$
\begin{aligned}
d_{\lambda,t}
&=\int_0^\infty
 \big\|E_\lambda(Z-B)(B+sI)^{-1}X(I_H\otimes F_t)\big\|_2^2
 \frac{ds}{\lambda+s},\\
d_{\lambda,t}&\ge0,\qquad \sum_{\lambda,t}d_{\lambda,t}=\Delta.
\end{aligned}
\tag{1124.4}
$$

Then

$$
\frac1\Delta\sum_{\lambda,t}d_{\lambda,t}
 \min\left\{\left(\frac{\lambda}{tq_H}-1\right)^2,1\right\}
\le C\delta.
\tag{1124.5}
$$

Choose one Hermitian unitary trace sign $T$ for $Y-\rho$, with either sign on its kernel. The probability distribution obtained from the source amplitude by this same physical sign is

$$
\mu_{\lambda,t}^{T}
=\big\|E_\lambda T X(I_H\otimes F_t)\big\|_2^2,
\qquad \sum_{\lambda,t}\mu_{\lambda,t}^{T}=1.
$$

It obeys the same matching rate:

$$
\sum_{\lambda,t}\mu_{\lambda,t}^{T}
 \min\left\{\left(\frac{\lambda}{tq_H}-1\right)^2,1\right\}
\le C\delta,
\qquad \|V-U\|_2^2\le C\delta.
\tag{1124.6}
$$

The root fidelity $F(\rho,Y)=\|\sqrt\rho\sqrt Y\|_1$ therefore satisfies $F(\rho,Y)\ge1-C\delta$. For every positive integer $N$, the optimal physical testing separation satisfies

$$
\operatorname{TV}_N
:=\frac12\|\rho^{\otimes N}-Y^{\otimes N}\|_1
\le\sqrt{1-F(\rho,Y)^{2N}}.
\tag{1124.7}
$$

The spectral statements (1124.4)–(1124.6) are asserted for faithful $Z,\tau$; their measures are those of the actual matrices, with all degeneracies retained.

*Proof.* We use the finite row identities of (980.3)–(980.8) and (982.9)–(982.18), with their joint reference renamed $Z$ and their product reference renamed $B$. Choose an eigenbasis $\psi_\alpha$ of $p$, an eigenbasis $|l\rangle$ of $\tau$, and an eigenbasis $v_y$ of $Z$, keeping full orthonormal bases in repeated eigenspaces. Express the columns of (1124.3) in the right basis $\psi_\alpha\otimes|l\rangle$. They are exactly

$$
U_{\alpha,l}=\sqrt{p_\alpha\tau_l}\,\psi_\alpha\otimes|l\rangle,
\qquad
V_{\alpha,l}=\sqrt{p_\alpha}\sqrt Z
 (Q^{-1/2}\psi_\alpha\otimes|l\rangle).
$$

Their norms are one by the actual retained marginal. For $i=(y,\alpha,l)$ write

$$
z_i=\frac{\lambda_y}{\tau_lq_H},\qquad
\xi_i=(TU)_i,\qquad \zeta_i=(TV)_i,\qquad w_i=|\xi_i|^2.
$$

Let $G_i$ be the exact two-pole Gram in (982.10), let $\boldsymbol1=(1,1)^{\mathsf T}$, and let $k_i=\boldsymbol1^{\mathsf T}G_i^{-1}\boldsymbol1$. Thus $0<k_i\le2$. Let $\boldsymbol c_i$ be the two actual amplitude-error coordinates in (982.11), including their factor $\sqrt{p_\alpha\tau_l}$, and put $\mathcal E_i=\boldsymbol c_i^\dagger G_i\boldsymbol c_i$. In particular $\sum_i\mathcal E_i=\Delta$.

To identify the spectral debit without auxiliary spectral measures, the positive remainder (980.4) reads here

$$
\Delta=\int_0^\infty\operatorname{Tr}
 \rho(B+sI)^{-1}(Z-B)(Z+sI)^{-1}(Z-B)(B+sI)^{-1}\,ds.
\tag{1124.8}
$$

This is the genuine loss: the integrated linear logarithmic term vanishes by $\operatorname{Tr}_E(Z-B)=0$, as established in (980.4). Resolve its middle resolvent into the $E_\lambda$ and split the source columns using the $F_t$. Orthogonality and the Hilbert–Schmidt trace identity give exactly (1124.4). In individual physical rows this says

$$
\mathcal E_{y,\alpha,l}
=p_\alpha\tau_l\int_0^\infty
 \left|\left\langle v_y,(Z-B)(B+sI)^{-1}
 (\psi_\alpha\otimes|l\rangle)\right\rangle\right|^2
 \frac{ds}{\lambda_y+s},
\qquad
d_{\lambda,t}=\sum_{\substack{y:\lambda_y=\lambda\\l:\tau_l=t}}\sum_\alpha
 \mathcal E_{y,\alpha,l}.
\tag{1124.9}
$$

The equality to the Gram energy is precisely the finite row identity (980.5)–(980.6). Thus there is no choice of a surrogate debit or a rowwise trace sign.

Take $\delta_0<2/67$, reducing it further below when necessary. Equation (982.18) implies $\gamma\le12\delta$; it also excludes the coincident retained spectrum in this regime. Set $j(k)=k/(3-k)$ and use the tangent deficit $d(z)$ of (982.14). In explicit notation,

$$
\begin{gathered}
I(r)=\int_0^\infty\frac{r^2}{(s+r)^2(1+s)}\,ds,
\qquad
\Phi(z)=\frac12+\frac{3/2}{1+4I(z^{-1/2})},\\
d(z)=\begin{cases}
8/9+z/9-\Phi(z),&z\ge1/9,\\
1/72+z/9,&0<z<1/9.
\end{cases}
\end{gathered}
\tag{1124.10}
$$

From (982.12) and (982.17), since $A^2/\Delta=6-\delta$, we have

$$
\begin{gathered}
6-\delta\le D_T:=\sum_i k_i|\xi_i+\zeta_i|^2
\le L_\gamma\le6,\\
\sum_i d(z_i)w_i\le\delta/3,\qquad
S_Y:=\sum_i(3-k_i)|\zeta_i-j(k_i)\xi_i|^2\le\delta,\\
1-M\le3q_H\delta,\qquad
M=\operatorname{Tr}[ZT(p\otimes I_E)T]\le\lambda_{\max}(p).
\end{gathered}
\tag{1124.11}
$$

The last inequality uses $T(p\otimes I_E)T\preceq\lambda_{\max}(p)I$ and $\operatorname{Tr}Z=1$. It proves the last estimate in (1124.2). None of these inequalities uses the environment marginal of $Z$.

The strict continuous negativity of $\Phi''$ proved in (982.14), with $\Phi(1)=1$ and $\Phi'(1)=1/9$, gives an absolute positive lower bound for $d(z)/(z-1)^2$ on $[1/2,2]$, including its limit at one. The positive infima away from one in the same prior row control the complement, including zero and infinity. Consequently (1124.11) gives

$$
f(z):=\min\{(z-1)^2,1\},\qquad
\sum_i f(z_i)w_i\le C_1\delta.
\tag{1124.12}
$$

We now quantify the local Gram convergence used qualitatively in (982.20). For $z\in[1/2,2]$ put $\kappa=\sqrt z$ and normalize the two root input eigenvalues by $\sqrt{\tau_lq_H}$, so that they become $e,1$. Changing variables in the integrals of (982.10) gives the same exact Gram as

$$
\begin{gathered}
G=\begin{pmatrix}1+j_{ee}&\gamma+j_{e1}\\
\gamma+j_{e1}&1+j_{11}\end{pmatrix},\qquad
j_{ab}=2ab\int_0^\infty
 \frac{ds}{(\kappa+s)(a+s)(b+s)},\quad a,b\in\{e,1\},\\
J(\kappa):=j_{11}
=\frac{2(\kappa-1-\log\kappa)}{(\kappa-1)^2},
\qquad J(1)=1.
\end{gathered}
\tag{1124.13}
$$

Indeed the substitution $s=\kappa w$ turns these entries into the $2I$ and $2J$ entries in (982.10). Uniformly for $\kappa\in[1/\sqrt2,\sqrt2]$,

$$
0\le j_{ee}\le\frac{2e}{\kappa},\qquad
0\le j_{e1}\le2\sqrt2\,e\log(1+1/e)+e\le C_2\gamma.
\tag{1124.14}
$$

The first bound follows by replacing $\kappa+s$ by $\kappa$ and integrating $(e+s)^{-2}$. For the second, split the integral at one: on $[0,1]$ use $(\kappa+s)^{-1}\le\sqrt2$ and $(1+s)^{-1}\le1$; on $[1,\infty)$ bound its three denominator factors below by $s$. Finally $e\le\gamma$, as in (980.17), and $e\log(1+1/e)\le e\log(1/e)+e^2\le\gamma/2+e^2$.

It follows that

$$
G_0(z)=\operatorname{diag}(1,1+J(\sqrt z)),\qquad
\|G-G_0(z)\|\le C_3\gamma.
$$

Both inverse norms are uniformly bounded: $G\succeq(1-\gamma)I$ by (982.10), and $G_0\succeq I$. The inverse identity therefore gives $\|G^{-1}-G_0^{-1}\|\le C_4\gamma$. The leverage of $G_0$ is $1+(1+J(\sqrt z))^{-1}$, a smooth function equal to $3/2$ at $z=1$. Since $j(3/2)=1$ and $j$ has bounded derivative on $[0,2]$, we obtain

$$
|j(k_i)-1|\le C_5(|z_i-1|+\gamma)
\quad\text{when }z_i\in[1/2,2].
$$

Globally $|j(k_i)-1|\le1$. On the complement of $[1/2,2]$, $f(z)\ge1/4$. Thus (1124.12) and $\gamma\le12\delta$ imply

$$
\sum_i|j(k_i)-1|^2w_i\le C_6(\delta+\gamma^2)\le C_7\delta.
$$

Use $3-k_i\ge1$ in (1124.11) and the squared triangle inequality to conclude

$$
\|TV-TU\|_2^2
\le2S_Y+2\sum_i|j(k_i)-1|^2w_i\le C_8\delta.
\tag{1124.15}
$$

Unitarity of $T$ proves the amplitude estimate in (1124.6). Factoring $VV^\dagger-UU^\dagger$ and using the unit amplitude norms gives $A^2\le4\|V-U\|_2^2\le4C_8\delta$. Reducing $\delta_0$ below one gives $A^2/\Delta\ge5$, hence $\Delta\le(4C_8/5)\delta$. This proves the faithful version of (1124.2). Grouping $w_i$ at repeated $(\lambda,t)$ gives exactly $\mu_{\lambda,t}^T$ and proves its assertion in (1124.6).

It remains to transfer concentration from these source weights to the actual debit. Put

$$
b_i=k_i|\xi_i+\zeta_i|^2,\qquad
P_i=\mathcal E_i/\Delta,\qquad R_i=b_i/D_T.
$$

Both $P$ and $R$ are probability laws on the same physical rows. The exact row comparison from (982.11)–(982.12), before its final Cauchy–Schwarz step, gives

$$
A\le\sum_i\sqrt{\mathcal E_i b_i}\le\sqrt{\Delta D_T}.
$$

Since $6-\delta\le D_T\le6$, their squared Hellinger distance obeys

$$
\begin{aligned}
\sum_i(\sqrt{P_i}-\sqrt{R_i})^2
&=2\left(1-\sum_i\sqrt{P_iR_i}\right)\\
&\le2\left(1-\frac{A}{\sqrt{\Delta D_T}}\right)
\le2\left(1-\sqrt{1-\delta/6}\right)\le C_9\delta.
\end{aligned}
\tag{1124.16}
$$

Writing $\xi_i+\zeta_i=2\xi_i+(\zeta_i-\xi_i)$ and using $k_i\le2$, (1124.12) and (1124.15) give

$$
\sum_i f(z_i)R_i
\le\frac{16\sum_i f(z_i)w_i+4\sum_i|\zeta_i-\xi_i|^2}{D_T}
\le C_{10}\delta.
$$

The pointwise inequality $P_i\le2R_i+2(\sqrt{P_i}-\sqrt{R_i})^2$, together with $0\le f\le1$ and (1124.16), now yields $\sum_i f(z_i)\mathcal E_i/\Delta\le C_{11}\delta$. Grouping as in (1124.9) proves precisely (1124.5). The proof never identifies the source, dual and entropy-debit probability laws with each other.

Finally, vectorize the same unit amplitudes $U,V$ into purifications of $\rho,Y$. Their real overlap is

$$
\operatorname{Re}\operatorname{Tr}U^\dagger V
=1-\tfrac12\|V-U\|_2^2\ge1-C\delta.
$$

Root fidelity is at least the modulus of this overlap. Its multiplicativity and the pure-state trace-distance bound followed by partial trace give (1124.7). These are the same purifications used to control amplitude matching.

For the scalar support extension, put $\sigma=\operatorname{Tr}_H Z$ and work on $H\otimes\operatorname{supp}\sigma$. Finite loss implies $\operatorname{supp}\tau\subseteq\operatorname{supp}\sigma$. Use exactly (980.18):

$$
\tau_\varepsilon=(1-\varepsilon)\tau+\varepsilon\sigma,
\qquad
Z_\varepsilon=(1-\varepsilon)Z+\varepsilon(Q\otimes\sigma),
\qquad \rho_\varepsilon=p\otimes\tau_\varepsilon.
$$

These data are faithful in the required two factors, keep $p,Q$ fixed, and have $A_\varepsilon\to A$ and $\Delta_\varepsilon\to\Delta$ by the argument already proved after (980.18). Hence $\delta_\varepsilon\to\delta$ when $\Delta>0$. Choose the final $\delta_0$ strictly below the faithful threshold, so the approximants eventually satisfy that threshold even if $\delta=\delta_0$. Passing to the limit proves all three scalar estimates (1124.2). This step makes no assertion about convergence of a chosen singular spectral-debit resolution. $\square$

**Corollary 1124.2 (Finite nonlinear deficit and optimal loss power).** There is an absolute $c>0$ such that throughout the entire product-source class (1124.1), including finite-loss supported singular states and zero loss,

$$
A^2\le\bigl[6-c\min\{\Delta,1\}\bigr]\Delta.
\tag{1124.17}
$$

The first power of $\Delta$ inside the coefficient deficit is optimal: for every $0\le\alpha<1$, no positive universal constant can replace $c\min\{\Delta,1\}$ by $c_\alpha\min\{\Delta^\alpha,1\}$ at positive loss. Equivalently the quadratic small-loss order of $6\Delta-A^2$ cannot be replaced by any smaller power of $\Delta$ with a positive universal lower constant.

*Proof.* If $0\le\delta\le\delta_0$, Theorem 1124.1 gives $\delta\ge\Delta/C\ge C^{-1}\min\{\Delta,1\}$. If $\delta>\delta_0$, then $\delta\ge\delta_0\min\{\Delta,1\}$. Choose $c\le\min\{C^{-1},\delta_0\}$. At $\Delta=0$, Theorem 980.1 gives $A=0$.

For sharpness use the tuned $k=1$ family of Theorem 1118.1: $b=b_*=-61/144$, $J=z=\phi=\eta=0$, and the faithful reference parameter $\epsilon=t^8$. The true finite loss and unhalved squared error satisfy

$$
\Delta=\frac34t^2+o(t^2),\qquad
6\Delta-A^2=\frac{1267}{576}t^4+o(t^4).
\tag{1124.18}
$$

Here $p$ is pure, which is allowed. If a faithful source is desired with the same coefficient, replace the parameter $\eta=0$ in (1118.1) by any positive $\eta(t)\to0$. The uniform expansion in Theorem 1118.1 preserves (1124.18), and $p$ is then faithful for every $t>0$. Both $Z$ and $\tau$ remain faithful as well. Thus along actual finite faithful data

$$
\frac{\delta}{\Delta}
=\frac{6\Delta-A^2}{\Delta^2}
\longrightarrow\frac{1267}{324}>0.
$$

For $\alpha<1$ this implies $\delta/\Delta^\alpha\to0$, ruling out the proposed stronger power. $\square$

**Corollary 1124.3 (Sharp environment mismatch near coefficient six).** In the finite product-source setting of Theorem 1124.1, let
$$
 \sigma=\operatorname{Tr}_H Z,\qquad
 d_E=\|\sqrt\sigma-\sqrt\tau\|_2,
 \qquad \delta=6-\frac{\|\rho-Y\|_1^2}{\Delta},\quad \Delta>0.
$$
Here $\|\cdot\|_2$ is the ordinary Hilbert–Schmidt norm, $\rho=p\otimes\tau$, $\operatorname{Tr}_E Z=Q>0$, and $Y$ is the entire ordinary Petz return. There are absolute constants $C>0$ and $\delta_*>0$, independent of dimension, ranks and spectral floors, such that
$$
 \frac{d_E}{\sqrt\Delta}\ge\frac1{\sqrt6}-C\sqrt\delta
 \qquad(0\le\delta\le\delta_*).
$$
The assertion includes faithful data and all finite-loss supported singular $Z,\tau,p$. The coefficient $1/\sqrt6$ is optimal: the actual finite two-flag low-chart family of Proposition 1121.2 and Theorem 1122.1 has $\delta\to0$ and $d_E/\sqrt\Delta\to1/\sqrt6$. It can also be approached with faithful source states.

*Proof.* First assume $Z,\tau>0$, allowing singular $p$. Use the physical columns $U,V$, the single Hermitian unitary trace sign $T$ of $Y-\rho$, and the exact row Grams $G_i$ from Theory XV (982.9)–(982.12), with its joint reference $B$ renamed $Z$. Write
$$
 h=\sqrt\Delta,\quad C=V-U=C_L+C_H,\quad W=U+V,
 \quad z_i=\frac{\lambda_y}{\tau_lq_H},\quad
 \xi_i=(TU)_i,\quad w_i=|\xi_i|^2,
 \quad \boldsymbol c_i=((C_L)_i,(C_H)_i)^{\mathsf T}.
$$
The letter $C$ in $C_L+C_H$ denotes the amplitude difference; constants in estimates below are absolute. The quantitative estimates in the proof of Theorem 1124.1, obtained before imposing any environment-marginal equality, give
$$
 \gamma\le12\delta,\qquad e:=\sqrt{q_L/q_H}\le\gamma,\qquad
 \sum_i d(z_i)w_i\le\delta/3,\qquad
 \|TV-TU\|_2^2\le C\delta,\qquad
 6-\delta\le D_T\le6.
$$
Here $d$ is precisely the nonnegative tangent deficit (982.14), and $D_T$ is (982.12).

We first quantify the physical amplitude conclusions (982.21)–(982.26). The energy vector $(G_i^{1/2}\boldsymbol c_i)_i$ has norm $h$, the dual vector $(G_i^{-1/2}\boldsymbol1(TW)_i)_i$ has norm $\sqrt{D_T}$, and their real scalar product is $\|Y-\rho\|_1$. Their normalized squared distance is consequently at most
$$
 2\left[1-\sqrt{1-\delta/6}\right]\le C\delta.
$$
Since $G_i\succeq(1-\gamma)I$, this proves the quantitative form of (982.21):
$$
 \sum_i\left\|\frac{\boldsymbol c_i}{h}
       -\frac{G_i^{-1}\boldsymbol1(TW)_i}{\sqrt{D_T}}\right\|^2
 \le C\delta.
$$
Put $v_0=(1,1/2)^{\mathsf T}$. The local Gram estimate used in Theorem 1124.1 gives
$$
 \|G_i^{-1}\boldsymbol1-v_0\|
 \le C(|z_i-1|+\gamma)\quad\text{on }[1/2,2].
$$
Indeed there $G_i$ differs by $O(\gamma)$ from
$\operatorname{diag}(1,1+2I(z_i^{-1/2}))$, whose inverse applied to $\boldsymbol1$ is smooth in $z_i$ and equals $v_0$ at one. Globally $\|G_i^{-1}\boldsymbol1\|\le\sqrt2/(1-\gamma)$. The quadratic lower bound for $d(z)$ near one and its positive floor outside $[1/2,2]$, both from (982.14), therefore imply
$$
 \sum_i\|(G_i^{-1}\boldsymbol1-v_0)\xi_i\|^2\le C\delta.
$$
Combining these estimates with $TW=2TU+O_{\|\cdot\|_2}(\sqrt\delta)$ and $D_T=6+O(\delta)$ yields the quantitative form of (982.22):
$$
 \left\|\frac{C_L}{h}-\frac2{\sqrt6}TU\right\|_2
 +\left\|\frac{C_H}{h}-\frac1{\sqrt6}TU\right\|_2
 \le C\sqrt\delta.
$$

For localization, let $F$ have the columns
$F_{\alpha,l}=\sqrt{p_\alpha}\psi_\alpha\otimes|l\rangle$.
Equation (982.23) is the exact physical identity
$$
 \left(\frac{\sqrt Z\,TF}{\sqrt{q_H}}\right)_i
   =\sqrt{z_i}\,\xi_i,\qquad FF^*=p\otimes I_E\preceq I.
$$
The scalar estimate $(\sqrt z-1)^2\le C d(z)$ holds for every $z>0$: near one use the strictly positive quadratic tangent deficit in (982.14), at zero use its positive floor, and at infinity use $d(z)/z\to1/9$. Thus the quantitative version of (982.24) is
$$
 \left\|\frac{\sqrt Z\,TF}{\sqrt{q_H}}-TU\right\|_2^2
 =\sum_i(\sqrt{z_i}-1)^2w_i\le C\delta.
$$
The retained-marginal estimate (982.25) remains exact:
$$
 \left\|\Pi_L\frac{\sqrt Z\,TF}{\sqrt{q_H}}\right\|_2^2
 \le\frac{\operatorname{Tr}(\Pi_L Z)}{q_H}=e^2.
$$
Consequently $\|\Pi_L TU\|_2\le C\sqrt\delta$. With the four physical block norms named as in (982.26)–(982.27), we obtain
$$
 \begin{gathered}
 x_0=\|\Pi_L C_L\|_2,\quad y_0=\|\Pi_H C_L\|_2,\quad
 z_0=\|\Pi_L C_H\|_2,\quad w_0=\|\Pi_H C_H\|_2,\\
 x_0/h,\ z_0/h=O(\sqrt\delta),\qquad
 y_0/h=2/\sqrt6+O(\sqrt\delta),\qquad
 w_0/h=1/\sqrt6+O(\sqrt\delta).
 \end{gathered}
$$
All these estimates use the actual source columns and the same $T$.

We now apply the deterministic block estimate to the actual reference environment. Write
$$
 \sqrt Z=\begin{pmatrix}S&K\\K^*&L\end{pmatrix},\qquad k_0=\|K\|_2.
$$
The identity corresponding to (982.5) is
$$
 S^2+KK^*+K^*K+L^2=\sigma,
$$
with $\sigma=\operatorname{Tr}_H Z$. Set
$E_\sigma=S-\sqrt{q_L}\sqrt\sigma$ and
$F_\sigma=L-\sqrt{q_H}\sqrt\sigma$.
The inverse Sylvester argument (982.5)–(982.7), applied with this $\sigma$, gives
$$
 \|F_\sigma\|_2\le(1+2e)\|E_\sigma\|_2+\sqrt2\,k_0.
$$
Define instead $E_\tau=S-\sqrt{q_L}\sqrt\tau$ and
$F_\tau=L-\sqrt{q_H}\sqrt\tau$. Two triangle inequalities give
$$
 \|F_\tau\|_2\le(1+2e)\|E_\tau\|_2+\sqrt2\,k_0
  +\big[\sqrt{q_H}+(1+2e)\sqrt{q_L}\big]d_E.
$$
This step uses no commutation of the environmental matrices and no spectral-floor bound.

Put $a_p=\sqrt{\operatorname{Tr}(p\Pi_L)/q_L}$ and
$b_p=\sqrt{\operatorname{Tr}(p\Pi_H)/q_H}$. The actual source-column identities (982.27) read here
$$
 x_0=a_p\|E_\tau\|_2,\qquad y_0=a_pk_0,\qquad
 z_0=b_pk_0,\qquad w_0=b_p\|F_\tau\|_2.
$$
Multiplying the preceding block inequality by $a_pb_pk_0$, exactly as in (982.28), gives without any division by a possibly zero factor
$$
 y_0w_0\le(1+2e)x_0z_0+\sqrt2\,y_0z_0
 +y_0b_p\big[\sqrt{q_H}+(1+2e)\sqrt{q_L}\big]d_E.
$$
For sufficiently small $\delta$, $y_0/h$ is bounded below by a positive absolute constant. Moreover
$$
 b_p\big[\sqrt{q_H}+(1+2e)\sqrt{q_L}\big]
 =\sqrt{\operatorname{Tr}(p\Pi_H)}[1+(1+2e)e]
 \le1+O(\delta).
$$
Divide by $y_0h$ and use the four block estimates. It follows that
$$
 \frac1{\sqrt6}-C\sqrt\delta
 \le\frac{w_0}{h}-\sqrt2\frac{z_0}{h}
       -(1+2e)\frac{x_0z_0}{y_0h}
 \le[1+O(\delta)]\frac{d_E}{h}.
$$
After adjusting the absolute constant this is the asserted lower bound.

For supported singular data, finite loss implies
$\operatorname{supp}\tau\subseteq\operatorname{supp}\sigma$.
Restrict the environment to $\operatorname{supp}\sigma$ and use exactly (980.18):
$$
 \tau_\varepsilon=(1-\varepsilon)\tau+\varepsilon\sigma,
 \qquad
 Z_\varepsilon=(1-\varepsilon)Z+\varepsilon(Q\otimes\sigma).
$$
These are faithful on the restricted spaces, their actual reference marginals remain $Q,\sigma$, and their genuine losses tend to $\Delta>0$ by the convexity and lower-semicontinuity argument following (980.18). Their ordinary returns and sources converge, so $\delta_\varepsilon\to\delta$ and
$\|\sqrt\sigma-\sqrt{\tau_\varepsilon}\|_2\to d_E$.
Prove the faithful estimate on a slightly larger deficit interval and choose $\delta_*$ inside it. Passing to the limit then proves the same bound at every stated singular instance, including the endpoint of the chosen interval.

Finally take the actual low chart in (1122.1)–(1122.2):
$$
 k=h_1,\quad t=s,\quad
 \psi=\frac{(h_1,1)^{\mathsf T}}{\sqrt{1+h_1^2}},\quad p=\psi\psi^*,
 \quad r=\frac12+b_*(h_1)s,\quad v=r,\quad d=r+\frac{h_1s}{2},
 \quad e=h_1^4s^8,
$$
where $h_1,s\downarrow0$ and
$b_*(k)=-k(17k^2+44)/[72(1+k^2)]$.
This $h_1$ is the chart population parameter, not $h=\sqrt\Delta$ above. At every sufficiently small positive stage the joint reference is faithful, its retained marginal is exactly $Q_e$, and $\tau=(r,1-r)$ is faithful. Also $e^2|\log e|=o(h_1^2)$, so the true finite-loss limits (1122.4) give
$$
 \frac{\Delta}{h_1^2s^2}\longrightarrow\frac32,
 \qquad \frac{\|\rho-Y_e\|_1^2}{\Delta}\longrightarrow6.
$$
Use the actual reference flag masses, rather than the returned flag masses $q_j$ of (1122.7). From (1122.2), with $S_j=(1-s^2)\tau_j$ and $w_j=js\sqrt{1-d_j}$, they are
$$
 \sigma_j=\operatorname{Tr}Z_{e,j}
 =\frac{d_j+e^2(S_j+w_j^2)}{1+e^2}.
$$
In fact $S_j+w_j^2=\tau_j+s^2(1-d_j-\tau_j)$, so
$$
 \sigma_j-\tau_j
 =\frac{j h_1s/2+e^2s^2(1-d_j-\tau_j)}{1+e^2}
 =j\frac{h_1s}{2}+o(h_1s).
$$
Since $r\to1/2$, the scalar square-root Taylor formula at the two actual source flag probabilities gives
$$
 \begin{aligned}
 d_E^2
 &=\sum_{j=\pm1}(\sqrt{\sigma_j}-\sqrt{\tau_j})^2\\
 &=\frac{h_1^2s^2}{16}
      \left(\frac1r+\frac1{1-r}\right)+o(h_1^2s^2)
 =\frac14h_1^2s^2+o(h_1^2s^2).
 \end{aligned}
$$
Thus $d_E^2/\Delta\to(1/4)/(3/2)=1/6$, proving the claimed sharp coefficient in the true finite family. If a faithful retained source is desired, at each finite stage replace $p$ by $(1-\eta)p+\eta I_H/2$. The true loss is affine in $p$, the return is linear in $p$, and the trace norm is continuous. Choose $\eta>0$ sufficiently small at that stage that the loss changes by $o(h_1^2s^2)$ and the residual norm by $o(h_1s)$. The environment marginals and $d_E$ are unchanged. This yields fully faithful sources with the same limits. $\square$

### Attribution, scope and proof status for §1124

The global six and its support extension are prior Theory XV Theorem 980.1; the source moment, exact Young defect, spectral gap and qualitative matching through physical localization are prior (982.14)–(982.26). Their use here stops before the paired-marginal obstruction. The tuned finite family and quartic coefficient are prior Theory XX Theorem 1118.1. The additional results are the uniform $O(\gamma)$ Gram perturbation, the resulting quantitative loss-relative rates, the transfer to the exact physical spectral-debit measure, and the finite nonlinear deficit with its sharp loss power. The debit notation (1124.4) is obtained directly from the cited finite positive remainder and row energies; it does not depend on an unpublished companion theorem.

These claims are `repo-derived` ordinary mathematics. The supplied research proof `proof.txt` was implemented and audited by the calling Codex session, using the local Theory append-template skill for presentation and sequential direct checking of the cited source rows. There was no independent reviewing seat or external consultation. This append asserts no Lean/kernel verification, ingestion receipt or external literature-priority result. It concerns product sources with the actual retained marginal and arbitrary finite environment; nonproduct sources in the unrestricted $C(2)$ problem remain outside its conclusions. The exact spectral statements retain faithful $Z,\tau$, while (1124.2) and (1124.17) have the finite-loss support extension proved above.

The research proof `proof.txt` has SHA-256 `fba23f22015de03aab8deaba0ae8b75d491e96fd1b4602ae6b5e2857074252ea`.

The research proof `sharp-environment-mismatch.txt` has SHA-256 `a332f226d78e321a3f80ee926d24758c810972f409a13df72b7723192bb4469e`.

## 追加锚（本行以下为增补区）

## 1125. Uniform strict six at small loss with coherent matched flags

**Append navigation.** This section is prepared against shared Theory revision `634fd959672d107a9d245a7db8196cda17c8a147`, after §1124 of Continuation XX. It extends the product-source results of [Theory XV §§980,982](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XV.md) to joint sources whose flag pinching is a product, with a matched rank-one classical reference. It refines the pinching comparison in [Theory XVI Proposition 1018.2](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md) by retaining one common contraction and its complementary variance. The finite NPT family below realizes [Theory XII Proposition 933.2](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XII.md) with a strict penalty for complete flag readout. Existing statements and numbering are not reclassified.

Use ordinary traces, natural logarithms and the full, unhalved trace norm. Let $R=\mathbb C^2$, let $E$ have a finite orthonormal flag basis $|j\rangle$, and let $\Pi$ pinch only these environment flags. Assume

$$
\begin{gathered}
P\succeq0,\quad \operatorname{Tr}P=1,\qquad
\tau=\sum_jt_j|j\rangle\langle j|,\quad t_j\ge0,\quad \sum_jt_j=1,\\
\rho\succeq0,\qquad \Pi\rho=\rho_0=P\otimes\tau,\qquad
\sigma=\bigoplus_jt_jM_j,\quad M_j\succeq0,\quad\operatorname{Tr}M_j=1,\\
Q=\operatorname{Tr}_E\sigma=\sum_jt_jM_j>0,\qquad D(\rho\Vert\sigma)<\infty,\\
Y=\sqrt\sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,\\
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\quad
\Delta_0=D(\rho_0\Vert\sigma)-D(P\Vert Q),\quad
\chi=D(\rho\Vert\rho_0).
\end{gathered}
\tag{1125.1}
$$

Both retained marginals $P,Q$ are actual, and $Y$ is the actual ordinary Petz return for either source. The source and reference flag probabilities coincide. The reference environment marginal is $\tau$; the source environment marginal may additionally have off-diagonal entries. Requiring its full environment marginal to equal $\tau$ is allowed but unnecessary for the theorem.

**Theorem 1125.1 (Small-loss uniform strict six for product pinching).** In (1125.1),

$$
\Delta=\Delta_0+\chi,\qquad
\|\rho-Y\|_1\le
\sqrt{6\Delta-4\chi}
+C_0\Delta_0^{3/4}+\frac23\chi,
\qquad C_0=\sqrt{3\sqrt6}.
\tag{1125.2}
$$

There are absolute constants $d_0>0$ and $\varepsilon>0$ such that, uniformly over this entire class,

$$
0\le\Delta\le d_0
\quad\Longrightarrow\quad
\|\rho-Y\|_1^2\le(6-\varepsilon)\Delta.
\tag{1125.3}
$$

The constants require no bound on environment dimension, no positive flag-probability or reference-eigenvalue floor, and no source-rank or retained-coherence assumption. Sources with genuine interflag correlation, including faithful NPT sources with both environment marginals matched, occur in this class.

*Proof.* Delete zero-probability flags. Positivity deletes the corresponding source and reference rows and columns. Positivity also gives $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho_0$: if a vector has zero quadratic form under $\Pi\rho$, each of its flag components has zero quadratic form under $\rho$, and hence is killed by $\rho^{1/2}$. Since $\sigma$ is block diagonal, finite loss also supports $\rho_0$ on $\operatorname{supp}\sigma$. The supported logarithms of $\rho_0,\sigma$ are block diagonal. Their trace pairings at $\rho$ equal those at $\rho_0$, so

$$
D(\rho\Vert\sigma)=D(\rho\Vert\rho_0)+D(\rho_0\Vert\sigma).
\tag{1125.4}
$$

In particular $\chi$ is finite, $\Delta_0\ge0$ by data processing, and $\Delta=\Delta_0+\chi$. Initially assume $\sigma>0$ on the remaining flags, allowing singular $P$.

Choose one Hermitian contraction $T$ with $\operatorname{Tr}(\rho-Y)T=\|\rho-Y\|_1$. Put $D=\Pi T$ and $H=T-D$. Here $D$ denotes the diagonal test, while $D(\cdot\Vert\cdot)$ denotes relative entropy. The mixed diagonal/off-diagonal products have zero diagonal blocks. Thus

$$
\begin{gathered}
\operatorname{Tr}(\rho-Y)T
=\operatorname{Tr}(\rho_0-Y)D+\operatorname{Tr}(\rho-\rho_0)H,\\
a:=\operatorname{Tr}\rho_0D^2\in[0,1],\qquad
\operatorname{Tr}\rho_0H=0,\\
v:=\operatorname{Tr}\rho_0H^2
=\operatorname{Tr}\rho_0T^2-a\le1-a,
\qquad \|H\|_\infty\le2.
\end{gathered}
\tag{1125.5}
$$

The test budget $a$ must be kept in both estimates below.

### 1125.1. The product pairing with its diagonal budget

Use the exact amplitudes $U,V$ of Theory XV (980.3), with product source $\rho_0$ and reference $\sigma$. Thus $UU^\dagger=\rho_0$, $VV^\dagger=Y$, and both amplitudes have Hilbert–Schmidt norm one. Put

$$
b=\|DV\|_2^2=\operatorname{Tr}YD^2,
\qquad \|DU\|_2^2=a.
$$

Theorem 980.1, applicable to this actual product experiment, gives

$$
|b-a|\le\|Y-\rho_0\|_1\le\sqrt{6\Delta_0}.
\tag{1125.6}
$$

Suppose first $q_L<q_H$ are the eigenvalues of $Q$. Set $x=\tfrac12\log(q_H/q_L)$ and $\gamma=x/\sinh x$. In the physical rows $i=(y,\alpha,l)$ of (982.10), use their exact Gram $G_i$, leverage $k_i=\boldsymbol1^{\mathsf T}G_i^{-1}\boldsymbol1$, and $z_i=\lambda_y/(q_Ht_l)$. The finite energy and amplitude identities (982.11) give, by the same row Cauchy–Schwarz argument as (982.12),

$$
|\operatorname{Tr}(\rho_0-Y)D|^2
\le\Delta_0\mathcal B_D,\qquad
\mathcal B_D=\sum_i k_i|(DU)_i+(DV)_i|^2.
\tag{1125.7}
$$

This step uses Hermiticity of $D$ to express the pairing as the real amplitude pairing. Neither a unitary $D$ nor a separately optimal product trace sign is required.

For $0<\gamma\le17/50$, discard only the nonnegative tangent deficit in (982.15). With $j(k)=k/(3-k)$ this says

$$
j(k_i)\le\frac89-\frac{5\gamma}{36}+\frac{z_i}{9}.
$$

The exact Young identity (980.14), equivalently the identity immediately preceding (982.17), is

$$
3j(k)|u|^2+3|w|^2-k|u+w|^2
=(3-k)|w-j(k)u|^2\ge0.
$$

The exact moment in (982.16), before its final bound, now reads

$$
\sum_i|(DU)_i|^2=a,\qquad
\sum_i z_i|(DU)_i|^2=\frac{M}{q_H},\qquad
M=\operatorname{Tr}\sigma D(P\otimes I_E)D.
\tag{1125.8}
$$

Indeed the single factor $t_l$ in the squared source column cancels the denominator $t_l$ in $z_i$; the complete source columns then sum to $P\otimes I_E$. Because $D=\bigoplus_jD_j$ and the reference flags are rank one,

$$
M=\sum_jt_j\operatorname{Tr}M_jD_jPD_j
\le\sum_jt_j\operatorname{Tr}D_jPD_j
=\operatorname{Tr}\rho_0D^2=a.
\tag{1125.9}
$$

Here $M_j\preceq I_R$ and $D_jPD_j\succeq0$. This is the matched-flag improvement of the source moment; replacing it by $M\le1$ would lose the required test budget. Young's identity gives

$$
\mathcal B_D\le3b+\left(\frac83-\frac{5\gamma}{12}\right)a
+\frac{M}{3q_H}\le3(a+b),
\tag{1125.10}
$$

since $1/q_H=1+q_L/q_H$ and $q_L/q_H\le\gamma$, as in (980.17). For $\gamma\ge17/50$, the exact bound $k_i\le2/(1+\gamma)$ instead gives

$$
\mathcal B_D\le\frac4{1+\gamma}(a+b)\le3(a+b).
$$

At $q_L=q_H$, combine the coincident poles as in §980; the one-pole inverse energy coefficient is at most one, and $\mathcal B_D\le2(a+b)$. Therefore (1125.6)–(1125.10) prove in every case

$$
|\operatorname{Tr}(\rho_0-Y)D|^2
\le\Delta_0[6a+3\sqrt{6\Delta_0}],
\qquad
|\operatorname{Tr}(\rho_0-Y)D|
\le\sqrt{6\Delta_0a}+C_0\Delta_0^{3/4}.
\tag{1125.11}
$$

### 1125.2. The complementary variance and Bernstein correction

If $\rho_0$ is singular, let $S_0$ project onto its support and set $\widehat H=S_0HS_0$ as an operator on that support. The source is supported there as well. Compression preserves the pairing and zero mean, and

$$
\|\widehat H\|_\infty\le2,\qquad
\widehat v:=\operatorname{Tr}\rho_0\widehat H^2
\le\operatorname{Tr}\rho_0H^2=v\le1-a.
\tag{1125.12}
$$

In particular compression need not preserve variance exactly. For $u\ge0$, the supported Gibbs variational inequality and Golden–Thompson give

$$
u\operatorname{Tr}\rho\widehat H
\le\chi+\log\operatorname{Tr}\exp(\log\rho_0+u\widehat H)
\le\chi+\log\operatorname{Tr}\rho_0e^{u\widehat H}.
$$

For $m\ge2$, functional calculus gives
$|\operatorname{Tr}\rho_0\widehat H^m|\le2^{m-2}\widehat v$, and $m!\ge2\cdot3^{m-2}$. Summing the Taylor series and using $\log(1+w)\le w$ yields

$$
\log\operatorname{Tr}\rho_0e^{u\widehat H}
\le\frac{u^2\widehat v}{2(1-2u/3)},\qquad 0\le u<3/2.
\tag{1125.13}
$$

For $\chi,\widehat v>0$, take $s=\sqrt{2\chi/\widehat v}$ and $u=s/(1+2s/3)$. Substitution in $\chi/u+u\widehat v/[2(1-2u/3)]$ gives exactly

$$
\operatorname{Tr}(\rho-\rho_0)H
\le\sqrt{2\chi\widehat v}+\frac23\chi
\le\sqrt{2\chi(1-a)}+\frac23\chi.
\tag{1125.14}
$$

If $\chi=0$, the source equals $\rho_0$. If $\widehat v=0$, faithfulness of $\rho_0$ on its support makes $\widehat H=0$, so the pairing is zero. These handle the endpoints without dividing by zero. The linear correction is $2\chi/3$; it is retained in the finite estimate.

Adding (1125.11) and (1125.14) in the same test (1125.5), then applying Cauchy–Schwarz to the two roots, gives

$$
\sqrt{6\Delta_0a}+\sqrt{2\chi(1-a)}
\le\sqrt{6\Delta_0+2\chi}=\sqrt{6\Delta-4\chi}.
$$

This proves (1125.2) for faithful reference.

### 1125.3. Uniform gap and finite-loss support passage

For the pinched product experiment both actual environment marginals are $\tau$. Theory XV Theorem 982.1 therefore supplies one absolute $c_*<6$ with
$\|\rho_0-Y\|_1^2\le c_*\Delta_0$. At $\Delta>0$, put $\theta=\chi/\Delta$. The triangle inequality and quantum Pinsker give

$$
\frac{\|\rho-Y\|_1}{\sqrt\Delta}
\le\sqrt{c_*(1-\theta)}+\sqrt{2\theta}.
\tag{1125.15}
$$

Choose $0<\theta_0<1$ so small that $A_*:=\sqrt{c_*}+\sqrt{2\theta_0}<\sqrt6$. This bounds the normalized error by $A_*$ when $\theta\le\theta_0$. For $\theta\ge\theta_0$, (1125.2) bounds it by

$$
\sqrt{6-4\theta_0}+C_0\Delta^{1/4}+\frac23\sqrt\Delta.
\tag{1125.16}
$$

Let $g=\sqrt6-\max\{A_*,\sqrt{6-4\theta_0}\}>0$ and choose $d_0>0$ with $C_0d_0^{1/4}+2\sqrt{d_0}/3\le g/2$. Both regimes then have normalized error at most $\sqrt6-g/2$. Set $\varepsilon=6-(\sqrt6-g/2)^2>0$. At zero loss, (1125.4), Pinsker and Theorem 980.1 give zero error. This proves (1125.3) for faithful reference. This two-regime argument is needed because the separate-root comparison (1125.15) alone does not bound the whole interval strictly below six.

For singular $\sigma$, retain only positive flags and regularize precisely by

$$
M_{j,u}=(1-u)M_j+uQ,\qquad
\sigma_u=(1-u)\sigma+u(Q\otimes\tau),\qquad 0<u<1.
\tag{1125.17}
$$

Every $M_{j,u}$ is faithful, its trace is one, and both actual reference marginals remain $Q,\tau$. Keep $\rho,\rho_0,P$ fixed. The identity
$D(\rho\Vert Q\otimes\tau)=\chi+D(P\Vert Q)$ is finite. Convexity in the second argument, applied separately to $\rho_0$ and $\rho$, gives

$$
0\le\Delta_{0,u}\le(1-u)\Delta_0,\qquad
\Delta_u=\Delta_{0,u}+\chi\le\Delta,
\qquad \Delta_{0,u}\longrightarrow\Delta_0.
\tag{1125.18}
$$

For the convergence, lower semicontinuity gives the matching lower bound; the displayed convexity upper bound gives the upper limit. Thus $\Delta_u\to\Delta$, and square-root continuity in finite dimension gives $Y_u\to Y$. The faithful inequalities pass to the limit with the same constants. In particular $\Delta_u\le\Delta$ keeps every small-loss approximant inside the very same radius $d_0$. Singular $P$ already carries zero amplitude columns and is covered by the support argument (1125.12). No regularization of the actual source or its marginals is used. $\square$

**Proposition 1125.2 (An exact faithful matched-marginal NPT family).** In retained-first coordinates within each flag, let $X,Z$ be the Pauli matrices and define

$$
W=\begin{pmatrix}I_2\\X\\Z\end{pmatrix},\qquad
\rho_*=\frac{WW^\dagger}{6},\qquad
R_* =\frac34\rho_*+\frac1{24}I_6,\qquad U_* =\frac16 I_6.
\tag{1125.19}
$$

Let $P=I_2/2$, $Q=\operatorname{diag}(2/3,1/3)$, and

$$
Q_1=I_2/2,\quad Q_2=Q,\quad Q_3=\operatorname{diag}(5/6,1/6),\qquad
\Sigma=\frac13(Q_1\oplus Q_2\oplus Q_3).
$$

On one common and three rare flags, for $0<b<1$ put

$$
\rho_b=(1-b)P\oplus bR_*,\qquad
\sigma_b=(1-b)Q\oplus b\Sigma,\qquad
\tau_b=\operatorname{diag}(1-b,b/3,b/3,b/3).
\tag{1125.20}
$$

These states are faithful. Their actual retained marginals are exactly $P,Q$; both actual environment marginals are $\tau_b$; and $\Pi\rho_b=P\otimes\tau_b$. Every $\rho_b$ is NPT. Its actual ordinary return is

$$
\begin{gathered}
Y_b=(1-b)P\oplus bS_*,\qquad
S_*=\sqrt\Sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I_3)\sqrt\Sigma,\\
S_*=operatorname{diag}(1/8,1/4,1/6,1/6,5/24,1/12).
\end{gathered}
\tag{1125.21}
$$

The exact genuine loss and two one-rare-copy contrasts satisfy

$$
\begin{gathered}
\Delta_b=bL,\qquad L=L_0+L_{\rm coh}>0,\\
L_0=\frac16\log\frac{64}{45},\qquad
L_{\rm coh}=\frac56\log\frac52+\frac16\log\frac14,\\
\|R_*-S_*\|_1\ge\frac12,\qquad
\|U_*-S_*\|_1=\frac14.
\end{gathered}
\tag{1125.22}
$$

*Proof.* Since $W^\dagger W=3I_2$, the two nonzero eigenvalues of $\rho_*$ are $1/2$. Thus $R_*$ has eigenvalues $5/12$ twice and $1/24$ four times. Each diagonal flag block of $R_*$ is $I_2/6$. Orthogonality $\operatorname{Tr}(U_iU_j^\dagger)=2\delta_{ij}$ for $(U_1,U_2,U_3)=(I_2,X,Z)$ gives environment marginal $I_3/3$ and retained marginal $I_2/2$. Also $(Q_1+Q_2+Q_3)/3=Q$, proving every claimed marginal.

Partial transpose on the retained factor transposes each $2\times2$ flag block. For $x=(-1,0,0,1,1,0)^{\mathsf T}$, direct multiplication gives

$$
\rho_*^{T_R}x=-\frac16x,\qquad
R_*^{T_R}x=-\frac1{12}x.
\tag{1125.23}
$$

Consequently $0\oplus x$ is a negative-eigenvalue witness for $\rho_b^{T_R}$, with eigenvalue $-b/12$.

The return formula gives (1125.21) since $Q^{-1/2}PQ^{-1/2}=\operatorname{diag}(3/4,3/2)$ and all $Q_j$ are diagonal. Common and rare weights cancel inside relative entropy. Subtracting the same actual retained entropy $D(P\Vert Q)$ yields

$$
\Delta_b=b[D(R_*\Vert\Sigma)-D(P\Vert Q)]
=b\left[D(R_*\Vert U_*)+\frac13\sum_{j=1}^3D(P\Vert Q_j)-D(P\Vert Q)\right].
$$

The displayed spectrum of $R_*$ gives $D(R_*\Vert U_*)=L_{\rm coh}$. The identity $D(P\Vert\operatorname{diag}(d,1-d))=-\tfrac12\log[4d(1-d)]$ gives $L_0$. In particular $\Delta_{0,b}=bL_0$ and $\chi_b=bL_{\rm coh}$, both strictly positive.

For the coherent lower bound use a Hermitian contraction with blocks $X$ between rare flags 1 and 2 and zero elsewhere. Its pairing with $R_*-S_*$ is $2\operatorname{Tr}(X^2/8)=1/2$. Directly summing the absolute diagonal entries of $U_*-S_*$ gives $1/4$. Complete flag readout sends $R_*$ to $U_*$ and leaves $S_*$ fixed; the latter norm is therefore the exact optimal contrast after that readout. $\square$

**Proposition 1125.3 (Squeezed Poisson testing penalty at the genuine loss scale).** Let $r_{N,b}^{\rm coh}$ be the optimal equal-prior error for testing $\rho_b^{\otimes N}$ against $Y_b^{\otimes N}$, and let $r_{N,b}^{\rm flag}$ be the optimal error after completely reading each environment flag, with arbitrary collective retained measurements still allowed. For $k\ge0$ set

$$
n_k=\|R_*^{\otimes k}-S_*^{\otimes k}\|_1,\qquad
m_k=\|U_*^{\otimes k}-S_*^{\otimes k}\|_1,\qquad n_0=m_0=0.
$$

Then

$$
\begin{aligned}
r_{N,b}^{\rm coh}&=\frac12-\frac14\sum_{k=0}^N
{N\choose k}b^k(1-b)^{N-k}n_k,\\
r_{N,b}^{\rm flag}&=\frac12-\frac14\sum_{k=0}^N
{N\choose k}b^k(1-b)^{N-k}m_k.
\end{aligned}
\tag{1125.24}
$$

Writing $\mu=Nb$, define $r_{\rm coh}^{\rm Pois}(\mu)$ and $r_{\rm flag}^{\rm Pois}(\mu)$ by replacing the binomial law with $e^{-\mu}\mu^k/k!$ in these expressions. For either experiment $\alpha\in\{\mathrm{coh},\mathrm{flag}\}$ there is the quantitative squeeze

$$
\left|r_{N,b}^{\alpha}-r_{\alpha}^{\rm Pois}(Nb)\right|
\le\frac12\min\{1,Nb^2\}.
\tag{1125.25}
$$

For the testing penalty $G_{N,b}=r_{N,b}^{\rm flag}-r_{N,b}^{\rm coh}$,

$$
\frac{Nb(1-b)^{N-1}}{16}\le G_{N,b}
\le\frac{1-(1-b)^N}{2},\qquad
\left|G_{N,b}-G_{\rm Pois}(Nb)\right|
\le\frac12\min\{1,Nb^2\}.
\tag{1125.26}
$$

Hence if $b\to0$ and $Nb\to\lambda>0$,

$$
\begin{gathered}
N\Delta_b\longrightarrow\lambda L,\qquad
G_{N,b}\longrightarrow G_{\rm Pois}(\lambda),\\
G_{\rm Pois}(\lambda)
=\frac14e^{-\lambda}\sum_{k\ge1}\frac{\lambda^k}{k!}(n_k-m_k),\qquad
\frac{\lambda e^{-\lambda}}{16}
\le G_{\rm Pois}(\lambda)\le\frac{1-e^{-\lambda}}2.
\end{gathered}
\tag{1125.27}
$$

Equivalently, at fixed positive limiting original loss budget $N\Delta_b\to\Lambda$, this lower bound is $(\Lambda/L)e^{-\Lambda/L}/16$.

*Proof.* The two actual hypotheses have the same common density $P$ and the same common/rare weights. Measuring only the common/rare pattern preserves both states. Given $k$ rare positions, the remaining factors are common $P$ registers and the quantum marks are $R_*^{\otimes k},S_*^{\otimes k}$. Their conditional Helstrom errors give (1125.24), with a pattern measurement followed by its conditional Helstrom test attaining the bound. This is exactly the common-core mechanism of Theory XII Proposition 933.2. After full flag readout its marks are $U_*,S_*$; $U_*$ denotes the resulting flag-diagonal state, including the recorded flag.

The binomial and Poisson count laws have total variation distance at most $\min\{1,Nb^2\}$ by Proposition 933.2. Each conditional error lies in $[0,1/2]$, proving (1125.25). Data processing gives $0\le m_k\le n_k\le2$. The conditional penalty $(n_k-m_k)/4$ lies in $[0,1/2]$, is zero at $k=0$, and is at least $1/16$ at $k=1$ by (1125.22). Applying these facts to the binomial law proves the first two bounds of (1125.26), and applying the same total variation estimate directly to this conditional penalty proves its last bound. Finally $Nb^2\to0$ and Poisson laws are continuous in their mean in total variation, giving (1125.27). The loss scale throughout is the original $\Delta_b=b(L_0+L_{\rm coh})$, including source coherence. No pinched loss is substituted for that benchmark. $\square$

The construction of Proposition 1125.2 also has an explicit noncommuting extension. Keep its entire reference $\sigma_b=(1-b)Q\oplus b\Sigma$ fixed, set $a=1/16$, $P_a=(I_2+aX)/2$, and replace the source by $\rho_{b,a}=(1-b)P_a\oplus bR_a$, where $R_a=R+a(X\oplus X\oplus X)/6$. The perturbation has norm $a/6=1/96<1/24=\lambda_{\min}(R)$; after retained partial transpose it has the same norm, smaller than the negative witness magnitude $1/12$. Thus the source remains faithful and NPT. Its retained marginal is exactly $P_a$, its actual environment marginal is unchanged, and its pinched rare state is $U_a=P_a\otimes I_3/3$; moreover $[P_a,Q]\ne0$. The actual ordinary return is $Y_{b,a}=(1-b)P_a\oplus bS_a$, with $S_a=\mathcal R_{\Sigma,Q}(P_a)$. This rare recovery map is trace preserving because $\operatorname{Tr}_E\Sigma=Q$, so both hypotheses retain rare probability $b$, and $\Delta_{b,a}=b[D(R_a\Vert\Sigma)-D(P_a\Vert Q)]>0$ exactly (pinching leaves the strictly positive coherence term $D(R_a\Vert U_a)$). The same offdiagonal contraction gives $\|R_a-S_a\|_1\ge1/2$, whereas trace contraction and $\|P_a-I_2/2\|_1=a$ give $\|U_a-S_a\|_1\le\|I_6/6-S\|_1+2a=3/8$. The common-core marked Poisson formula of Proposition 1125.3 and Theory XII §933.2 therefore applies with these modified marks: when $Nb\to\lambda>0$, full flag readout has limiting equal-prior optimal risk at least $\lambda e^{-\lambda}/32$ greater than coherent observation. This compares the full original source to its actual ordinary return at the same retained $Q$ and exact loss, with no replacement of the benchmark.

**Corollary 1125.4 (Sharp asymptotic near-matching threshold for coherent sources).** Allow the actual reference flag probabilities in Theorem 1125.1 to move: on $H=\mathbb C^2$ and an arbitrary finite flag space, assume
$$
 \Pi\rho=\rho_0=P\otimes\tau,\qquad
 \tau=\operatorname{diag}(t_j),\qquad
 \sigma=\bigoplus_j r_jM_j,\qquad
 Q=\operatorname{Tr}_E\sigma=\sum_jr_jM_j>0,
$$
where $P$ and the $M_j$ are densities, $r,t$ are probability distributions, and $D(\rho\Vert\sigma)<\infty$. Here $\Pi$ pinches the rank-one environment flags; the original $\rho$ may have arbitrary coherences between them. With natural logarithms and the full trace norm, put
$$
 \begin{gathered}
 Y=\sqrt\sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\\
 \chi=D(\rho\Vert\rho_0),\qquad
 \Delta_0=D(\rho_0\Vert\sigma)-D(P\Vert Q)=\Delta-\chi,\\
 d=\operatorname{TV}(r,t)=\frac12\sum_j|r_j-t_j|,\qquad
 h_f=\left(\sum_j(\sqrt{r_j}-\sqrt{t_j})^2\right)^{1/2}.
 \end{gathered}
$$
Then the following finite estimate holds, including supported singular inputs:
$$
 \|\rho-Y\|_1
 \le \sqrt{6\Delta-4\chi}
   +\sqrt{\Delta_0\left(3\sqrt{6\Delta_0}+\frac23d\right)}
   +\frac23\chi.
$$
Consequently, along any sequence with $0<\Delta\to0$ and $d\to0$,
$$
 \limsup\frac{\|\rho-Y\|_1^2}{\Delta}\le6.
$$
If this squared score tends to six, necessarily
$$
 \frac\chi\Delta\longrightarrow0,\qquad
 \|\rho-\rho_0\|_1=o(\sqrt\Delta),\qquad
 \liminf\frac{h_f}{\sqrt\Delta}\ge\frac1{\sqrt6}.
$$
In particular, for each fixed $0\le c<1/\sqrt6$ there are constants $\delta(c)>0$ and $\varepsilon(c)>0$, independent of dimension, ranks and spectral floors, such that
$$
 0\le\Delta\le\delta(c),\qquad h_f\le c\sqrt\Delta
 \quad\Longrightarrow\quad
 \|\rho-Y\|_1^2\le(6-\varepsilon(c))\Delta.
$$
The threshold $1/\sqrt6$ is sharp for approach to coefficient six, already within the product-source subclass.

*Proof.* Flag pinching preserves the actual retained marginal $P$ and gives the exact entropy decomposition $\Delta=\Delta_0+\chi$, with both summands nonnegative. First take $\sigma>0$ and $t_j>0$. Choose one Hermitian trace contraction $T$ attaining $\|\rho-Y\|_1$, and write $D=\Pi T$, $H=T-D$. Set
$$
 a=\operatorname{Tr}\rho_0D^2,\qquad
 b=\operatorname{Tr}YD^2.
$$
The product-source amplitudes $U,V$ of (980.3), formed with the actual $\sigma,Q$, satisfy $\|DU\|_2^2=a$ and $\|DV\|_2^2=b$. Theorem 980.1 gives $|b-a|\le\sqrt{6\Delta_0}$. For the single pinched test the exact moment in (982.16) is
$$
 \begin{aligned}
 M&=\operatorname{Tr}\sigma D(P\otimes I_E)D\\
  &=\sum_jr_j\operatorname{Tr}M_jD_jPD_j
   \le\sum_jr_j\operatorname{Tr}PD_j^2
   \le a+d.
 \end{aligned}
$$
Indeed $0\le\operatorname{Tr}PD_j^2\le1$, so changing its averaging law from $t$ to $r$ costs at most $\operatorname{TV}(r,t)$. In the faithful case, direct expansion of the physical source columns gives exactly
$$
 \sum_{y,\alpha,j}\frac{\lambda_y}{q_Ht_j}
  |\langle v_y,DU_{\alpha,j}\rangle|^2=\frac M{q_H}.
$$
Thus the positive entropy rows (980.4), (982.10)–(982.11) apply before any paired-marginal argument. Apply the exact Young identity preceding (982.17) with this same $D$, retaining $a,b$ rather than replacing them by one. For $\gamma\le17/50$, the affine majorant (982.15) bounds the dual budget by
$$
 3b+\left(\frac83-\frac{5\gamma}{12}\right)a
       +\frac{M}{3q_H}
 \le3(a+b)+\frac23d.
$$
Here $q_H\ge1/2$ and $q_L/q_H\le\gamma$. For $\gamma\ge17/50$, the row bound $k_i\le2/(1+\gamma)$ gives $4(a+b)/(1+\gamma)\le3(a+b)$; the balanced one-pole case obeys the same bound. The exact row Cauchy–Schwarz inequality therefore yields
$$
 |\operatorname{Tr}(\rho_0-Y)D|^2
 \le\Delta_0\left(6a+3\sqrt{6\Delta_0}+\frac23d\right).
$$
The complementary variance calculation from Theorem 1125.1 remains unchanged:
$$
 \operatorname{Tr}\rho_0H=0,\qquad
 \operatorname{Tr}\rho_0H^2\le1-a,\qquad \|H\|_\infty\le2,
$$
so its Gibbs–Bernstein estimate gives
$\operatorname{Tr}(\rho-\rho_0)H\le\sqrt{2\chi(1-a)}+2\chi/3$.
Split the square root in the product estimate and use
$$
 \sqrt{6\Delta_0a}+\sqrt{2\chi(1-a)}
 \le\sqrt{6\Delta_0+2\chi}=\sqrt{6\Delta-4\chi}.
$$
This proves the stated finite estimate for the full original source.

To cover zero source flag probabilities and singular $\sigma$, choose a faithful diagonal environment density $\omega$ and set
$$
 \rho_u=(1-u)\rho+u(P\otimes\omega),\qquad
 \sigma_u=(1-u)\sigma+u(Q\otimes\omega),\qquad 0<u<1.
$$
The reference is faithful, $\operatorname{Tr}_E\sigma_u=Q$ exactly, and
$\Pi\rho_u=P\otimes[(1-u)\tau+u\omega]$. Joint convexity and lower semicontinuity give convergence of both $D(\rho_u\Vert\sigma_u)$ and $D(\Pi\rho_u\Vert\sigma_u)$ to their respective finite original values: the added pair has relative entropy $D(P\Vert Q)$. Their difference gives convergence of $\chi_u$, and all flag weights and ordinary returns converge as well. Passing to the limit proves the estimate without deleting reference mass on source-zero flags. Singular $P$ is allowed throughout by zero amplitude columns and support compression in the Gibbs estimate.

Divide the finite estimate by $\sqrt\Delta$. Since $\Delta_0\le\Delta$ and $\chi\le\Delta$, the second and third terms tend uniformly to zero when $\Delta,d\to0$. This proves the upper limit six and, for any sequence whose score tends to six, forces $\chi/\Delta\to0$. Quantum Pinsker then gives $\|\rho-\rho_0\|_1\le\sqrt{2\chi}=o(\sqrt\Delta)$. Hence $\Delta_0/\Delta\to1$ and $\|\rho_0-Y\|_1^2/\Delta_0\to6$. Apply Corollary 1124.3 to this actual product pair, whose reference environment marginal is $\operatorname{diag}(r_j)$ and whose source environment marginal is $\tau$. It gives
$$
 \liminf\frac{h_f}{\sqrt{\Delta_0}}\ge\frac1{\sqrt6},
$$
and therefore the asserted bound with $\Delta$.

For the uniform implication, failure for some fixed $c<1/\sqrt6$ would give a sequence $0<\Delta_n\le1/n$, $h_{f,n}\le c\sqrt{\Delta_n}$, with squared scores greater than $6-1/n$. The elementary inequality $d\le h_f$ implies $d_n\to0$, so the upper limit just proved makes these scores tend to six, contradicting the necessary mismatch. At zero loss both $\Delta_0$ and $\chi$ vanish and $\rho=\rho_0=Y$. Finally, the actual two-flag product low-chart family in Corollary 1124.3 has $\Delta\to0$, score tending to six and $h_f/\sqrt\Delta\to1/\sqrt6$, proving sharpness. The mismatch here concerns the actual flag probabilities, not the possibly nondiagonal full environment marginal of $\rho$. All losses are exact relative-entropy differences. $\square$

### Attribution and scope for §1125

The product-source finite six, supported amplitude formalism, exact two-pole energy, row leverages, Young identity and affine majorant are inherited from Theory XV §§980,982 at the pinned revision. The product paired-marginal strict gap used in (1125.15) is Theorem 982.1. The entropy decomposition and separate-root pinching comparison are inherited from Theory XVI Proposition 1018.2. The common-core count experiment and its binomial–Poisson comparison are inherited from Theory XII Proposition 933.2. The additional argument here retains the diagonal budget through the matched-flag moment $M\le a$, bounds source coherence by the complementary variance of the same contraction, and combines this with the prior product gap to obtain a uniform strict coefficient at small genuine loss. The explicit faithful NPT family and its readout penalty realize that conclusion's correlated, fully matched setting.

The moving-weight result uses the same physical row moment and the small-deficit mismatch theorem of Corollary 1124.3. Its sharpness comes from that corollary's actual two-flag product family. The tests above use the exact ordinary Petz return and the original total entropy loss.

Codex CLI reviewers checked the cited identities against the pinned source, the finite-loss support passage, and the exact rational matrix arithmetic. An independent GPT Pro review checked the core estimate conditional on the inherited row identity, which is expanded directly in (1125.8) and the proof of Corollary 1125.4. These are repository-derived ordinary mathematical proofs. The unqualified correlated $C(2)$ problem and a global sharp coefficient remain open.

Research source `proof.txt` has SHA-256 `0a33e892b13c47af3413e8f28c947ac5ffe7f9bc1d38c87a5552ecf583d83cd4`.

Research source `prior-row-audit.txt` has SHA-256 `9e25964d1606621e1c51acfe6aecf80e8777b602d9214d0ddbf06a101f59e561`.

Research source `entangled-testing.txt` has SHA-256 `0b439efdf244515788407ccb63c94b032959d17b74bcd3428fb104029bff6939`.

Research source `moving-flag-weights.txt` has SHA-256 `d253c9933932d3200aa58410cbe39e715db54442c89618a39ffa87aed282d2ef`.

Research source `noncommuting-extension.txt` has SHA-256 `b4a34e177c676a4f6f92ef8b3a23715971ab1eb408b561bc9ae2c42ca5debef7`.

## 追加锚（本行以下为增补区）

## 1126. Sharp Hessian coefficient with correlated conditional sources and original interflag coherence

**Append navigation and attribution.** The base Theory revision is `8f3882e78f341127857b37ffde30572b94f546d6`. Section 1125 treats finite sources whose flag pinching is a product. Here the pinching may itself be correlated to first order, simultaneously with arbitrary complex original source coherence between flags. The conclusion is a sharp fixed-instance boundary Hessian theorem, not a uniform finite-loss extension of §1125. The scalar equality profile and its optimized value are inherited from Theory XVIII Theorem 1079.2 (and its antecedent 1078.3). The additional result is that no conditional or interflag coordinate in the chart below improves that value. The weighted covariance argument gives the exact coefficient for the enlarged tangent class.

Use natural logarithms, ordinary traces and unhalved trace norms. All partial traces refer to the actual retained qubit B and the actual environment E. Blocks are displayed in flag-first order.

### 1126.1. The physical chart and its full Hessian

Fix a faithful qubit density

$$
p=\begin{pmatrix}a&c\\c&1-a\end{pmatrix},\qquad 0<a<1,\quad c\ge0,\quad p>0,
$$

and positive flag probabilities $\tau_j$ with $\sum_j\tau_j=1$. A retained diagonal unitary makes $c$ real without restricting any complex tangent. Choose real $s_j,d_j$, complex $w_j$, Hermitian $H_j$, and a Hermitian block matrix $X$, with exactly the constraints

$$
\sum_j\tau_js_j=\sum_j\tau_jd_j=\sum_j\tau_jw_j=0,\qquad
\sum_j\tau_jH_j=0,\qquad \operatorname{Tr}H_j=d_j,
\qquad X_{jj}=0,\quad \operatorname{Tr}X_{jk}=0\quad(j\ne k).
\tag{1126.1}
$$

The blocks $X_{jk}$ are arbitrary complex matrices, subject to $X_{kj}=X_{jk}^*$; they need not be Hermitian. For $\epsilon>0$, put

$$
Q_\epsilon=\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2},\qquad
\sigma_{\epsilon,t,j}=\frac{\tau_j}{1+\epsilon^2}
\begin{pmatrix}
\epsilon^2(1+ts_j)&\epsilon t\overline{w_j}\\
\epsilon tw_j&1+td_j
\end{pmatrix},
$$
$$
H_{\epsilon,j}=H_j+\frac{\epsilon^2(s_j-d_j)}{1+\epsilon^2}p,\qquad
\rho_{\epsilon,t,jj}=\tau_j(p+tH_{\epsilon,j}),\qquad
\rho_{\epsilon,t,jk}=tX_{jk}\quad(j\ne k).
\tag{1126.2}
$$

For each fixed instance, these are faithful normalized states for all sufficiently small $|t|$, uniformly as $\epsilon\downarrow0$. Indeed each reference determinant has positive factor
$(1+ts_j)(1+td_j)-t^2|w_j|^2$, and the source tends uniformly to the faithful matrix $R=\bigoplus_j\tau_jp$. Their actual marginals are exactly

$$
\operatorname{Tr}_E\rho_{\epsilon,t}=p,\qquad
\operatorname{Tr}_E\sigma_{\epsilon,t}=Q_\epsilon,\qquad
\operatorname{Tr}_B\rho_{\epsilon,t}=\operatorname{Tr}_B\sigma_{\epsilon,t}
=\operatorname{diag}_j\tau_j\left[1+t\frac{\epsilon^2s_j+d_j}{1+\epsilon^2}\right].
\tag{1126.3}
$$

In particular equality includes every off-diagonal entry of both full environment marginals. No conditional density is renormalized.

Keep the original ordinary Petz return and loss

$$
Y_{\epsilon,t}=\sqrt{\sigma_{\epsilon,t}}
 (Q_\epsilon^{-1/2}pQ_\epsilon^{-1/2}\otimes I_E)
 \sqrt{\sigma_{\epsilon,t}},\qquad
\Delta_{\epsilon,t}=D(\rho_{\epsilon,t}\Vert\sigma_{\epsilon,t})-D(p\Vert Q_\epsilon),
\quad e_{\epsilon,t}=\|\rho_{\epsilon,t}-Y_{\epsilon,t}\|_1.
\tag{1126.4}
$$

The identity $\operatorname{Tr}Y_{\epsilon,t}=1$ follows from the actual retained reference marginal. The return is flag diagonal, whereas the original source and its scored residual retain $X$.

Let $B_A=D\log_A$, $\Omega_A=B_A^{-1}$, and
$\Omega_A(V)=\int_0^1A^sVA^{1-s}\,ds$. Define

$$
\begin{split}
L_j={}&\tfrac12\operatorname{Tr}H_jB_p(H_j)
 -s_j(H_j)_{00}-d_j(H_j)_{11}
 +\tfrac a2s_j^2+\tfrac{1-a}{2}d_j^2+a|w_j|^2,\\
F_j={}&\begin{pmatrix}
as_j&c(s_j+d_j)/2+a\overline{w_j}\\
c(s_j+d_j)/2+aw_j&(1-a)d_j+2c\operatorname{Re}w_j
\end{pmatrix},\qquad M_j=H_j-F_j,\\
L={}&\sum_j\tau_jL_j+\tfrac12\operatorname{Tr}XB_R(X),\qquad
M=\bigoplus_j\tau_jM_j+X.
\end{split}
\tag{1126.5}
$$

Along the simultaneous finite path $\epsilon=t^4$,

$$
\Delta_{t^4,t}=t^2L+o(t^2),\qquad e_{t^4,t}=|t|\|M\|_1+o(|t|).
\tag{1126.6}
$$

For completeness, put $D_j(t)=1+td_j$ and $S_j(t)=1+ts_j-t^2|w_j|^2/D_j(t)$. The preconditioned positive reference root tends to
$\sqrt{\tau_j}\left(\begin{smallmatrix}\sqrt{S_j}&0\\tw_j/\sqrt{D_j}&\sqrt{D_j}\end{smallmatrix}\right)$.
The reference logarithm has low eigenvalue logarithm $2\log\epsilon+\log(\tau_jS_j)$, high eigenvalue logarithm $\log(\tau_jD_j)$, and off-diagonal error $O(\epsilon|\log\epsilon|)$. The divergent term cancels against the actual retained entropy. The correction in $H_{\epsilon,j}$ contributes $O(\epsilon^2|\log\epsilon|)$. These estimates are uniform on a small fixed $t$-interval for each instance, since the Schur data and source have positive floors there. Taylor expansion of $\operatorname{Tr}\rho\log\rho$ at $R$ gives $\frac12\operatorname{Tr}AB_R(A)$, with $A=\bigoplus_j\tau_jH_j+X$. The mixed terms vanish because $B_R$ preserves flag blocks. The logarithm of the reference pairs only with diagonal source blocks; no original coherence is omitted from the source entropy. Expanding the triangular return gives exactly $F_j$. Thus (1126.6) concerns finite faithful physical states.

### 1126.2. A sharp weighted budget for every Hermitian qubit test

Write $x=2c$, $z=2a-1$, $r=\sqrt{x^2+z^2}<1$,
$\ell=r/\operatorname{atanh}r$, and $b=(1-\ell)/r^2$, continuously $\ell=1,b=1/3$ at $r=0$. Let
$J_p(V)=(pV+Vp)/2$, $\mathcal K=J_p-\Omega_p$, and

$$
K(r)=2+2r+2\ell,\qquad K(0)=4.
$$

**Lemma 1126.1 (Full weighted test covariance).** For every Hermitian test $D$, including its scalar and imaginary Pauli coordinates, the exact squared dual of $(\operatorname{Tr}DM_j)^2/L_j$ under $\operatorname{Tr}H_j=d_j$ is

$$
\begin{split}
q(D)={}&2\left[\operatorname{Tr}D\Omega_p(D)-(\operatorname{Tr}pD)^2\right]\\
&+\frac{2[2a\operatorname{Tr}pD+\operatorname{Tr}D\mathcal K(Z)]^2}{4a^2+bx^2}
+\frac4a\left[(at_x+c(t_0-t_z))^2+a^2t_y^2\right],
\end{split}
\tag{1126.7}
$$

where $D=t_0I+t_xX+t_yY+t_zZ$. It satisfies the stronger, sharp spectral budget

$$
q(D)\le K(r)\operatorname{Tr}pD^2.
\tag{1126.8}
$$

*Proof.* For one branch put $v=(s-d)/2$, $L_0=\operatorname{diag}(s,d)$ and $h_0=H-\Omega_p(L_0)+2avp$. The trace condition makes $h_0$ traceless, and exact completion of squares gives

$$
L_j=\tfrac12\operatorname{Tr}h_0B_p(h_0)+\tfrac12(4a^2+bx^2)v^2+a|w|^2,
\quad
M_j=h_0-v[2ap+\mathcal K(Z)]-
\begin{pmatrix}0&a\bar w\\aw&2c\operatorname{Re}w\end{pmatrix}.
\tag{1126.9}
$$

The variables $h_0,v,w$ are independent; the common shift of $s,d$ has zero cost and residual. Inverting their cost forms yields (1126.7), with the exact inverse-BKM projection onto $\operatorname{Tr}h_0=0$ producing its first subtraction.

To prove (1126.8), let $u=1+z>0$ and use the real coordinate vector $d=(t_0,t_x,t_y,t_z)^{\mathsf T}$. Set

$$
G=\begin{pmatrix}1&x&0&z\\x&1&0&0\\0&0&1&0\\z&0&0&1\end{pmatrix}>0,
\quad V=(x,u,0,-x)^{\mathsf T},\quad W=(x,r^2+z,0,-x)^{\mathsf T}.
$$

Then $d^{\mathsf T}Gd=\operatorname{Tr}pD^2$. Direct expansion of (1126.7), or diagonalization of $\Omega_p$, gives

$$
Q_b=2G+\frac{2VV^{\mathsf T}}u+2uE_y
 -\frac{2bWW^{\mathsf T}}{u^2+bx^2}-2br^2E_y,
\qquad q(D)=d^{\mathsf T}Q_bd.
\tag{1126.10}
$$

In particular the scalar coordinate is retained. The underlying covariance identity is
$\operatorname{Tr}D\Omega_p(D)=t_0^2+2t_0(xt_x+zt_z)+\ell(t_x^2+t_y^2+t_z^2)+b(xt_x+zt_z)^2$, and
$\operatorname{Tr}D\mathcal K(Z)=b(-xzt_x+x^2t_z)$.

The logarithmic mean dominates the geometric mean:
$\operatorname{atanh}r\le r/\sqrt{1-r^2}$, as follows by comparing derivatives from zero. Hence

$$
0\le b\le b_g:=\frac1{1+\sqrt{1-r^2}}.
\tag{1126.11}
$$

On the $y$ coordinate, the gap $K(r)G-Q_b$ is exactly $2(r-z)\ge0$. Restrict the remaining matrices and vectors to coordinates $(t_0,t_x,t_z)$. Half that gap is

$$
\mathcal G_b=(1+r-br^2)G-\frac{VV^{\mathsf T}}u
 +\frac{bWW^{\mathsf T}}{u^2+bx^2}.
\tag{1126.12}
$$

This is matrix concave in $b$, since $b/(u^2+bx^2)$ is concave. It suffices to prove positivity at $0,b_g$. Put $\delta=1-r^2$, $d_0=u^2+x^2=2u-\delta$. Exact inversion gives

$$
V^{\mathsf T}G^{-1}V=d_0,\quad
V^{\mathsf T}G^{-1}W=d_0-\delta u,\quad
W^{\mathsf T}G^{-1}W=d_0-\delta u^2.
\tag{1126.13}
$$

At zero, the rank-one threshold is $d_0\le(1+r)u$, whose difference is exactly $(1-r)(r-z)\ge0$.

At $b=b_g$, write $\alpha=1+r-br^2>0$, $D_0=u^2+bx^2>0$. A rank-one Schur complement followed by Sherman–Morrison makes $\mathcal G_b\succeq0$ equivalent to

$$
P:=b(d_0-\delta u)^2-(d_0-\alpha u)
 [\alpha D_0+b(d_0-\delta u^2)]\ge0.
\tag{1126.14}
$$

The denominator cleared here is positive, since $d_0-\delta u^2=W^{\mathsf T}G^{-1}W\ge0$. To certify (1126.14) exactly, set
$r=2\eta/(1+\eta^2)$, $b_g=(1+\eta^2)/2$, $0<\eta<1$, and $y=(z+r)/(2r)\in[0,1]$. Polynomial division and expansion give

$$
P=(r-z)\{B_0(1-y)^2+2B_1y(1-y)+B_2y^2\},
\tag{1126.15}
$$

where, with common positive denominator $(1+\eta^2)^4$, the numerators of $B_0,B_1,B_2$ are respectively

$$
\begin{split}
&(1-\eta)^6(1+2\eta-\eta^2),\\
&(1-\eta)^2(1+\eta+3\eta^2+5\eta^3+3\eta^4+11\eta^5-7\eta^6-\eta^7),\\
&(1-\eta)(1+\eta)^3(1+2\eta^2-2\eta^3+5\eta^4+2\eta^5).
\end{split}
$$

All are nonnegative. For the middle numerator use
$11\eta^5-7\eta^6-\eta^7=3\eta^5+7\eta^5(1-\eta)+\eta^5(1-\eta^2)$; for the last use $2\eta^2-2\eta^3=2\eta^2(1-\eta)$. Thus (1126.14) holds. Concavity proves (1126.12) throughout the physical interval (1126.11). At $r=0$, directly $G=I$, $Q_b=\operatorname{diag}(2,4,4,2)$. This proves (1126.8). No numerical optimization or restriction to real tests is involved. $\square$

### 1126.3. The constrained full dual and the sharp coefficient

**Theorem 1126.2 (Sharp mixed conditional/interflag Hessian bound).** Every tangent in (1126.1) obeys

$$
\|M\|_1^2\le K(r)L.
\tag{1126.16}
$$

The coefficient is sharp after optimizing the orientation of $p$ at each fixed Bloch radius $r$, uniformly over all finite flag spaces and positive flag laws. Its sharp uniform value is the prior scalar constant

$$
K_*:=\max_{0\le r\le1}\left(2+2r+\frac{2r}{\operatorname{atanh}r}\right)
=5.05769147617487649477314308521642223554\ldots<\frac{16}3<6,
\tag{1126.17}
$$

with continuous endpoint values four. In particular the enlarged chart does not increase the scalar benchmark of §1079.2.

*Proof.* Let $T=T^*$ be one arbitrary test on the full physical space. Put $D=\Pi T=\bigoplus_jT_j$, $H=T-D$, and $\bar T=\sum_j\tau_jT_j$. In the independent coordinates (1126.9), (1126.1) is exactly zero weighted means for $h_{0,j},v_j,w_j$, modulo the immaterial common population shifts. Orthogonal projection in their common cost metric therefore gives the exact conditional dual

$$
q_{\rm diag}(T)=\sum_j\tau_jq(T_j-\bar T)
=\sum_j\tau_jq(T_j)-q(\bar T).
\tag{1126.18}
$$

This uses the common weighted-mean constraints, rather than optimizing the conditional branches independently.

For $j<k$, define
$\Omega_{jk}(S)=\int_0^1(\tau_jp)^sS(\tau_kp)^{1-s}\,ds$ and
$m_{jk}=m(\tau_j,\tau_k)$, where $m(v,w)=(v-w)/(\log v-\log w)$ is the logarithmic mean. Since $\Omega_{jk}(I)=m_{jk}p$, projection onto the full complex constraint $\operatorname{Tr}X_{jk}=0$ yields

$$
q_{\rm joint}(T)=q_{\rm diag}(T)
+4\sum_{j<k}\left[\operatorname{Tr}T_{jk}^*\Omega_{jk}(T_{jk})
 -m_{jk}|\operatorname{Tr}pT_{jk}|^2\right].
\tag{1126.19}
$$

This is exactly the squared dual of $(\operatorname{Tr}TM)^2/L$ on all of (1126.1). The factor four comes from pairing $2\operatorname{Re}\operatorname{Tr}T_{jk}^*X_{jk}$ with cost $\operatorname{Tr}X_{jk}^*B_{jk}(X_{jk})$. The projected representative is proportional to
$\Omega_{jk}(T_{jk})-m_{jk}(\operatorname{Tr}pT_{jk})p$; its trace is zero as a complex number. Thus both real and imaginary environment constraints are included.

For a contraction $T$, retain its single common covariance budget

$$
A=\operatorname{Tr}RD^2,\qquad V_{\rm off}=\operatorname{Tr}RH^2,
\qquad A+V_{\rm off}=\operatorname{Tr}RT^2\le1.
$$

The logarithmic mean is at most the arithmetic mean, so $\Omega_R\preceq J_R$ in the Hilbert–Schmidt quadratic forms. Dropping only the nonnegative projection deficit in (1126.19) gives
$q_{\rm off}(T)\le2\operatorname{Tr}H\Omega_R(H)\le2V_{\rm off}$.
Lemma 1126.1 and the exact centering in (1126.18) give

$$
\begin{split}
q_{\rm joint}(T)
&\le K(r)[A-\operatorname{Tr}p\bar T^2]+2V_{\rm off}\\
&=K(r)\operatorname{Tr}RT^2-[K(r)-2]V_{\rm off}
 -K(r)\operatorname{Tr}p\bar T^2
\le K(r).
\end{split}
\tag{1126.20}
$$

All terms concern the same full complex test. In particular no separately optimized trace norms are added. Trace duality now proves (1126.16). If $L=0$, (1126.9) and the faithful BKM metric imply $h_0=v=w=X=0$; hence $H_j=s_jp,d_j=s_j$. The finite paths are then products with the same moving flag law, so their loss and residual vanish identically.

For sharpness take two fair flags, $p=\operatorname{diag}(a,1-a)$, $a=(1+r)/2$, $s=d=0$, $w_+=-1,w_-=1$, $H_+=\left(\begin{smallmatrix}0&m\\m&0\end{smallmatrix}\right)$, $H_-=-H_+$, $m=\ell/2$, and $X=0$. All common constraints hold, and
$L=a+m$, $\|M\|_1=2(a+m)$, giving equality with $4a+4m=K(r)$. This is the older scalar equality profile of §1079.2, now shown optimal in the enlarged chart. If nonzero original complex interflag coherence is required, add any nonzero admissible complex block multiplied by a parameter tending to zero; continuity yields the same supremum. Equality is not asserted at a nonzero coherent perturbation.

Writing $r=\tanh v$, the unique positive maximizing root satisfies
$\sinh(2v)=2v(v+1)$. Uniqueness follows because
$(\sinh(2v)-2v)/(2v^2)$ is a strictly increasing positive power series from zero to infinity. It gives
$v_*=1.15230149385671252678\ldots$, $r_*=0.81851507927815725888\ldots$, and (1126.17). This scalar optimization is also inherited from §§1078.3,1079.2. The strict comparison with $16/3$ needs no decimal enclosure: $3^n\ge2n+1$ in the positive series gives $\operatorname{atanh}r\ge r/(1-r^2/3)$, hence $K(r)\le4+2r-2r^2/3<16/3$ for $r<1$. At the continuous endpoint $r=1$, $K=4$; compactness therefore gives $K_*<16/3$. $\square$

For every fixed positive-cost tangent, (1126.6) gives
$\lim_{t\to0}e_{t^4,t}^2/\Delta_{t^4,t}=\|M\|_1^2/L\le K_*$.
The first-order coefficient for $e/\sqrt\Delta$ is therefore $\sqrt{K_*}$. These statements retain both actual environment marginals, the original collapsing reference, every retained-qubit coordinate and all original interflag coherence. No uniform finite radius under changing flag dimension or spectral floors is claimed. Higher-order tangent degeneracies need their own expansion. Neither §1125's product-pinching hypotheses nor the unrestricted correlated $C(2)$ problem are removed by this boundary theorem.

### Verification and attribution for §1126

An independent Codex CLI reviewer checked the constrained dual against the original finite correlated chart and proved the sharp weighted budget. Its audit and physical replay have SHA-256 fingerprints bac6e52b57df7ee7e0703ccebbf5eaaaac359ae29a9ebee677241544c79c59e0 and 2ff4b633e6720526e5eec1628a03230851bacf335ea08d0cc0d7fd07a1f4eac7. A separate derivation of the Schur comparison checked its polynomial on the full square using a nonnegative array of Bernstein coefficients. The exact algebra replay for that comparison has SHA-256 fingerprint a206892bd2182296c0d6e496fd53e3032ba874f8834c77e12fce1f67f591f904. The scalar maximizing radius and diagonal equalities retain their attribution to Theory XVIII Theorem 1079.2.

## 追加锚（本行以下为增补区）

## 1127. Growing rare-count testing and reverse simulation on the matched NPT family

This append continues the actual family of Proposition 1125.2 and its noncommuting extension, at Theory `8f3882e78f341127857b37ffde30572b94f546d6`. Fix $a\in\{0,1/16\}$ and write

$$
\begin{gathered}
P_a=(I_2+aX)/2,\qquad
R_a=R_*+a(X\oplus X\oplus X)/6,\qquad U_a=\Pi R_a=P_a\otimes I_3/3,\\
\rho_{b,a}=(1-b)P_a\oplus bR_a,\qquad
\sigma_b=(1-b)Q\oplus b\Sigma,\qquad
Y_{b,a}=(1-b)P_a\oplus bS_a,\\
S_a=\sqrt\Sigma\,(Q^{-1/2}P_aQ^{-1/2}\otimes I_3)\sqrt\Sigma.
\end{gathered}
\tag{1127.1}
$$

Here $R_*,Q,\Sigma$ and the physical partial trace are exactly those of (1125.19)–(1125.21); $Y_{b,a}$ is the ordinary Petz return, while $\sigma_b$ is the reference. The actual source and reference retained marginals remain $P_a,Q$, and both environment marginals remain $\tau_b=\operatorname{diag}(1-b,b/3,b/3,b/3)$. The return's actual marginals are also retained: with $\kappa=(3\sqrt2+4+\sqrt{10})/24$,

$$
\operatorname{Tr}_E Y_{b,a}
=\begin{pmatrix}1/2&(1-b)a/2+ba\kappa\\(1-b)a/2+ba\kappa&1/2\end{pmatrix},\qquad
\operatorname{Tr}_H Y_{b,a}=\operatorname{diag}(1-b,3b/8,b/3,7b/24).
$$

The source remains faithful and NPT. The genuine loss is

$$
\Delta_{b,a}=D(\rho_{b,a}\Vert\sigma_b)-D(P_a\Vert Q)=bL_a,\qquad
L_a=D(R_a\Vert\Sigma)-D(P_a\Vert Q)
=L_0+D(R_a\Vert U_a)>0,
\tag{1127.2}
$$

where $L_0=\log(64/45)/6$. For the last identity, pinching splits the entropy, and $\operatorname{Tr}P_a\log Q_j$ is independent of $a$ because every $Q_j$ is diagonal and $P_a$ has fixed diagonal. Thus $L_{a=0}=L_0+L_{\rm coh}$ is precisely (1125.22). All logarithms are natural. Testing errors and simulation errors below use equal priors and half trace distance, respectively.

**Proposition 1127.1 (Exact binomial reduction gives the growing-count exponent).** For fixed faithful densities $A,B$ put

$$
q(A,B)=\min_{0\le s\le1}\operatorname{Tr}A^sB^{1-s},\qquad
r_k(A,B)=\frac12-\frac14\|A^{\otimes k}-B^{\otimes k}\|_1.
$$

For the common-core pair $(1-b)P\oplus bA,(1-b)P\oplus bB$, with normalized common $P$, its exact $N$-copy error is

$$
r_{N,b}(A,B)=\mathbb E[r_K(A,B)],\qquad K\sim\operatorname{Bin}(N,b).
\tag{1127.3}
$$

For every sequence $b\to0$, $Nb\to\infty$,

$$
\lim\frac{-\log r_{N,b}(A,B)}{Nb}=1-q(A,B).
\tag{1127.4}
$$

There is no condition on $Nb^2$. The same rate holds for the exact Poisson count experiment with mean $\mu\to\infty$, divided by $\mu$.

*Proof.* The common/rare pattern readout preserves both hypotheses. Conditional on $K=k$, discard the common $P$ registers and use the $k$-mark Helstrom test. Conversely restore common registers and uniformly place the ordered marks. These are the exact common channels of Theory XII Proposition 933.2, proving (1127.3) and physical attainment of its risk.

If $A\ne B$, faithfulness and strict Hilbert–Schmidt Cauchy–Schwarz give $0<q<1$. Set $\xi=-\log q$. The finite-dimensional quantum Chernoff theorem gives, for each $0<\varepsilon<\xi$, constants $c_\varepsilon,C_\varepsilon>0$ such that for every integer $k\ge0$,

$$
c_\varepsilon e^{-k(\xi+\varepsilon)}\le r_k(A,B)
\le C_\varepsilon e^{-k(\xi-\varepsilon)}.
$$

The constants absorb finitely many small $k$; each risk is positive by faithfulness. The exact binomial generating function therefore gives

$$
c_\varepsilon[1-b(1-e^{-\xi-\varepsilon})]^N
\le r_{N,b}(A,B)
\le C_\varepsilon[1-b(1-e^{-\xi+\varepsilon})]^N.
\tag{1127.5}
$$

Divide negative logarithms by $Nb$, use $-\log(1-bc)/b\to c$ and $Nb\to\infty$, then let $\varepsilon\downarrow0$. For Poisson counts use $\mathbb E[e^{-tK}]=\exp[-\mu(1-e^{-t})]$. If $A=B$, all risks are $1/2$ and the conclusions hold with $q=1$. This proves (1127.4) directly, without estimating an exponentially small risk by an absolute Poisson approximation. $\square$

**Theorem 1127.2 (Strict coherent advantage and exact reverse simulation exponent).** Let $r_{N,b,a}^{\rm coh}$ test $\rho_{b,a}^{\otimes N}$ against $Y_{b,a}^{\otimes N}$, and let $r_{N,b,a}^{\rm flag}$ be the optimal error after completely reading each environment flag, including arbitrary collective retained measurements. Set

$$
q_a^{\rm coh}=q(R_a,S_a),\qquad q_a^{\rm flag}=q(U_a,S_a).
$$

Then $0<q_a^{\rm coh}<q_a^{\rm flag}<1$. For every $b\to0$, $Nb\to\infty$,

$$
\frac{-\log r_{N,b,a}^{\alpha}}{Nb}\longrightarrow1-q_a^{\alpha}
\qquad(\alpha\in\{\mathrm{coh},\mathrm{flag}\}).
\tag{1127.6}
$$

Let $\mathsf E_{N,b,a}=(\rho_{b,a}^{\otimes N},Y_{b,a}^{\otimes N})$, let $\mathsf F_{N,b,a}$ be its fully flag-read experiment, and define the reverse deficiency by

$$
\delta_{N,b,a}=\inf_{\Lambda\ {\rm CPTP}}
\max_{i=0,1}\frac12\|\Lambda(F_i)-E_i\|_1.
$$

The forward deficiency is zero, and the finite bounds and reverse exponent are

$$
\begin{gathered}
r_{N,b,a}^{\rm flag}-r_{N,b,a}^{\rm coh}
\le\delta_{N,b,a}\le2r_{N,b,a}^{\rm flag},\\
\lim\frac{-\log\delta_{N,b,a}}{Nb}=1-q_a^{\rm flag},\qquad
\lim\frac{-\log\delta_{N,b,a}}{N\Delta_{b,a}}
=\frac{1-q_a^{\rm flag}}{L_a}.
\end{gathered}
\tag{1127.7}
$$

A common physical test-and-prepare channel attains this exponent. These bounds identify the asymptotic exponent, not the exact finite optimal deficiency.

*Proof.* Each $S_a$ is faithful and flag block diagonal. Its three block traces are exactly $3/8,1/3,7/24$: the diagonal entries are those of $S_*$ because $Q,Q_j$ are diagonal and $P_a$ has unchanged diagonal. Thus $S_a\ne U_a$, whose block traces are all $1/3$.

For $0<s<1$, the positive-matrix resolvent formula gives

$$
U_a^s-\Pi(R_a^s)
=\frac{\sin\pi s}{\pi}\int_0^\infty t^s
\left[\Pi((R_a+tI)^{-1})-(U_a+tI)^{-1}\right]dt.
\tag{1127.8}
$$

The integral converges. In each flag block, the compressed inverse is the inverse Schur complement and dominates the inverse of the diagonal block. The integrand is therefore positive semidefinite. Since $R_a$ has a nonzero off-diagonal flag block, at least one Schur correction is nonzero for every $t>0$. Hence (1127.8) is nonzero. Pairing with the faithful flag-diagonal $S_a^{1-s}$ proves

$$
\operatorname{Tr}R_a^sS_a^{1-s}
<\operatorname{Tr}U_a^sS_a^{1-s}\qquad(0<s<1).
\tag{1127.9}
$$

The faithful distinct pair $U_a,S_a$ has endpoint coefficients one and an interior coefficient less than one, so a minimizing $s$ is interior. Evaluating (1127.9) there proves the strict Chernoff comparison. At $a=0$ it is also visible explicitly:

$$
\operatorname{Tr}R_*^sS_*^{1-s}
=\left[\frac13(5/12)^s+\frac23(1/24)^s\right]\sum_i(S_*)_{ii}^{1-s}
<(1/6)^s\sum_i(S_*)_{ii}^{1-s},
$$

by strict scalar Jensen. Proposition 1127.1 now proves (1127.6) and $r^{\rm coh}/r^{\rm flag}\to0$ exponentially at speed $Nb$.

Actual flag pinching gives zero forward deficiency. Pull the optimal coherent binary effect back through any proposed reverse channel. Each conditional error changes by at most its corresponding half trace distance, so $r^{\rm flag}\le r^{\rm coh}+\max_i\|\Lambda(F_i)-E_i\|_1/2$. This proves the lower bound in (1127.7), even for channels mixing count patterns. For the upper bound perform the flag experiment's optimal equal-prior test and prepare the corresponding actual coherent $N$-copy hypothesis. Its two conditional test errors $e_i$ obey $\max_i e_i\le2r^{\rm flag}$. The prepared output under label $i$ is $(1-e_i)E_i+e_iE_{1-i}$, with half trace error at most $e_i$. This is one CPTP channel for both labels, acting on the whole readout output. Together with the lower bound and $r^{\rm coh}/r^{\rm flag}\to0$, it proves the exponent for both the optimum and this channel. Finally use the unchanged identity $N\Delta_{b,a}=NbL_a$. The coherent and flag testing rates at that same loss scale are respectively $(1-q_a^{\rm coh})/L_a$ and $(1-q_a^{\rm flag})/L_a$. $\square$

**Proposition 1127.3 (Exact cubic and first small-count penalty).** For $d>0$ let $\ell(d)$ be the unique positive root of

$$
z^3-(d^2+3/64)z-1/256=0.
\tag{1127.10}
$$

On the unperturbed marks,

$$
n_1:=\|R_*-S_*\|_1=2[\ell(1/24)+\ell(1/12)]>1,\qquad
m_1:=\|U_*-S_*\|_1=1/4.
\tag{1127.11}
$$

For the Poisson risk penalty $G_a(\lambda)$ of Proposition 1125.3 and its modified marks,

$$
\begin{gathered}
G_0(\lambda)\ge\frac{n_1-1/4}{4}\lambda e^{-\lambda},\qquad
G_0(\lambda)=\frac{n_1-1/4}{4}\lambda+O(\lambda^2),\\
\frac{n_1-1/4}{4}>\frac3{16},\qquad
G_{1/16}(\lambda)\ge\frac{n_1-1/2}{4}\lambda e^{-\lambda}
>\frac18\lambda e^{-\lambda}\quad(\lambda>0).
\end{gathered}
\tag{1127.12}
$$

*Proof.* Reorder the six coordinates into $(0,3,4)$ and $(1,2,5)$ and rephase the second group by $\operatorname{diag}(1,1,-1)$. Then $R_*-S_*$ is the direct sum of two real symmetric blocks with off-diagonal entries $1/8$ and diagonals $(d,0,-d)$, up to reversal, for $d=1/24,1/12$. Each has trace zero, squared trace $2d^2+6/64$ and determinant $1/256$. Its characteristic polynomial is (1127.10); explicitly these are $z^3-7z/144-1/256$ and $z^3-31z/576-1/256$. Hermiticity, positive determinant and zero trace imply exactly one positive eigenvalue and two negative ones. Thus each block has trace norm twice its positive root. The polynomial at $z=1/4$ is $-d^2/4<0$, so each positive root exceeds $1/4$. This proves (1127.11).

For every $k$, pinching gives $n_k\ge m_k$, so retaining only the $k=1$ term in the exact Poisson penalty of (1125.27) proves the first lower bound. The bounded conditional penalties and the $k\ge2$ probability $O(\lambda^2)$ give its exact derivative at zero. Also $\|R_a-R_*\|_1=a$, $\|U_a-U_*\|_1=a$, and $\|S_a-S_*\|_1\le a$ by trace contraction of the actual rare recovery map. Hence

$$
\|R_a-S_a\|_1-\|U_a-S_a\|_1\ge n_1-1/4-4a.
$$

Set $a=1/16$ and again retain the one-count term. At fixed original loss budget $N\Delta_{b,a}\to\Lambda$, the intensity in these formulas is $\lambda=\Lambda/L_a$, using the full coherent loss. $\square$

### Explicit separation of the two growing-count exponents

At $a=0$, each diagonal overlap $U_i^sS_i^{1-s}$ is at least $\min\{U_i,S_i\}$. Consequently $q_0^{\rm flag}\ge1-\|U-S\|_1/2=7/8$. Evaluate the coherent coefficient at $s=1/2$ and use $\sum_i\sqrt{S_i}\le\sqrt6$. This gives
$$
q_0^{\rm coh}\le\frac{1+\sqrt{5/2}}3<\frac78 .
$$

The last comparison follows from $5/2<(13/8)^2$. Thus the explicit positive gap $7/8-(1+\sqrt{5/2})/3$ bounds the rate improvement from below in units of $Nb$. Divide by $L_{a=0}=D(R_*\Vert\Sigma)-D(P\Vert Q)$ for the genuine loss scale.

### Attribution and scope for §1127

The common-core count reduction is Theory XII Proposition 933.2, with antecedents in I §69 and V §386. Strict noncommuting Poisson risk gaps and small-intensity derivatives already occur in V §387, and testing lower bounds for reverse simulation in V §388. The two-sided deficiency argument and exact large-intensity reverse exponents already occur for different physical families in III §§249–250 and VIII §§648–649. Their intensity exponents follow a fixed-intensity physical limit. Here the exact binomial identity proves the simultaneous limit for every $b\to0$, $Nb\to\infty$ on the specific matched NPT family of §1125, with fixed marks and the original physical loss. The exact rare-block cubic supplies its sharper small-count coefficient. These are repository-derived applications, with no general-method or literature-priority claim.

The quantum Chernoff input is the standard finite-dimensional theorem of [Audenaert et al., quant-ph/0610027](https://arxiv.org/abs/quant-ph/0610027) and [Nussbaum–Szkoła, quant-ph/0607216](https://arxiv.org/abs/quant-ph/0607216), already used in XIX §1098. Local library overlap includes `FiniteDeficiencyRiskTransfer` for classical bounded-loss risk transport; that result does not supply the quantum asymptotics proved here. This append follows independent direct proof review and exact $6\times6$ matrix and $3\times3$ polynomial replay. It asserts an unrestricted common CPTP reverse simulation exponent for this binary family; it makes no claim of exact finite optimal deficiency, an environment-only decoder, or a global Petz coefficient.

## 追加锚（本行以下为增补区）

## 1128. Noncommuting common-base reference collapse with matched original marginals

This section extends the chart of §1126 by allowing coherence between environmental eigenvectors in the original reference. All spaces are finite dimensional, traces are ordinary, logarithms are natural, and trace norms are unhalved. The scalar weighted-test lemma and equality coefficient are inherited from §1126 and XVIII Theorem 1079.2. The conclusions below are fixed-instance boundary Hessian statements.

Write
$$
p=\begin{pmatrix}a&c\\c&b\end{pmatrix}>0,\quad a+b=1,\quad c\ge0,
\qquad \tau>0,\quad \operatorname{Tr}\tau=1,
$$
$$
r=\sqrt{(2a-1)^2+4c^2}<1,\qquad
K(r)=2+2r+\frac{2r}{\operatorname{atanh}r},\quad K(0)=4,
\qquad m(x,y)=\int_0^1x^s y^{1-s}\,ds.
$$
A retained diagonal unitary puts every faithful qubit in this form without restricting the complex reference or source coordinates. Put $B_A=\mathrm D\log_A$, $\Omega_A=B_A^{-1}$ and $J_\tau=\mathrm D\sqrt{\tau}$. Thus $\Omega_A(V)=\int_0^1A^sVA^{1-s}\,ds$ and, with $T=\sqrt\tau$, $TJ_\tau(V)+J_\tau(V)T=V$.

### 1128.1. The physical paths, Schur logarithm and exact gauge

**Theorem 1128.1 (Actual marginal-matched collapse).** Fix $p,\tau$, Hermitian traceless $S,D$, arbitrary complex traceless $W$, and $H=H^*$ satisfying
$$
\operatorname{Tr}_E H=0,\qquad \operatorname{Tr}_B H=D.
$$
For $\epsilon>0$ define
$$
\begin{split}
A(t)=\tau+tS,\quad B(t)=\tau+tD,\quad
C_\epsilon=\frac{\epsilon^2(S-D)}{1+\epsilon^2},\quad R=p\otimes\tau,\\
\rho_{\epsilon,t}=R+t(H+p\otimes C_\epsilon),\qquad
\sigma_{\epsilon,t}=\frac1{1+\epsilon^2}
 \begin{pmatrix}\epsilon^2 A(t)&\epsilon tW^*\\\epsilon tW&B(t)\end{pmatrix},
\qquad Q_\epsilon=\frac{\operatorname{diag}(\epsilon^2,1)}{1+\epsilon^2}.
\end{split}
\tag{1128.1}
$$
These are faithful density matrices on one fixed sufficiently small $t$-interval, uniformly in $\epsilon>0$, and exactly
$$
\operatorname{Tr}_E\rho_{\epsilon,t}=p,\qquad
\operatorname{Tr}_E\sigma_{\epsilon,t}=Q_\epsilon,\qquad
\operatorname{Tr}_B\rho_{\epsilon,t}=\operatorname{Tr}_B\sigma_{\epsilon,t}
=\tau+t(D+C_\epsilon).
\tag{1128.2}
$$
The last identity includes every off-diagonal environmental entry. Use the actual ordinary return and loss
$$
Y_{\epsilon,t}=\sqrt{\sigma_{\epsilon,t}}
 (Q_\epsilon^{-1/2}pQ_\epsilon^{-1/2}\otimes I)
 \sqrt{\sigma_{\epsilon,t}},\qquad
\Delta_{\epsilon,t}=D(\rho_{\epsilon,t}\Vert\sigma_{\epsilon,t})-D(p\Vert Q_\epsilon).
$$
Here $\operatorname{Tr}Y_{\epsilon,t}=1$; equality with either original marginal of the return is not required.

Set $U=J_\tau(S)$, $V=J_\tau(D)$ and
$$
\begin{split}
L={}&\tfrac12\operatorname{Tr}HB_R(H)
 -\operatorname{Tr}H_{00}B_\tau(S)-\operatorname{Tr}H_{11}B_\tau(D)\\
 &+\tfrac a2\operatorname{Tr}SB_\tau(S)
  +\tfrac b2\operatorname{Tr}DB_\tau(D)
  +a\operatorname{Tr}W^*\tau^{-1}W,\\
F_{00}={}&aS,\qquad
F_{01}=c(UT+TV)+aTW^*T^{-1},\qquad F_{10}=F_{01}^*,\\
F_{11}={}&bD+c(T^{-1}WT+TW^*T^{-1}),\qquad M=H-F.
\end{split}
\tag{1128.3}
$$
Along $\epsilon=t^4$, for $t\ne0$ tending to zero,
$$
\Delta_{t^4,t}=t^2L+o(t^2),\qquad
\rho_{t^4,t}-Y_{t^4,t}=tM+o(t).
\tag{1128.4}
$$
Both $L$ and $M$ are unchanged by
$$
(H,S,D,W)\longmapsto(H-p\otimes D,S-D,0,W).
\tag{1128.5}
$$
They have $L\ge0$, with $L=0$ precisely when $H=p\otimes D$, $S=D$, $W=0$. In that case the finite paths are products with the same environmental density, and their loss and residual vanish identically.

*Proof.* The partial traces of (1128.1) give (1128.2) and normalization directly. Reference positivity follows from $B(t)>0$ and
$$
A_{\rm eff}(t)=\tau+tS-t^2W^*B(t)^{-1}W>0.
$$
These matrices have fixed positive floors for small $|t|$. The source stays in a fixed positive neighborhood of $R$, since $C_\epsilon$ is uniformly bounded.

For the unnormalized reference write its square root as
$\left(\begin{smallmatrix}\epsilon X&\epsilon Z^*\\\epsilon Z&V_\epsilon\end{smallmatrix}\right)$.
Its equations are
$$
X^2+Z^*Z=A,\qquad Z^*V_\epsilon+\epsilon XZ^*=tW^*,\qquad
V_\epsilon^2+\epsilon^2ZZ^*=B.
$$
At $\epsilon=0$, solve successively for $V_\epsilon=\sqrt B$, $Z=tB^{-1/2}W$, $X=\sqrt{A_{\rm eff}}$. The linearized equations are invertible in that order, using the positive Sylvester operators for $V_\epsilon$ and $X$. The implicit function theorem, on a small closed $t$-interval, gives a uniform $O(\epsilon)$ error and therefore
$$
\sqrt{\sigma_{\epsilon,t}}(Q_\epsilon^{-1/2}\otimes I)
=\begin{pmatrix}\sqrt{A_{\rm eff}(t)}&0\\
 tB(t)^{-1/2}W&\sqrt{B(t)}\end{pmatrix}+O(\epsilon).
\tag{1128.6}
$$
In particular the order is $B^{-1/2}W$.

The low spectral subspace is the graph of $-\epsilon B^{-1}tW+O(\epsilon^3)$. Its orthonormal compression is $\epsilon^2[A_{\rm eff}+O(\epsilon^2)]$; the high compression is $B+O(\epsilon^2)$. The orthonormalizing unitary is $I+O(\epsilon)$. Positive floors and functional calculus on these separated clusters imply
$$
\log\bigl((1+\epsilon^2)\sigma_{\epsilon,t}\bigr)
=\operatorname{diag}(2\log\epsilon\,I+\log A_{\rm eff},\log B)
 +O(\epsilon(1+|\log\epsilon|)).
\tag{1128.7}
$$
The scalar normalization cancels that of $Q_\epsilon$. The divergent term cancels exactly because $\operatorname{Tr}\rho_{00}=a$. The finite source correction is $O(|t|\epsilon^2)$. Hence the loss differs by $o(t^2)$, at $\epsilon=t^4$, from
$$
\operatorname{Tr}(R+tH)\log(R+tH)-\operatorname{Tr}p\log p
-\operatorname{Tr}\bigl[(R+tH)_{00}\log A_{\rm eff}+(R+tH)_{11}\log B\bigr].
$$
Use $\operatorname{Tr}\tau B_\tau(X)=\operatorname{Tr}X$ and
$\operatorname{Tr}\tau\,\mathrm D^2\log_\tau[X,X]=-\operatorname{Tr}XB_\tau(X)$.
The latter follows by differentiating the former identity at $\tau$ in direction $X$. Taylor expansion gives exactly (1128.3). Expansion of (1128.6) gives $F$ and (1128.4).

For the gauge use $B_R(p\otimes D)=I\otimes B_\tau(D)$ and $H_{00}+H_{11}=D$ in the cost. In the return derivative a common increment $D$ of $S,D$ adds exactly $p\otimes D$, by $TJ_\tau(D)+J_\tau(D)T=D$.
After gauging, put $A=H_{00}=-H_{11}$ and $\|X\|_B^2=\operatorname{Tr}XB_\tau(X)$ for Hermitian $X$. Retained pinching and BKM monotonicity give
$$
L=\tfrac12\left[\operatorname{Tr}HB_R(H)-(a^{-1}+b^{-1})\|A\|_B^2\right]
 +\frac{\|A-aS\|_B^2}{2a}+\frac{\|A\|_B^2}{2b}
 +a\|\tau^{-1/2}W\|_{\rm HS}^2.
\tag{1128.8}
$$
Every term is nonnegative, and equality forces $A=S=W=H=0$. Undoing the gauge gives the stated product paths. $\square$

### 1128.2. Exact complex-pair dual and its physical representative

Work in the $D=0$ gauge and an eigenbasis $\tau=\operatorname{diag}(\tau_j)$. Define the scalar real space $u=(A,s,w)$, where $A=A^*$, $\operatorname{Tr}A=0$, $s\in\mathbb R$, $w\in\mathbb C$, with
$$
\begin{split}
\lambda_p(u)&=\tfrac12\operatorname{Tr}AB_p(A)-sA_{00}+\tfrac a2s^2+a|w|^2,\\
N_p(u)&=A-\begin{pmatrix}as&cs/2+a\bar w\\cs/2+aw&2c\operatorname{Re}w\end{pmatrix},\\
q_p(D)&=\sup_{u\ne0}\frac{(\operatorname{Tr}DN_p(u))^2}{\lambda_p(u)}
\le K(r)\operatorname{Tr}pD^2\qquad(D=D^*).
\end{split}
\tag{1128.9}
$$
The last inequality is exactly Lemma 1126.1, including scalar and imaginary test coordinates, after its common-shift gauge. Let $\mathcal R_p(D)$ be its Riesz vector: for the real polarization $\lambda_p(u,v)$,
$\lambda_p(\mathcal R_p(D),u)=\operatorname{Tr}DN_p(u)$. It has cost and paired value $q_p(D)$ and is real linear in $D$. Positivity follows also from (1128.8) without the global mean constraints.

For one pair $j<k$, put $x=\tau_j$, $y=\tau_k$. In environment-first order write
$$
H_{jk}=X=\begin{pmatrix}h&z\\q&-h\end{pmatrix},\qquad
S_{jk}=s,\quad W_{jk}=w,\quad \overline{W_{kj}}=v,
\qquad \xi=(h,z,q,s,w,v)\in\mathbb C^6.
$$
Here $w,v$ are independent. Let $p_i,u_i$ be a spectral resolution of $p$, and define
$$
\mathcal B_{x,y}(X)=\sum_{i,l}
 \frac{\langle u_i,Xu_l\rangle}{m(p_i x,p_l y)}u_i u_l^*,\qquad
\alpha=\frac{\sqrt x}{\sqrt x+\sqrt y},\quad\beta=1-\alpha.
$$
The pair cost and residual are precisely
$$
\begin{split}
L_{xy}&=\operatorname{Tr}X^*\mathcal B_{x,y}(X)
-\frac{2\operatorname{Re}(\bar h s)}{m(x,y)}
+\frac{a|s|^2}{m(x,y)}+\frac{a|w|^2}{x}+\frac{a|v|^2}{y},\\
M_{xy}&=X-\begin{pmatrix}
as&c\beta s+a\sqrt{x/y}\,v\\
c\alpha s+a\sqrt{y/x}\,w&c(\sqrt{y/x}\,w+\sqrt{x/y}\,v)
\end{pmatrix}.
\end{split}
\tag{1128.10}
$$
The denominator is $m(p_i\tau_j,p_l\tau_k)$, rather than a product of two means.

For an explicit inverse set $E_0=\operatorname{diag}(1,-1)$, $E_1=|0\rangle\langle1|$, $E_2=|1\rangle\langle0|$. The real symmetric matrix $G=G(p;x,y)>0$ has
$$
G_{uv}=\operatorname{Tr}E_u^*\mathcal B_{x,y}(E_v)\ (0\le u,v\le2),\quad
G_{03}=G_{30}=-1/m(x,y),\quad G_{33}=a/m(x,y),\quad G_{44}=a/x,\quad G_{55}=a/y,
$$
with all remaining entries zero. Define
$$
\begin{gathered}
O_0=E_0,\quad O_1=E_1,\quad O_2=E_2,\quad
O_3=-\begin{pmatrix}a&c\beta\\c\alpha&0\end{pmatrix},\\
O_4=-\begin{pmatrix}0&0\\a\sqrt{y/x}&c\sqrt{y/x}\end{pmatrix},\qquad
O_5=-\begin{pmatrix}0&a\sqrt{x/y}\\0&c\sqrt{x/y}\end{pmatrix},\\
\ell_u(Z)=\operatorname{Tr}O_u^*Z,\qquad
q_{xy}(Z)=4\ell(Z)^*G^{-1}\ell(Z).
\end{gathered}
\tag{1128.11}
$$
Thus $L_{xy}=\xi^*G\xi$, $M_{xy}=\sum_u\xi_uO_u$, and $q_{xy}$ is the exact squared dual of $2\operatorname{Re}\operatorname{Tr}Z^*M_{xy}$. Its Riesz vector is $\xi=2G^{-1}\ell(Z)$, with cost and paired value both $q_{xy}(Z)$. Strict positivity of $G$ follows by embedding a single pair in (1128.8). Hermitian assembly places $X,X^*$ in source blocks $jk,kj$, and $Z,Z^*$ in test blocks $jk,kj$; it does not replace $X$ or $Z$ by its Hermitian part.

**Proposition 1128.2 (Exact full dual and marginal-preserving Riesz assembly).** For every full Hermitian test $T$, with environmental $2\times2$ blocks $T_{jk}$ and $\bar T=\sum_j\tau_jT_{jj}$, the exact squared dual on all gauge-reduced admissible tangents is
$$
Q_{p,\tau}(T)=\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)
 +\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk}).
\tag{1128.12}
$$
If $n=\dim E\ge2$, in particular
$$
\sup_{(H,S,W)\ne0}\frac{\|M\|_1^2}{L}
=\max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T),
\tag{1128.13}
$$
where the left side has $\operatorname{Tr}_EH=\operatorname{Tr}_BH=0$ and $\operatorname{Tr}S=\operatorname{Tr}W=0$. For $n=1$ the gauge-reduced tangent space is zero and $Q=0$.

*Proof.* The BKM cost splits orthogonally into diagonal environmental modes and unordered pairs, giving (1128.10). For diagonal modes rescale $(H_{jj},S_{jj},W_{jj})$ by $\tau_j$. All six real scalar coordinates then have the same cost $\lambda_p$ and zero weighted means. Their exact projection subtracts the common Riesz vector at $\bar T$, yielding
$\sum_j\tau_jq_p(T_{jj}-\bar T)=\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)$.

Explicitly put $(A_j,s_j,w_j)=\mathcal R_p(T_{jj}-\bar T)$ and set
$$
H_{jj}=\tau_jA_j,\quad S_{jj}=\tau_js_j,\quad W_{jj}=\tau_jw_j.
$$
For each $j<k$ use $\xi=2G^{-1}\ell(T_{jk})$, set $H_{jk}=X$, $H_{kj}=X^*$, $S_{jk}=s$, $S_{kj}=\bar s$, $W_{jk}=w$, $W_{kj}=\bar v$. Real linearity of $\mathcal R_p$ gives $\sum_j\tau_j(A_j,s_j,w_j)=0$. Every $X$ and $A_j$ has retained trace zero. Consequently both partial traces of $H$ vanish, $S$ is Hermitian traceless and $W$ is complex traceless. These are the actual constraints, including their imaginary components.

The assembled vector has $L=Q_{p,\tau}(T)$ and $\operatorname{Tr}TM=Q_{p,\tau}(T)$. This proves exactness, and finite-dimensional trace duality proves (1128.13). Unitary changes within a degenerate eigenspace merely change these coordinates and preserve the full form. $\square$

### 1128.3. Two bounded cases and the sharp universal coefficient

**Theorem 1128.3 (Diagonal retained state, or tracial environment).** All tangents in Theorem 1128.1 obey
$$
\|M\|_1^2\le K(r)L
\tag{1128.14}
$$
if either $c=0$ with arbitrary faithful $\tau$, or $\tau=I_n/n$ with arbitrary faithful $p$. In the first case the stronger proved coefficient is
$$
\|M\|_1^2\le C_a L,\qquad
C_a=\begin{cases}4a+4m(a,b),&a\ge b,\\2+4a,&a\le b.\end{cases}
\tag{1128.15}
$$
For $L>0$ these are bounds on the limits of the actual finite ratios $\|\rho_{t^4,t}-Y_{t^4,t}\|_1^2/\Delta_{t^4,t}$. At every $0\le r<1$, $K(r)$ is attained in the tracial-environment class by $p=\operatorname{diag}((1+r)/2,(1-r)/2)$. For that same fixed $p$ it is a supremum over varying faithful environments even under $[\tau,W]\ne0$ at every approximant. This does not assert sharpness at every individually fixed nontracial $\tau$ or coherent $p$.

*Proof for diagonal $p$.* Gauge $D=0$ and write
$$
H=\begin{pmatrix}A&Z^*\\Z&-A\end{pmatrix},\quad
V_0=A-aS,\quad V_1=-A,\quad
M=\begin{pmatrix}V_0&C^*\\C&V_1\end{pmatrix},\quad C=Z-a\tau^{-1/2}W\tau^{1/2}.
$$
Completion of squares gives exactly
$$
L=\frac{\|V_0\|_B^2}{2a}+\frac{\|V_1\|_B^2}{2b}
 +\sum_{ij}\frac{|Z_{ij}|^2}{m(b\tau_i,a\tau_j)}
 +a\sum_{ij}\frac{|W_{ij}|^2}{\tau_i}.
$$
For one Hermitian contraction $T=\left(\begin{smallmatrix}T_0&U^*\\U&T_1\end{smallmatrix}\right)$, dropping only linear trace constraints bounds its squared dual by
$$
2a\operatorname{Tr}T_0\Omega_\tau(T_0)+2b\operatorname{Tr}T_1\Omega_\tau(T_1)
+4\sum_{ij}m(a\tau_j,b\tau_i)|U_{ij}|^2
+4a\sum_{ij}\tau_j|U_{ij}|^2.
$$
Set $c_0=\operatorname{Tr}\tau U^*U$, $c_1=\operatorname{Tr}\tau UU^*$. Both belong to $[0,1]$. The contraction block inequalities, $m(x,y)\le(x+y)/2$, and joint concavity and homogeneity of $m$ bound this dual by
$$
2+2(ac_0-bc_1)+4m(ac_0,bc_1).
\tag{1128.16}
$$
The mean bound here is $\sum m(a\tau_j,b\tau_i)|U_{ij}|^2\le m(ac_0,bc_1)$, obtained also by integrating weighted Hölder. The expression increases in $c_0$, so set $c_0=1$. As a function of $y=bc_1$, its derivative is $-2+4\partial_y m(a,y)$, nonnegative for $y\le a$ and nonpositive for $y\ge a$. Its maximum is (1128.15). For $a\ge b$, $C_a=K(2a-1)$; for $a\le b$, $C_a\le4\le K(|2a-1|)$. Trace duality proves the assertions.

*Proof for tracial $\tau$.* When $x=y$, the involution
$$
(X,s,w,v)\longmapsto(X^*,\bar s,\bar v,\bar w)
$$
preserves the pair cost and takes the residual to its adjoint. Its fixed real sector has $X=X^*$, $s\in\mathbb R$, $v=\bar w$ and cost $2\lambda_p/x$; its residual is $N_p$. The anti-fixed sector is $i$ times that sector, and the sectors are orthogonal for the real cost. Hence, for $Z=A+iB$ with $A,B$ Hermitian,
$$
q_{xx}(Z)=2x[q_p(A)+q_p(B)]
\le xK(r)\operatorname{Tr}p(ZZ^*+Z^*Z).
\tag{1128.17}
$$
This includes every complex pair direction. Apply (1128.9) to the centered diagonal blocks in (1128.12), and (1128.17) to its pairs. For $\tau=I_n/n$ and a single full contraction,
$$
Q_{p,\tau}(T)\le K(r)\left[\operatorname{Tr}(p\otimes\tau)T^2-\operatorname{Tr}p\bar T^2\right]\le K(r).
$$
Proposition 1128.2 proves (1128.14).

*Sharpness and genuinely noncommuting finite references.* Fix $a=(1+r)/2$, $b=1-a$, $m=m(a,b)$ and $p=\operatorname{diag}(a,b)$. At $\tau=I_2/2$, choose $S=D=0$, $W=X_E/2$, $H=-mX_B\otimes X_E/2$. Then $L=a+m$, $\|M\|_1=2(a+m)$, giving $4(a+m)=K(r)$. An environmental unitary identifies this with the older fair-phase equality.

For $0<\delta<1/2$ instead use $\tau_\delta=\operatorname{diag}(u,v)$, $u=1/2+\delta$, $v=1/2-\delta$, with the same tangents. Both original environment marginals are exactly $\tau_\delta$, whereas $[\tau_\delta,W]\ne0$. The reference is positive for $|t|<2\sqrt{uv}$ and the source for $|t|m/2<bv$. Directly
$$
L_\delta=\frac{m^2}{4}\left[\frac1{m(bu,av)}+\frac1{m(bv,au)}\right]
+\frac a4\left(\frac1u+\frac1v\right),\qquad
\|M_\delta\|_1=2m+a\left(\sqrt{u/v}+\sqrt{v/u}\right).
$$
These tend to $a+m$ and $2(a+m)$ as $\delta\to0$. One explicit sequence is $t_n=\delta_n=b/[8(n+1)]$, $n\ge1$, $\epsilon_n=t_n^4$. All its states are faithful. The preceding local estimates are uniform on this compact neighborhood of $I_2/2$, so its actual finite ratios tend to $K(r)$. $\square$

### 1128.4. A false pair budget and the exact remaining obstruction

**Proposition 1128.4 (Failure of the pairwise weighted extension).** The proposed shortcut
$$
q_{xy}(Z)\le K(r)\,[x\operatorname{Tr}pZZ^*+y\operatorname{Tr}pZ^*Z]
\tag{1128.18}
$$
is false, even at $p=I_2/2$. Take $x=1/10$, $y=9/10$, $Z=|1\rangle\langle0|$. Formula (1128.11) gives exactly
$$
q_{xy}(Z)=4[m(9/20,1/20)+9/20]
=\frac95+\frac8{5\log9}>2,
\qquad x\operatorname{Tr}pZZ^*+y\operatorname{Tr}pZ^*Z=\tfrac12.
\tag{1128.19}
$$
The strict inequality follows from $\log9<8$, while $K(0)=4$.

Its full Hermitian pair test has norm one. With $m_*=m(9/20,1/20)$ its Riesz tangent has $X=2m_*|1\rangle\langle0|$, $s=0$, $W_{jk}=-2\sqrt{xy}=-3/5$, $W_{kj}=0$, all diagonal modes zero. Assemble $X,X^*$ as in Proposition 1128.2. All original marginal constraints hold, and
$$
L=\|M\|_1=q_{xy}(Z),\qquad \frac{\|M\|_1^2}{L}=q_{xy}(Z)<4.
$$
For example $\log9>2$ proves the last strict inequality. Thus the false budget has an actual physical Riesz tangent, but supplies no violation of Theorem 1128.3. Restricting $Z$ to be Hermitian misses the failure: at $Z=X$ Pauli, $q_{xy}(Z)=2+16/(5\log9)<4$, with weighted budget one.

For general coherent $p$ and nontracial $\tau$, the exact live question is
$$
\max_{T=T^*,\,-I\le T\le I}
\left\{\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)
 +4\sum_{j<k}\ell(T_{jk})^*G(p;\tau_j,\tau_k)^{-1}\ell(T_{jk})\right\}
\ \le\ K(r).
\tag{1128.20}
$$
No outcome for (1128.20) is asserted here. It is equivalent to the fixed-$p,\tau$ Hessian bound by (1128.13). A strict violation supplies an admissible Riesz vector with $L=Q$, $\operatorname{Tr}TM=Q$ and $\|M\|_1^2/L\ge Q>K(r)$. Inserting that fixed vector in (1128.1), with any desired fixed $D$ restored by (1128.5), gives strict finite physical violations for sufficiently small nonzero $t$. The failed shortcut (1128.18) does not establish such a violation.

### Attribution, antecedent correction and scope

The comparison uses Theory `848ad96e9694eb20f394e0378a319afa109dfa3b` and main `afdc9ccd278f7cfd67a5a18f18b44399e9dfad2c`. XVII §1040 treats a common base commuting with its tracial perturbation algebra; §§1041–1043 treat separated noncommuting diagonal reference blocks with their stated differential or spectral conditions. Their common row/column budget is reused above. The diagonal bound is also a matched-marginal specialization of the corrected §1042 coefficient, choosing its actual diagonal blocks to be $A(t),B(t)$ and swapping retained order. XX §1126 supplies the exact scalar covariance, its centering, and the source-only complex interflag projection. The new reference-pair modes, their marginal-preserving full inverse dual, and the tracial amplification above extend those calculations; neither the scalar constant nor its optimized value is new.

For clarity, in the populations $(p_0,q_0)$ of XVII §§1042–1043, their displayed formula $4[q_0+m(\min(p_0,q_0),q_0)]$ omits the unused diagonal budget when $p_0>q_0$. Their own optimization and lower witnesses give instead $4[q_0+m(p_0,q_0)]$ for $p_0\le q_0$, and $2+4q_0$ for $p_0\ge q_0$. The proof of (1128.15) computes the optimization directly and does not invoke that erroneous displayed formula.

At the main pin, `PetzProjectedHessian`, `PetzWeightedHessianOptimum` and `PetzDiagonalBKMOptimum` supply weighted constrained-coordinate antecedents. `NoncommutingQubit/PetzTangentPhysical` concerns a tangent at one faithful reference, rather than this joint moving-reference collapse. `UmegakiBKMPath` and `LogarithmicMeanSandwich` supply the corresponding analytic kernel antecedents. `PetzPhysicalMarginalMismatch` records why actual returned marginals cannot be substituted for original ones. These scoped comparisons make no claim of exhaustive library or literature novelty.

The bounds are pointwise for each fixed finite faithful datum and its fixed tangents. No uniform finite-loss remainder over escaping dimension, spectra or tangent norms is claimed. The sharpness sequence has the uniformity justified in its own compact neighborhood. Neither (1128.14) nor the exact remaining problem proves or refutes an unrestricted upper bound on $C(2)$ or resolves $C(2)=6$.

## 追加锚（本行以下为增补区）

## 1129. An exact adaptive trace budget on a coherent retained-state region

This section proves the remaining inequality (1128.20) on an explicit region of coherent retained states, for every finite faithful environment. It uses the physical Hessian, exact complex-pair dual and marginal-preserving transport of §1128 without changing their hypotheses or original marginals. All traces are ordinary, logarithms natural, and trace norms unhalved. The comparison is pinned to Theory `68269082fa63a775c8afe839d21bb4887a950154`, continuation XX, blob `314ff2a2a4e8b873e43d1788153603a7cdeec8e7`.

**Theorem 1129.1 (Certified coherent region, arbitrary environment).** Put
$$
V_\kappa=\frac1{\sqrt{1+\kappa^2}}
 \begin{pmatrix}1&\kappa\\\kappa&-1\end{pmatrix},\qquad
p=V_\kappa\operatorname{diag}(\alpha,\beta)V_\kappa^*,\quad\beta=1-\alpha,
$$
$$
\frac{7999}{10000}\le\alpha\le\frac{8001}{10000},\qquad
\frac{4999}{10000}\le\kappa\le\frac{5001}{10000}.
\tag{1129.1}
$$
For every finite faithful density matrix $\tau$, and every admissible tangent of Theorem 1128.1, with its $L,M$ defined by (1128.3),
$$
\max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(2\alpha-1),\qquad
\|M\|_1^2\le K(2\alpha-1)L.
\tag{1129.2}
$$
The same assertion holds after conjugating $p$ by any retained diagonal unitary. In particular the interior of (1129.1) supplies an open coherent region in real gauge, with arbitrary coherence phase restored by this conjugation. At its center,
$$
p=\frac1{25}\begin{pmatrix}17&6\\6&8\end{pmatrix},\qquad
K(3/5)=\frac{16}{5}+\frac{12}{5\log4}.
$$
This is an upper bound; sharpness at these coherent orientations is not asserted. For $L>0$, it bounds the limiting actual finite ratio along $\epsilon=t^4$ in (1128.1). The zero-cost product paths retain their treatment in Theorem 1128.1.

### 1129.1. The explicit operator weight and full complex Schur form

Write $E=|0\rangle\langle0|$, $a=p_{00}$, $c=p_{01}$, and
$$
u=\frac1{1+\kappa^2},\quad v=\frac{\kappa^2}{1+\kappa^2},\quad
\theta=\frac{\kappa}{1+\kappa^2},\quad
r=\alpha-\beta,\quad \Lambda=\log(\alpha/\beta),\quad m_p=r/\Lambda.
$$
Let $P_+,P_-$ be the spectral projections of $p$. Define
$$
\begin{split}
b_+&=\frac{4(\alpha-m_p)}{\Lambda},\qquad
b_-=\frac{4(m_p-\beta)}{\Lambda},\qquad
\delta=\frac{2\beta rv}{a},\\
W_p&=\frac{4pEp}{a},\qquad
\mathcal A_p=W_p+b_+P_++b_-P_-+\delta I.
\end{split}
\tag{1129.3}
$$
Since $\beta<m_p<\alpha$, this weight is positive. Moreover
$$
\operatorname{Tr}(b_+P_++b_-P_-)=4m_p,\qquad
\operatorname{Tr}W_p+2\delta=4\alpha,\qquad
\operatorname{Tr}\mathcal A_p=4(\alpha+m_p)=K(r).
\tag{1129.4}
$$
For the middle identity use $a=\alpha u+\beta v$, $c=r\theta$ and $c^2=a(1-a)-\alpha\beta$. Thus the trace is an algebraic identity, not a numerical fit.

We prove the two local budgets
$$
q_p(D)\le\operatorname{Tr}\mathcal A_pD^2\quad(D=D^*),\qquad
q_{xy}(Z)\le x\operatorname{Tr}\mathcal A_pZZ^*
                 +y\operatorname{Tr}\mathcal A_pZ^*Z
\quad(x,y>0,\ Z\in M_2(\mathbb C)).
\tag{1129.5}
$$
For their exact reduction normalize $x+y=1$, and work in the ordered eigenbasis $(+, -)$ of $p$, with reference vector $e=(\sqrt u,\sqrt v)^T$. Set
$$
\begin{gathered}
h=m(x,y),\quad n_+=m(\alpha x,\beta y)/h,\quad
n_-=m(\beta x,\alpha y)/h,\quad\gamma=1-n_+-n_-,\\
f_+=\frac{\alpha\sqrt x+\beta\sqrt y}{\sqrt x+\sqrt y},\qquad
f_-=\frac{\beta\sqrt x+\alpha\sqrt y}{\sqrt x+\sqrt y},\\
R=(a\alpha,\ \theta(f_+-n_+),\ \theta(f_--n_-),\ a\beta)^T,\qquad
d=a^2+\gamma\theta^2,\\
S=\begin{pmatrix}
\alpha\beta&0&0&-\alpha\beta\\
0&n_+&0&0\\0&0&n_-&0\\-\alpha\beta&0&0&\alpha\beta
\end{pmatrix},\\
F=(\alpha u,\alpha\theta,\beta\theta,\beta v)^T,\qquad
G=(\alpha u,\beta\theta,\alpha\theta,\beta v)^T.
\end{gathered}
\tag{1129.6}
$$
Superadditivity of $m$ gives $0\le\gamma\le1$, hence $d\ge a^2$. For $z=(Z_{++},Z_{+-},Z_{-+},Z_{--})^T$, the pair gap in (1129.5) is exactly $z^*\mathcal Mz$, where
$$
\begin{split}
\mathcal M={}&\operatorname{diag}\bigl(b_++\delta,
 xb_++yb_-+\delta,\ xb_-+yb_++\delta,\ b_-+\delta\bigr)\\
&+\frac4a(xFF^T+yGG^T)-4h(S+RR^T/d).
\end{split}
\tag{1129.7}
$$
Here all four test coordinates are complex. To derive the source term directly from (1128.10), let $\Omega=\mathcal B_{x,y}^{-1}$. In this eigenbasis $\Omega/h=\operatorname{diag}(\alpha,n_+,n_-,\beta)$ as an operator on matrix entries. The trace-zero inverse is $\Omega_0=\Omega-h|p\rangle\langle p|$, so $\Omega_0/h=S$. Completing the source square shifts $X$ by $s\Omega_0(E)/h$; its remaining scalar cost is $(d/h)|s|^2$, because
$$
a-\langle E,\Omega_0(E)\rangle/h=a^2+\gamma uv.
$$
The remaining residual vector is $F_s-\Omega_0(E)/h=R$, where $F_s=(\sqrt x\,pE+\sqrt y\,Ep)/(\sqrt x+\sqrt y)$. Inversion with the physical pairing $2\operatorname{Re}\operatorname{Tr}Z^*M_{xy}$ therefore gives $4hz^*(S+RR^T/d)z$.

The independent complex coordinates $w,v$ of (1128.10) contribute, in the original retained basis,
$$
q^W_{xy}(Z)=\frac4a\bigl[x|aZ_{01}+cZ_{11}|^2+y|aZ_{10}+cZ_{11}|^2\bigr].
$$
Their $W_p$ budget minus this expression is exactly
$$
\frac4a\bigl[x|e^*pZe|^2+y|e^*Zpe|^2\bigr]
=\frac4a z^*(xFF^T+yGG^T)z,
$$
where the last expression uses the eigenbasis. This proves (1129.7), including its orientation and factors, without a Hermitian restriction on $X,Z$ or an identification of $w$ with $v$. A real symmetric positive $\mathcal M$ controls arbitrary complex $z$.

### 1129.2. Exact compact certificate and analytic tail

By homogeneity and $q_{xy}(Z)=q_{yx}(Z^*)$, it suffices to put
$\eta=\log(x/y)\ge0$, $x=e^\eta/(1+e^\eta)$, $y=1/(1+e^\eta)$.
The complete standard-library Python certificate below proves $\mathcal M>0$ on the entire closed box (1129.1) and $0\le\eta\le64$. Its interval endpoints are integers divided by $2^{160}$; every operation rounds outwards by integer floor and ceiling division. Logarithms use binary range reduction and the positive atanh series through power $139$, with remainder at most $z^{141}/[141(1-z^2)]$. Exponentials use the Taylor polynomial of $e^{\eta/128}$ through degree $40$, remainder at most $(\eta/128)^{41}/[41!(1-(\eta/128)/42)]$, followed by seven interval squarings. Coordinatewise monotonicity bounds the logarithmic mean by endpoint values, using its exact equality formula at coincident arguments. The intersection $\gamma\in[0,1]$ uses the proved superadditivity bound.

Outward interval LDL decomposition proves positivity for every parameter represented by each interval; positive pivots follow by induction in the exact LDL recursion. The deterministic subdivision produces 988 closed intervals with no gaps, covering $[0,64]$, and minimum recorded pivot lower bound
$$
\frac{2409200267760024825737840545035166394820714382}
     {1461501637330902918203684832716283019655932542976}>0.
\tag{1129.8}
$$
The parameter box is enclosed throughout each calculation, not sampled at centers or vertices.

For the remaining tail the same exact arithmetic verifies
$$
\frac43<\Lambda<\frac32,\quad b_+,b_->\frac12,\quad\delta>0,\quad
\alpha<\frac{81}{100},\quad \frac23<a<\frac7{10},\quad0<c<\frac14.
$$
As Hilbert--Schmidt operators, $0\le\Omega_0\le\Omega\le\alpha h I$, by monotonicity of $m$. Also $\|F_s\|_{\rm HS}\le a+c$, whence $\|R\|\le a+c+\alpha<44/25$. Thus
$$
\|4h(S+RR^T/d)\|_{\rm op}
\le4h\left[\alpha+\frac{(a+c+\alpha)^2}{a^2}\right]
<\frac{19449}{625}h\le\frac{19449}{625\eta}.
$$
For $\eta\ge64$ this is at most $19449/40000<1/2$. The first line of (1129.7) exceeds $I/2$ and its $W_p$ slack is positive, so in fact $\mathcal M>(551/40000)I$ on the entire tail. Adjoints and homogeneity restore every real positive ratio and every scale.

The compact certificate includes $x=y=1/2$. The exact tracial identity (1128.17) gives $q_{1/2,1/2}(D)=q_p(D)$ for every Hermitian $D$, including its scalar part and imaginary off-diagonal part. This proves the first inequality in (1129.5). Finally, for one full Hermitian contraction, (1128.12) and (1129.5) give
$$
Q_{p,\tau}(T)\le\sum_j\tau_j\operatorname{Tr}\mathcal A_p(T^2)_{jj}
=\operatorname{Tr}(\mathcal A_p\otimes\tau)T^2
\le\operatorname{Tr}\mathcal A_p=K(r).
$$
Only the nonnegative centering term $q_p(\bar T)$ was dropped. Proposition 1128.2 and the exact original-marginal paths of Theorem 1128.1 yield (1129.2), with every complex pair and arbitrary fixed finite faithful environment retained. $\square$

### 1129.3. Replay source, attribution and scope

Save the following code verbatim as `rational_certificate.py`. With ordinary Python 3 and assertions enabled, run `PYTHONDONTWRITEBYTECODE=1 python3 rational_certificate.py` to generate the finite rational certificate, then `PYTHONDONTWRITEBYTECODE=1 python3 rational_certificate.py --verify` to recompute every interval and pivot and check coverage. The generator and verifier use no numerical library or floating arithmetic. The audited source SHA-256 is `655add2e460847cb70090d7ccf2f2a4ad173c247a06f7f5305f3a9efaf74c293`; its generated `rational_certificate.json` SHA-256 is `0d5d485ef32ce4fd6d1e1e91cb96345637f16bb58f71cacf36c53d49642440ae`. Regeneration makes this statement independently replayable without a separately hosted certificate file. In the code, `HI,LO,KAPPA,RET_S,BP,BM,A00` denote $\alpha,\beta,\kappa,\theta,b_+,b_-,a$; `t` is the log ratio $\eta$, not the physical displacement of §1128.

```python
"""Rational interval proof for a coherent open region and every environment.

No floating-point arithmetic participates in acceptance.  Endpoints are
integers divided by 2**BITS; every operation rounds outwards with integer
division.  The only transcendental bounds come from displayed power series
with explicit positive remainder bounds.  See proof.txt for the theorem.
"""
import json
from fractions import Fraction as F

BITS = 160
SCALE = 1 << BITS


def ceildiv(a, b):
    return -((-a)//b)


class I:
    def __init__(self, x=0, hi=None, raw=False):
        if raw:
            self.lo, self.hi = x, hi
        elif isinstance(x, I):
            self.lo, self.hi = x.lo, x.hi
        else:
            q = F(x)
            self.lo = q.numerator*SCALE//q.denominator
            self.hi = ceildiv(q.numerator*SCALE, q.denominator)
        assert self.lo <= self.hi

    def __add__(self, other):
        y = I(other)
        return I(self.lo+y.lo, self.hi+y.hi, raw=True)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo, raw=True)

    def __sub__(self, other):
        return self + (-I(other))

    def __rsub__(self, other):
        return I(other) + (-self)

    def __mul__(self, other):
        y = I(other)
        vals = [self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi]
        return I(min(vals)//SCALE, ceildiv(max(vals), SCALE), raw=True)

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo*self.hi > 0
        return I(SCALE*SCALE//self.hi, ceildiv(SCALE*SCALE, self.lo), raw=True)

    def __truediv__(self, other):
        return self*I(other).reciprocal()

    def __rtruediv__(self, other):
        return I(other)*self.reciprocal()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = I(1); base = self
        while n:
            if n % 2: out = out*base
            base = base*base; n //= 2
        return out


def atanh_series(z, count=70):
    """0 <= z <= 1/3; sum through power 2*count-1, bound the tail."""
    assert 0 <= z.lo and 3*z.hi <= SCALE+3
    power = z; z2 = z*z; total = I(0)
    for k in range(count):
        total = total + power/F(2*k+1)
        power = power*z2
    tail = power/(F(2*count+1)*(1-z2))
    return I(total.lo, total.hi+tail.hi, raw=True)


LOG2 = 2*atanh_series(I(F(1,3)))


def log_endpoint(q):
    """An exact rational interval for log(q), for any positive Fraction."""
    q = F(q); assert q > 0
    k = q.numerator.bit_length()-q.denominator.bit_length()
    unit = F(2)**k
    while q < unit: k -= 1; unit /= 2
    while q >= 2*unit: k += 1; unit *= 2
    v = q/unit
    z = I((v-1)/(v+1))
    return k*LOG2+2*atanh_series(z)


LOG4 = 2*LOG2


def exp_interval(t):
    """0 <= t <= 64.  Taylor at t/128, then seven exact squarings."""
    assert t.lo >= 0 and t.hi <= 64*SCALE
    z = t/128; term = I(1); total = term
    for k in range(1, 41):
        term = term*z/k
        total = total+term
    nextterm = term*z/41
    tail = nextterm/(1-z/42)
    out = I(total.lo, total.hi+tail.hi, raw=True)
    for _ in range(7): out = out*out
    return out


def mean_endpoint(u, v):
    """m(u,v) at positive rational endpoints; the equality case is exact."""
    u, v = F(u), F(v)
    assert u > 0 and v > 0
    if u == v: return I(u)
    if u < v: u, v = v, u
    return I(u-v)/log_endpoint(u/v)


def mean_interval(u, v):
    """The logarithmic mean increases separately in both inputs."""
    low = mean_endpoint(F(u.lo, SCALE), F(v.lo, SCALE))
    high = mean_endpoint(F(u.hi, SCALE), F(v.hi, SCALE))
    return I(low.lo, high.hi, raw=True)


def log_interval(v):
    low=log_endpoint(F(v.lo,SCALE));high=log_endpoint(F(v.hi,SCALE))
    return I(low.lo,high.hi,raw=True)


EPSILON=F(1,10000)
ALPHA_BOX=(F(4,5)-EPSILON,F(4,5)+EPSILON)
KAPPA_BOX=(F(1,2)-EPSILON,F(1,2)+EPSILON)
HI=I(I(ALPHA_BOX[0]).lo,I(ALPHA_BOX[1]).hi,raw=True)
LO=1-HI
KAPPA=I(I(KAPPA_BOX[0]).lo,I(KAPPA_BOX[1]).hi,raw=True)
U=1/(1+KAPPA*KAPPA);V=KAPPA*KAPPA/(1+KAPPA*KAPPA)
RET_S=KAPPA/(1+KAPPA*KAPPA)
A00=HI*U+LO*V
RADIUS=HI-LO
DELTA=2*LO*RADIUS*V/A00
LOGP=log_interval(HI/LO)
MR=RADIUS/LOGP
BP=4*(HI-MR)/LOGP
BM=4*(MR-LO)/LOGP
FV = [HI*U, HI*RET_S, LO*RET_S, LO*V]
GV = [HI*U, LO*RET_S, HI*RET_S, LO*V]


def verify_tail_bounds():
    """Rational hypotheses for the analytic t>=64 proof in proof.txt."""
    assert LOGP.lo > I(F(4,3)).hi and LOGP.hi < I(F(3,2)).lo
    assert BP.lo > SCALE//2 and BM.lo > SCALE//2 and DELTA.lo > 0
    assert HI.hi < I(F(81,100)).lo
    assert A00.lo > I(F(2,3)).hi and A00.hi < I(F(7,10)).lo
    assert (RADIUS*RET_S).hi < I(F(1,4)).lo
    assert F(19449,625) < 32


def gap(left, right):
    """Enclose the exact real 4x4 pair gap for log(x/y) in [left,right]."""
    t = I(I(left).lo, I(right).hi, raw=True)
    e = exp_interval(t)
    x = e/(1+e); y = 1/(1+e)
    h = mean_interval(x,y)
    mp = mean_interval(HI*x,LO*y)
    mm = mean_interval(LO*x,HI*y)
    np, nm = mp/h, mm/h
    gamma = 1-np-nm
    # The exact gamma is nonnegative by joint concavity of m.  Intersect
    # this proved bound with the interval enclosure; also gamma <= 1.
    gamma = I(max(0,gamma.lo), min(SCALE,gamma.hi), raw=True)
    rootratio = exp_interval(t/2)
    d = (rootratio-1)/(rootratio+1)
    fp, fm = (1+RADIUS*d)/2, (1-RADIUS*d)/2
    R = [I(A00*HI), RET_S*(fp-np), RET_S*(fm-nm), I(A00*LO)]
    D = A00*A00 + gamma*RET_S*RET_S
    M = [[I(0) for _ in range(4)] for _ in range(4)]
    # (budget_B + DELTA*I), with x+y=1 exactly.
    diagonal = [BP+DELTA, x*BP+y*BM+DELTA,
                x*BM+y*BP+DELTA, BM+DELTA]
    for j in range(4): M[j][j] = diagonal[j]
    # The slack in the W budget, after subtracting the exact W dual.
    for j in range(4):
        for k in range(4):
            M[j][k] = M[j][k] + 4/A00*(x*FV[j]*FV[k]+y*GV[j]*GV[k])
    # Exact source/S dual: projected Omega plus its scalar Schur update.
    src = [[I(0) for _ in range(4)] for _ in range(4)]
    src[0][0] = src[3][3] = I(HI*LO)
    src[0][3] = src[3][0] = I(-HI*LO)
    src[1][1], src[2][2] = np,nm
    for j in range(4):
        for k in range(4):
            M[j][k] = M[j][k] - 4*h*(src[j][k]+R[j]*R[k]/D)
    return M


def positive_ldl(M):
    """Outward interval LDL.  Positive pivots certify every enclosed matrix."""
    n = len(M); lower = [[I(0) for _ in range(n)] for _ in range(n)]; diag=[]
    for j in range(n):
        dj = M[j][j]-sum((lower[j][k]*lower[j][k]*diag[k] for k in range(j)), I(0))
        if dj.lo <= 0: return None
        diag.append(dj); lower[j][j] = I(1)
        for i in range(j+1,n):
            lower[i][j] = (M[i][j]-sum((lower[i][k]*lower[j][k]*diag[k] for k in range(j)),I(0)))/dj
    return [d.lo for d in diag]


def certificate():
    verify_tail_bounds()
    stack = [(F(0),F(64))]; leaves=[]; tried=0
    while stack:
        left,right = stack.pop(); tried += 1
        try:
            pivots = positive_ldl(gap(left,right))
        except (AssertionError, ZeroDivisionError):
            pivots = None
        if pivots is None:
            assert right-left > F(1,1<<25), (left,right,'interval too small')
            mid=(left+right)/2
            stack.append((mid,right));stack.append((left,mid))
        else:
            leaves.append(dict(left=str(left),right=str(right),pivot_lower_numerators=pivots))
        if tried % 500 == 0:
            print('certified',len(leaves),'intervals; reached',str(left),'of 64',flush=True)
    assert leaves[0]['left']=='0' and leaves[-1]['right']=='64'
    assert all(leaves[k]['right']==leaves[k+1]['left'] for k in range(len(leaves)-1))
    out=dict(bits=BITS,denominator=str(SCALE),
             alpha_box=[str(v) for v in ALPHA_BOX],kappa_box=[str(v) for v in KAPPA_BOX],
             central_p=[["17/25","6/25"],["6/25","8/25"]],
             ratio_parameter='t=log(x/y)',compact_interval=['0','64'],
             min_pivot_lower_numerator=min(min(x['pivot_lower_numerators']) for x in leaves),
             leaves=leaves,interval_evaluations=tried)
    with open('rational_certificate.json','w') as f: json.dump(out,f,indent=2)
    print(json.dumps({k:v for k,v in out.items() if k!='leaves'},indent=2))


def verify():
    verify_tail_bounds()
    with open('rational_certificate.json') as f: cert=json.load(f)
    assert cert['bits']==BITS and cert['denominator']==str(SCALE)
    assert cert['alpha_box']==[str(v) for v in ALPHA_BOX]
    assert cert['kappa_box']==[str(v) for v in KAPPA_BOX]
    leaves=cert['leaves']
    assert leaves[0]['left']=='0' and leaves[-1]['right']=='64'
    for k,row in enumerate(leaves):
        if k: assert leaves[k-1]['right']==row['left']
        assert F(row['left']) < F(row['right'])
        p=positive_ldl(gap(F(row['left']),F(row['right'])))
        assert p is not None and p==row['pivot_lower_numerators']
    print('Exact rational replay passed:',len(leaves),'intervals; all LDL lower bounds positive.')


if __name__=='__main__':
    import sys
    if '--verify' in sys.argv: verify()
    else: certificate()
```

The 18-real-coordinate constrained-dual replay and 120-digit actual-state calculation in `verify_continuation.py` are ancillary checks. They retain both original marginal corrections and independent complex pair coordinates; neither numerical agreement nor an optimization grid is used in the proof above. The exact integer certificate, displayed Schur identities and analytic tail suffice.

The physical Hessian, gauge, full complex-pair Riesz assembly and actual marginal transport are reused from §1128. The scalar weighted lemma and equality coefficient come from §1126 and XVIII Theorem 1079.2. The common row/column budget has the antecedents in XVII §§1041--1043, with the population-ordering correction already recorded in §1128; the diagonal specialization and scalar optimum are not new. The additional result here is the explicit adaptive operator weight and its exact certification on the coherent region (1129.1). No exhaustive library or literature-priority claim is made.

Outside (1129.1), validity of this weight for general coherent retained states remains unproved. This section establishes neither a general coefficient-six theorem nor impossibility of the adaptive-weight ansatz. The physical limiting assertions are pointwise in fixed faithful finite data and fixed tangents, without a uniform finite-loss remainder over escaping spectra, dimension or tangent norms. General $C(2)$ and the question $C(2)=6$ remain open.

## 追加锚（本行以下为增补区）

## 1130. A uniform forward-diagonal strip for the adaptive Petz budget

This extends the adaptive weight of §1129 to a neighborhood of the forward diagonal orientation at every compact faithful radius interval. The comparison is Theory `877b20837965dd2edb045f4fc2e008fae88ac0ea`, continuation XX, blob `5d9e49fc957f4aecf1dbf237221077fcc73e201b`, including §§1128–1129. Traces are ordinary, logarithms natural, and trace norms unhalved. The physical cost and residual remain exactly (1128.3).

**Theorem 1130.1 (Uniform strip, every environment).** Fix $I=[r_0,r_1]\subset(0,1)$. There are $\varepsilon_I,c_I>0$ such that, for $r\in I$, $|\kappa|\le\varepsilon_I$ and
$$
\alpha=\frac{1+r}{2},\quad\beta=\frac{1-r}{2},\quad
p=\frac1{1+\kappa^2}
\begin{pmatrix}\alpha+\beta\kappa^2&r\kappa\\r\kappa&\beta+\alpha\kappa^2\end{pmatrix},
\tag{1130.1}
$$
the positive weight $\mathcal A_p$ below has trace $K(r)=4[\alpha+m(\alpha,\beta)]$ and satisfies
$$
q_p(D)\le\operatorname{Tr}\mathcal A_pD^2\quad(D=D^*),\qquad
q_{xy}(Z)\le x\operatorname{Tr}\mathcal A_pZZ^*
+y\operatorname{Tr}\mathcal A_pZ^*Z
\quad(x,y>0,\ Z\in M_2(\mathbb C)).
$$
These are both budgets (1129.5), for every complex pair test and every positive environmental ratio. More precisely, their pair gap matrix with $x+y=1$, $\eta=\log(x/y)$ obeys
$$
\mathcal M(r,\kappa,\eta)\succeq
c_I[\kappa^2+\min\{\eta^2,1\}]I_4.
\tag{1130.2}
$$
Consequently, for every finite faithful density matrix $\tau$ and every admissible tangent of Theorem 1128.1,
$$
\max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(r),
\qquad \|M_{\rm phys}\|_1^2\le K(r)L_{\rm phys}.
\tag{1130.3}
$$
All retained coherence phases are included by diagonal unitary conjugation. The pair gap is strict for every nonzero $\kappa$ in the strip. At $\kappa=\eta=0$ exactly its two cross coordinates saturate. Orientation-specific sharpness of (1130.3) is not asserted.

### 1130.1. The normalized full complex gap

Write $E=|0\rangle\langle0|$, $\Lambda=\log(\alpha/\beta)$, $m= r/\Lambda$, $j=1/2-m$, and let $P_\pm$ be the spectral projections of $p$. Set
$$
\begin{gathered}
u=(1+\kappa^2)^{-1},\quad v=\kappa^2u,\quad\theta=\kappa u,
\quad a=\alpha u+\beta v,\quad \delta=2\beta rv/a,\\
b_+=4(\alpha-m)/\Lambda,\quad b_-=4(m-\beta)/\Lambda,\\
\mathcal A_p=4pEp/a+b_+P_++b_-P_-+\delta I,
\qquad \operatorname{Tr}\mathcal A_p=4(\alpha+m)=K(r).
\end{gathered}
\tag{1130.4}
$$
Positivity and the trace identity are (1129.3)–(1129.4): $b_++b_-=4m$ and $\operatorname{Tr}(4pEp/a)+2\delta=4\alpha$. The signed real eigenbasis has reference vector $(1,\kappa)^T/\sqrt{1+\kappa^2}$; thus these formulas also apply when $\kappa<0$.

Normalize $x+y=1$. In the eigenbasis of $p$, put
$$
\begin{gathered}
h=m(x,y),\quad n_+=m(\alpha x,\beta y)/h,\quad
n_-=m(\beta x,\alpha y)/h,\quad\gamma=1-n_+-n_-,\\
f_+=\frac{\alpha\sqrt x+\beta\sqrt y}{\sqrt x+\sqrt y},\quad
f_-=\frac{\beta\sqrt x+\alpha\sqrt y}{\sqrt x+\sqrt y},\\
R=(a\alpha,\theta(f_+-n_+),\theta(f_--n_-),a\beta)^T,
\quad d=a^2+\gamma\theta^2,\\
S=\begin{pmatrix}\alpha\beta&0&0&-\alpha\beta\\
0&n_+&0&0\\0&0&n_-&0\\-\alpha\beta&0&0&\alpha\beta\end{pmatrix},\\
F=(\alpha u,\alpha\theta,\beta\theta,\beta v)^T,\qquad
G=(\alpha u,\beta\theta,\alpha\theta,\beta v)^T.
\end{gathered}
\tag{1130.5}
$$
The pair budget minus $q_{xy}(Z)$ is $z^*\mathcal Mz$, with $z=(Z_{++},Z_{+-},Z_{-+},Z_{--})^T\in\mathbb C^4$ and
$$
\begin{split}
\mathcal M={}&\operatorname{diag}(b_++\delta,xb_++yb_-+\delta,
xb_-+yb_++\delta,b_-+\delta)\\
&+\frac4a(xFF^T+yGG^T)-4h(S+RR^T/d).
\end{split}
\tag{1130.6}
$$
This is the full complex identity (1129.7). In particular, $\Omega=\mathcal B_{x,y}^{-1}$ has eigen-entry coefficients $h(\alpha,n_+,n_-,\beta)$ and its trace-zero inverse is $\Omega_0=\Omega-h|p\rangle\langle p|=hS$. Completing the independent complex source/reference square gives $4h(S+RR^T/d)$; the factor four is the squared dual of the physical pairing $2\operatorname{Re}\operatorname{Tr}Z^*M_{xy}$. The independent $w,v$ modes give
$$
q^W_{xy}(Z)=\frac4a[x|aZ_{01}+cZ_{11}|^2+y|aZ_{10}+cZ_{11}|^2],
\qquad c=p_{01}=r\theta,
$$
in the original basis. Their $4pEp/a$ budget leaves precisely $4(xFF^T+yGG^T)/a$. Neither $X$ nor $Z$ is restricted to be Hermitian. A positive real symmetric matrix controls their real and imaginary test parts separately.

The integral formula $m(s,t)=\int_0^1s^q t^{1-q}\,dq$ gives analyticity for all positive arguments, including the removable coincidences $\eta=0,\pm\Lambda$. Superadditivity and monotonicity give $0\le\gamma\le1$, $d\ge a^2$, $n_\pm\le\alpha$, and $h\le1/2$. At $\eta=0$, $n_+=n_-=m$, not $2m$.

### 1130.2. Joint Taylor expansion at the saturated point

At $\kappa=0$, (1130.6) is diagonal:
$$
\begin{gathered}
\mathcal M_{00}=b_++4\alpha(1-h),\qquad
\mathcal M_{33}=b_--4\beta h,\\
\mathcal M_{11}=g_+=xb_++yb_--4m(\alpha x,\beta y),\\
\mathcal M_{22}=g_-=xb_-+yb_+-4m(\beta x,\alpha y).
\end{gathered}
\tag{1130.7}
$$
Reorder coordinates as $(++,--;+-,-+)$ and write $\mathcal M=\left(\begin{smallmatrix}D&C\\C^T&B\end{smallmatrix}\right)$. At the origin the hard block is
$$
D_0=\operatorname{diag}(U,V),\quad U=b_++2\alpha,
\quad V=b_--2\beta>0.
\tag{1130.8}
$$
The positivity of $V$ is proved below. For the Schur complement $\mathcal E=B-C^TD^{-1}C$, direct differentiation gives the joint expansion
$$
\mathcal E=\kappa^2H(r)+\eta^2c(r)I_2
+O((|\kappa|+|\eta|)^3),\qquad
c(r)=\frac{\Lambda-2r}{\Lambda^3}>0.
\tag{1130.9}
$$
Here are all the second-order coefficients. At $\eta=0$,
$$
\begin{gathered}
C=\kappa w(1,1)+O(\kappa^3),\qquad
w=(1+2m,-2\beta j/\alpha)^T,\\
d_2=2\beta r/\alpha+2(\alpha^2+\beta^2)/\alpha-2j^2/\alpha^2,
\quad o_2=4\beta-2j^2/\alpha^2,\\
H=\begin{pmatrix}d_2&o_2\\o_2&d_2\end{pmatrix}
-(w^TD_0^{-1}w)\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\end{gathered}
\tag{1130.10}
$$
Its antisymmetric and symmetric eigenvalues are, respectively,
$$
\lambda_a=2r,\qquad
\lambda_s=\frac{2\beta r+2}{\alpha}-\frac{4j^2}{\alpha^2}
-2\left[\frac{(1+2m)^2}{U}+\frac{(2\beta j/\alpha)^2}{V}\right].
\tag{1130.11}
$$
For the $\eta$ coefficient use $x=(1+e^{-\eta})^{-1}$ and
$m(\alpha x,\beta y)=(\alpha x-\beta y)/(\Lambda+\eta)$, with the analogous quotient $(\beta x-\alpha y)/(\eta-\Lambda)$ for $g_-$. Their constant and linear gaps vanish and both quadratic coefficients equal $c(r)$. Since $\Lambda=2\operatorname{atanh}r>2r$, they are strict. Finally, (1130.6) has $D,B$ even and $C$ odd in $\kappa$ for every $\eta$, so $\mathcal E$ is even in $\kappa$. Thus the $\kappa\eta$ coefficient vanishes identically. This is a joint Taylor argument, not separate one-variable limits.

### 1130.3. Exact strictness of the last Schur eigenvalue

Put $G_0=\sqrt{\alpha\beta}$. The logarithmic mean satisfies
$$
G_0\le m\le\frac{1+4G_0}{6}.
\tag{1130.12}
$$
Indeed, with $q=\Lambda/2$, $m=G_0\sinh q/q$ and $1/2=G_0\cosh q$. The lower bound follows from $\sinh q\ge q$, and the upper bound from
$$
\cosh q+2-3\sinh q/q
=\sum_{n\ge2}\frac{(2n-2)q^{2n}}{(2n+1)!}\ge0.
$$
Eliminate $\Lambda$ using $\Lambda=r/m$. On the entire interval (1130.12), $U=4m(\alpha-m)/r+2\alpha>0$, while $V=4m(m-\beta)/r-2\beta$ increases with $m$ and
$$
V(G_0)=\frac{2\beta}{r}(1-2G_0)>0.
\tag{1130.13}
$$
Set $z=r/(1+\sqrt{1-r^2})$, so $r=2z/(1+z^2)$, and parametrize (1130.12) by
$$
m=\frac{1-z^2+(2/3)v_0z^2}{2(1+z^2)},\quad 0<z<1,\quad0\le v_0\le1.
$$
The following finite rational identity proves the remaining strictness:
$$
\lambda_sUV=\frac{4z^2P(z,v_0)}{729(1+z)^4(1+z^2)^3},\qquad
P=\sum_{i=0}^{10}\sum_{j=0}^6 a_{ij}B_i^{10}(z)B_j^6(v_0),
\tag{1130.14}
$$
where $B_i^n(t)=\binom ni t^i(1-t)^{n-i}$. The rows of $(a_{ij})$, $i=0,\ldots,10$, are
```text
729 729 3618/5 3564/5 3483/5 675 648
8019/10 810 20223/25 39933/50 38961/50 3753/5 3564/5
3969/5 4113/5 20898/25 20841/25 20391/25 3909/5 732
729 7911/10 8289/10 33669/40 8289/10 3159/4 3618/5
22842/35 756 144558/175 43011/50 149796/175 28377/35 25272/35
4050/7 5094/7 29382/35 4533/5 96779/105 18425/21 5363/7
15552/35 22518/35 142452/175 164502/175 175762/175 103876/105 4382/5
972/5 2106/5 3276/5 21699/25 25672/25 16432/15 5168/5
0 144 9216/25 16008/25 68272/75 50176/45 10592/9
0 0 2592/25 8208/25 16176/25 4928/5 6112/5
0 0 0 432/5 1632/5 704 1088
```
For exact verification, substitute the displayed rational expressions for $r,m$ into (1130.11) and $U,V$, multiply by $729(1+z)^4(1+z^2)^3/(4z^2)$, and expand. It equals the displayed Bernstein sum coefficient by coefficient over $\mathbb Q$; thus no external certificate, parameter scan or numerical eigenvalue test is required. Every coefficient is nonnegative and row zero is at least $648$. Partition of unity gives $P\ge648(1-z)^{10}>0$. Since $U+V=4m+2r<4$, $UV<4$, and $(1+z)^4(1+z^2)^3\le128$,
$$
\lambda_s\ge\frac{z^2(1-z)^{10}}{144}>0.
\tag{1130.15}
$$
Both eigenvalues of $H$ are therefore strictly positive at every $0<r<1$.

### 1130.4. Compact uniformity and every environmental ratio

Put $\beta_0=(1-r_1)/2$, $\Lambda_1=\log((1+r_1)/(1-r_1))$, $z_i=z(r_i)$. Uniform positive bounds for $D_0$ and for both quadratic coefficients in (1130.9) are
$$
\begin{gathered}
d_* =\min\left\{1+r_0,\frac{1-r_1}{r_1}(1-\sqrt{1-r_0^2})\right\},\\
\gamma_* =\min\left\{2r_0,\frac{z_0^2(1-z_1)^{10}}{144},
\frac{2r_0^3}{3\Lambda_1^3}\right\}>0.
\end{gathered}
\tag{1130.16}
$$
The last bound uses $\Lambda-2r\ge2r^3/3$. All norms below are operator norms. On $I\times[-1,1]^2$ set $K_D=1+\sup(\|\partial_\kappa D\|+\|\partial_\eta D\|)$ and $\rho_0=\min\{1,d_* /(4K_D)\}$. Then $D\succeq d_*I/2$ on the $\rho_0$ square, so $\mathcal E$ is analytic there. Set
$$
K_3=1+\frac16\max_{i+j=3}\sup\|\partial_\kappa^i\partial_\eta^j\mathcal E\|,
\qquad\rho=\min\{\rho_0,\gamma_* /(8K_3)\},
$$
with the supremum over $I\times[-\rho_0,\rho_0]^2$. These are finite derivative bounds of explicit analytic functions. Taylor's theorem gives a remainder at most $K_3(|\kappa|+|\eta|)^3\le4K_3\rho(\kappa^2+\eta^2)$ on the $\rho$ square. Hence
$$
\mathcal E\succeq(\gamma_*/2)(\kappa^2+\eta^2)I_2.
\tag{1130.17}
$$

To control all other ratios analytically, first write the exact tangent gap
$$
g_+=4\int_0^1\alpha^s\beta^{1-s}
[sx+(1-s)y-x^sy^{1-s}]\,ds.
$$
For $f_s(q)=q^s(1-q)^{1-s}$, $-f_s''(q)=s(1-s)q^{s-2}(1-q)^{-1-s}\ge s(1-s)$. Its tangent at $q=1/2$ is $sq+(1-s)(1-q)$. Thus the bracket is at least $s(1-s)(x-y)^2/8$. The same proof with the weights interchanged applies to $g_-$. Since $\alpha^s\beta^{1-s}\ge\beta_0$, both gaps are at least $\beta_0(x-y)^2/12$. Equation (1130.7) now gives
$$
\mathcal M(r,0,\eta)\succeq\mu I_4\quad(|\eta|\ge\rho),\qquad
\mu=\min\{d_*,(\beta_0/12)\tanh^2(\rho/2)\}>0.
\tag{1130.18}
$$
There is also an explicit derivative bound on the entire unbounded ratio range:
$$
\|\partial_\kappa\mathcal M\|\le K_{\rm all}
=26/\beta_0+34/\beta_0^2+48/\beta_0^4,
\quad |\kappa|\le1,\quad r\in I,\quad\eta\in\mathbb R.
\tag{1130.19}
$$
Indeed $|u'|,|v'|,|a'|\le2$, $|\theta'|\le1$, $a\ge\beta_0$, and $|\delta'|\le2/\beta_0+2/\beta_0^2$. Also $\|F\|,\|G\|\le1$, $\|F'\|,\|G'\|\le3$, so the $W$ slack derivative is at most $8/\beta_0^2+24/\beta_0$. Define $F_s=(\sqrt x\,pE+\sqrt y\,Ep)/(\sqrt x+\sqrt y)$. The residual representation $R=F_s-\Omega_0(E)/h$, identifying matrices with their entry vectors, has $\|F_s\|\le\alpha$ and $0\le\Omega_0\le\Omega\le\alpha hI$, giving $\|R\|\le2$; its explicit entries give $\|R'\|\le\sqrt6<3$. Since $|d'|\le6$, $d\ge\beta_0^2$, $4h\le2$, the source rank-one derivative is at most $24/\beta_0^2+48/\beta_0^4$. The $S$ term is independent of $\kappa$. Summing proves (1130.19), uniformly in every real $\eta$.

Choose $\varepsilon_I=\min\{\rho,\mu/(2K_{\rm all})\}$. Equations (1130.18)–(1130.19) give $\mathcal M\succeq\mu I/2$ for $|\eta|\ge\rho$. Locally set $K_T=1+\sup\|D^{-1}C\|$, with the supremum on $I\times[-\rho,\rho]^2$, and
$$
c_{\rm loc}=\frac{\min\{d_*/4,\gamma_*/2\}}{K_T^2},\qquad
c_I=\min\{c_{\rm loc},\mu/4\}.
$$
Completing the $D$ square, whose inverse shear norm is at most $K_T$, proves $\mathcal M\succeq c_{\rm loc}(\kappa^2+\eta^2)I$ locally; here $\kappa^2+\eta^2\le2$. Outside the local ratio range use $\kappa^2+\min\{\eta^2,1\}\le2$. This proves (1130.2).

For an additional direct tail check, let $\alpha_1=(1+r_1)/2$. Uniformly in orientation, $b_\pm\ge2\beta_0$, $\|R\|\le2\alpha_1$, $\|S\|\le\alpha_1$ and $d\ge\beta_0^2$. Thus the source norm is at most $C_Ih$, $C_I=4[\alpha_1+4\alpha_1^2/\beta_0^2]$. Since $h=\tanh(\eta/2)/\eta\le1/|\eta|$, (1130.6) gives $\mathcal M\succeq\beta_0I$ whenever $|\eta|\ge C_I/\beta_0$. The preceding derivative proof already covers this whole tail; no infinite-ratio endpoint or numerical extrapolation is used.

### 1130.5. Return to the actual physical Hessian and scope

Homogeneity restores every common scale of $x,y$. At $x=y=1/2$, (1128.17) gives $q_{xy}(D)=q_p(D)$ for every Hermitian $D$, including its scalar and imaginary coordinates; hence both local budgets hold. For the same full Hermitian contraction, the exact dual (1128.12) gives
$$
\begin{split}
Q_{p,\tau}(T)&=\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)
+\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk})\\
&\le\sum_j\tau_j\operatorname{Tr}\mathcal A_p(T^2)_{jj}
\le\operatorname{Tr}\mathcal A_p=K(r).
\end{split}
$$
Only the nonnegative centering term was dropped. The exact Riesz assembly of Proposition 1128.2 then proves (1130.3), including every complex pair and both original partial-trace constraints. In environment dimension one the reduced tangent space remains zero.

For clarity, in real gauge the physical quantities used here are precisely
$$
\begin{split}
L_{\rm phys}={}&\tfrac12\operatorname{Tr}H B_{p\otimes\tau}(H)
-\operatorname{Tr}H_{00}B_\tau(S)-\operatorname{Tr}H_{11}B_\tau(D)\\
&+\tfrac a2\operatorname{Tr}SB_\tau(S)+\tfrac b2\operatorname{Tr}DB_\tau(D)
+a\operatorname{Tr}W^*\tau^{-1}W,\\
M_{\rm phys}={}&H-F_{\rm phys},\qquad B_A=\mathrm D\log_A,\quad T_\tau=\sqrt\tau,\\
(F_{\rm phys})_{00}={}&aS,\quad
(F_{\rm phys})_{01}=c[J_\tau(S)T_\tau+T_\tau J_\tau(D)]
+aT_\tau W^*T_\tau^{-1},\\
(F_{\rm phys})_{10}={}&(F_{\rm phys})_{01}^*,\quad
(F_{\rm phys})_{11}=bD+c(T_\tau^{-1}WT_\tau+T_\tau W^*T_\tau^{-1}),
\end{split}
$$
where $b=1-a$, $J_\tau=\mathrm D\sqrt\tau$, $H=H^*$, $S,D$ are Hermitian traceless, $W$ is arbitrary complex traceless, $\operatorname{Tr}_EH=0$, and $\operatorname{Tr}_BH=D$. Under $U=\operatorname{diag}(e^{i\phi},1)$, replace $p$ by $UpU^*$, $H$ by $(U\otimes I)H(U^*\otimes I)$ and $W$ by $e^{-i\phi}W$. The physical paths and return are covariant, their norms and cost invariant, and $Q_\epsilon$ is unchanged. This restores every coherence phase.

In the actual paths (1128.1) retain $C_\epsilon=\epsilon^2(S-D)/(1+\epsilon^2)$, so the original environment marginals of source and reference both equal $\tau+t(D+C_\epsilon)$. Theorem 1128.1 gives $\Delta_{t^4,t}=t^2L_{\rm phys}+o(t^2)$ and $\rho_{t^4,t}-Y_{t^4,t}=tM_{\rm phys}+o(t)$. For $L_{\rm phys}>0$, (1130.3) therefore bounds the limiting actual finite ratio. Its zero-cost product paths retain their exact treatment. No returned marginal replaces an original one.

The physical Hessian, complex dual and transport are inherited from §1128; the explicit weight and its coherent-box theorem are from §1129. The scalar weighted lemma and equality coefficient remain those of §1126 and XVIII Theorem 1079.2, and the row/column antecedents are XVII §§1041–1043 with §1128's population-ordering correction. The scalar optimum and diagonal bounds are not new. The new result is the everywhere-positive leading Schur coefficient and its uniform all-ratio forward-diagonal strip. Its rational identities and the supplied exact verifier were independently replayed without numerical inference; this is ordinary analytic mathematics, not a Lean verification or exhaustive priority claim.

The width is positive by finite derivative bounds; no numerical width is claimed. This strip and §1129's separate coherent region do not cover general orientations or radii escaping $0$ or $1$. General validity of the weight, unrestricted $C(2)$ and $C(2)=6$ remain open. Physical limits are pointwise in fixed faithful finite data and tangents, with no uniform finite-loss remainder over escaping data. $\square$

## 追加锚（本行以下为增补区）

## 1131. Reverse compact strips and all orientations at small spectrum radius

This append uses Theory `241b107f1f10c0b9ba4e1b6acd32ff4478d7e0bb`, continuation XX through §1130, blob `b159c103d78808b779b90718e2f63a2a2afcf236`. It extends the regions where the adaptive weight works; earlier open-scope statements retain their historical meaning. Traces are ordinary, logarithms natural, and trace norms unhalved. The cost and residual are exactly (1128.3), with both original marginal constraints.

**Theorem 1131.1 (Two regions, every finite faithful environment).** Put $\alpha=(1+r)/2$, $\beta=(1-r)/2$, $0<r<1$, and

$$
p=\tfrac12\begin{pmatrix}1+r\cos\omega&r\sin\omega\\r\sin\omega&1-r\cos\omega\end{pmatrix},\quad
u=\cos^2(\omega/2),\ v=\sin^2(\omega/2),\ \theta=\tfrac12\sin\omega,\quad0\le\omega\le\pi.
$$

Use $a=\alpha u+\beta v$, $\delta=2\beta rv/a$ and precisely $\mathcal A_p$ of (1130.4), so $\operatorname{Tr}\mathcal A_p=K(r)=4[\alpha+m(\alpha,\beta)]$. Both budgets (1129.5) hold in either of these regions: (i) for every compact $I\subset(0,1)$, a uniform open strip $r\in I$, $|k|\le\varepsilon_I$ about the reverse diagonal, with $k=\cot(\omega/2)$ in real gauge; (ii) all orientations for $0<r\le r_*$, for some $r_*>0$. Arbitrary coherence phases are included. For every finite faithful density matrix $\tau$ and every tangent of Theorem 1128.1, in either region,

$$
\max_{T=T^*,\,-I\le T\le I}Q_{p,\tau}(T)\le K(r),\qquad
\|M_{\rm phys}\|_1^2\le K(r)L_{\rm phys}.
\tag{1131.1}
$$

For $x+y=1$, $\eta=\log(x/y)$, the full complex pair gap satisfies $\mathcal M\succeq c_I I_4$ on the reverse strip, and, in physical coordinates, for some $c_*>0$,

$$
\widehat{\mathcal M}(r,\omega,\eta)\succeq c_*[r\sin^2(\omega/2)+\min\{\eta^2,1\}]I_4\quad(0<r\le r_*).
\tag{1131.2}
$$

Thus only the forward balanced case can saturate in (ii); there exactly two cross modes vanish. Numerical widths, radii and orientation-specific sharpness are not asserted.

*Proof.* Throughout use the exact matrix (1130.5)–(1130.6), now with the displayed $u,v,\theta$. For $z=z_R+iz_I$, its gap is $z_R^T\mathcal Mz_R+z_I^T\mathcal Mz_I$. The independent reference modes remain $w=W_{jk}$ and $v_{jk}=\overline{W_{kj}}$ of (1128.10); they are not identified. In physical coordinates their contribution is exactly $4[x|aZ_{01}+cZ_{11}|^2+y|aZ_{10}+cZ_{11}|^2]/a$, $c=r\theta$. Neither $Z$ nor the source pair $X$ is assumed Hermitian.

At the reverse diagonal, in eigen order $(++, +-, -+, --)$, the comparison weight $\mathcal A^0=\operatorname{diag}(6\beta,2\alpha)$ in physical coordinates has gap

$$
\operatorname{diag}\bigl(2\alpha(1-2h),\ 2\alpha x+2\beta y-4m(\alpha x,\beta y),
2\beta x+2\alpha y-4m(\beta x,\alpha y),\ 6\beta-4\beta h\bigr)\succeq0.
$$

Here $h=m(x,y)\le1/2$ and $m(s,t)\le(s+t)/2$. The actual physical weight is $\operatorname{diag}(b_-+4\beta+2r,b_++2r)$; its differences from $\mathcal A^0$ are $s_-=b_--2\beta+2r$ and $s_+=b_+-2\beta$. Writing $\Lambda=\log(\alpha/\beta)$,

$$
b_+=4\beta\int_0^1q e^{q\Lambda}dq,\quad b_-=4\beta\int_0^1(1-q)e^{q\Lambda}dq,\quad
s_+\ge\tfrac43\beta\Lambda,\quad s_-\ge2r+\tfrac23\beta\Lambda.
$$

The inequalities follow from $e^{q\Lambda}\ge1+q\Lambda$. For $I=[r_0,r_1]$, put $\beta_0=(1-r_1)/2$, $s_I=(2/3)\beta_0\log((1+r_0)/(1-r_0))$. The added pair budget is $\operatorname{diag}(s_+,xs_++ys_-,xs_-+ys_+,s_-)$, so $\mathcal M(r,0,\eta)\succeq s_I I_4$ at every ratio. In reverse coordinate $u=k^2/(1+k^2)$, $v=1/(1+k^2)$, $\theta=k/(1+k^2)$, the derivative estimates of (1130.19) apply unchanged: they use only $a\ge\beta_0$, $|u'|,|v'|,|a'|\le2$, $|\theta'|\le1$, $\|R\|\le2$, $\|R'\|<3$, $|d'|\le6$. Consequently

$$
K_I=26/\beta_0+34/\beta_0^2+48/\beta_0^4,\quad
\varepsilon_I=\min\{1,s_I/(2K_I)\},\quad c_I=s_I/2
$$

prove the reverse strip, uniformly on both unbounded ratio tails. Negative $k$ is covered by the same signed real eigenbasis or diagonal conjugation.

For (ii), conjugate (1130.6) by $V_\omega\otimes V_\omega$, $V_\omega=\left(\begin{smallmatrix}\cos(\omega/2)&\sin(\omega/2)\\\sin(\omega/2)&-\cos(\omega/2)\end{smallmatrix}\right)$, in row order $(00,01,10,11)$. Signed $r$ has a removable analytic extension through zero, with $m=1/2-r^2/6+O(r^4)$, $b_\pm=1\pm r/3+O(r^2)$. Exactly, at every ratio,

$$
\widehat{\mathcal M}(0,\omega,\eta)=\operatorname{diag}(3-2h,1-2h,1-2h,1-2h).
$$

Split hard coordinate $00$ from $(01,10,11)$ as $\widehat{\mathcal M}=\left(\begin{smallmatrix}D&C\\C^T&B\end{smallmatrix}\right)$ and $\mathcal E=B-C^TD^{-1}C$. At $r=\eta=0$, $D=2$, $C=0$, $B=0$. Put $z=\cos\omega$, $s=\sin\omega$. The complete first $r$ coefficients and their first $\eta$ derivatives there are

$$
\begin{gathered}
D_r=1+z/3,\quad C_r=(2s/3,2s/3,0),\quad
\mathcal E_r=H=\begin{pmatrix}1-z&0&-s/3\\0&1-z&-s/3\\-s/3&-s/3&1-z/3\end{pmatrix},\\
D_{r\eta}=0,\quad C_{r\eta}=(-11s/24,11s/24,0),\quad
\mathcal E_{r\eta}=H_1=\tfrac{s}{24}\begin{pmatrix}0&0&1\\0&0&-1\\1&-1&0\end{pmatrix}.
\end{gathered}
\tag{1131.3}
$$

One direct derivation uses $N=\left(\begin{smallmatrix}z&s\\s&-z\end{smallmatrix}\right)$, $p=(I+rN)/2$, $L_N(Z)=NZ$, $R_N(Z)=ZN$. The physical $W$ slack has first coefficient $2z|00\rangle\langle00|+2s[x(|10\rangle\langle00|+|00\rangle\langle10|)+y(|01\rangle\langle00|+|00\rangle\langle01|)]$. The remaining budget has coefficient $(1-z)I+(xL_N+yR_N)/3$. For the source, $4h(S+RR^T/d)$ has coefficient $(L_N+R_N)/2$ at $\eta=0$ and mixed coefficient $(L_N-R_N)/12-s(|K\rangle\langle I|+|I\rangle\langle K|)/24$, where $K=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and these rank-one operators use real entry vectors. These follow directly from $n_\pm=1/2\pm r\eta/12+O(r^2)+O(r\eta^3)$, $f_\pm=1/2\pm r\eta/8+O(r\eta^3)$ and $x=1/2+\eta/4+O(\eta^3)$. Subtracting gives (1131.3); $C(0,\omega,\eta)=0$ makes the Schur correction quadratic in $r$.

Write $\rho=\sin(\omega/2)$, $c_0=\cos(\omega/2)$, $J=\operatorname{diag}(\rho,\rho,1)$. The two leading angular quotients are

$$
A_0=\begin{pmatrix}2&0&-2c_0/3\\0&2&-2c_0/3\\-2c_0/3&-2c_0/3&2(1+\rho^2)/3\end{pmatrix},\quad
B_0=\tfrac{c_0}{12}\begin{pmatrix}0&0&1\\0&0&-1\\1&-1&0\end{pmatrix},\quad H=JA_0J,\ H_1=JB_0J.
$$

The antisymmetric eigenvalue of $A_0$ is $2$. With $q=\rho^2$, its symmetric block has trace $(8+2q)/3$ and determinant $(4+20q)/9$, hence its smaller eigenvalue is at least determinant/trace $=1/6+19q/[6(4+q)]$. Thus $A_0\succeq I/6$ including $\rho=0$.

The needed angular division holds for the complete Schur block, not merely its leading coefficient. At $\omega=0$, $R=(\alpha^2,0,0,\alpha\beta)^T$, $d=\alpha^2$; the terms $S_{03}=-\alpha\beta$ and $R_0R_3/d=\alpha\beta$ cancel. Thus the full gap is exactly the diagonal (1130.7) at every ratio, and ALL offdiagonal entries and their ratio derivatives vanish. The cross entries satisfy

$$
g_+=4\int_0^1\alpha^q\beta^{1-q}[qx+(1-q)y-x^qy^{1-q}]dq,\quad
g_\pm(r,0)=\partial_\eta g_\pm(r,0)=0;
$$

use swapped weights for $g_-$. Also $h'(0)=0$, so $\mathcal E(r,0,0)=\operatorname{diag}(0,0,b_--2\beta)$ and $\partial_\eta\mathcal E(r,0,0)=0$. Angle reversal conjugates the soft coordinates by $\operatorname{diag}(-1,-1,1)$; the upper $2\times2$ block is even and its connections to $11$ are odd. At $r=0$ the value and first $\eta$ derivative at $\eta=0$ vanish for every angle. Joint analytic division therefore gives divisors $r\omega^2$, $r\omega$, $r$ respectively, for BOTH matrices. Since $\sin(\omega/2)/\omega$ is nonzero at zero, there are jointly analytic removable quotients

$$
\mathcal E(r,\omega,0)=rJA(r,\omega)J,\quad
\partial_\eta\mathcal E(r,\omega,0)=rJB_1(r,\omega)J,\quad
A(0,\omega)=A_0,\ B_1(0,\omega)=B_0.
$$

Taylor division in $\eta$ is also joint: $\mathcal E=rJ(A+\eta B_1)J+\eta^2\mathcal K(r,\omega,\eta)$. At $r=0$, $\mathcal K=[(1-2h)/\eta^2]I$, with removable value $I/12$ at zero, and $\mathcal K\succeq I/48$ for $|\eta|\le1$. Indeed, for $q=|\eta|/2\le1/2$, $1-\tanh(q)/q=\int_0^1\tanh^2(tq)dt\ge q^2/12$, using $\tanh v\ge v/2$ on $[0,1/2]$.

All continuity statements here are uniform on the compact angle interval. Choose $0<d_0\le1/4$ with $D\ge1$ for $|r|\le d_0$, $|\eta|\le1$. On it let $L_A=1+\sup\|\partial_r A\|$, $L_B=1+\sup\|B_1\|$, $L_K=1+\sup\|\partial_r\mathcal K\|$; these are finite by the proved analytic divisions. Set

$$
\eta_0=\min\{1,(24L_B)^{-1}\},\quad r_{\rm loc}=\min\{d_0,(12L_A)^{-1},(96L_K)^{-1}\}.
$$

Then $A\succeq I/12$, $A+\eta B_1\succeq I/24$, $\mathcal K\succeq I/96$, and $\mathcal E\succeq rJ^2/24+\eta^2I/96$ for $0\le r\le r_{\rm loc}$, $|\eta|\le\eta_0$. This proves positivity in the joint limit without any relative-rate restriction.

For all remaining ratios put $t=x\in[0,1]$. The exact quotients

$$
n_+=\frac{\alpha x-\beta y}{x-y}\frac{\eta}{\eta+\Lambda},\qquad
n_-=\frac{\beta x-\alpha y}{x-y}\frac{\eta}{\eta-\Lambda},\qquad h=\tanh(\eta/2)/\eta
$$

have removable interior coincidences. As $t\to1$, $(h,n_+,n_-,f_+,f_-)\to(0,\alpha,\beta,\alpha,\beta)$; as $t\to0$, the last four limits swap. These limits, and each fixed number of $r$ derivatives, are uniform on compact signed-radius sets: differentiate $\eta/(\eta\pm\Lambda)$ with bounded $\Lambda$ and its derivatives. Thus $K_G=1+\sup\|\partial_r\widehat{\mathcal M}\|<\infty$ on $|r|\le r_{\rm loc}$, all angles and $t\in[0,1]$. No endpoint derivative in $t$ is used. Since $h$ decreases with $|\eta|$, put $\mu=1-2h(\eta_0)>0$ and $r_* =\min\{r_{\rm loc},\mu/(2K_G)\}$. Outside the local ratio interval, $\widehat{\mathcal M}\succeq\mu I/2$. Completing the hard square locally, with $K_T=1+\sup\|D^{-1}C\|$ over $0\le r\le r_*$, all angles and $|\eta|\le\eta_0$, gives $\widehat{\mathcal M}\succeq[r\rho^2+\eta^2]I/(96K_T^2)$. Taking $c_* =\min\{1/(96K_T^2),\mu/4\}$ proves (1131.2), including both infinite-ratio tails.

Homogeneity restores all $x,y>0$. For Hermitian $D$, (1128.17) gives $q_{1/2,1/2}(D)=q_p(D)$, including scalar and imaginary coordinates, so both budgets follow. For the SAME full Hermitian contraction, the exact dual and its marginal-preserving Riesz assembly give

$$
Q_{p,\tau}(T)=\sum_j\tau_jq_p(T_{jj})-q_p(\bar T)+\sum_{j<k}q_{\tau_j,\tau_k}(T_{jk})
\le\sum_j\tau_j\operatorname{Tr}\mathcal A_p(T^2)_{jj}\le K(r).
$$

Only the nonnegative centering term was discarded. Proposition 1128.2 retains both partial traces of $H$, Hermitian traceless $S,D$, and arbitrary complex traceless $W$; the dimension-one reduced space is zero. Restoring $D$ by (1128.5) preserves $L,M$. In (1128.1) keep $C_\epsilon=\epsilon^2(S-D)/(1+\epsilon^2)$: the retained source/reference marginals remain $p,Q_\epsilon$, and BOTH original environment marginals are exactly $\tau+t(D+C_\epsilon)$. For $\epsilon=t^4$, (1128.4) gives the stated Hessian bound on the limiting actual ratio when $L>0$; the zero-cost paths are exact zero-loss, zero-residual products. Under $U=\operatorname{diag}(e^{i\phi},1)$, conjugate $p,H$ and replace $W$ by $e^{-i\phi}W$; return, cost and both original constraints are covariant. This proves (1131.1) for every phase. $\square$

The physical Hessian, complex dual and transport are inherited from §1128; the weight and exact gap are §§1129–1130; the scalar weighted lemma and optimum are §1126 and XVIII Theorem 1079.2, with row/column antecedents XVII §§1041–1043 and §1128's correction. The additions are the reverse compact strip, all-orientation small-radius region and joint angular closure. This is a repo-derived analytic result, not an exhaustive literature-priority claim. An initial Codex derivation and separate conditional Pro review were followed by this serial independent Codex CLI audit using the Theory writing skill; the full endpoint identities and constants above discharge the review's qualifications. No Lean verification or additional reviewer consensus is claimed.

The assertions are Hessian bounds with TWO original marginal constraints at each fixed faithful finite datum and tangent. There is no uniform finite-loss remainder over escaping data. General larger-radius orientations, the nonlinear universal $C(2)$ and $C(2)=6$ remain unresolved. A tiny exact replay of the angular lower bound is:
```python
from sympy import symbols, cancel, Rational
q = symbols('q')
assert cancel((4+20*q)/(3*(8+2*q))-Rational(1,6)-19*q/(6*(4+q))) == 0
```

## 追加锚（本行以下为增补区）
