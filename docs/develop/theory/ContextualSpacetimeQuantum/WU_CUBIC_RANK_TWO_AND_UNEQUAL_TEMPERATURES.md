# Wu’s cubic inequality near the tracial-spectator rank-two orbit

## 1. Relation to the reference and control volume

This continuation starts from §32D of the reference and control volume, which treats the repeated-middle spectrum and exhibits a tilted rank-two projection in Remark 32.9. Here the repeated zero level is at the bottom of the spectrum. The rank-two estimate holds for every finite cold ratio, and its strict margin gives an explicit full-rank region with unequal temperatures. [Predecessor volume, §32D][prior]

The manuscript is ordinary mathematical reference material in the theory-volume-template’s `generic-v1` format. Subsequent additions belong after the final append anchor. The two proofs and the exact replay are given below. §5 records proof credit, the independent review and the scope of the existing Lean artifacts.

## 2. Wu’s two-mode CAR normalization

**Definition 2.1 (physical operator deficit).** Use the anticommutation sign $\varepsilon_{12}=-1$. In tensor order spectator then cold, with occupation order $00,01,10,11$, set

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_s=e\otimes I,\quad J_c=Z\otimes e,\quad
P_0=I\otimes |0\rangle\langle0|,\quad P_1=I-P_0,\\
1<R<\infty,\quad 1\le r\le R,\quad (t_c,t_s)=(R,r),\quad
a_t=\frac1{1+t^3},\quad b_t=t^3a_t=1-a_t,\quad
d_t=\operatorname{diag}(a_t,b_t),\quad D_r=d_r\otimes d_R.
\end{gathered}
$$

The Gibbs ratios are $\mu_c^4=R^3$ and $\mu_s^4=r^3$. The actual cap is $\beta=\max(3\log R,3\log r)=3\log R$. Wu’s coefficient at $s=3$ and $s'=3/2$ is

$$
\alpha=\alpha_3^*(\beta)
=\frac{3(3/2)\sinh(\beta/6)\sinh(\beta/3)}{\beta\sinh(\beta/2)}
=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\qquad
\eta=\alpha\beta=\frac94\frac{R^2-1}{R^2+R+1}.
$$

Set $S=D_r^{1/6}$, $M=SXS$ and $T=\operatorname{Tr}M^3$. All traces are ordinary and unnormalized, including the partial trace used below. Faithfulness of $D_r$ makes the sandwich a bijection on positive semidefinite matrices and on positive definite matrices. Use the continuous convention $0\log 0=0$. For $T>0$ the entropy is $T$ times the relative entropy of $M^3/T$ with respect to $D_r$. With $\{A,B\}=AB+BA$ and $\dagger$ denoting adjoint, the positive generator and the original deficit are

$$
\begin{aligned}
K_J(X)&=\tfrac12\{J^\dagger J,X\}-J^\dagger XJ,\\
\mathcal L_j&=2a_{t_j}K_{J_j}+2b_{t_j}K_{J_j^\dagger},\qquad
\mathcal L=\mathcal L_c+\mathcal L_s,\\
H_{D_r}(M)&=\operatorname{Tr}(M^3\log M^3)-T\log T
                   -\operatorname{Tr}(M^3\log D_r),\\
\Delta_r(M)&=\frac98\operatorname{Tr}\bigl(M^2 S\mathcal L(X)S\bigr)
                         -\alpha H_{D_r}(M).
\end{aligned}
$$

These are the symmetric embedding, generator, entropy and energy conventions of Wu v1. The prefactor is $ss'/4=9/8$. [Wu v1, Theorem 3.1 and equations (2.2), (2.4), (3.5), (3.15)–(3.17), (3.20)–(3.27), (3.54)–(3.55)][wu]

**Proposition 2.2 (directed spectral energy).** In an arbitrary complex orthonormal eigenframe $(v_i)$ of $M$ with eigenvalues $(\lambda_i)$, define

$$
w_{ik}^j=|\langle v_i,J_j v_k\rangle|^2,\qquad
C_t(x,y)=\frac{9}{4(1+t^3)}(tx-y)^2(tx+y).
$$

