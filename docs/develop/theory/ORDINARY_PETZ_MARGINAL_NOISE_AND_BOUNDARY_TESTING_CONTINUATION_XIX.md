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
