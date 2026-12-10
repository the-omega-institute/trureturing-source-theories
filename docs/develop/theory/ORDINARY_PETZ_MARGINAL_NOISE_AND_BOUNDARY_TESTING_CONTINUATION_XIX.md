# Ordinary Petz marginal noise and boundary testing, continuation XIX

This volume continues [Continuation XVIII](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVIII.md). It gives ordinary mathematical proofs for the same physical controlled-unitary experiments and uses their inherited notation.

## 1082. Joint near-unitary reference collapse at finite tilt

Section 1079.1 gives the exact return at a reference approaching rank one. Section 1081.1 takes the phase mean to one at a fixed faithful reference. The return and entropy loss vanish at different orders, so a uniform absolute estimate at the support boundary alone does not evaluate the normalized score in a joint limit.

**Theorem 1082.1 (Joint limit and its sharp supremum).** Fix a qubit density $A=\left(\begin{smallmatrix}p&c\\\bar c&1-p\end{smallmatrix}\right)$ and a finite $\beta\ge0$. Put
$$
 a=1+\beta^2,\qquad S=a+\varepsilon^2,\qquad
 B_\varepsilon=S^{-1}
 \begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&a\end{pmatrix},
 \qquad g=\frac{2\varepsilon}{S}.
$$
For any finite physical phase law on the unit circle with real mean $m\in[0,1)$, set $s=1-m^2$. Let $e_C$ be the actual flag-diagonal ordinary Petz trace residual and $\Delta$ its actual relative-entropy loss, as in Theorem 1079.1. Then as $(\varepsilon,s)\to(0,0)$ with both coordinates positive, independently of their relative rates,
$$
 e_C=\sqrt{N_*}\,\mathbb E|\operatorname{Im}z|
          +O_\beta(s+\varepsilon\sqrt{s}),\qquad
 N_*=4\bigl(|c-p\beta|^2+\beta^2(\operatorname{Im}c)^2\bigr).
$$
The error is uniform over physical phase laws. Arbitrary coherent environments in Theorem 1076.1 have residual at most $e_C$ and the same loss. The fair phases $m\pm i\sqrt{s}$ with equal weights attain the sharp leading residual on the same physical pair.

Write $r=\sqrt{(2p-1)^2+4|c|^2}$ and $h(r)=\operatorname{atanh}(r)/r$, with $h(0)=1$. For faithful $A$ or diagonal $A$,
$$
 \Delta/s\ \longrightarrow\ C_*=2|c|^2h(r)+p\beta^2,
$$
where the first term is zero at a pure diagonal source. At a pure nondiagonal source $\Delta/s\to+\infty$. Whenever $C_*>0$ is finite, the supremal limiting actual squared-residual score is $N_*/C_*$. Its sharp supremum over fixed sources and finite tilts with $C_*>0$ is
$$
 K_*=\max_{0\le r\le1}\left(2+2r+\frac{2r}{\operatorname{atanh}(r)}\right)
     =5.05769147617487649\ldots .
$$
The third term at $r=0$ is $2$ and at $r=1$ is $0$. At a fixed pure nondiagonal source the optimized limiting score is zero.

*Proof.* Write $P=\Phi_m(A)$ and $T_{\varepsilon,z}=K_{\varepsilon,z}P K_{\varepsilon,z}^*$. In the square-root formula of Theorem 1079.1,
$$
 K_{\varepsilon,z}=
 \sqrt{\frac{S+2\varepsilon d}{S+2\varepsilon}}\,
 (\widetilde B+\varepsilon I)V_z^*(\widetilde Q+\varepsilon dI)^{-1},
 \qquad d=\sqrt{1+s\beta^2},
$$
where $\widetilde B=SB_\varepsilon$, $\widetilde Q=S\Phi_m(B_\varepsilon)$ and $V_z=\operatorname{diag}(1,z)$ on the unit circle. Extend the expression by writing $V_z^*=\operatorname{diag}(1,\bar z)$ for any complex $z$. The determinant in the rational inverse is $\varepsilon d(S+2\varepsilon d)$. At $\varepsilon=0$ the product of the numerator matrices is identically zero for every extended $z$, since the first factor has only its lower diagonal entry nonzero and the adjugate has only its upper diagonal entry nonzero. Canceling $\varepsilon$ gives a smooth function of $(\varepsilon,m)$ near $(0,1)$, affine in $\bar z$, with endpoint
$$
 K_{0,z}=\begin{pmatrix} d^{-1}&0\\\beta(1-m\bar z)/d&\bar z\end{pmatrix}.
$$
Since $K_{\varepsilon,1}=I$ at $m=1$, for a phase $z=x+iy$ the smooth dependence at that point gives
$$
 K_{\varepsilon,z}=I+yJ_\varepsilon+O_\beta(s+1-x),\qquad
 J_\varepsilon=J_0+O_\beta(\varepsilon),\qquad
 J_0=\begin{pmatrix}0&0\\ i\beta&-i\end{pmatrix}.
$$
Here $J_\varepsilon$ is the derivative in $y$ of the extended expression at $m=1,z=1$. The bound holds even for rare phases far from $1$, by affine dependence on $\bar z$ and bounded derivatives in $m$. Since $P=A+O(s)$, multiplication yields
$$
 A-T_{\varepsilon,z}=-y(J_0A+AJ_0^*)+
 O_\beta(s+1-x+y^2+\varepsilon|y|).
$$
All matrix bounds can be taken in trace norm. The phase law satisfies $\mathbb E(1-x)=1-m\le s$ and $\mathbb E y^2\le s$. The reverse triangle inequality therefore proves the residual estimate. The Hermitian coefficient has upper-left entry zero, upper-right entry $i(\beta p-c)$, and lower-right entry $2\beta\operatorname{Im}c$. Its determinant is nonpositive, so the squared trace norm is its squared trace minus four times its determinant, giving $N_*$. Cauchy–Schwarz gives $\mathbb E|y|\le\sqrt{s}$ with equality on the fair phases. A diagonal two-dimensional environment realizes those phases with the original return. The comparison for arbitrary coherence is the exact same-pair decoder of Theorem 1076.1.

For the loss use the exact entropy derivative of Theorem 1078.1. Let $\mathbf a=(u_a,z_a)$ and $\mathbf b=(u_b,z_b)$ be the source and reference Bloch vectors with real transverse two-vectors $u_a,u_b$. Then $z_a=2p-1$, $|u_a|^2=4|c|^2$, $u_b=(\beta g,0)$, and $z_b\to-1$. For $v\in[1-s,1]$ write
$$
 R_v(x)=\sqrt{z_x^2+v|u_x|^2},\qquad
 \phi_v(x)=\frac{|u_x|^2}{2}h(R_v(x)),\qquad
 j(t)=h'(t)/t .
$$
The function at a pure pole is defined by its zero transverse integral. With $G(v)=\phi_v(\mathbf a)-\phi_v(\mathbf b)-D\phi_v(\mathbf b)[\mathbf a-\mathbf b]$, the actual loss is $\int_{1-s}^1G(v)\,dv$, as an improper integral at a pure coherent source. Since $h(t)+t^2j(t)=1/(1-t^2)$, direct differentiation at the faithful reference gives
$$
 \begin{aligned}
 G(v)&=\phi_v(\mathbf a)-h(R_v(\mathbf b))u_a\cdot u_b\\
 &\quad+\frac{|u_b|^2}{2}
 \left[\frac1{1-R_v(\mathbf b)^2}
       -j(R_v(\mathbf b))(v\,u_a\cdot u_b+z_a z_b)\right].
 \end{aligned}
$$
Uniformly for $v\in[1-s,1]$, the reference gap is $1-R_v(\mathbf b)^2=g^2[1+(1-v)\beta^2]$. In particular $h(R_v(\mathbf b))=O_\beta(1+|\log g|)$ and
$$
 |u_b|^2j(R_v(\mathbf b))=
 \frac{\beta^2/[1+(1-v)\beta^2]-\beta^2g^2h(R_v(\mathbf b))}
 {R_v(\mathbf b)^2}\ \longrightarrow\ \beta^2
$$
uniformly in the same interval. Thus the reference part converges uniformly to $\beta^2(1+z_a)/2=p\beta^2$ along any joint path. For faithful $A$ the source term is continuous at $v=1$, and for diagonal $A$ it vanishes identically. For pure nondiagonal $A$, the infimum of $\phi_v(\mathbf a)$ in that interval tends to infinity. These limits prove the assertions about $\Delta/s$ and, with the optimized residual estimate, the normalized score.

For its sharp supremum set $u=2\operatorname{Re}c$, $w=-2\operatorname{Im}c$, $L=u^2+w^2$ and $H=h(r)$. For $L>0$ with $A$ faithful the score is
$$
 \frac{(u-2p\beta)^2+(1+\beta^2)w^2}{(H/2)L+p\beta^2}.
$$
This is a Rayleigh quotient in $(\sqrt{HL/2},\sqrt p\,\beta)$ of a real symmetric positive semidefinite matrix whose diagonal entries are $2/H$ and $4p+w^2/p$, and whose off-diagonal entry is $-2pu/\sqrt{(HL/2)p}$. Positivity follows directly from the sum of squares in the numerator. The quotient is bounded by the trace, which satisfies
$$
 \frac2H+4p+\frac{w^2}{p}
 \le\frac2H+4+\frac{r^2-1}{p}
 \le\frac2H+2+2r
$$
because $p\le(1+r)/2$ and $r<1$. When $L=0$ and $C_*>0$ the score is $4p$, also within the bound. For sharpness, fix $p\in(0,1)$, put $H_0=h(|2p-1|)$, and choose the real source coherence $c=-\beta/(2H_0)$ for each sufficiently small fixed $\beta>0$. The source is faithful and the joint limiting scores tend to $4p+2/H_0$ as these fixed parameter pairs range over $\beta\downarrow0$. Taking $p=(1+r)/2$ attains the supremum over $r$ in the limit. The optimizer and the stated decimal are given by Theorem 1078.3. $\square$

The normalized assertion for faithful or diagonal sources requires a positive limiting loss coefficient. The cases of a moving source with vanishing coefficient or an unbounded ratio of reference transverse coordinate to $g$ remain open in this argument. The proof extends the finite-tilt calculation of the independent Codex CLI review to arbitrary joint rates by canceling the return numerator before expanding and by integrating the actual entropy derivative. These estimates are repository-derived.

## 追加锚（本行以下为增补区）

## 1083. Logarithmic score at the matching pure source pole

**Theorem 1083.1 (Sharp logarithmic decay).** Use Theorem 1082.1 with the fixed source $A=|1\rangle\langle1|$ and fixed finite $\beta>0$. Along any joint limit $\varepsilon,s\downarrow0$,
$$
 \Delta=\tfrac12 s\beta^2g^2\log(1/g)(1+o(1)),\qquad
 \sup_{\mathbb E z=m}\frac{e_C^2}{\Delta}
   =\frac{2+o(1)}{\log(1/g)} .
$$
The same supremum holds for the actual controlled-unitary model, including arbitrary coherent environments. Equal weights on the phases $m\pm i\sqrt{s}$ attain the asymptotic coefficient.

*Proof.* The loss integral in Theorem 1082.1 now has $u_a=0$ and $z_a=-1$. Put $R=R_v(\mathbf b)$ and $z_b=-\sqrt{1-(1+\beta^2)g^2}$ for small $g$. Its integrand is
$$
 G(v)=\frac{\beta^2g^2}{2}\left[
 \frac{1+z_b/R^2}{1-R^2}-\frac{z_b h(R)}{R^2}\right].
$$
Here $1-R^2=g^2[1+(1-v)\beta^2]$ and $1+z_b/R^2=O_\beta(g^2)$. Uniformly on $v\in[1-s,1]$ the first term in brackets is bounded and the second is $\log(1/g)+O_\beta(1)$. Integrating gives the stated loss for all paths.

The canceled $K_{\varepsilon,z}$ of Theorem 1082.1 is smooth in $(\varepsilon,m,\operatorname{Re}z,\operatorname{Im}z)$. For this $A$, $\Phi_m(A)=A$. Write $R_{\varepsilon,m,z}=A-K_{\varepsilon,z}A K_{\varepsilon,z}^*$. At $\varepsilon=0$ the second column of $K_{0,z}$ is $(0,\bar z)^{\mathsf T}$, so $R_{0,m,z}=0$ on the unit circle. Consequently the extended smooth difference $R_{\varepsilon,m,z}-R_{0,m,z}$ agrees with $R_{\varepsilon,m,z}$ on physical phases and has derivatives in $(m,\operatorname{Re}z,\operatorname{Im}z)$ of order $O_\beta(\varepsilon)$ on the compact phase disk near $m=1$. This follows by integrating the bounded mixed derivatives in $\varepsilon$. The difference vanishes at $m=1,z=1$. Taylor expansion in real coordinates gives
$$
 R_{\varepsilon,m,z}=y H_\varepsilon+
 O_\beta\bigl(\varepsilon(s+1-x+y^2)\bigr),\qquad z=x+iy,
$$
where the $y$-derivative of $R_{0,1,z}$ at $z=1$ is zero.

At $m=1$, let $D=\operatorname{diag}(0,1)$ and $M=\sqrt{B_\varepsilon}$. Differentiating $K_{\varepsilon,z}=M\operatorname{diag}(1,\bar z)M^{-1}$ gives $-iMDM^{-1}$. Since $M$ is real symmetric, $H_\varepsilon$ has zero diagonal and off-diagonal modulus $M_{01}(M^{-1})_{11}$. The two-by-two square-root formula thus gives
$$
 \|H_\varepsilon\|_1=2 M_{01}M_{00}/\det M
   =\beta g\,\frac{1+\varepsilon}{1+g}.
$$
Taking expected trace norms in the expansion gives
$e_C=\|H_\varepsilon\|_1 \mathbb E|y|+O_\beta(\varepsilon s)$.
As $\varepsilon/g\to (1+\beta^2)/2$, the error is $o(g\sqrt{s})$. Cauchy–Schwarz and the fair phases give the sharp coefficient in the squared residual. Apply the decoder of Theorem 1076.1 and the diagonal-environment attainment to recover the same supremum for the whole controlled-unitary model. $\square$

Together with Theorem 1082.1 this decides every fixed source at finite fixed tilt in the simultaneous limit. At $\beta=0$ and diagonal $A$ the loss and residual vanish at every parameter. The normalized behavior for a moving near-pole source still requires estimates uniform in its population and coherence.

## 追加锚（本行以下为增补区）

## 1084. Sharp relative ordinary Petz bound at a moving source pole

Use the physical experiment of Theorems 1076.1 and 1082.1. The qubit source is $A=\left(\begin{smallmatrix}p&c\\\bar c&1-p\end{smallmatrix}\right)$, and
$$
 B=S^{-1}\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix},
 \quad S=1+\beta^2+\varepsilon^2,\quad g=2\varepsilon/S .
$$
The real phase mean is $m\in[0,1)$, $s=1-m^2$, and all phase laws use unit-circle phases. Write $\Delta=D(A\Vert B)-D(\Phi_m A\Vert\Phi_m B)$ and $e_C=\mathbb E\|A-K_z\Phi_m(A)K_z^*\|_1$ for the actual quantities. Use unhalved trace norm.

**Theorem 1084.1 (The sharp bound at a moving source pole).** Fix $M<\infty$. As $\varepsilon,s,p\to0$ with $\varepsilon,s>0$, uniformly for $0\le\beta\le M$, all physical sources including singular ones, and all finite phase laws with the stated mean, put $L=\log(1/\sqrt{g^2+p})$. Whenever $\Delta>0$,
$$
 L\,e_C^2/\Delta \le 2(1+\beta^2)+o_M(1).
$$
The bound holds for the original coherent-environment residual by the exact same-pair comparison. For each fixed $\beta$, choose any fixed $0<q<1/2$, put $p=B_{00}$ and $c=B_{01}+iqg$. These faithful physical sources and the fair phases $m\pm i\sqrt{s}$ attain the coefficient $2(1+\beta^2)$ along every relative rate $\varepsilon,s\to0$.

*Proof.* Write Bloch vectors $a=(u_a,z_a)$, $b=(u_b,z_b)$, with real transverse vectors, $u_b=(\beta g,0)$, $z_a=2p-1$. Let $D=A-B$, $d=a-b=(d_u,d_z)$ and $w=\beta|d_z|$. At each phase, $B-K_z\Phi_m(B)K_z^*=0$ exactly, since $Q=\Phi_m(B)$ and $V_z$ is unitary. Therefore the actual residual is $D-K_z\Phi_m(D)K_z^*$, linear in the full displacement.

In the canceled square-root expression of Theorem 1082.1, $K_z$ extends smoothly in $(\varepsilon,m,\beta,\operatorname{Re}z,\operatorname{Im}z)$ to $\varepsilon=0$, uniformly for compact $\beta$ near $m=1$ and the closed phase disk. At $m=1,z=1$ it is the identity at every $\varepsilon,\beta$. The derivative with respect to $y=\operatorname{Im}z$ at $\varepsilon=0,m=1,z=1$ is $J=\left(\begin{smallmatrix}0&0\\i\beta&-i\end{smallmatrix}\right)$. Taylor expansion in $m,x=\operatorname{Re}z,y$ from that point, and then in $\varepsilon$ for the $y$-derivative, gives
$$
 D-K_z\Phi_m(D)K_z^*=-y(JD+DJ^*)+
 O_M\bigl((s+1-x+y^2+\varepsilon|y|)(|d_u|+w)\bigr).
$$
For the factor $w$, split $D$ into its diagonal and transverse parts. On a diagonal displacement the branch residual at $\beta=0$ vanishes on the unit circle identically, including its $y$-derivative at $z=1,m=1$ in the extended formula. Subtract that extended residual at $\beta=0$ before applying Taylor. The resulting function and the derivatives used for the Taylor remainder have an extra factor $\beta$ by integrating their bounded $\beta$-derivatives. For the transverse displacement, linearity alone supplies $|d_u|$. These estimates include phases far from 1 since the phase disk is compact, $1-m\le s$, and $(1-x)^2\le2(1-x)$. The estimate holds in trace norm. Since $\mathbb E(1-x)\le s$, $\mathbb Ey^2\le s$,
$$
 e_C=\|JD+DJ^*\|_1\,\mathbb E|y|
       +O_M\bigl((s+\varepsilon\sqrt{s})(|d_u|+w)\bigr).
$$
From the zero first diagonal entry and the determinant of the Hermitian derivative, its squared norm is $4(|D_{01}-\beta D_{00}|^2+\beta^2(\operatorname{Im}D_{01})^2)$. In particular it is bounded in norm by $\sqrt{1+\beta^2}|d_u|+w$.

For the loss use the exact two-square formula of Theorem 1078.1. Put $k_x=1-t^2(z_x^2+v|u_x|^2)$, $v\in[1-s,1]$. The first square is $|d_u+(k_b-k_a)u_b/k_b|^2/k_a$. Set $l=g^2+p$ and restrict $t$ to $1-t^2\in[l,1/2]$. On this interval $1/k_a\ge W(t)=(1-t^2+4p)^{-1}$. Since $k_b-k_a=t^2(z_a^2-z_b^2+v(|u_a|^2-|u_b|^2))$, the vector in that square has the form $d_u+\chi f(t)$ for a constant transverse vector $\chi$ at each $v$, with $f=t^2/k_b$. Completing the weighted square over all $\chi$ gives
$$
 \int W(t)|d_u+\chi f(t)|^2dt\ge
 |d_u|^2\left[\int W(t)dt-\frac{(\int W(t)f(t)dt)^2}{\int W(t)f(t)^2dt}\right],
$$
with these integrals restricted to the same interval. In the coordinate $u=1-t^2$, $W=(u+4p)^{-1}$, $dt=|du|/(2\sqrt{1-u})$, and
$k_b=u+t^2g^2(1+(1-v)\beta^2)$. Thus $W\asymp 1/u$, $f\asymp_M1/u$, and $\int W=L+O(1)$ since $p\le l$ and $L=\frac12\log(1/l)$. Also $\int W f=O_M(l^{-1})$ and $\int W f^2\gtrsim_M l^{-2}$ by its restriction to $[l,2l]$. Integrating in $v$ and keeping the factor $1/2$ gives
$$
 \Delta/s\ge \tfrac12 |d_u|^2(L-O_M(1)).
$$

For the radial displacement set $\eta=l^{1/8}$. If $w\ge\eta|d_u|$ and $w>0$, then $|d_u|\le M|d_z|/\eta$, $|u_a+u_b|\lesssim_M\sqrt l$, and $z_a+z_b\to-2$. Hence $|k_b-k_a|\ge c\, |d_z|$ on $1-t^2\in[g^2,2g^2]$ for sufficiently small $l$, uniformly in $v$. In that interval $k_b\lesssim_M g^2$ and $k_a\lesssim l$. The reverse triangle inequality gives
$$
 |d_u+(k_b-k_a)u_b/k_b| \gtrsim_M w/g
$$
because $g/\eta\to0$. The interval has $t$-length comparable to $g^2$. Thus $\Delta/s\gtrsim_M w^2/l$. The residual upper bound implies $L e_C^2/\Delta\lesssim_M Ll/\eta^2\to0$ in this case. If $w<\eta |d_u|$, apply the transverse loss bound and the norm upper bound using $\mathbb E|y|\le\sqrt{s}$. This gives the asserted coefficient. The remaining case $w=|d_u|=0$ implies $\Delta=0$, since $A=B$ for $\beta>0$ and both states are diagonal for $\beta=0$.

To attain the coefficient take $D_{00}=0$ and $D_{01}=iqg$, so $\det A=(1/4-q^2)g^2>0$, $d_u\perp u_b$, $|d_u|=2qg$, and $w=0$. The first square splits exactly into $|d_u|^2/k_a$ plus the squared reference correction. Here $k_a,k_b\asymp_{M,q}1-t^2+g^2$, $k_b-k_a=vt^2|d_u|^2$, and
$$
 \int_0^1(1/k_a)dt=\log(1/g)+O_{M,q}(1)
$$
uniformly in $v$. The two remaining nonnegative integral terms are $O_{M,q}(g^2)$ per $v$. Indeed the correction is bounded by $C g^6\int_0^1(1-t^2+g^2)^{-3}dt=O(g^2)$, and the second square by $C g^4\int_0^1(1-t^2+g^2)^{-2}dt=O(g^2)$. Thus $\Delta/s=\tfrac12 |d_u|^2(\log(1/g)+O_{M,q}(1))$, while $L=\log(1/g)+O_M(1)$. The derivative norm is $\sqrt{1+\beta^2}|d_u|$. The fair phases give $\mathbb E|y|=\sqrt{s}$ and a two-dimensional flag environment realizes $e=e_C$. This proves sharpness. $\square$

## 1085. Exact imaginary-coherence coefficient and its sharp uniform four bound

**Theorem 1085.1 (An exact all-mean imaginary-coherence slice).** Use the controlled ordinary Petz experiment of Theorem 1076.1 with any faithful qubit reference $B=(I+x\sigma_x+z_b\sigma_z)/2$, after using a diagonal unitary to arrange $x\ge0$. Take $A=B+y\sigma_y/2$, where $0<|y|\le g=\sqrt{1-x^2-z_b^2}$. Set $s=1-m^2>0$ at any physical real phase mean $m\in[0,1)$, $\beta=x/g$, and $d=\sqrt{1+s\beta^2}$. Write $r_B=\sqrt{x^2+z_b^2}$, $r_Q=\sqrt{m^2x^2+z_b^2}$ and $h(r)=\operatorname{atanh}(r)/r$, with $h(0)=1$. The maximum squared actual compressed residual at the prescribed mean is
$$
  \max e_C^2=y^2\bigl[1+m^2-2m^2/d\bigr].
$$
The fair phases $m\pm i\sqrt{s}$ attain it and also realize the maximum original physical residual with a diagonal environment. The exact supremum of the actual squared-residual score over admissible sources of this form and phase laws is
$$
 \sup_{0<|y|\le g,\ \mathbb Ez=m} \frac{e_C^2}{\Delta}
 =\frac{2[1+m^2-2m^2/d]}{h(r_B)-m^2h(r_Q)}
 \le4.
$$
The supremum over references and means equals four. It can be approached with faithful source and reference both collapsing to the same pole, $g\to0$, $m\to1$, and $\beta\to\infty$.

*Proof.* Let $M=\sqrt B$, $Q=\Phi_m(B)$ and $V_Z=\operatorname{diag}(1,Z)$ for a phase $Z=X+iY$. The branch residual vanishes at $A=B$, hence at $A=B+D$ it is $D-M V_Z^*Q^{-1/2}\Phi_m(D)Q^{-1/2}V_Z M$. Here $D=y\sigma_y/2$ and $\Phi_m(D)=mD$. For a real symmetric $2\times2$ matrix $H$, $H\sigma_yH=(\det H)\sigma_y$. Use this for $Q^{-1/2}$ and $M$, whose determinants are $2/(gd)$ and $g/2$. Conjugation by $V_Z$ sends $\sigma_y$ to $X\sigma_y+Y\sigma_x$. With $N=(2/g)M\sigma_x M$, the residual is therefore
$$
 \frac y2\bigl[(1-mX/d)\sigma_y-(mY/d)N\bigr].
$$
The real symmetric matrix $N$ has trace $2\beta$ and determinant $-1$. For real $a,b$, $\det(a\sigma_y+bN)=-a^2-b^2$, by multiplying the two-by-two entries. Hence $\|a\sigma_y+bN\|_1^2=4[a^2+(1+\beta^2)b^2]$. The squared branch trace norm divided by $y^2$ is
$$
 (1-mX/d)^2+(m^2/d^2)(1+\beta^2)Y^2 .
$$
The phase law satisfies $\mathbb EX=m$, $\mathbb EY=0$, and $\operatorname{Var}(X)+\mathbb EY^2=s$. Its expected squared branch norm divided by $y^2$ is at most
$$
 (1-m^2/d)^2+(m^2/d^2)(1+\beta^2)s=1+m^2-2m^2/d.
$$
The fair phases make $X=m$ and $Y^2=s$ in both branches. Their branch norms coincide, so Cauchy–Schwarz from mean norm to mean square is sharp. The same-pair decoder of Theorem 1076.1 bounds every original coherent-environment score by its compressed score. A diagonal environment with the two fair phases attains equality.

For the actual loss use the Bregman identity of Theorem 1078.1. Its linear term vanishes because the difference of Bloch vectors is perpendicular to the real $xz$ plane containing the entropy gradients at $B$. Thus, for every source rank,
$$
 \Delta=\frac12\int_0^{y^2}
 \left[h\!\left(\sqrt{r_B^2+u}\right)
       -m^2 h\!\left(\sqrt{r_Q^2+m^2u}\right)\right]du.
$$
At a pure endpoint the integral is improper. The bracket is nondecreasing in $u$. Its derivative in the interior is $(j(\sqrt{r_B^2+u})-m^4 j(\sqrt{r_Q^2+m^2u}))/2\ge0$, where $j(r)=h'(r)/r$ is extended continuously at zero and is nonnegative increasing by its power series. Since $s>0$, its value at zero is strictly positive. The loss divided by $y^2$ is therefore minimized in the limit $y\to0$. This proves the exact ratio formula.

For the uniform bound use $t=1-r^2$. Differentiating $h$ with respect to $\log(1/\sqrt t)$ gives
$$
 1-t\,\frac{h(r)-1}{r^2},
$$
with the endpoint at $r=0$ defined by continuity. The function $(h(r)-1)/r^2$ is increasing on $[0,1)$ by its power series. Since $g^2d^2-g^2=s x^2$, integration between the reference determinant parameters yields
$$
 h(r_B)-h(r_Q)=\log d-\frac12\int_{g^2}^{g^2d^2}
       \frac{h(\sqrt{1-t})-1}{1-t}\,dt
 \ \ge\ \log d-\frac s2[h(r_B)-1].
$$
For the last step use $x^2\le r_B^2$, and take the continuous limit if $r_B=0$. The denominator in the exact ratio is at least $s+m^2\log d$. Its numerator is $2s+4m^2(1-1/d)$, at most $4(s+m^2\log d)$. This proves four uniformly.

For sharpness let $\tau\downarrow0$ and set $g=\tau^2$, $x=\tau$, $z_b=-\sqrt{1-\tau^2-\tau^4}$, $s=\tau^4$, $y=\tau^4$. Then $B,A$ are faithful for small $\tau$, $d=\sqrt{1+\tau^2}$, and $r_B,r_Q\to1$. The previous integral and $h(r_B)=O(\log(1/\tau))$ show that the denominator of the ratio formula is $\tau^2/2+o(\tau^2)$. The numerator is $2\tau^2+o(\tau^2)$. In the actual loss integral the bracket differs from its value at zero by $O(y^2/g^2)=O(\tau^4)$ uniformly. Indeed the derivative of $h(\sqrt r)$ with respect to $r$ is $j(\sqrt r)/2=O(g^{-2})$ on the two norm ranges used there. Thus the physical score for the stated moving $y$ and the fair phases tends to four. $\square$

The independent Pro calculation also gives the exact displacement cancellation. The proof of §1084 uses the positive-square loss formula of §1078.1 to control arbitrary moving sources and arbitrarily small displacements. The high-precision matrix replay for §1085 evaluates the actual return on the stated escaping-tilt family. Both proofs are repository-derived.

## 追加锚（本行以下为增补区）

## 1086. Arbitrary population ratios at finite determinant inflation

Use the controlled ordinary Petz experiment of Theorem 1076.1 with
$$
 A=\begin{pmatrix}p&c\\\bar c&1-p\end{pmatrix},\quad
 B=S^{-1}\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\
                        \beta\varepsilon&1+\beta^2\end{pmatrix},\quad
 S=1+\beta^2+\varepsilon^2 .
$$
Put $q=B_{00}$, $g=2\sqrt{\det B}=2\varepsilon/S$, $b_{01}=B_{01}$, $x=2b_{01}=\beta g$, $P_0=p+q$, $s=1-m^2$, and $d=\sqrt{1+s\beta^2}$. The physical phase $Z$ has finite support on the unit circle and mean $m\in[0,1)$. Use $P=\Phi_m(A)$, $Q=\Phi_m(B)$, $V_Z=\operatorname{diag}(1,Z)$ and $K_Z=\sqrt B\,V_Z^*Q^{-1/2}$. The actual compressed trace residual is $e_C=\mathbb E\|A-K_Z P K_Z^*\|_1$ and the loss is $\Delta=D(A\Vert B)-D(P\Vert Q)$.

**Theorem 1086.1 (Joint residual and loss limits at arbitrary population ratios).** Assume $p,q\to0$, $\beta\to\infty$ and $d\to d_0\in(1,\infty)$. Suppose $p/P_0\to t$, $c/\sqrt{P_0}\to\zeta$ and $s\log(1/P_0)\to\ell<\infty$. Write $v=\zeta-\sqrt{1-t}$. Then
$$
 \begin{aligned}
 \frac{\Delta}{P_0}&\longrightarrow
   \log(d_0^2)(1-2\sqrt{1-t}\operatorname{Re}\zeta)+\ell|v|^2,\\
 \frac{\max_{\mathbb E Z=m} e_C^2}{P_0}&\longrightarrow
   4\big[|v|^2(1-1/d_0)^2+(1-1/d_0^2)(\operatorname{Im}v)^2\big].
 \end{aligned}
$$
The fair phases attain the leading residual and give it in the original diagonal-flag experiment. The limit of the loss coefficient vanishes precisely when $t=1/2,\zeta=1/\sqrt2$. Elsewhere the sharp limiting score is the ratio of the two displayed limits.

*Proof.* The return estimate (1087.1) below and the Hilbert–Schmidt second moments equal to two imply an $O(\sqrt q\|A-B\|_1)$ error in the mean trace residual if the same-pair displacement $A-B$ is evaluated with $K_Z^0$ in place of $K_Z$. This is $O(P_0)$. The diagonal displacement costs $O(P_0)$ as in the derivation of (1087.2). For the transverse displacement with $c_D=c-b_{01}$, the leading Hermitian residual has upper diagonal zero, off-diagonal $(1-1/d)c_D$, and lower diagonal $2\beta m\,\operatorname{Im}(c_D)\operatorname{Im}(Z)/d$. Its remaining terms have mean norm $o(\sqrt{P_0})$. The trace norm of that matrix is
$$
 2\sqrt{|c_D|^2(1-1/d)^2+
        \beta^2m^2(\operatorname{Im}c_D)^2(\operatorname{Im}Z)^2/d^2}.
$$
The bound $\mathbb E(\operatorname{Im} Z)^2\le s$ and Cauchy–Schwarz are equalities for the fair phase pair $m\pm i\sqrt s$ at equal weights. Since $g^2\asymp s q$ and $b_{01}^2=q(1-q)-g^2/4$, we have $c_D/\sqrt{P_0}\to v$. The exact same-pair comparison of Theorem 1076.1 transfers the upper bound to any coherent environment.

Set $h_B=h(\sqrt{1-g^2})$, $h_Q=h(\sqrt{1-g^2 d^2})$ for $h(r)=\operatorname{atanh}(r)/r$. If $a=(u_a,z_a)$ and $b=(u_b,z_b)$ denote physical Bloch vectors, the reference logarithms contribute exactly
$$
 R=\operatorname{Tr}(P\log Q-A\log B)
   =\log d+(h_Q-h_B)a\cdot b-s h_Q u_a\cdot u_b.
$$
The derivative identity of Theorem 1085.1 gives
$$
 h_B-h_Q=\log d-\tfrac12 s x^2\log(1/g)+O(s x^2),\qquad
 h_Q=\log(1/g)+O(1).
$$
The error is uniform for $d$ in a compact neighborhood of $d_0$ since the integrand $(h(\sqrt{1-u})-1)/(1-u)$ equals $\log(1/g)+O(1)$ between $g^2$ and $g^2d^2$. Also $1-a\cdot b=2(p+q-2 b_{01}\operatorname{Re}c)+O(pq)$ and $u_a\cdot u_b=4 b_{01}\operatorname{Re}c$. These give the reference logarithmic terms after substituting
$$
 \log(1/g)=\tfrac12[\log(1/P_0)+\log(P_0/q)+\log(1/s)]+O(1).
$$
In $R/P_0$, the last two logarithms multiply quantities of order $s q/P_0$ or $s \sqrt{q/P_0}$. Their contributions vanish by $s\log(1/s)\to0$ and boundedness of $\sqrt{w}\log(1/w)$ for $0<w\le1$. Consequently
$$
 R/P_0\longrightarrow\log(d_0^2)(1-2\sqrt{1-t}\operatorname{Re}\zeta)
                  +\ell[(1-t)-2\sqrt{1-t}\operatorname{Re}\zeta].
$$
For the source entropy term put $U=4|c|^2$, $D_A=1-|a|^2$. Its exact integral is $(U/2)\int_0^s h(\sqrt{1-D_A-uU})\,du$. From $h(\sqrt{1-r})=\frac12\log(1/r)+O(1)$ and $D_A+\theta sU\ge\theta(D_A+sU)$, its value is
$$
 s|c|^2\log(1/(D_A+sU))+O(sU).
$$
The latter estimate uses $\int_0^1-\log\theta\,d\theta=1$ and includes the pure endpoint by the improper integral. If $U=0$ the source term is identically zero. Otherwise $sU\le D_A+sU\le4P_0$, so replacing the logarithm by $\log(1/P_0)$ contributes $o(P_0)$, using $U\le4P_0$ and boundedness of $w|\log w|$ for bounded $w$. Thus the source term divided by $P_0$ converges to $\ell|\zeta|^2$. Adding it to $R/P_0$ gives the loss limit. Physicality gives $|\zeta|^2\le t$ and $1-2\sqrt{1-t}\operatorname{Re}\zeta=|v|^2+t-|\zeta|^2$. This vanishes exactly at the stated matched point. $\square$

## 1087. A sharp uniform relative bound at the matching pole

Use the qubit experiment of Theorem 1076.1. Here $K_Z=\sqrt B\,V_Z^*(\Phi_m B)^{-1/2}$ and $e_C=\mathbb E\|A-K_Z\Phi_m(A)K_Z^*\|_1$. Put $q=B_{00}=\varepsilon^2/S$, $p=A_{00}$, $g=2\varepsilon/S$, $x=2B_{01}=\beta g$, $s=1-m^2>0$ and $d=\sqrt{1+s\beta^2}$. Use unhalved trace norms. We take $p,q\to0$ and $\beta\to\infty$, so both physical states approach the negative Bloch pole. The source may be singular.

**Theorem 1087.1 (Uniform matching-pole bound for escaping tilt).** For each finite $D_0>1$, uniformly when $1<d\le D_0$, for every positive actual loss $\Delta$ and every physical finite phase law,
$$
 \frac{e_C^2}{\Delta}\le
 \frac{8(1-1/d)}{\log(d^2)+s\log(1/(p+q))}+o_{D_0}(1).
$$
The convergence requires no relation between $A-B$ and the collapsing reference spectrum. The limsup as $d\to1$ is at most $4$. Along $d\to\infty$ the score tends to zero. Thus the sharp overall upper limit in this chart is $4$. The same statements hold for the original physical residual optimized over environments. For each fixed limiting $d_0>1$ the displayed coefficient is attained along faithful matched pairs, and the overall coefficient is approached along $d\to1$.

*Proof.* Put $a=(u_a,z_a)$, $b=(u_b,z_b)$ for the Bloch vectors, $u_b=(x,0)$, $\delta u=u_a-u_b$, $\delta z=z_a-z_b$, $D=A-B$, and $P_0=p+q$. Write $c_D=D_{01}$, so $2|c_D|=|\delta u|$. Each actual phase residual equals $D-K_Z\Phi_m(D)K_Z^*$ because $K_ZQK_Z^*=B$. Set $\kappa=\beta\sqrt{s}=\sqrt{d^2-1}$. With $w=\bar Z$ the boundary comparison is
$$
 K_Z^0=\begin{pmatrix}d^{-1}&0\\\beta(1-mw)/d&w\end{pmatrix}.
$$
The estimate needed when $d\to1$ is
$$
  \bigl(\mathbb E\|K_Z-K_Z^0\|_{\mathrm{HS}}^2\bigr)^{1/2}
       =O_{D_0}(\sqrt q\,\kappa).
  \tag{1087.1}
$$
To prove it put $\alpha=1+\beta^2$ and
$$
 R=\sqrt{\left(1+\frac{\varepsilon^2+2\varepsilon}{\alpha}\right)
          \left(1+\frac{\varepsilon^2+2\varepsilon d}{\alpha}\right)},\qquad
 R_1=1+(\varepsilon^2+2\varepsilon)/\alpha .
$$
Here $\varepsilon^2/\alpha=q/(1-q)$ and $\varepsilon/\beta\asymp\sqrt q$, which allow arbitrary $\varepsilon>0$. After the exact square-root cancellation of Theorem 1079.1, the entries of $dR(K_Z-K_Z^0)$ are
$$
\begin{pmatrix}
 \varepsilon(1-mw)+\varepsilon(mw+d+\varepsilon d)/\alpha-(R-1)
 &
 (\beta\varepsilon/\alpha)[\varepsilon(w-m)+dw-m]\\
 (1-R)\beta(1-mw)+(\beta\varepsilon/\alpha)(d-mw)
 &
 \varepsilon(w-m)+\varepsilon[m+(\varepsilon+d)w]/\alpha-dw(R-1)
\end{pmatrix}.
$$
Here $R-R_1=O_{D_0}(\varepsilon(d-1)/\alpha)$ and $R_1-1=O((\varepsilon+\varepsilon^2)/\alpha)$. The two diagonal corrections with prefactor $\varepsilon/\alpha$ cancel the corresponding subtracted terms at $d=m=w=1$. Variation of those expressions has $L^2$ norm bounded by $C_{D_0}((\varepsilon+\varepsilon^2)/\alpha)(\sqrt{s}+d-1)$, using $\mathbb E|1-w|^2=2(1-m)$. Also $\mathbb E|1-mw|^2=\mathbb E|w-m|^2=s$. Thus the remaining diagonal terms cost $O(\varepsilon\sqrt{s})$. The upper-right term is $O_{D_0}((\beta\varepsilon/\alpha)[(1+\varepsilon)\sqrt{s}+d-1])$ in $L^2$. The lower-left term costs $O_{D_0}((\beta\varepsilon/\alpha)(\sqrt{s}+d-1)+((\varepsilon+\varepsilon^2)/\alpha)\kappa)$. Since $\beta\ge1$, $d-1\le C_{D_0}\kappa$, $(1+\varepsilon)\sqrt s=O(\kappa)$ and $(\varepsilon+\varepsilon^2)/\alpha=O(\sqrt q)$, these estimates give (1087.1).

The exact identities $\mathbb E K_Z^*K_Z=\mathbb E(K_Z^0)^*K_Z^0=I$ give Hilbert–Schmidt second moments equal to two. Hence replacing $K_Z$ by $K_Z^0$ in the mean norm of the residual costs at most $C_{D_0}\sqrt q\,\kappa(|\delta u|+|\delta z|)$, by applying Cauchy–Schwarz to the two linear differences. Direct multiplication of $K_Z^0\Phi_m(D)(K_Z^0)^*$ shows that the diagonal displacement costs $O_{D_0}(\kappa|\delta z|)$. Its off-diagonal entry involves $\beta(1-mZ)$, and the two diagonal corrections have means bounded by a constant times $1-d^{-2}+\beta^2s$. On the transverse displacement, the leading off-diagonal entry of the residual is $(1-1/d)c_D$, and the leading lower diagonal is $2\beta m\,\operatorname{Im}(c_D)\operatorname{Im}(Z)/d$. The first diagonal entry is zero. The discarded off-diagonal term has mean norm $O(\sqrt{s}|\delta u|)$, while the real-coherence lower diagonal term costs $O(\beta s|\delta u|)$. Use $\mathbb E|\operatorname{Re}Z-m|\le2s$ for the latter. The exact norm of the leading matrix and $\mathbb E(\operatorname{Im}Z)^2\le s$ now give
$$
 e_C\le\sqrt{2(1-1/d)}\,|\delta u|
       +O_{D_0}\bigl(\kappa[(\sqrt q+\beta^{-1}+\sqrt s)|\delta u|+|\delta z|]\bigr).
 \tag{1087.2}
$$
Indeed $(1-1/d)^2+\kappa^2/d^2=2(1-1/d)$ and $m^2\le1$. The bound in particular implies $e_C=O_{D_0}(\kappa(|\delta u|+|\delta z|))$.

For the true loss, in the two-square identity of Theorem 1078.1 use attenuation $v\in[1-s,1]$ and integration variable $t\in[0,1]$. Set $G_v=g^2+(1-v)x^2$ and $k_b=1-t^2+t^2G_v$. The second square gives
$$
 \Delta\ge\frac{x^2}{2}\int_{1-s}^{1}
 (v|\delta u|^2+|\delta z|^2)\int_0^1 \frac{t^2}{k_b^2}\,dt\,dv.
$$
Uniformly as $G_v\to0$, the inner integral is $(1+o(1))/(2G_v)$. With $1-t^2=G_v w'$, its product with $2G_v$ is the integral of $\sqrt{1-G_v w'}/[1+(1-G_v)w']^2$ over $[0,1/G_v]$, which tends to one by dominated convergence. Also $x^2\int_{1-s}^1G_v^{-1}dv=\log(d^2)$. For bounded $d$ we have $s=O_{D_0}(\beta^{-2})\to0$. This proves
$$
 \Delta_{\rm second}\ge (1-o_{D_0}(1))\log(d^2)|\delta u|^2/4 ,
$$
where $\Delta_{\rm second}$ is the contribution of the second square. For the first square restrict to $P_0\le1-t^2\le1/2$. There $k_a^{-1}\ge W=(1-t^2+4p)^{-1}$, and the vector in that square is $\delta u+f(t)\chi_v$ for $f=t^2/k_b$ and a constant vector $\chi_v$ at fixed $v$. Let $I_j=\int W f^j\,dt$ on the restricted interval. Minimizing in the constant vector gives at least $|\delta u|^2(I_0-I_1^2/I_2)$ for the integral of the first square. In the coordinate $u=1-t^2$, the gap satisfies $G_v=O_{D_0}(q)$, so $f\asymp_{D_0}1/u$, and $W\asymp 1/u$. Direct integration gives $I_0=\tfrac12\log(1/P_0)+O(1)$, $I_1=O_{D_0}(P_0^{-1})$ and $I_2\ge c_{D_0}P_0^{-2}$ by restricting to $[P_0,2P_0]$. Integrating in $v$ and combining the two squares gives
$$
 \Delta\ge \frac{|\delta u|^2}{4}
 \big[(1-o_{D_0}(1))\log(d^2)+s\{\log(1/P_0)-O_{D_0}(1)\}\big].
 \tag{1087.3}
$$
Here $s/\log(d^2)=O_{D_0}(\beta^{-2})$, so the bounded subtraction causes a uniformly vanishing relative error.

If $|\delta z|<P_0^{1/4}|\delta u|$, combine (1087.2) and (1087.3), using that $\sqrt{1-1/d}$ and $\kappa$ are comparable on $1<d\le D_0$. In the other case, assume $|\delta z|>0$. On $1-t^2\in[g^2,2g^2]$, we have $k_a\le C P_0$, $k_b\le C_{D_0}g^2$ and $|k_b-k_a|\ge c|\delta z|$. The last claim follows from the exact difference
$$
 k_b-k_a=t^2[(z_a+z_b)\delta z+v(u_a+u_b)\cdot\delta u],
$$
since $z_a+z_b=-2+O(P_0)$ and $|u_a+u_b|=O(\sqrt{P_0})$. Moreover $g^2/(xP_0^{1/4})=g/(\beta P_0^{1/4})\to0$, using $g\le2\sqrt q$. The first square in the loss then has numerator at least $c_{D_0}x^2|\delta z|^2/g^4$ by the reverse triangle inequality. Its integration intervals have lengths comparable to $g^2$ and equal to $s$, respectively. Thus $\Delta\ge c_{D_0}\kappa^2|\delta z|^2/P_0$. Equation (1087.2) gives $e_C^2/\Delta=O_{D_0}(\sqrt{P_0})$. The remaining zero displacement has zero loss. All loss estimates apply at singular sources by the improper-integral identity.

For $d\to\infty$, the same integral asymptotic is uniform because $G_v\le g^2+x^2\to0$. Since $x^2\int(1-v)/G_v\,dv\le s$, the second square now gives
$$
 \Delta\ge \frac{1-o(1)}4 [\log(d^2)-s](|\delta u|^2+|\delta z|^2).
$$
The physical normalization $\mathbb E K_Z^*K_Z=I$ and the positive and negative parts of the Hermitian matrix $\Phi_m(D)$ imply
$\mathbb E\|K_Z\Phi_m(D)K_Z^*\|_1\le\|\Phi_m(D)\|_1\le\|D\|_1$.
Consequently $e_C\le 2\|D\|_1=2\sqrt{|\delta u|^2+|\delta z|^2}$, and the score tends to zero.

For fixed $d_0>1$ and $\ell\ge0$, choose $s\downarrow0$, put $\beta^2=(d_0^2-1)/s$ and take $q=s^2$ if $\ell=0$ or $q=\exp(-\ell/s)$ if $\ell>0$. Put $\varepsilon^2=(1+\beta^2)q/(1-q)$, so the reference has exactly the chosen $q$ and $g^2\asymp s q$. Take $A=B+g^2\sigma_y/2$, with $\det A=(g^2-g^4)/4>0$. Its population is $p=q$, so $s\log(1/P_0)\to\ell$. Theorem 1085.1 gives its exact optimal residual and loss integral. The loss divided by $g^4$ tends to $(\log d_0+\ell/2)/2$. Indeed the $h$-integrand varies by $O(g^2)$ on the source interval, $h(r_B)-h(r_Q)\to\log d_0$, and $s h(r_Q)=\tfrac{s}{2}\log(1/q)+o(1)\to\ell/2$. The squared residual divided by $g^4$ tends to $2(1-1/d_0)$. These give the asserted attainment in the matched normalized limit. As $d\to1$, the escaping-tilt family in Theorem 1085.1 attains four. In both cases fair phases and a diagonal environment attain the required residual. The same-pair decoder of Theorem 1076.1 proves the upper bounds for arbitrary coherent environments. $\square$

**Corollary 1087.2 (Sharp score at a common pole for arbitrary phase means).** In the controlled ordinary Petz model, let $A,B$ tend to the same pure pole in the dephasing basis, with $B>0$ and $\Delta>0$ at every step. The limsup of the score $e^2/\Delta$ is at most $4$, with equality along the physical family of Theorem 1085.1. This holds for arbitrary physical finite phase laws and coherent environments, including sequences whose means approach one.

*Proof.* By diagonal unitaries, a common phase rotation and interchange of the two basis vectors, use a nonnegative real reference coherence and the negative pole. Any sequence of tilts has a subsequence on which the tilt is bounded or tends to infinity. In the latter case Theorem 1087.1 applies, taking a further subsequence with $d$ bounded or tending to infinity.

For bounded tilt $\beta\le M$ the proof of Theorem 1084.1 gives
$$
 e_C\le C_M\sqrt{s}(|\delta u|+\beta|\delta z|).
$$
For clarity this estimate remains valid at arbitrary mean. Near $m=1$ use the relative expansion in that theorem. For $m$ bounded away from one, the same canceled return is bounded and smooth in $\beta$ on the compact ranges $0\le m\le1$, $|Z|=1$. On a diagonal displacement its matrix residual vanishes identically when $\beta=0$, since both the reference and displacement are then diagonal. The mean value bound in $\beta$ gives the same estimate, using the positive lower bound for $\sqrt s$ there. The two loss lower bounds in Theorem 1084.1 are uniform in $v\in[0,1]$ because $g^2\le G_v\le(1+M^2)g^2$. Their proofs therefore apply to every $s\in(0,1]$. The transverse estimate gives $\Delta\ge s|\delta u|^2[\log(1/\sqrt{g^2+p})-C_M]/2$. When $\beta|\delta z|\ge(g^2+p)^{1/8}|\delta u|$ and $\beta|\delta z|>0$, the radial estimate instead gives $\Delta\ge c_M s\beta^2|\delta z|^2/(g^2+p)$. As in that theorem these bounds make the score tend to zero at bounded tilt. The same-pair decoder of Theorem 1076.1 transfers both limits to $e$. $\square$

These results use the controlled phase construction of §1076. The arbitrary-input coefficient six problem remains open.

## 追加锚（本行以下为增补区）

## 1088. Same-input environmental qubit compression at collapsing support

Let $w_j>0$, $\sum_jw_j=1$, and let the real $x_j$ have a symmetric law under $w_j$, with $\sum_jw_jx_j^2=1$ and $|x_j|\le L$. In the retained computational basis use the Pauli matrix $X$, put $B_\theta=[I+(1-2c\theta^2)X]/2$ for $c>0$, and set $V_j=\operatorname{diag}(1,e^{i\theta x_j})$. For a source qubit density $A$ take the source and reference
$$
\rho_\theta=\bigoplus_j w_j V_j A V_j^\ast,\qquad
\sigma_\theta=\bigoplus_j w_j V_j B_\theta V_j^\ast.
$$
Write $P_\theta,Q_\theta$ for the actual retained marginals and $Y_\theta=\sqrt{\sigma_\theta}(Q_\theta^{-1/2}P_\theta Q_\theta^{-1/2}\otimes I)\sqrt{\sigma_\theta}$. The loss is $\Delta_\theta=D(\rho_\theta\Vert\sigma_\theta)-D(P_\theta\Vert Q_\theta)$. A prime denotes the actual output of the encoder, or its recomputed return or loss. All trace norms here are unhalved. Write $h,l$ for the $+1,-1$ eigenvectors of $X$, $b=\langle l,Al\rangle>0$, $d=c+1/4$, and $t=\sqrt{c/d}$.

**Theorem 1088.1 (A physical compression into one qubit).** For $0<\varepsilon<1/L$ let the environment channel measure the old flag $j$ and prepare the unit vector $\sqrt{1-\varepsilon^2x_j^2}\,|0\rangle+\varepsilon x_j|1\rangle$. It preserves $P_\theta,Q_\theta$ exactly. In the ordered limits $\theta\downarrow0$ followed by $\varepsilon\downarrow0$, the actual compressed loss tends to $b\log(d/c)$, the original limiting loss. The compressed source and return tend to $JAJ^\ast,KAK^\ast$, where
$$
Jh=Kh=|h,0\rangle,\qquad Jl=|l,0\rangle,\qquad
Kl=t|l,0\rangle+\frac{i}{2\sqrt d}|h,1\rangle.
$$
One environmental decoder sends this pair to the limiting original source and return. Thus the limiting compressed trace residual is at least the limiting original trace residual. The supremum of the compressed limiting score over this chart is four. The limits apply to $A_\theta=A+O(\theta^2)$ through faithful qubit states, including when $A$ is pure and does not commute with the limiting reference marginal.

*Proof.* Symmetry gives the original retained marginal channel $\Phi_{\mu_\theta}$, which scales the off-diagonal entries in the computational basis by $\mu_\theta=\sum_jw_j\cos(\theta x_j)=1-\theta^2/2+O_L(\theta^4)$. In the $X$-eigenbasis the smaller reference eigenvalues before and after the partial trace are $c\theta^2$ and $d\theta^2+O_L(\theta^4)$. Cancellation of the source entropy terms in the relative entropy difference gives $\Delta_\theta\to b\log(d/c)$. The two columns of $\sqrt{V_jB_\theta V_j^\ast}Q_\theta^{-1/2}$ converge to $h$ and $i x_jh/(2\sqrt d)+t l$, respectively. The old flag blocks of the source and return therefore converge to $w_jA,w_j K_j A K_j^\ast$, with $K_j h=h$, $K_j l=i x_jh/(2\sqrt d)+t l$.

Let $\omega_j$ be the prepared rank-one state and set
$$
\Omega=\sum_jw_j\omega_j,\quad Z=\sum_jw_jx_j\omega_j,\quad T=\sum_jw_jx_j^2\omega_j,\quad
C_0=\frac i2\Omega^{-1/2}Z,\quad S=c\Omega+\frac{T-Z\Omega^{-1}Z}{4}.
$$
The positive moment matrix with blocks $\Omega,Z,Z,T$ gives $S\ge c\Omega>0$. At fixed $\varepsilon$, the encoded reference in the retained basis has high block $\Omega+O(\theta^2)$, upper right block $i\theta Z/2+O(\theta^3)$, and low block $\theta^2(c\Omega+T/4)+O(\theta^4)$. The near-identity orthonormal graph basis for the high spectral space block diagonalizes it, with high block $\Omega+O(\theta^2)$ and low block $\theta^2(S+O(\theta^2))$. Indeed the leading graph map is the lower left block multiplied by $\Omega^{-1}$, and multiplying out the change of basis subtracts $Z\Omega^{-1}Z/4$ from the low coefficient. Its basis error contributes $O(\theta|\log\theta|)$ to the log expectation. The encoded source tends to $A\otimes\Omega$. The entropy term tends to $\operatorname{Tr}A\log A+\operatorname{Tr}\Omega\log\Omega$, and the reference log expectation has limiting constant terms $(1-b)\operatorname{Tr}\Omega\log\Omega+b\operatorname{Tr}\Omega\log S$ in addition to $2b\log\theta$. Thus the removed loss tends to $b[\operatorname{Tr}\Omega(\log S-\log\Omega)-\log c]$. Writing $o_0=1-\varepsilon^2,o_1=\varepsilon^2,m_4=\sum_jw_jx_j^4$ and $s=\sum_jw_jx_j^2\sqrt{1-\varepsilon^2x_j^2}$, one has
$$
\Omega=\operatorname{diag}(o_0,o_1),\quad
S=\operatorname{diag}\left(c o_0+\frac{1-\varepsilon^2m_4-s^2}{4},
c o_1+\frac{\varepsilon^2(m_4-s^2/o_0)}4\right).
$$
Since $s=1-m_4\varepsilon^2/2+O_L(\varepsilon^4)$, the removed loss is $O_{c,L}(\varepsilon^2)$ in this ordered limit.

The positive root of the encoded reference has high block $\sqrt\Omega+o(1)$, upper right block $\theta C_0+o(\theta)$ and low block $\theta\sqrt S+o(\theta)$. These leading coefficients follow by squaring, since $\sqrt\Omega C_0=iZ/2$ and $C_0^\ast C_0+S=c\Omega+T/4$. The spectral graph decomposition also gives these expansions directly. Define the block matrix
$$
\mathcal K_\varepsilon=
\begin{pmatrix}\sqrt\Omega&C_0/\sqrt d\\0&\sqrt S/\sqrt d\end{pmatrix}.
$$
Using the two marginal reference eigenvalues in the recomputed return gives the fixed-$\varepsilon$ limit $Y_\theta'\to\mathcal K_\varepsilon(A\otimes I)\mathcal K_\varepsilon^\ast$. This multiplication retains the off-diagonal entries of $A$. As $\varepsilon\downarrow0$, $\Omega\to|0\rangle\langle0|$, $C_0\to i|1\rangle\langle0|/2$, and $S\to c|0\rangle\langle0|$, proving the two asserted state limits. The errors for $A_\theta=A+O(\theta^2)$ vanish by the same expansions and entropy continuity.

The decoder measures the environment POVM with elements $w_j(1,x_j)^\mathsf{T}(1,x_j)$. These elements sum to $I$. Its two output block families are exactly $w_j A,w_jK_j A K_j^\ast$. Trace contraction gives the residual comparison. The overlap $J^\ast K=\operatorname{diag}(1,t)$ gives overlap $1-b+bt$ between the two images of any purification of $A$. Consequently the squared trace residual of the compressed pair is at most $4[1-(1-b+bt)^2]$. The loss is $-2b\log t$ and the ratio is at most $4(1-t)/(-\log t)<4$. Pure sources attain the purification bound, and $t\uparrow1$ makes the supremum four. $\square$

**Theorem 1088.2 (Exact entropy-loss preservation requires the entire flag dimension).** In the same chart take $A=I/2$, with $n$ distinct phase coordinates. At sufficiently small fixed positive $\theta$, every environmental CPTP encoder preserving $\Delta_\theta$ exactly has output dimension at least $n$, even with arbitrary noncommuting output program states. Dimension $n$ is attained.

*Proof.* Such a channel sends the flag projectors to densities $\omega_j$ with mean $\Omega$. Restrict to $\operatorname{supp}\Omega$, where the encoded source is $I/2\otimes\Omega$. Loss preservation is equality in the original relative entropy under this channel because the retained marginals are unchanged. Petz equality gives a common reverse for source and reference, hence also equality in the opposite relative entropy. The source-reference Petz map for that opposite equality recovers the reference. In particular define $H_j=2V_jB_\theta V_j^\ast$, $H'=\sum_jw_j H_j\otimes\Omega^{-1/2}\omega_j\Omega^{-1/2}$, and $\Psi_j(F)=(\operatorname{id}\otimes\omega_j)(F)$. The explicit reverse formula gives $\Psi_j(H')=H_j$. Both $\Psi$ and the map from $H$ to $H'$ are unital CP and preserve the corresponding weighted source expectations. The two Schwarz inequalities force equality in every block variance $\Psi_j(H'^2)-\Psi_j(H')^2$, by taking their positive weighted traces. Writing $\omega_j$ in an eigenbasis gives $H'(u\otimes v)=H_j u\otimes v$ for every $v\in\operatorname{supp}\omega_j$, by expanding the sum of squared differences weighted by the positive eigenvalues. Self-adjointness of $H'$ therefore gives $\langle v,z\rangle(H_i-H_j)=0$ when $v,z$ lie in the two corresponding supports. For small $\theta$ all $H_j$ are distinct, so the supports are pairwise orthogonal. Taking the identity encoder proves attainment. $\square$

**Theorem 1088.3 (The same physical encoder can double the testing exponent).** For the limiting encoded pair in Theorem 1088.1 the quantum Chernoff exponent is
$$
-\log\operatorname{Tr}[A^{1/2}L_0 A^{1/2}L_0],\qquad L_0=J^\ast K.
$$
Take $x=\pm1$ with equal weights and the pure source vector $(h+l)/\sqrt2$. Write $h_0=(1+t)/2$. The exact optimal equal-prior risks for $N$ copies of the original and encoded limiting pairs are respectively
$$
\frac{1-\sqrt{1-h_0^N}}2,\qquad
\frac{1-\sqrt{1-h_0^{2N}}}2.
$$
The exponents are $-\log h_0$ and $-2\log h_0$. At finite $\varepsilon,\theta>0$, faithful sources attain exponents arbitrarily close to these values with the same construction and exactly preserved retained marginals.

*Proof.* For an interior Chernoff parameter $s$ the encoded trace is $\operatorname{Tr}[A^sL_0 A^{1-s}L_0]$. In the eigenbasis of $A$, each pair of off-diagonal summands is minimized by $s=1/2$ by AM–GM, and the diagonal summands are constant. The support convention gives the limits at the endpoints. For the specified pure source the two original flags have identical probabilities under both hypotheses, and their conditional return vectors $K_{\pm1}(h+l)/\sqrt2$ are unit vectors with squared overlap $h_0$ against the source. Measuring the flags leaves every achievable error pair unchanged because both states are flag diagonal. The conditional pure-state Helstrom formula gives the first risk. The encoded pair is pure with overlap $h_0$, giving the second risk. Any reverse channel on the limiting $N$-copy experiment must have mean half-trace simulation error at least the risk difference, by pulling the optimal encoded test back through the channel.

For the finite-parameter conclusion the Chernoff coefficient is continuous on pairs of fixed-dimensional densities, including at their support boundaries. For the upper limit use a fixed interior $s$ arbitrarily close in value to the optimum. For the lower limit take convergent subsequences of the minimizing parameters and of both spectral resolutions. Keep the nonnegative terms with both limiting eigenvalues positive in the double spectral sum. They converge to the supported trace at the limiting parameter, which is at least the minimum. Taking a faithful approximation $A_\theta=(1-\theta^2)A+\theta^2I/2$ in Theorem 1088.1 and using the quantum Chernoff theorem gives the claimed exponents. [Audenaert et al.](https://arxiv.org/abs/quant-ph/0610027) · [Nussbaum and Szkoła](https://arxiv.org/abs/quant-ph/0607216) $\square$

The finite calculations can be replayed with the adjacent [direct matrix replay](../petz-environment-qubit-1088/replay.py). The arbitrary-input coefficient-six problem and the uniform compression problem in the strict-above-six class remain open.

## 追加锚（本行以下为增补区）

## 1089. Finite phase clocks and unbounded coherent testing amplification

The controlled-phase experiment and its exact decoder come from Theorem 1076.1 of [Continuation XVIII](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVIII.md). The fixed-parameter root and logarithm limits come from §1088. All logarithms are natural and all trace norms are unhalved.

For a retained qubit and environment write
$$
P=\operatorname{Tr}_E\rho,\qquad Q=\operatorname{Tr}_E\sigma>0,\qquad
Y=\sqrt\sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,
\qquad \Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
$$
For an environmental CPTP map $\mathcal C$, a prime denotes the actual encoded states $\rho'=(\operatorname{id}\otimes\mathcal C)(\rho)$ and $\sigma'=(\operatorname{id}\otimes\mathcal C)(\sigma)$, their loss $\Delta'$, and their recomputed ordinary return
$$
Y'=\sqrt{\sigma'}\,(Q^{-1/2}PQ^{-1/2}\otimes I_{E'})\sqrt{\sigma'}.
$$
Both actual retained marginals remain exactly $P,Q$. Each return is a density, since $\operatorname{Tr}Y=\operatorname{Tr}(Q^{-1/2}PQ^{-1/2}Q)=1$, and likewise for $Y'$. Put $e=\|\rho-Y\|_1$ and $e'=\|\rho'-Y'\|_1$. The physical channel acts on the same original source and reference; it need not send $Y$ to $Y'$. Thus comparison of $(\rho,\sigma)$ under compression and comparison of the testing pairs $(\rho,Y)$ and $(\rho',Y')$ are different assertions.

**Theorem 1089.1 (Exact finite clock entropy-defect bound).** Let $U=\sum_jz_j\Pi_j$ be a finite-spectrum environmental unitary, $|z_j|=1$, and let $\tau$ be any environmental density with $w_j=\operatorname{Tr}(\tau\Pi_j)>0$. Set $\mu=\sum_jw_jz_j$, $W=\operatorname{diag}(I_E,U)$, and, for arbitrary qubit densities $A,B$ with $B>0$, take
$$
\rho=W(A\otimes\tau)W^\ast,\qquad
\sigma=W(B\otimes\tau)W^\ast.
$$
Here $P=\Phi_\mu(A)$ and $Q=\Phi_\mu(B)$, where $\Phi_\mu$ preserves the diagonal and multiplies the upper-right entry by $\bar\mu$. For an integer $k\ge1$ define the environment-only channel on the entire environmental algebra by
$$
v_z=\frac1{\sqrt k}\sum_{r=0}^{k-1}z^r|r\rangle,\qquad
\mathcal C_k(X)=\sum_j\operatorname{Tr}(\Pi_jX)|v_{z_j}\rangle\langle v_{z_j}|.
$$
Let $\Delta_k'$ be the actual encoded loss, and put
$$
\mu_{[k]}=\sum_jw_jz_j^k,\qquad
\Lambda_k=D(A\Vert B)-D(\Phi_{\mu_{[k]}}(A)\Vert\Phi_{\mu_{[k]}}(B)).
$$
Then, at the finite parameters,
$$
0\le\Delta-\Delta_k'\le\frac{\Lambda_k}{k}.
\tag{1089.1}
$$
If $|\mu|<1$, also
$$
0\le\Delta-\Delta_k'\le\frac{\Delta}{k(1-|\mu|)}.
\tag{1089.2}
$$
Consequently, for $0<\alpha<1$, any integer $k\ge1/[\alpha(1-|\mu|)]$ retains at least the fraction $1-\alpha$ of the true loss. This dimension bound is uniform in the number of phases, the rank and coherence of $\tau$, and the spectral floors of $B,Q$. It applies to moving inputs and collapsing supports, with its displayed dependence on the original phase mean.

*Proof.* A projective measurement followed by preparation of normalized vectors is CPTP on all environmental inputs. For $a,b\in\{0,1\}$,
$$
\operatorname{Tr}(\Pi_jU^a\tau U^{-b})=w_jz_j^{a-b}.
$$
Thus even when $\tau$ is coherent or singular, the actual output is
$$
\rho_k=\sum_jw_jV_{z_j}AV_{z_j}^\ast\otimes|v_{z_j}\rangle\langle v_{z_j}|,
\qquad V_z=\operatorname{diag}(1,z),
$$
and the reference has the same formula with $B$. Partial tracing the clock gives exactly $P,Q$. Unitary invariance and the product identity for relative entropy give $D(\rho\Vert\sigma)=D(A\Vert B)$, also for singular $\tau$: the support of $A\otimes\tau$ lies in that of $B\otimes\tau$.

As a proof instrument, measure the orthogonal sectors labeled by $q=a+r$ modulo $k$ on retained-qubit/clock basis vectors $|a,r\rangle$. The sector $q$ has ordered basis $|0,q\rangle,|1,q-1\bmod k\rangle$. Relabel this basis as a qubit and keep $q$ as a classical flag. For $1\le q\le k-1$ the two phase amplitudes are both $z^q$, so the source block is $A/k$. For $q=0$ they are $1,z^k$, so its block is $\Phi_{\mu_{[k]}}(A)/k$. The corresponding reference blocks are $B/k$ and $\Phi_{\mu_{[k]}}(B)/k$. Every block has trace $1/k$. Data processing and the direct-sum entropy identity therefore give
$$
\begin{aligned}
D(A\Vert B)&\ge D(\rho_k\Vert\sigma_k)\\
&\ge\left(1-\frac1k\right)D(A\Vert B)
+\frac1kD(\Phi_{\mu_{[k]}}(A)\Vert\Phi_{\mu_{[k]}}(B)).
\end{aligned}
$$
Subtracting the same $D(P\Vert Q)$ proves (1089.1). The auxiliary joint measurement supplies a lower bound on the encoded source–reference relative entropy.

Let $G$ be complete dephasing in the retained computational basis and set $\Lambda_G=D(A\Vert B)-D(GA\Vert GB)$. Since $G\Phi_\nu=G$, data processing gives $\Lambda_k\le\Lambda_G$. Up to a common output diagonal unitary, $\Phi_\mu=\Phi_m$ with $m=|\mu|$, and $\Phi_m=m\operatorname{id}+(1-m)G$. Joint convexity gives
$$
D(P\Vert Q)\le mD(A\Vert B)+(1-m)D(GA\Vert GB),
\qquad \Delta\ge(1-m)\Lambda_G.
$$
This proves (1089.2). If $m=1$, the phase channel is unitary and $\Delta=0$; the loss inequality is then immediate. $\square$

The clock programs and the encoded source and reference can be noncommuting. Theorem 1088.2 gives the corresponding width obstruction for exact loss preservation.

For densities $R,S$ define the Chernoff coefficient and exponent by
$$
\mathcal Q(R,S)=\min_{0\le s\le1}\operatorname{Tr}(R^sS^{1-s}),
\qquad \xi(R,S)=-\log\mathcal Q(R,S).
$$
At an endpoint, $R^0$ means the projection onto $\operatorname{supp}R$ and similarly for $S^0$. By the quantum Chernoff theorem this exponent is the asymptotic optimal equal-prior collective testing exponent. The attribution is the same as in §1088.3. [Audenaert et al.](https://arxiv.org/abs/quant-ph/0610027) · [Nussbaum and Szkoła](https://arxiv.org/abs/quant-ph/0607216)

**Theorem 1089.2 (Exact fixed-parameter coherent Chernoff interpolation).** On an environmental qubit with basis $|+\rangle,|-\rangle$, put
$$
H=\operatorname{diag}(1,-1),\qquad
\chi=\frac{|+\rangle+|-\rangle}{\sqrt2},\qquad
\tau=|\chi\rangle\langle\chi|,\qquad U_\theta=e^{i\theta H}.
$$
On the retained qubit let $h,l$ be the $+1,-1$ eigenvectors of $X$ and fix
$$
\begin{gathered}
0<b<1,\quad c>0,\quad
\psi_b=\sqrt{1-b}\,h+\sqrt b\,l,\quad A=|\psi_b\rangle\langle\psi_b|,\\
B_\theta=(1-c\theta^2)|h\rangle\langle h|+c\theta^2|l\rangle\langle l|,\quad
d=c+\tfrac14,\quad t=\sqrt{c/d},\quad u=\sqrt{1-t^2}.
\end{gathered}
$$
For $0<c\theta^2<1$, use the actual $\rho_\theta,\sigma_\theta$ of Theorem 1089.1 with $W_\theta=\operatorname{diag}(I,U_\theta)$. Fix $0<\varepsilon<1$, put $r=\sqrt{1-\varepsilon^2}$, and let $\mathcal C_\varepsilon$ measure $H$ and prepare
$$
v_\pm=r|0\rangle\pm\varepsilon|1\rangle.
$$
This is a same-input environment-only CPTP map and, at every finite $\theta$, preserves exactly
$$
P_\theta=\Phi_{\cos\theta}(A),\qquad
Q_\theta=\Phi_{\cos\theta}(B_\theta).
$$
The original environment is genuinely coherent: $[\tau,U_\theta]\ne0$ for sufficiently small positive $\theta$.

At fixed $b,c,\varepsilon$, as $\theta\downarrow0$, the original source/ordinary-return pair, after undoing their common $W_\theta$, converges to $(A\otimes\tau,\operatorname{AD}_t(A)\otimes\tau)$, where in the $h,l$ basis
$$
\operatorname{AD}_t(A)=
\begin{pmatrix}
1-b+b(1-t^2)&t\sqrt{b(1-b)}\\
t\sqrt{b(1-b)}&bt^2
\end{pmatrix}.
\tag{1089.3}
$$
The actual encoded source and recomputed return converge to
$$
R_\varepsilon=r^2|p_0\rangle\langle p_0|+\varepsilon^2|p_1\rangle\langle p_1|,
\qquad
S_\varepsilon=r^2|q_0\rangle\langle q_0|+\varepsilon^2|q_1\rangle\langle q_1|,
\tag{1089.4}
$$
with orthonormal pairs $p_0,p_1$ and $q_0,q_1$ given by
$$
\begin{aligned}
p_0&=\sqrt{1-b}|h,0\rangle+\sqrt b|l,0\rangle,\\
p_1&=\sqrt{1-b}|h,1\rangle+\sqrt b|l,1\rangle,\\
q_0&=\sqrt{1-b}|h,0\rangle+iu\sqrt b|h,1\rangle+t\sqrt b|l,0\rangle,\\
q_1&=\sqrt{1-b}|h,1\rangle+iu\sqrt b|h,0\rangle+t\sqrt b|l,1\rangle.
\end{aligned}
$$
Both actual losses tend to the same positive value $\Delta_0=-2b\log t$. Set
$$
q=1-b+bt,\qquad v^2=b(1-b)(1-t^2).
$$
The exact exponents of the limiting testing pairs are
$$
\xi_o=-\log(q^2+v^2),\qquad
\xi_\varepsilon=-\log(q^2+2\varepsilon\sqrt{1-\varepsilon^2}\,v^2),
\tag{1089.5}
$$
and
$$
\xi_o\le\xi_\varepsilon\le-2\log q\le\Delta_0.
$$
At $\varepsilon=1/\sqrt2$ the exponents coincide; as $\varepsilon\downarrow0$, the encoded exponent tends to $-2\log q$. The state, loss and exponent limits also hold for $A_\theta=A+O(\theta^2)$ through faithful qubit densities.

*Proof.* Spectral measurement gives the fair phase law $x=\pm1$ regardless of the off-diagonal entries of $\tau$. Thus both retained marginals have the displayed exact form. Write $L_\theta=Q_\theta^{-1/2}P_\theta Q_\theta^{-1/2}$ and $V_\pm=\operatorname{diag}(1,e^{\pm i\theta})$. Since $\tau$ is pure, direct multiplication of the original return gives the exact identity
$$
W_\theta^\ast Y_\theta W_\theta
=\left(\frac12\sum_{j=\pm}\sqrt{B_\theta}V_j^\ast L_\theta V_j\sqrt{B_\theta}\right)\otimes\tau.
$$
The fixed-parameter column limit in §1088.1 is
$$
K_\pm h=h,\qquad K_\pm l=\pm iu h+t l.
$$
Indeed $\sqrt{V_jB_\theta V_j^\ast}Q_\theta^{-1/2}\to K_j$; also $P_\theta\to A$ and $V_j\to I$. The matrix in parentheses therefore tends to $\tfrac12\sum_jK_jAK_j^\ast=\operatorname{AD}_t(A)$, proving (1089.3). This computes the original ordinary return from its actual reference.

For the encoded reference, the moment matrices of §1088.1 are exactly
$$
\begin{gathered}
\Omega=\begin{pmatrix}r^2&0\\0&\varepsilon^2\end{pmatrix},\qquad
Z=\begin{pmatrix}0&r\varepsilon\\r\varepsilon&0\end{pmatrix},\qquad T=\Omega,\\
Z\Omega^{-1}Z=\Omega,\qquad
S=c\Omega+\tfrac14(T-Z\Omega^{-1}Z)=c\Omega,\qquad
C_0=\frac i2\Omega^{-1/2}Z=\frac i2\begin{pmatrix}0&\varepsilon\\r&0\end{pmatrix}.
\end{gathered}
$$
The original loss tends to $b\log(d/c)=-2b\log t$. The fixed-$\varepsilon$ removed-loss formula from §1088.1 gives
$$
\lim_{\theta\downarrow0}(\Delta_\theta-\Delta_\theta')
=b\{\operatorname{Tr}[\Omega(\log S-\log\Omega)]-\log c\}=0.
$$
This gives equality of the limits for every fixed $\varepsilon$. The same fixed-parameter root calculation gives
$$
\rho_\theta'\longrightarrow A\otimes\Omega,\qquad
Y_\theta'\longrightarrow
\mathcal K_\varepsilon(A\otimes I)\mathcal K_\varepsilon^\ast,
\qquad
\mathcal K_\varepsilon=
\begin{pmatrix}\sqrt\Omega&C_0/\sqrt d\\0&\sqrt S/\sqrt d\end{pmatrix}.
$$
Multiplication gives precisely (1089.4), including its weights and normalization. The §1088 expansions apply equally to $A_\theta=A+O(\theta^2)$; entropy continuity handles its source entropy term.

Scalar products give $\langle p_i,q_i\rangle=q$ and $|\langle p_0,q_1\rangle|^2=|\langle p_1,q_0\rangle|^2=v^2$. For $0<s<1$ the encoded Chernoff trace is
$$
q^2+v^2\{(r^2)^s(\varepsilon^2)^{1-s}+(\varepsilon^2)^s(r^2)^{1-s}\}.
$$
AM–GM minimizes this expression at $s=1/2$, giving $q^2+2r\varepsilon v^2$. Its supported endpoint values are $q^2+v^2$, in agreement with the interior limits at the endpoints. For the original limiting pair the tensor factor $\tau$ contributes one. Because $A$ is pure, its trace is $\langle\psi_b,\operatorname{AD}_t(A)^{1-s}\psi_b\rangle$. Every eigenvalue of a density lies in $[0,1]$, so this is minimized at $s=0$ and equals $\langle\psi_b,\operatorname{AD}_t(A)\psi_b\rangle=q^2+v^2$. Finally $2r\varepsilon\le1$ and $\log(1-b+bt)\ge b\log t$ prove the inequalities. Continuity of the coefficient, including at rank changes, is proved in the next proof and transfers these exponents to the finite-parameter limits just stated. $\square$

**Theorem 1089.3 (A faithful simultaneous family with unbounded amplification and score four).** Let $\delta\downarrow0$ and put
$$
b=\delta^2,\qquad t=1-\delta,\qquad
c=\frac{t^2}{4(1-t^2)},\qquad \varepsilon=\delta^{12}.
\tag{1089.6}
$$
There are choices $\theta=\theta(\delta)>0$ and $\kappa=\kappa(\delta)\in(0,1)$ tending to zero for which the experiment of Theorem 1089.2, with
$$
A_{\delta,\theta}=(1-\theta^2)|\psi_b\rangle\langle\psi_b|+\frac{\theta^2}2I,
\qquad
\tau_\kappa=(1-\kappa)|\chi\rangle\langle\chi|+\frac\kappa2I,
\tag{1089.7}
$$
has faithful original and encoded source, reference and ordinary return, and faithful actual retained marginals of rank two. The environment is coherent and both retained marginals tend to $|h\rangle\langle h|$. At every finite parameter the same-input channel $\mathcal C_\varepsilon$ preserves both actual retained marginals exactly. For the actual finite testing exponents $\xi_o=\xi(\rho,Y)$ and $\xi_e=\xi(\rho',Y')$,
$$
\begin{gathered}
\Delta=2\delta^3(1+O(\delta)),\qquad \frac{\Delta'}\Delta\longrightarrow1,\\
\xi_o=\delta^4(1+O(\delta)),\qquad
\xi_e=2\delta^3(1+O(\delta)),\\
\frac{\xi_e}{\xi_o}\sim\frac2\delta,\qquad
\frac{\xi_e}{\Delta'}\longrightarrow1,\qquad
\frac{e^2}{\Delta}\longrightarrow0,\qquad
\frac{(e')^2}{\Delta'}\longrightarrow4.
\end{gathered}
\tag{1089.8}
$$
The proof makes the choices at each fixed $\delta$ by convergence and continuity.

*Proof.* First establish the continuity fact needed at the collapsing supports. In any fixed finite dimension, $\mathcal Q(R,S)$ is continuous on pairs of densities. To prove this, let $R_n\to R$, $S_n\to S$. For a fixed pair, its spectral formula is
$$
f(s)=\sum_{i,j}\lambda_i^s\mu_j^{1-s}|\langle a_i,b_j\rangle|^2.
$$
With supported endpoint powers, only indices with $\lambda_i,\mu_j>0$ contribute, at endpoints as well as in the interior. Hence $f$ is continuous on $[0,1]$ and has a minimum; its infimum over $0<s<1$ is the same minimum. At fixed interior $s$, the matrix powers are continuous, so
$$
\limsup_n\mathcal Q(R_n,S_n)\le f(s).
$$
Taking the infimum over interior $s$ proves the upper bound by $\mathcal Q(R,S)$.

For the lower bound, pass to a subsequence realizing the lower limit of the coefficients. Choose minimizing parameters $s_n$ and pass further so $s_n\to s_\ast\in[0,1]$ and both spectral resolutions converge. This is possible because the eigenvalue lists and unitary eigenbases are compact in fixed dimension. Discard all nonnegative spectral summands except those with both limiting eigenvalues positive. Each retained summand converges, including when $s_\ast=0$ or $1$, and their sum is exactly the supported trace $f(s_\ast)$. Thus
$$
\liminf_n\mathcal Q(R_n,S_n)\ge f(s_\ast)\ge\mathcal Q(R,S).
$$
This proves continuity, with endpoint support included. Consequently $\xi$ is continuous wherever $\mathcal Q>0$. Trace residuals and their squares are continuous as well.

Now hold each $\delta>0$ fixed while taking the limits in Theorem 1089.2. Use a superscript $0$ for its limiting quantities at the $b,c,\varepsilon$ of (1089.6). Exact algebra gives
$$
\begin{gathered}
q=1-\delta^3,\qquad
q^2+v^2=1-\delta^4-2\delta^5+2\delta^6,\\
\Delta_0=-2\delta^2\log(1-\delta)=2\delta^3(1+O(\delta)),\\
\mathcal Q_o^0=q^2+v^2,\qquad
\mathcal Q_e^0=q^2+2\delta^{12}\sqrt{1-\delta^{24}}\,v^2.
\end{gathered}
\tag{1089.9}
$$
Here $v^2=O(\delta^3)$, so
$$
-\log\mathcal Q_o^0=\delta^4(1+O(\delta)),\qquad
-\log\mathcal Q_e^0=2\delta^3(1+O(\delta)).
$$
The exact original limiting residual is
$$
(e_o^0)^2=4b(1-t)^2[1+b(2t+t^2)]
=4\delta^4(1+O(\delta^2)).
\tag{1089.10}
$$
Indeed $A-\operatorname{AD}_t(A)$ is traceless Hermitian, with diagonal entries $\mp b(1-t^2)$ and off-diagonal entry $(1-t)\sqrt{b(1-b)}$, so its two eigenvalues are opposite and give this identity.

For the encoded residual compare (1089.4) to its pure pair $|p_0\rangle\langle p_0|,|q_0\rangle\langle q_0|$. Each state differs from its pure comparison by trace norm $2\varepsilon^2$, because the respective two vectors are orthonormal. Thus
$$
|e_e^0-e_\ast|\le4\varepsilon^2,\qquad
e_\ast^2=4(1-q^2)=8\delta^3-4\delta^6,
\qquad
(e_e^0)^2=8\delta^3-4\delta^6+O(\delta^{24}).
\tag{1089.11}
$$
The last estimate uses $e_e^0,e_\ast\le2$. These are exact limiting identities and controlled estimates before any choice of $\theta$.

For completeness, the following diagonal selection keeps the different small scales separate. For each sufficiently small fixed $\delta$, take first the pure environmental input $\tau$ and the faithful source $A_{\delta,\theta}$. By §1088.1 and Theorem 1089.2, both actual losses tend to $\Delta_0$, both actual testing pairs tend to the displayed limiting pairs, and all their Chernoff coefficients and squared residuals converge by the continuity just proved. Choose $\theta(\delta)$ small enough that $0<\theta<\delta^2$, $c\theta^2<1/2$, and each of the six errors
$$
\begin{gathered}
|\Delta-\Delta_0|,\quad |\Delta'-\Delta_0|,\quad
|\mathcal Q(\rho,Y)-\mathcal Q_o^0|,\quad
|\mathcal Q(\rho',Y')-\mathcal Q_e^0|,\\
|e^2-(e_o^0)^2|,\quad |(e')^2-(e_e^0)^2|
\end{gathered}
$$
is less than $\delta^6/2$. There are only finitely many requirements, and each is a convergence statement at fixed positive $b,c,\varepsilon$. Thus such a choice exists without any estimate uniform in their later variation.

At this fixed finite point, replace $\tau$ by $\tau_\kappa$ from (1089.7). Its two phase weights remain exactly $1/2$. Hence $P,Q,\Delta$ and both encoded states are exactly unchanged; so are the encoded loss and recomputed return. The original source and return are continuous in $\kappa$, since the return uses the continuous positive square root of $\sigma$ and the unchanged invertible $Q$. The Chernoff continuity already proved applies even at $\kappa=0$. Choose $0<\kappa(\delta)<\delta$ so small that the changes in the original coefficient and squared residual are less than $\delta^6/2$. All six errors are then less than $\delta^6$ in the fully faithful experiment.

Faithfulness follows directly: $A_{\delta,\theta},B_\theta,\tau_\kappa>0$, so the original source and reference are positive definite, as are $P,Q$ and the original return. The two program vectors $v_+,v_-$ span the environmental output. Each encoded state is a positive weighted sum of positive definite retained states tensored with these program projections, and is therefore positive definite on the full output space. The recomputed encoded return is then positive definite too. Also $\kappa<1$ and sufficiently small positive $\theta$ ensure $[\tau_\kappa,U_\theta]\ne0$. Finally $b\to0$, $c=O(\delta^{-1})$ and $\theta<\delta^2$ imply $A_{\delta,\theta},B_\theta\to|h\rangle\langle h|$; their actual phase-averaged retained marginals have the same limit.

The selected errors are $O(\delta^6)$, smaller than both the $\delta^3$ loss and encoded-exponent scale and the $\delta^4$ original-exponent scale. Since the coefficients in (1089.9) tend to one, $-\log$ has a bounded derivative on their neighborhood, and their finite exponents have errors $O(\delta^6)$ as well. Equations (1089.9)–(1089.11) now give all assertions in (1089.8). Data processing also gives $0\le\Delta-\Delta'\le2\delta^6$, so loss retention is a statement about positive actual finite losses. $\square$

In particular, given $R>0$ and $0<\alpha<1$, some finite faithful experiment in Theorem 1089.3 simultaneously satisfies
$$
\Delta'\ge(1-\alpha)\Delta>0,\qquad
\xi_e>R\xi_o,\qquad \xi_e>(1-\alpha)\Delta',\qquad
\frac{(e')^2}{\Delta'}>4-\alpha,\qquad
\frac{e^2}{\Delta}<\alpha.
$$
These are statements about the actual ordinary returns, with their full normalization and trace imbalance included before taking limits. The physical encoder compresses the original source and reference; the testing amplification concerns the return recomputed after that compression. The arbitrary-input coefficient-six problem and the compression of a strict score excess above six remain open.

**Corollary 1089.4 (Two-sided comparison of the clock and original experiments).** Write $\mathcal N_k=\operatorname{id}\otimes\mathcal C_k$ for the physical encoder, $\rho_k=\mathcal N_k(\rho)$ and $\sigma_k=\mathcal N_k(\sigma)$. There is a channel $\mathcal D_k$ from the compressed experiment to the original one with $\mathcal D_k(\sigma_k)=\sigma$. For each integer $N\ge1$,

$$
\left\|\mathcal D_k^{\otimes N}(\rho_k^{\otimes N})-\rho^{\otimes N}\right\|_1
\le 2\sqrt{1-\exp(-N\Lambda_k/k)}.
$$

The forward comparison and the reverse reference comparison are exact. In particular, if $|\mu|\le1-\zeta$ for some $\zeta>0$ and $N\Delta\le M$, the same clock dimension $k$ gives reverse trace-norm error at most $2\sqrt{M/(k\zeta)}$, uniformly in $N$, the environment rank, and the reference spectral floor. The same decoder works for every source $A$ with the fixed reference $B$ and fixed phase experiment. A uniform loss bound over a finite family therefore gives the same reverse comparison bound for the entire family.

*Proof.* Let $F$ denote root fidelity. Apply the universal recovery theorem of Junge, Renner, Sutter, Wilde and Winter to $\rho,\sigma$ and $\mathcal N_k$. Its recovery depends only on the reference and the channel. It gives a channel recovering $\sigma$ exactly with

$$
-2\log F(\rho,\mathcal D_k(\rho_k))
\le D(\rho\Vert\sigma)-D(\rho_k\Vert\sigma_k)
\le \Lambda_k/k.
$$

The last inequality is the clock entropy estimate. The theorem applies on the joint reference support and its recovery has a trace-preserving extension on the whole compressed space. Tensor-product fidelity and the trace-norm bound $\|R-S\|_1\le2\sqrt{1-F(R,S)^2}$ give the stated $N$-copy estimate. The last claim uses $\Lambda_k\le\Delta/(1-|\mu|)$ and $1-e^{-x}\le x$ for $x\ge0$. The reverse channel can act jointly on the retained and compressed systems. [Universal recovery theorem](https://arxiv.org/abs/1509.07127)

A direct matrix replay checks the physical clock identities and gives finite numerical examples of the testing amplification. The finite numerical values use high-precision arithmetic. [Direct matrix replay](../petz-phase-clock-1089/replay.py)

## 追加锚（本行以下为增补区）

## 1090. Sharp binary phase-clock retention at coalescing phases

Use the controlled-phase experiment of Theorem 1089.1 with equal weights on $z_\pm=e^{\pm i\theta}$, $0<\theta<\pi/2$. Take the coherent environmental input $\tau=|\chi\rangle\langle\chi|$, where $\chi=(|+\rangle+|-\rangle)/\sqrt2$ in the phase basis. On the retained qubit let $A=I/2$ and $B=(I+bX)/2$, with $0<b<1$ and $X$ the Pauli matrix. The compressor measures the phase and prepares pure programs $v_+,v_-$. Up to individual program phases and a common unitary, the programs are $\sqrt{1-u}|0\rangle\pm\sqrt u |1\rangle$, with $u=(1-|\langle v_+,v_-\rangle|)/2$. The compressor acts on the actual environment and preserves both retained marginals. Write $\Delta$ for the original loss and $\Delta'$ for the compressed loss.

**Theorem 1090.1 (Exact program loss and sharp clock length at a faithful reference).** Put $a_j=(1+jb\cos\theta)/2$ for $j=\pm1$, $x_j=(1-u)a_j$, $y_j=u a_{-j}$ and $h=u(1-u)b^2\sin^2\theta/4$. At $u>0$ the actual losses satisfy

$$
\begin{aligned}
\Delta&=\tfrac12\log\left(\frac{1-b^2\cos^2\theta}{1-b^2}\right),\\
\Delta'&=\frac h2\sum_{j=\pm1}\int_0^\infty
\frac{(1-u)/(x_j+s)+u/(y_j+s)}{(x_j+s)(y_j+s)-h}\,ds.
\end{aligned}
\tag{1090.1}
$$

At $u=0$ the compressed loss is zero. For fixed $b$, uniformly along joint limits $\theta,u\downarrow0$ with $u>0$,

$$
\frac{\Delta'}{\Delta}\sim
\frac{2(1+b^2)}{1-b^2}\,u\log(1/u).
\tag{1090.2}
$$

For the power clock of Theorem 1089.1 with length $k$, every $k\theta\to0$ has $\Delta'/\Delta\to0$. Every $k\theta\to\pi$ has $\Delta'/\Delta\to1$. At fixed $k\ge2$, with $K=(k^2-1)/12$, the retained fraction is asymptotic to $2K(1+b^2)\theta^2\log(1/\theta^2)/(1-b^2)$.

*Proof.* The retained reference is $Q=(I+b\cos\theta X)/2$. The compressed source is $\rho'=I/2\otimes\Omega$ with $\Omega=\operatorname{diag}(1-u,u)$. In each of the two parity blocks of $X\otimes\operatorname{diag}(1,-1)$, the compressed reference is $T_j=\left(\begin{smallmatrix}x_j&w_j\\\bar w_j&y_j\end{smallmatrix}\right)$ with $|w_j|^2=h$. This follows by expanding the two conditional references as $(I+b\cos\theta X\pm b\sin\theta Y)/2$ and the two program projectors as $\Omega\pm\sqrt{u(1-u)}X$. The values of the off-diagonal signs depend on the phase convention and give the same $h$. The product $Q\otimes\Omega$ is diagonal in the block, and $\Delta'=\operatorname{Tr}\rho'(\log(Q\otimes\Omega)-\log\sigma')$. Subtraction of the matrix-log resolvents gives (1090.1). The displayed original loss follows by the two determinants of $B$ and $Q$, because the original joint relative entropy equals $D(A\Vert B)$.

The relative change in (1090.1) from replacing $(x_j+s)(y_j+s)-h$ by $(x_j+s)(y_j+s)$ is bounded by the factor $(1-h/(x_jy_j))^{-1}$. The ratio $h/(x_j y_j)$ is $b^2\sin^2\theta/(1-b^2\cos^2\theta)$ for either block. For fixed $b$ the factor is $1+O_b(\theta^2)$, independently of $u$. Define

$$
G(x,y)=\int_0^\infty\frac{ds}{(x+s)^2(y+s)}
=\frac{\log(x/y)-(x-y)/x}{(x-y)^2},
\qquad G(x,x)=\frac1{2x^2}.
$$

Since $x_j$ stays bounded below and $y_j$ is comparable with $u$, $(1-u)G(x_j,y_j)=a_j^{-2}\log(1/u)+O_b(1)$ and $uG(y_j,x_j)\le u/(x_jy_j)=O_b(1)$. Also $\Delta\sim b^2\theta^2/(2(1-b^2))$. Substitution gives (1090.2). For $u\to u_0\in(0,1/2]$ the same integral yields the continuous limiting fraction

$$
\frac{(1-b^2)u_0(1-u_0)}4
\sum_{j=\pm1}\left[(1-u_0)G(x_j^0,y_j^0)+u_0G(y_j^0,x_j^0)\right],
$$

where $x_j^0=(1-u_0)(1+jb)/2$ and $y_j^0=u_0(1-jb)/2$. At $u_0=1/2$ it equals one since the orthogonal programs retain the full classical phase label and the joint relative entropy. The overlap of two length-$k$ power-clock programs is the modulus of a geometric series, $|\sin(k\theta)/(k\sin\theta)|$. This proves the two regimes and the fixed-$k$ equivalent by $u=K\theta^2+O_k(\theta^4)$. An encoder allowed to prepare orthogonal programs for the two actual phases uses dimension two and retains exactly the original loss at every $\theta$. $\square$

**Theorem 1090.2 (Fixed length with a collapsing reference).** Fix a power-clock length $k\ge2$ and let $b=b(\theta)\in(0,1)$, with $\theta\downarrow0$. Put $c=(1-b^2)/\theta^2$ and $K=(k^2-1)/12$. If $c\to c_0\in(0,\infty)$, set $D_0=c_0/4$, $d=D_0+1/4$, and

$$
M=\begin{pmatrix}d&\sqrt K/2\\\sqrt K/2&K\end{pmatrix}.
$$

Then the limiting retained fraction is

$$
\frac{\log d-\langle0|\log M|0\rangle}{\log(d/D_0)}.
\tag{1090.3}
$$

It is strictly between zero and one and increases to one as $K\to\infty$. If $c\to0$ the retained fraction tends to $(k^2-1)/(k^2+2)$. If $c\to\infty$ it tends to zero.

*Proof.* In the finite positive regime $T_{-1}/\theta^2\to M$ after a phase change of the second basis vector. The $\log\theta^2$ contributions to the diagonal and matrix logs cancel. The block weights tend to $1/2,0$. The block thus gives half the numerator of (1090.3). The original loss tends to $\frac12\log(d/D_0)$. The numerator of (1090.3) has the integral expression

$$
\int_0^\infty\left[\frac1{D_0+s+s/(4(K+s))}-\frac1{d+s}\right]\,ds
$$

by the Schur complement of $M+sI$. The integrand is positive for $s>0$, increases strictly with $K$, and is bounded by $(D_0+s)^{-1}-(d+s)^{-1}$. Its integral tends to $\log(d/D_0)$.

In the regime $c\to0$ the high eigenvalue of $T_{-1}/\theta^2$ tends to $K+1/4$, while the determinant is $u(1-u)c/(4\theta^2)\sim Kc/4$. The logarithm of the low eigenvalue is $\log c+O_k(1)$. Its projection on the first basis vector tends to $K/(K+1/4)$, by the limiting rank-one matrix. The scaled diagonal entries tend to $1/4$ and $K$, so their logarithms stay bounded. The coefficient of $\log(1/c)$ in the weighted block gap tends to $K/(2(K+1/4))$. The original loss is $\frac12\log(1/c)+O(1)$, giving the stated fraction.

To estimate the other block in both finite regimes, let $L_{\rm hi},L_{\rm lo}$ be the two eigenvalues of $T_{+1}$, and let $v$ be the low-eigenspace projection on its first basis vector. Here $x_{+1}$ is bounded below, $y_{+1}$ is comparable with $\theta^4$, and $h=O_k(\theta^4)$. Hence $v=O_k(\theta^4)$, $L_{\rm hi}=x_{+1}+O_k(\theta^4)$ and $L_{\rm lo}=u(1-u)(1-b^2)/(4L_{\rm hi})$. Its exact weighted gap is

$$
\frac{1-u}{2}\log(x_{+1}/L_{\rm hi})+
\frac u2\log(y_{+1}/L_{\rm lo})+
\frac{(1-2u)v}{2}\log(L_{\rm hi}/L_{\rm lo}).
$$

These three terms are respectively $O_k(\theta^4)$, $O_k(u(1+|\log c|))$, and $O_k(\theta^4(1+|\log\theta|+|\log c|))$. They vanish for finite positive $c_0$ and are $o(\log(1/c))$ when $c\to0$.

For $c\to\infty$, put $t=1-b^2$. Then $\Delta$ is comparable to $b^2\theta^2/t$ and the resolvent denominator replacement has relative error $O(\theta^2/t)$. In the $j=-1$ block, $x_{-1}$ is comparable with $t$ and $y_{-1}$ with $u$. In the $j=+1$ block, $x_{+1}$ is bounded below and $y_{+1}$ is comparable with $ut$. Applying $G(x,y)=O((1+\log(x/y))/x^2)$ and $G(y,x)\le1/(xy)$ for $y\le x/2$, the respective block ratios are at most constant multiples of

$$
(u/t)(1+\log(t/u))+u,\qquad ut(1+\log(1/(ut)))+u.
$$

Both go to zero because $u\sim K\theta^2$ and $t/\theta^2\to\infty$. $\square$

The spectral crossover in Theorem 1090.2 occurs when the reference determinant is on the phase variance scale. Theorems 1090.1 and 1090.2 concern the true source–reference relative entropy loss of actual compressors. The high-precision replay checks all three regimes and exact orthogonal-program retention. [Matrix replay](../petz-clock-co-collapse-1090/replay.py)

## 追加锚（本行以下为增补区）

## 1091. Sharp separation between classical records and weighted phase programs

Use the actual controlled-phase experiment of Theorem 1089.1 with $n$ distinct phases $z_j$ of fixed positive weights $w_j$, source $A=I/2$ and faithful reference $B_\lambda=(I+(1-2\lambda)X)/2$, $0<\lambda<1/4$. The phases may vary with $\lambda$. Write $d=\min_{i\ne j}|z_i-z_j|$ and assume $\log(1/\min\{d,1\})=o(\log(1/\lambda))$ as $\lambda\downarrow0$. Both the original and compressed losses use their actual source–reference relative entropies and the same retained marginals. One family with coalescing phases is $z_j=e^{ij\theta/n}$ and $\lambda=e^{-1/\theta^2}$.

**Theorem 1091.1 (Sharp classical record width).** For any $1\le k<n$, the best retained loss fraction over $k$-dimensional commuting phase-program encoders tends to the sum of the $k-1$ largest weights. This holds for all stochastic encoders, including choices depending on the phase law and on $\lambda$. The fraction is attained in the limit by recording the $k-1$ largest-weight phases separately and pooling the others. With an original environment diagonal in the phase basis, this covers every environmental CPTP map with a classical $k$-label output.

*Proof.* Simultaneously diagonalize the commuting program densities. The encoder is then a stochastic law from phase labels to at most $k$ output records. It is a convex combination of deterministic maps, for example by sampling the image of each input label independently with its assigned output distribution. The joint source and reference depend linearly on this law. Joint convexity of relative entropy bounds the loss by the largest deterministic loss because the subtracted retained divergence is independent of the encoder.

On a nonempty record of a deterministic map, the conditional source is $I/2$ and the conditional reference is the phase average of $B_\lambda$ over that record. For a singleton its divergence is $D(I/2\Vert B_\lambda)=L/2+O(1)$, where $L=\log(1/\lambda)$. For any record with two or more phases, the conditional law $\pi$ has two weights bounded below by $\min_jw_j$. Its phase mean $\nu$ satisfies $1-|\nu|^2=\sum_{i<j}\pi_i\pi_j|z_i-z_j|^2$. Hence its reference determinant

$$
\lambda(1-\lambda)+(1-2\lambda)^2(1-|\nu|^2)/4
$$

is at least a positive constant times $d^2$. Its divergence against $I/2$ is $o(L)$, uniformly over the record partitions. The unconditional retained reference satisfies the same determinant bound. The original loss is $L/2+o(L)$. Therefore the exact limiting fraction for a deterministic map is the weight of its singleton records. There are at most $k-1$, since $k<n$. Maximizing their weight proves the assertion. $\square$

**Theorem 1091.2 (Exact weighted-clock fraction and quadratic accuracy).** Fix $2\le k<n$ and positive numbers $p_0,\ldots,p_{k-1}$ summing to one. The phase-measurement encoder that prepares $\sum_{r=0}^{k-1}\sqrt{p_r}z_j^r|r\rangle$ on phase $z_j$ has limiting retained loss fraction

$$
H(p)=\sum_{r=1}^{k-1}\frac{2p_r p_{r-1}}{p_r+p_{r-1}}.
\tag{1091.1}
$$

With $H_k^\ast=\sup_p H(p)$, the sharp order of the error over weighted clocks is given by

$$
1-\cos\frac{\pi}{k+1}\ \le\ 1-H_k^\ast\ \le\
2\left(1-\cos\frac{\pi}{k+1}\right).
\tag{1091.2}
$$

The displayed upper bound on the error follows by taking $p_r$ proportional to $\sin^2((r+1)\pi/(k+1))$. In particular for equal $w_j$ the optimal classical fraction is $(k-1)/n$, the uniformly weighted clock gives $(k-1)/k$, and the sine-square clock has error at most $\pi^2/(k+1)^2$.

*Proof.* Write $v_j$ for the program and $\Omega=\sum_j w_j|v_j\rangle\langle v_j|$. The encoded source is $I/2\otimes\Omega$. The encoded reference is $\sigma'=(1-2\lambda)S+\lambda I\otimes\Omega$, with

$$
S=\sum_j w_j|\psi_j\rangle\langle\psi_j|,\qquad
\psi_j=(|0\rangle+z_j|1\rangle)\otimes v_j/\sqrt2.
$$

The $k+1$ coefficient vectors of the powers $z_j^r$ in $\psi_j$ are pairwise orthogonal. The outer two each occupy one basis slot. The interior coefficient with index $r$ has entries $\sqrt{p_r/2}$ on $|0,r\rangle$ and $\sqrt{p_{r-1}/2}$ on $|1,r-1\rangle$. The Vandermonde determinant shows that these vectors span the range of $S$. Its kernel projection $\Pi$ is the sum of the complementary line projections in the interior two-dimensional sectors.

The positive spectrum of $S$ is bounded below by a constant times $\min(d,1)^{k(k+1)}$. Indeed, choose $k+1$ phase vectors and express them in the orthonormal coefficient basis. The resulting square matrix is a Vandermonde matrix with row norms and column weights given by fixed positive factors. Its determinant has modulus bounded below by a constant times $\min(d,1)^{k(k+1)/2}$, and its operator norm is bounded. The square of its least singular value gives the claim. The same argument with $k$ phase vectors gives a lower bound on $\Omega$ proportional to $\min(d,1)^{k(k-1)}$.

By min-max, $\sigma'$ has $k+1$ eigenvalues at least $\exp(-o(L))$ and $k-1$ low eigenvalues between $\lambda\lambda_{\min}(\Omega)$ and $\lambda$. Thus their respective log scales are $o(L)$ and $-L+o(L)$. The projector onto the low eigenvalues converges to $\Pi$ in norm. In fact for each unit low eigenvector $x$, the eigenvalue equation gives $\|Sx\|\le2\lambda/(1-2\lambda)$. The smallest positive eigenvalue of $S$ is $\exp(-o(L))$, so each such vector has vanishing projection onto the range of $S$. The low projector and $\Pi$ have the same fixed rank.

The encoded source entropy is bounded by $\log(2k)$. Its divergence divided by $L$ is therefore $\operatorname{Tr}[(I/2\otimes\Omega)\Pi]+o(1)$. In the interior sector the diagonal of $\Pi$ is $(p_{r-1},p_r)/(p_{r-1}+p_r)$, and the corresponding source diagonal is $(p_r,p_{r-1})/2$. The off-diagonal of $\Pi$ couples different retained labels and hence contributes zero to the trace. This gives $H(p)/2$. The retained divergence is $o(L)$ by the determinant bound in Theorem 1091.1, while the original joint divergence is $L/2+O(1)$. The ratio of the losses proves (1091.1).

Finally, write $a_r=\sqrt{p_r}$ and $a_{-1}=a_k=0$. The exact identity

$$
1-H(p)=\frac{p_0+p_{k-1}}2+
\sum_{r=1}^{k-1}\frac{(p_r-p_{r-1})^2}{2(p_r+p_{r-1})}
$$

bounds $1-H(p)$ between half and all of $\sum_{r=0}^k(a_r-a_{r-1})^2$, using $1\le(a+b)^2/(a^2+b^2)\le2$. The smallest eigenvalue of this Dirichlet difference form on unit vectors is $2(1-\cos(\pi/(k+1)))$, with positive eigenvector proportional to $\sin((r+1)\pi/(k+1))$. Substitution yields (1091.2). $\square$

The bounds compare the true entropy loss in the fast reference-collapse sector. The weighted programs need only the actual phase measurement and a $k$-dimensional environment output. [Exact coefficient replay](../petz-weighted-clock-1091/replay.py)

## 追加锚（本行以下为增补区）

## 1092. An adaptive qubit program for arbitrary phase support

In the actual experiment of Theorem 1089.1 let $A$ be an arbitrary qubit density and $B=(1-\lambda)|h\rangle\langle h|+\lambda|l\rangle\langle l|$ with $0<\lambda\le1/2$. Let $\mu=\sum_j w_jz_j$, $m=|\mu|$, and $b=\langle l|A|l\rangle$. The environment may be coherent in the phase basis, and its rank and finite phase support are arbitrary.

**Theorem 1092.1 (Finite two-dimensional entropy comparison).** There is an actual environment-only CPTP compression to a qubit, preserving both retained marginals $P,Q$, for which the encoded source and reference admit a single binary test with event probabilities $bH,\lambda H$, respectively. The construction has

$$
H\ge\frac1{1+\sqrt{1-m^2}}.
$$

With $d_{\rm bin}$ the binary relative entropy, the actual compressed loss satisfies

$$
0\le\Delta-\Delta'\le D(A\Vert B)-d_{\rm bin}(bH\Vert\lambda H).
\tag{1092.1}
$$

*Proof.* Choose $z_0=\mu/|\mu|$ when $\mu\ne0$ and an arbitrary unit phase otherwise. Put $(h_0,l_0)=(V_{z_0}h,V_{z_0}l)$, where $V_z=\operatorname{diag}(1,z)$. Define $a_j=\langle h_0,V_{z_j}h\rangle$ and $f_j=\langle l_0,V_{z_j}h\rangle$. Directly,

$$
\eta=\sum_jw_j|f_j|^2
=2|\langle0,h\rangle|^2|\langle1,h\rangle|^2(1-m)\le(1-m)/2 .
$$

If $\eta=0$, all occupied rotated high eigendirections coincide. Discard the environment and test its retained orthogonal eigendirection for $H=1$. Otherwise put $t=\sqrt{(1-\eta)/\eta}$ and measure the actual environment in its phase projections. On result $j$ prepare

$$
v_j=\frac{a_j|0\rangle+\sqrt t f_j|1\rangle}{\sqrt{|a_j|^2+t|f_j|^2}} .
$$

The map is CPTP and acts only on the environment. This yields the actual joint mixture of $V_{z_j}A V_{z_j}^\ast$ or $V_{z_j}B V_{z_j}^\ast$ with the program $v_j$, as in the phase-measurement calculation of Theorem 1089.1. The rank-one test vector is

$$
N=\frac{\sqrt t\,|l_0,0\rangle-|h_0,1\rangle}{\sqrt{1+t}} .
$$

Its row functional applied with the program $v_j$ annihilates $V_{z_j}h$ by cancellation of $a_j f_j$. The modulus squared of its value on $V_{z_j}l$ is $t/[(1+t)(|a_j|^2+t|f_j|^2)]$, using the unit modulus determinant of the two-dimensional change of orthonormal basis. Thus its two probabilities are $bH,\lambda H$ with

$$
H=\frac{t}{1+t}\sum_j\frac{w_j}{|a_j|^2+t|f_j|^2}
\ \ge\ \frac{t}{(1+t)(1-\eta+t\eta)}
=\frac1{1+2\sqrt{\eta(1-\eta)}} .
$$

The inequality is Jensen's. The estimate on $\eta$ gives the asserted bound. The original joint divergence equals $D(A\Vert B)$. Data processing under compression and then under this test gives (1092.1) after cancellation of the common retained divergence. $\square$

**Corollary 1092.2 (Arbitrary-support compression in the logarithmically dominated regime).** Along any family of the preceding experiments, let $L=\log(1/\lambda)$ and assume

$$
m\to1,\qquad \lambda\to0,\qquad bL\to\infty,\qquad
D(P\Vert Q)=o(bL).
$$

Then this same-input adaptive qubit compression has $\Delta'/\Delta\to1$, with the bound independent of the number of phases and of the environmental rank. In particular take $B=(I+(1-2\lambda)X)/2$, $b$ bounded below, and $L/[1+\log(1/(1-m^2))]\to\infty$ with $m<1$.

*Proof.* The entropy identity gives $D(A\Vert B)=bL+O(1)$ uniformly in $A$. Also $d_{\rm bin}(bH\Vert\lambda H)\ge bHL-\log2$. By (1092.1),

$$
\frac{\Delta-\Delta'}{\Delta}
\le\frac{(1-H)bL+\log2+\log(1/(1-\lambda))}{\Delta}.
$$

The assumed scales give $\Delta\sim bL$ and the bound on $H$ gives $H\to1$. For the transverse reference the determinant formula in Theorem 1091.1 gives $D(P\Vert Q)\le\log(1/\lambda_{\min}(Q))=O(1+\log(1/(1-m^2)))$ as $\lambda\downarrow0$. This proves the stated case. In the equal-weight coalescing example of Theorem 1091.1 with $A=I/2$ and $\lambda=e^{-1/\theta^2}$, the fixed-width classical optimum is $(k-1)/n$, while the adaptive qubit attains fraction one in the limit. $\square$

**Corollary 1092.3 (A binary local measurement attains the leading Stein exponent).** In the regime of Corollary 1092.2, repeat the same rank-one test independently on the encoded copies. For each fixed member of the family, its optimal classical test at any fixed type-I error in $(0,1)$ has per-copy Stein exponent $d_{m bin}(bH\Vert\lambda H)$. The ratio to the original optimal collective Stein exponent tends to one along the family.

*Proof.* Apply the classical Stein lemma to the actual Bernoulli outcomes. The quantum Stein lemma gives the original collective exponent $D(ho\Vert\sigma)=D(A\Vert B)$. The binary divergence is at most this value by data processing and at least $bHL-\log 2$. The ratio tends to one since $H	o1$ and $bL	o\infty$. The many-copy limit is taken at each fixed experiment before comparing the exponents along the family. $\square$

The loss and testing claims use the source–reference experiment. Uniform compression in the strict ordinary Petz score-excess class remains open.

## 追加锚（本行以下为增补区）

## 1093. Sharp environment width for retaining loss at small phases

Use the controlled-phase model of Theorem 1089.1 with retained source $A=I/2$ and transverse reference $B=(I+bX)/2$, $0<b<1$. Let $L$ be a sign-symmetric variable with total probability $4^{-j}/Z_n$ at absolute value $2^j$, for $1\le j\le n$, where $Z_n=\sum_{j=1}^n4^{-j}$. Give its $2n$ labels the phases $z_L=e^{i\theta L}$ with $0<\theta 2^n\le1/4$. Let $\tau_0$ be the faithful diagonal environmental density with these weights. The retained marginals are $P=I/2$ and $Q=(I+b\mu X)/2$ with $\mu=\mathbb E\cos(\theta L)$. The original relative entropy loss is

$$
\Delta=\frac12\log\left(1+\frac{b^2(1-\mu^2)}{1-b^2}\right)>0.
$$

**Theorem 1093.1 (Sharp order of the loss fraction for arbitrary quantum outputs).** In this experiment every environmental CPTP map to dimension $k$ preserves both actual retained marginals and has actual loss fraction $\Delta'/\Delta\le C_b k/n$. One may choose $C_b$ to grow at most as $(1-b)^{-3}$ as $b\uparrow1$. For every $2\le k\le 2n$ a physical $k$-label encoder on these inputs retains a fraction at least $(1-b^2)(k-1)/(8n)$. Exact retention is achieved at $k=2n$. Thus for fixed $b$ the optimum has order $\min(1,k/n)$ for $k\ge2$.

*Proof.* Set $C_0=16/3$. The geometric tail gives $\Pr(|L|>t)\le C_0/t^2$ for all $t>0$, since $Z_n\ge1/4$. Therefore for any function $g$ of the labels with $0\le g\le1$,

$$
\mathbb E(|L|g)
\le \int_0^\infty\min\{\mathbb E g,C_0/t^2\}\,dt
=2\sqrt{C_0\mathbb E g}.
\tag{1093.1}
$$

The mean of $L$ is zero and its second moment is $n/Z_n$.

Every environmental map on these two actual inputs is described by its output densities $\tau_L$ on the diagonal label projectors. The programs can be arbitrary noncommuting densities. Write $\Omega=\mathbb E\tau_L$. The compressed source is $\rho'=I/2\otimes\Omega$. The compressed reference is $D+K$ with

$$
D=Q\otimes\Omega,\qquad
K=\frac b2(X\otimes C+Y\otimes S),\qquad
C=\mathbb E[(\cos(\theta L)-\mu)\tau_L],\qquad
S=\mathbb E[\sin(\theta L)\tau_L].
$$

The sign of $Y$ can be changed by the phase convention. Here $\Delta'=\operatorname{Tr}\rho'(\log D-\log(D+K))$. All matrix logarithms can be taken on the supported output. Since each rotated reference qubit lies between $(1-b)I/2$ and $(1+b)I/2$, $D+K\ge (1-b)D/(1+b)$.

Let $R_t=(D+tI)^{-1}$. The exact resolvent difference is $-R_t K R_t+R_tK(D+K+tI)^{-1}K R_t$. In the eigenbasis of $X$ and $\Omega$, write $p_i>0$ for the supported eigenvalues of $\Omega$ and $a_\epsilon=(1+\epsilon b\mu)/2$. The first term integrated against the compressed source gives $-\sum_{\epsilon,i} K_{\epsilon i,\epsilon i}/(2a_\epsilon)=0$, since the diagonal block traces of $K$ are $\pm(b/2)\operatorname{Tr}C=0$. It follows from the integral identity for the logarithm that

$$
\Delta'\le\frac{1+b}{1-b}
\sum_{\epsilon i,\delta j}\frac{p_i}{2}
|K_{\epsilon i,\delta j}|^2G(a_\epsilon p_i,a_\delta p_j),
\qquad
G(x,y)=\int_0^\infty\frac{dt}{(x+t)^2(y+t)}.
\tag{1093.2}
$$

Group the eigenvalues into intervals $(P_m/2,P_m]$ with $P_m=2^{-m}$, and let $d_m$ be their multiplicities in each interval. For unit vectors $u,v$ in the respective spectral subspaces of indices $m,\ell$, positivity gives $g=|\langle u,\tau_L v\rangle|\le1$ and $\mathbb E g\le\sqrt{P_mP_\ell}$. By (1093.1) and $|\sin(\theta L)|\le\theta|L|$, the corresponding block of $S$ has operator norm at most $2\sqrt{C_0}\theta(P_mP_\ell)^{1/4}$. Since $|\cos(\theta L)-\mu|\le\theta(|L|+\mathbb E|L|)$, the bound for the corresponding block of $C$ is $4\sqrt{C_0}\theta(P_mP_\ell)^{1/4}$. Its squared Hilbert–Schmidt norm is bounded by its squared operator norm times $\min(d_m,d_\ell)$, and likewise for $S$.

Put $q_\ast=(1-b)/2$. Monotonicity and homogeneity of $G$ imply $G(a_\epsilon p_i,a_\delta p_j)\le q_\ast^{-2}G(p_i,p_j)$. For $y\ge x$, $xG(x,y)\le1/y$. For $0<y\le x$, splitting the integral defining $G(1,y/x)$ at one gives $xG(x,y)\le[\log(2x/y)+1/2]/x$. Thus, for the two intervals above, $p_iG(p_i,p_j)\le 10(1+|m-\ell|)/\max(P_m,P_\ell)$. In the $X$ basis the two Pauli terms of $K$ occupy distinct diagonal and off-diagonal blocks. Substitution of the Hilbert–Schmidt bounds in (1093.2) gives

$$
\Delta'\le
\frac{80b^2C_0(1+b)}{q_\ast^2(1-b)}\theta^2
\sum_{m,\ell}\min(d_m,d_\ell)(1+|m-\ell|)\,2^{-|m-\ell|/2}.
$$

The sum is at most $k\sum_{z\in\mathbb Z}(1+|z|)2^{-|z|/2}$. The original loss is at least $b^2\theta^2 n/(8Z_n)$, using $1-\cos(\theta L)\ge\theta^2L^2/4$ and $\log(1+y)\ge y/(1+y)$. This yields the upper bound with the stated dependence on $b$.

For the matching order, record $k-1$ individual labels and give the other labels one common record. With $\nu$ the conditional phase mean for a record, the actual compressed loss is the Jensen gap $\mathbb E F(\nu)-F(\mu)$ for $F(x)=-\frac12\log(1-b^2|x|^2)$ on the unit disk. Its Hessian is at least $b^2 I$ in real coordinates. The gap is therefore at least $(b^2/2)\mathbb E|\nu-\mu|^2$. For each singleton with $|L|=2^j$, $|\nu-\mu|\ge|\sin(\theta L)|\ge\theta2^j/2$ because $\mu$ is real. Each selected singleton contributes at least $\theta^2/(8Z_n)$ to the variance. The upper bound $\Delta\le b^2\theta^2 n/[2(1-b^2)Z_n]$ then gives the stated fraction. Recording all labels reproduces the original joint divergence. $\square$

**Corollary 1093.2 (Faithful coherent and jointly collapsing references).** Keep the same weights and phases and let $\chi=\sum_L\sqrt{\Pr(L)}|L\rangle$. Replace $\tau_0$ by $\tau_\varepsilon=(1-\varepsilon)\tau_0+\varepsilon|\chi\rangle\langle\chi|$ for $0<\varepsilon<1$. This faithful environment is coherent in the phase basis. The upper fraction bound becomes $(1-\varepsilon)C_b k/n+\varepsilon$, and the lower construction of Theorem 1093.1 keeps its fraction. For $\varepsilon=1/n$ and $\theta=4^{-n}$ with $n\ge2$, retaining a fixed positive fraction at fixed $b$ requires order $\log(1/\Delta)$ output dimension. There is also an actual simultaneous collapse with $b_n=1-n^{-1/6}$, for which the retained reference tends to rank one, the original environment rank is $2n$, the loss tends to zero, and every fixed output dimension has vanishing retained fraction.

*Proof.* The two components have identical phase weights and retained marginals. The original divergence is $D(A\Vert B)$ for either component, by the controlled unitary. Joint convexity after the environmental map bounds the encoded divergence by the same mixture of encoded divergences. For the pure environmental component use data processing to bound its loss by $\Delta$. The singleton encoder measures phase first, giving the same encoded inputs for the two components. Finally $\Delta=\Theta_b(n16^{-n})$ for fixed $b$ and $\Delta=O(n^{7/6}16^{-n})$ for the displayed $b_n$, by the bounds in the theorem. The upper fraction in the latter case is $O(k/\sqrt n)+1/n$. $\square$

**Proposition 1093.3 (Ordinary score on the diagonal-input case).** At fixed $b$ the uncompressed ordinary Petz score of the diagonal-environment construction in Theorem 1093.1 is $O_b(1/n)$.

*Proof.* On each actual phase block, with rotated reference $B_z$, the conditional ordinary return is $R_z=\sqrt{B_z}Q^{-1}\sqrt{B_z}/2$. Subtract $I/2$ inside the same block using $B_z^{-1}$. The two reference floors are at least $q_\ast$, and the resolvent identity gives $\|R_z-I/2\|_1\le O_b(\|B_z-Q\|_1)$. This last norm is at most $b\theta(|L|+\mathbb E|L|)$. Averaging over the original labels and using (1093.1) gives ordinary residual $O_b(\theta)$, while $\Delta\ge b^2\theta^2 n/(8Z_n)$. $\square$

The matrix replay evaluates the actual finite output losses for noncommuting programs and checks the cancellation in the integrated first variation, including program spectra with very small positive eigenvalues. [Matrix replay](../petz-small-loss-width-1093/replay.py)

## 追加锚（本行以下为增补区）

## 1094. Critical testing and reverse deficiency for geometric phase compression

**Theorem 1094.1 (Sharp order of environmental width for critical testing of the actual ordinary return).** Fix $0<b<1$, put $g=\sqrt{1-b^2}$, and take the diagonal geometric phase family of Theory XIX §1093. For $j=1,\ldots,n$, set

$$
Z_n=\sum_{j=1}^n4^{-j},\qquad w_{j,\pm}=\frac{4^{-j}}{2Z_n},\qquad \theta_n=4^{-n},\qquad \phi_{j,\pm}=\pm\theta_n2^j,\qquad z_\phi=e^{i\phi}.
$$

Write $X,Y$ for the Pauli matrices, and define

$$
B=\frac{I+bX}{2},\qquad B_\phi=\operatorname{diag}(1,z_\phi)B\operatorname{diag}(1,z_\phi)^*,\qquad m_2=\mathbb E\phi^2=\frac{\theta_n^2n}{Z_n},\qquad \mu=\mathbb E\cos\phi.
$$

The original source and reference are respectively $\rho=(I/2)\otimes\operatorname{diag}(w_\phi)$ and $\sigma=\bigoplus_\phi w_\phi B_\phi$, with retained marginals $P=I/2$ and $Q=(I+b\mu X)/2$. The relative-entropy loss means original source-versus-reference relative entropy minus retained source-versus-reference relative entropy.

$$
\Delta=D(\rho\|\sigma)-D(P\|Q)=\frac12\log\left(1+\frac{b^2(1-\mu^2)}{g^2}\right)\sim\frac{b^2}{2g^2}m_2.
$$

Let integer copy numbers $N=N_n$ satisfy $N\Delta\to\lambda\in(0,\infty)$. Use trace distance $d(U,V)=\|U-V\|_1/2$ and root fidelity $f(U,V)=\|\sqrt U\sqrt V\|_1$. If $\mathcal T$ is the actual ordinary return of $P$ with reference $\sigma$, then

$$
d(\rho^{\otimes N},\mathcal T^{\otimes N})\longrightarrow d_\lambda:=1-2\Phi\left(-\sqrt{\lambda/2}\right).
$$

Reading the physical phase label and measuring $Y$ on every retained qubit achieves this limit. Uniformly over all environment CPTP encoders with output dimension $k=o(n)$, the distance between the encoded source and its recomputed ordinary return, each taken to $N$ copies, tends to zero. The reverse deficiency of this encoded binary experiment to the full original binary experiment tends to $d_\lambda/2$, where deficiency is the infimum, over common CPTP simulations, of the maximum of the two trace-distance errors. There are classical encoders of dimensions $k_n$ with $k_n/(2n)\to\alpha\in(0,1]$ for which the encoded distance tends to $d_{\alpha\lambda}$. Thus linear environmental width is necessary and sufficient for a fixed positive asymptotic testing advantage. The upper bound includes source-dependent encoders, because it quantifies over every CPTP map on this given pair.

**Proof.** First control the ordinary return recomputed after an arbitrary quantum compression. Let $\tau_\phi$ be the output density of the input phase label and put $\Omega=\mathbb E\tau_\phi$. The encoded source, reference, and product reference are

$$
A=\frac I2\otimes\Omega,\qquad \Sigma=\mathbb E(B_\phi\otimes\tau_\phi),\qquad D=Q\otimes\Omega.
$$

Restrict throughout to $\mathbb C^2\otimes\operatorname{supp}\Omega$. On this space all three operators are invertible, since $B_\phi\ge(1-b)I/2$. Write $K=\Sigma-D$; then $\operatorname{Tr}_E K=0$. The retained source and reference remain exactly $I/2$ and $Q$. In particular, the encoded loss is

$$
\Delta'=D(A\|\Sigma)-D(I/2\|Q)=\operatorname{Tr}A(\log D-\log\Sigma).
$$

For $R_u=(D+uI)^{-1}$, the exact resolvent identity is

$$
(\Sigma+uI)^{-1}-R_u=-R_uKR_u+R_uK(\Sigma+uI)^{-1}KR_u.
$$

The linear term cancels after integration over $u$. Since $A$ and $D$ commute, its integral against $A$ is $-\operatorname{Tr}AD^{-1}K=0$, because $AD^{-1}=(Q^{-1}/2)\otimes I$ and $\operatorname{Tr}_E K=0$. Its integral against $D$ is $-\operatorname{Tr}K=0$. The remainder is positive for each $u$. The integral representation of the logarithm and $A\ge D/(1+b)$ therefore give the dimension-independent comparison

$$
D(D\|\Sigma)\le(1+b)\Delta'.
$$

Set $L=(Q^{-1/2}/\sqrt2)\otimes I$. The actual recomputed ordinary return is $T=\sqrt\Sigma L^2\sqrt\Sigma$. Its trace is one because $\operatorname{Tr}_E\Sigma=Q$. Hilbert–Schmidt amplitudes for $T$ and $A$ are $\sqrt\Sigma L$ and $\sqrt D L=\sqrt A$, both of norm one. Their particular overlap is a fidelity candidate, so

$$
2(1-f(A,T))\le\|(\sqrt\Sigma-\sqrt D)L\|_2^2\le\frac{\|\sqrt\Sigma-\sqrt D\|_2^2}{1-b}\le\frac{1+b}{1-b}\Delta'.
$$

For the last inequality, put $h=\operatorname{Tr}\sqrt D\sqrt\Sigma>0$. Then $\|\sqrt\Sigma-\sqrt D\|_2^2=2(1-h)\le-2\log h\le D(D\|\Sigma)$. To verify the entropy inequality directly, use eigenvalues $d_i,s_j$ and their eigenbases. The weights $d_i|\langle i|j\rangle|^2$ sum to one, and Jensen applied to $\exp[-\tfrac12\log(d_i/s_j)]$ gives $h\ge\exp[-D(D\|\Sigma)/2]$.

The ordinary return tensorizes. The product reference has square root $(\sqrt\Sigma)^{\otimes N}$ and the retained inverse and source also tensorize, hence the return recomputed on the $N$-copy product reference is exactly $T^{\otimes N}$. Fidelity tensorization and the fidelity bound on trace distance now yield

$$
d(A^{\otimes N},T^{\otimes N})\le\sqrt{1-f(A,T)^{2N}}\le\sqrt{\frac{N(1+b)}{1-b}\Delta'}.
$$

The all-CPTP geometric loss theorem of §1093, increasing its constant if necessary, gives $\Delta'/\Delta\le C_b\min(1,k/n)$. Consequently the encoded distance is $O_b(\sqrt{N\Delta\,k/n})$ for $k=o(n)$, uniformly over the maps. No lower bound on the eigenvalues of $\Omega$ is required.

Next compute the exact critical limit of the original pair. Its ordinary return has phase block $w_\phi T_\phi$, where

$$
T_\phi=\frac12\sqrt{B_\phi}Q^{-1}\sqrt{B_\phi}.
$$

The phase marginal of the return need not equal $w_\phi$. Uniformly in the phase labels,

$$
2T_\phi-I=\frac bg\phi Y+O_b(\phi^2+m_2).
$$

Here the sign of $Y$ follows the phase convention. Indeed, $Q=B+O_b(m_2)$. If $S$ is the derivative of $\sqrt{B_\phi}$ at zero, differentiation gives $\sqrt B S+S\sqrt B=(b/2)Y$. Write $s_+,s_-$ for the square roots of the eigenvalues of $B$. Since $Y$ anticommutes with $X$, one has $S=(b/2)Y/(s_++s_-)$ and

$$
SB^{-1/2}+B^{-1/2}S=\frac{b}{2s_+s_-}Y=\frac bgY.
$$

The second derivatives of the square root and inverse are bounded here, because $b$ is fixed and all relevant qubit eigenvalues have a fixed positive floor.

The source is scalar on each phase block, so it commutes with the ordinary return. Under the source distribution, the one-copy likelihood ratio of the return is $1+x$, where, conditionally on $\phi$, $x$ is an equally sampled eigenvalue of $2T_\phi-I$. For the physical phase readout followed by the fixed $Y$ measurement, use instead its two diagonal entries in the $Y$ basis, again sampled equally. In both cases $\mathbb E x=0$ exactly by the global trace normalization of the return, and $\max|x|=o(1)$. Moreover, in both cases

$$
V:=\mathbb E x^2=\frac{b^2}{g^2}m_2(1+o(1))\sim2\Delta.
$$

Indeed $\max|\phi|\le2^{-n}$ implies $\mathbb E(\phi^2+m_2)^2=o(m_2)$, and Cauchy–Schwarz makes the cross error $o(m_2)$. Expanding $\log(1+x)$, its one-copy mean under the source is $-V/2+o(V)$. Under the return, weighting by $1+x$ gives $V/2+o(V)$. Both variances are $V(1+o(1))$. The centered increments are uniformly $o(1)$, so the triangular-array Lindeberg theorem yields the respective $N$-copy log-likelihood limits

$$
\mathcal N(-\lambda,2\lambda)\qquad\text{and}\qquad\mathcal N(\lambda,2\lambda).
$$

Threshold zero has limiting equal-prior error $\Phi(-\sqrt{\lambda/2})$. In the block eigenbasis this is the exact optimal quantum test; the physical phase and fixed $Y$ measurement attain the same limit. This proves the asserted distance limit.

For reverse simulation, write $d_{\rm full,n}$ and $d_{\rm enc,n}$ for the two $N$-copy distances. Contractivity and the triangle inequality show that any common CPTP simulation has maximum error at least $(d_{\rm full,n}-d_{\rm enc,n})/2$. Conversely, preparing the midpoint of the two original $N$-copy states independently of the input gives maximum error $d_{\rm full,n}/2$. The established uniform collapse therefore sandwiches the reverse deficiency at $d_\lambda/2$, uniformly for $k=o(n)$.

Finally, let $k/(2n)\to\alpha\in(0,1]$. Record both signs of $m=\min(n,\lfloor(k-1)/2\rfloor)$ chosen scales and pool the other scales in one classical record; at $k=2n$ retain all labels instead. This uses at most $k$ records, and unused dimensions may be padded. For a cell of probability $p_c$, put $B_c=\mathbb E(B_\phi\mid c)$. Its reference and actual ordinary-return blocks are $p_cB_c$ and $p_cT_c$, with $T_c=\tfrac12\sqrt{B_c}Q^{-1}\sqrt{B_c}$. The same derivative calculation at the actual preserved $Q$ gives

$$
2T_c-I=\frac bg\mathbb E(\phi\mid c)Y+O_b\bigl(\mathbb E(\phi^2\mid c)+m_2\bigr).
$$

The pooled cell has zero conditional mean phase because signs are paired. Jensen's inequality and $\max|\phi|\to0$ show that the probability-weighted squared remainders are $o(m_2)$. Every original scale contributes exactly $\theta_n^2/Z_n$ to $m_2$, so

$$
\sum_c p_c\bigl[\mathbb E(\phi\mid c)\bigr]^2=\frac mn m_2.
$$

The likelihood proof just given thus applies with limiting variance $2\alpha\lambda$, proving distance $d_{\alpha\lambda}$ both optimally and with the retained $Y$ readout. This proves the matching width order for the actual ordinary return.

By §1093 this family's score is $O_b(1/n)$. The strict score-excess compression question remains open. The quantum upper bound and the exact critical-window reverse-deficiency limit proved here concern the diagonal geometric phase family with fixed $b$. $\square$

**Theorem 1094.2 (Exact reverse deficiency for the sign-paired encoders).** Under the critical scaling of Theorem 1094.1, suppose the classical encoder records both signs at a fraction of scales tending to $\gamma\in[0,1]$ and pools the remaining scales. Then the reverse deficiency of its encoded source–return experiment converges to

$$
\Phi(-\sqrt{\gamma\lambda/2})-\Phi(-\sqrt{\lambda/2}).
$$

Here reverse deficiency is the infimum over common channels of the maximum trace distance between the two simulated states and their respective targets.

*Proof.* The original and the encoded binary pairs both commute within their own experiment. Reading their joint eigenbasis and preparing its basis states realize equivalence with the associated classical laws. Write $L_n$ for the ordinary-return likelihood relative to the source law. The log likelihood under that source converges to a normal variable of mean $-\lambda$ and variance $2\lambda$ for the original experiment. The corresponding parameters for the encoded experiment are $-\gamma\lambda$ and $2\gamma\lambda$. When $\gamma=0$, the encoded one-copy likelihood variance is $o(m_2)$. Independence of copies gives $\mathbb E(L_n-1)^2=(1+o(m_2))^N-1\to0$, and the log likelihood converges in probability to zero. These laws agree with the log likelihood of the Gaussian shift experiments $\mathcal G_{\sqrt{\lambda/2}}$ and $\mathcal G_{\sqrt{\gamma\lambda/2}}$, where $\mathcal G_a$ consists of the two laws $N(a,1)$ and $N(-a,1)$.

The likelihood is sufficient for a binary experiment. Its original observation can be regenerated by sampling the conditional source law on each likelihood fibre. Let $L$ denote the limit likelihood, including $L=1$ at zero variance. Under their respective source laws $L_n$ and $L$ are nonnegative with expectation one. Their quantile coupling gives almost sure convergence and $\mathbb E|L_n-L|\to0$ by dominated convergence applied to $\min(L_n,L)$. In both directions the conditional kernels of this coupling carry the source law exactly. The error on the return law is at most $\mathbb E|L_n-L|/2$ by marginalizing the coupled laws weighted by $L_n$ and $L$. Thus each of the two physical experiments converges in both directions in deficiency to its Gaussian shift experiment. Composition and contraction reduce the limiting comparison to the reverse deficiency from $\mathcal G_a$ to $\mathcal G_c$ for $0\le a\le c$, where $a=\sqrt{\gamma\lambda/2}$ and $c=\sqrt{\lambda/2}$.

For $F_a$ the cumulative distribution of $|N(a,1)|$, the sign-preserving map

$$
x\longmapsto y=\operatorname{sgn}(x)F_c^{-1}(F_a(|x|))
$$

carries the equal-prior mixture of $\mathcal G_a$ to that of $\mathcal G_c$. Indeed the signs are symmetric and independent of the magnitudes in each mixture. Also $F_a(u)\ge F_c(u)$ for $u\ge0$ since its derivative in $a$ is $\varphi(u+a)-\varphi(u-a)\le0$ with $\varphi$ the standard normal density. Hence $|y|\ge|x|$. Under the common output mixture, the posterior probability of the plus label for the target is $(1+e^{-2cy})^{-1}$. For the simulated law it is $(1+e^{-2ax})^{-1}$, with $x$ the inverse image. Their difference has the sign of $y$ whenever nonzero. The distance of the target plus law from its simulation is therefore the excess mass on $y>0$, equal to $\Phi(c)-\Phi(a)$. Reflection gives the same distance for the minus label. The input and target interlabel distances are $2\Phi(a)-1$ and $2\Phi(c)-1$. The triangle inequality and contraction bound the maximum simulation error of every common channel below by half their difference. This equals the achieved error $\Phi(c)-\Phi(a)$ and proves the asserted limit. $\square$

## 追加锚（本行以下为增补区）

## 1095. Sharp logarithmic program cutoff in an actual controlled-phase BKM normal slice

This section concerns a diagonal reference in the phase-control basis and transverse source perturbations, with moving reference spectrum and arbitrarily coalescing phases. Section 1094 established positive critical-$N\Delta$ deficiency for a different, transverse-reference family; the present family instead has vanishing deficiency at bounded $N\Delta$ and a positive obstruction at a larger copy scale. The uncompressed imaginary-coherence mechanism is the $x=0$ specialization of Theorem 1085.1. The additions here are the nonorthogonal-program retention coefficient with a uniform finite remainder, the encoded ordinary-score bound, and the two copy scales.

**Theorem 1095.1 (Actual matrices, channel, and exact ordinary returns).** Let $X,Y,Z$ be the standard Pauli matrices and set
$$
b=1-\lambda,\quad B=\operatorname{diag}(b,\lambda),\quad
A=B+\frac t2Y,\quad 0<\lambda\le\frac14,\quad
0<|t|<2\sqrt{\lambda b},
$$
$$
0<\theta<\frac\pi2,\quad m=\cos\theta,\quad s=\sin^2\theta,
\quad U=\operatorname{diag}(e^{i\theta},e^{-i\theta}),\quad
W=\operatorname{diag}(I_2,U).
$$
In control-first tensor order the actual input matrices are
$$
\rho=W(A\otimes I_2/2)W^*
=\frac12\begin{pmatrix}bI_2&-itU^*/2\\itU/2&\lambda I_2\end{pmatrix},
\qquad \sigma=W(B\otimes I_2/2)W^*=B\otimes I_2/2.
$$
Writing $V_\pm=\operatorname{diag}(1,e^{\pm i\theta})$, equivalently
$$
\rho=\frac12\sum_{j=\pm}V_jAV_j^*\otimes|j\rangle\langle j|,
\qquad P=\operatorname{Tr}_E\rho=B+\frac{mt}{2}Y,
\qquad Q=\operatorname{Tr}_E\sigma=B.
$$
Both input environmental marginals are $I_2/2$. For $0<E\le1/2$ put $R=1-E$ and
$$
v_\pm=\sqrt R|0\rangle\pm\sqrt E|1\rangle,\quad
\Omega=\operatorname{diag}(R,E),\quad
\mathcal C(T)=\sum_{j=\pm}\langle j|T|j\rangle|v_j\rangle\langle v_j|.
$$
This is a CPTP map on the full environmental algebra. Its actual outputs, without changing either retained marginal, are
$$
\sigma'=B\otimes\Omega,\qquad
\rho'=P\otimes\Omega-qX\otimes X,\qquad
q=\frac{t\sin\theta\sqrt{RE}}2.
$$
Their environmental marginal is $\Omega$. All source/reference matrices below and both ordinary Petz returns are faithful. Recomputing the positive roots in the ordinary recovery formula for partial trace gives
$$
Y_o=\sigma^{1/2}\bigl[(Q^{-1/2}PQ^{-1/2})\otimes I_2\bigr]\sigma^{1/2}
=P\otimes I_2/2,\qquad Y_c=P\otimes\Omega.
$$
In particular $ (\operatorname{id}\otimes\mathcal C)(Y_o)=Y_c$ is a derived identity. With natural logarithms,
$$
\begin{aligned}
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q)
=D(\rho\Vert Y_o)=S(P)-S(A),\\
\Delta'&=D(\rho'\Vert\sigma')-D(P\Vert Q)=D(\rho'\Vert Y_c),\\
e&=\|\rho-Y_o\|_1=|t|\sin\theta,\qquad
e'=\|\rho'-Y_c\|_1=2\sqrt{RE}|t|\sin\theta.
\end{aligned}
$$
Indeed $V_\pm YV_\pm^\ast=mY\mp\sin\theta X$ and
$|v_\pm\rangle\langle v_\pm|=\Omega\pm\sqrt{RE}X$ give the output formula. The product-reference entropy identities follow by taking actual marginals. Finally
$\rho-Y_o=-(t\sin\theta/4)X\otimes Z$ and $\rho'-Y_c=-qX\otimes X$ give the norms directly. Faithfulness follows from the input positivity and the fact that the two program vectors span their two-dimensional space.

**Lemma 1095.2 (Finite noncommuting BKM comparison).** Define
$$
g_S(H,H)=\int_0^\infty\operatorname{Tr}\bigl[H(S+uI)^{-1}H(S+uI)^{-1}\bigr]\,du.
$$
If $(1-a)S_0\le S\le(1+a)S_0$ with $0\le a<1$, then
$$
\frac{g_{S_0}(H,H)}{1+a}\le g_S(H,H)\le\frac{g_{S_0}(H,H)}{1-a}.
$$
For densities $S,S+H$ and $\beta=\|S^{-1/2}HS^{-1/2}\|_{\mathrm{op}}<1$,
$$
\frac{g_S(H,H)}{2(1+\beta)}\le D(S+H\Vert S)
\le\frac{g_S(H,H)}{2(1-\beta)}.
$$
For the first assertion, vectorization gives the positive kernel

$$
 (S+uI)^{-T}\otimes(S+uI)^{-1}.
$$

Inverse Loewner order compares both tensor factors; integration and $g_{cS_0}=g_{S_0}/c$ finish the comparison, without assuming commutation. The second follows from the exact Taylor integral
$$
D(S+H\Vert S)=\int_0^1(1-v)g_{S+vH}(H,H),dv.
$$
Both actual residuals have zero partial traces. At a product return $P\otimes\omega$, the logarithmic derivative along $J\otimes\omega$ is $D\log_P(J)\otimes I$, whose pairing with either residual vanishes. Thus these are actual BKM normal directions to the retained family.

**Theorem 1095.3 (Finite entropy bounds and uniform retention coefficient).** Set
$$
a=\frac{|t|}{2\sqrt{\lambda(1-\lambda)}}<1,\quad
L_\lambda=\frac{\log((1-\lambda)/\lambda)}{1-2\lambda},\quad
D_0=\frac{t^2sL_\lambda}{4},
$$
$$
c_{01}=\frac{\log((1-\lambda)R/(\lambda E))}{(1-\lambda)R-\lambda E},\qquad
c_{10}=\frac{\log((1-\lambda)E/(\lambda R))}{(1-\lambda)E-\lambda R},\qquad
G_{\lambda,E}=\frac{RE(c_{01}+c_{10})}{L_\lambda}.
$$
Every equal-argument divided difference has its continuous value $1/x$; in particular $c_{10}=1/[\lambda(1-\lambda)]$ when $E=\lambda$. At every finite admissible point,
$$
D_0\le\Delta\le\frac{D_0}{1-a^2},\qquad
\frac{D_0G_{\lambda,E}}{(1+a)^2}\le\Delta'
\le\frac{D_0G_{\lambda,E}}{(1-a)^2},
$$
$$
G_{\lambda,E}\frac{1-a}{1+a}\le\frac{\Delta'}{\Delta}
\le\min\left\{1,\frac{G_{\lambda,E}}{(1-a)^2}\right\},\qquad
0<G_{\lambda,E}\le1.
$$
Consequently, whenever $\lambda\to0$ and $t^2/\lambda\to0$,
$$
\Delta\sim D_0,\qquad \frac{\Delta'}{\Delta}=G_{\lambda,E}(1+o(1)),
$$
uniformly over all $0<\theta<\pi/2$ and $0<E\le1/2$, including $G_{\lambda,E}\to0$.

For the uncompressed bound let $f(v)=-S(B+\sqrt vY/2)$. Qubit spectral calculus gives
$$
f'(v)=\frac12h\left(\sqrt{(1-2\lambda)^2+v}\right),\qquad
h(r)=\frac{\operatorname{atanh}r}{r}=\int_0^1\frac{du}{1-r^2u^2}.
$$
For $0\le v\le t^2$ this derivative lies between $L_\lambda/4$ and $L_\lambda/[4(1-a^2)]$, by comparing the integral denominators. Integrate from $m^2t^2$ to $t^2$. For the encoded bound apply Lemma 1095.2 with $S=P\otimes\Omega$ and $H=-qX\otimes X$, using
$$
\|(B\otimes\Omega)^{-1/2}(S-B\otimes\Omega)(B\otimes\Omega)^{-1/2}\|_{\mathrm{op}}=am\le a,
$$
$$
\|S^{-1/2}HS^{-1/2}\|_{\mathrm{op}}
=\frac{a\sqrt s}{\sqrt{1-a^2m^2}}\le a,
\qquad \frac12g_{B\otimes\Omega}(H,H)
=\frac{t^2sRE}{4}(c_{01}+c_{10}).
$$
The norm identity uses $P^{-1/2}XP^{-1/2}=X/\sqrt{\det P}$. The diagonal BKM calculation has exactly two coupled pairs, $00\leftrightarrow11$ and $01\leftrightarrow10$. This proves the bounds; actual data processing supplies the upper bound one. Letting $t\to0$ at fixed other parameters proves $G\le1$.

**Theorem 1095.4 (Sharp logarithmic cutoff).** As $\lambda\to0$,
$$
\begin{array}{ll}
E/\lambda\to r\in(0,\infty):&G_{\lambda,E}\sim g(r)/L_\lambda,
\quad g(r)=r\log r/(r-1),\quad g(1)=1;\\
E/\lambda\to0:&G_{\lambda,E}\sim(E/\lambda)\log(\lambda/E)/L_\lambda;\\
\lambda\ll E\to0:&G_{\lambda,E}\sim\log(E/\lambda)/L_\lambda;\\
\liminf E>0:&G_{\lambda,E}\to1.
\end{array}
$$
Under $t^2/\lambda\to0$ these give the exact criterion, also for oscillating programs,
$$
\frac{\Delta'}{\Delta}\to1
\quad\Longleftrightarrow\quad
\log(1/E)=o(\log(1/\lambda)).
$$
In particular, for $E=\lambda^b$ with fixed $b>0$,
$$
\frac{\Delta'}{\Delta}\longrightarrow1-b\quad(0<b<1),\qquad
\frac{\Delta'}{\Delta}\sim L_\lambda^{-1}\quad(b=1),\qquad
\frac{\Delta'}{\Delta}\sim(b-1)\lambda^{b-1}\quad(b>1).
$$
To verify the regimes write $\ell=\log((1-\lambda)/\lambda)$ and $v=\log(R/E)$. Exactly,

$$
c_{01}=(\ell+v)/(R-\lambda),\qquad c_{10}=(\ell-v)/(E-\lambda).
$$

Substitution proves the first two regimes. In the third, $h=\log(E/\lambda)\to\infty$ gives $REc_{10}\sim h$ and $REc_{01}=o(h)$: split into $h\ge\ell/2$, where the relative error is $O(E)$, and $h<\ell/2$, where it is $O(\sqrt\lambda\ell/h)$. If $E$ stays bounded below, the leading coefficient of $\ell$ is $R+E=1$. Subsequence application proves the criterion.

At $E/\lambda\to r$ the earlier transverse-reference $A=I/2$ family retains a nonzero fraction $F(r)$, whereas this normal slice retains only $g(r)/L_\lambda\to0$. Thus a population cutoff $E\asymp\lambda$ is not universal across the two slices. Here $E=1/2$ gives orthogonal programs and exactly preserves the binary phase experiment. This cutoff lies outside Theorem 1092.1's logarithmically dominated regime.

**Corollary 1095.5 (Fixed power clocks).** For a fixed integer $k\ge2$, the actual clock of Theorem 1089.1 has, for sufficiently small $\theta$, program overlap and equivalent two-dimensional program weight
$$
\gamma_k=\frac{\sin(k\theta)}{k\sin\theta}>0,\qquad
E_k=\frac{1-\gamma_k}{2}\sim a_k\theta^2,\qquad a_k=\frac{k^2-1}{12}.
$$
A common isometry and irrelevant individual vector phases put these programs in Theorem 1095.1. If $\lambda=\theta^\kappa$ and $t^2/\lambda\to0$, then
$$
\begin{array}{ll}
\kappa>2:&\Delta'_k/\Delta\to1-2/\kappa;\\
\kappa=2:&\Delta'_k/\Delta\sim g(a_k)/L_\lambda;\\
0<\kappa<2:&\Delta'_k/\Delta\sim a_k(2-\kappa)\theta^{2-\kappa}/\kappa.
\end{array}
$$
The $k=1$ clock has zero encoded loss. These are encoder-specific cutoffs, not dimension lower bounds for arbitrary channels.

**Theorem 1095.6 (Exact ordinary score and finite spectral suppression).** At every finite admissible point,
$$
\frac{e'}e=2\sqrt{RE},\qquad
\frac{e^2}{\Delta}\le\frac4{L_\lambda},\qquad
\frac{(e')^2}{\Delta'}\le\frac4{L_\lambda}.
$$
These bounds require no small-relative-normal hypothesis and are sharp as $t\to0$ with $E=1/2$. In particular $E=1/L_\lambda$ retains asymptotically all loss under that hypothesis while $e'/e\sim2/\sqrt{L_\lambda}\to0$.

For the encoded bound rotate $P$ about $X$ to $\operatorname{diag}(1-p,p)$, where $p\le\lambda$. The residual still couples two blocks, with diagonals $((1-p)R,pE)$ and $((1-p)E,pR)$ and off-diagonal magnitude $c=|q|$. For fixed positive diagonal $x,y$, the derivative of the block entropy difference with respect to $c^2$ is
$$
\frac{\log(\eta_+/\eta_-)}{\eta_+-\eta_-},\qquad
\eta_\pm=\frac{x+y\pm\sqrt{(x-y)^2+4c^2}}2.
$$
It increases with $c^2$ by the positive series of $\operatorname{atanh}(r)/r$. Hence
$$
\Delta'\ge c^2[c_{01}(p,E)+c_{10}(p,E)]\ge4c^2L_p\ge4c^2L_\lambda.
$$
For the middle inequality use
$$
\frac{\log(x/y)}{x-y}=\int_0^1\frac{du}{ux+(1-u)y}
$$
and $1/d_1+1/d_2\ge4/(d_1+d_2)$ for the two block denominators, whose sum is $u(1-p)+(1-u)p$. Since $e'=4c$ this proves the claim; the uncompressed bound follows from $\Delta\ge D_0$. Thus entropy retention cannot replace the independently computed ordinary score. The suppression is specific to this normal slice and asserts no general bound for ordinary returns.

**Theorem 1095.7 (Bounded-loss copy scale: common reverse simulation).** Let $d(T,S)=\|T-S\|_1/2$ and let $F$ denote root fidelity. With
$$
\alpha=\det P=\lambda(1-\lambda)-m^2t^2/4,\qquad
d_0=t^2s/4,\qquad \det A=\alpha-d_0,
$$
direct conditional-qubit fidelity gives the exact identity
$$
F(\rho,Y_o)^2=1-2\alpha+2\sqrt{\alpha(\alpha-d_0)},\qquad
1-F^2=d_0+(\sqrt\alpha-\sqrt{\alpha-d_0})^2\in[d_0,2d_0].
$$
Consequently for every integer $N\ge1$,
$$
d(\rho^{\otimes N},Y_o^{\otimes N})
\le\sqrt{1-F^{2N}}\le\sqrt{Nt^2s/2}.
$$
The common channel $\mathcal K(T)=\operatorname{Tr}_{\rm program}(T)\otimes I_2/2$, independent of $t,\lambda,E$, maps $\sigma'$ to $\sigma$ and both $\rho',Y_c$ to $Y_o$. Its tensor power therefore has maximum half-trace error for the actual source/reference/ordinary-return triple at most the displayed bound. The forward compressor maps all three labels exactly. If $N\Delta\le M$, then
$$
\operatorname{err}(\mathcal K^{\otimes N})\le\sqrt{2M/L_\lambda}\longrightarrow0.
$$
No assumption $t^2/\lambda\to0$ is needed. The same decoder works uniformly over any finite composite family of source amplitudes sharing the experiment and satisfying $\sup_jN\Delta_j\le M$, independently of cardinality. Thus even $\Delta'/\Delta\to0$ does not imply a positive critical-$N\Delta$ reverse deficiency here; it does not contradict Section 1094's different family.

**Theorem 1095.8 (Larger testable copy scale: positive reverse obstruction).** Suppose
$$
\lambda\to0,\qquad t^2/\lambda\to0,\qquad Nt^2\sin^2\theta\to c\in(0,\infty),\qquad E/\lambda\to0.
$$
Then
$$
N\Delta'\to0,\qquad N\Delta\sim(c/4)L_\lambda\to\infty,
$$
because $G_{\lambda,E}L_\lambda\sim(E/\lambda)\log(\lambda/E)\to0$. Pinsker gives
$$
d((\rho')^{\otimes N},Y_c^{\otimes N})\le\sqrt{N\Delta'/2}\to0.
$$
In the original experiment, measure the flag and then $\mp X$ in flag $\pm$, choosing the global sign according to $t$. The resulting Bernoulli probabilities are $(1+\delta)/2$ under $\rho$ and $1/2$ under $Y_o$, where $\delta=|t|\sin\theta$. At $N\delta^2\to c$, Taylor expansion of the log likelihood and the bounded-increment central limit theorem give limiting means $\pm c/2$ and variance $c$. Thus the optimal equal-prior risk of this physical test tends to $\Phi(-\sqrt c/2)$, and
$$
\liminf d(\rho^{\otimes N},Y_o^{\otimes N})\ge1-2\Phi(-\sqrt c/2).
$$
For every common reverse simulator $\mathcal K_N$, contraction and the triangle inequality imply
$$
d(\rho^{\otimes N},Y_o^{\otimes N})
\le2\max_{\ell\in\{\rho,Y_o\}}d(\mathcal K_N(\ell'^{\otimes N}),\ell^{\otimes N})
+d((\rho')^{\otimes N},Y_c^{\otimes N}).
$$
Therefore the binary reverse deficiency, and hence that of the actual triple, satisfies
$$
\liminf\delta_{\rm reverse}\ge\frac12-\Phi(-\sqrt c/2)>0.
$$
Forward simulation remains exact. On the concrete faithful path
$$
\lambda=x,\quad t=x,\quad\theta=x,\quad E=x^2,\quad x\downarrow0,
\qquad \Delta\sim x^4\log(1/x)/4,\quad \Delta'/\Delta\sim x,
$$
the scale $N=\lfloor c/x^4\rfloor$ has this positive obstruction, whereas
$N=\lfloor4M/[x^4\log(1/x)]\rfloor$ has $N\Delta\sim M$ and vanishing common reverse error. These are two distinct operational scales on the same actual matrices.

Uniform strict score-excess compression remains open.

**Theorem 1095.9 (Exact collective testing at the larger copy scale).** In the physical phase experiment of this section, let $\lambda\to0$, $t^2/\lambda\to0$ and $Nt^2\sin^2\theta\to c\in(0,\infty)$. The original source and its ordinary return satisfy

$$
d(\rho^{\otimes N},Y_o^{\otimes N})\longrightarrow \sqrt{1-e^{-c/4}}.
$$

If the program weight satisfies $E/\lambda\to0$, the reverse deficiency for the binary source–return experiment tends to $\tfrac12\sqrt{1-e^{-c/4}}$. The equal-prior collective testing error on the original pair tends to $\tfrac12(1-\sqrt{1-e^{-c/4}})$.

*Proof.* Put $\delta=|t|\sin\theta$ and write $P=(I+rZ_P)/2$ for the Pauli involution $Z_P$ along the Bloch vector of $P$. The two physical phase blocks of the source are $(P\pm\delta X/2)/2$ and those of the return are $P/2$. The Bloch vector of $P$ is orthogonal to the $X$ axis. Applying $Z_P$ in one phase block aligns the two source perturbations and fixes both return blocks. Discarding the resulting independent fair phase register and preparing it again are exact simulations. Rotate the retained coordinate system so $P=D_p=\operatorname{diag}(1-p,p)$ and the source is $D_p+\delta X/2$. The original parameter conditions yield $p\sim\lambda$, $r=1-2p\to1$ and $\delta^2/p\to0$.

The source is $UD_{p'}U^*$ with $U=\exp(-i\varphi Y/2)$, $\varphi=\arctan(\delta/r)$ and $p'=(1-\sqrt{r^2+\delta^2})/2$. The identity

$$
p-p'=\frac{\delta^2}{2(\sqrt{r^2+\delta^2}+r)}
$$

gives $N D(D_{p'}\Vert D_p)\le N(p-p')^2/[p(1-p)]\to0$ by the classical chi-square bound for relative entropy. Pinsker's inequality therefore permits replacing the source tensor power by $(UD_pU^*)^{\otimes N}$ at vanishing trace distance.

The Schur–Weyl spin decomposition writes $(\mathbb C^2)^{\otimes N}$ as a direct sum of spin spaces $V_j$ tensored with multiplicity spaces $M_j$. Collective rotation acts on the spin spaces and fixes the summands. Put $J_z=\tfrac12\sum_{k=1}^N Z_k$ and $q=p/(1-p)$. The state $D_p^{\otimes N}$ is proportional to $\exp(-J_z\log q)$. In spin $j$ its normalized block is a thermal spin state tensored with the maximally mixed multiplicity state. The thermal weights at magnetic levels $j-\ell$ are proportional to $q^\ell$ for $0\le\ell\le2j$. The trace distance to the highest weight vector is at most $q$, uniformly in $j$. Each of the two labels can therefore be replaced by its corresponding highest weight block at total error at most $q$. The squared overlap of the two highest weight vectors in spin $j$ is $\cos(\varphi/2)^{4j}$, by $V_j\cong\mathrm{Sym}^{2j}(\mathbb C^2)$.

The block probabilities $w_j$ agree for the two labels. Since $J_z\le jI$ on spin $j$, they satisfy $\mathbb E_{w} j\ge N(1/2-p)$ and $j\le N/2$. Thus $2j/N\to1$ in probability. Also $\varphi/\delta\to1$ and $\log\cos(\varphi/2)=-\varphi^2/8+O(\varphi^4)$. The weighted sum of the pure block distances therefore converges to $\sqrt{1-e^{-c/4}}$. This trace-norm formula is achieved by reading the spin summand and using its binary Helstrom effect. The preceding trace-distance bounds transfer the limiting error to the original states. Finally the finite entropy estimate and $E/\lambda\to0$ give $N\Delta'\to0$, so the two compressed labels have vanishing distance by Pinsker. The contraction lower bound and the constant midpoint preparation of the original pair sandwich the defect at half the limiting original distance. $\square$

## 追加锚（本行以下为增补区）

## 1096. Sharp all-tilt fair binary reference-boundary bound and finite physical transfer

This section uses natural logarithms and unhalved trace norms. It gives an ordinary mathematical proof. Theorem 1078.3 bounds the opposite-pure-reference chart at mean zero. Theorem 1079.2 gives the sharp small-tilt coefficient at arbitrary mean, and Theorem 1082.1 treats a joint near-unitary limit at fixed source and finite tilt. The bound below holds throughout the fair binary reference-boundary normal form, at every finite tilt and every mean below one, with arbitrary physical complex source coherence. It imposes no small-loss condition. Section 1095 concerns a different diagonal-reference BKM slice and its program and copy scales.

**Theorem 1096.1 (Actual experiment and boundary quantities).** Let

$$
0\le p\le1,\qquad c=u+iv,\qquad |c|^2\le p(1-p),\qquad
\beta\ge0,\qquad 0\le m<1,\qquad s=1-m^2,
$$

$$
A=\begin{pmatrix}p&c\\\bar c&1-p\end{pmatrix},\qquad
S=1+\beta^2+\varepsilon^2,\qquad
B_\varepsilon=S^{-1}\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix},\qquad \varepsilon>0.
$$

Put $z_\pm=m\pm i\sqrt{s}$ and $V_z=\operatorname{diag}(1,z)$. In environment-first order take the actual states

$$
\rho=\tfrac12V_{z_+}AV_{z_+}^*\oplus\tfrac12V_{z_-}AV_{z_-}^*,\qquad
\sigma_\varepsilon=\tfrac12V_{z_+}B_\varepsilon V_{z_+}^*\oplus\tfrac12V_{z_-}B_\varepsilon V_{z_-}^*.
$$

Their actual retained marginals are $P=\Phi_m(A)$ and $Q_\varepsilon=\Phi_m(B_\varepsilon)$, where $\Phi_m$ preserves the diagonal and multiplies the off-diagonal entries by $m$. Both actual environmental marginals are $I_2/2$. In particular,

$$
\det B_\varepsilon=\varepsilon^2/S^2>0,\qquad
\det Q_\varepsilon=\varepsilon^2d^2/S^2>0,\qquad
d=\sqrt{1+s\beta^2}.
$$

Recompute the ordinary Petz return from this reference and its own marginal:

$$
\begin{aligned}
L_\varepsilon&=Q_\varepsilon^{-1/2}P Q_\varepsilon^{-1/2},\\
Y_\varepsilon&=\sqrt{\sigma_\varepsilon}(I_E\otimes L_\varepsilon)\sqrt{\sigma_\varepsilon},\\
K_{\varepsilon,z}&=\sqrt{B_\varepsilon}V_z^*Q_\varepsilon^{-1/2},\qquad
T_{\varepsilon,z}=K_{\varepsilon,z}P K_{\varepsilon,z}^*.
\end{aligned}
$$

Then

$$
Y_\varepsilon=\bigoplus_{j=\pm}\tfrac12V_{z_j}T_{\varepsilon,z_j}V_{z_j}^*,\qquad
e_\varepsilon=\|\rho-Y_\varepsilon\|_1=\tfrac12\sum_{j=\pm}\|A-T_{\varepsilon,z_j}\|_1,
$$

$$
\Delta_\varepsilon=D(\rho\Vert\sigma_\varepsilon)-D(P\Vert Q_\varepsilon)
=D(A\Vert B_\varepsilon)-D(P\Vert Q_\varepsilon).
$$

Write $\ell=\log d^2$ and

$$
K_{0,z}=\begin{pmatrix}d^{-1}&0\\\beta(1-m\bar z)/d&\bar z\end{pmatrix},\qquad
T_{0,z}=K_{0,z}P K_{0,z}^*,\qquad
e_0=\tfrac12\sum_{j=\pm}\|A-T_{0,z_j}\|_1,
$$

$$
\begin{aligned}
\Delta_0&=C_m(c)+p\ell,\\
C_m(c)&=f\!\left(\sqrt{(2p-1)^2+4|c|^2}\right)
-f\!\left(\sqrt{(2p-1)^2+4m^2|c|^2}\right),\\
f(r)&=\tfrac12\bigl[(1+r)\log((1+r)/2)+(1-r)\log((1-r)/2)\bigr].
\end{aligned}
$$

With $0\log0=0$, these are the limits of the actual residual and loss as $\varepsilon\downarrow0$ at fixed $p,c,\beta,m$. Each $T_{\varepsilon,z}$ and $T_{0,z}$ is positive, and its mean trace is one. Individual branches need not have trace one.

*Proof.* Partial traces of the displayed blocks give both pairs of actual marginals. Taking the positive square root in each reference block gives the stated return. Direct-sum relative entropy gives the loss identity. Theorem 1079.1 gives $K_{0,z}$ and $\Delta_0$, including singular sources. The return has trace $\operatorname{Tr}(Q_\varepsilon L_\varepsilon)=1$, and the mean boundary trace follows by convergence. The boundary formulas describe a limit of faithful references. They do not assert that the singular reference at $\varepsilon=0$ supports a generic source. $\square$

**Theorem 1096.2 (Sharp all-tilt, all-mean fair binary bound).** Throughout Theorem 1096.1,

$$
\boxed{e_0^2\le K_*\Delta_0},\qquad
K_*=\max_{0\le r\le1}\left(2+2r+\frac2{h(r)}\right)
=5.05769147617487649477\ldots<6,
$$

where $h(r)=\operatorname{atanh}(r)/r$, $h(0)=1$, and $1/h(1)=0$. The constant is sharp over this class. If $0<p<1$, $c\ne0$, and $\beta>0$, the more precise bound is

$$
e_0^2\le\left[\frac2H+
\max\left\{4p+\frac{4m^2v^2}{p},\frac{2|c|^2}{p}\right\}\right]\Delta_0,
\qquad H=h(r),\qquad r=\sqrt{(2p-1)^2+4m^2|c|^2}.
\tag{1096.1}
$$

*Proof.* First establish the branch determinant before using a trace-norm formula. For any unit phase $z=x+iy$, put $R_z=A-T_{0,z}$. Multiplication gives

$$
\begin{aligned}
(R_z)_{00}&=p(1-d^{-2}),\\
(R_z)_{01}&=c(1-mz/d)-p\beta(1-mz)/d^2,\\
(R_z)_{11}&=-p\beta^2|1-mz|^2/d^2
-2\beta m\operatorname{Re}[c(z-m)]/d.
\end{aligned}
\tag{1096.2}
$$

Define

$$
a_z=|1-mz/d|^2>0,\qquad b_z=|1-mz|^2,
$$

$$
G_z=m^2/d+d^{-2}-mx(d^{-1}+d^{-2})+imy(d^{-1}-d^{-2}).
$$

Using $x^2+y^2=1$ gives

$$
|G_z|^2-a_zb_z/d^2=-(d^2-1)s b_z/d^4.
$$

Completing the square in the determinant therefore yields

$$
\boxed{\det R_z=-a_z\left|c-\frac{\beta pG_z}{a_z}\right|^2
-\frac{\beta^2p^2(d^2-1)s b_z}{d^4a_z}\le0.}
\tag{1096.3}
$$

For a Hermitian two-dimensional matrix with nonpositive determinant, its eigenvalues have opposite signs or one is zero. Hence

$$
\|R_z\|_1^2=((R_z)_{00}-(R_z)_{11})^2+4|(R_z)_{01}|^2.
$$

This formula does not require a traceless branch.

Now put $w=1-d^{-1}\in[0,1)$ and $\alpha=1-d^{-2}=2w-w^2$. Substitute the fair phases in (1096.2) and use (1096.3). Averaging the two signs cancels the odd terms and gives the exact mean squared identity

$$
\begin{aligned}
\frac18\sum_{j=\pm}\|R_{z_j}\|_1^2
&=(s+m^2w^2)u^2+(s+2m^2w)v^2
-2p\sqrt{s\alpha}(1-w)u+p^2\alpha\\
&=(1-w^2)s|c|^2-2p\sqrt{s\alpha}(1-w)u
+\alpha(p^2+m^2v^2)+w^2|c|^2.
\end{aligned}
\tag{1096.4}
$$

The second equality uses $s+m^2=1$. Cauchy–Schwarz bounds $e_0^2/4$ by either side of (1096.4). This step replaces the square of the mean norm by the mean squared norm.

The exact entropy derivative gives

$$
C_m(c)=2|c|^2\int_{m^2}^1
h\!\left(\sqrt{(2p-1)^2+4t|c|^2}\right)dt
\ge2sH|c|^2.
\tag{1096.5}
$$

The nonnegative series of $h$ proves monotonicity. Improper integration proves the same identity at a pure nondiagonal source. Here $r<1$ for $0<p<1$ and $m<1$.

Set

$$
X=\sqrt{2Hs}|c|,\qquad Z=\sqrt{p\ell},\qquad
J=p+m^2v^2/p,\qquad b=|c|^2/p.
$$

The last line of (1096.4) equals $(X,Z)M(X,Z)^{\mathsf T}$, where

$$
M=\begin{pmatrix}
\dfrac{1-w^2}{2H}&-\dfrac{\sqrt{p\alpha}(1-w)}{\sqrt{2H\ell}}\dfrac{u}{|c|}\\
-\dfrac{\sqrt{p\alpha}(1-w)}{\sqrt{2H\ell}}\dfrac{u}{|c|}&\dfrac{\alpha J+w^2b}{\ell}
\end{pmatrix}.
$$

Both diagonal entries are nonnegative, and

$$
(1-w^2)(\alpha J+w^2b)\ge p\alpha(1-w)^2u^2/|c|^2
$$

because $J\ge p$, $u^2\le|c|^2$, and $1-w^2\ge(1-w)^2$. Thus $M$ is positive semidefinite, and its largest eigenvalue is at most its trace. The logarithmic series gives

$$
\ell=-2\log(1-w)\ge2w+w^2=\alpha+2w^2,\qquad
M_{22}\le\max\{J,b/2\}.
$$

Combining these inequalities with $X^2+Z^2\le\Delta_0$ proves (1096.1).

Physical positivity gives $b\le1-p$ and $p\le(1+r)/2$. Also,

$$
4p+4m^2v^2/p
\le4p+\frac{r^2-(2p-1)^2}{p}
=4+\frac{r^2-1}{p}\le2+2r.
$$

The other alternative obeys $2/H+2b\le2+2(1-p)\le4$. Since $K_*\ge4$, (1096.1) proves the claimed universal constant in this class.

The omitted divisions cause no endpoint gap. If $c=0$, the fair branches give $e_0^2=4p^2\alpha\le4p\Delta_0$. If $\beta=0$, then $e_0^2=4s|c|^2$ and (1096.5) applies. At $p=0$ both boundary quantities vanish. At $p=1$ the diagonal-source calculation applies. These cases cover every source rank. $\square$

**Theorem 1096.3 (Sharpness on faithful finite-reference states).** For every fixed $0<p<1$ and $m<1$, put $H_p=h(|2p-1|)$, choose $c=-\beta/(2H_p)$, and let $\beta\downarrow0$. Then

$$
\Delta_0=s\beta^2\left(p+\frac1{2H_p}\right)+O(\beta^4),\qquad
e_0^2=4s\beta^2\left(p+\frac1{2H_p}\right)^2+O(\beta^4).
$$

Taking $\varepsilon=s^2\beta^4>0$ in the actual states of Theorem 1096.1 gives

$$
\frac{e_\varepsilon^2}{\Delta_\varepsilon}\longrightarrow4p+\frac2{H_p}.
$$

Both joint states and both retained and environmental marginals are faithful at every sufficiently small finite point. The retained reference has rank two throughout the path.

*Proof.* The source is faithful for sufficiently small $\beta$. Its coherence is real, so conjugation interchanges the two branches and their trace norms agree. Expanding (1096.4), (1096.5), and $\ell=\log(1+s\beta^2)$ proves the boundary expansions. The finite estimates in Theorem 1079.1 give an $O(\varepsilon)$ residual error and an $O((\varepsilon^2+\beta|c|\varepsilon)(1+|\log\varepsilon|))$ loss error. At fixed $s>0$ the chosen positive $\varepsilon$ makes them negligible relative to $\beta$ and $\beta^2$, respectively. Thus the same quotient holds on the actual finite-reference states.

Maximizing $p$ gives $K_*$. For completeness, $J_0(r)=r/\operatorname{atanh}r$ satisfies

$$
J_0''(r)=\frac{2(r-\operatorname{atanh}r)}{(1-r^2)^2\operatorname{atanh}(r)^3}<0\qquad(0<r<1).
$$

The unique maximizing $r_*$ solves

$$
\operatorname{atanh}(r_*)^2+\operatorname{atanh}(r_*)
=\frac{r_*}{1-r_*^2},\qquad
r_*=0.81851507927815725887\ldots .
$$

The half $p\le1/2$ gives a coefficient at most four. The rational enclosures of Corollary 1078.4 place $K_*$ strictly between $5.05769147617487649477$ and $5.05769147617487649478$. This proves sharpness of the stated constant through actual faithful states, rather than only sharpness of a quadratic majorant. $\square$

**Corollary 1096.4 (Arbitrary phase laws in an opposite-coherence sector).** Assume $0\le\beta\le1$ and $c$ is real with $c\le0$. Replace the fair law by any finite law $\pi=\sum_j\pi_j\delta_{z_j}$ with $\pi_j>0$, $|z_j|=1$, and $\sum_j\pi_jz_j=m$. Use the original phases to define the actual source, reference, return, and boundary residual by the corresponding weighted direct sums. Then

$$
e_0(\pi)=\sum_j\pi_j\|R_{z_j}\|_1\le e_0(\text{fair}),\qquad
e_0(\pi)^2\le K_*\Delta_0.
$$

The constant is sharp over this larger sector. The conclusion allows any finite number of phases.

*Proof.* For real $c$, (1096.2) and (1096.3) show that the branch norm depends only on $x=\operatorname{Re}z$ and equals $\sqrt{q_0+q_1x+q_2x^2}$. One explicit expansion is

$$
\begin{aligned}
L&=2m(\beta c/d-p\beta^2/d^2),& a_0&=2p\alpha-mL,\\
b_0&=c-p\beta/d^2,& c_0&=m(p\beta/d^2-c/d),\\
q_0&=a_0^2+4(b_0^2+c_0^2),&q_1&=2a_0L+8b_0c_0,\qquad q_2=L^2.
\end{aligned}
$$

Using $d^2=1+(1-m^2)\beta^2$ gives

$$
q_2=\frac{4\beta^2m^2(\beta p-dc)^2}{d^4},
$$

$$
4q_0q_2-q_1^2
=-\frac{64m^2(\beta p-dc)^2}{d^6}
\bigl[\beta^2p^2-2\beta pc+J_c c^2\bigr],\qquad
J_c=d^2(1-\beta^2)+\beta^2m^2(2d-1).
\tag{1096.6}
$$

The sector assumptions make $J_c$ and the bracket nonnegative. If $p\beta>0$, (1096.3) is strictly negative, so the branch norm is positive on $[-1,1]$. Its second derivative is $(4q_0q_2-q_1^2)/(4(q_0+q_1x+q_2x^2)^{3/2})$, which is nonpositive. Jensen's inequality, with $\mathbb E x=m$, proves the comparison. The fair branches have equal norm. At $\beta=0$ the norm is $2|c|\sqrt{1+m^2-2mx}$, which is also concave. At $p=0$ it vanishes, and at $m=0$ it is constant. Theorem 1096.2 proves the bound, and the sharp family of Theorem 1096.3 lies in this sector. $\square$

**Theorem 1096.5 (Finite-reference certificate and uniform loss-scale removal).** For the original physical fair law, or any original law in Corollary 1096.4, define

$$
b_\varepsilon=\sum_j\pi_j\|T_{\varepsilon,z_j}-T_{0,z_j}\|_1,\qquad
a_\varepsilon=\left|\operatorname{Tr}(P\log Q_\varepsilon)-\operatorname{Tr}(A\log B_\varepsilon)-p\ell\right|.
$$

For the fair law $\pi_\pm=1/2$. All quantities use the same actual source and reference as the residual being bounded. Exactly,

$$
|\Delta_\varepsilon-\Delta_0|=a_\varepsilon,\qquad
|e_\varepsilon-e_0|\le b_\varepsilon,\qquad
\boxed{e_\varepsilon\le\sqrt{K_*(\Delta_\varepsilon+a_\varepsilon)}+b_\varepsilon.}
\tag{1096.7}
$$

For every finite $M$ there are constants $C_M$ and $\varepsilon_M>0$ such that, uniformly over $\beta\le M$, every physical $p,c$, every $m\in[0,1)$, and $0<\varepsilon\le\varepsilon_M$,

$$
b_\varepsilon\le C_M\varepsilon,\qquad
a_\varepsilon\le C_M(\varepsilon^2+\beta|c|\varepsilon)(1+|\log\varepsilon|).
\tag{1096.8}
$$

The constants do not depend on phase count, phase weights, source rank, or the environmental block ranks in Theorem 1096.6. Consequently, along any sequence in the stated class with positive actual loss, $\beta\le M$, and

$$
\varepsilon^2=o(\Delta_\varepsilon),\qquad
(\varepsilon^2+\beta|c|\varepsilon)(1+|\log\varepsilon|)=o(\Delta_\varepsilon),
\tag{1096.9}
$$

one has $\limsup e_\varepsilon^2/\Delta_\varepsilon\le K_*<6$. For unbounded tilt the exact computable conditions $a_\varepsilon=o(\Delta_\varepsilon)$ and $b_\varepsilon=o(\sqrt{\Delta_\varepsilon})$ still imply the same conclusion.

*Proof.* Subtract the exact entropy expressions for $\Delta_\varepsilon$ and $\Delta_0$. The source entropy terms cancel and give $a_\varepsilon$. The triangle inequality gives the residual comparison. Apply Theorem 1096.2 or Corollary 1096.4 to obtain (1096.7).

The uniform estimates follow from the canceled calculation of Theorem 1079.1. Explicitly,

$$
K_{\varepsilon,z}=\sqrt{\frac{S+2\varepsilon d}{S+2\varepsilon}}
(SB_\varepsilon+\varepsilon I)V_z^*(SQ_\varepsilon+\varepsilon dI)^{-1}.
$$

The determinant in the inverse is $\varepsilon d(S+2\varepsilon d)$. Every numerator entry has a factor $\varepsilon$. After cancellation the denominator is bounded below by one. On compact tilt ranges the resulting expression has uniformly bounded derivatives through $\varepsilon=0$ and $m=1$, uniformly over unit phases. Since $P$ is a density, this gives a uniform $O_M(\varepsilon)$ trace-norm error for every branch and hence for any weighted sum.

For the uniform entropy estimate, set $L=1+\beta^2$, $S=L+\epsilon^2$, and
$$
M_a=\begin{pmatrix}\epsilon^2&a\beta\epsilon\\a\beta\epsilon&L\end{pmatrix},
\qquad a\in\{1,m\}.
$$
The actual matrices $B_\epsilon$ and $Q_\epsilon$ are $M_1/S$ and $M_m/S$. Write $\nu_\pm$ for the eigenvalues of $M_a$. Rayleigh bounds and trace give $0<\nu_-\le\epsilon^2$ and $L\le\nu_+\le L+\epsilon^2$. Since $\det M_a=\epsilon^2(L-a^2\beta^2)$, the normalized small eigenvalue $\lambda_-=\nu_-/S$ satisfies
$$
\log\lambda_-=\log(\epsilon^2/L^2)+\log(L-a^2\beta^2)+O_M(\epsilon^2),
\qquad \log(1-\lambda_-)=O_M(\epsilon^2)
$$
uniformly for bounded $\beta\le M$. The small spectral projector is $(\nu_+I-M_a)/(\nu_+-\nu_-)$. Its off-diagonal entry is $O_M(\beta\epsilon)$. Rationalizing the quadratic discriminant gives
$$
0\le \nu_+-L\le \frac{a^2\beta^2\epsilon^2}{L-\epsilon^2}.
$$
Thus its top diagonal differs from one by $O_M(\epsilon^2)$ and the other is $O_M(\epsilon^2)$. Its weight in $A$ at $a=1$, or in $P$ at $a=m$, equals $p+O_M(\epsilon^2+\beta|c|\epsilon)$. In the difference of the two supported-log traces the common $p\log(\epsilon^2/L^2)$ cancels, leaving $p\log d^2$ with a uniform error $O_M((\epsilon^2+\beta|c|\epsilon)(1+|\log \epsilon|))$. This argument only uses bounded source entries and holds at the rank-one source boundary. Weighted branch bounds give independence from the number of phases. Squaring (1096.7) under (1096.9), or under the two exact error conditions, proves the normalized conclusion. $\square$

At fixed positive boundary loss, (1096.9) holds as $\varepsilon\downarrow0$ on a bounded tilt range. The sharp faithful path in Theorem 1096.3 also satisfies it. These are sufficient removal criteria. They impose an explicit loss-scale condition and do not establish a bare coefficient $K_*$ at every finite $\varepsilon$ or cover every simultaneous spectral collapse.

**Theorem 1096.6 (Exact environmental CPTP equivalence on the actual triple).** Let $\tau=\bigoplus_j\tau_j$ be a finite environmental density with $\operatorname{Tr}\tau_j=\pi_j>0$, and let $U=\bigoplus_jz_jI_j$. In retained-first order set

$$
W=\operatorname{diag}(I,U),\qquad
\rho_\tau=W(A\otimes\tau)W^*,\qquad
\sigma_{\varepsilon,\tau}=W(B_\varepsilon\otimes\tau)W^*.
$$

For the fair theorem use two blocks of trace $1/2$ and phases $z_\pm$. For Corollary 1096.4 use its original phase blocks and weights. The actual retained marginals are $P,Q_\varepsilon$, and both actual environmental marginals are $\tau$. The channel that measures the blocks and records the original flag, and the reverse channel that prepares $\tau_j/\pi_j$ conditional on flag $j$, recover exactly the source, reference, and recomputed ordinary return in both directions. Thus the loss, trace residual, and attainable decision risks at every tensor power agree exactly with those of the original flag experiment. The statements allow moving environmental dimensions and ranks.

*Proof.* Let $\Pi_j$ project onto block $j$. The environmental maps are

$$
\mathcal C(H)=\sum_j\operatorname{Tr}(\Pi_jH)|j\rangle\langle j|,\qquad
\mathcal D(F)=\sum_j\langle j|F|j\rangle\,\tau_j/\pi_j.
$$

Both maps are CPTP on their full matrix algebras. The actual states have blocks $V_{z_j}AV_{z_j}^*\otimes\tau_j$ and $V_{z_j}B_\varepsilon V_{z_j}^*\otimes\tau_j$. The ordinary return, recomputed from the latter reference and $Q_\varepsilon$, has blocks

$$
V_{z_j}T_{\varepsilon,z_j}V_{z_j}^*\otimes\tau_j.
$$

Indeed the positive square root factors within each block, and $\sqrt{\tau_j}I\sqrt{\tau_j}=\tau_j$. Applying $\mathcal C$ gives the weighted original flag blocks, and applying $\mathcal D$ recovers these three matrices exactly. Tensoring the channels and pulling back tests proves equality of attainable risks. Trace-norm contraction and relative-entropy data processing in both directions give equality of the scores. $\square$

The fair class therefore has an exact two-flag environmental representation. In Corollary 1096.4 the exact representation keeps the original phase count. The comparison with the fair residual changes no physical input in that corollary. It supplies an upper bound and does not assert an exact two-flag compressor for every phase law. For arbitrary coherent environments with the two prescribed phases, Theorem 1076.1 still gives the same boundary residual upper bound by its same-input decoder. The shared environmental marginal and two-way equality asserted here use the stated block-diagonal class.

**Theorem 1096.7 (Actual source–return decision and copy-scale transfer).** Test $\rho$ against its own recomputed ordinary return $Y_\varepsilon$, with equal priors. The exact optimal risk is

$$
R_{\mathrm{opt},\varepsilon}=\frac12-\frac{e_\varepsilon}{4}
\ge\max\left\{0,\frac12-\frac{\sqrt{K_*(\Delta_\varepsilon+a_\varepsilon)}+b_\varepsilon}{4}\right\}.
\tag{1096.10}
$$

On flag $j$, the retained effect $V_{z_j}\mathbf1_{(0,\infty)}(R_{z_j})V_{z_j}^*$ defines a physical test on the actual finite-reference states, deciding source on that event. At fixed $A,\beta,m$ and original phase law, this test is independent of $\varepsilon$. Its risk $R_{\mathrm{bdry},\varepsilon}$ satisfies

$$
\left|R_{\mathrm{bdry},\varepsilon}-\left(\frac12-\frac{e_0}{4}\right)\right|\le b_\varepsilon/4,\qquad
0\le R_{\mathrm{bdry},\varepsilon}-R_{\mathrm{opt},\varepsilon}\le b_\varepsilon/2.
\tag{1096.11}
$$

Let $Y_0=\bigoplus_j\pi_jV_{z_j}T_{0,z_j}V_{z_j}^*$. This is a density on the same physical carrier, and

$$
\|Y_\varepsilon^{\otimes N}-Y_0^{\otimes N}\|_1\le Nb_\varepsilon\qquad(N\ge1).
\tag{1096.12}
$$

The source is unchanged. Every decision risk with loss in $[0,1]$ transfers between these two source–return experiments with error at most $Nb_\varepsilon/2$. In particular, $b_\varepsilon=o(\Delta_\varepsilon)$ suffices on bounded $N\Delta_\varepsilon$ windows. The sharp path of Theorem 1096.3 satisfies this stronger condition.

*Proof.* Helstrom's identity gives (1096.10) from (1096.7). The weighted mean of $\operatorname{Tr}R_z$ is zero, so the limiting source-minus-return event probability for the displayed effect is $e_0/2$. Also $\|Y_\varepsilon-Y_0\|_1=b_\varepsilon$ and both returns have trace one. Thus the probability of any event changes by at most $b_\varepsilon/2$, which gives the first risk bound in (1096.11). The inequality $|e_\varepsilon-e_0|\le b_\varepsilon$ gives its excess-risk bound. A telescoping expansion of the two tensor powers proves (1096.12), since each factor is a density. Half the trace norm controls every $[0,1]$-valued loss, which proves the risk transfer. Theorem 1096.6 transfers the tests exactly to its environmental block realizations. No branch is conditionally normalized in this argument. $\square$

### Exact phase extremization for real source coherence

Keep the reference boundary above and make $c=u$ real in the basis where the reference coherence is real. Allow any finite phase law on the unit circle with mean $m$. Its retained pair and its exact entropy loss at any positive reference parameter $\epsilon$ are determined by $m$, since each joint block conjugates the same source and reference matrices and the phase weights are common to the two states.

Write $x=\Re z$ and set
$$
L=2m(\beta u/d-p\beta^2/d^2),\qquad A_0=2p\alpha-mL,\qquad
B=u-p\beta/d^2,\qquad C=m(p\beta/d^2-u/d),
$$
with $\alpha=1-d^{-2}$. The boundary residual in a branch has diagonal difference $A_0+Lx$ and off-diagonal entry $B+Cz$. The determinant identity thus gives
$$
\|R_z\|_1=\sqrt{Q(x)},\qquad
Q(x)=(A_0+Lx)^2+4(B^2+C^2+2BCx).
$$
If $Q(x)=q_2x^2+q_1x+q_0$, set $D=4q_2q_0-q_1^2$. Whenever the norm is positive, the second derivative of $\sqrt Q$ equals $D/(4Q^{3/2})$. It is positive throughout the interval when $p\beta>0$ by the strict determinant inequality, and the cases $\beta=0$ or $p=0$ follow from $Q=4u^2(1+m^2-2mx)$ or a zero residual, respectively. Therefore
$$
\max_{\mathbb E z=m}\mathbb E\|R_z\|_1=
\begin{cases}
\sqrt{Q(m)},&D\le0,\\[2pt]
\dfrac{1+m}{2}\sqrt{Q(1)}+\dfrac{1-m}{2}\sqrt{Q(-1)},&D\ge0.
\end{cases}
$$
The values agree at $D=0$. Concavity gives the first formula and the endpoint chord of a convex function gives the second. The first is attained at $m\pm i\sqrt{1-m^2}$ with equal weights. The second is attained at $1,-1$ with weights $(1\pm m)/2$. Both laws have the required complex mean, and they attain every maximum in this real-coherence boundary class.

For fixed $p\beta>0$ and $D\ne0$, the same phase support remains optimal for all sufficiently small positive $\epsilon$. Indeed the exact finite-phase block is
$$
T_{\epsilon,z}=\sqrt{B_\epsilon}V_z^*L_\epsilon V_z\sqrt{B_\epsilon}.
$$
Write $\sqrt{B_\epsilon}=\begin{psmallmatrix}a&b\\b&g\end{psmallmatrix}$ and $L_\epsilon=\begin{psmallmatrix}l&k\\k&n\end{psmallmatrix}$ with real entries. For $z=x+i y$, direct multiplication gives
$$
\begin{aligned}
(T_{\epsilon,z})_{00}&=a^2l+b^2n+2abkx,\\
(T_{\epsilon,z})_{11}&=b^2l+g^2n+2bgkx,\\
(T_{\epsilon,z})_{01}&=ab l+bg n+k(ag+b^2)x+i k(ag-b^2)y.
\end{aligned}
$$
Using $y^2=1-x^2$, the squared trace norm is a quadratic in $x$ whenever the determinant of the residual is negative. The boundary determinant is uniformly negative on the compact circle for the fixed parameters, and the canceled finite-reference formula gives uniform convergence over that circle. The three coefficients converge to those of $Q$, so the nonzero curvature sign is preserved for sufficiently small $\epsilon$. The same concavity or chord proof then gives the exact finite optimizer in its indicated phase class.

For $p=1/4$, $m=3/5$, $d=\beta=5/3$ and $u=1/3$, the source is faithful and
$$
Q(x)=x^2/100+x/125+4627/22500,\qquad D=4591/562500>0.
$$
The antipodal law strictly improves the residual at the same retained pair and the same entropy loss. This strict comparison also holds on the actual faithful finite inputs for sufficiently small positive $\epsilon$ by convergence, and the finite interval replay at $\epsilon=10^{-6}$ certifies it directly. The optimal equal-prior error when each source is tested against its recomputed ordinary return is $1/2-e_\epsilon/4$. It is strictly smaller for the antipodal law in this fixture. This two-phase characterization sharpens the general three-phase extremization of §1077 for the real-coherence boundary. The sharp all-tilt coefficient for the antipodal branch and the general complex-coherence extremization remain open.

For real coherence the antipodal branch also has a uniform coefficient strictly below six. Set $w=1-1/d$ and $\ell=\log d^2$. At $u=0$, each branch residual is $p(|0\rangle\langle0|-v_zv_z^*)$ with $v_z=(1,\beta(1-m\bar z))^{\mathsf T}/d$. Its norm is $p\sqrt{(1+\|v_z\|^2)^2-4/d^2}$. The square root here is concave in $\|v_z\|^2$, and $\mathbb E\|v_z\|^2=1$. Consequently the averaged diagonal-source residual is at most $2p\sqrt\alpha$.

For an antipodal phase let $g_z=1-mz$. Then $z-m=zg_z$ and $1-mz/d=w+g_z/d$. The boundary residual difference between the source with coherence $u$ and its diagonal source has norm
$$
2|u|\sqrt{(w+g_z/d)^2+(\beta m g_z/d)^2}
\le 2|u|\left(w+\frac{g_z}{d}\sqrt{1+\beta^2m^2}\right).
$$
Average using $\mathbb E g_z=s$ and $s(1+\beta^2m^2)\le d^2$. Including the diagonal part gives $e_{\mathrm{anti}}/2\le p\sqrt\alpha+|u|w+|u|\sqrt s$.

Source positivity and $\ell\ge\alpha+2w^2$ yield
$$
p\sqrt\alpha+|u|w\le\sqrt{p\ell}\sqrt{(1+p)/2}.
$$
Together with $C_m(u)\ge 2s h(r)u^2$ for $r=\sqrt{(2p-1)^2+4m^2u^2}$, Cauchy–Schwarz gives
$$
e_{\mathrm{anti}}^2\le(2+2p+2/h(r))\Delta_0
\le(3+r+2/h(r))\Delta_0.
$$
The fair coefficient is at most the same expression since $2+2r\le 3+r$. The exact phase extremization therefore gives, for every real-coherence phase law,
$$
e_0^2\le K_{\mathbb R}\Delta_0,\qquad
K_{\mathbb R}=\max_{0\le r\le1}\bigl(3+r+2/h(r)\bigr)<6 .
$$
An explicit bound is $K_{\mathbb R}\le 11/2$. Indeed $h(r)\ge1+r^2/3$ and $\tfrac{11}{2}-[3+r+6/(3+r^2)]$ has numerator $(1-r)(r^2-3r/2+3/2)\ge0$ over denominator $3+r^2$. The finite-loss transfer estimates above are uniform in the phase law because the reference expansion only uses its mean and the canceled recovery formula is uniform on the unit circle. Thus the same sufficient small-reference criterion controls these actual real-coherence experiments with coefficient $K_{\mathbb R}$. The optimal coefficient across phase laws lies between the fair coefficient $K_*$ and this upper bound. Both original marginals remain the actual marginals of each particular law.

The unrestricted coefficient-six question $C(2)=6$ remains open.

## 追加锚（本行以下为增补区）

## 1097. Sharp complex-coherence, all-phase ordinary Petz reference boundary

All trace norms are unhalved.

**Theorem 1097.1 (Exact circle roof and two-phase optimizer).** For real $a\in\mathbb R^3$, $B\in\mathbb R^{3\times2}$ and $|\mu|<1$, let $g(z)=|a+Bz|$ on $|z|=1$. Then
$$
\boxed{\max_{\mathbb Ez=\mu}\mathbb E g(z)
=\sqrt{|a+B\mu|^2+\gamma(1-|\mu|^2)}},\qquad
\gamma=\lambda_{\max}(BB^{\mathsf T}-aa^{\mathsf T}).
\tag{1097.1}
$$
A two-point law attains the maximum. Unless $g$ is the restriction of an affine function, this maximizing law is unique for every interior mean. At a boundary mean the only law is its point mass.

Here is also an exact construction of the phases. Set $M=[a\ B]$, $J=\operatorname{diag}(-1,1,1)$, $C=M^{\mathsf T}M-\gamma J$, $v=(1,\mu)^{\mathsf T}$ and $F=\sqrt{v^{\mathsf T}Cv}$. In the nonaffine case, $F>0$ and
$$
H=\frac{Cv v^{\mathsf T}C}{F^2}-C=hh^{\mathsf T}
$$
is nonzero positive semidefinite of rank one. Choose a unit vector $n\in\mathbb R^2$ perpendicular to $(h_1,h_2)$, and put
$$
q_\pm=-\mu\cdot n\pm\sqrt{(\mu\cdot n)^2+1-|\mu|^2},\quad
z_\pm=\mu+q_\pm n,\quad
\pi_+=\frac{-q_-}{q_+-q_-},\quad \pi_-=\frac{q_+}{q_+-q_-}.
\tag{1097.2}
$$
These are the two phases and their weights. In the affine case any chord through $\mu$ works.

*Proof.* The compact convex hull of the graph of $g$ has a concave upper roof $F$ and an attained affine upper support $L$ at each interior mean. Optimizers are supported on its contact set. The nonnegative trigonometric polynomial $L^2-g^2$ has degree at most two. Unless identically zero, it has at most two distinct circle zeros, each of even multiplicity; an interior mean requires exactly two. If $\ell$ is an affine equation for their chord, comparison of the degree-four polynomials obtained by multiplying by the squared complex circle coordinate gives $L^2-g^2=k\ell^2$ on the circle with $k>0$. A quadratic vanishing on the circle is a multiple of $|z|^2-1$. Thus, for coefficient vectors $l,h$, including the affine case,
$$
S+\lambda J=ll^{\mathsf T}-hh^{\mathsf T},\qquad S=M^{\mathsf T}M.
$$
Evaluation at $(1,\mu)$ gives $F^2=|a+B\mu|^2-\lambda(1-|\mu|^2)$, and convexity gives $-\lambda\ge0$. For $S>0$, $S^{1/2}JS^{1/2}$ has two positive eigenvalues and one negative. The smaller positive root of $\det(S-\gamma J)=0$, if distinct, leaves a positive semidefinite matrix of rank two, contradicting the positive index at most one above. Hence $\gamma=-\lambda$ is the largest eigenvalue. The matrices $MJM^{\mathsf T}$ and $S^{1/2}JS^{1/2}$ have the same characteristic polynomial. Replace $S$ by $S+\delta I$ and pass to the limit to cover singular $S$, using uniform convergence of the boundary norms and their roofs. The contact argument proves uniqueness. Differentiating $F(v)=\sqrt{v^{\mathsf T}Cv}$ gives the supporting coefficients $Cv/F$ and the displayed rank-one $H$; its contact chord yields (1097.2). $\square$

**Theorem 1097.2 (Actual complex-phase experiment and sharp constant).** Keep $A,B_\varepsilon,\beta,m,s,d$ of Theorem 1096.1, allowing every physical complex $c$, and take any finite original law $\pi$ on $|z|=1$ with $\sum\pi_jz_j=m$. Define the actual states by
$$
\rho_\pi=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,\qquad
\sigma_{\varepsilon,\pi}=\bigoplus_j\pi_jV_{z_j}B_\varepsilon V_{z_j}^*.
$$
Their actual retained marginals remain $P=\Phi_m(A),Q_\varepsilon=\Phi_m(B_\varepsilon)$; both environmental marginals are $\operatorname{diag}(\pi_j)$. Their own ordinary Petz return has branches $T_{\varepsilon,z}=K_{\varepsilon,z}P K_{\varepsilon,z}^*$ of §1096.1. In particular the true loss is
$$
\Delta_\varepsilon=D(A\Vert B_\varepsilon)-D(P\Vert Q_\varepsilon),\qquad
\Delta_0=C_m(c)+p\log d^2.
$$
It is independent of the law at the fixed mean, at every $\varepsilon>0$. No branch is normalized individually.

For $R_z=A-T_{0,z}$, (1096.3) gives $\det R_z\le0$. Therefore its unhalved norm is the Euclidean norm of the real affine vector $((R_z)_{00}-(R_z)_{11},2\Re(R_z)_{01},2\Im(R_z)_{01})$. Applying (1097.1) gives the exact maximum residual over all these laws, with a two-phase maximizing law (1097.2). This optimizes a law at fixed actual retained pair; it asserts no compression channel for a prescribed law.

Throughout this entire complex-coherence, all-phase boundary class,
$$
\boxed{e_0(\pi)^2\le K_*\Delta_0},\qquad
\sup_{\Delta_0>0,\,A,\beta,m,\pi}\frac{e_0(\pi)^2}{\Delta_0}=K_*,\qquad
K_*=\max_{0\le r\le1}\left(2+2r+\frac2{h(r)}\right)
=5.05769147617487649477\ldots .
\tag{1097.3}
$$
Here $h(r)=\operatorname{atanh}(r)/r$, $h(0)=1$, $1/h(1)=0$. The equality is a sharp supremum over the class, not an equality for each law.

*Proof of the uniform sharp bound.* Put $t=m^2$, $w=1-d^{-1}$, $\alpha=1-d^{-2}=2w-w^2$, $k=\beta/d$, $q=c-pk$. Represent half the branch norm by the real scalar and complex component
$$
f(z)=\left(p\alpha+mk\Re[q(z-m)],\;cw+(q/d)(1-mz)\right)=a+b_xx+b_yy.
$$
Set $U=a+mb_x$, $V=ma+b_x$, $W=\sqrt{s}b_y$. Explicitly,
$$
U=(p\alpha,cw+sq/d),\quad V=(m\sqrt{s\alpha}\,u,mwc),\quad
W=(-m\sqrt\alpha\,v,-im\sqrt{s}\,q/d).
$$
By (1097.1), the exact squared maximal half-norm is
$$
|U|^2+\lambda_{\max}(VV^{\mathsf T}+WW^{\mathsf T}-UU^{\mathsf T})
\le |U|^2+|V|^2+|W|^2.
$$
For $0<p<1$, $c\ne0$, $\beta>0$, write $b=|c|^2/p$, $j=u^2/|c|^2$, $r=\sqrt{(2p-1)^2+4t|c|^2}$, $H=h(r)$ and $\ell=\log d^2$. Expansion gives
$$
\frac{e_0^2}{4}\le s(1+t\alpha j)|c|^2-2p\sqrt{s\alpha}(1-w)u
+p\{\alpha[p+tb(1-j)]+2tw^2b\}.
\tag{1097.4}
$$
Also $\Delta_0\ge X^2+Z^2$, where $X=\sqrt{2Hs}|c|$, $Z=\sqrt{p\ell}$, by (1096.5). The quadratic in (1097.4), expressed in $X,Z$, is positive semidefinite: its diagonal entries are
$$
\frac{1+t\alpha j}{2H},\qquad
\frac{\alpha[p+tb(1-j)]+2tw^2b}{\ell},
$$
and the squared off-diagonal is at most $p\alpha/(2H\ell)$, while the diagonals are at least $1/(2H)$ and $p\alpha/\ell$. Hence four times its trace bounds $e_0^2/\Delta_0$. The trace is affine in $j$; it suffices to bound its two endpoints.

At $j=0$, $\ell\ge\alpha+2w^2$ gives the coefficient at most
$$
2/H+4(p+tb)\le2/H+2+2r\le K_*.
$$
Here $p+tb=1-(1-r^2)/(4p)\le(1+r)/2$. At $j=1$, put $T=tb$; the coefficient is
$$
F_1=\frac{2(1+t\alpha)}H+\frac{4(\alpha p+2w^2T)}\ell.
$$
For $0<w\le2/3$, $\alpha-2w^2\ge0$, so $\alpha p+2w^2T=2w^2+(\alpha-2w^2)p-w^2(1-r^2)/(2p)$ is increasing in $p$. Using $p\le(1+r)/2$ and $t\le1$ gives
$$
F_1\le2(1+\alpha)/H+(2+2r)\alpha/\ell.
$$
If $r\ge2/3$, the first four terms of the series for $h(2/3)$ give $H>6/5$, so $2/H\le1+r$. Then $\alpha/\ell\le1-\alpha/2$ proves $F_1\le2/H+2+2r$. If $r\le2/3$, the identity $\alpha/\ell=\int_0^1(1-\alpha)^x\,dx$ and its negative third derivative in $\alpha$ give
$$
F_1\le G(r,\alpha):=\frac{2(1+\alpha)}{1+r^2/3+r^4/5}
+(2+2r)(1-\alpha/2-\alpha^2/12)<101/20<K_*
$$
on $[0,2/3]\times[0,8/9]$. The following complete exact rational certificate proves the strict rectangle inequality. It uses 32 closed intervals $[i/48,(i+1)/48]$, bounds the denominator at the left endpoint and the positive second prefactor at the right endpoint, and maximizes the resulting concave quadratic at its clipped vertex:

```python
from fractions import Fraction as Q
for i in range(32):
    lo, hi = Q(i, 48), Q(i + 1, 48)
    D = 1 + lo**2 / 3 + lo**4 / 5
    E = 2 + 2 * hi
    A, B, C = -E / 12, 2 / D - E / 2, 2 / D + E
    v = min(Q(8, 9), max(Q(0), -B / (2 * A)))
    assert A * v**2 + B * v + C < Q(101, 20)
```

For $w\ge2/3$, monotonicity of $\alpha/\ell$ gives $\alpha/\ell\le(8/9)/(2\log3)<5/12$. Also $2w^2/\ell\le5/12$: with $z=w-2/3$, the lower Taylor bound $-\log(1-w)\ge\log3+3z+9z^2/2$ implies
$$
-\log(1-w)-12w^2/5\ge\log3-16/15-z/5+21z^2/10
\ge\log3-16/15-1/210>0,
$$
using $\log3\ge13/12$ from two atanh-series terms. Thus
$$
F_1\le4/H+(5/3)(p+T)\le4/H+(5/6)(1+r)<5.
$$
Indeed $H\ge1+r^2/3$ reduces the last strict inequality to $3-15r+25r^2-5r^3\ge3-15r+20r^2>0$. This completes both endpoints. If $c=0$, Jensen applied to the rank-one difference gives $e_0\le2p\sqrt\alpha$ and coefficient at most $4p$. If $\beta=0$, $e_0=2|c|\mathbb E|1-mz|\le2|c|\sqrt s$, and (1096.5) gives coefficient at most two. These cases include $p=0,1$ and zero loss. Thus no source-rank, mean, tilt, or phase-law endpoint is lost. The faithful fair path of Theorem 1096.3 gives the lower bound $K_*$ and attains it as a supremum, including on actual finite-reference states. $\square$

**Corollary 1097.3 (Finite physical transfer and actual decision).** For every such original law use exactly $a_\varepsilon,b_\varepsilon$ of Theorem 1096.5, now summed over its original phases. Then
$$
|\Delta_\varepsilon-\Delta_0|=a_\varepsilon,\quad
|e_\varepsilon-e_0|\le b_\varepsilon,\quad
\boxed{e_\varepsilon\le\sqrt{K_*(\Delta_\varepsilon+a_\varepsilon)}+b_\varepsilon}.
\tag{1097.5}
$$
The canceled recovery formula and supported-log calculation of §1096.5 use only the mean and uniform bounds over the unit circle. Consequently (1096.8) holds unchanged for all complex coherences and all these laws, uniformly in phase count, weights, source rank, and the orthogonal environmental sector dimensions of §1096.6. For bounded $\beta$, positive actual loss and (1096.9) imply $\limsup e_\varepsilon^2/\Delta_\varepsilon\le K_*$. For arbitrary tilt the sufficient computable conditions remain $a_\varepsilon=o(\Delta_\varepsilon)$ and $b_\varepsilon=o(\sqrt{\Delta_\varepsilon})$. These are explicit loss-scale windows, not a bare finite-$\varepsilon$ coefficient assertion.

The actual equal-prior source-versus-own-return optimum is
$$
R_{\mathrm{opt},\varepsilon}=\tfrac12-e_\varepsilon/4
\ge\max\{0,\tfrac12-[\sqrt{K_*(\Delta_\varepsilon+a_\varepsilon)}+b_\varepsilon]/4\}.
$$
On each original flag, deciding source with effect $V_z\mathbf1_{(0,\infty)}(R_z)V_z^*$ is a physical finite-reference test. Exactly as in §1096.7 its risk differs from $1/2-e_0/4$ by at most $b_\varepsilon/4$, and its excess over the actual optimum is at most $b_\varepsilon/2$. Moreover $\|Y_\varepsilon^{\otimes N}-Y_0^{\otimes N}\|_1\le Nb_\varepsilon$, so every $[0,1]$-loss risk transfers with error at most $Nb_\varepsilon/2$; $b_\varepsilon=o(\Delta_\varepsilon)$ suffices on bounded $N\Delta_\varepsilon$ windows. The original-sector read and conditional preparation of §1096.6 preserve the actual source, reference, and recomputed return exactly.

### Exact finite-reference extremization

The determinant condition for the finite ordinary return holds for every faithful qubit reference $B$. To see this, write $Q=\Phi_m(B)>0$ and
$$
C=B^{-1/2}AB^{-1/2},\qquad
L=Q^{-1/2}\Phi_m(A)Q^{-1/2}.
$$
The positive unital map $X\mapsto Q^{-1/2}\Phi_m(B^{1/2}XB^{1/2})Q^{-1/2}$ sends $C$ to $L$. Therefore $\lambda_{\min}(C)I\le L\le\lambda_{\max}(C)I$. For every unit phase $z$, the top and bottom eigenvectors of $C$ give respectively a nonnegative and a nonpositive Rayleigh value for $C-V_z^*LV_z$. In dimension two this implies its determinant is nonpositive. Congruence by $B^{1/2}$ gives the same sign for $R_z=A-B^{1/2}V_z^*LV_zB^{1/2}$.

The Bloch vector of this residual is affine in $(\Re z,\Im z)$, since conjugation of $L$ by $V_z$ multiplies its upper off-diagonal entry by $z$ and leaves its diagonal entries fixed. The exact spectral formula and two-phase attainment therefore apply at every faithful finite reference $B$. For each fixed mean the extremum uses the same actual retained pair and entropy loss, and it minimizes the equal-prior source–return risk. The sharp loss-normalized estimate above concerns the reference boundary and its stated finite loss-scale transfer.

### A strict oblique phase example

Take $p=1/3$, $c=-1/5+i/4$, $m=3/5$ and $\beta=d=5/3$. The actual source qubit is faithful. The phases $(4+3i)/5$ and $(7-24i)/25$ with weights $8/13$ and $5/13$ have mean $3/5$. Exact rational interval evaluations of the branch norms place their mean half residual above $23/50$, while the fair and antipodal laws both have mean half residual below $23/50$. Thus no maximizing chord in this fixture is fair or antipodal. Uniform reference convergence transfers the strict separation to actual faithful finite references for all sufficiently small positive reference parameters. Each comparison uses the same actual retained pair and entropy loss, so the strict order also separates their optimized Helstrom risks against their respective ordinary returns.

The unrestricted ordinary Petz coefficient $C(2)$ and the loss-normalized optimum at arbitrary faithful references in this controlled model remain open.

## 追加锚（本行以下为增补区）

## 1098. Rank-one ordinary Petz recovery-to-decision transfer at fixed marginals

This section continues §1097 at revision `d2fb59c00b4d7646e97beb096fe93e88f6392274` of `ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIX.md`. It adds statements without changing earlier entries. Logarithms are natural and trace norms are unhalved. The parameter $s\in[0,1]$ below is a Chernoff power; factors $1-m^2$ are written explicitly.

**Theorem 1098.1 (Normalized physical experiment and scalar reduction).** Let $A=|0\rangle\langle0|$, let $B>0$ be a qubit density with nonzero off-diagonal entry, and let $0<m<1$. A diagonal change of basis makes that entry real and positive while preserving $A$ and all phase rotations. For a finite original law $\pi=(\pi_j,z_j)$ with $\pi_j>0$, $|z_j|=1$ and $\sum_j\pi_jz_j=m$, use the actual experiment of §1097.2:

$$
\begin{aligned}
V_z&=\operatorname{diag}(1,z),\qquad Q=\Phi_m(B)>0,\qquad P=\Phi_m(A)=A,\\
\rho_\pi&=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,\qquad
\sigma_\pi=\bigoplus_j\pi_jV_{z_j}BV_{z_j}^*,\\
Y_\pi&=\sqrt{\sigma_\pi}(I_E\otimes Q^{-1/2}AQ^{-1/2})\sqrt{\sigma_\pi}.
\end{aligned}
\tag{1098.1}
$$

Undoing the same conditional $V_{z_j}$ on both tested states gives source block $\pi_jA$ and its own ordinary Petz return block $\pi_j|w_{z_j}\rangle\langle w_{z_j}|$, where

$$
\begin{aligned}
w_z&=B^{1/2}V_z^*Q^{-1/2}|0\rangle,\\
B^{1/2}&=\begin{pmatrix}u&k\\k&v\end{pmatrix},\qquad
Q^{-1/2}|0\rangle=\begin{pmatrix}g\\h\end{pmatrix},\qquad
u,v,k,g>0,\quad h<0.
\end{aligned}
$$

Put $x=\Re z$, $a(x)=\|w_z\|^2$ and $o(x)=|\langle0,w_z\rangle|^2$. Both are affine in $x$, and

$$
\begin{aligned}
a'(x)&=2k(u+v)gh<0,\qquad o(x)=r a(x)+b,\\
r&=\frac{u}{u+v}>0,\qquad
b=\frac{(uv-k^2)(ug^2-vh^2)}{u+v},\\
L&=a(1),\qquad U=a(-1),\qquad 0<L<1<U,\\
\mathbb E_\pi a&=1,\qquad 0\le o\le a,\qquad
\mathbb E_\pi o=r+b=:q\in(0,1).
\end{aligned}
\tag{1098.2}
$$

The source and reference environmental marginals are $\operatorname{diag}(\pi_j)$; the return environmental marginal is $\operatorname{diag}(\pi_ja_j)$. In particular $Y_\pi$ has trace one. Every finite law on $[L,U]$ with mean one is realized by such a phase law. The retained source and reference and the loss

$$
\Delta=D(\rho_\pi\Vert\sigma_\pi)-D(A\Vert Q)
=D(A\Vert B)-D(A\Vert Q)
\tag{1098.3}
$$

are fixed by $B,m$.

*Proof.* The positive square-root formula for a real positive $2\times2$ matrix gives the displayed signs. Direct multiplication gives

$$
\begin{aligned}
w_z&=(ug+kh\bar z,\;kg+vh\bar z)^{\mathsf T},\\
a(x)&=(u^2+k^2)g^2+(v^2+k^2)h^2+2k(u+v)ghx,\\
o(x)&=u^2g^2+k^2h^2+2ukghx.
\end{aligned}
$$

Subtracting $ra$ gives $b$. Invertibility gives $a(x)>0$. Since $\mathbb E_\pi V_zBV_z^*=Q$,

$$
\mathbb E_\pi a
=\operatorname{Tr}\!\left(Q^{-1/2}AQ^{-1/2}Q\right)=1.
$$

Thus $a(m)=1$, and strict decrease with $-1<m<1$ gives $L<1<U$. The inequality $o\le a$ is the squared-component bound. At $z=m+i\sqrt{1-m^2}$ both components of $w_z$ have nonzero imaginary parts, so $0<o(m)<a(m)=1$, proving $0<q<1$. Conversely, invert the affine map $a(x)$; a mean-one law becomes a law on $[-1,1]$ with mean $m$. Replace each $x$ by equal weights on $x\pm i\sqrt{1-x^2}$, merging coincident endpoints. This preserves the real mean and makes the imaginary mean zero. Taking partial traces and using direct-sum relative entropy proves the marginal and loss identities. All blocks retain their actual traces. $\square$

**Theorem 1098.2 (Exact finite-copy risk and elementary asymptotic exponent).** Test $\rho_\pi^{\otimes N}$ against $Y_\pi^{\otimes N}$ with equal priors. For $N$ independent flags drawn under $\pi$, put

$$
t=\prod_{i=1}^N a_i,\qquad j=\prod_{i=1}^N o_i.
$$

The exact optimal Bayes risk and its exponent are

$$
\boxed{R_N(\pi)=\mathbb E_{\pi^{\otimes N}}
\frac{1+t-\sqrt{(1+t)^2-4j}}4},
\qquad
\boxed{\lim_{N\to\infty}-\frac1N\log R_N(\pi)
=-\log\min_{0\le s\le1}M_\pi(s)},
\tag{1098.4}
$$

$$
M_\pi(s)=\mathbb E_\pi[o a^{-s}]
=\mathbb E_\pi[(ra+b)a^{-s}].
$$

An optimal physical test reads the original flag tuple and then uses the positive spectral projection of the source-minus-return difference in that block, with the conditional rotations restored. The fair conjugate phases $m\pm i\sqrt{1-m^2}$ give $a=1$, $o=q$, and hence

$$
R_N(\mathrm{fair})=\frac{1-\sqrt{1-q^N}}2,
\qquad \xi_{\mathrm{fair}}=-\log q.
\tag{1098.5}
$$

*Proof.* In a flag tuple the unweighted source is a unit rank-one projector and the unweighted return has trace $t$ and squared overlap $j$ with that source. Their difference has at most two nonzero eigenvalues,

$$
\lambda_\pm=\frac{1-t\pm\sqrt{(1+t)^2-4j}}2.
$$

Here $0\le j\le t$, so the two signs are opposite or one eigenvalue is zero; the unhalved trace norm is $\sqrt{(1+t)^2-4j}$. Helstrom's binary minimum-error identity [H], summed with the original weights $\prod_i\pi_i$, gives (1098.4), because $\mathbb E t=1$. This is the rank-two Helstrom calculation for subnormalized branches; the two trace-one states are the full direct sums. Rationalization gives

$$
\frac{j}{2(1+t)}
\le\frac{1+t-\sqrt{(1+t)^2-4j}}4
=\frac{j}{1+t+\sqrt{(1+t)^2-4j}}
\le\frac{j}{1+t}.
\tag{1098.6}
$$

Here is a direct proof of the exponent, including minimizing powers at either endpoint. Write $K_N=\mathbb E[j/(1+t)]$. For fixed $s\in[0,1]$, tilt each physical flag weight to

$$
\widehat\pi_{s,j}=\frac{\pi_j o_j a_j^{-s}}{M_\pi(s)},
\qquad Z=\sum_{i=1}^N\log a_i.
$$

Flags with $o_j=0$ receive zero tilted weight. Positivity of $L$ and $q$ ensures $M_\pi(s)>0$, and exactly

$$
K_N=M_\pi(s)^N\mathbb E_s\frac{e^{sZ}}{1+e^Z}.
\tag{1098.7}
$$

The last integrand is at most one. Take a minimizer $s_*$. Differentiation shows that the tilted mean $\mu_*=-M_\pi'(s_*)/M_\pi(s_*)$ of $\log a$ is zero for $0<s_*<1$, nonpositive for $s_*=0$, and nonnegative for $s_*=1$. For any $\eta>0$, the law of large numbers gives probability tending to one to, respectively,

$$
|Z|\le\eta N,\qquad Z\le\eta N,\qquad Z\ge-\eta N.
$$

On the appropriate event, $e^{s_*Z}/(1+e^Z)\ge e^{-\eta N}/2$. Combining this with $K_N/2\le R_N\le K_N$ sandwiches the exponential rate between $-\log M_\pi(s_*)$ and $-\log M_\pi(s_*)+\eta$; let $\eta\downarrow0$.

The power convention is $X^0=\mathbf1_{\operatorname{supp}X}$. With this convention,

$$
\operatorname{Tr}(\rho_\pi^sY_\pi^{1-s})=M_\pi(s)
\quad(0\le s\le1),\qquad
M_\pi(0)=q,\quad M_\pi(1)=\mathbb E(o/a).
\tag{1098.8}
$$

Indeed $(|w\rangle\langle w|)^{1-s}=a^{-s}|w\rangle\langle w|$, including $s=1$ with the support convention. This also identifies (1098.4) with the known quantum Chernoff exponent [QC]; the rate proof above is elementary in this rank-one model. $\square$

For the degenerate cases omitted from Theorem 1098.1, a diagonal $B$, $m=0$, or $m=1$ gives $a=1$ and constant $o=q$. Formula (1098.5) still applies. For a diagonal $B$ or $m=1$ one has $q=1$ and $R_N=1/2$. The asymptotic prefactor $1/4$ for a constant law used below requires $q<1$.

**Theorem 1098.3 (Exact all-laws threshold).** Under Theorem 1098.1 every original phase law satisfies $\xi(\pi)\ge\xi_{\mathrm{fair}}$, and

$$
\xi(\pi)>\xi_{\mathrm{fair}}
\quad\Longleftrightarrow\quad
\mathbb E_\pi[(ra+b)\log a]>0.
\tag{1098.9}
$$

All such phase laws have $\xi(\pi)=\xi_{\mathrm{fair}}$ if and only if

$$
\boxed{\frac br\ge H(U)},\qquad
H(t)=\frac{t\log t-t+1}{t-1-\log t}\ (t>0,\ t\ne1),\qquad H(1)=1.
\tag{1098.10}
$$

*Proof.* $M_\pi$ is convex, $M_\pi(0)=q$, and $M_\pi'(0)=-\mathbb E[(ra+b)\log a]$. A convex function on $[0,1]$ has minimum strictly below its value at zero exactly when its right derivative there is negative. This proves (1098.9).

For $h(t)=(rt+b)\log t$, the tangent remainder at one is exactly

$$
h(t)-h(1)-h'(1)(t-1)
=(t-1-\log t)\{rH(t)-b\}.
\tag{1098.11}
$$

The function $H$ is strictly increasing on $(0,\infty)$. To verify this without an unstated monotonicity rule, put $p(t)=t\log t-t+1$ and $d_0(t)=t-1-\log t$. For $t\ne1$,

$$
\frac{p'(t)}{d_0'(t)}=\frac{t\log t}{t-1}=:G(t),\qquad
G'(t)=\frac{t-1-\log t}{(t-1)^2}>0.
$$

For $t>1$, $H(t)$ is the weighted average of $G$ on $[1,t]$ with weight $d_0'(x)>0$; adding an upper interval strictly raises this average. For $t<1$ it is the weighted average on $[t,1]$ with weight $-d_0'(x)>0$; removing a lower interval strictly raises it. Both one-sided limits at one are one, by the second-order Taylor expansions of $p$ and $d_0$. Thus $b/r\ge H(U)$ makes (1098.11) nonpositive throughout $[L,U]$, and taking a mean-one expectation gives $\mathbb E h\le0$.

Conversely suppose $b/r<H(U)$. For $0<\delta<1-L$ put mass $(U-1)/(U-1+\delta)$ at $1-\delta$ and mass $\delta/(U-1+\delta)$ at $U$. This law has mean one, and

$$
\mathbb E h
=\frac{\delta}{U-1+\delta}
\{h(U)-h(1)-h'(1)(U-1)\}+O(\delta^2)>0
$$

for all sufficiently small $\delta$. The bracket is strictly positive by (1098.11). The phase lift in Theorem 1098.1 is finite and physical, proving necessity. $\square$

**Theorem 1098.4 (Optimized convex envelope and at most three phases).** At fixed $B,m$ the largest attainable exponent is

$$
\boxed{\max_\pi\xi(\pi)
=-\log\min_{0\le s\le1}E(s)},\qquad
E(s)=\operatorname{co}_{[L,U]} f_s(1),\qquad
f_s(t)=(rt+b)t^{-s},
\tag{1098.12}
$$

where $\operatorname{co}$ is the greatest convex minorant. The maximum is attained by a finite phase law with at most three phases. The following rules determine this envelope exactly.

At $s=0$, $f_s$ is affine. At $s=1$, $f_s=r+b/t$ is convex for $b\ge0$ and concave for $b<0$. For $0<s<1$,

$$
f_s''(t)=s t^{-s-2}\{(1+s)b-(1-s)rt\}.
\tag{1098.13}
$$

If $f_s$ is convex throughout, its envelope is itself. If it is concave throughout, its envelope is its chord from $L$ to $U$. In the remaining case set

$$
c_s=\frac{(1+s)b}{(1-s)r}\in(L,U),\qquad
D_s(y)=f_s(U)-f_s(y)-(U-y)f_s'(y).
$$

If $D_s(L)\le0$, set $\ell=L$. Otherwise $\ell$ is the unique zero of $D_s$ in $(L,c_s)$. The envelope is $f_s$ on $[L,\ell]$ and the chord from $\ell$ to $U$ on $[\ell,U]$. Consequently the optimizing mean-one law can be chosen as $a=1$ whenever the envelope equals $f_s$ at one; otherwise $\ell<1$ and its weights are

$$
\mathbb P(a=\ell)=\frac{U-1}{U-\ell},\qquad
\mathbb P(a=U)=\frac{1-\ell}{U-\ell},\qquad
E(s)=\frac{(U-1)f_s(\ell)+(1-\ell)f_s(U)}{U-\ell}.
\tag{1098.14}
$$

For the wholly concave case use $\ell=L$ in (1098.14).

*Proof.* For any convex minorant $g\le f_s$, Jensen gives $\mathbb E f_s(a)\ge g(1)$. The point and chord laws just displayed attain the proposed envelope values, so they give the exact minimum over mean-one laws.

It remains to justify the mixed-curvature envelope. One has $D_s'(y)=-(U-y)f_s''(y)<0$ on $(L,c_s)$ and $D_s(c_s)<0$, the latter by strict concavity between $c_s$ and $U$. These facts prove the asserted existence and uniqueness of $\ell$. The slope of the chord from $\ell$ to $U$ equals $f_s'(\ell)$ at an interior root and is at most $f_s'(L)$ when $\ell=L$. The derivative of $f_s$ minus that chord slope first increases, up to $c_s$, and then decreases. It starts nonnegative; since the difference vanishes at both chord endpoints, it stays nonnegative as a function value between them. Thus the chord lies below $f_s$. The proposed piecewise function is convex, with matching slopes at an interior $\ell$. Every convex minorant lies below $f_s$ on $[L,\ell]$ and below the endpoint chord on $[\ell,U]$, proving maximality.

The probability measures on $[L,U]$ with mean one form a compact set. The integrand $f_s(t)$ is continuous jointly on the compact rectangle, so the joint minimum over this set and $s\in[0,1]$ exists. Minimizing first over the law gives (1098.12); the displayed envelope laws show that a finite law attains it. The point $a=U$ corresponds to $x=-1$, hence to the single phase $-1$. The other point $a=\ell$ lifts to at most two conjugate phases. A point mass at $a=1$ lifts to the fair conjugates. This proves the three-phase bound for the optimized exponent. $\square$

**Theorem 1098.5 (Exact finite-reference witness with uniform ten-flag marginals).** In the family $B_\varepsilon$ of Theorem 1096.1 take

$$
\varepsilon=3,\qquad \beta=5/3,\qquad m=3/5,\qquad d=5/3,
\qquad
B=\frac1{115}\begin{pmatrix}81&45\\45&34\end{pmatrix},\qquad
Q=\frac1{115}\begin{pmatrix}81&27\\27&34\end{pmatrix}.
\tag{1098.15}
$$

Use ten flags of weight $1/10$ each. The fair experiment assigns $(3+4i)/5$ to five flags and $(3-4i)/5$ to five flags. The antipodal experiment assigns $1$ to eight flags and $-1$ to two flags. Both original phase means are $3/5$. In both experiments the source and reference environmental marginals are $I_{10}/10$, the retained pair is $A,Q$, and the full reference has the same spectrum (the two eigenvalues of $B/10$, each repeated ten times). The same finite loss $\Delta$ is strictly positive, while

$$
\boxed{\xi_{\mathrm{antipodal}}>\xi_{\mathrm{fair}}
=-\log(763353/866125)}.
\tag{1098.16}
$$

*Proof and exact rational certificate.* The two reference determinants are $729/13225$ and $2025/13225$, so both references are faithful. Exact square-root certificates are

$$
B^{1/2}=\frac1{13\sqrt{115}}\begin{pmatrix}108&45\\45&61\end{pmatrix},\qquad
Q^{-1/2}=\frac{\sqrt{115}}{45\sqrt{205}}\begin{pmatrix}79&-27\\-27&126\end{pmatrix}.
$$

Their product in (1098.1) gives

$$
\begin{aligned}
w_z&=\frac1{65\sqrt{205}}
\begin{pmatrix}948-135\bar z\\395-183\bar z\end{pmatrix},\\
a(x)&=\frac{1106443-400530x}{866125},\qquad
o(x)=\frac{916929-255960x}{866125},\\
L&=\frac{4177}{5125},\qquad U=\frac{8917}{5125},\qquad
r=\frac{108}{169},\qquad b=\frac{209853}{866125},\\
q&=\frac{763353}{866125},\qquad
\frac br=\frac{23317}{61500}<L<1<U,\qquad
\frac45L+\frac15U=1.
\end{aligned}
\tag{1098.17}
$$

These identities can be checked solely by squaring the two real matrices and expanding the two squared moduli; they supply exact rational evidence for normalization and the strict inequality. Since

$$
h''(t)=\frac{rt-b}{t^2}>0\quad(L\le t\le U),
$$

strict Jensen gives $\frac45h(L)+\frac15h(U)>h(1)=0$, and (1098.9) proves (1098.16). The loss identity and all source/reference marginals follow from the original ten blocks in (1098.1). The return's flag weights are $a_j/10$.

For an explicit positive-loss certificate, the resolvent formula for $\log$ gives

$$
\begin{aligned}
\Delta&=\langle0,(\log Q-\log B)0\rangle\\
&=\int_0^\infty
\frac{(t+34/115)(45^2-27^2)/115^2}
{\det(B+tI)\det(Q+tI)}\,dt>0.
\end{aligned}
\tag{1098.18}
$$

Both determinants are positive for $t\ge0$; the integral is finite and its integrand is strictly positive. Thus the loss and exponent separation concern actual finite faithful references at a fixed positive loss. $\square$

**Theorem 1098.6 (Robustness for faithful sources).** In the same two ten-flag experiments keep (1098.15) and replace the source by $A_\delta=\operatorname{diag}(1-\delta,\delta)$. For all sufficiently small $\delta>0$, both source–return pairs are faithful and their optimal collective equal-prior exponents still satisfy

$$
\xi_{\mathrm{antipodal},\delta}>\xi_{\mathrm{fair},\delta}.
$$

They have the same retained source/reference pair $A_\delta,Q$, the same source and reference environmental marginal $I_{10}/10$, the same reference spectrum, and the same strictly positive loss $D(A_\delta\Vert B)-D(A_\delta\Vert Q)$.

*Proof.* Write $K_z=B^{1/2}V_z^*Q^{-1/2}$ and $T_{\delta,z}=K_zA_\delta K_z^*$. The matrices $K_z$ are invertible, so $T_{\delta,z}>0$ for $0<\delta<1$. The quantum Chernoff theorem [QC] identifies the operational exponent with minus the logarithm of

$$
C_{\pi,\delta}=\min_{0\le s\le1}C_{\pi,\delta}(s),\qquad
C_{\pi,\delta}(s)=\sum_j\pi_j\operatorname{Tr}
\bigl[A_\delta^s T_{\delta,z_j}^{1-s}\bigr].
\tag{1098.19}
$$

For $\delta>0$ the two endpoint values are one. At $\delta=0$ they are the supported values in (1098.8). The following argument keeps this distinction explicit.

For each fair flag, $T_{0,z}$ is a rank-one projector of trace one and $\operatorname{Tr}(AT_{0,z})=q$. Its top eigenvalue $\lambda_{\delta,z}$ tends to one, and its top spectral projection $\Pi_{\delta,z}$ tends to $T_{0,z}$. For $0<\delta<1/2$, one nonnegative term in the double spectral expansion of the trace in (1098.19) is

$$
(1-\delta)^s\lambda_{\delta,z}^{1-s}
\operatorname{Tr}(A\Pi_{\delta,z})=q+o(1),
$$

uniformly for $0\le s\le1$. Uniformity follows because both positive bases tend to one and the spectral projections converge. Every other spectral term is nonnegative. Averaging therefore gives $C_{\mathrm{fair},\delta}(s)\ge q-o(1)$ uniformly in $s$. At the fixed interior power $s=1/2$, continuity of positive matrix powers gives convergence to $q$. Hence $C_{\mathrm{fair},\delta}\to q$.

For the antipodal law, (1098.9) supplies a fixed interior $s_0\in(0,1)$ and $\gamma>0$ with $M_{\mathrm{antipodal}}(s_0)=q-\gamma$. At this fixed interior power, continuity gives $C_{\mathrm{antipodal},\delta}(s_0)\to q-\gamma$. Thus, for sufficiently small $\delta$, its minimum is strictly smaller than the fair minimum, proving the exponent inequality. All marginal and loss identities continue to follow from the actual blocks, since $\Phi_m(A_\delta)=A_\delta$. Finally the loss is continuous at zero (indeed it is $\operatorname{Tr}A_\delta(\log Q-\log B)$), and (1098.18) makes its limit positive. Here $\delta$ is fixed before taking the large-copy limit. $\square$

**Theorem 1098.7 (Boundary finite-risk extrema, prefactors, and finite-reference transfer).** Keep the source pole $A=|0\rangle\langle0|$ and the reference family of §1096.1. Fix $\beta>0$, $0\le m<1$ and any finite original law of mean $m$. Put $d^2=1+(1-m^2)\beta^2$ and $q=d^{-2}\in(0,1)$. The limiting return density as $\varepsilon\downarrow0$ has branch vector and scalar data

$$
w_{0,z}=\frac1d\begin{pmatrix}1\\\beta(1-m\bar z)\end{pmatrix},\qquad
a_0(z)=\frac{1+\beta^2|1-mz|^2}{d^2},\qquad
o_0(z)=q,\qquad \mathbb E a_0=1.
\tag{1098.20}
$$

For the normalized pair $\rho_\pi,Y_{0,\pi}$ every phase law has exponent $\log d^2$. At every finite $N$ the risk is minimized by the fair conjugate law and maximized by the antipodal law with weights $(1+m)/2$ at $1$ and $(1-m)/2$ at $-1$. More precisely,

$$
\frac{1-\sqrt{1-q^N}}2
\le R_{N,0}(\pi)\le R_{N,0}(\mathrm{antipodal}),
\qquad
\lim_{N\to\infty}\frac{R_{N,0}(\pi)}{q^N}
=\begin{cases}
1/4,&a_0=1\ \text{almost surely},\\
1/2,&a_0\ \text{is nonconstant}.
\end{cases}
\tag{1098.21}
$$

For the actual finite-reference return on these same original flags set

$$
b_\varepsilon=\sum_j\pi_j\|T_{\varepsilon,z_j}-T_{0,z_j}\|_1
=\|Y_{\varepsilon,\pi}-Y_{0,\pi}\|_1.
$$

Then the optimal equal-prior risks satisfy

$$
|R_{N,\varepsilon}(\pi)-R_{N,0}(\pi)|\le\frac{Nb_\varepsilon}{4}.
\tag{1098.22}
$$

Consequently the prefactor in (1098.21) transfers to moving faithful references $\varepsilon_N>0$ whenever $Nb_{\varepsilon_N}=o(q^N)$. The uniform estimate of §1097.3 gives $b_\varepsilon=O(\varepsilon)$ at fixed $\beta$, so $\varepsilon_N=o(q^N/N)$ suffices; for example $\varepsilon_N=q^{2N}/N$.

*Proof.* Formula (1098.20) is $K_{0,z}|0\rangle$ from Theorem 1096.1. Its mean squared norm is one, so it defines a return density on the original carrier. This is a limit of faithful-reference returns; the reference at zero need not support the source. The rank-two calculation of Theorem 1098.2 applies to this limiting pair. Its Chernoff trace is $q\mathbb E a_0^{-s}\ge q$ by Jensen for $s\ge0$, with equality at $s=0$, proving the common exponent.

For fixed $j=q^N$ let $F_j(t)=(1+t-\sqrt{(1+t)^2-4j})/4$. Here $a_0\ge q$, hence $t\ge j$, and $0<j<1$ makes the discriminant positive. Direct differentiation gives

$$
F_j''(t)=\frac{j}{((1+t)^2-4j)^{3/2}}>0.
$$

Since $\mathbb E t=1$, Jensen proves the lower bound and the fair law attains it. For the upper bound let $L_0=a_0(1)$ and $U_0=a_0(-1)$. If they coincide every law gives $a_0=1$. Otherwise, holding the other positive factors fixed makes $F_j(\prod_i a_i)$ convex in each $a_i\in[L_0,U_0]$. Its secant upper bound replaces that factor by the endpoint law of mean one. Apply this successively to the independent factors. The resulting endpoint weights are $(1+m)/2$ and $(1-m)/2$, so the antipodal law attains the upper bound.

For a nonconstant $a_0$, strict Jensen gives $\mathbb E\log a_0<0$. On an infinite independent flag sequence, $t_N\to0$ almost surely by the law of large numbers. Rationalization yields

$$
\frac{R_{N,0}(\pi)}{q^N}
=\mathbb E\frac1{1+t_N+\sqrt{(1+t_N)^2-4q^N}}\longrightarrow\frac12.
$$

The integrand is at most one, so bounded convergence applies. For a constant $a_0$ its mean forces $a_0=1$; substituting $t_N=1$ makes the same limit $1/4$. The strict inequality $q<1$ is used in both limits.

Finally, the source is unchanged, both returns have trace one, and the tensor telescoping bound gives $\|Y_{\varepsilon,\pi}^{\otimes N}-Y_{0,\pi}^{\otimes N}\|_1\le Nb_\varepsilon$. Helstrom's identity then gives (1098.22). Dividing by $q^N$ proves the stated transfer under its explicit scale condition. Thus (1098.21) describes boundary prefactors and their controlled transfer along moving finite references. $\square$

### Sources and scope for §1098

[H] C. W. Helstrom, *Quantum Detection and Estimation Theory*, Academic Press, 1976, binary minimum-error discrimination. The rank-two eigenvalue specialization, including unequal branch traces, is derived in Theorem 1098.2.

[QC] K. M. R. Audenaert, J. Calsamiglia, R. Muñoz-Tapia, E. Bagan, Ll. Masanes, A. Acín and F. Verstraete, *The Quantum Chernoff Bound*, [quant-ph/0610027v1](https://arxiv.org/abs/quant-ph/0610027v1). The finite-dimensional i.i.d. collective testing exponent is used in Theorem 1098.6. The converse attribution is also to M. Nussbaum and A. Szkoła, *The Chernoff lower bound for symmetric quantum hypothesis testing*, [quant-ph/0607216](https://arxiv.org/abs/quant-ph/0607216), as in §§1088–1089. Chernoff theory and Helstrom's identity are established results.

The scalar reduction, all-laws threshold, envelope, exact witness, faithful-source argument and boundary prefactors here develop the supplied `proof.txt` and `replay.py` dated 10 December 2026, using the physical definitions of §§1096–1097 at the pinned revision above. The audit independently recomputed the positive square roots, original block traces and tensor risks, and checked the endpoint powers and convex-envelope argument. The rational data (1098.17) agree with the supplied replay. These are ordinary mathematical proofs awaiting Lean validation. The scope is the stated rank-one controlled phase model, its specified faithful-source perturbation, and the displayed boundary transfer windows. The unrestricted ordinary Petz coefficient and the arbitrary-faithful-reference loss-normalized optimum left open in §1097 remain open.

## 追加锚（本行以下为增补区）

## 1099. Exact-loss critical collective testing with three common physical flags

Use natural logarithms and unhalved trace norms. The channel is always the actual partial trace $\operatorname{Tr}_E$. Copies are iid within each experiment; the one-copy experiment may depend on $N$. The finite-copy risk formula and extremizers are those of §1098; the arguments below establish the attained critical limits and their faithful, exactly loss-matched realization in the ordinary Petz chart of §§1096–1097.

**Common physical carrier.** Fix $\beta>0$. For $\epsilon>0$, $0<m<1$ and $0\leq\delta<1/2$, set

$$
C=1+\beta^2,\qquad S=C+\epsilon^2,\qquad d^2=1+\beta^2(1-m^2),
$$

$$
B_\epsilon=\frac1S\begin{pmatrix}\epsilon^2&\beta\epsilon\\ \beta\epsilon&C\end{pmatrix},\qquad
A_\delta=\operatorname{diag}(1-\delta,\delta),\qquad V_z=\operatorname{diag}(1,z),\qquad
Q_{\epsilon,m}=\Phi_m(B_\epsilon),
$$

where $\Phi_m$ fixes diagonal entries and multiplies off-diagonal entries by $m$. On the same three labelled flags, use the common positive weights and two phase assignments

$$
\pi(m)=\left(\frac12,\frac m2,\frac{1-m}2\right),\qquad
\begin{aligned}
\text{fair}:&\quad \bigl(m+i\sqrt{1-m^2},\ m-i\sqrt{1-m^2},\ m-i\sqrt{1-m^2}\bigr),\\
\text{antipodal}:&\quad (1,1,-1).
\end{aligned}
$$

Both weighted complex means equal $m$. For any finite unit-circle law $(\pi_j,z_j)$ of this mean, define the actual source and reference

$$
\rho_{\delta,\pi}=\bigoplus_j\pi_jV_{z_j}A_\delta V_{z_j}^*,\qquad
\sigma_{\epsilon,\pi}=\bigoplus_j\pi_jV_{z_j}B_\epsilon V_{z_j}^*.
$$

Their retained marginals are $A_\delta,Q_{\epsilon,m}$, respectively, and both environmental marginals are $\operatorname{diag}(\pi_j)$. Thus the two displayed assignments have the identical source $\operatorname{diag}(\pi(m))\otimes A_\delta$, identical original source/reference marginals, and the same reference spectrum $\{\pi_j\lambda_k(B_\epsilon)\}$. Their respective ordinary Petz returns are

$$
Y_{\epsilon,\delta,\pi}=\bigoplus_j\pi_jV_{z_j}T_{\epsilon,\delta,z_j}V_{z_j}^*,\qquad
T_{\epsilon,\delta,z}=K_{\epsilon,z}A_\delta K_{\epsilon,z}^*,\qquad
K_{\epsilon,z}=B_\epsilon^{1/2}V_z^*Q_{\epsilon,m}^{-1/2}.
$$

Each full return has trace one, but its branches are not separately normalized. In particular, its environmental and retained marginals are

$$
\operatorname{diag}\bigl(\pi_j\operatorname{Tr}T_{\epsilon,\delta,z_j}\bigr),\qquad
\sum_j\pi_jV_{z_j}T_{\epsilon,\delta,z_j}V_{z_j}^*,
$$

which need not coincide between assignments. The common **true entropy loss** is exactly

$$
\begin{aligned}
\Delta_{\epsilon,\delta}(m)
&=D(\rho_{\delta,\pi}\Vert\sigma_{\epsilon,\pi})-D(A_\delta\Vert Q_{\epsilon,m})\\
&=D(A_\delta\Vert B_\epsilon)-D(A_\delta\Vert Q_{\epsilon,m})\\
&=\operatorname{Tr}A_\delta(\log Q_{\epsilon,m}-\log B_\epsilon).
\end{aligned}
$$

For $N$ copies the loss is exactly $N\Delta_{\epsilon,\delta}(m)$ and the Petz return is $Y_{\epsilon,\delta,\pi}^{\otimes N}$.

*Proof.* The mean and the diagonal source give the original marginals. Block square roots give the Petz formula. Writing $H=Q_{\epsilon,m}^{-1/2}A_\delta Q_{\epsilon,m}^{-1/2}$,

$$
\sum_j\pi_j\operatorname{Tr}T_{\epsilon,\delta,z_j}
=\operatorname{Tr}\left[\left(\sum_j\pi_jV_{z_j}B_\epsilon V_{z_j}^*\right)H\right]
=\operatorname{Tr}(Q_{\epsilon,m}H)=1.
$$

Direct-sum relative entropy cancels the flag weights, including $\delta=0$ by supported entropy; tensor additivity and tensorization of the Petz map give the $N$-copy claims. Since $\det B_\epsilon=\epsilon^2/S^2$ and $\det Q_{\epsilon,m}=\epsilon^2d^2/S^2$, all original states, their marginals, and the returns are faithful when $\delta>0$. $\square$

**Boundary risk and finite-copy extremizers (§1098).** Put $A_0=|0\rangle\langle0|$ and

$$
K_{0,z}=\begin{pmatrix}1/d&0\\ \beta(1-m\bar z)/d&\bar z\end{pmatrix},\qquad
w_z=K_{0,z}|0\rangle,\qquad T_{0,z}=|w_z\rangle\langle w_z|,
$$

$$
q=d^{-2},\qquad a(z)=\|w_z\|^2=\frac{1+\beta^2|1-mz|^2}{d^2},\qquad
|\langle0,w_z\rangle|^2=q,\qquad \mathbb E_\pi a=1.
$$

This defines a density limit of finite-reference returns, not an inverse or unsupported entropy at singular $B_0$. For $N$ independent flags drawn from the **original** law $\pi$, write $t=\prod_{i=1}^N a(z_i)$ and $j=q^N$. By §1098 the optimal equal-prior error is

$$
\mathbb E_\pi R(t,j),\qquad
R(t,j)=\frac{1+t-\sqrt{(1+t)^2-4j}}4
=\frac{j}{1+t+\sqrt{(1+t)^2-4j}}.
$$

It is attained by reading the flag tuple and choosing source on the positive spectral subspace of $A_0^{\otimes N}-\bigotimes_iT_{0,z_i}$, restoring the conditional $V_z$ rotations. The source tuple mass is $\pi_{\mathrm{tuple}}$; the returned-state tuple mass is $\pi_{\mathrm{tuple}}t$. These are unnormalized branch comparisons.

At fixed $m,\beta,N$, the fair law minimizes and the antipodal law maximizes this error among finite iid phase laws of complex mean $m$. To recall the §1098 argument, the rank-two block trace norm gives $R$, and

$$
\partial_t^2R(t,j)=\frac{j}{((1+t)^2-4j)^{3/2}}>0,\qquad t\geq j,\quad 0<j<1.
$$

Jensen at $\mathbb Et=1$ gives $R(1,j)$, attained by fair phases with $a=1$. Successive secant bounds in each factor replace $a\in[a(1),a(-1)]$ by its mean-one endpoint law, precisely the antipodal masses $(1+m)/2,(1-m)/2$. The three labels above implement both extremizers on one environmental distribution.

**Attained fair and Poisson limits.** Fix $L>0$, and set $\lambda=L/(4\beta^2)$ and $J=e^{-L}$. If $m_N\in(0,1)$ satisfies $N(1-m_N)/2\to\lambda$, then the boundary optimal errors obey

$$
\begin{aligned}
R_{\mathrm{fair},N}&\longrightarrow F(L)=\frac{1-\sqrt{1-e^{-L}}}{2},\\
R_{\mathrm{anti},N}&\longrightarrow A(L,\beta)
=\mathbb E_{K\sim\operatorname{Poisson}(\lambda)}R\bigl(J(1+4\beta^2)^K,J\bigr),\\
A(L,\beta)&>F(L)>0.
\end{aligned}
$$

These are sharp limiting lower and upper bounds in this boundary chart at fixed $\beta$ and critical scale, and both are attained.

*Proof.* Put $r_N=(1-m_N)/2$, $d_N^2=1+4\beta^2r_N(1-r_N)$ and $J_N=d_N^{-2N}$. Then $N\log d_N^2\to L$ and $J_N\to J$. The fair product is $t=1$. For the antipodal law, the number $K_N$ of minus flags under the original weights is $\operatorname{Binomial}(N,r_N)$, and exactly

$$
t_N=J_N(1+4\beta^2r_N^2)^{N-K_N}
             (1+4\beta^2(1-r_N)^2)^{K_N}.
$$

Conditioned on $K_N=k$, this tends to $J(1+4\beta^2)^k$ for each fixed $k$. Binomial probabilities converge to Poisson probabilities. Since $0\leq R\leq1/2$, truncate at $k=M$ and pass to the limit in the finite sum; the omitted probability is at most $\mathbb EK_N/(M+1)$, uniformly for large $N$. Letting $M\to\infty$ proves the Poisson formula.

For $T=J(1+4\beta^2)^K$, the Poisson generating function gives $\mathbb ET=J\exp(4\lambda\beta^2)=1$. This nonconstant variable lies in $[J,\infty)$, where $R(\cdot,J)$ is strictly convex, including at $J$ since the denominator there is $(1-J)^3>0$. Strict Jensen gives $A(L,\beta)>R(1,J)=F(L)$. The finite-copy extremizers of §1098 bound every finite iid phase-law sequence of these means and give sharpness. $\square$

**Uniform regularization.** For fixed $\beta$, a constant $C_\beta$ gives, uniformly in $0\leq m\leq1$, $|z|=1$, $0\leq\delta\leq1/2$ and sufficiently small $\epsilon>0$,

$$
\begin{aligned}
\|K_{\epsilon,z}-K_{0,z}\|&\leq C_\beta\epsilon,\\
\|T_{\epsilon,\delta,z}-T_{0,z}\|_1&\leq C_\beta(\epsilon+\delta),\\
\left|\Delta_{\epsilon,\delta}(m)-(1-\delta)\log d^2\right|
&\leq C_\beta\epsilon^2(1+|\log\epsilon|).
\end{aligned}
$$

For any original phase law of mean $m$, its actual and boundary optimal $N$-copy errors therefore satisfy

$$
|R_{\epsilon,\delta,\pi,N}-R_{0,\pi,N}|\leq C_\beta N(\epsilon+\delta).
$$

The constants are independent of the number and weights of flags and remain uniform as $m\to1$.

*Proof.* Let $M_a=\begin{pmatrix}\epsilon^2&a\beta\epsilon\\a\beta\epsilon&C\end{pmatrix}$ and $c_\epsilon=\sqrt{(S+2\epsilon d)/(S+2\epsilon)}$. The positive $2\times2$ square-root formula gives

$$
K_{\epsilon,z}=c_\epsilon(M_1+\epsilon I)V_z^*(M_m+\epsilon dI)^{-1}.
$$

The inverse determinant is $\epsilon d(S+2\epsilon d)$. Cancelling $\epsilon$ in the numerator, with $\zeta=\bar z$, yields

$$
K_{\epsilon,z}=\frac{c_\epsilon}{d(S+2\epsilon d)}
\begin{pmatrix}
(1+\epsilon)(C+\epsilon d)-m\beta^2\epsilon\zeta
&\beta\epsilon((\epsilon+d)\zeta-m(1+\epsilon))\\
\beta(C+\epsilon d-m(C+\epsilon)\zeta)
&(C+\epsilon)(\epsilon+d)\zeta-m\beta^2\epsilon
\end{pmatrix}.
$$

At $\epsilon=0$ this is $K_{0,z}$. Its denominator is at least one, $1\leq d\leq\sqrt C$, and its coefficients and $\epsilon$ derivatives are bounded on $0\leq m\leq1$, $|z|=1$, $0\leq\epsilon\leq\epsilon_0$. This proves the first estimate and a uniform bound on $K_{\epsilon,z}$. Multiplication and $\|A_\delta-A_0\|_1=2\delta$ give the second. Direct-sum norms average with the original weights, so no flag-count constant occurs.

For the entropy estimate, the eigenvalues $\nu_\pm(a)$ of $M_a$ satisfy, uniformly for $0\leq a\leq1$,

$$
C\leq\nu_+(a)\leq C+\epsilon^2,\qquad
\nu_-(a)=\frac{\epsilon^2(C-a^2\beta^2)}{\nu_+(a)},
$$

$$
\log\frac{\nu_-(a)}S
=2\log\epsilon-2\log C+\log(C-a^2\beta^2)+O_\beta(\epsilon^2).
$$

The $00$ entry of the large-eigenvalue projector is

$$
\theta_a=\frac{\epsilon^2-\nu_-(a)}{\nu_+(a)-\nu_-(a)}=O_\beta(\epsilon^2),
$$

and its $11$ entry is $1-\theta_a$. Hence

$$
\begin{aligned}
(\log(M_a/S))_{00}
&=2\log\epsilon-2\log C+\log(C-a^2\beta^2)
 +O_\beta(\epsilon^2(1+|\log\epsilon|)),\\
(\log(M_a/S))_{11}&=O_\beta(\epsilon^2(1+|\log\epsilon|)).
\end{aligned}
$$

Subtract at $a=m$ and $a=1$: the divergent logarithm cancels, giving the asserted loss estimate with no hidden constant diverging at the critical mean.

Finally, the one-copy source and return errors relative to their own boundary pair are bounded by $2\delta$ and $C_\beta(\epsilon+\delta)$. All full states have trace one. Tensor telescoping and Helstrom's formula bound the risk change by one quarter of the sum of the $N$-copy trace-norm errors. Exact block Helstrom effects attain each actual optimum; boundary effects attain the limiting errors by the same comparison. $\square$

**Exactly prescribed loss with faithful inputs and returns.** For every $L,\beta>0$ and every sufficiently large $N$, the two three-flag experiments admit common positive $\epsilon_N,\delta_N$ and a single common mean $m_N$ such that

$$
N\Delta_{\epsilon_N,\delta_N}(m_N)=L\quad\text{exactly},\qquad
R_{\mathrm{fair},N}\to F(L),\qquad
R_{\mathrm{anti},N}\to A(L,\beta)>F(L).
$$

At each $N$ they have identical source, original source/reference retained and environmental marginals, reference spectrum and channel. Their returns are their own actual ordinary Petz returns.

*Proof.* For large $N$, fix the entire compact bracket $I_N=[m_{N,-},m_{N,+}]\subset(0,1)$, where

$$
m_{N,-}=\sqrt{1-\frac{e^{(L+1/N)/N}-1}{\beta^2}},\qquad
m_{N,+}=\sqrt{1-\frac{e^{(L-1/N)/N}-1}{\beta^2}}.
$$

The boundary total losses at its endpoints are $L+1/N$ and $L-1/N$. Choose $\epsilon_N=\delta_N=N^{-3}$ for both assignments and every $m\in I_N$. Uniform regularization gives

$$
\begin{aligned}
\sup_{m\in I_N}\left|N\Delta_{\epsilon_N,\delta_N}(m)-N\log d(m)^2\right|
&\leq N\delta_N\log(1+\beta^2)
+C_\beta N\epsilon_N^2(1+|\log\epsilon_N|)\\
&=O_\beta(N^{-2})<\frac1{2N}.
\end{aligned}
$$

At fixed positive regularizations the loss is continuous in $m$, so its endpoint values straddle $L$. The intermediate value theorem supplies one $m_N\in I_N$ with exact total loss $L$. Evaluate both assignments and their common weights $\pi(m_N)$ at this same solved mean.

Uniformly on the bracket, for $r=(1-m)/2$,

$$
Nr=\frac{N(e^{(L+\eta_N)/N}-1)}{2\beta^2(1+m)}\longrightarrow\frac{L}{4\beta^2},\qquad |\eta_N|\leq1/N.
$$

Thus the critical-limit hypothesis holds. The risk regularization error is $O_\beta(N^{-2})$, transferring both attained limits unchanged. This matches the true losses exactly before taking limits, without separately tuning the two assignments. $\square$

The sharp bounds also transfer to arbitrary phase-law sequences on this same uniform regularization window. They are not claimed for arbitrary faithful references satisfying $N\Delta=L$ without a return-approximation hypothesis.

**Minimal common flag count.** Within this diagonal-source phase chart, fix a faithful qubit reference $B$, $A_\delta$, $\operatorname{Tr}_E$, real mean $0<m<1$, and the same ordered positive weights for both assignments. Two common flags cannot yield different source-versus-own-return Helstrom risks at any $N$; three suffice above. This concerns common classical labels per copy, not arbitrary environments or sources.

*Proof.* A diagonal retained unitary makes $B$ real, preserves $A_\delta$ and commutes with all $V_z$. For weights $w,1-w$, the unit-phase and mean constraints imply

$$
2wm\operatorname{Re}z_1=m^2+2w-1,\qquad
2(1-w)m\operatorname{Re}z_2=m^2+1-2w.
$$

The weighted imaginary parts sum to zero. Thus two feasible labelled pairs are identical or simultaneous conjugates, including real degeneracies. Since $B,Q,A_\delta$ are real in this gauge, conjugation conjugates the actual source and return. It preserves their difference's trace norm at every tensor power (and all Chernoff overlaps), so risks coincide.

At $m=0$, two positive weights must be equal with antipodal phases. More generally, $Q$ and $H=Q^{-1/2}A_\delta Q^{-1/2}$ are then diagonal; after undoing conditional $V_z$, the return block is $B^{1/2}HB^{1/2}$, independent of $z$. At $m=1$ all positive-weight phases equal $1$, and one flag cannot realize an interior mean. The faithful three-label construction has strictly separated limits, hence strictly separated finite-$N$ risks for every sufficiently large $N$. Each law has only two distinct phases; three labels realize their different mass partitions on the same environmental distribution. $\square$

**Exact finite witness.** The same three-label refinement works at $\epsilon=3$, $\beta=5/3$, $m=3/5$, with weights $(1/2,3/10,1/5)$ and

$$
B=\frac1{115}\begin{pmatrix}81&45\\45&34\end{pmatrix},\qquad
Q=\frac1{115}\begin{pmatrix}81&27\\27&34\end{pmatrix}.
$$

For $A_0$ and $w_z=B^{1/2}V_z^*Q^{-1/2}|0\rangle$, let $a=\|w_z\|^2$ and $o=|\langle0,w_z\rangle|^2$. Direct arithmetic gives

$$
a(1)=\frac{4177}{5125},\quad a(-1)=\frac{8917}{5125},\qquad
o(1)=\frac{660969}{866125},\quad o(-1)=\frac{1172889}{866125},
$$

$$
o=r_*a+b_*,\qquad r_*=\frac{108}{169},\quad b_*=\frac{209853}{866125},\qquad
\mathbb Ea=1,\quad\mathbb Eo=\frac{763353}{866125}.
$$

Here $a,o$ are affine in $\operatorname{Re}z$, so the displayed affine relation holds for every phase. The one-copy block risk is $R(a,o)$, and

$$
\frac{d^2}{da^2}R(a,r_*a+b_*)
=\frac{b_*-r_*(1-r_*)}{((1+a)^2-4(r_*a+b_*))^{3/2}}>0,\qquad
b_*-r_*(1-r_*)=\frac{1701657}{146375125}>0.
$$

The fair law has $a=1$; the antipodal mean-one $a$-law is nonconstant. Strict Jensen gives a strict one-copy risk gap. By continuity it persists for sufficiently small common $\delta>0$, making the source and return faithful as well as the reference. Ten equiprobable flags are unnecessary unless a uniform environmental distribution is desired.

For example, $L=4$, $\beta=1$ gives the exact limiting values

$$
F(4)=\frac{1-\sqrt{1-e^{-4}}}{2},\qquad
A(4,1)=e^{-1}\sum_{k=0}^{\infty}\frac{R(e^{-4}5^k,e^{-4})}{k!}>F(4).
$$

The untuned boundary choice $r_N=1/N$, $m_N=1-2/N$ has $d_N^2=1+4/N-4/N^2$ and total loss tending to four. The bracket construction instead gives faithful experiments with total loss exactly four and the same limits. Thus even with minimal common flag count and all the original marginal and reference-spectrum constraints, exactly equal total losses do not determine the attained critical collective error.

## 追加锚（本行以下为增补区）


## 1100. Ordinary Petz recovery from averaged square-root commutation alone

**Theorem 1100.1 (Square-root commutation on the faithful normalized reference chart).** Let $R,E$ be finite-dimensional retained and environmental spaces. Let $B>0$ be a density with its actual marginals

$$
Q=\operatorname{Tr}_E B,\qquad \tau=\operatorname{Tr}_R B,
$$

and suppose $[B,I_R\otimes\tau]=0$. Both marginals are faithful. Define

$$
T=B(I_R\otimes\tau^{-1})>0,\qquad
\mathbb E_\tau(H)=\operatorname{Tr}_E[(I_R\otimes\sqrt\tau)H(I_R\otimes\sqrt\tau)],
\qquad J=\mathbb E_\tau(\sqrt T).
\tag{1100.1}
$$

Assume only $[J,Q]=0$. For every retained density $P\ge0$, set $A=P\otimes\tau$ and use the whole ordinary Petz return for the actual channel $\mathcal N=\operatorname{Tr}_E$:

$$
Y=\mathcal R_{B,\mathcal N}(P)
=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,
\qquad \Delta=D(A\Vert B)-D(P\Vert Q).
\tag{1100.2}
$$

Then $Y$ is a density and, for every integer $N\ge1$,

$$
\boxed{F(A,Y)\ge e^{-\Delta/2},\qquad
\frac12\|A^{\otimes N}-Y^{\otimes N}\|_1\le\sqrt{1-e^{-N\Delta}}.}
\tag{1100.3}
$$

Here $F$ is root fidelity, logarithms are natural, and trace norms are unhalved. In particular,

$$
\|A-Y\|_1^2\le4(1-e^{-\Delta})\le4\Delta.
\tag{1100.4}
$$

No commutation of $P$ with $Q,J$, or $\mathbb E_\tau(\log T)$ is assumed; nor is commutation of $\mathbb E_\tau(\log T)$ with $Q$ required.

*Proof.* Environmental commutation makes $T$ positive and commuting with $I_R\otimes\tau$. The actual marginal identities imply

$$
\operatorname{Tr}_R T=I_E,\qquad \mathbb E_\tau(T)=Q,
\qquad \mathbb E_\tau(I_{R\otimes E})=I_R.
\tag{1100.5}
$$

The weighted partial trace is unital and completely positive. The physical source has retained and environmental marginals $P,\tau$, and the physical reference has marginals $Q,\tau$. The return is normalized by the actual retained reference:

$$
\operatorname{Tr}Y
=\operatorname{Tr}\!\left(PQ^{-1/2}(\operatorname{Tr}_E B)Q^{-1/2}\right)=1.
$$

Its marginals are the actual operators $\operatorname{Tr}_E Y$ and $\operatorname{Tr}_R Y$ obtained from (1100.2); neither is replaced or prescribed to equal the corresponding source marginal. In particular no conditional return is divided by its trace.

Take Hilbert–Schmidt amplitudes

$$
U=\sqrt P\otimes\sqrt\tau,\qquad
V=\sqrt B\,(Q^{-1/2}\sqrt P\otimes I_E).
$$

They have norm one and satisfy $UU^*=A$, $VV^*=Y$. Since $\sqrt B=\sqrt T(I_R\otimes\sqrt\tau)$, their overlap is

$$
f=\operatorname{Tr}(U^*V)=\operatorname{Tr}(PJQ^{-1/2})
=\operatorname{Tr}(PX),\qquad X=JQ^{-1/2}>0.
\tag{1100.6}
$$

The last positivity uses $[J,Q]=0$ and faithfulness; hence $0<f\le1$. Operator Jensen for the logarithm gives

$$
2\log J\ge2\mathbb E_\tau(\log\sqrt T)=\mathbb E_\tau(\log T),
\qquad
2\log X=2\log J-\log Q\ge\mathbb E_\tau(\log T)-\log Q.
\tag{1100.7}
$$

There is no logarithm of a noncommuting product in this step. On the other hand, environmental commutation gives $\log B=\log T+I_R\otimes\log\tau$. Cancelling the supported source entropy and the environmental entropy exactly yields

$$
\Delta=\operatorname{Tr}P[\log Q-\mathbb E_\tau(\log T)]\ge0.
\tag{1100.8}
$$

This is valid even for singular $P$, with $0\log0=0$; $B,Q,\tau$ remain faithful, so every loss is finite. The final nonnegativity is data processing. The spectral projections of $X$ define a probability measure with weights $\operatorname{Tr}(P\Pi_x)$. Scalar Jensen and (1100.7) therefore imply

$$
\log f\ge\operatorname{Tr}(P\log X)\ge-\Delta/2.
\tag{1100.9}
$$

For the vectorization convention $|H\rangle\!\rangle=\sum_{a,b}H_{ab}|a\rangle|\bar b\rangle$, tracing the conjugate register gives $HH^*$. Thus the vectorizations of $U,V$ are unit purifications of the whole states $A,Y$ with overlap $f$. Uhlmann's characterization gives $F(A,Y)\ge f$. Their $N$th tensor powers have overlap $f^N$, and their pure-state difference has trace norm $2\sqrt{1-f^{2N}}$. Partial-trace contractivity proves (1100.3), and $1-e^{-\Delta}\le\Delta$ proves (1100.4). $\square$

**Proposition 1100.2 (An exact physical six-value separation).** There is a faithful reference on a retained qubit and three classical environmental flags satisfying Theorem 1100.1, with nontracial $Q$ and exactly six distinct eigenvalues of $T$, for which

$$
[J,Q]=0,\qquad [\mathbb E_\tau(\log T),Q]\ne0.
\tag{1100.10}
$$

*Proof.* Let $X,Z$ be the retained Pauli matrices and put

$$
c=\frac35,\quad t=\frac45,\quad (\eta_1,\eta_2,\eta_3)=(1,-1,1),\qquad
S_i=u_iI+s_i(cZ+\eta_i tX),
$$

$$
(u_1,s_1)=\left(\frac7{10},\frac1{10}\right),\quad
(u_2,s_2)=\left(\frac{17}{26},\frac7{26}\right),\quad
(u_3,s_3)=\left(\frac{31}{50},\frac{17}{50}\right).
\tag{1100.11}
$$

Since $c^2+t^2=1$, the eigenvalue pairs of $S_i$ are

$$
\left(\frac45,\frac35\right),\qquad
\left(\frac{12}{13},\frac5{13}\right),\qquad
\left(\frac{24}{25},\frac7{25}\right).
$$

They are strictly positive, and the squared entries of each pair sum to one. Hence $B_i=S_i^2$ are faithful conditional densities with rational matrix entries. Define the positive rational numbers

$$
q_1=u_2-u_3=\frac{11}{325},\quad
q_2=u_1-u_3=\frac2{25},\quad
q_3=u_1-u_2=\frac3{65},\qquad
p_i=\frac{q_i/s_i}{\sum_jq_j/s_j}.
$$

Their explicit values are

$$
(p_1,p_2,p_3)=\frac1{14916}(6545,5746,2625)
=\left(\frac{595}{1356},\frac{2873}{7458},\frac{875}{4972}\right).
\tag{1100.12}
$$

On $R\otimes E$, using the original three flag projectors, take

$$
B=\sum_{i=1}^3p_iB_i\otimes|i\rangle\langle i|,\qquad
\tau=\sum_{i=1}^3p_i|i\rangle\langle i|,\qquad
T=\sum_{i=1}^3B_i\otimes|i\rangle\langle i|.
\tag{1100.13}
$$

Thus $B>0$, $[B,I\otimes\tau]=0$, $\operatorname{Tr}_R B=\tau$, $\operatorname{Tr}_E B=Q=\sum_i p_iB_i$, and $\operatorname{Tr}_R T=I_E$. The six distinct positive eigenvalues of the normalized $T$ are exactly

$$
\frac{16}{25},\ \frac9{25},\ \frac{144}{169},\ \frac{25}{169},\ \frac{576}{625},\ \frac{49}{625}.
\tag{1100.14}
$$

These are normalized-reference eigenvalues; the physical joint reference has eigenvalues $p_i(u_i\pm s_i)^2$.

The definitions of the $q_i$ give

$$
\sum_i p_i\eta_i s_i=0,\qquad
\sum_i p_i\eta_i u_i s_i=0.
$$

Consequently the $X$ coefficients in $J=\sum_i p_iS_i$ and $Q=\sum_i p_iS_i^2$ vanish. Their exact remaining coefficients are

$$
J=\frac{151}{226}I+\frac{1547}{12430}Z,\qquad
Q=\frac12 I+\frac{2023}{12430}Z.
\tag{1100.15}
$$

In particular $Q$ is nontracial and $[J,Q]=0$. For a positive $S_i$ as above, the Pauli coefficient of $\log(S_i^2)$ in direction $cZ+\eta_i tX$ is $\log((u_i+s_i)/(u_i-s_i))$. The $X$ coefficient $h_X$ of $H=\mathbb E_\tau(\log T)$ is therefore

$$
h_X=\frac{4}{5\cdot14916}
\left[6545\log\frac43-5746\log\frac{12}{5}+2625\log\frac{24}{7}\right]\ne0.
\tag{1100.16}
$$

Indeed, if the bracket vanished, exponentiation would give the rational identity

$$
\left(\frac43\right)^{6545}
\left(\frac{12}{5}\right)^{-5746}
\left(\frac{24}{7}\right)^{2625}=1.
$$

The $7$-adic valuation of the left side is $-2625$, whereas that of the right side is zero. This proves nonvanishing exactly. Since $H$ has only $I,X,Z$ components and the $Z$ coefficient of $Q$ is nonzero, $[H,Q]=h_X(2023/12430)[X,Z]\ne0$.

For every retained density $P$, the actual source is $P\otimes\tau$ with marginals $P,\tau$, while the reference keeps the marginals $Q,\tau$ in (1100.13). The full returned blocks are

$$
Y=\sum_i p_i S_iQ^{-1/2}PQ^{-1/2}S_i\otimes|i\rangle\langle i|.
\tag{1100.17}
$$

In particular its retained marginal is $\sum_i p_iS_iQ^{-1/2}PQ^{-1/2}S_i$ and its environmental marginal has entries $p_i\operatorname{Tr}(PQ^{-1/2}B_iQ^{-1/2})$. These are the actual return marginals, and their total trace is one. No marginal correction or conditional normalization is used. $\square$

The parent comparison is exact at shared Theory revision `5dda60f4b1f048bcf32158c1260d9bce641bd496`. In XVI Theorem 992.1 the square-root average is $\operatorname{Tr}_E(\sqrt B(I\otimes\sqrt\tau))$, which equals $J$ in (1100.1). On the present faithful chart its kernel average is zero and its averaged logarithm is

$$
L_B=\operatorname{Tr}_E[(\log B)(I\otimes\tau)]
=\mathbb E_\tau(\log T)+\operatorname{Tr}(\tau\log\tau)I.
\tag{1100.18}
$$

Thus the parent requires both $[J,Q]=0$ and $[\mathbb E_\tau(\log T),Q]=0$ here. Theorem 1100.1 drops the second requirement, and Proposition 1100.2 proves that the weakening is strict on this same normalized faithful physical chart. This comparison does not extend the present theorem to the parent's singular-reference domain or to references failing environmental commutation.

**Corollary 1100.3 (Inherited phase bounds, exact positive loss, and faithful sources).** For a finite law $\pi_j>0$, unitaries $U_j$ on a finite retained space, a density $P$ fixed by every $U_j$, and a faithful density $C$, put

$$
\Phi(H)=\sum_j\pi_jU_jHU_j^*,\qquad
B=\sum_j\pi_jU_jCU_j^*\otimes|j\rangle\langle j|,\qquad
\tau=\operatorname{diag}(\pi_j).
\tag{1100.19}
$$

If $[\Phi(\sqrt C),\Phi(C)]=0$, Theorem 1100.1 applies with $Q=\Phi(C)$ and $J=\Phi(\sqrt C)$. Its bound in particular holds for every faithful qubit $C$, diagonal $P$, and phase ensemble $U_j=\operatorname{diag}(1,z_j)$, $|z_j|=1$. This two-value conclusion is inherited from XVI Corollary 992.2, not a new qubit bound.

For every $L>0$, even within two fair phase flags $z=1,-1$ with faithful diagonal qubit sources and faithful references, the exact-loss supremum is

$$
\boxed{\sup_{\Delta=L}\|P\otimes\tau-Y\|_1^2=4(1-e^{-L}).}
\tag{1100.20}
$$

The same value is the supremum in the full class of Theorem 1100.1. Consequently the sharp linear coefficient is four, also with faithful diagonal qubit sources. The prescribed positive limiting-loss construction and linear sharpness are already in XVI Proposition 992.4. The adaptation here prescribes the loss exactly at every finite experiment and retains faithful sources.

*Proof.* The normalized reference in (1100.19) has blocks $U_jCU_j^*$ and the asserted averages and actual marginals follow directly. For two spectral values $\lambda,\mu>0$,

$$
\sqrt C=\frac{C+\sqrt{\lambda\mu}\,I}{\sqrt\lambda+\sqrt\mu}.
$$

Thus $J$ is affine in $Q$. Equivalently all normalized spectral projection averages commute with $Q$, as in XVI Corollary 992.2; the scalar case is immediate. Source invariance gives the useful identity

$$
\Delta=\operatorname{Tr}P[\log Q-\Phi(\log C)]
=\operatorname{Tr}P(\log Q-\log C).
\tag{1100.21}
$$

For the exact-loss adaptation use the faithful conditional references of XIX §1096,

$$
C_{\varepsilon,\beta}=\frac1S
\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix},\qquad
S=1+\beta^2+\varepsilon^2,\quad \varepsilon>0,\quad \beta\ge0,
\tag{1100.22}
$$

with $U_+=I$, $U_-=Z$, $\pi_+=\pi_-=1/2$. Then $\det C=\varepsilon^2/S^2>0$, $\tau=I_E/2$, and the actual retained reference is $Q=\operatorname{diag}(\varepsilon^2,1+\beta^2)/S$. Initially take $P_0=|0\rangle\langle0|$. The positive square-root formula yields

$$
\sqrt C=\frac1{\sqrt{S(S+2\varepsilon)}}
\begin{pmatrix}\varepsilon^2+\varepsilon&\beta\varepsilon\\\beta\varepsilon&1+\beta^2+\varepsilon\end{pmatrix}.
$$

Writing $W_\pm=U_\pm\sqrt C\,U_\pm^*Q^{-1/2}$, the actual returned blocks are $\frac12W_\pm P_0W_\pm^*$. Their vectors are $U_\pm w$, where

$$
w=\frac{(1+\varepsilon,\beta)^{\mathsf T}}{\sqrt{(1+\varepsilon)^2+\beta^2}},\qquad \|w\|=1.
$$

Their masses are exactly one half as a consequence of this calculation. Trace-norm additivity and the pure-state formula give

$$
e_{\varepsilon,0}(\beta)^2:=\|P_0\otimes\tau-Y_0\|_1^2
=\frac{4\beta^2}{(1+\varepsilon)^2+\beta^2},\qquad
\Delta_{\varepsilon,0}(\beta)=\log(\varepsilon^2/S)-(\log C_{\varepsilon,\beta})_{00}.
\tag{1100.23}
$$

For completeness the required limit holds uniformly on bounded $\beta$ intervals. If $\lambda_-\le\lambda_+$ are the eigenvalues of $C$, then $\lambda_+\to1$, $\lambda_-=\varepsilon^2/(S^2\lambda_+)$, and the $00$ weight $a=(C_{00}-\lambda_-)/(\lambda_+-\lambda_-)$ of the larger spectral projection is $O(\varepsilon^2)$. The spectral gap is uniformly bounded below for sufficiently small $\varepsilon$. Hence

$$
\begin{aligned}
\Delta_{\varepsilon,0}(\beta)
&=\log S+\log\lambda_+-a\log(\lambda_+/\lambda_-)\\
&\longrightarrow\log(1+\beta^2),
\end{aligned}
\tag{1100.24}
$$

with the last term $O(\varepsilon^2(1+|\log\varepsilon|))$. This is the mean-zero limit of XIX §§1096 and 1098; prescribed limiting-loss sharpness itself is already XVI Proposition 992.4.

Fix $L>0$, set $\beta_*=(e^L-1)^{1/2}$, and choose positive brackets $\beta_n^-<\beta_*<\beta_n^+$ with both endpoints tending to $\beta_*$. Choose $0<\varepsilon_n<1/n$ sufficiently small that

$$
\Delta_{\varepsilon_n,0}(\beta_n^-)<L<\Delta_{\varepsilon_n,0}(\beta_n^+).
\tag{1100.25}
$$

For each such fixed faithful reference parameter, continuity in $\beta$ and the intermediate value theorem already give loss exactly $L$. To obtain faithful sources at the same exact loss, put $P_\delta=\operatorname{diag}(1-\delta,\delta)$. Formula (1100.21) makes the loss affine in $\delta$. Choose $0<\delta_n<\min(1/n,1/2)$ small enough to preserve both strict endpoint inequalities in (1100.25). Continuity then supplies $\widetilde\beta_n\in(\beta_n^-,\beta_n^+)$ with

$$
\Delta_{\varepsilon_n,\delta_n}(\widetilde\beta_n)=L
\quad\text{exactly}.
\tag{1100.26}
$$

The ordinary Petz map for each fixed $B,Q$ is completely positive and trace preserving, since $\operatorname{Tr}_E B=Q$. Apply its trace-norm contraction to $P_\delta-P_0$, keeping that same reference in both terms. Together with $\|(P_\delta-P_0)\otimes\tau\|_1=2\delta$, this gives the uniform estimate

$$
\|Y_\delta-Y_0\|_1\le2\delta,\qquad
|e_{\varepsilon,\delta}(\beta)-e_{\varepsilon,0}(\beta)|\le4\delta.
\tag{1100.27}
$$

As $\widetilde\beta_n\to\beta_*$, (1100.23) and (1100.27) prove convergence of the squared residual to $4(1-e^{-L})$. Every finite member has faithful source, joint reference, retained reference and return: the conditional $W_\pm$ are invertible and $P_{\delta_n}>0$. Throughout, the original source/reference marginals are respectively $(P_{\delta_n},I_E/2)$ and $(Q,I_E/2)$. The return remains the whole expression (1100.2). In this particular fair-phase diagonal-source family its environmental marginal is also $I_E/2$, because $\operatorname{Tr}(P_\delta Q^{-1/2}U_\pm C U_\pm^*Q^{-1/2})=1$; its retained marginal is the actual $\frac12\sum_\pm W_\pm P_\delta W_\pm^*$.

Theorem 1100.1 supplies the matching upper bound. Finally let $L_k\downarrow0$ and for each $k$ choose a faithful exact-loss member whose squared residual divided by $L_k$ is within $1/k$ of $4(1-e^{-L_k})/L_k$. This proves the sharp linear coefficient four without an uncontrolled exchange of limits. $\square$

The new general assertion is the removal of averaged-log commutation on the normalized faithful environmental-commutation chart, with the exact six-value physical separation above. The two-value/qubit bound and prescribed limiting-loss sharpness retain their attribution to XVI §§992.2 and 992.4. Exact-loss tuning and faithful-source regularization reuse the continuity mechanism of XIX §1099. No assertion is made for noncommuting $J,Q$, and neither this chart nor its sharp coefficient four settles the unrestricted ordinary-Petz coefficient-six question for arbitrary environments and nonfixed coherent sources.

**Corollary 1100.4 (Singular normalized references of finite loss).** The bounds of Theorem 1100.1 also hold for a positive semidefinite reference $B$, with faithful actual marginals $Q,\tau$ and finite loss. The same condition $[J,Q]=0$ suffices.

*Proof.* Since $B$ commutes with the faithful environmental marginal, $T=B(I_R\otimes\tau^{-1})$ has the same kernel as $B$. The inequality $\sqrt T\ge T/\sqrt{\|T\|}$ gives $J\ge Q/\sqrt{\|T\|}>0$. Finite loss implies $\operatorname{Tr}[P\,\mathbb E_\tau(\Pi_{\ker T})]=0$, and the supported entropy cancellation gives $\Delta=\operatorname{Tr}[P(\log Q-\mathbb E_\tau(\log_+T))]$, with $\log_+T$ zero on the kernel. Operator Jensen applied to $\sqrt T+\eta I$, with $\eta>0$, gives

$$
\operatorname{Tr}[P\log(J+\eta I)]
\ge \operatorname{Tr}[P\,\mathbb E_\tau(\log(\sqrt T+\eta I))].
$$

The left side converges to $\operatorname{Tr}(P\log J)$. The kernel weight on the right is zero and the positive spectrum is finite, so the right side converges to $\tfrac12\operatorname{Tr}[P\,\mathbb E_\tau(\log_+T)]$. This trace inequality and $[J,Q]=0$ give $\operatorname{Tr}[P\log(JQ^{-1/2})]\ge-\Delta/2$. The amplitudes, scalar Jensen, and tensor-power calculation in Theorem 1100.1 now give the bounds. $\square$

## 追加锚（本行以下为增补区）


## 1101. Sharp diagonal-source finite-reference phase slice

**本批导航。** 本批在 Theory XIX §1100（commit `ccf08d36fd17c3e91da2ab34443f9536b2920239`）之上增补：§1101 gives the exact mixed-source bound and its source-dependent sharp coefficient; §1102 gives the finite-phase optimizer and a faithful optimizer transition. The exponential estimate is inherited from XVI §992.2 through XIX §1100. The determinant-sign and circle-roof antecedents are the finite-reference constructions of XIX §1097. The present batch keeps the controlled-phase, diagonal-source, finite-reference quantifiers and the whole physical ordinary Petz return.

**定理 1101.1（混合源的精确有限参考界）。** Fix

$$
A=\operatorname{diag}(p,1-p),\quad 0<p<1,
$$

$$
B=B_{\varepsilon}=\frac1S\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix},\quad
S=1+\beta^2+\varepsilon^2,
$$

with $\beta\ge0$, $\varepsilon>0$, and let $\pi_j>0$, $\sum_j\pi_j=1$, $|z_j|=1$, $\sum_j\pi_jz_j=m$ for $0\le m<1$. Put $V_z=\operatorname{diag}(1,z)$, $Q=\sum_j\pi_jV_{z_j}BV_{z_j}^*$ and

$$
\rho=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,\qquad
Y=\bigoplus_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*,
$$

$$
T_z=B^{1/2}V_z^*Q^{-1/2}AQ^{-1/2}V_zB^{1/2}.
$$

Thus $Y$ is the whole ordinary Petz return for the actual partial trace, with no branch renormalization. Define the unhalved residual and actual loss by

$$
e=\|\rho-Y\|_1=\sum_j\pi_j\|A-T_{z_j}\|_1,
\qquad
\Delta=D(A\Vert B)-D(A\Vert Q)=\operatorname{Tr}A(\log Q-\log B).
$$

Then $\operatorname{Tr}Y=1$, every displayed state and returned block is faithful, and

$$
\boxed{e^2\le4\bigl(1-e^{-\Delta}\bigr)\le4\Delta},
\qquad
\boxed{e^2\le4\max(p,1-p)\,\Delta}.
$$

In particular, the exactly mixed source $p=1/2$ has the coefficient-two bound $e^2\le2\Delta$ at every finite reference and every admissible finite phase law.

For each fixed $0<p<1$ and each fixed $0\le m<1$, the coefficient $4\max(p,1-p)$ is sharp when the finite physical parameters and the finite phase law vary.

**证明。** Let $\Phi(X)=\sum_j\pi_jV_{z_j}XV_{z_j}^*$. Since $A$ is diagonal, $\Phi(A)=A$ and $Q=\Phi(B)$. If $b_-<b_+$ are the eigenvalues of $B$ and $E$ is the upper spectral projection, write $B=b_-I+(b_+-b_-)E$ and $H=\Phi(E)$. Then $0\le H\le I$ and

$$
Q=b_-I+(b_+-b_-)H,
\qquad
\Phi(f(B))=f(b_-)(I-H)+f(b_+)H.
$$

Consequently $\Phi(\sqrt B)$ and $\Phi(\log B)$ are spectral functions of the actual $Q$. If $Q=\sum_kq_kF_k$, set $\alpha_k=\operatorname{Tr}(AF_k)$ and $\theta_k=(q_k-b_-)/(b_+-b_-)$. Choosing $k$ with probability $\alpha_k$ and then $b_+$ with probability $\theta_k$ gives a genuine scalar law for $W=\sqrt{b/q_k}$ satisfying

$$
\mathbb EW^2=1,
\qquad
\mathbb E\log W=-\Delta/2,
\qquad
f:=\mathbb EW=\operatorname{Tr}A\,\Phi(\sqrt B)Q^{-1/2}.
$$

The first equality uses the actual phase average; the logarithmic equality uses $V_z^*AV_z=A$. Scalar Jensen and Cauchy--Schwarz give $e^{-\Delta/2}\le f\le1$.

Take Hilbert--Schmidt amplitudes

$$
X=\bigoplus_j\sqrt{\pi_j}\sqrt A,qquad
Z=\bigoplus_j\sqrt{\pi_j}\,V_{z_j}\sqrt B,V_{z_j}^*Q^{-1/2}\sqrt A.
$$

Then $XX^*=\rho$, $ZZ^*=Y$, both Hilbert--Schmidt norms are one, and $\operatorname{Tr}X^*Z=f$. Vectorization gives purifications with overlap $f$; partial-trace contractivity yields $e^2\le4(1-f^2)\le4(1-e^{-\Delta})$. This is the exponential bound inherited from XVI §992.2 and XIX §1100, applied to the actual return and actual loss.

For the source-dependent coefficient assume $p\ge1/2$ and write $A=t|0\rangle\langle0|+(1-t)I/2$, $t=2p-1$. At fixed $B,m$ and fixed original law, $e(A)$ is convex and $\Delta(A)$ is linear. The pole bound from the preceding argument and the exact mixed-source calculation

$$
e(I/2)^2\le2\Delta(I/2)
$$

give, with the two nonnegative losses $D_0,D_{1/2}$,

$$
e(A)\le t\sqrt{4D_0}+(1-t)\sqrt{2D_{1/2}}
\le\sqrt{\bigl(4t+2(1-t)\bigr)\Delta(A)}=\sqrt{4p\,\Delta(A)}.
$$

For $p\le1/2$ use $|1\rangle\langle1|$ and obtain $4(1-p)$. The mixed-source estimate follows because $\det T_z=1/(4d^2)$, where $d=\sqrt{1+(1-m^2)\beta^2}$, and $\det(I/2-T_z)\le0$; hence

$$
\|I/2-T_z\|_1=\sqrt{(\operatorname{Tr}T_z)^2-d^{-2}}.
$$

The trace is affine in $\operatorname{Re}z$, has mean one, and the square-root function is concave, so $e(I/2)^2\le1-d^{-2}\le\log d^2=2\Delta(I/2)$. The determinant sign is the two-dimensional antecedent developed in XIX §1097; no normalized branch or altered marginal is introduced here.

For sharpness at fixed $p,m$, when $p\ge1/2$ use the fair law, let $\beta\to0^+$ and $\varepsilon=\beta^3$. The finite-reference boundary formulas of XIX §§1096--1099 give

$$
e=2p\beta\sqrt{1-m^2}/d+O(\beta^3),
\qquad
\Delta=p\log d^2+O(\beta^6(1+|\log\beta|)),
$$

so $e^2/\Delta\to4p$. For $p\le1/2$, conjugate by $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and take $\varepsilon=(1+\beta^2)/\beta^3$, giving the limit $4(1-p)$. At $p=1/2$ the mixed-source formula gives the sharp limit two. Every member with $\beta,\varepsilon>0$ remains faithful.

**命题 1101.2（实际物理返回的量纲与边界）。** In the preceding theorem the original retained marginal is $A$, the reference retained marginal is the actual $Q$, and the environmental marginal of both original and reference is $\operatorname{diag}(\pi_j)$. The return has actual block traces $\operatorname{Tr}T_{z_j}$, which need not equal one; its environmental marginal is therefore generally changed. The identity $\operatorname{Tr}Y=\operatorname{Tr}(AQ^{-1/2}QQ^{-1/2})=1$ is the only normalization used.

The theorem concerns diagonal sources and the controlled-phase family for every finite positive reference parameter and every finite phase law with the stated mean. It does not assert the unrestricted coefficient for nondiagonal sources, coherent source rotations, or arbitrary environments.

## 1102. Exact finite-phase optimizer and faithful transition

**定理 1102.1（有限相位优化器）。** Write $U=\sqrt B=\begin{pmatrix}a&b\\b&g\end{pmatrix}$ and $L=Q^{-1/2}AQ^{-1/2}=\begin{pmatrix}l&k\\k&n\end{pmatrix}$. For $z=x+iy$, $x^2+y^2=1$, put

$$
r_0=2p-1-(a^2-b^2)l-(b^2-g^2)n,\quad r_1=-2b(a-g)k,
$$

$$
h_0=-b(al+gn),\quad h_1=-k(ag+b^2),\quad h_2=-k(ag-b^2).
$$

Then the actual branch residual satisfies

$$
\|A-T_z\|_1^2=q_2x^2+q_1x+q_0,
$$

where

$$
q_2=4b^2k^2(a+g)^2,\quad q_1=2r_0r_1+8h_0h_1,\quad q_0=r_0^2+4h_0^2+4h_2^2.
$$

Let $D_{\rm curv}=4q_2q_0-q_1^2$. The exact maximum over all finite phase laws with complex mean $m$ is

$$
E_{\max}=\begin{cases}
\sqrt{q_2m^2+q_1m+q_0},&D_{\rm curv}\le0,\\[2mm]
\frac{1+m}{2}\sqrt{q_2+q_1+q_0}+\frac{1-m}{2}\sqrt{q_2-q_1+q_0},&D_{\rm curv}\ge0.
\end{cases}
$$

The first case is attained by the fair conjugate phases $m\pm i\sqrt{1-m^2}$ with weights $1/2$; the second by the antipodal phases $+1,-1$ with weights $(1+m)/2,(1-m)/2$. At equality the two formulas coincide.

**证明。** The determinant inequality $\det(A-T_z)\le0$ follows from the positive unital map

$$
\Psi(X)=Q^{-1/2}\Phi(B^{1/2}XB^{1/2})Q^{-1/2}
$$

applied to $B^{-1/2}AB^{-1/2}$; its two extremal Rayleigh values have opposite signs, and congruence by $B^{1/2}$ preserves the determinant sign. This is precisely the determinant antecedent of XIX §1097. Expanding the real Bloch coordinates of $A-T_z$ gives the displayed quadratic. Its square root has constant second-derivative sign determined by $D_{\rm curv}$, so Jensen gives the fair optimizer in the concave case and the endpoint chord gives the antipodal optimizer in the convex case. Both laws satisfy the full complex mean constraint. The actual loss used with this optimizer is still $\Delta=\operatorname{Tr}A(\log Q-\log B)$; the independent circle-roof comparison is the §1097 antecedent, not a replacement for the physical return.

**命题 1102.2（忠实优化器转变的精确见证）。** Take

$$
\beta=24/7,\quad\varepsilon=25/7,\quad m=7/24,
$$

so that

$$
B=\frac1{50}\begin{pmatrix}25&24\\24&25\end{pmatrix},\quad
Q=\frac1{50}\begin{pmatrix}25&7\\7&25\end{pmatrix},\quad
\sqrt B=\frac1{\sqrt{50}}\begin{pmatrix}4&3\\3&4\end{pmatrix},\quad
Q^{-1/2}=\frac5{24}\begin{pmatrix}7&-1\\-1&7\end{pmatrix}.
$$

For every $p$, $\Delta=\log(24/7)$, and with $r=2p-1$,

$$
q_0=\frac{166464r^2+362401}{331776},\quad q_1=-\frac{4375}{6912},\quad q_2=\frac{49}{576},
$$

$$
D_{\rm curv}=\frac{49(17r-7)(17r+7)}{82944}.
$$

Therefore the fair optimizer is exact for $5/17\le p\le12/17$, and the antipodal optimizer is exact outside that interval. For $p=3/4$, the antipodal law has weights $31/48,17/48$ and

$$
E_{\max}=\frac{31\sqrt{222241}+17\sqrt{642241}}{27648}\approx1.02133779555.
$$

Its actual returned branch traces are $\operatorname{Tr}T_+=457/576$ and $\operatorname{Tr}T_-=793/576$; their original-weighted mean is one. The fair law has the same $A,Q,\Delta$ but a smaller residual. Thus the transition is a faithful finite-reference effect and does not reset the return environment weights.

## 1103. Provenance, scope and verification

**文献表态。** The exponential fidelity and tensor-power estimate is inherited from XVI §992.2 and XIX §1100. The source-independent two-value mechanism is inherited from XIX §1100. The exact diagonal-source mixed coefficient, its fixed-$p,m$ sharpness, the finite-phase quadratic optimizer, and the faithful fair/antipodal transition are the new assertions of this batch. The determinant-sign and circle-roof antecedents are attributed to XIX §1097.

**产地。** The statements were derived from `proof.txt` in the finite-reference Petz research workspace, with the parent source read at commit `ccf08d36fd17c3e91da2ab34443f9536b2920239`. Exact rational identities, physical return matrices, branch traces, optimizer transitions, arbitrary-law checks, and high-precision sharpness checks are recorded in `validation.txt`; these are mathematical and numerical checks, not Lean acceptance.

**本批不主张的。** No claim is made for nondiagonal sources, coherent source rotations, arbitrary environments, or the unrestricted ordinary-Petz coefficient outside this controlled-phase diagonal-source slice. No Lean compilation or formal theorem registration is claimed.

## 追加锚（本行以下为增补区）

## 1104. Exact tilted-plane ordinary Petz roof at every faithful reference

This section uses natural logarithms, unhalved trace norms and the standard Pauli matrices, with $Y_{01}=-i$. The Theory source is commit `4856f0c93b931641177010912fe0220803a16759`. Its volume XIX has the same manuscript blob as the research pin `926d32abd82c941eaacdda2f3dfffd8849e0b16c`. Sections 1102 and 1103 already belong to the diagonal-source batch, so this append takes the next available section number. The determinant sign and exact circle roof are inherited from XIX §1097. The actual entropy-loss identity is inherited from XVIII Theorem 1078.1. The purely imaginary displacement is the subcase treated in XIX §1085.

**Theorem 1104.1 (Tilted source plane, exact physical roof and sharp four).** After a diagonal unitary, every faithful qubit reference has the form

$$
B=\frac{I+r(\xi X+\zeta Z)}2,\qquad
0\le r<1,\quad \xi\ge0,\quad \xi^2+\zeta^2=1.
$$

Fix this real unit direction and take the two-dimensional source disk

$$
A=\frac{I+U(\xi X+\zeta Z)+yY}2,\qquad U^2+y^2\le1.
$$

At $r=0$ the real unit direction is an additional fixed choice defining the source plane. For $r>0$, put $x=r\xi$, $t=r\zeta$ and $k=U/r$. Then the source is exactly $(I+kxX+yY+ktZ)/2$. In particular, its real Bloch component remains parallel to the reference Bloch component. This theorem has two independent source coordinates $U,y$.

Fix $0\le m<1$ and any finite original phase law satisfying

$$
\pi_j>0,\quad \sum_j\pi_j=1,\quad |z_j|=1,\quad
\sum_j\pi_jz_j=m,\qquad V_z=\operatorname{diag}(1,z).
$$

In environment-first order, use the original states and channel

$$
\rho=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,\qquad
\sigma=\bigoplus_j\pi_jV_{z_j}BV_{z_j}^*,\qquad
\mathcal N=\operatorname{Tr}_E.
$$

Their retained marginals are $P=\Phi_m(A)$ and $Q=\Phi_m(B)>0$, where $\Phi_m$ preserves diagonal entries and multiplies off-diagonal entries by $m$. Both original environmental marginals are $\operatorname{diag}(\pi_j)$. Their ordinary Petz return is

$$
L=Q^{-1/2}PQ^{-1/2},\qquad
T_z=\sqrt B\,V_z^*LV_z\sqrt B,\qquad
Y_{\rm P}=\bigoplus_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*.
$$

Define the actual loss and residual by

$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)
       =D(A\Vert B)-D(P\Vert Q),\qquad
e(\pi)=\|\rho-Y_{\rm P}\|_1
       =\sum_j\pi_j\|A-T_{z_j}\|_1.
$$

Set

$$
s=1-m^2,\quad x=r\xi,\quad t=r\zeta,\quad
\gamma=\sqrt{1-r^2},\quad q^2=m^2x^2+t^2,\quad
\eta=\sqrt{1-q^2},\quad
C_m=1+m^2-\frac{2m^2\gamma}{\eta}.
$$

Then the exact maximum over all such original finite laws is

$$
\boxed{\ E^2:=\max_\pi e(\pi)^2
 =\frac{s\xi^2(U-r)^2}{\eta^2}+C_my^2\ \le4\Delta.\ }
\tag{1104.1}
$$

For $r>0$ the first term is $s x^2(k-1)^2/\eta^2$. A law with two original phase flags attains the maximum. At fixed $A,B,m$, the loss is independent of the law. It vanishes precisely when $\xi(U-r)=y=0$. Equivalently, either $A=B$ or both $A$ and $B$ are diagonal. Every other source in this disk has finite strictly positive loss.

The coefficient four is the sharp supremum over these finite faithful-reference experiments. The same supremum holds with faithful $A$, $t\ne0$, $k\ne1$, $y\ne0$ and two original phase flags. These conditions allow simultaneous population drift, real-coherence drift and imaginary coherence.

The returned marginals are the actual matrices

$$
\operatorname{Tr}_E Y_{\rm P}
 =\sum_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*,\qquad
\operatorname{Tr}_S Y_{\rm P}
 =\operatorname{diag}\bigl(\pi_j\operatorname{Tr}T_{z_j}\bigr).
$$

In particular, each original weight remains in the return formula. Branches retain their traces, and only their original-weighted sum is constrained to be one.

At the additional endpoint $m=1$, every positive-weight phase equals one. The return is exact and $e=\Delta=E=0$.

**Proof of the exact roof.** Write $b=(x,0,t)$ and

$$
p=\gamma e_x+\frac{x b}{1+\gamma},\qquad
w=|p|=\sqrt{1-t^2}>0,\qquad
d=\frac{\xi(U-r)}{\eta^2}.
$$

The relevant square-root congruences are

$$
\sqrt B X\sqrt B=\frac{xI+p\cdot\boldsymbol\sigma}{2},\qquad
\sqrt B Y\sqrt B=\frac{\gamma Y}{2},\qquad
x\sqrt B X\sqrt B+t\sqrt B Z\sqrt B
 =\frac{r^2I+b\cdot\boldsymbol\sigma}{2}.
$$

For $z=c+iv$, the Bloch vector of $A-T_z$ lies in the orthonormal directions $(p/w,e_y)$ and has coordinates $a+b_c c+b_v v$, where

$$
a=\binom{wd}{y},\qquad
b_c=\binom{-mwd}{-m\gamma y/\eta},\qquad
b_v=\binom{-mw y/\eta}{m\gamma d}.
\tag{1104.2}
$$

For $r>0$ these formulas follow from

$$
P=kQ+\frac{1-k}{2}I+\frac{my}{2}Y,\qquad
Q^{-1/2}YQ^{-1/2}=\frac{2Y}{\eta}.
$$

Their continuous extension at $r=0$, keeping $U,\xi,\zeta,y$ fixed, proves (1104.2) there as well. All denominators remain positive. Directly, the branch trace is

$$
\boxed{\ \operatorname{Tr}T_z
 =1+mx d(c-m)+\frac{mxy}{\eta}v.\ }
\tag{1104.3}
$$

Thus $\sum_j\pi_j\operatorname{Tr}T_{z_j}=1$, including branches whose individual traces differ from one.

The finite-reference determinant lemma in XIX §1097, under “Exact finite-reference extremization”, applies to these very $A,B,P,Q,T_z$ and gives $\det(A-T_z)\le0$, including singular $A$. For a Hermitian qubit residual $(\tau I+v\cdot\boldsymbol\sigma)/2$, its full unhalved norm is $\max(|\tau|,|v|)$. The determinant sign gives $|v|\ge|\tau|$. Consequently (1104.2) computes the full norm while retaining the trace (1104.3).

Apply Theorem 1097.1 to the affine vector in (1104.2), embedded in $\mathbb R^3$. Put

$$
G=b_cb_c^{\mathsf T}+b_vb_v^{\mathsf T}-aa^{\mathsf T}.
$$

Using $\eta^2=s w^2+m^2\gamma^2$, its off-diagonal entry and discriminant are

$$
G_{12}=-wdy,\qquad
(G_{11}-G_{22})^2+4G_{12}^2
 =\left(\eta^2d^2+\frac{w^2y^2}{\eta^2}\right)^2.
$$

Its two eigenvalues are

$$
\lambda=m^2\gamma^2d^2+\frac{m^2w^2y^2}{\eta^2}\ge0,\qquad
\nu=-s w^2\left(d^2+\frac{y^2}{\eta^2}\right)\le0.
$$

The extra eigenvalue in $\mathbb R^3$ is zero. Hence the inherited circle theorem gives

$$
E^2=|a+mb_c|^2+s\lambda
   =s\eta^2d^2+C_my^2,
$$

which proves the exact formula and two-phase attainment.

There is also an explicit affine support for every instance. Let $M=[a\ b_c\ b_v]$, $J=\operatorname{diag}(-1,1,1)$, $C=M^{\mathsf T}M-\lambda J$ and $v_0=(1,m,0)^{\mathsf T}$. When $E>0$, the inherited supporting formula is

$$
\mathcal L(c,v)=\frac{(1,c,v)Cv_0}{E},\qquad
\mathcal L(c,v)\ge|M(1,c,v)^{\mathsf T}|\quad(c^2+v^2=1),\qquad
\mathcal L(m,0)=E.
\tag{1104.4}
$$

The contact chord and its positive weights are given exactly by (1097.2). In the affine case any chord through the mean attains the roof. When $E=0$, every branch norm vanishes and the zero affine support applies. This extremizes original laws at a fixed retained pair. Each law uses its own original flag experiment and its own recomputed return.

**Lemma 1104.2 (Global supporting quadratic on a two-variable disk).** Let

$$
f(R)=\frac{(1+R)\log((1+R)/2)+(1-R)\log((1-R)/2)}2,\qquad
h(R)=\frac{\operatorname{atanh}R}{R},\quad h(0)=1.
$$

Extend $f$ evenly and continuously to $[-1,1]$. For $0\le a\le1$ define

$$
F_a(R)=f(R)-f(aR),\qquad H_a(R)=h(R)-a^2h(aR).
$$

For a fixed $0\le r<1$, put

$$
\gamma=\sqrt{1-r^2},\quad \eta=\sqrt{1-a^2r^2},\quad
A_a=\frac{1-a^2}{\eta^2},\quad
C_a=1+a^2-\frac{2a^2\gamma}{\eta}.
$$

For every $U^2+y^2\le1$, with $R=\sqrt{U^2+y^2}$, the following global inequality holds:

$$
\boxed{\ 4\bigl[F_a(R)-F_a(r)-rH_a(r)(U-r)\bigr]
 \ge A_a(U-r)^2+C_ay^2.\ }
\tag{1104.5}
$$

**Proof.** First, for $g(u)=u\operatorname{atanh}u$, $-1<u<1$ and $0\le b<1$,

$$
\mathcal B_g(u,b):=g(u)-g(b)-g'(b)(u-b)
 \ge\frac{(u-b)^2}{2(1-b^2)}.
\tag{1104.6}
$$

After subtracting the right side, the expression is

$$
u\bigl(\operatorname{atanh}u-\operatorname{atanh}b\bigr)
 +\frac{b^2-u^2}{2(1-b^2)}.
$$

For $u\ge b$, bound the integral of $(1-v^2)^{-1}$ from $b$ to $u$ below by $(u-b)/(1-b^2)$. For $0\le u\le b$, bound its integral from $u$ to $b$ above by $(b-u)/(1-b^2)$. Both give a lower bound $(u-b)^2/[2(1-b^2)]\ge0$ for this expression. For $-b\le u\le0$ both summands are nonnegative. For $u=-c<-b$, the expression exceeds its value at $c$ by $2c\operatorname{atanh}b\ge0$. This proves (1104.6).

The integral identity

$$
F_a(u)=\frac12\int_{a^2}^1\frac{g(\sqrt v\,u)}v\,dv
$$

uses the continuous integrand at $v=0$. Applying (1104.6) to its Bregman remainder at $r$ gives the signed radial inequality

$$
\mathcal B_{F_a}(u,r)
 \ge\frac{(u-r)^2}{4}\int_{a^2}^1\frac{dv}{1-vr^2}
 \ge\frac{A_a}{4}(u-r)^2.
\tag{1104.7}
$$

Two coefficient inequalities will be used:

$$
C_a-A_a=a^2(1-\gamma/\eta)^2\ge0,\qquad C_a\le2H_a(r).
\tag{1104.8}
$$

For the second, write $T=a^2$, $\eta_T=\sqrt{1-Tr^2}$ and

$$
K(T)=h(r)-Th(r\sqrt T)
 -\frac{1+T-2T\gamma/\eta_T}{2}.
$$

Then $K(1)=0$. The identity $h(u)+uh'(u)=(1-u^2)^{-1}$ yields

$$
\begin{aligned}
K'(T)
 &=-\frac{h(r\sqrt T)+\eta_T^{-2}}2-\frac12
   +\frac{\gamma}{\eta_T}
   +\frac{T\gamma r^2}{2\eta_T^3}\\
 &\le-\frac12h(r\sqrt T)\le-\frac12.
\end{aligned}
$$

Indeed the two positive terms combine to $\gamma/(2\eta_T)+\gamma/(2\eta_T^3)$, bounded by $1/2+1/(2\eta_T^2)$. Thus $K(T)\ge(1-T)/2$, proving (1104.8). The power series of $h$ also shows that $H_a(R)$ is nondecreasing for $R\ge0$.

Subtract the right side of (1104.5) divided by four from its bracket and denote the result by $J(R,U)$, using $y^2=R^2-U^2$. At fixed $R$,

$$
\partial_U J=\frac{C_a-A_a}{2}U+r\left(\frac{A_a}{2}-H_a(r)\right).
$$

If $R\le r$, this derivative is nonpositive throughout $-R\le U\le R$ by (1104.8). Hence $J(R,U)\ge J(R,R)\ge0$ by (1104.7). If $R\ge r$, then at fixed $U$,

$$
\partial_R J=R\bigl(H_a(R)-C_a/2\bigr)\ge0.
$$

Decrease $R$ to $\max(r,|U|)$. For $|U|\le r$, the remaining $J(r,U)$ decreases up to $U=r$ and equals zero there. For $|U|\ge r$, the remaining point has $y=0$ and (1104.7) applies to its signed coordinate $U$. This proves (1104.5). The case $a=1$ has $F_a=H_a=A_a=C_a=0$. All formulas at $r=0$ are continuous. Pure-source endpoints follow by continuity of $f$. $\square$

**Proof of the actual loss comparison in Theorem 1104.1.** Define the scalar attenuation

$$
a=\sqrt{m^2\xi^2+\zeta^2},\qquad m\le a\le1,\qquad q=ar.
$$

The actual input and output source radii are

$$
R^2=U^2+y^2,\qquad S^2=a^2U^2+m^2y^2.
$$

The restriction of the actual dephasing entropy function in XVIII Theorem 1078.1 is

$$
\mathcal F(U,y)=f(R)-f(S)=F_a(R)+H_{\rm extra}(U,y),\qquad
H_{\rm extra}=f(aR)-f(S).
$$

At the reference point $(r,0)$, $H_{\rm extra}$ and its gradient vanish. Since $d f(\sqrt v)/dv=h(\sqrt v)/2\ge1/2$,

$$
H_{\rm extra}(U,y)
 \ge\frac{a^2-m^2}{2}y^2\ge0.
$$

The cited actual Bregman identity therefore gives exactly

$$
\Delta=F_a(R)-F_a(r)-rH_a(r)(U-r)+H_{\rm extra}(U,y).
\tag{1104.9}
$$

Combining (1104.5) and (1104.9), with $1-a^2=s\xi^2$, yields

$$
4\Delta\ge\frac{s\xi^2(U-r)^2}{\eta^2}
 +\bigl[C_a+2(a^2-m^2)\bigr]y^2\ge E^2,
$$

because

$$
C_a+2(a^2-m^2)-C_m
 =(a^2-m^2)(3-2\gamma/\eta)\ge0.
$$

Here $a$ occurs inside the scalar comparison function. The physical phase mean remains $m$, the channel remains the original partial trace and the actual retained marginals remain $P,Q$. The zero-loss characterization follows from XVIII Theorem 1078.1. This includes diagonal references and the maximally mixed reference. For these endpoints (1104.1) gives respectively $E^2=sy^2$ and $E^2=s(\xi^2U^2+y^2)$. $\square$

**Proposition 1104.3 (Sharpness through faithful tilted experiments).** Fix $0<|t_0|<1$. For $|t_0|<r<1$, take

$$
t=t_0,\quad x=\sqrt{r^2-t_0^2},\quad k=-1,\quad y=0.
$$

Then $A,B$ are faithful, and the exact roof and actual loss are

$$
E^2=\frac{4s x^2}{\eta^2},\qquad
\Delta=2r^2h(r)-2q^2h(q),\qquad q^2=r^2-sx^2.
$$

At each fixed faithful pair, first let $m\uparrow1$. Differentiation gives

$$
\frac{\Delta}{s}\longrightarrow x^2\bigl[h(r)+\gamma^{-2}\bigr],\qquad
\frac{E^2}{\Delta}\longrightarrow\frac4{1+\gamma^2h(r)}.
$$

Next let $r\uparrow1$. Since $\gamma^2h(r)\to0$, the scores tend to four. For each selected finite $r,m$, choose a sufficiently small $0<|y|<\gamma$. The source stays faithful, the actual loss stays positive and continuity preserves any prescribed strict score below four. The exact two-phase optimizer realizes this perturbed score. Thus four is sharp in the stated simultaneous-displacement interior. Every experiment in this ordered construction has a faithful reference and finite positive actual loss. $\square$

An additional finite witness uses the original fair phases $m\pm i\sqrt{1-m^2}$ with weights $1/2$ and

$$
r=\frac{9999}{10001},\quad \gamma=\frac{200}{10001},\quad
x=\frac{4r}{5},\quad t=\frac{3r}{5},\quad
v=\frac{100000001}{100000000},\quad
m=\frac{9/v-v}{8},\quad q=\frac{r(v+9/v)}{10},\quad
k=-1,\quad y=10^{-8}.
$$

Here $q^2=m^2x^2+t^2$ exactly and $r^2+y^2<1$. Define

$$
D_{\rm rad}=r\log\frac{1+r}{1-r}-q\log\frac{1+q}{1-q},\qquad
E_{\rm rad}^2=\frac{4(1-m^2)x^2}{1-q^2}.
$$

The same-reference comparison gives

$$
\Delta\le D_{\rm rad}+\frac{y^2}{2(\gamma^2-y^2)},\qquad
e_{\rm fair}\ge E_{\rm rad}-(1+m)|y|.
$$

The first inequality integrates $h(R)\le(1-R^2)^{-1}$ for the source entropy change and retains the nonnegative output entropy change with its subtractive sign. For the second, trace contraction of the physical preparation and Petz maps bounds the residual change by $|y|+m|y|$. At $y=0$, substitution of $c=m$, $v=\pm\sqrt s$ into (1104.2) gives squared branch norm $s\eta^2d^2=E_{\rm rad}^2$, so the fair law attains $E_{\rm rad}$. The exact rational enclosures described below certify $e_{\rm fair}^2/\Delta>399/100$ at this finite, faithful, noncommuting experiment.

**Proposition 1104.4 (Exact tilted complex oblique fixture).** Set

$$
x=\frac{16}{25},\quad t=\frac35,\quad \gamma=\frac{12}{25},\quad
m=\frac34,\quad \eta=\frac{16}{25},\quad
k=-\frac14,\quad y=\frac15.
$$

The actual source, reference and retained marginals are

$$
B=\begin{pmatrix}4/5&8/25\\8/25&1/5\end{pmatrix},\qquad
A=\begin{pmatrix}17/40&-2/25-i/10\\-2/25+i/10&23/40\end{pmatrix},
$$

$$
Q=\begin{pmatrix}4/5&6/25\\6/25&1/5\end{pmatrix},\qquad
P=\begin{pmatrix}17/40&-3/50-3i/40\\-3/50+3i/40&23/40\end{pmatrix}.
$$

All four are faithful. In particular $\det B=36/625$, $\det Q=64/625$, the source Bloch radius squared is $881/10000$ and the retained source radius squared is $594/10000$. Positive square roots are

$$
\sqrt B=\frac1{5\sqrt{37}}\begin{pmatrix}26&8\\8&11\end{pmatrix},\qquad
\sqrt Q=\frac1{5\sqrt{41}}\begin{pmatrix}28&6\\6&13\end{pmatrix}.
$$

In the orthonormal Bloch directions $((35,0,12)/37,(0,1,0))$, the actual residual vector for $z=c+iv$ is $M(1,c,v)^{\mathsf T}$, where

$$
M=\begin{pmatrix}-25/16&75/64&-3/16\\1/5&-9/80&-45/64\end{pmatrix}.
$$

The strictly positive affine support on the whole unit circle is

$$
\mathcal L(c,v)=\frac{10373-7752c+300v}{80\sqrt{4559}}.
$$

Indeed $10373^2>7752^2+300^2$, and the following exact identity holds when $c^2+v^2=1$:

$$
\boxed{\ \mathcal L(c,v)^2-|M(1,c,v)^{\mathsf T}|^2
 =\frac{225}{256\cdot4559}\,[79(c-3/4)+4v]^2.\ }
\tag{1104.10}
$$

Let $R_0=\sqrt{43943}$ and define

$$
Q_\pm=\frac{12\pm R_0}{25028},\qquad
z_\pm=(3/4-4Q_\pm)+i79Q_\pm,\qquad
\pi_+=\frac{R_0-12}{2R_0},\quad
\pi_-=\frac{R_0+12}{2R_0}.
$$

Both weights are positive, both phases have modulus one and their original weighted mean is $3/4$. Both lie on the contact line in (1104.10). Therefore the original two-flag experiment attains

$$
\boxed{\ e_{\max}^2=\mathcal L(3/4,0)^2=\frac{4559}{6400}.\ }
$$

The actual branch traces are

$$
\operatorname{Tr}T_z=1-\frac{15}{16}(c-3/4)+\frac3{20}v,\qquad
\operatorname{Tr}T_{z_\pm}=1+\frac{78}{5}Q_\pm.
$$

Their original-weighted mean is one, and each differs from one. Thus the returned environmental masses are exactly $\pi_\pm(1+78Q_\pm/5)$. The source and reference environmental masses remain $\pi_\pm$.

The fair law has phases $3/4\pm i\sqrt7/4$ and weights $1/2$. The antipodal law has phases $+1,-1$ and weights $7/8,1/8$. Every phase of these two laws lies strictly off the contact line. Positivity of the affine support and (1104.10) give a strict residual decrease for each law. All three laws have the same actual $P,Q$ and the same true loss

$$
\Delta=f(\sqrt{881}/100)-f(\sqrt{594}/100)+\log(4/3)
 +\frac{481h(\sqrt{481}/25)-369h(\sqrt{369}/25)}{2500}.
\tag{1104.11}
$$

Each law keeps its own original flag states and recomputed ordinary return. The optimizing chord has the oblique equation $79(c-3/4)+4v=0$. $\square$

**Provenance and exact verification for §1104.** The two-dimensional tilted-plane roof, global supporting quadratic, positive comparison (1104.9), sharp four construction and finite oblique fixture were derived in the research workspace `complex-phase-mps-20261210/petz-nondiagonal`. Its `proof.txt` attributes the equatorial argument, tilted reduction and fixture to an independent local assistant. This append independently audits that proof and reruns its companion `replay.py` with `python3 -B replay.py`. The inherited determinant and circle results retain attribution to XIX §1097. The entropy representation and its zero-loss criterion retain attribution to XVIII Theorem 1078.1. XIX §1085 supplies the previously proved imaginary-only subcase. XIX §§1100–1103 concern the preceding diagonal-source results.

The exact replay passed all checks. SymPy verifies the generic spectral discriminant, eigenvalues, roof, coefficient identity and scalar Bregman identity. It verifies the fixture's positive square roots, actual Petz branches, phase moments, original source and reference marginals, nontrivial branch traces, total returned trace and affine contact certificate. Rational series with explicit positive geometric tails enclose the actual fixture loss and score as

$$
0.406269295932131628890076671326
 <\Delta<0.406269295932131628890076671327,
$$

$$
1.753378257063755382209522167221
 <e_{\max}^2/\Delta<1.753378257063755382209522167222.
$$

Specifically, for $0\le v<1$, the replay uses

$$
h(\sqrt v)=\sum_{j=0}^{N-1}\frac{v^j}{2j+1}+R_h,\qquad
0\le R_h\le\frac{v^N}{(2N+1)(1-v)},
$$

$$
f(\sqrt v)+\log2=\sum_{j=1}^{N}\frac{v^j}{2j(2j-1)}+R_f,\qquad
0\le R_f\le\frac{v^{N+1}}{2(N+1)(2N+1)(1-v)}.
$$

It takes $N=320$ for (1104.11). For a positive logarithm, it reduces its argument to $2^k b$ with $1\le b\le2$, puts $w=(b-1)/(b+1)$ and uses

$$
\log b=2\sum_{j=0}^{63}\frac{w^{2j+1}}{2j+1}+R,\qquad
0\le R\le\frac{2w^{129}}{129(1-w^2)}.
$$

The finite $399/100$ witness uses this logarithm enclosure and a lower square-root enclosure obtained by integer square root at scale $10^{40}$. The resulting rational lower bound for $[E_{\rm rad}-(1+m)|y|]^2$ strictly exceeds $399/100$ times the displayed rational upper bound for the actual loss. Decimal values above render certified rational intervals.

The research proof states $x>0$. Extending its quantifier to every faithful reference requires the diagonal and central endpoints and the corresponding zero-loss cases. The fixed-direction formulation of Theorem 1104.1 supplies that repair and keeps the source disk two-dimensional at $B=I/2$. An additional inline exact symbolic audit verifies the general physical residual (1104.2), the branch trace (1104.3), and the central formula $E^2=s(\xi^2U^2+y^2)$. The generic replay declares several symbols nonzero, so the continuous and direct endpoint arguments above provide those cases. The analytic inequalities are proved in this text. The replay checks algebra and explicit rational certificates.

These are repository-derived ordinary mathematical results. Formal Lean acceptance remains unclaimed. An independent third displacement in the real $xz$ plane, arbitrary original coherent environments and the unrestricted ordinary Petz coefficient remain outside the source scope proved here. Two-phase attainment describes an optimizer over original laws at fixed $A,B,m$. A compression channel for a prescribed law requires a separate argument.

## 追加锚（本行以下为增补区）

## 1105. Lower circle envelope and the full physical one-copy risk interval

Use Euclidean norms and unhalved trace norms. The upper circle envelope and finite-reference determinant argument used below are from XIX §1097 at commit `4856f0c93b931641177010912fe0220803a16759`. The lower envelope is the complementary assertion proved here.

**Theorem 1105.1 (Lower circle envelope).** Let $a\in\mathbb R^3$, $B\in\mathbb R^{3\times2}$, $|\mu|<1$, and $g(z)=|a+Bz|$ for $z\in\mathbb R^2$, $|z|=1$. Write
$$
M=[a\ B],\quad S=M^{\mathsf T}M,\quad J=\operatorname{diag}(-1,1,1),\qquad
\gamma_i=\lambda_i(BB^{\mathsf T}-aa^{\mathsf T}),\quad i=1,2,3,
$$
with eigenvalues ordered decreasingly. Then $\gamma_2\ge0$ and
$$
\boxed{\min_{\mathbb Ez=\mu}\mathbb E g(z)
=\sqrt{|a+B\mu|^2+(1-|\mu|^2)\gamma_2}.}
\tag{1105.1}
$$
The domain consists of all finite probability laws on the circle. A law on two distinct endpoints of a chord through $\mu$, with both weights positive, attains the minimum. If $S>0$ and the two positive roots of $\det(S-\gamma J)=0$ are distinct, the minimizing probability measure is unique. At $|\mu|=1$ the only law is the point mass at $\mu$.

*Proof.* First take $S>0$. The symmetric matrix $T=S^{-1/2}JS^{-1/2}$ has two positive eigenvalues and one negative. Put $\gamma=1/\lambda_{\max}(T)$. Then
$$
C=S-\gamma J=S^{1/2}(I-\gamma T)S^{1/2}\ge0
$$
is singular. The roots of $\det(S-\gamma J)=0$ are the eigenvalues of $S^{1/2}JS^{1/2}=T^{-1}$. Its characteristic polynomial equals that of $MJM^{\mathsf T}$ by the matrix product identity. Thus $\gamma$ is its smaller positive eigenvalue, namely $\gamma_2$.

For $v=(1,\mu)^{\mathsf T}$ and $u_z=(1,z)^{\mathsf T}$, the circle identity $u_z^{\mathsf T}Ju_z=0$ gives $g(z)=|C^{1/2}u_z|$. Jensen gives $\mathbb Eg\ge|C^{1/2}v|$, whose square is the expression in (1105.1).

Choose $0\ne k=(k_0,k')\in\ker C$. Since $k^{\mathsf T}Sk=\gamma k^{\mathsf T}Jk>0$, $|k'|>|k_0|$. Hence $d=k'-k_0\mu\ne0$. Let $\mu+t_\pm d$ be its circle intersections, with $t_-<0<t_+$. Along this chord
$$
u_z=(1-tk_0)v+tk.
$$
The scale $1-tk_0$ is strictly positive: it is one at $t=0$, and a zero, when $k_0\ne0$, would give the exterior point $z=k'/k_0$. Thus the weights $t_+/(t_+-t_-)$ and $-t_-/(t_+-t_-)$ attain equality. Also $C^{1/2}v\ne0$, since every nonzero kernel vector has positive $J$ form, whereas $v^{\mathsf T}Jv<0$. When the two positive roots are distinct, $\ker C=\mathbb Rk$. Equality in the Euclidean triangle inequality forces every positively weighted $u_z$ into $\{\alpha v+\beta k:\alpha\ge0\}$; its first-coordinate-one slice is precisely this chord. Its two endpoints and mean determine the law uniquely, up to labels and repeated copies of the same atom.

For singular $S$, use $S+\delta I$. Its circle function is $\sqrt{g^2+2\delta}$, differing uniformly from $g$ by at most $\sqrt{2\delta}$. Therefore its finite-law minimum converges uniformly in $\mu$ to the infimum for $g$. The ordered eigenvalues of $(S+\delta I)^{1/2}J(S+\delta I)^{1/2}$ converge to those of $S^{1/2}JS^{1/2}$, which have the same characteristic polynomial as $MJM^{\mathsf T}$ even when singular. This proves the value in (1105.1) and $\gamma_2\ge0$. Normalize the attaining chord directions and take a subsequence in the compact circle. At a fixed interior mean, endpoints and positive weights depend continuously on direction, so their limit is a two-point attainer. This includes zero functions, vanishing envelope values and degenerate limiting kernels. Strict convexity of the disk proves the boundary-mean assertion. $\square$

Together with §1097.1, the full attained set is
$$
\left[\sqrt{|a+B\mu|^2+(1-|\mu|^2)\gamma_2},\;
\sqrt{|a+B\mu|^2+(1-|\mu|^2)\gamma_1}\right].
\tag{1105.2}
$$
Indeed chord value is continuous in its direction, and both extrema have chord attainments. Connectedness of the direction circle gives every intermediate value with two distinct phases and positive weights.

**Corollary 1105.2 (Actual phase-flag Petz risks).** Fix any qubit density $A$, any faithful qubit density $R$, and any $0\le m<1$. For each finite law $\pi_j>0$, $\sum_j\pi_j=1$, $|z_j|=1$, $\sum_j\pi_jz_j=m$, put $V_z=\operatorname{diag}(1,z)$ and
$$
\rho_\pi=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,\qquad
\sigma_\pi=\bigoplus_j\pi_jV_{z_j}RV_{z_j}^*.
$$
The actual channel is partial trace over the flags. With $\Phi_m$ denoting multiplication of off-diagonal entries by $m$, define
$$
P=\Phi_m(A),\quad Q=\Phi_m(R)>0,\quad L=Q^{-1/2}PQ^{-1/2},
$$
$$
T_z=R^{1/2}V_z^*LV_zR^{1/2},\qquad
Y_\pi=\bigoplus_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*.
$$
Here $Y_\pi$ is the whole ordinary Petz return for this actual reference and channel. No block is renormalized. Write the Bloch vector of $A-T_z$ as $a+B(\Re z,\Im z)^{\mathsf T}$, using $(\operatorname{Tr}XH,\operatorname{Tr}YH,\operatorname{Tr}ZH)$ for a Hermitian $H$, with $Y_{01}=-i$. Define $\gamma_i$ as in Theorem 1105.1 and set $b=|a+B(m,0)^{\mathsf T}|^2$. Over all such finite physical laws the exact set of optimal equal-prior, one-copy source-versus-own-return risks is
$$
\boxed{\left[\frac12-\frac14\sqrt{b+(1-m^2)\gamma_1},\;
\frac12-\frac14\sqrt{b+(1-m^2)\gamma_2}\right].}
\tag{1105.3}
$$
Every point is realized by two actual flags and their actual Helstrom measurement.

*Proof.* The positive unital map
$$
H\longmapsto Q^{-1/2}\Phi_m(R^{1/2}HR^{1/2})Q^{-1/2}
$$
sends $R^{-1/2}AR^{-1/2}$ to $L$. Its extremal eigenvalue bounds imply that, for every unit phase $z$, the difference $R^{-1/2}AR^{-1/2}-V_z^*LV_z$ has a nonnegative and a nonpositive Rayleigh value. In dimension two its determinant is nonpositive, as is $\det(A-T_z)$ by congruence. This is the finite-reference argument of §1097. Thus $\|A-T_z\|_1$ equals the length of its affine Bloch vector, including singular sources. Trace-norm additivity gives $e_\pi=\|\rho_\pi-Y_\pi\|_1=\sum_j\pi_j\|A-T_{z_j}\|_1$. Apply (1105.2) and Helstrom's formula $R_{\rm opt}=1/2-e_\pi/4$. On flag $j$, the effect deciding source is $V_{z_j}\mathbf1_{(0,\infty)}(A-T_{z_j})V_{z_j}^*$.

For every law the source and reference retained marginals are exactly $P,Q$, and their two environmental marginals both equal $\operatorname{diag}(\pi_j)$. Their true relative-entropy loss is the fixed finite quantity
$$
\Delta=D(A\Vert R)-D(P\Vert Q).
$$
The environmental law can vary between experiments. The return keeps its actual environmental weights $\pi_j\operatorname{Tr}T_{z_j}$ and actual retained marginal; its total trace is exactly $\sum_j\pi_j\operatorname{Tr}T_{z_j}=1$. Thus (1105.3) optimizes phase laws at the fixed actual retained pair and loss. A prescribed environmental law imposes an additional restriction. If $\gamma_2>0$, the lower residual strictly exceeds its barycentric norm $\sqrt b$, so that norm cannot even be approached by admissible finite laws. $\square$

**Example 1105.3 (A strict faithful finite-reference fixture).** Take
$$
R=(I+\tfrac35X)/2,\qquad A=(I+\tfrac12Z)/2,\qquad m=25/39.
$$
Here $\sqrt{1-(3/5)^2}=4/5$, $\sqrt{1-m^2(3/5)^2}=12/13$, and exact physical multiplication gives
$$
a=(-169/240,0,1/15)^{\mathsf T},\qquad
B=\begin{pmatrix}65/144&0\\0&-13/36\\0&0\end{pmatrix}.
$$
Consequently
$$
\det S=\frac{28561}{241864704}>0,\quad
\gamma_1=\frac{169}{1296},\quad
\gamma_2=\frac{\sqrt{24029041}-4804}{32400},\qquad
0<\gamma_2<\gamma_1.
$$
The strict inequalities follow from $4804^2<24029041<9029^2$. The residual endpoints are
$$
e_{\min}=\frac{4\sqrt{8857}+7\sqrt{2713}}{1755},\qquad
e_{\max}=\sqrt{19/75}.
$$
The minimum uses phases $1,-1$ with weights $32/39,7/39$, and the maximum uses $m\pm i\sqrt{1-m^2}$ with equal weights. To check these identifications directly, the squared branch norm, as a quadratic in $c=\Re z$, has $4q_2q_0-q_1^2=-1183/5400<0$, so its positive square root is strictly concave in $c$. Both retained marginals and $\Delta=\log(15/13)$ remain fixed. The actual returned branch trace is $169/144-13c/48$; for the antipodal law its environmental weights are $20/27,7/27$. The attained risk interval is approximately $[0.3741694261,0.3944370642]$. Both strict lower separation and nontrivial interval therefore occur in the same faithful finite-reference experiment.

The lower-envelope proof and fixture are ordinary mathematical arguments, independently replayed with exact symbolic algebra and supplementary numerical checks. The upper envelope, determinant mechanism and physical Helstrom interpretation retain their attribution to §1097; no unrestricted ordinary-Petz coefficient or fixed-environment compression theorem is asserted.

## 追加锚（本行以下为增补区）

## 1106. Sharp population and phase disk at an equatorial nondiagonal reference

Use natural logarithms, unhalved trace norms and the standard Pauli matrices, with $Y_{01}=-i$. The read-only Theory source for this section is commit `4b377cb8d7a324708a75c71b8180b118f9c814d3`. The physical experiment is the original phase-flag partial trace of §§1097 and 1104–1105. The new source disk fixes the real coherence at its reference value and allows independent imaginary coherence and population displacement.

**Theorem 1106.1 (Exact physical roof and sharp fixed-reference score).** Fix

$$
B=\frac{I+rX}{2},\qquad A=\frac{I+rX+yY+wZ}{2},\qquad
0<r<1,\quad y,w\in\mathbb R,\quad r^2+y^2+w^2\le1.
$$

For any $0\le m<1$, take an arbitrary finite original law

$$
\pi_j>0,\qquad \sum_j\pi_j=1,\qquad |z_j|=1,\qquad
\sum_j\pi_jz_j=m,\qquad V_z=\operatorname{diag}(1,z).
$$

In environment-first order, the original states, retained marginals and ordinary Petz return are

$$
\begin{aligned}
\rho_\pi&=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,&
\sigma_\pi&=\bigoplus_j\pi_jV_{z_j}BV_{z_j}^*,&
\mathcal N&=\operatorname{Tr}_E,\\
P&=\Phi_m(A)=\frac{I+mrX+myY+wZ}{2},&
Q&=\Phi_m(B)=\frac{I+mrX}{2}>0,\\
L&=Q^{-1/2}PQ^{-1/2},&
T_z&=\sqrt B\,V_z^*LV_z\sqrt B,&
Y_\pi&=\bigoplus_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*.
\end{aligned}
\tag{1106.1}
$$

Both original environmental marginals are $\operatorname{diag}(\pi_j)$. Define

$$
\Delta=D(\rho_\pi\Vert\sigma_\pi)-D(P\Vert Q)
      =D(A\Vert B)-D(P\Vert Q),\qquad
e(\pi)=\|\rho_\pi-Y_\pi\|_1
      =\sum_j\pi_j\|A-T_{z_j}\|_1.
$$

Set

$$
\gamma=\sqrt{1-r^2},\quad \eta=\sqrt{1-m^2r^2},\quad
s=1-m^2,\quad C=1+m^2-\frac{2m^2\gamma}{\eta},\quad
D=1-\frac{\gamma}{\eta},\quad
h(u)=\frac{\operatorname{atanh}u}{u},\quad h(0)=1,
$$

and write

$$
\alpha=h(r)-m^2h(mr)>0,\qquad \beta=h(r)-h(mr)>0.
$$

Then

$$
\boxed{\ E^2:=\max_\pi e(\pi)^2=Cy^2+D^2w^2,\qquad
2\Delta\ge\alpha y^2+\beta w^2.\ }
\tag{1106.2}
$$

The two original phases $m\pm i\sqrt{s}$ with weights $1/2$ attain the roof, including $m=0$ and $yw\ne0$. At each fixed $r,m$, the exact score supremum over the nonzero source displacements and all original finite laws is

$$
\boxed{\ K(r,m)=
\sup_{\substack{0<y^2+w^2\le1-r^2\\\pi\ \mathrm{as\ above}}}
\frac{e(\pi)^2}{\Delta}
=\max\left\{\frac{2C}{\alpha},\frac{2D^2}{\beta}\right\}\le4.\ }
\tag{1106.3}
$$

The same supremum holds if $A$ is required to be faithful and both $y,w$ are required to be nonzero. The loss is finite and is zero precisely at $y=w=0$. The supremum over $r,m$ equals four, even under these faithful simultaneous-displacement requirements.

Every return in (1106.1) retains its actual branch trace. Its actual marginals are

$$
\operatorname{Tr}_E Y_\pi=\sum_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*,\qquad
\operatorname{Tr}_S Y_\pi=\operatorname{diag}(\pi_j\operatorname{Tr}T_{z_j}).
\tag{1106.4}
$$

The phase-law maximum permits the original environmental law to vary between experiments. A prescribed law remains subject to its own phases and weights.

*Proof of the physical roof.* The positive square-root identities are

$$
\sqrt B=\frac{(1+\gamma)I+rX}{2\sqrt{1+\gamma}},\qquad
Q^{-1/2}=\frac{(1+\eta)I-mrX}{\eta\sqrt{1+\eta}},
$$

$$
\begin{aligned}
Q^{-1/2}YQ^{-1/2}&=2Y/\eta,&
Q^{-1/2}ZQ^{-1/2}&=2Z/\eta,\\
\sqrt B X\sqrt B&=(rI+X)/2,&
\sqrt B Y\sqrt B&=\gamma Y/2,&
\sqrt B Z\sqrt B&=\gamma Z/2.
\end{aligned}
$$

Since $P-Q=(myY+wZ)/2$, the branch residual vanishes at zero displacement. For $z=u+iv$ the identity $V_z^*YV_z=uY+vX$ gives exactly

$$
A-T_z=\frac{\tau_z I+\mathbf q_z\cdot\boldsymbol\sigma}{2},\qquad
\tau_z=-\frac{mryv}{\eta},\qquad
\mathbf q_z=\left(-\frac{myv}{\eta},\;
y\left(1-\frac{m\gamma u}{\eta}\right),\;Dw\right).
\tag{1106.5}
$$

In particular,

$$
\operatorname{Tr}T_z=1+\frac{mryv}{\eta},\qquad
\sum_j\pi_j\operatorname{Tr}T_{z_j}=1.
$$

All $T_z$ are positive, because they are congruences of $L\ge0$. The source constraint even gives $P>0$ here: its squared radius is at most $1-sr^2<1$. To check the full norm without discarding the trace, observe

$$
|\mathbf q_z|^2-\tau_z^2
=\frac{\gamma^2m^2y^2v^2}{\eta^2}
 +y^2\left(1-\frac{m\gamma u}{\eta}\right)^2+D^2w^2\ge0.
\tag{1106.6}
$$

Thus $\det(A-T_z)\le0$ and $\|A-T_z\|_1=|\mathbf q_z|$. This directly verifies the inherited finite-reference determinant mechanism of §1097 on this disk.

Use $\mathbb Eu=m$, $\mathbb Ev=0$ and $\operatorname{Var}(u)+\mathbb Ev^2=s$. Exact expansion gives

$$
\begin{aligned}
\mathbb E|\mathbf q_z|^2
&=y^2\left[\left(1-\frac{m^2\gamma}{\eta}\right)^2
 +\frac{m^2}{\eta^2}\bigl(\gamma^2\operatorname{Var}(u)+\mathbb Ev^2\bigr)\right]+D^2w^2\\
&=Cy^2+D^2w^2-\frac{m^2r^2y^2}{\eta^2}\operatorname{Var}(u).
\end{aligned}
$$

Cauchy–Schwarz proves the upper roof. For the fair phases, $u=m$ and $v^2=s$ in both branches, so the variance vanishes and both branch norms coincide. Both inequalities are equalities. This is the closed-form specialization of §1097's general circle roof. $\square$

*Proof of the entropy inequality and fixed-reference optimum.* Let $f$ be the negative binary entropy in XVIII Theorem 1078.1, and put

$$
G(v)=f(\sqrt v),\qquad H(v)=h(\sqrt v)
=\sum_{j=0}^{\infty}\frac{v^j}{2j+1},\qquad G'(v)=H(v)/2.
$$

The entropy gradients at $B$ and $Q$ have only an $X$ component. The Bregman linear term of XVIII Theorem 1078.1 therefore vanishes on $A-B=(yY+wZ)/2$. With $Y_0=y^2$, $W_0=w^2$, the actual loss is exactly

$$
\begin{aligned}
\Psi(Y_0,W_0)
={}&G(r^2+Y_0+W_0)-G(m^2r^2+m^2Y_0+W_0)\\
 &-G(r^2)+G(m^2r^2).
\end{aligned}
\tag{1106.7}
$$

For an interior source, along the segment $(\lambda Y_0,\lambda W_0)$ define

$$
a_\lambda=r^2+\lambda(Y_0+W_0),\qquad
b_\lambda=m^2r^2+\lambda(m^2Y_0+W_0).
$$

Then $a_\lambda\ge b_\lambda$, and the positive series for $H$ gives $H'(a_\lambda)\ge H'(b_\lambda)\ge0$. The two partial derivatives are

$$
2\Psi_Y=H(a_\lambda)-m^2H(b_\lambda),\qquad
2\Psi_W=H(a_\lambda)-H(b_\lambda).
$$

Their derivatives with respect to $\lambda$ are, respectively,

$$
(Y_0+W_0)H'(a_\lambda)-m^2(m^2Y_0+W_0)H'(b_\lambda)\ge0,
$$

$$
(Y_0+W_0)H'(a_\lambda)-(m^2Y_0+W_0)H'(b_\lambda)\ge0.
$$

Integrating the gradient along the segment proves $2\Delta\ge\alpha y^2+\beta w^2$. Continuity of $f$ gives the same inequality when $A$ is pure. Both coefficients are strictly positive, because $r>0$ and $m<1$. This also proves the zero-loss assertion.

Combining this supporting quadratic with the roof gives the upper bound in (1106.3). On each displacement axis, take its nonzero coordinate to zero at fixed $r,m$ and use the fair phases. Differentiability of (1106.7) at the reference gives the corresponding quotient $2C/\alpha$ or $2D^2/\beta$. These paths are faithful. To require both coordinates to be nonzero, choose the other coordinate of smaller order along the maximizing axis. The same limit proves the stated supremum. Finally, XIX §1085 gives $C\le2\alpha$. The following population estimate gives $2D^2/\beta<3/2$, proving the uniform four bound. $\square$

**Proposition 1106.2 (Exact global population coefficient and zero-mean reduction).** In the population-only direction $y=0$, the sharp score coefficient over all $r,m,w$ and original finite phase laws is

$$
\boxed{\ K_{\mathrm{pop}}
=\max_{0<g<1}\frac{2(1-g)^2}{h(\sqrt{1-g^2})-1}
<\frac32.\ }
\tag{1106.8}
$$

For each fixed $t=\log(\eta/\gamma)>0$, the coefficient $2D^2/\beta$ is maximized at $m=0$. Every value in the variational maximum is approached by faithful original experiments with $m=0$, $r=\sqrt{1-g^2}$ and $w\to0$, $w\ne0$. In this direction the residual is independent of the phase law.

*Proof.* Multiplying the differentiated series for $H$ by $1-v$ gives

$$
J(v):=(1-v)H'(v)
=\frac13+\sum_{k=1}^{\infty}\frac{v^k}{(2k+1)(2k+3)}.
\tag{1106.9}
$$

Hence $J$ is strictly increasing on $[0,1)$ and $J(v)\ge1/3$. At a fixed $t>0$, write $u=\gamma^2$. The admissible range is $0<u\le e^{-2t}$, since

$$
r^2=1-u,\qquad m^2r^2=1-u e^{2t}\ge0.
$$

A change of variables in $\beta=\int_{m^2r^2}^{r^2}H'(v)\,dv$ gives

$$
\beta=\int_0^{2t}J(1-u e^z)\,dz.
\tag{1106.10}
$$

This denominator strictly decreases with $u$. Its minimum is at $u=e^{-2t}$, which is exactly $m=0$. The numerator $2D^2=2(1-e^{-t})^2$ depends only on $t$. Therefore the reduction to $m=0$ is exact, and $g=e^{-t}$ yields (1106.8).

The displayed function is positive and continuous for $0<g<1$. It tends to zero at both endpoints: as $g\uparrow1$, use $h(r)-1\sim r^2/3$ with $r^2=1-g^2$; as $g\downarrow0$, use $h(\sqrt{1-g^2})\to\infty$. Thus its maximum is attained in the interior. The fixed-reference axis limit in Theorem 1106.1 proves sharpness for the actual loss, with source positivity preserved.

For the explicit uniform bound, (1106.10) gives $\beta\ge2t/3$. Also

$$
\frac{d}{dt}(1-e^{-t})^2=2e^{-t}(1-e^{-t})\le\frac12,
$$

so $(1-e^{-t})^2<t/2$ for every $t>0$. Consequently $2D^2/\beta<3/2$. Since the global maximum in (1106.8) is attained, it too is strictly less than $3/2$. $\square$

**Proposition 1106.3 (Sharp four with both displacements moving).** Let $\tau\downarrow0$ and choose the original fair two-flag experiment with

$$
\gamma=\tau^2,\quad r=\sqrt{1-\tau^4},\quad
s=\tau^6,\quad m=\sqrt{1-\tau^6},\quad
y=\tau^4,\quad w=\tau^5.
\tag{1106.11}
$$

Then $A,B$ are faithful, $yw\ne0$, $\Delta>0$, and $e^2/\Delta\to4$.

*Proof.* The source constraint is strict for all sufficiently small positive $\tau$, because

$$
1-r^2-y^2-w^2=\tau^4-\tau^8-\tau^{10}>0.
$$

Here

$$
\eta^2=\tau^4+\tau^6-\tau^{10},\qquad
t=\log(\eta/\gamma)=\tfrac12\log(1+\tau^2-\tau^6)\sim\tau^2/2.
$$

The series in (1106.9) has $J(v)\to1/2$ as $v\uparrow1$, by telescoping its coefficients. Both arguments in (1106.10) approach one uniformly, so $\beta\sim t$. Since $h(mr)=O(\log(1/\tau))$,

$$
\alpha=\beta+s h(mr)\sim t,\qquad
C=s+2m^2(1-e^{-t})\sim2t,\qquad D^2=O(t^2).
$$

On the radius-squared ranges in (1106.7), $1-v$ is bounded below by a positive constant times $\tau^4$. The elementary series bound $H'(v)\le1/[2(1-v)]$ gives a uniform $O(\tau^{-4})$ bound. Taylor's formula along the segment therefore yields

$$
2\Delta=\alpha y^2+\beta w^2
 +O\bigl((y^2+w^2)^2\tau^{-4}\bigr)
\sim t y^2,
$$

because the error is $O(\tau^{12})=o(t y^2)$ and $w^2/y^2=\tau^2$. The exact fair roof is $e^2=Cy^2+D^2w^2\sim2t y^2$. This proves the score limit four using the actual finite positive loss. If instead $y=w=\tau^4$, the same argument gives score limit two, as in the research proof. $\square$

**Exact finite check.** A faithful simultaneous-displacement fixture is

$$
r=\frac35,\quad m=\frac{25}{39},\quad y=\frac15,\quad w=\frac14,
\quad \gamma=\frac45,\quad \eta=\frac{12}{13},\quad
z_\pm=\frac{25\pm8i\sqrt{14}}{39},\quad \pi_\pm=\frac12.
$$

Here $r^2+y^2+w^2<1$. Its original retained and environmental marginals are exactly those in (1106.1). The two return traces are

$$
\operatorname{Tr}T_{z_\pm}=1\pm\frac{2\sqrt{14}}{117}.
$$

Both branches have the same squared full trace norm

$$
Cy^2+D^2w^2=\frac{13259}{456300},\qquad
\det A=\frac{43}{320},\quad \det B=\frac4{25}.
$$

Their original-weighted returned traces sum to one. The companion exact replay checks these statements by multiplying the positive square roots and the original return matrices, and independently evaluates the whole-state ordinary Petz formula for partial trace. It verifies both original environmental marginals, both retained marginals and the actual returned marginals. It also checks the generic identities (1106.5)–(1106.6), the exact second-moment deficit and the positive coefficients in (1106.9).

**Attribution, overlap and scope.** The disk theorem, supporting loss quadratic, fixed-$r,m$ optimum and simultaneous-displacement sharpness originate in `complex-phase-mps-20261210/petz-equatorial-transverse/proof.txt`, dated 10 December 2026. The zero-mean population reduction and improved bound are proposed in its companion `population-refinement.txt`. This append independently audits both arguments and supplies a local exact symbolic matrix replay. The physical determinant and general circle-envelope mechanisms retain attribution to XIX §1097 and §1105. The entropy Bregman identity retains attribution to XVIII Theorem 1078.1. The $w=0$ roof, fixed-reference coefficient and uniform four inequality retain attribution to XIX §1085.

At this equatorial reference, §1104's source disk is $(I+UX+yY)/2$. Its intersection with the present disk has $w=0$ and $U=r$. Thus nonzero $w$ is an actual population displacement outside that earlier disk. Section 1105 already provides general upper and lower phase envelopes, so the roof here is an evaluated specialization with an additional sharp loss comparison. The diagonal-source statements of §§1101–1103 do not cover the present population-only line, whose real coherence remains $r>0$.

Theorem 1106.1 fixes the real source coherence to $r$. Proposition 1106.4 treats a separate real source slice with variable real coherence and population. The exact replay verifies algebra and a finite physical fixture. Its decimal stationary-point and sharpness-path evaluations are supplementary numerical checks. The inequalities and asymptotic limits are proved above, and formal Lean acceptance is unclaimed.

**Proposition 1106.4 (Sharp four for real sources with $|u|\ge r$).** In the same physical experiment, take $A=(I+uX+wZ)/2$ with $u^2+w^2\le1$ and $|u|\ge r$. Then the all-law maximum obeys $E^2\le4\Delta$. Its loss-normalized supremum is four even over faithful sources with $w\ne0$.

Set $d=(u-r)/\eta^2$ and $c=Dw$. Combining the $w=0$ branch formula of (1104.2) with the $Z$ displacement in (1106.5) gives the affine residual Bloch coefficients
$$
a=(d,0,c),\qquad b_1=(-md,0,0),\qquad b_2=(0,m\gamma d,0).
$$
The signed Gram matrix of Theorem 1097.1 has $Y$ eigenvalue $m^2\gamma^2d^2$ and the block
$$
\begin{pmatrix}
 -sd^2 & -dc\\
 -dc&-c^2
\end{pmatrix}.
$$
The larger eigenvalue $\lambda\ge0$ of this block satisfies $\lambda(\lambda+sd^2+c^2)=m^2d^2c^2$, giving $s\lambda\le m^2c^2$. The case $d=0$ follows directly from $\lambda=0$. The circle formula gives
$$
 E^2=s^2d^2+c^2+s\max(m^2\gamma^2d^2,\lambda)
 \le s\eta^2 d^2+(1+m^2)c^2.
$$
The first term is the exact $w=0$ roof of Theorem 1104.1 and is bounded by $4\Delta(u,0)$. The reference gradient in the actual Bregman loss has zero $Z$ component. Thus, with $H(v)=h(\sqrt v)$,
$$
 \Delta(u,w)-\Delta(u,0)
 =\frac12\int_0^{w^2}[H(u^2+t)-H(m^2u^2+t)]\,dt
 \ge\frac{w^2}2[h(r)-h(mr)].
$$
Here $H'$ is nonnegative and nondecreasing, and the power series for $h(v)-h(mv)$ is nondecreasing in $v\ge0$. Proposition 1106.2 gives $2D^2\le\frac32[h(r)-h(mr)]$, so $(1+m^2)c^2$ is bounded by three times this loss increment. The result extends to pure sources by continuity. For sharpness use the faithful examples with $u=-r$ and $w=0$ from Theorem 1104.1 at zero reference population displacement. Their ratio tends to four by taking $m\uparrow1$ at fixed $r$ and then $r\uparrow1$. At each selected finite pair one may perturb $w$ to a sufficiently small nonzero value since the reference is faithful, the loss is positive and the ratio is continuous. Exact rational matrix replay at $(r,m)=(3/5,25/39)$ checks the supplemental affine identities including the branch trace. $\square$

## 追加锚（本行以下为增补区）

## 1107. Full Bloch ordinary Petz coordinates, a scalar-transfer obstruction and simultaneous collapse

Use natural logarithms, unhalved trace norms and the standard Pauli matrices with $Y_{01}=-i$. The independently audited Theory source is `600e06b53817a4078631085485a272fb3a9f8c95`, including §1106. This section expands the unrestricted source coordinates in the original phase-flag partial-trace experiment. The determinant sign and upper circle envelope remain attributed to §1097; the lower envelope to §1105; the actual entropy Bregman identity to XVIII Theorem 1078.1. The obstruction proved below concerns a specified scalar supporting quadratic. The actual all-source inequality $e^2\le6\Delta$ remains outstanding.

**Theorem 1107.1 (Full-source physical coefficients and branch masses).** Let

$$
B=\frac{I+b\cdot\boldsymbol\sigma}{2},\qquad b=(x,0,t),\quad
x\ge0,\quad x^2+t^2<1,\qquad
A=\frac{I+a\cdot\boldsymbol\sigma}{2},\quad |a|\le1.
$$

Fix $0\le m<1$ and any finite original law with $\pi_j>0$, $\sum_j\pi_j=1$, $|z_j|=1$ and $\sum_j\pi_jz_j=m$. With $V_z=\operatorname{diag}(1,z)$, take

$$
\begin{aligned}
\rho_\pi&=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*,&
\sigma_\pi&=\bigoplus_j\pi_jV_{z_j}BV_{z_j}^*,&
\mathcal N&=\operatorname{Tr}_E,\\
P&=\Phi_m(A),&Q&=\Phi_m(B)>0,&
L&=Q^{-1/2}PQ^{-1/2},\\
T_z&=\sqrt B\,V_z^*LV_z\sqrt B,&
Y_\pi&=\bigoplus_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*.
\end{aligned}
\tag{1107.1}
$$

Here $\Phi_m$ acts on Bloch vectors by $M_m=\operatorname{diag}(m,m,1)$. Put

$$
\begin{gathered}
d=a-b=(d_x,y,d_z),\quad s=1-m^2,\quad
\gamma=\sqrt{1-x^2-t^2},\quad q=(mx,0,t),\quad
\eta=\sqrt{1-m^2x^2-t^2},\\
H=\gamma I_3+\frac{bb^{\mathsf T}}{1+\gamma},\qquad
J=q\cdot M_md=m^2x d_x+t d_z,\\
\ell_0=-\frac{J}{\eta^2},\qquad
\ell=\frac{M_md}{\eta}+\frac{Jq}{\eta^2(1+\eta)}=(j,k,l).
\end{gathered}
\tag{1107.2}
$$

Thus $k=my/\eta$ and $L=(1+\ell_0)I+\ell\cdot\boldsymbol\sigma$. For $z=c+iv$ on the unit circle the exact residual Bloch vector and returned trace are

$$
\begin{aligned}
\operatorname{Bloch}(A-T_z)&=v_0+c v_c+v v_s,\\
v_0&=d-\ell_0b-lHe_z,\\
v_c&=-jHe_x-kHe_y,\qquad
v_s=-kHe_x+jHe_y,\\
\operatorname{Tr}T_z&=1+x\bigl[j(c-m)+kv\bigr].
\end{aligned}
\tag{1107.3}
$$

Both original environmental marginals are $\operatorname{diag}(\pi_j)$. The returned environmental and retained marginals are exactly

$$
\operatorname{diag}\bigl(\pi_j\operatorname{Tr}T_{z_j}\bigr),
\qquad \sum_j\pi_jV_{z_j}T_{z_j}V_{z_j}^*.
$$

Only the total returned trace is fixed: $\sum_j\pi_j\operatorname{Tr}T_{z_j}=1$. No branch normalization is performed.

*Proof.* The positive roots have the explicit expressions

$$
\sqrt B=\frac{(1+\gamma)I+b\cdot\boldsymbol\sigma}{2\sqrt{1+\gamma}},
\qquad
Q^{-1/2}=\frac{(1+\eta)I-q\cdot\boldsymbol\sigma}{\eta\sqrt{1+\eta}}.
$$

Their squares give $B$ and $Q^{-1}$; their eigenvalues are positive. Expanding the second congruence gives (1107.2). For every real $h$,

$$
\sqrt B(h\cdot\boldsymbol\sigma)\sqrt B
=\frac{(b\cdot h)I+(Hh)\cdot\boldsymbol\sigma}{2},\qquad
\sqrt B I\sqrt B=B.
$$

The phase conjugation sends $\ell$ to $(jc+kv,kc-jv,l)$. Also $q\cdot\ell=J/\eta^2=-\ell_0$, so $\ell_0+mxj+tl=0$. These identities prove all of (1107.3), including its trace. Averaging the trace uses $\mathbb Ec=m$, $\mathbb Ev=0$. Equivalently, its sum is $\operatorname{Tr}(QL)=\operatorname{Tr}P=1$. These are finite positive-root identities for every source rank. $\square$

**Proposition 1107.2 (Signed coordinates, rank three and the exact physical envelopes).** For $r=|b|>0$, write

$$
n_b=\frac{(x,0,t)}r,\qquad n_\perp=\frac{(t,0,-x)}r,\qquad
a=Un_b+Vn_\perp+ye_y,\quad U^2+V^2+y^2\le1.
$$

Let

$$
p=He_x=\left(\gamma+\frac{x^2}{1+\gamma},0,\frac{xt}{1+\gamma}\right),
\quad w=|p|=\sqrt{1-t^2},\quad
e_1=p/w,\quad e_2=e_y,\quad e_3=(-p_z,0,p_x)/w.
$$

In this orthonormal basis the coefficient matrix is

$$
N=[v_0\ v_c\ v_s]
=\begin{pmatrix}
A_1&-wj&-wk\\
y&-\gamma k&\gamma j\\
A_3&0&0
\end{pmatrix},\qquad A_1=e_1\cdot v_0,
$$

$$
\boxed{\ A_3=-\frac{Vx}{rw\eta}
 \left[\eta-\gamma+\frac{\gamma s t^2}{1+\eta}\right],\qquad
\det N=-A_3\gamma w(j^2+k^2).\ }
\tag{1107.4}
$$

Define the actual loss and error by

$$
\Delta=D(A\Vert B)-D(P\Vert Q),\qquad
e(\pi)=\sum_j\pi_j\|A-T_{z_j}\|_1.
$$

For the ordered eigenvalues $\lambda_1\ge\lambda_2\ge\lambda_3$ of

$$
G=v_cv_c^{\mathsf T}+v_sv_s^{\mathsf T}-v_0v_0^{\mathsf T},
$$

the exact upper and lower squared envelopes over the original laws are

$$
\boxed{\ E^2:=\max_\pi e(\pi)^2=|v_0+mv_c|^2+s\lambda_1,
\qquad E_{\min}^2:=\min_\pi e(\pi)^2=|v_0+mv_c|^2+s\lambda_2.\ }
\tag{1107.5}
$$

Each extremum is attained by two distinct original phases with positive weights. If $x>0$, $V\ne0$ and $j^2+k^2>0$, then $N$ is invertible, $G$ has inertia $(+,+,-)$, and $E_{\min}>|v_0+mv_c|$.

*Proof.* One has $Hb=b$ and $H^2=\gamma^2I_3+bb^{\mathsf T}$, proving $|p|^2=1-t^2$. In the real $xz$ plane, $\det H=\gamma$, whence

$$
e_3\cdot b=\gamma t/w,\qquad
e_3\cdot(t,0,-x)=-x/w,\qquad e_3\cdot He_z=\gamma/w.
$$

Substitute $d=(U/r-1)b+(V/r)(t,0,-x)+ye_y$ into (1107.2)–(1107.3). The coefficient of $U/r-1$ in $e_3\cdot v_0$ cancels. The remaining term is $A_3$ in (1107.4). The other two columns follow from $He_y=\gamma e_y$. Expansion along the third row gives the determinant. Since $\eta^2-\gamma^2=sx^2$, the bracket in (1107.4) is strictly positive when $x>0$ and $m<1$. Thus the stated hypotheses make $N$ invertible. Sylvester's inertia law applies to $G=N\operatorname{diag}(-1,1,1)N^{\mathsf T}$.

To justify that these vectors compute the full physical trace norm, put $C_0=B^{-1/2}AB^{-1/2}$. The positive unital map

$$
X\longmapsto Q^{-1/2}\Phi_m(\sqrt B X\sqrt B)Q^{-1/2}
$$

sends $C_0$ to $L$. Thus $\lambda_{\min}(C_0)I\le L\le\lambda_{\max}(C_0)I$. On the extremal eigenvectors of $C_0$, the difference $C_0-V_z^*LV_z$ has respectively a nonpositive and a nonnegative Rayleigh value. Its determinant is nonpositive, and congruence gives $\det(A-T_z)\le0$. For a Hermitian qubit matrix $(\tau I+u\cdot\boldsymbol\sigma)/2$ the unhalved norm is $\max(|\tau|,|u|)$; the determinant sign makes it $|u|$. This proves the required norm identification without setting $\tau$ to zero. Apply §1097's upper and §1105's lower circle theorem to obtain (1107.5), including singular $N$ and pure $A$.

For completeness the inherited upper support, when $E>0$, is

$$
S=N^{\mathsf T}N,\quad J_0=\operatorname{diag}(-1,1,1),\quad
C=S-\lambda_1J_0,\quad \bar v=(1,m,0)^{\mathsf T},\qquad
\mathcal L(c,v)=\frac{(1,c,v)C\bar v}{E}.
$$

It majorizes the branch norm and equals $E$ at the mean. In the nonaffine case, $C\bar v\bar v^{\mathsf T}C/E^2-C=hh^{\mathsf T}\ne0$, and the contact chord is $h\cdot(1,c,v)=0$, with endpoints and weights (1097.2). In the affine case any chord through the mean works. If $E=0$, every admissible branch error vanishes. These extrema vary the original experiment's law at fixed $A,B,m$; they assert no compression of a prescribed environment. $\square$

**Proposition 1107.3 (Strict faithful obstruction to scalar-support transfer).** Let $r>0$, $\xi=x/r$, $\zeta=t/r$, $\alpha^2=m^2\xi^2+\zeta^2$ and $R^2=U^2+V^2+y^2$. The exact output radius is

$$
|M_ma|^2=\alpha^2U^2+(m^2\zeta^2+\xi^2)V^2
 -2s\xi\zeta UV+m^2y^2.
\tag{1107.6}
$$

Use $f,h$ of XVIII Theorem 1078.1, namely

$$
f(R)=\tfrac12[(1+R)\log((1+R)/2)+(1-R)\log((1-R)/2)],
\qquad h(R)=\operatorname{atanh}(R)/R,\quad h(0)=1.
$$

Define the scalar radial potential $\mathcal F_\alpha(a)=f(|a|)-f(\alpha|a|)$ and

$$
H_{\rm extra}(a)=f(\alpha|a|)-f(|M_ma|),\qquad
\mathcal B_K(a,b)=K(a)-K(b)-\nabla K(b)\cdot(a-b).
$$

The actual loss decomposes as

$$
\Delta=\mathcal B_{\mathcal F_\alpha}(a,b)+\mathcal B_{H_{\rm extra}}(a,b).
\tag{1107.7}
$$

The direct radial extension of the supporting quadratic in (1104.5) is

$$
Q_{\rm sc}=\frac{1-\alpha^2}{1-\alpha^2r^2}(U-r)^2
 +\left(1+\alpha^2-\frac{2\alpha^2\gamma}{\eta}\right)(V^2+y^2).
\tag{1107.8}
$$

It satisfies $Q_{\rm sc}\le4\mathcal B_{\mathcal F_\alpha}(a,b)$. However, there is no finite constant $C$ such that $Q_{\rm sc}\le C\Delta$ for every physical tuple, even at any fixed $m<1$ and with source, reference and both retained states uniformly faithful.

*Proof.* Expansion of $a=(\xi U+\zeta V,y,\zeta U-\xi V)$ proves (1107.6). The potentials add to $F_m(a)=f(|a|)-f(|M_ma|)$, so XVIII Theorem 1078.1 gives (1107.7). At the reference $(U,V,y)=(r,0,0)$, $H_{\rm extra}=0$ and its only potentially nonzero derivative is

$$
\partial_V H_{\rm extra}=s\xi\zeta r h(\alpha r).
$$

The full Bregman remainder must therefore retain that linear subtraction. On the old plane $V=0$, its value and tangential gradient vanish at the reference, and its values are nonnegative, as used in §1104. The scalar inequality for (1107.8) follows from Lemma 1104.2 by replacing its transverse variable with $\sqrt{V^2+y^2}$; here $\eta^2=1-\alpha^2r^2$.

For an equatorial reference $b=(r,0,0)$, one has $\alpha=m$, $U=a_x$ and $V=-a_z$, and

$$
H_{\rm extra}=f(mR)-f\left(\sqrt{m^2(U^2+y^2)+V^2}\right).
$$

Its value and full gradient at $b$ vanish. Since $f$ strictly increases with nonnegative radius, $\mathcal B_{H_{\rm extra}}=H_{\rm extra}<0$ for $V\ne0$. Hence the nonnegative-remainder transfer in §1104 does not extend to the full source ball.

For unbounded failure, fix $0\le m<1$ and $0<z_*<1$, and take

$$
b_r=(r,0,0),\qquad a_r=(r^2,r^2,z_*),\qquad r\downarrow0.
$$

The reference and retained-reference radii tend to zero; the source and retained-source radii tend to $z_*$. Thus a common positive eigenvalue lower bound exists for all four states at all sufficiently small $r$. All three source coordinates are nonzero. The expansions

$$
\begin{aligned}
F_m(b_r)&=sr^2/2+O_m(r^4),\\
\nabla F_m(b_r)&=(sr+O_m(r^3),0,0),\\
F_m(a_r)&=s h(z_*)r^4+O_{m,z_*}(r^8)
\end{aligned}
$$

follow from the even entropy series at zero and differentiability of $f(\sqrt v)$ at $v=z_*^2$. Consequently

$$
\Delta_r=sr^2/2-sr^3+O_{m,z_*}(r^4)>0,\qquad
Q_{\rm sc}(a_r,b_r)\longrightarrow sz_*^2>0.
\tag{1107.9}
$$

The quotient tends to infinity. This disproves every finite-constant comparison of this scalar quadratic with the actual loss; it does not disprove a bound on the physical roof. $\square$

**Proposition 1107.4 (Exact finite obstruction with its actual physical score).** Take

$$
r=\frac{20}{101},\quad\gamma=\frac{99}{101},\quad
m=\frac{202}{401},\quad q_0=mr=\frac{40}{401},\quad\eta=\frac{399}{401},
\qquad B=\frac{I+rX}{2},\quad
A=\frac{I+\frac1{50}X+\frac1{100}Y+\frac12Z}{2}.
$$

Then $A,B,P,Q$ are faithful, $|a|^2=501/2000$, and all their matrix entries have rational real and imaginary parts. Put $U=1/50$, $y=1/100$, $a_z=1/2$. In standard Bloch coordinates the exact coefficients are

$$
\begin{aligned}
v_0&=((U-r)/\eta^2,\ y,\ a_z(1-\gamma/\eta)),\\
v_c&=(-m(U-r)/\eta^2,\ -m\gamma y/\eta,\ 0),\\
v_s&=(-my/\eta,\ m\gamma(U-r)/\eta^2,\ 0),\\
j&=m(U-r)/\eta^2,\qquad k=my/\eta.
\end{aligned}
\tag{1107.10}
$$

Here $V=-1/2$ and $A_3=(1-\gamma/\eta)/2>0$, so the coefficient matrix has rank three. For the original antipodal law with weights $(603/802,199/802)$, the actual branch traces and returned environmental masses are

$$
\begin{aligned}
(\operatorname{Tr}T_+,\operatorname{Tr}T_-)
 &=\left(\frac{79680901}{80396505},\frac{9173877}{8932945}\right),\\
(\pi_+\operatorname{Tr}T_+,\pi_-\operatorname{Tr}T_-)
 &=\left(\frac{5338620367}{7164221890},\frac{1825601523}{7164221890}\right).
\end{aligned}
\tag{1107.11}
$$

Their sum is one. The actual loss and all-law upper roof obey the strict rational enclosures

$$
\begin{aligned}
0.0122005505457694&<\Delta<0.0122005505457695,\\
0.0240177774187562&<E^2<0.0240177774187563,\\
Q_{\rm sc}&=\frac{12326657451382033}{58031630153378000}>17\Delta,
\qquad E^2<2\Delta.
\end{aligned}
\tag{1107.12}
$$

In particular $E^2/\Delta\approx1.96858$ for this fixture. The scalar comparison $Q_{\rm sc}\le6\Delta$ fails while the physical coefficient-six inequality holds strictly at this tuple.

*Proof and exact certificate.* The identities $r^2+\gamma^2=q_0^2+\eta^2=1$ verify the positive-root parameters. Substitution into (1107.2)–(1107.4) gives (1107.10), and (1107.3) at $z=\pm1$ gives (1107.11). Direct congruence by the displayed positive roots verifies positive branch determinants and negative determinants of $A-T_\pm$. The original retained marginals are $P,Q$; the returned retained marginal is the actual weighted sum in Theorem 1107.1.

Here is an explicit rational procedure for (1107.12). For $0\le v<1$, let

$$
F_N(v)=\sum_{j=1}^N\frac{v^j}{2j(2j-1)},\qquad
H_N(v)=\sum_{j=0}^{N-1}\frac{v^j}{2j+1}.
$$

The positive series give

$$
\begin{aligned}
0\le f(\sqrt v)+\log2-F_N(v)
 &\le\frac{v^{N+1}}{2(N+1)(2N+1)(1-v)},\\
0\le h(\sqrt v)-H_N(v)
 &\le\frac{v^N}{(2N+1)(1-v)}.
\end{aligned}
$$

Use $N=160$ at $R^2=U^2+y^2+a_z^2$, $S^2=m^2(U^2+y^2)+a_z^2$, $r^2$ and $q_0^2$. Signed interval addition in

$$
\Delta=f(R)-f(S)-f(r)+f(q_0)
 -r[h(r)-m^2h(q_0)](U-r)
$$

gives the asserted strict loss interval; the four $\log2$ terms cancel. To check the roof interval without numerical diagonalization, set $b_0=|v_0+mv_c|^2$ and $\mu_\pm=(L_\pm-b_0)/s$, with $L_-=0.0240177774187562$, $L_+=0.0240177774187563$. All principal minors of $\mu_+I-G$ are nonnegative, while at least one principal minor of $\mu_-I-G$ is negative. For a real symmetric matrix this proves $\mu_-<\lambda_1\le\mu_+$. In this fixture $\det(\mu_+I-G)>0$, so the upper endpoint is also strict. All entries and tests are rational. Finally $Q_{\rm sc}>17$ times the upper loss bound and the upper roof bound is less than twice the lower loss bound. This proves (1107.12). The independent local audit implements precisely these finite checks. $\square$

The last fixture supplies no universal coefficient two or four. A separate finite check in the research proof adapts the inherited high-score direction of XVIII §1078.4 and XIX §1096.3: take $p=9/10$, $c=-1/275+i10^{-8}$, $\beta=625/62499$, $\varepsilon=10^{-8}$, $m=3/5$, and

$$
A=\begin{pmatrix}p&c\\\bar c&1-p\end{pmatrix},\qquad
B=\frac1{1+\beta^2+\varepsilon^2}
\begin{pmatrix}\varepsilon^2&\beta\varepsilon\\\beta\varepsilon&1+\beta^2\end{pmatrix}.
$$

For the original fair phases $(3\pm4i)/5$, its actual finite score satisfies $e_{\rm fair}^2/\Delta>101/20$. Indeed $d_0=\sqrt{1+(1-m^2)\beta^2}=62501/62499$ exactly, and the root parameters are $\gamma=2\varepsilon/(1+\beta^2+\varepsilon^2)$ and $\eta=d_0\gamma$. The independent audit verifies the rational rank-three residual, faithfulness, positive altered returned masses summing to one, and this strict score inequality. For the near-unit radii it brackets square roots by integer square root at scale $10^{100}$ and encloses logarithms after reduction to $[1,2]$ by 130 terms of the atanh series with its geometric tail. These give rational bounds for the finite Bregman loss and fair branch norms. This corroborates the inherited failure of an unrestricted four bound; the sharper boundary supremum $K_*>5$ remains attributed to §1097.

**Proposition 1107.5 (Source-rank and diagonal endpoints).** The formulas (1107.2)–(1107.5) require no source eigenvalue floor and hold for every $A\ge0$, including pure $A$. Their denominators depend only on the faithful reference. At a pure source, the actual loss is still the improper positive Bregman integral of XVIII Theorem 1078.1, with $f(1)=0$.

If $x=0$, including $B=I/2$, the coefficients reduce exactly to

$$
v_0=(a_x,a_y,0),\quad v_c=-m(a_x,a_y,0),\quad
v_s=m(-a_y,a_x,0).
$$

Hence $E^2=s(a_x^2+a_y^2)\le2\Delta$ with arbitrary diagonal source drift. If $m=1$, all original phases equal one and $e=\Delta=0$. If $m=0$, $L$ is diagonal, $T_z$ is phase independent, and XVIII Theorem 1078.2 supplies the known coefficient six.

*Proof.* The source-rank statement follows from the polynomial congruences and the determinant argument, which assume only $A\ge0$. For $x=0$ one has $\eta=\gamma$; substitution gives the displayed coefficients. Their signed Gram eigenvalues are $m^2(a_x^2+a_y^2)$, $0$ and $-s(a_x^2+a_y^2)$, yielding the roof. Here $F_m(b)=0$ and $\nabla F_m(b)=0$, so the actual loss is $F_m(a)$. Since $d f(\sqrt v)/dv=h(\sqrt v)/2\ge1/2$,

$$
\Delta=f\left(\sqrt{a_z^2+a_x^2+a_y^2}\right)
 -f\left(\sqrt{a_z^2+m^2(a_x^2+a_y^2)}\right)
 \ge\frac{s}{2}(a_x^2+a_y^2).
$$

The other phase endpoints follow directly from the original mean constraint and return formula. At an exactly singular qubit conditional reference, finite supported relative entropy forces $A=B$; its supported ordinary return is then the reference, and $e=\Delta=0$. A rank-one retained reference is handled by its support inverse. These endpoint values do not define the loss of a sequence whose two individual relative entropies diverge at the limiting tuple. $\square$

**Theorem 1107.6 (An explicit simultaneous full-source collapse without a spectral floor).** For $n\ge2$ set

$$
\begin{gathered}
\gamma=1/n,\quad r=\sqrt{1-\gamma^2},\quad t=3/5,\quad
x=\sqrt{r^2-t^2},\quad b=(x,0,t),\\
s=\gamma^6,\quad m=\sqrt{1-s},\quad
a=-b+\gamma^{10}\frac{(t,0,-x)}r+\gamma^{10}e_y.
\end{gathered}
\tag{1107.13}
$$

Use the original fair phases $m\pm i\sqrt s$, with weights $1/2$. Every finite source, reference and retained state is faithful, $U=-r$, $V=y=\gamma^{10}\ne0$, and their four smallest eigenvalues satisfy

$$
\lambda_{\min}(A)\sim\lambda_{\min}(B)
\sim\lambda_{\min}(P)\sim\lambda_{\min}(Q)\sim\gamma^2/4.
$$

For the actual finite-tuple loss and error,

$$
\boxed{\ \Delta_n\sim\frac{16}{25}\gamma^4\longrightarrow0^+,
\qquad e_{{\rm fair},n}^2\sim\frac{64}{25}\gamma^4,
\qquad \frac{e_{{\rm fair},n}^2}{\Delta_n}\longrightarrow4.\ }
\tag{1107.14}
$$

*Proof.* Orthogonality gives $|a|^2=r^2+2\gamma^{20}<1$, since $2\gamma^{18}<1$. Also $x^2=16/25-\gamma^2\ge39/100>0$ for $n\ge2$. With $q_0=|M_mb|$,

$$
q_0^2=r^2-sx^2,\qquad \eta^2=\gamma^2+\gamma^6x^2.
$$

The four squared-radius gaps are $\gamma^2$, $\gamma^2-2\gamma^{20}$, $\eta^2$ and

$$
1-|M_ma|^2=\gamma^2-2\gamma^{20}
 +\gamma^6\left[\left(-x+\gamma^{10}t/r\right)^2+\gamma^{20}\right].
$$

They are all positive and asymptotic to $\gamma^2$. The identity $\lambda_{\min}((I+u\cdot\boldsymbol\sigma)/2)=(1-|u|^2)/[2(1+|u|)]$ proves the eigenvalue assertions.

First use the opposite source $a^{(0)}=-b$ with the same reference and fair phases. The exact plane formulas of §1104, or direct substitution into (1107.3), give

$$
\Delta^{(0)}=2[r^2h(r)-q_0^2h(q_0)],\qquad
(e^{(0)}_{\rm fair})^2=\frac{4sx^2}{\gamma^2+sx^2}.
\tag{1107.15}
$$

To make the remainder uniform along the specified simultaneous rates, put $H_0(v)=h(\sqrt v)$, $g(v)=vH_0(v)$ and $\delta=sx^2$. Then

$$
2g'(v)=H_0(v)+(1-v)^{-1},\qquad
g''(v)=\tfrac12H_0'(v)+\tfrac12(1-v)^{-2}.
$$

The positive series gives $0\le H_0'(v)\le[2(1-v)]^{-1}$. On the entire interval $q_0^2\le v\le r^2$, therefore,

$$
0\le g''(v)\le\frac{3}{4\gamma^4}.
$$

Taylor's theorem consequently gives the explicit finite bound

$$
\left|\Delta^{(0)}-\delta[h(r)+\gamma^{-2}]\right|
 \le\frac{3\delta^2}{4\gamma^4}.
$$

Since $h(r)=O(\log(1/\gamma))$, $\delta=\gamma^6x^2$ and $x\to4/5$, this proves

$$
\Delta^{(0)}=x^2\gamma^4+x^2\gamma^6h(r)+O(\gamma^8)
 \sim x^2\gamma^4,\qquad
(e^{(0)}_{\rm fair})^2=\frac{4x^2\gamma^4}{1+\gamma^4x^2}
 \sim4x^2\gamma^4.
$$

It remains to control the perturbation at the same collapsing reference. The preparation $\mathcal E_\pi(A)=\bigoplus_j\pi_jV_{z_j}AV_{z_j}^*$, partial trace, and ordinary Petz map $\mathcal R_\sigma$ are CPTP for every finite $n$. In particular $\operatorname{Tr}\mathcal R_\sigma(X)=\operatorname{Tr}(Q^{-1/2}XQ^{-1/2}Q)=\operatorname{Tr}X$, even when $Q$ has a very small eigenvalue. Trace-norm contractivity yields

$$
|e_{\rm fair}(a)-e_{\rm fair}(a^{(0)})|
 \le2\|A-A^{(0)}\|_1=2\sqrt2\,\gamma^{10}.
\tag{1107.16}
$$

This estimate uses the whole physical map; it introduces no inverse-eigenvalue factor. On the source segment $a_\theta=-b+\theta\gamma^{10}(n_\perp+e_y)$, one has

$$
1-|a_\theta|^2\ge\gamma^2-2\gamma^{20}\ge\gamma^2/2,
\qquad |M_ma_\theta|\le|a_\theta|.
$$

For $F_m(a)=f(|a|)-f(|M_ma|)$ its gradient is $h(|a|)a-h(|M_ma|)M_m^2a$. Its norm on this segment and at $b$ is $O(\log(1/\gamma))$, uniformly along the family. Integrating the difference of this gradient and $\nabla F_m(b)$ along the segment bounds the change in the actual Bregman loss by

$$
|\Delta_n-\Delta^{(0)}|=O(\gamma^{10}\log(1/\gamma))=o(\gamma^4).
$$

Equation (1107.16) similarly gives $e_{{\rm fair},n}^2-(e^{(0)}_{\rm fair})^2=O(\gamma^{12})$. These estimates prove (1107.14), including eventual strict positivity of the loss. In fact XVIII Theorem 1078.1 gives strict positivity at every finite $n$, since $x>0$ and $a\ne b$. The actual returned branch traces are exactly $1\pm mx\gamma^{13}/\eta$; their masses are half these values and sum to one. Thus no normalization or singular-limit entropy substitution enters the proof. $\square$

**Outstanding physical inequality and scope.** With the coefficients of Theorem 1107.1, the all-source coefficient-six target is exactly

$$
6\mathcal B_{F_m}(a,b)\ \mathrel{\stackrel{?}{\ge}}
|v_0+mv_c|^2+s\sup_{|n|=1}
\left[(n\cdot v_c)^2+(n\cdot v_s)^2-(n\cdot v_0)^2\right].
$$

Proposition 1107.3 rules out only the displayed scalar-transfer mechanism. It supplies no counterexample to this actual inequality, which remains open here. The arbitrary-channel $C(2)=6$ problem remains separate.

Theorem 1107.1 and (1107.4) evaluate the full-source coefficients of the inherited circle theorems. In particular $V\ne0$ is an independent real displacement absent from §1104's source plane. Section 1106.1 already treats the equatorial disk $U=r$ with imaginary and population displacements; §1106.4 treats real sources with $y=0$ and $|U|\ge r$. The faithful counterexample path above has $U=r^2<r$ and all three coordinates nonzero. Its failed scalar quadratic is not the valid anisotropic supporting quadratic in (1106.2). The simultaneous tilted, opposite-source family (1107.13) is a specified joint-rate extension of §1104.3's ordered sharpness construction, distinct from §1106.3's equatorial displacement family. It proves an attained lower example approaching four, not an upper bound on all sources.

The full-coordinate formulas, physical masses, scalar-transfer obstruction and joint-collapse family originate in `complex-phase-mps-20261210/petz-full-bloch/proof.txt`, dated 10 December 2026, initially based on Theory `4b377cb8d7a324708a75c71b8180b118f9c814d3`. This append independently checks them against the fixed source through §1106 and supplies the uniform remainder estimates above. The original proof and its replay were treated as read-only during this audit. The local `audit.py` and `audit-output.txt` provide independent exact algebra and rational finite certificates. These are ordinary mathematical results; no Lean build, ingestion, formal acceptance or publication is claimed.

## 追加锚（本行以下为增补区）

## 1108. Matched one-copy ordinary Petz risk with different collective risks and exponents

Use natural logarithms, unhalved trace norms and equal priors. This append is audited against Theory source `7d5db07d93915abc55faa0bcd920ad5dcbac8893`. The physical carrier, rank-one collective risk formula and attaining effects are inherited from Theorems 1098.1–1098.2; the faithful exponent uses the quantum Chernoff theorem cited in §1098. Copies are iid within each fixed experiment.

Keep the finite faithful reference and mean of (1098.15):

$$
B=\frac1{115}\begin{pmatrix}81&45\\45&34\end{pmatrix},\qquad
Q=\frac1{115}\begin{pmatrix}81&27\\27&34\end{pmatrix},\qquad m=3/5.
$$

Write $A_\delta=\operatorname{diag}(1-\delta,\delta)$, $V_z=\operatorname{diag}(1,z)$ and $K_z=B^{1/2}V_z^*Q^{-1/2}$. For six labelled phases with mean $m$, the actual partial-trace experiment is

$$
\rho_\delta=\bigoplus_{j=1}^6\frac16V_{z_j}A_\delta V_{z_j}^*,\qquad
\sigma=\bigoplus_{j=1}^6\frac16V_{z_j}BV_{z_j}^*,\qquad
Y_\delta=\bigoplus_{j=1}^6\frac16V_{z_j}T_{\delta,z_j}V_{z_j}^*,\quad
T_{\delta,z}=K_zA_\delta K_z^*.
\tag{1108.1}
$$

Here $Y_\delta$ is the ordinary Petz return of the retained source $A_\delta$ for the actual reference $\sigma$ and channel $\operatorname{Tr}_E$. No branch is normalized separately.

**Theorem 1108.1 (One fixed pair at every finite copy number, and faithful finite-set continuation).** There are two assignments of phases to these same six flags, each of weight exactly $1/6$, such that at $\delta=0$ their optimal source-versus-own-return risks satisfy

$$
R_1=\widetilde R_1,\qquad
R_N\ne\widetilde R_N\quad\text{for every integer }N\ge2,\qquad
\xi\ne\widetilde\xi,\quad
\xi=\lim_{N\to\infty}-N^{-1}\log R_N.
\tag{1108.2}
$$

Both experiments have the same source $I_6/6\otimes A_0$, retained pair $A_0,Q$, strictly positive true entropy loss, original source/reference environmental marginals $I_6/6$, and full reference spectrum. The pair is chosen once, independently of $N$. No direction of the finite-$N$ inequalities is asserted.

For any specified finite $\mathcal F\subset\{2,3,\ldots\}$, these assignments admit continuations to all sufficiently small $\delta>0$ for which (1108.1) is faithful, the one-copy risks remain exactly matched at their common rank-one value, every inequality with $N\in\mathcal F$ persists, and the exponents remain different. At each $\delta$ the retained pair, positive loss, original six weights and reference spectrum are still common to the two experiments. This faithful assertion is for each prescribed finite set, not simultaneously all $N$.

*Proof.* At $\delta=0$, use the actual vector and affine data of (1098.17):

$$
\begin{gathered}
w_z=\frac1{65\sqrt{205}}\begin{pmatrix}948-135\bar z\\395-183\bar z\end{pmatrix},\qquad
a(x)=\|w_z\|^2=\frac{1106443-400530x}{866125},\quad x=\Re z,\\
o(x)=|\langle0,w_z\rangle|^2=Ra(x)+b,\qquad
R=\frac{108}{169},\quad b=\frac{209853}{866125},\quad q=R+b=\frac{763353}{866125},\\
L=\frac{4177}{5125}<1<U=\frac{8917}{5125},\qquad
x(a)=\frac{1106443-866125a}{400530}.
\end{gathered}
\tag{1108.3}
$$

Every triple $\mathbf a=(a_1,a_2,a_3)\in(L,U)^3$ of mean one gives six phases $z_{i,\pm}=x(a_i)\pm i\sqrt{1-x(a_i)^2}$, on separate labels of weight $1/6$. Their complex mean is exactly $m$. At these interior phases $0<o(a)<a$, since both components of $w_z$ have nonzero imaginary parts. Both original environmental marginals are $I_6/6$, and the reference spectrum is $\{(115\pm\sqrt{10309})/1380\}$, each eigenvalue repeated six times. The common loss is

$$
\Delta_\delta=D(A_\delta\Vert B)-D(A_\delta\Vert Q)
=\operatorname{Tr}A_\delta(\log Q-\log B).
\tag{1108.4}
$$

It is independent of the assignment. At zero it is strictly positive by the positive resolvent integral (1098.18), and hence it remains positive for small $\delta$. The common value may change with $\delta$; equality between the two experiments is exact at each $\delta$.

Put

$$
g(a)=\sqrt{(1+a)^2-4(Ra+b)},\quad
f_s(a)=(Ra+b)a^{-s},\quad
M_s(\mathbf a)=\frac13\sum_{i=1}^3f_s(a_i),\quad
C(\mathbf a)=\min_{0\le s\le1}M_s(\mathbf a).
$$

Theorem 1098.2 gives $R_1=1/2-\sum_i g(a_i)/12$ and $\xi=-\log C$. These are the whole physical experiments with their actual branch traces.

First consider $\mathbf a^\epsilon=(1-\epsilon,1,1+\epsilon)$. Uniformly in $s\in[0,1]$, Taylor expansion gives

$$
M_s(\mathbf a^\epsilon)=q+\frac{\epsilon^2}{3}f_s''(1)+O(\epsilon^4),\qquad
f_s''(1)=s\{qs-(R-b)\}.
$$

The unique minimizer of the last quadratic is $s_0=(R-b)/(2q)=38183/169634\in(0,1)$. Uniform convergence of $3(M_s-q)/\epsilon^2$ to this quadratic implies that all minimizing powers tend to $s_0$. For $\epsilon>0$,

$$
\partial_s^2M_s=\frac13\sum_i o(a_i)a_i^{-s}(\log a_i)^2>0.
$$

Consequently, for all sufficiently small positive $\epsilon$, the minimizer $s_\epsilon$ is unique and interior. The analytic implicit function theorem makes the minimizing power and $C$ real analytic near $\mathbf a^\epsilon$, with $\partial_{a_i}C=f_{s_\epsilon}'(a_i)/3$ there.

For smooth $h,k$, subtracting the central column in the following determinant gives the central-difference identity

$$
\lim_{\epsilon\downarrow0}\epsilon^{-3}
\det\begin{pmatrix}
1&1&1\\
h(1-\epsilon)&h(1)&h(1+\epsilon)\\
k(1-\epsilon)&k(1)&k(1+\epsilon)
\end{pmatrix}
=h'(1)k''(1)-h''(1)k'(1).
\tag{1108.5}
$$

The same limit holds for smoothly varying families with uniformly bounded Taylor remainders and convergent derivatives. Apply it to $h=g'$ and $k=f_{s_\epsilon}'$. Exact differentiation gives

$$
\begin{gathered}
g''(1)g(1)^3=4\{R(1-R)-b\}=-\frac{6806628}{146375125},\qquad
\frac{g'''(1)}{g''(1)}=-\frac{937875}{205544},\\
f_{s_0}''(1)=-\frac{13121473401}{293848496500},\qquad
\frac{f_{s_0}'''(1)}{f_{s_0}''(1)}=\frac{1756261467}{6477135022}.
\end{gathered}
\tag{1108.6}
$$

Thus the limiting determinant is $g''(1)f_{s_0}''(1)\{f_{s_0}'''(1)/f_{s_0}''(1)-g'''(1)/g''(1)\}\ne0$. Uniformity follows from analyticity of $f_s(a)$ on a compact neighborhood with $a>0$; it does not require differentiating $s_\epsilon$ at zero.

To obtain all finite copy numbers for the same pair, define

$$
G_N(a_1,\ldots,a_N)=\sqrt{\left(1+\prod_j a_j\right)^2-4\prod_j(Ra_j+b)},\qquad
J_N(\mathbf a)=3^{-N}\sum_{i_1,\ldots,i_N=1}^3G_N(a_{i_1},\ldots,a_{i_N}).
$$

By (1098.4), $R_N=1/2-J_N/4$ on the mean-one plane. Choose a fixed interval $I$ around one contained in $(L,U)$. For every finite $N$, $G_N$ is real analytic on $I^N$: with $t=\prod a_j$ and $j=\prod o(a_j)$, one has $0<j<t$ and radicand $(1-t)^2+4(t-j)>0$. Hence every $J_N$ is analytic on the same triple domain $I^3$.

At $\mathbf a^\epsilon$, symmetry gives

$$
\partial_{a_i}J_N=\frac N3 U_{N,\epsilon}(a_i),\qquad
U_{N,\epsilon}(a)=\mathbb E\,\partial_1G_N(a,A_2,\ldots,A_N),
$$

where the other $A_j$ are independent uniform choices from $\mathbf a^\epsilon$. As $\epsilon\to0$, the derivatives in $a$ converge locally to those of $H_N'(a)$, where

$$
c=q^{N-1},\qquad H_N(a)=G_N(a,1,\ldots,1)=\sqrt{(1+a)^2-4c(Ra+b)}.
$$

For $N\ge2$, exact algebra gives

$$
\begin{aligned}
H_N''(1)H_N(1)^3&=4c(R-b-cR^2)>0,&
R-b-qR^2&=\frac{36446103}{989495845}>0,\\
\frac{H_N'''(1)}{H_N''(1)}&=-\frac{3(1-cR)}{2(1-cq)},&
(1-cR)(1-q)-(1-R)(1-cq)&=-b(1-c)\ne0.
\end{aligned}
\tag{1108.7}
$$

The positivity uses $0<c\le q<1$. Thus (1108.5), now with $k=U_{N,\epsilon}$, has nonzero limit $g''(1)H_N''(1)\{H_N'''(1)/H_N''(1)-g'''(1)/g''(1)\}$. For each fixed $N$, the corresponding determinant is analytic in $\epsilon$ on one common small interval and is not identically zero, so its zeros there are discrete and countable. Choose one $\epsilon$ outside the countable union of these zero sets for all $N\ge2$, also small enough that the Chernoff determinant is nonzero. No estimate uniform in $N$ is needed.

Let $\mu=\sum a_i/3$ and $G=\sum g(a_i)/3$. The analytic map $(\mu,G,C)$ has invertible derivative at this selected triple. Its local inverse gives a connected analytic curve $\gamma(t)$ with $\mu=1$, $G=G(\mathbf a^\epsilon)$ and $C=C(\mathbf a^\epsilon)+t$. Every $J_N\circ\gamma$ has nonzero derivative at zero by its determinant, so the zeros of $J_N(\gamma(t))-J_N(\gamma(0))$ form a discrete countable set. Choose a single sufficiently small nonzero $t$ outside their countable union. The two triples $\gamma(0),\gamma(t)$ prove (1108.2). The attaining tests are exactly §1098.2's original-flag readout followed by each block's positive spectral projection, with rotations restored. A strict risk difference also excludes mutual exact CPTP simulation of the two binary experiments, since tensorized simulations would preserve their optimal risks.

For faithful continuation, retain $a$ only as the phase coordinate in (1108.3); the actual branch traces are now $\operatorname{Tr}T_{\delta,z}$, not $a$. At either selected triple,

$$
\det(A_0-T_{0,z})=-(a-o)<0.
$$

This sign persists locally. Therefore $\|A_\delta-T_{\delta,z}\|_1=\sqrt{[\operatorname{Tr}(A_\delta-T_{\delta,z})]^2-4\det(A_\delta-T_{\delta,z})}$ is analytic there, including at zero. Define its original six-flag average as $G_\delta(\mathbf a)$; conjugate branches have equal norms and $G_0=G$. The gradients of $\mu,G$ are independent at both selected triples, shrinking the curve neighborhood if necessary. The implicit function theorem adjusts each triple with $\delta$ so that $\mu=1$ and $G_\delta=G(\mathbf a^\epsilon)$ exactly. All phases remain interior, and every original weight remains $1/6$. The matrices $K_z$ are invertible, so both sources and returns are faithful for $0<\delta<1$.

It remains to justify continuity of the minimized Chernoff value despite the endpoint support change. The physical objective is

$$
C_\delta(s)=\frac16\sum_j\operatorname{Tr}(A_\delta^sT_{\delta,z_j(\delta)}^{1-s}),\qquad 0\le s\le1.
$$

Use $X^0=\mathbf1_{\operatorname{supp}X}$. Its endpoints are one for $\delta>0$, whereas the rank-one endpoints are supported overlaps. In each nonnegative double spectral expansion retain the term

$$
(1-\delta)^s\lambda_{\delta,j}^{1-s}\langle0,\Pi_{\delta,j}0\rangle,
$$

where $\lambda_{\delta,j}$ and $\Pi_{\delta,j}$ are the top return eigenvalue and projection. They converge to $a_j>0$ and $|w_{z_j}\rangle\langle w_{z_j}|/a_j$. This retained term converges uniformly for $s\in[0,1]$ to $o_j a_j^{-s}$, giving $\liminf\min_s C_\delta(s)\ge C(\mathbf a)$. Evaluation at the fixed, strictly interior rank-one minimizing power gives the reverse upper limit by continuity of positive fractional matrix powers. Thus the minima converge for both experiments, and their strict exponent gap persists. The quantum Chernoff theorem identifies these with the optimum over all collective effects. Ordinary tensor trace-norm continuity preserves any prescribed finite collection of strict risk inequalities. Equation (1108.4) supplies the exact common positive loss throughout. This proves the faithful assertion. $\square$

**Attribution, overlap and replay.** The supplied `complex-phase-mps-20261210/petz-matched-helstrom/proof.txt`, dated 10 December 2026, is the source of the matched-risk determinant construction, analytic countable avoidance and faithful finite-set continuation. This append independently audits those arguments. The physical affine carrier and exact finite-reference coefficients retain attribution to §1098.1 and §1098.5; the full collective risk, elementary rank-one exponent and attaining effects to §1098.2; the faithful Chernoff input and endpoint method to §1098.6 and its cited literature.

Section 1099 gives exact-loss critical limits and a three-common-flag fair/antipodal realization; its finite witness has a strict one-copy gap by strict curvature and does not impose the present matching. [Yang, Corollary 10.4](YANG_FIXED_CHANNEL_SPLIT_ISING.md#10-exact-collective-decisions-on-the-joint-and-retained-algebras) already proves equal one-copy risk and a directed strict gap at every larger copy number for resolved/merged reference-strength experiments. Likewise [Wu continuation III, Propositions 99.1–99.2](ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#99-operational-statistics-of-the-same-faithful-curved-endpoint-pair) already supplies one-copy equality, a two-copy gap and a strict exponent gap for spectator-resolved source hypotheses. Neither compares these six-flag source-versus-own-ordinary-Petz-return experiments at the same true loss, original marginals and full reference spectrum. Section 1105 gives the one-copy risk interval, not this simultaneous collective separation. No exact overlap with the present combined assertion was identified in the pinned Theory corpus; no general novelty claim for matched-one-copy testing is made.

The local command `python3 -B replay.py` records exact rational and symbolic checks in `replay-output.txt`: the physical matrix/vector data, affine phase inversion, minimizing quadratic, determinant coefficient and the parameterized identities (1108.7). These are algebra checks; the analytic minimization, both countable choices and the faithful quantifiers rest on the proof above. Any optional finite numerical illustration is explicitly separate from those quantifiers. This is an ordinary mathematical append; no build, Lean validation, ingestion or publication is claimed.

## 追加锚（本行以下为增补区）