Here $i$ is the target and $k$ the source. The energy of mode $j$ is $E_{t_j}^j=\sum_{i,k}C_{t_j}(\lambda_i,\lambda_k)w_{ik}^j$, with $\sum_{i,k}w_{ik}^j=\operatorname{Tr}(J_j^\dagger J_j)=2$. At fixed $M$ and frame the cold energy is independent of $r$.

**Proof.** In Wu’s Wick order, cold then spectator, the normalized creators are $I\otimes e^\dagger$ and $e^\dagger\otimes Z$. The last-mode semigroup acts on the spectator with jump $J_s$. For the preceding mode, conjugating the untwisted cold jump by $W=\operatorname{diag}(I,Z)$ gives $J_c$. This realizes Wu’s two local generators in the same matrix algebra.

For the jump $J=J_j$ at ratio $t=t_j$, let $N=J^\dagger J$ and $P=JJ^\dagger$. Both occupancy projections commute with $S$. Since the unchanged mode cancels in the Gibbs eigenvalue ratio,

$$
D_r J D_r^{-1}=t^{-3}J,\qquad
SJS^{-1}=t^{-1/2}J,\qquad SJ^\dagger S^{-1}=t^{1/2}J^\dagger .
$$

Consequently

$$
S\mathcal L_j(S^{-1}MS^{-1})S
=a_t\{N,M\}+b_t\{P,M\}-2a_t tJ^\dagger MJ-2b_t t^{-1}JMJ^\dagger.
$$

Taking $\frac98\operatorname{Tr}$ against $M^2$ gives the coefficient of each directed weight at $x=\lambda_i$ and $y=\lambda_k$,

$$
\frac94\bigl(b_t x^3+a_t y^3-a_t txy^2-b_t t^{-1}x^2y\bigr)
=\frac{9}{4(1+t^3)}\bigl(t^3x^3+y^3-t^2x^2y-txy^2\bigr)=C_t(x,y).
$$

Both gains occur in this coefficient. The unchanged mode also cancels from this transported operator identity. [Independent operator derivation][review]

## 3. Tracial-spectator rank-two baseline

**Theorem 3.1 (strict rank-two margin).** Let $r=1$, $1<R<\infty$ and $M$ have spectrum $(0,0,m,h)$ with $0\le m\le h$ and $h>0$. For every complex eigenframe,

$$
\frac{\Delta_1(M)}{T}>
\begin{cases}
1/200 & 1<R\le4,\\
199/80000 & 4<R\le5,\\
R^{-3} & R>5.
\end{cases}
\tag{1}
$$

Write $\delta(R)$ for the displayed piecewise margin. The proof also gives the middle bound at $R=4$ and the last bound at $R=5$.

**Proof (compression and entropy).** At $r=1$, $D_1=(I/2)\otimes d_R$. Write $E_s=E_1^s$, $E_c=E_R^c$ and put

$$
f(M)=\operatorname{Tr}(M^3\log M^3)-T\log(T/2),\qquad
\Delta_1(M)=E_s+E_c+\alpha\operatorname{Tr}[M^3(I\otimes\log d_R)]-\alpha f(M).
\tag{2}
$$

Put $A=M^{3/2}$, with two possibly nonzero eigenvalues $a=h^{3/2}$ and $b=m^{3/2}$. Set $Q=(\operatorname{Tr}_s A)/2$, $C=I\otimes Q$ and $H=A-C$, where $\operatorname{Tr}_s$ traces out the spectator. Let $\nu\ge\mu\ge0$ be the eigenvalues of $Q$ and set

$$
\ell=\frac{(a-b)^2}{2},\qquad d=4\nu\mu,\qquad T=a^2+b^2,\qquad
\nu+\mu=\frac{a+b}{2}.
$$

The partial-trace projection is orthogonal in the Hilbert–Schmidt inner product. Also $4\nu\mu\le(\nu+\mu)^2=(T-\ell)/2$. Thus

$$
\|H\|_2^2=T-2(\nu^2+\mu^2)=\ell+d,\qquad 0\le d\le\frac{T-\ell}{2}.
\tag{3}
$$

Integral Cauchy–Schwarz applied to $(3/2)\sqrt z$ gives $(u^{3/2}-v^{3/2})^2\le(9/8)(u-v)^2(u+v)$ for nonnegative $u,v$. Each cubic cell therefore bounds the corresponding square-root cell from below,

