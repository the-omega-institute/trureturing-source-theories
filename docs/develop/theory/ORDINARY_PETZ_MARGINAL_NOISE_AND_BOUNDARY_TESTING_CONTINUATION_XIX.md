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
