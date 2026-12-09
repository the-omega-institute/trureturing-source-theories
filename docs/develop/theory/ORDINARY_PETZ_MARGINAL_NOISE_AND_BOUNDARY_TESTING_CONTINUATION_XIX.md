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