$$
C_t(x,y)\ge\frac{2}{1+t^3}\bigl(t^{3/2}x^{3/2}-y^{3/2}\bigr)^2.
$$

At $t=1$ the sum of these lower bounds is $\operatorname{Tr}[A L_s^0(A)]$, where $L_s^0(B)=B-J_s BJ_s^\dagger-J_s^\dagger BJ_s$. The spectator Pauli components $I,\sigma_x,\sigma_y,Z$, tensored with any cold matrix, have eigenvalues $0,1,1,2$, respectively. Thus $E_s\ge\ell+d$. The bound on $\operatorname{Tr}[A L_s^0(A)]$ is attained for any $a,b$ by $A=A_s\otimes|q\rangle\langle q|$ with $A_s$ having equatorial eigenlines and eigenvalues $a,b$, and any unit cold vector $q$. For this $A$, $d=0$ and $H$ has spectator degree one.

Let $p=b^2/T$, $w=1-2p$ and $s_0=2\ell/T=1-\sqrt{1-w^2}$. The spectral entropy is $f(M)/T=D_{\rm rel}(p\Vert 1/2)$, the binary relative entropy. For $0\le w\le1$,

$$
D_{\rm rel}(p\Vert 1/2)\le s_0-s_0^2/6,\qquad
D_{\rm rel}(p\Vert 1/2)\le(7/10)w^2.
\tag{4}
$$

For the first estimate, the two derivatives in $w<1$ are $\operatorname{atanh}w$ and $w[1/3+2/(3\sqrt{1-w^2})]$, respectively. Both series have linear coefficient one. For $n\ge1$ the coefficient comparison is $(2/3)\binom{2n}{n}/4^n\ge1/(2n+1)$, since $(2n+1)\binom{2n}{n}/4^n$ starts at $3/2$ and increases by the factor $(2n+3)/(2n+2)$. Both functions vanish at zero. For the second estimate, integrating the $\operatorname{atanh}$ series gives nonnegative coefficients summing to $\log2$ at $w=1$. Its logarithm series with argument $1/3$ and geometric tail after the first term give $\log2\le25/36<7/10$. Continuity includes $w=1$. In terms of $\ell$,

$$
f(M)\le 2\ell-\frac{2\ell^2}{3T},\qquad
\frac{f(M)}T\le\frac{14}{5}\frac{\ell}T\left(1-\frac{\ell}T\right).
\tag{5}
$$

**Proof (quadratic comparison on the same frame).** For real $c,q$ and $K>0$, define

$$
k(B)=c\operatorname{Tr}B^2+q\operatorname{Tr}(B^2P_0)
       -K\operatorname{Tr}(B J_c B J_c^\dagger),\qquad
k_*=c-\frac{(K-q)^2}{4K}.
$$

Then $k(A)=k(C)+k(H)$. The mixed terms vanish by $\operatorname{Tr}_s H=0$ and invariance of $I\otimes M_2$ under multiplication by $P_0$ and conjugation by either $J_c$ or $J_c^\dagger$. Put $U=\|HP_0\|_2$ and $V=\|HP_1\|_2$. The absolute overlap $|\operatorname{Tr}(H J_c H J_c^\dagger)|$ is at most $UV$ by Hilbert–Schmidt Cauchy–Schwarz on the two diagonal cold blocks, with $Z$ acting by conjugation on one spectator block. Taking the smaller eigenvalue of the resulting two-variable quadratic form gives

$$
k(H)\ge\left[c+\frac{q-\sqrt{q^2+K^2}}{2}\right](U^2+V^2)
\ge(k_*-K/4)(\ell+d).
$$

The difference between the two coefficients is $(K/4)(\sqrt{1+(q/K)^2}-1)^2$.

Write $Q=\nu|v\rangle\langle v|+\mu(I-|v\rangle\langle v|)$, $z=2|\langle0,v\rangle|^2-1$. The cold overlap of $C$ is $2Q_{00}Q_{11}$. Then

$$
\begin{aligned}
\frac{k(C)}2={}&(c+q/2-K/4)(\nu^2+\mu^2)-\frac K2\nu\mu\\
 &+\frac q2(\nu^2-\mu^2)z+\frac K4(\nu-\mu)^2z^2 .
\end{aligned}
$$

Completing the square in $(\nu-\mu)z$ gives $k(C)\ge k_*\operatorname{Tr}C^2-(K+q^2/K)d/4$. For $\nu>\mu$ the bound is attained at $z=-q(\nu+\mu)/[K(\nu-\mu)]$ when it lies in $[-1,1]$. Otherwise the compression minimum is at the nearest endpoint. For $\nu=\mu$ the expression is independent of $z$. Adding these bounds to the spectator estimate yields

$$
E_s+k(A)\ge k_*T+(1-K/4)\ell+
                  \left[1-\frac{2K+q^2/K}{4}\right]d .
\tag{6}
$$

**Proof (cubic cold comparison for $R\ge4$).** Use

$$
\gamma=\frac9{4(1+R^3)},\quad U_c=\gamma R^2,\quad V_c=\gamma R,\quad
K=U_c+V_c,\quad q=\gamma(R^3-1)-\eta,\quad c=\gamma-\alpha\log(1+R^{-3}).
$$

For the cold weights the row and column sums are the diagonal entries of $P_0$ and $P_1$ in the frame. The pure cubic terms therefore give $\gamma T+\gamma(R^3-1)\operatorname{Tr}(M^3P_0)$. Also $I\otimes\log d_R=-\log(1+R^{-3})I-\beta P_0$. Thus $cT+q\operatorname{Tr}(M^3P_0)$ is exactly the pure terms plus the cold field. The directed reward is $(U_c\lambda_i^2\lambda_k+V_c\lambda_i\lambda_k^2)w^c_{ik}$, while the reward in $k(A)$ is $K(\lambda_i\lambda_k)^{3/2}w^c_{ik}$. They agree on diagonal cells and whenever either root vanishes.

The same parameters reproduce the tilt for the product projection $M=h I\otimes|v\rangle\langle v|$ at all $R>1$. There $f(M)=E_s=0$, and $\Delta_1/T=c+q p-Kp(1-p)$ with $p=|\langle0,v\rangle|^2$. The minimizing tilt satisfies $2p-1=-q/K$, giving $-11/21$ at $R=2$. [Predecessor volume, Remark 32.9][prior]

By homogeneity take $h=1$ and put $x=m/h$. Write $w_+=w^c_{hm}$ and $w_-=w^c_{mh}$ on the two labelled lines. The exact reward difference is

$$
\frac K2(x+x^2-2x^{3/2})(w_++w_-)
+\frac{U_c-V_c}{2}(x-x^2)(w_+-w_-).
\tag{7}
$$

The sum of the squared amplitudes of $J_c+J_c^\dagger$ and $J_c-J_c^\dagger$ between the two lines is $2(w_++w_-)$. Both operators have norm one, since $J_c+J_c^\dagger$ and $\mathrm i(J_c-J_c^\dagger)$ are Hermitian unitaries. Hence $w_++w_-\le1$. Using $x/(1+\sqrt x+x)^2\le1/9$, the first term of (7) is at most $K\ell/9$.

For the signed term, take $v$ a top unit eigenvector of $Q$ and $\Pi=I\otimes|v\rangle\langle v|$. Set $\epsilon_i=\|(I-\Pi)v_i\|^2$ on the two labelled lines. Then $a\epsilon_h+b\epsilon_m=2\mu$. Multiply $J_c$ by the scalar phase that makes the corresponding entry $\langle v,ev\rangle$ real after phasing. The weights are invariant. The phased $J_c-J_c^\dagger$ has zero diagonal blocks with respect to $\Pi$, since its cold factor is traceless and has zero expectation on $v$. Its norm and that of $J_c+J_c^\dagger$ are still one. The weight difference is the real part of the product of the amplitudes of these operators, with one amplitude conjugated. Expanding the amplitude of $J_c-J_c^\dagger$ using the zero compression and applying Cauchy–Schwarz yields, for $b>0$,

$$
|w_+-w_-|\le\sqrt{\epsilon_h}+\sqrt{\epsilon_m}
\le\sqrt{2\mu(1/a+1/b)}\le\sqrt{\frac{2d}{ab}},
$$

where $\nu\ge(a+b)/4$ gives the last inequality. Also $(1-x^{3/2})/(1-x)\ge(3/2)x^{1/4}$ for $0<x<1$. Integrate $\sqrt t$ over $[x,1]$ and use concavity to bound its mean below by $(1+\sqrt x)/2\ge x^{1/4}$. The signed term of (7) is thus at most $(2/3)(U_c-V_c)\sqrt{\ell d}$. At $x=0,1$ the reward correction vanishes.

For $R\ge4$,

$$
K=\frac94\frac{R}{R^2-R+1},\qquad
\frac qK=1-\frac{2(2R+1)}{(R+1)(R^2+R+1)} .
$$

Thus $K$ decreases and $0\le q<K$. In (6) the coefficient of $d$ is at least $1-3K/4>0$. Inserting (5) and (7) into (2) and completing the square in $\sqrt d$ gives

$$
\Delta_1\ge k_*T+L\ell+\frac23\alpha\frac{\ell^2}T,\qquad
L=1-\frac{13}{36}K-2\alpha-\frac{(U_c-V_c)^2}{9(1-3K/4)} .
\tag{8}
$$

The square subtracted in $k_*$ satisfies

$$
\frac{(K-q)^2}{4K\gamma}
=\frac{R(2R+1)^2}{(R+1)(R^2+R+1)^2}\le\frac{81}{256}.
$$

Use $2R+1\le9R/4$, $R^2+R+1\ge R^2$ and $R\ge4$. Also $\gamma\ge(144/65)R^{-3}$ and $\log(1+R^{-3})\le R^{-3}$. The reciprocal of $\alpha$ is $(2\beta/9)[\coth(\beta/3)+\coth(\beta/6)]$. Since $y\coth y$ increases strictly by $\sinh(2y)>2y$ for $y>0$, $\alpha$ decreases from its continuous value $1/2$ at $R=1$. Hence $k_*\ge(211/208)R^{-3}>R^{-3}$.

On $4\le R\le5$, $K\le9/13$, $U_c-V_c\le27/65$, $2\alpha\le7/9$ and $\alpha\ge1/3$. For the difference, the numerator of the derivative of $R(R-1)/(1+R^3)$ is $-R^4+2R^3+2R-1<0$. For $\alpha$ use $\log2>56/81$ by the first two terms of the $\operatorname{atanh}$ series and $\log5<5/3$ by the exponential series through degree four. The last quotient in (8) is at most $324/8125<1/25$, so $L\ge-7/100$. Completing the square in $\ell/T$ gives

$$
\frac{\Delta_1}T>\frac1{125}-\frac{(7/100)^2}{4(2/9)}=\frac{199}{80000}.
$$

For $R\ge5$, $K\le15/28$, $2\alpha\le45/62$ since $\log5=2\log2+\log(5/4)>130/81>8/5$, and $U_c-V_c\le K$. The slope is positive by the rational bound

$$
L\ge1-\frac{13}{36}\frac{15}{28}-\frac{45}{62}
-\frac{(15/28)^2}{9(67/112)}=\frac{19147}{697872}>0.
$$

Equation (8) now gives $\Delta_1/T>R^{-3}$.

**Proof (square-root cold comparison for $1\le R\le4$).** Apply the square-root cell estimate to the cold jump. Its pure squares give $2a_RT+2(b_R-a_R)\operatorname{Tr}(A^2P_0)$ and its overlap coefficient is $4R^{3/2}a_R$. Adding the field in (2) gives the lower bound $k(A)$ with

$$
c=2a_R-\alpha\log(1+R^{-3}),\qquad
q=2-4a_R-\eta,\qquad K=4R^{3/2}a_R .
$$

By (3) and (6), for $u=\ell/T\in[0,1/2]$,

$$
\frac{\Delta_1}T\ge k_*+(1-K/4)u+
\frac12\min\left\{0,1-\frac{2K+q^2/K}{4}\right\}-\alpha\,\frac{f(M)}T .
\tag{9}
$$

Partition $y=\sqrt R$ into 1,024 equal closed cells in $[1,2]$. Both $a_R$ and $K$ decrease, and $\eta$ increases. The endpoint formulas in §6 therefore enclose $a_R,K,q$. At a left endpoint $R_0$, write $z=(R_0-1)/(R_0+1)$ and use $\log R_0\ge2(z+z^3/3+z^5/5)$ in the upper bound for $\alpha$, with the continuous value at $R_0=1$. Monotonicity extends this bound to the whole cell. For $\log(1+R^{-3})$, use the upper bound $2[z+z^3/(3(1-z^2))]$ with $z=1/(1+2R_0^3)$, by geometric domination of the tail. The lower bound on $k_*$ encloses $(K-q)^2$ by the squared largest absolute endpoint difference and uses the positive lower endpoint bound for $K$ in the denominator.

For $0\le u\le3/8$ use $f(M)/T\le2u-(2/3)u^2$. The lower quadratic from the enclosed coefficients in (9) is minimized at its vertex clipped to $[0,3/8]$. For $3/8\le u\le1/2$, use $f(M)/T\le(14/5)u(1-u)$. The estimates agree at $3/8$. The latter lower quadratic is increasing on this interval, even for the enclosed coefficients, since $1-K/4\ge1/2$, $\alpha\le1/2$ and the derivative is at least $1/2-(14/5)(1/2)(1/4)=3/20$. The exact replay in §6 proves that every cell’s lower bound exceeds $1/200$. This proves (1), including the equal positive roots and the rank-one endpoint.

## 4. Full-rank neighborhood at unequal temperatures

**Theorem 4.1 (strict original deficit near rank two).** Fix $1<R<\infty$ and $1\le r\le R$. Let $X$ be positive definite and suppose $M=D_r^{1/6}XD_r^{1/6}$ has eigenvalues $h(u,v,m,1)$ in any complex orthonormal frame, where $h>0$ and $0<u\le v\le m\le1$. If

$$
v\le\varepsilon,\qquad
\varepsilon\le\min\!\left\{\frac{\delta(R)}{36},[2(1+R^3)]^{-1/3}\right\},\qquad
\log r\le\frac{\delta(R)}{104},
$$

then $\Delta_r(M)>h^3\delta(R)/2$ in Wu’s original (3.54) at $s=3$. In particular the theorem includes $1<r<R$ with both modes nontracial. Repeated eigenvalues are allowed.

**Proof.** Scale to $h=1$ and use the same frame for $M$ and its truncation $M_0$ with roots $(0,0,m,1)$. First compare at $r=1$. In the cell expansion $t^3x^3+y^3-t^2x^2y-txy^2$ the pure terms increase. Each mixed monomial that changes starts from zero and ends at most $\varepsilon$, since at least one coordinate is a lifted root and both are at most one. Because the weights sum to two, the energy loss for a jump is at most

$$
\frac92\varepsilon\frac{t^2+t}{1+t^3}\le\frac92\varepsilon,\qquad
1+t^3-t^2-t=(t-1)^2(t+1)\ge0.
$$

The two losses total at most $9\varepsilon$. With $g(z)=z\log z$ and $g(0)=0$, the entropy in the frame with columns $v_i$ and matrix $U$ is

$$
H_{D_1}(M)=\sum_i g(\lambda_i^3)-g\!\left(\sum_i\lambda_i^3\right)
-\sum_i\lambda_i^3(U^\dagger\log D_1\,U)_{ii}.
$$

Since the original mass is $1+m^3\ge1$, the mass-log term can only decrease. Put $d_*=[2(1+R^3)]^{-1}=\lambda_{\min}(D_1)$. Each lifted root $x\in\{u,v\}$ contributes at most $x^3\log(x^3/d_*)\le0$ to the change in the other terms, since $x^3\le\varepsilon^3\le d_*$. Thus $\Delta_1(M)\ge\Delta_1(M_0)-9\varepsilon>\delta(R)-9\varepsilon$ by Theorem 3.1 and $\operatorname{Tr}M_0^3\ge1$.

Now vary the spectator ratio $t$ from $1$ to $r$ at fixed $M$ and frame. The cold jump and $\alpha$ are constant. With $q=\log t$, $a=a_t$, $b=b_t$, the normalized cell is $9/4$ times

$$
b x^3+a y^3-a t^2x^2y-a txy^2.
$$

In $q$ the pure terms differentiate to $3ab(x^3-y^3)$, and the mixed coefficients have derivatives $(a t^2)'=(2-3b)a t^2$ and $(a t)'=(1-3b)a t$. Since $0\le x,y\le1$, $1/2\le b\le1$ and $a t^k\le1$ for $k=1,2$, the absolute derivative before the prefactor is at most $3/4+1+2=15/4$. Summing the weights gives $|E_r^s-E_1^s|\le(135/8)\log r$.

The two diagonal derivatives of $\log d_t$ with respect to $q$ are $-3b$ and $3a$. Thus the reference term changes by at most $3T\log r$, where $T\le4$. The bound $\log R\ge(R-1)/R$ and $R(R+1)/(R^2+R+1)<1$ give $\alpha\le3/4$. Consequently

$$
|\Delta_r(M)-\Delta_1(M)|\le(135/8+9)\log r=\frac{207}{8}\log r\le26\log r.
$$

This includes $r=1$, where the temperature change is zero. Therefore

$$
\Delta_r(M)>\delta(R)-9\varepsilon-26\log r\ge\delta(R)/2 .
$$

Cubic homogeneity restores $h^3$. In the entropy the additional $3T\log h$ terms in the spectral and mass logarithms cancel after factoring out $h^3$. Faithful Gibbs congruence identifies the embedded positive definite inputs with the corresponding positive definite $X$.

## 5. Proof credit and verification

**Primary source.** Wu v1 supplies the original inequality, coefficient, embedding and signed-spin generator. The independent review pinned the source archive member `Arakiv2_copy.tex` at SHA-256 `c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c`. This attribution is `literature-attested` for the source formulas and Wu’s one-mode theorem. [Wu v1][wu] · [Source archive](https://arxiv.org/src/2610.33686v1)

**Ordinary proofs.** Theorems 3.1 and 4.1 are `repo-derived` research results. The Codex CLI rank-two proof contributes the partial-trace identity (3), the joint comparison (6), the signed correction (7) and the closed-interval certificate. The companion perturbation proof contributes the same-frame root lift and temperature estimate. The directed expansion and tilt build on the tracial-spectator repeated-middle proof. The signed Gram analysis of the equal-cap repeated-extreme sector and the earlier square-root cell comparison are prior inputs. This manuscript assembles those arguments under the theory-volume-template. [Rank-two proof][baseline] · [Perturbation proof][perturb] · [Repeated-middle proof][middle] · [Equal-cap analysis][gram] · [Square-root comparison][square-root]

**Independent review.** One independent sshx review of the two completed proofs returned `approve` with no required corrections on 2026-11-28, attempt 1. This is an independent review within the Codex family. The reviewer rederived Wu’s physical operator identity, checked all 16 product Wick words in exact arithmetic at $(r,R)=(25/16,9/4)$, and used an interacting complex rational unitary with roots $(1/3,2/3,5/6,1)$ to check the energy in each orientation. In that frame the exact spectator and cold energies were, respectively,

$$
\frac{14630026911837878041}{14112998083380300000},\qquad
\frac{4747447945167820769}{5456701505287500000}.
$$

Transposing the weights changed both energies. The review also checked the all-$R$ bounds and replayed the 1,024 cells with both the verbatim and an independent exact computation. The operator example is a finite check. The closed-cell enclosures and the analytic estimates carry the continuum claims. [Exact review result][review]

**Compiled operator correspondence.** The previously compiled repaired source `WuTwoTemperatureCubicPhysicalBridge` records the product Gibbs density, its sixth root, both jump intertwinings and the operator-to-directed-energy identities `mode_energy_eq_operator` and `energy_eq_operator`, with both ratios positive. The Wu source identification in §2 uses the reviewed parity-twisted factorization. [Physical bridge source][bridge]

**Compiled conditional perturbation.** The previously compiled repaired source `WuNearRankTwoSpectralPerturbation` proves the same-frame spectral transfer and cubic scaling. Its theorem `near_rank_two_unequal_temperature` requires `hbase`, the strict bound $\delta(R)\operatorname{Tr}M_0^3<\Delta_1(M_0)$ on the input frame. Theorem 3.1 and §6 supply that premise at the level of ordinary mathematics. The separate `WuTwoTemperatureCubicDeficit` connector for the full operator entropy and deficit has draft status in the available record. The unconditional conclusion of Theorem 4.1 has the proof and exact review recorded here. [Conditional perturbation source][lean-perturb] · [Prior compilation context][canonical-record] · [Connector record][connector]

The scope is the exponent-three finite two-mode CAR setting and the stated spectral and temperature ranges. The full two-temperature positive cone and Wu’s general signed-spin conjecture remain open in this treatment.

## 6. Exact rational replay for the warm interval

The review gives the unique minimizing cell at zero-based index $0$, with exact minimum and exact excess over $1/200$,

$$
\begin{aligned}
\min_i\mathrm{bound}_i
 &=\frac{57987902964069600965969169771568878515903244478049035497483967}
 {7477452382975418800103417105897069283747411204149939798016000000},\\
\min_i\mathrm{bound}_i-\frac1{200}
 &=\frac{20600641049192506965452084242083532097166188457299336507403967}
 {7477452382975418800103417105897069283747411204149939798016000000}.
\end{aligned}
$$

Every division in the verbatim block is rational. SHA-256 of the block contents, including the final newline, is `ec1f6e412474c786aff62f44e13b146383ebef8ce85ca10c8e814fdea9f01021`. [Exact review result][review]

~~~python
from fractions import Fraction as F

def eta(R):
    return F(9, 4) * (R*R - 1) / (R*R + R + 1)

def cell_lower(i, count):
    y0, y1 = 1 + F(i, count), 1 + F(i + 1, count)
    R0, R1 = y0*y0, y1*y1
    a0, a1 = 1 / (1 + R1**3), 1 / (1 + R0**3)
    K0, K1 = 4*y1**3*a0, 4*y0**3*a1
    q0 = 2 - 4*a1 - eta(R1)
    q1 = 2 - 4*a0 - eta(R0)

    z = (R0 - 1) / (R0 + 1)
    alpha_hi = min(F(1, 2), 3*(R0 + 1)**2 /
                   (8*(R0*R0 + R0 + 1)*(1 + z*z/3 + z**4/5)))
    z = 1 / (1 + 2*R0**3)
    log_hi = 2*(z + z**3/(3*(1 - z*z)))
    diff = max(abs(K0 - q1), abs(K1 - q0))
    cost = 2*a0 - alpha_hi*log_hi - diff**2/(4*K0)
    det_coeff = 1 - (2*K1 + max(q0*q0, q1*q1)/K0)/4

    base = cost + min(F(0), det_coeff)/2
    slope = 1 - K1/4 - 2*alpha_hi
    curvature = 2*alpha_hi/3
    u = min(F(3, 8), max(F(0), -slope/(2*curvature)))
    return base + slope*u + curvature*u*u

count = 1024
bounds = [cell_lower(i, count) for i in range(count)]
assert all(isinstance(bound, F) for bound in bounds)
assert min(bounds) > F(1, 200)

assert (F(27, 65)**2)/(9*F(25, 52)) <= F(1, 25)
assert 1-F(13, 36)*F(15, 28)-F(45, 62)-F(15, 28)**2/(9*F(67, 112)) > 0
~~~

[prior]: https://github.com/the-omega-institute/trureturing-source-theories/blob/866de651fdf0d4af9dc6c5ed11043cfadf4089d2/docs/develop/theory/ContextualSpacetimeQuantum/017_032_REFERENCE_AND_CONTROL.md#L4786
[wu]: https://arxiv.org/html/2610.33686v1#S3.E54
[baseline]: wu-cubic-unequal-near-diagonal/tracial-spectator-rank-two-proof.txt
[perturb]: wu-cubic-unequal-near-diagonal/near-rank-two-unequal-temperature.txt
[middle]: wu-cubic-unequal-near-diagonal/tracial-spectator-repeated-middle.txt
[gram]: wu-spectral-jump-comparison-20261124/repeated-extreme-gram/proof.txt
[square-root]: wu-cubic-unequal-near-diagonal/full-temperature-decisive-result.txt
[review]: consensus-rnd/sshx/wu-full-rank-unequal-temperature-review-01a1da1d-20261128/attempt-1/result.json
[bridge]: D5/S3/Quantum/Semigroups/WuTwoTemperatureCubicPhysicalBridge.canonical.lean
[lean-perturb]: D5/S3/Quantum/Semigroups/WuNearRankTwoSpectralPerturbation.canonical.lean
[canonical-record]: wu-two-temperature-canonical.log
[connector]: wu-two-temperature-deficit-result.txt

## 追加锚（本行以下为增补区）
